import { DarkfieldMultiStoryPetri } from "/petri.js";
import { Brain3D } from "/shared/js/brain3d.js";

const TOOL_HINTS = {
  move_goal: "Tool: Move Goal · Click dish to relocate Golden Goal · Scroll: Zoom · Right-Drag: Pan",
  place_nutrient: "Tool: + Nutrient · Click inside dish to seed a Green Nutrient spore colony",
  place_toxin: "Tool: + Toxin · Click inside dish to place a Red Toxin hazard pocket",
  draw_wall: "Tool: Draw Wall · Click & drag inside dish to sketch a biofilm maze wall (64-wall cap)",
  erase_wall: "Tool: Erase Wall · Click any maze wall to punch a live shortcut gap",
  flip_colony: "Tool: Flip Orb · Click a Nutrient or Toxin orb to invert its metabolic polarity",
};

const PORTAL_MODE_BADGE = {
  full: "FULL",
  none: "MYOPIC",
  depth1_only: "DEPTH-1",
  decoupled_maxpeak: "DECOUP",
};

const WSEQ_MODE_BADGE = {
  directed_partitioned: "DIR",
  symmetrized: "SYM",
  terminal_only: "TERM",
  off: "OFF",
};

function fmtSigned(v, digits = 2) {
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
    organism_id: raw.organism_id || raw.telemetry?.organism_id || "d423_causal_sequence_chaining",
    source_mode: raw.source_mode || raw.telemetry?.source_mode || "live",
    nodes: Array.isArray(raw.nodes) ? raw.nodes : [],
    edges: Array.isArray(raw.edges) ? raw.edges : [],
    constellations: raw.constellations || { active_type: "none", node_ids: [], intensity: 0 },
    world: raw.world !== undefined ? raw.world : raw.dish || null,
    telemetry: raw.telemetry || {},
    replay: raw.replay || raw.telemetry?.replay || { active: false, index: 0, total: 0 },
  };
}

function drawRegimeDial(canvas, mf) {
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  if (!ctx) return;
  const w = canvas.width, h = canvas.height;
  const cx = w * 0.5, cy = h * 0.5, r = Math.min(w, h) * 0.40;
  ctx.clearRect(0, 0, w, h);

  const actFl = Number(mf?.active_floor ?? 0);
  const flCols = ["#48e5ff", "#34f5a8", "#ffd166", "#ff6b8f", "#b68aff", "#7af588"];
  const ringCol = flCols[actFl % flCols.length];

  ctx.beginPath();
  ctx.arc(cx, cy, r, 0, Math.PI * 2);
  ctx.strokeStyle = "rgba(90, 150, 220, 0.34)";
  ctx.lineWidth = 1.2;
  ctx.stroke();

  const phases = Array.isArray(mf?.regime_sig_phases) && mf.regime_sig_phases.length === 8
    ? mf.regime_sig_phases : [0, 0, 0, 0, 0, 0, 0, 0];
  const amps = Array.isArray(mf?.regime_sig_amps) && mf.regime_sig_amps.length === 8
    ? mf.regime_sig_amps : [1, 0, 0, 0, 0, 0, 0, 0];

  for (let k = 0; k < 8; k++) {
    const a = Number(amps[k] || 0);
    if (a < 0.05) continue;
    const ph = Number(phases[k] || 0);
    const len = Math.min(1.0, a * 1.45) * r;
    const px = cx + Math.cos(ph) * len;
    const py = cy - Math.sin(ph) * len;
    ctx.beginPath();
    ctx.moveTo(cx, cy);
    ctx.lineTo(px, py);
    ctx.strokeStyle = ringCol;
    ctx.lineWidth = 1.2;
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(px, py, 1.8, 0, Math.PI * 2);
    ctx.fillStyle = ringCol;
    ctx.fill();
  }

  ctx.beginPath();
  ctx.arc(cx, cy, 2.5, 0, Math.PI * 2);
  ctx.fillStyle = "#ffffff";
  ctx.fill();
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

  ctx.beginPath();
  ctx.arc(cx, cy, rRing, 0, Math.PI * 2);
  ctx.strokeStyle = enabled ? "rgba(72, 229, 255, 0.32)" : "rgba(255, 77, 125, 0.32)";
  ctx.lineWidth = 1.3;
  ctx.stroke();

  if (enabled && iCur > 0.05) {
    ctx.beginPath();
    const rot = phases[0] || 0;
    ctx.arc(cx, cy, rRing * 0.55, rot, rot + Math.PI * 1.35);
    ctx.strokeStyle = "rgba(52, 245, 168, 0.75)";
    ctx.lineWidth = 1.4;
    ctx.stroke();
  }

  for (let k = 0; k < 8; k++) {
    const slotAng = (k / 8) * Math.PI * 2 - Math.PI * 0.5;
    const nx = cx + Math.cos(slotAng) * rRing;
    const ny = cy + Math.sin(slotAng) * rRing;
    const ph = Number(phases[k] || 0);
    const amp = Math.min(1.5, Math.max(0.2, Number(amps[k] || 1.0)));

    const hue = (((ph / (Math.PI * 2)) * 360) % 360 + 360) % 360;
    ctx.beginPath();
    ctx.arc(nx, ny, 2.2 + 0.8 * Math.min(1.0, amp), 0, Math.PI * 2);
    ctx.fillStyle = enabled ? `hsl(${hue.toFixed(0)}, 92%, 66%)` : "#ff4d7d";
    ctx.fill();

    ctx.beginPath();
    ctx.moveTo(nx, ny);
    ctx.lineTo(nx + Math.cos(ph) * 3.4, ny + Math.sin(ph) * 3.4);
    ctx.strokeStyle = "rgba(255,255,255,0.75)";
    ctx.lineWidth = 0.8;
    ctx.stroke();
  }
}

