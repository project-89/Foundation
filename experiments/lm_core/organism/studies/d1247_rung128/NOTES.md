# rung128: notes for the lead

Written 2026-11-12, about 01:15 MST, by one worker. Nothing here was run on an organism. The driver has not been
started. No repository was touched. Everything is in `/Users/parzival/workspace/foundation-runs/research_2026-11-12/rung128/`.

## What is here

| file | what it is | goes to |
|---|---|---|
| `PREREG_DRAFT.md` | the entry for the lab record, in 11.244's style; every borrowed number carries its source | DESIGN, as 11.247 (or whatever number is free) |
| `run_128.sh` | the driver | `studies/d1247_rung128/run_128.sh` |
| `judge_128.py` | the judge, modes `smoke` and `lines` (and `--dry` for stand-ins) | `studies/d1247_rung128/judge_128.py` |
| `run_probe.py` | the smoke's probe: the law's run_probe.py, unchanged, with one evaluation trial per combination | `studies/d1247_rung128/run_probe.py` |
| `fcxp0ks_r128.json` | `d1215/fcxp0ks_r128.json`, byte for byte (checked with cmp; the bridge's copy is identical too) | `studies/d1247_rung128/fcxp0ks_r128.json` |
| `scratch/` | my reproductions, estimates and tests, with their outputs | stays here |

## Choices for the lead (each is set to a default; change before the freeze)

1. **Entry number and folder.** The files assume 11.247, `studies/d1247_rung128` and the run folder
   `foundation-runs/d1247`.
   - The driver names these in `D=`, `HERE=`, the "11.247" lines and the judge's title.
   - The smoke wrapper is called by path as `../d1247_rung128/run_probe.py`.
   - If the number changes, change those strings.
2. **The smoke** (control R-C2). Default: a wrapper that runs the law's `run_probe.py` unchanged, with one evaluation
   trial per combination.
   - At 128 back one full evaluation costs about 3.3 h, so a smoke with a checkpoint at full size would take about
     8 h. The wrapper's smoke takes about 35 minutes, so it can gate the batch.
   - It is new code: 20 lines, tested only against a fake law module (see Tests). It patches one module constant
     from outside and changes nothing else.
   - It is named `run_probe.py` so both drivers' `mine()` counts it, as `d1215_k32/run_probe.py` is. That is
     confusing next to `d1213_law/run_probe.py`.
   - Alternatives:
     - (a) a full-size smoke beside the six, not gating them: about 4.4 h without a checkpoint, about 8 h with one;
     - (b) no 128-back smoke at all: R-C1 at 4 back plus the six themselves.
3. **Launch order against 11.244's driver.** 11.245 says the rung starts first, on six workers. Default: start
   `run_128.sh` first and start `run_1244.sh` on the line "the six are launched" (or the file `d1247/six_launched`),
   about 40 minutes later.
   - Cost of the default: about five idle slots for about 40 minutes, about 3 worker-hours.
   - If both start together, 11.244's eight short runs take the free slots during the rung's smoke. The six then
     start late and in pieces, up to about 2 hours later.
   - The rung's driver can also be started while the bridge is still finishing. It simply waits for free slots
     (below 8).
4. **The lever pair's slot rule.** Default `LATE_CAP=7`: each lever run waits until fewer than 7 workers run, as
   11.245 rules.
   - With 11.244's queue active, that probably means the lever pair starts only near the end of 11.244's batch,
     about 1.5 to 2 days in, and ends about 22 hours later.
   - With 11.244 not running, the second lever run waits for one of the six to end, because the eighth slot stays
     free.
   - `LATE_CAP=8` in the environment removes the yield. Only 7 and 8 are accepted.
   - The "11.247 done" line waits for the lever pair, and the judge reads once after it. To read the six earlier,
     the lever pair would need its own done line and judge mode. The six's lines do not use the lever, but the
     convention is one read after "done".
5. **Seeds and paths.** The default is the task's: seeds 105 and 106 × paths 0, 1, 2, which is C64d's design. All three
   reports' development-seed predictions are for exactly this cell.
   - The ruling of 2026-11-10 made "one path per seed and as many seeds as the budget gives" the default for every
     later ladder [D 25334-25339]. This rung departs from it. The reason to give in the entry: the predictions exist
     for this cell, and each run pairs with a C64d run of the same seed and tag.
   - The fresh-seed alternative: eight runs on 1301-1308 (one path), each paired with its C64f run, about 179
     worker-hours. Its predictions are already written: F1 0.762 [0.666, 0.850] [LDF 276]; the band model 0.77
     [0.65, 0.88] [LMF 351-352]. Both are wide.
   - Seeds 1301-1308 are also 11.244's seeds at 32 back. So the fresh alternative would give those seeds three depths
     (32, 64, 128), at the cost of reading them again.
6. **A STEP line (not in the draft; offered).** C64d's own mean at 120, 0.9158, sits inside F1's interval
   [0.749, 0.916] at its top. So a 128-back cell that costs nothing over 64 back would earn the LAW tier about half
   the time.
   - The paired step Δc = c(128) − c(64), the cell's free shift minus C64d's 6.022, has a standard error of about 0.115
     log2 units on six pairs [LDF a2 §2].
   - A STEP line "Δc ≥ +0.08" added to the LAW tier would pass about 24% of the time if 64 → 128 truly cost nothing.
     It would pass about 91% of the time if F1's +0.236 is right. This is my normal-approximation estimate (DERIVED),
     not simulated.
   - The judge already prints Δc; making it a line is one condition in `lines()`.
7. **F1's interval.** The draft uses the report's [0.749, 0.916] [LDF 275]. My numpy reproduction of the same procedure
   gives [0.749, 0.922]: the same point, 400 resamples, a different random sequence.
   - Freezing either is fine. Recomputing with 2,000 resamples before the freeze would steady the upper end.
   - law_test_design recommended 95% lines for its own program [LTD 293]. This draft keeps the reports' 90% intervals.
8. **H-READ.** The certificate's shares are described (against C64d's 0.902 certified, 1.000 no filler lit), not lined.
   11.215 lined its trend for C64d, and that trend failed [D 26738-26742]. A line here would need its threshold
   written now.
