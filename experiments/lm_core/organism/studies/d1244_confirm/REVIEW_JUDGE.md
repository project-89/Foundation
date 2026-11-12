# Review of `judge_1244.py` (11.244, the lever's confirmation): independent reviewer, 2026-11-12

Reviewed: `build_1244/d1244_confirm/judge_1244.py` (39,611 bytes, 23:58) with `BUILD_NOTES.md`, against DESIGN 11.244
(D 28112-28237), `review_lever.md` section 6, 11.233, 11.237, 11.235, 11.215, and the templates `judge_1233.py`,
`judge_1235.py`, `judge_pg.py`, `judge_c6s.py`, `judge_c6k.py`, `judge_1214.valid`. No organism was run. No repository was
edited. The judge was run only on stand-in trees that I built (`build_1244/standin_review`), with `python3 -B` and
`PYTHONDONTWRITEBYTECODE=1`, niced, one thread. I did not change any of the builder's files.

## Verdict in brief

Every line of 11.244's table is computed with the right quantity, window, threshold, count rule and set of runs. The
definitions are the templates' own: `law`, `acc`, `share` and `wear` have the same AST as in `judge_1233.py`, and
`last_line` has the same AST as in `judge_1235.py`. VALID is `judge_1214.valid`, which is unchanged since
run-d8bfa76f1. H-BOUND is judge_1233's formula. PHYSICS is `judge_c6s.py`'s exit status. PG is `judge_pg.py`, run
unchanged, and it is byte-identical to the copy in run-835de3246, the snapshot that ran 11.215's PG. The Gate rungs are
judge_1235's count. On stand-ins it reproduces 11.237's digits wherever its quantities coincide with them. On 54
one-change variants every line says FAILS when it should and HOLDS at its boundaries.

Two defects must be fixed before the judge is committed:
- **M1.** If an input turns out malformed partway through, up to 18 verdicts are printed before the judge says "nothing
  is judged".
- **M2.** If a judging tool is missing, the line it serves is recorded as FAILS and the judge exits 0.

The rest are SHOULD FIX.

## Line-by-line check against 11.244

