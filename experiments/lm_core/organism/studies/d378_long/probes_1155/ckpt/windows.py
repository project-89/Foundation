"""11.155 (d): which run of a presentation drives a unit past the Euler step's stable range. Loads a saved organism,
replays the learning calls up to TARGET_CALL normally, then logs, after every substrate run of that call, the run's
caller, its steps, and the target register's largest and mean |z| (and the number of its units at AMP_MAX).
usage: python3 windows.py SNAPSHOT_STUDIES_DIR CKPT.pkl TARGET_CALL REGISTER"""
import inspect, os, pickle, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dissect
studies, ckpt, target, reg = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
hw = dissect.setup(studies)
blob = pickle.load(open(ckpt, "rb")); org, world, k0 = blob["org"], blob["world"], blob["k"]
_, fillers = hw.make_history_world(dissect.SEED, dissect.K, dissect.DEPTH, dissect.T, width=64)
ins = dissect.all_inputs(world, fillers, target // dissect.L + 2)
sub, b = org.substrate, org.body
units = b.register_units(reg)
log = []
_run = sub.run
def run(steps, *a, **kw):
    out = _run(steps, *a, **kw)
    z = np.abs(np.asarray(sub.state)[0, units])
    st = inspect.stack()
    callers = [f.function for f in st[1:5]]
    log.append((callers, steps, float(z.max()), float(z.mean()), int((z >= 6.0 - 1e-9).sum()),
                float(np.abs(np.asarray(sub.state)[0, b.mouth]).max()) if hasattr(b, "mouth") else float("nan")))
    return out
for k in range(k0, target + 1):
    _, cue, noisy, mask, kind, args, oc = ins[k]
    org.oracle_class = oc
    if k == target:
        sub.run = run
        if os.environ.get("RATE") == "1":            # THE RATE STEP (11.145) from this call on
            org.drift_step = sub.drift_step = "rate"
    org.learn_from_reward(noisy, mask, dissect.reward_fn(world, kind, args))
print(f"call {target}: register {reg}'s units after each run (callers, steps, max |z|, mean |z|, units at 6, mouth max |z|):")
for c, s, mx, mn, n6, mo in log:
    print(f"   {'<'.join(c[:3]):60s} steps {s:4d}  max {mx:5.2f}  mean {mn:5.2f}  at6 {n6:2d}  mouth {mo:5.2f}")
