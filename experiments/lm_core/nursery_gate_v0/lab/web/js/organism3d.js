// The organism in 3D: "the loom". Three rings on one axis: the senses P (left, amber), the 16 memory registers H
// (centre, violet, each a pair of units) and the mouth L (right, teal). Threads are the couplings C: P-H threads are
// the keys, H-L threads the answers. A node's hue is its phase (relative to the sensory mean field, so the picture is
// gauge-fixed), its size and glow its amplitude, the dot on its rim its phase; a thread's brightness is |C| times the
// activity at its ends, its pulses the torque the bond exerts (zero when the bond is satisfied), and it reddens when
// its alignment falls below the CLR survival line 4/r*. Spikes on P show the world's clamp (the cue), spikes on L the
// teaching nudge during learning windows.

import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { EffectComposer } from "three/addons/postprocessing/EffectComposer.js";
import { RenderPass } from "three/addons/postprocessing/RenderPass.js";
import { UnrealBloomPass } from "three/addons/postprocessing/UnrealBloomPass.js";
import { OutputPass } from "three/addons/postprocessing/OutputPass.js";
import { MOD, phaseRGB, clamp } from "./util.js";
import { CLR_LINE } from "./physics.js";

const lin = (c) => Math.pow(c, 2.2);
const LMOD = { P: MOD.P.map(lin), L: MOD.L.map(lin), H: MOD.H.map(lin) };
const RED = [1.0, 0.16, 0.2].map(lin);

const NODE_VS = `
attribute vec3 aCenter; attribute vec3 aColor; attribute vec3 aRim; attribute float aSize; attribute float aGlow;
attribute float aPhase; attribute float aSel; attribute float aDim;
varying vec2 vUv; varying vec3 vColor; varying vec3 vRim; varying float vGlow; varying float vPhase; varying float vSel; varying float vDim;
void main() {
  vec4 mv = modelViewMatrix * vec4(aCenter, 1.0);
  mv.xy += position.xy * aSize;
  gl_Position = projectionMatrix * mv;
  vUv = position.xy; vColor = aColor; vRim = aRim; vGlow = aGlow; vPhase = aPhase; vSel = aSel; vDim = aDim;
}`;
const NODE_FS = `
varying vec2 vUv; varying vec3 vColor; varying vec3 vRim; varying float vGlow; varying float vPhase; varying float vSel; varying float vDim;
void main() {
  float r = length(vUv);
  if (r > 1.0) discard;
  float core = exp(-r * r * 10.0) * (0.35 + 1.6 * vGlow);
  float halo = exp(-r * r * 3.2) * 0.32 * vGlow;
  float ring = smoothstep(0.05, 0.0, abs(r - 0.78)) * (0.35 + 0.5 * vSel);
  vec2 dp = vec2(cos(vPhase), sin(vPhase)) * 0.78;
  float dotp = exp(-dot(vUv - dp, vUv - dp) * 260.0) * (0.6 + 0.8 * vGlow);
  float selRing = smoothstep(0.04, 0.0, abs(r - 0.95)) * vSel;
  vec3 col = vColor * (core + halo) + vRim * ring * 0.55 + vColor * dotp * 1.2 + vec3(1.0) * selRing * 0.8;
  gl_FragColor = vec4(col * (1.0 - 0.75 * vDim), 1.0);
}`;
const EDGE_VS = `
attribute vec3 aStart; attribute vec3 aEnd; attribute vec3 aColA; attribute vec3 aColB; attribute float aAlpha;
attribute float aWidth; attribute float aFlow; attribute float aFlowAmp;
uniform vec2 uRes;
varying float vT; varying float vSide; varying vec3 vCol; varying float vAlpha; varying float vFlow; varying float vFlowAmp;
void main() {
  vec4 cs = projectionMatrix * modelViewMatrix * vec4(aStart, 1.0);
  vec4 ce = projectionMatrix * modelViewMatrix * vec4(aEnd, 1.0);
  vec2 ss = cs.xy / cs.w, se = ce.xy / ce.w;
  vec2 d = (se - ss) * uRes;
  float len = max(length(d), 1e-4);
  vec2 n = vec2(-d.y, d.x) / len;
  float t = position.x;
  vec4 c = mix(cs, ce, t);
  c.xy += n * position.y * aWidth / uRes * c.w;
  gl_Position = c;
  vT = t; vSide = position.y; vCol = mix(aColA, aColB, t); vAlpha = aAlpha; vFlow = aFlow; vFlowAmp = aFlowAmp;
}`;
const EDGE_FS = `
varying float vT; varying float vSide; varying vec3 vCol; varying float vAlpha; varying float vFlow; varying float vFlowAmp;
void main() {
  float across = exp(-vSide * vSide * 3.0);
  float pulse = pow(0.5 + 0.5 * sin(6.28318 * (vT * 2.5 - vFlow)), 10.0) * vFlowAmp;
  vec3 col = vCol * vAlpha * across * (1.0 + 2.2 * pulse);
  gl_FragColor = vec4(col, 1.0);
}`;

