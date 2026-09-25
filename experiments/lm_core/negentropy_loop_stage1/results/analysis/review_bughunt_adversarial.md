# Adversarial review of `bughunt.md` (EXPLORATORY / POST-HOC)

Everything here is exploratory and post hoc. VAL sets only; the test split was read only from the frozen
per-item npz files. Scripts, logs and JSON are in `results/analysis/review_bughunt/` (r1 to r5). All
scripts import `negloop` read-only, with bytecode off, at most 4 processes, each under 10 minutes of wall time.
Paths below are relative to `negentropy_loop/`.

## Bottom line

- **Confirmed: "no implementation defect".** Three pieces of evidence support it: the bit-exact
  reproduction, the tiny exact tracking at n_hid 1, and the preregistered B_precise, which is no
  better than A1 on T3 held-out.
- **Four supporting arguments do not hold as written:**
  - the T3 mechanism;
  - the d8 "near-exact is no better" argument;
  - the d7 "no PCD lag" null;
  - the precision of the paired tests.
- **One relevant frozen comparison is missing:** T1 A1 − B_precise.

## 0. What I confirmed (recomputed)

**Integrity.**
- `shasum -c results/prereg_hashes_stage1.txt` gives 18/18 OK.
- `results/analysis/frozen_snapshot_before.sha256` gives 64/64 OK.
- `find -newermt "2026-09-22 17:00"` over `negloop/`, `tests/`, `run_stage1.py`, `stage1_main/`,
  `stage1_kv_matched/` and `analysis/bughunt/` returns nothing.

**Reproduction.** The four `test_at_3000` values in `bughunt/d1_{T1,T2,T3}_sel.json` and
`d1_T3_C_sel.json` equal the frozen `per_seed[0].test.bits` exactly:
0.4337365591553273, 0.12617565479079867, 0.04690600506907796 and 0.2510061476177243.

**T2 selection** (`stage1_main/stage1_T2_*.json`, `arms.*.selection.candidates`). A1 was selected at
cand 1. Mean-of-4 val scores by candidate:

| | cand 1 | cand 21 | cand 39 | cand 50 |
|---|---|---|---|---|
| mean-of-4 val | −0.273 | −0.342 | −0.464 | −0.421 |

- A_after_B is −1.579 at cand 1 and −2.723 at cand 39.
- A′ val, A1: 0.108 / 0.239 / 0.259 / 0.096.
- A′ val, C: 0.321 / 0.352 / 0.397 / 0.398.
- C was also selected at cand 1. The bughunt's statements here are exact.

**Paired means** (r1, `stage1_main/*_items.npz`). These match the bughunt:
- A1−C: T3 −0.2600, T2 −0.1775, T1 +0.0341.
- A1−B: T3 −0.0106, T2 −0.0253.

**Tiny tracking** (`bughunt/d3_tiny_online_tT{1,3}.json`, `d4_tiny_T2_eta*.json`). Every number
quoted in bughunt §1a matches its JSON.

**Tiny capacity at 800 Adam steps, init 0** (r5). Reproduces the bughunt:
- n_hid 1: KL 0.7981, held-out −0.1196.
- n_hid 2: KL 0.5216, held-out −0.0768.

**Learning curve** (r3). My seed-0 rerun of the extended T3 curve reproduces `bughunt/d1_T3_sel.json`
exactly: held-out −0.01476 / 0.06722 / 0.16704 at n = 3000 / 6000 / 9000.

## 1. CORRECTION (most consequential): the T3 mechanism contradicts the bughunt's own learning curve

**The bughunt's claim** (§5, verdict):
- T3 "reflects maximum-likelihood fitting of the training distribution";
- the model "has learned the training world's cross-block exclusion" (7.7% equilibrium mass on held-out combos);
- the failure "would persist under exact gradients".

**What the checkpoints show** (r2, r3, r4; A1_replica, selected hp, training stream extended with
train-world samples):

