// Inline SVG telemetry sparklines and real-time biophysical readouts.
// Strictly uses <svg> (never <canvas>) so the Petri Dish 2D canvas remains c2d[0].

const SVG_NS = "http://www.w3.org/2000/svg";

const METRIC_SPECS = [
  { key: "coherence", valId: "val-coherence", color: "#38e8ff", digits: 3, minSpan: 0.2 },
  { key: "energy", valId: "val-energy", color: "#a78bfa", digits: 3, minSpan: 0.5 },
  { key: "fhn_flux", valId: "val-fhn_flux", color: "#ffd166", digits: 3, minSpan: 0.25 },
  { key: "viability", valId: "val-viability", color: "#34f5a8", digits: 3, minSpan: 0.2 },
  { key: "plan_success_rate", valId: "val-plan_success_rate", color: "#5eead4", digits: 3, minSpan: 0.2 },
];

export class TelemetryDeck {
  constructor(maxSamples = 96) {
    this.maxSamples = maxSamples;
    this.history = new Map();
    this.svgNodes = new Map();
    this.lastStep = null;
    this._lastText = new Map();
    this._lastSvgMs = 0;

    for (const spec of METRIC_SPECS) {
      this.history.set(spec.key, []);
      const card = document.querySelector(`.spark-card[data-metric="${spec.key}"]`);
      const svg = card ? card.querySelector("svg.spark-svg") : null;
      if (svg) {
        svg.innerHTML = "";

        const area = document.createElementNS(SVG_NS, "polygon");
        area.setAttribute("fill", spec.color);
        area.setAttribute("fill-opacity", "0.14");

        const line = document.createElementNS(SVG_NS, "polyline");
        line.setAttribute("fill", "none");
        line.setAttribute("stroke", spec.color);
        line.setAttribute("stroke-width", "1.75");
        line.setAttribute("stroke-linecap", "round");
        line.setAttribute("stroke-linejoin", "round");

        const dot = document.createElementNS(SVG_NS, "circle");
        dot.setAttribute("r", "2.4");
        dot.setAttribute("fill", spec.color);
        dot.setAttribute("cx", "178");
        dot.setAttribute("cy", "20");

        svg.append(area, line, dot);
        this.svgNodes.set(spec.key, { line, area, dot });
      }
    }

    this.els = {
      step: document.getElementById("tel-step"),
      time: document.getElementById("tel-time"),
      wc: document.getElementById("tel-wc"),
      elig: document.getElementById("tel-elig"),
      c4: document.getElementById("tel-c4"),
      holonomy: document.getElementById("tel-holonomy"),
      captures: document.getElementById("tel-captures"),
      ep: document.getElementById("tel-ep"),
      hudViability: document.getElementById("hud-viability"),
      hudCosts: document.getElementById("hud-costs"),
      hudNodes: document.getElementById("hud-node-count"),
      hudEdges: document.getElementById("hud-edge-count"),
    };
  }

  clearHistory() {
    for (const arr of this.history.values()) {
      arr.length = 0;
    }
    this.lastStep = null;
    this._lastSvgMs = 0;
  }

  _setText(key, el, val) {
    if (!el) return;
    if (this._lastText.get(key) !== val) {
      el.textContent = val;
      this._lastText.set(key, val);
    }
  }

