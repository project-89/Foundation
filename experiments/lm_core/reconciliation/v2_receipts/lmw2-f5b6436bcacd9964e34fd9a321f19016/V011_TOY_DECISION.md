# Decision: NURSERY_V011_GATE_FIRST_SENTENCE_R1_R4 (Work lmw2-f5b6436b, Candidate 54f5470f)

Actor: fresh-lm-core-evidence-adjudicator. Claim `nursery-organism-v011`, rung 0. Lineage: v0.10 Decision 0d5d013a (narrowed grant).

**Disposition: complete. Credit effect: grant, narrowed.** PRIMARY (R1, R2, R3, R4 each 5/5, seeds 61-65, pooled 5-draw) passed as registered and is credited as an operational pass. Review PASS (ec7a8df0, no P1); all P2/P3 applied below. **The Gate's first earned sentence is not earned and must not be quoted.**

## Credited statement (verbatim)

> Rung 0 dev evidence, v0.11 organism, W1 seeds 61-65, pooled 5-draw evaluation, one machine. PRIMARY (R1, R2, R3, R4 each 5/5) passed as registered, narrowed: R1 is body transmission, not adaptation; R3 is serialized-state persistence across a fresh process (maintenance-off also 1.0), not maintained retention; R4 min gain_kept 0.815 (8-trial margin) with one A cue destroyed (seed 61, 1.00 to 0.23, false reopen). Gate sentence not earned. No gate, merge, elimination, write-gating, capability or substrate claim.

Verified here (no rerun): artifact and report sha256s match the inventory and Review; every rung and token recomputed from `result.json` (`adj_check.py`, `adj_check2.py`) matches `analysis.json`; code read for the R5-baseline and R3-scope points.

## The Gate's first sentence

Ruling: **not earned.** Allowed: a growth-curve row, "operational PRIMARY (R1-R4 thresholds, pooled) met at rung 0 on seeds 61-65, narrowed". Sentence 2 is not claimed.
- *acquires*: R2 supports it (A 0.988-0.994, margin >= 0.67 over frozen/shuffled) for <= 12 cues; A24 fails R2 on seeds 63, 65 (0.672, 0.667).
- *retains*: persistence only (P2-4).
- *without destroying old ones*: contradicted on 1 of 30 A cues (seed 61 cue 3 lost 0.77); seed 65 cues 0, 1, 2 lost 0.09-0.14.
- Controls: R2 answer-leak and R4 carrier ablation not run (undisclosed); maintenance-disabled does not fail. The PI's pre-run descriptive decision (2026-10-12) is honored; it covers only that control and this Work, and GATE_SCOPED_v0 is unedited. R1 runs on an untrained organism (`build(seed)`), so it passes without learning.
- To earn it: both missing controls; an adaptation-sensitive R1; a per-cue R4 criterion; a retention test that can fail; the seed-61 reopen resolved.

## Tokens

| Token | Result | Status | Reason |
|---|---|---|---|
| PRIMARY, R1-R4 | 5/5 each | credited, narrowed | R1 body transmission, draw 0; R3 persistence, draw 0; R4 seed 61 |
| R5 robust, R5_SLEEP | 5/5; worst unchanged drop <= 0.025 (sleep <= 0.108) | credited, narrowed | drop from post-B state; in-process restore |
| R6, HOP_CAUSES_R6 | chain 0.78-0.99 vs controls <= 0.27; no-hop 0.115-0.292 | credited, narrowed | the hop is learner-side digital |
| ROBUST_G2, GEN_G1/G2 | min 0.847; 5/5 | credited | G2 0.858 vs v0.10 0.879; twin-rule higher |
| Familiar-read ablation | B -0.151, gain_kept -0.152 | credited, descriptive | only mechanism shown to matter |
| EVIDENCE_GATE_PROTECTS_RETENTION | +0.0537 vs 0.05 | **token met, not credited as gate effect** | P2-2 |
| Gate, k>=2, leaky CUSUM, merge, elimination, gated writes | - | **not credited** | no benefit shown; writes ungated |
| R7; > 12 cues; retention under decay | - | not run / not credited | |
| EvidenceGated*.lean; GEN_G2_BEATS_DIGITAL | - | **not citable** | dev; unguarded |

