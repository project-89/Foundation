import { DarkfieldMazePetri } from "/js/maze_petri.js";
import { Brain3D } from "/shared/js/brain3d.js";

const TOOL_HINTS = {
  move_goal: "Tool: Move Goal · Click dish to place Golden Goal · Scroll: Zoom · Right-Drag: Pan",
  draw_wall: "Tool: Draw Wall · Click & drag inside dish to sketch a custom biofilm maze barrier!",
  erase_wall: "Tool: Erase Wall · Click any biofilm wall to punch a live Tolman shortcut hole!",
  flip_colony: "Tool: Flip Colony · Click a Nutrient or Toxin colony to invert its metabolic polarity",
};

const DISTRACTOR_WAYPOINTS = [
  [-0.25, 0.30],
  [0.32, -0.22],
  [-0.34, -0.26],
  [0.24, 0.36],
];

function normalizeFrame(raw) {
  if (!raw || typeof raw !== "object") return null;
  return {
    organism_id: raw.organism_id || raw.telemetry?.organism_id || "d419_resonant_maze",
    source_mode: raw.source_mode || raw.telemetry?.source_mode || "live",
    nodes: Array.isArray(raw.nodes) ? raw.nodes : [],
    edges: Array.isArray(raw.edges) ? raw.edges : [],
    constellations: raw.constellations || { active_type: "none", node_ids: [], intensity: 0 },
    world: raw.world !== undefined ? raw.world : raw.dish || null,
    telemetry: raw.telemetry || {},
    replay: raw.replay || raw.telemetry?.replay || { active: false, index: 0, total: 0 },
  };
}

