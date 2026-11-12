// The physics, up close: the coupling matrix and its spectrum (and how the spectrum moved as the organism learned), the
// relaxation spectrum at a moment, the phasor constellation, the CLR alignment of the bonds, the canon's meters and the
// energy's parts.

import { h, put, fmt, infoBtn, clamp, MODCSS, fitCanvas, phaseCSS, api, toast, tip } from "../util.js";
import { heatmap, stems, scatter, hist, curves, KYMO_ROWS, spark } from "../charts.js";
import { CLR_LINE } from "../physics.js";
import { EX } from "../explain.js";

const box = (title, info, sub, ...kids) => h("section", { class: "panel" },
  h("div", { class: "panel-h" }, h("h3", {}, title), sub ? h("span", { class: "sub" }, sub) : null, h("span", { class: "spacer" }), info ? infoBtn(EX[info].title, EX[info].html) : null),
  h("div", { class: "panel-b" }, ...kids));

export class PhysicsView {
  constructor(el, lab) {
    this.el = el; this.lab = lab;
    this.t = 0; this.prevC = null; this.deltaMode = false; this.sigC = -1;
    this.eHist = { pot: [], bond: [], inh: [], tot: [] };
    el.innerHTML = "";
    const root = h("div", { class: "physics" });
    el.append(root);
    this.cm = h("canvas", { style: { width: "100%", height: "100%" } });
    this.cmInfo = h("div", { class: "widget-note" }, "hover a cell");
    this.deltaBtn = h("button", { class: "btn sm", onclick: () => { this.deltaMode = !this.deltaMode; this.deltaBtn.classList.toggle("on", this.deltaMode); this.sigC = -1; } }, "ΔC since the last snapshot");
    this.eig = h("canvas", { style: { width: "100%", height: "150px" } });
    this.spec = h("canvas", { style: { width: "100%", height: "190px" } });
    this.jac = h("canvas", { style: { width: "100%", height: "260px" } });
    this.jacNote = h("div", { class: "widget-note" }, "Compute the spectrum at the moment shown in the Observatory.");
    this.const = h("canvas", { style: { width: "100%", height: "260px" } });
    this.clrH = h("canvas", { style: { width: "100%", height: "140px" } });
    this.clrR = h("canvas", { style: { width: "100%", height: "90px" } });
    this.canonBox = h("div");
    this.energy = h("canvas", { style: { width: "100%", height: "150px" } });
    put(root,
      h("div", { class: "view-head" }, h("div", {}, h("h1", {}, "The ", h("em", {}, "physics")),
        h("p", {}, "The couplings are the organism's long-term memory and its energy landscape; their spectrum shows the memories as collective modes. The relaxation spectrum shows how fast every direction of the state forgets; the alignment of the bonds, which couplings the CLR would keep."))),
      h("div", { class: "grid-2" },
        box("Coupling matrix C", "spectrum", "|C| as light, arg C as hue · rows and columns: P, H (by register), L", h("div", { class: "canvas-box sq" }, this.cm), h("div", { class: "row", style: { marginTop: "8px" } }, this.deltaBtn, this.cmInfo)),
        h("div", { style: { display: "grid", gap: "12px", alignContent: "start" } },
          box("Eigenvalues of C", "spectrum", "now", this.eig),
          box("Tuning spectrogram", "spectrum", "every eigenvalue at every coupling snapshot", this.spec),
          box("Energy", "energy", "potential · bonds · inhibition (per frame)", this.energy))),
      h("div", { class: "grid-2", style: { marginTop: "12px" } },
        box("Relaxation spectrum", "jacobian", "every mode's decay rate, slowest to fastest; colour: where it lives (red: unstable)",
          this.jac, h("div", { class: "row", style: { marginTop: "6px" } }, h("button", { class: "btn primary sm", onclick: () => this.computeJacobian() }, "Compute now"), this.jacNote)),
        box("Phasor constellation", "gauge", "every unit as a point w = a e^{iθ} (gauge-fixed)", this.const)),
      h("div", { class: "grid-2", style: { marginTop: "12px" } },
        box("Bond alignment and the CLR line", "clr", "alignment c = cos(θk − θj − arg Ckj) of the strong bonds, now", this.clrH, h("div", { class: "widget-note", style: { margin: "6px 0 4px" } }, "share of each register's bonds above 4/r* (last episode)"), this.clrR),
        box("The canon's meters", "canon", "the read state of the last episode", this.canonBox)));
    this.jac.addEventListener("pointermove", (e) => this.jacHover(e));
    this.jac.addEventListener("pointerleave", () => tip(null));
    this.cm.addEventListener("pointermove", (e) => this.cmHover(e));
    this.cm.addEventListener("pointerleave", () => { this.cmInfo.textContent = "hover a cell"; });
  }
  onScope(s) {
    this.scope = s; this.prevC = null; this.sigC = -1; this.jacData = null;
    if (this.offJ) this.offJ();
    if (s.kind === "live") this.offJ = s.on("jacobian", (d) => { this.jacData = d; this.drawJac(); this.jacNote.textContent = `t = ${fmt(d.t * 0.01, 1)} tu, under the drive in force then · ${this.jacSummary}`; });
  }
  show() { this.sigC = -1; }

