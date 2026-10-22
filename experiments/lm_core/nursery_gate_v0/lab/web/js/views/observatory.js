// The Observatory. Two ways to look:
// SIMPLE (the default): the organism in 3D, a caption that says in plain words what is happening right now, a
//   scoreboard, and a few big buttons (teach it, ask me, practice, test).
// ALL INSTRUMENTS: the protocol timeline, the piano roll of all 64 units, the race and the mouth, the episode card,
//   the observables, and every control (folded into sections).
// A guided tour (tour.js) points at each part.

import { h, put, $, fmt, fmtTime, tip, infoBtn, slider, clamp, MODCSS, PHASE_NAMES, PHASE_COLOR, phaseCSS, toast, explain, api } from "../util.js";
import { Organism3D } from "../organism3d.js";
import { Kymo, race, mouthChart, timeline, spark, dial, curves, ACTION_COLORS } from "../charts.js";
import { windowFrames } from "../data.js";
import { EX, ex } from "../explain.js";
import { sound } from "../audio.js";
import { startTour } from "../tour.js";

const VARIANTS = ["lv-resC-cal-L4-MV583-FEMSGH", "lv-resC-cal-L4-MV583-FEMSG", "lv-resC-cal-L4-MV583-FEMS", "lv-resC-cal-L4-MV583-FE", "lv-resC-cal-L4-MV583", "lv-resC-cal-L4", "living"];
const LIVE_SPEEDS = [["Slow", 1], ["Normal", 3], ["Fast", 12], ["Fastest", 40]];
const REPLAY_SPEEDS = [["Slow", 3], ["Normal", 10], ["Fast", 40], ["Fastest", 150]];
const PROGRAMS = { teach: "one lesson", train: "practice", evaluate: "test", look: "a look", ask: "asking you", judge: "your verdict", rest: "a rest",
  restart: "kill and restart", revise: "changing a rule", custom: "your pattern", key: "a key probe", new: "growing a new organism" };
const store = { get: (k, d) => { try { const v = localStorage.getItem(k); return v == null ? d : v; } catch { return d; } }, set: (k, v) => { try { localStorage.setItem(k, v); } catch { /* private window */ } } };

const panel = (title, info, ...body) => h("section", { class: "panel" },
  h("div", { class: "panel-h" }, h("h3", {}, title), h("span", { class: "spacer" }), info ? infoBtn(ex(info).title, ex(info).html) : null),
  h("div", { class: "panel-b" }, ...body));
const section = (title, open, ...body) => { const d = h("details", { class: "sec" }, h("summary", {}, title), h("div", { class: "sec-b" }, ...body)); d.open = open; return d; };
const cap = (s) => s.charAt(0).toUpperCase() + s.slice(1);

export class Observatory {
  constructor(el, lab) {
    this.el = el; this.lab = lab;
    this.chartT = 0; this.narrT = 0;
    this.hist = { energy: [], cohL: [], dec: [], eng: [] };
    this.kymoSpan = 6000;
    this.selCue = null; this.selSet = "A";
    this.simple = store.get("lab.simple", "1") === "1";
    this.lastTest = null;
    this.build();
  }

  build() {
    const el = this.el;
    el.innerHTML = "";
    // ---- the stage
    this.stage = h("div", { class: "obs-stage" });
    this.hudPhase = h("div", { class: "ph" }, "—");
    this.hudClock = h("div", { class: "hud-clock" }, "");
    this.answer = h("div", { class: "answer-banner" }, h("div", { class: "small" }, "It says"), h("div", { class: "big" }, "—"), h("div", { class: "small" }, ""));
    this.modeBtn = h("button", { class: "btn sm mode-btn", id: "mode-btn", onclick: () => this.setSimple(!this.simple) }, "");
    this.tools = h("div", { class: "hud-tools" },
      this.modeBtn,
      this.btnGauge = h("button", { class: "btn sm on full-only", title: "Steady colours: phases shown relative to the senses' mean phase, so the picture does not spin", onclick: () => this.toggle("gauge") }, "steady colours"),
      this.btnEdges = h("button", { class: "btn sm full-only", title: "Which connections to draw", onclick: () => this.toggle("edges") }, "connections: all"),
      this.btnRotate = h("button", { class: "btn sm full-only", title: "Turn slowly", onclick: () => this.toggle("rotate") }, "turn"),
      h("button", { class: "btn sm", title: "Save the picture as a PNG", onclick: () => this.snapshot() }, "save image"),
      infoBtn("What am I looking at?", EX.loom.html));
    this.narr = { head: h("div", { class: "n-head" }, ""), body: h("div", { class: "n-body" }, ""), last: h("div", { class: "n-last" }, "") };
    this.narrEl = h("div", { class: "narrate" }, this.narr.head, this.narr.body, this.narr.last);
    this.stage.append(h("div", { class: "hud" }, h("div", { class: "hud-phase full-only" }, this.hudPhase), this.hudClock), this.tools, this.answer, this.narrEl);
    // ---- the instruments (full mode)
    this.tlCanvas = h("canvas");
    this.tlDetail = h("canvas");
    const tl = h("section", { class: "panel obs-timeline" },
      h("div", { class: "panel-h" }, h("h3", {}, "Timeline"), h("span", { class: "sub", id: "tl-sub" }, ""), h("span", { class: "spacer" }), infoBtn(EX.phases.title, EX.phases.html)),
      h("div", { class: "timeline" }, this.tlCanvas, this.tlDetail));
    this.kymoCv = h("canvas");
    this.kymo = new Kymo(this.kymoCv);
    const kspan = h("div", { class: "seg" }, ...[[2000, "20 tu"], [6000, "60 tu"], [20000, "200 tu"]].map(([v, l]) =>
      h("button", { class: v === this.kymoSpan ? "on" : "", onclick: (e) => { this.kymoSpan = v; [...e.target.parentNode.children].forEach((b) => b.classList.toggle("on", b === e.target)); } }, l)));
    const kp = h("section", { class: "panel chart-panel" },
      h("div", { class: "panel-h" }, h("h3", {}, "Piano roll"), h("span", { class: "sub" }, "every oscillator over time: rows = units, colour = phase, light = activity"), h("span", { class: "spacer" }), kspan, infoBtn(EX.kymo.title, EX.kymo.html)),
      h("div", { class: "panel-b", style: { flex: 1, display: "flex", minHeight: 0 } }, this.kymoCv));
    this.raceCv = h("canvas"); this.mouthCv = h("canvas");
    const rp = h("section", { class: "panel chart-panel" },
      h("div", { class: "panel-h" }, h("h3", {}, "Race"), h("span", { class: "sub" }, "which memory register answers: each line is one register's activity"), h("span", { class: "spacer" }), infoBtn(EX.race.title, EX.race.html)),
      h("div", { class: "panel-b", style: { flex: 1, display: "grid", gridTemplateRows: "minmax(0,1fr) auto minmax(0,1fr)", gap: "4px", minHeight: 0 } },
        this.raceCv,
        h("div", { class: "panel-h", style: { padding: "0", minHeight: "16px" } }, h("h3", {}, "Mouth"), h("span", { class: "chart-legend" }, ...ACTION_COLORS.map((c, a) => h("span", { style: { color: c } }, `● a${a}`))), h("span", { class: "spacer" }), infoBtn(EX.mouth.title, EX.mouth.html)),
        this.mouthCv));
    // ---- the side: simple panels and full panels
    this.scoreBox = h("div", { class: "score" });
    this.teachBox = h("div", { class: "controls" });
    this.simpleSide = h("div", { class: "simple-only side-stack" },
      h("section", { class: "panel", id: "score-panel" }, h("div", { class: "panel-h" }, h("h3", {}, "How it's doing")), h("div", { class: "panel-b" }, this.scoreBox)),
      h("section", { class: "panel", id: "teach-panel" }, h("div", { class: "panel-h" }, h("h3", { id: "teach-title" }, "Teach it"), h("span", { class: "spacer" }), infoBtn(EX.organism.title, EX.organism.html)), h("div", { class: "panel-b" }, this.teachBox)));
    this.epBox = h("div", { class: "episode-card" });
    this.feed = h("div", { class: "feed-list" });
    this.statBox = h("div", { class: "stat-grid" });
    this.ctlBox = h("div", { class: "controls" });
    this.fullSide = h("div", { class: "full-only side-stack" },
      panel("Episode", "phases", this.epBox, this.feed),
      panel("Observables", "observables", this.statBox),
      h("section", { class: "panel" }, h("div", { class: "panel-h" }, h("h3", { id: "ctl-title" }, "Controls"), h("span", { class: "spacer" }), infoBtn(EX.organism.title, EX.organism.html)), h("div", { class: "panel-b" }, this.ctlBox)));
    this.side = h("div", { class: "obs-side" }, this.simpleSide, this.fullSide);
    this.obs = h("div", { class: "obs" }, this.stage, tl, h("div", { class: "obs-bottom" }, kp, rp), this.side);
    el.append(this.obs);
    this.o3d = new Organism3D(this.stage);
    this.buildStats();
    this.setSimple(this.simple, true);
    // pointer
    const cv = this.o3d.renderer.domElement;
    cv.addEventListener("pointermove", (e) => this.hover(e));
    cv.addEventListener("pointerleave", () => { tip(null); this.o3d.hover = -1; });
    cv.addEventListener("click", (e) => this.click(e));
    this.tlCanvas.addEventListener("click", (e) => this.seekTimeline(e));
    window.addEventListener("keydown", (e) => this.key(e));
  }

