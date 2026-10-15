# Decision: NURSERY_V013_GATE_FIRST_SENTENCE_SLEEP_REPAIR (Work lmw2-b60db136, Candidate a01dcc1c)

Actor: fresh-lm-core-evidence-adjudicator. Claim `nursery-organism-v013`, rung 0. Lineage: v0.12 Decision 49644a30 (PRIMARY failed, R3 seed 73).

**Disposition: complete. Credit effect: grant, narrowed.** PRIMARY (R1-R4, each 5/5, seeds 81-85) passed as registered. Review PASS (ad8075a4, no P1); every P2/P3 applied. **The Gate's first sentence is earned ONLY in the narrowed form below (first time in this lineage). The unqualified sentence is not earned and must not be quoted.**

Verified here (no rerun): hashes match; `adj_check.py` (raw result.json, no analyze_* import) reproduces R1-R6, G2, PRIMARY, the three protection tokens and per-draw tables.

## Credited statement (verbatim)

> Rung 0 dev evidence, v0.13 organism, W1 seeds 81-85, one machine, learner-side digital machinery. PRIMARY (R1-R4, 5/5) passed as registered, narrowed: R1 channel-level cue information (untrained and shuffled pass too); R2 A .98-.99, leak positive controls; R3 persistence under random-distractor interference, 15/15 draws >=.99, fresh-process restart, not attributable to the sleep repairs (both protection tokens failed); R4 B .94-.99, gain kept >=.95, union-carrier dissociation. Gate sentence 1 earned only for distinct W1 cues; similar cues (rho .8) erase A. No capability or substrate claim.

## Gate first-sentence ruling: EARNED, AS NARROWED

Gate: "The organism acquires and retains experience, and learns new things without destroying old ones." (if rungs 1-4 pass).

**Narrowed form (the only quotable one):** "On distinct W1 cues, at rung 0 (5 fresh seeds, one world family, learner-side digital machinery), the organism acquires a 6-cue answer set from consequences, keeps it through random-distractor interference and a fresh-process restart, and learns a second distinct set without losing the first. For similar cues it does not: a perturbed copy (rho .8) with a different answer erases the old memory."

