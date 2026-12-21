#!/usr/bin/env python3
"""
EXP-LP-119 (Rung 2.22 / Target 3C-2 — Exact Non-Local Volume Teleport T(28 + 82),
Finite-Size Volume Parallel Tempering (V-PT), 1D-Umbrella Control,
& Two-Stage Living CliffordCLR Verification — R2 Audited Edition).

Lean 4 Companion:
  Foundation/Rung2_Matter_3D/FourDNonLocalTeleportAndVolumeTemperingRelaxationLaw.lean (Module 119)

Core Paradigm:
  "No AI, No Neural Networks — All Physics, Mathematics, and Geometry —
   ALWAYS ON A LIVING LATTICE (dK/dt != 0)."

Scientific Architecture (R2 Scope-Tightened):
  1. Exact Non-Local Atomic Volume-Teleport Move T(28 + 82) (Module 119 Part 1):
     simultaneously subdivides a random spacelike tetrahedron f on slice ts_add (dV = +3)
     and collapses a strictly vertex-disjoint order-8 vertex w on slice ts_rem (dV = -3).
     Preserves dN0 = dN4_41 = dN4_32 = dN4 = dN3_SL = 0 and dS_CDT = 0 identically, with exact
     MH acceptance min(1, (n_v8 / n_v8') * exp(-dS_aux)) verified to machine precision (G2A).
     Note: disjoint same-slice proposals (ts_add == ts_rem) are permitted; they preserve exact
     detailed balance and global counts with zero net inter-slice 3-volume transport.
  2. Shared-(kappa0, Delta) Finite-Size Volume Parallel Tempering (V-PT) (Module 119 Part 2):
     all M replicas share identical physical bare couplings (kappa0, Delta) with zero auxiliary
     bias at slot 0 (lam_r1 = 0, muca_gamma = 0), stepping target 4-volume from V_0 = N4_target
     down to V_min along the signed 1-parameter 1/V schedule K4(V) = K4_top + c1*(1/V - 1/V_top),
     with narrow quadratic windows (sigma_k <= max_sig; strict convexification in Module 119 Part 2C
     is conditional on an externally supplied curvature lower bound F'' >= -C_inf and sigma < 1/sqrt(C_inf),
     not an unconditional empirical guarantee on realized CDT ladders). Uses a persistent 8-thread C99
     barrier pool, symmetrized random-order EO/OE double-swap sweeps, exact 3-state full-return RT FSM
     (0 -> M-1 -> 0), and per-round C-level walker-span tracking (verified by live C test G2B).
  3. Part 1 (Equal-Compute Algorithmic Benchmark & 1D-Umbrella Control):
     - Part 1A (6k T=28 & 10k T=34, S0, shared pre-calibrated K4_top, strictly equal move budgets):
       head-to-head Warm Flat vs. Cold Shaped comparison of Plain Local vs. Teleport-Only T(28+82)
       vs. V-PT + T(28+82). Primary equal-compute adjudication uses ALL eligible physical target chains
       (all M chains for Plain Local and Teleport-Only, slot 0 for V-PT); slot-0 comparison is retained
       as a secondary single-chain diagnostic.
     - Part 1B (18k T=56, S0): 1D-umbrella thermodynamic-integration Warm vs. Cold control testing
       whether opposing mean forces (dF/du_W > 0 > dF/du_C) occur at matching coordinate u.
  4. Part 2 (3-Arm Living CliffordCLR dK/dt != 0 Causal Separation):
     across the constant-AJL-aspect 4D ladder 6k (T=28) -> 10k (T=34) -> 14k (T=38) -> 20k (T=42)
     (T / N4^(1/4) = 3.18-3.53), runs Living Coupled c(G), Uncoupled c=1 ODE Control, and Frozen Null
     from opposite initial bare-coupling extremes ((1.80, -0.20) vs. (5.00, +0.20)) with identical
     per-chain move budgets and T(28+82) active on all arms. Reports post-growth phase classifications
     (distinguishing opposite bare-coupling initializations from demonstrated opposite physical phases),
     within-tail coupling drift (qualifying Stage-2 locked values as finite-trajectory tail averages),
     explicit per-chain vs. aggregate arm move budgets, and a strict 1:1 matched-replication parity check.
  5. Part 3 (Two-Stage Post-Adaptation Fixed-Coupling Stationary V-PT & UV Scaling Audit):
     locks the Stage-1 Living finite-trajectory tail-average couplings at every tier (6k, 10k, 14k, 20k)
     and runs 4 independent V-PT + T(28+82) ensembles (2 Warm Flat + 2 Cold Shaped, fixed Hamiltonian,
     zero dK/dt, zero auxiliary bias at slot 0) side-by-side against matched-budget Bare S0 (2.20, 0.60).
     Strictly gates any scientific continuum verdict on equilibrium, full-ladder RT turnover, and
     comparable non-full-ring estimator support, reporting width decomposition, stalk/A, LOO T_blob
     boundary switches, and 6k-14k non-full-ring sensitivity alongside descriptive fits.
"""
from __future__ import annotations

import argparse
import ctypes
import hashlib
import json
import math
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import mpmath as mp
import numpy as np

SCRIPT_PATH = Path(__file__).resolve()
REPO_ROOT = SCRIPT_PATH.parents[2]
sys.path.insert(0, str(REPO_ROOT))

from experiments.lattice_physics import exp_lp078_large_volume_continuum_fss_living_210k_and_smeared_spin2_qrc as m078
from experiments.lattice_physics import exp_lp117_512k_4d_cdt_continuum_fss_and_living_attractor as m117
from experiments.lattice_physics import exp_lp118_relaxed_4d_canonical_hremd_and_living_cdt as m118

RESULTS_DIR = SCRIPT_PATH.parent / "results"
FIGURES_DIR = SCRIPT_PATH.parent / "figures"
RESULTS_JSON = RESULTS_DIR / "exp_lp119_results.json"
RESULTS_SHA = RESULTS_DIR / "exp_lp119_results.json.sha256"
FIGURE_PNG = FIGURES_DIR / "fig143_exp_lp119_nonlocal_teleport_vpt_and_living_cdt.png"

PHILOX_NAMESPACE_CONF = 0x21A8  # Virgin confirmatory namespace (disjoint from 0x219A..0x21A7)
PHILOX_NAMESPACE_DEV = 0x2198

TELEPORT_PERMILLE = 40  # 4.0% of Pachner steps attempt exact non-local T(28 + 82)
VPT_EPS0_COEFF = 0.14   # Canonical slot-0 total-N4 stiffness (tighter than EXP-LP-078's 0.10/N4)
LIVING_EPS_COEFF = 0.55 # Canonical tight total-N4 stiffness during Stage-1 adaptive Living ODE

# Opposite initial bare-coupling extremes (init_id strings preserved for R1 archive compatibility;
# post-growth physical phase classification is audited explicitly rather than assumed).
EXTREME_INITS: List[Dict[str, Any]] = [
    {"init_id": "InitB_PhaseB",      "kappa0": 1.80, "delta": -0.20, "K4_init": 1.05, "cold": False, "desc": "Low-kappa0, negative-Delta bare-coupling start (zero seed; post-growth phase audited)"},
    {"init_id": "InitA_PhaseA_Warm", "kappa0": 5.00, "delta":  0.20, "K4_init": 1.22, "cold": False, "desc": "High-kappa0, positive-Delta bare-coupling start (zero seed; post-growth phase audited)"},
]

# Part 1A Head-to-Head Algorithmic Benchmark configs (strictly equal move budgets across all 3 algos!)
PART1A_CONF: List[Dict[str, Any]] = [
    {"tier": "6k",  "N4": 6000,  "T": 28, "V_min": 2400, "M": 8,  "max_sig": 420.0, "burn_blks": 18, "prod_blks": 42, "rpb": 100, "spr": 4000},
    {"tier": "10k", "N4": 10000, "T": 34, "V_min": 3000, "M": 12, "max_sig": 460.0, "burn_blks": 18, "prod_blks": 38, "rpb": 100, "spr": 4000},
]
PART1A_DEV: List[Dict[str, Any]] = [
    {"tier": "6k",  "N4": 6000,  "T": 28, "V_min": 2400, "M": 6,  "max_sig": 440.0, "burn_blks": 4,  "prod_blks": 8,  "rpb": 40,  "spr": 2500},
]

# Constant-AJL-aspect 4D ladder (T / N4^(1/4) = 3.18-3.53) for Part 2 (Living 3-arm) & Part 3 (Stationary V-PT FSS)
TIERS_CONF: List[Dict[str, Any]] = [
    {
        "tier": "6k",  "N4": 6000,  "T": 28, "V_min": 2400, "M": 8,  "max_sig": 420.0,
        "vpt_burn_blks": 16, "vpt_prod_blks": 36, "vpt_rpb": 100, "vpt_spr": 3800,
        "liv_ad_ep": 18, "liv_ad_steps": 140000, "liv_prod_ep": 36, "liv_prod_steps": 220000,
        "liv_reps_per_init": 2, "ctrl_reps_per_init": 1, "stat_reps": 4,
    },
    {
        "tier": "10k", "N4": 10000, "T": 34, "V_min": 3000, "M": 12, "max_sig": 460.0,
        "vpt_burn_blks": 16, "vpt_prod_blks": 34, "vpt_rpb": 100, "vpt_spr": 3600,
        "liv_ad_ep": 18, "liv_ad_steps": 180000, "liv_prod_ep": 36, "liv_prod_steps": 260000,
        "liv_reps_per_init": 2, "ctrl_reps_per_init": 1, "stat_reps": 4,
    },
    {
        "tier": "14k", "N4": 14000, "T": 38, "V_min": 3600, "M": 14, "max_sig": 520.0,
        "vpt_burn_blks": 16, "vpt_prod_blks": 34, "vpt_rpb": 100, "vpt_spr": 3600,
        "liv_ad_ep": 20, "liv_ad_steps": 220000, "liv_prod_ep": 38, "liv_prod_steps": 300000,
        "liv_reps_per_init": 2, "ctrl_reps_per_init": 1, "stat_reps": 4,
    },
    {
        "tier": "20k", "N4": 20000, "T": 42, "V_min": 4600, "M": 16, "max_sig": 580.0,
        "vpt_burn_blks": 16, "vpt_prod_blks": 32, "vpt_rpb": 100, "vpt_spr": 3600,
        "liv_ad_ep": 20, "liv_ad_steps": 260000, "liv_prod_ep": 38, "liv_prod_steps": 340000,
        "liv_reps_per_init": 2, "ctrl_reps_per_init": 1, "stat_reps": 4,
    },
]

TIERS_DEV: List[Dict[str, Any]] = [
    {
        "tier": "6k",  "N4": 6000,  "T": 28, "V_min": 2400, "M": 6,  "max_sig": 420.0,
        "vpt_burn_blks": 4, "vpt_prod_blks": 8, "vpt_rpb": 35, "vpt_spr": 2500,
        "liv_ad_ep": 12, "liv_ad_steps": 45000, "liv_prod_ep": 12, "liv_prod_steps": 60000,
        "liv_reps_per_init": 1, "ctrl_reps_per_init": 1, "stat_reps": 2,
    },
    {
        "tier": "10k", "N4": 10000, "T": 34, "V_min": 3000, "M": 6,  "max_sig": 460.0,
        "vpt_burn_blks": 4, "vpt_prod_blks": 8, "vpt_rpb": 35, "vpt_spr": 2500,
        "liv_ad_ep": 12, "liv_ad_steps": 55000, "liv_prod_ep": 12, "liv_prod_steps": 75000,
        "liv_reps_per_init": 1, "ctrl_reps_per_init": 1, "stat_reps": 2,
    },
    {
        "tier": "14k", "N4": 14000, "T": 38, "V_min": 3400, "M": 6,  "max_sig": 480.0,
        "vpt_burn_blks": 4, "vpt_prod_blks": 8, "vpt_rpb": 35, "vpt_spr": 2500,
        "liv_ad_ep": 12, "liv_ad_steps": 65000, "liv_prod_ep": 12, "liv_prod_steps": 85000,
        "liv_reps_per_init": 1, "ctrl_reps_per_init": 1, "stat_reps": 2,
    },
]


class PhiloxStreamLedger:
    """Deterministic collision-free seed allocator using truncated SHA-256 stream derivation
    feeding C xoroshiro128+ PRNGs (strictly zero reuse; legacy PhiloxStreamLedger class name)."""
    def __init__(self, namespace: int):
        self.namespace = int(namespace)
        self.records: List[Dict[str, Any]] = []
        self.used: set[int] = set()

    def derive(self, stream_name: str, index: int = 0) -> int:
        raw = f"{self.namespace:08x}:{stream_name}:{index}".encode("utf-8")
        h = hashlib.sha256(raw).digest()
        val = int.from_bytes(h[:8], "little") & 0x7FFFFFFF
        if val == 0:
            val = 1
        assert val not in self.used, f"Seed collision for {stream_name}:{index}"
        self.used.add(val)
        self.records.append({"stream": stream_name, "index": index, "seed": val})
        return val

    def summary(self) -> Dict[str, Any]:
        return {
            "namespace_hex": f"0x{self.namespace:04X}",
            "n_total": len(self.records),
            "n_unique": len(self.used),
            "all_disjoint": len(self.records) == len(self.used),
        }