  setSimple(on, quiet = false) {
    this.simple = on;
    store.set("lab.simple", on ? "1" : "0");
    this.obs.classList.toggle("simple", on);
    this.modeBtn.textContent = on ? "Show all instruments" : "Simple view";
    this.o3d.reserve = on ? { top: 40, bottom: 122 } : { top: 44, bottom: 74 };  // room for the tool row and the caption
    requestAnimationFrame(() => this.o3d.resize());
    if (on && /^A\d+$/.test(this.selSet)) { this.selSet = "A"; this.selCue = null; }   // the capacity sets live under all instruments
    if (this.scope) this.renderCues();
    if (!quiet && !on) toast("All instruments: the timeline, every oscillator over time, the race, the observables and every control. Each panel has an (i).");
  }

  tour() {
    const o = this.o3d;
    const colRect = (a, b) => () => {
      if (!o.screen) return null;
      const r = this.stage.getBoundingClientRect();
      let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
      for (let k = a; k < b; k++) { x0 = Math.min(x0, o.screen[3 * k]); x1 = Math.max(x1, o.screen[3 * k]); y0 = Math.min(y0, o.screen[3 * k + 1]); y1 = Math.max(y1, o.screen[3 * k + 1]); }
      return new DOMRect(r.left + x0 - 26, r.top + y0 - 30, x1 - x0 + 52, y1 - y0 + 60);
    };
    this._autoTour = true;
    const wasSimple = this.simple;
    if (!wasSimple) this.setSimple(true, true);
    startTour([
      { title: "Welcome to the lab", text: "<p>This is a <b>living organism of 64 oscillators</b>. Like a tiny brain, it learns which action each cue calls for, from reward alone. Nobody shows it the answers.</p><p>This tour shows you what you are looking at and what to press. It takes a minute.</p>", target: null },
      { title: "The senses", text: "<p>These 16 dots are its <b>senses</b>. When the world shows it a cue, the cue holds them in a pattern of phases. The coloured spikes coming in from the left are the cue pressing on them.</p><p>Colour is a dot's phase, its rhythm's timing. Glow is how active it is.</p>", target: colRect(0, 16) },
      { title: "The memory", text: "<p>Sixteen <b>memory registers</b> (pairs of dots). Each can learn to recognize one cue.</p><p>When a cue arrives, the registers <b>race</b>, and the one that recognizes it best lights up and wins. A register that has learned nothing yet stays dim.</p>", target: colRect(32, 64) },
      { title: "The mouth", text: "<p>The <b>mouth</b>. The winning register's connections set its pattern, and that pattern is read as one of <b>four actions</b>, a0 to a3.</p>", target: colRect(16, 32) },
      { title: "The connections", text: "<p>The lines are its <b>connections</b> (couplings). Every sense dot connects to every memory register, and every register to every mouth dot. Nothing is connected inside a column.</p><p><b>Learning means tuning these connections.</b> The bright fan you will see is the winning register's connections.</p>", target: () => this.stage.getBoundingClientRect() },
      { title: "Its answer", text: "<p>What the mouth says right now, and how sure it is.</p>", target: this.answer },
      { title: "What is happening now", text: "<p>This caption tells you, in plain words, what the organism is doing at every moment: a cue arriving, the race, the answer, the learning.</p>", target: this.narrEl, placement: "above" },
      { title: "Teach it", text: "<p>Try it. Pick a cue, then press <b>Teach once</b>, and watch the race, the answer and the learning (gold).</p><p><b>Ask me</b> lets you be the world: you decide whether it was right. <b>Practice</b> runs a dozen lessons. <b>Test it</b> checks what it knows without changing it.</p>", target: () => $("#teach-panel", this.el).getBoundingClientRect() },
      { title: "How it's doing", text: "<p>Its recent answers, how many memories it has formed, and its last test.</p>", target: () => $("#score-panel", this.el).getBoundingClientRect() },
      { title: "When you want more", text: "<p><b>Show all instruments</b> opens the full lab: the timeline of every presentation, the piano roll of all 64 oscillators, the race chart, the physics measurements and every control. Every panel has an <b>(i)</b> that explains it.</p>", target: this.modeBtn },
      { title: "The other rooms", text: "<ul><li><b>Piano:</b> each memory as a string you can play.</li><li><b>Physics:</b> the connections and their spectra.</li><li><b>Runs:</b> recorded lives you can replay.</li><li><b>Experiments:</b> our record.</li><li><b>Learn:</b> the ideas, step by step.</li></ul><p>The speaker at the top right lets you <b>hear</b> it.</p>", target: () => document.getElementById("rail").getBoundingClientRect() },
    ], { onEnd: () => { store.set("lab.toured", "1"); if (!wasSimple) this.setSimple(false, true); } });
  }

  key(e) {
    if (this.el.hidden || /INPUT|SELECT|TEXTAREA/.test(document.activeElement?.tagName || "")) return;
    const s = this.scope;
    if (!s || document.querySelector(".tour")) return;
    const go = (d) => { const ep = s.episode || s.episodes[s.episodes.length - 1]; const t = s.episodes.find((x) => x.k === (ep ? ep.k + d : 0)); if (t) s.seek(t.t0); };
    if (e.key === " ") { e.preventDefault(); if (s.kind === "replay") s.playing = !s.playing; else s.send({ cmd: s.status.paused ? "resume" : "pause" }); }
    else if (e.key === "ArrowRight" && s.kind === "replay") go(1);
    else if (e.key === "ArrowLeft" && s.kind === "replay") go(-1);
    else if (e.key === "g") this.toggle("gauge");
    else if (e.key === "t") this.toggle("edges");
    else if (e.key === "o") this.toggle("rotate");
    else if (e.key === "Escape") this.lab.select(-1);
  }

  snapshot() {
    this.o3d.render();
    const url = this.o3d.renderer.domElement.toDataURL("image/png");
    const s = this.scope, t = s.frame ? Math.round(s.frame.t) : 0;
    const a = document.createElement("a");
    a.href = url;
    a.download = `organism-${s.kind === "replay" ? (s.runId || "run") : "live"}-t${t}.png`;
    document.body.append(a); a.click(); a.remove();
  }

  toggle(what) {
    const o = this.o3d;
    if (what === "gauge") { o.gauge = !o.gauge; this.btnGauge.classList.toggle("on", o.gauge); }
    if (what === "edges") { o.showEdges = { all: "strong", strong: "none", none: "all" }[o.showEdges]; this.btnEdges.textContent = `connections: ${o.showEdges}`; }
    if (what === "rotate") { o.controls.autoRotate = !o.controls.autoRotate; this.btnRotate.classList.toggle("on", o.controls.autoRotate); }
  }

  onScope(scope) {
    this.scope = scope;
    this.hist = { energy: [], cohL: [], dec: [], eng: [] };
    this.lastTest = null;
    if (this.offMeta) this.offMeta();
    const setOrg = () => { if (scope.org) this.o3d.setOrganism(scope.org); this.o3d.selected = this.lab.selectedRegister; };
    this.offMeta = scope.on("meta", setOrg);
    if (scope.org) setOrg();
    $("#ctl-title", this.el).textContent = scope.kind === "live" ? "Controls" : "Replay";
    $("#teach-title", this.el).textContent = scope.kind === "live" ? "Teach it" : "Replay";
    if (this.offs) this.offs.forEach((f) => f());
    this.offs = [];
    if (scope.kind === "live") { this.buildTeach(); this.buildLiveControls(); } else { this.buildReplaySimple(); this.buildReplayControls(); }
  }
  onSelect(r) { this.o3d.selected = r; }
  show() {
    this.o3d.resize();
    if (store.get("lab.toured", "0") !== "1" && !this._autoTour) {
      this._autoTour = true;                              // first visit: offer the tour once
      setTimeout(() => { if (!this.el.hidden && !document.querySelector(".tour") && store.get("lab.toured", "0") !== "1") this.tour(); }, 1200);
    }
  }

