// Interactive physics for the Learn chapters: small simulations that run in the browser, with the canon's parameters.
// Each widget pauses when it scrolls out of view.

import { h, slider, fitCanvas, clamp, phaseCSS, MODCSS, fmt } from "./util.js";

const TAU = Math.PI * 2;
const gauss = () => { let u = 0, v = 0; while (u === 0) u = Math.random(); v = Math.random(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(TAU * v); };

function shell(el, title, note) {
  const cv = h("canvas"), ctl = h("div", { class: "widget-ctl" }), nt = h("div", { class: "widget-note" }, note || "");
  const w = h("div", { class: "widget" }, h("div", { class: "widget-h" }, h("b", {}, title)), h("div", { class: "widget-b" }, h("div", {}, cv, nt), ctl));
  el.append(w);
  return { cv, ctl, nt, w };
}

function animate(el, step) {
  let on = false, raf = 0, last = performance.now(), dead = false;
  const loop = (now) => { if (dead) return; const dt = Math.min(0.05, (now - last) / 1000); last = now; if (on) step(dt); raf = requestAnimationFrame(loop); };
  const io = new IntersectionObserver((es) => { on = es[0].isIntersecting; }, { threshold: 0.05 });
  io.observe(el);
  raf = requestAnimationFrame(loop);
  return { stop() { dead = true; cancelAnimationFrame(raf); io.disconnect(); } };
}

function axes(ctx, x0, y0, w, hh) { ctx.strokeStyle = "rgba(150,165,230,0.18)"; ctx.strokeRect(x0, y0, w, hh); }
function label(ctx, s, x, y, c = "#8890a8", align = "left") { ctx.fillStyle = c; ctx.font = "10.5px JetBrains Mono, monospace"; ctx.textAlign = align; ctx.textBaseline = "middle"; ctx.fillText(s, x, y); }

// ---------------------------------------------------------------- one Stuart–Landau oscillator
function stuartLandau(el, opts) {
  const P = { P: { mu: 1, g: -1, s: 0 }, H: { mu: -0.2, g: 1, s: 1 } };
  const p = { ...(P[opts.preset] || P.H), T: 0.05, drive: 0 };
  let w = [opts.preset === "P" ? 1 : 0.9, 0.0];
  const trail = [], hist = new Float32Array(60);
  const { cv, ctl, nt } = shell(el, "One oscillator", "");
  const sl = {
    mu: slider({ name: "μ (excitability)", min: -1, max: 1.5, step: 0.01, value: p.mu, fmt: (v) => fmt(v, 2), oninput: (v) => (p.mu = v) }),
    g: slider({ name: "g (quartic)", min: -1.5, max: 1.5, step: 0.01, value: p.g, fmt: (v) => fmt(v, 2), oninput: (v) => (p.g = v) }),
    s: slider({ name: "s (sextic)", min: 0, max: 1.5, step: 0.01, value: p.s, fmt: (v) => fmt(v, 2), oninput: (v) => (p.s = v) }),
    T: slider({ name: "T (noise)", min: 0, max: 0.3, step: 0.005, value: p.T, fmt: (v) => fmt(v, 3), oninput: (v) => (p.T = v) }),
    drive: slider({ name: "drive |u| (a clamp)", min: 0, max: 2, step: 0.01, value: 0, fmt: (v) => fmt(v, 2), oninput: (v) => (p.drive = v) }),
  };
  const preset = (k) => { Object.assign(p, P[k]); for (const n of ["mu", "g", "s"]) sl[n].set(p[n]); hist.fill(0); };
  ctl.append(h("div", { class: "row" }, h("button", { class: "btn sm", onclick: () => preset("P") }, "senses / mouth"), h("button", { class: "btn sm", onclick: () => preset("H") }, "memory unit")),
    ...Object.values(sl), h("button", { class: "btn sm", onclick: () => { const a = Math.random() * 1.6, t = Math.random() * TAU; w = [a * Math.cos(t), a * Math.sin(t)]; } }, "kick it"));
  const V = (a) => -(p.mu / 2) * a * a - (p.g / 4) * a ** 4 + (p.s / 6) * a ** 6;
  const anim = animate(cv, () => {
    const dt = 0.01, sq = Math.sqrt(2 * p.T * dt);
    for (let i = 0; i < 12; i++) {
      const a2 = w[0] * w[0] + w[1] * w[1], f = p.mu + p.g * a2 - p.s * a2 * a2;
      w[0] += dt * (f * w[0] + p.drive) + sq * gauss();
      w[1] += dt * (f * w[1]) + sq * gauss();
      const a = Math.hypot(w[0], w[1]);
      hist[Math.min(59, Math.floor(a / 2.4 * 60))] += 1;
    }
    for (let i = 0; i < 60; i++) hist[i] *= 0.9985;
    trail.push([w[0], w[1]]); if (trail.length > 400) trail.shift();
    const { ctx, w: W, h: H } = fitCanvas(cv);
    ctx.fillStyle = "#04050a"; ctx.fillRect(0, 0, W, H);
    const half = W * 0.55, pad = 26;
    // potential
    let lo = Infinity, hi = -Infinity;
    for (let i = 0; i <= 100; i++) { const v = V((i / 100) * 2.4); lo = Math.min(lo, v); hi = Math.max(hi, v); }
    hi = Math.min(hi, lo + 3);
    const X = (a) => pad + (a / 2.4) * (half - pad - 10), Y = (v) => 14 + (H - 44) * (1 - (clamp(v, lo, hi) - lo) / (hi - lo || 1));
    axes(ctx, pad, 14, half - pad - 10, H - 44);
    const hm = Math.max(...hist) || 1;
    for (let i = 0; i < 60; i++) { const x = X((i / 60) * 2.4), bw = (half - pad - 10) / 60; ctx.fillStyle = "rgba(157,130,255,0.25)"; const hh2 = (hist[i] / hm) * (H - 44) * 0.5; ctx.fillRect(x, H - 30 - hh2, bw, hh2); }
    ctx.beginPath();
    for (let i = 0; i <= 120; i++) { const a = (i / 120) * 2.4; i ? ctx.lineTo(X(a), Y(V(a))) : ctx.moveTo(X(a), Y(V(a))); }
    ctx.strokeStyle = MODCSS.gold; ctx.lineWidth = 2; ctx.stroke();
    const a = Math.hypot(w[0], w[1]);
    ctx.fillStyle = "#fff"; ctx.beginPath(); ctx.arc(X(Math.min(a, 2.4)), Y(V(Math.min(a, 2.4))), 5, 0, TAU); ctx.fill();
    label(ctx, "V(a): the Landau potential", pad + 4, 24, MODCSS.gold);
    label(ctx, "amplitude a →", pad + 4, H - 12);
    label(ctx, "violet: where it has been", half - 150, H - 12, "rgba(157,130,255,0.9)");
    // complex plane
    const cx = half + (W - half) / 2, cy = H / 2, R = Math.min(W - half, H) / 2 - 16, sc = R / 2;
    ctx.strokeStyle = "rgba(150,165,230,0.15)"; ctx.beginPath(); ctx.arc(cx, cy, sc, 0, TAU); ctx.stroke(); ctx.beginPath(); ctx.arc(cx, cy, 2 * sc, 0, TAU); ctx.stroke();
    trail.forEach(([x, y], i) => { ctx.fillStyle = phaseCSS(Math.atan2(y, x), (i / trail.length) * 0.8); ctx.fillRect(cx + x * sc - 1, cy - y * sc - 1, 2, 2); });
    ctx.fillStyle = phaseCSS(Math.atan2(w[1], w[0]), 1); ctx.beginPath(); ctx.arc(cx + w[0] * sc, cy - w[1] * sc, 6, 0, TAU); ctx.fill();
    label(ctx, "w = a e^{iθ} in the plane", cx - R, 12);
    // rest points of the amplitude: da/dt = f(a) a with f(a) = mu + g a^2 - s a^4 (no drive)
    const f = (x) => p.mu + p.g * x * x - p.s * x ** 4;
    const roots = [];
    for (let i = 1; i <= 240; i++) { const a0 = (i - 1) / 100, a1 = i / 100; if (f(a0) * f(a1) < 0) roots.push({ a: (a0 + a1) / 2, stable: f(a0) > 0 }); }
    nt.textContent = `amplitude now ${fmt(a, 2)}. Rest points without drive: a = 0 (${p.mu < 0 ? "stable: quiet" : "unstable"})${roots.map((r) => `, a ≈ ${fmt(r.a, 2)} (${r.stable ? "stable" : "threshold"})`).join("")}. Noise lets it hop between basins; a drive tilts the potential.`;
  });
  return anim;
}

// ---------------------------------------------------------------- Kuramoto: the synchronization transition
function kuramoto(el, opts) {
  const n = opts.n || 32;
  let K = 1.0, sig = 1.0;
  const om = Array.from({ length: n }, gauss), th = Array.from({ length: n }, () => Math.random() * TAU);
  const Rh = [];
  const { cv, ctl, nt } = shell(el, "Many oscillators: synchrony", "");
  ctl.append(slider({ name: "coupling K", min: 0, max: 4, step: 0.01, value: K, fmt: (v) => fmt(v, 2), oninput: (v) => (K = v) }),
    slider({ name: "frequency spread σ", min: 0.1, max: 2, step: 0.01, value: sig, fmt: (v) => fmt(v, 2), oninput: (v) => (sig = v) }),
    h("button", { class: "btn sm", onclick: () => { for (let i = 0; i < n; i++) th[i] = Math.random() * TAU; } }, "scatter the phases"));
  return animate(cv, () => {
    const dt = 0.02;
    for (let s = 0; s < 4; s++) {
      let x = 0, y = 0;
      for (let i = 0; i < n; i++) { x += Math.cos(th[i]); y += Math.sin(th[i]); }
      const R = Math.hypot(x, y) / n, psi = Math.atan2(y, x);
      for (let i = 0; i < n; i++) th[i] += dt * (sig * om[i] + K * R * Math.sin(psi - th[i]));
    }
    let x = 0, y = 0;
    for (let i = 0; i < n; i++) { x += Math.cos(th[i]); y += Math.sin(th[i]); }
    const R = Math.hypot(x, y) / n, psi = Math.atan2(y, x);
    Rh.push(R); if (Rh.length > 300) Rh.shift();
    const { ctx, w: W, h: H } = fitCanvas(cv);
    ctx.fillStyle = "#04050a"; ctx.fillRect(0, 0, W, H);
    const cx = H / 2 + 8, cy = H / 2, rr = H / 2 - 18;
    ctx.strokeStyle = "rgba(150,165,230,0.2)"; ctx.beginPath(); ctx.arc(cx, cy, rr, 0, TAU); ctx.stroke();
    for (let i = 0; i < n; i++) { ctx.fillStyle = phaseCSS(om[i] * 1.2, 1); ctx.beginPath(); ctx.arc(cx + rr * Math.cos(th[i]), cy - rr * Math.sin(th[i]), 4.2, 0, TAU); ctx.fill(); }
    ctx.strokeStyle = "#fff"; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + rr * R * Math.cos(psi), cy - rr * R * Math.sin(psi)); ctx.stroke(); ctx.lineWidth = 1;
    const x0 = H + 30, w0 = W - x0 - 10;
    axes(ctx, x0, 14, w0, H - 40);
    ctx.beginPath(); Rh.forEach((r, i) => { const X = x0 + (i / 300) * w0, Y = 14 + (H - 40) * (1 - r); i ? ctx.lineTo(X, Y) : ctx.moveTo(X, Y); });
    ctx.strokeStyle = MODCSS.L; ctx.lineWidth = 1.8; ctx.stroke(); ctx.lineWidth = 1;
    label(ctx, "order parameter R(t)", x0 + 4, 24, MODCSS.L); label(ctx, "1", x0 - 4, 14, "#8890a8", "right"); label(ctx, "0", x0 - 4, H - 26, "#8890a8", "right");
    const Kc = (2 * sig * Math.sqrt(TAU)) / Math.PI;
    nt.textContent = `R = ${fmt(R, 2)}. Colours are natural frequencies. For Gaussian frequencies the onset of synchrony is K_c = 2/(π g(0)) ≈ ${fmt(Kc, 2)} at this spread: below it R stays near 1/√n, above it a locked cluster grows.`;
  });
}

