"""11.269 as amended by 11.274 (the review): THE JUDGE of the pacemaker's K = 32 line, retested. Every line was fixed in
the two entries before any run; none is set here by looking at a result.

modes
  old LIST           T-C2: for every stored, judged run named in LIST, race_own.measure with the 11.215 family rule gives
                     the stored .pg.json race block exactly. Static; writes nothing. Last line "T-C2 HOLDS" or "T-C2 FAILS".
  teeth RUN ...      T-C4: the new clause fails on each run named (their .pgo.json, written by the driver).
  teeth_static RUN   T-C5: on one stored, TRAINED run with a stray, three changes made in memory each break the clause as
                     they must: a stray's key raised to 0.40 (LOW KEY fails); three late wins given to a stray (it returns
                     to the family and the bound falls under 0.80); a fifth of the evaluation's onsets won by a slot outside
                     the family (the bound falls under 0.80). Static; writes nothing. Last line "T-C5 HOLDS" or "T-C5 FAILS".
  lines D            the judge. Controls first; if one fails, no line is read.

THE GATE UNDER THE NEW MEASURE, on one arm's four runs (11.215's gate with one clause replaced):
  VALID, PG-OUT, PG-CAP: judge_pg.py's expressions, read from the .pgo.json (same inputs as the .pg.json);
  RACE-OWN on a run: race_own.py's bound at a gain lead of 3/20 is at least 0.80;
  LOW KEY on a run:  every stray is behind on the mean of its 200 margins (race_own.py's header);
  COUNT on a run:    the onsets without a right-class home are as many as under 11.215's family (no onset left the count);
  the gate holds iff every run is valid, PG-OUT and PG-CAP hold on every run, RACE-OWN holds on at least 3 of 4, and
  LOW KEY and COUNT hold on 4 of 4.
LINES
  T-EXACT   (a control line) the gate holds on the exact arm. If it fails, the retest says nothing about the pacemaker.
  T-K32     the gate holds on the pacemaker arm, and each pacemaker run's target accuracy is at least the larger of 0.90
            and the exact arm's on the same seed minus 0.05 (11.256's clause).
  PHYSICS   judge_c6s.py's audit passes on the eight runs; P-C3's count identities hold on the four pacemaker runs.
Reported without a line: 11.215's own table (judge_pg.py, unedited) on both arms; each stray; context homes inside a
target's 11.215 family and those kept as rivals; target races won by the slot that had just won the context.
usage: judge_1269.py old LIST | teeth RUN.json ... | teeth_static RUN.json | lines D"""
import json
import os
import subprocess
import sys

import numpy as np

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
BOUND_MIN, RACE_MIN = 0.80, 3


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
        print(f"{os.path.basename(run)}: the new bound is {b:.3f} (the clause asks {BOUND_MIN:.2f}): "
              f"{'fails, as it must' if b < BOUND_MIN else 'PASSES'}")
        ok &= b < BOUND_MIN
    print("T-C4 HOLDS" if ok else "T-C4 FAILS")
    return 0 if ok else 1


def teeth_static(run):
    base = RO.measure(run, "own", write=False)
    strays = base["families"]["strays"]
    print(f"{os.path.basename(run)} as stored: bound {base['race']['bound_at_gamma']:.3f}, LOW KEY {base['families']['low_key']}, "
          f"{len(strays)} strays")
    if not strays or base["race"]["bound_at_gamma"] < BOUND_MIN or base["families"]["low_key"] is not True:
        print("the stored run does not pass the clause with a stray: it cannot serve as the control")
        print("T-C5 FAILS")
        return 1
    js = json.load(open(run))
    d = np.load(run + ".trace.npz")
    pres, rows = d["pres"].astype(int), d["rows"].astype(int)
    t, x = strays[0]["target"], strays[0]["slot"]
    targets = sorted(int(v) for v in np.unique(pres[pres[:, 1] == 1][:, 2]))
    km = RO.key_matches(run, int(js["seed"]), int(js["K"]), targets)
    ok = True
    # (a) the stray's key raised to 0.40 on every presentation
    k2 = {k: v.copy() for k, v in km.items()}
    k2[t][:, x] = 0.40
    a = RO.measure(run, "own", override={"keys": k2})
    good = a["families"]["low_key"] is False
    ok &= good
    print(f"(a) slot {x}'s key on target {t} set to 0.40: LOW KEY {a['families']['low_key']}, bound "
          f"{a['race']['bound_at_gamma']:.3f}: {'fails, as it must' if good else 'STILL PASSES'}")
    # (b) three late wins on the target given to the stray: it must return to the family
    p2 = pres.copy()
    half = (int(pres[:, 0].max()) + 1) // 2
    idx = np.where((p2[:, 1] == 1) & (p2[:, 2] == t) & (p2[:, 0] >= half))[0][:3]
    p2[idx, 3] = x
    b = RO.measure(run, "own", override={"pres": p2, "keys": km})
    kept = any(e["slot"] == x and e["target"] == t for e in b["families"]["context_homes_kept_as_rivals"])
    good = kept and b["race"]["bound_at_gamma"] < BOUND_MIN
    ok &= good
    print(f"(b) three late wins on target {t} given to slot {x}: kept as a rival {kept}, bound "
          f"{b['race']['bound_at_gamma']:.3f}: {'fails, as it must' if good else 'STILL PASSES'}")
    # (c) a fifth of the evaluation's onsets won by a slot outside every family
    fam_slots = set(int(h) for h in np.unique(pres[pres[:, 1] == 1][:, 3]))
    outsider = next(int(h) for h in np.unique(pres[pres[:, 1] == 0][:, 3]) if int(h) not in fam_slots)
    r2 = rows.copy()
    r2[::5, 3] = outsider
    c = RO.measure(run, "own", override={"rows": r2, "keys": km})
    good = c["race"]["bound_at_gamma"] < BOUND_MIN
    ok &= good
    print(f"(c) every fifth evaluation onset won by slot {outsider} (outside every family): outside wins "
          f"{c['race']['outside_wins']} of {c['race']['counted_onsets']}, charge {c['race']['outside_charge']:.3f}, bound "
          f"{c['race']['bound_at_gamma']:.3f}: {'fails, as it must' if good else 'STILL PASSES'}")
    print("T-C5 HOLDS" if ok else "T-C5 FAILS")
    return 0 if ok else 1


