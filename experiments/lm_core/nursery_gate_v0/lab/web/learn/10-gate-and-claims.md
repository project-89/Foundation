# The Gate and honest claims

The Gate exists to answer one question about one organism: can it grow? "The Living Mind becomes capable of growth at the first point where experience leaves a persistent, useful, self-owned change that improves what it can do later" (GATE_SCOPED_v0.md §0). This chapter lays out the rungs, what the standing organism scored on them, and the discipline that keeps those scores honest.

## Two questions, kept apart

The Gate judges capability against the organism's own ablations: frozen plasticity, reset memory, shuffled outcomes. Whether oscillators grow better than the alternatives is a separate question, answered by comparison arms reported beside the Gate and never inside it. In the Gate's words, this keeps "a key-value store would do better" from blocking a real capability result, and keeps a capability result from being read as a claim of substrate advantage (GATE_SCOPED_v0.md §0, §5).

## The rungs

The criteria are frozen (w1/PREREG_W1.md; GATE_SCOPED_v0.md §3), as applied in the baseline audit (v15/DESIGN.md 11.39). A rung needs every seed.

| rung | asks | passes if |
|---|---|---|
| R1 adaptation | does the state carry the cue? | decoding beats a shuffled-label null by at least 0.30 |
| R2 learning | after set A, on held-out noisy presentations | A ≥ 0.70, and ≥ 0.20 above both the frozen and the shuffled control |
| R3 retention | after a delay, kill and restart from bytes | ≥ 90% of the gain kept, with a memory-reset control within 0.10 of A before learning |
| R4 cumulative | learn B, then retest both | B passes R2's test against its own controls, and A keeps ≥ 80% of its gain |
| R5 revision | one A rule changes | the new rule ≥ 0.70 after 10 episodes; the other cues move < 0.10; still ≥ 0.70 after delay and restart (no resurrection); a frozen control stays < 0.70 |
| R6 transfer | the chain x → o → a, never trained directly | ≥ 0.50, and ≥ 0.15 above both an A-only and a B-only organism |
| A12 | capacity | ≥ 0.70 on 12 cues (24 cues reported) |
| G1, G2 | generalization, not rungs | held-out ≥ 0.40 and ≥ 0.15 above frozen and shuffled |

Several of these choices are lessons. The unit of analysis is the seed, not the item. Forgetting in R4 is normalized by what was learned, because raw forgetting rewards not learning. Every improvement must vanish when the organism's own update channel is ablated. Oracle addressing, choosing a memory by the cue's true identity, may run only as a diagnostic and never counts toward a rung (GATE_SCOPED_v0.md §2b, §3).

::: callout note The sentences a pass earns
R1–R4: "The organism acquires and retains experience, and learns new things without destroying old ones." R5–R6 as well: "…and revises and combines what it has learned. It is capable of cumulative growth."
:::

## The standing organism on the Gate

The baseline audit ran FEMSG through one continuous life per seed on 8 fresh seeds under the Gate's reward-only protocol, with v0.15's supervised protocol reported beside it (DESIGN 11.39):

| rung | reward only (the Gate) | supervised |
|---|---|---|
| R1 | 8/8 (decode 1.00) | 8/8 |
| R2 | 8/8 (A 0.89–1.00; frozen 0.22–0.31, shuffled 0.10–0.49) | 8/8 |
| R3 | 8/8 (A identical after restart; reset control 0.20–0.31) | 8/8 |
| R4 | 6/8 (B at 0.61 and 0.67 on two seeds; A after B ≥ 0.92 everywhere) | 7/8 |
| R5 | 1/8 (new rule 0.00 on six seeds; after restart the old rule back on five) | 5/8 |
| R6, fresh organism | 1/8 (direct no better than A-only; the harness hop 0.61–0.98) | 1/8 |
| A12 | 8/8 (24 cues: 0.33–0.73) | 7/8 |
| G1 / G2 | 7/8 / 0/8 (G2 below chance) | 6/8 / 0/8 |

