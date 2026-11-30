import { DarkfieldGrandLabyrinthPetri } from "/petri.js";
import { Brain3D } from "/shared/js/brain3d.js";

function fmtSigned(v, digits = 2) {
  const n = Number(v || 0);
  return `${n >= 0 ? "+" : ""}${n.toFixed(digits)}`;
}

function fmtBytes(n) {
  const b = Number(n || 0);
  if (b <= 0) return "—";
  if (b >= 1024) return `${(b / 1024).toFixed(0)} KB`;
  return `${b} B`;
}

function normalizeFrame(raw) {
  if (!raw || typeof raw !== "object") return null;
  return {
    organism_id: raw.organism_id || raw.telemetry?.organism_id || "d428_grand_labyrinth_observatory",
    source_mode: raw.source_mode || raw.telemetry?.source_mode || "live",
    nodes: Array.isArray(raw.nodes) ? raw.nodes : [],
    edges: Array.isArray(raw.edges) ? raw.edges : [],
    constellations: raw.constellations || { active_type: "none", node_ids: [], intensity: 0 },
    world: raw.world !== undefined ? raw.world : raw.dish || null,
    telemetry: raw.telemetry || {},
    replay: raw.replay || raw.telemetry?.replay || { active: false, index: 0, total: 0 },
  };
}

class D428ObservatoryApp {
  constructor(initialFrame = null) {
    this.ws = null;
    this.pendingCmds = [];
    this.latestFrame = null;
    this._pendingRawFrame = null;
    this._lastJson = null;
    this.inspectorOpen = false;
    this.localToggles = { starvation: true, auto_respawn: true };

    this.presetSelect = document.getElementById("preset-select");
    this.speedSlider = document.getElementById("speed-slider");
    this.speedReadout = document.getElementById("speed-readout");
    this.inspectorDrawer = document.getElementById("physics-inspector");
    this.inspectorToggle = document.getElementById("btn-inspector-toggle");
    this.inspectorClose = document.getElementById("btn-inspector-close");

    this.replayScrub = document.getElementById("replay-scrub");
    this.replayCounter = document.getElementById("replay-counter");
    this.replayExitBtn = document.getElementById("btn-exit-replay");

    this.ablWseq = document.getElementById("abl-wseq");
    this.ablNovelty = document.getElementById("abl-novelty");
    this.ablChiral = document.getElementById("abl-chiral");
    this.ablSlam = document.getElementById("abl-slam");
    this.ablResonator = document.getElementById("abl-resonator");
    this.ablPortals = document.getElementById("abl-portals");
    this.ablEpPool = document.getElementById("abl-ep-pool");
    this.starveBtn = document.getElementById("btn-starve-toggle");
    this.respawnBtn = document.getElementById("btn-respawn-toggle");

    this.petriView = new DarkfieldGrandLabyrinthPetri(
      document.getElementById("petri-canvas"),
      (cmdObj) => this.sendCommand(cmdObj)
    );
    this.brain3d = new Brain3D(document.getElementById("brain-stage"));

    window.__d428ObservatoryApp = this;

    this._bindControls();
    if (initialFrame) this._applyFrame(initialFrame);
    this._connectWebSocket();
    this._startLoop();
  }

  _setInspectorOpen(open) {
    this.inspectorOpen = Boolean(open);
    if (this.inspectorDrawer) this.inspectorDrawer.hidden = !this.inspectorOpen;
    if (this.inspectorToggle) {
      this.inspectorToggle.setAttribute("aria-expanded", String(this.inspectorOpen));
      this.inspectorToggle.textContent = this.inspectorOpen ? "Physics Inspector ▾" : "Physics Inspector ▸";
    }
  }

