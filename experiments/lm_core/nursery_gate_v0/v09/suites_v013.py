"""v0.13 dev suites (inputs: v0.12 Decision 49644a30 / Review 4ef1dcb5). Every A/B quantity pooled over 5 draws.
- leak13:    R2 answer-leak control WITH POSITIVE CONTROLS. The candidate trains and answers through a world view with a
             corrupted answer table (rewards and scoring true). Two leaky learners show the control can fail:
             'leak-at-answer' answers view.rule[nearest cue code]; 'leak-at-training' acts view.rule[cue] in training
             (both otherwise the candidate). Each must show a large native - corrupt effect.
- carrier13: R4 carrier ablation 2x2 (A's registers x slow store) + the MATCHED union-irrelevant control (as many of B's
             registers as A has, plus the slow store).
- r1y:       R1 within-episode adaptation, pooled over 5 noise draws. The cue is clamped for one settle, released, and
             the body free-runs; the cue is decoded from the unclamped units (4-fold nearest centroid vs a 200-permutation
             shuffled-cue null). Organisms: trained, untrained, SHUFFLED-REWARD-trained, and the trained organism with its
             sensory->body couplings cut (the causal control: the adaptation must vanish without the channel).
- r3x13:     R3 under interference over K distractor draws, each from a copy of the same trained state, each ending in a
             save / terminate / FRESH-PROCESS restart.
- similar:   the identity check on GENUINELY SIMILAR new stimuli (D74). After A, train S: six new cues, cue i a perturbed
             copy of A cue i (code-level overlap rho, von Mises perturbation) with a different answer. Report each A cue's
             drop and S's accuracy."""
import copy, json, os, pickle, subprocess, sys, tempfile
import numpy as np
from dataclasses import replace
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gate_v092 as GR  # noqa: E402
import suites_v012 as S12  # noqa: E402
from world1 import make_bandit_world  # noqa: E402
import organism_w1 as ow  # noqa: E402
from scipy_free_bessel import iv_ratio  # noqa: E402
G = GR.G
KA, KB = S12.KA, S12.KB
_pooled_acc = S12._pooled_acc


# ---------------------------------------------------------------- leak13
def _nearest_cue(world, cue, mask):
    z = np.exp(1j * (cue[None, :] - world.cue_codes)) * mask[None, :]
    return int(np.abs(z.sum(1)).argmax())


def _leak_at_answer(base):
    class LeakAtAnswer(base):
        def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
            C, M = np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0)
            return np.array([int(world.rule[_nearest_cue(world, C[i], M[i])]) for i in range(C.shape[0])])
    return LeakAtAnswer


def _leak_at_training(base):
    class LeakAtTraining(base):
        def episode(self, org, cue_idx, cue, mask, world, reward_fn):
            a = int(world.rule[cue_idx]); r = bool(reward_fn(a))
            if r and hasattr(self, "_proto_update"):
                self._proto_update(cue[0], mask[0], a)
            return a, r
        def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
            C, M = np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0)
            mem = getattr(self, "_leak_mem", {})
            return np.array([mem.get(_nearest_cue(world, C[i], M[i]), 0) for i in range(C.shape[0])])
    class Recording(LeakAtTraining):
        def episode(self, org, cue_idx, cue, mask, world, reward_fn):
            a, r = LeakAtTraining.episode(self, org, cue_idx, cue, mask, world, reward_fn)
            if r:
                self._leak_mem = {**getattr(self, "_leak_mem", {}), int(cue_idx): a}
            return a, r
    return Recording


def suite_leak13(build, seed, per_cue):
    world = make_bandit_world(seed)
    out = {}
    org0, lr0 = build(seed); base = type(lr0)
    arms = {"candidate": base, "leak_at_answer": _leak_at_answer(base), "leak_at_training": _leak_at_training(base)}
    for arm, cls in arms.items():
        for tag, mk in (("native", lambda w: w), ("corrupt", S12._CorruptAnswers)):
            org, lr_ = build(seed)
            lr = cls.__new__(cls); lr.__dict__.update(lr_.__dict__)
            rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
            view = mk(world)
            G.train(lr, org, view, world.cues("A"), per_cue, rng, rr, False)
            out[f"{arm}:A_{tag}"] = float(np.mean([S12._eval_view(lr, org, world, view, "A", key=k) for k in KA]))
        out[f"{arm}:leak_effect"] = out[f"{arm}:A_native"] - out[f"{arm}:A_corrupt"]
    return out


