import { DarkfieldSlamPetri } from "/js/slam_petri.js";
import { Brain3D } from "/shared/js/brain3d.js";

const TOOL_HINTS = {
  move_goal: "Tool: Move Goal · Click dish to place Golden Goal · Scroll: Zoom · Right-Drag: Pan",
  draw_wall: "Tool: Draw Wall · Click & drag inside dish to sketch a custom biofilm maze barrier!",
  erase_wall: "Tool: Erase Wall · Click any biofilm wall to punch a live Tolman shortcut hole!",
  flip_colony: "Tool: Flip Colony · Click a Nutrient or Toxin colony to invert its metabolic polarity",
};

function fmtSigned(v, digits = 3) {
  const n = Number(v || 0);
  return `${n >= 0 ? "+" : ""}${n.toFixed(digits)}`;
}

function normalizeFrame(raw) {
  if (!raw || typeof raw !== "object") return null;
  return {
    organism_id: raw.organism_id || raw.telemetry?.organism_id || "d420_egocentric_bells_maze",
    source_mode: raw.source_mode || raw.telemetry?.source_mode || "live",
    nodes: Array.isArray(raw.nodes) ? raw.nodes : [],
    edges: Array.isArray(raw.edges) ? raw.edges : [],
    constellations: raw.constellations || { active_type: "none", node_ids: [], intensity: 0 },
    world: raw.world !== undefined ? raw.world : raw.dish || null,
    telemetry: raw.telemetry || {},
    replay: raw.replay || raw.telemetry?.replay || { active: false, index: 0, total: 0 },
  };
}

class DarkfieldSlamApp {
  constructor(initialFrame = null) {
    this.ws = null;
    this.pendingCmds = [];
    this.latestFrame = null;
    this._pendingRawFrame = null;
    this._lastJson = null;
    this.localToggles = {
      landmark_slam: true,
      ep_enabled: true,
      bells_ablation: false,
      single_sheet: false,
      starvation: true,
      auto_respawn: true,
    };

    this.connPill = document.getElementById("conn-pill");
    this.sourcePill = document.getElementById("source-pill");
    this.sheetPill = document.getElementById("sheet-pill");
    this.slamPill = document.getElementById("slam-pill");
    this.starvePill = document.getElementById("starve-pill");
    this.dishModeBadge = document.getElementById("dish-mode-badge");
    this.constBadge = document.getElementById("constellation-badge");
    this.speedReadout = document.getElementById("speed-readout");
    this.speedInput = document.querySelector('input[data-cmd="set_speed"]');
    this.presetSelect = document.getElementById("preset-select");
    this.scrubInput = document.querySelector('input[data-action="replay-scrub"]');
    this.replayCounter = document.getElementById("replay-counter");
    this.slamBtn = document.querySelector('button[data-cmd="set_landmark_slam"]');
    this.epBtn = document.querySelector('button[data-cmd="set_ep_enabled"]');
    this.bellsBtn = document.querySelector('button[data-cmd="set_bells_ablation"]');
    this.singleBtn = document.querySelector('button[data-cmd="set_single_sheet"]');
    this.starveBtn = document.getElementById("btn-starvation");
    this.respawnBtn = document.getElementById("btn-auto-respawn");
    this.headBtn = document.getElementById("btn-head-map");
    this.headLegend = document.getElementById("head-legend");
    this.hintEl = document.getElementById("microscope-hint");
    this.streamList = document.getElementById("mind-stream-list");
    this.streamSub = document.getElementById("stream-status-sub");
    this._streamState = {
      step: null, life: 1, sheet: 0, mode: null, goal: null, nutrient: null, toxin: null, starved: false, epUpd: 0,
    };

    this.petriView = new DarkfieldSlamPetri(
      document.getElementById("petri-canvas"),
      (cmdObj) => this.sendCommand(cmdObj),
      document.getElementById("microscope-hud")
    );
    this.brain3d = new Brain3D(document.getElementById("brain-stage"));
    window.__darkfieldSlamApp = this;

    this._bindControls();
    if (initialFrame) this._applyFrame(initialFrame);
    this._connectWebSocket();
    this._startLoop();
  }

