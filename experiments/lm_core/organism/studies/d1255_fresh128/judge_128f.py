"""judge_128f.py: the fresh-seed leg at 128 back (DESIGN 11.255), fixed before any of its runs exists.

  python3 -B judge_128f.py lines D1255 [C64DIR]     # only after D1255/run_128f.log has a line ending "11.255 done"

Runs: C128f_s, s = 1301..1308 (as built, K 8, T 2, 128 back, 120 per combination, checkpoints 48, 96, 120, noise path 0,
with the certificate), from the rung's snapshot run-e26a50dc3. Each seed's 64-back run is C64f_s in C64DIR (default
d1215/runs64_ks). Passive: it reads finished files and prints; it writes nothing and runs no organism.

Statistic. c_s(D) is the shift of the shared curve (A 1.000, k 3.252) fitted by unweighted least squares to the run's
accuracy at 48, 96 and 120 (judge_step.shift, three points). d_s = c_s(128) - c_s(64), over the usable seeds.
Delta = mean d_s, se = sd / sqrt(n), [L, U] = Delta -/+ t se (t 1.895 for eight seeds, 1.943 for seven). M120 is the
mean accuracy at 120 over the usable seeds.

Controls (read first; if one fails the lines are not read, exit 0): R-C0, R-C1c, R-C1, R-C2 (the driver's smoke
verdict files), R-C3 (every output records its arm, depth, budget, noise tag and checkpoints: judge_128.records),
F-C0 (snapshot.txt holds run-e26a50dc3; the log holds "R-C1c, R-C0 and F-C0 hold; 11.255 starts from run-e26a50dc3").
Lines (lines() docstring). Exit codes: 0 judged; 1 not complete ("11.255 done" absent, or a needed file absent);
2 malformed or not what a file's name says (nothing is printed but the reason).
"""
import functools
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
STUDIES = os.environ.get("STUDIES_DIR") or os.path.dirname(HERE)
sys.path.insert(0, os.path.join(STUDIES, "d1247_rung128"))
sys.path.insert(0, os.path.join(STUDIES, "d1249_step"))
import judge_128 as R   # noqa: E402  (the rung's judge: valid, acc, load, c6s, cell_shift, records, last_line, ...)
import judge_step as J  # noqa: E402  (the step judge: shift, acc_c, load, stats, signflip)

C64DIR = "/Users/parzival/workspace/foundation-runs/d1215/runs64_ks"
DEV128 = "/Users/parzival/workspace/foundation-runs/d1247/runs"      # C128d, the development runs of 11.247 (read only)
SEEDS = list(range(1301, 1309))
MARKS = (48, 96, 120)
SNAP = "run-e26a50dc3"
START = f"R-C1c, R-C0 and F-C0 hold; 11.255 starts from {SNAP}"
DONE = "11.255 done"
# The three-point 64-back shifts of 11.255 ("Fixed inputs"); the judge must reproduce them within 0.0006.
FRESH3 = {1301: 5.991, 1302: 6.524, 1303: 6.353, 1304: 6.408, 1305: 6.093, 1306: 6.567, 1307: 5.908, 1308: 6.666}
TOL = 0.0006
F1_STEP, F1_SE, OLD_STEP = 0.236, 0.034, 0.439
COMMITTED = (0.655, 0.824)           # F1's 90% interval for M120, eight seeds (11.255)
COMMITTED96 = (0.549, 0.726)         # at 96 (described, no line)
GEN_SEED, NDRAW = 11255, 200_000
STEPS = {"no cost past 64 back": 0.0, "F4, saturating": 0.085, "the hand-off model": 0.218, "F1, the power law": 0.236,
         "the step measured on the development seeds (11.254)": 0.374, "the first law": 0.439}
TABLE = {"no cost past 64 back": (0.384, 0.727, 0.832), "F4, saturating": (0.365, 0.696, 0.807),
         "the hand-off model": (0.340, 0.645, 0.764), "F1, the power law": (0.337, 0.638, 0.758),
         "the step measured on the development seeds (11.254)": (0.316, 0.584, 0.708),
         "the first law": (0.308, 0.560, 0.684)}                          # 11.255's table: at 48, 96, 120
