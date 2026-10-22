#!/usr/bin/env python3
"""THE GATE, LIVED BY ONE ORGANISM (DESIGN 11.39). The baseline audit of the v0.15 living-substrate organism on the Gate's
rungs (GATE_SCOPED_v0.md), with the W1 Gate's worlds, draws and frozen criteria (w1/gate_w1.py, w1/PREREG_W1.md).

TEACHING
  bandit      the Gate's protocol (W1: reward only, no answer labels). One presentation and one action per episode. On
              success the EP write goes toward the action taken; on failure the register that read is depressed (the
              W1 failure rule, learners_w1.RewardSegEP), nothing else is written, and there is no supersede loop. The
              evidence gate still acts (held: nothing written; refiled: nothing written, there is no target). 96
              presentations per cue (the W1 budget).
  supervised  the v0.15 mechanism protocol (test_minimal_scaffold.episode: the correct code is the target; a failed
              read is depressed and superseded). 24 presentations per cue. Reported beside bandit, not the Gate.

THE LIFE (role native: one organism, one continuous trajectory per seed)
  R1   after A, the register the competition picks identifies the cue: a majority map fitted on half the evaluation
       presentations, scored on the other half, against the same fit with shuffled cue labels
  A    learn A (6 cues)                                                                          R2
  R3   idle delay (2000 free steps of the organism's own trajectory), then KILL AND RESTART: the organism is
       serialized to bytes and rebuilt with a fresh dynamical state (its couplings and the controller's records are
       its memory; the trajectory is not). Retest A. Control: the bytes saved before learning, restarted the same way
       (memory reset)
  B    learn B                                                                                   R4
  R5   one A cue's rule changes (the W1 draw); 10 episodes of it; evaluate all; then delay + kill-and-restart and
       re-evaluate the changed cue on the new and the old rule (resurrection)
  C    later in life: the chain world's cues, with this organism's action codes. A' x -> o revealed on L, B' o -> a.
       Scored on x -> a(o(x)): DIRECT (x's own settle, one trajectory) and the harness HOP (reported)
CONTROLS (separate organisms, as the Gate): frozen (no plasticity: an untrained organism), shuffled (bandit: reward at
chance independent of the action; supervised: a random target), both through A and B.
FRESH-ORGANISM SUITES (as the Gate): ladder (A12, A24); G1 and G2 (factor worlds: 10 trained combinations, 6 held out;
native, frozen, shuffled); chain (CHAIN, A_ONLY, B_ONLY); similar (near copies, reported).
usage: gate_life.py [--seeds 189,...] [--teach bandit,supervised] [--parts life,controls,ladder,G1,G2,chain,similar]
                    [--variant V] [--workers 8] [--quick] | --score
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import glob  # noqa: E402
import json  # noqa: E402
import multiprocessing as mp  # noqa: E402
import pickle  # noqa: E402
import time  # noqa: E402
from collections import Counter  # noqa: E402
from dataclasses import replace  # noqa: E402

import numpy as np  # noqa: E402

import test_minimal_scaffold as T  # noqa: E402
from probe_d240_retain import eval_routes  # noqa: E402
from w1.organism_w1 import init_state  # noqa: E402
from world1 import make_factor_world  # noqa: E402

OUT = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d256_gate_life")
VARIANT = "lv-resC-cal-L4-MV583-FEMSG"
DELAY_STEPS = 2000
PER_CUE = {"bandit": 96, "supervised": 24}
PARTS = ("life", "controls", "ladder", "G1", "G2", "chain", "similar")


# ---------------------------------------------------------------- teaching
def bandit_episode(sc, cue, mask, rewarded) -> bool:
    """One W1 bandit episode on the v0.15 scaffold: success writes toward the action taken, failure depresses the
    register that read (only if it kept the presentation: held -> nothing, refiled -> nothing, no target)."""
    _, a, reg = sc.present(cue, mask)
    ok = bool(rewarded(a))
    sc._trial_target = sc.codes[a] if ok else None
    new = sc.after_trial(reg, cue, mask, ok)
    sc._current_register = new
    if ok:
        sc.reward(cue, mask, sc.codes[a], True)
    elif new == reg:
        sc.depress()
    return ok


def teach_one(sc, teach, world, c, cue, mask, shuffled_rng=None) -> bool:
    sc._true_cue = int(c)                                   # instrumentation (the 11.37 oracle); FEMSG does not read it
    if teach == "bandit":
        fn = (lambda a: shuffled_rng.random() < 0.25) if shuffled_rng is not None else (lambda a: world.reward(c, a))
        return bandit_episode(sc, cue, mask, fn)
    truth = world.rule[c] if shuffled_rng is None else int(shuffled_rng.integers(len(sc.codes)))
    _, r, _ = T.episode(sc, cue, mask, lambda a, t=truth: (float(a == t), sc.codes[t]))
    return bool(r > 0.5)


def train(sc, world, cues, per_cue, rng, teach, shuffled_rng=None) -> float:
    order = [c for c in cues for _ in range(per_cue)]
    rng.shuffle(order)
    wins = 0
    for c in order:
        noisy, mask = world.present(c, rng, 1)
        wins += int(teach_one(sc, teach, world, c, noisy[0], mask[0], shuffled_rng))
    return wins / max(len(order), 1)


def beat_summary(entries):
    """11.46 instrumentation: the recognized beat's checks, split into learning and evaluation presentations (how many,
    how many fired, and the quantiles of the best mature key match of L's pattern). Arms without the gate log nothing."""
    out = {}
    for tag, lf in (("learn", True), ("eval", False)):
        e = [x for x in entries if x[0] == lf]
        q = lambda i: [round(float(v), 3) for v in np.quantile([x[i] for x in e], [0.1, 0.5, 0.9])] if e else None
        out[tag] = {"checks": len(e), "fired": int(sum(1 for x in e if x[1])), "match_q10_50_90": q(2)}
        if e and len(e[0]) > 3:                  # 11.47 logs (learning?, fired?, own match, re-entry match)
            out[tag]["reentry_q10_50_90"] = q(3)
    return out


