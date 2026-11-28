// Right View: Three.js 0.180.0 Live 3D Coupled-Oscillator Brain Field.
// Renders generic `nodes[]` and `edges[]` schemas via dynamically sized
// InstancedBufferGeometry, alongside `d414` region/constellation palettes and
// `pacemaker` sizing (128 ODE-integrated oscillators + 16 planner readout nodes,
// static candidate C4 affinity edges). All visuals are driven strictly by physics
// snapshots (zero wall-clock animations).

import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { EffectComposer } from "three/addons/postprocessing/EffectComposer.js";
import { RenderPass } from "three/addons/postprocessing/RenderPass.js";
import { UnrealBloomPass } from "three/addons/postprocessing/UnrealBloomPass.js";
import { OutputPass } from "three/addons/postprocessing/OutputPass.js";

const REGION_BASE_COLORS = {
  sensory: [1.0, 0.72, 0.28],
  motor: [0.22, 0.96, 0.66],
  hidden: [0.66, 0.54, 0.98],
  manifold: [0.22, 0.9, 1.0],
  pacemaker: [0.38, 0.65, 0.98],
  ear: [0.96, 0.45, 0.72],
  mouth: [0.18, 0.84, 0.75],
};

const CONSTELLATION_COLORS = {
  memory: [0.66, 0.54, 0.98],
  working_context: [0.22, 0.9, 1.0],
  sensory_onset: [1.0, 0.78, 0.3],
  eligibility: [0.22, 0.96, 0.66],
  projective_rollout: [0.98, 0.46, 0.68],
};

const NODE_VS = `
attribute vec3 aCenter;
attribute vec3 aColor;
attribute vec3 aRim;
attribute float aSize;
attribute float aGlow;
attribute float aPhase;
attribute float aFlash;
varying vec2 vUv;
varying vec2 vDotPos;
varying vec3 vColor;
varying vec3 vRim;
varying float vGlow;
varying float vFlash;
void main() {
  vec4 mv = modelViewMatrix * vec4(aCenter, 1.0);
  mv.xy += position.xy * aSize;
  gl_Position = projectionMatrix * mv;
  vUv = position.xy;
  vDotPos = vec2(cos(aPhase), sin(aPhase)) * 0.76;
  vColor = aColor;
  vRim = aRim;
  vGlow = aGlow;
  vFlash = aFlash;
}`;

const NODE_FS = `
varying vec2 vUv;
varying vec2 vDotPos;
varying vec3 vColor;
varying vec3 vRim;
varying float vGlow;
varying float vFlash;
void main() {
  float r2 = dot(vUv, vUv);
  if (r2 > 1.0) discard;
  float r = sqrt(r2);
  float inv = 1.0 - r2;
  float inv2 = inv * inv;
  float core = inv2 * inv2 * inv2 * (0.62 + 1.05 * vGlow + 1.15 * vFlash);
  float halo = inv2 * (0.28 * vGlow + 0.44 * vFlash);
  float ring = max(0.0, 1.0 - abs(r - 0.76) * 16.0) * (0.45 + 0.7 * vFlash);
  vec2 dv = vUv - vDotPos;
  float dotp = max(0.0, 1.0 - dot(dv, dv) * 48.0);
  dotp = dotp * dotp * (0.7 + 0.9 * vGlow);
  float shock = max(0.0, 1.0 - abs(r - 0.94) * 18.0) * vFlash;
  vec3 col = vColor * (core + halo)
           + vRim * ring * 0.78
           + mix(vColor, vec3(1.0, 0.94, 0.72), 0.5) * dotp
           + vec3(1.0, 0.93, 0.74) * shock * 0.95;
  gl_FragColor = vec4(col, 1.0);
}`;

const EDGE_VS = `
attribute vec3 aStart;
attribute vec3 aEnd;
attribute vec3 aColA;
attribute vec3 aColB;
attribute float aAlpha;
attribute float aWidth;
attribute float aFlow;
attribute float aFlowAmp;
uniform vec2 uRes;
varying float vT;
varying float vSide;
varying vec3 vCol;
varying float vAlpha;
varying float vFlow;
varying float vFlowAmp;
void main() {
  vec4 cs = projectionMatrix * modelViewMatrix * vec4(aStart, 1.0);
  vec4 ce = projectionMatrix * modelViewMatrix * vec4(aEnd, 1.0);
  float ws = max(abs(cs.w), 1e-3);
  float we = max(abs(ce.w), 1e-3);
  vec2 ss = cs.xy / ws;
  vec2 se = ce.xy / we;
  vec2 d = (se - ss) * uRes;
  float len = max(length(d), 1e-4);
  vec2 n = vec2(-d.y, d.x) / len;
  float t = position.x;
  vec4 c = mix(cs, ce, t);
  c.xy += n * position.y * aWidth / max(uRes, vec2(1.0)) * c.w;
  gl_Position = c;
  vT = t;
  vSide = position.y;
  vCol = mix(aColA, aColB, t);
  vAlpha = aAlpha;
  vFlow = aFlow;
  vFlowAmp = aFlowAmp;
}`;

