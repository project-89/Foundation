# T2 continual and T3 composition: analysis of the frozen stage-1 run

*2026-09-22. Post-hoc and creditless. Sections 1–2 and 6 (full-cue columns) read the frozen run
only. Everything marked **[DIAG]** comes from two EXPLORATORY / POST-HOC diagnostic scripts added
after the run. They retrain every arm with its frozen selected hyperparameters and frozen learner
seeds 0–2, and they select or tune nothing. Units are test bits per target coordinate relative to
the train-stream prior. 0 means "as good as the prior"; a negative value means confidently wrong.
"±" is the sd over the 3 learner seeds unless labelled "ise", the SE over the 600 test items of
the seed-averaged per-item values. The world seed is 0 throughout (a single task seed).*

## 0. Bottom line

1. **T2: every learning arm except the KV store forgets A completely.** After B, A is scored
   below the prior (−0.80 to −1.49 bits) by A1, B_precise, C, D and E. On a 0–1 retention scale
   (0 = a model that never saw A, 1 = the A_after_A level), A1_replica keeps **0.135 ± 0.028**.
   That is the lowest of all learners; D keeps 0.204 ± 0.049, E 0.43–0.46 and F_kv 0.93.
   F retains by storage, and does so also memory-matched with reservoir eviction (0.905); the
   FIFO-evicting matched variants forget like D.
2. **Rule 6a (A1 forgets less than D) is not met in substance.** Raw forgetting is 1.768 for A1
   and 1.846 for D (paired difference −0.079, combined SE 0.068). A1 only "forgets less" because
   it learned less of A (0.277 against 0.434). It ends lower (A_after_B −1.490 against −1.412)
   and retains a smaller fraction in 3 of 3 seeds. B_precise matches A1 at every eval point, so
   the forgetting is not caused by the noise of the local-rule estimator.
3. **Rule 6b (dissipation): the saving is real but has nothing to do with retention.**
   - **[DIAG]** Learning B after A dissipates **0.718 ± 0.040** of the heat of learning B from
     scratch (A1_replica; 3/3 seeds below 1).
   - The same history saving appears for A′ (0.525 ± 0.077) and for every learning arm.
   - Fixed-coupling bodies show none (E 1.00, I_frozen 0.97).
   - A is forgotten, and A and B share no prototypes.
   - So the saving is a content-free cost of moving off the random initialisation, not "retaining
     A makes B cheaper".
   - Against the intended "relearn A" reference (the frozen A′ segment), B costs the same:
     1.016 ± 0.252.
4. **[DIAG] No savings on relearning.** For A1, A′ learned after A→B scores the same as A′
   learned from scratch (+0.008 ± 0.035). The history helps the kept prototypes a little (+0.098
   ise 0.012) and hurts the revised ones by about as much (−0.079 ise 0.008).
5. **T3, full cues (the preregistered test):** only D, E and C transfer to held-out combos
   (0.26–0.43 bits, 36–59 % of the factorised Bayes ceiling). A1_replica scores 0.000, B_precise
   0.010 and F_kv 0.011.
6. **T3, [DIAG] block-local cues:** when each target is predicted from its own block's cues only,
   A1_replica's held-out score rises from 0.000 to **0.330**. That equals its in-distribution
   block-local score (0.322). F_kv reaches 0.697 (the ceiling is 0.720).
   - The within-block parts A1 learned *are* compositional.
   - What fails is the cross-block binding it learned from the 12 training combos. The exact
     Bayes model of the training world fails the same way (−0.153 full-cue, 0.720 block-local).
   - A1 and F behave like faithful models of the training joint; D, E and C carry a factorising
     bias that the held-out test rewards.

## 1. Integrity checks

- **Preregistration hashes.** `results/prereg_hashes_stage1.txt` passes 18/18 (`shasum -c`).
- **Frozen files unchanged.** The 39 files (frozen results, `negloop/`, `tests/`,
  `run_stage1.py`) are byte-identical before and after this work
  (`continual_frozen_hashes_before.sha256` = `continual_frozen_hashes_after.sha256`), and no file
  in the frozen tree has a newer mtime. Scripts set `dont_write_bytecode`.