// ---------------------------------------------------------------- two coupled oscillators
function twoCoupled(el) {
  let C = 0.6, phi = 1.0, T = 0.03;
  let w1 = [1, 0], w2 = [0, 1];
  const dh = [], histo = new Float32Array(48);
  const { cv, ctl, nt } = shell(el, "Two coupled oscillators", "");
  ctl.append(slider({ name: "|C| (bond strength)", min: 0, max: 2, step: 0.01, value: C, fmt: (v) => fmt(v, 2), oninput: (v) => (C = v) }),
    slider({ name: "arg C (the bond's phase)", min: -3.14, max: 3.14, step: 0.01, value: phi, fmt: (v) => `${fmt(v, 2)} rad`, oninput: (v) => (phi = v) }),
    slider({ name: "T (noise)", min: 0, max: 0.3, step: 0.005, value: T, fmt: (v) => fmt(v, 3), oninput: (v) => (T = v) }));
  return animate(cv, () => {
    const dt = 0.01, sq = Math.sqrt(2 * T * dt), cr = C * Math.cos(phi), ci = C * Math.sin(phi);
    for (let s = 0; s < 10; s++) {
      const a1 = w1[0] ** 2 + w1[1] ** 2, a2 = w2[0] ** 2 + w2[1] ** 2;
      const f1 = 1 - a1, f2 = 1 - a2;
      // dw1 += C12 w2, dw2 += conj(C12) w1   (Hermitian)
      const d1 = [f1 * w1[0] + cr * w2[0] - ci * w2[1], f1 * w1[1] + cr * w2[1] + ci * w2[0]];
      const d2 = [f2 * w2[0] + cr * w1[0] + ci * w1[1], f2 * w2[1] + cr * w1[1] - ci * w1[0]];
      w1 = [w1[0] + dt * d1[0] + sq * gauss(), w1[1] + dt * d1[1] + sq * gauss()];
      w2 = [w2[0] + dt * d2[0] + sq * gauss(), w2[1] + dt * d2[1] + sq * gauss()];
    }
    let d = Math.atan2(w1[1], w1[0]) - Math.atan2(w2[1], w2[0]);
    d -= Math.round(d / TAU) * TAU;
    dh.push(d); if (dh.length > 320) dh.shift();
    histo[Math.min(47, Math.floor(((d + Math.PI) / TAU) * 48))] += 1;
    for (let i = 0; i < 48; i++) histo[i] *= 0.996;
    const { ctx, w: W, h: H } = fitCanvas(cv);
    ctx.fillStyle = "#04050a"; ctx.fillRect(0, 0, W, H);
    const cx = H / 2, cy = H / 2, rr = H / 2 - 20;
    ctx.strokeStyle = "rgba(150,165,230,0.2)"; ctx.beginPath(); ctx.arc(cx, cy, rr * 0.6, 0, TAU); ctx.stroke();
    for (const [w, c] of [[w1, MODCSS.P], [w2, MODCSS.H]]) {
      ctx.strokeStyle = c; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + w[0] * rr * 0.6, cy - w[1] * rr * 0.6); ctx.stroke();
    }
    ctx.lineWidth = 1;
    label(ctx, "w₁", 10, 14, MODCSS.P); label(ctx, "w₂", 34, 14, MODCSS.H);
    const x0 = H + 20, w0 = W - x0 - 10, Y = (v) => 14 + ((Math.PI - v) / TAU) * (H - 40);
    axes(ctx, x0, 14, w0, H - 40);
    ctx.strokeStyle = "rgba(255,211,107,0.6)"; ctx.setLineDash([4, 4]); ctx.beginPath(); ctx.moveTo(x0, Y(phi)); ctx.lineTo(x0 + w0, Y(phi)); ctx.stroke(); ctx.setLineDash([]);
    dh.forEach((v, i) => { ctx.fillStyle = MODCSS.L; ctx.fillRect(x0 + (i / 320) * w0, Y(v) - 1, 1.6, 2); });
    const hm = Math.max(...histo) || 1;
    for (let i = 0; i < 48; i++) { const v = -Math.PI + ((i + 0.5) / 48) * TAU; ctx.fillStyle = "rgba(63,224,197,0.35)"; ctx.fillRect(x0 + w0 - (histo[i] / hm) * 60, Y(v) - 2, (histo[i] / hm) * 60, 3); }
    label(ctx, "θ₁ − θ₂ over time; gold: arg C", x0 + 4, 24, MODCSS.gold);
    nt.textContent = `The bond's energy is −|C| a₁a₂ cos(θ₁ − θ₂ − arg C): it is lowest, and the bond satisfied, when the phase difference equals arg C. Its alignment now: cos = ${fmt(Math.cos(d - phi), 2)}. Weaken |C| or raise T and the lock loosens.`;
  });
}

