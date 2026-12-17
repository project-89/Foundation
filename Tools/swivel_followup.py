"""Explore the same fixed-seat delays with equal post-change recovery windows."""
from pathlib import Path
import sys

import numpy as np

from free_latch import initial, step
from latch_outcomes import EPS, evaluate, targets
from port_study import get, put
from reversible_swivel import SAMPLES
from swivel_study import unpack


def study(folder):
    data = get(folder/"motions.json.gz")
    ref = get(folder/"alternatives.json.gz")
    delay = get(folder/"delay.json.gz")
    rows = data["rows"]
    seed, par, _ = unpack(rows)
    c0 = evaluate(initial(seed)[:, None], par)[0][:, 0, 0]
    fixed = data["primary"]["runs"]["fixed"]
    incumbent = np.asarray(fixed["states"])[:, :, :16]
    ticks = fixed["ticks"]
    # Column 0 returns to the anchor at original time zero. Extend it in parallel.
    # Column 1 is the incumbent. Columns 2:6 reuse the exact two paired interventions.
    anchor = np.asarray(ref["primary"])[:, 0, 0].copy()
    anchor0 = np.asarray(ref["primary"])[:, 0, 2]
    last = 0
    results = dict(raw={})
    for t in (0, 2, 4, 8, 12, 16, 24, 32):
        for _ in range(ticks*(t-last)):
            anchor = step(anchor, par, 1./ticks, clamp=True)
        last = t
        others = np.asarray(delay["raw"]["delays"][str(t)]["states"])[:, :, 0]
        start = np.concatenate((anchor[:, None], incumbent[:, SAMPLES.index(t), None], others), axis=1)
        batch = start.reshape(-1, 16)
        panel = tuple(np.repeat(q, 6, axis=0) for q in par)
        save = [start]
        for k in range(48*ticks):
            batch = step(batch, panel, 1./ticks, clamp=True)
            if k+1 in (24*ticks, 48*ticks):
                save.append(batch.reshape(start.shape))
            if k+1 == (48-t)*ticks:
                np.testing.assert_allclose(batch[::6], anchor0, rtol=0, atol=1.e-9)
                np.testing.assert_allclose(batch[1::6], incumbent[:, -1], rtol=0, atol=1.e-9)
        raw = np.stack(save, axis=2)
        results["raw"][t] = raw
        value = targets(raw, par, c0)["value"]
        if t == 0:
            np.testing.assert_allclose(value[:, 2:], delay["raw"]["delays"]["0"]["margins"], atol=1e-9, rtol=0)
        def count(options):
            best = options.max(axis=1)
            return dict(positive=(best > EPS).sum(), better=(best > np.maximum(0., value[:, 1])+EPS).sum())
        results[str(t)] = dict(untouched=count(value[:, 2:4]), top_up=count(value[:, 4:]))
    return results


if __name__ == "__main__":
    put(Path(sys.argv[2]), study(Path(sys.argv[1])))
