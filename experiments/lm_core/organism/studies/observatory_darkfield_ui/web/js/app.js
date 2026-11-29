import { DarkfieldParticlePetri } from "/js/particle_petri.js";
import { Brain3D } from "/shared/js/brain3d.js";

const GOAL_WAYPOINTS = [
  [-0.64, 0.58],
  [0.64, -0.58],
  [-0.58, -0.62],
  [0.58, 0.62],
];

const DISTRACTOR_WAYPOINTS = [
  [-0.25, 0.32],
  [0.34, -0.22],
  [-0.36, -0.28],
  [0.22, 0.38],
];

function normalizeFrame(raw) {
  if (!raw || typeof raw !== "object") return null;
  const nodes = Array.isArray(raw.nodes) ? raw.nodes : [];
  const edges = Array.isArray(raw.edges) ? raw.edges : [];
  const constellations = raw.constellations || { active_type: "none", node_ids: [], intensity: 0 };
  const world = raw.world !== undefined ? raw.world : raw.dish || null;
  const telemetry = raw.telemetry || {};
  const replay = raw.replay || telemetry.replay || { active: false, index: 0, total: 0 };
  return {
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

class DarkfieldObservatoryApp {
  constructor(initialFrame = null) {
    this.ws = null;
    this.pendingCmds = [];
    this.latestFrame = null;
    this._pendingRawFrame = null;
    this._lastJson = null;
    this.goalCursor = 0;
    this.distractorCursor = 0;
    this.localToggles = { wc_zero: false, elig_zero: false, manifold_mode: "matched" };
    this.toggleAt = { wc_zero: 0, elig_zero: 0, manifold_mode: 0 };

    this.connPill = document.getElementById("conn-pill");
    this.sourcePill = document.getElementById("source-pill");
    this.manifoldPill = document.getElementById("manifold-pill");
    this.noticePill = document.getElementById("notice-pill");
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
    this._streamState = { step: null, mode: null, goal: null, nutrient: null, toxin: null };

    this.petriView = new DarkfieldParticlePetri(
      document.getElementById("petri-canvas"),
      (cmdObj) => this.sendCommand(cmdObj),
      document.getElementById("microscope-hud")
    );
    this.brain3d = new Brain3D(document.getElementById("brain-stage"));
    window.__darkfieldApp = this;

    this._bindControls();
    if (initialFrame) this._applyFrame(initialFrame);
    this._connectWebSocket();
    this._startLoop();
  }

  _bindControls() {
    document.querySelectorAll("button[data-cmd]").forEach((btn) => {
      btn.addEventListener("click", () => this._handleCmd(btn.getAttribute("data-cmd")));
    });
    if (this.speedInput) {
      const onSp = () => {
        const sp = Math.max(0.1, Math.min(8.0, Number(this.speedInput.value || 1.0)));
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
    const now = performance.now();
    if (cmd === "pause" || cmd === "resume") {
      this.sendCommand({ cmd });
    } else if (cmd === "step") {
      this.sendCommand({ cmd: "step", n: 1 });
    } else if (cmd === "reset") {
      this.localToggles = { wc_zero: false, elig_zero: false, manifold_mode: "matched" };
      this.toggleAt = { wc_zero: now, elig_zero: now, manifold_mode: now };
      this._syncToggles();
      this._clearStream();
      this.sendCommand({ cmd: "reset" });
    } else if (cmd === "move_goal") {
      const pt = GOAL_WAYPOINTS[this.goalCursor++ % GOAL_WAYPOINTS.length];
      this.sendCommand({ cmd: "move_goal", x: pt[0], y: pt[1] });
    } else if (cmd === "flip_entity") {
      this.sendCommand({ cmd: "flip_entity", id: null });
    } else if (cmd === "drop_distractor") {
      const pt = DISTRACTOR_WAYPOINTS[this.distractorCursor++ % DISTRACTOR_WAYPOINTS.length];
      this.sendCommand({ cmd: "drop_distractor", x: pt[0], y: pt[1] });
    } else if (cmd === "set_wc_ablation") {
      this.localToggles.wc_zero = !this.localToggles.wc_zero;
      this.toggleAt.wc_zero = now;
      this._syncToggles();
      this.sendCommand({ cmd: "set_wc_ablation", enabled: this.localToggles.wc_zero });
    } else if (cmd === "set_elig_ablation") {
      this.localToggles.elig_zero = !this.localToggles.elig_zero;
      this.toggleAt.elig_zero = now;
      this._syncToggles();
      this.sendCommand({ cmd: "set_elig_ablation", enabled: this.localToggles.elig_zero });
    } else if (cmd === "set_manifold_mode") {
      this.localToggles.manifold_mode = this.localToggles.manifold_mode === "wrong" ? "matched" : "wrong";
      this.toggleAt.manifold_mode = now;
      this._syncToggles();
      this.sendCommand({ cmd: "set_manifold_mode", mode: this.localToggles.manifold_mode });
    }
  }

  _syncToggles() {
    if (this.wcBtn) this.wcBtn.setAttribute("aria-pressed", String(Boolean(this.localToggles.wc_zero)));
    if (this.eligBtn) this.eligBtn.setAttribute("aria-pressed", String(Boolean(this.localToggles.elig_zero)));
    if (this.manBtn) this.manBtn.setAttribute("aria-pressed", String(this.localToggles.manifold_mode === "wrong"));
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
    this._streamState = { step: null, mode: null, goal: null, nutrient: null, toxin: null };
    if (this.streamList) this.streamList.textContent = "";
  }

  _updateStream(frame) {
    const tel = frame.telemetry || {};
    const step = Number(tel.step ?? 0);
    const tVal = Number(tel.t ?? step * 0.1);
    const mode = String(frame.world?.amoeba?.mode || tel.mode || "think");
    const gCap = Number(tel.goal_captures ?? 0);
    const nCap = Number(tel.nutrient_captures ?? 0);
    const tHit = Number(tel.toxin_hits ?? 0);
    let st = this._streamState;
    if (st.step !== null && step < st.step) {
      this._clearStream();
      st = this._streamState;
    }
    if (st.step === step) return;
    if (this.streamSub) this.streamSub.textContent = mode === "act" ? "GLIDING · ACT" : "FEELERS · THINK";

    if (st.step === null) {
      this._pushStream("DARKFIELD", "tag-learn", `Microscope active (${frame.organism_id}, seed ${tel.seed ?? "?"})`, tVal);
    } else {
      if (gCap > st.goal) this._pushStream("GOAL ★", "tag-goal", `+0.40 Golden Colony engulfed! Viability ${Number(tel.viability ?? 0).toFixed(2)}`, tVal);
      if (nCap > st.nutrient) this._pushStream("LEARN +", "tag-nutrient", `+0.28 Spore Colony absorbed · reinforcing local eligibility (${Number(tel.elig_norm ?? 0).toFixed(2)})`, tVal);
      if (tHit > st.toxin) this._pushStream("TOXIN −", "tag-toxin", `-0.35 Dark Toxin Cavity hit · negative credit & revaluation`, tVal);
      if (mode !== st.mode) {
        if (mode === "act") this._pushStream("ACT", "tag-act", `Coherence locked (${Number(tel.coherence ?? 0).toFixed(2)}) → pseudopod glide`, tVal);
        else this._pushStream("THINK", "tag-think", `Extending bioluminescent E_plan feeler tendrils`, tVal);
      }
    }
    st.step = step;
    st.mode = mode;
    st.goal = gCap;
    st.nutrient = nCap;
    st.toxin = tHit;
  }

  sendCommand(obj) {
    const tVal = Number(this.latestFrame?.telemetry?.t ?? 0);
    if (obj?.cmd === "move_goal") this._pushStream("USER", "tag-cmd", `Moved Golden Colony to (${Number(obj.x).toFixed(2)}, ${Number(obj.y).toFixed(2)})`, tVal);
    if (obj?.cmd === "flip_entity") this._pushStream("USER", "tag-cmd", `Flipped Spore ↔ Toxin Cavity polarity`, tVal);
    if (obj?.cmd === "drop_distractor") this._pushStream("USER", "tag-cmd", `Dropped violet interference wave`, tVal);
    const raw = JSON.stringify(obj);
    if (this.ws && this.ws.readyState === WebSocket.OPEN) this.ws.send(raw);
    else this.pendingCmds.push(raw);
  }

  _connectWebSocket() {
    const proto = window.location.protocol === "https:" ? "wss:" : "ws:";
    const ws = new WebSocket(`${proto}//${window.location.host}/ws`);
    this.ws = ws;
    ws.onopen = () => {
      if (this.connPill) {
        this.connPill.textContent = "STREAMING";
        this.connPill.classList.add("connected");
      }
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
      if (this.connPill) {
        this.connPill.textContent = "RECONNECTING";
        this.connPill.classList.remove("connected");
      }
      window.setTimeout(() => this._connectWebSocket(), 400);
    };
  }

  _applyFrame(raw) {
    const frame = normalizeFrame(raw);
    if (!frame) return;
    this.latestFrame = frame;
    const tel = frame.telemetry || {};
    const iv = tel.interventions || {};
    const now = performance.now();
    if (now - this.toggleAt.wc_zero > 350 && typeof iv.wc_zero === "boolean") this.localToggles.wc_zero = iv.wc_zero;
    if (now - this.toggleAt.elig_zero > 350 && typeof iv.elig_zero === "boolean") this.localToggles.elig_zero = iv.elig_zero;
    if (now - this.toggleAt.manifold_mode > 350 && typeof iv.manifold_mode === "string") this.localToggles.manifold_mode = iv.manifold_mode;
    this._syncToggles();

    if (this.connPill) {
      if (tel.paused) {
        this.connPill.textContent = "PAUSED";
        this.connPill.classList.add("paused");
        this.connPill.classList.remove("connected");
      } else if (this.ws && this.ws.readyState === WebSocket.OPEN) {
        this.connPill.textContent = "STREAMING";
        this.connPill.classList.add("connected");
        this.connPill.classList.remove("paused");
      }
    }
    if (this.sourcePill) {
      const isRep = frame.source_mode === "replay";
      this.sourcePill.textContent = `${isRep ? "REPLAY" : "LIVE"} · ${frame.organism_id}`;
      this.sourcePill.classList.toggle("replay-active", isRep);
    }
    if (this.manifoldPill) {
      const isWrong = (iv.manifold_mode || frame.world?.manifold_mode) === "wrong";
      this.manifoldPill.textContent = isWrong ? "SO(4) MISMATCH" : "Sp(2) MATCHED";
      this.manifoldPill.classList.toggle("wrong", isWrong);
    }
    if (this.dishModeBadge) {
      this.dishModeBadge.textContent = String(frame.world?.amoeba?.mode || tel.mode) === "act" ? "ACT / GLIDE" : "THINK / TENDRILS";
    }
    if (this.constBadge) {
      this.constBadge.textContent = `CONSTELLATION: ${String(frame.constellations?.active_type || "none").toUpperCase()}`;
    }

    const setTxt = (id, txt) => {
      const el = document.getElementById(id);
      if (el && el.textContent !== txt) el.textContent = txt;
    };
    setTxt("hud-viability", Number(tel.viability ?? 1.0).toFixed(2));
    setTxt("hud-captures", `${Number(tel.goal_captures ?? 0) + Number(tel.nutrient_captures ?? 0)} / ${Number(tel.toxin_hits ?? 0)}`);
    setTxt("hud-node-count", String(frame.nodes.length));
    setTxt("hud-edge-count", String(frame.edges.length));
    setTxt("tel-step", String(tel.step ?? 0));
    setTxt("tel-time", Number(tel.t ?? 0).toFixed(2));
    setTxt("tel-coh", Number(tel.coherence ?? 0).toFixed(3));
    setTxt("tel-align", Number(tel.plan_success_rate ?? 0).toFixed(3));
    setTxt("tel-wc", Number(tel.wc_norm ?? 0).toFixed(3));
    setTxt("tel-elig", Number(tel.elig_norm ?? 0).toFixed(3));
    setTxt("tel-energy", Number(tel.energy ?? 0).toFixed(2));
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
  new DarkfieldObservatoryApp(initial);
}

await boot();
