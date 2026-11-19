"""11.331 judge, written BEFORE any run of the test exists. `lines` is run ONCE, after the driver's "11.331 done".
usage: judge_1331.py smoke D | lines D        (D = foundation-runs/d1331)
The helpers (law, acc, valid, pc3, extra_of and the bound's constants) are 11.256's own judge, imported unchanged
from the pacemaker test's snapshot.
smoke   D-C3: S64_pm (the pacemaker at 64 back, 2 per combination, the rung's smoke probe) completed with its trained
        organism; it records depth 64, cycle "exact" and pacemaker 64; the pacemaker's counts and identities hold on it.
lines   Controls: every output exists with exactly the checkpoints 120, 192, 256; every run records depth 64, 256 per
        combination, its seed, cycle "exact", and pacemaker 64 (RP) or no pacemaker (RE); the pacemaker's counts and
        identities hold on every RP run (D-C4). If a control fails no line is read.
        VALID    every one of the eight runs valid at 256 by the ladder's rule.
        H-BOUND  on every run the largest answer column is at most 2 at every checkpoint, and the bound acted.
        D-LEARN  the four pacemaker runs' mean accuracy at 256 is not below the four exact runs' mean by more than 0.05.
        D-HOLD   on each pacemaker run, accuracy at 256 is at least its accuracy at 192 minus 0.03.
        Printed, no line: accuracy by checkpoint, run by run; the difference of the means at 120 and 192; the four
        paired differences at 256 (same seed), their mean and standard error; slots in use and nulls."""
import json
import os
import sys

import numpy as np

W = "/Users/parzival/workspace/foundation-runs"
PMS = f"{W}/run-2573cde09/experiments/lm_core/organism/studies"
os.environ["D1256_STUDIES"] = PMS
sys.path.insert(0, os.path.join(PMS, "d1256_pacemaker_test"))
import judge_1256 as j56  # noqa: E402

SEEDS = (2301, 2302, 2303, 2304)
RE, RP = [f"RE64_{s}" for s in SEEDS], [f"RP64_{s}" for s in SEEDS]
DEPTH, PER, CKS, UNITS, BEFORE = 64, 256, [120, 192, 256], 64, 192
TOL, HOLD = 0.05, 0.03


def smoke(d):
    sm, ok, out = f"{d}/smoke", True, []
    n = "S64_pm"
    files = [f"{sm}/{n}{e}" for e in (".json", ".json.law.json", ".json.trace.npz", ".final.pkl", ".pm.json")]
    absent = [f for f in files if not os.path.exists(f)]
    print(f"S64_pm completed with its checkpoint, its trained organism and the pacemaker's report (missing: {absent or 'none'})")
    if absent:
        print("D-C3 FAILS")
        return 1
    j, lw = json.load(open(files[0])), json.load(open(files[1]))
    got = j56.extra_of(files[0])
    good = j.get("depth") == lw.get("depth") == DEPTH
    print(f"   depth recorded {j.get('depth')}, law file {lw.get('depth')} (asked {DEPTH}): {'ok' if good else 'FAIL'}")
    ok &= good
    good = got.get("cycle") == "exact" and got.get("pacemaker") == UNITS and "pacemaker_noise" not in got
    print(f"   cycle {got.get('cycle')}, pacemaker {got.get('pacemaker')} (asked exact, {UNITS}, noise on): {'ok' if good else 'FAIL'}")
    ok &= good
    good = len(j.get("fillers", [])) == DEPTH - 1 and int(j.get("per_combo", -1)) == 2
    print(f"   fillers {len(j.get('fillers', []))} (asked {DEPTH - 1}), per combination {j.get('per_combo')} (asked 2): {'ok' if good else 'FAIL'}")
    ok &= good
    ok &= bool(j56.pc3(files[4], False, out))
    print("\n".join(out))
    print("D-C3", "HOLDS" if ok else "FAILS")
    return 0 if ok else 1


