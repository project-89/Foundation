# Decision: NURSERY_V010_GATE_RUNGS_R4_R5_R6 (Work lmw2-4f692e30, Candidate 6dc0907f)

Actor: fresh-lm-core-evidence-adjudicator. Claim `nursery-organism-v010`, rung 0. Lineage: v0.9.2 Decision 3673ac70 (R4-R6 failed).

**Disposition: complete. Credit effect: grant, narrowed.** PRIMARY (R4 and R5 and R6, 5/5 on seeds 51-55) passed as registered and is credited, but only as a thin, mean-based pass at the one registered evaluation draw. Review PASS (624f9f00, no P1); all P2 and P3 punches applied.

## Credited statement (verbatim)

> Rung 0 development evidence, v0.10 organism, W1 seeds 51-55, one registered evaluation draw. PRIMARY (R4, R5, R6 each 5/5) passed as registered, thinly: R4 seed 54 retention 122/144, 0-trial margin; R5 'others' is an 11-cue mean (seed 52 0.091, over 0.10 on 4/4 re-drawn evaluations; cues lost on seeds 52, 55); R6 needs the read-time hop. alpha=1 ablation also passes R5/R6; the gate buys G2 +0.119, retention +0.175. Restore is organism-only, no process restart. Learner-side digital machinery; no capability, growth or substrate claim.

## Verified here (no rerun)

The five artifact sha256s equal the Candidate inventory; the Review report sha equals the published object. I recomputed every rung, token and margin from `analysis.json`; all match the Review, whose reruns I accept.

## Tokens

| Token | Result | Status | Reason |
|---|---|---|---|
| PRIMARY | 5/5 each | **credited, narrowed** | one draw |
| R4 | 5/5; A kept 0.802-0.981 | credited, narrowed | seed 54 0-trial margin; P2-2 |
| R5 | 5/5; new 0.958-1.0 | credited, narrowed | targeted rule only; P2-1, P2-3, P2-4 |
| R6 | 5/5; chain 0.74-0.98 vs <=0.34 | credited, narrowed | hop-dependent; P2-3 |
| R2_ALL | 5/5 | credited | control margins >= 0.52; A24 R2 2/5 (descriptive) |
| ROBUST_G2 | 5/5, min 0.833 (120/144) | credited as floor met, 12-trial slack | G2 never re-drawn |
| G2_NONINFERIOR_V092 | -0.003 | credited (mean) | seeds -0.049..+0.028; trails twin-rule 5/5 (mean -0.067) |
| GEN_G1 / GEN_G2 | 5/5 / 5/5 | credited | twin-rule is higher (G1 1.00, G2 0.94): no digital claim |
| EVIDENCE_GATE_PROTECTS_G2 | +0.119 | credited vs alpha=1 only | seed 53 diff 0.0 |
| EVIDENCE_GATE_PROTECTS_RETENTION | +0.175 | credited vs alpha=1 only | seed 55 -0.066; added post-D53 |
| R5/R6 caused by gate, CUSUM or Lean | - | **not credited** | alpha=1 passes both 5/5 |
| unchanged relations preserved | - | not credited | P2-1 |
| retention over real restart | - | not credited | P2-4 |
| robust R4/R5 margin | - | not credited | seeds 52, 54 |
| Gate R1, R3, R7; A24 capacity | - | not run / not credited | A24 0.57-0.72 |
| EvidenceGated*.lean | - | **not citable** | dev, not imported |
| GEN_G2_BEATS_DIGITAL | - | not citable | unguarded W1 token |

## Narrowings by Review punch

