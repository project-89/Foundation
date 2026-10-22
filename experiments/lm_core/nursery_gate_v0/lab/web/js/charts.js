// Canvas charts for the organism. All draw from the current scope; none keeps its own copy of the physics.

import { fitCanvas, phaseRGB, phaseCSS, PHASE_COLOR, clamp, MODCSS } from "./util.js";
import { PHASES } from "./data.js";

export const ACTION_COLORS = ["#3fe0c5", "#5cc8ff", "#c58bff", "#ffd36b"];
const GRID = "rgba(150,165,230,0.08)";
const AXIS = "rgba(150,165,230,0.35)";
const TXT = "#8890a8";

function axisText(ctx, s, x, y, align = "left") {
  ctx.fillStyle = TXT; ctx.font = "10px JetBrains Mono, monospace"; ctx.textAlign = align; ctx.textBaseline = "middle";
  ctx.fillText(s, x, y);
}

export function spark(cv, vals, { color = "#82a8ff", min, max, fill = true, line = null } = {}) {
  const { ctx, w, h } = fitCanvas(cv);
  ctx.clearRect(0, 0, w, h);
  const v = vals.filter((x) => x != null && Number.isFinite(x));
  if (v.length < 2) return;
  const lo = min ?? Math.min(...v), hi = max ?? Math.max(...v), span = hi - lo || 1;
  const X = (i) => (i / (vals.length - 1)) * w, Y = (x) => h - 2 - ((x - lo) / span) * (h - 4);
  if (line != null) { ctx.strokeStyle = "rgba(255,211,107,0.35)"; ctx.setLineDash([2, 3]); ctx.beginPath(); ctx.moveTo(0, Y(line)); ctx.lineTo(w, Y(line)); ctx.stroke(); ctx.setLineDash([]); }
  ctx.beginPath();
  let started = false;
  vals.forEach((x, i) => { if (x == null || !Number.isFinite(x)) return; if (!started) { ctx.moveTo(X(i), Y(x)); started = true; } else ctx.lineTo(X(i), Y(x)); });
  ctx.strokeStyle = color; ctx.lineWidth = 1.3; ctx.stroke();
  if (fill) {
    ctx.lineTo(w, h); ctx.lineTo(0, h); ctx.closePath();
    const g = ctx.createLinearGradient(0, 0, 0, h); g.addColorStop(0, color + "40"); g.addColorStop(1, color + "00");
    ctx.fillStyle = g; ctx.fill();
  }
}

// ---------------------------------------------------------------- the kymograph: the organism's piano roll
// rows: P 0-15 (top), the 16 registers' 32 units, L 0-15 (bottom); hue = phase (gauge-fixed), brightness = amplitude
export const KYMO_ROWS = [...Array(16).keys(), ...Array.from({ length: 32 }, (_, i) => 32 + i), ...Array.from({ length: 16 }, (_, i) => 16 + i)];
export class Kymo {
  constructor(cv) { this.cv = cv; this.off = document.createElement("canvas"); this.cols = 0; }
  draw(frames, { gauge = true, playheadT = null, t0 = 0, t1 = 1 } = {}) {
    const { ctx, w, h } = fitCanvas(this.cv);
    ctx.fillStyle = "#04050a"; ctx.fillRect(0, 0, w, h);
    const n = frames.length;
    if (!n) return;
    const cols = Math.min(n, Math.max(64, Math.floor(w)));
    this.off.width = cols; this.off.height = 64;
    const octx = this.off.getContext("2d");
    const img = octx.createImageData(cols, 64);
    for (let c = 0; c < cols; c++) {
      const f = frames[Math.min(n - 1, Math.floor((c / cols) * n))];
      let zx = 0, zy = 0;
      for (let k = 0; k < 16; k++) { zx += f.re[k]; zy += f.im[k]; }
      const psi = gauge ? Math.atan2(zy, zx) : 0;
      for (let row = 0; row < 64; row++) {
        const k = KYMO_ROWS[row];
        const a = Math.hypot(f.re[k], f.im[k]);
        const ref = k >= 32 ? 1.45 : k < 16 ? 1.9 : 1.0;
        const b = clamp(a / ref, 0, 1);
        const br = k >= 32 ? Math.pow(b, 0.9) : 0.15 + 0.85 * b;
        const [r, g, bb] = phaseRGB(Math.atan2(f.im[k], f.re[k]) - psi);
        const o = (row * cols + c) * 4;
        img.data[o] = 255 * r * br; img.data[o + 1] = 255 * g * br; img.data[o + 2] = 255 * bb * br; img.data[o + 3] = 255;
      }
    }
    octx.putImageData(img, 0, 0);
    ctx.imageSmoothingEnabled = false;
    const L = 26;
    ctx.drawImage(this.off, L, 0, w - L, h);
    const rowH = h / 64;
    ctx.fillStyle = "rgba(4,5,10,0.85)"; ctx.fillRect(0, 0, L, h);
    [[0, 16, "P", MODCSS.P], [16, 48, "H", MODCSS.H], [48, 64, "L", MODCSS.L]].forEach(([a, b, s, c]) => {
      ctx.fillStyle = c; ctx.fillRect(L - 3, a * rowH + 1, 2, (b - a) * rowH - 2);
      ctx.font = "600 10px Instrument Sans, sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.fillText(s, 10, ((a + b) / 2) * rowH);
    });
    ctx.strokeStyle = "rgba(4,5,10,0.9)"; ctx.lineWidth = 1;
    for (const r of [16, 48]) { ctx.beginPath(); ctx.moveTo(L, r * rowH); ctx.lineTo(w, r * rowH); ctx.stroke(); }
    if (playheadT != null && t1 > t0) {
      const x = L + ((playheadT - t0) / (t1 - t0)) * (w - L);
      ctx.strokeStyle = "rgba(255,255,255,0.7)"; ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, h); ctx.stroke();
    }
  }
}

