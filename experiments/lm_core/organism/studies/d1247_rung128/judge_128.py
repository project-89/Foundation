"""11.247 (DRAFT; the entry number is the lead's): THE 128-BACK RUNG'S SMOKE CONTROL AND ITS LINES, as preregistered
(written before any 128-back run of this arm exists). Arm: FCXP0KS as built (fcxp0ks_r128.json, the ladder's file byte
for byte). Runs: C128d_{105,106}_t{0,1,2} (128 back, 120 per combination, checkpoints 48 and 96, trained organism and
certificate); the lever pair C128L_{105,106}_t0 (write_keys "none"; described only); the smoke S128.

  judge_128.py smoke D_DIR
      R-C2, on the driver's smoke run S128 (seed 105, 128 back, 2 per combination, checkpoint 1, one evaluation trial
      per combination): the run completed (JSON, law file, trace, trained organism, certificate) and recorded 128 back
      everywhere it records a depth; 127 fillers; 129 presentations with positions 0-128 in every training trial;
      readings of 6 x 128 columns at both checkpoints; the as-built configuration and noise tag 0; the certificate's
      replay identical and the answer bound held; the physics audit (judge_c6s.py) passes. No accuracy is read or
      printed. The last line is "R-C2 HOLDS" or "R-C2 FAILS" (the driver reads it). Exit status 1 only when a file is
      missing or unreadable.

  judge_128.py lines D_DIR [C64_DIR] [--dry]
      Nothing is judged on a part: with a file missing or unreadable the script prints which and stops (status 1);
      otherwise it exits 0, whatever the verdicts. C64_DIR (default d1215/runs64_ks) holds C64d, the 64-back cell on the
      same seeds and noise paths, which the described comparisons pair with.
      Controls (read first; if one fails, no line is read): R-C0, R-C1c, R-C1, R-C2 (the driver's files) and R-C3 (the
      records: every C128d output records the as-built configuration, 128 back, 120 per combination, its noise tag
      and checkpoints 48, 96, 120; every C128L output the lever's configuration and noise tag 0).
      M120 is the mean over the six C128d runs of the target accuracy at 120 per combination (each run's own
      evaluation, the last checkpoint of its .law.json).
      V128        every C128d run is valid at 48, 96 and 120 (judge_1214.valid: slots <= 120 of 128, nulls <= 0.35,
                  contexts and fillers >= 0.95).
      H-BOUND128  on every C128d run the largest answer column is at most 2 + 1e-9 at every checkpoint and in the
                  certificate, and the bound acted (answer_gain_cut > 0 at 120).
      PHYSICS128  judge_c6s.py passes on the six.
      SHAPE128    with A and k at the soft ladder's fit (1.000, 3.252), one free shift fitted to the six's cell means
                  at 48, 96 and 120 (weights n / variance, the variance floored at 0.03^2, judge_1214's) leaves
                  chi^2 <= 5.99 (2 dof, 95%).
      C128-OLD    11.215's fit (16-32 back, beta 0.439): M120 in [0.493, 0.802].
      C128-F1     the power law refitted on 16-64 back (beta 0.236): M120 in [0.749, 0.916], M120 >= 0.70, V128.
      C128-BOUND  M120 >= 0.749 (F1's lower 90% end, one-sided 95%), V128.
      C128-BAND   the hand-off model: M120 in [0.77, 0.94] (BAND-ACC) AND the cell mean between-context share of
                  band 5 above band 4's in the evaluation readings at 96 (BAND-SIG). BAND-LEVELS reported beside it.
      Tiers: LAW (development leg) = V128, H-BOUND128, PHYSICS128, SHAPE128, C128-F1. BOUND = V128, H-BOUND128,
      PHYSICS128, SHAPE128, C128-BOUND. Otherwise none.
      Described, no line: every curve, by seed; paired with C64d by (seed, path); the shift and the step from 64 back;
      M96 and M48 against each prediction; the rivals F0, F2, F3, F4; slots, homes, memories per target; the
      certificate's shares; the share of searches that accept nothing against the wear forecast; the lever pair;
      every run's band shares; hours.
      --dry: stand-ins only. The controls are reported but do not stop the script, and judge_lines.json is not written.

Sources of every threshold (each written before any 128-back run): DESIGN 11.215 (the soft ladder fit, 23306-23308;
H-CONFIRM's 0.70 floor, 23342); the old fit's interval at 128 back computed with judge_1214.py's P_c method
(research_2026-11-12/rung128/scratch/predictions.py, which reproduces 11.215's committed 64-back interval [0.730, 0.899]
exactly); workers_2026-11-11/law_data_first.md:275 (F1 and its rivals; law_data_first/analysis2.out section 3);
workers_2026-11-11/law_mechanism_first.md:332-341 (the band model; law_mechanism_first/predict128.out, handoff2.out);
law_mechanism_first/wear128.out (the wear forecast)."""
import json
import math
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
C6S = os.path.join(HERE, "..", "d1215_homeostasis", "judge_c6s.py")
CONFIG = os.path.join(HERE, "fcxp0ks_r128.json")
C64 = "/Users/parzival/workspace/foundation-runs/d1215/runs64_ks"
DEPTH, PER, K_CTX, R_REG, BANDS = 128, 120, 8, 128, 6
SEEDS, PATHS, MARKS = (105, 106), (0, 1, 2), (48, 96, 120)
MAIN = [f"C128d_{s}_t{t}" for s in SEEDS for t in PATHS]
LEVER = [f"C128L_{s}_t0" for s in SEEDS]
REF = [f"C64d_{s}_t{t}" for s in SEEDS for t in PATHS]
KAPPA, EPS = 2.0, 1e-9
A_FIT, K_FIT = 1.000, 3.252          # the soft ladder's shared shape (DESIGN 23306)
MIN_ACC = 0.70                       # 11.215's H-CONFIRM-dev floor (DESIGN 23342)
SHAPE_CHI2 = 5.99                    # chi^2, 2 dof, 95%
OLD = (0.647, 0.493, 0.802)          # 11.215's fit at (128, 120): point, 90% interval (predictions.out)
F1 = (0.840, 0.749, 0.916)           # law_data_first.md:275
BAND = (0.861, 0.77, 0.94)           # law_mechanism_first.md:334 (point: predict128.out central)
P96 = {"OLD": (0.515, 0.371, 0.659), "F1": (0.731, 0.635, 0.820), "BAND": (0.76, 0.65, 0.87)}
RIVALS = {"F2 log": (0.850, 0.758, 0.929), "F4 saturating": (0.883, 0.799, 0.939), "F0 flat after 64": (0.942, None, None),
          "F3 linear": (0.779, 0.687, 0.862)}   # law_data_first.md:275 / analysis2.out section 3
