// WebGL2 Darkfield Particle-Life Microscopy Renderer v2.
// - True multi-species Particle-Life spatial-hash attraction/repulsion biofilm (4,800 particles)
//   that self-organizes into living iridescent filaments, curtains, and dark repulsion cavities
//   without collapsing or vanishing over long runs.
// - Smooth 60 FPS continuous interpolation of amoeba position/heading/contour between WebSocket
//   snapshots + crisp direct particle rendering (ZERO stroboscopic stamped ghost rings!).
// - Interactive microscope camera: Scroll-wheel Zoom (1.0x - 6.0x), Drag-Pan, and Follow-Amoeba lock.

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
  float rim = exp(-pow((r - uDishRadius) * 110.0, 2.0)) * 0.24;

  vec3 trailCol = texture(uTrailTex, vUv).rgb * 0.78;
  vec3 crispCol = texture(uCrispTex, vUv).rgb * 1.65;
  vec3 col = (trailCol + crispCol) * edge;
  col += vec3(0.18, 0.56, 0.72) * rim;
  if (uDishFlashAlpha > 0.001) {
    float radial = smoothstep(uDishRadius, 0.0, r);
    col += uDishFlash * uDishFlashAlpha * (0.25 + 0.75 * radial) * edge;
  }
  // Hue-preserving filmic compression (vibrant bioluminescent punch, zero flat-white blowout)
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
  float core = exp(-r2 * 6.8);
  float halo = (1.0 - r2) * (1.0 - r2) * 0.26;
  float inten = (core * 0.78 + halo) * vAlpha;
  outCol = vec4(vCol * inten, 1.0);
}`;

function clamp(v, lo, hi) {
  return Math.max(lo, Math.min(hi, v));
}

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

// Asymmetric 4-species Particle-Life interaction matrix (produces living organic filaments,
// self-organizing membranes, and chasing micro-swarms in darkfield microscopy!)
const SPECIES_MATRIX = [
  // Emerald, Violet, Cyan, Coral
  [ 0.42,  0.34, -0.18, -0.26],
  [-0.22,  0.36,  0.46,  0.14],
  [ 0.28, -0.32,  0.40,  0.32],
  [ 0.20,  0.26, -0.24,  0.35],
];

export class DarkfieldParticlePetri {
  constructor(canvas, onCommand, hudEl = null) {
    this.canvas = canvas;
    this.onCommand = onCommand;
    this.hudEl = hudEl;
    this.frame = null;
    this.lastStep = null;
    this.lastPhysTime = null;
    this._needsDraw = true;
    this.paintCount = 0;
    this._prevCaptures = { goal: null, nutrient: null, toxin: null };
    this._dishFlash = { r: 0, g: 0, b: 0, alpha: 0 };

    // Smooth 60 FPS interpolated amoeba state (eliminates 15Hz stroboscopic jumps!)
    this.visAm = { x: 0, y: 0, vx: 0, vy: 0, heading: 0, init: false };
    this.visTime = 0;
    this._lastRafMs = 0;

    // Interactive microscope camera
    this.camX = 0.0;
    this.camY = 0.0;
    this.camZoom = 1.0;
    this.targetCamX = 0.0;
    this.targetCamY = 0.0;
    this.targetCamZoom = 1.0;
    this.followAmoeba = false;

    // Particle counts (6,800 particles: 4,600 living Particle-Life soup + 2,200 crisp organism/colony/feelers)
    this.N_SOUP = 4600;
    this.N_COLONY = 920;
    this.N_AMOEBA = 920;
    this.N_FEELER = 220;
    this.N_BURST = 140;
    this.N_CRISP = this.N_COLONY + this.N_AMOEBA + this.N_FEELER + this.N_BURST;

    // Spatial hash grid (28x28 cells covering [-1, 1]^2) for O(N) Particle-Life forces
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
      antialias: false,
      alpha: false,
      depth: false,
      preserveDrawingBuffer: true,
      powerPreference: "high-performance",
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
    this._aspectScale = [1, 1];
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
      this._aspectScale = [minDim / pw, minDim / ph];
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
      const r = 0.94 * Math.sqrt(u);
      const th = i * golden;
      this.soupX[i] = Math.cos(th) * r;
      this.soupY[i] = Math.sin(th) * r;
      this.soupVx[i] = 0;
      this.soupVy[i] = 0;
      this.soupSp[i] = i % 4;
      this.soupSz[i] = 1.25 + 1.55 * hash01(i * 31 + 7);
    }

    // Living amoeba multicellular particle structure
    this.amRad = new Float32Array(this.N_AMOEBA);
    this.amAng = new Float32Array(this.N_AMOEBA);
    this.amKind = new Uint8Array(this.N_AMOEBA);
    for (let i = 0; i < this.N_AMOEBA; i++) {
      if (i < 260) {
        this.amKind[i] = 0; // Iridescent outer double membrane
        this.amAng[i] = (i / 260) * Math.PI * 2;
        this.amRad[i] = 0.95 + 0.10 * hash01(i * 13);
      } else if (i < 410) {
        this.amKind[i] = 1; // Delicate inner membrane + filament bridge
        this.amAng[i] = ((i - 260) / 150) * Math.PI * 2;
        this.amRad[i] = 0.72 + 0.10 * hash01(i * 17);
      } else if (i < 760) {
        this.amKind[i] = 2; // Swirling phase-colored cytoplasm + micro-vacuoles
        this.amAng[i] = (i * golden) % (Math.PI * 2);
        this.amRad[i] = 0.16 + 0.68 * Math.sqrt(hash01(i * 23));
      } else {
        this.amKind[i] = 3; // Luminous blue-cyan-coral cellular nucleus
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
      const spd = 0.25 + 0.72 * hash01(idx * 59 + k * 7);
      if (inward) {
        this.burstX[idx] = x + Math.cos(ang) * (0.12 + 0.08 * spd);
        this.burstY[idx] = y + Math.sin(ang) * (0.12 + 0.08 * spd);
        this.burstVx[idx] = -Math.cos(ang) * spd * 0.75;
        this.burstVy[idx] = -Math.sin(ang) * spd * 0.75;
      } else {
        this.burstX[idx] = x + Math.cos(ang) * 0.02;
        this.burstY[idx] = y + Math.sin(ang) * 0.02;
        this.burstVx[idx] = Math.cos(ang) * spd * 0.92;
        this.burstVy[idx] = Math.sin(ang) * spd * 0.92;
      }
      this.burstLife[idx] = 0.85 + 0.35 * hash01(idx * 17 + k);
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
    // Scroll-wheel microscope zoom toward cursor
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
        this.targetCamX = clamp(wxBefore - (nx / this._aspectScale[0]) / this.targetCamZoom, -0.85, 0.85);
        this.targetCamY = clamp(wyBefore - (ny / this._aspectScale[1]) / this.targetCamZoom, -0.85, 0.85);
      }
      this._clearTrails();
      this._needsDraw = true;
    }, { passive: false });

    // Drag to pan vs clean click to move Golden Colony / Shift+Click to flip
    let dragStart = null;
    let dragged = false;
    this.canvas.addEventListener("pointerdown", (e) => {
      dragStart = { x: e.clientX, y: e.clientY, cx: this.targetCamX, cy: this.targetCamY };
      dragged = false;
    });
    window.addEventListener("pointermove", (e) => {
      if (!dragStart) return;
      const dx = e.clientX - dragStart.x;
      const dy = e.clientY - dragStart.y;
      if (Math.hypot(dx, dy) > 6) {
        dragged = true;
        if (this.camZoom > 1.02) {
          this.followAmoeba = false;
          const rect = this.canvas.getBoundingClientRect();
          const scaleX = 2.0 / (Math.max(1, rect.width) * this._aspectScale[0] * this.camZoom);
          const scaleY = 2.0 / (Math.max(1, rect.height) * this._aspectScale[1] * this.camZoom);
          this.targetCamX = clamp(dragStart.cx - dx * scaleX, -0.88, 0.88);
          this.targetCamY = clamp(dragStart.cy + dy * scaleY, -0.88, 0.88);
          this._clearTrails();
          this._needsDraw = true;
        }
      }
    });
    window.addEventListener("pointerup", (e) => {
      if (!dragStart) return;
      const wasDragged = dragged;
      dragStart = null;
      if (wasDragged) return;
      const rect = this.canvas.getBoundingClientRect();
      if (e.clientX < rect.left || e.clientX > rect.right || e.clientY < rect.top || e.clientY > rect.bottom) return;

      const [wx, wy] = this._screenToWorld(e.clientX, e.clientY);
      if (Math.hypot(wx, wy) > 1.02) return;
      const world = this.frame ? this.frame.world : null;
      if (!world || !Array.isArray(world.entities)) return;

      let best = null;
      let bestDist = Infinity;
      for (const ent of world.entities) {
        if (ent.kind !== "nutrient" && ent.kind !== "toxin") continue;
        if (ent.active === false) continue;
        const d = Math.hypot(Number(ent.x) - wx, Number(ent.y) - wy);
        if (d < bestDist) {
          bestDist = d;
          best = ent;
        }
      }
      const flipThresh = e.shiftKey ? 0.19 : 0.085;
      if (best && bestDist <= flipThresh) {
        this.onCommand({ cmd: "flip_entity", id: Number(best.id) });
      } else {
        this.onCommand({
          cmd: "move_goal",
          x: Number(clamp(wx, -0.90, 0.90).toFixed(4)),
          y: Number(clamp(wy, -0.90, 0.90).toFixed(4)),
        });
      }
    });
  }

  // True O(N) Spatial-Hash Particle-Life Simulation + Entity Cavities & Amoeba Hydrodynamics
  _stepParticleLife(dt, world) {
    if (dt <= 0 || !world || !world.amoeba) return;
    const N = this.N_SOUP;
    const G = this.GRID_N;
    const sx = this.soupX;
    const sy = this.soupY;
    const svx = this.soupVx;
    const svy = this.soupVy;
    const ssp = this.soupSp;
    const head = this.cellHead;
    const next = this.cellNext;

    head.fill(-1);
    const halfG = G * 0.5;
    for (let i = 0; i < N; i++) {
      const cx = clamp(Math.floor((sx[i] + 1.0) * halfG), 0, G - 1);
      const cy = clamp(Math.floor((sy[i] + 1.0) * halfG), 0, G - 1);
      const cid = cy * G + cx;
      next[i] = head[cid];
      head[cid] = i;
    }

    const rMax = 0.072;
    const rMax2 = rMax * rMax;
    const rMin = 0.022;
    const ax = this.visAm.x;
    const ay = this.visAm.y;
    const avx = this.visAm.vx;
    const avy = this.visAm.vy;
    const dishR = Number(world.dish_radius ?? 0.96) - 0.015;
    const ents = Array.isArray(world.entities) ? world.entities : [];
    const damp = Math.exp(-4.6 * dt);
    const forceGain = 0.58;

    for (let i = 0; i < N; i++) {
      const xi = sx[i];
      const yi = sy[i];
      const spi = ssp[i];
      const cx = clamp(Math.floor((xi + 1.0) * halfG), 0, G - 1);
      const cy = clamp(Math.floor((yi + 1.0) * halfG), 0, G - 1);

      let fx = 0.0;
      let fy = 0.0;
      let checked = 0;

      // Local Particle-Life multi-species forces (self-organizing biofilm webs & membranes!)
      for (let oy = -1; oy <= 1; oy++) {
        const ny = cy + oy;
        if (ny < 0 || ny >= G) continue;
        const rowOff = ny * G;
        for (let ox = -1; ox <= 1; ox++) {
          const nx = cx + ox;
          if (nx < 0 || nx >= G) continue;
          let j = head[rowOff + nx];
          while (j !== -1 && checked < 18) {
            if (j !== i) {
              const dx = sx[j] - xi;
              const dy = sy[j] - yi;
              const d2 = dx * dx + dy * dy;
              if (d2 > 1e-7 && d2 < rMax2) {
                const d = Math.sqrt(d2);
                let f = 0.0;
                if (d < rMin) {
                  // Short-range Pauli/steric core repulsion prevents collapse into clumps!
                  f = -1.65 * (1.0 - d / rMin);
                } else {
                  const u = (d - rMin) / (rMax - rMin);
                  const tri = 1.0 - Math.abs(2.0 * u - 1.0);
                  f = SPECIES_MATRIX[spi][ssp[j]] * tri;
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

      // Gentle ambient thermal current so biofilm stays richly distributed across the dish
      fx += -yi * 0.04 + 0.028 * Math.sin(yi * 6.5 + this.visTime * 0.4 + spi);
      fy += xi * 0.04 + 0.028 * Math.cos(xi * 6.5 - this.visTime * 0.4 - spi);

      // Living amoeba displaces & sweeps fluid particles organically around its membrane
      const adx = xi - ax;
      const ady = yi - ay;
      const ad2 = adx * adx + ady * ady + 0.001;
      if (ad2 < 0.095) {
        const ad = Math.sqrt(ad2);
        if (ad < 0.145) {
          const push = (0.145 - ad) * 4.8;
          fx += (adx / ad) * push;
          fy += (ady / ad) * push;
        }
        const wake = (0.31 - ad) * 0.85;
        fx += avx * wake;
        fy += avy * wake;
      }

      // Entity cavity sculpture: toxins carve dramatic pitch-black exclusion voids!
      for (let eIdx = 0; eIdx < ents.length; eIdx++) {
        const e = ents[eIdx];
        if (e.active === false) continue;
        const edx = xi - Number(e.x);
        const edy = yi - Number(e.y);
        const ed2 = edx * edx + edy * edy;
        if (e.kind === "toxin" && ed2 < 0.036 && ed2 > 1e-6) {
          const ed = Math.sqrt(ed2);
          const cavR = 0.135;
          if (ed < cavR) {
            const p = (cavR - ed) * 9.0;
            fx += (edx / ed) * p - (edy / ed) * 0.35;
            fy += (edy / ed) * p + (edx / ed) * 0.35;
          }
        }
      }

      let nvx = (svx[i] + fx * dt) * damp;
      let nvy = (svy[i] + fy * dt) * damp;
      let nxi = xi + nvx * dt;
      let nyi = yi + nvy * dt;

      const rr = Math.hypot(nxi, nyi);
      if (rr > dishR && rr > 1e-6) {
        const inx = nxi / rr;
        const iny = nyi / rr;
        nxi = dishR * inx;
        nyi = dishR * iny;
        const vn = nvx * inx + nvy * iny;
        if (vn > 0) {
          nvx -= 1.6 * vn * inx;
          nvy -= 1.6 * vn * iny;
        }
      }
      sx[i] = nxi;
      sy[i] = nyi;
      svx[i] = nvx;
      svy[i] = nvy;
    }

    // Burst sparks decay
    const bdamp = Math.exp(-2.4 * dt);
    for (let i = 0; i < this.N_BURST; i++) {
      if (this.burstLife[i] <= 0) continue;
      this.burstX[i] += this.burstVx[i] * dt;
      this.burstY[i] += this.burstVy[i] * dt;
      this.burstVx[i] *= bdamp;
      this.burstVy[i] *= bdamp;
      this.burstLife[i] = Math.max(0, this.burstLife[i] - dt * 1.45);
    }
    if (this._dishFlash.alpha > 0.002) {
      this._dishFlash.alpha *= Math.exp(-3.5 * dt);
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
    if (resetHappened) {
      this._initParticles();
      this._clearTrails();
      this.visAm.init = false;
      this._prevCaptures = { goal: null, nutrient: null, toxin: null };
      this._dishFlash = { r: 0, g: 0, b: 0, alpha: 0 };
    }
    this.lastStep = step;
    this.lastPhysTime = physTime;

    const world = frame.world;
    if (world && world.amoeba) {
      const ax = Number(world.amoeba.x);
      const ay = Number(world.amoeba.y);
      if (!this.visAm.init || resetHappened) {
        this.visAm.x = ax;
        this.visAm.y = ay;
        this.visAm.vx = Number(world.amoeba.vx ?? 0);
        this.visAm.vy = Number(world.amoeba.vy ?? 0);
        this.visAm.heading = Number(world.amoeba.heading ?? 0);
        this.visAm.init = true;
        this.visTime = physTime;
      }
      const gCap = Number(tel.goal_captures ?? 0);
      const nCap = Number(tel.nutrient_captures ?? 0);
      const tHit = Number(tel.toxin_hits ?? 0);
      if (this._prevCaptures.goal !== null && !resetHappened) {
        if (gCap > this._prevCaptures.goal) {
          this._spawnBurst(ax, ay, [1.0, 0.84, 0.28], 60, true);
          this._dishFlash = { r: 1.0, g: 0.78, b: 0.26, alpha: 0.26 };
        }
        if (nCap > this._prevCaptures.nutrient) {
          this._spawnBurst(ax, ay, [0.18, 1.0, 0.72], 50, true);
          this._dishFlash = { r: 0.14, g: 0.96, b: 0.66, alpha: 0.20 };
        }
        if (tHit > this._prevCaptures.toxin) {
          this._spawnBurst(ax, ay, [1.0, 0.20, 0.48], 56, false);
          this._dishFlash = { r: 1.0, g: 0.18, b: 0.42, alpha: 0.24 };
        }
      }
      this._prevCaptures = { goal: gCap, nutrient: nCap, toxin: tHit };
    }

    if (!hadFrame || resetHappened) {
      this.render(true);
    }
  }

  _writeBuf(buf, idx, x, y, r, g, b, size, alpha) {
    const o = idx * this.STRIDE;
    buf[o] = x;
    buf[o + 1] = y;
    buf[o + 2] = r;
    buf[o + 3] = g;
    buf[o + 4] = b;
    buf[o + 5] = size;
    buf[o + 6] = alpha;
  }

  _packBuffers(frame) {
    const world = frame.world;
    const tel = frame.telemetry || {};
    const tVis = this.visTime;
    const nodes = Array.isArray(frame.nodes) ? frame.nodes : [];
    const am = world?.amoeba || { x: 0, y: 0, heading: 0, mode: "think", viability: 1.0, radius: 0.065, contour_radii: [] };
    const ax = this.visAm.x;
    const ay = this.visAm.y;
    const heading = this.visAm.heading;
    const viab = clamp(Number(am.viability ?? 1.0), 0, 1.5);
    const lowViab = viab < 0.35;
    const isWrong = world?.manifold_mode === "wrong" || tel.interventions?.manifold_mode === "wrong";

    // A. Soup particles (drawn into subtle soft-trail FBO for silky fluid wisps!)
    const speciesColors = isWrong
      ? [
          [0.95, 0.26, 0.46],
          [0.74, 0.24, 0.90],
          [1.00, 0.48, 0.30],
          [0.42, 0.56, 0.94],
        ]
      : [
          [0.14, 0.90, 0.62], // emerald biofilm
          [0.76, 0.30, 0.94], // violet micro-filament
          [0.20, 0.78, 1.00], // electric cyan
          [0.96, 0.40, 0.58], // coral-rose speck
        ];

    for (let i = 0; i < this.N_SOUP; i++) {
      const sc = speciesColors[this.soupSp[i]];
      const x = this.soupX[i];
      const y = this.soupY[i];
      const spd = Math.hypot(this.soupVx[i], this.soupVy[i]);
      const nearAm = Math.max(0, 1.0 - Math.hypot(x - ax, y - ay) / 0.34);
      const al = clamp(0.24 + 0.55 * spd + 0.40 * nearAm, 0.20, 0.92);
      this._writeBuf(this.soupData, i, x, y, sc[0], sc[1], sc[2], this.soupSz[i] * (1.0 + 0.35 * nearAm), al);
    }

    // B. Crisp layer: Colonies + Living Amoeba + Feelers + Bursts (ZERO stroboscopic ghost rings!)
    let cursor = 0;
    const ents = Array.isArray(world?.entities) ? world.entities.filter((e) => e.active !== false) : [];
    const perEnt = ents.length > 0 ? Math.floor(this.N_COLONY / ents.length) : 0;
    const golden = 2.399963229728653;

    for (let eIdx = 0; eIdx < ents.length; eIdx++) {
      const e = ents[eIdx];
      const ex = Number(e.x);
      const ey = Number(e.y);
      const baseR = Number(e.radius ?? 0.05);
      for (let k = 0; k < perEnt; k++) {
        const u = (k + 0.5) / Math.max(1, perEnt);
        const h1 = hash01(k * 29 + eIdx * 101);
        const h2 = hash01(k * 53 + eIdx * 37);
        if (e.kind === "goal") {
          const isHalo = k < perEnt * 0.34;
          const ang = k * golden + tVis * (isHalo ? 0.50 : -0.80) + 0.28 * Math.sin(u * 10.0 + tVis);
          const rad = isHalo
            ? baseR * (1.35 + 0.45 * h1 + 0.12 * Math.sin(ang * 3 + tVis * 2.0))
            : baseR * (0.08 + 1.05 * Math.pow(h2, 0.65));
          const col = isHalo ? [1.0, 0.74, 0.18] : k % 4 === 0 ? [1.0, 0.48, 0.62] : [1.0, 0.88, 0.28];
          this._writeBuf(this.crispData, cursor++, ex + Math.cos(ang) * rad, ey + Math.sin(ang) * rad, col[0], col[1], col[2], isHalo ? 1.8 : 2.6, isHalo ? 0.46 : 0.62);
        } else if (e.kind === "nutrient") {
          const isMem = k < perEnt * 0.30;
          const ang = k * golden + tVis * (isMem ? -0.45 : 0.68);
          const rad = isMem
            ? baseR * (1.24 + 0.22 * h1)
            : baseR * (0.06 + 0.96 * Math.pow(h2, 0.62));
          const col = isMem ? [0.16, 0.98, 0.72] : k % 3 === 0 ? [0.22, 0.78, 1.0] : [0.18, 0.98, 0.68];
          this._writeBuf(this.crispData, cursor++, ex + Math.cos(ang) * rad, ey + Math.sin(ang) * rad, col[0], col[1], col[2], isMem ? 1.7 : 2.4, isMem ? 0.45 : 0.56);
        } else if (e.kind === "toxin") {
          const isCore = k < perEnt * 0.18;
          const ang = k * golden + tVis * (isCore ? 1.15 : -0.35);
          if (isCore) {
            const rad = baseR * 0.36 * Math.sqrt(h1);
            this._writeBuf(this.crispData, cursor++, ex + Math.cos(ang) * rad, ey + Math.sin(ang) * rad, 1.0, 0.20, 0.50, 2.4, 0.84);
          } else {
            const asym = 0.20 * Math.sin(ang * 3 + eIdx * 1.7 + tVis * 0.6) + 0.12 * Math.cos(ang * 5 - tVis * 0.9);
            const rad = baseR * (1.92 + asym + 0.34 * h2);
            const col = k % 3 === 0 ? [0.98, 0.20, 0.48] : k % 3 === 1 ? [0.76, 0.24, 0.90] : [0.20, 0.86, 0.64];
            this._writeBuf(this.crispData, cursor++, ex + Math.cos(ang) * rad, ey + Math.sin(ang) * rad, col[0], col[1], col[2], 1.6 + 0.6 * h1, 0.52);
          }
        } else {
          const ringPhase = (((tVis * 0.95 + u) % 1) + 1) % 1;
          const ang = k * golden;
          const rad = baseR * (0.35 + 2.4 * ringPhase);
          this._writeBuf(this.crispData, cursor++, ex + Math.cos(ang) * rad, ey + Math.sin(ang) * rad, 0.74, 0.56, 1.0, 1.9, (1.0 - ringPhase) * 0.68);
        }
      }
    }
    while (cursor < this.N_COLONY) {
      this._writeBuf(this.crispData, cursor++, 9.0, 9.0, 0, 0, 0, 1.0, 0.0);
    }

    // Living Multicellular Amoeba (920 crisp particles — zero ghost rings!)
    const radii = Array.isArray(am.contour_radii) && am.contour_radii.length >= 8
      ? am.contour_radii
      : new Array(32).fill(Number(am.radius ?? 0.065));
    const nC = radii.length;
    const sampleContour = (angRel) => {
      const norm = (((angRel / (Math.PI * 2)) % 1) + 1) % 1;
      const f = norm * nC;
      const i0 = Math.floor(f) % nC;
      const i1 = (i0 + 1) % nC;
      const t = f - Math.floor(f);
      return Number(radii[i0]) * (1 - t) + Number(radii[i1]) * t;
    };

    for (let i = 0; i < this.N_AMOEBA; i++) {
      const kind = this.amKind[i];
      const nd = nodes.length > 0 ? nodes[i % nodes.length] : null;
      const ph = nd ? Number(nd.phase ?? 0) : tVis * 2.0 + i * 0.1;
      const amp = nd ? clamp(Number(nd.amp ?? 0.6), 0.15, 1.4) : 0.7;
      const flash = nd ? clamp(Number(nd.flash ?? 0), 0, 1) : 0;

      if (kind === 0 || kind === 1) {
        const angRel = this.amAng[i] + tVis * (kind === 0 ? 0.16 : -0.24);
        const cRad = sampleContour(angRel) * (kind === 0 ? 1.82 : 1.34);
        const angW = heading + angRel;
        const px = ax + Math.cos(angW) * cRad;
        const py = ay + Math.sin(angW) * cRad;
        let col = lowViab
          ? [1.0, 0.28, 0.54]
          : am.mode === "act"
          ? [0.18, 0.98, 0.82]
          : [0.26, 0.84, 1.0];
        if (kind === 1) col = [0.76, 0.40, 1.0];
        this._writeBuf(this.crispData, cursor++, px, py, col[0], col[1], col[2], kind === 0 ? 2.1 : 1.6, kind === 0 ? 0.76 : 0.48);
      } else if (kind === 2) {
        const angRel = this.amAng[i] + ph * 0.42 + tVis * 0.55;
        const cRad = sampleContour(angRel) * this.amRad[i] * 1.42;
        const angW = heading + angRel;
        const px = ax + Math.cos(angW) * cRad;
        const py = ay + Math.sin(angW) * cRad;
        const spCol = phaseSpectrum(ph);
        const boost = 0.54 + 0.44 * amp + 0.35 * flash;
        this._writeBuf(this.crispData, cursor++, px, py, spCol[0] * boost, spCol[1] * boost, spCol[2] * boost, 2.2 + 1.2 * flash, 0.52 + 0.28 * flash);
      } else {
        const angRel = this.amAng[i] - tVis * 0.82 + ph * 0.22;
        const cRad = Number(am.radius ?? 0.065) * this.amRad[i] * 2.45;
        const px = ax + Math.cos(angRel) * cRad;
        const py = ay + Math.sin(angRel) * cRad;
        const nCol = i % 3 === 0 ? [0.24, 0.90, 1.0] : i % 3 === 1 ? [0.98, 0.38, 0.80] : [0.54, 0.48, 1.0];
        this._writeBuf(this.crispData, cursor++, px, py, nCol[0], nCol[1], nCol[2], 2.7, 0.58);
      }
    }

    // Crisp Particle-Filament E_plan Feelers (220)
    const feelers = Array.isArray(world?.feelers) ? world.feelers : [];
    const feelerEnd = cursor + this.N_FEELER;
    if (feelers.length > 0) {
      const perF = Math.floor(this.N_FEELER / feelers.length);
      for (let fIdx = 0; fIdx < feelers.length; fIdx++) {
        const f = feelers[fIdx];
        const rawPts = Array.isArray(f.points) ? f.points : [];
        if (rawPts.length === 0) continue;
        // Anchor feeler origin smoothly at interpolated visAm position!
        const dxShift = ax - Number(am.x ?? ax);
        const dyShift = ay - Number(am.y ?? ay);
        const pts = [[ax, ay], ...rawPts.map(([x, y]) => [Number(x) + dxShift, Number(y) + dyShift])];
        const sel = Boolean(f.selected);
        for (let k = 0; k < perF && cursor < feelerEnd; k++) {
          const u = (((k / Math.max(1, perF)) + tVis * (sel ? 0.62 : 0.28)) % 1 + 1) % 1;
          const segF = u * (pts.length - 1);
          const s0 = Math.min(pts.length - 2, Math.floor(segF));
          const st = segF - s0;
          const jitter = (hash01(k * 73 + fIdx * 19) - 0.5) * (sel ? 0.011 : 0.007);
          const px = pts[s0][0] + (pts[s0 + 1][0] - pts[s0][0]) * st + jitter;
          const py = pts[s0][1] + (pts[s0 + 1][1] - pts[s0][1]) * st - jitter;
          const col = sel ? (am.mode === "think" ? [0.30, 0.96, 1.0] : [0.28, 1.0, 0.72]) : [0.68, 0.44, 0.98];
          this._writeBuf(this.crispData, cursor++, px, py, col[0], col[1], col[2], sel ? 2.5 : 1.5, sel ? 0.88 * (1 - 0.35 * u) : 0.34);
        }
      }
    }
    while (cursor < feelerEnd) {
      this._writeBuf(this.crispData, cursor++, 9.0, 9.0, 0, 0, 0, 1.0, 0.0);
    }

    // Burst sparks (140)
    for (let i = 0; i < this.N_BURST; i++) {
      const lf = this.burstLife[i];
      if (lf > 0.01) {
        this._writeBuf(
          this.crispData,
          cursor++,
          this.burstX[i],
          this.burstY[i],
          this.burstCol[3 * i],
          this.burstCol[3 * i + 1],
          this.burstCol[3 * i + 2],
          3.1 * lf,
          Math.min(1.0, lf * 1.15)
        );
      } else {
        this._writeBuf(this.crispData, cursor++, 9.0, 9.0, 0, 0, 0, 1.0, 0.0);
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

    if (!force && paused && !this._needsDraw && !camMoving) {
      return;
    }

    // Smooth 60fps camera tracking + amoeba interpolation + real Particle-Life biofilm stepping!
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
      this.targetCamX = clamp(this.visAm.x, -0.82, 0.82);
      this.targetCamY = clamp(this.visAm.y, -0.82, 0.82);
    }
    const camLerp = 1.0 - Math.exp(-12.0 * dtReal);
    this.camZoom += (this.targetCamZoom - this.camZoom) * camLerp;
    this.camX += (this.targetCamX - this.camX) * camLerp;
    this.camY += (this.targetCamY - this.camY) * camLerp;

    if (this.hudEl && this.frame) {
      const tel = this.frame.telemetry || {};
      this.hudEl.textContent = `zoom=${this.camZoom.toFixed(1)}x${this.followAmoeba ? " [FOLLOW]" : ""} · pop=${this.N_SOUP + this.N_CRISP} · particle-life webgl2 · step ${Number(tel.step ?? 0)}`;
    }

    this._needsDraw = false;
    const gl = this.gl;
    const w = this.canvas.width;
    const h = this.canvas.height;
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
    const srcIdx = this.fboIdx;
    const dstIdx = 1 - srcIdx;
    const pixScale = Math.min(w, h) / 480.0;

    // Pass 1: Softly decay ONLY ambient fluid-soup trail buffer (clears cleanly when camera pans/zooms!)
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

    // Pass 2: Draw ambient Particle-Life biofilm soup into trail FBO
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

    // Pass 3: Draw Amoeba + Colonies + Feelers + Bursts into CRISP fresh FBO (ZERO ghost-ring trails!)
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

    // Pass 4: Composite trail biofilm + crisp organism to screen canvas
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
    gl.uniform1f(gl.getUniformLocation(this.progBlit, "uDishRadius"), Number(world.dish_radius ?? 0.96));
    gl.bindVertexArray(this.quadVao);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);

    gl.bindVertexArray(null);
    this.fboIdx = dstIdx;
  }
}
