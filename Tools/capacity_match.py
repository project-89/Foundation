"""Stratified compact/extended pairing & balance matcher (blind to scoring energy).

Selects within each target:
- N_STRATUM = 12 over-compact (near, far) pairs (both Rg <= R0 - 0.10)
- N_STRATUM = 12 over-extended (near, far) pairs (both Rg >= R0 + 0.10)
Matched on the inherited four steric/strain fields (strain, clash, local, backbone)
PLUS strict pairwise radius matching |Rg_near - Rg_far| <= 0.05 A and balanced
sign of residual (Rg_near - Rg_far), with cross-stratum near balance checks on
(rmsd, abs_dr, strain, clash, local, backbone).
"""
import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.stats import rankdata

N_STRATUM = 12
N_PAIRS = 2 * N_STRATUM
FIELDS = ("strain", "clash", "local", "backbone")
ABSOLUTE = (1.0, 0.5, 0.5, 0.5)
CLASH_CAP = 18.0
SD_CAP = 0.5
RG_CALIPER = 0.05
SMD_LIMIT = 0.10
STRATUM_KS_LIMIT = 3.0 / N_STRATUM   # <= 3/12 = 0.25 within each 12-pair stratum
POOLED_KS_LIMIT = 4.0 / N_PAIRS      # <= 4/24 = 0.1667 pooled across 24 pairs
ROUNDS = 24
ALTERNATIVES = 1024


def _assignment(cost, k):
    m, n = cost.shape
    full = np.zeros((m + n - k, m + n - k))
    full[:m, :n] = cost
    full[m:, n:] = np.inf
    i, j = linear_sum_assignment(full)
    real = (i < m) & (j < n)
    return i[real], j[real]


def _metrics_for(values, a, b, names):
    out = {}
    for col, key in enumerate(names):
        left, right = values[a, col], values[b, col]
        delta = left - right
        spread = 0.0
        if len(a) > 1:
            spread = float(np.sqrt(((left - left[0]).var(ddof=1) + (right - right[0]).var(ddof=1)) / 2.0))
        gap = float(delta.mean())
        smd = float(gap / spread) if spread > 0.0 else (0.0 if gap == 0.0 else None)
        t = np.unique(np.concatenate((left, right)))
        counts = (
            np.searchsorted(np.sort(left), t, side="right")
            - np.searchsorted(np.sort(right), t, side="right")
        )
        u = int(np.argmax(np.abs(counts)))
        jump = float(counts[u] / len(a))
        out[key] = dict(
            near_mean=float(left.mean()),
            far_mean=float(right.mean()),
            smd=smd,
            ks=abs(jump),
            max_gap=float(np.max(np.abs(delta))),
        )
    return out


def _batch_loss(groups, smd_lim, ks_lim):
    # groups shape: (B, 2, k, F)
    near, far = groups[:, 0], groups[:, 1]
    spread = np.sqrt((near.var(axis=1, ddof=1) + far.var(axis=1, ddof=1)) / 2.0)
    gap = np.abs(near.mean(axis=1) - far.mean(axis=1))
    smd = gap / np.maximum(spread, 1e-12)
    n_k = near.shape[1]
    vals = np.concatenate([near, far], axis=1)
    order = np.argsort(vals, axis=1)
    ordered = np.take_along_axis(vals, order, axis=1)
    excess = np.cumsum(np.where(order < n_k, 1, -1), axis=1)
    excess[:, :-1][ordered[:, :-1] == ordered[:, 1:]] = 0
    ks = np.max(np.abs(excess), axis=1) / n_k
    return (
        np.maximum(0.0, smd - smd_lim) ** 2
        + np.maximum(0.0, ks - ks_lim) ** 2
        + 1e-4 * (smd ** 2 + ks ** 2)
    ).sum(axis=1)


def _rg_sign_penalty(rg_near, rg_far):
    # Encourage near-50/50 balance of sign(rg_near - rg_far)
    diff = rg_near - rg_far
    pos = np.sum(diff > 1e-12, axis=-1)
    neg = np.sum(diff < -1e-12, axis=-1)
    imbalance = np.abs(pos - neg)
    return np.maximum(0.0, imbalance - 2.0) ** 2 + 1e-3 * (imbalance ** 2)