export class Organism3D {
  constructor(container) {
    this.el = container;
    this.renderer = new THREE.WebGLRenderer({ antialias: true, alpha: false, powerPreference: "high-performance" });
    this.renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    this.renderer.setClearColor(0x04050a, 1);
    container.append(this.renderer.domElement);
    this.scene = new THREE.Scene();
    this.camera = new THREE.PerspectiveCamera(34, 1, 0.1, 200);
    this.camera.position.set(-5.4, 2.5, 6.6);         // the senses near-left, the mouth far-right: rings seen as ellipses
    this.controls = new OrbitControls(this.camera, this.renderer.domElement);
    this.controls.enableDamping = true; this.controls.dampingFactor = 0.07;
    this.controls.minDistance = 3; this.controls.maxDistance = 18;
    this.controls.autoRotate = true; this.controls.autoRotateSpeed = 0.25;
    this.composer = new EffectComposer(this.renderer);
    this.composer.addPass(new RenderPass(this.scene, this.camera));
    this.bloom = new UnrealBloomPass(new THREE.Vector2(256, 256), 0.85, 0.45, 0.22);
    this.composer.addPass(this.bloom);
    this.composer.addPass(new OutputPass());
    this.labels = document.createElement("div");
    this.labels.style.cssText = "position:absolute;inset:0;pointer-events:none;overflow:hidden";
    container.append(this.labels);
    this.org = null;
    this.selected = -1;
    this.hover = -1;
    this.showEdges = "all";
    this.threadGain = 1.0;
    this.gauge = true;
    this.flowT = 0;
    this.edgeFlow = null;
    this._dust();
    this.ro = new ResizeObserver(() => this.resize());
    this.ro.observe(container);
    this.resize();
  }

