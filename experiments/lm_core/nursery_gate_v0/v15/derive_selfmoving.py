#!/usr/bin/env python3
"""THE SELF-MOVING ORGANISM, derived (DESIGN 11.41): the adaptation strength from the race, and the re-entrant beat's
gain and length checked on held-out seeds. Part 2's rule is declared in 11.41 before its numbers. No learning outcome.

PART 1 (derived; the mean-field race of derive_race.py with adaptation, canon parameters, no data). Each register's
units carry a_r with da_r/dt = (x_r^2 - a_r)/tau_a and an excitability lowered by kappa a_r. The living protocol of a
revision practice episode: the copy is engaged and driven for one episode (25 tu), a 1-tu free gap, then the race (800
steps; the winner has the larger mean amplitude over the last 200). Reported against kappa: r_hi, the drive ratio
h_old/h_copy above which the old home displaces the engaged copy (11.35: 1.35 at kappa 0), and the engaged amplitude
under saturated fatigue (the read's drive on L). The useful window is 1.0 < r_hi <= 1.075: an engaged register keeps a
cue against an equal or weaker rival (no spontaneous switching), but loses it to a rival with the canon's median
old-home/copy key ratio (1.075 = 0.700/0.647, OWN_P50 at 16 and 4 presentations).
PART 2 (held-out seeds 201-208; FEMSG trained reward-only, then measured on copies with the mechanisms switched on):
- the re-entrant beat on CHAIN organisms (A' observed, B' learned; 96 per cue): chain direct for relay gain x length,
  against the same beat on A_ONLY organisms (the R6 control) and the harness hop;
- its cost on ordinary reads: A and B accuracy of life organisms (A then B, 96 per cue) with the beat on;
- adaptation at kappa (part 1's window) on the revision practice of the same life organisms: the changed cue's new-rule
  accuracy after 10 episodes, the others' change, and A/B accuracy with adaptation on.
PART 3 (DESIGN 11.42; the same held-out seeds and organisms): the beat with the cue clamp KEPT and the relay ADDED, at
relay gain {4, 6, 8} x adaptation kappa {0, 0.65}, 800 steps, on copies (chain direct against A_ONLY, and the A/B reads
of life organisms); then the setting the declared rule chooses, LIVED: the mechanisms on from birth, through
observation, training and every read. The rule is in 11.42 and in part3() below.
PART 4 (DESIGN 11.43; the same seeds and organisms): the beat with the motor vocabulary CANCELLED on the re-entrant path
(relay_cancel: L's phasors minus their projection on the action codes' span), clamp released or kept x relay gain
{4, 8} x kappa {0, 0.65}, 800 steps, on copies; then the setting the rule in part4() chooses, lived from birth.
PART 5 (11.43 diagnostic, no rule): the B reads of part 4's nearest miss, each with its pre-beat MOUTH margin and action.
usage: derive_selfmoving.py [--part 1|2|3|4|5] [--workers 8]
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import copy  # noqa: E402
import json  # noqa: E402
import multiprocessing as mp  # noqa: E402

import numpy as np  # noqa: E402

import gate_life as GL  # noqa: E402
import test_minimal_scaffold as T  # noqa: E402

OUT = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d258_selfmoving")
MU, G, S, LAM, DT = -0.2, 1.0, 1.0, 4.0, 0.01
GAP, WINDOW, RECORD, EPISODE = 100, 800, 200, 2500
TAU = 10.0
KAPPAS = (0.0, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7)
GAINS = (2.0, 4.0)
LENGTHS = (400, 800)
KAPPAS2 = (0.0, 0.6, 0.65, 0.7)                  # excitability adaptation around part 1's window


# ---- part 1: the mean-field race with adaptation ---------------------------------------------------------------------
A_REF = 2.3                       # the saturated engaged power per unit (amplitude ~1.52, part 1 at kappa 0)


def mf_run(x, a, h, steps, kappa, record=0, frozen=False, mode="input"):
    rec = []
    for t in range(steps):
        P = 2.0 * x * x
        mu = MU - kappa * a if mode == "mu" else MU
        he = h * np.clip(1.0 - kappa * a / A_REF, 0.0, 1.0) if mode == "input" else h
        Pi = P * np.clip(1.0 - kappa * a / A_REF, 0.0, 1.0) if mode == "inhib" else P   # the inhibition each register exerts
        x = np.maximum(x + DT * ((mu + G * x * x - S * x ** 4 - 2.0 * LAM * (Pi.sum() - Pi)) * x + he), 0.0)
        if not frozen:
            a = a + (DT / TAU) * (x * x - a)
        if record and t >= steps - record:
            rec.append(x.copy())
    return x, a, (np.mean(rec, axis=0) if rec else None)


def mf_race(r, kappa, start="copy", m_old=0.700, m_copy=0.647, m_rival=0.21, wp=2.0, nb=14, mode="input"):
    cur = lambda m: m * 1.2 * wp * np.sqrt(11.0)
    hc, hb = cur(m_copy), cur(m_rival)
    h = np.array([r * hc, hc] + [hb] * nb)
    x, a = np.full(2 + nb, 0.2), np.zeros(2 + nb)
    x[0 if start == "old" else 1] = 0.851
    x, a, _ = mf_run(x, a, h, EPISODE, kappa, mode=mode)      # the previous episode: the incumbent keeps its cue
    x, a, _ = mf_run(x, a, np.zeros_like(h), GAP, kappa, mode=mode)   # the free gap
    _, _, mean = mf_run(x, a, h, WINDOW, kappa, RECORD, mode=mode)
    return "old" if mean[0] > mean[1] else "copy"


def r_hi(kappa, mode="input"):
    lo, hi = 0.5, 4.0
    if mf_race(lo, kappa, mode=mode) == mf_race(hi, kappa, mode=mode):
        return None
    for _ in range(25):
        mid = (lo * hi) ** 0.5
        lo, hi = (lo, mid) if mf_race(mid, kappa, mode=mode) == "old" else (mid, hi)
    return round(hi, 3)


def engaged_amplitude(kappa, mode="input"):
    cur = lambda m: m * 1.2 * 2.0 * np.sqrt(11.0)
    h = np.array([cur(0.700)] + [cur(0.21)] * 15)
    x, a = np.full(16, 0.2), np.zeros(16)
    x[0] = 0.851
    x, a, mean = mf_run(x, a, h, 5000, kappa, RECORD, mode=mode)
    return round(float(mean[0]), 3)


def part1():
    out = {}
    for mode in ("mu", "input", "inhib"):
        for k in KAPPAS:
            out[f"{mode}_{k}"] = {"r_hi": r_hi(k, mode), "engaged_amplitude_saturated": engaged_amplitude(k, mode)}
            print(f"part 1, {mode} adaptation, kappa {k}: r_hi {out[f'{mode}_{k}']['r_hi']}, engaged amplitude under "
                  f"saturated fatigue {out[f'{mode}_{k}']['engaged_amplitude_saturated']}")
    return out


# ---- part 2: held-out, full dynamics ---------------------------------------------------------------------------------
VARIANT = "lv-resC-cal-L4-MV583-FEMSGH"           # FEMSG with the self-moving hooks, both off for training


def set_mech(sc, gain=0.0, length=0, kappa=0.0, clamp=False):
    sc.relay_gain, sc.relay_steps, sc.relay_clamp = gain, length, clamp
    sc.sub.kappa, sc.sub.mode, sc.sub.tau_a = kappa, "mu", TAU
    sc.sub.a = None
    return sc


def chain_job(seed):
    world = T.make_chain_world(seed)
    out = {}
    for tag, arm in enumerate(("chain", "a_only")):
        sc = T.make(seed, VARIANT, world, 70 + tag)
        rng = np.random.default_rng([seed, 7, 70 + tag])
        T.observe(sc, world, world.cues("x"), 96, rng)
        if arm == "chain":
            GL.train(sc, world, world.cues("o"), 96, rng, "bandit")
        base = T.evaluate_chain(copy.deepcopy(sc), world, 0)
        out[arm] = {"off": base[0], "hop": base[1]}
        for g in GAINS:
            for n in LENGTHS:
                out[arm][f"g{g}_n{n}"] = T.evaluate_chain(set_mech(copy.deepcopy(sc), g, n), world, 0)[0]
    return out


def life_job(seed):
    world = T.make_bandit_world(seed)
    sc = T.make(seed, VARIANT, world)
    rng = np.random.default_rng([seed, 7])
    GL.train(sc, world, world.cues("A"), 96, rng, "bandit")
    GL.train(sc, world, world.cues("B"), 96, rng, "bandit")
    out = {"A_off": T.evaluate(copy.deepcopy(sc), world, "A", 0)[0], "B_off": T.evaluate(copy.deepcopy(sc), world, "B", 1)[0]}
    for g in GAINS:
        for n in LENGTHS:
            out[f"A_g{g}_n{n}"] = T.evaluate(set_mech(copy.deepcopy(sc), g, n), world, "A", 0)[0]
            out[f"B_g{g}_n{n}"] = T.evaluate(set_mech(copy.deepcopy(sc), g, n), world, "B", 1)[0]
    crng = np.random.default_rng([seed, 9])
    c_star = int(crng.choice(world.cues("A")))
    new_a = int((world.rule[c_star] + 1 + crng.integers(3)) % 4)
    w2 = world.revise(c_star, new_a)
    _, beforeA = T.evaluate(copy.deepcopy(sc), world, "A", 0)
    for k in KAPPAS2:
        s2 = set_mech(copy.deepcopy(sc), kappa=k)
        prng = np.random.default_rng([seed, 9, 1])
        for _ in range(T.REVISE_EPISODES):
            noisy, mask = w2.present(c_star, prng, 1)
            GL.teach_one(s2, "bandit", w2, c_star, noisy[0], mask[0])
        _, pA = T.evaluate(copy.deepcopy(s2), w2, "A", 0)
        others = [c for c in beforeA if c != c_star]
        out[f"revise_k{k}"] = {"new_rule": pA[c_star],
                               "others_change": float(np.mean([abs(pA[c] - beforeA[c]) for c in others]))}
        out[f"A_k{k}"] = T.evaluate(set_mech(copy.deepcopy(sc), kappa=k), world, "A", 0)[0]
        out[f"B_k{k}"] = T.evaluate(set_mech(copy.deepcopy(sc), kappa=k), world, "B", 1)[0]
    return out


def job(args):
    kind, seed = args
    return kind, seed, (chain_job(seed) if kind == "chain" else life_job(seed))


def part2(workers):
    jobs = [(k, s) for k in ("life", "chain") for s in range(201, 209)]
    res = {"chain": {}, "life": {}}
    with mp.get_context("spawn").Pool(min(workers, 8)) as pool:
        for kind, seed, r in pool.imap_unordered(job, jobs):
            res[kind][seed] = r
            print(f"done {kind} {seed}", flush=True)
    ch, li = res["chain"], res["life"]
    seeds = sorted(ch)
    print("chain direct (mechanisms off) ", [round(ch[s]["chain"]["off"], 2) for s in seeds], "hop",
          [round(ch[s]["chain"]["hop"], 2) for s in seeds], "A-only off", [round(ch[s]["a_only"]["off"], 2) for s in seeds])
    for g in GAINS:
        for n in LENGTHS:
            k = f"g{g}_n{n}"
            ok = sum(ch[s]["chain"][k] >= 0.50 and ch[s]["chain"][k] - ch[s]["a_only"][k] >= 0.15 for s in seeds)
            dA = np.mean([li[s][f"A_{k}"] - li[s]["A_off"] for s in seeds])
            dB = np.mean([li[s][f"B_{k}"] - li[s]["B_off"] for s in seeds])
            print(f"beat gain {g} length {n}: chain {[round(ch[s]['chain'][k], 2) for s in seeds]} A-only "
                  f"{[round(ch[s]['a_only'][k], 2) for s in seeds]} R6-style {ok}/8; ordinary reads dA {dA:+.3f} dB {dB:+.3f}")
    for k in KAPPAS2:
        rv = [li[s][f"revise_k{k}"] for s in seeds]
        print(f"adaptation kappa {k}: revise new rule {[round(r['new_rule'], 2) for r in rv]} (>= 0.70: "
              f"{sum(r['new_rule'] >= 0.70 for r in rv)}/8), others {np.mean([r['others_change'] for r in rv]):.3f}; "
              f"A {np.mean([li[s][f'A_k{k}'] for s in seeds]):.3f} B {np.mean([li[s][f'B_k{k}'] for s in seeds]):.3f}")
    return res


# ---- part 3 (11.42): the cue clamp kept, the relay added -------------------------------------------------------------
GAINS3 = (4.0, 6.0, 8.0)
KAPPAS3 = (0.0, 0.65)
LENGTH3 = 800


def chain_orgs(seed, mech=None):
    """Part 2's chain organism and its A_ONLY twin (same seeds and streams); mech = (gain, kappa): on from birth."""
    world, orgs = T.make_chain_world(seed), {}
    for tag, arm in enumerate(("chain", "a_only")):
        sc = T.make(seed, VARIANT, world, 70 + tag)
        if mech:
            set_mech(sc, mech[0], LENGTH3, mech[1], True)
        rng = np.random.default_rng([seed, 7, 70 + tag])
        T.observe(sc, world, world.cues("x"), 96, rng)
        if arm == "chain":
            GL.train(sc, world, world.cues("o"), 96, rng, "bandit")
        orgs[arm] = sc
    return world, orgs


