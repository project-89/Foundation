"""v0.12 dev suites for the Gate items the v0.11 Decision (eb79f978) listed as missing.
- leak:    R2 must-fail control "answer-leak corruption (must not help)". The learner trains and answers through a world
           object whose ANSWER TABLE is corrupted (every cue's rule shifted by one action); rewards and scoring use the
           true world. If the learner used any answer channel, its accuracy would change.
- carrier: R4 must-fail control "relevant carrier ablated (A's blocks)": a 2x2 of A's registers x the slow store
           (dense + rule organs reset to pre-A), plus an irrelevant-blocks (B's registers) specificity control.
- r1x:     adaptation-sensitive R1. Present the cue (clamped) for one settle, RELEASE the clamp and free-run; decode the
           cue from the unclamped (hidden + output) units. Compared for the TRAINED organism (after A) and the same
           organism before training, against a label-shuffled permutation null.
- r3x:     an R3 that can fail. After A: a delay of DISTRACTOR experience (novel random cue patterns, random 25% reward,
           plasticity on) plus maintenance sleeps, then SAVE / TERMINATE / FRESH-PROCESS restart, retest A."""
import copy, json, os, pickle, subprocess, sys, tempfile
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gate_v092 as GR  # noqa: E402
from world1 import make_bandit_world  # noqa: E402
import organism_w1 as ow  # noqa: E402
G = GR.G


class _CorruptAnswers:
    """A world view for the LEARNER: the true world, except its answer table is shifted by one action."""
    def __init__(self, world):
        self._w = world
        self.rule = {c: (int(a) + 1) % 4 for c, a in world.rule.items()}
    def __getattr__(self, k):
        return getattr(self._w, k)


def _train_view(lr, org, world, view, cues, per_cue, rng, rr):
    order = [c for c in cues for _ in range(per_cue)]
    rng.shuffle(order)
    for c in order:
        n, m = world.present(c, rng, 1)
        lr.episode(org, c, n, m, view, lambda a, c=c: world.reward(c, a))


def _eval_view(lr, org, world, view, which, key=0):
    rng = np.random.default_rng([G.EVAL_SEED, key]); dyn = np.random.default_rng([G.EVAL_SEED, 2, key])
    cues, masks, truth = [], [], []
    for c in world.cues(which):
        n, m = world.present(c, rng, G.EVAL_REPS); cues.append(n); masks.append(m); truth += [world.rule[c]] * G.EVAL_REPS
    got = np.asarray(lr.respond(org, None, np.concatenate(cues), np.concatenate(masks), view, rng=dyn))
    return float((got == np.array(truth)).mean())


def suite_leak(build, seed, per_cue):
    world = make_bandit_world(seed)
    out = {}
    for tag, mk in (("native", lambda w: w), ("corrupt", _CorruptAnswers)):
        org, lr = build(seed)
        rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
        view = mk(world)
        G.train(lr, org, view, world.cues("A"), per_cue, rng, rr, False)         # harness loop (incl. sleep); reward = truth
        out[f"A_{tag}"] = _eval_view(lr, org, world, view, "A")                   # respond sees the view; scored on truth
    out["leak_effect"] = out["A_native"] - out["A_corrupt"]
    return out


KA, KB = [0, 100, 101, 102, 103], [1, 200, 201, 202, 203]


def _pooled_acc(lr, org, world, which):
    keys = KA if which == "A" else KB
    return float(np.mean([G.evaluate(lr, org, world, which, k)[0] for k in keys]))


def _ablated(lr, org, blocks, dense, T0, Tr0):
    lr_i, org_i = copy.deepcopy(lr), ow.Organism.from_checkpoint(org.checkpoint_bytes())
    regs = lr_i._regs(org_i)
    for v in blocks:
        if hasattr(lr_i, "_free_register"):
            lr_i._free_register(org_i, v)
        lr_i.carved[v] = False; lr_i.committed[v] = False
        C = org_i.C.copy(); C[np.ix_(regs[v], np.arange(0, 32))] = 0.0; C[np.ix_(np.arange(0, 32), regs[v])] = 0.0; org_i.C = C
    if dense:
        org_i.T = None if T0 is None else T0.copy()
        lr_i.T_rule = None if Tr0 is None else Tr0.copy()
    return lr_i, org_i


