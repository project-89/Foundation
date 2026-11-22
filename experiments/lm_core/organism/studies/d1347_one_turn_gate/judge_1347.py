"""11.347 judge, written BEFORE any run of the test exists. `lines` is run ONCE, after the driver's "11.347 done".
usage: judge_1347.py smoke D | lines D        (D = foundation-runs/d1347)
The arm PT64 is the pacemaker's Gate configuration (the one recorded in the stored lives of 11.267, d1256/gate_p)
plus exactly `one_turn`: true. The reference PM64 is that configuration, made again from this snapshot beside the
arm. The Gate's rungs are scored by the Gate's own `--score`, as 11.256 scored them (the driver writes its output).
smoke   G-C3: the arm's short Gate on seed 105 (4 presentations a cue, 2 evaluation presentations; life and
        controls) completed and was scored; the life records one_turn and its turn's counts hold. No rung is read.
lines   Controls.
        G-C0  every arm record carries the stored configuration plus exactly one_turn true, and every reference
              record the stored configuration; all with the Gate's own presentation counts and seeds 101 to 104.
        G-C1  the reference made again is the stored record of 11.267 field for field, on the four lives and the
              four controls (same_gate.py; only "seconds" is left out).
        G-C2  the comparison says "same" of a stored life against itself and "different" of the pacemaker's stored
              life against the exact cycle's stored life of the same seed; and (11.348) "different" of a stored life
              against a copy of itself with one nested number moved by its last digit, and against a copy with one
              nested key removed.
        G-C3  the smoke's verdict.
        G-C4  the turn's counts on every life of both arms (turn_counts below); 11.348 adds that each report is its
              own life's (the presentations, the filing's counts and the turn's counters of the life's record).
        G-END (11.348) the driver's log ends "11.347 done" and every stored reference file has at the end the
              SHA-256 written down at the start.
        If a control fails no line is read.
        G-RUNGS    the arm passes the rungs R1 to R5 on each of seeds 101 to 104 (20 of 20 rung lines).
        G-PHYSICS  the physics audit of the Gate's lives (11.256's gate_audit: the forms, context_consistency 0.0
                   and the in-use clause) passes on the arm's four lives.
        G-OBSERVE  (11.348) on each seed the arm's chain_in_life_hop, the one number of a life that reads what the
                   chain's teaching phase (`observe`) wrote, is at least the reference's less 0.05.
        Printed, no line: the rungs and the lives' numbers of both arms; cycles, cuts, the windows during which the
        clock stood still (in all, by label, per 1,000 presentations, per 1,000 learning presentations, and the
        held windows' share of all steps), the turn's counters; wall time."""
import copy
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STUDIES = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(STUDIES, "d1215_homeostasis"))
import same_gate  # noqa: E402

W = "/Users/parzival/workspace/foundation-runs"
STORED = f"{W}/d1256/gate_p"                    # the pacemaker's Gate lives and controls of 11.267
EXACT = f"{W}/d1235/gate_e"                     # the exact cycle's (the bridge's), for G-C2
SEEDS = (101, 102, 103, 104)
ARM, REF, UNITS = "PT64", "PM64", 64
PER_CUE, EVAL_REPS = 96, 24                     # the Gate's own counts, as the stored records hold them
DELAY_STEPS = 4000                              # a life has two delays of 2,000 steps outside any cycle (gate.py)
HOP = 0.05                                      # G-OBSERVE's tolerance (11.348)


def record(folder, name, part, seed):
    return f"{folder}/{name}_R64_W64_{part}_{seed}.json"