def life_org(seed, mech=None):
    world = T.make_bandit_world(seed)
    sc = T.make(seed, VARIANT, world)
    if mech:
        set_mech(sc, mech[0], LENGTH3, mech[1], True)
    rng = np.random.default_rng([seed, 7])
    GL.train(sc, world, world.cues("A"), 96, rng, "bandit")
    GL.train(sc, world, world.cues("B"), 96, rng, "bandit")
    return world, sc


def job3(args):
    kind, seed, mech = args
    out = {}
    if kind == "chain":
        world, orgs = chain_orgs(seed, mech)
        for arm, sc in orgs.items():
            if mech:
                out[arm] = {"lived": T.evaluate_chain(copy.deepcopy(sc), world, 0)[0]}
                continue
            base = T.evaluate_chain(copy.deepcopy(sc), world, 0)
            out[arm] = {"off": base[0], "hop": base[1]}
            for g in GAINS3:
                for k in KAPPAS3:
                    out[arm][f"g{g}_k{k}"] = T.evaluate_chain(set_mech(copy.deepcopy(sc), g, LENGTH3, k, True), world, 0)[0]
    else:
        world, sc = life_org(seed, mech)
        if mech:
            out = {"A_lived": T.evaluate(copy.deepcopy(sc), world, "A", 0)[0],
                   "B_lived": T.evaluate(copy.deepcopy(sc), world, "B", 1)[0]}
        else:
            out = {"A_off": T.evaluate(copy.deepcopy(sc), world, "A", 0)[0],
                   "B_off": T.evaluate(copy.deepcopy(sc), world, "B", 1)[0]}
            for g in GAINS3:
                for k in KAPPAS3:
                    s = f"g{g}_k{k}"
                    out[f"A_{s}"] = T.evaluate(set_mech(copy.deepcopy(sc), g, LENGTH3, k, True), world, "A", 0)[0]
                    out[f"B_{s}"] = T.evaluate(set_mech(copy.deepcopy(sc), g, LENGTH3, k, True), world, "B", 1)[0]
    return kind, seed, out


