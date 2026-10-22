// The living piano (Michael's picture; OSCILLATORY_BIOLOGY.md): every register is a string whose tuning is held in the
// couplings. Its key (P -> H) says which cue plays it, its answer (H -> L) what it sounds. Pressing a key on the live
// organism presents the pattern that key answers best, so you hear and see what the string remembers.

import { h, put, fmt, infoBtn, clamp, MODCSS, phaseCSS, toast } from "../util.js";
import { dial, curves } from "../charts.js";
import { keyPattern, registerAnswer } from "../physics.js";
import { EX } from "../explain.js";
import { ACTION_COLORS } from "../charts.js";
import { sound } from "../audio.js";

const NOTES = ["D3", "F3", "G3", "A3", "C4", "D4", "F4", "G4", "A4", "C5", "D5", "F5", "G5", "A5", "C6", "D6"];

export class PianoView {
  constructor(el, lab) {
    this.el = el; this.lab = lab;
    this.t = 0; this.sigC = -1;
    el.innerHTML = "";
    this.root = h("div", { class: "piano" });
    el.append(this.root);
    this.keys = [];
    this.kb = h("div", { class: "keyboard" });
    this.detail = h("div", { class: "piano-detail" });
    put(this.root,
      h("div", { class: "view-head" },
        h("div", {}, h("h1", {}, "The living ", h("em", {}, "piano")),
          h("p", {}, "Each register is a string. Its tuning lives in the couplings: the key says which cue plays it, the answer what it sounds. Learning is tuning. Click a key to follow it; on the live organism, click it to play it.")),
        h("span", { class: "grow" }), infoBtn(EX.piano.title, EX.piano.html)),
      this.kb, this.detail);
    for (let r = 0; r < 16; r++) {
      const k = {
        el: null, glow: h("div", { class: "glow" }), dial: h("canvas"), tenant: h("div", { class: "tenant" }), ans: h("div", { class: "ans" }),
        mat: h("div", { class: "mat" }, h("i")), eg: h("div", { class: "eg" }, h("i")), string: h("canvas", { class: "string" }),
      };
      k.el = h("div", { class: "key", onclick: () => this.press(r), title: `register ${r}` },
        k.glow, h("div", { class: "kn" }, `r${r}`), h("div", { class: "note" }, NOTES[r]), k.dial, k.string, k.tenant, k.ans, k.mat, k.eg);
      this.kb.append(k.el);
      this.keys.push(k);
    }
  }
  onScope(s) { this.scope = s; this.sigC = -1; }
  onSelect(r) { this.keys.forEach((k, i) => k.el.classList.toggle("sel", i === r)); this.renderDetail(); }
  show() { this.sigC = -1; this.onSelect(this.lab.selectedRegister); }

  press(r) {
    const s = this.scope;
    sound.note(r);
    const k = this.keys[r].el;
    k.classList.add("pressed"); setTimeout(() => k.classList.remove("pressed"), 140);
    this.lab.select(r === this.lab.selectedRegister && s.kind !== "live" ? -1 : r);
    if (s.kind === "live") { s.send({ cmd: "key", register: r }); toast(`Playing register ${r}: its key pattern is presented to the senses.`); }
  }

  // which cues each register has served (from the episode history: true cues routed there)
  pastEpisodes() {                      // a replay knows its future; the piano shows only what has happened by the playhead
    const s = this.scope, now = s.frame ? s.frame.t : Infinity;
    if (s.kind !== "replay") return s.episodes;
    const i = s.lastLE(s.episodes, now);
    return s.episodes.slice(0, i + 1).filter((e) => e.t1 <= now + 1e-6 || e.t0 <= now);
  }
  tenants() {
    const out = Array.from({ length: 16 }, () => new Map());
    for (const e of this.pastEpisodes()) {
      const r = e.to != null ? e.to : e.register;
      if (r == null || r < 0 || e.cue == null || e.mode !== "train") continue;
      out[r].set(e.cue, (out[r].get(e.cue) || 0) + 1);
    }
    return out;
  }

