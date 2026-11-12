# The 128-back rung: preregistration draft, driver and judge (worker report, 2026-11-12)

The task was a build, not research: prepare the 128-back rung of the stage-2 depth law, which Michael approved
tonight ("128 back now", DESIGN 11.245, line 28280).

No organism was run, the driver was not started, and no repository was touched. Nothing under
`foundation-runs/d1235` or `foundation-runs/d1244` was opened or listed. Everything written is in
`/Users/parzival/workspace/foundation-runs/research_2026-11-12/rung128/`, with scripts and outputs in its `scratch/`.

Evidence labels:
- PROVED: none is claimed here.
- MEASURED: a number in a saved file, traced.
- REPRODUCED: by my own script.
- DERIVED: my arithmetic or argument.
- ASSERTED: stated in a source without data.
- WRONG and NOT FOUND.

Paths are relative to `foundation-runs` unless absolute. "DESIGN n" means line n of
`/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/nursery_gate_v0/v15/DESIGN.md`.

## Deliverables

| file | content |
|---|---|
| `rung128/PREREG_DRAFT.md` | the lab-record entry in 11.244's style. It covers: what runs; the controls R-C0, R-C1c, R-C1, R-C2, R-C3; the three predictions with intervals and an outcome table; the band signature with its exact quantity and file; the lines; a LAW tier and a BOUND tier; what is described; what cannot be concluded; cost. Every borrowed number carries its source |
| `rung128/run_128.sh` | the driver, in the bridge's conventions (environment, `mine()` identical to 11.244's, `slot()`, `probe()`, "stops" lines, no accuracy printed, a final "done" line). It also has the "later launches wait for one more free slot" rule of 11.245, a `check` mode and the restart guards of 11.244's driver |
| `rung128/judge_128.py` | modes `smoke` and `lines` (plus `--dry` for stand-ins). Exit status is non-zero only for a missing or unreadable file |
| `rung128/run_probe.py` | the smoke's probe: the law's `run_probe.py`, unchanged, with one evaluation trial per combination |
| `rung128/fcxp0ks_r128.json` | `d1215/fcxp0ks_r128.json` byte for byte |
| `rung128/NOTES.md` | twelve choices for the lead, the tests, run time and memory, risks |

## Findings

**1. The three competing predictions reproduce, and the old fit's interval at 128 back is new.** REPRODUCED / DERIVED.
Source: `scratch/predictions.py`, run as `predictions.out`, numpy only.
- **The old fit.** From the 18 soft-ladder runs I recover A 1.0000, k 3.2519, c 5.5357 and β 0.4394, χ²/dof 0.55. With
  2,000 bootstrap resamples I recover β [0.296, 0.594], P*(128; 0.80) of 158 [123, 203], and run sd 0.0619. These
  match DESIGN 23306-23308 and 23341 (REPRODUCED).
- **The interval method checks out.** judge_1214's P_c interval formula reproduces 11.215's committed 64-back interval
  [0.730, 0.899] exactly. The same method then gives the old fit at (128 back, P120): **0.647 [0.493, 0.802]**, and at
  P96 0.515 [0.371, 0.659]. These intervals are DERIVED: no report or DESIGN entry states them.
- **The task's 0.646** came from the rounded c of 5.54. The exact fit gives 0.6474.
- **F1, the power law refitted on 16-64 back.** b 0.2358 and c(128) 6.328 give 0.840 at P120, as law_data_first.md:275
  states (REPRODUCED). My resampling of its interval gives [0.749, 0.922] against the reported [0.749, 0.916]. That is
  bootstrap noise in the upper tail. The draft freezes the reported numbers.
- **The band model.** The C64d shift 6.032 and the central, costly and cheap variants (0.861, 0.814, 0.902) reproduce
  `predict128.out` exactly (REPRODUCED). Its interval [0.77, 0.94] is not a sampling interval. It is the range of the
  model's variants widened by ±0.04 for a six-run mean (law_mechanism_first.md:326-330).

**2. What the rung can and cannot tell apart.** DERIVED from the numbers above.