| seed | n | in-dist val | held-out val | eq. mass on held-out combos |
|---|---|---|---|---|
| 0 | 3000 / 6000 / 9000 | 0.357 / 0.441 / 0.541 | −0.015 / 0.067 / **0.167** | 0.078 / 0.036 / 0.030 |
| 1 | 3000 / 6000 / 9000 | 0.290 / 0.422 / 0.429 | −0.052 / 0.104 / 0.048 | 0.079 / 0.078 / 0.030 |
| 2 | 3000 / 6000 / 9000 | 0.281 / 0.416 / 0.469 | −0.119 / −0.036 / 0.005 | 0.093 / 0.043 / 0.046 |

- **Mass and held-out bits move in opposite directions.** Between 3000 and 9000, held-out mass falls in
  all 3 seeds, to or below the data-labelling floor of 0.043 (r2). Over the same span held-out bits
  *rise* in all 3 seeds. The paired rises are +0.182 ± 0.031, +0.100 ± 0.047 and +0.125 ± 0.040
  (item SE); the mean is **+0.135 ± 0.024** (seed SE, r4).
- **The model moves away from the train-world fit.** The full-scale Bayes predictive of the train
  world scores **−0.119** on val_heldout (r2) and −0.153 on test (`bayes.test_train_world_lookup`,
  frozen T3 JSON). With more training, A1 moves further from this score, not toward it.
- **A1 is not at an ML fixed point at n = 3000.** Its true-gradient rms is 0.207–0.215
  (`d8_nearexact_T3_sel_s0.json`, `d2_T3_sel.json`), and its in-dist val is still rising (0.309 → 0.480, 3-seed mean).

**Consequences.**
- The exclusion statistic does not explain the held-out score. As an explanation of the frozen
  number it is not supported. The one within-seed exception is seed 1 from 6000 to 9000, where both
  mass and bits fall; so the relationship is not monotone either way.
- The tiny-world optimum result is the only support for "would persist". It uses n_vis 4 and one
  world, and it does not transfer to what full-scale A1 does with more data.
- **Seed choice in the bughunt.** "Held-out 0.167 at 9000" is the best of 3 seeds; the 3-seed mean is
  **0.073**. The gap to C does **not** close with 3× data. 3-seed held-out gap A1 − C:
  −0.339 (3000), −0.297 (6000), −0.309 (9000). C's 3-seed held-out is 0.277 → 0.382. The bughunt's
  single-seed comparison (0.167 vs 0.378) makes the gap look narrower than it is.

**What survives, at fixed n = 3000.** A more precise estimator fits the training world better but
does not compose better. Frozen `val_in_distribution` for B_precise vs A1 is 0.418 / 0.384 / 0.334 vs
0.357 / 0.290 / 0.281, a gain of **+0.070** in 3/3 seeds. On held-out test the gain is only +0.010.
Other frozen evidence the bughunt did not cite points the same way:
- F_kv reaches in-dist 0.717 (Bayes 0.745) but scores 0.011 on held-out.
- The train-world Bayes predictive scores −0.153 on held-out test.

A near-perfect fit of the training world does not compose. **The mechanism of A1's held-out deficit
against C is unidentified**, and it should be reported that way.

## 2. CORRECTION: wrong statistical unit in the paired tests

The bughunt averages the 3 seeds per item and uses SE = sd/√600. That captures test-item noise only.
Two other units matter here:
- **Learner seed.** Training variability. With 3 seeds, t has 2 df.
- **Generative cluster.** T3 test has only 4 held-out combos; T1 has 4 prototypes. I used a
  cluster-robust SE over the seed-averaged item differences, with test labels from
  `make_task(..., seed=0)`.

Results from r1 (`review_bughunt/r1_paired_units.json`):