  // ---------------------------------------------------------------- what is happening now (plain words)
  narrate() {
    const s = this.scope, f = s.frame, d = s.d, ep = s.episode, w = s.meta && s.meta.world;
    const phase = f.phase || "free";
    const reg = d.winner, conf = Math.max(...d.mouth), say = d.action;
    const cueName = ep && ep.cue != null ? `cue ${ep.cue}` : this.cueSegment() ? "your pattern" : "the cue";
    const rule = ep && ep.cue != null && w && w.rule[ep.cue] != null ? w.rule[ep.cue] : null;
    const isTest = ep && (ep.mode === "eval" || ep.teach === "look" || ep.teach === "custom" || (ep.teach || "").startsWith("key"));
    const theReg = ep && ep.register != null ? ep.register : reg;
    const sure = conf > 0.8 ? "sure" : conf > 0.55 ? "fairly sure" : conf > 0.4 ? "unsure" : "very unsure";
    if (s.kind === "live" && (s.status || {}).paused) return ["Paused", "Its time is frozen. Press Resume on the right to let it live again."];
    switch (phase) {
      case "gap": return ["A short pause", "Nothing is shown to the senses for a moment before the next cue."];
      case "race": return [`${cap(cueName)} is shown to the senses`,
        `The cue holds the senses (the spikes on the left). The 16 memory registers race for it; the one that recognizes it best will light up. Leading now: register ${reg}.${isTest ? " This is a test: nothing will be learned." : ""}`];
      case "recall": return [`Register ${reg} won the race`,
        `Its connections now drive the mouth (right). It is settling on a${say} and is ${sure} (${Math.round(conf * 100)}%).${rule != null ? ` For this cue the world rewards a${rule}.` : ""}`];
      case "read": return ["Trying again", `The cue is shown again on register ${reg}: a correction attempt.`];
      case "learn+": return ["Learning (step 1 of 2)", `The mouth is nudged toward the rewarded answer (the gold spikes on the right) while register ${theReg}'s connections are measured.`];
      case "learn-": return ["Learning (step 2 of 2)", `Now nudged away. The difference between the two moments tunes register ${theReg}'s connections. This is how it learns.`];
      case "learn": return ["Learning", `Register ${theReg}'s connections are being tuned.`];
      case "beat": return ["Thinking", "The mouth's pattern is fed back to the senses (the re-entrant beat), so the organism can move on to what its answer suggests."];
      case "rest": return ["A long rest", "The organism lives on its own for a while, the Gate's delay before a kill-and-restart."];
      default: {
        const st = s.status || {};
        if (s.kind === "live" && st.pending) return ["Your turn", "It has answered. Reward it or not, on the right."];
        if (s.kind === "live" && st.program) return ["Working", `Running: ${st.program}.`];
        if (!s.episodes.length) return ["A newborn organism", "It has never seen a cue: its memory is empty and it has learned no answers, so whatever its mouth shows is noise. Pick a cue on the right and press Teach once."];
        return ["Resting", "Nothing is shown to its senses; it drifts with its own noise. Teach it, ask it, or let it practice."];
      }
    }
  }
  lastOutcome() {
    const s = this.scope, now = s.frame.t;
    let i = s.lastLE(s.episodes, now);
    if (i >= 0 && s.episodes[i].t1 > now) i--;
    const e = s.episodes[i];
    if (!e) return "";
    const said = e.action != null ? `a${e.action}` : "?";
    const cue = e.cue != null ? `cue ${e.cue}` : "a pattern";
    let out;
    if (e.mode === "train" && e.reward != null) {
      out = e.reward ? `✓ Last lesson: ${cue} → it said ${said}, rewarded. Register ${e.to ?? e.register} was tuned toward that answer.`
        : `✗ Last lesson: ${cue} → it said ${said}${e.correct != null ? ` (the world wanted a${e.correct})` : ""}, not rewarded.`;
      const g = e.gate || {};
      if (g.eg_held) out += " The evidence gate protected the memory: one error does not rewrite a consolidated memory.";
      else if (g.eg_refiled) out += " It looked like a different cue, so it was filed in another register.";
      else if (g.eg_opened) out += " Repeated errors opened the gate: the memory is being revised.";
      else if (!e.reward) out += " Its answer connections were weakened.";
    } else if (e.reward != null) out = `${e.reward ? "✓" : "✗"} Last test: ${cue} → it said ${said}${e.correct != null ? `; the right answer is a${e.correct}` : ""}.`;
    else out = `Last: ${cue} → it said ${said}.`;
    return out;
  }
  updateNarration() {
    const [head, body] = this.narrate();
    if (this.narr.head.textContent !== head) this.narr.head.textContent = head;
    if (this.narr.body.textContent !== body) this.narr.body.textContent = body;
    const last = this.lastOutcome();
    if (this.narr.last.textContent !== last) this.narr.last.textContent = last;
    this.narr.last.className = `n-last ${last.startsWith("✓") ? "ok" : last.startsWith("✗") ? "no" : ""}`;
  }

  // ---------------------------------------------------------------- the scoreboard
  updateScore() {
    const s = this.scope;
    const eps = s.kind === "replay" ? s.episodes.slice(0, s.lastLE(s.episodes, s.frame.t) + 1) : s.episodes;
    const train = eps.filter((e) => e.mode === "train" && e.reward != null);
    const recent = train.slice(-12);
    const right = recent.filter((e) => e.reward).length;
    const lastE = eps[eps.length - 1];
    const carved = lastE && lastE.registers ? lastE.registers.filter((r) => r.carved).length : 0;
    const key = `${train.length}:${carved}:${this.lastTest && this.lastTest.acc}`;
    if (key === this._scoreKey) return;
    this._scoreKey = key;
    const box = this.scoreBox;
    box.innerHTML = "";
    put(box,
      h("div", { class: "score-row" }, h("span", { class: "score-k" }, "Lessons so far"), h("span", { class: "score-v" }, String(train.length))),
      h("div", { class: "score-row" }, h("span", { class: "score-k" }, "Recent answers"),
        h("span", { class: "answers" }, ...(recent.length ? recent.map((e) => h("i", { class: e.reward ? "ok" : "no", title: `cue ${e.cue} → a${e.action}` })) : [h("span", { class: "score-dim" }, "none yet")]))),
      recent.length ? h("div", { class: "score-row" }, h("span", { class: "score-k" }, ""), h("span", { class: "score-dim" }, `${right} of the last ${recent.length} rewarded (chance is about 1 in 4)`)) : null,
      h("div", { class: "score-row" }, h("span", { class: "score-k" }, "Memories formed"),
        h("span", { class: "mem-bar" }, h("i", { style: { width: `${(carved / 16) * 100}%` } })), h("span", { class: "score-v" }, `${carved} / 16`)),
      h("div", { class: "score-row" }, h("span", { class: "score-k" }, "Last test"),
        h("span", { class: "score-v" }, this.lastTest ? `${Math.round(this.lastTest.acc * 100)}% right${s.meta && s.meta.world && s.meta.world.sets[this.lastTest.set] ? ` on set ${this.lastTest.set}` : ""}` : "not tested yet")));
  }

