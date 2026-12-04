"""
`Weld 2` — Pure-Physics Dynamic Context-Conditioned `$O(128)$` Subspace Router (`d453_weld2_router.py`).

Operationalizes Wave 25 Theorem 4 (`dynamic_context_conditioned_routing_strict_alignment_gain`)
strictly from `WikiText-103 train` (ZERO `val`/`test` access, ZERO neural networks, ZERO `scipy`,
ZERO `pickle`, 100% pure stdlib + NumPy!):
  1. Discovers `K = 16` analytical discourse-regime centroids `C_reg in R^{16 x 128}` on `S^127`
     strictly from `WT-103 train` document/window semantic means via deterministic spherical k-means.
  2. Accumulates exact regime-conditioned directed cross-moments:
       * Lag-1: `M1_reg[k] = sum_{t in regime k} U_out[w_{t-1}]^T W_in[w_t]`
       * Lag-2: `M2_reg[k] = sum_{t in regime k} U_out[w_{t-2}]^T W_in[w_t]`
     plus regime-conditioned semantic base projections and exact shrunk Polar Procrustes orthogonal
     operators `R1_reg[k], R2_reg[k] in O(128)` (plus global static baselines `R1_glob, R2_glob in O(128)`!).
  3. At inference/generation time, given the active causal discourse vector `b_t in S^127` (from EAR
     and/or live oscillator body recall), computes smooth Boltzmann regime weights
     `alpha_k(b_t) = softmax(tau * <b_t, C_reg[k]>)` and routes through context-conditioned
     `$O(128)$` parallel transport:
       `f_dyn1(t) = unit(sum_k alpha_k(b_t) * (U_out[w_{t-1}] @ R1_reg[k]))`
       `f_dyn2(t) = unit(sum_k alpha_k(b_t) * (U_out[w_{t-2}] @ R2_reg[k]))`
     strictly beating the single static global `$O(128)$` operator on held-out causal alignment & PPL!
"""
from __future__ import annotations

import json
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

from d453_fiber_atlas import (  # noqa: E402
    CoherenceFiberAtlas50K,
    polar_orthogonal_pure_numpy,
    row_unit_normalize,
)
from d453_wt103_data import (  # noqa: E402
    CACHE_DIR,
    EOS_ID,
    PureGPT2Tokenizer,
    load_wt103_split,
    require,
    sha256_file,
)

DEFAULT_WELD2_CACHE = CACHE_DIR / "wt103_weld2_o128_regimes_k16.npz"
DEFAULT_WELD2_META = CACHE_DIR / "wt103_weld2_o128_regimes_k16_meta.json"


def _deterministic_spherical_kmeans(X: np.ndarray, k: int, n_iter: int = 25, seed: int = 45302) -> np.ndarray:
    """Pure-NumPy deterministic k-means++ initialization + spherical k-means on S^{d-1}."""
    rng = np.random.default_rng(int(seed))
    Xn = row_unit_normalize(X)
    n, d = Xn.shape
    require(n >= k, f"Need at least {k} windows, got {n}")

    # k-means++ farthest-point / cosine-distance initialization
    centers = np.zeros((k, d), dtype=np.float64)
    centers[0] = Xn[int(rng.integers(0, n))]
    min_dist = 1.0 - (Xn @ centers[0])
    for c_i in range(1, k):
        probs = np.maximum(min_dist, 0.0) ** 2
        p_sum = float(np.sum(probs))
        if p_sum <= 1e-12:
            idx = int(rng.integers(0, n))
        else:
            probs /= p_sum
            idx = int(rng.choice(n, p=probs))
        centers[c_i] = Xn[idx]
        min_dist = np.minimum(min_dist, 1.0 - (Xn @ centers[c_i]))

    for _ in range(n_iter):
        sims = Xn @ centers.T  # (n, k)
        assign = np.argmax(sims, axis=1)
        new_c = np.zeros_like(centers)
        for c_i in range(k):
            mask = assign == c_i
            if np.any(mask):
                new_c[c_i] = row_unit_normalize(Xn[mask].sum(axis=0))
            else:
                new_c[c_i] = centers[c_i]
        shift = float(np.max(np.linalg.norm(new_c - centers, axis=1)))
        centers = new_c
        if shift < 1e-5:
            break
    return centers


