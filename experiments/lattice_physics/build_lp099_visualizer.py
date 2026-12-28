#!/usr/bin/env python3
"""
Build zero-fake-pixels interactive 3D HTML protein folding visualizer directly from
EXP-LP-099 confirmatory JSON receipts (experiments/lattice_physics/results/exp_lp099_results.json).

Every 3D C_alpha coordinate, energy F(t), RMSD(t), supercritical CliffordCLR contact (i, j, K_ij),
and experimental RCSB PDB overlay is embedded verbatim from the audited C99 simulation receipts
(zero external CDNs, zero synthetic interpolation, zero workstation path leaks).
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

SCRIPT_PATH = Path(__file__).resolve()
RESULTS_PATH = SCRIPT_PATH.parent / "results" / "exp_lp099_results.json"
OUT_HTML = SCRIPT_PATH.parent / "results" / "exp_lp099_protein_folding_visualizer.html"

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>EXP-LP-099 — Zero-NN Living Clifford-Rotor Real PDB Protein Folding</title>
<style>
  :root {
    --bg: #0b101b;
    --panel: #131b2e;
    --border: #253352;
    --text: #e6eefc;
    --muted: #93a7c8;
    --cyan: #38bdf8;
    --amber: #f59e0b;
    --rose: #f43f5e;
    --emerald: #10b981;
    --violet: #a78bfa;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; padding: 16px;
    background: var(--bg); color: var(--text);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  }
  .header {
    display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between;
    border-bottom: 1px solid var(--border); padding-bottom: 10px; margin-bottom: 14px; gap: 10px;
  }
  .header h1 { margin: 0; font-size: 1.25rem; letter-spacing: 0.2px; }
  .badge {
    display: inline-block; padding: 3px 9px; border-radius: 999px; font-size: 0.75rem; font-weight: 600;
    background: rgba(16, 185, 129, 0.16); color: var(--emerald); border: 1px solid rgba(16, 185, 129, 0.4);
  }
  .grid {
    display: grid; grid-template-columns: 300px 1fr 330px; gap: 14px; align-items: start;
  }
  @media (max-width: 1120px) { .grid { grid-template-columns: 1fr; } }
  .card {
    background: var(--panel); border: 1px solid var(--border); border-radius: 10px; padding: 12px;
  }
  .card h2 {
    margin: 0 0 10px 0; font-size: 0.9rem; color: var(--cyan); text-transform: uppercase; letter-spacing: 0.6px;
  }
  label { display: block; font-size: 0.78rem; color: var(--muted); margin: 8px 0 4px 0; }
  select, button, input[type="range"] { width: 100%; }
  select, button {
    background: #1b2742; color: var(--text); border: 1px solid var(--border);
    border-radius: 6px; padding: 7px 9px; font-size: 0.85rem; cursor: pointer;
  }
  button:hover { background: #233356; }
  .btn-row { display: flex; gap: 8px; margin-top: 8px; }
  .btn-row button { flex: 1; }
  .toggle-row { display: flex; gap: 10px; margin-top: 8px; font-size: 0.8rem; color: var(--muted); flex-wrap: wrap; }
  .toggle-row label { display: flex; align-items: center; gap: 5px; margin: 0; cursor: pointer; }
  .toggle-row input { width: auto; }
  canvas#view3d {
    width: 100%; height: 520px; display: block; background: radial-gradient(circle at 50% 45%, #16223b 0%, #0a0f1a 100%);
    border-radius: 8px; border: 1px solid var(--border); cursor: grab;
  }
  canvas#view3d:active { cursor: grabbing; }
  canvas.spark {
    width: 100%; height: 115px; display: block; background: #0d1424;
    border-radius: 6px; border: 1px solid var(--border); margin-top: 6px;
  }
  .stat-grid {
    display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-top: 8px;
  }
  .stat {
    background: #0d1424; border: 1px solid var(--border); border-radius: 7px; padding: 7px 9px;
  }
  .stat .k { font-size: 0.7rem; color: var(--muted); text-transform: uppercase; }
  .stat .v { font-size: 1.0rem; font-weight: 700; margin-top: 2px; }
  .legend {
    display: flex; flex-wrap: wrap; gap: 10px; font-size: 0.74rem; color: var(--muted); margin-top: 8px;
  }
  .dot { display: inline-block; width: 9px; height: 9px; border-radius: 50%; margin-right: 4px; vertical-align: middle; }
  .seq-box {
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 0.74rem;
    background: #0d1424; border: 1px solid var(--border); border-radius: 6px; padding: 6px 8px;
    word-break: break-all; color: #cbd5e1; margin-top: 6px;
  }
  .receipt {
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 0.69rem;
    color: var(--muted); margin-top: 10px; line-height: 1.45;
  }
</style>
</head>
<body>
<div class="header">
  <div>
    <h1>EXP-LP-099 (Rung 3.0) — Deterministic Zero-NN Living Clifford-Rotor Protein Folding</h1>
    <div style="font-size:0.8rem;color:var(--muted);margin-top:3px;">
      Real RCSB PDB experimental folds · Exact Cl<sup>+</sup>(3,0) ≅ ℍ / Spin(3) rotors · Coupled Living U(1) CliffordCLR (dK/dt ≠ 0) vs. Frozen (dK/dt = 0) · Zero Native-Contact Cheating
    </div>
  </div>
  <span class="badge" id="gateBadge">Loading receipts…</span>
</div>

<div class="grid">
  <div class="card">
    <h2>Experiment Controls</h2>
    <label for="pdbSelect">Experimental RCSB PDB Target</label>
    <select id="pdbSelect"></select>

    <label for="trackSelect">Trajectory Track</label>
    <select id="trackSelect">
      <option value="t1_native">T1A: Native-Basin Living Relaxation</option>
      <option value="t2_living">T2: Blind Ab-Initio — Living (dK/dt ≠ 0)</option>
      <option value="t2_frozen">T2: Blind Ab-Initio — Frozen-Hi (dK/dt = 0)</option>
      <option value="t3a_living">T3A: Kinetic-Trap Suppression — Living (dK/dt ≠ 0)</option>
      <option value="t3a_frozen">T3A: Kinetic-Trap Fixed-K — Frozen-Hi (dK/dt = 0)</option>
    </select>

    <label for="frameSlider">Trajectory Frame: <span id="frameLabel">0 / 0</span></label>
    <input type="range" id="frameSlider" min="0" max="0" value="0" />

    <div class="btn-row">
      <button id="playBtn">Play</button>
      <button id="resetViewBtn">Reset 3D</button>
    </div>

    <div class="toggle-row">
      <label><input type="checkbox" id="chkGhost" checked /> PDB Native Ghost</label>
      <label><input type="checkbox" id="chkContacts" checked /> Supercritical Contacts</label>
      <label><input type="checkbox" id="chkLabels" /> Residue Labels</label>
    </div>

    <div class="seq-box" id="seqBox"></div>

    <div class="legend">
      <span><i class="dot" style="background:#94a3b8"></i>Experimental PDB</span>
      <span><i class="dot" style="background:#38bdf8"></i>H-bond (CLR)</span>
      <span><i class="dot" style="background:#f59e0b"></i>Hydrophobic Core</span>
      <span><i class="dot" style="background:#ec4899"></i>Salt Bridge</span>
      <span><i class="dot" style="background:#fde047"></i>Cys–Cys Disulfide</span>
    </div>

    <div class="receipt" id="receiptBox"></div>
  </div>

  <div class="card">
    <h2 id="viewTitle">3D Backbone & Living Contact Network (Drag to Orbit · Scroll to Zoom)</h2>
    <canvas id="view3d" width="900" height="580"></canvas>
    <div style="display:flex;justify-content:space-between;font-size:0.75rem;color:var(--muted);margin-top:6px;">
      <span>Color gradient: N-terminus (blue) → C-terminus (coral)</span>
      <span id="frameInfo">Frame telemetry</span>
    </div>
  </div>

  <div class="card">
    <h2>Live Frame & Track Telemetry</h2>
    <div class="stat-grid">
      <div class="stat"><div class="k">Frame Cα-RMSD</div><div class="v" id="stRmsd">—</div></div>
      <div class="stat"><div class="k">Frame Metric</div><div class="v" id="stMetric">—</div></div>
      <div class="stat"><div class="k">T1A Native RMSD</div><div class="v" id="stT1Rmsd">—</div></div>
      <div class="stat"><div class="k">T1B Funnel Z</div><div class="v" id="stT1Z">—</div></div>
      <div class="stat"><div class="k">T2 Living Best / Med</div><div class="v" id="stT2Liv">—</div></div>
      <div class="stat"><div class="k">T2 Frozen-Hi Best / Med</div><div class="v" id="stT2Frz">—</div></div>
      <div class="stat"><div class="k">T2 Living E-Sel / n_sup</div><div class="v" id="stT2LivEsel">—</div></div>
      <div class="stat"><div class="k">T2 Frozen-Hi E-Sel / n_sup</div><div class="v" id="stT2FrzEsel">—</div></div>
    </div>

    <label style="margin-top:12px;">Cα-RMSD Trajectory (Å)</label>
    <canvas class="spark" id="sparkRmsd" width="320" height="115"></canvas>

    <label style="margin-top:10px;" id="spark2Label">Coupled Free Energy F(t) or Trap Barrier B(t)</label>
    <canvas class="spark" id="sparkVal" width="320" height="115"></canvas>
  </div>
</div>

<script>
const DATA = __EMBEDDED_JSON__;

const pdbSelect = document.getElementById("pdbSelect");
const trackSelect = document.getElementById("trackSelect");
const frameSlider = document.getElementById("frameSlider");
const frameLabel = document.getElementById("frameLabel");
const playBtn = document.getElementById("playBtn");
const resetViewBtn = document.getElementById("resetViewBtn");
const chkGhost = document.getElementById("chkGhost");
const chkContacts = document.getElementById("chkContacts");
const chkLabels = document.getElementById("chkLabels");
const canvas = document.getElementById("view3d");
const ctx = canvas.getContext("2d");

let yaw = 0.55, pitch = 0.32, zoom = 1.0;
let dragging = false, lastX = 0, lastY = 0;
let playing = false, playTimer = null;

function initUI() {
  document.getElementById("gateBadge").textContent =
    `${DATA.gates_passed}/${DATA.gates_total} GATES PASS · ZERO NN / ZERO GŌ`;
  for (const pid of DATA.primary_pdbs) {
    const p = DATA.proteins[pid];
    const opt = document.createElement("option");
    opt.value = pid;
    opt.textContent = `${p.pdb_id} — ${p.name} (N=${p.N}, ${p.fold})`;
    pdbSelect.appendChild(opt);
  }
  document.getElementById("receiptBox").innerHTML =
    `<b>Provenance (Zero Fake Pixels):</b><br/>` +
    `Git HEAD: ${DATA.provenance.git_head.slice(0, 12)} (dirty=${DATA.provenance.git_worktree_dirty})<br/>` +
    `C99 SHA256: ${DATA.provenance.c99_source_sha256.slice(0, 16)}…<br/>` +
    `PDB SHA256: ${DATA.provenance.pdb_dataset_sums_sha256.slice(0, 16)}…<br/>` +
    `JSON SHA256: ${DATA.results_sha256.slice(0, 16)}…<br/>` +
    `Notes: Evolved K exported directly from C99; T3A tracks endpoint subcritical suppression; T2 engagement is pooled cold-replica.`;
  onSelectionChange();
}

function getActiveTrack() {
  const pid = pdbSelect.value;
  const p = DATA.proteins[pid];
  let tr = trackSelect.value;
  if ((tr === "t3a_living" || tr === "t3a_frozen") && !p.tracks[tr]) {
    tr = "t1_native";
    trackSelect.value = tr;
  }
  return { pid, p, tr, track: p.tracks[tr] };
}

function onSelectionChange() {
  const { p, tr, track } = getActiveTrack();
  for (const opt of trackSelect.options) {
    if (opt.value.startsWith("t3a_")) opt.disabled = !p.tracks[opt.value];
  }
  const nf = track.frames.length;
  frameSlider.max = Math.max(0, nf - 1);
  frameSlider.value = Math.max(0, nf - 1);
  document.getElementById("seqBox").textContent = `${p.pdb_id} (${p.N} res, ${p.method}): ${p.seq}`;
  document.getElementById("stT1Rmsd").textContent = `${p.summary.t1_rmsd.toFixed(2)} Å (TM ${p.summary.t1_tm.toFixed(2)})`;
  document.getElementById("stT1Z").textContent = `${p.summary.t1_z.toFixed(2)}σ (#${p.summary.t1_rank}/33)`;
  document.getElementById("stT2Liv").textContent = `${p.summary.t2_liv_best.toFixed(2)} / ${p.summary.t2_liv_med.toFixed(2)} Å`;
  document.getElementById("stT2Frz").textContent = `${p.summary.t2_frz_best.toFixed(2)} / ${p.summary.t2_frz_med.toFixed(2)} Å`;
  document.getElementById("stT2LivEsel").textContent = `${p.summary.t2_liv_esel.toFixed(2)} Å (n=${p.summary.t2_liv_nsup.toFixed(1)})`;
  document.getElementById("stT2FrzEsel").textContent = `${p.summary.t2_frz_esel.toFixed(2)} Å (jam=${p.summary.t2_frz_nsup.toFixed(1)})`;
  document.getElementById("spark2Label").textContent =
    tr.startsWith("t3a_") ? "Subcritical Trap Unbinding Barrier B_trap(t) (kcal/mol)" : "Coupled Free Energy F(t) (kcal/mol)";
  render();
}

function project(pt, cx, cy, scale, maxR) {
  const cyaw = Math.cos(yaw), syaw = Math.sin(yaw);
  const cp = Math.cos(pitch), sp = Math.sin(pitch);
  const x1 = pt[0] * cyaw - pt[2] * syaw;
  const z1 = pt[0] * syaw + pt[2] * cyaw;
  const y2 = pt[1] * cp - z1 * sp;
  const z2 = pt[1] * sp + z1 * cp;
  const camDist = Math.max(45.0, 3.2 * maxR);
  const persp = camDist / (camDist - z2);
  return { x: cx + x1 * scale * persp, y: cy - y2 * scale * persp, z: z2, s: persp };
}

function rainbow(t) {
  const h = 215 - 205 * t;
  return `hsl(${h.toFixed(0)}, 88%, 60%)`;
}

function drawSpark(id, ys, curIdx, color, zeroLine) {
  const c = document.getElementById(id);
  const g = c.getContext("2d");
  const W = c.width, H = c.height;
  g.clearRect(0, 0, W, H);
  if (!ys || ys.length < 2) return;
  const padL = 40, padR = 10, padT = 10, padB = 18;
  let ymin = Math.min(...ys), ymax = Math.max(...ys);
  if (zeroLine) ymin = Math.min(ymin, 0);
  if (Math.abs(ymax - ymin) < 1e-6) { ymin -= 1; ymax += 1; }
  const sx = i => padL + (i / (ys.length - 1)) * (W - padL - padR);
  const sy = v => H - padB - ((v - ymin) / (ymax - ymin)) * (H - padT - padB);

  g.strokeStyle = "#22304f"; g.lineWidth = 1;
  g.beginPath(); g.moveTo(padL, padT); g.lineTo(padL, H - padB); g.lineTo(W - padR, H - padB); g.stroke();
  g.fillStyle = "#93a7c8"; g.font = "10px monospace";
  g.fillText(ymax.toFixed(1), 3, padT + 8);
  g.fillText(ymin.toFixed(1), 3, H - padB);

  g.strokeStyle = color; g.lineWidth = 2;
  g.beginPath();
  ys.forEach((v, i) => { if (i === 0) g.moveTo(sx(i), sy(v)); else g.lineTo(sx(i), sy(v)); });
  g.stroke();

  const px = sx(curIdx), py = sy(ys[curIdx]);
  g.fillStyle = "#ffffff"; g.beginPath(); g.arc(px, py, 3.8, 0, 2*Math.PI); g.fill();
}

function render() {
  const { p, tr, track } = getActiveTrack();
  const fi = parseInt(frameSlider.value, 10) || 0;
  const fr = track.frames[fi];
  frameLabel.textContent = `${fi + 1} / ${track.frames.length}`;
  document.getElementById("stRmsd").textContent = `${fr.rmsd.toFixed(2)} Å`;
  const phaseTag = fr.phase ? ` [${fr.phase}]` : "";
  if (tr.startsWith("t3a_")) {
    document.getElementById("stMetric").textContent = `B=${fr.B_trap.toFixed(2)} | K=${fr.K_trap.toFixed(3)}`;
    document.getElementById("frameInfo").textContent = `Trap barrier B=${fr.B_trap.toFixed(2)} kcal/mol · ⟨K_trap⟩=${fr.K_trap.toFixed(3)}${phaseTag}`;
  } else {
    document.getElementById("stMetric").textContent = `F=${fr.E.toFixed(1)} | n_sup=${fr.n_sup}`;
    document.getElementById("frameInfo").textContent = `Free energy F=${fr.E.toFixed(2)} kcal/mol · Evolved supercritical contacts=${fr.n_sup}${phaseTag}`;
  }

  const W = canvas.width, H = canvas.height;
  ctx.clearRect(0, 0, W, H);
  const coords = fr.ca;
  const nat = p.native_ca;
  let maxR = 8.0;
  for (const pt of nat) maxR = Math.max(maxR, Math.hypot(pt[0], pt[1], pt[2]));
  for (const pt of coords) maxR = Math.max(maxR, Math.hypot(pt[0], pt[1], pt[2]));
  const scale = (Math.min(W, H) * 0.37 / maxR) * zoom;
  const cx = W * 0.5, cy = H * 0.52;

  const pNat = nat.map(pt => project(pt, cx, cy, scale, maxR));
  const pCur = coords.map(pt => project(pt, cx, cy, scale, maxR));

  // 1. Experimental RCSB PDB Ghost Backbone
  if (chkGhost.checked) {
    ctx.save();
    ctx.strokeStyle = "rgba(148, 163, 184, 0.38)";
    ctx.lineWidth = 3.0;
    ctx.setLineDash([5, 4]);
    ctx.beginPath();
    pNat.forEach((q, i) => { if (i === 0) ctx.moveTo(q.x, q.y); else ctx.lineTo(q.x, q.y); });
    ctx.stroke();
    ctx.setLineDash([]);
    for (const q of pNat) {
      ctx.fillStyle = "rgba(148, 163, 184, 0.35)";
      ctx.beginPath(); ctx.arc(q.x, q.y, 2.5 * q.s, 0, 2*Math.PI); ctx.fill();
    }
    ctx.restore();
  }

  // 2. Supercritical CliffordCLR Contact Arcs (on final frame or T1)
  if (chkContacts.checked && track.contacts && fi === track.frames.length - 1) {
    const kindColor = ["#38bdf8", "#f59e0b", "#ec4899", "#fde047"];
    ctx.save();
    for (const c of track.contacts) {
      const a = pCur[c.i], b = pCur[c.j];
      if (!a || !b) continue;
      ctx.strokeStyle = kindColor[c.kind] || "#38bdf8";
      ctx.globalAlpha = Math.min(0.85, 0.25 + 0.30 * c.K);
      ctx.lineWidth = Math.min(3.2, 1.0 + 0.8 * c.K);
      ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
    }
    ctx.restore();
  }

  // 3. Depth-sorted Backbone Segments & C_alpha Beads
  const segs = [];
  for (let i = 0; i < pCur.length - 1; ++i) {
    segs.push({ i, z: 0.5 * (pCur[i].z + pCur[i+1].z) });
  }
  segs.sort((a, b) => a.z - b.z);
  for (const s of segs) {
    const a = pCur[s.i], b = pCur[s.i + 1];
    ctx.strokeStyle = rainbow(s.i / Math.max(1, pCur.length - 1));
    ctx.lineWidth = 4.2 * 0.5 * (a.s + b.s);
    ctx.lineCap = "round";
    ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
  }
  const beads = pCur.map((q, i) => ({ q, i })).sort((a, b) => a.q.z - b.q.z);
  for (const b of beads) {
    const t = b.i / Math.max(1, pCur.length - 1);
    ctx.fillStyle = rainbow(t);
    ctx.beginPath(); ctx.arc(b.q.x, b.q.y, 5.2 * b.q.s, 0, 2*Math.PI); ctx.fill();
    ctx.strokeStyle = "#0b101b"; ctx.lineWidth = 1.2; ctx.stroke();
    if (chkLabels.checked) {
      ctx.fillStyle = "#e2e8f0"; ctx.font = "10px monospace";
      ctx.fillText(`${p.seq[b.i]}${b.i+1}`, b.q.x + 6, b.q.y - 4);
    }
  }

  // 4. Synchronized Sparklines
  drawSpark("sparkRmsd", track.frames.map(f => f.rmsd), fi, "#38bdf8", true);
  const vals = tr.startsWith("t3a_") ? track.frames.map(f => f.B_trap) : track.frames.map(f => f.E);
  drawSpark("sparkVal", vals, fi, tr.startsWith("t3a_") ? "#f43f5e" : "#10b981", tr.startsWith("t3a_"));
}

canvas.addEventListener("mousedown", e => { dragging = true; lastX = e.clientX; lastY = e.clientY; });
window.addEventListener("mouseup", () => { dragging = false; });
window.addEventListener("mousemove", e => {
  if (!dragging) return;
  yaw += (e.clientX - lastX) * 0.008;
  pitch = Math.max(-1.45, Math.min(1.45, pitch + (e.clientY - lastY) * 0.008));
  lastX = e.clientX; lastY = e.clientY;
  render();
});
canvas.addEventListener("wheel", e => {
  e.preventDefault();
  zoom = Math.max(0.45, Math.min(2.8, zoom * (e.deltaY > 0 ? 0.92 : 1.09)));
  render();
}, { passive: false });

pdbSelect.addEventListener("change", onSelectionChange);
trackSelect.addEventListener("change", onSelectionChange);
frameSlider.addEventListener("input", render);
chkGhost.addEventListener("change", render);
chkContacts.addEventListener("change", render);
chkLabels.addEventListener("change", render);
resetViewBtn.addEventListener("click", () => { yaw = 0.55; pitch = 0.32; zoom = 1.0; render(); });
playBtn.addEventListener("click", () => {
  playing = !playing;
  playBtn.textContent = playing ? "Pause" : "Play";
  if (playing) {
    if (parseInt(frameSlider.value, 10) >= parseInt(frameSlider.max, 10)) frameSlider.value = 0;
    playTimer = setInterval(() => {
      let v = parseInt(frameSlider.value, 10) + 1;
      if (v > parseInt(frameSlider.max, 10)) v = 0;
      frameSlider.value = v;
      render();
    }, 260);
  } else if (playTimer) {
    clearInterval(playTimer);
  }
});

initUI();
</script>
</body>
</html>
"""


