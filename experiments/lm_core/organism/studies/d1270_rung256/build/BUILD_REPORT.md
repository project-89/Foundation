# BUILD REPORT, 11.270 (the 256-back rung): driver, judge, share reader

Built from entry_11270.md and the templates. No experiment was run; no repository was written; nothing under d1255 was read.
All Python was static (stored JSON/npz/pkl, arithmetic). The pickle loads (smoke judge, dry check) import the snapshot's
`d1213_law/run_probe.py` to get its package on the path, as `replay.load` does; no world is built, nothing trains.

## Files (this folder)
- `run_256.sh`: the driver, derived from `run_128f.sh`. `bash -n` passes; never run (not even `check`).
- `share.py`: `measure(run_json, P)`, the CLI, `--check` (SH-C1).
- `judge_256.py`: `smoke D` (R-C2 and B-C0) and `lines D`.
- `dry_check.py` / `dry_check.out`, `dry_smoke.py` / `dry_smoke.out`: the dry checks and their output. Stand-ins are under
  `/Users/parzival/workspace/foundation-scratch/d1270_standin/` (559 MB; deletable).

## What the driver changes from the template
- Output `d1270` (runs, smoke); log `run_256.log`; arms: X (as built), X6 = X + write_keys none, X7 = X6 + bank_bells 7 + bank 896.
  X6 and X7 are built by a Python call (json.dumps of dicts, `bank` replaced in place, so it occurs once). R-C0 asserts
  x6 == dict(x, write_keys='none'), x7 == dict(x6, bank_bells=7, bank=896), re-parses the two strings, and counts that each key is written once.
- Eight runs `S6_256_s`, `S7_256_s` (s 1301..1304), depth 256, 120 per combination, checkpoint list `96`, cert 1. Launch order interleaves the arms by seed.
- Smokes: `S_old`, `S_new` (as template), `S256_6`, `S256_7` (wrapper `../d1247_rung128/run_probe.py`, depth 256, 2 per combination, checkpoint 1, cert).
- Control order: stage-0 file checks, F-C0, R-C1c, R-C0, SH-C1 (check mode stops here); then smokes, R-C1 (same_run.py), L-C2
  (`$ST/d1244_confirm/check_write_keys.py "$ST" "$RUNG/fcxp0ks_r128.json"`, as run_1244.sh stage 2, with a `slot` wait and skip on restart),
  R-C2 and B-C0 (`judge_256.py smoke`, with `STUDIES_DIR=$ST`); then the eight; `11.270 done`.
- Start line: `R-C1c, R-C0, SH-C1 and F-C0 hold; 11.270 starts from run-e26a50dc3` (the judge checks this exact text). `say "driver $0"` kept.
- F-C0: finds no `S6_256_*` / `S7_256_*` outside d1270/runs; other-driver list d1244 d1247 d1255 d1256 d1256_128 d1269; empty machine; restart rules as template.
- Removed (not needed by this judge): the C64f / C64d / C128d existence loops. Added: existence of `judge_256.py`, `share.py`, `prereg_256.out`,
  `handoff_look.out`, `check_write_keys.py`.
- `HERE` is the script's own folder (`dirname $0`); the rung's files come from `RUNG=$ST/d1247_rung128`.
- The other-driver `ps | grep` pattern is `run_[0-9a-z_]*\.sh` (template: `run_[0-9a-z]*\.sh`; underscore added so `run_128f.sh`-style names match). Harmless widening.
- Verdict files written for the judge: rc0, rc1c, shc1, rc1 (same_run), lc2, rc2.

