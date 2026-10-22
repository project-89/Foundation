// Experiments: the program's own record, read in place: every version's DESIGN sections (the experiments, their
// predictions, rules and results), the canon documents, and the artifacts each entry names. Entries that ran the Gate's
// life can be re-lived in the lab, recorded bit for bit.

import { h, put, api, toast, fmtBytes, debounce } from "../util.js";
import { markdown } from "../markdown.js";

export class ExperimentsView {
  constructor(el, lab) {
    this.el = el; this.lab = lab;
    this.q = "";
    el.innerHTML = "";
    this.search = h("input", { type: "text", placeholder: "Search titles and d-numbers (e.g. d258, revision, chain)" });
    this.items = h("div");
    this.body = h("div", { class: "exp-body" }, h("div", { class: "empty" }, h("div", {}, h("h2", {}, "The program's record"), "Choose an entry: an experiment, a derivation, a reading. Newest first.")));
    el.append(h("div", { class: "exp" }, h("div", { class: "exp-list" }, this.search, this.items), this.body));
    this.search.addEventListener("input", debounce(() => { this.q = this.search.value.toLowerCase(); this.renderList(); }, 120));
    this.load();
  }
  async load() {
    try { this.data = await api("/api/experiments"); } catch (e) { toast(e.message, "bad"); return; }
    this.renderList();
    const want = location.hash.split("/")[1];
    this.open(want ? decodeURIComponent(want) : "v15:11.43");
  }
  renderList() {
    const { entries, docs } = this.data;
    const q = this.q;
    const match = (e) => !q || `${e.num || ""} ${e.title} ${(e.d_all || []).map((d) => `d${d}`).join(" ")}`.toLowerCase().includes(q);
    this.items.innerHTML = "";
    put(this.items, h("div", { class: "exp-ver" }, "Canon documents"), ...docs.filter(match).map((d) =>
      h("button", { class: `exp-item ${this.cur === d.id ? "sel" : ""}`, onclick: () => this.open(d.id) }, d.title)));
    let ver = null;
    const shown = entries.filter(match);
    // newest first within each version: top-level sections reversed, each keeping its subsections in order
    const groups = [];
    for (const e of shown) {
      if (e.level === 2 || !groups.length || groups[groups.length - 1].version !== e.version) groups.push({ version: e.version, items: [e] });
      else groups[groups.length - 1].items.push(e);
    }
    const order = [];
    for (const v of [...new Set(groups.map((g) => g.version))]) order.push(...groups.filter((g) => g.version === v).reverse().flatMap((g) => g.items));
    for (const e of order) {
      if (e.version !== ver) { ver = e.version; this.items.append(h("div", { class: "exp-ver" }, `${ver} · DESIGN`)); }
      const badges = h("span", { class: "badges" }, ...(e.d || []).slice(0, 3).map((d) => h("i", {}, `d${d}`)));
      this.items.append(h("button", { class: `exp-item ${e.level === 3 ? "sub" : ""} ${this.cur === e.id ? "sel" : ""}`, onclick: () => this.open(e.id), title: e.title },
        e.num ? h("span", { class: "n" }, e.num) : null, e.title.length > 90 ? e.title.slice(0, 88) + "…" : e.title, e.d && e.d.length ? badges : null));
    }
  }
  async open(id) {
    this.cur = id;
    this.renderList();
    let e;
    try { e = await api(`/api/experiments/${encodeURIComponent(id)}`); } catch { return; }
    history.replaceState(null, "", `#experiments/${encodeURIComponent(id)}`);
    const body = this.body;
    body.innerHTML = "";
    const prose = h("div", { class: "prose", style: { maxWidth: "980px" } });
    prose.innerHTML = `<h1>${(e.num ? e.num + " " : "") + e.title.replace(/</g, "&lt;")}</h1>` + markdown(e.body || "");
    const meta = h("div", { class: "row", style: { marginBottom: "14px" } },
      e.version ? h("span", { class: "chip H" }, e.version) : null, e.date ? h("span", { class: "chip" }, e.date) : null,
      e.preregistered ? h("span", { class: "chip gold" }, "rule committed before the numbers") : null,
      e.derived ? h("span", { class: "chip" }, "derived") : null, ...(e.d_all || []).slice(0, 8).map((d) => h("span", { class: "chip P" }, `d${d}`)),
      h("span", { class: "chip", title: "where it lives" }, `${e.path}${e.line ? `:${e.line}` : ""}`));
    put(body, meta, prose);
    // re-live: entries about the Gate's life
    if (/gate_life|11\.39|11\.4[0-3]|d25[6-8]/.test(`${e.num} ${e.title} ${(e.body || "").slice(0, 3000)}`)) {
      const seed = h("input", { type: "number", value: 191, style: { width: "90px" } });
      body.append(h("section", { class: "panel", style: { margin: "18px 0", maxWidth: "980px" } }, h("div", { class: "panel-h" }, h("h3", {}, "Re-live it")),
        h("div", { class: "panel-b" }, h("div", { class: "widget-note", style: { marginBottom: "8px" } }, "Record the Gate's life (gate_life.part_life: A, rest, kill and restart, B, revision, chain) for one seed, under the probe, exactly as the experiment lived it. Seeds 189–196 are the audit's (d256)."),
          h("div", { class: "row" }, seed, h("button", { class: "btn primary", onclick: async () => {
            try { const r = await api("/api/jobs", { method: "POST", body: { protocol: "gate-life", seed: +seed.value, teach: "bandit", title: `gate life seed ${seed.value} (from ${e.num || e.id})` } }); toast(`Recording ${r.run_id}; it appears in Runs.`, "good"); } catch (err) { toast(err.message, "bad"); }
          } }, "Record this life")))));
    }
    if (e.artifacts && e.artifacts.length) {
      const view = h("div");
      body.append(h("h3", { class: "prose", style: { margin: "26px 0 6px", font: "600 11px/1 var(--sans)", letterSpacing: "0.12em", textTransform: "uppercase", color: "var(--dim)" } }, "Artifacts"),
        h("div", { class: "artifacts", style: { maxWidth: "980px" } }, ...e.artifacts.map((a) => h("div", { class: "artifact", onclick: () => this.showFile(a.path, view) }, a.path, h("span", { class: "sz" }, fmtBytes(a.size))))), view);
    }
    body.scrollTop = 0;
  }
  async showFile(path, view) {
    try {
      let txt = await api(`/api/artifact?path=${encodeURIComponent(path)}`);
      if (path.endsWith(".json")) { try { txt = JSON.stringify(JSON.parse(txt), null, 1); } catch { /* as is */ } }
      view.innerHTML = "";
      view.append(h("div", { class: "row", style: { margin: "10px 0 6px" } }, h("b", {}, path), h("button", { class: "btn sm ghost", onclick: () => (view.innerHTML = "") }, "close")), h("pre", { class: "file", style: { maxWidth: "980px" } }, txt.slice(0, 200000)));
      view.scrollIntoView({ behavior: "smooth", block: "start" });
    } catch (e) { toast(e.message, "bad"); }
  }
}
