#!/usr/bin/env python3
"""THE RACE for a revised cue: its old home against a copy (DESIGN 11.35). A derivation (part 1) and a measurement on
replayed runs (part 2), with part 2's expectations declared in DESIGN 11.35 before its numbers; no learning outcome.

d250 and d251 traced the revision misses to a race: a copy made by refiling wins the revised cue's practice trials, and
the old home wins every test presentation (24/24). The canon has the pieces but not the race (CompetitiveLatch.lean
names it a receipt: "the register with the largest current switches on first"):
- CompetitiveLatch.quiet_persists_under_more_load: inhibition between modules can only prevent a switch.
- 11.20: under CRM keys every register is driven far above the W1 unit's switch-on force, and the competition is a soft
  winner-take-all (a loser sits at |h| / kappa, kappa = |mu_h| + 2 lam A_w).
- 11.21 (d239): the previous presentation's state survives into the next read. The living gap is 100 steps (1 tu).

PART 1 (derived; canon parameters and canon-level currents, no run data). The mean-field amplitude equations of the
competition: register r's two units at amplitude x_r, driven in phase by their key current h_r (the clamp holds P, and
L <-> H is off in encoding mode), each loaded by every other register's module power 2 x^2 (organism_w1.fast_drift):
    dx_r/dt = (mu_h + g x_r^2 - s x_r^4 - 2 lam sum_{r' != r} 2 x_{r'}^2) x_r + h_r,   mu_h -0.2, g = s = 1, lam 4.
A unit's current is its key match times |K| |w_P| sqrt(11) (FamiliarityGate: familiarity is the current; CRM row norm
1.2; 11 unmasked sites at |w_P| ~ 2, 11.20). Old home: the own-cue median match at 16 presentations (0.700); copy: at 4
(0.647); 14 rivals at the other-cue median (0.21). The living protocol: the previous episode's driven state, a 100-step
gap without drive, then 800 steps of competition; the winner has the larger mean amplitude over the last 200. Starts:
the copy engaged (it won the previous episode), the old home engaged, and fresh (every hidden unit at init_state's mean
amplitude 0.627). Reported: the crossing drive ratio r = h_old / h_copy for each start, by bisection.

PART 2 (measured; replays of the suite on its own streams, as probe_d250_revise.py). Before each of the revised cue's 10
practice episodes and before its first test presentation the scaffold is copied, and on the copies:
- the first competition of the actual search is rerun: the same state and noise reproduce the routed winner;
- the incumbent: the register with the largest module power after the gap;
- every carved register's current, from the competition's own P states;
- starts: AS IS, FRESH (hidden units replaced by an init_state draw; P and L kept) and SWAP (the hidden states of the
  old home and its rival exchanged), 3 paired noise draws each;
- on practice snapshots whose as-is race the old home loses, and at the test snapshot, a scan of key strength (the
  register's P <-> H rows scaled by f; the key match, hence every controller decision, is unchanged) from the as-is
  and the fresh start, 3 paired draws per factor. f* = the least factor at which the scaled register wins 2 of 3.
  Practice scans the old home (f*); the test scans the rival (g*).
The rival is the register other than the old home that won most practice races (else the strongest other carved
register for the cue).
usage: derive_race.py [--part 1|2|both] [--seeds 173,174,179] [--variants V1,V2] [--workers 6]
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import copy  # noqa: E402
import json  # noqa: E402
import multiprocessing as mp  # noqa: E402
from collections import Counter  # noqa: E402

import numpy as np  # noqa: E402

import test_minimal_scaffold as T  # noqa: E402
from probe_d240_retain import eval_routes  # noqa: E402
from w1.organism_w1 import init_state  # noqa: E402

OUT = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d252_race")
MU, G, S, LAM, DT = -0.2, 1.0, 1.0, 4.0, 0.01
GAP, WINDOW, RECORD = 100, 800, 200
FACTORS = (0.5, 0.67, 0.8, 0.9, 1.0, 1.1, 1.25, 1.5, 2.0, 3.0)
DRAWS = 3


# ---- part 1: the mean-field race ------------------------------------------------------------------------------------
def mf_run(x, h, steps, record=0):
    rec = []
    for t in range(steps):
        P = 2.0 * x * x
        x = np.maximum(x + DT * ((MU + G * x * x - S * x ** 4 - 2.0 * LAM * (P.sum() - P)) * x + h), 0.0)
        if record and t >= steps - record:
            rec.append(x.copy())
    return x, (np.mean(rec, axis=0) if rec else None)


def mf_race(r, start, m_old=0.700, m_copy=0.647, m_rival=0.21, wp=2.0, nb=14):
    """Winner of the living protocol at h_old = r * h_copy: 'old' or 'copy'."""
    cur = lambda m: m * 1.2 * wp * np.sqrt(11.0)
    hc, hb = cur(m_copy), cur(m_rival)
    h = np.array([r * hc, hc] + [hb] * nb)
    if start == "fresh":
        x = np.full(2 + nb, 0.627)
    else:
        x = np.full(2 + nb, 0.2)
        x[0 if start == "old" else 1] = 0.851
        x, _ = mf_run(x, h, WINDOW)                      # the previous episode: the engaged register keeps its cue
    x, _ = mf_run(x, np.zeros_like(h), GAP)             # the free gap
    _, mean = mf_run(x, h, WINDOW, RECORD)
    return "old" if mean[0] > mean[1] else "copy"


def crossing(start, **kw):
    lo, hi = 0.25, 8.0
    if mf_race(lo, start, **kw) == mf_race(hi, start, **kw):
        return None
    for _ in range(30):
        mid = (lo * hi) ** 0.5
        if mf_race(mid, start, **kw) == "old":
            hi = mid
        else:
            lo = mid
    return round(hi, 3)


def part1():
    out = {}
    for wp in (1.5, 2.0, 2.5):
        row = {st: crossing(st, wp=wp) for st in ("copy", "old", "fresh")}
        out[str(wp)] = row
        print(f"part 1, |w_P| {wp}: the old home wins above r = h_old/h_copy of {row['copy']} from an engaged copy, "
              f"{row['old']} from an engaged old home, {row['fresh']} from fresh")
    out["canon_ratio"] = round(0.700 / 0.647, 3)
    print(f"part 1: the canon's old-home/copy current ratio (median own-cue matches at 16 and 4 presentations): "
          f"{out['canon_ratio']}")
    return out


# ---- part 2: measured on replayed runs ------------------------------------------------------------------------------
class _Stop(Exception):
    pass


def first_race(snap, cue, mask, learn, rng, noise=None, modify=None):
    """Rerun the first competition of a search on a copy of the snapshot. Returns (winner, per-register mean amplitude,
    per-register current)."""
    s = copy.deepcopy(snap)
    if noise is not None:
        s.organism.rng = np.random.default_rng(noise)
        rng = None if learn else np.random.default_rng(noise)
    if modify is not None:
        modify(s)
    box = []
    orig = s._compete

    def wrapped(c, m, mu, r, first=False):
        box.append(orig(c, m, mu, r, first))
        raise _Stop

    s._compete = wrapped
    try:
        s.find_or_assign_register(cue, mask, learn, rng)
    except _Stop:
        pass
    _, rec = box[0]
    regs, C = s._registers(), s.organism.C
    amp = np.abs(rec[:, 0, :])
    reg_amp = np.array([amp[:, u].mean() for u in regs])
    wP = rec[:, 0, 0:16]
    cur = np.array([float(np.mean(np.abs(wP @ C[np.ix_(u, np.arange(16))].T))) for u in regs])
    return int(s._winner(rec)), reg_amp, cur


def incumbent(snap, learn, rng):
    s = copy.deepcopy(snap)
    s.sub.run(s.gap, rng=None if learn else copy.deepcopy(rng))
    power = np.array([float(np.sum(np.abs(s.sub.w[0, u]) ** 2)) for u in s._registers()])
    order = np.argsort(-power)
    return int(order[0]), [round(float(power[order[0]]), 3), round(float(power[order[1]]), 3)]


def fresh(seed):
    def mod(s):
        s.sub.w[:, 32:] = init_state(np.random.default_rng(seed), 1, s.organism.N)[:, 32:]
    return mod


def swap(a, b):
    def mod(s):
        ua, ub = s._registers()[a], s._registers()[b]
        w = s.sub.w.copy()
        w[:, ua], w[:, ub] = s.sub.w[:, ub], s.sub.w[:, ua]
        s.sub.w = w
    return mod


def scale(m, f, then=None):
    def mod(s):
        if then is not None:
            then(s)
        u, P = s._registers()[m], np.arange(16)
        C = s.organism.C.copy()
        C[np.ix_(u, P)] *= f
        C[np.ix_(P, u)] *= f
        s.organism.C = C
    return mod


def wins(snap, cue, mask, learn, rng, target, noises, modify_for):
    return sum(first_race(snap, cue, mask, learn, rng, noise=n, modify=modify_for(n))[0] == target for n in noises)


def scan(snap, cue, mask, learn, rng, target, noises, start):
    """Least factor on target's keys at which it wins >= 2 of the draws, from the as-is or the fresh start."""
    res = {}
    for f in FACTORS:
        k = wins(snap, cue, mask, learn, rng, target, noises,
                 lambda n, f=f: scale(target, f, fresh(n) if start == "fresh" else None))
        res[str(f)] = k
    star = next((f for f in FACTORS if res[str(f)] * 3 >= 2 * len(noises)), None)
    return star, res


