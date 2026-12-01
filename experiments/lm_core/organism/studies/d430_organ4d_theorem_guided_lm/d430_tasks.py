"""
Organ 4D Wave-14 Theorem-Guided Full-Vocabulary (`V = 38,430`) Benchmark Suite (`d430_tasks.py`).

Implements all 6 preregistered confirmatory rungs (`TG1-TG6`, `m = 6` Holm-Bonferroni `alpha = 0.05`,
exact `2^20` DP Wilcoxon on strictly disjoint `0.00%`-overlap units across ALL 6 rungs!), plus
`12` distinct non-duplicate Benjamini-Hochberg (`q = 0.05`) mechanistic secondaries (`S1-S12`).

Strictly disjoint `DEV_SEEDS = [43001..43004]` (`n = 4`) and `FRESH_SEEDS = [43011..43030]` (`n = 20`),
independent `np.random.SeedSequence([seed, rung, stream])` RNG streams, ZERO neural networks,
ZERO autograd/SGD, ZERO `scipy.optimize`, ZERO `pickle`, ZERO bare `assert`s, and ZERO dev leakage
(`test_parsed_at_load = false` and `fresh_test_included_in_graph = false` during dev & lock!).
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

from d430_data import (  # noqa: E402
    WIKIDATA_REL_PROPS,
    _require,
    load_wikidata_zmath_split_safe,
    load_wikitext2_fullvocab_dataset,
)
from d430_engine import (  # noqa: E402
    SymmetricMahalanobisInserter,
    affine_midpoint_reflect,
    assign_spectral_orthants,
    build_causal_multiscale_and_cache_stream,
    build_centered_semantic_atlas,
    build_modified_kn_archive,
    build_sif_weights,
    compute_spectral_fiber_bundle_split,
    detect_unsupervised_typed_spans,
    fill_mkn3_mkn4_batch,
    fit_contrastive_fiber_bundle_operator,
    fit_curvature_snr_gated_connections,
    fit_dof_matched_commuting_torus_honest,
    fit_dual_fiber_so_rsuper_ops,
    fit_fiber_procrustes_seq,
    fit_procrustes_orthogonal,
    fit_procrustes_pairs,
    fit_special_orthogonal,
    fit_spectral_orthant_partition,
    insert_online_sparse_directed_coherence_capital,
    max_orthogonality_error,
    max_pairwise_commutator,
    optimal_origin_householder_axis,
    row_l2_normalize,
    solve_sparse_directed_coherence_capital,
    transport_sequence_state,
    verify_all_organ4d_invariants,
)

DEV_SEEDS: list[int] = [43001, 43002, 43003, 43004]
FRESH_SEEDS: list[int] = list(range(43011, 43031))

# Tuple: (contrast_name, rung_id, expected_direction, primary_p_method)
PRIMARY_CONTRASTS: tuple[tuple[str, str, str, str], ...] = (
    ("TG1_SymMahalW_vs_NaiveSpawn_Full38494_MRR", "TG1", "positive", "wilcoxon"),
    ("TG2_CurvatureSNR_Rws_vs_ValTunedFlatRw_Standalone", "TG2", "positive", "wilcoxon"),
    ("TG3_TypedDualFiberMultiSlot_vs_BestValNonFoldingCtrl", "TG3", "positive", "wilcoxon"),
    ("TG4_UnitNormBaseFiber_vs_BestNonDegenerateCtrl", "TG4", "positive", "wilcoxon"),
    ("TG5_Contrastive_J_minus_alpha_vs_PositiveOnly_Disjoint", "TG5", "positive", "wilcoxon"),
    ("TG6_Hybrid_MKN3_Cache_GeomContext_vs_MKN3_UnigramCache", "TG6", "positive", "wilcoxon"),
)

TG5_CHAINS: tuple[tuple[str, ...], ...] = (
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

TG5_ORDER_PAIRS: tuple[tuple[tuple[str, ...], tuple[str, ...]], ...] = (
    (("P27", "P150", "P47"), ("P27", "P47", "P150")),
    (("P17", "P150", "P47"), ("P17", "P47", "P150")),
    (("P495", "P150", "P47"), ("P495", "P47", "P150")),
)


@dataclass(frozen=True)
class D430Config:
    """Strictly val-locked pure-physics hyperparameters for Organ 4D study `d430`."""

    # Shared full-vocabulary WikiText-2 Sparse Directed Coherence Capital atlas
    wt2_min_count: int = 2               # V_in = 38,429 + <unk> = 38,430
    wt2_dim_total: int = 128             # d = 64 per speaking/listening sphere
    wt2_cc_steps: int = 35
    wt2_cc_inner_steps: int = 2
    wt2_sif_a: float = 1e-3

    # TG1: Wave 14-A Thm 1 Symmetric Mahalanobis W = G^{-1/2} Full-38,494-Way OOV Retrieval
    tg1_n_oov_per_seed: int = 64         # 20 x 64 = 1,280 <= 1,449 -> 0.00% cross-seed overlap!
    tg1_ctx_window: int = 4
    tg1_r_dom: int = 10                  # val-locked dominant stopword/hub subspace rank (4/4 dev wins!)
    tg1_kappa: float = 1.8               # val-locked two-subspace condition number kappa (4/4 dev wins!)
    tg1_ridge_lam: float = 0.80          # secondary ridge bath comparator
    tg1_asym_eps0: float = 0.005         # d429 broken one-sided control
    tg1_scc_query_steps: int = 8
    tg1_partition_seed: int = 430100     # fixed pre-locked seed for strictly disjoint OOV buckets

    # TG2: Wave 14-A Thm 2 Single-Stage Curvature-SNR-Gated R_w(s) vs ValTuned & DOFMatched Flat R_w
    tg2_rho_long: float = 0.88
    tg2_gamma_prev1: float = 0.55
    tg2_gamma_long: float = 0.45
    tg2_alpha_u: float = 0.62
    tg2_alpha_c: float = 0.38
    tg2_beta_cont: float = 7.0
    tg2_k_ops: int = 512
    tg2_n_sector_bits: int = 2           # K = 4 balanced spectral orthants
    tg2_lam_glob: float = 25.0
    tg2_lam_val: float = 2.0             # val-locked single-stage flat & sector ridge
    tg2_c_snr_op: float = 0.75           # val-locked finite-sample curvature-SNR multiplier (O(64) DOF units)
    tg2_min_count_stat: int = 40
    tg2_min_count_curv: int = 60
    tg2_d429_lam_stat: float = 35.0      # d429 reference two-stage control
    tg2_d429_lam_curv: float = 55.0
    tg2_mkn3_blend_w: float = 0.18       # fixed val-locked blend weight for TG2 in-MKN3 evaluation

    # TG3: Wave 14-B Thm 3 + ContinuousCurve Thm 3 Dual-Fiber (V->U) SO(d) + Multi-Slot I_outer (+) Q_in
    tg3_n_role_bits: int = 3             # K_cls = 8 spectral word-role classes
    tg3_dip_pct: float = 30.0
    tg3_sal_pct: float = 68.0
    tg3_close_pct: float = 35.0
    tg3_min_span: int = 5
    tg3_max_span: int = 22
    tg3_bridge_thresh: float = 0.30
    tg3_gs_spans: int = 4000
    tg3_gs_sweeps: int = 2
    tg3_rho_flat: float = 0.65
    tg3_ema_decay: float = 0.94
    tg3_outer_alpha: float = 0.18
    tg3_dual_u_weight: float = 0.35
    tg3_dual_v_weight: float = 0.65
    tg3_w_rsuper: float = 0.80
    tg3_w_zsuper: float = 0.20
    tg3_ms_w_ut: float = 0.35
    tg3_ms_w_outer: float = 0.30
    tg3_ms_w_ema: float = 0.20
    tg3_ms_w_fold: float = 0.15
    tg3_lr_min_dist: int = 5
    tg3_lr_max_dist: int = 30
    tg3_lr_pmi_thresh: float = 3.5

    # TG4: Wave 14-B Thm 4 Non-Degenerate Unit-Norm Base x SO(20) XOR + ContinuousCurve Thm 4 Polarity
    tg4_n_cats: int = 8
    tg4_syns_per_cat: int = 4            # 24 cal_nouns + 8 strictly unseen test_nouns (0 cal leaks!)
    tg4_dim_cat: int = 4
    tg4_dim_total: int = 20              # 16D role slots + 4D orthogonal unit-norm operator carrier fiber
    tg4_n_verbs: int = 4
    tg4_sem_var_frac: float = 0.25
    tg4_base_lam: float = 0.50
    tg4_kappa_max: float = 0.95
    tg4_n_cal_d0: int = 160
    tg4_n_cal_rc: int = 200
    tg4_n_test_pairs: int = 100
    tg4_max_sweeps: int = 35
    # Part B (ContinuousCurve Thm 4): k=8 orthogonal polarity axes in D=32
    tg4b_k_axes: int = 8
    tg4b_dim: int = 32
    tg4b_n_cal_per_axis: int = 24
    tg4b_n_test_per_axis: int = 20
    tg4b_cal_noise_sd: float = 0.08
    tg4b_neutral_scale: float = 0.60

    # TG5: ContinuousCurve Thm 5 Clean Strictly-Disjoint Contrastive J+ - alpha J- Multi-Hop Z_math
    tg5_dim: int = 64
    tg5_dim_base: int = 48
    tg5_alpha_contrastive: float = 0.50  # val-locked inside Goldilocks (c^2, 1/c^2)!
    tg5_lam_base: float = 2.0
    tg5_kappa_max: float = 0.95
    tg5_lam_fiber: float = 2.0
    tg5_gamma_fiber: float = 0.20
    tg5_fold_partition_seed: int = 430500

    # TG6: Wave 15 Thm 1 Full-Vocab 38.4k Orthogonal Burstiness Cache + Geometric Dynamic Context Hybrid
    tg6_cache_lam: float = 0.20          # val-locked optimal for BOTH MKN-3+Cache AND Hybrid!
    tg6_cache_decay: float = 0.995
    tg6_sem_ema_lam: float = 0.96        # ContinuousCurve Thm 2 spherical EMA decay
    tg6_geom_mix_lam: float = 0.06       # val-locked orthogonal 3-component mixture weight
    tg6_tilt_beta_bw: float = 0.80       # val-locked Gibbs tilt on spherical EMA <B_w, W_sem>
    tg6_tilt_beta_f: float = 1.00        # val-locked Gibbs tilt on typed local gauge <F_loc, W_in>
    tg6_geom_beta_bw: float = 4.00       # val-locked standalone manifold P_geom semantic weight
    tg6_geom_beta_f: float = 6.00        # val-locked standalone manifold P_geom local gauge weight


def _make_rng(seed: int, rung_id: int, stream_id: int) -> np.random.Generator:
    return np.random.default_rng(np.random.SeedSequence([int(seed), int(rung_id), int(stream_id)]))


def _validate_seed(seed: int) -> bool:
    if seed in DEV_SEEDS:
        return False
    if seed in FRESH_SEEDS:
        return True
    raise ValueError(f"Unregistered seed {seed}: must belong to DEV_SEEDS or FRESH_SEEDS!")


# ---------------------------------------------------------------------------
# Cached Train-Only WikiText-2 Sufficient Statistics (Zero Val/Test!)
# ---------------------------------------------------------------------------
_WT2_TRAIN_CACHE: dict[int, dict[str, Any]] = {}


def _get_wt2_train_cache(cfg: D430Config) -> dict[str, Any]:
    key = int(cfg.wt2_min_count)
    if key in _WT2_TRAIN_CACHE:
        return _WT2_TRAIN_CACHE[key]

    wt = load_wikitext2_fullvocab_dataset(min_count=cfg.wt2_min_count, include_test=False)
    V = int(wt["vocab_size_total"])
    V_in = int(wt["vocab_size_words"])
    tr_arts = wt["train_articles"]

    mkn, uni_counts, bi_counts, tri_set = build_modified_kn_archive(tr_arts, V)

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

    # Objective train-only long-range content pairs (dist 5..30, PMI >= 3.5) for TG3
    lr_counts: Counter[tuple[int, int]] = Counter()
    for a in tr_arts:
        al = a.tolist()
        c_pos = [(i, w) for i, w in enumerate(al) if 100 <= w < V_in]
        nc = len(c_pos)
        for i1 in range(nc):
            p1, w1 = c_pos[i1]
            for i2 in range(i1 + 1, nc):
                p2, w2 = c_pos[i2]
                dist = p2 - p1
                if dist > cfg.tg3_lr_max_dist:
                    break
                if dist >= cfg.tg3_lr_min_dist and w1 != w2:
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
            if math.log(max(p_xy / max(p_x * p_y, 1e-15), 1e-15)) >= float(cfg.tg3_lr_pmi_thresh):
                strong_lr_pairs.add((w1, w2))
                strong_lr_pairs.add((w2, w1))

    out = {
        "vocab_size_total": V,
        "vocab_size_words": V_in,
        "unk_id": int(wt["unk_id"]),
        "train_hapax_set": wt["train_hapax_set"],
        "mkn": mkn,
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
# TG1: Wave 14-A Thm 1 Symmetric Mahalanobis W = G^{-1/2} Full-38,494-Way OOV Retrieval
# ---------------------------------------------------------------------------
def eval_tg1_sym_mahal_oov(
    seed: int,
    cfg: D430Config,
    bath: Any,
    tr_st: dict[str, Any],
) -> dict[str, Any]:
    """
    Evaluate TRUE `38,494`-way full-vocabulary online OOV retrieval (`38,430` frozen anchors +
    `64` strictly disjoint OOVs per seed -> `0.00%` cross-seed OOV overlap across all 20 fresh seeds!).
    """
    is_fresh = _validate_seed(seed)
    wt = load_wikitext2_fullvocab_dataset(min_count=cfg.wt2_min_count, include_test=is_fresh)
    raw_arts = wt["test_raw"] if is_fresh else wt["val_raw"]
    slot_idx = FRESH_SEEDS.index(seed) if is_fresh else DEV_SEEDS.index(seed)
    w2i = wt["w2i"]
    hapax_set = tr_st["train_hapax_set"]
    V = int(tr_st["vocab_size_total"])
    U_out = bath.U_out.astype(np.float64)
    W_in = bath.W_in.astype(np.float64)
    d = int(U_out.shape[1])
    tot = tr_st["M_dir_tot"]
    rs = tr_st["M_dir_rs"]
    cs = tr_st["M_dir_cs"]
    p_tok = tr_st["p_tok"]
    win = int(cfg.tg1_ctx_window)

    # Time context harvesting explicitly for honest end-to-end latency disclosure!
    t_harv0 = time.perf_counter()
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
    harvest_ms = (time.perf_counter() - t_harv0) * 1e3

    M = int(cfg.tg1_n_oov_per_seed)
    n_needed = (len(FRESH_SEEDS) if is_fresh else len(DEV_SEEDS)) * M
    _require(len(eligible) >= n_needed, f"Not enough eligible OOVs ({len(eligible)}) for {n_needed} disjoint draws!")

    # Fixed pre-locked partition permutation guarantees 0.00% cross-seed OOV overlap!
    perm = np.random.default_rng(int(cfg.tg1_partition_seed) + (1 if is_fresh else 0)).permutation(len(eligible))
    chosen = [eligible[int(i)] for i in perm[slot_idx * M : (slot_idx + 1) * M]]

    n_elig_train0 = sum(1 for w in eligible if w not in hapax_set)
    n_elig_hapax = sum(1 for w in eligible if w in hapax_set)
    n_chosen_train0 = sum(1 for w in chosen if w not in hapax_set)
    n_chosen_hapax = sum(1 for w in chosen if w in hapax_set)

    M_out_raw = sp.lil_matrix((M, V), dtype=np.float64)
    M_in_raw = sp.lil_matrix((M, V), dtype=np.float64)
    M_out_pmi = sp.lil_matrix((M, V), dtype=np.float64)
    M_in_pmi = sp.lil_matrix((M, V), dtype=np.float64)
    eval_queries: list[tuple[int, list[int], list[int], float, bool]] = []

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
        is_hapax = w in hapax_set
        for lc, rc in occs[n_ins:]:
            hub_sc = float(np.mean([p_tok[idx] for idx in lc + rc]))
            eval_queries.append((oi, lc, rc, hub_sc, is_hapax))

    M_out_raw_c = M_out_raw.tocsr()
    M_in_raw_c = M_in_raw.tocsr()
    M_out_pmi_c = M_out_pmi.tocsr()
    M_in_pmi_c = M_in_pmi.tocsr()

    U_orig = bath.U_out.copy()
    W_orig = bath.W_in.copy()

    # 1. SymMahal_W (Two-Subspace Wave 14-A Thm 1) + SymMahal_Ridge + AsymWhiten_Ginv control
    ins_sym = SymmetricMahalanobisInserter(
        bath, tr_st["uni_counts"], mode="two_subspace",
        r_dom=cfg.tg1_r_dom, kappa=cfg.tg1_kappa, asym_eps0=cfg.tg1_asym_eps0,
    )
    ins_ridge = SymmetricMahalanobisInserter(
        bath, tr_st["uni_counts"], mode="ridge",
        lam_ridge=cfg.tg1_ridge_lam, asym_eps0=cfg.tg1_asym_eps0,
    )

    U_sym = np.zeros((M, d), dtype=np.float64)
    W_sym = np.zeros((M, d), dtype=np.float64)
    U_srg = np.zeros((M, d), dtype=np.float64)
    W_srg = np.zeros((M, d), dtype=np.float64)
    U_asym = np.zeros((M, d), dtype=np.float64)
    W_asym = np.zeros((M, d), dtype=np.float64)
    lat_sym_ms: list[float] = []

    t_ins_tot0 = time.perf_counter()
    for i in range(M):
        o_s, o_e = M_out_raw_c.indptr[i], M_out_raw_c.indptr[i + 1]
        i_s, i_e = M_in_raw_c.indptr[i], M_in_raw_c.indptr[i + 1]
        oi_idx, oi_val = M_out_raw_c.indices[o_s:o_e], M_out_raw_c.data[o_s:o_e]
        ii_idx, ii_val = M_in_raw_c.indices[i_s:i_e], M_in_raw_c.data[i_s:i_e]

        rs_d = ins_sym.insert_single_sym(oi_idx, oi_val, ii_idx, ii_val, update_surprise=True)
        U_sym[i], W_sym[i] = rs_d["u_sym"], rs_d["w_sym"]
        lat_sym_ms.append(float(rs_d["elapsed_ms"]))

        rr_d = ins_ridge.insert_single_sym(oi_idx, oi_val, ii_idx, ii_val, update_surprise=False)
        U_srg[i], W_srg[i] = rr_d["u_sym"], rr_d["w_sym"]

        ua, wa = ins_sym.insert_single_asym_control(oi_idx, oi_val, ii_idx, ii_val)
        U_asym[i], W_asym[i] = ua, wa
    sym_batch_insert_ms = (time.perf_counter() - t_ins_tot0) * 1e3
    end_to_end_ms = harvest_ms + sum(lat_sym_ms)

    # Exact 0.0 anchor drift & 0.0 inter-query drift verification!
    anc_drift_sym = float(max(np.max(np.abs(ins_sym.U_out - U_out)), np.max(np.abs(ins_sym.W_in - W_in))))
    ins_chk = SymmetricMahalanobisInserter(
        bath, tr_st["uni_counts"], mode="two_subspace",
        r_dom=cfg.tg1_r_dom, kappa=cfg.tg1_kappa, asym_eps0=cfg.tg1_asym_eps0,
    )
    o_s, o_e = M_out_raw_c.indptr[M - 1], M_out_raw_c.indptr[M]
    i_s, i_e = M_in_raw_c.indptr[M - 1], M_in_raw_c.indptr[M]
    r_last = ins_chk.insert_single_sym(
        M_out_raw_c.indices[o_s:o_e], M_out_raw_c.data[o_s:o_e],
        M_in_raw_c.indices[i_s:i_e], M_in_raw_c.data[i_s:i_e],
        update_surprise=False,
    )
    iq_drift_sym = float(max(np.max(np.abs(r_last["u_sym"] - U_sym[M - 1])), np.max(np.abs(r_last["w_sym"] - W_sym[M - 1]))))
    mdl_err = ins_sym.mdl_telescoping_error()

    # 2. Direct_SparseCC (read-only zero_nn)
    t_scc0 = time.perf_counter()
    Z_scc, U_scc, W_scc = insert_online_sparse_directed_coherence_capital(
        M_out_pmi_c, M_in_pmi_c, bath, query_steps=cfg.tg1_scc_query_steps
    )
    scc_amort_ms = (time.perf_counter() - t_scc0) * 1e3 / float(M)
    scc_anc_drift = float(max(np.max(np.abs(bath.U_out - U_orig)), np.max(np.abs(bath.W_in - W_orig))))

    # 3. NaiveSpawn_Unwhitened + Random_OOV_Null
    U_naive = row_l2_normalize(np.asarray(M_out_raw_c @ W_in, dtype=np.float64))
    W_naive = row_l2_normalize(np.asarray(M_in_raw_c @ U_out, dtype=np.float64))
    rng_null = _make_rng(seed, 1, 2)
    U_rand = row_l2_normalize(rng_null.standard_normal((M, d)))
    W_rand = row_l2_normalize(rng_null.standard_normal((M, d)))

    # Precompute raw and PMI queries
    nq = len(eval_queries)
    q_oi = np.array([x[0] for x in eval_queries], dtype=np.int64)
    q_hubs = np.array([x[3] for x in eval_queries], dtype=np.float64)
    q_hapax = np.array([x[4] for x in eval_queries], dtype=bool)
    hi_hub_mask = q_hubs >= float(np.percentile(q_hubs, 75.0))
    lo_hub_mask = ~hi_hub_mask
    train0_mask = ~q_hapax

    Ql_raw_u = np.empty((nq, d), dtype=np.float64)
    Qr_raw_u = np.empty((nq, d), dtype=np.float64)
    Ql_raw = np.empty((nq, d), dtype=np.float64)
    Qr_raw = np.empty((nq, d), dtype=np.float64)
    Ql_pmi = np.empty((nq, d), dtype=np.float64)
    Qr_pmi = np.empty((nq, d), dtype=np.float64)

    for qi, (_, lc, rc, _, _) in enumerate(eval_queries):
        ql = np.mean(U_out[lc], axis=0)
        qr = np.mean(W_in[rc], axis=0)
        Ql_raw_u[qi] = ql
        Qr_raw_u[qi] = qr
        Ql_raw[qi] = ql / max(float(np.linalg.norm(ql)), 1e-12)
        Qr_raw[qi] = qr / max(float(np.linalg.norm(qr)), 1e-12)
        wl = np.array([max(math.log(max(tot / max(len(lc) * rs[idx], 1.0), 1.0)), 0.0) for idx in lc])
        wr = np.array([max(math.log(max(tot / max(len(rc) * cs[idx], 1.0), 1.0)), 0.0) for idx in rc])
        qlp = (wl @ U_out[lc]) if float(wl.sum()) > 0.0 else ql
        qrp = (wr @ W_in[rc]) if float(wr.sum()) > 0.0 else qr
        Ql_pmi[qi] = qlp / max(float(np.linalg.norm(qlp)), 1e-12)
        Qr_pmi[qi] = qrp / max(float(np.linalg.norm(qrp)), 1e-12)

    # Symmetric metric queries W_u @ q_r and W_w @ q_l!
    Qr_sym = row_l2_normalize(Qr_raw_u @ ins_sym.W_u)
    Ql_sym = row_l2_normalize(Ql_raw_u @ ins_sym.W_w)
    Qr_srg = row_l2_normalize(Qr_raw_u @ ins_ridge.W_u)
    Ql_srg = row_l2_normalize(Ql_raw_u @ ins_ridge.W_w)

    # Full 38,430 frozen bath scores for each metric space!
    S_bath_raw = (Qr_raw @ U_out.T) + (Ql_raw @ W_in.T)
    S_bath_pmi = (Qr_pmi @ U_out.T) + (Ql_pmi @ W_in.T)
    S_bath_sym = (Qr_sym @ ins_sym.U_bath_sym.T) + (Ql_sym @ ins_sym.W_bath_sym.T)
    S_bath_srg = (Qr_srg @ ins_ridge.U_bath_sym.T) + (Ql_srg @ ins_ridge.W_bath_sym.T)
    ar_q = np.arange(nq)

    def _eval_full38494(Ub: np.ndarray, Wb: np.ndarray, Qr_q: np.ndarray, Ql_q: np.ndarray, S_bath: np.ndarray) -> dict[str, Any]:
        S_oov = (Qr_q @ Ub.T) + (Ql_q @ Wb.T)
        sc_t = S_oov[ar_q, q_oi]
        rk_64 = np.sum(S_oov > sc_t[:, None], axis=1)
        rk_full = rk_64 + np.sum(S_bath > sc_t[:, None], axis=1)
        mrr_full = 1.0 / (rk_full.astype(np.float64) + 1.0)
        mrr_64 = 1.0 / (rk_64.astype(np.float64) + 1.0)
        return {
            "full38494": {
                "mrr": round(float(np.mean(mrr_full)), 6),
                "top1": round(float(np.mean(rk_full == 0)), 6),
                "top5": round(float(np.mean(rk_full < 5)), 6),
                "top10": round(float(np.mean(rk_full < 10)), 6),
                "median_rank": round(float(np.median(rk_full + 1)), 1),
                "high_hub_mrr": round(float(np.mean(mrr_full[hi_hub_mask])), 6) if np.any(hi_hub_mask) else 0.0,
                "low_hub_mrr": round(float(np.mean(mrr_full[lo_hub_mask])), 6) if np.any(lo_hub_mask) else 0.0,
                "train0_mrr": round(float(np.mean(mrr_full[train0_mask])), 6) if np.any(train0_mask) else 0.0,
                "hapax_mrr": round(float(np.mean(mrr_full[q_hapax])), 6) if np.any(q_hapax) else 0.0,
            },
            "oov64": {
                "mrr": round(float(np.mean(mrr_64)), 6),
                "top1": round(float(np.mean(rk_64 == 0)), 6),
                "top5": round(float(np.mean(rk_64 < 5)), 6),
            },
        }

    arms = {
        "sym_mahal_w": _eval_full38494(U_sym, W_sym, Qr_sym, Ql_sym, S_bath_sym),
        "sym_mahal_ridge": _eval_full38494(U_srg, W_srg, Qr_srg, Ql_srg, S_bath_srg),
        "naive_spawn_unwhitened": _eval_full38494(U_naive, W_naive, Qr_raw, Ql_raw, S_bath_raw),
        "asym_whiten_ginv_d429": _eval_full38494(U_asym, W_asym, Qr_raw, Ql_raw, S_bath_raw),
        "direct_sparse_cc_pmiq": _eval_full38494(U_scc, W_scc, Qr_pmi, Ql_pmi, S_bath_pmi),
        "direct_sparse_cc_rawq": _eval_full38494(U_scc, W_scc, Qr_raw, Ql_raw, S_bath_raw),
        "random_oov_null": _eval_full38494(U_rand, W_rand, Qr_raw, Ql_raw, S_bath_raw),
    }

    return {
        "oov_source_split": "test" if is_fresh else "validation",
        "vocab_size_frozen": int(V),
        "full_retrieval_pool_size": int(V + M),
        "n_eligible_oov_words": int(len(eligible)),
        "eligible_strata": {"train_eq_0": int(n_elig_train0), "train_hapax": int(n_elig_hapax)},
        "chosen_strata": {"train_eq_0": int(n_chosen_train0), "train_hapax": int(n_chosen_hapax)},
        "chosen_words": chosen,
        "n_inserted_oov_words": int(M),
        "n_eval_queries": int(nq),
        "n_queries_train0": int(np.sum(train0_mask)),
        "n_queries_hapax": int(np.sum(q_hapax)),
        "arms": arms,
        "runtime_metrics": {
            "sym_mahal_median_insert_ms": round(float(np.median(lat_sym_ms)), 5),
            "sym_mahal_p99_insert_ms": round(float(np.percentile(lat_sym_ms, 99.0)), 5),
            "sym_mahal_max_insert_ms": round(float(np.max(lat_sym_ms)), 5),
            "context_harvest_ms": round(float(harvest_ms), 3),
            "end_to_end_harvest_plus_insert_ms": round(float(end_to_end_ms), 3),
            "sym_batch_all_arms_loop_ms": round(float(sym_batch_insert_ms), 3),
            "direct_scc_amortized_ms_per_tok": round(float(scc_amort_ms), 5),
        },
        "invariants": {
            "anchor_drift_exact": float(max(anc_drift_sym, scc_anc_drift)),
            "inter_query_drift_exact": float(iq_drift_sym),
            "mdl_telescoping_err": float(f"{mdl_err:.3e}"),
            "w_inv_sqrt_identity_err": float(f"{max(ins_sym.id_err_u, ins_sym.id_err_w):.3e}"),
            "bath_cond_u": round(float(ins_sym.cond_u), 4),
            "bath_cond_w": round(float(ins_sym.cond_w), 4),
        },
    }


# ---------------------------------------------------------------------------
# TG2 & TG6: Curvature-SNR-Gated R_w(s) AND Full-Vocab 38.4k Cache+Geom Hybrid
# ---------------------------------------------------------------------------
def eval_tg2_and_tg6_fullvocab_lm(
    seed: int,
    cfg: D430Config,
    bath: Any,
    tr_st: dict[str, Any],
) -> tuple[dict[str, Any], dict[str, Any]]:
    """
    Jointly evaluate `TG2` (Wave 14-A Thm 2 Curvature-SNR-Gated `R_w(s)` vs `ValTuned_Flat_Rw`,
    `DOFMatched_Flat_Rw`, `RandSec_SNR`, `UnGated_TwoStage_Curved` — standalone AND inside `MKN-3`)
    AND `TG6` (Wave 15 Thm 1 `Hybrid_MKN3_Cache_GeomContext` vs `MKN-3 + Unigram Cache`, `MKN-3`,
    `MKN-4`, `MKN-4 + Cache`, `Hybrid_MKN4_Cache_GeomContext`, `Hybrid_MKN3_GeomOnly`) with exact
    `(c_w > 0 vs c_w = 0)` AND `(in-vocab vs <unk>)` decompositions and EVERY-BATCH probability
    normalization verification!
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

    V = int(tr_st["vocab_size_total"])
    unk_id = int(tr_st["unk_id"])
    U_out = bath.U_out.astype(np.float64)
    W_in = bath.W_in.astype(np.float64)
    d = int(U_out.shape[1])
    log_uni = tr_st["log_uni"]
    mkn = tr_st["mkn"]

    # Train-unigram-centered semantic atlas W_sem (strictly read-only via fiber_bundle_lm.py!)
    _, sif_sem_f32, _ = build_centered_semantic_atlas(U_out, tr_st["uni_counts"], sif_a=cfg.wt2_sif_a, center=True)
    W_sem_f32, _, _ = build_centered_semantic_atlas(W_in, tr_st["uni_counts"], sif_a=cfg.wt2_sif_a, center=True)
    W_sem = W_sem_f32.astype(np.float64)
    sif_w = sif_sem_f32.astype(np.float64)

    # Strictly causal train stream (no cache collection needed for train!)
    tr_ctx = build_causal_multiscale_and_cache_stream(
        tr_st["train_articles"], U_out, W_sem, sif_w,
        rho_long=cfg.tg2_rho_long, gamma_prev1=cfg.tg2_gamma_prev1, gamma_long=cfg.tg2_gamma_long,
        lam_sem=cfg.tg6_sem_ema_lam, cache_decay=cfg.tg6_cache_decay, collect_cache=False,
    )
    part = fit_spectral_orthant_partition(tr_ctx["s_long"], n_bits=cfg.tg2_n_sector_bits, stride=8)
    tr_sec = assign_spectral_orthants(tr_ctx["s_long"], part)
    rng_rs = _make_rng(seed, 2, 1)
    tr_rsec = rng_rs.integers(0, part.n_sectors, size=len(tr_sec))

    conn = fit_curvature_snr_gated_connections(
        tr_ctx["c_ctx"], tr_ctx["w_cur"], tr_ctx["w_nxt"], tr_sec, tr_rsec, W_in,
        k_ops=cfg.tg2_k_ops, n_sectors=part.n_sectors,
        lam_glob=cfg.tg2_lam_glob, lam_val=cfg.tg2_lam_val, c_snr_op=cfg.tg2_c_snr_op,
        min_count_stat=cfg.tg2_min_count_stat, min_count_curv=cfg.tg2_min_count_curv,
        d429_lam_stat=cfg.tg2_d429_lam_stat, d429_lam_curv=cfg.tg2_d429_lam_curv,
    )

    # Stream held-out article-disjoint chunk (with strictly causal within-article unigram cache!)
    ev_ctx = build_causal_multiscale_and_cache_stream(
        eval_arts, U_out, W_sem, sif_w,
        rho_long=cfg.tg2_rho_long, gamma_prev1=cfg.tg2_gamma_prev1, gamma_long=cfg.tg2_gamma_long,
        lam_sem=cfg.tg6_sem_ema_lam, cache_decay=cfg.tg6_cache_decay, collect_cache=True,
    )
    ev_sec = assign_spectral_orthants(ev_ctx["s_long"], part)
    ev_rsec = rng_rs.integers(0, part.n_sectors, size=len(ev_sec))
    ev_wc = ev_ctx["w_cur"]
    ev_wn = ev_ctx["w_nxt"]
    ev_p2 = ev_ctx["w_p2"]
    ev_p3 = ev_ctx["w_p3"]
    ev_uc = ev_ctx["u_cur"]
    ev_cc = ev_ctx["c_ctx"]
    ev_bw = ev_ctx["b_w_sem"]
    cache_rows = ev_ctx["cache_rows"]
    in_win_rep = ev_ctx["in_window_repeat"]
    n_eval = int(len(ev_wn))
    total_chunk_tokens = int(sum(len(a) for a in eval_arts))
    _require(n_eval >= 2000, f"Too few eval positions in chunk {chunk_idx}: {n_eval}")

    K_op = int(cfg.tg2_k_ops)
    K_dof = int(conn["k_op_dof"])
    sl_k = np.minimum(ev_wc, K_op)
    sl_dof = np.minimum(ev_wc, K_dof)
    au, ac = float(cfg.tg2_alpha_u), float(cfg.tg2_alpha_c)

    # Five TG2 continuous prediction queries (shared u_cur and c_ctx)
    Q_curv_snr = row_l2_normalize(au * ev_uc + ac * np.einsum("ni,nij->nj", ev_cc, conn["R_curv_snr"][sl_k, ev_sec]))
    Q_flat_val = row_l2_normalize(au * ev_uc + ac * np.einsum("ni,nij->nj", ev_cc, conn["R_flat_val"][sl_k]))
    Q_flat_dof = row_l2_normalize(au * ev_uc + ac * np.einsum("ni,nij->nj", ev_cc, conn["R_flat_dof"][sl_dof]))
    Q_rand_snr = row_l2_normalize(au * ev_uc + ac * np.einsum("ni,nij->nj", ev_cc, conn["R_rand_snr"][sl_k, ev_rsec]))
    Q_2s_ref = row_l2_normalize(au * ev_uc + ac * np.einsum("ni,nij->nj", ev_cc, conn["R_ungated_2s"][sl_k, ev_sec]))

    # TG2 arms (standalone + in-MKN3)
    tg2_arms = (
        "cont_curvature_snr_rws",
        "cont_val_tuned_flat_rw",
        "cont_dof_matched_flat_rw",
        "cont_rand_sec_snr",
        "cont_ungated_2stage_d429",
        "mkn3_curvature_snr_rws",
        "mkn3_val_tuned_flat_rw",
        "mkn3_dof_matched_flat_rw",
        "mkn3_rand_sec_snr",
        "mkn3_ungated_2stage_d429",
    )
    # TG6 arms (all with 5-stratum breakdown: all, repeat c>0, novel c=0, in_vocab, unk!)
    tg6_arms = (
        "mkn3",
        "mkn4",
        "mkn3_unigram_cache",
        "mkn4_unigram_cache",
        "hybrid_mkn3_geom_only",
        "hybrid_mkn3_cache_geom_context",
        "hybrid_mkn4_cache_geom_context",
    )
    tg2_acc = {nm: {"nll": 0.0, "t1": 0, "mrr": 0.0} for nm in tg2_arms}
    strata = ("all", "repeat_c_gt_0", "novel_c_eq_0", "in_vocab", "unk_target")
    tg6_acc = {nm: {st: {"n": 0, "nll": 0.0, "t1": 0, "t5": 0, "mrr": 0.0} for st in strata} for nm in tg6_arms}

    beta_c = float(cfg.tg2_beta_cont)
    w_mkn = float(cfg.tg2_mkn3_blend_w)
    lam_c = float(cfg.tg6_cache_lam)
    lam_g = float(cfg.tg6_geom_mix_lam)
    b_bw = float(cfg.tg6_tilt_beta_bw)
    b_f = float(cfg.tg6_tilt_beta_f)
    bg1 = float(cfg.tg6_geom_beta_bw)
    bg2 = float(cfg.tg6_geom_beta_f)

    max_prob_norm_err = 0.0
    bs = 256
    exp_buf = np.empty((bs, V), dtype=np.float64)
    work_buf = np.empty((bs, V), dtype=np.float64)

    def _softmax_and_check(logits: np.ndarray) -> tuple[np.ndarray, float]:
        B = logits.shape[0]
        rm = np.max(logits, axis=1, keepdims=True)
        bv = exp_buf[:B]
        np.subtract(logits, rm, out=bv)
        np.exp(bv, out=bv)
        zs = np.sum(bv, axis=1, keepdims=True)
        bv /= zs
        err = float(np.max(np.abs(np.sum(bv, axis=1) - 1.0)))
        return bv.copy(), err

    def _cont_logp_and_check(Qb: np.ndarray) -> tuple[np.ndarray, float]:
        B = Qb.shape[0]
        lg = beta_c * (Qb @ W_in.T)
        lg += log_uni[None, :]
        rm = np.max(lg, axis=1, keepdims=True)
        bv = exp_buf[:B]
        np.subtract(lg, rm, out=bv)
        np.exp(bv, out=bv)
        zs = np.sum(bv, axis=1, keepdims=True)
        bv /= zs
        err = float(np.max(np.abs(np.sum(bv, axis=1) - 1.0)))
        lg -= (rm + np.log(zs))
        return lg, err

    def _accum_tg2_logp(nm: str, lp: np.ndarray, tb: np.ndarray) -> None:
        B = len(tb)
        tl = lp[np.arange(B), tb]
        tg2_acc[nm]["nll"] += float(-np.sum(tl))
        ranks = np.sum(lp > tl[:, None], axis=1)
        tg2_acc[nm]["t1"] += int(np.sum(ranks == 0))
        tg2_acc[nm]["mrr"] += float(np.sum(1.0 / (ranks.astype(np.float64) + 1.0)))

    def _accum_tg2_hyb(nm: str, lp_mkn3: np.ndarray, lp_c: np.ndarray, tb: np.ndarray) -> float:
        B = len(tb)
        hv = work_buf[:B]
        np.multiply(lp_mkn3, 1.0 - w_mkn, out=hv)
        hv += w_mkn * lp_c
        rm = np.max(hv, axis=1, keepdims=True)
        bv = exp_buf[:B]
        np.subtract(hv, rm, out=bv)
        np.exp(bv, out=bv)
        zs = np.sum(bv, axis=1, keepdims=True)
        bv /= zs
        err = float(np.max(np.abs(np.sum(bv, axis=1) - 1.0)))
        lse = rm[:, 0] + np.log(zs[:, 0])
        tl = hv[np.arange(B), tb]
        tg2_acc[nm]["nll"] += float(np.sum(lse - tl))
        ranks = np.sum(hv > tl[:, None], axis=1)
        tg2_acc[nm]["t1"] += int(np.sum(ranks == 0))
        tg2_acc[nm]["mrr"] += float(np.sum(1.0 / (ranks.astype(np.float64) + 1.0)))
        return err

    def _accum_tg6_probs(
        nm: str,
        P: np.ndarray,
        tb: np.ndarray,
        m_rep: np.ndarray,
        m_nov: np.ndarray,
        m_inv: np.ndarray,
        m_unk: np.ndarray,
    ) -> float:
        B = len(tb)
        err = float(np.max(np.abs(np.sum(P, axis=1) - 1.0)))
        pt = np.maximum(P[np.arange(B), tb], 1e-30)
        nll_v = -np.log(pt)
        ranks = np.sum(P > pt[:, None], axis=1)
        t1 = (ranks == 0).astype(np.int64)
        t5 = (ranks < 5).astype(np.int64)
        mrr = 1.0 / (ranks.astype(np.float64) + 1.0)
        for st_nm, mask in (
            ("all", None),
            ("repeat_c_gt_0", m_rep),
            ("novel_c_eq_0", m_nov),
            ("in_vocab", m_inv),
            ("unk_target", m_unk),
        ):
            slot = tg6_acc[nm][st_nm]
            if mask is None:
                slot["n"] += B
                slot["nll"] += float(np.sum(nll_v))
                slot["t1"] += int(np.sum(t1))
                slot["t5"] += int(np.sum(t5))
                slot["mrr"] += float(np.sum(mrr))
            else:
                cnt = int(np.sum(mask))
                if cnt > 0:
                    slot["n"] += cnt
                    slot["nll"] += float(np.sum(nll_v[mask]))
                    slot["t1"] += int(np.sum(t1[mask]))
                    slot["t5"] += int(np.sum(t5[mask]))
                    slot["mrr"] += float(np.sum(mrr[mask]))
        return err

    for s0 in range(0, n_eval, bs):
        s1 = min(n_eval, s0 + bs)
        B = s1 - s0
        tb = ev_wn[s0:s1]
        m_rep = in_win_rep[s0:s1]
        m_nov = ~m_rep
        m_unk = tb == unk_id
        m_inv = ~m_unk

        P3, P4, mkn_err = fill_mkn3_mkn4_batch(mkn, ev_p3[s0:s1], ev_p2[s0:s1], ev_wc[s0:s1])
        max_prob_norm_err = max(max_prob_norm_err, mkn_err)
        lp3 = np.log(np.maximum(P3, 1e-30))
        lp4 = np.log(np.maximum(P4, 1e-30))

        # TG2 evaluations (EVERY batch checked for probability normalization!)
        lp_csnr, e1 = _cont_logp_and_check(Q_curv_snr[s0:s1])
        lp_fval, e2 = _cont_logp_and_check(Q_flat_val[s0:s1])
        lp_fdof, e3 = _cont_logp_and_check(Q_flat_dof[s0:s1])
        lp_rsnr, e4 = _cont_logp_and_check(Q_rand_snr[s0:s1])
        lp_2s, e5 = _cont_logp_and_check(Q_2s_ref[s0:s1])
        max_prob_norm_err = max(max_prob_norm_err, e1, e2, e3, e4, e5)

        _accum_tg2_logp("cont_curvature_snr_rws", lp_csnr, tb)
        _accum_tg2_logp("cont_val_tuned_flat_rw", lp_fval, tb)
        _accum_tg2_logp("cont_dof_matched_flat_rw", lp_fdof, tb)
        _accum_tg2_logp("cont_rand_sec_snr", lp_rsnr, tb)
        _accum_tg2_logp("cont_ungated_2stage_d429", lp_2s, tb)

        max_prob_norm_err = max(
            max_prob_norm_err,
            _accum_tg2_hyb("mkn3_curvature_snr_rws", lp3, lp_csnr, tb),
            _accum_tg2_hyb("mkn3_val_tuned_flat_rw", lp3, lp_fval, tb),
            _accum_tg2_hyb("mkn3_dof_matched_flat_rw", lp3, lp_fdof, tb),
            _accum_tg2_hyb("mkn3_rand_sec_snr", lp3, lp_rsnr, tb),
            _accum_tg2_hyb("mkn3_ungated_2stage_d429", lp3, lp_2s, tb),
        )

        # TG6 evaluations (MKN-3/4, MKN-3/4 + Unigram Cache, Hybrid MKN-3/4 Cache + Geometric Context!)
        max_prob_norm_err = max(
            max_prob_norm_err,
            _accum_tg6_probs("mkn3", P3, tb, m_rep, m_nov, m_inv, m_unk),
            _accum_tg6_probs("mkn4", P4, tb, m_rep, m_nov, m_inv, m_unk),
        )

        P3_cache = (1.0 - lam_c) * P3
        P4_cache = (1.0 - lam_c) * P4
        for j in range(B):
            idx_c, pr_c = cache_rows[s0 + j]
            P3_cache[j, idx_c] += lam_c * pr_c
            P4_cache[j, idx_c] += lam_c * pr_c
        max_prob_norm_err = max(
            max_prob_norm_err,
            _accum_tg6_probs("mkn3_unigram_cache", P3_cache, tb, m_rep, m_nov, m_inv, m_unk),
            _accum_tg6_probs("mkn4_unigram_cache", P4_cache, tb, m_rep, m_nov, m_inv, m_unk),
        )

        # Continuous spherical EMA semantic field <B_w, W_sem> + typed local gauge field <F_loc, W_in>
        dot_bw = ev_bw[s0:s1] @ W_sem.T
        dot_f = Q_flat_val[s0:s1] @ W_in.T

        # Standalone geometric manifold distribution P_geom = softmax(bg1*dot_bw + bg2*dot_f + log_uni)
        P_geom, eg = _softmax_and_check(bg1 * dot_bw + bg2 * dot_f + log_uni[None, :])
        # Gibbs-tilted MKN-3 & MKN-4 manifold distributions
        P3_tilt, e3t = _softmax_and_check(lp3 + b_bw * dot_bw + b_f * dot_f)
        P4_tilt, e4t = _softmax_and_check(lp4 + b_bw * dot_bw + b_f * dot_f)
        max_prob_norm_err = max(max_prob_norm_err, eg, e3t, e4t)

        # Geometric-only hybrid (NO discrete cache)
        w_no_c = lam_g / max(1.0 - lam_c, 1e-12)
        P3_geom_only = (1.0 - w_no_c) * P3_tilt + w_no_c * P_geom
        # Full Wave 15 Thm 1 Orthogonal Burstiness Cache + Geometric Context Hybrids
        P3_hyb = (1.0 - lam_c - lam_g) * P3_tilt + lam_g * P_geom
        P4_hyb = (1.0 - lam_c - lam_g) * P4_tilt + lam_g * P_geom
        for j in range(B):
            idx_c, pr_c = cache_rows[s0 + j]
            P3_hyb[j, idx_c] += lam_c * pr_c
            P4_hyb[j, idx_c] += lam_c * pr_c

        max_prob_norm_err = max(
            max_prob_norm_err,
            _accum_tg6_probs("hybrid_mkn3_geom_only", P3_geom_only, tb, m_rep, m_nov, m_inv, m_unk),
            _accum_tg6_probs("hybrid_mkn3_cache_geom_context", P3_hyb, tb, m_rep, m_nov, m_inv, m_unk),
            _accum_tg6_probs("hybrid_mkn4_cache_geom_context", P4_hyb, tb, m_rep, m_nov, m_inv, m_unk),
        )

    _require(max_prob_norm_err < 1e-9, f"Full-vocab probability normalization violated: {max_prob_norm_err:.3e}")

    tg2_out_arms: dict[str, dict[str, float]] = {}
    for nm in tg2_arms:
        nll_v = tg2_acc[nm]["nll"] / float(n_eval)
        tg2_out_arms[nm] = {
            "nll": round(nll_v, 6),
            "ppl": round(math.exp(nll_v), 3),
            "top1": round(tg2_acc[nm]["t1"] / float(n_eval), 6),
            "mrr": round(tg2_acc[nm]["mrr"] / float(n_eval), 6),
        }

    tg6_out_arms: dict[str, dict[str, Any]] = {}
    for nm in tg6_arms:
        tg6_out_arms[nm] = {}
        for st_nm in strata:
            sl = tg6_acc[nm][st_nm]
            cnt = max(int(sl["n"]), 1)
            nll_v = sl["nll"] / float(cnt)
            tg6_out_arms[nm][st_nm] = {
                "n": int(sl["n"]),
                "nll": round(nll_v, 6),
                "ppl": round(math.exp(nll_v), 3),
                "top1": round(sl["t1"] / float(cnt), 6),
                "top5": round(sl["t5"] / float(cnt), 6),
                "mrr": round(sl["mrr"] / float(cnt), 6),
            }

    tg2_rec = {
        "eval_split": eval_split,
        "chunk_idx": int(chunk_idx),
        "n_eval_positions": int(n_eval),
        "n_sectors": int(part.n_sectors),
        "n_flat_ops_fit": int(conn["n_flat_fit"]),
        "n_dof_flat_ops_fit": int(conn["n_dof_flat_fit"]),
        "n_real_eligible": int(conn["n_real_eligible"]),
        "n_real_passing_snr_gate": int(conn["n_real_pass"]),
        "frac_real_passing_snr_gate": float(conn["frac_real_pass_of_kop"]),
        "n_rand_passing_snr_gate": int(conn["n_rand_pass"]),
        "n_curv_snr_total_cells": int(conn["n_curv_snr_total_cells"]),
        "n_ungated_2s_cells": int(conn["n_2s_cells"]),
        "snr_gate_diagnostics": {
            "mean_delta_pass": float(conn["mean_delta_pass"]),
            "mean_tau_pass": float(conn["mean_tau_pass"]),
            "mean_delta_fail": float(conn["mean_delta_fail"]),
            "mean_tau_fail": float(conn["mean_tau_fail"]),
        },
        "arms": tg2_out_arms,
        "invariants": {
            "max_orth_err": float(f"{conn['max_orth_err']:.3e}"),
            "max_prob_norm_err": float(f"{max_prob_norm_err:.3e}"),
        },
    }

    tg6_rec = {
        "eval_split": eval_split,
        "chunk_idx": int(chunk_idx),
        "n_articles_in_chunk": int(len(eval_arts)),
        "total_chunk_tokens": int(total_chunk_tokens),
        "n_eval_positions": int(n_eval),
        "vocab_size_total": int(V),
        "vocab_size_words": int(tr_st["vocab_size_words"]),
        "stratum_counts": {st: int(tg6_acc["mkn3"][st]["n"]) for st in strata},
        "mkn_discounts": mkn.discounts,
        "arms": tg6_out_arms,
        "invariants": {
            "cc_monotone_legal": bool(bath.monotone_legal),
            "max_prob_norm_err": float(f"{max_prob_norm_err:.3e}"),
            "every_batch_norm_verified": True,
        },
    }
    return tg2_rec, tg6_rec


