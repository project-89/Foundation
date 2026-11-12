"""test_judge_step.py TMPDIR: passive tests of judge_step.py on synthetic law files (and C64f's real, judged files).
It writes only under TMPDIR. No organism runs."""
import contextlib
import io
import json
import math
import os
import shutil
import sys
import numpy as np
import judge_step as J

TMP = sys.argv[1]
met, total = 0, 0


def expect(what, cond):
    global met, total
    total += 1
    met += bool(cond)
    print(("ok   " if cond else "MISS ") + what)


def ck(P, a, context=1.0):
    return {"P": P, "eval": {"target": float(a), "context": context, "filler": 1.0}, "shuffled": {"target": 0.25},
            "frozen": {"target": 0.25}, "in_use": 70}


def write(folder, name, c, marks, bad=None, off=None):
    os.makedirs(folder, exist_ok=True)
    cks = [ck(P, off[P] if off and P in off else J.acc_c(c, float(P)), 0.5 if bad == P else 1.0) for P in marks]
    json.dump({"checkpoints": cks}, open(os.path.join(folder, name + ".json.law.json"), "w"))


def build(d, c32, c32l=None, c64l=None, done=True, bad=None, off=None, skip=None):
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    for s in J.SEEDS:
        if skip != s:
            write(d + "/runs32", f"A32b_{s}", c32[s], (24, 48, 96, 160, 256), (bad or {}).get(s), off)
        write(d + "/runs32", f"A32l_{s}", (c32l or c32)[s], (24, 48, 96, 160, 256))
        write(d + "/runs64", f"B64l_{s}", (c64l or J.C64F)[s], (48, 96, 120))
    open(d + "/run_1244.log", "w").write("x\n" + ("2026-11-13 00:00:00 11.244 done\n" if done else "running\n"))


def run(d):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = J.lines(d, J.C64DIR)
    return rc, buf.getvalue()


def grab(text, key):
    line = [x for x in text.splitlines() if x.startswith(key)][0]
    return line


d = os.path.join(TMP, "case")
flat = {s: J.C64F[s] - 0.236 for s in J.SEEDS}
build(d, flat, done=False)
rc, t = run(d)
expect("1. no 'done' line: exit 1, nothing judged", rc == 1 and "S-" not in t)

build(d, flat)
rc, t = run(d)
expect("2. step 0.236 on every seed: exit 0 and C64f's table reproduced", rc == 0 and "preregistered table: yes" in t)
expect("2. Delta within 0.002 of +0.236", abs(float(grab(t, "Delta").split()[1].rstrip(",")) - 0.236) < 0.002)
expect("2. S-VALID, S-SHAPE, S-F1, S-BOUND, S-COST all hold",
       all(grab(t, k).rstrip().endswith("HOLDS") for k in ("S-VALID", "S-SHAPE", "S-F1", "S-BOUND", "S-COST")))
expect("2. the lever arm (same files) gives the same Delta", "the lever arm" in t and "+0.236" in grab(t, "   the lever arm"))

rng = np.random.default_rng(7)
noise = {s: float(0.3 * rng.standard_normal()) for s in J.SEEDS}
build(d, {s: J.C64F[s] - 0.0 - noise[s] for s in J.SEEDS})
rc, t = run(d)
steps = np.array([noise[s] for s in J.SEEDS])
m, se = steps.mean(), steps.std(ddof=1) / math.sqrt(8)
got = grab(t, "Delta").replace(",", "").split()
expect("3. noisy steps: Delta and se equal the injected ones within 0.003", abs(float(got[1]) - m) < 0.003 and abs(float(got[3]) - se) < 0.003)
f1 = abs(m - 0.236) <= 1.895 * math.sqrt(se ** 2 + 0.034 ** 2)
expect("3. S-F1, S-BOUND, S-COST agree with a hand computation",
       grab(t, "S-F1").rstrip().endswith("HOLDS") == f1 and grab(t, "S-BOUND").rstrip().endswith("HOLDS") == (m + 1.895 * se <= 0.439)
       and grab(t, "S-COST").rstrip().endswith("HOLDS") == (m - 1.895 * se > 0))

big = {s: J.C64F[s] - 0.9 for s in J.SEEDS}
build(d, big)
rc, t = run(d)
expect("4. step 0.9: S-F1 fails (larger), S-BOUND fails, S-COST holds",
       "FAILS (the step is larger" in grab(t, "S-F1") and grab(t, "S-BOUND").endswith("FAILS") and grab(t, "S-COST").endswith("HOLDS"))
build(d, {s: J.C64F[s] + 0.3 for s in J.SEEDS})
rc, t = run(d)
expect("5. step -0.3: S-F1 fails (smaller), S-BOUND holds, S-COST fails",
       "FAILS (the step is smaller" in grab(t, "S-F1") and grab(t, "S-BOUND").endswith("HOLDS") and grab(t, "S-COST").endswith("FAILS"))

build(d, flat, bad={1303: 48})
rc, t = run(d)
expect("6. one seed with an invalid checkpoint: dropped, n 7, S-VALID holds", "1303" in t and "DROPPED" in t and "n 7" in t and grab(t, "S-VALID").endswith("HOLDS"))
build(d, flat, bad={1303: 48, 1306: 96})
rc, t = run(d)
expect("7. two seeds invalid: S-VALID fails and no step line is read", grab(t, "S-VALID").endswith("FAILS") and "no step line is read" in t and "S-F1" not in t)

build(d, flat, off={160: 0.50})
rc, t = run(d)
expect("8. a broken shape (0.50 at 160 on every run): S-SHAPE fails and the step lines are not read",
       grab(t, "S-SHAPE").endswith("FAILS") and "not read (S-SHAPE fails)" in t)

build(d, flat, skip=1305)
rc, t = run(d)
expect("9. a missing run file: exit 2", rc == 2)

build(d, flat, c32l={s: J.C64F[s] - 0.1 for s in J.SEEDS})
rc, t = run(d)
expect("10. lever step 0.100 against as-built 0.236: the difference by seed is -0.136", "mean -0.136" in t)
print(f"{met} of {total} expectations met")
