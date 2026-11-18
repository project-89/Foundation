"""11.309: the whole clear by itself in the standing arm, on the Gate. Judge once.
usage: judge_1309.py C|J RUN_DIR     (RUN_DIR: foundation-runs/d1309)
  C  the control W-C1 only (the driver runs it before the main stage; it prints no accuracy)
  J  every line, once, after the driver's "11.309 done"
The rungs R1 to R5 are the Gate's own frozen criteria (gate.seed_rungs), one verdict per seed. The Gate changes one
cue's rule and gives ten practice trials (the life's revision curve). A RELAPSE is an unrewarded practice trial after
the first rewarded one (11.307's definition, there post hoc; here registered).
  W-C0     every planned output exists.
  W-C1     the standing arm FCXP0KSE on 2101 to 2104 gives 11.305's stored lives and controls, every number.
  W-C2     in the arms with clear_form "whole" the whole clears counted equal the gate's openings, life by life; in
           the standing arm there is none.
  W-POWER  the standing arm relapses on at least 6 of the 32 fresh seeds (otherwise W-RELAPSE cannot be read).
  W-RELAPSE  fewer seeds relapse under FCXP0KSEW than under FCXP0KSE: of the seeds on which exactly one of the two
           relapses, the standing arm is the one, by a one-sided exact sign test at 0.05.
  W-NET    rewarded practice trials of ten, FCXP0KSEW minus FCXP0KSE, mean over seeds, is at least -0.5 (no loss of half a trial).
  W-GAIN   that mean is above zero by 1.70 standard errors (one-sided 0.05, paired, 31 degrees of freedom).
  W-FIRST  the first rewarded practice trial comes at most 0.75 trial later on average under FCXP0KSEW.
  W-RUNGS  on each of R1 to R5 FCXP0KSEW passes at least as many of the 32 seeds as FCXP0KSE.
  W-KEEP   its means of A after A, B after B, A after B, the new rule and the new rule after restart are each at
           least the standing arm's minus 0.05.
  W0-RUNGS, W0-KEEP   the same two lines for FCXP0KSEW_C0 (whole clear, no graded failure cut).
  W0-RELAPSE  FCXP0KSEW_C0 relapses on at most two seeds more than FCXP0KSEW.
A development test: the lines are there so that hits and misses can be counted; nothing is claimed."""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "..", "..")))
from lm_core.organism import gate  # noqa: E402

S, WH, W0 = "FCXP0KSE", "FCXP0KSEW", "FCXP0KSEW_C0"
ARMS, RUNGS = (S, WH, W0), ("R1", "R2", "R3", "R4", "R5")
OLD, FRESH = (2101, 2102, 2103, 2104), tuple(range(2201, 2233))
KEEP = (("A after A", lambda L: L["A_after_A"]), ("B after B", lambda L: L["B_after_B"]),
        ("A after B", lambda L: L["A_after_B"]), ("new rule", lambda L: L["revision"]["new_rule"]),
        ("new rule after restart", lambda L: L["revision"]["new_rule_after_restart"]))
REF_DIR = "/Users/parzival/workspace/foundation-runs/d1305/gate_b"


def load(folder, arms, seeds):
    R, missing = {}, []
    for a in arms:
        for s in seeds:
            for part in ("life", "controls"):
                p = os.path.join(folder, f"{a}_R64_W64_{part}_{s}.json")
                if os.path.exists(p):
                    R[(a, part, s)] = json.load(open(p))
                else:
                    missing.append(os.path.basename(p))
    return R, missing


def control_c1(D):
    R, missing = load(os.path.join(D, "gate_ref"), (S,), OLD)
    diff = list(missing)
    for s in OLD:
        for part in ("life", "controls"):
            ref, new = json.load(open(os.path.join(REF_DIR, f"{S}_R64_W64_{part}_{s}.json"))), R.get((S, part, s))
            if new is None or set(new) != set(ref) or any(new[k] != ref[k] for k in ref if k != "seconds"):
                diff.append(f"{part} {s}")
    return ("W-C1", "HOLDS" if not diff else "FAILS", "8 of 8 records equal 11.305's" if not diff else "differ: " + ", ".join(diff))


def curve(L):
    cv = [int(bool(v)) for v in L["revision"]["curve"]]
    f = cv.index(1) if 1 in cv else None
    return dict(marks="".join(str(v) for v in cv), first=(f + 1) if f is not None else len(cv) + 1, n=sum(cv),
                rel=cv[f:].count(0) if f is not None else 0)


