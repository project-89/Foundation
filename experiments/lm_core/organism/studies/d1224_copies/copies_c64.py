"""11.232: the passive count on the fourteen 64-back organisms, judged. Written on 2026-11-10 before copies_count.py
was run on any 64-back trace. Reads the table copies_count.py (unchanged) wrote for the fourteen, the link table's
onsets (for the identity control only) and the ladder's count table (reference values at checkpoint 96).

  CF-C  identity: family homes with a class agree with the link table on every (run, checkpoint, target); if not, the
        count is not read.
  CF1   C2's lean out of sample, dark homes per target at checkpoint 96 on both sides (the same training length).
        SUPPORTED if C64f's mean is above the ladder's 32-back mean AND C64d's mean on each development seed is at
        least that seed's 32-back mean; NOT SUPPORTED if C64f's mean is below the ladder's 24-back mean; otherwise
        NOT SETTLED.
  CF2   the stage relation out of sample: across the eight fresh seeds at 120, accuracy against dark homes
        r <= -0.3 and accuracy against units with a live home r >= +0.5.
  CF3   seeds beyond paths, at checkpoint 96: the variance of dark homes per target across the eight fresh seeds over
        the pooled within-seed (path) variance of the ladder's six cells and C64d's two cells (16 degrees of freedom).
        "Seeds differ beyond paths" is said only if the ratio is at least 2.657 (F with 7 and 16, 5%).
Everything else is described.

usage: copies_c64.py COUNT64_JSON ONSETS_NPZ LADDER_COUNT_JSON"""
import json
import sys

import numpy as np

T = json.load(open(sys.argv[1]))
Z = np.load(sys.argv[2])
LAD = json.load(open(sys.argv[3]))
KEYS = ("family", "live", "dark", "mixed", "no class", "foreign", "extra_live", "serving", "units", "units_live")
F_CRIT, END, MID = 2.657, 120, 96


def cell_of(c):
    return c["name"].split("_")[0]


def vals(rows, k):
    return np.array([c["acc"] if k == "acc" else c["in_use"] if k == "in_use" else c["summary"][k] for c in rows], float)


def pick(table, P, **kw):
    out = [c for c in table if c["P"] == P]
    for k, v in kw.items():
        out = [c for c in out if (cell_of(c) if k == "cell" else c[k]) == v]
    return out


def corr(a, b):
    return float(np.corrcoef(a, b)[0, 1]) if a.std() > 0 and b.std() > 0 else float("nan")


agree = total = 0
for c in T:
    a = Z[f"{c['name']}_P{c['P']}"]
    for t in sorted({h["t"] for h in c["homes"]}):
        mine = sum(1 for h in c["homes"] if h["t"] == t and h["cls"] is not None)
        theirs = set(a[a[:, 7] == t, 3].tolist())
        if theirs:
            total += 1
            agree += theirs == {mine}
print(f"CF-C identity: family homes with a class agree with the link table on {agree} of {total} (run, checkpoint, target)")
if agree != total or total == 0:
    raise SystemExit("identity control failed: the count is not read")
assert len({c["name"] for c in T}) == 14 and all(c["depth"] == 64 for c in T), "the fourteen 64-back runs are expected"

print("\nper run at", END)
for c in pick(T, END):
    s = c["summary"]
    print(f"  {c['name']}: accuracy {c['acc']:.3f} slots {c['in_use']} | " + " | ".join(f"{k} {s[k]:.1f}" for k in KEYS))
print("\ncell means per target (family = without foreign; extra_live = working copies)")
for P in sorted({c["P"] for c in T}):
    for cell in ("C64d", "C64f"):
        rows = pick(T, P, cell=cell)
        print(f"  checkpoint {P} {cell}: accuracy {vals(rows, 'acc').mean():.3f} slots {vals(rows, 'in_use').mean():.1f} | "
              + " | ".join(f"{k} {vals(rows, k).mean():.2f}" for k in KEYS))

