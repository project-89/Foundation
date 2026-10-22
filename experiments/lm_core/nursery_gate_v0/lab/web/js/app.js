// The Living Substrate Lab: one shared scope (the live organism or a stored run), six views, one render loop.

import { $, $$, h, toast, fmtTime, api } from "./util.js";
import { LiveScope, ReplayScope } from "./data.js";
import { sound, wireSoundButton } from "./audio.js";

const VIEWS = {
  observatory: () => import("./views/observatory.js").then((m) => m.Observatory),
  piano: () => import("./views/piano.js").then((m) => m.PianoView),
  physics: () => import("./views/physics.js").then((m) => m.PhysicsView),
  runs: () => import("./views/runs.js").then((m) => m.RunsView),
  experiments: () => import("./views/experiments.js").then((m) => m.ExperimentsView),
  learn: () => import("./views/learn.js").then((m) => m.LearnView),
};

class Lab {
  constructor() {
    this.live = new LiveScope();
    this.scope = this.live;
    this.views = {};
    this.current = null;
    this.selectedRegister = -1;
    this.lastEpisodeK = -1;
    this.live.on("connection", (on) => this.pill());
    this.live.on("status", () => this.pill());
    this.live.on("session", () => this.context());
    this.live.on("meta", () => this.context());
    this.live.on("episode", (e) => this.scope === this.live && this.episodeSound(e));
    this.live.on("event", (e) => {
      if (this.scope !== this.live) return;
      if (e.ev === "write" && e.kind === "ep") sound.write();
      if (e.ev === "restart") sound.restart();
      if (e.ev === "write" && e.kind === "key" && this._carved != null && e.blocks && e.blocks.length) { /* key writes are quiet */ }
    });
    this.live.on("ask", (d) => this.current !== "observatory" && toast(`The organism answers action ${d.action}${d.correct != null ? ` (the world's rule: ${d.correct})` : ""}. Reward it in the Observatory.`, "", 3500));
  }
  episodeSound(e) {
    if (e.mode === "train" && e.reward != null) (e.reward ? sound.reward() : sound.failure());
  }
  pill() {
    const el = $("#live-pill"), st = this.live.status || {};
    el.classList.remove("on", "paused", "off");
    if (!this.live.connected) { el.classList.add("off"); el.querySelector(".txt").textContent = "offline"; return; }
    el.classList.add(st.paused ? "paused" : "on");
    const t = st.t != null ? fmtTime(st.t) : "";
    el.querySelector(".txt").textContent = `${st.paused ? "paused" : "live"} · ${t}${st.program ? ` · ${st.program}` : ""}`;
  }
  context() {
    const c = $("#context");
    c.innerHTML = "";
    const s = this.scope;
    if (s.kind === "live") {
      const m = this.live.meta, ss = this.live.session;
      c.append(h("span", { class: "chip good" }, h("i"), "live"),
        h("span", {}, "organism ", h("b", {}, m ? (m.variant || "").replace("lv-resC-cal-L4-MV583-", "") : "…"),
          " · seed ", h("b", {}, m ? m.seed : "…"), " · world ", h("b", {}, ss ? ss.world : "…")));
    } else {
      const m = s.manifest || {};
      c.append(h("span", { class: "chip gold" }, h("i"), "replay"), h("span", {}, h("b", {}, m.title || s.runId), ` · ${s.meta ? s.meta.label : ""}`),
        h("button", { class: "btn sm ghost", onclick: () => this.goLive() }, "← back to live"));
    }
  }
  async openRun(id, track = 0, t = null) {
    try {
      const s = new ReplayScope(id, track);
      await s.load();
      if (t != null) s.seek(t);
      this.setScope(s);
      location.hash = "#observatory";
    } catch (e) { toast(`Could not open the run: ${e.message}`, "bad"); }
  }
  goLive() { this.setScope(this.live); }
  setScope(s) {
    this.scope = s;
    this.lastEpisodeK = -1;
    for (const v of Object.values(this.views)) v.onScope && v.onScope(s);
    this.context();
  }
  select(r) {
    this.selectedRegister = r;
    for (const v of Object.values(this.views)) v.onSelect && v.onSelect(r);
  }
  async show(name) {
    if (!VIEWS[name]) name = "observatory";
    $$(".rail a").forEach((a) => a.classList.toggle("active", a.dataset.view === name));
    $$("main .view").forEach((v) => (v.hidden = v.dataset.view !== name));
    if (!this.views[name]) {
      this.loading = this.loading || {};
      this.loading[name] = this.loading[name] || VIEWS[name]().then((Cls) => {   // one instance even if two callers race
        this.views[name] = new Cls($(`#view-${name}`), this);
        this.views[name].onScope && this.views[name].onScope(this.scope);
      });
      await this.loading[name];
    }
    if (this.current && this.current !== name) this.views[this.current]?.hide?.();
    this.current = name;
    this.views[name].show && this.views[name].show();
  }
  loop() {
    let last = performance.now();
    const step = (now) => {
      const dt = Math.min(0.1, (now - last) / 1000);
      last = now;
      const s = this.scope;
      if (s && s.ready) {
        s.tick(dt);
        if (s.d) sound.feed(s.org, s.d);
        if (s.kind === "replay" && s.episode && s.episode.k !== this.lastEpisodeK) {
          const prev = s.episodes.find((e) => e.k === this.lastEpisodeK);
          this.lastEpisodeK = s.episode.k;
          if (prev && s.playing) this.episodeSound(prev);
        }
      }
      const v = this.views[this.current];
      if (v && v.frame) v.frame(dt);
      requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }
}

export const lab = new Lab();
window.lab = lab;
wireSoundButton();
const route = () => lab.show((location.hash || "#observatory").slice(1).split("/")[0]);
window.addEventListener("hashchange", route);
$("#tour-btn").addEventListener("click", async () => {
  if (location.hash !== "#observatory") location.hash = "#observatory";
  await lab.show("observatory");
  lab.views.observatory.tour();
});
route();
lab.loop();
lab.pill();
lab.context();
api("/api/info").then((i) => { if (!i.live) toast("The live organism is off (server started with --no-live). Runs and replays still work.", ""); }).catch(() => {});
