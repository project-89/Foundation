import { DarkfieldRatPetri } from "/petri.js";
import { Brain3D } from "/shared/js/brain3d.js";

const TOOL_HINTS = {
  move_goal: "Tool: Move Goal · Click dish to relocate Golden Goal · Scroll: Zoom · Right-Drag: Pan",
  place_nutrient: "Tool: + Nutrient · Click inside dish to seed a Green Nutrient spore colony",
  place_toxin: "Tool: + Toxin · Click inside dish to place a Red Toxin hazard pocket",
  draw_wall: "Tool: Draw Wall · Click & drag inside dish to sketch a biofilm maze wall (64-wall cap)",
  erase_wall: "Tool: Erase Wall · Click any maze wall to punch a live Tolman shortcut gap",
  flip_colony: "Tool: Flip Orb · Click a Nutrient or Toxin orb to invert its metabolic polarity",
};

function fmtSigned(v, digits = 3) {
  const n = Number(v || 0);
  return `${n >= 0 ? "+" : ""}${n.toFixed(digits)}`;
}

function fmtBytes(n) {
  const b = Number(n || 0);
  if (b <= 0) return "—";
  if (b >= 1024) return `${(b / 1024).toFixed(1)} KB`;
  return `${b} B`;
}

function normalizeFrame(raw) {
  if (!raw || typeof raw !== "object") return null;
  return {
    organism_id: raw.organism_id || raw.telemetry?.organism_id || "d421_complete_rat_maze_organism",
    source_mode: raw.source_mode || raw.telemetry?.source_mode || "live",
    nodes: Array.isArray(raw.nodes) ? raw.nodes : [],
    edges: Array.isArray(raw.edges) ? raw.edges : [],
    constellations: raw.constellations || { active_type: "none", node_ids: [], intensity: 0 },
    world: raw.world !== undefined ? raw.world : raw.dish || null,
    telemetry: raw.telemetry || {},
    replay: raw.replay || raw.telemetry?.replay || { active: false, index: 0, total: 0 },
  };
}

function drawChiralWheel(canvas, chiral) {
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  if (!ctx) return;
  const w = canvas.width, h = canvas.height;
  const cx = w * 0.5, cy = h * 0.5, rRing = Math.min(w, h) * 0.36;
  ctx.clearRect(0, 0, w, h);

  const enabled = chiral?.enabled !== false;
  const iCur = Number(chiral?.i_chiral ?? 0);
  const phases = Array.isArray(chiral?.phases) && chiral.phases.length === 8
    ? chiral.phases
    : [0, 0.78, 1.57, 2.35, 3.14, 3.92, 4.71, 5.50];
  const amps = Array.isArray(chiral?.amps) && chiral.amps.length === 8
    ? chiral.amps
    : [1, 1, 1, 1, 1, 1, 1, 1];

  // Outer track ring
  ctx.beginPath();
  ctx.arc(cx, cy, rRing, 0, Math.PI * 2);
  ctx.strokeStyle = enabled ? "rgba(72, 229, 255, 0.32)" : "rgba(255, 77, 125, 0.32)";
  ctx.lineWidth = 1.4;
  ctx.stroke();

  // Chiral circulation arc arrows around the 8 nodes
  if (enabled && iCur > 0.05) {
    ctx.beginPath();
    const rot = phases[0] || 0;
    ctx.arc(cx, cy, rRing * 0.55, rot, rot + Math.PI * 1.35);
    ctx.strokeStyle = "rgba(52, 245, 168, 0.75)";
    ctx.lineWidth = 1.5;
    ctx.stroke();
  }

  for (let k = 0; k < 8; k++) {
    const slotAng = (k / 8) * Math.PI * 2 - Math.PI * 0.5;
    const nx = cx + Math.cos(slotAng) * rRing;
    const ny = cy + Math.sin(slotAng) * rRing;
    const ph = Number(phases[k] || 0);
    const amp = Math.min(1.5, Math.max(0.2, Number(amps[k] || 1.0)));

    // Color by complex oscillator phase
    const hue = (((ph / (Math.PI * 2)) * 360) % 360 + 360) % 360;
    ctx.beginPath();
    ctx.arc(nx, ny, 2.3 + 0.9 * Math.min(1.0, amp), 0, Math.PI * 2);
    ctx.fillStyle = enabled ? `hsl(${hue.toFixed(0)}, 92%, 66%)` : "#ff4d7d";
    ctx.fill();

    // Small internal phase tick
    ctx.beginPath();
    ctx.moveTo(nx, ny);
    ctx.lineTo(nx + Math.cos(ph) * 3.8, ny + Math.sin(ph) * 3.8);
    ctx.strokeStyle = "rgba(255,255,255,0.75)";
    ctx.lineWidth = 0.8;
    ctx.stroke();
  }
}

