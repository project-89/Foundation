"""test_judge_128f.py TMPDIR: passive tests of judge_128f.py on synthetic run folders built from real, finished
128-back run files (the rung's C128d_*, read only) with the seed, the name, the accuracies at the checkpoints and the
trace's meta rewritten, so that the formats are real. C64f is the real, judged 64-back cell (read only).
TMPDIR MUST BE OUTSIDE foundation-runs: the synthetic files carry seeds 1301-1308 in their names and two drivers stop
if they find such files under the runs folder. Run with STUDIES_DIR set to the studies folder holding d1247_rung128 and
d1249_step (default: the parent of this file's folder). No organism runs. The physics audit (judge_c6s.py, a passive
reader) is stubbed in all cases but one, to keep the run short."""
import contextlib
import io
import json
import math
import os
import shutil
import sys
import re
import numpy as np

TMP = os.path.abspath(sys.argv[1])
if "/foundation-runs" in TMP:
    print("TMPDIR must be outside foundation-runs")
    sys.exit(3)
import judge_128f as K   # noqa: E402
J, R = K.J, K.R

REAL = K.DEV128
REAL_SMOKE = "/Users/parzival/workspace/foundation-runs/d1247/smoke"
met, total = 0, 0


def expect(what, cond):
    global met, total
    total += 1
    met += bool(cond)
    print(("ok   " if cond else "MISS ") + what)


SEEDS = K.SEEDS
BASES = [f"C128d_{s}_t{t}" for s in (105, 106) for t in (0, 1, 2)]
PREP = os.path.join(TMP, "prep")
shutil.rmtree(PREP, ignore_errors=True)
os.makedirs(PREP)
for i, s in enumerate(SEEDS):                        # one trace per seed, its meta rewritten (once)
    z = np.load(f"{REAL}/{BASES[i % 6]}.json.trace.npz")
    arr = {k: np.asarray(z[k]) for k in z.files}
    arr["meta"] = np.array([s, 8, 128, 120, 0])
    np.savez(f"{PREP}/C128f_{s}.json.trace.npz", **arr)
C64 = {s: J.shift(J.load(K.C64DIR, f"C64f_{s}", s, 64, 120, K.MARKS, False), K.MARKS)[0] for s in SEEDS}


def grid(x):
    return round(x / 0.0005) * 0.0005


def build(d, step=0.236, steps=None, done=True, bad=None, off=None, law_mod=None, json_mod=None, extra_mod=None,
          cert_mod=None, meta_mod=None, drop=None, smoke=None, snap=K.SNAP, start=True, c64s=None, acc_mod=None, bump120=0.0,
          log=None):
    """steps: {seed: step}; bad: {seed: (checkpoints made invalid)}; off: {P: accuracy for every seed};
    law_mod / json_mod: {seed: dict of overrides}; extra_mod: {seed: dict added to 'extra'}; cert_mod: {seed: fn(cert)};
    meta_mod: {seed: meta list}; drop: a file name (under runs) to remove; smoke: {rc file: text}."""
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d + "/runs")
    os.makedirs(d + "/smoke")
    for s in SEEDS:
        base = BASES[SEEDS.index(s) % 6]
        n = f"C128f_{s}"
        c = grid(C64[s] + (steps or {}).get(s, step))
        law = json.load(open(f"{REAL}/{base}.json.law.json"))
        law.update(seed=s, depth=128, per_combo=120, noise_tag=0)
        for ck in law["checkpoints"]:
            P = ck["P"]
            ck["eval"]["target"] = float((off or {}).get(P, J.acc_c(c, float(P)))) + (bump120 if P == 120 else 0.0)
            if acc_mod and s in acc_mod:
                ck["eval"]["target"] = float(acc_mod[s][K.MARKS.index(P)])
            if bad and P in bad.get(s, ()):
                ck["eval"]["context"] = 0.5
        law.update((law_mod or {}).get(s, {}))
        json.dump(law, open(f"{d}/runs/{n}.json.law.json", "w"))
        j = json.load(open(f"{REAL}/{base}.json"))
        j["seed"] = s
        j["noise_tag"] = 0
        j.update((json_mod or {}).get(s, {}))
        j["extra"].update((extra_mod or {}).get(s, {}))
        json.dump(j, open(f"{d}/runs/{n}.json", "w"))
        cert = json.load(open(f"{REAL}/{base}.json.cert.json"))
        cert["seed"] = s
        if cert_mod and s in cert_mod:
            cert_mod[s](cert)
        json.dump(cert, open(f"{d}/runs/{n}.json.cert.json", "w"))
        if meta_mod and s in meta_mod:
            z = np.load(f"{PREP}/{n}.json.trace.npz")
            arr = {k: np.asarray(z[k]) for k in z.files}
            arr["meta"] = np.array(meta_mod[s])
            np.savez(f"{d}/runs/{n}.json.trace.npz", **arr)
        else:
            os.symlink(f"{PREP}/{n}.json.trace.npz", f"{d}/runs/{n}.json.trace.npz")
        open(f"{d}/runs/{n}.final.pkl", "w").write("stand-in\n")
    for f in ("rc0", "rc1c", "rc1", "rc2"):
        shutil.copy(f"{REAL_SMOKE}/{f}.txt", f"{d}/smoke/{f}.txt")
    for f, text in (smoke or {}).items():
        open(f"{d}/smoke/{f}.txt", "w").write(text)
    open(d + "/snapshot.txt", "w").write(snap + "\n")
    if log is not None:
        open(d + "/run_128f.log", "w").write(log)
    else:
      open(d + "/run_128f.log", "w").write(("2026-11-14 10:00:00 " + K.START + "\n" if start else "x\n")
                                         + ("2026-11-15 07:00:00 " + K.DONE + "\n" if done else "running\n"))
    if drop:
        os.remove(f"{d}/runs/{drop}")


