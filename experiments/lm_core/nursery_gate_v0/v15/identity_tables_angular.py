#!/usr/bin/env python3
"""Decision tables for the ANGULAR identity statistic D (research_night/separation, proposal P1; used by
angular_arms.AngularIdentityU3). Mirrors v15/identity_tables.py (which tabulates the L1 statistic under the near-copy
hypothesis only), with two differences: both nulls are tabulated, and counted failures pass the learner's EVIDENCE FLOOR.

STATISTIC (per register; sums of unit phasors per sensory site j, masked sites contribute 0):
    R_O = sum of the register's own observations (own_list),  R_F = sum of its counted failures (_fails(w))
    D   = sum_j (kappa |R_F,j| - kappa0)_+ * (1 - cos(arg R_F,j - arg R_O,j))      (sites seen by both sums)
D is the large-|R| limit of the Bayes log-likelihood ratio  log p(F | own stimulus) - log p(F | near copy at rho0):
with A known, per site  kappa Re(R e^{-iA}) - log I0(|kappa R + kappa0 e^{iA}|) + log I0(kappa0)
~ -(kappa|R| - kappa0)(1 - cos phi) + O(log |R|).  Small D: the failures are the register's own stimulus (a genuine
rule change, 'changed'); large D: a different stimulus (a near copy, 'split').

CONSTANTS (no tuned value):
    kappa  = A1^{-1}(R1), R1 = I1/I0(KAPPA_WORLD = 4) = 0.8635: the per-site resultant length a register's key
             accumulates (the L1 law's R1, learners_v010_dev._R1 = learner_v015.R1)          -> kappa = 4
    kappa0 = A1^{-1}(rho0), rho0 = 0.9: the protected near-copy overlap (v15 identity_tables.py, DESIGN 5.5) -> 5.3047
    W1 presentation: von Mises kappa_world on every site, 5 of 16 sites masked (world1.World1.present)
    near copies: code + VM(0, kappa0) per site (suites_v013.similar_world's construction)
    evidence floor: a failure is counted only if its key match >= max(theta_new, theta_join(n_acc))
             (_reopen_decision__V010s / _evidence_match_floor__V011a, learner_v015.py:1289-1302, 884-886)
    looks:   failures 3, 4, 5 at alpha 0.002 and 6 at 0.044 (FIX_ALPHA_LOOKS, K_REV = 6, learner_v015.py:634-691);
             consolidated memories at CONS_LOOKS (learner_v015.py:202), up to 16 failures

SELECTION REGIME OF THE TABLES (stated, then checked by --validate): the 'same' table counts failures through the
LOWEST floor the learner can use (theta_new = 0.5, through a key of KEY_N = 10 presentations; ~0.9996 of same-stimulus
failures pass, i.e. essentially unselected). The 'near' table counts them through the HIGHEST floor (theta_join at
n -> infinity = 0.5744) and the same key size: the floor that pulls counted near-copy failures hardest toward the
register's own cue. The learner's floor is tied to its key size (max(theta_new, theta_join(n_acc))), so the regimes
it can be in are the diagonal (n_acc, floor(n_acc)); --validate scores the tables along it (n_acc 3, 4, 6, 10, 32, exact).
Dev check (explore_table_regime.py, 6000 registers per cell): worst false 'changed' on rho0 = 0.9 copies 0.047 and
worst false split 0.044 per identity test (budget 3 x 0.002 + 0.044 = 0.05); same-stimulus 'changed' by failure 6
0.90-0.92 at n = 32 (L1: 0.60-0.66); rho 0.8 copies split 0.988-0.995, undecided <= 0.6%. (A table calibrated at the
typical regime, key 10 / floor theta_join(10), gains ~0.01 power but reaches 0.052 false 'changed' at n_acc = 4.)

TABLE (np.savez_compressed): for n = 3..32 own observations (OWN_KEEP 32) and k = 3..16 failures (run_list keeps 8 + the
current one; consolidated memories look up to 16), the quantile functions of D under 'same' and under 'near rho0' at
LEVELS (dense in both tails; exactly containing alpha and 1 - alpha for alpha in 0.002, 0.011, 0.044). p-values:
    p_split   = P_same(D >= d)  = 1 - interp(d, same_q[n, k], LEVELS)
    p_changed = P_near(D <= d)  = interp(d, near_q[n, k], LEVELS)
plus reference decision rates per n (looks 3-6, the learner's order: split checked first) for angular_selftest.py.

Run:  OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 python3 -I identity_tables_angular.py [--rho0 0.9] [--out FILE]
      [--M 40000] [--validate]
Pure numpy (no scipy: the organism's pinned runtime has none; Bessel ratios by v09/scipy_free_bessel.py's continued
fraction, copied here)."""
import argparse
import json
import math
import os
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D_SITES, N_MASK, N_OBS = 16, 5, 11
KAPPA_WORLD = 4.0
F_SITE = N_OBS / D_SITES                          # learner_v015.F_SITE (MaskOverlap.lean)
P95_OTHER = math.sqrt(math.log(20.0) / D_SITES)   # learners_v010_dev.P95_OTHER
THETA_NEW = 0.5
N_RANGE = np.arange(3, 33)
K_RANGE = np.arange(3, 17)
LOOKS = {3: 0.002, 4: 0.002, 5: 0.002, 6: 0.044}
CONS_LOOKS = {3: 0.002, 4: 0.002, 5: 0.002, 6: 0.011, 9: 0.011, 12: 0.011, 16: 0.011}
KEY_N = 10                                        # typical committed n_acc (d163 rows: 6-20, median ~10)
VERSION = "angular-identity-tables-v1"


