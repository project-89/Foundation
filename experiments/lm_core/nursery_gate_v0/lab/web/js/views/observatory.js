// The Observatory: the organism in 3D, its protocol timeline, its piano roll, the race and the mouth, the episode in
// progress, the observables, and the controls (play with the live organism, or transport through a stored run).

import { h, put, $, fmt, fmtTime, tip, infoBtn, slider, clamp, MODCSS, PHASE_NAMES, PHASE_COLOR, phaseCSS, toast, explain, api } from "../util.js";
import { Organism3D } from "../organism3d.js";
import { Kymo, race, mouthChart, timeline, spark, dial, curves, ACTION_COLORS } from "../charts.js";
import { windowFrames } from "../data.js";
import { EX, ex } from "../explain.js";
import { CLR_LINE } from "../physics.js";
import { sound } from "../audio.js";

const VARIANTS = ["lv-resC-cal-L4-MV583-FEMSGH", "lv-resC-cal-L4-MV583-FEMSG", "lv-resC-cal-L4-MV583-FEMS", "lv-resC-cal-L4-MV583-FE", "lv-resC-cal-L4-MV583", "lv-resC-cal-L4", "living"];

const panel = (title, info, ...body) => h("section", { class: "panel" },
  h("div", { class: "panel-h" }, h("h3", {}, title), h("span", { class: "spacer" }), info ? infoBtn(ex(info).title, ex(info).html) : null),
  h("div", { class: "panel-b" }, ...body));

export class Observatory {
  constructor(el, lab) {
    this.el = el; this.lab = lab;
    this.chartT = 0;
    this.hist = { energy: [], cohL: [], dec: [], eng: [] };
    this.kymoSpan = 6000;
    this.selCue = null; this.selSet = "A";
    this.build();
  }

  build() {
    const el = this.el;
    el.innerHTML = "";
    this.stage = h("div", { class: "obs-stage" });
    this.hudPhase = h("div", { class: "ph" }, "—");
    this.hudClock = h("div", { class: "hud-clock" }, "");
    this.hudLine = h("div", { class: "hud-line" });
    this.answer = h("div", { class: "answer-banner" }, h("div", { class: "small" }, "MOUTH"), h("div", { class: "big" }, "—"), h("div", { class: "small" }, ""));
    const tools = h("div", { class: "hud-tools" },
      this.btnGauge = h("button", { class: "btn sm on", title: "Phases relative to the senses' mean phase", onclick: () => this.toggle("gauge") }, "gauge"),
      this.btnEdges = h("button", { class: "btn sm", title: "Threads: all, strong, none", onclick: () => this.toggle("edges") }, "threads: all"),
      this.btnRotate = h("button", { class: "btn sm on", title: "Slow orbit", onclick: () => this.toggle("rotate") }, "orbit"),
      h("button", { class: "btn sm", title: "Save the loom as a PNG", onclick: () => this.snapshot() }, "save image"),
      infoBtn("Reading the loom", EX.loom.html));
    this.feed = h("div", { class: "feed" });
    this.hint = h("div", { class: "onboard", hidden: true },
      h("div", { class: "onboard-t" }, "A newborn organism"),
      h("p", {}, "It has never seen a cue. Its keys are random and its mouth says nothing yet. Pick a cue on the right and press ", h("b", {}, "Teach · reward"),
        " to give it one Gate episode, or ", h("b", {}, "Ask me"), " and be the world yourself. ", h("b", {}, "Train set"), " runs many episodes; raise the speed to watch it learn. Turn on sound (top right) to hear the registers."),
      h("button", { class: "btn sm", onclick: () => { this.hintClosed = true; this.hint.hidden = true; } }, "Got it"));
    this.stage.append(this.hint);
    this.stage.append(h("div", { class: "hud" }, h("div", { class: "hud-phase" }, this.hudPhase), this.hudClock, this.hudLine), tools, this.answer, this.feed,
      h("div", { class: "hud-legend" },
        h("span", {}, h("span", { class: "sw", style: { background: MODCSS.P } }), "senses P"),
        h("span", {}, h("span", { class: "sw", style: { background: MODCSS.H } }), "memory H"),
        h("span", {}, h("span", { class: "sw", style: { background: MODCSS.L } }), "mouth L"),
        h("span", {}, "hue = phase · glow = amplitude · click a register · shift-click to kick (live)")));
    this.tlCanvas = h("canvas");
    this.tlDetail = h("canvas");
    this.transport = h("div", { class: "transport" });
    const tl = h("section", { class: "panel obs-timeline" },
      h("div", { class: "panel-h" }, h("h3", {}, "Timeline"), h("span", { class: "sub", id: "tl-sub" }, ""), h("span", { class: "spacer" }), infoBtn(EX.phases.title, EX.phases.html)),
      h("div", { class: "timeline" }, this.tlCanvas, this.tlDetail, this.transport));
    this.kymoCv = h("canvas");
    this.kymo = new Kymo(this.kymoCv);
    const kspan = h("div", { class: "seg" }, ...[[2000, "20 tu"], [6000, "60 tu"], [20000, "200 tu"]].map(([v, l]) =>
      h("button", { class: v === this.kymoSpan ? "on" : "", onclick: (e) => { this.kymoSpan = v; [...e.target.parentNode.children].forEach((b) => b.classList.toggle("on", b === e.target)); } }, l)));
    const kp = h("section", { class: "panel chart-panel" },
      h("div", { class: "panel-h" }, h("h3", {}, "Piano roll"), h("span", { class: "sub" }, "all 64 units · hue phase · light amplitude"), h("span", { class: "spacer" }), kspan, infoBtn(EX.kymo.title, EX.kymo.html)),
      h("div", { class: "panel-b", style: { flex: 1, display: "flex", minHeight: 0 } }, this.kymoCv));
    this.raceCv = h("canvas"); this.mouthCv = h("canvas");
    const rp = h("section", { class: "panel chart-panel" },
      h("div", { class: "panel-h" }, h("h3", {}, "Race"), h("span", { class: "sub" }, "register amplitudes"), h("span", { class: "spacer" }), infoBtn(EX.race.title, EX.race.html)),
      h("div", { class: "panel-b", style: { flex: 1, display: "grid", gridTemplateRows: "minmax(0,1fr) auto minmax(0,1fr)", gap: "4px", minHeight: 0 } },
        this.raceCv,
        h("div", { class: "panel-h", style: { padding: "0", minHeight: "16px" } }, h("h3", {}, "Mouth"), h("span", { class: "chart-legend" }, ...ACTION_COLORS.map((c, a) => h("span", { style: { color: c } }, `● a${a}`))), h("span", { class: "spacer" }), infoBtn(EX.mouth.title, EX.mouth.html)),
        this.mouthCv));
    // side
    this.epBox = h("div", { class: "episode-card" });
    this.statBox = h("div", { class: "stat-grid" });
    this.ctlBox = h("div", { class: "controls" });
    this.side = h("div", { class: "obs-side" },
      panel("Episode", "phases", this.epBox),
      panel("Observables", "observables", this.statBox),
      h("section", { class: "panel" }, h("div", { class: "panel-h" }, h("h3", { id: "ctl-title" }, "Play"), h("span", { class: "spacer" }), infoBtn(EX.organism.title, EX.organism.html)), h("div", { class: "panel-b" }, this.ctlBox)));
    el.append(h("div", { class: "obs" }, this.stage, tl, h("div", { class: "obs-bottom" }, kp, rp), this.side));
    this.o3d = new Organism3D(this.stage);
    this.buildStats();
    // pointer
    const cv = this.o3d.renderer.domElement;
    cv.addEventListener("pointermove", (e) => this.hover(e));
    cv.addEventListener("pointerleave", () => { tip(null); this.o3d.hover = -1; });
    cv.addEventListener("click", (e) => this.click(e));
    this.tlCanvas.addEventListener("click", (e) => this.seekTimeline(e));
    window.addEventListener("keydown", (e) => this.key(e));
  }

