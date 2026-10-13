# Decision: NURSERY_V012_GATE_FIRST_SENTENCE_WITH_CONTROLS (Work lmw2-e8c7e94a, Candidate 1cb56417)

Actor: fresh-lm-core-evidence-adjudicator. Claim `nursery-organism-v012`, rung 0. Lineage: v0.11 Decision eb79f978.

**Disposition: complete. Credit effect: grant, narrowed hard.** PRIMARY FAILED on R3 (4/5, seed 73), a registered fail. **The Gate's first sentence is NOT earned and must not be quoted.** Credit covers only what passed and survives the Review (PASS 4ef1dcb5, no P1); all P2/P3 applied below.

Verified here (no training rerun): artifact sha256s match the Candidate inventory; `adj_check.py` (raw result.json) reproduces R1-R4, PRIMARY=false, the three tokens and per-seed splits.

## Credited statement (verbatim)

> Rung 0 dev evidence, v0.12 organism, W1 seeds 71-75, one machine. PRIMARY FAILED: R3 4/5 (seed 73 interference retention 0.836 vs 0.90; candidate sleep-consolidation defect). Gate sentence NOT earned. Credited, narrowed: R2 (A 0.98-0.99; leak control structural); R4 per cue (gain kept 0.98-1.00, worst cue drop <=0.058; union of registers + slow store carries A, its ablation takes A to chance); R5/R6/G1/G2; evidence-gate +0.171. R1 is plasticity-dependent cue echo, not learning. No capability, substrate or hardware claim.

## v0.11's six gaps after v0.12

1. Leak and carrier controls: carrier run (union only); leak run but structural. Open.
2. R1 an untrained organism cannot pass: met formally; shuffled-reward organisms decode as well. Open for "learned".
3. Per-cue R4: closed (worst drop 0.025-0.058; v0.11 lost 0.77 on one cue).
4. R3 that can fail: closed as a property (it failed; paired v0.11 misses seeds 73, 74). Decay untested.
5. Seed-61 false reopen: not rerun. Identity check inert in the bandit suite (gain_kept bit-identical with and without, 5/5). Open.
6. Gated writes: implemented (Review spy, 54/54); no benefit shown (B, gain_kept unchanged; G2 -0.014 s71, -0.076 s72 vs paired v0.11).

## Tokens

| Token | Result | Status | Reason |
|---|---|---|---|
| PRIMARY | R1, R2, R4 5/5; R3 4/5 | **FAIL, not credited** | seed 73 r3x 0.836 (35 trials short) |
| R3 | r3x .964/.991/**.836**/1.002/.996; r3i 1.0 | **FAIL, not credited** | four passing seeds descriptive only |
| R1 | 5/5; gain .125-.549 | met, credited narrowed | P2-1; single draw; operational only |
| R2 | A .982-.992; margin >= .62 | credited, <= 12 cues | P2-4; A24 mean .730, seed 71 .498 |
| R4 | B .971-.982; kept .978-1.002 | credited, narrowed | P2-5; in-process, no restart |
| R5, R5_SLEEP | 5/5 | credited, narrowed | v0.11 narrowing stands (post-B baseline) |
| R6, HOP_CAUSES_R6 | chain .958-1.0 vs controls <= .302; no-hop .18-.41 | credited, narrowed | hop is learner-side digital |
| ROBUST_G2, GEN_G1/G2 | G2 .813-.896; G1 .979-.993 | credited | G2 mean .8625 vs paired .8806 |
| EVIDENCE_GATE | +0.171, all seeds positive (+.015 to +.440); w/o 73 +.103 | credited | bundle ablation (alpha = 1); identity inert in bandit, so the alpha rule; v0.11 +0.054 |
| IDENTITY | +0.088 | met, **not credited** | P2-3: seed 73 only (+.285; w/o 73 +.039) |
| PROTO_HYGIENE | +0.020 | **FAIL, not credited** | s73 -.034, s75 +.116; w/o 73 +.034, w/o 75 -.004: undetermined |
| Write gating, leak, r3i, maintenance-off | | no effect / no must-fail credited | P2-4, P3-2 |
| > 12 cues; GEN_G2_BEATS_DIGITAL; later dev | | **not citable** | outside Work / unguarded |

