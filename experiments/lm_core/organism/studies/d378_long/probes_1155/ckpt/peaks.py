"""11.155 (e): how near the Euler edge a saved organism runs. From CKPT.pkl, run N learning calls and record, after
every substrate run, the largest |z| of any hidden unit and its register, and the window it came from. Reports the
distribution of each window's peak (recall and EP windows are where 11.155 (e)'s trap fired) and how many runs end
with a unit at the rail (AMP_MAX 6) or above 2.55 (where the explicit step is unstable about a lit amplitude).
usage: python3 peaks.py SNAPSHOT_STUDIES_DIR CKPT.pkl N [rate]"""
import inspect, os, pickle, sys
from collections import defaultdict
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dissect
studies, ckpt, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
rate = len(sys.argv) > 4 and sys.argv[4] == "rate"
hw = dissect.setup(studies)
blob = pickle.load(open(ckpt, "rb")); org, world, k0 = blob["org"], blob["world"], blob["k"]
if rate:
    org.drift_step = org.substrate.drift_step = "rate"
_, fillers = hw.make_history_world(dissect.SEED, dissect.K, dissect.DEPTH, dissect.T, width=64)
ins = dissect.all_inputs(world, fillers, (k0 + n) // dissect.L + 2)
sub, b = org.substrate, org.body
first, R = b.first_hidden, b.registers
peaks = defaultdict(list)
_run = sub.run
def run(steps, *a, **kw):
    out = _run(steps, *a, **kw)
    h = np.abs(np.asarray(sub.state)[0, first:]).reshape(R, -1)
    m = int(np.argmax(h.max(axis=1)))
    f = inspect.stack()[1].function
    caller = {"_run_gap": "gap", "_compete": "race", "_tune": "tune"}.get(f, f)
    if f == "_clamped_window":
        caller = "ep" if "_ep_measure" in [x.function for x in inspect.stack()[2:4]] else "recall"
    peaks[caller].append(float(h[m].max()))
    return out
sub.run = run
for k in range(k0, k0 + n):
    _, cue, noisy, mask, kind, args, oc = ins[k]
    org.oracle_class = oc
    org.learn_from_reward(noisy, mask, dissect.reward_fn(world, kind, args))
print(f"{os.path.basename(ckpt)} calls {k0}-{k0 + n - 1} ({'rate step' if rate else 'Euler'}): each window's peak |z| over hidden units")
for w in ("race", "tune", "recall", "ep", "gap"):
    p = np.array(peaks.get(w, []))
    if p.size:
        print(f"   {w:7s} runs {p.size:5d}  median {np.median(p):.2f}  90% {np.quantile(p, 0.9):.2f}  max {p.max():.2f}  "
              f"above 2.55: {np.mean(p > 2.55):.3f}  above 3.31 (sign flips): {np.mean(p > 3.31):.3f}  "
              f"at the rail: {int((p >= 6.0 - 1e-9).sum())}")
