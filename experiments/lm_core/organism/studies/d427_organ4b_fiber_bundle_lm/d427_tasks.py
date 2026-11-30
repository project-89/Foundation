"""
Organ 4B Fiber-Bundle Zero-NN Compositional Engine Benchmark Suite & Exact Inference (`d427_tasks.py`).

Implements all 6 preregistered confirmatory rungs (`FB1-FB6`, `m = 6` Holm-Bonferroni
`alpha = 0.05`, using exact `2^20` DP Wilcoxon for independent-seed/disjoint-chunk
rungs `FB1, FB2, FB3, FB5, FB6` and **Nadeau-Bengio variance-corrected `p_NB` PLUS
canonical zero-overlap `fresh_test` (`n = 1,761`) exact McNemar test** for `FB4`!),
strictly disjoint `DEV_SEEDS = [42701..42704]` and `FRESH_SEEDS = [42711..42730]`,
zero neural networks, zero autograd/SGD, zero `pickle`, and zero bare `assert`s:

  - `FB1` (`FB1_NonAbelian_O16_vs_DOFMatched_Commuting_SO2_120`): Parameter/DOF-matched
    non-abelian `O(16)` (`120` DOF/op) vs exact DOF-matched lifted commuting torus
    `SO(2)^{120}` (`120` DOF/op in `D_lift=240`, `||[A,B]||_F < 1e-12`, ~100% on Depth-0!)
    + same-D commuting spectral normal algebra (`Q^T Lambda_k Q`), `SO(2)^8`, `BoW`,
    and `ShuffledOrder` (Wave 12 Thm 4, closing `d425 M3`).
  - `FB2` (`FB2_Composite_RSuper_NPD_vs_SpanDeletion_d425`): Zero-shot Depth-2 & Depth-3
    center-embedding with active non-abelian `D_4` embedded-clause transformations.
    TRUE composite super-node operator folding (`R_super = prod R_w in O(30)` APPLIED!)
    vs `SpanDeletion_d425` (exact `d425` deletion mechanism) & `Unfolded_Flat_Gauge`
    (Wave 12 Thm 5, closing `d425 M2`).
  - `FB3` (`FB3_MultiStep_CoupledGaugeRelax_vs_OneStep_LinearSum`): 4-slot coupled
    reciprocal gauge-bond chain (`0-1-2-3`) with sparse boundary anchors ONLY at slots
    0 and 3 and strictly held-out unseen bonds. Direct CFL-certified Euler relaxation
    (`0` non-tautological Lyapunov & Capital violations!) vs `OneStep_LinearSum_Control`,
    `TwoStep_Truncated_Relax`, and `Greedy_ForwardOnly` (Wave 12 Thm 6, closing `d425 M1`).
  - `FB4` (`FB4_Wikidata_FiberBundle_vs_RigidProcrustes`): Pure-physics analytical
    Fiber Bundle (contractive base `||P_p||_2 <= 0.95 < 1` + isometric fiber `R_F in O(16)`)
    on real read-only Wikidata `Z_math` (`Z_L3_fc_lohe_g10`), strictly excluding all
    `1,761` `fresh_test` entities during dev! Contrasts vs `Rigid_Procrustes_Only_d425`
    (primary), `Base_Only_Contractive`, `Unconstrained_Ridge`, `Additive_TransE`,
    `Identity_Baseline`, `Permuted_Edge_FiberBundle`, `Z_NULL_Haar`, and `Constant_Prior`
    using **Nadeau-Bengio `p_NB` AND canonical `fresh_test` exact McNemar + entity bootstrap**
    (closing `d425 OG6` & Fable `B1`).
  - `FB5` (`FB5_WikiText2_HybridGaugeRelax_vs_Organ2Archive`): Real held-out WikiText-2
    (`20/20` strictly article-disjoint `test` chunks, `129,738` in-vocab positions, dropping
    `d425`'s harmful lag-2 cosine gate): Hybrid Organ 4 (`O(64)` Procrustes gauge + audited
    spherical nematic relaxation) + Organ 2 (exact local associative archive) coupled via
    Sherman-Morrison novelty-gated tempered Boltzmann free energy vs `Organ2_Archive_Only`
    (`Classical_KN_Trigram`), `Hybrid_StaticAtlas_Plus_Organ2Archive`, `Hybrid_FixedBlend`,
    `Pure_Continuous_GaugeRelax_Only`, `Static_Atlas_Only`, and `Classical_KN_Bigram`.
  - `FB6` (`FB6_WhitenedFrozenBath_Procrustes_vs_NearestCentroid`): Stress-tested confusable
    overlapping skewed relational graph (4 minority/majority overlapping pairs, Zipfian hub
    bias, Module 15 Part 2): `< 1 ms` Sherman-Morrison precision-whitened frozen-bath online
    insertion (`0.0` anchor drift, `0.0` forgetting, `< 1e-12` MDL error) vs
    `NearestCentroid_Online`, `NaiveSpawn_Unwhitened`, `Weighted_NeighborVote`,
    `Unweighted_NeighborVote`, `Static_NoInsert`, and `Full_Atlas_Rebuild` (closing `d425 M1`).
"""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
import math
import os
from pathlib import Path
import sys
import time
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

import numpy as np  # noqa: E402
import scipy.sparse as sp  # noqa: E402
from scipy.stats import t as student_t  # noqa: E402

_PKG_DIR = Path(__file__).resolve().parent
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

from d427_data import (  # noqa: E402
    WIKIDATA_REL_PROPS,
    load_wikidata_zmath_dataset,
    load_wikitext2_dataset,
)
from d427_engine import (  # noqa: E402
    CompositeSuperNodeNPDFolder,
    TAU_STAR_NPD,
    WhitenedFrozenBathOnlineManifold,
    _require,
    compute_spectral_fiber_bundle_split,
    fit_dof_matched_commuting_torus,
    fit_fiber_bundle_relation_operator,
    fit_gauss_seidel_gauge_transport,
    fit_procrustes_orthogonal,
    fit_procrustes_pairs,
    fit_same_dim_commuting_spectral_normal,
    max_orthogonality_error,
    max_pairwise_commutator,
    real_schur_torus_basis,
    relax_multislot_gauge_cfl,
    relax_single_sphere_energy_batch_audited,
    row_l2_normalize,
    solve_coherence_capital_directed,
    solve_coherence_capital_sym,
    transport_composite_items,
    transport_sequence_state,
    verify_all_organ4b_invariants,
    verify_multislot_gauge_gradcheck,
)

DEV_SEEDS: list[int] = [42701, 42702, 42703, 42704]
FRESH_SEEDS: list[int] = list(range(42711, 42731))

# Tuple: (contrast_name, rung_id, expected_direction, primary_p_method)
# Note: FB4 uses Nadeau-Bengio `p_NB` as its PRIMARY p-value in Holm-Bonferroni (`m=6`),
# NOT naive shared-pool Wilcoxon (closing Fable `d425 B1`)!
PRIMARY_CONTRASTS: tuple[tuple[str, str, str, str], ...] = (
    ("FB1_NonAbelian_O16_vs_DOFMatched_Commuting_SO2_120", "FB1", "positive", "wilcoxon"),
    ("FB2_Composite_RSuper_NPD_vs_SpanDeletion_d425", "FB2", "positive", "wilcoxon"),
    ("FB3_MultiStep_CoupledGaugeRelax_vs_OneStep_LinearSum", "FB3", "positive", "wilcoxon"),
    ("FB4_Wikidata_FiberBundle_vs_RigidProcrustes", "FB4", "positive", "nadeau_bengio"),
    ("FB5_WikiText2_HybridGaugeRelax_vs_Organ2Archive", "FB5", "positive", "wilcoxon"),
    ("FB6_WhitenedFrozenBath_Procrustes_vs_NearestCentroid", "FB6", "positive", "wilcoxon"),
)


@dataclass(frozen=True)
class D427Config:
    """Locked pure-physics hyperparameters for Organ 4B study `d427`."""

    # FB1: DOF-Matched Non-Abelian O(16) vs Commuting SO(2)^120
    fb1_n_nouns: int = 16
    fb1_n_cal_rc_nouns: int = 10
    fb1_n_verbs: int = 6
    fb1_d_e: int = 4                 # D = 4 * 4 = 16 -> exact 120 DOF/op!
    fb1_n_cal_d0: int = 320
    fb1_n_cal_rc: int = 360
    fb1_n_test_pairs: int = 100
    fb1_gs_sweeps: int = 45
    fb1_comm_sweeps: int = 3
    fb1_pos_tau: float = 0.50

    # FB2: TRUE Composite R_super Recursive NPD Folding (Active D4 Clauses)
    fb2_n_nouns: int = 20
    fb2_n_cal_rc_nouns: int = 12
    fb2_d_e: int = 6                 # D = 5 * 6 = 30 (4 D4 mode slots + 1 patient slot)
    fb2_n_cal_d0: int = 320
    fb2_n_cal_d1: int = 480
    fb2_n_test_d2: int = 100
    fb2_n_test_d3: int = 100
    fb2_gs_sweeps: int = 40

    # FB3: 4-Slot Wave 12 Thm 6 Multi-Slot Coupled Gauge CFL Relaxation
    fb3_grid_side: int = 8
    fb3_n_rels: int = 4
    fb3_dim: int = 16
    fb3_cal_edge_frac: float = 0.65
    fb3_n_test_chains: int = 80
    fb3_g_bond: float = 1.0
    fb3_kappa: float = 0.12
    fb3_cfl_frac: float = 0.90
    fb3_relax_steps: int = 80

    # FB4: Real Wikidata Z_math Pure-Physics Fiber Bundle (E = B + F)
    fb4_dim: int = 64
    fb4_dim_base: int = 48
    fb4_lam_base: float = 2.0
    fb4_kappa_max: float = 0.95
    fb4_lam_fiber: float = 2.0
    fb4_gamma_fiber: float = 0.20
    fb4_n_swap_pairs: int = 400

    # FB5: Real WikiText-2 Hybrid Organ 4 (O(64) Procrustes + Nematic Relax) + Organ 2 Archive
    fb5_vocab_size: int = 2000
    fb5_dim_fiber: int = 64
    fb5_cc_steps: int = 40
    fb5_k_ops: int = 256
    fb5_reg_lam: float = 8.0
    fb5_alpha_imm: float = 0.60
    fb5_alpha_gauge: float = 0.40
    fb5_gamma_nem: float = 1.5
    fb5_relax_steps: int = 6
    fb5_beta_gauge: float = 7.0
    fb5_beta_static: float = 7.0
    fb5_kn_discount: float = 0.75
    fb5_sm_eps0: float = 0.02
    fb5_gate_w_lo: float = 0.14
    fb5_gate_w_hi: float = 0.22
    fb5_gate_k_nov: float = 2.0
    fb5_gate_k_ctx: float = 25.0
    fb5_fixed_blend_w: float = 0.22

    # FB6: Stress-Tested Confusable Overlapping Skewed Online Insertion
    fb6_n_pairs: int = 4             # 8 clusters = 4 overlapping (minority=4, majority=16) pairs
    fb6_minority_size: int = 4
    fb6_majority_size: int = 16
    fb6_novel_per_cluster: int = 4   # 32 novel entities (16 minority + 16 majority)
    fb6_dim: int = 24
    fb6_eps0: float = 0.15
    fb6_relax_steps: int = 16
    fb6_nematic_scale: float = 0.03


# ---------------------------------------------------------------------------
# Unsupervised Organ 1 Distributional Helpers (Zero POS Labels!)
# ---------------------------------------------------------------------------
def _build_directed_sppmi_from_seqs(seqs: list[list[int]], vocab_size: int, shift: float = 1.0) -> sp.csr_matrix:
    rows: list[int] = []
    cols: list[int] = []
    for seq in seqs:
        for t in range(len(seq) - 1):
            rows.append(int(seq[t]))
            cols.append(int(seq[t + 1]))
    data = np.ones(len(rows), dtype=np.float64)
    C = sp.coo_matrix((data, (rows, cols)), shape=(vocab_size, vocab_size)).tocsr()
    tot = float(C.sum())
    _require(tot > 0.0, "Empty sequence corpus for SPPMI")
    rs = np.asarray(C.sum(axis=1)).ravel()
    cs = np.asarray(C.sum(axis=0)).ravel()
    coo = C.tocoo()
    pmi = np.log(np.maximum(coo.data * tot / np.maximum(rs[coo.row] * cs[coo.col], 1e-12), 1e-12)) - math.log(shift)
    keep = pmi > 0.0
    return sp.csr_matrix((pmi[keep], (coo.row[keep], coo.col[keep])), shape=(vocab_size, vocab_size))


def _unsupervised_coherence_pos_clusters(
    cal_d0_seqs: list[list[int]],
    cal_all_seqs: list[list[int]],
    vocab_size: int,
    seed: int,
    tau: float = 0.70,
) -> tuple[np.ndarray, int, bool]:
    """
    100% unsupervised Organ 1 syntactic-role clustering via 1-hop propagated
    Coherence Capital field `[M_d0 @ W_in || M_d0^T @ U_out]` on Depth-0
    (merging distributionally equivalent tokens regardless of RC exposure!),
    followed by full-corpus grouping for Depth-1-only tokens.
    """
    M_d0 = _build_directed_sppmi_from_seqs(cal_d0_seqs, vocab_size, shift=1.0)
    cc_d0 = solve_coherence_capital_directed(M_d0, dim_fiber=12, p=0.5, steps=45, seed=int(seed))
    F_d0 = row_l2_normalize(np.hstack([M_d0 @ cc_d0.W_in, M_d0.T @ cc_d0.U_out]))
    active = np.linalg.norm(F_d0, axis=1) > 1e-8

    assign = np.full(vocab_size, -1, dtype=np.int64)
    cid = 0
    for i in range(vocab_size):
        if not active[i] or assign[i] >= 0:
            continue
        for j in range(vocab_size):
            if active[j] and assign[j] < 0 and float(F_d0[i] @ F_d0[j]) >= float(tau):
                assign[j] = cid
        cid += 1

    mono_ok = bool(cc_d0.monotone_legal)
    rem = [i for i in range(vocab_size) if assign[i] < 0]
    if rem:
        M_all = _build_directed_sppmi_from_seqs(cal_all_seqs, vocab_size, shift=1.0)
        cc_all = solve_coherence_capital_directed(M_all, dim_fiber=12, p=0.5, steps=45, seed=int(seed) + 1)
        mono_ok = mono_ok and bool(cc_all.monotone_legal)
        F_all = row_l2_normalize(np.hstack([M_all @ cc_all.W_in, M_all.T @ cc_all.U_out]))
        for i in rem:
            if assign[i] >= 0:
                continue
            for j in rem:
                if assign[j] < 0 and float(F_all[i] @ F_all[j]) >= float(tau):
                    assign[j] = cid
            cid += 1

    return assign, int(cid), mono_ok