  _bindControls() {
    document.querySelectorAll("button[data-cmd]").forEach((btn) => {
      btn.addEventListener("click", () => this._handleCmd(btn.getAttribute("data-cmd")));
    });

    document.querySelectorAll("button[data-tool]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const mode = btn.getAttribute("data-tool");
        document.querySelectorAll("button[data-tool]").forEach((b) => b.classList.toggle("active", b === btn));
        this.petriView.setToolMode(mode);
        if (this.hintEl && TOOL_HINTS[mode]) this.hintEl.textContent = TOOL_HINTS[mode];
      });
    });

    if (this.presetSelect) {
      this.presetSelect.addEventListener("change", () => {
        const preset = String(this.presetSelect.value);
        this._clearStream();
        this.sendCommand({ cmd: "set_preset", preset });
      });
    }

    if (this.headBtn) {
      this.headBtn.addEventListener("click", () => {
        const on = this.petriView.toggleHeadMap();
        this.headBtn.setAttribute("aria-pressed", String(on));
        if (this.headLegend) this.headLegend.hidden = !on;
      });
    }

    if (this.starveBtn) {
      this.starveBtn.addEventListener("click", () => {
        this.localToggles.starvation = !this.localToggles.starvation;
        this.starveBtn.setAttribute("aria-pressed", String(this.localToggles.starvation));
        this.sendCommand({ cmd: "set_starvation_mode", enabled: this.localToggles.starvation });
      });
    }

    if (this.respawnBtn) {
      this.respawnBtn.addEventListener("click", () => {
        this.localToggles.auto_respawn = !this.localToggles.auto_respawn;
        this.respawnBtn.setAttribute("aria-pressed", String(this.localToggles.auto_respawn));
        this.sendCommand({ cmd: "set_auto_respawn", enabled: this.localToggles.auto_respawn });
      });
    }

    if (this.speedInput) {
      const onSp = () => {
        const sp = Math.max(0.25, Math.min(6.0, Number(this.speedInput.value || 1.0)));
        if (this.speedReadout) this.speedReadout.textContent = `${sp.toFixed(2)}x`;
        this.sendCommand({ cmd: "set_speed", speed: sp });
      };
      this.speedInput.addEventListener("input", onSp);
      this.speedInput.addEventListener("change", onSp);
    }

    const fileInput = document.querySelector('input[data-action="load-replay"]');
    if (fileInput) {
      fileInput.addEventListener("change", async () => {
        const f = fileInput.files && fileInput.files[0];
        if (!f) return;
        const text = await f.text();
        await this._loadReplay({ jsonl_text: text, label: f.name });
        fileInput.value = "";
      });
    }
    if (this.scrubInput) {
      const onSc = () => {
        if (this.latestFrame?.source_mode !== "replay") return;
        this.sendCommand({ cmd: "scrub", index: Math.max(0, parseInt(this.scrubInput.value || "0", 10)) });
      };
      this.scrubInput.addEventListener("input", onSc);
      this.scrubInput.addEventListener("change", onSc);
    }
    const exitBtn = document.querySelector('button[data-action="exit-replay"]');
    if (exitBtn) exitBtn.addEventListener("click", () => this.sendCommand({ cmd: "exit_replay" }));

    const followBtn = document.getElementById("btn-follow-zoom");
    if (followBtn) {
      followBtn.addEventListener("click", () => {
        const active = this.petriView.toggleFollowAmoeba();
        followBtn.setAttribute("aria-pressed", String(active));
        followBtn.textContent = active ? "Following 3.2x" : "Zoom Amoeba";
      });
    }
    const resetCamBtn = document.getElementById("btn-reset-cam");
    if (resetCamBtn) {
      resetCamBtn.addEventListener("click", () => {
        this.petriView.resetCamera();
        if (followBtn) {
          followBtn.setAttribute("aria-pressed", "false");
          followBtn.textContent = "Zoom Amoeba";
        }
      });
    }
  }

  async _loadReplay(body) {
    try {
      const resp = await fetch("/api/replay/load", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body),
      });
      if (resp.ok) {
        const s = await fetch("/api/snapshot");
        if (s.ok) {
          this._lastJson = null;
          this._applyFrame(await s.json());
        }
      }
    } catch (_) {}
  }

  _handleCmd(cmd) {
    if (cmd === "pause" || cmd === "resume" || cmd === "toggle_shortcut" || cmd === "new_trial" || cmd === "switch_room") {
      this.sendCommand({ cmd });
    } else if (cmd === "new_maze") {
      this._clearStream();
      this.sendCommand({ cmd: "new_maze" });
    } else if (cmd === "step") {
      this.sendCommand({ cmd: "step", n: 1 });
    } else if (cmd === "reset") {
      this.localToggles.landmark_slam = true;
      this.localToggles.ep_enabled = true;
      this.localToggles.bells_ablation = false;
      this.localToggles.single_sheet = false;
      this._syncToggles();
      this._clearStream();
      this.sendCommand({ cmd: "reset" });
    } else if (cmd === "set_landmark_slam") {
      this.localToggles.landmark_slam = !this.localToggles.landmark_slam;
      this._syncToggles();
      this.sendCommand({ cmd: "set_landmark_slam", enabled: this.localToggles.landmark_slam });
    } else if (cmd === "set_ep_enabled") {
      this.localToggles.ep_enabled = !this.localToggles.ep_enabled;
      this._syncToggles();
      this.sendCommand({ cmd: "set_ep_enabled", enabled: this.localToggles.ep_enabled });
    } else if (cmd === "set_bells_ablation") {
      this.localToggles.bells_ablation = !this.localToggles.bells_ablation;
      this._syncToggles();
      this.sendCommand({ cmd: "set_bells_ablation", enabled: this.localToggles.bells_ablation });
    } else if (cmd === "set_single_sheet") {
      this.localToggles.single_sheet = !this.localToggles.single_sheet;
      this._syncToggles();
      this.sendCommand({ cmd: "set_single_sheet", enabled: this.localToggles.single_sheet });
    }
  }

  _syncToggles() {
    if (this.slamBtn) this.slamBtn.setAttribute("aria-pressed", String(Boolean(this.localToggles.landmark_slam)));
    if (this.epBtn) this.epBtn.setAttribute("aria-pressed", String(Boolean(this.localToggles.ep_enabled)));
    if (this.bellsBtn) this.bellsBtn.setAttribute("aria-pressed", String(Boolean(this.localToggles.bells_ablation)));
    if (this.singleBtn) this.singleBtn.setAttribute("aria-pressed", String(Boolean(this.localToggles.single_sheet)));
    if (this.starveBtn) this.starveBtn.setAttribute("aria-pressed", String(Boolean(this.localToggles.starvation)));
    if (this.respawnBtn) this.respawnBtn.setAttribute("aria-pressed", String(Boolean(this.localToggles.auto_respawn)));
  }

  _pushStream(tag, cls, msg, tVal) {
    if (!this.streamList) return;
    const row = document.createElement("div");
    row.className = "stream-row";
    const tSpan = document.createElement("span");
    tSpan.className = "stream-time";
    tSpan.textContent = `[t=${Number(tVal || 0).toFixed(1)}]`;
    const tagSpan = document.createElement("span");
    tagSpan.className = `stream-tag ${cls}`;
    tagSpan.textContent = tag;
    const msgSpan = document.createElement("span");
    msgSpan.textContent = msg;
    row.append(tSpan, tagSpan, msgSpan);
    this.streamList.prepend(row);
    while (this.streamList.children.length > 26) this.streamList.lastElementChild.remove();
  }

  _clearStream() {
    this._streamState = {
      step: null, life: 1, sheet: 0, mode: null, goal: null, nutrient: null, toxin: null, starved: false, epUpd: 0,
    };
    if (this.streamList) this.streamList.textContent = "";
  }

  _updateStream(frame) {
    const tel = frame.telemetry || {};
    const step = Number(tel.step ?? 0);
    const life = Number(tel.life_number ?? 1);
    const sheet = Number(tel.active_sheet ?? 0);
    const tVal = Number(tel.t ?? step * 0.05);
    const mode = String(frame.world?.amoeba?.mode || tel.mode || "think");
    const gCap = Number(tel.goal_captures ?? 0);
    const nCap = Number(tel.nutrient_captures ?? 0);
    const tHit = Number(tel.toxin_hits ?? 0);
    const starved = Boolean(tel.starved);
    const epUpd = Number(tel.ep_updates_count ?? 0);
    let st = this._streamState;

    if (st.step !== null && step < st.step) {
      this._clearStream();
      st = this._streamState;
    }
    if (st.step === step && st.life === life && st.sheet === sheet) return;

    if (this.streamSub) {
      this.streamSub.textContent = starved
        ? "STARVED · AUTO-RESPAWN"
        : mode === "act"
        ? `SHEET ${sheet === 1 ? "B" : "A"} · ACT GLIDE`
        : `SHEET ${sheet === 1 ? "B" : "A"} · DIFFRACTING`;
    }

    if (st.step === null) {
      this._pushStream(
        "ZERO-GPS",
        "tag-learn",
        `Blank-slate Stage 5A SLAM & Phase Bells active (preset=${tel.preset || "?"}, seed=${tel.seed ?? "?"})`,
        tVal
      );
    } else {
      if (life > st.life) {
        const lv = tel.learned_valences || {};
        this._pushStream(
          `LIFE #${life}`,
          "tag-learn",
          `Respawned at Start KEEPING Atlas, SLAM & EP memory (G=${fmtSigned(lv.goal, 2)}, N=${fmtSigned(lv.nutrient, 2)}, T=${fmtSigned(lv.toxin, 2)})`,
          tVal
        );
      }
      if (sheet !== st.sheet) {
        const sc = sheet === 1 ? "SHEET B" : "SHEET A";
        this._pushStream(
          sc,
          "tag-sheet",
          `Bells + Hermitian adjoint switched active Atlas -> ${sc} (switches=${tel.sheet_switches ?? 0}, zero room ID!)`,
          tVal
        );
      }
      if (starved && !st.starved) {
        this._pushStream("STARVED", "tag-toxin", `Viability hit 0.00 · dissolving (memory preserved on respawn)`, tVal);
      }
      if (gCap > st.goal) {
        const l1 = Number(tel.life1_capture_step || 0);
        const lc = Number(tel.life_first_capture_step || 0);
        const speedNote = life >= 2 && l1 > 0 && lc > 0
          ? ` · Life #${life} ${lc}t vs Life #1 ${l1}t (${(l1 / lc).toFixed(2)}×)`
          : lc > 0 ? ` · Life #${life} in ${lc}t` : "";
        this._pushStream("GOAL ★", "tag-goal", `+0.60 Golden Goal captured! Viability ${Number(tel.viability ?? 0).toFixed(2)}${speedNote}`, tVal);
      }
      if (nCap > st.nutrient) {
        this._pushStream("SPORE +", "tag-nutrient", `+0.34 Nutrient absorbed · ±β EP reinforcing positive bank`, tVal);
      }
      if (tHit > st.toxin) {
        this._pushStream("TOXIN −", "tag-toxin", `-0.32 Toxin shock · ±β EP imprinting negative absorption sink`, tVal);
      }
      if (epUpd > st.epUpd && gCap === st.goal && nCap === st.nutrient && tHit === st.toxin) {
        this._pushStream("±β EP", "tag-learn", `Hermitian body_C updated from metabolic consequence (#${epUpd})`, tVal);
      }
    }
    st.step = step; st.life = life; st.sheet = sheet; st.mode = mode;
    st.goal = gCap; st.nutrient = nCap; st.toxin = tHit; st.starved = starved; st.epUpd = epUpd;
  }

  sendCommand(obj) {
    const tVal = Number(this.latestFrame?.telemetry?.t ?? 0);
    if (obj?.cmd === "add_wall") this._pushStream("WALL +", "tag-cmd", `Sketched biofilm wall (${obj.x1},${obj.y1})→(${obj.x2},${obj.y2})`, tVal);
    if (obj?.cmd === "erase_wall") this._pushStream("SHORTCUT", "tag-cmd", `Punched Tolman gap at (${obj.x}, ${obj.y})`, tVal);
    if (obj?.cmd === "set_preset") this._pushStream("MAZE", "tag-cmd", `Switched maze preset → ${obj.preset}`, tVal);
    if (obj?.cmd === "new_maze") this._pushStream("NEW MAZE", "tag-cmd", `Generated fresh seeded complex labyrinth`, tVal);
    if (obj?.cmd === "switch_room") this._pushStream("ROOM A↔B", "tag-sheet", `Teleported across Room A↔B keeping Atlas & Bells intact`, tVal);
    if (obj?.cmd === "toggle_shortcut") this._pushStream("GATE", "tag-cmd", `Toggled Tolman shortcut gate`, tVal);
    const raw = JSON.stringify(obj);
    if (this.ws && this.ws.readyState === WebSocket.OPEN) this.ws.send(raw);
    else this.pendingCmds.push(raw);
  }

  _connectWebSocket() {
    const proto = window.location.protocol === "https:" ? "wss:" : "ws:";
    const ws = new WebSocket(`${proto}//${window.location.host}/ws`);
    this.ws = ws;
    ws.onopen = () => {
      if (this.connPill) { this.connPill.textContent = "STREAMING"; this.connPill.classList.add("connected"); }
      while (this.pendingCmds.length > 0 && ws.readyState === WebSocket.OPEN) ws.send(this.pendingCmds.shift());
    };
    ws.onmessage = (evt) => {
      try {
        const msg = JSON.parse(evt.data);
        if (msg?.type === "snapshot") {
          if (this.latestFrame?.telemetry?.paused && evt.data === this._lastJson) return;
          this._lastJson = evt.data;
          this._pendingRawFrame = msg;
        }
      } catch (_) {}
    };
    ws.onclose = () => {
      if (this.connPill) { this.connPill.textContent = "RECONNECTING"; this.connPill.classList.remove("connected"); }
      window.setTimeout(() => this._connectWebSocket(), 400);
    };
  }

  _updateBellsAndValences(frame) {
    const tel = frame.telemetry || {};
    const bs = tel.bells_summary || frame.world?.bells_summary;
    if (bs && Array.isArray(bs.bands)) {
      for (let b = 0; b < 6; b++) {
        const info = bs.bands[b] || {};
        const fillEl = document.getElementById(`bell-fill-${b}`);
        const cohEl = document.getElementById(`bell-coh-${b}`);
        const pctE = Math.round(Math.max(0, Math.min(1, Number(info.still_energy || 0))) * 100);
        const pctC = Math.round(Math.max(0, Math.min(1, Number(info.phase_coherence || 0))) * 88);
        if (fillEl) fillEl.style.height = `${pctE}%`;
        if (cohEl) {
          cohEl.style.bottom = `${pctC}%`;
          cohEl.style.opacity = pctE > 2 ? "0.95" : "0.18";
        }
      }
      const depEl = document.getElementById("hud-dep-res");
      if (depEl) depEl.textContent = Number(bs.dep_res_mean ?? 1.0).toFixed(2);
      const wcEl = document.getElementById("hud-wc-norm");
      if (wcEl) wcEl.textContent = Number(bs.wc_norm ?? 0.0).toFixed(2);

      const gains = Array.isArray(bs.context_gains) ? bs.context_gains : [1.0, 1.0];
      const gAEl = document.getElementById("hud-gain-a");
      const gBEl = document.getElementById("hud-gain-b");
      if (gAEl) gAEl.textContent = Number(gains[0] ?? 1.0).toFixed(2);
      if (gBEl) gBEl.textContent = Number(gains[1] ?? 1.0).toFixed(2);

      const activeS = Number(bs.active_sheet ?? tel.active_sheet ?? 0);
      const chipA = document.getElementById("gain-chip-a");
      const chipB = document.getElementById("gain-chip-b");
      if (chipA) chipA.classList.toggle("active", activeS === 0);
      if (chipB) {
        chipB.classList.toggle("active", activeS === 1);
        chipB.classList.toggle("sheet-b", activeS === 1);
      }
    }

    const lv = tel.learned_valences || {};
    const setVal = (id, v) => {
      const el = document.getElementById(id);
      if (el) el.textContent = fmtSigned(v, 3);
    };
    setVal("val-goal", lv.goal);
    setVal("val-nut", lv.nutrient);
    setVal("val-tox", lv.toxin);
  }

  _applyFrame(raw) {
    const frame = normalizeFrame(raw);
    if (!frame) return;
    this.latestFrame = frame;
    const tel = frame.telemetry || {};
    const iv = tel.interventions || {};

    if (typeof iv.landmark_slam === "boolean") this.localToggles.landmark_slam = iv.landmark_slam;
    if (typeof iv.ep_enabled === "boolean") this.localToggles.ep_enabled = iv.ep_enabled;
    if (typeof iv.bells_ablation === "boolean") this.localToggles.bells_ablation = iv.bells_ablation;
    if (typeof iv.single_sheet === "boolean") this.localToggles.single_sheet = iv.single_sheet;
    if (typeof tel.starvation_enabled === "boolean") this.localToggles.starvation = tel.starvation_enabled;
    if (typeof tel.auto_respawn_keep_memory === "boolean") this.localToggles.auto_respawn = tel.auto_respawn_keep_memory;
    this._syncToggles();

    if (this.presetSelect && tel.preset && this.presetSelect.value !== tel.preset && document.activeElement !== this.presetSelect) {
      this.presetSelect.value = tel.preset;
    }
    if (this.connPill) {
      if (tel.paused) {
        this.connPill.textContent = "PAUSED";
        this.connPill.classList.add("paused"); this.connPill.classList.remove("connected");
      } else if (this.ws && this.ws.readyState === WebSocket.OPEN) {
        this.connPill.textContent = "STREAMING";
        this.connPill.classList.add("connected"); this.connPill.classList.remove("paused");
      }
    }
    if (this.sourcePill) {
      const isRep = frame.source_mode === "replay";
      this.sourcePill.textContent = isRep ? "REPLAY · d420" : "LIVE · d420";
      this.sourcePill.classList.toggle("replay-active", isRep);
    }
    if (this.sheetPill) {
      const sh = Number(tel.active_sheet ?? 0);
      this.sheetPill.textContent = sh === 1 ? "SHEET B" : "SHEET A";
      this.sheetPill.classList.toggle("sheet-b", sh === 1);
    }
    if (this.slamPill) {
      const slamOn = this.localToggles.landmark_slam;
      this.slamPill.textContent = slamOn ? "ZERO-GPS · SLAM ON" : "DEAD RECKON (DRIFT)";
      this.slamPill.classList.toggle("drifting", !slamOn);
    }
    if (this.starvePill) this.starvePill.hidden = !Boolean(tel.starved);
    if (this.dishModeBadge) {
      const m = String(frame.world?.amoeba?.mode || tel.mode);
      this.dishModeBadge.textContent = m === "starved" ? "STARVED" : m === "act" ? "ACT / GLIDE" : "THINK / DIFFRACT";
    }
    if (this.constBadge) {
      this.constBadge.textContent = `CONSTELLATION: ${String(frame.constellations?.active_type || "none").toUpperCase()}`;
    }

    const setTxt = (id, txt) => { const el = document.getElementById(id); if (el && el.textContent !== txt) el.textContent = txt; };
    setTxt("hud-viability", Number(tel.viability ?? 1.0).toFixed(2));
    setTxt("hud-captures", `${Number(tel.goal_captures ?? 0) + Number(tel.nutrient_captures ?? 0)}/${Number(tel.toxin_hits ?? 0)}`);
    setTxt("hud-node-count", String(frame.nodes.length));
    setTxt("hud-edge-count", String(frame.edges.length));

    const lifeNum = Number(tel.life_number ?? 1);
    const lCap = tel.life_first_capture_step;
    const l1Cap = tel.life1_capture_step;
    let lifeTxt = `#${lifeNum}`;
    if (lCap != null && l1Cap != null && lifeNum >= 2) lifeTxt = `#${lifeNum} (${lCap}t vs ${l1Cap}t)`;
    else if (lCap != null) lifeTxt = `#${lifeNum} (${lCap}t)`;
    else if (l1Cap != null && lifeNum >= 2) lifeTxt = `#${lifeNum} (L1:${l1Cap}t)`;
    setTxt("tel-life", lifeTxt);
    setTxt("tel-step", String(tel.step ?? 0));
    setTxt("tel-sheet", `${Number(tel.active_sheet ?? 0) === 1 ? "B" : "A"} (sw ${Number(tel.sheet_switches ?? 0)})`);
    setTxt("tel-slam-err", Number(tel.slam_pose_err ?? 0).toFixed(3));
    setTxt("tel-coh", Number(tel.coherence ?? 0).toFixed(3));
    setTxt("tel-ta", `${Number(tel.think_ticks ?? 0)}/${Number(tel.act_ticks ?? 0)}`);
    setTxt("tel-bonds", `${Number(tel.bond_cut_l1 ?? 0).toFixed(0)}/${Number(tel.bond_grow_l1 ?? 0).toFixed(0)}`);
    setTxt("tel-inv", `${Number(tel.wall_crossings ?? 0)}/${Number(tel.lyapunov_violations ?? 0)}`);
    setTxt("tel-ep", tel.ep_invariant_ok === false ? "ERR" : "OK");

    this._updateBellsAndValences(frame);

    const rep = frame.replay || {};
    if (this.scrubInput && this.replayCounter) {
      if (rep.active && Number(rep.total) > 0) {
        this.scrubInput.disabled = false;
        this.scrubInput.max = String(Math.max(0, Number(rep.total) - 1));
        if (document.activeElement !== this.scrubInput) this.scrubInput.value = String(rep.index || 0);
        this.replayCounter.textContent = `${Number(rep.index || 0) + 1}/${rep.total}`;
      } else {
        this.scrubInput.disabled = true;
        this.replayCounter.textContent = "LIVE";
      }
    }

    this.petriView.setFrame(frame);
    this.brain3d.setFrame(frame);
    this._updateStream(frame);
  }

  _startLoop() {
    const tick = () => {
      if (this._pendingRawFrame !== null) {
        const raw = this._pendingRawFrame;
        this._pendingRawFrame = null;
        this._applyFrame(raw);
      }
      this.petriView.render();
      this.brain3d.render();
      window.requestAnimationFrame(tick);
    };
    window.requestAnimationFrame(tick);
  }
}

async function boot() {
  const initial = await fetch("/api/snapshot").then((r) => (r.ok ? r.json() : null)).catch(() => null);
  new DarkfieldSlamApp(initial);
}
await boot();
