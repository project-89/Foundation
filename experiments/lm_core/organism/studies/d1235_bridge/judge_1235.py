"""11.235: THE BRIDGE'S CONTROL B-C3 AND ITS LINES, as preregistered (written before any bridge run exists).
Arm: FCXP0KSE = FCXP0KS + "cycle": "exact" (the stage-2 arm on the uniform cycle with the cycle's own constants).

  judge_1235.py smoke D1235_DIR
      B-C3, on the driver's short runs: the as-built and the exact short runs both exist and carry the right cycle; the
      physics audit (judge_c6s.py) passes on all four; the K-world probe saw one respond per presentation on both and
      race_k32.py measured both; the soft answer bound holds on the exact run; and if the certificate ran on the
      as-built short run it also ran on the exact one. Exit status 0 only if all of that holds.

  judge_1235.py lines D1235_DIR [LADDER_RUNS_DIR] [D1233_RUNS_DIR] [PG_RUNS_DIR] [--dry]
      Nothing is judged on a part: with a file missing the script prints which and stops (status 1).
      Exact runs: BE32_{105,106}_t{0,1,2} (32 back to 256 per combination), the Gate's lives (FCXP0KSE, seeds 101-104),
      BE_K32_{1401..1404} (the K = 32 world, 512 per combination, traced). As built: L32_{105,106}_t{0,1,2} and
      HZ32_{105,106}_t3 (the ladder's folder), HZ32_{105,106}_t4 (11.233's folder), PG_K32_{1401..1404} (11.215 PG).
      Controls (read first): B-C1, B-C1b, B-C2, B-C3 (the driver's files) and every run's recorded cycle.
      VALID    every exact run is valid at 256 (judge_1214.valid).
      H-BOUND  on each exact run the largest answer column is at most 2 at every checkpoint and in the certificate,
               and the bound acted.
      B-LEARN  the six exact runs' mean accuracy is not below the ten as-built runs' mean by more than 0.08 at 96,
               0.03 at 160 and 0.03 at 256 (both arms hold the two seeds in equal numbers).
      B-HOLD   on each exact run, accuracy at 256 is at least its accuracy at 160 minus 0.03.
      B-GATE   the Gate's rungs R1-R5 pass on each of the four seeds (20 of 20 rung lines).
      B-K32    judge_pg.py's verdict on the four K = 32 runs (valid, PG-OUT and PG-CAP on every run, PG-RACE on at
               least 3 of 4), and each run's target accuracy is at least max(0.90, as built on that seed - 0.05).
      PHYSICS  judge_c6s.py's audit passes on the six 32-back runs, the four K = 32 runs and the four Gate lives.
      Described, no line: every curve, the paired differences by seed and path, hours, slots, memories per target,
      certified share. --dry: the cycle control is reported but does not stop the script (stand-ins only)."""
import json
import os
import re
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "d1213_law"), os.path.join(HERE, "..", "d1215_homeostasis")]
from judge_1214 import valid  # noqa: E402

LADDER = "/Users/parzival/workspace/foundation-runs/d1215/runs_ks"
D1233 = "/Users/parzival/workspace/foundation-runs/d1233/runs"
PG = "/Users/parzival/workspace/foundation-runs/d1215/runs_pg"
C6S = os.path.join(HERE, "..", "d1215_homeostasis", "judge_c6s.py")
JPG = os.path.join(HERE, "..", "d1215_k32", "judge_pg.py")
KAPPA, EPS = 2.0, 1e-9
SEEDS, PATHS, KSEEDS, GSEEDS = (105, 106), (0, 1, 2), (1401, 1402, 1403, 1404), (101, 102, 103, 104)
EXACT = [f"BE32_{s}_t{t}" for s in SEEDS for t in PATHS]
MARKS = [24, 48, 96, 160, 256]


def law(folder, name):
    return {int(c["P"]): c for c in json.load(open(f"{folder}/{name}.json.law.json"))["checkpoints"]}


def acc(ck):
    return float(ck["eval"]["target"])


def last_line(path):
    lines = [x for x in open(path).read().splitlines() if x.strip()] if os.path.exists(path) else []
    return lines[-1] if lines else ""


def cycle_of(path):
    return json.load(open(path)).get("extra", {}).get("cycle")


def c6s(paths):
    r = subprocess.run([sys.executable, C6S] + paths, capture_output=True, text=True)
    return r.returncode, r.stdout