// ---------------------------------------------------------------- the race: derive_race's mean field, its protocol
// 16 registers (the incumbent, the rival, 14 background), two units each; every presentation drives them for 25 tu,
// then a drive-free gap of 1 tu, then the next presentation (derive_race.mf_race / derive_selfmoving.mf_run, mode mu).
// The incumbent starts engaged; the question is who holds the cue after each gap.
function race(el) {
  const MU = -0.2, G = 1, S = 1, NB = 14, EP = 2500, GAP = 100;
  let lam = 4, kappa = 0, ratio = 1.2, T = 0.0, tau = 10;
  const cur = (m) => m * 1.2 * 2 * Math.sqrt(11);
  const hc = cur(0.647), hb = cur(0.21);
  let x, a, step, hist, results;
  const reset = (engaged = true) => {
    x = [engaged ? 0.851 : 0.2, 0.2, ...new Array(NB).fill(0.2)]; a = new Array(NB + 2).fill(0);
    step = 0; hist = []; results = [];
  };
  reset();
  const { cv, ctl, nt } = shell(el, "The race", "");
  ctl.append(
    slider({ name: "rival / incumbent drive", min: 0.8, max: 1.8, step: 0.01, value: ratio, fmt: (v) => fmt(v, 2), oninput: (v) => (ratio = v) }),
    slider({ name: "adaptation κ", min: 0, max: 1, step: 0.01, value: kappa, fmt: (v) => fmt(v, 2), oninput: (v) => (kappa = v) }),
    slider({ name: "inhibition λ", min: 0, max: 6, step: 0.1, value: lam, fmt: (v) => fmt(v, 1), oninput: (v) => (lam = v) }),
    slider({ name: "noise T", min: 0, max: 0.1, step: 0.002, value: T, fmt: (v) => fmt(v, 3), oninput: (v) => (T = v) }),
    h("div", { class: "row" }, h("button", { class: "btn sm", onclick: () => reset(true) }, "start: incumbent engaged"),
      h("button", { class: "btn sm", onclick: () => reset(false) }, "start: all quiet")));
  return animate(cv, () => {
    const dt = 0.01, hv = [hc, ratio * hc, ...new Array(NB).fill(hb)], zero = new Array(NB + 2).fill(0);
    for (let s = 0; s < 40; s++) {
      const t = step % (EP + GAP), gap = t >= EP;
      const h = gap ? zero : hv;
      const P = x.map((v) => 2 * v * v), tot = P.reduce((p, q) => p + q, 0);
      x = x.map((v, r) => Math.max(0, v + dt * ((MU - kappa * a[r] + G * v * v - S * v ** 4 - 2 * lam * (tot - P[r])) * v + h[r]) + Math.sqrt(2 * T * dt) * gauss()));
      a = a.map((q, r) => q + (dt / tau) * (x[r] * x[r] - q));
      if (step % 20 === 0) { let bg = 0; for (let r = 2; r < NB + 2; r++) bg += x[r]; hist.push([x[0], x[1], bg / NB, gap]); if (hist.length > 600) hist.shift(); }
      if (t === 800 && step > EP) results.push(x[0] > x[1] ? "incumbent" : "rival");   // the race window after a gap
      step++;
    }
    const { ctx, w: W, h: H } = fitCanvas(cv);
    ctx.fillStyle = "#04050a"; ctx.fillRect(0, 0, W, H);
    const x0 = 34, w0 = W - x0 - 10, Y = (v) => 14 + (H - 40) * (1 - clamp(v / 1.8, 0, 1));
    axes(ctx, x0, 14, w0, H - 40);
    hist.forEach((p, i) => { if (p[3]) { ctx.fillStyle = "rgba(111,123,255,0.18)"; ctx.fillRect(x0 + (i / 600) * w0, 14, w0 / 600 + 0.5, H - 40); } });
    const cols = [MODCSS.H, MODCSS.P, "rgba(150,165,230,0.45)"];
    for (let r = 2; r >= 0; r--) {
      ctx.beginPath(); hist.forEach((p, i) => { const X = x0 + (i / 600) * w0; i ? ctx.lineTo(X, Y(p[r])) : ctx.moveTo(X, Y(p[r])); });
      ctx.strokeStyle = cols[r]; ctx.lineWidth = r < 2 ? 2.2 : 1; ctx.stroke();
    }
    ctx.lineWidth = 1;
    label(ctx, "violet: the incumbent · amber: the rival · grey: background (mean) · blue bands: the 1-tu gaps", x0 + 4, 24);
    label(ctx, "1.8", x0 - 4, 14, "#8890a8", "right"); label(ctx, "0", x0 - 4, H - 26, "#8890a8", "right");
    const last = results[results.length - 1];
    nt.textContent = `The protocol of derive_race (11.35): 25-tu presentations, a 1-tu drive-free gap, 14 background registers. ${last ? `After the last gap: the ${last} holds the cue.` : "Waiting for the first gap…"} With no noise the rival takes over above a drive ratio of about 1.35 (κ 0; 11.35), and about 1.04 at κ 0.65 (11.41, past a fold near 0.6): the tired incumbent sags in the gap. Without adaptation the gap does not change the margin.`;
  });
}