def run(d, c64=K.C64DIR, stub=True):
    saved = R.c6s
    if stub:
        R.c6s = lambda paths: (stub if isinstance(stub, int) and stub is not True else 0, "stub")
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            rc = K.lines(d, c64)
    finally:
        R.c6s = saved
    return rc, buf.getvalue()


def grab(text, key):
    return [x for x in text.splitlines() if x.startswith(key) or x.lstrip().startswith(key)][0].rstrip()


def interval(t):
    """Delta, se, L, U from the 'Delta ...' line: the first '90% interval [L, U]' on it."""
    x = grab(t, "Delta")
    mm, se = float(re.search(r"Delta ([+-][\d.]+)", x).group(1)), float(re.search(r"se ([\d.]+)", x).group(1))
    L, U = (float(v) for v in re.search(r"90% interval \[([+-][\d.]+), ([+-][\d.]+)\]", x).groups())
    return mm, se, L, U


def holds(t, key):
    return grab(t, key).endswith(("HOLDS", "PASSES"))


d = os.path.join(TMP, "case")
# ---------------------------------------------------------------------------------------------------- guard and files
build(d, done=False)
rc, t = run(d)
expect("1. no 'done' line: exit 1, nothing judged", rc == 1 and "V128f" not in t)
build(d, drop="C128f_1305.json.cert.json")
rc, t = run(d)
expect("2. a missing file: exit 1, nothing judged", rc == 1 and "V128f" not in t and "C128f_1305" in t)
build(d)
os.remove(d + "/smoke/rc2.txt")
rc, t = run(d)
expect("2b. a missing smoke verdict file: exit 1", rc == 1 and "rc2" in t)
# ------------------------------------------------------------------------------------------------ every line holds
build(d)
rc, t = run(d)
expect("3. every cell placed at F1's step: exit 0", rc == 0)
expect("3. controls all hold", all(x in t for x in ("R-C0 (", "R-C3 (")) and "FAILS" not in t.split("V128f")[0])
expect("3. V128f, H-BOUND128f, PHYSICS128f, SHAPE128f hold", all(holds(t, k) for k in ("V128f (8", "H-BOUND128f", "PHYSICS128f", "SHAPE128f")))
expect("3. C128f-F1, S128-F1 hold; tier LAW", holds(t, "C128f-F1") and holds(t, "S128-F1") and "LAW (fresh-seed leg)" in t)
expect("3. the LAW sentence is printed (its words are tested in 24)", "predicted the 128-back curve from each seed" in t)
m = float(grab(t, "F120 =").split()[2].rstrip(","))
expect("3. F120 is the mean of the eight F1 predictions (0.758 on C64f's shifts)", abs(m - np.mean([J.acc_c(grid(C64[s] + 0.236), 120.) for s in SEEDS])) < 0.001
       and abs(m - 0.758) < 0.002)
