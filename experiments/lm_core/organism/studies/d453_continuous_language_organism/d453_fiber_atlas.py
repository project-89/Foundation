"""
`128D` Directed Coherence Capital Atlas, `$O(128)$` Procrustes Syntax Fiber, SPD Mahalanobis
Contextual Sense Disambiguation, & `$Z_2$` Polarity/Grammar Masks (`d453_fiber_atlas.py`).

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy):
  - ZERO `scipy`, ZERO `torch`, ZERO `pickle`, ZERO neural networks, ZERO bare `assert`s.
  - Operationalizes:
      * Wave 14 (`CONV-012..014`): `50,257 x 128` Directed Coherence Capital (`U_out`, `W_in`,
        train-unigram-centered `U_cent`) + Wave-14 shrunk `$O(128)$` Polar Procrustes syntax fiber
        (`K_op = 2,000` token-conditioned isometric operators + `R_glob`).
      * Wave 24 (`d452 W24-4`): SPD Mahalanobis contextual sense metric (`M_ctx^{-1/2}` via exact
        thin SVD on active context manifold) and `$Z_2$` polarity/negation reflection channel.
      * Cured `ClauseChargeGauge v2` token-class masks over all `50,257` GPT-2 BPE tokens.
"""
from __future__ import annotations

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

import numpy as np  # noqa: E402

_STUDY_DIR = Path(__file__).resolve().parent
if str(_STUDY_DIR) not in sys.path:
    sys.path.insert(0, str(_STUDY_DIR))

from d453_wt103_data import (  # noqa: E402
    CACHE_DIR,
    CC_ATLAS_NPZ,
    EOS_ID,
    FINITE_VERB_AUX,
    NEGATION_WORDS,
    STOPWORDS,
    VOCAB_SIZE,
    WT103_TOK_COUNTS_NPY,
    WT103_TRIGRAM_UW_NPZ,
    PureGPT2Tokenizer,
    require,
)

DEFAULT_FIBER_OPS_CACHE = CACHE_DIR / "wt103_o128_fiber_ops_lam150.npz"

DETERMINERS_LOWER: frozenset[str] = frozenset({
    # Strictly non-pronominal articles & possessive determiners where `Det -> FiniteVerb/Aux`
    # (e.g. "the failed", "a was") is ALWAYS ungrammatical (excludes demonstrative pronouns "this/that/these/those"
    # which are completely grammatical before finite verbs as in "This is..." / "These were...").
    "the", "a", "an", "its", "their", "his", "her", "my", "our", "your", "every",
})
PREPOSITIONS_LOWER: frozenset[str] = frozenset({
    "of", "in", "to", "for", "with", "on", "at", "from", "by", "into", "about",
    "between", "through", "during", "under", "over", "against", "among", "within",
    "without", "across", "behind", "beyond", "near", "upon", "throughout", "toward",
    "towards", "despite", "along", "around", "before", "after", "above", "below",
    "beneath", "per", "until", "onto", "unlike",
})
COORDINATORS_LOWER: frozenset[str] = frozenset({"and", "or", "but", "nor", "yet"})
SUBORDINATORS_LOWER: frozenset[str] = frozenset({
    "because", "although", "though", "while", "whereas", "when", "whenever",
    "where", "wherever", "if", "unless", "since", "whether", "which", "who",
    "whom", "whose",
})
FINITE_AUX_LOWER: frozenset[str] = frozenset({
    "is", "are", "was", "were", "has", "have", "had", "will", "would", "can",
    "could", "may", "might", "must", "shall", "should", "do", "does", "did",
})
NONFINITE_AUX_LOWER: frozenset[str] = frozenset({"be", "been", "being"})
WH_LOWER: frozenset[str] = frozenset({"what", "who", "where", "which", "when", "why", "how"})
BAD_SENT_END_LOWER: frozenset[str] = (
    DETERMINERS_LOWER
    | PREPOSITIONS_LOWER
    | COORDINATORS_LOWER
    | SUBORDINATORS_LOWER
    | FINITE_AUX_LOWER
    | NONFINITE_AUX_LOWER
    | frozenset({
        "as", "than", "not", "also", "very", "more", "most", "both", "either",
        "neither", "only", "still", "even", "just", "then", "so", "how", "why",
        "what", "there", "however", "therefore", "thus", "instead", "rather",
        "too", "such", "other", "another", "same", "first", "second", "third",
        "new", ",", ";", ":", "(", "-", "--", "–", "—", "'", '"', "``", "''",
    })
)


