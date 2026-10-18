"""d184: exact replay of the bandit suite's revision episodes. Reconstruct the suite's stream rng [seed, 7] by replaying
its consumption through training (gate_2s.train: for A then B, 6 days of rng.shuffle(order of 16 per cue) and one
world.present per episode), take U3's captured pre-revision state (capture s2: after B, clock 1152; V4's training is
identical), and run the 10 revision episodes with the exact presentations. Check: the success curve must equal the
real run's. Logs per episode the register, answer, reward, key match vs the evidence floor, the CUSUM, and every
identity confirmation (_confirm_change) with its result. Run from v09, PYTHONPATH=../v15. argv: seed real_json"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ["D158_CAPTURE"] = "0"
import json, pickle, sys  # noqa: E401,E402
import numpy as np  # noqa: E402
V09 = os.getcwd()
sys.path[:0] = [V09, os.path.join(os.path.dirname(V09), "v15")]
import learner_v015 as LV  # noqa: E402
import organism_w1 as ow  # noqa: E402
seed, real = int(sys.argv[1]), sys.argv[2]
blob = pickle.load(open(os.path.join(V09, "artifacts", "v015_states", "eval_capture", f"lean_bandit_{seed}", "s2.pkl"), "rb"))
org, lr, world = ow.Organism.from_checkpoint(blob["org"]), pickle.loads(blob["lr"]), pickle.loads(blob["world"])
assert lr.clock == 1152, lr.clock
rng = np.random.default_rng([seed, 7])
for which in ("A", "B"):
    cues = world.cues(which)
    for day in range(6):
        order = [c for c in cues for _ in range(16)]
        rng.shuffle(order)
        for c in order:
            world.present(c, rng, 1)
crng = np.random.default_rng([seed, 9])
c_star = int(crng.choice(world.cues("A")))
new_a = int((world.rule[c_star] + 1 + crng.integers(3)) % 4)
w2 = world.revise(c_star, new_a)
real_curve = json.load(open(real))["result"]["revision"]["train_success_curve"]
conf = []
orig = type(lr)._confirm_change


def logged(self, w):
    r = orig(self, w)
    conf.append((int(self.clock), int(w), bool(r)))
    return r


type(lr)._confirm_change = logged
print(f"seed {seed}: revised cue {c_star}: {world.rule[c_star]} -> {new_a}; log(1/ALPHA) {np.log(1 / lr.ALPHA):.2f}")
curve = []
for e in range(10):
    n, m = w2.present(c_star, rng, 1)
    pf0, n_conf = lr.protected_failures, len(conf)
    a, r = lr.episode(org, c_star, n, m, w2, lambda a: w2.reward(c_star, a))
    curve.append(int(r))
    w = getattr(lr, '_last_w', -1)
    print(f"  ep {e}: reg {w} a {a} r {int(r)} match {lr._last_match:.3f} floor {lr._evidence_match_floor(w):.3f} cus {lr.cus.get(w, 0.0):.2f} "
          f"protected +{lr.protected_failures - pf0} confirm {conf[n_conf:]} reopens {getattr(lr, 'cusum_reopens', 0)} auth {sorted(getattr(lr, 'authority', set()))} log {lr.log[-1]}")
print("replayed curve", curve, "| real curve", real_curve, "| EXACT" if curve == real_curve else "| DIFFERS")
print("sep_checks (w, k fails, n own, p two-class, d, late):", [x for x in getattr(lr, "sep_checks", []) if x[0] in {getattr(lr, "_last_w", -1)}][-6:])
print("near_checks (w, k, n own, p near, late):", [x for x in getattr(lr, "near_checks", []) if x[0] in {getattr(lr, "_last_w", -1)}][-6:])
print("ALPHA_EARLY", lr.ALPHA_EARLY, "ALPHA_LATE", lr.ALPHA_LATE, "K_REV", lr.K_REV, "UNDECIDED_SPLIT", lr.UNDECIDED_SPLIT, "splits", {k: len(v) for k, v in getattr(lr, "splits", {}).items()}, "split_routes", getattr(lr, "split_routes", 0))