  frame(dt) {
    const s = this.scope;
    if (!s || !s.ready || !s.d) return;
    this.clock = (this.clock || 0) + dt;
    for (let r = 0; r < 16; r++) {
      const e = clamp((s.d.regAmp[r] - 0.15) / 1.35, 0, 1);
      this.keys[r].glow.style.height = `${e * 100}%`;
      // the string: a standing wave whose swing is the register's engagement, its speed the note's pitch
      const cv = this.keys[r].string, W = cv.clientWidth, H = cv.clientHeight;
      if (!W || !H) continue;
      if (cv.width !== W * 2) { cv.width = W * 2; cv.height = H * 2; }
      const ctx = cv.getContext("2d");
      ctx.setTransform(2, 0, 0, 2, 0, 0);
      ctx.clearRect(0, 0, W, H);
      const w = 2 * Math.PI * (1.2 + r * 0.22) * this.clock, sw = (W / 2 - 3) * e;
      ctx.beginPath();
      for (let i = 0; i <= 24; i++) {
        const y = (i / 24) * H, u = i / 24;
        const x = W / 2 + sw * Math.sin(Math.PI * u) * Math.sin(w) + sw * 0.25 * Math.sin(2 * Math.PI * u) * Math.sin(2 * w + 1);
        i ? ctx.lineTo(x, y) : ctx.moveTo(x, y);
      }
      ctx.strokeStyle = e > 0.05 ? `rgba(196,180,255,${0.35 + 0.65 * e})` : "rgba(150,165,230,0.25)";
      ctx.lineWidth = 1 + e * 1.5;
      ctx.shadowColor = "#9d82ff"; ctx.shadowBlur = 10 * e;
      ctx.stroke();
      ctx.shadowBlur = 0;
    }
    this.t += dt;
    if (this.t < 0.5 && this.sigC === s.org.snapshot) return;
    this.t = 0;
    this.sigC = s.org.snapshot;
    const ten = this.tenants();
    const lastEp = s.episodes[s.episodes.length - 1];
    const regs = (s.episode && s.episode.registers) || (lastEp && lastEp.registers) || [];
    for (let r = 0; r < 16; r++) {
      const k = this.keys[r];
      const kp = keyPattern(s.org, r), an = registerAnswer(s.org, r);
      dial(k.dial, kp.ph, { amps: Array.from(kp.mag, (m) => clamp(m * 4, 0.15, 1)) });
      const t = [...ten[r].entries()].sort((a, b) => b[1] - a[1]);
      const tot = t.reduce((a, b) => a + b[1], 0);
      k.tenant.textContent = t.length ? `cue ${t[0][0]}${t.length > 1 ? ` +${t.length - 1}` : ""}` : "";
      k.tenant.title = t.map(([c, n]) => `cue ${c}: ${n} of ${tot}`).join("\n");
      k.ans.textContent = an.action >= 0 && an.strength > 0.02 ? `says a${an.action}` : "";
      k.ans.style.color = an.action >= 0 ? ACTION_COLORS[an.action] : "";
      const reg = regs[r] || {};
      k.mat.querySelector("i").style.width = `${clamp((reg.n_acc || 0) / 16, 0, 1) * 100}%`;
      k.mat.title = `key updates: ${reg.n_acc || 0} (mature at 8)`;
      k.eg.querySelector("i").style.width = `${clamp((reg.eg_S || 0) / Math.log(100), 0, 1) * 100}%`;
      k.eg.title = `evidence gate S = ${fmt(reg.eg_S || 0, 2)} (revises at ${fmt(Math.log(100), 2)})`;
      k.el.classList.toggle("empty-key", !reg.carved);
    }
    this.renderDetail();
  }