STEPS = {"OLD": 0.439, "F1": 0.236, "BAND": 0.218, "F4": 0.085, "F0": 0.0}
LEVELS = {3: (None, 0.002), 4: (0.013, 0.026), 5: (0.030, 0.045)}   # law_mechanism_first.md:340
S2_RANGE = (0.048, 0.061)            # law_mechanism_first.md:339
WEAR = {105: (0.0025, 0.0835, 0.2303), 106: (0.0041, 0.1076, 0.2666)}   # wear128.out, as built: 0-48, 48-96, 96-120
WEAR_RUN = (0.12, 0.45)              # law_mechanism_first.md:337, each as-built run over 96-120
LEVER_TOL = 0.05                     # law_mechanism_first.md:334, the lever's mean within this of as built


def valid(ck):
    """judge_1214.valid, verbatim (studies/d1213_law/judge_1214.py:67-71); copied, not imported, because judge_1214
    imports scipy at module level."""
    nl = max(ck["shuffled"]["target"], ck["frozen"]["target"])
    ok = (ck["in_use"] <= 120 and nl <= 0.35 and ck["eval"]["context"] >= 0.95
          and ck["eval"].get("filler", 1.0) >= 0.95)
    return ok, nl


def acc(ck):
    return float(ck["eval"]["target"])


def last_line(path):
    lines = [x for x in open(path).read().splitlines() if x.strip()] if os.path.exists(path) else []
    return lines[-1] if lines else ""


def as_built():
    return json.load(open(CONFIG))


def c6s(paths):
    r = subprocess.run([sys.executable, C6S] + paths, capture_output=True, text=True)
    v = [x for x in r.stdout.splitlines() if x.startswith(("C6S PASSES", "C6S FAILS"))]
    if not v or (r.returncode == 0) != v[-1].startswith("C6S PASSES"):
        raise RuntimeError("judge_c6s.py gave no verdict:\n" + (r.stdout + r.stderr)[-1500:])
    return r.returncode, r.stdout + r.stderr


def acc_c(c, P):
    return 0.25 + (A_FIT - 0.25) / (1.0 + 2.0 ** (-K_FIT * (np.log2(P) - c)))


def pstar(c, a=0.80):
    return 2.0 ** (c - (1.0 / K_FIT) * math.log2((A_FIT - a) / (a - 0.25)))


GRID = np.arange(3.0, 10.0, 0.0005)