## Narrowings by Review punch

- **P2-1.** R4 passes seed 61 by 616 vs 608 of 720 trials; cue 3 sits at 0.23 after two CUSUM reopens (v0.10 0.96; no-merge/no-elimination 0.98-0.99). The v0.10 false-reopen failure recurs. Cite "A keeps >= 80% of pooled gain (min 0.815)".
- **P2-2.** Paired diffs +.061, +.099, +.146, +.007, -.045; CI [-0.04, +0.15]; the comparison is a bundle ablation (alpha = 1). No-merge and no-elimination retain more (+0.044, +0.032, driven by seed 61) and change B by <= 0.008.
- **P2-3.** Gating covers wake and read settles; `learners_2s.langevin` is unpatched. PREREG/DESIGN "every engaged settle and write" is wrong.
- **P2-4.** R3 cannot fail by decay; maintenance-off and v0.10 score 1.0; controls equal A_pre. Review probe (unregistered): memory sits in the serialized oscillator state.
- **P2-5.** See the ruling (controls, R1).
- **P3-1.** R1/R3 are draw 0; the ceiling's "robustly on pooled evaluation" is false for them.
- **P3-2.** Dev worst gain_kept 0.851/0.914 vs 0.815 registered. 5/5 bounds the per-seed pass rate only at >= 0.55. Pooled draws reduce evaluation noise only.
- **P3-3.** Reruns were targeted; other seeds and ablation arms are arithmetic only.

## Hypothesis links (no state change; evidence attaches at rung 0)

- **LMHYP-0009.** A survives a fresh-process restart (R3); separately B is learned in-process, no checkpoint restore (R4). The composed sequence (A, restart, learn B, retest A) was never run and R3/R4 use different learners: the "restart clause is now tested" is half true. Seed 61 is partial adverse evidence for preservation.
- **LMHYP-0010.** Targeted change supported (new rule 0.975-1.0; frozen <= 0.30; learner sees only `action_codes`). Preservation: worst unchanged drop 0.0-0.025 vs v0.10 0.017-0.233 (smaller on 5/5), but the baseline is post-B, so seed 61 cue 3 (already 0.23) scores 0.0: supported for relations intact at revision. No ablation restores v0.10-sized drops (all <= 0.06): the gain belongs to the un-ablated bundle; v0.10's worst drop also passes 0.25 here.
- **LMHYP-0012.** No evidence (no archive or replay token).

## Priors vs outcomes

All 13 stated pass priors held (Brier 0.049; PRIMARY 0.70 passed). Wrong in substance: R4's dev basis (0.851 vs 0.815; false reopen recurred); R3 at 0.90 misdescribed a rung that cannot fail by decay; EVIDENCE_GATE 0.55 passed by 0.0037; G2 dev 0.894 vs 0.858; merge/elimination B directions held only as ties (+0.002, +0.008); "controls failing as required" is false.

## Not anticipated by the PREREG

1. The fix validated on spent seeds 51-55 did not generalize: a rare false reopen recurs on seed 61.
2. R5 cannot see loss before the revision. Its gain over v0.10 is a smaller worst drop (mean 0.007 vs 0.122), not a pass/fail change.
3. Equal-bytes KV holds A24 at 0.979 (organism 0.715) but loses A after B (0.27): descriptive only.

## Citable summary

On fresh W1 seeds 61-65 the v0.11 organism met its operational PRIMARY on pooled 5-draw evaluation (R1-R4 on 5/5), with the secondary tokens also met. The passes are narrower than the Gate's sentence: R1 tests body transmission; R3 shows serialized state surviving a fresh process (maintenance-off equal), not maintained retention; R4 passes seed 61 by 8 trials with one A cue destroyed by a false reopen. The evidence-gate token passes by 0.0037 (CI spans 0); merge and elimination show no benefit; only the familiar read is shown to matter; gating covers wake and read, not writes; two Gate controls were not run. Learner-side digital machinery; design selected on dev seeds; no capability, growth, substrate or hardware claim.
