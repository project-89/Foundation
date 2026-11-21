"""11.343 judge, written BEFORE any run of the test exists. `lines` is run ONCE, after the driver's "11.343 done".
usage: judge_1343.py smoke D | lines D        (D = foundation-runs/d1343)
The helpers law, acc, valid, extra_of and the bound's constants are 11.256's own judge (judge_1256.py), imported
unchanged from this judge's own snapshot (the driver checks that the file is the pacemaker test's byte for byte).
The reference arm is the four stored pacemaker runs of 11.331, RP64_<seed> in foundation-runs/d1331/runs.
smoke   O-C3: S64_t (the arm at 64 back, 2 per combination) completed with its trained organism, its reports and its
        item record; it records depth 64, cycle "exact", pacemaker 64 and one_turn; the turn's counts hold on it.
lines   Controls. Every output of the four RT64 runs exists with exactly the checkpoints 120, 192, 256; each records
        depth 64, 256 per combination, its seed, cycle "exact", pacemaker 64 with its noise, one_turn, noise tag 0.
        Each stored reference run records the same without one_turn. O-C4: the turn's counts hold on every RT64 run
        (turn_counts below; 11.345 adds: races, tuning windows and recalls timed once per item, whole learning runs
        twice per item not ended by a fill, and the trajectory's age in steps = the steps the pacemaker timed + the
        held windows at their as-built lengths). O-C5: on the items before the first further window (a handful) each
        RT64 run went to the same homes as its stored reference. If a control fails no line is read.
        VALID    every RT64 run valid at 256 by the ladder's rule.
        H-BOUND  on every RT64 run the largest answer column is at most 2 at every checkpoint, and the bound acted.
        O-LEARN  the four RT64 runs' mean accuracy at 256 is not below the four stored runs' mean by more than 0.05.
        O-HOLD   on each RT64 run, accuracy at 256 is at least its accuracy at 192 minus 0.03.
        O-CLOCK  on every RT64 run the windows during which the clock stood still are fewer than 2 per 1,000
                 training items.
        Printed, no line: accuracy by checkpoint, run by run, both arms; the difference of the means at 120 and 192;
        the four paired differences at 256 (same seed), their mean, their standard error and the one-sided 95% bound
        (3 degrees of freedom); the stored runs' held windows per 1,000 items; items with a further window; the
        turn's counters; the held windows by stretch of the life and the held time as a share of all steps (11.345);
        slots in use and nulls; wall time."""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
STUDIES = os.path.dirname(HERE)
os.environ["D1256_STUDIES"] = STUDIES
sys.path.insert(0, os.path.join(STUDIES, "d1256_pacemaker_test"))
import judge_1256 as j56  # noqa: E402

W = "/Users/parzival/workspace/foundation-runs"
REF = f"{W}/d1331/runs"
SEEDS = (2301, 2302, 2303, 2304)
RT, RP = [f"RT64_{s}" for s in SEEDS], [f"RP64_{s}" for s in SEEDS]
DEPTH, PER, CKS, UNITS, BEFORE = 64, 256, [120, 192, 256], 64, 192
TOL, HOLD, CLOCK, T95 = 0.05, 0.03, 2.0, 2.3534        # T95: Student's t, one-sided 95%, 3 degrees of freedom