class DarkfieldRatMazeApp {
  constructor(initialFrame = null) {
    this.ws = null;
    this.pendingCmds = [];
    this.latestFrame = null;
    this._pendingRawFrame = null;
    this._lastJson = null;
    this.localToggles = {
      surprise_gate: true,
      snr_curiosity: true,
      w_seq: true,
      chiral_pacemaker: true,
      capital_budget: true,
      ep_enabled: true,
      starvation: true,
      auto_respawn: true,
    };

    this.connPill = document.getElementById("conn-pill");
    this.sourcePill = document.getElementById("source-pill");
    this.mazePill = document.getElementById("maze-pill");
    this.slamPill = document.getElementById("slam-pill");
    this.bytesPill = document.getElementById("bytes-pill");
    this.starvePill = document.getElementById("starve-pill");
    this.dishModeBadge = document.getElementById("dish-mode-badge");
    this.constBadge = document.getElementById("constellation-badge");
    this.speedReadout = document.getElementById("speed-readout");
    this.speedInput = document.querySelector('input[data-cmd="set_speed"]');
    this.presetSelect = document.getElementById("preset-select");
    this.scrubInput = document.querySelector('input[data-action="replay-scrub"]');
    this.replayCounter = document.getElementById("replay-counter");

    this.surpBtn = document.querySelector('button[data-cmd="set_surprise_gate"]');
    this.snrBtn = document.querySelector('button[data-cmd="set_snr_curiosity"]');
    this.wseqBtn = document.querySelector('button[data-cmd="set_w_seq"]');
    this.chiralBtn = document.querySelector('button[data-cmd="set_chiral_pacemaker"]');
    this.budgetBtn = document.querySelector('button[data-cmd="set_capital_budget"]');
    this.epBtn = document.querySelector('button[data-cmd="set_ep_enabled"]');
    this.starveBtn = document.getElementById("btn-starvation");
    this.respawnBtn = document.getElementById("btn-auto-respawn");
    this.headBtn = document.getElementById("btn-head-map");
    this.headLegend = document.getElementById("head-legend");
    this.hintEl = document.getElementById("microscope-hint");
    this.chiralCanvas = document.getElementById("chiral-wheel");
    this.streamList = document.getElementById("mind-stream-list");
    this.streamSub = document.getElementById("stream-status-sub");

    this._streamState = {
      step: null, life: 1, mode: null, goal: null, nutrient: null, toxin: null,
      starved: false, epUpd: 0, byteCount: 0, gateOpens: 0, wseqWp: 0, relocs: 0, polFlip: false,
    };

    this.petriView = new DarkfieldRatPetri(
      document.getElementById("petri-canvas"),
      (cmdObj) => this.sendCommand(cmdObj),
      document.getElementById("microscope-hud")
    );
    this.brain3d = new Brain3D(document.getElementById("brain-stage"));
    window.__darkfieldRatApp = this;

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
        followBtn.textContent = active ? "Following 3.2x" : "Follow Amoeba";
      });
    }
    const resetCamBtn = document.getElementById("btn-reset-cam");
    if (resetCamBtn) {
      resetCamBtn.addEventListener("click", () => {
        this.petriView.resetCamera();
        if (followBtn) {
          followBtn.setAttribute("aria-pressed", "false");
          followBtn.textContent = "Follow Amoeba";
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
    if (
      cmd === "pause" || cmd === "resume" || cmd === "toggle_shortcut" ||
      cmd === "new_trial" || cmd === "kill_restart_bytes" ||
      cmd === "relocate_goal" || cmd === "flip_polarity"
    ) {
      this.sendCommand({ cmd });
    } else if (cmd === "new_maze") {
      this._clearStream();
      this.sendCommand({ cmd: "new_maze" });
    } else if (cmd === "step") {
      this.sendCommand({ cmd: "step", n: 1 });
    } else if (cmd === "reset") {
      this.localToggles.surprise_gate = true;
      this.localToggles.snr_curiosity = true;
      this.localToggles.w_seq = true;
      this.localToggles.chiral_pacemaker = true;
      this.localToggles.capital_budget = true;
      this.localToggles.ep_enabled = true;
      this._syncToggles();
      this._clearStream();
      this.sendCommand({ cmd: "reset" });
    } else if (cmd === "set_surprise_gate") {
      this.localToggles.surprise_gate = !this.localToggles.surprise_gate;
      this._syncToggles();
      this.sendCommand({ cmd, enabled: this.localToggles.surprise_gate });
    } else if (cmd === "set_snr_curiosity") {
      this.localToggles.snr_curiosity = !this.localToggles.snr_curiosity;
      this._syncToggles();
      this.sendCommand({ cmd, enabled: this.localToggles.snr_curiosity });
    } else if (cmd === "set_w_seq") {
      this.localToggles.w_seq = !this.localToggles.w_seq;
      this._syncToggles();
      this.sendCommand({ cmd, enabled: this.localToggles.w_seq });
    } else if (cmd === "set_chiral_pacemaker") {
      this.localToggles.chiral_pacemaker = !this.localToggles.chiral_pacemaker;
      this._syncToggles();
      this.sendCommand({ cmd, enabled: this.localToggles.chiral_pacemaker });
    } else if (cmd === "set_capital_budget") {
      this.localToggles.capital_budget = !this.localToggles.capital_budget;
      this._syncToggles();
      this.sendCommand({ cmd, enabled: this.localToggles.capital_budget });
    } else if (cmd === "set_ep_enabled") {
      this.localToggles.ep_enabled = !this.localToggles.ep_enabled;
      this._syncToggles();
      this.sendCommand({ cmd, enabled: this.localToggles.ep_enabled });
    }
  }

  _syncToggles() {
    if (this.surpBtn) this.surpBtn.setAttribute("aria-pressed", String(Boolean(this.localToggles.surprise_gate)));
    if (this.snrBtn) this.snrBtn.setAttribute("aria-pressed", String(Boolean(this.localToggles.snr_curiosity)));
    if (this.wseqBtn) this.wseqBtn.setAttribute("aria-pressed", String(Boolean(this.localToggles.w_seq)));
    if (this.chiralBtn) this.chiralBtn.setAttribute("aria-pressed", String(Boolean(this.localToggles.chiral_pacemaker)));
    if (this.budgetBtn) this.budgetBtn.setAttribute("aria-pressed", String(Boolean(this.localToggles.capital_budget)));
    if (this.epBtn) this.epBtn.setAttribute("aria-pressed", String(Boolean(this.localToggles.ep_enabled)));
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
      step: null, life: 1, mode: null, goal: null, nutrient: null, toxin: null,
      starved: false, epUpd: 0, byteCount: 0, gateOpens: 0, wseqWp: 0, relocs: 0, polFlip: false,
    };
    if (this.streamList) this.streamList.textContent = "";
  }

  _updateStream(frame) {
    const tel = frame.telemetry || {};
    const step = Number(tel.step ?? 0);
    const life = Number(tel.life_number ?? 1);
    const tVal = Number(tel.t ?? step * 0.05);
    const mode = String(frame.world?.amoeba?.mode || tel.mode || "think");
    const gCap = Number(tel.goal_captures ?? 0);
    const nCap = Number(tel.nutrient_captures ?? 0);
    const tHit = Number(tel.toxin_hits ?? 0);
    const starved = Boolean(tel.starved);
    const epUpd = Number(tel.ep_updates_count ?? 0);
    const byteCount = Number(tel.byte_restart_count ?? 0);
    const gateOpens = Number(tel.surprise_gate?.gate_openings ?? 0);
    const wseqWp = Number(tel.w_seq?.waypoints_projected ?? 0);
    const relocs = Number(tel.surprise_gate?.relocations_count ?? 0);
    const polFlip = Boolean(tel.polarity_flipped);
    let st = this._streamState;

    if (st.step !== null && step < st.step) {
      this._clearStream();
      st = this._streamState;
    }
    if (
      st.step === step && st.life === life && st.byteCount === byteCount &&
      st.relocs === relocs && st.polFlip === polFlip
    ) return;

    if (this.streamSub) {
      this.streamSub.textContent = starved
        ? "STARVED · AUTO-RESPAWN"
        : tel.surprise_gate?.gate_flashed
        ? "SURPRISE GATE OPEN!"
        : mode === "act"
        ? "ACT GLIDE · 56² ATLAS"
        : "DIFFRACTING · 56² ATLAS";
    }

    if (st.step === null) {
      const gn = Number(tel.maze_grid_n ?? 6);
      const iw = Number(tel.interior_walls ?? 23);
      this._pushStream(
        "ZERO-GPS",
        "tag-learn",
        `Stage 5B ${gn}×${gn} Rat Maze (${iw} interior walls, preset=${tel.preset || "?"}, seed=${tel.seed ?? "?"})`,
        tVal
      );
    } else {
      if (byteCount > st.byteCount) {
        const kb = fmtBytes(tel.byte_restart_payload_bytes);
        this._pushStream(
          "R3 BYTES",
          "tag-bytes",
          `Killed live instance & reborn from ${tel.byte_restart_payload_bytes} B (${kb}, sha=${tel.byte_restart_sha || "?"}) — transient state wiped, 56² Atlas + EP + W_seq intact!`,
          tVal
        );
      } else if (life > st.life) {
        const lv = tel.learned_valences || {};
        this._pushStream(
          `LIFE #${life}`,
          "tag-learn",
          `Respawned at Start KEEPING 56² Atlas, W_seq & EP (G=${fmtSigned(lv.goal, 2)}, N=${fmtSigned(lv.nutrient, 2)}, T=${fmtSigned(lv.toxin, 2)})`,
          tVal
        );
      }
      if (relocs > st.relocs) {
        this._pushStream(
          "RELOCATE",
          "tag-surp",
          `Hidden Golden Goal teleported to opposite corner (zero notice) — watch Strike Depression + Surprise Gate extinguish stale peak!`,
          tVal
        );
      }
      if (polFlip !== st.polFlip) {
        this._pushStream(
          "POLARITY",
          "tag-cmd",
          `Green Nutrient ↔ Red Toxin metabolic polarity inverted (${polFlip ? "INVERTED" : "STANDARD"})`,
          tVal
        );
      }
      if (gateOpens > st.gateOpens) {
        this._pushStream(
          "GATE OPEN",
          "tag-surp",
          `Confidence-Surprise Gate fired (#${gateOpens})! Stale phantom food peak & habit W_seq extinguished via pure ODE.`,
          tVal
        );
      }
      if (wseqWp > st.wseqWp && wseqWp <= st.wseqWp + 3) {
        this._pushStream(
          "W_seq WP",
          "tag-learn",
          `Directed corridor chain W_seq projected forward waypoint (#${wseqWp}, asym=${Number(tel.w_seq?.asymmetry_ratio ?? 0).toFixed(2)})`,
          tVal
        );
      }
      if (starved && !st.starved) {
        this._pushStream("STARVED", "tag-toxin", `Viability hit 0.00 · dissolving (learned memory preserved on respawn)`, tVal);
      }
      if (gCap > st.goal) {
        const l1 = Number(tel.life1_capture_step || 0);
        const lc = Number(tel.life_first_capture_step || 0);
        const speedNote = life >= 2 && l1 > 0 && lc > 0
          ? ` · Life #${life} ${lc}t vs Life #1 ${l1}t (${(l1 / lc).toFixed(2)}×)`
          : lc > 0 ? ` · Life #${life} in ${lc}t` : "";
        this._pushStream("GOAL ★", "tag-goal", `+0.62 Golden Goal captured! Viab ${Number(tel.viability ?? 0).toFixed(2)}${speedNote}`, tVal);
      }
      if (nCap > st.nutrient) {
        this._pushStream("SPORE +", "tag-nutrient", `+0.36 Nutrient absorbed · ±β EP reinforcing bank under Capital Budget`, tVal);
      }
      if (tHit > st.toxin) {
        this._pushStream("TOXIN −", "tag-toxin", `-0.36 Toxin shock · ±β EP engraving negative absorption sink`, tVal);
      }
    }
    st.step = step; st.life = life; st.mode = mode;
    st.goal = gCap; st.nutrient = nCap; st.toxin = tHit; st.starved = starved;
    st.epUpd = epUpd; st.byteCount = byteCount; st.gateOpens = gateOpens;
    st.wseqWp = wseqWp; st.relocs = relocs; st.polFlip = polFlip;
  }

  sendCommand(obj) {
    const tVal = Number(this.latestFrame?.telemetry?.t ?? 0);
    if (obj?.cmd === "add_wall") this._pushStream("WALL +", "tag-cmd", `Sketched biofilm wall (${obj.x1},${obj.y1})→(${obj.x2},${obj.y2})`, tVal);
    if (obj?.cmd === "erase_wall") this._pushStream("SHORTCUT", "tag-cmd", `Punched Tolman gap at (${obj.x}, ${obj.y})`, tVal);
    if (obj?.cmd === "place_nutrient") this._pushStream("SEED +", "tag-nutrient", `Placed Green Nutrient at (${obj.x}, ${obj.y})`, tVal);
    if (obj?.cmd === "place_toxin") this._pushStream("HAZARD +", "tag-toxin", `Placed Red Toxin at (${obj.x}, ${obj.y})`, tVal);
    if (obj?.cmd === "set_preset") this._pushStream("MAZE", "tag-cmd", `Switched preset → ${obj.preset}`, tVal);
    if (obj?.cmd === "new_maze") this._pushStream("NEW MAZE", "tag-cmd", `Generated fresh Kruskal rat labyrinth seed`, tVal);
    if (obj?.cmd === "toggle_shortcut") this._pushStream("GATE", "tag-cmd", `Toggled central Tolman shortcut wall`, tVal);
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

  _updateInstruments(frame) {
    const tel = frame.telemetry || {};
    const setTxt = (id, txt) => { const el = document.getElementById(id); if (el && el.textContent !== txt) el.textContent = txt; };

    // 1. 6-Band Phase Bells Equalizer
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
      setTxt("hud-dep-res", Number(bs.dep_res_mean ?? 1.0).toFixed(2));
    }

    // 2. Surprise vs Confidence Meter
    const sg = tel.surprise_gate || {};
    const fSurp = Number(sg.food_surp ?? 0);
    const fConf = Number(sg.food_conf ?? 0);
    const mRes = Number(sg.mean_mem_res ?? 1.0);
    const gOpens = Number(sg.gate_openings ?? 0);
    const gFlash = Boolean(sg.gate_flashed);
    const barSurp = document.getElementById("bar-surp");
    const barConf = document.getElementById("bar-conf");
    const barMres = document.getElementById("bar-mres");
    if (barSurp) barSurp.style.width = `${Math.round(Math.min(1, fSurp / 1.4) * 100)}%`;
    if (barConf) barConf.style.width = `${Math.round(Math.min(1, fConf) * 100)}%`;
    if (barMres) barMres.style.width = `${Math.round(Math.max(0, Math.min(1, mRes)) * 100)}%`;
    setTxt("val-surp", fSurp.toFixed(2));
    setTxt("val-conf", fConf.toFixed(2));
    setTxt("val-mres", mRes.toFixed(2));
    const gateBadge = document.getElementById("gate-flash-badge");
    const cardSurp = document.getElementById("card-surprise");
    if (gateBadge) {
      gateBadge.textContent = gFlash ? `OPEN! · ${gOpens}` : sg.enabled === false ? `OFF · ${gOpens}` : `ARMED · ${gOpens}`;
      gateBadge.classList.toggle("flashing", gFlash);
    }
    if (cardSurp) cardSurp.classList.toggle("gate-open", gFlash);

    // 3. 8-Node Chiral Ring Pacemaker Wheel
    const cr = tel.chiral_ring || {};
    const iChiral = Number(cr.i_chiral ?? 0);
    const minChiral = Number(cr.min_i_chiral ?? 0);
    setTxt("val-chiral", iChiral.toFixed(2));
    setTxt("val-chiral-min", minChiral.toFixed(2));
    const chState = document.getElementById("chiral-state");
    if (chState) {
      chState.textContent = cr.enabled === false ? "FROZEN" : "TWIST q=1";
      chState.classList.toggle("frozen", cr.enabled === false);
    }
    drawChiralWheel(this.chiralCanvas, cr);

    // 4. Directed W_seq Corridor Chain
    const ws = tel.w_seq || {};
    const wFro = Number(ws.fro_norm ?? 0);
    const wAsym = Number(ws.asymmetry_ratio ?? 0);
    const wWpCnt = Number(ws.waypoints_projected ?? 0);
    const hasWp = Array.isArray(ws.active_waypoint);
    const barWseq = document.getElementById("bar-wseq");
    if (barWseq) barWseq.style.width = `${Math.round(Math.min(1, wFro / 4.5) * 100)}%`;
    setTxt("val-wseq", wFro.toFixed(2));
    setTxt("val-wseq-asym", wAsym.toFixed(2));
    setTxt("val-wseq-wp", String(wWpCnt));
    const wpBadge = document.getElementById("wp-badge");
    if (wpBadge) {
      wpBadge.textContent = ws.enabled === false ? "OFF" : hasWp ? `WP LIVE (${ws.waypoint_ttl ?? 0})` : "IDLE";
      wpBadge.classList.toggle("active", hasWp && ws.enabled !== false);
    }

    // 5. Coherence Capital Budget Gauge
    const cb = tel.capital_budget || {};
    const capSq = Number(cb.capital_sq ?? 0);
    const cCap = Number(cb.c_cap ?? 0.72);
    const ratio = Number(cb.ratio ?? (capSq / Math.max(1e-9, cCap)));
    const over = ratio > 1.02;
    const barCap = document.getElementById("bar-cap");
    if (barCap) {
      barCap.style.width = `${Math.round(Math.min(1, ratio) * 100)}%`;
      barCap.classList.toggle("over", over);
    }
    const cardCap = document.getElementById("card-budget");
    if (cardCap) cardCap.classList.toggle("budget-warn", over);
    setTxt("val-budget-pct", `${Math.round(ratio * 100)}%`);
    setTxt("val-cap-num", capSq.toFixed(2));
    setTxt("val-cap-lim", cCap.toFixed(2));
    setTxt("val-cap-mode", cb.enabled === false ? (over ? "OVERFLOW!" : "UNBOUND") : "CONSERVED");

    // 6. Learned EP Valences
    const lv = tel.learned_valences || {};
    setTxt("val-goal", fmtSigned(lv.goal, 3));
    setTxt("val-nut", fmtSigned(lv.nutrient, 3));
    setTxt("val-tox", fmtSigned(lv.toxin, 3));
    setTxt("val-pol-flag", tel.polarity_flipped ? "FLIPPED" : "STD");
  }

  _applyFrame(raw) {
    const frame = normalizeFrame(raw);
    if (!frame) return;
    this.latestFrame = frame;
    const tel = frame.telemetry || {};
    const iv = tel.interventions || {};

    if (typeof iv.surprise_gate === "boolean") this.localToggles.surprise_gate = iv.surprise_gate;
    if (typeof iv.snr_curiosity === "boolean") this.localToggles.snr_curiosity = iv.snr_curiosity;
    if (typeof iv.w_seq === "boolean") this.localToggles.w_seq = iv.w_seq;
    if (typeof iv.chiral_pacemaker === "boolean") this.localToggles.chiral_pacemaker = iv.chiral_pacemaker;
    if (typeof iv.capital_budget === "boolean") this.localToggles.capital_budget = iv.capital_budget;
    if (typeof iv.ep_enabled === "boolean") this.localToggles.ep_enabled = iv.ep_enabled;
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
      this.sourcePill.textContent = isRep ? "REPLAY · d421" : "LIVE · d421";
      this.sourcePill.classList.toggle("replay-active", isRep);
    }
    if (this.mazePill) {
      const gn = Number(tel.maze_grid_n ?? frame.world?.maze_grid_n ?? 6);
      const iw = Number(tel.interior_walls ?? frame.world?.interior_wall_count ?? 23);
      this.mazePill.textContent = `${gn}×${gn} · ${iw}w`;
    }
    if (this.bytesPill) {
      const bLen = Number(tel.byte_restart_payload_bytes ?? 0);
      const bCnt = Number(tel.byte_restart_count ?? 0);
      this.bytesPill.textContent = bLen > 0 ? `R3 #${bCnt} · ${fmtBytes(bLen)}` : "R3 BYTES: —";
      this.bytesPill.classList.toggle("reborn", bLen > 0);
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
    setTxt("hud-viability", Number(tel.viability ?? 1.5).toFixed(2));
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
    setTxt("tel-slam-err", Number(tel.slam_pose_err ?? 0).toFixed(3));
    setTxt("tel-surp", `${Number(tel.surprise_gate?.food_surp ?? 0).toFixed(2)}/${Number(tel.surprise_gate?.food_conf ?? 0).toFixed(2)}`);
    setTxt("tel-wseq", `${Number(tel.w_seq?.fro_norm ?? 0).toFixed(2)} (${Number(tel.w_seq?.waypoints_projected ?? 0)})`);
    setTxt("tel-chiral", Number(tel.chiral_ring?.i_chiral ?? 0).toFixed(3));
    setTxt("tel-cap", `${Number(tel.capital_budget?.capital_sq ?? 0).toFixed(2)}/${Number(tel.capital_budget?.c_cap ?? 0.72).toFixed(2)}`);
    setTxt("tel-bonds", `${Number(tel.bond_cut_l1 ?? 0).toFixed(0)}/${Number(tel.bond_grow_l1 ?? 0).toFixed(0)}`);
    setTxt("tel-inv", `${Number(tel.wall_crossings ?? 0)}/${Number(tel.lyapunov_violations ?? 0)} ${tel.ep_invariant_ok === false ? "ERR" : "OK"}`);

    this._updateInstruments(frame);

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
  new DarkfieldRatMazeApp(initial);
}
await boot();