def smoke(d):
    sm, ok = f"{d}/smoke", True
    names = ("S_new", "S_exact", "KS_new", "KS_exact")
    missing = [n for n in names if not os.path.exists(f"{sm}/{n}.json")]
    if missing:
        print("missing:", ", ".join(missing))
        print("B-C3 FAILS")
        return 1
    for n in names:
        want = "exact" if n.endswith("exact") else None
        got = cycle_of(f"{sm}/{n}.json")
        ok &= got == want
        print(f"{n}: recorded cycle {got} (expected {want}): {'ok' if got == want else 'FAIL'}")
    rc, text = c6s([f"{sm}/{n}.json" for n in names])
    ok &= rc == 0
    print(f"the physics audit on the four short runs: {'passes' if rc == 0 else 'FAILS'}")
    if rc:
        print(text[-1500:])
    for n in ("KS_new", "KS_exact"):
        pj, pg = f"{sm}/{n}.json.probe.json", f"{sm}/{n}.json.pg.json"
        one = os.path.exists(pj) and bool(json.load(open(pj))["one_respond_each"])
        good = one and os.path.exists(pg)
        ok &= good
        print(f"{n}: one respond per presentation {one}; measured by race_k32.py {os.path.exists(pg)}:"
              f" {'ok' if good else 'FAIL'}")
    cols = [c.get("max_answer_column") for c in law(sm, "S_exact").values()]
    good = all(c is not None and c <= KAPPA + EPS for c in cols)
    ok &= good
    print(f"S_exact: largest answer column {max(c for c in cols if c is not None):.3f} (bound 2): {'ok' if good else 'FAIL'}")
    cn, ce = (os.path.exists(f"{sm}/C_{k}.json.cert.json") for k in ("new", "exact"))
    if cn:
        ok &= ce
        print(f"the certificate ran on the as-built short run; on the exact one: {'yes' if ce else 'NO: FAIL'}")
    else:
        print("the certificate did not run on the as-built short run (too short): no control from it")
    print("B-C3", "HOLDS" if ok else "FAILS")
    return 0 if ok else 1


def controls(d, dry):
    sm, out, ok = f"{d}/smoke", [], True
    c1 = last_line(f"{sm}/bc1.txt") == "K-C1 HOLDS"
    t = open(f"{sm}/bc1b.txt").read()
    c1b = last_line(f"{sm}/bc1b.txt") == "K-C1 FAILS" and "organism C: DIFFERENT" in t
    c2 = last_line(f"{sm}/bc2.txt") == "B-C2 HOLDS"
    c3 = last_line(f"{sm}/bc3.txt") == "B-C3 HOLDS"
    out.append(f"B-C1 (this snapshot as built is the ladder's code, bit for bit): {'holds' if c1 else 'FAILS'}")
    out.append(f"B-C1b (the exact short run is not the as-built short run): {'holds' if c1b else 'FAILS'}")
    out.append(f"B-C2 (static: only the cycle's two constants and what they feed differ at birth): {'holds' if c2 else 'FAILS'}")
    out.append(f"B-C3 (the audit, the certificate and the K-world measures carry over to the exact cycle): {'holds' if c3 else 'FAILS'}")
    ok &= c1 and c1b and c2 and c3
    wrong = [n for n in EXACT if cycle_of(f"{d}/runs/{n}.json") != "exact"]
    wrong += [f"BE_K32_{s}" for s in KSEEDS if cycle_of(f"{d}/runs_k32/BE_K32_{s}.json") != "exact"]
    for s in GSEEDS:
        life = json.load(open(f"{d}/gate_e/FCXP0KSE_R64_W64_life_{s}.json"))
        if life["config"].get("cycle") != "exact":
            wrong.append(f"Gate life {s}")
    out.append("every bridge run records cycle 'exact': "
               + ("holds" if not wrong else "FAILS on " + ", ".join(wrong) + (" (dry: stand-ins, not stopped)" if dry else "")))
    if not dry:
        ok &= not wrong
    return ok, out


def gate_audit(d):
    """judge_c6s.audit_gate with this arm's file name: the forms, context_consistency 0.0 and the in-use clause."""
    import judge_c6s as C  # sets FCXP0KS's three extra forms on judge_c6k.PHYSICAL
    K, bad_all = C.K, []
    for s in GSEEDS:
        life = json.load(open(f"{d}/gate_e/FCXP0KSE_R64_W64_life_{s}.json"))
        cfg, ga = life["config"], life["routing"]["address"]
        bad = {k: cfg.get(k) for k, v in K.PHYSICAL.items() if not K.same(cfg.get(k), v)}
        if cfg.get("context_consistency", 0.0) != 0.0:
            bad["context_consistency"] = cfg.get("context_consistency")
        ok_in, why = K.in_use_ok(cfg, ga)
        print(f"   Gate life {s}: forms {'ok' if not bad else 'WRONG ' + str(bad)}; in use: {why}")
        if bad or not ok_in:
            bad_all.append(s)
    return bad_all


