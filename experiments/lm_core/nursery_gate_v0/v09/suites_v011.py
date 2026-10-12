"""v0.11 dev suites for the Gate rungs W1 does not test.
R3 (GATE_SCOPED_v0): delay (idle noisy dynamics), then SAVE, TERMINATE and RESTART FROM BYTES; retest A. The candidate's
full state (organism checkpoint bytes + pickled learner) is written by this process and evaluated by a FRESH python
process (r3_restart_eval.py). Pass: retained >= 90% of the post-learning gain. Controls: memory reset (a fresh organism +
learner), restart from the PRE-learning checkpoint, and maintenance disabled (delay without the sleep).
R1: within one episode, does the internal state carry cue information? The cue is decoded from the UNCLAMPED units
(hidden + output; the sensory units are clamped to the cue and excluded) after one settle, by cross-validated
nearest-centroid on unit phasors, against a label-shuffled null (permutation p-value)."""
import json, os, pickle, subprocess, sys, tempfile
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gate_v092 as GR  # noqa: E402
from world1 import make_bandit_world  # noqa: E402
import organism_w1 as ow  # noqa: E402
G = GR.G


def _restart_eval(org, lr, seed):
    with tempfile.NamedTemporaryFile(suffix=".pkl", delete=False) as f:
        pickle.dump({"org": org.checkpoint_bytes(), "lr": pickle.dumps(lr, protocol=5)}, f, protocol=5)
        path = f.name
    try:
        out = subprocess.run([sys.executable, "-I", "-B", os.path.join(HERE, "r3_restart_eval.py"), path, str(seed)],
                             check=True, capture_output=True, text=True)
        return json.loads(out.stdout.strip().splitlines()[-1])
    finally:
        os.unlink(path)


def suite_r3(build, seed, per_cue):
    world = make_bandit_world(seed)
    org, lr = build(seed)
    pre_blob = {"org": org.checkpoint_bytes(), "lr": pickle.dumps(lr, protocol=5)}
    rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
    out = {"A_pre": G.evaluate(lr, org, world, "A", 0)[0]}
    G.train(lr, org, world, world.cues("A"), per_cue, rng, rr, False)
    out["A_after_A"] = G.evaluate(lr, org, world, "A", 0)[0]
    blob_nomaint = None
    # delay: idle noisy dynamics, then one maintenance sleep (the organism's own consolidation)
    ow.langevin(ow.init_state(org.rng, 1, org.N), org, org.rng, G.DELAY_STEPS)
    blob_nomaint = (org.checkpoint_bytes(), pickle.dumps(lr, protocol=5))
    lr.sleep(org, world)
    r = _restart_eval(org, lr, seed)
    out["A_restart"], out["restart_pid"], out["parent_pid"] = r["A"], r["pid"], os.getpid()
    # controls
    org_c = ow.Organism.from_checkpoint(blob_nomaint[0]); lr_c = pickle.loads(blob_nomaint[1])
    out["A_restart_no_maintenance"] = _restart_eval(org_c, lr_c, seed)["A"]
    org_p = ow.Organism.from_checkpoint(pre_blob["org"]); lr_p = pickle.loads(pre_blob["lr"])
    out["A_restart_prelearning"] = _restart_eval(org_p, lr_p, seed)["A"]
    org_r, lr_r = build(seed + 100000)
    out["A_memory_reset"] = G.evaluate(lr_r, org_r, world, "A", 0)[0]
    gain = out["A_after_A"] - out["A_pre"]
    out["retained"] = (out["A_restart"] - out["A_pre"]) / gain if gain > 0 else None
    return out


def suite_r1(build, seed, reps=24, n_perm=200):
    world = make_bandit_world(seed)
    org, lr = build(seed)
    rng = np.random.default_rng([seed, 11])
    X, y = [], []
    for c in world.cues("A"):
        n, m = world.present(c, rng, reps)
        fin = org.settle(n, m, reps=1, rng=rng)
        Z = fin[:, 16:]
        X.append(np.concatenate([np.cos(np.angle(Z)), np.sin(np.angle(Z))], axis=1)); y += [c] * reps
    X, y = np.concatenate(X), np.array(y)
    def cv_acc(lab):
        folds = np.arange(len(lab)) % 4
        ok = 0
        for f in range(4):
            tr, te = folds != f, folds == f
            cls = np.unique(lab[tr]); cent = np.stack([X[tr][lab[tr] == k].mean(0) for k in cls])
            pred = cls[np.argmin(((X[te][:, None, :] - cent[None]) ** 2).sum(-1), axis=1)]
            ok += int((pred == lab[te]).sum())
        return ok / len(lab)
    acc = cv_acc(y)
    prng = np.random.default_rng([seed, 12])
    null = np.array([cv_acc(prng.permutation(y)) for _ in range(n_perm)])
    return {"acc": acc, "chance": 1.0 / len(world.cues("A")), "null_p95": float(np.quantile(null, 0.95)),
            "p_value": float((1 + (null >= acc).sum()) / (1 + n_perm))}