ref32, ref24 = vals(pick(LAD, MID, depth=32), "dark").mean(), vals(pick(LAD, MID, depth=24), "dark").mean()
fresh = vals(pick(T, MID, cell="C64f"), "dark")
by_seed = {s: (vals(pick(T, MID, cell="C64d", s=s), "dark").mean(), vals(pick(LAD, MID, depth=32, s=s), "dark").mean())
           for s in (105, 106)}
up = fresh.mean() > ref32 and all(a >= b for a, b in by_seed.values())
verdict = "SUPPORTED" if up else "NOT SUPPORTED" if fresh.mean() < ref24 else "NOT SETTLED"
print(f"\nCF1 dark homes per target at {MID}: C64f mean {fresh.mean():.2f} (ladder 32 back {ref32:.2f}, 24 back {ref24:.2f}); "
      + "; ".join(f"seed {s}: C64d {a:.2f} against 32 back {b:.2f}" for s, (a, b) in by_seed.items()) + f": {verdict}")

rows = pick(T, END, cell="C64f")
r_dark, r_units = corr(vals(rows, "acc"), vals(rows, "dark")), corr(vals(rows, "acc"), vals(rows, "units_live"))
cf2 = "NOT JUDGED (no spread)" if np.isnan(r_dark) or np.isnan(r_units) else "HIT" if r_dark <= -0.3 and r_units >= 0.5 else "MISS"
print(f"CF2 eight fresh seeds at {END}: accuracy against dark homes r {r_dark:+.2f} (asked at most -0.30), against units "
      f"with a live home r {r_units:+.2f} (asked at least +0.50): {cf2}")

within = [vals(pick(LAD, MID, depth=D, s=s), "dark").var(ddof=1) for D in (16, 24, 32) for s in (105, 106)]
within += [vals(pick(T, MID, cell="C64d", s=s), "dark").var(ddof=1) for s in (105, 106)]
ratio = fresh.var(ddof=1) / np.mean(within)
print(f"CF3 at {MID}: sd across the eight fresh seeds {fresh.std(ddof=1):.2f}; pooled path sd {np.sqrt(np.mean(within)):.2f} "
      f"(ladder cells and C64d, 16 df); variance ratio {ratio:.2f} (line {F_CRIT}): "
      f"{'seeds differ beyond paths' if ratio >= F_CRIT else 'not shown'}")

print("\ndescribed, no line")
for P in (MID, END):
    rows = pick(T, P, cell="C64f")
    print(f"  fresh seeds at {P}: sd of dark {vals(rows, 'dark').std(ddof=1):.2f}, of live {vals(rows, 'live').std(ddof=1):.2f}, "
          f"of family {vals(rows, 'family').std(ddof=1):.2f}")
rows = pick(T, END)
a = vals(rows, "acc")
print(f"  the fourteen at {END}: accuracy against units with a live home r {corr(a, vals(rows, 'units_live')):+.2f}, live "
      f"{corr(a, vals(rows, 'live')):+.2f}, dark {corr(a, vals(rows, 'dark')):+.2f}, working copies {corr(a, vals(rows, 'extra_live')):+.2f}")
rule = np.abs(a - (0.5 + 0.5 * vals(rows, "units_live") / 4))
print(f"  accuracy against 0.5 + 0.5 x (units with a live home / 4): mean absolute error {rule.mean():.3f} (ladder at 96: 0.035)")
for k in ("dark", "live", "mixed"):
    hs = [h for c in rows for h in c["homes"] if h["kind"] == k]
    if hs:
        print(f"  {k} homes at {END}: n {len(hs)}; wins median {np.median([h['wins'] for h in hs]):.0f}, rewarded median "
              f"{np.median([h['rewarded'] for h in hs]):.0f}, first win {np.median([h['first'] for h in hs]):.2f}, last win "
              f"{np.median([h['last'] for h in hs]):.2f} (shares of training); own-class match median "
              f"{np.median([h['own'] for h in hs]):+.2f}")
for cell in ("C64d", "C64f"):
    rows = pick(T, END, cell=cell)
    share = [sum(1 for h in c["homes"] if h["kind"] == "dark") / c["in_use"] for c in rows]
    print(f"  {cell}: dark homes' share of the slots in use at {END}: mean {np.mean(share):.3f}, max {np.max(share):.3f}")
