"""Lockstep: train two arms of the capacity suite side by side (suite_capacity's world, build, A_pre and G.train, with
identical seeds) and stop at the first episode after which their states differ. Run from v09, PYTHONPATH=../v15.
argv: seed per_cue SPEC_A SPEC_B OUTDIR"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import pickle, sys, time  # noqa: E401,E402
import numpy as np  # noqa: E402
V09 = os.getcwd()
sys.path[:0] = [V09, os.path.join(os.path.dirname(V09), "v15")]
import run_v014_dev as R  # noqa: E402
import suites_v012 as S12  # noqa: E402
import suites_v014 as S14  # noqa: E402
from world1 import make_bandit_world  # noqa: E402

seed, per_cue, specs, outdir = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3:5], sys.argv[5]
n_a = 24
os.makedirs(outdir, exist_ok=True)
world = make_bandit_world(seed, n_a=n_a)
arms = []
for spec in specs:
    org, lr = R.make_build(spec)(seed)
    arms.append(dict(spec=spec, org=org, lr=lr, rng=np.random.default_rng([seed, 7, n_a]),
                     rr=np.random.default_rng([seed, 8, n_a])))

ATTRS = ("committed", "carved", "streak", "n_acc", "last_use")


def state_diff(a, b):
    out = []
    oa, ob, la, lb = a["org"], b["org"], a["lr"], b["lr"]
    if not np.array_equal(oa.C, ob.C):
        d = np.abs(oa.C - ob.C)
        i, j = np.unravel_index(int(d.argmax()), d.shape)
        out.append(f"C (max |dC| {d.max():.3e} at {i},{j}; n diff {int((d > 0).sum())})")
    if (oa.T is None) != (ob.T is None) or (oa.T is not None and not np.array_equal(oa.T, ob.T)):
        out.append("T")
    for k in ATTRS:
        x, y = getattr(la, k, None), getattr(lb, k, None)
        if (x is None) != (y is None) or (x is not None and not np.array_equal(np.asarray(x), np.asarray(y))):
            out.append(f"lr.{k}: {None if x is None else np.asarray(x).astype(int).tolist()} vs "
                       f"{None if y is None else np.asarray(y).astype(int).tolist()}")
    if oa.rng.bit_generator.state != ob.rng.bit_generator.state:
        out.append("org.rng state")
    for k in ("clock", "authority", "revising", "superseded", "released", "recycled", "floor_writes", "floor_auth"):
        x, y = getattr(la, k, None), getattr(lb, k, None)
        if x != y:
            out.append(f"lr.{k}: {x} vs {y}")
    if len(getattr(la, "archive", []) or []) != len(getattr(lb, "archive", []) or []):
        out.append("archive length")
    return out


def dump(tag):
    for k, a in enumerate(arms):
        pickle.dump({"org": a["org"].checkpoint_bytes(), "lr": pickle.dumps(a["lr"], protocol=5)},
                    open(os.path.join(outdir, f"{tag}_{k}.pkl"), "wb"), protocol=5)


t0 = time.time()
for a in arms:
    a["A_pre"] = S12._pooled_acc(a["lr"], a["org"], world, "A")
print("A_pre", [a["A_pre"] for a in arms], "diff after A_pre:", state_diff(*arms), flush=True)
import gate_2s as G2S  # noqa: E402
day = min(G2S.DAY_PER_CUE, per_cue)


def snapshot():
    return [pickle.dumps({"org": a["org"].checkpoint_bytes(), "lr": pickle.dumps(a["lr"], protocol=5)}, protocol=5)
            for a in arms]


def report(what, prev):
    print(f"DIVERGED {what}", flush=True)
    for k, a in enumerate(arms):
        print(f"  arm {k} {a['spec']}: log[-3:] {a['lr'].log[-3:]} ls_log[-2:] {(getattr(a['lr'], 'ls_log', []) or [])[-2:]}",
              flush=True)
    for dd in state_diff(*arms):
        print("  ", dd, flush=True)
    for k in range(2):
        open(os.path.join(outdir, f"pre_{k}.pkl"), "wb").write(prev[k])
    dump("post")


# gate_2s.train (the runtime G.train): W1's train one day (DAY_PER_CUE per cue) at a time, a sleep after each day
done, ep, dayn, diverged = 0, 0, 0, False
prev = snapshot()
while done < per_cue and not diverged:
    k = min(day, per_cue - done)
    for a in arms:
        order = [c for c in world.cues("A") for _ in range(k)]
        a["rng"].shuffle(order)
        a["order"] = order
    assert arms[0]["order"] == arms[1]["order"]
    for c in arms[0]["order"]:
        for a in arms:
            n, m = world.present(c, a["rng"], 1)
            a["res"] = a["lr"].episode(a["org"], c, n, m, world, (lambda act, c=c: world.reward(c, act)))
        if state_diff(*arms) or arms[0]["res"] != arms[1]["res"]:
            report(f"after episode {ep} (day {dayn}, cue {c}): results {arms[0]['res']} vs {arms[1]['res']}", prev)
            diverged = True
            break
        prev = snapshot()
        ep += 1
    if diverged:
        break
    done += k
    for a in arms:
        a["lr"].sleep(a["org"], world)
    if state_diff(*arms):
        report(f"in the sleep after day {dayn} (episodes so far {ep})", prev)
        diverged = True
        break
    prev = snapshot()
    print(f"day {dayn} + sleep: identical (episodes {ep}; {time.time() - t0:.0f}s; ls_log "
          f"{(getattr(arms[0]['lr'], 'ls_log', []) or [])[-1:]})", flush=True)
    dayn += 1
if not diverged:
    print("no divergence in training", flush=True)
print(f"done {time.time() - t0:.0f}s", flush=True)
