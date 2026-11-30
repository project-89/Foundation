import { DarkfieldStage7BPetri } from "/petri.js";
import { Brain3D } from "/shared/js/brain3d.js";

const TOOL_HINTS = {
  move_goal: "Tool: Move Goal · Click dish to relocate Golden Goal · Scroll: Zoom · Right-Drag: Pan",
  place_nutrient: "Tool: + Nutrient · Click inside dish to seed a Green Nutrient spore colony",
  place_toxin: "Tool: + Toxin · Click inside dish to place a Red Toxin hazard pocket",
  draw_wall: "Tool: Draw Wall · Click & drag inside dish to sketch a biofilm maze wall (64-wall cap)",
  erase_wall: "Tool: Erase Wall · Click any maze wall to punch a live shortcut gap",
  flip_colony: "Tool: Flip Orb · Click a Nutrient or Toxin orb to invert its metabolic polarity",
};

const WSEQ_POOL_BADGE = {
  shared_pool_efficiency: "LOGIS",
  flat_additive: "FLAT",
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
    organism_id: raw.organism_id || raw.telemetry?.organism_id || "d426_stage7b_directional_chiral_obs",
    source_mode: raw.source_mode || raw.telemetry?.source_mode || "live",
    nodes: Array.isArray(raw.nodes) ? raw.nodes : [],
    edges: Array.isArray(raw.edges) ? raw.edges : [],
    constellations: raw.constellations || { active_type: "none", node_ids: [], intensity: 0 },
    world: raw.world !== undefined ? raw.world : raw.dish || null,
    telemetry: raw.telemetry || {},
    replay: raw.replay || raw.telemetry?.replay || { active: false, index: 0, total: 0 },
  };
}

function drawRegimeResonatorDial(canvas, mf) {
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  if (!ctx) return;
  const w = canvas.width, h = canvas.height;
  const cx = w * 0.5, cy = h * 0.5, r = Math.min(w, h) * 0.42;
  ctx.clearRect(0, 0, w, h);

  const actFl = Number(mf?.active_floor ?? 0);
  const flCols = ["#48e5ff", "#34f5a8", "#ffd166", "#ff6b8f", "#b68aff", "#7af588"];
  const lockCol = flCols[actFl % flCols.length];

  // Outer ring
  ctx.beginPath();
  ctx.arc(cx, cy, r, 0, Math.PI * 2);
  ctx.strokeStyle = "rgba(90, 150, 220, 0.34)";
  ctx.lineWidth = 1.2;
  ctx.stroke();

  // 1. Raw noisy regime_sig phasors (faint crimson/amber behind locked signal)
  const rawPh = Array.isArray(mf?.regime_sig_phases) && mf.regime_sig_phases.length === 8
    ? mf.regime_sig_phases : [0, 0, 0, 0, 0, 0, 0, 0];
  const rawAm = Array.isArray(mf?.regime_sig_amps) && mf.regime_sig_amps.length === 8
    ? mf.regime_sig_amps : [1, 0, 0, 0, 0, 0, 0, 0];

  for (let k = 0; k < 8; k++) {
    const a = Number(rawAm[k] || 0);
    if (a < 0.04) continue;
    const ph = Number(rawPh[k] || 0);
    const len = Math.min(1.0, a * 0.92) * r;
    ctx.beginPath();
    ctx.moveTo(cx, cy);
    ctx.lineTo(cx + Math.cos(ph) * len, cy - Math.sin(ph) * len);
    ctx.strokeStyle = "rgba(255, 110, 128, 0.48)";
    ctx.lineWidth = 1.0;
    ctx.stroke();
  }

  // 2. Phase-locked z_reg resonator phasors (bright floor color in front)
  const lockPh = Array.isArray(mf?.z_reg_phases) && mf.z_reg_phases.length === 8
    ? mf.z_reg_phases : rawPh;
  const lockAm = Array.isArray(mf?.z_reg_amps) && mf.z_reg_amps.length === 8
    ? mf.z_reg_amps : rawAm;

  for (let k = 0; k < 8; k++) {
    const a = Number(lockAm[k] || 0);
    if (a < 0.05) continue;
    const ph = Number(lockPh[k] || 0);
    const len = Math.min(1.0, a * 1.15) * r;
    const px = cx + Math.cos(ph) * len;
    const py = cy - Math.sin(ph) * len;
    ctx.beginPath();
    ctx.moveTo(cx, cy);
    ctx.lineTo(px, py);
    ctx.strokeStyle = lockCol;
    ctx.lineWidth = 1.5;
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(px, py, 1.8, 0, Math.PI * 2);
    ctx.fillStyle = lockCol;
    ctx.fill();
  }

  ctx.beginPath();
  ctx.arc(cx, cy, 2.2, 0, Math.PI * 2);
  ctx.fillStyle = "#ffffff";
  ctx.fill();
}

