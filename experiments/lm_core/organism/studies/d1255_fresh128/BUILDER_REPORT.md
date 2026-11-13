# Builder report: judge_128f.py (DESIGN 11.255)

## What was built (all in /Users/parzival/workspace/foundation-runs/d1255_build/)
- `judge_128f.py`: `judge_128f.py lines D1255 [C64DIR]`. Imports the rung's judge (`judge_128`: valid, acc, load, c6s,
  cell_shift, records, last_line, as_built, band_shares, share) and the step judge (`judge_step`: shift, acc_c, load,
  stats, signflip) from `STUDIES_DIR` (env) or the parent of its own folder. Writes nothing (no judge_lines.json), runs
  nothing but the passive physics audit, prints no path of D1255/C64DIR (they are replaced by "D1255"/"C64DIR" in messages).
- `test_judge_128f.py TMPDIR` and its output `test_judge_128f.out`: 61 of 61 expectations met. Refuses a TMPDIR under foundation-runs (exit 3).
  Run with STUDIES_DIR set to the studies folder (it was `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/studies`).
- Nothing was created under foundation-runs named C128f_ or at foundation-runs/d1255. Test files live in foundation-scratch/d1255_test.

## Exit codes
1: no line ending "11.255 done" in run_128f.log, or a needed file absent (128f runs: json, law, trace, cert, pkl; C64f json/law/cert;
C64d and rung C128d law files for the bootstrap; the four smoke files; snapshot.txt). 2: anything malformed (law file and JSON: seed,
128 back, 120, noise tag 0, K 8, T 2; checkpoints 48/96/120 present and finite; any `write_keys`, `cycle` or `pacemaker` key in
`extra`; cert/trace unreadable; trace without ck48/ck96 reading+rows; eight-seed recomputed interval not equal to the committed one;
a shift at the grid edge). 0: judged, including "a control fails: lines not read".

## Choices where the preregistration is silent
1. "A line ending 11.255 done": any line of the log (not only the last). The rung's step judge looked at the last line.
2. H-BOUND128f and PHYSICS128f are read on all eight runs, including a dropped (invalid) run: they are integrity checks, not statistics.
   V128f's "dropped from every statistic" is applied to SHAPE128f, M120, the step and every described number.
3. If V128f fails: nothing after it is read; the per-seed accuracies are printed as measured (11.253's "per-seed values are reported").
   If H-BOUND128f, PHYSICS128f or SHAPE128f fails (V holds): C128f-F1 and the three step lines are "not read", tier none, the described block still prints.
4. Seven-seed interval is rounded to three decimals before the comparison (as the committed one is); the unrounded one is printed in the interval line
   to three decimals only. The eight-seed check compares both ends rounded to three decimals with [0.655, 0.824].
5. The seven-seed recompute uses the seven usable seeds' own three-point C64f shifts (from the files) and draws noise (N x 7) first, then the 120 beta draw, then the 96 beta draw,
   from one generator seeded 11255, exactly as leg_prereg.py's order (the eight-seed run reproduces [0.655, 0.824], [0.549, 0.726] and bootstrap mean 0.742).
6. BOUND tier uses the used interval's upper end (committed with eight seeds, recomputed with seven). The "none" sentence for M120 below the interval is printed only when the base lines hold.
7. LAW sentence is printed verbatim, plus the table cell's trailing text ("With 11.254 ... Still owed ...") as a separate line. With seven seeds an extra note says the
   "six in ten / two in three" odds were computed for eight.
8. Pooled step (described only): eight (or seven) fresh steps plus the six development run-pair steps; t for the pooled interval is 1.771 (14 steps) or 1.782 (13), hard-coded.
9. R-C3 uses the rung's `records` with noise tag 0 for every run (JSON checks of seed/depth/budget/noise/K/T/extra are done earlier and give exit 2, so R-C3 fails only on
   configuration differing from the as-built file, checkpoints, trace meta, filler count or certificate depth).
10. F-C0: the judge can only read snapshot.txt and the "starts from" line in the log (the driver checked "11.244 done" and the absence of other C128f files before the start).
11. C64f certificate cell means are over the usable seeds. C64f's JSON arm is checked only as `judge_step.load` checks it (no write_keys/cycle/pacemaker, as the step judge does).

