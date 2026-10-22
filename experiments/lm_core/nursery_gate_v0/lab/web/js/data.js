// Where the organism comes from: the live session (WebSocket) or a stored run (REST, chunked frames).
// Both present one interface, a Scope: meta + organism (couplings), a playhead (organism clock, in steps), the
// display frame at the playhead (interpolated), the current segment and episode, and windows of past frames.

import { Emitter, F16, api, toast } from "./util.js";
import { Organism, derive, makeDerived } from "./physics.js";

const REC = 264;                      // FRAME record: t u32, phase u8, mode u8, res u16, w 128 x f16
export const PHASES = ["free", "gap", "race", "recall", "beat", "read", "learn+", "learn-", "rest", "clamp", "learn"];
export const MODES = ["", "train", "eval", "observe", "play", "practice"];

// a growable/ring store of decoded frames
class FrameRing {
  constructor(cap) {
    this.cap = cap; this.n = 0; this.head = 0;
    this.t = new Float64Array(cap); this.phase = new Uint8Array(cap); this.mode = new Uint8Array(cap);
    this.re = new Float32Array(cap * 64); this.im = new Float32Array(cap * 64);
  }
  clear() { this.n = 0; this.head = 0; }
  idx(i) { return (this.head - this.n + i + this.cap) % this.cap; }       // i-th oldest
  push(buf, off) {
    const dv = new DataView(buf, off, REC);
    const s = this.head;
    this.t[s] = dv.getUint32(0, true); this.phase[s] = dv.getUint8(4); this.mode[s] = dv.getUint8(5);
    const u16 = new Uint16Array(buf, off + 8, 128);
    for (let k = 0; k < 64; k++) { this.re[s * 64 + k] = F16[u16[2 * k]]; this.im[s * 64 + k] = F16[u16[2 * k + 1]]; }
    this.head = (this.head + 1) % this.cap;
    this.n = Math.min(this.n + 1, this.cap);
  }
  get last() { return this.n ? this.t[this.idx(this.n - 1)] : 0; }
  get first() { return this.n ? this.t[this.idx(0)] : 0; }
  // the oldest index i with t >= x
  lower(x) {
    let lo = 0, hi = this.n;
    while (lo < hi) { const m = (lo + hi) >> 1; if (this.t[this.idx(m)] < x) lo = m + 1; else hi = m; }
    return lo;
  }
}

function frameInto(out, ring, i, j, u) {
  const a = ring.idx(i), b = ring.idx(j);
  for (let k = 0; k < 64; k++) {
    out.re[k] = ring.re[a * 64 + k] + (ring.re[b * 64 + k] - ring.re[a * 64 + k]) * u;
    out.im[k] = ring.im[a * 64 + k] + (ring.im[b * 64 + k] - ring.im[a * 64 + k]) * u;
  }
  out.t = ring.t[a] + (ring.t[b] - ring.t[a]) * u;
  out.phase = PHASES[ring.phase[u < 0.5 ? a : b]] || "free";
  out.mode = MODES[ring.mode[u < 0.5 ? a : b]] || "";
}

class Scope extends Emitter {
  constructor(kind) {
    super();
    this.kind = kind;
    this.meta = null; this.org = null;
    this.ring = new FrameRing(kind === "live" ? 40000 : 70000);
    this.frame = { re: new Float32Array(64), im: new Float32Array(64), t: 0, phase: "free", mode: "" };
    this.d = null;
    this.playhead = 0;
    this.episodes = []; this.segments = []; this.events = [];
    this.episode = null; this.segment = null;
    this.snapshots = [];
    this.ready = false;
  }
  setMeta(meta) {
    this.meta = meta;
    this.org = new Organism(meta);
    this.d = makeDerived(this.org);
    this.ready = true;
    this.emit("meta", meta);
  }
  // frames with t in [t0, t1] (oldest first), at most max (evenly decimated)
  window(t0, t1, max = 2000) {
    const r = this.ring;
    const a = r.lower(t0), b = r.lower(t1 + 1e-6);
    const n = Math.max(0, b - a), step = Math.max(1, Math.ceil(n / max));
    const out = [];
    for (let i = a; i < b; i += step) out.push(r.idx(i));
    return { ring: r, idx: out };
  }
  lastLE(list, t) {
    let lo = 0, hi = list.length - 1, ans = -1;
    while (lo <= hi) { const m = (lo + hi) >> 1; if (list[m].t0 <= t) { ans = m; lo = m + 1; } else hi = m - 1; }
    return ans;
  }
  locate(list, t) {
    const i = this.lastLE(list, t);
    if (i < 0) return null;
    const x = list[i];
    const end = x.t1 ?? (x.t0 + (x.steps || 0));
    return x._open || t <= end + 1e-6 ? x : null;
  }
  sample(t) {
    const r = this.ring;
    if (!r.n || !this.org) return null;
    let j = r.lower(t);
    if (j >= r.n) j = r.n - 1;
    const i = Math.max(0, j - 1);
    const ti = r.t[r.idx(i)], tj = r.t[r.idx(j)];
    const u = tj > ti ? Math.min(1, Math.max(0, (t - ti) / (tj - ti))) : 1;
    frameInto(this.frame, r, i, j, u);
    derive(this.org, this.frame.re, this.frame.im, this.d);
    this.segment = this.locate(this.segments, this.frame.t);
    this.episode = this.locate(this.episodes, this.frame.t);
    return this.frame;
  }
}

