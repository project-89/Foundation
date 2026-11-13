# Review of DESIGN 11.255 (the fresh-seed leg at 128 back), run_128f.sh and judge_128f.py

Independent reviewer, 2026-11-13 10:15. Read-only everywhere except this file, `review_scratch/` and
`foundation-scratch/d1255_review_test/`. No organism ran. The only driver call was `run_128f.sh run-e26a50dc3 check`,
which stopped at F-C0 as expected ("11.244 is not done") and wrote nothing. `foundation-runs/d1255` does not exist. No
file named `C128f_*` exists under foundation-runs (searched to depth 4, outside `run-*`).

## Verdict

1. Every frozen number reproduces with my own code. The driver is a faithful derivation of the rung's driver and is safe to start as written. The judge implements 11.255 as written: 61 of 61 builder tests rerun identically, plus 10 cases of mine.
2. The level line does not test what its interval models. The interval is built for the fitted-curve mean at 120, but the line reads the measured mean, which sits about 0.035 higher on the stored 128-back cell. The line's real odds are about 31% for no cost, 83% for F1 and 87% for the first law, not 62%, 91% and 67%. That gap and four smaller faults must be fixed before any run.
3. Every fix is a change of text or code. None needs a new run, and the leg can start on time once they are made.

## MUST FIX

**M1. The interval is for the fitted mean, but the line reads the measured mean.**
- Where: 11.255's "F1's interval for M120" and its power table; `leg_prereg.py` sections 4 to 6; `judge_128f.py`
  (`COMMITTED`, `recompute_interval`, C128f-F1); the odds in the LAW sentence.
- What: The bootstrap draws mean_s curve(c_s(64) + β + e_s, 120): the shared curve at each run's fitted shift. C128f-F1
  compares that with M120, the mean of the measured accuracies at 120. On every stored cell, the measured accuracy at
  120 lies above the run's own three-point fitted curve:

  | cell | measured minus fitted at 120 |
  |---|---|
  | C128d | +0.035 (6 of 6 runs ≥ 0; se 0.011) |
  | C64d | +0.015 |
  | C64f | +0.021 |

  I got the same values with my continuous fit and with the judge's own grid fit (`review_scratch/grid_check.out`).
  The 11.253 reviewer found the same slope pattern on C64f about its two-point fits (−0.025 / +0.016 / +0.026).
  `leg_prereg.out` shows the gap itself: no cost's curve value at 120 is 0.832, while C64f measured 0.852.
- Why: The interval sits about 0.035 too low for the statistic it is compared with. In effect the line is centred
  on a step near +0.36, not on F1's +0.236. I added the C128d gap to each draw, sampled with the same run-pair index as
  that draw's step residual (the two correlate, r 0.42; `review_scratch/power_joint.out`). Judged against the frozen
  [0.655, 0.824], the line then holds:

  | true step | holds |
  |---|---|
  | no cost | 31% |
  | F4 | 51% |
  | F1 | 83% |
  | the development seeds' measured step | 91% |
  | the first law | 87% |

  Drawing the gap independently of the step residual gives nearly the same: 33 / 51 / 81 / 89 / 84%.
  - A cell at F1's exact step lands above the interval 17% of the time. It is then given the BOUND tier and the
    sentence "above what the power law predicts", which would be false.
  - The LAW sentence's "about six times in ten … about two times in three" would really be about three in ten and
    nearly nine in ten.
  - The line is not fair in both directions: it favours the costlier laws.