def f3(x):
    return "n/a" if x is None else f"{x:.3f}"


def gate(kdir, tag, c6s_rc):
    """The gate under the new measure on one arm; prints its table; returns (holds, {seed: target}, counts)."""
    print("| run | valid | target | nulls | contexts | PG-OUT | max in use | PG-CAP | q | n_W | n_X | P(lead and neutral) | outside wins "
          "| charge u (worst unit) | not-behind charge | bound | RACE-OWN | strays: slot of target (wins, last win; key, mean margin; "
          "asked 0.1065) | LOW KEY | COUNT |")
    print("|---" * 20 + "|")
    n_race = n_low = n_count = 0
    ok_all, tg, info = True, {}, {"homes": 0, "kept": 0, "same_train": 0, "same_eval": 0}
    for s in SEEDS:
        run = f"{kdir}/{tag}_K32_{s}.json"
        o, pg = json.load(open(run + ".pgo.json")), json.load(open(run + ".pg.json"))
        r, fm = o["race"], o["families"]
        valid = bool(o["probe"]["one_respond_each"] and o["probe"]["max_answer_column"] <= 2.0 + 1e-9 and c6s_rc == 0)
        out_ok = bool(o["eval_target"] >= 0.90 and max(o["nulls"]) <= 0.40 and o["eval_context"] >= 0.95)
        cap_ok = bool(o["cap"]["never_full"])
        race_ok = bool(r["bound_at_gamma"] >= BOUND_MIN)
        low_ok = fm["low_key"] is True
        count_ok = r["onsets_without_right_home"] == pg["race"]["onsets_without_right_home"]
        n_race, n_low, n_count = n_race + race_ok, n_low + low_ok, n_count + count_ok
        ok_all &= valid and out_ok and cap_ok
        tg[s] = float(o["eval_target"])
        info["homes"] += fm["context_homes_in_11215_families"]
        info["kept"] += len(fm["context_homes_kept_as_rivals"])
        info["same_train"] += o["same_slot_as_preceding_context"]["training"]
        info["same_eval"] += o["same_slot_as_preceding_context"]["evaluation"]
        st = "; ".join(f"{e['slot']} of {e['target']} ({e['wins_on_target']}, {e['last_win_trial']}; {f3(e['key_match'])}, "
                       f"{f3(e['margin'])})" for e in fm["strays"]) or "none"
        print(f"| {o['run']} | {valid} | {o['eval_target']:.3f} | {o['nulls'][0]:.3f}, {o['nulls'][1]:.3f} | {o['eval_context']:.3f} "
              f"| {out_ok} | {o['cap']['max_in_use_training']} ({o['registers']}) | {cap_ok} | {r['q']:.3f} | {r['n_W']:.1f} "
              f"| {r['n_X']:.2f} | {r['p_lead']['0.15']:.3f} | {r['outside_wins']} of {r['counted_onsets']} "
              f"| {r['outside_charge']:.4f} ({r['outside_charge_worst_unit']:.4f}) | {r['not_behind_charge']:.4f} "
              f"| {r['bound_at_gamma']:.3f} | {race_ok} | {st} | {fm['low_key']} | {count_ok} |")
    holds = bool(ok_all and n_race >= RACE_MIN and n_low == len(SEEDS) and n_count == len(SEEDS))
    print(f"RACE-OWN on {n_race} of {len(SEEDS)} (asked {RACE_MIN}); LOW KEY on {n_low} of {len(SEEDS)} and COUNT on {n_count} of "
          f"{len(SEEDS)} (asked all); the gate under the new measure {'HOLDS' if holds else 'FAILS'}")
    return holds, tg, info


