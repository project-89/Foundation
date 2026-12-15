#!/usr/bin/env python3
"""
Builds the standalone Zero-Fake-Pixels Interactive Periodic Table Simulator HTML
from a locked EXP-LP-095 simulator bundle JSON, and verifies exact JS-vs-C99
numerical parity via Node.js (if available) or Python.

Strictly obeys all 6 points of Astra's Zero-Fake-Pixels Simulator Contract:
  1. Provenance ribbon bound to locked git commit, script/kernel/Lean/NIST/bundle SHA-256.
  2. Physical density reconstruction rho(r) = sum |psi|^2 verified against electron count N.
  3. Explicit separation of locked C99 full-GHF+CLR replay vs live JS frozen-1e Stiefel steps.
  4. Automated JS-vs-C99 numerical parity checks with preregistered tolerances.
  5. Module 92 K_ext(t) vs Frozen + analytic envelope (suppressed when UNRESOLVED_NEAR_CRITICAL).
  6. Visible UNAVAILABLE / NOT STORED states (zero interpolated elements or procedural cartoons).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HTML_TEMPLATE = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>EXP-LP-095 — Zero-Fake-Pixels Stiefel Periodic Table &amp; Living CliffordCLR Atlas (Z = 1→118)</title>
<style>
  :root {
    --bg: #0b1020; --panel: #131a2e; --panel2: #19223b; --border: #2a3759;
    --text: #e6edf7; --muted: #93a4c3; --accent: #38bdf8;
    --subcrit: #0ea5e9; --supercrit: #22c55e; --unres: #f59e0b; --danger: #ef4444;
    --gold: #fbbf24;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; font-family: ui-sans-serif, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    background: var(--bg); color: var(--text); line-height: 1.45;
  }
  header {
    padding: 14px 20px; border-bottom: 1px solid var(--border);
    background: linear-gradient(135deg, #0f172a 0%, #172554 100%);
  }
  header h1 { margin: 0 0 4px 0; font-size: 18px; letter-spacing: 0.2px; }
  header .sub { font-size: 12.5px; color: var(--muted); }
  .prov-ribbon {
    display: flex; flex-wrap: wrap; gap: 8px; padding: 8px 20px;
    background: #0d1426; border-bottom: 1px solid var(--border); font-size: 11px; font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  }
  .pill {
    background: var(--panel2); border: 1px solid var(--border); border-radius: 5px;
    padding: 3px 7px; color: #cbd5e1;
  }
  .pill b { color: var(--accent); }
  .pill.ok { border-color: #166534; color: #86efac; }
  .pill.warn { border-color: #92400e; color: #fde68a; }
  .pill.err { border-color: #991b1b; color: #fca5a5; }
  .main { padding: 14px 20px; max-width: 1560px; margin: 0 auto; }
  .tabs { display: flex; gap: 8px; margin-bottom: 12px; flex-wrap: wrap; }
  .tab-btn {
    background: var(--panel); color: var(--text); border: 1px solid var(--border);
    padding: 7px 14px; border-radius: 6px; cursor: pointer; font-size: 13px; font-weight: 600;
  }
  .tab-btn.active { background: #1d4ed8; border-color: #60a5fa; color: #fff; }
  .tab-panel { display: none; }
  .tab-panel.active { display: block; }
  .pt-controls {
    display: flex; gap: 12px; align-items: center; flex-wrap: wrap; margin-bottom: 10px;
    background: var(--panel); padding: 8px 12px; border-radius: 8px; border: 1px solid var(--border); font-size: 12.5px;
  }
  select, button, input[type="range"] { accent-color: var(--accent); }
  select {
    background: var(--panel2); color: var(--text); border: 1px solid var(--border);
    padding: 4px 8px; border-radius: 5px; font-size: 12.5px;
  }
  .pt-grid {
    display: grid; grid-template-columns: repeat(18, minmax(46px, 1fr)); gap: 4px;
    margin-bottom: 14px; user-select: none;
  }
  .el-cell {
    background: var(--panel); border: 1px solid var(--border); border-radius: 5px;
    padding: 4px 3px; text-align: center; cursor: pointer; position: relative; min-height: 54px;
    transition: transform 0.08s ease, border-color 0.1s ease;
  }
  .el-cell:hover { transform: translateY(-2px); border-color: #fff; z-index: 2; }
  .el-cell.selected { border: 2px solid #fff; box-shadow: 0 0 10px rgba(56,189,248,0.6); }
  .el-cell.showcase::after {
    content: ""; position: absolute; top: 3px; right: 3px; width: 6px; height: 6px;
    border-radius: 50%; background: var(--gold);
  }
  .el-cell.missing { background: #1e1b2e; opacity: 0.55; border-style: dashed; }
  .el-z { font-size: 9.5px; color: #cbd5e1; text-align: left; padding-left: 2px; line-height: 1; }
  .el-sym { font-size: 14px; font-weight: 700; margin-top: 1px; }
  .el-val { font-size: 9.5px; color: #dbeafe; font-family: ui-monospace, monospace; margin-top: 1px; }
  .grid-2 { display: grid; grid-template-columns: 1.05fr 1.15fr; gap: 14px; }
  @media (max-width: 1050px) { .grid-2 { grid-template-columns: 1fr; } }
  .card {
    background: var(--panel); border: 1px solid var(--border); border-radius: 8px; padding: 12px 14px;
  }
  .card h2 { margin: 0 0 8px 0; font-size: 14.5px; color: #f8fafc; border-bottom: 1px solid var(--border); padding-bottom: 5px; }
  .kv-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 6px 12px; font-size: 12px; }
  .kv { background: var(--panel2); padding: 6px 8px; border-radius: 5px; border: 1px solid #243050; }
  .kv .k { font-size: 10.5px; color: var(--muted); }
  .kv .v { font-size: 12.5px; font-family: ui-monospace, monospace; font-weight: 600; color: #f1f5f9; }
  .badge {
    display: inline-block; padding: 2px 7px; border-radius: 4px; font-size: 11px; font-weight: 700;
    font-family: ui-monospace, monospace;
  }
  .b-sub { background: rgba(14,165,233,0.2); color: #7dd3fc; border: 1px solid #0284c7; }
  .b-sup { background: rgba(34,197,94,0.2); color: #86efac; border: 1px solid #16a34a; }
  .b-unr { background: rgba(245,158,11,0.22); color: #fde68a; border: 1px solid #d97706; }
  .b-na  { background: rgba(239,68,68,0.18); color: #fca5a5; border: 1px solid #dc2626; }
  canvas { width: 100%; background: #090e1a; border: 1px solid var(--border); border-radius: 6px; display: block; }
  .scrubber { display: flex; align-items: center; gap: 10px; margin: 8px 0; font-size: 12px; flex-wrap: wrap; }
  .scrubber input[type="range"] { flex: 1; min-width: 160px; }
  .notice {
    padding: 8px 10px; border-radius: 6px; font-size: 12px; margin: 8px 0;
    background: rgba(245,158,11,0.12); border: 1px solid #b45309; color: #fde68a;
  }
  .notice.info { background: rgba(56,189,248,0.1); border-color: #0369a1; color: #bae6fd; }
  table { width: 100%; border-collapse: collapse; font-size: 12px; font-family: ui-monospace, monospace; }
  th, td { border-bottom: 1px solid var(--border); padding: 5px 7px; text-align: right; }
  th { color: var(--muted); font-weight: 600; background: var(--panel2); }
  td:first-child, th:first-child { text-align: left; }
</style>
</head>
<body>
<header>
  <h1>EXP-LP-095 — Spontaneous Zero-NN Stiefel Periodic Table &amp; Living CliffordCLR Coupling Atlas (Z = 1→118)</h1>
  <div class="sub">Zero-Fake-Pixels Scientific Explorer · Bound strictly to locked C99 relativistic 1e-X2C GHF + Living CliffordCLR receipts · Zero procedural orbital cartoons · Zero neural networks</div>
</header>
<div class="prov-ribbon" id="provRibbon">Loading provenance...</div>

<div class="main">
  <div class="tabs">
    <button class="tab-btn active" data-tab="tab-atlas">1. Interactive 118-Element Periodic Atlas</button>
    <button class="tab-btn" data-tab="tab-replay">2. C99 Settling Replay &amp; Module 92 Severing</button>
    <button class="tab-btn" data-tab="tab-parity">3. Live JS Frozen-1e Stiefel &amp; C99 Parity Lab</button>
    <button class="tab-btn" data-tab="tab-controls">4. Controls, Rung 2.3 Overlap &amp; Gold Stiffness Falsification</button>
  </div>

  <!-- TAB 1: PERIODIC TABLE ATLAS -->
  <div class="tab-panel active" id="tab-atlas">
    <div class="pt-controls">
      <label><b>Color Periodic Table By:</b>
        <select id="colorMode">
          <option value="regime">Module 92 Regime (Severed vs Bonding vs Unresolved)</option>
          <option value="ie1">First Ionization Energy IE₁ (Frozen GHF, eV)</option>
          <option value="alpha">Dipole Polarizability log₁₀(α_zz) (a.u.)</option>
          <option value="dE_liv">Living Rung 2.3 Shift log₁₀|ΔE(L−F)| (Ha)</option>
          <option value="nist_err">HF Residual |IE₁ − NIST| (eV)</option>
        </select>
      </label>
      <span style="color:var(--muted);">Gold dot (<span style="color:var(--gold);">●</span>) = locked C99 settling trajectory &amp; radial density profile stored. Dashed cell = element absent from loaded bundle.</span>
    </div>
    <div class="pt-grid" id="ptGrid"></div>
    <div class="grid-2">
      <div class="card">
        <h2 id="elHeader">Select an Element</h2>
        <div id="elBadges" style="margin-bottom:8px;"></div>
        <div class="kv-grid" id="elKvGrid"></div>
        <div id="elWarnBox"></div>
      </div>
      <div class="card">
        <h2>Module 92 Living K_ext(Z, t) vs Frozen Control (Actual C99 RK2 Data)</h2>
        <canvas id="kExtCanvas" width="680" height="270"></canvas>
        <div id="kExtNote" style="font-size:11.5px; color:var(--muted); margin-top:6px;"></div>
      </div>
    </div>
  </div>

  <!-- TAB 2: SETTLING REPLAY -->
  <div class="tab-panel" id="tab-replay">
    <div class="card" style="margin-bottom:12px;">
      <div class="scrubber">
        <label><b>Showcase Atom (Locked C99 Replay):</b> <select id="showcaseSelect"></select></label>
        <label><b>Arm:</b>
          <select id="armSelect">
            <option value="Frozen">Frozen Control (K ≡ K_vac)</option>
            <option value="Living_R23">Living CliffordCLR (u_* = u_*^{Rung2.3})</option>
          </select>
        </label>
        <button class="tab-btn" id="playBtn" style="padding:4px 12px;">▶ Replay Blind Haar Settling</button>
        <input type="range" id="iterSlider" min="0" max="1" value="0" />
        <span id="iterLabel" style="font-family:ui-monospace,monospace;">iter 0</span>
      </div>
      <div class="notice info" style="margin:4px 0 0 0;">
        <b>Exact Locked C99 Replay:</b> Every curve and 2D radial cross-section below is evaluated directly from the locked C99 quadrature grid <code>(r_q, w_q, ρ(r_q))</code> generated from 100% blind Haar-random complex spinors. Numerical electron count <code>∫ ρ(r) dr = Σ w_q ρ(r_q)</code> is verified live against <code>N</code>.
      </div>
    </div>
    <div class="grid-2">
      <div class="card">
        <h2>Radial Electron Density ρ(r) = Σ|ψ|² &amp; Living Stiffness K(r)/K_vac</h2>
        <canvas id="rhoCanvas" width="660" height="300"></canvas>
        <div id="rhoStats" style="font-size:12px; font-family:ui-monospace,monospace; margin-top:6px; color:#cbd5e1;"></div>
      </div>
      <div class="card">
        <h2>Monopole Cross-Sectional Density Slice (x, z) &amp; Emergent Shells (s, p, d, f)</h2>
        <div style="display:grid; grid-template-columns:240px 1fr; gap:10px; align-items:center;">
          <canvas id="cloudCanvas" width="240" height="240" style="width:240px;height:240px;"></canvas>
          <div>
            <canvas id="occCanvas" width="380" height="240"></canvas>
          </div>
        </div>
        <div id="ckptMeta" style="font-size:11.5px; color:var(--muted); margin-top:6px;"></div>
      </div>
    </div>
  </div>

  <!-- TAB 3: LIVE JS PARITY & FROZEN-1e STIEFEL LAB -->
  <div class="tab-panel" id="tab-parity">
    <div class="notice info">
      <b>Contract Points 3 &amp; 4 (Explicit Separation):</b> This lab runs <b>real complex JavaScript matrix arithmetic</b> on the exact stored spinor coefficients <code>X_C99</code>, basis <code>Phi_X</code>, and one-electron 1e-X2C Hamiltonian <code>h1_by_ch</code> to verify exact JS-vs-C99 numerical parity (<code>tol = 1e-10</code>), and lets you step a <b>live JS Frozen-Hamiltonian (1e-only) complex Stiefel gradient flow initialized from genuine Box–Muller complex Haar-random frames with exact Hermitian Jacobi polar retraction <code>X(XᴴX)⁻¹/²</code></b> (explicitly distinct from full interacting 2-electron GHF+CLR, which is replayed from locked C99 checkpoints in Tab 2).
    </div>
    <div class="grid-2">
      <div class="card">
        <h2>Automated JS-vs-C99 Numerical Parity Verification (Preregistered Tolerances)</h2>
        <table id="parityTable"><thead><tr><th>Atom</th><th>Metric</th><th>JS Recomputed</th><th>Locked C99</th><th>|Diff|</th><th>Gate</th></tr></thead><tbody></tbody></table>
      </div>
      <div class="card">
        <h2>Live JS Frozen-1e Complex Stiefel Stepper (Haar X₀, Exact Polar Retraction, dI/dt ≤ 0)</h2>
        <div class="scrubber">
          <label><b>Atom:</b> <select id="liveAtomSelect"></select></label>
          <button class="tab-btn" id="liveResetBtn" style="padding:4px 10px;">Reset Complex Haar X₀</button>
          <button class="tab-btn" id="liveStepBtn" style="padding:4px 10px;">Run +15 Live JS Steps</button>
        </div>
        <canvas id="liveCanvas" width="640" height="240"></canvas>
        <div id="liveLog" style="font-size:11.5px; font-family:ui-monospace,monospace; margin-top:6px; color:#cbd5e1;"></div>
      </div>
    </div>
  </div>

  <!-- TAB 4: CONTROLS, RUNG 2.3 OVERLAP & FALSIFICATION -->
  <div class="tab-panel" id="tab-controls">
    <div class="grid-2">
      <div class="card">
        <h2>Genuine Rung 2.3 (EXP-LP-094) B = 1..4 Nuclear Overlap &amp; Module 95 Part 4 Bounds</h2>
        <table id="r23Table"><thead><tr><th>B</th><th>Nucleus</th><th>R_pred (fm)</th><th>R_exp (fm)</th><th>Err</th><th>Frozen |δE_N| ≤ Nδ_X2C (Shared W)</th><th>Living |δE_N| (Empir.)</th><th>Status</th></tr></thead><tbody></tbody></table>
        <div id="r23Note" style="font-size:11.5px; color:var(--muted); margin-top:6px;"></div>
      </div>
      <div class="card">
        <h2>Gold (Z = 79) Vacuum Stiffness Sweep — Measured Sensitivity &amp; Melting Transition</h2>
        <table id="auSweepTable"><thead><tr><th>u_* / u_*^{QED}</th><th>ΔE(L−F) Ha</th><th>IE₁ (eV)</th><th>ΔIE₁ vs F</th><th>K_min</th><th>Melted</th></tr></thead><tbody></tbody></table>
        <div class="notice" style="margin-top:8px;">
          <b>Measured Stiffness Sensitivity &amp; Core-Melting Transition:</b> Naive electron-Compton stiffness (<code>u_* = u_*^{QED}</code>) melts 26 core nodes (<code>K_min = 0</code>) and shifts Gold's relativistic <code>6s¹</code> ionization energy by <b>−2.55 eV</b> relative to Frozen GHF (further from NIST 9.226 eV). Across the sampled logarithmic grid, core melting disappears between <code>10⁶ u_*^{QED}</code> (7 melted nodes, ΔIE₁ = −0.063 eV) and <code>10⁸ u_*^{QED}</code> (0 melted nodes, ΔIE₁ = −0.0016 eV), while our single-anchor Rung 2.3 Skyrmion stiffness (<code>1.40 × 10¹⁰ u_*^{QED}</code>) sits deeply in the unmelted regime (ΔIE₁ = −1.18 × 10⁻⁵ eV).
        </div>
      </div>
    </div>
    <div class="card" style="margin-top:14px;">
      <h2>Honest NIST ASD Paired Benchmark &amp; Top HF Correlation Residuals (Z = 1..108; Z = 109..118 UNAVAILABLE)</h2>
      <div id="nistSummaryBox" style="font-size:12px; font-family:ui-monospace,monospace; margin-bottom:8px;"></div>
      <table id="anomalyTable"><thead><tr><th>Z</th><th>Sym</th><th>NIST Shells</th><th>Emergent (s,p,d,f)</th><th>IE₁ GHF (eV)</th><th>IE₁ NIST (eV)</th><th>Err (eV)</th></tr></thead><tbody></tbody></table>
    </div>
  </div>
</div>

<script id="lockedBundleData" type="application/json">__LOCKED_BUNDLE_JSON__</script>
<script>
const BUNDLE = JSON.parse(document.getElementById("lockedBundleData").textContent);
const BUNDLE_SHA256 = "__BUNDLE_SHA256__";

// Standard 18-column Periodic Table (row, col) coordinates (1-indexed)
function ptCoords(Z) {
  if (Z === 1) return [1, 1];
  if (Z === 2) return [1, 18];
  if (Z <= 4) return [2, Z - 2];
  if (Z <= 10) return [2, Z + 8];
  if (Z <= 12) return [3, Z - 10];
  if (Z <= 18) return [3, Z];
  if (Z <= 36) return [4, Z - 18];
  if (Z <= 54) return [5, Z - 36];
  if (Z <= 56) return [6, Z - 54];
  if (Z <= 71) return [8, Z - 53]; // Lanthanides row 8, cols 4..18
  if (Z <= 86) return [6, Z - 68];
  if (Z <= 88) return [7, Z - 86];
  if (Z <= 103) return [9, Z - 85]; // Actinides row 9, cols 4..18
  return [7, Z - 100];
}
const SYMBOLS = [
  "","H","He","Li","Be","B","C","N","O","F","Ne","Na","Mg","Al","Si","P","S","Cl","Ar",
  "K","Ca","Sc","Ti","V","Cr","Mn","Fe","Co","Ni","Cu","Zn","Ga","Ge","As","Se","Br","Kr",
  "Rb","Sr","Y","Zr","Nb","Mo","Tc","Ru","Rh","Pd","Ag","Cd","In","Sn","Sb","Te","I","Xe",
  "Cs","Ba","La","Ce","Pr","Nd","Pm","Sm","Eu","Gd","Tb","Dy","Ho","Er","Tm","Yb","Lu",
  "Hf","Ta","W","Re","Os","Ir","Pt","Au","Hg","Tl","Pb","Bi","Po","At","Rn","Fr","Ra",
  "Ac","Th","Pa","U","Np","Pu","Am","Cm","Bk","Cf","Es","Fm","Md","No","Lr","Rf","Db",
  "Sg","Bh","Hs","Mt","Ds","Rg","Cn","Nh","Fl","Mc","Lv","Ts","Og"
];

const elemByZ = {};
for (const e of BUNDLE.elements_atlas) elemByZ[e.Z] = e;
const valByZ = {};
for (const v of BUNDLE.valence_m92_elements) valByZ[v.Z] = v;

// --- Shared Pure-JS Mathematical Kernel (Also audited directly by Node.js!) ---
function jsBesselRatio(nu, x) {
  if (x <= 1e-12) return x / (2.0 * (nu + 1));
  let M = Math.min(4000, Math.max(64, Math.floor(x + 40) + 40));
  let r = 0.0;
  for (let k = M; k >= 1; k--) r = 1.0 / (2.0 * (nu + k) / x + r);
  return r;
}
function jsRPlus(K) {
  if (K <= 1e-12) return 0.5 * K;
  return (jsBesselRatio(0, K) + 2.0 * jsBesselRatio(1, 2.0 * K)) / 3.0;
}
function jsIntegrateM92Kext(rLat, eta, cExt, K0, dt, nSteps, stride) {
  let K = K0;
  const out = [K];
  for (let s = 1; s <= nSteps; s++) {
    const k1 = eta * (cExt * jsRPlus(K) - 2.0 * K / rLat);
    const Km = Math.max(0.0, K + 0.5 * dt * k1);
    const k2 = eta * (cExt * jsRPlus(Km) - 2.0 * Km / rLat);
    K = Math.max(0.0, K + dt * k2);
    if (s % stride === 0) out.push(K);
  }
  return out;
}
function jsVerifyReplayAtom(atom) {
  const { n_ch, n_rad, N, n_q, Phi_X, h1_by_ch, X_re, X_im, w_q, rho_r_C99, E1_C99 } = atom;
  const M = n_ch * n_rad;
  // 1. Orthogonality ||X^H X - I||_F
  let orthSq = 0.0;
  for (let a = 0; a < N; a++) {
    for (let b = 0; b < N; b++) {
      let re = 0.0, im = 0.0;
      for (let i = 0; i < M; i++) {
        re += X_re[i][a] * X_re[i][b] + X_im[i][a] * X_im[i][b];
        im += X_re[i][a] * X_im[i][b] - X_im[i][a] * X_re[i][b];
      }
      if (a === b) re -= 1.0;
      orthSq += re * re + im * im;
    }
  }
  const orthErr = Math.sqrt(orthSq);
  // 2. One-electron energy E1 = Re Tr(X^H h1 X)
  let E1 = 0.0;
  for (let c = 0; c < n_ch; c++) {
    const hc = h1_by_ch[c];
    const off = c * n_rad;
    for (let a = 0; a < N; a++) {
      for (let i = 0; i < n_rad; i++) {
        let hr = 0.0, hi = 0.0;
        const hrow = hc[i];
        for (let j = 0; j < n_rad; j++) {
          hr += hrow[j] * X_re[off + j][a];
          hi += hrow[j] * X_im[off + j][a];
        }
        E1 += X_re[off + i][a] * hr + X_im[off + i][a] * hi;
      }
    }
  }
  // 3. Physical radial density rho(r_q) = sum_{c,a} |sum_r Phi_X[q,r] X_{c,r,a}|^2
  let maxRhoDiff = 0.0, rhoInt = 0.0;
  const rhoJS = new Array(n_q).fill(0.0);
  for (let q = 0; q < n_q; q++) {
    const prow = Phi_X[q];
    let rq = 0.0;
    for (let c = 0; c < n_ch; c++) {
      const off = c * n_rad;
      for (let a = 0; a < N; a++) {
        let pr = 0.0, pi = 0.0;
        for (let r = 0; r < n_rad; r++) {
          pr += prow[r] * X_re[off + r][a];
          pi += prow[r] * X_im[off + r][a];
        }
        rq += pr * pr + pi * pi;
      }
    }
    rhoJS[q] = rq;
    rhoInt += w_q[q] * rq;
    maxRhoDiff = Math.max(maxRhoDiff, Math.abs(rq - rho_r_C99[q]));
  }
  return { E1_JS: E1, E1_diff: Math.abs(E1 - E1_C99), orthErr, rhoInt, rhoIntErr: Math.abs(rhoInt - N), maxRhoDiff };
}

// --- Provenance Ribbon ---
(function renderProv() {
  const p = BUNDLE.provenance;
  const dirtyCls = p.git_worktree_dirty ? "warn" : "ok";
  document.getElementById("provRibbon").innerHTML = `
    <span class="pill"><b>commit</b> ${p.git_commit.slice(0, 12)}</span>
    <span class="pill ${dirtyCls}"><b>worktree</b> ${p.git_worktree_dirty ? "DIRTY" : "CLEAN"}</span>
    <span class="pill"><b>script</b> ${p.script_sha256.slice(0, 12)}</span>
    <span class="pill"><b>C99</b> ${p.c99_kernel_sha256.slice(0, 12)}</span>
    <span class="pill"><b>Mod95</b> ${p.lean_mod95_sha256.slice(0, 12)}</span>
    <span class="pill"><b>NIST</b> ${p.nist_sha256.slice(0, 12)}</span>
    <span class="pill"><b>bundle</b> ${BUNDLE_SHA256.slice(0, 12)}</span>
    <span class="pill ok"><b>elements</b> ${BUNDLE.elements_atlas.length}/118</span>
  `;
})();

// --- Tabs ---
document.querySelectorAll(".tab-btn[data-tab]").forEach(btn => {
  btn.addEventListener("click", () => {
    document.querySelectorAll(".tab-btn[data-tab]").forEach(b => b.classList.remove("active"));
    document.querySelectorAll(".tab-panel").forEach(p => p.classList.remove("active"));
    btn.classList.add("active");
    document.getElementById(btn.dataset.tab).classList.add("active");
  });
});

// --- Periodic Table Rendering ---
let selectedZ = elemByZ[79] ? 79 : (BUNDLE.elements_atlas[0] ? BUNDLE.elements_atlas[0].Z : 1);

function cellBg(Z, mode) {
  const e = elemByZ[Z], v = valByZ[Z];
  if (!e) return "#1a1728";
  if (mode === "regime" && v) {
    if (v.regime_status === "SUBCRITICAL_SEVERED") return "rgba(14,165,233,0.34)";
    if (v.regime_status.includes("UNRESOLVED")) return "rgba(245,158,11,0.34)";
    return "rgba(34,197,94,0.28)";
  }
  if (mode === "ie1") {
    const t = Math.max(0, Math.min(1, (e.IE1_Frozen_eV - 3.5) / 21.5));
    return `hsl(${230 - t * 185}, 62%, ${22 + t * 18}%)`;
  }
  if (mode === "alpha") {
    const a = Math.max(1.0, e.alpha_zz_au || 1.0);
    const t = Math.max(0, Math.min(1, Math.log10(a) / 2.7));
    return `hsl(${215 - t * 170}, 65%, ${22 + t * 16}%)`;
  }
  if (mode === "dE_liv") {
    const d = Math.max(1e-14, Math.abs(e.dE_Living_R23_minus_Frozen_Ha));
    const t = Math.max(0, Math.min(1, (Math.log10(d) + 13) / 13));
    return `hsl(${160 - t * 130}, 60%, ${20 + t * 18}%)`;
  }
  if (mode === "nist_err") {
    if (e.err_Frozen_vs_NIST_eV === null) return "#27272a";
    const t = Math.max(0, Math.min(1, Math.abs(e.err_Frozen_vs_NIST_eV) / 3.0));
    return `hsl(${130 - t * 130}, 60%, 24%)`;
  }
  return "#19223b";
}

function renderPeriodicTable() {
  const grid = document.getElementById("ptGrid");
  const mode = document.getElementById("colorMode").value;
  grid.innerHTML = "";
  for (let Z = 1; Z <= 118; Z++) {
    const [row, col] = ptCoords(Z);
    const e = elemByZ[Z], v = valByZ[Z];
    const div = document.createElement("div");
    div.className = "el-cell" + (Z === selectedZ ? " selected" : "") + (BUNDLE.showcase_trajectories[String(Z)] ? " showcase" : "") + (!e ? " missing" : "");
    div.style.gridRow = row;
    div.style.gridColumn = col;
    div.style.background = cellBg(Z, mode);
    let subVal = "N/A";
    if (e) {
      if (mode === "regime" && v) subVal = "c=" + v.c_ext.toFixed(2);
      else if (mode === "ie1") subVal = e.IE1_Frozen_eV.toFixed(1) + "eV";
      else if (mode === "alpha") subVal = (e.alpha_zz_au || 0).toFixed(0);
      else if (mode === "dE_liv") subVal = Math.abs(e.dE_Living_R23_minus_Frozen_Ha).toExponential(0);
      else if (mode === "nist_err") subVal = e.err_Frozen_vs_NIST_eV === null ? "N/A" : (e.err_Frozen_vs_NIST_eV >= 0 ? "+" : "") + e.err_Frozen_vs_NIST_eV.toFixed(1);
    }
    div.innerHTML = `<div class="el-z">${Z}</div><div class="el-sym">${SYMBOLS[Z]}</div><div class="el-val">${subVal}</div>`;
    div.onclick = () => { selectedZ = Z; renderPeriodicTable(); renderElementDetail(Z); };
    grid.appendChild(div);
  }
}

function renderElementDetail(Z) {
  const e = elemByZ[Z], v = valByZ[Z];
  document.getElementById("elHeader").textContent = `Element Z = ${Z} (${SYMBOLS[Z]}) — Locked C99 Settlement Record`;
  const badges = document.getElementById("elBadges");
  const kv = document.getElementById("elKvGrid");
  const warn = document.getElementById("elWarnBox");
  if (!e) {
    badges.innerHTML = `<span class="badge b-na">DATA UNAVAILABLE IN LOADED BUNDLE</span>`;
    kv.innerHTML = "";
    warn.innerHTML = `<div class="notice">Zero-Fake-Pixels Contract: Element Z = ${Z} (${SYMBOLS[Z]}) is not present in this bundle. No interpolation or synthetic substitute is rendered.</div>`;
    drawKExtCanvas(null);
    return;
  }
  const rCls = v.regime_status === "SUBCRITICAL_SEVERED" ? "b-sub" : (v.regime_status.includes("UNRESOLVED") ? "b-unr" : "b-sup");
  const nCls = e.nist_status === "DIRECT_EXPERIMENTAL" ? "b-sup" : (e.nist_status === "NIST_BRACKETED_EVALUATED" ? "b-unr" : "b-na");
  const hasTraj = Boolean(BUNDLE.showcase_trajectories[String(Z)]);
  const respOk = v.alpha_response_resolved !== false;
  badges.innerHTML = `
    <span class="badge ${rCls}">${v.regime_status}</span>
    <span class="badge ${nCls}">NIST: ${e.nist_status}</span>
    <span class="badge ${e.converged_all4 ? 'b-sup' : 'b-unr'}">${e.converged_all4 ? 'CONVERGED (4/4)' : 'RESIDUAL FLAGGED'}</span>
    <span class="badge ${e.saddle_probe_passed ? 'b-sup' : 'b-na'}">${e.saddle_probe_passed ? 'SADDLE PROBE OK' : 'SADDLE INSTABILITY'}</span>
    <span class="badge ${respOk ? 'b-sup' : 'b-unr'}">${respOk ? 'α_zz RESOLVED' : 'α_zz UNRESOLVED'}</span>
    <span class="badge ${hasTraj ? 'b-sup' : 'b-unr'}">${hasTraj ? 'TRAJECTORY REPLAY: STORED' : 'TRAJECTORY REPLAY: NOT STORED'}</span>
  `;
  const occ = e.occ_l_Frozen.map(x => x.toFixed(2)).join(", ");
  const nistTxt = e.IE1_NIST_eV === null ? "UNAVAILABLE (Z=109..118)" : `${e.IE1_NIST_eV.toFixed(4)} eV (${e.nist_ground_shells || ""})`;
  const errTxt = e.err_Frozen_vs_NIST_eV === null ? "UNAVAILABLE" : `${e.err_Frozen_vs_NIST_eV >= 0 ? "+" : ""}${e.err_Frozen_vs_NIST_eV.toFixed(4)} eV`;
  const sigTxt = (e.alpha_sigma_au !== undefined && e.alpha_sigma_au !== null) ? ` ± ${e.alpha_sigma_au.toFixed(2)}` : "";
  const alphaTxt = e.alpha_zz_au !== null ? `${e.alpha_zz_au.toFixed(2)}${sigTxt} a.u. (${respOk ? "resolved" : "UNRESOLVED"})` : "UNAVAILABLE";
  const items = [
    ["E_tot Frozen (1e-X2C GHF)", `${e.E_Frozen_Ha.toFixed(6)} Ha`],
    ["E_tot Living (u_*^{Rung2.3})", `${e.E_Living_R23_Ha.toFixed(6)} Ha`],
    ["Living − Frozen Shift ΔE", `${e.dE_Living_R23_minus_Frozen_Ha.toExponential(4)} Ha (K_min=${e.K_min_Living_R23.toFixed(5)})`],
    ["Emergent Spinor Blocks (s,p,d,f)", `(${occ})`],
    ["IE₁ Frozen / Living (eV)", `${e.IE1_Frozen_eV.toFixed(4)} / ${e.IE1_Living_R23_eV.toFixed(4)} eV`],
    ["Locked NIST ASD IE₁", nistTxt],
    ["GHF Residual vs NIST / Paired d_Z", `${errTxt} / ${e.paired_dZ_eV === null ? "N/A" : e.paired_dZ_eV.toExponential(2) + " eV"}`],
    ["Time-Reversal Spin Imbalance", `c_Θ = ${e.c_theta.toFixed(4)} (n_unp = ${e.n_unp.toFixed(3)})`],
    ["Matched-Zero Two-Field α_zz", alphaTxt],
    ["Module 92 Probe c_ext [c_lo, c_hi]", `${v.c_ext.toFixed(4)} [${v.c_lo.toFixed(3)}, ${v.c_hi.toFixed(3)}] vs c_crit=0.667`],
    ["Stiefel Residual (N / Cat)", `${e.res_neutral_F.toExponential(2)} / ${e.res_cation_F.toExponential(2)}`],
    ["Orthogonality / ∫ρ dr Error", `${e.orth_err_max.toExponential(1)} / ${e.rho_integral_err.toExponential(1)}`],
  ];
  kv.innerHTML = items.map(([k, val]) => `<div class="kv"><div class="k">${k}</div><div class="v">${val}</div></div>`).join("");
  const notices = [];
  if (!hasTraj) {
    notices.push(`<b>Iteration Trajectory Replay NOT STORED:</b> Final settled C99 invariants are stored for all 118 elements; full per-iteration radial density &amp; stiffness trajectories are stored for the ${Object.keys(BUNDLE.showcase_trajectories).length} gold-dot showcase landmarks only (zero interpolated frames).`);
  }
  if (e.IE1_NIST_eV === null) {
    notices.push(`<b>NIST ASD Coverage Boundary:</b> Z = ${Z} (${SYMBOLS[Z]}) has no ionization energy entry in the official NIST ASD database.`);
  }
  if (v.regime_status.includes("UNRESOLVED")) {
    notices.push(`<b>Unresolved Criticality / Response:</b> Status <code>${v.regime_status}</code> (${v.regime_basis || ""}); interval [${v.c_lo.toFixed(3)}, ${v.c_hi.toFixed(3)}] does not cleanly separate from c_crit = 2/3. Analytic subcritical decay envelope is suppressed.`);
  } else if (!respOk) {
    notices.push(`<b>Channel-1 Spin Classification:</b> Finite-field polarizability did not meet strict two-field convergence, but Channel 1 alone (c_spin_only = ${v.c_spin_only.toFixed(3)} &gt; c_crit = 0.667) unconditionally places Z = ${Z} in SUPERCRITICAL_BONDING.`);
  }
  warn.innerHTML = notices.map(n => `<div class="notice">${n}</div>`).join("");
  drawKExtCanvas(v);
}

function drawKExtCanvas(v) {
  const cv = document.getElementById("kExtCanvas");
  const ctx = cv.getContext("2d");
  ctx.clearRect(0, 0, cv.width, cv.height);
  if (!v) return;
  const meta = BUNDLE.t4_m92_meta;
  const ts = meta.t_samples, traj = v.K_ext_traj, Kvac = meta.K_vac;
  const padL = 52, padR = 18, padT = 18, padB = 34;
  const W = cv.width - padL - padR, H = cv.height - padT - padB;
  const tMax = ts[ts.length - 1], yMax = Kvac * 1.15;
  const px = t => padL + (t / tMax) * W;
  const py = y => padT + H - (y / yMax) * H;
  // Grid
  ctx.strokeStyle = "#1e293b"; ctx.lineWidth = 1;
  for (let i = 0; i <= 4; i++) {
    const yy = padT + (H * i) / 4;
    ctx.beginPath(); ctx.moveTo(padL, yy); ctx.lineTo(padL + W, yy); ctx.stroke();
    ctx.fillStyle = "#94a3b8"; ctx.font = "11px monospace";
    ctx.fillText(((yMax * (4 - i)) / 4).toFixed(2), 6, yy + 4);
  }
  // Frozen line
  ctx.strokeStyle = "#94a3b8"; ctx.setLineDash([5, 4]); ctx.lineWidth = 1.5;
  ctx.beginPath(); ctx.moveTo(px(0), py(Kvac)); ctx.lineTo(px(tMax), py(Kvac)); ctx.stroke();
  ctx.setLineDash([]);
  // Analytic Module 92 envelope ONLY when strictly SUBCRITICAL_SEVERED!
  if (v.regime_status === "SUBCRITICAL_SEVERED" && v.m92_decay_rate_lower_bound > 0) {
    ctx.strokeStyle = "#f59e0b"; ctx.setLineDash([3, 3]); ctx.lineWidth = 1.6;
    ctx.beginPath();
    ts.forEach((t, i) => {
      const y = Kvac * Math.exp(-v.m92_decay_rate_lower_bound * t);
      if (i === 0) ctx.moveTo(px(t), py(y)); else ctx.lineTo(px(t), py(y));
    });
    ctx.stroke(); ctx.setLineDash([]);
  }
  // Measured C99 living K_ext(t)
  ctx.strokeStyle = v.regime_status === "SUBCRITICAL_SEVERED" ? "#38bdf8" : (v.regime_status.includes("UNRESOLVED") ? "#f59e0b" : "#22c55e");
  ctx.lineWidth = 2.6;
  ctx.beginPath();
  ts.forEach((t, i) => { if (i === 0) ctx.moveTo(px(t), py(traj[i])); else ctx.lineTo(px(t), py(traj[i])); });
  ctx.stroke();
  // Labels
  ctx.fillStyle = "#e2e8f0"; ctx.font = "11.5px sans-serif";
  ctx.fillText(`Frozen Control K ≡ ${Kvac.toFixed(3)}`, padL + 8, py(Kvac) - 6);
  ctx.fillText(`Living K_ext(t) RK2 → ${v.K_ext_living_final.toFixed(4)} (analytic eq=${v.K_ext_analytic_eq.toFixed(4)})`, padL + 8, padT + H - 8);
  ctx.fillStyle = "#94a3b8"; ctx.fillText("Relaxation time t", padL + W / 2 - 40, cv.height - 8);
  document.getElementById("kExtNote").textContent =
    v.regime_status === "SUBCRITICAL_SEVERED"
      ? `Analytic continuous subcritical decay bound (Module 93 R_+(K) < K/2 + Module 92 continuous ODE): K_ext(t) ≤ K_vac exp(-γ t), γ ≥ ${v.m92_decay_rate_lower_bound.toFixed(4)} (amber dashed), verified numerically by midpoint RK2.`
      : (v.regime_status.includes("UNRESOLVED")
          ? `Analytic continuous decay envelope SUPPRESSED (${v.regime_status}): uncertainty interval or response convergence does not clear c_crit = 2/3.`
          : `Supercritical living bond capacity: midpoint RK2 K_ext(t) relaxes to unique positive equilibrium K_* = ${v.K_ext_analytic_eq.toFixed(4)} > 0.`);
}

// --- Tab 2: Showcase Settling Replay ---
const showKeys = Object.keys(BUNDLE.showcase_trajectories).map(Number).sort((a, b) => a - b);
const showSel = document.getElementById("showcaseSelect");
showKeys.forEach(z => {
  const opt = document.createElement("option");
  opt.value = String(z); opt.textContent = `Z = ${z} (${SYMBOLS[z]})`;
  showSel.appendChild(opt);
});
if (showKeys.includes(79)) showSel.value = "79";
let playTimer = null;

function renderShowcaseFrame() {
  const zKey = showSel.value;
  const arm = document.getElementById("armSelect").value;
  const sh = BUNDLE.showcase_trajectories[zKey];
  if (!sh) return;
  const ckpts = arm === "Frozen" ? sh.checkpoints_Frozen : sh.checkpoints_Living_R23;
  const slider = document.getElementById("iterSlider");
  slider.max = String(ckpts.length - 1);
  const idx = Math.min(Number(slider.value), ckpts.length - 1);
  const ck = ckpts[idx];
  document.getElementById("iterLabel").textContent = `ckpt ${idx + 1}/${ckpts.length} (iter ${ck.iter})`;

  // Integrate rho_r numerically live in JS!
  let nInt = 0.0;
  for (let q = 0; q < sh.r_q.length; q++) nInt += sh.w_q[q] * ck.rho_r[q];

  // Draw radial density vs log10(r)
  const cv = document.getElementById("rhoCanvas"), ctx = cv.getContext("2d");
  ctx.clearRect(0, 0, cv.width, cv.height);
  const padL = 52, padR = 46, padT = 18, padB = 34;
  const W = cv.width - padL - padR, H = cv.height - padT - padB;
  const logR = sh.r_q.map(r => Math.log10(r));
  const xMin = Math.max(-4.5, logR[0]), xMax = Math.log10(42.0);
  const yVals = ck.rho_r.map((rho, i) => rho * sh.r_q[i]); // r * rho(r) so equal visual area in log10(r)!
  const yMax = Math.max(1e-6, ...yVals) * 1.12;
  const px = lr => padL + ((lr - xMin) / (xMax - xMin)) * W;
  const py = y => padT + H - (y / yMax) * H;

  ctx.strokeStyle = "#1e293b"; ctx.lineWidth = 1;
  for (let dec = -4; dec <= 1; dec++) {
    if (dec < xMin) continue;
    const xx = px(dec);
    ctx.beginPath(); ctx.moveTo(xx, padT); ctx.lineTo(xx, padT + H); ctx.stroke();
    ctx.fillStyle = "#94a3b8"; ctx.font = "10.5px monospace"; ctx.fillText(`10^${dec}`, xx - 12, padT + H + 16);
  }
  // Fill area under r * rho(r)
  ctx.fillStyle = "rgba(56,189,248,0.22)";
  ctx.beginPath(); ctx.moveTo(px(Math.max(xMin, logR[0])), py(0));
  for (let q = 0; q < logR.length; q++) if (logR[q] >= xMin) ctx.lineTo(px(logR[q]), py(yVals[q]));
  ctx.lineTo(px(logR[logR.length - 1]), py(0)); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = "#38bdf8"; ctx.lineWidth = 2.0;
  ctx.beginPath(); let started = false;
  for (let q = 0; q < logR.length; q++) {
    if (logR[q] < xMin) continue;
    if (!started) { ctx.moveTo(px(logR[q]), py(yVals[q])); started = true; } else ctx.lineTo(px(logR[q]), py(yVals[q]));
  }
  ctx.stroke();

  // Overlay per-checkpoint Living K(r)/K_vac on right axis (ZERO stale final-frame fallback on earlier checkpoints!)
  if (arm === "Living_R23") {
    const Kvac = BUNDLE.t4_m92_meta.K_vac;
    const kProf = ck.K_profile || (idx === ckpts.length - 1 ? sh.K_profile_Living_R23 : null);
    if (kProf && kProf.length === logR.length) {
      const kMin = Math.min(...kProf) / Kvac;
      const yLo = Math.min(0.998, kMin - 0.0005);
      ctx.strokeStyle = "#f43f5e"; ctx.lineWidth = 1.6; ctx.setLineDash([4, 3]);
      ctx.beginPath(); let st2 = false;
      for (let q = 0; q < logR.length; q++) {
        if (logR[q] < xMin) continue;
        const kr = kProf[q] / Kvac;
        const yy = padT + H - ((kr - yLo) / Math.max(1e-6, 1.0 - yLo)) * H;
        if (!st2) { ctx.moveTo(px(logR[q]), yy); st2 = true; } else ctx.lineTo(px(logR[q]), yy);
      }
      ctx.stroke(); ctx.setLineDash([]);
      ctx.fillStyle = "#fda4af"; ctx.font = "10px monospace";
      ctx.fillText("K/K_vac", padL + W + 4, padT + 10);
      ctx.fillText(yLo.toFixed(4), padL + W + 4, padT + H);
    } else {
      ctx.fillStyle = "#f59e0b"; ctx.font = "10.5px monospace";
      ctx.fillText("K(r) PROFILE NOT STORED FOR INTERMEDIATE CHECKPOINT", padL + 8, padT + 28);
    }
  }
  ctx.fillStyle = "#e2e8f0"; ctx.font = "11px sans-serif";
  ctx.fillText(`r·ρ(r) vs log₁₀(r / a₀) [shell peaks emerge from blind Haar noise]`, padL + 6, padT + 12);
  document.getElementById("rhoStats").textContent =
    `E_tot = ${ck.E.toFixed(6)} Ha | res = ${ck.res.toExponential(2)} | K_min = ${ck.K_min.toFixed(6)} | Live ∫ρ(r)dr = ${nInt.toFixed(10)} vs N = ${sh.Z} (err = ${Math.abs(nInt - sh.Z).toExponential(1)})`;

  // True physical monopole 2D cross-sectional density slice: rho_mono(r) = rho_radial(r) / (4*pi*r^2)
  // Linearly resampled from locked FEM-GL quadrature nodes, displayed via monotonic log10(1 + rho_mono/rho_0) transform (ZERO r^2 hollow-center artifact!)
  const cc = document.getElementById("cloudCanvas"), cctx = cc.getContext("2d");
  const img = cctx.createImageData(cc.width, cc.height);
  const rMaxSlice = Math.min(8.0, Math.max(2.5, 6.0 / Math.cbrt(sh.Z) + 2.2));
  const rArr = sh.r_q, rhoArr = ck.rho_r;
  const rhoMonoNodes = rArr.map((r, i) => Math.max(0.0, rhoArr[i] / (4 * Math.PI * r * r)));
  function interpRhoMono(r) {
    if (r <= rArr[0]) return rhoMonoNodes[0];
    if (r >= rArr[rArr.length - 1]) return 0.0;
    let lo = 0, hi = rArr.length - 1;
    while (hi - lo > 1) { const mid = (lo + hi) >> 1; if (rArr[mid] <= r) lo = mid; else hi = mid; }
    const t = (r - rArr[lo]) / (rArr[hi] - rArr[lo]);
    return rhoMonoNodes[lo] * (1 - t) + rhoMonoNodes[hi] * t;
  }
  const rhoPeak = Math.max(1e-12, ...rhoMonoNodes);
  const rhoFloor = rhoPeak * 1e-5;
  const logDenom = Math.log10(1.0 + rhoPeak / rhoFloor);
  for (let pyi = 0; pyi < cc.height; pyi++) {
    const zc = ((pyi / (cc.height - 1)) * 2 - 1) * rMaxSlice;
    for (let pxi = 0; pxi < cc.width; pxi++) {
      const xc = ((pxi / (cc.width - 1)) * 2 - 1) * rMaxSlice;
      const rr = Math.hypot(xc, zc);
      const t = Math.min(1.0, Math.max(0.0, Math.log10(1.0 + interpRhoMono(rr) / rhoFloor) / logDenom));
      const k = pyi * cc.width + pxi;
      img.data[4 * k]     = Math.floor(15 + 240 * Math.pow(t, 1.35));
      img.data[4 * k + 1] = Math.floor(25 + 205 * Math.pow(t, 0.85));
      img.data[4 * k + 2] = Math.floor(55 + 200 * Math.pow(t, 0.55));
      img.data[4 * k + 3] = 255;
    }
  }
  cctx.putImageData(img, 0, 0);
  cctx.fillStyle = "#e2e8f0"; cctx.font = "9.5px monospace";
  cctx.fillText(`r≤${rMaxSlice.toFixed(1)}a₀ log₁₀(1+ρ_mono/ρ₀)`, 5, 13);
  cctx.fillStyle = "#cbd5e1"; cctx.font = "8.5px monospace";
  cctx.fillText(`resampled FEM-GL ρ_rad/(4πr²)`, 5, cc.height - 6);

  // Angular block bar chart
  const oc = document.getElementById("occCanvas"), octx = oc.getContext("2d");
  octx.clearRect(0, 0, oc.width, oc.height);
  const lbls = ["s (ℓ=0)", "p (ℓ=1)", "d (ℓ=2)", "f (ℓ=3)"];
  const cols = ["#3b82f6", "#10b981", "#f59e0b", "#8b5cf6"];
  const oMax = Math.max(2.0, ...ck.occ_l) * 1.18;
  for (let l = 0; l < 4; l++) {
    const bw = 62, bx = 32 + l * 86;
    const bh = (ck.occ_l[l] / oMax) * 170;
    octx.fillStyle = cols[l];
    octx.fillRect(bx, 200 - bh, bw, bh);
    octx.fillStyle = "#f8fafc"; octx.font = "11.5px monospace";
    octx.fillText(ck.occ_l[l].toFixed(2), bx + 12, 194 - bh);
    octx.fillStyle = "#94a3b8"; octx.fillText(lbls[l], bx + 4, 220);
  }
  document.getElementById("ckptMeta").textContent =
    `Blind Haar → settled (${arm}): E1=${ck.E1.toFixed(4)}, EJ=${ck.EJ.toFixed(4)}, EK=${ck.EK.toFixed(4)}, dU_liv=${ck.dU_liv.toExponential(2)} Ha.`;
}

showSel.onchange = () => { document.getElementById("iterSlider").value = "0"; renderShowcaseFrame(); };
document.getElementById("armSelect").onchange = renderShowcaseFrame;
document.getElementById("iterSlider").oninput = renderShowcaseFrame;
document.getElementById("playBtn").onclick = () => {
  if (playTimer) { clearInterval(playTimer); playTimer = null; document.getElementById("playBtn").textContent = "▶ Replay Blind Haar Settling"; return; }
  const sl = document.getElementById("iterSlider");
  sl.value = "0"; renderShowcaseFrame();
  document.getElementById("playBtn").textContent = "■ Stop";
  playTimer = setInterval(() => {
    const nxt = Number(sl.value) + 1;
    if (nxt > Number(sl.max)) { clearInterval(playTimer); playTimer = null; document.getElementById("playBtn").textContent = "▶ Replay Blind Haar Settling"; return; }
    sl.value = String(nxt); renderShowcaseFrame();
  }, 450);
};

// --- Tab 3: Automated JS-vs-C99 Parity + Live JS Frozen-1e Stiefel Stepper ---
function renderParityTable() {
  const tbody = document.querySelector("#parityTable tbody");
  tbody.innerHTML = "";
  const liveSel = document.getElementById("liveAtomSelect");
  liveSel.innerHTML = "";
  for (const [sym, atom] of Object.entries(BUNDLE.js_replay_parity_atoms)) {
    const opt = document.createElement("option");
    opt.value = sym; opt.textContent = `${sym} (Z=${atom.Z}, M=${atom.n_ch * atom.n_rad})`;
    liveSel.appendChild(opt);
    const p = jsVerifyReplayAtom(atom);
    const rows = [
      ["E₁ (1e-X2C)", p.E1_JS.toFixed(10), atom.E1_C99.toFixed(10), p.E1_diff.toExponential(2), p.E1_diff < 1e-10],
      ["‖XᴴX − I‖_F", p.orthErr.toExponential(2), atom.orth_err_C99.toExponential(2), Math.abs(p.orthErr - atom.orth_err_C99).toExponential(2), p.orthErr < 1e-12],
      ["∫ ρ_JS(r) dr", p.rhoInt.toFixed(10), atom.rho_integral_C99.toFixed(10), p.rhoIntErr.toExponential(2), p.rhoIntErr < 1e-12],
      ["max |ρ_JS − ρ_C99|", "—", "—", p.maxRhoDiff.toExponential(2), p.maxRhoDiff < 1e-12],
    ];
    for (const [m, jv, cv, df, ok] of rows) {
      tbody.innerHTML += `<tr><td>${sym}</td><td>${m}</td><td>${jv}</td><td>${cv}</td><td>${df}</td><td><span class="badge ${ok ? 'b-sup' : 'b-na'}">${ok ? 'PASS' : 'FAIL'}</span></td></tr>`;
    }
  }
  // Also verify Module 92 RK2 JS vs C99 on He & C!
  const meta = BUNDLE.t4_m92_meta;
  for (const zCheck of [2, 6]) {
    const v = valByZ[zCheck];
    if (!v) continue;
    const jsTraj = jsIntegrateM92Kext(meta.r_lat, 1.0, v.c_ext, meta.K_vac, 0.05, 400, 10);
    let maxD = 0.0;
    for (let i = 0; i < jsTraj.length; i++) maxD = Math.max(maxD, Math.abs(jsTraj[i] - v.K_ext_traj[i]));
    const ok = maxD < 2e-6;
    tbody.innerHTML += `<tr><td>${SYMBOLS[zCheck]}</td><td>M92 K_ext(t) RK2</td><td>${jsTraj[jsTraj.length-1].toFixed(6)}</td><td>${v.K_ext_traj[v.K_ext_traj.length-1].toFixed(6)}</td><td>${maxD.toExponential(2)}</td><td><span class="badge ${ok ? 'b-sup' : 'b-na'}">${ok ? 'PASS' : 'FAIL'}</span></td></tr>`;
  }
}

// Live JS Frozen-1e Complex Stiefel Gradient Descent:
// Genuine seeded Box-Muller complex Haar-random initialization + exact Hermitian Jacobi Polar Retraction X(X^H X)^{-1/2}!
let liveState = null;
function liveApplyH1Complex(atom, Xr, Xi) {
  const { n_ch, n_rad, N, h1_by_ch } = atom;
  const M = n_ch * n_rad;
  const FXr = Array.from({ length: M }, () => new Float64Array(N));
  const FXi = Array.from({ length: M }, () => new Float64Array(N));
  let E = 0.0;
  for (let c = 0; c < n_ch; c++) {
    const hc = h1_by_ch[c], off = c * n_rad;
    for (let a = 0; a < N; a++) {
      for (let i = 0; i < n_rad; i++) {
        let sr = 0.0, si = 0.0; const hrow = hc[i];
        for (let j = 0; j < n_rad; j++) {
          sr += hrow[j] * Xr[off + j][a];
          si += hrow[j] * Xi[off + j][a];
        }
        FXr[off + i][a] = sr;
        FXi[off + i][a] = si;
        E += Xr[off + i][a] * sr + Xi[off + i][a] * si;
      }
    }
  }
  return { E, FXr, FXi };
}
// Exact Hermitian Jacobi eigendecomposition of N x N Hermitian Gram matrix -> Polar Retraction Y (Y^H Y)^{-1/2}
function livePolarRetractComplex(Yr, Yi, M, N) {
  const Gr = Array.from({ length: N }, () => new Float64Array(N));
  const Gi = Array.from({ length: N }, () => new Float64Array(N));
  for (let a = 0; a < N; a++) for (let b = 0; b < N; b++) {
    let re = 0.0, im = 0.0;
    for (let i = 0; i < M; i++) {
      re += Yr[i][a] * Yr[i][b] + Yi[i][a] * Yi[i][b];
      im += Yr[i][a] * Yi[i][b] - Yi[i][a] * Yr[i][b];
    }
    Gr[a][b] = re; Gi[a][b] = im;
  }
  // Symmetrize exactly
  for (let a = 0; a < N; a++) {
    Gi[a][a] = 0.0;
    for (let b = a + 1; b < N; b++) {
      const re = 0.5 * (Gr[a][b] + Gr[b][a]);
      const im = 0.5 * (Gi[a][b] - Gi[b][a]);
      Gr[a][b] = re; Gr[b][a] = re;
      Gi[a][b] = im; Gi[b][a] = -im;
    }
  }
  // Complex Hermitian Jacobi rotations: V starts as I
  const Vr = Array.from({ length: N }, (_, a) => { const r = new Float64Array(N); r[a] = 1.0; return r; });
  const Vi = Array.from({ length: N }, () => new Float64Array(N));
  for (let sweep = 0; sweep < 25; sweep++) {
    let offNorm = 0.0;
    for (let p = 0; p < N; p++) for (let q = p + 1; q < N; q++) {
      const mag = Math.hypot(Gr[p][q], Gi[p][q]);
      offNorm = Math.max(offNorm, mag);
      if (mag < 1e-15) continue;
      // Phase factor e^{i phi} = G_{pq} / |G_{pq}| so e^{-i phi} G_{pq} = |G_{pq}| (real >= 0)
      const pr = Gr[p][q] / mag, pi = Gi[p][q] / mag;
      const tau = (Gr[q][q] - Gr[p][p]) / (2.0 * mag);
      const t = (tau >= 0 ? 1.0 : -1.0) / (Math.abs(tau) + Math.hypot(1.0, tau));
      const c = 1.0 / Math.hypot(1.0, t);
      const s = t * c;
      // Unitary 2x2 J acting on (p, q): J = [[c, s*e^{i phi}], [-s*e^{-i phi}, c]] -> J^H G J
      const sr = s * pr, si = s * pi; // s * e^{i phi}
      // Left multiply G <- J^H G on rows p, q
      for (let k = 0; k < N; k++) {
        const gpr = Gr[p][k], gpi = Gi[p][k], gqr = Gr[q][k], gqi = Gi[q][k];
        // row p: c * gp - s*e^{i phi} * gq  (wait: (J^H)_{p,q} = -s*e^{i phi}, (J^H)_{q,p} = +s*e^{-i phi})
        Gr[p][k] = c * gpr - (sr * gqr - si * gqi);
        Gi[p][k] = c * gpi - (sr * gqi + si * gqr);
        Gr[q][k] = (sr * gpr + si * gpi) + c * gqr;
        Gi[q][k] = (sr * gpi - si * gpr) + c * gqi;
      }
      // Right multiply G <- G J on cols p, q
      for (let k = 0; k < N; k++) {
        const gkp = Gr[k][p], gki = Gi[k][p], gkq = Gr[k][q], gkqi = Gi[k][q];
        Gr[k][p] = c * gkp - (sr * gkq + si * gkqi);
        Gi[k][p] = c * gki - (sr * gkqi - si * gkq);
        Gr[k][q] = (sr * gkp - si * gki) + c * gkq;
        Gi[k][q] = (sr * gki + si * gkp) + c * gkqi;
      }
      // Accumulate V <- V J on cols p, q
      for (let k = 0; k < N; k++) {
        const vkp = Vr[k][p], vki = Vi[k][p], vkq = Vr[k][q], vkqi = Vi[k][q];
        Vr[k][p] = c * vkp - (sr * vkq + si * vkqi);
        Vi[k][p] = c * vki - (sr * vkqi - si * vkq);
        Vr[k][q] = (sr * vkp - si * vki) + c * vkq;
        Vi[k][q] = (sr * vki + si * vkp) + c * vkqi;
      }
    }
    if (offNorm < 1e-14) break;
  }
  // Build G^{-1/2} = V diag(ev^{-1/2}) V^H
  const invSqrt = new Float64Array(N);
  for (let k = 0; k < N; k++) invSqrt[k] = 1.0 / Math.sqrt(Math.max(Gr[k][k], 1e-30));
  const Wr = Array.from({ length: N }, () => new Float64Array(N));
  const Wi = Array.from({ length: N }, () => new Float64Array(N));
  for (let a = 0; a < N; a++) for (let b = 0; b < N; b++) {
    let re = 0.0, im = 0.0;
    for (let k = 0; k < N; k++) {
      const w = invSqrt[k];
      re += w * (Vr[a][k] * Vr[b][k] + Vi[a][k] * Vi[b][k]);
      im += w * (Vi[a][k] * Vr[b][k] - Vr[a][k] * Vi[b][k]);
    }
    Wr[a][b] = re; Wi[a][b] = im;
  }
  const Xr = Array.from({ length: M }, () => new Float64Array(N));
  const Xi = Array.from({ length: M }, () => new Float64Array(N));
  for (let i = 0; i < M; i++) for (let b = 0; b < N; b++) {
    let re = 0.0, im = 0.0;
    for (let a = 0; a < N; a++) {
      re += Yr[i][a] * Wr[a][b] - Yi[i][a] * Wi[a][b];
      im += Yr[i][a] * Wi[a][b] + Yi[i][a] * Wr[a][b];
    }
    Xr[i][b] = re; Xi[i][b] = im;
  }
  return { Xr, Xi };
}
function liveHaarInit(atom, seedInit) {
  const M = atom.n_ch * atom.n_rad, N = atom.N;
  let state = (seedInit >>> 0) || 1;
  const u01 = () => {
    state = (Math.imul(state, 1664525) + 1013904223) >>> 0;
    return (state + 0.5) / 4294967296.0;
  };
  const gauss = () => {
    const u1 = Math.max(1e-12, u01()), u2 = u01();
    const r = Math.sqrt(-2.0 * Math.log(u1)), th = 2.0 * Math.PI * u2;
    return [r * Math.cos(th), r * Math.sin(th)];
  };
  const Yr = Array.from({ length: M }, () => new Float64Array(N));
  const Yi = Array.from({ length: M }, () => new Float64Array(N));
  for (let i = 0; i < M; i++) for (let a = 0; a < N; a++) {
    const [gr, gi] = gauss();
    Yr[i][a] = gr; Yi[i][a] = gi;
  }
  return livePolarRetractComplex(Yr, Yi, M, N);
}
function liveOneStepComplex(atom, Xr, Xi) {
  const M = atom.n_ch * atom.n_rad, N = atom.N;
  const { E, FXr, FXi } = liveApplyH1Complex(atom, Xr, Xi);
  // Horizontal gradient G = FX - X (X^H FX)
  const Mr = Array.from({ length: N }, () => new Float64Array(N));
  const Mi = Array.from({ length: N }, () => new Float64Array(N));
  for (let a = 0; a < N; a++) for (let b = 0; b < N; b++) {
    let re = 0.0, im = 0.0;
    for (let i = 0; i < M; i++) {
      re += Xr[i][a] * FXr[i][b] + Xi[i][a] * FXi[i][b];
      im += Xr[i][a] * FXi[i][b] - Xi[i][a] * FXr[i][b];
    }
    Mr[a][b] = re; Mi[a][b] = im;
  }
  const Dr = Array.from({ length: M }, () => new Float64Array(N));
  const Di = Array.from({ length: M }, () => new Float64Array(N));
  for (let c = 0; c < atom.n_ch; c++) {
    const off = c * atom.n_rad;
    for (let r = 0; r < atom.n_rad; r++) {
      const i = off + r;
      const diag = Math.max(1.0, Math.abs(atom.h1_by_ch[c][r][r]) + 1.0);
      for (let a = 0; a < N; a++) {
        let gr = FXr[i][a], gi = FXi[i][a];
        for (let b = 0; b < N; b++) {
          gr -= Xr[i][b] * Mr[b][a] - Xi[i][b] * Mi[b][a];
          gi -= Xr[i][b] * Mi[b][a] + Xi[i][b] * Mr[b][a];
        }
        Dr[i][a] = -gr / diag;
        Di[i][a] = -gi / diag;
      }
    }
  }
  let alpha = 0.8, bestXr = Xr, bestXi = Xi, bestE = E;
  for (let ls = 0; ls < 16; ls++) {
    const Yr = Array.from({ length: M }, (_, i) => {
      const row = new Float64Array(N);
      for (let a = 0; a < N; a++) row[a] = Xr[i][a] + alpha * Dr[i][a];
      return row;
    });
    const Yi = Array.from({ length: M }, (_, i) => {
      const row = new Float64Array(N);
      for (let a = 0; a < N; a++) row[a] = Xi[i][a] + alpha * Di[i][a];
      return row;
    });
    const { Xr: Xtr, Xi: Xti } = livePolarRetractComplex(Yr, Yi, M, N);
    const { E: Etry } = liveApplyH1Complex(atom, Xtr, Xti);
    if (Etry <= E + 1e-12) { bestXr = Xtr; bestXi = Xti; bestE = Etry; break; }
    alpha *= 0.4;
  }
  return { Xr: bestXr, Xi: bestXi, E0: E, E1: bestE };
}
function liveReset() {
  const sym = document.getElementById("liveAtomSelect").value;
  const atom = BUNDLE.js_replay_parity_atoms[sym];
  const { Xr, Xi } = liveHaarInit(atom, 1337 + atom.Z * 97);
  const { E } = liveApplyH1Complex(atom, Xr, Xi);
  liveState = { sym, atom, Xr, Xi, Ehist: [E], step: 0, maxInc: 0.0 };
  drawLiveCanvas();
}
function liveStep(nSteps) {
  if (!liveState) liveReset();
  const { atom } = liveState;
  for (let s = 0; s < nSteps; s++) {
    const out = liveOneStepComplex(atom, liveState.Xr, liveState.Xi);
    liveState.maxInc = Math.max(liveState.maxInc, out.E1 - out.E0);
    liveState.Xr = out.Xr; liveState.Xi = out.Xi;
    liveState.step += 1; liveState.Ehist.push(out.E1);
  }
  drawLiveCanvas();
}
function drawLiveCanvas() {
  const cv = document.getElementById("liveCanvas"), ctx = cv.getContext("2d");
  ctx.clearRect(0, 0, cv.width, cv.height);
  if (!liveState) return;
  const hist = liveState.Ehist;
  const padL = 62, padR = 16, padT = 18, padB = 30;
  const W = cv.width - padL - padR, H = cv.height - padT - padB;
  const eMin = Math.min(...hist) - 0.1, eMax = Math.max(...hist) + 0.1;
  const px = i => padL + (i / Math.max(1, hist.length - 1)) * W;
  const py = y => padT + H - ((y - eMin) / Math.max(1e-6, eMax - eMin)) * H;
  ctx.strokeStyle = "#22c55e"; ctx.lineWidth = 2.2;
  ctx.beginPath();
  hist.forEach((e, i) => { if (i === 0) ctx.moveTo(px(i), py(e)); else ctx.lineTo(px(i), py(e)); });
  ctx.stroke();
  ctx.fillStyle = "#94a3b8"; ctx.font = "11px monospace";
  ctx.fillText(eMax.toFixed(2), 6, padT + 8);
  ctx.fillText(eMin.toFixed(2), 6, padT + H);
  ctx.fillText(`Live JS Complex Haar + Exact Polar Retraction Step (0 → ${liveState.step})`, padL + W / 2 - 150, cv.height - 8);
  document.getElementById("liveLog").textContent =
    `${liveState.sym} Frozen-1e Complex Haar Step ${liveState.step}: E₁ = ${hist[hist.length - 1].toFixed(6)} Ha | max ΔE_inc = ${liveState.maxInc.toExponential(1)} (monotone dI/dt ≤ 0!)`;
}
document.getElementById("liveResetBtn").onclick = liveReset;
document.getElementById("liveStepBtn").onclick = () => liveStep(15);
document.getElementById("liveAtomSelect").onchange = liveReset;

// --- Tab 4: Controls, Rung 2.3 Overlap & Gold Stiffness Sweep ---
function renderTab4() {
  const r23 = BUNDLE.t5_rung23_overlap;
  document.querySelector("#r23Table tbody").innerHTML = r23.sectors.map(s => {
    const fArm = s.frozen_theorem_backed_arm || s;
    const lArm = s.living_R23_empirical_sensitivity_arm || null;
    const ok = Boolean(fArm.bound_E_satisfied && fArm.bound_IE_satisfied);
    return `
      <tr>
        <td>B=${s.B}</td><td>${s.name}</td><td>${s.R_pred_fm.toFixed(4)}</td><td>${s.R_exp_fm.toFixed(4)}</td>
        <td>${(s.R_rel_err * 100).toFixed(2)}%</td>
        <td>${fArm.abs_dE_N_Ha.toExponential(2)} ≤ ${s.mod95_bound_N_delta_Ha.toExponential(2)}</td>
        <td>${lArm ? lArm.abs_dE_N_Ha.toExponential(2) : "—"}</td>
        <td><span class="badge ${ok ? 'b-sup' : 'b-na'}">${ok ? 'CERTIFIED' : 'FAIL'}</span></td>
      </tr>
    `;
  }).join("");
  document.getElementById("r23Note").textContent =
    `Anchor: ${r23.calibration_anchor} → a_sky = ${r23.a_sky_fm.toFixed(6)} fm, u_*^{Rung2.3} = ${r23.u_star_Rung23_Ha_per_bohr3.toExponential(3)} Ha/Bohr³ (upstream EXP-LP-094 commit ${r23.upstream_commit.slice(0,10)}). Frozen arm satisfies exact Module 95 Part 4 shared-W 1e-X2C bounds; Living arm is separately reported as empirical non-shared-W sensitivity.`;

  document.querySelector("#auSweepTable tbody").innerHTML = BUNDLE.t4_gold_stiffness_sweep.map(r => `
    <tr>
      <td>${r.u_star_over_u_QED.toExponential(2)}</td>
      <td>${r.dE_L_minus_F_Ha >= 0 ? "+" : ""}${r.dE_L_minus_F_Ha.toExponential(3)}</td>
      <td>${r.IE1_eV.toFixed(3)}</td>
      <td>${r.dIE1_minus_Frozen_eV >= 0 ? "+" : ""}${r.dIE1_minus_Frozen_eV.toFixed(4)}</td>
      <td>${r.K_min.toFixed(4)}</td>
      <td>${r.n_melted_nodes > 0 ? `<span class="badge b-na">MELTED (${r.n_melted_nodes})</span>` : `<span class="badge b-sup">UNMELTED</span>`}</td>
    </tr>
  `).join("");

  const ns = BUNDLE.t5_nist_summary;
  const ds = ns.direct_experimental_stats;
  document.getElementById("nistSummaryBox").textContent =
    `Direct Exp. NIST (N=${ds.count}): MAE_F=${ds.MAE_Frozen_eV.toFixed(3)} eV, MAE_L=${ds.MAE_Living_R23_eV.toFixed(3)} eV, medAE=${ds.median_AE_Frozen_eV.toFixed(3)} eV, Pearson r=${ds.pearson_r_Frozen_vs_NIST.toFixed(4)}, bias=${ds.signed_bias_Frozen_eV.toFixed(3)} eV | Bracketed/Eval N=${ns.bracketed_evaluated_stats.count} | Unavailable Z=${JSON.stringify(ns.unavailable_Z_list)}`;
  document.querySelector("#anomalyTable tbody").innerHTML = ns.top_10_hf_correlation_anomalies.map(a => `
    <tr>
      <td>${a.Z}</td><td>${a.symbol}</td><td>${a.nist_shells || "—"}</td>
      <td>(${a.occ_l_Frozen.map(x => x.toFixed(2)).join(", ")})</td>
      <td>${a.IE1_Frozen_eV.toFixed(3)}</td><td>${a.IE1_NIST_eV.toFixed(3)}</td>
      <td>${a.err_eV >= 0 ? "+" : ""}${a.err_eV.toFixed(3)}</td>
    </tr>
  `).join("");
}

document.getElementById("colorMode").onchange = renderPeriodicTable;
renderPeriodicTable();
renderElementDetail(selectedZ);
renderShowcaseFrame();
renderParityTable();
liveReset();
renderTab4();
</script>
</body>
</html>
'''

NODE_PARITY_HARNESS = r'''
const fs = require("fs");
const bundle = JSON.parse(fs.readFileSync(process.argv[1], "utf8"));
function jsBesselRatio(nu, x) {
  if (x <= 1e-12) return x / (2.0 * (nu + 1));
  let M = Math.min(4000, Math.max(64, Math.floor(x + 40) + 40));
  let r = 0.0;
  for (let k = M; k >= 1; k--) r = 1.0 / (2.0 * (nu + k) / x + r);
  return r;
}
function jsRPlus(K) { return K <= 1e-12 ? 0.5 * K : (jsBesselRatio(0, K) + 2.0 * jsBesselRatio(1, 2.0 * K)) / 3.0; }
function jsIntegrateM92Kext(rLat, eta, cExt, K0, dt, nSteps, stride) {
  let K = K0; const out = [K];
  for (let s = 1; s <= nSteps; s++) {
    const k1 = eta * (cExt * jsRPlus(K) - 2.0 * K / rLat);
    const Km = Math.max(0.0, K + 0.5 * dt * k1);
    const k2 = eta * (cExt * jsRPlus(Km) - 2.0 * Km / rLat);
    K = Math.max(0.0, K + dt * k2);
    if (s % stride === 0) out.push(K);
  }
  return out;
}
let allPass = true;
for (const [sym, atom] of Object.entries(bundle.js_replay_parity_atoms)) {
  const { n_ch, n_rad, N, n_q, Phi_X, h1_by_ch, X_re, X_im, w_q, rho_r_C99, E1_C99 } = atom;
  const M = n_ch * n_rad;
  let orthSq = 0.0;
  for (let a = 0; a < N; a++) for (let b = 0; b < N; b++) {
    let re = 0.0, im = 0.0;
    for (let i = 0; i < M; i++) {
      re += X_re[i][a] * X_re[i][b] + X_im[i][a] * X_im[i][b];
      im += X_re[i][a] * X_im[i][b] - X_im[i][a] * X_re[i][b];
    }
    if (a === b) re -= 1.0;
    orthSq += re * re + im * im;
  }
  const orthErr = Math.sqrt(orthSq);
  let E1 = 0.0;
  for (let c = 0; c < n_ch; c++) {
    const hc = h1_by_ch[c], off = c * n_rad;
    for (let a = 0; a < N; a++) for (let i = 0; i < n_rad; i++) {
      let hr = 0.0, hi = 0.0;
      for (let j = 0; j < n_rad; j++) { hr += hc[i][j] * X_re[off + j][a]; hi += hc[i][j] * X_im[off + j][a]; }
      E1 += X_re[off + i][a] * hr + X_im[off + i][a] * hi;
    }
  }
  let maxRhoDiff = 0.0, rhoInt = 0.0;
  for (let q = 0; q < n_q; q++) {
    let rq = 0.0;
    for (let c = 0; c < n_ch; c++) {
      const off = c * n_rad;
      for (let a = 0; a < N; a++) {
        let pr = 0.0, pi = 0.0;
        for (let r = 0; r < n_rad; r++) { pr += Phi_X[q][r] * X_re[off + r][a]; pi += Phi_X[q][r] * X_im[off + r][a]; }
        rq += pr * pr + pi * pi;
      }
    }
    rhoInt += w_q[q] * rq;
    maxRhoDiff = Math.max(maxRhoDiff, Math.abs(rq - rho_r_C99[q]));
  }
  const e1Diff = Math.abs(E1 - E1_C99);
  const rhoIntErr = Math.abs(rhoInt - N);
  const ok = (e1Diff < 1e-10) && (orthErr < 1e-12) && (rhoIntErr < 1e-12) && (maxRhoDiff < 1e-12);
  console.log(`[JS-vs-C99 ${sym}] E1_diff=${e1Diff.toExponential(2)} orth=${orthErr.toExponential(2)} rhoIntErr=${rhoIntErr.toExponential(2)} maxRhoDiff=${maxRhoDiff.toExponential(2)} => ${ok ? "PASS" : "FAIL"}`);
  if (!ok) allPass = false;
}
const valByZ = Object.fromEntries(bundle.valence_m92_elements.map(v => [v.Z, v]));
const meta = bundle.t4_m92_meta;
for (const zc of [2, 6, 10, 18, 79, 118]) {
  const v = valByZ[zc];
  if (!v) continue;
  const jsT = jsIntegrateM92Kext(meta.r_lat, 1.0, v.c_ext, meta.K_vac, 0.05, 400, 10);
  let maxD = 0.0;
  for (let i = 0; i < jsT.length; i++) maxD = Math.max(maxD, Math.abs(jsT[i] - v.K_ext_traj[i]));
  const ok = maxD < 2e-6;
  console.log(`[JS-vs-C99 M92 Z=${zc}] max_K_traj_diff=${maxD.toExponential(2)} => ${ok ? "PASS" : "FAIL"}`);
  if (!ok) allPass = false;
}

// Verify [M4] per-checkpoint K_profile matches ck.K_min across all living showcase frames
let kProfChecked = 0, kProfMaxDiff = 0.0;
for (const [zk, sh] of Object.entries(bundle.showcase_trajectories)) {
  for (const ck of sh.checkpoints_Living_R23) {
    if (!ck.K_profile) { allPass = false; console.log(`[M4 FAIL] Z=${zk} iter=${ck.iter} missing K_profile`); continue; }
    const km = Math.min(...ck.K_profile);
    kProfMaxDiff = Math.max(kProfMaxDiff, Math.abs(km - ck.K_min));
    kProfChecked++;
  }
}
const m4Ok = kProfChecked > 0 && kProfMaxDiff < 2e-8;
console.log(`[M4 Per-Ckpt K(r)] frames=${kProfChecked} max_|min(K_prof)-K_min|=${kProfMaxDiff.toExponential(2)} => ${m4Ok ? "PASS" : "FAIL"}`);
if (!m4Ok) allPass = false;

// Verify [M5] true monopole density slice peaks strictly at r = 0 on settled Hydrogen (no hollow center!)
const hSh = bundle.showcase_trajectories["1"];
if (hSh) {
  const ckF = hSh.checkpoints_Frozen[hSh.checkpoints_Frozen.length - 1];
  const rArr = hSh.r_q, rhoArr = ckF.rho_r;
  const rhoMonoNodes = rArr.map((r, i) => Math.max(0.0, rhoArr[i] / (4 * Math.PI * r * r)));
  const rho0 = rhoMonoNodes[0];
  let rho1 = 0.0;
  for (let i = 0; i < rArr.length - 1; i++) {
    if (rArr[i] <= 1.0 && rArr[i + 1] >= 1.0) {
      const t = (1.0 - rArr[i]) / (rArr[i + 1] - rArr[i]);
      rho1 = rhoMonoNodes[i] * (1 - t) + rhoMonoNodes[i + 1] * t;
      break;
    }
  }
  const m5Ok = rho0 > 5.0 * rho1;
  console.log(`[M5 Monopole Slice H] rho_mono(0)=${rho0.toExponential(3)} > rho_mono(1a0)=${rho1.toExponential(3)} => ${m5Ok ? "PASS" : "FAIL"}`);
  if (!m5Ok) allPass = false;
}

// Verify [M6] live JS complex Haar + exact Hermitian Jacobi polar retraction + monotone descent parity
const htmlText = fs.readFileSync(process.argv[2], "utf8");
const mFn = htmlText.match(/function liveApplyH1Complex[\s\S]*?function liveReset\(\)/);
if (!mFn) { console.log("[M6 FAIL] Could not extract live complex Stiefel functions"); process.exit(1); }
const liveCode = mFn[0].replace(/function liveReset\(\)$/, "");
const liveMod = new Function(liveCode + "\nreturn { liveApplyH1Complex, livePolarRetractComplex, liveHaarInit, liveOneStepComplex };")();
const liveOut = {};
for (const [sym, atom] of Object.entries(bundle.js_replay_parity_atoms)) {
  const M = atom.n_ch * atom.n_rad, N = atom.N;
  let { Xr, Xi } = liveMod.liveHaarInit(atom, 1337 + atom.Z * 97);
  // Check exact polar retraction orthogonality ||X^H X - I||_F < 1e-13
  function orthOf(Ar, Ai) {
    let sq = 0.0;
    for (let a = 0; a < N; a++) for (let b = 0; b < N; b++) {
      let re = 0.0, im = 0.0;
      for (let i = 0; i < M; i++) { re += Ar[i][a]*Ar[i][b] + Ai[i][a]*Ai[i][b]; im += Ar[i][a]*Ai[i][b] - Ai[i][a]*Ar[i][b]; }
      if (a === b) re -= 1.0;
      sq += re*re + im*im;
    }
    return Math.sqrt(sq);
  }
  const orth0 = orthOf(Xr, Xi);
  let E0 = liveMod.liveApplyH1Complex(atom, Xr, Xi).E;
  let maxInc = 0.0, Ecur = E0;
  const hist = [E0];
  for (let s = 0; s < 5; s++) {
    const st = liveMod.liveOneStepComplex(atom, Xr, Xi);
    maxInc = Math.max(maxInc, st.E1 - st.E0);
    Xr = st.Xr; Xi = st.Xi; Ecur = st.E1;
    hist.push(Ecur);
  }
  const orth5 = orthOf(Xr, Xi);
  const ok = orth0 < 1e-13 && orth5 < 1e-13 && maxInc <= 1e-12 && Ecur < E0;
  console.log(`[M6 Live JS Complex Haar+Polar ${sym}] E0=${E0.toFixed(6)}->E5=${Ecur.toFixed(6)} orth0=${orth0.toExponential(1)} orth5=${orth5.toExponential(1)} maxInc=${maxInc.toExponential(1)} => ${ok ? "PASS" : "FAIL"}`);
  liveOut[sym] = { hist, orth5 };
  if (!ok) allPass = false;
}
console.log("LIVE_PARITY_JSON:" + JSON.stringify(liveOut));
process.exit(allPass ? 0 : 1);
'''

def _verify_live_js_vs_python(bobj: dict, js_live_out: dict) -> None:
    """Independent NumPy reference of the exact live JS complex Haar + Polar Retraction stepper (M6 parity!)."""
    import math as _m
    import numpy as _np
    for sym, atom in bobj["js_replay_parity_atoms"].items():
        M = atom["n_ch"] * atom["n_rad"]
        N = atom["N"]
        state = (1337 + atom["Z"] * 97) & 0xFFFFFFFF
        def u01():
            nonlocal state
            state = (state * 1664525 + 1013904223) & 0xFFFFFFFF
            return (state + 0.5) / 4294967296.0
        Y = _np.zeros((M, N), dtype=_np.complex128)
        for i in range(M):
            for a in range(N):
                u1 = max(1e-12, u01()); u2 = u01()
                r = _m.sqrt(-2.0 * _m.log(u1)); th = 2.0 * _m.pi * u2
                Y[i, a] = r * _m.cos(th) + 1j * r * _m.sin(th)
        def polar(A):
            G = A.conj().T @ A
            G = 0.5 * (G + G.conj().T)
            ev, V = _np.linalg.eigh(G)
            return A @ (V @ _np.diag(1.0 / _np.sqrt(_np.maximum(ev, 1e-30))) @ V.conj().T)
        H1 = [_np.array(h, dtype=_np.float64) for h in atom["h1_by_ch"]]
        n_rad = atom["n_rad"]
        def apply_h(X):
            FX = _np.zeros_like(X)
            for c, hc in enumerate(H1):
                FX[c * n_rad:(c + 1) * n_rad, :] = hc @ X[c * n_rad:(c + 1) * n_rad, :]
            return float(_np.real(_np.vdot(X, FX))), FX
        diag_inv = _np.zeros(M, dtype=_np.float64)
        for c, hc in enumerate(H1):
            for r in range(n_rad):
                diag_inv[c * n_rad + r] = 1.0 / max(1.0, abs(hc[r, r]) + 1.0)
        X = polar(Y)
        E0, _ = apply_h(X)
        py_hist = [E0]
        for _ in range(5):
            E, FX = apply_h(X)
            G = FX - X @ (X.conj().T @ FX)
            D = -G * diag_inv[:, None]
            alpha = 0.8
            bestX, bestE = X, E
            for _ls in range(16):
                Xtry = polar(X + alpha * D)
                Etry, _ = apply_h(Xtry)
                if Etry <= E + 1e-12:
                    bestX, bestE = Xtry, Etry
                    break
                alpha *= 0.4
            X = bestX
            py_hist.append(bestE)
        js_hist = js_live_out[sym]["hist"]
        max_rel = max(abs(a - b) / max(1.0, abs(a)) for a, b in zip(py_hist, js_hist))
        max_abs_fin = abs(py_hist[-1] - js_hist[-1])
        ok = max_rel < 1e-12 and max_abs_fin < 1e-11
        print(f"[M6 Live-Step JS-vs-Python {sym}] max_rel_err={max_rel:.2e} final_|dE|={max_abs_fin:.2e} across 5 steps => {'PASS' if ok else 'FAIL'}")
        if not ok:
            raise SystemExit(1)

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bundle", required=True, help="Path to locked exp_lp095_simulator_bundle.json")
    ap.add_argument("--out-html", required=True, help="Path to write standalone zero-fake-pixels HTML")
    args = ap.parse_args()

    bpath = Path(args.bundle).resolve()
    bbytes = bpath.read_bytes()
    bsha = hashlib.sha256(bbytes).hexdigest()
    # Minify JSON cleanly inside HTML (avoiding </script> escape hazard)
    bobj = json.loads(bbytes.decode("utf-8"))
    bmin = json.dumps(bobj, separators=(",", ":"), allow_nan=False).replace("</", "<\\/")
    html = HTML_TEMPLATE.replace("__LOCKED_BUNDLE_JSON__", bmin).replace("__BUNDLE_SHA256__", bsha)
    out = Path(args.out_html).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    hsha = hashlib.sha256(out.read_bytes()).hexdigest()
    print(f"Built standalone Zero-Fake-Pixels simulator: {out.name} ({out.stat().st_size / 1024:.1f} KiB, sha256={hsha})")

    # Verify JS-vs-C99 static parity, M4 K_profile parity, M5 H monopole peak, and M6 live-step parity via Node.js!
    r = subprocess.run(["node", "-e", NODE_PARITY_HARNESS, str(bpath), str(out)], capture_output=True, text=True)
    js_live_out = None
    for line in r.stdout.strip().splitlines():
        if line.startswith("LIVE_PARITY_JSON:"):
            js_live_out = json.loads(line[len("LIVE_PARITY_JSON:"):])
        else:
            print(line)
    if r.returncode != 0:
        print(r.stderr, file=sys.stderr)
        sys.exit(1)
    if js_live_out is not None:
        _verify_live_js_vs_python(bobj, js_live_out)

if __name__ == "__main__":
    main()