T95_POOL = {12: 1.782, 13: 1.771}    # Student t, 95% one-sided, for the described pooled step (13 or 14 steps)
CHI95_2 = 5.99
EPS = 1e-9


# ------------------------------------------------------------------------------------------------------------ the interval
def _law(folder, name):
    return {int(c["P"]): c for c in json.load(open(os.path.join(folder, name + ".json.law.json")))["checkpoints"]}


def dev_steps(c64dir):
    """The six development run pairs' three-point steps, 64 to 128 back (C64d and C128d, seeds 105 and 106, noise paths
    0 to 2): leg_prereg.py section 2, step by step. Returns {(seed, path): step}."""
    out = {}
    for s in (105, 106):
        for t in (0, 1, 2):
            a = J.shift(_law(DEV128, f"C128d_{s}_t{t}"), MARKS)
            b = J.shift(_law(c64dir, f"C64d_{s}_t{t}"), MARKS)
            if a[1] != 3 or b[1] != 3:
                raise ValueError(f"development pair {s}/{t}: a checkpoint is not valid")
            out[s, t] = a[0] - b[0]
    return out


def residuals(steps):
    """Each step less its seed's mean over the three paths, in leg_prereg's order (seed 105 then 106; paths 0, 1, 2)."""
    return [steps[s, t] - np.mean([steps[s, u] for u in (0, 1, 2)]) for s in (105, 106) for t in (0, 1, 2)]


@functools.lru_cache(maxsize=None)
def _bootstrap(c0, resid):
    """leg_prereg.py section 4, same draws in the same order: noise first (N x n), then F1's exponent for the 120 cell,
    then F1's exponent again for the 96 cell, all from one generator seeded 11255. Returns (lo120, hi120, lo96, hi96, mean120)."""
    rng = np.random.default_rng(GEN_SEED)
    c = np.array(c0)
    noise = rng.choice(np.array(resid), size=(NDRAW, len(c))) * math.sqrt(1.5)

    def cell(P):
        b = F1_STEP + rng.normal(0.0, F1_SE, size=(NDRAW, 1))
        return J.acc_c(c[None, :] + b + noise, P).mean(axis=1)
    m = cell(120.0)
    lo, hi = np.percentile(m, [5, 95])
    m96 = cell(96.0)
    lo9, hi9 = np.percentile(m96, [5, 95])
    return float(lo), float(hi), float(lo9), float(hi9), float(m.mean())


def recompute_interval(c0, resid):
    """F1's 90% interval for the mean accuracy at 120 (and at 96) over seeds whose 64-back shifts are c0: the
    development seeds' six run pairs' residuals about their seed means (scaled by sqrt(3/2)) as step errors, F1's step
    from N(0.236, 0.034), 200,000 draws, generator seed 11255 (11.255; leg_prereg.py)."""
    return _bootstrap(tuple(float(x) for x in c0), tuple(float(x) for x in resid))


# ---------------------------------------------------------------------------------------------------------------- loading
def check_run(folder, name, seed):
    """One 128-back run, checked against what its name says (exit 2 otherwise): the law file (seed, depth, budget, noise
    tag 0, K 8, T 2, checkpoints 48, 96, 120 present and finite), the run's JSON (the same, and an arm with no
    write_keys, cycle or pacemaker key). Returns judge_128.load's record."""
    J.load(folder, name, seed, 128, 120, MARKS, False)
    j = json.load(open(os.path.join(folder, name + ".json")))
    got = (j.get("seed"), j.get("depth"), j.get("per_combo"), j.get("noise_tag", 0), j.get("K"), j.get("T"))
    if got != (seed, 128, 120, 0, 8, 2):
        raise ValueError(f"{name}: the JSON records (seed, depth, per combination, noise tag, K, T) = {got}")
    extra = j.get("extra")
    if not isinstance(extra, dict) or any(k in extra for k in ("write_keys", "cycle", "pacemaker")):
        raise ValueError(f"{name}: not the as-built arm (it records write_keys, cycle or pacemaker, or no configuration)")
    for c in json.load(open(os.path.join(folder, name + ".json.law.json")))["checkpoints"]:
        if int(c["P"]) in MARKS and "filler" not in c["eval"]:     # judge_1214.valid would count a missing field as valid
            raise ValueError(f"{name}: checkpoint {c['P']} has no filler field")
    r = R.load(folder, name)
    for P in (48, 96):
        if f"ck{P}_reading" not in r["trace"] or f"ck{P}_rows" not in r["trace"]:
            raise ValueError(f"{name}: no ck{P}_reading or ck{P}_rows in the trace")
    return r