class DarkfieldMazeApp {
  constructor(initialFrame = null) {
    this.ws = null;
    this.pendingCmds = [];
    this.latestFrame = null;
    this._pendingRawFrame = null;
    this._lastJson = null;
    this.distractorCursor = 0;
    this.localToggles = { wc_zero: false, elig_zero: false, manifold_mode: "matched", starvation: true };

    this.connPill = document.getElementById("conn-pill");
    this.sourcePill = document.getElementById("source-pill");
    this.manifoldPill = document.getElementById("manifold-pill");
    this.starvePill = document.getElementById("starve-pill");
    this.dishModeBadge = document.getElementById("dish-mode-badge");
    this.constBadge = document.getElementById("constellation-badge");
    this.speedReadout = document.getElementById("speed-readout");
    this.speedInput = document.querySelector('input[data-cmd="set_speed"]');
    this.presetSelect = document.getElementById("preset-select");
    this.scrubInput = document.querySelector('input[data-action="replay-scrub"]');
    this.replayCounter = document.getElementById("replay-counter");
    this.wcBtn = document.querySelector('button[data-cmd="set_wc_ablation"]');
    this.manBtn = document.querySelector('button[data-cmd="set_manifold_mode"]');
    this.eligBtn = document.querySelector('button[data-cmd="set_elig_ablation"]');
    this.starveBtn = document.getElementById("btn-starvation");
    this.hintEl = document.getElementById("microscope-hint");
    this.streamList = document.getElementById("mind-stream-list");
    this.streamSub = document.getElementById("stream-status-sub");
    this._streamState = { step: null, trial: 1, mode: null, goal: null, nutrient: null, toxin: null, starved: false };

    this.petriView = new DarkfieldMazePetri(
      document.getElementById("petri-canvas"),
      (cmdObj) => this.sendCommand(cmdObj),
      document.getElementById("microscope-hud")
    );
    this.brain3d = new Brain3D(document.getElementById("brain-stage"));
    window.__darkfieldMazeApp = this;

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

    const waveBtn = document.getElementById("btn-wave-glow");
    if (waveBtn) {
      waveBtn.addEventListener("click", () => {
        const on = this.petriView.toggleWaveOverlay();
        waveBtn.setAttribute("aria-pressed", String(on));
      });
    }

    if (this.starveBtn) {
      this.starveBtn.addEventListener("click", () => {
        this.localToggles.starvation = !this.localToggles.starvation;
        this.starveBtn.setAttribute("aria-pressed", String(this.localToggles.starvation));
        this.sendCommand({ cmd: "set_starvation_mode", enabled: this.localToggles.starvation });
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
    if (cmd === "pause" || cmd === "resume" || cmd === "toggle_shortcut" || cmd === "new_trial") {
      this.sendCommand({ cmd });
    } else if (cmd === "step") {
      this.sendCommand({ cmd: "step", n: 1 });
    } else if (cmd === "reset") {
      this.localToggles.wc_zero = false;
      this.localToggles.elig_zero = false;
      this.localToggles.manifold_mode = "matched";
      this._syncToggles();
      this._clearStream();
      this.sendCommand({ cmd: "reset" });
    } else if (cmd === "drop_distractor") {
      const pt = DISTRACTOR_WAYPOINTS[this.distractorCursor++ % DISTRACTOR_WAYPOINTS.length];
      this.sendCommand({ cmd: "drop_distractor", x: pt[0], y: pt[1] });
    } else if (cmd === "set_wc_ablation") {
      this.localToggles.wc_zero = !this.localToggles.wc_zero;
      this._syncToggles();
      this.sendCommand({ cmd: "set_wc_ablation", enabled: this.localToggles.wc_zero });
    } else if (cmd === "set_elig_ablation") {
      this.localToggles.elig_zero = !this.localToggles.elig_zero;
      this._syncToggles();
      this.sendCommand({ cmd: "set_elig_ablation", enabled: this.localToggles.elig_zero });
    } else if (cmd === "set_manifold_mode") {
      this.localToggles.manifold_mode = this.localToggles.manifold_mode === "wrong" ? "matched" : "wrong";
      this._syncToggles();
      this.sendCommand({ cmd: "set_manifold_mode", mode: this.localToggles.manifold_mode });
    }
  }

  _syncToggles() {
    if (this.wcBtn) this.wcBtn.setAttribute("aria-pressed", String(Boolean(this.localToggles.wc_zero)));
    if (this.eligBtn) this.eligBtn.setAttribute("aria-pressed", String(Boolean(this.localToggles.elig_zero)));
    if (this.manBtn) this.manBtn.setAttribute("aria-pressed", String(this.localToggles.manifold_mode === "wrong"));
    if (this.starveBtn) this.starveBtn.setAttribute("aria-pressed", String(Boolean(this.localToggles.starvation)));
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
    while (this.streamList.children.length > 24) this.streamList.lastElementChild.remove();
  }

  _clearStream() {
    this._streamState = { step: null, trial: 1, mode: null, goal: null, nutrient: null, toxin: null, starved: false };
    if (this.streamList) this.streamList.textContent = "";
  }

  _updateStream(frame) {
    const tel = frame.telemetry || {};
    const step = Number(tel.step ?? 0);
    const trial = Number(tel.trial_number ?? 1);
    const tVal = Number(tel.t ?? step * 0.1);
    const mode = String(frame.world?.amoeba?.mode || tel.mode || "think");
    const gCap = Number(tel.goal_captures ?? 0);
    const nCap = Number(tel.nutrient_captures ?? 0);
    const tHit = Number(tel.toxin_hits ?? 0);
    const starved = Boolean(tel.starved);
    let st = this._streamState;
    if (st.step !== null && trial > st.trial) {
      // Keep Mind Stream history across trials so Trial 1 vs Trial 2 speedup stays visible!
      this._pushStream(
        `TRIAL #${trial}`,
        "tag-learn",
        `Returned to Start with map KEPT (cut=${Number(tel.bond_cut_l1 ?? 0).toFixed(1)}, grow=${Number(tel.bond_grow_l1 ?? 0).toFixed(1)})`,
        tVal
      );
      st.step = step; st.trial = trial; st.mode = mode; st.goal = gCap; st.nutrient = nCap; st.toxin = tHit; st.starved = starved;
      return;
    }
    if (st.step !== null && step < st.step) {
      this._clearStream();
      st = this._streamState;
    }
    if (st.step === step) return;
    if (this.streamSub) {
      this.streamSub.textContent = starved ? "METABOLIC STARVATION" : mode === "act" ? "ACT · WAVE GLIDE" : "THINK · DIFFRACTING";
    }
    if (st.step === null) {
      this._pushStream("WAVE MAP", "tag-learn", `Pure coherence-physics maze active (preset=${tel.preset || "?"}, seed=${tel.seed ?? "?"})`, tVal);
    } else {
      if (starved && !st.starved) this._pushStream("STARVED", "tag-toxin", `Viability reached 0.00 · dissolving into darkfield dust`, tVal);
      if (gCap > st.goal) {
        const t1 = Number(tel.trial1_capture_step || 0);
        const firstNow = gCap === 1 && trial >= 2 && t1 > 0 && step > 0;
        const speedNote = firstNow
          ? ` · Trial #${trial} solved in ${step}t vs Trial #1 ${t1}t (${(t1 / step).toFixed(2)}× faster!)`
          : (gCap === 1 ? ` · Trial #${trial} solved in ${step} ticks` : "");
        this._pushStream("GOAL ★", "tag-goal", `+0.40 Golden Goal captured! Viability ${Number(tel.viability ?? 0).toFixed(2)}${speedNote}`, tVal);
      }
      if (nCap > st.nutrient) this._pushStream("SPORE +", "tag-nutrient", `+0.28 Nutrient absorbed · recharging metabolic reserve`, tVal);
      if (tHit > st.toxin) this._pushStream("TOXIN −", "tag-toxin", `-0.35 Toxin cavity hit · imprinting local wave absorption`, tVal);
      if (mode !== st.mode && !starved) {
        if (mode === "think") this._pushStream("THINK", "tag-think", `Whiskers mapped barrier (cut=${Number(tel.bond_cut_l1 ?? 0).toFixed(1)}) · relaxing field`, tVal);
        else this._pushStream("ACT", "tag-act", `Field locked (coh=${Number(tel.coherence ?? 0).toFixed(2)}) · gliding around corner`, tVal);
      }
    }
    st.step = step; st.trial = trial; st.mode = mode; st.goal = gCap; st.nutrient = nCap; st.toxin = tHit; st.starved = starved;
  }

  sendCommand(obj) {
    const tVal = Number(this.latestFrame?.telemetry?.t ?? 0);
    if (obj?.cmd === "add_wall") this._pushStream("WALL +", "tag-cmd", `Sketched biofilm wall (${obj.x1},${obj.y1})→(${obj.x2},${obj.y2})`, tVal);
    if (obj?.cmd === "erase_wall") this._pushStream("SHORTCUT", "tag-cmd", `Punched Tolman gap at (${obj.x}, ${obj.y})`, tVal);
    if (obj?.cmd === "set_preset") this._pushStream("MAZE", "tag-cmd", `Switched maze preset → ${obj.preset}`, tVal);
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

  _applyFrame(raw) {
    const frame = normalizeFrame(raw);
    if (!frame) return;
    this.latestFrame = frame;
    const tel = frame.telemetry || {};
    const iv = tel.interventions || {};

    if (typeof iv.wc_zero === "boolean") this.localToggles.wc_zero = iv.wc_zero;
    if (typeof iv.elig_zero === "boolean") this.localToggles.elig_zero = iv.elig_zero;
    if (typeof iv.manifold_mode === "string") this.localToggles.manifold_mode = iv.manifold_mode;
    if (typeof tel.starvation_enabled === "boolean") this.localToggles.starvation = tel.starvation_enabled;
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
      this.sourcePill.textContent = `${isRep ? "REPLAY" : "LIVE"} · ${frame.organism_id}`;
      this.sourcePill.classList.toggle("replay-active", isRep);
    }
    if (this.manifoldPill) {
      const isWrong = (iv.manifold_mode || frame.world?.manifold_mode) === "wrong";
      this.manifoldPill.textContent = isWrong ? "MANIFOLD MISMATCH" : "WAVE · ZERO A*";
      this.manifoldPill.classList.toggle("wrong", isWrong);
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
    setTxt("hud-captures", `${Number(tel.goal_captures ?? 0) + Number(tel.nutrient_captures ?? 0)} / ${Number(tel.toxin_hits ?? 0)}`);
    setTxt("hud-node-count", String(frame.nodes.length));
    setTxt("hud-edge-count", String(frame.edges.length));
    const trialNum = Number(tel.trial_number ?? 1);
    const tCap = tel.trial_first_capture_step;
    const t1Cap = tel.trial1_capture_step;
    let trialTxt = `#${trialNum}`;
    if (tCap != null && t1Cap != null && trialNum >= 2) trialTxt = `#${trialNum} (${tCap}t vs ${t1Cap}t)`;
    else if (tCap != null) trialTxt = `#${trialNum} (${tCap}t)`;
    else if (t1Cap != null && trialNum >= 2) trialTxt = `#${trialNum} (T1:${t1Cap}t)`;
    setTxt("tel-trial", trialTxt);
    setTxt("tel-step", String(tel.step ?? 0));
    setTxt("tel-preset", String(tel.preset ?? "u_cup"));
    setTxt("tel-coh", Number(tel.coherence ?? 0).toFixed(3));
    setTxt("tel-ta", `${Number(tel.think_ticks ?? 0)}/${Number(tel.act_ticks ?? 0)}`);
    setTxt("tel-wc", Number(tel.wc_norm ?? 0).toFixed(3));
    setTxt("tel-bonds", `${Number(tel.bond_cut_l1 ?? 0).toFixed(0)} / ${Number(tel.bond_grow_l1 ?? 0).toFixed(0)}`);
    setTxt("tel-lyap", String(tel.lyapunov_violations ?? 0));
    setTxt("tel-ep", tel.ep_invariant_ok === false ? "ERR" : "OK");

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
  new DarkfieldMazeApp(initial);
}
await boot();