expect("3. Delta within 0.001 of +0.236", abs(float(grab(t, "Delta").split()[1].rstrip(",")) - 0.236) < 0.001)
expect("3. the C64f shifts reproduce the table", "preregistered table: yes" in t)
expect("3. the interval used is the committed one, the recomputed equal", "used: the committed interval" in t)
# --------------------------------------------------------------------------------------------- C128f-F1 low and high
build(d, step=0.55)
rc, t = run(d)
expect("4. a cell below the interval: C128f-F1 fails (below), tier none, the 'under-states' sentence",
       rc == 0 and grab(t, "C128f-F1").endswith("(F120 below the interval)") and "under-states the cost of this octave" in t and "difference between batches" in t
       and "   none" in t.split("TIER")[1] and holds(t, "SHAPE128f"))
build(d, step=-0.25)
rc, t = run(d)
expect("5. a cell above the interval: C128f-F1 fails (above), tier BOUND, its sentence",
       grab(t, "C128f-F1").endswith("(F120 above the interval)") and "BOUND (fresh seeds)" in t and "no larger than that law allows" in t
       and holds(t, "SHAPE128f"))
# ------------------------------------------------------------------------------------------------- invalid runs
build(d, bad={1303: (48,)})
rc, t = run(d)
m7 = np.mean([J.acc_c(grid(C64[s] + 0.236), 120.) for s in SEEDS if s != 1303])
c0_7 = [C64[s] for s in SEEDS if s != 1303]
lo7, hi7 = K.recompute_interval(c0_7, K.residuals(K.dev_steps(K.C64DIR)))[:2]
expect("6. one invalid run: dropped and named, n 7, V128f holds on 7 of 8", "(DROPPED from every statistic)" in t and "7 of 8 runs usable; dropped: [1303]" in t
       and holds(t, "V128f (7") and "n 7," in t)
expect("6. t is 1.943 (the interval half-width is 1.943 se)", abs((interval(t)[3] - interval(t)[0]) - 1.943 * interval(t)[1]) < 0.0015 and "t 1.943" in t)
expect("6. the seven-seed interval is recomputed and used (and is not the committed one)",
       f"used: RECOMPUTED for the 7 usable seeds" in t and f"[{round(lo7, 3):.3f}, {round(hi7, 3):.3f}]" in grab(t, "C128f-F1")
       and (round(lo7, 3), round(hi7, 3)) != K.COMMITTED)
expect("6. M120 is the mean over the seven", abs(float(grab(t, "F120 =").split()[2].rstrip(",")) - m7) < 0.001)
build(d, bad={1303: (48,), 1306: (96,)})
rc, t = run(d)
expect("7. two invalid runs: V128f fails and nothing after it is read", rc == 0 and grab(t, "V128f (6").endswith("FAILS")
       and "not read (V128f fails)" in t and "H-BOUND128f (" not in t and "S128-F1 (" not in t and "SHAPE128f (" not in t
       and "TIER: none" in t)
# --------------------------------------------------------------------------------------------------- shape, controls
build(d, off={96: 0.95})
rc, t = run(d)
expect("8. a broken shape: SHAPE128f fails, C128f-F1 and the step lines not read, tier none",
       grab(t, "SHAPE128f").endswith("FAILS") and "C128f-F1, S128-F1, S128-COST, S128-BOUND: not read (SHAPE128f fails)" in t and "S128-F1 (" not in t)