def needed(d, c64):
    names = [f"C128f_{s}" for s in SEEDS]
    need = [f"{d}/runs/{n}{e}" for n in names for e in (".json", ".json.law.json", ".json.trace.npz", ".json.cert.json", ".final.pkl")]
    need += [f"{c64}/C64f_{s}{e}" for s in SEEDS for e in (".json", ".json.law.json", ".json.cert.json")]
    need += [f"{c64}/C64d_{s}_t{t}.json.law.json" for s in (105, 106) for t in (0, 1, 2)]
    need += [f"{DEV128}/C128d_{s}_t{t}.json.law.json" for s in (105, 106) for t in (0, 1, 2)]
    need += [f"{d}/smoke/{x}.txt" for x in ("rc0", "rc1c", "rc1", "rc2")] + [f"{d}/snapshot.txt", R.CONFIG, R.C6S]
    return [f for f in need if not os.path.exists(f)]


def controls(d, runs):
    sm, ok, out = f"{d}/smoke", True, []
    x = R.as_built()
    c0 = R.last_line(f"{sm}/rc0.txt") == "R-C0 HOLDS"
    c1c = R.last_line(f"{sm}/rc1c.txt") == "R-C1c HOLDS"
    c1 = R.last_line(f"{sm}/rc1.txt") == "K-C1 HOLDS"
    c2 = R.last_line(f"{sm}/rc2.txt") == "R-C2 HOLDS"
    out.append(f"R-C0 (the configuration is the ladder's): {'holds' if c0 else 'FAILS'}")
    out.append(f"R-C1c (run_probe.py and read_cert.py are the ladder snapshot's, byte for byte): {'holds' if c1c else 'FAILS'}")
    out.append(f"R-C1 (as built, this snapshot is the ladder's code, bit for bit, at 4 back): {'holds' if c1 else 'FAILS'}")
    out.append(f"R-C2 (the 128-back smoke completed and recorded 128 back): {'holds' if c2 else 'FAILS'}")
    wrong = []
    for n, r in runs.items():
        b = R.records(r, x, 0)
        if b:
            wrong.append(f"{n} ({', '.join(b)})")
    out.append("R-C3 (every output records its arm, 128 back, 120 per combination, noise tag 0, checkpoints 48/96/120): "
               + ("holds" if not wrong else "FAILS on " + "; ".join(wrong[:4]) + (f" (+{len(wrong) - 4})" if len(wrong) > 4 else "")))
    snap = open(f"{d}/snapshot.txt").read().strip()
    started = any(line.rstrip().endswith(START) for line in open(f"{d}/run_128f.log").read().splitlines())
    f0 = snap == SNAP and started
    out.append(f"F-C0 (snapshot.txt holds {SNAP}: {'yes' if snap == SNAP else 'NO, ' + repr(snap)}; the log records "
               f"\"{START}\": {'yes' if started else 'NO'}): {'holds' if f0 else 'FAILS'}")
    ok = c0 and c1c and c1 and c2 and not wrong and f0
    return ok, out


def tag(d, c64, text):
    return str(text).replace(d, "D1255").replace(c64, "C64DIR")


