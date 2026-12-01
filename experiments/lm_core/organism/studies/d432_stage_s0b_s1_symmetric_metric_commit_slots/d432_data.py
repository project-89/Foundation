"""
Strictly Read-Only Frozen Zero-NN Ear/Mouth, WikiText-2 Loader & Exact Rank-r Two-Subspace
Symmetric Mahalanobis Pullback (`W = G^{-1/2}`) Builder (`d432_data.py`).

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy + read-only `zero_nn`):
  - ZERO `scipy` (including zero `scipy.sparse`, zero `scipy.linalg`, zero `scipy.stats`)!
  - ZERO `torch`, `jax`, `tensorflow`, `sklearn`, `mlx`, `autograd`, `optax`, `flax`, `pickle`!
  - ZERO bare `assert` statements (`_require` raises `ValueError` identically under `python3` and `-O`).

Strictly read-only external imports (all cryptographically locked & AST-audited):
  - `d431_data.py`, `d431_body.py` (frozen train-only Ear/Mouth helpers & unmodified legacy Stage S0 comparator)
  - `d430_data.py`, `d425_data.py` (SHA-256-verified WikiText-2 Arrow IPC + Wikidata digests;
    `test_parsed_at_load = false` during `--dev` and `--write-lock`!)
  - `platonic-manifolds/zero_nn/nematic_lohe.py`
  - `platonic-manifolds/zero_nn/causal_nematic.py`
"""
from __future__ import annotations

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

_STUDY_DIR = Path(__file__).resolve().parent
_D431_DIR = _STUDY_DIR.parent / "d431_stage_s0_coherence_capital_body"
_D430_DIR = _STUDY_DIR.parent / "d430_organ4d_theorem_guided_lm"
_D425_DIR = _STUDY_DIR.parent / "d425_organ4_procrustes_gauge_npd"

if str(_D431_DIR) not in sys.path:
    sys.path.append(str(_D431_DIR))

from d431_data import (  # noqa: E402
    EXPECTED_V4_DATASET_SHA256,
    EXPECTED_V4_MANIFOLDS_SHA256,
    EXPECTED_WT2_SHA256,
    FROZEN_DATASET_FILES,
    PLATONIC_ZERO_NN_DIR,
    WIKIDATA_CACHE_DIR,
    WIKITEXT2_DIR,
    _require,
    build_causal_multiscale_context_stream,
    build_centered_semantic_atlas_np,
    build_modified_kn3_archive,
    build_two_subspace_bath_gram,
    file_sha256,
    fill_mkn3_batch,
    fit_train_flat_local_gauge_ops,
    load_wikitext2_fullvocab_dataset,
    row_l2_normalize,
    solve_sparse_directed_coherence_capital_np,
    symmetric_spd_inv_sqrt,
    verify_all_frozen_dataset_digests,
)

# Keep d432 study directory strictly at sys.path[0]
for _other_dir in (str(_D425_DIR), str(_D430_DIR), str(_D431_DIR)):
    if _other_dir in sys.path:
        sys.path.remove(_other_dir)
        sys.path.append(_other_dir)
if str(_STUDY_DIR) in sys.path:
    sys.path.remove(str(_STUDY_DIR))
sys.path.insert(0, str(_STUDY_DIR))

# Exact list of EVERY read-only external Python module imported by d432 (all locked & AST-audited; ZERO scipy!)
EXTERNAL_READONLY_MODULES: dict[str, Path] = {
    "d425_data.py": _D425_DIR / "d425_data.py",
    "d430_data.py": _D430_DIR / "d430_data.py",
    "d431_data.py": _D431_DIR / "d431_data.py",
    "d431_body.py": _D431_DIR / "d431_body.py",
    "platonic_zero_nn/nematic_lohe.py": PLATONIC_ZERO_NN_DIR / "nematic_lohe.py",
    "platonic_zero_nn/causal_nematic.py": PLATONIC_ZERO_NN_DIR / "causal_nematic.py",
}


