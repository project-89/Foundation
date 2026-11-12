# Review of the 128-back rung draft (to be 11.247, `studies/d1247_rung128`)

Reviewer: one independent worker, 2026-11-12. I was read-only on every repository and ran no organism. I ran one
script, `rung128_review/verify.py`, on saved files only. Its output is in `verify.out`. It imports `judge_128.py` and
`judge_1214.py` and runs their own functions on C64d (`d1215/runs64_ks`) and on the soft ladder (`d1215/runs_ks`).

I took the lead's two changes as given:
- the global rename 11.246 → 11.247 and d1246 → d1247;
- the lever pair launched together with the six (LATE_CAP=8).

Line numbers refer to the files in `research_2026-11-12/rung128/` as they stand now, before the rename.

---

## MUST FIX

**M1. Cap and launch order under LATE_CAP=8.** File: `run_128.sh`, lines 18-20, 27-29, 36 and 140-147. Also
PREREG_DRAFT.md lines 21-22 and 237.

Why:
- Line 36 still defaults to `LATE=${LATE_CAP:-7}`. If the lead forgets the environment variable, the run is not the
  one the entry describes.
- Lines 140-141 print "the six are launched" and touch `six_launched` *before* the lever pair is launched. The
  launch instructions (lines 27-29) say 11.244's driver starts on that signal.
- With LATE_CAP=8, `slot_late` is `slot`: the lever launches poll at cap 8, and so does 11.244's `slot()`
  (run_1244.sh:56). When both drivers poll at cap 8, two polls that land inside one launch window can each see 7
  and both launch, which makes 9. 11.245's sentence "so the two cannot pass eight together" [D 28282-28284] then no
  longer holds.
- It also defeats "launched together": 11.244 can take the eighth slot before the second lever run, which then
  waits about 23 h.
- I could not check whether 11.244's driver is already alive (d1244 was not opened). If it is, every launch of
  both drivers is at cap 8 and the same race applies to the six.

Replacement:
- line 36: `LATE=${LATE_CAP:-8}`
- delete lines 140-141.
- after line 147 (`say "the lever pair is launched"`), insert:
  ```
  say "the eight are launched"
  touch "$D/eight_launched"
  ```
- lines 18-20 (header), replace with:
  `#   4  the lever pair: C128L_{105,106}_t0, the same budget and checkpoints, launched right after the six under the same cap of 8 (LATE_CAP 8; DESIGN 11.247 replaces 11.245's yield). Then the line "the eight are launched" and the file d1247/eight_launched.`
- line 28 (launch text), replace "which starts on the line "the six are launched" (or the file
  d1246/six_launched)" with:
  `which starts only on the line "the eight are launched" (or the file d1247/eight_launched); if 11.244's driver is already running, the two drivers poll the same cap of 8 and can reach nine together`
- PREREG line 21, replace "on six of the eight workers." with:
  `on all eight workers: the six and the lever pair launch together. This replaces 11.245's queue order [D 28280-28284].`
- PREREG line 22, replace "11.244's driver starts beside it [D 28280-28284]." with:
  `11.244's driver starts only after the line "the eight are launched", and takes workers as the rung's runs end.`
- PREREG line 237, replace "The six end about 23 hours after they launch. The lever pair runs whenever slots allow
  under the rule of 11.245." with:
  `The eight end about 23 hours after they launch.`

**M2. A crash of judge_c6s.py becomes a recorded PHYSICS128 FAIL.** File: `judge_128.py`, lines 108-110 and
381-386 (also 499).

Why:
- `c6s()` returns only the exit status, and a Python crash also exits 1. So an ImportError, a path fault or a
  traceback in `judge_c6s` / `judge_c6k` would be written into `judge_lines.json` as PHYSICS128 false.
- The tier would then be "none", which breaks the contract that a malformed input is an error status.

