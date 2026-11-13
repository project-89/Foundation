"""11.256: THE PACEMAKER TEST'S CONTROLS AND LINES, as preregistered (written before any run of the arm exists).
Arm: PM64 = FCXP0KSE (FCXP0KS on cycle "exact") + "pacemaker": 64; its twin is PM64 + "pacemaker_noise": false.
Derived from judge_1235.py (the bridge's judge) with the arm changed, the reference side changed (the ten as-built runs
-> the bridge's six exact runs, four K = 32 runs and Gate, in d1235) and the controls of 11.256 in place of the bridge's.

  judge_1256.py smoke D1256_DIR
      P-C3 (the pacemaker's counts) on S_twin, S_pm and S32_pm, then P-C4 (the instruments carry over), on the driver's
      short runs. Prints a line "P-C3 HOLDS" or "P-C3 FAILS", then the P-C4 checks, and as its last line "P-C4 HOLDS" or
      "P-C4 FAILS" (the driver reads both). Exit status 0 only if both hold.
        P-C3  from the pacemaker's own report in each trained organism (NAME.pm.json, written by pm_report.py): the
              number of gap windows it timed equals the cycles completed plus the cycles cut, plus one if a cycle is
              open at the end; with the noise off (S_twin) every realized window length equals its as-built length.
              On S_twin, held and cut are printed beside the run's own counts of extra windows.
        P-C4  S32_pm completed with its checkpoint and its trained organism, and recorded 32 back (no
              certificate: none is measured on pacemaker organisms in this test); the physics
              audit (judge_c6s.py) passes on E_new, S_pm, KS_exact and KS_pm; the traced probe saw one response per
              presentation on KS_pm and race_k32.py measured it; S_pm's largest answer column is at most 2.

  judge_1256.py lines D1256_DIR [REF_DIR] [--dry]
      Nothing is judged on a part: with a file missing the script prints which and stops (status 1); otherwise it exits 0
      whatever the verdicts. REF_DIR (default foundation-runs/d1235) holds the bridge's runs, the reference side.
      REFERENCE (read first): the bridge's six exact 32-back runs must reproduce the means 0.869, 0.987, 0.993 (at 96,
      160, 256) and its four K = 32 runs the targets 1.000, 0.996, 0.998, 0.999, to three decimals; if not, the script
      says the reference is not reproduced and reads no line (status 1).
      Controls (read next; if one fails, no line is read): P-C0, P-C1 (A and E twins, and the code's bytes), P-C2, P-C2b,
      P-C3 and P-C4 (the driver's verdict files); and in this judge: every PM run and every Gate life records cycle
      "exact" and pacemaker 64 with the noise on; the pacemaker's counts (P-C3) on every PM run.
      VALID     every PM 32-back run is valid at 256 (the ladder's rule: slots <= 120, nulls <= 0.35, contexts and
                fillers >= 0.95).
      H-BOUND   on every PM 32-back run the largest answer column is at most 2 at every checkpoint (24, 48, 96, 160,
                256), and the bound acted. (No certificate clause.)
      P-LEARN   the six PM runs' mean accuracy is not below the six exact runs' mean by more than 0.08 at 96, 0.03 at 160
                and 0.03 at 256.
      P-HOLD    on each PM run, accuracy at 256 is at least its accuracy at 160 minus 0.03.
      P-GATE    the Gate's rungs R1-R5 pass on each of seeds 101-104 (20 of 20 rung lines).
      P-K32     judge_pg.py's verdict on the four PM K = 32 runs, and each run's target accuracy is at least the larger
                of 0.90 and the exact arm's on that seed minus 0.05.
      PHYSICS   judge_c6s.py's audit passes on the six 32-back runs, the four K = 32 runs and the four Gate lives.
      Described, no line: every curve beside the exact arm's, the pacemaker's report on every run, hours, slots,
      memories per target, the physics gate's table.
      --dry: stand-ins only. The controls that read the pacemaker (the recorded configuration, P-C3 on every run) are
      reported but do not stop the script, and judge_lines.json is not written."""
import json
import os
import re
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
STUDIES = os.environ.get("D1256_STUDIES") or os.path.join(HERE, "..")
sys.path[:0] = [os.path.join(STUDIES, "d1213_law"), os.path.join(STUDIES, "d1215_homeostasis")]
from judge_1214 import valid  # noqa: E402

