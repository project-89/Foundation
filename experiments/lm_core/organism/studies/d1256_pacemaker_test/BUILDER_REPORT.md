# Builder report: the driver and judge of the pacemaker test (DESIGN 11.256)

No organism dynamics ran. No git write, no process killed, no agent started, `/Users/parzival/workspace/foundation-runs/d1256`
does not exist, `/Users/parzival/workspace/foundation-runs/d1244` was not read. Writes: this folder and
`/Users/parzival/workspace/foundation-scratch/d1256_test/` only.

## 1. What was built (all in `/Users/parzival/workspace/foundation-runs/d1256_build/`)

| file | what |
|---|---|
| `run_1256.sh` | the driver, derived from `run_1235.sh` (structure, `mine`/`slot`, probe/kworld/gate functions, stop lines) with the rung driver's start-of-run guards and S128 smoke |
| `judge_1256.py` | `smoke D` and `lines D [REF_DIR] [--dry]`, derived from `judge_1235.py` |
| `pm_report.py` | passive: pacemaker report of a trained organism's pickle, as JSON |
| `twin_run.py` | thin wrapper that imports and calls the frozen `same_run.py` unchanged; names what is left out; last line `P-C2 HOLDS/FAILS` (see 4: not strictly needed) |
| `run_probe.py` | **not in the brief's list**; the probe wrapper for the 32-back runs and S32_pm, needed because the frozen certificate cannot run on an organism with a pacemaker (see 3, doubt A) |
| `fcxp0ks_r128.json` | byte-for-byte copy of the ladder's configuration (`foundation-runs/d1215/fcxp0ks_r128.json`), as the bridge's folder has |
| `tests/` | outputs and scripts of the static tests (section 6) |

## 2. How each control and line is implemented (file:line)