  renderDetail() {
    const s = this.scope, r = this.lab.selectedRegister, box = this.detail;
    if (!s || !s.ready) return;
    box.innerHTML = "";
    if (r < 0) {
      box.append(h("section", { class: "panel", style: { gridColumn: "1 / -1" } }, h("div", { class: "panel-b" },
        h("div", { class: "empty", style: { height: "auto", padding: "28px" } }, h("div", {}, h("h2", {}, "Choose a string"), "Click a key to see its tuning, who plays it, and how it was tuned.")))));
      return;
    }
    const kp = keyPattern(s.org, r), an = registerAnswer(s.org, r);
    const kd = h("canvas", { style: { width: "160px", height: "160px" } }), ad = h("canvas", { style: { width: "160px", height: "160px" } });
    // answer pattern phases: arg of sum over the register's units of C[L, u]
    const N = s.org.N, aph = new Float32Array(16), amg = new Float32Array(16);
    for (let j = 0; j < 16; j++) {
      let x = 0, y = 0;
      for (const k of s.org.regs[r]) { x += s.org.Cre[(16 + j) * N + k]; y += s.org.Cim[(16 + j) * N + k]; }
      aph[j] = Math.atan2(y, x); amg[j] = Math.hypot(x, y);
    }
    const mx = Math.max(...amg) || 1;
    const bars = h("div", { class: "mouth-bars" }, ...an.overlaps.map((o, a) => {
      const b = h("div", { class: `mouth-bar ${a === an.action ? "win" : ""}` }, h("div", { class: "bar" }, h("i", { style: { height: `${o * 100}%`, background: `linear-gradient(0deg, ${ACTION_COLORS[a]}44, ${ACTION_COLORS[a]})` } })), `a${a} ${fmt(o, 2)}`);
      return b;
    }));
    box.append(h("section", { class: "panel" },
      h("div", { class: "panel-h" }, h("h3", {}, `Register ${r} · ${NOTES[r]} · tuning`)),
      h("div", { class: "panel-b", style: { display: "grid", gridTemplateColumns: "1fr 1fr", gap: "12px", justifyItems: "center" } },
        h("div", { style: { textAlign: "center" } }, kd, h("div", { class: "widget-note" }, h("b", { style: { color: MODCSS.P } }, "key"), ` · which cue plays it · strength ${fmt(kp.strength, 2)}`)),
        h("div", { style: { textAlign: "center" } }, ad, h("div", { class: "widget-note" }, h("b", { style: { color: MODCSS.L } }, "answer"), ` · what it makes the mouth say · strength ${fmt(an.strength, 3)}`)),
        h("div", { style: { gridColumn: "1 / -1", width: "100%" } }, h("div", { class: "widget-note", style: { marginBottom: "6px" } }, "the answer's agreement with each action code (MOUTH's score of the answer pattern)"), bars))));
    requestAnimationFrame(() => {
      dial(kd, kp.ph, { amps: Array.from(kp.mag, (m) => clamp(m * 4, 0.15, 1)), label: "key" });
      dial(ad, aph, { amps: Array.from(amg, (m) => clamp(m / mx, 0.1, 1)), label: "answer" });
    });
    // who plays it: the key match of every cue the world has
    const w = s.meta.world;
    const sel = h("canvas", { style: { width: "100%", height: "150px" } });
    const hist = h("canvas", { style: { width: "100%", height: "150px" } });
    box.append(h("section", { class: "panel" },
      h("div", { class: "panel-h" }, h("h3", {}, "Who plays it"), h("span", { class: "sub" }, "key match of every cue (full mask) · amber: cues routed here"), h("span", { class: "spacer" }), infoBtn(EX.keymatch.title, EX.keymatch.html)),
      h("div", { class: "panel-b" }, sel, h("div", { class: "panel-h", style: { padding: "6px 0 0" } }, h("h3", {}, "How it was tuned"), h("span", { class: "sub" }, "its episodes: green rewarded, red not")), hist)));
    requestAnimationFrame(() => {
      if (!w) return;
      const ten = this.tenants()[r];
      const ctx = sel.getContext("2d"), W = sel.clientWidth, H = sel.clientHeight, dpr = Math.min(2, devicePixelRatio || 1);
      sel.width = W * dpr; sel.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const units = s.org.regs[r], n = w.cue_codes.length, bw = (W - 30) / n;
      const matches = w.cue_codes.map((code) => {
        let tot = 0;
        for (const k of units) {
          let xr = 0, xi = 0, nk = 0;
          for (let j = 0; j < 16; j++) {
            const cr = s.org.Cre[k * N + j], ci = s.org.Cim[k * N + j], ur = Math.cos(code[j]), ui = Math.sin(code[j]);
            xr += cr * ur - ci * ui; xi += cr * ui + ci * ur; nk += cr * cr + ci * ci;
          }
          tot += Math.hypot(xr, xi) / (Math.sqrt(nk) * 4 + 1e-12);
        }
        return tot / units.length;
      });
      ctx.fillStyle = "#8890a8"; ctx.font = "10px JetBrains Mono"; ctx.fillText("1", 4, 12); ctx.fillText("0", 4, H - 14);
      ctx.strokeStyle = "rgba(255,211,107,0.45)"; ctx.setLineDash([3, 3]);
      const y401 = 6 + (H - 26) * (1 - 0.401);
      ctx.beginPath(); ctx.moveTo(26, y401); ctx.lineTo(W, y401); ctx.stroke(); ctx.setLineDash([]);
      ctx.fillStyle = "#ffd36b"; ctx.fillText("vigilance 0.401", 30, y401 - 5);
      matches.forEach((m, c) => {
        const x = 28 + c * bw, hh = (H - 26) * clamp(m, 0, 1);
        ctx.fillStyle = ten.has(c) ? MODCSS.P : "rgba(157,130,255,0.45)";
        ctx.fillRect(x, 6 + (H - 26) - hh, Math.max(1, bw - 2), hh);
        if (n <= 40) { ctx.fillStyle = "#5a6178"; ctx.fillText(String(c), x, H - 4); }
      });
      // tuning history: this register's training episodes, up to now
      const eps = this.pastEpisodes().filter((e) => e.mode === "train" && (e.to ?? e.register) === r);
      const pts = eps.map((e, i) => [e.k, e.reward ? 1 : 0, i]);
      const acc = [];
      let sum = 0;
      pts.forEach((p, i) => { sum += p[1]; if (i >= 8) sum -= pts[i - 8][1]; acc.push([p[0], sum / Math.min(i + 1, 8)]); });
      curves(hist, [{ pts: acc, color: MODCSS.good }, { pts: pts.map((p) => [p[0], p[1]]), color: "rgba(255,255,255,0.0)", dots: false }], { yr: [0, 1], xlab: "episode (reward rate over this register's last 8)" });
      const c2 = hist.getContext("2d");
      const pad = 34, Wd = hist.clientWidth - 44;
      const x0 = pts.length ? pts[0][0] : 0, x1 = pts.length ? pts[pts.length - 1][0] : 1;
      for (const p of pts) {
        const x = pad + ((p[0] - x0) / (x1 - x0 || 1)) * Wd;
        c2.fillStyle = p[1] ? "rgba(99,230,154,0.8)" : "rgba(255,107,114,0.8)";
        c2.fillRect(x - 1, hist.clientHeight - 30 + (p[1] ? 0 : 5), 2, 4);
      }
    });
  }
}