function drawNoveltyRadar(canvas, dn) {
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  if (!ctx) return;
  const w = canvas.width, h = canvas.height;
  const cx = w * 0.5, cy = h * 0.5, r = Math.min(w, h) * 0.42;
  ctx.clearRect(0, 0, w, h);

  const enabled = dn?.enabled !== false;
  const gains = Array.isArray(dn?.ray_gains) && dn.ray_gains.length === 8
    ? dn.ray_gains : [0, 0, 0, 0, 0, 0, 0, 0];
  const gradEgo = Array.isArray(dn?.grad_ego) && dn.grad_ego.length === 2
    ? dn.grad_ego : [0, 0];

  ctx.beginPath();
  ctx.arc(cx, cy, r, 0, Math.PI * 2);
  ctx.strokeStyle = enabled ? "rgba(158, 255, 66, 0.28)" : "rgba(130, 150, 185, 0.26)";
  ctx.lineWidth = 1.0;
  ctx.stroke();

  // 8-ray polygon
  ctx.beginPath();
  for (let k = 0; k < 8; k++) {
    const ang = (k / 8) * Math.PI * 2;
    const gNorm = Math.min(1.0, Math.max(0.12, Number(gains[k] || 0) / 0.50));
    const px = cx + Math.cos(ang) * r * gNorm;
    const py = cy - Math.sin(ang) * r * gNorm;
    if (k === 0) ctx.moveTo(px, py);
    else ctx.lineTo(px, py);
  }
  ctx.closePath();
  ctx.fillStyle = enabled ? "rgba(52, 245, 168, 0.22)" : "rgba(130, 150, 185, 0.14)";
  ctx.fill();
  ctx.strokeStyle = enabled ? "#9eff42" : "#7e8ea8";
  ctx.lineWidth = 1.1;
  ctx.stroke();

  // Prominent ∇_ego I_t arrow
  const gx = Number(gradEgo[0] || 0), gy = Number(gradEgo[1] || 0);
  const mag = Math.hypot(gx, gy);
  if (mag > 0.01) {
    const sc = Math.min(1.0, Math.tanh(mag * 2.5)) * r;
    const tx = cx + (gx / mag) * sc;
    const ty = cy - (gy / mag) * sc;
    ctx.beginPath();
    ctx.moveTo(cx, cy);
    ctx.lineTo(tx, ty);
    ctx.strokeStyle = enabled ? "#ffe566" : "#8f9eb8";
    ctx.lineWidth = 1.8;
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(tx, ty, 2.0, 0, Math.PI * 2);
    ctx.fillStyle = enabled ? "#ffe566" : "#8f9eb8";
    ctx.fill();
  }
}

function drawChiralWheel(canvas, cs) {
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  if (!ctx) return;
  const w = canvas.width, h = canvas.height;
  const cx = w * 0.5, cy = h * 0.5, rRing = Math.min(w, h) * 0.36;
  ctx.clearRect(0, 0, w, h);

  const symm = String(cs?.mode || "") === "symmetric_only";
  const inContact = Boolean(cs?.in_wall_contact);
  const iCur = Number(cs?.i_chiral ?? 0);
  const phases = Array.isArray(cs?.phases) && cs.phases.length === 8
    ? cs.phases : [0, 0.78, 1.57, 2.35, 3.14, 3.92, 4.71, 5.50];
  const amps = Array.isArray(cs?.amps) && cs.amps.length === 8
    ? cs.amps : [1, 1, 1, 1, 1, 1, 1, 1];

  ctx.beginPath();
  ctx.arc(cx, cy, rRing, 0, Math.PI * 2);
  ctx.strokeStyle = symm ? "rgba(255, 77, 125, 0.36)" : inContact ? "rgba(52, 245, 168, 0.65)" : "rgba(72, 229, 255, 0.34)";
  ctx.lineWidth = inContact ? 1.7 : 1.2;
  ctx.stroke();

  if (!symm && iCur > 0.05) {
    ctx.beginPath();
    const rot = phases[0] || 0;
    ctx.arc(cx, cy, rRing * 0.55, rot, rot + Math.PI * 1.35);
    ctx.strokeStyle = inContact ? "#34f5a8" : "rgba(72, 229, 255, 0.68)";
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
    ctx.arc(nx, ny, 2.0 + 0.8 * Math.min(1.0, amp), 0, Math.PI * 2);
    ctx.fillStyle = symm ? "#ff4d7d" : `hsl(${hue.toFixed(0)}, 92%, 66%)`;
    ctx.fill();
  }
}

