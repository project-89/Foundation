"""test_judge_step.py TMPDIR: passive tests of judge_step.py on synthetic law files (and C64f's real, judged files).
TMPDIR MUST BE OUTSIDE foundation-runs: the synthetic files carry seeds 1301-1308 in their names, and 11.244's driver
stops if it finds such files under the runs folder. It writes only under TMPDIR. No organism runs."""
import contextlib
import io
import json
import math
import os
import shutil
import sys
import numpy as np
import judge_step as J

TMP = os.path.abspath(sys.argv[1])
assert "/foundation-runs" not in TMP, "TMPDIR must be outside foundation-runs"
met, total = 0, 0


def expect(what, cond):
    global met, total
    total += 1
    met += bool(cond)
    print(("ok   " if cond else "MISS ") + what)


def ck(P, a, context=1.0):
    return {"P": P, "eval": {"target": float(a), "context": context, "filler": 1.0}, "shuffled": {"target": 0.25},
            "frozen": {"target": 0.25}, "in_use": 70}


def write(folder, name, seed, depth, per, c, marks, lever, bad=None, off=None, rec_seed=None, extra=None):
    os.makedirs(folder, exist_ok=True)
    cks = [ck(P, off[P] if off and P in off else J.acc_c(c, float(P)), 0.5 if bad and P in bad else 1.0) for P in marks]
    json.dump({"seed": rec_seed or seed, "K": 8, "T": 2, "depth": depth, "per_combo": per, "noise_tag": 0, "checkpoints": cks},
              open(os.path.join(folder, name + ".json.law.json"), "w"))
    json.dump({"seed": seed, "extra": extra if extra is not None else ({"write_keys": "none"} if lever else {})},
              open(os.path.join(folder, name + ".json"), "w"))


def build(d, c32, c32l=None, c64l=None, done=True, bad=None, off=None, skip=None, **kw):
    """kw: per-run overrides for A32b of seed 1302 (rec_seed, extra) or marks32 for every A32b."""
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    for s in J.SEEDS:
        more = {k: v for k, v in kw.items() if k in ("rec_seed", "extra")} if s == 1302 else {}
        if skip != s:
            write(d + "/runs32", f"A32b_{s}", s, 32, 256, c32[s], kw.get("marks32", (24, 48, 96, 160, 256)), False,
                  (bad or {}).get(s), off, **more)
        write(d + "/runs32", f"A32l_{s}", s, 32, 256, (c32l or c32)[s], (24, 48, 96, 160, 256), True,
              extra=kw.get("lever_extra"))
        write(d + "/runs64", f"B64l_{s}", s, 64, 120, (c64l or J.C64F)[s], (48, 96, 120), True)
    open(d + "/run_1244.log", "w").write("x\n" + ("2026-11-13 00:00:00 11.244 done\n" if done else "running\n"))


def run(d, c64=J.C64DIR):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = J.lines(d, c64)
    return rc, buf.getvalue()


def grab(text, key):
    return [x for x in text.splitlines() if x.startswith(key)][0].rstrip()


d = os.path.join(TMP, "case")
flat = {s: J.C64F[s] - 0.236 for s in J.SEEDS}
build(d, flat, done=False)
rc, t = run(d)
expect("1. no 'done' line: exit 1, nothing judged", rc == 1 and "S-" not in t)
build(d, flat)
rc, t = run(d)
expect("2. step 0.236 on every seed: exit 0 and C64f's table reproduced", rc == 0 and "preregistered table: yes" in t)
expect("2. Delta within 0.002 of +0.236", abs(float(grab(t, "Delta").split()[1].rstrip(",")) - 0.236) < 0.002)
expect("2. all five lines hold", all(grab(t, k).endswith("HOLDS") for k in ("S-VALID", "S-SHAPE", "S-F1", "S-BOUND", "S-COST")))
expect("2. the lever arm (same curves) gives the same Delta", "+0.236" in grab(t, "   the lever arm"))
expect("2. predicted accuracies on these seeds are the entry's (F1 0.441 at 48, 0.801 at 96)",
       "F1 power 0.441" in grab(t, "   accuracy at 48") and "F1 power 0.801" in grab(t, "   accuracy at 96"))
rng = np.random.default_rng(7)
noise = {s: round(float(0.3 * rng.standard_normal()) / 0.0005) * 0.0005 for s in J.SEEDS}   # on the judge's grid
build(d, {s: J.C64F[s] - noise[s] for s in J.SEEDS})
rc, t = run(d)
steps = np.array([noise[s] for s in J.SEEDS])
m, se = steps.mean(), steps.std(ddof=1) / math.sqrt(8)
got = grab(t, "Delta").replace(",", "").split()
expect("3. noisy steps: Delta and se equal the injected ones within 0.003", abs(float(got[1]) - m) < 0.003 and abs(float(got[3]) - se) < 0.003)
expect("3. S-F1, S-BOUND, S-COST agree with a hand computation",
       grab(t, "S-F1").endswith("HOLDS") == (abs(m - 0.236) <= 1.895 * math.sqrt(se ** 2 + 0.034 ** 2))
       and grab(t, "S-BOUND").endswith("HOLDS") == (m + 1.895 * se <= 0.439) and grab(t, "S-COST").endswith("HOLDS") == (m - 1.895 * se > 0))
