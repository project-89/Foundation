"""Speed of the run modes on the same recorded calls (td_d107_call00-05), interleaved in one process so they share the
machine's load. Modes: exact (no active set), active set as built, + rate step, + check 50, + both."""
import glob, pickle, sys, time
import numpy as np
sys.path.insert(0, ".")
import lm_core.organism.dynamics as dyn  # noqa
D = sys.argv[1]
files = sorted(glob.glob(f"{D}/td_d107_call*.pkl"))
MODES = {
    "exact":          dict(sparse=False, sparse_recheck=0,  drift_step="euler"),
    "exact+rate":     dict(sparse=False, sparse_recheck=0,  drift_step="rate"),
    "active":         dict(sparse=True,  sparse_recheck=0,  drift_step="euler"),
    "active+rate":    dict(sparse=True,  sparse_recheck=0,  drift_step="rate"),
    "active+check50": dict(sparse=True,  sparse_recheck=50, drift_step="euler"),
    "active+both":    dict(sparse=True,  sparse_recheck=50, drift_step="rate"),
}
def once(f, m):
    d, steps, a, kw = pickle.load(open(f, "rb"))
    for k, v in MODES[m].items():
        setattr(d, k, v)
    d.sparse_noise = "reduced"
    t0 = time.perf_counter(); d.run(steps, *a, **kw); return time.perf_counter() - t0, steps
for m in MODES:            # compile
    once(files[0], m)
tot = {m: 0.0 for m in MODES}; nsteps = 0
for rep in range(3):
    for f in files:
        for m in MODES:
            t, s = once(f, m); tot[m] += t
        nsteps += s
for m in MODES:
    print(f"{m:15s} {tot[m]:7.2f}s  {1e6*tot[m]/nsteps:7.1f} us/step  ratio to exact {tot[m]/tot['exact']:.2f}")
