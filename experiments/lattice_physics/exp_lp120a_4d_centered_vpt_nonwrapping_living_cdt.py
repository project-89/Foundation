#!/usr/bin/env python3
"""
EXP-LP-120A (Rung 2.23 / Target 3C-2 — Track A):
Smooth-Poly Per-Slot Centered Volume Parallel Tempering (V-PT) + Strict Inter-Slice
Non-Local Volume Teleport T_strict(28 + 82) + Non-Wrapping 4D Periodic Rings
(T / N_4^{1/4} ~ 4.23-4.35) + Strictly 1:1 Matched-Replication Living CliffordCLR (dK/dt != 0).

Lean 4 Companion:
  Foundation/Rung2_Matter_3D/FourDRelaxedNonWrappingCdtAndAutonomousFluidActiveControlLaw.lean
  (Module 120, Parts 1, 3 & 4)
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
from typing import Any, Dict, List, Tuple

import mpmath as mp
import numpy as np

SCRIPT_PATH = Path(__file__).resolve()
REPO_ROOT = SCRIPT_PATH.parents[2]
sys.path.insert(0, str(REPO_ROOT))

from experiments.lattice_physics import exp_lp078_large_volume_continuum_fss_living_210k_and_smeared_spin2_qrc as m078
from experiments.lattice_physics import exp_lp119_4d_nonlocal_teleport_vpt_and_living_stationary_cdt as m119

RESULTS_DIR = SCRIPT_PATH.parent / "results"
FIGURES_DIR = SCRIPT_PATH.parent / "figures"
RESULTS_JSON = RESULTS_DIR / "exp_lp120a_results.json"
RESULTS_SHA = RESULTS_DIR / "exp_lp120a_results.json.sha256"
CORRECTION_JSON = RESULTS_DIR / "exp_lp120a_r2_provenance_correction.json"
CORRECTION_SHA = RESULTS_DIR / "exp_lp120a_r2_provenance_correction.json.sha256"
FIGURE_PNG = FIGURES_DIR / "fig144_exp_lp120a_4d_centered_vpt_nonwrapping_living_cdt.png"
LEAN_MODULE_PATH = REPO_ROOT / "Foundation/Rung2_Matter_3D/FourDRelaxedNonWrappingCdtAndAutonomousFluidActiveControlLaw.lean"


def _git_provenance_120a() -> Dict[str, Any]:
    """Track-A-specific provenance hashing EXP-LP-120A driver and Lean Module 120."""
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
        "lean_module_sha256": hashlib.sha256(LEAN_MODULE_PATH.read_bytes()).hexdigest() if LEAN_MODULE_PATH.exists() else None,
    }

PHILOX_NAMESPACE_CONF = 0x21A9  # Virgin Rung 2.23 Track A confirmatory namespace (disjoint from 0x219A..0x21A8, 0x21AA)
PHILOX_NAMESPACE_DEV = 0x2192   # Disjoint dev namespace

KAPPA0_CANON = 2.20
DELTA_CANON = 0.60
TELE_PERMILLE = 20               # 2.0% strict inter-slice T_strict(28+82) -> high C99 throughput + exact non-local mixing
CLOSURE_TOL_R1 = 0.06            # Strict two-start R1 closure tolerance matching Module 120 Part 3B
V3_BLOB_THRESH = 55.0

# Non-wrapping 4-volume continuum FSS ladder (all T / N_4^{1/4} in [4.23, 4.35])
CONF_VOLUME_LADDER: List[Dict[str, Any]] = [
    {"id": "V1_5k",    "N4": 5000.0,  "T": 36, "V_min": 1800.0, "M": 10, "max_sig": 240.0, "burn_blks": 4, "prod_blks": 50, "rpb": 500, "spr": 2000},
    {"id": "V2_6p5k",  "N4": 6500.0,  "T": 38, "V_min": 2000.0, "M": 12, "max_sig": 250.0, "burn_blks": 4, "prod_blks": 55, "rpb": 500, "spr": 2000},
    {"id": "V3_9k",    "N4": 9000.0,  "T": 42, "V_min": 2200.0, "M": 15, "max_sig": 270.0, "burn_blks": 4, "prod_blks": 45, "rpb": 500, "spr": 2000},
    {"id": "V4_12p5k", "N4": 12500.0, "T": 46, "V_min": 2400.0, "M": 18, "max_sig": 290.0, "burn_blks": 4, "prod_blks": 45, "rpb": 500, "spr": 2000},
]

DEV_VOLUME_LADDER: List[Dict[str, Any]] = [
    {"id": "V1_5k",   "N4": 5000.0, "T": 36, "V_min": 1800.0, "M": 8, "max_sig": 260.0, "burn_blks": 2, "prod_blks": 6, "rpb": 80, "spr": 1200},
    {"id": "V2_6p5k", "N4": 6500.0, "T": 38, "V_min": 2000.0, "M": 8, "max_sig": 280.0, "burn_blks": 2, "prod_blks": 6, "rpb": 80, "spr": 1200},
]


def build_exp120a_c_source() -> str:
    """Extends EXP-LP-119's exact C99 4D CDT engine with:
      1. Strict inter-slice T_strict(28+82) (ts_add == ts_rem => return 0, symmetric under (f,w)<->(f',w')).
      2. General per-slot (k0, dl, K4, eps, V) parallel-tempering block runner with persistent pthread pool."""
    src = m119.build_exp119_c_source()
    old_ts = "int ts_rem = m->v_time[w], T = m->T_slices, t_up = (ts_rem + 1) % T, t_dn = (ts_rem + T - 1) % T;"
    new_ts = (
        "int ts_rem = m->v_time[w];\n"
        "    if (ts_add == ts_rem) return 0;\n"
        "    int T = m->T_slices, t_up = (ts_rem + 1) % T, t_dn = (ts_rem + T - 1) % T;"
    )
    assert old_ts in src, "Failed to locate T(28+82) slice check in EXP-LP-119 C source"
    src = src.replace(old_ts, new_ts, 1)

    extra_c = r"""
static inline double genpt_action_120a(const CdtManifold *m, double k0, double dl, double k4, double eps_v, double V_tgt) {
    double d = (double)m->N4 - V_tgt;
    return -(k0 + 6.0 * dl) * (double)m->N0 + k4 * (double)m->N4 + dl * (double)m->N4_41 + eps_v * d * d;
}

static void genpt_try_parity_sweep_120a(
    CdtManifold **reps,
    const double *k0_arr, const double *dl_arr, const double *k4_arr,
    const double *eps_arr, const double *V_arr,
    int M, int parity, uint64_t swap_rng[2],
    int *walker_id_at_slot, int64_t *swap_att, int64_t *swap_acc
) {
    for (int k = parity; k < M - 1; k += 2) {
        swap_att[k]++;
        CdtManifold *ma = reps[k];
        CdtManifold *mb = reps[k + 1];
        double s_aa = genpt_action_120a(ma, k0_arr[k],   dl_arr[k],   k4_arr[k],   eps_arr[k],   V_arr[k]);
        double s_bb = genpt_action_120a(mb, k0_arr[k+1], dl_arr[k+1], k4_arr[k+1], eps_arr[k+1], V_arr[k+1]);
        double s_ab = genpt_action_120a(ma, k0_arr[k+1], dl_arr[k+1], k4_arr[k+1], eps_arr[k+1], V_arr[k+1]);
        double s_ba = genpt_action_120a(mb, k0_arr[k],   dl_arr[k],   k4_arr[k],   eps_arr[k],   V_arr[k]);
        double dS_swap = (s_ab + s_ba) - (s_aa + s_bb);
        double acc_p = (dS_swap <= 0.0) ? 1.0 : exp(-dS_swap);
        if (acc_p >= 1.0 || xoro_uniform(swap_rng) < acc_p) {
            reps[k] = mb;
            reps[k + 1] = ma;
            reps[k]->kappa0 = k0_arr[k]; reps[k]->delta = dl_arr[k];
            reps[k]->K4 = k4_arr[k]; reps[k]->eps_vol = eps_arr[k]; reps[k]->target_N4_41 = V_arr[k];
            reps[k+1]->kappa0 = k0_arr[k+1]; reps[k+1]->delta = dl_arr[k+1];
            reps[k+1]->K4 = k4_arr[k+1]; reps[k+1]->eps_vol = eps_arr[k+1]; reps[k+1]->target_N4_41 = V_arr[k+1];
            int tw = walker_id_at_slot[k];
            walker_id_at_slot[k] = walker_id_at_slot[k + 1];
            walker_id_at_slot[k + 1] = tw;
            swap_acc[k]++;
        }
    }
}