## Narrowings by Review punch

- **P2-1.** R1 passes at the registered draw as plasticity-dependent cue echo after clamp release (trained .68-.99, untrained .40-.63). Shuffled-reward organisms (A at chance) decode .90 (s75) and .96 (s74), above trained (.70 for s75): not "because of what it learned". Seed 75's gain averages 0.082 over 5 draws (< 0.10): a lucky draw.
- **P2-2.** R3 failed by a real candidate defect. The 576-episode distractor phase flushes the 128-entry FIFO archive, the sleep raises theta_fam, and the dense sleep's cold commit is accepted against the noise archive. Seed 73's state fails 2 of 6 draws; maintenance-off retains 1.0. **Errata:** D69 ("dense sleep not the channel") and D70 ("hygiene closes it") are contradicted; the dev R3 prior rested on 6 dev seeds.
- **P2-3.** IDENTITY and PROTO hinge on seed 73 as tabled. The PREREG mechanism ("not reopens", prior 0.20) was wrong: no-identity shows reopens and supersedes in 4/5 seeds. Seed 73 failed R3 with the check.
- **P2-4.** Leak effect 0 holds by construction (no learner reads `.rule`): a static no-read audit, not an empirical must-fail control.
- **P2-5.** A is carried redundantly: registers alone leave .68-.92, slow store alone .80-.99; only the union ablation reaches chance (-.023 to .048) with B spared. The irrelevant-blocks control is blocks-only, count-mismatched on seeds 72, 74. Cite "union".
- **P3.** r1x and leak are single-draw (PREREG says pooled). r3i is vacuous and maintenance-off retains 1.0: "all Gate must-fail controls" is not met. Dev ran Python 3.11; reproduction only on pinned 3.12.11.

## Priors vs outcomes

Brier .172 over 15 stated priors (v0.11 .049). Wrong: **PRIMARY .60** failed; **R3 .85** failed; **IDENTITY .20** passed (wrong mechanism, one seed); **EVIDENCE_GATE .45** passed at 3.4x the bar; **PROTO .50** failed (+.020). R1 .85 passed, but its dev basis missed non-contingency. Held: R2, R4, R5, R6, G2, G1, HOP.

## Next-leg inputs (not credit)

1. Repair the sleep path: validate cold commits against retained committed memory, not a flushed FIFO archive; stop distractor prototypes inflating theta_fam (restoring dense T: .975; prototype state: .972; all four: 1.0). Search canon first.
2. Dev R3 over >= 6 distractor draws and volumes, worst-over-draws, pinned runtime. Seed 73 is spent.
3. R1: shuffled-reward comparator, >= 5 noise draws, or relabel as echo.
4. R2: positive-control leaky learner. R4: matched union-irrelevant control. R3: a stressor that maintenance must counter.
5. Identity check on a genuinely similar new stimulus (D74); seed-level token criteria; the composed A, restart, B, retest A sequence.

## Hypothesis links (no state change)

LMHYP-0009: partial adverse (seed 73 restart); A-then-B in-process holds. LMHYP-0010: new rule .958-1.0. LMHYP-0012: untested; the failure implicates the archive-validated sleep path.

## Citable summary

On fresh W1 seeds 71-75 the v0.12 organism failed PRIMARY on R3 alone: interference retention .964/.991/.836/1.002/.996 after distractors, three sleeps and a fresh-process restart; seed 73 is a reproduced candidate defect. R2, R4 (per cue, kept .978-1.002, worst drop <= .058), R5, R6, G1, G2 and the evidence-gate token (+.171) passed. R1 is plasticity-dependent cue echo, not learning; the leak control is structural; A is carried redundantly, only the register-plus-slow-store union ablation removes it; the identity token rests on one seed; the prototype token failed. Gate sentence not earned. Learner-side digital machinery, design selected on dev seeds; no capability, substrate or hardware claim.