# ---------------------------------------------------------------------------------------------------------------- judging
def judge(d, c64):
    out = []
    names = {s: f"C128f_{s}" for s in SEEDS}
    runs = {s: check_run(f"{d}/runs", names[s], s) for s in SEEDS}
    b64 = {s: J.load(c64, f"C64f_{s}", s, 64, 120, MARKS, False) for s in SEEDS}
    cert64 = {s: json.load(open(f"{c64}/C64f_{s}.json.cert.json")) for s in SEEDS}
    c64s = {s: J.shift(b64[s], MARKS) for s in SEEDS}
    dev = dev_steps(c64)
    resid = residuals(dev)
    ok_c, text = controls(d, {names[s]: runs[s] for s in SEEDS})
    out.append("11.255: THE FRESH-SEED LEG AT 128 BACK")
    out.append("CONTROLS")
    out += ["   " + t for t in text]
    if not ok_c:
        out.append("A control fails: the lines are not read.")
        return out
    # ---- V128f
    valid = {s: all(R.valid(runs[s]["law"][P])[0] for P in MARKS) for s in SEEDS}
    drift = [s for s in SEEDS if not (c64s[s][1] == 3 and abs(c64s[s][0] - FRESH3[s]) <= TOL)]
    usable = [s for s in SEEDS if valid[s] and s not in drift]
    dropped = [s for s in SEEDS if s not in usable]
    out.append("V128f (valid at 48, 96 and 120: slots <= 120, nulls <= 0.35, contexts and fillers >= 0.95; at least seven of "
               "eight; the three-point 64-back shifts reproduce 11.255's table within 0.0006)")
    for s in SEEDS:
        parts = []
        for P in MARKS:
            ck = runs[s]["law"][P]
            v, nl = R.valid(ck)
            parts.append(f"P{P} slots {ck['in_use']} nulls {nl:.3f} contexts {ck['eval']['context']:.3f} fillers "
                         f"{ck['eval'].get('filler', 1.0):.3f} {'ok' if v else 'INVALID'}")
        out.append(f"   {names[s]}: " + "; ".join(parts) + ("" if s in usable else "  (DROPPED from every statistic)"))
    out.append("   C64f's three-point shifts equal the preregistered table: " + ("yes" if not drift else f"NO, on {drift}"))
    v_ok = len(usable) >= 7 and not drift
    out.append(f"V128f ({len(usable)} of 8 runs usable; dropped: {dropped if dropped else 'none'}): {'HOLDS' if v_ok else 'FAILS'}")
    c128, step, edge = {}, {}, []
    for s in usable:
        try:
            c128[s] = J.shift(runs[s]["law"], MARKS)[0]
            step[s] = c128[s] - c64s[s][0]
        except ValueError:                      # a valid run whose shift lies at the grid's edge: it did not leave chance
            edge.append(s)
    if not v_ok:
        out.append("H-BOUND128f, PHYSICS128f, SHAPE128f, C128f-F1, S128-F1, S128-COST, S128-BOUND: not read (V128f fails)")
        out.append("per seed, as measured (no line): " + "; ".join(
            f"{s}: " + " ".join(f"{R.acc(runs[s]['law'][P]):.3f}" for P in MARKS) + ("" if s in usable else " (dropped)") for s in SEEDS))
        out.append("TIER: none (V128f fails: fewer than seven seeds are usable, or C64f's shifts are not the preregistered ones; "
                   "no step is read, and the cause is found before anything is said)")
        return out
    # ---- H-BOUND128f (every run of the eight: an integrity check, not a statistic)
    bad = []
    for s in SEEDS:
        r = runs[s]
        cols = [r["law"][P].get("max_answer_column") for P in MARKS]
        acted = r["law"][120]["stats"].get("answer_gain_cut", 0) > 0
        if any(c is None or not (c <= R.KAPPA + EPS) for c in cols) or not r["cert"]["bound"]["holds"] or not acted:
            bad.append(names[s])
    hb = not bad
    out.append("H-BOUND128f (largest answer column <= 2 at every checkpoint and in the certificate, and the bound acted, on every "
               f"run of the eight): {'HOLDS' if hb else 'FAILS on ' + ', '.join(bad)}")
    # ---- PHYSICS128f (the eight)
    rc, ptext = R.c6s([f"{d}/runs/{names[s]}.json" for s in SEEDS])
    ph = rc == 0
    out.append(f"PHYSICS128f (judge_c6s.py on the eight): {'PASSES' if ph else 'FAILS'}")
    if not ph:
        out.append(tag(d, c64, ptext[-1200:]))
    # ---- SHAPE128f (the usable runs)
    cs, chi, dof = R.cell_shift([runs[s] for s in usable])
    M = {P: float(np.mean([R.acc(runs[s]["law"][P]) for s in usable])) for P in MARKS}
    sh = bool(math.isfinite(chi) and dof == 2 and chi <= CHI95_2)
    out.append(f"SHAPE128f (A {J.A_FIT}, k {J.K_FIT} fixed; one free shift on the cell means at 48, 96, 120): shift {cs:.3f}, chi^2 "
               f"{chi:.2f} on {dof} dof (asked at most {CHI95_2}): {'HOLDS' if sh else 'FAILS'}")
    out.append("   fitted against measured: " + ", ".join(f"P{P} {J.acc_c(cs, P):.3f} / {M[P]:.3f}" for P in MARKS))
    n = len(usable)
    m120 = M[120]
    base = hb and ph and sh
    if edge:
        out.append("per seed, as measured (no line): " + "; ".join(
            f"{s}: " + " ".join(f"{R.acc(runs[s]['law'][P]):.3f}" for P in MARKS) for s in usable))
        for s in edge:
            out.append(f"seed {s} did not leave chance within the budget: the law's prediction for that seed failed, and no cell statistic is read")
        out.append("C128f-F1, S128-F1, S128-COST, S128-BOUND: not read (a shift lies at the grid's edge)")
        out.append("TIER: none")
        return out
    F = {P: float(np.mean([J.acc_c(c128[s], float(P)) for s in usable])) for P in MARKS}
    f120 = F[120]
    # ---- the interval
    c0 = [c64s[s][0] for s in usable]
    lo_r, hi_r, lo96_r, hi96_r, bmean = recompute_interval(c0, resid)
    lo_s, hi_s = round(lo_r, 3), round(hi_r, 3)
    if n == 8:
        if abs(lo_r - COMMITTED[0]) > TOL or abs(hi_r - COMMITTED[1]) > TOL:
            raise ValueError(f"the recomputed interval [{lo_r:.4f}, {hi_r:.4f}] is not within 0.0006 of the committed {list(COMMITTED)}")
        lo, hi, which = COMMITTED[0], COMMITTED[1], "the committed interval; the recomputed ends are within 0.0006 of it"
    else:
        lo, hi, which = lo_s, hi_s, (f"RECOMPUTED for the {n} usable seeds by the same procedure and generator seed "
                                     f"(dropped: {dropped}), as 11.255 says; the committed eight-seed interval is not used")
    out.append(f"F1's interval for F120: committed [{COMMITTED[0]:.3f}, {COMMITTED[1]:.3f}] (eight seeds); recomputed from the "
               f"stored development runs for these {n} seeds [{lo_r:.3f}, {hi_r:.3f}] (bootstrap mean {bmean:.3f}); used: {which}")
    out.append(f"F120 = {f120:.3f}, the mean over {n} usable seeds of the shared curve at each seed's three-point shift, at 120")
    # ---- the lines that need the base lines
    inside = lo <= f120 <= hi
    delta = [step[s] for s in usable]
    mD, se, L, U, t = J.stats(delta)
    tol = t * math.sqrt(se ** 2 + F1_SE ** 2)
    f1 = abs(mD - F1_STEP) <= tol
    cost, bound = L > 0, U <= OLD_STEP
    if base:
        out.append(f"C128f-F1 (F120 {f120:.3f} inside [{lo:.3f}, {hi:.3f}], both ends included): {'HOLDS' if inside else 'FAILS'}"
                   + ("" if inside else (" (F120 below the interval)" if f120 < lo else " (F120 above the interval)")))
        out.append(f"Delta {mD:+.3f}, se {se:.3f} (sd of the steps {se * math.sqrt(n):.3f}, n {n}, t {t}), 90% interval "
                   f"[{L:+.3f}, {U:+.3f}]; the octave's budget factor 2^Delta {2 ** mD:.3f}, 90% interval [{2 ** L:.3f}, {2 ** U:.3f}]")
        side = "" if f1 else (" (the step is smaller than F1 says)" if mD < F1_STEP else " (the step is larger than F1 says)")
        out.append(f"S128-F1 (|Delta - 0.236| = {abs(mD - F1_STEP):.3f}, asked at most {tol:.3f}): {'HOLDS' if f1 else 'FAILS' + side}")
        out.append(f"S128-COST (L {L:+.3f}, asked above 0): {'HOLDS' if cost else 'FAILS'}")
        out.append(f"S128-BOUND (U {U:+.3f}, asked at most 0.439): {'HOLDS' if bound else 'FAILS'}")
    else:
        why = ", ".join(k for k, v in (("H-BOUND128f", hb), ("PHYSICS128f", ph), ("SHAPE128f", sh)) if not v)
        out.append(f"C128f-F1, S128-F1, S128-COST, S128-BOUND: not read ({why} fails); the accuracies are reported as they are")
    # ---- tier
    out.append("TIER")
    batch = ("(or a difference between batches: C64f ran from run-4d4a32cce in an earlier environment; C64d did too, so the "
             "development leg's step crosses the same boundary)")
    disagree = lambda where: (f"The level line and the step line disagree: F120 is {where} F1's interval, while the {n} steps' own spread "  # noqa: E731
                              f"{'does not separate' if f1 else 'separates'} their mean from F1's step. The tier stands on the level line.")
    if base and inside and f1:
        tier = "LAW (fresh-seed leg)"
    elif base and f120 > hi:
        tier = "BOUND (fresh seeds)"
    else:
        tier = "none"
    out.append(f"   {tier}")
    if tier.startswith("LAW"):
        out.append("   \"On fresh seeds, the power law fitted on 16-64 back on the development seeds (beta 0.236) predicted the 128-back "
                   "curve from each seed's own 64-back run: the fitted mean at 120 lies inside the interval committed before the run, "
                   "and the seeds' own step does not refute the law's. With one noise path a seed this is weak: a cell with no cost "
                   "past 64 back would pass about six times in ten, and a cell at the first law's cost about two times in three. "
                   "The prediction was made beforehand and was not refuted on fresh seeds; whether that is 11.213's 'confirmed' is "
                   "Michael's ruling.\"")
        out.append("   Still owed for the law: the certificate tier, the physics ruling on the soft gain, and the Lean law of "
                   "11.213's 'Proven'.")
        if n != 8:
            out.append(f"   (Those odds were computed for eight seeds; this reading has {n}, with its interval recomputed.)")
    elif tier.startswith("BOUND"):
        out.append("   \"On fresh seeds, accuracy at 128 back was above what the power law predicts, so the budget was no larger "
                   "than that law allows.\"")
        if not f1 and mD > F1_STEP:
            out.append("   " + disagree("above"))
    elif base and inside:       # the level line holds, S128-F1 fails
        out.append("   the fitted mean lies inside the committed interval, but by the seeds' own spread the step is off the power "
                   "law's (S128-F1 fails): no leg is claimed")
    elif base and f120 < lo:
        if not f1 and mD > F1_STEP:
            out.append("   \"on fresh seeds the power law under-states the cost of this octave\" " + batch + ", and the fresh-seed leg fails.")
        else:
            out.append("   " + disagree("below") + " The fresh-seed leg fails.")
    else:
        out.append("   none: a base line fails; a measured point with no law.")
    if base:
        out.append("The step lines add sentences and change no tier:")
        out.append(f"   always: \"On {n} fresh seeds, doubling the depth from 64 to 128 back multiplies the training needed to reach a "
                   f"given accuracy on the shared curve by 2^Delta, 90% interval [{2 ** L:.3f}, {2 ** U:.3f}]. The 64-back runs are C64f, "
                   f"from an earlier batch and snapshot; R-C1 ties the code.\" An estimate; it claims no form.")
        out.append("   S128-COST: " + ("\"A cost of depth is detected from 64 to 128 back on fresh seeds (L > 0). The 64-back runs are from an "
                                      "earlier batch and snapshot, so a difference between batches cannot be told from a cost of depth "
                                      "(11.253, point 8).\"" if cost
                                      else f"\"No cost is detected; the interval is [{L:+.3f}, {U:+.3f}].\""))
        out.append("   S128-BOUND: " + ("\"On fresh seeds this octave costs less than the first law's exponent (0.439, taken as stated, "
                                        "without its fit error), at 95% one-sided.\"" if bound
                                        else "\"The fresh seeds cannot exclude a cost as large as the first law's exponent in this octave.\""))
        if f1:
            x = "\"The fresh-seed step does not refute the power law fitted on the development seeds.\""
            if not cost:
                x += " \"It does not separate that law from no cost: 0 is inside [L, U].\""
            if not bound:
                x += " \"Nor from the first law's cost: 0.439 is inside [L, U].\""
        elif mD < F1_STEP:
            above = [k for k, st in STEPS.items() if st > U]
            inn = [k for k, st in STEPS.items() if L <= st <= U]
            x = ("\"On fresh seeds this octave costs less than the power law fitted on 16 to 64 back says (+0.236).\" The forms whose "
                 f"step lies above U are refuted with it: {above if above else 'none'}. Those inside [L, U] are not: {inn if inn else 'none'}.")
        else:
            x = "\"The power law fitted on the development seeds under-states this octave on fresh seeds.\""
        out.append("   S128-F1: " + x)
    # ---------------------------------------------------------------------------------------------- described, no line
    out.append("DESCRIBED, NO LINE")
    out.append(f"   measured mean at 120, no line: M120 {m120:.3f} (" + ", ".join(f"{s}: {R.acc(runs[s]['law'][120]):.3f}" for s in usable)
               + f"); F120 {f120:.3f}; measured minus fitted {m120 - f120:+.3f}. At 96: measured {M[96]:.3f}, fitted {F[96]:.3f}; "
               f"at 48: measured {M[48]:.3f}, fitted {F[48]:.3f}")
    out.append("   per seed: 64-back shift (three-point), 128-back shift, step; accuracy at 48 / 96 / 120 | F1's prediction | "
               "no cost's prediction")
    for s in usable:
        f = " ".join(f"{J.acc_c(c64s[s][0] + F1_STEP, float(P)):.3f}" for P in MARKS)
        z = " ".join(f"{J.acc_c(c64s[s][0], float(P)):.3f}" for P in MARKS)
        out.append(f"      {s}: c64 {c64s[s][0]:.3f}, c128 {c128[s]:.3f}, step {step[s]:+.3f}; "
                   + " ".join(f"{R.acc(runs[s]['law'][P]):.3f}" for P in MARKS) + f" | {f} | {z}")
    out.append(f"   cell means at 48 / 96 / 120 measured: {M[48]:.3f} {M[96]:.3f} {M[120]:.3f}; each form's prediction on these "
               f"{n} seeds (11.255's table, for eight, beside):")
    for k, st in STEPS.items():
        live = [float(np.mean([J.acc_c(c64s[s][0] + st, float(P)) for s in usable])) for P in MARKS]
        out.append(f"      {k} (step {st:+.3f}): " + " ".join(f"{x:.3f}" for x in live) + "   (table " + " ".join(f"{x:.3f}" for x in TABLE[k]) + ")")
    out.append(f"   F1's interval at 96: committed [{COMMITTED96[0]:.3f}, {COMMITTED96[1]:.3f}], recomputed for these seeds "
               f"[{lo96_r:.3f}, {hi96_r:.3f}]; the fitted mean at 96 {F[96]:.3f} is {'inside' if lo96_r <= F[96] <= hi96_r else 'OUTSIDE'} the recomputed one "
               f"(measured {M[96]:.3f}: {'inside' if lo96_r <= M[96] <= hi96_r else 'OUTSIDE'})")
    out.append("   forms whose step lies inside [L, U] (without F1's fit error; S128-F1 adds 0.034): " + ", ".join(
        f"{k} ({st:+.3f}) {'in' if L <= st <= U else 'OUT'}" for k, st in STEPS.items()))
    out.append(f"   exact sign-flip tests over the {n} steps: mean step <= 0, p {J.signflip(delta, 0.0, True):.3f}; "
               f"mean step >= 0.439, p {J.signflip(delta, OLD_STEP, False):.3f}")
    pool = delta + [dev[k] for k in sorted(dev)]
    pm, pse = float(np.mean(pool)), float(np.std(pool, ddof=1) / math.sqrt(len(pool)))
    pt = T95_POOL[len(pool) - 1]
    out.append(f"   the step pooled with the development seeds' six run pairs ({len(pool)} steps; described only): mean {pm:+.3f}, se "
               f"{pse:.3f}, 90% interval [{pm - pt * pse:+.3f}, {pm + pt * pse:+.3f}] (t {pt}); the six alone: mean "
               f"{np.mean(list(dev.values())):+.3f}; sign-flip p, mean <= 0 {J.signflip(pool, 0.0, True):.3f}, mean >= 0.439 "
               f"{J.signflip(pool, OLD_STEP, False):.3f}")
    bands = {s: R.band_shares(runs[s]["trace"]["ck96_reading"], runs[s]["trace"]["ck96_rows"][:, 0])[0] for s in usable}
    cb = np.mean([bands[s] for s in usable], axis=0)
    out.append(f"   between-context share at 96: band 4 {cb[4]:.4f}, band 5 {cb[5]:.4f} (cell mean over the {n}); band 5 above band 4 "
               f"on {sum(bands[s][5] > bands[s][4] for s in usable)} of {n} runs")
    mean_of = lambda xs, k: float(np.mean([x[k] for x in xs if x.get(k) is not None]))   # noqa: E731
    c128c, c64c = [runs[s]["cert"] for s in usable], [cert64[s] for s in usable]
    out.append(f"   the certificate, cell means (128 back | C64f): owner recalls with no filler lit {mean_of(c128c, 'share_no_filler_lit'):.3f} | "
               f"{mean_of(c64c, 'share_no_filler_lit'):.3f}; certified unit by unit {mean_of(c128c, 'share_certified'):.3f} | "
               f"{mean_of(c64c, 'share_certified'):.3f}; owners right {mean_of(c128c, 'owner_right'):.3f} | {mean_of(c64c, 'owner_right'):.3f}")
    out.append("   slots in use at 120: " + ", ".join(f"{s}: {runs[s]['law'][120]['in_use']}" for s in SEEDS)
               + f"; C64f's mean {np.mean([b64[s][120]['in_use'] for s in SEEDS]):.1f}")
    out.append("   searches that accept nothing, 0-48 / 48-96 / 96-120: " + "; ".join(
        f"{s}: " + " / ".join(f"{R.share(runs[s]['law'], a, b):.4f}" for a, b in ((0, 48), (48, 96), (96, 120))) for s in SEEDS))
    out.append("   hours per run (run + certificate): " + ", ".join(
        f"{s}: {(float(runs[s]['law'][120]['elapsed_run']) + float(runs[s]['cert'].get('seconds', 0.0))) / 3600.0:.2f}" for s in SEEDS))
    return out


