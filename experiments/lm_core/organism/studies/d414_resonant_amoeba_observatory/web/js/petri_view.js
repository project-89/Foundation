// Left View: HiDPI 2D Living Resonant Amoeba & Non-Abelian Petri Dish.
// Maps normalized world domain [-1, 1]^2 linearly edge-to-edge across the square canvas.
// Renders generic `world` + `nodes` physics snapshots (with a phase-space coherence
// portrait fallback when `world` is null for non-dish organisms); the 4x4 `GRAY_CODES`
// sector grid overlay is `d414`-specific when `world` is present.
// All visuals are driven strictly by physics snapshot state (zero wall-clock animations).

const GRAY_CODES = ["00", "01", "11", "10"];

function clamp(v, lo, hi) {
  return Math.max(lo, Math.min(hi, v));
}

export class PetriView {
  constructor(canvas, onCommand) {
    this.canvas = canvas;
    this.ctx = canvas.getContext("2d");
    this.onCommand = onCommand;
    this.frame = null;
    this.wake = [];
    this.lastStep = null;
    this.lastPhysTime = null;
    this.lastPos = null;
    this._prevCaptures = { goal: null, nutrient: null, toxin: null };
    this._ripples = [];
    this._dishFlash = { r: 0, g: 0, b: 0, alpha: 0 };
    this._fluidParticles = this._initFluidParticles(220);
    this.fieldCache = {
      key: "",
      offscreen: document.createElement("canvas"),
    };
    this.fieldCache.offscreen.width = 64;
    this.fieldCache.offscreen.height = 64;
    this.bgCache = {
      key: "",
      canvas: document.createElement("canvas"),
    };
    this._needsDraw = true;
    this._needsResizeDraw = false;
    this.paintCount = 0;
    this._cssSize = 0;

    this._initSprites();
    this._bindEvents();
    this._resizeCanvas(true);
    this.ro = new ResizeObserver(() => this._resizeCanvas(false));
    if (canvas.parentElement) this.ro.observe(canvas.parentElement);
    this.ro.observe(canvas);
  }

  _initSprites() {
    const mkGlow = (stops) => {
      const c = document.createElement("canvas");
      c.width = 64;
      c.height = 64;
      const g = c.getContext("2d");
      const grad = g.createRadialGradient(32, 32, 1, 32, 32, 31);
      for (const [off, col] of stops) grad.addColorStop(off, col);
      g.fillStyle = grad;
      g.fillRect(0, 0, 64, 64);
      return c;
    };
    this._sprites = {
      goal: mkGlow([
        [0, "rgba(255, 224, 120, 0.92)"],
        [0.38, "rgba(255, 195, 72, 0.42)"],
        [1, "rgba(255, 195, 72, 0.0)"],
      ]),
      nutrient: mkGlow([
        [0, "rgba(180, 255, 226, 0.95)"],
        [0.45, "rgba(52, 245, 168, 0.70)"],
        [1, "rgba(52, 245, 168, 0.0)"],
      ]),
      toxin: mkGlow([
        [0, "rgba(255, 92, 125, 0.88)"],
        [0.45, "rgba(255, 45, 88, 0.35)"],
        [1, "rgba(255, 45, 88, 0.0)"],
      ]),
    };
  }

  _resizeCanvas(fromRender = false) {
    const parent = this.canvas.parentElement;
    let availW = 360;
    let availH = 360;
    if (parent) {
      const pr = parent.getBoundingClientRect();
      const cs = getComputedStyle(parent);
      const padX = (parseFloat(cs.paddingLeft) || 0) + (parseFloat(cs.paddingRight) || 0);
      const padY = (parseFloat(cs.paddingTop) || 0) + (parseFloat(cs.paddingBottom) || 0);
      if (pr.width > 0) availW = Math.max(64, pr.width - padX);
      if (pr.height > 0) availH = Math.max(64, pr.height - padY);
    } else {
      const rect = this.canvas.getBoundingClientRect();
      if (rect.width > 0) availW = rect.width;
      if (rect.height > 0) availH = rect.height;
    }
    const maxCss = window.innerWidth <= 960 ? 340 : 660;
    const cssSize = Math.max(64, Math.floor(Math.min(availW, availH, maxCss)));
    if (this._cssSize !== cssSize) {
      this._cssSize = cssSize;
      this.canvas.style.width = `${cssSize}px`;
      this.canvas.style.height = `${cssSize}px`;
    }
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const px = Math.round(cssSize * dpr);
    if (this.canvas.width !== px || this.canvas.height !== px) {
      this.canvas.width = px;
      this.canvas.height = px;
      this._needsDraw = true;
      this._needsResizeDraw = true;
      if (!fromRender && this.frame) {
        this.render(true);
      }
    }
  }

  _bindEvents() {
    this.canvas.addEventListener("click", (e) => {
      const rect = this.canvas.getBoundingClientRect();
      if (rect.width <= 0 || rect.height <= 0) return;
      const wx = ((e.clientX - rect.left) / rect.width) * 2.0 - 1.0;
      const wy = 1.0 - ((e.clientY - rect.top) / rect.height) * 2.0;

      const world = this.frame ? this.frame.world : null;
      if (!world || !Array.isArray(world.entities)) {
        return;
      }

      let best = null;
      let bestDist = Infinity;
      for (const ent of world.entities) {
        if (ent.kind !== "nutrient" && ent.kind !== "toxin") continue;
        if (ent.active === false) continue;
        const dx = Number(ent.x) - wx;
        const dy = Number(ent.y) - wy;
        const d = Math.hypot(dx, dy);
        if (d < bestDist) {
          bestDist = d;
          best = ent;
        }
      }

      const flipThreshold = e.shiftKey ? 0.19 : 0.082;
      if (best && bestDist <= flipThreshold) {
        this.onCommand({ cmd: "flip_entity", id: Number(best.id) });
      } else {
        this.onCommand({
          cmd: "move_goal",
          x: Number(clamp(wx, -0.92, 0.92).toFixed(4)),
          y: Number(clamp(wy, -0.92, 0.92).toFixed(4)),
        });
      }
    });
  }