// ---------------------------------------------------------------- live
export class LiveScope extends Scope {
  constructor() {
    super("live");
    this.status = {}; this.session = null; this.connected = false;
    this.lagSteps = 40; this.speed = 3;
    this.curEpisode = null;
    this.evals = [];
    this.connect();
  }
  connect() {
    const ws = new WebSocket(`${location.protocol === "https:" ? "wss" : "ws"}://${location.host}/ws/live`);
    ws.binaryType = "arraybuffer";
    this.ws = ws;
    ws.onopen = () => { this.connected = true; this.emit("connection", true); };
    ws.onclose = () => {
      this.connected = false; this.emit("connection", false);
      setTimeout(() => this.connect(), 1500);
    };
    ws.onmessage = (m) => (typeof m.data === "string" ? this.onJSON(JSON.parse(m.data)) : this.onBinary(m.data));
  }
  send(cmd) { if (this.ws && this.ws.readyState === 1) this.ws.send(JSON.stringify(cmd)); }
  // a reloaded page gets the live organism's history from its own record (the live run in the store)
  async backfill(run) {
    try {
      const base = `/api/runs/${encodeURIComponent(run)}/t/0`;
      const [eps, segs] = await Promise.all([api(`${base}/episodes`), api(`${base}/segments`)]);
      const k0 = this.episodes.length ? this.episodes[0].k : Infinity;
      this.episodes = eps.filter((e) => e.k < k0).concat(this.episodes);
      const t0 = this.segments.length ? this.segments[0].t0 : Infinity;
      this.segments = segs.filter((s) => s.t0 < t0).slice(-3000).map((s) => ({ ...s, t1: s.t0 + s.steps })).concat(this.segments);
      this.emit("backfill");
    } catch { /* a run being created has no files yet */ }
  }
  onBinary(buf) {
    const tag = String.fromCharCode(...new Uint8Array(buf, 0, 4));
    const dv = new DataView(buf);
    if (tag === "FRMS") {
      const n = dv.getUint32(8, true);
      for (let i = 0; i < n; i++) this.ring.push(buf, 12 + i * REC);
      this.emit("frames", n);
    } else if (tag === "CMAT") {
      const snap = dv.getUint32(8, true), n = dv.getUint32(12, true);
      const vals = new Float32Array(buf.slice(16, 16 + n * 8));
      if (this.org) { this.org.setC(vals, snap); this.emit("couplings", snap); }
      else this._pendingC = [vals, snap];
    }
  }
  onJSON(m) {
    const d = m.data;
    switch (m.type) {
      case "session":
        this.session = d; this.ring.clear(); this.episodes = []; this.segments = []; this.events = []; this.snapshots = [];
        this.playhead = 0; this.evals = [];
        if (d.run) this.backfill(d.run);
        this.emit("session", d); break;
      case "track":
        this.setMeta(d);
        if (this._pendingC) { this.org.setC(...this._pendingC); this._pendingC = null; }
        break;
      case "status": this.status = d; if (d.speed != null) this.speed = d.speed; this.emit("status", d); break;
      case "segment_start":
        d._open = true; d.t1 = d.t0 + d.steps;
        this.segments.push(d); if (this.segments.length > 4000) this.segments.splice(0, 1000);
        this.emit("segment", d); break;
      case "segment_end": {
        const s = this.segments[this.segments.length - 1];
        if (s && s.i === d.i) { s._open = false; s.t1 = d.t1; s.fatigue = d.fatigue; }
        break;
      }
      case "episode_start": this.curEpisode = { ...d, _open: true, t1: Infinity }; this.emit("episode_start", this.curEpisode); break;
      case "episode":
        this.curEpisode = null;
        this.episodes.push(d); if (this.episodes.length > 20000) this.episodes.splice(0, 5000);
        this.emit("episode", d); break;
      case "event":
        this.events.push(d); if (this.events.length > 3000) this.events.splice(0, 1000);
        this.emit("event", d); break;
      case "couplings": this.snapshots.push(d); if (this.snapshots.length > 3000) this.snapshots.splice(0, 1000); this.emit("snapshot", d); break;
      case "ask": this.emit("ask", d); break;
      case "jacobian": this.emit("jacobian", d); break;
      case "evaluation": this.evals.push({ ...d, t: this.ring.last }); this.emit("evaluation", d); break;
      case "progress": this.emit("progress", d); break;
      case "error": toast(`Organism: ${d.error}`, "bad", 8000); console.warn(d.trace); break;
      case "interrupted": toast("Program interrupted; the organism keeps its state.", ""); break;
      case "offline": toast(d.reason, "bad"); break;
      default: break;
    }
  }
  tick(dtWall) {
    const r = this.ring;
    if (!r.n) return null;
    const last = r.last;
    const rate = this.speed > 0 ? this.speed * 100 : Infinity;
    if (!Number.isFinite(rate) || this.playhead < r.first || last - this.playhead > rate * 0.6 + 400) this.playhead = last - this.lagSteps;
    else this.playhead = Math.min(last, this.playhead + rate * dtWall);
    const f = this.sample(this.playhead);
    if (f && this.curEpisode && f.t >= this.curEpisode.t0) this.episode = this.curEpisode;
    return f;
  }
}