def fresh_hp(seed):
    """FRESH plus the sensory units: P (clamped and masked sites alike) also replaced by the init_state draw."""
    def mod(s):
        w0 = init_state(np.random.default_rng(seed), 1, s.organism.N)
        s.sub.w[:, 32:] = w0[:, 32:]
        s.sub.w[:, 0:16] = w0[:, 0:16]
    return mod


def posthoc_job(args):
    """LOGGED AFTER 11.35's score (no expectation): on the practice races the old home lost, does the copy's residual
    edge from a FRESH start (hidden units reset) survive resetting the sensory units too?"""
    seed, variant = args
    snaps, actual, _, old, _, _, _ = replay(seed, variant)
    rows = []
    for i, (snap, cue, mask) in enumerate(snaps):
        if actual[i]["race_winner"] == old:
            continue
        noises = [[seed, i, j] for j in range(DRAWS)]
        res = {}
        for f in FACTORS:
            res[str(f)] = wins(snap, cue, mask, True, None, old, noises,
                               lambda n, f=f: scale(old, f, fresh_hp(n)))
        star = next((f for f in FACTORS if res[str(f)] * 3 >= 2 * len(noises)), None)
        regs = snap._registers()
        rows.append({"episode": i + 1, "rival": actual[i]["race_winner"],
                     "km_old": round(snap.key_match(cue, mask, regs[old]), 3),
                     "km_rival": round(snap.key_match(cue, mask, regs[actual[i]["race_winner"]]), 3),
                     "f_star_fresh_hp": star, "scan_fresh_hp": res})
    return {"seed": seed, "variant": variant, "old": old, "rows": rows}