// ---------------------------------------------------------------- the race: every register's amplitude through the episode
export function race(cv, frames, org, { winner = -1, selected = -1, t0, t1, playheadT, segments = [] } = {}) {
  const { ctx, w, h } = fitCanvas(cv);
  ctx.clearRect(0, 0, w, h);
  if (!frames.length || !org) return;
  const pad = { l: 30, r: 8, t: 6, b: 14 };
  const W = w - pad.l - pad.r, H = h - pad.t - pad.b;
  const X = (t) => pad.l + ((t - t0) / Math.max(1, t1 - t0)) * W;
  const Y = (a) => pad.t + H - clamp(a / 1.7, 0, 1) * H;
  for (const s of segments) {
    if (s.t0 + s.steps < t0 || s.t0 > t1) continue;
    const x0 = Math.max(pad.l, X(s.t0)), x1 = Math.min(pad.l + W, X(s.t0 + s.steps));
    ctx.fillStyle = (PHASE_COLOR[s.phase] || "#333") + "16"; ctx.fillRect(x0, pad.t, x1 - x0, H);
  }
  ctx.strokeStyle = GRID;
  for (const a of [0.5, 1.0, 1.5]) { ctx.beginPath(); ctx.moveTo(pad.l, Y(a)); ctx.lineTo(pad.l + W, Y(a)); ctx.stroke(); axisText(ctx, a.toFixed(1), pad.l - 4, Y(a), "right"); }
  const order = [...Array(org.nReg).keys()].sort((a, b) => (a === winner || a === selected) - (b === winner || b === selected));
  for (const r of order) {
    const u = org.regs[r];
    ctx.beginPath();
    frames.forEach((f, i) => {
      let a = 0;
      for (const k of u) a += Math.hypot(f.re[k], f.im[k]);
      a /= u.length;
      const x = X(f.t), y = Y(a);
      if (i) ctx.lineTo(x, y); else ctx.moveTo(x, y);
    });
    const hot = r === winner, sel = r === selected;
    ctx.strokeStyle = sel ? "#ffffff" : hot ? MODCSS.H : "rgba(157,130,255,0.22)";
    ctx.lineWidth = hot || sel ? 2 : 1;
    ctx.stroke();
    if (hot || sel) { const f = frames[frames.length - 1]; let a = 0; for (const k of u) a += Math.hypot(f.re[k], f.im[k]); axisText(ctx, `r${r}`, Math.min(X(f.t) + 3, w - 22), Y(a / u.length) - 7); }
  }
  if (playheadT != null) { ctx.strokeStyle = "rgba(255,255,255,0.5)"; ctx.beginPath(); ctx.moveTo(X(playheadT), pad.t); ctx.lineTo(X(playheadT), pad.t + H); ctx.stroke(); }
}