build(d, smoke={"rc1": "K-C1 FAILS"})
rc, t = run(d)
expect("9. a failed control file: exit 0, the lines are not read", rc == 0 and "R-C1 (" in t and "FAILS" in grab(t, "R-C1 (") and "lines are not read" in t and "V128f (" not in t)
build(d, snap="run-0000")
rc, t = run(d)
expect("10. F-C0: a different snapshot fails the control", "lines are not read" in t and grab(t, "F-C0").endswith("FAILS"))
build(d, start=False)
rc, t = run(d)
expect("10b. F-C0: no 'starts from' line fails the control", "lines are not read" in t)
build(d, meta_mod={1304: [1304, 8, 64, 120, 0]})
rc, t = run(d)
expect("11. R-C3: a trace recording 64 back fails the control", "lines are not read" in t and "R-C3" in grab(t, "R-C3") and "FAILS on C128f_1304" in t)
build(d, cert_mod={1302: lambda c: c.update(depth=64)})
rc, t = run(d)
expect("11b. R-C3: a certificate recording 64 back fails the control", "FAILS on C128f_1302" in t)
# -------------------------------------------------------------------------------------------- malformed (exit 2)
for label, kw in (("wrong recorded seed (law file)", dict(law_mod={1302: {"seed": 1399}})),
                  ("wrong recorded depth (law file)", dict(law_mod={1302: {"depth": 64}})),
                  ("wrong recorded budget (law file)", dict(law_mod={1302: {"per_combo": 256}})),
                  ("wrong recorded noise tag (law file)", dict(law_mod={1302: {"noise_tag": 1}})),
                  ("wrong K", dict(law_mod={1302: {"K": 4}})),
                  ("wrong recorded seed (JSON)", dict(json_mod={1302: {"seed": 1399}})),
                  ("wrong recorded depth (JSON)", dict(json_mod={1302: {"depth": 64}})),
                  ("wrong recorded budget (JSON)", dict(json_mod={1302: {"per_combo": 256}})),
                  ("wrong recorded noise tag (JSON)", dict(json_mod={1302: {"noise_tag": 2}})),
                  ("write_keys recorded", dict(extra_mod={1302: {"write_keys": "all"}})),
                  ("write_keys 'none' recorded", dict(extra_mod={1302: {"write_keys": "none"}})),
                  ("cycle recorded", dict(extra_mod={1302: {"cycle": "exact"}})),
                  ("pacemaker recorded", dict(extra_mod={1302: {"pacemaker": True}})),
                  ("non-finite accuracy", dict(off={96: float("nan")})),
                  ("a checkpoint missing", dict(law_mod={1303: None}))):
    if label == "a checkpoint missing":
        build(d)
        lw = json.load(open(f"{d}/runs/C128f_1303.json.law.json"))
        lw["checkpoints"] = [c for c in lw["checkpoints"] if c["P"] != 96]
        json.dump(lw, open(f"{d}/runs/C128f_1303.json.law.json", "w"))
    else:
        build(d, **kw)
    rc, t = run(d)
    expect(f"12. {label}: exit 2 and no verdict", rc == 2 and "V128f" not in t and t.startswith("malformed or missing"))
build(d)
lw = json.load(open(f"{d}/runs/C128f_1303.json.law.json"))
del lw["checkpoints"][1]["frozen"]
json.dump(lw, open(f"{d}/runs/C128f_1303.json.law.json", "w"))
expect("12. a checkpoint without its frozen null: exit 2", run(d)[0] == 2)
build(d)
os.remove(d + "/runs/C128f_1304.json.trace.npz")
os.symlink(f"{PREP}/C128f_1304.json.trace.npz", d + "/runs/C128f_1304.json.trace.npz")
z = {k: v for k, v in np.load(f"{PREP}/C128f_1304.json.trace.npz").items() if k != "ck96_reading"}
os.remove(d + "/runs/C128f_1304.json.trace.npz")
np.savez(d + "/runs/C128f_1304.json.trace.npz", **z)
expect("12. a trace without ck96_reading: exit 2", run(d)[0] == 2)
# -------------------------------------------------------------------------- H-BOUND, physics, shifts not the table's
build(d, cert_mod={1307: lambda c: c["bound"].update(holds=False)})
rc, t = run(d)
expect("13. H-BOUND128f: a certificate whose bound did not hold fails it; later lines not read, tier none",
       grab(t, "H-BOUND128f").endswith("FAILS on C128f_1307") and "not read (H-BOUND128f fails)" in t and "S128-F1 (" not in t)
