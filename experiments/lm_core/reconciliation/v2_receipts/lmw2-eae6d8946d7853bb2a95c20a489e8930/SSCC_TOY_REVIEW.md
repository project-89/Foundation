# SSCC independent software review: LM_SSC_CONTROLS_SPECIFICITY (lmw2-eae6d894, cand 537cb7cd)

**Verdict: PASS** (token SSC_SPECIFIC reproduced; interpretation must be kept narrow; three punches, no fatal).

## Verified
- Custody: checkout clean at a07b3ade. analyze_controls.py reproduces analysis.json byte-for-byte, and its stdout hash equals the receipt stdout sha (ea035546..., 339 bytes). ssc_controls.py, analyze_controls.py and PREREG_CONTROLS.md are unchanged since the freeze commit 4fbaaaa6.
- Independent rerun under the pinned interpreter: `ssc_controls.py --seeds 2 --bodies flat-herm` (4 arms) matches all 4 rows in controls.json exactly (rows are fully deterministic).
- Arithmetic recomputed from controls.json: S1 6/6 bodies at 5/5 seeds; S2 6/6 at 5/5; S3 0/6 (wins 0-2/5). Token SSC_SPECIFIC follows the frozen table. Spearman values match (all 0.69, native 0.47, wrongmap 0.02, hebb -0.10). The PREREG expectation (GENERAL ~0.5, SPECIFIC ~0.4) was missed on the high side, not hidden.
- Design: all arms share the same initial organism (pre values identical across arms, checked), the same rng_seed role index, the same episode order (rng [seed,7]) and the same SSC common-random-number stream (seed,61); frozen dSSC is exactly 0. The wrongmap vs native contrast therefore differs only in the training rule. rule' = rule+1 mod 4 is a true permutation, and both arms are evaluated on both rules.

## Findings
1. **S1 is largely a relabeling and zero-sum consequence, not an independent result (P2).** With 4 outcomes, gap_k = (4/3)(Ebar_c - E(c,rule_k(c))), so SSC over the four cyclic shifts of the rule sums to exactly 0 at fixed energies. "wrongmap raises SSC_wrong" is native-EP-on-a-relabeled-world (magnitudes match: native dSSC_true +10.2, wrongmap dSSC_wrong +11.4, flat-herm). "dSSC_true < 0" is then close to forced (the true rule is one of three remaining shifts absorbing -11). The test never compares the true rule against the other two shifts (+2, +3) as null rules. Hence S1+S2 show "SSC reads whatever rule is supplied, relative to the stored mapping", which is close to its definition. They do not show a nontrivial specificity beyond that. A one-sided asymmetry is visible: true falls only -2 to -5 versus +10 to +19 for wrong.
2. **S3 failure is uninterpretable as a property of SSC (P2).** The Hebbian arm is weak and unstable. eta_h = 0.01 is 5x below the EP eta (0.05) and was the only rate tried (not tuned, disclosed). Accuracy gain is only +0.07 to +0.11 (EP +0.4 to +0.6). On flat bodies dSSC is about ±0.3 (SSC is essentially unmoved, so the test is under-powered, not negative). On dense/modular bodies dSSC swings ±15 to ±50 with seed-dependent sign, larger than EP's, and uncorrelated with accuracy. That is a noisy-learner signature, and a different rate or normalization could flip S3 either way. Statement supportable: "this particular Hebbian learner did not produce consistent SSC direction". Not supportable: "SSC is EP-specific" or "SSC is not learner-general". Weaker variants of S3 (true>frozen only) give 0-4/5, also not clean.
3. **Spearman is pooled across arms (P3).** The all-runs 0.69 is driven by between-arm structure (native vs wrongmap vs frozen), and wrongmap within-arm is 0.02. Descriptive only; do not cite it as SSC tracking capability. The frozen arm dSSC is 0 by construction (CRN), so the S3 "vs frozen" baseline is trivial (compares to 0).
4. Minor: single wrong permutation (+1 shift) only; flat bodies have SSC_pre = 0.00 exactly; dev used seed 1 of two bodies (disclosed, included in registered 5 seeds); S1/S2 thresholds (>=4/5 seeds, 2/3 bodies) are met at 100% with huge margins, so thresholds are not the weak point.

## Attack outcomes
1 CUSTODY_REPRODUCIBILITY: resisted. 2 VERDICT_ARITHMETIC: resisted. 3 CONTROL_VALIDITY: wrongmap/native fairness resisted; Hebbian fairness exploited (weak, untuned, unstable learner). 4 SPECIFICITY_INTERPRETATION: exploited partially (zero-sum/relabeling symmetry makes S1 near-tautological given S2; no other-shift null). 5 SCOPE: resisted if ceiling respected.

## What the evidence supports
Within the 6 v0.3 bodies, set A, 5 seeds: for EP learners SSC rises when EP stores the evaluated rule and falls/rises correspondingly for a different consistent rule, i.e. SSC is a readout relative to which mapping the couplings store. This only partly lifts P2-1: the "consistent-wrong-mapping" half is addressed (with the caveat in finding 1); the "non-EP learner" half is NOT lifted: one weak Hebbian learner gave an inconclusive S3 failure.

## What it does not support
Learner-generality or EP-specificity of SSC; SSC as capability, causation or intelligence; any LMHYP-0031 test; any canon change (manifest ceiling max_rung 0).