class DarkfieldStage7BApp {
  constructor(initialFrame = null) {
    this.ws = null;
    this.pendingCmds = [];
    this.latestFrame = null;
    this._pendingRawFrame = null;
    this._lastJson = null;
    this.localToggles = {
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

    this.wseqPoolSelect = document.getElementById("wseq-pool-select");
    this.arbModeSelect = document.getElementById("arb-mode-select");
    this.novModeSelect = document.getElementById("nov-mode-select");
    this.chiralModeSelect = document.getElementById("chiral-mode-select");
    this.bankModeSelect = document.getElementById("bank-mode-select");
    this.resModeSelect = document.getElementById("res-mode-select");
    this.portalModeSelect = document.getElementById("portal-mode-select");

    this.scrubInput = document.querySelector('input[data-action="replay-scrub"]');
    this.replayCounter = document.getElementById("replay-counter");
    this.starveBtn = document.getElementById("btn-starvation");
    this.respawnBtn = document.getElementById("btn-auto-respawn");
    this.headBtn = document.getElementById("btn-head-map");
    this.novBtn = document.getElementById("btn-nov-overlay");
    this.headLegend = document.getElementById("head-legend");
    this.hintEl = document.getElementById("microscope-hint");

    this.regimeCanvas = document.getElementById("regime-dial");
    this.noveltyCanvas = document.getElementById("novelty-radar");
    this.chiralCanvas = document.getElementById("chiral-wheel");
    this.streamList = document.getElementById("mind-stream-list");
    this.streamSub = document.getElementById("stream-status-sub");

    this._streamState = {
      step: null, life: 1, mode: null, goal: null, nutrient: null, toxin: null,
      regime: 0, nCarved: 1, starved: false, byteCount: 0, gateOpens: 0,
      prunes: 0, relocs: 0, inContact: false,
    };

    this.petriView = new DarkfieldStage7BPetri(
      document.getElementById("petri-canvas"),
      (cmdObj) => this.sendCommand(cmdObj),
      document.getElementById("microscope-hud")
    );
    this.brain3d = new Brain3D(document.getElementById("brain-stage"));
    window.__darkfieldStage7BApp = this;
    window.__darkfieldMultiStoryApp = this;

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
        this._clearStream();
        this.sendCommand({ cmd: "set_preset", preset: String(this.presetSelect.value) });
      });
    }

    const bindSelect = (el, cmd) => {
      if (!el) return;
      el.addEventListener("change", () => {
        this.sendCommand({ cmd, mode: String(el.value) });
      });
    };
    bindSelect(this.wseqPoolSelect, "set_w_seq_pool_mode");
    bindSelect(this.arbModeSelect, "set_arbitration_mode");
    bindSelect(this.novModeSelect, "set_novelty_mode");
    bindSelect(this.chiralModeSelect, "set_chiral_mode");
    bindSelect(this.bankModeSelect, "set_bank_pool_mode");
    bindSelect(this.resModeSelect, "set_resonator_mode");
    bindSelect(this.portalModeSelect, "set_portal_mode");

    if (this.headBtn) {
      this.headBtn.addEventListener("click", () => {
        const on = this.petriView.toggleHeadMap();
        this.headBtn.setAttribute("aria-pressed", String(on));
        if (this.headLegend) this.headLegend.hidden = !on && !this.petriView.showNoveltyOverlay;
      });
    }
    if (this.novBtn) {
      this.novBtn.addEventListener("click", () => {
        const on = this.petriView.toggleNoveltyOverlay();
        this.novBtn.setAttribute("aria-pressed", String(on));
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
        followBtn.textContent = active ? "Following" : "Follow";
      });
    }
    const resetCamBtn = document.getElementById("btn-reset-cam");
    if (resetCamBtn) {
      resetCamBtn.addEventListener("click", () => {
        this.petriView.resetCamera();
        if (followBtn) {
          followBtn.setAttribute("aria-pressed", "false");
          followBtn.textContent = "Follow";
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
      this._clearStream();
      this.sendCommand({ cmd: "reset" });
    }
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
      regime: 0, nCarved: 1, starved: false, byteCount: 0, gateOpens: 0,
      prunes: 0, relocs: 0, inContact: false,
    };
    if (this.streamList) this.streamList.textContent = "";
  }

  _updateStream(frame) {
    const tel = frame.telemetry || {};
    const mf = tel.multifloor || {};
    const cs = tel.chiral_strategy || {};
    const ws = tel.w_seq || {};
    const step = Number(tel.step ?? 0);
    const life = Number(tel.life_number ?? 1);
    const tVal = Number(tel.t ?? step * 0.05);
    const mode = String(frame.world?.amoeba?.mode || tel.mode || "think");
    const gCap = Number(tel.goal_captures ?? 0);
    const nCap = Number(tel.nutrient_captures ?? 0);
    const tHit = Number(tel.toxin_hits ?? 0);
    const regime = Number(tel.current_regime ?? 0);
    const nCarved = Number(tel.n_carved ?? 1);
    const starved = Boolean(tel.starved);
    const byteCount = Number(tel.byte_restart_count ?? 0);
    const gateOpens = Number(tel.surprise_gate?.gate_openings ?? 0);
    const prunes = Number(ws.pruning_events ?? 0);
    const relocs = Number(tel.surprise_gate?.relocations_count ?? 0);
    const inContact = Boolean(cs.in_wall_contact);
    let st = this._streamState;

    if (st.step !== null && step < st.step) {
      this._clearStream();
      st = this._streamState;
    }
    if (st.step === step && st.life === life && st.byteCount === byteCount && st.relocs === relocs && st.regime === regime && st.nCarved === nCarved) return;

    if (this.streamSub) {
      this.streamSub.textContent = starved
        ? "STARVED · RESPAWN"
        : inContact
        ? `CHIRAL CONTACT · σ=${fmtSigned(cs.sigma_applied, 2)}`
        : mf.carve_flashed
        ? `CARVED FLOOR F${mf.active_floor}!`
        : mode === "act"
        ? `ACT · ∇I=${Number(tel.directional_novelty?.grad_mag ?? 0).toFixed(2)}`
        : `PRODUCT-PDE · F${mf.active_floor}`;
    }

    if (st.step === null) {
      this._pushStream(
        "STAGE 7B",
        "tag-learn",
        `${tel.preset_label || tel.preset || "?"} (${tel.interior_walls ?? 0} walls, seed=${tel.seed ?? "?"}) · Wave 12 Thms 1-3 active`,
        tVal
      );
    } else {
      if (byteCount > st.byteCount) {
        this._pushStream(
          "R3 BYTES",
          "tag-bytes",
          `Killed live instance & reborn from ${tel.byte_restart_payload_bytes} B (${fmtBytes(tel.byte_restart_payload_bytes)}, sha=${tel.byte_restart_sha || "?"}) — exact 0.0 round-trip!`,
          tVal
        );
      } else if (life > st.life) {
        this._pushStream(`LIFE #${life}`, "tag-learn", `Respawned keeping ${nCarved} floors, W_seq pool & chiral modes`, tVal);
      }
      if (nCarved > st.nCarved) {
        this._pushStream(`CARVE F${nCarved - 1}`, "tag-causal", `Phase-resonator carved Floor ${nCarved - 1} (${nCarved}/6) & stamped staircase γ_portal`, tVal);
      } else if (regime !== st.regime) {
        this._pushStream(`REGIME ${regime}`, "tag-causal", `Transition Regime ${st.regime} → ${regime} (|z_reg|=${Number(mf.resonator_coherence ?? 0).toFixed(2)}, F${mf.active_floor})`, tVal);
      }
      if (prunes > st.prunes) {
        this._pushStream("PRUNE", "tag-nov", `Logistic W_seq shared-pool pruned obsolete transitions (#${prunes}, λ=${Number(ws.lambda_sum ?? 0).toFixed(2)})`, tVal);
      }
      if (relocs > st.relocs) {
        this._pushStream("RELOCATE", "tag-surp", `World shift / Goal relocation (#${relocs}) — watch Hill gate g_nov & shared-pool reallocation!`, tVal);
      }
      if (gCap > st.goal) {
        this._pushStream("GOAL ★", "tag-goal", `Golden Goal captured! Viab ${Number(tel.viability ?? 0).toFixed(2)} · 2nd-Law margin +${Number(tel.coherence_capital?.thermo_margin_nats ?? 0).toFixed(2)} nats`, tVal);
      }
      if (nCap > st.nutrient) {
        this._pushStream("SPORE +", "tag-nutrient", `Nutrient captured · ±β EP updating shared cross-bank capital pool`, tVal);
      }
      if (tHit > st.toxin) {
        this._pushStream("TOXIN −", "tag-toxin", `Toxin shock · ±β EP engraving negative absorption sink`, tVal);
      }
      if (starved && !st.starved) {
        this._pushStream("STARVED", "tag-toxin", `Viability hit 0.00 · dissolving (memory preserved on respawn)`, tVal);
      }
    }
    st.step = step; st.life = life; st.mode = mode;
    st.goal = gCap; st.nutrient = nCap; st.toxin = tHit;
    st.regime = regime; st.nCarved = nCarved; st.starved = starved;
    st.byteCount = byteCount; st.gateOpens = gateOpens;
    st.prunes = prunes; st.relocs = relocs; st.inContact = inContact;
  }

  sendCommand(obj) {
    const tVal = Number(this.latestFrame?.telemetry?.t ?? 0);
    if (obj?.cmd === "set_preset") this._pushStream("PRESET", "tag-cmd", `Switched Stage 7B preset → ${obj.preset}`, tVal);
    if (obj?.cmd === "set_w_seq_pool_mode") this._pushStream("W_SEQ", "tag-cmd", `Habit pool → ${obj.mode}`, tVal);
    if (obj?.cmd === "set_arbitration_mode") this._pushStream("ARB", "tag-cmd", `Arbitration → ${obj.mode}`, tVal);
    if (obj?.cmd === "set_novelty_mode") this._pushStream("∇I_t", "tag-nov", `Novelty mode → ${obj.mode}`, tVal);
    if (obj?.cmd === "set_chiral_mode") this._pushStream("CHIRAL", "tag-cmd", `Chiral strategy → ${obj.mode}`, tVal);
    if (obj?.cmd === "set_bank_pool_mode") this._pushStream("BANK", "tag-cmd", `Cross-bank pool → ${obj.mode}`, tVal);
    if (obj?.cmd === "set_resonator_mode") this._pushStream("RESON", "tag-cmd", `Regime resonator → ${obj.mode}`, tVal);
    if (obj?.cmd === "set_portal_mode") this._pushStream("PORTAL", "tag-cmd", `Portal coupling → ${obj.mode}`, tVal);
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

    // 1. Multi-Story Floor Stack + Noisy Regime Phase-Resonator Dial
    const mf = tel.multifloor || {};
    const nCarved = Number(mf.n_carved ?? tel.n_carved ?? 1);
    const maxFl = Number(mf.max_floors ?? 6);
    const actFl = Number(mf.active_floor ?? tel.active_floor ?? 0);
    const nPortals = Number(mf.n_distinct_portals ?? 0);
    const nActPortals = Number(mf.n_active_portals ?? 0);
    const zCoh = Number(mf.resonator_coherence ?? 1.0);
    const floors = Array.isArray(mf.floors) ? mf.floors : [];

    setTxt("mf-carved-badge", `${nCarved}/${maxFl} FLR`);
    for (let s = 0; s < 6; s++) {
      const chip = document.getElementById(`fl-chip-${s}`);
      if (!chip) continue;
      const finf = floors[s] || {};
      chip.classList.toggle("carved", Boolean(finf.carved));
      chip.classList.toggle("active", s === actFl);
      chip.classList.toggle("warm", Boolean(finf.carved) && Number(finf.psi_max ?? 0) > 1e-4 && s !== actFl);
    }
    const barZreg = document.getElementById("bar-zreg");
    if (barZreg) barZreg.style.width = `${Math.round(Math.min(1, zCoh / 1.2) * 100)}%`;
    setTxt("val-zreg", zCoh.toFixed(2));
    setTxt("val-res-alpha", `α=${Number(mf.resonator_alpha ?? 0.18).toFixed(2)}`);
    setTxt("val-portal-cnt", `${nActPortals}/${nPortals} stairs`);
    const cardMf = document.getElementById("card-multifloor");
    if (cardMf) cardMf.classList.toggle("carve-flash", Boolean(mf.carve_flashed || mf.regime_flashed));
    drawRegimeResonatorDial(this.regimeCanvas, mf);

    const viewMode = String(tel.view_floor_mode ?? "auto");
    document.querySelectorAll("button[data-floor]").forEach((btn) => {
      const bf = btn.getAttribute("data-floor");
      btn.classList.toggle("active", (bf === "auto" && viewMode === "auto") || (`F${bf}` === viewMode));
      if (bf !== "auto") {
        const idx = parseInt(bf || "0", 10);
        btn.classList.toggle("carved", idx < nCarved);
        btn.classList.toggle("is-live-active", idx === actFl);
      }
    });

    // 2. Calibrated Dimensionless Coherence Capital Ledger (nats)
    const cc = tel.coherence_capital || {};
    const iPhi = Number(cc.i_phi ?? 0);
    const rhoN = Number(cc.rho_nats ?? 0);
    const capCN = Number(cc.capital_c_nats ?? 0);
    const betaW = Number(cc.beta_work_nats ?? 0);
    const marginN = Number(cc.thermo_margin_nats ?? 0);
    const lyapViol = Number(cc.lyapunov_violations ?? tel.lyapunov_violations ?? 0);

    setTxt("val-cap-c", capCN.toFixed(2));
    setTxt("val-beta-w", betaW.toFixed(1));
    setTxt("val-iphi", iPhi.toFixed(2));
    setTxt("val-rho", rhoN.toFixed(2));
    const barIphi = document.getElementById("bar-iphi");
    const barRho = document.getElementById("bar-rho");
    if (barIphi) barIphi.style.width = `${Math.round(Math.min(1, iPhi) * 100)}%`;
    if (barRho) barRho.style.width = `${Math.round(Math.min(1, rhoN / 12.0) * 100)}%`;
    const lyapBadge = document.getElementById("lyap-badge");
    if (lyapBadge) {
      lyapBadge.textContent = lyapViol === 0 ? `2ND ${fmtSigned(marginN, 1)}n` : `VIOL ${lyapViol}`;
      lyapBadge.classList.toggle("ok", lyapViol === 0 && marginN >= 0);
      lyapBadge.classList.toggle("fail", lyapViol > 0 || marginN < 0);
    }

    // 3. Logistic Shared-Pool W_seq + Hill Novelty Gate g_nov
    const ws = tel.w_seq || {};
    const fros = Array.isArray(ws.floor_fros) ? ws.floor_fros : [0, 0, 0, 0];
    const wCap = Math.max(1.0, Number(ws.cap_fro ?? 5.0));
    const wMode = String(ws.capital_mode ?? "shared_pool_efficiency");
    const gNov = Number(ws.hill_g_nov ?? 0);
    for (let s = 0; s < 4; s++) {
      const bar = document.getElementById(`wseq-bar-${s}`);
      if (bar) bar.style.height = `${Math.round(Math.min(1, Number(fros[s] || 0) / wCap) * 100)}%`;
    }
    const barGnov = document.getElementById("bar-gnov");
    if (barGnov) barGnov.style.width = `${Math.round(Math.min(1, gNov) * 100)}%`;
    setTxt("val-gnov", gNov.toFixed(2));
    setTxt("val-prune-cnt", String(Number(ws.pruning_events ?? 0)));
    setTxt("val-snr-sup", String(Number(ws.snr_suppressions ?? 0)));
    const wBadge = document.getElementById("wseq-mode-badge");
    if (wBadge) {
      wBadge.textContent = WSEQ_POOL_BADGE[wMode] || wMode.toUpperCase();
      wBadge.classList.toggle("warn", wMode === "flat_additive");
      wBadge.classList.toggle("off", wMode === "off");
    }

    // 4. Contact-Gated Chiral Strategy Modes + ChiralRing Wheel
    const cs = tel.chiral_strategy || {};
    const inContact = Boolean(cs.in_wall_contact);
    const modeCaps = Array.isArray(cs.mode_caps_sq) ? cs.mode_caps_sq : [0.25, 0.25, 0.25, 0.25];
    for (let k = 0; k < 4; k++) {
      const val = Number(modeCaps[k] || 0);
      const b = document.getElementById(`bar-mode-${k}`);
      if (b) b.style.width = `${Math.round(Math.min(1, val) * 100)}%`;
      setTxt(`val-mode-${k}`, val.toFixed(2).replace(/^0/, ""));
    }
    const chBadge = document.getElementById("chiral-contact-badge");
    const cardCh = document.getElementById("card-chiral");
    if (chBadge) {
      chBadge.textContent = cs.mode === "symmetric_only" ? "SYMMETRIC" : inContact ? `CONTACT σ${fmtSigned(cs.sigma_applied, 1)}` : "OPEN FREEZE";
      chBadge.classList.toggle("active-contact", inContact && cs.mode !== "symmetric_only");
      chBadge.classList.toggle("open-freeze", !inContact || cs.mode === "symmetric_only");
    }
    if (cardCh) cardCh.classList.toggle("contact-active", inContact && cs.mode !== "symmetric_only");
    drawChiralWheel(this.chiralCanvas, cs);

    // 5. 44D Pure-Sensory Sherman-Morrison Directional Novelty Radar
    const dn = tel.directional_novelty || {};
    const gMag = Number(dn.grad_mag ?? 0);
    const smIt = Number(dn.last_info_gain ?? 0);
    const smSum = Number(dn.total_info_gain ?? 0);
    const smErr = Number(dn.sm_logdet_err ?? 0);
    const barGm = document.getElementById("bar-grad-mag");
    if (barGm) barGm.style.width = `${Math.round(Math.min(1, gMag / 0.55) * 100)}%`;
    setTxt("val-grad-mag", gMag.toFixed(2));
    setTxt("val-sm-it", smIt.toFixed(2));
    setTxt("val-sm-sum", smSum.toFixed(1));
    setTxt("val-sm-err", smErr.toExponential(1));
    const novBadge = document.getElementById("nov-mode-badge");
    if (novBadge) {
      novBadge.textContent = dn.enabled ? "8-RAY ∇I" : "ISO ONLY";
      novBadge.classList.toggle("warn", !dn.enabled);
    }
    drawNoveltyRadar(this.noveltyCanvas, dn);

    setTxt("hud-portal-summary", `Stairs: ${nActPortals}/${nPortals} · ∇I_t ${gMag.toFixed(2)} · Gate: ${inContact ? "WALL" : "OPEN"}`);

    // 6. Shared-Pool Cross-Bank Capital Reallocation + EP Valences
    const lv = tel.learned_valences || {};
    const cap = tel.capital_budget || {};
    const bankCaps = Array.isArray(cap.bank_caps_sq) ? cap.bank_caps_sq : [0, 0, 0, 0];
    const cCap = Math.max(0.01, Number(cap.c_cap ?? 0.96));
    const bMode = String(cap.budget_mode ?? "shared_pool");
    for (let b = 0; b < 4; b++) {
      const el = document.getElementById(`bank-bar-${b}`);
      if (el) el.style.height = `${Math.round(Math.min(1, Number(bankCaps[b] || 0) / cCap) * 100)}%`;
    }
    const bBadge = document.getElementById("bank-pool-badge");
    if (bBadge) {
      bBadge.textContent = bMode === "shared_pool" ? "SHARED" : "ISOLATED";
      bBadge.classList.toggle("warn", bMode !== "shared_pool");
    }
    setTxt("val-goal", fmtSigned(lv.goal, 2));
    setTxt("val-nut", fmtSigned(lv.nutrient, 2));
    setTxt("val-tox", fmtSigned(lv.toxin, 2));
    setTxt("val-trig", fmtSigned(lv.trigger, 2));
    const cardCap = document.getElementById("card-budget");
    if (cardCap) cardCap.classList.toggle("budget-warn", Number(cap.ratio ?? 0) > 1.02);
  }

  _syncSelect(el, val, defaultVal) {
    if (!el) return;
    if (el.value !== val && document.activeElement !== el) el.value = val;
    el.classList.toggle("ablated", val !== defaultVal);
  }

  _applyFrame(raw) {
    const frame = normalizeFrame(raw);
    if (!frame) return;
    this.latestFrame = frame;
    const tel = frame.telemetry || {};
    const iv = tel.interventions || {};

    if (typeof tel.starvation_enabled === "boolean") {
      this.localToggles.starvation = tel.starvation_enabled;
      if (this.starveBtn) this.starveBtn.setAttribute("aria-pressed", String(tel.starvation_enabled));
    }
    if (typeof tel.auto_respawn_keep_memory === "boolean") {
      this.localToggles.auto_respawn = tel.auto_respawn_keep_memory;
      if (this.respawnBtn) this.respawnBtn.setAttribute("aria-pressed", String(tel.auto_respawn_keep_memory));
    }

    if (this.presetSelect && tel.preset && this.presetSelect.value !== tel.preset && document.activeElement !== this.presetSelect) {
      this.presetSelect.value = tel.preset;
    }
    this._syncSelect(this.wseqPoolSelect, String(iv.w_seq_capital_mode ?? "shared_pool_efficiency"), "shared_pool_efficiency");
    this._syncSelect(this.arbModeSelect, String(iv.habit_arbitration_mode ?? "snr_free_energy"), "snr_free_energy");
    this._syncSelect(this.novModeSelect, String(iv.novelty_mode ?? "directional_sm"), "directional_sm");
    this._syncSelect(this.chiralModeSelect, String(iv.chiral_strategy_mode ?? "contact_gated_chiral"), "contact_gated_chiral");
    this._syncSelect(this.bankModeSelect, String(iv.ep_budget_mode ?? "shared_pool"), "shared_pool");
    this._syncSelect(this.resModeSelect, String(iv.resonator_mode ?? "phase_lock_018"), "phase_lock_018");
    this._syncSelect(this.portalModeSelect, String(iv.portal_coupling_mode ?? "full"), "full");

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
      this.sourcePill.textContent = isRep ? "REPLAY · d426" : "LIVE · d426";
      this.sourcePill.classList.toggle("replay-active", isRep);
    }
    if (this.mazePill) {
      const gn = Number(tel.maze_grid_n ?? frame.world?.maze_grid_n ?? 6);
      const iw = Number(tel.interior_walls ?? frame.world?.interior_wall_count ?? 20);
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
    setTxt("hud-viability", Number(tel.viability ?? 1.85).toFixed(2));
    setTxt("hud-captures", `${Number(tel.goal_captures ?? 0) + Number(tel.nutrient_captures ?? 0)}/${Number(tel.toxin_hits ?? 0)}`);
    setTxt("hud-node-count", String(frame.nodes.length));
    setTxt("hud-edge-count", String(frame.edges.length));

    const lifeNum = Number(tel.life_number ?? 1);
    setTxt("tel-life", `#${lifeNum}`);
    setTxt("tel-floor", `F${actFl} (${nCarved}/6)`);
    setTxt("tel-step", String(tel.step ?? 0));
    setTxt("tel-capital", `${Number(tel.coherence_capital?.capital_c_nats ?? 0).toFixed(2)}/${fmtSigned(tel.coherence_capital?.thermo_margin_nats ?? 0, 1)}`);
    setTxt("tel-wseq", `${Number(tel.w_seq?.total_fro ?? 0).toFixed(2)}/${Number(tel.w_seq?.hill_g_nov ?? 0).toFixed(2)}`);
    setTxt("tel-novelty", `${Number(tel.directional_novelty?.total_info_gain ?? 0).toFixed(1)}/${Number(tel.directional_novelty?.grad_mag ?? 0).toFixed(2)}`);
    setTxt("tel-chiral", `${Number(tel.chiral_strategy?.i_chiral ?? 0).toFixed(2)}/${fmtSigned(tel.chiral_strategy?.sigma_applied ?? 0, 2)}`);
    setTxt("tel-pool", `${Number(tel.capital_budget?.capital_sq ?? 0).toFixed(2)}/${Number(tel.capital_budget?.c_cap ?? 0.96).toFixed(2)}`);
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
  new DarkfieldStage7BApp(initial);
}
await boot();