REF = "/Users/parzival/workspace/foundation-runs/d1235"
C6S = os.path.join(STUDIES, "d1215_homeostasis", "judge_c6s.py")
JPG = os.path.join(STUDIES, "d1215_k32", "judge_pg.py")
CONFIG = os.path.join(HERE, "fcxp0ks_r128.json")
UNITS = 64                                           # the pacemaker's size (--units 128 for the fallback)
ARM = "PM64"                                         # the Gate's arm name
KAPPA, EPS = 2.0, 1e-9
SEEDS, PATHS, KSEEDS, GSEEDS = (105, 106), (0, 1, 2), (1401, 1402, 1403, 1404), (101, 102, 103, 104)
PM = [f"PM32_{s}_t{t}" for s in SEEDS for t in PATHS]
EXACT = [f"BE32_{s}_t{t}" for s in SEEDS for t in PATHS]
PMK = [f"PM_K32_{s}" for s in KSEEDS]
MARKS = [24, 48, 96, 160, 256]
DEPTH, K_CTX, R_REG, BANDS = 32, 8, 128, 6          # S32_pm: 32 back, K = 8 contexts, 128 registers x 6 bands (as judge_128)
REF_MEANS = {96: 0.869, 160: 0.987, 256: 0.993}      # 11.256: the bridge's six exact runs
REF_K32 = {1401: 1.000, 1402: 0.996, 1403: 0.998, 1404: 0.999}
CKS = [24, 48, 96, 160, 256]
HOLDING = ("With the six windows of each presentation's cycle timed by a noisy physical clock of {n} oscillators, the stage-2"
           " organism's accuracy at 32 back stays within 11.233's tolerances of the exact cycle's at 96, 160 and 256, it holds"
           " 32 contexts, and it passes the Gate, on the development seeds.")
NAMES = ("gap", "race", "race, recorded end", "tune", "recall", "recall, recorded end", "learn", "learn, recorded end", "cycle")


# --------------------------------------------------------------------------------------------------------------- helpers
def law(folder, name):
    return {int(c["P"]): c for c in json.load(open(f"{folder}/{name}.json.law.json"))["checkpoints"]}


def acc(ck):
    return float(ck["eval"]["target"])


def last_line(path):
    lines = [x for x in open(path).read().splitlines() if x.strip()] if os.path.exists(path) else []
    return lines[-1] if lines else ""


def extra_of(path):
    return json.load(open(path)).get("extra", {})


def c6s(paths):
    r = subprocess.run([sys.executable, C6S] + paths, capture_output=True, text=True)
    return r.returncode, r.stdout


def as_built():
    return json.load(open(CONFIG))


def records(extra, cycle, pacemaker, noise):
    """The recorded configuration: cycle, pacemaker, and pacemaker_noise (absent = the default, on)."""
    want_noise = None if noise is None else bool(noise)
    got_noise = extra.get("pacemaker_noise", True) if "pacemaker" in extra else None
    return (extra.get("cycle") == cycle and extra.get("pacemaker") == pacemaker
            and (want_noise is None or got_noise == want_noise))


def pm_json(path):
    return json.load(open(path)) if os.path.exists(path) else None


def identities(j):
    """MUST-1: the reviewer's five identities (a) to (e), from a pacemaker report and the organism's own counters.
    Returns [(label, left side text, right side text, ok)]. Exact for this configuration (physical selection, familiarity
    "race", gap_every_competition, tuning "hebbian", evidence "physical", beat off, failure_write "directional")."""
    rep, cn = j["report"], j["counters"]
    st = cn["stats"]
    g = lambda k: int(st.get(k, 0))                                  # noqa: E731
    held = rep["held"]
    h = lambda k: int(held.get(k, 0))                                # noqa: E731
    trials, tp = cn["trials"], cn.get("trace_pres")
    begins = int(rep["cycles"] + rep["cut"] + int(j["open"]))
    lo = g("searches") - trials
    hi = lo + g("novelty_races") + g("resets")
    tune = g("tune_runs") + g("cycle_idle_tunes") - trials
    return [
        ("(a) begins = cycles + cut + open = trials = the trace's training presentations",
         f"{rep['cycles']} + {rep['cut']} + {int(j['open'])} = {begins}", f"trials {trials}, trace presentations {tp}",
         tp is not None and begins == trials == tp),
        ("(b) cut = 0", f"cut {rep['cut']}", "0", rep["cut"] == 0),
        ("(c) held.gap = held.race; held.recall = held.learn = 0",
         f"gap {h('gap')}, race {h('race')}, recall {h('recall')}, learn {h('learn')}", "gap = race; recall 0; learn 0",
         h("gap") == h("race") and h("recall") == 0 and h("learn") == 0),
        ("(d) searches - trials <= held.race <= searches - trials + novelty_races + resets",
         f"held.race {h('race')}", f"[{lo}, {hi}] (searches {g('searches')}, trials {trials}, novelty_races {g('novelty_races')},"
         f" resets {g('resets')})", lo <= h("race") <= hi),
        ("(e) held.tune = tune_runs + cycle_idle_tunes - trials", f"held.tune {h('tune')}",
         f"{g('tune_runs')} + {g('cycle_idle_tunes')} - {trials} = {tune}", h("tune") == tune),
    ]