## Doubts about the preregistration (implemented as written)
- The tier sentence's "about six times in ten ... about two times in three" holds for eight seeds; the table in 11.255 itself gives 62% and 67%, fine, but the judge's seven-seed case has different odds (flagged in output only).
- "H-BOUND128f on every run" and "PHYSICS on the eight" versus "an invalid run is dropped from every statistic": read as above (choice 2); the entry does not say.
- 11.255 says "if one run is dropped, the judge recomputes the interval"; a second drop makes V128f fail, so no interval for six seeds exists. Consistent, just noted.
- S128-F1's tolerance uses F1's standard error 0.034 but the interval of C128f-F1 draws it too; the two are not independent of each other (as in the preregistration's own table). No change.
- The entry's statement "the judge reproduces the 64-back shifts above within 0.0006": the real C64f shifts reproduce the table (max difference below 0.0005), so the margin is thin on rounding at three decimals (table values are rounded to 0.001).

## Tests (61, all met; test_judge_128f.out)
1 no done line (exit 1); 2 missing run file, 2b missing smoke file (exit 1); 3 every cell at F1's step (all lines, LAW sentence, M120 0.758, Delta +0.236,
committed interval used); 4 M120 below (tier none, "under-states"); 5 M120 above (BOUND); 6 one invalid run (dropped, n 7, t 1.943, seven-seed interval recomputed and used,
M120 over seven); 7 two invalid (V128f fails, nothing read); 8 broken shape; 9 failed control file; 10, 10b F-C0 (snapshot, no start line); 11, 11b R-C3 (trace meta, certificate depth);
12 malformed, exit 2 (law seed/depth/budget/noise tag/K; JSON seed/depth/budget/noise tag; write_keys all and none; cycle; pacemaker; NaN accuracy; checkpoint missing; frozen null missing;
trace without ck96_reading); 13, 13b H-BOUND (bound false; bound never acted); 14 failing physics audit; 15 a 64-back shift not the table's; 16, 17 S128-COST/BOUND/F1 against hand
computations (four step settings); 18 eight-seed recomputed interval equals [0.655, 0.824], 96 interval [0.549, 0.726], six development steps (mean +0.392); 19 sign-flip p equal to a direct
count, pooled step; 20 described block complete, each form beside the table, no path printed; 21 the real judge_c6s.py on the eight synthetic runs passes; 22 TMPDIR under foundation-runs refused.

## Not tested
- The judge on real C128f files (none exist); the synthetic runs carry real C128d trace/certificate/law structure but only rewritten accuracies, so band shares, certificate numbers, hours and
  wear are real numbers from the rung's runs repeated across seeds, not distinct per seed.
- A shift at the grid edge (exit 2), a corrupt npz, a log whose "done" line is not last, a seven-seed case with a BOUND tier, a failing eight-seed interval check (would need altered development runs).
- The physics audit only on the synthetic runs (once); stubbed elsewhere.

## Changes after the review (REVIEW.md; the coordinator's list)
Tests: 84 of 84 (was 61). The earlier judge is kept as `judge_128f.before_review.py`.
1. C128f-F1 is read on F120 = mean over usable seeds of the shared curve at each seed's three-point shift, at 120, against the committed interval
   (recomputed interval unchanged). The measured mean M120 is described beside it with measured minus fitted (also at 96 and 48). BOUND tier and the
   "below" sentence use F120. The interval at 96 stays described (fitted and measured mean at 96 both shown).
2. LAW (fresh-seed leg) needs S128-F1 too. Level line inside and S128-F1 failing: tier none with the stated line; no LAW sentence. BOUND unchanged
   (base lines and F120 above).
3. New LAW sentence and the separate "Still owed" line; the seven-seed odds note kept.
4. Step sentences in full (COST with batch caveat, BOUND with "taken as stated", F1 holds with the two additions, F1 fails low/high), plus the 11.253
   "always" estimate sentence with the batch note (R-C1 ties the code) and, for "fails low", the list of forms above U (refuted) and inside [L, U] (not).
5. H-BOUND128f: `not (c <= 2 + 1e-9)`, so a NaN or missing largest answer column fails the line (exit 0).
6. A valid run whose 128-back shift is at the grid edge: exit 0, accuracies printed, no step or level line, tier none, the stated sentence (SHAPE, H-BOUND and
   PHYSICS are still read first). An edge shift on a C64f file is malformed (exit 2).
7. Eight-seed interval check: each recomputed end within 0.0006 of the committed end (full precision), else exit 2. Seven seeds: recomputed ends rounded to three decimals.
8. Guard: the last non-empty line of run_128f.log must end with "11.255 done" (else exit 1).
9. Other review items taken (plain fixes, listed): M3 (a "below" level line with S128-F1 holding or failing low prints a disagreement sentence instead of
   "under-states"; a BOUND tier with S128-F1 failing high adds the same disagreement sentence; "under-states" is printed only with S128-F1 failing high and carries
   the batch caveat of M4b); S2 (via item 6); S6 (via item 4); S7 (via item 7); S8 (via item 8); review note on `filler`: a missing `filler` field at 48/96/120 is now
   malformed (exit 2), since judge_1214.valid would count it valid.
   Left for a decision (entry text or driver, not the judge): M2 (extension rule), S1 (false-fail rate sentence), S3 to S5 (driver), S9 (extra limits), the note on the
   forecast in law_data_first, and whether the "Still owed" list should mention the stage-2 narrowed grant.
New tests (23 to 33): level line reads F120 not M120 (cells found where measured and fitted fall on opposite sides of an end, both directions); LAW needs S128-F1 and
the LAW sentence word for word; step sentences; level below with S128-F1 holding; NaN and missing answer column; a valid run at chance; C64f edge shift exit 2;
interval ends within 0.0006 (accepted and rejected); done line not last (exit 1) and trailing blanks; seven seeds with BOUND; an extra checkpoint (R-C3); missing filler.
Untested still: a seven-seed interval for dropped seeds other than 1302/1303, and the judge on real C128f files.
