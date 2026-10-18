"""d185: when does a capacity churn cascade start? Re-run the capacity suite's protocol for one arm (default the V4
noise replicate control_arms:DriveIndexHopNoise{k}U3, which reproduces d179n's run exactly) and after every day + sleep
log: committed and carved registers, distinct owned cues, recycled / released / superseded / reopen counters, archive
length, the last sleep refit, and the store-only accuracy on a fixed probe set (its own random stream and a copy of
the organism: the trajectory is not disturbed). Run from v09, PYTHONPATH=../v15.
argv: class_spec seed out_json"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import copy, json, sys, time  # noqa: E401,E402
import numpy as np  # noqa: E402
V09 = os.getcwd()
sys.path[:0] = [V09, os.path.join(os.path.dirname(V09), "v15")]
import run_v014_dev as R  # noqa: E402
import suites_v012 as S12  # noqa: E402
import suites_v014 as S14  # noqa: E402
from world1 import make_bandit_world  # noqa: E402
from learner_v015 import init_state, decode, L  # noqa: E402
import gate_2s as G2S  # noqa: E402
spec, seed, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
n_a, per_cue = 24, 96
world = make_bandit_world(seed, n_a=n_a)
org, lr = R.make_build(spec)(seed)
rng, rr = np.random.default_rng([seed, 7, n_a]), np.random.default_rng([seed, 8, n_a])
A_pre = S12._pooled_acc(lr, org, world, "A")
codes = world.action_codes
pr = np.random.default_rng(999)
PC, PM, PY = [], [], []
for c in world.cues("A"):
    n, m = world.present(c, pr, 6); PC.append(n); PM.append(m); PY += [int(world.rule[c])] * 6
PC, PM, PY = np.concatenate(PC), np.concatenate(PM), np.array(PY)


def snapshot(day):
    o2 = copy.deepcopy(org)
    r2 = np.random.default_rng([999, day])
    w, _ = lr._settle_store_only(init_state(r2, PC.shape[0], o2.N), o2, r2, o2.phys.query_steps, PC, PM)
    ok = decode(w[:, L], codes) == PY
    owner = getattr(lr, "owner", {})
    com = [int(x) for x in np.flatnonzero(lr.carved & lr.committed)] if lr.committed is not None else []
    owned = sorted({int(owner.get(x, -1)) for x in com} - {-1})
    per = {int(c): float(ok[i * 6:(i + 1) * 6].mean()) for i, c in enumerate(world.cues("A"))}
    return {"day": day, "clock": int(lr.clock), "committed": len(com), "carved": int(lr.carved.sum()) if lr.carved is not None else 0,
            "owned": owned, "n_owned": len(owned), "store_acc": float(ok.mean()),
            "store_acc_unowned": float(np.mean([per[c] for c in per if c not in owned])) if len(owned) < 24 else None,
            **{k: int(getattr(lr, k, 0) or 0) for k in ("recycled", "released", "superseded", "cusum_reopens", "retired", "merged", "demoted", "splits_made")},
            "archive": len(getattr(lr, "archive", []) or []), "consol": len(getattr(lr, "consol", {}) or {}),
            "ls_last": list(getattr(lr, "ls_log", [])[-1]) if getattr(lr, "ls_log", []) else None}


log = [snapshot(0)]
t0 = time.time()
done, day = 0, 0
cues = world.cues("A")
while done < per_cue:
    k = min(G2S.DAY_PER_CUE, per_cue - done)
    G2S._W1_TRAIN(lr, org, world, cues, k, rng, rr, False, False)
    done += k
    lr.sleep(org, world)
    day += 1
    log.append(snapshot(day))
    print(json.dumps({x: log[-1][x] for x in ("day", "committed", "n_owned", "store_acc", "recycled", "released", "superseded")}), f"{time.time() - t0:.0f}s", flush=True)
A_after, per = S14._pooled_world(lr, org, world, "A")
json.dump({"spec": spec, "seed": seed, "A_pre": A_pre, "A_after": A_after, "per_cue": per, "days": log}, open(out, "w"))
print("A_after", round(A_after, 3))