def suite_carrier(build, seed, per_cue):
    """Gate R4 control 'relevant carrier ablated (A's blocks)'. After A then B, A's carriers are removed in a 2x2:
    A's registers (the blocks committed at the end of A) x the slow store (dense organ T and rule organ T_rule reset to
    their pre-A state). Specificity control: ablate the same number of B's registers (committed after A) instead.
    A and B are pooled over 5 evaluation draws."""
    world = make_bandit_world(seed)
    org, lr = build(seed)
    T0 = None if org.T is None else org.T.copy()
    Tr0 = getattr(lr, "T_rule", None); Tr0 = None if Tr0 is None else np.array(Tr0, copy=True)
    rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
    out = {"A_pre": _pooled_acc(lr, org, world, "A")}
    G.train(lr, org, world, world.cues("A"), per_cue, rng, rr, False)
    out["A_after_A"] = _pooled_acc(lr, org, world, "A")
    a_blocks = [int(w) for w in np.flatnonzero(lr.carved & lr.committed)]
    G.train(lr, org, world, world.cues("B"), per_cue, rng, rr, False)
    out["A_after_B"], out["B_after_B"] = _pooled_acc(lr, org, world, "A"), _pooled_acc(lr, org, world, "B")
    b_blocks = [int(w) for w in np.flatnonzero(lr.carved & lr.committed) if int(w) not in a_blocks]
    arms = {"blocks": (a_blocks, False), "slow_store": ([], True), "blocks_and_slow_store": (a_blocks, True),
            "irrelevant_blocks": (b_blocks[:len(a_blocks)], False)}
    gain = out["A_after_A"] - out["A_pre"]
    for k, (bl, dense) in arms.items():
        lr_i, org_i = _ablated(lr, org, bl, dense, T0, Tr0)
        out[f"A_{k}_ablated"] = _pooled_acc(lr_i, org_i, world, "A")
        out[f"B_{k}_ablated"] = _pooled_acc(lr_i, org_i, world, "B")
        out[f"A_{k}_ablated_kept"] = (out[f"A_{k}_ablated"] - out["A_pre"]) / gain if gain > 0 else None
    out["A_after_B_kept"] = (out["A_after_B"] - out["A_pre"]) / gain if gain > 0 else None
    out["n_A_blocks"], out["n_B_blocks"] = len(a_blocks), len(b_blocks)
    return out


def _decode(X, y, seed, n_perm=200):
    def cv_acc(lab):
        folds = np.arange(len(lab)) % 4; ok = 0
        for f in range(4):
            tr, te = folds != f, folds == f
            cls = np.unique(lab[tr]); cent = np.stack([X[tr][lab[tr] == k].mean(0) for k in cls])
            pred = cls[np.argmin(((X[te][:, None, :] - cent[None]) ** 2).sum(-1), axis=1)]
            ok += int((pred == lab[te]).sum())
        return ok / len(lab)
    acc = cv_acc(y); prng = np.random.default_rng([seed, 12])
    null = np.array([cv_acc(prng.permutation(y)) for _ in range(n_perm)])
    return acc, float(np.quantile(null, 0.95)), float((1 + (null >= acc).sum()) / (1 + n_perm))


def _released_states(org, world, seed, reps=24):
    rng = np.random.default_rng([seed, 11]); X, y = [], []
    for c in world.cues("A"):
        n, m = world.present(c, rng, reps)
        clamped = org.settle(n, m, reps=1, rng=rng)
        free, _ = ow.langevin(clamped, org, rng, org.phys.query_steps)             # clamp released: free run
        Z = free[:, 16:]
        X.append(np.concatenate([np.cos(np.angle(Z)), np.sin(np.angle(Z))], axis=1)); y += [c] * reps
    return np.concatenate(X), np.array(y)