const EDGE_FS = `
varying float vT;
varying float vSide;
varying vec3 vCol;
varying float vAlpha;
varying float vFlow;
varying float vFlowAmp;
void main() {
  float across = max(0.0, 1.0 - vSide * vSide);
  across = across * across;
  float s = 0.5 + 0.5 * sin(6.28318 * (vT * 2.4 - vFlow));
  float s2 = s * s;
  float pulse = (s2 * s2) * (s2 * s2) * vFlowAmp;
  vec3 col = vCol * vAlpha * across * (0.85 + 2.2 * pulse);
  gl_FragColor = vec4(col, 1.0);
}`;

function hashString(str) {
  let h = 2166136261;
  for (let i = 0; i < str.length; i++) {
    h ^= str.charCodeAt(i);
    h = Math.imul(h, 16777619);
  }
  return h >>> 0;
}

function regionColor(region) {
  const key = String(region || "hidden").toLowerCase();
  if (REGION_BASE_COLORS[key]) return REGION_BASE_COLORS[key];
  const hue = ((hashString(key) * 137.508) % 360) / 360;
  const c = new THREE.Color().setHSL(hue, 0.78, 0.62);
  return [c.r, c.g, c.b];
}

function phaseToRGB(phase) {
  const r = 0.52 + 0.45 * Math.cos(phase);
  const g = 0.55 + 0.42 * Math.cos(phase - 2.0944);
  const b = 0.62 + 0.36 * Math.cos(phase - 4.1888);
  return [r, g, b];
}

function fibonacciPos(idx, total) {
  const n = Math.max(1, total);
  const y = 1 - ((idx + 0.5) / n) * 2;
  const rad = Math.sqrt(Math.max(0, 1 - y * y));
  const theta = idx * 2.39996323;
  return [Math.cos(theta) * rad * 1.4, y * 1.4, Math.sin(theta) * rad * 1.4];
}

export class Brain3D {
  constructor(container) {
    this.el = container;
    this.renderer = new THREE.WebGLRenderer({
      antialias: false,
      alpha: false,
      powerPreference: "high-performance",
    });
    const gl = this.renderer.getContext();
    let rendererStr = "";
    try {
      const dbg = gl.getExtension("WEBGL_debug_renderer_info");
      rendererStr = String(dbg ? gl.getParameter(dbg.UNMASKED_RENDERER_WEBGL) : gl.getParameter(gl.RENDERER) || "");
    } catch (_) {}
    this.rendererStr = rendererStr;
    this.isSoftwareGL = /swiftshader|llvmpipe|software/i.test(rendererStr);
    this.renderer.setPixelRatio(this.isSoftwareGL ? 0.3 : Math.min(window.devicePixelRatio || 1, 1.5));
    this.renderer.setClearColor(0x03050c, 1);
    this.renderer.toneMapping = THREE.ACESFilmicToneMapping;
    this.renderer.toneMappingExposure = 1.05;
    container.append(this.renderer.domElement);

    this.scene = new THREE.Scene();
    this.camera = new THREE.PerspectiveCamera(42, 1, 0.1, 160);
    this.camera.position.set(4.8, 2.4, 8.6);

    this.controls = new OrbitControls(this.camera, this.renderer.domElement);
    this.controls.target.set(0, 0.1, 0);
    this.controls.enableDamping = true;
    this.controls.dampingFactor = 0.08;
    this.controls.minDistance = 2.5;
    this.controls.maxDistance = 22.0;
    this.controls.autoRotate = false;
    this._userInteracting = false;
    this._dampingActive = false;
    this.controls.addEventListener("start", () => {
      this._userInteracting = true;
      this._dampingActive = true;
      this._needsRender = true;
    });
    this.controls.addEventListener("end", () => {
      this._userInteracting = false;
      this._dampingActive = true;
      this._needsRender = true;
    });
    this.controls.addEventListener("change", () => {
      this._needsRender = true;
    });

    this._needsRender = true;
    this._needsResizeRender = false;
    this._lastDrawMs = 0;
    this.paintCount = 0;
    this._lastPhysicsStep = null;
    this._lastPhysicsTime = null;
    this._prevCaptures = { goal: null, nutrient: null, toxin: null };
    this._rewardPulse = { r: 0.2, g: 1.0, b: 0.65, amp: 0.0 };

    if (!this.isSoftwareGL) {
      this.composer = new EffectComposer(this.renderer);
      this.composer.addPass(new RenderPass(this.scene, this.camera));
      this.bloom = new UnrealBloomPass(new THREE.Vector2(192, 128), 0.44, 0.34, 0.66);
      this.composer.addPass(this.bloom);
      this.composer.addPass(new OutputPass());
    } else {
      this.composer = null;
      this.bloom = null;
    }

    this.labelLayer = document.createElement("div");
    this.labelLayer.style.cssText = "position:absolute;inset:0;pointer-events:none;overflow:hidden";
    container.append(this.labelLayer);
    this.regionEls = new Map();

    this._initStarfield();
    this._initConstellationRing();

    this.nodeCap = 0;
    this.edgeCap = 0;
    this.nodeMesh = null;
    this.edgeMesh = null;
    this.nAttr = null;
    this.eAttr = null;

    this.simPos = new Float32Array(0);
    this.simVel = new Float32Array(0);
    this.edgeFlow = new Float32Array(0);
    this.idToIndex = new Map();
    this.frame = null;
    this.lastStep = null;
    this.lastOrganismId = null;

    this._ensureNodeCapacity(256);
    this._ensureEdgeCapacity(512);

    this.ro = new ResizeObserver(() => this.resize());
    this.ro.observe(container);
    this.resize();

    // Warm-compile all custom GLSL shaders during startup and synchronize once with readPixels
    // so SwiftShader LLVM JIT finishes before Page.navigate readyState settles.
    this.controls.update();
    this.nAttr.aCenter.setXYZ(0, 0, 0, 0);
    this.nAttr.aSize.setX(0, 0.06);
    this.nAttr.aGlow.setX(0, 0.0);
    this.nAttr.aCenter.needsUpdate = true;
    this.nAttr.aSize.needsUpdate = true;
    this.nAttr.aGlow.needsUpdate = true;
    this.nodeMesh.geometry.instanceCount = 1;
    this.eAttr.aStart.setXYZ(0, 0, 0, 0);
    this.eAttr.aEnd.setXYZ(0, 0.08, 0, 0);
    this.eAttr.aWidth.setX(0, 1.5);
    this.eAttr.aAlpha.setX(0, 0.01);
    this.eAttr.aStart.needsUpdate = true;
    this.eAttr.aEnd.needsUpdate = true;
    this.eAttr.aWidth.needsUpdate = true;
    this.eAttr.aAlpha.needsUpdate = true;
    this.edgeMesh.geometry.instanceCount = 1;
    this.renderer.render(this.scene, this.camera);
    const glCtx = this.renderer.getContext();
    glCtx.readPixels(0, 0, 1, 1, glCtx.RGBA, glCtx.UNSIGNED_BYTE, new Uint8Array(4));
    this.nodeMesh.geometry.instanceCount = 0;
    this.edgeMesh.geometry.instanceCount = 0;
    this.renderer.clear();
    this._lastDrawMs = 0;
  }