- Smallest fix, either one:
  - (a) Judge C128f-F1 on the fitted statistic M120fit = mean over the usable seeds of curve(c_s(128), 120). That is
    the quantity `leg_prereg.py` simulates, so the committed interval, the power table and the seven-seed recompute
    stand unchanged. Report the measured M120 as described. I prefer this one: the level line and the step lines then
    rest on the same fitted shifts.
  - (b) Keep the measured M120, and add to each bootstrap draw the measured-minus-fitted value at 120 of the same
    C128d run pair whose step residual was drawn (`review_scratch/fix_options.py`). With my generator the interval is
    [0.694, 0.854] and the line holds 58 / 76 / 90 / 91 / 79 / 66% for the six forms (no cost, F4, the hand-off model,
    F1, the development step, the first law). That restores the character 11.255 states. The numbers must be
    recomputed with seed 11255, and the judge's seven-seed recompute must do the same.

**M2. The extension rule can be bent after the first reading.**
- Where: 11.255, "The extension, fixed now".
- What, five gaps:
  - It does not say which reading sets the tier when the two disagree ("Both readings are reported").
  - Michael may order the extension "later", that is, after seeing the first reading. Extending only after a failure
    is optional stopping.
  - "Seed means over three paths" is not defined: is it the mean of three fitted shifts, or one shift fitted to the
    mean accuracies? Nor is the bootstrap's scaling for three-path means given (residual × √(3/2) / √3?).
  - Paths 1 and 2 at 64 back would run from a newer snapshot than path 0 (run-4d4a32cce), so each 64-back seed mean
    would mix two batches. V128f's "reproduces the 64-back shifts within 0.0006" then has no target.
  - The precision claimed (se 0.147 → 0.085) assumes no seed-to-seed spread in the true step. The two development
    seeds' steps differ by 0.49 (+0.638 and +0.145; F 2.1 on 1 and 4 dof, p 0.22). The spread estimate τ is about
    0.25, and with it three paths give se 0.123, not 0.085.
- Why: Each gap leaves a choice to be made after the first reading has been seen. 11.249's offer had the tight form: an
  extension "judged on the new runs alone, so that having seen this batch cannot tune them; the pooled estimate is
  then described".
- Smallest fix: adopt 11.249's rule. The first reading's tier stands. An extension gets its own entry before it runs
  and is judged on paths 1 and 2 alone. The three-path pooled reading is described only.
  - If Michael wants the pooled reading to decide instead, then the choice to extend must be recorded before the first
    reading is opened.
  - The pooled statistic, its scaling and the snapshot for the new 64-back paths must be fixed now.