Driver `run_1256.sh`: P-C1c 128-136 (probe and certificate code = ladder snapshot's; extra: the other instruments the driver and judge use = the bridge snapshot's), P-C0 137-163 (python asserts, 4 arms x {probe, Gate}), real-start guards 114-127 (11.244 line by `grep -q`, `mine` = 0, snapshot.txt, no earlier start alive, this script is the snapshot's own), short runs 170-190, P-C1 192-195, P-C2 196-197, P-C2b 198-199, P-C3+P-C4 200-202, batch 204-221, final checks and "11.256 done" 222.

Judge `judge_1256.py`:
- REFERENCE (means 0.869/0.987/0.993, K targets 1.000/0.996/0.998/0.999 to 3 decimals, else "NOT REPRODUCED", no line read, status 1): `reference` 248.
- P-C0, P-C1, P-C2, P-C2b, P-C3 (short), P-C4 from the driver's verdict files `smoke/pc0, pc1a, pc1e, pc1c, pc2, pc2b, pc4`: `controls` 260.
- In-judge: every PM run and Gate life records cycle exact, pacemaker 64, noise on (`records` 99; `controls`); P-C3 on every PM run from its `.pm.json` (`pc3` 111).
- smoke P-C3 (S_twin noise-off lengths = as built, held/cut beside the run's own counts; S_pm; S32_pm) and P-C4 (S32_pm complete, 32 back everywhere, meta, fillers, checkpoints [1,2], 33 presentations per trial, readings 16x768, rows 16x6, bound holds, column <= 2; audit on E_new, S_pm, KS_exact, KS_pm; KS_pm one respond each + race_k32; S_pm column <= 2): `smoke` 146.
- VALID 352, H-BOUND 357, P-LEARN 367 (tolerances 0.08/0.03/0.03 against the bridge's six read from `d1235/runs`), P-HOLD 381, P-GATE 386 (20 of 20 regex), P-K32 394 (judge_pg.py + max(0.90, exact - 0.05) from `d1235/runs_k32`), PHYSICS 409 (judge_c6s on 6 + 4 runs, Gate audit on `PM64_R64_W64_life_*.json`), SUMMARY, described block 429-478 (curves beside exact, paired differences, hours and ratio, slots, memories, certified share, pacemaker report per run with each label's mean/CV beside as-built length and 11.236's formula, physics-gate table).
- Guard/exit codes as the bridge's: missing file -> prints which, status 1; otherwise 0. `--dry`: the two pacemaker-reading controls are reported, not stopped; no `judge_lines.json`.

## 3. Doubts about 11.256 (what I believe is wrong, ambiguous or not implementable as written)

**A. The certificate cannot run on an organism with a pacemaker as written. This is the main one.** 11.256 requires S32_pm and
every PM 32-back run to complete "with the certificate", and says `read_cert.py` "times its traced recall at the as-built length".
But `read_cert.certify` replaces `_clamped_window` for the target recall; that recall therefore never asks the pacemaker for its
"recall" window, and the evaluation's next window, `_idle_learn`'s `_clocked("learn")` (organism.py 2034, 3766), finds the pointer
at "recall" and `Pacemaker.window` raises "a window was skipped". I checked this with the pacemaker alone on a statically built
organism (no substrate window): `tests/build_static.py` prints `skip_raises: the pacemaker's cycle expects the recall window next,
but the organism asked for learn: a window was skipped`. `run_probe.py` catches that exception and prints "cert not measured", so
the run would finish with no `.cert.json`, S32_pm would fail P-C4, and every PM32 run would fail the driver's completeness check
after ~13 hours. I did not edit `read_cert.py` (frozen, 11.252). Closest implementable thing, clearly marked: my `run_probe.py`
wrapper (loads `d1247_rung128/run_probe.py` for S32_pm, so it is still "through the rung's smoke probe", or the law's probe for the
32-back runs) wraps `read_cert.certify` in memory so that, during that call only, `Pacemaker.window` first consumes the windows the
traced recall skipped (length discarded) and then answers. The recall itself still runs at the as-built length, as 11.256 says; the
wrapper is restored after the call; organisms without a pacemaker never reach it. The run's own training and evaluation are
untouched. Consequences to know: the certificate's `replay_identical` may well be false on PM runs (the run's own evaluation timed
its recalls by the pacemaker, the replay at 800), so I do not require it (printed as information) and H-BOUND uses only
`bound.holds` as the bridge's did. If you would rather have a separate certificate tool run after the fact, the wrapper must be
dropped and the driver's `complete` must stop requiring `.cert.json`; say so and I will change it. Untested without dynamics:
the wrapper's import path was run (both modes, `tests/wrapper_static.txt`), certify itself was not.

**B. P-C3's identity and a cycle opened but not yet timed.** "Gap windows timed = cycles completed + cycles cut + 1 if a cycle is
open" holds when every cycle, open or cut, has timed its gap. A cycle that is open or cut at position 0 (begin() called, no window
asked yet) has timed none, so the identity would be off by one through no fault of the pacemaker. I implemented it exactly as
written (open = pointer < 6). With exact cycle and the idle windows I expect no such case in training (every item asks its gap,
and `_idle_learn`/`_idle_tune` complete every cycle, so I expect cut = 0 everywhere), but a failure on this ground alone should be
read with `position` and `begins` in the `.pm.json` before it is taken as a fault. The counts are of the **training** only: the
pickle is made before the run's own evaluation (checkpoint evaluations run on copies).

**C. "Held" is not comparable to the run's own counts.** On S_twin the preregistration wants held and cut "beside the run's own
counts of extra windows". The organism keeps no counter of windows. I print held, cut, floored beside `filing.stats` events that
bear on extra races/tunes (`novelty_races`, `sibling_*`, `eg_refile_none`, `cycle_idle_*`, `tune_runs`, `searches`, `no_accept`...)
and `_trials`, the trace's presentation count and `begins`. No equality is asserted between them: none is defined.

**D. "The share of learning windows whose stretch before the recorded end was under 495 steps, if the report allows it."** It
does not: the report keeps n, mean and CV per window label, not the lengths, and there is no label for the stretch before
recording. The judge prints the derived mean (learn minus its recorded end) and says the share is not available.

**E. Smaller points.**
- 11.256 says S_pm "differs from E_new in the organism's couplings"; `same_run.py` reports all its items. I read it as bridge's B-C1b: last line `K-C1 FAILS` and `organism C: DIFFERENT` (C is the couplings digest).
- P-C4 names KS_pm for the one-response/race_k32 clause; I gate on KS_pm only and print KS_exact as information.
- P-C3 is applied in `smoke` to S_twin, S_pm and S32_pm as listed; KS_pm's report is written but only judged in `lines` for the six PM32 and four PM_K32 runs ("every PM run"). Gate lives hold no organism file, so P-C3 does not apply to them.
- The twin Gate configuration is checked statically (P-C0) but never run: 11.256 lists no twin Gate.
- The fallback (PM128) has no mode in the driver: 11.256 says "run once more", which needs its own driver/entry; the judge prints a FALLBACK note when P-LEARN or P-HOLD fails alone.
- 11.256's "which expectation: hours 1.02 to 1.10" is described, not a line.
- 11.244's "done" line is tested only at a real start (`grep -q`), not in `check`.

## 4. What `same_run.py` compares, and the twin

`same_run.py` (frozen): (1) the trained organisms by `replay.digest`: couplings `C`, substrate state, in-use flags, per-register
presentation counts, filing event counts (`filing.stats`), substrate `elapsed`, bank state, key trace; (2) every array of
`NAME.json.trace.npz`; (3) `NAME.json.law.json` (every checkpoint) with `seconds`/`elapsed_run` removed. It never reads the
pacemaker object, and the run's JSON (where the two pacemaker keys differ by construction) is not compared. So the pacemaker's
presence alone cannot make it differ, and **`twin_run.py` is not needed for correctness**. I wrote it anyway as a thin wrapper
(it imports `same_run` by path and calls `main()` unchanged) because 11.256 says "the judge names what it left out" and the
driver wants a `P-C2` last line. It names as left out: the pacemaker object (units, phase, pointer, counts, realized lengths,
noise stream), the run's JSON, and every organism attribute `replay.digest` does not hash. As 11.236 says, the twin cannot see a
wrongly held window (held and clocked windows have the same length with the noise off); P-C3's counts are the only test of that.

## 5. Choices where the preregistration was silent

1. Names: the Gate arm is `PM64` (files `gate_p/PM64_R64_W64_life_{s}.json`, `gate_p_score.txt`, `gate_p.log`); PM runs `PM32_{s}_t{t}`, `PM_K32_{s}`; short runs `A_old A_new E_old E_new S_twin S_pm S32_pm KS_exact KS_pm`; verdict files `smoke/pc0 pc1a pc1e pc1c pc2 pc2b pc4 .txt`.
2. `.pm.json` is written for PM runs only (S_twin, S_pm, S32_pm, KS_pm, PM32_*, PM_K32_*), not for non-pacemaker runs.
3. Extra static checks beyond "probe and certificate code": `d1215_k32/run_probe.py`, `race_k32.py`, `judge_pg.py`, `judge_c6s.py`, `same_run.py`, `replay.py` must equal the bridge snapshot's (`run-48957fc51`) byte for byte (the ladder snapshot lacks them). They are the same bytes in the ladder, bridge and `run-e26a50dc3` snapshots today.
4. E_old runs from `run-48957fc51`, A_old from `run-4d4a32cce`, as the brief says; the new snapshot runs the rest.
5. Start guards copied from the rung driver: `snapshot.txt`, no process still writing into `d1256`, driver must be the snapshot's own script (refused at a real start, only noted in `check`).
6. The short runs S_twin, S_pm use the law's probe (like E_new) so the twin comparison is like for like; S32_pm and the 32-back runs use my wrapper.
7. P-C4's configuration clause: each short run's recorded `extra` must equal the expected configuration exactly (ladder +cycle +pacemaker +noise key as applicable); KS runs by keys only (the K-world probe's JSON may carry others).
8. The reference side is read from `d1235` by default (`REF_DIR` argument), not copied.
9. The `formula` CV in `pm_report.py` is `sqrt(2 (TEMP/N) / (omega^2 tau DT))` from the organism's own constants; it reproduces 11.236's formula column (gap 0.2202, race 0.0778, recorded end 0.1557, cycle 0.0372, stretch before recording 0.0899).
10. `PYTHONDONTWRITEBYTECODE=1` is exported by the driver (no effect on results; keeps `check` from writing into a snapshot).

## 6. Tests (all in `tests/`, outputs and scripts; stand-ins in the scratch folder)

- `bash -n run_1256.sh`: ok (`tests/bash_n.txt`).
- `check` against `/Users/parzival/workspace/foundation-runs/run-e26a50dc3` (`tests/check_mode_run-e26a50dc3.txt`): **passes its static parts** (P-C1c, P-C0), prints AS BUILT, EXACT, PM64, TWIN and Gate configurations and "workers now 8"; it notes that the script is not inside the snapshot (a real start refuses that) and does not test 11.244's line. Nothing written: no `d1256` folder, no new file in the snapshot. Also: a missing snapshot and a snapshot lacking `d1247_rung128` (run-48957fc51) both stop with "a snapshot is missing: stops".
- `judge_1256.py lines --dry` on stand-ins made of the bridge's finished files under the pacemaker test's names (symlinks; `.pm.json` made by running `pm_report.py` on the bridge's pickles; verdict files written by hand): the reference reproduces (0.869, 0.987, 0.993; 1.000, 0.996, 0.998, 0.999), every line computes (`tests/judge_lines_dry_standin.txt`); "records pacemaker 64" fails on all 14 (as it must), P-C3 on every run fails ("no pacemaker"). A second stand-in with a statically built pacemaker's report in place of the `.pm.json` (`..._standin2.txt`) shows P-C3 holds and the described block's per-label table prints.
- `judge_1256.py smoke` on mixed stand-ins (`tests/judge_smoke_standin.txt`): every code path runs; it fails exactly where the stand-ins are wrong (pacemaker keys, per-combination 256 vs 2) and ends with `P-C4 FAILS`.
- `pm_report.py` on organisms built statically as `check_wiring.py` does (twin, noisy, exact; three full cycles and an open one through the pacemaker alone, no substrate window): reports hold, open cycle detected, P-C3 identity holds, as-built equality true for the twin, formula CV matches 11.236 (`tests/pm_report_static.txt`, `tests/noisy.pm.json`). On the bridge's 10 pickles it writes `has_pacemaker: false`.
- `twin_run.py` on the bridge's smokes: S_old vs S_new -> HOLDS, S_new vs S_exact -> FAILS, as expected (`tests/twin_run_on_bridge_smokes.txt`).
- the wrapper: imported in both modes (`tests/wrapper_static.txt`): EVAL_PER_COMBO 24, or 1 in smoke; the patched window consumes a skipped recall and is restored afterwards.

**Could not be tested without dynamics:** a real start of the driver (the probes, stop-line flow, worker counting, `wait`); that `read_cert.certify` really completes on a trained PM organism with the wrapper (the logic is reasoned and the patch tested on the pacemaker alone); `pm_report.py` on a pickle written by a real run (format of `.final.pkl` is the bridge's, which it reads); the smoke judge on real S32_pm files (its checks are copied from `judge_128.py smoke` at 32 back and exercised on a 32-back bridge run); that `run_experiments.py` passes the `pacemaker` key through the Gate's config (it passes config as Organism arguments by `gate.make_organism`, and `restart` pickles the organism, which W-F covers); the P-C3 identity under real traffic (doubt B).

## 7. Changes after the lead's decision on the certificate

The certificate is out of the pacemaker test. Sections 1, 3 (doubt A), 5 (item 6) and 6 above describe the earlier build; where they conflict, this section wins.
- `run_probe.py` (the wrapper) and its test are deleted. S32_pm goes through `d1247_rung128/run_probe.py` (checkpoint 1, trained organism, no certificate); the six PM32 runs go through the law's probe (trained organism, no certificate). The driver does `unset PROBE_CERT` and never sets it for any run.
- Driver: the completeness check no longer asks for `.cert.json` (it asks for json, law, trace, trained organism, `.pm.json`); the reference-side check no longer asks for the bridge's certificates; the `pm_report` step stays.
- Judge: P-C4 reads "S32_pm completed with its checkpoint and its trained organism, and recorded 32 back" (depth in JSON and law file, meta, fillers, checkpoints [1,2], presentations, readings/rows, column <= 2). H-BOUND is "column <= 2 at every checkpoint (24, 48, 96, 160, 256), and the bound acted", no certificate clause. `needed()` no longer lists any `.cert.json`. The described block drops the certified share and says in one line that no certificate is measured on pacemaker organisms in this test.
- P-C3: "open" is now pointer position 1 to 5 (`pm_report.py`). `position`, `begins` and a new `untimed_open` (position 0) are recorded; a cycle opened or cut before its gap is timed cannot be told from "no cycle" by the report alone. Noise-off equality of window lengths is unchanged. Held/cut/floored beside the filing counts, the under-495 "not available", the FALLBACK note, the extra byte-for-byte checks and `twin_run.py` are as before.
- Tests re-run (`tests/`): `bash -n` ok; `check` against `run-e26a50dc3` passes (P-C1c, P-C0), nothing written, no `d1256` folder; `lines --dry` on three stand-ins computes every line: `standin` (bridge files, no pacemaker reports), `standin2` (a pacemaker report in place of each `.pm.json`), `standin3` (as standin2 with every PM run's `.cert.json` deleted): H-BOUND, VALID, P-LEARN and the rest compute and agree in all three; "records pacemaker 64" fails on all, as it must. The smoke judge on mixed stand-ins (S32_pm without `.cert.json`) runs through and ends `P-C4 FAILS` only for the stand-ins' wrong configuration and sizes.
- Still worrying: that the real S32_pm and PM32 files have the layout the judge reads (untested without dynamics); the P-C3 identity if a cycle is opened and cut before its gap (rare, read `position`/`untimed_open`); the Gate passing the `pacemaker` key through `run_experiments.py`.

## 8. Changes after the review (REVIEW.md: MUST-1, S1 to S8, N1 to N11)

Where this section conflicts with the earlier ones, this one wins.
- **MUST-1, P-C3.** `pm_report.py` COUNTERS now includes `resets`. `judge_1256.py` `identities()` implements the reviewer's (a) to (e) exactly: (a) begins = cycles + cut + open = trials = the trace's training presentations; (b) cut = 0; (c) held.gap = held.race and held.recall = held.learn = 0; (d) searches - trials <= held.race <= searches - trials + novelty_races + resets; (e) held.tune = tune_runs + cycle_idle_tunes - trials. They are required by `pc3` (with the gap identity, the units and the noise, and, on S_twin, the noise-off lengths) in `smoke` on S_twin, S_pm, S32_pm and KS_pm (the driver does not start the batch if P-C3 fails), and in `lines` on all six PM32 and four PM_K32 runs as in-judge controls; both sides of each identity are printed run by run. On the bridge's KS_exact counters the identities read: held.race in [10, 23], held.tune 8, as the reviewer predicted.
- **S1.** `gate_smoke()` runs the Gate on seed 101 (`--per-cue 4 --eval-reps 2 --workers 2`, life and controls) into `smoke/gate_smoke`, counted as 2 workers, then `--score` (output saved, no rung read); the driver requires `smoke/gate_smoke.rc` = "run 0 score 0", the judge's P-C4 requires the life and controls files and that status. `gate()` skips only when the eight life and controls files exist (and the score has its four arm-headed blocks), scores only if just the score is missing, records its exit status in `gate_p.rc`, and `slot()` and the final check stop the driver with their own line if it is non-zero.
- **S2.** `repair_pm` writes a missing `.pm.json` for any finished run (short, PM32, K = 32) instead of stopping. **N4:** short-run restart checks use four files (law probes) or the K-world files. **N2:** dead CERT/EVAL_ONE parameters and the stale comment removed. **N9:** a finished life is matched by an anchored name (a `.json.tmp` does not count). **N8:** the score must hold a `== ARM seed` block per seed; `needed()` lists the controls files and the bridge's four Gate life files.
- **S3.** At every start, check mode included: `organism/pacemaker.py` and `organism.py` must equal run-e26a50dc3's; `gate.py`, `run_experiments.py`, `worlds.py`, `d385_fcx_claims/decision_d385.json`, `d381_xpsr_claims/run_d381.sh` must equal run-48957fc51's.
- **S4.** `arm_checks()`: each PM32 `extra` = the BE32 run's plus the pacemaker key, noise tag t in the JSON and the law file; each PM_K32 `extra` = BE_K32's plus the key; each Gate life config = the bridge's life config plus the key. Anything else fails the in-judge control and no line is read. **S5:** every PM32 and BE32 law file must hold exactly 24, 48, 96, 160, 256, else "not complete", exit 1, before any line.
- **S6.** `other_driver()` reads `driver.pid` in d1244, d1247, d1255 (override for tests: `D1256_PIDDIRS`): a live PID whose command line contains a `run_*.sh` name refuses a real start (a note in check mode). The "11.244 done" and mine = 0 guards stay. The driver writes its own `d1256/driver.pid` at a real start.
- **S8.** `UNITS` (64 default, 128 allowed, nothing else) from the environment in the driver and `--units` in the judge: the pacemaker key in the configurations, P-C0's asserts, `records`/`pc3`/`arm_checks`, the arm name (PM64/PM128) and the output folder (`d1256` / `d1256_128`). The reference side is unchanged. **FALLBACK note** (item 9): prints when P-LEARN or P-HOLD fails while every control, VALID, H-BOUND and PHYSICS hold, whatever P-GATE and P-K32 did.
- **Item 10.** The holding sentence is the lead's, printed with N. The described block prints, per run, held windows over windows asked by window name, and (N1) per checkpoint the PM mean minus the exact mean, its standard error from the two six-run spreads (sample sd / sqrt 6 each) and the ratio.
- **Tests** (`tests/`): `bash -n`; check mode with UNITS=64 and 128 (three configurations carry the right key, "output folder" differs, nothing written, no d1256 or d1256_128); unknown UNITS stops. `identities_test.txt`: a consistent report holds; each of the gap identity, (a) three ways, (b), (c) three ways, (d) low and high, (e) two ways, units and noise, broken one at a time, fails P-C3. `nondry/`: non-dry judge on stand-ins: the base holds (with `--units 128` too; 128-unit data judged as 64 fails); the reviewer's four wrong-HOLDS cases each stop: missing checkpoint 24 -> "not complete", exit 1; write_keys "none" in a run, nudge 2.0 in a Gate life, a wrong noise path -> "A control fails: the lines are not read"; identity breaks in a PM32 run and in a PM_K32 run likewise. `judge_lines_dry_nopm.txt`: `--dry` on stand-ins with no pacemaker computes every line, and the pacemaker controls fail as they must. `judge_smoke_standin.txt`: P-C3 holds on consistent reports for the four runs, the Gate smoke check prints ok; P-C4 fails only for the stand-ins' wrong configurations and sizes; `gate_smoke_missing.txt`: a missing `gate_smoke.rc` fails it. A live fake driver PID with a `run_*.sh` command line is detected, a dead PID or a live process without such a name is not.
- **Not tested / left for a decision.** A real start; the driver's new stops (Gate non-zero, pins differing from the reviewed bytes, `repair_pm`) were not exercised: they need dynamics or a modified snapshot; the pins pass on run-e26a50dc3 by construction. Whether `--score` accepts `--per-cue/--eval-reps` (I pass them as the run did; if score ignores or rejects them the Gate smoke stops the driver, which is the safe direction). Identity (d)'s upper end is an expectation: it can fall short if the substrate was full at a novelty race, and would then fail P-C3; I implemented it as the reviewer states it. The `ni/` stand-in reports are hand-built from the bridge's KS_exact counters, not produced by a real pacemaker run.