def pc3(path, noise_off, out):
    """P-C3 on one pacemaker report (NAME.pm.json): the gap identity, the five identities (a) to (e), the units and the
    noise, and (noise off) the lengths. Appends its lines to `out`; returns True if it holds."""
    j = pm_json(path)
    name = os.path.basename(path)[:-len(".pm.json")]
    if j is None:
        out.append(f"   {name}: no pacemaker report: FAIL")
        return False
    if not j.get("has_pacemaker"):
        out.append(f"   {name}: the organism has no pacemaker (cycle {j.get('cycle')}, pacemaker {j.get('pacemaker')}): FAIL")
        return False
    c = j["p_c3"]
    ok = bool(c["holds"])
    out.append(f"   {name}: gap windows timed {c['gap_timed']}; cycles completed {c['cycles']} + cut {c['cut']} + open {c['open']}"
               f" = {c['expected']}: {'ok' if ok else 'FAIL'}")
    want_noise = not noise_off
    good = j["report"]["noise"] is want_noise and j["report"]["units"] == UNITS
    ok &= good
    out.append(f"   {name}: the pacemaker has {j['report']['units']} units, noise {j['report']['noise']} (asked {UNITS}, {want_noise}):"
               f" {'ok' if good else 'FAIL'}")
    try:
        ids = identities(j)
    except (KeyError, TypeError) as e:                               # a report without the organism's counters
        out.append(f"   {name}: the counters the identities need are missing ({e!r}): FAIL")
        return False
    for label, lhs, rhs, good in ids:
        ok &= bool(good)
        out.append(f"   {name}: {label}: {lhs}  vs  {rhs}: {'ok' if good else 'FAIL'}")
    if noise_off:
        eq = j["as_built"]["equal_to_as_built"]
        good = bool(j["as_built"]["all_equal"])
        ok &= good
        out.append(f"   {name}: with the noise off every realized window length equals its as-built length: "
                   + ", ".join(f"{k} {'=' if v else ('absent' if v is None else '!=')}" for k, v in eq.items())
                   + f": {'ok' if good else 'FAIL'}")
        rep, cn = j["report"], j["counters"]
        out.append(f"   {name}: held {rep['held']}, cut {rep['cut']}, floored {rep['floored']}, beside the run's own counts: "
                   f"trials {cn['trials']}, trace presentations {cn.get('trace_pres')}, begins {j['begins']}, "
                   + ", ".join(f"{k} {v}" for k, v in cn["stats"].items() if re.search(r"race|sibling|refile|idle|tune|search|reset", k)))
    return bool(ok)