# ---------------------------------------------------------------- delay, kill and restart
def delay(sc):
    sc.sub.run(DELAY_STEPS)


def restart(sc, seed_key):
    """Serialize the organism to bytes and rebuild it with a fresh dynamical state."""
    sc2 = pickle.loads(pickle.dumps(sc))
    sc2.sub.w = init_state(np.random.default_rng(seed_key), 1, sc2.organism.N)
    return sc2


# ---------------------------------------------------------------- R1
def r1_decode(sc, world):
    rows = eval_routes(sc, world, "A", 0)
    reps = T.CFG["eval_reps"]
    fit = [(c, r) for i, (c, r, _) in enumerate(rows) if (i % reps) % 2 == 0]
    test = [(c, r) for i, (c, r, _) in enumerate(rows) if (i % reps) % 2 == 1]

    def acc(fit_rows):
        m = {}
        for reg in {r for _, r in fit_rows}:
            m[reg] = Counter(c for c, r in fit_rows if r == reg).most_common(1)[0][0]
        return float(np.mean([m.get(r, -1) == c for c, r in test]))

    perm = np.random.default_rng(424).permutation(len(fit))
    null = acc([(fit[perm[i]][0], fit[i][1]) for i in range(len(fit))])
    return {"decode": acc(fit), "null": null}


