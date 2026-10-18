"""d184: why R5 fails on seeds 102 / 106 for every arm. Replay the bandit suite's 10 revision episodes (gate_v011:
c_star and new_a from rng [seed, 9]) from U3's captured state before the revision (capture k, eval after B), logging per
episode: the engaged register, its authority, the answer, reward, the key match against the evidence floor
(max(theta_new, theta_join(n_acc))) and the CUSUM. Run from v09, PYTHONPATH=../v15. argv: seed capture_k"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ["D158_CAPTURE"] = "0"
import pickle, sys  # noqa: E401,E402
import numpy as np  # noqa: E402
V09 = os.getcwd()
sys.path[:0] = [V09, os.path.join(os.path.dirname(V09), "v15")]
import learner_v015 as LV  # noqa: E402
import organism_w1 as ow  # noqa: E402
seed, k = int(sys.argv[1]), int(sys.argv[2])
blob = pickle.load(open(os.path.join(V09, "artifacts", "v015_states", "eval_capture", f"lean_bandit_{seed}", f"s{k}.pkl"), "rb"))
org, lr, world = ow.Organism.from_checkpoint(blob["org"]), pickle.loads(blob["lr"]), pickle.loads(blob["world"])
crng = np.random.default_rng([seed, 9])
c_star = int(crng.choice(world.cues("A")))
new_a = int((world.rule[c_star] + 1 + crng.integers(3)) % 4)
w2 = world.revise(c_star, new_a)
print(f"seed {seed}: revised cue {c_star}: {world.rule[c_star]} -> {new_a}; ALPHA {lr.ALPHA} threshold log(1/ALPHA) {np.log(1 / lr.ALPHA):.2f}")
regs = lr._regs(org)
w_pre, _ = lr.address__TwoSystemV08(org, *world.present(c_star, np.random.default_rng(0), 1), regs)
print(f"  engaged register {w_pre}: committed {bool(lr.committed[w_pre])} authority {w_pre in getattr(lr, 'authority', set())} "
      f"auth_action {getattr(lr, 'auth_action', {}).get(w_pre)} mem_action {lr.mem_action.get(w_pre)} n_acc {int(lr.n_acc[w_pre])} "
      f"floor {lr._evidence_match_floor(w_pre):.3f} c_fails {lr.c_fails.get(w_pre)} c_trials {lr.c_trials.get(w_pre)}")
rng = np.random.default_rng([seed, 7, 99])
for e in range(10):
    n, m = w2.present(c_star, rng, 1)
    pf0 = lr.protected_failures
    w0, _ = lr.address__TwoSystemV08(org, n, m, regs)
    match = lr._last_match
    a, r = lr.episode(org, c_star, n, m, w2, lambda a: w2.reward(c_star, a))
    w = getattr(lr, '_last_w', -1)
    print(f"  ep {e}: reg {w} a {a} r {int(r)} match {match:.3f} floor {lr._evidence_match_floor(w):.3f} cus {lr.cus.get(w, 0.0):.2f} "
          f"protected +{lr.protected_failures - pf0} reopens {getattr(lr, 'cusum_reopens', 0)} committed {bool(lr.committed[w])} "
          f"auth {sorted(getattr(lr, 'authority', set()))} auth_action {getattr(lr, 'auth_action', {}).get(w)} surprise {getattr(lr, 'surprise_supersedes', 0)} "
          f"superseded {getattr(lr, 'superseded', 0)} eps_run {getattr(lr, 'eps_run', {}).get(w)} log {lr.log[-1]}")