def match_stratum(rows, stratum, ref_near_global=None, ref_pairs_global=None):
    """Match N_STRATUM disjoint [near, far] pairs within one radius-sign stratum.

    When ref_near_global and ref_pairs_global (from the compact stratum) are supplied,
    the swap optimization also balances (a) pooled 24-pair near-vs-far SMD/KS and
    (b) cross-stratum near balance on (rmsd, abs_dr, strain, clash, local, backbone),
    while preserving every strict within-stratum caliper.
    """
    sub_idx = [idx for idx, r in enumerate(rows) if r["stratum"] == stratum]
    vals_all = np.array([[rows[idx][k] for k in FIELDS] for idx in sub_idx], float).reshape(-1, len(FIELDS))
    rgs_all = np.array([rows[idx]["rg"] for idx in sub_idx], float)
    rmsd_all = np.array([rows[idx]["rmsd"] for idx in sub_idx], float)
    absdr_all = np.array([rows[idx]["abs_dr"] for idx in sub_idx], float)
    bands = np.array([rows[idx]["band"] for idx in sub_idx], dtype=str)
    if not np.isfinite(vals_all).all() or not np.isfinite(rgs_all).all():
        raise ValueError("nonfinite matching fields")

    low = vals_all[:, 1] <= CLASH_CAP
    near_loc = np.flatnonzero(low & (bands == "near"))
    far_loc = np.flatnonzero(low & (bands == "far"))
    k = min(N_STRATUM, len(near_loc), len(far_loc))
    sd = vals_all[low].std(axis=0, ddof=1) if low.sum() > 1 else np.zeros(len(FIELDS))
    caps = np.minimum(ABSOLUTE, SD_CAP * sd)
    unit = np.where(sd > 0.0, sd, 1.0)
    ranks = np.zeros_like(vals_all)
    if low.sum() > 0:
        ranks[low] = rankdata(vals_all[low], axis=0) / float(low.sum())

    info = dict(
        stratum=stratum,
        eligible=dict(near=int(len(near_loc)), far=int(len(far_loc))),
        n_pairs=int(k),
        clash_limit=CLASH_CAP,
        calipers=dict(zip(FIELDS, caps.tolist()), rg=RG_CALIPER),
        pooled_sd=dict(zip(FIELDS, sd.tolist())),
    )

    pairs_global, metrics, rg_metric = [], {}, {}
    steps = 0
    strict_ok = False
    if k > 0:
        delta = vals_all[near_loc, None] - vals_all[far_loc]
        rg_delta = np.abs(rgs_all[near_loc, None] - rgs_all[far_loc])
        allowed = (np.abs(delta) <= caps).all(axis=2) & (rg_delta <= RG_CALIPER)
        cost = (
            ((delta / unit) ** 2 + (ranks[near_loc, None] - ranks[far_loc]) ** 2).sum(axis=2)
            + (rg_delta / RG_CALIPER) ** 2
        )
        strict_cost = np.where(allowed, cost, np.inf)
        try:
            i, j = _assignment(strict_cost, k)
            strict_ok = True
        except ValueError:
            i, j = _assignment(cost, k)
            strict_ok = False

        if strict_ok and k == N_STRATUM:
            order = np.argsort(strict_cost, axis=None, kind="stable")[:min(ALTERNATIVES, int(allowed.sum()))]
            l_cand, r_cand = np.unravel_index(order, strict_cost.shape)
            full_vals = np.column_stack([vals_all, rgs_all])
            cross_vals = np.column_stack([rmsd_all, absdr_all, vals_all])

            ref_pair_vals = None
            ref_near_vals = None
            if ref_pairs_global is not None and len(ref_pairs_global) == N_STRATUM:
                ref_a = [p[0] for p in ref_pairs_global]
                ref_b = [p[1] for p in ref_pairs_global]
                ref_pair_vals = np.array([
                    [[rows[idx][f] for f in (*FIELDS, "rg")] for idx in ref_a],
                    [[rows[idx][f] for f in (*FIELDS, "rg")] for idx in ref_b],
                ], float)  # (2, k, 5)
            if ref_near_global is not None and len(ref_near_global) == N_STRATUM:
                ref_near_vals = np.array(
                    [[rows[idx][f] for f in ("rmsd", "abs_dr", *FIELDS)] for idx in ref_near_global],
                    float,
                )  # (k, 6)

            def total_loss(batch_pair, batch_near_cross):
                sc = (
                    _batch_loss(batch_pair, SMD_LIMIT, STRATUM_KS_LIMIT)
                    + _rg_sign_penalty(batch_pair[:, 0, :, -1], batch_pair[:, 1, :, -1])
                )
                if ref_pair_vals is not None:
                    B = batch_pair.shape[0]
                    ref_bcast = np.broadcast_to(ref_pair_vals[None], (B, *ref_pair_vals.shape))
                    pooled = np.concatenate([ref_bcast, batch_pair], axis=2)  # (B, 2, 2k, 5)
                    sc = sc + 2.0 * _batch_loss(pooled, SMD_LIMIT, POOLED_KS_LIMIT)
                if ref_near_vals is not None:
                    B = batch_near_cross.shape[0]
                    ref_n = np.broadcast_to(ref_near_vals[None], (B, *ref_near_vals.shape))
                    cross_grp = np.stack([ref_n, batch_near_cross], axis=1)  # (B, 2, k, 6)
                    sc = sc + 0.15 * _batch_loss(cross_grp, 0.20, 0.35)
                return sc

            for _ in range(ROUNDS):
                a_loc, b_loc = near_loc[i], far_loc[j]
                x = full_vals[np.array([a_loc, b_loc])]
                xc = cross_vals[a_loc]
                cur_loss = float(total_loss(x[None], xc[None])[0])
                best = (cur_loss, None)
                for slot in range(k):
                    valid = (~np.isin(l_cand, np.delete(i, slot))) & (~np.isin(r_cand, np.delete(j, slot)))
                    cands = np.flatnonzero(valid)
                    if not len(cands):
                        continue
                    batch = np.broadcast_to(x, (len(cands), *x.shape)).copy()
                    batch[:, 0, slot] = full_vals[near_loc[l_cand[cands]]]
                    batch[:, 1, slot] = full_vals[far_loc[r_cand[cands]]]
                    batch_c = np.broadcast_to(xc, (len(cands), *xc.shape)).copy()
                    batch_c[:, slot] = cross_vals[near_loc[l_cand[cands]]]
                    sc = total_loss(batch, batch_c)
                    m_idx = int(np.argmin(sc))
                    if sc[m_idx] < best[0] - 1e-14:
                        best = (float(sc[m_idx]), (slot, cands[m_idx]))
                if best[1] is None:
                    break
                slot, cand_idx = best[1]
                i[slot], j[slot] = l_cand[cand_idx], r_cand[cand_idx]
                steps += 1

        a_loc, b_loc = near_loc[i], far_loc[j]
        full_vals = np.column_stack([vals_all, rgs_all])
        all_m = _metrics_for(full_vals, a_loc, b_loc, (*FIELDS, "rg"))
        metrics = {f: all_m[f] for f in FIELDS}
        rg_metric = all_m["rg"]
        rg_diff = rgs_all[a_loc] - rgs_all[b_loc]
        rg_metric["pos_count"] = int(np.sum(rg_diff > 1e-12))
        rg_metric["neg_count"] = int(np.sum(rg_diff < -1e-12))
        pairs_global = [[sub_idx[int(u)], sub_idx[int(v)]] for u, v in zip(a_loc, b_loc, strict=True)]

    gates = dict(
        count=(k == N_STRATUM),
        calipers=(
            bool(metrics)
            and all(metrics[f]["max_gap"] <= info["calipers"][f] for f in FIELDS)
            and rg_metric["max_gap"] <= RG_CALIPER + 1e-12
        ),
        smd=bool(metrics) and all(m["smd"] is not None and abs(m["smd"]) <= SMD_LIMIT
                                  for m in (*metrics.values(), rg_metric)),
        ks=bool(metrics) and all(m["ks"] <= STRATUM_KS_LIMIT for m in (*metrics.values(), rg_metric)),
        rg_sign=bool(rg_metric) and abs(rg_metric["pos_count"] - rg_metric["neg_count"]) <= 2,
    )
    reasons = [key for key, ok in gates.items() if not ok]
    info.update(
        metrics=metrics,
        rg_metric=rg_metric,
        gates=gates,
        reasons=reasons,
        ok=not reasons,
        exploratory=bool(reasons),
        balance_steps=steps,
    )
    return pairs_global, info