| contrast | mean | SE items (bughunt) | SE seeds | per-seed | SE cluster (4) |
|---|---|---|---|---|---|
| T3 A1−B | −0.0106 | 0.0060 | **0.0362** (t = −0.29) | +0.055, −0.016, −0.070 | 0.0110 |
| T3 A1−C | −0.2600 | 0.0273 | 0.0332 | −0.204, −0.257, −0.319 | **0.0983** |
| T2 A1−B | −0.0253 | 0.0047 | 0.0014 | −0.024, −0.028, −0.024 | n/a |
| T2 A1−C | −0.1775 | 0.0186 | 0.0157 | −0.168, −0.208, −0.156 | n/a |
| T1 A1−C | +0.0341 | 0.0228 | 0.0229 | +0.070, +0.041, −0.008 | 0.0758 |

- **T3 A1−B.** "−0.011 ± 0.006" understates the uncertainty 6× at the seed level. The substantive
  reading, A1 ≈ B on held-out, gets *stronger*.
- **T3 A1−C.** The gap is concentrated in 2 of the 4 held-out combos. Per-combo gaps are −0.448,
  −0.085, −0.423 and −0.109. The evidence for "A1 fails to compose" therefore rests on 4 combos in one
  world; ±0.027 overstates how general the finding is.

## 3. CORRECTION: omitted frozen comparison, T1 A1 − B_precise

The bughunt's table shows "—" for T1 A1 − B_precise. Recomputed (r1): **−0.0632**. Per seed:
−0.065, −0.070, −0.055. The seed SE is 0.0043 (t = −14.6); the prototype-cluster SE is 0.029.

The preregistered near-exact reference (R = 256, 50 + 100-step windows; `negloop/learners/contrast.py`
`BPrecise`) beats A1 by 15% of A1's T1 score. The pattern across tasks:

| task | B_precise − A1 | seeds |
|---|---|---|
| T1 test | +0.063 | 3/3 |
| T2 test | +0.025 | 3/3 (≈14% of the T2 gap to C) |
| T3 in-dist val | +0.070 | 3/3 |
| T3 held-out test | +0.010 | not significant |

So "the gradient estimator is not what limits A1" holds **only for T3 held-out**. It is false for
T1 and for in-distribution fitting.

## 4. CORRECTION: the d8 "near-exact" learner cannot answer the question it is used for

`bughunt/d8_nearexact_*.json` compares a near-exact learner with A1:

| run | near-exact in-dist val | A1 in-dist val |
|---|---|---|
| T3 seed 0 | 0.201 | 0.357 |
| T3 seed 1 | 0.190 | 0.290 |

- **It fits the training world worse.** A learner that fits in-distribution much worse cannot show
  that exact gradients would not help held-out. It also changes the batch size to 10 and the step to η×10.
- **A small gradient here is not a better optimum.** "Closer to KL-stationary" rests on true-gradient
  rms 0.080 vs 0.207, but its in-dist fit is worse.
- **It disagrees with the preregistered reference.** d8 finds T1 0.337 vs 0.338; B_precise finds
  +0.063 on T1 (§3). B_precise, not d8, should be the reference.

## 5. CORRECTION: the d7 per-window lag test is underpowered

Numbers from `bughunt/d7_pcd_lag_perwindow_T3.json`:

| quantity | mean (rms) | SE (rms) |
|---|---|---|
| lag | 0.0157 | 0.0223 |
| true update | 0.0224 | 0.0479 |

- **The test cannot resolve the signal it is checking.** Its SE is as large as the mean update, and
  the mean update itself is not resolved. The lag point estimate is 70% of the update.
- **An unreported number points the other way.** The JSON gives `cos_mean_used_vs_mean_true` =
  **0.751**; the bughunt does not report it.
- **The per-window cosine is insensitive.** The quoted median per-window cosine of 0.975 compares two
  vectors that share the same clamped half. That half dominates each vector: per-window estimate rms
  is 0.532 against a mean of 0.215 (`d2_T3_sel.json`).