build(d, law_mod={1308: {"checkpoints": json.load(open(f"{REAL}/C128d_105_t0.json.law.json"))["checkpoints"]}})
lw = json.load(open(f"{d}/runs/C128f_1308.json.law.json"))
for ck in lw["checkpoints"]:
    ck["stats"]["answer_gain_cut"] = 0
    ck["eval"]["target"] = float(J.acc_c(grid(C64[1308] + 0.236), float(ck["P"])))
json.dump(lw, open(f"{d}/runs/C128f_1308.json.law.json", "w"))
rc, t = run(d)
expect("13b. H-BOUND128f: a bound that never acted fails it", grab(t, "H-BOUND128f").endswith("FAILS on C128f_1308"))
build(d)
rc, t = run(d, stub=1)
expect("14. PHYSICS128f: a failing audit fails it; later lines not read", grab(t, "PHYSICS128f").endswith("FAILS") and "not read (PHYSICS128f fails)" in t)
fake = os.path.join(TMP, "c64")
shutil.rmtree(fake, ignore_errors=True)
os.makedirs(fake)
for f in os.listdir(K.C64DIR):
    if f.endswith((".json", ".law.json", ".cert.json")) and (f.startswith("C64f_") or f.startswith("C64d_")):
        shutil.copy(os.path.join(K.C64DIR, f), fake)
lw = json.load(open(f"{fake}/C64f_1304.json.law.json"))
for ck in lw["checkpoints"]:
    ck["eval"]["target"] = min(0.99, ck["eval"]["target"] + 0.05)
json.dump(lw, open(f"{fake}/C64f_1304.json.law.json", "w"))
build(d)
rc, t = run(d, fake)
expect("15. a 64-back shift that is not the table's: V128f fails and nothing after it is read",
       "NO, on [1304]" in t and grab(t, "V128f (7").endswith("FAILS") and "S128-F1 (" not in t)
shutil.rmtree(fake, ignore_errors=True)
# --------------------------------------------------------------------------------------- step lines by hand
rng = np.random.default_rng(3)
noise = {s: grid(float(0.3 * rng.standard_normal())) for s in SEEDS}
build(d, steps={s: 0.2 + noise[s] for s in SEEDS})
rc, t = run(d)
c128 = {s: J.shift({P: json.load(open(f"{d}/runs/C128f_{s}.json.law.json"))["checkpoints"][i] for i, P in enumerate(K.MARKS)}, K.MARKS)[0] for s in SEEDS}
dd = np.array([c128[s] - C64[s] for s in SEEDS])
mm, se = dd.mean(), dd.std(ddof=1) / math.sqrt(8)
L, U = mm - 1.895 * se, mm + 1.895 * se
expect("16. S128-COST and S128-BOUND and S128-F1 agree with a hand computation",
       holds(t, "S128-COST") == (L > 0) and holds(t, "S128-BOUND") == (U <= 0.439)
       and holds(t, "S128-F1") == (abs(mm - 0.236) <= 1.895 * math.sqrt(se ** 2 + 0.034 ** 2)))
got = interval(t)
expect("16. Delta, se, L, U equal the hand computation (within 0.002)", all(abs(a - b) < 0.002 for a, b in zip(got, (mm, se, L, U))))
for label, st in (("0.9 (far above)", 0.9), ("-0.3 (below zero)", -0.3), ("0.0 (no cost)", 0.0)):
    build(d, steps={s: st + 0.6 * noise[s] for s in SEEDS})
    rc, t = run(d)
    c128 = {s: J.shift({P: json.load(open(f"{d}/runs/C128f_{s}.json.law.json"))["checkpoints"][i] for i, P in enumerate(K.MARKS)}, K.MARKS)[0] for s in SEEDS}
    dd = np.array([c128[s] - C64[s] for s in SEEDS])
    mm, se = dd.mean(), dd.std(ddof=1) / math.sqrt(8)
    expect(f"17. step {label}: the three step lines agree with a hand computation",
           holds(t, "S128-COST") == (mm - 1.895 * se > 0) and holds(t, "S128-BOUND") == (mm + 1.895 * se <= 0.439)
           and holds(t, "S128-F1") == (abs(mm - 0.236) <= 1.895 * math.sqrt(se ** 2 + 0.034 ** 2)))