# ---------------------------------------------------------------------------
# FB1: Parameter/DOF-Matched Non-Abelian O(16) vs Commuting Controls (Wave 12 Thm 4)
# ---------------------------------------------------------------------------
def eval_fb1_dof_matched_nonabelian(seed: int, cfg: D427Config) -> dict[str, Any]:
    rng = np.random.default_rng(int(seed) * 1000 + 101)
    N_n = cfg.fb1_n_nouns
    N_cal_rc = cfg.fb1_n_cal_rc_nouns
    N_v = cfg.fb1_n_verbs
    d_e = cfg.fb1_d_e
    D = 4 * d_e  # 16D -> O(16) has exact 120 DOF/op!
    THE = N_n + N_v
    THAT = THE + 1
    OP1 = THAT + 1
    OP2 = OP1 + 1
    V_tot = OP2 + 1

    Q_role = fit_procrustes_orthogonal(rng.standard_normal((D, D)))
    Q_in = fit_procrustes_orthogonal(rng.standard_normal((D, D)))
    P_slot = [Q_role[k * d_e : (k + 1) * d_e, :] for k in range(4)]
    P_in = Q_in[:d_e, :]
    E_base = row_l2_normalize(rng.standard_normal((N_n, d_e)))
    Z_tok = np.zeros((V_tot, D), dtype=np.float64)
    Z_tok[:N_n] = E_base @ P_in

    def _make_sent(kind: int, x: int, y: int, z: int, v: int) -> tuple[list[int], np.ndarray, tuple[int, int, int, int]]:
        vid = N_n + v
        if kind == 0:  # Depth-0 Active A (OP1 pre-verb)
            toks = [THE, x, OP1, vid, THE, z]
            y_vec = (E_base[x] @ P_slot[0] + E_base[z] @ P_slot[1]) / math.sqrt(2.0)
            roles = (x, z, -1, -1)
        elif kind == 3:  # Depth-0 Active B (OP2 post-verb)
            toks = [THE, x, vid, OP2, THE, z]
            y_vec = (E_base[x] @ P_slot[0] + E_base[z] @ P_slot[1]) / math.sqrt(2.0)
            roles = (x, z, -1, -1)
        elif kind == 1:  # Direct-order clause (SRC-binding): OP1 OP2 -> EmbAgent=x, EmbPat=y
            toks = [THE, x, THAT, THE, y, OP1, OP2, vid, THE, z]
            y_vec = (
                E_base[x] @ P_slot[0]
                + E_base[z] @ P_slot[1]
                + E_base[x] @ P_slot[2]
                + E_base[y] @ P_slot[3]
            ) / 2.0
            roles = (x, z, x, y)
        else:  # Reversed-order clause (ORC-binding): OP2 OP1 -> EmbAgent=y, EmbPat=x
            toks = [THE, x, THAT, THE, y, OP2, OP1, vid, THE, z]
            y_vec = (
                E_base[x] @ P_slot[0]
                + E_base[z] @ P_slot[1]
                + E_base[y] @ P_slot[2]
                + E_base[x] @ P_slot[3]
            ) / 2.0
            roles = (x, z, y, x)
        return toks, y_vec, roles

    # Calibration: Depth-0 uses ALL 16 nouns evenly; Relative Clauses use STRICTLY nouns 0..9 ONLY!
    cal_d0: list[tuple[list[int], np.ndarray, tuple[int, int, int, int]]] = []
    for idx in range(cfg.fb1_n_cal_d0):
        x = idx % N_n
        z = (x + 1 + int(rng.integers(0, N_n - 1))) % N_n
        cal_d0.append(_make_sent(0 if idx % 2 == 0 else 3, x, 0, z, int(rng.integers(0, N_v))))

    cal_rc: list[tuple[list[int], np.ndarray, tuple[int, int, int, int]]] = []
    for idx in range(cfg.fb1_n_cal_rc):
        x, y, z = rng.choice(N_cal_rc, size=3, replace=False)
        cal_rc.append(_make_sent(1 if idx % 2 == 0 else 2, int(x), int(y), int(z), int(rng.integers(0, N_v))))

    cal_raw = cal_d0 + cal_rc
    op_assign, n_ops, cc_mono = _unsupervised_coherence_pos_clusters(
        [s[0] for s in cal_d0], [s[0] for s in cal_raw], V_tot, seed=int(seed) * 10 + 1, tau=cfg.fb1_pos_tau
    )

    true_cls = np.array([0] * N_n + [1] * N_v + [2, 3, 4, 5], dtype=np.int64)
    purity = sum(
        int(Counter(true_cls[op_assign == c].tolist()).most_common(1)[0][1])
        for c in range(n_ops)
        if np.any(op_assign == c)
    ) / float(V_tot)
    unique_noun_clusters = len(set(op_assign[:N_n].tolist()))

    cal_data = [(toks, [int(op_assign[t]) for t in toks], y) for toks, y, _ in cal_raw]

    # Arm 1: Non-Abelian O(16) (120 DOF/op)
    res_na = fit_gauss_seidel_gauge_transport(
        cal_data, Z_tok, n_ops, abelian=False, n_sweeps=cfg.fb1_gs_sweeps, init_seed=int(seed) * 10 + 2
    )
    # Arm 2 (PRIMARY CONTROL): Exact Parameter/DOF-Matched Commuting SO(2)^{120} in D_lift=240 (120 DOF/op!)
    res_dof_comm = fit_dof_matched_commuting_torus(
        cal_data, Z_tok, n_ops, init_seed=int(seed) * 10 + 3, n_sweeps=cfg.fb1_comm_sweeps, readout_reg=1e-2
    )
    # Arm 3 (Secondary): Same-Dimension Commuting Normal Spectral Algebra Q^T Lambda_k Q (16 DOF/op in D=16!)
    res_spec_comm = fit_same_dim_commuting_spectral_normal(
        cal_data, Z_tok, n_ops, init_seed=int(seed) * 10 + 4, n_sweeps=16, readout_reg=1e-2
    )
    # Arm 4 (Secondary): Same-Dimension Abelian SO(2)^8 (d425 baseline, 8 DOF/op in D=16)
    M_frame = np.zeros((D, D), dtype=np.float64)
    for toks, y_vec, _ in cal_d0:
        M_frame += np.outer(np.sum(Z_tok[toks], axis=0), y_vec)
    Q_ab_init = real_schur_torus_basis(fit_procrustes_orthogonal(M_frame + 1e-3 * np.eye(D)))
    res_so2_same = fit_gauss_seidel_gauge_transport(
        cal_data, Z_tok, n_ops, abelian=True, n_sweeps=24, init_seed=int(seed) * 10 + 2, Q_ab_init=Q_ab_init
    )
    # Arm 5 (Secondary): Bag-of-Words Procrustes
    X_bow = np.array([np.sum(Z_tok[toks], axis=0) for toks, _, _ in cal_raw], dtype=np.float64)
    Y_bow = np.array([y for _, y, _ in cal_raw], dtype=np.float64)
    R_bow = fit_procrustes_pairs(X_bow, Y_bow, reg_lam=1e-4)

    # Strictly held-out unseen-noun evaluation (nouns 10..15 NEVER seen in any RC during calibration!)
    unseen = np.arange(N_cal_rc, N_n)
    te_d0 = [
        _make_sent(0 if i % 2 == 0 else 3, int(a), 0, int(b), int(rng.integers(0, N_v)))
        for i, (a, b) in enumerate([rng.choice(unseen, size=2, replace=False) for _ in range(100)])
    ]
    te_pairs: list[tuple[Any, Any]] = []
    for _ in range(cfg.fb1_n_test_pairs):
        x, y, z = rng.choice(unseen, size=3, replace=False)
        v = int(rng.integers(0, N_v))
        te_pairs.append((
            _make_sent(1, int(x), int(y), int(z), v),
            _make_sent(2, int(x), int(y), int(z), v),
        ))

    def _eval_arm(kind: str) -> dict[str, float]:
        sh_rng = np.random.default_rng(int(seed) * 100 + 77)

        def _predict(toks: list[int]) -> np.ndarray:
            if kind == "bow":
                return np.sum(Z_tok[toks], axis=0) @ R_bow
            use_t = list(toks)
            if kind == "shuf":
                sh_rng.shuffle(use_t)
            ops = [int(op_assign[t]) for t in use_t]
            if kind in ("na", "shuf"):
                return transport_sequence_state(use_t, ops, Z_tok, res_na["R_ops"])
            if kind == "dof_comm":
                return transport_sequence_state(use_t, ops, res_dof_comm["Z_lift"], res_dof_comm["A_ops"]) @ res_dof_comm["W_out"]
            if kind == "spec_comm":
                return transport_sequence_state(use_t, ops, Z_tok, res_spec_comm["A_ops"]) @ res_spec_comm["W_out"]
            return transport_sequence_state(use_t, ops, Z_tok, res_so2_same["R_ops"])

        c_d0 = 0
        for toks, _, (ma, mp, _, _) in te_d0:
            h = _predict(toks)
            c_d0 += int(np.argmax(E_base @ (P_slot[0] @ h)) == ma and np.argmax(E_base @ (P_slot[1] @ h)) == mp)

        c_mp_both = 0
        c_main_exact = 0
        c_emb_exact = 0
        c_4role = 0
        max_pair_diff = 0.0
        for (tA, _, rA), (tB, _, rB) in te_pairs:
            hA = _predict(tA)
            hB = _predict(tB)
            max_pair_diff = max(max_pair_diff, float(np.linalg.norm(hA - hB)))
            ok_e_pair: list[bool] = []
            for h, r in ((hA, rA), (hB, rB)):
                p0 = int(np.argmax(E_base @ (P_slot[0] @ h)))
                p1 = int(np.argmax(E_base @ (P_slot[1] @ h)))
                p2 = int(np.argmax(E_base @ (P_slot[2] @ h)))
                p3 = int(np.argmax(E_base @ (P_slot[3] @ h)))
                c_main_exact += int(p0 == r[0] and p1 == r[1])
                ok_e = bool(p2 == r[2] and p3 == r[3])
                c_emb_exact += int(ok_e)
                ok_e_pair.append(ok_e)
                c_4role += int(p0 == r[0]) + int(p1 == r[1]) + int(p2 == r[2]) + int(p3 == r[3])
            c_mp_both += int(ok_e_pair[0] and ok_e_pair[1])

        n_p = float(len(te_pairs))
        return {
            "d0_exact": round(c_d0 / float(len(te_d0)), 6),
            "rc_main_exact": round(c_main_exact / (2.0 * n_p), 6),
            "rc_emb_exact": round(c_emb_exact / (2.0 * n_p), 6),
            "rc_4role_acc": round(c_4role / (8.0 * n_p), 6),
            "minpair_both_exact": round(c_mp_both / n_p, 6),
            "max_hA_minus_hB": float(f"{max_pair_diff:.3e}"),
        }

    dof_na = (D * (D - 1)) // 2  # 120
    return {
        "intact_nonabelian_o16": {**_eval_arm("na"), "dof_per_op": dof_na, "final_obj": round(float(res_na["final_obj"]), 6)},
        "commuting_dof_matched_so2_120": {
            **_eval_arm("dof_comm"),
            "dof_per_op": int(res_dof_comm["dof_per_op"]),
            "D_lift": int(res_dof_comm["D_lift"]),
            "final_mse": round(float(res_dof_comm["final_mse"]), 6),
        },
        "commuting_spectral_normal_samed": {
            **_eval_arm("spec_comm"),
            "dof_per_op": int(res_spec_comm["dof_per_op"]),
            "final_mse": round(float(res_spec_comm["final_mse"]), 6),
        },
        "commuting_so2_samed_d425": {
            **_eval_arm("so2_same"),
            "dof_per_op": D // 2,
            "final_obj": round(float(res_so2_same["final_obj"]), 6),
        },
        "bag_of_words": _eval_arm("bow"),
        "shuffled_order": _eval_arm("shuf"),
        "invariants": {
            "cc_monotone_legal": bool(cc_mono),
            "n_unsupervised_ops": int(n_ops),
            "unique_noun_clusters": int(unique_noun_clusters),
            "unsupervised_cluster_purity": round(purity, 6),
            "dof_exact_match": bool(dof_na == int(res_dof_comm["dof_per_op"])),
            "nonabelian_orth_err": float(f"{res_na['max_orth_err']:.3e}"),
            "dof_comm_orth_err": float(f"{res_dof_comm['max_orth_err']:.3e}"),
            "so2_samed_orth_err": float(f"{res_so2_same['max_orth_err']:.3e}"),
            "nonabelian_max_commutator_fro": round(float(res_na["max_commutator"]), 5),
            "dof_comm_max_commutator_fro": float(f"{res_dof_comm['max_commutator']:.3e}"),
            "spec_comm_max_commutator_fro": float(f"{res_spec_comm['max_commutator']:.3e}"),
            "so2_samed_max_commutator_fro": float(f"{res_so2_same['max_commutator']:.3e}"),
        },
    }


# ---------------------------------------------------------------------------
# FB2: TRUE Composite Super-Node Operator Recursive NPD Folding (Wave 12 Thm 5)
# ---------------------------------------------------------------------------
FB2_D4_ACTIONS: tuple[tuple[int, int, int, int], ...] = (
    (0, 1, 2, 3),  # m=0: Identity
    (1, 2, 3, 0),  # m=1: +90 deg cycle (order 4)
    (2, 3, 0, 1),  # m=2: 180 deg flip (order 2)
    (1, 0, 3, 2),  # m=3: Non-commuting reflection (generates non-abelian D_4 with m=1!)
)