def turn_counts(path, items, out):
    """The turn's counts on one RT run (NAME.turn.json; `items` the number of items its record holds, or None):
    appends its lines to `out`, returns True if every one holds."""
    name = os.path.basename(path)[:-len(".turn.json")]
    j = json.load(open(path))
    rep, st, tn, trials = j["report"], j["stats"], j["turn"], j["trials"]
    if rep is None:
        out.append(f"   {name}: no pacemaker report: FAIL")
        return False
    ln = lambda k: int(rep["lengths"].get(k, {}).get("n", 0))          # noqa: E731
    hd = lambda k: int(rep["held"].get(k, 0))                          # noqa: E731
    timed = sum(ln(f"{w}, extra") for w in ("gap", "race", "tune", "learn"))
    gaps, races = ln("gap, extra") + hd("gap, extra"), ln("race, extra") + hd("race, extra")
    tunes = ln("tune, extra") + hd("tune, extra")
    lo = st["searches"] - trials
    hi = lo + st["novelty_races"] + st["resets"]
    checks = [("one_turn, pacemaker %d with noise" % UNITS, j["one_turn"] is True and rep["units"] == UNITS and rep["noise"] is True),
              ("cycles = trials" + ("" if items is None else " = items recorded"), rep["cycles"] == trials and items in (None, trials)),
              ("cut 0", rep["cut"] == 0), ("turn_cut 0", tn["turn_cut"] == 0), ("no cycle open", j["position"] == 6),
              ("own gaps timed = trials", ln("gap") == trials),
              ("turn_extra = further windows timed", tn["turn_extra"] == timed),
              ("turn_over = windows held", tn["turn_over"] == sum(rep["held"].values())),
              ("turn_fills = fill windows", tn["turn_fills"] == ln("fill")),
              ("further gaps = further races, within the searches' bounds", gaps == races and lo <= races <= hi),
              ("further tuning windows = tune_runs + idle tunes - trials", tunes == st["tune_runs"] + st["cycle_idle_tunes"] - trials),
              ("races, tuning windows, recalls: one per item", ln("race") == ln("tune") == ln("recall") == trials),
              ("whole learning runs: two per item not ended by a fill", ln("learn") == 2 * (trials - tn["turn_fills"])),
              ("age in steps = timed + held", abs(j["elapsed"] / j["dt"] - (j["timed_steps"] + held_steps(j))) < 0.5)]
    out.append(f"   {name}: trials {trials}, cycles {rep['cycles']}, cut {rep['cut']}, floored {rep['floored']}, turn {tn}, held {rep['held']}, "
               f"further gaps {gaps}, races {races} in [{lo}, {hi}], tuning windows {tunes}: "
               + "; ".join(f"{k} {'ok' if v else 'FAIL'}" for k, v in checks))
    return all(v for _, v in checks)


def held_steps(j):
    """The as-built steps of the windows during which the clock stood still, from a turn report."""
    return sum(v * j["as_built"][k.split(",")[0]] for k, v in j["report"]["held"].items())


def settings(path, law_path, seed, per, one_turn):
    j, lw, got = json.load(open(path)), json.load(open(law_path)), j56.extra_of(path)
    good = (j.get("depth") == lw.get("depth") == DEPTH and int(j.get("per_combo", -1)) == per and int(j.get("seed", -1)) == seed
            and got.get("cycle") == "exact" and got.get("pacemaker") == UNITS and "pacemaker_noise" not in got
            and (got.get("one_turn") is True if one_turn else "one_turn" not in got) and int(lw.get("noise_tag", 0) or 0) == 0
            and len(j.get("fillers", [])) == DEPTH - 1)
    return bool(good), [int(c["P"]) for c in lw["checkpoints"]], j, got


def smoke(d):
    sm, n = f"{d}/smoke", "S64_t"
    files = [f"{sm}/{n}{e}" for e in (".json", ".json.law.json", ".json.trace.npz", ".final.pkl", ".pm.json", ".turn.json", ".json.items.npz")]
    absent = [f for f in files if not os.path.exists(f)]
    print(f"S64_t completed with its checkpoint, its trained organism, its reports and its item record (missing: {absent or 'none'})")
    if absent:
        print("O-C3 FAILS")
        return 1
    good, cks, j, got = settings(files[0], files[1], 105, 2, True)
    print(f"   depth {j.get('depth')}, per combination {j.get('per_combo')}, cycle {got.get('cycle')}, pacemaker {got.get('pacemaker')}, "
          f"one_turn {got.get('one_turn')}, checkpoints {cks} (asked 64, 2, exact, {UNITS}, True, [1, 2]): {'ok' if good and cks == [1, 2] else 'FAIL'}")
    out = []
    ok = good and cks == [1, 2] and turn_counts(files[5], len(np.load(files[6])["elapsed"]), out)
    print("\n".join(out))
    print("O-C3", "HOLDS" if ok else "FAILS")
    return 0 if ok else 1


def further(z):
    """Items on which a novelty race or a second search ran, from the filing's own counts kept in the item record."""
    return (np.diff(z["novelty"], prepend=0) > 0) | (np.diff(z["searches"], prepend=0) > 1)