// ---------------------------------------------------------------- MOUTH: L's agreement with each action code
export function mouthChart(cv, frames, org, { t0, t1, correct = null, playheadT } = {}) {
  const { ctx, w, h } = fitCanvas(cv);
  ctx.clearRect(0, 0, w, h);
  if (!frames.length || !org) return;
  const pad = { l: 30, r: 8, t: 6, b: 14 };
  const W = w - pad.l - pad.r, H = h - pad.t - pad.b;
  const X = (t) => pad.l + ((t - t0) / Math.max(1, t1 - t0)) * W, Y = (m) => pad.t + H - clamp(m, 0, 1) * H;
  ctx.strokeStyle = GRID;
  for (const m of [0.25, 0.5, 0.75, 1]) { ctx.beginPath(); ctx.moveTo(pad.l, Y(m)); ctx.lineTo(pad.l + W, Y(m)); ctx.stroke(); axisText(ctx, m.toFixed(2), pad.l - 4, Y(m), "right"); }
  for (let a = 0; a < org.nAct; a++) {
    ctx.beginPath();
    frames.forEach((f, i) => {
      let x = 0, y = 0;
      for (let j = 0; j < 16; j++) { const p = Math.atan2(f.im[16 + j], f.re[16 + j]) - org.codes[a][j]; x += Math.cos(p); y += Math.sin(p); }
      const m = Math.hypot(x, y) / 16;
      if (i) ctx.lineTo(X(f.t), Y(m)); else ctx.moveTo(X(f.t), Y(m));
    });
    ctx.strokeStyle = ACTION_COLORS[a]; ctx.lineWidth = a === correct ? 2.2 : 1.2; ctx.globalAlpha = a === correct || correct == null ? 1 : 0.65;
    ctx.stroke(); ctx.globalAlpha = 1;
  }
  if (playheadT != null) { ctx.strokeStyle = "rgba(255,255,255,0.5)"; ctx.beginPath(); ctx.moveTo(X(playheadT), pad.t); ctx.lineTo(X(playheadT), pad.t + H); ctx.stroke(); }
}

// ---------------------------------------------------------------- the protocol ribbon
export function timeline(cv, { segments, episodes, t0, t1, playheadT, liveEdge = false }) {
  const { ctx, w, h } = fitCanvas(cv);
  ctx.clearRect(0, 0, w, h);
  const X = (t) => ((t - t0) / Math.max(1, t1 - t0)) * w;
  const top = 14, bandH = h - top - 4;
  ctx.fillStyle = "#070a12"; ctx.fillRect(0, top, w, bandH);
  for (const s of segments) {
    const a = s.t0, b = s.t0 + s.steps;
    if (b < t0 || a > t1) continue;
    const x0 = Math.max(0, X(a)), x1 = Math.min(w, X(b));
    ctx.fillStyle = PHASE_COLOR[s.phase] || "#333";
    ctx.globalAlpha = s.mode === "eval" ? 0.45 : 0.85;
    ctx.fillRect(x0, top + 2, Math.max(1, x1 - x0 - 0.5), bandH - 4);
  }
  ctx.globalAlpha = 1;
  for (const e of episodes) {
    if (e.t1 < t0 || e.t0 > t1) continue;
    const x = X(e.t0);
    ctx.fillStyle = "rgba(255,255,255,0.12)"; ctx.fillRect(x, top, 1, bandH);
    if (e.reward != null && e.mode !== "eval") {
      ctx.fillStyle = e.reward ? MODCSS.good : MODCSS.bad;
      ctx.beginPath(); ctx.arc(Math.max(3, X((e.t0 + e.t1) / 2)), 7, 2.6, 0, Math.PI * 2); ctx.fill();
    } else if (e.reward != null) {
      ctx.fillStyle = e.reward ? "rgba(99,230,154,0.55)" : "rgba(255,107,114,0.55)";
      ctx.fillRect(Math.max(0, X((e.t0 + e.t1) / 2)) - 1, 5, 2, 4);
    }
  }
  if (playheadT != null) {
    const x = X(playheadT);
    ctx.fillStyle = "#fff"; ctx.fillRect(x - 1, top - 2, 2, bandH + 4);
    ctx.beginPath(); ctx.moveTo(x - 5, top - 4); ctx.lineTo(x + 5, top - 4); ctx.lineTo(x, top + 2); ctx.fill();
  }
  if (liveEdge) { ctx.fillStyle = "rgba(99,230,154,0.8)"; ctx.fillRect(w - 2, top, 2, bandH); }
}