def turn_counts(path, one_turn, out, label, rec):
    """The turn's counts on one life (its turn report; `rec` the life's record). Appends a line to `out`; returns True
    if every one holds."""
    j = json.load(open(path))
    rep, tn = j["report"], j["turn"]
    if rep is None:
        out.append(f"   {label}: no pacemaker report: FAIL")
        return False
    ln = lambda k: int(rep["lengths"].get(k, {}).get("n", 0))          # noqa: E731
    hd = lambda k: int(rep["held"].get(k, 0))                          # noqa: E731
    windows = sum(v["n"] * v["mean"] for k, v in rep["lengths"].items() if k != "cycle" and "recorded end" not in k)
    held = sum(v * j["as_built"][k.split(",")[0]] for k, v in rep["held"].items())
    timed = sum(ln(f"{w}, extra") for w in ("gap", "race", "tune", "learn"))
    age = j["elapsed"] / j["dt"]
    a, lk = rec["routing"]["address"], rec["routing"]["leak"]
    own = (ln("gap") == lk["train"]["reads"] + lk["eval"]["reads"] and all(j["stats"][k] == a.get(k, 0) for k in j["stats"])
           and all(v == a.get(k, 0) for k, v in tn.items()))
    checks = [("the report is this life's (presentations, the filing's counts, the turn's counters)", own),
              (f"one_turn {one_turn}, cycle exact, pacemaker {UNITS} with noise",
               j["one_turn"] is one_turn and j["cycle"] == "exact" and rep["units"] == UNITS and rep["noise"] is True),
              ("cycles + cuts = presentations (own gaps timed)", rep["cycles"] + rep["cut"] == ln("gap")),
              ("no cycle open at the end", j["position"] == 6),
              ("turn_cut = the pacemaker's cuts" if one_turn else "turn_cut 0", tn["turn_cut"] == (rep["cut"] if one_turn else 0)),
              ("turn_extra = further windows timed", tn["turn_extra"] == timed),
              ("turn_over = windows held" if one_turn else "turn_over 0", tn["turn_over"] == (sum(rep["held"].values()) if one_turn else 0)),
              ("turn_fills = fill windows", tn["turn_fills"] == ln("fill")),
              ("further gaps = further races", ln("gap, extra") + hd("gap, extra") + hd("gap") == ln("race, extra") + hd("race, extra") + hd("race")),
              ("age in steps = windows timed + held + the two delays", abs(age - (windows + held + DELAY_STEPS)) < 0.5)]
    out.append(f"   {label}: presentations {ln('gap')}, cycles {rep['cycles']}, cut {rep['cut']}, floored {rep['floored']}, turn {tn}, "
               f"held {rep['held']}: " + "; ".join(f"{k} {'ok' if v else 'FAIL'}" for k, v in checks))
    return all(v for _, v in checks)


def clock(path):
    """(presentations, cycles, cuts, held windows, held by label, held as-built steps, age in steps, turn counters).
    The presentations are the life's organism's own: learning and evaluation."""
    j = json.load(open(path))
    rep = j["report"]
    held = sum(v * j["as_built"][k.split(",")[0]] for k, v in rep["held"].items())
    return (int(rep["lengths"]["gap"]["n"]), rep["cycles"], rep["cut"], sum(rep["held"].values()), dict(rep["held"]), held,
            j["elapsed"] / j["dt"], j["turn"])


def smoke(d):
    sm = f"{d}/smoke"
    g = f"{sm}/gate_smoke"
    files = [record(g, ARM, "life", 105), record(g, ARM, "controls", 105), record(g, ARM, "life", 105) + ".final.pkl",
             f"{g}/reports/{ARM}_life_105.turn.json", f"{g}/reports/{ARM}_life_105.pm.json", f"{sm}/gate_smoke_score.txt"]
    absent = [f for f in files if not os.path.exists(f)]
    rc = open(f"{sm}/gate_smoke.rc").read().strip() if os.path.exists(f"{sm}/gate_smoke.rc") else None
    print(f"the arm's short Gate on seed 105 completed with its life, its controls, its organism, its reports and its score "
          f"(missing: {[os.path.basename(f) for f in absent] or 'none'}); return codes: {rc!r} (asked 'life 0 controls 0 score 0')")
    if absent or rc != "life 0 controls 0 score 0":
        print("G-C3 FAILS")
        return 1
    life = json.load(open(files[0]))
    good = (life["config"].get("one_turn") is True and life["config"].get("pacemaker") == UNITS and life["config"].get("cycle") == "exact"
            and life["per_cue"] == 4 and life["eval_reps"] == 2 and life["seed"] == 105)
    print(f"   one_turn {life['config'].get('one_turn')}, cycle {life['config'].get('cycle')}, pacemaker {life['config'].get('pacemaker')}, "
          f"{life['per_cue']} presentations a cue, {life['eval_reps']} evaluation presentations, seed {life['seed']}: {'ok' if good else 'FAIL'}")
    out = []
    ok = good and turn_counts(files[3], True, out, "the smoke's life", life)
    print("\n".join(out))
    print("G-C3", "HOLDS" if ok else "FAILS")
    return 0 if ok else 1