// ---------------------------------------------------------------- equilibrium propagation, in three oscillators
function epToy(el) {
  const st = { cue: 0.0, target: 2.0, eta: 0.6, nu: 0.5 };
  const Cph = [0.9 * Math.cos(0.7), 0.9 * Math.sin(0.7)];
  let Chl = [0.25 * Math.cos(-2.2), 0.25 * Math.sin(-2.2)];
  let w = [[1, 0], [0.5, 0], [1, 0]];
  const errs = [], phases = [];
  let mode = "free", tmode = 0, acc = { p: [0, 0], m: [0, 0], n: 0 }, learning = true;
  const { cv, ctl, nt } = shell(el, "Learning by equilibrium propagation", "");
  ctl.append(slider({ name: "target answer (phase of L vs P)", min: -3.14, max: 3.14, step: 0.01, value: st.target, fmt: (v) => `${fmt(v, 2)} rad`, oninput: (v) => (st.target = v) }),
    slider({ name: "nudge ν", min: 0.1, max: 1.5, step: 0.01, value: st.nu, fmt: (v) => fmt(v, 2), oninput: (v) => (st.nu = v) }),
    slider({ name: "learning rate η", min: 0, max: 2, step: 0.01, value: st.eta, fmt: (v) => fmt(v, 2), oninput: (v) => (st.eta = v) }),
    h("div", { class: "row" }, h("button", { class: "btn sm", onclick: () => (learning = !learning) }, "pause / resume learning"),
      h("button", { class: "btn sm", onclick: () => { Chl = [0.25 * Math.cos(Math.random() * TAU), 0.25 * Math.sin(Math.random() * TAU)]; } }, "forget")));
  const cm = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]];
  const cj = (a) => [a[0], -a[1]];
  return animate(cv, () => {
    const dt = 0.01, T = 0.01, sq = Math.sqrt(2 * T * dt);
    for (let s = 0; s < 20; s++) {
      const mu = [1, 0.3, 1];
      const drive = [[6 * Math.cos(st.cue), 6 * Math.sin(st.cue)], [0, 0], [0, 0]];
      if (mode !== "free") { const sgn = mode === "plus" ? 1 : -1; const ph = st.cue + st.target; drive[2] = [sgn * st.nu * Math.cos(ph), sgn * st.nu * Math.sin(ph)]; }
      const a2 = w.map((v) => v[0] ** 2 + v[1] ** 2);
      const f = w.map((v, k) => [(mu[k] - a2[k]) * v[0], (mu[k] - a2[k]) * v[1]]);
      const add = (k, c) => { f[k][0] += c[0]; f[k][1] += c[1]; };
      add(1, cm(Cph, w[0])); add(0, cm(cj(Cph), w[1]));
      add(2, cm(Chl, w[1])); add(1, cm(cj(Chl), w[2]));
      w = w.map((v, k) => [v[0] + dt * (f[k][0] + drive[k][0]) + sq * gauss(), v[1] + dt * (f[k][1] + drive[k][1]) + sq * gauss()]);
      tmode++;
      if (mode !== "free" && tmode > 150) { const m = cm(w[2], cj(w[1])); if (mode === "plus") { acc.p[0] += m[0]; acc.p[1] += m[1]; } else { acc.m[0] += m[0]; acc.m[1] += m[1]; } acc.n++; }
      if (tmode >= 400) {
        tmode = 0;
        if (mode === "free") mode = learning ? "plus" : "free";
        else if (mode === "plus") mode = "minus";
        else {
          const n = acc.n / 2 || 1;
          const dM = [(acc.p[0] - acc.m[0]) / (2 * st.nu * n), (acc.p[1] - acc.m[1]) / (2 * st.nu * n)];
          Chl = [Chl[0] + st.eta * dM[0], Chl[1] + st.eta * dM[1]];
          const mag = Math.hypot(...Chl); if (mag > 2) Chl = [Chl[0] * 2 / mag, Chl[1] * 2 / mag];
          acc = { p: [0, 0], m: [0, 0], n: 0 };
          mode = "free";
        }
      }
    }
    const thP = Math.atan2(w[0][1], w[0][0]), thL = Math.atan2(w[2][1], w[2][0]);
    let err = thL - thP - st.target; err -= Math.round(err / TAU) * TAU;
    if (mode === "free") { errs.push(Math.abs(err)); phases.push(Math.atan2(Chl[1], Chl[0])); if (errs.length > 400) { errs.shift(); phases.shift(); } }
    const { ctx, w: W, h: H } = fitCanvas(cv);
    ctx.fillStyle = "#04050a"; ctx.fillRect(0, 0, W, H);
    const pos = [[60, H / 2], [150, H / 2], [240, H / 2]], col = [MODCSS.P, MODCSS.H, MODCSS.L], nm = ["P", "H", "L"];
    ctx.strokeStyle = "rgba(150,165,230,0.35)"; ctx.lineWidth = 1 + 3 * Math.hypot(...Cph); ctx.beginPath(); ctx.moveTo(...pos[0]); ctx.lineTo(...pos[1]); ctx.stroke();
    ctx.strokeStyle = "rgba(63,224,197,0.6)"; ctx.lineWidth = 1 + 3 * Math.hypot(...Chl); ctx.beginPath(); ctx.moveTo(...pos[1]); ctx.lineTo(...pos[2]); ctx.stroke(); ctx.lineWidth = 1;
    w.forEach((v, k) => {
      const [x, y] = pos[k]; const a = Math.hypot(v[0], v[1]), th = Math.atan2(v[1], v[0]);
      ctx.strokeStyle = "rgba(150,165,230,0.25)"; ctx.beginPath(); ctx.arc(x, y, 30, 0, TAU); ctx.stroke();
      ctx.strokeStyle = col[k]; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + Math.cos(th) * 30 * Math.min(a, 1.5) / 1.5, y - Math.sin(th) * 30 * Math.min(a, 1.5) / 1.5); ctx.stroke(); ctx.lineWidth = 1;
      label(ctx, nm[k], x, y + 44, col[k], "center");
    });
    const tph = thP + st.target;
    ctx.strokeStyle = MODCSS.gold; ctx.setLineDash([3, 3]); ctx.beginPath(); ctx.moveTo(240, H / 2); ctx.lineTo(240 + Math.cos(tph) * 34, H / 2 - Math.sin(tph) * 34); ctx.stroke(); ctx.setLineDash([]);
    label(ctx, mode === "free" ? "free window" : mode === "plus" ? "nudged toward (+ν)" : "nudged away (−ν)", 150, 24, mode === "free" ? "#8890a8" : MODCSS.gold, "center");
    const x0 = 300, w0 = W - x0 - 10;
    axes(ctx, x0, 14, w0, H - 40);
    ctx.beginPath(); errs.forEach((e, i) => { const X = x0 + (i / 400) * w0, Y = 14 + (H - 40) * (1 - e / Math.PI); i ? ctx.lineTo(X, Y) : ctx.moveTo(X, Y); });
    ctx.strokeStyle = MODCSS.bad; ctx.lineWidth = 1.6; ctx.stroke(); ctx.lineWidth = 1;
    label(ctx, "|error| of the answer's phase (free windows)", x0 + 4, 24, MODCSS.bad);
    nt.textContent = `Gold dashed: the target on L. Each cycle: a free window, then the mouth nudged toward the target and away; the coupling H→L changes by η(⟨w_L w̄_H⟩₊ − ⟨w_L w̄_H⟩₋)/2ν. Its phase now ${fmt(Math.atan2(Chl[1], Chl[0]), 2)} rad, strength ${fmt(Math.hypot(...Chl), 2)}; error ${fmt(Math.abs(err), 2)} rad.`;
  });
}

