import { DarkfieldStrategicPetri } from "/petri.js";
import { Brain3D } from "/shared/js/brain3d.js";

const TOOL_HINTS = {
  move_goal: "Tool: Move Goal · Click dish to relocate Golden Goal · Scroll: Zoom · Right-Drag: Pan",
  place_nutrient: "Tool: + Nutrient · Click inside dish to seed a Green Nutrient spore colony",
  place_toxin: "Tool: + Toxin · Click inside dish to place a Red Toxin hazard pocket",
  draw_wall: "Tool: Draw Wall · Click & drag inside dish to sketch a biofilm maze wall (64-wall cap)",
  erase_wall: "Tool: Erase Wall · Click any maze wall to punch a live Tolman shortcut gap",
  flip_colony: "Tool: Flip Orb · Click a Nutrient or Toxin orb to invert its metabolic polarity",
};

const PROTO_COLORS = ["#ffd166", "#34f5a8", "#ff4d7d", "#48e5ff"];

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
    organism_id: raw.organism_id || raw.telemetry?.organism_id || "d422_causal_nonabelian_organism",
    source_mode: raw.source_mode || raw.telemetry?.source_mode || "live",
    nodes: Array.isArray(raw.nodes) ? raw.nodes : [],
    edges: Array.isArray(raw.edges) ? raw.edges : [],
    constellations: raw.constellations || { active_type: "none", node_ids: [], intensity: 0 },
    world: raw.world !== undefined ? raw.world : raw.dish || null,
    telemetry: raw.telemetry || {},
    replay: raw.replay || raw.telemetry?.replay || { active: false, index: 0, total: 0 },
  };
}

function drawBlochDial(canvas, spinor) {
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  if (!ctx) return;
  const w = canvas.width, h = canvas.height;
  const cx = w * 0.5, cy = h * 0.5, r = Math.min(w, h) * 0.40;
  ctx.clearRect(0, 0, w, h);

  const isU1 = Boolean(spinor?.use_abelian_u1_twin);
  const bloch = Array.isArray(spinor?.bloch) && spinor.bloch.length === 3 ? spinor.bloch : [0, 0, 1];
  const wPol = Array.isArray(spinor?.w_pol) && spinor.w_pol.length === 3 ? spinor.w_pol : [0, 0, 0];

  // Outer Bloch sphere outline
  ctx.beginPath();
  ctx.arc(cx, cy, r, 0, Math.PI * 2);
  ctx.strokeStyle = isU1 ? "rgba(255, 77, 125, 0.48)" : "rgba(72, 229, 255, 0.42)";
  ctx.lineWidth = 1.2;
  ctx.stroke();

  // Equator ellipse (projected 3D xy-plane)
  ctx.beginPath();
  ctx.ellipse(cx, cy, r, r * 0.36, 0, 0, Math.PI * 2);
  ctx.strokeStyle = "rgba(130, 175, 230, 0.25)";
  ctx.lineWidth = 0.9;
  ctx.stroke();

  // North-south z-axis
  ctx.beginPath();
  ctx.moveTo(cx, cy - r);
  ctx.lineTo(cx, cy + r);
  ctx.strokeStyle = "rgba(130, 175, 230, 0.20)";
  ctx.stroke();

  // Project 3D Bloch vector (bx, by, bz) -> 2D disk
  const proj = (v) => [
    cx + (Number(v[0]) * 0.86 + Number(v[1]) * 0.34) * r,
    cy - (Number(v[2]) * 0.88 - Number(v[1]) * 0.30) * r,
  ];

  // W_pol readout operator axis (gold dashed)
  const wMag = Math.hypot(wPol[0], wPol[1], wPol[2]);
  if (wMag > 0.05) {
    const wn = [wPol[0] / wMag, wPol[1] / wMag, wPol[2] / wMag];
    const [wx, wy] = proj(wn);
    ctx.save();
    ctx.setLineDash([2, 2]);
    ctx.beginPath();
    ctx.moveTo(cx, cy);
    ctx.lineTo(wx, wy);
    ctx.strokeStyle = "rgba(255, 209, 102, 0.85)";
    ctx.lineWidth = 1.2;
    ctx.stroke();
    ctx.restore();
  }

  // Live spinor Bloch vector |psi_spin>
  const [px, py] = proj(bloch);
  ctx.beginPath();
  ctx.moveTo(cx, cy);
  ctx.lineTo(px, py);
  ctx.strokeStyle = isU1 ? "#ff6b8f" : "#48e5ff";
  ctx.lineWidth = 2.0;
  ctx.stroke();

  ctx.beginPath();
  ctx.arc(px, py, 3.0, 0, Math.PI * 2);
  ctx.fillStyle = isU1 ? "#ff98b2" : "#8cf5ff";
  ctx.fill();
}