def qualifies(chain, a_only, dA, dB):
    """11.42's rule for one setting: chain direct >= 0.50 and >= 0.15 above the A_ONLY twin on >= 6/8 seeds, and the
    seed-mean change of the A reads and of the B reads each >= -0.03 (a gain is no cost)."""
    ok = sum(c >= 0.50 and c - a >= 0.15 for c, a in zip(chain, a_only))
    return ok, ok >= 6 and dA >= -0.03 and dB >= -0.03


def part3(workers):
    seeds = list(range(201, 209))
    res = {"copies": {"chain": {}, "life": {}}, "lived": {"chain": {}, "life": {}}, "chosen": None}
    with mp.get_context("spawn").Pool(min(workers, 8)) as pool:
        for kind, seed, r in pool.imap_unordered(job3, [(k, s, None) for k in ("life", "chain") for s in seeds]):
            res["copies"][kind][seed] = r
            print(f"done copies {kind} {seed}", flush=True)
        ch, li = res["copies"]["chain"], res["copies"]["life"]
        print("mechanisms off: chain direct", [round(ch[s]["chain"]["off"], 2) for s in seeds], "A-only",
              [round(ch[s]["a_only"]["off"], 2) for s in seeds], "A", round(np.mean([li[s]["A_off"] for s in seeds]), 3),
              "B", round(np.mean([li[s]["B_off"] for s in seeds]), 3), flush=True)
        table = {}
        for g in GAINS3:
            for k in KAPPAS3:
                s = f"g{g}_k{k}"
                c, a = [ch[x]["chain"][s] for x in seeds], [ch[x]["a_only"][s] for x in seeds]
                dA = float(np.mean([li[x][f"A_{s}"] - li[x]["A_off"] for x in seeds]))
                dB = float(np.mean([li[x][f"B_{s}"] - li[x]["B_off"] for x in seeds]))
                n, q = qualifies(c, a, dA, dB)
                table[s] = {"chain": c, "a_only": a, "dA": dA, "dB": dB, "r6_style": n, "qualifies": q}
                print(f"clamp kept, relay gain {g}, kappa {k}: chain {[round(v, 2) for v in c]} A-only "
                      f"{[round(v, 2) for v in a]} R6-style {n}/8; reads dA {dA:+.3f} dB {dB:+.3f}; "
                      f"{'QUALIFIES' if q else 'no'}", flush=True)
        res["copies_table"] = table
        chosen = None
        for g in GAINS3:
            if table[f"g{g}_k0.65"]["qualifies"]:
                chosen = (g, 0.65)
            elif table[f"g{g}_k0.0"]["qualifies"]:
                chosen = (g, 0.0)
            if chosen:
                break
        res["chosen"] = chosen
        if not chosen:
            print("RULE: no setting qualifies on copies; the refinement fails as designed; nothing is lived", flush=True)
            return res
        print(f"RULE: chosen relay gain {chosen[0]}, kappa {chosen[1]}; living it from birth", flush=True)
        for kind, seed, r in pool.imap_unordered(job3, [(k, s, chosen) for k in ("life", "chain") for s in seeds]):
            res["lived"][kind][seed] = r
            print(f"done lived {kind} {seed}", flush=True)
    lc, ll = res["lived"]["chain"], res["lived"]["life"]
    c, a = [lc[x]["chain"]["lived"] for x in seeds], [lc[x]["a_only"]["lived"] for x in seeds]
    dA = float(np.mean([ll[x]["A_lived"] - li[x]["A_off"] for x in seeds]))
    dB = float(np.mean([ll[x]["B_lived"] - li[x]["B_off"] for x in seeds]))
    n, q = qualifies(c, a, dA, dB)
    res["lived_table"] = {"chain": c, "a_only": a, "dA": dA, "dB": dB, "r6_style": n, "qualifies": q}
    print(f"LIVED at gain {chosen[0]} kappa {chosen[1]}: chain {[round(v, 2) for v in c]} A-only {[round(v, 2) for v in a]} "
          f"R6-style {n}/8; reads dA {dA:+.3f} dB {dB:+.3f} (against the organism lived with the mechanisms off); "
          f"{'HOLDS: goes to a preregistered gate_life test' if q else 'DOES NOT HOLD: no test'}", flush=True)
    return res


# ---- part 4 (11.43): the beat with the motor vocabulary cancelled on the re-entrant path -----------------------------
SETTINGS4 = [(clamp, g, k) for clamp in (False, True) for g in (4.0, 8.0) for k in (0.0, 0.65)]


def set_mech4(sc, clamp, gain, kappa):
    set_mech(sc, gain, LENGTH3, kappa, clamp)
    sc.relay_cancel = True
    return sc


def name4(clamp, g, k):
    return f"{'kept' if clamp else 'released'}_g{g}_k{k}"


def job4(args):
    kind, seed, mech = args
    out = {}
    if kind == "chain":
        world = T.make_chain_world(seed)
        for tag, arm in enumerate(("chain", "a_only")):
            sc = T.make(seed, VARIANT, world, 70 + tag)
            if mech:
                set_mech4(sc, *mech)
            rng = np.random.default_rng([seed, 7, 70 + tag])
            T.observe(sc, world, world.cues("x"), 96, rng)
            if arm == "chain":
                GL.train(sc, world, world.cues("o"), 96, rng, "bandit")
            if mech:
                out[arm] = {"lived": T.evaluate_chain(copy.deepcopy(sc), world, 0)[0]}
                continue
            out[arm] = {"off": T.evaluate_chain(copy.deepcopy(sc), world, 0)[0]}
            for st in SETTINGS4:
                out[arm][name4(*st)] = T.evaluate_chain(set_mech4(copy.deepcopy(sc), *st), world, 0)[0]
    else:
        world = T.make_bandit_world(seed)
        sc = T.make(seed, VARIANT, world)
        if mech:
            set_mech4(sc, *mech)
        rng = np.random.default_rng([seed, 7])
        GL.train(sc, world, world.cues("A"), 96, rng, "bandit")
        GL.train(sc, world, world.cues("B"), 96, rng, "bandit")
        if mech:
            out = {"A_lived": T.evaluate(copy.deepcopy(sc), world, "A", 0)[0],
                   "B_lived": T.evaluate(copy.deepcopy(sc), world, "B", 1)[0]}
        else:
            out = {"A_off": T.evaluate(copy.deepcopy(sc), world, "A", 0)[0],
                   "B_off": T.evaluate(copy.deepcopy(sc), world, "B", 1)[0]}
            for st in SETTINGS4:
                out[f"A_{name4(*st)}"] = T.evaluate(set_mech4(copy.deepcopy(sc), *st), world, "A", 0)[0]
                out[f"B_{name4(*st)}"] = T.evaluate(set_mech4(copy.deepcopy(sc), *st), world, "B", 1)[0]
    return kind, seed, out