**M3. The judge can print two sentences that contradict each other.**
- Where: 11.255's tier and step-line sentences; `judge_128f.py` lines 279 to 312.
- What: LAW can print beside an S128-F1 that fails. My case R3 (every seed steps +0.40) prints the LAW sentence ("the
  power law … predicted accuracy at 128 back") and also "this octave costs more on fresh seeds than the power law
  says". "On fresh seeds the power law under-states the cost of this octave" can also print beside "the fresh-seed step
  does not refute the power law". In the frozen noise model (which is the right model once fix M1 (a) is applied):

  | true step | LAW, and S128-F1 fails | M120 below, and S128-F1 holds |
  |---|---|---|
  | F1 | 2.4% | 1.8% |
  | no cost | 4.2% | — |
  | the development step | — | 6.1% |
  | the first law | 2.3% | 8.5% |

  With the measured M120 as it stands, "LAW and S128-F1 fails" rises to 8% at the development step and 12% at the first
  law.
- Why: The level line uses a fixed noise model taken from the development seeds. S128-F1 uses the fresh cell's own
  spread. They disagree whenever the fresh spread differs from the development spread. 11.253 replaced 11.249's
  sentence table for exactly this fault.
- Smallest fix: for these two combinations, print one fixed sentence. For example: "The level line and the step line
  disagree: the cell mean is [inside / below] F1's interval, while the eight steps' own spread [separates / does not
  separate] their mean from F1's step. The tier stands on the level line." In the LAW sentence, "predicted the mean
  accuracy" in place of "predicted accuracy" (the line tests the cell mean only).

**M4. Two sentences claim more than their lines test.**
- (a) Where: the LAW row ("With 11.254 this meets 11.213's 'confirmed on development seeds, then on fresh seeds'"),
  printed by the judge.
  - What: 11.253's objection to the 32-to-64 step (it lies inside the fitted range) does not apply here: 128 back is
    beyond the fit, and seeds 1301 to 1308 entered no fit. Their earlier use, as H-CONFIRM-fresh's cell in 11.231 and
    as anchors here, is fair.
  - The problem is power. 11.249 gave its reading in advance: a fresh-seed test that "cannot refute the nearest rivals"
    is "short of 11.213's fresh-seed leg". By 11.255's own table, this leg holds for no cost about 6 times in 10 and
    for the first law about 2 in 3 (unless M1 is fixed, really about 3 in 10 and nearly 9 in 10). The development leg had
    the same weakness (11.247: a no-cost cell lands inside).
  - It rests on one noise path a seed, and by 11.177, cited in 11.255's own limit 3, one path shows only a gross
    effect.
  - Smallest fix: "With 11.254, both legs that 11.213 names have now been run, and neither refutes F1. Neither
    separates F1 from no cost past 64 back or from the first law's cost. Whether this meets 11.213's 'confirmed …
    then on fresh seeds' is Michael's ruling." Then the "Still owed" list as written.
- (b) Where: S128-COST holds ("a cost of depth is detected"), and the "none" sentence ("the power law under-states the
  cost of this octave").
  - What: neither line can tell a cost of depth from a difference between batches. That is 11.255's own limit 2, and
    11.253 point 8 attached this caveat to S-COST. The printed sentences drop it.
  - Smallest fix: append "(or a difference between batches: C64f ran from run-4d4a32cce in an earlier environment;
    C64d did too, so the development leg's step crosses the same boundary)". I checked that last point:
    `d1215/run_1215c.sh` ran C64d and then C64f from one snapshot, with the same exports, configuration and probe.

**M5. A NaN largest answer column passes H-BOUND128f.**
- Where: `judge_128f.py` line 222 (inherited from `judge_128.py`).
- What: `c > R.KAPPA + EPS` is False for NaN. My case R5 prints "H-BOUND128f … HOLDS" with NaN at 96 on one run.
  `R.load` checks that the key is present, not that the value is finite.
- Why: Malformed input reaches a HOLDS. The chance is low, but it is a real path.
- Smallest fix: `not (c <= R.KAPPA + EPS)`, or treat a non-finite column as malformed (exit 2).

## SHOULD FIX

**S1. The interval takes the noise sd as known and the seed-to-seed spread of the step as zero.**
- The sd rests on 4 degrees of freedom. Integrating over its uncertainty (σ² = 4s²/χ²₄) gives the predictive interval
  [0.635, 0.821].
- Adding the development seeds' spread estimate τ ≈ 0.25 gives [0.643, 0.827].
- With either, the chance that a true-F1 cell fails the line is about 13%, not the nominal 9 to 10%.
- 11.255 shows the end-of-range intervals but not this consequence. Fix: one sentence in the entry giving the false-fail
  rate.

**S2. A valid run that does not learn blocks the verdict.**
- What: my case R2 is a valid run at chance (0.25 / 0.245 / 0.25). Its shift lands at the edge of the grid
  (`J.shift` raises), and the judge exits 2 with no verdict.
- Why: Such a run is data, a gross failure, not a malformed file.
- Fix: for 128-back shifts, widen the grid (for example 3 to 14) or record an edge shift as censored. M120 and the
  tier can still be read.

**S3. F-C0's file check is shallow and accepts planted files.**
- Where: the driver's lines 68 to 71.
- What: the glob reaches only `$W/*/runs*/C128f_*` and `$W/*/C128f_*`, two levels. On a first start (no
  `snapshot.txt`), C128f files already in `d1255/runs` are accepted, and the probe skips those runs as done.
- Fix: a recursive `find "$W" -path "$W/run-*" -prune -o -path "$OUT" -prune -o -name 'C128f_*' -print`, as 11.244's
  driver does. On a first start, also require that `d1255/runs` holds no C128f file.

**S4. The driver can still start beside another driver.**
- What: F-C0's empty-machine test counts only organism workers. Another driver that is alive in a passive stage
  passes it, and so do two drivers fired by the same "11.244 done" trigger, such as this one and 11.256's.
- Why: 11.255 says the pacemaker test runs first if ready, and the driver cannot enforce that. Two drivers polling one
  cap can reach nine.
- Fix: stop if another `studies/*/run_*.sh` process is alive (excluding its own PID). 11.256's driver should do the
  same.

**S5. The driver does not check the judge's inputs at its start.**
- What: `judge_128f.py` needs the C64f certificates and the C64d and C128d law files. Stage 0 checks only C64f's
  `.json` and `.law.json`. A disk cleanup in the coming day would leave the judge at exit 1 for good.
- Fix: add them to stage 0, and note that `d1215/runs64_ks` and `d1247/runs` must be kept until the leg is judged.

**S6. The step-line sentences are shortened from 11.253's table, which 11.255 says it uses.** Missing:
- S128-BOUND's "(0.439 taken as stated, without its fit error)";
- S128-F1's additions "It does not separate that law from no cost: 0 is inside [L, U]" and "Nor from the first law's
  cost: 0.439 is inside [L, U]";
- for "S128-F1 fails, smaller", the list of refuted forms;
- the "always" estimate sentence with its batch note.

Fix: print 11.253's sentences word for word.

**S7. The eight-seed interval check is exact to three decimals, and the upper end is a rounding knife-edge.**
- What: the recomputed upper end is 0.8235655 (`review_tests.out` R1), 6.6e-5 above the 0.8235 rounding boundary. Over
  20 other generator seeds the end moves by ±0.0003. Any change in numpy's generator or percentile would make the
  judge exit 2.
- Fix: compare with the full-precision values (0.6552414, 0.8235655) within 1e-6, or the rounded ones within 0.001.

**S8. The judge's "done" test accepts any line ending "11.255 done", not the last line (case R6).**
- The driver's `>` makes this harmless today. Fix: read the last non-empty line, as `judge_step.py` does.

**S9. Points missing from "What this leg cannot conclude".**
- 11.247's limit 5: the result is for a world whose 16 filler items recur.
- A hold does not separate F1 from the development seeds' own measured step (+0.374; 79% in the frozen model).
- The batch boundary is shared with the development leg (see M4 (b)).
- Vocabulary is not a difference between the legs: C64f has 15 or 16 distinct fillers (1302 and 1307 have 15) and
  C64d has 16 or 15, so this octave adds at most one item on either. With 127 draws, 128 back is full almost surely.

## NOTES

- **The builder's eleven choices.** I agree with all of them.
  - Choice 1 (the "done" test): see S8.
  - Choice 4 (the eight-seed check): see S7.
  - Choice 2 (H-BOUND and PHYSICS on all eight) is the right reading of "on every run" and "on the eight".
  - Choice 3: printing the "under-states" sentence only when the base lines hold is the safer reading of the "none"
    row.
  - Choice 8: t 1.782 (12 dof) and 1.771 (13 dof) are correct. The pooled step treats the six development pairs as
    independent, although they come from two seeds; it is described only.
- **The builder's five doubts.** I agree with all five.
  - The 0.0006 tolerance is safe: grid shifts on a 0.0005 grid differ from the 3-decimal table by at most 0.0005.
  - The judge reproduces it ("table: yes"), and my continuous fits come within 0.00058.
- **The drop rule is mostly neutralised by the recompute.** In my case R8, dropping the lowest run (1308) raises M120
  from 0.641 to 0.661, and the recomputed interval rises with it ([0.666, 0.843]). A bias remains only if validity
  correlates with a run's deviation from its own prediction (slot overflow might).
- **No dropped run enters a statistic.** SHAPE128f, M120, the step, the bands and the certificate means are all over
  the usable seeds. Only H-BOUND128f and PHYSICS128f read all eight runs, by design, along with per-run descriptions.
  Nothing depends on file order or state: the names are fixed, there is no glob, the `lru_cache` is deterministic and
  the generator is created inside.
- **Inherited from `judge_1214.valid`:** a missing `filler` field counts as valid (case R10). The format has the field,
  so this is low risk.
- **SHAPE128f is lenient.** Its weights use the between-seed variance, so a hold is weak support, as 11.253 said of
  S-SHAPE.
- **The driver diff is exact replacements only.**
  - The cap logic is unchanged and it cannot pass 8 on its own: at most 3 short runs, then 8 runs under `slot`.
  - The restart logic is still right with eight runs. A run whose JSON exists without its other outputs stops the
    driver.
  - A crash costs a full extra day, because a restart needs an empty machine.
- **The snapshot holds everything the driver uses.** Every path it uses exists in `run-e26a50dc3` (checked with `ls`).
  - Checked now with `cmp`: R-C1c holds for `run_probe.py` and `read_cert.py` against run-4d4a32cce, and R-C0 holds
    (the configuration file is byte for byte `d1215/fcxp0ks_r128.json`).
  - R-C0's Python asserts hold on it.
  - Check mode cannot show either before "11.244 done", because F-C0 comes first.
- **The 11.244 driver and judge are not disturbed.**
  - 11.244's driver looks for seed-named files only at its stage 0, and neither `judge_1244.py` nor `judge_step.py`
    scans a folder.
  - If 11.244 ever had to be restarted, its seed check would stop on `d1255/runs/C128f_*`, since `d1255` is not in
    its prune list.
- **Two small gaps in the log.**
  - The driver still touches `d1255/eight_launched`, a leftover from the rung's chain. It is harmless unless a watcher
    keys on it.
  - The log does not record the driver's own path or commit. `say "driver $0"` would tie the judged run to the
    reviewed file.
- **The C64f anchors are shared with 11.249's step, with the opposite sign.** If the 32→64 and 64→128 fresh steps are
  ever set side by side, they are negatively correlated through C64f's noise.
- **An earlier forecast exists and is not mentioned.** `law_data_first.md` (2026-11-11, before any 128-back run)
  forecast this cell at F1 0.762 [0.666, 0.850] and F0 0.839. It was built differently (the curve at the cell shift)
  but sits higher, the same direction as M1.
- **Small numerical points.**
  - The lower 90% end of the sd ratio for 4 dof is 0.649, not 0.66 (interval [0.693, 0.805]); immaterial.
  - Pairing does not reduce the noise, as 11.255 says: within a seed, c(64) and c(128) correlate at −0.49 (4 dof).
  - A and k are held fixed; their fit error is not carried.
- **The three-point statistic is sound at 128 back.**
  - The 48 mark has a slope of about 0.14 per log2 unit, against about 0.42 at 96 and 0.37 at 120, so it carries
    about 6% of the fit's weight.
  - A 0.03 error at 48 moves a shift by about 0.01. Being near chance at 48 does not distort the fit.
  - The step does not change form between the two statistics: three-point +0.392 against two-point +0.418 on the
    development pairs.
- **Is the fresh cell noisier than the development cell?** Only where these two signs point; a one-path cell cannot
  measure its within-seed spread.
  - C64f fits the shared curve less well than the development cells. Its two-point minus three-point shift has sd
    0.085, against 0.047 on C64d and 0.037 on C128d.
  - Its gap at 120 has sd 0.056, against 0.042 on C64d. 1302 fell from 0.742 to 0.672 between 96 and 120.
  - Its certified share was lower (0.842 against 0.902; 11.231).
  - The pairing structure is the same as on the development pairs. The noise tag is 0 at both depths. The training
    order is the same at both depths: `rng([seed, 326])` over a budget of 120 at each. The environment variables,
    configuration and probe are also the same.

## What I recomputed (own code: `review_scratch/recompute.py`, `interval.py`, `fix_options.py`)

| quantity | 11.255 / leg_prereg | mine | agrees |
|---|---|---|---|
| C64f three-point shifts (continuous least squares) | 5.991 … 6.666, mean 6.314 | within 0.00058 of each; mean 6.3136 | yes |
| C64f two-point shifts (11.249's table) | 6.031 … 6.699 | within 0.0007 | yes |
| development pair steps | +0.650 +0.293 +0.973 +0.679 +0.003 −0.248; mean +0.392 | +0.650 +0.293 +0.973 +0.679 +0.003 −0.247; mean +0.3917 | yes |
| within-seed sd: step / c64 / c128 / as if independent | 0.415 / 0.285 / 0.193 / 0.345 | 0.4152 / 0.2851 / 0.1933 / 0.3445 | yes |
| prediction table at 48 / 96 / 120, six forms | 0.384 0.727 0.832 … 0.308 0.560 0.684 | every cell within 0.0005 | yes |
| interval at 120 (same procedure and generator) | [0.655, 0.824], mean 0.742, sd 0.051 | [0.6553, 0.8235], mean 0.7420, sd 0.0510 | yes |
| interval at 96 | [0.549, 0.726] | [0.5490, 0.7260] | yes |
| normal noise, sd 0.415 | [0.661, 0.818] | [0.6606, 0.8181] | yes |
| sd × 0.66 / × 2.37 | [0.692, 0.805] / [0.566, 0.841] | [0.6917, 0.8049] / [0.5671, 0.8415] | yes |
| 20 other generator seeds | — | lower end 0.6544 to 0.6554; upper end 0.8231 to 0.8237 | stable |
| alternative: delta method | — | [0.670, 0.845] (no curvature, so centred on 0.758) | — |
| alternative: σ uncertain (4 dof) | — | [0.635, 0.821] | wider |
| alternative: + τ 0.25 | — | [0.643, 0.827] | wider |
| alternative: + measured-minus-fitted at 120 (C128d) | — | [0.689, 0.860] (independent draws); [0.694, 0.854] (joint) | **shifted up by about 0.035 (M1)** |
| level-line odds, frozen model (no cost, F4, F1, development step, first law) | 62 / 78 / 91 / 79 / 67% | 62 / 78 / 91 / 79 / 67% | yes |
| step lines: S128-F1 / COST / BOUND | as in 11.255's table | the same within Monte Carlo error (S128-F1 at the development step 83%, against 84%) | yes |
| se of Δ | 0.147 | 0.147 | yes |

Tests: the builder's 61 of 61 rerun with identical output (`review_scratch/builder_tests_rerun.out`). My cases R1 to
R10 are in `review_scratch/review_tests.py` and `review_tests.out`; their synthetic folders are in
`foundation-scratch/d1255_review_test/mine`.

## What I did not check

- Anything in `foundation-runs/d1244`, which I did not read, or the state of 11.244.
- The real C128f files, which do not exist; the judge on them is untested.
- `judge_c6s.py`'s own logic. I ran it only through the builder's test 21.
- 11.256's driver, and whether it guards against starting beside this one.
- How the soft ladder's A and k, F1's β and its 0.034 were fitted (`law_data_first`), beyond confirming that C64f is
  not in F1's fit.
- Whether the environment changed between the d1215 batch and now (the partial tie offered in 11.253 point 8 was never
  made).
- The rung's `run_probe.py` wrapper and `same_run.py`, beyond confirming that they exist in the snapshot.
- The tier wording against the stage-2 "narrowed grant" ruling of 2026-11-10 (11.226 keeps the original H-LINK2, 4 and
  5 failed on the ladder). The "Still owed" list does not mention them; whether it should is a ruling, not a check.