# ---------------------------------------------------------------------------
# Stage S0B Exact Analytical Rank-r Two-Subspace Symmetric Pullback W = G^{-1/2}
# ---------------------------------------------------------------------------
def build_two_subspace_dom_basis(C_freq: np.ndarray, r_dom: int = 10) -> tuple[np.ndarray, float]:
    """
    Extract exact top-`r_dom` orthonormal dominant-subspace basis `U_dom` (`D x r_dom`) of
    symmetric frequency-weighted bath covariance `C_freq`.
    Returns `(U_dom, orth_err)` with `||U_dom^T U_dom - I_r||_F < 1e-13`.
    """
    Cs = 0.5 * (np.asarray(C_freq, dtype=np.float64) + np.asarray(C_freq, dtype=np.float64).T)
    d = int(Cs.shape[0])
    r = int(r_dom)
    _require(1 <= r < d, f"Invalid r_dom={r} for dim={d}")
    _, evecs = np.linalg.eigh(Cs)
    U_dom = np.ascontiguousarray(evecs[:, -r:], dtype=np.float64)
    orth_err = float(np.linalg.norm(U_dom.T @ U_dom - np.eye(r, dtype=np.float64), ord="fro"))
    _require(orth_err < 1e-11, f"U_dom not orthonormal: err={orth_err:.3e}")
    return U_dom, orth_err


