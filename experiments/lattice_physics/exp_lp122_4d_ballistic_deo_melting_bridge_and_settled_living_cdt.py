#!/usr/bin/env python3
"""
EXP-LP-122 (Rung 2.25 / Target 3C-2 — 4D Spacetime Continuum Scaling & Settled Living CliffordCLR):
Non-Reversible Ballistic Deterministic Even-Odd (DEO) Parallel Tempering + Fixed-N_4 Equi-Rejected
kappa_0 Coupling-Tempering Bridge + Settled Living CliffordCLR (dK/dt != 0) 3-Arm Equilibration on
Non-Wrapping 4D CDT Periodic Rings (5k - 12.5k).

Lean 4 Companion:
  Foundation/Rung2_Matter_3D/FourDBallisticDeoMeltingBridgeAndSettledLivingCdtLaw.lean
  (Module 122, Parts 1-4; 5 registered nodes: 3 .mathematics + 2 .rooted)

R2 Scope & Diagnostic Correction Note (after Round-1 Cold Audit):
  - Locked R1 confirmatory receipt (`exp_lp122_results.json`, sha256 `73b18beff4b7007b...`) and
    `fig149` are preserved byte-for-byte untouched from commit `33c098342c0f4bc7707f76a4ba1587148688b407`.
  - Direct top-slot replay on Part 4 V1 (`5k`, `kappa_0 = 3.40`) measures `N32/N41 ~ 0.675-0.680`
    (`0/30` Phase-A frames vs. the `< 0.20` Phase-A criterion in `m078.classify_cdt_phase`). Thus
    `kappa_0 = 3.40` is a C-to-crossover coupling-tempering endpoint, NOT a verified Phase-A
    melting endpoint, and droplet-memory erasure claims are withdrawn.
  - Historical baseline note (`EXP-LP-120A` at `efa41c33f`): `EXP-LP-120A` used randomized EO/OE
    double sweeps per round (whereas Part 2's `SEO_Vonly` and `SEO_k0PT` controls use one
    random-parity sweep per round matching `DEO_k0PT`), and `EXP-LP-120A` Part 2 already ran with
    `TELEPORT_PERMILLE = 40` inherited from `m119` (vs. `20` here). Thus Part 3's tighter coupling
    settlement accompanies longer relaxation (`24M` vs. `8.16M` moves/chain), `TELE_PERMILLE = 20`,
    and 2-point epoch averaging jointly without isolating individual causal contributions.
  - Allocator note: `PhiloxStreamLedger` (inherited legacy class name from `m119`) derives unique
    64-bit seeds via truncated SHA-256 stream keys feeding `xoroshiro128+`.
  - Regression uncertainty note: `fit_weighted_uv_power_law` reports `max(SE_WLS, SE_LOO)` (not
    purely LOO jackknife SE when `SE_WLS > SE_LOO`). Full per-block raw profiles are not stored in
    the compact JSON receipt and are reconstructed by deterministic replay from commit `33c098342`.

Scientific Structure:
  - Part G0: 55-digit mpmath verification of Module 122 algebraic, Markov, equi-rejection,
    joint 5-parameter swap DB, small-volume coupling-bridge barrier, and Living Bessel identities.
  - Part 1:  Live C99 engine self-tests:
             ST1 (strict inter-slice T_strict(28+82) DB),
             ST2 (independent full-action 5-parameter joint (V, kappa0, Delta, K4, eps) swap DB),
             ST3 (live DEO alternating-parity, half-trip rejection, and exact 1/2 ballistic rate FSM).
  - Part 2:  Directive #0 Equal-Compute 3-Way Algorithmic Bake-Off on 5k (T=36):
             (1) SEO_Vonly (single random-parity sweep volume-only baseline control, M=12),
             (2) SEO_k0PT  (single random-parity sweep on fixed-N_4 equi-rejected kappa_0 bridge, M=16),
             (3) DEO_k0PT  (non-reversible ballistic DEO on the exact same locked kappa_0 bridge, M=16),
             at 100% matched total local MC moves (216,000,000 moves/start) across all 3 arms!
  - Part 3:  Settled Living CliffordCLR (dK/dt != 0) 3-Arm Causal Equilibration on 6.5k (T=38):
             strict 1:1 parity (4/4/4 chains), strict inter-slice teleportation (20 permille) active
             symmetrically, 48 adapt + 48 prod epochs x 250k = 24M moves/chain with 2-point epoch
             averaging (bare couplings settle to gap=0.0009, drift=0.0035; geometry R1 gap remains open).
  - Part 4:  4-Volume Non-Wrapping Continuum UV Ladder (5k, 6.5k, 9k, 12.5k; T/N4^{1/4} in [4.23, 4.35])
             using locked ballistic DEO + fixed-N_4 equi-rejected kappa_0 coupling-tempering bridge
             (kappa_0 in [2.20, 3.40]; thread-balanced M = 16, 24, 24, 32), strict 4-gate qualification
             (non-wrapping + rt_min >= 2 + R1_wc_gap <= 0.06 + R1_half_drift <= 0.08),
             canonical minisuperspace a/l_Pl extraction (raw + Hartlap-debiased + Method B), and
             weighted log-log UV scaling fit beta with conservative max(SE_WLS, SE_LOO) uncertainty.
"""
from __future__ import annotations

import argparse
import ctypes
import hashlib
import json
import math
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
from experiments.lattice_physics import exp_lp119_4d_nonlocal_teleport_vpt_and_living_stationary_cdt as m119
from experiments.lattice_physics import exp_lp120a_4d_centered_vpt_nonwrapping_living_cdt as m120a

RESULTS_DIR = SCRIPT_PATH.parent / "results"
FIGURES_DIR = SCRIPT_PATH.parent / "figures"
RESULTS_JSON = RESULTS_DIR / "exp_lp122_results.json"
RESULTS_SHA = RESULTS_DIR / "exp_lp122_results.json.sha256"
CORRECTION_JSON = RESULTS_DIR / "exp_lp122_r2_scope_and_diagnostic_correction.json"
CORRECTION_SHA = RESULTS_DIR / "exp_lp122_r2_scope_and_diagnostic_correction.json.sha256"
FIGURE_PNG = FIGURES_DIR / "fig149_exp_lp122_4d_ballistic_deo_melting_bridge_and_settled_living_cdt.png"
LEAN_MODULE_PATH = (
    REPO_ROOT / "Foundation/Rung2_Matter_3D/FourDBallisticDeoMeltingBridgeAndSettledLivingCdtLaw.lean"
)

# Virgin Rung 2.25 stream namespaces (SHA-256 stream keys -> xoroshiro128+; legacy PhiloxStreamLedger name)
PHILOX_NAMESPACE_CONF = 0x21AF
PHILOX_NAMESPACE_DEV = 0x2191

KAPPA0_CANON = 2.20
DELTA_CANON = 0.60
KAPPA0_MELT_MAX = 3.40      # High-overlap kappa_0 coupling-tempering endpoint at fixed N_4 (C-to-crossover flank; NOT verified Phase A — see R2 correction)
TELE_PERMILLE = 20          # 2.0% strict inter-slice T_strict(28+82) active across all arms
CLOSURE_TOL_R1 = 0.06       # Strict two-start R1 closure tolerance (Module 122 Part 3B)
DRIFT_TOL_R1 = 0.08         # Strict tail half-drift bound (Module 122 Part 3B)
RT_MIN_QUAL = 2             # Strengthened multi-RT qualification gate (rt_min >= 2)
V3_BLOB_THRESH = 55.0

# Part 2 Equal-Compute 3-Way Bake-Off on 5k (T=36):
# M_v = 12 (SEO_Vonly) vs M_k = 16 (SEO_k0PT & DEO_k0PT, exact 2 slots/thread)
# Exact move parity: 12 * 240 == 16 * 180 == 2,880 slot-rounds/block (216M total local moves/start!)
BAKEOFF_CONF: Dict[str, Any] = {
    "id": "Bakeoff_5k", "N4": 5000.0, "T": 36, "V_min": 1800.0, "max_sig": 240.0,
    "M_v": 12, "M_k": 16, "kappa0_max": KAPPA0_MELT_MAX,
    "burn_blks": 6, "prod_blks": 24,
    "rpb_v": 240, "rpb_k": 180,  # 12 * 240 = 2,880 == 16 * 180 = 2,880 exact!
    "spr": 2500,
}
BAKEOFF_DEV: Dict[str, Any] = {
    "id": "Bakeoff_5k_dev", "N4": 5000.0, "T": 36, "V_min": 1800.0, "max_sig": 250.0,
    "M_v": 12, "M_k": 16, "kappa0_max": KAPPA0_MELT_MAX,
    "burn_blks": 2, "prod_blks": 6,
    "rpb_v": 120, "rpb_k": 90,   # 12 * 120 = 1,440 == 16 * 90 = 1,440 exact!
    "spr": 1500,
}

# Part 4 Non-Wrapping 4-Volume Continuum UV Ladder (T / N_4^{1/4} in [4.23, 4.35])
# Ballistic DEO + Fixed-N_4 Equi-Rejected kappa_0 Coupling-Tempering Bridge
# Exact multiples of 8 threads (M = 16, 24, 24, 32 => 2, 3, 3, 4 slots/thread; 100% load-balanced!)
CONF_VOLUME_LADDER: List[Dict[str, Any]] = [
    {"id": "V1_5k",    "N4": 5000.0,  "T": 36, "M": 16, "kappa0_max": KAPPA0_MELT_MAX, "burn_blks": 12, "prod_blks": 30, "rpb": 240, "spr": 2500},
    {"id": "V2_6p5k",  "N4": 6500.0,  "T": 38, "M": 24, "kappa0_max": KAPPA0_MELT_MAX, "burn_blks": 14, "prod_blks": 34, "rpb": 240, "spr": 2500},
    {"id": "V3_9k",    "N4": 9000.0,  "T": 42, "M": 24, "kappa0_max": KAPPA0_MELT_MAX, "burn_blks": 16, "prod_blks": 36, "rpb": 240, "spr": 2500},
    {"id": "V4_12p5k", "N4": 12500.0, "T": 46, "M": 32, "kappa0_max": KAPPA0_MELT_MAX, "burn_blks": 18, "prod_blks": 40, "rpb": 240, "spr": 2500},
]
DEV_VOLUME_LADDER: List[Dict[str, Any]] = [
    {"id": "V1_5k",    "N4": 5000.0,  "T": 36, "M": 16, "kappa0_max": KAPPA0_MELT_MAX, "burn_blks": 2, "prod_blks": 10, "rpb": 80, "spr": 1500},
    {"id": "V2_6p5k",  "N4": 6500.0,  "T": 38, "M": 24, "kappa0_max": KAPPA0_MELT_MAX, "burn_blks": 2, "prod_blks": 10, "rpb": 80, "spr": 1500},
]


def _git_provenance_122() -> Dict[str, Any]:
    def _cmd(argv: List[str]) -> str:
        try:
            return subprocess.check_output(argv, cwd=str(REPO_ROOT), text=True).strip()
        except Exception:
            return "unknown"

    head = _cmd(["git", "rev-parse", "HEAD"])
    branch = _cmd(["git", "rev-parse", "--abbrev-ref", "HEAD"])
    dirty = bool(_cmd(["git", "status", "--porcelain"]))
    return {
        "git_head_sha": head,
        "git_branch": branch,
        "git_dirty": dirty,
        "script_relpath": str(SCRIPT_PATH.relative_to(REPO_ROOT)),
        "script_sha256": hashlib.sha256(SCRIPT_PATH.read_bytes()).hexdigest(),
        "lean_module_relpath": str(LEAN_MODULE_PATH.relative_to(REPO_ROOT)),
        "lean_module_sha256": hashlib.sha256(LEAN_MODULE_PATH.read_bytes()).hexdigest()
        if LEAN_MODULE_PATH.exists()
        else None,
    }


def build_exp122_c_source() -> str:
    """Extends EXP-LP-120A's exact C99 4D CDT engine with:
      1. cdt_genpt_run_block_122(..., int swap_mode, int *parity_state, ...):
         - swap_mode == 0: Reversible SEO (1 random-parity sweep per round after local moves);
         - swap_mode == 1: Non-reversible Ballistic DEO (1 deterministic alternating even/odd
           sweep per round after local moves, preserving *parity_state seamlessly across blocks).
      2. cdt_audit_deo_and_fsm_122: Live C99 unit test verifying exact DEO parity alternation,
         half-trip rejection on M=4 (rt == 0 after 3 sweeps even though walker 0 reaches slot 3),
         exact first full round-trip by sweep 7 (rt == 1), and exact Syed et al. asymptotic
         ballistic rate 1/2 RT/sweep (rt == 20 over 40 post-warmup sweeps)."""
    src = m120a.build_exp120a_c_source()
    extra_c = r"""
int cdt_genpt_run_block_122(
    CdtManifold **reps,
    const double *k0_arr, const double *dl_arr, const double *k4_arr,
    const double *eps_arr, const double *V_arr,
    int M, int n_threads, int n_swap_rounds, int steps_per_round,
    int do_swaps, int swap_mode, int *parity_state,
    uint64_t swap_rng[2], int *walker_id_at_slot, int *walker_state,
    int *walker_min_slot, int *walker_max_slot,
    int64_t *swap_att, int64_t *swap_acc
) {
    if (n_threads < 1) n_threads = 1;
    if (n_threads > VPT_MAX_THREADS) n_threads = VPT_MAX_THREADS;
    if (n_threads > M) n_threads = M;
    for (int i = 0; i < M; i++) {
        reps[i]->kappa0 = k0_arr[i]; reps[i]->delta = dl_arr[i];
        reps[i]->K4 = k4_arr[i]; reps[i]->eps_vol = eps_arr[i]; reps[i]->target_N4_41 = V_arr[i];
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
        if (steps_per_round > 0) {
            pthread_mutex_lock(&pool.mtx);
            pool.done_cnt = 0; pool.epoch++;
            pthread_cond_broadcast(&pool.cv_go);
            while (pool.done_cnt < n_threads) pthread_cond_wait(&pool.cv_done, &pool.mtx);
            pthread_mutex_unlock(&pool.mtx);
        }
        if (!do_swaps || M < 2) continue;
        int parity;
        if (swap_mode == 1) {
            parity = (*parity_state) & 1;
            *parity_state = 1 - parity;
        } else {
            parity = (int)(xoro_next(swap_rng) & 1ULL);
        }
        genpt_try_parity_sweep_120a(
            reps, k0_arr, dl_arr, k4_arr, eps_arr, V_arr, M, parity,
            swap_rng, walker_id_at_slot, swap_att, swap_acc
        );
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

void cdt_audit_deo_and_fsm_122(
    CdtManifold **reps4,
    int *out_rt_after_3, int *out_w0_slot_after_3, int *out_parity_after_3,
    int *out_rt_next_4, int *out_rt_next_40, int *out_parity_end
) {
    double k0[4] = {2.2, 2.2, 2.2, 2.2};
    double dl[4] = {0.6, 0.6, 0.6, 0.6};
    double k4[4] = {0.916, 0.916, 0.916, 0.916};
    double ep[4] = {1e-5, 1e-5, 1e-5, 1e-5};
    double V[4]  = {2000.0, 2000.0, 2000.0, 2000.0};
    uint64_t srng[2] = {0x123456789ABCDEF0ULL, 0xFEDCBA9876543211ULL};
    int wid[4] = {0, 1, 2, 3};
    int ws[4]  = {1, 0, 0, 0};
    int wmin[4] = {0, 1, 2, 3}, wmax[4] = {0, 1, 2, 3};
    int64_t satt[3] = {0, 0, 0}, sacc[3] = {0, 0, 0};
    int parity = 0;

    int rt3 = cdt_genpt_run_block_122(reps4, k0, dl, k4, ep, V, 4, 2, 3, 0, 1, 1, &parity, srng, wid, ws, wmin, wmax, satt, sacc);
    int w0_pos = -1;
    for (int sl = 0; sl < 4; sl++) if (wid[sl] == 0) w0_pos = sl;
    *out_rt_after_3 = rt3;
    *out_w0_slot_after_3 = w0_pos;
    *out_parity_after_3 = parity;

    int rt4 = cdt_genpt_run_block_122(reps4, k0, dl, k4, ep, V, 4, 2, 4, 0, 1, 1, &parity, srng, wid, ws, wmin, wmax, satt, sacc);
    *out_rt_next_4 = rt4;

    (void)cdt_genpt_run_block_122(reps4, k0, dl, k4, ep, V, 4, 2, 1, 0, 1, 1, &parity, srng, wid, ws, wmin, wmax, satt, sacc);
    int rt40 = cdt_genpt_run_block_122(reps4, k0, dl, k4, ep, V, 4, 2, 40, 0, 1, 1, &parity, srng, wid, ws, wmin, wmax, satt, sacc);
    *out_rt_next_40 = rt40;
    *out_parity_end = parity;
}
"""
    return src + "\n" + extra_c


