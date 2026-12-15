#!/usr/bin/env python3
"""
Build a zero-fake-pixels, self-contained interactive HTML explorer for EXP-LP-096 (Rung 2.5)
reading strictly from the locked confirmatory JSON receipts:
  - experiments/lattice_physics/results/exp_lp096_results.json
  - experiments/lattice_physics/results/exp_lp096_r3d_10elem_form_factors.json

Zero external CDN dependencies, zero synthetic data, zero host paths.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any, Dict, List

ATOM_META = {
    1: {"sym": "H", "color": "#e2e8f0", "r": 7},
    6: {"sym": "C", "color": "#475569", "r": 12},
    7: {"sym": "N", "color": "#3b82f6", "r": 12},
    8: {"sym": "O", "color": "#ef4444", "r": 12},
    9: {"sym": "F", "color": "#22c55e", "r": 11},
    17: {"sym": "Cl", "color": "#10b981", "r": 15},
}

REACTION_SPECS = [
    ("R1_H2_plus_D", ["irc"], "R1: H2 + D -> H + HD (6-31G(d,p) UHF)", [1, 1, 1], (0, 1), (1, 2)),
    ("R2_Malonaldehyde", ["irc"], "R2: Malonaldehyde Proton Transfer (6-31G(d,p))", [8, 6, 6, 6, 8, 1, 1, 1, 1], (0, 5), (4, 5)),
    ("R3_SN2_Cl_CH3Cl", ["irc"], "R3: SN2 Cl- + CH3Cl (6-31+G(d,p))", [6, 1, 1, 1, 17, 17], (0, 5), (0, 4)),
    ("R4_Diels_Alder", ["irc"], "R4: Diels-Alder [4+2] (6-31G(d))", [6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], (0, 1), (0, 5)),
    ("R5_Amide_Peptide_Surrogate", ["ts1_irc"], "R5: Amide Formation TS1 (6-31G(d,p))", [6, 8, 8, 1, 1, 7, 1, 1, 1], (5, 6), (0, 5)),
    ("R6_Asym_F_CH2FCl_Selectivity", ["ChA_CCl_disp", "irc"], "R6: Asym. F- + CH2FCl ChA C-Cl (6-31+G(d,p))", [6, 1, 1, 9, 9, 17], (0, 5), (0, 4)),
]


def extract_bundle(res: Dict[str, Any], ff: Dict[str, Any], res_sha: str, ff_sha: str) -> Dict[str, Any]:
    t1a = res["T1A_diatomics"]
    t2 = res["T2_reactions"]

    reactions: List[Dict[str, Any]] = []
    for key, pkeys, label, z_list, p_break, p_form in REACTION_SPECS:
        blk = t2[key]
        for pk in pkeys:
            blk = blk[pk]
        imgs = blk["images"]
        e_min = min(p["E"] for p in imgs)
        reactions.append({
            "id": key,
            "label": label,
            "Z": z_list,
            "pair_break": list(p_break),
            "pair_form": list(p_form),
            "integrator": blk.get("integrator", "gs2"),
            "min_cos": blk["min_consecutive_tangent_cos"],
            "n_rev": blk["n_tangent_reversals"],
            "dE_r": blk["dE_drop_reactant_kcal"],
            "dE_p": blk["dE_drop_product_kcal"],
            "hyst_500": blk["ts_localization"]["living_hysteresis_area_BO_tau500"],
            "hyst_20": blk["ts_localization"]["living_hysteresis_area_slow_tau20"],
            "images": [
                {
                    "s": p["s_mw"],
                    "dE": (p["E"] - e_min) * 627.5094740631,
                    "r_b": p["r_break"],
                    "r_f": p["r_form"],
                    "K_b": p["K_break_living"],
                    "K_f": p["K_form_living"],
                    "phi_liv": p["phi_rewiring_living"],
                    "phi_sym": p["phi_rewiring_sym"],
                    "phi_inst": p["phi_inst_Kstar"],
                    "phi_bw": p["phi_raw_BW"],
                    "phi_geom": p["phi_geom_gs"],
                    "phi_frz": p["phi_rewiring_frozen"],
                    "W6": abs(p["W6"]) if "W6" in p else None,
                    "xyz": p["xyz_bohr"],
                }
                for p in imgs
            ],
        })

    r3d_elems = {}
    for zk, eb in ff["elements"].items():
        bl = eb["living"]
        # Downsample radial curve slightly for compact crisp SVG rendering (preserving exact endpoints)
        rA = bl["r_q_angstrom"]
        rhoA = bl["rho_3d_per_angstrom3"]
        step = max(1, len(rA) // 160)
        idx = list(range(0, len(rA), step))
        if idx[-1] != len(rA) - 1:
            idx.append(len(rA) - 1)
        r3d_elems[zk] = {
            "Z": eb["Z"],
            "symbol": eb["symbol"],
            "f_0": bl["f_0"],
            "wk95_max_abs_diff": bl["wk95_max_abs_diff"],
            "recon_err": bl["rho_3d_angstrom_recon_err"],
            "f_k": bl["f_k"],
            "wk95_f_k": bl["wk95_f_k"],
            "r_A": [rA[i] for i in idx if rA[i] <= 4.5],
            "rad_4pir2_rho": [4.0 * 3.141592653589793 * (rA[i] ** 2) * rhoA[i] for i in idx if rA[i] <= 4.5],
        }

    return {
        "provenance": {
            "commit": res["provenance"]["foundation_commit"],
            "mode": res["provenance"]["mode"],
            "c99_sha256": res["provenance"]["c99_kernel_sha256"],
            "results_sha256": res_sha,
            "r3d_ff_sha256": ff_sha,
            "fig103_sha256": res["provenance"]["fig103_sha256"],
            "gates_passed": res["gates_passed"],
            "gates_total": res["gates_total"],
            "gates": res["gates"],
        },
        "t1a": {
            "pachucki": t1a["pachucki_benchmark_R14011"],
            "pauli": t1a["all_R_pauli_covalency_check"],
            "prolate_h2": [
                {"R": r["R"], "E_CI": r["E_CI"], "E_RHF": r["E_RHF"]}
                for r in t1a["prolate_rows"] if r["tag"] == "h2_curve"
            ],
            "gaussian": {
                bn: {
                    "H2": [
                        {
                            "R": p["R"], "E_FCI": p["E_FCI"], "E_RHF": p["E_RHF"],
                            "E_UHF": p["E_UHF_bs"], "E_Trip": p["E_Triplet"],
                            "c_s": p["c_ref_singlet"], "K_s": p["K_living_T40_singlet"],
                            "c_t": p["c_ref_triplet"], "K_t": p["K_living_T40_triplet"],
                        }
                        for p in bblk["H2"]
                    ],
                    "He2": [
                        {
                            "R": p["R"], "dE_raw": p["dE_raw_vs_2He_Ha"], "dE_CP": p["dE_CP_Ha"],
                            "c": p["c_ref"], "K": p["K_living_T40"],
                        }
                        for p in bblk["He2"]
                    ],
                }
                for bn, bblk in t1a["gaussian_basis_ladder"].items()
            },
            "reciprocal": {
                k: {
                    "Lambda": v["Lambda_Ha"], "R_eq": v["R_eq_bohr"], "D_e": v["D_e_Ha"],
                    "I_eq": v["I_eq_Ha"], "E_clr": v["E_clr_eq_Ha"], "curve": v["curve"],
                }
                for k, v in t1a["causal_three_arm_reciprocal_sweep"].items()
            },
        },
        "reactions": reactions,
        "scoreboard": t2["summary"]["comparator_scoreboard"],
        "causal_honesty_note": t2["summary"]["causal_honesty_note"],
        "formamide": t2["R5_Amide_Peptide_Surrogate"]["formamide_level4_torsion_631Gdp"],
        "r3d": {"k_grid": ff["k_grid"], "elements": r3d_elems},
        "atom_meta": ATOM_META,
    }


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>EXP-LP-096 (Rung 2.5) — Living Covalent Bonding &amp; CGC Explorer</title>
<style>
  :root {
    --bg: #0b1120; --panel: #111827; --border: #1e293b; --text: #e2e8f0;
    --muted: #94a3b8; --accent: #38bdf8; --good: #22c55e; --warn: #f59e0b; --bad: #ef4444;
  }
  * { box-sizing: border-box; }
  body { margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
         background: var(--bg); color: var(--text); line-height: 1.45; }
  header { padding: 18px 24px; border-bottom: 1px solid var(--border); background: #0f172a; }
  header h1 { margin: 0 0 4px 0; font-size: 1.25rem; color: #f8fafc; }
  header p { margin: 0; font-size: 0.86rem; color: var(--muted); }
  .badge { display: inline-block; padding: 2px 8px; border-radius: 999px; font-size: 0.75rem;
           font-weight: 600; background: rgba(34,197,94,0.16); color: #86efac; margin-left: 8px; }
  nav { display: flex; gap: 8px; padding: 12px 24px; border-bottom: 1px solid var(--border); flex-wrap: wrap; }
  nav button { background: var(--panel); color: var(--muted); border: 1px solid var(--border);
               padding: 8px 14px; border-radius: 8px; cursor: pointer; font-size: 0.85rem; font-weight: 600; }
  nav button.active { background: #1d4ed8; color: #fff; border-color: #3b82f6; }
  main { padding: 20px 24px; max-width: 1380px; margin: 0 auto; }
  .tab { display: none; }
  .tab.active { display: block; }
  .grid2 { display: grid; grid-template-columns: repeat(auto-fit, minmax(460px, 1fr)); gap: 16px; }
  .card { background: var(--panel); border: 1px solid var(--border); border-radius: 10px; padding: 16px; }
  .card h2 { margin: 0 0 10px 0; font-size: 1rem; color: #f1f5f9; }
  .controls { display: flex; gap: 12px; align-items: center; flex-wrap: wrap; margin-bottom: 12px; font-size: 0.85rem; }
  select, input[type=range] { background: #0f172a; color: var(--text); border: 1px solid #334155;
                              border-radius: 6px; padding: 5px 8px; }
  svg.plot { width: 100%; height: 320px; background: #090e1a; border-radius: 8px; border: 1px solid #1e293b; }
  svg.mol { width: 100%; height: 320px; background: #090e1a; border-radius: 8px; border: 1px solid #1e293b; }
  .stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 8px; margin-top: 10px; }
  .stat { background: #0f172a; border: 1px solid #1e293b; border-radius: 8px; padding: 8px 10px; }
  .stat .k { font-size: 0.72rem; color: var(--muted); text-transform: uppercase; }
  .stat .v { font-size: 0.95rem; font-weight: 700; color: #f8fafc; font-variant-numeric: tabular-nums; }
  table { width: 100%; border-collapse: collapse; font-size: 0.82rem; margin-top: 8px; }
  th, td { text-align: left; padding: 6px 8px; border-bottom: 1px solid #1e293b; font-variant-numeric: tabular-nums; }
  th { color: var(--muted); font-weight: 600; }
  .mono { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 0.78rem; word-break: break-all; }
  .note { font-size: 0.82rem; color: var(--muted); margin-top: 10px; background: #0f172a;
          border-left: 3px solid var(--accent); padding: 8px 12px; border-radius: 4px; }
</style>
</head>
<body>
<header>
  <h1>EXP-LP-096 (Rung 2.5) — Living Covalent Bonding, R3D Form Factors &amp; Coherence-Guided Chemistry
    <span class="badge" id="hdr-badge"></span>
  </h1>
  <p>Zero AI · Zero Neural Networks · Zero Fake Pixels — rendered strictly from locked R2 confirmatory receipts (commit <span class="mono" id="hdr-commit"></span>).</p>
</header>
<nav>
  <button class="active" data-tab="tab-bond">1. Covalent Ignition &amp; Pauli Wall</button>
  <button data-tab="tab-irc">2. 6-Reaction GS2 IRC &amp; Living Flux</button>
  <button data-tab="tab-r3d">3. Deliverable 1: 10-Element R3D</button>
  <button data-tab="tab-amide">4. Formamide Surrogate &amp; Provenance</button>
</nav>
<main>
  <!-- TAB 1 -->
  <section id="tab-bond" class="tab active">
    <div class="controls">
      <label>Gaussian Basis:
        <select id="sel-basis">
          <option value="6-31G(d,p)" selected>6-31G(d,p)</option>
          <option value="6-31G">6-31G</option>
          <option value="STO-3G">STO-3G</option>
        </select>
      </label>
    </div>
    <div class="grid2">
      <div class="card">
        <h2>Dual-Engine H2 Singlet vs. Triplet Potential Energy Curves</h2>
        <svg id="svg-h2-pes" class="plot" viewBox="0 0 560 320"></svg>
        <div class="stats" id="stats-t1a"></div>
      </div>
      <div class="card">
        <h2>Living Bridge Ignition K_liv(T=40) vs. Pauli Ceiling (c = 1/2) &amp; He2 CP</h2>
        <svg id="svg-h2-clr" class="plot" viewBox="0 0 560 320"></svg>
        <div class="note" id="note-he2"></div>
      </div>
    </div>
  </section>

  <!-- TAB 2 -->
  <section id="tab-irc" class="tab">
    <div class="controls">
      <label>Reaction Pathway:
        <select id="sel-rxn"></select>
      </label>
      <label>IRC Image:
        <input id="rng-img" type="range" min="0" max="10" value="5" style="width:220px;" />
        <span id="lbl-img" class="mono"></span>
      </label>
    </div>
    <div class="grid2">
      <div class="card">
        <h2>3D Molecular Geometry Along Certified GS2 IRC (Exact xyz_bohr)</h2>
        <svg id="svg-mol" class="mol" viewBox="0 0 560 320"></svg>
        <div class="stats" id="stats-rxn"></div>
      </div>
      <div class="card">
        <h2>Homogeneous Living Flux Phi_liv(s) vs. Comparators &amp; Frozen Control</h2>
        <svg id="svg-irc-flux" class="plot" viewBox="0 0 560 320"></svg>
        <div class="note" id="note-honesty"></div>
      </div>
    </div>
    <div class="card" style="margin-top:16px;">
      <h2>6-Reaction Matched Derivative-Flux Comparator Scoreboard</h2>
      <table id="tbl-scoreboard"></table>
    </div>
  </section>

  <!-- TAB 3 -->
  <section id="tab-r3d" class="tab">
    <div class="controls">
      <label>Element (10-Element R3D Set):
        <select id="sel-elem"></select>
      </label>
    </div>
    <div class="grid2">
      <div class="card">
        <h2>Normalized Debye Form Factor f_Z(k)/Z vs. WK95 Isolated-Atom Reference</h2>
        <svg id="svg-r3d-fk" class="plot" viewBox="0 0 560 320"></svg>
        <div class="stats" id="stats-r3d"></div>
      </div>
      <div class="card">
        <h2>3D Radial Electron Density 4 pi r^2 rho_3D(r) (Electrons / Angstrom)</h2>
        <svg id="svg-r3d-rho" class="plot" viewBox="0 0 560 320"></svg>
        <div class="note">Exact Ångström grids (<code>r_q_angstrom</code>, <code>w_q_angstrom</code>, <code>rho_3d_per_angstrom3</code>) satisfy 3D integral = Z and Debye form-factor reconstruction to &lt; 10<sup>-12</sup>.</div>
      </div>
    </div>
  </section>

  <!-- TAB 4 -->
  <section id="tab-amide" class="tab">
    <div class="grid2">
      <div class="card">
        <h2>Formamide Peptide-Bond Surrogate (6-31G(d,p), omega = 0 to 90 deg)</h2>
        <svg id="svg-amide" class="plot" viewBox="0 0 560 320"></svg>
        <div class="note" id="note-amide"></div>
      </div>
      <div class="card">
        <h2>12/12 Gate Status &amp; Cryptographic Provenance Receipts</h2>
        <table id="tbl-prov"></table>
      </div>
    </div>
  </section>
</main>
<script>
const DATA = __DATA_JSON__;

function el(tag, attrs, parent) {
  const n = document.createElementNS("http://www.w3.org/2000/svg", tag);
  for (const [k, v] of Object.entries(attrs || {})) n.setAttribute(k, String(v));
  if (parent) parent.appendChild(n);
  return n;
}

function drawPlot(svgId, series, opts) {
  const svg = document.getElementById(svgId);
  svg.innerHTML = "";
  const W = 560, H = 320, ml = 56, mr = 18, mt = 18, mb = 38;
  const pw = W - ml - mr, ph = H - mt - mb;
  let xmin = opts.xmin, xmax = opts.xmax, ymin = opts.ymin, ymax = opts.ymax;
  if (xmin === undefined || ymin === undefined) {
    let xs = [], ys = [];
    series.forEach(s => { xs.push(...s.x); ys.push(...s.y); });
    if (xmin === undefined) xmin = Math.min(...xs);
    if (xmax === undefined) xmax = Math.max(...xs);
    if (ymin === undefined) ymin = Math.min(...ys);
    if (ymax === undefined) ymax = Math.max(...ys);
    const pad = (ymax - ymin) * 0.08 || 0.1;
    ymin -= pad; ymax += pad;
  }
  const sx = x => ml + ((opts.logx ? (Math.log10(x) - Math.log10(xmin)) / (Math.log10(xmax) - Math.log10(xmin)) : (x - xmin) / (xmax - xmin || 1))) * pw;
  const sy = y => mt + ph - ((y - ymin) / (ymax - ymin || 1)) * ph;

  // Grid & axes
  for (let i = 0; i <= 4; i++) {
    const gy = mt + (i / 4) * ph;
    el("line", { x1: ml, y1: gy, x2: W - mr, y2: gy, stroke: "#1e293b", "stroke-width": 1 }, svg);
    const yv = ymax - (i / 4) * (ymax - ymin);
    const t = el("text", { x: ml - 6, y: gy + 4, fill: "#94a3b8", "font-size": 10, "text-anchor": "end" }, svg);
    t.textContent = Math.abs(yv) >= 100 ? yv.toFixed(0) : yv.toFixed(2);
  }
  for (let i = 0; i <= 4; i++) {
    const gx = ml + (i / 4) * pw;
    el("line", { x1: gx, y1: mt, x2: gx, y2: mt + ph, stroke: "#1e293b", "stroke-width": 1 }, svg);
    const xv = opts.logx ? Math.pow(10, Math.log10(xmin) + (i / 4) * (Math.log10(xmax) - Math.log10(xmin))) : (xmin + (i / 4) * (xmax - xmin));
    const t = el("text", { x: gx, y: H - mb + 14, fill: "#94a3b8", "font-size": 10, "text-anchor": "middle" }, svg);
    t.textContent = xv.toFixed(2);
  }
  el("rect", { x: ml, y: mt, width: pw, height: ph, fill: "none", stroke: "#334155" }, svg);
  if (opts.vline !== undefined) {
    const vx = sx(opts.vline);
    el("line", { x1: vx, y1: mt, x2: vx, y2: mt + ph, stroke: "#f8fafc", "stroke-dasharray": "4,3", "stroke-width": 1.2 }, svg);
  }
  if (opts.cursor !== undefined) {
    const cx = sx(opts.cursor);
    el("line", { x1: cx, y1: mt, x2: cx, y2: mt + ph, stroke: "#f59e0b", "stroke-width": 1.8 }, svg);
  }
  if (opts.hline !== undefined) {
    const hy = sy(opts.hline);
    el("line", { x1: ml, y1: hy, x2: W - mr, y2: hy, stroke: "#22c55e", "stroke-dasharray": "5,3", "stroke-width": 1.1 }, svg);
  }
  series.forEach(s => {
    if (s.pointsOnly) {
      s.x.forEach((xv, i) => {
        el("circle", { cx: sx(xv), cy: sy(s.y[i]), r: s.r || 3.5, fill: s.hollow ? "none" : s.color, stroke: s.color, "stroke-width": 1.5 }, svg);
      });
    } else {
      const pts = s.x.map((xv, i) => `${sx(xv).toFixed(1)},${sy(s.y[i]).toFixed(1)}`).join(" ");
      el("polyline", { points: pts, fill: "none", stroke: s.color, "stroke-width": s.lw || 2, "stroke-dasharray": s.dash || "" }, svg);
    }
  });
  // Axis labels & legend
  const xl = el("text", { x: ml + pw / 2, y: H - 6, fill: "#cbd5e1", "font-size": 11, "text-anchor": "middle" }, svg);
  xl.textContent = opts.xlabel || "";
  const yl = el("text", { x: 14, y: mt + ph / 2, fill: "#cbd5e1", "font-size": 11, "text-anchor": "middle", transform: `rotate(-90 14 ${mt + ph / 2})` }, svg);
  yl.textContent = opts.ylabel || "";
  // Compact top-right legend
  series.forEach((s, idx) => {
    if (!s.label) return;
    const lx = ml + 10 + (idx % 2) * 235, ly = mt + 14 + Math.floor(idx / 2) * 14;
    el("line", { x1: lx, y1: ly - 3, x2: lx + 16, y2: ly - 3, stroke: s.color, "stroke-width": 2.2, "stroke-dasharray": s.dash || "" }, svg);
    const lt = el("text", { x: lx + 22, y: ly, fill: "#cbd5e1", "font-size": 10 }, svg);
    lt.textContent = s.label;
  });
}

// Header
document.getElementById("hdr-badge").textContent = `${DATA.provenance.gates_passed}/${DATA.provenance.gates_total} GATES PASS`;
document.getElementById("hdr-commit").textContent = DATA.provenance.commit.slice(0, 12);

// Tab switching
document.querySelectorAll("nav button").forEach(btn => {
  btn.addEventListener("click", () => {
    document.querySelectorAll("nav button").forEach(b => b.classList.remove("active"));
    document.querySelectorAll(".tab").forEach(t => t.classList.remove("active"));
    btn.classList.add("active");
    document.getElementById(btn.dataset.tab).classList.add("active");
  });
});

// Tab 1: Bonding
function renderTab1() {
  const bn = document.getElementById("sel-basis").value;
  const g = DATA.t1a.gaussian[bn];
  const R = g.H2.map(p => p.R);
  drawPlot("svg-h2-pes", [
    { x: R, y: g.H2.map(p => p.E_FCI), color: "#38bdf8", label: `H2 Singlet FCI (${bn})` },
    { x: R, y: g.H2.map(p => p.E_RHF), color: "#93c5fd", dash: "4,3", label: "H2 RHF" },
    { x: R, y: g.H2.map(p => p.E_Trip), color: "#ef4444", dash: "6,3", label: "H2 Triplet (Pauli)" },
    { x: DATA.t1a.prolate_h2.map(p => p.R), y: DATA.t1a.prolate_h2.map(p => p.E_CI), color: "#facc15", pointsOnly: true, r: 4, label: "Prolate FEM-DVR CI" },
  ], { xlabel: "Internuclear Distance R (bohr)", ylabel: "Energy E (Ha)", xmin: 0.5, xmax: 6.1, ymin: -1.25, ymax: -0.4 });

  drawPlot("svg-h2-clr", [
    { x: R, y: g.H2.map(p => p.c_s), color: "#38bdf8", label: "c_AB: H2 Singlet" },
    { x: R, y: g.H2.map(p => p.K_s / 2.2), color: "#a855f7", label: "K_liv(T=40)/2.2: H2 Singlet" },
    { x: R, y: g.H2.map(p => p.c_t), color: "#ef4444", dash: "5,3", label: "c_AB: H2 Triplet (<0.5)" },
    { x: g.He2.map(p => p.R), y: g.He2.map(p => p.c), color: "#f59e0b", dash: "2,2", label: "c_AB: He2 (<0.5)" },
  ], { xlabel: "Internuclear Distance R (bohr)", ylabel: "Alignment c_AB / Scaled K_liv", xmin: 0.5, xmax: 6.1, ymin: -0.05, ymax: 1.15, hline: 2.0 / 3.0 });

  const pk = DATA.t1a.pachucki, pl = DATA.t1a.pauli;
  document.getElementById("stats-t1a").innerHTML = [
    ["Prolate H2 CI", `${pk.E_CI_best_prolate.toFixed(6)} Ha`],
    ["vs Pachucki Exact", `+${(pk.diff_vs_Pachucki_Ha * 1e3).toFixed(3)} mHa`],
    ["He2 min CP dE", `+${(pl.He2_min_CP_dE_all_R_all_bases_Ha * 1e6).toFixed(2)} uHa`],
    ["He2 Prolate matched", `+${(pl.He2_min_prolate_matched_subspace_dE_Ha * 1e6).toFixed(2)} uHa`],
  ].map(([k, v]) => `<div class="stat"><div class="k">${k}</div><div class="v">${v}</div></div>`).join("");
  document.getElementById("note-he2").textContent = pl.hf_exchange_scope_note;
}
document.getElementById("sel-basis").addEventListener("change", renderTab1);
renderTab1();

// Tab 2: Reactions & GS2 IRC
const selRxn = document.getElementById("sel-rxn");
DATA.reactions.forEach((r, i) => {
  const o = document.createElement("option");
  o.value = String(i); o.textContent = r.label;
  selRxn.appendChild(o);
});
function renderTab2() {
  const rxn = DATA.reactions[Number(selRxn.value)];
  const rng = document.getElementById("rng-img");
  rng.max = String(rxn.images.length - 1);
  if (Number(rng.value) >= rxn.images.length) rng.value = String(Math.floor(rxn.images.length / 2));
  const idx = Number(rng.value);
  const img = rxn.images[idx];
  document.getElementById("lbl-img").textContent = `idx=${idx}/${rxn.images.length - 1} | s=${img.s.toFixed(3)} | dE=${img.dE.toFixed(2)} kcal`;

  // Render exact xyz_bohr in 3D isometric-like projection
  const svg = document.getElementById("svg-mol");
  svg.innerHTML = "";
  const xyz = img.xyz;
  const cx0 = xyz.reduce((a, p) => a + p[0], 0) / xyz.length;
  const cy0 = xyz.reduce((a, p) => a + p[1], 0) / xyz.length;
  const cz0 = xyz.reduce((a, p) => a + p[2], 0) / xyz.length;
  const proj = xyz.map((p, i) => {
    const x = p[0] - cx0, y = p[1] - cy0, z = p[2] - cz0;
    // Rotate slightly for clear 3D depth on planar/collinear systems
    const px = 0.88 * x + 0.42 * z;
    const py = 0.88 * y - 0.25 * z + 0.15 * x;
    const pz = -0.35 * x + 0.85 * z;
    return { i, px, py, pz, Z: rxn.Z[i] };
  });
  const span = Math.max(2.8, ...proj.map(p => Math.max(Math.abs(p.px), Math.abs(p.py)))) * 1.35;
  const scale = 125 / span;
  const mapX = v => 280 + v * scale, mapY = v => 160 - v * scale;

  // Draw bonds (distance < 3.6 bohr) + highlight breaking/forming pairs
  const pb = rxn.pair_break, pf = rxn.pair_form;
  for (let i = 0; i < xyz.length; i++) {
    for (let j = i + 1; j < xyz.length; j++) {
      const dx = xyz[i][0] - xyz[j][0], dy = xyz[i][1] - xyz[j][1], dz = xyz[i][2] - xyz[j][2];
      const dist = Math.hypot(dx, dy, dz);
      const isB = (i === pb[0] && j === pb[1]) || (i === pb[1] && j === pb[0]);
      const isF = (i === pf[0] && j === pf[1]) || (i === pf[1] && j === pf[0]);
      if (isB || isF || dist < 3.4) {
        const col = isB ? "#ef4444" : (isF ? "#22c55e" : "#64748b");
        const w = (isB || isF) ? 3.5 : 2.0;
        const dash = (isB || isF) ? "5,3" : "";
        el("line", { x1: mapX(proj[i].px), y1: mapY(proj[i].py), x2: mapX(proj[j].px), y2: mapY(proj[j].py),
                     stroke: col, "stroke-width": w, "stroke-dasharray": dash }, svg);
      }
    }
  }
  [...proj].sort((a, b) => a.pz - b.pz).forEach(p => {
    const m = DATA.atom_meta[p.Z] || { sym: String(p.Z), color: "#94a3b8", r: 10 };
    el("circle", { cx: mapX(p.px), cy: mapY(p.py), r: m.r, fill: m.color, stroke: "#0f172a", "stroke-width": 1.5 }, svg);
    const t = el("text", { x: mapX(p.px), y: mapY(p.py) + 3.5, fill: p.Z === 1 ? "#0f172a" : "#fff", "font-size": 9, "font-weight": "700", "text-anchor": "middle" }, svg);
    t.textContent = m.sym;
  });

  // Flux plot
  const sArr = rxn.images.map(p => p.s);
  const norm = arr => { const m = Math.max(...arr, 1e-9); return arr.map(v => v / m); };
  const sers = [
    { x: sArr, y: norm(rxn.images.map(p => p.phi_liv)), color: "#38bdf8", label: "Phi_liv (Living CLR)" },
    { x: sArr, y: norm(rxn.images.map(p => p.phi_inst)), color: "#22c55e", dash: "4,3", label: "Phi_inst (K_*)" },
    { x: sArr, y: norm(rxn.images.map(p => p.phi_bw)), color: "#f59e0b", dash: "2,2", label: "Phi_raw (B^W)" },
    { x: sArr, y: rxn.images.map(p => p.phi_frz), color: "#94a3b8", dash: "6,3", label: "Frozen (Phi === 0)" },
  ];
  if (rxn.images[0].W6 !== null) {
    sers.push({ x: sArr, y: norm(rxn.images.map(p => p.W6)), color: "#c084fc", label: "|W6| 6-cycle (norm)" });
  }
  drawPlot("svg-irc-flux", sers, { xlabel: "Mass-Weighted IRC s (amu^1/2 bohr)", ylabel: "Normalized Flux", ymin: -0.05, ymax: 1.25, vline: 0.0, cursor: img.s });

  document.getElementById("stats-rxn").innerHTML = [
    ["GS2 min cos", `${rxn.min_cos.toFixed(4)} (${rxn.n_rev} rev)`],
    ["dE Drop (R/P)", `${rxn.dE_r.toFixed(1)} / ${rxn.dE_p.toFixed(1)} kcal`],
    ["K_break / K_form", `${img.K_b.toFixed(3)} / ${img.K_f.toFixed(3)}`],
    ["Hyst tau=500 / 20", `${rxn.hyst_500.toFixed(3)} / ${rxn.hyst_20.toFixed(2)}`],
  ].map(([k, v]) => `<div class="stat"><div class="k">${k}</div><div class="v">${v}</div></div>`).join("");
  document.getElementById("note-honesty").textContent = DATA.causal_honesty_note;
}
selRxn.addEventListener("change", () => {
  const rxn = DATA.reactions[Number(selRxn.value)];
  document.getElementById("rng-img").value = String(Math.floor(rxn.images.length / 2));
  renderTab2();
});
document.getElementById("rng-img").addEventListener("input", renderTab2);
renderTab2();

// Scoreboard table
const sbRows = Object.entries(DATA.scoreboard).map(([k, v]) => {
  if (v.beats_shuffled_count === undefined) {
    return `<tr><td class="mono">${k}</td><td>—</td><td>—</td><td>max=${v.max_phi_all_6.toExponential(2)} (${v.note})</td></tr>`;
  }
  return `<tr><td class="mono">${k}</td><td>${v.beats_shuffled_count}/6</td><td>${v.beats_smooth_block_count}/6</td><td>${v.mean_abs_s_peak.toFixed(4)}</td></tr>`;
}).join("");
document.getElementById("tbl-scoreboard").innerHTML = `<thead><tr><th>Observable</th><th>Beats Shuffled</th><th>Beats Smooth-Block</th><th>Mean |s_peak|</th></tr></thead><tbody>${sbRows}</tbody>`;

// Tab 3: R3D
const selElem = document.getElementById("sel-elem");
Object.values(DATA.r3d.elements).forEach(e => {
  const o = document.createElement("option");
  o.value = String(e.Z); o.textContent = `${e.symbol} (Z = ${e.Z})`;
  selElem.appendChild(o);
});
function renderTab3() {
  const e = DATA.r3d.elements[selElem.value];
  const k = DATA.r3d.k_grid;
  drawPlot("svg-r3d-fk", [
    { x: k, y: e.f_k.map(v => v / e.Z), color: "#38bdf8", label: `LP-096 Living f_${e.symbol}(k)/Z` },
    { x: k, y: e.wk95_f_k.map(v => v / e.Z), color: "#f59e0b", pointsOnly: true, hollow: true, r: 3.5, label: "WK95 Isolated-Atom Ref" },
  ], { xlabel: "Momentum Transfer k (Angstrom^-1)", ylabel: "f_Z(k) / Z", logx: true, xmin: 0.28, xmax: 6.3, ymin: 0.0, ymax: 1.08 });

  drawPlot("svg-r3d-rho", [
    { x: e.r_A, y: e.rad_4pir2_rho, color: "#22c55e", label: `4 pi r^2 rho_3D(r) (${e.symbol})` },
  ], { xlabel: "Radius r (Angstrom)", ylabel: "Radial Density (e / Angstrom)", xmin: 0.0, xmax: 4.5 });

  document.getElementById("stats-r3d").innerHTML = [
    ["Element", `${e.symbol} (Z=${e.Z})`],
    ["f_Z(0) Error", Math.abs(e.f_0 - e.Z).toExponential(2)],
    ["3D A Recon Err", e.recon_err.toExponential(2)],
    ["Max |Diff| vs WK95", e.wk95_max_abs_diff.toFixed(5)],
  ].map(([k, v]) => `<div class="stat"><div class="k">${k}</div><div class="v">${v}</div></div>`).join("");
}
selElem.addEventListener("change", renderTab3);
renderTab3();

// Tab 4: Formamide & Provenance
const scan = DATA.formamide.scan;
const om = scan.map(p => p.omega_deg);
drawPlot("svg-amide", [
  { x: om, y: scan.map(p => p.dE_rot_kcal / 25.0), color: "#ef4444", label: "dE_rot(omega) / 25 kcal/mol" },
  { x: om, y: scan.map(p => p.b_pi_pz_sv1_CN), color: "#38bdf8", label: "Out-of-plane C(p_z)-N(p_z) sv1" },
  { x: om, y: scan.map(p => p.b2_sv2_proxy_CN), color: "#a855f7", dash: "4,3", label: "sigma_2(D_CN) pi-proxy" },
  { x: om, y: scan.map(p => p.b1_sv1_CN), color: "#22c55e", dash: "6,3", label: "sigma_1(D_CN) sigma-bond" },
], { xlabel: "Amide Dihedral omega (deg)", ylabel: "Normalized Barrier / Singular Value", xmin: 0, xmax: 90, ymin: 0.0, ymax: 1.15 });
document.getElementById("note-amide").textContent = DATA.formamide.channel_labeling_note;

const p = DATA.provenance;
const provRows = [
  ["Foundation Commit", p.commit],
  ["Mode", p.mode],
  ["C99 Kernel SHA-256", p.c99_sha256],
  ["Results JSON SHA-256", p.results_sha256],
  ["Deliverable 1 R3D SHA-256", p.r3d_ff_sha256],
  ["Figure 103 SHA-256", p.fig103_sha256],
  ...Object.entries(p.gates).map(([k, v]) => [k, v ? "PASS" : "FAIL"]),
].map(([k, v]) => `<tr><td>${k}</td><td class="mono">${v}</td></tr>`).join("");
document.getElementById("tbl-prov").innerHTML = `<thead><tr><th>Field / Gate</th><th>Value / Status</th></tr></thead><tbody>${provRows}</tbody>`;
</script>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Build EXP-LP-096 zero-fake-pixels interactive HTML visualizer")
    script_dir = Path(__file__).resolve().parent
    parser.add_argument("--results", type=Path, default=script_dir / "results" / "exp_lp096_results.json")
    parser.add_argument("--r3d-ff", type=Path, default=script_dir / "results" / "exp_lp096_r3d_10elem_form_factors.json")
    parser.add_argument("--out", type=Path, default=script_dir / "figures" / "exp_lp096_covalent_cgc_visualizer.html")
    args = parser.parse_args()

    res_bytes = args.results.read_bytes()
    ff_bytes = args.r3d_ff.read_bytes()
    res_sha = hashlib.sha256(res_bytes).hexdigest()
    ff_sha = hashlib.sha256(ff_bytes).hexdigest()
    res = json.loads(res_bytes.decode("utf-8"))
    ff = json.loads(ff_bytes.decode("utf-8"))

    bundle = extract_bundle(res, ff, res_sha, ff_sha)
    data_json = json.dumps(bundle, allow_nan=False, separators=(",", ":"))
    html = HTML_TEMPLATE.replace("__DATA_JSON__", data_json)
    assert "/Users/" not in html, "Host path leak detected in generated HTML!"
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(html, encoding="utf-8")
    out_sha = hashlib.sha256(args.out.read_bytes()).hexdigest()
    print(f"Generated {args.out.name} ({len(html)} bytes) | SHA-256: {out_sha}")


if __name__ == "__main__":
    main()