def match_target(rows):
    """Match 12 compact + 12 extended pairs for one target and compute pooled + cross-stratum diagnostics."""
    comp_pairs, comp_info = match_stratum(rows, "compact")
    comp_near = [p[0] for p in comp_pairs] if len(comp_pairs) == N_STRATUM else None
    ext_pairs, ext_info = match_stratum(
        rows, "extended", ref_near_global=comp_near,
        ref_pairs_global=comp_pairs if len(comp_pairs) == N_STRATUM else None,
    )
    pairs = comp_pairs + ext_pairs

    # Pooled near-vs-far balance across all 24 pairs
    a_all = np.array([p[0] for p in pairs], dtype=int)
    b_all = np.array([p[1] for p in pairs], dtype=int)
    vals = np.array([[r[k] for k in (*FIELDS, "rg")] for r in rows], float)
    pooled_m = _metrics_for(vals, a_all, b_all, (*FIELDS, "rg")) if len(pairs) else {}
    pooled_gates = dict(
        count=(len(pairs) == N_PAIRS),
        smd=bool(pooled_m) and all(m["smd"] is not None and abs(m["smd"]) <= SMD_LIMIT for m in pooled_m.values()),
        ks=bool(pooled_m) and all(m["ks"] <= POOLED_KS_LIMIT + 1e-12 for m in pooled_m.values()),
    )

    # Cross-stratum balance on the selected near cases (compact near vs extended near)
    a_comp = np.array([p[0] for p in comp_pairs], dtype=int)
    a_ext = np.array([p[0] for p in ext_pairs], dtype=int)
    near_fields = ("rmsd", "abs_dr", *FIELDS)
    near_vals = np.array([[r[k] for k in near_fields] for r in rows], float)
    cross_near = _metrics_for(near_vals, a_comp, a_ext, near_fields) if len(a_comp) and len(a_ext) else {}

    ok = comp_info["ok"] and ext_info["ok"] and all(pooled_gates.values())
    return pairs, dict(
        ok=ok,
        exploratory=not ok,
        strata=dict(compact=comp_info, extended=ext_info),
        pooled=dict(metrics=pooled_m, gates=pooled_gates),
        cross_near=cross_near,
    )