def lines(d):
    runs = f"{d}/runs"
    need = ([f"{runs}/{n}{e}" for n in RT for e in (".json", ".json.law.json", ".json.trace.npz", ".final.pkl", ".pm.json", ".turn.json", ".json.items.npz")]
            + [f"{REF}/{n}{e}" for n in RP for e in (".json", ".json.law.json", ".json.trace.npz", ".final.pkl", ".pm.json")])
    missing = [f for f in need if not os.path.exists(f)]
    if missing:
        print("not complete; missing:", ", ".join(os.path.basename(f) for f in missing[:12]), f"({len(missing)} files)")
        return 1
    ok, c4, items = True, [], {}
    for folder, names, one in ((runs, RT, True), (REF, RP, False)):
        for n in names:
            good, cks, j, got = settings(f"{folder}/{n}.json", f"{folder}/{n}.json.law.json", int(n.split("_")[1]), PER, one)
            good = good and cks == CKS
            ok &= good
            print(f"   {n}: checkpoints {cks}, depth {j.get('depth')}, per combination {j.get('per_combo')}, seed {j.get('seed')}, cycle {got.get('cycle')},"
                  f" pacemaker {got.get('pacemaker', 'none')}, one_turn {got.get('one_turn', 'absent')}: {'ok' if good else 'FAIL'}")
    for n in RT:
        items[n] = dict(np.load(f"{runs}/{n}.json.items.npz"))
        ok &= bool(turn_counts(f"{runs}/{n}.turn.json", len(items[n]["elapsed"]), c4))
    print("O-C4 (the turn's counts on each RT64 run):")
    print("\n".join(c4))
    print("O-C5 (the same life as the stored run until the first further window):")
    for s in SEEDS:
        f = np.flatnonzero(further(items[f"RT64_{s}"]))
        a, b = np.load(f"{runs}/RT64_{s}.json.trace.npz")["pres"], np.load(f"{REF}/RP64_{s}.json.trace.npz")["pres"]
        n0 = int(f[0]) if len(f) else 0
        good = n0 > 0 and len(a) == len(b) and np.array_equal(a[:n0], b[:n0])
        ok &= bool(good)
        print(f"   seed {s}: first further window on item {n0}; the {n0} items before it went to the same homes as in the stored run: {'ok' if good else 'FAIL'}"
              f" (of all {len(a)} items, {int(np.sum(a[:, 3] == b[:, 3])) if len(a) == len(b) else 'n/a'} went to the same home)")
    print("controls:", "HOLD" if ok else "FAIL")
    if not ok:
        print("A control fails: the lines are not read.")
        print("The test is NOT READ: a control fails.")
        return 1
    L = {n: j56.law(runs, n) for n in RT}
    L.update({n: j56.law(REF, n) for n in RP})
    res = {}
    val = {n: j56.valid(L[n][PER]) for n in RT}
    res["VALID"] = bool(all(v[0] for v in val.values()))
    print(f"VALID at {PER}: " + ", ".join(f"{n} {'ok' if v[0] else 'INVALID'} (slots {L[n][PER]['in_use']}, nulls {v[1]:.3f})" for n, v in val.items())
          + f": {'HOLDS' if res['VALID'] else 'FAILS'}")
    bad = [n for n in RT if any(c.get("max_answer_column") is None or c["max_answer_column"] > j56.KAPPA + j56.EPS for c in L[n].values())
           or not L[n][PER]["stats"].get("answer_gain_cut", 0) > 0]
    res["H-BOUND"] = not bad
    print(f"H-BOUND: {'HOLDS' if not bad else 'FAILS on ' + ', '.join(bad)}")
    print("accuracy by checkpoint:")
    for n in RP + RT:
        print(f"   {n}{' (stored)' if n in RP else ''}: " + "  ".join(f"{k} {j56.acc(L[n][k]):.3f}" for k in CKS))
    for k in CKS:
        t, p = float(np.mean([j56.acc(L[n][k]) for n in RT])), float(np.mean([j56.acc(L[n][k]) for n in RP]))
        tail = f" (asked at least {-TOL:+.2f})" if k == PER else " (no line)"
        print(f"   at {k}: one turn {t:.3f}, stored pacemaker {p:.3f}, difference {t - p:+.3f}{tail}")
        if k == PER:
            res["O-LEARN"] = bool(t >= p - TOL)
    print(f"   O-LEARN {'HOLDS' if res['O-LEARN'] else 'FAILS'}")
    drop = {n: j56.acc(L[n][PER]) - j56.acc(L[n][BEFORE]) for n in RT}
    res["O-HOLD"] = bool(all(v >= -HOLD for v in drop.values()))
    print(f"O-HOLD (accuracy at {PER} minus at {BEFORE}, asked at least -0.03 on each RT64 run): "
          + ", ".join(f"{n} {v:+.3f}" for n, v in drop.items()) + f": {'HOLDS' if res['O-HOLD'] else 'FAILS'}")
    rate = {}
    for s in SEEDS:
        tj, pj = json.load(open(f"{runs}/RT64_{s}.turn.json")), json.load(open(f"{REF}/RP64_{s}.pm.json"))
        rate[s] = (1000.0 * tj["turn"]["turn_over"] / tj["trials"], 1000.0 * sum(pj["report"]["held"].values()) / pj["counters"]["trials"],
                   tj["turn"], float(np.mean(further(items[f"RT64_{s}"]))))
    res["O-CLOCK"] = bool(all(v[0] < CLOCK for v in rate.values()))
    print(f"O-CLOCK (windows during which the clock stood still, per 1,000 training items; asked fewer than {CLOCK:g} on each RT64 run): "
          + ", ".join(f"{s} {v[0]:.3f} (stored run {v[1]:.1f})" for s, v in rate.items()) + f": {'HOLDS' if res['O-CLOCK'] else 'FAILS'}")
    print("the turn's counters, and the share of items with a further window (no line): "
          + "; ".join(f"{s} {v[2]}, share {v[3]:.4f}" for s, v in rate.items()))
    per_item = DEPTH + 1
    edges = [0, 2080] + [16 * p * per_item for p in CKS]      # the smoke's length, then each checkpoint, in items
    names = ["first 2,080 items", "from there to 120", "120 to 192", "192 to 256"]
    print("windows during which the clock stood still, per 1,000 items, by stretch of the life (no line):")
    for s in SEEDS:
        ov = np.concatenate([[0], items[f"RT64_{s}"]["over"]])
        print(f"   {s}: " + "; ".join(f"{nm} {1000.0 * (ov[min(b, len(ov) - 1)] - ov[a]) / (b - a):.3f}" for nm, a, b in zip(names, edges, edges[1:])))
    print("held time as a share of all steps (no line): " + ", ".join(
        "%d %.4f%% (stored run %.2f%%)" % (s, 100.0 * hs / (tj["timed_steps"] + hs), 100.0 * ps / (pc + ps))
        for s, tj, hs, ps, pc in ((s, tj, held_steps(tj), sum(pj["report"]["held"].get(k, 0) * w for k, w in (("gap", 100), ("race", 800), ("tune", 200), ("learn", 800))),
                                   pj["report"]["lengths"]["cycle"]["n"] * pj["report"]["lengths"]["cycle"]["mean"])
                                  for s, tj, pj in ((s, json.load(open(f"{runs}/RT64_{s}.turn.json")), json.load(open(f"{REF}/RP64_{s}.pm.json"))) for s in SEEDS))))
    pd = np.array([j56.acc(L[f"RT64_{s}"][PER]) - j56.acc(L[f"RP64_{s}"][PER]) for s in SEEDS])
    se = pd.std(ddof=1) / np.sqrt(len(pd))
    print(f"paired differences at {PER}, one turn minus stored pacemaker, seed by seed (no line): " + ", ".join(f"{s} {v:+.3f}" for s, v in zip(SEEDS, pd))
          + f"; mean {pd.mean():+.4f}, standard error {se:.4f}; one-sided 95% bound: a cost up to {max(0.0, -(pd.mean() - T95 * se)):.3f} is not excluded")
    print("wall time, hours (no line; the stored runs ran eight at once): "
          + ", ".join(f"{n} {json.load(open(f'{runs}/{n}.json'))['seconds'] / 3600:.1f}" for n in RT) + "; "
          + ", ".join(f"{n} {json.load(open(f'{REF}/{n}.json'))['seconds'] / 3600:.1f}" for n in RP))
    print("verdicts: " + "; ".join(f"{k} {'HOLDS' if v else 'FAILS'}" for k, v in res.items()))
    print("The test " + ("HOLDS: every control and every line holds." if all(res.values()) else "DOES NOT HOLD: " + ", ".join(k for k, v in res.items() if not v) + "."))
    return 0


if __name__ == "__main__":
    sys.exit(smoke(sys.argv[2]) if sys.argv[1] == "smoke" else lines(sys.argv[2]))
