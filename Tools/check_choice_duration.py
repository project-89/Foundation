"""Exploratory only. Do the successes survive a longer wait? Keep decisions frozen."""
from pathlib import Path
import sys

import numpy as np

from check_choice_convergence import reference
from partner_physics import TOL, capital, params, start
from partner_trial import unpack
from port_study import get, put


def follow(folder):
    worlds = get(folder/"paths.json.gz")["worlds"]
    chosen = np.array(get(folder/"forecasts.json.gz")["arms"]["primary"]["action"])
    b, seed, v, p = unpack(worlds)
    w = params(b, v, p)[0]
    c0 = capital(start(seed, False)[:, None], w)[:, 0, 0]
    times = (24, 48, 72, 96)
    path = reference(b, seed, v, p, 1e-11, times)
    metrics = capital(path, w)
    c = metrics[:, :, :, 0]
    f = path[:, :, :, -1]
    if path[..., 5:13].min() <= 0:
        raise ValueError("coupling domain")
    good = ((c > c0[:, None, None]+TOL) & (c > c[:, :1, :]+TOL) &
            (f > f[:, :1, :]+TOL))
    idx = np.arange(len(chosen))
    picked = c[idx, chosen]
    opened = chosen > 0
    best = np.max(np.where(good, c, 0.), axis=1)
    wins = (picked >= best-TOL) & good[idx, chosen]
    return dict(times=times, c0=c0, capital=metrics, energy=f, selected=chosen,
                min_K=path[..., 5:13].min(), opportunities=good.any(axis=1).sum(axis=0),
                retained=good[idx, chosen][opened].sum(axis=0),
                still_best=wins[opened].sum(axis=0),
                continued=(np.diff(picked[opened], axis=1)>TOL).sum(axis=0),
                mean_ratio=(picked[opened]/c0[opened,None]).mean(axis=0))


if __name__ == "__main__":
    put(Path(sys.argv[2]), follow(Path(sys.argv[1])))