def _sanitize_json(obj: Any) -> Any:
    """Enforce strict RFC-8259 JSON (no NaN/Infinity, no numpy scalars)."""
    if isinstance(obj, dict):
        return {str(k): _sanitize_json(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_sanitize_json(v) for v in obj]
    if isinstance(obj, (np.integer,)):
        return int(obj)
    if isinstance(obj, (np.floating, float)):
        fv = float(obj)
        return fv if math.isfinite(fv) else None
    if isinstance(obj, (np.bool_, bool)):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return _sanitize_json(obj.tolist())
    return obj


def _compute_pr_t(sv3: np.ndarray) -> float:
    s = np.asarray(sv3, dtype=np.float64)
    tot = float(np.sum(s))
    sq = float(np.sum(s * s))
    return float((tot * tot) / max(len(s) * sq, 1.0))


def _git_provenance() -> Dict[str, Any]:
    def _run(cmd: List[str]) -> str:
        try:
            return subprocess.check_output(cmd, cwd=str(REPO_ROOT), stderr=subprocess.DEVNULL).decode("utf-8").strip()
        except Exception:
            return "unknown"
    head = _run(["git", "rev-parse", "HEAD"])
    dirty = bool(_run(["git", "status", "--porcelain"]))
    script_sha = hashlib.sha256(SCRIPT_PATH.read_bytes()).hexdigest()
    lean_path = REPO_ROOT / "Foundation" / "Rung2_Matter_3D" / "FourDNonLocalTeleportAndVolumeTemperingRelaxationLaw.lean"
    lean_sha = hashlib.sha256(lean_path.read_bytes()).hexdigest() if lean_path.exists() else "missing"
    return {
        "git_head": head,
        "git_dirty": dirty,
        "script_relpath": str(SCRIPT_PATH.relative_to(REPO_ROOT)),
        "script_sha256": script_sha,
        "lean_module_relpath": str(lean_path.relative_to(REPO_ROOT)),
        "lean_module_sha256": lean_sha,
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }


def build_exp119_c_source() -> str:
    """Extend EXP-LP-118's total-N4 C99 engine with:
      1. Exact atomic non-local volume-teleport move T(28 + 82) + ST1 DB audit
         (vertex-disjoint; permits disjoint same-slice proposals preserving exact DB and counts
         with zero net inter-slice transport),
      2. Piecewise-linear auxiliary bias B(R1) (for Part 1B umbrella control & ST1 audit),
      3. Persistent 8-thread barrier pool + Finite-Size V-PT runner with symmetrized random-order
         EO/OE double-swap sweeps, exact 3-state full-return RT FSM, per-round C-level walker
         min/max slot span tracking, and live C swap-DB & half-trip tests.
    (R2 note: C source is kept 100% byte-identical to R1 for exact kernel provenance parity.)"""
    src = m118.build_exp118_c_source()

    old_f = "double cos_t[CDT_MAX_T_SLICES], sin_t[CDT_MAX_T_SLICES];"
    new_f = (
        "double cos_t[CDT_MAX_T_SLICES], sin_t[CDT_MAX_T_SLICES];\n"
        "    double muca_gamma, muca_scale;\n"
        "    int muca_nbins, enable_teleport;\n"
        "    double muca_B[129];\n"
        "    int64_t tele_att, tele_acc;"
    )
    assert old_f in src
    src = src.replace(old_f, new_f, 1)

    old_init = "m->lam_r1 = 0.0; m->r1_re = 0.0; m->r1_im = 0.0;"
    new_init = (
        "m->lam_r1 = 0.0; m->r1_re = 0.0; m->r1_im = 0.0;\n"
        "    m->muca_gamma = 0.0; m->muca_scale = 1.0; m->muca_nbins = 0; m->enable_teleport = 0;\n"
        "    m->tele_att = 0; m->tele_acc = 0;\n"
        "    for (int bi = 0; bi < 129; bi++) m->muca_B[bi] = 0.0;"
    )
    assert old_init in src
    src = src.replace(old_init, new_init, 1)

    old_aux = """static inline double cdt_delta_r1_aux(const CdtManifold *m, int ts, double dV) {
    if (m->lam_r1 == 0.0) return 0.0;
    double r_old = sqrt(m->r1_re * m->r1_re + m->r1_im * m->r1_im);
    double d_re = dV * m->cos_t[ts];
    double d_im = dV * m->sin_t[ts];
    double re2 = m->r1_re + d_re;
    double im2 = m->r1_im + d_im;
    double r_new = sqrt(re2 * re2 + im2 * im2);
    double den = r_new + r_old;
    if (den <= 0.0) return 0.0;
    double dr = (d_re * (2.0 * m->r1_re + d_re) + d_im * (2.0 * m->r1_im + d_im)) / den;
    return -m->lam_r1 * dr;
}"""
    new_aux = """static inline double cdt_eval_muca_B_raw(const double *B, int nbins, double scale, double r1_raw) {
    if (nbins <= 0 || scale <= 0.0) return 0.0;
    double u = r1_raw / scale;
    if (u <= 0.0) return B[0];
    if (u >= 1.0) {
        double du = u - 1.0;
        return B[nbins] + 400.0 * du * du;
    }
    double x = u * (double)nbins;
    int idx = (int)x;
    if (idx >= nbins) return B[nbins];
    double frac = x - (double)idx;
    return B[idx] + frac * (B[idx + 1] - B[idx]);
}
static inline double cdt_eval_muca_B(const CdtManifold *m, double r1_raw) {
    return cdt_eval_muca_B_raw(m->muca_B, m->muca_nbins, m->muca_scale, r1_raw);
}
static inline double cdt_eval_aux_from_r1(const CdtManifold *m, double r1_raw) {
    double u = 0.0;
    if (m->lam_r1 != 0.0) u -= m->lam_r1 * r1_raw;
    if (m->muca_gamma != 0.0 && m->muca_nbins > 0) u += m->muca_gamma * cdt_eval_muca_B(m, r1_raw);
    return u;
}
static inline double cdt_delta_r1_aux(const CdtManifold *m, int ts, double dV) {
    if (m->lam_r1 == 0.0 && (m->muca_gamma == 0.0 || m->muca_nbins <= 0)) return 0.0;
    double r_old = sqrt(m->r1_re * m->r1_re + m->r1_im * m->r1_im);
    double d_re = dV * m->cos_t[ts];
    double d_im = dV * m->sin_t[ts];
    double re2 = m->r1_re + d_re;
    double im2 = m->r1_im + d_im;
    double r_new = sqrt(re2 * re2 + im2 * im2);
    double dS = 0.0;
    if (m->lam_r1 != 0.0) {
        double den = r_new + r_old;
        double dr = (den > 0.0) ? ((d_re * (2.0 * m->r1_re + d_re) + d_im * (2.0 * m->r1_im + d_im)) / den) : 0.0;
        dS -= m->lam_r1 * dr;
    }
    if (m->muca_gamma != 0.0 && m->muca_nbins > 0) {
        dS += m->muca_gamma * (cdt_eval_muca_B(m, r_new) - cdt_eval_muca_B(m, r_old));
    }
    return dS;
}
static inline double cdt_delta_r1_aux_pair(const CdtManifold *m, int ts_add, double dV_add, int ts_rem, double dV_rem) {
    if (m->lam_r1 == 0.0 && (m->muca_gamma == 0.0 || m->muca_nbins <= 0)) return 0.0;
    double r_old = sqrt(m->r1_re * m->r1_re + m->r1_im * m->r1_im);
    double d_re = dV_add * m->cos_t[ts_add] + dV_rem * m->cos_t[ts_rem];
    double d_im = dV_add * m->sin_t[ts_add] + dV_rem * m->sin_t[ts_rem];
    double re2 = m->r1_re + d_re;
    double im2 = m->r1_im + d_im;
    double r_new = sqrt(re2 * re2 + im2 * im2);
    double dS = 0.0;
    if (m->lam_r1 != 0.0) {
        double den = r_new + r_old;
        double dr = (den > 0.0) ? ((d_re * (2.0 * m->r1_re + d_re) + d_im * (2.0 * m->r1_im + d_im)) / den) : 0.0;
        dS -= m->lam_r1 * dr;
    }
    if (m->muca_gamma != 0.0 && m->muca_nbins > 0) {
        dS += m->muca_gamma * (cdt_eval_muca_B(m, r_new) - cdt_eval_muca_B(m, r_old));
    }
    return dS;
}
void cdt_set_teleport(CdtManifold *m, int en_permille) { m->enable_teleport = en_permille; }
void cdt_set_muca(CdtManifold *m, double gamma, double scale, int nbins, const double *B) {
    m->muca_gamma = gamma; m->muca_scale = scale; m->muca_nbins = nbins;
    if (nbins > 0 && B != NULL) {
        for (int i = 0; i <= nbins && i < 129; i++) m->muca_B[i] = B[i];
    }
}
void cdt_get_tele_stats(const CdtManifold *m, int64_t *att, int64_t *acc) { *att = m->tele_att; *acc = m->tele_acc; }"""
    assert old_aux in src
    src = src.replace(old_aux, new_aux, 1)

    old_cta = "if (m->lam_r1 != 0.0) s -= m->lam_r1 * sqrt(m->r1_re * m->r1_re + m->r1_im * m->r1_im);"
    new_cta = "s += cdt_eval_aux_from_r1(m, sqrt(m->r1_re * m->r1_re + m->r1_im * m->r1_im));"
    assert old_cta in src
    src = src.replace(old_cta, new_cta, 1)

    old_scr = "if (m->lam_r1 != 0.0) sa -= m->lam_r1 * cdt_get_r1_exact(m);"
    new_scr = "sa += cdt_eval_aux_from_r1(m, cdt_get_r1_exact(m));"
    assert old_scr in src
    src = src.replace(old_scr, new_scr, 1)

    tele_fn = r"""
/* Exact atomic non-local volume-teleport move T(28 + 82) (Module 119 Part 1):
   Subdivides spacelike tetrahedron f (slice ts_add, dV=+3) and collapses strictly vertex-disjoint
   order-8 vertex w (slice ts_rem, dV=-3) simultaneously.
   dN0 = dN4_41 = dN4_32 = dN4 = dN3_SL = 0 and dS_CDT = 0 identically! */
static int cdt_move_teleport_28_82(CdtManifold *m, double *out_db_err, int audit_mode) {
    m->tele_att++;
    if (m->N3_SL == 0 || m->n_v8 == 0 || m->N0 >= CDT_MAX_V - 16 || m->N4 >= CDT_MAX_N4 - 32 ||
        m->v_free_top < 16 || m->edge_free_top < 32 || m->tri_free_top < 64 || m->tet_free_top < 48) return 0;

    int fid = m->sl_tet_list[xoro_next(m->rng_state) % (uint64_t)m->N3_SL];
    int w = m->v8_list[xoro_next(m->rng_state) % (uint64_t)m->n_v8];
    const CdtTet *tp = &m->tets[fid];
    int ts_add = tp->t_slice;
    int s0 = tp->s[0], s1 = tp->s[1];
    int v0 = m->simps[s0].v[tp->slot[0]], v1 = m->simps[s1].v[tp->slot[1]];
    int af[4] = {tp->v[0], tp->v[1], tp->v[2], tp->v[3]};

    int ts_rem = m->v_time[w], T = m->T_slices, t_up = (ts_rem + 1) % T, t_dn = (ts_rem + T - 1) % T;
    int star[8], ns = 0, aw[4], na = 0, v_up = -1, v_dn = -1, n_up = 0, n_dn = 0, ok = 1;
    for (int node = m->v_head[w]; node >= 0; ) {
        int sid = node >> 4, sl = node & 15;
        if (ns >= 8) { ok = 0; break; }
        const CdtSimp *sp = &m->simps[sid];
        if (sp->stype > 1) { ok = 0; break; }
        star[ns++] = sid;
        int apex = -1, n_same = 0;
        for (int i = 0; i < 5; i++) {
            int vi = sp->v[i];
            if (m->v_time[vi] == ts_rem) {
                n_same++;
                if (vi != w) {
                    int found = 0;
                    for (int j = 0; j < na; j++) if (aw[j] == vi) { found = 1; break; }
                    if (!found) { if (na >= 4) { ok = 0; break; } aw[na++] = vi; }
                }
            } else apex = vi;
        }
        if (!ok || n_same != 4 || apex < 0) { ok = 0; break; }
        if (m->v_time[apex] == t_up) { if (v_up < 0) v_up = apex; else if (v_up != apex) { ok = 0; break; } n_up++; }
        else if (m->v_time[apex] == t_dn) { if (v_dn < 0) v_dn = apex; else if (v_dn != apex) { ok = 0; break; } n_dn++; }
        else { ok = 0; break; }
        node = sp->v_next[sl];
    }
    if (!ok || ns != 8 || na != 4 || n_up != 4 || n_dn != 4 || v_up < 0 || v_dn < 0) return 0;
    if (ht4k_find(m->ht3, CDT_HT3_MASK, key4_16(aw[0], aw[1], aw[2], aw[3])) >= 0) return 0;

    int setF[6] = {af[0], af[1], af[2], af[3], v0, v1};
    int setW[7] = {w, aw[0], aw[1], aw[2], aw[3], v_up, v_dn};
    for (int i = 0; i < 6; i++)
        for (int j = 0; j < 7; j++)
            if (setF[i] == setW[j]) return 0;

    int old_n_v8 = m->n_v8;
    int n_v8_pred = old_n_v8;
    for (int i = 0; i < 4; i++) { int o = m->v_order[af[i]]; if (o == 8) n_v8_pred--; else if (o + 4 == 8) n_v8_pred++; }
    if (m->v_order[v0] == 8) n_v8_pred--; else if (m->v_order[v0] + 3 == 8) n_v8_pred++;
    if (m->v_order[v1] == 8) n_v8_pred--; else if (m->v_order[v1] + 3 == 8) n_v8_pred++;
    for (int i = 0; i < 4; i++) { int o = m->v_order[aw[i]]; if (o == 8) n_v8_pred--; else if (o - 4 == 8) n_v8_pred++; }
    if (m->v_order[v_up] == 8) n_v8_pred--; else if (m->v_order[v_up] - 3 == 8) n_v8_pred++;
    if (m->v_order[v_dn] == 8) n_v8_pred--; else if (m->v_order[v_dn] - 3 == 8) n_v8_pred++;
    if (n_v8_pred <= 0) return 0;

    double dS = 3.0 * (cdt_slice_seed_penalty(m, ts_add) - cdt_slice_seed_penalty(m, ts_rem))
                + cdt_delta_r1_aux_pair(m, ts_add, 3.0, ts_rem, -3.0);
    double ratio_fwd = ((double)old_n_v8 / (double)n_v8_pred) * exp(-dS);
    double S_old = audit_mode ? cdt_cur_tilted_action(m) : 0.0;
    if (ratio_fwd >= 1.0 || xoro_uniform(m->rng_state) < ratio_fwd) {
        cdt_rem_simp(m, s0);
        cdt_rem_simp(m, s1);
        int w_new = cdt_alloc_v(m, ts_add);
        for (int omit = 0; omit < 4; omit++) {
            int t3[3], p = 0;
            for (int k = 0; k < 4; k++) if (k != omit) t3[p++] = af[k];
            cdt_add_simp(m, t3[0], t3[1], t3[2], w_new, v0);
            cdt_add_simp(m, t3[0], t3[1], t3[2], w_new, v1);
        }
        for (int i = 0; i < 8; i++) cdt_rem_simp(m, star[i]);
        cdt_free_v(m, w);
        cdt_add_simp(m, aw[0], aw[1], aw[2], aw[3], v_up);
        cdt_add_simp(m, aw[0], aw[1], aw[2], aw[3], v_dn);
        m->tele_acc++;
        if (audit_mode && out_db_err != NULL) {
            double S_new = cdt_cur_tilted_action(m);
            if (m->n_v8 != n_v8_pred) { *out_db_err = 999.0; return 1; }
            double ratio_rev = ((double)m->n_v8 / (double)old_n_v8) * exp(-(S_old - S_new));
            double q_fwd = 1.0 / ((double)m->N3_SL * (double)old_n_v8);
            double q_rev = 1.0 / ((double)m->N3_SL * (double)m->n_v8);
            double acc_f = ratio_fwd < 1.0 ? ratio_fwd : 1.0;
            double acc_r = ratio_rev < 1.0 ? ratio_rev : 1.0;
            *out_db_err = fabs((q_fwd * acc_f) / (q_rev * acc_r) * exp(S_new - S_old) - 1.0);
        }
        return 1;
    }
    return 0;
}

int cdt_verify_mod50(const CdtManifold *m);
void cdt_audit_teleport_db(CdtManifold *m, int n_steps, double *out_max_db, int *out_acc, int *out_mod50_fail) {
    double mdb = 0.0; int acc = 0, m50 = 0;
    for (int i = 0; i < n_steps; i++) {
        double err = 0.0;
        if (cdt_move_teleport_28_82(m, &err, 1)) {
            acc++;
            if (err > mdb) mdb = err;
            if ((acc % 200) == 0 && cdt_verify_mod50(m) != 0) m50++;
        }
    }
    *out_max_db = mdb; *out_acc = acc; *out_mod50_fail = m50;
}
"""
    idx_sn = src.index("void cdt_step_n(")
    src = src[:idx_sn] + tele_fn + "\n" + src[idx_sn:]

    old_sn = "uint64_t r = xoro_next(m->rng_state) % 12;"
    new_sn = (
        "if (m->enable_teleport > 0 && (int)(xoro_next(m->rng_state) % 1000ULL) < m->enable_teleport) {\n"
        "            cdt_move_teleport_28_82(m, NULL, 0);\n"
        "            continue;\n"
        "        }\n"
        "        uint64_t r = xoro_next(m->rng_state) % 12;"
    )
    i0 = src.index("void cdt_step_n(")
    i1 = src.index(old_sn, i0)
    src = src[:i1] + new_sn + src[i1 + len(old_sn):]

    vpt_pool_c = r"""
#define VPT_MAX_THREADS 8

typedef struct {
    pthread_mutex_t mtx;
    pthread_cond_t cv_go;
    pthread_cond_t cv_done;
    int n_threads;
    int epoch;
    int done_cnt;
    int stop;
    CdtManifold **reps;
    int M;
    int n_steps;
} VptPool;

typedef struct {
    VptPool *pool;
    int tid;
} VptWorkerArg;

static void *vpt_pool_worker(void *arg) {
    VptWorkerArg *wa = (VptWorkerArg *)arg;
    VptPool *p = wa->pool;
    int tid = wa->tid;
    int my_epoch = 0;
    for (;;) {
        pthread_mutex_lock(&p->mtx);
        while (p->epoch == my_epoch && !p->stop) pthread_cond_wait(&p->cv_go, &p->mtx);
        if (p->stop) { pthread_mutex_unlock(&p->mtx); return NULL; }
        my_epoch = p->epoch;
        int M = p->M, nt = p->n_threads, ns = p->n_steps;
        CdtManifold **reps = p->reps;
        pthread_mutex_unlock(&p->mtx);

        int base = M / nt, rem = M % nt;
        int s0 = tid * base + (tid < rem ? tid : rem);
        int cnt = base + (tid < rem ? 1 : 0);
        for (int i = s0; i < s0 + cnt; i++) cdt_step_n(reps[i], ns);

        pthread_mutex_lock(&p->mtx);
        p->done_cnt++;
        if (p->done_cnt == nt) pthread_cond_signal(&p->cv_done);
        pthread_mutex_unlock(&p->mtx);
    }
}

static inline double vpt_vol_energy(int N4, double k4, double eps_v, double V_tgt) {
    double d = (double)N4 - V_tgt;
    return k4 * (double)N4 + eps_v * d * d;
}

static void vpt_try_parity_sweep(
    CdtManifold **reps,
    const double *k4_arr, const double *eps_arr, const double *V_arr,
    int M, int parity, uint64_t swap_rng[2],
    int *walker_id_at_slot, int64_t *swap_att, int64_t *swap_acc
) {
    for (int k = parity; k < M - 1; k += 2) {
        swap_att[k]++;
        CdtManifold *ma = reps[k];
        CdtManifold *mb = reps[k + 1];
        double w_aa = vpt_vol_energy(ma->N4, k4_arr[k], eps_arr[k], V_arr[k]);
        double w_bb = vpt_vol_energy(mb->N4, k4_arr[k+1], eps_arr[k+1], V_arr[k+1]);
        double w_ab = vpt_vol_energy(ma->N4, k4_arr[k+1], eps_arr[k+1], V_arr[k+1]);
        double w_ba = vpt_vol_energy(mb->N4, k4_arr[k], eps_arr[k], V_arr[k]);
        double dS_swap = (w_ab + w_ba) - (w_aa + w_bb);
        double acc_p = (dS_swap <= 0.0) ? 1.0 : exp(-dS_swap);
        if (acc_p >= 1.0 || xoro_uniform(swap_rng) < acc_p) {
            reps[k] = mb;
            reps[k + 1] = ma;
            reps[k]->K4 = k4_arr[k]; reps[k]->eps_vol = eps_arr[k]; reps[k]->target_N4_41 = V_arr[k];
            reps[k+1]->K4 = k4_arr[k+1]; reps[k+1]->eps_vol = eps_arr[k+1]; reps[k+1]->target_N4_41 = V_arr[k+1];
            int tw = walker_id_at_slot[k];
            walker_id_at_slot[k] = walker_id_at_slot[k + 1];
            walker_id_at_slot[k + 1] = tw;
            swap_acc[k]++;
        }
    }
}

/* Exact Strictly-Convex V-PT Block Runner (Module 119 Part 2):
   Symmetrized random-order EO/OE double-swap sweeps + exact 3-state full-return RT FSM + per-round C span tracking! */
int cdt_vpt_run_block(
    CdtManifold **reps,
    const double *k4_arr, const double *eps_arr, const double *V_arr,
    int M, int n_threads, int n_swap_rounds, int steps_per_round, int do_swaps,
    uint64_t swap_rng[2], int *walker_id_at_slot, int *walker_state,
    int *walker_min_slot, int *walker_max_slot,
    int64_t *swap_att, int64_t *swap_acc
) {
    if (n_threads < 1) n_threads = 1;
    if (n_threads > VPT_MAX_THREADS) n_threads = VPT_MAX_THREADS;
    if (n_threads > M) n_threads = M;
    for (int i = 0; i < M; i++) {
        reps[i]->K4 = k4_arr[i];
        reps[i]->eps_vol = eps_arr[i];
        reps[i]->target_N4_41 = V_arr[i];
    }

    VptPool pool;
    pthread_mutex_init(&pool.mtx, NULL);
    pthread_cond_init(&pool.cv_go, NULL);
    pthread_cond_init(&pool.cv_done, NULL);
    pool.n_threads = n_threads; pool.epoch = 0; pool.done_cnt = 0; pool.stop = 0;
    pool.reps = reps; pool.M = M; pool.n_steps = steps_per_round;

    pthread_t th[VPT_MAX_THREADS];
    VptWorkerArg wargs[VPT_MAX_THREADS];
    for (int t = 0; t < n_threads; t++) {
        wargs[t].pool = &pool; wargs[t].tid = t;
        pthread_create(&th[t], NULL, vpt_pool_worker, &wargs[t]);
    }

    int rt_inc = 0;
    for (int rd = 0; rd < n_swap_rounds; rd++) {
        pthread_mutex_lock(&pool.mtx);
        pool.done_cnt = 0; pool.epoch++;
        pthread_cond_broadcast(&pool.cv_go);
        while (pool.done_cnt < n_threads) pthread_cond_wait(&pool.cv_done, &pool.mtx);
        pthread_mutex_unlock(&pool.mtx);

        if (!do_swaps || M < 2) continue;
        int first = (int)(xoro_next(swap_rng) & 1ULL);
        vpt_try_parity_sweep(reps, k4_arr, eps_arr, V_arr, M, first, swap_rng, walker_id_at_slot, swap_att, swap_acc);
        vpt_try_parity_sweep(reps, k4_arr, eps_arr, V_arr, M, 1 - first, swap_rng, walker_id_at_slot, swap_att, swap_acc);

        if (walker_min_slot != NULL && walker_max_slot != NULL) {
            for (int sl = 0; sl < M; sl++) {
                int w = walker_id_at_slot[sl];
                if (sl < walker_min_slot[w]) walker_min_slot[w] = sl;
                if (sl > walker_max_slot[w]) walker_max_slot[w] = sl;
            }
        }
        int w0 = walker_id_at_slot[0];
        if (walker_state[w0] == 0) walker_state[w0] = 1;
        else if (walker_state[w0] == 2) { rt_inc++; walker_state[w0] = 1; }
        int wtop = walker_id_at_slot[M - 1];
        if (walker_state[wtop] == 1) walker_state[wtop] = 2;
    }

    pthread_mutex_lock(&pool.mtx);
    pool.stop = 1; pthread_cond_broadcast(&pool.cv_go);
    pthread_mutex_unlock(&pool.mtx);
    for (int t = 0; t < n_threads; t++) pthread_join(th[t], NULL);
    pthread_mutex_destroy(&pool.mtx); pthread_cond_destroy(&pool.cv_go); pthread_cond_destroy(&pool.cv_done);
    for (int i = 0; i < M; i++) cdt_sync_r1(reps[i]);
    return rt_inc;
}

typedef struct {
    CdtManifold **out_reps;
    int start_idx, end_idx, T_slices;
    const double *k0_arr, *dl_arr, *k4_arr, *eps_arr, *V_arr;
    const uint64_t *seeds;
    const int *cold_arr;
    int tele_permille, min_N4, max_N4;
} VptGrowArg;

static void *vpt_grow_worker(void *arg) {
    VptGrowArg *a = (VptGrowArg *)arg;
    for (int i = a->start_idx; i < a->end_idx; i++) {
        CdtManifold *m = cdt_create(a->T_slices, a->seeds[i]);
        cdt_set_teleport(m, 0);
        double Vt = a->V_arr[i], k4 = a->k4_arr[i], k0 = a->k0_arr[i], dl = a->dl_arr[i];
        int cs = a->cold_arr[i];
        double k4_g = k4 - 0.55; if (k4_g < 0.15) k4_g = 0.15;
        cdt_set_params(m, k0, k4_g, dl, 2.0 / Vt, Vt, cs ? 1 : 0, cs ? 0.45 : 0.0, a->min_N4, a->max_N4);
        for (int it = 0; it < 65 && m->N4 < (int)(0.94 * Vt); it++) cdt_step_n(m, 30000);
        if (cs) {
            cdt_set_params(m, k0, k4, dl, 0.55 / Vt, Vt, 1, 0.35, a->min_N4, a->max_N4);
            cdt_step_n(m, 160000);
        }
        cdt_set_params(m, k0, k4, dl, a->eps_arr[i], Vt, 0, 0.0, a->min_N4, a->max_N4);
        cdt_set_teleport(m, a->tele_permille);
        cdt_step_n(m, 200000);
        cdt_sync_r1(m);
        a->out_reps[i] = m;
    }
    return NULL;
}

void cdt_vpt_parallel_grow_gen(
    CdtManifold **out_reps, int M, int n_threads, int T_slices,
    const double *k0_arr, const double *dl_arr, const double *k4_arr, const double *eps_arr, const double *V_arr,
    const uint64_t *seeds, const int *cold_arr, int tele_permille, int min_N4, int max_N4
) {
    if (n_threads > VPT_MAX_THREADS) n_threads = VPT_MAX_THREADS;
    if (n_threads > M) n_threads = M;
    pthread_t th[VPT_MAX_THREADS];
    VptGrowArg args[VPT_MAX_THREADS];
    int base = M / n_threads, rem = M % n_threads, cur = 0;
    for (int t = 0; t < n_threads; t++) {
        int cnt = base + (t < rem ? 1 : 0);
        args[t].out_reps = out_reps; args[t].start_idx = cur; args[t].end_idx = cur + cnt;
        args[t].T_slices = T_slices; args[t].k0_arr = k0_arr; args[t].dl_arr = dl_arr;
        args[t].k4_arr = k4_arr; args[t].eps_arr = eps_arr; args[t].V_arr = V_arr;
        args[t].seeds = seeds; args[t].cold_arr = cold_arr; args[t].tele_permille = tele_permille;
        args[t].min_N4 = min_N4; args[t].max_N4 = max_N4;
        cur += cnt;
        pthread_create(&th[t], NULL, vpt_grow_worker, &args[t]);
    }
    for (int t = 0; t < n_threads; t++) pthread_join(th[t], NULL);
}

/* Parallel step runner preserving each replica's individual (k0, K4, delta, eps, V, muca_B) */
void cdt_pool_step_independent(CdtManifold **reps, int M, int n_threads, int n_steps) {
    if (n_threads < 1) n_threads = 1;
    if (n_threads > VPT_MAX_THREADS) n_threads = VPT_MAX_THREADS;
    if (n_threads > M) n_threads = M;
    VptPool pool;
    pthread_mutex_init(&pool.mtx, NULL);
    pthread_cond_init(&pool.cv_go, NULL);
    pthread_cond_init(&pool.cv_done, NULL);
    pool.n_threads = n_threads; pool.epoch = 0; pool.done_cnt = 0; pool.stop = 0;
    pool.reps = reps; pool.M = M; pool.n_steps = n_steps;
    pthread_t th[VPT_MAX_THREADS];
    VptWorkerArg wargs[VPT_MAX_THREADS];
    for (int t = 0; t < n_threads; t++) {
        wargs[t].pool = &pool; wargs[t].tid = t;
        pthread_create(&th[t], NULL, vpt_pool_worker, &wargs[t]);
    }
    pthread_mutex_lock(&pool.mtx);
    pool.done_cnt = 0; pool.epoch++;
    pthread_cond_broadcast(&pool.cv_go);
    while (pool.done_cnt < n_threads) pthread_cond_wait(&pool.cv_done, &pool.mtx);
    pool.stop = 1; pthread_cond_broadcast(&pool.cv_go);
    pthread_mutex_unlock(&pool.mtx);
    for (int t = 0; t < n_threads; t++) pthread_join(th[t], NULL);
    pthread_mutex_destroy(&pool.mtx); pthread_cond_destroy(&pool.cv_go); pthread_cond_destroy(&pool.cv_done);
    for (int i = 0; i < M; i++) cdt_sync_r1(reps[i]);
}

void cdt_vpt_get_slot_stats(CdtManifold **reps, int M, double *out_N0, double *out_N4, double *out_N41, double *out_R1_norm) {
    for (int i = 0; i < M; i++) {
        out_N0[i] = (double)reps[i]->N0;
        out_N4[i] = (double)reps[i]->N4;
        out_N41[i] = (double)reps[i]->N4_41;
        out_R1_norm[i] = cdt_get_r1_exact(reps[i]) / ((reps[i]->N4_41 > 2) ? (0.5 * (double)reps[i]->N4_41) : 1.0);
    }
}

/* Live C Audit of V-PT Swap Action Cancellation & Exact Detailed Balance + Live Half-Trip RT Rejection! */
void cdt_audit_vpt_swap_and_rt(
    CdtManifold *m0, CdtManifold *m1,
    double k4_0, double eps_0, double V_0,
    double k4_1, double eps_1, double V_1,
    double *out_swap_err, int *out_half_trip_rt, int *out_full_trip_rt
) {
    /* 1. Exact swap dS check against full cdt_cur_action before/after swapping slot params! */
    double old_k4_0 = m0->K4, old_eps_0 = m0->eps_vol, old_V_0 = m0->target_N4_41;
    double old_k4_1 = m1->K4, old_eps_1 = m1->eps_vol, old_V_1 = m1->target_N4_41;
    m0->K4 = k4_0; m0->eps_vol = eps_0; m0->target_N4_41 = V_0;
    m1->K4 = k4_1; m1->eps_vol = eps_1; m1->target_N4_41 = V_1;
    double S_before = cdt_cur_action(m0) + cdt_cur_action(m1);
    m0->K4 = k4_1; m0->eps_vol = eps_1; m0->target_N4_41 = V_1;
    m1->K4 = k4_0; m1->eps_vol = eps_0; m1->target_N4_41 = V_0;
    double S_after = cdt_cur_action(m0) + cdt_cur_action(m1);
    double dS_full = S_after - S_before;
    double dS_vpt = (vpt_vol_energy(m0->N4, k4_1, eps_1, V_1) + vpt_vol_energy(m1->N4, k4_0, eps_0, V_0))
                  - (vpt_vol_energy(m0->N4, k4_0, eps_0, V_0) + vpt_vol_energy(m1->N4, k4_1, eps_1, V_1));
    *out_swap_err = fabs(dS_full - dS_vpt);
    m0->K4 = old_k4_0; m0->eps_vol = old_eps_0; m0->target_N4_41 = old_V_0;
    m1->K4 = old_k4_1; m1->eps_vol = old_eps_1; m1->target_N4_41 = old_V_1;

    /* 2. Live C 3-state full-return RT FSM half-trip vs full-trip test via cdt_vpt_run_block!
       Identical (k4, eps, V) on 2 slots => dS_swap = 0 => 100% swap acceptance!
       Round 1: walker 0 at slot 0 moves to slot 1 (state 1 -> 2, half-trip => RT MUST be 0!).
       Round 2: walker 0 at slot 1 returns to slot 0 (state 2 -> 1, full-trip => RT MUST be 1!). */
    CdtManifold *pair[2] = {m0, m1};
    double k4p[2] = {old_k4_0, old_k4_0};
    double epsp[2] = {old_eps_0, old_eps_0};
    double Vp[2] = {old_V_0, old_V_0};
    /* Note: in 1 EO/OE round on M=2, parity sweep 0 swaps (0,1) once, then parity sweep 1 has no odd pairs!
       So 1 round moves walker 0 from slot 0 -> slot 1 (half-trip!), and round 2 returns slot 1 -> slot 0 (full-trip!). */
    uint64_t srng[2] = {123456789ULL, 987654321ULL};
    int wid[2] = {0, 1};
    int wstate[2] = {1, 0};
    int wmin[2] = {0, 1}, wmax[2] = {0, 1};
    int64_t satt[1] = {0}, sacc[1] = {0};
    int rt1 = cdt_vpt_run_block(pair, k4p, epsp, Vp, 2, 2, 1, 10, 1, srng, wid, wstate, wmin, wmax, satt, sacc);
    int rt2 = cdt_vpt_run_block(pair, k4p, epsp, Vp, 2, 2, 1, 10, 1, srng, wid, wstate, wmin, wmax, satt, sacc);
    *out_half_trip_rt = rt1;
    *out_full_trip_rt = rt2;
    /* Restore manifold params cleanly */
    m0->K4 = old_k4_0; m0->eps_vol = old_eps_0; m0->target_N4_41 = old_V_0;
    m1->K4 = old_k4_1; m1->eps_vol = old_eps_1; m1->target_N4_41 = old_V_1;
}
"""
    return src + "\n" + vpt_pool_c


def compile_exp119_lib(td: str) -> Tuple[ctypes.CDLL, Dict[str, Any]]:
    cp = Path(td) / "exp_lp119_cdt.c"
    sp = Path(td) / "exp_lp119_cdt.so"
    src = build_exp119_c_source()
    cp.write_text(src, encoding="utf-8")
    cmd = ["cc", "-O3", "-mcpu=native", "-shared", "-fPIC", str(cp), "-o", str(sp), "-lm", "-lpthread"]
    subprocess.check_call(cmd)
    lib = m078.load_c_lib(str(sp))
    lib.cdt_set_lam_r1.argtypes = [ctypes.c_void_p, ctypes.c_double]
    lib.cdt_get_r1_exact.argtypes = [ctypes.c_void_p]; lib.cdt_get_r1_exact.restype = ctypes.c_double
    lib.cdt_sync_r1.argtypes = [ctypes.c_void_p]
    lib.cdt_r1_sync_err.argtypes = [ctypes.c_void_p]; lib.cdt_r1_sync_err.restype = ctypes.c_double
    lib.cdt_set_teleport.argtypes = [ctypes.c_void_p, ctypes.c_int]
    lib.cdt_set_muca.argtypes = [ctypes.c_void_p, ctypes.c_double, ctypes.c_double, ctypes.c_int, ctypes.POINTER(ctypes.c_double)]
    lib.cdt_get_tele_stats.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_int64), ctypes.POINTER(ctypes.c_int64)]
    lib.cdt_audit_teleport_db.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int)]
    lib.cdt_vpt_parallel_grow_gen.argtypes = [
        ctypes.POINTER(ctypes.c_void_p), ctypes.c_int, ctypes.c_int, ctypes.c_int,
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_uint64), ctypes.POINTER(ctypes.c_int),
        ctypes.c_int, ctypes.c_int, ctypes.c_int,
    ]
    lib.cdt_vpt_run_block.argtypes = [
        ctypes.POINTER(ctypes.c_void_p),
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
        ctypes.POINTER(ctypes.c_uint64), ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_int64), ctypes.POINTER(ctypes.c_int64),
    ]
    lib.cdt_vpt_run_block.restype = ctypes.c_int
    lib.cdt_pool_step_independent.argtypes = [ctypes.POINTER(ctypes.c_void_p), ctypes.c_int, ctypes.c_int, ctypes.c_int]
    lib.cdt_vpt_get_slot_stats.argtypes = [
        ctypes.POINTER(ctypes.c_void_p), ctypes.c_int,
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
    ]
    lib.cdt_audit_vpt_swap_and_rt.argtypes = [
        ctypes.c_void_p, ctypes.c_void_p,
        ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
    ]
    meta = {
        "flags": "-O3 -mcpu=native -shared -fPIC -lm -lpthread",
        "c_source_sha256": hashlib.sha256(src.encode("utf-8")).hexdigest(),
    }
    return lib, meta


