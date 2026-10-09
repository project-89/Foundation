# Decision: NURSERY_V09_CLAMP_ORGAN_READ (Work lmw2-c244997f, Candidate 7397206d)

Actor: fresh-lm-core-evidence-adjudicator. Claim `nursery-organism-v09`, rung 0. Lineage: v0.8 Decision 9b040d5f.

**Disposition: complete. Credit effect: grant, narrowed hard.** The PRIMARY `GEN_G2_BEATS_DIGITAL_GUARDED` FAILED (3/5) and is recorded as a registered fail. Credit is limited to G1-side token passes, one thin threshold pass and one clean descriptive read contrast. No G2 token is credited.

## Credited statement (verbatim)

> Rung 0 development evidence, v0.9 (v0.8 learner, cue clamp x16, organ-only read), W1 seeds 21-25 only. PRIMARY GEN_G2_BEATS_DIGITAL_GUARDED FAILED 3/5 (G2 0.511; 0.40 floor neither met nor excluded). Credited: GEN_G1 5/5 (0.981; KV also passes); G1 above own no/random-replay (relative only) and KV 5/5; organ read +0.133 G2 over vote read on identical state, 5/5 (descriptive; revision 0.17 vs 0.62). Failed: GEN_G2, IMPROVES_G2/A24, R2, R4-R6. BEATS_V06_G2 4/5 thin. No reciprocity, retention, G2-generalization, digital or capability claim; unguarded GEN_G2_BEATS_DIGITAL not citable.

## Verified here (no training rerun)

- **Custody.** The five bound files match the Candidate inventory. Review `target_sha256` equals the Candidate hash; report sha 2836c613 matches. Receipt exit 0, stderr empty. PREREG and harness were committed once (fb3c1042) before the run and are unchanged. Actors are distinct.
- **Analysis.** `analyze_v09.py` on `result.json` under the exact Python 3.12.11 reproduces `analysis.json` byte for byte; stdout sha 50d18a17 = receipt.
- **Statistics.** G2 per seed 0.389, 0.465, 0.583, 0.396, 0.722 (56, 67, 84, 57, 104 of 144; 58 needed). Mean 0.511, t=1.76 vs 0.40, one-sided p=0.077. Referee bootstrap CI [0.40, 0.64]; a t-interval is 0.34 to 0.69. P(>=4/5 | mean 0.51) is about 0.70 to 0.74.

## Tokens

| Token | Result | Status | Reason |
|---|---|---|---|
| GEN_G2_BEATS_DIGITAL_GUARDED (PRIMARY) | 3/5 | **FAIL, not credited** | seeds 21, 24 miss 0.40 by 2 and 1 trials; the +0.15 digital margin never binds |
| GEN_G1 | 5/5 | credited, narrowed | 0.981 vs frozen 0.278, shuffled 0.204; KV 0.613 and reservoir (4/5) pass too |
| CONSOLIDATION_EFFICACY_G1 | 5/5 | credited, relative only | vs 0.518 (no/random replay); random replay ends at T=0 |
| BEATS_EQUAL_STORAGE_G1 | 5/5 | credited, KV only | +0.368; vs reservoir +0.15 holds on 3/5; KV wins A, B, A24 (0.97 vs 0.50) |
| V09_BEATS_V06_G2 | 4/5 | threshold met, thin | see P2-2; not superiority |
| Read contrast (descr.) | 5/5 | credited, clean | G2 +0.133, t=5.5, bit-identical training; G1 +0.006 |
| GEN_G2, CE_G2, BEATS_ES_G2 | 3/5 | not credited | same two seeds under 0.40 |
| V09_IMPROVES_G2 | 3/5 | not credited | mean +0.251; seeds 21, 22 miss +0.15 (22 by under one trial) |
| V09_IMPROVES_A24 | 2/5 | not credited | |
| R2 / R4 / R5 / R6 | 4/5, 3/5, 0/5, 0/5 | not credited | need all 5; R2 fails on seed 22 only |
| ARCHIVE_DISCONNECTED | 5/5 | not credited | true by construction (P3-2) |
| GEN_G2_BEATS_DIGITAL (unguarded, in analysis.json) | 5/5 | **not citable** | includes seeds under 0.40; digital below chance |

## Narrowings by Review punch

