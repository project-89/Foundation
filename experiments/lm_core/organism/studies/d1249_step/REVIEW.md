# Independent review of DESIGN 11.249 (the fresh-seed depth step) and `judge_step.py`

Reviewer: one independent agent, 2026-11-12. Read-only on the repositories. My scripts and their outputs are in
`d1249_step/review_scratch/` (r1 to r8, each `.py` with its `.out`).

## Verdict

1. Every frozen number I recomputed agrees (the C64f shifts, the form steps, the spreads, the Monte Carlo, the predicted accuracies, 0.034, the χ² values, and the filler counts the entry had not checked). The judge computes the statistic the entry describes.
2. The table "What may be said" is not safe as written. In the outcomes most likely under F1 it prints two sentences that contradict each other. It has no sentence for S-BOUND failing. Its "S-F1 fails, step smaller" row claims more than any line tests.
3. One judge path prints S-VALID HOLDS when the C64f table is not reproduced (a NaN passes the drift check). Fix the three MUST FIX items before 11.244 starts. The SHOULD FIX items are cheap and make the entry honest about its noise model and its reach.

---

## Findings

### MUST FIX

**M1. The sentences in "What may be said" contradict each other in the likeliest outcomes, and two outcomes have no sentence at all.**

Evidence (`review_scratch/r5_sim.out`, part 1; 8 seeds, per-seed sd 0.376, the entry's own noise model):

| true step | S-F1 holds and S-COST holds | S-F1 holds and S-BOUND fails |
|---|---|---|
| 0 | 5% | 9% |
| +0.047 | 9% | 16% |
| +0.236 (F1) | **44%** | **56%** |
| +0.439 (OLD) | **54%** | 58% |

- When S-F1 and S-COST both hold, the table prints "A cost of depth is detected in this octave on fresh seeds". It also prints "One noise path a seed could not have refuted no cost either". The second sentence is false on that outcome, because the data did refute no cost (L > 0). Under the entry's own single guess (+0.15) this joint outcome happens roughly one time in four.
- When S-BOUND fails, no sentence is fixed. That is the more common case whenever the step is at F1 or above.
- When S-VALID fails, no sentence or action is fixed, and that includes a C64f table that is not reproduced.
- The "always" row hard-codes "eight" seeds, but the judge allows seven.

Proposed replacement table. The judge's printed verdict lines already carry everything it needs.

| outcome | sentence |
|---|---|
| always, if S-VALID and S-SHAPE hold | "On n fresh seeds (n = 7 or 8), doubling the depth from 32 to 64 back multiplies the training needed to reach a given accuracy on the shared curve by 2^Δ, 90% interval [2^L, 2^U]. The 64-back runs are C64f, from an earlier batch and snapshot; L-C1D ties the code." This is an estimate and claims no form. |
| S-BOUND holds | "On fresh seeds this octave costs less than the first law's exponent (0.439, taken as stated, without its fit error), at 95% one-sided." |
| S-BOUND fails | "The fresh seeds cannot exclude a cost as large as the first law's exponent in this octave." |
| S-COST holds | "A cost of depth is detected in this octave on fresh seeds (L > 0)." |
| S-COST fails | "No cost is detected; the interval is [L, U]." |
| S-F1 holds | "The fresh-seed step does not refute the power law fitted on the development seeds." If S-COST fails, add: "It does not separate that law from no cost: 0 is inside [L, U]." If S-BOUND fails, add: "Nor from the first law's cost: 0.439 is inside [L, U]." Not: "confirmed on fresh seeds." |
| S-F1 fails, step smaller | see M2 |
| S-F1 fails, step larger | "The power law fitted on the development seeds under-states this octave on fresh seeds." (S-COST then holds necessarily.) |
| S-SHAPE fails | unchanged |
| S-VALID fails | "Fewer than seven seeds are usable, or C64f's shifts are not the preregistered ones: no step is read. The per-seed values are reported and the cause is found before anything is said." |

**M2. The "S-F1 fails, step smaller" sentence claims more than the line tests.**

The current text reads: "On fresh seeds, as on the development seeds, this octave costs less than the smooth forms fitted to 16 to 64 back say. One exponent does not describe the cost of depth."

- **"the smooth forms".** If S-F1 fails low, then U < 0.236 (algebraically, U ≤ 0.236 − t(√(se²+0.034²) − se)). So F1 is excluded, and OLD and F3 with it. F4's step of +0.170 is not. In the S-F1-fails-low outcomes, F4 lies inside [L, U] 32% of the time if the true step is 0 and 37% if it is +0.047 (`r5_sim.out`). F2's step (+0.227) is almost always excluded (1%), but by a hair, not by the line.
- **"One exponent does not describe the cost of depth".** No line here tests this. The fresh seeds have no 16→32 data. The statement rests on importing the development seeds' +0.439 for 16→32. On the development seeds themselves, F1 survived the 16-64 fit (χ²/dof 0.81; law_data_first.md:172). So the sentence is not established on either seed set.
- **"as on the development seeds".** The development seeds' 32→64 step (+0.047, se 0.132) does not refute F1 (1.4 se), so it is not a like case.

Replacement: "On fresh seeds this octave costs less than the power law fitted on 16 to 64 back says (F1, +0.236). The forms whose step lies above U are refuted with it: [the judge's list]. Those inside [L, U] are not. (S-BOUND then holds necessarily.)" Delete "One exponent does not describe the cost of depth". If it is wanted, it needs its own line, built on a combination of development and fresh data that is preregistered here.

**M3. A NaN shift passes the C64f drift check, so S-VALID can print HOLDS when the table is not reproduced.**

`judge_step.py:98` reads `drift = [s for s in SEEDS if abs(c64[s][0] - C64F[s]) > 0.0006]`. If both of a C64f file's checkpoints at 48 and 96 are invalid, `shift` returns NaN. `abs(nan - x) > 0.0006` is False, so that seed is not counted as drift. It is then dropped silently through `ok`. Demonstrated on synthetic files (case 1 of `r6_judge_edges.out`): "C64f's shifts equal the preregistered table: yes", "S-VALID (7 of 8 seeds usable): HOLDS", and all three step lines are read. The entry defines S-VALID to require that the table is reproduced, so this is a wrong HOLDS. It is unlikely, since it needs a changed C64f file, but the fix is one line:

```python
drift = [s for s in SEEDS if not (c64[s][1] == 2 and abs(c64[s][0] - C64F[s]) <= 0.0006)]
```

### SHOULD FIX

**S1. A malformed checkpoint exits with code 1, the code for "not complete".**

`valid()` and `acc()` run outside the `try` at lines 89-95. A checkpoint missing `shuffled`, `frozen`, `in_use` or `eval.context` raises an uncaught KeyError. The process then exits with code 1 and prints only a traceback (case 2 of `r6_judge_edges.out`). The docstring reserves 1 for "not complete" and 2 for "malformed". Nothing partial is printed, which is good: all output is buffered until line 150. Either wrap the body after the guard in `try/except Exception as e: print(f"malformed: {e!r}"); return 2`, or validate on load (S2).

**S2. The judge does not check what the files record.**

`load()` keys on file names only. It does not check:
- seed, depth, per_combo (256 or 120) and noise tag 0 against the name;
- K = 8 and T = 2;
- that the as-built run records no `write_keys`;
- that checkpoints 24, 48, 96 and 160 exist.

A missing checkpoint is treated exactly like an invalid one, so the seed is dropped with "(DROPPED: a checkpoint is not valid)". A non-finite accuracy would give a shift of GRID[0] = 3.0 and a step near +3.3, which S-COST would accept. Proposed:

```python
def load(folder, name, seed, depth, per_combo, need):
    d = json.load(open(os.path.join(folder, name + ".json.law.json")))
    got = (d.get("seed"), d.get("depth"), d.get("per_combo"), d.get("noise_tag", 0), d.get("K"), d.get("T"))
    if got != (seed, depth, per_combo, 0, 8, 2):
        raise ValueError(f"{name} records {got}")
    law = {int(c["P"]): c for c in d["checkpoints"]}
    for P in need:
        c = law[P]                                   # KeyError -> malformed (exit 2)
        xs = (c["eval"]["target"], c["eval"]["context"], c["shuffled"]["target"], c["frozen"]["target"], c["in_use"])
        if not all(math.isfinite(float(x)) for x in xs):
            raise ValueError(f"{name}: non-finite value at {P}")
    return law
```

Call it with need (24, 48, 96, 160) for A32b and A32l and (48, 96, 120) for C64f and B64l. Also read each as-built run's `.json` and require `"write_keys" not in extra`. Optionally flag a shift that lands on a grid edge (3.0 or 9.9995).

**S3. The noise model behind "how little one noise path a seed can settle" is an assumption the development data do not clearly support, in either direction.**

- **Pairing.** The entry adds the two depths' path variances as if they were independent: √(0.219² + 0.305²) = 0.376. The fresh design pairs A32b tag 0 (to 256) with C64f tag 0 (to 120). That is exactly the pairing L32_t against C64d_t on the development seeds (same tag, same budgets). In that pairing the within-seed sd of the step is **0.213** on 4 dof, 90% interval [0.14, 0.51]: seed 105 gives 0.287 and seed 106 gives 0.091 (`r4_more.out`, part a). The same-tag deviations correlate at r = +0.72 across depth (6 pairs; `r2_recompute.out`). The independent model's equivalent value is 0.36 (L32 only). The difference is not significant (χ² lower-tail p ≈ 0.16). But if the pairing is real, se is about 0.075, not 0.133, and S-COST at F1's step holds 88%, not 49%. That is roughly the entry's "3 paths" row, at no cost.
- **Training order.** The training order is `rng([seed, 326])`, shuffled over the whole budget (`run_probe.py:222-224`). So every C64d path shares one order (120 per combination), the L32 paths share another (256), and the HZ32 paths a third (512). The development "path spread" therefore holds mostly organism noise. The fresh step pairs two different orders, so its order component sits outside the 0.376 figure, not only in the "seed-by-depth" row.

The lines are unaffected, because they use the fresh seeds' own spread. The table's percentages, the S-F1-holds sentence, the "decisive" offer and the title all rest on 0.376. Proposed addition to "What these lines can and cannot tell apart":

"These figures assume independent path noise at the two depths. In the design's own pairing on the development seeds (L32_t against C64d_t, same tag and budgets), the step's within-seed sd is 0.213 (4 dof; 90% [0.14, 0.51]), not significantly below the 0.36 expected under independence. The training order differs between the two runs of a fresh seed and is shared by the development paths, which adds spread these figures omit. The power in this table is therefore uncertain both ways. The sentences fixed below depend on the realized [L, U], not on this table."

**S4. "What would make the step decisive" overstates.**

With 3 paths, S-F1 refutes a development-like step (+0.047) only 66% of the time, and with 4 paths 76% (`step_prereg.out` D; my own Monte Carlo agrees). Rename the heading to "What would make the step sharper". Also say:
- **Budget.** Runs "only to 96 per combination" change per_combo, which changes the training order. At 96 they also give a balanced final evaluation where path 0 has a mid-run checkpoint. The effect on the shift is about 0.003 (`r4_more.out`, part c), negligible, but the entry should state that it is accepted.
- **Tags.** The new paths should be paired by tag at both depths (t1 with t1, t2 with t2).
- **Cost.** About 190 worker-hours is plausible. My scaling of 11.247's measured times gives about 185-215; I did not check it precisely.

**S5. No multiplicity statement, and the lines' logical ties are not stated.** Proposed text:

"The three step lines read one 90% interval. Every claim they allow is true whenever [L, U] covers the true mean step. The chance that any of them is false is therefore at most 10%. It is at most 5% unless the true step is F1's own, where S-F1 refutes F1 falsely about 8% of the time (part D). S-F1 failing low implies S-BOUND holds, and S-F1 failing high implies S-COST holds."

I checked both implications algebraically: when S-F1 fails low, U < 0.236 < 0.439; when it fails high, L > 0.236 > 0.

**S6. "Every smooth form fitted through 16 to 64 back … puts a middling cost on this one" and the table header are loose.**

- **Which forms.** law_data_first.md 2.3 lists two more forms that survive the 16-64 fit. F6 (read rate, χ²/dof 1.10) puts about +0.03 on this octave: log2(0.00506/0.00496), from the development-cell rates at 32 and 64 back. F5 (share) puts about +0.21: log2(0.0779/0.0674). So "every form" is true only of the two-parameter forms in D (F1 to F4). F4 was also added after C64d was seen (law_data_first.md:175).
- **Table header.** It says "fitted on the development seeds, 16 to 64 back". OLD was fitted on 16-32. F0 in this table means no cost in this octave; it is not law_data_first's fitted F0, which failed the 16-64 fit.

Proposed wording: "Each of the two-parameter forms in depth fitted through 16 to 64 back (F1 to F4) spreads that fall over both octaves and so puts a middling cost on this one. Of the covariate forms that also survived, F6 (read rate) puts almost none (+0.03) on it and F5 (share) +0.21." Header: "form (OLD fitted on 16-32; F1 to F4 on 16-64, development seeds; none refitted here; F0 = no cost in this octave)".

**S7. "No outcome here makes 'the law holds' claimable" gives only the weaker of two reasons.**

11.213 defines the fresh-seed leg as a prediction for a depth beyond the ladder, confirmed on development seeds and then on fresh seeds (DESIGN.md 20138-20139). The step from 32 to 64 back lies inside the range F1 was fitted on, so it cannot be that leg whatever its power. Replace the last sentence with:

"My reading, given in advance: it is short of 11.213's fresh-seed leg for two reasons. 11.213 asks for a prediction beyond the ladder confirmed on fresh seeds, and 32 to 64 back is inside the range F1 was fitted on. Also, this step cannot refute the nearest rivals."

**S8. S-COST cannot tell a cost of depth from a batch effect, and the code tie is narrower than the entry says.**

- **Environment.** L-C1D runs S64_old and S64_new today, under today's environment (`run_1244.sh:175-176, 191-192`). It ties code, not environment: numpy, numba and the OS libraries at C64f's time are not tied. The same holds for L-C1.
- **Run length.** L-C1D runs only 2 per combination (32 sequences, no checkpoint). Code reached later in training, such as slots filling or evictions, is not exercised.

Since A32b is new-snapshot and C64f is old-snapshot, any drift goes straight into Δ. Add to Limits: "The code tie is short and made today; it does not tie the environment C64f ran in." If a short 64-back run with S64_old's exact arguments was saved when C64f ran, comparing it bit for bit with S64_old would close the gap cheaply. I did not search for one.

### NOTE

**Judge: S-SHAPE.**
- **Degrees of freedom.** They adapt to the marks that have two or more valid runs (`judge_step.py:64-69`). With checkpoint 24 or 160 invalid on most runs, the line is asked at 5.99 on 2 dof (cases 4 and 7). `CHI95[dof]` cannot raise: `dof >= 1 and …` short-circuits, and dof is at most 3. The entry should say "at the 95% point for (usable marks − 1) dof; fails if fewer than two marks are usable", not a fixed "3 dof, 7.81".
- **Leniency.** In my simulation with every run on the shared shape, S-SHAPE fails 1-3% of the time (`r5_sim.out` part 2), because the weights use the between-seed variance. It also cannot see the slope pattern C64f shows: residuals about each run's two-point fit average −0.025 at 48, +0.016 at 96 and +0.026 at 120 (`r4_more.out` d). So "S-SHAPE holds" is weak support for "multiplies the budget by 2^Δ" at every accuracy.

**Judge: the described line "forms inside the 90% interval".** It uses [L, U] without the 0.034 fit error, while S-F1 adds it. The judge can therefore print "F1 power … OUT" next to "S-F1 … HOLDS" (case 1). Label it "inside [L, U] (no fit error; S-F1 adds 0.034)".

**Guard.** "11.244 done" is printed only as the driver's last line, after every stage (`run_1244.sh:294`). Every `stops` exits first. The power guard logs to `d1244/power_guard.log` (`chain_1247.sh:32`), not into the driver log. So the guard cannot be fooled by the driver, and it refuses if anything is appended after the line (case 3). The catch is that a stop in stages 6-8 blocks this entry even though part A is complete: wear tables, L-C3, a fresh-seed Gate. Say whether that is intended.

**Asymmetry of S-BOUND and S-F1.** S-BOUND takes 0.439 as exact, while S-F1 adds F1's fit error. Both choices make "holds" more likely. Adding OLD's own error (the 16→32 step has se 0.147, law_data_first.md:150) would make S-BOUND rarely hold. State the choice in the entry.

**The t interval and 0.034.** Keeping t on 7 dof after adding 0.034² is conservative and the effect is negligible: Satterthwaite gives about 7.9 dof and t 1.86 against 1.895. The one-sided sizes are exactly 5% under normality (my noncentral-t values: S-COST 0.050 at a true step of 0, S-BOUND 0.050 at 0.439). For robustness, describe also the exact sign-flip permutation interval over the n steps (2^8 sign patterns).

**Wording: "Only the two one-sided lines are proper tests here".** S-F1's failure is a proper refutation of F1 at about 8%. What is improper is reading its holding as support. Suggested: "S-F1 can refute F1 (falsely about 8% of the time) but its holding is not support. S-BOUND and S-COST each make a false claim at most 5% of the time at their boundary."

**Choice of statistic.**
- **Tuning risk is small.** Across the four statistics in `noise_alt.py`, the development step is +0.051 (all checkpoints below 0.97), +0.072 (two-point), +0.073 (48 only) and +0.141 (96 only). C64f's mean shift is 6.314, 6.334, 6.495 and 6.288 (`r4_more.out` b). The chosen statistic gives middle values.
- **"Other statistics do no better" is slightly wrong.** All-below-0.97 has se 0.122 against 0.133. Give the reason instead: matched checkpoints, so a wrong shape biases both depths alike.
- **Metric mismatch.** F1's b was fitted on weighted, all-checkpoint cell shifts. The development 32→64 step is +0.047 by cell fits, +0.034 by 48/96 cell fits, and +0.072 by this statistic. Expect a mismatch of a few hundredths; the Monte Carlo row "+0.047 (as on the development seeds)" is +0.072 in this entry's own metric.

**Regression to the mean.**
- Δ is unbiased: no seed is chosen or dropped on its C64f value.
- d_s against c_s(64) correlates positively by construction (shared 64-back noise), so do not describe that relation.
- C64f's between-seed sd (0.283) is no larger than the development 64-back path sd (0.305).
- For the vocabulary slope, half is already known: the slope of c_s(64) on items gained is −0.031 per item (r −0.19), so slope(d) = −0.031 − slope(c_s(32) on gained). Describe as well c_s(32) against the distinct items at 32 back (11, 15, 14, 13, 13, 15, 15, 14 for 1301-1308). That carries the new information directly.

**Filler counts now checked.** I recounted from each C64f run's own `fillers` field, using the prefix rule `fillers = seq[:depth - 1]` (`history_world_vocab.py:43`). All eight agree (5, 0, 2, 3, 3, 1, 0, 2), and the development seeds gain 0 and 1 (`r3_vocab.out`). "I have not checked it" can be updated.

**Checkpoint balance.** A per_combo of 256 against 120 means different shuffles, and the per-combination counts at 96 have sd about 7.5 against 4.2. My simulation puts the effect on the two-point shift at about 0.003 (`r4_more.out` c). Say so in Limits.

**Drop rule.** If invalidity at 48 or 96 correlates with slow learning, dropping a seed biases Δ. Describe Δ with the dropped seed's shift from any valid checkpoint as a sensitivity check.

**Lever arm.**
- **Batch confound.** The lever's step is within one batch, while the as-built step crosses batches, so "lever step less as-built step" mixes the lever with the batch.
- **The expectation cannot be checked.** "within 0.15" has a per-seed difference se near 0.19 if the runs are independent.

**Described accuracies.** PRED is a mean over all eight seeds, while the observed mean is over the `ok` seeds. With seven usable seeds the two are not like for like.

**Test hazard (and my own slip).**
- **Hazard.** `test_judge_step.py` writes A32b, A32l and B64l files named with seeds 1301-1308. Under `foundation-runs` these trip 11.244's stage-0 seed check (`run_1244.sh:133-139`), which would stop the driver.
- **Slip.** For a few minutes I had such synthetic files under `review_scratch/edge`. I deleted them, and a mirror of the stage-0 search (d1247 and d1244 pruned) now finds no hits. The chain had already stopped at 06:35 (next item), so 11.244 could not have read them.
- **Fix.** Add to the test's docstring: "TMPDIR must be outside foundation-runs". Add tests for M3, S1, S2, the reduced S-SHAPE dof, and t = 1.943 at seven seeds. My cases 4-7 show the dof and the seven-seed t are already handled correctly.

**Launch state.** `chain_1247.log` (runs root) ends "06:35:55 the rung's driver ended before its eight were launched: 11.244 is not started: stops". The entry's sentence about the launch chain is now out of date. I did not look inside d1247.

---

## Numbers recomputed (own code: continuous minimisation, own Monte Carlo and noncentral t)

| quantity | entry | mine | agree |
|---|---|---|---|
| C64f two-point shifts 1301-1308 | 6.031 6.354 6.418 6.404 6.146 6.688 5.933 6.699 | 6.0304 6.3539 6.4175 6.4033 6.1455 6.6878 5.9330 6.6987 | yes (within 0.0007, the judge's 0.0005 grid) |
| C64f mean | 6.334 | 6.3337 | yes |
| OLD step | +0.439 | +0.4390 | yes |
| F1 step (c₀ + b log₂(D/16)) | +0.236 | +0.2360 | yes |
| F2 step (c₀ + log₂(1 + b log₂(D/16)), b 0.205) | +0.227 | +0.2267 | yes |
| F3 step (c₀ + log₂(1 + b(D/16 − 1)), b 0.116) | +0.272 | +0.2725 | yes |
| F4 step (c₀ + b(1 − 16/D), b 0.681) | +0.170 | +0.1703 | yes |
| F5, F6 steps (not in the entry) | — | +0.209, +0.029 | (S6) |
| development step 105 / 106 / mean | +0.112 / +0.032 / +0.072 | +0.1121 / +0.0323 / +0.0722 | yes |
| pooled within-seed sd 32 / 64 back | 0.219 / 0.305 | 0.2193 / 0.3050 | yes |
| paired sd / se of 8 | 0.376 / 0.133 | 0.3757 / 0.1328 | yes |
| tag-matched development step sd (not in the entry) | — | 0.213 (4 dof) | (S3) |
| 0.034 | 0.034 | 0.0343 | yes |
| S-COST at 0 / 0.047 / 0.236 / 0.439 | 5 / 9 / 49 / 91% | 5.0 / 9.3 / 48.3 / 90.6% (noncentral t) | yes |
| S-BOUND at 0 / 0.047 / 0.236 / 0.439 | 91 / 84 / 40 / 5% | 90.6 / 84.3 / 39.6 / 5.0% | yes |
| S-F1 at 0 / 0.047 / 0.236 / 0.439 | 54 / 66 / 92 / 63% | 54.2 / 66.3 / 91.4 / 62.9% (own MC) | yes |
| 3 paths: se; S-F1 refuted at 0.047; S-COST, S-BOUND at 0.236 | 0.077; 66; 87; 77% | 0.0767; 65.7; 86.8; 76.9% | yes |
| 4 paths | 0.066; 76; 94; 86% | 0.0664; 75.9; 93.8; 86.4% | yes |
| 16 seeds, 1 path | 0.094; 56; 77; 66% | 0.0939; 56.6; 77.4; 66.2% | yes |
| predicted 32-back accuracy at 48 / 96: OLD | 0.508 / 0.857 | 0.5082 / 0.8573 | yes |
| F1 | 0.441 / 0.801 | 0.4414 / 0.8007 | yes |
| no cost | 0.379 / 0.721 | 0.3788 / 0.7206 | yes |
| C64f itself at 48 / 96 | 0.354 / 0.736 | 0.3535 / 0.7363 | yes |
| shape χ²: development 32 / C64d / C64f | 0.99 / 0.60 / 0.43 | 0.99 / 0.60 / 0.43 | yes |
| alternative statistics' se: all below 0.97 / 96 only / 48 only | 0.123 / 0.147 / 0.156 | 0.122 / 0.147 / 0.156 | yes |
| accuracy at 96 separates F1 from no cost | about 2 se | 0.080 / 0.039 = 2.05 | yes |
| filler items gained 1301-1308; development seeds | 5 0 2 3 3 1 0 2; 0 and 1 | same; same | yes (now checked) |

## What I did not check

- The +0.047 (se 0.132) and the F-form fits themselves. I took b = 0.236, 0.205, 0.116 and 0.681, and the F5/F6 covariates, from law_data_first.md without refitting. F5/F6's steps use the development-cell covariates only.
- 11.231's judging of C64f, and the C64f certificates.
- That a checkpoint evaluation leaves training untouched. I rely on `run_probe.py`'s docstring and the author's twin check, which I did not re-run.
- Bit identity of the snapshots, and whether the numerical environment changed since C64f ran (S8).
- Whether any short 64-back run from C64f's time exists for an environment tie.
- The cost estimate, beyond a rough scaling of 11.247's timings.
- `judge_1244.py`'s interplay with this judge.
- Anything inside `foundation-runs/d1247` or `d1244`.
- The organism code's use of the noise stream, which would explain or refute the r = +0.72 same-tag correlation.
