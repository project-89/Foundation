"""11.354: TWO TRAINED ORGANISMS ARE THE SAME, IN THE SLOW VARIABLES TOO (passive; unpickles only, no dynamics).
same_run.py's digest covers the couplings, the fast state, the homes in use, the counters, the age and the bells. This
adds what 11.353 found it leaves out: confidence, surprise, the context rows and usual matches, the reward trace and
its stamp, the cue's clock and usual gap, the surprise's clock, the last reward, the boosts left and the avoidance notes.
usage: slow_same.py SNAPSHOT_STUDIES PKL_A PKL_B     last line "slow: same" or "slow: DIFFERENT"; exit status 0 only if same.
Shown to say "same" and "DIFFERENT" in development (11.354): same on a life as built against `keep_recall` alone;
DIFFERENT on 11.351's twin, whose stamps of time differ."""
import os
import pickle
import sys

import numpy as np

FIELDS = ["body.C", "substrate.state", "substrate.elapsed", "substrate.bank_state", "filing.in_use", "filing.confidence",
          "filing.surprise", "filing.last_used", "body.ctx_w", "body.ctx_usual", "body.reward_trace", "body.reward_trace_t",
          "body.cue_period", "body.cue_heard_t", "body.key_weight", "_surprise_t", "_last_rewarded", "_boost_left", "_avoid",
          "_trials"]


def get(o, path):
    for part in path.split("."):
        o = getattr(o, part, None)
        if o is None:
            return None
    return o


def compare(a, b):
    same, differ = [], []
    for f in FIELDS:
        x, y = get(a, f), get(b, f)
        if x is None and y is None:
            same.append(f + " (absent in both)")
            continue
        if x is None or y is None:
            differ.append(f"{f}: present in one only")
            continue
        if isinstance(x, dict) or isinstance(y, dict):
            bad = [k for k in set(x) | set(y)
                   if k not in x or k not in y or not np.array_equal(np.asarray(x[k]), np.asarray(y[k]))]
            (differ.append(f"{f}: {len(bad)} entries") if bad else same.append(f))
            continue
        xa, ya = np.asarray(x), np.asarray(y)
        if xa.shape == ya.shape and bool(np.array_equal(xa, ya, equal_nan=True)):
            same.append(f)
        elif xa.shape != ya.shape:
            differ.append(f"{f}: shape {xa.shape} against {ya.shape}")
        else:
            xc, yc = xa.astype(complex), ya.astype(complex)
            bad = ~((xc == yc) | (np.isnan(xc) & np.isnan(yc)))
            differ.append(f"{f}: {int(bad.sum())} of {xa.size} entries, largest difference {float(np.nanmax(np.abs(xc - yc))):.3g}")
    sa, sb = dict(a.filing.stats), dict(b.filing.stats)
    counters = {k: (sa.get(k, 0), sb.get(k, 0)) for k in sorted(set(sa) | set(sb)) if sa.get(k, 0) != sb.get(k, 0)}
    return same, differ, counters


def main(argv):
    studies, pa, pb = argv[:3]
    sys.path[:0] = [os.path.join(studies, "d1213_law")]
    import run_probe  # noqa: F401  (its imports put the organism package on the path, as pm_report.py does)
    with open(pa, "rb") as f:
        a = pickle.load(f)
    with open(pb, "rb") as f:
        b = pickle.load(f)
    same, differ, counters = compare(a, b)
    print("equal:", ", ".join(same))
    print("different:", "; ".join(differ) if differ else "nothing")
    print("counters that differ:", counters if counters else "none")
    ok = not differ and not counters
    print("slow: same" if ok else "slow: DIFFERENT")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