- **One write outside `analysis/`, corrected.** A hash listing was briefly written to
  `/private/tmp/claude-501/frozen_pre.sha` and moved into `analysis/` within seconds.
- **Frozen items agree with frozen JSON.** Every per-item npz mean reproduces its JSON value
  (|Δ| < 1e-5).
- **Regenerated test sets are identical.** The T2 test sets rebuilt with `make_task('T2',
  {'n_train':3000}, 0)` are bit-identical to the task's; they were rebuilt only to recover item
  labels and exact per-item Bayes.
- **[DIAG] reproduction, T2:**
  - The frozen A_after_A bits, the segment-A ledger (Q, W_param, W_clamp) and the untrained-A′
    bits reproduce with |Δ| = **0.0** for every arm and seed checked.
  - Checked: A1_onebody, A1_replica, C, E×2 and H (bits and ledger); D, F×2 (bits);
    B_precise (untrained only); I_frozen (ledger only).
- **[DIAG] reproduction, T3:** the frozen held-out test bits reproduce to ≤ 4e-8 (float32 item
  storage).
- **Headline table.** The quoted T2/T3 numbers are A′_after_A′ and held-out test respectively, and
  match the files.

## 2. T2 per segment, every arm (frozen, test)

The world schedule is A (samples 0–999), then B (1000–1999), then A′ (2000–2999). A′ is A with
prototypes {0, 3} redrawn and {1, 2} kept. Each world is scored against the prior of its own
training segment.

| arm | A after A | A after B | B after B | A′ after A′ | forgetting (A after A − A after B), ise |
|---|---|---|---|---|---|
| Bayes | 0.688 | 0.688 | 0.727 | 0.844 | 0 |
| A1_onebody | 0.161 ± 0.045 | −1.056 ± 0.088 | 0.076 ± 0.011 | 0.067 ± 0.013 | 1.217 (0.033) |
| **A1_replica** | 0.277 ± 0.018 | **−1.490 ± 0.042** | 0.162 ± 0.011 | 0.130 ± 0.027 | 1.768 (0.044) |
| B_precise | 0.286 ± 0.006 | −1.480 ± 0.062 | 0.161 ± 0.026 | 0.155 ± 0.025 | 1.766 (0.046) |
| C_gaussian_twin | 0.240 ± 0.023 | −0.800 ± 0.023 | 0.343 ± 0.002 | 0.307 ± 0.011 | 1.040 (0.034) |
| D_backprop | 0.434 ± 0.006 | −1.412 ± 0.115 | 0.510 ± 0.019 | 0.632 ± 0.017 | 1.846 (0.063) |
| E_reservoir_pos | 0.373 ± 0.009 | −0.909 ± 0.027 | 0.403 ± 0.010 | 0.523 ± 0.010 | 1.282 (0.054) |
| E_reservoir_signed | 0.405 ± 0.014 | −0.835 ± 0.085 | 0.453 ± 0.022 | 0.507 ± 0.014 | 1.240 (0.058) |
| **F_kv** (all 3000 stored) | 0.612 ± 0.009 | **+0.445 ± 0.001** | 0.536 ± 0.000 | 0.554 ± 0.005 | 0.166 (0.019) |
| **F_kv_m456** (456 stored, reservoir) | 0.592 ± 0.014 | **+0.373 ± 0.018** | 0.450 ± 0.013 | 0.485 ± 0.046 | 0.219 (0.017) |
| G_heat_matched | −0.982 ± 0.197 | −1.012 ± 0.274 | −0.713 ± 0.209 | −0.550 ± 0.063 | (no learning) |
| H_native_clr | −0.834 ± 0.447 | −0.733 ± 0.022 | −0.522 ± 0.009 | −0.426 ± 0.003 | (no learning) |
| I_frozen | −0.806 ± 0.030 | −0.806 ± 0.030 | −0.496 ± 0.052 | −0.471 ± 0.044 | 0.000 exactly (sanity) |
| I_shuffled | −0.209 ± 0.075 | −1.131 ± 0.118 | −0.233 ± 0.038 | −0.289 ± 0.027 | 0.922 (0.034) |