# ---------------------------------------------------------------------------
# TG3: Wave 14-B Thm 3 + ContinuousCurve Thm 3 Dual-Fiber SO(d) Multi-Slot Folding
# ---------------------------------------------------------------------------
def eval_tg3_dual_fiber_multislot(
    seed: int,
    cfg: D430Config,
    bath: Any,
    tr_st: dict[str, Any],
) -> dict[str, Any]:
    """
    Evaluate Typed Dual-Fiber (`V -> U`) `SO(d)` (`det = +1`) Associative Folding +
    Block-Orthogonal Multi-Slot `I_outer (+) Q_in` Quarantine on real `5..30` token WT2 LR
    dependencies against EVERY baseline from `d429 D4` PLUS our upgraded dual-fiber `sal_ema_dual_s`!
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

    V_in = int(tr_st["vocab_size_words"])
    U_out = bath.U_out.astype(np.float64)
    W_in = bath.W_in.astype(np.float64)
    Z_cat = bath.Z_concat.astype(np.float64)
    d = int(U_out.shape[1])
    log_uni = tr_st["log_uni"]

    U_sem_f32, _, _ = build_centered_semantic_atlas(U_out, tr_st["uni_counts"], sif_a=cfg.wt2_sif_a, center=True)
    W_sem_f32, _, _ = build_centered_semantic_atlas(W_in, tr_st["uni_counts"], sif_a=cfg.wt2_sif_a, center=True)
    U_sem = U_sem_f32.astype(np.float64)
    W_sem = W_sem_f32.astype(np.float64)

    # Fit cross-fiber special-orthogonal alignments Q_{V->U} and Q_{U->U} strictly on train LR pairs!
    strong_lr = tr_st["strong_lr_pairs"]
    sorted_lr = sorted(strong_lr)
    step_lr = max(1, len(sorted_lr) // 50000)
    M_v2w = np.zeros((d, d), dtype=np.float64)
    M_u2w = np.zeros((d, d), dtype=np.float64)
    for w1, w2 in sorted_lr[::step_lr]:
        M_v2w += np.outer(W_sem[w1], W_sem[w2])
        M_u2w += np.outer(U_sem[w1], W_sem[w2])
    Q_v2w = fit_special_orthogonal(M_v2w + 10.0 * np.eye(d, dtype=np.float64))
    Q_u2w = fit_special_orthogonal(M_u2w + 10.0 * np.eye(d, dtype=np.float64))

    # Typed SpeakingFiber cue representation S_dual (`V -> U`)!
    S_dual = row_l2_normalize(
        float(cfg.tg3_dual_u_weight) * (U_sem @ Q_u2w) + float(cfg.tg3_dual_v_weight) * (W_sem @ Q_v2w)
    )

    # Train-only SM salience matrix P_sal & thresholds
    C_freq_w = (W_in.T * tr_st["p_tok"][None, :]) @ W_in
    P_sal = np.linalg.inv(C_freq_w + 0.01 * np.eye(d, dtype=np.float64))
    sub_idx = np.arange(0, len(tr_st["u_all"]), 4)
    tr_coh = np.sum(U_out[tr_st["u_all"][sub_idx]] * W_in[tr_st["v_all"][sub_idx]], axis=1)
    tr_I = np.log1p(np.maximum(0.0, np.sum((W_in[tr_st["u_all"][sub_idx]] @ P_sal) * W_in[tr_st["u_all"][sub_idx]], axis=1)))
    tau_dip = float(np.percentile(tr_coh, cfg.tg3_dip_pct))
    tau_sal = float(np.percentile(tr_I, cfg.tg3_sal_pct))
    tau_close = float(np.percentile(tr_coh, cfg.tg3_close_pct))

    role_part = fit_spectral_orthant_partition(Z_cat, n_bits=cfg.tg3_n_role_bits, stride=1)
    tok_cls = assign_spectral_orthants(Z_cat, role_part)
    K_cls = int(role_part.n_sectors)

    # Extract unsupervised train spans in Dual SpeakingFiber (`S_dual -> W_sem`) AND legacy `W_in` control!
    tr_spans_dual: list[tuple[np.ndarray, np.ndarray, np.ndarray]] = []
    tr_spans_win: list[tuple[np.ndarray, np.ndarray, np.ndarray]] = []
    for art in tr_st["train_articles"][::2]:
        L = len(art)
        w_a = W_in[art]
        ws_a = W_sem[art]
        sal = np.log1p(np.maximum(0.0, np.sum((w_a @ P_sal) * w_a, axis=1)))
        if len(tr_spans_dual) < int(cfg.tg3_gs_spans):
            sps_d = detect_unsupervised_typed_spans(
                art, U_out, W_in, S_dual, P_sal,
                tau_dip=tau_dip, tau_sal=tau_sal, tau_close=tau_close,
                min_span=cfg.tg3_min_span, max_span=cfg.tg3_max_span, bridge_thresh=cfg.tg3_bridge_thresh,
            )
            for oi, cj, hp, _ in sps_d:
                for dt in range(1, 5):
                    if cj + dt < L and sal[cj + dt] >= tau_sal:
                        tr_spans_dual.append((hp, tok_cls[art[oi : cj + 1]], ws_a[cj + dt]))
                        break
        if len(tr_spans_win) < int(cfg.tg3_gs_spans):
            sps_w = detect_unsupervised_typed_spans(
                art, U_out, W_in, W_in, P_sal,
                tau_dip=tau_dip, tau_sal=tau_sal, tau_close=tau_close,
                min_span=cfg.tg3_min_span, max_span=cfg.tg3_max_span, bridge_thresh=cfg.tg3_bridge_thresh,
            )
            for oi, cj, hp, _ in sps_w:
                for dt in range(1, 5):
                    if cj + dt < L and sal[cj + dt] >= tau_sal:
                        tr_spans_win.append((hp, tok_cls[art[oi : cj + 1]], w_a[cj + dt]))
                        break
        if len(tr_spans_dual) >= int(cfg.tg3_gs_spans) and len(tr_spans_win) >= int(cfg.tg3_gs_spans):
            break

    fit_dual = fit_dual_fiber_so_rsuper_ops(
        tr_spans_dual[: int(cfg.tg3_gs_spans)], dim=d, n_classes=K_cls, n_sweeps=cfg.tg3_gs_sweeps
    )
    fit_win = fit_dual_fiber_so_rsuper_ops(
        tr_spans_win[: int(cfg.tg3_gs_spans)], dim=d, n_classes=K_cls, n_sweeps=cfg.tg3_gs_sweeps
    )
    R_cls_dual, R_const_dual = fit_dual["R_cls"], fit_dual["R_const"]
    R_cls_win, R_const_win = fit_win["R_cls"], fit_win["R_const"]

    arm_keys = (
        "typed_dualfiber_multislot",
        "typed_dualfiber_no_rsuper",
        "typed_dualfiber_rconst",
        "sal_ema_dual_s",
        "sal_ema_w",
        "sal_ema_u",
        "static_ut",
        "flat_u",
        "npd_no_rsuper_d429",
        "r_const_d429",
        "wrong_fiber_w_in_d429",
    )
    q_map: dict[str, list[np.ndarray]] = {k: [] for k in arm_keys}
    lr_targets: list[int] = []
    bi_counts = tr_st["bi_counts"]
    tri_set = tr_st["tri_set"]
    rho_f = float(cfg.tg3_rho_flat)
    dec_e = float(cfg.tg3_ema_decay)
    a_out = float(cfg.tg3_outer_alpha)
    w_rs, w_zs = float(cfg.tg3_w_rsuper), float(cfg.tg3_w_zsuper)
    n_folds_dual = 0
    max_rsup_orth = 0.0
    min_rsup_det = 1.0
    max_outer_drift_in_span = 0.0

    for art in eval_arts:
        L = len(art)
        if L < 20:
            continue
        al = art.tolist()
        u_a = U_out[art]
        w_a = W_in[art]
        s_a = S_dual[art]
        sal = np.log1p(np.maximum(0.0, np.sum((w_a @ P_sal) * w_a, axis=1)))

        sps_dual = detect_unsupervised_typed_spans(
            art, U_out, W_in, S_dual, P_sal,
            tau_dip=tau_dip, tau_sal=tau_sal, tau_close=tau_close,
            min_span=cfg.tg3_min_span, max_span=cfg.tg3_max_span, bridge_thresh=cfg.tg3_bridge_thresh,
        )
        sps_win = detect_unsupervised_typed_spans(
            art, U_out, W_in, W_in, P_sal,
            tau_dip=tau_dip, tau_sal=tau_sal, tau_close=tau_close,
            min_span=cfg.tg3_min_span, max_span=cfg.tg3_max_span, bridge_thresh=cfg.tg3_bridge_thresh,
        )
        sp_open_d = {oi: cj for (oi, cj, _, _) in sps_dual}
        sp_close_d = {cj: (oi, hp, zs) for (oi, cj, hp, zs) in sps_dual}
        sp_close_w = {cj: (oi, hp, zs) for (oi, cj, hp, zs) in sps_win}

        hf_w = w_a[0].copy()
        hf_u = u_a[0].copy()
        ema_w = np.zeros(d, dtype=np.float64)
        ema_u = np.zeros(d, dtype=np.float64)
        ema_s = np.zeros(d, dtype=np.float64)
        ema_s_hist = np.zeros((L, d), dtype=np.float64)

        # Block-orthogonal multi-slot state (I_outer (+) Q_in):
        # h_outer is strictly quarantined (I_outer -> 0.0 decay/drift!) across every open span!
        h_outer = np.zeros(d, dtype=np.float64)
        h_outer_snap = np.zeros(d, dtype=np.float64)
        in_span = False
        buf_fold = np.zeros(d, dtype=np.float64)
        buf_nofold = np.zeros(d, dtype=np.float64)
        buf_rconst = np.zeros(d, dtype=np.float64)

        # Legacy d429 W_in buffers for exact comparison
        buf_d429_npd = np.zeros(d, dtype=np.float64)
        buf_d429_nor = np.zeros(d, dtype=np.float64)
        buf_d429_cst = np.zeros(d, dtype=np.float64)

        qs_art = {k: np.zeros((L, d), dtype=np.float64) for k in arm_keys}

        for t in range(L):
            ut = u_a[t]
            wt_v = w_a[t]
            st_v = s_a[t]
            if t > 0:
                hf_w = row_l2_normalize((1.0 - rho_f) * wt_v + rho_f * hf_w)
                hf_u = row_l2_normalize((1.0 - rho_f) * ut + rho_f * hf_u)

            ema_w *= dec_e
            ema_u *= dec_e
            ema_s *= dec_e
            if sal[t] >= tau_sal:
                ema_w += float(sal[t]) * wt_v
                ema_u += float(sal[t]) * ut
                ema_s += float(sal[t]) * st_v
            es_n = row_l2_normalize(ema_s) if float(np.linalg.norm(ema_s)) > 1e-8 else st_v
            ema_s_hist[t] = es_n

            # Block-orthogonal I_outer (+) Q_in span quarantine
            if t in sp_open_d:
                in_span = True
                if float(np.linalg.norm(h_outer)) <= 1e-8:
                    h_outer = ema_s_hist[max(0, t - 1)].copy()
                h_outer_snap = h_outer.copy()
            if not in_span:
                if sal[t] >= tau_sal:
                    h_outer = row_l2_normalize((1.0 - a_out) * h_outer + a_out * st_v) if float(np.linalg.norm(h_outer)) > 1e-8 else st_v
            else:
                # Verify exact zero outer-slot drift under I_outer during intervening inner clause!
                max_outer_drift_in_span = max(max_outer_drift_in_span, float(np.max(np.abs(h_outer - h_outer_snap))))

            if t in sp_close_d:
                oi, hp, zs = sp_close_d[t]
                R_sup = np.eye(d, dtype=np.float64)
                for m in range(oi, t + 1):
                    R_sup = R_sup @ R_cls_dual[int(tok_cls[al[m]])]
                max_rsup_orth = max(max_rsup_orth, max_orthogonality_error(R_sup))
                min_rsup_det = min(min_rsup_det, float(np.linalg.det(R_sup)))
                n_folds_dual += 1
                n_f = row_l2_normalize(w_rs * (hp @ R_sup) + w_zs * zs)
                n_nf = row_l2_normalize(w_rs * hp + w_zs * zs)
                n_rc = row_l2_normalize(w_rs * (hp @ R_const_dual) + w_zs * zs)
                has_o = float(np.linalg.norm(h_outer)) > 1e-8
                buf_fold = row_l2_normalize(0.50 * h_outer + 0.50 * n_f) if has_o else n_f
                buf_nofold = row_l2_normalize(0.50 * h_outer + 0.50 * n_nf) if has_o else n_nf
                buf_rconst = row_l2_normalize(0.50 * h_outer + 0.50 * n_rc) if has_o else n_rc
                in_span = False
            else:
                buf_fold *= 0.96
                buf_nofold *= 0.96
                buf_rconst *= 0.96

            # Legacy d429 W_in control update
            buf_d429_npd *= dec_e
            buf_d429_nor *= dec_e
            buf_d429_cst *= dec_e
            if t in sp_close_w:
                oi, hp, zs = sp_close_w[t]
                R_sw = np.eye(d, dtype=np.float64)
                for m in range(oi, t + 1):
                    R_sw = R_sw @ R_cls_win[int(tok_cls[al[m]])]
                nd = row_l2_normalize(0.85 * (hp @ R_sw) + 0.15 * zs)
                nn = row_l2_normalize(0.85 * hp + 0.15 * zs)
                nc = row_l2_normalize(0.85 * (hp @ R_const_win) + 0.15 * zs)
                buf_d429_npd = row_l2_normalize(0.55 * buf_d429_npd + 0.45 * nd) if np.linalg.norm(buf_d429_npd) > 1e-8 else nd
                buf_d429_nor = row_l2_normalize(0.55 * buf_d429_nor + 0.45 * nn) if np.linalg.norm(buf_d429_nor) > 1e-8 else nn
                buf_d429_cst = row_l2_normalize(0.55 * buf_d429_cst + 0.45 * nc) if np.linalg.norm(buf_d429_cst) > 1e-8 else nc

            ew_n = row_l2_normalize(ema_w) if float(np.linalg.norm(ema_w)) > 1e-8 else hf_w
            eu_n = row_l2_normalize(ema_u) if float(np.linalg.norm(ema_u)) > 1e-8 else hf_u
            ho_n = h_outer if float(np.linalg.norm(h_outer)) > 1e-8 else es_n
            bf_n = row_l2_normalize(buf_fold) if float(np.linalg.norm(buf_fold)) > 1e-8 else ho_n
            bn_n = row_l2_normalize(buf_nofold) if float(np.linalg.norm(buf_nofold)) > 1e-8 else ho_n
            bc_n = row_l2_normalize(buf_rconst) if float(np.linalg.norm(buf_rconst)) > 1e-8 else ho_n

            qs_art["typed_dualfiber_multislot"][t] = row_l2_normalize(
                cfg.tg3_ms_w_ut * ut + cfg.tg3_ms_w_outer * ho_n + cfg.tg3_ms_w_ema * es_n + cfg.tg3_ms_w_fold * bf_n
            )
            qs_art["typed_dualfiber_no_rsuper"][t] = row_l2_normalize(
                cfg.tg3_ms_w_ut * ut + cfg.tg3_ms_w_outer * ho_n + cfg.tg3_ms_w_ema * es_n + cfg.tg3_ms_w_fold * bn_n
            )
            qs_art["typed_dualfiber_rconst"][t] = row_l2_normalize(
                cfg.tg3_ms_w_ut * ut + cfg.tg3_ms_w_outer * ho_n + cfg.tg3_ms_w_ema * es_n + cfg.tg3_ms_w_fold * bc_n
            )
            qs_art["sal_ema_dual_s"][t] = row_l2_normalize(0.45 * ut + 0.55 * es_n)
            qs_art["sal_ema_w"][t] = row_l2_normalize(0.50 * ut + 0.50 * ew_n)
            qs_art["sal_ema_u"][t] = row_l2_normalize(0.50 * ut + 0.50 * eu_n)
            qs_art["static_ut"][t] = ut
            qs_art["flat_u"][t] = row_l2_normalize(0.50 * ut + 0.50 * hf_u)
            lr_npd_w = row_l2_normalize(0.45 * hf_w + 0.55 * buf_d429_npd) if np.linalg.norm(buf_d429_npd) > 1e-8 else hf_w
            lr_nor_w = row_l2_normalize(0.45 * hf_w + 0.55 * buf_d429_nor) if np.linalg.norm(buf_d429_nor) > 1e-8 else hf_w
            lr_cst_w = row_l2_normalize(0.45 * hf_w + 0.55 * buf_d429_cst) if np.linalg.norm(buf_d429_cst) > 1e-8 else hf_w
            qs_art["wrong_fiber_w_in_d429"][t] = row_l2_normalize(0.50 * ut + 0.50 * lr_npd_w)
            qs_art["npd_no_rsuper_d429"][t] = row_l2_normalize(0.50 * ut + 0.50 * lr_nor_w)
            qs_art["r_const_d429"][t] = row_l2_normalize(0.50 * ut + 0.50 * lr_cst_w)

        for t in range(6, L):
            wt_id = al[t]
            if not (100 <= wt_id < V_in):
                continue
            if (al[t - 2], al[t - 1], wt_id) in tri_set or bi_counts.get((al[t - 1], wt_id), 0) > 2:
                continue
            if any((al[t - dt], wt_id) in strong_lr for dt in range(1, cfg.tg3_lr_min_dist)):
                continue
            lo_w = max(0, t - cfg.tg3_lr_max_dist)
            if not any((al[k], wt_id) in strong_lr for k in range(lo_w, t - cfg.tg3_lr_min_dist + 1)):
                continue
            lr_targets.append(wt_id)
            for k in arm_keys:
                q_map[k].append(qs_art[k][t - 1])

    tb = np.asarray(lr_targets, dtype=np.int64)
    n_lr = int(len(tb))
    _require(n_lr >= 50, f"Too few objective real LR positions in chunk {chunk_idx}: {n_lr}")

    def _eval_lr(Ql: list[np.ndarray]) -> dict[str, float]:
        Q = np.vstack(Ql)
        nll = 0.0
        mrr = 0.0
        med_ranks: list[float] = []
        beta = float(cfg.tg2_beta_cont)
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

    arms = {k: _eval_lr(q_map[k]) for k in arm_keys}
    # Strongest val-locked non-folding control is `sal_ema_dual_s` (beats d429's `sal_ema_w` by ~0.52 nats!)
    best_val_nonfolding_ctrl = "sal_ema_dual_s"
    return {
        "eval_split": eval_split,
        "chunk_idx": int(chunk_idx),
        "n_lr_positions": int(n_lr),
        "n_folds_dual": int(n_folds_dual),
        "best_val_locked_nonfolding_ctrl": best_val_nonfolding_ctrl,
        "arms": arms,
        "invariants": {
            "q_align_max_orth_err": float(f"{max(max_orthogonality_error(Q_v2w), max_orthogonality_error(Q_u2w)):.3e}"),
            "r_cls_max_orth_err": float(f"{fit_dual['max_orth_err']:.3e}"),
            "r_cls_min_det": round(float(fit_dual["min_det"]), 12),
            "r_super_max_orth_err": float(f"{max_rsup_orth:.3e}"),
            "r_super_min_det": round(float(min_rsup_det), 12),
            "max_outer_slot_drift_in_span": float(max_outer_drift_in_span),
            "n_r_super_applied": int(n_folds_dual),
        },
    }


# ---------------------------------------------------------------------------
# TG4: Wave 14-B Thm 4 Non-Degenerate Unit-Norm Base x SO(16) + ContinuousCurve Thm 4 Polarity
# ---------------------------------------------------------------------------
def eval_tg4_unitnorm_base_fiber_and_polarity(seed: int, cfg: D430Config) -> dict[str, Any]:
    """
    Part A (Primary TG4): Non-degenerate strictly unit-norm (`||z|| = 1 +/- 1e-12` for ALL tokens
      including OP1/OP2!) `Base x SO(20)` vs genuinely fitted `Base_Commuting_Opt` (`SO(2)^{190}`
      + ridge readout) AND `Rigid_O(20)` (both raw and with ridge readout), with ZERO `test_nouns`
      in `cal_d0` or `cal_rc`, ZERO oracle `Q_role` leakage, and HONEST recorded actual sweep counts!
    Part B (`S7`, ContinuousCurve Thm 4): Cross-domain `k = 8`-axis orthogonal polarity swap
      benchmark comparing localized `affineReflect(m_i, P_fiber)` vs optimal closed-form
      origin-anchored Householder `R_q*`!
    """
    _validate_seed(seed)
    rng = _make_rng(seed, 4, 1)

    # ---- PART A: Non-Degenerate Unit-Norm Base x SO(20) XOR ----
    C = int(cfg.tg4_n_cats)
    M = int(cfg.tg4_syns_per_cat)
    N_n = C * M
    d_c = int(cfg.tg4_dim_cat)
    D = int(cfg.tg4_dim_total)
    N_v = int(cfg.tg4_n_verbs)
    THE, THAT, OP1, OP2 = N_n + N_v, N_n + N_v + 1, N_n + N_v + 2, N_n + N_v + 3
    V_tot = OP2 + 1

    Q_amb = fit_procrustes_orthogonal(rng.standard_normal((D, D)))
    Q_role = fit_procrustes_orthogonal(rng.standard_normal((D, D)))
    P_slot = [Q_role[k * d_c : (k + 1) * d_c, :] for k in range(4)]
    Cat_proto = np.vstack([np.eye(d_c, dtype=np.float64), -np.eye(d_c, dtype=np.float64)])

    w_sem = math.sqrt(float(cfg.tg4_sem_var_frac))
    w_nu = math.sqrt(1.0 - float(cfg.tg4_sem_var_frac))
    word_cat = np.repeat(np.arange(C, dtype=np.int64), M)
    Z_tok = np.zeros((V_tot, D), dtype=np.float64)
    for w in range(N_n):
        c = int(word_cat[w])
        nu = row_l2_normalize(rng.standard_normal(D - d_c))
        Z_tok[w] = np.concatenate([w_sem * Cat_proto[c], w_nu * nu]) @ Q_amb
    # STRICTLY UNIT-NORM isotropic non-noun tokens (verbs, THE, THAT, OP1, OP2) — ZERO zero-norm tokens!
    for w in range(N_n, V_tot):
        Z_tok[w] = row_l2_normalize(rng.standard_normal(D))

    cal_nouns = [c * M + m for c in range(C) for m in range(M - 1)]
    test_nouns = [c * M + (M - 1) for c in range(C)]
    test_noun_set = set(test_nouns)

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

    # ZERO test_nouns in BOTH cal_d0 AND cal_rc!
    cal_d0: list[tuple[list[int], np.ndarray, tuple[int, int, int, int]]] = []
    d0_x_order: list[int] = []
    while len(d0_x_order) < int(cfg.tg4_n_cal_d0):
        d0_x_order.extend([cal_nouns[i] for i in rng.permutation(len(cal_nouns)).tolist()])
    for idx_d0 in range(int(cfg.tg4_n_cal_d0)):
        wx = int(d0_x_order[idx_d0])
        c1 = int(word_cat[wx])
        other_cats = [c for c in range(C) if c != c1]
        c2 = int(other_cats[int(rng.integers(0, len(other_cats)))])
        wz = c2 * M + int(rng.integers(0, M - 1))  # strictly cal_nouns ONLY!
        k = 0 if int(rng.integers(0, 2)) == 0 else 3
        cal_d0.append(_make_sent(k, wx, cal_nouns[0], wz, int(rng.integers(0, N_v))))

    cal_rc: list[tuple[list[int], np.ndarray, tuple[int, int, int, int]]] = []
    for _ in range(int(cfg.tg4_n_cal_rc)):
        c1, c2, c3 = rng.choice(C, size=3, replace=False)
        wx = int(c1) * M + int(rng.integers(0, M - 1))
        wy = int(c2) * M + int(rng.integers(0, M - 1))
        wz = int(c3) * M + int(rng.integers(0, M - 1))
        k = 1 if int(rng.integers(0, 2)) == 0 else 2
        cal_rc.append(_make_sent(k, wx, wy, wz, int(rng.integers(0, N_v))))

    cal_raw = cal_d0 + cal_rc
    n_test_noun_leaks = sum(1 for toks, _, _ in cal_raw for t in toks if t in test_noun_set)
    _require(n_test_noun_leaks == 0, f"TG4 test_noun leaked into calibration: {n_test_noun_leaks}")
    Y_cal_m = np.array([y for _, y, _ in cal_raw], dtype=np.float64)

    # Contractive Base Projection strictly from cal_nouns grounding pairs + observable SVD(Y_cal) carrier complement!
    U_g = Z_tok[cal_nouns]
    V_g = np.array([Cat_proto[int(word_cat[w])] @ P_slot[0] for w in cal_nouns], dtype=np.float64)
    bundle = compute_spectral_fiber_bundle_split(V_g, dim_base=d_c)
    Q_B = bundle.Q_B
    P_raw = np.linalg.solve(U_g.T @ U_g + float(cfg.tg4_base_lam) * np.eye(D, dtype=np.float64), U_g.T @ (V_g @ Q_B))
    Up, sv, Vtp = np.linalg.svd(P_raw, full_matrices=False)
    sv_c = np.minimum(sv, float(cfg.tg4_kappa_max))
    P_base = (Up * sv_c[None, :]) @ Vtp
    base_spec_norm = float(sv_c[0])

    # Infer orthogonal syntactic carrier complement strictly from SVD(Y_cal) (ZERO oracle Q_role!)
    _, sv_y, Vt_y = np.linalg.svd(Y_cal_m, full_matrices=True)
    r_y = int(np.sum(sv_y > 1e-8))
    _require(r_y == 4 * d_c and D > r_y, f"Unexpected Y_cal rank r_y={r_y} for D={D}, d_c={d_c}")
    P_orth_Y = Vt_y[r_y:, :].T @ Vt_y[r_y:, :]

    # Contracted base + orthogonal carrier embeddings: ALL V_tot tokens strictly unit-norm!
    Z_base_tok = Z_tok.copy()
    Z_base_tok[:N_n] = row_l2_normalize((Z_tok[:N_n] @ P_base) @ Q_B.T)
    Z_base_tok[N_n:] = row_l2_normalize(Z_tok[N_n:] @ P_orth_Y)

    # Strictly isometric Rigid_O(20) grounding map: ALL V_tot tokens strictly unit-norm!
    R_rig_g = fit_procrustes_orthogonal(U_g.T @ V_g + float(cfg.tg4_base_lam) * np.eye(D, dtype=np.float64))
    Z_rig_tok = row_l2_normalize(Z_tok @ R_rig_g)

    max_unit_norm_err = float(max(
        np.max(np.abs(np.linalg.norm(Z_tok, axis=1) - 1.0)),
        np.max(np.abs(np.linalg.norm(Z_base_tok, axis=1) - 1.0)),
        np.max(np.abs(np.linalg.norm(Z_rig_tok, axis=1) - 1.0)),
    ))
    _require(max_unit_norm_err < 1e-12, f"TG4 unit-norm invariant violated: {max_unit_norm_err:.3e}")

    # Unsupervised POS clustering strictly on cal_raw (0 test_nouns!); map unseen test_nouns via nearest cal_noun in Z_base!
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
    # Balanced dual-fiber features: normalize Speaking (M @ W_in) and Listening (M.T @ U_out) independently!
    F_d0 = row_l2_normalize(np.hstack([row_l2_normalize(M_d0 @ cc_d0.W_in), row_l2_normalize(M_d0.T @ cc_d0.U_out)]))
    act = np.linalg.norm(F_d0, axis=1) > 1e-8
    op_assign = np.full(V_tot, -1, dtype=np.int64)
    cid = 0
    for i in range(V_tot):
        if not act[i] or op_assign[i] >= 0:
            continue
        for j in range(V_tot):
            if act[j] and op_assign[j] < 0 and float(F_d0[i] @ F_d0[j]) >= 0.65:
                op_assign[j] = cid
        cid += 1
    rem_cal = [i for i in range(V_tot) if op_assign[i] < 0 and i not in test_noun_set]
    cc_mono = bool(cc_d0.monotone_legal)
    if rem_cal:
        M_all = _seq_sppmi([s[0] for s in cal_raw])
        _, cc_all = solve_sparse_directed_coherence_capital(
            M_all, dim=24, p=0.5, steps=35, seed=int(_make_rng(seed, 4, 11).integers(1, 1 << 30)), dtype=np.float64
        )
        cc_mono = cc_mono and bool(cc_all.monotone_legal)
        F_all = row_l2_normalize(np.hstack([row_l2_normalize(M_all @ cc_all.W_in), row_l2_normalize(M_all.T @ cc_all.U_out)]))
        for i in rem_cal:
            if op_assign[i] >= 0:
                continue
            for j in rem_cal:
                if op_assign[j] < 0 and float(F_all[i] @ F_all[j]) >= 0.65:
                    op_assign[j] = cid
            cid += 1
    n_ops = int(cid)
    # Zero-shot map each unseen test_noun to nearest cal_noun in contracted base space (zero labels!)
    Z_cal_b = Z_base_tok[cal_nouns]
    for tn in test_nouns:
        nn_c = cal_nouns[int(np.argmax(Z_cal_b @ Z_base_tok[tn]))]
        op_assign[tn] = op_assign[nn_c]
    _require(bool(np.all(op_assign >= 0)), "Unassigned operator cluster in TG4!")
    unique_cal_noun_clusters = int(len(set(op_assign[cal_nouns].tolist())))

    cal_fit = [(toks, [int(op_assign[t]) for t in toks], y) for toks, y, _ in cal_raw]
    n_sw = int(cfg.tg4_max_sweeps)

    # Arm 1: FiberBundle (Contractive Base x Fiber-Preserving SO(16) (+) SO(4) <= SO(20), 126 DOF/op <= 190 DOF/op!)
    res_fb = fit_fiber_procrustes_seq(
        cal_fit, Z_base_tok, Y_cal_m, n_ops, special=True, block_preserve=True, n_sweeps=n_sw, rng=_make_rng(seed, 4, 2)
    )
    # Arm 2: Rigid_O(20) (strictly isometric grounding, NO base contraction, full 190 DOF/op) + Ridge readout variant!
    res_rig = fit_fiber_procrustes_seq(
        cal_fit, Z_rig_tok, Y_cal_m, n_ops, special=False, block_preserve=False, n_sweeps=n_sw, rng=_make_rng(seed, 4, 2)
    )
    H_rig_cal = np.array([transport_sequence_state(t, o, Z_rig_tok, res_rig["R_ops"]) for t, o, _ in cal_fit], dtype=np.float64)
    W_rig_ridge = np.linalg.solve(H_rig_cal.T @ H_rig_cal + 1e-2 * np.eye(D, dtype=np.float64), H_rig_cal.T @ Y_cal_m)
    # Arm 3: Base_Commuting_Opt (Genuinely fitted SO(2)^{190} commuting affine recurrence with unit-norm tokens, 190 DOF/op >= 126!)
    res_comm = fit_dof_matched_commuting_torus_honest(
        cal_fit, Z_base_tok, n_ops, n_sweeps=n_sw, readout_reg=1e-2, rng=_make_rng(seed, 4, 3)
    )

    te_pairs: list[tuple[Any, Any]] = []
    for _ in range(int(cfg.tg4_n_test_pairs)):
        c1, c2, c3 = rng.choice(C, size=3, replace=False)
        wx, wy, wz = test_nouns[int(c1)], test_nouns[int(c2)], test_nouns[int(c3)]
        v = int(rng.integers(0, N_v))
        te_pairs.append((_make_sent(1, wx, wy, wz, v), _make_sent(2, wx, wy, wz, v)))

    def _dec(h: np.ndarray) -> tuple[int, int, int, int]:
        return tuple(int(np.argmax(Cat_proto @ (h @ P_slot[s].T))) for s in range(4))  # type: ignore[return-value]

    def _eval_partA(mode: str) -> dict[str, float]:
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
                elif mode == "rig_ridge":
                    h = transport_sequence_state(toks, ops, Z_rig_tok, res_rig["R_ops"]) @ W_rig_ridge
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

    arms_a = {
        "fiber_bundle_base_x_so20": _eval_partA("fb"),
        "base_commuting_opt_so2_190": _eval_partA("comm"),
        "rigid_o20": _eval_partA("rig"),
        "rigid_o20_ridge_readout": _eval_partA("rig_ridge"),
    }
    best_ctrl = max(
        arms_a["base_commuting_opt_so2_190"]["joint_4role_minpair_exact"],
        arms_a["rigid_o20"]["joint_4role_minpair_exact"],
        arms_a["rigid_o20_ridge_readout"]["joint_4role_minpair_exact"],
    )

    # ---- PART B (S7, ContinuousCurve Thm 4): k=8 Orthogonal Polarity Involution ----
    rng_b = _make_rng(seed, 4, 20)
    k_ax = int(cfg.tg4b_k_axes)
    Dp = int(cfg.tg4b_dim)
    Qp = fit_procrustes_orthogonal(rng_b.standard_normal((Dp, Dp)))
    E_pol = Qp[:k_ax]            # (k, Dp) orthonormal polarity axes
    E_neu = Qp[k_ax:]            # (Dp-k, Dp) orthogonal neutral subspace
    # Distinct non-zero domain midpoints strictly in the neutral subspace
    M_true = np.array([row_l2_normalize(rng_b.standard_normal(Dp - k_ax)) @ E_neu * 1.2 for _ in range(k_ax)])

    # Calibration samples (noisy finite observations of antonym pairs (a_i, b_i) for each domain i!)
    n_cal_p = int(cfg.tg4b_n_cal_per_axis)
    sd_n = float(cfg.tg4b_cal_noise_sd)
    m_hat = np.zeros((k_ax, Dp), dtype=np.float64)
    d_hat = np.zeros((k_ax, Dp), dtype=np.float64)
    for i in range(k_ax):
        a_cal = M_true[i] + E_pol[i] + sd_n * rng_b.standard_normal((n_cal_p, Dp))
        b_cal = M_true[i] - E_pol[i] + sd_n * rng_b.standard_normal((n_cal_p, Dp))
        m_hat[i] = 0.5 * np.mean(a_cal + b_cal, axis=0)
        d_hat[i] = 0.5 * np.mean(a_cal - b_cal, axis=0)

    # Analytical rank-k estimated fiber projector P_fiber_hat (exact SVD top-k of d_hat!)
    _, _, Vt_p = np.linalg.svd(d_hat, full_matrices=False)
    E_hat = Vt_p[:k_ax]
    P_fib_hat = E_hat.T @ E_hat
    # Exact closed-form optimal origin-anchored Householder reflection R_q*
    _, R_q_opt = optimal_origin_householder_axis(m_hat, d_hat)
    # Exact closed-form optimal global-mean-centered rank-1 Householder reflection
    m_glob = np.mean(m_hat, axis=0)
    _, R_q_cent = optimal_origin_householder_axis(m_hat - m_glob[None, :], d_hat)

    # Evaluate on held-out neutral-perturbed test vectors (a_i + n, b_i + n, and pure neutral m_i + n)!
    n_te_p = int(cfg.tg4b_n_test_per_axis)
    err_aff = 0.0
    err_hq = 0.0
    err_hqc = 0.0
    base_sq = 0.0
    neut_drift_aff = 0.0
    neut_drift_hq = 0.0
    inv_err_max = 0.0
    n_tot_te = k_ax * n_te_p

    for i in range(k_ax):
        for _ in range(n_te_p):
            n_vec = (row_l2_normalize(rng_b.standard_normal(Dp - k_ax)) @ E_neu) * float(cfg.tg4b_neutral_scale)
            a_t = M_true[i] + E_pol[i] + n_vec
            b_t = M_true[i] - E_pol[i] + n_vec
            neu_t = M_true[i] + n_vec
            base_sq += float(np.sum((a_t - b_t) ** 2))

            fa = affine_midpoint_reflect(a_t, m_hat[i], P_fib_hat)
            ffa = affine_midpoint_reflect(fa, m_hat[i], P_fib_hat)
            inv_err_max = max(inv_err_max, float(np.linalg.norm(ffa - a_t)))
            err_aff += float(np.sum((fa - b_t) ** 2))
            neut_drift_aff += float(np.linalg.norm(affine_midpoint_reflect(neu_t, m_hat[i], P_fib_hat) - neu_t))

            ha = a_t @ R_q_opt.T
            err_hq += float(np.sum((ha - b_t) ** 2))
            neut_drift_hq += float(np.linalg.norm((neu_t @ R_q_opt.T) - neu_t))

            hca = m_glob + (a_t - m_glob) @ R_q_cent.T
            err_hqc += float(np.sum((hca - b_t) ** 2))

    norm_err_aff = err_aff / max(base_sq, 1e-12)
    norm_err_hq = err_hq / max(base_sq, 1e-12)
    norm_err_hqc = err_hqc / max(base_sq, 1e-12)
    bessel_floor = 1.0 - (1.0 / float(k_ax))

    part_b = {
        "k_axes": int(k_ax),
        "bessel_theoretical_floor": round(bessel_floor, 6),
        "affine_midpoint_norm_swap_err": round(norm_err_aff, 6),
        "origin_householder_norm_swap_err": round(norm_err_hq, 6),
        "centered_rank1_householder_norm_swap_err": round(norm_err_hqc, 6),
        "affine_midpoint_mean_neutral_drift": round(neut_drift_aff / float(n_tot_te), 6),
        "origin_householder_mean_neutral_drift": round(neut_drift_hq / float(n_tot_te), 6),
        "affine_involution_max_err": float(f"{inv_err_max:.3e}"),
        "origin_householder_obeys_bessel_floor": bool(norm_err_hq >= bessel_floor - 1e-6),
    }

    max_orth = max(
        float(res_fb["max_orth_err"]),
        float(res_rig["max_orth_err"]),
        float(res_comm["max_orth_err"]),
        max_orthogonality_error(R_rig_g),
    )
    return {
        "arms": arms_a,
        "best_nondegenerate_control_joint": round(best_ctrl, 6),
        "sweeps_executed": {
            "fiber_bundle": int(res_fb["sweeps_executed"]),
            "rigid_o20": int(res_rig["sweeps_executed"]),
            "base_commuting_opt": int(res_comm["sweeps_executed"]),
            "cap": int(n_sw),
        },
        "part_b_polarity_involution": part_b,
        "invariants": {
            "cc_monotone_legal": bool(cc_mono),
            "max_unit_norm_err": float(f"{max_unit_norm_err:.3e}"),
            "n_test_noun_leaks": int(n_test_noun_leaks),
            "unique_cal_noun_clusters": int(unique_cal_noun_clusters),
            "orth_split_err": float(f"{bundle.orth_split_err:.3e}"),
            "base_spec_norm": round(base_spec_norm, 6),
            "dof_per_op_fb": int(res_fb["dof_per_op"]),
            "dof_per_op_comm": int(res_comm["dof_per_op"]),
            "dof_comm_ge_fb": bool(res_comm["dof_per_op"] >= res_fb["dof_per_op"]),
            "comm_nondegenerate_swap_diff": float(arms_a["base_commuting_opt_so2_190"]["max_swap_state_diff"]),
            "fb_min_det": round(float(res_fb["min_det"]), 12),
            "max_orth_err": float(f"{max_orth:.3e}"),
            "fb_max_commutator_fro": round(float(res_fb["max_commutator"]), 5),
            "comm_max_commutator_fro": float(f"{res_comm['max_commutator']:.3e}"),
        },
    }


# ---------------------------------------------------------------------------
# TG5: ContinuousCurve Thm 5 Clean Strictly-Disjoint Contrastive J+ - alpha J- Z_math
# ---------------------------------------------------------------------------
_TG5_MODELS_CACHE: dict[bool, dict[str, Any]] = {}


def _get_tg5_fitted_models(cfg: D430Config, *, include_fresh_test: bool) -> dict[str, Any]:
    """
    Fit ALL `TG5` relation operators ONCE strictly on `cal_set`:
      - Dev (`include_fresh_test=False`): `cal_set = train`, `te_pool = val + test` (`0` `fresh_test`!).
      - Fresh (`include_fresh_test=True`): `cal_set = train + val + test` (`1,345`), `te_pool = fresh_test` (`1,761`, `0` in `cal_set`!).
    Partition `te_pool` into `K` strictly disjoint entity strata (`K=4` dev, `K=20` fresh -> `0.00%` overlap!).
    """
    key = bool(include_fresh_test)
    if key in _TG5_MODELS_CACHE:
        return _TG5_MODELS_CACHE[key]

    ds = load_wikidata_zmath_split_safe(include_fresh_test=include_fresh_test)
    recs = ds["records"]
    adj = ds["adj"]
    dim = int(cfg.tg5_dim)

    if not include_fresh_test:
        cal_set = {i for i, r in enumerate(recs) if r["v4_split"] == "train"}
        te_pool = sorted(i for i, r in enumerate(recs) if r["v4_split"] in ("val", "test"))
        n_folds = len(DEV_SEEDS)
    else:
        cal_set = {i for i, r in enumerate(recs) if r["v4_split"] != "fresh_test"}
        te_pool = sorted(i for i, r in enumerate(recs) if r["v4_split"] == "fresh_test")
        n_folds = len(FRESH_SEEDS)

    # Strictly disjoint entity folds (0.00% test overlap!)
    rng_f = np.random.default_rng(int(cfg.tg5_fold_partition_seed) + (1 if include_fresh_test else 0))
    perm = rng_f.permutation(len(te_pool)).tolist()
    folds: list[set[int]] = [set() for _ in range(n_folds)]
    for pos_i, idx_p in enumerate(perm):
        folds[pos_i % n_folds].add(te_pool[idx_p])

    # Verify exact 0.00% overlap between all fold pairs and cal_set!
    for f_a in range(n_folds):
        _require(len(folds[f_a] & cal_set) == 0, "TG5 fold leaked into cal_set!")
        for f_b in range(f_a + 1, n_folds):
            _require(len(folds[f_a] & folds[f_b]) == 0, "TG5 folds overlap!")

    cal_idx = sorted(cal_set)
    Z_cal = ds["Z_L3"][cal_idx]
    mean_c = Z_cal.mean(axis=0)
    _, _, Vt = np.linalg.svd(Z_cal - mean_c, full_matrices=False)
    basis = Vt[:dim].T
    X = row_l2_normalize((ds["Z_L3"] - mean_c) @ basis)

    rel_data: dict[str, tuple[np.ndarray, np.ndarray, dict[int, set[int]], list[int]]] = {}
    all_tails: list[np.ndarray] = []
    for p in WIKIDATA_REL_PROPS:
        u_to_pos: dict[int, set[int]] = defaultdict(set)
        t_pool: set[int] = set()
        for u in cal_idx:
            for v in adj[u].get(p, []):
                if v in cal_set:
                    u_to_pos[u].add(v)
                    t_pool.add(v)
        us, vs = [], []
        for u, ps in sorted(u_to_pos.items()):
            for v in sorted(ps):
                us.append(u)
                vs.append(v)
        if len(us) >= 3:
            rel_data[p] = (np.array(us, dtype=np.int64), np.array(vs, dtype=np.int64), u_to_pos, sorted(t_pool))
            all_tails.append(X[vs])

    bundle = compute_spectral_fiber_bundle_split(np.vstack(all_tails), dim_base=cfg.tg5_dim_base)

    T_con: dict[str, np.ndarray] = {}
    T_pos: dict[str, np.ndarray] = {}
    T_base_pos: dict[str, np.ndarray] = {}
    T_base_con: dict[str, np.ndarray] = {}
    R_proc: dict[str, np.ndarray] = {}
    t_transe: dict[str, np.ndarray] = {}
    c_overlaps: list[float] = []
    max_spec = 0.0
    max_orth = 0.0

    for p in WIKIDATA_REL_PROPS:
        if p not in rel_data:
            eye = np.eye(dim, dtype=np.float64)
            T_con[p] = T_pos[p] = T_base_pos[p] = T_base_con[p] = R_proc[p] = eye
            t_transe[p] = np.zeros(dim, dtype=np.float64)
            continue
        us, vs, u_to_pos, t_pool = rel_data[p]
        Ua, Va = X[us], X[vs]
        X_tp = X[t_pool]
        tp_pos = {v: i for i, v in enumerate(t_pool)}
        V_neg = np.zeros_like(Va)
        for idx_e, (u, v_p) in enumerate(zip(us, vs)):
            n_i = [tp_pos[v] for v in t_pool if v not in u_to_pos[int(u)]]
            if not n_i:
                continue
            vn = np.mean(X_tp[n_i], axis=0)
            vn_n = float(np.linalg.norm(vn))
            if vn_n > 1e-12:
                vn = vn / vn_n
                c_overlaps.append(float(np.dot(X[int(v_p)], vn)))
            V_neg[idx_e] = vn

        op_con = fit_contrastive_fiber_bundle_operator(
            Ua, Va, V_neg, bundle,
            alpha=cfg.tg5_alpha_contrastive, lam_base=cfg.tg5_lam_base,
            kappa_max=cfg.tg5_kappa_max, lam_fiber=cfg.tg5_lam_fiber, gamma_fiber=cfg.tg5_gamma_fiber,
        )
        op_pos = fit_contrastive_fiber_bundle_operator(
            Ua, Va, None, bundle,
            alpha=0.0, lam_base=cfg.tg5_lam_base,
            kappa_max=cfg.tg5_kappa_max, lam_fiber=cfg.tg5_lam_fiber, gamma_fiber=cfg.tg5_gamma_fiber,
        )
        Rp = fit_procrustes_pairs(Ua, Va, reg_lam=cfg.tg5_lam_base, special=True)

        T_con[p] = op_con["T_fb"]
        T_base_con[p] = op_con["T_base_only"]
        T_pos[p] = op_pos["T_fb"]
        T_base_pos[p] = op_pos["T_base_only"]
        R_proc[p] = Rp
        t_transe[p] = np.mean(Va - Ua, axis=0)
        max_spec = max(max_spec, float(op_con["base_spectral_norm"]), float(op_pos["base_spectral_norm"]))
        max_orth = max(max_orth, float(op_con["fiber_orth_err"]), float(op_pos["fiber_orth_err"]), max_orthogonality_error(Rp))

    mean_c = float(np.mean(c_overlaps)) if c_overlaps else 0.0
    out = {
        "ds": ds,
        "X": X,
        "cal_set": cal_set,
        "te_pool": set(te_pool),
        "folds": folds,
        "T_con": T_con,
        "T_pos": T_pos,
        "T_base_pos": T_base_pos,
        "T_base_con": T_base_con,
        "R_proc": R_proc,
        "t_transe": t_transe,
        "mean_pos_neg_overlap_c": mean_c,
        "goldilocks_lo_c2": mean_c * mean_c,
        "goldilocks_hi_inv_c2": (1.0 / (mean_c * mean_c)) if mean_c > 1e-6 else 0.0,
        "orth_split_err": float(bundle.orth_split_err),
        "max_base_spec_norm": float(max_spec),
        "max_orth_err": float(max_orth),
    }
    _TG5_MODELS_CACHE[key] = out
    return out


def _eval_tg5_on_entity_set(
    fitted: dict[str, Any],
    te_set: set[int],
    *,
    compute_cluster_bootstraps: bool = False,
) -> dict[str, Any]:
    """Deterministic evaluation of ALL `TG5` comparators on a strictly disjoint entity set `te_set`."""
    ds = fitted["ds"]
    recs = ds["records"]
    adj = ds["adj"]
    X = fitted["X"]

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

    arm_keys = (
        "contrastive_j_minus_alpha",
        "positive_only_alpha0",
        "projected_ridge_base_only",
        "rigid_procrustes",
        "transe",
        "identity",
    )
    per_chain: dict[str, dict[str, Any]] = {}
    chain_auc: dict[str, list[float]] = {k: [] for k in arm_keys}
    chain_sw: dict[str, list[float]] = {k: [] for k in arm_keys}
    chain_weights: list[int] = []
    # Query-level records for exact entity & hub+tail cluster bootstraps:
    # (u, hub, auc_con, auc_pos, auc_id, auc_tr)
    q_boot_recs: list[tuple[int, int, float, float, float, float]] = []

    for chain in TG5_CHAINS:
        q_tgts: dict[int, set[int]] = {}
        q_hub: dict[int, int] = {}
        for u in sorted(te_set):
            tgts = _reach(u, chain)
            if tgts:
                q_tgts[u] = tgts
                h1 = adj[u].get(chain[0], [])
                q_hub[u] = int(min(h1)) if h1 else int(u)
        if len(q_tgts) < 2:
            continue

        last_p = chain[-1]
        cand_ids = sorted({v for i in range(len(recs)) for v in adj[i].get(last_p, [])})
        cid_pos = {c: idx for idx, c in enumerate(cand_ids)}
        qs = sorted(q_tgts.keys())

        def _roll(T_map: dict[str, np.ndarray]) -> np.ndarray:
            H = X[qs].copy()
            for p in chain:
                H = row_l2_normalize(H @ T_map[p])
            return H @ X[cand_ids].T

        tc = np.zeros(X.shape[1], dtype=np.float64)
        for p in chain:
            tc = tc + fitted["t_transe"][p]

        S_map = {
            "contrastive_j_minus_alpha": _roll(fitted["T_con"]),
            "positive_only_alpha0": _roll(fitted["T_pos"]),
            "projected_ridge_base_only": _roll(fitted["T_base_pos"]),
            "rigid_procrustes": _roll(fitted["R_proc"]),
            "transe": row_l2_normalize(X[qs] + tc[None, :]) @ X[cand_ids].T,
            "identity": X[qs] @ X[cand_ids].T,
        }

        # 1. Exact deterministic per-query AUC (pairwise rank accuracy vs all non-target cand_ids!)
        q_aucs_map: dict[str, list[float]] = {k: [] for k in arm_keys}
        valid_qs: list[int] = []
        for qi, u in enumerate(qs):
            pi = [cid_pos[c] for c in q_tgts[u] if c in cid_pos]
            ni = [j for j in range(len(cand_ids)) if cand_ids[j] not in q_tgts[u]]
            if not pi or not ni:
                continue
            valid_qs.append(u)
            for k in arm_keys:
                sp_v = S_map[k][qi, pi][:, None]
                sn_v = S_map[k][qi, ni][None, :]
                q_aucs_map[k].append(float(np.mean((sp_v > sn_v) + 0.5 * (np.abs(sp_v - sn_v) <= 1e-12))))
            if compute_cluster_bootstraps:
                q_boot_recs.append((
                    u, q_hub[u],
                    q_aucs_map["contrastive_j_minus_alpha"][-1],
                    q_aucs_map["positive_only_alpha0"][-1],
                    q_aucs_map["identity"][-1],
                    q_aucs_map["transe"][-1],
                ))

        # 2. Exact deterministic all-pairs within-set swap accuracy (ZERO resampling with replacement!)
        sw_map: dict[str, float] = {}
        pair_list: list[tuple[int, int, list[int], list[int]]] = []
        for q1 in range(len(qs)):
            t1 = q_tgts[qs[q1]]
            for q2 in range(q1 + 1, len(qs)):
                t2 = q_tgts[qs[q2]]
                d1 = [cid_pos[c] for c in t1 if c not in t2 and c in cid_pos]
                d2 = [cid_pos[c] for c in t2 if c not in t1 and c in cid_pos]
                if d1 and d2:
                    pair_list.append((q1, q2, d1, d2))
        for k in arm_keys:
            if not pair_list:
                sw_map[k] = 0.5
            else:
                S = S_map[k]
                acc_s = 0.0
                for q1, q2, d1, d2 in pair_list:
                    m = (float(np.mean(S[q1, d1])) + float(np.mean(S[q2, d2]))) - (
                        float(np.mean(S[q1, d2])) + float(np.mean(S[q2, d1]))
                    )
                    acc_s += 1.0 if m > 1e-12 else (0.5 if abs(m) <= 1e-12 else 0.0)
                sw_map[k] = acc_s / float(len(pair_list))

        cname = "->".join(chain)
        row_c: dict[str, Any] = {"n_queries": int(len(valid_qs)), "n_distinct_swap_pairs": int(len(pair_list))}
        for k in arm_keys:
            ca = float(np.mean(q_aucs_map[k])) if q_aucs_map[k] else 0.5
            row_c[f"{k}_auc"] = round(ca, 6)
            row_c[f"{k}_swap_acc"] = round(sw_map[k], 6)
            chain_auc[k].append(ca)
            chain_sw[k].append(sw_map[k])
        per_chain[cname] = row_c
        chain_weights.append(int(len(valid_qs)))

    w_arr = np.asarray(chain_weights, dtype=np.float64)
    w_norm = w_arr / max(float(w_arr.sum()), 1.0)
    out: dict[str, Any] = {
        "n_entities_eval": int(len(te_set)),
        "n_chains_evaluated": int(len(per_chain)),
        "total_chain_queries": int(np.sum(chain_weights)),
        "chain_unweighted_auc": {k: round(float(np.mean(chain_auc[k])), 6) for k in arm_keys},
        "query_weighted_auc": {k: round(float(np.dot(w_norm, chain_auc[k])), 6) for k in arm_keys},
        "chain_unweighted_swap_acc": {k: round(float(np.mean(chain_sw[k])), 6) for k in arm_keys},
        "query_weighted_swap_acc": {k: round(float(np.dot(w_norm, chain_sw[k])), 6) for k in arm_keys},
        "per_chain": per_chain,
    }

    if compute_cluster_bootstraps and q_boot_recs:
        def _cboot(clusters: list[int], diffs: np.ndarray, seed_b: int) -> list[float]:
            uniq = sorted(set(clusters))
            pos = {e: i for i, e in enumerate(uniq)}
            idx = np.array([pos[e] for e in clusters], dtype=np.int64)
            brng = np.random.default_rng(seed_b)
            vals = []
            for _ in range(1000):
                cnt = np.bincount(brng.integers(0, len(uniq), size=len(uniq)), minlength=len(uniq)).astype(np.float64)
                wt = cnt[idx]
                ws = float(wt.sum())
                if ws > 0.0:
                    vals.append(float(np.dot(wt, diffs) / ws))
            return [round(float(np.percentile(vals, 2.5)), 6), round(float(np.percentile(vals, 97.5)), 6)]

        ents = [r[0] for r in q_boot_recs]
        hubs = [r[1] for r in q_boot_recs]
        d_pos = np.array([r[2] - r[3] for r in q_boot_recs], dtype=np.float64)
        d_id = np.array([r[2] - r[4] for r in q_boot_recs], dtype=np.float64)
        d_tr = np.array([r[2] - r[5] for r in q_boot_recs], dtype=np.float64)
        out["cluster_bootstraps_auc"] = {
            "n_queries_pooled": int(len(q_boot_recs)),
            "n_unique_entities": int(len(set(ents))),
            "n_unique_hubs": int(len(set(hubs))),
            "entity_ci95_con_minus_pos": _cboot(ents, d_pos, 43051),
            "hub_ci95_con_minus_pos": _cboot(hubs, d_pos, 43052),
            "entity_ci95_con_minus_identity": _cboot(ents, d_id, 43053),
            "entity_ci95_con_minus_transe": _cboot(ents, d_tr, 43054),
        }
    return out


def eval_tg5_disjoint_fold(seed: int, cfg: D430Config) -> dict[str, Any]:
    """Evaluate `TG5` on strictly disjoint entity fold `k` (`0.00%` test overlap across all 20 folds!)."""
    is_fresh = _validate_seed(seed)
    fitted = _get_tg5_fitted_models(cfg, include_fresh_test=is_fresh)
    fold_idx = FRESH_SEEDS.index(seed) if is_fresh else DEV_SEEDS.index(seed)
    te_fold = fitted["folds"][fold_idx]
    res = _eval_tg5_on_entity_set(fitted, te_fold, compute_cluster_bootstraps=False)
    res["fold_idx"] = int(fold_idx)
    res["split_mode"] = "fresh_test_20_disjoint_folds" if is_fresh else "dev_val_test_4_disjoint_folds_zero_fresh_test"
    res["fold_entity_ids"] = sorted(te_fold)
    res["goldilocks_diagnostics"] = {
        "mean_pos_neg_overlap_c": round(float(fitted["mean_pos_neg_overlap_c"]), 5),
        "goldilocks_lo_c2": round(float(fitted["goldilocks_lo_c2"]), 5),
        "goldilocks_hi_inv_c2": round(float(fitted["goldilocks_hi_inv_c2"]), 5),
        "alpha_locked": float(cfg.tg5_alpha_contrastive),
    }
    res["invariants"] = {
        "orth_split_err": float(f"{fitted['orth_split_err']:.3e}"),
        "max_base_spec_norm": round(float(fitted["max_base_spec_norm"]), 6),
        "max_orth_err": float(f"{fitted['max_orth_err']:.3e}"),
        "fresh_test_included": bool(is_fresh),
    }
    return res


def eval_tg5_canonical_full(cfg: D430Config) -> dict[str, Any]:
    """Full canonical `train+val+test -> fresh_test (n = 1,761)` report with entity & hub cluster bootstraps."""
    fitted = _get_tg5_fitted_models(cfg, include_fresh_test=True)
    res = _eval_tg5_on_entity_set(fitted, fitted["te_pool"], compute_cluster_bootstraps=True)
    res["n_cal_entities"] = int(len(fitted["cal_set"]))
    res["goldilocks_diagnostics"] = {
        "mean_pos_neg_overlap_c": round(float(fitted["mean_pos_neg_overlap_c"]), 5),
        "goldilocks_lo_c2": round(float(fitted["goldilocks_lo_c2"]), 5),
        "goldilocks_hi_inv_c2": round(float(fitted["goldilocks_hi_inv_c2"]), 5),
        "alpha_locked": float(cfg.tg5_alpha_contrastive),
    }
    return res


# ---------------------------------------------------------------------------
# Unified Single-Seed Evaluator (All 6 Rungs + Shared Full-Vocab 38,430 Bath)
# ---------------------------------------------------------------------------
def evaluate_single_seed(
    seed: int,
    cfg: D430Config,
    *,
    run_unit_checks: bool = False,
) -> dict[str, Any]:
    _validate_seed(seed)
    t0 = time.perf_counter()
    tr_st = _get_wt2_train_cache(cfg)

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

    tg1 = eval_tg1_sym_mahal_oov(seed, cfg, bath, tr_st)
    tg2, tg6 = eval_tg2_and_tg6_fullvocab_lm(seed, cfg, bath, tr_st)
    tg3 = eval_tg3_dual_fiber_multislot(seed, cfg, bath, tr_st)
    tg4 = eval_tg4_unitnorm_base_fiber_and_polarity(seed, cfg)
    tg5 = eval_tg5_disjoint_fold(seed, cfg)

    # 6 Primary Preregistered Contrasts (m = 6 Holm-Bonferroni, exact 2^20 DP Wilcoxon!)
    best_tg3_ctrl = tg3["best_val_locked_nonfolding_ctrl"]
    contrasts = {
        "TG1_SymMahalW_vs_NaiveSpawn_Full38494_MRR": round(
            float(tg1["arms"]["sym_mahal_w"]["full38494"]["mrr"])
            - float(tg1["arms"]["naive_spawn_unwhitened"]["full38494"]["mrr"]), 6
        ),
        "TG2_CurvatureSNR_Rws_vs_ValTunedFlatRw_Standalone": round(
            float(tg2["arms"]["cont_val_tuned_flat_rw"]["nll"])
            - float(tg2["arms"]["cont_curvature_snr_rws"]["nll"]), 6
        ),
        "TG3_TypedDualFiberMultiSlot_vs_BestValNonFoldingCtrl": round(
            float(tg3["arms"][best_tg3_ctrl]["nll"])
            - float(tg3["arms"]["typed_dualfiber_multislot"]["nll"]), 6
        ),
        "TG4_UnitNormBaseFiber_vs_BestNonDegenerateCtrl": round(
            float(tg4["arms"]["fiber_bundle_base_x_so20"]["joint_4role_minpair_exact"])
            - float(tg4["best_nondegenerate_control_joint"]), 6
        ),
        "TG5_Contrastive_J_minus_alpha_vs_PositiveOnly_Disjoint": round(
            float(tg5["query_weighted_auc"]["contrastive_j_minus_alpha"])
            - float(tg5["query_weighted_auc"]["positive_only_alpha0"]), 6
        ),
        "TG6_Hybrid_MKN3_Cache_GeomContext_vs_MKN3_UnigramCache": round(
            float(tg6["arms"]["mkn3_unigram_cache"]["all"]["nll"])
            - float(tg6["arms"]["hybrid_mkn3_cache_geom_context"]["all"]["nll"]), 6
        ),
    }

    # 12 Strictly Distinct Non-Duplicate Mechanistic Secondary Contrasts (BH FDR q = 0.05)
    secondary_contrasts = {
        "S1_TG1_SymMahalW_vs_AsymWhitenGinv_Full38494_MRR": round(
            float(tg1["arms"]["sym_mahal_w"]["full38494"]["mrr"])
            - float(tg1["arms"]["asym_whiten_ginv_d429"]["full38494"]["mrr"]), 6
        ),
        "S2_TG1_SymMahalW_vs_NaiveSpawn_HighHub_MRR": round(
            float(tg1["arms"]["sym_mahal_w"]["full38494"]["high_hub_mrr"])
            - float(tg1["arms"]["naive_spawn_unwhitened"]["full38494"]["high_hub_mrr"]), 6
        ),
        "S3_TG2_CurvatureSNR_vs_RandSecSNR_Standalone": round(
            float(tg2["arms"]["cont_rand_sec_snr"]["nll"])
            - float(tg2["arms"]["cont_curvature_snr_rws"]["nll"]), 6
        ),
        "S4_TG2_CurvatureSNR_vs_ValTunedFlatRw_InMKN3": round(
            float(tg2["arms"]["mkn3_val_tuned_flat_rw"]["nll"])
            - float(tg2["arms"]["mkn3_curvature_snr_rws"]["nll"]), 6
        ),
        "S5_TG3_TypedDualFiberMultiSlot_vs_SalEmaW": round(
            float(tg3["arms"]["sal_ema_w"]["nll"])
            - float(tg3["arms"]["typed_dualfiber_multislot"]["nll"]), 6
        ),
        "S6_TG3_TypedDualFiberMultiSlot_vs_NoRSuper": round(
            float(tg3["arms"]["typed_dualfiber_no_rsuper"]["nll"])
            - float(tg3["arms"]["typed_dualfiber_multislot"]["nll"]), 6
        ),
        "S7_TG4_AffineMidpointInvolution_vs_OriginHouseholder": round(
            float(tg4["part_b_polarity_involution"]["origin_householder_norm_swap_err"])
            - float(tg4["part_b_polarity_involution"]["affine_midpoint_norm_swap_err"]), 6
        ),
        "S8_TG5_Contrastive_vs_Identity_DisjointAUC": round(
            float(tg5["query_weighted_auc"]["contrastive_j_minus_alpha"])
            - float(tg5["query_weighted_auc"]["identity"]), 6
        ),
        "S9_TG5_Contrastive_vs_TransE_DisjointAUC": round(
            float(tg5["query_weighted_auc"]["contrastive_j_minus_alpha"])
            - float(tg5["query_weighted_auc"]["transe"]), 6
        ),
        "S10_TG5_Contrastive_vs_PositiveOnly_DisjointSwapAcc": round(
            float(tg5["query_weighted_swap_acc"]["contrastive_j_minus_alpha"])
            - float(tg5["query_weighted_swap_acc"]["positive_only_alpha0"]), 6
        ),
        "S11_TG6_HybridMKN3CacheGeom_vs_MKN3Cache_NovelC0_NLL": round(
            float(tg6["arms"]["mkn3_unigram_cache"]["novel_c_eq_0"]["nll"])
            - float(tg6["arms"]["hybrid_mkn3_cache_geom_context"]["novel_c_eq_0"]["nll"]), 6
        ),
        "S12_TG6_HybridMKN4CacheGeom_vs_MKN4Cache_All_NLL": round(
            float(tg6["arms"]["mkn4_unigram_cache"]["all"]["nll"])
            - float(tg6["arms"]["hybrid_mkn4_cache_geom_context"]["all"]["nll"]), 6
        ),
    }

    max_orth_all = max(
        float(tg2["invariants"]["max_orth_err"]),
        float(tg3["invariants"]["q_align_max_orth_err"]),
        float(tg3["invariants"]["r_cls_max_orth_err"]),
        float(tg3["invariants"]["r_super_max_orth_err"]),
        float(tg4["invariants"]["max_orth_err"]),
        float(tg5["invariants"]["max_orth_err"]),
    )
    invariants = {
        "vocab_size_total": int(tr_st["vocab_size_total"]),
        "all_coherence_capital_monotone": bool(tg6["invariants"]["cc_monotone_legal"] and tg4["invariants"]["cc_monotone_legal"]),
        "max_prob_norm_err": float(f"{max(float(tg2['invariants']['max_prob_norm_err']), float(tg6['invariants']['max_prob_norm_err'])):.3e}"),
        "max_orth_err_all": float(f"{max_orth_all:.3e}"),
        "tg1_anchor_drift_exact": float(tg1["invariants"]["anchor_drift_exact"]),
        "tg1_inter_query_drift_exact": float(tg1["invariants"]["inter_query_drift_exact"]),
        "tg1_mdl_telescoping_err": float(tg1["invariants"]["mdl_telescoping_err"]),
        "tg1_w_inv_sqrt_identity_err": float(tg1["invariants"]["w_inv_sqrt_identity_err"]),
        "tg3_max_outer_slot_drift_in_span": float(tg3["invariants"]["max_outer_slot_drift_in_span"]),
        "tg3_r_super_min_det": float(tg3["invariants"]["r_super_min_det"]),
        "tg4_max_unit_norm_err": float(tg4["invariants"]["max_unit_norm_err"]),
        "tg4_n_test_noun_leaks": int(tg4["invariants"]["n_test_noun_leaks"]),
        "tg4_comm_nondegenerate_swap_diff": float(tg4["invariants"]["comm_nondegenerate_swap_diff"]),
        "tg4_comm_max_commutator_fro": float(tg4["invariants"]["comm_max_commutator_fro"]),
        "tg4_fb_max_commutator_fro": float(tg4["invariants"]["fb_max_commutator_fro"]),
        "tg4_base_spec_norm": float(tg4["invariants"]["base_spec_norm"]),
        "tg4b_affine_involution_max_err": float(tg4["part_b_polarity_involution"]["affine_involution_max_err"]),
        "tg5_orth_split_err": float(tg5["invariants"]["orth_split_err"]),
        "tg5_max_base_spec_norm": float(tg5["invariants"]["max_base_spec_norm"]),
    }

    runtime_metrics = {
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "cc_atlas_build_s": round(cc_build_s, 3),
        "tg1_sym_mahal_median_insert_ms": float(tg1["runtime_metrics"]["sym_mahal_median_insert_ms"]),
        "tg1_context_harvest_ms": float(tg1["runtime_metrics"]["context_harvest_ms"]),
        "tg1_end_to_end_ms": float(tg1["runtime_metrics"]["end_to_end_harvest_plus_insert_ms"]),
        "tg1_direct_scc_amortized_ms": float(tg1["runtime_metrics"]["direct_scc_amortized_ms_per_tok"]),
    }

    return {
        "seed": int(seed),
        "runtime_metrics": runtime_metrics,
        "invariants": invariants,
        "pillar_invariants": verify_all_organ4d_invariants() if run_unit_checks else None,
        "TG1": tg1,
        "TG2": tg2,
        "TG3": tg3,
        "TG4": tg4,
        "TG5": tg5,
        "TG6": tg6,
        "contrasts": contrasts,
        "secondary_contrasts": secondary_contrasts,
    }


# ---------------------------------------------------------------------------
# Exact Nonparametric Inference & Multiplicity Control (Holm m = 6, BH q = 0.05)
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


def summarize_paired_diffs(diffs_list: list[float], expected_direction: str = "positive") -> dict[str, Any]:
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

    return {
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