  key(e) {
    if (this.el.hidden || /INPUT|SELECT|TEXTAREA/.test(document.activeElement?.tagName || "")) return;
    const s = this.scope;
    if (!s) return;
    const go = (d) => { const ep = s.episode || s.episodes[s.episodes.length - 1]; const t = s.episodes.find((x) => x.k === (ep ? ep.k + d : 0)); if (t) s.seek(t.t0); };
    if (e.key === " ") { e.preventDefault(); if (s.kind === "replay") s.playing = !s.playing; else s.send({ cmd: s.status.paused ? "resume" : "pause" }); }
    else if (e.key === "ArrowRight" && s.kind === "replay") go(1);
    else if (e.key === "ArrowLeft" && s.kind === "replay") go(-1);
    else if (e.key === "g") this.toggle("gauge");
    else if (e.key === "t") this.toggle("edges");
    else if (e.key === "o") this.toggle("rotate");
    else if (e.key === "Escape") this.lab.select(-1);
  }

  snapshot() {
    this.o3d.render();                                  // draw now so the buffer holds this frame
    const url = this.o3d.renderer.domElement.toDataURL("image/png");
    const s = this.scope, t = s.frame ? Math.round(s.frame.t) : 0;
    const a = document.createElement("a");
    a.href = url;
    a.download = `loom-${s.kind === "replay" ? (s.runId || "run") : "live"}-t${t}.png`;
    document.body.append(a); a.click(); a.remove();
  }

  toggle(what) {
    const o = this.o3d;
    if (what === "gauge") { o.gauge = !o.gauge; this.btnGauge.classList.toggle("on", o.gauge); }
    if (what === "edges") { o.showEdges = { all: "strong", strong: "none", none: "all" }[o.showEdges]; this.btnEdges.textContent = `threads: ${o.showEdges}`; }
    if (what === "rotate") { o.controls.autoRotate = !o.controls.autoRotate; this.btnRotate.classList.toggle("on", o.controls.autoRotate); }
  }

  onScope(scope) {
    this.scope = scope;
    this.hist = { energy: [], cohL: [], dec: [], eng: [] };
    if (this.offMeta) this.offMeta();
    const setOrg = () => { if (scope.org) this.o3d.setOrganism(scope.org); this.o3d.selected = this.lab.selectedRegister; };
    this.offMeta = scope.on("meta", setOrg);
    if (scope.org) setOrg();
    $("#ctl-title", this.el).textContent = scope.kind === "live" ? "Play with the organism" : "Replay";
    if (scope.kind === "live") this.buildLiveControls(); else this.buildReplayControls();
  }
  onSelect(r) { this.o3d.selected = r; }
  show() { this.o3d.resize(); }