def replay(seed, variant):
    """The suite up to the revised cue's first test presentation, with a snapshot before each practice episode and
    before that presentation."""
    world = T.make_bandit_world(seed)
    sc = T.make(seed, variant, world)
    rng = np.random.default_rng([seed, 7])
    T.evaluate(sc, world, "A", 0)
    T.train(sc, world, world.cues("A"), T.CFG["per_cue"], rng)
    rows_A = eval_routes(sc, world, "A", 0)
    home = {c: Counter(r for cc, r, _ in rows_A if cc == c).most_common(1)[0][0] for c in {cc for cc, _, _ in rows_A}}
    T.evaluate(sc, world, "B", 1)
    T.train(sc, world, world.cues("B"), T.CFG["per_cue"], rng)
    T.evaluate(sc, world, "B", 1)
    T.evaluate(sc, world, "A", 0)
    crng = np.random.default_rng([seed, 9])
    c_star = int(crng.choice(world.cues("A")))
    new_a = int((world.rule[c_star] + 1 + crng.integers(3)) % 4)
    w2 = world.revise(c_star, new_a)
    old = int(home[c_star])
    snaps, actual = [], []
    for _ in range(T.REVISE_EPISODES):
        noisy, mask = w2.present(c_star, rng, 1)
        snaps.append((copy.deepcopy(sc), noisy[0].copy(), mask[0].copy()))
        firsts, orig = [], sc._compete

        def wrapped(c, m, mu, r, first=False, _o=orig, _f=firsts):
            out = _o(c, m, mu, r, first)
            _f.append(int(sc._winner(out[1])))
            return out

        sc._compete = wrapped
        _, reward, rep = T.episode(sc, noisy[0], mask[0], lambda a: (float(a == new_a), sc.codes[new_a]))
        del sc._compete
        actual.append({"race_winner": firsts[0] if firsts else None, "competitions": len(firsts),
                       "success": bool(reward > 0.5), "register": int(rep["register"])})
    # the test: eval_routes(sc, w2, "A", 0) up to the revised cue's first presentation
    reps = T.CFG["eval_reps"]
    erng, dyn = np.random.default_rng([T.EVAL_SEED, 0]), np.random.default_rng([T.EVAL_SEED, 2, 0])
    test = None
    for c in w2.cues("A"):
        noisy, mask = w2.present(c, erng, reps)
        if int(c) == c_star:
            test = (copy.deepcopy(sc), copy.deepcopy(dyn), noisy[0].copy(), mask[0].copy())
            break
        for k in range(reps):
            sc.present(noisy[k], mask[k], learn=False, rng=dyn)
    won = Counter(a["race_winner"] for a in actual if a["race_winner"] is not None and a["race_winner"] != old)
    carved = [m for m in range(sc.n_registers) if sc.carved[m]]
    return snaps, actual, test, old, won, carved, c_star