def suite_r1x(build, seed, per_cue):
    world = make_bandit_world(seed)
    org, lr = build(seed)
    X0, y = _released_states(org, world, seed)
    acc0, null0, p0 = _decode(X0, y, seed)
    rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
    G.train(lr, org, world, world.cues("A"), per_cue, rng, rr, False)
    X1, y1 = _released_states(org, world, seed)
    acc1, null1, p1 = _decode(X1, y1, seed)
    return {"acc_trained": acc1, "null_p95_trained": null1, "p_trained": p1, "acc_untrained": acc0, "null_p95_untrained": null0,
            "p_untrained": p0, "chance": 1.0 / len(world.cues("A")), "adaptation_gain": acc1 - acc0}


def _restart_eval12(org, lr, seed):
    with tempfile.NamedTemporaryFile(suffix=".pkl", delete=False) as f:
        pickle.dump({"org": org.checkpoint_bytes(), "lr": pickle.dumps(lr, protocol=5)}, f, protocol=5)
        path = f.name
    try:
        out = subprocess.run([sys.executable, "-I", "-B", os.path.join(HERE, "r3_restart_eval_v012.py"), path, str(seed)],
                             check=True, capture_output=True, text=True)
        return json.loads(out.stdout.strip().splitlines()[-1])
    finally:
        os.unlink(path)


def suite_r3x(build, seed, per_cue, interference=True, n_distract=None, n_sleeps=3):
    """Gate R3 with a delay that CAN erase memory. After A, the delay holds DISTRACTOR experience: novel random cue
    patterns (masked like real cues) with random 25% reward and plasticity on, n_distract episodes (default = the A
    training volume), then n_sleeps maintenance sleeps; then SAVE / TERMINATE / FRESH-PROCESS restart, retest A pooled.
    interference=False gives the v0.11 idle protocol (DELAY_STEPS idle noisy steps + 1 sleep) on the same pooled scoring.
    Controls (fresh process): maintenance disabled (the state before the sleeps), restart from the pre-learning
    checkpoint; memory reset (a fresh organism + learner)."""
    world = make_bandit_world(seed)
    org, lr = build(seed)
    pre = (org.checkpoint_bytes(), pickle.dumps(lr, protocol=5))
    rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
    out = {"A_pre": _pooled_acc(lr, org, world, "A")}
    G.train(lr, org, world, world.cues("A"), per_cue, rng, rr, False)
    out["A_after_A"] = _pooled_acc(lr, org, world, "A")
    if interference:
        drng = np.random.default_rng([seed, 21])
        n_distract = per_cue * len(world.cues("A")) if n_distract is None else n_distract
        k = int(round(world.mask_frac * 16))
        for _ in range(n_distract):
            cue = drng.uniform(-np.pi, np.pi, size=(1, 16)); mask = np.ones((1, 16), bool); mask[0, drng.choice(16, k, replace=False)] = False
            lr.episode(org, -1, cue, mask, world, lambda a: bool(drng.random() < 0.25))
    else:
        n_distract, n_sleeps = 0, 1
        ow.langevin(ow.init_state(org.rng, 1, org.N), org, org.rng, G.DELAY_STEPS)
    nomaint = (org.checkpoint_bytes(), pickle.dumps(lr, protocol=5))
    for _ in range(n_sleeps):
        lr.sleep(org, world)
    out["A_before_restart"] = _pooled_acc(lr, org, world, "A")
    r = _restart_eval12(org, lr, seed)
    out["A_restart"], out["A_restart_per_cue"], out["restart_pid"], out["parent_pid"] = r["A"], r["per_cue"], r["pid"], os.getpid()
    out["A_restart_no_maintenance"] = _restart_eval12(ow.Organism.from_checkpoint(nomaint[0]), pickle.loads(nomaint[1]), seed)["A"]
    out["A_restart_prelearning"] = _restart_eval12(ow.Organism.from_checkpoint(pre[0]), pickle.loads(pre[1]), seed)["A"]
    org_r, lr_r = build(seed + 100000)
    out["A_memory_reset"] = _pooled_acc(lr_r, org_r, world, "A")
    gain = out["A_after_A"] - out["A_pre"]
    for k in ("A_restart", "A_restart_no_maintenance", "A_restart_prelearning", "A_memory_reset"):
        out[f"{k}_kept"] = (out[k] - out["A_pre"]) / gain if gain > 0 else None
    out["retained"] = out["A_restart_kept"]
    out["n_distract"], out["n_sleeps"], out["interference"] = n_distract, n_sleeps, interference
    return out