# ---------------------------------------------------------------- carrier13
def suite_carrier13(build, seed, per_cue):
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
    irr = b_blocks[:len(a_blocks)]
    arms = {"blocks": (a_blocks, False), "slow_store": ([], True), "blocks_and_slow_store": (a_blocks, True),
            "irrelevant_blocks": (irr, False), "irrelevant_blocks_and_slow_store": (irr, True)}
    gain = out["A_after_A"] - out["A_pre"]
    for k, (bl, dense) in arms.items():
        lr_i, org_i = S12._ablated(lr, org, bl, dense, T0, Tr0)
        out[f"A_{k}_ablated"] = _pooled_acc(lr_i, org_i, world, "A")
        out[f"B_{k}_ablated"] = _pooled_acc(lr_i, org_i, world, "B")
        out[f"A_{k}_ablated_kept"] = (out[f"A_{k}_ablated"] - out["A_pre"]) / gain if gain > 0 else None
    out["A_after_B_kept"] = (out["A_after_B"] - out["A_pre"]) / gain if gain > 0 else None
    out["n_A_blocks"], out["n_B_blocks"], out["n_irrelevant"] = len(a_blocks), len(b_blocks), len(irr)
    return out


# ---------------------------------------------------------------- r1y
def _released_states(org, world, seed, key, reps=24, cut=False):
    rng = np.random.default_rng([seed, 11, key]); X, y = [], []
    o = org
    if cut:                                                    # causal control: sensory -> body couplings removed
        o = ow.Organism.from_checkpoint(org.checkpoint_bytes()); C = o.C.copy()
        C[np.ix_(np.arange(0, 16), np.arange(16, o.N))] = 0.0; C[np.ix_(np.arange(16, o.N), np.arange(0, 16))] = 0.0; o.C = C
        T = getattr(o, "T", None)
        if T is not None:
            o.T = np.zeros_like(T)
    for c in world.cues("A"):
        n, m = world.present(c, rng, reps)
        clamped = o.settle(n, m, reps=1, rng=rng)
        free, _ = ow.langevin(clamped, o, rng, o.phys.query_steps)
        Z = free[:, 16:]
        X.append(np.concatenate([np.cos(np.angle(Z)), np.sin(np.angle(Z))], axis=1)); y += [c] * reps
    return np.concatenate(X), np.array(y)


def _decode_pooled(org, world, seed, cut=False, keys=(0, 1, 2, 3, 4)):
    accs, ps = [], []
    for k in keys:
        X, y = _released_states(org, world, seed, k, cut=cut)
        a, _, p = S12._decode(X, y, seed + 1000 * k, n_perm=100)
        accs.append(a); ps.append(p)
    return float(np.mean(accs)), float(np.max(ps)), accs


def suite_r1y(build, seed, per_cue):
    world = make_bandit_world(seed)
    out = {"chance": 1.0 / len(world.cues("A"))}
    org, lr = build(seed)
    out["untrained"], out["untrained_pmax"], _ = _decode_pooled(org, world, seed)
    rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
    G.train(lr, org, world, world.cues("A"), per_cue, rng, rr, False)
    out["trained"], out["trained_pmax"], out["trained_draws"] = _decode_pooled(org, world, seed)
    out["trained_cut"], out["trained_cut_pmax"], _ = _decode_pooled(org, world, seed, cut=True)
    org_s, lr_s = build(seed)
    rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
    G.train(lr_s, org_s, world, world.cues("A"), per_cue, rng, rr, True)
    out["shuffled"], out["shuffled_pmax"], _ = _decode_pooled(org_s, world, seed)
    out["A_trained"], out["A_shuffled"] = _pooled_acc(lr, org, world, "A"), _pooled_acc(lr_s, org_s, world, "A")
    return out