The item SE of each seed-averaged cell is 0.020–0.065. G, H and I carry no predictive information
at any point (G and H are consistent with rules 5 and 7), so forgetting is undefined for them.

## 3. Who forgets, who retains

**The reference for complete forgetting [DIAG].** Each arm was also trained on the B segment
*only* (same init, same samples) and then scored on A. A_after_B above that value is a residual
trace of A. The retention fraction is r = (A_after_B − Bonly_on_A) / (A_after_A − Bonly_on_A), computed per
seed.

| arm | B-only model on A | A after B − B-only on A (ise) | r (per seed) | verdict |
|---|---|---|---|---|
| A1_replica | −1.767 | +0.276 ± 0.065 (0.013) | **0.135 ± 0.028** [0.130, 0.109, 0.165] | catastrophic |
| B_precise | −1.798 | +0.318 ± 0.049 (0.014) | 0.153 ± 0.022 | catastrophic |
| A1_onebody | −1.496 | +0.440 ± 0.187 (0.012) | 0.259 ± 0.088 | catastrophic |
| C_gaussian_twin | −0.999 | +0.199 ± 0.027 (0.006) | 0.160 ± 0.015 | catastrophic |
| D_backprop | −1.885 | +0.473 ± 0.115 (0.022) | 0.204 ± 0.049 [0.190, 0.163, 0.259] | catastrophic |
| E_reservoir_pos | −1.875 | +0.966 ± 0.069 (0.032) | 0.430 ± 0.013 | partial; still below the prior |
| E_reservoir_signed | −1.900 | +1.065 ± 0.024 (0.036) | 0.462 ± 0.017 | partial; still below the prior |
| F_kv | −1.850 | +2.295 ± 0.018 (0.075) | **0.932 ± 0.004** | retains (storage) |
| F_kv_m456 | −1.724 | +2.097 ± 0.078 (0.066) | **0.905 ± 0.005** | retains (storage) |

Reading the table:

- **Forgetting in raw bits confounds retention with confidence.** C "forgets" only 1.04 bits
  because its Gaussian predictive is broad, so even a C that never saw A is only −0.999 on A. Its
  retention fraction (0.160) is as low as A1's.
- **Fixed features retain more.** E keeps its features fixed and only its linear readout is
  overwritten, which is why it keeps about 45 %.
- **Per prototype, the positive A|B on prototype 3 is mostly overlap.** C, D and E score
  +0.20 / +0.32 / +0.41 after B on A's prototype 3, but a B-only model already scores
  +0.07 / +0.11 / +0.13 there (`continual_combine_stdout.txt`).
- **Rule 6a (A1's forgetting below D's).**
  - Paired over items and matched by seed, forgetting(A1) − forgetting(D) = −0.079 (sd 0.092,
    ise 0.043, combined SE 0.068; per seed −0.116, −0.146, +0.026).
  - Level A|B(A1) − A|B(D) = −0.078 (ise 0.036).
  - r is lower for A1 than for D in 3/3 seeds.
  - **Not met in substance:** both arms lose A completely, and A1 retains the smaller fraction.
- **The forgetting is not a selection artefact** (val only, from the frozen selection tables):
  - Every A1/B_precise candidate forgets. On val, A1_replica's A|B is −1.579 / −2.194 / −2.723 at
    η = 0.005 / 0.01 / 0.02, and −2.263 at η 0.02 with λ 1e-2 and init 0.1.
  - The mean-of-4 selection picked the slowest learner, which is also the least forgetful.
  - Across all 28 candidates of the learning arms A1, B, C, D and E, the best val A|B was
    −0.625 (E_reservoir_pos candidate 1); every candidate stayed below the prior.
