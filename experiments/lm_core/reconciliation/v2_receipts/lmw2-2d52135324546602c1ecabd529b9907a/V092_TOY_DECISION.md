# Decision: NURSERY_V092_PHYSICAL_CONSISTENCY (Work lmw2-2d521353, Candidate 24b8232f)

Actor: fresh-lm-core-evidence-adjudicator. Claim `nursery-organism-v092`, rung 0. Lineage: v0.9.1 Decision d1524249.

**Disposition: complete. Credit effect: grant, narrowed.** The PRIMARY passed as registered and is credited, but only as a floor test plus a mean non-inferiority test. Review PASS (b234fb1d, no P1); all P2 and P3 punches applied.

## Credited statement (verbatim)

> Rung 0 development evidence, v0.9.2 organism, W1 seeds 41-45 only. PRIMARY passed as registered: G2 >= 0.75 on 5/5 (0.924/0.917/0.875/0.750/0.889; the 0.750 is exactly 108/144, a one-trial margin: floor met, not robust) and mean G2 -0.068 vs twin-rule (0.10 mean non-inferiority; trails the twin on 5/5, ~2x its error). Drives body-measured; plasticity a digital closed form, rule table learner-held; wake guidance inert. Lower than v0.9.1 on 4/5 seeds; A24 0.50, R4-R6 fail, no memory claim; R2 5/5 memorizer-carried. Algorithmic; physical measurement not shown necessary.

## Verified here (no rerun)

Review report sha and the four artifact sha256s match the published objects and the Candidate inventory. From `analysis.json` I recomputed G2 counts 133/132/126/108/128 of 144; diffs vs twin-rule -0.021/-0.014/-0.076/-0.160/-0.069 (mean -0.068, seed SE 0.026, slack 0.032); vs v0.9.1 -0.028/-0.021/-0.028/-0.146/+0.319. The Review's reruns are accepted.

## Tokens

| Token | Result | Status | Reason |
|---|---|---|---|
| PRIMARY | pass | **credited, narrowed** | both legs |
| ROBUST_G2 | 5/5, min 0.750 | credited as "floor met"; name **not citable** | P2-1 |
| PARITY_G2_TWIN_RULE / _L1 | -0.068 / -0.068 | credited, mean non-inferiority only | P2-5; l1 lambda dev-tuned |
| PARITY_G1_TWIN_RULE | -0.004 | credited (mean) | G1 0.996 |
| GEN_G1 / GEN_G2 | 5/5 / 5/5 | credited | KV, reservoir, MLP also reach G1: no digital G1 claim |
| RULE_ORGAN_EFFECT_G2 | 5/5, +0.41 | credited | same memorizer; no-rule G2 0.458 |
| CONSOLIDATION_EFFICACY_G2 | 5/5 | credited, relative only | compound control (P3-2) |
| BEATS_EQUAL_STORAGE_G1 | 5/5 | credited vs KV only | "equal" inaccurate (P3-1) |
| BEATS_EQUAL_STORAGE_G2 | 5/5 | **not credited** | rivals split-floored at 0.00-0.02 |
| NO_MEMORY_REGRESSION | 5/5 | credited, bandit A vs no-rule only | A12 half vacuous (P2-6) |
| R2 | 5/5 | credited, narrowed | 6-cue bandit carried by the unchanged v0.9 memorizer (no-rule A 0.913); A12 R2 4/5, A24 R2 0/5 |
| R4 / R5 / R6 | 3/5 / 0/5 / 0/5 | not credited | rungs need all seeds |
| ARCHIVE_DISCONNECTED | all seeds | not credited | by construction (v0.9.x precedent) |
| GEN_G2_BEATS_DIGITAL (raw arms) | true | **not citable** | unguarded W1 token |

## Narrowings by Review punch

