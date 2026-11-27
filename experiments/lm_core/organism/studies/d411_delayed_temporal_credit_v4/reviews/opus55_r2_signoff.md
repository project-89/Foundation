# Round-2 sign-off: `d411_delayed_temporal_credit_v4` (`LM-TEMPORAL-CREDIT`)

**Scope.** I checked the addendum against all five Round-1 §7 items and the dev-sweep script. I recomputed every new number I could from the diagnostics JSON. Three limits apply:
- **No disk access.** This session has no file or shell tools, so I could not rehash anything. For the hashes, I checked only that the shasum output you pasted agrees with the manifest inside the diagnostics JSON.
- **One unsourced figure.** The addendum cites "zero-shot `Q_SR_reval` = 1.0000 on 20/20" to the diagnostics JSON, but that file has no such field. I could not verify it (finding n4).
- **No edits.** Plan mode is on, so I changed no files.

## Verdicts

| Record | Round-2 verdict |
|---|---|
| `TEMPORAL-1` | **SIGN-OFF PASS** |
| `TEMPORAL-2` | **SIGN-OFF PASS** |
| `TEMPORAL-3` | **SIGN-OFF PASS** |
| Overall v4 Stage 0 closure | **SIGN-OFF PASS**: no rerun, no new seeds, no Round 3 |

**Terms of the sign-off.**
- It covers the calibrated claim in §7 below. It does not cover the addendum's §3.2 lean toward entrenchment, or the unsourced `Q_SR_reval` figure.
- The six errata in §6 are wording and citation fixes to the unlocked addendum. They don't change any verdict, and they can go in without another review.
- Immutability rests on the shasum output you supplied (see §3).

## 1. Round-1 §7 items

| Item | Addendum | Status |
|---|---|---|
| 1. M1 | §1 retracts the claim outright, gives the S10/S11 numbers correctly, adds an 11-row `lr_eff` table and states the scope boundary | **Met.** Wording fix n1 |
| 2. M2 | §2 recasts TC5 as distillation against a comparator that fails by construction, anchors M_SR necessity on S28, and adds the 0.50 floor test with per-seed tiers including 650 and 652 | **Met.** Wording fix n2 |
| 3. M3 | §3 says reward-free transition learning holds by construction and names the ceiling as untested | **Met.** n3 (interpretive lean) and n4 (unsourced figure) |
| 4. T1 clarification | §4 states the parity-branch sentence as requested ("quadratic-ratio branch invoked 0/320 times") and gives a 4×80 per-action table labelled post hoc | **Met.** Wording fix n5 |
| 5. Disclosures | §5 covers m5, m7, m9, m10 and m11, plus m1–m4, m6, m8, m12 and m13 | **Met.** Trivial fix n6 |

## 2. Arithmetic I recomputed (all of it reproduces)

**`lr_eff`.** All 11 rows equal 0.02·γ_e^Δ·κ. For example:
- 0.02·0.8³² = 1.5846e-5
- 0.02·0.9³² = 6.867e-4
- 0.02·0.8⁶ = 5.243e-3
- 0.02·0.8⁴·0.25 = 2.048e-3

S10 = 0.8220 − 0.2968 = 0.5252. S11 = 0.84775 − 0.8275 = +0.020.

**EP_SR post − 0.50, from the per-seed rows.**
- EP_SR post sums to 17.995 (mean 0.89975, the same as Round 1).
- The shifted values sum to 7.995 → mean 0.39975, SD 0.16770, SE 0.037498, t = 10.66.
- t-CI [0.3213, 0.4782].
- Exact p: there is one exact zero (650) and the smallest positive value is +0.015 (652). Only the all-positive and all-negative sign patterns reach the observed |sum|, so p = 2/2¹⁹ = 3.815e-6. The exact sign test gives the same value.
- Wilcoxon, normal approximation with tie correction: variance 617.5 − 23.125, z = −3.897, p = 9.75e-5.
- Median 0.4975, Q25 0.25, Q75 0.5. Seed tiers 14/4/2 match.

**S28, recomputed from `perm_post_new_viable`.**
- PermutedM sums to 5.88 (mean 0.294).
- SR − PermutedM is positive on all 20 seeds (minimum 0.245, seed 647).
- Mean 0.60575, SD 0.2025, CI [0.5110, 0.7005].

**Spearman ρ(visits, post).** Average-rank ties give Σdxdy = −312.75, Σdx² = 656, Σdy² = 572.5. That gives ρ = −0.5103, t(18) = −2.52, p = 0.0215.

