// Shared helpers: DOM, events, numbers, colour (the phase wheel), canvases, tooltips, toasts, the explanation drawer.

export const $ = (sel, root = document) => root.querySelector(sel);
export const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));

// Element.append that skips null/false (the native one prints "null")
export function put(el, ...kids) { el.append(...kids.flat().filter((k) => k != null && k !== false)); return el; }

export function h(tag, attrs = {}, ...kids) {
  const el = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v == null || v === false) continue;
    if (k === "class") el.className = v;
    else if (k === "style" && typeof v === "object") Object.assign(el.style, v);
    else if (k.startsWith("on") && typeof v === "function") el.addEventListener(k.slice(2), v);
    else if (k === "html") el.innerHTML = v;
    else el.setAttribute(k, v === true ? "" : v);
  }
  for (const kid of kids.flat()) {
    if (kid == null || kid === false) continue;
    el.append(kid instanceof Node ? kid : document.createTextNode(String(kid)));
  }
  return el;
}

export class Emitter {
  constructor() { this._h = {}; }
  on(ev, fn) { (this._h[ev] ||= []).push(fn); return () => this.off(ev, fn); }
  off(ev, fn) { this._h[ev] = (this._h[ev] || []).filter((f) => f !== fn); }
  emit(ev, ...a) { for (const fn of this._h[ev] || []) fn(...a); }
}

export const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const TAU = Math.PI * 2;
export const wrap = (x) => { x = (x + Math.PI) % TAU; if (x < 0) x += TAU; return x - Math.PI; };

export function fmt(x, d = 3) {
  if (x == null || Number.isNaN(x)) return "–";
  if (typeof x !== "number") return String(x);
  const ax = Math.abs(x);
  if (ax !== 0 && (ax < 1e-3 || ax >= 1e5)) return x.toExponential(2);
  return x.toFixed(d);
}
export const pct = (x, d = 0) => (x == null ? "–" : `${(100 * x).toFixed(d)}%`);
export function tu(steps, dt = 0.01) { return (steps * dt); }
export function fmtTime(steps, dt = 0.01) {
  const t = steps * dt;
  return t < 1000 ? `${t.toFixed(1)} tu` : `${(t / 1000).toFixed(2)} ktu`;
}
export function fmtBytes(n) {
  if (n < 1024) return `${n} B`;
  if (n < 1048576) return `${(n / 1024).toFixed(1)} KB`;
  if (n < 1073741824) return `${(n / 1048576).toFixed(1)} MB`;
  return `${(n / 1073741824).toFixed(2)} GB`;
}
export function ago(iso) {
  if (!iso) return "";
  const s = (Date.now() - new Date(iso).getTime()) / 1000;
  if (s < 60) return "just now";
  if (s < 3600) return `${Math.round(s / 60)} min ago`;
  if (s < 86400) return `${Math.round(s / 3600)} h ago`;
  return `${Math.round(s / 86400)} d ago`;
}

// ---------------------------------------------------------------- float16
export const F16 = (() => {
  const t = new Float32Array(65536);
  for (let x = 0; x < 65536; x++) {
    const s = x & 0x8000 ? -1 : 1, e = (x >> 10) & 0x1f, f = x & 0x3ff;
    t[x] = e === 0 ? s * 2 ** -14 * (f / 1024) : e === 31 ? (f ? NaN : s * Infinity) : s * 2 ** (e - 15) * (1 + f / 1024);
  }
  return t;
})();

// ---------------------------------------------------------------- colour: OKLCH (perceptually even), the phase wheel
export function oklch(L, C, h) {
  const a = C * Math.cos(h), b = C * Math.sin(h);
  const l_ = L + 0.3963377774 * a + 0.2158037573 * b;
  const m_ = L - 0.1055613458 * a - 0.0638541728 * b;
  const s_ = L - 0.0894841775 * a - 1.291485548 * b;
  const l = l_ ** 3, m = m_ ** 3, s = s_ ** 3;
  const r = 4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s;
  const g = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s;
  const bb = -0.0041960863 * l - 0.7034186147 * m + 1.707614701 * s;
  const f = (x) => clamp(x <= 0.0031308 ? 12.92 * x : 1.055 * x ** (1 / 2.4) - 0.055, 0, 1);
  return [f(r), f(g), f(bb)];
}
const PH_N = 512;
export const PHASE_LUT = (() => {
  const t = new Float32Array(PH_N * 3);
  for (let i = 0; i < PH_N; i++) {
    const [r, g, b] = oklch(0.8, 0.13, (i / PH_N) * TAU + 0.9);
    t[3 * i] = r; t[3 * i + 1] = g; t[3 * i + 2] = b;
  }
  return t;
})();
export function phaseRGB(theta) {
  let u = (theta + Math.PI) / TAU; u -= Math.floor(u);
  const i = Math.min(PH_N - 1, (u * PH_N) | 0) * 3;
  return [PHASE_LUT[i], PHASE_LUT[i + 1], PHASE_LUT[i + 2]];
}
export function phaseCSS(theta, alpha = 1, gain = 1) {
  const [r, g, b] = phaseRGB(theta);
  return `rgba(${(255 * Math.min(1, r * gain)) | 0},${(255 * Math.min(1, g * gain)) | 0},${(255 * Math.min(1, b * gain)) | 0},${alpha})`;
}
export const MOD = { P: [1.0, 0.71, 0.28], L: [0.25, 0.88, 0.77], H: [0.62, 0.51, 1.0] };
export const MODCSS = { P: "#ffb547", L: "#3fe0c5", H: "#9d82ff", good: "#63e69a", bad: "#ff6b72", gold: "#ffd36b", accent: "#82a8ff" };
export const PHASE_NAMES = {
  free: "Free", gap: "Gap", race: "Race", recall: "Recall", beat: "Beat", read: "Read",
  "learn+": "Learn", "learn-": "Learn", rest: "Rest", clamp: "Clamp", learn: "Learn",
};
export const PHASE_COLOR = {
  free: "#5a6178", gap: "#46506c", race: "#ffb547", recall: "#3fe0c5", beat: "#ff7ad9", read: "#5cc8ff",
  "learn+": "#ffd36b", "learn-": "#d9a84a", rest: "#6f7bff", clamp: "#8f9bb8", learn: "#ffd36b",
};