# --------------------------------------------------------------------------------------------------------------- smoke
def smoke(d):
    sm, ok, out = f"{d}/smoke", True, []
    names = ("A_old", "A_new", "E_old", "E_new", "S_twin", "S_pm", "S32_pm", "KS_exact", "KS_pm")
    missing = [n for n in names if not os.path.exists(f"{sm}/{n}.json")]
    missing += [f"{n}.pm.json" for n in ("S_twin", "S_pm", "S32_pm", "KS_pm") if not os.path.exists(f"{sm}/{n}.pm.json")]
    if missing:
        print("missing:", ", ".join(missing))
        print("P-C3 FAILS")
        print("P-C4 FAILS")
        return 1
    # P-C3
    c3 = []
    ok3 = pc3(f"{sm}/S_twin.pm.json", True, c3)
    ok3 &= pc3(f"{sm}/S_pm.pm.json", False, c3)
    ok3 &= pc3(f"{sm}/S32_pm.pm.json", False, c3)
    ok3 &= pc3(f"{sm}/KS_pm.pm.json", False, c3)
    print("P-C3 (the pacemaker's counts and the five identities (a) to (e), from its own report in each trained organism)")
    print("\n".join(c3))
    print("P-C3", "HOLDS" if ok3 else "FAILS")
    # P-C4
    x = as_built()
    want = {"A_old": dict(x), "A_new": dict(x), "E_old": dict(x, cycle="exact"), "E_new": dict(x, cycle="exact"),
            "S_twin": dict(x, cycle="exact", pacemaker=UNITS, pacemaker_noise=False),
            "S_pm": dict(x, cycle="exact", pacemaker=UNITS), "S32_pm": dict(x, cycle="exact", pacemaker=UNITS)}

    def check(label, good):
        nonlocal ok
        ok &= bool(good)
        out.append(f"   {label}: {'ok' if good else 'FAIL'}")

    for n, w in want.items():
        got = extra_of(f"{sm}/{n}.json")
        check(f"{n}: recorded configuration is the expected one (cycle {got.get('cycle')}, pacemaker {got.get('pacemaker')},"
              f" noise key {got.get('pacemaker_noise', 'absent')})", got == w)
    for n, (cyc, pac) in {"KS_exact": ("exact", None), "KS_pm": ("exact", UNITS)}.items():
        got = extra_of(f"{sm}/{n}.json")
        check(f"{n}: recorded cycle {got.get('cycle')}, pacemaker {got.get('pacemaker')} (expected {cyc}, {pac})",
              got.get("cycle") == cyc and got.get("pacemaker") == pac and "pacemaker_noise" not in got)
    # S32_pm: the rung's S128 checks, at 32 back
    n = "S32_pm"
    files = [f"{sm}/{n}{e}" for e in (".json", ".json.law.json", ".json.trace.npz", ".final.pkl")]
    absent = [f for f in files if not os.path.exists(f)]
    check(f"S32_pm completed with its checkpoint, and its trained organism (missing: {absent or 'none'})", not absent)
    if not absent:
        j, lw = json.load(open(files[0])), json.load(open(files[1]))
        z = np.load(files[2])
        tr = {k: np.asarray(z[k]) for k in z.files}
        per = int(j.get("per_combo", -1))
        check(f"the run's JSON records depth {j.get('depth')} (asked {DEPTH}); the law file {lw.get('depth')}",
              j.get("depth") == lw.get("depth") == DEPTH)
        meta = tr.get("meta", np.zeros(0)).tolist()
        check(f"the trace's meta {meta} (seed, K, depth, per combination, noise tag; asked [105, {K_CTX}, {DEPTH}, 2, 0])",
              meta == [105, K_CTX, DEPTH, 2, 0])
        check(f"fillers {len(j.get('fillers', []))} (asked {DEPTH - 1}); per combination {per} (asked 2)",
              len(j.get("fillers", [])) == DEPTH - 1 and per == 2)
        cks = [int(c["P"]) for c in lw.get("checkpoints", [])]
        check(f"the law file's checkpoints {cks} (asked [1, 2])", cks == [1, 2])
        pres = tr.get("pres", np.zeros((0, 5), int))
        n_trials = 16 * per
        good = pres.ndim == 2 and pres.shape == (n_trials * (DEPTH + 1), 5)
        if good:
            trials = pres[:, 0]
            good = bool(trials.min() >= 0) and np.array_equal(np.bincount(trials, minlength=n_trials),
                                                               np.full(n_trials, DEPTH + 1))
        check(f"training presentations {pres.shape[0]}: {DEPTH + 1} in each of {n_trials} trials", good)
        rd, rows = tr.get("ck1_reading"), tr.get("ck1_rows")
        good = (rd is not None and rows is not None and rd.ndim == 2 and rd.shape == (16, BANDS * R_REG)
                and not np.isnan(rd).any() and rows.shape == (16, 6))
        check(f"checkpoint 1: readings {None if rd is None else rd.shape}, rows {None if rows is None else rows.shape}"
              f" (asked 16 x {BANDS * R_REG}, 16 x 6: one evaluation trial per combination)", good)
        cols = [c.get("max_answer_column") for c in lw.get("checkpoints", [])]
        check(f"S32_pm: largest answer column at each checkpoint {['%.3f' % c if c is not None else None for c in cols]}"
              f" (at most 2)", all(c is not None and c <= KAPPA + EPS for c in cols))
    # the Gate smoke (S1): the short Gate run on seed 101, life and controls, and --score returned zero; no rung is read
    rcg = open(f"{sm}/gate_smoke.rc").read().strip() if os.path.exists(f"{sm}/gate_smoke.rc") else None
    import glob
    life = glob.glob(f"{sm}/gate_smoke/{ARM}_*_life_101.json")
    ctrl = glob.glob(f"{sm}/gate_smoke/{ARM}_*_controls_101.json")
    check(f"the Gate smoke (seed 101, --per-cue 4 --eval-reps 2, arm {ARM}): life file {bool(life)}, controls file {bool(ctrl)},"
          f" exit status {rcg!r} (asked 'run 0 score 0'); no rung is read", bool(life) and bool(ctrl) and rcg == "run 0 score 0")
    # the physics audit on E_new, S_pm, KS_exact, KS_pm
    audited = ("E_new", "S_pm", "KS_exact", "KS_pm")
    rc, text = c6s([f"{sm}/{k}.json" for k in audited])
    check(f"the physics audit (judge_c6s.py) on {', '.join(audited)}", rc == 0)
    if rc:
        out.append(text[-1500:])
    # the traced K-world probe
    for k in ("KS_pm", "KS_exact"):
        pj, pg = f"{sm}/{k}.json.probe.json", f"{sm}/{k}.json.pg.json"
        one = os.path.exists(pj) and bool(json.load(open(pj))["one_respond_each"])
        good = one and os.path.exists(pg)
        label = f"{k}: one respond per presentation {one}; measured by race_k32.py {os.path.exists(pg)}"
        if k == "KS_pm":
            check(label, good)
        else:
            out.append(f"   {label} (information: KS_exact is no part of P-C4's clause): {'ok' if good else 'not ok'}")
    cols = [c.get("max_answer_column") for c in law(sm, "S_pm").values()]
    good = all(c is not None and c <= KAPPA + EPS for c in cols)
    check(f"S_pm: largest answer column {max(c for c in cols if c is not None):.3f} (bound 2)", good)
    print("P-C4 (the instruments carry over to the pacemaker; no accuracy is read)")
    print("\n".join(out))
    print("P-C4", "HOLDS" if ok else "FAILS")
    return 0 if (ok and ok3) else 1


# -------------------------------------------------------------------------------------------------------------- controls
def reference(ref):
    """The bridge's runs must reproduce 11.256's reference numbers to three decimals."""
    E = {n: law(f"{ref}/runs", n) for n in EXACT}
    got = {P: float(np.mean([acc(E[n][P]) for n in EXACT])) for P in REF_MEANS}
    gk = {s: float(json.load(open(f"{ref}/runs_k32/BE_K32_{s}.json.pg.json"))["eval_target"]) for s in KSEEDS}
    ok = all(round(got[P], 3) == REF_MEANS[P] for P in REF_MEANS) and all(round(gk[s], 3) == REF_K32[s] for s in KSEEDS)
    text = ("REFERENCE (the bridge's six exact runs): means "
            + ", ".join(f"at {P} {got[P]:.3f} (asked {REF_MEANS[P]:.3f})" for P in REF_MEANS) + "; K = 32 targets "
            + ", ".join(f"{s} {gk[s]:.3f} (asked {REF_K32[s]:.3f})" for s in KSEEDS) + (": reproduced" if ok else ": NOT REPRODUCED"))
    return ok, text, E


