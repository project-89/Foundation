#!/usr/bin/env python3
"""DEV (pre-registration exploration; creditless). Planted-hierarchy test bed for a repaired NPD meter.

Kinematic planted hierarchy: N = 64 nodes in a balanced tree; node phase = sum over its ancestor groups of i.i.d.
Gaussian jitter with level-specific sd (larger at higher levels) + a common drift, so the time-averaged alignment
A_ij = <cos(theta_i - theta_j)> falls with the level of i and j's lowest common ancestor. Planted depth D = number of
nested grouping levels strictly between singletons and the whole (D = 0 controls: 'sync' = one block, 'gas' =
independent nodes). Graph: complete (every pair adjacent).
Instruments:
  canon          compute_NPD_canon on each instantaneous sample (Def 1.7, tau* = 0.3032, PAS gate 0.5)
  canon_progress the same recursion, counting a level only if it genuinely coarsens (2 <= clusters < nodes)
  ms             multiscale: single-linkage over the time-averaged alignment A (restricted to the graph); component
                 count c(tau) as tau falls from 1; depth = number of plateaus with 2 <= c < N whose tau-width >= W_MIN.
"""
import os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "nursery_gate_v0", "v05"))
from canon_metrics import compute_NPD_canon, TAU_PLM_CANON  # noqa: E402

N, T = 64, 400
W_MIN = float(os.environ.get("W_MIN", "0.15"))


def planted(D, rng, sds=(0.2, 0.6, 1.0, 1.5)):
    """Balanced tree with D grouping levels over N nodes. sds[0] = node jitter; sds[l] = level-l group jitter."""
    if D == "sync":
        return rng.normal(0, sds[0], (T, N)) + np.cumsum(rng.normal(0, 0.1, T))[:, None]
    if D == "gas":
        return rng.uniform(-np.pi, np.pi, (T, N))
    th = rng.normal(0, sds[0], (T, N))
    branch = [2] * D                              # 2^D top groups ... leaf modules of N / 2^D nodes
    for lvl in range(1, D + 1):                   # lvl 1 = leaf modules, lvl D = top groups
        n_groups = 2 ** (D - lvl + 1)
        size = N // n_groups
        for g in range(n_groups):
            th[:, g * size:(g + 1) * size] += rng.normal(0, sds[min(lvl, len(sds) - 1)], (T, 1))
    # the top level's groups drift apart independently (no common locking above the top groups)
    return th + np.cumsum(rng.normal(0, 0.1, T))[:, None]


def canon_progress(theta, adj, tau_PLM=TAU_PLM_CANON, tau_PAS=0.5):
    cur_t, cur_s, cur_adj, n, npd = theta.copy(), np.ones(len(theta)), adj.copy(), len(theta), 0
    for level in range(len(theta)):
        plm = cur_adj & (np.cos(cur_t[:, None] - cur_t[None, :]) >= tau_PLM)
        lab = components(plm)
        k = lab.max() + 1
        if k < 2 or k == n:                       # no split, or no genuine coarsening: stop WITHOUT counting
            break
        pas = np.abs(np.sum(cur_s * np.exp(1j * cur_t))) / cur_s.sum()
        if pas >= tau_PAS:
            npd = level + 1
        ph = np.array([np.sum(cur_s[lab == c] * np.exp(1j * cur_t[lab == c])) for c in range(k)])
        new_adj = np.zeros((k, k), bool)
        ii, jj = np.nonzero(cur_adj)
        new_adj[lab[ii], lab[jj]] = True; np.fill_diagonal(new_adj, False)
        cur_t, cur_s, cur_adj, n = np.angle(ph), np.array([cur_s[lab == c].sum() for c in range(k)]), new_adj, k
    return npd


def components(a):
    n = len(a); lab = -np.ones(n, int); c = 0
    for s in range(n):
        if lab[s] >= 0:
            continue
        stack = [s]; lab[s] = c
        while stack:
            u = stack.pop()
            for v in np.nonzero(a[u])[0]:
                if lab[v] < 0:
                    lab[v] = c; stack.append(v)
        c += 1
    return lab


def ms_depth(theta_T, adj, w_min=W_MIN):
    A = np.mean(np.cos(theta_T[:, :, None] - theta_T[:, None, :]), axis=0)
    ii, jj = np.nonzero(np.triu(adj, 1))
    order = np.argsort(-A[ii, jj])                # Kruskal on descending alignment = single linkage
    parent = list(range(len(A)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    c, heights, counts = len(A), [1.0], [len(A)]
    for e in order:
        a, b = find(ii[e]), find(jj[e])
        if a != b:
            parent[a] = b; c -= 1; heights.append(A[ii[e], jj[e]]); counts.append(c)
    # plateau for count counts[m] spans tau in (heights[m+1], heights[m]]
    levels = []
    for m in range(len(counts) - 1):
        width = heights[m] - heights[m + 1]
        if 2 <= counts[m] < len(A) and width >= w_min:
            levels.append((counts[m], round(float(width), 2)))
    return len(levels), levels


if __name__ == "__main__":
    adj = ~np.eye(N, dtype=bool)
    for D in ["gas", "sync", 1, 2, 3]:
        for seed in range(3):
            rng = np.random.default_rng([D if isinstance(D, int) else (10 if D == "gas" else 11), seed])
            th = planted(D, rng)
            can = [compute_NPD_canon(th[t], np.ones(N), adj)[0] for t in range(0, T, 20)]
            prog = [canon_progress(th[t], adj) for t in range(0, T, 20)]
            d, lv = ms_depth(th, adj)
            print(f"planted {str(D):4s} seed {seed}: canon mean {np.mean(can):.2f} (values {sorted(set(can))}) | "
                  f"canon_progress mean {np.mean(prog):.2f} ({sorted(set(prog))}) | ms depth {d} levels {lv}", flush=True)
    print("\nDefect cases (static two-module states, 40 samples of small jitter):")
    for size in (1, 2, 6):
        for lag in (30, 85, 150):
            n = 2 * size; a2 = ~np.eye(n, dtype=bool)
            base = np.r_[np.zeros(size), np.full(size, np.deg2rad(lag))]
            thw = base + np.random.default_rng(1).normal(0, 0.05, (40, n))
            print(f"  modules of size {size}, lag {lag:3d}: canon {compute_NPD_canon(base, np.ones(n), a2)[0]}  "
                  f"canon_progress {canon_progress(base, a2)}  ms {ms_depth(thw, a2)[0]}")