  _initFluidParticles(count) {
    const pts = [];
    const golden = 2.399963229728653;
    for (let i = 0; i < count; i++) {
      const r = 0.91 * Math.sqrt((i + 0.5) / count);
      const th = i * golden;
      pts.push({
        x: Math.cos(th) * r,
        y: Math.sin(th) * r,
        vx: 0,
        vy: 0,
        size: 0.75 + ((i * 37) % 10) * 0.14,
        hueShift: ((i * 53) % 100) / 100,
      });
    }
    return pts;
  }

  _spawnRipple(wx, wy, kind, wColor) {
    this._ripples.push({
      x: wx,
      y: wy,
      r: 0.04,
      maxR: kind === "goal" ? 0.62 : 0.44,
      alpha: 0.95,
      color: wColor,
      kind,
    });
    if (this._ripples.length > 12) this._ripples.shift();
    if (kind === "goal") {
      this._dishFlash = { r: 255, g: 214, b: 92, alpha: 0.34 };
    } else if (kind === "nutrient") {
      this._dishFlash = { r: 52, g: 245, b: 168, alpha: 0.26 };
    } else if (kind === "toxin") {
      this._dishFlash = { r: 255, g: 68, b: 108, alpha: 0.32 };
    }
  }

  _stepFluidParticles(dtPhys, world) {
    if (dtPhys <= 0 || !world || !world.amoeba) return;
    const am = world.amoeba;
    const ax = Number(am.x ?? 0);
    const ay = Number(am.y ?? 0);
    const avx = Number(am.vx ?? 0);
    const avy = Number(am.vy ?? 0);
    const isWrong = world.manifold_mode === "wrong";
    const dishR = Number(world.dish_radius ?? 0.96) - 0.025;
    const entities = Array.isArray(world.entities) ? world.entities : [];

    const damp = Math.exp(-3.4 * dtPhys);
    for (let i = 0; i < this._fluidParticles.length; i++) {
      const p = this._fluidParticles[i];
      // Ambient gentle gauge-field swirl inside fluid medium
      const swirl = isWrong ? -0.22 : 0.14;
      let fx = -p.y * swirl;
      let fy = p.x * swirl;

      // Hydrodynamic push + viscous wake around moving amoeba blob
      const dx = p.x - ax;
      const dy = p.y - ay;
      const d2 = dx * dx + dy * dy + 0.004;
      const d = Math.sqrt(d2);
      if (d < 0.34) {
        const push = (0.34 - d) / 0.34;
        // Soft radial displacement away from membrane + entrained slipstream
        fx += (dx / d) * push * 0.62 + avx * push * 0.55;
        fy += (dy / d) * push * 0.62 + avy * push * 0.55;
      }

      // Subtle micro-eddies around active nutrients, goal, and toxins
      for (let j = 0; j < entities.length; j++) {
        const e = entities[j];
        if (e.active === false || e.kind === "distractor") continue;
        const ex = p.x - Number(e.x);
        const ey = p.y - Number(e.y);
        const ed2 = ex * ex + ey * ey;
        if (ed2 < 0.055 && ed2 > 1e-5) {
          const ed = Math.sqrt(ed2);
          const s = (0.235 - ed) * (e.kind === "toxin" ? -0.9 : 0.7);
          fx += (-ey / ed) * s;
          fy += (ex / ed) * s;
        }
      }

      p.vx = (p.vx + fx * dtPhys) * damp;
      p.vy = (p.vy + fy * dtPhys) * damp;
      p.x += p.vx * dtPhys;
      p.y += p.vy * dtPhys;

      const r = Math.hypot(p.x, p.y);
      if (r > dishR && r > 1e-8) {
        const nx = p.x / r;
        const ny = p.y / r;
        p.x = dishR * nx;
        p.y = dishR * ny;
        const vn = p.vx * nx + p.vy * ny;
        if (vn > 0) {
          p.vx -= 1.6 * vn * nx;
          p.vy -= 1.6 * vn * ny;
        }
      }
    }

    // Advance shockwave ripples & dish fluid flash strictly by physics dt
    for (let i = this._ripples.length - 1; i >= 0; i--) {
      const rp = this._ripples[i];
      rp.r += dtPhys * 1.15;
      rp.alpha = Math.max(0, 1.0 - rp.r / rp.maxR);
      if (rp.r >= rp.maxR || rp.alpha <= 0.01) {
        this._ripples.splice(i, 1);
      }
    }
    if (this._dishFlash.alpha > 0.002) {
      this._dishFlash.alpha *= Math.exp(-3.2 * dtPhys);
      if (this._dishFlash.alpha < 0.002) this._dishFlash.alpha = 0;
    }
  }

