// Crisp WebGL2 Darkfield Procedural Labyrinth Renderer (`petri.js`, Stage 8 / d428).
// Renders razor-sharp anti-aliased capsule geometry for 8x8 (~48 walls) and 10x10 (~78 walls)
// procedural labyrinths, locked/open causal doors, subtle toggleable 88x88 conductance wave (psi),
// learned tactile scars, SLAM belief ghost ring, breadcrumb trail, entities, living organism,
// whiskers, and interactive maze editing tools — with ZERO WebGL errors.

const SEG_VS = `#version 300 es
precision highp float;
in vec2 aCorner;
in vec2 aP0;
in vec2 aP1;
in float aHalfW;
in vec4 aCol;
in float aDash;
uniform vec2 uAspectScale;
uniform vec2 uCamCenter;
uniform float uCamZoom;
out vec2 vLocal;
out float vLen;
out float vHalfW;
out vec4 vCol;
out float vDash;

void main() {
  vec2 d = aP1 - aP0;
  float len = length(d);
  vec2 u = len > 1e-5 ? (d / len) : vec2(1.0, 0.0);
  vec2 n = vec2(-u.y, u.x);
  float pad = aHalfW + 0.004;
  float lx = mix(-pad, len + pad, aCorner.x);
  float ly = aCorner.y * pad;
  vec2 wp = aP0 + u * lx + n * ly;
  vec2 screenP = (wp - uCamCenter) * uCamZoom * uAspectScale;
  gl_Position = vec4(screenP, 0.0, 1.0);
  vLocal = vec2(lx, ly);
  vLen = len;
  vHalfW = aHalfW;
  vCol = aCol;
  vDash = aDash;
}`;

const SEG_FS = `#version 300 es
precision mediump float;
in vec2 vLocal;
in float vLen;
in float vHalfW;
in vec4 vCol;
in float vDash;
out vec4 outCol;

void main() {
  float cx = clamp(vLocal.x, 0.0, vLen);
  float dist = length(vLocal - vec2(cx, 0.0));
  float aa = max(0.0022, vHalfW * 0.28);
  float alpha = 1.0 - smoothstep(vHalfW - aa, vHalfW + aa, dist);
  if (vDash > 0.5) {
    float phase = fract(vLocal.x / 0.042);
    if (phase > 0.56) alpha *= 0.14;
  }
  if (alpha < 0.01) discard;
  float edgeGlow = 1.0 + 0.22 * exp(-pow((dist - vHalfW * 0.65) / max(0.002, vHalfW * 0.45), 2.0));
  outCol = vec4(vCol.rgb * edgeGlow, vCol.a * alpha);
}`;

const DISC_VS = `#version 300 es
precision highp float;
in vec2 aCorner;
in vec2 aCenter;
in float aRadius;
in vec4 aCol;
in float aMode; // 0=soft glow, 1=solid orb, 2=crisp ring, 3=diamond, 4=dashed ring
uniform vec2 uAspectScale;
uniform vec2 uCamCenter;
uniform float uCamZoom;
out vec2 vUv;
out vec4 vCol;
out float vMode;

void main() {
  vec2 wp = aCenter + aCorner * aRadius;
  vec2 screenP = (wp - uCamCenter) * uCamZoom * uAspectScale;
  gl_Position = vec4(screenP, 0.0, 1.0);
  vUv = aCorner;
  vCol = aCol;
  vMode = aMode;
}`;

const DISC_FS = `#version 300 es
precision mediump float;
in vec2 vUv;
in vec4 vCol;
in float vMode;
out vec4 outCol;

void main() {
  float r = length(vUv);
  float alpha = 0.0;
  vec3 rgb = vCol.rgb;

  if (vMode < 0.5) {
    // 0: Soft field glow (conductance wave, scars, halos)
    if (r > 1.0) discard;
    float f = 1.0 - r * r;
    alpha = f * f * vCol.a;
  } else if (vMode < 1.5) {
    // 1: Crisp luminous orb (organism, food, goal core, toxin)
    if (r > 1.0) discard;
    float edge = 1.0 - smoothstep(0.76, 1.0, r);
    float core = exp(-r * r * 3.8);
    rgb = mix(vCol.rgb, vec3(1.0), core * 0.35);
    alpha = edge * vCol.a;
  } else if (vMode < 2.5) {
    // 2: Crisp glowing ring
    if (r > 1.0) discard;
    float band = 1.0 - smoothstep(0.06, 0.16, abs(r - 0.80));
    alpha = band * vCol.a;
  } else if (vMode < 3.5) {
    // 3: Diamond switch beacon
    float d = abs(vUv.x) + abs(vUv.y);
    if (d > 1.0) discard;
    float edge = 1.0 - smoothstep(0.78, 1.0, d);
    float rim = 1.0 - smoothstep(0.05, 0.18, abs(d - 0.72));
    rgb = mix(vCol.rgb, vec3(1.0), rim * 0.45);
    alpha = max(edge * 0.55, rim) * vCol.a;
  } else {
    // 4: Dashed ring (SLAM belief ghost / relocation phantom)
    if (r > 1.0) discard;
    float band = 1.0 - smoothstep(0.05, 0.15, abs(r - 0.82));
    float ang = atan(vUv.y, vUv.x);
    float dash = step(0.0, sin(ang * 10.0));
    alpha = band * dash * vCol.a;
  }

  if (alpha < 0.008) discard;
  outCol = vec4(rgb, alpha);
}`;