  _initStarfield() {
    const count = 360;
    const pos = new Float32Array(count * 3);
    const col = new Float32Array(count * 3);
    for (let i = 0; i < count; i++) {
      const r = 10 + ((i * 7919) % 100) * 0.28;
      const th = (i * 2.39996) % (Math.PI * 2);
      const ph = Math.acos(1 - 2 * ((i + 0.5) / count));
      pos[3 * i] = r * Math.sin(ph) * Math.cos(th);
      pos[3 * i + 1] = r * Math.cos(ph) * 0.72;
      pos[3 * i + 2] = r * Math.sin(ph) * Math.sin(th);
      const b = 0.2 + (i % 7) * 0.045;
      col[3 * i] = b * 0.75;
      col[3 * i + 1] = b * 0.92;
      col[3 * i + 2] = b * 1.35;
    }
    const geo = new THREE.BufferGeometry();
    geo.setAttribute("position", new THREE.BufferAttribute(pos, 3));
    geo.setAttribute("color", new THREE.BufferAttribute(col, 3));
    this.stars = new THREE.Points(
      geo,
      new THREE.PointsMaterial({
        size: 0.08,
        vertexColors: true,
        transparent: true,
        depthWrite: false,
        blending: THREE.AdditiveBlending,
      })
    );
    this.scene.add(this.stars);
  }

  _initConstellationRing() {
    const segs = 64;
    const pts = [];
    for (let i = 0; i < segs; i++) {
      const a = (i / segs) * Math.PI * 2;
      pts.push(Math.cos(a), 0, Math.sin(a));
    }
    const geo = new THREE.BufferGeometry();
    geo.setAttribute("position", new THREE.Float32BufferAttribute(pts, 3));
    this.ringMat = new THREE.LineBasicMaterial({
      color: 0x38e8ff,
      transparent: true,
      opacity: 0.0,
      blending: THREE.AdditiveBlending,
    });
    this.constellationRing = new THREE.LineLoop(geo, this.ringMat);
    this.constellationRing.renderOrder = 3;
    this.scene.add(this.constellationRing);
  }