  // ---------------------------------------------------------------- simple panels
  buildTeach() {
    const s = this.scope, box = this.teachBox;
    box.innerHTML = "";
    this.setTabsS = h("div", { class: "seg" });
    this.cueGridS = h("div", { class: "cue-grid wide" });
    const pickCue = () => {
      if (this.selCue == null) {
        const w = s.meta && s.meta.world;
        const list = w ? w.sets[this.selSet] : [];
        if (list && list.length) { this.selCue = list[Math.floor(Math.random() * list.length)]; this.renderCues(); }
      }
      return this.selCue;
    };
    this.askBoxS = h("div", { class: "ask-box", hidden: true });
    this.progressS = h("div", { class: "hud-clock" }, "");
    this.pauseBtnS = h("button", { class: "btn", onclick: () => s.send({ cmd: s.status.paused ? "resume" : "pause" }) }, "Pause");
    const speedSeg = h("div", { class: "seg" }, ...LIVE_SPEEDS.map(([l, v]) => h("button", { class: v === (s.status.speed ?? 3) ? "on" : "", onclick: (e) => { s.send({ cmd: "speed", value: v }); [...speedSeg.children].forEach((b) => b.classList.toggle("on", b === e.target)); } }, l)));
    put(box,
      h("div", { class: "widget-note" }, "1. Pick a cue. Each is a pattern of phases (the colours); the label says which action the world rewards for it."),
      this.setTabsS, this.cueGridS,
      h("div", { class: "widget-note" }, "Set A holds its first lessons. Set B holds other cues, taught after A, to see whether new learning erases the old."),
      h("div", { class: "widget-note" }, "2. Then:"),
      h("div", { class: "big-actions" },
        h("button", { class: "btn primary big", title: "One lesson: it answers, and the world rewards it only if it is right", onclick: () => { const c = pickCue(); if (c != null) s.send({ cmd: "teach", cue: c, teach: "bandit" }); } }, "Teach once"),
        h("button", { class: "btn big", title: "You are the world: it answers, and you decide whether to reward it", onclick: () => { const c = pickCue(); if (c != null) s.send({ cmd: "ask", cue: c }); } }, "Ask me"),
        h("button", { class: "btn big", title: "Twelve lessons on this set of cues, two each, in random order", onclick: () => s.send({ cmd: "train", set: this.selSet, per_cue: 2, teach: "bandit" }) }, "Practice ×12"),
        h("button", { class: "btn big", title: "Show every cue of the set twice, with nothing learned, and count the right answers", onclick: () => s.send({ cmd: "evaluate", set: this.selSet, reps: 2 }) }, "Test it")),
      this.askBoxS, this.progressS,
      h("div", { class: "widget-note" }, "Speed:"), speedSeg,
      h("div", { class: "row" }, this.pauseBtnS,
        h("button", { class: "btn ghost", title: "Stop after the current lesson", onclick: () => s.send({ cmd: "stop" }) }, "Stop"),
        h("button", { class: "btn ghost", title: "A newborn organism, as at birth (the same seed and world)", onclick: () => { s.send({ cmd: "new", seed: (s.session && s.session.cfg && s.session.cfg.seed) || 191, variant: (s.session && s.session.cfg && s.session.cfg.variant) || VARIANTS[0], world: (s.session && s.session.cfg && s.session.cfg.world) || "bandit" }); this.lastTest = null; toast("A newborn organism: its memory is empty."); } }, "Start over")));
    this.offs.push(
      s.on("session", () => this.renderCues()), s.on("meta", () => this.renderCues()),
      s.on("status", (st) => this.onStatus(st)), s.on("ask", (d) => this.onAsk(d)),
      s.on("progress", (d) => { this.prog = { program: d.program, text: `${cap(PROGRAMS[d.program] || d.program)}: ${d.done} of ${d.of}` }; this.onStatus(s.status || {}); }),
      s.on("evaluation", (d) => { this.lastTest = { acc: d.accuracy, set: d.set }; this._scoreKey = null; toast(`Test on set ${d.set}: ${Math.round(d.accuracy * 100)}% right (nothing was learned during the test).`, "good"); }));
    this.renderCues();
  }

  buildReplaySimple() {
    const s = this.scope, box = this.teachBox, m = s.manifest || {};
    box.innerHTML = "";
    this.playBtnS = h("button", { class: "btn primary big", onclick: () => { s.playing = !s.playing; } }, "Play");
    const speedSeg = h("div", { class: "seg" }, ...REPLAY_SPEEDS.map(([l, v]) => h("button", { class: v === 10 ? "on" : "", onclick: (e) => { s.speed = v; [...speedSeg.children].forEach((b) => b.classList.toggle("on", b === e.target)); } }, l)));
    s.speed = 10;
    const go = (d) => { const ep = s.episode || s.episodes[0]; const t = s.episodes.find((x) => x.k === (ep ? ep.k + d : 0)); if (t) s.seek(t.t0); };
    this.learnCvS = h("canvas", { style: { width: "100%", height: "110px", cursor: "pointer" } });
    this.learnCvS.addEventListener("click", (ev) => this.jumpFromCurve(ev, this.learnCvS));
    put(box,
      h("div", { class: "widget-note" }, `A recorded life: ${m.title || s.runId}. Play it, or step through it one lesson at a time.`),
      h("div", { class: "big-actions" }, this.playBtnS,
        h("button", { class: "btn big", onclick: () => go(-1) }, "◀ Previous"),
        h("button", { class: "btn big", onclick: () => go(1) }, "Next ▶")),
      h("div", { class: "widget-note" }, "Speed:"), speedSeg,
      h("div", { class: "widget-note", style: { marginTop: "6px" } }, "How it learned over this life (green: share of lessons rewarded; dots: tests). Click to jump."),
      this.learnCvS,
      m.tracks && m.tracks.length > 1 ? h("div", { class: "widget-note" }, `This run followed ${m.tracks.length} organisms; switch between them under All instruments.`) : null,
      h("button", { class: "btn", onclick: () => this.lab.goLive() }, "Back to the live organism"));
    api(`${s.base}/curve`).then((c) => { this.curveData = c; });
  }
  jumpFromCurve(ev, cv) {
    const s = this.scope, c = this.curveData;
    if (!c || !c.reward.length) return;
    const r = cv.getBoundingClientRect(), k1 = s.episodes.length ? s.episodes[s.episodes.length - 1].k : 1;
    const k = Math.round(((ev.clientX - r.left - 46) / (r.width - 56)) * k1);
    const e = s.episodes.find((x) => x.k >= k);
    if (e) s.seek(e.t0);
  }

  // ---------------------------------------------------------------- pointer
  unitInfo(k) {
    const s = this.scope, d = s.d, org = s.org;
    if (!d) return "";
    const mod = k < 16 ? "a sense" : k < 32 ? "a mouth unit" : "a memory unit";
    const r = org.regOf[k];
    let html = `<b>unit ${k}</b>: ${mod}${r >= 0 ? `, in register ${r}` : `, site ${k % 16}`}<br>`;
    html += `activity (amplitude) <span class="mono">${fmt(d.amp[k], 3)}</span> · phase <span class="mono">${fmt(this.o3d.gauge ? d.rel[k] : d.ph[k], 2)}</span> rad`;
    if (r >= 0) html += `<br>input from the senses <span class="mono">${fmt(d.drive[r], 2)}</span> · register activity <span class="mono">${fmt(d.regAmp[r], 3)}</span>${d.regAmp[r] > 0.8 ? " (engaged)" : " (quiet)"}`;
    const seg = s.segment;
    if (k < 16 && seg && seg.mask) html += `<br>${seg.mask[k] ? `held by the cue (phase <span class="mono">${fmt(seg.cue[k], 2)}</span>)` : "not shown this time: free"}`;
    if (seg && seg.mu && r >= 0 && seg.mu[r] < -0.5) html += "<br>held quiet by the search (quenched)";
    if (r >= 0) html += "<br><span style=\"color:var(--dim)\">click to follow this register</span>";
    return html;
  }
  hover(e) {
    const r = e.target.getBoundingClientRect();
    const k = this.o3d.pick(e.clientX - r.left, e.clientY - r.top);
    this.o3d.hover = k;
    tip(k >= 0 ? this.unitInfo(k) : null, e.clientX, e.clientY);
  }
  click(e) {
    const r = e.target.getBoundingClientRect();
    const k = this.o3d.pick(e.clientX - r.left, e.clientY - r.top);
    if (k < 0) { this.lab.select(-1); return; }
    if (e.shiftKey && this.scope.kind === "live") {
      this.scope.send({ cmd: "kick", unit: k, amp: 1.2, phase: Math.random() * Math.PI * 2 });
      toast(`Kicked unit ${k}: a push of size 1.2 at a random phase.`);
      return;
    }
    const reg = this.scope.org.regOf[k];
    this.lab.select(reg >= 0 && reg !== this.lab.selectedRegister ? reg : -1);
  }
  seekTimeline(e) {
    const s = this.scope;
    if (s.kind !== "replay") return;
    const r = this.tlCanvas.getBoundingClientRect();
    s.seek(s.tStart + ((e.clientX - r.left) / r.width) * (s.tEnd - s.tStart));
  }

