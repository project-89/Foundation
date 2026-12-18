"""Lexicographic feasibility-first compact/extended pairing & balance matcher.

Blind to all folding energies and polar rewards. Selects within each target:
- N_STRATUM = 12 over-compact (near, far) pairs (both Rg <= R0 - 0.10)
- N_STRATUM = 12 over-extended (near, far) pairs (both Rg >= R0 + 0.10)
Matched on the four steric/strain fields (strain, clash, local, backbone) PLUS
strict pairwise radius matching |Rg_near - Rg_far| <= 0.05 A and balanced sign
of (Rg_near - Rg_far).

Optimization order (strictly lexicographic):
  1. Disjoint pairs satisfying all individual calipers.
  2. Minimize hard mandatory violations (within-stratum SMD/KS/rg_sign + pooled SMD/KS).
  3. Once mandatory violations reach zero, permit ONLY feasibility-preserving moves,
     optimizing cross-near balance and smooth within-limit discrepancies.
  4. Deterministic index tie-breaking.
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
ROUNDS = 48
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


def _batch_smd_ks(groups):
    # groups shape: (B, 2, k, F)
    near, far = groups[:, 0], groups[:, 1]
    spread = np.sqrt((near.var(axis=1, ddof=1) + far.var(axis=1, ddof=1)) / 2.0)
    gap = np.abs(near.mean(axis=1) - far.mean(axis=1))
    smd = np.where(spread > 0.0, gap / np.maximum(spread, 1e-12), np.where(gap == 0.0, 0.0, 1e6))
    n_k = near.shape[1]
    vals = np.concatenate([near, far], axis=1)
    order = np.argsort(vals, axis=1)
    ordered = np.take_along_axis(vals, order, axis=1)
    excess = np.cumsum(np.where(order < n_k, 1, -1), axis=1)
    excess[:, :-1][ordered[:, :-1] == ordered[:, 1:]] = 0
    ks = np.max(np.abs(excess), axis=1) / n_k
    return smd, ks


def _batch_viol_and_smooth(groups, smd_lim, ks_lim):
    smd, ks = _batch_smd_ks(groups)
    viol = (
        np.maximum(0.0, smd - smd_lim) ** 2
        + np.maximum(0.0, ks - ks_lim - 1e-12) ** 2
    ).sum(axis=1)
    smooth = (smd ** 2 + ks ** 2).sum(axis=1)
    return viol, smooth


def _rg_sign_viol_and_smooth(rg_near, rg_far):
    diff = rg_near - rg_far
    pos = np.sum(diff > 1e-12, axis=-1)
    neg = np.sum(diff < -1e-12, axis=-1)
    imbalance = np.abs(pos - neg).astype(float)
    return np.maximum(0.0, imbalance - 2.0) ** 2, 0.01 * (imbalance ** 2)


def match_stratum(rows, stratum, ref_near_global=None, ref_pairs_global=None):
    """Match N_STRATUM disjoint [near, far] pairs within one radius-sign stratum."""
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
                ], float)
            if ref_near_global is not None and len(ref_near_global) == N_STRATUM:
                ref_near_vals = np.array(
                    [[rows[idx][f] for f in ("rmsd", "abs_dr", *FIELDS)] for idx in ref_near_global],
                    float,
                )

            def eval_lex(batch_pair, batch_near_cross):
                v_st, s_st = _batch_viol_and_smooth(batch_pair, SMD_LIMIT, STRATUM_KS_LIMIT)
                v_rg, s_rg = _rg_sign_viol_and_smooth(batch_pair[:, 0, :, -1], batch_pair[:, 1, :, -1])
                viol = v_st + v_rg
                sec = s_st + s_rg
                if ref_pair_vals is not None:
                    B = batch_pair.shape[0]
                    ref_bcast = np.broadcast_to(ref_pair_vals[None], (B, *ref_pair_vals.shape))
                    pooled = np.concatenate([ref_bcast, batch_pair], axis=2)
                    v_pl, s_pl = _batch_viol_and_smooth(pooled, SMD_LIMIT, POOLED_KS_LIMIT)
                    viol = viol + 2.0 * v_pl
                    sec = sec + 2.0 * s_pl
                if ref_near_vals is not None:
                    B = batch_near_cross.shape[0]
                    ref_n = np.broadcast_to(ref_near_vals[None], (B, *ref_near_vals.shape))
                    cross_grp = np.stack([ref_n, batch_near_cross], axis=1)
                    v_cr, s_cr = _batch_viol_and_smooth(cross_grp, 0.20, 0.35)
                    # Cross-near NEVER enters mandatory viol; only breaks ties once viol == 0.
                    sec = sec + 0.15 * (v_cr + 1e-4 * s_cr)
                return viol, sec

            for _ in range(ROUNDS):
                a_loc, b_loc = near_loc[i], far_loc[j]
                x = full_vals[np.array([a_loc, b_loc])]
                xc = cross_vals[a_loc]
                v0, s0 = eval_lex(x[None], xc[None])
                best_v, best_s, best_move = float(v0[0]), float(s0[0]), None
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
                    vc, sc = eval_lex(batch, batch_c)
                    # Strictly lexicographic:
                    # 1. While mandatory violation > 0, minimize vc ONLY (deterministic first-index tie break).
                    # 2. Once mandatory violation == 0, permit ONLY vc == 0 moves and optimize sec.
                    if best_v > 0.0:
                        pick_rel = int(np.argmin(vc))
                        if float(vc[pick_rel]) < best_v - 1e-14:
                            best_v, best_s = float(vc[pick_rel]), float(sc[pick_rel])
                            best_move = (slot, int(cands[pick_rel]))
                    else:
                        feas = np.flatnonzero(vc == 0.0)
                        if len(feas):
                            pick_rel = int(feas[int(np.argmin(sc[feas]))])
                            if float(sc[pick_rel]) < best_s - 1e-14:
                                best_v, best_s = 0.0, float(sc[pick_rel])
                                best_move = (slot, int(cands[pick_rel]))
                if best_move is None:
                    break
                slot, cand_idx = best_move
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
            and all(metrics[f]["max_gap"] <= info["calipers"][f] + 1e-12 for f in FIELDS)
            and rg_metric["max_gap"] <= RG_CALIPER + 1e-12
        ),
        smd=bool(metrics) and all(m["smd"] is not None and abs(m["smd"]) <= SMD_LIMIT
                                  for m in (*metrics.values(), rg_metric)),
        ks=bool(metrics) and all(m["ks"] <= STRATUM_KS_LIMIT + 1e-12
                                 for m in (*metrics.values(), rg_metric)),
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


def _eval_pooled(rows, pairs):
    a_all = np.array([p[0] for p in pairs], dtype=int)
    b_all = np.array([p[1] for p in pairs], dtype=int)
    vals = np.array([[r[k] for k in (*FIELDS, "rg")] for r in rows], float)
    pooled_m = _metrics_for(vals, a_all, b_all, (*FIELDS, "rg")) if len(pairs) else {}
    pooled_gates = dict(
        count=(len(pairs) == N_PAIRS),
        smd=bool(pooled_m) and all(m["smd"] is not None and abs(m["smd"]) <= SMD_LIMIT for m in pooled_m.values()),
        ks=bool(pooled_m) and all(m["ks"] <= POOLED_KS_LIMIT + 1e-12 for m in pooled_m.values()),
    )
    return pooled_m, pooled_gates


def match_target(rows):
    """Match 12 compact + 12 extended pairs for one target with lexicographic feasibility."""
    comp_pairs, comp_info = match_stratum(rows, "compact")
    comp_near = [p[0] for p in comp_pairs] if len(comp_pairs) == N_STRATUM else None
    ext_pairs, ext_info = match_stratum(
        rows, "extended", ref_near_global=comp_near,
        ref_pairs_global=comp_pairs if len(comp_pairs) == N_STRATUM else None,
    )
    pairs = comp_pairs + ext_pairs
    pooled_m, pooled_gates = _eval_pooled(rows, pairs)

    # Deterministic symmetric fallback pass: if both strata pass individually but pooled
    # still has a violation, allow compact to re-optimize lexicographically against extended.
    second_pass = False
    if comp_info["ok"] and ext_info["ok"] and not all(pooled_gates.values()):
        ext_near = [p[0] for p in ext_pairs]
        c2, c2_info = match_stratum(rows, "compact", ref_near_global=ext_near, ref_pairs_global=ext_pairs)
        p2 = c2 + ext_pairs
        pm2, pg2 = _eval_pooled(rows, p2)
        if c2_info["ok"] and sum(pg2.values()) >= sum(pooled_gates.values()):
            comp_pairs, comp_info = c2, c2_info
            pairs, pooled_m, pooled_gates = p2, pm2, pg2
            second_pass = True

    a_comp = np.array([p[0] for p in comp_pairs], dtype=int)
    a_ext = np.array([p[0] for p in ext_pairs], dtype=int)
    near_fields = ("rmsd", "abs_dr", *FIELDS)
    near_vals = np.array([[r[k] for k in near_fields] for r in rows], float)
    cross_near = _metrics_for(near_vals, a_comp, a_ext, near_fields) if len(a_comp) and len(a_ext) else {}

    ok = comp_info["ok"] and ext_info["ok"] and all(pooled_gates.values())
    return pairs, dict(
        ok=ok,
        exploratory=not ok,
        second_pass=second_pass,
        strata=dict(compact=comp_info, extended=ext_info),
        pooled=dict(metrics=pooled_m, gates=pooled_gates),
        cross_near=cross_near,
    )


def _self_test():
    rng = np.random.default_rng(42)
    rows = []
    for stratum, sign in (("compact", -1.0), ("extended", 1.0)):
        for band, r_lo, r_hi in (("near", 1.8, 3.2), ("far", 4.8, 7.2)):
            for _ in range(256):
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
    shifted = [dict(r, strain=r["strain"] + (8.0 if r["band"] == "far" else 0.0)) for r in rows]
    _, info_bad = match_target(shifted)
    assert info_bad["exploratory"] and not info_bad["ok"]
    print("[PASS] backbone_match self-test: 24 balanced pairs + shifted failure detected")


if __name__ == "__main__":
    _self_test()
