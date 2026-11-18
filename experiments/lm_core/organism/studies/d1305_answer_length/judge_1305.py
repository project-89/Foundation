"""11.305: the answer couplings at a fixed length, on the Gate. Judge each stage once.
usage: judge_1305.py A|B RUN_DIR     (RUN_DIR: foundation-runs/d1305)
The rungs R1 to R5 are the Gate's own frozen criteria (gate.seed_rungs), one verdict per seed.
STAGE A (development seeds 101 to 104; the depth-16 probe on seed 105)
  Y-C0    every planned output exists.
  Y-C1    INERT WHEN OFF, the Gate: the reference arm FCXP0KSE gives 11.235's stored lives and controls on 101 to
          104, every number (all keys but the wall time).
  Y-C2    INERT WHEN OFF, depth: the probe's arm KS gives smoke 3's stored numbers (11.215): the training shares,
          the evaluation, the shuffled and frozen controls.
  Y-C3    THE CLEARING: in the arms with clear_form "whole" the whole clears counted equal the gate's openings counted,
          life by life; in the other arms there is no whole clear.
  Y-LEN   FCXP0KOE (fixed length) passes R1 to R5 on 4 of 4 seeds.
  Y-LENW  FCXP0KOEW (fixed length; the gate's opening clears the whole column) passes R1 to R5 on 4 of 4 seeds.
  Y-KEEP, Y-KEEPW   that arm's means of A after A, B after B, A after B, the new rule and the new rule after restart
          are each at least the reference arm's mean minus 0.05.
  Y-CUT0  FCXP0KOE_C0 (fixed length, no graded failure cut) passes R1 to R5 on 4 of 4 seeds.
  Y-CUTW0 FCXP0KOEW_C0 (fixed length, whole clear, no graded failure cut) passes R1 to R5 on 4 of 4 seeds.
  Y-REF0  FCXP0KSE_C0 (the standing arm, no graded failure cut) passes R1 to R5 on 4 of 4 seeds.
  Y-DEPTH, Y-DEPTHW   KO, KOW (the form "length", and with the whole clear, on the depth-16 probe): evaluation at
          least 0.578 (the line smoke 3 was read against), no filler lit in any owner recall, the replay identical.
          (That no filler column is above 2 is printed; under this form it is true by construction.)
  It writes carry.txt: FCXP0KSE and every other arm that passed R1 to R5 on 4 of 4 seeds.
STAGE B (fresh seeds 2101 to 2108, the arms of carry.txt)
  Z-C0    every planned output exists.
  Z-LEN, Z-LENW, Z-CUT0, Z-CUTW0, Z-REF0   the arm was carried and on each of R1 to R5 passes at least as many of
          the eight seeds as FCXP0KSE (NOT CARRIED if the arm did not pass stage A).
  Z-KEEP, Z-KEEPW   as Y-KEEP, on the eight fresh seeds.
A development test: the lines are there so that hits and misses can be counted; nothing is claimed."""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "..", "..")))
from lm_core.organism import gate  # noqa: E402

ARMS = ("FCXP0KSE", "FCXP0KSE_C0", "FCXP0KOE", "FCXP0KOE_C0", "FCXP0KOEW", "FCXP0KOEW_C0")
WHOLE = ("FCXP0KOEW", "FCXP0KOEW_C0")
DEPTH = ("KS", "KO", "KOW")
RUNGS = ("R1", "R2", "R3", "R4", "R5")
DEV, FRESH = (101, 102, 103, 104), tuple(range(2101, 2109))
KEEP = (("A after A", lambda L: L["A_after_A"]), ("B after B", lambda L: L["B_after_B"]),
        ("A after B", lambda L: L["A_after_B"]), ("new rule", lambda L: L["revision"]["new_rule"]),
        ("new rule after restart", lambda L: L["revision"]["new_rule_after_restart"]))
REF_DIR = "/Users/parzival/workspace/foundation-runs/d1235/gate_e"
SMOKE3 = "/Users/parzival/workspace/foundation-runs/d1215/smoke3/S3_D16_P48_105.json"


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