def part4(workers):
    """11.43's rule: a setting qualifies as in 11.42 (qualifies()); chosen: the qualifying setting with the most R6-style
    seeds, ties to the smaller worst read change max(-dA, -dB), then to the smaller gain. The chosen setting, lived from
    birth, must meet the same criteria."""
    seeds = list(range(201, 209))
    res = {"copies": {"chain": {}, "life": {}}, "lived": {"chain": {}, "life": {}}, "chosen": None}
    with mp.get_context("spawn").Pool(min(workers, 8)) as pool:
        for kind, seed, r in pool.imap_unordered(job4, [(k, s, None) for k in ("life", "chain") for s in seeds]):
            res["copies"][kind][seed] = r
            print(f"done copies {kind} {seed}", flush=True)
        ch, li = res["copies"]["chain"], res["copies"]["life"]
        print("mechanisms off: chain direct", [round(ch[s]["chain"]["off"], 2) for s in seeds], "A-only",
              [round(ch[s]["a_only"]["off"], 2) for s in seeds], "A", round(np.mean([li[s]["A_off"] for s in seeds]), 3),
              "B", round(np.mean([li[s]["B_off"] for s in seeds]), 3), flush=True)
        table, ranked = {}, []
        for st in SETTINGS4:
            s = name4(*st)
            c, a = [ch[x]["chain"][s] for x in seeds], [ch[x]["a_only"][s] for x in seeds]
            dA = float(np.mean([li[x][f"A_{s}"] - li[x]["A_off"] for x in seeds]))
            dB = float(np.mean([li[x][f"B_{s}"] - li[x]["B_off"] for x in seeds]))
            n, q = qualifies(c, a, dA, dB)
            table[s] = {"chain": c, "a_only": a, "dA": dA, "dB": dB, "r6_style": n, "qualifies": q}
            print(f"cancelled beat, clamp {'kept' if st[0] else 'released'}, gain {st[1]}, kappa {st[2]}: chain "
                  f"{[round(v, 2) for v in c]} A-only {[round(v, 2) for v in a]} R6-style {n}/8; reads dA {dA:+.3f} "
                  f"dB {dB:+.3f}; {'QUALIFIES' if q else 'no'}", flush=True)
            if q:
                ranked.append((-n, max(-dA, -dB), st[1], st))
        res["copies_table"] = table
        if not ranked:
            print("RULE: no setting qualifies on copies; the cancelled beat fails as designed; nothing is lived", flush=True)
            return res
        chosen = min(ranked)[3]
        res["chosen"] = chosen
        print(f"RULE: chosen {name4(*chosen)}; living it from birth", flush=True)
        for kind, seed, r in pool.imap_unordered(job4, [(k, s, chosen) for k in ("life", "chain") for s in seeds]):
            res["lived"][kind][seed] = r
            print(f"done lived {kind} {seed}", flush=True)
    lc, ll = res["lived"]["chain"], res["lived"]["life"]
    c, a = [lc[x]["chain"]["lived"] for x in seeds], [lc[x]["a_only"]["lived"] for x in seeds]
    dA = float(np.mean([ll[x]["A_lived"] - li[x]["A_off"] for x in seeds]))
    dB = float(np.mean([ll[x]["B_lived"] - li[x]["B_off"] for x in seeds]))
    n, q = qualifies(c, a, dA, dB)
    res["lived_table"] = {"chain": c, "a_only": a, "dA": dA, "dB": dB, "r6_style": n, "qualifies": q}
    print(f"LIVED {name4(*chosen)}: chain {[round(v, 2) for v in c]} A-only {[round(v, 2) for v in a]} R6-style {n}/8; "
          f"reads dA {dA:+.3f} dB {dB:+.3f} (against the organism lived with the mechanisms off); "
          f"{'HOLDS: goes to a preregistered gate_life test' if q else 'DOES NOT HOLD: no test'}", flush=True)
    return res


# ---- part 5 (11.43 diagnostic, no rule): which B reads the cancelled beat changes -----------------------------------
DIAG = (False, 8.0, 0.0)          # 11.43's nearest miss: clamp released, gain 8, kappa 0, motor vocabulary cancelled


def diag_job(seed):
    """The B evaluation of 11.43 part 4 (the same organisms, presentations and noise streams as T.evaluate(.., 'B', 1)),
    with each read's pre-beat state kept: MOUTH's margin (top minus second agreement) and action before the beat, the
    action after it, and the cue's rule."""
    from w1.organism_w1 import L as LSL
    _, sc = life_org(seed, None)
    world = T.make_bandit_world(seed)
    s2 = set_mech4(copy.deepcopy(sc), *DIAG)
    reps = T.CFG["eval_reps"]
    rng, dyn = np.random.default_rng([T.EVAL_SEED, 1]), np.random.default_rng([T.EVAL_SEED, 2, 1])
    rows = []
    for c in world.cues("B"):
        noisy, mask = world.present(c, rng, reps)
        for k in range(reps):
            _, a, _ = s2.present(noisy[k], mask[k], learn=False, rng=dyn)
            th = np.angle(s2._pre_beat[0, LSL])
            sc_ = np.abs(np.mean(np.exp(1j * (th[None, :] - s2.codes)), axis=1))
            top = np.sort(sc_)[::-1]
            rows.append({"cue": int(c), "rule": int(world.rule[c]), "pre": int(np.argmax(sc_)), "post": int(a),
                         "margin": float(top[0] - top[1]), "top": float(top[0])})
    return seed, rows


def part5(workers):
    seeds = list(range(201, 209))
    res = {}
    with mp.get_context("spawn").Pool(min(workers, 8)) as pool:
        for seed, rows in pool.imap_unordered(diag_job, seeds):
            res[seed] = rows
            print(f"done diag {seed}", flush=True)
    allr = [r for s in seeds for r in res[s]]
    pre = np.mean([r["pre"] == r["rule"] for r in allr])
    post = np.mean([r["post"] == r["rule"] for r in allr])
    print(f"B reads {len(allr)}: correct before the beat {pre:.3f}, after it {post:.3f} (change {post - pre:+.3f})", flush=True)
    m = np.array([r["margin"] for r in allr])
    edges = np.quantile(m, [0, 1 / 3, 2 / 3, 1])
    for b in range(3):
        sel = [r for r in allr if edges[b] <= r["margin"] <= edges[b + 1] + (1e-12 if b == 2 else -1e-12)]
        ch = [r for r in sel if r["pre"] != r["post"]]
        rw = sum(r["pre"] == r["rule"] and r["post"] != r["rule"] for r in ch)
        wr = sum(r["pre"] != r["rule"] and r["post"] == r["rule"] for r in ch)
        ww = len(ch) - rw - wr
        print(f"MOUTH margin tercile {b + 1} [{edges[b]:.3f}, {edges[b + 1]:.3f}]: {len(sel)} reads, {len(ch)} changed "
              f"({len(ch) / max(len(sel), 1):.1%}): right->wrong {rw}, wrong->right {wr}, wrong->other wrong {ww}; "
              f"correct before {np.mean([r['pre'] == r['rule'] for r in sel]):.2f}", flush=True)
    return res


# ---- part 6 (DESIGN 11.46): the recognized beat, lived; scores d260_recognized_beat/run.sh's jobs by the declared rule
REC = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d260_recognized_beat")