  update(frame) {
    if (!frame || !frame.telemetry) return;
    const tel = frame.telemetry;
    const stepVal = Number(tel.step ?? 0);

    // If a reset or backward replay jump occurred, clear sparkline history.
    if (this.lastStep !== null && stepVal < this.lastStep) {
      this.clearHistory();
    }
    const shouldPush = this.lastStep === null || stepVal !== this.lastStep || (this.history.get("coherence")?.length || 0) === 0;
    this.lastStep = stepVal;

    const nowMs = performance.now();
    const redrawSvg = this._lastSvgMs === 0 || nowMs - this._lastSvgMs >= 320;
    if (redrawSvg) {
      this._lastSvgMs = nowMs;
    }

    for (const spec of METRIC_SPECS) {
      const raw = Number(tel[spec.key] ?? 0);
      const val = Number.isFinite(raw) ? raw : 0;
      const valEl = document.getElementById(spec.valId);
      this._setText(spec.valId, valEl, val.toFixed(spec.digits));

      const arr = this.history.get(spec.key);
      if (arr && shouldPush) {
        arr.push(val);
        if (arr.length > this.maxSamples) arr.shift();
      }
      if (redrawSvg) {
        this._renderSparkline(spec, arr || [val]);
      }
    }

    this._setText("step", this.els.step, String(Math.round(stepVal)));
    this._setText("time", this.els.time, Number(tel.t ?? 0).toFixed(2));
    this._setText("wc", this.els.wc, Number(tel.wc_norm ?? 0).toFixed(3));
    this._setText("elig", this.els.elig, Number(tel.elig_norm ?? 0).toFixed(3));
    this._setText("c4", this.els.c4, Number(tel.c4_mean_weight ?? 0).toFixed(3));
    this._setText("holonomy", this.els.holonomy, `${Number(tel.holonomy_mismatch_rad ?? 0).toFixed(3)} rad`);
    const gCap = Number(tel.goal_captures ?? 0);
    const nCap = Number(tel.nutrient_captures ?? 0);
    this._setText("captures", this.els.captures, `${gCap} / ${nCap}`);
    if (this.els.ep) {
      const ok = tel.ep_invariant_ok !== false;
      this._setText("ep", this.els.ep, ok ? "OK" : "HOLD");
      const col = ok ? "#34f5a8" : "#ffd166";
      if (this._lastText.get("epCol") !== col) {
        this.els.ep.style.color = col;
        this._lastText.set("epCol", col);
      }
    }

    this._setText("hudViab", this.els.hudViability, Number(tel.viability ?? 1.0).toFixed(2));
    const tc = Number(tel.think_cost ?? 0).toFixed(2);
    const ac = Number(tel.act_cost ?? 0).toFixed(2);
    this._setText("hudCosts", this.els.hudCosts, `${tc} / ${ac}`);
    this._setText("hudNodes", this.els.hudNodes, String((frame.nodes || []).length));
    this._setText("hudEdges", this.els.hudEdges, String((frame.edges || []).length));
  }

  _renderSparkline(spec, samples) {
    const refs = this.svgNodes.get(spec.key);
    if (!refs || samples.length === 0) return;
    const W = 180;
    const H = 40;
    const padY = 4;

    let mn = Infinity;
    let mx = -Infinity;
    for (const v of samples) {
      if (v < mn) mn = v;
      if (v > mx) mx = v;
    }
    const span = Math.max(spec.minSpan, mx - mn);
    const mid = 0.5 * (mn + mx);
    const lo = mid - 0.5 * span;
    const hi = mid + 0.5 * span;

    const n = samples.length;
    const pts = [];
    for (let i = 0; i < n; i++) {
      const x = n === 1 ? W - 2 : (i / (n - 1)) * (W - 4) + 2;
      const norm = (samples[i] - lo) / Math.max(1e-6, hi - lo);
      const y = H - padY - norm * (H - 2 * padY);
      pts.push([x, y]);
    }

    const lineStr = pts.map(([x, y]) => `${x.toFixed(1)},${y.toFixed(1)}`).join(" ");
    const firstX = pts[0][0].toFixed(1);
    const lastPt = pts[pts.length - 1];
    const areaStr = `${firstX},${H} ${lineStr} ${lastPt[0].toFixed(1)},${H}`;

    refs.line.setAttribute("points", lineStr);
    refs.area.setAttribute("points", areaStr);
    refs.dot.setAttribute("cx", lastPt[0].toFixed(1));
    refs.dot.setAttribute("cy", lastPt[1].toFixed(1));
  }
}