| M120 (mean of the six at 120) | old fit [0.493, 0.802] | F1 [0.749, 0.916] | band model [0.77, 0.94] |
|---|---|---|---|
| < 0.493 | out (low) | out (low) | out (low) |
| 0.493-0.749 | in | out (low) | out (low) |
| 0.749-0.770 | in | in | out (low) |
| 0.770-0.802 | in | in | in |
| 0.802-0.916 | out (high) | in | in |
| 0.916-0.940 | out (high) | out (high) | in |
| > 0.940 | out | out | out |

What follows from the table:
- The rung can refute the old fit again, which needs only M120 above 0.802. It can refute F1 on either side.
- It cannot tell a weak power law from a logarithm, a saturation or the band model by accuracy. Their predictions are
  0.840, 0.850, 0.883 and 0.861, and the intervals overlap (law_data_first/analysis2.out section 3).
- The paired step 64 → 128 back has a standard error of about 0.115 log2 units on six pairs (analysis2.out section 2).
  F1 against saturation is 1.3 of those.
- **The only mechanism-specific signature is the band model's.** Band 5's between-context share must exceed band 4's
  at 96 per combination (law_mechanism_first.md:340). At 64 back the order is the reverse: C64d has band 4 at 0.0426
  and band 5 at 0.0239 (MEASURED, `law_mechanism_first/bands.out`). My judge reproduces both digits from the saved
  traces (REPRODUCED).

**3. The LAW tier as proposed is weak at the top.** DERIVED.
- C64d's own mean at 120, 0.9158 (MEASURED, DESIGN 26692), lies inside F1's interval, just under its upper end of
  0.916.
- A 128-back cell that costs nothing over 64 back would therefore earn the LAW tier roughly half the time. This is my
  rough estimate, not a simulation.
- The draft states this as something the rung cannot conclude. NOTES choice 6 offers a STEP line on the paired shift
  step (Δc ≥ +0.08). By normal approximation it passes about 24% of the time under no cost and about 91% under F1
  (DERIVED).

**4. Cost: about 22.4 hours a run, 181 worker-hours.** MEASURED inputs, DERIVED scaling (`scratch/timing.py`).
- The six C64d runs, under the 8-worker load, spent:
  - 20,786 s training to 120 per combination (0.167 s a presentation);
  - 5,999 s on each evaluation (normal, shuffled and frozen; there are three per run);
  - 1,936 s on the certificate;
  - 11.22-11.41 h in all.
- Scaled by 129/65 presentations a trial: 11.5 h training, 3.3 h per evaluation, 1.1 h certificate, so **22.4 h
  (22.3-22.7)** a run.
- law_test_design's linear model gives 20.4 h before the certificate, and the record said "about 22 hours" to 160
  (DESIGN 25328-25329).
- **Memory** (`scratch/mem.py`). Loading one saved 64-back organism with the ladder snapshot's code and building
  run_probe's 128-back structures peaked at about 0.2 GB (MEASURED). That covers the organism, its checkpoint copy, the
  247,680-entry training trace and the evaluation's presentations. The organism's own arrays do not grow with depth (17
  MB). With numba's compiled code a process is likely under 0.5 GB (DERIVED, not measured). Disk is about 25 MB a run;
  the disk had 28 GiB free (97% full) at 00:45 (MEASURED).

**5. A full-size smoke at 128 back would take about 8 hours, so the draft's smoke uses a wrapper.** DERIVED from
finding 4.
- One evaluation at 128 back costs about 3.3 h, and `run_probe.py` always evaluates at full size (24 per combination).
- The smoke's probe (`rung128/run_probe.py`) therefore loads the law's `run_probe.py` unchanged by path and sets
  `history_world.EVAL_PER_COMBO = 1` before `main()`. The run is 2 per combination with a checkpoint at 1, the trained
  organism and the certificate, in about 35 minutes. It exercises every code path at 128 back except the evaluation's
  size.
- It is new code. I tested it only against a fake law module, so as not to execute anything named `run_probe` on the
  real code (`scratch/test_wrapper_and_driver.out`). It is named `run_probe.py` so that both drivers' worker count
  includes it.

**6. The design departs from a standing ruling, for a stated reason.** MEASURED (the record).
- The task fixes seeds 105 and 106 × paths 0-2, which is C64d's design.
- The ruling of 2026-11-10 made one path per seed and more seeds the default for every later ladder (DESIGN
  25334-25339).