# ---------------------------------------------------------------- the life
def part_life(seed, variant, teach, per_cue):
    world = T.make_bandit_world(seed)
    sc = T.make(seed, variant, world)
    rng = np.random.default_rng([seed, 7])
    out = {}
    bytes0 = pickle.dumps(sc)
    out["A_pre"], _ = T.evaluate(sc, world, "A", 0)
    out["train_success_A"] = train(sc, world, world.cues("A"), per_cue, rng, teach)
    out["A_after_A"], _ = T.evaluate(sc, world, "A", 0)
    out["R1"] = r1_decode(sc, world)
    delay(sc)
    sc = restart(sc, [seed, 303, 1])
    out["A_after_restart"], _ = T.evaluate(sc, world, "A", 0)
    reset = restart(pickle.loads(bytes0), [seed, 303, 2])
    out["A_reset_control"], _ = T.evaluate(reset, world, "A", 0)
    out["B_pre"], _ = T.evaluate(sc, world, "B", 1)
    out["train_success_B"] = train(sc, world, world.cues("B"), per_cue, rng, teach)
    out["B_after_B"], perB = T.evaluate(sc, world, "B", 1)
    out["A_after_B"], perA = T.evaluate(sc, world, "A", 0)
    crng = np.random.default_rng([seed, 9])                             # the W1 revision draw
    c_star = int(crng.choice(world.cues("A")))
    new_a = int((world.rule[c_star] + 1 + crng.integers(3)) % 4)
    w2 = world.revise(c_star, new_a)
    before = {**perA, **perB}
    curve = []
    for _ in range(T.REVISE_EPISODES):
        noisy, mask = w2.present(c_star, rng, 1)
        curve.append(int(teach_one(sc, teach, w2, c_star, noisy[0], mask[0])))
    _, pA = T.evaluate(sc, w2, "A", 0)
    _, pB = T.evaluate(sc, w2, "B", 1)
    after = {**pA, **pB}
    others = [c for c in before if c != c_star]
    longer = {}                                  # 11.40: more practice on a COPY; the life itself is unchanged
    side = pickle.loads(pickle.dumps(sc))
    srng = np.random.default_rng([seed, 404])
    for upto in (20, 40):
        for _ in range(upto - (10 if upto == 20 else 20)):
            noisy, mask = w2.present(c_star, srng, 1)
            teach_one(side, teach, w2, c_star, noisy[0], mask[0])
        longer[str(upto)] = T.evaluate(side, w2, "A", 0)[1][c_star]
    delay(sc)
    sc = restart(sc, [seed, 303, 3])
    _, pA2 = T.evaluate(sc, w2, "A", 0)
    _, pOld = T.evaluate(sc, world, "A", 0)
    out["revision"] = {"cue": c_star, "old_action": int(world.rule[c_star]), "new_action": new_a, "curve": curve,
                       "new_rule": after[c_star], "others_mean_abs_change": float(np.mean([abs(after[c] - before[c])
                                                                                          for c in others])),
                       "worst_drop": float(max(before[c] - after[c] for c in others)),
                       "new_rule_after_restart": pA2[c_star], "old_rule_after_restart": pOld[c_star],
                       "old_rule_before": perA[c_star], "new_rule_after_more_practice": longer}
    wc = replace(T.make_chain_world(seed), action_codes=world.action_codes)
    T.observe(sc, wc, wc.cues("x"), per_cue, rng)
    train(sc, wc, wc.cues("o"), per_cue, rng, teach)
    n0 = len(sc._beat_log) if hasattr(sc, "_beat_log") else None
    out["chain_in_life"], out["chain_in_life_hop"], _, _ = T.evaluate_chain(sc, wc, 0)
    if n0 is not None:                       # every read of evaluate_chain is checked: x's own, then the harness hop's
        out["beats_life"] = beat_summary(sc._beat_log[:n0])
        out["beats_chain_in_life_x"] = beat_summary(sc._beat_log[n0::2])
    out["chain_in_life_o"], _ = T.evaluate(sc, wc, "o", 1)
    out["routing"] = T.routing(sc)
    return out


def part_controls(seed, variant, teach, per_cue):
    world = T.make_bandit_world(seed)
    out = {}
    fz = T.make(seed, variant, world, 1)                                # frozen: no plasticity (never trained)
    out["frozen_A"], _ = T.evaluate(fz, world, "A", 0)
    out["frozen_B"], _ = T.evaluate(fz, world, "B", 1)
    crng = np.random.default_rng([seed, 9])
    c_star = int(crng.choice(world.cues("A")))
    new_a = int((world.rule[c_star] + 1 + crng.integers(3)) % 4)
    _, pf = T.evaluate(fz, world.revise(c_star, new_a), "A", 0)
    out["frozen_new_rule"] = pf[c_star]
    sh = T.make(seed, variant, world, 2)
    rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
    train(sh, world, world.cues("A"), per_cue, rng, teach, rr)
    out["shuffled_A"], _ = T.evaluate(sh, world, "A", 0)
    train(sh, world, world.cues("B"), per_cue, rng, teach, rr)
    out["shuffled_B"], _ = T.evaluate(sh, world, "B", 1)
    return out