# ------------------------------------------------------------------------------ interval, sign flip, described block
resid = K.residuals(K.dev_steps(K.C64DIR))
lo8, hi8, lo96, hi96, bm = K.recompute_interval([C64[s] for s in SEEDS], resid)
expect("18. the eight-seed recomputed interval equals [0.655, 0.824] to three decimals", (round(lo8, 3), round(hi8, 3)) == (0.655, 0.824))
expect("18. F1's interval at 96 recomputes to [0.549, 0.726] and the bootstrap mean is 0.742", (round(lo96, 3), round(hi96, 3)) == (0.549, 0.726) and round(bm, 3) == 0.742)
expect("18. the six development steps are leg_prereg's (mean +0.392)", abs(np.mean(list(K.dev_steps(K.C64DIR).values())) - 0.392) < 0.001)
build(d, steps={s: 0.2 + noise[s] for s in SEEDS})
rc, t = run(d)
c128 = {s: J.shift({P: json.load(open(f"{d}/runs/C128f_{s}.json.law.json"))["checkpoints"][i] for i, P in enumerate(K.MARKS)}, K.MARKS)[0] for s in SEEDS}
dd = np.array([c128[s] - C64[s] for s in SEEDS])
x = dd[None, :] * np.array([[1.0 if (k >> j) & 1 else -1.0 for j in range(8)] for k in range(256)])
p_le0 = np.mean(x.mean(axis=1) >= dd.mean() - 1e-12)
y = (dd - 0.439)[None, :] * np.array([[1.0 if (k >> j) & 1 else -1.0 for j in range(8)] for k in range(256)])
p_ge = np.mean(y.mean(axis=1) <= (dd - 0.439).mean() + 1e-12)
line = grab(t, "   exact sign-flip")
expect("19. the sign-flip p values equal a direct count", f"p {p_le0:.3f}" in line and f"p {p_ge:.3f}" in line)
expect("19. the pooled step with the six development pairs is described (14 steps)", "(14 steps; described only)" in grab(t, "   the step pooled"))
expect("20. the described block is complete", all(k in t for k in ("measured mean at 120, no line", "per seed: 64-back shift", "cell means at 48 / 96 / 120 measured",
                                                                  "F1's interval at 96", "forms whose step lies inside [L, U] (without F1's fit error",
                                                                  "between-context share at 96: band 4", "the certificate, cell means", "slots in use at 120",
                                                                  "searches that accept nothing", "hours per run")))
expect("20. each form's prediction is printed beside 11.255's table", t.count("(table ") == 6)
expect("20. the judge prints no path of the test folder", TMP not in t and "/foundation-scratch" not in t)
# ------------------------------------------------------------------------------------------------ after the review
def num(t, key, i):
    return float(grab(t, key).split()[i].rstrip(",;)"))


def band_ends():
    return K.COMMITTED


# R-level: the level line reads the FITTED mean, not the measured one
for bump, label in ((0.045, "measured above fitted"), (-0.045, "measured below fitted")):
    best = None
    for st in (0.0, 0.03, 0.06, 0.09, 0.12, 0.15, 0.18, 0.21, 0.236, 0.3, 0.4, 0.5):
        build(d, step=st, bump120=bump)
        rc, t = run(d)
        f, mm = num(t, "F120 =", 2), float(re.search(r"M120 ([\d.]+)", grab(t, "measured mean at 120")).group(1))
        if (f <= K.COMMITTED[1] < mm) or (mm < K.COMMITTED[0] <= f) or (f < K.COMMITTED[0] <= mm) or (mm <= K.COMMITTED[1] < f):
            best = (st, f, mm, t)
            break
    expect(f"23. a cell whose {label} straddles an end of the interval was found", best is not None)
    if best:
        st, f, mm, t = best
        expect(f"23. C128f-F1 reads F120 ({f:.3f}), not M120 ({mm:.3f}): {label}", holds(t, "C128f-F1") == (K.COMMITTED[0] <= f <= K.COMMITTED[1])
               and holds(t, "C128f-F1") != (K.COMMITTED[0] <= mm <= K.COMMITTED[1]))
        gap = float(re.search(r"measured minus fitted ([+-]\d\.\d+)", t).group(1))
        expect("23. the described line gives measured minus fitted", abs(gap - (mm - f)) < 0.002)