  _ensureNodeCapacity(needed) {
    if (needed <= this.nodeCap) return;
    let cap = Math.max(64, this.nodeCap || 64);
    while (cap < needed) cap *= 2;
    this.nodeCap = cap;

    if (this.nodeMesh) {
      this.scene.remove(this.nodeMesh);
      this.nodeMesh.geometry.dispose();
    }

    const quad = new THREE.PlaneGeometry(2, 2);
    const ng = new THREE.InstancedBufferGeometry();
    ng.index = quad.index;
    ng.setAttribute("position", quad.getAttribute("position"));

    const mkAttr = (dim) => {
      const a = new THREE.InstancedBufferAttribute(new Float32Array(cap * dim), dim);
      a.setUsage(THREE.DynamicDrawUsage);
      return a;
    };
    this.nAttr = {
      aCenter: mkAttr(3),
      aColor: mkAttr(3),
      aRim: mkAttr(3),
      aSize: mkAttr(1),
      aGlow: mkAttr(1),
      aPhase: mkAttr(1),
      aFlash: mkAttr(1),
    };
    for (const [k, attr] of Object.entries(this.nAttr)) {
      ng.setAttribute(k, attr);
    }
    ng.instanceCount = 0;

    const mat = new THREE.ShaderMaterial({
      vertexShader: NODE_VS,
      fragmentShader: NODE_FS,
      transparent: true,
      depthWrite: false,
      blending: THREE.AdditiveBlending,
    });
    this.nodeMesh = new THREE.Mesh(ng, mat);
    this.nodeMesh.frustumCulled = false;
    this.nodeMesh.renderOrder = 2;
    this.scene.add(this.nodeMesh);

    const oldPos = this.simPos;
    const oldVel = this.simVel;
    this.simPos = new Float32Array(cap * 3);
    this.simVel = new Float32Array(cap * 3);
    if (oldPos.length > 0) {
      this.simPos.set(oldPos.subarray(0, Math.min(oldPos.length, this.simPos.length)));
      this.simVel.set(oldVel.subarray(0, Math.min(oldVel.length, this.simVel.length)));
    }
  }

  _ensureEdgeCapacity(needed) {
    if (needed <= this.edgeCap) return;
    let cap = Math.max(128, this.edgeCap || 128);
    while (cap < needed) cap *= 2;
    this.edgeCap = cap;

    if (this.edgeMesh) {
      this.scene.remove(this.edgeMesh);
      this.edgeMesh.geometry.dispose();
    }

    const eg = new THREE.InstancedBufferGeometry();
    const strip = new THREE.BufferGeometry();
    strip.setAttribute(
      "position",
      new THREE.BufferAttribute(new Float32Array([0, -1, 0, 1, -1, 0, 0, 1, 0, 1, 1, 0]), 3)
    );
    strip.setIndex([0, 1, 2, 1, 3, 2]);
    eg.index = strip.index;
    eg.setAttribute("position", strip.getAttribute("position"));

    const mkAttr = (dim) => {
      const a = new THREE.InstancedBufferAttribute(new Float32Array(cap * dim), dim);
      a.setUsage(THREE.DynamicDrawUsage);
      return a;
    };
    this.eAttr = {
      aStart: mkAttr(3),
      aEnd: mkAttr(3),
      aColA: mkAttr(3),
      aColB: mkAttr(3),
      aAlpha: mkAttr(1),
      aWidth: mkAttr(1),
      aFlow: mkAttr(1),
      aFlowAmp: mkAttr(1),
    };
    for (const [k, attr] of Object.entries(this.eAttr)) {
      eg.setAttribute(k, attr);
    }
    eg.instanceCount = 0;

    this.edgeMat = new THREE.ShaderMaterial({
      vertexShader: EDGE_VS,
      fragmentShader: EDGE_FS,
      uniforms: {
        uRes: { value: new THREE.Vector2(this.w || 640, this.h || 480) },
      },
      transparent: true,
      depthWrite: false,
      blending: THREE.AdditiveBlending,
    });
    this.edgeMesh = new THREE.Mesh(eg, this.edgeMat);
    this.edgeMesh.frustumCulled = false;
    this.edgeMesh.renderOrder = 1;
    this.scene.add(this.edgeMesh);

    const oldFlow = this.edgeFlow;
    this.edgeFlow = new Float32Array(cap);
    if (oldFlow.length > 0) {
      this.edgeFlow.set(oldFlow.subarray(0, Math.min(oldFlow.length, this.edgeFlow.length)));
    }
  }

  resize() {
    const r = this.el.getBoundingClientRect();
    const w = Math.max(24, Math.round(r.width));
    const h = Math.max(24, Math.round(r.height));
    if (this.w === w && this.h === h) return;
    this.w = w;
    this.h = h;
    this.renderer.setSize(w, h, false);
    if (this.composer) {
      this.composer.setSize(w, h);
    }
    if (this.bloom) {
      this.bloom.resolution.set(Math.max(64, Math.floor(w * 0.5)), Math.max(64, Math.floor(h * 0.5)));
    }
    this.camera.aspect = w / h;
    this.camera.updateProjectionMatrix();
    if (this.edgeMat) {
      this.edgeMat.uniforms.uRes.value.set(w, h);
    }
    this._needsRender = true;
    this._needsResizeRender = true;
    if (this.frame) {
      this.render(true);
    }
  }

