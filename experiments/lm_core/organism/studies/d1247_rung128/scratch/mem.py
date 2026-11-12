"""rung128 scratch (2026-11-12): memory of one 128-back run, estimated without running any organism.
Loads one saved 64-back organism (C64d_105_t0.final.pkl; read only) with the ladder snapshot's code, makes one deep copy
(what a checkpoint makes), and builds the two depth-dependent Python structures of run_probe.py at 128 back: the
training trace `pres` (one 5-tuple per training presentation) and the evaluation's presentation list (384 trials x 129
presentations of noisy cue arrays). Peak resident memory is read from getrusage after each step.
No dynamics is run: nothing calls respond or learn. Run with NUMBA_DISABLE_JIT=1 and -B (no cache, no bytecode written).
usage: python3 -B mem.py > mem.out"""
import copy
import os
import pickle
import resource
import sys
import time

import numpy as np

SNAP = "/Users/parzival/workspace/foundation-runs/run-4d4a32cce/experiments"
PKL = "/Users/parzival/workspace/foundation-runs/d1215/runs64_ks/C64d_105_t0.final.pkl"
sys.path.insert(0, SNAP)


def peak_mb():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6      # bytes on macOS


def size_mb(a):
    return a.nbytes / 1e6


print(f"start (python + numpy): peak {peak_mb():.0f} MB")
t = time.time()
import lm_core.organism.organism  # noqa: E402,F401
print(f"organism code imported: peak {peak_mb():.0f} MB ({time.time() - t:.0f}s)")
org = pickle.load(open(PKL, "rb"))
print(f"one trained 64-back organism unpickled ({os.path.getsize(PKL) / 1e6:.1f} MB on disk): peak {peak_mb():.0f} MB")
arrays = []
for k, v in vars(org).items():
    if isinstance(v, np.ndarray):
        arrays.append((size_mb(v), k, v.shape, v.dtype))
for obj_name in ("body", "substrate", "filing"):
    obj = getattr(org, obj_name, None)
    if obj is not None:
        for k, v in vars(obj).items():
            if isinstance(v, np.ndarray):
                arrays.append((size_mb(v), f"{obj_name}.{k}", v.shape, v.dtype))
arrays.sort(reverse=True)
print("largest arrays held by the organism:")
for s, k, sh, dt in arrays[:8]:
    print(f"   {k}: {sh} {dt} {s:.1f} MB")
print(f"   total of the arrays listed above and below: {sum(a[0] for a in arrays):.1f} MB")
cp = copy.deepcopy(org)
print(f"one deep copy (a checkpoint's evaluation copy): peak {peak_mb():.0f} MB")
D, N_TRIALS = 128, 16 * 120
pres = []
for n in range(N_TRIALS * (D + 1)):
    trial, pos = divmod(n, D + 1)
    pres.append((trial, pos, int(np.int64(n % 26)), int(np.int64((n * 7) % 128)), 1))
print(f"the training trace at 128 back ({len(pres):,} 5-tuples, as run_probe.py keeps it): peak {peak_mb():.0f} MB")
width = 64
rng = np.random.default_rng(0)
ev = []
for i in range(384):
    ev.append([(rng.uniform(-3, 3, (1, width)), np.ones((1, width), bool)) for _ in range(D + 1)])
print(f"the evaluation's presentations at 128 back (384 x {D + 1} noisy cues): peak {peak_mb():.0f} MB")
before = [np.zeros_like(getattr(org.substrate, "bank_state", np.zeros(1))) for _ in range(384)]
print(f"the evaluation's 384 saved bank states: peak {peak_mb():.0f} MB")
print("done")