  // ---------------------------------------------------------------- pointer
  unitInfo(k) {
    const s = this.scope, d = s.d, org = s.org;
    if (!d) return "";
    const mod = k < 16 ? "senses P" : k < 32 ? "mouth L" : "memory H";
    const r = org.regOf[k];
    let html = `<b>unit ${k}</b> · ${mod}${r >= 0 ? ` · register ${r}` : ` · site ${k % 16}`}<br>`;
    html += `amplitude <span class="mono">${fmt(d.amp[k], 3)}</span> · phase <span class="mono">${fmt(this.o3d.gauge ? d.rel[k] : d.ph[k], 2)}</span> rad`;
    if (r >= 0) html += `<br>drive from the senses <span class="mono">${fmt(d.drive[r], 2)}</span> · register amplitude <span class="mono">${fmt(d.regAmp[r], 3)}</span> · pair coherence <span class="mono">${fmt(d.regCoh[r], 2)}</span>`;
    const seg = s.segment;
    if (k < 16 && seg && seg.mask) html += `<br>${seg.mask[k] ? `clamped by the cue (phase <span class="mono">${fmt(seg.cue[k], 2)}</span>)` : "masked: free this presentation"}`;
    if (seg && seg.mu && r >= 0 && seg.mu[r] < -0.5) html += `<br>quenched (μ offset ${fmt(seg.mu[r], 1)})`;
    return html;
  }
  hover(e) {
    const r = e.target.getBoundingClientRect();
    const k = this.o3d.pick(e.clientX - r.left, e.clientY - r.top);
    this.o3d.hover = k;
    tip(k >= 0 ? this.unitInfo(k) : null, e.clientX, e.clientY);
  }
  click(e) {
    const r = e.target.getBoundingClientRect();
    const k = this.o3d.pick(e.clientX - r.left, e.clientY - r.top);
    if (k < 0) { this.lab.select(-1); return; }
    if (e.shiftKey && this.scope.kind === "live") {
      this.scope.send({ cmd: "kick", unit: k, amp: 1.2, phase: Math.random() * Math.PI * 2 });
      toast(`Kicked unit ${k}: a perturbation of amplitude 1.2 at a random phase.`);
      return;
    }
    const reg = this.scope.org.regOf[k];
    this.lab.select(reg >= 0 && reg !== this.lab.selectedRegister ? reg : -1);
  }
  seekTimeline(e) {
    const s = this.scope;
    if (s.kind !== "replay") return;
    const r = this.tlCanvas.getBoundingClientRect();
    s.seek(s.tStart + ((e.clientX - r.left) / r.width) * (s.tEnd - s.tStart));
  }

  // ---------------------------------------------------------------- observables
  buildStats() {
    const mk = (key, label, info) => {
      const v = h("div", { class: "v" }, "–"), cv = h("canvas");
      const el = h("div", { class: "stat", title: "click for its definition", onclick: () => { const x = ex(info); explain(x.title, x.html); } }, h("div", { class: "k" }, label), v, cv);
      this.statBox.append(el);
      return { v, cv };
    };
    this.st = {
      energy: mk("energy", "Energy H", "energy"),
      cohL: mk("cohL", "Senses follow the cue", "senses"),
      dec: mk("dec", "Mouth decision", "mouth"),
      eng: mk("eng", "Winner amplitude", "race"),
      reward: mk("reward", "Reward rate", "reward"),
      carved: mk("carved", "Registers carved", "carved"),
      iphase: mk("iphase", "I_phase", "canon"),
      npd: mk("npd", "NPD (canon)", "canon"),
      clr: mk("clr", "Strong bonds > 4/r*", "clr"),
      rank: mk("rank", "Effective rank", "spectrum"),
      lock: mk("lock", "Register lock", "canon"),
      key: mk("key", "Key match (cue)", "keymatch"),
    };
  }
  updateStats() {
    const s = this.scope, d = s.d;
    if (!d) return;
    const H = this.hist, push = (a, x) => { a.push(x); if (a.length > 240) a.shift(); };
    // the senses' agreement with the presented cue (over its clamped sites; null when no cue is clamped)
    const sg = this.cueSegment(), ph = d.ph;
    let follow = null;
    if (sg && sg.cue && sg.mask && s.segment && s.segment.cue) {
      let x = 0, y = 0, n = 0;
      for (let j = 0; j < 16; j++) if (sg.mask[j]) { x += Math.cos(ph[j] - sg.cue[j]); y += Math.sin(ph[j] - sg.cue[j]); n++; }
      follow = n ? Math.hypot(x, y) / n : null;
    }
    push(H.energy, d.energy); push(H.cohL, follow); push(H.dec, Math.max(...d.mouth)); push(H.eng, d.regAmp[d.winner]);
    const st = this.st;
    st.energy.v.textContent = fmt(d.energy, 1); spark(st.energy.cv, H.energy, { color: "#82a8ff" });
    st.cohL.v.textContent = follow == null ? "no cue" : fmt(follow, 2); spark(st.cohL.cv, H.cohL, { color: MODCSS.P, min: 0, max: 1 });
    st.dec.v.textContent = `${fmt(Math.max(...d.mouth), 2)} · a${d.action}`; spark(st.dec.cv, H.dec, { color: MODCSS.L, min: 0, max: 1 });
    st.eng.v.textContent = `${fmt(d.regAmp[d.winner], 2)} · r${d.winner}`; spark(st.eng.cv, H.eng, { color: MODCSS.H, min: 0, max: 1.8 });
    const eps = s.kind === "replay" ? s.episodes.slice(0, s.lastLE(s.episodes, s.frame.t) + 1) : s.episodes;   // no look-ahead
    const n = eps.length;
    const train = eps.filter((e) => e.mode === "train" && e.reward != null);
    const rr = [];
    for (let i = 0; i < train.length; i++) {
      const w = train.slice(Math.max(0, i - 23), i + 1);
      rr.push(w.filter((e) => e.reward).length / w.length);
    }
    st.reward.v.textContent = rr.length ? fmt(rr[rr.length - 1], 2) : "–"; spark(st.reward.cv, rr.slice(-200), { color: MODCSS.good, min: 0, max: 1, line: 0.25 });
    const carved = eps.map((e) => (e.registers ? e.registers.filter((r) => r.carved).length : null)).slice(-200);
    st.carved.v.textContent = carved.length ? String(carved[carved.length - 1]) : "–"; spark(st.carved.cv, carved, { color: MODCSS.H, min: 0, max: 16, fill: false });
    const obs = (k, f = (x) => x) => eps.slice(-200).map((e) => { const o = e.obs || {}; const c = o.canon || {}; const v = o[k] ?? c[k]; return v == null ? null : f(v); });
    const ip = obs("full_I_phase"), np = obs("full_NPD"), lk = obs("hidden_block_lock");
    const cl = eps.slice(-200).map((e) => (e.obs && (e.obs.clr_strong_above ?? (e.obs.clr && e.obs.clr.strong_above_line))) ?? null);
    const rk = eps.slice(-200).map((e) => (e.obs && (e.obs.eff_rank ?? (e.obs.structural && e.obs.structural.full_effective_rank))) ?? null);
    const last = (a) => { for (let i = a.length - 1; i >= 0; i--) if (a[i] != null) return a[i]; return null; };
    st.iphase.v.textContent = fmt(last(ip), 3); spark(st.iphase.cv, ip, { color: "#c58bff" });
    st.npd.v.textContent = last(np) == null ? "–" : String(last(np)); spark(st.npd.cv, np, { color: "#c58bff", fill: false });
    st.clr.v.textContent = fmt(last(cl), 2); spark(st.clr.cv, cl, { color: MODCSS.gold, min: 0, max: 1 });
    st.rank.v.textContent = fmt(last(rk), 1); spark(st.rank.cv, rk.filter((x) => x != null), { color: "#82a8ff", fill: false });
    st.lock.v.textContent = fmt(last(lk), 2); spark(st.lock.cv, lk, { color: MODCSS.H, min: 0, max: 1 });
    const ep = s.episode;
    const km = ep && ep.obs && ep.obs.key_match;
    st.key.v.textContent = km ? `${fmt(Math.max(...km), 2)} · r${km.indexOf(Math.max(...km))}` : "–";
    spark(st.key.cv, km || [], { color: MODCSS.P, min: 0, max: 1, fill: true });
    void n;
  }