9. **The wear forecast.** It is described, not lined. A K6b-style line would be cheap and genuinely out of sample:
   forecast over measured within 0.5-2.0 on at least 4 of 6 runs over 96-120. But the forecast here extrapolates
   beyond the wear law's calibrated 14,000 hearings [LDF 330-332].
10. **The snapshot.** Use one snapshot for the rung and 11.244 if 11.244 has not launched yet: a commit holding both
    study folders.
    - 11.244's L-C1D (64 back, bit for bit against C64f's snapshot) and L-C1L (the lever is 11.233's) then cover the
      rung's code too.
    - Otherwise the rung's only bit-identity check is R-C1 at 4 back. Code paths reached only at depth or late in
      training are then covered by R-C1c (byte identity of run_probe.py and read_cert.py) and by nothing else. An
      S64 pair like 11.244's L-C1D would add about 2 h on two workers.
11. **`valid()` in the judge is copied** verbatim from `judge_1214.py:67-71`, not imported as the bridge's judge does.
    judge_1214 imports scipy at module level, and my test runs were numpy-only. scipy is in fact installed in this
    python (1.17.0), so importing `judge_1214.valid` would also work.
12. **The arm.** It is FCXP0KS on its own cycle, as built, which is the law program's arm rule [LTD 185-189]. The
    bridge (11.235) is unread. If the published organism moves to cycle "exact", this rung does not carry over.

## Tests done (none ran an organism)

| test | result | where |
|---|---|---|
| `bash -n run_128.sh` | parses | — |
| `py_compile` on `judge_128.py`, `run_probe.py` and the scratch scripts (bytecode to a scratch file, then removed) | compile | — |
| the driver's `check` mode on a stand-in snapshot made of links to the worktree's study folders and these files | R-C1c HOLDS, R-C0 HOLDS, configurations printed, exit 0; `foundation-runs/d1247` not created | `scratch/test_wrapper_and_driver.out` |
| the same with `registers` changed to 64 in the configuration | "R-C0 FAILS ... stops", exit 1 | same |
| the same with one comment line added to `run_probe.py` | "R-C1c FAILS ... stops", exit 1 | same |
| the smoke wrapper against a fake law module (same import route) | the patched constant is seen by `main()` and through `sys.modules["run_probe"].hw`, which is read_cert's route; the module is named `run_probe`; the wrapper's own folder is off `sys.path` | same |
| `judge_128.py lines --dry` on the six C64d runs as stand-ins | 9 of 9 expectations (part 1, test_judge_1.out); details below | `scratch/test_judge_1.out` |
| `lines` without `--dry` on those stand-ins | R-C3 fails (they record 64 back), "the lines are not read", exit 0 | `scratch/test_judge_1.out` |
| `lines` on C64d copies re-recorded as 128 back | 16 of 16; details below | `scratch/test_judge_3.out` |
| `smoke` on a synthetic S128 and 19 alterations | 23 of 23; details below | `scratch/test_judge_4.out` |

Details of the `--dry` run on the C64d stand-ins:
- It reproduces C64d's M120 0.916.
- It reproduces C64d's free shift 6.022 [LDF 141].
- Its band shares match `bands.out` digit for digit (band 4 0.0426, band 5 0.0239, s² 0.0674 at 96).
- The paired differences are exactly zero, since each stand-in pairs with itself.
- SHAPE128's χ² is 0.60.

Details of the re-recorded run:
- Every control holds without `--dry`, and `judge_lines.json` is written.
- Each region of the outcome table was produced by moving whole curves along the ladder's shape: M120 0.45, 0.60,
  0.76, 0.79, 0.86, 0.93, 0.95. Each gives exactly the lines and the tier the draft's table states.
- These alterations each fail as they should:
  - slots 121 → V128 fails and the tier is none;
  - an answer column of 2.1 → H-BOUND128 fails;
  - bands 4 and 5 swapped → BAND-SIG holds;
  - a lever run without write_keys → R-C3 fails and nothing is read;
  - R-C2's file saying FAILS → nothing is read.
- A missing file → exit 1. A malformed law file → exit 1 before any verdict.

Details of the smoke tests:
- The synthetic S128 holds, and no accuracy is printed.
- 19 alterations each give "R-C2 FAILS" with exit 0. They include depth 64 in each of four records, a trial with 128
  presentations, a repeated position, write_keys recorded, the replay not identical, the bound broken, an answer column
  of 2.5, 767 reading columns, a missing reading, a full-size evaluation, noise tag 1, 63 fillers, an uncorrected in-use
  mismatch (caught by judge_c6s) and the "rescale" bound form.
- A missing certificate → exit 1. An unreadable JSON → exit 1.

Other checks:
- No file was written in the worktree, `d1215` or the ladder snapshot during any test (find -newer against a marker).
- Every subprocess ran with PYTHONDONTWRITEBYTECODE. The numba cache went to scratch and stayed empty.
- The stand-in folders, which held files named C128d_* and links into the worktree, were deleted after the runs, so
  that no later search for 128-back outputs finds them. `test_judge.py` and `test_wrapper_and_driver.sh` rebuild them.

**Not tested, because it needs an organism:** the short pair's bit identity, the smoke itself, any 128-back dynamics,
the certificate at 128 back, and the lever at 128 back.

## Estimated run time and memory at 128 back

From the six C64d runs' own records under the 8-worker load (`scratch/timing.out`), scaled by 129/65 presentations a
trial. The per-presentation cost is about constant over 16-64 back [LTD 141-146].

| item | at 64 back (measured, C64d) | at 128 back (estimated) |
|---|---|---|
| training to 120 per combination | 20,786 s (sd 147); 0.167 s a presentation | 41,250 s = 11.5 h |
| one evaluation (normal, shuffled, frozen) | 5,999 s (5,633-6,643) | 11,900 s = 3.3 h; three per run |
| certificate | 1,936 s | 3,840 s = 1.1 h |
| one run with checkpoints 48, 96 and the certificate | 11.31 h (11.22-11.41) | **22.4 h (22.3-22.7)** |
| the smoke (2 per combination, checkpoint 1, 1 evaluation trial per combination) | | about 35 min |
| each short run (4 back, 6 per combination) | | about 9 min |
| the whole rung | | about 181 worker-hours; the six end about 23 h after launch |

- law_test_design's linear model gives 20.4 h before the certificate [LTD 146-148]. The record's own estimate was about
  22 h to 160 per combination [D 25328-25329].
- A cross-check: FCXP0K at 64 registers ran 128 back to 96 per combination in 7.6-7.7 h with no checkpoints
  [D 18036-18053]. Training at 128 registers costs about 1.9 times that at 64 registers [D 20307].
- Battery pauses add their own length: 37 minutes fell inside C64f [d1215/power_guard_c.log]. The load average was 35
  at 00:45 with 6 counted workers. A hotter machine is slower.
- **Memory** (`scratch/mem.out`, measured by loading one saved 64-back organism with the ladder snapshot's code; no
  dynamics run):
  - one trained organism unpickled: peak 98 MB, after 80 MB for python, numpy and the organism code;
  - its checkpoint deep copy: 115 MB;
  - the 128-back training trace `pres` (247,680 Python 5-tuples): 144 MB;
  - the evaluation's 384 × 129 presentations: 190 MB;
  - in all a peak of about 0.2 GB.
  - Numba's compiled code is not in that figure: no organism function was called, so nothing was compiled. A
    process is likely under 0.5 GB. Eight are under 4 GB of the machine's 64 GB. The organism's arrays do not grow with depth: 17 MB, with
    the largest 3.1 MB.
- **Disk:** about 25 MB a run (trained organism 18 MB, trace about 2 MB at 128 back), about 0.25 GB for the rung. The
  disk was 97% full at 00:45 with 28 GiB free.

## Risks

1. **Depth-only code paths.** R-C1 compares the snapshots bit for bit at 4 back only. Anything the organism does only
   deep or late (wear past 14,000 hearings, many accept-nothing searches) is covered only by code identity where it
   holds. See choice 10.
2. **Wear as a confound.** As built, the filler keys are forecast to fail their bar on 23-27% of searches over 96-120
   at 128 back [LMF w128]. At 64 back the measured share was 0.026-0.063 [D 26756]. If accuracy suffers from it, the
   law's lines read a wear effect as depth. The lever pair can show only a gross difference.
3. **The certificate at 128 back.** If read_cert fails on a main run, "cert not measured" is printed, the run lacks its
   `.cert.json`, and the driver stops after about 22 hours with "did not finish". The smoke exercises the certificate
   at 128 back first, with 16 evaluation trials.
4. **Slots.** C64d used 65-72 of 128 at 120 [D 26697]. The vocabulary is already full at 64 back, so 128 back should
   add few homes. The validity line is 120. The risk is low but not measured.
5. **No resume inside a run.** A crash or a reboot loses the runs in flight. Finished runs are kept. A JSON without its
   other outputs makes the driver stop with instructions to delete it by hand.
6. **The judge reads once.** It is run by hand after "11.247 done" and before anything is read. Under choice 4's
   default that may be two to three days after launch.
7. **Interpretation risk.** It is spelled out in the draft's "cannot conclude" list. The largest items are the overlap
   of F1, the log form, saturation and the band model at this rung; F1's interval containing C64d's own mean (choice
   6); and two development seeds.
8. **My own numbers.** The old fit's interval at 128 back ([0.493, 0.802]) is new. It is computed with judge_1214's
   method, which reproduces 11.215's committed 64-back interval exactly. No report or DESIGN entry has it. The
   timing and memory figures are mine. Nobody has reviewed the driver, the judge or the wrapper.