def gate_audit(folder, name):
    """11.256's gate_audit (judge_1256.py) on another folder and arm name: the forms, context_consistency 0.0 and the
    in-use clause, by judge_c6s's own tables. Returns the seeds that fail."""
    import judge_c6s as C  # sets FCXP0KS's three extra forms on judge_c6k.PHYSICAL
    K, bad_all = C.K, []
    for s in SEEDS:
        life = json.load(open(record(folder, name, "life", s)))
        cfg, ga = life["config"], life["routing"]["address"]
        bad = {k: cfg.get(k) for k, v in K.PHYSICAL.items() if not K.same(cfg.get(k), v)}
        if cfg.get("context_consistency", 0.0) != 0.0:
            bad["context_consistency"] = cfg.get("context_consistency")
        ok_in, why = K.in_use_ok(cfg, ga)
        print(f"   {name} life {s}: forms {'ok' if not bad else 'WRONG ' + str(bad)}; in use: {why}")
        if bad or not ok_in:
            bad_all.append(s)
    return bad_all


def rung_lines(text, name):
    """The score file's blocks, one a seed: {seed: {rung: passed}} for the rungs the Gate printed."""
    got = {}
    for block in re.split(r"^== " + name + r" (\d+)$", text, flags=re.M)[1:]:
        if block.strip().isdigit():
            seed = int(block)
            continue
        got[seed] = {m.group(1): m.group(2) == "1/1" for m in re.finditer(r"^\s+(R\d\w*|A12|G\d): (\d/1) seeds pass", block, flags=re.M)}
    return got