function clamp(v, lo, hi) { return Math.max(lo, Math.min(hi, v)); }

function lerpAngle(a, b, t) {
  let d = ((b - a + Math.PI) % (Math.PI * 2)) - Math.PI;
  if (d < -Math.PI) d += Math.PI * 2;
  return a + d * t;
}

const FLOOR_WAVE_RGB = [
  [0.14, 0.74, 0.98], // Floor 0: cyan
  [0.18, 0.94, 0.72], // Floor 1: emerald
  [0.98, 0.80, 0.24], // Floor 2: gold
  [0.72, 0.46, 0.98], // Floor 3: violet
  [0.98, 0.52, 0.30], // Floor 4
  [0.46, 0.92, 0.44], // Floor 5
];

export class DarkfieldGrandLabyrinthPetri {
  constructor(canvas, onCommand) {
    this.canvas = canvas;
    this.onCommand = onCommand;
    this.frame = null;
    this.lastStep = null;
    this._needsDraw = true;
    this.paintCount = 0;

    this.showWave = true;
    this.showScars = true;
    this.showSlam = true;
    this.toolMode = "move_goal";
    this._draftWall = null;

    this.visAm = { x: 0, y: 0, heading: 0, init: false };
    this.visTime = 0;
    this._lastRafMs = 0;

    this.camX = 0.0;
    this.camY = 0.0;
    this.camZoom = 1.0;
    this.targetCamX = 0.0;
    this.targetCamY = 0.0;
    this.targetCamZoom = 1.0;
    this._aspectScale = [1.0, 1.0];
    this._domainHalf = 0.92;

    this.MAX_SEGS = 1200;
    this.SEG_STRIDE = 10; // x0, y0, x1, y1, halfW, r, g, b, a, dash
    this.segData = new Float32Array(this.MAX_SEGS * this.SEG_STRIDE);

    this.MAX_DISCS = 4200;
    this.DISC_STRIDE = 8; // cx, cy, rad, r, g, b, a, mode
    this.discData = new Float32Array(this.MAX_DISCS * this.DISC_STRIDE);

    this._initGL();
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

  toggleWave() {
    this.showWave = !this.showWave;
    this._needsDraw = true;
    return this.showWave;
  }

  toggleScars() {
    this.showScars = !this.showScars;
    this._needsDraw = true;
    return this.showScars;
  }

  toggleSlam() {
    this.showSlam = !this.showSlam;
    this._needsDraw = true;
    return this.showSlam;
  }

  resetCamera() {
    this.targetCamX = 0.0;
    this.targetCamY = 0.0;
    this.targetCamZoom = 1.0;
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
      antialias: true, alpha: false, depth: false,
      preserveDrawingBuffer: true, powerPreference: "high-performance",
    });
    if (!gl) throw new Error("WebGL2 required");

    // Segment instanced pipeline
    this.progSeg = this._linkProgram(SEG_VS, SEG_FS);
    this.segLoc = {
      uAspectScale: gl.getUniformLocation(this.progSeg, "uAspectScale"),
      uCamCenter: gl.getUniformLocation(this.progSeg, "uCamCenter"),
      uCamZoom: gl.getUniformLocation(this.progSeg, "uCamZoom"),
    };
    this.segVao = gl.createVertexArray();
    gl.bindVertexArray(this.segVao);
    const segQuad = new Float32Array([0, -1, 1, -1, 0, 1, 1, 1]);
    const segCornerBuf = gl.createBuffer();
    gl.bindBuffer(gl.ARRAY_BUFFER, segCornerBuf);
    gl.bufferData(gl.ARRAY_BUFFER, segQuad, gl.STATIC_DRAW);
    const locSC = gl.getAttribLocation(this.progSeg, "aCorner");
    gl.enableVertexAttribArray(locSC);
    gl.vertexAttribPointer(locSC, 2, gl.FLOAT, false, 0, 0);