def part6(rec=REC, seeds=tuple(range(209, 217))):
    """11.46's rule on the lived derivation (held-out 209-216; gate_life bandit, parts life and chain; FEMSGR in R/,
    FEMSG in G/, the same seeds and streams). FEMSGR qualifies iff (a) R6 as gate_life scores it holds on >= 6/8 seeds;
    (b) the seed-mean change against FEMSG of A after A, A after restart, B after B and A after B is each >= -0.03;
    (c) R5's new rule reaches 0.70 on at least as many seeds as FEMSG's, and training success on A and B changes by
    >= -0.03 (seed mean). The gate's firing is reported beside the rule. 11.47 (part 8) applies the same rule."""
    seeds = list(seeds)
    ld = lambda arm, part, s: json.load(open(os.path.join(rec, arm, f"bandit_{part}_{s}.json")))
    R = {s: (ld("R", "life", s), ld("R", "chain", s)) for s in seeds}
    G = {s: (ld("G", "life", s), ld("G", "chain", s)) for s in seeds}
    r6 = lambda ch: ch["chain"] >= 0.50 and ch["chain"] - max(ch["a_only"], ch["b_only"]) >= 0.15
    nR, nG = sum(r6(R[s][1]) for s in seeds), sum(r6(G[s][1]) for s in seeds)
    rnd = lambda xs: [round(x, 2) for x in xs]
    for arm, X in (("FEMSGR", R), ("FEMSG ", G)):
        print(f"{arm} chain direct {rnd([X[s][1]['chain'] for s in seeds])} A-only {rnd([X[s][1]['a_only'] for s in seeds])} "
              f"B-only {rnd([X[s][1]['b_only'] for s in seeds])} hop {rnd([X[s][1]['chain_hop'] for s in seeds])}", flush=True)
    print(f"(a) R6 (gate_life's scoring): FEMSGR {nR}/8 (FEMSG {nG}/8) -> {'holds' if nR >= 6 else 'FAILS'}", flush=True)
    reads = ("A_after_A", "A_after_restart", "B_after_B", "A_after_B")
    d = {k: float(np.mean([R[s][0][k] - G[s][0][k] for s in seeds])) for k in reads}
    print("(b) life reads, seed-mean change against FEMSG: " + ", ".join(f"{k} {v:+.3f}" for k, v in d.items()) +
          f" -> {'holds' if all(v >= -0.03 for v in d.values()) else 'FAILS'}", flush=True)
    r5 = lambda L: L["revision"]["new_rule"] >= 0.70
    r5R, r5G = sum(r5(R[s][0]) for s in seeds), sum(r5(G[s][0]) for s in seeds)
    tr = {k: float(np.mean([R[s][0][k] - G[s][0][k] for s in seeds])) for k in ("train_success_A", "train_success_B")}
    print(f"(c) R5 new rule >= 0.70: FEMSGR {r5R}/8, FEMSG {r5G}/8; training success change "
          + ", ".join(f"{k} {v:+.3f}" for k, v in tr.items())
          + f" -> {'holds' if r5R >= r5G and all(v >= -0.03 for v in tr.values()) else 'FAILS'}", flush=True)
    ok = nR >= 6 and all(v >= -0.03 for v in d.values()) and r5R >= r5G and all(v >= -0.03 for v in tr.values())
    print(f"RULE: {'FEMSGR QUALIFIES: a preregistered gate_life test follows' if ok else 'FEMSGR does not qualify: the recognized beat fails as designed'}",
          flush=True)
    fire = lambda b, k: (b[k]["fired"], b[k]["checks"])
    for s in seeds:
        L, C = R[s]
        bl = L.get("beats_life")
        print(f"  seed {s}: gate fired, life learning {fire(bl, 'learn')} eval {fire(bl, 'eval')}; chain-in-life x "
              f"{fire(L['beats_chain_in_life_x'], 'eval')}; fresh x reads: CHAIN {fire(C['chain_beats_x'], 'eval')} "
              f"(match q10/50/90 {C['chain_beats_x']['eval']['match_q10_50_90']}"
              f"{', re-entry ' + str(C['chain_beats_x']['eval']['reentry_q10_50_90']) if 'reentry_q10_50_90' in C['chain_beats_x']['eval'] else ''}), "
              f"A-only {fire(C['a_only_beats_x'], 'eval')}, "
              f"B-only {fire(C['b_only_beats_x'], 'eval')}; training CHAIN {fire(C['chain_beats_train'], 'learn')}", flush=True)
    return {"r6": [nR, nG], "reads": d, "r5": [r5R, r5G], "train": tr, "qualifies": ok,
            "per_seed": {s: {"R_chain": R[s][1], "G_chain": G[s][1]} for s in seeds}}


# ---- part 7 (11.46 diagnostic, no rule): why the recognized beat's gate fires while the organism learns -------------
def diag46_job(args):
    """Re-lives one held-out FEMSGR organism (the gate draws no random numbers and the wrappers only label, so the life is
    the one d260 recorded) and records, at every gate check: the phase of the protocol, whether it fired, the best mature
    match and that register, which world cue P holds, which world pattern L holds (cue or outcome, and its agreement),
    how close L is to an action code, and which world cue the matched register's key resembles."""
    import physical_filing as PF
    kind, seed = args
    cur = {"phase": "birth", "world": None, "n": {}}
    rows = []
    orig = PF._SelfMoving._output_familiar

    def agree(a, B):
        return np.abs(np.mean(np.exp(1j * (a[None, :] - B)), axis=1))

    def patched(self, learn):
        fired = orig(self, learn)
        w, regs, full = self.sub.w[0], self._registers(), np.ones(16, dtype=bool)
        p, P = np.angle(w[16:32]), np.angle(w[0:16])
        mat = [m for m in range(self.n_registers) if self.carved[m] and self.n_acc[m] >= self.n_mature]
        ms = [self.key_match(p, full, regs[m]) for m in mat]
        m = mat[int(np.argmax(ms))] if mat else -1
        wd = cur["world"] or (T.make_bandit_world(seed) if kind == "life" else T.make_chain_world(seed))
        pats = wd.cue_codes
        amp = np.abs(w[32:]).reshape(self.n_registers, -1).mean(axis=1)
        rows.append({"phase": cur["phase"], "learn": bool(learn), "fired": bool(fired), "match": round(max(ms, default=0.0), 3),
                     "m": int(m), "engaged": int(np.argmax(amp)), "P_cue": int(np.argmax(agree(P, pats))),
                     "P_agree": round(float(agree(P, pats).max()), 3), "L_cue": int(np.argmax(agree(p, pats))),
                     "L_cue_agree": round(float(agree(p, pats).max()), 3), "L_code_agree": round(float(agree(p, self.codes).max()), 3),
                     "key_m_cue": int(np.argmax([self.key_match(c, full, regs[m]) for c in pats])) if m >= 0 else -1,
                     "key_m_cue_match": round(float(max(self.key_match(c, full, regs[m]) for c in pats)), 3) if m >= 0 else 0.0})
        return fired

    PF._SelfMoving._output_familiar = patched

    def tag(fn, name):
        def inner(*a, **k):
            if name == "teach" and cur["phase"].startswith("train"):
                return fn(*a, **k)                                   # a training episode keeps its phase
            world = next(x for x in list(a) + list(k.values()) if hasattr(x, "cue_codes"))
            which = next((x for x in a if isinstance(x, str) and x not in ("bandit", "supervised")), "")
            cur["n"][name] = cur["n"].get(name, 0) + 1
            prev = (cur["phase"], cur["world"])
            cur["phase"], cur["world"] = f"{name}{cur['n'][name]}{':' + which if which else ''}", world
            try:
                return fn(*a, **k)
            finally:
                cur["phase"], cur["world"] = prev
        return inner

    GL.train = tag(GL.train, "train")
    T.observe = tag(T.observe, "observe")
    T.evaluate = tag(T.evaluate, "eval")
    T.evaluate_chain = tag(T.evaluate_chain, "chain_eval")
    GL.teach_one = tag(GL.teach_one, "teach")
    GL.r1_decode = tag(GL.r1_decode, "r1")
    T.CFG["eval_reps"] = 24
    variant = "lv-resC-cal-L4-MV583-FEMSGR"
    res = GL.part_life(seed, variant, "bandit", 96) if kind == "life" else GL.part_chain(seed, variant, "bandit", 96)
    return kind, seed, res, rows