- **B_precise ≈ A1_replica at all four eval points** (for example A|B −1.480 against −1.490). The
  forgetting is intrinsic to the rule and model family, not to the estimator's gradient noise
  (a rule-3 reading on T2).
- **F retains only as long as the old samples are kept.**
  - In the matched-memory selection (val), the FIFO candidates forget like D (A|B −1.817 and
    −2.027), while the reservoir candidates keep +0.254. Reservoir eviction was selected.
  - **[DIAG]** Storage has a price:
    - stored A samples lower F's B score against a B-only F by −0.119 (ise 0.014), −0.178 for
      m456;
    - stored obsolete A samples lower its A′ score against A′-from-scratch by −0.212 (m456
      −0.257);
    - that A′ loss is entirely on the *revised* prototypes (−0.447 ise 0.039; kept +0.028).
  - The KV store has no way to unlearn.

## 4. Relearning A′: history against scratch [DIAG]

A′-from-scratch means a fresh learner trained on samples 2000–2999 only. The difference is
A′|A′ with history minus A′ from scratch, on the same items with the same predict rng.

| arm | A′ from scratch | with history − scratch | on kept protos {1,2} (ise) | on revised protos {0,3} (ise) |
|---|---|---|---|---|
| A1_replica | 0.121 | +0.008 ± 0.035 | +0.098 (0.012) | −0.079 (0.008) |
| B_precise | 0.134 | +0.021 ± 0.026 | +0.083 (0.012) | −0.039 (0.009) |
| A1_onebody | 0.084 | −0.017 ± 0.035 | +0.065 (0.019) | −0.097 (0.012) |
| C_gaussian_twin | 0.266 | +0.041 ± 0.012 | +0.058 (0.006) | +0.025 (0.009) |
| D_backprop | 0.565 | +0.067 ± 0.025 | +0.077 (0.015) | +0.058 (0.014) |
| E_reservoir_pos / signed | 0.520 / 0.521 | +0.003 / −0.014 | ≈ 0 | ≈ 0 |
| F_kv / m456 | 0.766 / 0.742 | −0.212 / −0.257 | +0.028 / −0.007 | −0.447 / −0.501 |

- **No savings for A1.** A small trace of A on the kept prototypes is cancelled by interference
  on the revised ones.
- **A′ is simply a harder world for A1**, not a loss of plasticity: A1's A′ from scratch (0.121)
  is about its frozen A′ after A→B (0.130).
- **Only D shows a net positive history effect** (+0.067 ± 0.025).

## 5. Per-segment ledgers and rule 6 (marginal dissipation)

The frozen per-segment ledgers are Q_A, Q_B|A and Q_A′|AB. The **[DIAG]** counterfactuals are
Q_B|scratch and Q_A′|scratch. Units are k_B; each segment is 1000 samples summed over all chains.
The ratios are means ± sd of the per-seed ratios.

| arm (chains) | Q_A (scratch) | Q_B given A | Q_B scratch | **B: with A / scratch** | Q_A′ given A,B | Q_A′ scratch | A′: history / scratch | Q_B given A / Q_A′ given A,B (frozen) |
|---|---|---|---|---|---|---|---|---|
| A1_replica (64) | 60,310 | 42,050 | 58,820 | **0.718 ± 0.040** | 43,100 | 81,390 | 0.525 ± 0.077 | 1.016 ± 0.252 |
| A1_onebody (1) | 2,541 | 1,492 | 2,504 | 0.594 ± 0.050 | 916 | 3,072 | 0.295 ± 0.071 | 1.738 ± 0.599 |
| B_precise (512) | 948,600 | 735,700 | 887,400 | 0.832 ± 0.076 | 932,800 | 1,229,000 | 0.756 ± 0.109 | 0.806 ± 0.142 |
| C_gaussian_twin (64) | 6,406 | 3,502 | 5,740 | 0.618 ± 0.062 | 2,975 | 6,836 | 0.460 ± 0.117 | 1.171 ± 0.133 |
| E_reservoir_pos (16), K fixed | 160,100 | 110,500 | 110,700 | **0.997 ± 0.006** | 144,500 | 144,300 | 1.003 ± 0.007 | 0.751 ± 0.073 |
| E_reservoir_signed (16), K fixed | 121,200 | 109,500 | 109,300 | **1.002 ± 0.003** | 116,800 | 117,200 | 0.997 ± 0.000 | 0.881 ± 0.223 |
| I_frozen (64), K fixed | 10,630 | 11,130 | 11,480 | **0.971 ± 0.038** | 11,450 | 11,840 | 0.967 ± 0.018 | 0.983 ± 0.119 |
| H_native_clr (32) | 1,883 | 5.0 | 1,903 | 0.003 | 0.04 | 2,022 | 0.000 | — |
| G_heat_matched (64) | 60,110 | 42,470 | — | — | 43,190 | — | — | 1.019 ± 0.234 |

