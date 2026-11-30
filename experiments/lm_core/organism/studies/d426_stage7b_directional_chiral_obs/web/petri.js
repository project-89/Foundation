// WebGL2 Darkfield Particle-Life Stage 7B Chiral & Directional Novelty Renderer (`petri.js`, d426).
// - 4,600 living Particle-Life soup particles + 8,492 crisp Stage 7B physics layer (13,092 GPU particles).
// - Live 44D Sherman-Morrison 8-Ray Directional Novelty Rays + prominent lime-emerald `∇_ego I_t` vector arrow!
// - Toggleable 56x56 multi-story floor atlas, glowing cyan/gold staircase vortices, sealed/opened barriers,
//   whisker-contact chiral highlight, projected logistic `W_seq` corridor waypoint, and interactive canvas tools.

const BLIT_VS = `#version 300 es
in vec2 aPos;
out vec2 vUv;
void main() {
  vUv = aPos * 0.5 + 0.5;
  gl_Position = vec4(aPos, 0.0, 1.0);
}`;

const FADE_FS = `#version 300 es
precision mediump float;
uniform sampler2D uPrev;
uniform float uDecay;
in vec2 vUv;
out vec4 outCol;
void main() {
  vec4 c = texture(uPrev, vUv);
  vec3 rgb = max(vec3(0.0), c.rgb * uDecay - vec3(0.0045));
  outCol = vec4(rgb, 1.0);
}`;

const BLIT_FS = `#version 300 es
precision mediump float;
uniform sampler2D uTrailTex;
uniform sampler2D uCrispTex;
uniform vec2 uAspectScale;
uniform vec2 uCamCenter;
uniform float uCamZoom;
uniform vec3 uDishFlash;
uniform float uDishFlashAlpha;
uniform float uDishRadius;
in vec2 vUv;
out vec4 outCol;
void main() {
  vec2 ndc = vUv * 2.0 - 1.0;
  vec2 worldP = (ndc / uAspectScale) / uCamZoom + uCamCenter;
  float r = length(worldP);
  float edge = smoothstep(uDishRadius + 0.014, uDishRadius - 0.005, r);
  float rim = exp(-pow((r - uDishRadius) * 105.0, 2.0)) * 0.30;

  vec3 trailCol = texture(uTrailTex, vUv).rgb * 0.74;
  vec3 crispCol = texture(uCrispTex, vUv).rgb * 1.62;
  vec3 col = (trailCol + crispCol) * edge;
  col += vec3(0.20, 0.62, 0.76) * rim;
  if (uDishFlashAlpha > 0.001) {
    float radial = smoothstep(uDishRadius, 0.0, r);
    col += uDishFlash * uDishFlashAlpha * (0.25 + 0.75 * radial) * edge;
  }
  float lum = max(col.r, max(col.g, col.b));
  if (lum > 0.001) {
    float mapped = lum / (1.0 + lum * 0.45);
    col = col * (mapped / lum);
  }
  outCol = vec4(col, 1.0);
}`;

const PARTICLE_VS = `#version 300 es
precision highp float;
in vec2 aPos;
in vec3 aCol;
in float aSize;
in float aAlpha;
uniform vec2 uAspectScale;
uniform vec2 uCamCenter;
uniform float uCamZoom;
uniform float uPixelScale;
out vec3 vCol;
out float vAlpha;
void main() {
  vec2 screenP = (aPos - uCamCenter) * uCamZoom * uAspectScale;
  gl_Position = vec4(screenP, 0.0, 1.0);
  gl_PointSize = clamp(aSize * uPixelScale * sqrt(uCamZoom), 1.2, 26.0);
  vCol = aCol;
  vAlpha = aAlpha;
}`;

const PARTICLE_FS = `#version 300 es
precision mediump float;
in vec3 vCol;
in float vAlpha;
out vec4 outCol;
void main() {
  vec2 d = gl_PointCoord * 2.0 - 1.0;
  float r2 = dot(d, d);
  if (r2 > 1.0) discard;
  float core = exp(-r2 * 6.5);
  float halo = (1.0 - r2) * (1.0 - r2) * 0.28;
  float inten = (core * 0.78 + halo) * vAlpha;
  outCol = vec4(vCol * inten, 1.0);
}`;

function clamp(v, lo, hi) { return Math.max(lo, Math.min(hi, v)); }

function hash01(n) {
  let x = (n | 0) ^ 0x9e3779b9;
  x = Math.imul(x ^ (x >>> 16), 0x85ebca6b);
  x = Math.imul(x ^ (x >>> 13), 0xc2b2ae35);
  return ((x ^ (x >>> 16)) >>> 0) / 4294967295;
}

function lerpAngle(a, b, t) {
  let d = ((b - a + Math.PI) % (Math.PI * 2)) - Math.PI;
  if (d < -Math.PI) d += Math.PI * 2;
  return a + d * t;
}

function phaseSpectrum(phase) {
  const r = 0.44 + 0.54 * Math.cos(phase + 0.35);
  const g = 0.44 + 0.52 * Math.cos(phase - 1.85);
  const b = 0.56 + 0.44 * Math.cos(phase - 3.65);
  return [clamp(r, 0.06, 1.0), clamp(g, 0.06, 1.0), clamp(b, 0.14, 1.0)];
}

function pointToSeg(px, py, x1, y1, x2, y2) {
  const dx = x2 - x1;
  const dy = y2 - y1;
  const l2 = dx * dx + dy * dy;
  if (l2 <= 1e-10) {
    const rx = px - x1;
    const ry = py - y1;
    return [Math.hypot(rx, ry), x1, y1];
  }
  const t = clamp(((px - x1) * dx + (py - y1) * dy) / l2, 0.0, 1.0);
  const cx = x1 + t * dx;
  const cy = y1 + t * dy;
  return [Math.hypot(px - cx, py - cy), cx, cy];
}

const SPECIES_MATRIX = [
  [ 0.42,  0.34, -0.18, -0.26],
  [-0.22,  0.36,  0.46,  0.14],
  [ 0.28, -0.32,  0.40,  0.32],
  [ 0.20,  0.26, -0.24,  0.35],
];

const FLOOR_WAVE_COLORS = [
  [0.20, 0.80, 1.00], // Floor 0: electric azure-cyan
  [0.18, 0.98, 0.76], // Floor 1: luminous emerald-cyan
  [1.00, 0.84, 0.24], // Floor 2: radiant golden warmth
  [0.82, 0.44, 1.00], // Floor 3: violet-magenta
  [1.00, 0.56, 0.34], // Floor 4
  [0.54, 0.94, 0.42], // Floor 5
];

export class DarkfieldStage7BPetri {
  constructor(canvas, onCommand, hudEl = null) {
    this.canvas = canvas;
    this.onCommand = onCommand;
    this.hudEl = hudEl;
    this.frame = null;
    this.lastStep = null;
    this._needsDraw = true;
    this.paintCount = 0;
    this._prevState = {
      goal: null, nutrient: null, toxin: null, trigAct: 0, regime: 0, nCarved: 1,
      starved: false, life: 1, byteCount: 0, gateOpens: 0, relocs: 0,
    };
    this._dishFlash = { r: 0, g: 0, b: 0, alpha: 0 };
    this.showHeadMap = true;
    this.showNoveltyOverlay = true;
    this.toolMode = "move_goal";
    this._draftWall = null;

    this.visAm = { x: 0, y: 0, vx: 0, vy: 0, heading: 0, init: false };
    this.visTime = 0;
    this._lastRafMs = 0;

    this.camX = 0.0;
    this.camY = 0.0;
    this.camZoom = 1.0;
    this.targetCamX = 0.0;
    this.targetCamY = 0.0;
    this.targetCamZoom = 1.0;
    this.followAmoeba = false;

    // 13,092 GPU particles: 4,600 Particle-Life soup + 8,492 crisp Stage 7B layer
    this.N_SOUP = 4600;
    this.N_HEAD = 2600;     // Selected floor 56x56 Atlas
    this.N_PORTAL = 260;    // Glowing inter-floor staircase vortices
    this.N_GHOST = 72;      // Internal grid-oscillator SLAM ghost ring
    this.N_WAYPOINT = 112;  // W_seq projected waypoint beacon + Reloc phantom ring
    this.N_WALL = 2520;     // Biofilm walls + Sealed/Opened barriers
    this.N_LANDMARK = 240;  // Pulsing cyan unlabeled landmarks
    this.N_COLONY = 1120;   // Gold Goal, Causal Pads, Nutrients, Toxins
    this.N_AMOEBA = 840;    // Living multicellular amoeba
    this.N_WHISK = 96;      // 8 radial tactile whiskers
    this.N_NOVELTY = 220;   // 44D SM 8-ray novelty probes + prominent ∇_ego I_t vector arrow!
    this.N_FEELER = 240;    // Screened-Poisson streamline feeler tendrils
    this.N_BURST = 172;     // Floor carve / Goal / R3 Byte-Rebirth / Surprise bursts
    this.N_CRISP = (
      this.N_HEAD + this.N_PORTAL + this.N_GHOST + this.N_WAYPOINT + this.N_WALL +
      this.N_LANDMARK + this.N_COLONY + this.N_AMOEBA + this.N_WHISK + this.N_NOVELTY +
      this.N_FEELER + this.N_BURST
    );

    this.GRID_N = 28;
    this.cellHead = new Int32Array(this.GRID_N * this.GRID_N);
    this.cellNext = new Int32Array(this.N_SOUP);

    this._initGL();
    this._initParticles();
    this._bindEvents();
    this._resize();
    this.ro = new ResizeObserver(() => this._resize());
    if (canvas.parentElement) this.ro.observe(canvas.parentElement);
    this.ro.observe(canvas);
  }

  setToolMode(mode) {
    this.toolMode = mode;
    this._draftWall = null;
    this._needsDraw = true;
  }

  toggleHeadMap() {
    this.showHeadMap = !this.showHeadMap;
    this._needsDraw = true;
    return this.showHeadMap;
  }

  setHeadMap(enabled) {
    this.showHeadMap = Boolean(enabled);
    this._needsDraw = true;
    return this.showHeadMap;
  }

  toggleNoveltyOverlay() {
    this.showNoveltyOverlay = !this.showNoveltyOverlay;
    this._needsDraw = true;
    return this.showNoveltyOverlay;
  }