// ---------------------------------------------------------------- the CLR drift and its survival line
function besselR0(K) {
  if (K > 30) return 1 - 1 / (2 * K) - 1 / (8 * K * K);
  let i0 = 0, i1 = 0, t0 = 1, t1 = K / 2;
  for (let k = 0; k < 80; k++) {
    i0 += t0; i1 += t1;
    t0 *= (K * K) / (4 * (k + 1) * (k + 1));
    t1 *= (K * K) / (4 * (k + 1) * (k + 2));
  }
  return i1 / i0;
}
function clr(el) {
  let c = 0.75, r = 6.92;
  const { cv, ctl, nt } = shell(el, "The CLR: which bonds survive", "");
  ctl.append(slider({ name: "alignment c = ⟨cos Δφ⟩", min: -0.2, max: 1, step: 0.005, value: c, fmt: (v) => fmt(v, 3), oninput: (v) => (c = v) }),
    slider({ name: "r (1/r = the coupling cost)", min: 2, max: 12, step: 0.01, value: r, fmt: (v) => fmt(v, 2), oninput: (v) => (r = v) }));
  return animate(cv, () => {
    const { ctx, w: W, h: H } = fitCanvas(cv);
    ctx.fillStyle = "#04050a"; ctx.fillRect(0, 0, W, H);
    const half = W * 0.52;
    // K(t) from several starts
    const x0 = 34, w0 = half - x0 - 8, Km = 4, Tm = 30;
    axes(ctx, x0, 14, w0, H - 40);
    for (const K0 of [0.2, 0.8, 1.6, 2.5, 3.6]) {
      let K = K0;
      ctx.beginPath(); ctx.moveTo(x0, 14 + (H - 40) * (1 - K / Km));
      for (let i = 1; i <= 300; i++) { for (let s = 0; s < 5; s++) K = Math.max(0, K + 0.02 * (c * besselR0(K) - (2 * K) / r)); ctx.lineTo(x0 + (i / 300) * w0, 14 + (H - 40) * (1 - Math.min(K, Km) / Km)); }
      ctx.strokeStyle = c > 4 / r ? MODCSS.good : MODCSS.bad; ctx.lineWidth = 1.6; ctx.stroke(); ctx.lineWidth = 1;
    }
    label(ctx, "K(t) from five starts", x0 + 4, 24); label(ctx, `${Km}`, x0 - 4, 14, "#8890a8", "right"); label(ctx, "0", x0 - 4, H - 26, "#8890a8", "right"); label(ctx, `time → (${Tm} units)`, x0 + 4, H - 12);
    // equilibria vs c
    const x1 = half + 30, w1 = W - x1 - 10;
    axes(ctx, x1, 14, w1, H - 40);
    const X = (cc) => x1 + ((cc + 0.2) / 1.2) * w1, Y = (K) => 14 + (H - 40) * (1 - Math.min(K, Km) / Km);
    ctx.fillStyle = MODCSS.H;
    for (let i = 0; i <= 240; i++) {
      const cc = -0.2 + (i / 240) * 1.2;
      let K = 3;
      for (let s = 0; s < 400; s++) K = Math.max(0, K + 0.05 * (cc * besselR0(K) - (2 * K) / r));
      ctx.fillRect(X(cc), Y(K) - 1, 2, 2);
    }
    ctx.strokeStyle = MODCSS.gold; ctx.setLineDash([4, 4]); ctx.beginPath(); ctx.moveTo(X(4 / r), 14); ctx.lineTo(X(4 / r), H - 26); ctx.stroke(); ctx.setLineDash([]);
    ctx.strokeStyle = "#fff"; ctx.beginPath(); ctx.moveTo(X(c), 14); ctx.lineTo(X(c), H - 26); ctx.stroke();
    label(ctx, "the coupling a bond settles at, vs c", x1 + 4, 24, MODCSS.H); label(ctx, `4/r = ${fmt(4 / r, 3)}`, X(4 / r) + 4, 40, MODCSS.gold);
    label(ctx, "c →", x1 + w1 - 24, H - 12);
    nt.textContent = `K̇ = η[c·R₀(K) − 2K/r], with R₀ = I₁/I₀. A bond keeps a positive coupling exactly when c > 4/r (CLRBondCollapse.lean, proven); at r* = 6.92 the line is 0.578. Now c ${c > 4 / r ? ">" : "≤"} 4/r: the bond ${c > 4 / r ? "survives" : "decays to zero"}.`;
  });
}