  // ---------------------------------------------------------------- observables (all instruments)
  buildStats() {
    const mk = (key, label, info) => {
      const v = h("div", { class: "v" }, "–"), cv = h("canvas");
      const el = h("div", { class: "stat", title: "click for its definition", onclick: () => { const x = ex(info); explain(x.title, x.html); } }, h("div", { class: "k" }, label), v, cv);
      this.statBox.append(el);
      return { v, cv };
    };
    this.st = {
      energy: mk("energy", "Energy H", "energy"),
      cohL: mk("cohL", "Senses follow the cue", "senses"),
      dec: mk("dec", "Mouth decision", "mouth"),
      eng: mk("eng", "Winner amplitude", "race"),
      reward: mk("reward", "Reward rate", "reward"),
      carved: mk("carved", "Registers carved", "carved"),
      iphase: mk("iphase", "I_phase", "canon"),
      npd: mk("npd", "NPD (canon)", "canon"),
      clr: mk("clr", "Strong bonds > 4/r*", "clr"),
      rank: mk("rank", "Effective rank", "spectrum"),
      lock: mk("lock", "Register lock", "canon"),
      key: mk("key", "Key match (cue)", "keymatch"),
    };
  }
  updateStats() {
    const s = this.scope, d = s.d;
    if (!d) return;
    const H = this.hist, push = (a, x) => { a.push(x); if (a.length > 240) a.shift(); };
    const sg = this.cueSegment(), ph = d.ph;
    let follow = null;
    if (sg && sg.cue && sg.mask && s.segment && s.segment.cue) {
      let x = 0, y = 0, n = 0;
      for (let j = 0; j < 16; j++) if (sg.mask[j]) { x += Math.cos(ph[j] - sg.cue[j]); y += Math.sin(ph[j] - sg.cue[j]); n++; }
      follow = n ? Math.hypot(x, y) / n : null;
    }
    push(H.energy, d.energy); push(H.cohL, follow); push(H.dec, Math.max(...d.mouth)); push(H.eng, d.regAmp[d.winner]);
    const st = this.st;
    st.energy.v.textContent = fmt(d.energy, 1); spark(st.energy.cv, H.energy, { color: "#82a8ff" });
    st.cohL.v.textContent = follow == null ? "no cue" : fmt(follow, 2); spark(st.cohL.cv, H.cohL, { color: MODCSS.P, min: 0, max: 1 });
    st.dec.v.textContent = `${fmt(Math.max(...d.mouth), 2)} · a${d.action}`; spark(st.dec.cv, H.dec, { color: MODCSS.L, min: 0, max: 1 });
    st.eng.v.textContent = `${fmt(d.regAmp[d.winner], 2)} · r${d.winner}`; spark(st.eng.cv, H.eng, { color: MODCSS.H, min: 0, max: 1.8 });
    const eps = s.kind === "replay" ? s.episodes.slice(0, s.lastLE(s.episodes, s.frame.t) + 1) : s.episodes;
    const train = eps.filter((e) => e.mode === "train" && e.reward != null);
    const rr = [];
    for (let i = 0; i < train.length; i++) {
      const w = train.slice(Math.max(0, i - 23), i + 1);
      rr.push(w.filter((e) => e.reward).length / w.length);
    }
    st.reward.v.textContent = rr.length ? fmt(rr[rr.length - 1], 2) : "–"; spark(st.reward.cv, rr.slice(-200), { color: MODCSS.good, min: 0, max: 1, line: 0.25 });
    const carved = eps.map((e) => (e.registers ? e.registers.filter((r) => r.carved).length : null)).slice(-200);
    st.carved.v.textContent = carved.length ? String(carved[carved.length - 1]) : "–"; spark(st.carved.cv, carved, { color: MODCSS.H, min: 0, max: 16, fill: false });
    const obs = (k) => eps.slice(-200).map((e) => { const o = e.obs || {}; const c = o.canon || {}; const v = o[k] ?? c[k]; return v == null ? null : v; });
    const ip = obs("full_I_phase"), np = obs("full_NPD"), lk = obs("hidden_block_lock");
    const cl = eps.slice(-200).map((e) => (e.obs && (e.obs.clr_strong_above ?? (e.obs.clr && e.obs.clr.strong_above_line))) ?? null);
    const rk = eps.slice(-200).map((e) => (e.obs && (e.obs.eff_rank ?? (e.obs.structural && e.obs.structural.full_effective_rank))) ?? null);
    const last = (a) => { for (let i = a.length - 1; i >= 0; i--) if (a[i] != null) return a[i]; return null; };
    st.iphase.v.textContent = fmt(last(ip), 3); spark(st.iphase.cv, ip, { color: "#c58bff" });
    st.npd.v.textContent = last(np) == null ? "–" : String(last(np)); spark(st.npd.cv, np, { color: "#c58bff", fill: false });
    st.clr.v.textContent = fmt(last(cl), 2); spark(st.clr.cv, cl, { color: MODCSS.gold, min: 0, max: 1 });
    st.rank.v.textContent = fmt(last(rk), 1); spark(st.rank.cv, rk.filter((x) => x != null), { color: "#82a8ff", fill: false });
    st.lock.v.textContent = fmt(last(lk), 2); spark(st.lock.cv, lk, { color: MODCSS.H, min: 0, max: 1 });
    const ep = s.episode;
    const km = ep && ep.obs && ep.obs.key_match;
    st.key.v.textContent = km ? `${fmt(Math.max(...km), 2)} · r${km.indexOf(Math.max(...km))}` : "–";
    spark(st.key.cv, km || [], { color: MODCSS.P, min: 0, max: 1, fill: true });
  }

  // ---------------------------------------------------------------- the episode card (all instruments)
  updateEpisode() {
    const s = this.scope, d = s.d, ep = s.episode, box = this.epBox;
    const seg = this.cueSegment();
    const cueTxt = ep && ep.cue != null ? `cue ${ep.cue}` : seg && seg.cue ? "a pattern" : "no cue";
    if (!this._epEls) {
      this._epEls = {
        title: h("div", { class: "ep-title" }, "—"),
        chips: h("div", { class: "ep-row" }),
        dial: h("canvas", { class: "cue-dial" }),
        cueInfo: h("div", { style: { display: "grid", gap: "3px", fontSize: "12px", color: "var(--text-2)" } }),
        mouth: h("div", { class: "mouth-bars" }, ...[0, 1, 2, 3].map((a) => h("div", { class: "mouth-bar" }, h("div", { class: "bar" }, h("i")), `a${a}`))),
        writes: h("div", { class: "ep-row", style: { fontSize: "11.5px", color: "var(--dim)" } }),
      };
      const E = this._epEls;
      box.append(E.title, E.chips, h("div", { class: "ep-row", style: { gap: "12px", flexWrap: "nowrap" } }, E.dial, E.cueInfo), E.mouth, E.writes);
    }
    const E = this._epEls;
    E.title.textContent = ep ? `Episode ${ep.k}` : "Between episodes";
    E.chips.innerHTML = "";
    if (ep) {
      E.chips.append(h("span", { class: "chip" }, ep.mode || "—"));
      if (ep.teach) E.chips.append(h("span", { class: "chip" }, ep.teach));
      if (ep.reward != null) E.chips.append(h("span", { class: `chip ${ep.reward ? "good" : "bad"}` }, h("i"), ep.reward ? "rewarded" : "not rewarded"));
      if (ep.gate && Object.keys(ep.gate).length) E.chips.append(h("span", { class: "chip gold" }, Object.keys(ep.gate).join(" ").replaceAll("eg_", "gate ")));
    }
    if (seg && seg.cue) dial(E.dial, seg.cue, { mask: seg.mask, ref: this.o3d.gauge ? d.psi : 0 });
    else dial(E.dial, new Array(16).fill(0), { mask: new Array(16).fill(0) });
    const routed = ep && ep.register != null ? ep.register : d.winner;
    E.cueInfo.innerHTML = "";
    put(E.cueInfo,
      h("div", {}, h("b", { style: { color: "var(--P)" } }, cueTxt), seg && seg.mask ? ` · ${seg.mask.filter(Boolean).length}/16 sites shown` : ""),
      h("div", {}, "engaged ", h("b", { style: { color: "var(--H)" } }, `register ${d.winner}`), ` (amp ${fmt(d.regAmp[d.winner], 2)})`),
      ep && ep.register != null ? h("div", {}, "routed to ", h("b", {}, `r${routed}`), ep.to != null && ep.to !== ep.register ? ` → refiled r${ep.to}` : "") : null,
      ep && ep.correct != null ? h("div", {}, "the world's rule: ", h("b", { style: { color: ACTION_COLORS[ep.correct] } }, `a${ep.correct}`)) : null,
      ep && ep.action != null ? h("div", {}, "it answered ", h("b", { style: { color: ACTION_COLORS[ep.action] } }, `a${ep.action}`)) : null);
    [...E.mouth.children].forEach((el, a) => {
      el.querySelector("i").style.height = `${clamp(d.mouth[a], 0, 1) * 100}%`;
      el.querySelector("i").style.background = `linear-gradient(0deg, ${ACTION_COLORS[a]}55, ${ACTION_COLORS[a]})`;
      el.classList.toggle("win", a === d.action);
      el.classList.toggle("correct", ep != null && a === ep.correct);
    });
    E.writes.textContent = ep && ep.events ? `events: ${[...new Set(ep.events)].join(", ")}` : "";
  }
  cueSegment() {
    const s = this.scope, ep = s.episode;
    if (s.segment && s.segment.cue) return s.segment;
    if (!ep) return null;
    for (let i = s.segments.length - 1; i >= 0; i--) {
      const g = s.segments[i];
      if (g.t0 < ep.t0) break;
      if (g.cue && g.t0 <= s.frame.t) return g;
    }
    return null;
  }