- **P2-1.** The primary is a FAIL; the floor is neither met nor excluded at n=5. Not a near pass.
- **P2-2.** BEATS_V06 mean paired +0.107, SE 0.073. Seeds 22, 23 pass by 2.6 trials; seed 24 reversed (raw -0.167; the Review's -0.267 is that minus the +0.10 threshold). v06 runs at W1's clamp (it collapses at x16), so arms are not body-matched, and v06 also reaches 0.40 on 3/5 seeds. No "beats the plain organ".
- **P2-3.** Digital (KV 0.010, reservoir 0.067) and replay controls (0.078, 0.083) are below chance 0.25, so G2 margins over them do not discriminate. The control that bites is frozen/shuffled (0.239 / 0.197): the candidate clears it by >=0.17 on 5/5, which is half of GEN_G2; the 0.40 half failed.
- **P2-4.** R5 fails structurally: the same net revises at 0.62 under vote_fam, 0.17 under the organ read. PREREG's "the gate blocks it" is wrong. Cite a read-policy trade-off.
- **P2-5.** The read effect is clean. The body effect (G2 +0.118, 3/5) is confounded with observed-site amplitude (2.07 to 4.67) and learning dynamics; there is no clamp x1 + organ-read cell. No "clamp necessary" or "reciprocity confirmed".
- **P3-1.** CE does not test replay-label content. **P3-3.** No retention credit: A-after-B 0.853 equals v0.8's own registered 0.858; "+0.106" reflects a weak paired comparator. **P3-4.** R2 rests on a 6-cue shuffled control (SD about 0.18; seed 22 locked 3/6 cues by chance); not a regression from v0.8's 5/5. **P3-5.** With T=0 the organ read still scores A 0.65, B 0.47; only G2 is clearly T-driven.
- **Review labels.** The sealed object marks PRIMARY_FLOOR_EVIDENCE and BODY_VS_READ_ATTRIBUTION "exploited"; the report says "inconclusive". I follow the report: unresolved limits, not run defects.

## Priors against outcomes

Wrong: R2 (0.75, failed); GEN_G2, PRIMARY, CE_G2, BEATS_ES_G2 (0.55, failed 3/5); IMPROVES_G2 (0.75, failed); BEATS_V06 (0.45, passed, thin). Held: GEN_G1 0.90, CE_G1 0.85, BEATS_ES_G1 0.90, ARCHIVE 0.95, R4 0.25 (narrow fail), R5, R6, IMPROVES_A24 0.45. Dev shrinkage: G2 0.599 to 0.511; gain over v0.8 +0.36 to +0.25; over v06 +0.18 to +0.11. Mean Brier about 0.20 (v0.8: 0.072; coin: 0.25), driven by the G2 cluster.

## What the PREREG did not anticipate

1. **The G1 lift is the body.** v09-vote minus v0.8 on G1 is +0.146 on 5/5 seeds; the read adds +0.006. This is the most robust effect, but confounded and not a registered token.
2. **G1 now exceeds the plain v06 organ** (0.981 vs 0.917, 5/5), reversing v0.8's finding; descriptive, not body-matched.
3. **G2 does not separate from the plain organ.** v0.9 recovers v0.8's deficit (0.260 to 0.511 vs v06 0.404) but is not shown above v06. "Registers plus sleep produce generalization" stays unsupported.
4. **The PRIMARY is degenerate.** It reduces to G2 >= 0.40 with per-seed SE about 0.04; seeds 21, 24 sit within 0.3 SE of the floor.
5. **The v0.8 comparator was weak here** (A 0.75 vs 0.925 registered), inflating A-after-B and A24 deltas.

## Citable summary

On fresh seeds 21-25 in W1, the v0.9 organism (v0.8 learner, cue clamp x16, organ-only read) FAILED its PRIMARY GEN_G2_BEATS_DIGITAL_GUARDED (3/5; G2 0.511; the 0.40 floor is neither met nor excluded). It also failed GEN_G2, V09_IMPROVES_G2 (3/5), V09_IMPROVES_A24 (2/5), R2, R4, R5 and R6. It passed GEN_G1 5/5 (0.981; KV also passes) and exceeded its own no/random-replay controls (relative only) and a KV store at equal bytes on G1; most of its G1 gain over v0.8 tracks the confounded body change. On identical trained state the organ-only read raised G2 by +0.133 on 5/5 seeds over the vote read, at the cost of revision (0.17 vs 0.62). V09_BEATS_V06_G2 met its threshold on 4/5 but is thin (+0.107, SE 0.073). Rung 0, this organism, W1's codes and splits; no reciprocity, retention, G2-generalization, digital-baseline or capability claim; unguarded GEN_G2_BEATS_DIGITAL is not citable.