def part_ladder(seed, variant, teach, per_cue):
    world = T.make_bandit_world(seed)
    out = {}
    for n in (12, 24):
        sc = T.make(seed, variant, world, n)
        out[f"train_success_A{n}"] = train(sc, world, world.cues(f"A{n}"), per_cue, np.random.default_rng([seed, 7, n]),
                                           teach)
        out[f"A{n}"], _ = T.evaluate(sc, world, f"A{n}", n)
    return out


def part_factor(seed, variant, teach, per_cue, rule):
    world = make_factor_world(seed, rule)
    tag = 50 if rule == "G1" else 60
    out = {}
    for k, role in enumerate(("native", "frozen", "shuffled")):
        sc = T.make(seed, variant, world, tag + k)
        rng, rr = np.random.default_rng([seed, 7, tag]), np.random.default_rng([seed, 8, tag])
        if role != "frozen":
            train(sc, world, world.cues("train"), per_cue, rng, teach, rr if role == "shuffled" else None)
        out[f"{role}_train"], _ = T.evaluate(sc, world, "train", 0)
        out[f"{role}_test"], _ = T.evaluate(sc, world, "test", 1)
    return out


def part_chain(seed, variant, teach, per_cue):
    world = T.make_chain_world(seed)
    out = {}
    for tag, arm in enumerate(("chain", "a_only", "b_only")):
        sc = T.make(seed, variant, world, 70 + tag)
        rng = np.random.default_rng([seed, 7, 70 + tag])
        if arm in ("chain", "a_only"):
            T.observe(sc, world, world.cues("x"), per_cue, rng)
        if arm in ("chain", "b_only"):
            train(sc, world, world.cues("o"), per_cue, rng, teach)
        n0 = len(sc._beat_log) if hasattr(sc, "_beat_log") else None
        out[arm], out[f"{arm}_hop"], _, _ = T.evaluate_chain(sc, world, 0)
        if n0 is not None:
            out[f"{arm}_beats_train"] = beat_summary(sc._beat_log[:n0])
            out[f"{arm}_beats_x"] = beat_summary(sc._beat_log[n0::2])
            out[f"{arm}_beats_hop"] = beat_summary(sc._beat_log[n0 + 1::2])
    return out


def part_similar(seed, variant, teach, per_cue):
    world = T.similar_world(seed)
    sc = T.make(seed, variant, world)
    rng = np.random.default_rng([seed, 7])
    out = {"A_pre": T.evaluate(sc, world, "A", 0)[0]}
    train(sc, world, world.cues("A"), per_cue, rng, teach)
    out["A_after_A"], pa = T.evaluate(sc, world, "A", 0)
    train(sc, world, world.cues("S"), per_cue, rng, teach)
    out["A_after_S"], ps = T.evaluate(sc, world, "A", 0)
    out["S_after_S"], _ = T.evaluate(sc, world, "S", 1)
    gain = out["A_after_A"] - out["A_pre"]
    out["A_kept"] = (out["A_after_S"] - out["A_pre"]) / gain if gain > 0 else None
    return out


def run_job(job):
    seed, variant, teach, part, per_cue, eval_reps, out_dir = job
    T.CFG["eval_reps"] = eval_reps
    t0 = time.time()
    fn = {"life": part_life, "controls": part_controls, "ladder": part_ladder, "chain": part_chain,
          "similar": part_similar, "G1": lambda *a: part_factor(*a, "G1"), "G2": lambda *a: part_factor(*a, "G2")}[part]
    res = fn(seed, variant, teach, per_cue)
    res.update({"seed": seed, "variant": variant, "teach": teach, "part": part, "per_cue": per_cue,
                "seconds": round(time.time() - t0, 1)})
    json.dump(res, open(os.path.join(out_dir, f"{teach}_{part}_{seed}.json"), "w"), indent=1)
    return teach, part, seed, res["seconds"]