Reading the table:

- **The history saving is generic.** For every arm that learns couplings (A1 ×2, B, C), a body
  that has already been trained dissipates 17–41 % less heat on the next 1000 samples than a
  fresh body on the same samples. This holds in 3/3 seeds for A1_replica: 0.684, 0.707, 0.763.
- **It is not caused by retaining A**, for three reasons:
  1. A is not retained (§3).
  2. B shares no prototypes with A.
  3. The same saving appears for A′ (0.525).
- **It is not caused by world difficulty either.** From scratch, B and A cost the same:
  Q_B|scratch / Q_A = 0.981 ± 0.103 for A1_replica.
- **It is not caused by chain-state carry-over.** Bodies whose couplings never change
  (E, I_frozen) show ratios of 0.97–1.00.
- **Channel.** For A1 the saving sits in the injection-work channel: W_clamp is 47,020 for B
  given A against 62,310 from scratch, while W_param is flat (−5,103 against −4,484). The
  moved-off-init couplings (init_scale 0.5 was selected) cost less work per data injection.
  In C the saving is in W_param instead (−8,385 against −4,990) (`continual_extra_t2_stdout.txt`).
- **Rule 6b ("marginal dissipation for B below relearn-A").**
  - Against the frozen relearn proxy (the A′ segment), the ratio is 1.016 ± 0.252: not below.
    Per seed it is 1.035, 1.258, 0.755.
  - Against learning A from scratch, it is 0.705 ± 0.092: below, but only because of the generic
    saving above, which an unrelated task receives equally.
  - The rule's premise, a body that holds A while learning B, does not occur for any oscillator
    arm. **Rule 6 fails**, on retention (6a) first; the dissipation clause has no retention to
    credit.
- **Do not use ΔI per heat for this.**
  - An A-trained A1 starts B confidently wrong (−2.712 bits), so the information "gained" on B
    during segment B is 2.873 bits with A against 1.343 from scratch.
  - The endpoint is the same (B|B with A − B|B scratch = +0.020 ± 0.042).
  - The "marginal efficiency" ln2·ΔI/(Q/sample) is 4.7e-2 with A against 1.6e-2 from scratch.
    It rewards repairing damage done by A, not retention.
- **H's body goes thermally silent after segment A.** Q_B|A = 5 k_B against 1,903 from scratch.
  It carries no predictive information at any point, which is consistent with rule 7.
- **Instrument.** closure_rel is ≤ 2.6e-3 in every [DIAG] ledger run (frozen whole-run values are
  in `continual_frozen_analysis_stdout.txt`).

## 6. T3: in-distribution against held-out combinations

- **Blocks.** Coords {0,1,2} and {3,4,5}; the targets are coords 2 and 5, one per block.
- **Combos.** 12 of 16 are trained; the 4 held out are (0,2), (1,3), (2,0), (3,1).
- **Held-out** means the frozen test set (600 items). **In-dist** is **[DIAG]**: 600 fresh items
  from the training-combo world, rng SeedSequence([0,106]).
- **Block-local [DIAG]:** coord 2 is predicted from cues {0,1} only and coord 5 from {3,4} only.
  This was run on the arms whose predict accepts any mask. D and E are not run on it: their heads
  and readouts exist only for the fixed task mask.

