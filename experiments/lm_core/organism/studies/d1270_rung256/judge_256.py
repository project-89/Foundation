"""judge_256.py: THE 256-BACK RUNG (DESIGN 11.270): its smoke controls and its lines, as preregistered before any of its
runs exists. Passive: it reads finished files (and the two smoke organisms' pickles) and prints; it writes nothing and
runs no organism dynamics.

  judge_256.py smoke D1270
      R-C2: each 256-back smoke (S256_6 = the six-band arm X6, S256_7 = the seven-band arm X7; seed 105, 2 per
      combination, checkpoint 1, one evaluation trial per combination, with the certificate) completed with its JSON, law
      file, trace, trained organism and certificate, and recorded 256 back and its arm's configuration everywhere it
      records them; 255 fillers; 257 presentations (positions 0-256) in every training trial; readings of 6 x 128 (X6) or
      7 x 128 (X7) columns at both checkpoints; the certificate's replay identical and the answer bound held; the physics
      audit (judge_c6s.py) passes.
      B-C0: the seven-band smoke's reading has 896 values; from the trained organisms' pickles: the seven-band bank has
      896 units in seven bands of 128, bank_rates has seven entries, its first six equal the six-band smoke's and its
      seventh is a third of its sixth. No accuracy is read or printed. Last line "R-C2 and B-C0 HOLD" or a "FAILS" line.
      Exit status 1 only when a file is missing or unreadable.

  judge_256.py lines D1270
      Refuses (status 1) unless D1270/run_256.log has the start line and ends with "11.270 done", and every file is there.
      Controls first (the driver's verdict files, R-C3 the records, F-C0); if one fails, no line is read. Then, in this
      order, with the numbers behind each: V256, H-BOUND, PHYSICS, WEAR, SHARE-6, SHARE-7, BAND-6, BAND-7, ARM-ACC (the
      thresholds are the named constants below; the prediction table is prereg_256.out's); then the "described, no line"
      block. The final line is "THE FIVE LINES HOLD: ..." only if every control and all nine lines hold; otherwise
      it names what failed. Exit status: 0 only then; 1 not complete; 2 malformed or not what a file's name says;
      3 judged and something does not hold.
      Runs: S6_256_s and S7_256_s, s = 1301..1304 (K 8, T 2, 256 back, 120 per combination, checkpoints 96 and 120, noise
      path 0, with the trained organism and the certificate), from the rung's snapshot run-e26a50dc3. s2 and the band
      weights are read at 96 from the checkpoint's evaluation (as 11.266 read them); means are over an arm's valid runs.

Environment: STUDIES_DIR (default: this file's folder's parent) names the studies folder whose d1247_rung128 holds
judge_128.py (the template judge's validity rule, audit call, accept-nothing share) and, for smoke, whose d1213_law holds
the code the pickles are loaded with. The driver sets it to the rung's snapshot's studies folder.
"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
STUDIES = os.environ.get("STUDIES_DIR") or os.path.dirname(HERE)
for _p in (HERE, os.path.join(STUDIES, "d1247_rung128")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import judge_128 as R   # noqa: E402  (the rung's judge: valid, acc, load, c6s, share, last_line, as_built, KAPPA, CONFIG, C6S)
import share as SH      # noqa: E402  (the share reader; handoff_look.py's arithmetic)

# ------------------------------------------------------------------------------------------------ the preregistration
SNAP = "run-e26a50dc3"
SEEDS = (1301, 1302, 1303, 1304)
DEPTH, PER, K_CTX, T_CTX = 256, 120, 8, 2
MARKS = (96, 120)
BANDS6, BANDS7, REG = 6, 7, 128
START = f"R-C1c, R-C0, SH-C1 and F-C0 hold; 11.270 starts from {SNAP}"
DONE = "11.270 done"
# V256
MIN_VALID = 3                      # at least 3 of the 4 runs of each arm valid at 96 and 120 (R.valid: slots <= 120, nulls <= 0.35, contexts, fillers >= 0.95)
# H-BOUND, PHYSICS
KAPPA, EPS = R.KAPPA, 1e-9         # the largest answer column at most 2
# WEAR
WEAR_MAX = 0.01                    # at most this share of the searches accept nothing over 96 to 120, on every run
WEAR_FORECAST = 0.001              # the hand-off's value: under this
# SHARE-6, SHARE-7: the arm's mean s2 (96)
SHARE6 = (0.026, 0.044)            # the hand-off's value 0.035
SHARE7 = (0.045, 0.066)            # 0.054
# BAND-6
BAND6_W5 = (0.15, 0.30)            # band 5's mean weight (0.22)
BAND6_LOW_SUM_MAX = 0.03           # the mean weights of bands 0 to 4 sum to at most this (0.01)
# BAND-7
BAND7_W6_MIN = 0.12                # band 6's mean weight at least (0.20)
BAND7_P6 = (0.10, 0.19)            # band 6's share of the reading's power (0.14)
BAND7_RATIO_MIN = 1.25             # the ratio of the arms' mean s2 (1.54)
# ARM-ACC: one-sided 95% lower limit of the paired difference at 120, seven bands less six; t by number of pairs
T_ARM = {4: 2.353, 3: 2.920}
ARM_MIN_PAIRS = 3
# prereg_256.out section 2: (at 96, at 120)
TABLE = [("no cost past 64 back", (0.738, 0.843)), ("the power law, either arm", (0.547, 0.679)),
         ("the hand-off, six bands, low", (0.403, 0.508)), ("the hand-off, six bands, high", (0.381, 0.476)),
         ("the hand-off, seven bands", (0.611, 0.740))]
K_CURVE = 3.252


# ------------------------------------------------------------------------------------------------ prereg_256.py's curve
def curve(P, c):
    """prereg_256.py (studies/d1270_rung256), curve(): the shared curve with top 1 and k 3.252. Copied, not imported:
    that file runs its whole analysis when imported."""
    return 0.25 + 0.75 / (1.0 + 2.0 ** (-K_CURVE * (np.log2(P) - c)))


def fit(points):
    """prereg_256.py fit(), verbatim: the shift c that minimizes the unweighted squared error on [(P, accuracy)]
    (golden section on [2, 12])."""
    f = lambda c: sum((curve(P, c) - a) ** 2 for P, a in points)  # noqa: E731
    lo, hi, g = 2.0, 12.0, (np.sqrt(5.0) - 1.0) / 2.0
    for _ in range(200):
        a, b = hi - g * (hi - lo), lo + g * (hi - lo)
        lo, hi = (lo, b) if f(a) < f(b) else (a, hi)
    return 0.5 * (lo + hi)


# ------------------------------------------------------------------------------------------------ the arms
def arms():
    """X (the ladder's configuration, the rung's file), X6 = X + write_keys none, X7 = X6 + bank_bells 7 + bank 896."""
    x = R.as_built()
    x6 = dict(x, write_keys="none")
    x7 = dict(x6, bank_bells=7, bank=896)
    return x, x6, x7


def names(arm):
    return [f"S{arm}_256_{s}" for s in SEEDS]


ALL = names(6) + names(7)


def arm_of(name):
    return 6 if name.startswith("S6_") else 7


def seed_of(name):
    return int(name.split("_")[2])


# ------------------------------------------------------------------------------------------------ smoke
def load_org(pkl, studies):
    """A trained organism's pickle, loaded as replay.load does: the snapshot's d1213_law/run_probe.py is imported (its
    imports install the vocabulary world and the package paths), then pickle.load. Nothing is run."""
    import pickle
    os.environ.setdefault("HISTORY_VOCAB", "16")
    p = os.path.join(studies, "d1213_law")
    if p not in sys.path:
        sys.path.insert(0, p)
    import run_probe  # noqa: F401
    with open(pkl, "rb") as f:
        return pickle.load(f)


def smoke(d, depth=None):
    depth = DEPTH if depth is None else depth
    sm = f"{d}/smoke"
    spec = {"S256_6": (6, BANDS6), "S256_7": (7, BANDS7)}
    ext = (".json", ".json.law.json", ".json.trace.npz", ".final.pkl", ".json.cert.json")
    missing = [f"{sm}/{n}{e}" for n in spec for e in ext if not os.path.exists(f"{sm}/{n}{e}")]
    if missing:
        print("missing:", ", ".join(missing))
        return 1
    x, x6, x7 = arms()
    cfg = {"S256_6": x6, "S256_7": x7}
    ok, bok, checks, bchecks = True, True, [], []

    def check(label, good):
        nonlocal ok
        ok &= bool(good)
        checks.append(f"{label}: {'ok' if good else 'FAIL'}")

    def bcheck(label, good):
        nonlocal bok
        bok &= bool(good)
        bchecks.append(f"{label}: {'ok' if good else 'FAIL'}")
    traces = {}
    try:
        for n, (arm, nb) in spec.items():
            j = json.load(open(f"{sm}/{n}.json"))
            lw = json.load(open(f"{sm}/{n}.json.law.json"))
            z = np.load(f"{sm}/{n}.json.trace.npz")
            tr = {k: np.asarray(z[k]) for k in z.files}
            cert = json.load(open(f"{sm}/{n}.json.cert.json"))
            traces[n] = tr
            per = int(j.get("per_combo", -1))
            check(f"{n}: the run's JSON records depth {j.get('depth')} (asked {depth})", j.get("depth") == depth)
            check(f"{n}: the law file records depth {lw.get('depth')}", lw.get("depth") == depth)
            check(f"{n}: the certificate records depth {cert.get('depth')}", cert.get("depth") == depth)
            meta = tr.get("meta", np.zeros(0))
            check(f"{n}: the trace's meta {meta.tolist()} (seed, K, depth, per combination, noise tag; asked [105, {K_CTX}, {depth}, 2, 0])",
                  meta.tolist() == [105, K_CTX, depth, 2, 0])
            check(f"{n}: fillers in the JSON {len(j.get('fillers', []))} (asked {depth - 1})", len(j.get("fillers", [])) == depth - 1)
            check(f"{n}: per combination {per} (asked 2)", per == 2)
            check(f"{n}: the law file's checkpoints {[int(c['P']) for c in lw.get('checkpoints', [])]} (asked [1, 2])",
                  [int(c["P"]) for c in lw.get("checkpoints", [])] == [1, 2])
            pres = tr.get("pres", np.zeros((0, 5), int))
            n_trials = 16 * per
            good = pres.ndim == 2 and pres.shape == (n_trials * (depth + 1), 5)
            if good:
                trials = pres[:, 0]
                good = bool(trials.min() >= 0) and np.array_equal(np.bincount(trials, minlength=n_trials),
                                                                   np.full(n_trials, depth + 1))
            if good:
                good = all(np.array_equal(np.sort(pres[trials == t, 1]), np.arange(depth + 1)) for t in range(n_trials))
            check(f"{n}: training presentations {pres.shape[0]}: {depth + 1} in each of {n_trials} trials, positions 0-{depth}", good)
            for P in (1, 2):
                rd, rows = tr.get(f"ck{P}_reading"), tr.get(f"ck{P}_rows")
                good = rd is not None and rows is not None and rd.ndim == 2 and rd.shape[1] == nb * REG \
                    and not np.isnan(rd).any() and rows.shape == (16, 6) and rd.shape[0] == 16
                check(f"{n}: checkpoint {P}: readings {None if rd is None else rd.shape}, rows {None if rows is None else rows.shape}"
                      f" (asked 16 x {nb * REG} with no gap, 16 x 6)", good)
            check(f"{n}: the recorded configuration is its arm's (X{arm}: the ladder's + write_keys none"
                  + (", bank_bells 7, bank 896)" if arm == 7 else ")"), j.get("extra") == cfg[n])
            check(f"{n}: noise tag {j.get('noise_tag', 0)} (asked 0)", j.get("noise_tag", 0) == 0)
            check(f"{n}: the certificate's replay identical {cert.get('replay_identical')}", cert.get("replay_identical") is True)
            check(f"{n}: the certificate's answer bound holds {cert.get('bound', {}).get('holds')}",
                  cert.get("bound", {}).get("holds") is True)
            cols = [c.get("max_answer_column") for c in lw.get("checkpoints", [])]
            check(f"{n}: largest answer column at each checkpoint {['%.3f' % c if c is not None else None for c in cols]} (at most 2)",
                  all(c is not None and c <= KAPPA + EPS for c in cols))
            rc, text = R.c6s([f"{sm}/{n}.json"])
            check(f"{n}: the physics audit (judge_c6s.py)", rc == 0)
            if rc:
                checks.append(text[-1500:])
        # B-C0
        rd7 = traces["S256_7"].get("ck1_reading")
        bcheck(f"the seven-band smoke's recorded reading has {None if rd7 is None else rd7.shape[1]} values (asked 896)",
               rd7 is not None and rd7.ndim == 2 and rd7.shape[1] == 896)
        e6, e7 = load_org(f"{sm}/S256_6.final.pkl", STUDIES), load_org(f"{sm}/S256_7.final.pkl", STUDIES)
        r6, r7 = list(map(float, e6.bank_rates)), list(map(float, e7.bank_rates))
        bcheck(f"the six-band organism: bank {e6.bank} (asked 768), {len(r6)} bank_rates (asked 6)", e6.bank == 768 and len(r6) == 6)
        bcheck(f"the seven-band organism: bank {e7.bank} units (asked 896), {len(r7)} bank_rates (asked 7), "
               f"{e7.bank / max(len(r7), 1):.1f} units a band (asked 128)", e7.bank == 896 and len(r7) == 7 and e7.bank // len(r7) == REG)
        bs = getattr(e7.substrate, "bank_state", None)
        bcheck(f"the seven-band organism's bank state has {None if bs is None else bs.shape[-1]} columns (asked 896)",
               bs is not None and bs.shape[-1] == 896)
        first = len(r7) >= 6 and len(r6) == 6 and all(math.isclose(a, b, rel_tol=1e-9) for a, b in zip(r7[:6], r6))
        bcheck(f"the seven-band organism's first six rates equal the six-band organism's ({['%.6g' % v for v in r7[:6]]} against "
               f"{['%.6g' % v for v in r6]})", first)
        third = len(r7) == 7 and math.isclose(r7[6], r7[5] / 3.0, rel_tol=1e-9)
        bcheck(f"the seventh rate {r7[6] if len(r7) == 7 else None} is a third of the sixth {r7[5] if len(r7) > 5 else None}", third)
    except Exception as e:  # noqa: BLE001
        print(f"unreadable: {e!r}")
        return 1
    print("R-C2: the two 256-back smokes (no accuracy is read)")
    print("\n".join("   " + c for c in checks))
    print("B-C0: the seven-band bank")
    print("\n".join("   " + c for c in bchecks))
    print("R-C2 and B-C0 HOLD" if ok and bok else "FAILS: " + " and ".join(
        k for k, v in (("R-C2", ok), ("B-C0", bok)) if not v))
    return 0


# ------------------------------------------------------------------------------------------------ lines: loading
def failed_runs(d):
    """Runs the driver gave up on after one rerun (D/failed_runs.txt, one name a line): INVALID, dropped, files not required."""
    f = f"{d}/failed_runs.txt"
    names_ = [x.strip() for x in open(f).read().splitlines() if x.strip()] if os.path.exists(f) else []
    unknown = [n for n in names_ if n not in ALL]
    if unknown:
        raise ValueError(f"failed_runs.txt names {unknown}, which are not runs of this rung")
    return names_


def needed(d):
    gone = failed_runs(d)
    need = [f"{d}/runs/{n}{e}" for n in ALL if n not in gone for e in (".json", ".json.law.json", ".json.trace.npz", ".json.cert.json", ".final.pkl")]
    need += [f"{d}/smoke/{x}.txt" for x in ("rc0", "rc1c", "rc1", "lc2", "rc2", "shc1")] + [f"{d}/snapshot.txt", R.CONFIG, R.C6S]
    return [f for f in need if not os.path.exists(f)]


def records(r, extra):
    """judge_128.records, as 11.270's runs: the arm's configuration, 256 back, 120 per combination, noise tag 0, the run's
    seed, K 8, T 2, checkpoints 96 and 120, meta, 255 fillers."""
    j, lw, cert = r["json"], r["lawfile"], r["cert"]
    s = seed_of(r["name"])
    bad = []
    if j.get("extra") != extra:
        bad.append("configuration")
    if j.get("depth") != DEPTH or lw.get("depth") != DEPTH or cert.get("depth") != DEPTH:
        bad.append(f"depth {j.get('depth')}/{lw.get('depth')}/{cert.get('depth')}")
    if j.get("per_combo") != PER or lw.get("per_combo") != PER:
        bad.append(f"per combination {j.get('per_combo')}")
    if j.get("noise_tag", 0) != 0 or lw.get("noise_tag", 0) != 0:
        bad.append(f"noise tag {j.get('noise_tag', 0)}")
    if j.get("seed") != s or lw.get("seed") != s:
        bad.append(f"seed {j.get('seed')}")
    if (j.get("K"), j.get("T")) != (K_CTX, T_CTX) or (lw.get("K"), lw.get("T")) != (K_CTX, T_CTX):
        bad.append(f"K, T {j.get('K')}, {j.get('T')}")
    if sorted(r["law"]) != list(MARKS):
        bad.append(f"checkpoints {sorted(r['law'])}")
    if r["trace"]["meta"].tolist() != [s, K_CTX, DEPTH, PER, 0]:
        bad.append(f"meta {r['trace']['meta'].tolist()}")
    if len(j.get("fillers", [])) != DEPTH - 1:
        bad.append(f"fillers {len(j.get('fillers', []))}")
    for P in MARKS:
        if f"ck{P}_reading" not in r["trace"] or f"ck{P}_rows" not in r["trace"]:
            bad.append(f"no ck{P}_reading or ck{P}_rows")
        if "filler" not in r["law"].get(P, {}).get("eval", {"filler": 0}):   # R.valid would count a missing field as valid
            bad.append(f"checkpoint {P} has no filler field")
    return bad


def controls(d, runs, x6, x7):
    sm, out = f"{d}/smoke", []
    spec = (("R-C0 (the arms are the ladder's configuration plus exactly the stated keys)", "rc0.txt", "R-C0 HOLDS"),
            ("R-C1c (run_probe.py and read_cert.py are the ladder snapshot's, byte for byte)", "rc1c.txt", "R-C1c HOLDS"),
            ("SH-C1 (share.py reproduces 11.266's stored numbers for C64f and C128d)", "shc1.txt", "SH-C1 HOLDS"),
            ("R-C1 (as built, this snapshot is the ladder's code, bit for bit, at 4 back)", "rc1.txt", "K-C1 HOLDS"),
            ("L-C2 (one write under write_keys none leaves the key rows alone)", "lc2.txt", "L-C2 HOLDS"),
            ("R-C2 and B-C0 (the 256-back smokes completed; the seven-band bank is 896 units in seven bands of 128)", "rc2.txt",
             "R-C2 and B-C0 HOLD"))
    ok = True
    for label, f, want in spec:
        good = R.last_line(f"{sm}/{f}") == want
        ok &= good
        out.append(f"{label}: {'holds' if good else 'FAILS'}")
    wrong = []
    for n, r in runs.items():
        b = records(r, x6 if arm_of(n) == 6 else x7)
        if b:
            wrong.append(f"{n} ({', '.join(b)})")
    out.append("R-C3 (every output records its arm, 256 back, 120 per combination, noise tag 0, checkpoints 96/120): "
               + ("holds" if not wrong else "FAILS on " + "; ".join(wrong[:4]) + (f" (+{len(wrong) - 4})" if len(wrong) > 4 else "")))
    ok &= not wrong
    snap = open(f"{d}/snapshot.txt").read().strip()
    rows = open(f"{d}/run_256.log").read().splitlines()
    started = any(line.rstrip().endswith(START) for line in rows)
    f0 = snap == SNAP and started
    out.append(f"F-C0 (snapshot.txt holds {SNAP}: {'yes' if snap == SNAP else 'NO, ' + repr(snap)}; the log records \"{START}\": "
               f"{'yes' if started else 'NO'}): {'holds' if f0 else 'FAILS'}")
    return ok and f0, out


# ------------------------------------------------------------------------------------------------ lines: judging
def tstat(diffs):
    n = len(diffs)
    m = float(np.mean(diffs))
    se = float(np.std(diffs, ddof=1) / math.sqrt(n))
    return m, se, m - T_ARM[n] * se


def judge(d):
    """Returns (lines, all_hold). Raises on a malformed or missing file (the caller exits 2)."""
    x, x6, x7 = arms()
    out = []
    gone = failed_runs(d)
    live = [n for n in ALL if n not in gone]
    runs = {n: R.load(f"{d}/runs", n) for n in live}
    ok_c, text = controls(d, runs, x6, x7)
    out.append("11.270: THE 256-BACK RUNG (six bands against seven, seeds 1301 to 1304)")
    out.append("CONTROLS")
    out += ["   " + t for t in text]
    if not ok_c:
        out.append("A control fails: the lines are not read.")
        return out, False
    res = {}
    notes = {}
    # ---- V256
    valid = {n: (n in runs and all(R.valid(runs[n]["law"][P])[0] for P in MARKS)) for n in ALL}
    out.append("V256 (at least 3 of the 4 runs of each arm valid at 96 and 120: slots <= 120, nulls <= 0.35, contexts and fillers >= 0.95)")
    for n in gone:
        out.append(f"   {n}: did not finish after one rerun (listed in failed_runs.txt): INVALID  (DROPPED from every statistic)")
    for n in live:
        parts = []
        for P in MARKS:
            ck = runs[n]["law"][P]
            v, nl = R.valid(ck)
            parts.append(f"P{P} slots {ck['in_use']} nulls {nl:.3f} contexts {ck['eval']['context']:.3f} fillers "
                         f"{ck['eval'].get('filler', 1.0):.3f} {'ok' if v else 'INVALID'}")
        out.append(f"   {n}: " + "; ".join(parts) + ("" if valid[n] else "  (DROPPED from every statistic)"))
    A6 = [n for n in names(6) if valid[n]]
    A7 = [n for n in names(7) if valid[n]]
    pairs = [s for s in SEEDS if valid[f"S6_256_{s}"] and valid[f"S7_256_{s}"]]
    dropped = [n for n in ALL if not valid[n]]
    if gone:
        out.append(f"   did not finish after one rerun (dropped, files not read): {gone}")
    res["V256"] = len(A6) >= MIN_VALID and len(A7) >= MIN_VALID
    out.append(f"V256 (six-band {len(A6)} of 4 valid, seven-band {len(A7)} of 4; dropped: {dropped if dropped else 'none'}; "
               f"valid pairs {len(pairs)}): {'HOLDS' if res['V256'] else 'FAILS'}")
    if not res["V256"]:
        out.append("H-BOUND, PHYSICS, WEAR, SHARE-6, SHARE-7, BAND-6, BAND-7, ARM-ACC: not read (V256 fails)")
        out.append("per run, as measured (no line): " + "; ".join(
            f"{n}: " + " ".join(f"{R.acc(runs[n]['law'][P]):.3f}" for P in MARKS) + ("" if valid[n] else " (dropped)") for n in live))
        return out + ["NOT HELD: V256 (nothing is concluded about the forms)"], False
    # ---- H-BOUND (every run of the eight: an integrity check, not a statistic)
    bad = []
    for n in live:
        r = runs[n]
        cols = [r["law"][P].get("max_answer_column") for P in MARKS]
        acted = r["law"][120]["stats"].get("answer_gain_cut", 0) > 0
        if any(c is None or not (c <= KAPPA + EPS) for c in cols) or not r["cert"]["bound"]["holds"] or not acted:
            bad.append(n)
    res["H-BOUND"] = not bad
    out.append(f"H-BOUND (largest answer column <= 2 at 96, at 120 and in the certificate, and the bound acted, on every run of the "
               f"eight): {'HOLDS' if not bad else 'FAILS on ' + ', '.join(bad)}")
    # ---- PHYSICS (the eight)
    rc, ptext = R.c6s([f"{d}/runs/{n}.json" for n in live])
    res["PHYSICS"] = rc == 0
    out.append(f"PHYSICS (judge_c6s.py on the eight): {'PASSES' if rc == 0 else 'FAILS'}")
    if rc:
        out.append(ptext[-1200:].replace(d, "D1270"))
    # ---- WEAR (the eight)
    wear = {n: R.share(runs[n]["law"], 96, 120) for n in live}
    badw = [n for n in live if not wear[n] <= WEAR_MAX]
    res["WEAR"] = not badw
    out.append("WEAR (the share of searches that accept nothing over 96 to 120, on every run; asked at most "
               f"{WEAR_MAX}; the hand-off's value under {WEAR_FORECAST}): " + ", ".join(f"{n} {wear[n]:.4f}" for n in live)
               + f": {'HOLDS' if not badw else 'FAILS on ' + ', '.join(badw)}")
    # ---- the share lines
    m96 = {n: SH.measure(f"{d}/runs/{n}.json", 96) for n in live}
    m120 = {n: SH.measure(f"{d}/runs/{n}.json", 120) for n in live}
    widths = [n for n in live if m96[n]["nb"] != (6 if arm_of(n) == 6 else 7) or m120[n]["nb"] != m96[n]["nb"]]
    if widths:
        raise ValueError(f"reading widths are not the arm's: {widths}")
    s2_6 = [m96[n]["s2"] for n in A6]
    s2_7 = [m96[n]["s2"] for n in A7]
    mean6, mean7 = float(np.mean(s2_6)), float(np.mean(s2_7))
    res["SHARE-6"] = SHARE6[0] <= mean6 <= SHARE6[1]
    res["SHARE-7"] = SHARE7[0] <= mean7 <= SHARE7[1]
    out.append(f"SHARE-6 (the six-band arm's mean s2 at 96 in [{SHARE6[0]}, {SHARE6[1]}]; the hand-off 0.035): mean {mean6:.4f} over "
               f"{len(A6)} runs ({', '.join(f'{v:.4f}' for v in s2_6)}): {'HOLDS' if res['SHARE-6'] else 'FAILS'}"
               + ("" if res["SHARE-6"] else (" (below)" if mean6 < SHARE6[0] else " (above)")))
    out.append(f"SHARE-7 (the seven-band arm's mean s2 at 96 in [{SHARE7[0]}, {SHARE7[1]}]; the hand-off 0.054): mean {mean7:.4f} over "
               f"{len(A7)} runs ({', '.join(f'{v:.4f}' for v in s2_7)}): {'HOLDS' if res['SHARE-7'] else 'FAILS'}"
               + ("" if res["SHARE-7"] else (" (below)" if mean7 < SHARE7[0] else " (above)")))
    w6 = np.mean([m96[n]["weight"] for n in A6], axis=0)
    p6 = np.mean([m96[n]["power"] for n in A6], axis=0)
    w7 = np.mean([m96[n]["weight"] for n in A7], axis=0)
    p7 = np.mean([m96[n]["power"] for n in A7], axis=0)
    low = float(w6[:5].sum())
    res["BAND-6"] = BAND6_W5[0] <= w6[5] <= BAND6_W5[1] and low <= BAND6_LOW_SUM_MAX
    out.append(f"BAND-6 (six-band arm: band 5's mean weight in [{BAND6_W5[0]}, {BAND6_W5[1]}] and the weights of bands 0 to 4 sum to at "
               f"most {BAND6_LOW_SUM_MAX}; the hand-off 0.22, 0.01): band 5 {w6[5]:.3f}, bands 0-4 sum {low:.4f}; weights "
               + " ".join(f"{v:.3f}" for v in w6) + f": {'HOLDS' if res['BAND-6'] else 'FAILS'}")
    sixth = f"s2(seven) above s2(six) on every paired seed, the ratio of the arms' mean s2 at least {BAND7_RATIO_MIN}"
    diffs_s2 = {s: m96[f"S7_256_{s}"]["s2"] - m96[f"S6_256_{s}"]["s2"] for s in pairs}
    above = bool(pairs) and all(v > 0 for v in diffs_s2.values())
    ratio = mean7 / mean6
    w_ok, p_ok = w7[6] >= BAND7_W6_MIN, BAND7_P6[0] <= p7[6] <= BAND7_P6[1]
    res["BAND-7"] = bool(w_ok and p_ok and above and ratio >= BAND7_RATIO_MIN)
    if not pairs:
        res["BAND-7"] = False
        notes["BAND-7"] = "BAND-7: not judged (no valid pair): nothing is concluded from it"
    out.append(f"BAND-7 ({len(pairs)} valid pairs used for the paired clause; seven-band arm: band 6's mean weight at least {BAND7_W6_MIN} and its power share in [{BAND7_P6[0]}, {BAND7_P6[1]}]; "
               f"{sixth}; the hand-off 0.20, 0.14, 1.54): band 6 weight {w7[6]:.3f} ({'ok' if w_ok else 'FAIL'}), power share {p7[6]:.3f} "
               f"({'ok' if p_ok else 'FAIL'}); s2(seven) less s2(six) by seed " + (", ".join(f"{s}: {v:+.4f}" for s, v in diffs_s2.items()) or "no valid pair")
               + f" ({'ok' if above else 'FAIL'}); ratio {ratio:.3f} ({'ok' if ratio >= BAND7_RATIO_MIN else 'FAIL'}); weights "
               + " ".join(f"{v:.3f}" for v in w7) + f": {'HOLDS' if res['BAND-7'] else 'FAILS'}")
    if not pairs:
        out.append(notes["BAND-7"])
    # ---- ARM-ACC
    dif = [R.acc(runs[f"S7_256_{s}"]["law"][120]) - R.acc(runs[f"S6_256_{s}"]["law"][120]) for s in pairs]
    if len(pairs) >= ARM_MIN_PAIRS:
        m, se, lower = tstat(dif)
        res["ARM-ACC"] = lower > 0
        out.append(f"ARM-ACC (the paired difference in accuracy at 120, seven bands less six, one-sided 95% lower limit above 0; t "
                   f"{T_ARM[len(pairs)]} for {len(pairs)} pairs; the hand-off +0.23 to +0.26): pairs " + ", ".join(
                       f"{s}: {v:+.3f}" for s, v in zip(pairs, dif)) + f"; mean {m:+.3f}, se {se:.3f}, lower limit {lower:+.3f}: "
                   f"{'HOLDS' if res['ARM-ACC'] else 'FAILS'}")
    else:
        res["ARM-ACC"] = False
        out.append("ARM-ACC: not judged (fewer than 3 valid pairs): nothing is concluded from it")
        notes["ARM-ACC"] = "ARM-ACC: not judged (fewer than 3 valid pairs): nothing is concluded from it"
    out.append("   with 4 pairs and a paired sd near 0.09 to 0.12 this line detects a difference of about 0.11 or more; a failure excludes a "
               "difference as large as the hand-off's (+0.23 to +0.26), not a smaller one")
    # ---------------------------------------------------------------------------------------------- described, no line
    out.append("DESCRIBED, NO LINE")
    out.append("   per run: accuracy at 96 / 120, shift fitted to those two points (prereg_256.py's fit), s2 at 120, slots in use at 120, "
               "certified share")
    for n in live:
        a = [R.acc(runs[n]["law"][P]) for P in MARKS]
        c = fit([(P, v) for P, v in zip(MARKS, a)])
        cs = runs[n]["cert"].get("share_certified")
        out.append(f"      {n}: {a[0]:.3f} / {a[1]:.3f}; shift {c:.3f}; s2(120) {m120[n]['s2']:.4f}; slots {runs[n]['law'][120]['in_use']}; "
                   f"certified share {'n/a' if cs is None else format(float(cs), '.3f')}" + ("" if valid[n] else "  (invalid, dropped)"))
    lv = {}
    for label, grp in (("six bands", A6), ("seven bands", A7)):
        lv[label] = [float(np.mean([R.acc(runs[n]["law"][P]) for n in grp])) for P in MARKS]
        out.append(f"   {label}: mean accuracy at 96 / 120 {lv[label][0]:.3f} / {lv[label][1]:.3f} over {len(grp)} valid runs; "
                   f"mean shift {np.mean([fit([(P, R.acc(runs[n]['law'][P])) for P in MARKS]) for n in grp]):.3f}; mean s2 at 120 "
                   f"{np.mean([m120[n]['s2'] for n in grp]):.4f}; mean certified share "
                   f"{np.mean([float(runs[n]['cert']['share_certified']) for n in grp if runs[n]['cert'].get('share_certified') is not None]):.3f}")
    out.append("   the preregistered table (prereg_256.out, cell means over the four seeds): at 96 / at 120")
    for label, (a96, a120) in TABLE:
        out.append(f"      {label}: {a96:.3f} / {a120:.3f}")
    out.append(f"   measured: six bands {lv['six bands'][0]:.3f} / {lv['six bands'][1]:.3f}; seven bands {lv['seven bands'][0]:.3f} / "
               f"{lv['seven bands'][1]:.3f}; difference at 120 (paired valid seeds) "
               + (f"{float(np.mean(dif)):+.3f}" if dif else "n/a"))
    # ---------------------------------------------------------------------------------------------- the verdict
    order = ["V256", "H-BOUND", "PHYSICS", "WEAR", "SHARE-6", "SHARE-7", "BAND-6", "BAND-7", "ARM-ACC"]
    bad = [k for k in order if not res[k]]
    if not bad:
        out.append("THE FIVE LINES HOLD: the share fell with six bands as the hand-off says, a seventh band restored it, and the "
                   "seven-band arm learned more")
        return out, True
    first4 = [k for k in bad if k in order[:4]]
    out.append("NOT HELD: " + ", ".join(notes[k] if k in notes else k for k in bad) + ("; one of the first four fails: nothing is concluded about the forms" if first4 else ""))
    return out, False


def lines(d):
    log = os.path.join(d, "run_256.log")
    rows = [x for x in open(log).read().splitlines() if x.strip()] if os.path.exists(log) else []
    if not (rows and rows[-1].rstrip().endswith(DONE) and any(x.rstrip().endswith(START) for x in rows)):
        print(f"11.270 is not done (or its log has no start line): nothing is judged on a part")
        return 1
    miss = needed(d)
    if miss:
        print("not complete; missing: " + ", ".join(m.replace(d, "D1270") for m in miss[:12]) + f" ({len(miss)} files)")
        return 1
    try:
        out, ok = judge(d)
    except Exception as e:  # noqa: BLE001
        print("malformed or missing: " + repr(e).replace(d, "D1270"))
        return 2
    print("\n".join(out))
    return 0 if ok else 3


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("smoke", "lines"):
        print(__doc__)
        sys.exit(2)
    sys.exit((smoke if sys.argv[1] == "smoke" else lines)(sys.argv[2]))