## Judge: where numbers come from
- Validity (`R.valid`, judge_1214's rule), audit (`R.c6s`, judge_c6s.py), accept-nothing share (`R.share`), `R.load`, `R.acc`, `R.last_line` are imported from the rung's
  `judge_128.py` (via STUDIES_DIR, default the parent of this file's folder), as judge_128f.py does. H-BOUND is judge_128f's block (answer column <= 2 at both
  checkpoints, certificate bound.holds, answer_gain_cut > 0 at 120). `curve` and `fit` are copied from prereg_256.py (importing it would run its analysis).
- Band arithmetic is `share.py` (handoff_look's `split` and weight formula); it handles any number of bands.
- Exit codes: 0 all hold; 1 not complete (no start line or `11.270 done`, files missing); 2 malformed; 3 judged, something does not hold.

## Dry checks (outputs in dry_check.out, dry_smoke.out)
1. `share.py --check` on the real runs: SH-C1 HOLDS (C64f 96, C128d 96 and 120; largest difference 0.00042 of the 0.0005 asked, which is the printed rounding).
2. `judge_256.py lines` (in process, judge DEPTH set to 128 for the dry run only, and each seed's identity fields edited in the copies) on a tuned stand-in: all nine
   lines hold, final line `THE HAND-OFF'S FIVE LINES HOLD`, exit 0. The refusal path (no `11.270 done`) exits 1.
3. Each line fails, and holds elsewhere, by altering stand-in data: V256 (two invalid runs fail; one invalid run is dropped, named, t 2.920 used, holds), H-BOUND
   (column 2.4; certificate bound false), PHYSICS (no in-use checks), WEAR (0.05 on one run), SHARE-6 (below and above), SHARE-7 (below and above), BAND-6 (band 5
   weight 0.07; bands 0-4 sum 0.13), BAND-7 (band 6 weight low; s2(seven) not above on one seed; ratio 1.01 to 1.07), ARM-ACC (no gain; noisy; two pairs gives "not judged"),
   plus a failed verdict file and a records failure (control fails, lines not read). The stand-in's s2 values of the 4 runs of an arm are equal by construction (tuned to a target).
   Unaltered, real 128-back data are not expected to satisfy the 256-back thresholds (SHARE-6 would fail above: s2 0.057).
4. Smoke judge on stand-ins from the stored S128 smoke (depth passed as 128 for the dry run): holds; fails for wrong depth, narrow reading, rates not a third, bank 768,
   six rates, wrong arm configuration (each on the expected check). 5. `bash -n run_256.sh`: ok.

## Deviations, ambiguities, things that look wrong or unmeasured
1. "Static" L-C2: run_1244.sh's own header says it uses "a few seconds of dynamics" (one tuning call). The driver runs it exactly as 11.244 did; I did not run it.
2. BAND-7's "s2(seven) above s2(six) on every paired seed": with fewer than 3 valid pairs the spec says nothing for this clause; I require at least 1 valid pair (zero pairs fails). ARM-ACC with under 3 pairs is "not judged", counts as not holding.
3. "The ratio of the arms' mean s2": taken as the ratio of each arm's mean over its own valid runs (not over paired seeds only). "The weights of bands 0 to 4 sum": the sum of the arm's mean weights. "Band 6's share of the reading's power": the arm's mean of that run's power share.
4. If V256 fails the judge stops there (as judge_128f does) and prints per-run accuracies as measured; H-BOUND, PHYSICS, WEAR are then not read. If any of the first four fails the other lines are still printed and the final line says nothing is concluded about the forms.
5. I added R-C3 (records: arm configuration, depth 256, 120 per combination, noise tag 0, K 8, T 2, checkpoints 96/120, meta, 255 fillers) as a control read before the lines; the spec's control list does not name it (the template has it).
6. The described block gives the shift of each run from two points (96, 120) with prereg_256's `fit`; a run at the floor or ceiling can give an edge value (no guard, described only).
7. `bank_bells` with the default `bank_source` ("senses") appears not to have been exercised by any stored run I looked at (d317, d340 use "slots"). organism.py's reading width should equal `bank` (reshape by bank_rates), and B-C0 on the smoke is the first check. A failure there would stop the driver before the eight.
8. The spec's "equal band power for the new band" is not checked by a control; BAND-7 reads the new band's power share (0.10 to 0.19) as a line.
9. The spec's smoke "one evaluation trial per combination" at 256 back and the smoke's duration are not forecast here (S128 took about half an hour at 128 back).
10. The three-point prediction table (prereg_256.out) is entered as constants (six-band low and high rows listed separately).

## Format assumptions and evidence
- Trace npz keys `ck{P}_reading` (rows x 128 bands), `ck{P}_rows` (column 0 = context), `meta` = [seed, K, depth, per combination, noise tag]: C128L_105_t0.json.trace.npz, S128 smoke.
- Smoke trace: `pres` shape (16*per*(depth+1), 5), `ck1_reading` (16, width), `ck1_rows` (16, 6): judge_128.smoke code and the S128 files (read by the dry smoke).
- Law file: `checkpoints[].P/eval/shuffled/frozen/in_use/stats{searches,no_accept,answer_gain_cut}/max_answer_column`; JSON has no `noise_tag` key when 0, `extra` holds the arm configuration: C128L_105_t0.*.
- Certificate: `bound.holds`, `depth`, `replay_identical`, `share_certified`: C128L_105_t0.json.cert.json, S128.json.cert.json.
- Pickle: an `lm_core.organism.organism.Organism` with `.bank`, `.bank_rates`, `.substrate.bank_state` shape (1, bank): d1247/smoke/S128.final.pkl loaded with the snapshot's d1213_law on the path (from any cwd).
- Checkpoint list `96` gives law checkpoints [96, 120] (as `48,96` gave [48, 96, 120] in C128d).

## After the review (changes by number; dry checks re-run: dry_check.out, dry_smoke.out; `bash -n run_256.sh` ok)
1. Driver: L-C2 now also on X7 (`$SM/x7.json`, output `$SM/lc2_7.txt`, same skip-on-restart); comments no longer call L-C2 static.
2. Driver: a run not complete after the wait is moved (mv only) to `d1270/failed/NAME.first/`, marked `OUT/NAME.retried`, relaunched with the same probe call (X6 or X7 by name), cap kept (`slot`); then `wait`; runs still incomplete go to `d1270/failed_runs.txt` (one name a line, with a say line); only then `11.270 done`. A marked run is never retried again. Untested by design (driver never run). Note: a restart after a retried run died mid-way meets the stage-3 "json without all outputs: delete by hand" guard.
3. Driver header: launch line uses `>>` and `echo $! > d1270/driver.pid`; judge command line added.
4. Driver: comment that `mine()` does not count the numpy-only hole test (mine() unchanged).
5. Judge: `failed_runs.txt` read; named runs are INVALID ("did not finish after one rerun"), files not required, dropped from every statistic; other files still required; an unknown name is "malformed".
6. Judge: ARM-ACC with under 3 valid pairs prints "ARM-ACC: not judged (fewer than 3 valid pairs): nothing is concluded from it" and the final line carries that reason.
7. Judge: BAND-7 with no valid pair is "not judged" likewise; the line states how many pairs it used. (With the V256 rule of 3 valid per arm there are always at least 2 pairs, so this branch cannot be reached by a judged tree; it is guard code, not exercised.)
8. Judge: all-hold final line is now "THE FIVE LINES HOLD: the share fell with six bands as the hand-off says, a seventh band restored it, and the seven-band arm learned more".
9. Judge: the fixed sentence is printed under ARM-ACC (also when not judged).
10. Confirmed: the judge prints no comparison with the fresh-seed leg's 128-back runs.
Dry checks added: (a) S7_256_1303 listed in failed_runs.txt, files absent: runs to its final line, names the run, V256 holds with 3 of 4; two failed in one arm: V256 FAILS; (b) two valid pairs: ARM-ACC not judged, final line says so; (c) bash -n ok.