  _dust() {
    const n = 900, pos = new Float32Array(n * 3), col = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) {
      const r = 14 + Math.random() * 40, th = Math.random() * Math.PI * 2, ph = Math.acos(2 * Math.random() - 1);
      pos[3 * i] = r * Math.sin(ph) * Math.cos(th); pos[3 * i + 1] = r * Math.cos(ph) * 0.6; pos[3 * i + 2] = r * Math.sin(ph) * Math.sin(th);
      const c = 0.05 + Math.random() * 0.12;
      col[3 * i] = c * 0.8; col[3 * i + 1] = c * 0.85; col[3 * i + 2] = c * 1.3;
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.BufferAttribute(pos, 3));
    g.setAttribute("color", new THREE.BufferAttribute(col, 3));
    this.scene.add(new THREE.Points(g, new THREE.PointsMaterial({ size: 0.06, vertexColors: true, depthWrite: false, blending: THREE.AdditiveBlending, transparent: true })));
  }

  setOrganism(org) {
    if (this.group) { this.scene.remove(this.group); this.group.traverse((o) => o.geometry && o.geometry.dispose()); }
    this.org = org;
    this.group = new THREE.Group();
    this.scene.add(this.group);
    const X = 2.45, R = 1.2, RH = 1.62;
    const pos = new Float32Array(org.N * 3);
    const ang = (j) => (j / 16) * Math.PI * 2 + Math.PI / 2;
    for (let j = 0; j < 16; j++) {
      pos.set([-X, R * Math.sin(ang(j)), R * Math.cos(ang(j))], 3 * j);
      pos.set([X, R * Math.sin(ang(j)), R * Math.cos(ang(j))], 3 * (16 + j));
    }
    org.regs.forEach((u, r) => {                 // a register's units sit side by side along the ring's tangent
      const a = ang(r) + Math.PI / 16;
      u.forEach((k, m) => {
        const off = (m - (u.length - 1) / 2) * 0.15;
        pos.set([0, RH * Math.sin(a) + off * Math.cos(a), RH * Math.cos(a) - off * Math.sin(a)], 3 * k);
      });
    });
    this.pos = pos;
    this.module = (k) => (k < 16 ? "P" : k < 32 ? "L" : "H");
    // nodes
    const N = org.N;
    const quad = new THREE.PlaneGeometry(2, 2);
    const ng = new THREE.InstancedBufferGeometry();
    ng.index = quad.index; ng.setAttribute("position", quad.getAttribute("position"));
    const ia = (n) => new THREE.InstancedBufferAttribute(new Float32Array(N * n), n);
    this.nAttr = { aCenter: new THREE.InstancedBufferAttribute(pos.slice(), 3), aColor: ia(3), aRim: ia(3), aSize: ia(1), aGlow: ia(1), aPhase: ia(1), aSel: ia(1), aDim: ia(1) };
    for (const [k, a] of Object.entries(this.nAttr)) { a.setUsage(THREE.DynamicDrawUsage); ng.setAttribute(k, a); }
    for (let k = 0; k < N; k++) this.nAttr.aRim.setXYZ(k, ...LMOD[this.module(k)]);
    ng.instanceCount = N;
    this.nodes = new THREE.Mesh(ng, new THREE.ShaderMaterial({ vertexShader: NODE_VS, fragmentShader: NODE_FS, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }));
    this.nodes.frustumCulled = false;
    this.nodes.renderOrder = 2;
    // edges: the coupling threads (H-touching pairs) + spikes for the clamp and the nudge (32 extra instances)
    const E = org.nEdges, S = 32, tot = E + S;
    const eg = new THREE.InstancedBufferGeometry();
    const strip = new THREE.BufferGeometry();
    strip.setAttribute("position", new THREE.BufferAttribute(new Float32Array([0, -1, 0, 1, -1, 0, 0, 1, 0, 1, 1, 0]), 3));
    strip.setIndex([0, 1, 2, 1, 3, 2]);
    eg.index = strip.index; eg.setAttribute("position", strip.getAttribute("position"));
    const ea = (n) => new THREE.InstancedBufferAttribute(new Float32Array(tot * n), n);
    this.eAttr = { aStart: ea(3), aEnd: ea(3), aColA: ea(3), aColB: ea(3), aAlpha: ea(1), aWidth: ea(1), aFlow: ea(1), aFlowAmp: ea(1) };
    for (const [k, a] of Object.entries(this.eAttr)) { a.setUsage(THREE.DynamicDrawUsage); eg.setAttribute(k, a); }
    for (let e = 0; e < E; e++) {
      const i = org.ei[e], j = org.ej[e];
      this.eAttr.aStart.setXYZ(e, pos[3 * i], pos[3 * i + 1], pos[3 * i + 2]);
      this.eAttr.aEnd.setXYZ(e, pos[3 * j], pos[3 * j + 1], pos[3 * j + 2]);
      this.eAttr.aColA.setXYZ(e, ...LMOD[this.module(i)]);
      this.eAttr.aColB.setXYZ(e, ...LMOD[this.module(j)]);
    }
    for (let s = 0; s < S; s++) {
      const k = s, e = E + s;
      const x = pos[3 * k], y = pos[3 * k + 1], z = pos[3 * k + 2];
      const out = s < 16 ? -1 : 1;
      const rr = Math.hypot(y, z) || 1;
      this.eAttr.aEnd.setXYZ(e, x, y, z);
      this.eAttr.aStart.setXYZ(e, x + out * 0.55, y * (1 + 0.32 / rr), z * (1 + 0.32 / rr));
    }
    eg.instanceCount = tot;
    this.edgeMat = new THREE.ShaderMaterial({ vertexShader: EDGE_VS, fragmentShader: EDGE_FS, uniforms: { uRes: { value: new THREE.Vector2(this.w || 1, this.h || 1) } }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending });
    this.edges = new THREE.Mesh(eg, this.edgeMat);
    this.edges.frustumCulled = false;
    this.edges.renderOrder = 1;
    this.edgeFlow = new Float32Array(tot);
    // ring guides
    const ringMat = new THREE.LineBasicMaterial({ color: 0x2a3354, transparent: true, opacity: 0.55 });
    for (const [x, r] of [[-X, R], [0, RH], [X, R]]) {
      const pts = [];
      for (let i = 0; i <= 96; i++) { const a = (i / 96) * Math.PI * 2; pts.push(new THREE.Vector3(x, r * Math.sin(a), r * Math.cos(a))); }
      this.group.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), ringMat));
    }
    const axis = new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(-X - 1.1, 0, 0), new THREE.Vector3(X + 1.1, 0, 0)]);
    this.group.add(new THREE.Line(axis, new THREE.LineBasicMaterial({ color: 0x1b2340, transparent: true, opacity: 0.6 })));
    this.group.add(this.edges, this.nodes);
    // labels
    this.labels.innerHTML = "";
    this.layerLabels = [["Senses · P", -X, R + 0.55, "#ffb547"], ["Memory · H", 0, RH + 0.55, "#9d82ff"], ["Mouth · L", X, R + 0.55, "#3fe0c5"]].map(([txt, x, y, c]) => {
      const d = document.createElement("div");
      d.className = "layer-label"; d.textContent = txt; d.style.color = c;
      this.labels.append(d);
      return { el: d, v: new THREE.Vector3(x, y, 0) };
    });
    this.regLabels = org.regs.map((u, r) => {
      const d = document.createElement("div");
      d.className = "reg-label"; d.textContent = r;
      this.labels.append(d);
      const a = ang(r) + Math.PI / 16;
      return { el: d, v: new THREE.Vector3(0, (RH + 0.28) * Math.sin(a), (RH + 0.28) * Math.cos(a)) };
    });
    this.screen = new Float32Array(N * 3);
  }

  resize() {
    const r = this.el.getBoundingClientRect();
    const w = Math.max(10, r.width), hh = Math.max(10, r.height);
    this.renderer.setSize(w, hh, false);
    this.renderer.domElement.style.width = `${w}px`; this.renderer.domElement.style.height = `${hh}px`;
    this.composer.setSize(w, hh);
    this.camera.aspect = w / hh;
    this.camera.updateProjectionMatrix();
    if (this.edgeMat) this.edgeMat.uniforms.uRes.value.set(w, hh);
    this.w = w; this.h = hh;
  }

  // scope: the data source; d: the derived state at the playhead
  update(scope, dt) {
    const org = this.org, d = scope.d;
    if (!org || !d) return;
    const N = org.N, A = this.nAttr;
    const ph = this.gauge ? d.rel : d.ph;
    const seg = scope.segment;
    const mu = seg && seg.mu;
    const sel = this.selected;
    for (let k = 0; k < N; k++) {
      const m = this.module(k);
      const a = d.amp[k];
      const ref = m === "H" ? 1.45 : m === "P" ? 1.9 : 1.0;
      const x = clamp(a / ref, 0, 1.3);
      const [r, g, b] = phaseRGB(ph[k]);
      const glow = m === "H" ? Math.pow(x, 1.4) : 0.12 + 0.42 * x;
      A.aColor.setXYZ(k, lin(r), lin(g), lin(b));
      A.aSize.setX(k, m === "H" ? 0.06 + 0.13 * x : 0.06 + 0.055 * x);
      A.aGlow.setX(k, glow);
      A.aPhase.setX(k, ph[k]);
      const reg = org.regOf[k];
      A.aSel.setX(k, (sel >= 0 && reg === sel) || this.hover === k ? 1 : 0);
      const q = reg >= 0 && mu ? mu[reg] : 0;
      A.aDim.setX(k, q < -1 ? 0.7 : 0);
    }
    for (const a of Object.values(A)) a.needsUpdate = true;
    // threads
    const E = org.nEdges, Ea = this.eAttr;
    this.flowT += dt;
    const cmax = org.cmax || 1;
    for (let e = 0; e < E; e++) {
      const i = org.ei[e], j = org.ej[e];
      const m = org.eMag[e] / cmax;
      const act = clamp((d.amp[i] * d.amp[j]) / 2.2, 0, 1.3);
      let alpha = Math.pow(m, 1.6) * (0.035 + 0.9 * Math.pow(act, 1.6));
      const regI = org.regOf[i], regJ = org.regOf[j];
      if (sel >= 0) alpha *= regI === sel || regJ === sel ? 2.2 : 0.18;
      if (this.showEdges === "strong" && m < 0.35) alpha = 0;
      if (this.showEdges === "none") alpha = 0;
      const c = d.align[e];
      const bad = c < CLR_LINE ? clamp((CLR_LINE - c) / 1.2, 0, 1) * act : 0;
      const ca = LMOD[this.module(i)], cb = LMOD[this.module(j)];
      Ea.aColA.setXYZ(e, ca[0] + (RED[0] - ca[0]) * bad, ca[1] + (RED[1] - ca[1]) * bad, ca[2] + (RED[2] - ca[2]) * bad);
      Ea.aColB.setXYZ(e, cb[0] + (RED[0] - cb[0]) * bad, cb[1] + (RED[1] - cb[1]) * bad, cb[2] + (RED[2] - cb[2]) * bad);
      Ea.aAlpha.setX(e, alpha * this.threadGain);
      Ea.aWidth.setX(e, 0.9 + 2.0 * Math.pow(m, 1.2) * (0.3 + act));
      const tq = d.torque[e] / cmax;
      this.edgeFlow[e] += dt * clamp(tq * 6, -3, 3);
      Ea.aFlow.setX(e, this.edgeFlow[e]);
      Ea.aFlowAmp.setX(e, clamp(Math.abs(tq) * 4, 0, 1) * (sel < 0 || regI === sel || regJ === sel ? 1 : 0.2));
    }
    // spikes: the clamp on P (the cue's phase, masked sites dark), the nudge on L during learning
    const cue = seg && seg.cue, mask = seg && seg.mask;
    const clampS = seg ? (Array.isArray(seg.clamp) ? null : seg.clamp) : 0;
    for (let s = 0; s < 32; s++) {
      const e = E + s;
      let on = 0, col = [0, 0, 0];
      if (s < 16 && cue && mask && mask[s]) {
        const strength = Array.isArray(seg.clamp) ? seg.clamp[s] : clampS;
        on = clamp(strength / 6, 0, 1.6);
        const th = cue[s] - (this.gauge ? d.psi : 0);
        col = phaseRGB(th).map(lin);
      } else if (s >= 16 && seg && seg.target && seg.nudge) {
        on = 0.9;
        col = [1, 0.83, 0.42].map(lin);
      }
      Ea.aColA.setXYZ(e, col[0] * 0.25, col[1] * 0.25, col[2] * 0.25);
      Ea.aColB.setXYZ(e, ...col);
      Ea.aAlpha.setX(e, on);
      Ea.aWidth.setX(e, 2.6);
      Ea.aFlowAmp.setX(e, on ? 0.8 : 0);
      this.edgeFlow[e] += dt * 1.2;
      Ea.aFlow.setX(e, this.edgeFlow[e]);
    }
    for (const a of Object.values(Ea)) a.needsUpdate = true;
  }

  project() {
    const v = new THREE.Vector3();
    const place = (o) => {
      v.copy(o.v).applyMatrix4(this.group.matrixWorld).project(this.camera);
      o.el.style.left = `${((v.x + 1) / 2) * this.w}px`;
      o.el.style.top = `${((1 - v.y) / 2) * this.h}px`;
      o.el.style.opacity = v.z < 1 ? 1 : 0;
    };
    this.layerLabels.forEach(place);
    this.regLabels.forEach((o, r) => { place(o); o.el.style.color = r === this.selected ? "#fff" : ""; });
    for (let k = 0; k < this.org.N; k++) {
      v.set(this.pos[3 * k], this.pos[3 * k + 1], this.pos[3 * k + 2]).project(this.camera);
      this.screen[3 * k] = ((v.x + 1) / 2) * this.w; this.screen[3 * k + 1] = ((1 - v.y) / 2) * this.h; this.screen[3 * k + 2] = v.z;
    }
  }

  pick(x, y) {
    if (!this.org) return -1;
    let best = -1, bd = 18 * 18;
    for (let k = 0; k < this.org.N; k++) {
      const dx = this.screen[3 * k] - x, dy = this.screen[3 * k + 1] - y, dd = dx * dx + dy * dy;
      if (dd < bd) { bd = dd; best = k; }
    }
    return best;
  }

  render() {
    this.controls.update();
    if (this.org) this.project();
    this.composer.render();
  }

  dispose() { this.ro.disconnect(); this.renderer.dispose(); }
}