function drawProtoDial(canvas, proto) {
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  if (!ctx) return;
  const w = canvas.width, h = canvas.height;
  const cx = w * 0.5, cy = h * 0.5, r = Math.min(w, h) * 0.40;
  ctx.clearRect(0, 0, w, h);

  // Unit circle & Re (Valence) / Im (Causal Key) quadrature axes
  ctx.beginPath();
  ctx.arc(cx, cy, r, 0, Math.PI * 2);
  ctx.strokeStyle = "rgba(34, 243, 214, 0.34)";
  ctx.lineWidth = 1.2;
  ctx.stroke();

  ctx.beginPath();
  ctx.moveTo(cx - r, cy); ctx.lineTo(cx + r, cy);
  ctx.moveTo(cx, cy - r); ctx.lineTo(cx, cy + r);
  ctx.strokeStyle = "rgba(130, 175, 230, 0.22)";
  ctx.lineWidth = 0.8;
  ctx.stroke();

  const mouthCh = Array.isArray(proto?.mouth_channels) ? proto.mouth_channels : [];
  const earCh = Array.isArray(proto?.ear_channels) ? proto.ear_channels : [];

  for (let b = 0; b < 4; b++) {
    const col = PROTO_COLORS[b % 4];
    const mc = mouthCh[b];
    if (mc && Number(mc.amp) > 0.03) {
      const mx = cx + Number(mc.re) * r;
      const my = cy - Number(mc.im) * r;
      ctx.beginPath();
      ctx.moveTo(cx, cy);
      ctx.lineTo(mx, my);
      ctx.strokeStyle = col;
      ctx.lineWidth = 1.7;
      ctx.stroke();
      ctx.beginPath();
      ctx.arc(mx, my, 2.3, 0, Math.PI * 2);
      ctx.fillStyle = col;
      ctx.fill();
    }
    const ec = earCh[b];
    if (ec && Number(ec.amp) > 0.03) {
      const ex = cx + Number(ec.re) * r;
      const ey = cy - Number(ec.im) * r;
      ctx.beginPath();
      ctx.arc(ex, ey, 3.2, 0, Math.PI * 2);
      ctx.strokeStyle = col;
      ctx.lineWidth = 1.2;
      ctx.stroke();
    }
  }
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

class DarkfieldStrategicApp {
  constructor(initialFrame = null) {
    this.ws = null;
    this.pendingCmds = [];
    this.latestFrame = null;
    this._pendingRawFrame = null;
    this._lastJson = null;
    this.localToggles = {
      causal_subgoal: true,
      time_cells: true,
      use_abelian_u1_twin: false,
      portal_masked: false,
      mouth_enabled: true,
      ear_enabled: true,
      surprise_gate: true,
      chiral_pacemaker: true,
      ep_enabled: true,
      starvation: true,
      auto_respawn: true,
    };

    this.connPill = document.getElementById("conn-pill");
    this.sourcePill = document.getElementById("source-pill");
    this.mazePill = document.getElementById("maze-pill");
    this.sheetPill = document.getElementById("sheet-pill");
    this.bytesPill = document.getElementById("bytes-pill");
    this.starvePill = document.getElementById("starve-pill");
    this.dishModeBadge = document.getElementById("dish-mode-badge");
    this.constBadge = document.getElementById("constellation-badge");
    this.speedReadout = document.getElementById("speed-readout");
    this.speedInput = document.querySelector('input[data-cmd="set_speed"]');
    this.presetSelect = document.getElementById("preset-select");
    this.scrubInput = document.querySelector('input[data-action="replay-scrub"]');
    this.replayCounter = document.getElementById("replay-counter");
    this.doorBtn = document.getElementById("btn-toggle-door");

    this.causalBtn = document.querySelector('button[data-cmd="set_causal_subgoal"]');
    this.tcBtn = document.querySelector('button[data-cmd="set_time_cells"]');
    this.su2Btn = document.getElementById("btn-su2-twin");
    this.maskedBtn = document.getElementById("btn-portal-masked");
    this.mouthBtn = document.querySelector('button[data-cmd="set_mouth_enabled"]');
    this.earBtn = document.querySelector('button[data-cmd="set_ear_enabled"]');
    this.surpBtn = document.querySelector('button[data-cmd="set_surprise_gate"]');
    this.chiralBtn = document.querySelector('button[data-cmd="set_chiral_pacemaker"]');
    this.epBtn = document.querySelector('button[data-cmd="set_ep_enabled"]');
    this.starveBtn = document.getElementById("btn-starvation");
    this.respawnBtn = document.getElementById("btn-auto-respawn");
    this.headBtn = document.getElementById("btn-head-map");
    this.headLegend = document.getElementById("head-legend");
    this.hintEl = document.getElementById("microscope-hint");

    this.blochCanvas = document.getElementById("bloch-dial");
    this.protoCanvas = document.getElementById("proto-dial");
    this.chiralCanvas = document.getElementById("chiral-wheel");
    this.streamList = document.getElementById("mind-stream-list");
    this.streamSub = document.getElementById("stream-status-sub");

    this._streamState = {
      step: null, life: 1, mode: null, goal: null, nutrient: null, toxin: null,
      keyAct: 0, doorOpen: false, patchHarv: 0, patchPrem: 0, starved: false,
      byteCount: 0, gateOpens: 0, relocs: 0, polFlip: false, mouthCnt: 0,
    };

    this.petriView = new DarkfieldStrategicPetri(
      document.getElementById("petri-canvas"),
      (cmdObj) => this.sendCommand(cmdObj),
      document.getElementById("microscope-hud")
    );
    this.brain3d = new Brain3D(document.getElementById("brain-stage"));
    window.__darkfieldStrategicApp = this;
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
      cmd === "pause" || cmd === "resume" || cmd === "new_trial" ||
      cmd === "kill_restart_bytes" || cmd === "relocate_goal" ||
      cmd === "toggle_door" || cmd === "relock_door" ||
      cmd === "flip_polarity" || cmd === "broadcast_mouth"
    ) {
      this.sendCommand({ cmd });
    } else if (cmd === "new_maze") {
      this._clearStream();
      this.sendCommand({ cmd: "new_maze" });
    } else if (cmd === "step") {
      this.sendCommand({ cmd: "step", n: 1 });
    } else if (cmd === "reset") {
      this.localToggles.causal_subgoal = true;
      this.localToggles.time_cells = true;
      this.localToggles.use_abelian_u1_twin = false;
      this.localToggles.portal_masked = false;
      this.localToggles.mouth_enabled = true;
      this.localToggles.ear_enabled = true;
      this.localToggles.surprise_gate = true;
      this.localToggles.chiral_pacemaker = true;
      this.localToggles.ep_enabled = true;
      this._syncToggles();
      this._clearStream();
      this.sendCommand({ cmd: "reset" });
    } else if (cmd === "set_causal_subgoal") {
      this.localToggles.causal_subgoal = !this.localToggles.causal_subgoal;
      this._syncToggles();
      this.sendCommand({ cmd, enabled: this.localToggles.causal_subgoal });
    } else if (cmd === "set_time_cells") {
      this.localToggles.time_cells = !this.localToggles.time_cells;
      this._syncToggles();
      this.sendCommand({ cmd, enabled: this.localToggles.time_cells });
    } else if (cmd === "set_abelian_u1_twin") {
      this.localToggles.use_abelian_u1_twin = !this.localToggles.use_abelian_u1_twin;
      this._syncToggles();
      this.sendCommand({ cmd, enabled: this.localToggles.use_abelian_u1_twin });
    } else if (cmd === "set_portal_masked") {
      this.localToggles.portal_masked = !this.localToggles.portal_masked;
      this._syncToggles();
      this.sendCommand({ cmd, enabled: this.localToggles.portal_masked });
    } else if (cmd === "set_mouth_enabled") {
      this.localToggles.mouth_enabled = !this.localToggles.mouth_enabled;
      this._syncToggles();
      this.sendCommand({ cmd, enabled: this.localToggles.mouth_enabled });
    } else if (cmd === "set_ear_enabled") {
      this.localToggles.ear_enabled = !this.localToggles.ear_enabled;
      this._syncToggles();
      this.sendCommand({ cmd, enabled: this.localToggles.ear_enabled });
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
    if (this.causalBtn) this.causalBtn.setAttribute("aria-pressed", String(Boolean(this.localToggles.causal_subgoal)));
    if (this.tcBtn) this.tcBtn.setAttribute("aria-pressed", String(Boolean(this.localToggles.time_cells)));
    if (this.su2Btn) {
      const isSU2 = !this.localToggles.use_abelian_u1_twin;
      this.su2Btn.setAttribute("aria-pressed", String(isSU2));
      this.su2Btn.textContent = isSU2 ? "SU(2)" : "U(1)";
    }
    if (this.maskedBtn) this.maskedBtn.setAttribute("aria-pressed", String(Boolean(this.localToggles.portal_masked)));
    if (this.mouthBtn) this.mouthBtn.setAttribute("aria-pressed", String(Boolean(this.localToggles.mouth_enabled)));
    if (this.earBtn) this.earBtn.setAttribute("aria-pressed", String(Boolean(this.localToggles.ear_enabled)));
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
      keyAct: 0, doorOpen: false, patchHarv: 0, patchPrem: 0, starved: false,
      byteCount: 0, gateOpens: 0, relocs: 0, polFlip: false, mouthCnt: 0,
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
    const keyAct = Number(tel.key_activations ?? 0);
    const doorOpen = Boolean(tel.door_open);
    const patchHarv = Number(tel.patch_harvests ?? 0);
    const patchPrem = Number(tel.premature_visits ?? 0);
    const starved = Boolean(tel.starved);
    const byteCount = Number(tel.byte_restart_count ?? 0);
    const gateOpens = Number(tel.surprise_gate?.gate_openings ?? 0);
    const relocs = Number(tel.surprise_gate?.relocations_count ?? 0);
    const polFlip = Boolean(tel.polarity_flipped);
    const mouthCnt = Number(tel.proto_language?.broadcast_count ?? 0);
    let st = this._streamState;

    if (st.step !== null && step < st.step) {
      this._clearStream();
      st = this._streamState;
    }
    if (
      st.step === step && st.life === life && st.byteCount === byteCount &&
      st.relocs === relocs && st.polFlip === polFlip && st.doorOpen === doorOpen &&
      st.mouthCnt === mouthCnt
    ) return;

    if (this.streamSub) {
      this.streamSub.textContent = starved
        ? "STARVED · RESPAWN"
        : tel.surprise_gate?.gate_flashed
        ? "SURPRISE GATE OPEN!"
        : doorOpen
        ? "S1 DOOR OPEN · 56²"
        : mode === "act"
        ? "ACT GLIDE · S0 LOCK"
        : "DIFFRACT · 56² ATLAS";
    }

    if (st.step === null) {
      const gn = Number(tel.maze_grid_n ?? 7);
      const iw = Number(tel.interior_walls ?? 33);
      this._pushStream(
        "STAGE 6",
        "tag-learn",
        `${gn}×${gn} Strategic Labyrinth (${iw} interior walls, preset=${tel.preset || "?"}, seed=${tel.seed ?? "?"})`,
        tVal
      );
    } else {
      if (byteCount > st.byteCount) {
        const kb = fmtBytes(tel.byte_restart_payload_bytes);
        this._pushStream(
          "R3 BYTES",
          "tag-bytes",
          `Killed live instance & reborn from ${tel.byte_restart_payload_bytes} B (${kb}, sha=${tel.byte_restart_sha || "?"}) — dual-sheet Atlas + C_causal + TimeCells + SU(2) intact!`,
          tVal
        );
      } else if (life > st.life) {
        this._pushStream(
          `LIFE #${life}`,
          "tag-learn",
          `Respawned at Start KEEPING learned geometry & couplings (Door re-locked -> S0)`,
          tVal
        );
      }
      if (keyAct > st.keyAct) {
        this._pushStream(
          "KEY -> S1",
          "tag-causal",
          `Zero-reward Causal Key Switch triggered! Door unlocked (S0 -> S1) & causal bridge trace armed.`,
          tVal
        );
      } else if (doorOpen !== st.doorOpen) {
        this._pushStream(
          doorOpen ? "DOOR OPEN" : "DOOR LOCK",
          "tag-causal",
          doorOpen ? "Chamber door opened -> active sheet switched S0 -> S1" : "Chamber door re-locked -> active sheet S0",
          tVal
        );
      }
      if (mouthCnt > st.mouthCnt) {
        const ch = tel.proto_language?.captured_channels || [];
        const desc = ch.map((c) => `${c.role}:${fmtSigned(c.re, 2)}${fmtSigned(c.im, 2)}i`).join(" ");
        this._pushStream(
          "MOUTH 64B",
          "tag-causal",
          `Captured 64-byte 4-ch phase-coded wave (sha=${tel.proto_language?.broadcast_sha || "?"}): ${desc}`,
          tVal
        );
      }
      if (relocs > st.relocs) {
        this._pushStream(
          "RELOCATE",
          "tag-surp",
          `Hidden Golden Goal relocated to opposite corner — watch Surprise Gate extinguish stale memory peak!`,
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
          `Continuous-ODE Surprise Gate fired (#${gateOpens})! Stale phantom food peak extinguished.`,
          tVal
        );
      }
      if (patchHarv > st.patchHarv) {
        this._pushStream("HARVEST +", "tag-nutrient", `+0.55 Mature Periodic Patch harvested · 8-band ρ=2.0 Time Cells reset & EP updated`, tVal);
      }
      if (patchPrem > st.patchPrem) {
        this._pushStream("EARLY −", "tag-toxin", `-0.22 Premature Patch visit · Boltzmann Time-Cell EP depressing fast premature bands`, tVal);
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
        this._pushStream("SPORE +", "tag-nutrient", `+0.36 Nutrient absorbed · ±β EP reinforcing bank under Σ|C|² budget`, tVal);
      }
      if (tHit > st.toxin) {
        this._pushStream("TOXIN −", "tag-toxin", `Toxin shock · ±β EP engraving negative absorption sink`, tVal);
      }
      if (starved && !st.starved) {
        this._pushStream("STARVED", "tag-toxin", `Viability hit 0.00 · dissolving (learned memory preserved on respawn)`, tVal);
      }
    }
    st.step = step; st.life = life; st.mode = mode;
    st.goal = gCap; st.nutrient = nCap; st.toxin = tHit;
    st.keyAct = keyAct; st.doorOpen = doorOpen;
    st.patchHarv = patchHarv; st.patchPrem = patchPrem; st.starved = starved;
    st.byteCount = byteCount; st.gateOpens = gateOpens;
    st.relocs = relocs; st.polFlip = polFlip; st.mouthCnt = mouthCnt;
  }

  sendCommand(obj) {
    const tVal = Number(this.latestFrame?.telemetry?.t ?? 0);
    if (obj?.cmd === "add_wall") this._pushStream("WALL +", "tag-cmd", `Sketched biofilm wall (${obj.x1},${obj.y1})→(${obj.x2},${obj.y2})`, tVal);
    if (obj?.cmd === "erase_wall") this._pushStream("GAP", "tag-cmd", `Erased wall near (${obj.x}, ${obj.y})`, tVal);
    if (obj?.cmd === "place_nutrient") this._pushStream("SEED +", "tag-nutrient", `Placed Green Nutrient at (${obj.x}, ${obj.y})`, tVal);
    if (obj?.cmd === "place_toxin") this._pushStream("HAZARD +", "tag-toxin", `Placed Red Toxin at (${obj.x}, ${obj.y})`, tVal);
    if (obj?.cmd === "set_preset") this._pushStream("MAZE", "tag-cmd", `Switched preset → ${obj.preset}`, tVal);
    if (obj?.cmd === "new_maze") this._pushStream("NEW MAZE", "tag-cmd", `Generated fresh Stage 6 labyrinth seed`, tVal);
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

    // 1. Organ 2: 8-Band BellTransport Time-Cell Equalizer (rho = 2.0) + Periodic Patch Maturity
    const tc = tel.time_cells || {};
    const bands = Array.isArray(tc.bands) ? tc.bands : [];
    for (let b = 0; b < 8; b++) {
      const info = bands[b] || {};
      const fillEl = document.getElementById(`tc-fill-${b}`);
      const cmpEl = document.getElementById(`tc-cmp-${b}`);
      const pctA = Math.round(Math.max(0, Math.min(1, Number(info.activity || 0))) * 100);
      const pctC = Math.round(Math.max(0, Math.min(1, Number(info.comp_prob || 0))) * 88);
      if (fillEl) fillEl.style.height = `${pctA}%`;
      if (cmpEl) {
        cmpEl.style.bottom = `${pctC}%`;
        cmpEl.style.opacity = pctA > 2 ? "0.95" : "0.18";
      }
    }
    setTxt("hud-tc-stat", `H:${Number(tc.patch_harvests ?? 0)} P:${Number(tc.premature_visits ?? 0)}`);
    const patches = Array.isArray(tc.patches) ? tc.patches : [];
    for (let p = 0; p < 2; p++) {
      const pt = patches[p] || null;
      const bar = document.getElementById(`bar-patch-${p}`);
      if (pt) {
        const mat = Math.max(0, Math.min(1, Number(pt.maturity ?? 0)));
        if (bar) {
          bar.style.width = `${Math.round(mat * 100)}%`;
          bar.classList.toggle("ready", Boolean(pt.ready));
        }
        setTxt(`lbl-patch-${p}`, `T${pt.refill_period}`);
        setTxt(`val-patch-${p}`, pt.ready ? "RDY" : `${Math.round(mat * 100)}%`);
      } else {
        if (bar) {
          bar.style.width = "0%";
          bar.classList.remove("ready");
        }
        setTxt(`lbl-patch-${p}`, p === 0 ? "PA" : "PB");
        setTxt(`val-patch-${p}`, "—");
      }
    }

    // 2. Organ 3: SU(2) Spinor Bloch Vector & Active-Questioning q-hat Coherence Gauge
    const sp = tel.su2_spinor || {};
    const uPol = Number(sp.u_pol ?? 0);
    const qHat = Number(sp.q_hat ?? 0);
    const isU1 = Boolean(sp.use_abelian_u1_twin);
    const isMasked = Boolean(sp.portal_masked);
    setTxt("val-upol", fmtSigned(uPol, 2));
    setTxt("val-qhat", qHat.toFixed(2));
    const barQ = document.getElementById("bar-qhat");
    if (barQ) barQ.style.width = `${Math.round(Math.max(0, Math.min(1, qHat)) * 100)}%`;
    const spBadge = document.getElementById("spinor-mode-badge");
    if (spBadge) {
      spBadge.textContent = isU1 ? "U(1) ABEL" : isMasked ? "MASKED" : "CLEAR";
      spBadge.classList.toggle("abelian", isU1);
      spBadge.classList.toggle("masked", !isU1 && isMasked);
    }
    const qAct = document.getElementById("val-q-act");
    if (qAct) {
      const actStr = String(sp.action_state || "STANDBY");
      qAct.textContent = actStr === "STANDBY" ? "IDLE" : actStr;
      qAct.classList.toggle("probe", actStr === "PROBE");
      qAct.classList.toggle("rush", actStr === "RUSH" || actStr.startsWith("COMMIT"));
    }
    setTxt("val-seq-lbl", String(sp.portal_seq_label || "α→β"));
    setTxt("val-portal-acc", `${Number(sp.trials_correct ?? 0)}/${Number(sp.trials_done ?? 0)}`);
    drawBlochDial(this.blochCanvas, sp);

    // 3. Organ 4: 4-Channel MOUTH / EAR Phase-Coded Proto-Language Phasor Dial (64 B)
    const pl = tel.proto_language || {};
    setTxt("val-mnorm", Number(pl.mouth_norm ?? 0).toFixed(2));
    setTxt("val-enorm", Number(pl.ear_norm ?? 0).toFixed(2));
    const bCnt = Number(pl.broadcast_count ?? 0);
    setTxt("val-psrc", `${Number(pl.bytes_per_wave ?? 64)}B · ${pl.broadcast_sha ? pl.broadcast_sha.slice(0, 6) : `#${bCnt}`}`);
    const pBadge = document.getElementById("proto-badge");
    if (pBadge) {
      const src = String(pl.ear_source || "silent").toUpperCase();
      pBadge.textContent = pl.mouth_enabled === false ? "SEVERED" : src === "VETERAN" ? "EAR:VET" : src === "LIVE_MOUTH" ? "CAST ON" : bCnt > 0 ? `CAST #${bCnt}` : "64B READY";
      pBadge.classList.toggle("live-ear", src === "VETERAN" || src === "LIVE_MOUTH" || Boolean(pl.flash));
      pBadge.classList.toggle("abelian", pl.mouth_enabled === false);
    }
    const cardProto = document.getElementById("card-proto");
    if (cardProto) cardProto.classList.toggle("proto-flash", Boolean(pl.flash));
    drawProtoDial(this.protoCanvas, pl);

    // 4. Organ 1 Causal Subgoal Bridge + Surprise Gate Meter
    const cb = tel.causal_bridge || {};
    const sg = tel.surprise_gate || {};
    const cPeak = Number(cb.c_effective_peak ?? 0);
    const fSurp = Number(sg.food_surp ?? 0);
    const fConf = Number(sg.food_conf ?? 0);
    const gOpens = Number(sg.gate_openings ?? 0);
    const gFlash = Boolean(sg.gate_flashed);
    const dOpen = Boolean(cb.door_open);
    const barC = document.getElementById("bar-causal");
    const barSurp = document.getElementById("bar-surp");
    const barConf = document.getElementById("bar-conf");
    if (barC) barC.style.width = `${Math.round(Math.min(1, cPeak / 1.5) * 100)}%`;
    if (barSurp) barSurp.style.width = `${Math.round(Math.min(1, fSurp / 1.4) * 100)}%`;
    if (barConf) barConf.style.width = `${Math.round(Math.min(1, fConf) * 100)}%`;
    setTxt("val-causal", cPeak.toFixed(2));
    setTxt("val-surp", fSurp.toFixed(2));
    setTxt("val-conf", fConf.toFixed(2));
    const gateBadge = document.getElementById("gate-flash-badge");
    const cardSurp = document.getElementById("card-surprise");
    if (gateBadge) {
      gateBadge.textContent = gFlash ? `GATE! · ${gOpens}` : dOpen ? `S1 OPEN · ${gOpens}` : `S0 LOCK · ${gOpens}`;
      gateBadge.classList.toggle("flashing", gFlash);
      gateBadge.classList.toggle("door-open", !gFlash && dOpen);
    }
    if (cardSurp) cardSurp.classList.toggle("gate-open", gFlash);

    // 5. 8-Node Chiral Ring Wheel + W_seq
    const cr = tel.chiral_ring || {};
    const ws = tel.w_seq || {};
    setTxt("val-chiral", Number(cr.i_chiral ?? 0).toFixed(2));
    setTxt("val-chiral-min", Number(cr.min_i_chiral ?? 0).toFixed(2));
    setTxt("val-wseq", Number(ws.fro_norm ?? 0).toFixed(2));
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
    setTxt("val-key", Number(lv.key ?? 0).toFixed(2));
    setTxt("val-pol-flag", `${tel.polarity_flipped ? "FLIP" : "STD"} · ${Math.round(ratio * 100)}%`);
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

    if (typeof iv.causal_subgoal === "boolean") this.localToggles.causal_subgoal = iv.causal_subgoal;
    if (typeof iv.time_cells === "boolean") this.localToggles.time_cells = iv.time_cells;
    if (typeof iv.use_abelian_u1_twin === "boolean") this.localToggles.use_abelian_u1_twin = iv.use_abelian_u1_twin;
    if (typeof iv.portal_masked === "boolean") this.localToggles.portal_masked = iv.portal_masked;
    if (typeof iv.mouth_enabled === "boolean") this.localToggles.mouth_enabled = iv.mouth_enabled;
    if (typeof iv.ear_enabled === "boolean") this.localToggles.ear_enabled = iv.ear_enabled;
    if (typeof iv.surprise_gate === "boolean") this.localToggles.surprise_gate = iv.surprise_gate;
    if (typeof iv.chiral_pacemaker === "boolean") this.localToggles.chiral_pacemaker = iv.chiral_pacemaker;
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
      this.sourcePill.textContent = isRep ? "REPLAY · d422" : "LIVE · d422";
      this.sourcePill.classList.toggle("replay-active", isRep);
    }
    if (this.mazePill) {
      const gn = Number(tel.maze_grid_n ?? frame.world?.maze_grid_n ?? 7);
      const iw = Number(tel.interior_walls ?? frame.world?.interior_wall_count ?? 33);
      this.mazePill.textContent = `${gn}×${gn} · ${iw}w`;
    }
    const doorOpen = Boolean(tel.door_open);
    if (this.sheetPill) {
      this.sheetPill.textContent = doorOpen ? "S1 OPEN" : "S0 LOCKED";
      this.sheetPill.classList.toggle("open", doorOpen);
      this.sheetPill.classList.toggle("locked", !doorOpen);
    }
    if (this.doorBtn) {
      this.doorBtn.textContent = doorOpen ? "Relock Door" : "Toggle Door";
      this.doorBtn.classList.toggle("door-is-open", doorOpen);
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
    setTxt("hud-viability", Number(tel.viability ?? 1.65).toFixed(2));
    setTxt("hud-captures", `${Number(tel.goal_captures ?? 0) + Number(tel.nutrient_captures ?? 0) + Number(tel.patch_harvests ?? 0)}/${Number(tel.toxin_hits ?? 0) + Number(tel.premature_visits ?? 0)}`);
    setTxt("hud-node-count", String(frame.nodes.length));
    setTxt("hud-edge-count", String(frame.edges.length));

    const lifeNum = Number(tel.life_number ?? 1);
    const lCap = tel.life_first_capture_step;
    const l1Cap = tel.life1_capture_step;
    let lifeTxt = `#${lifeNum}`;
    if (lCap != null && l1Cap != null && lifeNum >= 2) lifeTxt = `#${lifeNum} (${lCap}/${l1Cap}t)`;
    else if (lCap != null) lifeTxt = `#${lifeNum} (${lCap}t)`;
    setTxt("tel-life", lifeTxt);
    setTxt("tel-sheet", doorOpen ? "S1 OPEN" : "S0 LOCK");
    setTxt("tel-step", String(tel.step ?? 0));
    setTxt("tel-slam-err", Number(tel.slam_pose_err ?? 0).toFixed(3));
    setTxt("tel-causal", `${Number(tel.causal_bridge?.c_effective_peak ?? 0).toFixed(2)}/${Number(tel.surprise_gate?.food_surp ?? 0).toFixed(2)}`);
    setTxt("tel-time", `${Number(tel.patch_harvests ?? 0)}/${Number(tel.premature_visits ?? 0)}`);
    setTxt("tel-su2", `${Number(tel.su2_spinor?.q_hat ?? 0).toFixed(3)}`);
    setTxt("tel-chiral", `${Number(tel.chiral_ring?.i_chiral ?? 0).toFixed(2)}/${Number(tel.capital_budget?.capital_sq ?? 0).toFixed(2)}`);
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
  new DarkfieldStrategicApp(initial);
}
await boot();