  // ---------------------------------------------------------------- the episode card
  updateEpisode() {
    const s = this.scope, d = s.d, ep = s.episode, box = this.epBox;
    const seg = this.cueSegment();
    const cueTxt = ep && ep.cue != null ? `cue ${ep.cue}` : seg && seg.cue ? "a pattern" : "no cue";
    if (!this._epEls) {
      this._epEls = {
        title: h("div", { class: "ep-title" }, "—"),
        chips: h("div", { class: "ep-row" }),
        dial: h("canvas", { class: "cue-dial" }),
        cueInfo: h("div", { style: { display: "grid", gap: "3px", fontSize: "12px", color: "var(--text-2)" } }),
        mouth: h("div", { class: "mouth-bars" }, ...[0, 1, 2, 3].map((a) => h("div", { class: "mouth-bar" }, h("div", { class: "bar" }, h("i")), `a${a}`))),
        writes: h("div", { class: "ep-row", style: { fontSize: "11.5px", color: "var(--dim)" } }),
      };
      const E = this._epEls;
      box.append(E.title, E.chips, h("div", { class: "ep-row", style: { gap: "12px", flexWrap: "nowrap" } }, E.dial, E.cueInfo), E.mouth, E.writes);
    }
    const E = this._epEls;
    E.title.textContent = ep ? `Episode ${ep.k}` : "Between episodes";
    E.chips.innerHTML = "";
    if (ep) {
      E.chips.append(h("span", { class: "chip" }, ep.mode || "—"));
      if (ep.teach) E.chips.append(h("span", { class: "chip" }, ep.teach));
      if (ep.reward != null) E.chips.append(h("span", { class: `chip ${ep.reward ? "good" : "bad"}` }, h("i"), ep.reward ? "rewarded" : "not rewarded"));
      if (ep.gate && Object.keys(ep.gate).length) E.chips.append(h("span", { class: "chip gold" }, Object.keys(ep.gate).join(" ").replaceAll("eg_", "gate ")));
    }
    if (seg && seg.cue) dial(E.dial, seg.cue, { mask: seg.mask, ref: this.o3d.gauge ? d.psi : 0 });
    else dial(E.dial, new Array(16).fill(0), { mask: new Array(16).fill(0) });
    const routed = ep && ep.register != null ? ep.register : d.winner;
    E.cueInfo.innerHTML = "";
    put(E.cueInfo,
      h("div", {}, h("b", { style: { color: "var(--P)" } }, cueTxt), seg && seg.mask ? ` · ${seg.mask.filter(Boolean).length}/16 sites shown` : ""),
      h("div", {}, "engaged ", h("b", { style: { color: "var(--H)" } }, `register ${d.winner}`), ` (amp ${fmt(d.regAmp[d.winner], 2)})`),
      ep && ep.register != null ? h("div", {}, "routed to ", h("b", {}, `r${routed}`), ep.to != null && ep.to !== ep.register ? ` → refiled r${ep.to}` : "") : null,
      ep && ep.correct != null ? h("div", {}, "the world's rule: ", h("b", { style: { color: ACTION_COLORS[ep.correct] } }, `a${ep.correct}`)) : null,
      ep && ep.action != null ? h("div", {}, "it answered ", h("b", { style: { color: ACTION_COLORS[ep.action] } }, `a${ep.action}`)) : null);
    [...E.mouth.children].forEach((el, a) => {
      el.querySelector("i").style.height = `${clamp(d.mouth[a], 0, 1) * 100}%`;
      el.querySelector("i").style.background = `linear-gradient(0deg, ${ACTION_COLORS[a]}55, ${ACTION_COLORS[a]})`;
      el.classList.toggle("win", a === d.action);
      el.classList.toggle("correct", ep != null && a === ep.correct);
    });
    E.writes.textContent = ep && ep.events ? `events: ${[...new Set(ep.events)].join(", ")}` : "";
  }
  cueSegment() {
    const s = this.scope, ep = s.episode;
    if (s.segment && s.segment.cue) return s.segment;
    if (!ep) return null;
    for (let i = s.segments.length - 1; i >= 0; i--) {
      const g = s.segments[i];
      if (g.t0 < ep.t0) break;
      if (g.cue && g.t0 <= s.frame.t) return g;
    }
    return null;
  }