def arm_checks(d, ref):
    """S4: each PM32 run's extra = the matching BE32 run's extra + the pacemaker key, noise tag t in the JSON and the law file;
    each PM_K32 run's extra = BE_K32's + the key; each Gate life's config = the bridge's life config + the key. Returns the
    list of failures (strings)."""
    wrong = []
    for s_ in SEEDS:
        for t in PATHS:
            n, b = f"PM32_{s_}_t{t}", f"BE32_{s_}_t{t}"
            r, e = json.load(open(f"{d}/runs/{n}.json")), json.load(open(f"{ref}/runs/{b}.json"))
            if r.get("extra") != dict(e["extra"], pacemaker=UNITS):
                wrong.append(f"{n} extra")
            lw = json.load(open(f"{d}/runs/{n}.json.law.json"))
            if int(r.get("noise_tag", 0)) != t or int(lw.get("noise_tag", 0)) != t:
                wrong.append(f"{n} noise tag (json {r.get('noise_tag', 0)}, law {lw.get('noise_tag', 0)}, asked {t})")
    for s_ in KSEEDS:
        n, b = f"PM_K32_{s_}", f"BE_K32_{s_}"
        r, e = json.load(open(f"{d}/runs_k32/{n}.json")), json.load(open(f"{ref}/runs_k32/{b}.json"))
        if r.get("extra") != dict(e["extra"], pacemaker=UNITS):
            wrong.append(f"{n} extra")
    for s_ in GSEEDS:
        c = json.load(open(f"{d}/gate_p/{ARM}_R64_W64_life_{s_}.json"))["config"]
        e = json.load(open(f"{ref}/gate_e/FCXP0KSE_R64_W64_life_{s_}.json"))["config"]
        if c != dict(e, pacemaker=UNITS):
            wrong.append(f"Gate life {s_} config")
    return wrong


def controls(d, ref, dry):
    sm, out, ok = f"{d}/smoke", [], True
    t2b = open(f"{sm}/pc2b.txt").read()
    t4 = open(f"{sm}/pc4.txt").read()
    c0 = last_line(f"{sm}/pc0.txt") == "P-C0 HOLDS"
    c1 = last_line(f"{sm}/pc1a.txt") == "K-C1 HOLDS" and last_line(f"{sm}/pc1e.txt") == "K-C1 HOLDS" \
        and last_line(f"{sm}/pc1c.txt") == "P-C1c HOLDS"
    c2 = last_line(f"{sm}/pc2.txt") == "P-C2 HOLDS"
    c2b = last_line(f"{sm}/pc2b.txt") == "K-C1 FAILS" and "organism C: DIFFERENT" in t2b
    c3 = any(x.strip() == "P-C3 HOLDS" for x in t4.splitlines())
    c4 = last_line(f"{sm}/pc4.txt") == "P-C4 HOLDS"
    out.append(f"P-C0 (the configurations: ladder byte for byte; exact, PM64 and the twin each + exactly one key): {'holds' if c0 else 'FAILS'}")
    out.append(f"P-C1 (A_old = A_new, E_old = E_new bit for bit; the probe and certificate code is the ladder's byte for byte): {'holds' if c1 else 'FAILS'}")
    out.append(f"P-C2 (S_twin = E_new bit for bit; left out: the pacemaker object, named in smoke/pc2.txt): {'holds' if c2 else 'FAILS'}")
    out.append(f"P-C2b (S_pm differs from E_new in the organism's couplings): {'holds' if c2b else 'FAILS'}")
    out.append(f"P-C3 on the short runs (S_twin, S_pm, S32_pm: the pacemaker's counts): {'holds' if c3 else 'FAILS'}")
    out.append(f"P-C4 (the audit and the K-world measures carry over to the pacemaker): {'holds' if c4 else 'FAILS'}")
    ok &= c0 and c1 and c2 and c2b and c3 and c4
    wrong = arm_checks(d, ref)
    out.append(f"every PM run and every Gate life is the bridge's run plus exactly the pacemaker key {UNITS} (noise on, noise tag"
               f" = t in the JSON and the law file): " + ("holds" if not wrong else "FAILS on " + "; ".join(wrong)
                                                         + (" (dry: stand-ins, not stopped)" if dry else "")))
    c3o = []
    ok3 = True
    for n in PM:
        ok3 &= pc3(f"{d}/runs/{n}.pm.json", False, c3o)
    for n in PMK:
        ok3 &= pc3(f"{d}/runs_k32/{n}.pm.json", False, c3o)
    out.append(f"P-C3 on every PM run (gap windows timed = cycles + cut + open): {'holds' if ok3 else 'FAILS'}"
               + (" (dry: stand-ins, not stopped)" if (dry and not ok3) else ""))
    if not ok3:
        out.extend(x for x in c3o if "FAIL" in x)
    if not dry:
        ok &= not wrong and ok3
    return ok, out, c3o