Replacement for lines 108-110:
```python
def c6s(paths):
    r = subprocess.run([sys.executable, C6S] + paths, capture_output=True, text=True)
    v = [x for x in r.stdout.splitlines() if x.startswith(("C6S PASSES", "C6S FAILS"))]
    if not v or (r.returncode == 0) != v[-1].startswith("C6S PASSES"):
        raise RuntimeError("judge_c6s.py gave no verdict:\n" + (r.stdout + r.stderr)[-1500:])
    return r.returncode, r.stdout + r.stderr
```
Then move both audits into the `try:` block of `lines()`, right after the trace check at line 344, so that an error
exits 1 before any line is printed:
```python
        phys_main = c6s([f"{d}/runs/{n}.json" for n in MAIN])
        phys_lever = c6s([f"{d}/runs/{n}.json" for n in LEVER])
```
At line 382 use `rc_m, text_m = phys_main`, and at line 499 use `rc_l, text_l = phys_lever`.

**M3. Wrong number: the vocabulary at 64 back.** File: PREREG_DRAFT.md, line 33 and lines 211-212.

Why: [LMF 191] says "Seeds 105/106: ... 16/15 at 64, 16/16 at 128". Seed 106 had 15 distinct fillers at 64 back,
not 16.

Replacements:
- line 33: `The filler vocabulary is full on both seeds at 128 back (16 distinct items); at 64 back it was 16 on seed 105 and 15 on seed 106 [LMF 191].`
- lines 211-212: `5. **Vocabulary.** It is full (16) on both seeds at 128 back. At 64 back it was 16 on seed 105 and 15 on seed 106 [LMF 191], so on seed 106 this octave also adds one item. Whatever it shows is for a world whose 16 interfering items recur [LMF 294-295].`

**M4. The standard error's source is misattributed.** File: PREREG_DRAFT.md, line 180 and lines 196-197 (and NOTES
choice 6).

Why: [LDF a2 §2], line 23, gives 0.115 for "paired 64/128 on 6 *new* seeds (one path each depth)". The same line
gives "F1 vs F4: 1.3 se". Neither number is for 2 seeds × 3 paths, and paths within one seed are not independent
units.

Replacements:
- line 180: `... The paired step's standard error is about 0.115 for six independent seeds with one path each [LDF a2 §2]; for two seeds × three paths it has not been computed.`
- lines 196-197: `- On six independent seeds the paired step's standard error would be about 0.115 log2 units, and F1 against F4 would be 1.3 standard errors [LDF a2 §2]. This cell has two seeds, so it separates them less.`

---

## SHOULD FIX

**S1. Closed ends are not stated.** File: PREREG_DRAFT.md, lines 142-145 and 155-165.

Why: the judge uses closed intervals (`lo <= m <= hi`). The outcome rows share their endpoints, at 0.749, 0.770,
0.802, 0.916 and 0.940.

Add after line 145: `Every interval is closed at both ends; at a shared endpoint the inclusive line decides the row (M120 = 0.749 is LAW; M120 = 0.916 is LAW, not BOUND).`

**S2. The BOUND wording claims more than its line tests.** File: PREREG_DRAFT.md, line 152.

Why: "(β ≤ 0.29)" is F1's fit-only upper bound on β. The line itself tests M120 ≥ 0.749, which on F1's own fit
corresponds to β ≤ about 0.33 (my arithmetic, with c0 5.6205 and k 3.2519).

Replace with: `"On the development seeds, accuracy at 128 back was at least F1's lower 90% end (0.749), so the budget was no larger than the 16-64 power law allows."`

**S3. Two rules the code applies are not written in the draft.** File: PREREG_DRAFT.md, lines 91-92 and 141.

Why: the code (as judge_1214 and judge_confirm do) includes invalid runs in M120 but excludes invalid checkpoints
from SHAPE128.

Add:
- to line 92: `Invalid runs are included in the mean, as for H-CONFIRM (judge_confirm.py); an invalid run fails V128.`
- to line 141: `Only valid checkpoints enter, as in judge_1214; rows without a reading are left out of the band shares and counted.`

**S4. A described-only arm can block the lines.** File: `judge_128.py`, lines 263-264 and 312-315.