def part7(workers):
    jobs = [("life", 209), ("life", 211), ("chain", 210), ("chain", 213)]
    out = {}
    with mp.get_context("spawn").Pool(min(workers, len(jobs)), maxtasksperchild=1) as pool:   # fresh process per job
        for kind, seed, res, rows in pool.imap_unordered(diag46_job, jobs):
            ref = json.load(open(os.path.join(REC, "R", f"bandit_{kind}_{seed}.json")))
            same = all(json.loads(json.dumps(res[k])) == ref[k] for k in res if k in ref)
            out[f"{kind}_{seed}"] = rows
            print(f"== {kind} {seed}: re-lived {'identically' if same else 'DIFFERENTLY'} to d260", flush=True)
            ph = {}
            for r in rows:
                d = ph.setdefault(r["phase"].split("#")[0], [0, 0])
                d[0] += 1
                d[1] += int(r["fired"])
            print("   fires by phase:", {k: f"{v[1]}/{v[0]}" for k, v in ph.items() if v[1]}, flush=True)
            fr = [r for r in rows if r["fired"]]
            if fr:
                same_reg = np.mean([r["m"] == r["engaged"] for r in fr])
                own_cue = np.mean([r["key_m_cue"] == r["L_cue"] for r in fr])
                print(f"   fired checks: {len(fr)}; matched register = the engaged one {same_reg:.2f}; L's best world pattern "
                      f"agreement median {np.median([r['L_cue_agree'] for r in fr]):.2f}, L's best code agreement median "
                      f"{np.median([r['L_code_agree'] for r in fr]):.2f}; the matched key's cue = L's cue {own_cue:.2f}; "
                      f"L's cue = P's cue {np.mean([r['L_cue'] == r['P_cue'] for r in fr]):.2f}", flush=True)
                for r in fr[:6]:
                    print("    ", r, flush=True)
            nf = [r for r in rows if not r["fired"]]
            print(f"   unfired checks: L code agreement median {np.median([r['L_code_agree'] for r in nf]):.2f}, "
                  f"L world-pattern agreement median {np.median([r['L_cue_agree'] for r in nf]):.2f}", flush=True)
    return out


# ---- part 9 (DESIGN 11.48, preregistered): the Gate test's secondary claims S1-S3 ------------------------------------
def part9():
    """11.48's mechanism claim on the Gate test, pooled over 16 seeds: FEMSGR2 (d262/R) against FEMSG on the same seeds
    (d256 for the audit seeds 189-196, d262/G for the fresh seeds 217-224). SUPPORTED iff (S1) chain direct exceeds
    FEMSG's by >= 0.15 on >= 12/16 seeds; (S2) R6's per-seed criterion holds on >= 12/16; (S3) every other rung (R1-R5,
    A12, G1, G2) passes on the same number of seeds as FEMSG in each set, and the seed-mean change of each life read
    and of the G1 and G2 held-out reads is >= -0.03 in each set."""
    base = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev")
    d262 = os.path.join(base, "d262_gate_own_beat")
    Rr = GL.load_results(os.path.join(d262, "R"), "bandit")
    sets = {"audit 189-196": (list(range(189, 197)), GL.load_results(os.path.join(base, "d256_gate_life"), "bandit")),
            "fresh 217-224": (list(range(217, 225)), GL.load_results(os.path.join(d262, "G"), "bandit"))}
    s1 = s2 = 0
    s3 = True
    reads = [("life", k) for k in ("A_after_A", "A_after_restart", "B_after_B", "A_after_B")] + \
            [("G1", "native_test"), ("G2", "native_test")]
    for name, (seeds, Rg) in sets.items():
        print(f"== {name}", flush=True)
        for s in seeds:
            cr, cg = Rr[("chain", s)], Rg[("chain", s)]
            up, ok6 = cr["chain"] - cg["chain"] >= 0.15, GL.seed_rungs(Rr, s).get("R6", False)
            s1 += up
            s2 += ok6
            print(f"  {s}: chain direct {cg['chain']:.2f} -> {cr['chain']:.2f} (A-only {cr['a_only']:.2f}, B-only "
                  f"{cr['b_only']:.2f}, FEMSG hop {cg['chain_hop']:.2f}); +0.15: {'yes' if up else 'no'}; R6: "
                  f"{'yes' if ok6 else 'no'}", flush=True)
        for rung in ("R1", "R2", "R3", "R4", "R5", "A12", "G1", "G2", "R6", "R6_life"):
            nr = sum(GL.seed_rungs(Rr, s).get(rung, False) for s in seeds)
            ng = sum(GL.seed_rungs(Rg, s).get(rung, False) for s in seeds)
            same = nr == ng
            if rung not in ("R6", "R6_life"):
                s3 = s3 and same
            print(f"  {rung}: FEMSGR2 {nr}/8, FEMSG {ng}/8{'' if same or rung in ('R6', 'R6_life') else '  <- differs'}",
                  flush=True)
        for part, k in reads:
            d = float(np.mean([Rr[(part, s)][k] - Rg[(part, s)][k] for s in seeds]))
            s3 = s3 and d >= -0.03
            print(f"  {part} {k}: seed-mean change {d:+.3f}", flush=True)
    ok = s1 >= 12 and s2 >= 12 and s3
    print(f"S1 chain direct up by >= 0.15: {s1}/16 ({'holds' if s1 >= 12 else 'FAILS'}); S2 R6 per seed: {s2}/16 "
          f"({'holds' if s2 >= 12 else 'FAILS'}); S3 no harm: {'holds' if s3 else 'FAILS'}", flush=True)
    print(f"CLAIM: {'SUPPORTED' if ok else 'NOT SUPPORTED'}", flush=True)
    return {"S1": s1, "S2": s2, "S3": s3, "supported": ok}


# ---- part 10 (11.48 diagnostic, no rule): what the gate did where the Gate test could not explain it -----------------
D48 = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d262_gate_own_beat")