// ---------------------------------------------------------------- replay
const CHUNK = 4096;
export class ReplayScope extends Scope {
  constructor(runId, track = 0) {
    super("replay");
    this.runId = runId; this.track = track;
    this.chunks = new Map(); this.loading = new Map();
    this.playing = false; this.speed = 10;
    this.nFrames = 0; this.tIndex = null;
    this.snapCache = new Map();
  }
  async load() {
    const base = `/api/runs/${encodeURIComponent(this.runId)}/t/${this.track}`;
    this.base = base;
    const [manifest, meta, eps, segs, snaps] = await Promise.all([
      api(`/api/runs/${encodeURIComponent(this.runId)}`), api(`${base}/organism`), api(`${base}/episodes`),
      api(`${base}/segments`), api(`${base}/couplings`)]);
    this.manifest = manifest;
    this.episodes = eps; this.segments = segs; this.snapshots = snaps;
    this.nFrames = meta.n_frames;
    this.setMeta(meta);
    this.events = [];
    await this.loadChunk(0);
    this.playhead = this.chunkT(0, 0);
    this.sample(this.playhead);
    await this.ensureC(this.playhead);
    this.emit("loaded");
    return this;
  }
  chunkT(c, i) { const ch = this.chunks.get(c); return ch ? ch.t[i] : 0; }
  async loadChunk(c) {
    if (this.chunks.has(c)) return this.chunks.get(c);
    if (this.loading.has(c)) return this.loading.get(c);
    const p = api(`${this.base}/frames?start=${c * CHUNK}&count=${CHUNK}`).then((buf) => {
      const n = buf.byteLength / REC;
      const t = new Float64Array(n), ph = new Uint8Array(n), md = new Uint8Array(n);
      const dv = new DataView(buf);
      for (let i = 0; i < n; i++) { t[i] = dv.getUint32(i * REC, true); ph[i] = dv.getUint8(i * REC + 4); md[i] = dv.getUint8(i * REC + 5); }
      const ch = { buf, n, t, ph, md };
      this.chunks.set(c, ch); this.loading.delete(c);
      if (this.chunks.size > 60) { const k = this.chunks.keys().next().value; if (k !== c) this.chunks.delete(k); }
      return ch;
    });
    this.loading.set(c, p);
    return p;
  }
  // frames are found by clock through the episode/segment index: segment.frame0..frame1 bracket the clock
  frameIndexAt(t) {
    const i = this.lastLE(this.segments, t);
    const s = this.segments[Math.max(0, i)];
    if (!s || s.frame0 == null) return 0;
    const n = Math.max(1, (s.frame1 ?? s.frame0 + 1) - s.frame0);
    const u = s.steps ? Math.min(1, Math.max(0, (t - s.t0) / s.steps)) : 0;
    return Math.min(this.nFrames - 1, Math.max(0, Math.floor(s.frame0 + u * (n - 1e-9))));
  }
  decodeAt(fi, out) {
    const c = Math.floor(fi / CHUNK), ch = this.chunks.get(c);
    if (!ch) { this.loadChunk(c); return false; }
    const i = fi - c * CHUNK;
    if (i >= ch.n) return false;
    const u16 = new Uint16Array(ch.buf, i * REC + 8, 128);
    for (let k = 0; k < 64; k++) { out.re[k] = F16[u16[2 * k]]; out.im[k] = F16[u16[2 * k + 1]]; }
    out.t = ch.t[i]; out.phase = PHASES[ch.ph[i]]; out.mode = MODES[ch.md[i]] || "";
    return true;
  }
  sample(t) {
    if (!this.org) return null;
    const fi = this.frameIndexAt(t);
    const a = { re: new Float32Array(64), im: new Float32Array(64) }, b = { re: new Float32Array(64), im: new Float32Array(64) };
    if (!this.decodeAt(fi, a)) return null;
    const ok = fi + 1 < this.nFrames && this.decodeAt(fi + 1, b);
    const u = ok && b.t > a.t ? Math.min(1, Math.max(0, (t - a.t) / (b.t - a.t))) : 0;
    const f = this.frame;
    for (let k = 0; k < 64; k++) { f.re[k] = a.re[k] + (ok ? (b.re[k] - a.re[k]) * u : 0); f.im[k] = a.im[k] + (ok ? (b.im[k] - a.im[k]) * u : 0); }
    f.t = t; f.phase = a.phase; f.mode = a.mode; f.index = fi;
    derive(this.org, f.re, f.im, this.d);
    this.segment = this.locate(this.segments, t);
    this.episode = this.locate(this.episodes, t);
    const c = Math.floor(fi / CHUNK);
    if (!this.chunks.has(c + 1) && (c + 1) * CHUNK < this.nFrames) this.loadChunk(c + 1);
    return f;
  }
  get tEnd() { const s = this.segments[this.segments.length - 1]; return s ? s.t0 + s.steps : 0; }
  get tStart() { return this.segments.length ? this.segments[0].t0 : 0; }
  async ensureC(t) {
    if (!this.snapshots.length) return;
    let lo = 0, hi = this.snapshots.length - 1, ans = 0;
    while (lo <= hi) { const m = (lo + hi) >> 1; if (this.snapshots[m].t <= t) { ans = m; lo = m + 1; } else hi = m - 1; }
    const snap = this.snapshots[ans];
    if (this.org.snapshot === snap.i) return;
    let vals = this.snapCache.get(snap.i);
    if (!vals) {
      const buf = await api(`${this.base}/couplings/${snap.i}`);
      vals = new Float32Array(buf);
      this.snapCache.set(snap.i, vals);
      if (this.snapCache.size > 400) this.snapCache.delete(this.snapCache.keys().next().value);
    }
    this.org.setC(vals, snap.i);
    this.emit("couplings", snap.i);
  }
  // frames in [t0, t1]: decoded from the loaded chunks (loading the missing ones)
  window(t0, t1, max = 2000) {
    const a = this.frameIndexAt(t0), b = this.frameIndexAt(t1);
    const n = Math.max(0, b - a + 1), step = Math.max(1, Math.ceil(n / max));
    const out = { frames: [] };
    for (let fi = a; fi <= b; fi += step) {
      const f = { re: new Float32Array(64), im: new Float32Array(64) };
      if (this.decodeAt(fi, f)) out.frames.push(f);
    }
    return out;
  }
  tick(dtWall) {
    if (!this.org) return null;
    if (this.playing) {
      this.playhead += this.speed * 100 * dtWall;
      if (this.playhead >= this.tEnd) { this.playhead = this.tEnd; this.playing = false; this.emit("ended"); }
    }
    const f = this.sample(this.playhead);
    this.ensureC(this.playhead);
    return f;
  }
  seek(t) { this.playhead = Math.max(this.tStart, Math.min(this.tEnd, t)); this.emit("seek", this.playhead); }
}

// a uniform way to get decoded frames in a window from either scope
export function windowFrames(scope, t0, t1, max) {
  if (scope.kind === "replay") return scope.window(t0, t1, max).frames;
  const { ring, idx } = scope.window(t0, t1, max);
  return idx.map((s) => ({ t: ring.t[s], phase: PHASES[ring.phase[s]], re: ring.re.subarray(s * 64, s * 64 + 64), im: ring.im.subarray(s * 64, s * 64 + 64) }));
}
