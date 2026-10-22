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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", default="1")
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    out = {"1": part1, "2": lambda: part2(a.workers), "3": lambda: part3(a.workers),
           "4": lambda: part4(a.workers), "5": lambda: part5(a.workers)}[a.part]()
    json.dump(out, open(os.path.join(OUT, f"derive_selfmoving_part{a.part}.json"), "w"), indent=1,
              default=lambda o: {str(k): v for k, v in o.items()} if isinstance(o, dict) else str(o))


if __name__ == "__main__":
    main()
