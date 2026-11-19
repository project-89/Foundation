"""11.332: THE REVIEW'S READING RULES FOR 11.331, written BEFORE judge_1331.py has run and before any of the eight
runs has ended. Run ONCE, right after `judge_1331.py lines`. It changes no line of 11.331; it says which of
11.332's sentences may be written. usage: judge_1331_add.py D        (D = foundation-runs/d1331)
R-DRIVER  the driver's own verdicts: smoke/dc0.txt "D-C0 HOLDS", smoke/dc2.txt "D-C2 HOLDS", the last line of
          smoke/dc1.txt "K-C1 HOLDS", of smoke/dc3.txt "D-C3 HOLDS", and of run_1331.log "... 11.331 done".
R-ACTIVE  the pacemaker timed the windows with its jitter: on every pacemaker run, for each window the report and
          the formula both name, the realized mean length is within 1% of the as-built length and the realized
          coefficient of variation is between 0.95 and 1.08 times 11.236's formula (11.267 found 1.5% to 2.1% above).
R-FLOOR   the reference arrived: the exact arm's mean accuracy at 256 is at least 0.95, and no exact run rose by
          more than 0.03 from 192 to 256.
Printed: the four paired differences at 256 (pacemaker minus exact, same seed), their mean and standard error, and
the cost not excluded: -(mean - 2.353 x standard error), one-sided 95% with three degrees of freedom; how many paired
differences are below -0.05; whether the pacemaker's mean is ahead by more than 0.05; each run's change from 192 to
256; and the key of the sentence of 11.332 that applies (NOTHING, REFERENCE, HOLDS, SPLIT, BELOW, BELOW-AND-FALLING,
AS-FOUND, AHEAD)."""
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
PER, BEFORE, TOL, HOLD, FLOOR, RISE, T95 = 256, 192, 0.05, 0.03, 0.95, 0.03, 2.353
CV_LOW, CV_HIGH, MEAN_TOL = 0.95, 1.08, 0.01


def last(path):
    lines = [x for x in open(path).read().splitlines() if x.strip()] if os.path.exists(path) else []
    return lines[-1] if lines else ""


def main(d):
    runs, sm = f"{d}/runs", f"{d}/smoke"
    drv = {"dc0.txt": last(f"{sm}/dc0.txt") == "D-C0 HOLDS", "dc2.txt": last(f"{sm}/dc2.txt") == "D-C2 HOLDS",
           "dc1.txt": last(f"{sm}/dc1.txt") == "K-C1 HOLDS", "dc3.txt": last(f"{sm}/dc3.txt") == "D-C3 HOLDS",
           "run_1331.log": last(f"{d}/run_1331.log").endswith("11.331 done")}
    r_driver = all(drv.values())
    print("R-DRIVER: " + ", ".join(f"{k} {'ok' if v else 'FAIL'}" for k, v in drv.items()) + f": {'HOLDS' if r_driver else 'FAILS'}")
    r_active = True
    for n in RP:
        j = j56.pm_json(f"{runs}/{n}.pm.json")
        if j is None or not j.get("has_pacemaker"):
            print(f"   {n}: no pacemaker report: FAIL")
            r_active = False
            continue
        parts = []
        for lab, f in j["formula_cv"].items():
            got = j["report"]["lengths"].get(lab)
            if got is None:
                continue
            ratio = got["cv"] / f
            mean_off = got["mean"] / j["as_built"]["lengths"][lab] - 1.0
            good = CV_LOW <= ratio <= CV_HIGH and abs(mean_off) <= MEAN_TOL
            r_active &= bool(good)
            parts.append(f"{lab} {ratio:.3f} ({mean_off:+.4f}){'' if good else ' FAIL'}")
        print(f"   {n}: realized coefficient of variation over the formula's (mean length off as-built): " + "; ".join(parts))
    print(f"R-ACTIVE: {'HOLDS' if r_active else 'FAILS'}")
    L = {n: j56.law(runs, n) for n in RE + RP}
    a = {n: {k: j56.acc(L[n][k]) for k in (BEFORE, PER)} for n in RE + RP}
    ex_mean = float(np.mean([a[n][PER] for n in RE]))
    pm_mean = float(np.mean([a[n][PER] for n in RP]))
    rises = {n: a[n][PER] - a[n][BEFORE] for n in RE + RP}
    r_floor = ex_mean >= FLOOR and all(rises[n] <= RISE for n in RE)
    print(f"R-FLOOR: exact mean at {PER} {ex_mean:.3f} (asked at least {FLOOR}); exact runs' change from {BEFORE} to {PER}: "
          + ", ".join(f"{n} {rises[n]:+.3f}" for n in RE) + f" (asked at most +{RISE}): {'HOLDS' if r_floor else 'FAILS'}")
    print(f"pacemaker runs' change from {BEFORE} to {PER}: " + ", ".join(f"{n} {rises[n]:+.3f}" for n in RP))
    pd = np.array([a[f"RP64_{s}"][PER] - a[f"RE64_{s}"][PER] for s in SEEDS])
    se = float(pd.std(ddof=1) / np.sqrt(len(pd)))
    bound = -(float(pd.mean()) - T95 * se)
    below = int((pd < -TOL).sum())
    print("paired differences at 256: " + ", ".join(f"{s} {v:+.3f}" for s, v in zip(SEEDS, pd))
          + f"; mean {pd.mean():+.3f}, standard error {se:.3f}; a cost up to {max(bound, 0.0):.3f} is not excluded"
          f" (one-sided 95%, three degrees of freedom); paired differences below {-TOL:+.2f}: {below} of {len(pd)}")
    val = {n: bool(j56.valid(L[n][PER])[0]) for n in RE + RP}
    hb = {n: not (any(c.get("max_answer_column") is None or c["max_answer_column"] > j56.KAPPA + j56.EPS for c in L[n].values())
                  or not L[n][PER]["stats"].get("answer_gain_cut", 0) > 0) for n in RE + RP}
    d_learn = pm_mean >= ex_mean - TOL
    d_hold = all(rises[n] >= -HOLD for n in RP)
    ref_sound = all(val[n] and hb[n] for n in RE)
    pm_sound = all(val[n] and hb[n] for n in RP)
    if not (r_driver and r_active):
        key = "NOTHING"
    elif not (ref_sound and r_floor):
        key = "REFERENCE"
    elif not d_learn:
        key = "BELOW" if d_hold else "BELOW-AND-FALLING"
    elif not (d_hold and pm_sound):
        key = "AS-FOUND"
    elif below >= 2:
        key = "SPLIT"
    elif pm_mean > ex_mean + TOL:
        key = "AHEAD"
    else:
        key = "HOLDS"
    print(f"difference of the means at {PER}: {pm_mean - ex_mean:+.3f}; D-LEARN {'holds' if d_learn else 'fails'}; D-HOLD {'holds' if d_hold else 'fails'};"
          f" VALID and H-BOUND on the exact runs {'hold' if ref_sound else 'FAIL'}, on the pacemaker runs {'hold' if pm_sound else 'FAIL'}")
    print(f"the sentence of 11.332 that applies: {key}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