def lines(d, c64dir):
    """V128f       at least seven of the eight runs valid at 48, 96 and 120, and the judge reproduces the three-point 64-back
                  shifts of 11.255 within 0.0006. An invalid run is dropped from every statistic (SHAPE128f, M120, the step)
                  and named. H-BOUND128f and PHYSICS128f are read on all eight runs (they are checks, not statistics).
    H-BOUND128f   on every run, the largest answer column <= 2 at every checkpoint and in the certificate, and the bound acted.
    PHYSICS128f   judge_c6s.py passes on the eight.
    SHAPE128f     one shared curve with one free shift on the cell means at 48, 96, 120: chi^2 <= 5.99 on 2 dof.
    C128f-F1      M120 inside [0.655, 0.824] (eight seeds; with seven, the interval recomputed), both ends included.
    S128-F1       |Delta - 0.236| <= t sqrt(se^2 + 0.034^2).    S128-COST  L > 0.    S128-BOUND  U <= 0.439.
    If V128f fails nothing after it is read; if H-BOUND128f, PHYSICS128f or SHAPE128f fails, C128f-F1 and the step lines
    are not read and the tier is none. Nothing is printed unless everything could be computed."""
    log = os.path.join(d, "run_128f.log")
    rows = [x for x in open(log).read().splitlines() if x.strip()] if os.path.exists(log) else []
    done = bool(rows) and rows[-1].rstrip().endswith(DONE)
    if not done:
        print("11.255 is not done: nothing is judged on a part")
        return 1
    miss = needed(d, c64dir)
    if miss:
        print("not complete; missing: " + ", ".join(tag(d, c64dir, m) for m in miss[:12]) + f" ({len(miss)} files)")
        return 1
    try:
        out = judge(d, c64dir)
    except Exception as e:  # noqa: BLE001
        print("malformed or missing: " + tag(d, c64dir, repr(e)))
        return 2
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] != "lines":
        print(__doc__)
        sys.exit(2)
    sys.exit(lines(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else C64DIR))
