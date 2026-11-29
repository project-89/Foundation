import { PetriView } from "/js/petri_view.js";
import { Brain3D } from "/js/brain3d.js";
import { TelemetryDeck } from "/js/telemetry.js";

const GOAL_WAYPOINTS = [
  [-0.68, 0.62],
  [0.68, -0.62],
  [-0.64, -0.66],
  [0.64, 0.66],
];

const DISTRACTOR_WAYPOINTS = [
  [-0.25, 0.32],
  [0.34, -0.22],
  [-0.36, -0.28],
  [0.22, 0.38],
  [0.05, -0.42],
];

function normalizeIncomingFrame(raw) {
  if (!raw || typeof raw !== "object") return null;
  const nodes = Array.isArray(raw.nodes)
    ? raw.nodes
    : Array.isArray(raw.brain?.oscillators)
    ? raw.brain.oscillators.map((o) => ({
        id: o.id,
        pos3d: o.pos,
        phase: o.phase,
        amp: o.amp,
        region: o.module,
        flash: Math.max(
          o.pulse_onset || 0,
          o.pulse_wc || 0,
          o.pulse_elig || 0,
          o.pulse_rollout || 0,
          o.pulse_memory || 0
        ),
      }))
    : [];
  const edges = Array.isArray(raw.edges)
    ? raw.edges
    : Array.isArray(raw.brain?.edges)
    ? raw.brain.edges
    : [];
  const constellations = raw.constellations || raw.brain?.constellations || {
    active_type: "none",
    node_ids: [],
    intensity: 0,
    flash_events: [],
  };
  const world = raw.world !== undefined ? raw.world : raw.dish || null;
  const telemetry = raw.telemetry || raw.brain?.telemetry || {};
  const replay = raw.replay || telemetry.replay || {
    active: false,
    index: 0,
    total: 0,
  };
  return {
    schema_version: raw.schema_version || 1,
    organism_id: raw.organism_id || telemetry.organism_id || "organism",
    source_mode: raw.source_mode || telemetry.source_mode || "live",
    nodes,
    edges,
    constellations,
    world,
    telemetry,
    replay,
  };
}

