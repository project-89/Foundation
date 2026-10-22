// A guided tour: one thing at a time, with a spotlight on the part of the screen it explains.
// steps: [{ title, text, target: () => DOMRect | Element | null, placement? }]

import { h } from "./util.js";

let active = null;

export function startTour(steps, { onEnd } = {}) {
  if (active) active.end();
  let i = 0;
  const spot = h("div", { class: "tour-spot" });
  const card = h("div", { class: "tour-card", role: "dialog", "aria-live": "polite" });
  const root = h("div", { class: "tour" }, spot, card);
  document.body.append(root);
  const rectOf = (t) => {
    const x = typeof t === "function" ? t() : t;
    if (!x) return null;
    return x instanceof Element ? x.getBoundingClientRect() : x;
  };
  const place = () => {
    const st = steps[i];
    const r = rectOf(st.target);
    const pad = 8, W = window.innerWidth, H = window.innerHeight;
    if (r && r.width > 0) {
      spot.hidden = false;
      Object.assign(spot.style, { left: `${r.left - pad}px`, top: `${r.top - pad}px`, width: `${r.width + 2 * pad}px`, height: `${r.height + 2 * pad}px` });
    } else {
      spot.hidden = false;
      Object.assign(spot.style, { left: `${W / 2}px`, top: `${H / 2}px`, width: "0px", height: "0px" });
    }
    const cw = Math.min(400, W - 32);
    card.style.width = `${cw}px`;
    const ch = card.getBoundingClientRect().height || 180;
    let x = W / 2 - cw / 2, y = H / 2 - ch / 2;
    if (r && r.width > 0) {
      const right = r.right + pad + 16, left = r.left - pad - 16 - cw, below = r.bottom + pad + 14, above = r.top - pad - 14 - ch;
      if (st.placement === "below" || (!st.placement && below + ch < H && r.height < H * 0.5)) { x = r.left + r.width / 2 - cw / 2; y = below; }
      else if (st.placement === "above" || (!st.placement && above > 0 && r.height < H * 0.5)) { x = r.left + r.width / 2 - cw / 2; y = above; }
      else if (right + cw < W) { x = right; y = r.top + r.height / 2 - ch / 2; }
      else if (left > 0) { x = left; y = r.top + r.height / 2 - ch / 2; }
    }
    card.style.left = `${Math.max(16, Math.min(W - cw - 16, x))}px`;
    card.style.top = `${Math.max(16, Math.min(H - ch - 16, y))}px`;
  };
  const show = () => {
    const st = steps[i];
    card.innerHTML = "";
    card.append(
      h("div", { class: "tour-step" }, `${i + 1} of ${steps.length}`),
      h("div", { class: "tour-title" }, st.title),
      h("div", { class: "tour-text", html: st.text }),
      h("div", { class: "tour-row" },
        i < steps.length - 1 ? h("button", { class: "btn sm ghost", onclick: () => end() }, "Skip the tour") : null,
        h("span", { style: { flex: 1 } }),
        i > 0 ? h("button", { class: "btn sm", onclick: () => { i--; show(); } }, "Back") : null,
        i < steps.length - 1 ? h("button", { class: "btn sm primary", onclick: () => { i++; show(); } }, "Next") : h("button", { class: "btn sm primary", onclick: () => end() }, "Start exploring")));
    if (st.onShow) st.onShow();
    requestAnimationFrame(place);
  };
  const key = (e) => {
    if (e.key === "Escape") end();
    else if (e.key === "ArrowRight" && i < steps.length - 1) { i++; show(); }
    else if (e.key === "ArrowLeft" && i > 0) { i--; show(); }
  };
  const tick = setInterval(place, 400);                  // follow layout changes (a 3D target moves, panels resize)
  window.addEventListener("keydown", key);
  window.addEventListener("resize", place);
  function end() {
    clearInterval(tick);
    window.removeEventListener("keydown", key);
    window.removeEventListener("resize", place);
    root.remove();
    active = null;
    if (onEnd) onEnd();
  }
  active = { end };
  show();
  return active;
}
