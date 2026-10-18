"""d188: why does d186's streak-protected recycling lower the pressure suite's retention of the old set (maint A kept
-0.032, 7/8 seeds) while releasing more memories into the slow store (11.1 vs 8.6)? Re-run the pressure suite's maint
fork for one arm with the suite's exact streams (A_pre, B_pre and A_after_A evaluations included, so the organism's
noise stream matches) and after every B day + sleep log: committed registers by owner set (A / B), the consolidated
memories by set, the store refit's item composition (archive + committed-register exemplars + consolidated exemplars,
classified to the nearest cue code), the store-only accuracy per cue on a fixed probe set (own stream, copy of the
organism: the trajectory is not disturbed), counters, and every release (clock, register, owner cue). The final
evaluation is the suite's own fresh-process one, so maint_A must equal the suite's result for the same arm and seed.
Run from v09, PYTHONPATH=../v15.  argv: class_spec seed out_json"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import copy, json, pickle, sys, time  # noqa: E401,E402
import numpy as np  # noqa: E402
V09 = os.getcwd()
sys.path[:0] = [V09, os.path.join(os.path.dirname(V09), "v15")]
import run_v014_dev as R  # noqa: E402
import suites_v014 as S14  # noqa: E402
from world1 import make_bandit_world  # noqa: E402
from learner_v015 import init_state, decode, L  # noqa: E402
import gate_2s as G2S  # noqa: E402
spec, seed, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
per_cue, n_new = 96, 16
world = make_bandit_world(seed, n_a=6, n_b=n_new)
org, lr = R.make_build(spec)(seed)
rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
A_pre = S14._pooled_world(lr, org, world, "A")[0]
B_pre = S14._pooled_world(lr, org, world, "B")[0]
S14.G.train(lr, org, world, world.cues("A"), per_cue, rng, rr, False)
A_after_A = S14._pooled_world(lr, org, world, "A")[0]
trained = (org.checkpoint_bytes(), pickle.dumps(lr, protocol=5))
o = S14.ow.Organism.from_checkpoint(trained[0])
l = pickle.loads(trained[1])
l.consol_replay = True
codes = world.action_codes
CUES = world.cues("A") + world.cues("B")
SETOF = {c: ("A" if c in world.cues("A") else "B") for c in CUES}
CC = np.exp(1j * world.cue_codes[CUES])


def nearest(cue, mask):
    z = np.where(mask, np.exp(1j * cue), 0.0)
    return CUES[int(np.argmax(np.abs(CC.conj() @ z)))]


REL = []
_orig_release = l._release


def _traced_release(org_, regs, v, ex, t):
    owner = int(getattr(l, "owner", {}).get(int(v), -1))
    c = nearest(ex[0][0], ex[0][1]) if ex else -1
    REL.append({"clock": int(l.clock), "reg": int(v), "owner": owner, "cue_ex": int(c),
                "set": SETOF.get(owner, SETOF.get(c, "?")), "action": int(t), "n_ex": len(ex)})
    return _orig_release(org_, regs, v, ex, t)


l._release = _traced_release
pr = np.random.default_rng(999)
PC, PM, PY, PCUE = [], [], [], []
for c in CUES:
    n, m = world.present(c, pr, 6)
    PC.append(n); PM.append(m); PY += [int(world.rule[c])] * 6; PCUE += [c] * 6
PC, PM, PY, PCUE = np.concatenate(PC), np.concatenate(PM), np.array(PY), np.array(PCUE)


def snapshot(day):
    o2 = copy.deepcopy(o)
    r2 = np.random.default_rng([999, day])
    w, _ = l._settle_store_only(init_state(r2, PC.shape[0], o2.N), o2, r2, o2.phys.query_steps, PC, PM)
    ok = decode(w[:, L], codes) == PY
    per = {int(c): float(ok[PCUE == c].mean()) for c in CUES}
    owner = getattr(l, "owner", {})
    com = {int(x): int(owner.get(int(x), -1)) for x in np.flatnonzero(l.carved & l.committed)}
    cons = [SETOF.get(nearest(d["ex"][0][0], d["ex"][0][1]), "?") for d in (getattr(l, "consol", {}) or {}).values() if d["ex"]]
    items = l._ls_items()
    iset = [SETOF[nearest(c, m)] for c, m, _a in items]
    narch = len(getattr(l, "archive", []) or [])
    return {"day": day, "clock": int(l.clock),
            "committed_A": sum(SETOF.get(v) == "A" for v in com.values()),
            "committed_B": sum(SETOF.get(v) == "B" for v in com.values()),
            "A_in_registers": sorted(v for v in com.values() if SETOF.get(v) == "A"),
            "carved": int(l.carved.sum()), "consol_A": cons.count("A"), "consol_B": cons.count("B"),
            "items": len(items), "items_A": iset.count("A"), "items_B": iset.count("B"), "archive": narch,
            "archive_A": iset[:narch].count("A"),
            "store_A": float(np.mean([per[c] for c in world.cues("A")])),
            "store_B": float(np.mean([per[c] for c in world.cues("B")])), "store_per_cue": per,
            **{k: int(getattr(l, k, 0) or 0) for k in ("recycled", "released", "refused_evict", "consol_hits",
                                                        "release_refused", "superseded", "recycled_streaking")},
            "ls_last": list(getattr(l, "ls_log", [])[-1]) if getattr(l, "ls_log", []) else None}


log = [snapshot(0)]
t0 = time.time()
rngB, rrB = np.random.default_rng([seed, 9]), np.random.default_rng([seed, 10])
done, day = 0, 0
while done < per_cue:
    k = min(G2S.DAY_PER_CUE, per_cue - done)
    G2S._W1_TRAIN(l, o, world, world.cues("B"), k, rngB, rrB, False, False)
    done += k
    l.sleep(o, world)
    day += 1
    log.append(snapshot(day))
    print(json.dumps({x: log[-1][x] for x in ("day", "committed_A", "committed_B", "consol_A", "consol_B", "items_A",
                                              "items", "store_A", "store_B", "released", "recycled")}),
          f"{time.time() - t0:.0f}s", flush=True)
del l._release                                       # the class method again (the closure cannot be pickled)
r, _ = S14._step("eval", o, l, seed, per_cue, sets=["A", "B"], n_a=6, n_b=n_new)
gain = A_after_A - A_pre
res = {"spec": spec, "seed": seed, "A_pre": A_pre, "B_pre": B_pre, "A_after_A": A_after_A, "maint_A": r["A"],
       "maint_B": r["B"], "maint_A_kept": (r["A"] - A_pre) / gain if gain > 0 else None, "maint_A_per_cue": r["A_per_cue"],
       "released": int(getattr(l, "released", 0) or 0), "releases": REL, "days": log}
json.dump(res, open(out, "w"))
print("maint_A", round(r["A"], 4), "maint_A_kept", round(res["maint_A_kept"], 4), "released", res["released"])