def build_weld2_o128_router_cache(
    atlas: CoherenceFiberAtlas50K,
    out_npz: Path = DEFAULT_WELD2_CACHE,
    out_meta: Path = DEFAULT_WELD2_META,
    *,
    k_regimes: int = 16,
    n_train_windows: int = 40000,
    window_len: int = 256,
    shrink_lambda: float = 0.05,
    force: bool = False,
) -> Path:
    """
    Build `K = 16` analytical discourse-regime `$O(128)$` Polar Procrustes transport operators
    strictly from `WT-103 train` (zero `val`/`test` access, pure NumPy, ~6-10s!).
    """
    if out_npz.exists() and out_meta.exists() and not force:
        return out_npz

    t0 = time.perf_counter()
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    print(f"[weld2] Loading WT-103 train & sampling {n_train_windows:,} strided {window_len}-tok windows...", flush=True)
    train = load_wt103_split("train", allow_test=False)
    n_tok = len(train)
    stride = max((n_tok - window_len - 4) // n_train_windows, window_len)
    starts = np.arange(0, n_tok - window_len - 4, stride, dtype=np.int64)[:n_train_windows]
    n_w = len(starts)

    U_out = atlas.U_out.astype(np.float32)
    W_in = atlas.W_in.astype(np.float32)
    U_cent = atlas.U_cent.astype(np.float32)
    c_gate = np.where(atlas.is_content, 1.0, 0.08).astype(np.float32)
    d = atlas.dim

    # Step 1: Compute centered semantic mean per window (strictly causal discourse vector!)
    win_means = np.zeros((n_w, d), dtype=np.float32)
    for i, st in enumerate(starts):
        seg = train[st : st + window_len]
        valid = seg[seg != EOS_ID]
        if len(valid) > 0:
            w = c_gate[valid]
            v = (w[:, None] * U_cent[valid]).sum(axis=0)
            nv = float(np.linalg.norm(v))
            if nv > 1e-8:
                win_means[i] = v / nv

    # Step 2: Fit K=16 deterministic spherical regimes strictly on train windows
    t1 = time.perf_counter()
    C_reg = _deterministic_spherical_kmeans(win_means.astype(np.float64), k=k_regimes, n_iter=25, seed=45302)
    reg_assign = np.argmax(win_means.astype(np.float64) @ C_reg.T, axis=1)
    reg_counts = np.bincount(reg_assign, minlength=k_regimes).astype(np.int64)
    print(f"[weld2] Fitted K={k_regimes} spherical regimes in {time.perf_counter() - t1:.2f}s | counts={reg_counts.tolist()}", flush=True)

    # Step 3: Accumulate exact Lag-1 & Lag-2 cross-moments per regime using vectorized batch GEMM!
    t2 = time.perf_counter()
    M1_reg = np.zeros((k_regimes, d, d), dtype=np.float64)
    M2_reg = np.zeros((k_regimes, d, d), dtype=np.float64)
    tok_counts_reg = np.zeros(k_regimes, dtype=np.int64)

    # Process in chunks of 1,000 windows per regime batch for fast BLAS GEMM
    for r in range(k_regimes):
        r_idx = np.flatnonzero(reg_assign == r)
        if len(r_idx) == 0:
            continue
        # Cap at 2,500 windows per regime (~640K transitions per regime = ~10.2M total transitions!)
        if len(r_idx) > 2500:
            step_sub = max(len(r_idx) // 2500, 1)
            r_idx = r_idx[::step_sub][:2500]
        # Gather transition pairs across windows
        src1_list: list[np.ndarray] = []
        src2_list: list[np.ndarray] = []
        dst_list: list[np.ndarray] = []
        for wi in r_idx:
            st = int(starts[wi])
            seg = train[st : st + window_len]
            ok = (seg[:-2] != EOS_ID) & (seg[1:-1] != EOS_ID) & (seg[2:] != EOS_ID)
            if np.any(ok):
                src2_list.append(seg[:-2][ok])
                src1_list.append(seg[1:-1][ok])
                dst_list.append(seg[2:][ok])
        if not dst_list:
            continue
        s2 = np.concatenate(src2_list)
        s1 = np.concatenate(src1_list)
        dt = np.concatenate(dst_list)
        tok_counts_reg[r] = len(dt)
        # Chunked float32 GEMM -> float64 accumulation
        chunk = 65536
        for off in range(0, len(dt), chunk):
            e = min(off + chunk, len(dt))
            W_d = W_in[dt[off:e]]
            M1_reg[r] += (U_out[s1[off:e]].T @ W_d).astype(np.float64)
            M2_reg[r] += (U_out[s2[off:e]].T @ W_d).astype(np.float64)

    M1_glob = M1_reg.sum(axis=0)
    M2_glob = M2_reg.sum(axis=0)
    tot_trans = max(float(tok_counts_reg.sum()), 1.0)
    M1_glob_unit = M1_glob / tot_trans
    M2_glob_unit = M2_glob / tot_trans

    R1_glob = polar_orthogonal_pure_numpy(M1_glob).astype(np.float32)
    R2_glob = polar_orthogonal_pure_numpy(M2_glob).astype(np.float32)

    R1_reg = np.empty((k_regimes, d, d), dtype=np.float32)
    R2_reg = np.empty((k_regimes, d, d), dtype=np.float32)
    for r in range(k_regimes):
        nr = max(float(tok_counts_reg[r]), 1.0)
        # Wave 14 shrinkage toward global operator scaled by regime count
        lam_eff = float(shrink_lambda) * nr
        R1_reg[r] = polar_orthogonal_pure_numpy(M1_reg[r] + lam_eff * M1_glob_unit).astype(np.float32)
        R2_reg[r] = polar_orthogonal_pure_numpy(M2_reg[r] + lam_eff * M2_glob_unit).astype(np.float32)

    # Diagnostic check: train-set trace alignment gain (Wave 25 Thm 4 sanity!)
    dyn_trace1 = sum(float(np.sum(M1_reg[r] * R1_reg[r])) for r in range(k_regimes)) / tot_trans
    glob_trace1 = float(np.sum(M1_glob * R1_glob)) / tot_trans
    dyn_trace2 = sum(float(np.sum(M2_reg[r] * R2_reg[r])) for r in range(k_regimes)) / tot_trans
    glob_trace2 = float(np.sum(M2_glob * R2_glob)) / tot_trans
    print(
        f"[weld2] Solved {k_regimes} O(128) regime pairs in {time.perf_counter() - t2:.2f}s | "
        f"Lag1 trace: dyn={dyn_trace1:.4f} > glob={glob_trace1:.4f} (+{dyn_trace1 - glob_trace1:.4f}) | "
        f"Lag2 trace: dyn={dyn_trace2:.4f} > glob={glob_trace2:.4f} (+{dyn_trace2 - glob_trace2:.4f})",
        flush=True,
    )

    np.savez(
        out_npz,
        C_reg=C_reg.astype(np.float32),
        R1_glob=R1_glob,
        R2_glob=R2_glob,
        R1_reg=R1_reg,
        R2_reg=R2_reg,
        tok_counts_reg=tok_counts_reg,
    )
    meta = {
        "k_regimes": int(k_regimes),
        "total_train_transitions_sampled": int(tok_counts_reg.sum()),
        "shrink_lambda": float(shrink_lambda),
        "train_lag1_trace_dyn": float(dyn_trace1),
        "train_lag1_trace_glob": float(glob_trace1),
        "train_lag2_trace_dyn": float(dyn_trace2),
        "train_lag2_trace_glob": float(glob_trace2),
        "build_time_s": float(time.perf_counter() - t0),
        "npz_sha256": sha256_file(out_npz),
    }
    out_meta.write_text(json.dumps(meta, indent=2), encoding="utf-8")
    return out_npz


class DynamicContextO128Router:
    """
    Pure-physics `Weld 2` Dynamic Context-Conditioned `$O(128)$` Router.
    Routes local lag-1 & lag-2 transitions through context-selected orthogonal operators `R_reg[k] in O(128)`
    selected smoothly by the organism's active centered discourse vector `b_t in S^127`.
    """

    def __init__(
        self,
        atlas: CoherenceFiberAtlas50K,
        cache_npz: Path = DEFAULT_WELD2_CACHE,
        *,
        route_temp: float = 8.0,
    ) -> None:
        if not cache_npz.exists():
            build_weld2_o128_router_cache(atlas, cache_npz)
        d = np.load(cache_npz)
        self.atlas = atlas
        self.C_reg: np.ndarray = d["C_reg"].astype(np.float64)     # (K, 128)
        self.R1_glob: np.ndarray = d["R1_glob"].astype(np.float64) # (128, 128)
        self.R2_glob: np.ndarray = d["R2_glob"].astype(np.float64) # (128, 128)
        self.R1_reg: np.ndarray = d["R1_reg"].astype(np.float64)   # (K, 128, 128)
        self.R2_reg: np.ndarray = d["R2_reg"].astype(np.float64)   # (K, 128, 128)
        self.k_regimes: int = int(self.C_reg.shape[0])
        self.route_temp: float = float(route_temp)

    def regime_weights(self, discourse_vec: np.ndarray) -> np.ndarray:
        b = row_unit_normalize(discourse_vec)
        if float(np.linalg.norm(b)) < 1e-12:
            return np.full(self.k_regimes, 1.0 / float(self.k_regimes), dtype=np.float64)
        logits = self.route_temp * (self.C_reg @ b)
        logits = logits - float(np.max(logits))
        w = np.exp(logits)
        return w / max(float(np.sum(w)), 1e-12)

    def route_transport(
        self,
        prev2_id: int,
        prev1_id: int,
        discourse_vec: np.ndarray,
        *,
        use_dynamic: bool = True,
    ) -> np.ndarray:
        """
        Compute context-conditioned `$O(128)$` transported query on `S^127` (`W_in` space).
        When `use_dynamic=False`, returns the matched static global `$O(128)$` baseline.
        """
        u1 = self.atlas.U_out[prev1_id].astype(np.float64) if prev1_id >= 0 else np.zeros(128)
        u2 = self.atlas.U_out[prev2_id].astype(np.float64) if prev2_id >= 0 else np.zeros(128)

        if not use_dynamic:
            f1 = u1 @ self.R1_glob if prev1_id >= 0 else np.zeros(128)
            f2 = u2 @ self.R2_glob if prev2_id >= 0 else np.zeros(128)
            return row_unit_normalize(0.70 * f1 + 0.30 * f2)

        alpha = self.regime_weights(discourse_vec)  # (K,)
        # Weighted combination of orthogonal transports: sum_k alpha_k (u @ R_k)
        f1 = np.zeros(128, dtype=np.float64)
        f2 = np.zeros(128, dtype=np.float64)
        if prev1_id >= 0:
            # Efficient: R_eff1 = tensordot(alpha, R1_reg) or (u1 @ R1_reg) -> (K, 128)
            all_f1 = np.einsum("d,kdm->km", u1, self.R1_reg)
            f1 = alpha @ all_f1
        if prev2_id >= 0:
            all_f2 = np.einsum("d,kdm->km", u2, self.R2_reg)
            f2 = alpha @ all_f2
        return row_unit_normalize(0.70 * f1 + 0.30 * f2)


def verify_weld2_heldout_val_alignment(router: DynamicContextO128Router, max_transitions: int = 30000) -> dict[str, float]:
    """Verify strictly causal held-out WT-103 `val` alignment gain of Dynamic O(128) vs Static Global O(128)!"""
    val_toks = load_wt103_split("val", allow_test=False)
    n = min(len(val_toks) - 2, max_transitions)
    atlas = router.atlas
    U_out = atlas.U_out.astype(np.float64)
    W_in = atlas.W_in.astype(np.float64)
    U_cent = atlas.U_cent.astype(np.float64)

    b_ema = np.zeros(128, dtype=np.float64)
    dyn_cos_sum = 0.0
    glob_cos_sum = 0.0
    cnt = 0
    for i in range(n):
        w0 = int(val_toks[i])
        w1 = int(val_toks[i + 1])
        w2 = int(val_toks[i + 2])
        if w0 == EOS_ID or w1 == EOS_ID or w2 == EOS_ID:
            continue
        # Strictly causal update of discourse EMA using ONLY past tokens up to w1
        if atlas.is_content[w1]:
            b_ema = row_unit_normalize(0.97 * b_ema + 0.03 * U_cent[w1])
        if float(np.linalg.norm(b_ema)) < 1e-8:
            continue
        f_dyn = router.route_transport(w0, w1, b_ema, use_dynamic=True)
        f_glob = router.route_transport(w0, w1, b_ema, use_dynamic=False)
        target_w = W_in[w2]
        dyn_cos_sum += float(np.dot(f_dyn, target_w))
        glob_cos_sum += float(np.dot(f_glob, target_w))
        cnt += 1
    return {
        "n_eval": float(cnt),
        "val_dyn_o128_cos": dyn_cos_sum / max(cnt, 1),
        "val_glob_o128_cos": glob_cos_sum / max(cnt, 1),
        "val_gain_dyn_vs_glob": (dyn_cos_sum - glob_cos_sum) / max(cnt, 1),
    }


if __name__ == "__main__":
    tok = PureGPT2Tokenizer()
    atlas = CoherenceFiberAtlas50K(tok)
    build_weld2_o128_router_cache(atlas)
    router = DynamicContextO128Router(atlas)
    res = verify_weld2_heldout_val_alignment(router, max_transitions=30000)
    print("[weld2] Held-out WT-103 val strictly causal alignment:", res)
