"""11.269 (DESIGN 11.269): THE JUDGE of the pacemaker's K = 32 line, retested. Every line was fixed in the entry before
any run; none is set here by looking at a result.

modes
  old LIST        T-C2: for every stored, judged run named in LIST, race_own.measure with the 11.215 family rule gives the
                  stored .pg.json race block exactly. Static; writes nothing. Last line "T-C2 HOLDS" or "T-C2 FAILS".
  teeth RUN ...   T-C4: the new clause fails on each run named (their .pgo.json, written by the driver). Last line
                  "T-C4 HOLDS" or "T-C4 FAILS".
  lines D         the judge. Controls first; if one fails, no line is read.

THE GATE UNDER THE NEW MEASURE, on one arm's four runs (11.215's gate with one clause replaced):
  VALID, PG-OUT, PG-CAP: judge_pg.py's expressions, read from the .pgo.json (same inputs as the .pg.json);
  RACE-OWN on a run: race_own.py's bound at a gain lead of 3/20 is at least 0.80 AND LOW KEY holds (every slot it
                     excluded from a family is, even at full gain, behind the weakest counted home of that target at
                     neutral gain by the certificate's drive lead; race_own.py's header);
  the gate holds iff every run is valid, PG-OUT and PG-CAP hold on every run, and RACE-OWN holds on at least 3 of 4.
LINES
  T-EXACT   (a control line) the gate holds on the exact arm. If it fails, the retest says nothing about the pacemaker.
  T-K32     the gate holds on the pacemaker arm, and each pacemaker run's target accuracy is at least the larger of 0.90
            and the exact arm's on the same seed minus 0.05 (11.256's clause).
  PHYSICS   judge_c6s.py's audit passes on the eight runs; P-C3's count identities hold on the four pacemaker runs.
Reported without a line: 11.215's own table (judge_pg.py, unedited) on both arms; the excluded slots and their key
matches; the context homes inside a target's 11.215 family, by arm.
usage: judge_1269.py old LIST | teeth RUN.json ... | lines D"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STUDIES = os.path.join(HERE, "..")
sys.path[:0] = [HERE, os.path.join(STUDIES, "d1256_pacemaker_test")]
import race_own as RO  # noqa: E402

C6S = os.path.join(STUDIES, "d1215_homeostasis", "judge_c6s.py")
JPG = os.path.join(STUDIES, "d1215_k32", "judge_pg.py")
CONFIG = "/Users/parzival/workspace/foundation-runs/d1215/fcxp0ks_r128.json"
SEEDS = (1901, 1902, 1903, 1904)
ARMS = (("RE", "exact cycle", {"cycle": "exact"}), ("RP", "pacemaker", {"cycle": "exact", "pacemaker": 64}))
RACE_KEYS = ("q", "n_W", "p_lead", "bound", "bound_at_gamma", "onsets", "onsets_without_right_home", "family_price",
             "right_class_wins")


def old(listing):
    runs = [ln.strip() for ln in open(listing) if ln.strip() and not ln.startswith("#")]
    bad = 0
    for run in runs:
        a, b = RO.measure(run, "old", with_keys=False)["race"], json.load(open(run + ".pg.json"))["race"]
        same = all(a[k] == b[k] for k in RACE_KEYS)
        bad += not same
        print(f"{run}: {'the stored race block, exactly' if same else 'DIFFERENT'}")
    print(f"{len(runs)} stored runs, {bad} different")
    print("T-C2 HOLDS" if runs and not bad else "T-C2 FAILS")
    return 0 if runs and not bad else 1


def teeth(runs):
    ok = bool(runs)
    for run in runs:
        b = json.load(open(run + ".pgo.json"))["race"]["bound_at_gamma"]
        print(f"{os.path.basename(run)}: the new bound is {b:.3f} (the clause asks 0.80): {'fails, as it must' if b < 0.80 else 'PASSES'}")
        ok &= b < 0.80
    print("T-C4 HOLDS" if ok else "T-C4 FAILS")
    return 0 if ok else 1


def gate(kdir, tag, c6s_rc):
    """The gate under the new measure on one arm; prints its table; returns (holds, {seed: target}, context homes)."""
    print("| run | valid | target | nulls | contexts | PG-OUT | max in use | PG-CAP | q | n_W | P(lead>=3/20) | outside wins "
          "| charge | bound | excluded slots (key match, margin; asked 0.1065) | LOW KEY | RACE-OWN |")
    print("|---" * 17 + "|")
    n_race, ok_all, tg, homes = 0, True, {}, 0
    for s in SEEDS:
        o = json.load(open(f"{kdir}/{tag}_K32_{s}.json.pgo.json"))
        r, fm = o["race"], o["families"]
        valid = bool(o["probe"]["one_respond_each"] and o["probe"]["max_answer_column"] <= 2.0 + 1e-9 and c6s_rc == 0)
        out_ok = bool(o["eval_target"] >= 0.90 and max(o["nulls"]) <= 0.40 and o["eval_context"] >= 0.95)
        cap_ok = bool(o["cap"]["never_full"])
        race_ok = bool(r["bound_at_gamma"] >= 0.80 and fm["low_key"] is True)
        n_race += race_ok
        ok_all &= valid and out_ok and cap_ok
        tg[s] = float(o["eval_target"])
        homes += len(fm["excluded"])
        ex = ", ".join(f"{e['slot']} of {e['target']} ({e['key_match']:.3f}, margin {e['margin']:.3f})" for e in fm["excluded"]) or "none"
        print(f"| {o['run']} | {valid} | {o['eval_target']:.3f} | {o['nulls'][0]:.3f}, {o['nulls'][1]:.3f} | {o['eval_context']:.3f} "
              f"| {out_ok} | {o['cap']['max_in_use_training']} ({o['registers']}) | {cap_ok} | {r['q']:.3f} | {r['n_W']:.1f} "
              f"| {r['p_lead']['0.15']:.3f} | {r['outside_wins']} of {r['counted_onsets']} | {r['outside_charge']:.4f} "
              f"| {r['bound_at_gamma']:.3f} | {ex} | {fm['low_key']} | {race_ok} |")
    holds = bool(ok_all and n_race >= 3)
    print(f"RACE-OWN on {n_race} of {len(SEEDS)}; the gate under the new measure {'HOLDS' if holds else 'FAILS'}")
    return holds, tg, homes


def lines(d):
    import judge_1256 as J  # the pacemaker test's judge, unedited: its P-C3 function only
    sm, kdir = f"{d}/smoke", f"{d}/runs_k32"
    print("11.269, the pacemaker's K = 32 line retested: the judge")
    if not os.path.exists(f"{d}/run_1269.log") or "11.269 done" not in open(f"{d}/run_1269.log").read():
        print("the driver's log has no final line: NOT JUDGED")
        return 2
    base = json.load(open(CONFIG))
    ok = True
    print("CONTROLS")
    for f, want in (("tc0.txt", "T-C0 HOLDS"), ("tc3.txt", "T-C3 HOLDS"), ("tc2.txt", "T-C2 HOLDS"), ("tc1.txt", "T-C1 HOLDS"),
                    ("tc4.txt", "T-C4 HOLDS")):
        got = open(f"{sm}/{f}").read().strip().splitlines()[-1] if os.path.exists(f"{sm}/{f}") else "missing"
        ok &= got == want
        print(f"   {want.split()[0]}: {got}")
    for tag, _, keys in ARMS:
        for s in SEEDS:
            j = json.load(open(f"{kdir}/{tag}_K32_{s}.json"))
            good = (j.get("extra") == dict(base, **keys) and int(j["seed"]) == s and int(j["K"]) == 32
                    and int(j["per_combo"]) == 512)
            ok &= good
            if not good:
                print(f"   {tag}_K32_{s}: its arm, seed, K or budget is not as preregistered: FAIL")
    print("   every run records its arm, seed, K 32 and 512 per combination" if ok else "   A CONTROL FAILS")
    if not ok:
        print("A CONTROL FAILS: no line is read")
        return 1
    res, rc, target, homes = {}, {}, {}, {}
    for tag, name, _ in ARMS:
        runs = [f"{kdir}/{tag}_K32_{s}.json" for s in SEEDS]
        a = subprocess.run([sys.executable, C6S] + runs, capture_output=True, text=True)
        rc[tag] = a.returncode
        print(f"\nTHE {name.upper()} ARM. Physics audit (judge_c6s.py) return code {a.returncode}.")
        p = subprocess.run([sys.executable, JPG, "--c6s", str(a.returncode)] + runs, capture_output=True, text=True)
        print("11.215's own table (judge_pg.py, unedited; reported, no line here):")
        print("\n".join("   " + x for x in p.stdout.splitlines()))
        print("The gate under the new measure (race_own.py):")
        res[tag], target[tag], homes[tag] = gate(kdir, tag, a.returncode)
    out, pc3 = [], True
    for s in SEEDS:
        pc3 &= J.pc3(f"{kdir}/RP_K32_{s}.pm.json", False, out)
    print("\nP-C3's count identities on the four pacemaker runs:")
    print("\n".join(out))
    floors = []
    print("\nEach pacemaker run against the exact arm on the same seed:")
    for s in SEEDS:
        floors.append(target["RP"][s] >= max(0.90, target["RE"][s] - 0.05))
        print(f"   seed {s}: pacemaker {target['RP'][s]:.3f}, exact {target['RE'][s]:.3f}, asked at least "
              f"{max(0.90, target['RE'][s] - 0.05):.3f}: {'ok' if floors[-1] else 'FAIL'}")
    t_exact, t_k32 = res["RE"], bool(res["RP"] and all(floors))
    physics = bool(rc["RE"] == 0 and rc["RP"] == 0 and pc3)
    print("\nLINES")
    print(f"   T-EXACT (control line) {'HOLDS' if t_exact else 'FAILS'}")
    print(f"   T-K32 {'HOLDS' if t_k32 else 'FAILS'}")
    print(f"   PHYSICS {'HOLDS' if physics else 'FAILS'}")
    print(f"\nReported, no line: context homes inside a target's 11.215 family, four runs an arm: exact {homes['RE']}, "
          f"pacemaker {homes['RP']} (11.267: 1 and 7 on seeds 1401 to 1404).")
    if not t_exact:
        print("THE RETEST SAYS NOTHING ABOUT THE PACEMAKER: the exact arm fails the gate under the new measure")
        return 1
    verdict = t_k32 and physics
    print("THE K = 32 LINE " + ("HOLDS under the pacemaker on fresh seeds, by the measure of 11.269" if verdict
                               else "DOES NOT HOLD under the pacemaker"))
    return 0 if verdict else 1


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "old":
        sys.exit(old(sys.argv[2]))
    if mode == "teeth":
        sys.exit(teeth(sys.argv[2:]))
    if mode == "lines":
        sys.exit(lines(sys.argv[2].rstrip("/")))
    sys.exit(__doc__)