def job(args):
    seed, variant, per_cue, eval_reps = args
    T.CFG["per_cue"], T.CFG["eval_reps"] = per_cue, eval_reps          # spawned workers start from the defaults
    snaps, actual, test, old, won, carved, c_star = replay(seed, variant)
    rows = []
    for i, (snap, cue, mask) in enumerate(snaps):
        noises = [[seed, i, j] for j in range(DRAWS)]
        w0, amp0, cur0 = first_race(snap, cue, mask, True, None)
        rival = won.most_common(1)[0][0] if won else max((m for m in carved if m != old), key=lambda m: cur0[m])
        inc, power = incumbent(snap, True, None)
        regs = snap._registers()
        row = {"episode": i + 1, "actual": actual[i], "rerun_winner": w0,
               "reproduces": w0 == actual[i]["race_winner"], "incumbent": inc, "incumbent_power": power,
               "old": old, "rival": int(rival), "km_old": round(snap.key_match(cue, mask, regs[old]), 3),
               "km_rival": round(snap.key_match(cue, mask, regs[rival]), 3), "current_old": round(float(cur0[old]), 3),
               "current_rival": round(float(cur0[rival]), 3), "amp_old": round(float(amp0[old]), 3),
               "amp_rival": round(float(amp0[rival]), 3),
               "old_wins": {"as_is": wins(snap, cue, mask, True, None, old, noises, lambda n: None),
                            "fresh": wins(snap, cue, mask, True, None, old, noises, lambda n: fresh(n)),
                            "swap": wins(snap, cue, mask, True, None, old, noises, lambda n: swap(old, rival))}}
        if w0 != old:
            row["f_star_as_is"], row["scan_as_is"] = scan(snap, cue, mask, True, None, old, noises, "as_is")
            row["f_star_fresh"], row["scan_fresh"] = scan(snap, cue, mask, True, None, old, noises, "fresh")
        rows.append(row)
    tsnap, tdyn, tcue, tmask = test
    noises = [[seed, 99, j] for j in range(DRAWS)]
    rival = won.most_common(1)[0][0] if won else None
    w0, amp0, cur0 = first_race(tsnap, tcue, tmask, False, copy.deepcopy(tdyn))
    if rival is None:
        rival = max((m for m in carved if m != old), key=lambda m: cur0[m])
    inc, power = incumbent(tsnap, False, tdyn)
    tregs = tsnap._registers()
    trow = {"rerun_winner": w0, "incumbent": inc, "incumbent_power": power, "old": old, "rival": int(rival),
            "km_old": round(tsnap.key_match(tcue, tmask, tregs[old]), 3),
            "km_rival": round(tsnap.key_match(tcue, tmask, tregs[rival]), 3),
            "current_old": round(float(cur0[old]), 3), "current_rival": round(float(cur0[rival]), 3),
            "rival_wins": {"as_is": wins(tsnap, tcue, tmask, False, tdyn, rival, noises, lambda n: None),
                           "fresh": wins(tsnap, tcue, tmask, False, tdyn, rival, noises, lambda n: fresh(n))}}
    trow["g_star_as_is"], trow["scan_as_is"] = scan(tsnap, tcue, tmask, False, tdyn, rival, noises, "as_is")
    trow["g_star_fresh"], trow["scan_fresh"] = scan(tsnap, tcue, tmask, False, tdyn, rival, noises, "fresh")
    return {"seed": seed, "variant": variant, "cue": c_star, "old": old, "practice": rows, "test": trow}