  // ---------------------------------------------------------------- live controls
  buildLiveControls() {
    const s = this.scope, box = this.ctlBox;
    box.innerHTML = "";
    const speedFmt = (v) => (v >= 2.99 ? "max" : `${fmt(Math.pow(10, v), Math.pow(10, v) < 1 ? 2 : 1)} tu/s`);
    this.pauseBtn = h("button", { class: "btn", onclick: () => s.send({ cmd: s.status.paused ? "resume" : "pause" }) }, "Pause");
    this.speed = slider({ name: "Speed", min: -0.6, max: 3, step: 0.01, value: Math.log10(3), fmt: speedFmt,
      hint: "organism time per second (1 tu = 100 steps); a presentation is about 33 tu",
      onchange: (v) => s.send({ cmd: "speed", value: v >= 2.99 ? 0 : Math.pow(10, v) }) });
    this.progress = h("div", { class: "hud-clock" }, "");
    box.append(h("div", { class: "row" }, this.pauseBtn,
      h("button", { class: "btn", title: "Stop the program after this episode", onclick: () => s.send({ cmd: "stop" }) }, "Stop"),
      h("button", { class: "btn bad", title: "Abort now (the organism keeps its state)", onclick: () => s.send({ cmd: "abort" }) }, "Abort")), this.speed, this.progress);
    // cue picker
    this.setTabs = h("div", { class: "seg" });
    this.cueGrid = h("div", { class: "cue-grid" });
    box.append(h("h4", {}, "Cues"), this.setTabs, this.cueGrid);
    const act = (cmd, extra = {}) => { if (this.selCue == null) return toast("Pick a cue first."); s.send({ cmd, cue: this.selCue, ...extra }); };
    this.askBox = h("div", { class: "ask-box", hidden: true });
    box.append(h("div", { class: "row" },
      h("button", { class: "btn", title: "A frozen read: present the cue, no writes", onclick: () => act("look") }, "Look"),
      h("button", { class: "btn", title: "One Gate episode: reward only (W1 bandit)", onclick: () => act("teach", { teach: "bandit" }) }, "Teach · reward"),
      h("button", { class: "btn", title: "One supervised episode: the correct code is the target", onclick: () => act("teach", { teach: "supervised" }) }, "Teach · answer"),
      h("button", { class: "btn primary", title: "You are the world: it answers, you reward it or not", onclick: () => act("ask") }, "Ask me")), this.askBox);
    // the cue designer: drag a site's dot around the ring to set its phase; click the centre to toggle a site's mask
    this.design = { ph: Array.from({ length: 16 }, () => Math.random() * 2 * Math.PI - Math.PI), mask: new Array(16).fill(true) };
    const dz = h("canvas", { style: { width: "150px", height: "150px", cursor: "grab", flex: "none" } });
    const drawDesign = () => dial(dz, this.design.ph, { mask: this.design.mask, label: "your cue" });
    let drag = -1;
    const siteAt = (e) => {
      const r = dz.getBoundingClientRect(), x = e.clientX - r.left - r.width / 2, y = e.clientY - r.top - r.height / 2;
      const ang = Math.atan2(y, x);
      return Math.round((((ang + Math.PI / 2) / (2 * Math.PI)) * 16 + 16)) % 16;
    };
    dz.addEventListener("pointerdown", (e) => { drag = siteAt(e); dz.setPointerCapture(e.pointerId); });
    dz.addEventListener("pointermove", (e) => {
      if (drag < 0) return;
      const r = dz.getBoundingClientRect(), x = e.clientX - r.left - r.width / 2, y = e.clientY - r.top - r.height / 2;
      this.design.ph[drag] = Math.atan2(-y, x);
      drawDesign();
    });
    dz.addEventListener("pointerup", () => (drag = -1));
    dz.addEventListener("dblclick", (e) => { const j = siteAt(e); this.design.mask[j] = !this.design.mask[j]; drawDesign(); });
    const sendDesign = (cmd) => s.send({ cmd, phases: this.design.ph, mask: this.design.mask.map((m) => (m ? 1 : 0)) });
    box.append(h("h4", {}, "Draw a cue"),
      h("div", { class: "row", style: { flexWrap: "nowrap", alignItems: "flex-start" } }, dz,
        h("div", { style: { display: "grid", gap: "6px" } },
          h("div", { class: "widget-note" }, "Drag a dot to set that site's phase; double-click to mask it."),
          h("div", { class: "row" },
            h("button", { class: "btn sm", onclick: () => { this.design.ph = this.design.ph.map(() => Math.random() * 2 * Math.PI - Math.PI); drawDesign(); } }, "random"),
            h("button", { class: "btn sm", title: "Start from the selected cue's pattern", onclick: () => { const w = s.meta && s.meta.world; if (w && this.selCue != null) { this.design.ph = w.cue_codes[this.selCue].slice(); drawDesign(); } } }, "from the cue")),
          h("div", { class: "row" },
            h("button", { class: "btn sm", onclick: () => sendDesign("custom") }, "Look"),
            h("button", { class: "btn sm primary", onclick: () => sendDesign("ask") }, "Ask me")))));
    requestAnimationFrame(drawDesign);
    // programs
    const setSel = h("select", {}, h("option", {}, "A"));
    const perCue = h("input", { type: "number", value: 12, min: 1, max: 200, style: { width: "64px" } });
    const teachSel = h("select", {}, h("option", { value: "bandit" }, "reward"), h("option", { value: "supervised" }, "answer"));
    this.setSel = setSel;
    box.append(h("h4", {}, "Programs"),
      h("div", { class: "row" }, setSel, perCue, h("span", { class: "hud-clock" }, "per cue"), teachSel),
      h("div", { class: "row" },
        h("button", { class: "btn", onclick: () => s.send({ cmd: "train", set: setSel.value, per_cue: +perCue.value, teach: teachSel.value }) }, "Train set"),
        h("button", { class: "btn", onclick: () => s.send({ cmd: "evaluate", set: setSel.value, reps: 4 }) }, "Evaluate"),
        h("button", { class: "btn", onclick: () => s.send({ cmd: "rest", steps: 2000 }) }, "Rest 20 tu"),
        h("button", { class: "btn", title: "Kill and restart: a fresh state, the same couplings", onclick: () => s.send({ cmd: "restart" }) }, "Restart")));
    const reviseSel = h("select", {}, ...[0, 1, 2, 3].map((a) => h("option", { value: a }, `→ a${a}`)));
    box.append(h("div", { class: "row" }, h("button", { class: "btn", onclick: () => act("revise", { action: +reviseSel.value }) }, "Revise the cue's rule"), reviseSel));
    // physics + mechanisms
    const st = s.status || {}, ph = st.phys || { T: 0.05, clamp: 6, lam: 4 }, mech = st.mech || {};
    const send = (param) => (v) => s.send({ cmd: "set", param, value: v });
    box.append(h("h4", {}, "Physics"),
      slider({ name: "Temperature T", min: 0.002, max: 0.2, step: 0.002, value: ph.T, fmt: (v) => fmt(v, 3), hint: "the noise; canon 0.05", onchange: send("T") }),
      slider({ name: "Clamp strength", min: 0, max: 12, step: 0.1, value: ph.clamp, fmt: (v) => fmt(v, 1), hint: "how hard the world holds the senses; canon 6", onchange: send("clamp") }),
      slider({ name: "Inhibition λ", min: 0, max: 6, step: 0.1, value: ph.lam, fmt: (v) => fmt(v, 1), hint: "between registers; derived λ* = 4 (Euler breaks from 6)", onchange: send("lam") }));
    this.mechBox = h("div", { class: "controls" });
    box.append(h("h4", {}, "Self-moving (11.41–11.43)"), this.mechBox);
    this.renderMech(mech);
    // new organism
    const seed = h("input", { type: "number", value: (s.session && s.session.cfg && s.session.cfg.seed) || 191, style: { width: "80px" } });
    const variant = h("select", {}, ...VARIANTS.map((v) => h("option", { value: v }, v.replace("lv-resC-cal-L4-MV583-", "").replace("lv-resC-cal-L4", "L4"))));
    const world = h("select", {}, ...["bandit", "chain", "G1", "G2", "similar"].map((w) => h("option", { value: w }, w)));
    box.append(h("h4", {}, "A new organism"), h("div", { class: "row" }, seed, variant, world,
      h("button", { class: "btn", onclick: () => { s.send({ cmd: "new", seed: +seed.value, variant: variant.value, world: world.value }); toast("A new organism is being grown."); } }, "Grow")));
    // wiring
    if (this.offs) this.offs.forEach((f) => f());
    this.offs = [
      s.on("session", () => this.renderCues()),
      s.on("meta", () => this.renderCues()),
      s.on("status", (d) => this.onStatus(d)),
      s.on("ask", (d) => this.onAsk(d)),
      s.on("progress", (d) => { this.progress.textContent = `${d.program}: ${d.done} / ${d.of}`; }),
      s.on("evaluation", (d) => toast(`Evaluation of ${d.set}: ${fmt(d.accuracy, 2)} correct (frozen reads).`, "good")),
    ];
    this.renderCues();
    this.onStatus(s.status || {});
  }
  renderMech(mech) {
    const s = this.scope, box = this.mechBox;
    box.innerHTML = "";
    if (!mech.available) { box.append(h("div", { class: "widget-note" }, "This organism has no self-moving hooks (grow a FEMSGH organism to switch them on).")); return; }
    const m = (k, v) => s.send({ cmd: "mech", [k]: v });
    box.append(
      slider({ name: "Adaptation κ", min: 0, max: 1, step: 0.01, value: mech.kappa, fmt: (v) => fmt(v, 2), hint: "excitability fatigue; derived κ* = 0.65", onchange: (v) => m("kappa", v) }),
      slider({ name: "Relay gain", min: 0, max: 10, step: 0.1, value: mech.relay_gain, fmt: (v) => fmt(v, 1), hint: "the mouth's pattern driving the senses after recall", onchange: (v) => m("relay_gain", v) }),
      slider({ name: "Beat length", min: 0, max: 1600, step: 20, value: mech.relay_steps, fmt: (v) => `${v} steps`, onchange: (v) => m("relay_steps", v) }),
      h("div", { class: "row" },
        h("button", { class: `btn sm ${mech.relay_clamp ? "on" : ""}`, onclick: () => m("relay_clamp", !mech.relay_clamp) }, "clamp kept"),
        h("button", { class: `btn sm ${mech.relay_cancel ? "on" : ""}`, onclick: () => m("relay_cancel", !mech.relay_cancel) }, "cancel motor (11.43)"),
        infoBtn(EX.selfmoving.title, EX.selfmoving.html)));
    this._mechSig = JSON.stringify(mech);
  }
  renderCues() {
    const s = this.scope;
    if (!s.meta || !s.meta.world) return;
    const w = s.meta.world, sets = Object.keys(w.sets);
    if (!sets.includes(this.selSet)) this.selSet = sets[0];
    this.setTabs.innerHTML = "";
    for (const name of sets) this.setTabs.append(h("button", { class: name === this.selSet ? "on" : "", onclick: () => { this.selSet = name; this.renderCues(); } }, name));
    if (this.setSel) { this.setSel.innerHTML = ""; for (const n of sets) this.setSel.append(h("option", { value: n }, n)); this.setSel.value = this.selSet; }
    this.cueGrid.innerHTML = "";
    for (const c of w.sets[this.selSet]) {
      const cv = h("canvas");
      const b = h("button", { class: `cue-btn ${c === this.selCue ? "sel" : ""}`, title: `cue ${c}: the world rewards a${w.rule[c]}`, onclick: () => { this.selCue = c; this.renderCues(); } }, cv, h("span", {}, `${c}→a${w.rule[c]}`));
      this.cueGrid.append(b);
      requestAnimationFrame(() => {
        const ctx = cv.getContext("2d"); cv.width = 64; cv.height = 34;
        w.cue_codes[c].forEach((p, j) => { ctx.fillStyle = phaseCSS(p, 1); ctx.fillRect(j * 4, 0, 4, 34); });
      });
    }
  }
  onStatus(st) {
    if (!this.pauseBtn || this.scope.kind !== "live") return;
    this.pauseBtn.textContent = st.paused ? "Resume" : "Pause";
    const sig = JSON.stringify(st.mech || {});
    if (st.mech && sig !== this._mechSig) this.renderMech(st.mech);
    if (!st.program) this.progress.textContent = st.queue && st.queue.length ? `queued: ${st.queue.join(", ")}` : "";
    if (!st.pending) this.askBox.hidden = true;
  }
  onAsk(d) {
    const s = this.scope;
    this.askBox.hidden = false;
    this.askBox.innerHTML = "";
    this.askBox.append(h("div", { class: "q" }, `It answers `, h("b", { style: { color: ACTION_COLORS[d.action] } }, `a${d.action}`), d.cue != null ? ` to cue ${d.cue}.` : "."),
      h("div", { class: "widget-note" }, d.correct != null ? `The world's rule is a${d.correct}. You are the teacher: reward what you choose.` : "You are the teacher."),
      h("div", { class: "row" },
        h("button", { class: "btn good", onclick: () => { s.send({ cmd: "judge", reward: true }); this.askBox.hidden = true; sound.reward(); } }, "Reward"),
        h("button", { class: "btn bad", onclick: () => { s.send({ cmd: "judge", reward: false }); this.askBox.hidden = true; sound.failure(); } }, "No reward")));
  }