def cell_shift(runs):
    """One free shift c with A and k fixed, weighted least squares on the cell means at MARKS (weights n / variance,
    floored at 0.03^2, judge_1214's), over the runs' valid checkpoints. Returns (c, chi2, dof)."""
    keys, y, w = [], [], []
    for P in MARKS:
        v = [acc(r["law"][P]) for r in runs if P in r["law"] and valid(r["law"][P])[0]]
        if len(v) >= 2:
            keys.append(P)
            y.append(np.mean(v))
            w.append(len(v) / max(np.var(v, ddof=1), 0.03 ** 2))
    if not keys:
        return float("nan"), float("nan"), 0
    P, y, w = np.array(keys, float), np.array(y), np.array(w)
    chi = (w[None, :] * (acc_c(GRID[:, None], P[None, :]) - y[None, :]) ** 2).sum(axis=1)
    i = int(np.argmin(chi))
    return float(GRID[i]), float(chi[i]), len(keys) - 1


def run_shift(r):
    """One run's shift, unweighted, on its valid checkpoints below 0.97 (law_data_first's run_shift)."""
    pts = [(P, acc(r["law"][P])) for P in MARKS if P in r["law"] and valid(r["law"][P])[0] and acc(r["law"][P]) < 0.97]
    if not pts:
        return float("nan")
    P, y = np.array([p for p, _ in pts], float), np.array([a for _, a in pts])
    chi = ((acc_c(GRID[:, None], P[None, :]) - y[None, :]) ** 2).sum(axis=1)
    return float(GRID[int(np.argmin(chi))])


def band_shares(X, ctx):
    """The between-context share of the readings, by band (law_mechanism_first/bands.py's split): per coordinate the
    between-context variance sum_c p_c (mean_c - mean)^2, summed over the band's 128 coordinates, over the readings'
    mean squared norm. Band b is coordinates 128 b to 128 b + 127 (organism._read_bells: bands x registers). Rows with
    a missing reading (NaN) are left out and counted."""
    X = np.asarray(X, float)
    ok = ~np.isnan(X).any(axis=1)
    X, ctx = X[ok], np.asarray(ctx)[ok]
    mu = X.mean(axis=0)
    tot = float(np.mean(np.sum(X ** 2, axis=1)))
    btw = np.zeros(X.shape[1])
    for c in np.unique(ctx):
        m = ctx == c
        btw += m.mean() * (X[m].mean(axis=0) - mu) ** 2
    return np.array([btw[b * R_REG:(b + 1) * R_REG].sum() for b in range(BANDS)]) / tot, int((~ok).sum())


def share(law, lo, hi):
    a = law[hi]["stats"]
    b = law[lo]["stats"] if lo else {"no_accept": 0, "searches": 0}
    return (a["no_accept"] - b["no_accept"]) / max(a["searches"] - b["searches"], 1)


def load(folder, name, cert=True):
    """A run's files, parsed (the trace's arrays used later are read here, so a malformed file stops before any verdict)."""
    j = json.load(open(f"{folder}/{name}.json"))
    lw = json.load(open(f"{folder}/{name}.json.law.json"))
    law = {int(c["P"]): c for c in lw["checkpoints"]}
    z = np.load(f"{folder}/{name}.json.trace.npz")
    tr = {k: np.asarray(z[k]) for k in z.files if k == "meta" or k.endswith("_reading") or k.endswith("_rows")}
    out = {"name": name, "json": j, "lawfile": lw, "law": law, "trace": tr}
    if cert:
        out["cert"] = json.load(open(f"{folder}/{name}.json.cert.json"))
        if not isinstance(out["cert"].get("bound", {}).get("holds"), bool):
            raise ValueError(f"{name}: certificate has no bound.holds")
    for P in law:
        for k in ("eval", "shuffled", "frozen", "in_use", "stats", "max_answer_column"):
            if k not in law[P]:
                raise ValueError(f"{name}: checkpoint {P} has no {k}")
    return out