class DarkfieldMultiStoryApp {
  constructor(initialFrame = null) {
    this.ws = null;
    this.pendingCmds = [];
    this.latestFrame = null;
    this._pendingRawFrame = null;
    this._lastJson = null;
    this.localToggles = {
      surprise_gate: true,
      chiral_pacemaker: true,
      ep_enabled: true,
      starvation: true,
      auto_respawn: true,
    };

    this.connPill = document.getElementById("conn-pill");
    this.sourcePill = document.getElementById("source-pill");
    this.mazePill = document.getElementById("maze-pill");
    this.floorPill = document.getElementById("floor-pill");
    this.bytesPill = document.getElementById("bytes-pill");
    this.starvePill = document.getElementById("starve-pill");
    this.dishModeBadge = document.getElementById("dish-mode-badge");
    this.constBadge = document.getElementById("constellation-badge");
    this.speedReadout = document.getElementById("speed-readout");
    this.speedInput = document.querySelector('input[data-cmd="set_speed"]');
    this.presetSelect = document.getElementById("preset-select");
    this.portalModeSelect = document.getElementById("portal-mode-select");
    this.wseqModeSelect = document.getElementById("wseq-mode-select");
    this.scrubInput = document.querySelector('input[data-action="replay-scrub"]');
    this.replayCounter = document.getElementById("replay-counter");

    this.surpBtn = document.querySelector('button[data-cmd="set_surprise_gate"]');
    this.chiralBtn = document.querySelector('button[data-cmd="set_chiral_pacemaker"]');
    this.epBtn = document.querySelector('button[data-cmd="set_ep_enabled"]');
    this.starveBtn = document.getElementById("btn-starvation");
    this.respawnBtn = document.getElementById("btn-auto-respawn");
    this.headBtn = document.getElementById("btn-head-map");
    this.headLegend = document.getElementById("head-legend");
    this.hintEl = document.getElementById("microscope-hint");

    this.regimeCanvas = document.getElementById("regime-dial");
    this.chiralCanvas = document.getElementById("chiral-wheel");
    this.streamList = document.getElementById("mind-stream-list");
    this.streamSub = document.getElementById("stream-status-sub");

    this._streamState = {
      step: null, life: 1, mode: null, goal: null, nutrient: null, toxin: null,
      trigAct: 0, regime: 0, nCarved: 1, nPortals: 0, starved: false,
      byteCount: 0, gateOpens: 0, wseqDep: 0, relocs: 0,
      portalMode: "full", wseqMode: "directed_partitioned",
    };

    this.petriView = new DarkfieldMultiStoryPetri(
      document.getElementById("petri-canvas"),
      (cmdObj) => this.sendCommand(cmdObj),
      document.getElementById("microscope-hud")
    );
    this.brain3d = new Brain3D(document.getElementById("brain-stage"));
    window.__darkfieldMultiStoryApp = this;
    window.__darkfieldStrategicApp = this;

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

    // Live Floor View Selector buttons AND Floor Stack chips!
    const bindFloorClick = (el) => {
      el.addEventListener("click", () => {
        const rawFl = el.getAttribute("data-floor");
        const floor = rawFl === "auto" ? "auto" : parseInt(rawFl || "0", 10);
        this.sendCommand({ cmd: "set_view_floor", floor });
      });
    };
    document.querySelectorAll("button[data-floor]").forEach(bindFloorClick);
    document.querySelectorAll(".fl-chip[data-floor]").forEach(bindFloorClick);

    if (this.presetSelect) {
      this.presetSelect.addEventListener("change", () => {
        const preset = String(this.presetSelect.value);
        this._clearStream();
        this.sendCommand({ cmd: "set_preset", preset });
      });
    }

    if (this.portalModeSelect) {
      this.portalModeSelect.addEventListener("change", () => {
        const mode = String(this.portalModeSelect.value);
        this.sendCommand({ cmd: "set_portal_mode", mode });
      });
    }

    if (this.wseqModeSelect) {
      this.wseqModeSelect.addEventListener("change", () => {
        const mode = String(this.wseqModeSelect.value);
        this.sendCommand({ cmd: "set_w_seq_mode", mode });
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
    if (cmd === "pause" || cmd === "resume" || cmd === "new_trial" || cmd === "kill_restart_bytes" || cmd === "relocate_goal") {
      this.sendCommand({ cmd });
    } else if (cmd === "new_maze") {
      this._clearStream();
      this.sendCommand({ cmd: "new_maze" });
    } else if (cmd === "step") {
      this.sendCommand({ cmd: "step", n: 1 });
    } else if (cmd === "reset") {
      this.localToggles.surprise_gate = true;
      this.localToggles.chiral_pacemaker = true;
      this.localToggles.ep_enabled = true;
      this._syncToggles();
      this._clearStream();
      this.sendCommand({ cmd: "reset" });
    } else if (cmd === "set_surprise_gate") {
      this.localToggles.surprise_gate = !this.localToggles.surprise_gate;
      this._syncToggles();
      this.sendCommand({ cmd, enabled: this.localToggles.surprise_gate });
    } else if (cmd === "set_chiral_pacemaker") {
      this.localToggles.chiral_pacemaker = !this.localToggles.chiral_pacemaker;
      this._syncToggles();
      this.sendCommand({ cmd, enabled: this.localToggles.chiral_pacemaker });
    } else if (cmd === "set_ep_enabled") {
      this.localToggles.ep_enabled = !this.localToggles.ep_enabled;
      this._syncToggles();
      this.sendCommand({ cmd, enabled: this.localToggles.ep_enabled });
    }
  }

  _syncToggles() {
    if (this.surpBtn) this.surpBtn.setAttribute("aria-pressed", String(Boolean(this.localToggles.surprise_gate)));
    if (this.chiralBtn) this.chiralBtn.setAttribute("aria-pressed", String(Boolean(this.localToggles.chiral_pacemaker)));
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
      trigAct: 0, regime: 0, nCarved: 1, nPortals: 0, starved: false,
      byteCount: 0, gateOpens: 0, wseqDep: 0, relocs: 0,
      portalMode: "full", wseqMode: "directed_partitioned",
    };
    if (this.streamList) this.streamList.textContent = "";
  }

  _updateStream(frame) {
    const tel = frame.telemetry || {};
    const mf = tel.multifloor || {};
    const step = Number(tel.step ?? 0);
    const life = Number(tel.life_number ?? 1);
    const tVal = Number(tel.t ?? step * 0.05);
    const mode = String(frame.world?.amoeba?.mode || tel.mode || "think");
    const gCap = Number(tel.goal_captures ?? 0);
    const nCap = Number(tel.nutrient_captures ?? 0);
    const tHit = Number(tel.toxin_hits ?? 0);
    const trigAct = Number(tel.trigger_activations ?? 0);
    const regime = Number(tel.current_regime ?? 0);
    const nCarved = Number(tel.n_carved ?? 1);
    const nPortals = Number(mf.n_distinct_portals ?? 0);
    const starved = Boolean(tel.starved);
    const byteCount = Number(tel.byte_restart_count ?? 0);
    const gateOpens = Number(tel.surprise_gate?.gate_openings ?? 0);
    const wseqDep = Number(tel.w_seq?.local_depressions ?? 0);
    const relocs = Number(tel.surprise_gate?.relocations_count ?? 0);
    const portalMode = String(mf.portal_coupling_mode ?? "full");
    const wseqMode = String(tel.w_seq?.mode ?? "directed_partitioned");
    let st = this._streamState;

    if (st.step !== null && step < st.step) {
      this._clearStream();
      st = this._streamState;
    }
    if (
      st.step === step && st.life === life && st.byteCount === byteCount &&
      st.relocs === relocs && st.regime === regime && st.nCarved === nCarved &&
      st.portalMode === portalMode && st.wseqMode === wseqMode
    ) return;

    if (this.streamSub) {
      this.streamSub.textContent = starved
        ? "STARVED · RESPAWN"
        : tel.surprise_gate?.gate_flashed
        ? "SURPRISE GATE OPEN!"
        : mf.carve_flashed
        ? `CARVED FLOOR F${mf.active_floor}!`
        : mode === "act"
        ? `ACT · F${mf.active_floor} (${nCarved}/6)`
        : `PRODUCT-PDE · F${mf.active_floor}`;
    }

    if (st.step === null) {
      const gn = Number(tel.maze_grid_n ?? 6);
      const iw = Number(tel.interior_walls ?? 25);
      this._pushStream(
        "STAGE 6B",
        "tag-learn",
        `${gn}×${gn} Multi-Story Labyrinth (${iw} interior walls, ${tel.preset_label || tel.preset || "?"}, seed=${tel.seed ?? "?"})`,
        tVal
      );
    } else {
      if (byteCount > st.byteCount) {
        const kb = fmtBytes(tel.byte_restart_payload_bytes);
        this._pushStream(
          "R3 BYTES",
          "tag-bytes",
          `Killed live instance & reborn from ${tel.byte_restart_payload_bytes} B (${kb}, sha=${tel.byte_restart_sha || "?"}) — ${nCarved} carved floors, staircases & W_seq intact!`,
          tVal
        );
      } else if (life > st.life) {
        this._pushStream(
          `LIFE #${life}`,
          "tag-learn",
          `Respawned at Regime 0 KEEPING ${nCarved} carved floors, ${nPortals} learned staircases & partitioned W_seq!`,
          tVal
        );
      }
      if (nCarved > st.nCarved) {
        this._pushStream(
          `CARVE F${nCarved - 1}`,
          "tag-causal",
          `Dynamically carved Floor ${nCarved - 1} (${nCarved}/6) from anonymous regime_sig & stamped symmetric staircase γ_portal!`,
          tVal
        );
      } else if (regime !== st.regime) {
        this._pushStream(
          `REGIME ${regime}`,
          "tag-causal",
          `Zero-reward causal transition Regime ${st.regime} → ${regime} (active floor F${mf.active_floor ?? 0}, flux=${Number(mf.portal_flux_in ?? 0).toFixed(3)})`,
          tVal
        );
      }
      if (portalMode !== st.portalMode) {
        this._pushStream("PORTAL MODE", "tag-cmd", `Switched inter-floor coupling → ${portalMode.toUpperCase()}`, tVal);
      }
      if (wseqMode !== st.wseqMode) {
        this._pushStream("W_SEQ MODE", "tag-cmd", `Switched W_seq repeater mode → ${wseqMode.toUpperCase()}`, tVal);
      }
      if (relocs > st.relocs) {
        this._pushStream(
          "RELOCATE",
          "tag-surp",
          `Secretly relocated Golden Goal (Wave 10 Thm 7) — watch coupled product wave self-heal!`,
          tVal
        );
      }
      if (gateOpens > st.gateOpens || wseqDep > st.wseqDep) {
        this._pushStream(
          "GATE / DEP",
          "tag-surp",
          `Surprise Gate fired (#${gateOpens}) · Local rank-1 W_seq depressions: ${wseqDep}`,
          tVal
        );
      }
      if (gCap > st.goal) {
        const l1 = Number(tel.life1_capture_step || 0);
        const lc = Number(tel.life_first_capture_step || 0);
        const speedNote = life >= 2 && l1 > 0 && lc > 0
          ? ` · Life #${life} ${lc}t vs Life #1 ${l1}t (${(l1 / lc).toFixed(2)}×)`
          : lc > 0 ? ` · Life #${life} in ${lc}t` : "";
        this._pushStream("GOAL ★", "tag-goal", `Golden Goal captured! Viab ${Number(tel.viability ?? 0).toFixed(2)}${speedNote}`, tVal);
      }
      if (nCap > st.nutrient) {
        this._pushStream("SPORE +", "tag-nutrient", `+0.30 Nutrient absorbed · ±β EP reinforcing bank under Σ|C|² budget`, tVal);
      }
      if (tHit > st.toxin) {
        this._pushStream("TOXIN −", "tag-toxin", `Toxin shock · ±β EP engraving negative absorption sink`, tVal);
      }
      if (starved && !st.starved) {
        this._pushStream("STARVED", "tag-toxin", `Viability hit 0.00 · dissolving (multi-floor memory preserved on respawn)`, tVal);
      }
    }
    st.step = step; st.life = life; st.mode = mode;
    st.goal = gCap; st.nutrient = nCap; st.toxin = tHit;
    st.trigAct = trigAct; st.regime = regime; st.nCarved = nCarved; st.nPortals = nPortals;
    st.starved = starved; st.byteCount = byteCount; st.gateOpens = gateOpens;
    st.wseqDep = wseqDep; st.relocs = relocs; st.portalMode = portalMode; st.wseqMode = wseqMode;
  }

  sendCommand(obj) {
    const tVal = Number(this.latestFrame?.telemetry?.t ?? 0);
    if (obj?.cmd === "add_wall") this._pushStream("WALL +", "tag-cmd", `Sketched biofilm wall (${obj.x1},${obj.y1})→(${obj.x2},${obj.y2})`, tVal);
    if (obj?.cmd === "erase_wall") this._pushStream("GAP", "tag-cmd", `Erased wall near (${obj.x}, ${obj.y})`, tVal);
    if (obj?.cmd === "place_nutrient") this._pushStream("SEED +", "tag-nutrient", `Placed Green Nutrient at (${obj.x}, ${obj.y})`, tVal);
    if (obj?.cmd === "place_toxin") this._pushStream("HAZARD +", "tag-toxin", `Placed Red Toxin at (${obj.x}, ${obj.y})`, tVal);
    if (obj?.cmd === "set_preset") this._pushStream("PRESET", "tag-cmd", `Switched Stage 6B preset → ${obj.preset}`, tVal);
    if (obj?.cmd === "new_maze") this._pushStream("NEW MAZE", "tag-cmd", `Generated fresh Stage 6B labyrinth seed`, tVal);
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

    // 1. Multi-Story Floor Stack + Inter-Floor Portal Flux + regime_sig Dial
    const mf = tel.multifloor || {};
    const nCarved = Number(mf.n_carved ?? tel.n_carved ?? 1);
    const maxFl = Number(mf.max_floors ?? 6);
    const actFl = Number(mf.active_floor ?? tel.active_floor ?? 0);
    const nPortals = Number(mf.n_distinct_portals ?? 0);
    const nActPortals = Number(mf.n_active_portals ?? 0);
    const pFlux = Number(mf.portal_flux_in ?? 0);
    const pMode = String(mf.portal_coupling_mode ?? "full");
    const floors = Array.isArray(mf.floors) ? mf.floors : [];

    setTxt("mf-carved-badge", `${nCarved}/${maxFl} CARVED`);
    for (let s = 0; s < 6; s++) {
      const chip = document.getElementById(`fl-chip-${s}`);
      if (!chip) continue;
      const finf = floors[s] || {};
      const carved = Boolean(finf.carved);
      const isAct = s === actFl;
      const isWarm = carved && Number(finf.psi_max ?? 0) > 1e-4;
      chip.classList.toggle("carved", carved);
      chip.classList.toggle("active", isAct);
      chip.classList.toggle("warm", isWarm && !isAct);
    }
    const barPflux = document.getElementById("bar-pflux");
    if (barPflux) barPflux.style.width = `${Math.round(Math.min(1, Math.tanh(pFlux * 1.8)) * 100)}%`;
    setTxt("val-pflux", pFlux.toFixed(2));
    setTxt("val-portal-cnt", `${nActPortals}/${nPortals} stairs`);
    setTxt("val-pmode", PORTAL_MODE_BADGE[pMode] || pMode.toUpperCase());
    const cardMf = document.getElementById("card-multifloor");
    if (cardMf) cardMf.classList.toggle("carve-flash", Boolean(mf.carve_flashed || mf.regime_flashed));
    drawRegimeDial(this.regimeCanvas, mf);

    // Update Floor View Selector bar above petri canvas
    const viewMode = String(tel.view_floor_mode ?? "auto");
    document.querySelectorAll("button[data-floor]").forEach((btn) => {
      const bf = btn.getAttribute("data-floor");
      const isSelected = (bf === "auto" && viewMode === "auto") || (`F${bf}` === viewMode);
      btn.classList.toggle("active", isSelected);
      if (bf !== "auto") {
        const idx = parseInt(bf || "0", 10);
        btn.classList.toggle("carved", idx < nCarved);
        btn.classList.toggle("is-live-active", idx === actFl);
      }
    });
    setTxt("hud-portal-summary", `Staircases: ${nActPortals}/${nPortals} · Flux γΔψ ${fmtSigned(pFlux, 3)}`);

    // 2. Live Coherence Capital Ledger (C = I_phi * rho) + Lyapunov Badge
    const cc = tel.coherence_capital || {};
    const iPhi = Number(cc.i_phi ?? 0);
    const rho = Number(cc.rho ?? 1);
    const capC = Number(cc.capital_c ?? 0);
    const negE = Number(cc.neg_e_prod ?? 0);
    const lyapViol = Number(cc.lyapunov_violations ?? tel.lyapunov_violations ?? 0);
    setTxt("val-cap-c", capC.toFixed(2));
    setTxt("val-neg-e", negE.toFixed(2));
    setTxt("val-iphi", iPhi.toFixed(2));
    setTxt("val-rho", rho.toFixed(2));
    const barIphi = document.getElementById("bar-iphi");
    const barRho = document.getElementById("bar-rho");
    if (barIphi) barIphi.style.width = `${Math.round(Math.min(1, iPhi) * 100)}%`;
    if (barRho) barRho.style.width = `${Math.round(Math.min(1, rho / 8.0) * 100)}%`;
    const lyapBadge = document.getElementById("lyap-badge");
    if (lyapBadge) {
      lyapBadge.textContent = lyapViol === 0 ? "Δ(-E)≥0 · 0v" : `VIOL ${lyapViol}`;
      lyapBadge.classList.toggle("ok", lyapViol === 0);
      lyapBadge.classList.toggle("fail", lyapViol > 0);
    }

    // 3. Per-Floor W_seq[s] Repeater Matrix Bars + Asymmetry Ratio
    const ws = tel.w_seq || {};
    const fros = Array.isArray(ws.floor_fros) ? ws.floor_fros : [0, 0, 0, 0];
    const wMode = String(ws.mode ?? "directed_partitioned");
    const asymR = Number(ws.asymmetry_ratio ?? 0);
    for (let s = 0; s < 4; s++) {
      const bar = document.getElementById(`wseq-bar-${s}`);
      if (bar) bar.style.height = `${Math.round(Math.min(1, Number(fros[s] || 0) / 3.2) * 100)}%`;
    }
    const barAsym = document.getElementById("bar-wseq-asym");
    if (barAsym) barAsym.style.width = `${Math.round(Math.min(1, asymR) * 100)}%`;
    setTxt("val-wseq-asym", asymR.toFixed(2));
    const wBadge = document.getElementById("wseq-mode-badge");
    if (wBadge) {
      wBadge.textContent = WSEQ_MODE_BADGE[wMode] || wMode.toUpperCase();
      wBadge.classList.toggle("warn", wMode === "symmetrized" || wMode === "terminal_only");
      wBadge.classList.toggle("off", wMode === "off");
    }

    // 4. Surprise Gate + Local Rank-1 W_seq Depression
    const sg = tel.surprise_gate || {};
    const fSurp = Number(sg.food_surp ?? 0);
    const fConf = Number(sg.food_conf ?? 0);
    const gOpens = Number(sg.gate_openings ?? 0);
    const gFlash = Boolean(sg.gate_flashed);
    const barSurp = document.getElementById("bar-surp");
    const barConf = document.getElementById("bar-conf");
    if (barSurp) barSurp.style.width = `${Math.round(Math.min(1, fSurp / 1.4) * 100)}%`;
    if (barConf) barConf.style.width = `${Math.round(Math.min(1, fConf) * 100)}%`;
    setTxt("val-surp", fSurp.toFixed(2));
    setTxt("val-conf", fConf.toFixed(2));
    setTxt("val-wseq-dep", String(Number(sg.local_wseq_depressions ?? ws.local_depressions ?? 0)));
    setTxt("val-reloc-cnt", String(Number(sg.relocations_count ?? 0)));
    const gateBadge = document.getElementById("gate-flash-badge");
    const cardSurp = document.getElementById("card-surprise");
    if (gateBadge) {
      gateBadge.textContent = gFlash ? `GATE! · ${gOpens}` : `ARMED · ${gOpens}`;
      gateBadge.classList.toggle("flashing", gFlash);
    }
    if (cardSurp) cardSurp.classList.toggle("gate-open", gFlash);

    // 5. 8-Node Chiral Ring Wheel
    const cr = tel.chiral_ring || {};
    setTxt("val-chiral", Number(cr.i_chiral ?? 0).toFixed(2));
    setTxt("val-chiral-min", Number(cr.min_i_chiral ?? 0).toFixed(2));
    setTxt("val-trig-act", String(Number(tel.trigger_activations ?? 0)));
    const chState = document.getElementById("chiral-state");
    if (chState) {
      chState.textContent = cr.enabled === false ? "FROZEN" : "TWIST q=1";
      chState.classList.toggle("frozen", cr.enabled === false);
    }
    drawChiralWheel(this.chiralCanvas, cr);

    // 6. EP 4-Bank Valences + Capital Budget (C_cap = 0.96)
    const lv = tel.learned_valences || {};
    const cap = tel.capital_budget || {};
    const capSq = Number(cap.capital_sq ?? 0);
    const cCap = Number(cap.c_cap ?? 0.96);
    const ratio = Number(cap.ratio ?? (capSq / Math.max(1e-9, cCap)));
    const over = ratio > 1.02;
    setTxt("val-goal", fmtSigned(lv.goal, 2));
    setTxt("val-nut", fmtSigned(lv.nutrient, 2));
    setTxt("val-tox", fmtSigned(lv.toxin, 2));
    setTxt("val-trig", fmtSigned(lv.trigger, 2));
    setTxt("val-cap-pct", `${Math.round(ratio * 100)}%`);
    const barCap = document.getElementById("bar-cap");
    if (barCap) {
      barCap.style.width = `${Math.round(Math.min(1, ratio) * 100)}%`;
      barCap.classList.toggle("over", over);
    }
    const cardCap = document.getElementById("card-budget");
    if (cardCap) cardCap.classList.toggle("budget-warn", over);
    setTxt("val-cap-num", capSq.toFixed(2));
  }

  _applyFrame(raw) {
    const frame = normalizeFrame(raw);
    if (!frame) return;
    this.latestFrame = frame;
    const tel = frame.telemetry || {};
    const iv = tel.interventions || {};

    if (typeof iv.surprise_gate === "boolean") this.localToggles.surprise_gate = iv.surprise_gate;
    if (typeof iv.chiral_pacemaker === "boolean") this.localToggles.chiral_pacemaker = iv.chiral_pacemaker;
    if (typeof iv.ep_enabled === "boolean") this.localToggles.ep_enabled = iv.ep_enabled;
    if (typeof tel.starvation_enabled === "boolean") this.localToggles.starvation = tel.starvation_enabled;
    if (typeof tel.auto_respawn_keep_memory === "boolean") this.localToggles.auto_respawn = tel.auto_respawn_keep_memory;
    this._syncToggles();

    if (this.presetSelect && tel.preset && this.presetSelect.value !== tel.preset && document.activeElement !== this.presetSelect) {
      this.presetSelect.value = tel.preset;
    }
    const pMode = String(iv.portal_coupling_mode ?? tel.multifloor?.portal_coupling_mode ?? "full");
    if (this.portalModeSelect) {
      if (this.portalModeSelect.value !== pMode && document.activeElement !== this.portalModeSelect) {
        this.portalModeSelect.value = pMode;
      }
      this.portalModeSelect.classList.toggle("ablated", pMode !== "full");
    }
    const wMode = String(iv.w_seq_mode ?? tel.w_seq?.mode ?? "directed_partitioned");
    if (this.wseqModeSelect) {
      if (this.wseqModeSelect.value !== wMode && document.activeElement !== this.wseqModeSelect) {
        this.wseqModeSelect.value = wMode;
      }
      this.wseqModeSelect.classList.toggle("ablated", wMode !== "directed_partitioned");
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
      this.sourcePill.textContent = isRep ? "REPLAY · d423" : "LIVE · d423";
      this.sourcePill.classList.toggle("replay-active", isRep);
    }
    if (this.mazePill) {
      const gn = Number(tel.maze_grid_n ?? frame.world?.maze_grid_n ?? 6);
      const iw = Number(tel.interior_walls ?? frame.world?.interior_wall_count ?? 25);
      this.mazePill.textContent = `${gn}×${gn} · ${iw}w`;
    }
    const actFl = Number(tel.active_floor ?? 0);
    const nCarved = Number(tel.n_carved ?? 1);
    if (this.floorPill) {
      this.floorPill.textContent = `F${actFl} · ${nCarved}/6 FLR`;
      this.floorPill.className = `pill pill-floor fl-${Math.min(3, actFl)}`;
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
    setTxt("hud-viability", Number(tel.viability ?? 1.70).toFixed(2));
    setTxt("hud-captures", `${Number(tel.goal_captures ?? 0) + Number(tel.nutrient_captures ?? 0)}/${Number(tel.toxin_hits ?? 0)}`);
    setTxt("hud-node-count", String(frame.nodes.length));
    setTxt("hud-edge-count", String(frame.edges.length));

    const lifeNum = Number(tel.life_number ?? 1);
    const lCap = tel.life_first_capture_step;
    const l1Cap = tel.life1_capture_step;
    let lifeTxt = `#${lifeNum}`;
    if (lCap != null && l1Cap != null && lifeNum >= 2) lifeTxt = `#${lifeNum} (${lCap}/${l1Cap}t)`;
    else if (lCap != null) lifeTxt = `#${lifeNum} (${lCap}t)`;
    setTxt("tel-life", lifeTxt);
    setTxt("tel-floor", `F${actFl} (${nCarved}/6)`);
    setTxt("tel-step", String(tel.step ?? 0));
    setTxt("tel-portals", `${Number(tel.multifloor?.n_active_portals ?? 0)} · ${fmtSigned(tel.multifloor?.portal_flux_in ?? 0, 2)}`);
    setTxt("tel-capital", Number(tel.coherence_capital?.capital_c ?? 0).toFixed(2));
    setTxt("tel-wseq", `${Number(tel.w_seq?.floor0_fro ?? 0).toFixed(2)}/${Number(tel.w_seq?.asymmetry_ratio ?? 0).toFixed(2)}`);
    setTxt("tel-surp", `${Number(tel.surprise_gate?.gate_openings ?? 0)}/${Number(tel.w_seq?.local_depressions ?? 0)}`);
    setTxt("tel-chiral", `${Number(tel.chiral_ring?.i_chiral ?? 0).toFixed(2)}/${Number(tel.capital_budget?.capital_sq ?? 0).toFixed(2)}`);
    setTxt("tel-inv", `${Number(tel.lyapunov_violations ?? 0)}v/${Number(tel.wall_crossings ?? 0)}x ${tel.ep_invariant_ok === false ? "ERR" : "OK"}`);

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
  new DarkfieldMultiStoryApp(initial);
}
await boot();
