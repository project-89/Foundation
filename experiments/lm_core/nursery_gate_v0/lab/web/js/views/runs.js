// Runs: every life the lab has recorded (live sessions and recorded protocols), with their learning at a glance; record
// a new one (an experiment's protocol, re-lived bit for bit under the probe), compare several, open one to replay it.

import { h, put, fmt, fmtTime, ago, api, toast, MODCSS, fitCanvas } from "../util.js";
import { curves } from "../charts.js";

const VARIANTS = ["lv-resC-cal-L4-MV583-FEMSG", "lv-resC-cal-L4-MV583-FEMSGH", "lv-resC-cal-L4-MV583-FEMS", "lv-resC-cal-L4-MV583-FE", "lv-resC-cal-L4-MV583", "lv-resC-cal-L4"];
const COLORS = ["#63e69a", "#82a8ff", "#ffb547", "#c58bff", "#3fe0c5", "#ff7ad9", "#ffd36b", "#ff6b72"];

export class RunsView {
  constructor(el, lab) {
    this.el = el; this.lab = lab;
    this.sel = new Set(); this.curves = new Map(); this.confirm = null;
    el.innerHTML = "";
    this.root = h("div", { class: "runs" });
    el.append(this.root);
    this.list = h("div", { class: "run-list" });
    this.cmp = h("canvas", { style: { width: "100%", height: "220px" } });
    this.cmpPanel = h("section", { class: "panel", hidden: true }, h("div", { class: "panel-h" }, h("h3", {}, "Compare"), h("span", { class: "sub" }, "reward rate of training episodes (window 24); dots: evaluations"), h("span", { class: "spacer" }),
      h("button", { class: "btn sm ghost", onclick: () => { this.sel.clear(); this.render(); } }, "clear")), h("div", { class: "panel-b" }, this.cmp));
    this.form = this.buildForm();
    put(this.root,
      h("div", { class: "view-head" }, h("div", {}, h("h1", {}, "Runs"),
        h("p", {}, "Every life the lab has recorded: live sessions, and experiments re-lived under the probe (bit for bit: the probe changes nothing). Open one to replay it in the Observatory; tick several to compare.")),
        h("span", { class: "grow" }), h("button", { class: "btn", onclick: () => this.refresh() }, "Refresh")),
      this.form, h("div", { style: { height: "12px" } }), this.cmpPanel, h("div", { style: { height: "12px" } }), this.list);
    this.refresh();
    this.timer = setInterval(() => !this.el.hidden && this.refresh(true), 5000);
  }
  show() { this.refresh(); }

  buildForm() {
    const proto = h("select", {});
    api("/api/protocols").then((p) => { for (const [k, v] of Object.entries(p)) proto.append(h("option", { value: k, title: v }, k)); proto.value = "gate-life"; desc.textContent = p["gate-life"]; proto.onchange = () => (desc.textContent = p[proto.value]); });
    const desc = h("div", { class: "widget-note" });
    const seed = h("input", { type: "number", value: 191 });
    const variant = h("select", {}, ...VARIANTS.map((v) => h("option", { value: v }, v.replace("lv-resC-cal-L4-MV583-", "").replace("lv-resC-cal-L4", "L4"))));
    const teach = h("select", {}, h("option", { value: "bandit" }, "bandit (the Gate)"), h("option", { value: "supervised" }, "supervised"));
    const perCue = h("input", { type: "number", placeholder: "96 / 24", min: 1 });
    const stride = h("input", { type: "number", value: 20, min: 2 });
    const reps = h("input", { type: "number", value: 24, min: 1 });
    const mech = h("input", { type: "text", placeholder: '{"relay_gain": 8, "relay_steps": 800, "relay_cancel": true}' });
    const title = h("input", { type: "text", placeholder: "title (optional)" });
    const go = async () => {
      const body = { protocol: proto.value, seed: +seed.value, variant: variant.value, teach: teach.value, stride: +stride.value, eval_reps: +reps.value, title: title.value || undefined };
      if (perCue.value) body.per_cue = +perCue.value;
      if (mech.value.trim()) { try { body.mech = JSON.parse(mech.value); } catch { return toast("Mechanisms must be JSON.", "bad"); } }
      try { const r = await api("/api/jobs", { method: "POST", body }); toast(`Recording ${r.run_id}`, "good"); this.refresh(); } catch (e) { toast(e.message, "bad"); }
    };
    const f = (label, el) => h("label", { class: "field" }, label, el);
    return h("section", { class: "panel" }, h("div", { class: "panel-h" }, h("h3", {}, "Record a run"), h("span", { class: "sub" }, "an experiment's protocol, re-lived under the probe in its own process (the lab runs at most 2 at once)")),
      h("div", { class: "panel-b" }, h("div", { class: "form-grid" }, f("protocol", proto), f("seed", seed), f("variant", variant), f("teaching", teach), f("per cue", perCue), f("record every (steps)", stride), f("evaluation reps", reps), f("title", title)),
        h("div", { class: "row", style: { marginTop: "10px" } }, h("label", { class: "field", style: { flex: 1 } }, "mechanisms (optional JSON: relay_gain, relay_steps, relay_clamp, relay_cancel, kappa)", mech), h("button", { class: "btn primary", onclick: go, style: { alignSelf: "end" } }, "Record")), desc));
  }