def table(R, arms, seeds):
    passes = {}
    print(f"{'arm':13s} " + " ".join(f"{r:>5s}" for r in RUNGS) + "  " + " ".join(f"{n[:9]:>9s}" for n, _ in KEEP)
          + f" {'learnt A':>8s} {'learnt B':>8s} {'others':>7s} {'openings':>8s} {'cleared':>7s} {'born':>6s}")
    for a in arms:
        got = {r: 0 for r in RUNGS}
        n = 0
        for s in seeds:
            if (a, "life", s) in R and (a, "controls", s) in R:
                n += 1
                rr = gate.seed_rungs({("life", s): R[(a, "life", s)], ("controls", s): R[(a, "controls", s)]}, s)
                for r in RUNGS:
                    got[r] += bool(rr.get(r))
        passes[a] = (got, n)
        lives = [R[(a, "life", s)] for s in seeds if (a, "life", s) in R]
        if not lives:
            continue
        print(f"{a:13s} " + " ".join(f"{got[r]}/{n:<3d}" for r in RUNGS) + "  "
              + " ".join(f"{np.mean([f(L) for L in lives]):9.3f}" for _, f in KEEP)
              + f" {np.mean([L['train_success_A'] for L in lives]):8.3f} {np.mean([L['train_success_B'] for L in lives]):8.3f}"
              + f" {np.mean([L['revision']['others_mean_abs_change'] for L in lives]):7.3f}"
              + f" {np.mean([L['routing']['address'].get('phys_gate_opened', 0) for L in lives]):8.2f}"
              + f" {np.mean([L['routing']['address'].get('answers_cleared_whole', 0) for L in lives]):7.2f}"
              + f" {np.mean([L['routing']['address'].get('answer_length_born', 0) for L in lives]):6.1f}")
    return passes


def keep_line(R, arm, seeds):
    bad = []
    for name, f in KEEP:
        a = [f(R[(arm, "life", s)]) for s in seeds if (arm, "life", s) in R]
        b = [f(R[("FCXP0KSE", "life", s)]) for s in seeds if ("FCXP0KSE", "life", s) in R]
        if not a or not b or np.mean(a) < np.mean(b) - 0.05:
            bad.append(f"{name}: {np.mean(a) if a else None} against {np.mean(b) if b else None}")
    return bad


def report(lines):
    print("\nLINES")
    for name, word, note in lines:
        print(f"{name} {word}" + (f"  ({note})" if note else ""))