- **P2-1.** R5 "others" is a registered-draw mean over 11 cues. Seed 52 passes only there (4 re-draws 0.102-0.121). Unchanged relations were damaged: seed 52 cue 3 20 to 5/24; seed 55 cue 1 24 to 15/24. No preservation claim.
- **P2-2.** R4 "met at the registered draw", no margin. Seed 54: 122/144 (121 fails); 1 of 4 re-draws fails. A false reopen erased a stimulus (24 to 3/24); the alpha = 0.01 window bound fails under a non-stationary mix. 5/5 bounds the per-seed failure rate only at <= 45% (95%).
- **P2-3.** R5 and R6 are not attributed to the gate, CUSUM or Lean. The alpha=1 ablation passes both; v0.9.2 fails R6 0/5. R6 needs the hop (seed 55 hop-off 0.33). No hop, merge, elimination or familiar-read ablation exists: a bundle effect. The ablation tests "no accumulation", not CUSUM vs fixed k.
- **P2-4.** Restore covers organism C/T/rng; learner tables stay in-process: not a restart. R5 never sleeps after revision; later sleep degraded other cues on some seeds.
- **P3-1 to P3-5.** Derived thresholds embed W1 constants (kappa 4, 2/3, D 16). Laplace eps has no theorem; gate fires in stable worlds (G2 reopens 0/0/1/0/2). Storage/ledger stale (KV "equal bytes" is not equal; ledger omits merge, elimination, familiar read). The manifest omits the retention token; protection is not uniform. The R5 frozen control is untrained. One machine.

## Gate earned sentences (GATE_SCOPED_v0.md)

Neither may be used. Sentence 1 needs R1-R4: R1 and R3 (delay plus kill-and-restart) were not run, and R4 has no restart and a zero margin. Sentence 2 ("capable of cumulative growth") is a capability claim the ceiling excludes; R5 shows no preserved relations or restart, and R6 is hop-dependent. W1 lacks the Gate section 3 carrier-ablated and memory-reset controls. Allowed: a growth-curve row "W1 R2/R4/R5/R6 thresholds met at the registered draw, narrowed; R1, R3 not run".

## Hypothesis links (no state change; evidence attaches at rung 0)

- **LMHYP-0009.** Partial support for the in-process clause only: one lineage learns B (>= 0.94) while A keeps 80-98% of its gain, no checkpoint restore. The "real process restart" clause is untested; two seeds lost a whole stimulus.
- **LMHYP-0010.** The targeted-change clause is supported (new >= 0.958; learner sees only `action_codes`). "Preserving unchanged relations" is not shown; the per-relation losses are adverse evidence for the synthesis.
- **LMHYP-0012.** No evidence: no archive or replay token or ablation here (v0.9.2 ARCHIVE_DISCONNECTED was not credited).

## Priors against outcomes

All 11 stated directions held (11/11 passed; Brier about 0.063; PRIMARY 0.45, the least confident item, passed). Wrong or weak in substance:
- **R4 basis.** Dev A-kept min 0.845; registered min 0.802, on the line.
- **Gate in stable worlds.** The "vs 0" reopens basis is wrong: candidate G2 0/0/1/0/2.
- **Protection size.** G2 +0.119 vs dev +0.064; retention +0.175 vs +0.166 (seed 55 negative).

## What the PREREG did not anticipate

1. Re-drawn evaluation flips seeds 52 (R5) and 54 (retention); one draw is the criterion.
2. Idle memories with eps <= 0.01 act as a one-mismatch gate and never decay, so false reopens wipe stimuli.
3. The ablation passes R5 and R6. Also (`analysis.json`; not in the Review) the equal-bytes KV arm passes R5 5/5 (new 0.71-0.96) while failing R4 and R6, so R5 does not separate this organism from a digital store.
4. v0.9.2 retains more than v0.10 on seed 54 (0.826 vs 0.802): protection is relative to alpha=1 only.

## Citable summary

On fresh W1 seeds 51-55 the v0.10 organism met its PRIMARY at the registered evaluation draw: R4, R5, R6 on 5/5, with R2_ALL, G2 >= 0.75 on all seeds (min 0.833), G2 -0.003 vs v0.9.2 and GEN_G1/G2 5/5. The passes are thin: R4 seed 54 sits exactly on its line, R5's other-cue criterion is an 11-cue mean that fails on re-drawn evaluations and hides lost relations, and R6 needs the read-time hop. The evidence threshold buys G2 +0.119 and retention +0.175 against the alpha=1 ablation, which also passes R5 and R6. Restore is organism-only. Learner-side digital machinery, design selected on dev seeds; no preserved-relations, restart-retention, capability, growth or substrate claim; neither Gate sentence is earned.
