"""d373's readings (DESIGN 11.142; development): the strike depression screen (d372's readings and lines). Written before the run:
  R1 the horizon: per arm, the largest DEPTH such that it and every smaller DEPTH swept (1 2 4 6 8) have targets >= 0.85
     with both nulls <= 0.40 on at least 3 of 4 seeds (d369's line; today's horizon is 4);
  R2 no harm near: DEPTH 1 and DEPTH 2 meet that line on 4 of 4 seeds;
  R3 no harm at K = 32: targets >= 0.85 with nulls <= 0.40 on at least 3 of 4 seeds;
  an arm QUALIFIES if R1 >= 6 and R2 and R3 hold. The baselines (read exponent 1) are d369's runs and d367's K = 32 runs.
usage: python3 judge_d373.py RESULTS_DIR"""
import json
import os
import sys

d = sys.argv[1]
SEEDS = (105, 106, 107, 108)
DEPTHS = (1, 2, 4, 6, 8)
ARMS = (("S75", "read exponent 0.75 + strike depression 0.5"), ("S1", "read exponent 1 + strike depression 0.5"))
BASE_H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../d369_history/results")
BASE_K = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../d367_battery/results_E/kworld")
REF_X5 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../d372_read/results")


def load(p):
    return json.load(open(p)) if os.path.exists(p) else None


def good(r):
    return (r is not None and r["eval"]["target"] >= 0.85 and r["shuffled"]["target"] <= 0.40
            and r["frozen"]["target"] <= 0.40)


def fmt(rows, f):
    return " ".join("  -  " if r is None else f"{f(r):.2f}" for r in rows)


def report(hpath, kpath):
    horizon, unbroken, n_at = 0, True, {}
    for depth in DEPTHS:
        rows = [load(hpath(depth, s)) for s in SEEDS]
        have = [r for r in rows if r is not None]
        n = sum(good(r) for r in rows)
        n_at[depth] = n
        mean = sum(r["eval"]["target"] for r in have) / len(have) if have else float("nan")
        print(f"  DEPTH {depth}: targets {fmt(rows, lambda r: r['eval']['target'])} (mean {mean:.3f}); nulls max "
              f"{fmt(rows, lambda r: max(r['shuffled']['target'], r['frozen']['target']))}; training "
              f"{fmt(rows, lambda r: r['training']['target'])}; in use "
              f"{' '.join('-' if r is None else str(r['in_use']) for r in rows)}; meeting the line {n}/4")
        if unbroken and n >= 3:
            horizon = depth
        else:
            unbroken = False
    krows = [load(kpath(s)) for s in SEEDS]
    have = [r for r in krows if r is not None]
    kn = sum(good(r) for r in krows)
    kmean = sum(r["eval"]["target"] for r in have) / len(have) if have else float("nan")
    print(f"  K = 32: targets {fmt(krows, lambda r: r['eval']['target'])} (mean {kmean:.3f}); nulls max "
          f"{fmt(krows, lambda r: max(r['shuffled']['target'], r['frozen']['target']))}; meeting the line {kn}/4")
    print(f"  horizon {horizon}")
    return horizon, n_at, kn


print("== baseline, read exponent 1 (d369's runs; d367's K = 32 runs)")
report(lambda dd, s: f"{BASE_H}/H_d{dd}_{s}.json", lambda s: f"{BASE_K}/FS4RXOST_K32_{s}.json")
print("== reference, no line: d372's X5 (read exponent 0.5, no strike depression)")
report(lambda dd, s: f"{REF_X5}/X5_d{dd}_{s}.json", lambda s: f"{REF_X5}/X5_K32_{s}.json")
for name, e in ARMS:
    print(f"== {name}, {e}")
    h, n_at, kn = report(lambda dd, s: os.path.join(d, f"{name}_d{dd}_{s}.json"),
                         lambda s: os.path.join(d, f"{name}_K32_{s}.json"))
    r1, r2, r3 = h >= 6, n_at[1] == 4 and n_at[2] == 4, kn >= 3
    print(f"  R1 horizon >= 6: {'yes' if r1 else 'no'} ({h}); R2 DEPTH 1-2 on 4/4: {'yes' if r2 else 'no'}; R3 K = 32 on "
          f">= 3/4: {'yes' if r3 else 'no'} -> {name} {'QUALIFIES' if r1 and r2 and r3 else 'DOES NOT QUALIFY'}")