    this.segInstBuf = gl.createBuffer();
    gl.bindBuffer(gl.ARRAY_BUFFER, this.segInstBuf);
    gl.bufferData(gl.ARRAY_BUFFER, this.segData.byteLength, gl.DYNAMIC_DRAW);
    const sByte = this.SEG_STRIDE * 4;
    const bindSegAttr = (name, size, offsetFloats) => {
      const loc = gl.getAttribLocation(this.progSeg, name);
      if (loc < 0) return;
      gl.enableVertexAttribArray(loc);
      gl.vertexAttribPointer(loc, size, gl.FLOAT, false, sByte, offsetFloats * 4);
      gl.vertexAttribDivisor(loc, 1);
    };
    bindSegAttr("aP0", 2, 0);
    bindSegAttr("aP1", 2, 2);
    bindSegAttr("aHalfW", 1, 4);
    bindSegAttr("aCol", 4, 5);
    bindSegAttr("aDash", 1, 9);

    // Disc instanced pipeline
    this.progDisc = this._linkProgram(DISC_VS, DISC_FS);
    this.discLoc = {
      uAspectScale: gl.getUniformLocation(this.progDisc, "uAspectScale"),
      uCamCenter: gl.getUniformLocation(this.progDisc, "uCamCenter"),
      uCamZoom: gl.getUniformLocation(this.progDisc, "uCamZoom"),
    };
    this.discVao = gl.createVertexArray();
    gl.bindVertexArray(this.discVao);
    const discQuad = new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]);
    const discCornerBuf = gl.createBuffer();
    gl.bindBuffer(gl.ARRAY_BUFFER, discCornerBuf);
    gl.bufferData(gl.ARRAY_BUFFER, discQuad, gl.STATIC_DRAW);
    const locDC = gl.getAttribLocation(this.progDisc, "aCorner");
    gl.enableVertexAttribArray(locDC);
    gl.vertexAttribPointer(locDC, 2, gl.FLOAT, false, 0, 0);

    this.discInstBuf = gl.createBuffer();
    gl.bindBuffer(gl.ARRAY_BUFFER, this.discInstBuf);
    gl.bufferData(gl.ARRAY_BUFFER, this.discData.byteLength, gl.DYNAMIC_DRAW);
    const dByte = this.DISC_STRIDE * 4;
    const bindDiscAttr = (name, size, offsetFloats) => {
      const loc = gl.getAttribLocation(this.progDisc, name);
      if (loc < 0) return;
      gl.enableVertexAttribArray(loc);
      gl.vertexAttribPointer(loc, size, gl.FLOAT, false, dByte, offsetFloats * 4);
      gl.vertexAttribDivisor(loc, 1);
    };
    bindDiscAttr("aCenter", 2, 0);
    bindDiscAttr("aRadius", 1, 2);
    bindDiscAttr("aCol", 4, 3);
    bindDiscAttr("aMode", 1, 7);

    gl.bindVertexArray(null);
  }

  _resize() {
    const rect = this.canvas.getBoundingClientRect();
    const dpr = Math.min(2.0, window.devicePixelRatio || 1.0);
    const w = Math.max(1, Math.round(rect.width * dpr));
    const h = Math.max(1, Math.round(rect.height * dpr));
    if (this.canvas.width !== w || this.canvas.height !== h) {
      this.canvas.width = w;
      this.canvas.height = h;
      this._needsDraw = true;
    }
    const aspect = w / Math.max(1, h);
    const invHalf = 1.0 / Math.max(0.5, this._domainHalf);
    if (aspect >= 1.0) {
      this._aspectScale = [invHalf / aspect, invHalf];
    } else {
      this._aspectScale = [invHalf, invHalf * aspect];
    }
  }

  _clientToWorld(clientX, clientY) {
    const rect = this.canvas.getBoundingClientRect();
    const nx = ((clientX - rect.left) / Math.max(1, rect.width)) * 2.0 - 1.0;
    const ny = 1.0 - ((clientY - rect.top) / Math.max(1, rect.height)) * 2.0;
    const wx = (nx / this._aspectScale[0]) / this.camZoom + this.camX;
    const wy = (ny / this._aspectScale[1]) / this.camZoom + this.camY;
    return [wx, wy];
  }

  _bindEvents() {
    let panning = false;
    let panLast = [0, 0];

    this.canvas.addEventListener("contextmenu", (e) => e.preventDefault());

    this.canvas.addEventListener("wheel", (e) => {
      e.preventDefault();
      const factor = e.deltaY < 0 ? 1.12 : 1.0 / 1.12;
      this.targetCamZoom = clamp(this.targetCamZoom * factor, 0.85, 4.5);
      this._needsDraw = true;
    }, { passive: false });

    this.canvas.addEventListener("mousedown", (e) => {
      if (e.button === 2 || e.button === 1) {
        panning = true;
        panLast = [e.clientX, e.clientY];
        return;
      }
      if (e.button !== 0) return;
      const [wx, wy] = this._clientToWorld(e.clientX, e.clientY);
      if (this.toolMode === "draw_wall") {
        this._draftWall = { x1: wx, y1: wy, x2: wx, y2: wy };
        this._needsDraw = true;
      } else if (this.toolMode === "move_goal") {
        this.onCommand({ cmd: "move_goal", x: wx, y: wy });
      } else if (this.toolMode === "erase_wall") {
        this.onCommand({ cmd: "erase_wall", x: wx, y: wy, radius: 0.12 });
      } else if (this.toolMode === "place_toxin") {
        this.onCommand({ cmd: "place_toxin", x: wx, y: wy });
      } else if (this.toolMode === "place_nutrient") {
        this.onCommand({ cmd: "place_nutrient", x: wx, y: wy });
      }
    });

    window.addEventListener("mousemove", (e) => {
      if (panning) {
        const rect = this.canvas.getBoundingClientRect();
        const dxN = ((e.clientX - panLast[0]) / Math.max(1, rect.width)) * 2.0;
        const dyN = -((e.clientY - panLast[1]) / Math.max(1, rect.height)) * 2.0;
        panLast = [e.clientX, e.clientY];
        this.targetCamX = clamp(this.targetCamX - (dxN / this._aspectScale[0]) / this.camZoom, -0.8, 0.8);
        this.targetCamY = clamp(this.targetCamY - (dyN / this._aspectScale[1]) / this.camZoom, -0.8, 0.8);
        this._needsDraw = true;
        return;
      }
      if (this._draftWall) {
        const [wx, wy] = this._clientToWorld(e.clientX, e.clientY);
        this._draftWall.x2 = wx;
        this._draftWall.y2 = wy;
        this._needsDraw = true;
      }
    });

    window.addEventListener("mouseup", () => {
      panning = false;
      if (this._draftWall) {
        const dw = this._draftWall;
        this._draftWall = null;
        if (Math.hypot(dw.x2 - dw.x1, dw.y2 - dw.y1) >= 0.045) {
          this.onCommand({ cmd: "add_wall", x1: dw.x1, y1: dw.y1, x2: dw.x2, y2: dw.y2 });
        }
        this._needsDraw = true;
      }
    });
  }

  setFrame(frame) {
    const hadFrame = Boolean(this.frame);
    this.frame = frame;
    this._needsDraw = true;
    if (!frame || !frame.world) return;

    const world = frame.world;
    const dh = Number(world.domain_half_extent || (Number(world.maze_half || 0.80) * 1.12));
    if (Math.abs(dh - this._domainHalf) > 0.005) {
      this._domainHalf = dh;
      this._resize();
    }

    const tel = frame.telemetry || {};
    const step = Number(tel.step ?? 0);
    const resetHappened = this.lastStep !== null && step < this.lastStep;
    this.lastStep = step;

    const am = world.amoeba;
    if (am) {
      const ax = Number(am.x), ay = Number(am.y);
      const jump = this.visAm.init ? Math.hypot(ax - this.visAm.x, ay - this.visAm.y) : 0;
      if (!this.visAm.init || resetHappened || jump > 0.30) {
        this.visAm.x = ax;
        this.visAm.y = ay;
        this.visAm.heading = Number(am.heading ?? 0);
        this.visAm.init = true;
      }
    }
    if (!hadFrame || resetHappened) this.render(true);
  }

  _pushSeg(countRef, x0, y0, x1, y1, halfW, r, g, b, a, dash = 0.0) {
    if (countRef.n >= this.MAX_SEGS) return;
    const o = countRef.n * this.SEG_STRIDE;
    const buf = this.segData;
    buf[o] = x0; buf[o + 1] = y0;
    buf[o + 2] = x1; buf[o + 3] = y1;
    buf[o + 4] = halfW;
    buf[o + 5] = r; buf[o + 6] = g; buf[o + 7] = b; buf[o + 8] = a;
    buf[o + 9] = dash;
    countRef.n += 1;
  }

  _pushDisc(countRef, cx, cy, rad, r, g, b, a, mode = 1.0) {
    if (countRef.n >= this.MAX_DISCS) return;
    const o = countRef.n * this.DISC_STRIDE;
    const buf = this.discData;
    buf[o] = cx; buf[o + 1] = cy;
    buf[o + 2] = rad;
    buf[o + 3] = r; buf[o + 4] = g; buf[o + 5] = b; buf[o + 6] = a;
    buf[o + 7] = mode;
    countRef.n += 1;
  }

  _drawBuffers(segCount, discCount) {
    const gl = this.gl;
    const drawDiscRange = (start, count, additive) => {
      if (count <= 0) return;
      gl.blendFunc(gl.SRC_ALPHA, additive ? gl.ONE : gl.ONE_MINUS_SRC_ALPHA);
      gl.useProgram(this.progDisc);
      gl.uniform2f(this.discLoc.uAspectScale, this._aspectScale[0], this._aspectScale[1]);
      gl.uniform2f(this.discLoc.uCamCenter, this.camX, this.camY);
      gl.uniform1f(this.discLoc.uCamZoom, this.camZoom);
      gl.bindVertexArray(this.discVao);
      gl.bindBuffer(gl.ARRAY_BUFFER, this.discInstBuf);
      gl.bufferSubData(gl.ARRAY_BUFFER, 0, this.discData.subarray(start * this.DISC_STRIDE, (start + count) * this.DISC_STRIDE));
      gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, count);
    };

    const drawSegRange = (start, count, additive) => {
      if (count <= 0) return;
      gl.blendFunc(gl.SRC_ALPHA, additive ? gl.ONE : gl.ONE_MINUS_SRC_ALPHA);
      gl.useProgram(this.progSeg);
      gl.uniform2f(this.segLoc.uAspectScale, this._aspectScale[0], this._aspectScale[1]);
      gl.uniform2f(this.segLoc.uCamCenter, this.camX, this.camY);
      gl.uniform1f(this.segLoc.uCamZoom, this.camZoom);
      gl.bindVertexArray(this.segVao);
      gl.bindBuffer(gl.ARRAY_BUFFER, this.segInstBuf);
      gl.bufferSubData(gl.ARRAY_BUFFER, 0, this.segData.subarray(start * this.SEG_STRIDE, (start + count) * this.SEG_STRIDE));
      gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, count);
    };

    // Draw field layer first, then segments (walls + trail + whiskers), then entities + organism on top
    drawDiscRange(0, discCount.fieldEnd, true);
    drawSegRange(0, segCount.n, false);
    drawDiscRange(discCount.fieldEnd, discCount.n - discCount.fieldEnd, false);
    gl.bindVertexArray(null);
  }

  render(force = false) {
    this._resize();
    const nowMs = performance.now();
    const dt = this._lastRafMs > 0 ? Math.min(0.05, (nowMs - this._lastRafMs) / 1000.0) : 0.016;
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
      const alpha = 1.0 - Math.exp(-18.0 * dt);
      this.visAm.x += (Number(am.x) - this.visAm.x) * alpha;
      this.visAm.y += (Number(am.y) - this.visAm.y) * alpha;
      this.visAm.heading = lerpAngle(this.visAm.heading, Number(am.heading ?? 0), alpha);
      this.visTime += dt * Number(this.frame?.telemetry?.speed ?? 1.0);
    }

    const camLerp = 1.0 - Math.exp(-14.0 * dt);
    this.camZoom += (this.targetCamZoom - this.camZoom) * camLerp;
    this.camX += (this.targetCamX - this.camX) * camLerp;
    this.camY += (this.targetCamY - this.camY) * camLerp;

    this._needsDraw = false;
    const gl = this.gl;
    const w = this.canvas.width, h = this.canvas.height;
    if (w <= 0 || h <= 0) return;

    this.paintCount += 1;
    gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    gl.viewport(0, 0, w, h);
    gl.clearColor(0.024, 0.041, 0.078, 1.0);
    gl.clear(gl.COLOR_BUFFER_BIT);
    gl.enable(gl.BLEND);

    if (!this.frame || !world) return;

    const segC = { n: 0 };
    const discC = { n: 0, fieldEnd: 0 };
    const tVis = this.visTime;
    const half = Number(world.maze_half || 0.80);
    const gridN = Number(world.maze_grid_n || 8);
    const cellW = (2.0 * half) / Math.max(1, gridN);
    const smap = world.subjective_map || null;
    const displayFl = Number(smap?.display_floor ?? 0);
    const waveRgb = FLOOR_WAVE_RGB[displayFl % FLOOR_WAVE_RGB.length];

    // 1. Subtle Toggleable Field Overlay (Conductance Wave psi + Learned Wall Scars)
    if (smap && Array.isArray(smap.cells) && (this.showWave || this.showScars)) {
      const Gn = Number(smap.grid_n || 44);
      const L = Number(smap.map_half_extent || 1.98);
      const dx = (2.0 * L) / Gn;
      const bx = Number(smap.birth_x || 0);
      const by = Number(smap.birth_y || 0);
      const bhd = Number(smap.birth_heading || 0);
      const cb = Math.cos(bhd), sb = Math.sin(bhd);
      const showValWave = Boolean(smap.showing_value_wave);
      const cells = smap.cells;

      for (let i = 0; i < cells.length; i++) {
        const c = cells[i];
        const sx = -L + (Number(c[0]) + 0.5) * dx;
        const sy = -L + (Number(c[1]) + 0.5) * dx;
        const wx = bx + sx * cb - sy * sb;
        const wy = by + sx * sb + sy * cb;
        if (Math.abs(wx) > half + 0.05 || Math.abs(wy) > half + 0.05) continue;

        const scar = Number(c[2] || 0);
        const psi = Number(c[3] || 0);
        const mPos = Number(c[4] || 0);
        const mNeg = Number(c[5] || 0);
        const portalG = Number(c[7] || 0);

        if (this.showWave && portalG > 0.14) {
          this._pushDisc(discC, wx, wy, dx * 1.45, 0.98, 0.84, 0.28, 0.28 * portalG, 0.0);
        }
        if (this.showWave && mPos > 0.14) {
          this._pushDisc(discC, wx, wy, dx * 1.35, 0.20, 0.95, 0.62, 0.24 * mPos, 0.0);
        }
        if (this.showWave && mNeg > 0.14) {
          this._pushDisc(discC, wx, wy, dx * 1.35, 0.98, 0.22, 0.44, 0.26 * mNeg, 0.0);
        }
        if (this.showScars && scar > 0.24) {
          this._pushDisc(discC, wx, wy, dx * 0.56, 0.98, 0.62, 0.20, 0.19 * scar, 0.0);
        } else if (this.showWave && psi > 0.20) {
          const gain = showValWave ? 0.28 : 0.14;
          this._pushDisc(discC, wx, wy, dx * 1.24, waveRgb[0], waveRgb[1], waveRgb[2], gain * psi, 0.0);
        }
      }
    }

    // Subtle organism ambient aura in field layer
    const am = world.amoeba || { x: 0, y: 0, heading: 0, radius: 0.032, starved: false };
    const ax = this.visAm.x, ay = this.visAm.y, heading = this.visAm.heading;
    const starved = Boolean(am.starved);
    if (!starved) {
      this._pushDisc(discC, ax, ay, 0.115, 0.20, 0.88, 1.0, 0.18, 0.0);
    }
    discC.fieldEnd = discC.n;

    // 2. Subtle Labyrinth Floor Grid Lines
    for (let k = 1; k < gridN; k++) {
      const pos = -half + k * cellW;
      this._pushSeg(segC, pos, -half, pos, half, 0.0020, 0.35, 0.50, 0.72, 0.10, 0.0);
      this._pushSeg(segC, -half, pos, half, pos, 0.0020, 0.35, 0.50, 0.72, 0.10, 0.0);
    }

    // 3. Breadcrumb Exploration Trail
    const trail = Array.isArray(world.trail) ? world.trail : [];
    if (trail.length >= 2) {
      for (let k = 1; k < trail.length; k++) {
        const u = k / trail.length;
        const p0 = trail[k - 1];
        const p1 = trail[k];
        if (Math.hypot(p1[0] - p0[0], p1[1] - p0[1]) > 0.25) continue;
        this._pushSeg(
          segC,
          Number(p0[0]), Number(p0[1]),
          Number(p1[0]), Number(p1[1]),
          0.0042 + 0.0038 * u,
          0.18 + 0.12 * u, 0.82 + 0.16 * u, 0.95,
          0.12 + 0.58 * u * u,
          0.0
        );
      }
    }

    // 4. Crisp Procedural Maze Walls, Doors & Outer Frame
    const walls = Array.isArray(world.walls) ? world.walls : [];
    for (let i = 0; i < walls.length; i++) {
      const wl = walls[i];
      const x1 = Number(wl.x1), y1 = Number(wl.y1), x2 = Number(wl.x2), y2 = Number(wl.y2);
      const isBarrier = Boolean(wl.is_barrier);
      const active = wl.active !== false;
      const isOuter = wl.is_interior === false;
      const tag = String(wl.tag || "");

      if (isBarrier && active) {
        // Locked Door / Sealed Tolman Wall — vivid amber/coral energy barrier
        const pulse = 0.84 + 0.16 * Math.sin(tVis * 5.0 + i);
        const isVault = tag.includes("door_b") || tag.includes("vault");
        const col = isVault ? [1.0, 0.34, 0.48] : [1.0, 0.68, 0.18];
        this._pushSeg(segC, x1, y1, x2, y2, 0.0115, col[0], col[1], col[2], 0.96 * pulse, 1.0);
        this._pushDisc(discC, x1, y1, 0.017, 1.0, 0.86, 0.34, 0.95, 1.0);
        this._pushDisc(discC, x2, y2, 0.017, 1.0, 0.86, 0.34, 0.95, 1.0);
      } else if (isBarrier && !active) {
        // Unlocked Door / Opened Tolman Passage — crisp emerald threshold posts
        this._pushSeg(segC, x1, y1, x2, y2, 0.0045, 0.20, 0.95, 0.68, 0.32, 1.0);
        this._pushDisc(discC, x1, y1, 0.014, 0.22, 0.98, 0.70, 0.92, 1.0);
        this._pushDisc(discC, x2, y2, 0.014, 0.22, 0.98, 0.70, 0.92, 1.0);
      } else if (active) {
        // Crisp labyrinth wall (outer slightly bolder, interior sharp luminous slate-blue)
        if (isOuter) {
          this._pushSeg(segC, x1, y1, x2, y2, 0.0125, 0.42, 0.68, 0.98, 0.94, 0.0);
        } else {
          this._pushSeg(segC, x1, y1, x2, y2, 0.0095, 0.36, 0.62, 0.96, 0.92, 0.0);
        }
      }
    }

    if (this._draftWall) {
      const dw = this._draftWall;
      this._pushSeg(segC, dw.x1, dw.y1, dw.x2, dw.y2, 0.011, 1.0, 0.84, 0.26, 0.92, 1.0);
    }

    // 5. Tactile Whisker Rays & Subtle Novelty Direction Arrow
    const rays = Array.isArray(world.whisker_rays) ? world.whisker_rays : [];
    const dxAm = ax - Number(am.x ?? ax);
    const dyAm = ay - Number(am.y ?? ay);
    if (!starved) {
      for (let k = 0; k < rays.length; k++) {
        const r = rays[k];
        const ct = Number(r.contact || 0);
        const x2 = Number(r.x2) + dxAm;
        const y2 = Number(r.y2) + dyAm;
        if (ct > 0.10) {
          this._pushSeg(segC, ax, ay, x2, y2, 0.0032, 1.0, 0.68, 0.28, 0.32 + 0.52 * ct, 0.0);
          this._pushDisc(discC, x2, y2, 0.012, 1.0, 0.74, 0.30, 0.85, 1.0);
        } else {
          this._pushSeg(segC, ax, ay, x2, y2, 0.0022, 0.36, 0.76, 0.95, 0.20, 0.0);
        }
      }
    }

    // 6. Subtle Landmarks (very unobtrusive dots, brighten gently when sensed)
    const lms = Array.isArray(world.landmarks) ? world.landmarks : [];
    for (let i = 0; i < lms.length; i++) {
      const lm = lms[i];
      const s = clamp(Number(lm.sensed || 0), 0, 1);
      this._pushDisc(
        discC,
        Number(lm.x), Number(lm.y),
        0.009 + 0.012 * s,
        0.30 + 0.30 * s, 0.78 + 0.20 * s, 0.98,
        0.16 + 0.62 * s,
        2.0
      );
    }

    // 7. Inter-Floor Portals
    const portals = Array.isArray(world.learned_portals) ? world.learned_portals : [];
    for (let i = 0; i < portals.length; i++) {
      const pt = portals[i];
      const isAct = Boolean(pt.active);
      this._pushDisc(discC, Number(pt.x), Number(pt.y), 0.052, isAct ? 0.24 : 0.45, isAct ? 0.94 : 0.48, isAct ? 1.0 : 0.62, isAct ? 0.82 : 0.35, 2.0);
      this._pushDisc(discC, Number(pt.x), Number(pt.y), 0.028, 1.0, 0.86, 0.34, isAct ? 0.80 : 0.25, 2.0);
    }

    // 8. Entities: Golden Goal, Switches, Nutrients, Toxins
    const ents = Array.isArray(world.entities) ? world.entities : [];
    for (let i = 0; i < ents.length; i++) {
      const e = ents[i];
      const kind = String(e.kind || "");
      const ex = Number(e.x), ey = Number(e.y);
      const isAct = e.active !== false;
      const pulse = 0.92 + 0.08 * Math.sin(tVis * 4.2 + i);

      if (kind === "goal" && isAct) {
        this._pushDisc(discC, ex, ey, 0.072 * pulse, 1.0, 0.80, 0.22, 0.26, 0.0);
        this._pushDisc(discC, ex, ey, 0.044 * pulse, 1.0, 0.84, 0.24, 0.96, 1.0);
        this._pushDisc(discC, ex, ey, 0.058 * pulse, 1.0, 0.92, 0.48, 0.80, 2.0);
      } else if (kind === "pad_alpha" || kind === "pad_beta") {
        const isB = kind === "pad_beta";
        const col = isB ? [0.76, 0.48, 1.0] : [0.22, 0.92, 1.0];
        const a = isAct ? 0.95 : 0.30;
        this._pushDisc(discC, ex, ey, 0.048 * pulse, col[0], col[1], col[2], a, 3.0);
        this._pushDisc(discC, ex, ey, 0.062, col[0], col[1], col[2], a * 0.45, 2.0);
      } else if (kind === "nutrient" && isAct) {
        this._pushDisc(discC, ex, ey, 0.052, 0.18, 0.96, 0.66, 0.22, 0.0);
        this._pushDisc(discC, ex, ey, 0.032, 0.20, 0.95, 0.66, 0.94, 1.0);
      } else if (kind === "toxin" && isAct) {
        this._pushDisc(discC, ex, ey, 0.056, 0.98, 0.22, 0.44, 0.24, 0.0);
        this._pushDisc(discC, ex, ey, 0.030, 0.98, 0.24, 0.46, 0.95, 1.0);
        this._pushDisc(discC, ex, ey, 0.045, 0.98, 0.34, 0.56, 0.72, 2.0);
      } else if (kind === "neutral_scent" && isAct) {
        this._pushDisc(discC, ex, ey, 0.024, 0.52, 0.64, 0.82, 0.55, 2.0);
      }
    }

    // 9. SLAM Belief Ghost Ring & Drift Tether
    if (this.showSlam && smap && !starved) {
      const gx = Number(smap.est_x ?? ax);
      const gy = Number(smap.est_y ?? ay);
      const err = Math.hypot(gx - ax, gy - ay);
      this._pushDisc(discC, gx, gy, 0.046, 0.42, 0.92, 1.0, 0.78, 4.0);
      if (err > 0.05) {
        const isBig = err > 0.16;
        this._pushSeg(
          segC, ax, ay, gx, gy, 0.0036,
          isBig ? 0.98 : 0.98, isBig ? 0.36 : 0.78, isBig ? 0.52 : 0.34,
          0.72, 1.0
        );
      }
    }

    // Relocation phantom ring
    const relocOld = world.reloc_ghost_xy;
    if (Array.isArray(relocOld) && relocOld.length === 2) {
      this._pushDisc(discC, Number(relocOld[0]), Number(relocOld[1]), 0.054, 1.0, 0.70, 0.24, 0.75, 4.0);
    }

    // 10. Living Organism Body + Heading Chevron
    const amRad = Number(am.radius || 0.032) * 1.18;
    const ch = Math.cos(heading), sh = Math.sin(heading);
    if (starved) {
      this._pushDisc(discC, ax, ay, amRad * 1.2, 0.96, 0.34, 0.52, 0.45, 2.0);
    } else {
      this._pushDisc(discC, ax, ay, amRad * 1.35, 0.22, 0.95, 0.86, 0.35, 2.0);
      this._pushDisc(discC, ax, ay, amRad, 0.22, 0.96, 0.82, 0.98, 1.0);
      // Crisp forward heading chevron
      const tipX = ax + ch * (amRad * 1.65);
      const tipY = ay + sh * (amRad * 1.65);
      const backX = ax + ch * (amRad * 0.65);
      const backY = ay + sh * (amRad * 0.65);
      const perpX = -sh * (amRad * 0.65);
      const perpY = ch * (amRad * 0.65);
      this._pushSeg(segC, backX + perpX, backY + perpY, tipX, tipY, 0.0052, 1.0, 0.98, 0.78, 0.98, 0.0);
      this._pushSeg(segC, backX - perpX, backY - perpY, tipX, tipY, 0.0052, 1.0, 0.98, 0.78, 0.98, 0.0);
    }

    this._drawBuffers(segC, discC);
  }
}