def stage_a(D):
    R, missing = load(os.path.join(D, "gate_a"), ARMS, DEV)
    lines = []
    dp = {a: os.path.join(D, "depth", f"{a}_D16_P48_105.json") for a in DEPTH}
    for a, p in dp.items():
        missing += [os.path.basename(q) for q in (p, p + ".cert.json") if not os.path.exists(q)]
    lines.append(("Y-C0", "HOLDS" if not missing else "FAILS", f"{len(missing)} missing" + (": " + ", ".join(missing[:6]) if missing else "")))
    diff = []
    for s in DEV:
        for part in ("life", "controls"):
            ref = json.load(open(os.path.join(REF_DIR, f"FCXP0KSE_R64_W64_{part}_{s}.json")))
            new = R.get(("FCXP0KSE", part, s))
            keys = [k for k in ref if k != "seconds"]
            if new is None or any(new.get(k) != ref[k] for k in keys) or set(new) != set(ref):
                diff.append(f"{part} {s}")
    lines.append(("Y-C1", "HOLDS" if not diff else "FAILS", "8 of 8 records equal 11.235's" if not diff else "differ: " + ", ".join(diff)))
    if os.path.exists(dp["KS"]):
        ks, s3 = json.load(open(dp["KS"])), json.load(open(SMOKE3))
        same = (ks["training"] == s3["training"] and all(ks[k]["target"] == s3[k]["target"] and ks[k]["context"] == s3[k]["context"]
                                                        and ks[k]["filler"] == s3[k]["filler"] for k in ("eval", "shuffled", "frozen")))
        lines.append(("Y-C2", "HOLDS" if same else "FAILS", f"KS evaluation {ks['eval']['target']} against smoke 3's {s3['eval']['target']}"))
    else:
        lines.append(("Y-C2", "FAILS", "a depth output is missing"))
    bad = []
    for (a, part, sd), L in R.items():
        if part != "life":
            continue
        st = L["routing"]["address"]
        if (st.get("answers_cleared_whole", 0) != (st.get("phys_gate_opened", 0) if a in WHOLE else 0)):
            bad.append(f"{a} {sd}: {st.get('answers_cleared_whole', 0)} whole clears, {st.get('phys_gate_opened', 0)} openings")
    lines.append(("Y-C3", "HOLDS" if not bad else "FAILS", "; ".join(bad)))
    passes = table(R, ARMS, DEV)

    def full(a):
        got, n = passes[a]
        return n == len(DEV) and all(got[r] == n for r in RUNGS)

    def row(a):
        got, n = passes[a]
        return ", ".join(f"{r} {got[r]}/{n}" for r in RUNGS)

    for name, keep, a in (("Y-LEN", "Y-KEEP", "FCXP0KOE"), ("Y-LENW", "Y-KEEPW", "FCXP0KOEW")):
        lines.append((name, "HOLDS" if full(a) else "FAILS", row(a)))
        bad = keep_line(R, a, DEV)
        lines.append((keep, "HOLDS" if not bad else "FAILS", "; ".join(bad)))
    for name, a in (("Y-CUT0", "FCXP0KOE_C0"), ("Y-CUTW0", "FCXP0KOEW_C0"), ("Y-REF0", "FCXP0KSE_C0")):
        lines.append((name, "HOLDS" if full(a) else "FAILS", row(a)))
    if all(os.path.exists(p) and os.path.exists(p + ".cert.json") for p in dp.values()):
        print(f"\n{'depth 16, seed 105':20s} {'evaluation':>10s} {'shuffled':>9s} {'frozen':>7s} {'trained target':>14s} {'no filler lit':>13s} "
              f"{'certified':>9s} {'largest filler column':>21s} {'replay':>7s}")
        for a, p in dp.items():
            d, c = json.load(open(p)), json.load(open(p + ".cert.json"))
            print(f"{a:20s} {d['eval']['target']:10.4f} {d['shuffled']['target']:9.4f} {d['frozen']['target']:7.4f} "
                  f"{d['training']['target']:14.4f} {c['share_no_filler_lit']:13.3f} {c['share_certified']:9.3f} "
                  f"{c['kappa_filler_max']:21.6f} {str(c['replay_identical']):>7s}")
        for name, a in (("Y-DEPTH", "KO"), ("Y-DEPTHW", "KOW")):
            d, c = json.load(open(dp[a])), json.load(open(dp[a] + ".cert.json"))
            ok = d["eval"]["target"] >= 0.578 and c["share_no_filler_lit"] == 1.0 and c["replay_identical"] is True
            lines.append((name, "HOLDS" if ok else "FAILS", f"evaluation {d['eval']['target']:.4f}, no filler lit {c['share_no_filler_lit']:.3f}, "
                          f"largest filler column {c['kappa_filler_max']:.6f}, replay identical {c['replay_identical']}"))
    else:
        lines.append(("Y-DEPTH", "FAILS", "a depth output is missing"))
        lines.append(("Y-DEPTHW", "FAILS", "a depth output is missing"))
    carry = ["FCXP0KSE"] + [a for a in ARMS[1:] if full(a)]
    open(os.path.join(D, "carry.txt"), "w").write("\n".join(carry) + "\n")
    print("\ncarried to the fresh seeds:", ", ".join(carry))
    report(lines)


def stage_b(D):
    carry = [l.strip() for l in open(os.path.join(D, "carry.txt")) if l.strip()]
    R, missing = load(os.path.join(D, "gate_b"), carry, FRESH)
    lines = [("Z-C0", "HOLDS" if not missing else "FAILS", f"{len(missing)} missing")]
    passes = table(R, carry, FRESH)
    ref = passes["FCXP0KSE"][0]
    for name, a in (("Z-LEN", "FCXP0KOE"), ("Z-LENW", "FCXP0KOEW"), ("Z-CUT0", "FCXP0KOE_C0"), ("Z-CUTW0", "FCXP0KOEW_C0"),
                    ("Z-REF0", "FCXP0KSE_C0")):
        if a not in carry:
            lines.append((name, "NOT CARRIED", "the arm did not pass stage A"))
            continue
        got, n = passes[a]
        ok = n == len(FRESH) and all(got[r] >= ref[r] for r in RUNGS)
        lines.append((name, "HOLDS" if ok else "FAILS", ", ".join(f"{r} {got[r]}/{n} against {ref[r]}" for r in RUNGS)))
        if a in ("FCXP0KOE", "FCXP0KOEW"):
            bad = keep_line(R, a, FRESH)
            lines.append(("Z-KEEP" if a == "FCXP0KOE" else "Z-KEEPW", "HOLDS" if not bad else "FAILS", "; ".join(bad)))
    report(lines)


if __name__ == "__main__":
    (stage_a if sys.argv[1] == "A" else stage_b)(sys.argv[2])