  setFrame(frame) {
    const hadFrame = Boolean(this.frame);
    const prevCount = this.frame ? (this.frame.nodes || []).length : 0;
    this.frame = frame;
    if (!frame) return;
    this._needsRender = true;

    const nodes = frame.nodes || [];
    const step = Number(frame.telemetry?.step ?? 0);
    const orgId = frame.organism_id || null;
    const resetOccurred =
      (this.lastStep !== null && step < this.lastStep) ||
      nodes.length !== prevCount ||
      (this.lastOrganismId !== null && orgId !== this.lastOrganismId);
    this.lastStep = step;
    this.lastOrganismId = orgId;
    if (resetOccurred) {
      this._lastPhysicsStep = null;
      this._lastPhysicsTime = null;
      this._prevCaptures = { goal: null, nutrient: null, toxin: null };
      this._rewardPulse = { r: 0.2, g: 1.0, b: 0.65, amp: 0.0 };
      this.edgeFlow.fill(0);
    }
    const tel = frame.telemetry || {};
    const gCap = Number(tel.goal_captures ?? 0);
    const nCap = Number(tel.nutrient_captures ?? 0);
    const tHit = Number(tel.toxin_hits ?? 0);
    if (this._prevCaptures.goal !== null && !resetOccurred) {
      if (gCap > this._prevCaptures.goal) {
        this._rewardPulse = { r: 1.0, g: 0.84, b: 0.28, amp: 1.0 };
      } else if (nCap > this._prevCaptures.nutrient) {
        this._rewardPulse = { r: 0.16, g: 1.0, b: 0.64, amp: 0.92 };
      } else if (tHit > this._prevCaptures.toxin) {
        this._rewardPulse = { r: 1.0, g: 0.24, b: 0.42, amp: 1.0 };
      }
    }
    this._prevCaptures = { goal: gCap, nutrient: nCap, toxin: tHit };

    this._ensureNodeCapacity(nodes.length);
    this._ensureEdgeCapacity((frame.edges || []).length);

    this.idToIndex.clear();
    for (let k = 0; k < nodes.length; k++) {
      const nd = nodes[k];
      this.idToIndex.set(Number(nd.id ?? k), k);
      if (resetOccurred || (this.simPos[3 * k] === 0 && this.simPos[3 * k + 1] === 0 && this.simPos[3 * k + 2] === 0)) {
        const p = Array.isArray(nd.pos3d) && nd.pos3d.length >= 3 ? nd.pos3d : fibonacciPos(k, nodes.length);
        this.simPos[3 * k] = Number(p[0]);
        this.simPos[3 * k + 1] = Number(p[1]);
        this.simPos[3 * k + 2] = Number(p[2]);
        this.simVel[3 * k] = 0;
        this.simVel[3 * k + 1] = 0;
        this.simVel[3 * k + 2] = 0;
      }
    }
    if (!hadFrame || resetOccurred) {
      this.render(true);
    }
  }

  render(force = false) {
    if (this._userInteracting || this._dampingActive || this._needsRender || force) {
      const moved = this.controls.update();
      if (!this._userInteracting && !moved) {
        this._dampingActive = false;
      }
    }
    if (!force && !this._needsRender && !this._userInteracting) {
      return;
    }
    if (this.isSoftwareGL && !force && !this._needsResizeRender) {
      const nowMs = Date.now();
      if (this._lastDrawMs > 0 && nowMs - this._lastDrawMs < 50) {
        return;
      }
    }
    this._needsRender = false;
    this._needsResizeRender = false;
    this._lastDrawMs = Date.now();

    const frame = this.frame;
    if (frame && Array.isArray(frame.nodes)) {
      this._updateBuffers(frame);
    }

    if (this.isSoftwareGL || !this.composer) {
      this.renderer.render(this.scene, this.camera);
    } else {
      this.composer.render();
    }
    this.paintCount += 1;
  }