def part2(seeds, variants, workers):
    jobs = [(s, v, T.CFG["per_cue"], T.CFG["eval_reps"]) for v in variants for s in seeds]
    with mp.get_context("spawn").Pool(min(workers, 8, len(jobs))) as pool:
        res = sorted(pool.imap_unordered(job, jobs), key=lambda r: (r["variant"], r["seed"]))
    for r in res:
        print(f"\n{r['variant']} seed {r['seed']}: cue {r['cue']}, old home {r['old']}")
        for p in r["practice"]:
            a = p["actual"]
            extra = (f"; f* as-is {p.get('f_star_as_is')} fresh {p.get('f_star_fresh')}" if "f_star_as_is" in p else "")
            print(f"  ep {p['episode']:2d}: race {a['race_winner']} (rerun {p['rerun_winner']}, "
                  f"{'ok' if p['reproduces'] else 'DIFFERS'}), incumbent {p['incumbent']} {p['incumbent_power']}, "
                  f"key match old {p['km_old']} rival {p['rival']} {p['km_rival']}, current old {p['current_old']} "
                  f"rival {p['current_rival']}; old wins as-is/fresh/swap "
                  f"{p['old_wins']['as_is']}/{p['old_wins']['fresh']}/{p['old_wins']['swap']} of {DRAWS}{extra}")
        t = r["test"]
        print(f"  test: race {t['rerun_winner']}, incumbent {t['incumbent']} {t['incumbent_power']}, key match old "
              f"{t['km_old']} rival {t['rival']} {t['km_rival']}, current old {t['current_old']} rival "
              f"{t['current_rival']}; rival wins as-is/fresh "
              f"{t['rival_wins']['as_is']}/{t['rival_wins']['fresh']} of {DRAWS}; g* as-is {t['g_star_as_is']} "
              f"fresh {t['g_star_fresh']}")
    return res


DECLARED = {("lv-resC-cal-L4-MV583-FEMSG4", 173), ("lv-resC-cal-L4-MV583-FEMSG4", 174),
            ("lv-resC-cal-L4-MV583-FEMSG4", 179), ("lv-resC-cal-L4-MV583-FEMSG", 177),
            ("lv-resC-cal-L4-MV583-FEMSG", 178), ("lv-resC-cal-L4-MV583-FEMSG", 179)}