# ---------------------------------------------------------------- scoring (the frozen criteria)
def load_results(out_dir, teach):
    """The job files of one teaching protocol, keyed by (part, seed)."""
    R = {}
    for f in glob.glob(os.path.join(out_dir, f"{teach}_*.json")):
        r = json.load(open(f))
        R[(r["part"], r["seed"])] = r
    return R


def seed_rungs(R, s):
    """The frozen criteria for one seed, from the job results R keyed by (part, seed): rung -> passes."""
    out = {}
    L, C = R.get(("life", s)), R.get(("controls", s))
    if L and C:
        out["R1"] = L["R1"]["decode"] - L["R1"]["null"] >= 0.30
        ctrlA = max(C["frozen_A"], C["shuffled_A"])
        out["R2"] = L["A_after_A"] >= 0.70 and L["A_after_A"] - ctrlA >= 0.20
        gain = L["A_after_A"] - L["A_pre"]
        out["R3"] = (gain > 0 and (L["A_after_restart"] - L["A_pre"]) >= 0.90 * gain
                     and L["A_reset_control"] <= L["A_pre"] + 0.10)
        ctrlB = max(C["frozen_B"], C["shuffled_B"])
        out["R4"] = (L["B_after_B"] >= 0.70 and L["B_after_B"] - ctrlB >= 0.20 and gain > 0
                     and L["A_after_B"] - L["A_pre"] >= 0.80 * gain)
        rv = L["revision"]
        out["R5"] = (rv["new_rule"] >= 0.70 and rv["others_mean_abs_change"] < 0.10
                     and rv["new_rule_after_restart"] >= 0.70 and C["frozen_new_rule"] < 0.70)
    ch = R.get(("chain", s))
    if ch:
        out["R6"] = ch["chain"] >= 0.50 and ch["chain"] - max(ch["a_only"], ch["b_only"]) >= 0.15
        if L:
            out["R6_life"] = L["chain_in_life"] >= 0.50 and L["chain_in_life"] - max(ch["a_only"], ch["b_only"]) >= 0.15
    la = R.get(("ladder", s))
    if la:
        out["A12"] = la["A12"] >= 0.70
    for g in ("G1", "G2"):
        gg = R.get((g, s))
        if gg:
            out[g] = gg["native_test"] >= 0.40 and gg["native_test"] - max(gg["frozen_test"], gg["shuffled_test"]) >= 0.15
    return out


