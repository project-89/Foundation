"""
Calibration, Algebraic Verification, Real-Batch Trained Gradchecks, and Timing Benchmark
STRICTLY on dev seed 101 ONLY (never touches fresh seeds!).
"""
from __future__ import annotations

import os
import sys
import time

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/nonabelian_so4_centerpiece"
os.makedirs(os.path.join(OUT_ROOT, ".numba_cache"), exist_ok=True)
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["NUMBA_CACHE_DIR"] = os.path.join(OUT_ROOT, ".numba_cache")
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

sys.path.insert(0, OUT_ROOT)

import numpy as np  # noqa: E402
from ep_centerpiece import (  # noqa: E402
    CenterpieceTransportEP,
    FACTORIAL_READOUTS,
    FACTORIAL_TRANSPORTS,
    PROD_BETA,
    PROD_FREE_STEPS,
    PROD_NUDGE_STEPS,
    PROD_TOL,
    cell_name,
    cmat2_to_mat4,
    compute_homomorphism_diagnostics,
    polar_retract_so4,
    q_normalize,
    quat_to_mat4,
    random_haar_so4,
    random_haar_u2,
    run_ep_gradcheck_on_model,
)
from group_tasks import (  # noqa: E402
    BinaryRewardOracle,
    make_d4_table,
    make_q8_table,
    make_shared_codebook,
    make_stratified_nonabelian_splits,
    make_z4xz2_table,
)


def verify_algebra() -> None:
    rng = np.random.default_rng(12345)
    # 1. Nesting SU2 < U2 < SO4 < M4(R) and exact Gram factors
    q = q_normalize(rng.standard_normal((10, 4)))
    Mq = quat_to_mat4(q)
    assert np.allclose(Mq @ np.swapaxes(Mq, -2, -1), np.eye(4), atol=1e-12)
    assert np.allclose(np.linalg.det(Mq), 1.0, atol=1e-12)
    # Gram factor for quat_to_mat4 == 4.0
    q_raw = rng.standard_normal((10, 4))
    assert np.allclose(np.sum(quat_to_mat4(q_raw) ** 2, axis=(-2, -1)), 4.0 * np.sum(q_raw ** 2, axis=-1), atol=1e-12)

    A = random_haar_u2(rng, (10,))
    Ma = cmat2_to_mat4(A)
    assert np.allclose(Ma @ np.swapaxes(Ma, -2, -1), np.eye(4), atol=1e-12)
    assert np.allclose(np.linalg.det(Ma), 1.0, atol=1e-12)
    A_raw = rng.standard_normal((10, 2, 2)) + 1j * rng.standard_normal((10, 2, 2))
    assert np.allclose(np.sum(cmat2_to_mat4(A_raw) ** 2, axis=(-2, -1)), 2.0 * np.sum(np.abs(A_raw) ** 2, axis=(-2, -1)), atol=1e-12)

    S = random_haar_so4(rng, (20,))
    assert np.allclose(S @ np.swapaxes(S, -2, -1), np.eye(4), atol=1e-12)
    assert np.allclose(np.linalg.det(S), 1.0, atol=1e-12)
    # Polar retraction onto SO(4) even for negative-det perturbations
    Y_neg = S.copy()
    Y_neg[:, :, -1] *= -1.0
    R_so4 = polar_retract_so4(Y_neg)
    assert np.allclose(R_so4 @ np.swapaxes(R_so4, -2, -1), np.eye(4), atol=1e-12)
    assert np.allclose(np.linalg.det(R_so4), 1.0, atol=1e-12)

    # 2. Verify exact gauge-invariant homomorphism residual on gauged faithful Q8 anti-rep & D4 anti-rep!
    q8 = make_q8_table()
    d4 = make_d4_table()
    _ = make_z4xz2_table()
    codes = make_shared_codebook(101)
    m_so4 = CenterpieceTransportEP("SO4", "R_lin", codes, seed=1)
    # Right-regular Q8 anti-homomorphism: q_bar maps g -> L(g^{-1}) so R(h) R(g) = L(h^{-1}) L(g^{-1}) = L((gh)^{-1}) = R(gh)
    q8_quats = np.array([
        [1,0,0,0], [-1,0,0,0], [0,1,0,0], [0,-1,0,0],
        [0,0,1,0], [0,0,-1,0], [0,0,0,1], [0,0,0,-1],
    ], dtype=np.float64)
    q8_inv = q8_quats.copy()
    q8_inv[:, 1:] *= -1.0
    B_g = random_haar_so4(rng, (4,))
    A_g = random_haar_so4(rng, (4,))
    for c in range(4):
        for g in range(8):
            m_so4.R[g, c] = B_g[c] @ quat_to_mat4(q8_inv[g]) @ A_g[c].T
    diag_q8 = compute_homomorphism_diagnostics(m_so4, q8, "Q8")
    assert diag_q8["orth_gauge_anti_res_mean"] < 1e-12, diag_q8
    assert diag_q8["opt_gauge_rel_anti_res_mean"] < 1e-12, diag_q8
    assert abs(diag_q8["commutator_norm_mean"] - 1.5) < 1e-12, diag_q8
    assert abs(diag_q8["center_trace_mean"] - (-1.0)) < 1e-12, diag_q8

    # Also test faithful D4 rep (rho \oplus rho) in SO(4) under random invertible gauge for R4!
    m_r4 = CenterpieceTransportEP("R4", "R_lin", codes, seed=2)
    r_mat = np.array([[0.0, -1.0], [1.0, 0.0]])
    s_mat = np.array([[1.0, 0.0], [0.0, -1.0]])
    d4_rho = []
    for a in range(8):
        f, k = a // 4, a % 4
        # Anti-homomorphism: rho(s^f r^k) = (r^{-k}) (s^f) so rho(h) rho(g) = rho(gh)
        # Wait: (s^f1 r^k1)(s^f2 r^k2). Let's take inverse in D4: (s^f r^k)^{-1}
        inv_a = int(np.where(d4[a] == 0)[0][0])
        fi, ki = inv_a // 4, inv_a % 4
        M2 = (s_mat if fi else np.eye(2)) @ np.linalg.matrix_power(r_mat, ki)
        M4 = np.block([[M2, np.zeros((2, 2))], [np.zeros((2, 2)), M2]])
        d4_rho.append(M4)
    for c in range(4):
        B_gl = rng.standard_normal((4, 4)) + 2.0 * np.eye(4)
        A_gl = rng.standard_normal((4, 4)) + 2.0 * np.eye(4)
        for g in range(8):
            m_r4.R[g, c] = B_gl @ d4_rho[g] @ np.linalg.inv(A_gl)
    diag_d4 = compute_homomorphism_diagnostics(m_r4, d4, "D4")
    assert diag_d4["opt_gauge_rel_anti_res_mean"] < 1e-11, diag_d4
    assert abs(diag_d4["center_trace_mean"] - (-1.0)) < 1e-11, diag_d4
    print("ALGEBRA & GAUGE-INVARIANT HOMOMORPHISM VERIFICATION: ALL PASSED EXACTLY!", flush=True)


