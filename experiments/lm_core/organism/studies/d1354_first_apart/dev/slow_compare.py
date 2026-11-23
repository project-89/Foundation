"""development only: compare two stored organisms in the fast state, the couplings AND the slow variables that
same_run.py's digest leaves out. usage (cwd anywhere): slow_compare.py PKL_A PKL_B   (unpickles only; no dynamics)"""
import os, pickle, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
S = os.path.join(HERE, "tree", "experiments", "lm_core", "organism", "studies")
sys.path[:0] = [os.path.join(S, "d1213_law")]
import run_probe  # noqa: E402,F401
a, b = (pickle.load(open(p, "rb")) for p in sys.argv[1:3])
def get(o, path):
    for part in path.split("."):
        o = getattr(o, part, None)
        if o is None:
            return None
    return o
FIELDS = ["body.C", "substrate.state", "substrate.elapsed", "substrate.bank_state", "filing.in_use", "filing.confidence",
          "filing.surprise", "filing.last_used", "body.ctx_w", "body.ctx_usual", "body.reward_trace", "body.reward_trace_t",
          "body.cue_period", "body.cue_heard_t", "body.key_weight", "_surprise_t", "_last_rewarded", "_boost_left", "_avoid", "_trials"]
same, differ = [], []
for f in FIELDS:
    x, y = get(a, f), get(b, f)
    if x is None and y is None:
        same.append(f + " (absent in both)"); continue
    if isinstance(x, dict) or isinstance(y, dict):
        x, y = x or {}, y or {}
        bad = [k for k in set(x) | set(y) if k not in x or k not in y or not np.array_equal(np.asarray(x[k]), np.asarray(y[k]))]
        eq = not bad; d = "" if eq else f"{len(bad)} entries"
    else:
        xa, ya = np.asarray(x), np.asarray(y)
        eq = xa.shape == ya.shape and bool(np.array_equal(xa, ya, equal_nan=True))
        d = "" if eq else (f"shape {xa.shape} vs {ya.shape}" if xa.shape != ya.shape else
                           f"{int(np.sum(~((xa == ya) | (np.isnan(xa.astype(float)) & np.isnan(ya.astype(float))))))} of {xa.size} entries, largest difference {float(np.nanmax(np.abs(xa.astype(complex) - ya.astype(complex)))):.3g}")
    (same if eq else differ).append(f if eq else f"{f}: {d}")
sa, sb = dict(a.filing.stats), dict(b.filing.stats)
ks = sorted(k for k in set(sa) | set(sb) if sa.get(k, 0) != sb.get(k, 0))
print("equal:", ", ".join(same))
print("DIFFERENT:", "; ".join(differ) if differ else "nothing")
print("counters that differ:", {k: (sa.get(k, 0), sb.get(k, 0)) for k in ks} if ks else "none")