  // ---------------------------------------------------------------- all controls (all instruments), folded
  buildLiveControls() {
    const s = this.scope, box = this.ctlBox;
    box.innerHTML = "";
    const speedFmt = (v) => (v >= 2.99 ? "max" : `${fmt(Math.pow(10, v), Math.pow(10, v) < 1 ? 2 : 1)} tu/s`);
    this.pauseBtn = h("button", { class: "btn", onclick: () => s.send({ cmd: s.status.paused ? "resume" : "pause" }) }, "Pause");
    this.speed = slider({ name: "Speed", min: -0.6, max: 3, step: 0.01, value: Math.log10(s.status.speed || 3), fmt: speedFmt,
      hint: "organism time per second (1 tu = 100 steps); one lesson takes about 33 tu",
      onchange: (v) => s.send({ cmd: "speed", value: v >= 2.99 ? 0 : Math.pow(10, v) }) });
    this.progress = h("div", { class: "hud-clock" }, "");
    this.setTabs = h("div", { class: "seg" });
    this.cueGrid = h("div", { class: "cue-grid" });
    const act = (cmd, extra = {}) => { if (this.selCue == null) return toast("Pick a cue first."); s.send({ cmd, cue: this.selCue, ...extra }); };
    this.askBox = h("div", { class: "ask-box", hidden: true });
    // the cue designer
    this.design = { ph: Array.from({ length: 16 }, () => Math.random() * 2 * Math.PI - Math.PI), mask: new Array(16).fill(true) };
    const dz = h("canvas", { style: { width: "150px", height: "150px", cursor: "grab", flex: "none" } });
    const drawDesign = () => dial(dz, this.design.ph, { mask: this.design.mask, label: "your cue" });
    let drag = -1;
    const siteAt = (e) => {
      const r = dz.getBoundingClientRect(), x = e.clientX - r.left - r.width / 2, y = e.clientY - r.top - r.height / 2;
      return Math.round((((Math.atan2(y, x) + Math.PI / 2) / (2 * Math.PI)) * 16 + 16)) % 16;
    };
    dz.addEventListener("pointerdown", (e) => { drag = siteAt(e); dz.setPointerCapture(e.pointerId); });
    dz.addEventListener("pointermove", (e) => {
      if (drag < 0) return;
      const r = dz.getBoundingClientRect(), x = e.clientX - r.left - r.width / 2, y = e.clientY - r.top - r.height / 2;
      this.design.ph[drag] = Math.atan2(-y, x);
      drawDesign();
    });
    dz.addEventListener("pointerup", () => (drag = -1));
    dz.addEventListener("dblclick", (e) => { const j = siteAt(e); this.design.mask[j] = !this.design.mask[j]; drawDesign(); });
    const sendDesign = (cmd) => s.send({ cmd, phases: this.design.ph, mask: this.design.mask.map((m) => (m ? 1 : 0)) });
    const setSel = h("select", {}, h("option", {}, "A"));
    const perCue = h("input", { type: "number", value: 12, min: 1, max: 200, style: { width: "64px" } });
    const teachSel = h("select", {}, h("option", { value: "bandit" }, "reward"), h("option", { value: "supervised" }, "answer"));
    this.setSel = setSel;
    const reviseSel = h("select", {}, ...[0, 1, 2, 3].map((a) => h("option", { value: a }, `→ a${a}`)));
    const st = s.status || {}, ph = st.phys || { T: 0.05, clamp: 6, lam: 4 }, mech = st.mech || {};
    const send = (param) => (v) => s.send({ cmd: "set", param, value: v });
    this.mechBox = h("div", { class: "controls" });
    const seed = h("input", { type: "number", value: (s.session && s.session.cfg && s.session.cfg.seed) || 191, style: { width: "80px" } });
    const variant = h("select", {}, ...VARIANTS.map((v) => h("option", { value: v }, v.replace("lv-resC-cal-L4-MV583-", "").replace("lv-resC-cal-L4", "L4"))));
    const world = h("select", {}, ...["bandit", "chain", "G1", "G2", "similar"].map((w) => h("option", { value: w }, w)));
    put(box,
      h("div", { class: "row" }, this.pauseBtn,
        h("button", { class: "btn", title: "Stop the program after this episode", onclick: () => s.send({ cmd: "stop" }) }, "Stop"),
        h("button", { class: "btn bad", title: "Abort now (the organism keeps its state)", onclick: () => s.send({ cmd: "abort" }) }, "Abort")),
      this.speed, this.progress,
      section("Cues and lessons", true, this.setTabs, this.cueGrid,
        h("div", { class: "row" },
          h("button", { class: "btn", title: "A frozen read: present the cue, no writes", onclick: () => act("look") }, "Look"),
          h("button", { class: "btn", title: "One Gate episode: reward only (W1 bandit)", onclick: () => act("teach", { teach: "bandit" }) }, "Teach · reward"),
          h("button", { class: "btn", title: "One supervised episode: the correct code is the target", onclick: () => act("teach", { teach: "supervised" }) }, "Teach · answer"),
          h("button", { class: "btn primary", title: "You are the world: it answers, you reward it or not", onclick: () => act("ask") }, "Ask me")),
        this.askBox),
      section("Programs", false,
        h("div", { class: "row" }, setSel, perCue, h("span", { class: "hud-clock" }, "per cue"), teachSel),
        h("div", { class: "row" },
          h("button", { class: "btn", onclick: () => s.send({ cmd: "train", set: setSel.value, per_cue: +perCue.value, teach: teachSel.value }) }, "Train set"),
          h("button", { class: "btn", onclick: () => s.send({ cmd: "evaluate", set: setSel.value, reps: 4 }) }, "Evaluate"),
          h("button", { class: "btn", onclick: () => s.send({ cmd: "rest", steps: 2000 }) }, "Rest 20 tu"),
          h("button", { class: "btn", title: "Kill and restart: a fresh state, the same couplings", onclick: () => s.send({ cmd: "restart" }) }, "Restart")),
        h("div", { class: "row" }, h("button", { class: "btn", onclick: () => act("revise", { action: +reviseSel.value }) }, "Revise the cue's rule"), reviseSel)),
      section("Draw your own cue", false,
        h("div", { class: "row", style: { flexWrap: "nowrap", alignItems: "flex-start" } }, dz,
          h("div", { style: { display: "grid", gap: "6px" } },
            h("div", { class: "widget-note" }, "Drag a dot to set that site's phase; double-click to hide it."),
            h("div", { class: "row" },
              h("button", { class: "btn sm", onclick: () => { this.design.ph = this.design.ph.map(() => Math.random() * 2 * Math.PI - Math.PI); drawDesign(); } }, "random"),
              h("button", { class: "btn sm", title: "Start from the selected cue's pattern", onclick: () => { const w = s.meta && s.meta.world; if (w && this.selCue != null) { this.design.ph = w.cue_codes[this.selCue].slice(); drawDesign(); } } }, "from the cue")),
            h("div", { class: "row" },
              h("button", { class: "btn sm", onclick: () => sendDesign("custom") }, "Look"),
              h("button", { class: "btn sm primary", onclick: () => sendDesign("ask") }, "Ask me"))))),
      section("Physics", false,
        slider({ name: "Temperature T", min: 0.002, max: 0.2, step: 0.002, value: ph.T, fmt: (v) => fmt(v, 3), hint: "the noise; canon 0.05", onchange: send("T") }),
        slider({ name: "Clamp strength", min: 0, max: 12, step: 0.1, value: ph.clamp, fmt: (v) => fmt(v, 1), hint: "how hard the world holds the senses; canon 6", onchange: send("clamp") }),
        slider({ name: "Inhibition λ", min: 0, max: 6, step: 0.1, value: ph.lam, fmt: (v) => fmt(v, 1), hint: "between registers; derived λ* = 4 (the integrator breaks from 6)", onchange: send("lam") })),
      section("Self-moving (11.41–11.45)", false, this.mechBox),
      section("A new organism", false,
        h("div", { class: "row" }, seed, variant, world,
          h("button", { class: "btn", onclick: () => { s.send({ cmd: "new", seed: +seed.value, variant: variant.value, world: world.value }); this.lastTest = null; toast("A new organism is being grown."); } }, "Grow"))));
    dz.closest("details").addEventListener("toggle", (e) => e.target.open && requestAnimationFrame(drawDesign));
    this.renderMech(mech);
    this.renderCues();
    this.onStatus(s.status || {});
  }
  renderMech(mech) {
    const s = this.scope, box = this.mechBox;
    if (!box) return;
    box.innerHTML = "";
    if (!mech.available) { box.append(h("div", { class: "widget-note" }, "This organism has no self-moving hooks (grow a FEMSGH organism to switch them on).")); return; }
    const m = (k, v) => s.send({ cmd: "mech", [k]: v });
    box.append(
      h("div", { class: "widget-note" }, "Lived from birth, the beat stopped reward learning on seed 191 (DESIGN 11.45): try it on a trained organism."),
      slider({ name: "Adaptation κ", min: 0, max: 1, step: 0.01, value: mech.kappa, fmt: (v) => fmt(v, 2), hint: "excitability fatigue; derived κ* = 0.65", onchange: (v) => m("kappa", v) }),
      slider({ name: "Relay gain", min: 0, max: 10, step: 0.1, value: mech.relay_gain, fmt: (v) => fmt(v, 1), hint: "the mouth's pattern driving the senses after recall", onchange: (v) => m("relay_gain", v) }),
      slider({ name: "Beat length", min: 0, max: 1600, step: 20, value: mech.relay_steps, fmt: (v) => `${v} steps`, onchange: (v) => m("relay_steps", v) }),
      h("div", { class: "row" },
        h("button", { class: `btn sm ${mech.relay_clamp ? "on" : ""}`, onclick: () => m("relay_clamp", !mech.relay_clamp) }, "clamp kept"),
        h("button", { class: `btn sm ${mech.relay_cancel ? "on" : ""}`, onclick: () => m("relay_cancel", !mech.relay_cancel) }, "cancel motor (11.43)"),
        infoBtn(EX.selfmoving.title, EX.selfmoving.html)));
    this._mechSig = JSON.stringify(mech);
  }
  renderCues() {
    const s = this.scope;
    if (!s.meta || !s.meta.world) return;
    const w = s.meta.world, all = Object.keys(w.sets), basic = all.filter((n) => !/^A\d+$/.test(n));
    if (!all.includes(this.selSet)) this.selSet = all.includes("A") ? "A" : all[0];
    const fill = (tabs, grid, long) => {
      if (!tabs || !grid) return;
      const sets = long ? basic : all;
      tabs.innerHTML = "";
      for (const name of sets) tabs.append(h("button", { class: name === this.selSet ? "on" : "", onclick: () => { this.selSet = name; this.selCue = null; this.renderCues(); } }, `set ${name}`));
      grid.innerHTML = "";
      for (const c of w.sets[this.selSet]) {
        const cv = h("canvas");
        const b = h("button", { class: `cue-btn ${c === this.selCue ? "sel" : ""}`, title: `cue ${c}: the world rewards a${w.rule[c]}`, onclick: () => { this.selCue = c; this.renderCues(); } }, cv, h("span", {}, long ? `cue ${c} → a${w.rule[c]}` : `${c} → a${w.rule[c]}`));
        grid.append(b);
        requestAnimationFrame(() => {
          const ctx = cv.getContext("2d"); cv.width = 64; cv.height = 34;
          w.cue_codes[c].forEach((p, j) => { ctx.fillStyle = phaseCSS(p, 1); ctx.fillRect(j * 4, 0, 4, 34); });
        });
      }
    };
    fill(this.setTabsS, this.cueGridS, true);
    fill(this.setTabs, this.cueGrid);
    if (this.setSel) { this.setSel.innerHTML = ""; for (const n of Object.keys(w.sets)) this.setSel.append(h("option", { value: n }, n)); this.setSel.value = this.selSet; }
  }
  onStatus(st) {
    if (this.scope.kind !== "live") return;
    for (const b of [this.pauseBtn, this.pauseBtnS]) if (b) b.textContent = st.paused ? "Resume" : "Pause";
    const sig = JSON.stringify(st.mech || {});
    if (st.mech && sig !== this._mechSig) this.renderMech(st.mech);
    const q = st.queue && st.queue.length ? st.queue.map((c) => PROGRAMS[c] || c).join(", ") : "";
    if (!st.program || (this.prog && this.prog.program !== st.program)) this.prog = null;
    const t = st.program ? `${this.prog ? this.prog.text : `Working: ${PROGRAMS[st.program] || st.program}`}${q ? ` · next: ${q}` : ""}` : q ? `Next: ${q}` : "";
    for (const el of [this.progress, this.progressS]) if (el && el.textContent !== t) el.textContent = t;
    if (!st.pending) { if (this.askBox) this.askBox.hidden = true; if (this.askBoxS) this.askBoxS.hidden = true; }
  }
  onAsk(d) {
    const s = this.scope;
    for (const box of [this.askBox, this.askBoxS]) {
      if (!box) continue;
      box.hidden = false;
      box.innerHTML = "";
      box.append(h("div", { class: "q" }, "It answers ", h("b", { style: { color: ACTION_COLORS[d.action] } }, `a${d.action}`), d.cue != null ? ` to cue ${d.cue}.` : "."),
        h("div", { class: "widget-note" }, d.correct != null ? `The world's rule says a${d.correct}. You are the teacher: reward what you choose.` : "You are the teacher."),
        h("div", { class: "row" },
          h("button", { class: "btn good", onclick: () => { s.send({ cmd: "judge", reward: true }); this.askBox.hidden = true; this.askBoxS.hidden = true; sound.reward(); } }, "Reward it"),
          h("button", { class: "btn bad", onclick: () => { s.send({ cmd: "judge", reward: false }); this.askBox.hidden = true; this.askBoxS.hidden = true; sound.failure(); } }, "No reward")));
    }
  }