**Exact Bayes references:**

| model | held-out, full cues | held-out, block-local | in-dist, full | in-dist, block-local |
|---|---|---|---|---|
| train-world (a perfect memory of the 12 training combos) | **−0.153** | 0.720 | 0.784 | 0.772 |
| factorised (all 16 combos equally likely) | 0.720 | 0.720 | 0.772 | 0.772 |
| held-out-world (knows the test combos) | 0.870 | 0.720 | −1.193 | 0.772 |

**Arms** (± is the seed sd). "Block − full" is paired over the same items.

| arm | held-out full (frozen) | in-dist full [DIAG] | held / in | held-out block-local | block − full, held-out (ise) | in-dist block-local |
|---|---|---|---|---|---|---|
| A1_onebody | −0.028 ± 0.047 | 0.183 ± 0.004 | −0.15 | 0.167 | +0.196 (0.010) | 0.147 |
| **A1_replica** | **0.000 ± 0.049** | 0.333 ± 0.039 | 0.00 | **0.330** | **+0.330 (0.017)** | 0.322 |
| B_precise | 0.010 ± 0.016 | (frozen val-in 0.379) | — | not run | — | — |
| C_gaussian_twin | 0.260 ± 0.008 | 0.396 ± 0.004 | 0.66 | 0.367 | +0.108 (0.005) | 0.381 |
| D_backprop | 0.318 ± 0.061 | 0.645 ± 0.010 | 0.49 | n/a | — | n/a |
| E_reservoir_pos | 0.427 ± 0.002 | 0.557 ± 0.001 | 0.77 | n/a | — | n/a |
| E_reservoir_signed | 0.411 ± 0.031 | 0.588 ± 0.007 | 0.70 | n/a | — | n/a |
| F_kv | 0.011 ± 0.000 | 0.728 ± 0.000 | 0.02 | 0.697 | +0.686 (0.032) | 0.749 |
| F_kv_m456 | 0.099 ± 0.000 | 0.670 ± 0.000 | 0.15 | 0.681 | +0.582 (0.025) | 0.714 |
| H_native_clr | −1.108 ± 0.882 | −1.093 ± 0.969 | — | −1.105 | +0.003 | −1.098 |
| G / I_frozen / I_shuffled | −1.981 / −0.489 / −0.240 | (frozen val-in −2.10 / −0.44 / −0.25) | — | not run | — | — |

- **The frozen in-distribution val agrees with the fresh in-dist test** within its item SE (about
  0.04–0.05). For example A1_replica val-in 0.309 against 0.333, and D 0.609 against 0.645. The
  selection bias on val is small.
- **Paired held-out differences against A1_replica** (frozen, seed sd / ise):
  D +0.319 (0.038 / 0.028), E_pos +0.427 (0.048 / 0.035), E_signed +0.412 (0.080 / 0.033),
  C +0.260 (0.058 / 0.027), F_kv +0.011 (0.049 / 0.031), F_kv_m456 +0.099, B_precise +0.011.

**Does anything compose?**

- **Under the preregistered full-cue test, partly.**
  - E_pos, E_signed, D and C keep 49–77 % of their in-distribution score on held-out combos, and
    reach 36–59 % of the factorised ceiling.
  - A1, B_precise and F_kv keep nothing (0.00–0.02 held/in).
- **The block-local intervention changes the reading.**
  - With the cross-block cues removed, A1_replica's held-out score equals its in-distribution
    score (0.330 against 0.322), and so do those of C and F.
  - Every learning arm tested holds within-block knowledge that transfers intact to unseen
    combinations.
  - The held-out loss with full cues is entirely the **cross-block binding** each arm learned
    from the 12 training combos (A1 −0.330, F −0.686, C −0.108).
  - This binding is the correct inference under the training distribution: the train-world Bayes
    model loses 0.873 bits in exactly this way (0.720 → −0.153).