- **P2-1.** Seed 44 sits on the floor by one trial (107/144 fails). Re-drawn evaluation passes about 63% (mean 0.762); replay-noise re-sleeps pass 9/10. The other four seeds clear by 18-25 trials. Cite "G2 >= 0.75 on 5/5, minimum exactly at the floor".
- **P2-2.** v0.9.2 is lower than v0.9.1 on 4/5 seeds (-0.021 to -0.146). The mean advantage (0.871 vs 0.851) is seed 45 alone, where v0.9.1 fails (0.569). v0.9.1 fails the floor on 2/10 registered seeds, so a 5/5 pass by chance is about 0.33. Observed: one earlier failure not repeated (n=1).
- **P2-3.** Disabling rule-guided wake is bit-identical on seed 44 (798/798 post-sleep episodes familiar) and moves one episode on seed 43. D22's "proposed on 83%" only means T_rule exists. Credit goes to the bundle of online prototypes, reliability weights and the coherence-gated rule; no ablation separates them. PREREG change 4 is not supported as a mechanism.
- **P2-4.** "Physical" covers the body-measured drives only. `cgp_organ` is a digital closed form (count-based weights, K-average, global max-rescale); T_rule is learner-held and rebuilt each sleep. Literal and body drives agree (R 0.998); one dev seed gives G2 0.882 literal vs 0.910 body. Necessity is not shown; no substrate claim. The PREREG line "No digital pass computes the organ values" is not supported.
- **P2-5.** Trails twin-rule and twin-l1 on 5/5 seeds (-0.014 to -0.160); seed 44 alone exceeds the margin. Not equivalence.
- **P2-6.** A24 0.50 vs twin-cls 0.89; B 0.70; R4-R6 fail; A12 equals no-rule on every seed. No memory, capacity or retention claim.
- **P3-1.** Budget counts 264 B per prototype; actual 640 B plus unbounded `P_mem` (~98 KB). Tokens insensitive (KV flat at G1 0.59 for 455-5000 entries).
- **P3-2.** Random-replay also scrambles dense replay (G1 0.27): replay content matters; CGP and body drive are not isolated.
- **P3-3.** Stale GEN_G2_BEATS_DIGITAL in raw `arms`; no seed assertion.
- **P3-4.** Smoke and the "0.931 vs 0.938" check are unarchived, so "none of 41-45 used" is unverifiable.

## Priors against outcomes

Every stated direction held (PRIMARY 0.55, ROBUST 0.70, PARITY_RULE 0.75, R4-R6 <0.10 and the rest); Brier about 0.062 over 15 items (R4-R6 at 0.05). Weak or wrong in substance (NO_MEMORY 0.70 passed partly vacuously):
- **Parity basis.** Dev mean -0.03; registered -0.068 (slack 0.032, 1.2 SE).
- **Robustness basis.** Dev min 0.854, mean 0.904; registered min 0.750, mean 0.871.
- **R2 (0.50).** Under-predicted, but not a v0.9.2 effect.
- **RULE_ORGAN_EFFECT (0.75).** The registered no-rule base (0.458) was far below dev (0.61-0.68), inflating the effect.
- **Mechanism text.** Change 4 (wake) and "no digital pass" were wrong.

## What the PREREG did not anticipate

1. The floor test was decided by one trial; nothing could separate a floor pass from a robust one.
2. The paired v0.9.1 arm was meant as a robustness comparison but no token used it; it shows a trade, not a gain.
3. The weakest seed (44) shows a v0.9.1-type failure: a thin rule organ (33/64 ideal entries, 30 off-support, 2.8% of test trials reach the dense system).
4. The candidate has about twice the twins' error, concentrated on seed 44.
5. A component described as operative (wake) did nothing.

## Citable summary

On fresh seeds 41-45 in W1 the v0.9.2 organism passed its PRIMARY as registered: held-out G2 >= 0.75 on all five seeds (0.924, 0.917, 0.875, 0.750, 0.889; mean 0.871), the minimum exactly at the floor (108/144), and mean G2 0.068 below the digital rule twin, inside the 0.10 margin. It trails both twins on every seed with about twice their error, so this is a floor and a mean non-inferiority result, not robustness, equivalence or a gain over v0.9.1 (lower on 4/5 seeds, better only on seed 45). G1 is 0.996; the rule organ adds +0.41 G2 over the same memorizer. The rule table comes from body-measured prototype-replay drives through a digital closed-form coherence-gated rule; wake guidance is inert and physical measurement is not shown necessary. Memory is weak (A24 0.50), R4-R6 fail, R2 is memorizer-carried. Rung 0, this organism, W1's codes and splits, design selected on dev seeds. Later dev-branch probes are outside this Work: an untested direction only.