  setFrame(frame) {
    const hadFrame = Boolean(this.frame);
    this.frame = frame;
    this._needsDraw = true;
    if (!frame) return;

    const tel = frame.telemetry || {};
    const step = Number(tel.step ?? 0);
    const physTime = Number(tel.t ?? step * 0.1);
    const resetHappened = this.lastStep !== null && step < this.lastStep;
    let dtPhys = 0;
    if (resetHappened) {
      this.wake.length = 0;
      this.lastPos = null;
      this._ripples.length = 0;
      this._dishFlash = { r: 0, g: 0, b: 0, alpha: 0 };
      this._fluidParticles = this._initFluidParticles(220);
      this._prevCaptures = { goal: null, nutrient: null, toxin: null };
    } else if (this.lastStep !== null && (step !== this.lastStep || physTime !== this.lastPhysTime)) {
      const rawDt = physTime - (this.lastPhysTime ?? physTime);
      dtPhys = rawDt > 0 ? Math.min(0.4, rawDt) : 0.08;
    }
    this.lastStep = step;
    this.lastPhysTime = physTime;

    const world = frame.world;
    if (world && world.amoeba) {
      const ax = Number(world.amoeba.x);
      const ay = Number(world.amoeba.y);

      // Detect capture events strictly from telemetry deltas to trigger bioluminescent flashes
      const gCap = Number(tel.goal_captures ?? 0);
      const nCap = Number(tel.nutrient_captures ?? 0);
      const tHit = Number(tel.toxin_hits ?? 0);
      if (this._prevCaptures.goal !== null) {
        if (gCap > this._prevCaptures.goal) {
          this._spawnRipple(ax, ay, "goal", [255, 214, 92]);
        }
        if (nCap > this._prevCaptures.nutrient) {
          this._spawnRipple(ax, ay, "nutrient", [52, 245, 168]);
        }
        if (tHit > this._prevCaptures.toxin) {
          this._spawnRipple(ax, ay, "toxin", [255, 77, 109]);
        }
      }
      this._prevCaptures = { goal: gCap, nutrient: nCap, toxin: tHit };

      if (dtPhys > 0) {
        this._stepFluidParticles(dtPhys, world);
      }

      const moved =
        !this.lastPos ||
        Math.hypot(ax - this.lastPos[0], ay - this.lastPos[1]) > 0.002;
      if (moved) {
        this.wake.push({
          x: ax,
          y: ay,
          mode: String(world.amoeba.mode || "think"),
          viability: Number(world.amoeba.viability ?? 1.0),
        });
        if (this.wake.length > 64) this.wake.shift();
        this.lastPos = [ax, ay];
      }
    }
    if (!hadFrame) {
      this.render(true);
    }
  }

  _toPx(wx, wy, w, h) {
    return [((wx + 1.0) * 0.5) * w, (1.0 - (wy + 1.0) * 0.5) * h];
  }