// ---------------------------------------------------------------- canvases
export function fitCanvas(cv) {
  const r = cv.getBoundingClientRect();
  const dpr = Math.min(window.devicePixelRatio || 1, 2);
  const w = Math.max(1, Math.round(r.width * dpr)), hh = Math.max(1, Math.round(r.height * dpr));
  if (cv.width !== w || cv.height !== hh) { cv.width = w; cv.height = hh; }
  const ctx = cv.getContext("2d");
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  return { ctx, w: r.width, h: r.height, dpr };
}

// ---------------------------------------------------------------- tooltip, toasts
const tipEl = () => document.getElementById("tooltip");
export function tip(html, x, y) {
  const el = tipEl();
  if (!html) { el.hidden = true; return; }
  el.innerHTML = html;
  el.hidden = false;
  const r = el.getBoundingClientRect();
  el.style.left = `${clamp(x + 14, 6, window.innerWidth - r.width - 6)}px`;
  el.style.top = `${clamp(y + 14, 6, window.innerHeight - r.height - 6)}px`;
}
export function toast(msg, kind = "", ms = 4200) {
  const el = h("div", { class: `toast ${kind}` }, msg);
  document.getElementById("toasts").append(el);
  setTimeout(() => el.remove(), ms);
}

// ---------------------------------------------------------------- the explanation drawer (the learning layer)
let drawer;
export function explain(title, html) {
  if (!drawer) {
    drawer = h("aside", { class: "drawer", role: "dialog", "aria-label": "Explanation" },
      h("div", { class: "drawer-h" }, h("h2", {}, ""), h("button", { class: "btn icon ghost", onclick: () => drawer.classList.remove("open"), "aria-label": "Close" }, "✕")),
      h("div", { class: "drawer-b prose" }));
    document.body.append(drawer);
    document.addEventListener("keydown", (e) => { if (e.key === "Escape") drawer.classList.remove("open"); });
  }
  drawer.querySelector("h2").textContent = title;
  drawer.querySelector(".drawer-b").innerHTML = html;
  drawer.classList.add("open");
}
export function infoBtn(title, html) {
  return h("button", { class: "info-btn", title: `About: ${title}`, onclick: (e) => { e.stopPropagation(); explain(title, typeof html === "function" ? html() : html); } }, "i");
}

export async function api(path, opts = {}) {
  const r = await fetch(path, { headers: opts.body ? { "Content-Type": "application/json" } : {}, ...opts, body: opts.body ? JSON.stringify(opts.body) : undefined });
  if (!r.ok) {
    let msg = `${r.status}`;
    try { msg = (await r.json()).detail || msg; } catch { /* not json */ }
    throw new Error(msg);
  }
  const ct = r.headers.get("content-type") || "";
  if (ct.includes("application/json")) return r.json();
  if (ct.includes("octet-stream")) return r.arrayBuffer();
  return r.text();
}

export function debounce(fn, ms = 150) {
  let t;
  return (...a) => { clearTimeout(t); t = setTimeout(() => fn(...a), ms); };
}

export function setRangeFill(input) {
  const p = ((input.value - input.min) / (input.max - input.min)) * 100;
  input.style.setProperty("--pct", `${p}%`);
}

export function slider({ name, min, max, step, value, fmt: f = (v) => v, hint, oninput, onchange }) {
  const val = h("span", { class: "val" }, f(value));
  const input = h("input", { type: "range", min, max, step, value });
  setRangeFill(input);
  input.addEventListener("input", () => { setRangeFill(input); val.textContent = f(+input.value); oninput && oninput(+input.value); });
  input.addEventListener("change", () => onchange && onchange(+input.value));
  const el = h("div", { class: "slider" }, h("span", { class: "name" }, name), val, input, hint ? h("span", { class: "hint" }, hint) : null);
  el.set = (v) => { input.value = v; setRangeFill(input); val.textContent = f(+v); };
  el.input = input;
  return el;
}