  _bindControls() {
    if (this.inspectorToggle) {
      this.inspectorToggle.addEventListener("click", () => this._setInspectorOpen(!this.inspectorOpen));
    }
    if (this.inspectorClose) {
      this.inspectorClose.addEventListener("click", () => this._setInspectorOpen(false));
    }
    window.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && this.inspectorOpen) this._setInspectorOpen(false);
    });

    document.querySelectorAll("button[data-cmd]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const cmd = btn.getAttribute("data-cmd");
        if (cmd === "step") this.sendCommand({ cmd: "step", n: 1 });
        else if (cmd) this.sendCommand({ cmd });
      });
    });

    document.querySelectorAll("button[data-tool]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const mode = btn.getAttribute("data-tool");
        document.querySelectorAll("button[data-tool]").forEach((b) => b.classList.toggle("active", b === btn));
        this.petriView.setToolMode(mode);
      });
    });

    document.querySelectorAll("button[data-floor]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const rawFl = btn.getAttribute("data-floor");
        const floor = rawFl === "auto" ? "auto" : parseInt(rawFl || "0", 10);
        this.sendCommand({ cmd: "set_view_floor", floor });
      });
    });

    const ovWave = document.getElementById("ov-wave");
    if (ovWave) {
      ovWave.addEventListener("click", () => {
        const on = this.petriView.toggleWave();
        ovWave.classList.toggle("active", on);
        ovWave.setAttribute("aria-pressed", String(on));
      });
    }
    const ovScars = document.getElementById("ov-scars");
    if (ovScars) {
      ovScars.addEventListener("click", () => {
        const on = this.petriView.toggleScars();
        ovScars.classList.toggle("active", on);
        ovScars.setAttribute("aria-pressed", String(on));
      });
    }
    const ovSlam = document.getElementById("ov-slam");
    if (ovSlam) {
      ovSlam.addEventListener("click", () => {
        const on = this.petriView.toggleSlam();
        ovSlam.classList.toggle("active", on);
        ovSlam.setAttribute("aria-pressed", String(on));
      });
    }
    const ovResetZoom = document.getElementById("ov-reset-zoom");
    if (ovResetZoom) {
      ovResetZoom.addEventListener("click", () => this.petriView.resetCamera());
    }

    if (this.presetSelect) {
      this.presetSelect.addEventListener("change", () => {
        this.sendCommand({ cmd: "set_preset", preset: String(this.presetSelect.value) });
      });
    }

    if (this.speedSlider) {
      const onSpeed = () => {
        const sp = Math.max(0.5, Math.min(4.0, Number(this.speedSlider.value || 1.0)));
        if (this.speedReadout) this.speedReadout.textContent = `${sp.toFixed(1)}x`;
        this.sendCommand({ cmd: "set_speed", speed: sp });
      };
      this.speedSlider.addEventListener("input", onSpeed);
      this.speedSlider.addEventListener("change", onSpeed);
    }

    const bindAbl = (el, cmd) => {
      if (!el) return;
      el.addEventListener("change", () => this.sendCommand({ cmd, mode: String(el.value) }));
    };
    bindAbl(this.ablWseq, "set_w_seq_pool_mode");
    bindAbl(this.ablNovelty, "set_novelty_mode");
    bindAbl(this.ablChiral, "set_chiral_omega");
    bindAbl(this.ablSlam, "set_slam_mode");
    bindAbl(this.ablResonator, "set_resonator_mode");
    bindAbl(this.ablPortals, "set_portal_mode");
    bindAbl(this.ablEpPool, "set_bank_pool_mode");

    if (this.starveBtn) {
      this.starveBtn.addEventListener("click", () => {
        this.localToggles.starvation = !this.localToggles.starvation;
        this.sendCommand({ cmd: "set_starvation_mode", enabled: this.localToggles.starvation });
      });
    }
    if (this.respawnBtn) {
      this.respawnBtn.addEventListener("click", () => {
        this.localToggles.auto_respawn = !this.localToggles.auto_respawn;
        this.sendCommand({ cmd: "set_auto_respawn", enabled: this.localToggles.auto_respawn });
      });
    }

    const fileInput = document.getElementById("input-replay-file");
    if (fileInput) {
      fileInput.addEventListener("change", async () => {
        const f = fileInput.files && fileInput.files[0];
        if (!f) return;
        const text = await f.text();
        await this._loadReplay({ jsonl_text: text, label: f.name });
        fileInput.value = "";
      });
    }
    if (this.replayScrub) {
      const onScrub = () => {
        if (this.latestFrame?.source_mode !== "replay") return;
        this.sendCommand({ cmd: "scrub", index: Math.max(0, parseInt(this.replayScrub.value || "0", 10)) });
      };
      this.replayScrub.addEventListener("input", onScrub);
      this.replayScrub.addEventListener("change", onScrub);
    }
    if (this.replayExitBtn) {
      this.replayExitBtn.addEventListener("click", () => this.sendCommand({ cmd: "exit_replay" }));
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

  sendCommand(obj) {
    const raw = JSON.stringify(obj);
    if (this.ws && this.ws.readyState === WebSocket.OPEN) this.ws.send(raw);
    else this.pendingCmds.push(raw);
  }

  _connectWebSocket() {
    const proto = window.location.protocol === "https:" ? "wss:" : "ws:";
    const ws = new WebSocket(`${proto}//${window.location.host}/ws`);
    this.ws = ws;
    ws.onopen = () => {
      while (this.pendingCmds.length > 0 && ws.readyState === WebSocket.OPEN) {
        ws.send(this.pendingCmds.shift());
      }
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
      window.setTimeout(() => this._connectWebSocket(), 450);
    };
  }

  _syncSelect(el, val, defVal) {
    if (!el) return;
    if (el.value !== val && document.activeElement !== el) el.value = val;
    el.classList.toggle("ablated", val !== defVal);
  }

  _applyModePill(el, text, tone) {
    if (!el) return;
    el.textContent = text;
    el.className = `mode-pill tone-${tone || "emerald"}`;
  }

  _applyFrame(raw) {
    const frame = normalizeFrame(raw);
    if (!frame) return;
    this.latestFrame = frame;
    const tel = frame.telemetry || {};
    const iv = tel.interventions || {};
    const nar = tel.narrator || {};
    const cc = tel.coherence_capital || {};
    const mf = tel.multifloor || {};
    const dn = tel.directional_novelty || {};
    const cr = tel.chiral_ring || {};
    const slam = tel.slam || {};
    const ws = tel.w_seq || {};
    const cb = tel.capital_budget || {};
    const smap = frame.world?.subjective_map || {};

    const setTxt = (id, txt) => {
      const el = document.getElementById(id);
      if (el && el.textContent !== txt) el.textContent = txt;
    };

    // Top bar sync
    if (this.presetSelect && tel.preset && this.presetSelect.value !== tel.preset && document.activeElement !== this.presetSelect) {
      this.presetSelect.value = tel.preset;
    }
    if (this.speedSlider && typeof tel.speed === "number" && document.activeElement !== this.speedSlider) {
      this.speedSlider.value = String(tel.speed);
    }
    if (this.speedReadout && typeof tel.speed === "number") {
      this.speedReadout.textContent = `${Number(tel.speed).toFixed(1)}x`;
    }
    const playBtn = document.getElementById("btn-play");
    const pauseBtn = document.getElementById("btn-pause");
    if (playBtn) playBtn.classList.toggle("active", !tel.paused);
    if (pauseBtn) pauseBtn.classList.toggle("active", Boolean(tel.paused));

    // Plain-English Narrator Strip & Mode Badge
    const modeLabel = String(nar.mode_badge || "Exploring");
    const modeTone = String(nar.mode_tone || "emerald");
    this._applyModePill(document.getElementById("narrator-mode-badge"), modeLabel, modeTone);
    this._applyModePill(document.getElementById("card-mode-badge"), modeLabel, modeTone);
    setTxt("narrator-headline", String(nar.headline || "Exploring procedural labyrinth..."));

    // Card 1: Survival & Progress
    const connChip = document.getElementById("conn-chip");
    if (connChip) {
      const isRep = frame.source_mode === "replay";
      connChip.textContent = isRep ? "Replay" : tel.paused ? "Paused" : "Live";
      connChip.className = `status-chip${isRep ? " replay" : tel.paused ? " paused" : ""}`;
    }
    const viab = Number(tel.viability ?? 0);
    const maxViab = Math.max(0.1, Number(tel.max_viability ?? 2.4));
    const vPct = Math.max(0, Math.min(100, (viab / maxViab) * 100));
    setTxt("val-energy", `${viab.toFixed(2)} / ${maxViab.toFixed(2)}`);
    const barE = document.getElementById("bar-energy");
    if (barE) {
      barE.style.width = `${vPct.toFixed(1)}%`;
      barE.classList.toggle("warn", vPct < 40 && vPct >= 18);
      barE.classList.toggle("danger", vPct < 18);
    }
    setTxt("val-life", `Life #${Number(tel.life_number ?? 1)}`);
    setTxt("val-goals", String(Number(tel.goal_captures ?? 0)));
    setTxt("val-steps", String(Number(tel.step ?? 0)));
    const gn = Number(tel.maze_grid_n ?? 8);
    const iw = Number(tel.interior_walls ?? 48);
    const sd = Number(tel.seed ?? 0);
    setTxt("val-maze-stats", `${gn}×${gn} · ${iw} walls · seed #${sd}`);

    // Card 2: Coherence Capital & Mind State
    const capNats = Number(cc.capital_c_nats ?? 0);
    const capEl = document.getElementById("val-capital");
    if (capEl) {
      const unitEl = document.createElement("small");
      unitEl.textContent = "nats";
      capEl.replaceChildren(document.createTextNode(`${capNats.toFixed(2)} `), unitEl);
    }
    const barCap = document.getElementById("bar-capital");
    if (barCap) barCap.style.width = `${Math.max(4, Math.min(100, Math.tanh(capNats / 38.0) * 100)).toFixed(1)}%`;

    const healthy = cc.thermo_healthy !== false;
    const hp = document.getElementById("thermo-health-pill");
    if (hp) {
      hp.textContent = healthy ? "Thermodynamics: Healthy" : "Thermodynamics: Violation";
      hp.className = `health-pill ${healthy ? "healthy" : "violation"}`;
    }

    // Card 3: Active Floor & 3D Brain
    setTxt("val-floor-badge", String(nar.floor_badge || `Floor ${Number(tel.active_floor ?? 0)} · Base`));
    const viewMode = String(tel.view_floor_mode ?? "auto");
    const nCarved = Number(tel.n_carved ?? 1);
    document.querySelectorAll("button[data-floor]").forEach((btn) => {
      const bf = btn.getAttribute("data-floor");
      btn.classList.toggle("active", (bf === "auto" && viewMode === "auto") || (`F${bf}` === viewMode));
      if (bf !== "auto") btn.classList.toggle("carved", parseInt(bf || "0", 10) < nCarved);
    });

    // Replay scrubber visibility
    const rep = frame.replay || {};
    const inRep = frame.source_mode === "replay" && Boolean(rep.active);
    if (this.replayScrub) {
      this.replayScrub.hidden = !inRep;
      if (inRep) {
        this.replayScrub.max = String(Math.max(0, Number(rep.total ?? 1) - 1));
        if (document.activeElement !== this.replayScrub) this.replayScrub.value = String(Number(rep.index ?? 0));
      }
    }
    if (this.replayCounter) {
      this.replayCounter.hidden = !inRep;
      if (inRep) this.replayCounter.textContent = `${Number(rep.index ?? 0) + 1}/${Number(rep.total ?? 0)}`;
    }
    if (this.replayExitBtn) this.replayExitBtn.hidden = !inRep;

    // Physics Inspector telemetry & ablations (kept live even when toggled open)
    const openPct = (Number(smap.mean_bond_open ?? 1.0) * 100).toFixed(1);
    setTxt("insp-cond-open", `${openPct}% open`);
    setTxt("insp-cond-sub", `Scars ${Number(smap.n_scar_cells ?? 0)} · ψ ${Number(cc.psi_slow_max ?? 0).toFixed(2)}/${Number(cc.psi_fast_max ?? 0).toFixed(2)} · Lyap ${Number(cc.lyapunov_violations ?? 0)}`);

    setTxt("insp-slam-drift", `Drift ${Number(slam.pose_err ?? 0).toFixed(3)}`);
    setTxt("insp-slam-sub", `Anchors ${Number(slam.n_landmarks ?? 0)} · x̂ ${Number(slam.x_hat ?? 0).toFixed(2)}, ŷ ${Number(slam.y_hat ?? 0).toFixed(2)}`);

    setTxt("insp-sm-grad", `|∇I| ${Number(dn.grad_mag ?? 0).toFixed(3)}`);
    setTxt("insp-sm-sub", `I_t ${Number(dn.last_info_gain ?? 0).toFixed(2)} · ΣI ${Number(dn.total_info_gain ?? 0).toFixed(1)} · err ${Number(dn.sm_logdet_err ?? 0).toExponential(1)}`);

    setTxt("insp-chiral-cur", `I_χ ${fmtSigned(cr.i_chiral, 3)}`);
    setTxt("insp-chiral-sub", `Ω ${fmtSigned(cr.omega_flux, 2)} · α_hall ${fmtSigned(cr.alpha_hall, 2)} · ${cr.in_wall_contact ? "Wall" : "Open"}`);

    setTxt("insp-thermo-margin", `${fmtSigned(cc.thermo_margin_nats, 3)} nats`);
    const r3Str = Number(tel.byte_restart_payload_bytes ?? 0) > 0
      ? `${fmtBytes(tel.byte_restart_payload_bytes)} (diff ${Number(tel.byte_restart_roundtrip_err ?? 0).toFixed(1)})`
      : "ready";
    setTxt("insp-r3-sub", `Min ${fmtSigned(cc.min_per_tick_margin_nats, 2)} · R3 ${r3Str}`);

    setTxt("insp-ep-cap", `${nCarved}/${Number(mf.max_floors ?? 6)} floors · Σ² ${Number(cb.capital_sq ?? 0).toFixed(3)}`);
    setTxt("insp-ep-sub", `Portals ${Number(mf.n_distinct_portals ?? 0)} · W_seq ${Number(ws.total_fro ?? 0).toFixed(2)} · gₙ ${Number(ws.hill_g_nov ?? 0).toFixed(2)}`);

    this._syncSelect(this.ablWseq, String(iv.w_seq_capital_mode ?? "shared_pool"), "shared_pool");
    this._syncSelect(this.ablNovelty, String(iv.novelty_mode ?? "directional_sm"), "directional_sm");
    this._syncSelect(this.ablChiral, String(iv.chiral_omega_mode ?? "+0.55"), "+0.55");
    this._syncSelect(this.ablSlam, String(iv.slam_mode ?? "on"), "on");
    this._syncSelect(this.ablResonator, String(iv.resonator_mode ?? "phase_lock_018"), "phase_lock_018");
    this._syncSelect(this.ablPortals, String(iv.portal_coupling_mode ?? "full"), "full");
    this._syncSelect(this.ablEpPool, String(iv.ep_budget_mode ?? "shared_pool"), "shared_pool");

    if (typeof tel.starvation_enabled === "boolean") {
      this.localToggles.starvation = tel.starvation_enabled;
      if (this.starveBtn) {
        this.starveBtn.setAttribute("aria-pressed", String(tel.starvation_enabled));
        this.starveBtn.textContent = `Starvation: ${tel.starvation_enabled ? "On" : "Off"}`;
      }
    }
    if (typeof tel.auto_respawn_keep_memory === "boolean") {
      this.localToggles.auto_respawn = tel.auto_respawn_keep_memory;
      if (this.respawnBtn) {
        this.respawnBtn.setAttribute("aria-pressed", String(tel.auto_respawn_keep_memory));
        this.respawnBtn.textContent = `Auto-Respawn: ${tel.auto_respawn_keep_memory ? "On" : "Off"}`;
      }
    }

    this.petriView.setFrame(frame);
    this.brain3d.setFrame(frame);
  }

  _startLoop() {
    const tick = () => {
      if (this._pendingRawFrame) {
        const next = this._pendingRawFrame;
        this._pendingRawFrame = null;
        this._applyFrame(next);
      }
      this.petriView.render(false);
      this.brain3d.render(false);
      window.requestAnimationFrame(tick);
    };
    window.requestAnimationFrame(tick);
  }
}

async function boot() {
  let initialFrame = null;
  try {
    const resp = await fetch("/api/snapshot", { cache: "no-store" });
    if (resp.ok) initialFrame = await resp.json();
  } catch (_) {}
  new D428ObservatoryApp(initialFrame);
}

boot();