Why: `needed()` requires all five lever files, and R-C3 checks the lever's records. So a lever crash, or a lever
certificate that fails at 128 back, stops every line, even though the lever pair is "described only".

Fix, in one of two ways:
- state it in the draft as a control: `R-C3 and the judge's completeness need all eight runs; a lever failure is a set-up fault and the lines wait`;
- or make the lever files optional in `needed()` and print "lever pair: not complete".

**S5. A malformed input can stop the judge after verdicts are printed.** File: `judge_128.py`, `load()` at
lines 185-189.

Why: `cert["bound"]["holds"]` and `cert["replay_identical"]` are indexed only after V128 is printed. A malformed
certificate would then exit 1 with a partial `judge_lines.txt`. The judge also does not check, as
judge_confirm.py:50 does, that the JSON's eval is the eval at 120.

Add inside `load()`:
```python
    if cert and not isinstance(out["cert"].get("bound", {}).get("holds"), bool):
        raise ValueError(f"{name}: certificate has no bound.holds")
    if 120 in law and abs(j["eval"]["target"] - law[120]["eval"]["target"]) > 1e-12:
        raise ValueError(f"{name}: JSON eval differs from the law file's checkpoint 120")
```

**S6. The numbers behind the verdicts are not saved.** File: `judge_128.py`, line 518.

Why: `judge_lines.json` keeps only booleans.

Before line 517 add:
```python
    res.update(M120=m, M96=M[96], M48=M[48], shift128=c128, chi2=chi2, band4_96=float(cb[4]), band5_96=float(cb[5]), acc120={r["name"]: acc(r["law"][PER]) for r in main})
```

**S7. The judge command names no interpreter.** File: `run_128.sh`, line 31.

Why: plain `python3` may not be the pyenv interpreter that has numpy.

Replacement: `/Users/parzival/.pyenv/versions/3.11.2/bin/python3 <studies>/d1247_rung128/judge_128.py lines d1247 > d1247/judge_lines.txt`

**S8. R-C0 does not check the power.** File: `run_128.sh`, line 103.

Why: the draft says "power 2", and the assertion omits it.

Append to line 103: `and x['answer_bound_power'] == 2`.

**S9. The LAW tier is reachable with no depth cost at all.** This is the builder's choice 6, and the lead should
rule on it before the freeze.

Why: C64d's own M120, 0.9158, is inside [0.749, 0.916]. Either adopt the offered STEP line (Δc ≥ +0.08 added to
LAW), or add to the LAW sentence: `"; a cell with no cost over 64 back would also land here (C64d's own 0.916 is inside)."`

**S10. Bit identity covers 4 back only.** This is the builder's choice 10.

Why: R-C1 compares the snapshots at 4 back only. If the rung uses 11.244's snapshot, cite 11.244's L-C1D (64 back,
bit for bit). Otherwise add an S64_old/S64_new pair, as run_1244.sh:191 does.

**S11. A reading added to the source.** File: PREREG_DRAFT.md, line 170.

Why: "below C64d's 0.0674" is the draft's own reading. LMF 345 says only "s² not falling".

Mark it: `(this draft's reading: below C64d's 0.0674)`.

---

## Verified correct

**The judge against the prereg.**
- V128 is judge_1214.valid verbatim, at 48, 96 and 120.
- H-BOUND128: columns ≤ 2 + 1e-9, `cert.bound.holds` (read_cert uses the same 1e-9), and `answer_gain_cut` > 0 at
  120.
- C128-OLD, C128-F1 (with ≥ 0.70 and V128), C128-BOUND, BAND-ACC [0.77, 0.94] and BAND-SIG (strict, on the cell
  mean at 96) all match the draft.
- The tier logic matches. BOUND is reachable only when V128 and the other base lines hold and M120 > 0.916.
- The outcome table is gap-free and consistent with the code.
- Runs enter by fixed names, with no glob, so none can be dropped or counted twice. A missing file exits 1, and a
  control failure prints no line.

**M120 and the C64d stand-ins.**
- M120 is the plain mean of `law[120].eval.target` over the six, which is judge_1214's reading and judge_confirm's
  statistic.