def gate_audit(d):
    """judge_c6s.audit_gate with this arm's file name: the forms, context_consistency 0.0 and the in-use clause."""
    import judge_c6s as C  # sets FCXP0KS's three extra forms on judge_c6k.PHYSICAL
    K, bad_all = C.K, []
    for s in GSEEDS:
        life = json.load(open(f"{d}/gate_p/{ARM}_R64_W64_life_{s}.json"))
        cfg, ga = life["config"], life["routing"]["address"]
        bad = {k: cfg.get(k) for k, v in K.PHYSICAL.items() if not K.same(cfg.get(k), v)}
        if cfg.get("context_consistency", 0.0) != 0.0:
            bad["context_consistency"] = cfg.get("context_consistency")
        ok_in, why = K.in_use_ok(cfg, ga)
        print(f"   Gate life {s}: forms {'ok' if not bad else 'WRONG ' + str(bad)}; in use: {why}")
        if bad or not ok_in:
            bad_all.append(s)
    return bad_all


def needed(d, ref):
    need = [f"{d}/runs/{n}{e}" for n in PM for e in (".json", ".json.law.json", ".pm.json")]
    need += [f"{d}/runs_k32/{n}{e}" for n in PMK for e in (".json", ".json.pg.json", ".json.probe.json", ".pm.json")]
    need += [f"{d}/gate_p/{ARM}_R64_W64_{k}_{s}.json" for s in GSEEDS for k in ("life", "controls")] + [f"{d}/gate_p_score.txt"]
    need += [f"{ref}/gate_e/FCXP0KSE_R64_W64_life_{s}.json" for s in GSEEDS]
    need += [f"{d}/smoke/{x}.txt" for x in ("pc0", "pc1a", "pc1e", "pc1c", "pc2", "pc2b", "pc4")]
    need += [f"{ref}/runs/{n}{e}" for n in EXACT for e in (".json", ".json.law.json")]
    need += [f"{ref}/runs_k32/BE_K32_{s}{e}" for s in KSEEDS for e in (".json", ".json.pg.json")]
    return [f for f in need if not os.path.exists(f)]


