"""Within-target case selection from initial costs only, before scoring.

The candidate order is fixed by the generator. Every assignment minimizes
a specified additive cost for a fixed cardinality. The bounded search for
balance need not find every possible balanced set. Failure gives exploratory
pairs only, never permission to relax a gate or draw more candidates.
"""
import numpy as np
from scipy.optimize import linear_sum_assignment

N_PAIRS = 24
FIELDS = ("strain", "clash", "local", "backbone")
ABSOLUTE = (1., .5, .5, .5)
CLASH_CAP = 18.
SD_CAP = .5
SMD_LIMIT = .10
KS_LIMIT = 4 / N_PAIRS
BALANCE_STEPS = 8


def _assignment(cost, k):
    """Zero-cost dummy rows and columns force exactly k real edges."""
    m, n = cost.shape
    full = np.zeros((m+n-k, m+n-k))
    full[:m, :n] = cost
    full[m:, n:] = np.inf
    i, j = linear_sum_assignment(full)
    real = (i < m) & (j < n)
    return i[real], j[real]


def _balance(values, a, b, scale):
    """Measure raw matched margins and propose signed costs for the next solve."""
    metrics = {}
    penalty = np.zeros(len(values))
    for key, x, unit in zip(FIELDS, values.T, scale, strict=True):
        left, right = x[a], x[b]
        delta = left - right
        # Use within-band sample variances, with no contribution from the mean gap.
        spread = 0.
        if len(a) > 1:
            spread = np.sqrt(((left-left[0]).var(ddof=1) + (right-right[0]).var(ddof=1))/2)
        gap = delta.mean()
        smd = float(gap/spread) if spread else (0. if gap == 0. else None)

        # Right-continuous empirical CDFs count all ties at a threshold together.
        t = np.unique(np.concatenate((left, right)))
        counts = np.searchsorted(np.sort(left), t, side="right") - np.searchsorted(
            np.sort(right), t, side="right")
        u = np.argmax(abs(counts))
        jump = float(counts[u]/len(a))
        metrics[key] = dict(near_mean=float(left.mean()), far_mean=float(right.mean()),
                            smd=smd, ks=abs(jump), max_gap=float(max(abs(delta))))
        # The next assignment pays this penalty for near rows and its negative
        # for far rows. Counter the mean gap and excess mass at the worst KS cut.
        penalty += (gap/unit)*((x-left[0])/unit)
        if abs(jump) > KS_LIMIT:
            penalty += jump*(x <= t[u])
    return metrics, penalty


def match(rows):
    """Return disjoint [near, far] row indices and JSON-ready balance checks."""
    values = np.array([[r[k] for k in FIELDS] for r in rows], float).reshape(-1, len(FIELDS))
    band = np.array([r["band"] for r in rows], dtype=str)
    if not np.isfinite(values).all() or not np.isin(band, ("near", "far")).all():
        raise ValueError("unknown band or nonfinite matching cost")

    ceiling = min(CLASH_CAP, float(np.median(values[:, 1]))) if rows else CLASH_CAP
    low = values[:, 1] <= ceiling
    groups = ("near", "far")
    near, far = [np.flatnonzero(low & (band == s)) for s in groups]
    k = min(N_PAIRS, len(near), len(far))
    sd = values[low].std(axis=0, ddof=1) if low.sum() > 1 else np.zeros(len(FIELDS))
    caps = np.minimum(ABSOLUTE, SD_CAP*sd)
    scale = np.where(sd > 0., sd, 1.)  # Constant coordinates contribute zero.
    info = dict(counts={s:int(np.sum(band == s)) for s in groups},
                eligible=dict(near=len(near), far=len(far)), n_pairs=k, clash_limit=ceiling,
                calipers=dict(zip(FIELDS, caps.tolist())), pooled_sd=dict(zip(FIELDS, sd.tolist())),
                limits=dict(n_pairs=N_PAIRS, clash=CLASH_CAP, sd=SD_CAP, absolute=list(ABSOLUTE),
                            abs_smd=SMD_LIMIT, ks=KS_LIMIT, balance_steps=BALANCE_STEPS))
    pairs, metrics = [], {}
    steps = 0
    if k:
        cost = np.zeros((len(near), len(far)))
        allowed = np.ones(cost.shape, bool)
        for x, unit, cap in zip(values.T, scale, caps, strict=True):
            delta = x[near, None] - x[far]
            cost += (delta/unit)**2
            allowed &= abs(delta) <= cap
        strict = np.where(allowed, cost, np.inf)
        try:
            i, j = _assignment(strict, k)
        except ValueError:  # No k disjoint edges inside all four calipers.
            i, j = _assignment(cost, k)
        a, b = near[i], far[j]
        metrics, change = _balance(values, a, b, scale)
        first = a, b, metrics
        penalty = np.zeros(len(values))
        if k == N_PAIRS and allowed[i, j].all():
            while steps < BALANCE_STEPS and not all(_gates(metrics).values()):
                steps += 1
                penalty += change
                i, j = _assignment(strict + penalty[near, None] - penalty[far], k)
                a, b = near[i], far[j]
                metrics, change = _balance(values, a, b, scale)
            if not all(_gates(metrics).values()):
                a, b, metrics = first
        pairs = np.column_stack((a, b)).tolist()

    gates = dict(count=k == N_PAIRS,
                 calipers=bool(metrics) and all(metrics[key]["max_gap"] <= cap
                                                for key, cap in info["calipers"].items()),
                 **_gates(metrics))
    reasons = [key for key, passed in gates.items() if not passed]
    info.update(metrics=metrics, gates=gates, reasons=reasons, ok=not reasons,
                exploratory=bool(reasons), balance_steps=steps)
    return pairs, info


def _gates(metrics):
    return dict(smd=bool(metrics) and all(m["smd"] is not None and abs(m["smd"]) <= SMD_LIMIT
                                          for m in metrics.values()),
                ks=bool(metrics) and all(m["ks"] <= KS_LIMIT for m in metrics.values()))


def _self_test():
    """Synthetic matched, one-sided and low-overlap pools."""
    def pool(shift):
        return [dict(band=band, strain=.1*i + (shift if band == "far" else 0.),
                     clash=2., local=1., backbone=.5)
                for i in range(N_PAIRS) for band in ("near", "far")]

    rows = pool(0.)
    pairs, info = match(rows)
    assert info["ok"] and len(pairs) == N_PAIRS
    assert sorted(i for pair in pairs for i in pair) == list(range(len(rows)))
    assert match([dict(r, score=-i) for i, r in enumerate(rows)]) == (pairs, info)
    assert match(pool(.11))[1]["reasons"] == ["smd"]
    pairs, info = match(pool(10.))
    assert info["exploratory"] and not info["gates"]["calipers"] and len(pairs) == N_PAIRS
    rows[0]["clash"] = 100.
    pairs, info = match(rows)
    assert not info["gates"]["count"] and len(pairs) == N_PAIRS-1


if __name__ == "__main__":
    _self_test()