- **What d7 does establish.** It rules out lags of ≳ 3 SE ≈ 0.07, so d6's 0.11–0.28 is not
  reproduced and "d6 was an artifact" stands.
- **What it does not establish.** "No PCD bias is detectable" should read: no lag above about 0.07
  rms; lags comparable to the mean update are not excluded.
- **Better evidence exists.** B_precise has 8× the chains and 3× the window, yet gains nothing on
  T3 held-out. That is the stronger evidence that lag does not drive T3.

## 6. CORRECTION: the full-scale gradient-bias z-test is miscalibrated or shows bias

`bughunt/d2_{T3,T1}_sel.json` report `frac_abs_z_gt_3` = 0.067 (T3) and 0.079 (T1). An unbiased
estimator would give 0.0027 (25–30× less).

- `d2_mixing.py` computes z from the estimator's SE only and ignores the precise reference's own
  noise. The excess is therefore either estimator bias or reference noise.
- The summary's "small bias confined to hidden-unit bonds" was established only on tiny tT1 (5/30
  parameters). It was not checked at full scale.
- Cosine 0.9995 at a point where the gradient is large (rms 0.215) cannot detect a bias of rms 0.007.

## 7. CORRECTION (minor): the tiny "exact optimum" capacity table

r5 reran the fits with more Adam steps and a second init:

| n_hid | init | steps | KL | held-out |
|---|---|---|---|---|
| 1 | 0 | 800 → 2400 | 0.798 → 0.776 | −0.120 → −0.109 |
| 1 | 1 | 800 | 0.846 | −0.147 |
| 2 | 0 | 800 → 2400 | 0.522 → 0.512 | −0.077 → −0.079 |
| 2 | 1 | 800 | 0.522 | −0.076 |

- **"Exact optimum" is overstated.** KL is still falling at 800 steps. For n_hid 1 the result also
  depends on the init.
- **The qualitative result holds.** Held-out stays negative in every run (−0.076 to −0.147).
- **"Worse with more capacity" is not supported.** Held-out by n_hid is −0.098 / −0.120 / −0.077 /
  −0.190: n_hid 2 is the best, confirmed with 2 inits. Only the single-init n_hid 4 point is worse.
- **n_hid 2 and 4 are not A1's family.** They are the RBM subfamily, with hidden-hidden bonds pinned
  to 0 (`d3_tiny.py` `adam_fit`).

## 8. Wording

- **"Factorized-world fits compose" / "the family composes when shown the combos."** The factorized
  training data contains the held-out combos (4 of 16), so this is a **capacity** check (held-out
  0.280, `d1_T3_fact.json`), not composition.
- **"E always chose include_input=True."** 3 of the 4 drawn E candidates had it, so the draw did most
  of the choosing (`stage1_main/*.json`).

## Revised verdict

| claim | status |
|---|---|
| No implementation defect in A1 (gradient, update, predict, hidden indexing) | **CONFIRMED** |
| T2: the selection rule picks the slowest learner; A1 < C at every candidate | **CONFIRMED** |
| Estimator not limiting | CONFIRMED for T3 held-out only; **REFUTED** for T1 (−0.063) and T3 in-dist (−0.070); small for T2 (−0.025) |
| T3 = ML fitting of the train distribution, would persist under exact gradients | **NOT SUPPORTED** at full scale: held-out rises +0.135 ± 0.024 with 3× data while held-out mass falls; mechanism open |
| "No PCD lag" (d7) | overstated: test resolution ≈ size of the mean update; cos(mean used, mean true) = 0.751 |
| Paired SEs ±0.006 (T3 A1−B), ±0.027 (T3 A1−C) | wrong unit: seed SE 0.036; combo-cluster SE 0.098 |

**Caveats.**
- One world seed.
- The r3 curves use 3 learner seeds (C: 1 bughunt seed plus 2 new).
- val_heldout covers the same 4 held-out combos as test.
- r5 covers n_hid 1 and 2 only.