  async computeJacobian() {
    const s = this.scope;
    if (s.kind === "live") { s.send({ cmd: "jacobian" }); this.jacNote.textContent = "computing…"; return; }
    try {
      this.jacNote.textContent = "computing…";
      const d = await api(`${s.base}/jacobian?frame=${s.frame.index || 0}`);
      this.jacData = d; this.drawJac();
      this.jacNote.textContent = `t = ${fmt(d.t * 0.01, 1)} tu · ${d.phase || ""} · snapshot ${d.snapshot} · ${this.jacSummary}`;
    } catch (e) { toast(`Jacobian: ${e.message}`, "bad"); }
  }
  // the relaxation spectrum as a staircase: every mode's rate, sorted, on a symmetric log axis (a gradient flow has a
  // real spectrum, so rates are what matter); colour = where the mode lives; red below zero = an unstable direction
  drawJac() {
    const d = this.jacData;
    if (!d) return;
    const col = (i) => (d.rates[i] < -1e-6 ? MODCSS.bad : d.H[i] > 0.5 ? MODCSS.H : d.L[i] > 0.5 ? MODCSS.L : d.P[i] > 0.5 ? MODCSS.P : "#8890a8");
    const order = d.rates.map((r, i) => i).sort((a, b) => d.rates[a] - d.rates[b]);
    const sl = (x) => Math.sign(x) * Math.log10(1 + Math.abs(x) / 0.01);
    const { ctx, w, h: hh } = fitCanvas(this.jac);
    ctx.clearRect(0, 0, w, hh);
    const pad = { l: 46, r: 10, t: 10, b: 24 }, W = w - pad.l - pad.r, H = hh - pad.t - pad.b;
    const ys = d.rates.map(sl), y0 = Math.min(0, ...ys), y1 = Math.max(...ys);
    const X = (j) => pad.l + ((j + 0.5) / order.length) * W, Y = (v) => pad.t + H - ((v - y0) / (y1 - y0 || 1)) * H;
    ctx.strokeStyle = "rgba(150,165,230,0.15)"; ctx.strokeRect(pad.l, pad.t, W, H);
    ctx.fillStyle = "#8890a8"; ctx.font = "10px JetBrains Mono"; ctx.textAlign = "right"; ctx.textBaseline = "middle";
    for (const v of [0, 0.01, 0.1, 1, 10, 100]) {
      const y = Y(sl(v));
      if (y < pad.t || y > pad.t + H) continue;
      ctx.fillText(String(v), pad.l - 4, y);
      ctx.strokeStyle = v === 0 ? "rgba(255,211,107,0.45)" : "rgba(150,165,230,0.07)"; ctx.beginPath(); ctx.moveTo(pad.l, y); ctx.lineTo(pad.l + W, y); ctx.stroke();
    }
    this.jpts = order.map((i, j) => ({ sx: X(j), sy: Y(sl(d.rates[i])), i }));
    for (const p of this.jpts) { ctx.fillStyle = col(p.i); ctx.beginPath(); ctx.arc(p.sx, p.sy, 2.6, 0, Math.PI * 2); ctx.fill(); }
    ctx.textAlign = "center"; ctx.fillText("modes, slowest to fastest  ·  rate −Re λ per time unit (symmetric log)", pad.l + W / 2, hh - 7);
    const neutral = d.rates.filter((r) => Math.abs(r) < 1e-3).length, unstable = d.rates.filter((r) => r < -1e-3).length;
    this.jacSummary = `${neutral} neutral mode${neutral === 1 ? "" : "s"}${neutral ? " (with no clamp, the global phase rotation is one)" : " (a clamp breaks the phase symmetry)"}, ${unstable} unstable; slowest stable time constant ${fmt(1 / Math.min(...d.rates.filter((r) => r > 1e-3)), 2)} tu`;
  }
  jacHover(e) {
    const d = this.jacData;
    if (!d || !this.jpts) return;
    const r = this.jac.getBoundingClientRect();
    let best = -1, bd = 1e9;
    this.jpts.forEach((p) => {
      const dd = (p.sx - (e.clientX - r.left)) ** 2 + (p.sy - (e.clientY - r.top)) ** 2;
      if (dd < bd) { bd = dd; best = p.i; }
    });
    if (best >= 0 && bd < 200) {
      tip(`mode ${best}: rate <span class="mono">${fmt(d.rates[best], 4)}</span> (time constant <span class="mono">${d.rates[best] > 1e-6 ? fmt(1 / d.rates[best], 2) : "∞"}</span> tu), rotation <span class="mono">${fmt(d.freqs[best], 3)}</span><br>lives on P ${fmt(d.P[best], 2)} · H ${fmt(d.H[best], 2)} · L ${fmt(d.L[best], 2)}`, e.clientX, e.clientY);
    } else tip(null);
  }
  cmHover(e) {
    const s = this.scope;
    if (!this.cmGeo || !s || !s.org) return;
    const r = this.cm.getBoundingClientRect(), g = this.cmGeo;
    const a = Math.floor((e.clientY - r.top - g.y0) / g.cell), b = Math.floor((e.clientX - r.left - g.x0) / g.cell);
    if (a < 0 || b < 0 || a >= 64 || b >= 64) return;
    const i = KYMO_ROWS[a], j = KYMO_ROWS[b], N = s.org.N;
    const re = s.org.Cre[i * N + j], im = s.org.Cim[i * N + j];
    const name = (k) => (k < 16 ? `P${k}` : k < 32 ? `L${k - 16}` : `H${k} (r${s.org.regOf[k]})`);
    const al = s.d ? Math.cos(s.d.ph[i] - s.d.ph[j] - Math.atan2(im, re)) : 0;
    this.cmInfo.innerHTML = `C[${name(i)}, ${name(j)}] = |${fmt(Math.hypot(re, im), 3)}| ∠${fmt(Math.atan2(im, re), 2)} · alignment now ${fmt(al, 2)} ${al > CLR_LINE ? "(above the CLR line)" : "(below the line)"}`;
  }