def run_calib_and_timing() -> None:
    q8 = make_q8_table()
    splits = make_stratified_nonabelian_splits(q8, "Q8", seed=101, n_8pair=1, n_12pair=1)
    sp12 = splits[1]
    assert sp12["split_type"] == "12-pair"
    tr = sp12["train_pairs"]
    ho = sp12["heldout_pairs"]
    codes = make_shared_codebook(101)

    all_cells = [(t, r) for t in FACTORIAL_TRANSPORTS for r in FACTORIAL_READOUTS] + [("U1", "U1_lin")]

    # Warm up Numba
    for t, r in [("SU2", "H_lin"), ("U1", "U1_lin")]:
        m = CenterpieceTransportEP(t, r, codes, seed=1)
        m.relax(np.array([0, 1]), np.array([2, 3]), max_steps=5)

    print(f"\n=== Calibration & Timing on Dev Seed 101 (12-pair Q8, beta={PROD_BETA}, tol={PROD_TOL}) ===", flush=True)
    # Test ambient-metric Gram-normalized LR (note: SU2 old lr_op=1.4 -> ambient ~3.0-4.0; old lr_W=0.14 on H_lin -> ambient 0.56)
    tot_ep_time = 0.0
    min_trained_cos = 1.0
    for transport, readout in all_cells:
        cname = cell_name(transport, readout)
        # Init gradchecks
        m_init = CenterpieceTransportEP(transport, readout, codes, seed=42, w_init_scale=0.25)
        gc_id = run_ep_gradcheck_on_model(m_init, regime="ideal", checkpoint_label="init", n_dirs=10, seed=42)
        gc_pr = run_ep_gradcheck_on_model(m_init, regime="finite_beta_prod", checkpoint_label="init", n_dirs=10, seed=42)
        init_id_cos = min(v["cosine"] for v in gc_id["blocks"].values())
        init_pr_cos = min(v["cosine"] for v in gc_pr["blocks"].values())

        # Train 600 sweeps on 12-pair Q8 (dev seed 101) and run REAL-BATCH gradcheck at sweep 200 and 600!
        oracle = BinaryRewardOracle(q8)
        m = CenterpieceTransportEP(transport, readout, codes, seed=101001, beta=PROD_BETA)
        lr_W = 0.30 if transport != "U1" else 0.12
        lr_op = 2.0 if transport in ("SU2", "SO4", "U2") else (0.9 if transport == "R4" else 1.4)
        wd_W = 0.02 if transport != "U1" else 0.08
        wd_op = 0.03 if transport == "R4" else 0.0

        t0 = time.time()
        gc_200_cos = None
        for sw in range(1, 601):
            m.learn_step(tr[:, 0], tr[:, 1], oracle, lr_W=lr_W, lr_op=lr_op, wd_W=wd_W, wd_op=wd_op)
            if sw == 200:
                # Real training batch gradcheck at mid-training
                _, _, o0, _, _ = m.relax(tr[:, 0], tr[:, 1], beta=0.0, max_steps=PROD_FREE_STEPS, tol=PROD_TOL)
                ch = m.sample_actions(o0)
                rw = (ch == q8[tr[:, 0], tr[:, 1]]).astype(np.int64)
                gc200 = run_ep_gradcheck_on_model(
                    m, regime="finite_beta_prod", checkpoint_label="sw200_real",
                    n_dirs=10, seed=200, batch=(tr[:, 0], tr[:, 1], ch, rw),
                )
                gc_200_cos = min(v["cosine"] for v in gc200["blocks"].values())
        ep_t = time.time() - t0
        tot_ep_time += ep_t

        # Real training batch gradcheck at sweep 600
        _, _, o0, _, _ = m.relax(tr[:, 0], tr[:, 1], beta=0.0, max_steps=PROD_FREE_STEPS, tol=PROD_TOL)
        ch = m.sample_actions(o0)
        rw = (ch == q8[tr[:, 0], tr[:, 1]]).astype(np.int64)
        gc600 = run_ep_gradcheck_on_model(
            m, regime="finite_beta_prod", checkpoint_label="sw600_real",
            n_dirs=10, seed=600, batch=(tr[:, 0], tr[:, 1], ch, rw),
        )
        gc_600_cos = min(v["cosine"] for v in gc600["blocks"].values())
        gc_600_rel = max(v["rel_err"] for v in gc600["blocks"].values())
        min_trained_cos = min(min_trained_cos, init_pr_cos, gc_200_cos, gc_600_cos)

        p_tr = m.predict(tr[:, 0], tr[:, 1])
        p_ho = m.predict(ho[:, 0], ho[:, 1])
        tr_acc, _, _ = oracle.evaluate_accuracy(tr[:, 0], tr[:, 1], p_tr)
        ho_acc, _, _ = oracle.evaluate_accuracy(ho[:, 0], ho[:, 1], p_ho)
        hom = compute_homomorphism_diagnostics(m, q8, "Q8")
        print(
            f"  {cname:11s} | t={ep_t:5.2f}s | init_id={init_id_cos:.6f} init_pr={init_pr_cos:.5f} "
            f"sw200_pr={gc_200_cos:.5f} sw600_pr={gc_600_cos:.5f} (rel={gc_600_rel:.3f}) | "
            f"fstep={np.median(m.free_steps_log):5.0f} nstep={np.median(m.nudge_steps_log):5.0f} "
            f"eres={max(m.eval_res_log):.1e} | tr={tr_acc:.2f} ho12={ho_acc:.3f} | "
            f"opt_anti={hom['opt_gauge_rel_anti_res_mean']:.3f} ztr={hom['center_trace_mean']:+.2f}",
            flush=True,
        )

    # Estimate fresh run wall-clock time on 2 workers:
    # Per seed per cell: 4 (Q8) + 4 (D4) + 2 (Z4xZ2) + 1 (rand) = 11 episodes
    # Across 9 cells: 11 * tot_ep_time total CPU-sec per seed -> on 2 workers: 5.5 * tot_ep_time wall-sec per seed
    per_seed_wall = 5.5 * tot_ep_time
    print(f"\nMin finite-beta cos across ALL 9 cells (init, sw200, sw600): {min_trained_cos:.5f}", flush=True)
    print(f"Sum of 1-episode times across 9 cells: {tot_ep_time:.1f}s (includes sw200 gradcheck overhead)", flush=True)
    print(f"Estimated wall-clock on 2 workers: n=15 -> {15 * per_seed_wall / 60:.1f} min | n=20 -> {20 * per_seed_wall / 60:.1f} min", flush=True)


if __name__ == "__main__":
    verify_algebra()
    run_calib_and_timing()
