"""Post hoc only. Separate partner identity, delay and dormant link depletion."""
from pathlib import Path
import sys

import numpy as np

from free_latch import initial, step
from latch_outcomes import EPS, evaluate, targets
from partner_physics import FSCALE
from port_study import get, put
from reversible_swivel import SAMPLES
from swivel_study import unpack


def alternatives(path, par, first, t, ticks):
    """Two alternatives per row, with and without an external coupling top-up."""
    n = len(path)
    tips = (first[:, None]+np.arange(2)) % 3   # first is one-based, tips zero-based
    keys = np.tile(tips, (1, 2))
    batch = np.repeat(path[:, SAMPLES.index(t), :16], 4, axis=0)
    rows = np.arange(4*n)
    batch[:, :3] = (1.5*np.eye(3)-.5)[keys.ravel()]
    fill = rows % 4 >= 2
    slot = 10+keys.ravel()
    batch[fill, slot[fill]] = path[rows[fill]//4, 0, slot[fill]]
    panel = tuple(np.repeat(q, 4, axis=0) for q in par)
    at = batch.copy()
    if t >= 24:
        prev = np.repeat(path[:, SAMPLES.index(24), :16], 4, axis=0)
    for k in range(t*ticks, 48*ticks):
        batch = step(batch, panel, 1./ticks, clamp=True)
        if k+1 == 24*ticks:
            prev = batch
    return tips, np.stack([at, prev, batch], axis=1).reshape(n, 4, 3, 16)


def study(folder):
    data = get(folder/"motions.json.gz")
    result = get(folder/"results.json")["primary"]
    runs = data["primary"]["runs"]
    seed, par, _ = unpack(data["rows"])
    first = np.asarray(result["codes"]["first"])
    ticks = runs["fixed"]["ticks"]
    ref = get(folder/"alternatives.json.gz")
    c0 = evaluate(initial(seed)[:, None], par)[0][:, 0, 0]
    q = targets(np.asarray(ref["primary"]), par, c0)
    held = np.asarray(runs["fixed"]["states"])
    ids = np.arange(len(first))
    value = q["value"]
    incumbent = value[ids, first]
    repairable = (value.max(axis=1) > EPS) & (value.max(axis=1) > incumbent+EPS)
    final = np.asarray(result["codes"]["memory"])
    changed = (final > 0) & (final != first)
    departure = np.full(len(first), np.inf)
    for k, i, code in runs["memory"]["events"]:
        departure[i] = min(departure[i], k/ticks)
    left = np.isfinite(departure)
    if not np.all((final[left] != first[left])):
        raise ValueError("departures include returns, report separately")
    ratio, stats, raw = {}, {}, {}
    for t in (0, 2, 4, 8, 12, 16, 24, 32):
        tips, paths = alternatives(held, par, first, t, ticks)
        cap, f = evaluate(paths[:, :, 1:], par)
        end = cap[:, :, 1, 0]
        gain = np.stack(((end-c0[:, None])/c0[:, None],
                         (end-q["C"][:, :1, 2])/c0[:, None],
                         (end-cap[:, :, 0, 0])/c0[:, None],
                         (f[:, :, 1]-q["F"][:, :1, 2])/FSCALE), axis=2)
        u = gain.min(axis=2)
        if t == 0:
            np.testing.assert_allclose(u[:, :2], value[ids[:, None], tips+1], rtol=0., atol=1e-9)
        raw[t] = dict(states=paths, margins=u)
        ratio[t] = float(np.median(held[ids[:,None], SAMPLES.index(t), 10+tips] /
                                   held[ids[:,None], 0, 10+tips]))
        stats[t] = {}
        for label, scores in (("untouched", u[:, :2]), ("top_up", u[:, 2:])):
            other = scores.max(axis=1)
            better = (other > EPS) & (other > incumbent+EPS)
            stats[t][label] = dict(any_profitable=(other > EPS).sum(),
                better=better.sum(), retained=(repairable & better).sum(),
                median_margin=np.median(other), mean_margin=np.mean(other),
                better_among_left=(better & left).sum())
    p = par[2]
    def group(mask):
        selected = final[mask]-1
        a = ids[mask]
        return dict(n=mask.sum(), stiffest_first=(p[mask].argmax(axis=1)+1 == first[mask]).sum(),
                    profitable_first=(incumbent[mask] > EPS).sum(), repairable=repairable[mask].sum(),
                    softer=(p[a, selected] < p[a, first[mask]-1]).sum() if np.all(selected >= 0) else None,
                    softest=(p[mask].argmin(axis=1) == selected).sum() if np.all(selected >= 0) else None,
                    exit_times=np.percentile(departure[mask], [0, 25, 50, 75, 100]) if mask.any() else [],
                    after16=(departure[mask] >= 16).sum())
    return dict(switched=group(changed), departed=group(left), unresolved=group(final == 0),
                strength_ratio=ratio, alternatives=stats,
                raw=dict(delays=raw, tips=tips, departed=ids[left], departure=departure[left]))


if __name__ == "__main__":
    put(Path(sys.argv[2]), study(Path(sys.argv[1])))