| 11.244 line | judge_1244.py | quantity, window, threshold, count, runs | verdict |
|---|---|---|---|
| L-C4 | 424-435 | as built A32b_1301-1308. Median (r - 1.01/n)/n over filler homes with n_eff >= 2000, divided by 2.572e-5, >= 0.5 on >= 7 of 8 (a run with no such home does not count). Share over 160->256 >= 0.01 on >= 7 of 8 | exact; if it fails, A-WEAR and A-ACCEPT are NOT TESTABLE (tested) |
| A-WEAR | 437-442 | A32l, the same median, <= 0.25 on >= 7 of 8; "no such home" counts as not met (as in judge_1233) | exact |
| A-ACCEPT | 444-448 | A32l, `share(.,160,256)` <= 0.005 on >= 7 of 8 | exact |
| A-LEARN | 450-455 | mean over the 8 seeds of the paired lever - as built, >= -0.08 at 96, -0.025 at 160, -0.025 at 256 | exact |
| A-VALID / H-BOUND / PHYSICS | 457-473 | `valid(.[256])`; answer column <= 2+1e-9 at every checkpoint, `cert.bound.holds`, `answer_gain_cut > 0` at 256; `judge_c6s` on the 8 A32l | exact (judge_1233's at 256) |
| B-WEAR | 475-478 | B64l, as A-WEAR, >= 7 of 8 | exact |
| B-ACCEPT | 480-484 | B64l, share 96->120 <= 0.005 on >= 7 of 8; C64f's shares printed | exact |
| B-LEARN | 486-491 | mean over 1301-1308 of B64l - C64f, >= -0.06 at 120, >= -0.10 at 96 | exact |
| B-VALID / H-BOUND / PHYSICS | 493-508 | at 120, on the 8 B64l | exact |
| C-PG | 510-517 | `judge_c6s` on CKl, then `judge_pg.py --c6s STATUS` on the 4 CKl, unchanged | exact (but see M2) |
| C-OUT | 519-523 | pg.json `eval_target`: each CKl >= 0.95, and mean(CKl) >= mean(CKb) - 0.02 | exact |
| D-GATE-DEV | 525-526 | gate_l_score.txt, R1-R5 "1/1" on 101-104, = 20 | exact (equals judge_1235's regex count; gate.py prints "1/1 ... -> PASSES" iff the rung passes) |
| D-GATE-FRESH | 527-531 | lever total >= as built's total - 2, and lever R5 >= as built's R5 - 1, on 1801-1808 | exact |
| PHYSICS-ALL | 533-539 | `judge_c6s` on A, B, C (lever), plus judge_1235's Gate audit on the 12 lever lives | exact |
| L-C3 | 203-219 | kind 0 > 0, kinds 1 and 2 = 0 on A32l_1301 and B64l_1301; `hooks_read_only` on A32l_1301 | exact (judge_1233's K-C3) |
| L-C5 | 342-371 | `extra.write_keys` in the run JSONs of A, B and C, and in C64f; `config.write_keys` in every Gate life, controls and similar record | exact for the batch; smoke "old" runs are not checked (S6) |
| driver controls | 86-97, 326-336 | last lines of seeds, lc0, lc2, lc1, lc1d, lc1l, lc1b (+ "organism C: DIFFERENT"), smoke, guard | exact |

Part B's as-built side is the right data. `C64F = d1215/runs64_ks`, files `C64f_1301-1308.{json,json.law.json,json.cert.json}`.
`run_1215c.sh` wrote them under arm KS from **run-4d4a32cce** with `fcxp0ks_r128.json`. The sources are line 2 of
`d1215/run_1215c.log` and `d1215/arm.txt`, and they agree with BUILD_NOTES. I checked every file: the law, run and
certificate files record seed = the name, depth 64, per_combo 120, noise tag 0, checkpoints 48/96/120, and no
`write_keys`. The accuracies at 120 are 0.969, 0.672, 0.883, 0.812, 0.953, 0.828, 0.961, 0.740, mean 0.852, which is
11.231's table (D 26693). The judge's invocation is the same as `run64()` (`run_probe.py s 8 64 OUT 120 {X} 48,96`,
PROBE_CERT, the same environment), and L-C1D ties the code.

## MUST FIX

**M1. Verdicts are printed before every input has been read, so a malformed file late in the batch leaves a judgment
on a part.**

- **Where.** `judge()` 390-545; docstring lines 20-21 and comment 392.
- **Why.** Several reads happen only after earlier LINE verdicts are printed: `rung_count` (525-528), `gate_audit`
  (533-534), the keys of `cert` (464, 500), and `train_curve` and `judge_pg` in `describe()` (631, 637).
- **Shown on stand-ins.**
  - A score file with no R5 line for one seed: 16 verdicts printed, then "MALFORMED ... nothing is judged", exit 2.
  - A lever Gate life without `routing`: 17 verdicts printed.
  - A K run JSON without `train_curve`: all 18 verdicts printed, exit 2, no `judge_lines.json`.
- **Fix.** Replace lines 382-387 with:

```python
    import contextlib, io
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            rc = judge(d, c64f, k6, dry, missing_ctl)
    except Exception as e:        # any read failure: nothing judge() printed is shown, nothing is judged
        traceback.print_exc()
        print(f"MALFORMED: a file could not be read as expected ({e!r}); nothing is judged.")
        return 2
    sys.stdout.write(buf.getvalue())
    return rc
```

- **This also fixes S3.** The broad `except Exception` covers the case where an uncaught `AttributeError`, for example an
  `extra` written as a list, exits 1, which is the "missing" status (shown).
- **Docstring.** Line 392's comment then holds. Docstring line 21 should say: "with any file unreadable or malformed,
  status 2 and no verdict is printed".

**M2. A missing judging tool is recorded as a failing line, with exit 0.**

- **Where.** `run_tool` 131-136; `needed` 293-302.
- **Why.** If `d1215_k32/judge_pg.py` is absent, Python writes "can't open file" with exit 2 and no "Traceback", so
  `rc_pg != 0` is read as a verdict.
- **Shown.** With `D1244_STUDIES` pointing to a copy of `studies` without `judge_pg.py`, the judge printed "LINE C-PG:
  FAILS, found: (no output)" and exited 0.
- **Same path elsewhere.** A missing `judge_c6s.py` would fail A-PHYSICS, B-PHYSICS and PHYSICS-ALL this way.
- **Fix.** In `needed()`, after line 300, add `runs += [C6S, JPG, os.path.join(STUDIES, "d385_fcx_claims", "decision_d385.json")]`.
  In `run_tool`, replace line 134 with:

```python
    if "Traceback" in r.stderr or r.returncode not in (0, 1):
        raise Malformed(f"{os.path.basename(args[0])} could not run on its inputs (status {r.returncode}):\n{r.stderr[-1500:]}")
```

## SHOULD FIX

**S1. Run identity is never checked.** The judge relies on file names alone.

- **Shown.** I put A32b_1307's files under the name A32b_1308 and every line was read with no complaint. The builder's
  stand-ins went through with 512-per-combination runs under 256 names.
- **Fix.** Insert after line 403:

```python
    def ident(folder, n, depth, budget):
        s = int(n.rsplit("_", 1)[1]); lj = json.load(open(f"{folder}/{n}.json.law.json"))
        rj, cj = json.load(open(f"{folder}/{n}.json")), json.load(open(f"{folder}/{n}.json.cert.json"))
        got = (lj["seed"], lj["depth"], lj["per_combo"], lj.get("noise_tag", 0), max(int(c["P"]) for c in lj["checkpoints"]),
               rj["seed"], rj["depth"], rj["per_combo"], rj.get("noise_tag", 0), cj["seed"], cj["depth"], cj["per_combo"])
        if got != (s, depth, budget, 0, budget, s, depth, budget, 0, s, depth, budget):
            raise Malformed(f"{n}: recorded (seed, depth, budget, noise tag, last checkpoint) {got} is not its name's")
    for n in AB + AL: ident(runs32, n, 32, 256)
    for n in BL: ident(runs64, n, 64, 120)
    for n in BB: ident(c64f, n, 64, 120)
    for n in CB + CL:
        rj = json.load(open(f"{kdir}/{n}.json"))
        if (rj["seed"], rj["K"], rj["per_combo"], rj.get("noise_tag", 0)) != (int(n.rsplit("_", 1)[1]), 32, 512, 0):
            raise Malformed(f"{n}: recorded seed/K/budget is not its name's")
```

  For the Gate, inside `gate_audit` and the L-C5 loop, also require `rec["seed"] == s and rec["name"] == name and
  rec["part"] == part`.

**S2. L-C4's failure does not reach `controls_hold`, and 11.244 is ambiguous here.**

- **Shown.** With L-C4 failing, `judge_lines.json` has `controls_hold: true` and SUMMARY prints "controls hold".
- **Fix.** After line 433 add `out["controls_hold"] = bool(ok_c and lc4); out["lc4_holds"] = bool(lc4)`. At line 542,
  print `"controls " + ("hold" if ok_c and lc4 else "hold except L-C4" if ok_c else "FAIL")`.
- **A ruling is needed before the commit.** 11.244 says both "A control fails ... Nothing is judged" and, for L-C4 alone,
  "A-WEAR and A-ACCEPT are reported as 'not testable'". The judge reads the specific clause, so the other lines are
  still read. The lead should state that reading in the record.

**S3. Uncaught errors exit 1, the "missing" status.** M1's `except Exception` fixes this. Without M1, add
`AttributeError, ImportError, ZeroDivisionError` to the tuple at line 384.

**S4. A failing control exits 0, like a judged run.** The templates exit 1.

- **Where.** Line 420.
- **Fix.** Use `return 3` and say so in the docstring (lines 22-23): "If one fails, the lines are not read (status 3)".

**S5. `--dry` writes the record file.**

- **Where.** Lines 419 and 544 write `judge_lines.json` even under `--dry`. `--dry` reads the lines past failed or missing
  controls. Run by mistake on `d1244`, it would leave a record with lines read past failing controls.
- **Fix.** At both places use `open(f"{d}/judge_lines{'_dry' if dry else ''}.json", "w")`.

**S6. The smoke check's L-C5 leaves out three short runs: SL_old (lever) and S_old, S64_old (as built).**

- **Where.** Lines 240-241.
- **Fix.** Use `names = ("S_new", "SL_new", "S64_new", "KS_b", "KS_l", "S_old", "S64_old", "SL_old")` and
  `lever = ("SL_new", "SL_old", "KS_l")`.
- **Keep the audit as it is.** Run `c6s` on `names[:5]` only, as now.

**S7. `rungs()` does not check enough.** It accepts a block of another arm's name, it lets a second block for the same
seed silently override the first (shown: the later block counted), and it reads "k/n" with n != 1 as a failure.

- **Fix.** Make it `rungs(path, name)`. Raise `Malformed` if `m.group(1) != name`, if a seed's block repeats, if a rung
  line repeats within a block, or if `m.group(3) != "1"`.
- **Also.** `rung_count` should require `set(r) == set(seeds)`.
- **Callers.** Pass `GL`, `GB` and `GL` at lines 525, 527 and 528.

**S8. Provenance is missing from `judge_lines.json`.**

- **Fix.** Record `c64f`, `k6`, `STUDIES`, the sha256 of each C64f law file and the sha256 of `judge_pg.py` and
  `judge_c6s.py`:

```python
out["inputs"] = {"c64f": c64f, "k6": k6, "studies": os.path.abspath(STUDIES),
                 "sha256": {p: hashlib.sha256(open(p, "rb").read()).hexdigest()
                            for p in [C6S, JPG] + [f"{c64f}/{n}.json.law.json" for n in BB]}}
```

  Today's C64f law sha256 prefixes are e2f84d7c6fde, 83d2a017e9ba, 2d1a32a98e30, 3a7e95741f13, 1d7111d44b54,
  1b45fd5782db, 7fbf06ed7f44 and 8ae94ef4732f.

**S9. Outside the judge, noticed: the driver records a Gate crash as a failing launch guard.**

- **Where.** `run_1244.sh` 165-166. When the guard's Gate exits non-zero, no score file is written, `nk` is empty, and the
  driver writes "LAUNCH GUARD DOES NOT HOLD" and stops with "the lever breaks a standing rung". By 11.244 that outcome
  means "do not adopt".
- **Fix.** Before line 165 insert `[ -s "$D/gate_l_score.txt" ] || stops "the launch guard's Gate did not finish (a crash, not a rung)"`.

## How I tested (passive)

**Reproducing 11.237.**
- My own formulas, written from 11.244's text and not from the judge (`indep.py`), give 11.237's numbers on the saved
  runs:
  - LEARN 0.8806/0.8469, 0.9887/0.9753, 0.9952/0.9852
  - wear +0.000 (6 lever runs), +1.092, +0.973, +1.001, +0.896
  - shares at 384-512: 0.0001 ×5 and 0.0000
- On my stand-in tree, every line quantity the judge printed equals `indep.py`'s value to the printed digit.
- The judge reproduces 11.237's digits wherever its quantities coincide with them:
  - L-C4: rates +1.092, +0.973, +1.001, +0.896; shares 160-256 of 0.0505, 0.0368, 0.0572, 0.0344 (judge_1233's "256" column)
  - lever shares 0.0000, 0.0000, 0.0000, 0.0001, 0.0001, 0.0000
  - homes, hearings and clean (16, 8282-33904, 1.0000 (0.9999), and so on)
  - L-C3 counts 8721 and 8468
  - r·n 1.257, 1.294, 1.249, 1.271, 1.267, 1.290 (the lever reviewer's numbers)
  - 11.215's PG table (3 of 4; 1402 at 0.618)
  - 11.231's C64f numbers at 120
- A-LEARN's paired mean over 8 seeds is a new quantity, so no digit of 11.237 corresponds to it. It equals the
  difference of the arm means, as it must.
- **The stand-in tree** (`standin_review/base`). This mapping differs from the builder's:
  - A32b = HZ32_105/106_t4, HZ32_105/106_t3, and L32 105_t0, 105_t2, 106_t1, 106_t2
  - A32l = the six KL32 runs plus two repeats
  - B64l = C64d ×6 + C64f_1307/1308, with `write_keys` written into copies
  - CKl = PG copies, rotated
  - the Gate from gate_ks
  - L-C3 from KL32_105_t4 / KL32_106_t5

**Failing and boundary cases.** All start from `allhold`, where every line holds. The judge said FAILS for each of these:
- L-C4: rate clause 6/8 and share clause 6/8. Both also give NOT TESTABLE for A-WEAR and A-ACCEPT.
- A-WEAR: 6/8, and no qualifying homes on 2 runs.
- A-ACCEPT: 6/8.
- A-LEARN: at 256 alone (-0.0267), 160 alone, and 96 alone (-0.0838).
- A-VALID: slots 121.
- A-H-BOUND: column 2.01 at 48, certificate not holding, and gain cut 0.
- A-PHYSICS: also fails PHYSICS-ALL.
- B-WEAR, B-ACCEPT, B-LEARN (at 120, and at 96 alone at -0.1028), B-VALID (nulls 0.36), B-H-BOUND and B-PHYSICS.
- C-PG: PG-RACE 2/4, PG-OUT on contexts, and PG-CAP.
- C-OUT: one run at 0.94, and a mean difference of -0.021.
- D-GATE-DEV: 19/20.
- D-GATE-FRESH: total 37 < 38, and R5 6 < 7.
- PHYSICS-ALL: a lever Gate life on 1801-1808 and one on 101-104.
- C-PG and PHYSICS-ALL together, from a K lever run.

It said HOLDS at each boundary:
- L-C4 rate 7/8; A-WEAR 7/8; A-ACCEPT 7/8
- A-LEARN at -0.0247
- an invalid checkpoint at 384, which is outside part A
- C-OUT at -0.019
- D-GATE-FRESH at 38/38, and at R5 6 >= 7 - 1 with the as-built side losing one

Every failing-line variant exited 0.

**Controls and exit status.** Each of these gave "the lines are not read" with exit 0 (see S4):
- L-C5 failing on an as-built run, a lever K run, an as-built Gate controls record, and C64f (through the C64F override)
- L-C3 failing on writes and on hooks
- L-C1D failing

Each of these exited 1: a missing Gate life, a missing control file, and a missing C64f certificate.

**Smoke and lc3 modes.** Smoke HOLDS on good stand-ins. It FAILS on each of: answer column 2.1 (SL_new, KS_l),
`write_keys` in S_new, a missing pg.json, `one_respond_each` false, a physics form wrong on S64_new, and a missing
SL_new. lc3 HOLDS on good stand-ins and FAILS on write steps, on hooks and on a missing file, each with the right status.

**No ties at thresholds.** Accuracy denominators divide 384 (32 back), 192 or 384 (64 back) and 512 (K = 32). A mean
over 8 seeds therefore has a denominator dividing 3072, and a mean over 4 a denominator dividing 2048. Neither can equal
-0.08, -0.025, -0.06, -0.10, -0.02 or 0.95 exactly, so the judge needs no epsilon.

**The builder's births finding holds.** On KL32_105_t3, HZ32_105_t4 and HZ32_106_t3 at 512, `born_open` =
`carved_events` = born_race + born_novelty + born_recruit (69, 61, 91), so 11.237's described births are doubled.

## What I could not verify

- Anything about the real 11.244 outputs, because none exist:
  - whether key_step.py's steps.npz at 64 back, the Gate records with `FCXP0KSL`, the K-world lever JSON and the similar
    records have the fields and names the judge reads (I checked this only by reading the code of
    `d1215_k32/run_probe.py`, `run_experiments.py` and `gate.py`: `extra`, `config`, `seed`, `name` and `part` are
    recorded)
  - whether the new snapshot's `judge_pg.py`, `judge_c6s.py`, `judge_c6k.py` and `judge_1214.py` will equal today's
    repository copies. Today they equal run-835de3246's and run-d8bfa76f1's, byte for byte.
- check_write_keys.py's clause F, the driver, and same_run outcomes. These were not in my scope beyond S9, and they need
  dynamics.
- That `gate.score` never prints a rung on more than one seed per block in this driver. It cannot by the driver's loop,
  but S7 would make that certain.

## Incident (rule breach, reported plainly)

- **What I ran.** While looking for other K = 32 runs, I ran
  `find . -maxdepth 3 -name '*K32*pg.json' -not -path './d1235*' -not -path './run-*'` from `foundation-runs`.
- **The breach.** `-not -path` filters what is printed; it does not prune. So `find` listed directory entries under
  `d1235` down to depth 3.
- **What reached me.** No name or content from d1235: all printed hits were in `d1215/runs_pg`.
- **After that.** I did not search the top level again, and every later read used explicit paths.

## Files

- Stand-in trees: `build_1244/standin_review/{base,allhold,v_*,s_*,c64f_missing,c64f_wk}`. These are symlinks to saved
  runs, plus rewritten copies for the variants.
- Scripts and outputs, in the scratchpad (`review/`):
  - `make_tree.py`, `variants.py`, `smoke_tree.py`, `indep.py`, `fncmp.py`, `c64f_id.py`
  - `outs/*.txt`, `out_base.txt`, `out_allhold.txt`