# LAW needs S128-F1
build(d, steps={s: 0.40 for s in SEEDS})
rc, t = run(d)
expect("24. level line holds, S128-F1 fails: tier none, the stated line, no LAW sentence",
       holds(t, "C128f-F1") and grab(t, "S128-F1").endswith("(the step is larger than F1 says)") and "predicted the 128-back curve" not in t
       and "LAW" not in t.split("TIER")[1] and "no leg is claimed" in t
       and "the fitted mean lies inside the committed interval, but by the seeds' own spread the step is off the power law's (S128-F1 fails): no leg is claimed" in t
       and "The power law fitted on the development seeds under-states this octave on fresh seeds." in t)
build(d)
rc, t = run(d)
expect("24. the new LAW sentence, word for word, and the owed line", "the fitted mean at 120 lies inside the interval committed before the run, and the seeds' own "
       "step does not refute the law's. With one noise path a seed this is weak: a cell with no cost past 64 back would pass about six times in ten, and a cell at the first law's cost "
       "about two times in three. The prediction was made beforehand and was not refuted on fresh seeds; whether that is 11.213's 'confirmed' is Michael's ruling." in t
       and "Still owed for the law: the certificate tier, the physics ruling on the soft gain, and the Lean law of 11.213's 'Proven'." in t
       and "this meets 11.213" not in t)
expect("24. step sentences with the batch caveat and S128-F1 additions", "a difference between batches cannot be told from a cost of depth (11.253, point 8)" in t
       and "(0.439, taken as stated, without its fit error), at 95% one-sided" in t and "The fresh-seed step does not refute the power law fitted on the development seeds." in t)
build(d, steps={s: 0.236 + 0.3 * (noise[s] / 0.3) for s in SEEDS})
rc, t = run(d)
if grab(t, "S128-COST").endswith("FAILS"):
    expect("24. S128-F1 holds with COST failing: 'does not separate that law from no cost'", "It does not separate that law from no cost: 0 is inside [L, U]." in t)
# level below, S128-F1 holds: a disagreement sentence, not 'under-states'
found = None
for hi_, lo_ in ((1.3, 0.1), (1.6, 0.0), (1.8, 0.1), (2.0, 0.2), (1.5, 0.3)):
    build(d, steps={s: (hi_ if i % 2 == 0 else lo_) for i, s in enumerate(SEEDS)})
    rc, t = run(d)
    if grab(t, "C128f-F1").endswith("(F120 below the interval)") and holds(t, "S128-F1"):
        found = t
        break
expect("25. (setup) a cell with F120 below the interval and S128-F1 holding was reached", found is not None)
if found:
    expect("25. level line below while S128-F1 holds: the disagreement sentence, no 'under-states'",
           "The level line and the step line disagree" in found and "under-states the cost" not in found and "The fresh-seed leg fails." in found)
# H-BOUND: a non-finite or missing largest answer column fails it
for label, val in (("NaN", float("nan")), ("missing", None)):
    build(d)
    lw = json.load(open(f"{d}/runs/C128f_1304.json.law.json"))
    lw["checkpoints"][1]["max_answer_column"] = val
    json.dump(lw, open(f"{d}/runs/C128f_1304.json.law.json", "w"))
    rc, t = run(d)
    expect(f"26. H-BOUND128f: a {label} largest answer column fails the line (exit 0)", rc == 0 and grab(t, "H-BOUND128f").endswith("FAILS on C128f_1304")
           and "not read (H-BOUND128f fails)" in t)