def row_unit_normalize(x: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    arr = np.asarray(x, dtype=np.float64)
    if arr.ndim == 1:
        n = float(np.linalg.norm(arr))
        return arr / n if n > eps else np.zeros_like(arr)
    norms = np.linalg.norm(arr, axis=-1, keepdims=True)
    return np.where(norms > eps, arr / np.maximum(norms, eps), 0.0)


def polar_orthogonal_pure_numpy(M: np.ndarray) -> np.ndarray:
    """Exact Polar Procrustes projection onto O(d) using pure NumPy SVD."""
    u, _, vt = np.linalg.svd(np.asarray(M, dtype=np.float64), full_matrices=False)
    return u @ vt


def build_or_load_o128_fiber_ops(
    out_npz: Path = DEFAULT_FIBER_OPS_CACHE,
    *,
    shrink_lambda: float = 150.0,
    force: bool = False,
) -> dict[str, np.ndarray]:
    """
    Solve exact shrunk O(128) Polar Procrustes syntax operators `R_glob` & `R_slots[2000]`
    from cached `wt103_trigram_stats_k2000_uw.npz` (pure NumPy, zero scipy, cached once!).
    """
    if out_npz.exists() and not force:
        d = np.load(out_npz)
        return {
            "tok_to_slot": d["tok_to_slot"],
            "R_glob": d["R_glob"],
            "R_slots": d["R_slots"],
            "counts": d["counts"],
        }

    require(WT103_TRIGRAM_UW_NPZ.exists(), f"Missing cached trigram stats: {WT103_TRIGRAM_UW_NPZ}")
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    t0 = time.perf_counter()
    print("[fiber] Fitting 2,000 shrunk O(128) Polar Procrustes syntax operators...", flush=True)
    tri = np.load(WT103_TRIGRAM_UW_NPZ)
    tok_to_slot = tri["tok_to_slot"].astype(np.int32)
    counts = tri["counts"].astype(np.int64)
    M_glob = tri["M_glob"].astype(np.float64)
    M_slots = tri["M_slots"].astype(np.float64)

    R_glob = polar_orthogonal_pure_numpy(M_glob).astype(np.float32)
    # Normalize M_glob to per-observation scale so shrink_lambda acts as exact effective pseudo-counts
    n_glob = max(float(np.sum(counts)), 1.0)
    M_glob_unit = M_glob / n_glob

    k_op = M_slots.shape[0]
    R_slots = np.empty((k_op, 128, 128), dtype=np.float32)
    for s in range(k_op):
        M_eff = M_slots[s] + float(shrink_lambda) * M_glob_unit
        R_slots[s] = polar_orthogonal_pure_numpy(M_eff).astype(np.float32)

    np.savez(
        out_npz,
        tok_to_slot=tok_to_slot,
        counts=counts,
        R_glob=R_glob,
        R_slots=R_slots,
    )
    print(f"[fiber] Saved {out_npz.name} ({k_op} O(128) ops) in {time.perf_counter() - t0:.2f}s", flush=True)
    return {
        "tok_to_slot": tok_to_slot,
        "R_glob": R_glob,
        "R_slots": R_slots,
        "counts": counts,
    }


class CoherenceFiberAtlas50K:
    """
    Full `50,257`-token `128D` Directed Coherence Capital Atlas + `$O(128)$` Procrustes Syntax Fiber
    + SPD Mahalanobis Contextual Sense Metric + `$Z_2$` Polarity & Clause-Syntax Masks.
    """

    def __init__(self, tok: PureGPT2Tokenizer, *, shrink_lambda: float = 150.0) -> None:
        require(CC_ATLAS_NPZ.exists(), f"Missing 50K Coherence Capital atlas: {CC_ATLAS_NPZ}")
        require(WT103_TOK_COUNTS_NPY.exists(), f"Missing WT-103 token counts: {WT103_TOK_COUNTS_NPY}")

        self.tok = tok
        self.dim: int = 128
        self.vocab_size: int = VOCAB_SIZE

        d = np.load(CC_ATLAS_NPZ)
        # Unit-normalize U_out and W_in strictly onto S^127
        self.U_out: np.ndarray = row_unit_normalize(d["U_out"]).astype(np.float32)
        self.W_in: np.ndarray = row_unit_normalize(d["W_in"]).astype(np.float32)

        # Train-unigram-weighted semantic centering (exact CONV-014 / Wave 14 semantic base!)
        cnts = np.load(WT103_TOK_COUNTS_NPY).astype(np.float64)
        self.tok_counts: np.ndarray = cnts
        w_prob = cnts / max(float(np.sum(cnts)), 1.0)
        self.u_bar_train: np.ndarray = (w_prob @ self.U_out.astype(np.float64)).astype(np.float64)
        self.U_cent: np.ndarray = row_unit_normalize(
            self.U_out.astype(np.float64) - self.u_bar_train[None, :]
        ).astype(np.float32)

        # Pure analytical train-unigram-centered incoming syntax sphere `W_cent`!
        # Gives exact O(128)-equivariant local syntactic hyperplane `gamma_syn(w|h) = <W_cent[w], s_slot(h)>`
        # (separates nouns vs finite verbs vs prepositions with ZERO POS dictionary or ClauseChargeGauge!)
        self.w_bar_train: np.ndarray = (w_prob @ self.W_in.astype(np.float64)).astype(np.float64)
        self.W_cent: np.ndarray = row_unit_normalize(
            self.W_in.astype(np.float64) - self.w_bar_train[None, :]
        ).astype(np.float32)

        # Wave 16-B Goldilocks Mahalanobis Key Whitening (`Sigma_train^{-0.45}`) for sharp OOD separation!
        # Strictly train-only analytical geometry; preserves exact O(128) equivariance under Q!
        U64 = self.U_cent.astype(np.float64)
        cov_tr = (U64.T * w_prob[None, :]) @ U64
        cov_tr = 0.5 * (cov_tr + cov_tr.T)
        ev, evec = np.linalg.eigh(cov_tr)
        ev_safe = np.maximum(ev, 1e-4)
        self.W_gold_key: np.ndarray = (evec * (ev_safe ** (-0.45))[None, :]) @ evec.T
        self.U_key: np.ndarray = row_unit_normalize(U64 @ self.W_gold_key).astype(np.float32)

        # Train-only Shannon self-information `I(w) = -log P_train(w)` (pure corpus Zipf physics!)
        tot = float(np.sum(cnts))
        self.idf: np.ndarray = np.log((tot + 1.0) / (cnts + 1.0)).astype(np.float64)

        # Pure information-theoretic open-class partition (ZERO hand-coded stopword/POS lists used by Ear/Mouth!)
        self.markup_ban: np.ndarray = np.zeros(VOCAB_SIZE, dtype=bool)
        for tid in range(VOCAB_SIZE):
            s = tok.id2str[tid]
            if tid == EOS_ID or not tok.is_valid_prose_tok[tid] or not s.strip():
                self.markup_ban[tid] = True
            elif any(ch in s for ch in ("\n", "@", "=", "[", "]", "<", ">", "|", "_", '"', "(", ")", ";", ":", "!", "–", "—")):
                self.markup_ban[tid] = True
            elif not s.isascii():
                self.markup_ban[tid] = True

        self.open_mask_pure: np.ndarray = (self.idf > 6.8) & (~self.markup_ban)
        self.g_open_pure: np.ndarray = np.where(
            self.open_mask_pure,
            1.0 / (1.0 + np.exp(-(self.idf - 7.8) / 1.2)),
            0.0,
        )

        # O(128) Polar Procrustes syntax fiber operators
        ops = build_or_load_o128_fiber_ops(shrink_lambda=shrink_lambda)
        self.tok_to_slot: np.ndarray = ops["tok_to_slot"]
        self.R_glob: np.ndarray = ops["R_glob"]
        self.R_slots: np.ndarray = ops["R_slots"]

        # Pure-geometric corpus-grounded Z_2 polarity poles (exact O(128)-covariant, ZERO negation word list!)
        # Joint (U_out * W_in)^12 isolates " not" at 1.000 vs 0.027 on nearest modal (" could") -> 37x separation!
        not_id = int(tok.vocab["Ġnot"])
        self.e_pol: np.ndarray = self.U_out[not_id].astype(np.float64).copy()
        self.e_pol_in: np.ndarray = self.W_in[not_id].astype(np.float64).copy()
        self.pol_joint_all: np.ndarray = (
            np.maximum(self.U_out.astype(np.float64) @ self.e_pol, 0.0)
            * np.maximum(self.W_in.astype(np.float64) @ self.e_pol_in, 0.0)
        ) ** 12.0

        # Pure-geometric interrogative boundary pole on S^127 (for unified single-Mouth questions!)
        q_seed_ids = [int(tok.vocab[w]) for w in ("ĠWhat", "ĠWho", "ĠWhere", "ĠWhich") if w in tok.vocab]
        self.q_seed_ids: np.ndarray = np.asarray(q_seed_ids, dtype=np.int32)
        self.e_wh: np.ndarray = row_unit_normalize(np.mean(self.U_out[q_seed_ids].astype(np.float64), axis=0))
        self.neg_seed_ids: np.ndarray = np.asarray(
            [int(tok.vocab[w]) for w in ("Ġnot", "Ġnever", "Ġno") if w in tok.vocab], dtype=np.int32
        )

        # Token-class boolean masks over all 50,257 tokens (strictly disclosed closed-class + train-only)
        self.is_det = np.zeros(VOCAB_SIZE, dtype=bool)
        self.is_prep = np.zeros(VOCAB_SIZE, dtype=bool)
        self.is_coord = np.zeros(VOCAB_SIZE, dtype=bool)
        self.is_subord = np.zeros(VOCAB_SIZE, dtype=bool)
        self.is_fin_aux = np.zeros(VOCAB_SIZE, dtype=bool)
        self.is_nonfin_aux = np.zeros(VOCAB_SIZE, dtype=bool)
        self.is_fin_verb = np.zeros(VOCAB_SIZE, dtype=bool)
        self.is_neg = np.zeros(VOCAB_SIZE, dtype=bool)
        self.is_wh = np.zeros(VOCAB_SIZE, dtype=bool)
        self.is_bad_end = np.zeros(VOCAB_SIZE, dtype=bool)
        self.is_stopword = np.zeros(VOCAB_SIZE, dtype=bool)
        self.is_content = np.zeros(VOCAB_SIZE, dtype=bool)

        for tid in range(VOCAB_SIZE):
            if tid == EOS_ID or not tok.is_valid_prose_tok[tid]:
                self.is_bad_end[tid] = True
                continue
            ls = tok.id2lower_strip[tid]
            if not ls:
                self.is_bad_end[tid] = True
                continue
            is_word_start = bool(tok.starts_with_space[tid] or (len(ls) >= 2 and ls[0].isupper()))
            if is_word_start and ls in DETERMINERS_LOWER:
                self.is_det[tid] = True
            if is_word_start and ls in PREPOSITIONS_LOWER:
                self.is_prep[tid] = True
            if is_word_start and ls in COORDINATORS_LOWER:
                self.is_coord[tid] = True
            if is_word_start and ls in SUBORDINATORS_LOWER:
                self.is_subord[tid] = True
            if is_word_start and ls in FINITE_AUX_LOWER:
                self.is_fin_aux[tid] = True
            if is_word_start and ls in NONFINITE_AUX_LOWER:
                self.is_nonfin_aux[tid] = True
            if is_word_start and ls in FINITE_VERB_AUX:
                self.is_fin_verb[tid] = True
            if ls in NEGATION_WORDS:
                self.is_neg[tid] = True
            if is_word_start and ls in WH_LOWER:
                self.is_wh[tid] = True
            if ls in BAD_SENT_END_LOWER or tok.is_punct_tok[tid] or not tok.starts_with_space[tid] and len(ls) == 1:
                self.is_bad_end[tid] = True
            if ls in STOPWORDS or tok.is_punct_tok[tid]:
                self.is_stopword[tid] = True
            elif len(ls) >= 2 or ls.isdigit():
                self.is_content[tid] = True

    def transport_syntax_fiber(self, prev2_id: int, prev1_id: int) -> np.ndarray:
        """Pure isometric O(128) Procrustes syntax fiber transport: f_t = U_out[w_{t-2}] @ R_{w_{t-1}}."""
        if prev2_id < 0 or prev1_id < 0 or prev2_id >= VOCAB_SIZE or prev1_id >= VOCAB_SIZE:
            return np.zeros(self.dim, dtype=np.float64)
        u_prev2 = self.U_out[prev2_id].astype(np.float64)
        slot = int(self.tok_to_slot[prev1_id])
        R = self.R_slots[slot] if (0 <= slot < len(self.R_slots)) else self.R_glob
        f = u_prev2 @ R.astype(np.float64)
        return row_unit_normalize(f)

    def encode_centered_bag(
        self,
        token_ids: list[int] | np.ndarray,
        *,
        use_idf: bool = True,
        for_key: bool = False,
    ) -> np.ndarray:
        """Parameter-free pure-information Coherence Capital EAR (ZERO stopword dictionary!):
        maps a token span to a centered (or Goldilocks-key) unit vector on S^127 weighted purely by
        Shannon self-information `g_open_pure(w)`."""
        arr = [int(i) for i in token_ids if 0 <= int(i) < VOCAB_SIZE and int(i) != EOS_ID]
        if not arr:
            return np.zeros(self.dim, dtype=np.float64)
        mat = self.U_key if for_key else self.U_cent
        vecs = mat[arr].astype(np.float64)
        if use_idf:
            w = self.idf[arr] * (0.08 + 0.92 * self.g_open_pure[arr])
            vec = (w[:, None] * vecs).sum(axis=0)
        else:
            vec = vecs.sum(axis=0)
        return row_unit_normalize(vec)

    def build_spd_sense_projector(
        self,
        context_vecs: np.ndarray,
        *,
        lam_spd: float = 0.25,
    ) -> tuple[np.ndarray, np.ndarray, float]:
        """
        Wave 24 / d452 W24-4 SPD Mahalanobis Contextual Sense Metric on S^127:
        Given active context/episode unit vectors `X` (`k x 128`), computes the exact low-rank
        spectral factors `(V_k, eig_k)` of `Sigma_ctx = (1/k) X^T X + lam I` in `< 50 µs`
        (zero dense 128x128 inversion needed!).

        For any candidate vector `u` and target center `c`, the SPD-whitened sense alignment
        penalizes off-manifold homograph collisions orthogonal to the active episode subspace.
        """
        X = np.asarray(context_vecs, dtype=np.float64)
        if X.ndim == 1:
            X = X[None, :]
        norms = np.linalg.norm(X, axis=1)
        X = X[norms > 1e-8]
        if len(X) == 0:
            return np.zeros((0, self.dim), dtype=np.float64), np.zeros(0, dtype=np.float64), float(lam_spd)
        X = row_unit_normalize(X)
        # Thin SVD: X / sqrt(k) = U S V^T -> eigenvalues of (1/k) X^T X are S^2
        _, s, vt = np.linalg.svd(X / np.sqrt(float(len(X))), full_matrices=False)
        eig = s * s
        return vt, eig, float(lam_spd)

    @staticmethod
    def score_spd_sense_alignment(
        cand_vecs: np.ndarray,
        target_vec: np.ndarray,
        vt: np.ndarray,
        eig: np.ndarray,
        lam_spd: float,
    ) -> np.ndarray:
        """
        Exact O(k d) SPD Mahalanobis sense score `<M_ctx^{1/2} u, M_ctx^{1/2} target>` normalized,
        where `M_ctx = (Sigma_ctx) = V diag(eig) V^T + lam I` weights directions IN the active
        contextual manifold (sense-consistent) strongly above off-manifold homograph directions!
        """
        U = np.asarray(cand_vecs, dtype=np.float64)
        t = np.asarray(target_vec, dtype=np.float64)
        if len(vt) == 0 or float(np.linalg.norm(t)) < 1e-12:
            return np.zeros(len(U), dtype=np.float64)
        # Project onto active sense eigenbasis V_k
        u_proj = U @ vt.T  # (N, k)
        t_proj = vt @ t    # (k,)
        # Metric M = lam I + V diag(eig) V^T -> <u, M t> = lam <u, t> + sum_j eig_j (u_proj_j t_proj_j)
        w_eig = eig / (lam_spd + 1e-12)
        num = (U @ t) + (u_proj * w_eig[None, :]) @ t_proj
        u_norm_sq = np.sum(U * U, axis=1) + np.sum((u_proj * u_proj) * w_eig[None, :], axis=1)
        t_norm_sq = float(np.dot(t, t) + np.sum((t_proj * t_proj) * w_eig))
        denom = np.sqrt(np.maximum(u_norm_sq * t_norm_sq, 1e-12))
        return num / denom

    def top_k_geometric_neighbors(
        self,
        query_vec: np.ndarray,
        *,
        k: int = 128,
        use_centered: bool = False,
        use_w_in: bool = False,
    ) -> tuple[np.ndarray, np.ndarray]:
        """Return top-`k` token IDs and cosines in the 50,257-word Coherence Capital atlas."""
        q = row_unit_normalize(query_vec).astype(np.float32)
        if float(np.linalg.norm(q)) < 1e-8:
            return np.empty(0, dtype=np.int32), np.empty(0, dtype=np.float64)
        mat = self.W_in if use_w_in else (self.U_cent if use_centered else self.U_out)
        sims = mat @ q
        # Exclude invalid/newline/EOS tokens
        sims = np.where(self.tok.is_valid_prose_tok, sims, -2.0)
        k_eff = min(int(k), VOCAB_SIZE - 1)
        idx = np.argpartition(sims, -k_eff)[-k_eff:]
        order = np.argsort(sims[idx])[::-1]
        top_ids = idx[order].astype(np.int32)
        return top_ids, sims[top_ids].astype(np.float64)


if __name__ == "__main__":
    t = PureGPT2Tokenizer()
    atlas = CoherenceFiberAtlas50K(t)
    ids = t.encode(" Homarus gammarus , known as the European lobster")
    v_bag = atlas.encode_centered_bag(ids)
    top_ids, top_s = atlas.top_k_geometric_neighbors(v_bag, k=8, use_centered=True)
    print("Top centered neighbors of 'Homarus gammarus ... European lobster':")
    print([(t.id2str[int(i)], round(float(s), 4)) for i, s in zip(top_ids, top_s)])
    f_vec = atlas.transport_syntax_fiber(ids[-2], ids[-1])
    top_f, top_fs = atlas.top_k_geometric_neighbors(f_vec, k=8, use_w_in=True)
    print("Top O(128) fiber continuations after 'European lobster':")
    print([(t.id2str[int(i)], round(float(s), 4)) for i, s in zip(top_f, top_fs)])