def needed(d, ladder, d1233, pg):
    old_l = [f"L32_{s}_t{t}" for s in SEEDS for t in PATHS] + [f"HZ32_{s}_t3" for s in SEEDS]
    new_a = [f"HZ32_{s}_t4" for s in SEEDS]
    need = [f"{d}/runs/{n}{e}" for n in EXACT for e in (".json", ".json.law.json", ".json.cert.json")]
    need += [f"{d}/runs_k32/BE_K32_{s}{e}" for s in KSEEDS for e in (".json", ".json.pg.json", ".json.probe.json")]
    need += [f"{d}/gate_e/FCXP0KSE_R64_W64_life_{s}.json" for s in GSEEDS] + [f"{d}/gate_e_score.txt"]
    need += [f"{d}/smoke/{x}.txt" for x in ("bc1", "bc1b", "bc2", "bc3")]
    need += [f"{ladder}/{n}{e}" for n in old_l for e in (".json", ".json.law.json", ".json.cert.json")]
    need += [f"{d1233}/{n}{e}" for n in new_a for e in (".json", ".json.law.json", ".json.cert.json")]
    need += [f"{pg}/PG_K32_{s}.json.pg.json" for s in KSEEDS]
    return old_l, new_a, [f for f in need if not os.path.exists(f)]