**Cohort figures.**
- Mean `sr_h1_viable` = 0.93475, which equals 1 − 0.06525 and matches Round 1's internal check. LaggedCritic = 0.528.
- Visit medians 5.5 and 14. Six seeds sit below 0.99.
- 0.9995⁴⁰⁰ = 0.8187. The TD_noSR drift is 0.00825.
- Dev MF_Q mean 0.008; dev PermutedM mean 0.214.

**TEMPORAL-1 table.**
- Every cell matches the JSON, and 4×80 = 320.
- Max `rel_001` is 2.31e-5, so either form of the fallback condition is met with more than 40× margin.
- Supporting point for the floor reading: the ratio of maxima `max_rel_004/max_rel_002` is 4.03, 3.89, 3.78 and 3.95. The worst-error actions scale closest to β² (the maxima may come from different actions).

## 3. SHA-256

- All 14 files agree between your shasum output and the manifest in `full_artifact_sha256_manifest`. The addendum's in-text hash for `dev_sweep_d411_v4.py` matches too.
- That manifest was written after Round 1, so agreeing with it doesn't by itself prove the bytes are the same as in Round 1. Round 1 didn't quote the digests.
- To close this for good:
  - Check the fresh digests against the copy in `provenance_check.log`, whose own hash is unchanged.
  - Confirm that `results.prereg_lock_sha256` equals `60301fd3…` and that the dev JSON's `engine_code_sha256` equals `120bfcc3…` and `eaf206cf…`.
  - Commit the study directory. That also fixes m1 from this point on.

## 4. `dev_sweep_d411_v4.py`

**No blocking issues.** The points that matter hold:
- It touches only seeds 101–105.
- Each tuned arm gets 9 configs and the same selection objective. The controls inherit EP_Elig's config.
- Selection uses Δ = 4 only, so no horizon condition was tuned.
- The dev revaluation runs after selection and never feeds the selection score.
- Single-threaded settings are applied before numpy is imported. It uses `_require` and has no bare `assert`.
- The MF_Q critic is read from the EP_SR run's own state (`w_mf_q`), so MF_Q and SR share body and experience. That is fair, and M2 still stands.

Minor findings:
- **d1. No hash of its own.** The script doesn't embed its own SHA in the dev JSON (m2, already disclosed). The post-hoc manifest proves what the file hashes to now, not that this file produced that JSON.
- **d2. No overwrite guard.** The script rewrites `dev_sweep_d411_v4.json` unconditionally. Only the lock-hash check would catch a rerun after lock.
- **d3. EP_Elig's lr is at the edge of its grid.** It selected lr = 0.020 (inferred from `lr_eff` at Δ = 0), the lowest value in {0.020, 0.030, 0.045}, so its optimum may lie lower.
  - This changes nothing for TC1, TC2 or TC4, because the controls inherit the same config.
  - It could make S9 slightly understate EP relative to BPTT.
  - γ_e = 0.80 sat in the middle of its grid.
- **d4. Tie-breaking is undocumented.** `max()` resolves ties by grid order, lowest lr first.
- **d5. Runtime estimate is wrong.** The docstring promises "~35–55 min", but the run took 3854.95 s = 64.2 min. This is the same class of issue as m3.

## 5. New Round-2 findings (all minor)

| ID | Rung | Finding |
|---|---|---|
| n1 | T2 | **"Single monotone function" is too strong, and so is "zero accuracy loss".** <br>• There are three inversions: 2.05e-3→4.10e-3 (−0.0055), 5.24e-3→8.19e-3 (−0.0038) and 8.19e-3→1.28e-2 (−0.018). Each is under 1 SE (about 0.025). <br>• Collapse onto one curve is tested directly at only two matched pairs: S5, and Δ = 0 against Δ = 32 with γ_e = 1.0 (+0.0003). <br>• The collapse is expected by construction once the trace is commit-gated. What the data actually shows is that no Δ-dependent effect leaks in through the implementation. <br>• "Costs nothing" started in my Round-1 text, so the error is mine. |
| n2 | T3 | **"Norm-matched" overstates the match.** <br>• The update norms are 0.02625 and 0.02228, a ratio of 0.85. Call them "comparable". <br>• The 15% norm gap can't explain the result: from the same start body, PermutedM moves +0.229 while EP_SR moves +0.835. <br>• S28's +0.606 includes PermutedM finishing 0.206 *below* the cue-blind floor. EP_SR's margin above the floor is +0.400. Report both numbers. |
| n3 | T3 | **The §3.2 "pointing toward entrenchment" lean goes beyond the data.** <br>• ρ = −0.51 argues against coverage as the cause. It does not point to entrenchment. <br>• The only entrenchment proxy in the file, pre-flip old-viable rate, is 0.944 in the 6 stalled seeds against 0.931 in the other 14. <br>• A more peaked body would visit off-policy pairs less, which would, if anything, predict the opposite sign. <br>• This is also one unadjusted post-hoc look at heavily tied data. Suggested wording: "coverage disfavoured; cause unknown." |
| n4 | T3 | **Unsourced figure.** The addendum cites "zero-shot `Q_SR_reval` = 1.0000 on 20/20" to the diagnostics JSON, which doesn't contain it. Either cite the field in `results_d411_v4.json` or drop the sentence. |
| n5 | T1 | **The ratio prose is overstated.** <br>• "Clusters tightly near 3.8–4.0" doesn't fit: W_trained direct cost has median 3.42, IQR [2.72, 3.79], and only 37/80 actions in [3.5, 4.5]. <br>• "Below the 1e-4 floor" should read "below the 1e-4 branch threshold"; the floor is about 1e-6. <br>• Quote the locked parity rule word for word. Round 1 recorded the fallback as rel(0.001) ≤ 1e-3, while the addendum states cos(0.001) ≥ 0.9999. Both are met, so this is about accuracy of the record only. |
| n6 | all | **Small m13 wording error.** m13 says both arms "selected" γ_e = 0.80. EP_SR's value was fixed in the dev grid, not selected. |