def lines(d):
    runs = f"{d}/runs"
    need = [f"{runs}/{n}{e}" for n in RE + RP for e in (".json", ".json.law.json", ".final.pkl")] + [f"{runs}/{n}.pm.json" for n in RP]
    missing = [f for f in need if not os.path.exists(f)]
    if missing:
        print("not complete; missing:", ", ".join(os.path.basename(f) for f in missing[:12]), f"({len(missing)} files)")
        return 1
    ok, c4 = True, []
    for n in RE + RP:
        j, lw = json.load(open(f"{runs}/{n}.json")), json.load(open(f"{runs}/{n}.json.law.json"))
        got, seed = j56.extra_of(f"{runs}/{n}.json"), int(n.split("_")[1])
        cks = [int(c["P"]) for c in lw["checkpoints"]]
        pm_ok = (got.get("pacemaker") == UNITS and "pacemaker_noise" not in got) if n in RP else ("pacemaker" not in got)
        good = (cks == CKS and j.get("depth") == lw.get("depth") == DEPTH and int(j.get("per_combo", -1)) == PER
                and int(j.get("seed", -1)) == seed and got.get("cycle") == "exact" and pm_ok and int(lw.get("noise_tag", 0) or 0) == 0)
        ok &= bool(good)
        print(f"   {n}: checkpoints {cks}, depth {j.get('depth')}, per combination {j.get('per_combo')}, seed {j.get('seed')}, cycle {got.get('cycle')},"
              f" pacemaker {got.get('pacemaker', 'none')}: {'ok' if good else 'FAIL'}")
    for n in RP:
        ok &= bool(j56.pc3(f"{runs}/{n}.pm.json", False, c4))
    print("D-C4 (the pacemaker's counts and the identities (a) to (e) on each pacemaker run):")
    print("\n".join(c4))
    print("controls:", "HOLD" if ok else "FAIL")
    if not ok:
        print("A control fails: the lines are not read.")
        return 1
    L = {n: j56.law(runs, n) for n in RE + RP}
    res = {}
    val = {n: j56.valid(L[n][PER]) for n in RE + RP}
    res["VALID"] = bool(all(v[0] for v in val.values()))
    print(f"VALID at {PER}: " + ", ".join(f"{n} {'ok' if v[0] else 'INVALID'} (slots {L[n][PER]['in_use']}, nulls {v[1]:.3f})" for n, v in val.items())
          + f": {'HOLDS' if res['VALID'] else 'FAILS'}")
    bad = [n for n in RE + RP if any(c.get("max_answer_column") is None or c["max_answer_column"] > j56.KAPPA + j56.EPS for c in L[n].values())
           or not L[n][PER]["stats"].get("answer_gain_cut", 0) > 0]
    res["H-BOUND"] = not bad
    print(f"H-BOUND: {'HOLDS' if not bad else 'FAILS on ' + ', '.join(bad)}")
    print("accuracy by checkpoint:")
    for n in RE + RP:
        print(f"   {n}: " + "  ".join(f"{k} {j56.acc(L[n][k]):.3f}" for k in CKS))
    for k in CKS:
        pm, ex = float(np.mean([j56.acc(L[n][k]) for n in RP])), float(np.mean([j56.acc(L[n][k]) for n in RE]))
        tail = f" (asked at least {-TOL:+.2f})" if k == PER else " (no line)"
        print(f"   at {k}: pacemaker {pm:.3f}, exact {ex:.3f}, difference {pm - ex:+.3f}{tail}")
        if k == PER:
            res["D-LEARN"] = bool(pm >= ex - TOL)
    print(f"   D-LEARN {'HOLDS' if res['D-LEARN'] else 'FAILS'}")
    drop = {n: j56.acc(L[n][PER]) - j56.acc(L[n][BEFORE]) for n in RP}
    res["D-HOLD"] = bool(all(v >= -HOLD for v in drop.values()))
    print(f"D-HOLD (accuracy at {PER} minus at {BEFORE}, asked at least -0.03 on each pacemaker run): "
          + ", ".join(f"{n} {v:+.3f}" for n, v in drop.items()) + f": {'HOLDS' if res['D-HOLD'] else 'FAILS'}")
    pd = np.array([j56.acc(L[f"RP64_{s}"][PER]) - j56.acc(L[f"RE64_{s}"][PER]) for s in SEEDS])
    print(f"paired differences at {PER}, pacemaker minus exact, seed by seed (no line): " + ", ".join(f"{s} {v:+.3f}" for s, v in zip(SEEDS, pd))
          + f"; mean {pd.mean():+.3f}, standard error {pd.std(ddof=1) / np.sqrt(len(pd)):.3f}")
    print("verdicts: " + "; ".join(f"{k} {'HOLDS' if v else 'FAILS'}" for k, v in res.items()))
    print("The test " + ("HOLDS: every line holds." if all(res.values()) else "DOES NOT HOLD: " + ", ".join(k for k, v in res.items() if not v) + "."))
    return 0


if __name__ == "__main__":
    sys.exit(smoke(sys.argv[2]) if sys.argv[1] == "smoke" else lines(sys.argv[2]))