def lines(d, ladder, d1233, pg, dry):
    runs, kdir = f"{d}/runs", f"{d}/runs_k32"
    old_l, new_a, missing = needed(d, ladder, d1233, pg)
    if missing:
        print("not complete; missing:", ", ".join(missing[:12]), f"({len(missing)} files)")
        return 1
    ok_c, text = controls(d, dry)
    print("\n".join(text))
    if not ok_c:
        print("A control fails: the lines are not read.")
        return 1
    E = {n: law(runs, n) for n in EXACT}
    A = {n: law(ladder, n) for n in old_l}
    A.update({n: law(d1233, n) for n in new_a})
    res = {}
    # VALID
    val = {n: valid(E[n][256]) for n in EXACT}
    res["VALID"] = bool(all(v[0] for v in val.values()))
    print("VALID at 256: " + ", ".join(f"{n} {'ok' if v[0] else 'INVALID'} (slots {E[n][256]['in_use']}, nulls {v[1]:.3f})"
                                        for n, v in val.items()) + f": {'HOLDS' if res['VALID'] else 'FAILS'}")
    # H-BOUND
    bad = []
    for n in EXACT:
        cols = [c.get("max_answer_column") for c in E[n].values()]
        cert = json.load(open(f"{runs}/{n}.json.cert.json"))
        if any(c is None or c > KAPPA + EPS for c in cols) or not cert["bound"]["holds"] \
                or not E[n][256]["stats"].get("answer_gain_cut", 0) > 0:
            bad.append(n)
    res["H-BOUND"] = not bad
    print(f"H-BOUND: {'HOLDS' if not bad else 'FAILS on ' + ', '.join(bad)}")
    # B-LEARN
    print("B-LEARN (accuracy by checkpoint; the exact cycle's six against the as-built ten)")
    for n in EXACT + old_l + new_a:
        cks = E.get(n) or A[n]
        print(f"   {n}: " + "  ".join(f"{P} {acc(cks[P]):.3f}" for P in MARKS if P in cks))
    parts = []
    for P, tol in ((96, 0.08), (160, 0.03), (256, 0.03)):
        em = float(np.mean([acc(E[n][P]) for n in EXACT]))
        am = float(np.mean([acc(A[n][P]) for n in old_l + new_a]))
        parts.append(em >= am - tol)
        print(f"   at {P}: exact {em:.3f}, as built {am:.3f}, difference {em - am:+.3f} (asked at least {-tol:+.2f}):"
              f" {'ok' if parts[-1] else 'FAIL'}")
    res["B-LEARN"] = bool(all(parts))
    print(f"   B-LEARN {'HOLDS' if res['B-LEARN'] else 'FAILS'}")
    # B-HOLD
    drop = {n: acc(E[n][256]) - acc(E[n][160]) for n in EXACT}
    res["B-HOLD"] = bool(all(v >= -0.03 for v in drop.values()))
    print("B-HOLD (accuracy at 256 minus at 160, asked at least -0.03 on each run): "
          + ", ".join(f"{n} {v:+.3f}" for n, v in drop.items()) + f": {'HOLDS' if res['B-HOLD'] else 'FAILS'}")
    # B-GATE
    score = open(f"{d}/gate_e_score.txt").read()
    n_pass = len(re.findall(r"R[1-5]: 1/1 seeds pass -> PASSES", score))
    res["B-GATE"] = n_pass == 20
    print(f"B-GATE: {n_pass} of 20 rung lines pass (R1-R5 on seeds 101-104): {'HOLDS' if res['B-GATE'] else 'FAILS'}")
    for ln in score.splitlines():
        if re.search(r"R[1-6]: \d/1 seeds pass", ln):
            print("   " + ln.strip())
    # B-K32
    kruns = [f"{kdir}/BE_K32_{s}.json" for s in KSEEDS]
    rc_k, text_k = c6s(kruns)
    r = subprocess.run([sys.executable, JPG, "--c6s", str(rc_k)] + kruns, capture_output=True, text=True)
    print("B-K32 (the K = 32 world on the exact cycle; judge_pg.py's table, then each run against the arm as built)")
    print("\n".join("   " + x for x in r.stdout.splitlines()))
    floors = []
    for s in KSEEDS:
        e = float(json.load(open(f"{kdir}/BE_K32_{s}.json.pg.json"))["eval_target"])
        a = float(json.load(open(f"{pg}/PG_K32_{s}.json.pg.json"))["eval_target"])
        floors.append(e >= max(0.90, a - 0.05))
        print(f"   seed {s}: exact {e:.3f}, as built {a:.3f}, asked at least {max(0.90, a - 0.05):.3f}:"
              f" {'ok' if floors[-1] else 'FAIL'}")
    res["B-K32"] = bool(r.returncode == 0 and all(floors))
    print(f"   B-K32 {'HOLDS' if res['B-K32'] else 'FAILS'}")
    # PHYSICS
    rc_e, text_e = c6s([f"{runs}/{n}.json" for n in EXACT])
    print("PHYSICS (judge_c6s.py on the six 32-back runs and the four K = 32 runs; the Gate's lives by the same audit)")
    bad_gate = gate_audit(d)
    res["PHYSICS"] = bool(rc_e == 0 and rc_k == 0 and not bad_gate)
    print(f"   32-back runs {'pass' if rc_e == 0 else 'FAIL'}, K = 32 runs {'pass' if rc_k == 0 else 'FAIL'}, Gate lives"
          f" {'pass' if not bad_gate else 'FAIL on ' + str(bad_gate)}: {'PASSES' if res['PHYSICS'] else 'FAILS'}")
    for rc, text in ((rc_e, text_e), (rc_k, text_k)):
        if rc:
            print(text[-1500:])
    # described
    print("Described, no line")
    print("   paired by seed and noise path (the paths' noise is not the same noise once the cycle differs):")
    for s in SEEDS:
        for t in PATHS:
            e, a = E[f"BE32_{s}_t{t}"], A[f"L32_{s}_t{t}"]
            print(f"   seed {s} path {t}: " + "  ".join(f"{P} {acc(e[P]) - acc(a[P]):+.3f}" for P in MARKS))
    print("   (the certificate is measured at a run's end: 256 per combination, but 512 on the HZ32 runs)")
    for n in EXACT + old_l + new_a:
        folder = runs if n in EXACT else (d1233 if n in new_a else ladder)
        cks = E.get(n) or A[n]
        cert = json.load(open(f"{folder}/{n}.json.cert.json"))
        run = json.load(open(f"{folder}/{n}.json"))
        hours = float(cks[256].get("elapsed_run", run.get("seconds", float("nan")))) / 3600.0
        print(f"   {n}: slots in use {cks[256]['in_use']}, memories per target {cks[256].get('memories_per_target')},"
              f" certified share {cert['share_certified']:.3f}, hours to 256 {hours:.2f}")
    print("SUMMARY: " + ", ".join(f"{k} {'holds' if v else 'FAILS'}" for k, v in res.items()))
    if not dry:
        json.dump(res, open(f"{d}/judge_lines.json", "w"), indent=1)
    return 0


def main():
    args = [a for a in sys.argv[1:] if a != "--dry"]
    dry = "--dry" in sys.argv
    mode, d = args[:2]
    if mode == "smoke":
        return smoke(d)
    if mode == "lines":
        rest = args[2:] + [None] * 3
        return lines(d, rest[0] or LADDER, rest[1] or D1233, rest[2] or PG, dry)
    raise SystemExit("mode must be smoke or lines")


if __name__ == "__main__":
    sys.exit(main())