# a valid run that never left chance: grid edge, exit 0, tier none, the stated line
build(d, acc_mod={1308: (0.25, 0.245, 0.25)})
rc, t = run(d)
expect("27. a valid run at chance: exit 0, accuracies printed, no step or level line, tier none, the stated line",
       rc == 0 and "seed 1308 did not leave chance within the budget: the law's prediction for that seed failed, and no cell statistic is read" in t
       and "C128f-F1 (" not in t and "S128-F1 (" not in t and "TIER: none" in t and "1308: 0.250 0.245 0.250" in t)
# ... but an edge shift on a C64f file stays malformed
fake = os.path.join(TMP, "c64e")
shutil.rmtree(fake, ignore_errors=True)
os.makedirs(fake)
for f in os.listdir(K.C64DIR):
    if f.endswith((".json", ".law.json", ".cert.json")) and (f.startswith("C64f_") or f.startswith("C64d_")):
        shutil.copy(os.path.join(K.C64DIR, f), fake)
lw = json.load(open(f"{fake}/C64f_1304.json.law.json"))
for ck in lw["checkpoints"]:
    ck["eval"]["target"] = 0.25
json.dump(lw, open(f"{fake}/C64f_1304.json.law.json", "w"))
build(d)
rc, t = run(d, fake)
expect("28. an edge shift on a C64f file is malformed: exit 2", rc == 2)
shutil.rmtree(fake, ignore_errors=True)
# the eight-seed interval check: each end within 0.0006
saved = K.COMMITTED
build(d)
K.COMMITTED = (0.6556, 0.8235)
rc, t = run(d)
expect("29. committed ends 0.0004 and 0.0000 from the recomputed ones: accepted", rc == 0 and "the recomputed ends are within 0.0006" in t)
K.COMMITTED = (0.655, 0.8248)
rc, t = run(d)
expect("29. an end 0.0013 off the recomputed one: malformed, exit 2", rc == 2)
K.COMMITTED = saved
# the guard reads the LAST non-empty line
build(d, log="x " + K.START + "\ny 11.255 done\nz R-C1 does not hold: stops\n")
rc, t = run(d)
expect("30. a log whose 'done' line is not the last: exit 1", rc == 1)
build(d, log="x " + K.START + "\ny 11.255 done\n\n   \n")
expect("30. trailing blank lines after 'done' are ignored", run(d)[0] == 0)
# BOUND tier with seven usable seeds
build(d, step=-0.25, bad={1302: (48,)})
rc, t = run(d)
expect("31. seven usable seeds and a cell above the recomputed interval: BOUND tier", "BOUND (fresh seeds)" in t and "n 7" in t and "RECOMPUTED" in t)
# an extra checkpoint: R-C3 fails, lines not read
build(d)
lw = json.load(open(f"{d}/runs/C128f_1305.json.law.json"))
c = json.loads(json.dumps(lw["checkpoints"][0]))
c["P"] = 24
lw["checkpoints"].insert(0, c)
json.dump(lw, open(f"{d}/runs/C128f_1305.json.law.json", "w"))
rc, t = run(d)
expect("32. an extra checkpoint at 24: R-C3 fails, lines not read, exit 0", rc == 0 and "lines are not read" in t)
# no filler field: malformed
build(d)
lw = json.load(open(f"{d}/runs/C128f_1303.json.law.json"))
lw["checkpoints"][2]["eval"].pop("filler")
json.dump(lw, open(f"{d}/runs/C128f_1303.json.law.json", "w"))
expect("33. a checkpoint without its filler field: exit 2", run(d)[0] == 2)

# ---------------------------------------------------------------------------- the real physics audit, once, and refusal
build(d)
rc, t = run(d, stub=False)
expect("21. the real physics audit (judge_c6s.py) on the eight synthetic runs: exit 0 and PHYSICS128f reported", rc == 0 and "PHYSICS128f (judge_c6s.py on the eight)" in t)
print(grab(t, "PHYSICS128f"))
import subprocess  # noqa: E402
r = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "/Users/parzival/workspace/foundation-runs/zz_test"], capture_output=True, text=True,
                   env=dict(os.environ, STUDIES_DIR=K.STUDIES))
expect("22. a TMPDIR under foundation-runs is refused", r.returncode == 3 and not os.path.exists("/Users/parzival/workspace/foundation-runs/zz_test"))
print(f"{met} of {total} expectations met")