# ---------------------------------------------------------------------------------------------------------------- lines
def lines(d, ref, dry):
    runs, kdir = f"{d}/runs", f"{d}/runs_k32"
    missing = needed(d, ref)
    if missing:
        print("not complete; missing:", ", ".join(missing[:12]), f"({len(missing)} files)")
        return 1
    bad = []
    for n, folder in [(n, runs) for n in PM] + [(n, f"{ref}/runs") for n in EXACT]:
        got = [int(c["P"]) for c in json.load(open(f"{folder}/{n}.json.law.json"))["checkpoints"]]
        if got != CKS:
            bad.append(f"{n} holds checkpoints {got}")
    score_text = open(f"{d}/gate_p_score.txt").read()
    bad += [f"gate_p_score.txt has no block for {ARM} {s_}" for s_ in GSEEDS if f"== {ARM} {s_}" not in score_text]
    if bad:
        print("not complete; " + "; ".join(bad[:8]) + f" (asked exactly the checkpoints {CKS} and a score block per seed)")
        return 1
    ok_ref, text_ref, E = reference(ref)
    print(text_ref)
    if not ok_ref:
        print("The reference is not reproduced: no line is read.")
        return 1
    ok_c, text, c3o = controls(d, ref, dry)
    print("\n".join(text))
    if not ok_c:
        print("A control fails: the lines are not read.")
        return 1
    print("P-C3 run by run (the gap identity, the units, the noise, and the identities (a) to (e); both sides printed):")
    print("\n".join(c3o))
    P = {n: law(runs, n) for n in PM}
    res = {}
    # VALID
    val = {n: valid(P[n][256]) for n in PM}
    res["VALID"] = bool(all(v[0] for v in val.values()))
    print("VALID at 256: " + ", ".join(f"{n} {'ok' if v[0] else 'INVALID'} (slots {P[n][256]['in_use']}, nulls {v[1]:.3f})"
                                        for n, v in val.items()) + f": {'HOLDS' if res['VALID'] else 'FAILS'}")
    # H-BOUND
    bad = []
    for n in PM:
        cols = [c.get("max_answer_column") for c in P[n].values()]
        if any(c is None or c > KAPPA + EPS for c in cols) \
                or not P[n][256]["stats"].get("answer_gain_cut", 0) > 0:
            bad.append(n)
    res["H-BOUND"] = not bad
    print(f"H-BOUND: {'HOLDS' if not bad else 'FAILS on ' + ', '.join(bad)}")
    # P-LEARN
    print("P-LEARN (accuracy by checkpoint; the pacemaker's six against the exact cycle's six)")
    for n in PM + EXACT:
        cks = P.get(n) or E[n]
        print(f"   {n}: " + "  ".join(f"{k} {acc(cks[k]):.3f}" for k in MARKS if k in cks))
    parts = []
    for k, tol in ((96, 0.08), (160, 0.03), (256, 0.03)):
        pm = float(np.mean([acc(P[n][k]) for n in PM]))
        em = float(np.mean([acc(E[n][k]) for n in EXACT]))
        parts.append(pm >= em - tol)
        print(f"   at {k}: pacemaker {pm:.3f}, exact {em:.3f}, difference {pm - em:+.3f} (asked at least {-tol:+.2f}):"
              f" {'ok' if parts[-1] else 'FAIL'}")
    res["P-LEARN"] = bool(all(parts))
    print(f"   P-LEARN {'HOLDS' if res['P-LEARN'] else 'FAILS'}")
    # P-HOLD
    drop = {n: acc(P[n][256]) - acc(P[n][160]) for n in PM}
    res["P-HOLD"] = bool(all(v >= -0.03 for v in drop.values()))
    print("P-HOLD (accuracy at 256 minus at 160, asked at least -0.03 on each run): "
          + ", ".join(f"{n} {v:+.3f}" for n, v in drop.items()) + f": {'HOLDS' if res['P-HOLD'] else 'FAILS'}")
    # P-GATE
    score = open(f"{d}/gate_p_score.txt").read()
    n_pass = len(re.findall(r"R[1-5]: 1/1 seeds pass -> PASSES", score))
    res["P-GATE"] = n_pass == 20
    print(f"P-GATE: {n_pass} of 20 rung lines pass (R1-R5 on seeds 101-104): {'HOLDS' if res['P-GATE'] else 'FAILS'}")
    for ln in score.splitlines():
        if re.search(r"R[1-6]: \d/1 seeds pass", ln):
            print("   " + ln.strip())
    # P-K32
    kruns = [f"{kdir}/{n}.json" for n in PMK]
    rc_k, text_k = c6s(kruns)
    r = subprocess.run([sys.executable, JPG, "--c6s", str(rc_k)] + kruns, capture_output=True, text=True)
    print("P-K32 (the K = 32 world under the pacemaker; judge_pg.py's table, then each run against the exact arm)")
    print("\n".join("   " + x for x in r.stdout.splitlines()))
    floors = []
    for s in KSEEDS:
        e = float(json.load(open(f"{ref}/runs_k32/BE_K32_{s}.json.pg.json"))["eval_target"])
        p = float(json.load(open(f"{kdir}/PM_K32_{s}.json.pg.json"))["eval_target"])
        floors.append(p >= max(0.90, e - 0.05))
        print(f"   seed {s}: pacemaker {p:.3f}, exact {e:.3f}, asked at least {max(0.90, e - 0.05):.3f}:"
              f" {'ok' if floors[-1] else 'FAIL'}")
    res["P-K32"] = bool(r.returncode == 0 and all(floors))
    print(f"   P-K32 {'HOLDS' if res['P-K32'] else 'FAILS'}")
    # PHYSICS
    rc_e, text_e = c6s([f"{runs}/{n}.json" for n in PM])
    print("PHYSICS (judge_c6s.py on the six 32-back runs and the four K = 32 runs; the Gate's lives by the same audit)")
    bad_gate = gate_audit(d)
    res["PHYSICS"] = bool(rc_e == 0 and rc_k == 0 and not bad_gate)
    print(f"   32-back runs {'pass' if rc_e == 0 else 'FAIL'}, K = 32 runs {'pass' if rc_k == 0 else 'FAIL'}, Gate lives"
          f" {'pass' if not bad_gate else 'FAIL on ' + str(bad_gate)}: {'PASSES' if res['PHYSICS'] else 'FAILS'}")
    for rc, t in ((rc_e, text_e), (rc_k, text_k)):
        if rc:
            print(t[-1500:])
    print("SUMMARY: " + ", ".join(f"{k} {'holds' if v else 'FAILS'}" for k, v in res.items()))
    holds = all(res.values())
    if dry:
        print("DRY RUN on stand-ins: the verdict above is of the stand-ins and means nothing")
    if not dry:
        print("THE TEST HOLDS: every control and every line holds. " + HOLDING.format(n=UNITS) + " No gain is claimed whatever"
              " the differences are." if holds else "THE TEST DOES NOT HOLD: " + ", ".join(k for k, v in res.items() if not v) + " fail")
    if not dry and not (res["P-LEARN"] and res["P-HOLD"]) and all(res[k] for k in ("VALID", "H-BOUND", "PHYSICS")):
        print("FALLBACK (11.256): P-LEARN or P-HOLD fails while every control, VALID, H-BOUND and PHYSICS hold (whatever P-GATE and"
              " P-K32 did): the test is run once more with 128 units (PM128; UNITS=128 for the driver, --units 128 for this judge),"
              " nothing else changed, and both are reported.")
    # described
    print("Described, no line")
    print("   paired by seed and noise path against the exact cycle's runs (the paths' noise is not the same noise once the"
          " cycle's timing differs): pacemaker minus exact")
    for s in SEEDS:
        for t in PATHS:
            p_, e_ = P[f"PM32_{s}_t{t}"], E[f"BE32_{s}_t{t}"]
            print(f"   seed {s} path {t}: " + "  ".join(f"{k} {acc(p_[k]) - acc(e_[k]):+.3f}" for k in MARKS))
    print("   the difference of the six-run means (pacemaker minus exact) with the standard error of that difference from the"
          " two six-run spreads (sample sd / sqrt 6 each), and the difference in units of it:")
    for k in CKS:
        a_ = np.array([acc(P[n][k]) for n in PM])
        b_ = np.array([acc(E[n][k]) for n in EXACT])
        se = float(np.sqrt(a_.var(ddof=1) / len(a_) + b_.var(ddof=1) / len(b_)))
        dm = float(a_.mean() - b_.mean())
        print(f"   at {k}: difference {dm:+.4f}, standard error {se:.4f}, difference / standard error "
              f"{(dm / se if se > 0 else float('nan')):+.2f}; the exact six lie {b_.min():.3f} to {b_.max():.3f}, the pacemaker six {a_.min():.3f} to {a_.max():.3f}")
    print("   no certificate is measured on pacemaker organisms in this test (the frozen certificate cannot replay a"
          " pacemaker's evaluation); the exact arm's certified shares are in the bridge's own judge_lines.txt")
    for n in PM + EXACT:
        folder = runs if n in P else f"{ref}/runs"
        cks = P.get(n) or E[n]
        run = json.load(open(f"{folder}/{n}.json"))
        hours = float(cks[256].get("elapsed_run", run.get("seconds", float("nan")))) / 3600.0
        print(f"   {n}: slots in use {cks[256]['in_use']}, memories per target {cks[256].get('memories_per_target')},"
              f" hours to 256 {hours:.2f}")
    hp = np.mean([float(P[n][256].get("elapsed_run", float("nan"))) for n in PM])
    he = np.mean([float(E[n][256].get("elapsed_run", float("nan"))) for n in EXACT])
    print(f"   hours to 256, mean of six: pacemaker {hp / 3600:.2f}, exact {he / 3600:.2f}, ratio {hp / he:.3f}"
          " (11.256 expected 1.02 to 1.10; wall time, not a clean measure)")
    print("   the pacemaker's own report on every run (steps; the formula is 11.236's, sqrt(2 D / (omega^2 tau)), D = TEMP / N):")
    for name, path in [(n, f"{runs}/{n}.pm.json") for n in PM] + [(n, f"{kdir}/{n}.pm.json") for n in PMK]:
        j = pm_json(path)
        if not j.get("has_pacemaker"):
            print(f"   {name}: the organism has no pacemaker (nothing to report)")
            continue
        rep = j["report"]
        print(f"   {name}: units {rep['units']}, noise {rep['noise']}, cycles {rep['cycles']}, cut {rep['cut']}, open {j['open']},"
              f" floored {rep['floored']}, held {rep['held']}; trials {j['counters']['trials']}, trace presentations"
              f" {j['counters'].get('trace_pres')}, begins {j['begins']}")
        for lab in NAMES:
            L = rep["lengths"].get(lab)
            if L is None:
                continue
            ab, fc = j["as_built"]["lengths"][lab], j["formula_cv"][lab]
            print(f"      {lab:22s} n {L['n']:6d}  mean {L['mean']:8.1f} (as built {ab:5d}, {100 * (L['mean'] / ab - 1):+.2f}%)"
                  f"  cv {L['cv']:.4f} (formula {fc:.4f}, {100 * (L['cv'] / fc - 1):+.1f}%)")
        asked = {nm: rep["lengths"].get(nm, {}).get("n", 0) for nm in ("gap", "race", "tune", "recall", "learn")}
        shares = ", ".join(f"{nm} {rep['held'].get(nm, 0)}/{rep['held'].get(nm, 0) + asked[nm]}"
                           f" ({100.0 * rep['held'].get(nm, 0) / max(rep['held'].get(nm, 0) + asked[nm], 1):.1f}%)" for nm in asked)
        print(f"      held share (held windows over windows asked, by window): {shares}")
        if "learn" in rep["lengths"] and "learn, recorded end" in rep["lengths"]:
            m = rep["lengths"]["learn"]["mean"] - rep["lengths"]["learn, recorded end"]["mean"]
            print(f"      the learning run's stretch before its recorded end: mean {m:.1f} steps (derived); the share of"
                  " learning windows whose stretch was under 495 steps is not available: the report keeps n, mean and cv"
                  " per window label, not the lengths")
    print("   (the physics gate's table is printed under P-K32; the Gate's own scores under P-GATE)")
    if not dry:
        json.dump(res, open(f"{d}/judge_lines.json", "w"), indent=1)
    return 0


def main():
    global UNITS, ARM
    argv = sys.argv[1:]
    if "--units" in argv:
        i = argv.index("--units")
        UNITS = int(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
        if UNITS not in (64, 128):
            raise SystemExit("--units must be 64 or 128")
    ARM = f"PM{UNITS}"
    args = [a for a in argv if a != "--dry"]
    dry = "--dry" in argv
    if len(args) < 2 or args[0] not in ("smoke", "lines"):
        raise SystemExit("usage: judge_1256.py smoke D | judge_1256.py lines D [REF_DIR] [--dry] [--units 64|128]")
    mode, d = args[:2]
    if mode == "smoke":
        return smoke(d)
    return lines(d, args[2] if len(args) > 2 else REF, dry)


if __name__ == "__main__":
    sys.exit(main())