def run_g0_mpmath_gate() -> Dict[str, Any]:
    """50-digit mpmath verification of Module 119 Parts 1-3 algebraic, conditional convex-analytic, and Markov laws."""
    mp.mp.dps = 50
    # 1. T(28 + 82) MH detailed balance using log-shifted fluxes (O(1) magnitude; no artificial denominator floor!)
    N3, nv8, nv8p = mp.mpf("2400"), mp.mpf("317"), mp.mpf("321")
    SX, SY = mp.mpf("1423.75"), mp.mpf("1424.18")
    dS = SY - SX
    S_ref = min(SX, SY)
    lhs = mp.exp(-(SX - S_ref)) / (N3 * nv8) * min(mp.mpf(1), (nv8 / nv8p) * mp.exp(-dS))
    rhs = mp.exp(-(SY - S_ref)) / (N3 * nv8p) * min(mp.mpf(1), (nv8p / nv8) * mp.exp(dS))
    tele_db_err = float(abs(lhs - rhs) / max(lhs, rhs))

    # 2. V-PT swap cancellation + 2-replica DB + signed 1/V interpolation + conditional convexification + drift identity
    k0, dl = mp.mpf("2.2"), mp.mpf("0.6")
    k4a, epsa, Va = mp.mpf("0.917"), mp.mpf("2.3e-6"), mp.mpf("10000")
    k4b, epsb, Vb = mp.mpf("0.919"), mp.mpf("2.5e-6"), mp.mpf("3000")
    N0a, N41a, N32a = mp.mpf("845"), mp.mpf("4520"), mp.mpf("5490")
    N0b, N41b, N32b = mp.mpf("271"), mp.mpf("1380"), mp.mpf("1640")
    def _act(k4, ep, Vt, n0, n41, n32):
        n4 = n41 + n32
        return -(k0 + 6 * dl) * n0 + k4 * n4 + dl * n41 + ep * (n4 - Vt) ** 2
    Saa = _act(k4a, epsa, Va, N0a, N41a, N32a); Sbb = _act(k4b, epsb, Vb, N0b, N41b, N32b)
    Sab = _act(k4b, epsb, Vb, N0a, N41a, N32a); Sba = _act(k4a, epsa, Va, N0b, N41b, N32b)
    W = lambda k4, ep, Vt, n4: k4 * n4 + ep * (n4 - Vt) ** 2
    dS_vpt = (W(k4b, epsb, Vb, N41a + N32a) + W(k4a, epsa, Va, N41b + N32b)) - (W(k4a, epsa, Va, N41a + N32a) + W(k4b, epsb, Vb, N41b + N32b))
    vpt_cancel_err = float(abs((Sab + Sba) - (Saa + Sbb) - dS_vpt))
    c1 = (k4b - k4a) / (1 / Vb - 1 / Va)
    interp_err = float(abs(k4a + c1 * (1 / Vb - 1 / Va) - k4b))
    C_inf = mp.mpf("1.13e-6"); sig = mp.mpf("420"); eps = 1 / (2 * sig ** 2)
    conv_curv = float(-C_inf + 2 * eps)
    dK4 = mp.mpf("0.0005")
    drift_err = float(abs(abs(-dK4 / (2 * eps)) / sig - abs(dK4) * sig))

    # 3. EO/OE symmetrized double-swap pi-reversibility on a non-trivial 4-state chain
    pi = [mp.mpf("0.15"), mp.mpf("0.25"), mp.mpf("0.35"), mp.mpf("0.25")]
    def _rev_mat(rates):
        P = [[mp.mpf(0)] * 4 for _ in range(4)]
        for i in range(4):
            s = mp.mpf(0)
            for j in range(4):
                if i != j:
                    P[i][j] = rates[(i, j)] / pi[i]
                    s += P[i][j]
            P[i][i] = 1 - s
        return P
    rE = {(0,1): mp.mpf("0.04"), (1,0): mp.mpf("0.04"), (2,3): mp.mpf("0.06"), (3,2): mp.mpf("0.06")}
    rO = {(1,2): mp.mpf("0.05"), (2,1): mp.mpf("0.05")}
    fullE = {(i,j): rE.get((i,j), mp.mpf(0)) for i in range(4) for j in range(4) if i != j}
    fullO = {(i,j): rO.get((i,j), mp.mpf(0)) for i in range(4) for j in range(4) if i != j}
    PE, PO = _rev_mat(fullE), _rev_mat(fullO)
    eo_oe_err = mp.mpf(0)
    for x in range(4):
        for y in range(4):
            Qxy = mp.mpf("0.5") * sum(PE[x][z] * PO[z][y] + PO[x][z] * PE[z][y] for z in range(4))
            Qyx = mp.mpf("0.5") * sum(PE[y][z] * PO[z][x] + PO[y][z] * PE[z][x] for z in range(4))
            eo_oe_err = max(eo_oe_err, abs(pi[x] * Qxy - pi[y] * Qyx))

    # 4. Unconditional Living CliffordCLR Bessel root ordering K_liv < K_1 (r=5, c=0.82)
    def _R0(K): return mp.besseli(1, K) / mp.besseli(0, K)
    K1 = mp.findroot(lambda K: _R0(K) - 2 * K / mp.mpf("5"), mp.mpf("1.5"))
    Kliv = mp.findroot(lambda K: mp.mpf("0.82") * _R0(K) - 2 * K / mp.mpf("5"), mp.mpf("1.0"))

    passed = bool(
        tele_db_err < 1e-45 and vpt_cancel_err < 1e-45 and interp_err < 1e-45
        and conv_curv > 0.0 and drift_err < 1e-45 and float(eo_oe_err) < 1e-45
        and float(Kliv) < float(K1)
    )
    return {
        "passed": passed,
        "tele_db_rel_err": tele_db_err,
        "tele_db_log_shifted": True,
        "vpt_cancel_err": vpt_cancel_err,
        "vpt_1_over_V_interp_err": interp_err,
        "strict_convex_illustrative_C_inf": float(C_inf),
        "strict_convex_illustrative_sig": float(sig),
        "strict_convex_curvature_sig420": conv_curv,
        "strict_convex_scope_note": (
            "Illustrative verification of the conditional Module 119 Part 2C inequality "
            "(F'' >= -C_inf, sigma < 1/sqrt(C_inf)); does NOT establish an empirical curvature "
            "bound or measured window-centering guarantee for EXP-LP-119 CDT ladders."
        ),
        "standardized_drift_err": drift_err,
        "eo_oe_reversibility_err": float(eo_oe_err),
        "bessel_K1_r5": float(K1),
        "bessel_Kliv_r5_c082": float(Kliv),
    }


def run_engine_self_tests(lib: ctypes.CDLL, ledger: PhiloxStreamLedger) -> Dict[str, Any]:
    """Live C99 audits: G2A_local (ST1+ST2), G2A_teleport (pure/tilted/muca_B + ST2), G2B_vpt (swap cancel + half-trip RT reject)."""
    out: Dict[str, Any] = {}
    # 1. G2A_local + ST2
    m = lib.cdt_create(36, ctypes.c_uint64(ledger.derive("st_local", 0)))
    lib.cdt_set_params(m, 2.20, 0.25, 0.60, 2.0 / 6000.0, 6000.0, 0, 0.0, 800, 190000)
    lib.cdt_step_n(m, 220000)
    lib.cdt_set_params(m, 2.20, 0.916, 0.60, 0.55 / 6000.0, 6000.0, 0, 0.0, 800, 190000)
    mdb, mad = ctypes.c_double(), ctypes.c_double()
    ni, nm50, nslt4 = ctypes.c_int(), ctypes.c_int(), ctypes.c_int()
    ac = np.zeros(7, dtype=np.int32)
    lib.cdt_audit_reversibility_db(m, 20000, ctypes.byref(mdb), ctypes.byref(mad), ctypes.byref(ni), ctypes.byref(nm50), ctypes.byref(nslt4), ac.ctypes.data_as(ctypes.POINTER(ctypes.c_int)))
    nd, nbt, nbe, nbv = ctypes.c_int(), ctypes.c_int(), ctypes.c_int(), ctypes.c_int()
    chk = np.zeros(4, dtype=np.int32)
    lib.cdt_audit_pl_links(m, ctypes.byref(nd), ctypes.byref(nbt), ctypes.byref(nbe), ctypes.byref(nbv), chk.ctypes.data_as(ctypes.POINTER(ctypes.c_int)))
    out["g2a_local"] = {
        "max_db_err": float(mdb.value), "max_act_drift": float(mad.value),
        "n_irrev": int(ni.value), "n_mod50_fail": int(nm50.value),
        "pl_bad": int(nd.value + nbt.value + nbe.value + nbv.value),
        "passed": bool(mdb.value < 1e-13 and mad.value < 1e-11 and ni.value == 0 and nm50.value == 0 and (nd.value + nbt.value + nbe.value + nbv.value) == 0),
    }
    lib.cdt_destroy(m)

    # 2. G2A_teleport across pure Boltzmann, linear tilt lam=0.04, and non-linear muca_B table!
    B_test = np.array([2.5 * math.sin(6.0 * i / 64.0) + 1.5 * (i / 64.0) ** 2 for i in range(65)], dtype=np.float64)
    tele_cases = {}
    for idx_c, (cname, lam_v, mg, tol) in enumerate([
        ("pure_boltzmann", 0.0, 0.0, 1e-13),
        ("tilted_lam004",  0.04, 0.0, 1e-11),
        ("muca_B_gamma07", 0.0, 0.7, 1e-11),
    ]):
        mt = lib.cdt_create(36, ctypes.c_uint64(ledger.derive("st_tele", idx_c)))
        lib.cdt_set_params(mt, 2.20, 0.25, 0.60, 2.0 / 6000.0, 6000.0, 0, 0.0, 800, 190000)
        lib.cdt_step_n(mt, 220000)
        lib.cdt_set_params(mt, 2.20, 0.916, 0.60, 0.55 / 6000.0, 6000.0, 0, 0.0, 800, 190000)
        lib.cdt_sync_r1(mt)
        lib.cdt_set_lam_r1(mt, lam_v)
        lib.cdt_set_muca(mt, mg, 6000.0 / 4.2, 64, B_test.ctypes.data_as(ctypes.POINTER(ctypes.c_double)))
        tdb, tacc, tm50 = ctypes.c_double(), ctypes.c_int(), ctypes.c_int()
        lib.cdt_audit_teleport_db(mt, 15000, ctypes.byref(tdb), ctypes.byref(tacc), ctypes.byref(tm50))
        nd, nbt, nbe, nbv = ctypes.c_int(), ctypes.c_int(), ctypes.c_int(), ctypes.c_int()
        chk = np.zeros(4, dtype=np.int32)
        lib.cdt_audit_pl_links(mt, ctypes.byref(nd), ctypes.byref(nbt), ctypes.byref(nbe), ctypes.byref(nbv), chk.ctypes.data_as(ctypes.POINTER(ctypes.c_int)))
        sy = float(lib.cdt_r1_sync_err(mt))
        plb = int(nd.value + nbt.value + nbe.value + nbv.value)
        tele_cases[cname] = {
            "max_db_err": float(tdb.value), "acc": int(tacc.value), "attempts": 15000,
            "acc_rate": round(float(tacc.value) / 15000.0, 4),
            "mod50_fail": int(tm50.value), "pl_bad": plb, "r1_sync_err": sy,
            "passed": bool(tdb.value < tol and tacc.value > 10000 and tm50.value == 0 and plb == 0 and sy < 1e-9),
        }
        lib.cdt_destroy(mt)
    out["g2a_teleport"] = {
        "cases": tele_cases,
        "same_slice_note": (
            "cdt_move_teleport_28_82 permits strictly vertex-disjoint same-slice proposals "
            "(ts_add == ts_rem), which preserve exact detailed balance and global simplex counts "
            "with zero net inter-slice 3-volume transport."
        ),
        "passed": all(v["passed"] for v in tele_cases.values()),
    }

    # 3. G2B_vpt: live C swap cancellation DB check + live C half-trip RT rejection test!
    m0 = lib.cdt_create(28, ctypes.c_uint64(ledger.derive("st_vpt", 0)))
    m1 = lib.cdt_create(28, ctypes.c_uint64(ledger.derive("st_vpt", 1)))
    lib.cdt_set_params(m0, 2.20, 0.25, 0.60, 2.0 / 5000.0, 5000.0, 0, 0.0, 800, 190000)
    lib.cdt_set_params(m1, 2.20, 0.25, 0.60, 2.0 / 3200.0, 3200.0, 0, 0.0, 800, 190000)
    lib.cdt_step_n(m0, 180000); lib.cdt_step_n(m1, 140000)
    lib.cdt_set_params(m0, 2.20, 0.916, 0.60, 0.14 / 5000.0, 5000.0, 0, 0.0, 800, 190000)
    lib.cdt_set_params(m1, 2.20, 0.919, 0.60, 1.0 / (2.0 * 400.0 ** 2), 3200.0, 0, 0.0, 800, 190000)
    sw_err = ctypes.c_double()
    ht_rt, ft_rt = ctypes.c_int(), ctypes.c_int()
    lib.cdt_audit_vpt_swap_and_rt(
        m0, m1, 0.916, 0.14 / 5000.0, 5000.0, 0.919, 1.0 / (2.0 * 400.0 ** 2), 3200.0,
        ctypes.byref(sw_err), ctypes.byref(ht_rt), ctypes.byref(ft_rt),
    )
    lib.cdt_destroy(m0); lib.cdt_destroy(m1)
    out["g2b_vpt_swap_and_rt"] = {
        "swap_action_cancel_err": float(sw_err.value),
        "half_trip_rt": int(ht_rt.value),
        "full_trip_rt": int(ft_rt.value),
        "passed": bool(sw_err.value < 1e-11 and ht_rt.value == 0 and ft_rt.value == 1),
    }
    out["all_passed"] = bool(out["g2a_local"]["passed"] and out["g2a_teleport"]["passed"] and out["g2b_vpt_swap_and_rt"]["passed"])
    return out


def calibrate_k4_at_volume(
    lib: ctypes.CDLL, T: int, k0: float, delta: float, V_tgt: float,
    seeds: List[int], tele_pm: int, dev_mode: bool, K4_guess: float = 0.916,
) -> float:
    """Accurate post-r32-thermalization K4 calibration at total 4-volume V_tgt across 8 parallel chains."""
    n_c = len(seeds)
    eps_c = 0.65 / V_tgt
    K4 = float(K4_guess)
    reps = (ctypes.c_void_p * n_c)()
    k0c = (ctypes.c_double * n_c)(*([k0] * n_c))
    dlc = (ctypes.c_double * n_c)(*([delta] * n_c))
    k4c = (ctypes.c_double * n_c)(*([K4] * n_c))
    epc = (ctypes.c_double * n_c)(*([eps_c] * n_c))
    vc = (ctypes.c_double * n_c)(*([V_tgt] * n_c))
    sdc = (ctypes.c_uint64 * n_c)(*[int(s) for s in seeds])
    csc = (ctypes.c_int * n_c)(*([0] * n_c))
    lib.cdt_vpt_parallel_grow_gen(reps, n_c, min(n_c, 8), T, k0c, dlc, k4c, epc, vc, sdc, csc, tele_pm, 20 * T, 190000)

    o0 = np.zeros(n_c); o4 = np.zeros(n_c); o41 = np.zeros(n_c); or1 = np.zeros(n_c)
    p0 = o0.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    p4 = o4.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    p41 = o41.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    pr1 = or1.ctypes.data_as(ctypes.POINTER(ctypes.c_double))

    n_th = 2 if dev_mode else (6 if V_tgt >= 5000 else 4)
    th_step = 180000 if dev_mode else 500000
    for _ in range(n_th):
        lib.cdt_pool_step_independent(reps, n_c, min(n_c, 8), th_step)
        lib.cdt_vpt_get_slot_stats(reps, n_c, p0, p4, p41, pr1)
        K4 = float(np.clip(K4 + np.clip(1.6 * eps_c * (float(np.mean(o4)) - V_tgt), -0.03, 0.03), 0.25, 2.20))
        for i in range(n_c):
            lib.cdt_set_params(reps[i], k0, K4, delta, eps_c, V_tgt, 0, 0.0, 20 * T, 190000)

    n_pol = 3 if dev_mode else 6
    p_step = 50000 if dev_mode else 95000
    for _ in range(n_pol):
        n4_avg = 0.0
        for _ in range(3):
            lib.cdt_pool_step_independent(reps, n_c, min(n_c, 8), p_step)
            lib.cdt_vpt_get_slot_stats(reps, n_c, p0, p4, p41, pr1)
            n4_avg += float(np.mean(o4))
        n4_avg /= 3.0
        K4 = float(np.clip(K4 + np.clip(1.8 * eps_c * (n4_avg - V_tgt), -0.015, 0.015), 0.25, 2.20))
        for i in range(n_c):
            lib.cdt_set_params(reps[i], k0, K4, delta, eps_c, V_tgt, 0, 0.0, 20 * T, 190000)
    for i in range(n_c):
        lib.cdt_destroy(reps[i])
    return K4


