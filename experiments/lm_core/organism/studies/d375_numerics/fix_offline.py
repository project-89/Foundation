"""Offline check of the 11.145 numerics options on the dumped blow-up (td_d107_call04/05.pkl)."""
import pickle, sys, time
import numpy as np
sys.path.insert(0, ".")
D = sys.argv[1]
M = 46

def load(i):
    return pickle.load(open(f"{D}/td_d107_call{i:02d}.pkl", "rb"))

def p46(d):
    u = d.body.register_units(M); w = d.state[0, u]; return float(np.sum(np.abs(w) ** 2))

def run(i, recheck=0, drift="euler", seed=None, start=None):
    d, steps, a, kw = load(i)
    kw = dict(kw)
    if start is not None:
        d.state = start.copy()
    if seed is not None:
        if kw.get("rng") is not None:
            kw["rng"] = np.random.default_rng([seed, 1])
        d.body.rng = np.random.default_rng([seed, 2])
        if getattr(d, "bank_rng", None) is not None:
            d.bank_rng = np.random.default_rng([seed, 3])
    d.sparse_recheck, d.drift_step = recheck, drift
    t0 = time.time()
    d.run(steps, *a, **kw)
    return d, time.time() - t0

d, t = run(4)
print(f"defaults: p46 after call 4 = {p46(d):.3f} (dumped run: 53.293) [{t:.1f}s]")
ref5 = load(5)[0]
print("defaults reproduce the next dump exactly:", np.array_equal(d.state, ref5.state))
for rc in (50, 100):
    d, t = run(4, recheck=rc)
    print(f"recheck {rc}: p46 after call 4 = {p46(d):.4f}; sparse_log {d.sparse_log[:4]}... ({len(d.sparse_log)} pieces) [{t:.1f}s]")
trapped = load(5)[0].state            # the state the explicit step met: 46 at |w| 5.16
for drift in ("euler", "rate"):
    d, t = run(5, drift=drift, start=trapped)
    print(f"call 5 from 46 at 5.16, drift {drift}: p46 after = {p46(d):.4f}")
print("6 noise seeds, call 4:")
for name, rc, drift in (("defaults", 0, "euler"), ("recheck 50", 50, "euler"), ("rate", 0, "rate"), ("both", 50, "rate")):
    res = [p46(run(4, recheck=rc, drift=drift, seed=s)[0]) for s in range(6)]
    print(f"  {name:11s} p46 after: {[round(r, 3) for r in res]}")