  async refresh(quiet) {
    try { this.runs = await api("/api/runs"); } catch (e) { if (!quiet) toast(e.message, "bad"); return; }
    this.render();
  }
  async curve(id) {
    if (!this.curves.has(id)) this.curves.set(id, api(`/api/runs/${encodeURIComponent(id)}/t/0/curve`).catch(() => null));
    return this.curves.get(id);
  }
  render() {
    const runs = this.runs || [];
    this.list.innerHTML = "";
    if (!runs.length) { this.list.append(h("div", { class: "empty", style: { height: "200px" } }, h("div", {}, h("h2", {}, "No runs yet"), "Record one above, or play with the live organism."))); }
    for (const m of runs) {
      const spark = h("canvas");
      const ck = h("input", { type: "checkbox", checked: this.sel.has(m.id), onchange: () => { ck.checked ? this.sel.add(m.id) : this.sel.delete(m.id); this.drawCompare(); }, title: "compare" });
      const t0 = m.tracks && m.tracks[0] ? m.tracks[0] : {};
      const eps = (m.tracks || []).reduce((a, t) => a + (t.episodes || 0), 0);
      const frames = (m.tracks || []).reduce((a, t) => a + (t.frames || 0), 0);
      const isConf = this.confirm === m.id;
      const actions = h("div", { class: "row", style: { justifyContent: "flex-end" } },
        h("button", { class: "btn sm primary", onclick: () => this.lab.openRun(m.id) }, "Open"),
        m.status === "running" && m.kind === "protocol" ? h("button", { class: "btn sm", onclick: async () => { await api(`/api/jobs/${encodeURIComponent(m.id)}/stop`, { method: "POST" }); toast("Stopping."); } }, "Stop") : null,
        m.kind === "protocol" ? h("button", { class: "btn sm ghost", onclick: () => this.showLog(m.id) }, "Log") : null,
        isConf ? h("button", { class: "btn sm bad", onclick: () => this.del(m.id) }, "Delete for good") : h("button", { class: "btn sm ghost", onclick: () => { this.confirm = m.id; this.render(); }, disabled: m.status === "running" }, "Delete"),
        isConf ? h("button", { class: "btn sm ghost", onclick: () => { this.confirm = null; this.render(); } }, "Keep") : null);
      const star = h("button", { class: `star ${m.starred ? "on" : ""}`, title: "star", onclick: async () => { await api(`/api/runs/${encodeURIComponent(m.id)}`, { method: "PATCH", body: { starred: !m.starred } }); this.refresh(); } }, m.starred ? "★" : "☆");
      put(this.list, h("div", { class: "run-row" },
        h("div", { style: { display: "grid", gap: "4px", justifyItems: "center" } }, star, ck),
        h("div", { style: { minWidth: 0 } }, h("div", { class: "t", title: m.id }, m.title), h("div", { class: "meta" }, `${m.kind} · ${t0.label || ""}${m.tracks && m.tracks.length > 1 ? ` (+${m.tracks.length - 1} organisms)` : ""} · ${ago(m.created)}`)),
        h("div", { class: `status ${m.status}` }, m.status),
        h("div", { class: "meta hide-md" }, `${eps} episodes`, h("br"), `${frames} frames`),
        h("div", { class: "meta hide-md" }, fmtTime(t0.t_end || 0), h("br"), m.source && m.source.protocol ? m.source.protocol : m.kind),
        spark, actions));
      this.curve(m.id).then((c) => {
        if (!c) return;
        const { ctx, w, h: hh } = fitCanvas(spark);
        ctx.clearRect(0, 0, w, hh);
        const pts = c.reward;
        if (pts.length > 1) {
          const x0 = pts[0][0], x1 = pts[pts.length - 1][0];
          ctx.strokeStyle = MODCSS.good; ctx.lineWidth = 1.3; ctx.beginPath();
          pts.forEach(([x, y], i) => { const X = ((x - x0) / (x1 - x0 || 1)) * w, Y = hh - 2 - y * (hh - 4); i ? ctx.lineTo(X, Y) : ctx.moveTo(X, Y); });
          ctx.stroke();
          ctx.strokeStyle = "rgba(255,211,107,0.3)"; ctx.setLineDash([2, 3]); ctx.beginPath(); ctx.moveTo(0, hh - 2 - 0.25 * (hh - 4)); ctx.lineTo(w, hh - 2 - 0.25 * (hh - 4)); ctx.stroke(); ctx.setLineDash([]);
        }
      });
    }
    this.drawCompare();
  }
  async drawCompare() {
    this.cmpPanel.hidden = this.sel.size === 0;
    if (!this.sel.size) return;
    const ids = [...this.sel];
    const cs = await Promise.all(ids.map((id) => this.curve(id)));
    const series = [];
    cs.forEach((c, i) => {
      if (!c) return;
      series.push({ pts: c.reward, color: COLORS[i % COLORS.length] });
      series.push({ pts: c.evals.filter((e) => e.k != null).map((e) => [e.k, e.acc]), color: COLORS[i % COLORS.length], dots: true, width: 0.01, alpha: 0.9 });
    });
    curves(this.cmp, series, { yr: [0, 1], marks: [{ x: 0, label: "", color: "rgba(0,0,0,0)" }] });
    const ctx = this.cmp.getContext("2d");
    ids.forEach((id, i) => { const m = (this.runs || []).find((r) => r.id === id); ctx.fillStyle = COLORS[i % COLORS.length]; ctx.font = "11px Instrument Sans"; ctx.fillText(m ? m.title : id, 44, 18 + i * 14); });
  }
  async showLog(id) {
    try {
      const txt = await api(`/api/jobs/${encodeURIComponent(id)}/log`);
      const { explain } = await import("../util.js");
      const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;");
      explain("Recording log", `<pre class="file">${esc(txt) || "(empty)"}</pre>`);
    } catch (e) { toast(e.message, "bad"); }
  }
  async del(id) {
    try { await api(`/api/runs/${encodeURIComponent(id)}`, { method: "DELETE" }); toast("Deleted."); this.confirm = null; this.sel.delete(id); this.refresh(); } catch (e) { toast(e.message, "bad"); }
  }
}