  // ---------------------------------------------------------------- replay controls
  buildReplayControls() {
    const s = this.scope, box = this.ctlBox;
    box.innerHTML = "";
    if (this.offs) this.offs.forEach((f) => f());
    this.offs = [];
    const m = s.manifest || {};
    this.playBtn = h("button", { class: "btn primary", onclick: () => { s.playing = !s.playing; this.playBtn.textContent = s.playing ? "Pause" : "Play"; } }, "Play");
    const sp = slider({ name: "Speed", min: -0.5, max: 3, step: 0.01, value: 1, fmt: (v) => `${fmt(Math.pow(10, v), 1)} tu/s`, oninput: (v) => (s.speed = Math.pow(10, v)) });
    s.speed = 10;
    const epIn = h("input", { type: "number", min: 0, value: 0, style: { width: "80px" } });
    const go = (k) => { const e = s.episodes.find((x) => x.k === k); if (e) s.seek(e.t0); };
    box.append(h("div", { class: "row" }, this.playBtn,
      h("button", { class: "btn", title: "Previous episode", onclick: () => { const e = s.episode; go(e ? e.k - 1 : 0); } }, "◀ ep"),
      h("button", { class: "btn", title: "Next episode", onclick: () => { const e = s.episode; go(e ? e.k + 1 : 0); } }, "ep ▶"),
      epIn, h("button", { class: "btn", onclick: () => go(+epIn.value) }, "Go")), sp,
      h("dl", { class: "kv" },
        h("dt", {}, "run"), h("dd", { title: m.id }, m.title || s.runId),
        h("dt", {}, "track"), h("dd", {}, s.meta ? s.meta.label : ""),
        h("dt", {}, "episodes"), h("dd", {}, String(s.episodes.length)),
        h("dt", {}, "organism time"), h("dd", {}, fmtTime(s.tEnd - s.tStart)),
        h("dt", {}, "frames"), h("dd", {}, `${s.nFrames} (every ${m.stride} steps)`),
        h("dt", {}, "status"), h("dd", {}, m.status || "")));
    if (m.tracks && m.tracks.length > 1) {
      const sel = h("select", {}, ...m.tracks.map((t) => h("option", { value: t.k, selected: t.k === s.track }, `${t.k}: ${t.label}`)));
      sel.onchange = () => this.lab.openRun(s.runId, +sel.value);
      box.append(h("h4", {}, "Organisms in this run"), sel);
    }
    this.learnCv = h("canvas", { style: { width: "100%", height: "120px", cursor: "pointer" } });
    box.append(h("h4", {}, "Learning in this life"), this.learnCv, h("div", { class: "widget-note" }, "green: reward rate of training episodes (window 24) · dots: evaluations (frozen reads) · click to jump"));
    this.learnCv.addEventListener("click", (ev) => {
      const r = this.learnCv.getBoundingClientRect(), c = this.curveData;
      if (!c || !c.reward.length) return;
      const k0 = 0, k1 = s.episodes.length ? s.episodes[s.episodes.length - 1].k : 1;
      const k = Math.round(k0 + ((ev.clientX - r.left - 34) / (r.width - 44)) * (k1 - k0));
      const e = s.episodes.find((x) => x.k >= k);
      if (e) s.seek(e.t0);
    });
    api(`${s.base}/curve`).then((c) => { this.curveData = c; });
    if (m.results) box.append(h("h4", {}, "Results"), h("pre", { class: "file", style: { maxHeight: "220px" } }, JSON.stringify(m.results, null, 1).slice(0, 6000)));
    box.append(h("div", { class: "widget-note" }, "keys: space play/pause · ← → episodes · g gauge · t threads · o orbit"),
      h("button", { class: "btn", onclick: () => this.lab.goLive() }, "Back to the live organism"));
    this.offs.push(s.on("ended", () => (this.playBtn.textContent = "Play")));
  }
  drawLearning() {
    const s = this.scope, c = this.curveData;
    if (!c || !this.learnCv) return;
    const k1 = s.episodes.length ? s.episodes[s.episodes.length - 1].k : 1;
    curves(this.learnCv, [{ pts: c.reward, color: MODCSS.good }, { pts: c.evals.filter((e) => e.k != null).map((e) => [e.k, e.acc]), color: MODCSS.gold, dots: true, width: 0.01 }],
      { yr: [0, 1], xr: [0, k1], cursor: s.episode ? s.episode.k : null, marks: [{ x: 0.25 * k1, color: "rgba(0,0,0,0)" }] });
  }

