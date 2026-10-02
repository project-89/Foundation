#!/usr/bin/env python3
"""v0.8 dev probe A4 (dev seeds 101-108): calibrate the novelty threshold on the REAL CRM register keys.
Runs the W1 bandit suite with v0.7's addressing (theta 0.50, no gate) and logs, for every presentation, the match to the
cue's own register(s) (if carved) and the best match to any other register. Then, over theta: false-familiar = a cue
without its own register whose best other-match >= theta; false-novel = a cue WITH its own register whose own-match <
theta; misroute = own register exists but another register matches higher and >= theta."""
import json, os, sys
import multiprocessing as mp
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import probe_a3_bandit as P  # noqa: E402


def job(seed):
    P.G.build = P.build
    P.G.ARMS["a3-v07"] = dict(kind="osc", triad=True, roles=("native",))
    P.G.suite_bandit("a3-v07", "native", seed, P.G.CFG["per_cue"])
    lr = P._BUILT[-1]
    return seed, lr.match_log


if __name__ == "__main__":
    with mp.get_context("spawn").Pool(8) as pool:
        res = dict(pool.map(job, range(101, 109)))
    own = np.array([o for s in res for (_, o, x) in res[s] if o is not None])
    oth_when_own = np.array([(o, x if x is not None else 0.0) for s in res for (_, o, x) in res[s] if o is not None])
    nov = np.array([x for s in res for (_, o, x) in res[s] if o is None and x is not None])
    print(f"presentations with own register: {len(own)}; own-match mean {own.mean():.3f} p05 {np.quantile(own,0.05):.3f} p10 {np.quantile(own,0.10):.3f} p25 {np.quantile(own,0.25):.3f}")
    print(f"presentations without own register (novel, some register carved): {len(nov)}; best other-match mean {nov.mean():.3f} p90 {np.quantile(nov,0.90):.3f} p95 {np.quantile(nov,0.95):.3f} max {nov.max():.3f}")
    grid = {}
    for th in (0.35, 0.4, 0.45, 0.5, 0.55, 0.6):
        ff = float(np.mean(nov >= th)); fn = float(np.mean(own < th))
        mr = float(np.mean((oth_when_own[:, 1] > oth_when_own[:, 0]) & (oth_when_own[:, 1] >= th)))
        grid[th] = (round(ff, 4), round(fn, 4), round(mr, 4))
    print("theta -> (false-familiar, false-novel, misroute):", grid)
    per_seed = {s: {"own_p05": round(float(np.quantile([o for (_, o, x) in res[s] if o is not None], 0.05)), 3),
                    "novel_p95": round(float(np.quantile([x for (_, o, x) in res[s] if o is None and x is not None], 0.95)), 3)}
                for s in res}
    print("per seed:", per_seed)
    json.dump({"grid": grid, "per_seed": per_seed, "n_own": len(own), "n_novel": len(nov)},
              open(os.path.join(HERE, "artifacts", "dev", "probe_a4_calibrate.json"), "w"), indent=1)