@dataclass(frozen=True)
class SymmetricMetricPullback:
    """
    Exact analytical rank-`r` two-subspace symmetric Mahalanobis pullback `W = G^{-1/2}`:
        G = I + (kappa - 1) U_dom U_dom^T
        W = G^{-1/2} = I + (kappa^{-1/2} - 1) U_dom U_dom^T
    Applied in exact `O(r D)` time with ZERO matrix inversion!

    Supports both:
      - Single-sphere (`n_blocks = 1`, `dim = D`): `x -> normalize(W x)`
      - Product-sphere (`n_blocks = 2`, `dim = 2 * d`, e.g., Probe A `[U/sqrt(2) || W/sqrt(2)]`):
        applies block-specific `(W_1, W_2)` to `(x[:d], x[d:])`, unit-normalizes each block,
        and concatenates `[u_hat / sqrt(2) || w_hat / sqrt(2)]`.
    """

    u_dom_blocks: tuple[np.ndarray, ...]
    kappa: float

    def __post_init__(self) -> None:
        _require(len(self.u_dom_blocks) in (1, 2), f"Expected 1 or 2 pullback blocks, got {len(self.u_dom_blocks)}")
        _require(math.isfinite(float(self.kappa)) and float(self.kappa) >= 1.0, f"kappa must be finite >= 1.0, got {self.kappa}")
        for blk in self.u_dom_blocks:
            arr = np.asarray(blk, dtype=np.float64)
            _require(arr.ndim == 2 and arr.shape[0] >= 2 and 1 <= arr.shape[1] < arr.shape[0], f"Bad U_dom shape: {arr.shape}")

    @property
    def total_dim(self) -> int:
        return sum(int(b.shape[0]) for b in self.u_dom_blocks)

    @property
    def block_dims(self) -> tuple[int, ...]:
        return tuple(int(b.shape[0]) for b in self.u_dom_blocks)

    @property
    def coeff(self) -> float:
        return (1.0 / math.sqrt(float(self.kappa))) - 1.0

    def _apply_block_vec(self, v: np.ndarray, U_dom: np.ndarray, eps: float = 1e-12) -> np.ndarray:
        c = self.coeff
        # Exact O(r D): W v = v + (kappa^{-1/2} - 1) U_dom (U_dom^T v)
        proj = U_dom.T @ v
        wv = v + c * (U_dom @ proj)
        n = float(np.linalg.norm(wv))
        if n <= eps:
            return np.zeros_like(wv)
        return wv / n

    def apply_unit(self, x: np.ndarray, eps: float = 1e-12) -> np.ndarray:
        """Apply exact symmetric `W = G^{-1/2}` pullback in `O(r D)` and project to unit sphere."""
        xv = np.asarray(x, dtype=np.float64).ravel()
        _require(len(xv) == self.total_dim, f"Pullback dim mismatch: {len(xv)} vs {self.total_dim}")
        if len(self.u_dom_blocks) == 1:
            return self._apply_block_vec(xv, self.u_dom_blocks[0], eps=eps)
        d0 = int(self.u_dom_blocks[0].shape[0])
        u_hat = self._apply_block_vec(xv[:d0], self.u_dom_blocks[0], eps=eps)
        w_hat = self._apply_block_vec(xv[d0:], self.u_dom_blocks[1], eps=eps)
        inv_s2 = 1.0 / math.sqrt(2.0)
        out = np.concatenate([u_hat * inv_s2, w_hat * inv_s2])
        n = float(np.linalg.norm(out))
        if n <= eps:
            return np.zeros_like(out)
        return out / n

    def apply_matrix_block(self, X: np.ndarray, block_idx: int = 0) -> np.ndarray:
        """Exact `O(N r D)` batch pullback for matrix rows living in block `block_idx`."""
        U_dom = self.u_dom_blocks[int(block_idx)]
        Xa = np.asarray(X, dtype=np.float64)
        proj = Xa @ U_dom
        return row_l2_normalize(Xa + self.coeff * (proj @ U_dom.T))

    def verify_algebraic_identities(self) -> dict[str, float]:
        """Verify `||W^2 G - I||_F`, `||W - W^T||_F`, and `||U_dom^T U_dom - I||_F` across all blocks."""
        max_id_err = 0.0
        max_sym_err = 0.0
        max_orth_err = 0.0
        c = self.coeff
        km1 = float(self.kappa) - 1.0
        for U_dom in self.u_dom_blocks:
            d, r = int(U_dom.shape[0]), int(U_dom.shape[1])
            I_d = np.eye(d, dtype=np.float64)
            P_dom = U_dom @ U_dom.T
            G = I_d + km1 * P_dom
            W = I_d + c * P_dom
            id_err = float(np.linalg.norm((W @ W) @ G - I_d, ord="fro"))
            sym_err = float(np.linalg.norm(W - W.T, ord="fro"))
            orth_err = float(np.linalg.norm(U_dom.T @ U_dom - np.eye(r, dtype=np.float64), ord="fro"))
            if id_err > max_id_err:
                max_id_err = id_err
            if sym_err > max_sym_err:
                max_sym_err = sym_err
            if orth_err > max_orth_err:
                max_orth_err = orth_err
        return {
            "w_inv_sqrt_identity_err": float(max_id_err),
            "w_symmetry_err": float(max_sym_err),
            "u_dom_orth_err": float(max_orth_err),
        }


# ---------------------------------------------------------------------------
# Frozen Train-Only Zero-NN Ear/Mouth Bundle (Built Once Per Process!)
# ---------------------------------------------------------------------------
# IMPORTANT: Kept strictly inside `d432_data` so isolated `Probe E` subprocess
# verifies `_FROZEN_EAR_MOUTH_CACHE == {}` (0 language artifacts loaded!).
_FROZEN_EAR_MOUTH_CACHE: dict[tuple[int, int, int, int, float, int], dict[str, Any]] = {}