# ---------------------------------------------------------------- Bessel ratios (v09/scipy_free_bessel.py, verbatim)
def _ratio_next(n, x, depth=None):
    if x == 0.0:
        return 0.0
    depth = depth or int(60 + 4 * x)
    t = 2.0 * (n + depth)
    for m in range(depth - 1, 0, -1):
        t = 2.0 * (n + m) + x * x / t
    return x / t


def iv_ratio(k, x):
    r = 1.0
    for n in range(k):
        r *= _ratio_next(n, x)
    return r


def a1_inv(r):
    """kappa with I1/I0(kappa) = r (bisection, as suites_v013._kappa_for)."""
    lo, hi = 1e-6, 1e4
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if iv_ratio(1, mid) < r else (lo, mid)
    return math.sqrt(lo * hi)


R1 = iv_ratio(1, KAPPA_WORLD)
KAPPA = a1_inv(R1)


def S_law(n):
    n = max(int(n), 1)
    return F_SITE * R1 ** 2 / math.sqrt(1.0 / n + (1.0 - 1.0 / n) * F_SITE * R1 ** 2)


def theta_join(n):
    return 0.5 * (P95_OTHER + S_law(n))


FLOOR_MIN = max(THETA_NEW, theta_join(1))                      # 0.5
FLOOR_MAX = 0.5 * (P95_OTHER + math.sqrt(F_SITE) * R1)         # theta_join(n -> inf) = 0.5744


# ---------------------------------------------------------------- the statistic (identical to angular_arms.angular_D)
def angular_D(RO, RF, kappa, kappa0):
    """D for phasor sums RO (..., 16) and RF (..., 16) (broadcastable); sites unseen by either sum contribute 0."""
    aO, aF = np.abs(RO), np.abs(RF)
    both = (aO > 0) & (aF > 0)
    cosd = np.where(both, np.real(RF * np.conj(RO)) / np.maximum(aO * aF, 1e-300), 1.0)
    w = np.maximum(kappa * aF - kappa0, 0.0)
    return np.sum(np.where(both, w * (1.0 - cosd), 0.0), axis=-1)


# ---------------------------------------------------------------- the W1 world model
def present(codes, rng):
    """Unit phasors of one presentation of each code (..., 16): VM(kappa_world) noise, 5 random sites masked (0)."""
    x = codes + rng.vonmises(0.0, KAPPA_WORLD, codes.shape)
    m = np.ones(codes.shape, bool)
    idx = np.argsort(rng.random(codes.shape), axis=-1)[..., :N_MASK]
    np.put_along_axis(m, idx, False, axis=-1)
    return np.where(m, np.exp(1j * x), 0.0)