real = np.array([J.shift(J.load(J.C64DIR, f"C64f_{s}", s, 64, 120, (48, 96, 120), False), (48, 96))[0] - (J.C64F[s] - noise[s])
                 for s in J.SEEDS])                      # the steps as the judge sees them (C64f's own fitted shifts)
x = real[None, :] * np.array([[1.0 if (k >> j) & 1 else -1.0 for j in range(8)] for k in range(256)])
expect("3. the sign-flip p value for 'mean step <= 0' equals a direct count",
       f"p {np.mean(x.mean(axis=1) >= real.mean() - 1e-12):.3f}" in grab(t, "   exact sign-flip").split(";")[0])
build(d, {s: J.C64F[s] - 0.9 for s in J.SEEDS})
rc, t = run(d)
expect("4. step 0.9: S-F1 fails (larger), S-BOUND fails, S-COST holds",
       "FAILS (the step is larger" in grab(t, "S-F1") and grab(t, "S-BOUND").endswith("FAILS") and grab(t, "S-COST").endswith("HOLDS"))
build(d, {s: J.C64F[s] + 0.3 for s in J.SEEDS})
rc, t = run(d)
expect("5. step -0.3: S-F1 fails (smaller), S-BOUND holds, S-COST fails",
       "FAILS (the step is smaller" in grab(t, "S-F1") and grab(t, "S-BOUND").endswith("HOLDS") and grab(t, "S-COST").endswith("FAILS"))
build(d, {s: J.C64F[s] - noise[s] for s in J.SEEDS}, bad={1303: (48,)})
rc, t = run(d)
got = grab(t, "Delta").replace(",", "").replace("[", "").replace("]", "").split()
expect("6. one seed with an invalid checkpoint: dropped, n 7, S-VALID holds, and t is 1.943",
       "DROPPED" in t and "n 7" in t and grab(t, "S-VALID").endswith("HOLDS")
       and abs((float(got[-1]) - float(got[1])) - 1.943 * float(got[3])) < 0.002)
build(d, flat, bad={1303: (48,), 1306: (96,)})
rc, t = run(d)
expect("7. two seeds invalid: S-VALID fails and no step line is read", grab(t, "S-VALID").endswith("FAILS") and "no step line is read" in t and "S-F1" not in t)
build(d, flat, off={160: 0.50})
rc, t = run(d)
expect("8. a broken shape: S-SHAPE fails and the step lines are not read", grab(t, "S-SHAPE").endswith("FAILS") and "not read (S-SHAPE fails)" in t)
build(d, flat, bad={s: (24,) for s in J.SEEDS[:7]})
rc, t = run(d)
expect("9. checkpoint 24 valid on one run only: S-SHAPE is asked on 2 degrees of freedom at 5.99", "on 2 dof, asked at most 5.99" in grab(t, "S-SHAPE"))
build(d, flat, skip=1305)
expect("10. a missing run file: exit 2 and no verdict", run(d)[0] == 2 and "S-" not in run(d)[1])
build(d, flat, c32l={s: J.C64F[s] - 0.1 for s in J.SEEDS})
expect("11. lever step 0.100 against as-built 0.236: the difference by seed is -0.136", "mean -0.136" in run(d)[1])
fake = os.path.join(TMP, "c64")
shutil.rmtree(fake, ignore_errors=True)
os.makedirs(fake)
for s in J.SEEDS:
    for e in (".json", ".json.law.json"):
        shutil.copy(os.path.join(J.C64DIR, f"C64f_{s}{e}"), fake)
lw = json.load(open(f"{fake}/C64f_1304.json.law.json"))
for c in lw["checkpoints"]:
    if c["P"] in (48, 96):
        c["eval"]["context"] = 0.5
json.dump(lw, open(f"{fake}/C64f_1304.json.law.json", "w"))
build(d, flat)
rc, t = run(d, fake)
expect("12. a C64f run with no valid checkpoint (review M3): the table is NOT reproduced and S-VALID fails",
       "NO, on [1304]" in t and grab(t, "S-VALID").endswith("FAILS") and "S-F1" not in t)
build(d, flat)
lw = json.load(open(f"{d}/runs32/A32b_1303.json.law.json"))
del lw["checkpoints"][1]["frozen"]
json.dump(lw, open(f"{d}/runs32/A32b_1303.json.law.json", "w"))
expect("13. a checkpoint without its frozen null (review S1): exit 2 and no verdict", run(d)[0] == 2 and "S-" not in run(d)[1])
build(d, flat, rec_seed=1399)
expect("14. a file that records another seed (review S2): exit 2", run(d)[0] == 2)
build(d, flat, extra={"write_keys": "none"})
expect("15. an 'as built' run that records the lever's switch: exit 2", run(d)[0] == 2)
build(d, flat, lever_extra={})
expect("16. a 'lever' run without the switch: exit 2", run(d)[0] == 2)
build(d, flat, marks32=(24, 48, 96, 256))
expect("17. checkpoint 160 missing: exit 2 (not treated as an invalid checkpoint)", run(d)[0] == 2)
build(d, flat, off={96: float("nan")})
expect("18. a non-finite accuracy: exit 2", run(d)[0] == 2)
build(d, flat, extra={"cycle": "exact"})
expect("19. an 'as built' run on another cycle: exit 2", run(d)[0] == 2)
print(f"{met} of {total} expectations met")