- **So T3's held-out test measures an inductive bias toward factorisation, not the presence of
  composable parts.**
  - A1 and the KV store model the training joint faithfully, and so "fail".
  - D, E and C under-fit the cross-block dependence, and so "succeed".
  - A1's parts are weak (0.33 against a 0.77 block-local ceiling) but not non-compositional.
- **This reading is post-hoc and does not change the preregistered verdict below.**

## 7. Decision-rule readouts (T2, T3)

- **Rule 6 (continual): FAILS.**
  - 6a: A1 does not retain A, and its forgetting is not reliably below D's (−0.079, combined SE
    0.068; its retention fraction is below D's).
  - 6b: there is no retention to credit. The measured history saving in dissipation (B with A /
    scratch 0.718 ± 0.040) is content-free and shared by every coupling-learning arm.
- **Rule 4 (substrate value), read on T2 and T3 as preregistered: A1 loses.**
  - On T2 (A′, the contract endpoint): A1 0.130 against D 0.632, E 0.523 / 0.507, F 0.554,
    F_m456 0.485.
  - On retention: A1 r 0.135 against D 0.204, E 0.43 / 0.46, F 0.93 / 0.91.
  - On T3 held-out: A1 0.000 against D 0.318, E 0.427 / 0.411, F 0.011, F_m456 0.099. A1 ties F
    and loses to D and E.
  - The block-local diagnostic does not rescue rule 4. It is post-hoc, and under it F (0.697)
    beats A1 (0.330).
- **Rule 3 on T2:** B_precise ≈ A1_replica everywhere, so the estimator is not the bottleneck for
  forgetting.

## 8. Caveats

- **One world seed** (task seed 0) and 3 learner seeds. The item SEs cover test-item sampling
  only; the between-seed sd is reported separately and is often larger. A and B are single draws
  of 4 random prototypes each.
- **The diagnostics are post-hoc and exploratory.** They were run after the results were seen.
  - They reuse the frozen hyperparameters. A1's T2 hp (η 0.005, init 0.5) was selected for T2,
    so the "history saving" in heat is specific to init_scale 0.5 and was not tested at init 0.1.
  - Not run: B_precise in J1 (withA) and in T3 (cost), G and I_shuffled (tied controls), and the
    block-local test for D and E (not defined for their heads).
- **Heat numbers are medium entropy Q/T only** (ΔS_sys unmeasured) and are dominated by
  data-injection work (W_clamp ≈ Q). Per-segment Q is not "learning heat".
- **The A′ kept/revised split and the per-prototype tables** use item labels recovered by
  replaying the task RNG; the cue arrays were verified bit-identical first.

## 9. Files (all under `results/analysis/`)

- **Frozen-only analysis:** `continual_frozen_analysis.py` → `continual_frozen_numbers.json`,
  `continual_frozen_analysis_stdout.txt`.
- **[DIAG] T2** (EXPLORATORY/POST-HOC; 96 jobs, 4 workers, 627 s wall): `continual_diag_t2_scratch.py`
  → `continual_diag_t2.json`, `continual_diag_t2_items.npz`, `continual_diag_t2.log`.
- **[DIAG] T3** (EXPLORATORY/POST-HOC; 27 jobs, 4 workers, 395 s wall): `continual_diag_t3_indist.py`
  → `continual_diag_t3.json`, `continual_diag_t3_items.npz`, `continual_diag_t3.log`.
- **Combination and tables:** `continual_combine.py` → `continual_combined.json`,
  `continual_combine_stdout.txt`.
- **Channel split and retention fraction:** `continual_extra_t2.py` → `continual_extra_t2.json`,
  `continual_extra_t2_stdout.txt`.
- **Integrity:** `continual_frozen_hashes_before.sha256`, `continual_frozen_hashes_after.sha256`.
- **Frozen inputs** (read-only):
  - `results/stage1_main/stage1_T{2,3}_ts0_n3000_k4_s3_20260922_151526{.json,_items.npz}`
  - `results/stage1_kv_matched/stage1_T{2,3}_ts0_n3000_k4_s3_20260922_161312{.json,_items.npz}`