def main():
    mode, D = sys.argv[1], sys.argv[2]
    if mode == "C":
        print(" ".join(str(x) for x in control_c1(D)[:2]))
        return
    lines = []
    R, missing = load(os.path.join(D, "gate"), ARMS, FRESH)
    lines.append(("W-C0", "HOLDS" if not missing else "FAILS", f"{len(missing)} missing" + (": " + ", ".join(missing[:6]) if missing else "")))
    lines.append(control_c1(D))
    bad = [f"{a} {sd}" for (a, part, sd), L in R.items() if part == "life"
           and L["routing"]["address"].get("answers_cleared_whole", 0) != (L["routing"]["address"].get("phys_gate_opened", 0) if a != S else 0)]
    lines.append(("W-C2", "HOLDS" if not bad else "FAILS", "whole clears equal openings where the option is on, none elsewhere" if not bad else ", ".join(bad[:6])))
    seeds = [s for s in FRESH if all((a, p, s) in R for a in ARMS for p in ("life", "controls"))]
    C = {a: {s: curve(R[(a, "life", s)]) for s in seeds} for a in ARMS}
    passes = {a: {r: sum(bool(gate.seed_rungs({("life", s): R[(a, "life", s)], ("controls", s): R[(a, "controls", s)]}, s).get(r)) for s in seeds) for r in RUNGS} for a in ARMS}
    print(f"{len(seeds)} seeds complete in all three arms\n")
    print(f"{'arm':13s} " + " ".join(f"{r:>5s}" for r in RUNGS) + "  " + " ".join(f"{n[:9]:>9s}" for n, _ in KEEP)
          + "  relapse seeds  relapses  first  of 10  restart min  openings  cleared")
    for a in ARMS:
        Ls = [R[(a, "life", s)] for s in seeds]
        cs = [C[a][s] for s in seeds]
        print(f"{a:13s} " + " ".join(f"{passes[a][r]:2d}/{len(seeds):<2d}" for r in RUNGS) + "  "
              + " ".join(f"{np.mean([f(L) for L in Ls]):9.3f}" for _, f in KEEP)
              + f"  {sum(c['rel'] > 0 for c in cs):6d} of {len(cs)}  {sum(c['rel'] for c in cs):8d}  {np.mean([c['first'] for c in cs]):5.2f}  {np.mean([c['n'] for c in cs]):5.2f}"
              + f"  {min(L['revision']['new_rule_after_restart'] for L in Ls):11.3f}  {np.mean([L['routing']['address'].get('phys_gate_opened', 0) for L in Ls]):8.2f}"
              + f"  {np.mean([L['routing']['address'].get('answers_cleared_whole', 0) for L in Ls]):7.2f}")
    print("\nseed  " + "  ".join(f"{a:12s}" for a in ARMS))
    for s in seeds:
        print(f"{s}  " + "  ".join(f"{C[a][s]['marks']:12s}" for a in ARMS))
    relS, relW, rel0 = (sum(C[a][s]["rel"] > 0 for s in seeds) for a in ARMS)
    n10 = sum(C[S][s]["rel"] > 0 and C[WH][s]["rel"] == 0 for s in seeds)
    n01 = sum(C[S][s]["rel"] == 0 and C[WH][s]["rel"] > 0 for s in seeds)
    nd = n10 + n01
    p = sum(math.comb(nd, k) for k in range(n10, nd + 1)) / 2.0 ** nd if nd else 1.0
    lines.append(("W-POWER", "HOLDS" if relS >= 6 else "FAILS", f"the standing arm relapses on {relS} of {len(seeds)} seeds"))
    lines.append(("W-RELAPSE", "HOLDS" if n10 > n01 and p <= 0.05 else "FAILS",
                  f"seeds with a relapse: standing {relS}, whole clear {relW}; only the standing arm relapses on {n10}, only the whole clear on {n01}; one-sided p {p:.4f}"))
    dn = np.array([C[WH][s]["n"] - C[S][s]["n"] for s in seeds], float)
    se = dn.std(ddof=1) / math.sqrt(len(dn)) if len(dn) > 1 else float("nan")
    lines.append(("W-NET", "HOLDS" if dn.mean() >= -0.5 else "FAILS", f"rewarded of ten, whole clear minus standing: {dn.mean():+.3f} (standard error {se:.3f})"))
    lines.append(("W-GAIN", "HOLDS" if se > 0 and dn.mean() / se >= 1.70 else "FAILS", f"{dn.mean():+.3f} over {se:.3f}"))
    df = np.array([C[WH][s]["first"] - C[S][s]["first"] for s in seeds], float)
    lines.append(("W-FIRST", "HOLDS" if df.mean() <= 0.75 else "FAILS", f"first rewarded trial, whole clear minus standing: {df.mean():+.3f}"))
    for arm, tag in ((WH, "W"), (W0, "W0")):
        worse = [f"{r} {passes[arm][r]} against {passes[S][r]}" for r in RUNGS if passes[arm][r] < passes[S][r]]
        lines.append((f"{tag}-RUNGS", "HOLDS" if not worse else "FAILS", "; ".join(worse) or "no rung below the standing arm"))
        low = [f"{n}: {np.mean([f(R[(arm, 'life', s)]) for s in seeds]):.3f} against {np.mean([f(R[(S, 'life', s)]) for s in seeds]):.3f}"
               for n, f in KEEP if np.mean([f(R[(arm, "life", s)]) for s in seeds]) < np.mean([f(R[(S, "life", s)]) for s in seeds]) - 0.05]
        lines.append((f"{tag}-KEEP", "HOLDS" if not low else "FAILS", "; ".join(low) or "every kept number within 0.05"))
    lines.append(("W0-RELAPSE", "HOLDS" if rel0 <= relW + 2 else "FAILS", f"seeds with a relapse: no graded cut {rel0}, whole clear {relW}"))
    print("\nLINES")
    for name, word, note in lines:
        print(f"{name} {word}" + (f"  ({note})" if note else ""))


if __name__ == "__main__":
    main()