# ------------------------------------------------------------------------------------------------------------- smoke
def smoke(d):
    sm, n = f"{d}/smoke", "S128"
    files = [f"{sm}/{n}{e}" for e in (".json", ".json.law.json", ".json.trace.npz", ".final.pkl", ".json.cert.json")]
    missing = [f for f in files if not os.path.exists(f)]
    if missing:
        print("missing:", ", ".join(missing))
        return 1
    try:
        j = json.load(open(files[0]))
        lw = json.load(open(files[1]))
        z = np.load(files[2])
        tr = {k: np.asarray(z[k]) for k in z.files}
        cert = json.load(open(files[4]))
        x = as_built()
    except Exception as e:  # noqa: BLE001
        print(f"unreadable: {e!r}")
        return 1
    ok, checks = True, []

    def check(label, good):
        nonlocal ok
        ok &= bool(good)
        checks.append(f"{label}: {'ok' if good else 'FAIL'}")
    per = int(j.get("per_combo", -1))
    check(f"the run's JSON records depth {j.get('depth')} (asked {DEPTH})", j.get("depth") == DEPTH)
    check(f"the law file records depth {lw.get('depth')}", lw.get("depth") == DEPTH)
    check(f"the certificate records depth {cert.get('depth')}", cert.get("depth") == DEPTH)
    meta = tr.get("meta", np.zeros(0))
    check(f"the trace's meta {meta.tolist()} (seed, K, depth, per combination, noise tag; asked [105, 8, 128, 2, 0])",
          meta.tolist() == [105, K_CTX, DEPTH, 2, 0])
    check(f"fillers in the JSON {len(j.get('fillers', []))} (asked {DEPTH - 1})", len(j.get("fillers", [])) == DEPTH - 1)
    check(f"per combination {per} (asked 2)", per == 2)
    check(f"the law file's checkpoints {[int(c['P']) for c in lw.get('checkpoints', [])]} (asked [1, 2])",
          [int(c["P"]) for c in lw.get("checkpoints", [])] == [1, 2])
    pres = tr.get("pres", np.zeros((0, 5), int))
    n_trials = 16 * per
    good = pres.ndim == 2 and pres.shape == (n_trials * (DEPTH + 1), 5)
    if good:
        trials = pres[:, 0]
        good = bool(trials.min() >= 0) and np.array_equal(np.bincount(trials, minlength=n_trials),
                                                           np.full(n_trials, DEPTH + 1))
    if good:
        good = all(np.array_equal(np.sort(pres[trials == t, 1]), np.arange(DEPTH + 1)) for t in range(n_trials))
    check(f"training presentations {pres.shape[0]}: {DEPTH + 1} in each of {n_trials} trials, positions 0-{DEPTH}", good)
    for P in (1, 2):
        rd, rows = tr.get(f"ck{P}_reading"), tr.get(f"ck{P}_rows")
        good = rd is not None and rows is not None and rd.ndim == 2 and rd.shape[1] == BANDS * R_REG \
            and not np.isnan(rd).any() and rows.shape == (16, 6) and rd.shape[0] == 16
        check(f"checkpoint {P}: readings {None if rd is None else rd.shape}, rows {None if rows is None else rows.shape}"
              f" (asked 16 x {BANDS * R_REG} with no gap, 16 x 6: one evaluation trial per combination)", good)
    check(f"the recorded configuration is the as-built one (no write_keys, no cycle)", j.get("extra") == x)
    check(f"noise tag {j.get('noise_tag', 0)} (asked 0)", j.get("noise_tag", 0) == 0)
    check(f"the certificate's replay identical {cert.get('replay_identical')}", cert.get("replay_identical") is True)
    check(f"the certificate's answer bound holds {cert.get('bound', {}).get('holds')}",
          cert.get("bound", {}).get("holds") is True)
    cols = [c.get("max_answer_column") for c in lw.get("checkpoints", [])]
    check(f"largest answer column at each checkpoint {['%.3f' % c if c is not None else None for c in cols]} (at most 2)",
          all(c is not None and c <= KAPPA + EPS for c in cols))
    rc, text = c6s([files[0]])
    check("the physics audit (judge_c6s.py)", rc == 0)
    print("R-C2: the 128-back smoke (no accuracy is read)")
    print("\n".join("   " + c for c in checks))
    if rc:
        print(text[-1500:])
    print("R-C2", "HOLDS" if ok else "FAILS")
    return 0


# ------------------------------------------------------------------------------------------------------------- lines
def needed(d, c64):
    need = [f"{d}/runs/{n}{e}" for n in MAIN + LEVER
            for e in (".json", ".json.law.json", ".json.trace.npz", ".json.cert.json", ".final.pkl")]
    need += [f"{c64}/{n}{e}" for n in REF for e in (".json", ".json.law.json", ".json.trace.npz", ".json.cert.json")]
    need += [f"{d}/smoke/{x}.txt" for x in ("rc0", "rc1c", "rc1", "rc2")]
    need += [CONFIG, C6S]
    return [f for f in need if not os.path.exists(f)]


def records(r, extra, tag):
    j, lw, cert = r["json"], r["lawfile"], r["cert"]
    s = int(r["name"].split("_")[1])
    bad = []
    if j.get("extra") != extra:
        bad.append("configuration")
    if j.get("depth") != DEPTH or lw.get("depth") != DEPTH or cert.get("depth") != DEPTH:
        bad.append(f"depth {j.get('depth')}/{lw.get('depth')}/{cert.get('depth')}")
    if j.get("per_combo") != PER or lw.get("per_combo") != PER:
        bad.append(f"per combination {j.get('per_combo')}")
    if j.get("noise_tag", 0) != tag or lw.get("noise_tag", 0) != tag:
        bad.append(f"noise tag {j.get('noise_tag', 0)}")
    if j.get("seed") != s:
        bad.append(f"seed {j.get('seed')}")
    if sorted(r["law"]) != list(MARKS):
        bad.append(f"checkpoints {sorted(r['law'])}")
    if r["trace"]["meta"].tolist() != [s, K_CTX, DEPTH, PER, tag]:
        bad.append(f"meta {r['trace']['meta'].tolist()}")
    if len(j.get("fillers", [])) != DEPTH - 1:
        bad.append(f"fillers {len(j.get('fillers', []))}")
    return bad