- The draft justifies the departure: all three reports' development-seed predictions are for exactly this cell, and
  each run pairs with a C64d run. The draft also states what that costs: the intervals do not carry seed-to-seed
  spread.
- NOTES choice 5 gives the fresh alternative with its existing predictions. It pairs 1301-1308 with C64f: F1 0.762
  [0.666, 0.850]; the band model 0.77 [0.65, 0.88].

**7. Wear is a confound the rung cannot remove.** MEASURED forecast inputs, taken from the report.
- As built, the wear law forecasts 0.230 (seed 105) and 0.267 (seed 106) of searches accepting nothing over 96-120 at
  128 back (`law_mechanism_first/wear128.out`). At 64 back the measured share was 0.026-0.063 (DESIGN 26756).
- The forecast extrapolates past the law's calibrated 14,000 hearings (law_data_first.md:330-332).
- The lever pair (one path per seed) is described only, so it can show a gross effect only.

**Side facts.**
- The task states there is no scipy in the run python. That is WRONG as a fact: scipy 1.17.0 imports there
  (MEASURED). My scripts kept to numpy anyway. The judge copies `judge_1214.valid` verbatim rather than importing a
  module that imports scipy; importing it would also work.
- The only earlier 128-back runs were FCXP0K and FCXPR3K at 64 registers and 96 per combination (11.197 (c)). FCXP0K
  scored 0.456 on seed 105 and 0.438 on seed 106; the 106 run was over its slot line (DESIGN 18036-18058). No
  128-back output of this arm exists: a name search of the run folders found none, skipping the closed folders.

## How the driver runs (stages)

0. **Start-of-run checks** (before any write): every file exists; outputs of one snapshot only; no earlier start alive.
   Then R-C1c: `run_probe.py` and `read_cert.py` are the ladder snapshot's byte for byte.
1. **R-C0, configurations.** The file is `d1215/fcxp0ks_r128.json` byte for byte. The as-built configuration has no
   `write_keys`, `noise_tag` or `cycle` key. The lever configuration is it plus exactly `write_keys: "none"`. Also
   checked: 128 registers, bank 768, the soft bound, read prior 0 and in-use source "trace".
2. **S_old, S_new and S128.** S_old (the ladder's snapshot) and S_new (this one) run at 4 back, 6 per combination.
   S128 is the 128-back smoke. Then R-C1 (`same_run.py`, "K-C1 HOLDS") and R-C2 (`judge_128.py smoke`, "R-C2 HOLDS").
3. **The six** C128d_{105,106}_t{0,1,2}: 128 back, 120 per combination, checkpoints 48 and 96, trained organism and
   certificate. Then the line "the six are launched" and the file `d1246/six_launched`, which is the trigger for
   starting 11.244's driver.
4. **The lever pair** C128L_{105,106}_t0, as later launches: each waits until fewer than `LATE_CAP` (default 7)
   workers run.
5. **Completeness, then "11.246 done".** The judge is run once by hand after that.

## Tests (summary; details in NOTES.md)

- `bash -n` passes. `py_compile` passes on every Python file.
- **The driver's check mode** on stand-in snapshots made of links: it holds when it should, and stops with R-C0 or
  R-C1c when the configuration or `run_probe.py` is altered. It writes nothing.
- **The judge on stand-ins** (`scratch/test_judge.py`): 49 of 49 expectations met. The cases were:
  - the six C64d runs under `--dry`;
  - C64d copies re-recorded as 128 back, moved through every region of the outcome table, and altered to break each
    line;
  - a synthetic smoke with 19 alterations;
  - missing and malformed files.
- **No writes outside my folder.** Nothing was written into the worktree, `d1215` or the ladder snapshot (find -newer
  against a marker).
- **Clean-up.** The stand-in folders, which held files named C128d_*, were deleted after use, so that no later search
  for 128-back runs finds them.

## What I did not do

- I did not start the driver.
- I did not run anything named run_probe, run_experiments, probe_trace, curriculum or Gate on the organism.
- I did not read the bridge or the confirmation's runs.
- I did not review my own driver independently. Nobody has reviewed it.
- The bit-identity of a real snapshot, the smoke and every 128-back number remain untested until the lead launches.