def build_convex_vpt_schedule(
    V_target: float, V_min: float, K4_top: float, K4_bot: float,
    M: int, max_sig: float, eps0: Optional[float] = None,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, float]:
    """Strictly-convex 1-parameter signed 1/V finite-size Volume-PT schedule (Module 119 Part 2)."""
    if eps0 is None:
        eps0 = VPT_EPS0_COEFF / V_target
    sig0 = 1.0 / math.sqrt(2.0 * eps0)
    sig_raw = np.zeros(M, dtype=np.float64)
    sig_raw[0] = sig0
    for k in range(1, M):
        sig_raw[k] = min(sig_raw[k - 1] * 1.50, max_sig)
    sig_raw[-1] = min(sig_raw[-1], 0.22 * V_min)
    pair_w = np.sqrt(sig_raw[:-1] ** 2 + sig_raw[1:] ** 2)
    scale_d = (V_target - V_min) / float(np.sum(pair_w))
    if scale_d > 1.38:
        for _ in range(3):
            for k in range(1, M - 1):
                sig_raw[k] = min(sig_raw[k] * min(scale_d / 1.22, 1.22), sig_raw[k - 1] * 1.58, max_sig * 1.25)
            pair_w = np.sqrt(sig_raw[:-1] ** 2 + sig_raw[1:] ** 2)
            scale_d = (V_target - V_min) / float(np.sum(pair_w))
    V_arr = np.zeros(M, dtype=np.float64)
    V_arr[0] = V_target
    for k in range(M - 1):
        V_arr[k + 1] = V_arr[k] - scale_d * pair_w[k]
    V_arr[-1] = V_min
    eps_arr = 1.0 / (2.0 * sig_raw * sig_raw)
    eps_arr[0] = eps0
    c1 = (K4_bot - K4_top) / (1.0 / V_min - 1.0 / V_target)
    k4_arr = K4_top + c1 * (1.0 / V_arr - 1.0 / V_target)
    k4_arr[0] = K4_top
    return V_arr, eps_arr, k4_arr, float(scale_d)