def compile_exp122_lib(td: str) -> Tuple[ctypes.CDLL, Dict[str, Any]]:
    src = build_exp122_c_source()
    cp = Path(td) / "exp122.c"
    sp = Path(td) / "exp122.so"
    cp.write_text(src, encoding="utf-8")
    subprocess.check_call(
        ["cc", "-O3", "-mcpu=native", "-shared", "-fPIC", str(cp), "-o", str(sp), "-lm", "-lpthread"]
    )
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
    lib.cdt_genpt_run_block_122.argtypes = [
        ctypes.POINTER(ctypes.c_void_p),
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
        ctypes.c_int, ctypes.c_int, ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_uint64), ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_int64), ctypes.POINTER(ctypes.c_int64),
    ]
    lib.cdt_genpt_run_block_122.restype = ctypes.c_int
    lib.cdt_pool_step_independent.argtypes = [ctypes.POINTER(ctypes.c_void_p), ctypes.c_int, ctypes.c_int, ctypes.c_int]
    lib.cdt_vpt_get_slot_stats.argtypes = [
        ctypes.POINTER(ctypes.c_void_p), ctypes.c_int,
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
    ]
    lib.cdt_audit_vpt_swap_db_120a.argtypes = [
        ctypes.c_void_p, ctypes.c_void_p,
        ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.POINTER(ctypes.c_double),
    ]
    lib.cdt_audit_deo_and_fsm_122.argtypes = [
        ctypes.POINTER(ctypes.c_void_p),
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
    ]
    return lib, {"c_source_sha256": hashlib.sha256(src.encode("utf-8")).hexdigest()}