  _updateCurvatureTexture(grid, manifoldMode) {
    if (!Array.isArray(grid) || grid.length === 0) return;
    const rows = grid.length;
    const cols = Array.isArray(grid[0]) ? grid[0].length : 0;
    if (cols === 0) return;

    let minV = Infinity;
    let maxV = -Infinity;
    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < cols; c++) {
        const v = Number(grid[r][c]);
        if (v < minV) minV = v;
        if (v > maxV) maxV = v;
      }
    }
    const key = `${manifoldMode}:${rows}x${cols}:${minV.toFixed(4)}:${maxV.toFixed(4)}`;
    if (this.fieldCache.key === key) return;
    this.fieldCache.key = key;

    const off = this.fieldCache.offscreen;
    const octx = off.getContext("2d");
    const ow = off.width;
    const oh = off.height;
    const img = octx.createImageData(ow, oh);
    const data = img.data;
    const span = Math.max(1e-5, maxV - minV);
    const isWrong = manifoldMode === "wrong";

    for (let py = 0; py < oh; py++) {
      const gy = (1.0 - py / (oh - 1)) * (rows - 1);
      const r0 = Math.floor(gy);
      const r1 = Math.min(rows - 1, r0 + 1);
      const ty = gy - r0;
      for (let px = 0; px < ow; px++) {
        const gx = (px / (ow - 1)) * (cols - 1);
        const c0 = Math.floor(gx);
        const c1 = Math.min(cols - 1, c0 + 1);
        const tx = gx - c0;

        const v00 = Number(grid[r0][c0]);
        const v10 = Number(grid[r0][c1]);
        const v01 = Number(grid[r1][c0]);
        const v11 = Number(grid[r1][c1]);
        const v =
          (1 - ty) * ((1 - tx) * v00 + tx * v10) +
          ty * ((1 - tx) * v01 + tx * v11);
        const u = clamp((v - minV) / span, 0, 1);

        const idx = (py * ow + px) * 4;
        if (isWrong) {
          data[idx] = Math.round(38 + 160 * u);
          data[idx + 1] = Math.round(14 + 48 * (1 - u) + 35 * u * u);
          data[idx + 2] = Math.round(34 + 62 * (1 - u));
          data[idx + 3] = Math.round(45 + 115 * u);
        } else {
          data[idx] = Math.round(8 + 26 * u);
          data[idx + 1] = Math.round(24 + 98 * u);
          data[idx + 2] = Math.round(52 + 128 * u);
          data[idx + 3] = Math.round(42 + 95 * u);
        }
      }
    }
    octx.putImageData(img, 0, 0);
  }

  _ensureStaticBg(w, h, world) {
    const dishR = Number(world.dish_radius ?? 0.96);
    const mm = String(world.manifold_mode || "matched");
    const grid = world.curvature_grid;
    const gridTag = Array.isArray(grid) && grid.length > 0 ? `${grid.length}:${Number(grid[0][0]).toFixed(3)}` : "none";
    const key = `${w}x${h}:${dishR.toFixed(3)}:${mm}:${gridTag}`;
    if (this.bgCache.key === key) return;
    this.bgCache.key = key;

    const bg = this.bgCache.canvas;
    bg.width = w;
    bg.height = h;
    const bctx = bg.getContext("2d");
    const dishPxR = dishR * w * 0.5;
    const cx = w * 0.5;
    const cy = h * 0.5;
    const isWrong = mm === "wrong";

    const bgGrad = bctx.createRadialGradient(cx, cy, w * 0.04, cx, cy, w * 0.54);
    bgGrad.addColorStop(0, "#0a152e");
    bgGrad.addColorStop(0.75, "#050b1b");
    bgGrad.addColorStop(1, "#02040a");
    bctx.fillStyle = bgGrad;
    bctx.fillRect(0, 0, w, h);

    bctx.save();
    bctx.beginPath();
    bctx.arc(cx, cy, dishPxR, 0, Math.PI * 2);
    bctx.clip();

    if (Array.isArray(grid)) {
      this._updateCurvatureTexture(grid, mm);
      bctx.save();
      bctx.globalAlpha = 0.85;
      bctx.drawImage(this.fieldCache.offscreen, 0, 0, w, h);
      bctx.restore();
    }

    const cellW = w / 4;
    const cellH = h / 4;
    bctx.strokeStyle = isWrong ? "rgba(255, 110, 140, 0.13)" : "rgba(92, 180, 255, 0.12)";
    bctx.lineWidth = Math.max(1, w * 0.0016);
    for (let k = 1; k < 4; k++) {
      bctx.beginPath();
      bctx.moveTo(k * cellW, 0);
      bctx.lineTo(k * cellW, h);
      bctx.stroke();
      bctx.beginPath();
      bctx.moveTo(0, k * cellH);
      bctx.lineTo(w, k * cellH);
      bctx.stroke();
    }

    bctx.font = `${Math.max(9, Math.round(w * 0.017))}px "SF Mono", Menlo, monospace`;
    bctx.fillStyle = isWrong ? "rgba(255, 165, 180, 0.25)" : "rgba(140, 210, 255, 0.24)";
    for (let r = 0; r < 4; r++) {
      for (let c = 0; c < 4; c++) {
        bctx.fillText(`${GRAY_CODES[c]}:${GRAY_CODES[3 - r]}`, c * cellW + w * 0.014, r * cellH + h * 0.032);
      }
    }

    bctx.strokeStyle = isWrong ? "rgba(255, 120, 110, 0.14)" : "rgba(56, 232, 255, 0.14)";
    for (const frac of [0.33, 0.66]) {
      bctx.beginPath();
      bctx.arc(cx, cy, dishPxR * frac, 0, Math.PI * 2);
      bctx.stroke();
    }
    bctx.restore();
  }

  _computePacemakerPhase(nodes) {
    if (!Array.isArray(nodes) || nodes.length === 0) return 0;
    let sumC = 0;
    let sumS = 0;
    let count = 0;
    for (let i = 0; i < nodes.length; i++) {
      const nd = nodes[i];
      if (String(nd.region || "").toLowerCase() === "pacemaker") {
        const ph = Number(nd.phase ?? 0);
        sumC += Math.cos(ph);
        sumS += Math.sin(ph);
        count += 1;
      }
    }
    if (count === 0) {
      for (let i = 0; i < nodes.length; i++) {
        const ph = Number(nodes[i].phase ?? 0);
        sumC += Math.cos(ph);
        sumS += Math.sin(ph);
        count += 1;
      }
    }
    return count > 0 ? Math.atan2(sumS, sumC) : 0;
  }

  render(force = false) {
    this._resizeCanvas(true);
    if (!force && !this._needsDraw && !this._needsResizeDraw) {
      return;
    }
    this._needsDraw = false;
    this._needsResizeDraw = false;
    const ctx = this.ctx;
    const w = this.canvas.width;
    const h = this.canvas.height;
    if (w <= 0 || h <= 0) return;

    this.paintCount += 1;
    const frame = this.frame;
    if (!frame) {
      ctx.fillStyle = "#040814";
      ctx.fillRect(0, 0, w, h);
      this._renderWaiting(ctx, w, h);
      return;
    }

    if (!frame.world) {
      ctx.fillStyle = "#040814";
      ctx.fillRect(0, 0, w, h);
      this._renderPhasePortrait(ctx, w, h, frame);
      return;
    }

    const world = frame.world;
    const tel = frame.telemetry || {};
    const physTime = Number(tel.t ?? 0);
    const nodes = Array.isArray(frame.nodes) ? frame.nodes : [];
    const pmPhase = this._computePacemakerPhase(nodes);
    const dishR = Number(world.dish_radius ?? 0.96);
    const dishPxR = dishR * w * 0.5;
    const cx = w * 0.5;
    const cy = h * 0.5;
    const isWrongWorld = world.manifold_mode === "wrong";
    const isWrongInternal = (tel.interventions?.manifold_mode === "wrong") || isWrongWorld;

    this._ensureStaticBg(w, h, world);
    ctx.drawImage(this.bgCache.canvas, 0, 0);

    // Active amoeba coset sector highlight
    const am = world.amoeba || { x: 0, y: 0, vx: 0, vy: 0, heading: 0, mode: "think", viability: 1.0, radius: 0.065, contour_radii: [] };
    const colIdx = clamp(Math.floor(((Number(am.x) + 1) * 0.5) * 4), 0, 3);
    const rowIdx = clamp(Math.floor(((1 - (Number(am.y) + 1) * 0.5)) * 4), 0, 3);
    const cellW = w / 4;
    const cellH = h / 4;

    ctx.fillStyle = isWrongWorld ? "rgba(255, 77, 109, 0.07)" : "rgba(56, 232, 255, 0.05)";
    ctx.fillRect(colIdx * cellW, rowIdx * cellH, cellW, cellH);

    // Clip dynamic fluid medium, ripples, and wakes cleanly inside circular dish
    ctx.save();
    ctx.beginPath();
    ctx.arc(cx, cy, dishPxR, 0, Math.PI * 2);
    ctx.clip();

    // Fluid-medium capture color wash flash (emerald / gold / crimson bloom)
    if (this._dishFlash.alpha > 0.002) {
      const fl = this._dishFlash;
      const fGrad = ctx.createRadialGradient(cx, cy, dishPxR * 0.05, cx, cy, dishPxR);
      fGrad.addColorStop(0, `rgba(${fl.r}, ${fl.g}, ${fl.b}, ${(fl.alpha * 0.95).toFixed(3)})`);
      fGrad.addColorStop(0.65, `rgba(${fl.r}, ${fl.g}, ${fl.b}, ${(fl.alpha * 0.42).toFixed(3)})`);
      fGrad.addColorStop(1, `rgba(${fl.r}, ${fl.g}, ${fl.b}, 0.0)`);
      ctx.fillStyle = fGrad;
      ctx.fillRect(0, 0, w, h);
    }

    // Living hydrodynamic fluid-particle medium (batched into 3 draw calls for 60fps speed)
    const amX = Number(am.x ?? 0);
    const amY = Number(am.y ?? 0);
    const scalePx = w / 420;
    const fl = this._dishFlash;
    const hasFlash = fl.alpha > 0.06;
    const colBase = hasFlash
      ? `rgba(${fl.r}, ${fl.g}, ${fl.b}, 0.42)`
      : isWrongWorld
      ? "rgba(255, 130, 165, 0.28)"
      : "rgba(92, 212, 255, 0.28)";
    const colBright = hasFlash
      ? `rgba(${fl.r}, ${fl.g}, ${fl.b}, 0.82)`
      : isWrongWorld
      ? "rgba(255, 178, 198, 0.64)"
      : "rgba(116, 255, 224, 0.66)";

    ctx.fillStyle = colBase;
    ctx.beginPath();
    const brightPts = [];
    for (let i = 0; i < this._fluidParticles.length; i++) {
      const p = this._fluidParticles[i];
      const [px, py] = this._toPx(p.x, p.y, w, h);
      const nearAm = Math.abs(p.x - amX) < 0.34 && Math.abs(p.y - amY) < 0.34;
      const spd = Math.abs(p.vx) + Math.abs(p.vy);
      const rad = Math.max(1.1, p.size * scalePx * (nearAm ? 1.35 : 1.0));
      if (nearAm || spd > 0.08) {
        brightPts.push(px, py, rad, p.vx, p.vy);
      } else {
        ctx.moveTo(px + rad, py);
        ctx.arc(px, py, rad, 0, Math.PI * 2);
      }
    }
    ctx.fill();

    if (brightPts.length > 0) {
      ctx.fillStyle = colBright;
      ctx.beginPath();
      for (let k = 0; k < brightPts.length; k += 5) {
        const px = brightPts[k];
        const py = brightPts[k + 1];
        const rad = brightPts[k + 2];
        ctx.moveTo(px + rad, py);
        ctx.arc(px, py, rad, 0, Math.PI * 2);
      }
      ctx.fill();

      ctx.strokeStyle = colBright;
      ctx.lineWidth = Math.max(1.0, 1.15 * scalePx);
      ctx.beginPath();
      for (let k = 0; k < brightPts.length; k += 5) {
        const px = brightPts[k];
        const py = brightPts[k + 1];
        const vx = brightPts[k + 3];
        const vy = brightPts[k + 4];
        if (Math.abs(vx) + Math.abs(vy) > 0.06) {
          ctx.moveTo(px, py);
          ctx.lineTo(px - vx * w * 0.045, py + vy * h * 0.045);
        }
      }
      ctx.stroke();
    }

    // Expanding reward/goal/toxin shockwave ripples
    for (let i = 0; i < this._ripples.length; i++) {
      const rp = this._ripples[i];
      const [rx, ry] = this._toPx(rp.x, rp.y, w, h);
      const rPx = rp.r * w * 0.5;
      const [cr, cg, cb] = rp.color;
      ctx.strokeStyle = `rgba(${cr}, ${cg}, ${cb}, ${(rp.alpha * 0.88).toFixed(3)})`;
      ctx.lineWidth = Math.max(2.0, w * 0.006 * rp.alpha);
      ctx.beginPath();
      ctx.arc(rx, ry, rPx, 0, Math.PI * 2);
      ctx.stroke();
      ctx.strokeStyle = `rgba(${cr}, ${cg}, ${cb}, ${(rp.alpha * 0.38).toFixed(3)})`;
      ctx.lineWidth = Math.max(1.2, w * 0.003);
      ctx.beginPath();
      ctx.arc(rx, ry, rPx * 0.72, 0, Math.PI * 2);
      ctx.stroke();
    }

    // Hydrodynamic wake trail (batched by opacity bucket for crisp speed)
    if (this.wake.length > 1) {
      ctx.lineCap = "round";
      const nW = this.wake.length;
      const bands = [
        [1, Math.floor(nW * 0.45), 0.14, w * 0.005],
        [Math.max(1, Math.floor(nW * 0.45)), Math.floor(nW * 0.78), 0.26, w * 0.009],
        [Math.max(1, Math.floor(nW * 0.78)), nW, 0.42, w * 0.015],
      ];
      for (const [lo, hi, al, lw] of bands) {
        if (hi <= lo) continue;
        ctx.strokeStyle = am.mode === "act"
          ? `rgba(52, 245, 168, ${al})`
          : `rgba(56, 232, 255, ${(al * 0.8).toFixed(2)})`;
        ctx.lineWidth = Math.max(1.2, lw);
        ctx.beginPath();
        for (let i = lo; i < hi; i++) {
          const p0 = this._toPx(this.wake[i - 1].x, this.wake[i - 1].y, w, h);
          const p1 = this._toPx(this.wake[i].x, this.wake[i].y, w, h);
          ctx.moveTo(p0[0], p0[1]);
          ctx.lineTo(p1[0], p1[1]);
        }
        ctx.stroke();
      }
    }

    // Entities: distractors, toxins, nutrients, goal beacon
    const entities = Array.isArray(world.entities) ? world.entities : [];
    for (const ent of entities) {
      if (ent.active === false) continue;
      const [ex, ey] = this._toPx(Number(ent.x), Number(ent.y), w, h);
      const er = Math.max(5, Number(ent.radius ?? 0.05) * w * 0.5);
      if (ent.kind === "distractor") {
        this._drawDistractor(ctx, ex, ey, er, w, physTime);
      } else if (ent.kind === "toxin") {
        this._drawToxin(ctx, ex, ey, er, physTime);
      } else if (ent.kind === "nutrient") {
        this._drawNutrient(ctx, ex, ey, er, physTime, pmPhase);
      } else if (ent.kind === "goal") {
        this._drawGoal(ctx, ex, ey, er, w, physTime, pmPhase);
      }
    }

    // Projective E_plan feeler trajectories
    const feelers = Array.isArray(world.feelers) ? world.feelers : [];
    if (feelers.length > 0) {
      this._drawFeelers(ctx, feelers, am, w, h, physTime, pmPhase);
    }

    // Living Resonant Amoeba (48-point physics-driven Fourier contour)
    this._drawAmoeba(ctx, am, nodes, w, h, physTime, pmPhase, isWrongInternal);
    ctx.restore();

    // Dish perimeter rim glow (coherence-modulated, world manifold geometry)
    const coh = clamp(Number(tel.coherence ?? 0.4), 0, 1);
    ctx.strokeStyle = isWrongWorld
      ? `rgba(255, 77, 109, ${(0.55 + 0.35 * coh).toFixed(3)})`
      : `rgba(56, 232, 255, ${(0.45 + 0.4 * coh).toFixed(3)})`;
    ctx.lineWidth = Math.max(2, w * 0.0045);
    ctx.beginPath();
    ctx.arc(cx, cy, dishPxR, 0, Math.PI * 2);
    ctx.stroke();

    // Subtle viability arc along bottom rim
    const viabFrac = clamp(Number(am.viability ?? 1.0) / 1.5, 0, 1);
    ctx.strokeStyle = viabFrac > 0.35 ? "#34f5a8" : "#ff4d6d";
    ctx.lineWidth = Math.max(2.5, w * 0.0055);
    ctx.beginPath();
    const startAng = Math.PI * 0.65;
    const arcSpan = Math.PI * 0.7 * viabFrac;
    ctx.arc(cx, cy, dishPxR + w * 0.012, startAng, startAng + arcSpan);
    ctx.stroke();
  }

  _drawGoal(ctx, ex, ey, er, w, physTime, pmPhase) {
    const pulse = 1.0 + 0.14 * Math.sin(pmPhase + physTime * 3.4);
    const gr = er * 2.6 * pulse;
    ctx.drawImage(this._sprites.goal, ex - gr, ey - gr, gr * 2, gr * 2);

    ctx.save();
    ctx.translate(ex, ey);
    ctx.rotate(physTime * 0.9);
    ctx.strokeStyle = "rgba(255, 220, 118, 0.88)";
    ctx.lineWidth = Math.max(1.5, w * 0.003);
    ctx.beginPath();
    ctx.arc(0, 0, er * 1.15, 0, Math.PI * 1.45);
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(0, 0, er * 1.5, Math.PI, Math.PI * 2.35);
    ctx.stroke();
    ctx.restore();

    ctx.fillStyle = "#fff1b8";
    ctx.beginPath();
    ctx.arc(ex, ey, er * 0.42, 0, Math.PI * 2);
    ctx.fill();
  }

  _drawNutrient(ctx, ex, ey, er, physTime, pmPhase) {
    const pulse = 1.0 + 0.08 * Math.sin(pmPhase + physTime * 2.8 + ex * 0.05);
    const gr = er * 1.8 * pulse;
    ctx.drawImage(this._sprites.nutrient, ex - gr, ey - gr, gr * 2, gr * 2);

    ctx.fillStyle = "#34f5a8";
    ctx.strokeStyle = "#b8ffdf";
    ctx.lineWidth = 1.3;
    ctx.beginPath();
    ctx.arc(ex, ey, er * 0.65, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();
  }

  _drawToxin(ctx, ex, ey, er, physTime) {
    const gr = er * 2.1;
    ctx.drawImage(this._sprites.toxin, ex - gr, ey - gr, gr * 2, gr * 2);

    ctx.save();
    ctx.translate(ex, ey);
    ctx.rotate(-physTime * 0.55);
    ctx.fillStyle = "#ff4d6d";
    ctx.strokeStyle = "#ffc2cf";
    ctx.lineWidth = 1.25;
    ctx.beginPath();
    const spikes = 6;
    for (let i = 0; i < spikes * 2; i++) {
      const ang = (i * Math.PI) / spikes;
      const rad = i % 2 === 0 ? er * 0.98 : er * 0.44;
      const px = Math.cos(ang) * rad;
      const py = Math.sin(ang) * rad;
      if (i === 0) ctx.moveTo(px, py);
      else ctx.lineTo(px, py);
    }
    ctx.closePath();
    ctx.fill();
    ctx.stroke();
    ctx.restore();
  }

  _drawDistractor(ctx, ex, ey, er, w, physTime) {
    const phase = (((physTime * 1.4) % 1) + 1) % 1;
    for (let ring = 0; ring < 2; ring++) {
      const t = (phase + ring * 0.5) % 1;
      ctx.strokeStyle = `rgba(196, 181, 253, ${(0.55 * (1 - t)).toFixed(3)})`;
      ctx.lineWidth = Math.max(1.2, w * 0.0028);
      ctx.beginPath();
      ctx.arc(ex, ey, er * (0.65 + t * 1.6), 0, Math.PI * 2);
      ctx.stroke();
    }
    ctx.fillStyle = "#c4b5fd";
    ctx.beginPath();
    ctx.arc(ex, ey, er * 0.45, 0, Math.PI * 2);
    ctx.fill();
  }

  _drawFeelers(ctx, feelers, am, w, h, physTime, pmPhase) {
    const thinking = am.mode === "think";
    const [ax, ay] = this._toPx(Number(am.x), Number(am.y), w, h);

    // Draw candidate branches first, then selected trajectory on top
    const ordered = [...feelers].sort((a, b) => Number(Boolean(a.selected)) - Number(Boolean(b.selected)));
    for (const f of ordered) {
      const pts = Array.isArray(f.points) ? f.points : [];
      if (pts.length === 0) continue;
      const pxPts = [[ax, ay], ...pts.map(([x, y]) => this._toPx(Number(x), Number(y), w, h))];
      const selected = Boolean(f.selected);

      ctx.save();
      ctx.beginPath();
      ctx.moveTo(pxPts[0][0], pxPts[0][1]);
      for (let i = 1; i < pxPts.length - 1; i++) {
        const mx = 0.5 * (pxPts[i][0] + pxPts[i + 1][0]);
        const my = 0.5 * (pxPts[i][1] + pxPts[i + 1][1]);
        ctx.quadraticCurveTo(pxPts[i][0], pxPts[i][1], mx, my);
      }
      const last = pxPts[pxPts.length - 1];
      ctx.lineTo(last[0], last[1]);

      if (selected) {
        ctx.strokeStyle = thinking ? "rgba(56, 248, 255, 0.24)" : "rgba(52, 245, 168, 0.18)";
        ctx.lineWidth = Math.max(4.5, w * 0.013);
        ctx.stroke();
        ctx.strokeStyle = thinking ? "rgba(56, 248, 255, 0.94)" : "rgba(52, 245, 168, 0.62)";
        ctx.lineWidth = Math.max(2.0, w * 0.0052);
      } else {
        ctx.strokeStyle = thinking ? "rgba(167, 139, 250, 0.34)" : "rgba(167, 139, 250, 0.14)";
        ctx.lineWidth = Math.max(1.0, w * 0.0024);
      }
      ctx.stroke();

      // Traveling phase bead along selected feeler (driven by physics t & pacemaker phase)
      if (selected && pxPts.length >= 2) {
        const u = (((physTime * 1.9 + pmPhase / (Math.PI * 2)) % 1) + 1) % 1;
        const segFloat = u * (pxPts.length - 1);
        const s0 = Math.min(pxPts.length - 2, Math.floor(segFloat));
        const st = segFloat - s0;
        const bx = pxPts[s0][0] + (pxPts[s0 + 1][0] - pxPts[s0][0]) * st;
        const by = pxPts[s0][1] + (pxPts[s0 + 1][1] - pxPts[s0][1]) * st;
        ctx.fillStyle = "#ffd166";
        ctx.beginPath();
        ctx.arc(bx, by, Math.max(2.6, w * 0.0065), 0, Math.PI * 2);
        ctx.fill();
      }
      ctx.restore();
    }
  }

  _drawAmoeba(ctx, am, nodes, w, h, physTime, pmPhase, isWrongInternal) {
    const [ax, ay] = this._toPx(Number(am.x), Number(am.y), w, h);
    const heading = Number(am.heading ?? 0);
    const radii = Array.isArray(am.contour_radii) && am.contour_radii.length >= 8
      ? am.contour_radii
      : new Array(32).fill(Number(am.radius ?? 0.065));
    const nPts = radii.length;
    const scale = w * 0.5;
    const viab = clamp(Number(am.viability ?? 1.0), 0, 1.5);
    const lowViab = viab < 0.35;

    const pts = [];
    for (let i = 0; i < nPts; i++) {
      const ang = heading + (i / nPts) * Math.PI * 2;
      const radPx = Math.max(4, Number(radii[i]) * scale);
      pts.push([ax + Math.cos(ang) * radPx, ay - Math.sin(ang) * radPx]);
    }

    const basePxR = Math.max(8, Number(am.radius ?? 0.065) * scale);

    ctx.save();
    ctx.beginPath();
    const firstMidX = 0.5 * (pts[nPts - 1][0] + pts[0][0]);
    const firstMidY = 0.5 * (pts[nPts - 1][1] + pts[0][1]);
    ctx.moveTo(firstMidX, firstMidY);
    for (let i = 0; i < nPts; i++) {
      const next = pts[(i + 1) % nPts];
      const mx = 0.5 * (pts[i][0] + next[0]);
      const my = 0.5 * (pts[i][1] + next[1]);
      ctx.quadraticCurveTo(pts[i][0], pts[i][1], mx, my);
    }
    ctx.closePath();

    // Bioluminescent gelatinous amoeba blob: outer halo + translucent ectoplasm + inner endoplasm gradient
    const blobGrad = ctx.createRadialGradient(
      ax - basePxR * 0.22,
      ay - basePxR * 0.22,
      basePxR * 0.12,
      ax,
      ay,
      basePxR * 1.45
    );
    if (lowViab) {
      blobGrad.addColorStop(0, "rgba(255, 165, 185, 0.85)");
      blobGrad.addColorStop(0.5, "rgba(235, 58, 96, 0.62)");
      blobGrad.addColorStop(1, "rgba(140, 22, 54, 0.35)");
    } else if (am.mode === "act") {
      blobGrad.addColorStop(0, "rgba(180, 255, 232, 0.88)");
      blobGrad.addColorStop(0.52, "rgba(42, 235, 168, 0.60)");
      blobGrad.addColorStop(1, "rgba(16, 130, 128, 0.32)");
    } else {
      blobGrad.addColorStop(0, "rgba(186, 246, 255, 0.86)");
      blobGrad.addColorStop(0.52, "rgba(48, 198, 255, 0.56)");
      blobGrad.addColorStop(1, "rgba(38, 86, 196, 0.30)");
    }
    ctx.lineWidth = Math.max(6.0, w * 0.017);
    ctx.strokeStyle = lowViab
      ? "rgba(255, 77, 109, 0.26)"
      : am.mode === "act"
      ? "rgba(52, 245, 168, 0.30)"
      : "rgba(56, 232, 255, 0.28)";
    ctx.stroke();
    ctx.fillStyle = blobGrad;
    ctx.fill();

    ctx.lineWidth = Math.max(1.8, w * 0.0042);
    ctx.strokeStyle = lowViab ? "#ffd0dc" : am.mode === "act" ? "#c2ffea" : "#c4f7ff";
    ctx.stroke();
    ctx.restore();

    // Internal SO(4) Lie transport mismatch indicator ring around amoeba membrane
    if (isWrongInternal) {
      ctx.save();
      ctx.setLineDash([Math.max(4, w * 0.014), Math.max(3, w * 0.01)]);
      ctx.lineDashOffset = -physTime * w * 0.04;
      ctx.strokeStyle = "rgba(255, 77, 109, 0.92)";
      ctx.lineWidth = Math.max(1.8, w * 0.0045);
      ctx.beginPath();
      ctx.arc(ax, ay, basePxR * 1.32, 0, Math.PI * 2);
      ctx.stroke();
      ctx.restore();
    }

    // Internal oscillator organelle dots (driven directly by frame.nodes phases)
    const sampleStep = Math.max(1, Math.floor(nodes.length / 12));
    for (let k = 0; k < nodes.length && k < sampleStep * 12; k += sampleStep) {
      const nd = nodes[k];
      const ph = Number(nd.phase ?? 0);
      const amp = clamp(Number(nd.amp ?? 0.5), 0.1, 1.2);
      const orbit = basePxR * (0.28 + 0.34 * (k / Math.max(1, nodes.length)));
      const ox = ax + Math.cos(ph) * orbit;
      const oy = ay + Math.sin(ph) * orbit;
      ctx.fillStyle = `rgba(255, 244, 200, ${(0.35 + 0.5 * amp).toFixed(2)})`;
      ctx.beginPath();
      ctx.arc(ox, oy, Math.max(1.3, w * 0.0032), 0, Math.PI * 2);
      ctx.fill();
    }

    // Nucleus (modulated by pacemaker mean phase) + subtle heading arrow
    ctx.fillStyle = lowViab ? "#ff9fb2" : "#ffd166";
    ctx.beginPath();
    ctx.arc(ax, ay, Math.max(3, basePxR * 0.24 * (1 + 0.08 * Math.sin(pmPhase))), 0, Math.PI * 2);
    ctx.fill();

    const hx = ax + Math.cos(heading) * basePxR * 0.72;
    const hy = ay - Math.sin(heading) * basePxR * 0.72;
    ctx.strokeStyle = "rgba(255, 255, 255, 0.75)";
    ctx.lineWidth = Math.max(1.3, w * 0.0025);
    ctx.beginPath();
    ctx.moveTo(ax, ay);
    ctx.lineTo(hx, hy);
    ctx.stroke();
  }

  _renderPhasePortrait(ctx, w, h, frame) {
    const cx = w * 0.5;
    const cy = h * 0.5;
    const R = w * 0.38;
    const nodes = frame.nodes || [];

    ctx.strokeStyle = "rgba(56, 232, 255, 0.22)";
    ctx.lineWidth = 1.5;
    for (const f of [0.4, 0.72, 1.0]) {
      ctx.beginPath();
      ctx.arc(cx, cy, R * f, 0, Math.PI * 2);
      ctx.stroke();
    }

    for (let i = 0; i < nodes.length; i++) {
      const nd = nodes[i];
      const ph = Number(nd.phase ?? 0);
      const amp = clamp(Number(nd.amp ?? 0.5), 0.05, 1.3);
      const px = cx + Math.cos(ph) * R * amp * 0.78;
      const py = cy + Math.sin(ph) * R * amp * 0.78;
      ctx.fillStyle = nd.in_constellation ? "#ffd166" : "rgba(56, 232, 255, 0.78)";
      ctx.beginPath();
      ctx.arc(px, py, nd.in_constellation ? 4.2 : 2.6, 0, Math.PI * 2);
      ctx.fill();
    }

    ctx.fillStyle = "rgba(180, 210, 255, 0.75)";
    ctx.font = `${Math.max(11, Math.round(w * 0.025))}px "SF Mono", Menlo, monospace`;
    ctx.textAlign = "center";
    ctx.fillText(`PHASE PORTRAIT · ${frame.organism_id || "ORGANISM"}`, cx, h - 18);
    ctx.textAlign = "left";
  }

  _renderWaiting(ctx, w, h) {
    const cx = w * 0.5;
    const cy = h * 0.5;
    ctx.strokeStyle = "rgba(56, 232, 255, 0.32)";
    ctx.lineWidth = 1.8;
    for (const frac of [0.14, 0.22, 0.30]) {
      ctx.beginPath();
      ctx.arc(cx, cy, w * frac, 0, Math.PI * 2);
      ctx.stroke();
    }
  }
}