# ---------------------------------------------------------------- r3x13
def suite_r3x13(build, seed, per_cue, keys=(21, 22, 23), n_sleeps=3):
    world = make_bandit_world(seed)
    org, lr = build(seed)
    pre = (org.checkpoint_bytes(), pickle.dumps(lr, protocol=5))
    rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
    out = {"A_pre": _pooled_acc(lr, org, world, "A")}
    G.train(lr, org, world, world.cues("A"), per_cue, rng, rr, False)
    out["A_after_A"] = _pooled_acc(lr, org, world, "A")
    gain = out["A_after_A"] - out["A_pre"]
    trained = (org.checkpoint_bytes(), pickle.dumps(lr, protocol=5))
    k_mask = int(round(world.mask_frac * 16)); n_d = per_cue * len(world.cues("A"))
    draws = {}
    for k in keys:
        o = ow.Organism.from_checkpoint(trained[0]); l = pickle.loads(trained[1])
        drng = np.random.default_rng([seed, k])
        for _ in range(n_d):
            cue = drng.uniform(-np.pi, np.pi, size=(1, 16)); mask = np.ones((1, 16), bool); mask[0, drng.choice(16, k_mask, replace=False)] = False
            l.episode(o, -1, cue, mask, world, lambda a: bool(drng.random() < 0.25))
        nomaint = (o.checkpoint_bytes(), pickle.dumps(l, protocol=5))
        for _ in range(n_sleeps):
            l.sleep(o, world)
        r = S12._restart_eval12(o, l, seed)
        nm = S12._restart_eval12(ow.Organism.from_checkpoint(nomaint[0]), pickle.loads(nomaint[1]), seed)
        draws[str(k)] = {"A_restart": r["A"], "kept": (r["A"] - out["A_pre"]) / gain if gain > 0 else None,
                         "kept_no_maintenance": (nm["A"] - out["A_pre"]) / gain if gain > 0 else None,
                         "restart_pid": r["pid"], "parent_pid": os.getpid(), "A_restart_per_cue": r["per_cue"]}
    out["draws"] = draws
    out["A_restart_prelearning"] = S12._restart_eval12(ow.Organism.from_checkpoint(pre[0]), pickle.loads(pre[1]), seed)["A"]
    org_r, lr_r = build(seed + 100000)
    out["A_memory_reset"] = _pooled_acc(lr_r, org_r, world, "A")
    ks = [d["kept"] for d in draws.values()]
    out["kept_min"], out["kept_mean"] = (min(ks), float(np.mean(ks))) if None not in ks else (None, None)
    for k in ("A_restart_prelearning", "A_memory_reset"):
        out[f"{k}_kept"] = (out[k] - out["A_pre"]) / gain if gain > 0 else None
    out["fresh_process"] = all(d["restart_pid"] != d["parent_pid"] for d in draws.values())
    return out


# ---------------------------------------------------------------- similar
def _kappa_for(rho):
    lo, hi = 1e-3, 200.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if iv_ratio(1, mid) < rho else (lo, mid)
    return 0.5 * (lo + hi)


def similar_world(seed, rho):
    """A as make_bandit_world; S = 6 new cues, cue S_i = A_i's code perturbed by von Mises noise with mean resultant rho
    (expected code-level overlap rho), answer = A_i's answer + 1 + (i mod 3) (mod 4): always different."""
    w = make_bandit_world(seed)
    rng = np.random.default_rng([20261013, 7, seed, int(round(rho * 1000))])
    kap = _kappa_for(rho)
    A = w.cues("A"); base = w.cue_codes.shape[0]
    new = np.stack([(w.cue_codes[c] + rng.vonmises(0.0, kap, size=16) + np.pi) % (2 * np.pi) - np.pi for c in A])
    rule = dict(w.rule)
    for i, c in enumerate(A):
        rule[base + i] = int((w.rule[c] + 1 + (i % 3)) % 4)
    sets = dict(w.sets); sets["S"] = list(range(base, base + len(A)))
    overlap = [float(np.abs(np.exp(1j * (new[i] - w.cue_codes[c])).mean())) for i, c in enumerate(A)]
    return replace(w, cue_codes=np.concatenate([w.cue_codes, new]), rule=rule, sets=sets), overlap


def suite_similar(build, seed, per_cue, rho=0.8):
    world, overlap = similar_world(seed, rho)
    org, lr = build(seed)
    rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
    out = {"rho": rho, "code_overlap": overlap, "A_pre": _pooled_acc(lr, org, world, "A")}
    G.train(lr, org, world, world.cues("A"), per_cue, rng, rr, False)
    res = [G.evaluate(lr, org, world, "A", k) for k in KA]
    aA = {int(c): float(np.mean([r[1][c] for r in res])) for c in res[0][1]}
    out["A_after_A"] = float(np.mean(list(aA.values())))
    G.train(lr, org, world, world.cues("S"), per_cue, rng, rr, False)
    res = [G.evaluate(lr, org, world, "A", k) for k in KA]
    aB = {int(c): float(np.mean([r[1][c] for r in res])) for c in res[0][1]}
    out["A_after_S"] = float(np.mean(list(aB.values())))
    out["A_cue_drops"] = {c: aA[c] - aB[c] for c in aA}
    out["A_cue_worst_drop"] = float(max(out["A_cue_drops"].values()))
    out["S_after_S"] = float(np.mean([G.evaluate(lr, org, world, "S", k)[0] for k in KB]))
    out["counters"] = {k: int(getattr(lr, k, 0) or 0) for k in ("cusum_reopens", "superseded", "misroute_defers")}
    return out