def _self_test():
    rng = np.random.default_rng(42)
    rows = []
    for stratum, sign in (("compact", -1.0), ("extended", 1.0)):
        for band, r_lo, r_hi in (("near", 1.8, 3.2), ("far", 4.8, 7.2)):
            for i in range(256):
                dr = sign * rng.uniform(0.12, 0.38)
                clash = float(rng.uniform(1.0, 8.0))
                local = float(clash * rng.uniform(0.25, 0.55))
                backbone = float(local * rng.uniform(0.1, 0.35))
                rows.append(dict(
                    stratum=stratum,
                    band=band,
                    rmsd=float(rng.uniform(r_lo, r_hi)),
                    rg=float(10.0 + dr),
                    abs_dr=abs(float(dr)),
                    strain=float(rng.normal(25.0, 1.5)),
                    clash=clash,
                    local=local,
                    backbone=backbone,
                ))
    pairs, info = match_target(rows)
    assert len(pairs) == N_PAIRS and info["ok"], f"matcher self-test failed: {info}"
    ids = [i for p in pairs for i in p]
    assert len(set(ids)) == 2 * N_PAIRS
    # Shifted infeasible pool must be flagged exploratory (never silently pass)
    shifted = [dict(r, strain=r["strain"] + (8.0 if r["band"] == "far" else 0.0)) for r in rows]
    _, info_bad = match_target(shifted)
    assert info_bad["exploratory"] and not info_bad["ok"]
    print("[PASS] capacity_match self-test: 24 balanced compact+extended pairs + shifted failure detected")


if __name__ == "__main__":
    _self_test()