def simulate(rng, M, kappa0, rho_src, floor, key_n, n_max=32, k_max=16, chunk=2000):
    """D for every (n, k) of N_RANGE x K_RANGE on M independent registers (rows that could not fill k_max counted
    failures from the pool are dropped and counted). rho_src None: failures from the register's own stimulus; else
    from a fresh near copy with mean resultant rho_src. key_n 0: the selection key is the exact code."""
    out, dropped = [], 0
    kap_src = None if rho_src is None else a1_inv(rho_src)
    pool = 3 * k_max + 8
    for c0 in range(0, M, chunk):
        c = min(chunk, M - c0)
        A = rng.uniform(-np.pi, np.pi, (c, D_SITES))
        src = A if rho_src is None else A + rng.vonmises(0.0, kap_src, A.shape)
        own = present(np.repeat(A[:, None, :], n_max, 1), rng)                 # (c, n_max, 16)
        RO = np.cumsum(own, axis=1)[:, N_RANGE - 1]                             # (c, |N|, 16)
        if key_n == 0:
            K = np.exp(1j * A)
        else:
            K = present(np.repeat(A[:, None, :], key_n, 1), rng).sum(1)
        K = K / np.linalg.norm(K, axis=1, keepdims=True)
        P = present(np.repeat(src[:, None, :], pool, 1), rng)                  # (c, pool, 16)
        match = np.abs((P * np.conj(K[:, None, :])).sum(-1)) / math.sqrt(N_OBS)
        ok = match >= floor
        order = np.argsort(~ok, axis=1, kind="stable")[:, :k_max]
        valid = np.take_along_axis(ok, order, axis=1).all(1)
        F = np.take_along_axis(P, order[..., None], axis=1)                     # first k_max counted failures
        RF = np.cumsum(F, axis=1)[:, K_RANGE - 1]                               # (c, |K|, 16)
        D = np.stack([angular_D(RO[:, i][:, None, :], RF, KAPPA, kappa0) for i in range(len(N_RANGE))], axis=1)
        out.append(D[valid])
        dropped += int((~valid).sum())
    return np.concatenate(out), dropped


def levels_for(M):
    lo = np.geomspace(1.0 / (M + 1), 0.2, 90)
    lv = np.concatenate([lo, np.linspace(0.2, 0.8, 49), 1.0 - lo,
                         [0.002, 0.011, 0.044, 0.05, 0.95, 0.956, 0.989, 0.998]])
    return np.unique(np.round(lv, 12))


def quantile_table(D, levels):
    """(M, |N|, |K|) -> (|N|, |K|, L) quantiles, made strictly increasing (np.interp needs it; ties are point masses)."""
    q = np.quantile(D, levels, axis=0, method="inverted_cdf")                # (L, |N|, |K|)
    q = np.moveaxis(q, 0, -1)
    return q + 1e-12 * np.arange(q.shape[-1])


# ---------------------------------------------------------------- decisions, exactly as angular_arms + _confirm_change
def p_split(tab, ni, ki, d):
    return 1.0 - np.interp(d, tab["same_q"][ni, ki], tab["levels"])


def p_changed(tab, ni, ki, d):
    return np.interp(d, tab["near_q"][ni, ki], tab["levels"])


def decide(tab, D, looks=LOOKS):
    """Sequential decisions for D (rows, |N|, |K|) at every n: _confirm_change__V014h's order (split first, then the
    near-copy test; undecided at the last look). Returns (|N|, 3) rates: changed, split, undecided."""
    rows, nN = D.shape[0], D.shape[1]
    res = np.zeros((nN, 3))
    last = max(looks)
    for ni in range(nN):
        dec = np.zeros(rows, int)                  # 0 open, 1 changed, -1 split
        for k, a in sorted(looks.items()):
            ki = int(k - K_RANGE[0])
            op = dec == 0
            ps = p_split(tab, ni, ki, D[:, ni, ki])
            pc = p_changed(tab, ni, ki, D[:, ni, ki])
            sp = op & (ps <= a)
            ch = op & ~sp & (pc <= a)
            dec[sp], dec[ch] = -1, 1
            if k == last:
                break
        res[ni] = [(dec == 1).mean(), (dec == -1).mean(), (dec == 0).mean()]
    return res


def build(rho0, M, seed, key_n=KEY_N):
    kappa0 = a1_inv(rho0)
    rng = np.random.default_rng([20261019, int(round(rho0 * 1000)), seed])
    t0 = time.time()
    Ds, ds = simulate(rng, M, kappa0, None, FLOOR_MIN, key_n)
    Dn, dn = simulate(rng, M, kappa0, rho0, FLOOR_MAX, key_n)
    lv = levels_for(M)
    tab = {"levels": lv, "same_q": quantile_table(Ds, lv), "near_q": quantile_table(Dn, lv),
           "n_values": N_RANGE, "k_values": K_RANGE}
    meta = {"version": VERSION, "rho0": rho0, "kappa": KAPPA, "kappa0": kappa0, "R1": R1, "kappa_world": KAPPA_WORLD,
            "f_site": F_SITE, "n_mask": N_MASK, "M_same": int(Ds.shape[0]), "M_near": int(Dn.shape[0]),
            "dropped_same": ds, "dropped_near": dn, "floor_same": FLOOR_MIN, "floor_near": FLOOR_MAX, "key_n": key_n,
            "looks": LOOKS, "cons_looks": CONS_LOOKS, "seed": seed, "build_secs": round(time.time() - t0, 1)}
    return tab, meta


