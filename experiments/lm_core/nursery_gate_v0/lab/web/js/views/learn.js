// Learn: the lab as a learning resource. Chapters (lab/web/learn/*.md) with live widgets, from one oscillator to the
// self-moving organism and the Gate's discipline; and the glossary of every instrument the lab shows.

import { h, put, api, toast } from "../util.js";
import { markdown } from "../markdown.js";
import { mountWidgets } from "../widgets.js";
import { EX } from "../explain.js";

export class LearnView {
  constructor(el, lab) {
    this.el = el; this.lab = lab;
    this.unmount = null;
    el.innerHTML = "";
    this.root = h("div", { class: "learn" });
    el.append(this.root);
    this.load();
  }
  async load() {
    try { this.index = (await api("/learn/index.json")).chapters; } catch { this.index = []; }
    this.route();
  }
  show() { this.route(); }
  route() {
    const id = decodeURIComponent(location.hash.split("/")[1] || "");
    if (!id) return this.home();
    if (id === "glossary") return this.glossary();
    const ch = (this.index || []).find((c) => c.id === id);
    if (ch) this.read(ch); else this.home();
  }
  clear() { if (this.unmount) { this.unmount(); this.unmount = null; } this.root.innerHTML = ""; this.root.scrollTop = 0; }
  home() {
    this.clear();
    const cards = (this.index || []).map((c) => h("button", { class: "chapter", onclick: () => (location.hash = `#learn/${c.id}`) },
      h("div", { class: "no" }, `chapter ${c.no}`), h("h3", {}, c.title), h("p", {}, c.blurb)));
    put(this.root, h("div", { class: "learn-home" },
      h("div", { class: "learn-hero" },
        h("h1", {}, "How a ", h("em", {}, "living substrate"), " learns"),
        h("p", {}, "From one oscillator to an organism that remembers, chooses, and starts to move on by itself. Every chapter is grounded in the program's own record: the code that runs, the derivations in DESIGN, the proofs in the Lean canon, and the biology note. The widgets run the same equations in your browser.")),
      cards.length ? h("div", { class: "chapters" }, ...cards) : h("div", { class: "widget-note" }, "The chapters are being written."),
      h("div", { style: { height: "18px" } }),
      h("div", { class: "chapters" }, h("button", { class: "chapter", onclick: () => (location.hash = "#learn/glossary") },
        h("div", { class: "no" }, "reference"), h("h3", {}, "The instruments"), h("p", {}, "Every observable and every picture in the lab, defined: the loom, the race, MOUTH, energy, coherence, key match, the CLR line, the canon's meters, the spectra.")))));
  }
  async read(ch) {
    this.clear();
    let src = "";
    try { src = await api(`/learn/${ch.file}`); } catch (e) { toast(e.message, "bad"); return; }
    const widgets = [];
    const prose = h("article", { class: "prose" });
    prose.innerHTML = markdown(src, { widgets });
    const i = this.index.indexOf(ch);
    const prev = this.index[i - 1], next = this.index[i + 1];
    const nav = h("div", { class: "row", style: { justifyContent: "space-between", marginTop: "40px", borderTop: "1px solid var(--line)", paddingTop: "18px" } },
      prev ? h("a", { href: `#learn/${prev.id}` }, `← ${prev.title}`) : h("span"), h("a", { href: "#learn" }, "all chapters"),
      next ? h("a", { href: `#learn/${next.id}` }, `${next.title} →`) : h("span"));
    put(this.root, h("div", { class: "reader" }, h("div", { class: "widget-note", style: { marginBottom: "8px" } }, h("a", { href: "#learn" }, "Learn"), ` / chapter ${ch.no}`), prose, nav));
    this.unmount = mountWidgets(prose, widgets);
  }
  glossary() {
    this.clear();
    const prose = h("article", { class: "prose" });
    let html = "<h1>The instruments</h1><p>What every picture and number in the lab means. The same texts open from the <em>i</em> buttons across the lab.</p>";
    for (const v of Object.values(EX)) html += `<h2>${v.title}</h2>${v.html}`;
    prose.innerHTML = html;
    put(this.root, h("div", { class: "reader" }, h("div", { class: "widget-note", style: { marginBottom: "8px" } }, h("a", { href: "#learn" }, "Learn"), " / reference"), prose));
  }
}