## 6. Errata to append

Add a dated "Round-2 errata" section to `ADDENDUM_v4_round1_2026-11-27.md` that fixes n1–n6, then re-record the addendum's hash. No other file changes.

## 7. Calibrated claim (justified by the v4 record + addendum)

> **LM-TEMPORAL-CREDIT, v4 Stage 0.** This rests on 20 fresh seeds (641–660). The system is a hybrid: a reciprocal Kuramoto body W, plus a digital per-bond eligibility trace, SR critic and controller. The harness supplies three inputs: `g_commit`, the Hop-2 timing signal and the offline replay stream.
>
> **TEMPORAL-1.** The centered EP estimate matches central finite differences of both the direct cost and the Boltzmann score on all 320 action-checks, on both the random and the trained body. Relative error at β = 0.002 is at most 8.7e-5, and cosine is at least 1 − 2.5e-10. It was confirmed through the pre-registered parity branch; the quadratic-ratio branch was used 0/320 times. The near-β² error scaling is descriptive and post hoc.
>
> **TEMPORAL-2.** Forward-in-time, bond-local, commit-gated discounted REINFORCE, computed through the EP identity, learns delayed cue→action credit across distractor-filled delays.
> - Against controls that receive no causally aligned signal, TC1/TC2/TC4 = +0.594/+0.592/+0.549 on 20/20 seeds, Holm p = 9.5e-6 (5 × the exact floor 2/2²⁰).
> - Delay acts purely as learning-rate attenuation. Accuracy follows one saturating curve in `lr_eff = lr·γ_e^Δ·κ` within seed noise, as the commit-gated trace implies.
> - At matched `lr_eff` there is no detectable cost from delay or distractors: S5 = −0.001, 95% CI [−0.034, +0.032]. Equivalence was not tested.
> - Because the trace is a digital buffer, this does not test whether the oscillator substrate holds memory.
> - Single-seed values are sensitive to the settling step at about ±0.125.
>
> **TEMPORAL-3.** Two-hop delayed credit is learned (TC3 = +0.680), and plain EP_Elig learns it equally well (S15 not significant). Under fixed reward, SR acts only as a baseline, so it adds no expected benefit and none was seen.
> - After a Hop-2-only reward flip, offline SR-guided EP distillation rewires the body's Hop-1 policy.
> - Learned transition alignment in M_SR is necessary for this. Against a permuted M of comparable update norm: +0.606, 95% CI [+0.511, +0.701], 20/20 seeds, BH q = 3.2e-6.
> - The revalued policy exceeds the 0.50 cue-blind floor (post hoc, unadjusted): +0.400, 95% CI [+0.321, +0.478], 19/19 non-tied seeds, exact p = 3.8e-6. Revaluation is complete on 14/20 seeds, reaches 3 of 4 cues on 4/20, and stays at the cue-blind level on 2/20 (650, 652).
> - TC5 (+0.854 against EP_MF_Q) is a comparison with a comparator that fails by protocol construction, so it does not by itself show that M_SR is needed.
> - Reward-free transition learning holds by construction.
> - Why EP_SR stalls on 6/20 seeds is unexplained: it reaches 0.900, against LaggedCritic's 1.000 from a near-random start. Coverage does not predict the stall, and entrenchment is untested.

For the next design, Round-1 §8 still stands. Two additions: log the pre-flip logit margin per cue so entrenchment can be tested directly, and vary the 400-step consolidation budget as a pre-registered factor.

Nothing was written to disk. If you want this filed as `reviews/opus55_r2_review.md`, exit plan mode and I'll save it.