  _updateBuffers(frame) {
    const nodes = frame.nodes || [];
    const edges = frame.edges || [];
    const N = nodes.length;
    const E = edges.length;
    const tel = frame.telemetry || {};
    const step = Number(tel.step ?? 0);
    const physTime = Number(tel.t ?? 0);
    let dtPhys = 0;
    if (this._lastPhysicsStep !== null && (step !== this._lastPhysicsStep || physTime !== this._lastPhysicsTime)) {
      const rawDt = physTime - (this._lastPhysicsTime ?? physTime);
      dtPhys = rawDt > 0 ? Math.min(0.5, rawDt) : 0.05;
    }
    if (this.stars) {
      this.stars.rotation.y = physTime * 0.015;
    }
    if (dtPhys > 0 && this._rewardPulse.amp > 0.005) {
      this._rewardPulse.amp *= Math.exp(-3.0 * dtPhys);
      if (this._rewardPulse.amp < 0.005) this._rewardPulse.amp = 0.0;
    }

    const constInfo = frame.constellations || {};
    const activeSet = new Set((constInfo.node_ids || []).map((v) => Number(v)));
    const activeIntensity = Number(constInfo.intensity ?? 0);
    const activeType = String(constInfo.active_type || "none");
    const isWrongManifold =
      tel.interventions?.manifold_mode === "wrong" ||
      frame.world?.manifold_mode === "wrong";

    this._ensureNodeCapacity(N);
    this._ensureEdgeCapacity(E);

    // 1. Spring-relaxed clustering around pos3d modulated by active C4 couplings (only when physics advances)
    if (dtPhys > 0) {
      const kAnchor = 8.5;
      const damping = Math.exp(-5.8 * dtPhys);
      for (let k = 0; k < N; k++) {
        const nd = nodes[k];
        const p = Array.isArray(nd.pos3d) && nd.pos3d.length >= 3 ? nd.pos3d : fibonacciPos(k, N);
        const ix = 3 * k;
        const ax = (Number(p[0]) - this.simPos[ix]) * kAnchor;
        const ay = (Number(p[1]) - this.simPos[ix + 1]) * kAnchor;
        const az = (Number(p[2]) - this.simPos[ix + 2]) * kAnchor;
        this.simVel[ix] = (this.simVel[ix] + ax * dtPhys) * damping;
        this.simVel[ix + 1] = (this.simVel[ix + 1] + ay * dtPhys) * damping;
        this.simVel[ix + 2] = (this.simVel[ix + 2] + az * dtPhys) * damping;
      }

      for (let e = 0; e < E; e++) {
        const ed = edges[e];
        const idxA = this.idToIndex.get(Number(ed.i));
        const idxB = this.idToIndex.get(Number(ed.j));
        if (idxA === undefined || idxB === undefined) continue;
        const w = Math.min(1.5, Math.abs(Number(ed.weight ?? 0.2)));
        const dPhase = Number(nodes[idxA].phase ?? 0) - Number(nodes[idxB].phase ?? 0);
        const syncPull = 0.65 * w * Math.max(0, Math.cos(dPhase));
        const ia = 3 * idxA;
        const ib = 3 * idxB;
        const dx = this.simPos[ib] - this.simPos[ia];
        const dy = this.simPos[ib + 1] - this.simPos[ia + 1];
        const dz = this.simPos[ib + 2] - this.simPos[ia + 2];
        this.simVel[ia] += dx * syncPull * dtPhys;
        this.simVel[ia + 1] += dy * syncPull * dtPhys;
        this.simVel[ia + 2] += dz * syncPull * dtPhys;
        this.simVel[ib] -= dx * syncPull * dtPhys;
        this.simVel[ib + 1] -= dy * syncPull * dtPhys;
        this.simVel[ib + 2] -= dz * syncPull * dtPhys;
      }

      for (let k = 0; k < N; k++) {
        const ix = 3 * k;
        this.simPos[ix] += this.simVel[ix] * dtPhys;
        this.simPos[ix + 1] += this.simVel[ix + 1] * dtPhys;
        this.simPos[ix + 2] += this.simVel[ix + 2] * dtPhys;
      }
    }

    // 2. Populate node attributes + dynamic region centroids
    const regionCentroids = new Map();
    let constCx = 0;
    let constCy = 0;
    let constCz = 0;
    let constCount = 0;

    for (let k = 0; k < N; k++) {
      const nd = nodes[k];
      const nid = Number(nd.id ?? k);
      const x = this.simPos[3 * k];
      const y = this.simPos[3 * k + 1];
      const z = this.simPos[3 * k + 2];
      const phase = Number(nd.phase ?? 0);
      const amp = Math.max(0.05, Math.min(1.5, Number(nd.amp ?? 0.5)));
      const regLow = String(nd.region || "hidden").toLowerCase();
      const isPm = regLow === "pacemaker";
      const pulses = nd.pulses || {};
      const pElig = Number(pulses.elig ?? 0);
      const pWc = Number(pulses.wc ?? 0);
      const pOnset = Number(pulses.onset ?? 0);
      const pRoll = Number(pulses.rollout ?? 0);
      const inConst = Boolean(nd.in_constellation) || activeSet.has(nid);
      const rawFlash = Math.max(
        Number(nd.flash ?? 0),
        inConst ? Math.min(1.0, 0.35 + activeIntensity) : 0.0
      );

      // High-contrast activity & learning-channel coloring:
      // Quiet nodes dim to deep cool tones so active/learning nodes flare unmistakably.
      const rgb = phaseToRGB(phase);
      const rim = regionColor(nd.region);
      let colR = rgb[0];
      let colG = rgb[1];
      let colB = rgb[2];
      let glowVal = 0.10;
      let flashVal = 0.0;

      if (isPm) {
        // Subtle rhythmic sapphire heartbeat instead of a bright pink spotlight
        const beat = 0.5 + 0.5 * Math.cos(phase);
        colR = 0.12 + 0.14 * beat;
        colG = 0.24 + 0.22 * beat;
        colB = 0.52 + 0.30 * beat;
        glowVal = 0.06 + 0.16 * beat;
        flashVal = 0.0;
      } else {
        const ampContrast = Math.pow(Math.max(0, Math.min(1.0, (amp - 0.18) / 1.05)), 1.55);
        // Role-specific bright learning signal channels
        if (pElig > 0.22 && pElig >= pWc && pElig >= pOnset) {
          colR = 0.10; colG = 1.0; colB = 0.62;
        } else if (pWc > 0.22 && pWc >= pOnset) {
          colR = 0.12; colG = 0.94; colB = 1.0;
        } else if (pOnset > 0.22) {
          colR = 1.0; colG = 0.80; colB = 0.18;
        } else if (pRoll > 0.25 && regLow === "manifold") {
          colR = 1.0; colG = 0.34; colB = 0.76;
        } else {
          // Darken quiet background nodes to deep midnight indigo for dramatic contrast
          const dim = 0.22 + 0.78 * ampContrast;
          colR = rgb[0] * dim;
          colG = rgb[1] * dim;
          colB = (0.28 + 0.72 * rgb[2]) * dim;
        }
        // Blend live reward/toxin plasticity pulse onto Hidden, Motor, and Manifold learning cores
        if (this._rewardPulse.amp > 0.04 && (regLow === "hidden" || regLow === "motor" || regLow === "manifold")) {
          const rp = this._rewardPulse;
          const m = Math.min(0.85, rp.amp * (0.35 + 0.65 * Math.max(ampContrast, rawFlash)));
          colR = colR * (1 - m) + rp.r * m;
          colG = colG * (1 - m) + rp.g * m;
          colB = colB * (1 - m) + rp.b * m;
        }
        if (isWrongManifold) {
          colR = colR * 0.7 + 0.30;
          colG = colG * 0.7 + 0.09;
          colB = colB * 0.7 + 0.14;
        }
        glowVal = 0.08 + 0.88 * ampContrast + 0.45 * rawFlash;
        flashVal = Math.min(1.0, rawFlash * 0.95 + (regLow !== "sensory" ? this._rewardPulse.amp * 0.65 : 0.0));
      }

      this.nAttr.aCenter.setXYZ(k, x, y, z);
      this.nAttr.aColor.setXYZ(k, colR, colG, colB);
      const sizeScale = this.isSoftwareGL ? 0.85 : 1.0;
      this.nAttr.aRim.setXYZ(k, isPm ? 0.22 : rim[0], isPm ? 0.42 : rim[1], isPm ? 0.78 : rim[2]);
      this.nAttr.aSize.setX(
        k,
        sizeScale *
          (isPm
            ? 0.036 + 0.020 * amp
            : 0.068 + 0.075 * Math.min(1.2, amp) + 0.082 * flashVal)
      );
      this.nAttr.aGlow.setX(k, glowVal);
      this.nAttr.aPhase.setX(k, phase);
      this.nAttr.aFlash.setX(k, flashVal);

      const reg = String(nd.region || "hidden");
      let acc = regionCentroids.get(reg);
      if (!acc) {
        acc = { x: 0, y: 0, z: 0, n: 0, color: rim };
        regionCentroids.set(reg, acc);
      }
      acc.x += x;
      acc.y += y;
      acc.z += z;
      acc.n += 1;

      if (inConst) {
        constCx += x;
        constCy += y;
        constCz += z;
        constCount += 1;
      }
    }

    this.nodeMesh.geometry.instanceCount = N;
    for (const attr of Object.values(this.nAttr)) {
      attr.needsUpdate = true;
    }

    // 3. Populate C4 coupling filaments (grow, thicken, shimmer with directional torque, prune)
    for (let e = 0; e < E; e++) {
      const ed = edges[e];
      const idxA = this.idToIndex.get(Number(ed.i));
      const idxB = this.idToIndex.get(Number(ed.j));
      if (idxA === undefined || idxB === undefined) {
        this.eAttr.aAlpha.setX(e, 0);
        this.eAttr.aWidth.setX(e, 0);
        continue;
      }

      const ax = this.simPos[3 * idxA];
      const ay = this.simPos[3 * idxA + 1];
      const az = this.simPos[3 * idxA + 2];
      const bx = this.simPos[3 * idxB];
      const by = this.simPos[3 * idxB + 1];
      const bz = this.simPos[3 * idxB + 2];

      const w = Math.max(0.02, Math.abs(Number(ed.weight ?? 0.2)));
      const c4d = Number(ed.c4_delta ?? 0);
      const elig = Math.max(0, Number(ed.elig ?? 0));
      const torque = Number(ed.torque ?? 0);
      const ampAvg = 0.5 * (Number(nodes[idxA].amp ?? 0.5) + Number(nodes[idxB].amp ?? 0.5));
      const regA = String(nodes[idxA].region || "").toLowerCase();
      const regB = String(nodes[idxB].region || "").toLowerCase();
      const touchesPm = regA === "pacemaker" || regB === "pacemaker";

      let colA = regionColor(nodes[idxA].region);
      let colB = regionColor(nodes[idxB].region);
      let activityBoost = 0.0;
      if (c4d > 0.0012 || elig > 0.28) {
        // Actively strengthening / eligible learning bond -> electric emerald-cyan flare
        colA = [0.12, 1.0, 0.68];
        colB = [0.18, 0.94, 1.0];
        activityBoost = Math.min(1.0, Math.max(elig, Math.abs(c4d) * 90.0));
      } else if (c4d < -0.0012) {
        // Pruning / weakening bond -> blazing crimson-amber contrast
        colA = [1.0, 0.24, 0.42];
        colB = [1.0, 0.56, 0.18];
        activityBoost = Math.min(1.0, Math.abs(c4d) * 90.0);
      } else if (this._rewardPulse.amp > 0.12 && !touchesPm) {
        const rp = this._rewardPulse;
        const m = 0.65 * rp.amp;
        colA = [colA[0] * (1 - m) + rp.r * m, colA[1] * (1 - m) + rp.g * m, colA[2] * (1 - m) + rp.b * m];
        colB = [colB[0] * (1 - m) + rp.r * m, colB[1] * (1 - m) + rp.g * m, colB[2] * (1 - m) + rp.b * m];
        activityBoost = rp.amp * 0.7;
      }

      if (dtPhys > 0) {
        this.edgeFlow[e] = (this.edgeFlow[e] + dtPhys * torque * 2.8) % 100.0;
      }
      // Keep dormant structural edges sleek & dim so learning/eligibility pulses jump off the screen
      const baseAlpha = touchesPm ? 0.06 : 0.09 + 0.18 * Math.min(1.0, w) + 0.08 * ampAvg;
      const alpha = Math.min(0.95, baseAlpha + 0.68 * activityBoost + 0.18 * Math.min(1.0, Math.abs(torque)));
      const width =
        (this.isSoftwareGL ? 0.72 : 1.0) *
        Math.min(5.2, (touchesPm ? 0.75 : 0.95) + 1.8 * Math.min(1.2, w) + 2.2 * activityBoost);

      this.eAttr.aStart.setXYZ(e, ax, ay, az);
      this.eAttr.aEnd.setXYZ(e, bx, by, bz);
      this.eAttr.aColA.setXYZ(e, colA[0], colA[1], colA[2]);
      this.eAttr.aColB.setXYZ(e, colB[0], colB[1], colB[2]);
      this.eAttr.aAlpha.setX(e, alpha);
      this.eAttr.aWidth.setX(e, width);
      this.eAttr.aFlow.setX(e, this.edgeFlow[e]);
      this.eAttr.aFlowAmp.setX(e, Math.min(2.2, Math.abs(torque) * 2.2 + activityBoost * 1.1));
    }

    this.edgeMesh.geometry.instanceCount = E;
    for (const attr of Object.values(this.eAttr)) {
      attr.needsUpdate = true;
    }

    // 4. Constellation flash ring (driven strictly by physics time)
    if (constCount > 0 && activeIntensity > 0.03) {
      const cCol = CONSTELLATION_COLORS[activeType] || [0.22, 0.9, 1.0];
      this.ringMat.color.setRGB(cCol[0], cCol[1], cCol[2]);
      this.ringMat.opacity = Math.min(0.85, 0.22 + activeIntensity * 0.6);
      this.constellationRing.position.set(
        constCx / constCount,
        constCy / constCount,
        constCz / constCount
      );
      const s = 0.55 + 0.25 * Math.sin(physTime * 4.5) + activeIntensity * 0.45;
      this.constellationRing.scale.set(s, s, s);
      this.constellationRing.rotation.y = physTime * 0.7;
      this.constellationRing.rotation.x = 0.35 * Math.sin(physTime * 0.5);
    } else {
      this.ringMat.opacity = 0.0;
    }

    this._lastPhysicsStep = step;
    this._lastPhysicsTime = physTime;

    // 5. Dynamic projected region labels
    this._updateRegionLabels(regionCentroids);
  }