- **Earned because:** rungs 1-4 passed on every seed under Michael's R1/R3 definitions. The v0.11 conditions are met: leak (with positive controls) and carrier controls ran, R4 is per cue (worst drop .108), R3 can fail (v0.12: .738 at 82/21).
- **Only narrowed because:**
  - *acquires:* carried by R2/R4 (A .979-.993, B .943-.986, margins >= .65 over frozen and shuffled-reward). R1 adds none.
  - *retains:* survival of a restart after random-distractor interference. Decay is untested (maintenance-disabled 1.0; r3i cannot fail) and the repairs are not shown to cause it.
  - *without destroying old ones:* false for similar cues: A_after_S .13-.39, gain kept -.12...+.20 (mean +.02), 3-5 of 6 cues lost on 5/5 seeds (D83's "one cue" understates).
  - A is carried by the register + slow-store union only. A24 passes R2 on 1/5 seeds (.446-.724), so <= 12 cues. A, restart, B, retest A was not run.
  - 5/5 seeds bound the per-seed pass rate at >= .55 (95%). Design selected on dev and spent seeds.
- **Sentence 2 ("cumulative growth") is not claimed:** R5/R6 are secondary and the ceiling excludes growth.
- **To earn it unqualified:** similar-stimulus separation; a retention test decay can fail; an adaptation-sensitive R1; the A's-blocks control; the composed sequence; more seeds and worlds.

## Tokens

| Token | Result | Status | Reason |
|---|---|---|---|
| R1 | trained .778-.981 (bar .317), p .0099 (floor 1/101), cut .151-.192 | credited, channel-level | P2-1 |
| R2 | A .979-.993; leak 0; positives .996-.999 / .664-.832 | credited | P2-4; <= 12 cues |
| R3 | 15/15 draws >= .9946; pre-learning, reset 0 | credited, persistence | P2-2, P3-3 |
| R4 | B .943-.986; kept .956-.992; union <= .029 vs matched .884-.957 | credited, union only | P2-3 |
| R5, R5_SLEEP | new >= .967, others <= .011; sleep worst <= .075 | credited, narrowed | post-B baseline; in-process |
| R6, HOP_CAUSES_R6 | chain .948-1.0 vs <= .323; no-hop <= .323 | credited, narrowed | hop learner-side digital |
| ROBUST_G2, GEN_G1/G2 | G2 .861-.910 (= v0.12 paired); G1 .938-.986 | credited | twin-rule G2 .928 higher |
| EVIDENCE_GATE | +.0755, 4/5 positive | met, not credited as an effect | P3-2: w/o seed 82 +.020; CI spans 0; bundle (alpha = 1) |
| COMMITTED_ACCEPTANCE | +.062, 3/5 positive | **FAILED** | seeds 84, 85 exactly 0 |
| COHERENT_FAMILIARITY | +.013, 4/5 positive | **FAILED** | V013a passes R3 15/15 |
| GEN_G2_BEATS_DIGITAL; Lean rooting; later dev | | **not citable** | unregistered; outside the Work |

## Narrowings by Review punch

- **P2-1.** R1 is a pre-existing sensory-to-body relay with a structural cut; no update-channel attribution (no frozen r1y).
- **P2-2.** Only draw 82/21 was vulnerable: v012 .738, no-committed-acceptance .778, candidate 1.002, V013a 1.004. P(15/15 without any repair) ~ .4. That draw fits committed acceptance but is n = 1 and the token failed: no attribution.
- **P2-3.** Union ablated keeps A .012 (B .91-.98) vs matched irrelevant union .917 (B .26-.37). A's registers alone keep .70-.84, the slow store alone .88-.95.
- **P2-4.** leak_candidate = 0 by construction; only the positive controls (instrument sensitivity) are evidence.
- **P3-1.** Cite acceptance as validation on the <= 8 most recent post-commit presentations per register (archive fallback; distractors can enter: 2 of 35 slots), not the PREREG's wording.
- **P2-5.** See ruling. **P3-2.** See table. **P3-3.** Permutations are 100, not 200; n_irrelevant = n_A = 6 held in fact.
- **P3-4.** R1 changed from v0.12 and is not comparable. theta_join comes from W1's noise model, not from learning.

## Priors vs outcomes

Brier .0389 over 15 priors (v0.12 .172, v0.11 .049). No directional miss. PRIMARY .65 passed (largest term, .1225). Both .25 tokens failed as predicted (COMMITTED on seed count, two exact zeros; COHERENT on the mean). Weak in substance: EVIDENCE_GATE .75 passed through seed 82 only (v0.12 +.171); R3 .85 passed, but v0.12 fails one draw only.

## Not anticipated by the PREREG

1. R3 cannot tell the repairs from none: G2 matches v0.12 to the digit and R4 passes for it too.
2. An untrained organism passes R1 5/5 (.561-.657).
3. Similar-cue erasure is 3-5 of 6 cues, not "an A cue".
4. A24 fails 4/5 seeds (v0.12 .730, other seeds).

## Hypothesis links (no state change)

LMHYP-0009: restart under distractors 15/15; composed sequence unrun; similar-cue erasure adverse. LMHYP-0010: R5 5/5. LMHYP-0012: repairs untested as causes.

## Citable summary

On fresh W1 seeds 81-85 the v0.13 organism passed PRIMARY on every seed: R1 as pre-existing channel-level cue information, R2 (A .98-.99), R3 as persistence (15/15 random-distractor draws >= .995 after a fresh-process restart) and R4 (B .94-.99, gain kept >= .956, union-carrier dissociation). Neither sleep-repair token passed, so R3 is not attributable to the repairs. The Gate's first sentence is earned only for distinct W1 cues; similar cues erase old memories (kept ~ .02). Rung 0, 5 seeds, learner-side digital machinery; no capability, growth, substrate or hardware claim.