  setNoveltyOverlay(enabled) {
    this.showNoveltyOverlay = Boolean(enabled);
    this._needsDraw = true;
    return this.showNoveltyOverlay;
  }

  toggleFollowAmoeba() {
    this.followAmoeba = !this.followAmoeba;
    if (this.followAmoeba) {
      this.targetCamZoom = Math.max(2.8, this.targetCamZoom < 2.2 ? 3.2 : this.targetCamZoom);
      this.targetCamX = this.visAm.x;
      this.targetCamY = this.visAm.y;
    } else {
      this.targetCamZoom = 1.0;
      this.targetCamX = 0.0;
      this.targetCamY = 0.0;
    }
    this._clearTrails();
    this._needsDraw = true;
    return this.followAmoeba;
  }

  resetCamera() {
    this.followAmoeba = false;
    this.targetCamZoom = 1.0;
    this.targetCamX = 0.0;
    this.targetCamY = 0.0;
    this._clearTrails();
    this._needsDraw = true;
  }

  _compileShader(type, src) {
    const gl = this.gl;
    const sh = gl.createShader(type);
    gl.shaderSource(sh, src);
    gl.compileShader(sh);
    if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) {
      throw new Error(`Shader compile error: ${gl.getShaderInfoLog(sh)}`);
    }
    return sh;
  }

  _linkProgram(vsSrc, fsSrc) {
    const gl = this.gl;
    const prog = gl.createProgram();
    gl.attachShader(prog, this._compileShader(gl.VERTEX_SHADER, vsSrc));
    gl.attachShader(prog, this._compileShader(gl.FRAGMENT_SHADER, fsSrc));
    gl.linkProgram(prog);
    if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) {
      throw new Error(`Program link error: ${gl.getProgramInfoLog(prog)}`);
    }
    return prog;
  }

  _initGL() {
    const gl = this.gl = this.canvas.getContext("webgl2", {
      antialias: false, alpha: false, depth: false,
      preserveDrawingBuffer: true, powerPreference: "high-performance",
    });
    if (!gl) throw new Error("WebGL2 required");

    this.progFade = this._linkProgram(BLIT_VS, FADE_FS);
    this.progBlit = this._linkProgram(BLIT_VS, BLIT_FS);
    this.progPart = this._linkProgram(PARTICLE_VS, PARTICLE_FS);

    this.quadVao = gl.createVertexArray();
    gl.bindVertexArray(this.quadVao);
    const qb = gl.createBuffer();
    gl.bindBuffer(gl.ARRAY_BUFFER, qb);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
    const locQ = gl.getAttribLocation(this.progFade, "aPos");
    gl.enableVertexAttribArray(locQ);
    gl.vertexAttribPointer(locQ, 2, gl.FLOAT, false, 0, 0);

    this.STRIDE = 7;
    this.soupData = new Float32Array(this.N_SOUP * this.STRIDE);
    this.crispData = new Float32Array(this.N_CRISP * this.STRIDE);

    const mkVao = (byteLen) => {
      const vao = gl.createVertexArray();
      gl.bindVertexArray(vao);
      const buf = gl.createBuffer();
      gl.bindBuffer(gl.ARRAY_BUFFER, buf);
      gl.bufferData(gl.ARRAY_BUFFER, byteLen, gl.DYNAMIC_DRAW);
      const bStride = this.STRIDE * 4;
      const bind = (name, cnt, off) => {
        const loc = gl.getAttribLocation(this.progPart, name);
        if (loc >= 0) {
          gl.enableVertexAttribArray(loc);
          gl.vertexAttribPointer(loc, cnt, gl.FLOAT, false, bStride, off * 4);
        }
      };
      bind("aPos", 2, 0);
      bind("aCol", 3, 2);
      bind("aSize", 1, 5);
      bind("aAlpha", 1, 6);
      gl.bindVertexArray(null);
      return { vao, buf };
    };
    this.soupGL = mkVao(this.soupData.byteLength);
    this.crispGL = mkVao(this.crispData.byteLength);

    this.trailFbos = [null, null];
    this.trailTexs = [null, null];
    this.crispFbo = null;
    this.crispTex = null;
    this.fboIdx = 0;
    this.fboW = 0;
    this.fboH = 0;
    this._aspectScale = [1 / 1.13, 1 / 1.13];
  }

  _makeFbo(w, h) {
    const gl = this.gl;
    const tex = gl.createTexture();
    gl.bindTexture(gl.TEXTURE_2D, tex);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, w, h, 0, gl.RGBA, gl.UNSIGNED_BYTE, null);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    const fbo = gl.createFramebuffer();
    gl.bindFramebuffer(gl.FRAMEBUFFER, fbo);
    gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, tex, 0);
    gl.viewport(0, 0, w, h);
    gl.clearColor(0, 0, 0, 1);
    gl.clear(gl.COLOR_BUFFER_BIT);
    return { fbo, tex };
  }

  _ensureFbos(w, h) {
    if (this.fboW === w && this.fboH === h && this.trailFbos[0]) return;
    const gl = this.gl;
    for (let k = 0; k < 2; k++) {
      if (this.trailTexs[k]) gl.deleteTexture(this.trailTexs[k]);
      if (this.trailFbos[k]) gl.deleteFramebuffer(this.trailFbos[k]);
      const pair = this._makeFbo(w, h);
      this.trailFbos[k] = pair.fbo;
      this.trailTexs[k] = pair.tex;
    }
    if (this.crispTex) gl.deleteTexture(this.crispTex);
    if (this.crispFbo) gl.deleteFramebuffer(this.crispFbo);
    const cp = this._makeFbo(w, h);
    this.crispFbo = cp.fbo;
    this.crispTex = cp.tex;
    gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    this.fboW = w;
    this.fboH = h;
  }

  _clearTrails() {
    const gl = this.gl;
    if (!this.trailFbos[0]) return;
    for (let k = 0; k < 2; k++) {
      gl.bindFramebuffer(gl.FRAMEBUFFER, this.trailFbos[k]);
      gl.viewport(0, 0, this.fboW, this.fboH);
      gl.clearColor(0, 0, 0, 1);
      gl.clear(gl.COLOR_BUFFER_BIT);
    }
    gl.bindFramebuffer(gl.FRAMEBUFFER, null);
  }

  _resize() {
    const parent = this.canvas.parentElement;
    const rect = parent ? parent.getBoundingClientRect() : this.canvas.getBoundingClientRect();
    const cssW = Math.max(64, Math.floor(rect.width || 480));
    const cssH = Math.max(64, Math.floor(rect.height || 480));
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const pw = Math.round(cssW * dpr);
    const ph = Math.round(cssH * dpr);
    if (this.canvas.width !== pw || this.canvas.height !== ph) {
      this.canvas.width = pw;
      this.canvas.height = ph;
      this._ensureFbos(pw, ph);
      const minDim = Math.min(pw, ph);
      const worldSpan = 1.13;
      this._aspectScale = [(minDim / pw) / worldSpan, (minDim / ph) / worldSpan];
      this._needsDraw = true;
      if (this.frame) this.render(true);
    }
  }

  _initParticles() {
    this.soupX = new Float32Array(this.N_SOUP);
    this.soupY = new Float32Array(this.N_SOUP);
    this.soupVx = new Float32Array(this.N_SOUP);
    this.soupVy = new Float32Array(this.N_SOUP);
    this.soupSp = new Uint8Array(this.N_SOUP);
    this.soupSz = new Float32Array(this.N_SOUP);

    const golden = 2.399963229728653;
    for (let i = 0; i < this.N_SOUP; i++) {
      const u = (i + 0.5) / this.N_SOUP;
      const r = 1.04 * Math.sqrt(u);
      const th = i * golden;
      this.soupX[i] = Math.cos(th) * r;
      this.soupY[i] = Math.sin(th) * r;
      this.soupVx[i] = 0;
      this.soupVy[i] = 0;
      this.soupSp[i] = i % 4;
      this.soupSz[i] = 1.15 + 1.40 * hash01(i * 31 + 7);
    }

    this.amRad = new Float32Array(this.N_AMOEBA);
    this.amAng = new Float32Array(this.N_AMOEBA);
    this.amKind = new Uint8Array(this.N_AMOEBA);
    for (let i = 0; i < this.N_AMOEBA; i++) {
      if (i < 230) {
        this.amKind[i] = 0;
        this.amAng[i] = (i / 230) * Math.PI * 2;
        this.amRad[i] = 0.96 + 0.08 * hash01(i * 13);
      } else if (i < 365) {
        this.amKind[i] = 1;
        this.amAng[i] = ((i - 230) / 135) * Math.PI * 2;
        this.amRad[i] = 0.72 + 0.10 * hash01(i * 17);
      } else if (i < 700) {
        this.amKind[i] = 2;
        this.amAng[i] = (i * golden) % (Math.PI * 2);
        this.amRad[i] = 0.15 + 0.68 * Math.sqrt(hash01(i * 23));
      } else {
        this.amKind[i] = 3;
        this.amAng[i] = (i * golden) % (Math.PI * 2);
        this.amRad[i] = 0.02 + 0.34 * Math.sqrt(hash01(i * 29));
      }
    }

    this.burstX = new Float32Array(this.N_BURST);
    this.burstY = new Float32Array(this.N_BURST);
    this.burstVx = new Float32Array(this.N_BURST);
    this.burstVy = new Float32Array(this.N_BURST);
    this.burstLife = new Float32Array(this.N_BURST);
    this.burstCol = new Float32Array(this.N_BURST * 3);
    this.burstCursor = 0;
  }

  _spawnBurst(x, y, col, count = 48, inward = false) {
    for (let k = 0; k < count; k++) {
      const idx = this.burstCursor++ % this.N_BURST;
      const ang = (k / count) * Math.PI * 2 + 0.35 * hash01(idx * 41 + this.burstCursor);
      const spd = 0.22 + 0.78 * hash01(idx * 59 + k * 7);
      if (inward) {
        this.burstX[idx] = x + Math.cos(ang) * (0.12 + 0.08 * spd);
        this.burstY[idx] = y + Math.sin(ang) * (0.12 + 0.08 * spd);
        this.burstVx[idx] = -Math.cos(ang) * spd * 0.75;
        this.burstVy[idx] = -Math.sin(ang) * spd * 0.75;
      } else {
        this.burstX[idx] = x + Math.cos(ang) * 0.02;
        this.burstY[idx] = y + Math.sin(ang) * 0.02;
        this.burstVx[idx] = Math.cos(ang) * spd * 0.95;
        this.burstVy[idx] = Math.sin(ang) * spd * 0.95;
      }
      this.burstLife[idx] = 0.9 + 0.4 * hash01(idx * 17 + k);
      this.burstCol[3 * idx] = col[0];
      this.burstCol[3 * idx + 1] = col[1];
      this.burstCol[3 * idx + 2] = col[2];
    }
  }

  _screenToWorld(clientX, clientY) {
    const rect = this.canvas.getBoundingClientRect();
    const nx = ((clientX - rect.left) / Math.max(1, rect.width)) * 2.0 - 1.0;
    const ny = 1.0 - ((clientY - rect.top) / Math.max(1, rect.height)) * 2.0;
    const wx = (nx / this._aspectScale[0]) / this.camZoom + this.camX;
    const wy = (ny / this._aspectScale[1]) / this.camZoom + this.camY;
    return [wx, wy];
  }

  _bindEvents() {
    this.canvas.addEventListener("contextmenu", (e) => e.preventDefault());
    this.canvas.addEventListener("wheel", (e) => {
      e.preventDefault();
      const [wxBefore, wyBefore] = this._screenToWorld(e.clientX, e.clientY);
      const factor = e.deltaY < 0 ? 1.18 : 1 / 1.18;
      this.targetCamZoom = clamp(this.targetCamZoom * factor, 1.0, 6.0);
      if (this.targetCamZoom <= 1.03) {
        this.targetCamZoom = 1.0;
        this.targetCamX = 0.0;
        this.targetCamY = 0.0;
        this.followAmoeba = false;
      } else if (!this.followAmoeba) {
        const rect = this.canvas.getBoundingClientRect();
        const nx = ((e.clientX - rect.left) / Math.max(1, rect.width)) * 2.0 - 1.0;
        const ny = 1.0 - ((e.clientY - rect.top) / Math.max(1, rect.height)) * 2.0;
        this.targetCamX = clamp(wxBefore - (nx / this._aspectScale[0]) / this.targetCamZoom, -0.92, 0.92);
        this.targetCamY = clamp(wyBefore - (ny / this._aspectScale[1]) / this.targetCamZoom, -0.92, 0.92);
      }
      this._clearTrails();
      this._needsDraw = true;
    }, { passive: false });

    let dragStart = null;
    let dragged = false;
    let isPanning = false;

    this.canvas.addEventListener("pointerdown", (e) => {
      const [wx, wy] = this._screenToWorld(e.clientX, e.clientY);
      const dishR = Number(this.frame?.world?.dish_radius ?? 1.08);
      isPanning = (e.button === 2) || (this.toolMode !== "draw_wall" && this.camZoom > 1.02);
      dragStart = { x: e.clientX, y: e.clientY, cx: this.targetCamX, cy: this.targetCamY, wx, wy };
      dragged = false;
      if (this.toolMode === "draw_wall" && e.button === 0 && Math.hypot(wx, wy) <= dishR - 0.02) {
        this._draftWall = { x1: wx, y1: wy, x2: wx, y2: wy };
        this._needsDraw = true;
      }
    });

    window.addEventListener("pointermove", (e) => {
      if (!dragStart) return;
      const dx = e.clientX - dragStart.x;
      const dy = e.clientY - dragStart.y;
      if (this._draftWall) {
        const [wx, wy] = this._screenToWorld(e.clientX, e.clientY);
        const lim = Number(this.frame?.world?.dish_radius ?? 1.08) - 0.04;
        this._draftWall.x2 = clamp(wx, -lim, lim);
        this._draftWall.y2 = clamp(wy, -lim, lim);
        this._needsDraw = true;
        return;
      }
      if (Math.hypot(dx, dy) > 6 && isPanning && this.camZoom > 1.02) {
        dragged = true;
        this.followAmoeba = false;
        const rect = this.canvas.getBoundingClientRect();
        const scaleX = 2.0 / (Math.max(1, rect.width) * this._aspectScale[0] * this.camZoom);
        const scaleY = 2.0 / (Math.max(1, rect.height) * this._aspectScale[1] * this.camZoom);
        this.targetCamX = clamp(dragStart.cx - dx * scaleX, -0.96, 0.96);
        this.targetCamY = clamp(dragStart.cy + dy * scaleY, -0.96, 0.96);
        this._clearTrails();
        this._needsDraw = true;
      }
    });

    window.addEventListener("pointerup", (e) => {
      if (!dragStart) return;
      if (this._draftWall) {
        const dw = this._draftWall;
        this._draftWall = null;
        dragStart = null;
        if (Math.hypot(dw.x2 - dw.x1, dw.y2 - dw.y1) >= 0.045) {
          this.onCommand({
            cmd: "add_wall",
            x1: Number(dw.x1.toFixed(4)), y1: Number(dw.y1.toFixed(4)),
            x2: Number(dw.x2.toFixed(4)), y2: Number(dw.y2.toFixed(4)),
          });
        }
        this._needsDraw = true;
        return;
      }
      const wasDragged = dragged;
      dragStart = null;
      if (wasDragged || e.button === 2) return;
      const rect = this.canvas.getBoundingClientRect();
      if (e.clientX < rect.left || e.clientX > rect.right || e.clientY < rect.top || e.clientY > rect.bottom) return;
      const [wx, wy] = this._screenToWorld(e.clientX, e.clientY);
      const dishR = Number(this.frame?.world?.dish_radius ?? 1.08);
      if (Math.hypot(wx, wy) > dishR - 0.01) return;

      const cx = Number(clamp(wx, -(dishR - 0.08), dishR - 0.08).toFixed(4));
      const cy = Number(clamp(wy, -(dishR - 0.08), dishR - 0.08).toFixed(4));

      if (this.toolMode === "erase_wall") {
        this.onCommand({ cmd: "erase_wall", x: cx, y: cy, radius: 0.14 });
        return;
      }
      if (this.toolMode === "place_nutrient") {
        this.onCommand({ cmd: "place_nutrient", x: cx, y: cy });
        return;
      }
      if (this.toolMode === "place_toxin") {
        this.onCommand({ cmd: "place_toxin", x: cx, y: cy });
        return;
      }
      if (this.toolMode === "flip_colony" || e.shiftKey) {
        const ents = Array.isArray(this.frame?.world?.entities) ? this.frame.world.entities : [];
        let best = null, bestD = Infinity;
        for (const ent of ents) {
          if ((ent.kind !== "nutrient" && ent.kind !== "toxin") || ent.active === false) continue;
          const d = Math.hypot(Number(ent.x) - wx, Number(ent.y) - wy);
          if (d < bestD) { bestD = d; best = ent; }
        }
        if (best && bestD <= 0.24) {
          this.onCommand({ cmd: "flip_entity", id: Number(best.id) });
          return;
        }
      }
      this.onCommand({ cmd: "move_goal", x: cx, y: cy });
    });
  }

  _stepParticleLife(dt, world) {
    if (dt <= 0 || !world || !world.amoeba) return;
    const N = this.N_SOUP;
    const G = this.GRID_N;
    const sx = this.soupX, sy = this.soupY, svx = this.soupVx, svy = this.soupVy, ssp = this.soupSp;
    const head = this.cellHead, next = this.cellNext;

    head.fill(-1);
    for (let i = 0; i < N; i++) {
      const cx = clamp(Math.floor((sx[i] + 1.11) * (G / 2.22)), 0, G - 1);
      const cy = clamp(Math.floor((sy[i] + 1.11) * (G / 2.22)), 0, G - 1);
      const cid = cy * G + cx;
      next[i] = head[cid];
      head[cid] = i;
    }

    const rMax = 0.068, rMax2 = rMax * rMax, rMin = 0.020;
    const ax = this.visAm.x, ay = this.visAm.y, avx = this.visAm.vx, avy = this.visAm.vy;
    const dishR = Number(world.dish_radius ?? 1.08) - 0.015;
    const ents = Array.isArray(world.entities) ? world.entities : [];
    const walls = Array.isArray(world.walls) ? world.walls : [];
    const damp = Math.exp(-4.6 * dt);
    const forceGain = 0.54;

    for (let i = 0; i < N; i++) {
      const xi = sx[i], yi = sy[i], spi = ssp[i];
      const cx = clamp(Math.floor((xi + 1.11) * (G / 2.22)), 0, G - 1);
      const cy = clamp(Math.floor((yi + 1.11) * (G / 2.22)), 0, G - 1);
      let fx = 0.0, fy = 0.0, checked = 0;

      for (let oy = -1; oy <= 1; oy++) {
        const ny = cy + oy;
        if (ny < 0 || ny >= G) continue;
        const rowOff = ny * G;
        for (let ox = -1; ox <= 1; ox++) {
          const nx = cx + ox;
          if (nx < 0 || nx >= G) continue;
          let j = head[rowOff + nx];
          while (j !== -1 && checked < 14) {
            if (j !== i) {
              const dx = sx[j] - xi, dy = sy[j] - yi;
              const d2 = dx * dx + dy * dy;
              if (d2 > 1e-7 && d2 < rMax2) {
                const d = Math.sqrt(d2);
                let f = 0.0;
                if (d < rMin) f = -1.65 * (1.0 - d / rMin);
                else {
                  const u = (d - rMin) / (rMax - rMin);
                  f = SPECIES_MATRIX[spi][ssp[j]] * (1.0 - Math.abs(2.0 * u - 1.0));
                }
                const invD = forceGain * f / d;
                fx += dx * invD;
                fy += dy * invD;
                checked += 1;
              }
            }
            j = next[j];
          }
        }
      }

      fx += -yi * 0.032 + 0.022 * Math.sin(yi * 6.5 + this.visTime * 0.4 + spi);
      fy += xi * 0.032 + 0.022 * Math.cos(xi * 6.5 - this.visTime * 0.4 - spi);

      const adx = xi - ax, ady = yi - ay;
      const ad2 = adx * adx + ady * ady + 0.001;
      if (ad2 < 0.080) {
        const ad = Math.sqrt(ad2);
        if (ad < 0.11) {
          const push = (0.11 - ad) * 4.5;
          fx += (adx / ad) * push;
          fy += (ady / ad) * push;
        }
        const wake = (0.26 - ad) * 0.78;
        fx += avx * wake;
        fy += avy * wake;
      }

      for (let eIdx = 0; eIdx < ents.length; eIdx++) {
        const e = ents[eIdx];
        if (e.active === false || e.kind !== "toxin") continue;
        const edx = xi - Number(e.x), edy = yi - Number(e.y);
        const ed2 = edx * edx + edy * edy;
        if (ed2 < 0.028 && ed2 > 1e-6) {
          const ed = Math.sqrt(ed2);
          if (ed < 0.105) {
            const p = (0.105 - ed) * 8.2;
            fx += (edx / ed) * p - (edy / ed) * 0.35;
            fy += (edy / ed) * p + (edx / ed) * 0.35;
          }
        }
      }

      let nvx = (svx[i] + fx * dt) * damp;
      let nvy = (svy[i] + fy * dt) * damp;
      let nxi = xi + nvx * dt;
      let nyi = yi + nvy * dt;

      for (let wIdx = 0; wIdx < walls.length; wIdx++) {
        const w = walls[wIdx];
        if (w.active === false) continue;
        const minW = Number(w.thickness ?? 0.010) + 0.013;
        const [wd, wcx, wcy] = pointToSeg(nxi, nyi, Number(w.x1), Number(w.y1), Number(w.x2), Number(w.y2));
        if (wd < minW) {
          let nx = 0, ny = 1;
          if (wd > 1e-6) {
            nx = (nxi - wcx) / wd;
            ny = (nyi - wcy) / wd;
          } else {
            const wlx = Number(w.x2) - Number(w.x1), wly = Number(w.y2) - Number(w.y1);
            const wl = Math.max(1e-6, Math.hypot(wlx, wly));
            nx = -wly / wl; ny = wlx / wl;
          }
          nxi = wcx + nx * minW;
          nyi = wcy + ny * minW;
          const vn = nvx * nx + nvy * ny;
          if (vn < 0) {
            nvx -= 1.45 * vn * nx;
            nvy -= 1.45 * vn * ny;
          }
        }
      }

      const rr = Math.hypot(nxi, nyi);
      if (rr > dishR && rr > 1e-6) {
        const inx = nxi / rr, iny = nyi / rr;
        nxi = dishR * inx;
        nyi = dishR * iny;
        const vn = nvx * inx + nvy * iny;
        if (vn > 0) { nvx -= 1.6 * vn * inx; nvy -= 1.6 * vn * iny; }
      }
      sx[i] = nxi; sy[i] = nyi; svx[i] = nvx; svy[i] = nvy;
    }

    const bdamp = Math.exp(-2.3 * dt);
    for (let i = 0; i < this.N_BURST; i++) {
      if (this.burstLife[i] <= 0) continue;
      this.burstX[i] += this.burstVx[i] * dt;
      this.burstY[i] += this.burstVy[i] * dt;
      this.burstVx[i] *= bdamp;
      this.burstVy[i] *= bdamp;
      this.burstLife[i] = Math.max(0, this.burstLife[i] - dt * 1.25);
    }
    if (this._dishFlash.alpha > 0.002) {
      this._dishFlash.alpha *= Math.exp(-3.4 * dt);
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
    const physTime = Number(tel.t ?? step * 0.05);
    const resetHappened = this.lastStep !== null && step < this.lastStep;
    if (resetHappened) {
      this._initParticles();
      this._clearTrails();
      this.visAm.init = false;
      this._prevState = {
        goal: null, nutrient: null, toxin: null, trigAct: 0, regime: 0, nCarved: 1,
        starved: false, life: 1, byteCount: 0, gateOpens: 0, relocs: 0,
      };
      this._dishFlash = { r: 0, g: 0, b: 0, alpha: 0 };
    }
    this.lastStep = step;

    const world = frame.world;
    if (world && world.amoeba) {
      const ax = Number(world.amoeba.x), ay = Number(world.amoeba.y);
      const jumpDist = this.visAm.init ? Math.hypot(ax - this.visAm.x, ay - this.visAm.y) : 0;
      const lifeNum = Number(tel.life_number ?? 1);
      const byteCnt = Number(tel.byte_restart_count ?? 0);
      const gateOpens = Number(tel.surprise_gate?.gate_openings ?? 0);
      const relocs = Number(tel.surprise_gate?.relocations_count ?? 0);
      const trigAct = Number(tel.trigger_activations ?? 0);
      const regime = Number(tel.current_regime ?? 0);
      const nCarved = Number(tel.n_carved ?? 1);
      const respawned = this.visAm.init && !resetHappened && (jumpDist > 0.35 || lifeNum > (this._prevState.life || 1));

      if (!this.visAm.init || resetHappened || respawned) {
        this.visAm.x = ax; this.visAm.y = ay;
        this.visAm.vx = Number(world.amoeba.vx ?? 0);
        this.visAm.vy = Number(world.amoeba.vy ?? 0);
        this.visAm.heading = Number(world.amoeba.heading ?? 0);
        this.visAm.init = true;
        if (!respawned) this.visTime = physTime;
        if (respawned) {
          if (byteCnt > (this._prevState.byteCount || 0)) {
            this._spawnBurst(ax, ay, [0.76, 0.52, 1.0], 72, true);
            this._dishFlash = { r: 0.68, g: 0.42, b: 1.0, alpha: 0.28 };
          } else {
            this._spawnBurst(ax, ay, [0.30, 0.96, 1.0], 54, true);
          }
        }
      }

      const gCap = Number(tel.goal_captures ?? 0);
      const nCap = Number(tel.nutrient_captures ?? 0);
      const tHit = Number(tel.toxin_hits ?? 0);
      const starved = Boolean(world.amoeba.starved || tel.starved);
      if (this._prevState.goal !== null && !resetHappened) {
        if (nCarved > this._prevState.nCarved) {
          this._spawnBurst(ax, ay, [1.0, 0.86, 0.30], 64, false);
          this._dishFlash = { r: 0.22, g: 0.96, b: 0.88, alpha: 0.24 };
        } else if (regime !== this._prevState.regime && regime > 0) {
          this._spawnBurst(ax, ay, [0.20, 0.98, 1.0], 56, false);
          this._dishFlash = { r: 0.16, g: 0.96, b: 0.84, alpha: 0.20 };
        }
        if (gCap > this._prevState.goal) {
          this._spawnBurst(ax, ay, [1.0, 0.84, 0.28], 68, true);
          this._dishFlash = { r: 1.0, g: 0.78, b: 0.26, alpha: 0.26 };
        }
        if (nCap > this._prevState.nutrient) {
          this._spawnBurst(ax, ay, [0.18, 1.0, 0.72], 46, true);
          this._dishFlash = { r: 0.14, g: 0.96, b: 0.66, alpha: 0.16 };
        }
        if (tHit > this._prevState.toxin) {
          this._spawnBurst(ax, ay, [1.0, 0.20, 0.48], 56, false);
          this._dishFlash = { r: 1.0, g: 0.18, b: 0.42, alpha: 0.22 };
        }
        if (gateOpens > this._prevState.gateOpens) {
          this._spawnBurst(ax, ay, [1.0, 0.64, 0.24], 56, false);
          this._dishFlash = { r: 1.0, g: 0.56, b: 0.20, alpha: 0.24 };
        }
        if (relocs > this._prevState.relocs) {
          const gEnt = Array.isArray(world.entities) ? world.entities.find((e) => e.kind === "goal") : null;
          if (gEnt) this._spawnBurst(Number(gEnt.x), Number(gEnt.y), [1.0, 0.88, 0.34], 42, true);
        }
        if (starved && !this._prevState.starved) {
          this._spawnBurst(ax, ay, [0.70, 0.88, 1.0], 130, false);
          this._dishFlash = { r: 0.85, g: 0.22, b: 0.48, alpha: 0.30 };
        }
      }
      this._prevState = {
        goal: gCap, nutrient: nCap, toxin: tHit, trigAct, regime, nCarved,
        starved, life: lifeNum, byteCount: byteCnt, gateOpens, relocs,
      };
    }
    if (!hadFrame || resetHappened) this.render(true);
  }

  _writeBuf(buf, idx, x, y, r, g, b, size, alpha) {
    const o = idx * this.STRIDE;
    buf[o] = x; buf[o + 1] = y;
    buf[o + 2] = r; buf[o + 3] = g; buf[o + 4] = b;
    buf[o + 5] = size; buf[o + 6] = alpha;
  }

  _packBuffers(frame) {
    const world = frame.world;
    const tel = frame.telemetry || {};
    const tVis = this.visTime;
    const nodes = Array.isArray(frame.nodes) ? frame.nodes : [];
    const am = world?.amoeba || { x: 0, y: 0, heading: 0, mode: "think", viability: 1.0, radius: 0.036, contour_radii: [] };
    const ax = this.visAm.x, ay = this.visAm.y, heading = this.visAm.heading;
    const viab = clamp(Number(am.viability ?? 1.0), 0, 1.90);
    const starved = Boolean(am.starved || tel.starved);
    const lowViab = viab < 0.35;
    const smap = world?.subjective_map || null;
    const displayFloor = Number(smap?.display_floor ?? tel.display_floor ?? 0);
    const activeFloor = Number(smap?.active_floor ?? tel.active_floor ?? 0);
    const showValWave = Boolean(smap?.showing_value_wave);
    const inContact = Boolean(tel.chiral_strategy?.in_wall_contact);

    // A. Particle-Life soup
    const speciesColors = [[0.14, 0.88, 0.62], [0.72, 0.28, 0.94], [0.18, 0.76, 1.0], [0.94, 0.38, 0.56]];
    for (let i = 0; i < this.N_SOUP; i++) {
      const sc = speciesColors[this.soupSp[i]];
      const x = this.soupX[i], y = this.soupY[i];
      const spd = Math.hypot(this.soupVx[i], this.soupVy[i]);
      const nearAm = Math.max(0, 1.0 - Math.hypot(x - ax, y - ay) / 0.32);
      const al = clamp(0.24 + 0.52 * spd + 0.36 * nearAm, 0.20, 0.88);
      this._writeBuf(this.soupData, i, x, y, sc[0], sc[1], sc[2], this.soupSz[i] * (1.04 + 0.32 * nearAm), al);
    }

    // B. Crisp layer
    let cursor = 0;
    const hidePt = () => this._writeBuf(this.crispData, cursor++, 9.0, 9.0, 0, 0, 0, 1.0, 0.0);

    // 1. Toggleable 56x56 Subjective Floor Atlas (2600 particles)
    const headEnd = cursor + this.N_HEAD;
    if (this.showHeadMap && smap && Array.isArray(smap.cells)) {
      const Gn = Number(smap.grid_n || 56);
      const L = Number(smap.map_half_extent || 1.68);
      const dx = (2.0 * L) / Gn;
      const bx = Number(smap.birth_x || 0);
      const by = Number(smap.birth_y || 0);
      const bhd = Number(smap.birth_heading || 0);
      const cb = Math.cos(bhd), sb = Math.sin(bhd);
      const dishLim = Number(world?.dish_radius ?? 1.08) - 0.015;
      const cells = smap.cells;
      const waveCol = FLOOR_WAVE_COLORS[displayFloor % FLOOR_WAVE_COLORS.length];

      for (let cIdx = 0; cIdx < cells.length && cursor < headEnd; cIdx++) {
        const c = cells[cIdx];
        const ci = Number(c[0]), cj = Number(c[1]);
        const scar = Number(c[2] || 0);
        const psi = Number(c[3] || 0);
        const mPos = Number(c[4] || 0);
        const mNeg = Number(c[5] || 0);
        const surpDep = Number(c[6] || 0);
        const portalG = Number(c[7] || 0);

        const sx = -L + (ci + 0.5) * dx;
        const sy = -L + (cj + 0.5) * dx;
        const wx = bx + sx * cb - sy * sb;
        const wy = by + sx * sb + sy * cb;
        if (wx * wx + wy * wy > dishLim * dishLim) continue;

        if (portalG > 0.12 && cursor < headEnd) {
          const pulse = 0.80 + 0.20 * Math.sin(tVis * 5.0 + ci * 0.4 + cj * 0.4);
          this._writeBuf(this.crispData, cursor++, wx, wy, 0.96, 0.86, 0.28, 9.8 * (0.72 + 0.38 * portalG), 0.64 * portalG * pulse);
        }
        if (surpDep > 0.16 && cursor < headEnd) {
          const pulse = 0.78 + 0.22 * Math.sin(tVis * 5.0 + ci * 0.5);
          this._writeBuf(this.crispData, cursor++, wx, wy, 0.84, 0.44, 1.0, 9.4 * (0.70 + 0.40 * surpDep), 0.62 * surpDep * pulse);
        }
        if (mPos > 0.10 && cursor < headEnd) {
          this._writeBuf(this.crispData, cursor++, wx, wy, 0.22, 1.0, 0.62, 9.6 * (0.70 + 0.42 * mPos), 0.58 * mPos);
        }
        if (mNeg > 0.10 && cursor < headEnd) {
          this._writeBuf(this.crispData, cursor++, wx, wy, 1.0, 0.18, 0.48, 9.2 * (0.70 + 0.42 * mNeg), 0.60 * mNeg);
        }
        if (scar > 0.15 && cursor < headEnd) {
          this._writeBuf(this.crispData, cursor++, wx, wy, 1.0, 0.58, 0.16, 6.2 * (0.74 + 0.42 * scar), 0.54 * scar);
        } else if (psi > (showValWave ? 0.14 : 0.36) && mPos <= 0.10 && mNeg <= 0.10 && surpDep <= 0.16 && portalG <= 0.12 && cursor < headEnd) {
          const minP = showValWave ? 0.14 : 0.36;
          const glow = Math.pow((psi - minP) / (1.0 - minP), 0.92);
          const alphaGain = showValWave ? 0.56 : 0.30;
          this._writeBuf(this.crispData, cursor++, wx, wy, waveCol[0], waveCol[1], waveCol[2], 8.2 * (0.68 + 0.48 * glow), alphaGain * glow);
        }
      }
    }
    while (cursor < headEnd) hidePt();

    // 2. Inter-Floor Portal Staircase Vortices (260 particles)
    const portEnd = cursor + this.N_PORTAL;
    const portals = Array.isArray(world?.learned_portals) ? world.learned_portals : [];
    if (portals.length > 0) {
      const perP = Math.floor(this.N_PORTAL / portals.length);
      for (let pIdx = 0; pIdx < portals.length && cursor < portEnd; pIdx++) {
        const pt = portals[pIdx];
        const px0 = Number(pt.x), py0 = Number(pt.y);
        const isAct = Boolean(pt.active);
        const flx = Math.abs(Number(pt.flux_down ?? 0));
        const fluxBoost = Math.min(1.0, Math.tanh(flx * 2.0));
        const outerR = 0.068 + 0.012 * Math.sin(tVis * 4.2 + pIdx);
        const nRing = Math.floor(perP * 0.55);
        const nSpiral = perP - nRing;

        for (let k = 0; k < nRing && cursor < portEnd; k++) {
          const ang = (k / Math.max(1, nRing)) * Math.PI * 2 + tVis * (isAct ? 1.8 : 0.3);
          const col = !isAct ? [0.46, 0.48, 0.62] : k % 2 === 0 ? [0.22, 0.96, 1.0] : [1.0, 0.84, 0.28];
          this._writeBuf(this.crispData, cursor++, px0 + Math.cos(ang) * outerR, py0 + Math.sin(ang) * outerR, col[0], col[1], col[2], isAct ? (2.4 + 0.9 * fluxBoost) : 1.6, isAct ? (0.78 + 0.20 * fluxBoost) : 0.32);
        }
        for (let k = 0; k < nSpiral && cursor < portEnd; k++) {
          const u = (k + 0.5) / Math.max(1, nSpiral);
          const ang = u * Math.PI * 4.0 - tVis * (isAct ? 2.6 : 0.4) + pIdx * 1.1;
          const rr = outerR * (0.15 + 0.72 * u);
          const col = isAct ? [1.0, 0.92, 0.44] : [0.44, 0.46, 0.58];
          this._writeBuf(this.crispData, cursor++, px0 + Math.cos(ang) * rr, py0 + Math.sin(ang) * rr, col[0], col[1], col[2], isAct ? 2.3 : 1.4, isAct ? (0.65 + 0.30 * u) : 0.28);
        }
      }
    }
    while (cursor < portEnd) hidePt();

    // 3. Subjective SLAM Ghost Ring & Drift Tether (72 particles)
    const ghostEnd = cursor + this.N_GHOST;
    if (this.showHeadMap && smap && !starved) {
      const gx = Number(smap.est_x ?? ax);
      const gy = Number(smap.est_y ?? ay);
      const ghd = Number(smap.est_hd ?? heading);
      const err = Math.hypot(gx - ax, gy - ay);
      const gRad = Number(am.radius ?? 0.036) * 1.95;

      for (let k = 0; k < 48 && cursor < ghostEnd; k++) {
        if (k % 4 >= 2) { hidePt(); continue; }
        const ang = (k / 48) * Math.PI * 2 + ghd;
        this._writeBuf(this.crispData, cursor++, gx + Math.cos(ang) * gRad, gy + Math.sin(ang) * gRad, 0.62, 0.96, 1.0, 2.4, 0.92);
      }
      for (let k = 0; k < 8 && cursor < ghostEnd; k++) {
        const u = (k + 1) / 8;
        this._writeBuf(this.crispData, cursor++, gx + Math.cos(ghd) * (gRad + u * 0.056), gy + Math.sin(ghd) * (gRad + u * 0.056), 1.0, 0.96, 0.72, 2.3, 0.90 * (1.0 - 0.30 * u));
      }
      for (let k = 0; k < 16 && cursor < ghostEnd; k++) {
        if (err > 0.05 && k % 2 === 0) {
          const u = (k + 1) / 17;
          const driftCol = err > 0.16 ? [1.0, 0.36, 0.54] : [0.98, 0.78, 0.36];
          this._writeBuf(this.crispData, cursor++, gx + (ax - gx) * u, gy + (ay - gy) * u, driftCol[0], driftCol[1], driftCol[2], 1.8, 0.72);
        } else {
          hidePt();
        }
      }
    }
    while (cursor < ghostEnd) hidePt();

    // 4. Projected W_seq Forward Waypoint Beacon + Relocated Phantom Ring (112 particles)
    const wpEnd = cursor + this.N_WAYPOINT;
    const wp = world?.w_seq_waypoint;
    if (Array.isArray(wp) && wp.length === 2 && !starved) {
      const wpx = Number(wp[0]), wpy = Number(wp[1]);
      const pulse = 0.044 + 0.010 * Math.sin(tVis * 6.0);
      for (let k = 0; k < 40 && cursor < wpEnd; k++) {
        const s = (k / 40) * 4.0;
        const side = Math.floor(s);
        const f = s - side;
        const corners = [[0, pulse], [pulse, 0], [0, -pulse], [-pulse, 0]];
        const c0 = corners[side % 4], c1 = corners[(side + 1) % 4];
        this._writeBuf(this.crispData, cursor++, wpx + c0[0] + (c1[0] - c0[0]) * f, wpy + c0[1] + (c1[1] - c0[1]) * f, 0.22, 1.0, 0.88, 2.5, 0.90);
      }
      for (let k = 0; k < 24 && cursor < wpEnd; k++) {
        if (k % 2 === 1) { hidePt(); continue; }
        const u = ((k / 24) + (tVis * 0.4) % 1) % 1;
        this._writeBuf(this.crispData, cursor++, ax + (wpx - ax) * u, ay + (wpy - ay) * u, 0.22, 1.0, 0.86, 1.9, 0.56);
      }
    }
    const relocOld = world?.reloc_ghost_xy;
    if (Array.isArray(relocOld) && relocOld.length === 2) {
      const rx = Number(relocOld[0]), ry = Number(relocOld[1]);
      const rr = 0.068 + 0.014 * Math.sin(tVis * 5.0);
      for (let k = 0; k < 36 && cursor < wpEnd; k++) {
        if (k % 3 === 0) { hidePt(); continue; }
        const ang = (k / 36) * Math.PI * 2 - tVis * 1.2;
        this._writeBuf(this.crispData, cursor++, rx + Math.cos(ang) * rr, ry + Math.sin(ang) * rr, 1.0, 0.66, 0.24, 2.2, 0.72);
      }
    }
    while (cursor < wpEnd) hidePt();

    // 5. Biofilm Maze Walls + Sealed vs Opened Barriers + Draft Preview (2520 particles)
    const wallEnd = cursor + this.N_WALL;
    const walls = Array.isArray(world?.walls) ? [...world.walls] : [];
    if (this._draftWall) {
      walls.push({ x1: this._draftWall.x1, y1: this._draftWall.y1, x2: this._draftWall.x2, y2: this._draftWall.y2, draft: true, active: true });
    }
    if (walls.length > 0) {
      let totLen = 0.0;
      const lens = walls.map((w) => {
        const L = Math.max(0.02, Math.hypot(Number(w.x2) - Number(w.x1), Number(w.y2) - Number(w.y1)));
        totLen += L;
        return L;
      });
      const nBarriers = walls.filter((w) => w.is_barrier).length;
      const barrierReserve = Math.min(320, nBarriers * 86);
      const wallBudget = this.N_WALL - barrierReserve;

      for (let wIdx = 0; wIdx < walls.length && cursor < wallEnd; wIdx++) {
        const w = walls[wIdx];
        const x1 = Number(w.x1), y1 = Number(w.y1), x2 = Number(w.x2), y2 = Number(w.y2);
        const L = lens[wIdx];
        const nx = -(y2 - y1) / L, ny = (x2 - x1) / L;
        const isDraft = Boolean(w.draft);
        const isBarrier = Boolean(w.is_barrier);
        const isSealed = isBarrier && w.active !== false;
        const isOpened = isBarrier && w.active === false;

        if (isSealed) {
          const openRegs = Array.isArray(w.open_regimes) ? w.open_regimes : [];
          const isTier2 = openRegs.length === 1 && openRegs[0] === 2;
          const count = 84;
          const pulse = 0.78 + 0.22 * Math.sin(tVis * (isTier2 ? 7.5 : 5.8));
          for (let k = 0; k < count && cursor < wallEnd; k++) {
            const u = (k + 0.5) / count;
            const isCap = (k < 6 || k >= count - 6);
            if (!isCap && Math.floor(u * 10.0) % 2 === 1 && k % 3 !== 0) { hidePt(); continue; }
            const side = (k % 2 === 0 ? 1 : -1) * (isCap ? 0.015 : 0.011);
            const px = x1 + (x2 - x1) * u + nx * side;
            const py = y1 + (y2 - y1) * u + ny * side;
            const col = isCap
              ? [1.0, 0.86, 0.26]
              : isTier2
              ? (k % 2 === 0 ? [1.0, 0.20, 0.44] : [1.0, 0.78, 0.16])
              : (k % 2 === 0 ? [1.0, 0.30, 0.20] : [1.0, 0.62, 0.16]);
            this._writeBuf(this.crispData, cursor++, px, py, col[0], col[1], col[2], isCap ? 3.5 : 3.1, (isCap ? 0.98 : 0.94) * pulse);
          }
          continue;
        }

        if (isOpened) {
          const count = 64;
          for (let k = 0; k < count && cursor < wallEnd; k++) {
            const u = (k + 0.5) / count;
            const isPost = (k < 10 || k >= count - 10);
            if (!isPost && k % 4 !== 0) { hidePt(); continue; }
            const side = (k % 2 === 0 ? 1 : -1) * (isPost ? 0.014 : 0.005);
            const px = x1 + (x2 - x1) * u + nx * side;
            const py = y1 + (y2 - y1) * u + ny * side;
            const col = isPost ? [0.22, 1.0, 0.72] : [0.28, 0.96, 0.84];
            this._writeBuf(this.crispData, cursor++, px, py, col[0], col[1], col[2], isPost ? 3.2 : 1.7, isPost ? 0.95 : 0.40);
          }
          continue;
        }

        const count = Math.max(12, Math.floor((L / Math.max(0.05, totLen)) * wallBudget));
        for (let k = 0; k < count && cursor < wallEnd; k++) {
          const u = (k + 0.5) / count;
          const side = (k % 2 === 0 ? 1 : -1) * (0.0072 + 0.0028 * Math.sin(u * 22.0 + tVis * 1.4 + wIdx));
          const px = x1 + (x2 - x1) * u + nx * side;
          const py = y1 + (y2 - y1) * u + ny * side;
          const col = isDraft
            ? [1.0, 0.88, 0.30]
            : k % 3 === 0
            ? [0.42, 0.84, 1.0]
            : [0.58, 0.44, 0.98];
          this._writeBuf(this.crispData, cursor++, px, py, col[0], col[1], col[2], isDraft ? 2.8 : 2.30, isDraft ? 0.92 : 0.84);
        }
      }
    }
    while (cursor < wallEnd) hidePt();

    // 6. Pulsing Cyan Unlabeled Landmarks (240 particles)
    const lmEnd = cursor + this.N_LANDMARK;
    const lms = Array.isArray(world?.landmarks) ? world.landmarks : [];
    if (lms.length > 0) {
      const perLm = Math.max(12, Math.min(28, Math.floor(this.N_LANDMARK / lms.length)));
      for (let idx = 0; idx < lms.length && cursor < lmEnd; idx++) {
        const lm = lms[idx];
        const lx = Number(lm.x), ly = Number(lm.y);
        const grain = Number(lm.grain_ang || 0);
        const sensed = clamp(Number(lm.sensed || 0), 0, 1);
        const pulse = 0.5 + 0.5 * Math.sin(tVis * 2.2 + idx * 1.1);
        const ringR = 0.026 + 0.005 * pulse + 0.012 * sensed;
        const nRing = perLm - 5;
        for (let k = 0; k < nRing && cursor < lmEnd; k++) {
          const ang = (k / nRing) * Math.PI * 2 + grain;
          this._writeBuf(this.crispData, cursor++, lx + Math.cos(ang) * ringR, ly + Math.sin(ang) * ringR, 0.16 + 0.38 * sensed, 0.82 + 0.18 * sensed, 0.98, 1.7 + 1.0 * sensed, 0.38 + 0.16 * pulse + 0.42 * sensed);
        }
        for (let g = 0; g < 5 && cursor < lmEnd; g++) {
          const s = ((g / 4) - 0.5) * 0.034;
          this._writeBuf(this.crispData, cursor++, lx + Math.cos(grain) * s, ly + Math.sin(grain) * s, 0.45, 0.98, 1.0, 1.75 + 0.8 * sensed, 0.40 + 0.46 * sensed);
        }
      }
    }
    while (cursor < lmEnd) hidePt();

    // 7. Entities: Gold Goal, Causal Pads, Nutrients, Toxins (1120 particles)
    const colEnd = cursor + this.N_COLONY;
    const allEnts = Array.isArray(world?.entities) ? world.entities : [];
    const padKinds = new Set(["trigger", "decoy_pad", "pad_alpha", "pad_beta"]);
    const visEnts = allEnts.filter((e) => e.active !== false || padKinds.has(e.kind));
    const perEnt = visEnts.length > 0 ? Math.min(180, Math.floor(this.N_COLONY / visEnts.length)) : 0;
    const golden = 2.399963229728653;

    for (let eIdx = 0; eIdx < visEnts.length && cursor < colEnd; eIdx++) {
      const e = visEnts[eIdx];
      const ex = Number(e.x), ey = Number(e.y), baseR = Number(e.radius ?? 0.038);
      const isAct = e.active !== false;

      if (padKinds.has(e.kind)) {
        const isTier2 = Number(e.from_regime ?? -1) === 1;
        const pulse = 0.84 + 0.16 * Math.sin(tVis * 5.0 + eIdx);
        const dim = isAct ? 1.0 : 0.24;
        const nDia = Math.floor(perEnt * 0.46);
        const nRing = Math.floor(perEnt * 0.32);
        const nCore = perEnt - nDia - nRing;
        const rDia = baseR * (1.26 + 0.14 * Math.sin(tVis * 4.0 + eIdx));
        const diaCol = isTier2
          ? [1.0, 0.82, 0.24]
          : e.kind === "pad_beta"
          ? [0.84, 0.46, 1.0]
          : [0.18, 0.96, 1.0];
        for (let k = 0; k < nDia && cursor < colEnd; k++) {
          const s = (k / Math.max(1, nDia)) * 4.0;
          const side = Math.floor(s);
          const f = s - side;
          const corners = [[0, rDia], [rDia, 0], [0, -rDia], [-rDia, 0]];
          const c0 = corners[side % 4], c1 = corners[(side + 1) % 4];
          this._writeBuf(this.crispData, cursor++, ex + c0[0] + (c1[0] - c0[0]) * f, ey + c0[1] + (c1[1] - c0[1]) * f, diaCol[0], diaCol[1], diaCol[2], isAct ? 2.6 : 1.6, 0.90 * dim * pulse);
        }
        for (let k = 0; k < nRing && cursor < colEnd; k++) {
          const ang = (k / Math.max(1, nRing)) * Math.PI * 2 + tVis * 1.4;
          const rr = baseR * 1.62;
          this._writeBuf(this.crispData, cursor++, ex + Math.cos(ang) * rr, ey + Math.sin(ang) * rr, 0.24, 1.0, 0.88, 1.8, (k % 2 === 0 ? 0.68 : 0.32) * dim);
        }
        for (let k = 0; k < nCore && cursor < colEnd; k++) {
          const ang = k * golden - tVis * 1.8;
          const rr = baseR * 0.52 * Math.sqrt(hash01(k * 37 + eIdx * 11));
          this._writeBuf(this.crispData, cursor++, ex + Math.cos(ang) * rr, ey + Math.sin(ang) * rr, 0.82, 1.0, 1.0, 2.7, 0.92 * dim);
        }
        continue;
      }

      for (let k = 0; k < perEnt && cursor < colEnd; k++) {
        const h1 = hash01(k * 29 + eIdx * 101), h2 = hash01(k * 53 + eIdx * 37);
        if (e.kind === "goal") {
          const isHalo = k < perEnt * 0.34;
          const ang = k * golden + tVis * (isHalo ? 0.52 : -0.82);
          const rad = isHalo ? baseR * (1.28 + 0.36 * h1) : baseR * (0.08 + 0.96 * Math.pow(h2, 0.65));
          const col = isHalo ? [1.0, 0.76, 0.18] : [1.0, 0.92, 0.32];
          this._writeBuf(this.crispData, cursor++, ex + Math.cos(ang) * rad, ey + Math.sin(ang) * rad, col[0], col[1], col[2], isHalo ? 1.85 : 2.6, isHalo ? 0.52 : 0.78);
        } else if (e.kind === "nutrient") {
          const isMem = k < perEnt * 0.30;
          const ang = k * golden + tVis * (isMem ? -0.45 : 0.68);
          const rad = isMem ? baseR * (1.16 + 0.18 * h1) : baseR * (0.06 + 0.92 * Math.pow(h2, 0.62));
          const col = isMem ? [0.16, 0.98, 0.72] : [0.22, 0.88, 0.86];
          this._writeBuf(this.crispData, cursor++, ex + Math.cos(ang) * rad, ey + Math.sin(ang) * rad, col[0], col[1], col[2], isMem ? 1.65 : 2.25, 0.62);
        } else {
          const isCore = k < perEnt * 0.24;
          const ang = k * golden + tVis * (isCore ? 1.15 : -0.35);
          if (isCore) {
            const rad = baseR * 0.42 * Math.sqrt(h1);
            this._writeBuf(this.crispData, cursor++, ex + Math.cos(ang) * rad, ey + Math.sin(ang) * rad, 1.0, 0.20, 0.50, 2.4, 0.88);
          } else {
            const rad = baseR * (1.40 + 0.30 * h2);
            const col = k % 2 === 0 ? [0.98, 0.22, 0.48] : [0.76, 0.26, 0.92];
            this._writeBuf(this.crispData, cursor++, ex + Math.cos(ang) * rad, ey + Math.sin(ang) * rad, col[0], col[1], col[2], 1.65, 0.56);
          }
        }
      }
    }
    while (cursor < colEnd) hidePt();

    // 8. Living Multicellular Amoeba (840 particles)
    const amEnd = cursor + this.N_AMOEBA;
    const radii = Array.isArray(am.contour_radii) && am.contour_radii.length >= 8
      ? am.contour_radii
      : new Array(32).fill(Number(am.radius ?? 0.036));
    const nC = radii.length;
    const sampleC = (angRel) => {
      const norm = (((angRel / (Math.PI * 2)) % 1) + 1) % 1;
      const f = norm * nC;
      const i0 = Math.floor(f) % nC;
      const t = f - Math.floor(f);
      return Number(radii[i0]) * (1 - t) + Number(radii[(i0 + 1) % nC]) * t;
    };
    const aliveScale = starved ? 0.22 : 1.0;
    const innerRingCol = inContact ? [0.30, 1.0, 0.68] : FLOOR_WAVE_COLORS[activeFloor % FLOOR_WAVE_COLORS.length];

    for (let i = 0; i < this.N_AMOEBA && cursor < amEnd; i++) {
      const kind = this.amKind[i];
      const nd = nodes.length > 0 ? nodes[i % nodes.length] : null;
      const ph = nd ? Number(nd.phase ?? 0) : tVis * 2.0 + i * 0.1;
      const amp = nd ? clamp(Number(nd.amp ?? 0.6), 0.15, 1.4) : 0.7;
      const flash = nd ? clamp(Number(nd.flash ?? 0), 0, 1) : 0;
      const dissolve = starved ? (0.04 + 0.09 * hash01(i * 43)) : 0.0;

      if (kind === 0 || kind === 1) {
        const angRel = this.amAng[i] + tVis * (kind === 0 ? 0.16 : -0.24);
        const cRad = sampleC(angRel) * (kind === 0 ? 1.56 : 1.16) + dissolve;
        const angW = heading + angRel;
        let col = lowViab || starved ? [1.0, 0.28, 0.54] : am.mode === "act" ? [0.18, 0.98, 0.82] : [0.28, 0.86, 1.0];
        if (kind === 1) col = innerRingCol;
        this._writeBuf(this.crispData, cursor++, ax + Math.cos(angW) * cRad, ay + Math.sin(angW) * cRad, col[0], col[1], col[2], kind === 0 ? 1.90 : 1.45, (kind === 0 ? 0.82 : 0.58) * aliveScale);
      } else if (kind === 2) {
        const angRel = this.amAng[i] + ph * 0.42 + tVis * 0.55;
        const cRad = sampleC(angRel) * this.amRad[i] * 1.24 + dissolve;
        const angW = heading + angRel;
        const spCol = phaseSpectrum(ph);
        const boost = 0.56 + 0.42 * amp + 0.32 * flash;
        this._writeBuf(this.crispData, cursor++, ax + Math.cos(angW) * cRad, ay + Math.sin(angW) * cRad, spCol[0] * boost, spCol[1] * boost, spCol[2] * boost, 1.95 + flash, (0.54 + 0.26 * flash) * aliveScale);
      } else {
        const angRel = this.amAng[i] - tVis * 0.80 + ph * 0.22;
        const cRad = Number(am.radius ?? 0.036) * this.amRad[i] * 2.0 + dissolve;
        const nCol = i % 3 === 0 ? [0.24, 0.90, 1.0] : i % 3 === 1 ? [0.98, 0.38, 0.80] : [0.54, 0.48, 1.0];
        this._writeBuf(this.crispData, cursor++, ax + Math.cos(angRel) * cRad, ay + Math.sin(angRel) * cRad, nCol[0], nCol[1], nCol[2], 2.35, 0.58 * aliveScale);
      }
    }

    // 9. 8 Radial Tactile Sensory Whiskers (96 particles)
    const whiskEnd = cursor + this.N_WHISK;
    const rays = Array.isArray(world?.whisker_rays) ? world.whisker_rays : [];
    const dxAm = ax - Number(am.x ?? ax), dyAm = ay - Number(am.y ?? ay);
    if (!starved && rays.length > 0) {
      const perW = Math.floor(this.N_WHISK / rays.length);
      for (let wIdx = 0; wIdx < rays.length && cursor < whiskEnd; wIdx++) {
        const r = rays[wIdx];
        const ct = Number(r.contact ?? 0);
        const x1 = ax, y1 = ay;
        const x2 = Number(r.x2) + dxAm, y2 = Number(r.y2) + dyAm;
        for (let k = 0; k < perW && cursor < whiskEnd; k++) {
          const u = (k + 1) / (perW + 0.5);
          const px = x1 + (x2 - x1) * u, py = y1 + (y2 - y1) * u;
          const isTip = k === perW - 1 && ct > 0.05;
          const col = ct > 0.08 ? [1.0, 0.64, 0.28] : [0.32, 0.72, 0.88];
          this._writeBuf(this.crispData, cursor++, px, py, col[0], col[1], col[2], isTip ? 2.9 : 1.25, isTip ? 0.88 : (0.14 + 0.34 * ct));
        }
      }
    }
    while (cursor < whiskEnd) hidePt();

    // 10. Stage 7B 44D Sherman-Morrison 8-Ray Novelty Probes + `∇_ego I_t` Vector Arrow (220 particles)
    const novEnd = cursor + this.N_NOVELTY;
    const novEnabled = Boolean(world?.novelty_grad_enabled);
    const novRays = Array.isArray(world?.novelty_rays) ? world.novelty_rays : [];
    const novGradW = Array.isArray(world?.novelty_grad_world) && world.novelty_grad_world.length === 2
      ? [Number(world.novelty_grad_world[0]), Number(world.novelty_grad_world[1])]
      : [0, 0];

    if (this.showNoveltyOverlay && !starved) {
      // 10a. 8 directional SM rays (144 particles: 18 per ray)
      if (novRays.length > 0) {
        const perR = 18;
        for (let rIdx = 0; rIdx < Math.min(8, novRays.length) && cursor < novEnd - 76; rIdx++) {
          const nr = novRays[rIdx];
          const gain = clamp(Number(nr.gain ?? 0), 0, 1.5);
          const gNorm = clamp(gain / 0.55, 0, 1);
          const x2 = Number(nr.x2) + dxAm, y2 = Number(nr.y2) + dyAm;
          const alphaRay = novEnabled ? (0.18 + 0.58 * gNorm) : 0.14;
          for (let k = 0; k < perR && cursor < novEnd - 76; k++) {
            const u = 0.20 + 0.80 * ((k + 1) / perR);
            const px = ax + (x2 - ax) * u;
            const py = ay + (y2 - ay) * u;
            const isTip = k === perR - 1;
            const col = novEnabled
              ? [0.42 + 0.45 * gNorm, 0.96, 0.26 + 0.20 * (1 - gNorm)]
              : [0.45, 0.55, 0.65];
            this._writeBuf(this.crispData, cursor++, px, py, col[0], col[1], col[2], isTip ? (2.2 + 1.4 * gNorm) : 1.35, isTip ? Math.min(0.95, alphaRay * 1.4) : alphaRay * (0.45 + 0.55 * u));
          }
        }
      }

      // 10b. Prominent `∇_ego I_t` vector arrow (shaft + V-arrowhead, up to 76 particles)
      const gMag = Math.hypot(novGradW[0], novGradW[1]);
      if (gMag > 0.015) {
        const ux = novGradW[0] / gMag, uy = novGradW[1] / gMag;
        const pxn = -uy, pyn = ux;
        const arrLen = clamp(0.11 + 0.24 * Math.tanh(gMag * 2.4), 0.11, 0.34);
        const tipX = ax + ux * arrLen, tipY = ay + uy * arrLen;
        const colA = novEnabled ? [0.68, 1.0, 0.28] : [0.55, 0.62, 0.72];
        const alA = novEnabled ? 0.94 : 0.36;
        for (let k = 0; k < 36 && cursor < novEnd; k++) {
          const u = 0.16 + 0.84 * (k / 35);
          this._writeBuf(this.crispData, cursor++, ax + ux * arrLen * u, ay + uy * arrLen * u, colA[0], colA[1], colA[2], 2.4 + 0.7 * u, alA);
        }
        const wingL = 0.052;
        for (let k = 0; k < 16 && cursor < novEnd; k++) {
          const u = (k + 1) / 16;
          this._writeBuf(this.crispData, cursor++, tipX - ux * wingL * u + pxn * wingL * 0.56 * u, tipY - uy * wingL * u + pyn * wingL * 0.56 * u, 1.0, 0.96, 0.44, 2.5, alA);
        }
        for (let k = 0; k < 16 && cursor < novEnd; k++) {
          const u = (k + 1) / 16;
          this._writeBuf(this.crispData, cursor++, tipX - ux * wingL * u - pxn * wingL * 0.56 * u, tipY - uy * wingL * u - pyn * wingL * 0.56 * u, 1.0, 0.96, 0.44, 2.5, alA);
        }
      }
    }
    while (cursor < novEnd) hidePt();

    // 11. Wave-Streamline Feeler Tendrils (240 particles)
    const feelerEnd = cursor + this.N_FEELER;
    const feelers = Array.isArray(world?.feelers) ? world.feelers : [];
    if (!starved && feelers.length > 0) {
      const perF = Math.floor(this.N_FEELER / feelers.length);
      for (let fIdx = 0; fIdx < feelers.length; fIdx++) {
        const f = feelers[fIdx];
        const rawPts = Array.isArray(f.points) ? f.points : [];
        if (rawPts.length === 0) continue;
        const pts = [[ax, ay], ...rawPts.map(([x, y]) => [Number(x) + dxAm, Number(y) + dyAm])];
        const sel = Boolean(f.selected);
        for (let k = 0; k < perF && cursor < feelerEnd; k++) {
          const u = (((k / Math.max(1, perF)) + tVis * (sel ? 0.65 : 0.30)) % 1 + 1) % 1;
          const segF = u * (pts.length - 1);
          const s0 = Math.min(pts.length - 2, Math.floor(segF));
          const st = segF - s0;
          const jit = (hash01(k * 73 + fIdx * 19) - 0.5) * (sel ? 0.008 : 0.005);
          const px = pts[s0][0] + (pts[s0 + 1][0] - pts[s0][0]) * st + jit;
          const py = pts[s0][1] + (pts[s0 + 1][1] - pts[s0][1]) * st - jit;
          const col = sel ? (am.mode === "think" ? [0.34, 0.98, 1.0] : [0.26, 1.0, 0.74]) : [0.68, 0.44, 0.98];
          this._writeBuf(this.crispData, cursor++, px, py, col[0], col[1], col[2], sel ? 2.45 : 1.45, sel ? 0.88 * (1 - 0.32 * u) : 0.34);
        }
      }
    }
    while (cursor < feelerEnd) hidePt();

    // 12. Burst sparks (172)
    for (let i = 0; i < this.N_BURST && cursor < this.N_CRISP; i++) {
      const lf = this.burstLife[i];
      if (lf > 0.01) {
        this._writeBuf(this.crispData, cursor++, this.burstX[i], this.burstY[i], this.burstCol[3 * i], this.burstCol[3 * i + 1], this.burstCol[3 * i + 2], 3.0 * lf, Math.min(1.0, lf * 1.15));
      } else {
        hidePt();
      }
    }
  }

  render(force = false) {
    this._resize();
    const nowMs = performance.now();
    const dtReal = this._lastRafMs > 0 ? Math.min(0.05, (nowMs - this._lastRafMs) / 1000.0) : 0.016;
    this._lastRafMs = nowMs;

    const paused = Boolean(this.frame?.telemetry?.paused);
    const camMoving =
      Math.abs(this.camZoom - this.targetCamZoom) > 0.002 ||
      Math.abs(this.camX - this.targetCamX) > 0.0005 ||
      Math.abs(this.camY - this.targetCamY) > 0.0005;

    if (!force && paused && !this._needsDraw && !camMoving && !this._draftWall) return;

    const world = this.frame?.world;
    if (world && world.amoeba && !paused) {
      const am = world.amoeba;
      const alpha = 1.0 - Math.exp(-16.0 * dtReal);
      this.visAm.x += (Number(am.x) - this.visAm.x) * alpha;
      this.visAm.y += (Number(am.y) - this.visAm.y) * alpha;
      this.visAm.vx = Number(am.vx ?? 0);
      this.visAm.vy = Number(am.vy ?? 0);
      this.visAm.heading = lerpAngle(this.visAm.heading, Number(am.heading ?? 0), alpha);
      this.visTime += dtReal * Number(this.frame?.telemetry?.speed ?? 1.0);
      this._stepParticleLife(dtReal * 1.35, world);
    }

    if (this.followAmoeba) {
      this.targetCamX = clamp(this.visAm.x, -0.90, 0.90);
      this.targetCamY = clamp(this.visAm.y, -0.90, 0.90);
    }

    const camLerp = 1.0 - Math.exp(-12.0 * dtReal);
    this.camZoom += (this.targetCamZoom - this.camZoom) * camLerp;
    this.camX += (this.targetCamX - this.camX) * camLerp;
    this.camY += (this.targetCamY - this.camY) * camLerp;

    if (this.hudEl && this.frame) {
      const tel = this.frame.telemetry || {};
      const scars = Number(world?.subjective_map?.n_scar_cells ?? 0);
      const iw = Number(tel.interior_walls ?? world?.interior_wall_count ?? 0);
      const df = Number(world?.subjective_map?.display_floor ?? tel.display_floor ?? 0);
      const nc = Number(tel.n_carved ?? 1);
      const vMode = String(tel.view_floor_mode ?? "auto");
      this.hudEl.textContent =
        `${this.camZoom.toFixed(1)}x${this.followAmoeba ? " [FOLLOW]" : ""} · pop=${this.N_SOUP + this.N_CRISP} · F${df}(${vMode},${nc}/6) · head56=${this.showHeadMap ? "ON" : "OFF"} (${scars}) · walls=${iw} · t=${Number(tel.step ?? 0)}`;
    }

    this._needsDraw = false;
    const gl = this.gl;
    const w = this.canvas.width, h = this.canvas.height;
    if (w <= 0 || h <= 0) return;
    this._ensureFbos(w, h);
    this.paintCount += 1;

    if (!this.frame || !world) {
      gl.bindFramebuffer(gl.FRAMEBUFFER, null);
      gl.viewport(0, 0, w, h);
      gl.clearColor(0, 0, 0, 1);
      gl.clear(gl.COLOR_BUFFER_BIT);
      return;
    }

    this._packBuffers(this.frame);
    const srcIdx = this.fboIdx, dstIdx = 1 - srcIdx;
    const pixScale = Math.min(w, h) / 480.0;

    // Pass 1: Decay fluid-soup trail FBO
    gl.bindFramebuffer(gl.FRAMEBUFFER, this.trailFbos[dstIdx]);
    gl.viewport(0, 0, w, h);
    gl.disable(gl.BLEND);
    gl.useProgram(this.progFade);
    gl.activeTexture(gl.TEXTURE0);
    gl.bindTexture(gl.TEXTURE_2D, this.trailTexs[srcIdx]);
    gl.uniform1i(gl.getUniformLocation(this.progFade, "uPrev"), 0);
    gl.uniform1f(gl.getUniformLocation(this.progFade, "uDecay"), this.followAmoeba || camMoving ? 0.55 : 0.78);
    gl.bindVertexArray(this.quadVao);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);

    // Pass 2: Draw Particle-Life soup into trail FBO
    gl.enable(gl.BLEND);
    gl.blendFunc(gl.ONE, gl.ONE);
    gl.useProgram(this.progPart);
    gl.uniform2f(gl.getUniformLocation(this.progPart, "uAspectScale"), this._aspectScale[0], this._aspectScale[1]);
    gl.uniform2f(gl.getUniformLocation(this.progPart, "uCamCenter"), this.camX, this.camY);
    gl.uniform1f(gl.getUniformLocation(this.progPart, "uCamZoom"), this.camZoom);
    gl.uniform1f(gl.getUniformLocation(this.progPart, "uPixelScale"), pixScale);
    gl.bindVertexArray(this.soupGL.vao);
    gl.bindBuffer(gl.ARRAY_BUFFER, this.soupGL.buf);
    gl.bufferSubData(gl.ARRAY_BUFFER, 0, this.soupData);
    gl.drawArrays(gl.POINTS, 0, this.N_SOUP);

    // Pass 3: Draw Crisp Stage 7B layer
    gl.bindFramebuffer(gl.FRAMEBUFFER, this.crispFbo);
    gl.viewport(0, 0, w, h);
    gl.clearColor(0, 0, 0, 0);
    gl.clear(gl.COLOR_BUFFER_BIT);
    gl.enable(gl.BLEND);
    gl.blendFunc(gl.ONE, gl.ONE);
    gl.useProgram(this.progPart);
    gl.bindVertexArray(this.crispGL.vao);
    gl.bindBuffer(gl.ARRAY_BUFFER, this.crispGL.buf);
    gl.bufferSubData(gl.ARRAY_BUFFER, 0, this.crispData);
    gl.drawArrays(gl.POINTS, 0, this.N_CRISP);

    // Pass 4: Composite to screen
    gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    gl.viewport(0, 0, w, h);
    gl.disable(gl.BLEND);
    gl.useProgram(this.progBlit);
    gl.activeTexture(gl.TEXTURE0);
    gl.bindTexture(gl.TEXTURE_2D, this.trailTexs[dstIdx]);
    gl.uniform1i(gl.getUniformLocation(this.progBlit, "uTrailTex"), 0);
    gl.activeTexture(gl.TEXTURE1);
    gl.bindTexture(gl.TEXTURE_2D, this.crispTex);
    gl.uniform1i(gl.getUniformLocation(this.progBlit, "uCrispTex"), 1);
    gl.uniform2f(gl.getUniformLocation(this.progBlit, "uAspectScale"), this._aspectScale[0], this._aspectScale[1]);
    gl.uniform2f(gl.getUniformLocation(this.progBlit, "uCamCenter"), this.camX, this.camY);
    gl.uniform1f(gl.getUniformLocation(this.progBlit, "uCamZoom"), this.camZoom);
    gl.uniform3f(gl.getUniformLocation(this.progBlit, "uDishFlash"), this._dishFlash.r, this._dishFlash.g, this._dishFlash.b);
    gl.uniform1f(gl.getUniformLocation(this.progBlit, "uDishFlashAlpha"), this._dishFlash.alpha);
    gl.uniform1f(gl.getUniformLocation(this.progBlit, "uDishRadius"), Number(world.dish_radius ?? 1.08));
    gl.bindVertexArray(this.quadVao);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);

    gl.bindVertexArray(null);
    this.fboIdx = dstIdx;
  }
}