def score(path):
    """X1-X5 of DESIGN 11.35 on the declared runs; any other run in the file is listed, not scored."""
    res = json.load(open(path))["part2"]
    runs = [r for r in res if (r["variant"], r["seed"]) in DECLARED]
    extra = [(r["variant"].split("-")[-1], r["seed"]) for r in res if (r["variant"], r["seed"]) not in DECLARED]
    inf = float("inf")
    fv = lambda x: inf if x is None else x
    lost = [p for r in runs for p in r["practice"] if p["actual"]["race_winner"] != r["old"]]
    ok = [p["reproduces"] for r in runs for p in r["practice"]]
    print(f"declared runs {len(runs)} (not scored: {extra}); practice races {len(ok)}, lost by the old home {len(lost)}")
    print(f"X1 reproduction: {sum(ok)}/{len(ok)} -> {'HOLDS' if all(ok) else 'FAILS'}")
    if lost:
        a = sum(p["incumbent"] == p["actual"]["race_winner"] for p in lost)
        b = sum(p["old_wins"]["swap"] * 3 >= 2 * DRAWS for p in lost)
        c = sum(fv(p["f_star_as_is"]) > fv(p["f_star_fresh"]) for p in lost)
        n = len(lost)
        print(f"X2 incumbency: (a) winner = incumbent {a}/{n}, (b) SWAP gives the old home the race {b}/{n}, "
              f"(c) f* as-is > fresh {c}/{n} -> {'HOLDS' if min(a, b, c) >= 0.8 * n else 'FAILS'}")
        ratios = [fv(p["f_star_as_is"]) / fv(p["f_star_fresh"]) if p["f_star_fresh"] is not None else float("nan")
                  for p in lost]
        med = float(np.nanmedian(ratios)) if any(np.isfinite(x) or x == inf for x in ratios) else float("nan")
        print(f"X3 margin: f* as-is/fresh {[round(x, 2) for x in ratios]}, median {med:.2f} -> "
              f"{'HOLDS' if 1.1 <= med <= 1.7 else 'FAILS'}")
        k = sum(p["km_old"] > p["km_rival"] for p in lost)
        print(f"X4 not the key: old home's key match above the rival's on {k}/{n} "
              f"(old {[p['km_old'] for p in lost]}, rival {[p['km_rival'] for p in lost]}) -> "
              f"{'HOLDS' if 2 * k >= n else 'FAILS'}")
    else:
        print("X2-X4: no practice race was lost by the old home in the declared runs (vacuous)")
    t = [r["test"] for r in runs]
    grid = lambda g: len(FACTORS) if g is None else FACTORS.index(g)
    w = sum(x["rerun_winner"] == x["old"] for x in t)
    i = sum(x["incumbent"] != x["rival"] for x in t)
    k = sum(x["km_old"] > x["km_rival"] for x in t)
    s = sum(abs(grid(x["g_star_as_is"]) - grid(x["g_star_fresh"])) <= 1 for x in t)
    print(f"X5 test: old home wins {w}/{len(t)}, rival not the incumbent {i}/{len(t)}, old key match above the rival's "
          f"{k}/{len(t)}, g* as-is within a grid step of fresh {s}/{len(t)} -> "
          f"{'HOLDS' if w == i == k == len(t) and s >= 4 else 'FAILS'}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--score", action="store_true", help="score X1-X5 from derive_race_part2.json")
    ap.add_argument("--part", default="both")
    ap.add_argument("--seeds", default="173,174,179")
    ap.add_argument("--variants", default="lv-resC-cal-L4-MV583-FEMSG4")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--quick", action="store_true", help="code smoke: per_cue 3, eval reps 3 (no result)")
    ap.add_argument("--posthoc", action="store_true",
                    help="logged after 11.35's score: FRESH-HP (hidden and sensory units reset) on the races lost")
    a = ap.parse_args()
    if a.score:
        return score(os.path.join(OUT, "derive_race_part2.json"))
    if a.posthoc:
        jobs = sorted((s, v) for v, s in DECLARED)
        with mp.get_context("spawn").Pool(min(a.workers, 8, len(jobs))) as pool:
            res = sorted(pool.imap_unordered(posthoc_job, jobs), key=lambda r: (r["variant"], r["seed"]))
        for r in res:
            for p in r["rows"]:
                print(f"{r['variant'].split('-')[-1]} {r['seed']} ep {p['episode']}: key match old {p['km_old']} rival "
                      f"{p['rival']} {p['km_rival']}; f* fresh-HP {p['f_star_fresh_hp']}")
        json.dump(res, open(os.path.join(OUT, "derive_race_posthoc.json"), "w"), indent=1)
        return
    if a.quick:
        T.CFG["per_cue"], T.CFG["eval_reps"] = 3, 3
        a.part = f"{a.part}_quick"
    os.makedirs(OUT, exist_ok=True)
    out = {}
    if a.part.split("_")[0] in ("1", "both"):
        out["part1"] = part1()
    if a.part.split("_")[0] in ("2", "both"):
        out["part2"] = part2([int(s) for s in a.seeds.split(",")], a.variants.split(","), a.workers)
    name = f"derive_race_part{a.part}.json"
    json.dump(out, open(os.path.join(OUT, name), "w"), indent=1)


if __name__ == "__main__":
    main()