  // ---------------------------------------------------------------- per frame
  frame(dt) {
    const s = this.scope;
    if (!s || !s.ready || !s.d) return;
    if (this.o3d.org !== s.org) this.o3d.setOrganism(s.org);
    this.o3d.update(s, dt);
    this.o3d.render();
    const f = s.frame, d = s.d;
    const phase = f.phase || "free";
    this.hudPhase.innerHTML = `<span style="color:${PHASE_COLOR[phase] || "#fff"}">${PHASE_NAMES[phase] || phase}</span>${phase === "learn+" ? "<em>toward</em>" : phase === "learn-" ? "<em>away</em>" : f.mode ? `<em>${f.mode}</em>` : ""}`;
    this.hudClock.textContent = `t = ${fmtTime(f.t)} · ${Math.round(f.t)} steps${s.episode ? ` · episode ${s.episode.k}` : ""}`;
    const big = this.answer.children[1], sm = this.answer.children[2];
    big.textContent = `a${d.action}`;
    big.style.color = ACTION_COLORS[d.action];
    big.style.opacity = clamp((Math.max(...d.mouth) - 0.25) / 0.6, 0.15, 1);
    sm.textContent = `agreement ${fmt(Math.max(...d.mouth), 2)}`;
    this.chartT += dt;
    if (this.chartT > 0.09) {
      this.chartT = 0;
      this.drawCharts();
      this.updateEpisode();
      this.updateStats();
    }
  }
  updateFeed() {
    const s = this.scope, now = s.frame.t;
    this.hint.hidden = this.hintClosed || s.kind !== "live" || s.episodes.length > 0;
    let i = s.lastLE ? s.lastLE(s.episodes, now) : s.episodes.length - 1;
    if (i >= 0 && s.episodes[i].t1 > now) i--;
    const key = `${i}:${s.episodes.length}`;
    if (key === this._feedKey) return;
    this._feedKey = key;
    this.feed.innerHTML = "";
    for (let j = Math.max(0, i - 5); j <= i; j++) {
      const e = s.episodes[j];
      if (!e) continue;
      const gate = e.gate ? Object.keys(e.gate).map((g) => ({ eg_opened: "memory revised", eg_held: "held by the gate", eg_refiled: "collision refiled", eg_refile_none: "refiled nowhere" }[g] || g)).join(", ") : "";
      const ev = e.events || [];
      const extra = [gate, ev.includes("merge") ? "duplicates merged" : "", ev.includes("free") ? "a stale register freed" : ""].filter(Boolean).join(" · ");
      put(this.feed, h("div", { class: `feed-row ${e.reward == null ? "" : e.reward ? "ok" : "no"}`, style: { opacity: 0.35 + 0.65 * ((j - (i - 5)) / 6) } },
        h("span", { class: "mono" }, `ep ${e.k}`), h("span", {}, e.mode || ""),
        e.cue != null ? h("span", {}, `cue ${e.cue}`) : null,
        e.action != null ? h("span", { style: { color: ACTION_COLORS[e.action] } }, `→ a${e.action}`) : null,
        e.reward != null ? h("span", { class: "r" }, e.reward ? "✓" : "✗") : null,
        e.register != null ? h("span", { style: { color: "var(--H)" } }, `r${e.to != null && e.to !== e.register ? `${e.register}→${e.to}` : e.register}`) : null,
        extra ? h("span", { style: { color: "var(--gold)" } }, extra) : null));
    }
  }
  drawCharts() {
    const s = this.scope, f = s.frame, org = s.org;
    this.updateFeed();
    const now = f.t;
    // timeline
    let t0, t1;
    if (s.kind === "replay") { t0 = s.tStart; t1 = s.tEnd; } else { t1 = Math.max(now, s.ring.last); t0 = Math.max(s.ring.first, t1 - 30000); }
    const segs = s.segments, eps = s.episodes;
    timeline(this.tlCanvas, { segments: segs, episodes: eps, t0, t1, playheadT: now, liveEdge: s.kind === "live" });
    // the detail ribbon: the episodes around the playhead, where the protocol's phases can be read
    const ci = s.lastLE(eps, now);
    const ea = eps[Math.max(0, ci - 2)], eb = eps[Math.min(eps.length - 1, ci + 1)];
    let d0 = ea ? ea.t0 : now - 6000, d1 = eb && Number.isFinite(eb.t1) ? eb.t1 : now + 1000;
    if (s.kind === "live") d1 = Math.max(now, s.ring.last);
    if (d1 - d0 < 2000) d0 = d1 - 2000;
    timeline(this.tlDetail, { segments: segs.slice(Math.max(0, s.lastLE(segs, d0) - 1), s.lastLE(segs, d1) + 1), episodes: eps.slice(Math.max(0, ci - 3), ci + 3), t0: d0, t1: d1, playheadT: now });
    $("#tl-sub", this.el).textContent = s.kind === "replay" ? `the whole run · ${eps.length} episodes · click to seek · below: the episodes around the playhead` : "the last 300 tu · below: the current episodes";
    // transport line
    if (s.kind === "replay" && this.playBtn) { this.playBtn.textContent = s.playing ? "Pause" : "Play"; this.drawLearning(); }
    // kymograph
    const kt0 = now - this.kymoSpan;
    this.kymo.draw(windowFrames(s, kt0, now, 900), { gauge: this.o3d.gauge, playheadT: null });
    // race + mouth over the episode
    const ep = s.episode;
    let a = ep ? ep.t0 : now - 3400, b = ep && Number.isFinite(ep.t1) ? ep.t1 : now;
    if (s.kind === "live") b = Math.min(b, now);
    if (b - a < 200) a = b - 200;
    const fr = windowFrames(s, a, b, 500);
    const sg = segs.filter((g) => g.t0 + g.steps >= a && g.t0 <= b);
    race(this.raceCv, fr, org, { winner: s.d.winner, selected: this.lab.selectedRegister, t0: a, t1: s.kind === "replay" ? b : Math.max(b, a + 3400), playheadT: s.kind === "replay" ? now : null, segments: sg });
    mouthChart(this.mouthCv, fr, org, { t0: a, t1: s.kind === "replay" ? b : Math.max(b, a + 3400), correct: ep ? ep.correct : null, playheadT: s.kind === "replay" ? now : null });
  }
}