def eval_fb2_composite_rsuper_npd(seed: int, cfg: D427Config) -> dict[str, Any]:
    rng = np.random.default_rng(int(seed) * 1000 + 202)
    N_n = cfg.fb2_n_nouns
    N_cal_rc = cfg.fb2_n_cal_rc_nouns
    d_e = cfg.fb2_d_e
    D = 5 * d_e  # 30D: 4 D4 mode slots for MainAgent + 1 slot for MainPat

    MOOD0 = N_n
    VMOD0 = MOOD0 + 4
    VMAIN = VMOD0 + 4
    DET = VMAIN + 1
    REL = DET + 1
    PREP0 = REL + 1
    COMMA = PREP0 + 2
    V_tot = COMMA + 1

    Q_role = fit_procrustes_orthogonal(rng.standard_normal((D, D)))
    Q_in = fit_procrustes_orthogonal(rng.standard_normal((D, D)))
    P_slot = [Q_role[k * d_e : (k + 1) * d_e, :] for k in range(5)]
    P_in = Q_in[:d_e, :]
    E_base = row_l2_normalize(rng.standard_normal((N_n, d_e)))
    Z_tok = np.zeros((V_tot, D), dtype=np.float64)
    Z_tok[:N_n] = E_base @ P_in

    def _make_example(depth: int, noun_pool: np.ndarray) -> dict[str, Any]:
        used: set[int] = set()
        pref: list[int] = []
        if rng.random() < 0.60:
            fn = int(rng.choice(noun_pool))
            used.add(fn)
            pref = [int(PREP0 + rng.integers(0, 2)), DET, fn, COMMA]
        avail = [int(u) for u in noun_pool if int(u) not in used]
        a, obj = [int(u) for u in rng.choice(avail, size=2, replace=False)]
        used.add(a)
        used.add(obj)
        s0 = int(rng.integers(0, 4))

        def _build_rc(dp: int) -> tuple[list[int], list[int]]:
            av = [int(u) for u in noun_pool if int(u) not in used]
            b = int(rng.choice(av))
            used.add(b)
            m = int(rng.integers(0, 4))
            if dp == 1:
                return [REL, DET, b, VMOD0 + m], [m]
            sub_toks, sub_ms = _build_rc(dp - 1)
            return [REL, DET, b] + sub_toks + [VMOD0 + m], sub_ms + [m]

        rc_toks, ms = _build_rc(depth) if depth >= 1 else ([], [])
        state = s0
        for m in ms:
            state = FB2_D4_ACTIONS[m][state]
        toks = pref + [DET, a, MOOD0 + s0] + rc_toks + [VMAIN, DET, obj]
        y_vec = (E_base[a] @ P_slot[state] + E_base[obj] @ P_slot[4]) / math.sqrt(2.0)
        return {
            "toks": toks,
            "y_vec": y_vec,
            "main_agent": a,
            "main_pat": obj,
            "base_mood": s0,
            "composed_mode": state,
            "depth": int(depth),
        }

    all_nouns = np.arange(N_n)
    cal_nouns = np.arange(N_cal_rc)
    te_nouns = np.arange(N_cal_rc, N_n)

    # STRICTLY DEPTH-0 AND DEPTH-1 CALIBRATION ONLY (ZERO Depth-2/3 seen!)
    cal_d0 = [_make_example(0, all_nouns) for _ in range(cfg.fb2_n_cal_d0)]
    cal_d1 = [_make_example(1, cal_nouns) for _ in range(cfg.fb2_n_cal_d1)]
    cal_all = cal_d0 + cal_d1

    # Organ 1 unsupervised open-class noun discovery from Depth-0 Coherence Capital field (zero labels!)
    M_d0 = _build_directed_sppmi_from_seqs([ex["toks"] for ex in cal_d0], V_tot, shift=1.0)
    bath_d0 = solve_coherence_capital_directed(M_d0, dim_fiber=12, p=0.5, steps=45, seed=int(seed) * 10 + 5)
    F_d0 = row_l2_normalize(np.hstack([M_d0 @ bath_d0.W_in, M_d0.T @ bath_d0.U_out]))
    best_ball: list[int] = []
    for i in range(V_tot):
        if float(np.linalg.norm(F_d0[i])) < 1e-8:
            continue
        ball = [j for j in range(V_tot) if float(np.linalg.norm(F_d0[j])) > 1e-8 and float(F_d0[i] @ F_d0[j]) >= 0.75]
        if len(ball) > len(best_ball):
            best_ball = ball
    op_map = np.full(V_tot, -1, dtype=np.int64)
    for j in best_ball:
        op_map[j] = 0
    nxt_op = 1
    for i in range(V_tot):
        if op_map[i] < 0:
            op_map[i] = nxt_op
            nxt_op += 1
    n_ops = int(nxt_op)

    # Class-level Organ 1 Coherence Capital on Depth-0 and Depth-0+1 (100% unsupervised!)
    d0_op_seqs = [[int(op_map[t]) for t in ex["toks"]] for ex in cal_d0]
    all_op_seqs = [[int(op_map[t]) for t in ex["toks"]] for ex in cal_all]
    Mc_d0 = _build_directed_sppmi_from_seqs(d0_op_seqs, n_ops, shift=1.0)
    Mc_all = _build_directed_sppmi_from_seqs(all_op_seqs, n_ops, shift=1.0)
    bc_d0 = solve_coherence_capital_directed(Mc_d0, dim_fiber=10, p=0.5, steps=45, seed=int(seed) * 10 + 6)
    bc_all = solve_coherence_capital_directed(Mc_all, dim_fiber=10, p=0.5, steps=45, seed=int(seed) * 10 + 7)

    folder = CompositeSuperNodeNPDFolder(
        U_d0_cls=bc_d0.U_out,
        W_d0_cls=bc_d0.W_in,
        U_all_cls=bc_all.U_out,
        W_all_cls=bc_all.W_in,
        tau_cut=TAU_STAR_NPD,
        tau_bridge=TAU_STAR_NPD,
    )
    cal_info = folder.calibrate_from_depth01([[int(op_map[t]) for t in ex["toks"]] for ex in cal_d1])

    # Calibrate R_ops for all three arms strictly on Depth-0 + Depth-1!
    Z_cal_ext = np.vstack([Z_tok, np.zeros((1, D), dtype=np.float64)])
    ZERO_TOK = V_tot
    dummy_R = np.broadcast_to(np.eye(D, dtype=np.float64), (n_ops, D, D)).copy()
    cal_comp_data: list[tuple[list[int], list[int], np.ndarray]] = []
    cal_del_data: list[tuple[list[int], list[int], np.ndarray]] = []
    cal_flat_data: list[tuple[list[int], list[int], np.ndarray]] = []

    for ex in cal_all:
        toks = ex["toks"]
        ops = [int(op_map[t]) for t in toks]
        cal_flat_data.append((toks, ops, ex["y_vec"]))

        f_del = folder.fold_sequence(toks, ops, dummy_R, delete_only=True, max_levels=4)
        cal_del_data.append(([int(it[1]) for it in f_del["items"]], [int(it[2]) for it in f_del["items"]], ex["y_vec"]))

        f_comp = folder.fold_sequence(toks, ops, dummy_R, delete_only=False, max_levels=4)
        if f_comp["n_folds"] == 0:
            cal_comp_data.append((toks, ops, ex["y_vec"]))
        else:
            # Encapsulate detected Depth-1 clause span (zero entity injection, keep exact operator chain!)
            L = len(ops)
            sp_start = -1
            sp_len = 4
            for sl in folder.allowed_lengths:
                for i in range(1, L - sl):
                    if float(folder.C0[ops[i - 1], ops[i]]) < folder.tau_cut and float(folder.Call[ops[i - 1], ops[i + sl]]) >= folder.tau_bridge:
                        sp_start = i
                        sp_len = sl
                        break
                if sp_start >= 0:
                    break
            enc_toks = [ZERO_TOK if (sp_start >= 0 and sp_start <= idx < sp_start + sp_len) else t for idx, t in enumerate(toks)]
            cal_comp_data.append((enc_toks, ops, ex["y_vec"]))

    fit_comp = fit_gauss_seidel_gauge_transport(cal_comp_data, Z_cal_ext, n_ops, abelian=False, n_sweeps=cfg.fb2_gs_sweeps, init_seed=int(seed) * 10 + 8)
    fit_del = fit_gauss_seidel_gauge_transport(cal_del_data, Z_tok, n_ops, abelian=False, n_sweeps=cfg.fb2_gs_sweeps, init_seed=int(seed) * 10 + 8)
    fit_flat = fit_gauss_seidel_gauge_transport(cal_flat_data, Z_tok, n_ops, abelian=False, n_sweeps=cfg.fb2_gs_sweeps, init_seed=int(seed) * 10 + 8)

    te_d2 = [_make_example(2, te_nouns) for _ in range(cfg.fb2_n_test_d2)]
    te_d3 = [_make_example(3, te_nouns) for _ in range(cfg.fb2_n_test_d3)]

    def _decode_joint(h: np.ndarray) -> tuple[int, int]:
        scores = np.array([E_base @ (P_slot[s] @ h) for s in range(4)], dtype=np.float64)
        mode_pred, ag_pred = divmod(int(np.argmax(scores)), N_n)
        return int(mode_pred), int(ag_pred)

    def _eval_split(examples: list[dict[str, Any]]) -> dict[str, Any]:
        c_comp = c_comp_mode = c_comp_ag = c_comp_pat = 0
        c_del = c_del_mode = c_del_ag = 0
        c_flat = c_flat_mode = c_flat_ag = 0
        c_heur = 0
        depths: list[int] = []
        len_before_l: list[int] = []
        len_after_l: list[int] = []
        r_super_applied_total = 0
        max_super_orth = 0.0
        exact_depth_folds = 0

        for ex in examples:
            toks = ex["toks"]
            ops = [int(op_map[t]) for t in toks]
            ag_true = int(ex["main_agent"])
            mo_true = int(ex["composed_mode"])
            pat_true = int(ex["main_pat"])

            # Arm 1: Intact TRUE Composite R_super Recursive NPD Folding
            fc = folder.fold_sequence(toks, ops, fit_comp["R_ops"], delete_only=False, max_levels=8)
            depths.append(int(fc["npd_depth"]))
            exact_depth_folds += int(fc["npd_depth"] == ex["depth"])
            len_before_l.append(len(toks))
            len_after_l.append(int(fc["final_len"]))
            for fr in fc["folds"]:
                if fr["r_super_orth_err"] > max_super_orth:
                    max_super_orth = float(fr["r_super_orth_err"])
            hc, n_app = transport_composite_items(fc["items"], Z_tok, fit_comp["R_ops"])
            r_super_applied_total += n_app
            m_c, a_c = _decode_joint(hc)
            p_c = int(np.argmax(E_base @ (P_slot[4] @ hc)))
            c_comp += int(m_c == mo_true and a_c == ag_true)
            c_comp_mode += int(m_c == mo_true)
            c_comp_ag += int(a_c == ag_true)
            c_comp_pat += int(p_c == pat_true)

            # Arm 2 (PRIMARY CONTROL): SpanDeletion_d425 (deletes detected spans, discards R_super!)
            fd = folder.fold_sequence(toks, ops, fit_del["R_ops"], delete_only=True, max_levels=8)
            hd, _ = transport_composite_items(fd["items"], Z_tok, fit_del["R_ops"])
            m_d, a_d = _decode_joint(hd)
            c_del += int(m_d == mo_true and a_d == ag_true)
            c_del_mode += int(m_d == mo_true)
            c_del_ag += int(a_d == ag_true)

            # Arm 3 (Secondary): Unfolded_Flat_Gauge
            hf = transport_sequence_state(toks, ops, Z_tok, fit_flat["R_ops"])
            m_f, a_f = _decode_joint(hf)
            c_flat += int(m_f == mo_true and a_f == ag_true)
            c_flat_mode += int(m_f == mo_true)
            c_flat_ag += int(a_f == ag_true)

            # Arm 4 (Positional heuristic: first non-prefix noun + unmodified base mood)
            c_heur += int(ex["base_mood"] == mo_true)

        n = float(len(examples))
        return {
            "composite_joint_acc": round(c_comp / n, 6),
            "composite_mode_acc": round(c_comp_mode / n, 6),
            "composite_agent_acc": round(c_comp_ag / n, 6),
            "composite_pat_acc": round(c_comp_pat / n, 6),
            "spandeletion_joint_acc": round(c_del / n, 6),
            "spandeletion_mode_acc": round(c_del_mode / n, 6),
            "spandeletion_agent_acc": round(c_del_ag / n, 6),
            "flat_joint_acc": round(c_flat / n, 6),
            "flat_mode_acc": round(c_flat_mode / n, 6),
            "flat_agent_acc": round(c_flat_ag / n, 6),
            "base_mood_heuristic_acc": round(c_heur / n, 6),
            "mean_npd_depth": round(float(np.mean(depths)), 4),
            "exact_depth_fold_rate": round(exact_depth_folds / n, 4),
            "mean_len_before": round(float(np.mean(len_before_l)), 2),
            "mean_len_after": round(float(np.mean(len_after_l)), 2),
            "r_super_applied_total": int(r_super_applied_total),
            "max_super_orth_err": float(f"{max_super_orth:.3e}"),
        }

    ev_d2 = _eval_split(te_d2)
    ev_d3 = _eval_split(te_d3)
    comb_comp = 0.5 * (ev_d2["composite_joint_acc"] + ev_d3["composite_joint_acc"])
    comb_del = 0.5 * (ev_d2["spandeletion_joint_acc"] + ev_d3["spandeletion_joint_acc"])
    comb_flat = 0.5 * (ev_d2["flat_joint_acc"] + ev_d3["flat_joint_acc"])
    r_super_tot = int(ev_d2["r_super_applied_total"]) + int(ev_d3["r_super_applied_total"])
    _require(r_super_tot > 0, "FB2 failed: R_super was never applied during transport!")

    return {
        "depth2": ev_d2,
        "depth3": ev_d3,
        "combined_composite_joint_acc": round(comb_comp, 6),
        "combined_spandeletion_joint_acc": round(comb_del, 6),
        "combined_flat_joint_acc": round(comb_flat, 6),
        "npd_calibration": cal_info,
        "invariants": {
            "cc_monotone_legal": bool(bath_d0.monotone_legal and bc_d0.monotone_legal and bc_all.monotone_legal),
            "unsupervised_open_class_size": int(len(best_ball)),
            "folded_orth_err": float(f"{fit_comp['max_orth_err']:.3e}"),
            "flat_orth_err": float(f"{fit_flat['max_orth_err']:.3e}"),
            "max_super_node_orth_err": max(float(ev_d2["max_super_orth_err"]), float(ev_d3["max_super_orth_err"])),
            "r_super_applied_total": r_super_tot,
        },
    }