  // ---------------------------------------------------------------- replay controls (all instruments)
  buildReplayControls() {
    const s = this.scope, box = this.ctlBox;
    box.innerHTML = "";
    const m = s.manifest || {};
    this.playBtn = h("button", { class: "btn primary", onclick: () => { s.playing = !s.playing; } }, "Play");
    const sp = slider({ name: "Speed", min: -0.5, max: 3, step: 0.01, value: 1, fmt: (v) => `${fmt(Math.pow(10, v), 1)} tu/s`, oninput: (v) => (s.speed = Math.pow(10, v)) });
    const epIn = h("input", { type: "number", min: 0, value: 0, style: { width: "80px" } });
    const go = (k) => { const e = s.episodes.find((x) => x.k === k); if (e) s.seek(e.t0); };
    box.append(h("div", { class: "row" }, this.playBtn,
      h("button", { class: "btn", title: "Previous episode", onclick: () => { const e = s.episode; go(e ? e.k - 1 : 0); } }, "◀ ep"),
      h("button", { class: "btn", title: "Next episode", onclick: () => { const e = s.episode; go(e ? e.k + 1 : 0); } }, "ep ▶"),
      epIn, h("button", { class: "btn", onclick: () => go(+epIn.value) }, "Go")), sp,
      h("dl", { class: "kv" },
        h("dt", {}, "run"), h("dd", { title: m.id }, m.title || s.runId),
        h("dt", {}, "organism"), h("dd", {}, s.meta ? s.meta.label : ""),
        h("dt", {}, "episodes"), h("dd", {}, String(s.episodes.length)),
        h("dt", {}, "organism time"), h("dd", {}, fmtTime(s.tEnd - s.tStart)),
        h("dt", {}, "frames"), h("dd", {}, `${s.nFrames} (every ${m.stride} steps)`),
        h("dt", {}, "status"), h("dd", {}, m.status || "")));
    if (m.tracks && m.tracks.length > 1) {
      const sel = h("select", {}, ...m.tracks.map((t) => h("option", { value: t.k, selected: t.k === s.track }, `${t.k}: ${t.label}`)));
      sel.onchange = () => this.lab.openRun(s.runId, +sel.value);
      box.append(h("h4", {}, "Organisms in this run"), sel);
    }
    this.learnCv = h("canvas", { style: { width: "100%", height: "120px", cursor: "pointer" } });
    this.learnCv.addEventListener("click", (ev) => this.jumpFromCurve(ev, this.learnCv));
    box.append(h("h4", {}, "Learning in this life"), this.learnCv, h("div", { class: "widget-note" }, "green: reward rate of training episodes (window 24) · dots: evaluations (frozen reads) · click to jump"));
    if (m.results) box.append(h("h4", {}, "Results"), h("pre", { class: "file", style: { maxHeight: "220px" } }, JSON.stringify(m.results, null, 1).slice(0, 6000)));
    box.append(h("div", { class: "widget-note" }, "keys: space play/pause · ← → episodes · g steady colours · t connections · o turn"),
      h("button", { class: "btn", onclick: () => this.lab.goLive() }, "Back to the live organism"));
    this.offs.push(s.on("ended", () => { if (this.playBtn) this.playBtn.textContent = "Play"; }));
  }
  drawLearning(cv) {
    const s = this.scope, c = this.curveData;
    if (!c || !cv) return;
    const k1 = s.episodes.length ? s.episodes[s.episodes.length - 1].k : 1;
    curves(cv, [{ pts: c.reward, color: MODCSS.good }, { pts: c.evals.filter((e) => e.k != null).map((e) => [e.k, e.acc]), color: MODCSS.gold, dots: true, width: 0.01 }],
      { yr: [0, 1], xr: [0, k1], cursor: s.episode ? s.episode.k : null });
    if (s.kind === "replay") {
      const done = c.evals.filter((e) => e.k != null && s.episode && e.k <= s.episode.k);
      if (done.length) { const e = done[done.length - 1]; this.lastTest = { acc: e.acc, set: e.which || "?" }; }
    }
  }