def references(tab, kappa0, rng, M=8000, key_n=KEY_N, floor=None):
    """Held-out decision rates per n (register looks) for the self-test: same stimulus, rho 0.8, rho 0.9 near copies.
    Selection regime: the typical register (key of key_n presentations, floor theta_join(key_n))."""
    floor = theta_join(key_n) if floor is None else floor
    out = {}
    for name, rho in (("same", None), ("near0.8", 0.8), ("near0.9", 0.9)):
        D, _ = simulate(rng, M, kappa0, rho, floor, key_n)
        out[name] = decide(tab, D)
    return out


def floor_of(key_n):
    """The learner's evidence floor for a register whose key holds key_n presentations (0: exact key, n -> inf)."""
    return FLOOR_MAX if key_n == 0 else max(THETA_NEW, theta_join(key_n))


def validate(tab, kappa0, rho0, rng, M=6000):
    """Decision rates (n = 32 and n = 10; register looks) under every selection regime the learner can be in. The
    floor is tied to the key size (floor = max(theta_new, theta_join(n_acc))), so the regimes are the diagonal
    (key n_acc, floor(n_acc)) for n_acc = 3, 4, 6, 10, 32 and the exact key."""
    rows = []
    srcs = [("same", None), ("near0.8", 0.8), ("near0.9", 0.9), ("near0.95", 0.95)]
    if all(abs(rho0 - r) > 1e-9 for _, r in srcs[1:]):
        srcs.append((f"near{rho0:g}", rho0))
    for key_n in (3, 4, 6, 10, 32, 0):
        for name, rho in srcs:
            D, _ = simulate(rng, M, kappa0, rho, floor_of(key_n), key_n)
            r = decide(tab, D)
            for n in (10, 32):
                ni = int(n - N_RANGE[0])
                rows.append({"key_n": key_n, "floor": round(floor_of(key_n), 4), "source": name, "n": n,
                             "changed": round(float(r[ni, 0]), 4), "split": round(float(r[ni, 1]), 4),
                             "undecided": round(float(r[ni, 2]), 4)})
    rho_name = [nm for nm, r in srcs if r is not None and abs(r - rho0) < 1e-9][0]
    summary = {"worst_false_changed_at_rho0": max(r["changed"] for r in rows if r["source"] == rho_name),
               "worst_false_split_same": max(r["split"] for r in rows if r["source"] == "same"),
               "same_changed_n32_range": [min(r["changed"] for r in rows if r["source"] == "same" and r["n"] == 32),
                                          max(r["changed"] for r in rows if r["source"] == "same" and r["n"] == 32)],
               "near08_split_n32_range": [min(r["split"] for r in rows if r["source"] == "near0.8" and r["n"] == 32),
                                          max(r["split"] for r in rows if r["source"] == "near0.8" and r["n"] == 32)],
               "M_per_cell": M, "per_test_budget": 3 * 0.002 + 0.044}
    return rows, summary


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rho0", type=float, default=0.9)
    ap.add_argument("--M", type=int, default=40000)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--out", default="")
    ap.add_argument("--validate", action="store_true")
    a = ap.parse_args()
    out = a.out or os.path.join(HERE, "angular_tables.npz" if abs(a.rho0 - 0.9) < 1e-12 else
                                f"angular_tables_rho0{int(round(a.rho0 * 100))}.npz")
    tab, meta = build(a.rho0, a.M, a.seed)
    rng = np.random.default_rng([20261019, 77, a.seed])
    ref = references(tab, meta["kappa0"], rng)
    meta["reference_note"] = ("held-out rates per n at the register looks (3-6), typical selection regime: key of "
                              f"{KEY_N} presentations, floor theta_join({KEY_N}) = {theta_join(KEY_N):.4f}")
    if a.validate:
        meta["validation"], meta["validation_summary"] = validate(tab, meta["kappa0"], a.rho0, rng)
    np.savez_compressed(out, levels=tab["levels"], same_q=tab["same_q"], near_q=tab["near_q"],
                        n_values=tab["n_values"], k_values=tab["k_values"],
                        ref_same=ref["same"], ref_near08=ref["near0.8"], ref_near09=ref["near0.9"],
                        meta=np.array(json.dumps(meta)))
    print(json.dumps({k: v for k, v in meta.items() if k != "validation"}, indent=1))
    for n in (3, 6, 10, 16, 32):
        ni = int(n - N_RANGE[0])
        print(f"ref n={n:2d}  same C/S/U {np.round(ref['same'][ni], 4)}  near0.8 C/S/U {np.round(ref['near0.8'][ni], 4)}"
              f"  near0.9 C/S/U {np.round(ref['near0.9'][ni], 4)}")
    if a.validate:
        for r in meta["validation"]:
            if r["n"] == 32:
                print(r)
        print("validation summary", json.dumps(meta["validation_summary"]))
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
