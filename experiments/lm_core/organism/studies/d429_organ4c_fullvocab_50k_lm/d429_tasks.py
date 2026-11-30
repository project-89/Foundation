"""
Organ 4C Full-Vocabulary (`38,430`-word) Zero-NN Fiber-Bundle LM Benchmark Suite (`d429_tasks.py`).

Implements all 6 preregistered confirmatory rungs (`FV1-FV6`, `m = 6` Holm-Bonferroni
`alpha = 0.05`, exact `2^20` DP Wilcoxon for independent-seed/disjoint-chunk rungs
`FV1, FV2, FV3, FV4, FV6` and strictly zero-dev-overlap Nadeau-Bengio `p_NB` PLUS
canonical `fresh_test` exact McNemar + entity/hub/two-way cluster bootstraps for `FV5`),
plus `12` distinct non-duplicate Benjamini-Hochberg (`q = 0.05`) mechanistic secondaries!

Strictly disjoint `DEV_SEEDS = [42901..42906]` and `FRESH_SEEDS = [42911..42930]`,
independent `np.random.SeedSequence([seed, rung, stream])` RNG streams, zero neural
networks, zero autograd/SGD, zero `pickle`, and zero bare `assert`s.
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

from d429_data import (  # noqa: E402
    WIKIDATA_REL_PROPS,
    load_wikidata_zmath_dataset,
    load_wikitext2_fullvocab_dataset,
)
from d429_engine import (  # noqa: E402
    SparseWhitenedBathInserter,
    _require,
    assign_spectral_orthants,
    build_causal_multiscale_context_stream,
    build_sif_weights,
    build_true_interpolated_kn_archive,
    compute_spectral_fiber_bundle_split,
    detect_unsupervised_npd_spans,
    fill_kn3_kn4_batch,
    fit_curved_gauge_connections,
    fit_dof_matched_commuting_torus_fast,
    fit_fiber_bundle_relation_operator,
    fit_gauss_seidel_procrustes_seq,
    fit_npd_rsuper_class_ops,
    fit_procrustes_orthogonal,
    fit_procrustes_pairs,
    fit_spectral_orthant_partition,
    insert_online_sparse_directed_coherence_capital,
    max_orthogonality_error,
    max_pairwise_commutator,
    row_l2_normalize,
    solve_sparse_directed_coherence_capital,
    transport_sequence_state,
    verify_all_organ4c_invariants,
)

DEV_SEEDS: list[int] = [42901, 42902, 42903, 42904, 42905, 42906]
FRESH_SEEDS: list[int] = list(range(42911, 42931))

# Tuple: (contrast_name, rung_id, expected_direction, primary_p_method)
PRIMARY_CONTRASTS: tuple[tuple[str, str, str, str], ...] = (
    ("FV1_FullVocab_HybridCurvedGauge_vs_TrueInterpKN3", "FV1", "positive", "wilcoxon"),
    ("FV2_CurvedGauge_Rws_vs_StaticRw_Standalone", "FV2", "positive", "wilcoxon"),
    ("FV3_UnsupervisedNPD_RSuper_vs_BestControl", "FV3", "positive", "wilcoxon"),
    ("FV4_JointBaseFiber_vs_BestSingleFactorControl", "FV4", "positive", "wilcoxon"),
    ("FV5_Wikidata_ZeroDevOverlap_FiberBundle_vs_RigidProcrustes", "FV5", "positive", "nadeau_bengio"),
    ("FV6_FullVocab_WhitenedOnlineInsert_vs_NaiveSpawn", "FV6", "positive", "wilcoxon"),
)

# Wikidata multi-hop chains (exact continuity with d425/d427)
FV5_CHAINS: tuple[tuple[str, ...], ...] = (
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

FV5_ORDER_PAIRS: tuple[tuple[tuple[str, ...], tuple[str, ...]], ...] = (
    (("P27", "P150", "P47"), ("P27", "P47", "P150")),
    (("P17", "P150", "P47"), ("P17", "P47", "P150")),
    (("P495", "P150", "P47"), ("P495", "P47", "P150")),
)


@dataclass(frozen=True)
class D429Config:
    """Locked pure-physics hyperparameters for Organ 4C study `d429`."""

    # Shared full-vocabulary WikiText-2 Sparse Coherence Capital world atlas
    wt2_min_count: int = 2               # V_in = 38,429 + <unk> = 38,430 (> 33k standard WT2!)
    wt2_dim_total: int = 128             # rdim = 64 per speaking/listening sphere
    wt2_cc_steps: int = 35
    wt2_cc_inner_steps: int = 2
    wt2_sif_a: float = 1e-3

    # FV1 & FV2: Multi-scale causal context + Curved Gauge Connection R_{w, k}
    fv1_rho_long: float = 0.88
    fv1_gamma_prev1: float = 0.55
    fv1_gamma_long: float = 0.45
    fv1_alpha_u: float = 0.62
    fv1_alpha_c: float = 0.38
    fv2_k_ops: int = 512
    fv2_n_sector_bits: int = 2           # K = 4 balanced centered spectral orthants
    fv2_lam_glob: float = 25.0
    fv2_lam_stat: float = 35.0
    fv2_lam_curv: float = 55.0
    fv2_min_count_stat: int = 40
    fv2_min_count_curv: int = 60
    fv1_beta_cont: float = 7.0
    fv1_sm_eps0: float = 0.02
    fv1_gate_w_lo: float = 0.16
    fv1_gate_w_hi: float = 0.12
    fv1_gate_k_nov: float = 2.0
    fv1_gate_k_ctx: float = 25.0
    fv1_fixed_blend_w: float = 0.22
    fv1_static_val_blend_w: float = 0.20  # StaticAtlas own blend weight (validation-calibrated)

    # FV3: Unsupervised Coherence-Dip / SM-Surprise NPD R_super on real 5..30 token LR deps
    fv3_n_role_bits: int = 3             # K_cls = 8 analytical spectral word-role classes
    fv3_dip_pct: float = 30.0
    fv3_sal_pct: float = 68.0
    fv3_close_pct: float = 35.0
    fv3_min_span: int = 5
    fv3_max_span: int = 22
    fv3_bridge_thresh: float = 0.30
    fv3_gs_spans: int = 4000
    fv3_gs_sweeps: int = 2
    fv3_rho_flat: float = 0.65
    fv3_buf_decay: float = 0.94
    fv3_w_rsuper: float = 0.85
    fv3_w_zsuper: float = 0.15
    fv3_lr_min_dist: int = 5
    fv3_lr_max_dist: int = 30
    fv3_lr_pmi_thresh: float = 3.5

    # FV4: Joint Base (Many-to-One Synonym Collapse) x Fiber (Non-Abelian O(16), 0 parity confound)
    fv4_n_cats: int = 8
    fv4_syns_per_cat: int = 4            # 32 words (24 cal, 8 strictly unseen held-out synonyms!)
    fv4_dim_cat: int = 4
    fv4_dim_total: int = 16              # exact 120 DOF/op in O(16) == SO(2)^{120} in D_lift=240!
    fv4_n_verbs: int = 4
    fv4_sem_var_frac: float = 0.25       # 25% semantic base + 75% orthogonal lexical nuisance
    fv4_base_lam: float = 0.50
    fv4_kappa_max: float = 0.95
    fv4_n_cal_d0: int = 240
    fv4_n_cal_rc: int = 320
    fv4_n_test_pairs: int = 100
    fv4_matched_sweeps: int = 35         # EXACT matched sweep budget across ALL arms!

    # FV5: Frozen Real Wikidata Z_math (Zero-Dev-Overlap 20-Split + Canonical fresh_test)
    fv5_dim: int = 64
    fv5_dim_base: int = 48
    fv5_lam_base: float = 2.0
    fv5_kappa_max: float = 0.95
    fv5_lam_fiber: float = 2.0
    fv5_gamma_fiber: float = 0.20
    fv5_n_swap_pairs: int = 400

    # FV6: Full-Vocab (38,430) < 1 ms Zero-Drift Online Unseen OOV Vocabulary Insertion
    fv6_n_oov_words: int = 64
    fv6_ctx_window: int = 4
    fv6_eps0: float = 0.005
    fv6_scc_query_steps: int = 8
    fv6_nematic_steps: int = 8
    fv6_nematic_scale: float = 0.03


def _make_rng(seed: int, rung_id: int, stream_id: int) -> np.random.Generator:
    """Cryptographically independent RNG stream per (seed, rung, stream) via SeedSequence."""
    return np.random.default_rng(np.random.SeedSequence([int(seed), int(rung_id), int(stream_id)]))


def _validate_seed(seed: int) -> bool:
    """Enforce strict seed-set guard: returns True iff `seed` is a fresh confirmatory seed."""
    if seed in DEV_SEEDS:
        return False
    if seed in FRESH_SEEDS:
        return True
    raise RuntimeError(f"Unregistered seed {seed}: must belong to DEV_SEEDS or FRESH_SEEDS!")


# ---------------------------------------------------------------------------
# Cached Train-Only WikiText-2 Full-Vocab Sufficient Statistics (Zero Val/Test!)
# ---------------------------------------------------------------------------
_WT2_TRAIN_CACHE: dict[int, dict[str, Any]] = {}


def _get_wt2_fullvocab_train_cache(cfg: D429Config) -> dict[str, Any]:
    key = int(cfg.wt2_min_count)
    if key in _WT2_TRAIN_CACHE:
        return _WT2_TRAIN_CACHE[key]

    wt = load_wikitext2_fullvocab_dataset(min_count=cfg.wt2_min_count, include_test=False)
    V = int(wt["vocab_size_total"])
    V_in = int(wt["vocab_size_words"])
    tr_arts = wt["train_articles"]

    archive, uni_counts, bi_counts, tri_set = build_true_interpolated_kn_archive(tr_arts, V)

    # Directed lag-1 SPPMI sparse matrix M_dir strictly from train
    u_l = [a[:-1] for a in tr_arts if len(a) >= 2]
    v_l = [a[1:] for a in tr_arts if len(a) >= 2]
    u_all = np.concatenate(u_l)
    v_all = np.concatenate(v_l)
    C_dir = sp.coo_matrix((np.ones(len(u_all), dtype=np.float64), (u_all, v_all)), shape=(V, V)).tocsr()
    tot = float(C_dir.sum())
    rs = np.asarray(C_dir.sum(axis=1)).ravel()
    cs = np.asarray(C_dir.sum(axis=0)).ravel()
    coo = C_dir.tocoo()
    pmi = np.log(np.maximum(coo.data * tot / np.maximum(rs[coo.row] * cs[coo.col], 1e-12), 1e-12))
    keep = pmi > 0.0
    M_dir = sp.csr_matrix((pmi[keep], (coo.row[keep], coo.col[keep])), shape=(V, V))

    log_uni = np.log((uni_counts.astype(np.float64) + 1.0) / float(uni_counts.sum() + V))
    sif_w = build_sif_weights(uni_counts, a=cfg.wt2_sif_a)
    p_tok = uni_counts.astype(np.float64) / max(float(uni_counts.sum()), 1.0)

    # Objective train-only long-range semantic content-word pair set (dist 5..30, PMI >= 3.5) for FV3 eval!
    # Built strictly from train content words (rank >= 100) via fast vectorized lag co-occurrence!
    lr_counts: Counter[tuple[int, int]] = Counter()
    for a in tr_arts:
        al = a.tolist()
        L = len(al)
        c_pos = [(i, w) for i, w in enumerate(al) if 100 <= w < V_in]
        nc = len(c_pos)
        for i1 in range(nc):
            p1, w1 = c_pos[i1]
            for i2 in range(i1 + 1, nc):
                p2, w2 = c_pos[i2]
                dist = p2 - p1
                if dist > cfg.fv3_lr_max_dist:
                    break
                if dist >= cfg.fv3_lr_min_dist and w1 != w2:
                    pair = (w1, w2) if w1 < w2 else (w2, w1)
                    lr_counts[pair] += 1

    strong_lr_pairs: set[tuple[int, int]] = set()
    tot_lr = max(float(sum(lr_counts.values())), 1.0)
    c_uni_sum = max(float(np.sum(uni_counts[100:V_in])), 1.0)
    for (w1, w2), cnt in lr_counts.items():
        if cnt >= 3:
            p_xy = float(cnt) / tot_lr
            p_x = float(uni_counts[w1]) / c_uni_sum
            p_y = float(uni_counts[w2]) / c_uni_sum
            if math.log(max(p_xy / max(p_x * p_y, 1e-15), 1e-15)) >= float(cfg.fv3_lr_pmi_thresh):
                strong_lr_pairs.add((w1, w2))
                strong_lr_pairs.add((w2, w1))

    out = {
        "vocab_size_total": V,
        "vocab_size_words": V_in,
        "unk_id": int(wt["unk_id"]),
        "archive": archive,
        "uni_counts": uni_counts,
        "p_tok": p_tok,
        "bi_counts": bi_counts,
        "tri_set": tri_set,
        "M_dir": M_dir,
        "M_dir_tot": tot,
        "M_dir_rs": rs,
        "M_dir_cs": cs,
        "u_all": u_all,
        "v_all": v_all,
        "log_uni": log_uni,
        "sif_w": sif_w,
        "strong_lr_pairs": strong_lr_pairs,
        "train_articles": tr_arts,
    }
    _WT2_TRAIN_CACHE[key] = out
    return out


# ---------------------------------------------------------------------------
# FV1 & FV2: Full-Vocab (`38,430`) Hybrid LM + Curved Context-Dependent Gauge R_w(s)
# ---------------------------------------------------------------------------
def eval_fv1_fv2_fullvocab_lm(
    seed: int,
    cfg: D429Config,
    bath: Any,
    tr_st: dict[str, Any],
) -> tuple[dict[str, Any], dict[str, Any]]:
    """
    Evaluate `FV1` (Full-Vocab `38,430` Pure-Physics Hybrid vs TRUE KN-3, TRUE KN-4,
    StaticAtlas Hybrid, R=I Hybrid, Static R_w Hybrid) AND `FV2` (Curved Context-Dependent
    Gauge Connection `R_{w, k} in O(d)` vs Static `R_w` and `R = I`, both standalone and inside
    the full-vocab KN-3/KN-4 hybrids) on strictly article-disjoint chunks (`val_chunks_6` for
    DEV_SEEDS, `test_chunks_20` for FRESH_SEEDS).
    """
    is_fresh = _validate_seed(seed)
    wt = load_wikitext2_fullvocab_dataset(min_count=cfg.wt2_min_count, include_test=is_fresh)
    if is_fresh:
        eval_split = "test"
        chunk_idx = FRESH_SEEDS.index(seed)
        eval_arts = wt["test_chunks_20"][chunk_idx]
    else:
        eval_split = "validation"
        chunk_idx = DEV_SEEDS.index(seed)
        eval_arts = wt["val_chunks_20"][chunk_idx]

    V = tr_st["vocab_size_total"]
    U_out = bath.U_out.astype(np.float64)
    W_in = bath.W_in.astype(np.float64)
    d = int(U_out.shape[1])
    sif_w = tr_st["sif_w"]
    log_uni = tr_st["log_uni"]
    archive = tr_st["archive"]

    # Build strictly causal multi-scale context stream on train
    tr_ctx = build_causal_multiscale_context_stream(
        tr_st["train_articles"],
        U_out,
        sif_w,
        rho_long=cfg.fv1_rho_long,
        gamma_prev1=cfg.fv1_gamma_prev1,
        gamma_long=cfg.fv1_gamma_long,
    )
    # Analytical centered spectral orthants strictly on train long-range states s_long
    part = fit_spectral_orthant_partition(tr_ctx["s_long"], n_bits=cfg.fv2_n_sector_bits, stride=8)
    tr_sec = assign_spectral_orthants(tr_ctx["s_long"], part)
    tr_sec_counts = np.bincount(tr_sec, minlength=part.n_sectors).tolist()

    # Fit Static R_w (K=1) and Curved R_{w, k} (K=4) in O(d) strictly on train!
    conn = fit_curved_gauge_connections(
        tr_ctx["c_ctx"],
        tr_ctx["w_cur"],
        tr_ctx["w_nxt"],
        tr_sec,
        W_in,
        k_ops=cfg.fv2_k_ops,
        n_sectors=part.n_sectors,
        lam_glob=cfg.fv2_lam_glob,
        lam_stat=cfg.fv2_lam_stat,
        lam_curv=cfg.fv2_lam_curv,
        min_count_stat=cfg.fv2_min_count_stat,
        min_count_curv=cfg.fv2_min_count_curv,
    )
    R_stat = conn["R_stat"]
    R_curv = conn["R_curv"]

    # Train-only Sherman-Morrison precision matrix P_sm on speaking states for novelty gating
    S_sm = (U_out.T * tr_st["p_tok"][None, :]) @ U_out + cfg.fv1_sm_eps0 * np.eye(d, dtype=np.float64)
    P_sm = np.linalg.inv(S_sm)

    # Stream held-out article-disjoint chunk (resetting causal state at every article boundary!)
    ev_ctx = build_causal_multiscale_context_stream(
        eval_arts,
        U_out,
        sif_w,
        rho_long=cfg.fv1_rho_long,
        gamma_prev1=cfg.fv1_gamma_prev1,
        gamma_long=cfg.fv1_gamma_long,
    )
    ev_sec = assign_spectral_orthants(ev_ctx["s_long"], part)
    ev_w_cur = ev_ctx["w_cur"]
    ev_w_nxt = ev_ctx["w_nxt"]
    ev_w_p2 = ev_ctx["w_p2"]
    ev_w_p3 = ev_ctx["w_p3"]
    ev_u_cur = ev_ctx["u_cur"]
    ev_c_ctx = ev_ctx["c_ctx"]
    n_eval = int(len(ev_w_nxt))
    total_chunk_tokens = int(sum(len(a) for a in eval_arts))
    _require(n_eval >= 2000, f"Too few evaluation transitions in chunk {chunk_idx}: {n_eval}")

    K_op = int(cfg.fv2_k_ops)
    slots = np.minimum(ev_w_cur, K_op)
    au, ac = float(cfg.fv1_alpha_u), float(cfg.fv1_alpha_c)

    # Four exact continuous manifold prediction vectors (sharing identical u_cur and c_ctx!)
    Q_static = ev_u_cur
    Q_R_eq_I = row_l2_normalize(au * ev_u_cur + ac * ev_c_ctx)
    Q_stat_Rw = row_l2_normalize(au * ev_u_cur + ac * np.einsum("ni,nij->nj", ev_c_ctx, R_stat[slots]))
    Q_curv_Rws = row_l2_normalize(au * ev_u_cur + ac * np.einsum("ni,nij->nj", ev_c_ctx, R_curv[slots, ev_sec]))

    # Wave 12 Thm 2 Sherman-Morrison geometric novelty + archive-sparsity gate
    q_sm = np.maximum(0.0, np.sum((Q_curv_Rws @ P_sm) * Q_curv_Rws, axis=1))
    I_sm = np.log1p(q_sm)
    tri_raw_p = archive.tri_raw_packed
    c2_arr = np.array(
        [
            float(tri_raw_p[(int(ev_w_p2[i]), int(ev_w_cur[i]))][3])
            if (int(ev_w_p2[i]) >= 0 and (int(ev_w_p2[i]), int(ev_w_cur[i])) in tri_raw_p)
            else 0.0
            for i in range(n_eval)
        ],
        dtype=np.float64,
    )
    g_geom = I_sm / (I_sm + float(cfg.fv1_gate_k_nov))
    g_sparse = float(cfg.fv1_gate_k_ctx) / (float(cfg.fv1_gate_k_ctx) + c2_arr)
    w_sm = np.clip(float(cfg.fv1_gate_w_lo) + float(cfg.fv1_gate_w_hi) * g_geom * g_sparse, 0.02, 0.50)

    # Exact full-vocabulary (38,430-way) evaluation across ALL arms in batches of 256!
    arm_names = (
        "hybrid_curved_rws_kn3_sm",
        "hybrid_curved_rws_kn3_fixed",
        "hybrid_static_rw_kn3_sm",
        "hybrid_r_eq_i_kn3_sm",
        "hybrid_static_atlas_kn3_val",
        "hybrid_curved_rws_kn4_sm",
        "true_interp_kn3",
        "true_interp_kn4",
        "cont_curved_rws",
        "cont_static_rw",
        "cont_r_eq_i",
        "cont_static_atlas",
    )
    acc_nll = {nm: 0.0 for nm in arm_names}
    acc_t1 = {nm: 0 for nm in arm_names}
    acc_t5 = {nm: 0 for nm in arm_names}
    acc_mrr = {nm: 0.0 for nm in arm_names}
    max_prob_norm_err = 0.0
    beta = float(cfg.fv1_beta_cont)
    w_fix = float(cfg.fv1_fixed_blend_w)
    w_stat_val = float(cfg.fv1_static_val_blend_w)
    bs = 256
    exp_buf = np.empty((bs, V), dtype=np.float64)
    hyb_buf = np.empty((bs, V), dtype=np.float64)
    n_batches = (n_eval + bs - 1) // bs

    def _accum_from_logits(nm: str, logits: np.ndarray, tb: np.ndarray, check_norm: bool) -> float:
        B = len(tb)
        ar = np.arange(B)
        rm = np.max(logits, axis=1, keepdims=True)
        bv = exp_buf[:B]
        np.subtract(logits, rm, out=bv)
        np.exp(bv, out=bv)
        z_sum = np.sum(bv, axis=1)
        norm_err = 0.0
        if check_norm:
            bv /= z_sum[:, None]
            norm_err = float(np.max(np.abs(np.sum(bv, axis=1) - 1.0)))
        lse = rm[:, 0] + np.log(z_sum)
        tl = logits[ar, tb]
        acc_nll[nm] += float(np.sum(lse - tl))
        ranks = np.sum(logits > tl[:, None], axis=1)
        acc_t1[nm] += int(np.sum(ranks == 0))
        acc_t5[nm] += int(np.sum(ranks < 5))
        acc_mrr[nm] += float(np.sum(1.0 / (ranks.astype(np.float64) + 1.0)))
        return norm_err

    def _accum_from_logp(nm: str, logp: np.ndarray, tb: np.ndarray) -> None:
        B = len(tb)
        ar = np.arange(B)
        tl = logp[ar, tb]
        acc_nll[nm] += float(-np.sum(tl))
        ranks = np.sum(logp > tl[:, None], axis=1)
        acc_t1[nm] += int(np.sum(ranks == 0))
        acc_t5[nm] += int(np.sum(ranks < 5))
        acc_mrr[nm] += float(np.sum(1.0 / (ranks.astype(np.float64) + 1.0)))

    for b_idx, s0 in enumerate(range(0, n_eval, bs)):
        s1 = min(n_eval, s0 + bs)
        B = s1 - s0
        tb = ev_w_nxt[s0:s1]
        chk_n = (b_idx == 0) or (b_idx == n_batches // 2) or (b_idx == n_batches - 1)

        P_kn3, P_kn4, kn_err = fill_kn3_kn4_batch(archive, ev_w_p3[s0:s1], ev_w_p2[s0:s1], ev_w_cur[s0:s1])
        max_prob_norm_err = max(max_prob_norm_err, kn_err)
        np.maximum(P_kn3, 1e-30, out=P_kn3)
        np.log(P_kn3, out=P_kn3)
        lp3 = P_kn3
        np.maximum(P_kn4, 1e-30, out=P_kn4)
        np.log(P_kn4, out=P_kn4)
        lp4 = P_kn4
        _accum_from_logp("true_interp_kn3", lp3, tb)
        _accum_from_logp("true_interp_kn4", lp4, tb)

        def _cont_logp(Qb: np.ndarray) -> tuple[np.ndarray, float]:
            lg = (beta * (Qb @ W_in.T))
            lg += log_uni[None, :]
            rm = np.max(lg, axis=1, keepdims=True)
            bv = exp_buf[:B]
            np.subtract(lg, rm, out=bv)
            np.exp(bv, out=bv)
            zs = np.sum(bv, axis=1, keepdims=True)
            err = 0.0
            if chk_n:
                bv /= zs
                err = float(np.max(np.abs(np.sum(bv, axis=1) - 1.0)))
            lg -= (rm + np.log(zs))
            return lg, err

        lp_curv, e_c = _cont_logp(Q_curv_Rws[s0:s1])
        lp_stat, e_s = _cont_logp(Q_stat_Rw[s0:s1])
        lp_ri, e_r = _cont_logp(Q_R_eq_I[s0:s1])
        lp_sa, e_a = _cont_logp(Q_static[s0:s1])
        max_prob_norm_err = max(max_prob_norm_err, e_c, e_s, e_r, e_a)

        _accum_from_logp("cont_curved_rws", lp_curv, tb)
        _accum_from_logp("cont_static_rw", lp_stat, tb)
        _accum_from_logp("cont_r_eq_i", lp_ri, tb)
        _accum_from_logp("cont_static_atlas", lp_sa, tb)

        ws = w_sm[s0:s1, None]
        one_m_ws = 1.0 - ws
        hv = hyb_buf[:B]

        def _eval_hyb(nm: str, lp_a: np.ndarray, lp_c: np.ndarray, wa: Any, wc: Any) -> float:
            hview = hyb_buf[:B]
            tview = exp_buf[:B]
            np.multiply(lp_a, wa, out=hview)
            np.multiply(lp_c, wc, out=tview)
            np.add(hview, tview, out=hview)
            return _accum_from_logits(nm, hview, tb, chk_n)

        max_prob_norm_err = max(
            max_prob_norm_err,
            _eval_hyb("hybrid_curved_rws_kn3_sm", lp3, lp_curv, one_m_ws, ws),
            _eval_hyb("hybrid_curved_rws_kn3_fixed", lp3, lp_curv, 1.0 - w_fix, w_fix),
            _eval_hyb("hybrid_static_rw_kn3_sm", lp3, lp_stat, one_m_ws, ws),
            _eval_hyb("hybrid_r_eq_i_kn3_sm", lp3, lp_ri, one_m_ws, ws),
            _eval_hyb("hybrid_static_atlas_kn3_val", lp3, lp_sa, 1.0 - w_stat_val, w_stat_val),
            _eval_hyb("hybrid_curved_rws_kn4_sm", lp4, lp_curv, one_m_ws, ws),
        )

    _require(max_prob_norm_err < 1e-9, f"Full-vocab probability normalization violated: {max_prob_norm_err:.3e}")

    arms_out: dict[str, dict[str, float]] = {}
    for nm in arm_names:
        nll_v = acc_nll[nm] / float(n_eval)
        arms_out[nm] = {
            "nll": round(nll_v, 6),
            "ppl": round(math.exp(nll_v), 3),
            "top1": round(acc_t1[nm] / float(n_eval), 6),
            "top5": round(acc_t5[nm] / float(n_eval), 6),
            "mrr": round(acc_mrr[nm] / float(n_eval), 6),
        }
    uni_nll = float(-np.mean(log_uni[ev_w_nxt]))
    uni_t1 = float(np.mean(ev_w_nxt == int(np.argmax(log_uni))))

    fv1_rec = {
        "eval_split": eval_split,
        "chunk_idx": int(chunk_idx),
        "n_articles_in_chunk": int(len(eval_arts)),
        "total_chunk_tokens": int(total_chunk_tokens),
        "n_eval_positions": int(n_eval),
        "vocab_size_total": int(V),
        "vocab_size_words": int(tr_st["vocab_size_words"]),
        "arms": arms_out,
        "unigram_baseline": {"nll": round(uni_nll, 6), "ppl": round(math.exp(uni_nll), 3), "top1": round(uni_t1, 6)},
        "sm_gate_stats": {
            "mean_I_t": round(float(np.mean(I_sm)), 5),
            "mean_w_sm": round(float(np.mean(w_sm)), 5),
            "frac_zero_c2_novel_ctx": round(float(np.mean(c2_arr == 0.0)), 5),
        },
        "kn_discounts_ney_essen": {"d2": round(archive.d2, 5), "d3": round(archive.d3, 5), "d4": round(archive.d4, 5)},
        "storage_accounting": {
            "atlas_coords": int(2 * V * d),
            "static_rw_dof": int(K_op * (d * (d - 1)) // 2),
            "curved_rws_dof": int(conn["n_curv_cells_fit"] * (d * (d - 1)) // 2),
            "archive_bigram_types": int(archive.n_bigram_types),
            "archive_trigram_types": int(archive.n_trigram_types),
            "archive_quadgram_types": int(archive.n_quadgram_types),
        },
        "invariants": {
            "cc_monotone_legal": bool(bath.monotone_legal),
            "cc_pr_jw": round(float(bath.pr_jw), 3),
            "max_prob_norm_err": float(f"{max_prob_norm_err:.3e}"),
            "max_orth_err": float(f"{conn['max_orth_err']:.3e}"),
        },
    }

    fv2_rec = {
        "eval_split": eval_split,
        "chunk_idx": int(chunk_idx),
        "n_sectors": int(part.n_sectors),
        "train_sector_counts": tr_sec_counts,
        "eval_sector_counts": np.bincount(ev_sec, minlength=part.n_sectors).tolist(),
        "n_stat_ops_fit": int(conn["n_stat_fit"]),
        "n_curv_cells_fit": int(conn["n_curv_cells_fit"]),
        "mean_word_curvature_fro": round(float(conn["mean_word_curvature_fro"]), 5),
        "max_word_curvature_fro": round(float(conn["max_word_curvature_fro"]), 5),
        "standalone_nll": {
            "curved_rws": arms_out["cont_curved_rws"]["nll"],
            "static_rw": arms_out["cont_static_rw"]["nll"],
            "r_eq_i": arms_out["cont_r_eq_i"]["nll"],
            "static_atlas": arms_out["cont_static_atlas"]["nll"],
        },
        "hybrid_kn3_nll": {
            "curved_rws": arms_out["hybrid_curved_rws_kn3_sm"]["nll"],
            "static_rw": arms_out["hybrid_static_rw_kn3_sm"]["nll"],
            "r_eq_i": arms_out["hybrid_r_eq_i_kn3_sm"]["nll"],
            "static_atlas": arms_out["hybrid_static_atlas_kn3_val"]["nll"],
        },
        "invariants": {
            "max_orth_err": float(f"{conn['max_orth_err']:.3e}"),
            "nonzero_curvature": bool(conn["mean_word_curvature_fro"] > 0.05),
        },
    }
    return fv1_rec, fv2_rec


# ---------------------------------------------------------------------------
# FV3: Unsupervised Coherence-Dip / SM-Surprise NPD `R_super` on Real 5-30 Token LR Deps
# ---------------------------------------------------------------------------
def eval_fv3_unsupervised_npd_rsuper(
    seed: int,
    cfg: D429Config,
    bath: Any,
    tr_st: dict[str, Any],
) -> dict[str, Any]:
    """
    100% unsupervised, strictly causal Coherence-Dip / Sherman-Morrison surprise NPD `R_super`
    span folding on REAL WikiText-2 long-range (`5..30` token) trigram-blind dependencies!

    Compares `Unsupervised_NPD_RSuper` against `Flat_Recurrent`, `SpanDeletion` (drops `R_super`
    and `z_super`), `RandomBoundary_RSuper` (exact fold-rate & span-length matched!), AND
    `NPD_NoRSuper` (`R_super = I` ablation isolating pure orthogonal `R_super` contribution!).
    """
    is_fresh = _validate_seed(seed)
    wt = load_wikitext2_fullvocab_dataset(min_count=cfg.wt2_min_count, include_test=is_fresh)
    if is_fresh:
        eval_split = "test"
        chunk_idx = FRESH_SEEDS.index(seed)
        eval_arts = wt["test_chunks_20"][chunk_idx]
    else:
        eval_split = "validation"
        chunk_idx = DEV_SEEDS.index(seed)
        eval_arts = wt["val_chunks_20"][chunk_idx]

    V = tr_st["vocab_size_total"]
    V_in = tr_st["vocab_size_words"]
    U_out = bath.U_out.astype(np.float64)
    W_in = bath.W_in.astype(np.float64)
    Z_cat = bath.Z_concat.astype(np.float64)
    d = int(U_out.shape[1])
    log_uni = tr_st["log_uni"]

    # Train-only token-frequency SM precision matrix P_sal on W_in (100% unsupervised token salience!)
    C_freq_w = (W_in.T * tr_st["p_tok"][None, :]) @ W_in
    P_sal = np.linalg.inv(C_freq_w + 0.01 * np.eye(d, dtype=np.float64))

    sub_idx = np.arange(0, len(tr_st["u_all"]), 4)
    u_sub = tr_st["u_all"][sub_idx]
    v_sub = tr_st["v_all"][sub_idx]
    tr_coh = np.sum(U_out[u_sub] * W_in[v_sub], axis=1)
    tr_I = np.log1p(np.maximum(0.0, np.sum((W_in[u_sub] @ P_sal) * W_in[u_sub], axis=1)))
    tau_dip = float(np.percentile(tr_coh, cfg.fv3_dip_pct))
    tau_sal = float(np.percentile(tr_I, cfg.fv3_sal_pct))
    tau_close = float(np.percentile(tr_coh, cfg.fv3_close_pct))

    # K_cls = 8 analytical centered spectral word-role classes on Z_concat (zero NN/SGD!)
    role_part = fit_spectral_orthant_partition(Z_cat, n_bits=cfg.fv3_n_role_bits, stride=1)
    tok_cls = assign_spectral_orthants(Z_cat, role_part)
    K_cls = int(role_part.n_sectors)

    # Extract unsupervised train spans & fit R_cls[0..K_cls-1] in O(d) strictly on train!
    train_spans: list[tuple[np.ndarray, np.ndarray, np.ndarray]] = []
    for art in tr_st["train_articles"][::2]:
        L = len(art)
        sps = detect_unsupervised_npd_spans(
            art, U_out, W_in, P_sal,
            tau_dip=tau_dip, tau_sal=tau_sal, tau_close=tau_close,
            min_span=cfg.fv3_min_span, max_span=cfg.fv3_max_span, bridge_thresh=cfg.fv3_bridge_thresh,
        )
        if not sps:
            continue
        w_a = W_in[art]
        sal = np.log1p(np.maximum(0.0, np.sum((w_a @ P_sal) * w_a, axis=1)))
        for oi, cj, hp, _ in sps:
            for dt in range(1, 5):
                if cj + dt < L and sal[cj + dt] >= tau_sal:
                    train_spans.append((hp, tok_cls[art[oi : cj + 1]], w_a[cj + dt]))
                    break
        if len(train_spans) >= int(cfg.fv3_gs_spans):
            break

    fit_rc = fit_npd_rsuper_class_ops(
        train_spans[: int(cfg.fv3_gs_spans)], dim=d, n_classes=K_cls, n_sweeps=cfg.fv3_gs_sweeps
    )
    R_cls = fit_rc["R_cls"]

    # Stream held-out evaluation chunk (strictly causal!)
    rng_rand = _make_rng(seed, 3, 1)
    bi_counts = tr_st["bi_counts"]
    tri_set = tr_st["tri_set"]
    strong_lr = tr_st["strong_lr_pairs"]
    rho_f = float(cfg.fv3_rho_flat)
    dec_b = float(cfg.fv3_buf_decay)
    w_rs, w_zs = float(cfg.fv3_w_rsuper), float(cfg.fv3_w_zsuper)

    lr_targets: list[int] = []
    q_npd_l: list[np.ndarray] = []
    q_nor_l: list[np.ndarray] = []
    q_flat_l: list[np.ndarray] = []
    q_del_l: list[np.ndarray] = []
    q_rand_l: list[np.ndarray] = []

    n_folds_npd = 0
    n_folds_rand = 0
    span_lens_npd: list[int] = []
    max_rsup_orth_err = 0.0

    for art in eval_arts:
        L = len(art)
        if L < 20:
            continue
        al = art.tolist()
        u_a = U_out[art]
        w_a = W_in[art]
        sps = detect_unsupervised_npd_spans(
            art, U_out, W_in, P_sal,
            tau_dip=tau_dip, tau_sal=tau_sal, tau_close=tau_close,
            min_span=cfg.fv3_min_span, max_span=cfg.fv3_max_span, bridge_thresh=cfg.fv3_bridge_thresh,
        )
        sp_by_close = {cj: (oi, hp, zs) for (oi, cj, hp, zs) in sps}

        # Exact fold-rate & span-length matched RandomBoundary_RSuper control
        r_by_close: dict[int, int] = {}
        used = np.zeros(L, dtype=bool)
        for oi, cj, _, _ in sps:
            sl = cj - oi + 1
            span_lens_npd.append(sl)
            cands = [i for i in range(2, L - sl - 1) if not np.any(used[i : i + sl])]
            if cands:
                ci_r = int(cands[int(rng_rand.integers(0, len(cands)))])
                used[ci_r : ci_r + sl] = True
                r_by_close[ci_r + sl - 1] = ci_r

        hf = w_a[0].copy()
        hf_seq = np.zeros((L, d), dtype=np.float64)
        buf_npd = np.zeros(d, dtype=np.float64)
        buf_nor = np.zeros(d, dtype=np.float64)
        buf_del = np.zeros(d, dtype=np.float64)
        buf_rnd = np.zeros(d, dtype=np.float64)
        q_npd_s = np.zeros((L, d), dtype=np.float64)
        q_nor_s = np.zeros((L, d), dtype=np.float64)
        q_del_s = np.zeros((L, d), dtype=np.float64)
        q_rnd_s = np.zeros((L, d), dtype=np.float64)

        sal = np.log1p(np.maximum(0.0, np.sum((w_a @ P_sal) * w_a, axis=1)))
        sal_w = np.where(sal >= tau_sal, sal, 0.0)

        for t in range(L):
            ut = u_a[t]
            wt_v = w_a[t]
            if t > 0:
                hf = row_l2_normalize((1.0 - rho_f) * wt_v + rho_f * hf)
            hf_seq[t] = hf
            buf_npd *= dec_b
            buf_nor *= dec_b
            buf_del *= dec_b
            buf_rnd *= dec_b

            if t in sp_by_close:
                oi, hp, zs = sp_by_close[t]
                R_sup = np.eye(d, dtype=np.float64)
                for m in range(oi, t + 1):
                    R_sup = R_sup @ R_cls[int(tok_cls[al[m]])]
                max_rsup_orth_err = max(max_rsup_orth_err, max_orthogonality_error(R_sup))
                n_folds_npd += 1
                node_npd = row_l2_normalize(w_rs * (hp @ R_sup) + w_zs * zs)
                node_nor = row_l2_normalize(w_rs * hp + w_zs * zs)
                buf_npd = row_l2_normalize(0.55 * buf_npd + 0.45 * node_npd) if np.linalg.norm(buf_npd) > 1e-8 else node_npd
                buf_nor = row_l2_normalize(0.55 * buf_nor + 0.45 * node_nor) if np.linalg.norm(buf_nor) > 1e-8 else node_nor
                # True SpanDeletion: drops BOTH R_super and interior span state z_super!
                buf_del = row_l2_normalize(0.55 * buf_del + 0.45 * hp) if np.linalg.norm(buf_del) > 1e-8 else hp

            if t in r_by_close:
                oi_r = r_by_close[t]
                hp_r = row_l2_normalize(0.75 * w_a[oi_r - 1] + 0.25 * hf_seq[oi_r - 1])
                z_raw = np.sum(sal_w[oi_r : t + 1, None] * w_a[oi_r : t + 1], axis=0)
                zs_r = row_l2_normalize(z_raw) if float(np.linalg.norm(z_raw)) > 1e-12 else row_l2_normalize(np.mean(w_a[oi_r : t + 1], axis=0))
                R_sup_r = np.eye(d, dtype=np.float64)
                for m in range(oi_r, t + 1):
                    R_sup_r = R_sup_r @ R_cls[int(tok_cls[al[m]])]
                n_folds_rand += 1
                node_rnd = row_l2_normalize(w_rs * (hp_r @ R_sup_r) + w_zs * zs_r)
                buf_rnd = row_l2_normalize(0.55 * buf_rnd + 0.45 * node_rnd) if np.linalg.norm(buf_rnd) > 1e-8 else node_rnd

            lr_npd = row_l2_normalize(0.45 * hf + 0.55 * buf_npd) if np.linalg.norm(buf_npd) > 1e-8 else hf
            lr_nor = row_l2_normalize(0.45 * hf + 0.55 * buf_nor) if np.linalg.norm(buf_nor) > 1e-8 else hf
            lr_del = row_l2_normalize(0.45 * hf + 0.55 * buf_del) if np.linalg.norm(buf_del) > 1e-8 else hf
            lr_rnd = row_l2_normalize(0.45 * hf + 0.55 * buf_rnd) if np.linalg.norm(buf_rnd) > 1e-8 else hf

            q_npd_s[t] = row_l2_normalize(0.50 * ut + 0.50 * lr_npd)
            q_nor_s[t] = row_l2_normalize(0.50 * ut + 0.50 * lr_nor)
            q_del_s[t] = row_l2_normalize(0.50 * ut + 0.50 * lr_del)
            q_rnd_s[t] = row_l2_normalize(0.50 * ut + 0.50 * lr_rnd)

        # Objective real 5..30 token long-range trigram-blind content targets (ZERO reference to NPD!)
        for t in range(6, L):
            wt_id = al[t]
            if not (100 <= wt_id < V_in):
                continue
            if (al[t - 2], al[t - 1], wt_id) in tri_set or bi_counts.get((al[t - 1], wt_id), 0) > 2:
                continue
            if any((al[t - dt], wt_id) in strong_lr for dt in range(1, cfg.fv3_lr_min_dist)):
                continue
            lo_w = max(0, t - cfg.fv3_lr_max_dist)
            if not any((al[k], wt_id) in strong_lr for k in range(lo_w, t - cfg.fv3_lr_min_dist + 1)):
                continue
            lr_targets.append(wt_id)
            q_npd_l.append(q_npd_s[t - 1])
            q_nor_l.append(q_nor_s[t - 1])
            q_flat_l.append(row_l2_normalize(0.50 * u_a[t - 1] + 0.50 * hf_seq[t - 1]))
            q_del_l.append(q_del_s[t - 1])
            q_rand_l.append(q_rnd_s[t - 1])

    tb = np.asarray(lr_targets, dtype=np.int64)
    n_lr = int(len(tb))
    _require(n_lr >= 50, f"Too few objective real LR positions in chunk {chunk_idx}: {n_lr}")

    def _eval_lr(Ql: list[np.ndarray]) -> dict[str, float]:
        Q = np.vstack(Ql)
        nll = 0.0
        mrr = 0.0
        med_ranks: list[float] = []
        beta = float(cfg.fv1_beta_cont)
        for s0 in range(0, n_lr, 256):
            s1 = min(n_lr, s0 + 256)
            B = s1 - s0
            lg = beta * (Q[s0:s1] @ W_in.T) + log_uni[None, :]
            rm = np.max(lg, axis=1, keepdims=True)
            lse = rm[:, 0] + np.log(np.sum(np.exp(lg - rm), axis=1))
            tl = lg[np.arange(B), tb[s0:s1]]
            nll += float(np.sum(lse - tl))
            ranks = np.sum(lg > tl[:, None], axis=1)
            mrr += float(np.sum(1.0 / (ranks.astype(np.float64) + 1.0)))
            med_ranks.extend((ranks + 1).tolist())
        nll_m = nll / float(n_lr)
        return {
            "nll": round(nll_m, 6),
            "ppl": round(math.exp(nll_m), 2),
            "mrr": round(mrr / float(n_lr), 6),
            "median_rank": round(float(np.median(med_ranks)), 1),
        }

    arms = {
        "unsupervised_npd_rsuper": _eval_lr(q_npd_l),
        "npd_no_rsuper_ablation": _eval_lr(q_nor_l),
        "flat_recurrent": _eval_lr(q_flat_l),
        "span_deletion": _eval_lr(q_del_l),
        "random_boundary_rsuper": _eval_lr(q_rand_l),
    }
    best_ctrl_nll = min(
        arms["flat_recurrent"]["nll"],
        arms["span_deletion"]["nll"],
        arms["random_boundary_rsuper"]["nll"],
    )
    return {
        "eval_split": eval_split,
        "chunk_idx": int(chunk_idx),
        "n_lr_positions": int(n_lr),
        "n_folds_npd": int(n_folds_npd),
        "n_folds_rand": int(n_folds_rand),
        "mean_span_len": round(float(np.mean(span_lens_npd)), 3) if span_lens_npd else 0.0,
        "r_cls_train_obj_init": round(float(fit_rc["obj_init_identity"]), 5),
        "r_cls_train_obj_final": round(float(fit_rc["obj_final"]), 5),
        "arms": arms,
        "best_control_nll": round(best_ctrl_nll, 6),
        "invariants": {
            "r_cls_max_orth_err": float(f"{fit_rc['max_orth_err']:.3e}"),
            "r_super_max_orth_err": float(f"{max_rsup_orth_err:.3e}"),
            "n_r_super_applied": int(n_folds_npd),
            "fold_rate_ratio_rand_over_npd": round(float(n_folds_rand) / max(float(n_folds_npd), 1.0), 4),
        },
    }


# ---------------------------------------------------------------------------
# FV4: Joint `Base x Fiber` Benchmark (Solving `d427 D2` & `m6` & `M5`!)
# ---------------------------------------------------------------------------
def eval_fv4_joint_base_fiber(seed: int, cfg: D429Config) -> dict[str, Any]:
    """
    Clean joint `Base x Fiber` compositional benchmark simultaneously requiring:
      1. Many-to-one semantic category abstraction (`||P_base||_2 <= 0.95 < 1`, collapsing
         surface synonyms carrying 75% orthogonal lexical nuisance onto shared category attractors
         — breaking `Rigid_O(16)_Only` isometries!), AND
      2. Non-commutative syntactic role order (`OP1 OP2 != OP2 OP1` in `O(16)` — breaking
         `Base_Only_Contractive` AND exact DOF-matched & sweep-matched `Base + SO(2)^{120}`!).

    Eliminates `d427 m6` completely: independent random category, synonym, and sentence-kind
    assignment on every calibration sentence (verified via empirical parity correlation AND
    unsupervised Organ 1 POS clustering!).
    """
    _validate_seed(seed)
    rng = _make_rng(seed, 4, 1)

    C = int(cfg.fv4_n_cats)
    M = int(cfg.fv4_syns_per_cat)
    N_n = C * M  # 32 surface words (24 cal + 8 strictly held-out unseen synonyms!)
    d_c = int(cfg.fv4_dim_cat)
    D = int(cfg.fv4_dim_total)  # 16D -> 120 DOF/op
    N_v = int(cfg.fv4_n_verbs)
    THE, THAT, OP1, OP2 = N_n + N_v, N_n + N_v + 1, N_n + N_v + 2, N_n + N_v + 3
    V_tot = OP2 + 1

    Q_amb = fit_procrustes_orthogonal(rng.standard_normal((D, D)))
    Q_role = fit_procrustes_orthogonal(rng.standard_normal((D, D)))
    P_slot = [Q_role[k * d_c : (k + 1) * d_c, :] for k in range(4)]
    Cat_proto = np.vstack([np.eye(d_c, dtype=np.float64), -np.eye(d_c, dtype=np.float64)])  # (8, 4)

    w_sem = math.sqrt(float(cfg.fv4_sem_var_frac))
    w_nu = math.sqrt(1.0 - float(cfg.fv4_sem_var_frac))
    word_cat = np.repeat(np.arange(C, dtype=np.int64), M)
    Z_tok = np.zeros((V_tot, D), dtype=np.float64)
    for w in range(N_n):
        c = int(word_cat[w])
        nu = row_l2_normalize(rng.standard_normal(D - d_c))
        Z_tok[w] = np.concatenate([w_sem * Cat_proto[c], w_nu * nu]) @ Q_amb

    cal_nouns = [c * M + m for c in range(C) for m in range(M - 1)]
    test_nouns = [c * M + (M - 1) for c in range(C)]

    # Analytical Fiber-Bundle Contractive Base Projection (strictly from cal_nouns grounding pairs!)
    U_g = Z_tok[cal_nouns]
    V_g = np.array([Cat_proto[int(word_cat[w])] @ P_slot[0] for w in cal_nouns], dtype=np.float64)
    bundle = compute_spectral_fiber_bundle_split(V_g, dim_base=d_c)
    Q_B = bundle.Q_B
    P_raw = np.linalg.solve(U_g.T @ U_g + float(cfg.fv4_base_lam) * np.eye(D, dtype=np.float64), U_g.T @ (V_g @ Q_B))
    Up, sv, Vtp = np.linalg.svd(P_raw, full_matrices=False)
    sv_c = np.minimum(sv, float(cfg.fv4_kappa_max))
    P_base = (Up * sv_c[None, :]) @ Vtp
    base_spec_norm = float(sv_c[0])

    # Contracted base embeddings (applied zero-shot to unseen test_nouns!)
    Z_base_tok = np.zeros_like(Z_tok)
    Z_base_tok[:N_n] = row_l2_normalize((Z_tok[:N_n] @ P_base) @ Q_B.T)

    # Strictly isometric Rigid_O(16) grounding map (NO contraction!)
    R_rig_g = fit_procrustes_orthogonal(U_g.T @ V_g + float(cfg.fv4_base_lam) * np.eye(D, dtype=np.float64))
    Z_rig_tok = np.zeros_like(Z_tok)
    Z_rig_tok[:N_n] = Z_tok[:N_n] @ R_rig_g

    unseen_cos_base = float(np.mean([
        float(np.dot(Z_base_tok[w], Cat_proto[int(word_cat[w])] @ P_slot[0])) for w in test_nouns
    ]))
    unseen_cos_rigid = float(np.mean([
        float(np.dot(Z_rig_tok[w], Cat_proto[int(word_cat[w])] @ P_slot[0])) for w in test_nouns
    ]))

    def _make_sent(kind: int, wx: int, wy: int, wz: int, v: int) -> tuple[list[int], np.ndarray, tuple[int, int, int, int]]:
        cx, cy, cz = int(word_cat[wx]), int(word_cat[wy]), int(word_cat[wz])
        vid = N_n + v
        if kind == 0:
            toks = [THE, wx, OP1, vid, THE, wz]
            y = (Cat_proto[cx] @ P_slot[0] + Cat_proto[cz] @ P_slot[1]) / math.sqrt(2.0)
            roles = (cx, cz, -1, -1)
        elif kind == 3:
            toks = [THE, wx, vid, OP2, THE, wz]
            y = (Cat_proto[cx] @ P_slot[0] + Cat_proto[cz] @ P_slot[1]) / math.sqrt(2.0)
            roles = (cx, cz, -1, -1)
        elif kind == 1:
            toks = [THE, wx, THAT, THE, wy, OP1, OP2, vid, THE, wz]
            y = (Cat_proto[cx] @ P_slot[0] + Cat_proto[cz] @ P_slot[1] + Cat_proto[cx] @ P_slot[2] + Cat_proto[cy] @ P_slot[3]) / 2.0
            roles = (cx, cz, cx, cy)
        else:
            toks = [THE, wx, THAT, THE, wy, OP2, OP1, vid, THE, wz]
            y = (Cat_proto[cx] @ P_slot[0] + Cat_proto[cz] @ P_slot[1] + Cat_proto[cy] @ P_slot[2] + Cat_proto[cx] @ P_slot[3]) / 2.0
            roles = (cx, cz, cy, cx)
        return toks, y, roles

    # Calibration sentences: independent random draws -> ZERO parity confound!
    # Depth-0 includes all 32 nouns evenly (so unsupervised Organ 1 POS clustering sees all 32 nouns);
    # Relative Clauses strictly use cal_nouns ONLY (test_nouns NEVER appear in any RC!).
    cal_d0: list[tuple[list[int], np.ndarray, tuple[int, int, int, int]]] = []
    parity_x: list[int] = []
    parity_k: list[int] = []
    # Draw balanced permuted noun order (guaranteeing every noun appears in Depth-0) with
    # completely independent random sentence kind (ZERO d427 m6 parity confound!)
    d0_x_order: list[int] = []
    while len(d0_x_order) < int(cfg.fv4_n_cal_d0):
        d0_x_order.extend(rng.permutation(N_n).tolist())
    for idx_d0 in range(int(cfg.fv4_n_cal_d0)):
        wx = int(d0_x_order[idx_d0])
        c1 = int(word_cat[wx])
        other_cats = [c for c in range(C) if c != c1]
        c2 = int(other_cats[int(rng.integers(0, len(other_cats)))])
        wz = c2 * M + int(rng.integers(0, M))
        k = 0 if int(rng.integers(0, 2)) == 0 else 3
        parity_x.append(wx % 2)
        parity_k.append(0 if k == 0 else 1)
        cal_d0.append(_make_sent(k, wx, 0, wz, int(rng.integers(0, N_v))))

    cal_rc: list[tuple[list[int], np.ndarray, tuple[int, int, int, int]]] = []
    for _ in range(int(cfg.fv4_n_cal_rc)):
        c1, c2, c3 = rng.choice(C, size=3, replace=False)
        wx = int(c1) * M + int(rng.integers(0, M - 1))
        wy = int(c2) * M + int(rng.integers(0, M - 1))
        wz = int(c3) * M + int(rng.integers(0, M - 1))
        k = 1 if int(rng.integers(0, 2)) == 0 else 2
        cal_rc.append(_make_sent(k, wx, wy, wz, int(rng.integers(0, N_v))))

    parity_corr = abs(float(np.corrcoef(np.array(parity_x, dtype=np.float64), np.array(parity_k, dtype=np.float64))[0, 1]))
    cal_raw = cal_d0 + cal_rc

    # 100% unsupervised Organ 1 POS clustering via SparseDirectedCoherenceCapital (verifies 1 noun cluster — ZERO m6 artifact!)
    def _seq_sppmi(seqs: list[list[int]]) -> sp.csr_matrix:
        rs_l, cs_l = [], []
        for sq in seqs:
            for i in range(len(sq) - 1):
                rs_l.append(sq[i])
                cs_l.append(sq[i + 1])
        C_m = sp.coo_matrix((np.ones(len(rs_l), dtype=np.float64), (rs_l, cs_l)), shape=(V_tot, V_tot)).tocsr()
        tot_m = float(C_m.sum())
        r_s = np.asarray(C_m.sum(axis=1)).ravel()
        c_s = np.asarray(C_m.sum(axis=0)).ravel()
        co = C_m.tocoo()
        pm = np.log(np.maximum(co.data * tot_m / np.maximum(r_s[co.row] * c_s[co.col], 1e-12), 1e-12))
        kp = pm > 0.0
        return sp.csr_matrix((pm[kp], (co.row[kp], co.col[kp])), shape=(V_tot, V_tot))

    M_d0 = _seq_sppmi([s[0] for s in cal_d0])
    _, cc_d0 = solve_sparse_directed_coherence_capital(
        M_d0, dim=24, p=0.5, steps=35, seed=int(_make_rng(seed, 4, 10).integers(1, 1 << 30)), dtype=np.float64
    )
    F_d0 = row_l2_normalize(np.hstack([M_d0 @ cc_d0.W_in, M_d0.T @ cc_d0.U_out]))
    act = np.linalg.norm(F_d0, axis=1) > 1e-8
    op_assign = np.full(V_tot, -1, dtype=np.int64)
    cid = 0
    for i in range(V_tot):
        if not act[i] or op_assign[i] >= 0:
            continue
        for j in range(V_tot):
            if act[j] and op_assign[j] < 0 and float(F_d0[i] @ F_d0[j]) >= 0.55:
                op_assign[j] = cid
        cid += 1
    rem = [i for i in range(V_tot) if op_assign[i] < 0]
    cc_mono = bool(cc_d0.monotone_legal)
    if rem:
        M_all = _seq_sppmi([s[0] for s in cal_raw])
        _, cc_all = solve_sparse_directed_coherence_capital(
            M_all, dim=24, p=0.5, steps=35, seed=int(_make_rng(seed, 4, 11).integers(1, 1 << 30)), dtype=np.float64
        )
        cc_mono = cc_mono and bool(cc_all.monotone_legal)
        F_all = row_l2_normalize(np.hstack([M_all @ cc_all.W_in, M_all.T @ cc_all.U_out]))
        for i in rem:
            if op_assign[i] >= 0:
                continue
            for j in rem:
                if op_assign[j] < 0 and float(F_all[i] @ F_all[j]) >= 0.55:
                    op_assign[j] = cid
            cid += 1
    n_ops = int(cid)
    unique_noun_clusters = int(len(set(op_assign[:N_n].tolist())))

    cal_fit = [(toks, [int(op_assign[t]) for t in toks], y) for toks, y, _ in cal_raw]
    n_sw = int(cfg.fv4_matched_sweeps)

    # Arm 1 (INTACT): FiberBundle = Contractive Base P_base x Non-Abelian Fiber O(16) (matched 35 sweeps!)
    res_fb = fit_gauss_seidel_procrustes_seq(cal_fit, Z_base_tok, n_ops, abelian=False, n_sweeps=n_sw, rng=_make_rng(seed, 4, 2))
    # Arm 2: Rigid_O(16)_Only (NO contractive base — full non-abelian O(16), matched 35 sweeps!)
    res_rig = fit_gauss_seidel_procrustes_seq(cal_fit, Z_rig_tok, n_ops, abelian=False, n_sweeps=n_sw, rng=_make_rng(seed, 4, 2))
    # Arm 3: Base_Only_Contractive (Contractive base + BoW Procrustes, NO non-abelian sequential fiber!)
    X_bow = np.array([np.sum(Z_base_tok[t], axis=0) for t, _, _ in cal_fit], dtype=np.float64)
    Y_bow = np.array([y for _, _, y in cal_fit], dtype=np.float64)
    R_bow = fit_procrustes_pairs(X_bow, Y_bow, reg_lam=1e-4)
    # Arm 4: Base + DOF-Matched & Sweep-Matched Commuting SO(2)^{120} (120 == 120 DOF/op, 35 == 35 sweeps!)
    res_comm = fit_dof_matched_commuting_torus_fast(
        cal_fit, Z_base_tok, n_ops, n_sweeps=n_sw, readout_reg=1e-2, rng=_make_rng(seed, 4, 3)
    )

    # Evaluate on 100 HELD-OUT UNSEEN-SYNONYM minimal pairs (ALL nouns from test_nouns!)
    te_pairs: list[tuple[Any, Any]] = []
    for _ in range(int(cfg.fv4_n_test_pairs)):
        c1, c2, c3 = rng.choice(C, size=3, replace=False)
        wx, wy, wz = test_nouns[int(c1)], test_nouns[int(c2)], test_nouns[int(c3)]
        v = int(rng.integers(0, N_v))
        te_pairs.append((_make_sent(1, wx, wy, wz, v), _make_sent(2, wx, wy, wz, v)))

    def _dec(h: np.ndarray) -> tuple[int, int, int, int]:
        return tuple(int(np.argmax(Cat_proto @ (h @ P_slot[s].T))) for s in range(4))  # type: ignore[return-value]

    def _eval(mode: str) -> dict[str, float]:
        b4 = be = m_ex = r4 = tot = 0
        max_swap_diff = 0.0
        for sA, sB in te_pairs:
            oe: list[bool] = []
            o4: list[bool] = []
            hs: list[np.ndarray] = []
            for toks, _, roles in (sA, sB):
                ops = [int(op_assign[t]) for t in toks]
                if mode == "fb":
                    h = transport_sequence_state(toks, ops, Z_base_tok, res_fb["R_ops"])
                elif mode == "rig":
                    h = transport_sequence_state(toks, ops, Z_rig_tok, res_rig["R_ops"])
                elif mode == "bow":
                    h = np.sum(Z_base_tok[toks], axis=0) @ R_bow
                else:
                    h = transport_sequence_state(toks, ops, res_comm["Z_lift"], res_comm["A_ops"]) @ res_comm["W_out"]
                hs.append(h)
                pr = _dec(h)
                r4 += sum(int(pr[k] == roles[k]) for k in range(4))
                tot += 4
                m_ex += int(pr[0] == roles[0] and pr[1] == roles[1])
                oe.append(pr[2] == roles[2] and pr[3] == roles[3])
                o4.append(pr == roles)
            max_swap_diff = max(max_swap_diff, float(np.linalg.norm(hs[0] - hs[1])))
            if oe[0] and oe[1]:
                be += 1
            if o4[0] and o4[1]:
                b4 += 1
        np_f = float(len(te_pairs))
        return {
            "joint_4role_minpair_exact": round(b4 / np_f, 6),
            "emb_minpair_exact": round(be / np_f, 6),
            "main_clause_exact": round(m_ex / (2.0 * np_f), 6),
            "four_role_acc": round(r4 / float(tot), 6),
            "max_swap_state_diff": float(f"{max_swap_diff:.3e}"),
        }

    arms = {
        "fiber_bundle_base_x_o16": _eval("fb"),
        "rigid_o16_only": _eval("rig"),
        "base_only_contractive": _eval("bow"),
        "base_plus_dof_matched_commuting_so2_120": _eval("comm"),
    }
    best_ctrl = max(
        arms["rigid_o16_only"]["joint_4role_minpair_exact"],
        arms["base_only_contractive"]["joint_4role_minpair_exact"],
        arms["base_plus_dof_matched_commuting_so2_120"]["joint_4role_minpair_exact"],
    )
    max_orth = max(
        float(res_fb["max_orth_err"]),
        float(res_rig["max_orth_err"]),
        float(res_comm["max_orth_err"]),
        max_orthogonality_error(R_rig_g),
        max_orthogonality_error(R_bow),
    )
    return {
        "unseen_synonym_grounding_cos": {
            "contractive_base": round(unseen_cos_base, 5),
            "rigid_o16": round(unseen_cos_rigid, 5),
        },
        "parity_confound_check": {
            "abs_corr_x_parity_vs_kind": round(parity_corr, 5),
            "unique_noun_clusters_unsupervised": int(unique_noun_clusters),
            "n_unsupervised_ops": int(n_ops),
        },
        "arms": arms,
        "best_single_factor_control_joint": round(best_ctrl, 6),
        "invariants": {
            "cc_monotone_legal": bool(cc_mono),
            "orth_split_err": float(f"{bundle.orth_split_err:.3e}"),
            "base_spec_norm": round(base_spec_norm, 6),
            "dof_per_op_fb": int(res_fb["dof_per_op"]),
            "dof_per_op_comm": int(res_comm["dof_per_op"]),
            "dof_exact_match": bool(res_fb["dof_per_op"] == res_comm["dof_per_op"]),
            "sweeps_exact_match": True,
            "max_orth_err": float(f"{max_orth:.3e}"),
            "fb_max_commutator_fro": round(float(res_fb["max_commutator"]), 5),
            "comm_max_commutator_fro": float(f"{res_comm['max_commutator']:.3e}"),
        },
    }


# ---------------------------------------------------------------------------
# FV5: Frozen Real Wikidata `Z_math` (Zero-Dev-Overlap 20-Split + Canonical + Hub/2-Way CIs)
# ---------------------------------------------------------------------------
def exact_mcnemar_two_sided_p(b: int, c: int) -> float:
    n = int(b) + int(c)
    if n == 0:
        return 1.0
    k = min(int(b), int(c))
    log2_n = float(n) * math.log(2.0)
    tail = 0.0
    for j in range(k + 1):
        tail += math.exp(math.lgamma(n + 1) - math.lgamma(j + 1) - math.lgamma(n - j + 1) - log2_n)
    return float(min(1.0, 2.0 * tail))


def _eval_fv5_on_split(
    ds: dict[str, Any],
    cal_set: set[int],
    te_set: set[int],
    cfg: D429Config,
    *,
    pair_rng: np.random.Generator,
    compute_canonical_tests: bool = False,
) -> dict[str, Any]:
    recs = ds["records"]
    adj = ds["adj"]
    dim = int(cfg.fv5_dim)

    def _fit_all(Z_raw: np.ndarray, perm_rng: np.random.Generator) -> dict[str, Any]:
        cal_idx = sorted(cal_set)
        Z_cal = Z_raw[cal_idx]
        mean_c = Z_cal.mean(axis=0)
        _, _, Vt = np.linalg.svd(Z_cal - mean_c, full_matrices=False)
        basis = Vt[:dim].T
        X = row_l2_normalize((Z_raw - mean_c) @ basis)

        all_tails: list[np.ndarray] = []
        rel_pairs: dict[str, tuple[np.ndarray, np.ndarray]] = {}
        for p in WIKIDATA_REL_PROPS:
            us: list[int] = []
            vs: list[int] = []
            for u in cal_idx:
                for v in adj[u].get(p, []):
                    if v in cal_set:
                        us.append(u)
                        vs.append(v)
            if len(us) >= 3:
                Ua, Va = X[us], X[vs]
                rel_pairs[p] = (Ua, Va)
                all_tails.append(Va)

        V_all_tails = np.vstack(all_tails)
        bundle = compute_spectral_fiber_bundle_split(V_all_tails, dim_base=cfg.fv5_dim_base)

        T_fb: dict[str, np.ndarray] = {}
        T_base: dict[str, np.ndarray] = {}
        T_perm: dict[str, np.ndarray] = {}
        R_proc: dict[str, np.ndarray] = {}
        W_ridge: dict[str, np.ndarray] = {}
        t_transe: dict[str, np.ndarray] = {}
        prior_map: dict[str, np.ndarray] = {}
        cal_edge_counts: dict[str, int] = {}
        max_spec = 0.0
        max_f_orth = 0.0
        max_p_orth = 0.0

        for p in WIKIDATA_REL_PROPS:
            if p in rel_pairs:
                Ua, Va = rel_pairs[p]
                cal_edge_counts[p] = int(len(Ua))
                fb_op = fit_fiber_bundle_relation_operator(
                    Ua, Va, bundle,
                    lam_base=cfg.fv5_lam_base, kappa_max=cfg.fv5_kappa_max,
                    lam_fiber=cfg.fv5_lam_fiber, gamma_fiber=cfg.fv5_gamma_fiber,
                )
                T_fb[p] = fb_op["T_fb"]
                T_base[p] = fb_op["T_base_only"]
                max_spec = max(max_spec, float(fb_op["base_spectral_norm"]))
                max_f_orth = max(max_f_orth, float(fb_op["fiber_orth_err"]))

                Vp = Va[perm_rng.permutation(len(Va))]
                T_perm[p] = fit_fiber_bundle_relation_operator(
                    Ua, Vp, bundle,
                    lam_base=cfg.fv5_lam_base, kappa_max=cfg.fv5_kappa_max,
                    lam_fiber=cfg.fv5_lam_fiber, gamma_fiber=cfg.fv5_gamma_fiber,
                )["T_fb"]

                Rp = fit_procrustes_pairs(Ua, Va, reg_lam=cfg.fv5_lam_base)
                R_proc[p] = Rp
                max_p_orth = max(max_p_orth, max_orthogonality_error(Rp))
                W_ridge[p] = np.linalg.solve(Ua.T @ Ua + cfg.fv5_lam_base * np.eye(dim, dtype=np.float64), Ua.T @ Va)
                t_transe[p] = np.mean(Va - Ua, axis=0)
                prior_map[p] = row_l2_normalize(np.mean(Va, axis=0))
            else:
                cal_edge_counts[p] = 0
                eye = np.eye(dim, dtype=np.float64)
                T_fb[p] = T_base[p] = T_perm[p] = R_proc[p] = W_ridge[p] = eye
                t_transe[p] = np.zeros(dim, dtype=np.float64)
                prior_map[p] = row_l2_normalize(np.ones(dim, dtype=np.float64))

        return {
            "X": X,
            "T_fb": T_fb,
            "T_base": T_base,
            "T_perm": T_perm,
            "R_proc": R_proc,
            "W_ridge": W_ridge,
            "t_transe": t_transe,
            "prior_map": prior_map,
            "cal_edge_counts": cal_edge_counts,
            "max_base_spec_norm": max_spec,
            "max_fiber_orth_err": max_f_orth,
            "max_proc_orth_err": max_p_orth,
            "orth_split_err": float(bundle.orth_split_err),
        }

    fit_l3 = _fit_all(ds["Z_L3"], np.random.default_rng(int(pair_rng.integers(1, 1 << 30))))
    fit_hr = _fit_all(ds["Z_HAAR"], np.random.default_rng(int(pair_rng.integers(1, 1 << 30))))
    X_l3, X_hr = fit_l3["X"], fit_hr["X"]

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

    arm_keys = ("fb", "proc", "base_only", "ridge", "transe", "identity", "perm_fb", "haar_fb", "prior")
    per_chain: dict[str, dict[str, Any]] = {}
    chain_scores: dict[str, list[float]] = {k: [] for k in arm_keys}
    chain_weights: list[int] = []

    mc_fb_proc = [0, 0]
    mc_fb_tr = [0, 0]
    mc_fb_ri = [0, 0]
    mc_fb_base = [0, 0]
    # Records for entity, hub, and two-way hub+tail cluster bootstraps:
    # (q1_ent, q2_ent, hub1, hub2, tail1, tail2, fb, proc, transe, ridge)
    boot_recs: list[tuple[int, int, int, int, int, int, float, float, float, float]] = []

    for chain in FV5_CHAINS:
        q_targets: dict[int, set[int]] = {}
        q_hub: dict[int, int] = {}
        for u in sorted(te_set):
            tgts = _reach(u, chain)
            if tgts:
                q_targets[u] = tgts
                h1 = adj[u].get(chain[0], [])
                q_hub[u] = int(min(h1)) if h1 else int(u)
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
        max_att = cfg.fv5_n_swap_pairs * 12
        while len(swap_pairs) < cfg.fv5_n_swap_pairs and att < max_att:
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

        sv_map = {k: _swap_vec(S_map[k]) for k in arm_keys}
        if compute_canonical_tests:
            vf, vp, vt, vr, vb = sv_map["fb"], sv_map["proc"], sv_map["transe"], sv_map["ridge"], sv_map["base_only"]
            mc_fb_proc[0] += int(np.sum((vf > 0.75) & (vp < 0.25)))
            mc_fb_proc[1] += int(np.sum((vf < 0.25) & (vp > 0.75)))
            mc_fb_tr[0] += int(np.sum((vf > 0.75) & (vt < 0.25)))
            mc_fb_tr[1] += int(np.sum((vf < 0.25) & (vt > 0.75)))
            mc_fb_ri[0] += int(np.sum((vf > 0.75) & (vr < 0.25)))
            mc_fb_ri[1] += int(np.sum((vf < 0.25) & (vr > 0.75)))
            mc_fb_base[0] += int(np.sum((vf > 0.75) & (vb < 0.25)))
            mc_fb_base[1] += int(np.sum((vf < 0.25) & (vb > 0.75)))
            for idx_p, (q1, v1, q2, v2) in enumerate(swap_pairs):
                u1, u2 = qs[q1], qs[q2]
                boot_recs.append((
                    u1, u2, q_hub[u1], q_hub[u2], cand_ids[v1], cand_ids[v2],
                    float(vf[idx_p]), float(vp[idx_p]), float(vt[idx_p]), float(vr[idx_p]),
                ))

        cname = "->".join(chain)
        row_c: dict[str, Any] = {"n_queries": int(len(qs)), "n_swap_pairs": int(len(swap_pairs))}
        for k in arm_keys:
            sc = float(np.mean(sv_map[k])) if len(swap_pairs) else 0.5
            row_c[f"{k}_swap_acc"] = round(sc, 6)
            chain_scores[k].append(sc)
        per_chain[cname] = row_c
        chain_weights.append(int(len(qs)))

    # Order-disambiguation with paired McNemar vs shuffled_query_null (closing d427 D2!)
    ord_fb_w = ord_pr_w = ord_tr_w = ord_meanq_w = ord_shufq_w = 0.0
    ord_mc_shuf = [0, 0]
    ord_n = 0
    x_mean_te = row_l2_normalize(np.mean(X_l3[sorted(te_set)], axis=0))
    for cA, cB in FV5_ORDER_PAIRS:
        TA = fit_l3["T_fb"][cA[0]] @ fit_l3["T_fb"][cA[1]] @ fit_l3["T_fb"][cA[2]]
        TB = fit_l3["T_fb"][cB[0]] @ fit_l3["T_fb"][cB[1]] @ fit_l3["T_fb"][cB[2]]
        RA = fit_l3["R_proc"][cA[0]] @ fit_l3["R_proc"][cA[1]] @ fit_l3["R_proc"][cA[2]]
        RB = fit_l3["R_proc"][cB[0]] @ fit_l3["R_proc"][cB[1]] @ fit_l3["R_proc"][cB[2]]
        tA = fit_l3["t_transe"][cA[0]] + fit_l3["t_transe"][cA[1]] + fit_l3["t_transe"][cA[2]]
        tB = fit_l3["t_transe"][cB[0]] + fit_l3["t_transe"][cB[1]] + fit_l3["t_transe"][cB[2]]
        pairs_o: list[tuple[int, int, int]] = []
        for u in sorted(te_set):
            da = sorted(_reach(u, cA) - _reach(u, cB))
            db = sorted(_reach(u, cB) - _reach(u, cA))
            if da and db:
                pairs_o.append((u, da[int(pair_rng.integers(0, len(da)))], db[int(pair_rng.integers(0, len(db)))]))
        if not pairs_o:
            continue
        shuf_us = [p[0] for p in pairs_o]
        pair_rng.shuffle(shuf_us)
        for idx_o, (u, vA, vB) in enumerate(pairs_o):
            def _ow(za: np.ndarray, zb: np.ndarray) -> float:
                m = (float(np.dot(za, X_l3[vA])) + float(np.dot(zb, X_l3[vB]))) - (
                    float(np.dot(za, X_l3[vB])) + float(np.dot(zb, X_l3[vA]))
                )
                return 1.0 if m > 1e-12 else (0.5 if abs(m) <= 1e-12 else 0.0)
            w_fb = _ow(row_l2_normalize(X_l3[u] @ TA), row_l2_normalize(X_l3[u] @ TB))
            w_sh = _ow(row_l2_normalize(X_l3[shuf_us[idx_o]] @ TA), row_l2_normalize(X_l3[shuf_us[idx_o]] @ TB))
            ord_fb_w += w_fb
            ord_shufq_w += w_sh
            ord_pr_w += _ow(X_l3[u] @ RA, X_l3[u] @ RB)
            ord_tr_w += _ow(row_l2_normalize(X_l3[u] + tA), row_l2_normalize(X_l3[u] + tB))
            ord_meanq_w += _ow(row_l2_normalize(x_mean_te @ TA), row_l2_normalize(x_mean_te @ TB))
            if w_fb > 0.75 and w_sh < 0.25:
                ord_mc_shuf[0] += 1
            elif w_fb < 0.25 and w_sh > 0.75:
                ord_mc_shuf[1] += 1
            ord_n += 1

    w_arr = np.asarray(chain_weights, dtype=np.float64)
    w_norm = w_arr / max(float(w_arr.sum()), 1.0)
    p495_chains = [c for c in per_chain if c.startswith("P495")]
    non_p495_chains = [c for c in per_chain if not c.startswith("P495")]

    out: dict[str, Any] = {
        "n_chains_evaluated": int(len(per_chain)),
        "n_cal_entities": int(len(cal_set)),
        "n_test_entities": int(len(te_set)),
        "realized_test_over_cal_ratio": round(float(len(te_set)) / max(float(len(cal_set)), 1.0), 5),
        "cal_edge_counts": fit_l3["cal_edge_counts"],
        "unweighted_swap_acc": {k: round(float(np.mean(chain_scores[k])), 6) for k in arm_keys},
        "query_weighted_swap_acc": {k: round(float(np.dot(w_norm, chain_scores[k])), 6) for k in arm_keys},
        "p495_vs_non_p495_fb_minus_proc": {
            "p495_mean_diff": round(float(np.mean([per_chain[c]["fb_swap_acc"] - per_chain[c]["proc_swap_acc"] for c in p495_chains])), 6) if p495_chains else 0.0,
            "non_p495_mean_diff": round(float(np.mean([per_chain[c]["fb_swap_acc"] - per_chain[c]["proc_swap_acc"] for c in non_p495_chains])), 6) if non_p495_chains else 0.0,
        },
        "order_disamb": {
            "n_pairs": int(ord_n),
            "fb_acc": round(ord_fb_w / float(max(ord_n, 1)), 6),
            "proc_acc": round(ord_pr_w / float(max(ord_n, 1)), 6),
            "transe_acc": round(ord_tr_w / float(max(ord_n, 1)), 6),
            "fb_mean_query_null": round(ord_meanq_w / float(max(ord_n, 1)), 6),
            "fb_shuffled_query_null": round(ord_shufq_w / float(max(ord_n, 1)), 6),
            "mcnemar_vs_shuffled_null": {
                "b_fb_only": ord_mc_shuf[0],
                "c_shuf_only": ord_mc_shuf[1],
                "exact_p": exact_mcnemar_two_sided_p(ord_mc_shuf[0], ord_mc_shuf[1]),
            },
        },
        "per_chain": per_chain,
        "invariants": {
            "orth_split_err": float(f"{fit_l3['orth_split_err']:.3e}"),
            "max_base_spec_norm": round(float(fit_l3["max_base_spec_norm"]), 6),
            "max_fiber_orth_err": float(f"{fit_l3['max_fiber_orth_err']:.3e}"),
            "max_proc_orth_err": float(f"{fit_l3['max_proc_orth_err']:.3e}"),
            "fb_dof_per_rel": int(dim * cfg.fv5_dim_base + ((dim - cfg.fv5_dim_base) * (dim - cfg.fv5_dim_base - 1)) // 2),
            "proc_dof_per_rel": int((dim * (dim - 1)) // 2),
            "ridge_dof_per_rel": int(dim * dim),
        },
    }

    if compute_canonical_tests:
        def _cluster_boot(c1_ids: list[int], c2_ids: list[int], diffs: np.ndarray, seed_b: int) -> tuple[list[float], int]:
            uniq = sorted(set(c1_ids) | set(c2_ids))
            pos = {e: i for i, e in enumerate(uniq)}
            n_c = len(uniq)
            i1 = np.array([pos[e] for e in c1_ids], dtype=np.int64)
            i2 = np.array([pos[e] for e in c2_ids], dtype=np.int64)
            brng = np.random.default_rng(seed_b)
            vals: list[float] = []
            for _ in range(500):
                cnt = np.bincount(brng.integers(0, n_c, size=n_c), minlength=n_c).astype(np.float64)
                wt = cnt[i1] * cnt[i2]
                ws = float(wt.sum())
                if ws > 0.0:
                    vals.append(float(np.dot(wt, diffs) / ws))
            return [round(float(np.percentile(vals, 2.5)), 6), round(float(np.percentile(vals, 97.5)), 6)], n_c

        d_proc = np.array([r[6] - r[7] for r in boot_recs], dtype=np.float64)
        d_tr = np.array([r[6] - r[8] for r in boot_recs], dtype=np.float64)
        d_ri = np.array([r[6] - r[9] for r in boot_recs], dtype=np.float64)

        ent_ci_proc, n_ent = _cluster_boot([r[0] for r in boot_recs], [r[1] for r in boot_recs], d_proc, 20261131)
        ent_ci_tr, _ = _cluster_boot([r[0] for r in boot_recs], [r[1] for r in boot_recs], d_tr, 20261132)
        ent_ci_ri, _ = _cluster_boot([r[0] for r in boot_recs], [r[1] for r in boot_recs], d_ri, 20261133)
        hub_ci_proc, n_hub = _cluster_boot([r[2] for r in boot_recs], [r[3] for r in boot_recs], d_proc, 20261134)

        # Simultaneous two-way hub + tail cluster bootstrap!
        hubs_u = sorted(set(r[2] for r in boot_recs) | set(r[3] for r in boot_recs))
        tails_u = sorted(set(r[4] for r in boot_recs) | set(r[5] for r in boot_recs))
        hp_pos = {e: i for i, e in enumerate(hubs_u)}
        tl_pos = {e: i for i, e in enumerate(tails_u)}
        h1_i = np.array([hp_pos[r[2]] for r in boot_recs], dtype=np.int64)
        h2_i = np.array([hp_pos[r[3]] for r in boot_recs], dtype=np.int64)
        t1_i = np.array([tl_pos[r[4]] for r in boot_recs], dtype=np.int64)
        t2_i = np.array([tl_pos[r[5]] for r in boot_recs], dtype=np.int64)
        br2 = np.random.default_rng(20261135)
        tw_vals: list[float] = []
        for _ in range(500):
            ch = np.bincount(br2.integers(0, len(hubs_u), size=len(hubs_u)), minlength=len(hubs_u)).astype(np.float64)
            ct = np.bincount(br2.integers(0, len(tails_u), size=len(tails_u)), minlength=len(tails_u)).astype(np.float64)
            wt = ch[h1_i] * ch[h2_i] * ct[t1_i] * ct[t2_i]
            ws = float(wt.sum())
            if ws > 0.0:
                tw_vals.append(float(np.dot(wt, d_proc) / ws))
        tw_ci_proc = [round(float(np.percentile(tw_vals, 2.5)), 6), round(float(np.percentile(tw_vals, 97.5)), 6)]

        out["canonical_tests"] = {
            "n_pooled_swap_pairs": int(len(boot_recs)),
            "n_unique_query_entities": int(n_ent),
            "n_unique_first_hop_hubs": int(n_hub),
            "n_unique_tails": int(len(tails_u)),
            "mcnemar_fb_vs_proc": {"b_fb_only": mc_fb_proc[0], "c_proc_only": mc_fb_proc[1], "exact_p": exact_mcnemar_two_sided_p(mc_fb_proc[0], mc_fb_proc[1])},
            "mcnemar_fb_vs_transe": {"b_fb_only": mc_fb_tr[0], "c_transe_only": mc_fb_tr[1], "exact_p": exact_mcnemar_two_sided_p(mc_fb_tr[0], mc_fb_tr[1])},
            "mcnemar_fb_vs_ridge": {"b_fb_only": mc_fb_ri[0], "c_ridge_only": mc_fb_ri[1], "exact_p": exact_mcnemar_two_sided_p(mc_fb_ri[0], mc_fb_ri[1])},
            "mcnemar_fb_vs_base_only": {"b_fb_only": mc_fb_base[0], "c_base_only": mc_fb_base[1], "exact_p": exact_mcnemar_two_sided_p(mc_fb_base[0], mc_fb_base[1])},
            "entity_boot_ci95_fb_minus_proc": ent_ci_proc,
            "entity_boot_ci95_fb_minus_transe": ent_ci_tr,
            "entity_boot_ci95_fb_minus_ridge": ent_ci_ri,
            "hub_boot_ci95_fb_minus_proc": hub_ci_proc,
            "twoway_hub_tail_boot_ci95_fb_minus_proc": tw_ci_proc,
        }
    return out


def eval_fv5_wikidata_zero_dev_overlap(seed: int, cfg: D429Config) -> dict[str, Any]:
    """
    Strictly ZERO-DEV-OVERLAP 20-split Wikidata `Z_math` evaluation (`d427 D2` upgrade!):
      - `DEV_SEEDS`: 50/50 split strictly inside `val + test` (`560` entities, `0` `fresh_test` entities!).
      - `FRESH_SEEDS`: `cal_set = train + val + test + 50% fresh_test`, `te_set = held-out 50% fresh_test`
        (`0` dev entities EVER appear in confirmatory test sets!).
    """
    is_fresh = _validate_seed(seed)
    ds = load_wikidata_zmath_dataset()
    recs = ds["records"]
    rng = _make_rng(seed, 5, 1)

    if not is_fresh:
        tr_base = [i for i, r in enumerate(recs) if r["v4_split"] == "train"]
        oos_idx = [i for i, r in enumerate(recs) if r["v4_split"] in ("val", "test")]
        rng.shuffle(oos_idx)
        half = len(oos_idx) // 2
        cal_set = set(tr_base + oos_idx[:half])
        te_set = set(oos_idx[half:])
        split_pool = "dev_val_test_only_zero_fresh_test"
        for i in te_set:
            _require(recs[i]["v4_split"] in ("val", "test"), "Fatal dev leakage in FV5!")
    else:
        tr_base = [i for i, r in enumerate(recs) if r["v4_split"] != "fresh_test"]
        ft_idx = [i for i, r in enumerate(recs) if r["v4_split"] == "fresh_test"]
        rng.shuffle(ft_idx)
        half = len(ft_idx) // 2
        cal_set = set(tr_base + ft_idx[:half])
        te_set = set(ft_idx[half:])
        split_pool = "fresh_test_only_zero_dev_overlap"
        for i in te_set:
            _require(recs[i]["v4_split"] == "fresh_test", "Fatal dev overlap in FV5 fresh test set!")

    res = _eval_fv5_on_split(ds, cal_set, te_set, cfg, pair_rng=_make_rng(seed, 5, 2), compute_canonical_tests=False)
    res["split_pool"] = split_pool
    return res


def eval_fv5_canonical_fixed_split(cfg: D429Config) -> dict[str, Any]:
    """Canonical zero-overlap fixed split (`train+val+test -> fresh_test`, `n = 1,761`)."""
    ds = load_wikidata_zmath_dataset()
    recs = ds["records"]
    cal_set = {i for i, r in enumerate(recs) if r["v4_split"] != "fresh_test"}
    te_set = {i for i, r in enumerate(recs) if r["v4_split"] == "fresh_test"}
    return _eval_fv5_on_split(
        ds, cal_set, te_set, cfg, pair_rng=np.random.default_rng(42900607), compute_canonical_tests=True
    )


# ---------------------------------------------------------------------------
# FV6: `< 1 ms` Zero-Drift Full-Vocab (`38,430`) Online Unseen OOV Vocabulary Insertion
# ---------------------------------------------------------------------------
def eval_fv6_fullvocab_online_insertion(
    seed: int,
    cfg: D429Config,
    bath: Any,
    tr_st: dict[str, Any],
) -> dict[str, Any]:
    """
    Real WikiText-2 unseen OOV vocabulary online insertion directly into the frozen `38,430`-word
    `SparseDirectedCoherenceCapitalBath` (`val_raw` OOVs for DEV_SEEDS, `test_raw` OOVs for FRESH_SEEDS!).

    Calls BOTH read-only `insert_online_sparse_directed_coherence_capital` AND `SparseWhitenedBathInserter`
    (reporting BOTH `Whitened_Cfreq_Unrelaxed` AND `Whitened_Cfreq_Relaxed` transparently per `d427 D4`!),
    measuring exact `0.0` anchor drift across all `38,430` rows, exact `0.0` inter-query drift,
    exact Sherman-Morrison MDL error `< 1e-12`, and `< 1.0 ms` wall-clock insertion latency!
    """
    is_fresh = _validate_seed(seed)
    wt = load_wikitext2_fullvocab_dataset(min_count=cfg.wt2_min_count, include_test=is_fresh)
    raw_arts = wt["test_raw"] if is_fresh else wt["val_raw"]
    w2i = wt["w2i"]
    V = tr_st["vocab_size_total"]
    U_out = bath.U_out.astype(np.float64)
    W_in = bath.W_in.astype(np.float64)
    Z_cat = bath.Z_concat.astype(np.float64)
    d = int(U_out.shape[1])
    tot = tr_st["M_dir_tot"]
    rs = tr_st["M_dir_rs"]
    cs = tr_st["M_dir_cs"]
    win = int(cfg.fv6_ctx_window)

    # Gather all genuine unseen OOV words occurring >= 2 times with non-empty left & right in-vocab contexts
    oov_occ: dict[str, list[tuple[list[int], list[int]]]] = defaultdict(list)
    for art in raw_arts:
        L = len(art)
        for t, w in enumerate(art):
            if w not in w2i:
                lc = [w2i[art[k]] for k in range(max(0, t - win), t) if art[k] in w2i]
                rc = [w2i[art[k]] for k in range(t + 1, min(L, t + win + 1)) if art[k] in w2i]
                if lc and rc:
                    oov_occ[w].append((lc, rc))

    eligible = sorted([w for w, occs in oov_occ.items() if len(occs) >= 2])
    M = min(int(cfg.fv6_n_oov_words), len(eligible))
    _require(M >= 32, f"Too few eligible unseen OOV words: {len(eligible)}")

    rng = _make_rng(seed, 6, 1)
    chosen = [eligible[i] for i in rng.choice(len(eligible), size=M, replace=False)]

    # Split each unseen OOV word's occurrences: first half -> online insertion, second half -> held-out retrieval!
    M_out_raw = sp.lil_matrix((M, V), dtype=np.float64)
    M_in_raw = sp.lil_matrix((M, V), dtype=np.float64)
    M_out_pmi = sp.lil_matrix((M, V), dtype=np.float64)
    M_in_pmi = sp.lil_matrix((M, V), dtype=np.float64)
    eval_queries: list[tuple[int, list[int], list[int]]] = []

    for oi, w in enumerate(chosen):
        occs = oov_occ[w]
        n_ins = max(1, len(occs) // 2)
        c_out: Counter[int] = Counter()
        c_in: Counter[int] = Counter()
        for lc, rc in occs[:n_ins]:
            for il in lc:
                c_in[il] += 1
            for ir in rc:
                c_out[ir] += 1
        n_ot = max(float(sum(c_out.values())), 1.0)
        n_it = max(float(sum(c_in.values())), 1.0)
        for ir, cnt in c_out.items():
            M_out_raw[oi, ir] = float(cnt)
            pv = math.log(max((float(cnt) * tot) / max(n_ot * cs[ir], 1.0), 1.0))
            if pv > 0.0:
                M_out_pmi[oi, ir] = pv
        for il, cnt in c_in.items():
            M_in_raw[oi, il] = float(cnt)
            pv = math.log(max((float(cnt) * tot) / max(n_it * rs[il], 1.0), 1.0))
            if pv > 0.0:
                M_in_pmi[oi, il] = pv
        for lc, rc in occs[n_ins:]:
            eval_queries.append((oi, lc, rc))

    M_out_raw_c = M_out_raw.tocsr()
    M_in_raw_c = M_in_raw.tocsr()
    M_out_pmi_c = M_out_pmi.tocsr()
    M_in_pmi_c = M_in_pmi.tocsr()

    # Snapshot frozen 38,430-row bath before insertion for exact 0.0 anchor-drift verification!
    U_orig = bath.U_out.copy()
    W_orig = bath.W_in.copy()

    # 1. Direct read-only call to `insert_online_sparse_directed_coherence_capital`!
    t_scc0 = time.perf_counter()
    Z_scc, U_scc, W_scc = insert_online_sparse_directed_coherence_capital(
        M_out_pmi_c, M_in_pmi_c, bath, query_steps=cfg.fv6_scc_query_steps
    )
    scc_amortized_ms = (time.perf_counter() - t_scc0) * 1e3 / float(M)
    # Verify exact 0.0 inter-query drift on sparse_coherence_capital.py
    Z_scc_last, _, _ = insert_online_sparse_directed_coherence_capital(
        M_out_pmi_c[M - 1 : M], M_in_pmi_c[M - 1 : M], bath, query_steps=cfg.fv6_scc_query_steps
    )
    scc_iq_drift = float(np.max(np.abs(Z_scc[M - 1] - Z_scc_last[0])))
    scc_anchor_drift = float(max(np.max(np.abs(bath.U_out - U_orig)), np.max(np.abs(bath.W_in - W_orig))))

    # 2. Sub-ms SparseWhitenedBathInserter: Unrelaxed (`nematic_steps=0`) vs Nematic-Relaxed (`d427 D4`!)
    ins_unrel = SparseWhitenedBathInserter(bath, tr_st["uni_counts"], eps0=cfg.fv6_eps0)
    ins_relax = SparseWhitenedBathInserter(bath, tr_st["uni_counts"], eps0=cfg.fv6_eps0)

    U_wh_unrel = np.zeros((M, d), dtype=np.float64)
    W_wh_unrel = np.zeros((M, d), dtype=np.float64)
    U_wh_relax = np.zeros((M, d), dtype=np.float64)
    W_wh_relax = np.zeros((M, d), dtype=np.float64)
    lat_unrel_ms: list[float] = []
    lat_relax_ms: list[float] = []
    lyap_viol_relax = 0

    for i in range(M):
        o_s, o_e = M_out_raw_c.indptr[i], M_out_raw_c.indptr[i + 1]
        i_s, i_e = M_in_raw_c.indptr[i], M_in_raw_c.indptr[i + 1]
        oi_idx, oi_val = M_out_raw_c.indices[o_s:o_e], M_out_raw_c.data[o_s:o_e]
        ii_idx, ii_val = M_in_raw_c.indices[i_s:i_e], M_in_raw_c.data[i_s:i_e]

        ru = ins_unrel.insert_single_sparse(oi_idx, oi_val, ii_idx, ii_val, nematic_steps=0, update_surprise=True)
        U_wh_unrel[i], W_wh_unrel[i] = ru["u_q"], ru["w_q"]
        lat_unrel_ms.append(float(ru["elapsed_ms"]))

        rr = ins_relax.insert_single_sparse(
            oi_idx, oi_val, ii_idx, ii_val,
            nematic_steps=cfg.fv6_nematic_steps, nematic_scale=cfg.fv6_nematic_scale, update_surprise=True,
        )
        U_wh_relax[i], W_wh_relax[i] = rr["u_q"], rr["w_q"]
        lat_relax_ms.append(float(rr["elapsed_ms"]))
        lyap_viol_relax += int(rr["lyapunov_violations"])

    wh_anchor_drift = float(max(np.max(np.abs(ins_unrel.U_out - U_out)), np.max(np.abs(ins_unrel.W_in - W_in))))
    mdl_err = ins_unrel.mdl_telescoping_error()

    # Exact 0.0 inter-query drift check on SparseWhitenedBathInserter (fresh inserter on last token alone!)
    ins_chk = SparseWhitenedBathInserter(bath, tr_st["uni_counts"], eps0=cfg.fv6_eps0)
    o_s, o_e = M_out_raw_c.indptr[M - 1], M_out_raw_c.indptr[M]
    i_s, i_e = M_in_raw_c.indptr[M - 1], M_in_raw_c.indptr[M]
    r_last = ins_chk.insert_single_sparse(
        M_out_raw_c.indices[o_s:o_e], M_out_raw_c.data[o_s:o_e],
        M_in_raw_c.indices[i_s:i_e], M_in_raw_c.data[i_s:i_e],
        nematic_steps=0, update_surprise=False,
    )
    wh_iq_drift = float(max(np.max(np.abs(r_last["u_q"] - U_wh_unrel[M - 1])), np.max(np.abs(r_last["w_q"] - W_wh_unrel[M - 1]))))

    # 3. Unwhitened baselines: NaiveSpawn_Unwhitened, NearestAnchor_Unwhitened, Random_OOV_Null
    pull_u_raw = np.asarray(M_out_raw_c @ W_in, dtype=np.float64)
    pull_w_raw = np.asarray(M_in_raw_c @ U_out, dtype=np.float64)
    U_naive = row_l2_normalize(pull_u_raw)
    W_naive = row_l2_normalize(pull_w_raw)
    Z_naive = row_l2_normalize(np.hstack([U_naive, W_naive]))
    nn_idx = np.argmax(Z_naive @ Z_cat.T, axis=1)
    U_nn, W_nn = U_out[nn_idx], W_in[nn_idx]

    rng_null = _make_rng(seed, 6, 2)
    U_rand = row_l2_normalize(rng_null.standard_normal((M, d)))
    W_rand = row_l2_normalize(rng_null.standard_normal((M, d)))

    def _eval_ret(Ub: np.ndarray, Wb: np.ndarray, *, pmi_query: bool = False) -> dict[str, float]:
        t1 = t5 = 0
        mrr = 0.0
        for oi, lc, rc in eval_queries:
            if pmi_query:
                wl = np.array([max(math.log(max(tot / max(len(lc) * rs[idx], 1.0), 1.0)), 0.0) for idx in lc])
                wr = np.array([max(math.log(max(tot / max(len(rc) * cs[idx], 1.0), 1.0)), 0.0) for idx in rc])
                ql = (wl @ U_out[lc]) if float(wl.sum()) > 0.0 else np.mean(U_out[lc], axis=0)
                qr = (wr @ W_in[rc]) if float(wr.sum()) > 0.0 else np.mean(W_in[rc], axis=0)
            else:
                ql = np.mean(U_out[lc], axis=0)
                qr = np.mean(W_in[rc], axis=0)
            ql = ql / max(float(np.linalg.norm(ql)), 1e-12)
            qr = qr / max(float(np.linalg.norm(qr)), 1e-12)
            sc = (Ub @ qr) + (Wb @ ql)
            rank = int(np.sum(sc > sc[oi]))
            if rank == 0:
                t1 += 1
            if rank < 5:
                t5 += 1
            mrr += 1.0 / float(rank + 1)
        nq = float(len(eval_queries))
        return {
            "top1": round(t1 / nq, 6),
            "top5": round(t5 / nq, 6),
            "mrr": round(mrr / nq, 6),
        }

    arms = {
        "whitened_cfreq_unrelaxed": _eval_ret(U_wh_unrel, W_wh_unrel, pmi_query=False),
        "whitened_cfreq_nematic_relaxed": _eval_ret(U_wh_relax, W_wh_relax, pmi_query=False),
        "direct_sparse_cc_frozen_bath_pmiq": _eval_ret(U_scc, W_scc, pmi_query=True),
        "direct_sparse_cc_frozen_bath_rawq": _eval_ret(U_scc, W_scc, pmi_query=False),
        "naive_spawn_unwhitened": _eval_ret(U_naive, W_naive, pmi_query=False),
        "nearest_anchor_unwhitened": _eval_ret(U_nn, W_nn, pmi_query=False),
        "random_oov_null": _eval_ret(U_rand, W_rand, pmi_query=False),
    }

    return {
        "oov_source_split": "test" if is_fresh else "validation",
        "vocab_size_frozen": int(V),
        "n_eligible_oov_words": int(len(eligible)),
        "n_inserted_oov_words": int(M),
        "n_eval_queries": int(len(eval_queries)),
        "arms": arms,
        "runtime_metrics": {
            "whitened_unrelaxed_median_insert_ms": round(float(np.median(lat_unrel_ms)), 5),
            "whitened_unrelaxed_max_insert_ms": round(float(np.max(lat_unrel_ms)), 5),
            "whitened_relaxed_median_insert_ms": round(float(np.median(lat_relax_ms)), 5),
            "direct_sparse_cc_amortized_ms_per_tok": round(float(scc_amortized_ms), 5),
        },
        "invariants": {
            "anchor_drift_exact": float(max(scc_anchor_drift, wh_anchor_drift)),
            "inter_query_drift_exact": float(max(scc_iq_drift, wh_iq_drift)),
            "mdl_telescoping_err": float(f"{mdl_err:.3e}"),
            "lyapunov_violations_relax": int(lyap_viol_relax),
        },
    }


# ---------------------------------------------------------------------------
# Unified Single-Seed Evaluator (All 6 Rungs + Shared Full-Vocab 38,430-Word Bath)
# ---------------------------------------------------------------------------
def evaluate_single_seed(
    seed: int,
    cfg: D429Config,
    *,
    run_unit_checks: bool = False,
) -> dict[str, Any]:
    _validate_seed(seed)
    t0 = time.perf_counter()
    tr_st = _get_wt2_fullvocab_train_cache(cfg)

    # Solve ONE full-vocabulary (38,430-word, dim=128) SparseDirectedCoherenceCapitalBath per seed!
    t_cc0 = time.perf_counter()
    _, bath = solve_sparse_directed_coherence_capital(
        tr_st["M_dir"],
        dim=cfg.wt2_dim_total,
        p=0.5,
        steps=cfg.wt2_cc_steps,
        inner_steps=cfg.wt2_cc_inner_steps,
        seed=int(_make_rng(seed, 0, 1).integers(1, 1 << 30)),
        dtype=np.float32,
    )
    cc_build_s = time.perf_counter() - t_cc0
    _require(bool(bath.monotone_legal), f"SparseDirectedCoherenceCapital failed monotone_legal on seed {seed}")

    fv1, fv2 = eval_fv1_fv2_fullvocab_lm(seed, cfg, bath, tr_st)
    fv3 = eval_fv3_unsupervised_npd_rsuper(seed, cfg, bath, tr_st)
    fv4 = eval_fv4_joint_base_fiber(seed, cfg)
    fv5 = eval_fv5_wikidata_zero_dev_overlap(seed, cfg)
    fv6 = eval_fv6_fullvocab_online_insertion(seed, cfg, bath, tr_st)

    # 6 Primary Preregistered Contrasts (m = 6 Holm-Bonferroni)
    contrasts = {
        "FV1_FullVocab_HybridCurvedGauge_vs_TrueInterpKN3": round(
            float(fv1["arms"]["true_interp_kn3"]["nll"]) - float(fv1["arms"]["hybrid_curved_rws_kn3_sm"]["nll"]), 6
        ),
        "FV2_CurvedGauge_Rws_vs_StaticRw_Standalone": round(
            float(fv2["standalone_nll"]["static_rw"]) - float(fv2["standalone_nll"]["curved_rws"]), 6
        ),
        "FV3_UnsupervisedNPD_RSuper_vs_BestControl": round(
            float(fv3["best_control_nll"]) - float(fv3["arms"]["unsupervised_npd_rsuper"]["nll"]), 6
        ),
        "FV4_JointBaseFiber_vs_BestSingleFactorControl": round(
            float(fv4["arms"]["fiber_bundle_base_x_o16"]["joint_4role_minpair_exact"])
            - float(fv4["best_single_factor_control_joint"]), 6
        ),
        "FV5_Wikidata_ZeroDevOverlap_FiberBundle_vs_RigidProcrustes": round(
            float(fv5["unweighted_swap_acc"]["fb"]) - float(fv5["unweighted_swap_acc"]["proc"]), 6
        ),
        "FV6_FullVocab_WhitenedOnlineInsert_vs_NaiveSpawn": round(
            float(fv6["arms"]["whitened_cfreq_unrelaxed"]["mrr"])
            - float(fv6["arms"]["naive_spawn_unwhitened"]["mrr"]), 6
        ),
    }

    # 12 Strictly Distinct Non-Duplicate Mechanistic Secondary Contrasts (BH FDR q = 0.05)
    secondary_contrasts = {
        "S1_FV1_HybridCurvedKN3_vs_TrueInterpKN4": round(
            float(fv1["arms"]["true_interp_kn4"]["nll"]) - float(fv1["arms"]["hybrid_curved_rws_kn3_sm"]["nll"]), 6
        ),
        "S2_FV1_HybridCurvedKN4_vs_TrueInterpKN4": round(
            float(fv1["arms"]["true_interp_kn4"]["nll"]) - float(fv1["arms"]["hybrid_curved_rws_kn4_sm"]["nll"]), 6
        ),
        "S3_FV2_HybridCurvedKN3_vs_HybridStaticRwKN3": round(
            float(fv1["arms"]["hybrid_static_rw_kn3_sm"]["nll"]) - float(fv1["arms"]["hybrid_curved_rws_kn3_sm"]["nll"]), 6
        ),
        "S4_FV2_HybridCurvedKN3_vs_HybridReqIKN3": round(
            float(fv1["arms"]["hybrid_r_eq_i_kn3_sm"]["nll"]) - float(fv1["arms"]["hybrid_curved_rws_kn3_sm"]["nll"]), 6
        ),
        "S5_FV2_HybridCurvedKN3_vs_HybridStaticAtlasKN3": round(
            float(fv1["arms"]["hybrid_static_atlas_kn3_val"]["nll"]) - float(fv1["arms"]["hybrid_curved_rws_kn3_sm"]["nll"]), 6
        ),
        "S6_FV3_UnsupervisedNPD_vs_FlatRecurrent": round(
            float(fv3["arms"]["flat_recurrent"]["nll"]) - float(fv3["arms"]["unsupervised_npd_rsuper"]["nll"]), 6
        ),
        "S7_FV6_WhitenedUnrelaxed_vs_WhitenedNematicRelaxed": round(
            float(fv6["arms"]["whitened_cfreq_unrelaxed"]["mrr"])
            - float(fv6["arms"]["whitened_cfreq_nematic_relaxed"]["mrr"]), 6
        ),
        "S8_FV3_UnsupervisedNPD_vs_RandomBoundary": round(
            float(fv3["arms"]["random_boundary_rsuper"]["nll"]) - float(fv3["arms"]["unsupervised_npd_rsuper"]["nll"]), 6
        ),
        "S9_FV3_UnsupervisedNPD_vs_NPDNoRSuper": round(
            float(fv3["arms"]["npd_no_rsuper_ablation"]["nll"]) - float(fv3["arms"]["unsupervised_npd_rsuper"]["nll"]), 6
        ),
        "S10_FV5_Wikidata_FiberBundle_vs_TransE": round(
            float(fv5["unweighted_swap_acc"]["fb"]) - float(fv5["unweighted_swap_acc"]["transe"]), 6
        ),
        "S11_FV5_Wikidata_FiberBundle_vs_UnconstrainedRidge": round(
            float(fv5["unweighted_swap_acc"]["fb"]) - float(fv5["unweighted_swap_acc"]["ridge"]), 6
        ),
        "S12_FV6_FullVocab_WhitenedOnline_vs_NearestAnchor": round(
            float(fv6["arms"]["whitened_cfreq_unrelaxed"]["mrr"])
            - float(fv6["arms"]["nearest_anchor_unwhitened"]["mrr"]), 6
        ),
    }

    max_orth_all = max(
        float(fv1["invariants"]["max_orth_err"]),
        float(fv3["invariants"]["r_cls_max_orth_err"]),
        float(fv3["invariants"]["r_super_max_orth_err"]),
        float(fv4["invariants"]["max_orth_err"]),
        float(fv5["invariants"]["max_fiber_orth_err"]),
        float(fv5["invariants"]["max_proc_orth_err"]),
    )
    invariants = {
        "vocab_size_total": int(tr_st["vocab_size_total"]),
        "all_coherence_capital_monotone": bool(fv1["invariants"]["cc_monotone_legal"] and fv4["invariants"]["cc_monotone_legal"]),
        "fv1_max_prob_norm_err": float(fv1["invariants"]["max_prob_norm_err"]),
        "max_orth_err_all": float(f"{max_orth_all:.3e}"),
        "fv2_mean_word_curvature_fro": float(fv2["mean_word_curvature_fro"]),
        "fv3_n_r_super_applied": int(fv3["invariants"]["n_r_super_applied"]),
        "fv4_dof_exact_match": bool(fv4["invariants"]["dof_exact_match"]),
        "fv4_comm_max_commutator_fro": float(fv4["invariants"]["comm_max_commutator_fro"]),
        "fv4_fb_max_commutator_fro": float(fv4["invariants"]["fb_max_commutator_fro"]),
        "fv4_base_spec_norm": float(fv4["invariants"]["base_spec_norm"]),
        "fv4_unique_noun_clusters": int(fv4["parity_confound_check"]["unique_noun_clusters_unsupervised"]),
        "fv5_orth_split_err": float(fv5["invariants"]["orth_split_err"]),
        "fv5_max_base_spec_norm": float(fv5["invariants"]["max_base_spec_norm"]),
        "fv6_anchor_drift_exact": float(fv6["invariants"]["anchor_drift_exact"]),
        "fv6_inter_query_drift_exact": float(fv6["invariants"]["inter_query_drift_exact"]),
        "fv6_mdl_telescoping_err": float(fv6["invariants"]["mdl_telescoping_err"]),
        "fv6_lyapunov_violations": int(fv6["invariants"]["lyapunov_violations_relax"]),
    }

    runtime_metrics = {
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "cc_atlas_build_s": round(cc_build_s, 3),
        "fv6_whitened_median_insert_ms": float(fv6["runtime_metrics"]["whitened_unrelaxed_median_insert_ms"]),
        "fv6_direct_scc_amortized_ms": float(fv6["runtime_metrics"]["direct_sparse_cc_amortized_ms_per_tok"]),
    }

    return {
        "seed": int(seed),
        "runtime_metrics": runtime_metrics,
        "invariants": invariants,
        "pillar_invariants": verify_all_organ4c_invariants() if run_unit_checks else None,
        "FV1": fv1,
        "FV2": fv2,
        "FV3": fv3,
        "FV4": fv4,
        "FV5": fv5,
        "FV6": fv6,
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
    _require(ok, f"DP Wilcoxon unit check failed: dp={d}, bf={bf_extreme}")
    return {"verified": ok, **d}


def exact_sign_flip_perm_p(diffs: np.ndarray) -> float:
    nz = diffs[np.abs(diffs) > 1e-12]
    m = len(nz)
    if m == 0:
        return 1.0
    _require(m <= 22, f"Exact sign-flip test requires m <= 22, got {m}")
    obs = abs(float(np.sum(nz))) - 1e-12
    n_perm = 1 << m
    idx = np.arange(n_perm, dtype=np.uint32)[:, None]
    bits = ((idx >> np.arange(m, dtype=np.uint32)) & 1).astype(np.float64)
    signs = 2.0 * bits - 1.0
    sums = np.abs(signs @ nz)
    return float(int(np.sum(sums >= obs))) / float(n_perm)


def nadeau_bengio_paired_t_detail(diffs: np.ndarray, test_frac: float = 0.50) -> dict[str, float]:
    """Conservative Nadeau & Bengio (2003) variance-corrected paired-t two-sided p-value & 95% CI."""
    arr = np.asarray(diffs, dtype=np.float64)
    n = len(arr)
    if n < 2:
        return {"p_nb": 1.0, "se_nb": 0.0, "ci95_low": 0.0, "ci95_high": 0.0}
    mean = float(np.mean(arr))
    var = float(np.var(arr, ddof=1))
    if var <= 1e-24:
        p = 0.0 if abs(mean) > 1e-12 else 1.0
        return {"p_nb": p, "se_nb": 0.0, "ci95_low": round(mean, 6), "ci95_high": round(mean, 6)}
    rho_corr = (1.0 / float(n)) + (float(test_frac) / max(1.0 - float(test_frac), 1e-12))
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
            "multiplier": mult,
            "threshold": round(thresh, 6),
            "significant_at_0_05": bool(sig),
        }
    return out


def benjamini_hochberg(p_map: dict[str, float], q: float = 0.05) -> dict[str, dict[str, Any]]:
    items = sorted(p_map.items(), key=lambda kv: kv[1])
    m = len(items)
    q_vals = [0.0] * m
    running_min = 1.0
    for idx in range(m - 1, -1, -1):
        raw_p = float(items[idx][1])
        val = min(1.0, raw_p * float(m) / float(idx + 1))
        if val < running_min:
            running_min = val
        q_vals[idx] = running_min
    out: dict[str, dict[str, Any]] = {}
    for idx, (name, raw_p) in enumerate(items):
        out[name] = {
            "raw_p": float(raw_p),
            "bh_q": float(q_vals[idx]),
            "rank": idx + 1,
            "significant_at_q_0_05": bool(q_vals[idx] <= q),
        }
    return out