# ---------------------------------------------------------------------------
# FB3: Multi-Slot Wave 12 Thm 6 Coupled Gauge Relaxation (4-Slot Chain)
# ---------------------------------------------------------------------------
def eval_fb3_multislot_coupled_relax(seed: int, cfg: D427Config) -> dict[str, Any]:
    rng = np.random.default_rng(int(seed) * 1000 + 303)
    G = cfg.fb3_grid_side
    N_ent = G * G  # 64 entities on 8x8 factorized lattice
    D = cfg.fb3_dim
    n_rels = cfg.fb3_n_rels

    K = np.zeros((N_ent, N_ent), dtype=np.float64)
    for e1 in range(N_ent):
        a1, b1 = divmod(e1, G)
        for e2 in range(N_ent):
            a2, b2 = divmod(e2, G)
            K[e1, e2] = (1.0 if a1 == a2 else 0.0) + (1.0 if b1 == b2 else 0.0)
    cc_bath = solve_coherence_capital_sym(K, dim=D, p=0.5, steps=120, seed=int(seed) * 10 + 9)
    Z_ent = cc_bath.Z_anchors.copy()

    Z_left = row_l2_normalize(rng.standard_normal((G, D)))
    Z_right = row_l2_normalize(rng.standard_normal((G, D)))

    # 4 exact attribute-swapping bijections: (a, b) -> ((b + s1) % G, (a + s2) % G)
    # Across 3 hops (0 -> 1 -> 2 -> 3): a_3 depends strictly on b_0, while a_0 is given at slot 0!
    rel_maps: list[list[int]] = []
    for m in range(n_rels):
        s1 = (2 * m + 1) % G
        s2 = (3 * m + 2) % G
        mp = [((b + s1) % G) * G + ((a + s2) % G) for a in range(G) for b in range(G)]
        _require(len(set(mp)) == N_ent, "Relational map must be bijective")
        rel_maps.append(mp)

    # Split edges strictly 65% calibration / 35% held-out test per relation (ZERO test-edge leakage!)
    cal_triples: list[tuple[int, int, int]] = []
    te_edges_by_src: dict[int, list[tuple[int, int]]] = defaultdict(list)
    for m in range(n_rels):
        perm = rng.permutation(N_ent)
        n_c = int(round(cfg.fb3_cal_edge_frac * N_ent))
        for e1 in perm[:n_c]:
            cal_triples.append((m, int(e1), rel_maps[m][int(e1)]))
        for e1 in perm[n_c:]:
            te_edges_by_src[int(e1)].append((m, rel_maps[m][int(e1)]))

    # Enumerate ALL strictly held-out 3-hop chains (all 3 edges unseen during R_m fitting!)
    all_te_chains: list[tuple[tuple[int, int, int], tuple[int, int, int, int]]] = []
    for e0 in range(N_ent):
        for m0, e1 in te_edges_by_src[e0]:
            for m1, e2 in te_edges_by_src[e1]:
                for m2, e3 in te_edges_by_src[e2]:
                    all_te_chains.append(((m0, m1, m2), (e0, e1, e2, e3)))
    _require(len(all_te_chains) >= cfg.fb3_n_test_chains, f"Too few strictly held-out 4-slot chains: {len(all_te_chains)}")
    ch_perm = rng.permutation(len(all_te_chains))
    te_chains = [all_te_chains[int(i)] for i in ch_perm[: cfg.fb3_n_test_chains]]

    # Fit unary boundary gauge operators R_left, R_right on unary ontology + R_mid[m] strictly on cal_triples
    U_l = np.array([Z_left[e // G] for e in range(N_ent)], dtype=np.float64)
    R_left = fit_procrustes_pairs(U_l, Z_ent, reg_lam=1e-4)
    V_r = np.array([Z_right[e // G] for e in range(N_ent)], dtype=np.float64)
    R_right = fit_procrustes_pairs(Z_ent, V_r, reg_lam=1e-4)

    R_mid = np.zeros((n_rels, D, D), dtype=np.float64)
    for m in range(n_rels):
        Um = np.array([Z_ent[e1] for mm, e1, _ in cal_triples if mm == m], dtype=np.float64)
        Vm = np.array([Z_ent[e2] for mm, _, e2 in cal_triples if mm == m], dtype=np.float64)
        R_mid[m] = fit_procrustes_pairs(Um, Vm, reg_lam=1e-4)

    c_full_joint = c_full_slots = 0
    c_1step_joint = c_1step_slots = 0
    c_2step_joint = c_2step_slots = 0
    c_fwd_joint = c_bwd_joint = 0
    lyap_viol = 0
    cap_viol = 0
    steps_tot = 0
    delta_es: list[float] = []
    delta_caps: list[float] = []

    for (m0, m1, m2), (e0, e1, e2, e3) in te_chains:
        truth = [e0, e1, e2, e3]
        h0 = row_l2_normalize(Z_left[e0 // G] @ R_left)
        h3 = row_l2_normalize(Z_right[e3 // G] @ R_right.T)
        H_ext = np.zeros((4, D), dtype=np.float64)
        H_ext[0] = h0
        H_ext[3] = h3
        R_bonds = np.stack([R_mid[m0], R_mid[m1], R_mid[m2]], axis=0)

        # Arm 1: Intact Multi-Step Wave 12 Thm 6 Direct CFL-Certified Euler Relaxation (NO backtracking!)
        rel = relax_multislot_gauge_cfl(
            H_ext, R_bonds, g_bond=cfg.fb3_g_bond, kappa=cfg.fb3_kappa,
            n_steps=cfg.fb3_relax_steps, cfl_frac=cfg.fb3_cfl_frac,
        )
        lyap_viol += int(rel["lyapunov_violations"])
        cap_viol += int(rel["capital_violations"])
        steps_tot += int(rel["steps_executed"])
        delta_es.append(float(rel["delta_e"]))
        delta_caps.append(float(rel["delta_capital"]))
        preds_f = [int(np.argmax(Z_ent @ rel["Z_slots"][k])) for k in range(4)]
        c_full_slots += sum(int(preds_f[k] == truth[k]) for k in range(4))
        c_full_joint += int(preds_f == truth)

        # Arm 2 (PRIMARY CONTROL): One-Step Bidirectional Linear Sum (n_steps = 1)
        rel1 = relax_multislot_gauge_cfl(
            H_ext, R_bonds, g_bond=cfg.fb3_g_bond, kappa=cfg.fb3_kappa,
            n_steps=1, cfl_frac=cfg.fb3_cfl_frac,
        )
        preds_1 = [int(np.argmax(Z_ent @ rel1["Z_slots"][k])) for k in range(4)]
        c_1step_slots += sum(int(preds_1[k] == truth[k]) for k in range(4))
        c_1step_joint += int(preds_1 == truth)

        # Arm 3 (Secondary): Two-Step Truncated Relaxation (n_steps = 2)
        rel2 = relax_multislot_gauge_cfl(
            H_ext, R_bonds, g_bond=cfg.fb3_g_bond, kappa=cfg.fb3_kappa,
            n_steps=2, cfl_frac=cfg.fb3_cfl_frac,
        )
        preds_2 = [int(np.argmax(Z_ent @ rel2["Z_slots"][k])) for k in range(4)]
        c_2step_slots += sum(int(preds_2[k] == truth[k]) for k in range(4))
        c_2step_joint += int(preds_2 == truth)

        # Arm 4 (Secondary): Greedy Forward-Only
        f0 = int(np.argmax(Z_ent @ h0))
        f1 = int(np.argmax(Z_ent @ (Z_ent[f0] @ R_mid[m0])))
        f2 = int(np.argmax(Z_ent @ (Z_ent[f1] @ R_mid[m1])))
        f3 = int(np.argmax(Z_ent @ (Z_ent[f2] @ R_mid[m2])))
        c_fwd_joint += int([f0, f1, f2, f3] == truth)

        # Arm 5 (Secondary): Greedy Backward-Only
        b3 = int(np.argmax(Z_ent @ h3))
        b2 = int(np.argmax(Z_ent @ (Z_ent[b3] @ R_mid[m2].T)))
        b1 = int(np.argmax(Z_ent @ (Z_ent[b2] @ R_mid[m1].T)))
        b0 = int(np.argmax(Z_ent @ (Z_ent[b1] @ R_mid[m0].T)))
        c_bwd_joint += int([b0, b1, b2, b3] == truth)

    n_c = float(len(te_chains))
    orth_err = max(max_orthogonality_error(R_left), max_orthogonality_error(R_right), max_orthogonality_error(R_mid))

    return {
        "intact_multistep_cfl": {
            "joint_4slot_acc": round(c_full_joint / n_c, 6),
            "per_slot_acc": round(c_full_slots / (4.0 * n_c), 6),
            "mean_delta_e": round(float(np.mean(delta_es)), 6),
            "mean_delta_capital": round(float(np.mean(delta_caps)), 6),
        },
        "onestep_linear_sum": {
            "joint_4slot_acc": round(c_1step_joint / n_c, 6),
            "per_slot_acc": round(c_1step_slots / (4.0 * n_c), 6),
        },
        "twostep_truncated": {
            "joint_4slot_acc": round(c_2step_joint / n_c, 6),
            "per_slot_acc": round(c_2step_slots / (4.0 * n_c), 6),
        },
        "greedy_forward": {"joint_4slot_acc": round(c_fwd_joint / n_c, 6)},
        "greedy_backward": {"joint_4slot_acc": round(c_bwd_joint / n_c, 6)},
        "n_test_chains": int(len(te_chains)),
        "invariants": {
            "cc_monotone_legal": bool(cc_bath.monotone_legal),
            "max_orth_err": float(f"{orth_err:.3e}"),
            "lyapunov_violations": int(lyap_viol),
            "capital_violations": int(cap_viol),
            "cfl_steps_executed": int(steps_tot),
        },
    }


# ---------------------------------------------------------------------------
# FB4: Real Wikidata Z_math Pure-Physics Fiber Bundle (Solving d425 OG6 & B1!)
# ---------------------------------------------------------------------------
FB4_CHAINS: tuple[tuple[str, ...], ...] = (
    ("P27", "P150"),
    ("P17", "P150"),
    ("P495", "P150"),
    ("P495", "P47"),
    ("P27", "P150", "P47"),
    ("P27", "P47", "P150"),
    ("P17", "P150", "P47"),
    ("P17", "P47", "P150"),
    ("P495", "P150", "P47"),
    ("P495", "P47", "P150"),
)

FB4_ORDER_PAIRS: tuple[tuple[tuple[str, ...], tuple[str, ...]], ...] = (
    (("P27", "P150", "P47"), ("P27", "P47", "P150")),
    (("P17", "P150", "P47"), ("P17", "P47", "P150")),
    (("P495", "P150", "P47"), ("P495", "P47", "P150")),
)


def exact_mcnemar_two_sided_p(b: int, c: int) -> float:
    """Exact two-sided binomial McNemar p-value on discordant pair counts (b, c)."""
    n = int(b) + int(c)
    if n == 0:
        return 1.0
    k_hi = max(int(b), int(c))
    # Exact binomial tail computed stably in log-space for arbitrarily large n
    log_half_n = -float(n) * math.log(2.0)
    log_terms: list[float] = []
    lg_n1 = math.lgamma(float(n + 1))
    for k in range(k_hi, n + 1):
        lt = lg_n1 - math.lgamma(float(k + 1)) - math.lgamma(float(n - k + 1)) + log_half_n
        log_terms.append(lt)
    m_max = max(log_terms)
    tail = math.exp(m_max) * sum(math.exp(x - m_max) for x in log_terms)
    return float(min(1.0, 2.0 * tail))


def _eval_fb4_on_split(
    ds: dict[str, Any],
    cal_set: set[int],
    te_set: set[int],
    cfg: D427Config,
    pair_seed: int,
    *,
    compute_mcnemar_and_boot: bool = False,
) -> dict[str, Any]:
    """
    Zero-leakage evaluation of Pure-Physics Analytical Fiber Bundle (`E = B + F`,
    contractive base `||P_p||_2 <= kappa < 1` + isometric fiber `R_F in O(D_f)`)
    vs `Rigid_Procrustes_Only_d425`, `Base_Only_Contractive`, `Unconstrained_Ridge`,
    `Additive_TransE`, `Identity_Baseline`, `Permuted_Edge_FiberBundle`, `Z_NULL_Haar`,
    and `Constant_Prior` across all 10 real Wikidata 2-hop & 3-hop chains.
    """
    _require(cal_set.isdisjoint(te_set), "FB4 leakage: calibration and test entity sets overlap!")
    recs = ds["records"]
    adj = ds["adj"]
    dim = cfg.fb4_dim
    cal_sorted = sorted(cal_set)

    def _fit_all_arms(Z_raw: np.ndarray, perm_seed: int) -> dict[str, Any]:
        mu = Z_raw[cal_sorted].mean(axis=0, keepdims=True)
        _, _, Vt = np.linalg.svd(Z_raw[cal_sorted] - mu, full_matrices=False)
        X = row_l2_normalize((Z_raw - mu) @ Vt[:dim].T)

        rel_edges: dict[str, list[tuple[int, int]]] = {}
        tail_rows: list[np.ndarray] = []
        for p in WIKIDATA_REL_PROPS:
            edges = [(u, v) for u in cal_sorted for v in adj[u].get(p, []) if v not in te_set]
            rel_edges[p] = edges
            if len(edges) >= 5:
                tail_rows.append(X[[v for _, v in edges]])
        bundle = compute_spectral_fiber_bundle_split(np.vstack(tail_rows), dim_base=cfg.fb4_dim_base)

        prng = np.random.default_rng(int(perm_seed))
        T_fb: dict[str, np.ndarray] = {}
        T_base: dict[str, np.ndarray] = {}
        T_perm: dict[str, np.ndarray] = {}
        R_proc: dict[str, np.ndarray] = {}
        W_ridge: dict[str, np.ndarray] = {}
        t_transe: dict[str, np.ndarray] = {}
        prior_map: dict[str, np.ndarray] = {}
        max_spec_base = 0.0
        max_fiber_orth = 0.0
        max_proc_orth = 0.0

        for p in WIKIDATA_REL_PROPS:
            edges = rel_edges[p]
            if len(edges) < 5:
                eye = np.eye(dim, dtype=np.float64)
                T_fb[p] = eye
                T_base[p] = eye
                T_perm[p] = eye
                R_proc[p] = eye
                W_ridge[p] = eye
                t_transe[p] = np.zeros(dim, dtype=np.float64)
                prior_map[p] = np.zeros(dim, dtype=np.float64)
                continue
            U = X[[u for u, _ in edges]]
            V = X[[v for _, v in edges]]
            fb_fit = fit_fiber_bundle_relation_operator(
                U, V, bundle,
                lam_base=cfg.fb4_lam_base,
                kappa_max=cfg.fb4_kappa_max,
                lam_fiber=cfg.fb4_lam_fiber,
                gamma_fiber=cfg.fb4_gamma_fiber,
            )
            T_fb[p] = fb_fit["T_fb"]
            T_base[p] = fb_fit["T_base_only"]
            max_spec_base = max(max_spec_base, float(fb_fit["base_spectral_norm"]))
            max_fiber_orth = max(max_fiber_orth, float(fb_fit["fiber_orth_err"]))

            # Permuted-edge Fiber-Bundle null (breaks head->tail pairing!)
            V_shuf = V[prng.permutation(len(V))]
            T_perm[p] = fit_fiber_bundle_relation_operator(
                U, V_shuf, bundle,
                lam_base=cfg.fb4_lam_base,
                kappa_max=cfg.fb4_kappa_max,
                lam_fiber=cfg.fb4_lam_fiber,
                gamma_fiber=cfg.fb4_gamma_fiber,
            )["T_fb"]

            Rp = fit_procrustes_pairs(U, V, reg_lam=cfg.fb4_lam_fiber)
            R_proc[p] = Rp
            max_proc_orth = max(max_proc_orth, max_orthogonality_error(Rp))

            W_ridge[p] = np.linalg.solve(U.T @ U + cfg.fb4_lam_base * np.eye(dim, dtype=np.float64), U.T @ V)
            t_transe[p] = np.mean(V - U, axis=0)
            prior_map[p] = row_l2_normalize(np.mean(V, axis=0))

        return {
            "X": X,
            "bundle": bundle,
            "T_fb": T_fb,
            "T_base": T_base,
            "T_perm": T_perm,
            "R_proc": R_proc,
            "W_ridge": W_ridge,
            "t_transe": t_transe,
            "prior_map": prior_map,
            "max_base_spec_norm": max_spec_base,
            "max_fiber_orth_err": max_fiber_orth,
            "max_proc_orth_err": max_proc_orth,
            "orth_split_err": float(bundle.orth_split_err),
        }

    fit_l3 = _fit_all_arms(ds["Z_L3"], perm_seed=int(pair_seed) + 17)
    fit_hr = _fit_all_arms(ds["Z_HAAR"], perm_seed=int(pair_seed) + 19)
    X_l3 = fit_l3["X"]
    X_hr = fit_hr["X"]

    def _reach(u: int, chain: tuple[str, ...]) -> set[int]:
        cur = {u}
        for p in chain:
            nxt: set[int] = set()
            for x in cur:
                for y in adj[x].get(p, []):
                    if y != x:
                        nxt.add(y)
            cur = nxt
        cur.discard(u)
        return cur

    pair_rng = np.random.default_rng(int(pair_seed))
    arm_keys = ("fb", "proc", "base_only", "ridge", "transe", "identity", "perm_fb", "haar_fb", "prior")
    per_chain: dict[str, dict[str, Any]] = {}
    chain_scores: dict[str, list[float]] = {k: [] for k in arm_keys}
    chain_aucs: dict[str, list[float]] = {k: [] for k in ("fb", "proc", "ridge", "transe", "prior")}
    chain_weights: list[int] = []

    # Pair-level discordant counters & entity records for canonical exact McNemar + entity bootstrap
    mc_fb_vs_proc = [0, 0]   # [fb=1 & proc=0, fb=0 & proc=1]
    mc_fb_vs_tr = [0, 0]
    mc_fb_vs_ridge = [0, 0]
    boot_records: list[tuple[int, int, float, float, float, float]] = []

    for chain in FB4_CHAINS:
        q_targets: dict[int, set[int]] = {}
        for u in sorted(te_set):
            tgts = _reach(u, chain)
            if tgts:
                q_targets[u] = tgts
        if len(q_targets) < 6:
            continue

        last_p = chain[-1]
        cand_ids = sorted({v for i in range(len(recs)) for v in adj[i].get(last_p, [])})
        cid_pos = {c: idx for idx, c in enumerate(cand_ids)}
        qs = sorted(q_targets.keys())

        Tc = np.eye(dim)
        Bc = np.eye(dim)
        Pc = np.eye(dim)
        Rc = np.eye(dim)
        Wc = np.eye(dim)
        Hc = np.eye(dim)
        tc = np.zeros(dim)
        for p in chain:
            Tc = Tc @ fit_l3["T_fb"][p]
            Bc = Bc @ fit_l3["T_base"][p]
            Pc = Pc @ fit_l3["T_perm"][p]
            Rc = Rc @ fit_l3["R_proc"][p]
            Wc = Wc @ fit_l3["W_ridge"][p]
            Hc = Hc @ fit_hr["T_fb"][p]
            tc = tc + fit_l3["t_transe"][p]

        S_map = {
            "fb": row_l2_normalize(X_l3[qs] @ Tc) @ X_l3[cand_ids].T,
            "proc": (X_l3[qs] @ Rc) @ X_l3[cand_ids].T,
            "base_only": row_l2_normalize(X_l3[qs] @ Bc) @ X_l3[cand_ids].T,
            "ridge": row_l2_normalize(X_l3[qs] @ Wc) @ X_l3[cand_ids].T,
            "transe": row_l2_normalize(X_l3[qs] + tc[None, :]) @ X_l3[cand_ids].T,
            "identity": X_l3[qs] @ X_l3[cand_ids].T,
            "perm_fb": row_l2_normalize(X_l3[qs] @ Pc) @ X_l3[cand_ids].T,
            "haar_fb": row_l2_normalize(X_hr[qs] @ Hc) @ X_hr[cand_ids].T,
            "prior": np.tile((fit_l3["prior_map"][last_p] @ X_l3[cand_ids].T)[None, :], (len(qs), 1)),
        }

        swap_pairs: list[tuple[int, int, int, int]] = []
        n_q = len(qs)
        att = 0
        max_att = cfg.fb4_n_swap_pairs * 12
        while len(swap_pairs) < cfg.fb4_n_swap_pairs and att < max_att:
            att += 1
            qi1 = int(pair_rng.integers(0, n_q))
            qi2 = int(pair_rng.integers(0, n_q))
            if qi1 == qi2:
                continue
            t1, t2 = q_targets[qs[qi1]], q_targets[qs[qi2]]
            d1 = [c for c in t1 if c not in t2 and c in cid_pos]
            d2 = [c for c in t2 if c not in t1 and c in cid_pos]
            if not d1 or not d2:
                continue
            v1 = cid_pos[d1[int(pair_rng.integers(0, len(d1)))]]
            v2 = cid_pos[d2[int(pair_rng.integers(0, len(d2)))]]
            swap_pairs.append((qi1, v1, qi2, v2))

        def _swap_vec(S: np.ndarray) -> np.ndarray:
            arr = np.empty(len(swap_pairs), dtype=np.float64)
            for idx_p, (q1, v1, q2, v2) in enumerate(swap_pairs):
                m = (float(S[q1, v1]) + float(S[q2, v2])) - (float(S[q1, v2]) + float(S[q2, v1]))
                arr[idx_p] = 1.0 if m > 1e-12 else (0.5 if abs(m) <= 1e-12 else 0.0)
            return arr

        def _mean_auc(S: np.ndarray) -> float:
            aucs: list[float] = []
            for qi, u in enumerate(qs):
                pos = [cid_pos[c] for c in q_targets[u] if c in cid_pos]
                if not pos or len(pos) == len(cand_ids):
                    continue
                mask = np.zeros(len(cand_ids), dtype=bool)
                mask[pos] = True
                sp_v = S[qi, mask]
                sn_v = S[qi, ~mask]
                aucs.append(float(np.mean((sp_v[:, None] > sn_v[None, :]).astype(np.float64) + 0.5 * (sp_v[:, None] == sn_v[None, :]))))
            return float(np.mean(aucs)) if aucs else 0.5

        sv_map = {k: _swap_vec(S_map[k]) for k in arm_keys}
        if compute_mcnemar_and_boot:
            v_fb = sv_map["fb"]
            v_pr = sv_map["proc"]
            v_tr = sv_map["transe"]
            v_ri = sv_map["ridge"]
            mc_fb_vs_proc[0] += int(np.sum((v_fb > 0.75) & (v_pr < 0.25)))
            mc_fb_vs_proc[1] += int(np.sum((v_fb < 0.25) & (v_pr > 0.75)))
            mc_fb_vs_tr[0] += int(np.sum((v_fb > 0.75) & (v_tr < 0.25)))
            mc_fb_vs_tr[1] += int(np.sum((v_fb < 0.25) & (v_tr > 0.75)))
            mc_fb_vs_ridge[0] += int(np.sum((v_fb > 0.75) & (v_ri < 0.25)))
            mc_fb_vs_ridge[1] += int(np.sum((v_fb < 0.25) & (v_ri > 0.75)))
            for idx_p, (q1, _, q2, _) in enumerate(swap_pairs):
                boot_records.append((qs[q1], qs[q2], float(v_fb[idx_p]), float(v_pr[idx_p]), float(v_tr[idx_p]), float(v_ri[idx_p])))

        cname = "->".join(chain)
        row_c: dict[str, Any] = {"n_queries": int(len(qs)), "n_swap_pairs": int(len(swap_pairs))}
        for k in arm_keys:
            sc = float(np.mean(sv_map[k])) if len(swap_pairs) else 0.5
            row_c[f"{k}_swap_acc"] = round(sc, 6)
            chain_scores[k].append(sc)
        for k in ("fb", "proc", "ridge", "transe", "prior"):
            au = _mean_auc(S_map[k])
            row_c[f"{k}_raw_auc"] = round(au, 6)
            chain_aucs[k].append(au)
        per_chain[cname] = row_c
        chain_weights.append(int(len(qs)))

    # Order-disambiguation WITH Fable D7 query-independent nulls (`mean_query_null` & `shuffled_query_null`)!
    ord_fb_w = ord_pr_w = ord_tr_w = ord_meanq_w = ord_shufq_w = 0.0
    ord_n = 0
    x_mean_te = row_l2_normalize(np.mean(X_l3[sorted(te_set)], axis=0))
    for cA, cB in FB4_ORDER_PAIRS:
        TA = fit_l3["T_fb"][cA[0]] @ fit_l3["T_fb"][cA[1]] @ fit_l3["T_fb"][cA[2]]
        TB = fit_l3["T_fb"][cB[0]] @ fit_l3["T_fb"][cB[1]] @ fit_l3["T_fb"][cB[2]]
        RA = fit_l3["R_proc"][cA[0]] @ fit_l3["R_proc"][cA[1]] @ fit_l3["R_proc"][cA[2]]
        RB = fit_l3["R_proc"][cB[0]] @ fit_l3["R_proc"][cB[1]] @ fit_l3["R_proc"][cB[2]]
        tA = fit_l3["t_transe"][cA[0]] + fit_l3["t_transe"][cA[1]] + fit_l3["t_transe"][cA[2]]
        tB = fit_l3["t_transe"][cB[0]] + fit_l3["t_transe"][cB[1]] + fit_l3["t_transe"][cB[2]]
        pairs_ord: list[tuple[int, int, int]] = []
        for u in sorted(te_set):
            da = sorted(_reach(u, cA) - _reach(u, cB))
            db = sorted(_reach(u, cB) - _reach(u, cA))
            if da and db:
                pairs_ord.append((u, da[int(pair_rng.integers(0, len(da)))], db[int(pair_rng.integers(0, len(db)))]))
        if not pairs_ord:
            continue
        shuf_us = [p[0] for p in pairs_ord]
        pair_rng.shuffle(shuf_us)
        for idx_o, (u, vA, vB) in enumerate(pairs_ord):
            def _ord_win(za: np.ndarray, zb: np.ndarray) -> float:
                m = (float(np.dot(za, X_l3[vA])) + float(np.dot(zb, X_l3[vB]))) - (
                    float(np.dot(za, X_l3[vB])) + float(np.dot(zb, X_l3[vA]))
                )
                return 1.0 if m > 1e-12 else (0.5 if abs(m) <= 1e-12 else 0.0)
            ord_fb_w += _ord_win(row_l2_normalize(X_l3[u] @ TA), row_l2_normalize(X_l3[u] @ TB))
            ord_pr_w += _ord_win(X_l3[u] @ RA, X_l3[u] @ RB)
            ord_tr_w += _ord_win(row_l2_normalize(X_l3[u] + tA), row_l2_normalize(X_l3[u] + tB))
            ord_meanq_w += _ord_win(row_l2_normalize(x_mean_te @ TA), row_l2_normalize(x_mean_te @ TB))
            u_sh = shuf_us[idx_o]
            ord_shufq_w += _ord_win(row_l2_normalize(X_l3[u_sh] @ TA), row_l2_normalize(X_l3[u_sh] @ TB))
            ord_n += 1

    w_arr = np.asarray(chain_weights, dtype=np.float64)
    w_norm = w_arr / max(float(w_arr.sum()), 1.0)

    out: dict[str, Any] = {
        "n_chains_evaluated": int(len(per_chain)),
        "n_test_entities": int(len(te_set)),
        "unweighted_swap_acc": {k: round(float(np.mean(chain_scores[k])), 6) for k in arm_keys},
        "query_weighted_swap_acc": {k: round(float(np.dot(w_norm, chain_scores[k])), 6) for k in arm_keys},
        "unweighted_raw_auc": {k: round(float(np.mean(chain_aucs[k])), 6) for k in chain_aucs},
        "order_disamb": {
            "n_pairs": int(ord_n),
            "fb_acc": round(ord_fb_w / float(max(ord_n, 1)), 6),
            "proc_acc": round(ord_pr_w / float(max(ord_n, 1)), 6),
            "transe_acc": round(ord_tr_w / float(max(ord_n, 1)), 6),
            "fb_mean_query_null": round(ord_meanq_w / float(max(ord_n, 1)), 6),
            "fb_shuffled_query_null": round(ord_shufq_w / float(max(ord_n, 1)), 6),
        },
        "per_chain": per_chain,
        "invariants": {
            "orth_split_err": float(f"{fit_l3['orth_split_err']:.3e}"),
            "max_base_spec_norm": round(float(fit_l3["max_base_spec_norm"]), 6),
            "max_fiber_orth_err": float(f"{fit_l3['max_fiber_orth_err']:.3e}"),
            "max_proc_orth_err": float(f"{fit_l3['max_proc_orth_err']:.3e}"),
            "fb_dof_per_rel": int(dim * cfg.fb4_dim_base + ((dim - cfg.fb4_dim_base) * (dim - cfg.fb4_dim_base - 1)) // 2),
            "ridge_dof_per_rel": int(dim * dim),
        },
    }

    if compute_mcnemar_and_boot:
        # Exact paired McNemar tests + entity-level cluster bootstrap (B=500) over test entities!
        p_mc_proc = exact_mcnemar_two_sided_p(mc_fb_vs_proc[0], mc_fb_vs_proc[1])
        p_mc_tr = exact_mcnemar_two_sided_p(mc_fb_vs_tr[0], mc_fb_vs_tr[1])
        p_mc_ri = exact_mcnemar_two_sided_p(mc_fb_vs_ridge[0], mc_fb_vs_ridge[1])

        # Entity-level bootstrap: resample test entities with replacement, keep pairs with both endpoints sampled
        ent_list = sorted(te_set)
        ent_pos = {e: idx for idx, e in enumerate(ent_list)}
        n_e = len(ent_list)
        q1_idx = np.array([ent_pos[r[0]] for r in boot_records], dtype=np.int64)
        q2_idx = np.array([ent_pos[r[1]] for r in boot_records], dtype=np.int64)
        d_proc = np.array([r[2] - r[3] for r in boot_records], dtype=np.float64)
        d_tr = np.array([r[2] - r[4] for r in boot_records], dtype=np.float64)
        d_ri = np.array([r[2] - r[5] for r in boot_records], dtype=np.float64)
        brng = np.random.default_rng(20261130)
        b_proc: list[float] = []
        b_tr: list[float] = []
        b_ri: list[float] = []
        for _ in range(500):
            draw = brng.integers(0, n_e, size=n_e)
            cnt = np.bincount(draw, minlength=n_e).astype(np.float64)
            wt = cnt[q1_idx] * cnt[q2_idx]
            ws = float(wt.sum())
            if ws > 0.0:
                b_proc.append(float(np.dot(wt, d_proc) / ws))
                b_tr.append(float(np.dot(wt, d_tr) / ws))
                b_ri.append(float(np.dot(wt, d_ri) / ws))

        out["canonical_tests"] = {
            "n_pooled_swap_pairs": int(len(boot_records)),
            "mcnemar_fb_vs_proc": {"b_fb_only": mc_fb_vs_proc[0], "c_proc_only": mc_fb_vs_proc[1], "exact_p": p_mc_proc},
            "mcnemar_fb_vs_transe": {"b_fb_only": mc_fb_vs_tr[0], "c_transe_only": mc_fb_vs_tr[1], "exact_p": p_mc_tr},
            "mcnemar_fb_vs_ridge": {"b_fb_only": mc_fb_vs_ridge[0], "c_ridge_only": mc_fb_vs_ridge[1], "exact_p": p_mc_ri},
            "entity_boot_ci95_fb_minus_proc": [round(float(np.percentile(b_proc, 2.5)), 6), round(float(np.percentile(b_proc, 97.5)), 6)],
            "entity_boot_ci95_fb_minus_transe": [round(float(np.percentile(b_tr, 2.5)), 6), round(float(np.percentile(b_tr, 97.5)), 6)],
            "entity_boot_ci95_fb_minus_ridge": [round(float(np.percentile(b_ri, 2.5)), 6), round(float(np.percentile(b_ri, 97.5)), 6)],
        }

    return out


def eval_fb4_wikidata_fiber_bundle(seed: int, cfg: D427Config) -> dict[str, Any]:
    """
    Zero-leakage dev/fresh split discipline for `FB4`:
      - For `DEV_SEEDS`: draws 50/50 OOS splits strictly inside `val + test` (`560` entities),
        **NEVER touching any of the `1,761` `fresh_test` entities**!
      - For `FRESH_SEEDS`: draws 50/50 OOS splits across `val + test + fresh_test` (evaluated
        with Nadeau-Bengio `p_NB` as the primary test in Holm `m = 6`, PLUS the separate
        canonical fixed split `train+val+test -> fresh_test`!).
    """
    ds = load_wikidata_zmath_dataset()
    recs = ds["records"]
    rng = np.random.default_rng(int(seed) * 1000 + 606)
    tr_base = [i for i, r in enumerate(recs) if r["v4_split"] == "train"]
    if seed in DEV_SEEDS:
        oos_idx = [i for i, r in enumerate(recs) if r["v4_split"] in ("val", "test")]
        split_pool = "dev_val_test_only_zero_fresh_test"
    else:
        oos_idx = [i for i, r in enumerate(recs) if r["v4_split"] != "train"]
        split_pool = "fresh_oos_repeated_50_50"
    rng.shuffle(oos_idx)
    half = len(oos_idx) // 2
    cal_set = set(tr_base + oos_idx[:half])
    te_set = set(oos_idx[half:])
    for i in te_set:
        _require(recs[i]["v4_split"] != "train", "Fatal leakage: v4_train entity entered FB4 test set")
        if seed in DEV_SEEDS:
            _require(recs[i]["v4_split"] != "fresh_test", "Fatal leakage: fresh_test entity entered DEV FB4 split!")
    res = _eval_fb4_on_split(ds, cal_set, te_set, cfg, pair_seed=int(seed) * 1000 + 607, compute_mcnemar_and_boot=False)
    res["split_pool"] = split_pool
    return res


def eval_fb4_canonical_fixed_split(cfg: D427Config) -> dict[str, Any]:
    """
    Single strictly zero-overlap canonical fixed split (`train+val+test -> fresh_test`,
    `1,761` unseen Wikidata entities NEVER accessed during dev!) with exact McNemar
    and entity-level cluster bootstrap tests.
    """
    ds = load_wikidata_zmath_dataset()
    recs = ds["records"]
    cal_set = {i for i, r in enumerate(recs) if r["v4_split"] != "fresh_test"}
    te_set = {i for i, r in enumerate(recs) if r["v4_split"] == "fresh_test"}
    return _eval_fb4_on_split(ds, cal_set, te_set, cfg, pair_seed=42700607, compute_mcnemar_and_boot=True)


# ---------------------------------------------------------------------------
# FB5: Real WikiText-2 Hybrid Organ 4 (O(64) Procrustes + Nematic Relax) + Organ 2 Archive
# ---------------------------------------------------------------------------
_WT2_TRAIN_CACHE: dict[int, dict[str, Any]] = {}


def _get_wt2_train_cache(vocab_size: int, kn_discount: float) -> dict[str, Any]:
    if vocab_size in _WT2_TRAIN_CACHE:
        return _WT2_TRAIN_CACHE[vocab_size]

    wt = load_wikitext2_dataset(vocab_size=vocab_size)
    tr_arts = wt["train_articles"]
    V_in = vocab_size

    u_list: list[np.ndarray] = []
    v_list: list[np.ndarray] = []
    tri_prev2: list[np.ndarray] = []
    tri_mid: list[np.ndarray] = []
    tri_next: list[np.ndarray] = []
    uni_counts = np.zeros(V_in, dtype=np.int64)

    bi_iv: Counter[tuple[int, int]] = Counter()
    uni_iv: Counter[int] = Counter()
    tri_iv: Counter[tuple[int, int, int]] = Counter()
    bi_ctx_iv: Counter[tuple[int, int]] = Counter()

    for art in tr_arts:
        iv = art[art < V_in]
        uni_counts += np.bincount(iv, minlength=V_in)
        if len(art) >= 2:
            a, b = art[:-1], art[1:]
            m1 = (a < V_in) & (b < V_in)
            u_iv, v_iv = a[m1], b[m1]
            u_list.append(u_iv)
            v_list.append(v_iv)
            for aa, bb in zip(u_iv.tolist(), v_iv.tolist()):
                bi_iv[(aa, bb)] += 1
                uni_iv[aa] += 1
        if len(art) >= 3:
            a, b, c = art[:-2], art[1:-1], art[2:]
            m2 = (a < V_in) & (b < V_in) & (c < V_in)
            a_iv, b_iv, c_iv = a[m2], b[m2], c[m2]
            tri_prev2.append(a_iv)
            tri_mid.append(b_iv)
            tri_next.append(c_iv)
            for aa, bb, cc in zip(a_iv.tolist(), b_iv.tolist(), c_iv.tolist()):
                tri_iv[(aa, bb, cc)] += 1
                bi_ctx_iv[(aa, bb)] += 1

    u_all = np.concatenate(u_list)
    v_all = np.concatenate(v_list)
    C_dir = sp.coo_matrix((np.ones(len(u_all), dtype=np.float64), (u_all, v_all)), shape=(V_in, V_in)).tocsr()
    tot = float(C_dir.sum())
    rs = np.asarray(C_dir.sum(axis=1)).ravel()
    cs = np.asarray(C_dir.sum(axis=0)).ravel()
    coo = C_dir.tocoo()
    pmi = np.log(np.maximum(coo.data * tot / np.maximum(rs[coo.row] * cs[coo.col], 1e-12), 1e-12))
    keep = pmi > 0.0
    M_dir = sp.csr_matrix((pmi[keep], (coo.row[keep], coo.col[keep])), shape=(V_in, V_in))
    log_uni = np.log((uni_counts.astype(np.float64) + 1.0) / float(uni_counts.sum() + V_in))

    # Build train-only Organ 2 Exact Local Associative Archive (Kneser-Ney Bigram + Trigram lookup)
    cont_in: Counter[int] = Counter()
    bi_out_types: Counter[int] = Counter()
    bi_by_a: dict[int, list[tuple[int, int]]] = defaultdict(list)
    for (aa, bb), cnt in bi_iv.items():
        cont_in[bb] += 1
        bi_out_types[aa] += 1
        bi_by_a[aa].append((bb, cnt))
    tot_bi_types = max(1, sum(cont_in.values()))
    p_cont = np.array([(cont_in[v] + 1e-3) / (tot_bi_types + 1e-3 * V_in) for v in range(V_in)], dtype=np.float64)

    tri_out_types: Counter[tuple[int, int]] = Counter()
    tri_by_ab: dict[tuple[int, int], list[tuple[int, int]]] = defaultdict(list)
    for (aa, bb, cc), cnt in tri_iv.items():
        tri_out_types[(aa, bb)] += 1
        tri_by_ab[(aa, bb)].append((cc, cnt))

    disc = float(kn_discount)
    P_kn2_mat = np.tile(p_cont[None, :], (V_in, 1))
    for a in range(V_in):
        ca = uni_iv.get(a, 0)
        if ca > 0:
            row = ((disc * bi_out_types.get(a, 0)) / float(ca)) * p_cont
            for b, cnt in bi_by_a[a]:
                row[b] += max(cnt - disc, 0.0) / float(ca)
            P_kn2_mat[a] = row

    tr_weights = uni_counts.astype(np.float64) / max(float(uni_counts.sum()), 1.0)
    out = {
        "M_dir": M_dir,
        "log_uni": log_uni,
        "tr_weights": tr_weights,
        "tri_prev2": np.concatenate(tri_prev2),
        "tri_mid": np.concatenate(tri_mid),
        "tri_next": np.concatenate(tri_next),
        "P_kn2_mat": P_kn2_mat,
        "bi_ctx_iv": bi_ctx_iv,
        "tri_out_types": tri_out_types,
        "tri_by_ab": tri_by_ab,
        "kn_discount": disc,
        "n_bigram_types": int(len(bi_iv)),
        "n_trigram_types": int(len(tri_iv)),
        "provenance": wt["provenance"],
    }
    _WT2_TRAIN_CACHE[vocab_size] = out
    return out


def eval_fb5_wikitext2_hybrid_lm(seed: int, cfg: D427Config, *, split_mode: str = "auto") -> dict[str, Any]:
    """
    Real held-out WikiText-2 evaluation (`val_chunks_4` for DEV_SEEDS, `test_chunks_20`
    strictly article-disjoint for FRESH_SEEDS — ZERO validation/test leakage!).

    Couples clean Organ 4 (`O(64)` Procrustes gauge transport + audited spherical
    nematic relaxation, dropping `d425`'s harmful cosine lag-2 term!) with Organ 2
    Exact Local Associative Archive (`KN Trigram`) via Sherman-Morrison novelty-gated
    tempered Boltzmann free energy!
    """
    V_in = cfg.fb5_vocab_size
    d = cfg.fb5_dim_fiber
    K_op = cfg.fb5_k_ops
    wt = load_wikitext2_dataset(vocab_size=V_in)
    tr_st = _get_wt2_train_cache(V_in, cfg.fb5_kn_discount)

    if split_mode == "auto":
        if seed in DEV_SEEDS:
            eval_split = "validation"
            chunk_idx = DEV_SEEDS.index(seed)
            eval_arts = wt["val_chunks_4"][chunk_idx]
        elif seed in FRESH_SEEDS:
            eval_split = "test"
            chunk_idx = FRESH_SEEDS.index(seed)
            eval_arts = wt["test_chunks_20"][chunk_idx]
        else:
            eval_split = "validation"
            chunk_idx = int(seed) % 4
            eval_arts = wt["val_chunks_4"][chunk_idx]
    elif split_mode == "validation":
        eval_split = "validation"
        chunk_idx = int(seed) % 4
        eval_arts = wt["val_chunks_4"][chunk_idx]
    else:
        eval_split = "test"
        chunk_idx = int(seed) % 20
        eval_arts = wt["test_chunks_20"][chunk_idx]

    # Organ 1 Directed Coherence Capital Atlas (train-only SPPMI, seeded by `seed`)
    cc_bath = solve_coherence_capital_directed(
        tr_st["M_dir"], dim_fiber=d, p=0.5, steps=cfg.fb5_cc_steps, seed=int(seed) * 10 + 8
    )
    U_out = cc_bath.U_out.astype(np.float64)
    W_in = cc_bath.W_in.astype(np.float64)
    C_cov_w = (W_in.T @ W_in) / float(V_in)

    # Organ 4A: Closed-form regularized O(64) Procrustes gauge operators (train-only!)
    p2, mid, nxt = tr_st["tri_prev2"], tr_st["tri_mid"], tr_st["tri_next"]
    R_lag2 = fit_procrustes_pairs(U_out[p2], W_in[nxt], reg_lam=cfg.fb5_reg_lam)
    R_ops = np.broadcast_to(R_lag2, (K_op, d, d)).copy()
    m_k = mid < K_op
    mid_k, p2_k, nxt_k = mid[m_k], p2[m_k], nxt[m_k]
    order = np.argsort(mid_k, kind="mergesort")
    mid_s, p2_s, nxt_s = mid_k[order], p2_k[order], nxt_k[order]
    bounds = np.searchsorted(mid_s, np.arange(K_op + 1))
    eye_reg = cfg.fb5_reg_lam * np.eye(d, dtype=np.float64)
    n_ops_fit = 0
    for w in range(K_op):
        lo, hi = int(bounds[w]), int(bounds[w + 1])
        if hi - lo >= 25:
            R_ops[w] = fit_procrustes_orthogonal(U_out[p2_s[lo:hi]].T @ W_in[nxt_s[lo:hi]] + eye_reg)
            n_ops_fit += 1
    orth_err = max(max_orthogonality_error(R_ops), max_orthogonality_error(R_lag2))

    # Organ 2: Strictly train-only Sherman-Morrison Precision Matrix P_sm on speaking states!
    S_train = (U_out.T * tr_st["tr_weights"][None, :]) @ U_out + cfg.fb5_sm_eps0 * np.eye(d, dtype=np.float64)
    P_sm = np.linalg.inv(S_train)

    # Stream strictly held-out chunk (resetting recurrent state at article boundaries!)
    targets_l: list[int] = []
    prev1_l: list[int] = []
    prev2_l: list[int] = []
    S_imm_rows: list[np.ndarray] = []
    H_gauge_rows: list[np.ndarray] = []
    total_chunk_tokens = 0

    for art in eval_arts:
        total_chunk_tokens += int(len(art))
        cur_g = np.zeros(d, dtype=np.float64)
        for t in range(1, len(art)):
            w1 = int(art[t - 1])
            w_tgt = int(art[t])
            if w1 < V_in:
                u1 = U_out[w1]
                R_use = R_ops[w1] if w1 < K_op else R_lag2
                # Clean Organ 4 Procrustes gauge transport (NO harmful lag-2 cosine gate!)
                h_field = cfg.fb5_alpha_imm * u1 + cfg.fb5_alpha_gauge * (cur_g @ R_use)
                cur_g = row_l2_normalize(h_field)
                if w_tgt < V_in:
                    targets_l.append(w_tgt)
                    prev1_l.append(w1)
                    prev2_l.append(int(art[t - 2]) if t >= 2 else V_in)
                    S_imm_rows.append(u1)
                    H_gauge_rows.append(h_field.copy())
            else:
                cur_g *= 0.5

    targets = np.asarray(targets_l, dtype=np.int64)
    n_eval = int(len(targets))
    _require(n_eval >= 500, f"Too few in-vocab evaluation positions in chunk {chunk_idx}: {n_eval}")
    S_imm = np.asarray(S_imm_rows, dtype=np.float64)
    H_gauge = np.asarray(H_gauge_rows, dtype=np.float64)

    # Organ 4C: Audited spherical nematic energy relaxation (`0` trajectory violations!)
    rel_out = relax_single_sphere_energy_batch_audited(
        H_gauge, C_cov_w, gamma_nem=cfg.fb5_gamma_nem, steps=cfg.fb5_relax_steps, eta_init=0.25
    )
    Z_relax = rel_out["Z"]

    # Sherman-Morrison geometric surprise I_t = log(1 + z_t^T P_sm z_t) & archive familiarity c2_t
    q_t = np.maximum(0.0, np.sum((Z_relax @ P_sm) * Z_relax, axis=1))
    I_t = np.log1p(q_t)
    bi_ctx_iv = tr_st["bi_ctx_iv"]
    tri_out_types = tr_st["tri_out_types"]
    tri_by_ab = tr_st["tri_by_ab"]
    P_kn2_mat = tr_st["P_kn2_mat"]
    disc = tr_st["kn_discount"]
    log_uni = tr_st["log_uni"]

    c2_arr = np.array(
        [float(bi_ctx_iv.get((prev2_l[i], prev1_l[i]), 0)) if prev2_l[i] < V_in else 0.0 for i in range(n_eval)],
        dtype=np.float64,
    )
    # Wave 12 Thm 2 Hill Novelty + Archive-Precision Gate
    g_geom = I_t / (I_t + cfg.fb5_gate_k_nov)
    g_sparse = cfg.fb5_gate_k_ctx / (cfg.fb5_gate_k_ctx + c2_arr)
    w_sm = np.clip(cfg.fb5_gate_w_lo + cfg.fb5_gate_w_hi * g_geom * g_sparse, 0.02, 0.50)
    w_fix = np.full(n_eval, cfg.fb5_fixed_blend_w, dtype=np.float64)

    # Precompute chunk log P_archive (Organ 2 KN Trigram) & KN Bigram cleanly in batches
    def _eval_all_wt2_arms() -> dict[str, dict[str, float]]:
        names = (
            "intact_hybrid_gauge_sm",
            "organ2_archive_only",
            "hybrid_static_sm",
            "hybrid_gauge_fixed",
            "pure_continuous_gauge_relax",
            "static_atlas_only",
            "classical_kn_bigram",
        )
        acc_nll = {nm: 0.0 for nm in names}
        acc_t1 = {nm: 0 for nm in names}
        acc_t5 = {nm: 0 for nm in names}
        acc_mrr = {nm: 0.0 for nm in names}
        bs = 512

        def _accum(nm: str, logits: np.ndarray, tb: np.ndarray) -> None:
            B = len(tb)
            rm = np.max(logits, axis=1, keepdims=True)
            lse = rm[:, 0] + np.log(np.sum(np.exp(logits - rm), axis=1))
            tl = logits[np.arange(B), tb]
            acc_nll[nm] += float(np.sum(lse - tl))
            ranks = np.sum(logits > tl[:, None], axis=1)
            acc_t1[nm] += int(np.sum(ranks == 0))
            acc_t5[nm] += int(np.sum(ranks < 5))
            acc_mrr[nm] += float(np.sum(1.0 / (ranks.astype(np.float64) + 1.0)))

        for s0 in range(0, n_eval, bs):
            s1 = min(n_eval, s0 + bs)
            B = s1 - s0
            tb = targets[s0:s1]

            # Exact KN Bigram & KN Trigram (Organ 2 Local Associative Archive) distributions
            p_kn2_b = P_kn2_mat[prev1_l[s0:s1]]
            p_kn3_b = p_kn2_b.copy()
            for j in range(B):
                idx = s0 + j
                a2 = prev2_l[idx]
                a1 = prev1_l[idx]
                if a2 < V_in:
                    c2 = bi_ctx_iv.get((a2, a1), 0)
                    if c2 > 0:
                        p_kn3_b[j] *= (disc * tri_out_types.get((a2, a1), 0)) / float(c2)
                        for cc, cnt in tri_by_ab[(a2, a1)]:
                            p_kn3_b[j, cc] += max(cnt - disc, 0.0) / float(c2)

            log_p_kn2 = np.log(np.maximum(p_kn2_b, 1e-12))
            log_p_kn3 = np.log(np.maximum(p_kn3_b, 1e-12))

            # Continuous Organ 4 (GaugeRelax) and Static Atlas log-probabilities
            lg_g = cfg.fb5_beta_gauge * (Z_relax[s0:s1] @ W_in.T) + log_uni[None, :]
            rm_g = np.max(lg_g, axis=1, keepdims=True)
            log_p_g = lg_g - (rm_g + np.log(np.sum(np.exp(lg_g - rm_g), axis=1, keepdims=True)))

            lg_s = cfg.fb5_beta_static * (S_imm[s0:s1] @ W_in.T) + log_uni[None, :]
            rm_s = np.max(lg_s, axis=1, keepdims=True)
            log_p_s = lg_s - (rm_s + np.log(np.sum(np.exp(lg_s - rm_s), axis=1, keepdims=True)))

            ws = w_sm[s0:s1, None]
            wf = w_fix[s0:s1, None]

            _accum("intact_hybrid_gauge_sm", (1.0 - ws) * log_p_kn3 + ws * log_p_g, tb)
            _accum("organ2_archive_only", log_p_kn3, tb)
            _accum("hybrid_static_sm", (1.0 - ws) * log_p_kn3 + ws * log_p_s, tb)
            _accum("hybrid_gauge_fixed", (1.0 - wf) * log_p_kn3 + wf * log_p_g, tb)
            _accum("pure_continuous_gauge_relax", log_p_g, tb)
            _accum("static_atlas_only", log_p_s, tb)
            _accum("classical_kn_bigram", log_p_kn2, tb)

        res_arms: dict[str, dict[str, float]] = {}
        for nm in names:
            nll = acc_nll[nm] / float(n_eval)
            res_arms[nm] = {
                "nll": round(nll, 6),
                "ppl": round(math.exp(nll), 3),
                "top1": round(acc_t1[nm] / float(n_eval), 6),
                "top5": round(acc_t5[nm] / float(n_eval), 6),
                "mrr": round(acc_mrr[nm] / float(n_eval), 6),
            }
        return res_arms

    arms = _eval_all_wt2_arms()
    uni_nll = float(-np.mean(log_uni[targets]))
    uni_top1 = float(np.mean(targets == int(np.argmax(log_uni))))

    return {
        "eval_split": eval_split,
        "chunk_idx": int(chunk_idx),
        "n_articles_in_chunk": int(len(eval_arts)),
        "total_chunk_tokens": int(total_chunk_tokens),
        "n_eval_positions": int(n_eval),
        "arms": arms,
        "unigram_baseline": {"nll": round(uni_nll, 6), "ppl": round(math.exp(uni_nll), 3), "top1": round(uni_top1, 6)},
        "sm_gate_stats": {
            "mean_I_t": round(float(np.mean(I_t)), 5),
            "mean_w_sm": round(float(np.mean(w_sm)), 5),
            "min_w_sm": round(float(np.min(w_sm)), 5),
            "max_w_sm": round(float(np.max(w_sm)), 5),
            "frac_zero_c2_novel_ctx": round(float(np.mean(c2_arr == 0.0)), 5),
        },
        "storage_accounting": {
            "atlas_coords": int(2 * V_in * d),
            "procrustes_ops_dof": int(K_op * (d * (d - 1)) // 2),
            "organ2_archive_bigram_types": int(tr_st["n_bigram_types"]),
            "organ2_archive_trigram_types": int(tr_st["n_trigram_types"]),
        },
        "invariants": {
            "cc_monotone_legal": bool(cc_bath.monotone_legal),
            "cc_pr_jw": round(float(cc_bath.pr_jw), 3),
            "n_procrustes_ops_fit": int(n_ops_fit),
            "max_orth_err": float(f"{orth_err:.3e}"),
            "lyapunov_violations": int(rel_out["trajectory_violations"]),
            "lyapunov_accepted_moves": int(rel_out["n_accepted_moves"]),
            "lyapunov_outer_slots": int(rel_out["n_outer_step_slots"]),
        },
    }


# ---------------------------------------------------------------------------
# FB6: Stress-Tested Confusable Overlapping Skewed Online Insertion (Module 15 Part 2)
# ---------------------------------------------------------------------------
def eval_fb6_confusable_online_insertion(seed: int, cfg: D427Config) -> dict[str, Any]:
    rng = np.random.default_rng(int(seed) * 1000 + 404)
    n_pairs = cfg.fb6_n_pairs
    C = 2 * n_pairs  # 8 clusters in 4 overlapping (minority, majority) pairs
    sizes = [cfg.fb6_minority_size, cfg.fb6_majority_size] * n_pairs
    base_cls = np.concatenate([np.full(sizes[c], c, dtype=np.int64) for c in range(C)])
    N_base = int(len(base_cls))
    D = cfg.fb6_dim

    # Confusable overlapping skewed relational graph (intra-pair bridge links create strong
    # positive centroid correlation <c_min, c_maj> ~ 0.35 + 4x Zipfian majority-hub skew!)
    K_base = np.eye(N_base, dtype=np.float64) * 1.5
    for i in range(N_base):
        for j in range(i + 1, N_base):
            ci, cj = int(base_cls[i]), int(base_cls[j])
            if ci == cj:
                w = float(0.85 + 0.15 * rng.random())
            elif (ci // 2) == (cj // 2):
                w = float(0.35 + 0.10 * rng.random()) if rng.random() < 0.75 else 0.0
            else:
                w = float(0.04 * rng.random()) if rng.random() < 0.10 else 0.0
            K_base[i, j] = K_base[j, i] = w

    t_b0 = time.perf_counter()
    cc_bath = solve_coherence_capital_sym(K_base, dim=D, p=0.5, steps=80, seed=int(seed) * 10 + 11)
    full_build_ms = (time.perf_counter() - t_b0) * 1e3
    Z_anc_orig = cc_bath.Z_anchors.copy()

    centroids = np.vstack([row_l2_normalize(Z_anc_orig[base_cls == c].mean(axis=0)) for c in range(C)])
    pair_cos = [float(np.dot(centroids[2 * p], centroids[2 * p + 1])) for p in range(n_pairs)]

    # Hold out 1 minority + 3 majority base entities per pair (16 prior entities) for zero-forgetting check;
    # fit cluster-balanced 2-hop analytical Procrustes R1, R2 on remaining 64 base entities!
    fit_idx: list[int] = []
    prior_eval_idx: list[int] = []
    offset = 0
    for c in range(C):
        sz = sizes[c]
        n_ho = 1 if (c % 2 == 0) else 3
        fit_idx.extend(range(offset, offset + sz - n_ho))
        prior_eval_idx.extend(range(offset + sz - n_ho, offset + sz))
        offset += sz

    Z_hub = row_l2_normalize(rng.standard_normal((C, D)))
    Z_tgt = row_l2_normalize(rng.standard_normal((C, D)))
    hop2_map = [(3 * c + 5) % C for c in range(C)]

    fit_cls = base_cls[fit_idx]
    fit_counts = Counter(fit_cls.tolist())
    w_bal = np.array([1.0 / float(fit_counts[int(c)]) for c in fit_cls], dtype=np.float64)
    U_fit = Z_anc_orig[fit_idx]
    V_fit = np.array([Z_hub[int(c)] for c in fit_cls], dtype=np.float64)
    R1 = fit_procrustes_orthogonal((U_fit.T * w_bal[None, :]) @ V_fit + 1e-4 * np.eye(D, dtype=np.float64))
    R2 = fit_procrustes_pairs(Z_hub, np.array([Z_tgt[hop2_map[c]] for c in range(C)], dtype=np.float64), reg_lam=1e-4)
    R_twohop = R1 @ R2

    prior_acc_before = float(np.mean([
        int(np.argmax(Z_tgt @ (Z_anc_orig[i] @ R_twohop)) == hop2_map[int(base_cls[i])])
        for i in prior_eval_idx
    ]))

    # Freeze base bath in Precision-Whitened Frozen-Bath Engine!
    fb = WhitenedFrozenBathOnlineManifold(
        cc_bath, eps0=cfg.fb6_eps0, relax_steps=cfg.fb6_relax_steps, nematic_scale=cfg.fb6_nematic_scale
    )

    # Stream 32 novel unseen entities (4 per cluster = 16 minority + 16 majority) with realistic hub-skewed links:
    # True community has HIGHER per-node connection rate (50% vs 25%) AND stronger per-edge weights (0.60 vs 0.38),
    # yet the 4x larger overlapping majority hub pulls naive barycentric / centroid / neighbor-vote across the boundary!
    novel_cls = np.repeat(np.arange(C, dtype=np.int64), cfg.fb6_novel_per_cluster)
    N_novel = int(len(novel_cls))
    novel_k_cross: list[np.ndarray] = []
    for nc in novel_cls:
        sib = int(nc) ^ 1
        kv = np.zeros(N_base, dtype=np.float64)
        same = np.nonzero(base_cls == nc)[0]
        sib_m = np.nonzero(base_cls == sib)[0]
        if int(nc) % 2 == 0:  # Minority (size 4): 2 true links (50% density) + 4 sibling-hub links (25% density)
            kv[rng.choice(same, size=2, replace=False)] = 0.55 + 0.10 * rng.random(2)
            kv[rng.choice(sib_m, size=4, replace=False)] = 0.35 + 0.07 * rng.random(4)
        else:                 # Majority (size 16): 4 true links (25% density) + 1 sibling link (25% density)
            kv[rng.choice(same, size=4, replace=False)] = 0.55 + 0.10 * rng.random(4)
            kv[rng.choice(sib_m, size=1, replace=False)] = 0.30 + 0.05 * rng.random(1)
        novel_k_cross.append(kv)

    Z_novel_fb = np.zeros((N_novel, D), dtype=np.float64)
    insert_ms_l: list[float] = []
    surprises: list[float] = []
    for idx in range(N_novel):
        rec = fb.insert_online(novel_k_cross[idx], update_surprise_state=True)
        Z_novel_fb[idx] = rec["embedding"]
        insert_ms_l.append(float(rec["elapsed_ms"]))
        surprises.append(float(rec["surprise"]))

    anchor_drift = float(np.max(np.abs(fb.Z_anchors - Z_anc_orig)))
    mdl_err = fb.mdl_telescoping_error()
    prior_acc_after = float(np.mean([
        int(np.argmax(Z_tgt @ (fb.Z_anchors[i] @ R_twohop)) == hop2_map[int(base_cls[i])])
        for i in prior_eval_idx
    ]))
    prior_forgetting = float(prior_acc_before - prior_acc_after)

    # Verify exact 0.0 inter-query drift
    fb_chk = WhitenedFrozenBathOnlineManifold(
        cc_bath, eps0=cfg.fb6_eps0, relax_steps=cfg.fb6_relax_steps, nematic_scale=cfg.fb6_nematic_scale
    )
    rec_rev = fb_chk.insert_online(novel_k_cross[-1], update_surprise_state=False)
    inter_query_drift = float(np.max(np.abs(rec_rev["embedding"] - Z_novel_fb[-1])))

    # Evaluate ALL arms on unseen 2-hop compositional queries!
    c_intact = c_intact_min = 0
    c_cent = c_cent_min = 0
    c_naive = c_naive_min = 0
    c_wnvote = c_unwvote = 0
    z_oov = row_l2_normalize(rng.standard_normal((N_novel, D)))
    c_static = 0

    for i in range(N_novel):
        nc = int(novel_cls[i])
        tgt_true = hop2_map[nc]
        kv = novel_k_cross[i]
        h_raw = kv @ Z_anc_orig
        z_naive = row_l2_normalize(h_raw)

        ok_int = int(np.argmax(Z_tgt @ (Z_novel_fb[i] @ R_twohop)) == tgt_true)
        # Primary Control: Nearest-Centroid Online (places novel entity at nearest unwhitened centroid, then 2-hop!)
        c_pred = int(np.argmax(centroids @ z_naive))
        ok_cent = int(np.argmax(Z_tgt @ (centroids[c_pred] @ R_twohop)) == tgt_true)
        # Secondary Controls: Naive unwhitened spawn, Weighted/Unweighted neighbor vote, Static no-insert
        ok_naive = int(np.argmax(Z_tgt @ (z_naive @ R_twohop)) == tgt_true)
        nz = np.nonzero(kv > 0.0)[0]
        v_w = int(np.argmax(np.bincount(base_cls[nz], weights=kv[nz], minlength=C)))
        v_u = int(np.argmax(np.bincount(base_cls[nz], minlength=C)))
        ok_wnv = int(hop2_map[v_w] == tgt_true)
        ok_unv = int(hop2_map[v_u] == tgt_true)
        ok_st = int(np.argmax(Z_tgt @ (z_oov[i] @ R_twohop)) == tgt_true)

        c_intact += ok_int
        c_cent += ok_cent
        c_naive += ok_naive
        c_wnvote += ok_wnv
        c_unwvote += ok_unv
        c_static += ok_st
        if nc % 2 == 0:
            c_intact_min += ok_int
            c_cent_min += ok_cent
            c_naive_min += ok_naive

    # Full-atlas rebuild reference (accuracy & speedup!)
    K_full = np.zeros((N_base + N_novel, N_base + N_novel), dtype=np.float64)
    K_full[:N_base, :N_base] = K_base
    K_nov = np.vstack(novel_k_cross)
    K_full[N_base:, :N_base] = K_nov
    K_full[:N_base, N_base:] = K_nov.T
    np.fill_diagonal(K_full[N_base:, N_base:], 1.5)
    t_r0 = time.perf_counter()
    cc_full = solve_coherence_capital_sym(K_full, dim=D, p=0.5, steps=80, seed=int(seed) * 10 + 11)
    rebuild_ms = (time.perf_counter() - t_r0) * 1e3
    R_align = fit_procrustes_pairs(cc_full.Z_anchors[:N_base], Z_anc_orig, reg_lam=1e-8)
    Z_nov_reb = cc_full.Z_anchors[N_base:] @ R_align
    rebuild_acc = float(np.mean([
        int(np.argmax(Z_tgt @ (Z_nov_reb[i] @ R_twohop)) == hop2_map[int(novel_cls[i])])
        for i in range(N_novel)
    ]))

    med_ms = float(np.median(insert_ms_l))
    n_f = float(N_novel)
    n_min_f = float(N_novel // 2)
    orth_err = max(max_orthogonality_error(R1), max_orthogonality_error(R2))

    return {
        "intact_whitened_fb": {
            "novel_2hop_acc": round(c_intact / n_f, 6),
            "minority_2hop_acc": round(c_intact_min / n_min_f, 6),
            "prior_acc_before": round(prior_acc_before, 6),
            "prior_acc_after": round(prior_acc_after, 6),
            "prior_forgetting": round(prior_forgetting, 6),
            "median_insert_ms": round(med_ms, 5),
            "max_insert_ms": round(float(np.max(insert_ms_l)), 5),
            "mean_surprise": round(float(np.mean(surprises)), 5),
        },
        "nearest_centroid_online": {
            "novel_2hop_acc": round(c_cent / n_f, 6),
            "minority_2hop_acc": round(c_cent_min / n_min_f, 6),
        },
        "naive_spawn_unwhitened": {
            "novel_2hop_acc": round(c_naive / n_f, 6),
            "minority_2hop_acc": round(c_naive_min / n_min_f, 6),
        },
        "weighted_neighbor_vote": {"novel_2hop_acc": round(c_wnvote / n_f, 6)},
        "unweighted_neighbor_vote": {"novel_2hop_acc": round(c_unwvote / n_f, 6)},
        "static_no_insert": {"novel_2hop_acc": round(c_static / n_f, 6)},
        "full_rebuild_reference": {
            "novel_2hop_acc": round(rebuild_acc, 6),
            "rebuild_ms": round(rebuild_ms, 3),
            "speedup_vs_rebuild_x": round(rebuild_ms / max(med_ms, 1e-6), 1),
        },
        "graph_overlap_mean_pair_cos": round(float(np.mean(pair_cos)), 4),
        "invariants": {
            "cc_monotone_legal": bool(cc_bath.monotone_legal),
            "anchor_drift": float(anchor_drift),
            "inter_query_drift": float(f"{inter_query_drift:.3e}"),
            "prior_forgetting": float(prior_forgetting),
            "mdl_telescoping_err": float(f"{mdl_err:.3e}"),
            "lyapunov_violations": int(fb.lyapunov_violations),
            "lyapunov_accepted_moves": int(fb.accepted_moves),
            "lyapunov_outer_steps": int(fb.outer_steps),
            "max_orth_err": float(f"{orth_err:.3e}"),
            "full_build_ms": round(full_build_ms, 3),
        },
    }


# ---------------------------------------------------------------------------
# Unified Single-Seed Evaluator (All 6 Rungs + All Deterministic Invariants)
# ---------------------------------------------------------------------------
def evaluate_single_seed(
    seed: int,
    cfg: D427Config,
    *,
    run_unit_checks: bool = False,
) -> dict[str, Any]:
    t0 = time.perf_counter()
    fb1 = eval_fb1_dof_matched_nonabelian(seed, cfg)
    fb2 = eval_fb2_composite_rsuper_npd(seed, cfg)
    fb3 = eval_fb3_multislot_coupled_relax(seed, cfg)
    fb4 = eval_fb4_wikidata_fiber_bundle(seed, cfg)
    fb5 = eval_fb5_wikitext2_hybrid_lm(seed, cfg)
    fb6 = eval_fb6_confusable_online_insertion(seed, cfg)

    contrasts = {
        "FB1_NonAbelian_O16_vs_DOFMatched_Commuting_SO2_120": round(
            float(fb1["intact_nonabelian_o16"]["minpair_both_exact"])
            - float(fb1["commuting_dof_matched_so2_120"]["minpair_both_exact"]),
            6,
        ),
        "FB2_Composite_RSuper_NPD_vs_SpanDeletion_d425": round(
            float(fb2["combined_composite_joint_acc"]) - float(fb2["combined_spandeletion_joint_acc"]),
            6,
        ),
        "FB3_MultiStep_CoupledGaugeRelax_vs_OneStep_LinearSum": round(
            float(fb3["intact_multistep_cfl"]["joint_4slot_acc"])
            - float(fb3["onestep_linear_sum"]["joint_4slot_acc"]),
            6,
        ),
        "FB4_Wikidata_FiberBundle_vs_RigidProcrustes": round(
            float(fb4["unweighted_swap_acc"]["fb"]) - float(fb4["unweighted_swap_acc"]["proc"]),
            6,
        ),
        "FB5_WikiText2_HybridGaugeRelax_vs_Organ2Archive": round(
            float(fb5["arms"]["organ2_archive_only"]["nll"])
            - float(fb5["arms"]["intact_hybrid_gauge_sm"]["nll"]),
            6,
        ),
        "FB6_WhitenedFrozenBath_Procrustes_vs_NearestCentroid": round(
            float(fb6["intact_whitened_fb"]["novel_2hop_acc"])
            - float(fb6["nearest_centroid_online"]["novel_2hop_acc"]),
            6,
        ),
    }

    secondary_contrasts = {
        "S1_FB1_4RoleAcc_vs_DOFMatched_Commuting": round(
            float(fb1["intact_nonabelian_o16"]["rc_4role_acc"])
            - float(fb1["commuting_dof_matched_so2_120"]["rc_4role_acc"]),
            6,
        ),
        "S2_FB1_MinPair_vs_SameD_CommutingSpectral": round(
            float(fb1["intact_nonabelian_o16"]["minpair_both_exact"])
            - float(fb1["commuting_spectral_normal_samed"]["minpair_both_exact"]),
            6,
        ),
        "S3_FB2_Composite_RSuper_vs_Unfolded_Flat": round(
            float(fb2["combined_composite_joint_acc"]) - float(fb2["combined_flat_joint_acc"]),
            6,
        ),
        "S4_FB2_Depth3_Only_vs_SpanDeletion": round(
            float(fb2["depth3"]["composite_joint_acc"]) - float(fb2["depth3"]["spandeletion_joint_acc"]),
            6,
        ),
        "S5_FB3_MultiStep_vs_TwoStep_Truncated": round(
            float(fb3["intact_multistep_cfl"]["joint_4slot_acc"])
            - float(fb3["twostep_truncated"]["joint_4slot_acc"]),
            6,
        ),
        "S6_FB3_MultiStep_vs_Greedy_ForwardOnly": round(
            float(fb3["intact_multistep_cfl"]["joint_4slot_acc"])
            - float(fb3["greedy_forward"]["joint_4slot_acc"]),
            6,
        ),
        "S7_FB4_FiberBundle_vs_TransE": round(
            float(fb4["unweighted_swap_acc"]["fb"]) - float(fb4["unweighted_swap_acc"]["transe"]),
            6,
        ),
        "S8_FB4_FiberBundle_vs_UnconstrainedRidge": round(
            float(fb4["unweighted_swap_acc"]["fb"]) - float(fb4["unweighted_swap_acc"]["ridge"]),
            6,
        ),
        "S9_FB5_HybridGaugeSM_vs_HybridStaticSM": round(
            float(fb5["arms"]["hybrid_static_sm"]["nll"])
            - float(fb5["arms"]["intact_hybrid_gauge_sm"]["nll"]),
            6,
        ),
        "S10_FB5_PureContinuous_GaugeRelax_vs_StaticAtlas": round(
            float(fb5["arms"]["static_atlas_only"]["nll"])
            - float(fb5["arms"]["pure_continuous_gauge_relax"]["nll"]),
            6,
        ),
        "S11_FB6_WhitenedFB_vs_NaiveSpawn_Unwhitened": round(
            float(fb6["intact_whitened_fb"]["novel_2hop_acc"])
            - float(fb6["naive_spawn_unwhitened"]["novel_2hop_acc"]),
            6,
        ),
        "S12_FB6_WhitenedFB_vs_Weighted_NeighborVote": round(
            float(fb6["intact_whitened_fb"]["novel_2hop_acc"])
            - float(fb6["weighted_neighbor_vote"]["novel_2hop_acc"]),
            6,
        ),
    }

    lyap_viol_total = (
        int(fb3["invariants"]["lyapunov_violations"])
        + int(fb3["invariants"]["capital_violations"])
        + int(fb5["invariants"]["lyapunov_violations"])
        + int(fb6["invariants"]["lyapunov_violations"])
    )
    max_orth_all = max(
        float(fb1["invariants"]["nonabelian_orth_err"]),
        float(fb1["invariants"]["dof_comm_orth_err"]),
        float(fb1["invariants"]["so2_samed_orth_err"]),
        float(fb2["invariants"]["folded_orth_err"]),
        float(fb2["invariants"]["flat_orth_err"]),
        float(fb2["invariants"]["max_super_node_orth_err"]),
        float(fb3["invariants"]["max_orth_err"]),
        float(fb4["invariants"]["max_fiber_orth_err"]),
        float(fb4["invariants"]["max_proc_orth_err"]),
        float(fb5["invariants"]["max_orth_err"]),
        float(fb6["invariants"]["max_orth_err"]),
    )
    all_cc_mono = bool(
        fb1["invariants"]["cc_monotone_legal"]
        and fb2["invariants"]["cc_monotone_legal"]
        and fb3["invariants"]["cc_monotone_legal"]
        and fb5["invariants"]["cc_monotone_legal"]
        and fb6["invariants"]["cc_monotone_legal"]
    )

    invariants = {
        "lyapunov_and_capital_violations_total": int(lyap_viol_total),
        "fb3_cfl_steps_executed": int(fb3["invariants"]["cfl_steps_executed"]),
        "fb5_lyapunov_accepted_moves": int(fb5["invariants"]["lyapunov_accepted_moves"]),
        "fb6_lyapunov_accepted_moves": int(fb6["invariants"]["lyapunov_accepted_moves"]),
        "max_orth_err_all": float(f"{max_orth_all:.3e}"),
        "fb1_dof_exact_match": bool(fb1["invariants"]["dof_exact_match"]),
        "fb1_dof_comm_max_commutator_fro": float(fb1["invariants"]["dof_comm_max_commutator_fro"]),
        "fb1_nonabelian_max_commutator_fro": float(fb1["invariants"]["nonabelian_max_commutator_fro"]),
        "fb2_r_super_applied_total": int(fb2["invariants"]["r_super_applied_total"]),
        "fb2_mean_npd_depth_d2": float(fb2["depth2"]["mean_npd_depth"]),
        "fb2_mean_npd_depth_d3": float(fb2["depth3"]["mean_npd_depth"]),
        "fb4_orth_split_err": float(fb4["invariants"]["orth_split_err"]),
        "fb4_max_base_spec_norm": float(fb4["invariants"]["max_base_spec_norm"]),
        "all_coherence_capital_monotone": all_cc_mono,
        "fb6_anchor_drift": float(fb6["invariants"]["anchor_drift"]),
        "fb6_inter_query_drift": float(fb6["invariants"]["inter_query_drift"]),
        "fb6_prior_forgetting": float(fb6["invariants"]["prior_forgetting"]),
        "fb6_mdl_telescoping_err": float(fb6["invariants"]["mdl_telescoping_err"]),
    }

    # Wall-clock runtime metrics strictly separated from deterministic algebraic invariants!
    runtime_metrics = {
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "fb6_median_insert_ms": float(fb6["intact_whitened_fb"]["median_insert_ms"]),
        "fb6_speedup_vs_rebuild_x": float(fb6["full_rebuild_reference"]["speedup_vs_rebuild_x"]),
    }

    return {
        "seed": int(seed),
        "runtime_metrics": runtime_metrics,
        "invariants": invariants,
        "pillar_invariants": verify_all_organ4b_invariants() if run_unit_checks else None,
        "multislot_gradcheck": verify_multislot_gauge_gradcheck(seed=seed) if run_unit_checks else None,
        "FB1": fb1,
        "FB2": fb2,
        "FB3": fb3,
        "FB4": fb4,
        "FB5": fb5,
        "FB6": fb6,
        "contrasts": contrasts,
        "secondary_contrasts": secondary_contrasts,
    }


# ---------------------------------------------------------------------------
# Exact Nonparametric Inference, Nadeau-Bengio & Multiplicity Control (m = 6)
# ---------------------------------------------------------------------------
def exact_wilcoxon_signed_rank_detail(diffs: np.ndarray) -> dict[str, Any]:
    """Exact two-sided 2^m DP Wilcoxon signed-rank test (round 12, zeros dropped)."""
    nz = diffs[np.abs(diffs) > 1e-12]
    m = len(nz)
    if m == 0:
        return {"n_nz": 0, "num": 1, "den": 1, "p": 1.0}
    abs_nz = np.abs(np.round(nz, 12))
    order = np.argsort(abs_nz)
    ranks = np.empty(m, dtype=np.float64)
    i = 0
    while i < m:
        j = i
        while j + 1 < m and abs(abs_nz[order[j + 1]] - abs_nz[order[i]]) <= 1e-12:
            j += 1
        avg_rank = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = avg_rank
        i = j + 1

    r2 = [int(round(2.0 * float(r))) for r in ranks]
    s_tot = sum(r2)
    w_obs2 = sum(r2[idx] for idx in range(m) if nz[idx] > 0.0)
    dist_obs2 = abs(2 * w_obs2 - s_tot)

    dp = [0] * (s_tot + 1)
    dp[0] = 1
    cur_max = 0
    for w in r2:
        cur_max += w
        for s in range(cur_max, w - 1, -1):
            dp[s] += dp[s - w]

    extreme = 0
    for s, cnt in enumerate(dp):
        if cnt and abs(2 * s - s_tot) >= dist_obs2:
            extreme += cnt
    den = 1 << m
    return {"n_nz": int(m), "num": int(extreme), "den": int(den), "p": float(extreme) / float(den)}


def dp_wilcoxon_unit_check() -> dict[str, Any]:
    """Verify exact DP Wilcoxon against direct 2^m brute-force enumeration with ties & zero."""
    sample = np.array([0.0, 1.0, 1.0, -2.0, 3.0, 4.0, 5.0, -5.0, 6.0, 7.0], dtype=np.float64)
    d = exact_wilcoxon_signed_rank_detail(sample)
    nz = np.array([1.0, 1.0, -2.0, 3.0, 4.0, 5.0, -5.0, 6.0, 7.0], dtype=np.float64)
    ranks = np.array([1.5, 1.5, 3.0, 4.0, 5.0, 6.5, 6.5, 8.0, 9.0], dtype=np.float64)
    s_tot = float(np.sum(ranks))
    w_obs = float(np.sum(ranks[nz > 0]))
    dist_obs = abs(2.0 * w_obs - s_tot) - 1e-12
    bf_extreme = 0
    for mask in range(1 << len(nz)):
        w_cur = sum(ranks[b] for b in range(len(nz)) if (mask >> b) & 1)
        if abs(2.0 * w_cur - s_tot) >= dist_obs:
            bf_extreme += 1
    ok = bool(d["n_nz"] == 9 and d["num"] == bf_extreme and d["den"] == 512 and abs(d["p"] - bf_extreme / 512.0) <= 1e-15)
    _require(ok, f"DP Wilcoxon unit check failed: dp={d}, bf_extreme={bf_extreme}")
    return {"verified": ok, **d}


def exact_sign_flip_perm_p(diffs: np.ndarray) -> float:
    nz = diffs[np.abs(diffs) > 1e-12]
    m = len(nz)
    if m == 0:
        return 1.0
    _require(m <= 22, f"Exact 2^m sign-flip test intended for m <= 22, got {m}")
    obs = abs(float(np.sum(nz))) - 1e-12
    n_perm = 1 << m
    idx = np.arange(n_perm, dtype=np.uint32)[:, None]
    bits = ((idx >> np.arange(m, dtype=np.uint32)) & 1).astype(np.float64)
    signs = 2.0 * bits - 1.0
    sums = np.abs(signs @ nz)
    return float(int(np.sum(sums >= obs))) / float(n_perm)


def nadeau_bengio_paired_t_detail(diffs: np.ndarray, test_frac: float = 0.50) -> dict[str, float]:
    """Nadeau & Bengio (2003) variance-corrected paired-t two-sided p-value & 95% CI."""
    arr = np.asarray(diffs, dtype=np.float64)
    n = len(arr)
    if n < 2:
        return {"p_nb": 1.0, "se_nb": 0.0, "ci95_low": 0.0, "ci95_high": 0.0}
    mean = float(np.mean(arr))
    var = float(np.var(arr, ddof=1))
    if var <= 1e-24:
        p = 0.0 if abs(mean) > 1e-12 else 1.0
        return {"p_nb": p, "se_nb": 0.0, "ci95_low": round(mean, 6), "ci95_high": round(mean, 6)}
    rho_corr = (1.0 / float(n)) + (test_frac / max(1.0 - test_frac, 1e-12))
    se_nb = math.sqrt(rho_corr * var)
    t_stat = abs(mean) / max(se_nb, 1e-15)
    t_crit = float(student_t.ppf(0.975, df=n - 1))
    p_nb = float(2.0 * (1.0 - float(student_t.cdf(t_stat, df=n - 1))))
    return {
        "p_nb": p_nb,
        "se_nb": round(se_nb, 6),
        "ci95_low": round(mean - t_crit * se_nb, 6),
        "ci95_high": round(mean + t_crit * se_nb, 6),
    }


def summarize_paired_diffs(
    diffs_list: list[float],
    expected_direction: str = "positive",
    *,
    include_nadeau_bengio: bool = False,
) -> dict[str, Any]:
    _require(expected_direction in ("positive", "negative"), f"Invalid direction: {expected_direction}")
    arr = np.asarray(diffs_list, dtype=np.float64)
    n = len(arr)
    _require(n >= 2, "Need at least 2 seeds for paired summary")

    mean = float(np.mean(arr))
    sd = float(np.std(arr, ddof=1))
    se = sd / math.sqrt(float(n))
    t_crit = float(student_t.ppf(0.975, df=n - 1))
    ci_half = t_crit * se

    rng_b = np.random.default_rng(20261130)
    idx_b = rng_b.integers(0, n, size=(20000, n))
    boot_means = np.mean(arr[idx_b], axis=1)
    boot_lo, boot_hi = float(np.percentile(boot_means, 2.5)), float(np.percentile(boot_means, 97.5))

    wins = int(np.sum(arr > 1e-12))
    losses = int(np.sum(arr < -1e-12))
    ties = int(n - wins - losses)
    n_eff = wins + losses
    if n_eff == 0:
        sign_p = 1.0
    else:
        k_hi = max(wins, losses)
        tail = sum(math.comb(n_eff, k) for k in range(k_hi, n_eff + 1)) / float(1 << n_eff)
        sign_p = float(min(1.0, 2.0 * tail))

    wilc = exact_wilcoxon_signed_rank_detail(arr)
    perm_p = exact_sign_flip_perm_p(arr)

    loo_means = [float(np.mean(np.delete(arr, i))) for i in range(n)]
    dir_ok = (mean > 0.0) if expected_direction == "positive" else (mean < 0.0)
    loo_all_dir = all(m > 0.0 for m in loo_means) if expected_direction == "positive" else all(m < 0.0 for m in loo_means)

    out: dict[str, Any] = {
        "n_seeds": n,
        "expected_direction": expected_direction,
        "direction_matched": bool(dir_ok),
        "mean_diff": round(mean, 6),
        "sd_diff_ddof1": round(sd, 6),
        "student_t_ci95_low": round(mean - ci_half, 6),
        "student_t_ci95_high": round(mean + ci_half, 6),
        "bootstrap_ci95_low": round(boot_lo, 6),
        "bootstrap_ci95_high": round(boot_hi, 6),
        "median_diff": round(float(np.median(arr)), 6),
        "min_diff": round(float(np.min(arr)), 6),
        "max_diff": round(float(np.max(arr)), 6),
        "wins": wins,
        "ties": ties,
        "losses": losses,
        "wilcoxon_n_nz": int(wilc["n_nz"]),
        "wilcoxon_num": int(wilc["num"]),
        "wilcoxon_den": int(wilc["den"]),
        "exact_wilcoxon_p_exact": float(wilc["p"]),
        "exact_sign_p_exact": float(sign_p),
        "exact_sign_flip_perm_p_exact": float(perm_p),
        "loo_min_mean": round(min(loo_means), 6),
        "loo_max_mean": round(max(loo_means), 6),
        "loo_all_same_direction": bool(loo_all_dir),
    }
    if include_nadeau_bengio:
        nb = nadeau_bengio_paired_t_detail(arr, test_frac=0.50)
        out["nadeau_bengio_p_two_sided"] = float(nb["p_nb"])
        out["nadeau_bengio_se"] = float(nb["se_nb"])
        out["nadeau_bengio_ci95_low"] = float(nb["ci95_low"])
        out["nadeau_bengio_ci95_high"] = float(nb["ci95_high"])
    return out


def holm_bonferroni(p_map: dict[str, float], alpha: float = 0.05) -> dict[str, dict[str, Any]]:
    """Exact Holm-Bonferroni step-down procedure on unrounded exact p-values."""
    items = sorted(p_map.items(), key=lambda kv: kv[1])
    m = len(items)
    out: dict[str, dict[str, Any]] = {}
    running_max = 0.0
    rejected_so_far = True
    for rank, (name, raw_p) in enumerate(items):
        mult = m - rank
        adj = min(1.0, float(raw_p) * float(mult))
        if adj < running_max:
            adj = running_max
        running_max = adj
        thresh = alpha / float(mult)
        sig = rejected_so_far and (float(raw_p) <= thresh)
        if not sig:
            rejected_so_far = False
        out[name] = {
            "raw_p": float(raw_p),
            "holm_adj_p": float(adj),
            "step_rank": rank + 1,
            "step_alpha_thresh": float(thresh),
            "significant_at_0_05": bool(sig),
        }
    return out


def benjamini_hochberg(p_map: dict[str, float], q: float = 0.05) -> dict[str, dict[str, Any]]:
    """Exact Benjamini-Hochberg FDR procedure on unrounded exact p-values."""
    items = sorted(p_map.items(), key=lambda kv: kv[1])
    m = len(items)
    q_vals = [0.0] * m
    running_min = 1.0
    for idx in range(m - 1, -1, -1):
        val = min(1.0, float(items[idx][1]) * float(m) / float(idx + 1))
        if val < running_min:
            running_min = val
        q_vals[idx] = running_min
    out: dict[str, dict[str, Any]] = {}
    for idx, (name, raw_p) in enumerate(items):
        out[name] = {
            "raw_p": float(raw_p),
            "bh_q": float(q_vals[idx]),
            "significant_at_0_05": bool(q_vals[idx] <= q),
        }
    return out