- On C64d: 0.9158. The JSON eval equals `law[120]` on all six.

**Bands, shift and SHAPE128.**
- The band formula is bands.py's split exactly. Run on the C64d traces it gives band 4 = 0.0426 and band 5 = 0.0239
  at 96 (s² 0.0674; 0.0805 at 48), with no gaps. All six runs have b4 > b5.
- The total matches judge_1214.power_split.
- C64d's free shift is 6.022 (LDF 141), and SHAPE128's χ² is 0.599 on 2 dof.

**OLD.**
- Recomputed with judge_1214's own scipy `fit_cells`, 2,000 resamples, seed 12140 and its P_c formula. The fit is
  A 1.000, k 3.2519, c 5.5357, β 0.4394, with χ²/dof 0.55 and sd_run 0.0619.
- The interval at (64, 120) is 0.814 [0.7295, 0.8987], which is the committed [0.730, 0.899].
- At (128, 120): **0.647 [0.493, 0.802]**. At (128, 96): 0.515 [0.371, 0.659]. P*(128) is 158 [123, 203].
- With the rounded c 5.54 the value is 0.646, as in LMF 334.

**F1, BAND and the other cited numbers.**
- F1 0.840 [0.749, 0.916], P96 0.731 [0.635, 0.820], P* 110, and the F0, F2, F3 and F4 rivals match LDF 275 and
  analysis2.out §3. β 0.236 [0.178, 0.291] matches LDF 265, the step values match LDF 273, and 6.022 and the seed
  gaps (+0.34 to +0.45) match LDF 141 and 157-159.
- BAND 0.86 [0.77, 0.94], 0.861 central, 0.814 and 0.902 at the ends, M96 0.76 [0.65, 0.87], P* 104 [91, 117] and
  the step +0.218 [+0.031, +0.382] match LMF 334-336 and predict128.out.
- The band ranges match LMF 339-340. The raw values 0.0164-0.0212 and 0.0354-0.0393 match handoff2.out lines 52
  and 63.
- The wear forecasts match wear128.out and LMF 337.
- The DESIGN citations I opened all say what the draft says: 23306-23308, 23340-23346, 23382-23384, 25327-25339,
  26692, 26736-26742, 26756, 20411-20436, 18036-18058, 21516, 20134-20142, 27931 and 28280-28284. So do LTD 70,
  146-148, 166-172 and 293-297.

**The driver.**
- `bash -n` passes.
- The probe arguments are `$s 8 128 OUT 120 "{x}" "48,96"`. They have the same form as run64 in run_1215c.sh
  (depth 64→128), with the same environment exports, the same cwd (d388_vocab), PROBE_FINAL_PKL and PROBE_CERT=1,
  and noise_tag carried in the extra JSON only for t > 0.
- C64d's records confirm that run_probe pops noise_tag out of `extra`, so R-C3's `extra == as built` is right.
  11.233's lever runs record `write_keys: "none"` in `extra`.
- The config is byte-identical to d1215's.
- `mine()` counts both the law's probe and the wrapper. Every launch waits for mine() < 8, so the rung alone never
  exceeds 8.
- The final completeness check covers every run file the judge needs. The smoke files, C64d, the config and the
  C6S file are checked earlier.
- The wrapper is safe: run_probe and read_cert read `hw.EVAL_PER_COMBO` at call time (run_probe.py:128,
  read_cert.py:127), and the real runs never load the wrapper. R-C1c covers the code the short runs skip.
- The rename touches every path: D, HERE, the wrapper path at line 118, the titles and the docstrings. No "11.246"
  in these files means the Lean entry.

## Could not verify

- "128 back's first 63 fillers are 64 back's": this would need the world generator, which I did not import.
- Anything that runs an organism: the smoke, R-C1, the certificate at 128 back, the timing (22.4 h) and the memory.
- Whether 11.244's driver is alive now (d1244 is off limits). This bears on M1.
- F1's 400-resample bootstrap: I checked it against the report only, not by rerunning it.