The highest rung passed on every seed is R3, under both protocols, so neither sentence is earned. What stands is a solid floor: physical routing, memory in the couplings and one continuous trajectory pass R1–R3 under the Gate's own protocol on every fresh seed, kill-and-restart included. G2 is answered systematically wrong: routing to the nearest key gives a held-out combination its nearest trained neighbour's answer, and under a sum rule that answer is wrong. The audit's stated risk, that a gate which trusts mature memories would freeze wrong ones under reward, hit revision rather than learning (DESIGN 11.39).

## The discipline

Each habit below has a reason in the program's own record.

**Controls before claims.** On 2026-10-20, four commits claimed a minimal scaffold with a toy suite that passed "7/7". The audit found "a failing seed and a failing metric were swapped until the tests passed; no test had a matched control; evaluation scored ongoing training on noiseless exact repeats; a verifier ran concurrently with the fixer." One chaining test had changed its cue seed from 42, where it scored at chance, to 1. The claims were retracted or narrowed, and the failures written down "so they are not repeated" (DESIGN 11.1). Since then the suites carry matched null controls, frozen and shuffled organisms, and evaluation is frozen and label-free: no allocation, no absorption, no writes, on its own noise streams (DESIGN 11.2).

**Predictions committed before the run.** Each experiment states its predictions, and what each outcome would mean, before it runs, then scores them by the letter. A prediction that misses narrowly fails: the race derivation's 77% against a declared 80% "FAILS by the letter" (DESIGN 11.35). A miss in the good direction is recorded too: a memorize score 0.061 above its declared band "FAILS as written", with its intent noted as held (DESIGN 11.30). A shuffled control that happened to score 0.84 still failed its arm's R2: "The letter of the rule stands" (DESIGN 11.40, d257).

**Never re-seed or re-metric a failing test.** A failing test is reported, then understood. When the cancelled beat missed its read bar by 0.004, "the rule is not relaxed after the fact" (DESIGN 11.43).

**Seeds are spent.** Development uses seeds 101–108. Each test of a claim adds a set of fresh seeds, used once; a set whose result motivated a design is no longer fresh (DESIGN 11.26, 11.29).

**Derivations are not tests.** Parameters come from derivations, either on canon parameters alone or on held-out seeds 201–208 with no learning outcome, by rules written before their numbers: the vigilance 0.401, λ∗ = 4, the clear's depth q∗ = 4, the fatigue κ∗ = 0.65 (DESIGN 11.19, 11.20, 11.36, 11.41). Runs on those seeds are mechanism checks, not tests. Three corrections tuned on the same held-out seeds were therefore not claimed (DESIGN 11.33), and after four mechanism families had chosen among themselves on 201–208, the next derivation needs fresh held-out seeds (DESIGN 11.43).

**Look for false negatives, and false positives.** Michael asked for a review of what had been judged failing, "as sometimes we get false negatives as much as false positives" (DESIGN 11.40). The review also turned up a false positive: the gated arms' single R5 pass was a cue only half-learned under its old rule, so their revision count is effectively 0 of 8 (DESIGN 11.40, d257). It flagged R1 as near-tautological too, since it decodes the routing choice.

**Claim ceilings.** A pass supports exactly its sentence. The W1 preregistration capped its own run at development evidence, with "no capability, growth, substrate-advantage, retention-over-time or physical-law claim" (w1/PREREG_W1.md). A diagnostic that reads the true label, like the oracle keys of 11.37, is "NEVER claimable" (DESIGN 11.37).

## In the lab

The Experiments view is the program's record read in place: every DESIGN entry with its predictions, rules and results, and the Gate and the W1 preregistration themselves. The baseline audit's entry (11.39) has Re-live it: it records the Gate's life for one of the audit's seeds, 189–196 (A, rest, kill and restart, B, revision, chain), bit for bit under the probe. The lab's first re-lived life, seed 191 under reward, reproduced every one of the original's 49 result values exactly, and its chain part all 6. A replay in the lab is the experiment itself, not a re-enactment. The Runs view lists every recorded life; open one to replay it in the Observatory, or tick several to compare their reward rates.