// ---------------------------------------------------------------- the coupling matrix: |C| as brightness, arg C as hue
export function heatmap(cv, org, { delta = null, order = KYMO_ROWS, hover = null } = {}) {
  const { ctx, w, h } = fitCanvas(cv);
  ctx.fillStyle = "#04050a"; ctx.fillRect(0, 0, w, h);
  if (!org) return;
  const N = org.N, off = document.createElement("canvas");
  off.width = N; off.height = N;
  const octx = off.getContext("2d"), img = octx.createImageData(N, N);
  const cmax = org.cmax || 1;
  for (let a = 0; a < N; a++) for (let b = 0; b < N; b++) {
    const i = order[a], j = order[b];
    let re = org.Cre[i * N + j], im = org.Cim[i * N + j];
    if (delta) { re -= delta.re[i * N + j]; im -= delta.im[i * N + j]; }
    const m = Math.hypot(re, im) / (delta ? Math.max(1e-9, delta.max) : cmax);
    const br = Math.pow(clamp(m, 0, 1), 0.6);
    const [r, g, bb] = phaseRGB(Math.atan2(im, re));
    const o = (a * N + b) * 4;
    img.data[o] = 255 * r * br; img.data[o + 1] = 255 * g * br; img.data[o + 2] = 255 * bb * br; img.data[o + 3] = 255;
  }
  octx.putImageData(img, 0, 0);
  const S = Math.min(w, h) - 22, x0 = 18, y0 = 4;
  ctx.imageSmoothingEnabled = false;
  ctx.drawImage(off, x0, y0, S, S);
  const cell = S / N;
  ctx.strokeStyle = "rgba(255,255,255,0.18)";
  for (const r of [16, 48]) {
    ctx.beginPath(); ctx.moveTo(x0, y0 + r * cell); ctx.lineTo(x0 + S, y0 + r * cell); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x0 + r * cell, y0); ctx.lineTo(x0 + r * cell, y0 + S); ctx.stroke();
  }
  [[0, 16, "P", MODCSS.P], [16, 48, "H", MODCSS.H], [48, 64, "L", MODCSS.L]].forEach(([a, b, s, c]) => {
    ctx.fillStyle = c; ctx.font = "600 10px Instrument Sans, sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
    ctx.fillText(s, 8, y0 + ((a + b) / 2) * cell); ctx.fillText(s, x0 + ((a + b) / 2) * cell, y0 + S + 9);
  });
  if (hover) { ctx.strokeStyle = "#fff"; ctx.strokeRect(x0 + hover[1] * cell, y0 + hover[0] * cell, cell, cell); }
  return { x0, y0, S, cell };
}

// ---------------------------------------------------------------- spectra and distributions
export function stems(cv, vals, { color = "#82a8ff", zero = true, label = "" } = {}) {
  const { ctx, w, h } = fitCanvas(cv);
  ctx.clearRect(0, 0, w, h);
  if (!vals || !vals.length) return;
  const pad = { l: 34, r: 6, t: 8, b: 14 };
  const lo = Math.min(0, ...vals), hi = Math.max(0, ...vals), span = hi - lo || 1;
  const W = w - pad.l - pad.r, H = h - pad.t - pad.b;
  const Y = (v) => pad.t + H - ((v - lo) / span) * H;
  ctx.strokeStyle = AXIS; ctx.beginPath(); ctx.moveTo(pad.l, Y(0)); ctx.lineTo(pad.l + W, Y(0)); ctx.stroke();
  axisText(ctx, hi.toFixed(2), pad.l - 4, Y(hi), "right"); axisText(ctx, lo.toFixed(2), pad.l - 4, Y(lo), "right");
  vals.forEach((v, i) => {
    const x = pad.l + ((i + 0.5) / vals.length) * W;
    ctx.strokeStyle = color; ctx.lineWidth = 1.2;
    ctx.beginPath(); ctx.moveTo(x, Y(zero ? 0 : lo)); ctx.lineTo(x, Y(v)); ctx.stroke();
    ctx.fillStyle = color; ctx.beginPath(); ctx.arc(x, Y(v), 1.8, 0, Math.PI * 2); ctx.fill();
  });
  if (label) axisText(ctx, label, pad.l + 4, pad.t + 4);
}