def lines(d):
    import judge_1256 as J  # the pacemaker test's judge, unedited: its P-C3 function only
    sm, kdir = f"{d}/smoke", f"{d}/runs_k32"
    print("11.269 as amended by 11.274, the pacemaker's K = 32 line retested: the judge")
    log = f"{d}/run_1269.log"
    last = [ln for ln in open(log).read().splitlines() if ln.strip()][-1] if os.path.exists(log) else ""
    if not last.endswith("11.269 done"):
        print("the driver's log does not end with its final line: NOT JUDGED")
        return 2
    base = json.load(open(CONFIG))
    ok = True
    print("CONTROLS")
    for f, want in (("tc0.txt", "T-C0 HOLDS"), ("tc3.txt", "T-C3 HOLDS"), ("tc2.txt", "T-C2 HOLDS"), ("tc5.txt", "T-C5 HOLDS"),
                    ("tc1.txt", "T-C1 HOLDS"), ("tc4.txt", "T-C4 HOLDS")):
        got = open(f"{sm}/{f}").read().strip().splitlines()[-1] if os.path.exists(f"{sm}/{f}") else "missing"
        ok &= got == want
        print(f"   {want.split()[0]}: {got}")
    for tag, _, keys in ARMS:
        for s in SEEDS:
            j = json.load(open(f"{kdir}/{tag}_K32_{s}.json"))
            o = json.load(open(f"{kdir}/{tag}_K32_{s}.json.pgo.json"))
            good = (j.get("extra") == dict(base, **keys) and int(j["seed"]) == s and int(j["K"]) == 32 and int(j["T"]) == 2
                    and int(j["per_combo"]) == 512 and o.get("family_rule") == "own" and o["families"].get("keys_read") is True)
            ok &= good
            if not good:
                print(f"   {tag}_K32_{s}: its arm, seed, K, T, budget or measure is not as preregistered: FAIL")
    print("   every run records its arm, seed, K 32, T 2, 512 per combination and the new measure with its keys read"
          if ok else "   A CONTROL FAILS")
    if not ok:
        print("A CONTROL FAILS: no line is read")
        return 1
    res, rc, target, info = {}, {}, {}, {}
    for tag, name, _ in ARMS:
        runs = [f"{kdir}/{tag}_K32_{s}.json" for s in SEEDS]
        a = subprocess.run([sys.executable, C6S] + runs, capture_output=True, text=True)
        rc[tag] = a.returncode
        print(f"\nTHE {name.upper()} ARM. Physics audit (judge_c6s.py) return code {a.returncode}.")
        p = subprocess.run([sys.executable, JPG, "--c6s", str(a.returncode)] + runs, capture_output=True, text=True)
        print("11.215's own table (judge_pg.py, unedited; reported, no line here):")
        print("\n".join("   " + x for x in p.stdout.splitlines()))
        print("The gate under the new measure (race_own.py):")
        res[tag], target[tag], info[tag] = gate(kdir, tag, a.returncode)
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
    print("\nReported, no line (four runs an arm; exact, then pacemaker):")
    print(f"   context homes inside a target's 11.215 family: {info['RE']['homes']}, {info['RP']['homes']} (11.267: 1 and 7 on seeds "
          f"1401 to 1404); of them kept as rivals by the new rule: {info['RE']['kept']}, {info['RP']['kept']}")
    print(f"   target races won by the slot that had just won the context, training: {info['RE']['same_train']}, "
          f"{info['RP']['same_train']}; evaluation: {info['RE']['same_eval']}, {info['RP']['same_eval']}")
    if not t_exact:
        print("THE RETEST SAYS NOTHING ABOUT THE PACEMAKER: the exact arm fails the gate under the new measure")
        return 1
    verdict = t_k32 and physics
    print("THE K = 32 LINE " + ("HOLDS under the pacemaker on fresh seeds, by the measure of 11.269 as amended by 11.274"
                               if verdict else "DOES NOT HOLD under the pacemaker"))
    return 0 if verdict else 1


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "old":
        sys.exit(old(sys.argv[2]))
    if mode == "teeth":
        sys.exit(teeth(sys.argv[2:]))
    if mode == "teeth_static":
        sys.exit(teeth_static(sys.argv[2]))
    if mode == "lines":
        sys.exit(lines(sys.argv[2].rstrip("/")))
    sys.exit(__doc__)