  frame(dt) {
    const s = this.scope;
    if (!s || !s.ready || !s.d) return;
    const d = s.d, E = this.eHist;
    const push = (a, x) => { a.push(x); if (a.length > 600) a.shift(); };
    push(E.pot, d.ePot); push(E.bond, d.eBond); push(E.inh, d.eInh); push(E.tot, d.energy);
    this.t += dt;
    if (this.t < 0.12) return;
    this.t = 0;
    // constellation
    {
      const { ctx, w, h: hh } = fitCanvas(this.const);
      ctx.clearRect(0, 0, w, hh);
      const cx = w / 2, cy = hh / 2, R = Math.min(w, hh) / 2 - 12, sc = R / 2.2;
      ctx.strokeStyle = "rgba(150,165,230,0.15)";
      for (const a of [1, 2]) { ctx.beginPath(); ctx.arc(cx, cy, a * sc, 0, Math.PI * 2); ctx.stroke(); }
      ctx.beginPath(); ctx.moveTo(cx - R, cy); ctx.lineTo(cx + R, cy); ctx.moveTo(cx, cy - R); ctx.lineTo(cx, cy + R); ctx.stroke();
      for (let k = 0; k < s.org.N; k++) {
        const a = d.amp[k], th = d.rel[k];
        const x = cx + Math.cos(th) * a * sc, y = cy - Math.sin(th) * a * sc;
        ctx.fillStyle = k < 16 ? MODCSS.P : k < 32 ? MODCSS.L : MODCSS.H;
        ctx.globalAlpha = k >= 32 ? clamp(0.25 + a, 0.25, 1) : 0.9;
        ctx.beginPath(); ctx.arc(x, y, k >= 32 ? 3.2 : 2.6, 0, Math.PI * 2); ctx.fill();
      }
      ctx.globalAlpha = 1;
      ctx.fillStyle = "#8890a8"; ctx.font = "10px JetBrains Mono"; ctx.fillText("|w| = 1", cx + sc + 3, cy - 3); ctx.fillText("2", cx + 2 * sc + 3, cy - 3);
    }
    // energy parts
    curves(this.energy, [
      { pts: E.pot.map((v, i) => [i, v]), color: "#82a8ff" }, { pts: E.bond.map((v, i) => [i, v]), color: MODCSS.gold },
      { pts: E.inh.map((v, i) => [i, v]), color: MODCSS.bad }, { pts: E.tot.map((v, i) => [i, v]), color: "#e6e8f2", width: 2 }],
      { yr: [Math.min(...E.tot, ...E.pot, ...E.bond) - 1, Math.max(...E.tot, ...E.pot, ...E.inh) + 1], xlab: "frames (blue potential · gold bonds · red inhibition · white total)" });
    // bonds' alignment now (strong bonds)
    const bins = new Array(20).fill(0);
    for (let e = 0; e < s.org.nEdges; e++) {
      if (s.org.eMag[e] < 0.25 * s.org.cmax) continue;
      bins[clamp(Math.floor(((d.align[e] + 1) / 2) * 20), 0, 19)]++;
    }
    hist(this.clrH, bins, { range: [-1, 1], line: CLR_LINE, color: "rgba(157,130,255,0.75)", lineLabel: "4/r* = 0.578" });
    // per-register share above the line (the episode's stored panel; a replay fetches the full episode record)
    let ep = s.episode || s.episodes[s.episodes.length - 1];
    if (s.kind === "replay" && ep) {
      if (this._fullK !== ep.k) {
        this._fullK = ep.k;
        api(`${s.base}/episode/${ep.k}`).then((full) => { if (this._fullK === full.k) this._full = full; }).catch(() => {});
      }
      if (this._full && this._full.k === ep.k) ep = this._full;
    }
    const clr = ep && ep.obs && ep.obs.clr;
    stems(this.clrR, clr && clr.per_register ? clr.per_register.map((x) => x ?? 0) : [], { color: MODCSS.gold, label: "registers 0–15" });
    // the canon panel
    this.renderCanon(ep);
    // couplings and spectra only when the snapshot (or the canvas size) changes
    const sz = `${this.cm.clientWidth}x${this.cm.clientHeight}`;
    if (sz !== this._sz) { this._sz = sz; this.sigC = -1; }
    if (this.sigC !== s.org.snapshot) {
      if (this.lastC && this.lastC.snap !== s.org.snapshot) this.prevC = this.lastC;
      this.lastC = { snap: s.org.snapshot, re: s.org.Cre.slice(), im: s.org.Cim.slice() };
      this.sigC = s.org.snapshot;
      let delta = null;
      if (this.deltaMode && this.prevC) {
        let mx = 1e-9;
        for (let i = 0; i < s.org.Cre.length; i++) mx = Math.max(mx, Math.hypot(s.org.Cre[i] - this.prevC.re[i], s.org.Cim[i] - this.prevC.im[i]));
        delta = { re: this.prevC.re, im: this.prevC.im, max: mx };
      }
      this.cmGeo = heatmap(this.cm, s.org, { delta });
      const snap = s.snapshots.find((x) => x.i === s.org.snapshot) || s.snapshots[s.snapshots.length - 1];
      if (snap && snap.eig) stems(this.eig, snap.eig, { color: MODCSS.H, label: `snapshot ${snap.i}` });
      this.drawSpectrogram();
    }
  }
  drawSpectrogram() {
    const s = this.scope, snaps = s.snapshots.filter((x) => x.eig);
    const { ctx, w, h: hh } = fitCanvas(this.spec);
    ctx.clearRect(0, 0, w, hh);
    if (snaps.length < 2) return;
    const all = snaps.flatMap((x) => x.eig), lo = Math.min(...all), hi = Math.max(...all);
    const pad = 30, W = w - pad - 8, H = hh - 22;
    const X = (i) => pad + (i / (snaps.length - 1)) * W, Y = (v) => 6 + H - ((v - lo) / (hi - lo || 1)) * H;
    ctx.fillStyle = "#8890a8"; ctx.font = "10px JetBrains Mono"; ctx.textAlign = "right";
    ctx.fillText(hi.toFixed(1), pad - 4, 10); ctx.fillText(lo.toFixed(1), pad - 4, 6 + H);
    ctx.textAlign = "center"; ctx.fillText("coupling snapshots (time →)", pad + W / 2, hh - 4);
    const cur = snaps.findIndex((x) => x.i === s.org.snapshot);
    snaps.forEach((x, i) => {
      for (const v of x.eig) {
        const strong = Math.abs(v) > 0.6 * Math.max(Math.abs(lo), Math.abs(hi));
        ctx.fillStyle = strong ? "rgba(255,211,107,0.9)" : "rgba(157,130,255,0.35)";
        ctx.fillRect(X(i), Y(v), Math.max(1, W / snaps.length), 1.4);
      }
    });
    if (cur >= 0) { ctx.strokeStyle = "rgba(255,255,255,0.5)"; ctx.beginPath(); ctx.moveTo(X(cur), 6); ctx.lineTo(X(cur), 6 + H); ctx.stroke(); }
  }
  renderCanon(ep) {
    const c = ep && ep.obs && ep.obs.canon;
    const key = JSON.stringify(c || {});
    if (key === this._canonKey) return;
    this._canonKey = key;
    this.canonBox.innerHTML = "";
    if (!c) { this.canonBox.append(h("div", { class: "widget-note" }, "Appears after the first episode.")); return; }
    const rows = [
      ["I_phase", c.full_I_phase, "phase alignment of the active units"], ["N_active", c.full_N_active, "soft count of active units"],
      ["K̄", c.full_K_bar, "mean active coupling"], ["B_fb", c.full_B_fb, "spectral gap of the walk (≈0: nearly bipartite)"],
      ["NPD", c.full_NPD, "nested phase depth (canon)"], ["ρ", c.full_rho, "N_active · K̄ · B_fb · (1 + 0.1 NPD)"],
      ["C = I_phase · ρ", c.full_C, "canon product (retired as capital of record)"], ["Q_I_phase", c.Q_I_phase, "on the quotient (one oscillator per register)"],
      ["Q_NPD", c.Q_NPD, "nested depth on the quotient"], ["I_E", c.I_E, "energy alignment −H/H_max (bonds)"],
      ["register lock", c.hidden_block_lock, "mean |Σ e^{iθ}| within registers"], ["registers locked", c.hidden_blocks_locked, "lock ≥ τ_PLM = 0.303"],
    ];
    if (ep && ep.obs && ep.obs.structural) this._st = { k: ep.k, ...ep.obs.structural };   // computed every 8th episode
    const st = this._st;
    if (st) rows.push(["NPD_spec", st.full_NPD_spec, `1 + significant eigengaps of the |C| Laplacian (npd.rs; episode ${st.k})`],
      ["effective rank", st.full_effective_rank, `exp(spectral entropy) of the |C| Laplacian (episode ${st.k})`],
      ["Q NPD_spec", st.Q_NPD_spec, "the same on the quotient"]);
    this.canonBox.append(h("table", { class: "prose", style: { width: "100%", fontSize: "12px", borderCollapse: "collapse" } },
      h("tbody", {}, ...rows.map(([k, v, note]) => h("tr", {}, h("td", { style: { padding: "4px 8px 4px 0", color: "var(--text)" } }, k),
        h("td", { class: "mono", style: { padding: "4px 8px", textAlign: "right", color: "var(--text)" } }, typeof v === "number" ? fmt(v, 3) : String(v ?? "–")),
        h("td", { style: { padding: "4px 0", color: "var(--dim)" } }, note))))),
      h("div", { class: "widget-note", style: { marginTop: "8px" } }, "The P–H–L graph is bipartite at birth (B_fb = ρ = C = 0 exactly); learned bonds within registers close odd cycles, so B_fb stays near 0 and ρ and C with it: the canon's known blind spot (QC-1; meter v2). See the i button."));
  }
}