def controls(d, runs, dry):
    sm, out, ok = f"{d}/smoke", [], True
    x = as_built()
    xl = dict(x, write_keys="none")
    c0 = last_line(f"{sm}/rc0.txt") == "R-C0 HOLDS"
    c1c = last_line(f"{sm}/rc1c.txt") == "R-C1c HOLDS"
    c1 = last_line(f"{sm}/rc1.txt") == "K-C1 HOLDS"
    c2 = last_line(f"{sm}/rc2.txt") == "R-C2 HOLDS"
    out.append(f"R-C0 (the configuration is the ladder's; the lever's is it + write_keys none): {'holds' if c0 else 'FAILS'}")
    out.append(f"R-C1c (run_probe.py and read_cert.py are the ladder snapshot's, byte for byte): {'holds' if c1c else 'FAILS'}")
    out.append(f"R-C1 (as built, this snapshot is the ladder's code, bit for bit, at 4 back): {'holds' if c1 else 'FAILS'}")
    out.append(f"R-C2 (the 128-back smoke completed and recorded 128 back): {'holds' if c2 else 'FAILS'}")
    ok &= c0 and c1c and c1 and c2
    wrong = []
    for n in MAIN:
        b = records(runs[n], x, int(n[-1]))
        if b:
            wrong.append(f"{n} ({', '.join(b)})")
    for n in LEVER:
        b = records(runs[n], xl, 0)
        if b:
            wrong.append(f"{n} ({', '.join(b)})")
    out.append("R-C3 (every output records its arm, 128 back, 120 per combination, its noise tag, checkpoints 48/96/120): "
               + ("holds" if not wrong else "FAILS on " + "; ".join(wrong[:4])
                  + (f" (+{len(wrong) - 4})" if len(wrong) > 4 else "")))
    ok &= not wrong
    if dry:                       # stand-ins: every control is reported, none stops the script
        out.append("(dry: the controls above are reported and do not stop the script)")
        ok = True
    return ok, out


def where(m, iv):
    p, lo, hi = iv
    if lo is None:
        return "point only"
    return "inside" if lo <= m <= hi else ("ABOVE (a high miss)" if m > hi else "BELOW (a low miss)")