// ---------------------------------------------------------------- the evidence gate (reset CUSUM)
function cusum(el) {
  const alpha = 0.01, bar = Math.log(1 / alpha), cap = 0.5 * Math.log(1 / alpha);
  let pFail = 0.5, auto = false, S = 0, trials = 0, fails = 0, canon = true;
  const seq = [];
  const { cv, ctl, nt } = shell(el, "The evidence gate", "");
  // canon (EvidenceGatedRevision.lean, opens_iff_run): once S reaches the bar the gate stays open, and every further
  // failure of the run is a revision, until a success resets S. FEMSG (the standing organism) restarts S on opening:
  // the porting error DESIGN 11.32 found (FEMSG2 implements the canon's reset).
  const step = (fail) => {
    if (!fail) { S = 0; trials++; seq.push({ S, fail, rev: false }); }
    else {
      const eps = (fails + 1) / (trials + 2);
      const open = S >= bar - 1e-9;
      if (!open) S += Math.min(Math.log(1 / eps), cap);
      trials++; fails++;
      const rev = S >= bar - 1e-9;
      seq.push({ S: Math.min(S, bar), fail, rev });
      if (rev && !canon) S = 0;
    }
    if (seq.length > 80) seq.shift();
  };
  const modeBtn = h("button", { class: "btn sm on", onclick: () => { canon = !canon; modeBtn.textContent = canon ? "canon: open until a success" : "FEMSG: restart on opening"; } }, "canon: open until a success");
  ctl.append(h("div", { class: "row" }, h("button", { class: "btn sm good", onclick: () => step(false) }, "success"), h("button", { class: "btn sm bad", onclick: () => step(true) }, "failure")),
    slider({ name: "failure rate (auto)", min: 0, max: 1, step: 0.01, value: pFail, fmt: (v) => fmt(v, 2), oninput: (v) => (pFail = v) }),
    h("div", { class: "row" }, h("button", { class: "btn sm", onclick: () => (auto = !auto) }, "auto on / off"), h("button", { class: "btn sm", onclick: () => { S = 0; trials = 0; fails = 0; seq.length = 0; } }, "reset")),
    modeBtn);
  let tAcc = 0;
  return animate(cv, (dt) => {
    tAcc += dt;
    if (auto && tAcc > 0.35) { tAcc = 0; step(Math.random() < pFail); }
    const { ctx, w: W, h: H } = fitCanvas(cv);
    ctx.fillStyle = "#04050a"; ctx.fillRect(0, 0, W, H);
    const x0 = 34, w0 = W - x0 - 10, Y = (v) => 14 + (H - 40) * (1 - v / (bar * 1.1));
    axes(ctx, x0, 14, w0, H - 40);
    ctx.strokeStyle = MODCSS.gold; ctx.setLineDash([4, 4]); ctx.beginPath(); ctx.moveTo(x0, Y(bar)); ctx.lineTo(x0 + w0, Y(bar)); ctx.stroke(); ctx.setLineDash([]);
    label(ctx, `revise at log(1/α) = ${fmt(bar, 2)}`, x0 + 6, Y(bar) - 8, MODCSS.gold);
    seq.forEach((s, i) => {
      const X = x0 + ((i + 0.5) / 80) * w0;
      ctx.fillStyle = s.rev ? MODCSS.gold : s.fail ? MODCSS.bad : MODCSS.good;
      ctx.fillRect(X - 3, Y(s.S), 6, H - 26 - Y(s.S) + 1);
      if (s.rev) label(ctx, "revise", X, Y(bar) - 20, MODCSS.gold, "center");
    });
    nt.textContent = `S = ${fmt(S, 2)} after ${trials} trials (${fails} failures). Each own-looking failure adds min(log(1/ε), log(1/α)/2), with ε the register's own failure rate; any success resets S, and at least two failures in a row are needed to reopen a consolidated memory. ${canon ? "Canon: once open, every failure of the run revises until a success." : "FEMSG restarts S on opening, so the next failure is held again (the porting error of 11.32)."}`;
  });
}

export const WIDGETS = { "stuart-landau": stuartLandau, kuramoto, "two-coupled": twoCoupled, race, "ep-toy": epToy, clr, cusum };

export function mountWidgets(root, list) {
  const handles = [];
  root.querySelectorAll(".widget-slot").forEach((slot) => {
    const spec = list[+slot.dataset.widget];
    const fn = spec && WIDGETS[spec.name];
    if (fn) handles.push(fn(slot, spec.opts || {}));
    else slot.append(h("div", { class: "widget-note" }, `(no widget named ${spec ? spec.name : "?"})`));
  });
  return () => handles.forEach((x) => x && x.stop && x.stop());
}
