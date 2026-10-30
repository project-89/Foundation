"""Offline re-runs of the substrate run in which register 46 blew up (td_d107_callNN.pkl from trace_dump.py).
usage (from experiments/, with ORGANISM_SPARSE=reduced): python3 blowup_offline.py DIR [CALL]
 1. which call blew 46 up (power before/after each dumped call, re-run as dumped; exactness checked against the next
    dump);
 2. that call recorded at every step: 46's amplitudes, and the push on its units by source (its own drift, the senses,
    the mouth, the other hidden units), with the scales the dynamics apply;
 3. the same call re-run (a) as dumped, (b) with DT halved (twice the steps), (c) on the plain path (no active set),
    (d) both: does 46 still blow up?"""
import glob
import pickle
import sys

import numpy as np

sys.path.insert(0, ".")
import lm_core.organism.dynamics as dyn  # noqa: E402
from lm_core.organism.body import CUBIC_HIDDEN, EXCITABILITY_HIDDEN, QUINTIC_HIDDEN  # noqa: E402

D = sys.argv[1]
files = sorted(glob.glob(f"{D}/td_d107_call*.pkl"))
M = 46


def load(i):
    return pickle.load(open(files[i], "rb"))


def p46(sub):
    b = sub.body
    u = b.register_units(M)
    w = sub.state[0, u]
    return float(np.sum(np.abs(w) ** 2))


print(f"{len(files)} dumped calls")
blow = None
for i in range(len(files)):
    d, steps, a, kw = load(i)
    before = p46(d)
    d.run(steps, *a, **kw)
    after = p46(d)
    exact = ""
    if i + 1 < len(files):
        nxt = load(i + 1)[0]
        exact = f"exact={np.array_equal(d.state, nxt.state)}"
    cue = (a[0] if a else kw.get("cue")) is not None
    print(f"call {i:2d} steps {steps:4d} cue {int(cue)} | p46 {before:9.3f} -> {after:9.3f} {exact}")
    if blow is None and after > 10 * max(before, 1e-3) and after > 5:
        blow = i
if len(sys.argv) > 2:
    blow = int(sys.argv[2])
print("blow-up call:", blow)
if blow is None:
    sys.exit()

# 2. the blow-up call at every step
d, steps, a, kw = load(blow)
b = d.body
u = b.register_units(M)
fh, W = b.first_hidden, b.width
kw1 = dict(kw)
kw1["record_every"] = 1
rec = d.run(steps, *a, **kw1)
print("records", rec.shape, "input_gain(46)", None if d.input_gain is None else float(np.asarray(d.input_gain)[u][0]),
      "scales: sensory_hidden", d.sensory_hidden_scale, "mouth_hidden", d.mouth_hidden_scale,
      "sensory_feedback", d.sensory_feedback_scale, "frozen_inh", d.frozen_inhibition is not None,
      "plasticity", d.plasticity)
C = b.C
gain = 1.0 if d.input_gain is None else float(np.asarray(d.input_gain)[u][0])
print(" step | |w46| (2 units)  | own drift  | from senses (x gain) | from mouth | from other hidden | |C46,senses| |C46,mouth| |C46,hidden|")
print("        ", float(np.abs(C[np.ix_(u, range(W))]).sum()), float(np.abs(C[np.ix_(u, range(W, fh))]).sum()),
      float(np.abs(C[np.ix_(u, range(fh, b.n_units))]).sum()))
amp = np.abs(rec[:, 0, u])
first = int(np.argmax(amp.max(axis=1) > 3.0)) if np.any(amp.max(axis=1) > 3.0) else len(amp) - 1
for t in list(range(0, steps, max(1, steps // 30))) + list(range(max(0, first - 8), min(steps, first + 4))):
    w = rec[t, 0]
    wk = w[u]
    own = (EXCITABILITY_HIDDEN + CUBIC_HIDDEN * np.abs(wk) ** 2 - QUINTIC_HIDDEN * np.abs(wk) ** 4) * wk
    fs = C[np.ix_(u, range(W))] @ w[:W] * d.sensory_hidden_scale * gain
    fm = C[np.ix_(u, range(W, fh))] @ w[W:fh] * d.mouth_hidden_scale
    other = [k for k in range(fh, b.n_units) if k not in set(u)]
    fo = C[np.ix_(u, other)] @ w[other]
    print(f" {t:4d} | {np.round(np.abs(wk), 3)} | {np.round(np.abs(own), 2)} | {np.round(np.abs(fs), 3)} | "
          f"{np.round(np.abs(fm), 3)} | {np.round(np.abs(fo), 3)}")

# 3. variants (a fresh noise seed, so a change of DT is not confounded with one noise draw)
def variant(name, dt_scale=1, plain=False, seed=None):
    d, steps, a, kw = load(blow)
    kw = dict(kw)
    if seed is not None:
        if kw.get("rng") is not None:
            kw["rng"] = np.random.default_rng([seed, 1])
        d.body.rng = np.random.default_rng([seed, 2])
        if getattr(d, "bank_rng", None) is not None:
            d.bank_rng = np.random.default_rng([seed, 3])
    old = dyn.DT
    try:
        if dt_scale != 1:
            dyn.DT = old / dt_scale
        if plain:
            d.sparse = False
        d.run(steps * dt_scale, *a, **kw)
    finally:
        dyn.DT = old
    return p46(d), float(np.abs(d.state[0, d.body.register_units(M)]).max())


print("as dumped:", variant("as dumped"))
for name, dts, plain in (("DT", 1, False), ("DT/2", 2, False), ("DT/4", 4, False), ("plain DT", 1, True),
                         ("plain DT/2", 2, True)):
    res = [variant(name, dts, plain, seed) for seed in range(6)]
    blown = sum(r[1] > 5.9 for r in res)
    print(f"{name:11s} 6 noise seeds: 46 at the rail in {blown}/6; max|w| {[round(r[1], 2) for r in res]}")