def run_fixed_hamiltonian_vpt_or_local(
    lib: ctypes.CDLL, T: int, k0: float, delta: float, target_N4: float, V_min: float,
    M: int, max_sig: float, K4_top: float, K4_bot: float,
    cold: bool, enable_vpt_swaps: bool, tele_pm: int,
    burn_blks: int, prod_blks: int, rpb: int, spr: int,
    seeds: List[int], swap_seed: int, dev_mode: bool, export_dH: bool = True,
) -> Dict[str, Any]:
    """Run one 100% FIXED-HAMILTONIAN ensemble (strictly unbiased slot 0, ZERO auxiliary bias!):
      - enable_vpt_swaps=True : Strictly-Convex Finite-Size V-PT across V_arr[0..M-1]
      - enable_vpt_swaps=False: Matched-budget M independent chains all at (V_0, K4_top, eps0)!
    100% equal total moves across algorithms & starts; zero early stopping; per-round C span tracking!"""
    t0 = time.time()
    eps0 = VPT_EPS0_COEFF / target_N4
    if enable_vpt_swaps:
        V_arr, eps_arr, k4_arr, d_over_sig = build_convex_vpt_schedule(target_N4, V_min, K4_top, K4_bot, M, max_sig, eps0)
    else:
        V_arr = np.full(M, target_N4, dtype=np.float64)
        eps_arr = np.full(M, eps0, dtype=np.float64)
        k4_arr = np.full(M, K4_top, dtype=np.float64)
        d_over_sig = 0.0

    reps = (ctypes.c_void_p * M)()
    k0_c = (ctypes.c_double * M)(*([k0] * M))
    dl_c = (ctypes.c_double * M)(*([delta] * M))
    k4_c = (ctypes.c_double * M)(*k4_arr)
    eps_c = (ctypes.c_double * M)(*eps_arr)
    V_c = (ctypes.c_double * M)(*V_arr)
    sd_c = (ctypes.c_uint64 * M)(*[int(s) for s in seeds])
    cs_c = (ctypes.c_int * M)(*([1 if cold else 0] * M))
    lib.cdt_vpt_parallel_grow_gen(reps, M, min(M, 8), T, k0_c, dl_c, k4_c, eps_c, V_c, sd_c, cs_c, tele_pm, 20 * T, 190000)

    swap_rng = (ctypes.c_uint64 * 2)(
        ((swap_seed * 6364136223846793005 + 1442695040888963407) & 0xFFFFFFFFFFFFFFFF) | 1,
        ((swap_seed * 2862933555777941757 + 3037000493) & 0xFFFFFFFFFFFFFFFF) | 1,
    )
    wid = (ctypes.c_int * M)(*range(M))
    ws = (ctypes.c_int * M)(*[1 if i == 0 else 0 for i in range(M)])
    wmin = (ctypes.c_int * M)(*range(M))
    wmax = (ctypes.c_int * M)(*range(M))
    satt = (ctypes.c_int64 * max(1, M - 1))(*([0] * max(1, M - 1)))
    sacc = (ctypes.c_int64 * max(1, M - 1))(*([0] * max(1, M - 1)))

    # Initial r32 thermalization with swaps OFF (identical across all algorithms!)
    r32_th_steps = 300000 if dev_mode else 1200000
    eps_cal = np.array([max(eps_arr[k], 0.50 / V_arr[k]) for k in range(M)], dtype=np.float64)
    eps_cal_c = (ctypes.c_double * M)(*eps_cal)
    lib.cdt_vpt_run_block(reps, k4_c, eps_cal_c, V_c, M, min(M, 8), 1, r32_th_steps, 0, swap_rng, wid, ws, None, None, satt, sacc)

    # Burn-in (identical total moves across algorithms!)
    for _ in range(burn_blks):
        lib.cdt_vpt_run_block(reps, k4_c, eps_c, V_c, M, min(M, 8), rpb, spr, int(enable_vpt_swaps), swap_rng, wid, ws, None, None, satt, sacc)

    # Reset 3-state full-return RT FSM, per-round span tracker, and swap counters cleanly at production entry!
    for i in range(M):
        wid[i] = i
        ws[i] = 1 if i == 0 else 0
        wmin[i] = i
        wmax[i] = i
    for i in range(M - 1):
        satt[i] = 0
        sacc[i] = 0

    st_buf = np.zeros(18, dtype=np.float64); sv3_buf = np.zeros(T, dtype=np.int32)
    st_p = st_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    sv3_p = sv3_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
    oN0 = np.zeros(M); oN4 = np.zeros(M); oN41 = np.zeros(M); oR1 = np.zeros(M)
    pN0 = oN0.ctypes.data_as(ctypes.POINTER(ctypes.c_double)); pN4 = oN4.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    pN41 = oN41.ctypes.data_as(ctypes.POINTER(ctypes.c_double)); pR1 = oR1.ctypes.data_as(ctypes.POINTER(ctypes.c_double))

    rt_tot = 0
    slot_N4_sum = np.zeros(M, dtype=np.float64)
    slot_R1_sum = np.zeros(M, dtype=np.float64)
    profs, r1_s, r32_s, omax_s, n0n4_s, prt_s, vmax_s = [], [], [], [], [], [], []
    n4_s, n41_s, n32_s, n0_s, all_chains_r1 = [], [], [], [], []

    for _ in range(prod_blks):
        rt_tot += int(lib.cdt_vpt_run_block(reps, k4_c, eps_c, V_c, M, min(M, 8), rpb, spr, int(enable_vpt_swaps), swap_rng, wid, ws, wmin, wmax, satt, sacc))
        lib.cdt_get_stats(reps[0], st_p, sv3_p, None, None)
        profs.append(sv3_buf.copy())
        r1_s.append(float(lib.cdt_get_r1_exact(reps[0])) / max(float(st_buf[4]) / 2.0, 1.0))
        r32_s.append(float(st_buf[5]) / max(float(st_buf[4]), 1.0))
        omax_s.append(float(st_buf[12]))
        n0n4_s.append(float(st_buf[0]) / max(float(st_buf[6]), 1.0))
        prt_s.append(_compute_pr_t(sv3_buf))
        vmax_s.append(float(st_buf[9]))
        n4_s.append(float(st_buf[6]))
        n41_s.append(float(st_buf[4]))
        n32_s.append(float(st_buf[5]))
        n0_s.append(float(st_buf[0]))
        lib.cdt_vpt_get_slot_stats(reps, M, pN0, pN4, pN41, pR1)
        slot_N4_sum += oN4
        slot_R1_sum += oR1
        if not enable_vpt_swaps:
            all_chains_r1.append(float(np.mean(oR1)))

    # Export dual on strictly unbiased slot 0 for geodesic dH
    dH_geo = float("nan")
    lib.cdt_get_stats(reps[0], st_p, sv3_p, None, None)
    if export_dH:
        N4_fin = int(st_buf[6])
        nbr5 = np.zeros((N4_fin, 5), dtype=np.int32)
        v5 = np.zeros((N4_fin, 5), dtype=np.int32)
        t_simp = np.zeros(N4_fin, dtype=np.int32)
        stype = np.zeros(N4_fin, dtype=np.int32)
        lib.cdt_export_dual(
            reps[0], nbr5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            v5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            t_simp.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            stype.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        )
        dH_geo = float(m078.compute_dH_geo(lib, nbr5, t_simp, sv3_buf, seed=seeds[0] + 31))

    all_mod50 = True
    max_sync = 0.0
    tele_att_sum, tele_acc_sum = 0, 0
    for i in range(M):
        all_mod50 = all_mod50 and (int(lib.cdt_verify_mod50(reps[i])) == 0)
        max_sync = max(max_sync, float(lib.cdt_r1_sync_err(reps[i])))
        ta, tc = ctypes.c_int64(), ctypes.c_int64()
        lib.cdt_get_tele_stats(reps[i], ctypes.byref(ta), ctypes.byref(tc))
        tele_att_sum += int(ta.value); tele_acc_sum += int(tc.value)
        lib.cdt_destroy(reps[i])
    assert all_mod50, "mod50 check failed!"

    al = m078.com_align_profiles(np.array(profs, dtype=np.int32))
    n4_m = float(np.mean(n4_s)); n41_m = float(np.mean(n41_s))
    c3 = m078.fit_cos3_profile(np.mean(al, axis=0), n4_m)
    ms = m078.analyze_minisuperspace_zero_mode_free(al, n4_m, n41_m, c3["w"], [len(al)], True)
    phase = m078.classify_cdt_phase(c3["R2"], float(np.mean(omax_s)), float(np.mean(r32_s)), float(np.mean(n0n4_s)), float(np.mean(vmax_s)))

    accs = [round(float(sacc[k]) / max(float(satt[k]), 1.0), 3) for k in range(M - 1)] if enable_vpt_swaps else []
    spans = [int(wmax[w] - wmin[w]) for w in range(M)] if enable_vpt_swaps else [0] * M
    h = max(1, len(r1_s) // 2)
    q = max(1, len(r1_s) // 4)
    dr1_split = abs(float(np.mean(r1_s[h:])) - float(np.mean(r1_s[:h])))
    dr32_split = abs(float(np.mean(r32_s[h:])) - float(np.mean(r32_s[:h])))
    regime = "fixed_hamiltonian_vpt_teleport" if enable_vpt_swaps else ("fixed_hamiltonian_teleport_only" if tele_pm > 0 else "fixed_hamiltonian_local_only")

    return {
        "T": T, "kappa0": k0, "delta": delta, "target_N4": target_N4, "V_min": V_min, "M": M,
        "K4_top": K4_top, "K4_bot": K4_bot, "K4_crit": K4_top,
        "sampling_regime": regime, "cold": cold, "enable_vpt_swaps": enable_vpt_swaps,
        "tele_permille": tele_pm, "tele_att": tele_att_sum, "tele_acc": tele_acc_sum,
        "tele_acc_rate": round(float(tele_acc_sum) / max(float(tele_att_sum), 1.0), 4) if tele_att_sum > 0 else 0.0,
        "d_over_sig": d_over_sig,
        "V_schedule": [round(float(x), 1) for x in V_arr],
        "sig_schedule": [round(1.0 / math.sqrt(2.0 * float(e)), 1) for e in eps_arr],
        "K4_schedule": [round(float(x), 6) for x in k4_arr],
        "slot_N4_mean": [round(float(x / prod_blks), 1) for x in slot_N4_sum],
        "slot_R1_mean": [round(float(x / prod_blks), 4) for x in slot_R1_sum],
        "total_moves_after_growth": int(M * (r32_th_steps + (burn_blks + prod_blks) * rpb * spr)),
        "prod_samples": len(profs),
        "round_trips": int(rt_tot),
        "walker_spans": spans,
        "max_walker_span": int(max(spans)),
        "med_walker_span": float(np.median(spans)),
        "swap_acc_rates": accs,
        "min_swap_acc": float(min(accs)) if accs else 0.0,
        "med_swap_acc": float(np.median(accs)) if accs else 0.0,
        "mu_vol": float(2.0 * eps0 * (n4_m - target_N4)),
        "N4_mean": n4_m, "r32_mean": float(np.mean(r32_s)), "N0_N4_mean": float(np.mean(n0n4_s)),
        "Omax_mean": float(np.mean(omax_s)), "PR_t_mean": float(np.mean(prt_s)),
        "R1_prod_mean": float(np.mean(r1_s)), "R1_prod_sd": float(np.std(r1_s)),
        "R1_q1": float(np.mean(r1_s[:q])), "R1_q4": float(np.mean(r1_s[-q:])),
        "R1_prod_split_diff": dr1_split, "r32_prod_split_diff": dr32_split,
        "all_chains_R1_mean": float(np.mean(all_chains_r1)) if all_chains_r1 else float(np.mean(r1_s)),
        "cos3_fit": c3, "stalk_over_A": float(c3["v_stalk"] / max(c3["A"], 1.0)),
        "phase": phase, "dH_geo": dH_geo,
        "a_lPl_2d": float(ms["method_A"]["a_lPl_2d"]),
        "a_lPl_2d_se": float(ms["method_A"]["a_lPl_2d_se"]),
        "a_lPl_2d_debiased": float(ms["method_A"]["a_lPl_2d_debiased"]),
        "mod50_ok": all_mod50, "max_r1_sync_err_end": max_sync,
        "r1_sync_err_note": "Evaluated after block-end cdt_sync_r1 resynchronization; live un-resynced drift is verified inside G2A_teleport.",
        "profs": [p.tolist() for p in profs],
        "omax_s": omax_s, "r32_s": r32_s, "n0n4_s": n0n4_s, "prt_s": prt_s, "vmax_s": vmax_s,
        "r1_s": r1_s, "n4_s": n4_s, "n41_s": n41_s, "n32_s": n32_s, "n0_s": n0_s,
        "elapsed_s": round(time.time() - t0, 2),
    }


def run_part1b_1d_umbrella_obstruction(lib: ctypes.CDLL, ledger: PhiloxStreamLedger, dev_mode: bool) -> Dict[str, Any]:
    """Part 1B Direct Orthogonal-Obstruction Control at 18k (T=56, S0) (Module 119 Part 3A):
    Equilibrates Warm & Cold locally first (3.5M moves in conf), then applies identical 1D harmonic R1
    umbrellas at u0 in [0.22, 0.38, 0.54] to directly verify opposing mean forces dF/du_W > 0 > dF/du_C
    and orthogonal N0/N4 separation."""
    t0 = time.time()
    N4, T = (8000.0, 36) if dev_mode else (18000.0, 56)
    u_centers = [0.22, 0.38, 0.54]
    M = len(u_centers)
    kappa = 1200.0
    eps_vol = 0.55 / N4
    scale = N4 / 4.2
    K4_sh = calibrate_k4_at_volume(lib, T, 2.20, 0.60, N4, [ledger.derive("p1b_k4", i) for i in range(4)], TELEPORT_PERMILLE, dev_mode)

    st = np.zeros(18, dtype=np.float64); sv3 = np.zeros(T, dtype=np.int32)
    st_p = st.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    sv3_p = sv3.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
    u_grid = np.linspace(0.0, 1.0, 65, dtype=np.float64)
    B_wins = [0.5 * kappa * (u_grid - u0) ** 2 for u0 in u_centers]

    res = {"N4": N4, "T": T, "kappa": kappa, "K4_shared": K4_sh, "u_centers": u_centers}
    for tag, cold in [("warm", False), ("cold", True)]:
        reps = (ctypes.c_void_p * M)()
        k0c = (ctypes.c_double * M)(*([2.20] * M))
        dlc = (ctypes.c_double * M)(*([0.60] * M))
        k4c = (ctypes.c_double * M)(*([K4_sh] * M))
        epc = (ctypes.c_double * M)(*([eps_vol] * M))
        vc = (ctypes.c_double * M)(*([N4] * M))
        sdc = (ctypes.c_uint64 * M)(*[ledger.derive(f"p1b_{tag}", i) for i in range(M)])
        csc = (ctypes.c_int * M)(*([1 if cold else 0] * M))
        lib.cdt_vpt_parallel_grow_gen(reps, M, M, T, k0c, dlc, k4c, epc, vc, sdc, csc, TELEPORT_PERMILLE, 20 * T, 190000)
        # Pre-equilibrate UNBIASED first so r32 reaches equilibrium!
        lib.cdt_pool_step_independent(reps, M, M, 400000 if dev_mode else 3200000)
        # Activate 1D R1 harmonic umbrellas and equilibrate!
        for k in range(M):
            lib.cdt_set_muca(reps[k], 1.0, scale, 64, B_wins[k].ctypes.data_as(ctypes.POINTER(ctypes.c_double)))
            lib.cdt_sync_r1(reps[k])
        lib.cdt_pool_step_independent(reps, M, M, 350000 if dev_mode else 2200000)
        wins = []
        u_samp = [[] for _ in range(M)]; r32_samp = [[] for _ in range(M)]; n0n4_samp = [[] for _ in range(M)]
        n_ch = 6 if dev_mode else 14
        ch_st = 40000 if dev_mode else 100000
        for _ in range(n_ch):
            lib.cdt_pool_step_independent(reps, M, M, ch_st)
            for k in range(M):
                lib.cdt_get_stats(reps[k], st_p, sv3_p, None, None)
                u_samp[k].append(float(lib.cdt_get_r1_exact(reps[k])) / scale)
                r32_samp[k].append(float(st[5]) / max(float(st[4]), 1.0))
                n0n4_samp[k].append(float(st[0]) / max(float(st[6]), 1.0))
        for k in range(M):
            um = float(np.mean(u_samp[k]))
            wins.append({
                "u0": float(u_centers[k]), "u_mean": um, "u_sd": float(np.std(u_samp[k])),
                "dF_du": float(-kappa * (um - u_centers[k])),
                "r32_mean": float(np.mean(r32_samp[k])),
                "N0_N4_mean": float(np.mean(n0n4_samp[k])),
            })
            lib.cdt_destroy(reps[k])
        res[tag] = wins

    # Compare mid window u0=0.38 (index 1) and cross-matched windows
    w_mid = res["warm"][1]; c_mid = res["cold"][1]
    res["opposing_force_mid"] = bool(w_mid["dF_du"] > 0.0 and c_mid["dF_du"] < 0.0)
    res["mid_force_gap"] = float(w_mid["dF_du"] - c_mid["dF_du"])
    res["mid_N0_N4_gap"] = float(w_mid["N0_N4_mean"] - c_mid["N0_N4_mean"])
    res["elapsed_s"] = round(time.time() - t0, 2)
    return res


def run_part2_3arm_tier_parallel(
    lib: ctypes.CDLL, tier_cfg: Dict[str, Any], ledger: PhiloxStreamLedger, dev_mode: bool,
) -> Dict[str, List[Dict[str, Any]]]:
    """Part 2: Run all 3 arms (Living Coupled c(G), Uncoupled c=1, Frozen Null) from BOTH opposite
    phase extremes (InitB_PhaseB & InitA_PhaseA_Warm) in parallel across 8 threads with 100% IDENTICAL
    fixed budgets and T(28 + 82) non-local teleportation active symmetrically on every chain!"""
    t0_tier = time.time()
    T = int(tier_cfg["T"]); target_N4 = float(tier_cfg["N4"])
    eps_vol = LIVING_EPS_COEFF / target_N4
    min_N4, max_N4 = 20 * T, 190000
    ad_ep = int(tier_cfg["liv_ad_ep"]); ad_st = int(tier_cfg["liv_ad_steps"])
    pr_ep = int(tier_cfg["liv_prod_ep"]); pr_st = int(tier_cfg["liv_prod_steps"])

    # Build flat list of chain specs for this tier (up to 8 chains => runs 100% simultaneously on 8 cores!)
    specs: List[Dict[str, Any]] = []
    for arm, rpi in [
        ("living_coupled", int(tier_cfg["liv_reps_per_init"])),
        ("uncoupled_c1",   int(tier_cfg["ctrl_reps_per_init"])),
        ("frozen_null",    int(tier_cfg["ctrl_reps_per_init"])),
    ]:
        for ic in EXTREME_INITS:
            for r in range(rpi):
                specs.append({"arm": arm, "init_cfg": ic, "rep": r, "seed": ledger.derive(f"p2_{tier_cfg['tier']}_{arm}_{ic['init_id']}", r)})
    C = len(specs)
    reps = (ctypes.c_void_p * C)()
    k0_arr = [float(sp["init_cfg"]["kappa0"]) for sp in specs]
    dl_arr = [float(sp["init_cfg"]["delta"]) for sp in specs]
    k4_arr = [float(sp["init_cfg"]["K4_init"]) for sp in specs]
    ep_arr = [eps_vol] * C
    V_arr = [target_N4] * C
    sd_arr = [int(sp["seed"]) for sp in specs]
    cs_arr = [1 if sp["init_cfg"]["cold"] else 0 for sp in specs]

    lib.cdt_vpt_parallel_grow_gen(
        reps, C, min(C, 8), T,
        (ctypes.c_double * C)(*k0_arr), (ctypes.c_double * C)(*dl_arr),
        (ctypes.c_double * C)(*k4_arr), (ctypes.c_double * C)(*ep_arr), (ctypes.c_double * C)(*V_arr),
        (ctypes.c_uint64 * C)(*sd_arr), (ctypes.c_int * C)(*cs_arr),
        TELEPORT_PERMILLE, min_N4, max_N4,
    )

    st_buf = np.zeros(18, dtype=np.float64); sv3_buf = np.zeros(T, dtype=np.int32); cen_buf = np.zeros(26, dtype=np.float64)
    st_p = st_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    sv3_p = sv3_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
    cen_p = cen_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))

    # Per-chain state
    K_SL = [m078.cdt_to_couplings(k0_arr[i], dl_arr[i])[0] for i in range(C)]
    K_TL = [m078.cdt_to_couplings(k0_arr[i], dl_arr[i])[1] for i in range(C)]
    k0_cur = list(k0_arr); dl_cur = list(dl_arr); k4_cur = list(k4_arr)
    hit_clamp = [False] * C
    k0_tr = [[k0_cur[i]] for i in range(C)]; dl_tr = [[dl_cur[i]] for i in range(C)]
    csl_tr: List[List[float]] = [[] for _ in range(C)]; ctl_tr: List[List[float]] = [[] for _ in range(C)]
    init_diags: List[Dict[str, float]] = []

    for i in range(C):
        lib.cdt_get_stats(reps[i], st_p, sv3_p, None, None)
        lib.cdt_get_living_census(reps[i], cen_p)
        csl_tr[i].append(float(cen_buf[20])); ctl_tr[i].append(float(cen_buf[23]))
        r32_i = float(st_buf[5] / max(st_buf[4], 1.0))
        om_i = float(st_buf[12])
        n0n4_i = float(st_buf[0] / max(st_buf[6], 1.0))
        vmax_i = float(st_buf[9])
        c3_i = m078.fit_cos3_profile(sv3_buf.astype(np.float64), float(st_buf[6]))
        ph_i = m078.classify_cdt_phase(float(c3_i["R2"]), om_i, r32_i, n0n4_i, vmax_i)
        init_diags.append({
            "r32_init": r32_i,
            "Omax_init": om_i,
            "R1_init": float(lib.cdt_get_r1_exact(reps[i])) / max(float(st_buf[4]) / 2.0, 1.0),
            "N0_N4_init": n0n4_i,
            "vmax_frac_init": vmax_i,
            "cos3_R2_init": float(c3_i["R2"]),
            "post_growth_phase": ph_i,
            "c_sl_init": float(cen_buf[20]), "c_tl_init": float(cen_buf[23]),
        })

    def _epoch_update(eta_val: float, k4_gain: float) -> None:
        for i in range(C):
            lib.cdt_get_stats(reps[i], st_p, sv3_p, None, None)
            lib.cdt_get_living_census(reps[i], cen_p)
            m_n4 = float(st_buf[6])
            mu_cur = 2.0 * eps_vol * (m_n4 - target_N4)
            k4_cur[i] += max(-0.14, min(0.14, k4_gain * mu_cur))
            csl_l, ctl_l = float(cen_buf[20]), float(cen_buf[23])
            csl_tr[i].append(csl_l); ctl_tr[i].append(ctl_l)
            arm = specs[i]["arm"]
            if arm != "frozen_null":
                csl_u = csl_l if arm == "living_coupled" else 1.0
                ctl_u = ctl_l if arm == "living_coupled" else 1.0
                ksl_n = m078.clr_ode_substep(K_SL[i], 5.0, csl_u, eta_step=eta_val, n_sub=16, K_min=0.02)
                ktl_n = m078.clr_ode_substep(K_TL[i], 7.0, ctl_u, eta_step=eta_val, n_sub=16, K_min=0.02)
                k0_r, dl_r = m078.couplings_to_cdt(ksl_n, ktl_n)
                if k0_r < -4.0 or k0_r > 9.0 or dl_r < -1.5 or dl_r > 2.5:
                    hit_clamp[i] = True
                k0_n = max(-4.0, min(9.0, k0_r)); dl_n = max(-1.5, min(2.5, dl_r))
                dk0_s, ddl_s = k0_n - k0_cur[i], dl_n - dl_cur[i]
                dK4_c = ((dk0_s + 6.0 * ddl_s) * float(st_buf[0]) - ddl_s * float(st_buf[4])) / max(m_n4, 1.0)
                k4_cur[i] += max(-0.18, min(0.18, dK4_c))
                K_SL[i], K_TL[i] = ksl_n, ktl_n
                k0_cur[i], dl_cur[i] = k0_n, dl_n
            k0_tr[i].append(k0_cur[i]); dl_tr[i].append(dl_cur[i])
            lib.cdt_set_params(reps[i], k0_cur[i], k4_cur[i], dl_cur[i], eps_vol, target_N4, 0, 0.0, min_N4, max_N4)

    # Phase 1: Adiabatic Living adaptation (100% identical across all 3 arms!)
    for _ in range(ad_ep):
        lib.cdt_pool_step_independent(reps, C, min(C, 8), ad_st)
        _epoch_update(eta_val=1.75, k4_gain=0.55)

    # Phase 2: Fixed-Budget Observation Window (record geometry BEFORE updating couplings — exact pairing!)
    prod_data = [{k: [] for k in ("profs","k0","dl","KSL","KTL","K4","csl","ctl","r1","r32","omax","n0n4","prt","vmax","n4","n41","n32","n0")} for _ in range(C)]
    for _ in range(pr_ep):
        lib.cdt_pool_step_independent(reps, C, min(C, 8), pr_st)
        for i in range(C):
            lib.cdt_get_stats(reps[i], st_p, sv3_p, None, None)
            lib.cdt_get_living_census(reps[i], cen_p)
            pd = prod_data[i]
            pd["profs"].append(sv3_buf.copy())
            pd["k0"].append(k0_cur[i]); pd["dl"].append(dl_cur[i])
            pd["KSL"].append(K_SL[i]); pd["KTL"].append(K_TL[i]); pd["K4"].append(k4_cur[i])
            pd["csl"].append(float(cen_buf[20])); pd["ctl"].append(float(cen_buf[23]))
            pd["r1"].append(float(lib.cdt_get_r1_exact(reps[i])) / max(float(st_buf[4]) / 2.0, 1.0))
            pd["r32"].append(float(st_buf[5]) / max(float(st_buf[4]), 1.0))
            pd["omax"].append(float(st_buf[12]))
            pd["n0n4"].append(float(st_buf[0]) / max(float(st_buf[6]), 1.0))
            pd["prt"].append(_compute_pr_t(sv3_buf))
            pd["vmax"].append(float(st_buf[9]))
            pd["n4"].append(float(st_buf[6])); pd["n41"].append(float(st_buf[4]))
            pd["n32"].append(float(st_buf[5])); pd["n0"].append(float(st_buf[0]))
        _epoch_update(eta_val=1.15, k4_gain=0.35)

    cut = pr_ep // 3
    grouped: Dict[str, List[Dict[str, Any]]] = {"living_coupled": [], "uncoupled_c1": [], "frozen_null": []}
    for i in range(C):
        ok50 = (int(lib.cdt_verify_mod50(reps[i])) == 0)
        assert ok50, f"mod50 failed on Part 2 chain {i}"
        lib.cdt_destroy(reps[i])
        pd = prod_data[i]
        profs_t = pd["profs"][cut:]
        al = m078.com_align_profiles(np.array(profs_t, dtype=np.int32))
        n4_m = float(np.mean(pd["n4"][cut:])); n41_m = float(np.mean(pd["n41"][cut:]))
        c3 = m078.fit_cos3_profile(np.mean(al, axis=0), n4_m)
        arm = specs[i]["arm"]
        k4_t = pd["K4"][cut:]
        k0_t = pd["k0"][cut:]
        ht = max(1, len(k0_t) // 2)
        rec = {
            "arm": arm, "init_id": specs[i]["init_cfg"]["init_id"], "rep": int(specs[i]["rep"]),
            "T": T, "target_N4": target_N4,
            "sampling_regime": "adaptive_k4_frozen_couplings" if arm == "frozen_null" else "adaptive_nonstationary_living_trajectory",
            "kappa0_init": k0_arr[i], "delta_init": dl_arr[i], "init_diagnostics": init_diags[i],
            "kappa0_tail_mean": float(np.mean(k0_t)), "kappa0_tail_sd": float(np.std(k0_t)),
            "kappa0_tail_half_drift": float(np.mean(k0_t[ht:]) - np.mean(k0_t[:ht])),
            "delta_tail_mean": float(np.mean(pd["dl"][cut:])), "delta_tail_sd": float(np.std(pd["dl"][cut:])),
            "K_SL_tail_mean": float(np.mean(pd["KSL"][cut:])), "K_TL_tail_mean": float(np.mean(pd["KTL"][cut:])),
            "c_sl_tail_mean": float(np.mean(pd["csl"][cut:])), "c_tl_tail_mean": float(np.mean(pd["ctl"][cut:])),
            "K4_crit": float(np.mean(k4_t)), "K4_tail_span": float(max(k4_t) - min(k4_t)),
            "total_moves_after_growth": int(ad_ep * ad_st + pr_ep * pr_st),
            "N4_mean": n4_m, "r32_mean": float(np.mean(pd["r32"][cut:])),
            "N0_N4_mean": float(np.mean(pd["n0n4"][cut:])), "Omax_mean": float(np.mean(pd["omax"][cut:])),
            "PR_t_mean": float(np.mean(pd["prt"][cut:])), "R1_mean": float(np.mean(pd["r1"][cut:])),
            "cos3_fit": c3, "stalk_over_A": float(c3["v_stalk"] / max(c3["A"], 1.0)),
            "mod50_ok": ok50, "hit_clamp": bool(hit_clamp[i]),
            "k0_trace_sub": [round(float(x), 4) for x in k0_tr[i][::max(1, len(k0_tr[i]) // 16)]],
            "delta_trace_sub": [round(float(x), 4) for x in dl_tr[i][::max(1, len(dl_tr[i]) // 16)]],
            "elapsed_s": round(time.time() - t0_tier, 2),
        }
        grouped[arm].append(rec)
    return grouped


def enrich_part3_pooled_regime(pooled: Dict[str, Any], reps: List[Dict[str, Any]], pt_id: str, tier: str) -> Dict[str, Any]:
    """Compute and attach estimator-regime diagnostics (LOO T_blob / full-ring boundary switches,
    width w, background stalk/A, realized V-PT window offsets in nominal sigma, and geometry comparability)."""
    reps_m078 = []
    for idx, r in enumerate(reps):
        reps_m078.append({
            "pt_id": pt_id, "tier": tier, "rep": idx, "T": r["T"],
            "kappa0": r["kappa0"], "delta": r["delta"],
            "target_N4": r["target_N4"], "K4_crit": r["K4_crit"], "mu_vol": r["mu_vol"],
            "mod50_ok": r["mod50_ok"], "profs": np.array(r["profs"], dtype=np.int32),
            "omax_s": r["omax_s"], "r32_s": r["r32_s"], "n0n4_s": r["n0n4_s"],
            "prt_s": r["prt_s"], "vmax_s": r["vmax_s"],
            "n4_s": r["n4_s"], "n41_s": r["n41_s"], "n32_s": r["n32_s"], "n0_s": r["n0_s"],
            "dH_geo": r["dH_geo"], "elapsed_s": r["elapsed_s"],
        })
    loo_T_blob: List[int] = []
    loo_is_full_ring: List[bool] = []
    n_rep = len(reps_m078)
    if n_rep >= 3:
        for omit_i in range(n_rep):
            p_loo = m078.pool_fss_point([x for j, x in enumerate(reps_m078) if j != omit_i])
            loo_T_blob.append(int(p_loo["minisuperspace"]["T_blob"]))
            loo_is_full_ring.append(bool(p_loo["minisuperspace"]["is_full_ring"]))

    T = int(pooled["T"])
    T_blob = int(pooled["minisuperspace"]["T_blob"])
    is_full_ring = bool(pooled["minisuperspace"]["is_full_ring"])
    w_fit = float(pooled["cos3_fit"]["w"])
    stalk_over_A = float(pooled["cos3_fit"]["v_stalk"] / max(float(pooled["cos3_fit"]["A"]), 1.0))
    loo_boundary_switch = bool(len(set(loo_is_full_ring)) > 1) if loo_is_full_ring else False

    max_off_sig = 0.0
    max_off_detail: Dict[str, Any] = {}
    for ri, r in enumerate(reps):
        sn4 = r.get("slot_N4_mean", [])
        vsc = r.get("V_schedule", [])
        ssc = r.get("sig_schedule", [])
        for sl in range(min(len(sn4), len(vsc), len(ssc))):
            sig_k = float(ssc[sl])
            if sig_k > 0.0:
                off = abs(float(sn4[sl]) - float(vsc[sl])) / sig_k
                if off >= max_off_sig:
                    max_off_sig = off
                    max_off_detail = {
                        "rep": ri, "slot": sl, "slot_N4_mean": float(sn4[sl]),
                        "V_target": float(vsc[sl]), "sig_nom": sig_k, "offset_sigma": round(off, 3),
                    }

    geometry_comparable_ok = bool((not is_full_ring) and (not loo_boundary_switch) and (stalk_over_A < 0.75))
    pooled["estimator_regime"] = {
        "T": T,
        "T_blob": T_blob,
        "is_full_ring": is_full_ring,
        "w_fit": w_fit,
        "stalk_over_A": stalk_over_A,
        "loo_T_blob": loo_T_blob,
        "loo_is_full_ring": loo_is_full_ring,
        "loo_boundary_switch": loo_boundary_switch,
        "max_window_offset_sigma": round(max_off_sig, 3),
        "max_window_offset_detail": max_off_detail,
        "geometry_comparable_ok": geometry_comparable_ok,
    }
    return pooled


def pool_stationary_vpt_replicas(reps: List[Dict[str, Any]], pt_id: str, tier: str) -> Dict[str, Any]:
    """Pool independent Fixed-Hamiltonian V-PT ensembles with complete-replica jackknife,
    explicit Warm-vs-Cold two-start gap, walker span / RT reporting, estimator-regime diagnostics,
    and full raw profile retention."""
    reps_m078 = []
    for idx, r in enumerate(reps):
        reps_m078.append({
            "pt_id": pt_id, "tier": tier, "rep": idx, "T": r["T"],
            "kappa0": r["kappa0"], "delta": r["delta"],
            "target_N4": r["target_N4"], "K4_crit": r["K4_crit"], "mu_vol": r["mu_vol"],
            "mod50_ok": r["mod50_ok"], "profs": np.array(r["profs"], dtype=np.int32),
            "omax_s": r["omax_s"], "r32_s": r["r32_s"], "n0n4_s": r["n0n4_s"],
            "prt_s": r["prt_s"], "vmax_s": r["vmax_s"],
            "n4_s": r["n4_s"], "n41_s": r["n41_s"], "n32_s": r["n32_s"], "n0_s": r["n0_s"],
            "dH_geo": r["dH_geo"], "elapsed_s": r["elapsed_s"],
        })
    pooled = m117.pool_and_diagnose_point(reps_m078)
    pooled["target_N4"] = float(reps[0]["target_N4"])
    pooled["kappa0"] = float(reps[0]["kappa0"])
    pooled["delta"] = float(reps[0]["delta"])
    pooled["K4_top"] = float(reps[0]["K4_top"])
    pooled["K4_bot"] = float(reps[0]["K4_bot"])
    pooled["sampling_regime"] = str(reps[0]["sampling_regime"])
    pooled["round_trips_per_rep"] = [int(r["round_trips"]) for r in reps]
    pooled["max_span_per_rep"] = [int(r["max_walker_span"]) for r in reps]
    pooled["M"] = int(reps[0]["M"])
    pooled["min_swap_acc_per_rep"] = [float(r["min_swap_acc"]) for r in reps]
    pooled["med_swap_acc_per_rep"] = [float(r["med_swap_acc"]) for r in reps]
    pooled["R1_per_rep"] = [float(r["R1_prod_mean"]) for r in reps]
    pooled["R1_q4_per_rep"] = [float(r["R1_q4"]) for r in reps]
    pooled["r32_per_rep"] = [float(r["r32_mean"]) for r in reps]
    pooled["N0_N4_per_rep"] = [float(r["N0_N4_mean"]) for r in reps]
    pooled["start_tags"] = ["cold" if r["cold"] else "warm" for r in reps]

    w_idx = [i for i, t in enumerate(pooled["start_tags"]) if t == "warm"]
    c_idx = [i for i, t in enumerate(pooled["start_tags"]) if t == "cold"]
    if w_idx and c_idx:
        pooled["two_start_R1_gap"] = float(abs(np.mean([pooled["R1_per_rep"][i] for i in w_idx]) - np.mean([pooled["R1_per_rep"][i] for i in c_idx])))
        pooled["two_start_R1_q4_gap"] = float(abs(np.mean([pooled["R1_q4_per_rep"][i] for i in w_idx]) - np.mean([pooled["R1_q4_per_rep"][i] for i in c_idx])))
        pooled["two_start_r32_gap"] = float(abs(np.mean([pooled["r32_per_rep"][i] for i in w_idx]) - np.mean([pooled["r32_per_rep"][i] for i in c_idx])))
        pooled["two_start_N0_N4_gap"] = float(abs(np.mean([pooled["N0_N4_per_rep"][i] for i in w_idx]) - np.mean([pooled["N0_N4_per_rep"][i] for i in c_idx])))
    else:
        pooled["two_start_R1_gap"] = float("nan")
        pooled["two_start_R1_q4_gap"] = float("nan")
        pooled["two_start_r32_gap"] = float("nan")
        pooled["two_start_N0_N4_gap"] = float("nan")

    pooled["local_r32_equilibration_ok"] = bool(pooled.get("equilibration_ok", False))
    pooled["all_swap_pairs_open"] = bool(min(pooled["min_swap_acc_per_rep"]) >= 0.05)
    # Explicitly distinguish two-start observable closure from full-ladder RT turnover (zero spin!)
    pooled["two_start_closure_ok"] = bool(
        pooled["local_r32_equilibration_ok"]
        and pooled["all_swap_pairs_open"]
        and math.isfinite(pooled["two_start_R1_gap"]) and pooled["two_start_R1_gap"] < 0.14
    )
    pooled["full_rt_turnover_ok"] = bool(min(pooled["round_trips_per_rep"]) >= 1)
    pooled["a_lPl_2d"] = float(pooled["minisuperspace"]["method_A"]["a_lPl_2d"])
    pooled["a_lPl_2d_se"] = float(pooled["full_replica_jk"]["a_lPl_2d_se_conservative"])
    pooled["a_lPl_2d_debiased"] = float(pooled["minisuperspace"]["method_A"]["a_lPl_2d_debiased"])
    pooled["a_lPl_2d_debiased_se"] = float(pooled["full_replica_jk"]["a_lPl_2d_debiased_se_conservative"])
    all_cat = np.concatenate([np.array(r["profs"], dtype=np.int32) for r in reps], axis=0)
    pooled["mean_profile"] = np.mean(m078.com_align_profiles(all_cat), axis=0).tolist()
    pooled["replica_raw_profs"] = [r["profs"] for r in reps]
    enrich_part3_pooled_regime(pooled, reps, pt_id, tier)
    return pooled


def fit_uv_scaling_law(
    pooled_by_tier: Dict[str, Dict[str, Any]],
    tier_names: List[str],
    only_closed: bool = False,
    exclude_full_ring: bool = False,
) -> Dict[str, Any]:
    """Weighted log-log regression of a/l_Pl(N4) = A * N4^(-beta) with exact algebraic width/k1/volume
    decomposition and strict scientific gating on equilibrium, full-RT turnover, and comparable geometry."""
    xs, ys, ses, used = [], [], [], []
    ys_w, ys_n41, ys_c4, ys_k1 = [], [], [], []
    per_tier_summary: List[Dict[str, Any]] = []
    for tn in tier_names:
        p = pooled_by_tier[tn]
        reg = p.get("estimator_regime", {})
        is_full = bool(reg.get("is_full_ring", p.get("minisuperspace", {}).get("is_full_ring", False)))
        if only_closed and not p.get("two_start_closure_ok", False):
            continue
        if exclude_full_ring and is_full:
            continue
        a_v = float(p.get("a_lPl_2d", float("nan")))
        a_se = float(p.get("a_lPl_2d_se", float("nan")))
        n4 = float(p.get("target_N4", 0.0))
        w_fit = float(reg.get("w_fit", p.get("cos3_fit", {}).get("w", float("nan"))))
        n4_m = float(p.get("N4_mean", n4))
        n41_m = float(p.get("N41_mean", 0.0))
        k1_2d = float(p.get("minisuperspace", {}).get("method_A", {}).get("k1_2d", float("nan")))
        if math.isfinite(a_v) and a_v > 0.0 and n4 > 0.0:
            xs.append(math.log(n4))
            ys.append(math.log(a_v))
            rel_se = (a_se / a_v) if (math.isfinite(a_se) and a_se > 0.0) else 0.10
            ses.append(max(rel_se, 0.015))
            used.append(tn)
            ys_w.append(math.log(w_fit) if (math.isfinite(w_fit) and w_fit > 0.0) else float("nan"))
            ys_n41.append(math.log(n41_m) if (math.isfinite(n41_m) and n41_m > 0.0) else float("nan"))
            ys_c4.append(math.log(n4_m / n41_m) if (math.isfinite(n4_m) and n41_m > 0.0) else float("nan"))
            ys_k1.append(math.log(k1_2d) if (math.isfinite(k1_2d) and k1_2d > 0.0) else float("nan"))
            rts = p.get("round_trips_per_rep", [0])
            per_tier_summary.append({
                "tier": tn,
                "target_N4": n4,
                "a_lPl_2d": a_v,
                "a_lPl_2d_se": a_se,
                "w_fit": w_fit,
                "stalk_over_A": float(reg.get("stalk_over_A", p.get("stalk_over_A", float("nan")))),
                "T_blob": int(reg.get("T_blob", p.get("minisuperspace", {}).get("T_blob", 0))),
                "is_full_ring": is_full,
                "loo_T_blob": reg.get("loo_T_blob", []),
                "loo_boundary_switch": bool(reg.get("loo_boundary_switch", False)),
                "max_window_offset_sigma": reg.get("max_window_offset_sigma"),
                "geometry_comparable_ok": bool(reg.get("geometry_comparable_ok", not is_full)),
                "equilibration_ok": bool(p.get("local_r32_equilibration_ok", p.get("equilibration_ok", False))),
                "all_swap_pairs_open": bool(p.get("all_swap_pairs_open", False)),
                "two_start_closure_ok": bool(p.get("two_start_closure_ok", False)),
                "min_rt": int(min(rts)) if rts else 0,
            })
    if len(xs) < 2:
        return {
            "n_tiers": len(xs), "tiers_used": used, "beta": None, "beta_se": None,
            "z_score": None, "ratio_top_over_base": None,
            "scientific_equilibrium_and_regime_ok": False,
            "descriptive_slope_label": "INSUFFICIENT_TIERS",
            "verdict": "INSUFFICIENT_TIERS",
            "blocking_reasons": ["fewer_than_two_eligible_tiers"],
        }
    lx = np.array(xs, dtype=np.float64); ly = np.array(ys, dtype=np.float64); w = 1.0 / (np.array(ses, dtype=np.float64) ** 2)
    W = float(np.sum(w)); xbar = float(np.sum(w * lx) / W); ybar = float(np.sum(w * ly) / W)
    Sxx = float(np.sum(w * (lx - xbar) ** 2))
    slope = float(np.sum(w * (lx - xbar) * (ly - ybar)) / max(Sxx, 1e-18))
    beta = -slope
    resid = ly - (ybar + slope * (lx - xbar))
    chi2_red = float(np.sum(w * resid * resid) / max(len(xs) - 2, 1)) if len(xs) > 2 else 1.0
    beta_se = math.sqrt(max(1.0, chi2_red) / max(Sxx, 1e-18))
    ratio = float(math.exp(ly[-1] - ly[0]))

    def _wslope(vals: List[float]) -> Optional[float]:
        arr = np.array(vals, dtype=np.float64)
        if not np.all(np.isfinite(arr)):
            return None
        yb = float(np.sum(w * arr) / W)
        return float(np.sum(w * (lx - xbar) * (arr - yb)) / max(Sxx, 1e-18))

    sw = _wslope(ys_w); sn41 = _wslope(ys_n41); sc4 = _wslope(ys_c4); sk1 = _wslope(ys_k1)
    decomp: Dict[str, Any] = {}
    if None not in (sw, sn41, sc4, sk1):
        bw = float(sw)
        bn41 = -0.25 * float(sn41)
        bc4 = 0.25 * float(sc4)
        bk1 = -0.5 * float(sk1)
        decomp = {
            "width_w": bw,
            "N41_quarter": bn41,
            "C4_ratio": bc4,
            "k1_2d": bk1,
            "sum_check": bw + bn41 + bc4 + bk1,
        }

    all_closed = all(t["two_start_closure_ok"] for t in per_tier_summary)
    all_eq = all(t["equilibration_ok"] for t in per_tier_summary)
    all_full_rt = all(t["min_rt"] >= 1 for t in per_tier_summary)
    all_geom_comp = all(t["geometry_comparable_ok"] for t in per_tier_summary)
    any_full_ring = any(t["is_full_ring"] for t in per_tier_summary)
    any_loo_switch = any(t["loo_boundary_switch"] for t in per_tier_summary)
    max_stalk = max(t["stalk_over_A"] for t in per_tier_summary)

    blocking: List[str] = []
    if not all_eq:
        blocking.append(f"local_equilibration_failed_{sum(1 for t in per_tier_summary if not t['equilibration_ok'])}_of_{len(per_tier_summary)}_tiers")
    if not all_closed:
        blocking.append(f"two_start_closure_failed_{sum(1 for t in per_tier_summary if not t['two_start_closure_ok'])}_of_{len(per_tier_summary)}_tiers")
    if not all_full_rt:
        blocking.append(f"incomplete_full_round_trips_{sum(1 for t in per_tier_summary if t['min_rt'] < 1)}_of_{len(per_tier_summary)}_tiers")
    if any_full_ring:
        blocking.append("full_ring_wrap_present")
    if any_loo_switch:
        blocking.append("loo_jackknife_boundary_condition_switch")
    if max_stalk >= 0.75:
        blocking.append(f"elevated_background_stalk_over_A_{max_stalk:.3f}")

    if beta > 0.05 and (beta - 2.0 * beta_se) > 0.0:
        desc_lbl = "NEGATIVE_SLOPE_DESCRIPTIVE"
    elif abs(beta) <= 0.06 or (abs(beta) < 2.0 * beta_se):
        desc_lbl = "FLAT_DESCRIPTIVE"
    else:
        desc_lbl = "POSITIVE_SLOPE_DESCRIPTIVE"

    sci_ok = bool(all_eq and all_closed and all_full_rt and all_geom_comp)
    if not sci_ok:
        verdict = "INCONCLUSIVE_UNRELAXED_OR_REGIME_SHIFTED"
    elif desc_lbl == "NEGATIVE_SLOPE_DESCRIPTIVE":
        verdict = "CONTINUUM_CONTRACTION_SIGNAL"
    elif desc_lbl == "FLAT_DESCRIPTIVE":
        verdict = "FINITE_PLANCK_GRAIN_PLATEAU"
    else:
        verdict = "INCREASING_OR_NONCONTRACTING"

    return {
        "n_tiers": len(xs),
        "tiers_used": used,
        "beta": beta,
        "beta_se": beta_se,
        "z_score": (beta / beta_se) if beta_se > 0 else 0.0,
        "ratio_top_over_base": ratio,
        "beta_decomposition": decomp,
        "all_tiers_equilibrated": all_eq,
        "all_tiers_closed": all_closed,
        "all_tiers_full_rt": all_full_rt,
        "all_tiers_geometry_comparable": all_geom_comp,
        "scientific_equilibrium_and_regime_ok": sci_ok,
        "blocking_reasons": blocking,
        "descriptive_slope_label": desc_lbl,
        "verdict": verdict,
        "per_tier_summary": per_tier_summary,
    }


def audit_part2_post_growth_phases(lib: ctypes.CDLL, data: Dict[str, Any]) -> Dict[str, Any]:
    """Deterministically replay the exact post-growth initial states of all Part 2 chains using
    their locked seeds, verify exact match to retained init_diagnostics, and attach m078 phase
    classifications (distinguishing opposite bare-coupling initializations from physical phases)."""
    ns = int(data["seed_audit"]["namespace_hex"], 16)
    ledger = PhiloxStreamLedger(ns)
    p2 = data["part2_living_3arm"]
    init_by_id = {ic["init_id"]: ic for ic in EXTREME_INITS}
    max_replay_err = 0.0
    counts_all: Dict[str, Dict[str, int]] = {"InitB_PhaseB": {}, "InitA_PhaseA_Warm": {}}
    n_total = 0

    for tc in data["tiers_config"]:
        tn = tc["tier"]
        T = int(tc["T"]); target_N4 = float(tc["N4"])
        eps_vol = LIVING_EPS_COEFF / target_N4
        min_N4, max_N4 = 20 * T, 190000
        specs: List[Tuple[str, Dict[str, Any], int, int]] = []
        for arm, grp_key, rpi in [
            ("living_coupled", "living_by_tier", int(tc["liv_reps_per_init"])),
            ("uncoupled_c1",   "uncoupled_c1_by_tier", int(tc["ctrl_reps_per_init"])),
            ("frozen_null",    "frozen_by_tier", int(tc["ctrl_reps_per_init"])),
        ]:
            grp = p2[grp_key][tn]
            idx_g = 0
            for ic in EXTREME_INITS:
                for r in range(rpi):
                    sd = ledger.derive(f"p2_{tn}_{arm}_{ic['init_id']}", r)
                    rec = grp[idx_g]
                    assert rec["init_id"] == ic["init_id"], f"Order mismatch at {tn}/{arm}/{idx_g}"
                    specs.append((arm, rec, r, sd))
                    idx_g += 1
        C = len(specs)
        reps = (ctypes.c_void_p * C)()
        k0_arr = [float(init_by_id[rec["init_id"]]["kappa0"]) for _, rec, _, _ in specs]
        dl_arr = [float(init_by_id[rec["init_id"]]["delta"]) for _, rec, _, _ in specs]
        k4_arr = [float(init_by_id[rec["init_id"]]["K4_init"]) for _, rec, _, _ in specs]
        ep_arr = [eps_vol] * C
        V_arr = [target_N4] * C
        sd_arr = [sd for _, _, _, sd in specs]
        cs_arr = [1 if init_by_id[rec["init_id"]]["cold"] else 0 for _, rec, _, _ in specs]
        lib.cdt_vpt_parallel_grow_gen(
            reps, C, min(C, 8), T,
            (ctypes.c_double * C)(*k0_arr), (ctypes.c_double * C)(*dl_arr),
            (ctypes.c_double * C)(*k4_arr), (ctypes.c_double * C)(*ep_arr), (ctypes.c_double * C)(*V_arr),
            (ctypes.c_uint64 * C)(*sd_arr), (ctypes.c_int * C)(*cs_arr),
            TELEPORT_PERMILLE, min_N4, max_N4,
        )
        st_buf = np.zeros(18, dtype=np.float64); sv3_buf = np.zeros(T, dtype=np.int32); cen_buf = np.zeros(26, dtype=np.float64)
        st_p = st_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
        sv3_p = sv3_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
        cen_p = cen_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
        for i, (_, rec, r_idx, _) in enumerate(specs):
            lib.cdt_get_stats(reps[i], st_p, sv3_p, None, None)
            lib.cdt_get_living_census(reps[i], cen_p)
            r32_i = float(st_buf[5] / max(st_buf[4], 1.0))
            om_i = float(st_buf[12])
            r1_i = float(lib.cdt_get_r1_exact(reps[i])) / max(float(st_buf[4]) / 2.0, 1.0)
            csl_i, ctl_i = float(cen_buf[20]), float(cen_buf[23])
            n0n4_i = float(st_buf[0] / max(st_buf[6], 1.0))
            vmax_i = float(st_buf[9])
            c3_i = m078.fit_cos3_profile(sv3_buf.astype(np.float64), float(st_buf[6]))
            ph_i = m078.classify_cdt_phase(float(c3_i["R2"]), om_i, r32_i, n0n4_i, vmax_i)
            idg = rec["init_diagnostics"]
            err = max(
                abs(r32_i - float(idg["r32_init"])),
                abs(om_i - float(idg["Omax_init"])),
                abs(r1_i - float(idg["R1_init"])),
                abs(csl_i - float(idg["c_sl_init"])),
                abs(ctl_i - float(idg["c_tl_init"])),
            )
            max_replay_err = max(max_replay_err, err)
            assert err < 1e-11, f"Post-growth replay mismatch {err:.3e} on {tn} {rec['arm']} {rec['init_id']} r{r_idx}"
            idg["N0_N4_init"] = n0n4_i
            idg["vmax_frac_init"] = vmax_i
            idg["cos3_R2_init"] = float(c3_i["R2"])
            idg["post_growth_phase"] = ph_i
            rec["rep"] = int(r_idx)
            iid = rec["init_id"]
            counts_all.setdefault(iid, {})
            counts_all[iid][ph_i] = counts_all[iid].get(ph_i, 0) + 1
            n_total += 1
            lib.cdt_destroy(reps[i])

    return {
        "n_chains_audited": n_total,
        "max_init_diagnostics_replay_err": max_replay_err,
        "post_growth_phase_counts_by_init": counts_all,
        "nominal_initB_classified_PHASE_B": int(counts_all.get("InitB_PhaseB", {}).get("PHASE_B", 0)),
        "nominal_initB_total": int(sum(counts_all.get("InitB_PhaseB", {}).values())),
    }


def _subsampled_tail_drift(rec: Dict[str, Any], tier_cfg: Dict[str, Any]) -> Tuple[float, float]:
    """Compute subsampled within-tail kappa0 half-drift and end-minus-start drift from k0_trace_sub."""
    tr = rec.get("k0_trace_sub", [])
    ad_ep = int(tier_cfg["liv_ad_ep"]); pr_ep = int(tier_cfg["liv_prod_ep"])
    tot_len = 1 + ad_ep + pr_ep
    stride = max(1, tot_len // 16)
    idxs = list(range(0, tot_len, stride))
    t_start = ad_ep + (pr_ep // 3)
    tail_vals = [float(tr[j]) for j, ep in enumerate(idxs) if ep >= t_start and j < len(tr)]
    if len(tail_vals) < 2:
        return 0.0, 0.0
    mid = len(tail_vals) // 2
    return float(np.mean(tail_vals[mid:]) - np.mean(tail_vals[:mid])), float(tail_vals[-1] - tail_vals[0])


def adjudicate(data: Dict[str, Any]) -> Dict[str, Any]:
    p1a = data["part1a_algorithmic_benchmark"]
    p1b = data["part1b_1d_umbrella_obstruction"]
    p2 = data["part2_living_3arm"]
    p3 = data["part3_stationary_vpt_fss"]
    tier_cfgs = {t["tier"]: t for t in data["tiers_config"]}
    tier_names = [t["tier"] for t in data["tiers_config"]]

    # 1. Part 1A: Primary all-eligible-chain equal-compute benchmark + secondary slot-0 diagnostic (R2 P1.3)
    p1a_summary = {}
    for tn, blk in p1a.items():
        vpt_w, vpt_c = blk["convex_vpt_teleport"]["warm"], blk["convex_vpt_teleport"]["cold"]
        loc_w, loc_c = blk["plain_local"]["warm"], blk["plain_local"]["cold"]
        tel_w, tel_c = blk["teleport_only"]["warm"], blk["teleport_only"]["cold"]
        all_loc_gap = abs(float(loc_w["all_chains_R1_mean"]) - float(loc_c["all_chains_R1_mean"]))
        all_tel_gap = abs(float(tel_w["all_chains_R1_mean"]) - float(tel_c["all_chains_R1_mean"]))
        all_vpt_gap = abs(float(vpt_w["all_chains_R1_mean"]) - float(vpt_c["all_chains_R1_mean"]))
        if all_tel_gap <= all_loc_gap:
            best_ctrl_algo, best_ctrl_gap = "teleport_only", all_tel_gap
        else:
            best_ctrl_algo, best_ctrl_gap = "plain_local", all_loc_gap
        p1a_summary[tn] = {
            "K4_shared": blk["K4_top"],
            "equal_budgets_exact": (
                vpt_w["total_moves_after_growth"] == vpt_c["total_moves_after_growth"]
                == loc_w["total_moves_after_growth"] == loc_c["total_moves_after_growth"]
                == tel_w["total_moves_after_growth"] == tel_c["total_moves_after_growth"]
            ),
            "primary_all_eligible_R1_gaps": {
                "plain_local": all_loc_gap,
                "teleport_only": all_tel_gap,
                "convex_vpt_teleport": all_vpt_gap,
            },
            "primary_all_eligible_R1_means": {
                "plain_local_warm": float(loc_w["all_chains_R1_mean"]),
                "plain_local_cold": float(loc_c["all_chains_R1_mean"]),
                "teleport_only_warm": float(tel_w["all_chains_R1_mean"]),
                "teleport_only_cold": float(tel_c["all_chains_R1_mean"]),
                "convex_vpt_teleport_warm": float(vpt_w["all_chains_R1_mean"]),
                "convex_vpt_teleport_cold": float(vpt_c["all_chains_R1_mean"]),
            },
            "strongest_equal_compute_control_algo": best_ctrl_algo,
            "strongest_equal_compute_control_R1_gap": best_ctrl_gap,
            "vpt_beats_strongest_equal_compute_control": bool(all_vpt_gap < best_ctrl_gap),
            "secondary_slot0_plain_local_R1_gap": abs(loc_w["R1_prod_mean"] - loc_c["R1_prod_mean"]),
            "secondary_slot0_plain_local_R1_q4_gap": abs(loc_w["R1_q4"] - loc_c["R1_q4"]),
            "secondary_slot0_teleport_only_R1_gap": abs(tel_w["R1_prod_mean"] - tel_c["R1_prod_mean"]),
            "secondary_slot0_teleport_only_R1_q4_gap": abs(tel_w["R1_q4"] - tel_c["R1_q4"]),
            "secondary_slot0_vpt_teleport_R1_gap": abs(vpt_w["R1_prod_mean"] - vpt_c["R1_prod_mean"]),
            "secondary_slot0_vpt_teleport_R1_q4_gap": abs(vpt_w["R1_q4"] - vpt_c["R1_q4"]),
            "comparison_note": (
                "All M independent plain_local and teleport_only chains sample the unbiased physical target "
                "Hamiltonian (V_0, K4_top, eps0), whereas V-PT allocates M-1 auxiliary lower-volume slots. "
                "Therefore all-eligible-chain pooling is the primary equal-compute benchmark; single slot-0 "
                "gaps are retained strictly as secondary diagnostics."
            ),
            "vpt_min_swap_acc": min(vpt_w["min_swap_acc"], vpt_c["min_swap_acc"]),
            "vpt_round_trips": [vpt_w["round_trips"], vpt_c["round_trips"]],
            "vpt_max_spans": [vpt_w["max_walker_span"], vpt_c["max_walker_span"]],
            "vpt_warm_R2_cos3": vpt_w["cos3_fit"]["R2"],
            "vpt_cold_R2_cos3": vpt_c["cos3_fit"]["R2"],
        }

    # 2. Part 2: 3-Arm Living coupling separation, post-growth phase audit, tail drift, & budget parity (R2 P1.4)
    p2_sep = {}
    for tn in tier_names:
        tc = tier_cfgs[tn]
        liv = p2["living_by_tier"][tn]
        unc = p2["uncoupled_c1_by_tier"][tn]
        frz = p2["frozen_by_tier"][tn]
        k0_liv = float(np.mean([r["kappa0_tail_mean"] for r in liv]))
        dl_liv = float(np.mean([r["delta_tail_mean"] for r in liv]))
        k0_unc = float(np.mean([r["kappa0_tail_mean"] for r in unc]))
        dl_unc = float(np.mean([r["delta_tail_mean"] for r in unc]))
        ksl_liv_all = [float(r["K_SL_tail_mean"]) for r in liv]
        ksl_unc_all = [float(r["K_SL_tail_mean"]) for r in unc]
        ktl_liv_all = [float(r["K_TL_tail_mean"]) for r in liv]
        ktl_unc_all = [float(r["K_TL_tail_mean"]) for r in unc]

        # Opposite bare-coupling initializations (NOT claimed as opposite physical phases!)
        k0_b = [float(r["kappa0_tail_mean"]) for r in liv if r["init_id"] == "InitB_PhaseB"]
        k0_a = [float(r["kappa0_tail_mean"]) for r in liv if r["init_id"] == "InitA_PhaseA_Warm"]

        # Tail drift across Living chains
        drifts_sub = []
        for r in liv:
            hd, ed = _subsampled_tail_drift(r, tc)
            drifts_sub.append({
                "init_id": r["init_id"],
                "k0_tail_half_drift_sub": round(hd, 4),
                "k0_tail_end_minus_start_sub": round(ed, 4),
                "k0_tail_half_drift_exact": r.get("kappa0_tail_half_drift"),
            })
        max_abs_half_drift = max(abs(x["k0_tail_half_drift_sub"]) for x in drifts_sub) if drifts_sub else 0.0

        # Post-growth phase counts by initialization group (if audited)
        ph_counts: Dict[str, Dict[str, int]] = {"InitB_PhaseB": {}, "InitA_PhaseA_Warm": {}}
        for grp in (liv, unc, frz):
            for r in grp:
                ph = r.get("init_diagnostics", {}).get("post_growth_phase")
                if ph:
                    iid = r["init_id"]
                    ph_counts.setdefault(iid, {})
                    ph_counts[iid][ph] = ph_counts[iid].get(ph, 0) + 1

        # Exact per-chain vs aggregate arm move budgets
        all_chain_moves = [int(r["total_moves_after_growth"]) for grp in (liv, unc, frz) for r in grp]
        per_chain_eq = (len(set(all_chain_moves)) == 1)
        agg_moves = {
            "living_coupled": int(sum(int(r["total_moves_after_growth"]) for r in liv)),
            "uncoupled_c1": int(sum(int(r["total_moves_after_growth"]) for r in unc)),
            "frozen_null": int(sum(int(r["total_moves_after_growth"]) for r in frz)),
        }
        agg_eq = (len(set(agg_moves.values())) == 1)

        # Matched 1:1 replication sensitivity check (first replica per init across all 3 arms => 100% aggregate parity!)
        liv_rep0 = []
        for ic in EXTREME_INITS:
            matches = [r for r in liv if r["init_id"] == ic["init_id"]]
            if matches:
                liv_rep0.append(matches[0])
        m1_ksl_liv = [float(r["K_SL_tail_mean"]) for r in liv_rep0]
        m1_ktl_liv = [float(r["K_TL_tail_mean"]) for r in liv_rep0]
        m1_agg_liv = int(sum(int(r["total_moves_after_growth"]) for r in liv_rep0))
        matched_1to1 = {
            "n_chains_per_arm": len(liv_rep0),
            "aggregate_moves_per_arm": m1_agg_liv,
            "aggregate_moves_equal_1to1": bool(m1_agg_liv == agg_moves["uncoupled_c1"] == agg_moves["frozen_null"]),
            "living_rep0_kappa0_tail_avg": float(np.mean([r["kappa0_tail_mean"] for r in liv_rep0])),
            "living_rep0_delta_tail_avg": float(np.mean([r["delta_tail_mean"] for r in liv_rep0])),
            "K_SL_liv_lt_K_SL_unc_all_pairs": bool(max(m1_ksl_liv) < min(ksl_unc_all)),
            "K_TL_liv_lt_K_TL_unc_all_pairs": bool(max(m1_ktl_liv) < min(ktl_unc_all)),
        }

        p2_sep[tn] = {
            "parameter_status": "finite_trajectory_tail_average_not_asymptotic_equilibrium",
            "living_kappa0_mean": k0_liv, "living_delta_mean": dl_liv,
            "uncoupled_kappa0_mean": k0_unc, "uncoupled_delta_mean": dl_unc,
            "frozen_kappa0_values": [float(r["kappa0_tail_mean"]) for r in frz],
            "K_SL_liv_lt_K_SL_unc": bool(np.mean(ksl_liv_all) < np.mean(ksl_unc_all)),
            "K_TL_liv_lt_K_TL_unc": bool(np.mean(ktl_liv_all) < np.mean(ktl_unc_all)),
            "K_SL_liv_lt_K_SL_unc_all_pairs": bool(max(ksl_liv_all) < min(ksl_unc_all)),
            "K_TL_liv_lt_K_TL_unc_all_pairs": bool(max(ktl_liv_all) < min(ktl_unc_all)),
            "coupling_plane_dist_liv_vs_unc": float(math.hypot(k0_liv - k0_unc, dl_liv - dl_unc)),
            "living_init_group_k0_gap": float(abs(np.mean(k0_b) - np.mean(k0_a))) if (k0_b and k0_a) else 0.0,
            "living_max_abs_k0_tail_half_drift_sub": round(max_abs_half_drift, 4),
            "living_tail_drift_by_chain": drifts_sub,
            "post_growth_phase_counts_by_init": ph_counts,
            "per_chain_moves_equal_3arm": per_chain_eq,
            "aggregate_arm_moves": agg_moves,
            "aggregate_arm_moves_equal_3arm": agg_eq,
            "matched_1to1_sensitivity": matched_1to1,
        }

    # 3. Part 3 Stationary V-PT Equilibrium & UV Scaling Adjudication (strictly gated; R2 P1.1 & P1.2)
    liv_fss_all = fit_uv_scaling_law(p3["living_stationary"], tier_names, only_closed=False, exclude_full_ring=False)
    liv_fss_nonfull = fit_uv_scaling_law(p3["living_stationary"], tier_names, only_closed=False, exclude_full_ring=True)
    liv_fss_closed = fit_uv_scaling_law(p3["living_stationary"], tier_names, only_closed=True, exclude_full_ring=False)
    s0_fss_all = fit_uv_scaling_law(p3["static_s0"], tier_names, only_closed=False, exclude_full_ring=False)
    s0_fss_nonfull = fit_uv_scaling_law(p3["static_s0"], tier_names, only_closed=False, exclude_full_ring=True)
    s0_fss_closed = fit_uv_scaling_law(p3["static_s0"], tier_names, only_closed=True, exclude_full_ring=False)

    gates = {
        "G0_mpmath_50digit": bool(data["part_g0_mpmath"]["passed"]),
        "G2_engine_self_tests": bool(data["engine_self_tests"]["all_passed"]),
        "G_seed_disjoint": bool(data["seed_audit"]["all_disjoint"]),
        "P1A_equal_budgets": all(v["equal_budgets_exact"] for v in p1a_summary.values()),
        "P1A_vpt_all_pairs_open": all(v["vpt_min_swap_acc"] >= 0.05 for v in p1a_summary.values()),
        "P1A_vpt_beats_strongest_all_eligible_control": all(v["vpt_beats_strongest_equal_compute_control"] for v in p1a_summary.values()),
        "P1B_orthogonal_obstruction_confirmed": bool(p1b["opposing_force_mid"]),
        "P2_living_bessel_separation_all_pairs_all_tiers": all(
            v["K_SL_liv_lt_K_SL_unc_all_pairs"] and v["K_TL_liv_lt_K_TL_unc_all_pairs"] for v in p2_sep.values()
        ),
        "P2_matched_1to1_bessel_separation_all_tiers": all(
            v["matched_1to1_sensitivity"]["K_SL_liv_lt_K_SL_unc_all_pairs"]
            and v["matched_1to1_sensitivity"]["K_TL_liv_lt_K_TL_unc_all_pairs"]
            and v["matched_1to1_sensitivity"]["aggregate_moves_equal_1to1"]
            for v in p2_sep.values()
        ),
        "P2_per_chain_moves_equal_all_tiers": all(v["per_chain_moves_equal_3arm"] for v in p2_sep.values()),
        "P2_aggregate_arm_moves_equal_all_tiers": all(v["aggregate_arm_moves_equal_3arm"] for v in p2_sep.values()),
        "P3_living_stationary_all_pairs_open": all(p3["living_stationary"][tn]["all_swap_pairs_open"] for tn in tier_names),
        "P3_s0_stationary_all_pairs_open": all(p3["static_s0"][tn]["all_swap_pairs_open"] for tn in tier_names),
        "P3_living_closed_tiers_count": int(sum(1 for tn in tier_names if p3["living_stationary"][tn]["two_start_closure_ok"])),
        "P3_s0_closed_tiers_count": int(sum(1 for tn in tier_names if p3["static_s0"][tn]["two_start_closure_ok"])),
        "P3_total_production_round_trips": int(
            sum(sum(p3["living_stationary"][tn]["round_trips_per_rep"]) + sum(p3["static_s0"][tn]["round_trips_per_rep"]) for tn in tier_names)
        ),
        "P3_living_uv_scientific_verdict_conclusive": bool(liv_fss_all["scientific_equilibrium_and_regime_ok"]),
        "P3_s0_uv_scientific_verdict_conclusive": bool(s0_fss_all["scientific_equilibrium_and_regime_ok"]),
    }

    return {
        "revision": "R2",
        "gates": gates,
        "part1a_summary": p1a_summary,
        "part2_separation_summary": p2_sep,
        "part2_scope_note": (
            "Part 2 demonstrates unconditional coupling separation (every Living chain has strictly lower mean "
            "K_SL and K_TL than every Uncoupled c=1 chain at its tier, confirmed identically under strict 1:1 "
            "matched-replication aggregate compute parity). Opposite initializations represent opposite bare-coupling "
            "extremes rather than demonstrated opposite physical phases post-growth, and Stage-2 locked Living "
            "parameters are finite-trajectory tail averages with residual downward kappa0 drift at larger volumes."
        ),
        "part3_uv_scaling": {
            "living_stationary_all_tiers": liv_fss_all,
            "living_stationary_non_full_ring_sensitivity": liv_fss_nonfull,
            "living_stationary_closed_tiers_only": liv_fss_closed,
            "static_s0_all_tiers": s0_fss_all,
            "static_s0_non_full_ring_sensitivity": s0_fss_nonfull,
            "static_s0_closed_tiers_only": s0_fss_closed,
            "living_vs_bare_attribution_note": (
                "Both Living Stationary and Bare S0 exhibit the same qualitative descriptive contraction "
                "across 6k-20k (and across 6k-14k excluding the full-ring 20k tier), driven predominantly by "
                "fitted width growth w(N4) while background stalk/A rises sharply and 0/32 ensembles complete "
                "a full round trip. This precludes attributing the descriptive trend specifically to Living "
                "adaptation and renders the continuum scaling verdict INCONCLUSIVE pending full relaxation "
                "and comparable non-wrapping geometry."
            ),
        },
        "infrastructure_pass": bool(
            gates["G0_mpmath_50digit"]
            and gates["G2_engine_self_tests"]
            and gates["G_seed_disjoint"]
            and gates["P1A_equal_budgets"]
            and gates["P2_per_chain_moves_equal_all_tiers"]
            and gates["P2_matched_1to1_bessel_separation_all_tiers"]
        ),
    }


def generate_figure(data: Dict[str, Any], out_png: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(2, 3, figsize=(18.2, 10.6), dpi=160)
    plt.subplots_adjust(hspace=0.38, wspace=0.28, top=0.90, bottom=0.08, left=0.055, right=0.985)

    # Panel A: Part 1A Primary All-Eligible-Chain Equal-Compute Benchmark (R2 P1.3!)
    ax = axes[0, 0]
    p1a = data["part1a_algorithmic_benchmark"]
    p1_tiers = list(p1a.keys())
    algos = [("plain_local", "Plain\nLocal"), ("teleport_only", "Teleport\nT(28+82)"), ("convex_vpt_teleport", "V-PT +\nT(28+82)")]
    x_pos = np.arange(len(p1_tiers) * len(algos))
    w_vals, c_vals, xlabels = [], [], []
    for tn in p1_tiers:
        for ak, albl in algos:
            w_vals.append(float(p1a[tn][ak]["warm"]["all_chains_R1_mean"]))
            c_vals.append(float(p1a[tn][ak]["cold"]["all_chains_R1_mean"]))
            xlabels.append(f"{tn}\n{albl}")
    ax.bar(x_pos - 0.18, w_vals, width=0.34, color="#E07A5F", label="Warm Flat (all eligible chains)")
    ax.bar(x_pos + 0.18, c_vals, width=0.34, color="#3D405B", label="Cold Shaped (all eligible chains)")
    for xi, (wv, cv) in enumerate(zip(w_vals, c_vals)):
        ax.text(xi, max(wv, cv) + 0.015, f"Δ={abs(wv - cv):.3f}", ha="center", va="bottom", fontsize=7.0, fontweight="bold")
    ax.set_xticks(x_pos); ax.set_xticklabels(xlabels, fontsize=7.5)
    ax.set_ylabel("All-Eligible Target Dipole $R_1$ Mean")
    ax.set_title("A. Part 1A: Primary Equal-Compute All-Eligible-Chain $R_1$")
    ax.set_ylim(0.0, max(max(w_vals + c_vals) * 1.32, 0.72))
    ax.grid(axis="y", alpha=0.3); ax.legend(fontsize=7.6, loc="upper left")

    # Panel B: Part 1B 1D-Umbrella Control (honest opposing_force_mid disclosure)
    ax = axes[0, 1]
    p1b = data["part1b_1d_umbrella_obstruction"]
    uw = [w["u_mean"] for w in p1b["warm"]]; fw = [w["dF_du"] for w in p1b["warm"]]
    uc = [w["u_mean"] for w in p1b["cold"]]; fc = [w["dF_du"] for w in p1b["cold"]]
    ax.axhline(0.0, color="gray", ls="--", lw=1.0)
    ax.plot(uw, fw, "o-", color="#E07A5F", lw=2.2, ms=7, label="Warm Umbrella $dF/du$")
    ax.plot(uc, fc, "s-", color="#3D405B", lw=2.2, ms=7, label="Cold Umbrella $dF/du$")
    opp_str = "PASS" if p1b["opposing_force_mid"] else "FAIL (both + at mid)"
    ax.text(0.97, 0.06, f"Opposing mid-force gate: {opp_str}", transform=ax.transAxes, ha="right",
            fontsize=7.6, bbox=dict(boxstyle="round,pad=0.3", fc="#FFF8E7", ec="#B08968", alpha=0.92))
    ax.set_xlabel("Measured Normalized Dipole $u = R_1 / S_0$")
    ax.set_ylabel("Mean Thermodynamic Force $dF/du$")
    ax.set_title(f"B. Part 1B: 1D-Umbrella Force Control ({int(p1b['N4'])//1000}k)")
    ax.grid(alpha=0.3); ax.legend(fontsize=7.8, loc="upper left")

    # Panel C: Part 2 3-Arm Living CliffordCLR Separation (plots ALL 3 actual arms incl. Frozen Null! R2 P2.3)
    ax = axes[0, 2]
    tier_names = [t["tier"] for t in data["tiers_config"]]
    n4_vals = [float(t["N4"]) for t in data["tiers_config"]]
    p2_sep = data["adjudication"]["part2_separation_summary"]
    p2_raw = data["part2_living_3arm"]
    k0_liv = [p2_sep[tn]["living_kappa0_mean"] for tn in tier_names]
    k0_unc = [p2_sep[tn]["uncoupled_kappa0_mean"] for tn in tier_names]
    k0_frz_b = [min(r["kappa0_tail_mean"] for r in p2_raw["frozen_by_tier"][tn]) for tn in tier_names]
    k0_frz_a = [max(r["kappa0_tail_mean"] for r in p2_raw["frozen_by_tier"][tn]) for tn in tier_names]
    ax.plot(n4_vals, k0_liv, "o-", color="#2A9D8F", lw=2.3, ms=7, label=r"Living $c(G)$ tail avg ($\kappa_0^{\rm tail}$)")
    ax.plot(n4_vals, k0_unc, "s--", color="#E76F51", lw=2.0, ms=6, label=r"Uncoupled $c \equiv 1$ ODE Control")
    ax.plot(n4_vals, k0_frz_b, "v:", color="#6D597A", lw=1.7, ms=6, label=r"Frozen Null arm (InitB $= 1.80$)")
    ax.plot(n4_vals, k0_frz_a, "^:", color="#8D99AE", lw=1.7, ms=6, label=r"Frozen Null arm (InitA $= 5.00$)")
    ax.axhline(2.20, color="#3D405B", ls="-.", lw=1.2, alpha=0.75, label=r"Ref: Bare $S_0$ ($\kappa_0 = 2.20$)")
    ax.set_xlabel("Total 4-Volume $N_4$"); ax.set_ylabel(r"Gravitational Coupling $\kappa_0$")
    ax.set_title("C. Part 2: 3-Arm Living CliffordCLR Separation (All 3 Arms)")
    ax.set_ylim(1.4, 5.45)
    ax.grid(alpha=0.3); ax.legend(fontsize=7.0, loc="upper right", bbox_to_anchor=(0.985, 0.865))

    # Panel D: Part 3 V-PT Swap Channels — Replica Mean & Min across ALL 4 replicas (R2 P2.3!)
    ax = axes[1, 0]
    p3 = data["part3_stationary_vpt_fss"]
    top_tn = tier_names[-1]
    liv_raw_top = p3["living_stationary_raw"][top_tn]
    s0_raw_top = p3["static_s0_raw"][top_tn]
    liv_arr = np.array([r["swap_acc_rates"] for r in liv_raw_top], dtype=np.float64)
    s0_arr = np.array([r["swap_acc_rates"] for r in s0_raw_top], dtype=np.float64)
    ks = np.arange(liv_arr.shape[1])
    ax.plot(ks, np.mean(liv_arr, axis=0), "o-", color="#2A9D8F", lw=2.0, ms=4.5, label=f"Living {top_tn} Mean ({len(liv_raw_top)} reps)")
    ax.plot(ks, np.min(liv_arr, axis=0), "v:", color="#264653", lw=1.5, ms=4.0, label=f"Living {top_tn} Min across reps")
    ax.plot(ks, np.mean(s0_arr, axis=0), "s--", color="#E76F51", lw=1.9, ms=4.5, label=f"Bare S0 {top_tn} Mean ({len(s0_raw_top)} reps)")
    ax.plot(ks, np.min(s0_arr, axis=0), "^:", color="#9B2226", lw=1.5, ms=4.0, label=f"Bare S0 {top_tn} Min across reps")
    ax.axhline(0.05, color="red", ls="--", lw=1.0, alpha=0.65, label="Open-channel floor (0.05)")
    tot_rt = data["adjudication"]["gates"]["P3_total_production_round_trips"]
    ax.text(0.97, 0.56, f"Total full round trips across all tiers: {tot_rt}", transform=ax.transAxes, ha="right",
            fontsize=7.4, bbox=dict(boxstyle="round,pad=0.3", fc="#FDE8E8", ec="#C81E1E", alpha=0.92))
    ax.set_xlabel("Adjacent Volume-Window Pair Index $k$")
    ax.set_ylabel("V-PT Swap Acceptance Rate")
    ax.set_title(f"D. Part 3: V-PT Swap Channels Across All Replicas ({top_tn})")
    ax.set_ylim(0.0, 0.90); ax.grid(alpha=0.3); ax.legend(fontsize=6.9, loc="upper right")

    # Panel E: Part 3 Aligned Profiles with explicit unrelaxed & full-ring caveat (R2 P2.3!)
    ax = axes[1, 1]
    show_tn = tier_names[1] if len(tier_names) > 1 else tier_names[0]
    for grp_key, col, lbl in [("living_stationary", "#2A9D8F", f"Living {show_tn}"), ("static_s0", "#3D405B", f"Bare S0 {show_tn}")]:
        pr = p3[grp_key][show_tn]
        prof = np.array(pr["mean_profile"], dtype=np.float64)
        prof_norm = prof / max(float(np.sum(prof)), 1.0)
        ts = np.linspace(-0.5, 0.5, len(prof))
        r2v = pr.get("cos3_fit", {}).get("R2", 0.0)
        stk = pr.get("estimator_regime", {}).get("stalk_over_A", pr.get("stalk_over_A", 0.0))
        r2_str = f"{r2v:.3f}" if (r2v is not None and math.isfinite(r2v)) else "n/a"
        ax.plot(ts, prof_norm, "o-", color=col, lw=2.0, ms=3.5, label=f"{lbl} ($R^2={r2_str}$, stalk/A={stk:.2f})")
    ax.text(0.03, 0.04,
            f"Diagnostic ({show_tn}): unrelaxed (RT=0, eq=Fail)\nTop tier ({top_tn}) wraps to full ring (T_blob=T)",
            transform=ax.transAxes, fontsize=7.2,
            bbox=dict(boxstyle="round,pad=0.3", fc="#FFF8E7", ec="#B08968", alpha=0.92))
    ax.set_ylim(0.002, max(float(np.max(np.array(p3["living_stationary"][show_tn]["mean_profile"]) / max(np.sum(p3["living_stationary"][show_tn]["mean_profile"]), 1.0))), 0.06) * 1.15)
    ax.set_xlabel("Aligned Proper Time $(t - t_{\\rm CoM}) / T$")
    ax.set_ylabel("Normalized Spatial 3-Volume $V_3(t) / V_{\\rm tot}$")
    ax.set_title(f"E. Part 3: Slot-0 Aligned Profiles ({show_tn}, Unrelaxed)")
    ax.grid(alpha=0.3); ax.legend(fontsize=7.3, loc="upper right")

    # Panel F: Part 3 Descriptive UV Spacing a/l_Pl(N4) with explicit INCONCLUSIVE / full-ring disclosure (R2 P1.1/P1.2/P2.3!)
    ax = axes[1, 2]
    all_lo, all_hi = [], []
    for grp_key, col, mk, lbl in [
        ("living_stationary", "#2A9D8F", "o-", "Living Stationary (Stage 2)"),
        ("static_s0",         "#3D405B", "s--", "Bare S0 (2.20, 0.60)"),
    ]:
        xs_f, ys_f, es_f, fr_flags = [], [], [], []
        for tn, n4v in zip(tier_names, n4_vals):
            pr = p3[grp_key][tn]
            av = pr.get("a_lPl_2d"); ase = pr.get("a_lPl_2d_se")
            if av is not None and math.isfinite(av):
                sev = ase if (ase is not None and math.isfinite(ase)) else 0.0
                xs_f.append(n4v); ys_f.append(av); es_f.append(sev)
                fr_flags.append(bool(pr.get("estimator_regime", {}).get("is_full_ring", False)))
                all_lo.append(max(0.0, av - sev)); all_hi.append(av + sev)
        if xs_f:
            ax.errorbar(xs_f, ys_f, yerr=es_f, fmt=mk, color=col, lw=2.2, ms=6, capsize=4, label=lbl)
            # Highlight full-ring tiers with open white-filled markers!
            for x0, y0, is_fr in zip(xs_f, ys_f, fr_flags):
                if is_fr:
                    ax.plot(x0, y0, marker=mk[0], ms=8.5, mfc="white", mec=col, mew=2.0, zorder=5)
    ax.plot([], [], marker="o", ms=7.5, mfc="white", mec="black", mew=1.8, ls="none", label="Open marker = full-ring wrap")
    liv_uv = data["adjudication"]["part3_uv_scaling"]["living_stationary_all_tiers"]
    s0_uv = data["adjudication"]["part3_uv_scaling"]["static_s0_all_tiers"]
    liv_b = f"{liv_uv['beta']:.2f}" if liv_uv.get("beta") is not None else "n/a"
    s0_b = f"{s0_uv['beta']:.2f}" if s0_uv.get("beta") is not None else "n/a"
    liv_w = f"{liv_uv.get('beta_decomposition', {}).get('width_w', 0.0):+.2f}" if liv_uv.get("beta_decomposition") else "n/a"
    s0_w = f"{s0_uv.get('beta_decomposition', {}).get('width_w', 0.0):+.2f}" if s0_uv.get("beta_decomposition") else "n/a"
    ax.text(
        0.03, 0.05,
        f"VERDICT: INCONCLUSIVE (UNRELAXED / REGIME SHIFT)\n"
        f"0 closed tiers | RT={tot_rt} | Bare S0 matches Living\n"
        f"Desc. β: Liv={liv_b} (w:{liv_w}), S0={s0_b} (w:{s0_w})",
        transform=ax.transAxes, fontsize=6.9,
        bbox=dict(boxstyle="round,pad=0.32", fc="#FDE8E8", ec="#C81E1E", alpha=0.93),
    )
    ax.set_xscale("log")
    ax.set_xticks(n4_vals); ax.get_xaxis().set_major_formatter(matplotlib.ticker.ScalarFormatter())
    if all_lo and all_hi:
        lo = min(all_lo); hi = max(all_hi); pad = max(0.30 * (hi - lo), 0.18)
        ax.set_ylim(max(0.0, lo - 1.35 * pad), hi + 1.10 * pad)
    ax.set_xlabel("Total 4-Volume $N_4$")
    ax.set_ylabel(r"Descriptive Estimator $a / \ell_{\rm Pl}$")
    ax.set_title("F. Part 3: Descriptive UV Spacing (Unrelaxed / Inconclusive)")
    ax.grid(alpha=0.3); ax.legend(fontsize=6.9, loc="upper right")

    mode_str = data["mode"].upper()
    fig.suptitle(
        f"EXP-LP-119 R2 ({mode_str}): Non-Local T(28+82), V-PT & Two-Stage Living CliffordCLR (Audited Diagnostic View)",
        fontsize=13.2, fontweight="bold", y=0.965,
    )
    fig.savefig(out_png, dpi=160)
    plt.close(fig)


def run_readjudicate_from_r1(r1_json_path: Path, no_write_receipt: bool) -> None:
    """Deterministically re-adjudicate an immutable R1 confirmatory receipt without rerunning the 3h MC:
      1. Verifies the R1 archive SHA-256 against its .sha256 sidecar,
      2. Re-runs 50-digit log-shifted G0 gate (P2.2),
      3. Compiles the byte-identical C99 engine (asserting exact c_source_sha256 parity with R1!)
         solely to run the fast (~3s) post-growth initial-phase audit on all Part 2 chains (P1.4),
      4. Recomputes LOO T_blob, full-ring switches, and window-offset diagnostics directly from the
         locked raw Part 3 profiles/slot means (P1.2),
      5. Re-runs R2 adjudication (P1.1-P1.5), regenerates Figure 143 (P2.3), and writes the locked R2
         receipt + SHA-256 sidecar with full provenance linking to the immutable R1 archive."""
    t_start = time.time()
    r1_abs = (REPO_ROOT / r1_json_path).resolve() if not r1_json_path.is_absolute() else r1_json_path.resolve()
    r1_sha_actual = hashlib.sha256(r1_abs.read_bytes()).hexdigest()
    r1_sidecar = r1_abs.with_suffix(r1_abs.suffix + ".sha256")
    if r1_sidecar.exists():
        expected = r1_sidecar.read_text(encoding="utf-8").strip().split()[0]
        assert expected == r1_sha_actual, f"R1 archive SHA mismatch: expected {expected}, got {r1_sha_actual}"

    data = json.loads(r1_abs.read_text(encoding="utf-8"))
    print(f"=== EXP-LP-119 R2 RE-ADJUDICATION from {r1_abs.relative_to(REPO_ROOT)} (sha256={r1_sha_actual[:16]}...) ===", flush=True)

    # 1. Re-run log-shifted 50-digit G0 gate (P2.2)
    g0 = run_g0_mpmath_gate()
    assert g0["passed"], "G0 mpmath gate failed!"
    data["part_g0_mpmath"] = g0
    print(f"[G0 R2] passed={g0['passed']} log_shifted={g0['tele_db_log_shifted']} tele_db={g0['tele_db_rel_err']:.2e}", flush=True)

    # 2. Annotate P2.1 same-slice note & P2.2 sync note on retained records without altering raw data
    data["engine_self_tests"]["g2a_teleport"]["same_slice_note"] = (
        "cdt_move_teleport_28_82 permits strictly vertex-disjoint same-slice proposals "
        "(ts_add == ts_rem), which preserve exact detailed balance and global simplex counts "
        "with zero net inter-slice 3-volume transport."
    )
    sync_note = "Evaluated after block-end cdt_sync_r1 resynchronization; live un-resynced drift is verified inside G2A_teleport."
    for tn, blk in data["part1a_algorithmic_benchmark"].items():
        for ak in ("plain_local", "teleport_only", "convex_vpt_teleport"):
            for tag in ("warm", "cold"):
                blk[ak][tag]["r1_sync_err_note"] = sync_note
    for track_raw in ("living_stationary_raw", "static_s0_raw"):
        for tn, raw_list in data["part3_stationary_vpt_fss"][track_raw].items():
            for r in raw_list:
                r["r1_sync_err_note"] = sync_note

    # 3. Compile byte-identical C99 source & run fast post-growth phase audit on all Part 2 chains (P1.4)
    with tempfile.TemporaryDirectory() as td:
        lib, comp_meta = compile_exp119_lib(td)
        assert comp_meta["c_source_sha256"] == data["compiler"]["c_source_sha256"], (
            "C99 source hash diverged from R1! Keep C kernel byte-identical during R2 re-adjudication."
        )
        p2_pg = audit_part2_post_growth_phases(lib, data)
    data["part2_living_3arm"]["post_growth_phase_audit"] = p2_pg
    for tn, loc in data["part2_living_3arm"]["discovered_living_locus"].items():
        loc["parameter_status"] = "finite_trajectory_tail_average"
    print(
        f"[P2 Post-Growth Audit] n={p2_pg['n_chains_audited']} max_replay_err={p2_pg['max_init_diagnostics_replay_err']:.2e} "
        f"InitB_PHASE_B={p2_pg['nominal_initB_classified_PHASE_B']}/{p2_pg['nominal_initB_total']} "
        f"counts={p2_pg['post_growth_phase_counts_by_init']}",
        flush=True,
    )

    # 4. Enrich Part 3 pooled records with exact LOO T_blob, full-ring switch & window offset diagnostics (P1.2)
    p3 = data["part3_stationary_vpt_fss"]
    for track in ("living_stationary", "static_s0"):
        for tc in data["tiers_config"]:
            tn = tc["tier"]
            enrich_part3_pooled_regime(p3[track][tn], p3[f"{track}_raw"][tn], track, tn)
            reg = p3[track][tn]["estimator_regime"]
            print(
                f"  [P3 Regime {track:17s} {tn:3s}] w={reg['w_fit']:.3f} stalk/A={reg['stalk_over_A']:.3f} "
                f"T_blob={reg['T_blob']} full={reg['is_full_ring']} LOO={reg['loo_T_blob']} "
                f"max_off={reg['max_window_offset_sigma']:.2f}sig geom_ok={reg['geometry_comparable_ok']}",
                flush=True,
            )

    # 5. Update provenance & re-adjudicate cleanly
    r1_prov = dict(data["provenance"])
    new_prov = _git_provenance()
    new_prov["revision"] = "R2_readjudicated_from_locked_R1_simulation"
    new_prov["r1_immutable_archive_relpath"] = str(r1_abs.relative_to(REPO_ROOT))
    new_prov["r1_immutable_archive_sha256"] = r1_sha_actual
    new_prov["r1_original_provenance"] = r1_prov
    data["provenance"] = new_prov
    data["revision"] = "R2"
    data["readjudication_elapsed_s"] = round(time.time() - t_start, 2)
    data["adjudication"] = adjudicate(data)
    clean_data = _sanitize_json(data)

    print("\n=== EXP-LP-119 R2 RE-ADJUDICATION SUMMARY ===", flush=True)
    print("GATES:", json.dumps(clean_data["adjudication"]["gates"], indent=2), flush=True)
    print("PART 1A PRIMARY:", json.dumps({
        tn: {
            "primary_all_eligible_R1_gaps": v["primary_all_eligible_R1_gaps"],
            "strongest_ctrl": v["strongest_equal_compute_control_algo"],
            "vpt_beats": v["vpt_beats_strongest_equal_compute_control"],
        } for tn, v in clean_data["adjudication"]["part1a_summary"].items()
    }, indent=2), flush=True)
    print("PART 3 UV VERDICTS:", json.dumps({
        k: {kk: v.get(kk) for kk in ("tiers_used", "beta", "beta_se", "beta_decomposition", "verdict", "blocking_reasons")}
        for k, v in clean_data["adjudication"]["part3_uv_scaling"].items() if isinstance(v, dict)
    }, indent=2), flush=True)

    payload = json.dumps(clean_data, indent=2, allow_nan=False)
    assert "/Users/" not in payload, "Local workstation path leak detected in JSON!"
    if not no_write_receipt:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        RESULTS_JSON.write_text(payload + "\n", encoding="utf-8")
        digest = hashlib.sha256(RESULTS_JSON.read_bytes()).hexdigest()
        RESULTS_SHA.write_text(f"{digest}  {RESULTS_JSON.name}\n", encoding="utf-8")
        generate_figure(clean_data, FIGURE_PNG)
        print(f"Wrote locked R2 receipt: {RESULTS_JSON.relative_to(REPO_ROOT)} (sha256={digest})", flush=True)
        print(f"Wrote updated figure: {FIGURE_PNG.relative_to(REPO_ROOT)}", flush=True)
    else:
        with tempfile.TemporaryDirectory() as ftd:
            generate_figure(clean_data, Path(ftd) / "r2_fig143_smoke.png")
        print("(--no-write-receipt set; R2 JSON + path-leak + fig143 smoke checks PASSED)", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="EXP-LP-119: Non-Local Teleport, V-PT & Two-Stage Living CDT")
    parser.add_argument("--mode", choices=["dev", "confirmatory"], default="dev")
    parser.add_argument("--no-write-receipt", action="store_true")
    parser.add_argument("--readjudicate-from", type=str, default=None,
                        help="Path to immutable R1 receipt JSON to re-adjudicate deterministically without rerunning MC")
    args = parser.parse_args()

    if args.readjudicate_from is not None:
        run_readjudicate_from_r1(Path(args.readjudicate_from), args.no_write_receipt)
        return

    t_global = time.time()
    dev_mode = (args.mode == "dev")
    ns = PHILOX_NAMESPACE_DEV if dev_mode else PHILOX_NAMESPACE_CONF
    ledger = PhiloxStreamLedger(ns)
    tiers_cfg = TIERS_DEV if dev_mode else TIERS_CONF
    p1a_cfg = PART1A_DEV if dev_mode else PART1A_CONF

    print(f"=== EXP-LP-119 ({args.mode.upper()}, ns=0x{ns:04X}) ===", flush=True)
    g0 = run_g0_mpmath_gate()
    print(f"[G0] 50-digit mpmath gate: passed={g0['passed']} tele_db={g0['tele_db_rel_err']:.2e} eo_oe={g0['eo_oe_reversibility_err']:.2e}", flush=True)
    assert g0["passed"], "G0 mpmath gate failed!"

    with tempfile.TemporaryDirectory() as td:
        lib, comp_meta = compile_exp119_lib(td)
        st_res = run_engine_self_tests(lib, ledger)
        print(
            f"[G2] Engine self-tests: all_passed={st_res['all_passed']} | "
            f"local_db={st_res['g2a_local']['max_db_err']:.2e} | "
            f"tele_pure_db={st_res['g2a_teleport']['cases']['pure_boltzmann']['max_db_err']:.2e} "
            f"({100*st_res['g2a_teleport']['cases']['pure_boltzmann']['acc_rate']:.1f}%) | "
            f"vpt_cancel={st_res['g2b_vpt_swap_and_rt']['swap_action_cancel_err']:.2e} "
            f"half_rt={st_res['g2b_vpt_swap_and_rt']['half_trip_rt']} full_rt={st_res['g2b_vpt_swap_and_rt']['full_trip_rt']}",
            flush=True,
        )
        assert st_res["all_passed"], "Engine self-tests failed!"

        # =========================================================================
        # PART 1A: Head-to-Head Equal-Budget Warm vs Cold Algorithmic Benchmark
        # =========================================================================
        print("\n--- PART 1A: Equal-Budget Head-to-Head Warm vs. Cold Benchmark ---", flush=True)
        part1a: Dict[str, Any] = {}
        for cfg in p1a_cfg:
            tn = cfg["tier"]; N4 = float(cfg["N4"]); T = int(cfg["T"]); V_min = float(cfg["V_min"]); M = int(cfg["M"])
            K4_top = calibrate_k4_at_volume(lib, T, 2.20, 0.60, N4, [ledger.derive(f"p1a_{tn}_k4top", i) for i in range(8)], TELEPORT_PERMILLE, dev_mode)
            K4_bot = calibrate_k4_at_volume(lib, T, 2.20, 0.60, V_min, [ledger.derive(f"p1a_{tn}_k4bot", i) for i in range(8)], TELEPORT_PERMILLE, dev_mode)
            blk: Dict[str, Any] = {"tier": tn, "N4": N4, "T": T, "V_min": V_min, "M": M, "K4_top": K4_top, "K4_bot": K4_bot}
            for algo_name, en_vpt, t_pm in [
                ("plain_local",         False, 0),
                ("teleport_only",       False, TELEPORT_PERMILLE),
                ("convex_vpt_teleport", True,  TELEPORT_PERMILLE),
            ]:
                blk[algo_name] = {}
                for tag, cold in [("warm", False), ("cold", True)]:
                    seeds = [ledger.derive(f"p1a_{tn}_{algo_name}_{tag}", i) for i in range(M)]
                    sw_sd = ledger.derive(f"p1a_{tn}_{algo_name}_{tag}_sw", 0)
                    r = run_fixed_hamiltonian_vpt_or_local(
                        lib, T, 2.20, 0.60, N4, V_min, M, float(cfg["max_sig"]), K4_top, K4_bot,
                        cold, en_vpt, t_pm, int(cfg["burn_blks"]), int(cfg["prod_blks"]), int(cfg["rpb"]), int(cfg["spr"]),
                        seeds, sw_sd, dev_mode, export_dH=False,
                    )
                    blk[algo_name][tag] = r
                    print(
                        f"  [P1A {tn} {algo_name:19s} {tag:4s}] R1={r['R1_prod_mean']:.3f}(q4={r['R1_q4']:.3f}) "
                        f"R2={r['cos3_fit']['R2']:.3f} r32={r['r32_mean']:.4f} RT={r['round_trips']} "
                        f"span={r['max_walker_span']}/{M-1} minAcc={r['min_swap_acc']:.2f} ({r['elapsed_s']:.0f}s)",
                        flush=True,
                    )
            part1a[tn] = blk

        # =========================================================================
        # PART 1B: Direct 1D-Umbrella Orthogonal-Obstruction Control
        # =========================================================================
        print("\n--- PART 1B: 1D-Umbrella Orthogonal-Obstruction Control ---", flush=True)
        part1b = run_part1b_1d_umbrella_obstruction(lib, ledger, dev_mode)
        print(
            f"  [P1B {int(part1b['N4'])//1000}k] mid(u0=0.38): Warm dF/du={part1b['warm'][1]['dF_du']:+.1f} (N0/N4={part1b['warm'][1]['N0_N4_mean']:.5f}) "
            f"vs Cold dF/du={part1b['cold'][1]['dF_du']:+.1f} (N0/N4={part1b['cold'][1]['N0_N4_mean']:.5f}) | opposing={part1b['opposing_force_mid']} ({part1b['elapsed_s']:.0f}s)",
            flush=True,
        )

        # =========================================================================
        # PART 2: Symmetric-Budget 3-Arm Living CliffordCLR (dK/dt != 0) Triangle
        # =========================================================================
        print("\n--- PART 2: Symmetric-Budget 3-Arm Living CliffordCLR (dK/dt != 0) ---", flush=True)
        part2: Dict[str, Any] = {"living_by_tier": {}, "uncoupled_c1_by_tier": {}, "frozen_by_tier": {}, "discovered_living_locus": {}}
        for tc in tiers_cfg:
            tn = tc["tier"]
            grp = run_part2_3arm_tier_parallel(lib, tc, ledger, dev_mode)
            part2["living_by_tier"][tn] = grp["living_coupled"]
            part2["uncoupled_c1_by_tier"][tn] = grp["uncoupled_c1"]
            part2["frozen_by_tier"][tn] = grp["frozen_null"]
            k0_star = float(np.mean([r["kappa0_tail_mean"] for r in grp["living_coupled"]]))
            dl_star = float(np.mean([r["delta_tail_mean"] for r in grp["living_coupled"]]))
            k4_star = float(np.mean([r["K4_crit"] for r in grp["living_coupled"]]))
            k0_unc = float(np.mean([r["kappa0_tail_mean"] for r in grp["uncoupled_c1"]]))
            part2["discovered_living_locus"][tn] = {
                "kappa0_star": k0_star, "delta_star": dl_star, "K4_guess": k4_star,
                "parameter_status": "finite_trajectory_tail_average",
            }
            print(
                f"  [P2 {tn}] Living: K0*={k0_star:.3f} Delta*={dl_star:.3f} K4={k4_star:.4f} | "
                f"Uncoupled c=1: K0={k0_unc:.3f} | sep={abs(k0_star - k0_unc):.3f} ({grp['living_coupled'][0]['elapsed_s']:.0f}s)",
                flush=True,
            )

        # =========================================================================
        # PART 3: Two-Stage Stationary V-PT Equilibrium Verification & UV Scaling
        # =========================================================================
        print("\n--- PART 3: Two-Stage Fixed-Coupling Stationary V-PT & UV Scaling ---", flush=True)
        part3: Dict[str, Any] = {
            "living_stationary": {}, "static_s0": {},
            "living_stationary_raw": {}, "static_s0_raw": {},
        }
        for tc in tiers_cfg:
            tn = tc["tier"]; N4 = float(tc["N4"]); T = int(tc["T"]); V_min = float(tc["V_min"]); M = int(tc["M"])
            n_reps = int(tc["stat_reps"])
            loc = part2["discovered_living_locus"][tn]
            for track_key, k0_v, dl_v, k4_g in [
                ("living_stationary", loc["kappa0_star"], loc["delta_star"], loc["K4_guess"]),
                ("static_s0",         2.20,               0.60,              0.916),
            ]:
                K4_top = calibrate_k4_at_volume(lib, T, k0_v, dl_v, N4, [ledger.derive(f"p3_{tn}_{track_key}_k4t", i) for i in range(8)], TELEPORT_PERMILLE, dev_mode, K4_guess=k4_g)
                K4_bot = calibrate_k4_at_volume(lib, T, k0_v, dl_v, V_min, [ledger.derive(f"p3_{tn}_{track_key}_k4b", i) for i in range(8)], TELEPORT_PERMILLE, dev_mode, K4_guess=K4_top)
                raw_reps = []
                for ri in range(n_reps):
                    cold = (ri >= n_reps // 2)  # Exact half Warm Flat, half Cold Shaped!
                    tag = "cold" if cold else "warm"
                    seeds = [ledger.derive(f"p3_{tn}_{track_key}_r{ri}", i) for i in range(M)]
                    sw_sd = ledger.derive(f"p3_{tn}_{track_key}_r{ri}_sw", 0)
                    r = run_fixed_hamiltonian_vpt_or_local(
                        lib, T, k0_v, dl_v, N4, V_min, M, float(tc["max_sig"]), K4_top, K4_bot,
                        cold, True, TELEPORT_PERMILLE,
                        int(tc["vpt_burn_blks"]), int(tc["vpt_prod_blks"]), int(tc["vpt_rpb"]), int(tc["vpt_spr"]),
                        seeds, sw_sd, dev_mode, export_dH=True,
                    )
                    raw_reps.append(r)
                    print(
                        f"  [P3 {tn} {track_key:17s} r{ri}({tag:4s})] R1={r['R1_prod_mean']:.3f}(q4={r['R1_q4']:.3f}) "
                        f"R2={r['cos3_fit']['R2']:.3f} a/lPl={r['a_lPl_2d']:.2f} RT={r['round_trips']} "
                        f"span={r['max_walker_span']}/{M-1} minAcc={r['min_swap_acc']:.2f} ({r['elapsed_s']:.0f}s)",
                        flush=True,
                    )
                pooled = pool_stationary_vpt_replicas(raw_reps, track_key, tn)
                part3[track_key][tn] = pooled
                part3[f"{track_key}_raw"][tn] = raw_reps
                print(
                    f"  ==> POOLED [{tn} {track_key}]: a/lPl={pooled['a_lPl_2d']:.3f}±{pooled['a_lPl_2d_se']:.3f} "
                    f"R2={pooled['cos3_fit']['R2']:.3f} dH={pooled['dH_geo']:.2f} "
                    f"|dR1_WC|={pooled['two_start_R1_gap']:.3f} closed={pooled['two_start_closure_ok']} RT={pooled['round_trips_per_rep']}",
                    flush=True,
                )

    data: Dict[str, Any] = {
        "experiment_id": "EXP-LP-119",
        "revision": "R2",
        "rung": "2.22",
        "target": "3C-2",
        "lean_module": "Foundation/Rung2_Matter_3D/FourDNonLocalTeleportAndVolumeTemperingRelaxationLaw.lean",
        "mode": args.mode,
        "provenance": _git_provenance(),
        "compiler": comp_meta,
        "seed_audit": ledger.summary(),
        "part1a_config": p1a_cfg,
        "tiers_config": tiers_cfg,
        "part_g0_mpmath": g0,
        "engine_self_tests": st_res,
        "part1a_algorithmic_benchmark": part1a,
        "part1b_1d_umbrella_obstruction": part1b,
        "part2_living_3arm": part2,
        "part3_stationary_vpt_fss": part3,
        "total_elapsed_s": round(time.time() - t_global, 2),
    }
    data["adjudication"] = adjudicate(data)
    clean_data = _sanitize_json(data)

    print(f"\n=== EXP-LP-119 COMPLETE ({clean_data['total_elapsed_s']:.1f}s) ===", flush=True)
    print("GATES:", json.dumps(clean_data["adjudication"]["gates"], indent=2), flush=True)
    print("UV SCALING:", json.dumps(clean_data["adjudication"]["part3_uv_scaling"], indent=2), flush=True)

    if not args.no_write_receipt:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        payload = json.dumps(clean_data, indent=2, allow_nan=False)
        assert "/Users/" not in payload, "Local workstation path leak detected in JSON!"
        RESULTS_JSON.write_text(payload + "\n", encoding="utf-8")
        digest = hashlib.sha256(RESULTS_JSON.read_bytes()).hexdigest()
        RESULTS_SHA.write_text(f"{digest}  {RESULTS_JSON.name}\n", encoding="utf-8")
        generate_figure(clean_data, FIGURE_PNG)
        print(f"Wrote locked receipt: {RESULTS_JSON.relative_to(REPO_ROOT)} (sha256={digest})", flush=True)
        print(f"Wrote figure: {FIGURE_PNG.relative_to(REPO_ROOT)}", flush=True)
    else:
        # Still smoke-test RFC-8259 JSON serialization & figure generation to a temporary file!
        payload = json.dumps(clean_data, indent=2, allow_nan=False)
        assert "/Users/" not in payload, "Local workstation path leak detected in JSON!"
        with tempfile.TemporaryDirectory() as ftd:
            generate_figure(clean_data, Path(ftd) / "dev_fig143_smoke.png")
        print("(--no-write-receipt set; RFC-8259 JSON + path-leak + fig143 smoke checks PASSED)", flush=True)


if __name__ == "__main__":
    main()