def run_g0_mpmath_gate() -> Dict[str, Any]:
    """55-digit mpmath verification of Module 122 Parts 1-3."""
    mp.mp.dps = 55

    PE = [[mp.mpf(0), mp.mpf(1), mp.mpf(0)], [mp.mpf(1), mp.mpf(0), mp.mpf(0)], [mp.mpf(0), mp.mpf(0), mp.mpf(1)]]
    PO = [[mp.mpf(1), mp.mpf(0), mp.mpf(0)], [mp.mpf(0), mp.mpf(0), mp.mpf(1)], [mp.mpf(0), mp.mpf(1), mp.mpf(0)]]
    P = [[sum(PE[i][k] * PO[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    u = [mp.mpf(1) / 3] * 3
    gb_err = max(abs(sum(u[i] * P[i][j] for i in range(3)) - u[j]) for j in range(3))
    nonrev_gap = abs(u[0] * P[0][2] - u[2] * P[2][0])

    r_nonunif = [mp.mpf("0.34") + mp.mpf("0.015") * k for k in range(17)]
    N_gaps = len(r_nonunif)
    Lam = sum(r_nonunif)
    I_non = sum(rk / (1 - rk) for rk in r_nonunif)
    tau_seo = mp.mpf(1) / (2 * (N_gaps + I_non))
    tau_deo = mp.mpf(1) / (2 * (1 + I_non))
    speedup_err = abs((tau_deo / tau_seo) - (N_gaps + I_non) / (1 + I_non))
    I_opt_bound = (N_gaps * Lam) / (N_gaps - Lam)
    tau_opt = (N_gaps - Lam) / (2 * (N_gaps + (N_gaps - 1) * Lam))
    r_unif = [Lam / N_gaps] * N_gaps
    I_unif = sum(rk / (1 - rk) for rk in r_unif)
    tau_deo_unif = mp.mpf(1) / (2 * (1 + I_unif))
    equi_eq_err = abs(tau_deo_unif - tau_opt)

    def act(k0, k4, dl, ep, V, n0, n41, n32):
        n4 = n41 + n32
        return -(k0 + 6 * dl) * n0 + k4 * n4 + dl * n41 + ep * (n4 - V) ** 2

    k0a, k4a, dla, epa, Va = mp.mpf("2.2"), mp.mpf("0.9165"), mp.mpf("0.60"), mp.mpf("2.15e-5"), mp.mpf("6500")
    k0b, k4b, dlb, epb, Vb = mp.mpf("3.6"), mp.mpf("1.0310"), mp.mpf("0.55"), mp.mpf("2.80e-5"), mp.mpf("5000")
    n0A, n41A, n32A = mp.mpf("612"), mp.mpf("2940"), mp.mpf("3585")
    n0B, n41B, n32B = mp.mpf("665"), mp.mpf("2210"), mp.mpf("2795")
    Saa, Sbb = act(k0a, k4a, dla, epa, Va, n0A, n41A, n32A), act(k0b, k4b, dlb, epb, Vb, n0B, n41B, n32B)
    Sab, Sba = act(k0b, k4b, dlb, epb, Vb, n0A, n41A, n32A), act(k0a, k4a, dla, epa, Va, n0B, n41B, n32B)
    dS_fwd = (Sab + Sba) - (Saa + Sbb)
    dS_bilin = (
        ((k0a - k0b) + 6 * (dla - dlb)) * (n0A - n0B)
        + (k4b - k4a) * ((n41A + n32A) - (n41B + n32B))
        + (dlb - dla) * (n41A - n41B)
        + (epb * (n41A + n32A - Vb) ** 2 + epa * (n41B + n32B - Va) ** 2
           - epa * (n41A + n32A - Va) ** 2 - epb * (n41B + n32B - Vb) ** 2)
    )
    S_ref = min(Saa + Sbb, Sab + Sba)
    db_lhs = mp.exp(-((Saa + Sbb) - S_ref)) * min(mp.mpf(1), mp.exp(-dS_fwd))
    db_rhs = mp.exp(-((Sab + Sba) - S_ref)) * min(mp.mpf(1), mp.exp(dS_fwd))
    joint_db_err = abs(db_lhs - db_rhs)

    d_k, sig0_sq, V_min, V_0 = mp.mpf("0.08"), mp.mpf("0.025"), mp.mpf("5000"), mp.mpf("12500")
    B_min = mp.mpf("0.5") * d_k ** 2 * sig0_sq * V_min
    B_0 = mp.mpf("0.5") * d_k ** 2 * sig0_sq * V_0
    bar_ratio_err = abs((B_min / B_0) - (V_min / V_0))

    r_4d = mp.mpf("5.0")
    r0_fn = lambda K: mp.besseli(1, K) / mp.besseli(0, K)
    K_1 = mp.findroot(lambda K: r0_fn(K) - 2 * K / r_4d, mp.mpf("1.6"))
    K_liv = mp.findroot(lambda K: mp.mpf("0.90") * r0_fn(K) - 2 * K / r_4d, mp.mpf("1.0"))

    errs = {
        "deo_3state_global_balance": float(gb_err),
        "deo_3state_breaks_db": 0.0 if nonrev_gap > mp.mpf("0.30") else 1.0,
        "syed_ballistic_speedup_ratio": float(speedup_err),
        "syed_ballistic_strict_ineq": 0.0 if (0 < tau_seo < tau_deo <= mp.mpf("0.5")) else 1.0,
        "cauchy_schwarz_strict_gap": 0.0 if (I_non > I_opt_bound and tau_deo < tau_opt) else 1.0,
        "cauchy_schwarz_equirejection_attainment": float(equi_eq_err),
        "joint_5param_swap_bilinear": float(abs(dS_fwd - dS_bilin)),
        "joint_5param_swap_logshifted_db": float(joint_db_err),
        "small_volume_barrier_ratio": float(bar_ratio_err),
        "living_bessel_K_liv_lt_K1": 0.0 if (0 < K_liv < K_1) else 1.0,
    }
    max_err = max(errs.values())
    return {
        "dps": 55,
        "K_1_r5": float(K_1),
        "K_liv_c090_r5": float(K_liv),
        "syed_example_speedup": float(tau_deo / tau_seo),
        "errors": errs,
        "max_err": max_err,
        "passed": bool(max_err < 1e-45),
    }


def run_engine_self_tests(lib: ctypes.CDLL, ledger: m119.PhiloxStreamLedger) -> Dict[str, Any]:
    # ST1: Strict inter-slice teleportation T_strict(28+82) DB
    s1 = ledger.derive("st1_strict_teleport_db", 0)
    m = lib.cdt_create(38, ctypes.c_uint64(s1))
    lib.cdt_set_params(m, KAPPA0_CANON, 0.25, DELTA_CANON, 2.0 / 6000.0, 6000.0, 0, 0.0, 760, 190000)
    lib.cdt_step_n(m, 220000)
    lib.cdt_set_params(m, KAPPA0_CANON, 0.916, DELTA_CANON, 0.50 / 6000.0, 6000.0, 0, 0.0, 760, 190000)
    lib.cdt_step_n(m, 120000)
    lib.cdt_sync_r1(m)
    tdb, tacc, tm50 = ctypes.c_double(), ctypes.c_int(), ctypes.c_int()
    n_trials = 15000
    lib.cdt_audit_teleport_db(m, n_trials, ctypes.byref(tdb), ctypes.byref(tacc), ctypes.byref(tm50))
    r1_err_m1 = float(lib.cdt_r1_sync_err(m))

    # ST2: Independent full-action 5-parameter joint (V, kappa0, Delta, K4, eps) swap DB
    s2 = ledger.derive("st2_joint_5param_swap_db", 0)
    m2 = lib.cdt_create(38, ctypes.c_uint64(s2))
    lib.cdt_set_params(m2, 3.60, 0.50, 0.55, 2.0 / 5000.0, 5000.0, 0, 0.0, 760, 190000)
    lib.cdt_step_n(m2, 200000)
    lib.cdt_set_params(m2, 3.60, 1.03, 0.55, 0.50 / 5000.0, 5000.0, 0, 0.0, 760, 190000)
    lib.cdt_step_n(m2, 80000)
    lib.cdt_sync_r1(m2)
    r1_err_m2 = float(lib.cdt_r1_sync_err(m2))
    sw_err = ctypes.c_double()
    lib.cdt_audit_vpt_swap_db_120a(
        m, m2,
        KAPPA0_CANON, DELTA_CANON, 0.916, 1.0 / (2.0 * 240.0 ** 2), 6000.0,
        3.60, 0.55, 1.030, 1.0 / (2.0 * 210.0 ** 2), 5000.0,
        ctypes.byref(sw_err),
    )
    m50_2 = int(lib.cdt_verify_mod50(m2))
    lib.cdt_destroy(m); lib.cdt_destroy(m2)

    # ST3: Live DEO alternating-parity, half-trip rejection, and exact 1/2 ballistic rate FSM
    reps4 = (ctypes.c_void_p * 4)()
    for i in range(4):
        reps4[i] = lib.cdt_create(16, ctypes.c_uint64(ledger.derive("st3_deo_fsm", i)))
    rt3, w0_pos3, par3, rt4, rt40, par_end = (
        ctypes.c_int(), ctypes.c_int(), ctypes.c_int(),
        ctypes.c_int(), ctypes.c_int(), ctypes.c_int(),
    )
    lib.cdt_audit_deo_and_fsm_122(
        reps4, ctypes.byref(rt3), ctypes.byref(w0_pos3), ctypes.byref(par3),
        ctypes.byref(rt4), ctypes.byref(rt40), ctypes.byref(par_end),
    )
    st3_m50 = sum(1 if lib.cdt_verify_mod50(reps4[i]) != 0 else 0 for i in range(4))
    for i in range(4):
        lib.cdt_destroy(reps4[i])

    st3_ok = bool(
        rt3.value == 0 and w0_pos3.value == 3 and par3.value == 1
        and rt4.value == 1 and rt40.value == 20 and par_end.value == 0 and st3_m50 == 0
    )
    return {
        "ST1_strict_teleport_trials": n_trials,
        "ST1_strict_teleport_acc": int(tacc.value),
        "ST1_strict_teleport_acc_rate": float(tacc.value) / n_trials,
        "ST1_max_db_err": float(tdb.value),
        "ST1_r1_sync_err": r1_err_m1,
        "ST1_mod50_fail": int(tm50.value),
        "ST2_joint_5param_swap_db_err": float(sw_err.value),
        "ST2_r1_sync_err": r1_err_m2,
        "ST2_mod50_fail": m50_2,
        "ST3_deo_rt_after_3_half_trip": int(rt3.value),
        "ST3_deo_w0_slot_after_3": int(w0_pos3.value),
        "ST3_deo_parity_after_3": int(par3.value),
        "ST3_deo_rt_next_4_full_trip": int(rt4.value),
        "ST3_deo_rt_40_sweeps_ballistic": int(rt40.value),
        "ST3_deo_ballistic_rate": float(rt40.value) / 40.0,
        "ST3_deo_parity_end": int(par_end.value),
        "ST3_mod50_fail": int(st3_m50),
        "ST3_passed": st3_ok,
        "passed": bool(
            float(tdb.value) < 1e-12 and int(tm50.value) == 0 and int(tacc.value) > 0.70 * n_trials
            and float(sw_err.value) < 1e-12 and r1_err_m1 < 1e-9 and r1_err_m2 < 1e-9 and m50_2 == 0
            and st3_ok
        ),
    }


def calibrate_vonly_smooth_poly(
    lib: ctypes.CDLL,
    T: int,
    N4: float,
    V_min: float,
    M: int,
    max_sig: float,
    n_threads: int,
    ledger: m119.PhiloxStreamLedger,
    tag: str,
    dev_mode: bool,
) -> Dict[str, Any]:
    """EXP-LP-120A baseline smooth-poly K_4(1/V) volume-only pre-production calibration."""
    eps0 = 0.14 / N4
    V_arr, eps_arr, _, d_over_sig = m119.build_convex_vpt_schedule(
        N4, V_min, 0.916, 0.924, M, max_sig, eps0
    )
    k4_arr = m120a.calibrate_smooth_poly_vpt(
        lib, T, V_arr, eps_arr, TELE_PERMILLE, n_threads, ledger, tag, dev_mode
    )
    return {
        "ladder_type": "Vonly_smooth_poly",
        "M": M,
        "d_over_sig_base": float(d_over_sig),
        "s_knots": np.linspace(0.0, 1.0, M, dtype=np.float64),
        "V_arr": np.asarray(V_arr, dtype=np.float64),
        "k0_arr": np.full(M, KAPPA0_CANON, dtype=np.float64),
        "dl_arr": np.full(M, DELTA_CANON, dtype=np.float64),
        "k4_arr": np.asarray(k4_arr, dtype=np.float64),
        "eps_arr": np.asarray(eps_arr, dtype=np.float64),
        "cal_acc_last": [],
    }


def calibrate_fixed_n4_kappa0_equirejection(
    lib: ctypes.CDLL,
    T: int,
    N4: float,
    M: int,
    kappa0_max: float,
    n_threads: int,
    ledger: m119.PhiloxStreamLedger,
    tag: str,
    dev_mode: bool,
) -> Dict[str, Any]:
    """Pre-production calibration of a fixed-N_4 equi-rejected kappa_0 coupling-tempering ladder:
      - All M slots share exact target volume N_4 and canonical eps0 = 0.14 / N_4 (avoiding large-V diffusion).
      - kappa_0 spans [2.20, kappa0_max] (softening toward the C-to-crossover flank at slot M-1; direct
        V1 replay confirms slot M-1 at kappa_0 = 3.40 stays in CROSSOVER/PHASE_C_DS with 0/30 Phase-A frames).
      - Stage 1 centers K_4(kappa_0) as a smooth cubic polynomial at tight eps_cal = 0.50 / N_4.
      - Stage 2 runs coupled DEO swaps at true eps0 with Syed et al. (2022) cumulative-barrier
        equi-rejection knot redistribution on rounds 1..3, followed by fixed-knot K_4 centering
        polish on the final rounds. All calibration replicas are destroyed before production."""
    eps0 = 0.14 / N4
    V_arr = np.full(M, N4, dtype=np.float64)
    eps_arr = np.full(M, eps0, dtype=np.float64)
    dl_arr = np.full(M, DELTA_CANON, dtype=np.float64)
    s_knots = np.linspace(0.0, 1.0, M, dtype=np.float64)
    k0_arr = KAPPA0_CANON + s_knots * (kappa0_max - KAPPA0_CANON)
    k4_arr = np.array([0.916 + 0.082 * (k - KAPPA0_CANON) for k in k0_arr], dtype=np.float64)
    eps_cal = np.full(M, 0.50 / N4, dtype=np.float64)

    reps = (ctypes.c_void_p * M)()
    sds = [ledger.derive(f"cal_{tag}_slot", i) for i in range(M)]
    lib.cdt_vpt_parallel_grow_gen(
        reps, M, min(M, n_threads), T,
        (ctypes.c_double * M)(*k0_arr), (ctypes.c_double * M)(*dl_arr),
        (ctypes.c_double * M)(*k4_arr), (ctypes.c_double * M)(*eps_cal), (ctypes.c_double * M)(*V_arr),
        (ctypes.c_uint64 * M)(*sds), (ctypes.c_int * M)(*([0] * M)), TELE_PERMILLE, 20 * T, 190000,
    )
    o0 = np.zeros(M); o4 = np.zeros(M); o41 = np.zeros(M); or1 = np.zeros(M)
    p0 = o0.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    p4 = o4.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    p41 = o41.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    pr1 = or1.ctypes.data_as(ctypes.POINTER(ctypes.c_double))

    # Stage 1: Independent cubic-smooth K_4(kappa_0) centering at tight eps_cal
    n_s1 = 4 if dev_mode else 6
    steps_s1 = 100000 if dev_mode else int(120000 * max(1.0, N4 / 5000.0))
    for _ in range(n_s1):
        lib.cdt_pool_step_independent(reps, M, min(M, n_threads), steps_s1)
        lib.cdt_vpt_get_slot_stats(reps, M, p0, p4, p41, pr1)
        for k in range(M):
            dk4 = float(np.clip(1.4 * eps_cal[k] * (o4[k] - N4), -0.04, 0.04))
            k4_arr[k] = float(np.clip(k4_arr[k] + dk4, 0.30, 3.00))
        k4_arr = np.polyval(np.polyfit(k0_arr, k4_arr, 3), k0_arr)
        for k in range(M):
            lib.cdt_set_params(reps[k], k0_arr[k], k4_arr[k], DELTA_CANON, eps_cal[k], N4, 0, 0.0, 20 * T, 190000)

    # Stage 2: Coupled DEO + Syed et al. equi-rejection knot redistribution + final fixed-knot K_4 polish
    for k in range(M):
        lib.cdt_set_params(reps[k], k0_arr[k], k4_arr[k], DELTA_CANON, eps_arr[k], N4, 0, 0.0, 20 * T, 190000)
    sw_s = ledger.derive(f"cal_{tag}_swap", 0)
    sw_rng = (ctypes.c_uint64 * 2)(sw_s, (sw_s ^ 0x9E3779B97F4A7C15) | 1)
    wid = (ctypes.c_int * M)(*range(M))
    ws = (ctypes.c_int * M)(*[1 if i == 0 else 0 for i in range(M)])
    satt = (ctypes.c_int64 * max(1, M - 1))(*([0] * max(1, M - 1)))
    sacc = (ctypes.c_int64 * max(1, M - 1))(*([0] * max(1, M - 1)))
    par_st = ctypes.c_int(0)

    n_s2 = 4 if dev_mode else 6
    n_eq_end = 2 if dev_mode else 3
    n_sub = 3 if dev_mode else 5
    rpb_c = 50 if dev_mode else 80
    spr_c = 1200 if dev_mode else 1500
    accs_first: List[float] = []
    accs_last: List[float] = []

    for rnd in range(n_s2):
        for j in range(M - 1):
            satt[j] = 0; sacc[j] = 0
        k0_c = (ctypes.c_double * M)(*k0_arr)
        dl_c = (ctypes.c_double * M)(*dl_arr)
        k4_c = (ctypes.c_double * M)(*k4_arr)
        ep_c = (ctypes.c_double * M)(*eps_arr)
        V_c = (ctypes.c_double * M)(*V_arr)
        n4_avg = np.zeros(M)
        for _ in range(n_sub):
            lib.cdt_genpt_run_block_122(
                reps, k0_c, dl_c, k4_c, ep_c, V_c, M, min(M, n_threads),
                rpb_c, spr_c, 1, 1, ctypes.byref(par_st), sw_rng, wid, ws, None, None, satt, sacc,
            )
            lib.cdt_vpt_get_slot_stats(reps, M, p0, p4, p41, pr1)
            n4_avg += o4
        n4_avg /= n_sub
        accs_r = [float(sacc[j]) / max(1, int(satt[j])) for j in range(M - 1)]
        if rnd == 0:
            accs_first = accs_r
        accs_last = accs_r

        gain = 0.80 / (1.0 + 0.15 * rnd)
        k4_tgt = np.array([
            float(np.clip(k4_arr[k] + np.clip(gain * 2.0 * eps_arr[k] * (n4_avg[k] - N4), -0.015, 0.015), 0.30, 3.00))
            for k in range(M)
        ])
        k4_poly = np.polyfit(k0_arr, k4_tgt, 3)
        k4_arr = np.polyval(k4_poly, k0_arr)

        if 1 <= rnd <= n_eq_end and M >= 4:
            rejs = np.array([max(1.0 - a, 0.04) for a in accs_r], dtype=np.float64)
            cum = np.concatenate([[0.0], np.cumsum(rejs)])
            if float(cum[-1]) > 1e-6:
                s_tgt = np.interp(np.linspace(0.0, float(cum[-1]), M), cum, s_knots)
                s_new = 0.45 * s_knots + 0.55 * s_tgt
                s_new[0] = 0.0; s_new[-1] = 1.0
                min_gap = 0.25 / float(M - 1)
                for k in range(1, M - 1):
                    s_new[k] = float(np.clip(s_new[k], s_new[k - 1] + min_gap, 1.0 - (M - 1 - k) * min_gap))
                s_knots = s_new
                k0_arr = KAPPA0_CANON + s_knots * (kappa0_max - KAPPA0_CANON)
                k4_arr = np.polyval(k4_poly, k0_arr)

        for k in range(M):
            lib.cdt_set_params(reps[k], k0_arr[k], k4_arr[k], DELTA_CANON, eps_arr[k], N4, 0, 0.0, 20 * T, 190000)

    for i in range(M):
        lib.cdt_destroy(reps[i])

    return {
        "ladder_type": "fixed_N4_kappa0_equirejection",
        "M": M,
        "s_knots": s_knots,
        "V_arr": V_arr,
        "k0_arr": k0_arr,
        "dl_arr": dl_arr,
        "k4_arr": k4_arr,
        "eps_arr": eps_arr,
        "cal_acc_first": accs_first,
        "cal_acc_last": accs_last,
    }


def syed_theoretical_rates(accs: List[float]) -> Dict[str, float]:
    """Compute exact Syed et al. (2022) impedance I(r), tau_SEO, tau_DEO, tau_DEO*, and efficiency."""
    N = len(accs)
    if N < 1:
        return {"N": 0, "Lambda": 0.0, "impedance": 0.0, "tau_seo": 0.0, "tau_deo": 0.0, "tau_deo_opt": 0.0, "equi_eff": 1.0}
    rejs = [min(max(1.0 - float(a), 0.0), 0.999999) for a in accs]
    Lam = float(sum(rejs))
    I_r = float(sum(rk / (1.0 - rk) for rk in rejs))
    tau_seo = 1.0 / (2.0 * (N + I_r))
    tau_deo = 1.0 / (2.0 * (1.0 + I_r))
    tau_opt = (N - Lam) / (2.0 * (N + (N - 1.0) * Lam)) if Lam < N else 0.0
    return {
        "N": N,
        "Lambda": Lam,
        "impedance": I_r,
        "tau_seo": tau_seo,
        "tau_deo": tau_deo,
        "tau_deo_opt": tau_opt,
        "equi_eff": float(tau_deo / tau_opt) if tau_opt > 0 else 0.0,
    }


def run_locked_pt_ensemble(
    lib: ctypes.CDLL,
    cal: Dict[str, Any],
    T: int,
    N4: float,
    burn_blks: int,
    prod_blks: int,
    rpb: int,
    spr: int,
    swap_mode: int,
    cold_start: bool,
    n_threads: int,
    ledger: m119.PhiloxStreamLedger,
    tag: str,
) -> Dict[str, Any]:
    """Runs ONE 100% Fixed-Hamiltonian locked PT ladder (swap_mode=0 SEO or swap_mode=1 DEO)
    from Warm or Cold start, recording exact 3-state RT FSM, walker spans, slot profiles, and
    canonical EXP-LP-119 pooled-replica record."""
    t0 = time.time()
    V_arr = cal["V_arr"]; k0_arr = cal["k0_arr"]; dl_arr = cal["dl_arr"]
    k4_arr = cal["k4_arr"]; eps_arr = cal["eps_arr"]
    M = len(V_arr)

    k0_c = (ctypes.c_double * M)(*k0_arr)
    dl_c = (ctypes.c_double * M)(*dl_arr)
    k4_c = (ctypes.c_double * M)(*k4_arr)
    ep_c = (ctypes.c_double * M)(*eps_arr)
    V_c = (ctypes.c_double * M)(*V_arr)
    seeds = [ledger.derive(f"{tag}_slot", i) for i in range(M)]
    reps = (ctypes.c_void_p * M)()
    lib.cdt_vpt_parallel_grow_gen(
        reps, M, min(M, n_threads), T, k0_c, dl_c, k4_c, ep_c, V_c,
        (ctypes.c_uint64 * M)(*seeds), (ctypes.c_int * M)(*([1 if cold_start else 0] * M)),
        TELE_PERMILLE, 20 * T, 190000,
    )
    o0 = np.zeros(M); o4 = np.zeros(M); o41 = np.zeros(M); or1 = np.zeros(M)
    p0 = o0.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    p4 = o4.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    p41 = o41.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    pr1 = or1.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    sw_s = ledger.derive(f"{tag}_swap", 0)
    sw_rng = (ctypes.c_uint64 * 2)(sw_s, (sw_s ^ 0x9E3779B97F4A7C15) | 1)
    wid = (ctypes.c_int * M)(*range(M))
    ws = (ctypes.c_int * M)(*[1 if i == 0 else 0 for i in range(M)])
    wmin = (ctypes.c_int * M)(*range(M))
    wmax = (ctypes.c_int * M)(*range(M))
    satt = (ctypes.c_int64 * max(1, M - 1))(*([0] * max(1, M - 1)))
    sacc = (ctypes.c_int64 * max(1, M - 1))(*([0] * max(1, M - 1)))
    par_st = ctypes.c_int(0)

    for _ in range(burn_blks):
        lib.cdt_genpt_run_block_122(
            reps, k0_c, dl_c, k4_c, ep_c, V_c, M, min(M, n_threads),
            rpb, spr, 1, swap_mode, ctypes.byref(par_st), sw_rng, wid, ws, None, None, satt, sacc,
        )

    for i in range(M):
        wid[i] = i; ws[i] = 1 if i == 0 else 0; wmin[i] = i; wmax[i] = i
    for j in range(M - 1):
        satt[j] = 0; sacc[j] = 0

    st = np.zeros(18, dtype=np.float64); sv3 = np.zeros(T, dtype=np.int32)
    stp = st.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    svp = sv3.ctypes.data_as(ctypes.POINTER(ctypes.c_int))

    rt_total = 0
    profs, r1_tr, r32_tr, n0n4_tr, n4_tr, n41_tr, n32_tr, n0_tr, prt_tr, omax_tr, vmax_tr = (
        [], [], [], [], [], [], [], [], [], [], []
    )
    sn4_acc = np.zeros(M); sr1_acc = np.zeros(M); sn0_acc = np.zeros(M)
    for _ in range(prod_blks):
        rt_total += int(lib.cdt_genpt_run_block_122(
            reps, k0_c, dl_c, k4_c, ep_c, V_c, M, min(M, n_threads),
            rpb, spr, 1, swap_mode, ctypes.byref(par_st), sw_rng, wid, ws, wmin, wmax, satt, sacc,
        ))
        lib.cdt_get_stats(reps[0], stp, svp, None, None)
        profs.append(sv3.copy())
        r1_tr.append(float(lib.cdt_get_r1_exact(reps[0])) / max(0.5 * float(st[4]), 1.0))
        r32_tr.append(float(st[5]) / max(float(st[4]), 1.0))
        n0n4_tr.append(float(st[0]) / max(float(st[6]), 1.0))
        n4_tr.append(float(st[6])); n41_tr.append(float(st[4])); n32_tr.append(float(st[5])); n0_tr.append(float(st[0]))
        omax_tr.append(float(st[12])); vmax_tr.append(float(st[9]))
        prt_tr.append(m119._compute_pr_t(sv3))
        lib.cdt_vpt_get_slot_stats(reps, M, p0, p4, p41, pr1)
        sn4_acc += o4; sr1_acc += or1; sn0_acc += o0

    sn4_acc /= prod_blks; sr1_acc /= prod_blks; sn0_acc /= prod_blks
    mod50_fail = 0; max_r1_sync = 0.0
    tele_att_sum = 0; tele_acc_sum = 0
    ta_c, tc_c = ctypes.c_int64(), ctypes.c_int64()
    for i in range(M):
        if lib.cdt_verify_mod50(reps[i]) != 0:
            mod50_fail += 1
        max_r1_sync = max(max_r1_sync, float(lib.cdt_r1_sync_err(reps[i])))
        lib.cdt_get_tele_stats(reps[i], ctypes.byref(ta_c), ctypes.byref(tc_c))
        tele_att_sum += int(ta_c.value); tele_acc_sum += int(tc_c.value)
        lib.cdt_destroy(reps[i])

    al = m078.com_align_profiles(np.array(profs, dtype=np.int32))
    vbar = np.mean(al, axis=0)
    c3 = m078.fit_cos3_profile(vbar, N4)
    T_blob = len(m078.find_connected_blob(vbar, v3_thresh=V3_BLOB_THRESH))

    accs = [float(sacc[j]) / max(1, int(satt[j])) for j in range(M - 1)]
    syed = syed_theoretical_rates(accs)
    sigs = [1.0 / math.sqrt(2.0 * float(eps_arr[k])) for k in range(M)]
    offs = [float((sn4_acc[k] - float(V_arr[k])) / sigs[k]) for k in range(M)]
    spans = [int(wmax[w] - wmin[w]) for w in range(M)]
    half = max(1, prod_blks // 2)
    r1_half_drift = abs(float(np.mean(r1_tr[half:])) - float(np.mean(r1_tr[:half])))
    prod_sweeps = int(prod_blks * rpb)
    total_local_moves_all_slots = int(M * (burn_blks + prod_blks) * rpb * spr)
    prod_local_moves_all_slots = int(M * prod_blks * rpb * spr)

    rep_119 = {
        "T": T, "kappa0": float(k0_arr[0]), "delta": float(dl_arr[0]),
        "target_N4": N4, "K4_crit": float(k4_arr[0]),
        "mu_vol": float(2.0 * float(eps_arr[0]) * (float(np.mean(n4_tr)) - N4)),
        "K4_top": float(k4_arr[0]), "K4_bot": float(k4_arr[-1]),
        "sampling_regime": "fixed_hamiltonian_ballistic_deo_kappa0_pt" if swap_mode == 1 else "fixed_hamiltonian_seo_pt",
        "mod50_ok": (mod50_fail == 0),
        "profs": [p.tolist() for p in profs],
        "omax_s": omax_tr, "r32_s": r32_tr, "n0n4_s": n0n4_tr,
        "prt_s": prt_tr, "vmax_s": vmax_tr,
        "n4_s": n4_tr, "n41_s": n41_tr, "n32_s": n32_tr, "n0_s": n0_tr,
        "dH_geo": 4.0, "elapsed_s": float(time.time() - t0),
        "round_trips": int(rt_total), "max_walker_span": int(max(spans)), "M": M,
        "min_swap_acc": float(min(accs)), "med_swap_acc": float(np.median(accs)),
        "R1_prod_mean": float(np.mean(r1_tr)),
        "R1_q4": float(np.mean(r1_tr[max(0, 3 * prod_blks // 4):])),
        "r32_mean": float(np.mean(r32_tr)), "N0_N4_mean": float(np.mean(n0n4_tr)),
        "cold": bool(cold_start),
        "slot_mean_N4": [float(x) for x in sn4_acc],
        "V_arr": [float(x) for x in V_arr], "eps_arr": [float(x) for x in eps_arr],
        "slot_N4_mean": [float(x) for x in sn4_acc],
        "V_schedule": [float(x) for x in V_arr], "sig_schedule": [float(x) for x in sigs],
    }

    loo_tb = []
    if prod_blks >= 4:
        n_g = min(10, prod_blks)
        edges = np.linspace(0, prod_blks, n_g + 1, dtype=int)
        for g in range(n_g):
            msk = np.ones(prod_blks, dtype=bool); msk[edges[g]:edges[g + 1]] = False
            loo_tb.append(len(m078.find_connected_blob(np.mean(al[msk], axis=0), v3_thresh=V3_BLOB_THRESH)))
    else:
        loo_tb = [T_blob]

    return {
        "init": "cold" if cold_start else "warm",
        "swap_mode": "DEO" if swap_mode == 1 else "SEO",
        "N4": N4, "T": T, "M": M,
        "prod_sweeps": prod_sweeps,
        "prod_moves_per_slot": int(prod_blks * rpb * spr),
        "prod_local_moves_all_slots": prod_local_moves_all_slots,
        "total_local_moves_all_slots": total_local_moves_all_slots,
        "R1_mean": float(np.mean(r1_tr)),
        "R1_se": float(np.std(r1_tr, ddof=1) / math.sqrt(len(r1_tr))) if len(r1_tr) > 1 else 0.0,
        "R1_half_drift": r1_half_drift,
        "r32_mean": float(np.mean(r32_tr)),
        "N0_over_N4_mean": float(np.mean(n0n4_tr)),
        "N4_slot0_mean": float(np.mean(n4_tr)),
        "PR_t_mean": float(np.mean(prt_tr)),
        "cos3_R2": float(c3["R2"]), "w": float(c3["w"]),
        "v_stalk_over_A": float(c3["v_stalk"] / max(float(c3["A"]), 1.0)),
        "T_blob": int(T_blob), "T_blob_frac": float(T_blob) / T,
        "loo_T_blob_min": int(min(loo_tb)), "loo_T_blob_max": int(max(loo_tb)),
        "RT": int(rt_total),
        "RT_per_1k_sweeps": float(1000.0 * rt_total / max(1, prod_sweeps)),
        "syed_theory": syed,
        "max_span": int(max(spans)), "max_span_frac": float(max(spans)) / max(1, M - 1),
        "min_acc": float(min(accs)), "mean_acc": float(np.mean(accs)), "accs": accs,
        "max_window_offset_sigma": float(max(abs(x) for x in offs)), "offs_sigma": offs,
        "slot_R1": [float(x) for x in sr1_acc],
        "slot_N0_over_N4": [float(sn0_acc[k] / max(sn4_acc[k], 1.0)) for k in range(M)],
        "top_slot_R1": float(sr1_acc[-1]),
        "aligned_profile_mean": [float(x) for x in vbar],
        "tele_att": tele_att_sum, "tele_acc": tele_acc_sum,
        "mod50_fail": mod50_fail, "max_r1_sync_err": max_r1_sync,
        "elapsed_sec": float(time.time() - t0),
        "_rep119": rep_119,
    }


def run_part2_equal_compute_bakeoff(
    lib: ctypes.CDLL, cfg: Dict[str, Any], n_threads: int,
    ledger: m119.PhiloxStreamLedger, dev_mode: bool,
) -> Dict[str, Any]:
    """Part 2: Directive #0 Equal-Compute 3-Way Algorithmic Bake-Off:
      1. SEO_Vonly (single random-parity sweep volume-only baseline control, M_v slots)
      2. SEO_k0PT  (single random-parity sweep on fixed-N_4 equi-rejected kappa_0 bridge, M_k slots)
      3. DEO_k0PT  (non-reversible ballistic DEO on the EXACT same locked kappa_0 bridge, M_k slots)
    All 3 arms spend the EXACT same total local MC moves (M * (burn + prod) * rpb * spr)."""
    N4 = float(cfg["N4"]); T = int(cfg["T"]); V_min = float(cfg["V_min"]); max_sig = float(cfg["max_sig"])
    M_v = int(cfg["M_v"]); M_k = int(cfg["M_k"])
    burn_blks = int(cfg["burn_blks"]); prod_blks = int(cfg["prod_blks"])
    rpb_v = int(cfg["rpb_v"]); rpb_k = int(cfg["rpb_k"]); spr = int(cfg["spr"])
    assert M_v * rpb_v == M_k * rpb_k, "Bake-off move budgets must match identically!"

    cal_vonly = calibrate_vonly_smooth_poly(
        lib, T, N4, V_min, M_v, max_sig, n_threads, ledger, "bo_vonly", dev_mode
    )
    cal_k0pt = calibrate_fixed_n4_kappa0_equirejection(
        lib, T, N4, M_k, float(cfg["kappa0_max"]), n_threads, ledger, "bo_k0pt", dev_mode
    )

    arms_out: Dict[str, Any] = {}
    for arm_name, cal_arm, smode, rpb_arm in [
        ("SEO_Vonly", cal_vonly, 0, rpb_v),
        ("SEO_k0PT",  cal_k0pt,  0, rpb_k),
        ("DEO_k0PT",  cal_k0pt,  1, rpb_k),
    ]:
        rw = run_locked_pt_ensemble(
            lib, cal_arm, T, N4, burn_blks, prod_blks, rpb_arm, spr, smode, False, n_threads, ledger, f"p2_{arm_name}_w"
        )
        rc = run_locked_pt_ensemble(
            lib, cal_arm, T, N4, burn_blks, prod_blks, rpb_arm, spr, smode, True, n_threads, ledger, f"p2_{arm_name}_c"
        )
        del rw["_rep119"]; del rc["_rep119"]
        r1_gap = abs(rw["R1_mean"] - rc["R1_mean"])
        arms_out[arm_name] = {
            "ladder_type": cal_arm["ladder_type"],
            "M": cal_arm["M"], "rpb": rpb_arm, "spr": spr,
            "burn_blks": burn_blks, "prod_blks": prod_blks,
            "total_local_moves_per_start": rw["total_local_moves_all_slots"],
            "V_schedule": [float(x) for x in cal_arm["V_arr"]],
            "kappa0_schedule": [float(x) for x in cal_arm["k0_arr"]],
            "K4_locked": [float(x) for x in cal_arm["k4_arr"]],
            "warm": rw, "cold": rc,
            "RT_total": int(rw["RT"] + rc["RT"]),
            "rt_min": int(min(rw["RT"], rc["RT"])),
            "R1_wc_gap": r1_gap,
            "max_R1_half_drift": float(max(rw["R1_half_drift"], rc["R1_half_drift"])),
            "min_acc": float(min(rw["min_acc"], rc["min_acc"])),
            "mean_acc": float(0.5 * (rw["mean_acc"] + rc["mean_acc"])),
            "max_window_offset_sigma": float(max(rw["max_window_offset_sigma"], rc["max_window_offset_sigma"])),
            "top_slot_R1_mean": float(0.5 * (rw["top_slot_R1"] + rc["top_slot_R1"])),
            "equi_eff_mean": float(0.5 * (rw["syed_theory"]["equi_eff"] + rc["syed_theory"]["equi_eff"])),
            "mod50_fail": int(rw["mod50_fail"] + rc["mod50_fail"]),
        }
        print(
            f"  [Bakeoff {arm_name:9s}] moves={rw['total_local_moves_all_slots']:,} "
            f"RT={rw['RT']}/{rc['RT']} (tot={rw['RT']+rc['RT']}) gap={r1_gap:.4f} "
            f"drift={max(rw['R1_half_drift'], rc['R1_half_drift']):.4f} "
            f"minAcc={min(rw['min_acc'], rc['min_acc']):.2f} meanAcc={arms_out[arm_name]['mean_acc']:.2f} "
            f"eqEff={arms_out[arm_name]['equi_eff_mean']:.3f} ({rw['elapsed_sec']+rc['elapsed_sec']:.1f}s)",
            flush=True,
        )

    mv_set = {arms_out[a]["total_local_moves_per_start"] for a in ("SEO_Vonly", "SEO_k0PT", "DEO_k0PT")}
    rt_v = arms_out["SEO_Vonly"]["RT_total"]
    rt_sk = arms_out["SEO_k0PT"]["RT_total"]
    rt_dk = arms_out["DEO_k0PT"]["RT_total"]
    summary = {
        "exact_equal_compute_all_3_arms": bool(len(mv_set) == 1),
        "total_local_moves_per_start": int(next(iter(mv_set))),
        "RT_total_SEO_Vonly": rt_v,
        "RT_total_SEO_k0PT": rt_sk,
        "RT_total_DEO_k0PT": rt_dk,
        "k0PT_beats_Vonly_RT": bool(rt_dk > rt_v and rt_sk >= rt_v),
        "DEO_beats_SEO_on_k0PT_RT": bool(rt_dk > rt_sk),
        "DEO_k0PT_beats_all_controls_RT": bool(rt_dk > rt_v and rt_dk > rt_sk),
        "DEO_over_SEO_k0PT_ratio": float(rt_dk / max(rt_sk, 1)),
        "equi_eff_DEO_k0PT": arms_out["DEO_k0PT"]["equi_eff_mean"],
        "R1_wc_gap_SEO_Vonly": arms_out["SEO_Vonly"]["R1_wc_gap"],
        "R1_wc_gap_SEO_k0PT": arms_out["SEO_k0PT"]["R1_wc_gap"],
        "R1_wc_gap_DEO_k0PT": arms_out["DEO_k0PT"]["R1_wc_gap"],
        "mod50_fail": int(sum(arms_out[a]["mod50_fail"] for a in arms_out)),
    }
    return {"config": cfg, "arms": arms_out, "summary": summary}


def run_part3_settled_living_3arm(
    lib: ctypes.CDLL, n_threads: int, ledger: m119.PhiloxStreamLedger, dev_mode: bool,
) -> Dict[str, Any]:
    """Part 3: Settled Living CliffordCLR (dK/dt != 0) 3-Arm Causal Test on non-wrapping 6.5k (T=38).
    Strict 1:1 parity (4/4/4 chains: 2 PhaseA + 2 PhaseB per arm), strict inter-slice T_strict(28+82)
    at TELE_PERMILLE=20 active symmetrically across ALL 12 chains, 3x deeper relaxation (48 adapt +
    48 prod epochs x 250k = 24M moves/chain) with 2-point epoch averaging of c_sl/c_tl closing
    Paper 07F M2's residual two-start kappa0 gap and tail half-drift."""
    t0 = time.time()
    T = 38; target_N4 = 6500.0
    eps_vol = m119.LIVING_EPS_COEFF / target_N4
    min_N4, max_N4 = 20 * T, 190000
    ad_ep = 8 if dev_mode else 48
    ad_st = 60000 if dev_mode else 250000
    pr_ep = 10 if dev_mode else 48
    pr_st = 60000 if dev_mode else 250000
    rpi = 1 if dev_mode else 2

    specs: List[Dict[str, Any]] = []
    for arm in ("living_coupled", "uncoupled_c1", "frozen_null"):
        for ic in m119.EXTREME_INITS:
            for r in range(rpi):
                specs.append({
                    "arm": arm, "init_cfg": ic, "rep": r,
                    "seed": ledger.derive(f"p3_liv_{arm}_{ic['init_id']}", r),
                })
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
        reps, C, min(C, n_threads), T,
        (ctypes.c_double * C)(*k0_arr), (ctypes.c_double * C)(*dl_arr),
        (ctypes.c_double * C)(*k4_arr), (ctypes.c_double * C)(*ep_arr), (ctypes.c_double * C)(*V_arr),
        (ctypes.c_uint64 * C)(*sd_arr), (ctypes.c_int * C)(*cs_arr),
        TELE_PERMILLE, min_N4, max_N4,
    )

    st_buf = np.zeros(18, dtype=np.float64); sv3_buf = np.zeros(T, dtype=np.int32); cen_buf = np.zeros(26, dtype=np.float64)
    st_p = st_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    sv3_p = sv3_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
    cen_p = cen_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))

    K_SL = [m078.cdt_to_couplings(k0_arr[i], dl_arr[i])[0] for i in range(C)]
    K_TL = [m078.cdt_to_couplings(k0_arr[i], dl_arr[i])[1] for i in range(C)]
    k0_cur = list(k0_arr); dl_cur = list(dl_arr); k4_cur = list(k4_arr)
    hit_clamp = [False] * C
    k0_tr = [[k0_cur[i]] for i in range(C)]; dl_tr = [[dl_cur[i]] for i in range(C)]
    ksl_tr = [[K_SL[i]] for i in range(C)]
    init_diags: List[Dict[str, Any]] = []

    for i in range(C):
        lib.cdt_get_stats(reps[i], st_p, sv3_p, None, None)
        lib.cdt_get_living_census(reps[i], cen_p)
        r32_i = float(st_buf[5] / max(st_buf[4], 1.0))
        om_i = float(st_buf[12]); n0n4_i = float(st_buf[0] / max(st_buf[6], 1.0)); vmax_i = float(st_buf[9])
        c3_i = m078.fit_cos3_profile(sv3_buf.astype(np.float64), float(st_buf[6]))
        ph_i = m078.classify_cdt_phase(float(c3_i["R2"]), om_i, r32_i, n0n4_i, vmax_i)
        init_diags.append({
            "r32_init": r32_i, "Omax_init": om_i,
            "R1_init": float(lib.cdt_get_r1_exact(reps[i])) / max(float(st_buf[4]) / 2.0, 1.0),
            "N0_N4_init": n0n4_i, "vmax_frac_init": vmax_i, "cos3_R2_init": float(c3_i["R2"]),
            "post_growth_phase": ph_i,
            "c_sl_init": float(cen_buf[20]), "c_tl_init": float(cen_buf[23]),
        })

    def _step_2pt_and_update(
        step_tot: int, eta_val: float, k4_gain: float,
        record_prod: Optional[List[Dict[str, List[Any]]]] = None,
    ) -> None:
        h1 = step_tot // 2
        h2 = step_tot - h1
        lib.cdt_pool_step_independent(reps, C, min(C, n_threads), h1)
        csl_mid = [0.0] * C; ctl_mid = [0.0] * C; n4_mid = [0.0] * C
        for i in range(C):
            lib.cdt_get_stats(reps[i], st_p, sv3_p, None, None)
            lib.cdt_get_living_census(reps[i], cen_p)
            csl_mid[i] = float(cen_buf[20]); ctl_mid[i] = float(cen_buf[23]); n4_mid[i] = float(st_buf[6])

        lib.cdt_pool_step_independent(reps, C, min(C, n_threads), h2)
        for i in range(C):
            lib.cdt_get_stats(reps[i], st_p, sv3_p, None, None)
            lib.cdt_get_living_census(reps[i], cen_p)
            csl_avg = 0.5 * (csl_mid[i] + float(cen_buf[20]))
            ctl_avg = 0.5 * (ctl_mid[i] + float(cen_buf[23]))
            m_n4 = 0.5 * (n4_mid[i] + float(st_buf[6]))

            if record_prod is not None:
                pd = record_prod[i]
                pd["profs"].append(sv3_buf.copy())
                pd["k0"].append(k0_cur[i]); pd["dl"].append(dl_cur[i])
                pd["KSL"].append(K_SL[i]); pd["KTL"].append(K_TL[i]); pd["K4"].append(k4_cur[i])
                pd["csl"].append(csl_avg); pd["ctl"].append(ctl_avg)
                pd["r1"].append(float(lib.cdt_get_r1_exact(reps[i])) / max(float(st_buf[4]) / 2.0, 1.0))
                pd["r32"].append(float(st_buf[5]) / max(float(st_buf[4]), 1.0))
                pd["omax"].append(float(st_buf[12]))
                pd["n0n4"].append(float(st_buf[0]) / max(float(st_buf[6]), 1.0))
                pd["vmax"].append(float(st_buf[9]))
                pd["n4"].append(float(st_buf[6]))

            mu_cur = 2.0 * eps_vol * (m_n4 - target_N4)
            k4_cur[i] += max(-0.14, min(0.14, k4_gain * mu_cur))
            arm = specs[i]["arm"]
            if arm != "frozen_null":
                csl_u = csl_avg if arm == "living_coupled" else 1.0
                ctl_u = ctl_avg if arm == "living_coupled" else 1.0
                ksl_n = m078.clr_ode_substep(K_SL[i], 5.0, csl_u, eta_step=eta_val, n_sub=16, K_min=0.02)
                ktl_n = m078.clr_ode_substep(K_TL[i], 7.0, ctl_u, eta_step=eta_val, n_sub=16, K_min=0.02)
                k0_r, dl_r = m078.couplings_to_cdt(ksl_n, ktl_n)
                if k0_r < -4.0 or k0_r > 9.0 or dl_r < -1.5 or dl_r > 2.5:
                    hit_clamp[i] = True
                k0_n = max(-4.0, min(9.0, k0_r)); dl_n = max(-1.5, min(2.5, dl_r))
                dk0_s, ddl_s = k0_n - k0_cur[i], dl_n - dl_cur[i]
                dK4_c = ((dk0_s + 6.0 * ddl_s) * float(st_buf[0]) - ddl_s * float(st_buf[4])) / max(float(st_buf[6]), 1.0)
                k4_cur[i] += max(-0.18, min(0.18, dK4_c))
                K_SL[i], K_TL[i] = ksl_n, ktl_n
                k0_cur[i], dl_cur[i] = k0_n, dl_n
            k0_tr[i].append(k0_cur[i]); dl_tr[i].append(dl_cur[i]); ksl_tr[i].append(K_SL[i])
            lib.cdt_set_params(reps[i], k0_cur[i], k4_cur[i], dl_cur[i], eps_vol, target_N4, 0, 0.0, min_N4, max_N4)

    for _ in range(ad_ep):
        _step_2pt_and_update(ad_st, eta_val=1.60, k4_gain=0.50, record_prod=None)

    prod_data = [
        {k: [] for k in ("profs", "k0", "dl", "KSL", "KTL", "K4", "csl", "ctl", "r1", "r32", "omax", "n0n4", "vmax", "n4")}
        for _ in range(C)
    ]
    for _ in range(pr_ep):
        _step_2pt_and_update(pr_st, eta_val=0.65, k4_gain=0.25, record_prod=prod_data)

    cut = pr_ep // 3
    grouped: Dict[str, List[Dict[str, Any]]] = {"living_coupled": [], "uncoupled_c1": [], "frozen_null": []}
    for i in range(C):
        ok50 = (int(lib.cdt_verify_mod50(reps[i])) == 0)
        ta_c, tc_c = ctypes.c_int64(), ctypes.c_int64()
        lib.cdt_get_tele_stats(reps[i], ctypes.byref(ta_c), ctypes.byref(tc_c))
        lib.cdt_destroy(reps[i])
        pd = prod_data[i]
        profs_t = pd["profs"][cut:]
        al = m078.com_align_profiles(np.array(profs_t, dtype=np.int32))
        n4_m = float(np.mean(pd["n4"][cut:]))
        c3 = m078.fit_cos3_profile(np.mean(al, axis=0), n4_m)
        tail_ph = m078.classify_cdt_phase(
            float(c3["R2"]), float(np.mean(pd["omax"][cut:])), float(np.mean(pd["r32"][cut:])),
            float(np.mean(pd["n0n4"][cut:])), float(np.mean(pd["vmax"][cut:])),
        )
        k0_t = pd["k0"][cut:]; ksl_t = pd["KSL"][cut:]; r1_t = pd["r1"][cut:]
        ht = max(1, len(k0_t) // 2)
        arm = specs[i]["arm"]
        rec = {
            "arm": arm, "init_id": specs[i]["init_cfg"]["init_id"], "rep": int(specs[i]["rep"]),
            "T": T, "target_N4": target_N4,
            "kappa0_init": k0_arr[i], "delta_init": dl_arr[i], "init_diagnostics": init_diags[i],
            "tail_phase": tail_ph,
            "kappa0_tail_mean": float(np.mean(k0_t)), "kappa0_tail_sd": float(np.std(k0_t)),
            "kappa0_tail_half_drift": float(np.mean(k0_t[ht:]) - np.mean(k0_t[:ht])),
            "delta_tail_mean": float(np.mean(pd["dl"][cut:])), "delta_tail_sd": float(np.std(pd["dl"][cut:])),
            "K_SL_tail_mean": float(np.mean(ksl_t)),
            "K_SL_tail_half_drift": float(np.mean(ksl_t[ht:]) - np.mean(ksl_t[:ht])),
            "K_TL_tail_mean": float(np.mean(pd["KTL"][cut:])),
            "c_sl_tail_mean": float(np.mean(pd["csl"][cut:])), "c_tl_tail_mean": float(np.mean(pd["ctl"][cut:])),
            "R1_tail_mean": float(np.mean(r1_t)),
            "R1_tail_half_drift": float(np.mean(r1_t[ht:]) - np.mean(r1_t[:ht])),
            "cos3_R2_tail": float(c3["R2"]),
            "total_moves_after_growth": int(ad_ep * ad_st + pr_ep * pr_st),
            "tele_att": int(ta_c.value), "tele_acc": int(tc_c.value),
            "mod50_ok": ok50, "hit_clamp": bool(hit_clamp[i]),
            "k0_trace_sub": [round(float(x), 4) for x in k0_tr[i][::max(1, len(k0_tr[i]) // 24)]],
            "K_SL_trace_sub": [round(float(x), 4) for x in ksl_tr[i][::max(1, len(ksl_tr[i]) // 24)]],
        }
        grouped[arm].append(rec)

    liv = grouped["living_coupled"]; unc = grouped["uncoupled_c1"]; frz = grouped["frozen_null"]
    ksl_liv = [r["K_SL_tail_mean"] for r in liv]; ksl_unc = [r["K_SL_tail_mean"] for r in unc]
    ktl_liv = [r["K_TL_tail_mean"] for r in liv]; ktl_unc = [r["K_TL_tail_mean"] for r in unc]
    k0_liv_a = [r["kappa0_tail_mean"] for r in liv if "PhaseA" in r["init_id"]]
    k0_liv_b = [r["kappa0_tail_mean"] for r in liv if "PhaseB" in r["init_id"]]
    ksl_liv_a = [r["K_SL_tail_mean"] for r in liv if "PhaseA" in r["init_id"]]
    ksl_liv_b = [r["K_SL_tail_mean"] for r in liv if "PhaseB" in r["init_id"]]
    r1_liv_a = [r["R1_tail_mean"] for r in liv if "PhaseA" in r["init_id"]]
    r1_liv_b = [r["R1_tail_mean"] for r in liv if "PhaseB" in r["init_id"]]
    k0_frz_drift = [abs(r["kappa0_tail_mean"] - r["kappa0_init"]) for r in frz]
    mod50_fail = sum(0 if r["mod50_ok"] else 1 for a in grouped for r in grouped[a])

    ksl_liv_gap = abs(float(np.mean(ksl_liv_a)) - float(np.mean(ksl_liv_b)))
    ksl_margin = float(min(ksl_unc)) - float(max(ksl_liv))
    k0_wc_gap = abs(float(np.mean(k0_liv_a)) - float(np.mean(k0_liv_b)))
    max_k0_drift = float(max(abs(r["kappa0_tail_half_drift"]) for r in liv))
    max_ksl_drift = float(max(abs(r["K_SL_tail_half_drift"]) for r in liv))
    r1_liv_gap = abs(float(np.mean(r1_liv_a)) - float(np.mean(r1_liv_b)))

    summary = {
        "n_chains_living": len(liv), "n_chains_uncoupled": len(unc), "n_chains_frozen": len(frz),
        "strict_1to1_parity": bool(len(liv) == len(unc) == len(frz)),
        "moves_per_chain": int(ad_ep * ad_st + pr_ep * pr_st),
        "aggregate_moves_per_arm": int(len(liv) * (ad_ep * ad_st + pr_ep * pr_st)),
        "tele_permille_all_arms": TELE_PERMILLE,
        "K_SL_living_mean": float(np.mean(ksl_liv)), "K_SL_living_max": float(max(ksl_liv)),
        "K_SL_uncoupled_mean": float(np.mean(ksl_unc)), "K_SL_uncoupled_min": float(min(ksl_unc)),
        "delta_K_SL_unc_minus_liv": float(np.mean(ksl_unc)) - float(np.mean(ksl_liv)),
        "K_SL_living_wc_gap": ksl_liv_gap,
        "K_SL_separation_margin": ksl_margin,
        "living_settled_separated_mod122_part3a": bool(ksl_margin > ksl_liv_gap and ksl_margin > 0.0),
        "K_TL_living_mean": float(np.mean(ktl_liv)), "K_TL_uncoupled_mean": float(np.mean(ktl_unc)),
        "delta_K_TL_unc_minus_liv": float(np.mean(ktl_unc)) - float(np.mean(ktl_liv)),
        "kappa0_living_mean": float(np.mean([r["kappa0_tail_mean"] for r in liv])),
        "kappa0_living_PhaseA_mean": float(np.mean(k0_liv_a)),
        "kappa0_living_PhaseB_mean": float(np.mean(k0_liv_b)),
        "kappa0_living_wc_gap": k0_wc_gap,
        "kappa0_uncoupled_mean": float(np.mean([r["kappa0_tail_mean"] for r in unc])),
        "max_living_tail_half_drift": max_k0_drift,
        "max_living_K_SL_tail_half_drift": max_ksl_drift,
        "R1_living_PhaseA_mean": float(np.mean(r1_liv_a)),
        "R1_living_PhaseB_mean": float(np.mean(r1_liv_b)),
        "R1_living_wc_gap": r1_liv_gap,
        "max_frozen_null_drift": float(max(k0_frz_drift)),
        "min_c_sl_living": float(min(r["c_sl_tail_mean"] for r in liv)),
        "max_c_sl_living": float(max(r["c_sl_tail_mean"] for r in liv)),
        "post_growth_phases_per_replicate": {
            arm: [{"init_id": r["init_id"], "rep": r["rep"], "post_growth_phase": r["init_diagnostics"]["post_growth_phase"]} for r in grouped[arm]]
            for arm in ("living_coupled", "uncoupled_c1", "frozen_null")
        },
        "tail_phases_per_replicate": {
            arm: [{"init_id": r["init_id"], "rep": r["rep"], "tail_phase": r["tail_phase"]} for r in grouped[arm]]
            for arm in ("living_coupled", "uncoupled_c1", "frozen_null")
        },
        "mod50_fail": int(mod50_fail),
        "elapsed_sec": float(time.time() - t0),
    }
    return {
        "tier_cfg": {"tier": "T1_6p5k_T38_settled", "N4": target_N4, "T": T, "ad_ep": ad_ep, "ad_st": ad_st, "pr_ep": pr_ep, "pr_st": pr_st, "rpi": rpi},
        "arms": grouped,
        "summary": summary,
    }


def adjudicate(data: Dict[str, Any]) -> Dict[str, Any]:
    g0 = data["part_g0_mpmath"]
    st = data["part1_self_tests"]
    bo = data["part2_bakeoff"]["summary"]
    p3s = data["part3_living_3arm"]["summary"]
    vols = data["part4_volumes"]

    n_nonwrap = 0; n_closed = 0; n_rt_ge2 = 0; n_drift_ok = 0; n_qualified = 0
    max_off_all = 0.0; min_acc_all = 1.0; min_eq_eff = 1.0
    tot_m50 = int(st["ST1_mod50_fail"] + st["ST2_mod50_fail"] + st["ST3_mod50_fail"] + bo["mod50_fail"] + p3s["mod50_fail"])
    tot_rt_all = 0
    for v in vols:
        max_off_all = max(max_off_all, v["warm"]["max_window_offset_sigma"], v["cold"]["max_window_offset_sigma"])
        min_acc_all = min(min_acc_all, v["warm"]["min_acc"], v["cold"]["min_acc"])
        min_eq_eff = min(min_eq_eff, v["warm"]["syed_theory"]["equi_eff"], v["cold"]["syed_theory"]["equi_eff"])
        tot_m50 += int(v["warm"]["mod50_fail"] + v["cold"]["mod50_fail"])
        tot_rt_all += int(v["warm"]["RT"] + v["cold"]["RT"])
        if v["non_wrapping_ok"]: n_nonwrap += 1
        if v["two_start_closed_ok"]: n_closed += 1
        if v["multi_rt_ok"]: n_rt_ge2 += 1
        if v["drift_settled_ok"]: n_drift_ok += 1
        if v["continuum_point_qualified_122"]: n_qualified += 1

    uv_all = m120a.fit_weighted_uv_power_law(vols, "a_lPl_2d", "a_lPl_2d_se")
    uv_all_deb = m120a.fit_weighted_uv_power_law(vols, "a_lPl_2d_debiased", "a_lPl_2d_debiased_se")
    uv_all_B = m120a.fit_weighted_uv_power_law(vols, "a_lPl_2d_B", "a_lPl_2d_B_se")
    qual_vols = [v for v in vols if v["continuum_point_qualified_122"]]
    uv_qual = m120a.fit_weighted_uv_power_law(qual_vols, "a_lPl_2d", "a_lPl_2d_se")
    uv_qual_deb = m120a.fit_weighted_uv_power_law(qual_vols, "a_lPl_2d_debiased", "a_lPl_2d_debiased_se")
    uv_qual_B = m120a.fit_weighted_uv_power_law(qual_vols, "a_lPl_2d_B", "a_lPl_2d_B_se")

    gates = {
        "G0_mpmath_55dps_mod122": bool(g0["passed"]),
        "G1_virgin_philox_disjoint": bool(data["seed_audit"]["unique_keys"] == data["seed_audit"]["total_allocs"]),
        "G2_strict_teleport_joint_swap_db_deo_fsm_mod50": bool(st["passed"] and tot_m50 == 0),
        "H1_equal_compute_deo_k0pt_beats_seo_controls": bool(
            bo["exact_equal_compute_all_3_arms"]
            and bo["DEO_k0PT_beats_all_controls_RT"]
            and bo["equi_eff_DEO_k0PT"] >= 0.90
            and bo["mod50_fail"] == 0
        ),
        "H2_settled_living_clifford_clr_3arm_closes_m2": bool(
            p3s["strict_1to1_parity"]
            and p3s["delta_K_SL_unc_minus_liv"] > 0.08
            and p3s["living_settled_separated_mod122_part3a"]
            and p3s["kappa0_living_wc_gap"] <= 0.08
            and p3s["max_living_tail_half_drift"] <= 0.06
            and p3s["max_frozen_null_drift"] < 1e-12
            and p3s["mod50_fail"] == 0
        ),
        "H3_ballistic_nonwrapping_centered_multi_rt_ladder": bool(
            n_nonwrap == len(vols)
            and max_off_all < 1.50
            and min_acc_all >= 0.25
            and min_eq_eff >= 0.90
            and n_rt_ge2 >= 3
        ),
        "H4_strict_4gate_qualified_uv_continuum_fit": bool(
            n_qualified >= 3 and uv_qual["n_pts"] >= 3
        ),
    }

    return {
        "n_volumes": len(vols),
        "n_non_wrapping": n_nonwrap,
        "n_multi_rt_ge2": n_rt_ge2,
        "n_two_start_closed": n_closed,
        "n_drift_settled": n_drift_ok,
        "n_continuum_qualified_122": n_qualified,
        "total_RT_all_volumes": tot_rt_all,
        "max_window_offset_sigma_all": max_off_all,
        "min_swap_acc_all": min_acc_all,
        "min_equi_eff_all": min_eq_eff,
        "total_mod50_fail": tot_m50,
        "uv_fit_all_nonwrapping": uv_all,
        "uv_fit_all_nonwrapping_debiased": uv_all_deb,
        "uv_fit_all_nonwrapping_method_B": uv_all_B,
        "uv_fit_strictly_qualified_122": uv_qual,
        "uv_fit_strictly_qualified_122_debiased": uv_qual_deb,
        "uv_fit_strictly_qualified_122_method_B": uv_qual_B,
        "gates": gates,
        "overall_pass": all(gates.values()),
    }


def generate_figure(data: Dict[str, Any], out_png: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    s = data["summary"]
    bo = data["part2_bakeoff"]
    p3 = data["part3_living_3arm"]
    vols = data["part4_volumes"]

    fig, axes = plt.subplots(2, 3, figsize=(16.8, 9.8), dpi=160)
    fig.subplots_adjust(left=0.055, right=0.98, top=0.90, bottom=0.07, wspace=0.25, hspace=0.32)
    fig.suptitle(
        f"EXP-LP-122 (Rung 2.25): Ballistic DEO + Fixed-N4 Equi-Rejected kappa0 Melting Bridge + Settled Living CliffordCLR "
        f"[ns=0x{data['philox_namespace']:04X}, Qual4={s['n_continuum_qualified_122']}/{s['n_volumes']}, RT_tot={s['total_RT_all_volumes']}]",
        fontsize=11.3, fontweight="bold", y=0.965,
    )

    # Panel A: Equal-Compute 3-Way Algorithmic Bake-Off
    ax = axes[0, 0]
    arm_names = ["SEO_Vonly", "SEO_k0PT", "DEO_k0PT"]
    arm_lbls = ["SEO\n(V-only)", "SEO\n(k0-PT)", "DEO\n(k0-PT)"]
    rt_w = [bo["arms"][a]["warm"]["RT"] for a in arm_names]
    rt_c = [bo["arms"][a]["cold"]["RT"] for a in arm_names]
    xb = np.arange(len(arm_names)); wb = 0.34
    ax.bar(xb - wb / 2, rt_w, wb, color="#EA580C", label="Warm Start RT")
    ax.bar(xb + wb / 2, rt_c, wb, color="#2563EB", label="Cold Start RT")
    ymax_rt = max(max(rt_w + rt_c), 1)
    ax.set_ylim(0, ymax_rt * 1.38 + 1.0)
    for i, a in enumerate(arm_names):
        gap = bo["arms"][a]["R1_wc_gap"]
        eqe = bo["arms"][a]["equi_eff_mean"]
        ax.text(i, max(rt_w[i], rt_c[i]) + max(0.35, 0.06 * ymax_rt),
                f"tot={rt_w[i]+rt_c[i]}\nd={gap:.3f}\neq={eqe:.2f}", ha="center", fontsize=7.5)
    ax.set_xticks(xb); ax.set_xticklabels(arm_lbls, fontsize=8.5)
    ax.set_ylabel("Full Round Trips (3-state FSM)")
    ax.set_title("A. Equal-Compute 3-Way Bake-Off (100% Matched Moves)", fontsize=9.8, fontweight="bold")
    ax.legend(fontsize=7.5, loc="upper left"); ax.grid(axis="y", alpha=0.25)

    # Panel B: Settled Living CliffordCLR 3-Arm Trajectories (kappa0)
    ax = axes[0, 1]
    for arm, col, lbl in [
        ("living_coupled", "#2563EB", "Living CliffordCLR (dK/dt!=0)"),
        ("uncoupled_c1", "#DC2626", "Uncoupled c=1 Null"),
        ("frozen_null", "#6B7280", "Frozen Static Null"),
    ]:
        for idx, rec in enumerate(p3["arms"][arm]):
            tr = rec.get("k0_trace_sub", [])
            ls = "-" if "PhaseA" in rec["init_id"] else "--"
            ax.plot(np.arange(len(tr)), tr, color=col, ls=ls, lw=1.6, alpha=0.88, label=lbl if idx == 0 else None)
    p3s = p3["summary"]
    ax.set_xlabel("Subsampled Living CLR Epoch"); ax.set_ylabel("Bare Coupling kappa_0(t)")
    ax.set_title(
        f"B. Settled Living 3-Arm (gap={p3s['kappa0_living_wc_gap']:.4f}, drift={p3s['max_living_tail_half_drift']:.4f}, m={p3s['K_SL_separation_margin']:+.3f})",
        fontsize=9.2, fontweight="bold",
    )
    ax.legend(fontsize=7.2, loc="best"); ax.grid(alpha=0.25)

    # Panel C: Equi-Rejection Acceptance Profile Across All 4 Volumes
    ax = axes[0, 2]
    cols_p = ["#2563EB", "#059669", "#D97706", "#7C3AED"]
    for i, v in enumerate(vols):
        accs_m = 0.5 * (np.array(v["warm"]["accs"]) + np.array(v["cold"]["accs"]))
        xs_g = np.linspace(0.0, 1.0, len(accs_m))
        eqe = 0.5 * (v["warm"]["syed_theory"]["equi_eff"] + v["cold"]["syed_theory"]["equi_eff"])
        ax.plot(xs_g, accs_m, "-o", ms=3.2, lw=1.6, color=cols_p[i % len(cols_p)],
                label=f"{v['id']} M={v['M']} (min={min(accs_m):.2f}, eqEff={eqe:.3f})")
    ax.axhline(0.25, color="#DC2626", ls="--", lw=1.0, label="Gate floor (0.25)")
    ax.set_xlabel(f"Normalized Gap Coordinate along kappa_0 in [{KAPPA0_CANON:.2f}, {KAPPA0_MELT_MAX:.2f}]")
    ax.set_ylabel("Mean Adjacent Swap Acceptance a_k")
    ax.set_ylim(0.0, 1.0)
    ax.set_title("C. Cauchy-Schwarz Equi-Rejection Profiles (All 4 Volumes)", fontsize=9.8, fontweight="bold")
    ax.legend(fontsize=7.2, loc="lower left"); ax.grid(alpha=0.25)

    # Panel D: Two-Start Warm vs Cold R1 Closure & Multi-RT Counts
    ax = axes[1, 0]
    xl = [f"{v['N4']/1000:.1f}k\n(T={v['T']})" for v in vols]
    x = np.arange(len(vols)); w = 0.36
    r1_w = [v["warm"]["R1_mean"] for v in vols]; r1_we = [v["warm"]["R1_se"] for v in vols]
    r1_c = [v["cold"]["R1_mean"] for v in vols]; r1_ce = [v["cold"]["R1_se"] for v in vols]
    ax.bar(x - w / 2, r1_w, w, yerr=r1_we, capsize=4, color="#EA580C", label="Warm Start R1")
    ax.bar(x + w / 2, r1_c, w, yerr=r1_ce, capsize=4, color="#2563EB", label="Cold Start R1")
    for i, v in enumerate(vols):
        ax.text(i, max(r1_w[i], r1_c[i]) + 0.035,
                f"d={v['R1_wc_gap']:.3f}\nRT={v['warm']['RT']}/{v['cold']['RT']}", ha="center", fontsize=7.4)
    ax.set_xticks(x); ax.set_xticklabels(xl, fontsize=8.5)
    ax.set_ylabel("Global Dipole Order Parameter R1"); ax.set_ylim(0.0, 0.72)
    ax.set_title("D. 4-Volume Two-Start Closure & Ballistic Multi-RT", fontsize=9.8, fontweight="bold")
    ax.legend(fontsize=7.4, loc="upper right"); ax.grid(axis="y", alpha=0.25)

    # Panel E: Aligned Non-Wrapping de Sitter Volume Profiles
    ax = axes[1, 1]
    for i, v in enumerate(vols):
        T_v = v["T"]
        prof = np.array(v["pooled_profile_mean"], dtype=np.float64)
        ts_c = np.arange(T_v) - T_v / 2.0
        ax.plot(ts_c / T_v, prof / max(float(np.max(prof)), 1.0), lw=1.8, color=cols_p[i % len(cols_p)],
                label=f"{v['N4']/1000:.1f}k T={T_v} (T_blob={v['T_blob_pooled']}/{T_v}, R2={v['cos3_R2_pooled']:.3f})")
    ax.set_xlabel("Centered Periodic Ring Coordinate (t - T/2) / T")
    ax.set_ylabel("Normalized Slice 3-Volume V3(t) / V3_max")
    ax.set_title("E. Non-Wrapping de Sitter Droplet Profiles (Zero Wrap)", fontsize=9.8, fontweight="bold")
    ax.legend(fontsize=7.2, loc="upper right"); ax.grid(alpha=0.25)

    # Panel F: Strictly 4-Gate Qualified UV Scaling a / l_Pl (N_4)
    ax = axes[1, 2]
    n4s = np.array([v["N4"] for v in vols], dtype=np.float64)
    als = np.array([v["a_lPl_2d"] for v in vols], dtype=np.float64)
    ases = np.array([v["a_lPl_2d_se"] for v in vols], dtype=np.float64)
    for i, v in enumerate(vols):
        if not math.isfinite(als[i]) or als[i] <= 0:
            continue
        mk = "o" if v["continuum_point_qualified_122"] else "^"
        col = "#059669" if v["continuum_point_qualified_122"] else "#D97706"
        lbl = "4-Gate Qualified (rt>=2)" if v["continuum_point_qualified_122"] else "Unqualified"
        ax.errorbar([n4s[i]], [als[i]], yerr=[ases[i] if math.isfinite(ases[i]) else 0.0], fmt=mk, color=col, ms=7.5, capsize=4, label=lbl)
    uv_q = s["uv_fit_strictly_qualified_122"]
    uv_use = uv_q if (uv_q["beta"] is not None) else s["uv_fit_all_nonwrapping"]
    if uv_use["beta"] is not None:
        xg = np.linspace(min(n4s) * 0.92, max(n4s) * 1.08, 60)
        yg = np.exp(uv_use["c0"] + uv_use["beta"] * np.log(xg))
        tag_u = "Qual" if uv_q["beta"] is not None else "All"
        ax.plot(xg, yg, "--", color="#111827", lw=1.4,
                label=f"{tag_u} beta={uv_use['beta']:+.3f}+/-{uv_use['beta_se']:.3f}")
    handles, labels = ax.get_legend_handles_labels()
    by_lbl = dict(zip(labels, handles))
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel("4-Volume N_4 (log scale)"); ax.set_ylabel("a / l_Pl (Method A, log scale)")
    ax.set_title(f"F. UV Scaling a/l_Pl(N_4) (4-Gate Qual={s['n_continuum_qualified_122']}/{s['n_volumes']})", fontsize=9.8, fontweight="bold")
    if by_lbl:
        ax.legend(by_lbl.values(), by_lbl.keys(), fontsize=7.3, loc="best")
    ax.grid(True, which="both", alpha=0.25)

    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png, dpi=160)
    plt.close(fig)


def emit_r2_scope_and_diagnostic_correction(n_threads: int = 8) -> None:
    """Preserves locked R1 exp_lp122_results.json + .sha256 + fig149 byte-for-byte untouched, and emits
    exp_lp122_r2_scope_and_diagnostic_correction.json + .sha256 closing R1 P1.1, P1.2, and P2.1-P2.4."""
    if not RESULTS_JSON.exists() or not RESULTS_SHA.exists():
        raise FileNotFoundError("Locked R1 exp_lp122_results.json or .sha256 missing!")
    raw_bytes = RESULTS_JSON.read_bytes()
    r1_sha = hashlib.sha256(raw_bytes).hexdigest()
    expected_sha = RESULTS_SHA.read_text(encoding="utf-8").strip().split()[0]
    if r1_sha != expected_sha:
        raise RuntimeError(f"Locked R1 SHA mismatch: {r1_sha} != {expected_sha}")
    r1 = json.loads(raw_bytes.decode("utf-8"))

    def _git_blob_sha(rev: str, rel: str) -> str:
        blob = subprocess.check_output(["git", "show", f"{rev}:{rel}"], cwd=str(REPO_ROOT))
        return hashlib.sha256(blob).hexdigest()

    r1_commit = r1["provenance"]["git_head_sha_start"]
    r1_drv_sha = _git_blob_sha(r1_commit, r1["provenance"]["script_relpath"])
    r1_lean_sha = _git_blob_sha(r1_commit, r1["provenance"]["lean_module_relpath"])
    if r1_drv_sha != r1["provenance"]["script_sha256"]:
        raise RuntimeError("R1 driver SHA mismatch against locked R1 commit!")
    if r1_lean_sha != r1["provenance"]["lean_module_sha256"]:
        raise RuntimeError("R1 Lean module SHA mismatch against locked R1 commit!")

    # Reconstruct exact locked R1 V1_5k production seeds via virgin stream allocator and replay
    # top-slot (slot M-1, kappa_0 = 3.40) phase diagnostics directly (closing P1.1 with primary data!)
    v1_rec = r1["part4_volumes"][0]
    assert v1_rec["id"] == "V1_5k"
    T = int(v1_rec["T"]); N4 = float(v1_rec["N4"]); M = int(v1_rec["M"])
    V_arr = np.array(v1_rec["V_schedule"], dtype=np.float64)
    k0_arr = np.array(v1_rec["kappa0_schedule"], dtype=np.float64)
    dl_arr = np.full(M, DELTA_CANON, dtype=np.float64)
    k4_arr = np.array(v1_rec["K4_locked"], dtype=np.float64)
    eps_arr = np.array(v1_rec["eps_schedule"], dtype=np.float64)
    pt_v1 = CONF_VOLUME_LADDER[0]
    burn_blks, prod_blks, rpb, spr = int(pt_v1["burn_blks"]), int(pt_v1["prod_blks"]), int(pt_v1["rpb"]), int(pt_v1["spr"])

    # Fast-forward PhiloxStreamLedger(0x21AF) through exact R1 allocation order up to p4_V1_5k_w / _c
    replay_ledger = m119.PhiloxStreamLedger(PHILOX_NAMESPACE_CONF)
    replay_ledger.derive("st1_strict_teleport_db", 0)
    replay_ledger.derive("st2_joint_5param_swap_db", 0)
    for i in range(4): replay_ledger.derive("st3_deo_fsm", i)
    for i in range(12): replay_ledger.derive("cal_bo_vonly_slot", i)
    replay_ledger.derive("cal_bo_vonly_swap", 0)
    for i in range(16): replay_ledger.derive("cal_bo_k0pt_slot", i)
    replay_ledger.derive("cal_bo_k0pt_swap", 0)
    for arm_name, m_arm in [("SEO_Vonly", 12), ("SEO_k0PT", 16), ("DEO_k0PT", 16)]:
        for sfx in ("w", "c"):
            for i in range(m_arm): replay_ledger.derive(f"p2_{arm_name}_{sfx}_slot", i)
            replay_ledger.derive(f"p2_{arm_name}_{sfx}_swap", 0)
    for arm in ("living_coupled", "uncoupled_c1", "frozen_null"):
        for ic in m119.EXTREME_INITS:
            for r in range(2): replay_ledger.derive(f"p3_liv_{arm}_{ic['init_id']}", r)
    for i in range(M): replay_ledger.derive("cal_p4_V1_5k_slot", i)
    replay_ledger.derive("cal_p4_V1_5k_swap", 0)

    top_slot_diag: Dict[str, Any] = {}
    with tempfile.TemporaryDirectory() as td:
        lib, c_meta_r2 = compile_exp122_lib(td)
        k0_c = (ctypes.c_double * M)(*k0_arr)
        dl_c = (ctypes.c_double * M)(*dl_arr)
        k4_c = (ctypes.c_double * M)(*k4_arr)
        ep_c = (ctypes.c_double * M)(*eps_arr)
        V_c = (ctypes.c_double * M)(*V_arr)
        st = np.zeros(18, dtype=np.float64); sv3 = np.zeros(T, dtype=np.int32)
        stp = st.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
        svp = sv3.ctypes.data_as(ctypes.POINTER(ctypes.c_int))

        for init_lbl, sfx, cold_flag in [("warm", "w", False), ("cold", "c", True)]:
            seeds = [replay_ledger.derive(f"p4_V1_5k_{sfx}_slot", i) for i in range(M)]
            sw_s = replay_ledger.derive(f"p4_V1_5k_{sfx}_swap", 0)
            reps = (ctypes.c_void_p * M)()
            lib.cdt_vpt_parallel_grow_gen(
                reps, M, min(M, n_threads), T, k0_c, dl_c, k4_c, ep_c, V_c,
                (ctypes.c_uint64 * M)(*seeds), (ctypes.c_int * M)(*([1 if cold_flag else 0] * M)),
                TELE_PERMILLE, 20 * T, 190000,
            )
            sw_rng = (ctypes.c_uint64 * 2)(sw_s, (sw_s ^ 0x9E3779B97F4A7C15) | 1)
            wid = (ctypes.c_int * M)(*range(M))
            ws = (ctypes.c_int * M)(*[1 if i == 0 else 0 for i in range(M)])
            wmin = (ctypes.c_int * M)(*range(M)); wmax = (ctypes.c_int * M)(*range(M))
            satt = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1)))
            sacc = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1)))
            par_st = ctypes.c_int(0)
            for _ in range(burn_blks):
                lib.cdt_genpt_run_block_122(
                    reps, k0_c, dl_c, k4_c, ep_c, V_c, M, min(M, n_threads),
                    rpb, spr, 1, 1, ctypes.byref(par_st), sw_rng, wid, ws, None, None, satt, sacc,
                )
            for i in range(M):
                wid[i] = i; ws[i] = 1 if i == 0 else 0; wmin[i] = i; wmax[i] = i
            for j in range(M - 1):
                satt[j] = 0; sacc[j] = 0

            rt_tot = 0
            s0_r1: List[float] = []
            top_profs: List[np.ndarray] = []
            top_r32: List[float] = []; top_omax: List[float] = []; top_n0n4: List[float] = []; top_vmax: List[float] = []
            top_r1: List[float] = []; top_phases: List[str] = []
            for _ in range(prod_blks):
                rt_tot += int(lib.cdt_genpt_run_block_122(
                    reps, k0_c, dl_c, k4_c, ep_c, V_c, M, min(M, n_threads),
                    rpb, spr, 1, 1, ctypes.byref(par_st), sw_rng, wid, ws, wmin, wmax, satt, sacc,
                ))
                lib.cdt_get_stats(reps[0], stp, svp, None, None)
                s0_r1.append(float(lib.cdt_get_r1_exact(reps[0])) / max(0.5 * float(st[4]), 1.0))

                lib.cdt_get_stats(reps[M - 1], stp, svp, None, None)
                top_profs.append(sv3.copy())
                r32_i = float(st[5]) / max(float(st[4]), 1.0)
                om_i = float(st[12])
                n0n4_i = float(st[0]) / max(float(st[6]), 1.0)
                vm_i = float(st[9])
                r1_i = float(lib.cdt_get_r1_exact(reps[M - 1])) / max(0.5 * float(st[4]), 1.0)
                c3_i = m078.fit_cos3_profile(sv3.astype(np.float64), float(st[6]))
                ph_i = m078.classify_cdt_phase(float(c3_i["R2"]), om_i, r32_i, n0n4_i, vm_i)
                top_r32.append(r32_i); top_omax.append(om_i); top_n0n4.append(n0n4_i)
                top_vmax.append(vm_i); top_r1.append(r1_i); top_phases.append(ph_i)

            for i in range(M):
                lib.cdt_destroy(reps[i])

            al_top = m078.com_align_profiles(np.array(top_profs, dtype=np.int32))
            c3_top_agg = m078.fit_cos3_profile(np.mean(al_top, axis=0), N4)
            agg_phase = m078.classify_cdt_phase(
                float(c3_top_agg["R2"]), float(np.mean(top_omax)), float(np.mean(top_r32)),
                float(np.mean(top_n0n4)), float(np.mean(top_vmax)),
            )
            r1_orig = float(v1_rec[init_lbl]["R1_mean"])
            rt_orig = int(v1_rec[init_lbl]["RT"])
            replay_err = abs(float(np.mean(s0_r1)) - r1_orig)
            assert rt_tot == rt_orig and replay_err < 1e-12, f"V1 {init_lbl} replay mismatch!"
            top_slot_diag[init_lbl] = {
                "slot_index": M - 1,
                "kappa0_top": float(k0_arr[-1]),
                "replay_slot0_RT_exact_match": bool(rt_tot == rt_orig),
                "replay_slot0_R1_abs_err": replay_err,
                "top_slot_R1_mean": float(np.mean(top_r1)),
                "top_slot_N32_over_N41_mean": float(np.mean(top_r32)),
                "top_slot_N32_over_N41_min": float(np.min(top_r32)),
                "top_slot_Omax_mean": float(np.mean(top_omax)),
                "top_slot_N0_over_N4_mean": float(np.mean(top_n0n4)),
                "top_slot_cos3_R2_agg": float(c3_top_agg["R2"]),
                "top_slot_aggregate_phase": agg_phase,
                "top_slot_phase_A_count": int(sum(1 for p in top_phases if p == "PHASE_A")),
                "top_slot_n_blocks": len(top_phases),
                "top_slot_phase_counts": {k: int(top_phases.count(k)) for k in sorted(set(top_phases))},
            }

    # Recompute explicit SE_WLS vs SE_LOO decomposition for P2.3 clarity
    def _se_decomp(key_val: str, key_se: str) -> Dict[str, Any]:
        vols = r1["part4_volumes"]
        xs = np.array([math.log(p["N4"]) for p in vols], dtype=np.float64)
        ys = np.array([math.log(max(p[key_val], 1e-12)) for p in vols], dtype=np.float64)
        ses = np.array([max(p[key_se] / max(p[key_val], 1e-9), 0.015) for p in vols], dtype=np.float64)
        ws = 1.0 / (ses * ses)
        S = np.sum(ws); Sx = np.sum(ws * xs); Sy = np.sum(ws * ys)
        Sxx = np.sum(ws * xs * xs); Sxy = np.sum(ws * xs * ys)
        det = S * Sxx - Sx * Sx
        beta = float((S * Sxy - Sx * Sy) / det)
        se_wls = float(math.sqrt(S / det))
        loo_b = []
        for i in range(len(vols)):
            m = np.ones(len(vols), dtype=bool); m[i] = False
            Sm, Sxm, Sym = np.sum(ws[m]), np.sum(ws[m] * xs[m]), np.sum(ws[m] * ys[m])
            Sxxm, Sxym = np.sum(ws[m] * xs[m] * xs[m]), np.sum(ws[m] * xs[m] * ys[m])
            loo_b.append(float((Sm * Sxym - Sxm * Sym) / (Sm * Sxxm - Sxm * Sxm)))
        se_loo = float(math.sqrt((len(vols) - 1) / len(vols) * np.sum((np.array(loo_b) - np.mean(loo_b)) ** 2)))
        return {
            "beta": beta, "se_wls": se_wls, "se_loo": se_loo,
            "reported_se_max_wls_loo": max(se_wls, se_loo),
            "dominant_se_source": "SE_WLS" if se_wls >= se_loo else "SE_LOO",
            "status": "descriptive_unqualified_0_of_4_4gate",
        }

    r1_summary_recheck = adjudicate(r1)
    prov_r2 = _git_provenance_122()

    corr: Dict[str, Any] = {
        "artifact": "EXP-LP-122_R2_SCOPE_AND_DIAGNOSTIC_CORRECTION",
        "purpose": (
            "Preserves locked R1 confirmatory receipt exp_lp122_results.json + .sha256 + fig149 "
            "byte-for-byte untouched while closing R1 P1.1 (withdrawing Phase-A melting claim via direct "
            "V1 top-slot phase replay), P1.2 (correcting EXP-LP-120A historical baseline comparison), "
            "and P2.1-P2.4 (Part 4B docstring, SHA-256/xoroshiro128+ naming, max(SE_WLS, SE_LOO) "
            "decomposition, and raw-profile replay provenance)."
        ),
        "preserved_r1_receipt": {
            "relpath": str(RESULTS_JSON.relative_to(REPO_ROOT)),
            "sha256": r1_sha,
            "sidecar_verified": True,
            "locked_pre_run_commit": r1_commit,
            "locked_r1_driver_sha256": r1_drv_sha,
            "locked_r1_lean_sha256": r1_lean_sha,
            "locked_r1_c_kernel_sha256": r1["c_kernel"]["c_source_sha256"],
            "stream_namespace": f"0x{int(r1['philox_namespace']):04X}",
        },
        "r2_remediation_provenance": prov_r2,
        "p1_1_direct_top_slot_v1_replay": {
            "finding_closed": "P1.1 — kappa_0 = 3.40 top slot does NOT reach Phase A (N32/N41 < 0.20 required by m078.classify_cdt_phase); verified Phase-A melting and droplet-memory erasure claims are withdrawn.",
            "v1_top_slot_measurements": top_slot_diag,
            "r2_c_kernel_sha256": c_meta_r2["c_source_sha256"],
            "c_kernel_unchanged_from_r1": bool(c_meta_r2["c_source_sha256"] == r1["c_kernel"]["c_source_sha256"]),
        },
        "p1_2_corrected_exp120a_baseline_comparison": {
            "finding_closed": "P1.2 — Corrected EXP-LP-120A (commit efa41c33f) historical baseline in Module 122 and EXP-LP-122 docstrings.",
            "exp120a_part2_living_already_had_strict_teleport": True,
            "exp120a_part2_teleport_permille": 40,
            "exp122_part3_teleport_permille": TELE_PERMILLE,
            "exp120a_part3_min_swap_acc_5k": 0.08212,
            "exp120a_part3_max_spans_12p5k": {"warm": "14/17", "cold": "12/17"},
            "sweep_protocol_difference": "EXP-LP-120A used randomized EO/OE double sweeps per round; EXP-LP-122 Part 2 SEO_Vonly/SEO_k0PT use 1 random-parity sweep per round matching DEO_k0PT.",
            "living_settlement_causal_scope": "EXP-LP-122 Part 3's tighter bare-coupling settlement (kappa0 gap 0.1312 -> 0.0009, half-drift 0.1314 -> 0.0035) accompanies longer relaxation (24M vs 8.16M moves/chain), TELE_PERMILLE=20 (vs 40), and 2-point epoch averaging together; individual causal contributions are not isolated, and spatial-geometry R1 gap remains open (0.1159).",
        },
        "p2_remediations": {
            "P2_1_module122_part4b_docstring": "Removed stray joint-swap DB wording from Part 4B witness docstring to match theorem signature and NodeMeta verbatim (joint-swap DB remains proved in Part 2B and Part 4A).",
            "P2_2_seed_allocator_note": "Inherited class PhiloxStreamLedger derives unique 64-bit seeds via truncated SHA-256 stream keys feeding xoroshiro128+; 442/442 confirmatory streams verified disjoint.",
            "P2_3_uv_regression_se_decomposition": {
                "method_A_raw": _se_decomp("a_lPl_2d", "a_lPl_2d_se"),
                "method_A_hartlap_debiased": _se_decomp("a_lPl_2d_debiased", "a_lPl_2d_debiased_se"),
                "method_B": _se_decomp("a_lPl_2d_B", "a_lPl_2d_B_se"),
            },
            "P2_4_receipt_granularity_note": "Compact JSON receipt retains aligned mean profiles and summary statistics; full per-block raw profiles and underlying covariance estimators are deterministically reproducible by replay from locked commit 33c098342.",
        },
        "preserved_r1_verdicts_unchanged": {
            "r1_gates": r1["summary"]["gates"],
            "r2_recheck_gates": r1_summary_recheck["gates"],
            "r1_overall_pass": r1["summary"]["overall_pass"],
            "r2_recheck_overall_pass": r1_summary_recheck["overall_pass"],
            "n_continuum_qualified_122": r1["summary"]["n_continuum_qualified_122"],
            "total_RT_all_volumes": r1["summary"]["total_RT_all_volumes"],
        },
    }
    payload = json.dumps(corr, indent=2, allow_nan=False)
    if "/Users/" in payload:
        raise RuntimeError("Local workstation path leak detected in R2 correction JSON!")
    CORRECTION_JSON.write_text(payload + "\n", encoding="utf-8")
    digest = hashlib.sha256(CORRECTION_JSON.read_bytes()).hexdigest()
    CORRECTION_SHA.write_text(f"{digest}  {CORRECTION_JSON.name}\n", encoding="utf-8")
    print(f"[EXP-LP-122 R2 CORRECTION] Wrote {CORRECTION_JSON.relative_to(REPO_ROOT)} (sha256={digest[:16]}...)", flush=True)
    for k, v in top_slot_diag.items():
        print(f"  V1 top-slot [{k}]: N32/N41={v['top_slot_N32_over_N41_mean']:.6f} (min={v['top_slot_N32_over_N41_min']:.6f}) agg_phase={v['top_slot_aggregate_phase']} PhaseA={v['top_slot_phase_A_count']}/{v['top_slot_n_blocks']} replay_err={v['replay_slot0_R1_abs_err']:.2e}", flush=True)


def main() -> None:
    ap = argparse.ArgumentParser(description="EXP-LP-122: Ballistic DEO, Equi-Rejected kappa0 Bridge, and Settled Living 4D CDT")
    ap.add_argument("--mode", choices=["dev", "conf"], default="conf")
    ap.add_argument("--threads", type=int, default=8)
    ap.add_argument("--no-write-receipt", action="store_true")
    ap.add_argument("--emit-r2-correction", action="store_true")
    args = ap.parse_args()

    if args.emit_r2_correction:
        emit_r2_scope_and_diagnostic_correction(max(1, min(args.threads, 8)))
        return

    t0 = time.time()
    prov_start = _git_provenance_122()
    dev_mode = args.mode == "dev"
    ns = PHILOX_NAMESPACE_DEV if dev_mode else PHILOX_NAMESPACE_CONF
    ledger = m119.PhiloxStreamLedger(ns)
    n_threads = max(1, min(args.threads, 8))

    g0 = run_g0_mpmath_gate()
    print(f"[G0 55-dps mpmath Mod 122] passed={g0['passed']} max_err={g0['max_err']:.2e} syed_speedup={g0['syed_example_speedup']:.2f}x", flush=True)

    with tempfile.TemporaryDirectory() as td:
        lib, c_meta = compile_exp122_lib(td)
        st = run_engine_self_tests(lib, ledger)
        print(
            f"[Part 1 Engine ST1/ST2/ST3] passed={st['passed']} "
            f"ST1_acc={100*st['ST1_strict_teleport_acc_rate']:.1f}% ST1_db={st['ST1_max_db_err']:.2e} "
            f"ST2_5param_db={st['ST2_joint_5param_swap_db_err']:.2e} "
            f"ST3_DEO(rt3={st['ST3_deo_rt_after_3_half_trip']},rt4={st['ST3_deo_rt_next_4_full_trip']},rate40={st['ST3_deo_ballistic_rate']:.2f})",
            flush=True,
        )

        bo_cfg = BAKEOFF_DEV if dev_mode else BAKEOFF_CONF
        print(f"\n[Part 2 Equal-Compute 3-Way Bake-Off on {bo_cfg['id']} (threads={n_threads})]...", flush=True)
        p2 = run_part2_equal_compute_bakeoff(lib, bo_cfg, n_threads, ledger, dev_mode)

        print(f"\n[Part 3 Settled Living CliffordCLR 3-Arm 1:1 Parity on 6.5k T=38 (threads={n_threads})]...", flush=True)
        p3 = run_part3_settled_living_3arm(lib, n_threads, ledger, dev_mode)
        p3s = p3["summary"]
        print(
            f"  Living K_SL={p3s['K_SL_living_mean']:.4f} vs Unc K_SL={p3s['K_SL_uncoupled_mean']:.4f} "
            f"(dK_SL={p3s['delta_K_SL_unc_minus_liv']:+.4f}, margin={p3s['K_SL_separation_margin']:+.4f}, gap_KSL={p3s['K_SL_living_wc_gap']:.4f}) | "
            f"k0_liv={p3s['kappa0_living_mean']:.4f} (A={p3s['kappa0_living_PhaseA_mean']:.4f}, B={p3s['kappa0_living_PhaseB_mean']:.4f}, "
            f"gap={p3s['kappa0_living_wc_gap']:.4f}, drift={p3s['max_living_tail_half_drift']:.4f}) | "
            f"R1_gap={p3s['R1_living_wc_gap']:.4f} | Frozen={p3s['max_frozen_null_drift']:.2e} ({p3s['elapsed_sec']:.1f}s)",
            flush=True,
        )

        print(f"\n[Part 4 4-Volume Non-Wrapping Continuum UV Ladder (Ballistic DEO + Equi-Rejected kappa0 Bridge)]...", flush=True)
        ladder = DEV_VOLUME_LADDER if dev_mode else CONF_VOLUME_LADDER
        vols_out: List[Dict[str, Any]] = []
        for pt in ladder:
            tv = time.time()
            N4 = float(pt["N4"]); T = int(pt["T"]); M = int(pt["M"])
            k0_max = float(pt["kappa0_max"])
            cal = calibrate_fixed_n4_kappa0_equirejection(
                lib, T, N4, M, k0_max, n_threads, ledger, f"p4_{pt['id']}", dev_mode
            )
            cal_min = min(cal["cal_acc_last"]) if cal["cal_acc_last"] else 0.0
            print(
                f"\n[Part 4 {pt['id']}] N4={int(N4)} T={T} (T/N4^0.25={T/N4**0.25:.2f}) M={M} "
                f"k0=[{cal['k0_arr'][0]:.2f}..{cal['k0_arr'][-1]:.2f}] K4=[{cal['k4_arr'][0]:.4f}..{cal['k4_arr'][-1]:.4f}] cal_minAcc={cal_min:.2f}",
                flush=True,
            )
            rw = run_locked_pt_ensemble(
                lib, cal, T, N4, int(pt["burn_blks"]), int(pt["prod_blks"]),
                int(pt["rpb"]), int(pt["spr"]), 1, False, n_threads, ledger, f"p4_{pt['id']}_w",
            )
            print(
                f"  [WARM] R1={rw['R1_mean']:.4f} drift={rw['R1_half_drift']:.4f} c3R2={rw['cos3_R2']:.3f} "
                f"T_blob={rw['T_blob']}/{T} RT={rw['RT']} span={rw['max_span']}/{M-1} "
                f"minAcc={rw['min_acc']:.2f} eqEff={rw['syed_theory']['equi_eff']:.3f} maxOff={rw['max_window_offset_sigma']:.2f}sig ({rw['elapsed_sec']:.1f}s)",
                flush=True,
            )
            rc = run_locked_pt_ensemble(
                lib, cal, T, N4, int(pt["burn_blks"]), int(pt["prod_blks"]),
                int(pt["rpb"]), int(pt["spr"]), 1, True, n_threads, ledger, f"p4_{pt['id']}_c",
            )
            print(
                f"  [COLD] R1={rc['R1_mean']:.4f} drift={rc['R1_half_drift']:.4f} c3R2={rc['cos3_R2']:.3f} "
                f"T_blob={rc['T_blob']}/{T} RT={rc['RT']} span={rc['max_span']}/{M-1} "
                f"minAcc={rc['min_acc']:.2f} eqEff={rc['syed_theory']['equi_eff']:.3f} maxOff={rc['max_window_offset_sigma']:.2f}sig ({rc['elapsed_sec']:.1f}s)",
                flush=True,
            )

            pooled = m119.pool_stationary_vpt_replicas([rw["_rep119"], rc["_rep119"]], pt["id"], pt["id"])
            del rw["_rep119"]; del rc["_rep119"]
            if "replica_raw_profs" in pooled:
                del pooled["replica_raw_profs"]

            vbar_p = np.array(pooled["mean_profile"], dtype=np.float64)
            c3_p = m078.fit_cos3_profile(vbar_p, N4)
            T_blob_p = len(m078.find_connected_blob(vbar_p, v3_thresh=V3_BLOB_THRESH))

            r1_gap = abs(rw["R1_mean"] - rc["R1_mean"])
            max_r1_drift = max(rw["R1_half_drift"], rc["R1_half_drift"])
            rt_min = min(rw["RT"], rc["RT"])
            loo_tb_min = min(rw["loo_T_blob_min"], rc["loo_T_blob_min"])
            loo_tb_max = max(rw["loo_T_blob_max"], rc["loo_T_blob_max"])

            non_wrap_ok = bool(rw["T_blob"] < T and rc["T_blob"] < T and T_blob_p < T and loo_tb_max < T)
            multi_rt_ok = bool(rt_min >= RT_MIN_QUAL)
            closed_ok = bool(r1_gap <= CLOSURE_TOL_R1)
            drift_ok = bool(max_r1_drift <= DRIFT_TOL_R1)
            qual_122 = bool(non_wrap_ok and multi_rt_ok and closed_ok and drift_ok)

            est_reg = dict(pooled.get("estimator_regime", {}))
            est_reg["true_max_window_offset_sigma"] = float(
                max(rw["max_window_offset_sigma"], rc["max_window_offset_sigma"])
            )

            print(
                f"  [POOL] a/lPl={pooled['a_lPl_2d']:.4f}+/-{pooled['a_lPl_2d_se']:.4f} "
                f"(deb={pooled['a_lPl_2d_debiased']:.4f}) |W-C gap|={r1_gap:.4f} drift={max_r1_drift:.4f} "
                f"rt_min={rt_min} T_blob={T_blob_p}/{T} Qual4={qual_122}",
                flush=True,
            )

            vols_out.append({
                "id": pt["id"], "N4": N4, "T": T, "T_over_N4_q": float(T / (N4 ** 0.25)),
                "M": M, "kappa0_max": k0_max,
                "s_knots_locked": [float(x) for x in cal["s_knots"]],
                "V_schedule": [float(x) for x in cal["V_arr"]],
                "kappa0_schedule": [float(x) for x in cal["k0_arr"]],
                "eps_schedule": [float(x) for x in cal["eps_arr"]],
                "K4_locked": [float(x) for x in cal["k4_arr"]],
                "warm": rw, "cold": rc,
                "R1_wc_gap": r1_gap, "max_R1_half_drift": max_r1_drift, "rt_min": rt_min,
                "T_blob_pooled": int(T_blob_p), "loo_T_blob_min": int(loo_tb_min), "loo_T_blob_max": int(loo_tb_max),
                "cos3_R2_pooled": float(c3_p["R2"]), "w_pooled": float(c3_p["w"]),
                "v_stalk_over_A_pooled": float(c3_p["v_stalk"] / max(float(c3_p["A"]), 1.0)),
                "a_lPl_2d": float(pooled["a_lPl_2d"]), "a_lPl_2d_se": float(pooled["a_lPl_2d_se"]),
                "a_lPl_2d_debiased": float(pooled["a_lPl_2d_debiased"]),
                "a_lPl_2d_debiased_se": float(pooled["a_lPl_2d_debiased_se"]),
                "a_lPl_2d_B": float(pooled["minisuperspace"]["method_B"]["a_lPl_2d"]),
                "a_lPl_2d_B_se": float(
                    pooled["minisuperspace"]["method_B"]["a_lPl_2d_se"]
                    if (
                        pooled["minisuperspace"]["method_B"].get("a_lPl_2d_se") is not None
                        and math.isfinite(float(pooled["minisuperspace"]["method_B"]["a_lPl_2d_se"]))
                    )
                    else pooled["a_lPl_2d_se"]
                ),
                "estimator_regime": est_reg,
                "pooled_profile_mean": [float(x) for x in vbar_p],
                "non_wrapping_ok": non_wrap_ok,
                "multi_rt_ok": multi_rt_ok,
                "two_start_closed_ok": closed_ok,
                "drift_settled_ok": drift_ok,
                "continuum_point_qualified_122": qual_122,
                "elapsed_sec": float(time.time() - tv),
            })

    prov_end = _git_provenance_122()
    prov = {
        "git_head_sha_start": prov_start["git_head_sha"],
        "git_head_sha_end": prov_end["git_head_sha"],
        "git_head_sha": prov_end["git_head_sha"],
        "git_branch": prov_end["git_branch"],
        "git_dirty_start": prov_start["git_dirty"],
        "git_dirty_end": prov_end["git_dirty"],
        "git_dirty": bool(prov_start["git_dirty"] or prov_end["git_dirty"]),
        "script_relpath": prov_start["script_relpath"],
        "script_sha256": prov_start["script_sha256"],
        "lean_module_relpath": prov_start["lean_module_relpath"],
        "lean_module_sha256": prov_start["lean_module_sha256"],
    }
    seed_audit = {
        "namespace": f"0x{ns:04X}",
        "total_allocs": len(ledger.records),
        "unique_keys": len(ledger.used),
    }
    data: Dict[str, Any] = {
        "experiment": "EXP-LP-122",
        "title": "Ballistic DEO + Fixed-N4 Equi-Rejected kappa0 Melting Bridge + Settled Living CliffordCLR on 4D CDT",
        "mode": args.mode,
        "threads": n_threads,
        "philox_namespace": ns,
        "provenance": prov,
        "c_kernel": c_meta,
        "seed_audit": seed_audit,
        "part_g0_mpmath": g0,
        "part1_self_tests": st,
        "part2_bakeoff": p2,
        "part3_living_3arm": p3,
        "part4_volumes": vols_out,
        "elapsed_sec": float(time.time() - t0),
    }
    data["summary"] = adjudicate(data)
    data = m119._sanitize_json(data)
    s = data["summary"]
    print("\n=== EXP-LP-122 SUMMARY ===", flush=True)
    print(f"  Overall PASS: {s['overall_pass']} ({data['elapsed_sec']:.1f}s)", flush=True)
    for k, v in s["gates"].items():
        print(f"    {k}: {v}", flush=True)
    print(
        f"  Non-wrapping={s['n_non_wrapping']}/{s['n_volumes']} | Multi-RT(>=2)={s['n_multi_rt_ge2']}/{s['n_volumes']} | "
        f"Closed={s['n_two_start_closed']}/{s['n_volumes']} | DriftOK={s['n_drift_settled']}/{s['n_volumes']} | "
        f"4-Gate Qual={s['n_continuum_qualified_122']}/{s['n_volumes']} | Total RT={s['total_RT_all_volumes']}",
        flush=True,
    )
    print(f"  UV fit (all non-wrapping):      {s['uv_fit_all_nonwrapping']}", flush=True)
    print(f"  UV fit (4-gate qualified):      {s['uv_fit_strictly_qualified_122']}", flush=True)
    print(f"  UV fit (4-gate qual debiased):  {s['uv_fit_strictly_qualified_122_debiased']}", flush=True)

    if not args.no_write_receipt and not dev_mode:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        payload = json.dumps(data, indent=2, allow_nan=False)
        if "/Users/" in payload:
            raise RuntimeError("Local workstation path leak detected in EXP-LP-122 JSON!")
        RESULTS_JSON.write_text(payload + "\n", encoding="utf-8")
        digest = hashlib.sha256(RESULTS_JSON.read_bytes()).hexdigest()
        RESULTS_SHA.write_text(f"{digest}  {RESULTS_JSON.name}\n", encoding="utf-8")
        generate_figure(data, FIGURE_PNG)
        print(f"  Wrote {RESULTS_JSON.relative_to(REPO_ROOT)} (sha256={digest[:16]}...) and {FIGURE_PNG.relative_to(REPO_ROOT)}", flush=True)
    elif dev_mode and not args.no_write_receipt:
        tmp_fig = Path("/tmp/fig149_dev_preview.png")
        generate_figure(data, tmp_fig)
        print(f"  [dev] Verified figure rendering -> {tmp_fig}", flush=True)


if __name__ == "__main__":
    main()