def lines(d):
    t, r, sm = f"{d}/gate_t", f"{d}/gate_ref", f"{d}/smoke"
    need = ([record(f, n, p, s) for f, n in ((t, ARM), (r, REF), (STORED, REF)) for p in ("life", "controls") for s in SEEDS]
            + [f"{f}/reports/{n}_life_{s}.{e}.json" for f, n in ((t, ARM), (r, REF)) for s in SEEDS for e in ("turn", "pm")]
            + [f"{d}/gate_t_score.txt", f"{d}/gate_ref_score.txt", f"{sm}/gc3.txt", record(EXACT, "FCXP0KSE", "life", 101)])
    missing = [f for f in need if not os.path.exists(f)]
    if missing:
        print("not complete; missing:", ", ".join(os.path.basename(f) for f in missing[:12]), f"({len(missing)} files)")
        return 1
    ok = True
    # G-C0
    stored = [json.load(open(record(STORED, REF, p, s))) for s in SEEDS for p in ("life", "controls")]
    base = stored[0]["config"]
    c0 = all(x["config"] == base and x["per_cue"] == PER_CUE and x["eval_reps"] == EVAL_REPS for x in stored) and "one_turn" not in base
    for f, n, want in ((t, ARM, dict(base, one_turn=True)), (r, REF, base)):
        for s in SEEDS:
            for p in ("life", "controls"):
                x = json.load(open(record(f, n, p, s)))
                c0 &= (x["config"] == want and x["name"] == n and x["seed"] == s and x["part"] == p
                       and x["per_cue"] == PER_CUE and x["eval_reps"] == EVAL_REPS)
    print(f"G-C0 (the arm is the stored configuration plus exactly one_turn true; the reference is the stored configuration; "
          f"{PER_CUE} presentations a cue, {EVAL_REPS} evaluation presentations, seeds {SEEDS[0]} to {SEEDS[-1]}): {'holds' if c0 else 'FAILS'}")
    ok &= c0
    # G-C1
    print("G-C1 (the reference made again is the stored record of 11.267, field for field):")
    c1 = True
    for s in SEEDS:
        for p in ("life", "controls"):
            a, b = json.load(open(record(STORED, REF, p, s))), json.load(open(record(r, REF, p, s)))
            for k in same_gate.LEFT_OUT:
                a.pop(k, None)
                b.pop(k, None)
            found = []
            same_gate.differences(a, b, "", found)
            c1 &= not found
            print(f"   {p} {s}: {'same' if not found else 'DIFFERENT: ' + '; '.join(found[:4])}")
    print(f"   G-C1 {'holds' if c1 else 'FAILS'}")
    ok &= c1
    # G-C2
    a = json.load(open(record(STORED, REF, "life", 101)))
    b = json.load(open(record(EXACT, "FCXP0KSE", "life", 101)))
    f1, f2 = [], []
    same_gate.differences(a, json.load(open(record(STORED, REF, "life", 101))), "", f1)
    same_gate.differences(a, b, "", f2)
    digit, less, f3, f4 = copy.deepcopy(a), copy.deepcopy(a), [], []
    digit["routing"]["leak"]["train"]["own_mean"] = math.nextafter(a["routing"]["leak"]["train"]["own_mean"], math.inf)
    del less["routing"]["address"]["avoid_writes"]
    same_gate.differences(a, digit, "", f3)
    same_gate.differences(a, less, "", f4)
    c2 = not f1 and bool(f2) and len(f3) == 1 and len(f4) == 1
    print(f"G-C2 (the comparison: a stored life against itself {'same' if not f1 else 'DIFFERENT'}; the pacemaker's stored life against "
          f"the exact cycle's {'different' if f2 else 'SAME'}; against itself with one nested number moved by its last digit "
          f"{'different' if f3 else 'SAME'}; against itself with one nested key removed {'different' if f4 else 'SAME'}): "
          f"{'holds' if c2 else 'FAILS'}")
    ok &= c2
    # G-C3
    c3 = open(f"{sm}/gc3.txt").read().strip().splitlines()[-1] == "G-C3 HOLDS"
    print(f"G-C3 (the arm's short Gate on seed 105): {'holds' if c3 else 'FAILS'}")
    ok &= c3
    # G-C4
    print("G-C4 (the turn's counts on every life):")
    c4 = []
    for f, n, one in ((t, ARM, True), (r, REF, False)):
        for s in SEEDS:
            ok &= bool(turn_counts(f"{f}/reports/{n}_life_{s}.turn.json", one, c4, f"{n} {s}", json.load(open(record(f, n, "life", s)))))
    print("\n".join(c4))
    log = [x for x in open(f"{d}/run_1347.log").read().splitlines() if x.strip()] if os.path.exists(f"{d}/run_1347.log") else []
    sha = open(f"{sm}/ref_sha256_end.txt").read().split("\n") if os.path.exists(f"{sm}/ref_sha256_end.txt") else []
    sha = [x for x in sha if x.strip()]
    end = bool(log) and log[-1].endswith(" 11.347 done") and len(sha) == 12 and all(x.endswith(": OK") for x in sha)
    print(f"G-END (the driver's log ends '11.347 done'; the {len(sha)} stored reference files unchanged): {'holds' if end else 'FAILS'}")
    ok &= end
    print("controls:", "HOLD" if ok else "a control FAILS: no line is read")
    if not ok:
        return 1
    # the lines
    res = {}
    arm, ref = rung_lines(open(f"{d}/gate_t_score.txt").read(), ARM), rung_lines(open(f"{d}/gate_ref_score.txt").read(), REF)
    n_pass = sum(bool(arm.get(s, {}).get(f"R{k}")) for s in SEEDS for k in range(1, 6))
    res["G-RUNGS"] = n_pass == 20 and all(len([k for k in arm.get(s, {}) if k in ("R1", "R2", "R3", "R4", "R5")]) == 5 for s in SEEDS)
    print(f"G-RUNGS: {n_pass} of 20 rung lines pass on the arm (R1 to R5 on seeds 101 to 104): {'HOLDS' if res['G-RUNGS'] else 'FAILS'}")
    print("   rungs as the Gate scores them (no line beyond R1 to R5):")
    for s in SEEDS:
        fmt = lambda g: " ".join(f"{k} {'pass' if v else 'FAIL'}" for k, v in sorted(g.get(s, {}).items()))   # noqa: E731
        print(f"   {s}: {ARM} {fmt(arm)}   |   {REF} {fmt(ref)}")
    print("G-PHYSICS (11.256's audit of the Gate's lives, on the arm):")
    bad = gate_audit(t, ARM)
    res["G-PHYSICS"] = not bad
    print(f"   {'PASSES' if not bad else 'FAILS on ' + str(bad)}")
    hop = {s: tuple(json.load(open(record(f, n, "life", s)))["chain_in_life_hop"] for f, n in ((t, ARM), (r, REF))) for s in SEEDS}
    res["G-OBSERVE"] = all(x >= y - HOP for x, y in hop.values())
    print("G-OBSERVE (chain_in_life_hop, the arm's and the reference's; asked: the arm's at least the reference's less "
          f"{HOP}): " + ", ".join(f"{s} {x:.3f} and {y:.3f}" for s, (x, y) in hop.items()) + f": {'HOLDS' if res['G-OBSERVE'] else 'FAILS'}")
    # printed, no line
    print("the lives' numbers (no line): A after A, after restart, reset control; B after B; A after B; the revised rule, the"
          " others' worst drop, the revised rule after restart; chain in life, direct, by the hop, and o; training success A, B")
    for f, n in ((t, ARM), (r, REF)):
        for s in SEEDS:
            x = json.load(open(record(f, n, "life", s)))
            v = x["revision"]
            print(f"   {n} {s}: A {x['A_after_A']:.3f}, restart {x['A_after_restart']:.3f}, reset {x['A_reset_control']:.3f}; B {x['B_after_B']:.3f}; "
                  f"A after B {x['A_after_B']:.3f}; revised {v['new_rule']:.3f}, worst drop {v['worst_drop']:.3f}, after restart "
                  f"{v['new_rule_after_restart']:.3f}; chain {x['chain_in_life']:.3f}, hop {x['chain_in_life_hop']:.3f}, o {x['chain_in_life_o']:.3f}; "
                  f"training {x['train_success_A']:.3f}, {x['train_success_B']:.3f}; homes {x['routing']['allocated']}; {x['seconds']:.0f} s")
    print("the clock (no line): presentations, cycles, cuts; windows during which the clock stood still, in all, by label, per 1,000"
          " presentations and per 1,000 learning presentations; the held windows' share of all steps; the turn's counters")
    for f, n in ((t, ARM), (r, REF)):
        for s in SEEDS:
            pres, cyc, cut, hw, by, hs, age, tn = clock(f"{f}/reports/{n}_life_{s}.turn.json")
            learn = json.load(open(record(f, n, "life", s)))["routing"]["leak"]["train"]["reads"]
            print(f"   {n} {s}: presentations {pres} ({learn} learning), cycles {cyc}, cuts {cut}; held {hw} {by}, {1e3 * hw / pres:.2f} per 1,000 "
                  f"presentations, {1e3 * hw / learn:.2f} per 1,000 learning presentations, {1e2 * hs / age:.3f}% of the steps; turn {tn}")
    print("verdicts: " + "; ".join(f"{k} {'HOLDS' if v else 'FAILS'}" for k, v in res.items()))
    if all(res.values()):
        print("The test HOLDS: every control and the three lines hold.")
    else:
        print("The test does NOT hold: " + ", ".join(k for k, v in res.items() if not v) + " fails.")
    return 0


if __name__ == "__main__":
    mode, d = sys.argv[1], sys.argv[2]
    sys.exit(smoke(d) if mode == "smoke" else lines(d))