int cdt_genpt_run_block_120a(
    CdtManifold **reps,
    const double *k0_arr, const double *dl_arr, const double *k4_arr,
    const double *eps_arr, const double *V_arr,
    int M, int n_threads, int n_swap_rounds, int steps_per_round, int do_swaps,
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
        pthread_mutex_lock(&pool.mtx);
        pool.done_cnt = 0; pool.epoch++;
        pthread_cond_broadcast(&pool.cv_go);
        while (pool.done_cnt < n_threads) pthread_cond_wait(&pool.cv_done, &pool.mtx);
        pthread_mutex_unlock(&pool.mtx);
        if (!do_swaps || M < 2) continue;
        int first = (int)(xoro_next(swap_rng) & 1ULL);
        genpt_try_parity_sweep_120a(reps, k0_arr, dl_arr, k4_arr, eps_arr, V_arr, M, first, swap_rng, walker_id_at_slot, swap_att, swap_acc);
        genpt_try_parity_sweep_120a(reps, k0_arr, dl_arr, k4_arr, eps_arr, V_arr, M, 1 - first, swap_rng, walker_id_at_slot, swap_att, swap_acc);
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

void cdt_audit_vpt_swap_db_120a(
    CdtManifold *ma, CdtManifold *mb,
    double k0a, double dla, double k4a, double epsa, double Va,
    double k0b, double dlb, double k4b, double epsb, double Vb,
    double *out_max_err
) {
    /* Forward swap action via genpt_action_120a */
    double s_aa = genpt_action_120a(ma, k0a, dla, k4a, epsa, Va);
    double s_bb = genpt_action_120a(mb, k0b, dlb, k4b, epsb, Vb);
    double s_ab = genpt_action_120a(ma, k0b, dlb, k4b, epsb, Vb);
    double s_ba = genpt_action_120a(mb, k0a, dla, k4a, epsa, Va);
    double dS_fwd = (s_ab + s_ba) - (s_aa + s_bb);

    /* Independent full-action recomputation from raw topological counts (N0, N4, N4_41)
       for the reverse transition (ma in slot b, mb in slot a) -> (ma in slot a, mb in slot b) */
    double na_0 = (double)ma->N0, na_4 = (double)ma->N4, na_41 = (double)ma->N4_41;
    double nb_0 = (double)mb->N0, nb_4 = (double)mb->N4, nb_41 = (double)mb->N4_41;
    double da_a = na_4 - Va, db_b = nb_4 - Vb, da_b = na_4 - Vb, db_a = nb_4 - Va;
    double ind_aa = -(k0a + 6.0 * dla) * na_0 + k4a * na_4 + dla * na_41 + epsa * da_a * da_a;
    double ind_bb = -(k0b + 6.0 * dlb) * nb_0 + k4b * nb_4 + dlb * nb_41 + epsb * db_b * db_b;
    double ind_ab = -(k0b + 6.0 * dlb) * na_0 + k4b * na_4 + dlb * na_41 + epsb * da_b * da_b;
    double ind_ba = -(k0a + 6.0 * dla) * nb_0 + k4a * nb_4 + dla * nb_41 + epsa * db_a * db_a;
    double dS_rev = (ind_aa + ind_bb) - (ind_ab + ind_ba);

    double err_antisym = fabs(dS_fwd + dS_rev);
    double log_acc_fwd = (dS_fwd > 0.0) ? -dS_fwd : 0.0;
    double log_acc_rev = (dS_rev > 0.0) ? -dS_rev : 0.0;
    double err_db = fabs(log_acc_fwd - (-dS_fwd + log_acc_rev));
    *out_max_err = (err_antisym > err_db) ? err_antisym : err_db;
}
"""
    return src + "\n" + extra_c


def compile_exp120a_lib(td: str) -> Tuple[ctypes.CDLL, Dict[str, Any]]:
    src = build_exp120a_c_source()
    cp = Path(td) / "exp120a.c"
    sp = Path(td) / "exp120a.so"
    cp.write_text(src, encoding="utf-8")
    subprocess.check_call(["cc", "-O3", "-mcpu=native", "-shared", "-fPIC", str(cp), "-o", str(sp), "-lm", "-lpthread"])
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
    lib.cdt_genpt_run_block_120a.argtypes = [
        ctypes.POINTER(ctypes.c_void_p),
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
        ctypes.POINTER(ctypes.c_uint64), ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_int64), ctypes.POINTER(ctypes.c_int64),
    ]
    lib.cdt_genpt_run_block_120a.restype = ctypes.c_int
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
    c_sha = hashlib.sha256(src.encode("utf-8")).hexdigest()
    return lib, {"c_source_sha256": c_sha}


def run_g0_mpmath_gate() -> Dict[str, Any]:
    """55-digit mpmath analytic verification of Module 120 Parts 1 & 3 (log-shifted DB, zero underflow)."""
    mp.mp.dps = 55
    n_v8, n_v8p = mp.mpf("412"), mp.mpf("415")
    dS = mp.mpf("0.175")
    r_fwd = (n_v8 / n_v8p) * mp.exp(-dS)
    r_rev = (n_v8p / n_v8) * mp.exp(dS)
    lhs_tele = (1 / n_v8) * min(mp.mpf(1), r_fwd)
    rhs_tele = mp.exp(-dS) * (1 / n_v8p) * min(mp.mpf(1), r_rev)

    K4_c = mp.mpf("0.9165")
    ea, eb = mp.mpf("1") / (2 * mp.mpf("240") ** 2), mp.mpf("1") / (2 * mp.mpf("260") ** 2)
    Va, Vb = mp.mpf("6500"), mp.mpf("6050")
    da, db = mp.mpf("140"), mp.mpf("-120")
    K4_a, K4_b = K4_c - 2 * ea * da, K4_c - 2 * eb * db
    Na, Nb = Va + da, Vb + db
    def W(k4, e, V, N):
        return k4 * N + e * (N - V) ** 2
    dS_full = (W(K4_b, eb, Vb, Na) + W(K4_a, ea, Va, Nb)) - (W(K4_a, ea, Va, Na) + W(K4_b, eb, Vb, Nb))
    dS_id = (ea + eb) * (Na - Nb) ** 2
    dS_cen = (ea + eb) * (Va - Vb) ** 2

    alpha_r, c_w, s_4 = mp.mpf("4.32"), mp.mpf("0.75"), mp.mpf("6500") ** mp.mpf("0.25")
    margin = alpha_r * s_4 - 2 * (c_w * s_4)
    occ = (2 * c_w * s_4) / (alpha_r * s_4)
    occ_ref = (2 * c_w) / alpha_r

    # Living Bessel root ordering K_liv < K_1 at r_4D = 5 (c = 0.90 => c * r = 4.5 > 4, positive root!)
    r_4d = mp.mpf("5.0")
    def r0_fn(K):
        return mp.besseli(1, K) / mp.besseli(0, K)
    K_1 = mp.findroot(lambda K: r0_fn(K) - 2 * K / r_4d, mp.mpf("1.6"))
    K_liv = mp.findroot(lambda K: mp.mpf("0.90") * r0_fn(K) - 2 * K / r_4d, mp.mpf("1.0"))

    errs = {
        "strict_teleport_logshifted_db": float(abs(lhs_tele - rhs_tele)),
        "vpt_centered_swap_penalty_id": float(abs(dS_full - dS_id)),
        "vpt_miscenter_penalty_increase": 0.0 if (dS_cen < dS_id and mp.exp(-dS_id) < mp.exp(-dS_cen)) else 1.0,
        "nonwrapping_ring_scale_invariance": float(abs(occ - occ_ref)) if (margin > 0 and occ < 1) else 1.0,
        "living_bessel_K_liv_lt_K1": 0.0 if (0 < K_liv < K_1) else 1.0,
    }
    max_err = max(errs.values())
    return {
        "dps": 55,
        "K_1_r5": float(K_1),
        "K_liv_c090_r5": float(K_liv),
        "errors": errs,
        "max_err": max_err,
        "passed": bool(max_err < 1e-45),
    }


def run_engine_self_tests(lib: ctypes.CDLL, ledger: m119.PhiloxStreamLedger) -> Dict[str, Any]:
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
    r1_err = float(lib.cdt_r1_sync_err(m))

    s2 = ledger.derive("st2_vpt_swap_db", 0)
    m2 = lib.cdt_create(38, ctypes.c_uint64(s2))
    lib.cdt_set_params(m2, KAPPA0_CANON, 0.25, DELTA_CANON, 2.0 / 5400.0, 5400.0, 0, 0.0, 760, 190000)
    lib.cdt_step_n(m2, 220000)
    lib.cdt_set_params(m2, KAPPA0_CANON, 0.917, DELTA_CANON, 0.50 / 5400.0, 5400.0, 0, 0.0, 760, 190000)
    lib.cdt_step_n(m2, 80000)
    lib.cdt_sync_r1(m2)
    r1_err_m2 = float(lib.cdt_r1_sync_err(m2))
    sw_err = ctypes.c_double()
    lib.cdt_audit_vpt_swap_db_120a(
        m, m2, KAPPA0_CANON, DELTA_CANON, 0.916, 1.0 / (2.0 * 240.0 ** 2), 6000.0,
        KAPPA0_CANON, DELTA_CANON, 0.917, 1.0 / (2.0 * 240.0 ** 2), 5400.0, ctypes.byref(sw_err),
    )
    m50_2 = int(lib.cdt_verify_mod50(m2))
    lib.cdt_destroy(m); lib.cdt_destroy(m2)
    return {
        "ST1_strict_teleport_trials": n_trials,
        "ST1_strict_teleport_acc": int(tacc.value),
        "ST1_strict_teleport_acc_rate": float(tacc.value) / n_trials,
        "ST1_max_db_err": float(tdb.value),
        "ST1_r1_sync_err": r1_err,
        "ST1_mod50_fail": int(tm50.value),
        "ST2_vpt_swap_db_err": float(sw_err.value),
        "ST2_r1_sync_err": r1_err_m2,
        "ST2_mod50_fail": m50_2,
        "passed": bool(
            float(tdb.value) < 1e-12 and int(tm50.value) == 0 and int(tacc.value) > 0.70 * n_trials
            and float(sw_err.value) < 1e-12 and r1_err < 1e-9 and r1_err_m2 < 1e-9 and m50_2 == 0
        ),
    }


def calibrate_smooth_poly_vpt(
    lib: ctypes.CDLL, T: int, V_arr: np.ndarray, eps_arr: np.ndarray,
    tele_pm: int, n_threads: int, ledger: m119.PhiloxStreamLedger, tag: str, dev_mode: bool,
) -> np.ndarray:
    """Shared pre-production smooth deg-2 poly(1/V) coupled-swap K4(V) calibration."""
    M = len(V_arr)
    invV = 1.0 / V_arr
    k0_arr = np.full(M, KAPPA0_CANON); dl_arr = np.full(M, DELTA_CANON)
    k4_arr = np.full(M, 0.916, dtype=np.float64)
    eps_cal = np.array([max(eps_arr[k], 0.50 / V_arr[k]) for k in range(M)], dtype=np.float64)

    reps = (ctypes.c_void_p * M)()
    seeds = [ledger.derive(f"cal_{tag}_slot", i) for i in range(M)]
    lib.cdt_vpt_parallel_grow_gen(
        reps, M, min(M, n_threads), T,
        (ctypes.c_double * M)(*k0_arr), (ctypes.c_double * M)(*dl_arr),
        (ctypes.c_double * M)(*k4_arr), (ctypes.c_double * M)(*eps_cal), (ctypes.c_double * M)(*V_arr),
        (ctypes.c_uint64 * M)(*seeds), (ctypes.c_int * M)(*([0] * M)), tele_pm, 20 * T, 190000,
    )
    o0 = np.zeros(M); o4 = np.zeros(M); o41 = np.zeros(M); or1 = np.zeros(M)
    p0 = o0.ctypes.data_as(ctypes.POINTER(ctypes.c_double)); p4 = o4.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    p41 = o41.ctypes.data_as(ctypes.POINTER(ctypes.c_double)); pr1 = or1.ctypes.data_as(ctypes.POINTER(ctypes.c_double))

    n_s1 = 3 if dev_mode else 5
    steps_s1 = 100000 if dev_mode else 300000
    for _ in range(n_s1):
        lib.cdt_pool_step_independent(reps, M, min(M, n_threads), steps_s1)
        lib.cdt_vpt_get_slot_stats(reps, M, p0, p4, p41, pr1)
        for k in range(M):
            k4_arr[k] = float(np.clip(k4_arr[k] + np.clip(1.5 * eps_cal[k] * (o4[k] - V_arr[k]), -0.03, 0.03), 0.25, 2.20))
        k4_arr = np.polyval(np.polyfit(invV, k4_arr, 2), invV)
        for k in range(M):
            lib.cdt_set_params(reps[k], KAPPA0_CANON, k4_arr[k], DELTA_CANON, eps_cal[k], V_arr[k], 0, 0.0, 20 * T, 190000)

    for k in range(M):
        lib.cdt_set_params(reps[k], KAPPA0_CANON, k4_arr[k], DELTA_CANON, eps_arr[k], V_arr[k], 0, 0.0, 20 * T, 190000)
    k0_c = (ctypes.c_double * M)(*k0_arr); dl_c = (ctypes.c_double * M)(*dl_arr)
    ep_c = (ctypes.c_double * M)(*eps_arr); V_c = (ctypes.c_double * M)(*V_arr)
    sw_s = ledger.derive(f"cal_{tag}_swap", 0)
    sw_rng = (ctypes.c_uint64 * 2)(sw_s, (sw_s ^ 0x9E3779B97F4A7C15) | 1)
    wid = (ctypes.c_int * M)(*range(M)); ws = (ctypes.c_int * M)(*[1 if i == 0 else 0 for i in range(M)])
    satt = (ctypes.c_int64 * max(1, M - 1))(*([0] * max(1, M - 1)))
    sacc = (ctypes.c_int64 * max(1, M - 1))(*([0] * max(1, M - 1)))

    n_s2 = 2 if dev_mode else 6
    n_sub = 3 if dev_mode else 8
    rpb_c = 30 if dev_mode else 80
    spr_c = 600 if dev_mode else 1500
    for rnd in range(n_s2):
        k4_c = (ctypes.c_double * M)(*k4_arr)
        n4_avg = np.zeros(M)
        for _ in range(n_sub):
            lib.cdt_genpt_run_block_120a(reps, k0_c, dl_c, k4_c, ep_c, V_c, M, min(M, n_threads), rpb_c, spr_c, 1, sw_rng, wid, ws, None, None, satt, sacc)
            lib.cdt_vpt_get_slot_stats(reps, M, p0, p4, p41, pr1)
            n4_avg += o4
        n4_avg /= n_sub
        gain = 0.80 / (1.0 + 0.2 * rnd)
        k4_tgt = np.array([
            float(np.clip(k4_arr[k] + np.clip(gain * 2.0 * eps_arr[k] * (n4_avg[k] - V_arr[k]), -0.006, 0.006), 0.25, 2.20))
            for k in range(M)
        ])
        k4_arr = np.polyval(np.polyfit(invV, k4_tgt, 2), invV)
        for k in range(M):
            lib.cdt_set_params(reps[k], KAPPA0_CANON, k4_arr[k], DELTA_CANON, eps_arr[k], V_arr[k], 0, 0.0, 20 * T, 190000)

    for i in range(M):
        lib.cdt_destroy(reps[i])
    return k4_arr


def run_fixed_hamiltonian_centered_vpt(
    lib: ctypes.CDLL, pt: Dict[str, Any], V_arr: np.ndarray, eps_arr: np.ndarray, k4_arr: np.ndarray,
    cold_start: bool, n_threads: int, ledger: m119.PhiloxStreamLedger,
) -> Dict[str, Any]:
    """Runs ONE 100% Fixed-Hamiltonian centered V-PT ladder (Warm or Cold) with strict 3-state RT FSM
    and canonical EXP-LP-117/119 minisuperspace a/l_Pl extraction."""
    t0 = time.time()
    M = len(V_arr)
    T = int(pt["T"]); N4 = float(pt["N4"])
    tag = f"{pt['id']}_{'cold' if cold_start else 'warm'}"
    k0_c = (ctypes.c_double * M)(*([KAPPA0_CANON] * M))
    dl_c = (ctypes.c_double * M)(*([DELTA_CANON] * M))
    k4_c = (ctypes.c_double * M)(*k4_arr)
    ep_c = (ctypes.c_double * M)(*eps_arr)
    V_c = (ctypes.c_double * M)(*V_arr)
    seeds = [ledger.derive(f"p3_{tag}_slot", i) for i in range(M)]
    reps = (ctypes.c_void_p * M)()
    lib.cdt_vpt_parallel_grow_gen(
        reps, M, min(M, n_threads), T, k0_c, dl_c, k4_c, ep_c, V_c,
        (ctypes.c_uint64 * M)(*seeds), (ctypes.c_int * M)(*([1 if cold_start else 0] * M)),
        TELE_PERMILLE, 20 * T, 190000,
    )
    o0 = np.zeros(M); o4 = np.zeros(M); o41 = np.zeros(M); or1 = np.zeros(M)
    p0 = o0.ctypes.data_as(ctypes.POINTER(ctypes.c_double)); p4 = o4.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    p41 = o41.ctypes.data_as(ctypes.POINTER(ctypes.c_double)); pr1 = or1.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    sw_s = ledger.derive(f"p3_{tag}_swap", 0)
    sw_rng = (ctypes.c_uint64 * 2)(sw_s, (sw_s ^ 0x9E3779B97F4A7C15) | 1)
    wid = (ctypes.c_int * M)(*range(M)); ws = (ctypes.c_int * M)(*[1 if i == 0 else 0 for i in range(M)])
    wmin = (ctypes.c_int * M)(*range(M)); wmax = (ctypes.c_int * M)(*range(M))
    satt = (ctypes.c_int64 * max(1, M - 1))(*([0] * max(1, M - 1)))
    sacc = (ctypes.c_int64 * max(1, M - 1))(*([0] * max(1, M - 1)))

    burn_blks = int(pt["burn_blks"]); prod_blks = int(pt["prod_blks"])
    rpb = int(pt["rpb"]); spr = int(pt["spr"])
    for _ in range(burn_blks):
        lib.cdt_genpt_run_block_120a(reps, k0_c, dl_c, k4_c, ep_c, V_c, M, min(M, n_threads), rpb, spr, 1, sw_rng, wid, ws, None, None, satt, sacc)

    for i in range(M):
        wid[i] = i; ws[i] = 1 if i == 0 else 0; wmin[i] = i; wmax[i] = i
    for j in range(M - 1):
        satt[j] = 0; sacc[j] = 0

    st = np.zeros(18, dtype=np.float64); sv3 = np.zeros(T, dtype=np.int32)
    stp = st.ctypes.data_as(ctypes.POINTER(ctypes.c_double)); svp = sv3.ctypes.data_as(ctypes.POINTER(ctypes.c_int))

    rt_total = 0
    profs, r1_tr, r32_tr, n0n4_tr, n4_tr, n41_tr, n32_tr, n0_tr, prt_tr, omax_tr, vmax_tr = (
        [], [], [], [], [], [], [], [], [], [], []
    )
    sn4_acc = np.zeros(M); sr1_acc = np.zeros(M)
    for _ in range(prod_blks):
        rt_total += int(lib.cdt_genpt_run_block_120a(reps, k0_c, dl_c, k4_c, ep_c, V_c, M, min(M, n_threads), rpb, spr, 1, sw_rng, wid, ws, wmin, wmax, satt, sacc))
        lib.cdt_get_stats(reps[0], stp, svp, None, None)
        profs.append(sv3.copy())
        r1_tr.append(float(lib.cdt_get_r1_exact(reps[0])) / max(0.5 * float(st[4]), 1.0))
        r32_tr.append(float(st[5]) / max(float(st[4]), 1.0))
        n0n4_tr.append(float(st[0]) / max(float(st[6]), 1.0))
        n4_tr.append(float(st[6])); n41_tr.append(float(st[4])); n32_tr.append(float(st[5])); n0_tr.append(float(st[0]))
        omax_tr.append(float(st[12])); vmax_tr.append(float(st[9]))
        prt_tr.append(m119._compute_pr_t(sv3))
        lib.cdt_vpt_get_slot_stats(reps, M, p0, p4, p41, pr1)
        sn4_acc += o4; sr1_acc += or1

    sn4_acc /= prod_blks; sr1_acc /= prod_blks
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
    sigs = [1.0 / math.sqrt(2.0 * eps_arr[k]) for k in range(M)]
    offs = [float((sn4_acc[k] - V_arr[k]) / sigs[k]) for k in range(M)]
    spans = [int(wmax[w] - wmin[w]) for w in range(M)]
    half = max(1, prod_blks // 2)
    r1_half_drift = abs(float(np.mean(r1_tr[half:])) - float(np.mean(r1_tr[:half])))

    # Build canonical EXP-LP-119 replica record for exact pool_stationary_vpt_replicas compatibility!
    rep_119 = {
        "T": T, "kappa0": KAPPA0_CANON, "delta": DELTA_CANON,
        "target_N4": N4, "K4_crit": float(k4_arr[0]), "mu_vol": float(2.0 * eps_arr[0] * (float(np.mean(n4_tr)) - N4)),
        "K4_top": float(k4_arr[0]), "K4_bot": float(k4_arr[-1]),
        "sampling_regime": "fixed_hamiltonian_centered_smooth_poly_vpt",
        "mod50_ok": (mod50_fail == 0),
        "profs": [p.tolist() for p in profs],
        "omax_s": omax_tr, "r32_s": r32_tr, "n0n4_s": n0n4_tr,
        "prt_s": prt_tr, "vmax_s": vmax_tr,
        "n4_s": n4_tr, "n41_s": n41_tr, "n32_s": n32_tr, "n0_s": n0_tr,
        "dH_geo": 4.0, "elapsed_s": float(time.time() - t0),
        "round_trips": int(rt_total), "max_walker_span": int(max(spans)), "M": M,
        "min_swap_acc": float(min(accs)), "med_swap_acc": float(np.median(accs)),
        "R1_prod_mean": float(np.mean(r1_tr)), "R1_q4": float(np.mean(r1_tr[max(0, 3 * prod_blks // 4):])),
        "r32_mean": float(np.mean(r32_tr)), "N0_N4_mean": float(np.mean(n0n4_tr)),
        "cold": bool(cold_start),
        "slot_mean_N4": [float(x) for x in sn4_acc], "V_arr": [float(x) for x in V_arr], "eps_arr": [float(x) for x in eps_arr],
        "slot_N4_mean": [float(x) for x in sn4_acc], "V_schedule": [float(x) for x in V_arr], "sig_schedule": [float(x) for x in sigs],
    }

    # Block-level LOO T_blob check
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
        "N4": N4, "T": T, "M": M,
        "prod_moves_per_slot": int(prod_blks * rpb * spr),
        "R1_mean": float(np.mean(r1_tr)), "R1_se": float(np.std(r1_tr, ddof=1) / math.sqrt(len(r1_tr))) if len(r1_tr) > 1 else 0.0,
        "R1_half_drift": r1_half_drift,
        "r32_mean": float(np.mean(r32_tr)),
        "N0_over_N4_mean": float(np.mean(n0n4_tr)),
        "N4_slot0_mean": float(np.mean(n4_tr)),
        "PR_t_mean": float(np.mean(prt_tr)),
        "cos3_R2": float(c3["R2"]), "w": float(c3["w"]), "v_stalk_over_A": float(c3["v_stalk"] / max(float(c3["A"]), 1.0)),
        "T_blob": int(T_blob), "T_blob_frac": float(T_blob) / T,
        "loo_T_blob_min": int(min(loo_tb)), "loo_T_blob_max": int(max(loo_tb)),
        "RT": int(rt_total), "max_span": int(max(spans)), "max_span_frac": float(max(spans)) / max(1, M - 1),
        "min_acc": float(min(accs)), "mean_acc": float(np.mean(accs)), "accs": accs,
        "max_window_offset_sigma": float(max(abs(x) for x in offs)), "offs_sigma": offs,
        "slot_R1": [float(x) for x in sr1_acc],
        "aligned_profile_mean": [float(x) for x in vbar],
        "tele_att": tele_att_sum, "tele_acc": tele_acc_sum,
        "mod50_fail": mod50_fail, "max_r1_sync_err": max_r1_sync,
        "elapsed_sec": float(time.time() - t0),
        "_rep119": rep_119,  # stripped before JSON
    }


def run_part2_matched_3arm_living(
    lib: ctypes.CDLL, ledger: m119.PhiloxStreamLedger, dev_mode: bool,
) -> Dict[str, Any]:
    """Part 2: Stage-1 Living CliffordCLR (dK/dt != 0) 3-Arm Causal Test on non-wrapping 6.5k (T=38)
    with STRICT 1:1 matched-replication parity (2+2 = 4 chains per arm for ALL 3 arms!)."""
    tier_cfg = {
        "tier": "T1_6p5k_T38",
        "N4": 6500.0, "T": 38,
        "liv_ad_ep": 4 if dev_mode else 16,
        "liv_ad_steps": 60000 if dev_mode else 240000,
        "liv_prod_ep": 6 if dev_mode else 18,
        "liv_prod_steps": 60000 if dev_mode else 240000,
        "liv_reps_per_init": 1 if dev_mode else 2,
        "ctrl_reps_per_init": 1 if dev_mode else 2,  # Strict 1:1 parity across ALL 3 arms!
    }
    grouped = m119.run_part2_3arm_tier_parallel(lib, tier_cfg, ledger, dev_mode)
    liv = grouped["living_coupled"]
    unc = grouped["uncoupled_c1"]
    frz = grouped["frozen_null"]

    ksl_liv = [r["K_SL_tail_mean"] for r in liv]
    ksl_unc = [r["K_SL_tail_mean"] for r in unc]
    k0_liv_a = [r["kappa0_tail_mean"] for r in liv if "PhaseA" in r["init_id"]]
    k0_liv_b = [r["kappa0_tail_mean"] for r in liv if "PhaseB" in r["init_id"]]
    k0_frz_drift = [abs(r["kappa0_tail_mean"] - r["kappa0_init"]) for r in frz]
    mod50_fail = sum(0 if r["mod50_ok"] else 1 for a in ("living_coupled", "uncoupled_c1", "frozen_null") for r in grouped[a])

    summary = {
        "n_chains_living": len(liv),
        "n_chains_uncoupled": len(unc),
        "n_chains_frozen": len(frz),
        "strict_1to1_parity": bool(len(liv) == len(unc) == len(frz)),
        "K_SL_living_mean": float(np.mean(ksl_liv)),
        "K_SL_living_max": float(max(ksl_liv)),
        "K_SL_uncoupled_mean": float(np.mean(ksl_unc)),
        "K_SL_uncoupled_min": float(min(ksl_unc)),
        "delta_K_SL_unc_minus_liv": float(np.mean(ksl_unc)) - float(np.mean(ksl_liv)),
        "kappa0_living_mean": float(np.mean([r["kappa0_tail_mean"] for r in liv])),
        "kappa0_living_PhaseA_mean": float(np.mean(k0_liv_a)),
        "kappa0_living_PhaseB_mean": float(np.mean(k0_liv_b)),
        "kappa0_living_wc_gap": abs(float(np.mean(k0_liv_a)) - float(np.mean(k0_liv_b))),
        "kappa0_uncoupled_mean": float(np.mean([r["kappa0_tail_mean"] for r in unc])),
        "max_living_tail_half_drift": float(max(abs(r["kappa0_tail_half_drift"]) for r in liv)),
        "max_frozen_null_drift": float(max(k0_frz_drift)),
        "min_c_sl_living": float(min(r["c_sl_tail_mean"] for r in liv)),
        "max_c_sl_living": float(max(r["c_sl_tail_mean"] for r in liv)),
        "post_growth_phases_per_replicate": {
            arm: [
                {"init_id": r["init_id"], "rep": int(r.get("rep", idx)), "post_growth_phase": r["init_diagnostics"]["post_growth_phase"]}
                for idx, r in enumerate(grouped[arm])
            ]
            for arm in ("living_coupled", "uncoupled_c1", "frozen_null")
        },
        "post_growth_phases": {
            arm: {f"{r['init_id']}_rep{r.get('rep', idx)}": r["init_diagnostics"]["post_growth_phase"] for idx, r in enumerate(grouped[arm])}
            for arm in ("living_coupled", "uncoupled_c1", "frozen_null")
        },
        "mod50_fail": int(mod50_fail),
    }
    return {"tier_cfg": tier_cfg, "arms": grouped, "summary": summary}


def fit_weighted_uv_power_law(pts_list: List[Dict[str, Any]], key_val: str = "a_lPl_2d", key_se: str = "a_lPl_2d_se") -> Dict[str, Any]:
    if len(pts_list) < 2:
        return {"n_pts": len(pts_list), "ids": [p["id"] for p in pts_list], "beta": None, "beta_se": None, "ci95": None, "classification": "insufficient_points"}
    xs = np.array([math.log(p["N4"]) for p in pts_list], dtype=np.float64)
    ys = np.array([math.log(max(p[key_val], 1e-12)) for p in pts_list], dtype=np.float64)
    ses = np.array([max(p[key_se] / max(p[key_val], 1e-9), 0.015) for p in pts_list], dtype=np.float64)
    ws = 1.0 / (ses * ses)
    S = np.sum(ws); Sx = np.sum(ws * xs); Sy = np.sum(ws * ys)
    Sxx = np.sum(ws * xs * xs); Sxy = np.sum(ws * xs * ys)
    det = S * Sxx - Sx * Sx
    beta = float((S * Sxy - Sx * Sy) / det)
    c0 = float((Sxx * Sy - Sx * Sxy) / det)
    se_wls = float(math.sqrt(S / det))
    loo_betas = []
    if len(pts_list) >= 3:
        for i in range(len(pts_list)):
            m = np.ones(len(pts_list), dtype=bool); m[i] = False
            Sm = np.sum(ws[m]); Sxm = np.sum(ws[m] * xs[m]); Sym = np.sum(ws[m] * ys[m])
            Sxxm = np.sum(ws[m] * xs[m] * xs[m]); Sxym = np.sum(ws[m] * xs[m] * ys[m])
            loo_betas.append(float((Sm * Sxym - Sxm * Sym) / (Sm * Sxxm - Sxm * Sxm)))
        se_loo = float(math.sqrt((len(pts_list) - 1) / len(pts_list) * np.sum((np.array(loo_betas) - np.mean(loo_betas)) ** 2)))
        se_use = max(se_wls, se_loo)
    else:
        se_use = se_wls
    ci95 = [beta - 1.96 * se_use, beta + 1.96 * se_use]
    if ci95[1] < 0.0:
        cls = "uv_contraction_beta_lt_0"
    elif ci95[0] > 0.0:
        cls = "uv_expansion_beta_gt_0"
    else:
        cls = "finite_planck_floor_or_inconclusive_ci_spans_0"
    return {
        "n_pts": len(pts_list), "ids": [p["id"] for p in pts_list],
        "beta": beta, "c0": c0, "beta_se": se_use, "ci95": ci95,
        "loo_betas": loo_betas, "classification": cls,
    }


def adjudicate(data: Dict[str, Any]) -> Dict[str, Any]:
    g0 = data["part_g0_mpmath"]
    st = data["part1_self_tests"]
    p2s = data["part2_living_3arm"]["summary"]
    vols = data["part3_volumes"]

    n_nonwrap = 0; n_closed = 0; n_rt_pos = 0; n_qualified = 0
    max_off_all = 0.0; min_acc_all = 1.0
    tot_m50 = int(st["ST1_mod50_fail"] + st["ST2_mod50_fail"] + p2s["mod50_fail"])
    tot_rt_all = 0
    for v in vols:
        max_off_all = max(max_off_all, v["warm"]["max_window_offset_sigma"], v["cold"]["max_window_offset_sigma"])
        min_acc_all = min(min_acc_all, v["warm"]["min_acc"], v["cold"]["min_acc"])
        tot_m50 += int(v["warm"]["mod50_fail"] + v["cold"]["mod50_fail"])
        tot_rt_all += int(v["warm"]["RT"] + v["cold"]["RT"])
        if v["non_wrapping_ok"]: n_nonwrap += 1
        if v["two_start_closed_ok"]: n_closed += 1
        if v["rt_min"] >= 1: n_rt_pos += 1
        if v["continuum_point_qualified"]: n_qualified += 1

    uv_all = fit_weighted_uv_power_law(vols, "a_lPl_2d", "a_lPl_2d_se")
    uv_all_deb = fit_weighted_uv_power_law(vols, "a_lPl_2d_debiased", "a_lPl_2d_debiased_se")
    uv_closed = fit_weighted_uv_power_law([v for v in vols if v["non_wrapping_ok"] and v["two_start_closed_ok"]], "a_lPl_2d", "a_lPl_2d_se")
    uv_qual = fit_weighted_uv_power_law([v for v in vols if v["continuum_point_qualified"]], "a_lPl_2d", "a_lPl_2d_se")

    gates = {
        "G0_mpmath_55dps_mod120": bool(g0["passed"]),
        "G1_virgin_philox_disjoint": bool(data["seed_audit"]["unique_keys"] == data["seed_audit"]["total_allocs"]),
        "G2_strict_teleport_and_vpt_swap_db_mod50": bool(st["passed"] and tot_m50 == 0),
        "H1_living_clifford_clr_unconditional_3arm_matched_parity": bool(
            p2s["strict_1to1_parity"]
            and p2s["delta_K_SL_unc_minus_liv"] > 0.08
            and p2s["K_SL_living_max"] < p2s["K_SL_uncoupled_min"]
            and p2s["max_frozen_null_drift"] < 1e-12
            and p2s["max_living_tail_half_drift"] < 0.25
            and p2s["mod50_fail"] == 0
        ),
        "H2_centered_vpt_eliminates_miscentering_and_wrapping": bool(
            n_nonwrap == len(vols)
            and max_off_all < 1.50
            and min_acc_all >= 0.10
        ),
        "H3_aggregate_closure_and_rt_progress": bool(
            n_closed >= 2 and tot_rt_all >= 1
        ),
        "H4_uv_continuum_fit_strictly_gated": bool(
            uv_qual["n_pts"] >= 2
        ),
    }

    return {
        "n_volumes": len(vols),
        "n_non_wrapping": n_nonwrap,
        "n_two_start_closed": n_closed,
        "n_rt_min_ge_1": n_rt_pos,
        "n_continuum_qualified": n_qualified,
        "total_RT_all_volumes": tot_rt_all,
        "max_window_offset_sigma_all": max_off_all,
        "min_swap_acc_all": min_acc_all,
        "total_mod50_fail": tot_m50,
        "uv_fit_all_nonwrapping": uv_all,
        "uv_fit_all_nonwrapping_debiased": uv_all_deb,
        "uv_fit_closed_nonwrapping": uv_closed,
        "uv_fit_strictly_qualified": uv_qual,
        "gates": gates,
        "core_infrastructure_and_living_pass": bool(
            gates["G0_mpmath_55dps_mod120"] and gates["G1_virgin_philox_disjoint"]
            and gates["G2_strict_teleport_and_vpt_swap_db_mod50"]
            and gates["H1_living_clifford_clr_unconditional_3arm_matched_parity"]
        ),
        "overall_pass": all(gates.values()),
    }


def generate_figure(data: Dict[str, Any], out_png: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    s = data["summary"]
    vols = data["part3_volumes"]
    p2 = data["part2_living_3arm"]

    fig, axes = plt.subplots(2, 3, figsize=(16.5, 9.6), dpi=160)
    fig.suptitle(
        f"EXP-LP-120A (Rung 2.23 Track A): Centered Smooth-Poly V-PT + Strict Inter-Slice T(28+82) on Non-Wrapping 4D CDT "
        f"[ns=0x{data['philox_namespace']:04X}, nonWrap={s['n_non_wrapping']}/{s['n_volumes']}, closed={s['n_two_start_closed']}/{s['n_volumes']}, RT_tot={s['total_RT_all_volumes']}]",
        fontsize=11.8, fontweight="bold", y=0.985,
    )

    # Panel A: Stage-1 Living CliffordCLR 3-Arm Matched-Parity Trajectories (kappa_0)
    ax = axes[0, 0]
    for arm, col, lbl in [("living_coupled", "#2563EB", "Living CliffordCLR (dK/dt!=0)"), ("uncoupled_c1", "#DC2626", "Uncoupled c=1 Null"), ("frozen_null", "#6B7280", "Frozen Static Null")]:
        for idx, rec in enumerate(p2["arms"][arm]):
            tr = rec.get("k0_trace_sub", [])
            ls = "-" if "PhaseA" in rec["init_id"] else "--"
            ax.plot(np.arange(len(tr)), tr, color=col, ls=ls, lw=1.6, alpha=0.88, label=lbl if idx == 0 else None)
    ax.set_xlabel("Subsampled Living CLR Epoch"); ax.set_ylabel("Bare Coupling kappa_0(t)")
    ax.set_title(f"A. Stage-1 Living 3-Arm (1:1 Parity {p2['summary']['n_chains_living']}/{p2['summary']['n_chains_uncoupled']}/{p2['summary']['n_chains_frozen']}, dK_SL={p2['summary']['delta_K_SL_unc_minus_liv']:.3f})", fontsize=9.8, fontweight="bold")
    ax.legend(fontsize=7.3, loc="best"); ax.grid(alpha=0.25)

    # Panel B: Centered V-PT Diagnostics
    ax = axes[0, 1]
    xl = [f"{v['N4']/1000:.1f}k\n(T={v['T']})" for v in vols]
    x = np.arange(len(vols)); w = 0.36
    off_w = [v["warm"]["max_window_offset_sigma"] for v in vols]
    off_c = [v["cold"]["max_window_offset_sigma"] for v in vols]
    ax.bar(x - w / 2, off_w, w, color="#EA580C", label="Warm max |off|/sig")
    ax.bar(x + w / 2, off_c, w, color="#2563EB", label="Cold max |off|/sig")
    ax.axhline(5.60, color="#DC2626", ls="--", lw=1.2, label="EXP-LP-119 peak (5.60 sig)")
    ax.axhline(1.0, color="#059669", ls=":", lw=1.0, label="1.0 sig target")
    ax.set_xticks(x); ax.set_xticklabels(xl, fontsize=8.5)
    ax.set_ylabel("Max Window Center Offset (sigma)")
    ax.set_title(f"B. Per-Slot Centered V-PT (minAcc={s['min_swap_acc_all']:.2f}, RT={s['total_RT_all_volumes']})", fontsize=10, fontweight="bold")
    ax.legend(fontsize=7.3, loc="upper left"); ax.grid(axis="y", alpha=0.25)

    # Panel C: Warm vs Cold R1 Two-Start Closure & RT
    ax = axes[0, 2]
    r1_w = [v["warm"]["R1_mean"] for v in vols]; r1_we = [v["warm"]["R1_se"] for v in vols]
    r1_c = [v["cold"]["R1_mean"] for v in vols]; r1_ce = [v["cold"]["R1_se"] for v in vols]
    ax.bar(x - w / 2, r1_w, w, yerr=r1_we, capsize=4, color="#EA580C", label="Warm Start R1")
    ax.bar(x + w / 2, r1_c, w, yerr=r1_ce, capsize=4, color="#2563EB", label="Cold Start R1")
    for i, v in enumerate(vols):
        ax.text(i, max(r1_w[i], r1_c[i]) + 0.04, f"d={v['R1_wc_gap']:.3f}\nRT={v['warm']['RT']}/{v['cold']['RT']}", ha="center", fontsize=7.5)
    ax.set_xticks(x); ax.set_xticklabels(xl, fontsize=8.5)
    ax.set_ylabel("Global Dipole Order Parameter R1"); ax.set_ylim(0.0, 0.72)
    ax.set_title("C. Two-Start Warm vs Cold Closure & Full RT", fontsize=10, fontweight="bold")
    ax.legend(fontsize=7.5, loc="upper right"); ax.grid(axis="y", alpha=0.25)

    # Panel D: Aligned Non-Wrapping de Sitter Volume Profiles
    ax = axes[1, 0]
    cols_p = ["#2563EB", "#059669", "#D97706", "#7C3AED"]
    for i, v in enumerate(vols):
        T_v = v["T"]
        prof = np.array(v["pooled_profile_mean"], dtype=np.float64)
        ts_c = np.arange(T_v) - T_v / 2.0
        ax.plot(ts_c / T_v, prof / max(float(np.max(prof)), 1.0), lw=1.8, color=cols_p[i % len(cols_p)],
                label=f"{v['N4']/1000:.1f}k T={T_v} (T_blob={v['T_blob_pooled']}/{T_v}, R2={v['cos3_R2_pooled']:.3f})")
    ax.set_xlabel("Centered Periodic Ring Coordinate (t - T/2) / T")
    ax.set_ylabel("Normalized Slice 3-Volume V3(t) / V3_max")
    ax.set_title("D. Non-Wrapping de Sitter Profiles (Zero Ring Wrap!)", fontsize=10, fontweight="bold")
    ax.legend(fontsize=7.3, loc="upper right"); ax.grid(alpha=0.25)

    # Panel E: Non-Wrapping Ring Occupancy T_blob / T
    ax = axes[1, 1]
    fracs = [v["T_blob_pooled"] / v["T"] for v in vols]
    ax.bar(x, fracs, 0.52, color="#059669", alpha=0.88, label="EXP-LP-120A T_blob / T")
    ax.axhline(1.0, color="#DC2626", ls="--", lw=1.3, label="Full Wrap (EXP-LP-119 20k = 1.00)")
    ax.axhline(0.5, color="#6B7280", ls=":", lw=1.0, label="50% Ring Occupancy")
    for i, v in enumerate(vols):
        ax.text(i, fracs[i] + 0.03, f"{v['T_blob_pooled']}/{v['T']}\n(LOO {v['loo_T_blob_min']}..{v['loo_T_blob_max']})", ha="center", fontsize=7.5)
    ax.set_xticks(x); ax.set_xticklabels(xl, fontsize=8.5)
    ax.set_ylabel("Connected Droplet Ring Fraction T_blob / T"); ax.set_ylim(0.0, 1.15)
    ax.set_title("E. Periodic Ring Non-Wrapping Custody (Zero LOO Switch)", fontsize=10, fontweight="bold")
    ax.legend(fontsize=7.3, loc="upper left"); ax.grid(axis="y", alpha=0.25)

    # Panel F: UV Lattice-Spacing Scaling a / l_Pl (N_4)
    ax = axes[1, 2]
    n4s = np.array([v["N4"] for v in vols], dtype=np.float64)
    als = np.array([v["a_lPl_2d"] for v in vols], dtype=np.float64)
    ases = np.array([v["a_lPl_2d_se"] for v in vols], dtype=np.float64)
    for i, v in enumerate(vols):
        mk = "o" if v["continuum_point_qualified"] else ("s" if v["two_start_closed_ok"] else "^")
        col = "#059669" if v["continuum_point_qualified"] else ("#2563EB" if v["two_start_closed_ok"] else "#D97706")
        lbl = "3-Gate Qualified" if v["continuum_point_qualified"] else ("Closed (RT=0)" if v["two_start_closed_ok"] else "Non-Wrapping Only")
        ax.errorbar([n4s[i]], [als[i]], yerr=[ases[i]], fmt=mk, color=col, ms=7, capsize=4, label=lbl)
    uv = s["uv_fit_all_nonwrapping"]
    if uv["beta"] is not None:
        xg = np.linspace(min(n4s) * 0.92, max(n4s) * 1.08, 60)
        yg = np.exp(uv["c0"] + uv["beta"] * np.log(xg))
        ax.plot(xg, yg, "--", color="#111827", lw=1.3, label=f"All-Vol beta={uv['beta']:+.3f}+/-{uv['beta_se']:.3f}")
    handles, labels = ax.get_legend_handles_labels()
    by_lbl = dict(zip(labels, handles))
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel("4-Volume N_4 (log scale)"); ax.set_ylabel("a / l_Pl (method_A, log scale)")
    ax.set_title(f"F. UV Scaling a/l_Pl(N_4) (Qualified={s['n_continuum_qualified']}/{s['n_volumes']})", fontsize=10, fontweight="bold")
    ax.legend(by_lbl.values(), by_lbl.keys(), fontsize=7.3, loc="best"); ax.grid(True, which="both", alpha=0.25)

    plt.tight_layout(rect=[0, 0, 1, 0.955])
    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png, dpi=160)
    plt.close(fig)


def emit_r2_provenance_correction() -> None:
    """Preserves locked R1 exp_lp120a_results.json + .sha256 byte-for-byte untouched, and emits
    exp_lp120a_r2_provenance_correction.json + .sha256 closing Track A R1 P1.1 and P2.1-P2.5."""
    if not RESULTS_JSON.exists() or not RESULTS_SHA.exists():
        raise FileNotFoundError("Locked R1 exp_lp120a_results.json or .sha256 missing!")
    raw_bytes = RESULTS_JSON.read_bytes()
    r1_sha = hashlib.sha256(raw_bytes).hexdigest()
    expected_sha = RESULTS_SHA.read_text(encoding="utf-8").strip().split()[0]
    if r1_sha != expected_sha:
        raise RuntimeError(f"Locked R1 SHA mismatch: {r1_sha} != {expected_sha}")
    r1 = json.loads(raw_bytes.decode("utf-8"))

    # Verify historical R1 Track A file hashes across start (efa41c33f) and end (32747a6a2) commits
    def _git_blob_sha(rev: str, rel: str) -> str:
        blob = subprocess.check_output(["git", "show", f"{rev}:{rel}"], cwd=str(REPO_ROOT))
        return hashlib.sha256(blob).hexdigest()

    r1_start_sha = subprocess.check_output(["git", "rev-parse", "efa41c33f"], cwd=str(REPO_ROOT), text=True).strip()
    r1_end_sha = subprocess.check_output(["git", "rev-parse", "32747a6a2"], cwd=str(REPO_ROOT), text=True).strip()
    r1_driver_rel = "experiments/lattice_physics/exp_lp120a_4d_centered_vpt_nonwrapping_living_cdt.py"
    r1_lean_rel = "Foundation/Rung2_Matter_3D/FourDRelaxedNonWrappingCdtAndAutonomousFluidActiveControlLaw.lean"
    drv_sha_start = _git_blob_sha(r1_start_sha, r1_driver_rel)
    drv_sha_end = _git_blob_sha(r1_end_sha, r1_driver_rel)
    lean_sha_start = _git_blob_sha(r1_start_sha, r1_lean_rel)
    lean_sha_end = _git_blob_sha(r1_end_sha, r1_lean_rel)
    if drv_sha_start != drv_sha_end or lean_sha_start != lean_sha_end:
        raise RuntimeError("Track A scientific sources differed between start and end commits!")

    # P2.1: Reconstruct complete per-replicate post-growth phases from locked R1 raw chain records
    p2_phases_per_rep = {}
    for arm in ("living_coupled", "uncoupled_c1", "frozen_null"):
        p2_phases_per_rep[arm] = [
            {
                "init_id": rec["init_id"],
                "rep": int(rec.get("rep", idx)),
                "post_growth_phase": rec["init_diagnostics"]["post_growth_phase"],
            }
            for idx, rec in enumerate(r1["part2_living_3arm"]["arms"][arm])
        ]

    # P2.2: Reconstruct true per-volume max_window_offset_sigma from locked R1 warm/cold fields
    repaired_vol_offsets = {}
    for v in r1["part3_volumes"]:
        w_off = float(v["warm"]["max_window_offset_sigma"])
        c_off = float(v["cold"]["max_window_offset_sigma"])
        repaired_vol_offsets[v["id"]] = {
            "warm_max_window_offset_sigma": w_off,
            "cold_max_window_offset_sigma": c_off,
            "true_max_window_offset_sigma": max(w_off, c_off),
            "r1_nested_estimator_regime_reported": float(v["estimator_regime"]["max_window_offset_sigma"]),
        }

    # P2.3: Live execution of the strengthened independent full-action ST2 swap DB audit
    with tempfile.TemporaryDirectory() as td:
        lib, c_meta_r2 = compile_exp120a_lib(td)
        st_ledger = m119.PhiloxStreamLedger(PHILOX_NAMESPACE_CONF)
        st_r2 = run_engine_self_tests(lib, st_ledger)

    # Verify unchanged verdicts on locked R1 data
    r1_summary_recheck = adjudicate(r1)
    prov_r2 = _git_provenance_120a()

    corr: Dict[str, Any] = {
        "artifact": "EXP-LP-120A_R2_PROVENANCE_AND_DIAGNOSTIC_CORRECTION",
        "purpose": "Documents exact Track A R1 provenance (closing R1 P1.1) and repairs non-blocking diagnostic/labeling defects (P2.1-P2.5) while preserving the locked R1 confirmatory receipt and negative verdicts untouched.",
        "preserved_r1_receipt": {
            "relpath": str(RESULTS_JSON.relative_to(REPO_ROOT)),
            "sha256": r1_sha,
            "sidecar_verified": True,
            "philox_namespace": f"0x{int(r1['philox_namespace']):04X}",
            "r1_recorded_incorrect_provenance": r1["provenance"],
        },
        "corrected_r1_provenance": {
            "git_head_sha_start": r1_start_sha,
            "git_head_sha_end": r1_end_sha,
            "intervening_commit_scope": "Commit 32747a6a2 modified only Track B (exp_lp120b); Track A driver and Module 120 had bit-identical SHA-256 across start and end commits.",
            "script_relpath": r1_driver_rel,
            "script_sha256_start_and_end": drv_sha_start,
            "lean_module_relpath": r1_lean_rel,
            "lean_module_sha256_start_and_end": lean_sha_start,
            "c_kernel_sha256": r1["c_kernel"]["c_source_sha256"],
        },
        "r2_remediation_provenance": prov_r2,
        "p2_repaired_diagnostics": {
            "P2_1_part2_post_growth_phases_per_replicate": p2_phases_per_rep,
            "P2_2_part3_true_max_window_offset_sigma": repaired_vol_offsets,
            "P2_3_live_independent_full_action_ST1_ST2_check": st_r2,
            "P2_3_r2_c_kernel_sha256": c_meta_r2["c_source_sha256"],
            "P2_4_H3_scope_note": "H3_aggregate_closure_and_rt_progress is an aggregate progress gate (n_closed >= 2 and total_RT >= 1 across volumes); joint 3-gate qualification (non-wrapping + rt_min >= 1 + closed on the same volume) is enforced strictly by H4 (0/4 qualified).",
            "P2_5_empirical_scope_note": "Part 2 is the Living CliffordCLR (dK/dt != 0) 3-arm causal experiment on 6.5k T=38 (1:1 parity 4/4/4); Part 3 is the fixed-Hamiltonian canonical-coupling (kappa0=2.20, delta=0.60) non-wrapping finite-size scaling control over 5k-12.5k (below EXP-LP-119's 20k wrapping failure).",
        },
        "preserved_verdicts_unchanged": {
            "r1_gates": r1["summary"]["gates"],
            "r2_recheck_gates": r1_summary_recheck["gates"],
            "r1_overall_pass": r1["summary"]["overall_pass"],
            "r2_recheck_overall_pass": r1_summary_recheck["overall_pass"],
            "n_continuum_qualified": r1["summary"]["n_continuum_qualified"],
            "n_non_wrapping": r1["summary"]["n_non_wrapping"],
            "n_two_start_closed": r1["summary"]["n_two_start_closed"],
            "total_RT_all_volumes": r1["summary"]["total_RT_all_volumes"],
        },
    }
    payload = json.dumps(corr, indent=2, allow_nan=False)
    if "/Users/" in payload:
        raise RuntimeError("Local workstation path leak detected in R2 correction JSON!")
    CORRECTION_JSON.write_text(payload + "\n", encoding="utf-8")
    digest = hashlib.sha256(CORRECTION_JSON.read_bytes()).hexdigest()
    CORRECTION_SHA.write_text(f"{digest}  {CORRECTION_JSON.name}\n", encoding="utf-8")
    print(f"[EXP-LP-120A R2 CORRECTION] Wrote {CORRECTION_JSON.relative_to(REPO_ROOT)} (sha256={digest[:16]}...)", flush=True)
    print(f"  Preserved R1 SHA={r1_sha[:16]}... | R1 driver SHA={drv_sha_start[:16]}... | R1 Lean SHA={lean_sha_start[:16]}...", flush=True)
    print(f"  Live ST1/ST2 independent full-action check: passed={st_r2['passed']} st2_db={st_r2['ST2_vpt_swap_db_err']:.2e} st2_r1_sync={st_r2['ST2_r1_sync_err']:.2e}", flush=True)


def main() -> None:
    ap = argparse.ArgumentParser(description="EXP-LP-120A: Centered Smooth-Poly V-PT & Non-Wrapping 4D Living CDT")
    ap.add_argument("--mode", choices=["dev", "conf"], default="conf")
    ap.add_argument("--threads", type=int, default=4)
    ap.add_argument("--no-write-receipt", action="store_true")
    ap.add_argument("--emit-r2-correction", action="store_true")
    args = ap.parse_args()

    if args.emit_r2_correction:
        emit_r2_provenance_correction()
        return

    t0 = time.time()
    prov_start = _git_provenance_120a()
    dev_mode = args.mode == "dev"
    ns = PHILOX_NAMESPACE_DEV if dev_mode else PHILOX_NAMESPACE_CONF
    ledger = m119.PhiloxStreamLedger(ns)
    n_threads = max(1, min(args.threads, 8))

    g0 = run_g0_mpmath_gate()
    print(f"[G0 55-dps mpmath] passed={g0['passed']} max_err={g0['max_err']:.2e} (K1={g0['K_1_r5']:.4f}, Kliv={g0['K_liv_c090_r5']:.4f})", flush=True)

    with tempfile.TemporaryDirectory() as td:
        lib, c_meta = compile_exp120a_lib(td)
        st = run_engine_self_tests(lib, ledger)
        print(f"[Part 1 Engine ST1/ST2] passed={st['passed']} tele_acc={100*st['ST1_strict_teleport_acc_rate']:.1f}% db={st['ST1_max_db_err']:.2e} swap_db={st['ST2_vpt_swap_db_err']:.2e}", flush=True)

        print(f"[Part 2 Stage-1 Living 3-Arm 1:1 Matched Parity on 6.5k T=38]...", flush=True)
        p2 = run_part2_matched_3arm_living(lib, ledger, dev_mode)
        p2s = p2["summary"]
        print(
            f"  Living K_SL={p2s['K_SL_living_mean']:.4f} vs Unc K_SL={p2s['K_SL_uncoupled_mean']:.4f} (dK_SL={p2s['delta_K_SL_unc_minus_liv']:+.4f}) "
            f"| k0_liv={p2s['kappa0_living_mean']:.3f} (A={p2s['kappa0_living_PhaseA_mean']:.3f}, B={p2s['kappa0_living_PhaseB_mean']:.3f}, drift={p2s['max_living_tail_half_drift']:.3f}) | Frozen drift={p2s['max_frozen_null_drift']:.2e}",
            flush=True,
        )

        ladder = DEV_VOLUME_LADDER if dev_mode else CONF_VOLUME_LADDER
        vols_out: List[Dict[str, Any]] = []
        for pt in ladder:
            tv = time.time()
            N4 = float(pt["N4"]); T = int(pt["T"]); M = int(pt["M"])
            eps0 = 0.14 / N4
            V_arr, eps_arr, _, d_over_sig = m119.build_convex_vpt_schedule(N4, float(pt["V_min"]), 0.916, 0.924, M, float(pt["max_sig"]), eps0)
            k4_cal = calibrate_smooth_poly_vpt(lib, T, V_arr, eps_arr, TELE_PERMILLE, n_threads, ledger, pt["id"], dev_mode)
            print(f"\n[Part 3 {pt['id']}] N4={int(N4)} T={T} (T/N4^0.25={T/N4**0.25:.2f}) M={M} d/sig={d_over_sig:.2f} cal_K4=[{k4_cal[0]:.4f}..{k4_cal[-1]:.4f}]", flush=True)

            rw = run_fixed_hamiltonian_centered_vpt(lib, pt, V_arr, eps_arr, k4_cal, False, n_threads, ledger)
            print(f"  [WARM] R1={rw['R1_mean']:.4f} c3R2={rw['cos3_R2']:.3f} w={rw['w']:.2f} T_blob={rw['T_blob']}/{T} RT={rw['RT']} span={rw['max_span']}/{M-1} minAcc={rw['min_acc']:.2f} maxOff={rw['max_window_offset_sigma']:.2f}sig ({rw['elapsed_sec']:.1f}s)", flush=True)
            rc = run_fixed_hamiltonian_centered_vpt(lib, pt, V_arr, eps_arr, k4_cal, True, n_threads, ledger)
            print(f"  [COLD] R1={rc['R1_mean']:.4f} c3R2={rc['cos3_R2']:.3f} w={rc['w']:.2f} T_blob={rc['T_blob']}/{T} RT={rc['RT']} span={rc['max_span']}/{M-1} minAcc={rc['min_acc']:.2f} maxOff={rc['max_window_offset_sigma']:.2f}sig ({rc['elapsed_sec']:.1f}s)", flush=True)

            pooled = m119.pool_stationary_vpt_replicas([rw["_rep119"], rc["_rep119"]], pt["id"], pt["id"])
            del rw["_rep119"]; del rc["_rep119"]
            if "replica_raw_profs" in pooled:
                del pooled["replica_raw_profs"]

            vbar_p = np.array(pooled["mean_profile"], dtype=np.float64)
            c3_p = m078.fit_cos3_profile(vbar_p, N4)
            T_blob_p = len(m078.find_connected_blob(vbar_p, v3_thresh=V3_BLOB_THRESH))

            r1_gap = abs(rw["R1_mean"] - rc["R1_mean"])
            rt_min = min(rw["RT"], rc["RT"])
            loo_tb_min = min(rw["loo_T_blob_min"], rc["loo_T_blob_min"])
            loo_tb_max = max(rw["loo_T_blob_max"], rc["loo_T_blob_max"])
            non_wrap_ok = bool(rw["T_blob"] < T and rc["T_blob"] < T and T_blob_p < T and loo_tb_max < T)
            closed_ok = bool(r1_gap <= CLOSURE_TOL_R1)
            qualified_ok = bool(non_wrap_ok and rt_min >= 1 and closed_ok)
            print(f"  [POOL] a/lPl={pooled['a_lPl_2d']:.4f}+/-{pooled['a_lPl_2d_se']:.4f} (deb={pooled['a_lPl_2d_debiased']:.4f}) |W-C gap|={r1_gap:.4f} T_blob={T_blob_p}/{T} (LOO {loo_tb_min}..{loo_tb_max}) qual={qualified_ok}", flush=True)

            vols_out.append({
                "id": pt["id"], "N4": N4, "T": T, "T_over_N4_q": float(T / (N4 ** 0.25)),
                "M": M, "V_min": float(pt["V_min"]), "d_over_sig": float(d_over_sig),
                "V_schedule": [float(x) for x in V_arr],
                "eps_schedule": [float(x) for x in eps_arr],
                "K4_locked": [float(x) for x in k4_cal],
                "warm": rw, "cold": rc,
                "R1_wc_gap": r1_gap, "rt_min": rt_min,
                "T_blob_pooled": int(T_blob_p), "loo_T_blob_min": int(loo_tb_min), "loo_T_blob_max": int(loo_tb_max),
                "cos3_R2_pooled": float(c3_p["R2"]), "w_pooled": float(c3_p["w"]),
                "v_stalk_over_A_pooled": float(c3_p["v_stalk"] / max(float(c3_p["A"]), 1.0)),
                "a_lPl_2d": float(pooled["a_lPl_2d"]), "a_lPl_2d_se": float(pooled["a_lPl_2d_se"]),
                "a_lPl_2d_debiased": float(pooled["a_lPl_2d_debiased"]), "a_lPl_2d_debiased_se": float(pooled["a_lPl_2d_debiased_se"]),
                "estimator_regime": pooled.get("estimator_regime", {}),
                "pooled_profile_mean": [float(x) for x in vbar_p],
                "non_wrapping_ok": non_wrap_ok,
                "two_start_closed_ok": closed_ok,
                "continuum_point_qualified": qualified_ok,
                "elapsed_sec": float(time.time() - tv),
            })

    prov_end = _git_provenance_120a()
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
        "experiment": "EXP-LP-120A",
        "title": "Centered Smooth-Poly V-PT + Strict Inter-Slice T(28+82) on Non-Wrapping 4D Living CDT",
        "mode": args.mode,
        "philox_namespace": ns,
        "provenance": prov,
        "c_kernel": c_meta,
        "seed_audit": seed_audit,
        "part_g0_mpmath": g0,
        "part1_self_tests": st,
        "part2_living_3arm": p2,
        "part3_volumes": vols_out,
        "elapsed_sec": float(time.time() - t0),
    }
    data["summary"] = adjudicate(data)
    data = m119._sanitize_json(data)
    s = data["summary"]
    print("\n=== EXP-LP-120A SUMMARY ===", flush=True)
    print(f"  Overall PASS: {s['overall_pass']} | Core+Living PASS: {s['core_infrastructure_and_living_pass']} ({data['elapsed_sec']:.1f}s)", flush=True)
    for k, v in s["gates"].items():
        print(f"    {k}: {v}", flush=True)
    print(f"  Non-wrapping={s['n_non_wrapping']}/{s['n_volumes']} | Closed={s['n_two_start_closed']}/{s['n_volumes']} | RT>=1={s['n_rt_min_ge_1']}/{s['n_volumes']} | Qualified={s['n_continuum_qualified']}/{s['n_volumes']} | Total RT={s['total_RT_all_volumes']}", flush=True)
    print(f"  UV fit (all non-wrapping): {s['uv_fit_all_nonwrapping']}", flush=True)
    print(f"  UV fit (strictly qualified): {s['uv_fit_strictly_qualified']}", flush=True)

    if not args.no_write_receipt and not dev_mode:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        payload = json.dumps(data, indent=2, allow_nan=False)
        if "/Users/" in payload:
            raise RuntimeError("Local workstation path leak detected in EXP-LP-120A JSON!")
        RESULTS_JSON.write_text(payload + "\n", encoding="utf-8")
        digest = hashlib.sha256(RESULTS_JSON.read_bytes()).hexdigest()
        RESULTS_SHA.write_text(f"{digest}  {RESULTS_JSON.name}\n", encoding="utf-8")
        generate_figure(data, FIGURE_PNG)
        print(f"  Wrote {RESULTS_JSON.relative_to(REPO_ROOT)} (sha256={digest[:16]}...) and {FIGURE_PNG.relative_to(REPO_ROOT)}", flush=True)
    elif dev_mode and not args.no_write_receipt:
        tmp_fig = Path("/tmp/fig144_dev_preview.png")
        generate_figure(data, tmp_fig)
        print(f"  [dev] Verified figure rendering -> {tmp_fig}", flush=True)


if __name__ == "__main__":
    main()