def score(out_dir, seeds):
    for teach in ("bandit", "supervised"):
        R = load_results(out_dir, teach)
        if not R:
            continue
        print(f"\n== {teach} ==")
        rows = {k: [] for k in ("R1", "R2", "R3", "R4", "R5", "R6", "R6_life", "A12", "G1", "G2")}
        for s in seeds:
            for k, v in seed_rungs(R, s).items():
                rows[k].append(v)
        for k, v in rows.items():
            if v:
                print(f"  {k}: {sum(v)}/{len(v)} seeds pass -> {'PASSES (all seeds)' if all(v) else 'fails'}")
        g = lambda part, key: [R[(part, s)][key] for s in seeds if (part, s) in R]
        if g("life", "A_after_A"):
            rv = [R[("life", s)]["revision"] for s in seeds if ("life", s) in R]
            print(f"  life: A {np.round(g('life', 'A_after_A'), 2).tolist()} after restart "
                  f"{np.round(g('life', 'A_after_restart'), 2).tolist()} reset ctrl {np.round(g('life', 'A_reset_control'), 2).tolist()}")
            print(f"        B {np.round(g('life', 'B_after_B'), 2).tolist()} A after B {np.round(g('life', 'A_after_B'), 2).tolist()}")
            print(f"        revise new {[round(x['new_rule'], 2) for x in rv]} others {[round(x['others_mean_abs_change'], 2) for x in rv]} "
                  f"after restart new {[round(x['new_rule_after_restart'], 2) for x in rv]} old {[round(x['old_rule_after_restart'], 2) for x in rv]}")
            if all("old_rule_before" in x for x in rv):
                print(f"        changed cue on its OLD rule before revision {[round(x['old_rule_before'], 2) for x in rv]}; "
                      f"new rule after 20 / 40 practice episodes {[round(x['new_rule_after_more_practice']['20'], 2) for x in rv]} / "
                      f"{[round(x['new_rule_after_more_practice']['40'], 2) for x in rv]}")
            print(f"        chain in life direct {np.round(g('life', 'chain_in_life'), 2).tolist()} hop "
                  f"{np.round(g('life', 'chain_in_life_hop'), 2).tolist()}; R1 decode "
                  f"{[round(R[('life', s)]['R1']['decode'], 2) for s in seeds if ('life', s) in R]}")
        if g("controls", "frozen_A"):
            print(f"  controls: frozen A {np.round(g('controls', 'frozen_A'), 2).tolist()} shuffled A "
                  f"{np.round(g('controls', 'shuffled_A'), 2).tolist()} shuffled B {np.round(g('controls', 'shuffled_B'), 2).tolist()}")
        if g("ladder", "A12"):
            print(f"  ladder: A12 {np.round(g('ladder', 'A12'), 2).tolist()} A24 {np.round(g('ladder', 'A24'), 2).tolist()}")
        for gname in ("G1", "G2"):
            if g(gname, "native_test"):
                print(f"  {gname}: trained {np.round(g(gname, 'native_train'), 2).tolist()} held-out "
                      f"{np.round(g(gname, 'native_test'), 2).tolist()} (frozen {np.round(g(gname, 'frozen_test'), 2).tolist()}, "
                      f"shuffled {np.round(g(gname, 'shuffled_test'), 2).tolist()})")
        if g("chain", "chain"):
            print(f"  chain (fresh): direct {np.round(g('chain', 'chain'), 2).tolist()} hop {np.round(g('chain', 'chain_hop'), 2).tolist()} "
                  f"A-only {np.round(g('chain', 'a_only'), 2).tolist()} B-only {np.round(g('chain', 'b_only'), 2).tolist()}")
        if g("similar", "A_after_S"):
            print(f"  similar: A kept {[None if x is None else round(x, 2) for x in g('similar', 'A_kept')]} S "
                  f"{np.round(g('similar', 'S_after_S'), 2).tolist()}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", default="189,190,191,192,193,194,195,196")
    ap.add_argument("--teach", default="bandit,supervised")
    ap.add_argument("--parts", default=",".join(PARTS))
    ap.add_argument("--variant", default=VARIANT)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--quick", action="store_true", help="code smoke: per_cue 3, eval reps 3 (no result)")
    ap.add_argument("--score", action="store_true")
    ap.add_argument("--out", default=OUT)
    a = ap.parse_args()
    seeds = [int(s) for s in a.seeds.split(",")]
    if a.score:
        return score(a.out, seeds)
    out_dir = a.out if not a.quick else a.out + "_quick"
    os.makedirs(out_dir, exist_ok=True)
    eval_reps = 3 if a.quick else T.CFG["eval_reps"]
    jobs = [(s, a.variant, teach, part, 3 if a.quick else PER_CUE[teach], eval_reps, out_dir)
            for teach in a.teach.split(",") for part in a.parts.split(",") for s in seeds]
    order = {"ladder": 0, "life": 1, "G1": 2, "G2": 3, "chain": 4, "similar": 5, "controls": 6}
    jobs.sort(key=lambda j: (j[2] != "bandit", order[j[3]]))            # the longest jobs first
    print("code:", T.code_version(), flush=True)
    with mp.get_context("spawn").Pool(min(a.workers, 8, len(jobs))) as pool:
        for teach, part, seed, secs in pool.imap_unordered(run_job, jobs):
            print(f"done {teach:10s} {part:8s} {seed} ({secs}s)", flush=True)


if __name__ == "__main__":
    main()