class ObservatoryApp {
  constructor(initialFrame = null) {
    this.ws = null;
    this.pendingCmds = [];
    this.latestFrame = null;
    this._pendingRawFrame = null;
    this._lastSnapshotJson = null;
    this.wsSnapshotCount = 0;
    this.rafCount = 0;
    this.goalCursor = 0;
    this.distractorCursor = 0;

    this.localToggles = {
      wc_zero: false,
      elig_zero: false,
      manifold_mode: "matched",
    };
    this.toggleAt = {
      wc_zero: 0,
      elig_zero: 0,
      manifold_mode: 0,
    };

    this.connPill = document.getElementById("conn-pill");
    this.sourcePill = document.getElementById("source-pill");
    this.manifoldPill = document.getElementById("manifold-pill");
    this.noticePill = document.getElementById("notice-pill");
    this._noticeTimer = null;
    this.dishModeBadge = document.getElementById("dish-mode-badge");
    this.constBadge = document.getElementById("constellation-badge");
    this.speedReadout = document.getElementById("speed-readout");
    this.speedInput = document.querySelector('input[data-cmd="set_speed"]');
    this.scrubInput = document.querySelector('input[data-action="replay-scrub"]');
    this.replayCounter = document.getElementById("replay-counter");

    this.wcBtn = document.querySelector('button[data-cmd="set_wc_ablation"]');
    this.manBtn = document.querySelector('button[data-cmd="set_manifold_mode"]');
    this.eligBtn = document.querySelector('button[data-cmd="set_elig_ablation"]');
    this.streamList = document.getElementById("mind-stream-list");
    this.streamSub = document.getElementById("stream-status-sub");
    this._streamEvents = [];
    this._streamState = {
      step: null,
      mode: null,
      goal: null,
      nutrient: null,
      toxin: null,
      constType: null,
      warnedDrift: false,
    };

    this.telemetryDeck = new TelemetryDeck(96);
    this.petriView = new PetriView(document.getElementById("petri-canvas"), (cmdObj) =>
      this.sendCommand(cmdObj)
    );
    this.brain3d = new Brain3D(document.getElementById("brain-stage"));
    window.__observatoryApp = this;

    this._bindControls();
    if (initialFrame) {
      this._applyFrame(initialFrame);
      this.petriView.ctx.getImageData(0, 0, 1, 1);
      const gl = this.brain3d.renderer.getContext();
      gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array(4));
      this._connectWebSocket();
    } else {
      this._hydrateSnapshot();
      this._connectWebSocket();
    }
    this._startRenderLoop();
  }

  _bindControls() {
    document.querySelectorAll("button[data-cmd]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const cmd = btn.getAttribute("data-cmd");
        this._handleButtonCommand(cmd);
      });
    });

    if (this.speedInput) {
      const onSpeed = () => {
        const sp = Math.max(0.1, Math.min(8.0, Number(this.speedInput.value || 1.0)));
        if (this.speedReadout) this.speedReadout.textContent = `${sp.toFixed(2)}x`;
        this.sendCommand({ cmd: "set_speed", speed: sp });
      };
      this.speedInput.addEventListener("input", onSpeed);
      this.speedInput.addEventListener("change", onSpeed);
    }

    const fileInput = document.querySelector('input[data-action="load-replay"]');
    if (fileInput) {
      fileInput.addEventListener("change", async () => {
        const file = fileInput.files && fileInput.files[0];
        if (!file) return;
        const text = await file.text();
        await this._loadReplayPayload({ jsonl_text: text, label: file.name });
        fileInput.value = "";
      });
    }

    const sampleBtn = document.querySelector('button[data-action="sample-replay"]');
    if (sampleBtn) {
      sampleBtn.addEventListener("click", async () => {
        await this._loadReplayPayload({ sample: true, steps: 40 });
      });
    }

    if (this.scrubInput) {
      const onScrub = () => {
        if (this.latestFrame?.source_mode !== "replay" && !this.latestFrame?.replay?.active) {
          return;
        }
        const idx = Math.max(0, parseInt(this.scrubInput.value || "0", 10));
        this.sendCommand({ cmd: "scrub", index: idx });
      };
      this.scrubInput.addEventListener("input", onScrub);
      this.scrubInput.addEventListener("change", onScrub);
    }

    const exitReplayBtn = document.querySelector('button[data-action="exit-replay"]');
    if (exitReplayBtn) {
      exitReplayBtn.addEventListener("click", () => {
        this.sendCommand({ cmd: "exit_replay" });
      });
    }
  }

  async _loadReplayPayload(body) {
    try {
      const resp = await fetch("/api/replay/load", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body),
      });
      if (resp.ok) {
        const snapResp = await fetch("/api/snapshot");
        if (snapResp.ok) {
          this._lastSnapshotJson = null;
          this._applyFrame(await snapResp.json());
        }
      } else {
        let detail = "REPLAY LOAD FAILED";
        try {
          const err = await resp.json();
          if (err && typeof err.detail === "string" && err.detail.trim()) {
            detail = err.detail.trim();
          }
        } catch (_) {}
        this._showNotice(detail);
      }
    } catch (_) {
      // Ignore transient network errors during shutdown.
    }
  }

  _showNotice(text, durationMs = 2400) {
    if (!this.noticePill) return;
    const msg = String(text || "").trim();
    if (!msg) return;
    this.noticePill.textContent = msg.length > 48 ? `${msg.slice(0, 45)}...` : msg;
    this.noticePill.hidden = false;
    if (this._noticeTimer !== null) {
      window.clearTimeout(this._noticeTimer);
    }
    this._noticeTimer = window.setTimeout(() => {
      if (this.noticePill) {
        this.noticePill.hidden = true;
        this.noticePill.textContent = "";
      }
      this._noticeTimer = null;
    }, durationMs);
  }

  _handleServerError(msg) {
    this.toggleAt.wc_zero = 0;
    this.toggleAt.elig_zero = 0;
    this.toggleAt.manifold_mode = 0;
    const iv = this.latestFrame?.telemetry?.interventions;
    if (iv) {
      if (typeof iv.wc_zero === "boolean") this.localToggles.wc_zero = iv.wc_zero;
      if (typeof iv.elig_zero === "boolean") this.localToggles.elig_zero = iv.elig_zero;
      if (typeof iv.manifold_mode === "string") this.localToggles.manifold_mode = iv.manifold_mode;
    }
    this._syncToggleButtons();

    const detail = typeof msg?.detail === "string" ? msg.detail : typeof msg?.error === "string" ? msg.error : "COMMAND REJECTED";
    const isReplayNotice =
      detail.toLowerCase().includes("replay mode") ||
      this.latestFrame?.source_mode === "replay";
    this._showNotice(isReplayNotice ? "REPLAY READ-ONLY" : detail);
  }

  _handleButtonCommand(cmd) {
    const now = performance.now();
    if (cmd === "pause") {
      this.sendCommand({ cmd: "pause" });
      return;
    }
    if (cmd === "resume") {
      this.sendCommand({ cmd: "resume" });
      return;
    }
    if (cmd === "step") {
      this.sendCommand({ cmd: "step", n: 1 });
      return;
    }
    if (cmd === "reset") {
      this.localToggles.wc_zero = false;
      this.localToggles.elig_zero = false;
      this.localToggles.manifold_mode = "matched";
      this.toggleAt.wc_zero = now;
      this.toggleAt.elig_zero = now;
      this.toggleAt.manifold_mode = now;
      this._syncToggleButtons();
      this.telemetryDeck.clearHistory();
      this.sendCommand({ cmd: "reset" });
      return;
    }
    if (cmd === "move_goal") {
      let chosen = GOAL_WAYPOINTS[this.goalCursor % GOAL_WAYPOINTS.length];
      this.goalCursor += 1;
      const goal = (this.latestFrame?.world?.entities || []).find((e) => e.kind === "goal");
      if (goal) {
        for (let k = 0; k < GOAL_WAYPOINTS.length; k++) {
          const cand = GOAL_WAYPOINTS[(this.goalCursor + k) % GOAL_WAYPOINTS.length];
          if (Math.hypot(cand[0] - Number(goal.x), cand[1] - Number(goal.y)) > 0.35) {
            chosen = cand;
            this.goalCursor = (this.goalCursor + k + 1) % GOAL_WAYPOINTS.length;
            break;
          }
        }
      }
      this.sendCommand({ cmd: "move_goal", x: chosen[0], y: chosen[1] });
      return;
    }
    if (cmd === "flip_entity") {
      this.sendCommand({ cmd: "flip_entity", id: null });
      return;
    }
    if (cmd === "drop_distractor") {
      const pt = DISTRACTOR_WAYPOINTS[this.distractorCursor % DISTRACTOR_WAYPOINTS.length];
      this.distractorCursor += 1;
      this.sendCommand({ cmd: "drop_distractor", x: pt[0], y: pt[1] });
      return;
    }
    if (cmd === "set_wc_ablation") {
      this.localToggles.wc_zero = !this.localToggles.wc_zero;
      this.toggleAt.wc_zero = now;
      this._syncToggleButtons();
      this.sendCommand({ cmd: "set_wc_ablation", enabled: this.localToggles.wc_zero });
      return;
    }
    if (cmd === "set_elig_ablation") {
      this.localToggles.elig_zero = !this.localToggles.elig_zero;
      this.toggleAt.elig_zero = now;
      this._syncToggleButtons();
      this.sendCommand({ cmd: "set_elig_ablation", enabled: this.localToggles.elig_zero });
      return;
    }
    if (cmd === "set_manifold_mode") {
      this.localToggles.manifold_mode =
        this.localToggles.manifold_mode === "wrong" ? "matched" : "wrong";
      this.toggleAt.manifold_mode = now;
      this._syncToggleButtons();
      this.sendCommand({ cmd: "set_manifold_mode", mode: this.localToggles.manifold_mode });
    }
  }

  _syncToggleButtons() {
    const wcStr = String(Boolean(this.localToggles.wc_zero));
    if (this.wcBtn && this.wcBtn.getAttribute("aria-pressed") !== wcStr) {
      this.wcBtn.setAttribute("aria-pressed", wcStr);
    }
    const elStr = String(Boolean(this.localToggles.elig_zero));
    if (this.eligBtn && this.eligBtn.getAttribute("aria-pressed") !== elStr) {
      this.eligBtn.setAttribute("aria-pressed", elStr);
    }
    const manStr = String(this.localToggles.manifold_mode === "wrong");
    if (this.manBtn && this.manBtn.getAttribute("aria-pressed") !== manStr) {
      this.manBtn.setAttribute("aria-pressed", manStr);
    }
  }

  _pushStreamEvent(tag, tagClass, msg, tVal) {
    if (!this.streamList) return;
    const tStr = Number.isFinite(tVal) ? `t=${tVal.toFixed(1)}` : "LIVE";
    this._streamEvents.unshift({ tag, tagClass, msg, tStr });
    if (this._streamEvents.length > 28) this._streamEvents.pop();
    const row = document.createElement("div");
    row.className = "stream-row";
    const tSpan = document.createElement("span");
    tSpan.className = "stream-time";
    tSpan.textContent = `[${tStr}]`;
    const tagSpan = document.createElement("span");
    tagSpan.className = `stream-tag ${tagClass}`;
    tagSpan.textContent = tag;
    const msgSpan = document.createElement("span");
    msgSpan.className = "stream-msg";
    msgSpan.textContent = msg;
    row.append(tSpan, tagSpan, msgSpan);
    this.streamList.prepend(row);
    while (this.streamList.children.length > 28) {
      this.streamList.lastElementChild.remove();
    }
  }

  _clearStream() {
    this._streamEvents.length = 0;
    this._streamState = {
      step: null,
      mode: null,
      goal: null,
      nutrient: null,
      toxin: null,
      constType: null,
      warnedDrift: false,
    };
    if (this.streamList) this.streamList.textContent = "";
  }

  _updateMindStream(frame) {
    if (!this.streamList) return;
    const tel = frame.telemetry || {};
    const step = Number(tel.step ?? 0);
    const tVal = Number(tel.t ?? step * 0.1);
    const mode = String(frame.world?.amoeba?.mode || tel.mode || "think");
    const gCap = Number(tel.goal_captures ?? 0);
    const nCap = Number(tel.nutrient_captures ?? 0);
    const tHit = Number(tel.toxin_hits ?? 0);
    const coh = Number(tel.coherence ?? 0);
    const elig = Number(tel.elig_norm ?? 0);
    const wc = Number(tel.wc_norm ?? 0);
    const viab = Number(tel.viability ?? 1.0);
    const planAlign = Number(tel.plan_success_rate ?? 0);
    const cType = String(frame.constellations?.active_type || "none");

    if (this.streamSub) {
      this.streamSub.textContent = frame.source_mode === "replay"
        ? "REPLAY LOG"
        : mode === "act"
        ? "GLIDING · ACT"
        : "FEELERS · THINK";
    }

    let st = this._streamState;
    if (st.step !== null && step < st.step) {
      this._clearStream();
      st = this._streamState;
    }
    if (st.step === step) return;

    if (st.step === null) {
      this._pushStreamEvent(
        "BOOT",
        "tag-learn",
        `Organism live (seed ${tel.seed ?? "?"}) — seeking Golden Goal (+0.40) & Green Nutrients (+0.28), avoiding Red Toxins (-0.35)`,
        tVal
      );
    } else {
      if (gCap > st.goal) {
        this._pushStreamEvent(
          "GOAL ★",
          "tag-goal",
          `+0.40 Golden Goal captured! Viability ${viab.toFixed(2)} · reinforcing local eligibility (${elig.toFixed(2)}) & w_R`,
          tVal
        );
      }
      if (nCap > st.nutrient) {
        this._pushStreamEvent(
          "LEARN +",
          "tag-nutrient",
          `+0.28 Nutrient absorbed · positive TD credit strengthening active bonds (Elig ${elig.toFixed(2)}, WC ${wc.toFixed(2)})`,
          tVal
        );
      }
      if (tHit > st.toxin) {
        this._pushStreamEvent(
          "TOXIN −",
          "tag-toxin",
          `-0.35 Toxin hit · negative TD credit suppressing trajectory & revaluing couplings (Viability ${viab.toFixed(2)})`,
          tVal
        );
      }
      if (mode !== st.mode) {
        if (mode === "act") {
          this._pushStreamEvent(
            "ACT",
            "tag-act",
            `Resonance locked (Coh ${coh.toFixed(2)}, Align ${planAlign.toFixed(2)}) → pseudopod thrust committed`,
            tVal
          );
        } else {
          this._pushStreamEvent(
            "THINK",
            "tag-think",
            `Pausing to save energy · bidirectional E_plan feelers probing dish toward Golden Goal`,
            tVal
          );
        }
      } else if (cType !== st.constType && cType !== "none" && step % 5 === 0) {
        this._pushStreamEvent(
          "BRAIN",
          "tag-learn",
          `Active constellation shifted to ${cType.toUpperCase()} (WC ${wc.toFixed(2)}, Elig ${elig.toFixed(2)})`,
          tVal
        );
      }
      if (!st.warnedDrift && step > 600 && viab <= 0.01 && elig > 4.0) {
        st.warnedDrift = true;
        this._pushStreamEvent(
          "DRIFT",
          "tag-cmd",
          `Long-run eligibility (${elig.toFixed(1)}) saturated goal-bank W_ctx after ${step} steps — click Reset for fresh episode`,
          tVal
        );
      }
    }

    st.step = step;
    st.mode = mode;
    st.goal = gCap;
    st.nutrient = nCap;
    st.toxin = tHit;
    st.constType = cType;
  }

  sendCommand(obj) {
    if (obj && obj.cmd) {
      const tVal = Number(this.latestFrame?.telemetry?.t ?? 0);
      if (obj.cmd === "move_goal") {
        this._pushStreamEvent("USER", "tag-cmd", `Moved Golden Goal to (${Number(obj.x).toFixed(2)}, ${Number(obj.y).toFixed(2)})`, tVal);
      } else if (obj.cmd === "flip_entity") {
        this._pushStreamEvent("USER", "tag-cmd", `Flipped Nutrient ↔ Toxin polarity — triggering SR revaluation`, tVal);
      } else if (obj.cmd === "drop_distractor") {
        this._pushStreamEvent("USER", "tag-cmd", `Dropped sensory distractor — testing WC latch stability`, tVal);
      } else if (obj.cmd === "set_wc_ablation") {
        this._pushStreamEvent("USER", "tag-cmd", `Working-context latch wc=0 ${obj.enabled ? "ENABLED (ablated)" : "RESTORED"}`, tVal);
      } else if (obj.cmd === "set_elig_ablation") {
        this._pushStreamEvent("USER", "tag-cmd", `Eligibility trace τ_e=0 ${obj.enabled ? "ENABLED (ablated)" : "RESTORED"}`, tVal);
      } else if (obj.cmd === "set_manifold_mode") {
        this._pushStreamEvent("USER", "tag-cmd", `Internal Lie geometry switched to ${obj.mode === "wrong" ? "SO(4) MISMATCH" : "Sp(2) MATCHED"}`, tVal);
      } else if (obj.cmd === "reset") {
        this._clearStream();
      }
    }
    const raw = JSON.stringify(obj);
    if (this.ws && this.ws.readyState === WebSocket.OPEN) {
      this.ws.send(raw);
    } else {
      if (this.pendingCmds.length > 24) this.pendingCmds.shift();
      this.pendingCmds.push(raw);
    }
  }

  async _hydrateSnapshot() {
    try {
      const data = this._initialSnapshotPromise
        ? await this._initialSnapshotPromise
        : null;
      this._initialSnapshotPromise = null;
      if (data) {
        this._applyFrame(data);
        return;
      }
      const resp = await fetch("/api/snapshot");
      if (resp.ok) {
        this._applyFrame(await resp.json());
      }
    } catch (_) {
      // Initial WS snapshot will arrive as soon as connection opens.
    }
  }

  _connectWebSocket() {
    const proto = window.location.protocol === "https:" ? "wss:" : "ws:";
    const url = `${proto}//${window.location.host}/ws`;
    const ws = new WebSocket(url);
    this.ws = ws;

    ws.onopen = () => {
      if (this.connPill) {
        this.connPill.textContent = "STREAMING";
        this.connPill.classList.add("connected");
        this.connPill.classList.remove("paused");
      }
      while (this.pendingCmds.length > 0 && ws.readyState === WebSocket.OPEN) {
        ws.send(this.pendingCmds.shift());
      }
    };

    ws.onmessage = (evt) => {
      try {
        const msg = JSON.parse(evt.data);
        if (!msg) return;
        if (msg.type === "snapshot") {
          this.wsSnapshotCount += 1;
          if (this.latestFrame?.telemetry?.paused && evt.data === this._lastSnapshotJson) {
            return;
          }
          this._lastSnapshotJson = evt.data;
          this._pendingRawFrame = msg;
        } else if (msg.type === "error") {
          this._handleServerError(msg);
        }
      } catch (_) {
        // Ignore non-JSON frames.
      }
    };

    ws.onclose = () => {
      if (this.connPill) {
        this.connPill.textContent = "RECONNECTING";
        this.connPill.classList.remove("connected");
      }
      window.setTimeout(() => this._connectWebSocket(), 350);
    };

    ws.onerror = () => {
      // Handled by onclose reconnect.
    };
  }

  _applyFrame(raw) {
    const frame = normalizeIncomingFrame(raw);
    if (!frame) return;
    this.latestFrame = frame;

    const tel = frame.telemetry || {};
    const iv = tel.interventions || {};
    const now = performance.now();

    if (now - this.toggleAt.wc_zero > 350 && typeof iv.wc_zero === "boolean") {
      this.localToggles.wc_zero = iv.wc_zero;
    }
    if (now - this.toggleAt.elig_zero > 350 && typeof iv.elig_zero === "boolean") {
      this.localToggles.elig_zero = iv.elig_zero;
    }
    if (now - this.toggleAt.manifold_mode > 350 && typeof iv.manifold_mode === "string") {
      this.localToggles.manifold_mode = iv.manifold_mode;
    }
    this._syncToggleButtons();

    if (this.connPill) {
      if (tel.paused) {
        if (this.connPill.textContent !== "PAUSED") {
          this.connPill.textContent = "PAUSED";
          this.connPill.classList.add("paused");
          this.connPill.classList.remove("connected");
        }
      } else if (this.ws && this.ws.readyState === WebSocket.OPEN) {
        if (this.connPill.textContent !== "STREAMING") {
          this.connPill.textContent = "STREAMING";
          this.connPill.classList.add("connected");
          this.connPill.classList.remove("paused");
        }
      }
    }

    if (this.sourcePill) {
      const isRep = frame.source_mode === "replay";
      const srcTxt = `${isRep ? "REPLAY" : "LIVE"} · ${frame.organism_id}`;
      if (this.sourcePill.textContent !== srcTxt) {
        this.sourcePill.textContent = srcTxt;
        this.sourcePill.classList.toggle("replay-active", isRep);
      }
      if (!isRep && this.noticePill && this.noticePill.textContent === "REPLAY READ-ONLY") {
        this.noticePill.hidden = true;
        this.noticePill.textContent = "";
      }
    }

    if (this.manifoldPill) {
      const mm = iv.manifold_mode || frame.world?.manifold_mode || "matched";
      const isWrong = mm === "wrong";
      const manTxt = isWrong ? "SO(4) MISMATCH (ORG)" : "Sp(2) MATCHED";
      if (this.manifoldPill.textContent !== manTxt) {
        this.manifoldPill.textContent = manTxt;
        this.manifoldPill.classList.toggle("wrong", isWrong);
      }
    }

    if (this.dishModeBadge) {
      const dmTxt = !frame.world
        ? "PHASE PORTRAIT"
        : String(frame.world.amoeba?.mode || tel.mode || "think") === "act"
        ? "ACT / PSEUDOPOD"
        : "THINK / FEELERS";
      if (this.dishModeBadge.textContent !== dmTxt) {
        this.dishModeBadge.textContent = dmTxt;
      }
    }

    if (this.constBadge) {
      const cType = String(frame.constellations?.active_type || "none").toUpperCase();
      const cInt = Number(frame.constellations?.intensity ?? 0).toFixed(2);
      const cbTxt = `CONSTELLATION: ${cType} (${cInt})`;
      if (this.constBadge.textContent !== cbTxt) {
        this.constBadge.textContent = cbTxt;
      }
    }

    if (this.speedInput && document.activeElement !== this.speedInput && tel.speed !== undefined) {
      const spVal = String(tel.speed);
      if (this.speedInput.value !== spVal) this.speedInput.value = spVal;
    }
    if (this.speedReadout && tel.speed !== undefined) {
      const spTxt = `${Number(tel.speed).toFixed(2)}x`;
      if (this.speedReadout.textContent !== spTxt) this.speedReadout.textContent = spTxt;
    }

    const rep = frame.replay || {};
    if (this.scrubInput && this.replayCounter) {
      if (rep.active && Number(rep.total) > 0) {
        this.scrubInput.disabled = false;
        const maxIdx = String(Math.max(0, Number(rep.total) - 1));
        if (this.scrubInput.max !== maxIdx) this.scrubInput.max = maxIdx;
        if (document.activeElement !== this.scrubInput) {
          const idxStr = String(rep.index || 0);
          if (this.scrubInput.value !== idxStr) this.scrubInput.value = idxStr;
        }
        const repTxt = `${Number(rep.index || 0) + 1}/${rep.total}`;
        if (this.replayCounter.textContent !== repTxt) this.replayCounter.textContent = repTxt;
      } else {
        this.scrubInput.disabled = true;
        if (this.scrubInput.max !== "0") this.scrubInput.max = "0";
        if (this.scrubInput.value !== "0") this.scrubInput.value = "0";
        const repTxt = rep.recording ? `REC ${rep.recorded_frames || 0}` : "LIVE";
        if (this.replayCounter.textContent !== repTxt) this.replayCounter.textContent = repTxt;
      }
    }

    this.petriView.setFrame(frame);
    this.brain3d.setFrame(frame);
    this.telemetryDeck.update(frame);
    this._updateMindStream(frame);
  }

  _startRenderLoop() {
    const tick = () => {
      this.rafCount += 1;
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

async function bootstrapObservatory() {
  const snapPromise = Promise.race([
    fetch("/api/snapshot")
      .then((r) => (r.ok ? r.json() : null))
      .catch(() => null),
    new Promise((resolve) => window.setTimeout(() => resolve(null), 1500)),
  ]);
  if (document.readyState === "loading") {
    await new Promise((resolve) =>
      window.addEventListener("DOMContentLoaded", resolve, { once: true })
    );
  }
  const initialFrame = await snapPromise;
  window.__observatoryApp = new ObservatoryApp(initialFrame);
}

await bootstrapObservatory();