export function scatter(cv, pts, { xlab = "", ylab = "", xr, yr, vline = null } = {}) {
  const { ctx, w, h } = fitCanvas(cv);
  ctx.clearRect(0, 0, w, h);
  if (!pts.length) return;
  const pad = { l: 40, r: 10, t: 10, b: 24 };
  const xs = pts.map((p) => p.x), ys = pts.map((p) => p.y);
  const [x0, x1] = xr || [Math.min(...xs), Math.max(...xs)], [y0, y1] = yr || [Math.min(...ys), Math.max(...ys)];
  const W = w - pad.l - pad.r, H = h - pad.t - pad.b;
  const X = (x) => pad.l + ((x - x0) / (x1 - x0 || 1)) * W, Y = (y) => pad.t + H - ((y - y0) / (y1 - y0 || 1)) * H;
  ctx.strokeStyle = GRID;
  ctx.strokeRect(pad.l, pad.t, W, H);
  if (vline != null) { ctx.strokeStyle = "rgba(255,211,107,0.5)"; ctx.setLineDash([3, 3]); ctx.beginPath(); ctx.moveTo(X(vline), pad.t); ctx.lineTo(X(vline), pad.t + H); ctx.stroke(); ctx.setLineDash([]); }
  for (const p of pts) { ctx.fillStyle = p.c || "#82a8ff"; ctx.beginPath(); ctx.arc(X(p.x), Y(p.y), p.r || 2.4, 0, Math.PI * 2); ctx.fill(); }
  axisText(ctx, xlab, pad.l + W / 2, h - 7, "center");
  axisText(ctx, `${x0.toPrecision(2)}`, pad.l, h - 7, "left"); axisText(ctx, `${x1.toPrecision(2)}`, pad.l + W, h - 7, "right");
  axisText(ctx, `${y1.toPrecision(2)}`, pad.l - 4, pad.t + 4, "right"); axisText(ctx, `${y0.toPrecision(2)}`, pad.l - 4, pad.t + H, "right");
  if (ylab) { ctx.save(); ctx.translate(10, pad.t + H / 2); ctx.rotate(-Math.PI / 2); axisText(ctx, ylab, 0, 0, "center"); ctx.restore(); }
}

export function hist(cv, bins, { range = [-1, 1], line = null, color = "#82a8ff", lineLabel = "" } = {}) {
  const { ctx, w, h } = fitCanvas(cv);
  ctx.clearRect(0, 0, w, h);
  if (!bins || !bins.length) return;
  const pad = { l: 8, r: 8, t: 10, b: 16 };
  const W = w - pad.l - pad.r, H = h - pad.t - pad.b, mx = Math.max(1, ...bins);
  const bw = W / bins.length;
  bins.forEach((b, i) => {
    const v = range[0] + ((i + 0.5) / bins.length) * (range[1] - range[0]);
    ctx.fillStyle = line != null && v < line ? "rgba(255,107,114,0.75)" : color;
    const hh = (b / mx) * H;
    ctx.fillRect(pad.l + i * bw + 1, pad.t + H - hh, bw - 2, hh);
  });
  if (line != null) {
    const x = pad.l + ((line - range[0]) / (range[1] - range[0])) * W;
    ctx.strokeStyle = MODCSS.gold; ctx.setLineDash([3, 3]); ctx.beginPath(); ctx.moveTo(x, pad.t - 4); ctx.lineTo(x, pad.t + H); ctx.stroke(); ctx.setLineDash([]);
    axisText(ctx, lineLabel, x + 4, pad.t, "left");
  }
  axisText(ctx, range[0].toFixed(0), pad.l, h - 6, "left"); axisText(ctx, range[1].toFixed(0), pad.l + W, h - 6, "right");
}