def diag48_job(args):
    """Re-lives one FEMSGR2 organism of the 11.48 test. The gate and these wrappers draw no random numbers, so it is the
    test's own organism (checked against its job file). Every gate check records: the phase; the presented cue (P's best
    world pattern); what L holds (its best world pattern, and how close it is to an action code); the routed register,
    the cue its key holds and its stored answer; the own and re-entry matches; the register whose key best matches the
    cancelled residual. Every beat that ran also records where the state went (the register engaged after it) and the
    answer before and after it. Before each chain test, a table of the registers: the cue each key holds, its age, its
    stored answer and the world pattern its answer couplings write on L."""
    import physical_filing as PF
    from w1.organism_w1 import decode
    from world1 import make_factor_world
    bond_answer = PF.bond_answer
    kind, seed = args
    cur = {"phase": "birth", "world": None, "n": {}, "pending": None}
    rows, tables = [], {}
    o_own, o_beat = PF._SelfMoving._output_own_familiar, PF._SelfMoving._relay_beat
    full = np.ones(16, dtype=bool)

    def world():
        if cur["world"] is not None:
            return cur["world"]
        return {"life": lambda: T.make_bandit_world(seed), "G1": lambda: make_factor_world(seed, "G1"),
                "chain": lambda: T.make_chain_world(seed)}[kind]()

    def agree(a, B):
        return np.abs(np.mean(np.exp(1j * (a[None, :] - B)), axis=1))

    def reg_cue(sc, m, pats):
        ms = [sc.key_match(c, full, sc._registers()[m]) for c in pats]
        return [int(np.argmax(ms)), round(float(max(ms)), 3)]

    def engaged(sc, rec):
        amp = np.abs(rec[..., 32:]).reshape(-1, sc.n_registers, (sc.organism.N - 32) // sc.n_registers)[-50:].mean(axis=(0, 2))
        top = np.argsort(amp)[::-1]
        return [int(top[0]), round(float(amp[top[0]]), 3), int(top[1]), round(float(amp[top[1]]), 3)]

    def patched_own(self, learn, win):
        fired = o_own(self, learn, win)
        _, _, own, reent = self._beat_log[-1]
        w, org, regs, pats = self.sub.w[0], self.organism, self._registers(), world().cue_codes
        p, P = np.angle(w[16:32]), np.angle(w[0:16])
        d = np.exp(1j * p)
        Q = np.linalg.qr(np.exp(1j * np.asarray(self.codes)).T)[0]
        r = d - (d @ np.conj(Q)) @ Q.T
        best, m_re = 0.0, -1
        for m in range(self.n_registers):
            if self.carved[m] and self.n_acc[m] >= self.n_mature:
                K = org.C[np.ix_(regs[m], np.arange(16))]
                v = float(np.mean(np.abs(K @ r) / (np.linalg.norm(K, axis=1) * 4.0 + 1e-12)))
                if v > best:
                    best, m_re = v, m
        row = {"phase": cur["phase"], "learn": bool(learn), "fired": bool(fired), "own": own, "reentry": reent,
               "true_cue": getattr(self, "_true_cue", None) if learn else None,
               "P_cue": int(np.argmax(agree(P, pats))), "P_agree": round(float(agree(P, pats).max()), 3),
               "L_pat": int(np.argmax(agree(p, pats))), "L_pat_agree": round(float(agree(p, pats).max()), 3),
               "L_code": round(float(agree(p, self.codes).max()), 3), "win": int(win),
               "win_cue": reg_cue(self, win, pats) if self.carved[win] else None, "win_n": int(self.n_acc[win]),
               "win_answer": bond_answer(org.C, regs[win], self.codes),
               "m_re": m_re, "m_re_cue": reg_cue(self, m_re, pats) if m_re >= 0 else None,
               "m_re_answer": bond_answer(org.C, regs[m_re], self.codes) if m_re >= 0 else None,
               "pre_engaged": engaged(self, self._search_out[1]),
               "pre_action": int(decode(w[None, 16:32], self.codes)[0])}
        rows.append(row)
        cur["pending"] = row if fired else None
        return fired

    def patched_beat(self, rng, cue=None, mask=None):
        out = o_beat(self, rng, cue, mask)
        row, cur["pending"] = cur["pending"], None
        if row is not None:
            w, pats = self.sub.w[0], world().cue_codes
            p = np.angle(w[16:32])
            row.update({"post_engaged": engaged(self, self._search_out[1]),
                        "post_action": int(decode(w[None, 16:32], self.codes)[0]),
                        "post_L_code": round(float(agree(p, self.codes).max()), 3),
                        "post_L_pat": int(np.argmax(agree(p, pats))), "post_L_pat_agree": round(float(agree(p, pats).max()), 3)})
        return out

    PF._SelfMoving._output_own_familiar = patched_own
    PF._SelfMoving._relay_beat = patched_beat

    def table(sc, wd):
        out = []
        for m in range(sc.n_registers):
            if not sc.carved[m]:
                continue
            units = sc._registers()[m]
            rowsL = sc.organism.C[np.ix_(np.arange(16, 32), units)].T
            ans = np.angle(rowsL[int(np.argmax(np.linalg.norm(rowsL, axis=1)))])
            out.append({"m": m, "key_cue": reg_cue(sc, m, wd.cue_codes), "n_acc": int(sc.n_acc[m]),
                        "answer": bond_answer(sc.organism.C, units, sc.codes),
                        "answer_pat": [int(np.argmax(agree(ans, wd.cue_codes))), round(float(agree(ans, wd.cue_codes).max()), 3)],
                        "answer_code": round(float(agree(ans, sc.codes).max()), 3),
                        "answer_strength": round(float(np.linalg.norm(rowsL)), 3)})
        return out

    def tag(fn, name):
        def inner(*a, **k):
            if name == "teach" and cur["phase"].startswith("train"):
                return fn(*a, **k)
            wd = next(x for x in list(a) + list(k.values()) if hasattr(x, "cue_codes"))
            which = next((x for x in a if isinstance(x, str) and x not in ("bandit", "supervised")), "")
            cur["n"][name] = cur["n"].get(name, 0) + 1
            prev = (cur["phase"], cur["world"])
            cur["phase"], cur["world"] = f"{name}{cur['n'][name]}{':' + which if which else ''}", wd
            if name == "chain_eval":
                tables[cur["phase"]] = table(a[0], wd)
            try:
                return fn(*a, **k)
            finally:
                cur["phase"], cur["world"] = prev
        return inner

    GL.train = tag(GL.train, "train")
    T.observe = tag(T.observe, "observe")
    T.evaluate = tag(T.evaluate, "eval")
    T.evaluate_chain = tag(T.evaluate_chain, "chain_eval")
    GL.teach_one = tag(GL.teach_one, "teach")
    GL.r1_decode = tag(GL.r1_decode, "r1")
    T.CFG["eval_reps"] = 24
    v = "lv-resC-cal-L4-MV583-FEMSGR2"
    res = {"life": lambda: GL.part_life(seed, v, "bandit", 96), "chain": lambda: GL.part_chain(seed, v, "bandit", 96),
           "G1": lambda: GL.part_factor(seed, v, "bandit", 96, "G1")}[kind]()
    ref = json.load(open(os.path.join(D48, "R", f"bandit_{kind}_{seed}.json")))
    same = all(json.loads(json.dumps(res[k])) == ref[k] for k in res if k in ref and k != "seconds")
    return kind, seed, same, rows, tables


def part10(workers):
    jobs = [("life", 223), ("chain", 221), ("chain", 191), ("chain", 189), ("G1", 195), ("G1", 196)]
    out = {}
    with mp.get_context("spawn").Pool(min(workers, len(jobs)), maxtasksperchild=1) as pool:
        for kind, seed, same, rows, tables in pool.imap_unordered(diag48_job, jobs):
            out[f"{kind}_{seed}"] = {"same": same, "rows": rows, "tables": tables}
            ph = {}
            for r in rows:
                d = ph.setdefault(r["phase"], [0, 0])
                d[0] += 1
                d[1] += int(r["fired"])
            print(f"== {kind} {seed}: re-lived {'identically' if same else 'DIFFERENTLY'} to the 11.48 job; fires by phase "
                  f"{ {k: f'{v[1]}/{v[0]}' for k, v in ph.items() if v[1]} }", flush=True)
    json.dump(out, open(os.path.join(D48, "diag48.json"), "w"))
    print(f"wrote {os.path.join(D48, 'diag48.json')}", flush=True)
    return {k: {"same": v["same"]} for k, v in out.items()}


# ---- part 11 (DESIGN 11.49): the routed beat, lived; scores d263_routed_beat/run.sh's jobs by the declared rule ------
def part11():
    """11.49's rule on held-out 233-240: FEMSGR3 (R3/) qualifies against FEMSG (G/) iff (a) R6 (gate_life's scoring) holds
    on >= 6/8 seeds; (b) the seed-mean change of A after A, A after restart, B after B, A after B and G1's held-out read
    is each >= -0.03; (c) R5 passes on at least as many seeds as FEMSG's and training success on A and B changes by
    >= -0.03. FEMSGR2 (R2/) and FEMSGR3F (R3F/) chain scores are reported beside the rule and decide nothing."""
    d = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d263_routed_beat")
    seeds = list(range(233, 241))
    A = {a: GL.load_results(os.path.join(d, a), "bandit") for a in ("R3", "G", "R2", "R3F")}
    rnd = lambda xs: [round(x, 2) for x in xs]
    for a, name in (("G", "FEMSG   "), ("R2", "FEMSGR2 "), ("R3F", "FEMSGR3F"), ("R3", "FEMSGR3 ")):
        ch = [A[a][("chain", s)] for s in seeds]
        r6 = sum(GL.seed_rungs(A[a], s).get("R6", False) for s in seeds)
        print(f"{name} chain direct {rnd([c['chain'] for c in ch])} A-only {rnd([c['a_only'] for c in ch])} B-only "
              f"{rnd([c['b_only'] for c in ch])} hop {rnd([c['chain_hop'] for c in ch])}; R6 {r6}/8", flush=True)
    R, G = A["R3"], A["G"]
    n6 = sum(GL.seed_rungs(R, s).get("R6", False) for s in seeds)
    a_ok = n6 >= 6
    reads = [("life", k) for k in ("A_after_A", "A_after_restart", "B_after_B", "A_after_B")] + [("G1", "native_test")]
    dd = {f"{p}:{k}": float(np.mean([R[(p, s)][k] - G[(p, s)][k] for s in seeds])) for p, k in reads}
    b_ok = all(v >= -0.03 for v in dd.values())
    r5R = sum(GL.seed_rungs(R, s).get("R5", False) for s in seeds)
    r5G = sum(GL.seed_rungs(G, s).get("R5", False) for s in seeds)
    tr = {k: float(np.mean([R[("life", s)][k] - G[("life", s)][k] for s in seeds])) for k in ("train_success_A", "train_success_B")}
    c_ok = r5R >= r5G and all(v >= -0.03 for v in tr.values())
    print(f"(a) R6: {n6}/8 -> {'holds' if a_ok else 'FAILS'}", flush=True)
    print("(b) " + ", ".join(f"{k} {v:+.3f}" for k, v in dd.items()) + f" -> {'holds' if b_ok else 'FAILS'}", flush=True)
    print(f"(c) R5 {r5R}/8 vs {r5G}/8; training " + ", ".join(f"{k} {v:+.3f}" for k, v in tr.items())
          + f" -> {'holds' if c_ok else 'FAILS'}", flush=True)
    ok = a_ok and b_ok and c_ok
    print(f"RULE: {'FEMSGR3 QUALIFIES: a preregistered Gate test on 241-256 follows' if ok else 'FEMSGR3 does not qualify: the routed beat fails as designed'}",
          flush=True)
    fire = lambda b, k: (b[k]["fired"], b[k]["checks"])
    for s in seeds:
        Ls, C = R[("life", s)], R[("chain", s)]
        same = [k for k in ("A_after_A", "B_after_B", "A_after_B") if Ls[k] != G[("life", s)][k]]
        g1 = (round(G[("G1", s)]["native_test"], 3), round(R[("G1", s)]["native_test"], 3))
        print(f"  seed {s}: life fires learning {fire(Ls['beats_life'], 'learn')} eval {fire(Ls['beats_life'], 'eval')}; life reads "
              f"{'identical' if not same else 'differ: ' + str(same)}; G1 held-out {g1}; CHAIN x fired {fire(C['chain_beats_x'], 'eval')} "
              f"(own {C['chain_beats_x']['eval']['match_q10_50_90']}, re-entry {C['chain_beats_x']['eval'].get('reentry_q10_50_90')}); "
              f"A-only {fire(C['a_only_beats_x'], 'eval')}; training fires CHAIN/A-only/B-only "
              f"{C['chain_beats_train']['learn']['fired']}/{C['a_only_beats_train']['learn']['fired']}/{C['b_only_beats_train']['learn']['fired']}",
              flush=True)
    return {"r6": n6, "reads": dd, "r5": [r5R, r5G], "train": tr, "qualifies": ok}


# ---- part 12 (DESIGN 11.50, preregistered): the Gate test of the routed beat; the mechanism claim S1-S3 ---------------
def part12():
    """11.50's mechanism claim, pooled over fresh seeds 241-256: FEMSGR3 (d264/R3) against FEMSG (d264/G). SUPPORTED iff
    (S1) chain direct exceeds FEMSG's by >= 0.15 on >= 12/16 seeds; (S2) R6's per-seed criterion holds on >= 12/16;
    (S3) NO LOSS in each half (241-248, 249-256): no rung (R1-R5, A12, G1, G2) passes on fewer seeds than FEMSG, and the
    seed-mean change of each life read and of the G1 and G2 held-out reads is >= -0.03."""
    d264 = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d264_gate_routed_beat")
    Rr = GL.load_results(os.path.join(d264, "R3"), "bandit")
    Rg = GL.load_results(os.path.join(d264, "G"), "bandit")
    halves = {"241-248": list(range(241, 249)), "249-256": list(range(249, 257))}
    reads = [("life", k) for k in ("A_after_A", "A_after_restart", "B_after_B", "A_after_B")] + \
            [("G1", "native_test"), ("G2", "native_test")]
    s1 = s2 = 0
    s3 = True
    for name, seeds in halves.items():
        print(f"== {name}", flush=True)
        for s in seeds:
            cr, cg = Rr[("chain", s)], Rg[("chain", s)]
            up, ok6 = cr["chain"] - cg["chain"] >= 0.15, GL.seed_rungs(Rr, s).get("R6", False)
            s1 += up
            s2 += ok6
            print(f"  {s}: chain direct {cg['chain']:.2f} -> {cr['chain']:.2f} (A-only {cr['a_only']:.2f}, B-only "
                  f"{cr['b_only']:.2f}, FEMSG hop {cg['chain_hop']:.2f}); +0.15: {'yes' if up else 'no'}; R6: "
                  f"{'yes' if ok6 else 'no'}", flush=True)
        for rung in ("R1", "R2", "R3", "R4", "R5", "A12", "G1", "G2", "R6", "R6_life"):
            nr = sum(GL.seed_rungs(Rr, s).get(rung, False) for s in seeds)
            ng = sum(GL.seed_rungs(Rg, s).get(rung, False) for s in seeds)
            loss = nr < ng and rung not in ("R6", "R6_life")
            s3 = s3 and not loss
            print(f"  {rung}: FEMSGR3 {nr}/8, FEMSG {ng}/8{'  <- LOSS' if loss else ''}", flush=True)
        for part, k in reads:
            dlt = float(np.mean([Rr[(part, s)][k] - Rg[(part, s)][k] for s in seeds]))
            s3 = s3 and dlt >= -0.03
            print(f"  {part} {k}: seed-mean change {dlt:+.3f}{'  <- below -0.03' if dlt < -0.03 else ''}", flush=True)
    ok = s1 >= 12 and s2 >= 12 and s3
    print(f"S1 chain direct up by >= 0.15: {s1}/16 ({'holds' if s1 >= 12 else 'FAILS'}); S2 R6 per seed: {s2}/16 "
          f"({'holds' if s2 >= 12 else 'FAILS'}); S3 no loss: {'holds' if s3 else 'FAILS'}", flush=True)
    print(f"CLAIM: {'SUPPORTED' if ok else 'NOT SUPPORTED'}", flush=True)
    return {"S1": s1, "S2": s2, "S3": s3, "supported": ok}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", default="1")
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    out = {"1": part1, "2": lambda: part2(a.workers), "3": lambda: part3(a.workers),
           "4": lambda: part4(a.workers), "5": lambda: part5(a.workers), "6": part6,
           "7": lambda: part7(a.workers),
           "8": lambda: part6(os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d261_own_beat"),
                              range(225, 233)),
           "9": part9, "10": lambda: part10(a.workers), "11": part11, "12": part12}[a.part]()
    json.dump(out, open(os.path.join(OUT, f"derive_selfmoving_part{a.part}.json"), "w"), indent=1,
              default=lambda o: {str(k): v for k, v in o.items()} if isinstance(o, dict) else str(o))


if __name__ == "__main__":
    main()