  // ---------------------------------------------------------------- per frame
  frame(dt) {
    const s = this.scope;
    if (!s || !s.ready || !s.d) return;
    if (this.o3d.org !== s.org) this.o3d.setOrganism(s.org);
    this.o3d.update(s, dt);
    this.o3d.render();
    const f = s.frame, d = s.d;
    const phase = f.phase || "free";
    this.hudPhase.innerHTML = `<span style="color:${PHASE_COLOR[phase] || "#fff"}">${PHASE_NAMES[phase] || phase}</span>${phase === "learn+" ? "<em>toward</em>" : phase === "learn-" ? "<em>away</em>" : f.mode ? `<em>${f.mode}</em>` : ""}`;
    this.hudClock.textContent = this.simple ? "" : `t = ${fmtTime(f.t)}${s.episode ? ` · episode ${s.episode.k}` : ""}`;
    const big = this.answer.children[1], sm = this.answer.children[2];
    const conf = Math.max(...d.mouth);
    if (d.action < 0) { big.textContent = "—"; big.style.color = "var(--faint)"; big.style.opacity = 0.6; sm.textContent = "silent"; }
    else {
      big.textContent = `a${d.action}`;
      big.style.color = ACTION_COLORS[d.action];
      big.style.opacity = clamp((conf - 0.25) / 0.6, 0.15, 1);
      sm.textContent = `${conf > 0.8 ? "sure" : conf > 0.55 ? "fairly sure" : conf > 0.4 ? "unsure" : "noise, a guess"} (${Math.round(conf * 100)}%)`;
    }
    this.narrT += dt;
    if (this.narrT > 0.2) { this.narrT = 0; this.updateNarration(); this.updateScore(); if (s.kind === "replay" && this.playBtnS) { this.playBtnS.textContent = s.playing ? "Pause" : "Play"; this.drawLearning(this.learnCvS); } }
    if (this.simple) return;                              // the instruments are hidden: do not draw them
    this.chartT += dt;
    if (this.chartT > 0.09) {
      this.chartT = 0;
      this.drawCharts();
      this.updateEpisode();
      this.updateStats();
    }
  }
  updateFeed() {
    const s = this.scope, now = s.frame.t;
    let i = s.lastLE ? s.lastLE(s.episodes, now) : s.episodes.length - 1;
    if (i >= 0 && s.episodes[i].t1 > now) i--;
    const key = `${i}:${s.episodes.length}`;
    if (key === this._feedKey) return;
    this._feedKey = key;
    this.feed.innerHTML = "";
    if (i < 0) this.feed.append(h("div", { class: "score-dim" }, "no episodes yet"));
    for (let j = i; j >= Math.max(0, i - 5); j--) {           // newest first
      const e = s.episodes[j];
      if (!e) continue;
      const gate = e.gate ? Object.keys(e.gate).map((g) => ({ eg_opened: "memory revised", eg_held: "held by the gate", eg_refiled: "collision refiled", eg_refile_none: "refiled nowhere" }[g] || g)).join(", ") : "";
      const ev = e.events || [];
      const extra = [gate, ev.includes("merge") ? "duplicates merged" : "", ev.includes("free") ? "a stale register freed" : ""].filter(Boolean).join(" · ");
      put(this.feed, h("div", { class: `feed-row ${e.reward == null ? "" : e.reward ? "ok" : "no"}`, style: { opacity: 1 - 0.11 * (i - j) } },
        h("span", { class: "mono" }, `ep ${e.k}`), h("span", {}, e.mode || ""),
        e.cue != null ? h("span", {}, `cue ${e.cue}`) : null,
        e.action != null ? h("span", { style: { color: ACTION_COLORS[e.action] } }, `→ a${e.action}`) : null,
        e.reward != null ? h("span", { class: "r" }, e.reward ? "✓" : "✗") : null,
        e.register != null ? h("span", { style: { color: "var(--H)" } }, `r${e.to != null && e.to !== e.register ? `${e.register}→${e.to}` : e.register}`) : null,
        extra ? h("span", { style: { color: "var(--gold)" } }, extra) : null));
    }
  }
  drawCharts() {
    const s = this.scope, f = s.frame, org = s.org;
    this.updateFeed();
    const now = f.t;
    let t0, t1;
    if (s.kind === "replay") { t0 = s.tStart; t1 = s.tEnd; } else { t1 = Math.max(now, s.ring.last); t0 = Math.max(s.ring.first, t1 - 30000); }
    const segs = s.segments, eps = s.episodes;
    timeline(this.tlCanvas, { segments: segs, episodes: eps, t0, t1, playheadT: now, liveEdge: s.kind === "live" });
    const ci = s.lastLE(eps, now);
    const ea = eps[Math.max(0, ci - 2)], eb = eps[Math.min(eps.length - 1, ci + 1)];
    let d0 = ea ? ea.t0 : now - 6000, d1 = eb && Number.isFinite(eb.t1) ? eb.t1 : now + 1000;
    if (s.kind === "live") d1 = Math.max(now, s.ring.last);
    if (d1 - d0 < 2000) d0 = d1 - 2000;
    timeline(this.tlDetail, { segments: segs.slice(Math.max(0, s.lastLE(segs, d0) - 1), s.lastLE(segs, d1) + 1), episodes: eps.slice(Math.max(0, ci - 3), ci + 3), t0: d0, t1: d1, playheadT: now });
    $("#tl-sub", this.el).textContent = s.kind === "replay" ? `the whole run · ${eps.length} lessons · click to seek · below: the lessons around the playhead` : "the last 300 tu · below: the current lessons";
    if (s.kind === "replay" && this.playBtn) { this.playBtn.textContent = s.playing ? "Pause" : "Play"; this.drawLearning(this.learnCv); }
    this.kymo.draw(windowFrames(s, now - this.kymoSpan, now, 900), { gauge: this.o3d.gauge, playheadT: null });
    const ep = s.episode;
    let a = ep ? ep.t0 : now - 3400, b = ep && Number.isFinite(ep.t1) ? ep.t1 : now;
    if (s.kind === "live") b = Math.min(b, now);
    if (b - a < 200) a = b - 200;
    const fr = windowFrames(s, a, b, 500);
    const sg = segs.filter((g) => g.t0 + g.steps >= a && g.t0 <= b);
    race(this.raceCv, fr, org, { winner: s.d.winner, selected: this.lab.selectedRegister, t0: a, t1: s.kind === "replay" ? b : Math.max(b, a + 3400), playheadT: s.kind === "replay" ? now : null, segments: sg });
    mouthChart(this.mouthCv, fr, org, { t0: a, t1: s.kind === "replay" ? b : Math.max(b, a + 3400), correct: ep ? ep.correct : null, playheadT: s.kind === "replay" ? now : null });
  }
}