def get_frozen_wt2_ear_mouth(
    *,
    min_count: int = 2,
    dim_total: int = 128,
    cc_steps: int = 35,
    r_dom: int = 10,
    kappa: float = 1.8,
    atlas_seed: int = 431000,
) -> dict[str, Any]:
    """
    Build and freeze the removable Zero-NN Language Ear/Mouth strictly on WikiText-2 `train`
    (`include_test = False` — NEVER parses `wikitext-test.arrow`!).

    Uses identical `atlas_seed = 431000` to Stage S0 (`d431`) so every Stage `S0B`/`S1` comparison
    against `d431` is 100% apples-to-apples with ZERO Ear/Mouth confound.
    All returned arrays are marked read-only (`write=False`).
    """
    cache_key = (int(min_count), int(dim_total), int(cc_steps), int(r_dom), float(kappa), int(atlas_seed))
    if cache_key in _FROZEN_EAR_MOUTH_CACHE:
        return _FROZEN_EAR_MOUTH_CACHE[cache_key]

    t0 = time.perf_counter()
    wt = load_wikitext2_fullvocab_dataset(min_count=int(min_count), include_test=False)
    V = int(wt["vocab_size_total"])
    V_in = int(wt["vocab_size_words"])
    tr_arts = wt["train_articles"]

    mkn, uni_counts = build_modified_kn3_archive(tr_arts, V)

    u_all = np.concatenate([a[:-1] for a in tr_arts if len(a) >= 2]).astype(np.int64)
    v_all = np.concatenate([a[1:] for a in tr_arts if len(a) >= 2]).astype(np.int64)
    keys = u_all * V + v_all
    uk, cnts = np.unique(keys, return_counts=True)
    rows = (uk // V).astype(np.int64)
    cols = (uk % V).astype(np.int64)
    tot = float(len(u_all))
    rs = np.bincount(u_all, minlength=V).astype(np.float64)
    cs = np.bincount(v_all, minlength=V).astype(np.float64)
    pmi = np.log(np.maximum(cnts.astype(np.float64) * tot / np.maximum(rs[rows] * cs[cols], 1e-12), 1e-12))
    keep = pmi > 0.0
    rows_p, cols_p, vals_p = rows[keep], cols[keep], pmi[keep]

    t_cc0 = time.perf_counter()
    bath = solve_sparse_directed_coherence_capital_np(
        rows_p,
        cols_p,
        vals_p,
        vocab_size=V,
        dim=int(dim_total),
        p=0.5,
        steps=int(cc_steps),
        inner_steps=2,
        seed=int(atlas_seed),
        dtype=np.float32,
    )
    cc_build_s = time.perf_counter() - t_cc0
    _require(bool(bath.monotone_legal), "Frozen Zero-NN Ear/Mouth Coherence Capital failed monotone_legal!")

    U_out = bath.U_out
    W_in = bath.W_in
    W_sem, sif_w = build_centered_semantic_atlas_np(W_in, uni_counts, sif_a=1e-3, center=True)
    log_uni = np.log((uni_counts.astype(np.float64) + 1.0) / float(uni_counts.sum() + V))
    log_uni.setflags(write=False)
    p_tok = uni_counts.astype(np.float64) / max(float(uni_counts.sum()), 1.0)
    p_tok.setflags(write=False)

    # Wave 14-A / Stage S0B exact analytical rank-r two-subspace symmetric pullback W = G^{-1/2}
    #   - C_freq_u = cov(U_out) -> U_dom_u_space whitens direct U_out cues (S1-2, Probe B, Probe D, Probe A Pw_raw/W_in)
    #   - C_freq_w = cov(W_in)  -> U_dom_w_space whitens W_in-sum cues (Probe A Pu_raw/U_out)
    C_freq_u = (U_out.T * p_tok[None, :]) @ U_out
    C_freq_w = (W_in.T * p_tok[None, :]) @ W_in

    U_dom_for_W_in_sums, orth_w = build_two_subspace_dom_basis(C_freq_w, r_dom=int(r_dom))
    U_dom_for_U_out_cues, orth_u = build_two_subspace_dom_basis(C_freq_u, r_dom=int(r_dom))
    U_dom_for_W_in_sums.setflags(write=False)
    U_dom_for_U_out_cues.setflags(write=False)

    pullback_u_cue = SymmetricMetricPullback(u_dom_blocks=(U_dom_for_U_out_cues,), kappa=float(kappa))
    pullback_probe_a = SymmetricMetricPullback(
        u_dom_blocks=(U_dom_for_W_in_sums, U_dom_for_U_out_cues),
        kappa=float(kappa),
    )
    pb_id = pullback_probe_a.verify_algebraic_identities()

    # Cross-check exact rank-r formula against full eigh W = G^{-1/2}
    G_u, _ = build_two_subspace_bath_gram(C_freq_w, r_dom=int(r_dom), kappa=float(kappa))
    G_w, _ = build_two_subspace_bath_gram(C_freq_u, r_dom=int(r_dom), kappa=float(kappa))
    W_u, cond_u, id_err_u = symmetric_spd_inv_sqrt(G_u)
    W_w, cond_w, id_err_w = symmetric_spd_inv_sqrt(G_w)
    W_u.setflags(write=False)
    W_w.setflags(write=False)

    c_r = (1.0 / math.sqrt(float(kappa))) - 1.0
    W_u_rankr = np.eye(U_out.shape[1], dtype=np.float64) + c_r * (U_dom_for_W_in_sums @ U_dom_for_W_in_sums.T)
    W_w_rankr = np.eye(W_in.shape[1], dtype=np.float64) + c_r * (U_dom_for_U_out_cues @ U_dom_for_U_out_cues.T)
    rankr_vs_eigh_err = max(
        float(np.linalg.norm(W_u_rankr - W_u, ord="fro")),
        float(np.linalg.norm(W_w_rankr - W_w, ord="fro")),
    )
    _require(rankr_vs_eigh_err < 1e-11, f"Rank-r pullback disagreed with eigh: {rankr_vs_eigh_err:.3e}")

    U_bath_sym = pullback_probe_a.apply_matrix_block(U_out, block_idx=0)
    W_bath_sym = pullback_probe_a.apply_matrix_block(W_in, block_idx=1)
    U_bath_sym.setflags(write=False)
    W_bath_sym.setflags(write=False)

    # Train-only local gauge operators R_flat_val (K_op=512, lam_val=2.0, closed-form SVD!)
    tr_ctx = build_causal_multiscale_context_stream(
        tr_arts, U_out, W_sem, sif_w,
        rho_long=0.88, gamma_prev1=0.55, gamma_long=0.45, lam_sem=0.96, collect_caches=False,
    )
    R_flat_val, r_flat_orth_err = fit_train_flat_local_gauge_ops(
        tr_ctx["c_ctx"], tr_ctx["w_cur"], tr_ctx["w_nxt"], W_in,
        k_ops=512, lam_glob=25.0, lam_val=2.0, min_count=40,
    )

    # Curated real English concept-association pairs (strictly train-only, high-PMI content pairs)
    best_partner: dict[int, tuple[float, int]] = {}
    for w1, w2, pv, cnt_v in zip(rows_p.tolist(), cols_p.tolist(), vals_p.tolist(), cnts[keep].tolist()):
        if w1 == w2 or w1 >= V_in or w2 >= V_in or w2 < 100:
            continue
        if cnt_v < 2 or not (bath.has_out[w1] and bath.has_in[w2]):
            continue
        score = float(pv) * math.log1p(float(cnt_v))
        prev = best_partner.get(w1)
        if prev is None or score > prev[0]:
            best_partner[w1] = (score, int(w2))

    content_pairs: list[tuple[int, int]] = [
        (int(w1), int(best_partner[w1][1]))
        for w1 in sorted(best_partner.keys())
        if 100 <= w1 < V_in
    ]
    hub_pairs: list[tuple[int, int]] = [
        (int(w1), int(best_partner[w1][1]))
        for w1 in sorted(best_partner.keys())
        if 15 <= w1 < 400
    ]
    rare_pairs: list[tuple[int, int]] = [
        (int(w1), int(best_partner[w1][1]))
        for w1 in sorted(best_partner.keys())
        if 2000 <= w1 < 16000
    ]
    _require(len(content_pairs) >= 4000, f"Too few content concept pairs: {len(content_pairs)}")
    _require(len(hub_pairs) >= 200 and len(rare_pairs) >= 2000, f"Too few hub/rare pairs: {len(hub_pairs)}, {len(rare_pairs)}")

    w2i = wt["w2i"]
    probe_c_entity_pool = [
        w_id for w_id in range(250, min(3500, V_in))
        if bath.has_out[w_id] and bath.has_in[w_id] and wt["vocab"][w_id].isalpha() and len(wt["vocab"][w_id]) >= 4
    ]
    _require(len(probe_c_entity_pool) >= 500, f"Too few Probe C entity words: {len(probe_c_entity_pool)}")

    bundle = {
        "vocab": wt["vocab"],
        "w2i": w2i,
        "vocab_size_total": V,
        "vocab_size_words": V_in,
        "unk_id": int(wt["unk_id"]),
        "train_hapax_set": wt["train_hapax_set"],
        "mkn": mkn,
        "uni_counts": uni_counts,
        "p_tok": p_tok,
        "log_uni": log_uni,
        "sif_w": sif_w,
        "bath": bath,
        "U_out": U_out,
        "W_in": W_in,
        "W_sem": W_sem,
        "W_u": W_u,
        "W_w": W_w,
        "U_dom_for_W_in_sums": U_dom_for_W_in_sums,
        "U_dom_for_U_out_cues": U_dom_for_U_out_cues,
        "pullback_u_cue": pullback_u_cue,
        "pullback_probe_a": pullback_probe_a,
        "U_bath_sym": U_bath_sym,
        "W_bath_sym": W_bath_sym,
        "sym_mahal_meta": {
            "r_dom": int(r_dom),
            "kappa": float(kappa),
            "cond_u": round(float(cond_u), 4),
            "cond_w": round(float(cond_w), 4),
            "w_inv_sqrt_identity_err": float(f"{max(id_err_u, id_err_w, pb_id['w_inv_sqrt_identity_err']):.3e}"),
            "rankr_vs_eigh_fro_err": float(f"{rankr_vs_eigh_err:.3e}"),
            "u_dom_orth_err": float(f"{max(orth_u, orth_w, pb_id['u_dom_orth_err']):.3e}"),
        },
        "R_flat_val": R_flat_val,
        "r_flat_orth_err": float(r_flat_orth_err),
        "content_pairs": content_pairs,
        "hub_pairs": hub_pairs,
        "rare_pairs": rare_pairs,
        "probe_c_entity_pool": probe_c_entity_pool,
        "atlas_build_s": round(time.perf_counter() - t0, 3),
        "cc_build_s": round(cc_build_s, 3),
    }
    _FROZEN_EAR_MOUTH_CACHE[cache_key] = bundle
    return bundle


__all__ = [
    "EXPECTED_V4_DATASET_SHA256",
    "EXPECTED_V4_MANIFOLDS_SHA256",
    "EXPECTED_WT2_SHA256",
    "EXTERNAL_READONLY_MODULES",
    "FROZEN_DATASET_FILES",
    "PLATONIC_ZERO_NN_DIR",
    "SymmetricMetricPullback",
    "WIKIDATA_CACHE_DIR",
    "WIKITEXT2_DIR",
    "_FROZEN_EAR_MOUTH_CACHE",
    "_require",
    "build_causal_multiscale_context_stream",
    "build_two_subspace_dom_basis",
    "file_sha256",
    "fill_mkn3_batch",
    "get_frozen_wt2_ear_mouth",
    "load_wikitext2_fullvocab_dataset",
    "row_l2_normalize",
    "verify_all_frozen_dataset_digests",
]