def main() -> None:
    raw_bytes = RESULTS_PATH.read_bytes()
    results_sha = hashlib.sha256(raw_bytes).hexdigest()
    res = json.loads(raw_bytes.decode("utf-8"))

    primary_pdbs = ["1le1", "1l2y", "1fsd", "1vii", "1crn", "1pgb"]
    proteins = {}
    for pid in primary_pdbs:
        t1 = res["T1_native_and_funnel"][pid]
        t2_sum = res["T2_blind_ab_initio"]["summary"][pid]
        t2_vis = res["T2_blind_ab_initio"]["vis_trajectories"][pid]
        tracks = {
            "t1_native": {
                "frames": t1["native_relax_frames"],
                "contacts": t1["native_living_contacts"],
            },
            "t2_living": {
                "selection_rule": t2_vis["living"]["selection_rule"],
                "seed": t2_vis["living"]["seed"],
                "frames": t2_vis["living"]["frames"],
                "contacts": t2_vis["living"]["contacts"],
            },
            "t2_frozen": {
                "selection_rule": t2_vis["frozen_hi"]["selection_rule"],
                "seed": t2_vis["frozen_hi"]["seed"],
                "frames": t2_vis["frozen_hi"]["frames"],
                "contacts": t2_vis["frozen_hi"]["contacts"],
            },
        }
        if pid in res["T3A_trap_escape"]:
            t3a = res["T3A_trap_escape"][pid]
            tracks["t3a_living"] = {"frames": t3a["living"]["best_frames"], "contacts": []}
            tracks["t3a_frozen"] = {"frames": t3a["frozen_hi"]["best_frames"], "contacts": []}

        proteins[pid] = {
            "pdb_id": t1["pdb_id"],
            "N": t1["N"],
            "seq": t1["seq"],
            "name": t1["meta"]["name"],
            "fold": t1["meta"]["fold"],
            "method": t1["meta"]["method"],
            "native_ca": t1["native_ca_aligned"],
            "summary": {
                "t1_rmsd": t1["T1A_native_relaxation"]["living"]["rmsd_ang"],
                "t1_tm": t1["T1A_native_relaxation"]["living"]["tm_score"],
                "t1_z": t1["T1B_fair_decoy_funnel"]["living"]["z_score"],
                "t1_rank": t1["T1B_fair_decoy_funnel"]["living"]["rank"],
                "t2_liv_best": t2_sum["living"]["best_rmsd_ang"],
                "t2_liv_med": t2_sum["living"]["median_rmsd_ang"],
                "t2_liv_esel": t2_sum["living"]["energy_selected_rmsd_ang"],
                "t2_liv_nsup": t2_sum["living"]["median_n_supercrit"],
                "t2_liv_fsub": t2_sum["living"]["mean_frac_subcrit_engaged_annealed"],
                "t2_frz_best": t2_sum["frozen_hi"]["best_rmsd_ang"],
                "t2_frz_med": t2_sum["frozen_hi"]["median_rmsd_ang"],
                "t2_frz_esel": t2_sum["frozen_hi"]["energy_selected_rmsd_ang"],
                "t2_frz_nsup": t2_sum["frozen_hi"]["median_n_supercrit"],
            },
            "tracks": tracks,
        }

    payload = {
        "schema": "exp_lp099_visualizer_payload_v1",
        "results_sha256": results_sha,
        "gates_passed": res["gates_passed"],
        "gates_total": res["gates_total"],
        "primary_pdbs": primary_pdbs,
        "provenance": {
            "git_head": res["provenance"]["git_head"],
            "git_worktree_dirty": res["provenance"]["git_worktree_dirty"],
            "c99_source_sha256": res["provenance"]["c99_source_sha256"],
            "pdb_dataset_sums_sha256": res["provenance"]["pdb_dataset_sums_sha256"],
        },
        "proteins": proteins,
    }
    embedded = json.dumps(payload, separators=(",", ":"), allow_nan=False)
    assert "/Users/" not in embedded and "/home/" not in embedded, "Host path leak detected!"
    html = HTML_TEMPLATE.replace("__EMBEDDED_JSON__", embedded)
    OUT_HTML.write_text(html, encoding="utf-8")
    html_sha = hashlib.sha256(OUT_HTML.read_bytes()).hexdigest()
    (OUT_HTML.with_suffix(".html.sha256")).write_text(f"{html_sha}  {OUT_HTML.name}\n", encoding="utf-8")
    print(f"[build_lp099_visualizer] Wrote {OUT_HTML.name} ({len(html):,} bytes) | SHA-256: {html_sha}")


if __name__ == "__main__":
    main()