def lines(d, c64, dry):
    missing = needed(d, c64)
    if missing:
        print("not complete; missing:", ", ".join(missing[:12]), f"({len(missing)} files)")
        return 1
    try:
        runs = {n: load(f"{d}/runs", n) for n in MAIN + LEVER}
        ref = {n: load(c64, n) for n in REF}
        for r in list(runs.values()) + list(ref.values()):
            for P in (48, 96):
                if f"ck{P}_reading" not in r["trace"] or f"ck{P}_rows" not in r["trace"]:
                    raise ValueError(f"{r['name']}: no ck{P}_reading or ck{P}_rows in the trace")
        phys_main = c6s([f"{d}/runs/{n}.json" for n in MAIN])     # a crash of the audit is an error, not a verdict
        phys_lever = c6s([f"{d}/runs/{n}.json" for n in LEVER])
    except Exception as e:  # noqa: BLE001
        print(f"unreadable: {e!r}")
        return 1
    ok_c, text = controls(d, runs, dry)
    print("11.247: THE 128-BACK RUNG" + ("  [--dry: STAND-INS]" if dry else ""))
    print("CONTROLS")
    print("\n".join("   " + t for t in text))
    if not ok_c:
        print("A control fails: the lines are not read.")
        return 0
    main = [runs[n] for n in MAIN]
    res = {}
    # V128
    print("V128 (valid at 48, 96 and 120 on every run: slots <= 120, nulls <= 0.35, contexts and fillers >= 0.95)")
    allv = True
    for r in main:
        parts = []
        for P in MARKS:
            ck = r["law"][P]
            v, nl = valid(ck)
            allv &= v
            parts.append(f"P{P} slots {ck['in_use']} nulls {nl:.3f} contexts {ck['eval']['context']:.3f} fillers "
                         f"{ck['eval'].get('filler', 1.0):.3f} {'ok' if v else 'INVALID'}")
        print(f"   {r['name']}: " + "; ".join(parts))
    res["V128"] = bool(allv)
    print(f"   V128 {'HOLDS' if allv else 'FAILS'}")
    # H-BOUND128
    bad = []
    for r in main:
        cols = [r["law"][P].get("max_answer_column") for P in MARKS]
        acted = r["law"][PER]["stats"].get("answer_gain_cut", 0) > 0
        if any(c is None or c > KAPPA + EPS for c in cols) or not r["cert"]["bound"]["holds"] or not acted:
            bad.append(r["name"])
    res["H-BOUND128"] = not bad
    print(f"H-BOUND128 (largest answer column <= 2 at every checkpoint and in the certificate; the bound acted): "
          f"{'HOLDS' if not bad else 'FAILS on ' + ', '.join(bad)}")
    # PHYSICS128
    rc_m, text_m = phys_main
    res["PHYSICS128"] = rc_m == 0
    print(f"PHYSICS128 (judge_c6s.py on the six): {'PASSES' if rc_m == 0 else 'FAILS'}")
    if rc_m:
        print(text_m[-1500:])
    # the cell
    M = {P: float(np.mean([acc(r["law"][P]) for r in main])) for P in MARKS}
    c128, chi2, dof = cell_shift(main)
    res["SHAPE128"] = bool(math.isfinite(chi2) and dof == 2 and chi2 <= SHAPE_CHI2)
    print(f"SHAPE128 (A {A_FIT}, k {K_FIT} fixed; one free shift on the cell means at 48, 96, 120): shift {c128:.3f}, "
          f"chi^2 {chi2:.2f} on {dof} dof (asked at most {SHAPE_CHI2}): {'HOLDS' if res['SHAPE128'] else 'FAILS'}")
    print("   fitted against measured: " + ", ".join(f"P{P} {acc_c(c128, P):.3f} / {M[P]:.3f}" for P in MARKS))
    m = M[PER]
    print(f"M120 = {m:.3f} (the six: " + ", ".join(f"{acc(r['law'][PER]):.3f}" for r in main) + f"; sd "
          f"{np.std([acc(r['law'][PER]) for r in main], ddof=1):.3f}); M96 = {M[96]:.3f}; M48 = {M[48]:.3f}")
    # the competing predictions
    res["C128-OLD"] = bool(OLD[1] <= m <= OLD[2])
    print(f"C128-OLD (11.215's fit, beta 0.439: {OLD[0]:.3f} [{OLD[1]:.3f}, {OLD[2]:.3f}]): M120 {where(m, OLD)}: "
          f"{'HOLDS' if res['C128-OLD'] else 'MISSES'}")
    res["C128-F1"] = bool(F1[1] <= m <= F1[2] and m >= MIN_ACC and res["V128"])
    print(f"C128-F1 (the power law refitted on 16-64, beta 0.236: {F1[0]:.3f} [{F1[1]:.3f}, {F1[2]:.3f}]; at least "
          f"{MIN_ACC}; every run valid): M120 {where(m, F1)}: {'HOLDS' if res['C128-F1'] else 'FAILS'}")
    res["C128-BOUND"] = bool(m >= F1[1] and res["V128"])
    print(f"C128-BOUND (M120 at least {F1[1]:.3f}; every run valid): {'HOLDS' if res['C128-BOUND'] else 'FAILS'}")
    bands = {}
    for r in main:
        for P in (48, 96):
            sb, gaps = band_shares(r["trace"][f"ck{P}_reading"], r["trace"][f"ck{P}_rows"][:, 0])
            bands[(r["name"], P)] = (sb, gaps)
    cb = np.mean([bands[(r["name"], 96)][0] for r in main], axis=0)
    acc_ok = bool(BAND[1] <= m <= BAND[2])
    sig = bool(cb[5] > cb[4])
    res["BAND-ACC"], res["BAND-SIG"] = acc_ok, sig
    res["C128-BAND"] = acc_ok and sig
    print(f"C128-BAND (the hand-off model: {BAND[0]:.3f} [{BAND[1]:.2f}, {BAND[2]:.2f}], and band 5 above band 4 at 96)")
    print(f"   BAND-ACC: M120 {where(m, BAND)}: {'holds' if acc_ok else 'FAILS'}")
    print(f"   BAND-SIG: cell mean between-context share at 96, band 4 {cb[4]:.4f}, band 5 {cb[5]:.4f}; band 5 above "
          f"band 4: {'holds' if sig else 'FAILS'} (runs with band 5 above band 4: "
          f"{sum(bands[(r['name'], 96)][0][5] > bands[(r['name'], 96)][0][4] for r in main)} of 6)")
    print(f"   C128-BAND {'HOLDS: the hand-off model holds one rung out of sample' if res['C128-BAND'] else 'FAILS'}")
    lv = []
    for b, (lo, hi) in LEVELS.items():
        h = (lo is None or cb[b] >= lo) and cb[b] <= hi
        lv.append(f"band {b} {cb[b]:.4f} ({'at most' if lo is None else f'{lo:.3f} to'} {hi:.3f}: {'hit' if h else 'miss'})")
    s2 = float(cb.sum())
    lv.append(f"s^2 {s2:.4f} ({S2_RANGE[0]:.3f} to {S2_RANGE[1]:.3f}: "
              f"{'hit' if S2_RANGE[0] <= s2 <= S2_RANGE[1] else 'miss'})")
    print("   BAND-LEVELS (reported): " + "; ".join(lv))
    base = res["V128"] and res["H-BOUND128"] and res["PHYSICS128"] and res["SHAPE128"]
    tier = "LAW (development leg)" if base and res["C128-F1"] else ("BOUND" if base and res["C128-BOUND"] else "none")
    res["TIER"] = tier
    print(f"TIER: {tier}")
    # ---------------------------------------------------------------------------------------- described, no line
    print("DESCRIBED, NO LINE")
    print("   the curves (target accuracy at 48 / 96 / 120), paired with C64d on the same seed and noise path:")
    for s in SEEDS:
        for t in PATHS:
            a, b = runs[f"C128d_{s}_t{t}"]["law"], ref[f"C64d_{s}_t{t}"]["law"]
            print(f"      seed {s} path {t}: 128 back " + " ".join(f"{acc(a[P]):.3f}" for P in MARKS) + " | 64 back "
                  + " ".join(f"{acc(b[P]):.3f}" for P in MARKS) + " | difference "
                  + " ".join(f"{acc(a[P]) - acc(b[P]):+.3f}" for P in MARKS))
        print(f"      seed {s} mean, 128 back: " + " ".join(
            f"{np.mean([acc(runs[f'C128d_{s}_t{t}']['law'][P]) for t in PATHS]):.3f}" for P in MARKS))
    refs = [ref[n] for n in REF]
    c64, _, _ = cell_shift(refs)
    print(f"   the shift: c(128) {c128:.3f}, c(64) {c64:.3f} (C64d, the same fit; law_data_first.md:141 has 6.022); step "
          f"{c128 - c64:+.3f} per doubling; predicted " + ", ".join(f"{k} {v:+.3f}" for k, v in STEPS.items())
          + " (paired se about 0.115, law_data_first/analysis2.out section 2)")
    for s in SEEDS:
        a, _, _ = cell_shift([runs[f"C128d_{s}_t{t}"] for t in PATHS])
        b, _, _ = cell_shift([ref[f"C64d_{s}_t{t}"] for t in PATHS])
        print(f"      seed {s}: c(128) {a:.3f}, c(64) {b:.3f}, step {a - b:+.3f}")
    rs = [run_shift(runs[f"C128d_{s}_t{t}"]) - run_shift(ref[f"C64d_{s}_t{t}"]) for s in SEEDS for t in PATHS]
    print("      per (seed, path), run shifts 128 minus 64: " + ", ".join(f"{x:+.3f}" for x in rs)
          + f"; mean {np.nanmean(rs):+.3f}")
    print(f"   P*(128; 0.80) from the cell's shift {pstar(c128):.0f} per combination (predicted: old fit 158 [123, 203], "
          f"F1 110, band model 104 [91, 117]; C64d's {pstar(c64):.0f})")
    print("   M96 against each prediction at 96: " + "; ".join(f"{k} {v[0]:.3f} [{v[1]:.3f}, {v[2]:.3f}] {where(M[96], v)}"
                                                         for k, v in P96.items()))
    print("   the rivals at 120 (law_data_first.md:275): " + "; ".join(
        f"{k} {v[0]:.3f}" + (f" [{v[1]:.3f}, {v[2]:.3f}] {where(m, v)}" if v[1] is not None else "")
        for k, v in RIVALS.items()))
    print("   slots in use / homes used / memories per target at 120:")
    for r in main + [runs[n] for n in LEVER]:
        ck = r["law"][PER]
        print(f"      {r['name']}: {ck['in_use']} / {ck.get('homes_used')} / {ck.get('memories_per_target')}")
    print(f"      C64d at 120: slots {np.mean([x['law'][PER]['in_use'] for x in refs]):.1f} (mean)")
    print("   the certificate (owner recalls with no filler lit; certified unit by unit; owners right):")
    for r in main:
        c = r["cert"]
        print(f"      {r['name']}: {c.get('share_no_filler_lit')}, {c.get('share_certified')}, {c.get('owner_right')}")

    def mean_of(xs, k):
        v = [x["cert"].get(k) for x in xs if x["cert"].get(k) is not None]
        return float(np.mean(v)) if v else float("nan")
    print(f"      cell means: no filler lit {mean_of(main, 'share_no_filler_lit'):.3f}, certified "
          f"{mean_of(main, 'share_certified'):.3f}; C64d: {mean_of(refs, 'share_no_filler_lit'):.3f}, "
          f"{mean_of(refs, 'share_certified'):.3f}")
    print("   searches that accept nothing, 0-48 / 48-96 / 96-120 (as built: the wear forecast, wear128.out; each run "
          f"forecast in [{WEAR_RUN[0]}, {WEAR_RUN[1]}] over 96-120; the lever: 0):")
    for r in main + [runs[n] for n in LEVER]:
        s = int(r["name"].split("_")[1])
        sh = [share(r["law"], 0, 48), share(r["law"], 48, 96), share(r["law"], 96, 120)]
        fc = WEAR[s] if r["name"].startswith("C128d") else (0.0, 0.0, 0.0)
        print(f"      {r['name']}: " + " / ".join(f"{a:.4f}" for a in sh) + "  (forecast "
              + " / ".join(f"{f:.4f}" for f in fc) + ")")
    print("   the lever pair (path 0; one path per seed, so a gross effect only; 11.177): lever minus as built at "
          "48 / 96 / 120")
    dl = []
    for s in SEEDS:
        a, b = runs[f"C128L_{s}_t0"]["law"], runs[f"C128d_{s}_t0"]["law"]
        dl.append([acc(a[P]) - acc(b[P]) for P in MARKS])
        print(f"      seed {s}: " + " ".join(f"{x:+.3f}" for x in dl[-1]) + f"; lever valid at 120 "
              f"{valid(a[PER])[0]}; bound held {runs[f'C128L_{s}_t0']['cert']['bound']['holds']}")
    dm = np.mean(dl, axis=0)
    print(f"      mean: " + " ".join(f"{x:+.3f}" for x in dm) + f" (the mechanism report expects |mean at 120| <= "
          f"{LEVER_TOL}: {'inside' if abs(dm[-1]) <= LEVER_TOL else 'outside'}; described only)")
    rc_l, text_l = phys_lever
    print(f"      the physics audit on the lever pair: {'passes' if rc_l == 0 else 'FAILS'} (reported)")
    print("   between-context share by band (b2 b3 b4 b5 | s^2), at 48 and 96; C64d's cell for comparison:")
    for r in main:
        for P in (48, 96):
            sb, gaps = bands[(r["name"], P)]
            print(f"      {r['name']} P{P}: " + " ".join(f"{x:.4f}" for x in sb[2:]) + f" | {sb.sum():.4f}"
                  + (f" ({gaps} rows without a reading)" if gaps else ""))
    for P in (48, 96):
        rb = np.mean([band_shares(x["trace"][f"ck{P}_reading"], x["trace"][f"ck{P}_rows"][:, 0])[0] for x in refs], axis=0)
        mb = np.mean([bands[(r["name"], P)][0] for r in main], axis=0)
        print(f"      cell P{P}: 128 back " + " ".join(f"{x:.4f}" for x in mb[2:]) + f" | {mb.sum():.4f};  C64d "
              + " ".join(f"{x:.4f}" for x in rb[2:]) + f" | {rb.sum():.4f}")
    print("   hours (run + certificate):")
    for r in main + [runs[n] for n in LEVER]:
        h = (float(r["law"][PER]["elapsed_run"]) + float(r["cert"].get("seconds", 0.0))) / 3600.0
        print(f"      {r['name']}: {h:.2f}")
    print("SUMMARY: " + ", ".join(f"{k} {'holds' if v is True else 'FAILS' if v is False else v}" for k, v in res.items()))
    if not dry:
        rec = dict(res, numbers=dict(M120=m, M96=M[96], M48=M[48], shift128=c128, chi2=chi2, band4_96=float(cb[4]),
                                     band5_96=float(cb[5]), acc120={r["name"]: acc(r["law"][PER]) for r in main}))
        json.dump(rec, open(f"{d}/judge_lines.json", "w"), indent=1)
    return 0


def main():
    args = [a for a in sys.argv[1:] if a != "--dry"]
    dry = "--dry" in sys.argv
    if len(args) < 2:
        raise SystemExit("usage: judge_128.py smoke D_DIR | judge_128.py lines D_DIR [C64_DIR] [--dry]")
    mode, d = args[:2]
    if mode == "smoke":
        return smoke(d)
    if mode == "lines":
        return lines(d, args[2] if len(args) > 2 else C64, dry)
    raise SystemExit("mode must be smoke or lines")


if __name__ == "__main__":
    sys.exit(main())