  _updateRegionLabels(regionCentroids) {
    const activeKeys = new Set(regionCentroids.keys());
    for (const [key, el] of this.regionEls.entries()) {
      if (!activeKeys.has(key)) {
        el.remove();
        this.regionEls.delete(key);
      }
    }

    const v = new THREE.Vector3();
    for (const [reg, acc] of regionCentroids.entries()) {
      let el = this.regionEls.get(reg);
      const displayReg = String(reg).toLowerCase() === "manifold" ? "MANIFOLD READOUT" : reg;
      const txt = `${displayReg} (${acc.n})`;
      if (!el) {
        el = document.createElement("div");
        el.className = "brain-region-label";
        el.textContent = txt;
        el._lastTxt = txt;
        el.style.color = `rgb(${Math.round(acc.color[0] * 255)}, ${Math.round(acc.color[1] * 255)}, ${Math.round(acc.color[2] * 255)})`;
        this.labelLayer.append(el);
        this.regionEls.set(reg, el);
      } else if (el._lastTxt !== txt) {
        el.textContent = txt;
        el._lastTxt = txt;
      }

      v.set(acc.x / acc.n, acc.y / acc.n + 0.36, acc.z / acc.n);
      v.project(this.camera);
      if (v.z > 1.0 || v.z < -1.0) {
        if (el._lastOp !== "0") {
          el.style.opacity = "0";
          el._lastOp = "0";
        }
      } else {
        const px = ((v.x * 0.5 + 0.5) * this.w).toFixed(0);
        const py = ((-v.y * 0.5 + 0.5) * this.h).toFixed(0);
        if (el._lastX !== px) {
          el.style.left = `${px}px`;
          el._lastX = px;
        }
        if (el._lastY !== py) {
          el.style.top = `${py}px`;
          el._lastY = py;
        }
        if (el._lastOp !== "0.92") {
          el.style.opacity = "0.92";
          el._lastOp = "0.92";
        }
      }
    }
  }
}
