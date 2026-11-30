"""
Organ 4 Compositional Engine Benchmark Suite & Exact Inference (`d425_tasks.py`).

Implements all 6 preregistered confirmatory rungs (`OG1-OG6`, `m = 6` Holm-Bonferroni
`alpha = 0.05`, exact `2^20` DP Wilcoxon signed-rank test + secondary BH-FDR `q = 0.05`
+ Nadeau-Bengio `p_NB` & canonical fixed-split audit for `OG6`), strictly disjoint
`DEV_SEEDS = [42501, 42502, 42503, 42504]` and `FRESH_SEEDS = [42511..42530]`,
zero AI/ML, zero backpropagation, zero `pickle`, and zero bare `assert`s:

  - `OG1` (`OG1_NonAbelian_Procrustes_vs_Abelian_U1`): Held-out SRC vs ORC minimal-pair
    role binding (identical bag of words, zero-shot relative-clause generalization for
    entities seen only in depth-0 active sentences), contrasting Non-Abelian `O(D)`
    Gauss-Seidel Procrustes against a matched-dimension **optimal-basis** Abelian
    maximal torus `SO(2)^{D/2}` (`||R_a R_b - R_b R_a||_F < 1e-12`), plus `BagOfWords`
    and `ShuffledOrder` nulls.
  - `OG2` (`OG2_Depth23_NPD_Folded_vs_Unfolded_Flat_Gauge`): Zero-shot depth-2 & depth-3
    center-embedding generalization (12-24 tokens, variable-length distractor prefixes)
    after fitting strictly on depth-0/1 sentences ONLY. Unsupervised coherence-gated
    recursive `NPD` folding (`NestedDepth.lean`, zero token strings, zero parse trees)
    vs matched `Unfolded_Flat_Gauge` + `FirstNoun` and `NearestNoun` positional baselines.
  - `OG3` (`OG3_Bidirectional_EnergyRelax_vs_Greedy_ForwardOnly`): Coupled 2-slot
    compositional cloze on an `8 x 8` relational lattice (`64` entities, strictly held-out
    unseen entity pairs). Joint Mother Spine reciprocal energy relaxation on `(S^{D-1})^2`
    (`0` Lyapunov violations) vs `Greedy_ForwardOnly_NoRelax` (+ `Greedy_BackwardOnly`,
    `Independent_Uncoupled`).
  - `OG4` (`OG4_OnlineFrozenBath_Procrustes_vs_Static_NoInsert`): Zero-retrain `< 1 ms`
    frozen-bath online insertion of `24` brand-new unseen entities (`0.0` anchor drift,
    `0.0` prior forgetting, `< 1e-11` Sherman-Morrison MDL telescoping error) followed
    immediately by unseen 2-hop & relative-clause compositional queries vs `Static_NoOnlineInsert`
    (+ `Full_Atlas_Rebuild_Reference` wall-clock speedup check).
  - `OG5` (`OG5_WikiText2_GaugeNPD_vs_StaticAtlas`): Real natural-language held-out
    next-token cross-entropy / perplexity & Top-1/Top-5/MRR on frozen `wikitext-2-raw-v1`
    (`train`-only Coherence Capital Atlas `d=64`, `val`-calibrated temperature, evaluated
    on 20 strictly article-disjoint chunks of `test` for fresh seeds!). Contrasts
    `Intact_Gauge_NPD_Relax_LM` against the stronger `Static_Immediate_Atlas` (+
    `Static_EMA_Atlas`, `Unigram_Prior`, and honest `Classical_KN_Bigram` / `Classical_KN_Trigram`).
  - `OG6` (`OG6_Wikidata_Zmath_Procrustes_vs_TransE`): Real read-only Wikidata `Z_math`
    (`Z_L3_fc_lohe_g10`) 2-hop & 3-hop compositional relation chains on strictly held-out
    entities. Contrasts `Intact_Procrustes_Gauge_Zmath` vs `Additive_Translation_TransE_Baseline`
    (+ `Z_NULL_Haar` and `Constant_TargetPrior`) on Zero-Prior-Cheat Inductive 2-Entity
    Swap Accuracy + Non-Commutative Order-Disambiguation (`P150->P47` vs `P47->P150`),
    plus Nadeau-Bengio `p_NB` and single canonical `train+val+test -> fresh_test` split!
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

from d425_data import (  # noqa: E402
    WIKIDATA_REL_PROPS,
    load_wikidata_zmath_dataset,
    load_wikitext2_dataset,
)
from d425_engine import (  # noqa: E402
    FrozenBathOnlineManifold,
    TAU_STAR_NPD,
    UnsupervisedNPDFolder,
    _require,
    fit_gauss_seidel_gauge_transport,
    fit_procrustes_orthogonal,
    fit_procrustes_pairs,
    max_orthogonality_error,
    max_pairwise_commutator,
    real_schur_torus_basis,
    relax_coupled_twoslot_energy,
    relax_single_sphere_energy_batch,
    row_l2_normalize,
    solve_coherence_capital_directed,
    solve_coherence_capital_sym,
    transport_sequence_state,
    verify_all_organ4_invariants,
    verify_coupled_energy_gradcheck,
)

DEV_SEEDS: list[int] = [42501, 42502, 42503, 42504]
FRESH_SEEDS: list[int] = list(range(42511, 42531))

PRIMARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("OG1_NonAbelian_Procrustes_vs_Abelian_U1", "OG1", "positive"),
    ("OG2_Depth23_NPD_Folded_vs_Unfolded_Flat_Gauge", "OG2", "positive"),
    ("OG3_Bidirectional_EnergyRelax_vs_Greedy_ForwardOnly", "OG3", "positive"),
    ("OG4_OnlineFrozenBath_Procrustes_vs_Static_NoInsert", "OG4", "positive"),
    ("OG5_WikiText2_GaugeNPD_vs_StaticAtlas", "OG5", "positive"),
    ("OG6_Wikidata_Zmath_Procrustes_vs_TransE", "OG6", "positive"),
)


@dataclass(frozen=True)
class D425Config:
    """Locked pure-physics hyperparameters for Organ 4 study `d425`."""

    # OG1: Non-Abelian Role Binding
    og1_n_nouns: int = 32
    og1_n_cal_rc_nouns: int = 20
    og1_n_verbs: int = 8
    og1_d_e: int = 8
    og1_n_cal_sents: int = 480
    og1_n_test_pairs: int = 120
    og1_gs_sweeps: int = 24

    # OG2: Depth-2 & Depth-3 Zero-Shot Center Embedding via Unsupervised NPD
    og2_n_nouns: int = 32
    og2_n_cal_rc_nouns: int = 20
    og2_n_verbs: int = 8
    og2_d_e: int = 8
    og2_n_cal_d0: int = 260
    og2_n_cal_d1: int = 280
    og2_n_test_d2: int = 100
    og2_n_test_d3: int = 100
    og2_gs_sweeps: int = 22

    # OG3: Coupled 2-Slot Bidirectional Energy Relaxation
    og3_grid_side: int = 8
    og3_n_rels: int = 4
    og3_dim: int = 16
    og3_k_left: float = 1.0
    og3_k_right: float = 1.0
    og3_k_mid: float = 1.25
    og3_gamma_nem: float = 0.12
    og3_max_steps: int = 80

    # OG4: Zero-Retrain < 1 ms Online Frozen-Bath Insertion
    og4_n_clusters: int = 8
    og4_base_per_cluster: int = 8
    og4_novel_per_cluster: int = 3
    og4_dim: int = 24
    og4_eps0: float = 0.25
    og4_relax_steps: int = 16

    # OG5: Real WikiText-2 Natural Language Modeling
    og5_vocab_size: int = 2000
    og5_dim_fiber: int = 64
    og5_cc_steps: int = 40
    og5_k_ops: int = 256
    og5_reg_lam: float = 8.0
    og5_beta_static: float = 6.0
    og5_beta_gauge: float = 8.0
    og5_alpha_imm: float = 0.56
    og5_alpha_gauge: float = 0.32
    og5_alpha_npd: float = 0.12
    og5_gamma_nem: float = 1.5
    og5_relax_steps: int = 6
    og5_kn_discount: float = 0.75

    # OG6: Real Wikidata Z_math Multi-Hop Bridge
    og6_dim: int = 64
    og6_reg_lam: float = 2.0
    og6_n_swap_pairs: int = 400


# ---------------------------------------------------------------------------
# Unsupervised Organ 1 Syntactic Clustering Helper (Zero POS Labels!)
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


def _unsupervised_spherical_clusters(
    U: np.ndarray,
    W: np.ndarray,
    n_clusters: int,
    seed: int = 0,
) -> np.ndarray:
    """
    Pure spherical Lloyd clustering on `[U_out || W_in]` (zero labels, zero NN!)
    using deterministic farthest-point initialization on S^{2d-1}.
    """
    X = row_l2_normalize(np.hstack([U, W]))
    V = X.shape[0]
    _require(n_clusters <= V, "More clusters than vocabulary tokens")
    # Deterministic farthest-point seeding starting from token with max variance
    norms = np.linalg.norm(X, axis=1)
    first = int(np.argmax(norms))
    centers = [X[first].copy()]
    for _ in range(1, n_clusters):
        C_mat = np.vstack(centers)
        max_sim = np.max(X @ C_mat.T, axis=1)
        nxt = int(np.argmin(max_sim))
        centers.append(X[nxt].copy())
    C_mat = np.vstack(centers)
    assign = np.zeros(V, dtype=np.int64)
    for _ in range(25):
        assign = np.argmax(X @ C_mat.T, axis=1)
        changed = False
        for c in range(n_clusters):
            m = assign == c
            if np.any(m):
                nc = row_l2_normalize(np.mean(X[m], axis=0))
                if float(np.linalg.norm(nc - C_mat[c])) > 1e-10:
                    changed = True
                C_mat[c] = nc
        if not changed:
            break
    return assign


# ---------------------------------------------------------------------------
# OG1: Non-Commutative Role Binding & SRC/ORC Disambiguation (Zero Backprop)
# ---------------------------------------------------------------------------
def eval_og1_nonabelian_role_binding(seed: int, cfg: D425Config) -> dict[str, Any]:
    rng = np.random.default_rng(int(seed) * 1000 + 101)
    N_n = cfg.og1_n_nouns
    N_v = cfg.og1_n_verbs
    d_e = cfg.og1_d_e
    D = 4 * d_e  # 32D
    THE = N_n + N_v
    THAT = THE + 1
    V_tot = THAT + 1

    # Random Haar-rotated semantic role frame Q in O(D) (non-axis-aligned!)
    Q_role = fit_procrustes_orthogonal(rng.standard_normal((D, D)))
    Q_in = fit_procrustes_orthogonal(rng.standard_normal((D, D)))
    P_slot = [Q_role[k * d_e : (k + 1) * d_e, :] for k in range(4)]
    P_in = Q_in[:d_e, :]

    E_base = row_l2_normalize(rng.standard_normal((N_n, d_e)))
    Z_tok = np.zeros((V_tot, D), dtype=np.float64)
    Z_tok[:N_n] = E_base @ P_in

    def _make_sent(kind: int, x: int, y: int, z: int, v1: int, v2: int) -> tuple[list[int], np.ndarray, tuple[int, int, int, int]]:
        v1_id = N_n + v1
        v2_id = N_n + v2
        if kind == 0:  # Depth-0 Active: the X V2 the Z
            toks = [THE, x, v2_id, THE, z]
            y_vec = (E_base[x] @ P_slot[0] + E_base[z] @ P_slot[1]) / math.sqrt(2.0)
            roles = (x, z, -1, -1)
        elif kind == 1:  # SRC: the X that V1 the Y V2 the Z -> MainAgent=X, MainPat=Z, EmbAgent=X, EmbPat=Y
            toks = [THE, x, THAT, v1_id, THE, y, v2_id, THE, z]
            y_vec = (
                E_base[x] @ P_slot[0]
                + E_base[z] @ P_slot[1]
                + E_base[x] @ P_slot[2]
                + E_base[y] @ P_slot[3]
            ) / 2.0
            roles = (x, z, x, y)
        else:  # ORC: the X that the Y V1 V2 the Z -> MainAgent=X, MainPat=Z, EmbAgent=Y, EmbPat=X
            toks = [THE, x, THAT, THE, y, v1_id, v2_id, THE, z]
            y_vec = (
                E_base[x] @ P_slot[0]
                + E_base[z] @ P_slot[1]
                + E_base[y] @ P_slot[2]
                + E_base[x] @ P_slot[3]
            ) / 2.0
            roles = (x, z, y, x)
        return toks, y_vec, roles

    # Calibration sentences:
    #   - Depth-0 Active uses ALL 32 nouns (so every word enters Organ 1 unsupervised atlas!)
    #   - Depth-1 SRC & ORC use STRICTLY nouns 0..(N_cal_rc - 1) ONLY!
    #   - Held-out nouns N_cal_rc..N_n-1 NEVER appear in ANY relative clause during calibration!
    cal_raw: list[tuple[list[int], np.ndarray, tuple[int, int, int, int]]] = []
    n_d0 = cfg.og1_n_cal_sents // 3
    n_rc = cfg.og1_n_cal_sents - n_d0
    for idx in range(n_d0):
        # Ensure every noun appears in depth-0
        x = idx % N_n
        z = int(rng.integers(0, N_n - 1))
        if z >= x:
            z += 1
        v2 = int(rng.integers(0, N_v))
        cal_raw.append(_make_sent(0, x, 0, z, 0, v2))
    for idx in range(n_rc):
        kind = 1 if (idx % 2 == 0) else 2
        x, y, z = rng.choice(cfg.og1_n_cal_rc_nouns, size=3, replace=False)
        v1, v2 = rng.choice(N_v, size=2, replace=False)
        cal_raw.append(_make_sent(kind, int(x), int(y), int(z), int(v1), int(v2)))

    # Organ 1: Pure-physics Coherence Capital Atlas + 100% unsupervised syntactic clustering (4 clusters)
    M_dir = _build_directed_sppmi_from_seqs([s[0] for s in cal_raw], V_tot, shift=1.0)
    cc_bath = solve_coherence_capital_directed(M_dir, dim_fiber=12, p=0.5, steps=35, seed=int(seed) * 10 + 1)
    op_assign = _unsupervised_spherical_clusters(cc_bath.U_out, cc_bath.W_in, n_clusters=4, seed=int(seed))
    n_ops = 4

    cal_data = [(toks, [int(op_assign[t]) for t in toks], y_vec) for toks, y_vec, _ in cal_raw]

    # Construct optimal Real-Schur Abelian maximal torus basis Q_ab strictly from calibration Depth-0
    # active sentences (3-cycle P_in -> P_slot[1] -> P_slot[0] -> P_in) so the Abelian control
    # achieves strong Depth-0 performance and is NOT handicapped by basis misalignment!
    cal_d0_only = cal_raw[:n_d0]
    U_d0_x = np.array([Z_tok[t[1]] for t, _, _ in cal_d0_only], dtype=np.float64)
    U_d0_z = np.array([Z_tok[t[4]] for t, _, _ in cal_d0_only], dtype=np.float64)
    Y_d0 = np.array([y for _, y, _ in cal_d0_only], dtype=np.float64)
    R_d0_z = fit_procrustes_pairs(U_d0_z, Y_d0, reg_lam=1e-4)
    R_d0_x = fit_procrustes_pairs(U_d0_x, Y_d0, reg_lam=1e-4)
    V_p1 = U_d0_z @ R_d0_z
    V_p0 = U_d0_x @ R_d0_x
    R_cyc = fit_procrustes_orthogonal(U_d0_z.T @ V_p1 + V_p1.T @ V_p0 + V_p0.T @ U_d0_x)
    Q_ab_init = real_schur_torus_basis(R_cyc)

    # Fit Non-Abelian O(D) vs Matched Optimal-Basis Abelian U(1)^{D/2} (zero backprop!)
    res_nonab = fit_gauss_seidel_gauge_transport(
        cal_data, Z_tok, n_ops, abelian=False, n_sweeps=cfg.og1_gs_sweeps, init_seed=int(seed) * 10 + 2
    )
    res_ab = fit_gauss_seidel_gauge_transport(
        cal_data, Z_tok, n_ops, abelian=True, n_sweeps=cfg.og1_gs_sweeps, init_seed=int(seed) * 10 + 2,
        Q_ab_init=Q_ab_init,
    )

    # Strictly held-out test set:
    # (A) SRC/ORC minimal pairs on STRICTLY UNSEEN relative-clause nouns (20..31), exact same bag of words!
    # (B) Depth-0 active sentences on unseen (X, Z) pairs (proving Abelian control is non-degenerate!)
    unseen_nouns = np.arange(cfg.og1_n_cal_rc_nouns, N_n)
    te_rc: list[tuple[list[int], np.ndarray, tuple[int, int, int, int]]] = []
    for _ in range(cfg.og1_n_test_pairs):
        x, y, z = rng.choice(unseen_nouns, size=3, replace=False)
        v1, v2 = rng.choice(N_v, size=2, replace=False)
        te_rc.append(_make_sent(1, int(x), int(y), int(z), int(v1), int(v2)))
        te_rc.append(_make_sent(2, int(x), int(y), int(z), int(v1), int(v2)))

    te_d0: list[tuple[list[int], np.ndarray, tuple[int, int, int, int]]] = []
    for _ in range(120):
        x, z = rng.choice(unseen_nouns, size=2, replace=False)
        v2 = int(rng.integers(0, N_v))
        te_d0.append(_make_sent(0, int(x), 0, int(z), 0, v2))

    # Bag-of-Words analytical linear readout baseline fit strictly on calibration sentences!
    X_bow_cal = np.array([np.sum(Z_tok[toks], axis=0) for toks, _, _ in cal_raw], dtype=np.float64)
    Y_cal = np.array([y_vec for _, y_vec, _ in cal_raw], dtype=np.float64)
    R_bow = fit_procrustes_pairs(X_bow_cal, Y_cal, reg_lam=1e-4, abelian=False)

    def _eval_arm(R_mat: np.ndarray, sents: list[Any], *, shuffle: bool = False, bow: bool = False) -> dict[str, float]:
        sh_rng = np.random.default_rng(int(seed) * 100 + 77)
        c_mp = c_ea = c_ep = c_ma = c_disamb = 0
        n_rc_cnt = 0
        for toks, _, (ma, mp, ea, ep) in sents:
            if bow:
                h = np.sum(Z_tok[toks], axis=0) @ R_mat
            else:
                use_toks = list(toks)
                if shuffle:
                    sh_rng.shuffle(use_toks)
                ops = [int(op_assign[t]) for t in use_toks]
                h = transport_sequence_state(use_toks, ops, Z_tok, R_mat)
            s0 = E_base @ (P_slot[0] @ h)
            s1 = E_base @ (P_slot[1] @ h)
            c_ma += int(np.argmax(s0) == ma)
            c_mp += int(np.argmax(s1) == mp)
            if ea >= 0:
                s2 = E_base @ (P_slot[2] @ h)
                s3 = E_base @ (P_slot[3] @ h)
                c_ea += int(np.argmax(s2) == ea)
                c_ep += int(np.argmax(s3) == ep)
                c_disamb += int(s2[ea] > s2[ep] and s3[ep] > s3[ea])
                n_rc_cnt += 1
        n = max(len(sents), 1)
        if n_rc_cnt > 0:
            emb_acc = (c_ea + c_ep + c_mp) / float(3 * n_rc_cnt)
            return {
                "role3_acc": round(emb_acc, 6),
                "emb_agent_acc": round(c_ea / float(n_rc_cnt), 6),
                "emb_pat_acc": round(c_ep / float(n_rc_cnt), 6),
                "main_pat_acc": round(c_mp / float(n_rc_cnt), 6),
                "main_agent_acc": round(c_ma / float(n_rc_cnt), 6),
                "src_orc_disamb": round(c_disamb / float(n_rc_cnt), 6),
            }
        return {
            "d0_role_acc": round((c_ma + c_mp) / float(2 * n), 6),
            "main_agent_acc": round(c_ma / float(n), 6),
            "main_pat_acc": round(c_mp / float(n), 6),
        }

    intact_rc = _eval_arm(res_nonab["R_ops"], te_rc)
    abelian_rc = _eval_arm(res_ab["R_ops"], te_rc)
    bow_rc = _eval_arm(R_bow, te_rc, bow=True)
    shuf_rc = _eval_arm(res_nonab["R_ops"], te_rc, shuffle=True)

    intact_d0 = _eval_arm(res_nonab["R_ops"], te_d0)
    abelian_d0 = _eval_arm(res_ab["R_ops"], te_d0)

    # Check unsupervised cluster purity (diagnostic only!)
    true_cls = np.array([0] * N_n + [1] * N_v + [2, 3], dtype=np.int64)
    purity = 0
    for c in range(4):
        m = op_assign == c
        if np.any(m):
            purity += int(Counter(true_cls[m].tolist()).most_common(1)[0][1])
    cluster_purity = purity / float(V_tot)

    return {
        "intact": intact_rc,
        "abelian_u1": abelian_rc,
        "bag_of_words": bow_rc,
        "shuffled_order": shuf_rc,
        "intact_depth0": intact_d0,
        "abelian_depth0": abelian_d0,
        "invariants": {
            "cc_monotone_legal": bool(cc_bath.monotone_legal),
            "unsupervised_cluster_purity": round(cluster_purity, 6),
            "nonabelian_orth_err": float(f"{res_nonab['max_orth_err']:.3e}"),
            "abelian_orth_err": float(f"{res_ab['max_orth_err']:.3e}"),
            "nonabelian_commutator_fro": round(float(res_nonab["max_commutator"]), 5),
            "abelian_commutator_fro": float(f"{res_ab['max_commutator']:.3e}"),
            "nonabelian_gs_monotone_viol": int(res_nonab["monotone_violations"]),
            "abelian_gs_monotone_viol": int(res_ab["monotone_violations"]),
        },
    }


# ---------------------------------------------------------------------------
# OG2: Zero-Shot Depth-2 & Depth-3 Center-Embedding Generalization via NPD
# ---------------------------------------------------------------------------
def eval_og2_depth23_npd_folding(seed: int, cfg: D425Config) -> dict[str, Any]:
    rng = np.random.default_rng(int(seed) * 1000 + 202)
    N_n = cfg.og2_n_nouns
    N_v = cfg.og2_n_verbs
    d_e = cfg.og2_d_e
    D = 4 * d_e  # 32D

    # Anonymous integer vocabulary (ZERO strings used anywhere by Organ 1 / Organ 4!)
    # 0..31: Nouns, 32..39: Verbs, 40: DET, 41: REL, 42..44: PREPs, 45: COMMA
    DET = N_n + N_v
    REL = DET + 1
    PREP0 = REL + 1
    N_prep = 3
    COMMA = PREP0 + N_prep
    V_tot = COMMA + 1

    Q_role = fit_procrustes_orthogonal(rng.standard_normal((D, D)))
    Q_in = fit_procrustes_orthogonal(rng.standard_normal((D, D)))
    P_slot = [Q_role[k * d_e : (k + 1) * d_e, :] for k in range(4)]
    P_in = Q_in[:d_e, :]

    E_base = row_l2_normalize(rng.standard_normal((N_n, d_e)))
    Z_tok = np.zeros((V_tot, D), dtype=np.float64)
    Z_tok[:N_n] = E_base @ P_in

    def _prefix(noun_pool: np.ndarray, force_prefix: bool | None = None) -> tuple[list[int], int]:
        use = bool(rng.random() < 0.60) if force_prefix is None else bool(force_prefix)
        if not use:
            return [], -1
        f_noun = int(rng.choice(noun_pool))
        prep = int(PREP0 + rng.integers(0, N_prep))
        return [prep, DET, f_noun, COMMA], f_noun

    def _build_rc(depth: int, noun_pool: np.ndarray, used: set[int]) -> list[int]:
        """Build a nested relative clause of depth >= 1 (mixed SRC and ORC!)."""
        avail = [int(x) for x in noun_pool if int(x) not in used]
        b = int(rng.choice(avail))
        used.add(b)
        v = int(N_n + rng.integers(0, N_v))
        is_orc = bool(rng.random() < 0.50)
        sub = _build_rc(depth - 1, noun_pool, used) if depth > 1 else []
        if is_orc:
            # [REL DET B <sub?> V]
            return [REL, DET, b] + sub + [v]
        # [REL V DET B <sub?>]
        return [REL, v, DET, b] + sub

    def _make_example(depth: int, noun_pool: np.ndarray, force_prefix: bool | None = None) -> dict[str, Any]:
        used: set[int] = set()
        pref, f_noun = _prefix(noun_pool, force_prefix=force_prefix)
        if f_noun >= 0:
            used.add(f_noun)
        avail = [int(x) for x in noun_pool if int(x) not in used]
        a, obj = rng.choice(avail, size=2, replace=False)
        a, obj = int(a), int(obj)
        used.add(a)
        used.add(obj)
        v0 = int(N_n + rng.integers(0, N_v))
        rc = _build_rc(depth, noun_pool, used) if depth >= 1 else []
        toks = pref + [DET, a] + rc + [v0, DET, obj]
        y_vec = (E_base[a] @ P_slot[0] + E_base[obj] @ P_slot[1]) / math.sqrt(2.0)
        return {
            "toks": toks,
            "y_vec": y_vec,
            "main_agent": a,
            "main_pat": obj,
            "main_verb_idx": len(toks) - 3,
            "depth": int(depth),
            "has_prefix": bool(f_noun >= 0),
        }

    # STRICTLY DEPTH-0 AND DEPTH-1 CALIBRATION ONLY! (Zero depth-2/3 seen!)
    all_nouns = np.arange(N_n)
    cal_rc_nouns = np.arange(cfg.og2_n_cal_rc_nouns)
    unseen_rc_nouns = np.arange(cfg.og2_n_cal_rc_nouns, N_n)

    cal_d0 = [_make_example(0, all_nouns) for _ in range(cfg.og2_n_cal_d0)]
    cal_d1 = [_make_example(1, cal_rc_nouns) for _ in range(cfg.og2_n_cal_d1)]
    cal_all = cal_d0 + cal_d1

    # Organ 1 Coherence Capital Atlas on Depth-0 ONLY (base bond coherence) & Depth-0+1 (full atlas)
    M_d0 = _build_directed_sppmi_from_seqs([ex["toks"] for ex in cal_d0], V_tot, shift=1.0)
    M_all = _build_directed_sppmi_from_seqs([ex["toks"] for ex in cal_all], V_tot, shift=1.0)
    bath_d0 = solve_coherence_capital_directed(M_d0, dim_fiber=12, p=0.5, steps=35, seed=int(seed) * 10 + 3)
    bath_all = solve_coherence_capital_directed(M_all, dim_fiber=12, p=0.5, steps=35, seed=int(seed) * 10 + 4)

    # Unsupervised 6-cluster distributional grouping (Noun, Verb, Det, Rel, Prep, Comma)
    op_assign = _unsupervised_spherical_clusters(bath_all.U_out, bath_all.W_in, n_clusters=6, seed=int(seed))
    n_ops = 6

    # Organ 4B: Unsupervised NPD Phrase Folder calibrated STRICTLY on depth-0/1!
    npd_folder = UnsupervisedNPDFolder(
        U_d0=bath_d0.U_out,
        W_d0=bath_d0.W_in,
        U_all=bath_all.U_out,
        W_all=bath_all.W_in,
        tau_bridge=TAU_STAR_NPD,
        tau_cut=TAU_STAR_NPD,
    )
    npd_cal_info = npd_folder.calibrate_from_depth01([ex["toks"] for ex in cal_d1])

    # Fit Non-Abelian O(D) Procrustes operators strictly on depth-0 + depth-1!
    # Note: for fair matched comparison:
    #   - `Intact_NPD_Folded_Gauge` calibrates `R_ops` on NPD-folded depth-0/1 skeletons (which are
    #     depth-0 skeletons, so every clause reduces to the same invariant depth-0 transport!).
    #   - `Unfolded_Flat_Gauge` calibrates `R_ops_flat` on the exact same depth-0/1 sentences
    #     WITHOUT NPD folding (so it gets full opportunity to fit depth-0 AND depth-1 flat!).
    dummy_R = np.broadcast_to(np.eye(D), (n_ops, D, D)).copy()
    cal_folded_data = []
    cal_flat_data = []
    for ex in cal_all:
        toks = ex["toks"]
        ops = [int(op_assign[t]) for t in toks]
        cal_flat_data.append((toks, ops, ex["y_vec"]))
        fold = npd_folder.fold_sequence(toks, ops, dummy_R, max_levels=4)
        cal_folded_data.append((fold["folded_toks"], fold["folded_ops"], ex["y_vec"]))

    fit_folded = fit_gauss_seidel_gauge_transport(
        cal_folded_data, Z_tok, n_ops, abelian=False, n_sweeps=cfg.og2_gs_sweeps, init_seed=int(seed) * 10 + 5
    )
    fit_flat = fit_gauss_seidel_gauge_transport(
        cal_flat_data, Z_tok, n_ops, abelian=False, n_sweeps=cfg.og2_gs_sweeps, init_seed=int(seed) * 10 + 5
    )
    R_folded = fit_folded["R_ops"]
    R_flat = fit_flat["R_ops"]

    # Held-out ZERO-SHOT Depth-2 and Depth-3 test sentences on UNSEEN relative-clause nouns (20..31)!
    te_d2 = [_make_example(2, unseen_rc_nouns) for _ in range(cfg.og2_n_test_d2)]
    te_d3 = [_make_example(3, unseen_rc_nouns) for _ in range(cfg.og2_n_test_d3)]

    def _eval_split(examples: list[dict[str, Any]]) -> dict[str, float]:
        c_npd_ma = c_npd_mp = c_flat_ma = c_flat_mp = 0
        c_first = c_nearest = 0
        depths: list[int] = []
        max_fold_orth = 0.0
        for ex in examples:
            toks = ex["toks"]
            ops = [int(op_assign[t]) for t in toks]
            ma = ex["main_agent"]
            mp = ex["main_pat"]

            # Intact NPD Folded Gauge
            fold = npd_folder.fold_sequence(toks, ops, R_folded, max_levels=8)
            depths.append(int(fold["npd_depth"]))
            for fr in fold["folds"]:
                if fr["r_super_orth_err"] > max_fold_orth:
                    max_fold_orth = float(fr["r_super_orth_err"])
            h_npd = transport_sequence_state(fold["folded_toks"], fold["folded_ops"], Z_tok, R_folded)
            c_npd_ma += int(np.argmax(E_base @ (P_slot[0] @ h_npd)) == ma)
            c_npd_mp += int(np.argmax(E_base @ (P_slot[1] @ h_npd)) == mp)

            # Unfolded Flat Gauge (matched O(D) operators fit on depth-0/1 without NPD!)
            h_flat = transport_sequence_state(toks, ops, Z_tok, R_flat)
            c_flat_ma += int(np.argmax(E_base @ (P_slot[0] @ h_flat)) == ma)
            c_flat_mp += int(np.argmax(E_base @ (P_slot[1] @ h_flat)) == mp)

            # Positional heuristic baselines (noun tokens are < N_n)
            nouns_before_v0 = [t for t in toks[: ex["main_verb_idx"]] if t < N_n]
            c_first += int(len(nouns_before_v0) > 0 and nouns_before_v0[0] == ma)
            c_nearest += int(len(nouns_before_v0) > 0 and nouns_before_v0[-1] == ma)

        n = float(len(examples))
        return {
            "npd_main_agent_acc": round(c_npd_ma / n, 6),
            "npd_main_pat_acc": round(c_npd_mp / n, 6),
            "flat_main_agent_acc": round(c_flat_ma / n, 6),
            "flat_main_pat_acc": round(c_flat_mp / n, 6),
            "first_noun_acc": round(c_first / n, 6),
            "nearest_noun_acc": round(c_nearest / n, 6),
            "mean_npd_depth": round(float(np.mean(depths)), 4),
            "mean_seq_len": round(float(np.mean([len(ex["toks"]) for ex in examples])), 2),
            "max_fold_orth_err": float(f"{max_fold_orth:.3e}"),
        }

    ev_d2 = _eval_split(te_d2)
    ev_d3 = _eval_split(te_d3)
    combined_npd = 0.5 * (ev_d2["npd_main_agent_acc"] + ev_d3["npd_main_agent_acc"])
    combined_flat = 0.5 * (ev_d2["flat_main_agent_acc"] + ev_d3["flat_main_agent_acc"])
    combined_first = 0.5 * (ev_d2["first_noun_acc"] + ev_d3["first_noun_acc"])
    combined_nearest = 0.5 * (ev_d2["nearest_noun_acc"] + ev_d3["nearest_noun_acc"])

    return {
        "depth2": ev_d2,
        "depth3": ev_d3,
        "combined_npd_main_agent_acc": round(combined_npd, 6),
        "combined_flat_main_agent_acc": round(combined_flat, 6),
        "combined_first_noun_acc": round(combined_first, 6),
        "combined_nearest_noun_acc": round(combined_nearest, 6),
        "npd_calibration": npd_cal_info,
        "invariants": {
            "d0_cc_monotone_legal": bool(bath_d0.monotone_legal),
            "all_cc_monotone_legal": bool(bath_all.monotone_legal),
            "folded_orth_err": float(f"{fit_folded['max_orth_err']:.3e}"),
            "flat_orth_err": float(f"{fit_flat['max_orth_err']:.3e}"),
            "max_super_node_orth_err": max(ev_d2["max_fold_orth_err"], ev_d3["max_fold_orth_err"]),
        },
    }


# ---------------------------------------------------------------------------
# OG3: Coupled 2-Slot Bidirectional Energy Relaxation vs Greedy Forward-Only
# ---------------------------------------------------------------------------
def eval_og3_energy_relaxation_cloze(seed: int, cfg: D425Config) -> dict[str, Any]:
    rng = np.random.default_rng(int(seed) * 1000 + 303)
    G = cfg.og3_grid_side  # 8
    N_ent = G * G          # 64 entities on an 8x8 factorized relational lattice
    D = cfg.og3_dim        # 16D (exact 8 + 8 factor dimension)
    n_rels = cfg.og3_n_rels

    # Build factorized 2-attribute affinity graph K[(a1,b1),(a2,b2)] = 1_{a1==a2} + 1_{b1==b2}
    # and solve pure-physics Organ 1 Symmetric Coherence Capital Atlas!
    K = np.zeros((N_ent, N_ent), dtype=np.float64)
    for e1 in range(N_ent):
        a1, b1 = divmod(e1, G)
        for e2 in range(N_ent):
            a2, b2 = divmod(e2, G)
            K[e1, e2] = (1.0 if a1 == a2 else 0.0) + (1.0 if b1 == b2 else 0.0)
    cc_bath = solve_coherence_capital_sym(K, dim=D, p=0.5, steps=120, seed=int(seed) * 10 + 6)
    Z_ent = cc_bath.Z_anchors.copy()  # (64, 16)
    C_cov = (Z_ent.T @ Z_ent) / float(N_ent)

    # Distinct context anchor spaces for unary left/right attribute constraints (a1 = r_L, a2 = r_R)
    Z_left = row_l2_normalize(rng.standard_normal((G, D)))
    Z_right = row_l2_normalize(rng.standard_normal((G, D)))

    # Construct `n_rels` exact graph-automorphism bijections `mid_m: (a, b) -> ((b + s1) % G, (a + s2) % G)`.
    # Notice:
    #   - Left context specifies a1 = r_L -> 8 equally valid candidates (r_L, 0..7) [Bayes ceiling 1/8 = 12.5%]
    #   - Right context specifies a2 = r_R -> 8 equally valid candidates (r_R, 0..7) [Bayes ceiling 1/8 = 12.5%]
    #   - Jointly with mid_m: a2 = (b1 + s1) % G uniquely fixes b1, and b2 = (a1 + s2) % G uniquely fixes b2!
    rel_maps: list[list[int]] = []
    for m in range(n_rels):
        s1 = (2 * m + 1) % G
        s2 = (3 * m + 2) % G
        mp = [((b + s1) % G) * G + ((a + s2) % G) for a in range(G) for b in range(G)]
        _require(len(set(mp)) == N_ent, "Relational map must be bijective")
        rel_maps.append(mp)

    # Build ALL (m, e1, e2) relational triples (64 * 4 = 256) and split strictly 70% cal / 30% held-out test!
    all_triples: list[tuple[int, int, int]] = [
        (m, e1, rel_maps[m][e1]) for m in range(n_rels) for e1 in range(N_ent)
    ]
    perm = rng.permutation(len(all_triples))
    n_cal = int(round(0.70 * len(all_triples)))
    cal_triples = [all_triples[int(i)] for i in perm[:n_cal]]
    te_triples = [all_triples[int(i)] for i in perm[n_cal:]]

    # Fit unary attribute gauge operators R_left, R_right on unary attribute ontology (zero pair leakage,
    # zero split anti-correlation so Greedy_ForwardOnly / Greedy_BackwardOnly hit unbiased ~1/8 ceiling!)
    U_l = np.array([Z_left[e // G] for e in range(N_ent)], dtype=np.float64)
    R_left = fit_procrustes_pairs(U_l, Z_ent, reg_lam=1e-4)

    V_r = np.array([Z_right[e // G] for e in range(N_ent)], dtype=np.float64)
    R_right = fit_procrustes_pairs(Z_ent, V_r, reg_lam=1e-4)

    # Fit relational coupling gauge operators R_mid[m] STRICTLY on the 70% calibration triples!
    R_mid = np.zeros((n_rels, D, D), dtype=np.float64)
    for m in range(n_rels):
        Um = np.array([Z_ent[e1] for mm, e1, _ in cal_triples if mm == m], dtype=np.float64)
        Vm = np.array([Z_ent[e2] for mm, _, e2 in cal_triples if mm == m], dtype=np.float64)
        R_mid[m] = fit_procrustes_pairs(Um, Vm, reg_lam=1e-4)

    # Evaluate on strictly held-out unseen triples!
    c_relax_joint = c_relax_s1 = c_relax_s2 = 0
    c_fwd_joint = c_fwd_s1 = c_fwd_s2 = 0
    c_bwd_joint = 0
    c_indep_joint = 0
    lyap_viol = 0
    lyap_sub = 0
    delta_es: list[float] = []

    for m, e1_true, e2_true in te_triples:
        r1 = e1_true // G
        r2 = e2_true // G
        h_left = row_l2_normalize(Z_left[r1] @ R_left)
        h_right = row_l2_normalize(Z_right[r2] @ R_right.T)

        # Arm 1: Intact Bidirectional Coupled Energy Relaxation on (S^{D-1})^2
        rel = relax_coupled_twoslot_energy(
            h_left, h_right, R_mid[m], C_cov,
            k_left=cfg.og3_k_left,
            k_right=cfg.og3_k_right,
            k_mid=cfg.og3_k_mid,
            gamma_nem=cfg.og3_gamma_nem,
            max_steps=cfg.og3_max_steps,
        )
        lyap_viol += int(rel["lyapunov_violations"])
        lyap_sub += int(rel["substeps"])
        delta_es.append(float(rel["delta_e"]))
        p1 = int(np.argmax(Z_ent @ rel["z1"]))
        p2 = int(np.argmax(Z_ent @ rel["z2"]))
        c_relax_s1 += int(p1 == e1_true)
        c_relax_s2 += int(p2 == e2_true)
        c_relax_joint += int(p1 == e1_true and p2 == e2_true)

        # Arm 2 (Primary Control): Greedy Forward-Only One-Pass Transport (matched R_left, R_mid!)
        f1 = int(np.argmax(Z_ent @ h_left))
        f2 = int(np.argmax(Z_ent @ (Z_ent[f1] @ R_mid[m])))
        c_fwd_s1 += int(f1 == e1_true)
        c_fwd_s2 += int(f2 == e2_true)
        c_fwd_joint += int(f1 == e1_true and f2 == e2_true)

        # Arm 3 (Secondary Control): Greedy Backward-Only One-Pass Transport
        b2 = int(np.argmax(Z_ent @ h_right))
        b1 = int(np.argmax(Z_ent @ (Z_ent[b2] @ R_mid[m].T)))
        c_bwd_joint += int(b1 == e1_true and b2 == e2_true)

        # Arm 4 (Secondary Control): Independent Uncoupled Relaxation (k_mid = 0)
        i1 = int(np.argmax(Z_ent @ h_left))
        i2 = int(np.argmax(Z_ent @ h_right))
        c_indep_joint += int(i1 == e1_true and i2 == e2_true)

    n_te = float(len(te_triples))
    orth_err = max(
        max_orthogonality_error(R_left),
        max_orthogonality_error(R_right),
        max_orthogonality_error(R_mid),
    )

    return {
        "intact_relax": {
            "joint_exact_acc": round(c_relax_joint / n_te, 6),
            "slot1_acc": round(c_relax_s1 / n_te, 6),
            "slot2_acc": round(c_relax_s2 / n_te, 6),
            "mean_delta_e": round(float(np.mean(delta_es)), 6),
        },
        "greedy_forward": {
            "joint_exact_acc": round(c_fwd_joint / n_te, 6),
            "slot1_acc": round(c_fwd_s1 / n_te, 6),
            "slot2_acc": round(c_fwd_s2 / n_te, 6),
        },
        "greedy_backward": {
            "joint_exact_acc": round(c_bwd_joint / n_te, 6),
        },
        "independent_uncoupled": {
            "joint_exact_acc": round(c_indep_joint / n_te, 6),
        },
        "n_test_triples": int(len(te_triples)),
        "invariants": {
            "cc_monotone_legal": bool(cc_bath.monotone_legal),
            "max_orth_err": float(f"{orth_err:.3e}"),
            "lyapunov_violations": int(lyap_viol),
            "lyapunov_substeps_checked": int(lyap_sub),
        },
    }


# ---------------------------------------------------------------------------
# OG4: Zero-Retrain < 1 ms Online Frozen-Bath Insertion + Compositional Query
# ---------------------------------------------------------------------------
def eval_og4_online_frozen_bath(seed: int, cfg: D425Config) -> dict[str, Any]:
    rng = np.random.default_rng(int(seed) * 1000 + 404)
    C = cfg.og4_n_clusters           # 8 semantic communities
    b_per = cfg.og4_base_per_cluster # 8 base entities per cluster (64 total)
    n_per = cfg.og4_novel_per_cluster # 3 novel unseen entities per cluster (24 total)
    N_base = C * b_per
    N_novel = C * n_per
    D = cfg.og4_dim                  # 24D

    # Build base community coupling matrix (intra-cluster strong + sparse cross-cluster noise)
    base_cls = np.repeat(np.arange(C, dtype=np.int64), b_per)
    K_base = np.eye(N_base, dtype=np.float64) * 1.5
    for i in range(N_base):
        for j in range(i + 1, N_base):
            if base_cls[i] == base_cls[j]:
                w = float(0.85 + 0.15 * rng.random())
            else:
                w = float(0.05 * rng.random()) if rng.random() < 0.15 else 0.0
            K_base[i, j] = w
            K_base[j, i] = w

    t_build0 = time.perf_counter()
    cc_bath = solve_coherence_capital_sym(K_base, dim=D, p=0.5, steps=60, seed=int(seed) * 10 + 7)
    full_build_ms = (time.perf_counter() - t_build0) * 1e3
    Z_anc_orig = cc_bath.Z_anchors.copy()

    # Create 2-hop compositional target spaces (Hubs H_0..7 and Final Targets T_0..7)
    # mapped from base entity space via analytical Procrustes R1 (entity -> hub) & R2 (hub -> target)!
    Z_hub = row_l2_normalize(rng.standard_normal((C, D)))
    Z_tgt = row_l2_normalize(rng.standard_normal((C, D)))
    # Non-trivial target permutation for hop 2: hub c -> target (3*c + 5) % C
    hop2_map = [(3 * c + 5) % C for c in range(C)]

    # Hold out 2 base entities per cluster (16 base entities) for PRIOR-FACT retention check;
    # fit R1, R2 strictly on the remaining 48 base entities!
    fit_idx = [c * b_per + k for c in range(C) for k in range(b_per - 2)]
    prior_eval_idx = [c * b_per + k for c in range(C) for k in range(b_per - 2, b_per)]

    R1 = fit_procrustes_pairs(
        Z_anc_orig[fit_idx],
        np.array([Z_hub[base_cls[i]] for i in fit_idx]),
        reg_lam=1e-4,
    )
    R2 = fit_procrustes_pairs(
        Z_hub,
        np.array([Z_tgt[hop2_map[c]] for c in range(C)]),
        reg_lam=1e-4,
    )
    R_twohop = R1 @ R2

    # Measure PRIOR base-entity 2-hop accuracy BEFORE online insertion
    prior_acc_before = float(
        np.mean([
            int(np.argmax(Z_tgt @ (Z_anc_orig[i] @ R_twohop)) == hop2_map[int(base_cls[i])])
            for i in prior_eval_idx
        ])
    )

    # Freeze base bath!
    fb = FrozenBathOnlineManifold(cc_bath, eps0=cfg.og4_eps0, relax_steps=cfg.og4_relax_steps)

    # Stream 24 brand-new unseen entities online (each arrives with 4 noisy intra-cluster links + 1 distractor link)
    novel_cls = np.repeat(np.arange(C, dtype=np.int64), n_per)
    novel_k_cross: list[np.ndarray] = []
    for nc in novel_cls:
        kv = np.zeros(N_base, dtype=np.float64)
        same_members = np.nonzero(base_cls == nc)[0]
        chosen = rng.choice(same_members, size=4, replace=False)
        kv[chosen] = 0.85 + 0.15 * rng.random(4)
        # 1 noisy distractor link to a different community
        other_members = np.nonzero(base_cls != nc)[0]
        kv[int(rng.choice(other_members))] = 0.20
        novel_k_cross.append(kv)

    # Insert all 24 novel entities online into frozen bath & time every insertion!
    Z_novel_fb = np.zeros((N_novel, D), dtype=np.float64)
    insert_ms_list: list[float] = []
    surprises: list[float] = []
    for idx in range(N_novel):
        rec = fb.insert_online(novel_k_cross[idx], update_surprise_state=True)
        Z_novel_fb[idx] = rec["embedding"]
        insert_ms_list.append(float(rec["elapsed_ms"]))
        surprises.append(float(rec["surprise"]))

    # Verify exact 0.0 anchor drift and exact 0.0 catastrophic forgetting on prior entities!
    anchor_drift = float(np.max(np.abs(fb.Z_anchors - Z_anc_orig)))
    mdl_err = fb.mdl_telescoping_error()
    prior_acc_after = float(
        np.mean([
            int(np.argmax(Z_tgt @ (fb.Z_anchors[i] @ R_twohop)) == hop2_map[int(base_cls[i])])
            for i in prior_eval_idx
        ])
    )
    prior_forgetting = float(prior_acc_before - prior_acc_after)

    # Verify exact 0.0 inter-query drift (re-insert entity 0 alone in fresh frozen bath)
    fb_check = FrozenBathOnlineManifold(cc_bath, eps0=cfg.og4_eps0, relax_steps=cfg.og4_relax_steps)
    rec0_rev = fb_check.insert_online(novel_k_cross[-1], update_surprise_state=False)
    inter_query_drift = float(np.max(np.abs(rec0_rev["embedding"] - Z_novel_fb[-1])))

    # Evaluate unseen 2-hop compositional queries on the 24 newly inserted entities!
    # Arm 1: Intact Online Frozen-Bath + Procrustes Composition (z_new @ R1 @ R2)
    intact_2hop_acc = float(
        np.mean([
            int(np.argmax(Z_tgt @ (Z_novel_fb[i] @ R_twohop)) == hop2_map[int(novel_cls[i])])
            for i in range(N_novel)
        ])
    )

    # Arm 2 (Primary Control): Static No-Online-Insert (cannot place unseen entity in manifold;
    # falls back to deterministic OOV mean/random unit-sphere probe!)
    z_oov_fallback = row_l2_normalize(rng.standard_normal((N_novel, D)))
    static_2hop_acc = float(
        np.mean([
            int(np.argmax(Z_tgt @ (z_oov_fallback[i] @ R_twohop)) == hop2_map[int(novel_cls[i])])
            for i in range(N_novel)
        ])
    )

    # Secondary Diagnostic: Full Atlas Rebuild from scratch (for exact speedup ratio!)
    K_full = np.zeros((N_base + N_novel, N_base + N_novel), dtype=np.float64)
    K_full[:N_base, :N_base] = K_base
    K_nov_mat = np.vstack(novel_k_cross)
    K_full[N_base:, :N_base] = K_nov_mat
    K_full[:N_base, N_base:] = K_nov_mat.T
    np.fill_diagonal(K_full[N_base:, N_base:], 1.5)
    t_reb0 = time.perf_counter()
    cc_full = solve_coherence_capital_sym(K_full, dim=D, p=0.5, steps=60, seed=int(seed) * 10 + 7)
    rebuild_ms = (time.perf_counter() - t_reb0) * 1e3
    # Align rebuilt anchors to original anchor frame via rigid Procrustes to check accuracy parity
    R_align = fit_procrustes_pairs(cc_full.Z_anchors[:N_base], Z_anc_orig, reg_lam=1e-8)
    Z_nov_reb = cc_full.Z_anchors[N_base:] @ R_align
    rebuild_2hop_acc = float(
        np.mean([
            int(np.argmax(Z_tgt @ (Z_nov_reb[i] @ R_twohop)) == hop2_map[int(novel_cls[i])])
            for i in range(N_novel)
        ])
    )

    med_ms = float(np.median(insert_ms_list))
    speedup = rebuild_ms / max(med_ms, 1e-6)
    orth_err = max(max_orthogonality_error(R1), max_orthogonality_error(R2))

    return {
        "intact_online": {
            "novel_2hop_acc": round(intact_2hop_acc, 6),
            "prior_acc_before": round(prior_acc_before, 6),
            "prior_acc_after": round(prior_acc_after, 6),
            "prior_forgetting": round(prior_forgetting, 6),
            "median_insert_ms": round(med_ms, 5),
            "max_insert_ms": round(float(np.max(insert_ms_list)), 5),
            "mean_surprise": round(float(np.mean(surprises)), 5),
        },
        "static_no_insert": {
            "novel_2hop_acc": round(static_2hop_acc, 6),
        },
        "full_rebuild_reference": {
            "novel_2hop_acc": round(rebuild_2hop_acc, 6),
            "rebuild_ms": round(rebuild_ms, 3),
            "speedup_vs_rebuild_x": round(speedup, 1),
        },
        "invariants": {
            "cc_monotone_legal": bool(cc_bath.monotone_legal),
            "anchor_drift": float(anchor_drift),
            "inter_query_drift": float(f"{inter_query_drift:.3e}"),
            "prior_forgetting": float(prior_forgetting),
            "mdl_telescoping_err": float(f"{mdl_err:.3e}"),
            "lyapunov_violations": int(fb.lyapunov_violations),
            "lyapunov_substeps_checked": int(fb.lyapunov_substeps),
            "max_orth_err": float(f"{orth_err:.3e}"),
            "full_build_ms": round(full_build_ms, 3),
        },
    }


# ---------------------------------------------------------------------------
# OG5: Real Natural-Language Next-Token Perplexity & Ranking (WikiText-2)
# ---------------------------------------------------------------------------
_WT2_TRAIN_STATS_CACHE: dict[int, dict[str, Any]] = {}


def _get_wt2_train_stats(vocab_size: int, kn_discount: float) -> dict[str, Any]:
    """
    Precompute strictly train-only SPPMI matrix, unigram base measure, and
    classical in-vocabulary Kneser-Ney Bigram & Trigram statistics (cached read-only
    across seeds inside a worker; ZERO validation or test tokens ever touched!).
    """
    if vocab_size in _WT2_TRAIN_STATS_CACHE:
        return _WT2_TRAIN_STATS_CACHE[vocab_size]

    wt = load_wikitext2_dataset(vocab_size=vocab_size)
    tr_arts = wt["train_articles"]
    V_in = vocab_size

    # Lag-1 directed SPPMI strictly within article boundaries (no cross-article leakage!)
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
            a = art[:-1]
            b = art[1:]
            m1 = (a < V_in) & (b < V_in)
            u_iv = a[m1]
            v_iv = b[m1]
            u_list.append(u_iv)
            v_list.append(v_iv)
            for aa, bb in zip(u_iv.tolist(), v_iv.tolist()):
                bi_iv[(aa, bb)] += 1
                uni_iv[aa] += 1
        if len(art) >= 3:
            a = art[:-2]
            b = art[1:-1]
            c = art[2:]
            m2 = (a < V_in) & (b < V_in) & (c < V_in)
            a_iv = a[m2]
            b_iv = b[m2]
            c_iv = c[m2]
            tri_prev2.append(a_iv)
            tri_mid.append(b_iv)
            tri_next.append(c_iv)
            for aa, bb, cc in zip(a_iv.tolist(), b_iv.tolist(), c_iv.tolist()):
                tri_iv[(aa, bb, cc)] += 1
                bi_ctx_iv[(aa, bb)] += 1

    u_all = np.concatenate(u_list)
    v_all = np.concatenate(v_list)
    C_dir = sp.coo_matrix(
        (np.ones(len(u_all), dtype=np.float64), (u_all, v_all)),
        shape=(V_in, V_in),
    ).tocsr()
    tot = float(C_dir.sum())
    rs = np.asarray(C_dir.sum(axis=1)).ravel()
    cs = np.asarray(C_dir.sum(axis=0)).ravel()
    coo = C_dir.tocoo()
    pmi = np.log(np.maximum(coo.data * tot / np.maximum(rs[coo.row] * cs[coo.col], 1e-12), 1e-12))
    keep = pmi > 0.0
    M_dir = sp.csr_matrix((pmi[keep], (coo.row[keep], coo.col[keep])), shape=(V_in, V_in))

    log_uni = np.log((uni_counts.astype(np.float64) + 1.0) / float(uni_counts.sum() + V_in))

    # Classical Kneser-Ney Bigram & Trigram continuation statistics (strictly in-vocab!)
    cont_in: Counter[int] = Counter()
    bi_out_types: Counter[int] = Counter()
    for (aa, bb) in bi_iv:
        cont_in[bb] += 1
        bi_out_types[aa] += 1
    tot_bi_types = max(1, sum(cont_in.values()))
    p_cont = np.array([(cont_in[v] + 1e-3) / (tot_bi_types + 1e-3 * V_in) for v in range(V_in)], dtype=np.float64)

    tri_out_types: Counter[tuple[int, int]] = Counter()
    for (aa, bb, _) in tri_iv:
        tri_out_types[(aa, bb)] += 1

    out = {
        "M_dir": M_dir,
        "log_uni": log_uni,
        "tri_prev2": np.concatenate(tri_prev2),
        "tri_mid": np.concatenate(tri_mid),
        "tri_next": np.concatenate(tri_next),
        "bi_iv": bi_iv,
        "uni_iv": uni_iv,
        "bi_out_types": bi_out_types,
        "p_cont": p_cont,
        "tri_iv": tri_iv,
        "bi_ctx_iv": bi_ctx_iv,
        "tri_out_types": tri_out_types,
        "kn_discount": float(kn_discount),
        "provenance": wt["provenance"],
    }
    _WT2_TRAIN_STATS_CACHE[vocab_size] = out
    return out


def eval_og5_wikitext2_lm(seed: int, cfg: D425Config, *, split_mode: str = "auto") -> dict[str, Any]:
    """
    Evaluate real WikiText-2 next-token NLL / Perplexity / Top-1 / Top-5 / MRR.
    - For `DEV_SEEDS` (`42501..42504`, or `split_mode='validation'`): evaluates strictly on
      disjoint validation chunks (`val_chunks_4`), NEVER touching `test`!
    - For `FRESH_SEEDS` (`42511..42530`, or `split_mode='test'`): evaluates strictly on
      seed-matched strictly article-disjoint chunk `k = seed - 42511` of `test` (`test_chunks_20`)!
    """
    V_in = cfg.og5_vocab_size
    d = cfg.og5_dim_fiber
    K_op = cfg.og5_k_ops
    wt = load_wikitext2_dataset(vocab_size=V_in)
    tr_st = _get_wt2_train_stats(V_in, cfg.og5_kn_discount)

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

    # Organ 1: Pure-physics Directed Jordan-Wielandt Coherence Capital Atlas (seeded by `seed`!)
    cc_bath = solve_coherence_capital_directed(
        tr_st["M_dir"], dim_fiber=d, p=0.5, steps=cfg.og5_cc_steps, seed=int(seed) * 10 + 8
    )
    U_out = cc_bath.U_out.astype(np.float64)  # (V_in, d)
    W_in = cc_bath.W_in.astype(np.float64)    # (V_in, d)
    C_cov_w = (W_in.T @ W_in) / float(V_in)

    # Organ 4A: Fit closed-form Tikhonov-regularized Orthogonal Procrustes gauge operators
    # R_ops[w] in O(d) mapping U_out[w_{t-1}] -> W_in[w_{t+1}] conditioned on token w_t = w!
    p2 = tr_st["tri_prev2"]
    mid = tr_st["tri_mid"]
    nxt = tr_st["tri_next"]

    # Global lag-2 fallback Procrustes operator for tokens >= K_op
    R_lag2 = fit_procrustes_pairs(U_out[p2], W_in[nxt], reg_lam=cfg.og5_reg_lam)
    R_ops = np.broadcast_to(R_lag2, (K_op, d, d)).copy()

    # Fast single-pass grouping of mid < K_op indices
    m_k = mid < K_op
    mid_k = mid[m_k]
    p2_k = p2[m_k]
    nxt_k = nxt[m_k]
    order = np.argsort(mid_k, kind="mergesort")
    mid_s = mid_k[order]
    p2_s = p2_k[order]
    nxt_s = nxt_k[order]
    bounds = np.searchsorted(mid_s, np.arange(K_op + 1))
    eye_reg = cfg.og5_reg_lam * np.eye(d, dtype=np.float64)
    n_ops_fit = 0
    for w in range(K_op):
        lo, hi = int(bounds[w]), int(bounds[w + 1])
        if hi - lo >= 25:
            M = U_out[p2_s[lo:hi]].T @ W_in[nxt_s[lo:hi]] + eye_reg
            R_ops[w] = fit_procrustes_orthogonal(M)
            n_ops_fit += 1

    orth_err = max(max_orthogonality_error(R_ops), max_orthogonality_error(R_lag2))

    # Stream across strictly held-out article chunk (resetting recurrent state at article boundaries!)
    targets_list: list[int] = []
    prev1_list: list[int] = []
    prev2_list: list[int] = []
    S_imm_rows: list[np.ndarray] = []
    S_ema_rows: list[np.ndarray] = []
    H_gauge_rows: list[np.ndarray] = []
    npd_folds_triggered = 0
    total_chunk_tokens = 0

    for art in eval_arts:
        total_chunk_tokens += int(len(art))
        cur_ema = np.zeros(d, dtype=np.float64)
        cur_g = np.zeros(d, dtype=np.float64)
        for t in range(1, len(art)):
            w1 = int(art[t - 1])
            w_tgt = int(art[t])
            if w1 < V_in:
                u1 = U_out[w1]
                cur_ema = 0.25 * cur_ema + 0.75 * u1
                ne = float(np.linalg.norm(cur_ema))
                if ne > 1e-12:
                    cur_ema /= ne

                R_use = R_ops[w1] if w1 < K_op else R_lag2
                g_rot = cur_g @ R_use

                # Organ 4B: Coherence-gated NPD phrase folding (`NestedDepth.lean` tau* = 0.30320246)
                npd_vec = np.zeros(d, dtype=np.float64)
                if t >= 2 and int(art[t - 2]) < V_in:
                    w2 = int(art[t - 2])
                    coh12 = float(np.dot(U_out[w2], W_in[w1]))
                    if coh12 >= TAU_STAR_NPD:
                        npd_folds_triggered += 1
                        R2 = R_ops[w2] if w2 < K_op else R_lag2
                        npd_vec = (U_out[w2] @ (R2 @ R_use)) * coh12

                h_field = (
                    cfg.og5_alpha_imm * u1
                    + cfg.og5_alpha_gauge * g_rot
                    + cfg.og5_alpha_npd * npd_vec
                )
                cur_g = row_l2_normalize(h_field)

                if w_tgt < V_in:
                    targets_list.append(w_tgt)
                    prev1_list.append(w1)
                    prev2_list.append(int(art[t - 2]) if t >= 2 else V_in)
                    S_imm_rows.append(u1)
                    S_ema_rows.append(cur_ema.copy())
                    H_gauge_rows.append(h_field.copy())
            else:
                # Dampen context smoothly on OOV token
                cur_ema *= 0.5
                cur_g *= 0.5

    targets = np.asarray(targets_list, dtype=np.int64)
    n_eval = int(len(targets))
    _require(n_eval >= 500, f"Too few in-vocab evaluation positions in chunk {chunk_idx}: {n_eval}")
    S_imm = np.asarray(S_imm_rows, dtype=np.float64)
    S_ema = np.asarray(S_ema_rows, dtype=np.float64)
    H_gauge = np.asarray(H_gauge_rows, dtype=np.float64)

    # Organ 4C: Certified spherical nematic energy relaxation (`0` Lyapunov violations!)
    Z_relax, lyap_viol, lyap_sub = relax_single_sphere_energy_batch(
        H_gauge, C_cov_w, gamma_nem=cfg.og5_gamma_nem, steps=cfg.og5_relax_steps, eta_init=0.25
    )

    log_uni = tr_st["log_uni"]

    def _score_boltzmann(S_pred: np.ndarray, beta: float) -> dict[str, float]:
        # Chunked softmax evaluation for low memory footprint
        nll_sum = 0.0
        top1_sum = 0
        top5_sum = 0
        mrr_sum = 0.0
        bs = 1024
        for s0 in range(0, n_eval, bs):
            s1 = min(n_eval, s0 + bs)
            logits = float(beta) * (S_pred[s0:s1] @ W_in.T) + log_uni[None, :]
            t_b = targets[s0:s1]
            row_max = np.max(logits, axis=1, keepdims=True)
            lse = row_max[:, 0] + np.log(np.sum(np.exp(logits - row_max), axis=1))
            t_logits = logits[np.arange(s1 - s0), t_b]
            nll_sum += float(np.sum(lse - t_logits))
            ranks = np.sum(logits > t_logits[:, None], axis=1)
            top1_sum += int(np.sum(ranks == 0))
            top5_sum += int(np.sum(ranks < 5))
            mrr_sum += float(np.sum(1.0 / (ranks.astype(np.float64) + 1.0)))
        nll = nll_sum / float(n_eval)
        return {
            "nll": round(nll, 6),
            "ppl": round(math.exp(nll), 3),
            "top1": round(top1_sum / float(n_eval), 6),
            "top5": round(top5_sum / float(n_eval), 6),
            "mrr": round(mrr_sum / float(n_eval), 6),
        }

    # Evaluate Organ 4 vs Static Immediate Atlas vs Static EMA Atlas
    # Note: Also evaluate `Intact` at `beta_static` (exact matched beta!) to verify no beta-artifact!
    intact_res = _score_boltzmann(Z_relax, cfg.og5_beta_gauge)
    intact_matched_beta = _score_boltzmann(Z_relax, cfg.og5_beta_static)
    static_imm_res = _score_boltzmann(S_imm, cfg.og5_beta_static)
    static_ema_res = _score_boltzmann(S_ema, cfg.og5_beta_gauge)

    # Unigram baseline
    uni_nll = float(-np.mean(log_uni[targets]))
    uni_top1 = float(np.mean(targets == int(np.argmax(log_uni))))

    # Classical Kneser-Ney Bigram & Trigram baselines (strictly in-vocab normalized!)
    bi_iv = tr_st["bi_iv"]
    uni_iv = tr_st["uni_iv"]
    bi_out_types = tr_st["bi_out_types"]
    p_cont = tr_st["p_cont"]
    tri_iv = tr_st["tri_iv"]
    bi_ctx_iv = tr_st["bi_ctx_iv"]
    tri_out_types = tr_st["tri_out_types"]
    disc = tr_st["kn_discount"]

    kn2_nll_sum = 0.0
    kn3_nll_sum = 0.0
    for idx in range(n_eval):
        a = prev1_list[idx]
        b = int(targets[idx])
        ca = uni_iv.get(a, 0)
        if ca > 0:
            p2 = max(bi_iv.get((a, b), 0) - disc, 0.0) / float(ca) + (disc * bi_out_types.get(a, 0) / float(ca)) * float(p_cont[b])
        else:
            p2 = float(p_cont[b])
        kn2_nll_sum += -math.log(max(p2, 1e-12))

        a2 = prev2_list[idx]
        if a2 < V_in:
            c2 = bi_ctx_iv.get((a2, a), 0)
            if c2 > 0:
                p3 = max(tri_iv.get((a2, a, b), 0) - disc, 0.0) / float(c2) + (disc * tri_out_types.get((a2, a), 0) / float(c2)) * p2
            else:
                p3 = p2
        else:
            p3 = p2
        kn3_nll_sum += -math.log(max(p3, 1e-12))

    kn2_nll = kn2_nll_sum / float(n_eval)
    kn3_nll = kn3_nll_sum / float(n_eval)

    return {
        "eval_split": eval_split,
        "chunk_idx": int(chunk_idx),
        "n_articles_in_chunk": int(len(eval_arts)),
        "total_chunk_tokens": int(total_chunk_tokens),
        "n_eval_positions": int(n_eval),
        "intact_gauge_npd_relax": intact_res,
        "intact_matched_beta": intact_matched_beta,
        "static_immediate_atlas": static_imm_res,
        "static_ema_atlas": static_ema_res,
        "unigram_baseline": {
            "nll": round(uni_nll, 6),
            "ppl": round(math.exp(uni_nll), 3),
            "top1": round(uni_top1, 6),
        },
        "classical_kn_bigram": {
            "nll": round(kn2_nll, 6),
            "ppl": round(math.exp(kn2_nll), 3),
        },
        "classical_kn_trigram": {
            "nll": round(kn3_nll, 6),
            "ppl": round(math.exp(kn3_nll), 3),
        },
        "invariants": {
            "cc_monotone_legal": bool(cc_bath.monotone_legal),
            "cc_pr_jw": round(float(cc_bath.pr_jw), 3),
            "n_procrustes_ops_fit": int(n_ops_fit),
            "max_orth_err": float(f"{orth_err:.3e}"),
            "npd_folds_triggered": int(npd_folds_triggered),
            "lyapunov_violations": int(lyap_viol),
            "lyapunov_substeps_checked": int(lyap_sub),
        },
    }


# ---------------------------------------------------------------------------
# OG6: Real Wikidata Z_math Multi-Hop Compositional Reasoning Bridge
# ---------------------------------------------------------------------------
OG6_CHAINS: tuple[tuple[str, ...], ...] = (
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

OG6_ORDER_PAIRS: tuple[tuple[tuple[str, ...], tuple[str, ...]], ...] = (
    (("P27", "P150", "P47"), ("P27", "P47", "P150")),
    (("P17", "P150", "P47"), ("P17", "P47", "P150")),
    (("P495", "P150", "P47"), ("P495", "P47", "P150")),
)


def _eval_og6_on_split(
    ds: dict[str, Any],
    cal_set: set[int],
    te_set: set[int],
    cfg: D425Config,
    pair_seed: int,
) -> dict[str, Any]:
    """
    Zero-leakage evaluation of Analytical Procrustes Gauge Transport vs
    Additive TransE (+ Constant Prior & Z_NULL_Haar) on real Wikidata `Z_math`
    across 10 real 2-hop & 3-hop entity chains.
    """
    _require(cal_set.isdisjoint(te_set), "OG6 leakage: calibration and test entity sets overlap!")
    recs = ds["records"]
    adj = ds["adj"]
    dim = cfg.og6_dim
    cal_sorted = sorted(cal_set)

    def _fit_space(Z_raw: np.ndarray) -> tuple[np.ndarray, dict[str, np.ndarray], dict[str, np.ndarray], dict[str, np.ndarray], float]:
        mu = Z_raw[cal_sorted].mean(axis=0, keepdims=True)
        _, _, Vt = np.linalg.svd(Z_raw[cal_sorted] - mu, full_matrices=False)
        P = Vt[:dim]
        X = row_l2_normalize((Z_raw - mu) @ P.T)

        R_map: dict[str, np.ndarray] = {}
        t_map: dict[str, np.ndarray] = {}
        prior_map: dict[str, np.ndarray] = {}
        orth_errs: list[float] = []
        for p in WIKIDATA_REL_PROPS:
            edges = [(u, v) for u in cal_sorted for v in adj[u].get(p, []) if v not in te_set]
            if len(edges) < 5:
                R_map[p] = np.eye(dim, dtype=np.float64)
                t_map[p] = np.zeros(dim, dtype=np.float64)
                prior_map[p] = np.zeros(dim, dtype=np.float64)
                continue
            U = X[[u for u, _ in edges]]
            V = X[[v for _, v in edges]]
            Rp = fit_procrustes_pairs(U, V, reg_lam=cfg.og6_reg_lam)
            R_map[p] = Rp
            orth_errs.append(max_orthogonality_error(Rp))
            t_map[p] = np.mean(V - U, axis=0)
            prior_map[p] = row_l2_normalize(np.mean(V, axis=0))
        return X, R_map, t_map, prior_map, (max(orth_errs) if orth_errs else 0.0)

    X_l3, R_l3, t_l3, prior_l3, orth_l3 = _fit_space(ds["Z_L3"])
    X_hr, R_hr, _, _, _ = _fit_space(ds["Z_HAAR"])

    pair_rng = np.random.default_rng(int(pair_seed))

    def _reach_targets(u: int, chain: tuple[str, ...]) -> set[int]:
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

    per_chain: dict[str, dict[str, float]] = {}
    swap_p_list: list[float] = []
    swap_t_list: list[float] = []
    swap_h_list: list[float] = []
    swap_pr_list: list[float] = []
    raw_auc_p_list: list[float] = []
    raw_auc_t_list: list[float] = []
    es_auc_p_list: list[float] = []
    es_auc_t_list: list[float] = []

    for chain in OG6_CHAINS:
        q_targets: dict[int, set[int]] = {}
        for u in sorted(te_set):
            tgts = _reach_targets(u, chain)
            if tgts:
                q_targets[u] = tgts
        if len(q_targets) < 10:
            continue

        last_p = chain[-1]
        cand_ids = sorted({v for i in range(len(recs)) for v in adj[i].get(last_p, [])})
        cid_pos = {c: idx for idx, c in enumerate(cand_ids)}
        qs = sorted(q_targets.keys())

        R_c_l3 = np.eye(dim, dtype=np.float64)
        R_c_hr = np.eye(dim, dtype=np.float64)
        t_c_l3 = np.zeros(dim, dtype=np.float64)
        for p in chain:
            R_c_l3 = R_c_l3 @ R_l3[p]
            R_c_hr = R_c_hr @ R_hr[p]
            t_c_l3 = t_c_l3 + t_l3[p]

        S_proc = (X_l3[qs] @ R_c_l3) @ X_l3[cand_ids].T
        S_tr = row_l2_normalize(X_l3[qs] + t_c_l3[None, :]) @ X_l3[cand_ids].T
        S_haar = (X_hr[qs] @ R_c_hr) @ X_hr[cand_ids].T
        S_prior = np.tile((prior_l3[last_p] @ X_l3[cand_ids].T)[None, :], (len(qs), 1))

        # Inductive 2-Entity Swap Accuracy (strictly 100% inductive, zero transductive stats,
        # cancels ANY constant candidate prior identically -> Constant_Prior == 0.5000 exact!)
        # Sample deterministic pairs (qi1, v1) & (qi2, v2) where v1 not in T(u2) and v2 not in T(u1)!
        swap_pairs: list[tuple[int, int, int, int]] = []
        n_q = len(qs)
        attempts = 0
        max_attempts = cfg.og6_n_swap_pairs * 12
        while len(swap_pairs) < cfg.og6_n_swap_pairs and attempts < max_attempts:
            attempts += 1
            qi1 = int(pair_rng.integers(0, n_q))
            qi2 = int(pair_rng.integers(0, n_q))
            if qi1 == qi2:
                continue
            t1 = q_targets[qs[qi1]]
            t2 = q_targets[qs[qi2]]
            d1 = [c for c in t1 if c not in t2 and c in cid_pos]
            d2 = [c for c in t2 if c not in t1 and c in cid_pos]
            if not d1 or not d2:
                continue
            v1 = cid_pos[d1[int(pair_rng.integers(0, len(d1)))]]
            v2 = cid_pos[d2[int(pair_rng.integers(0, len(d2)))]]
            swap_pairs.append((qi1, v1, qi2, v2))

        def _swap_acc(S: np.ndarray) -> float:
            if not swap_pairs:
                return 0.5
            wins = 0.0
            for qi1, v1, qi2, v2 in swap_pairs:
                m = (float(S[qi1, v1]) + float(S[qi2, v2])) - (float(S[qi1, v2]) + float(S[qi2, v1]))
                if m > 1e-12:
                    wins += 1.0
                elif abs(m) <= 1e-12:
                    wins += 0.5
            return wins / float(len(swap_pairs))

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
                aucs.append(
                    float(
                        np.mean(
                            (sp_v[:, None] > sn_v[None, :]).astype(np.float64)
                            + 0.5 * (sp_v[:, None] == sn_v[None, :])
                        )
                    )
                )
            return float(np.mean(aucs)) if aucs else 0.5

        sp_acc = _swap_acc(S_proc)
        st_acc = _swap_acc(S_tr)
        sh_acc = _swap_acc(S_haar)
        spr_acc = _swap_acc(S_prior)
        ra_p = _mean_auc(S_proc)
        ra_t = _mean_auc(S_tr)
        es_p = _mean_auc(S_proc - S_proc.mean(axis=0, keepdims=True))
        es_t = _mean_auc(S_tr - S_tr.mean(axis=0, keepdims=True))

        cname = "->".join(chain)
        per_chain[cname] = {
            "n_queries": int(len(qs)),
            "n_swap_pairs": int(len(swap_pairs)),
            "proc_swap_acc": round(sp_acc, 6),
            "transe_swap_acc": round(st_acc, 6),
            "haar_swap_acc": round(sh_acc, 6),
            "prior_swap_acc": round(spr_acc, 6),
            "proc_raw_auc": round(ra_p, 6),
            "transe_raw_auc": round(ra_t, 6),
            "proc_entspec_auc": round(es_p, 6),
            "transe_entspec_auc": round(es_t, 6),
        }
        swap_p_list.append(sp_acc)
        swap_t_list.append(st_acc)
        swap_h_list.append(sh_acc)
        swap_pr_list.append(spr_acc)
        raw_auc_p_list.append(ra_p)
        raw_auc_t_list.append(ra_t)
        es_auc_p_list.append(es_p)
        es_auc_t_list.append(es_t)

    # Non-Commutative Order-Disambiguation Accuracy on reversed 3-hop pairs (P150->P47 vs P47->P150)!
    # Given held-out entity u reachable by BOTH cA and cB with target vA in T_A(u)\T_B(u) and vB in T_B(u)\T_A(u):
    # Does (score(cA, vA) + score(cB, vB)) > (score(cA, vB) + score(cB, vA))?
    # Note: Additive TransE has t_A == t_B identically -> margin == 0.0 -> accuracy == 0.5000 EXACTLY!
    ord_p_wins = 0.0
    ord_t_wins = 0.0
    ord_total = 0
    for cA, cB in OG6_ORDER_PAIRS:
        RA = R_l3[cA[0]] @ R_l3[cA[1]] @ R_l3[cA[2]]
        RB = R_l3[cB[0]] @ R_l3[cB[1]] @ R_l3[cB[2]]
        tA = t_l3[cA[0]] + t_l3[cA[1]] + t_l3[cA[2]]
        tB = t_l3[cB[0]] + t_l3[cB[1]] + t_l3[cB[2]]
        for u in sorted(te_set):
            t_a = _reach_targets(u, cA)
            t_b = _reach_targets(u, cB)
            da = sorted(t_a - t_b)
            db = sorted(t_b - t_a)
            if not da or not db:
                continue
            vA = da[int(pair_rng.integers(0, len(da)))]
            vB = db[int(pair_rng.integers(0, len(db)))]
            za_p = X_l3[u] @ RA
            zb_p = X_l3[u] @ RB
            mp = (float(np.dot(za_p, X_l3[vA])) + float(np.dot(zb_p, X_l3[vB]))) - (
                float(np.dot(za_p, X_l3[vB])) + float(np.dot(zb_p, X_l3[vA]))
            )
            za_t = row_l2_normalize(X_l3[u] + tA)
            zb_t = row_l2_normalize(X_l3[u] + tB)
            mt = (float(np.dot(za_t, X_l3[vA])) + float(np.dot(zb_t, X_l3[vB]))) - (
                float(np.dot(za_t, X_l3[vB])) + float(np.dot(zb_t, X_l3[vA]))
            )
            ord_p_wins += 1.0 if mp > 1e-12 else (0.5 if abs(mp) <= 1e-12 else 0.0)
            ord_t_wins += 1.0 if mt > 1e-12 else (0.5 if abs(mt) <= 1e-12 else 0.0)
            ord_total += 1

    comm_p150_p47 = float(np.linalg.norm(R_l3["P150"] @ R_l3["P47"] - R_l3["P47"] @ R_l3["P150"], ord="fro"))

    return {
        "n_chains_evaluated": int(len(per_chain)),
        "procrustes_mean_swap_acc": round(float(np.mean(swap_p_list)), 6),
        "transe_mean_swap_acc": round(float(np.mean(swap_t_list)), 6),
        "haar_mean_swap_acc": round(float(np.mean(swap_h_list)), 6),
        "prior_mean_swap_acc": round(float(np.mean(swap_pr_list)), 6),
        "procrustes_mean_raw_auc": round(float(np.mean(raw_auc_p_list)), 6),
        "transe_mean_raw_auc": round(float(np.mean(raw_auc_t_list)), 6),
        "procrustes_mean_entspec_auc": round(float(np.mean(es_auc_p_list)), 6),
        "transe_mean_entspec_auc": round(float(np.mean(es_auc_t_list)), 6),
        "order_disamb_procrustes": round(ord_p_wins / float(max(ord_total, 1)), 6),
        "order_disamb_transe": round(ord_t_wins / float(max(ord_total, 1)), 6),
        "order_disamb_n_pairs": int(ord_total),
        "per_chain": per_chain,
        "invariants": {
            "max_orth_err": float(f"{orth_l3:.3e}"),
            "commutator_p150_p47_fro": round(comm_p150_p47, 5),
        },
    }


def eval_og6_wikidata_zmath(seed: int, cfg: D425Config) -> dict[str, Any]:
    ds = load_wikidata_zmath_dataset()
    recs = ds["records"]
    rng = np.random.default_rng(int(seed) * 1000 + 606)
    tr_base = [i for i, r in enumerate(recs) if r["v4_split"] == "train"]
    oos_idx = [i for i, r in enumerate(recs) if r["v4_split"] != "train"]
    rng.shuffle(oos_idx)
    half = len(oos_idx) // 2
    cal_set = set(tr_base + oos_idx[:half])
    te_set = set(oos_idx[half:])
    for i in te_set:
        _require(recs[i]["v4_split"] != "train", "Fatal leakage: v4_train entity entered OG6 test set")
    return _eval_og6_on_split(ds, cal_set, te_set, cfg, pair_seed=int(seed) * 1000 + 607)


def eval_og6_canonical_fixed_split(cfg: D425Config) -> dict[str, Any]:
    """
    Single zero-overlap canonical fixed split (`train+val+test -> fresh_test`,
    1,761 strictly unseen fresh Wikidata entities!) complementing the 20 repeated OOS splits.
    """
    ds = load_wikidata_zmath_dataset()
    recs = ds["records"]
    cal_set = {i for i, r in enumerate(recs) if r["v4_split"] != "fresh_test"}
    te_set = {i for i, r in enumerate(recs) if r["v4_split"] == "fresh_test"}
    return _eval_og6_on_split(ds, cal_set, te_set, cfg, pair_seed=42500607)


# ---------------------------------------------------------------------------
# Unified Single-Seed Evaluator (All 6 Rungs + All Invariants)
# ---------------------------------------------------------------------------
def evaluate_single_seed(
    seed: int,
    cfg: D425Config,
    *,
    run_unit_checks: bool = False,
) -> dict[str, Any]:
    t0 = time.perf_counter()
    og1 = eval_og1_nonabelian_role_binding(seed, cfg)
    og2 = eval_og2_depth23_npd_folding(seed, cfg)
    og3 = eval_og3_energy_relaxation_cloze(seed, cfg)
    og4 = eval_og4_online_frozen_bath(seed, cfg)
    og5 = eval_og5_wikitext2_lm(seed, cfg)
    og6 = eval_og6_wikidata_zmath(seed, cfg)

    contrasts = {
        "OG1_NonAbelian_Procrustes_vs_Abelian_U1": round(
            float(og1["intact"]["role3_acc"]) - float(og1["abelian_u1"]["role3_acc"]), 6
        ),
        "OG2_Depth23_NPD_Folded_vs_Unfolded_Flat_Gauge": round(
            float(og2["combined_npd_main_agent_acc"]) - float(og2["combined_flat_main_agent_acc"]), 6
        ),
        "OG3_Bidirectional_EnergyRelax_vs_Greedy_ForwardOnly": round(
            float(og3["intact_relax"]["joint_exact_acc"]) - float(og3["greedy_forward"]["joint_exact_acc"]), 6
        ),
        "OG4_OnlineFrozenBath_Procrustes_vs_Static_NoInsert": round(
            float(og4["intact_online"]["novel_2hop_acc"]) - float(og4["static_no_insert"]["novel_2hop_acc"]), 6
        ),
        "OG5_WikiText2_GaugeNPD_vs_StaticAtlas": round(
            float(og5["static_immediate_atlas"]["nll"]) - float(og5["intact_gauge_npd_relax"]["nll"]), 6
        ),
        "OG6_Wikidata_Zmath_Procrustes_vs_TransE": round(
            float(og6["procrustes_mean_swap_acc"]) - float(og6["transe_mean_swap_acc"]), 6
        ),
    }

    secondary_contrasts = {
        "S1_OG1_SRC_ORC_Disamb_vs_Abelian": round(
            float(og1["intact"]["src_orc_disamb"]) - float(og1["abelian_u1"]["src_orc_disamb"]), 6
        ),
        "S2_OG1_Intact_vs_ShuffledOrder": round(
            float(og1["intact"]["role3_acc"]) - float(og1["shuffled_order"]["role3_acc"]), 6
        ),
        "S3_OG2_Depth3_Only_NPD_vs_Flat": round(
            float(og2["depth3"]["npd_main_agent_acc"]) - float(og2["depth3"]["flat_main_agent_acc"]), 6
        ),
        "S4_OG2_NPD_vs_FirstNoun_PrefixTrap": round(
            float(og2["combined_npd_main_agent_acc"]) - float(og2["combined_first_noun_acc"]), 6
        ),
        "S5_OG3_Relax_vs_IndependentUncoupled": round(
            float(og3["intact_relax"]["joint_exact_acc"]) - float(og3["independent_uncoupled"]["joint_exact_acc"]), 6
        ),
        "S6_OG5_GaugeNPD_MatchedBeta_vs_StaticImm": round(
            float(og5["static_immediate_atlas"]["nll"]) - float(og5["intact_matched_beta"]["nll"]), 6
        ),
        "S7_OG5_Top5_Gain_vs_StaticImm": round(
            float(og5["intact_gauge_npd_relax"]["top5"]) - float(og5["static_immediate_atlas"]["top5"]), 6
        ),
        "S8_OG6_NonCommutative_OrderDisamb_vs_TransE": round(
            float(og6["order_disamb_procrustes"]) - float(og6["order_disamb_transe"]), 6
        ),
        "S9_OG6_Procrustes_Zmath_vs_ZHaar": round(
            float(og6["procrustes_mean_swap_acc"]) - float(og6["haar_mean_swap_acc"]), 6
        ),
    }

    lyap_viol_total = (
        int(og3["invariants"]["lyapunov_violations"])
        + int(og4["invariants"]["lyapunov_violations"])
        + int(og5["invariants"]["lyapunov_violations"])
    )
    lyap_sub_total = (
        int(og3["invariants"]["lyapunov_substeps_checked"])
        + int(og4["invariants"]["lyapunov_substeps_checked"])
        + int(og5["invariants"]["lyapunov_substeps_checked"])
    )
    max_orth_all = max(
        float(og1["invariants"]["nonabelian_orth_err"]),
        float(og1["invariants"]["abelian_orth_err"]),
        float(og2["invariants"]["folded_orth_err"]),
        float(og2["invariants"]["flat_orth_err"]),
        float(og2["invariants"]["max_super_node_orth_err"]),
        float(og3["invariants"]["max_orth_err"]),
        float(og4["invariants"]["max_orth_err"]),
        float(og5["invariants"]["max_orth_err"]),
        float(og6["invariants"]["max_orth_err"]),
    )
    all_cc_monotone = bool(
        og1["invariants"]["cc_monotone_legal"]
        and og2["invariants"]["d0_cc_monotone_legal"]
        and og2["invariants"]["all_cc_monotone_legal"]
        and og3["invariants"]["cc_monotone_legal"]
        and og4["invariants"]["cc_monotone_legal"]
        and og5["invariants"]["cc_monotone_legal"]
    )

    invariants = {
        "lyapunov_violations_total": int(lyap_viol_total),
        "lyapunov_substeps_checked_total": int(lyap_sub_total),
        "max_orth_err_all": float(f"{max_orth_all:.3e}"),
        "abelian_max_commutator_fro": float(og1["invariants"]["abelian_commutator_fro"]),
        "nonabelian_min_commutator_fro": float(og1["invariants"]["nonabelian_commutator_fro"]),
        "all_coherence_capital_monotone": all_cc_monotone,
        "og4_anchor_drift": float(og4["invariants"]["anchor_drift"]),
        "og4_inter_query_drift": float(og4["invariants"]["inter_query_drift"]),
        "og4_prior_forgetting": float(og4["invariants"]["prior_forgetting"]),
        "og4_mdl_telescoping_err": float(og4["invariants"]["mdl_telescoping_err"]),
        "og4_median_insert_ms": float(og4["intact_online"]["median_insert_ms"]),
        "og2_mean_npd_depth_d2": float(og2["depth2"]["mean_npd_depth"]),
        "og2_mean_npd_depth_d3": float(og2["depth3"]["mean_npd_depth"]),
        "og5_npd_folds_triggered": int(og5["invariants"]["npd_folds_triggered"]),
    }

    return {
        "seed": int(seed),
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "invariants": invariants,
        "pillar_invariants": verify_all_organ4_invariants() if run_unit_checks else None,
        "energy_gradcheck": verify_coupled_energy_gradcheck(seed=seed) if run_unit_checks else None,
        "OG1": og1,
        "OG2": og2,
        "OG3": og3,
        "OG4": og4,
        "OG5": og5,
        "OG6": og6,
        "contrasts": contrasts,
        "secondary_contrasts": secondary_contrasts,
    }


# ---------------------------------------------------------------------------
# Exact Nonparametric Inference & Multiplicity Control (m = 6 Holm-Bonferroni)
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
    ok = bool(
        d["n_nz"] == 9
        and d["num"] == bf_extreme
        and d["den"] == 512
        and abs(d["p"] - float(bf_extreme) / 512.0) <= 1e-15
    )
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


def nadeau_bengio_paired_t_p(diffs: np.ndarray, test_frac: float = 0.50) -> float:
    """Nadeau & Bengio (2003) variance-corrected paired-t two-sided p-value for repeated splits."""
    arr = np.asarray(diffs, dtype=np.float64)
    n = len(arr)
    if n < 2:
        return 1.0
    mean = float(np.mean(arr))
    var = float(np.var(arr, ddof=1))
    if var <= 1e-24:
        return 0.0 if abs(mean) > 1e-12 else 1.0
    rho_corr = (1.0 / float(n)) + (test_frac / max(1.0 - test_frac, 1e-12))
    se_nb = math.sqrt(rho_corr * var)
    t_stat = abs(mean) / max(se_nb, 1e-15)
    return float(2.0 * (1.0 - float(student_t.cdf(t_stat, df=n - 1))))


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

    rng_b = np.random.default_rng(20261129)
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
        sign_p = min(1.0, 2.0 * tail)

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
        "exact_wilcoxon_p_two_sided": round(float(wilc["p"]), 8),
        "exact_sign_p_two_sided": round(sign_p, 8),
        "exact_sign_flip_perm_p_two_sided": round(perm_p, 8),
        "loo_min_mean": round(min(loo_means), 6),
        "loo_max_mean": round(max(loo_means), 6),
        "loo_all_same_direction": bool(loo_all_dir),
    }
    if include_nadeau_bengio:
        out["nadeau_bengio_p_two_sided"] = float(nadeau_bengio_paired_t_p(arr, test_frac=0.50))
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