// ---------------------------------------------------------------- a phase dial: 16 sites on a ring
export function dial(cv, phases, { amps = null, mask = null, color = null, label = "", ref = 0 } = {}) {
  const { ctx, w, h } = fitCanvas(cv);
  ctx.clearRect(0, 0, w, h);
  if (Math.min(w, h) < 20) return;                       // hidden (a folded section): nothing to draw
  const cx = w / 2, cy = h / 2, R = Math.min(w, h) / 2 - 6;
  ctx.strokeStyle = "rgba(150,165,230,0.18)"; ctx.lineWidth = 1;
  ctx.beginPath(); ctx.arc(cx, cy, R * 0.72, 0, Math.PI * 2); ctx.stroke();
  const n = phases.length;
  for (let j = 0; j < n; j++) {
    const a = (j / n) * Math.PI * 2 - Math.PI / 2;
    const x = cx + Math.cos(a) * R * 0.72, y = cy + Math.sin(a) * R * 0.72;
    const on = !mask || mask[j];
    const amp = amps ? clamp(amps[j], 0, 1.2) : 1;
    const r = (2 + 3.2 * amp) * (R / 30);
    ctx.fillStyle = on ? (color || phaseCSS(phases[j] - ref, 1)) : "rgba(90,97,120,0.35)";
    ctx.beginPath(); ctx.arc(x, y, Math.max(1.5, r), 0, Math.PI * 2); ctx.fill();
    if (on) {
      const p = phases[j] - ref;
      ctx.strokeStyle = phaseCSS(p, 0.9);
      ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + Math.cos(p) * r * 1.9, y - Math.sin(p) * r * 1.9); ctx.stroke();
    }
  }
  if (label) { ctx.fillStyle = "#e6e8f2"; ctx.font = "500 11px JetBrains Mono, monospace"; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.fillText(label, cx, cy); }
}

// ---------------------------------------------------------------- learning curves (episode-level)
export function curves(cv, series, { yr = [0, 1], xr = null, xlab = "episode", marks = [], cursor = null } = {}) {
  const { ctx, w, h } = fitCanvas(cv);
  ctx.clearRect(0, 0, w, h);
  const pad = { l: 46, r: 10, t: 8, b: 20 };
  const W = w - pad.l - pad.r, H = h - pad.t - pad.b;
  const allX = series.flatMap((s) => s.pts.map((p) => p[0]));
  if (!allX.length) return;
  const [x0, x1] = xr || [Math.min(...allX), Math.max(...allX)];
  const X = (x) => pad.l + ((x - x0) / (x1 - x0 || 1)) * W, Y = (y) => pad.t + H - ((y - yr[0]) / (yr[1] - yr[0])) * H;
  ctx.strokeStyle = GRID;
  for (let i = 0; i <= 4; i++) { const y = yr[0] + ((yr[1] - yr[0]) * i) / 4; ctx.beginPath(); ctx.moveTo(pad.l, Y(y)); ctx.lineTo(pad.l + W, Y(y)); ctx.stroke(); axisText(ctx, y.toFixed(2), pad.l - 4, Y(y), "right"); }
  for (const m of marks) { ctx.strokeStyle = m.color || "rgba(255,255,255,0.15)"; ctx.setLineDash([2, 3]); ctx.beginPath(); ctx.moveTo(X(m.x), pad.t); ctx.lineTo(X(m.x), pad.t + H); ctx.stroke(); ctx.setLineDash([]); if (m.label) axisText(ctx, m.label, X(m.x) + 3, pad.t + 6); }
  for (const s of series) {
    if (!s.pts.length) continue;
    ctx.beginPath();
    s.pts.forEach(([x, y], i) => (i ? ctx.lineTo(X(x), Y(y)) : ctx.moveTo(X(x), Y(y))));
    ctx.strokeStyle = s.color; ctx.lineWidth = s.width || 1.6; ctx.globalAlpha = s.alpha ?? 1;
    if (s.dash) ctx.setLineDash(s.dash);
    ctx.stroke(); ctx.setLineDash([]); ctx.globalAlpha = 1;
    if (s.dots) for (const [x, y] of s.pts) { ctx.fillStyle = s.color; ctx.beginPath(); ctx.arc(X(x), Y(y), 2.4, 0, Math.PI * 2); ctx.fill(); }
  }
  if (cursor != null) { ctx.strokeStyle = "rgba(255,255,255,0.55)"; ctx.beginPath(); ctx.moveTo(X(cursor), pad.t); ctx.lineTo(X(cursor), pad.t + H); ctx.stroke(); }
  axisText(ctx, xlab, pad.l + W / 2, h - 6, "center");
  axisText(ctx, String(Math.round(x0)), pad.l, h - 6, "left"); axisText(ctx, String(Math.round(x1)), pad.l + W, h - 6, "right");
}

export { PHASES };
