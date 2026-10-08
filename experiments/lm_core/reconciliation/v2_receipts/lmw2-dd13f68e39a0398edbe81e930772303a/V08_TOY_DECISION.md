# Decision: NURSERY_V08_GATE_VOTEFAM (Work lmw2-dd13f68e, Candidate 10b91b27)

Actor: fresh-lm-core-evidence-adjudicator. Claim `nursery-organism-v08`, max rung 0.

**Disposition: complete. Credit effect: grant, narrowed.** The registered run was faithful and reviewed. What is credited is a set of token outcomes on W1 seeds 11-15, not a mechanism claim. The sleep-free v0.6 organ generalizes better than the candidate here, so the run gives no support to "registers + sleep produce generalization".

## Credited statement (verbatim)

> Rung 0 development evidence, v0.8 organism (v0.7 two-system + reconsolidation gate + vote_fam read), W1 seeds 11-15 only. Credited: R2 5/5 (6 cues; seed 13 needs vote_fam); GEN_G1 5/5 (0.835; KV also passes it); G1 above own no/random-replay controls (relative only) and above KV recall 5/5; G1 and A-after-B above v0.7 on 4/5 (G1 gain ~87% read policy; A-after-B is immediate interference). Failed: R4, R5, R6, GEN_G2. Below the sleep-free v0.6 organ on G1 and G2, so no claim that registers+sleep produce generalization; no digital-baseline, retention-over-time, G2 or capability claim.

## Verified here (no compute rerun)

- **Custody.** The five bound files match the Candidate's `content_inventory` hashes. Review `target_sha256` equals the Candidate hash and the report hash matches. Receipt exit 0. PREREG frozen 2026-10-02, before the run. Author, producer, reviewer and decision-maker are distinct. `analyze_v08.py` on `result.json` is byte-identical to `analysis.json`.
- **Means from `result.json`, seeds 11-15.**

| Arm | G1 | G2 | A | B | A-after-B | A24 |
|---|---|---|---|---|---|---|
| v08-candidate | 0.835 | 0.275 | 0.925 | 0.685 | 0.858 | 0.341 |
| v06-organ | 0.931 | 0.368 | 0.911 | 0.893 | 0.251 | 0.473 |
| v07-two-system | 0.631 | 0.229 | 0.883 | 0.660 | 0.729 | 0.330 |
| kv-equal-bytes | 0.557 | 0.015 | 0.996 | 0.997 | 0.212 | 0.963 |
| reservoir | 0.765 | 0.000 | 0.907 | 0.550 | 0.719 | 0.656 |

- v06-organ beats the candidate on G1 on 5/5 seeds (gaps +0.118, +0.195, +0.084, +0.007, +0.076) and on G2 on 4/5 (seed 15 reverses, 0.333 vs 0.361). Candidate G2 is below its own shuffled control (0.296).
- The reviewer's read-swap files match `result.json` bitwise. G1 on identical state: vote_fam 0.835, exclusive 0.657, v0.7 0.631. Of the +0.204 gain over v0.7, +0.178 is read policy (87%). Seed 13's A is 0.799 with vote_fam and 0.646 with exclusive read.
- KV passes R2, R5 and GEN_G1 on 5/5 seeds; the reservoir passes R2 and GEN_G1 on 5/5.

## Tokens

| Token | Result | Status | Caveat |
|---|---|---|---|
| R2 | 5/5 | credited, narrowed | 6 cues; min A 0.799; floor binds, not margin; seed 13 via vote_fam; dev 7/8; A12 3/5, A24 0/5; KV and reservoir pass too |
| GEN_G1 | 5/5 | credited, narrowed | KV and reservoir pass too, so not architecture-specific; below v0.6 organ |
| CONSOLIDATION_EFFICACY_G1 | 5/5 | credited, relative only | no-replay is an untrained organ; random replay is cold-commit-gated to near no-replay |
| BEATS_EQUAL_STORAGE_G1 | 5/5 | credited, KV only | KV is a recall store and wins A, B and the ladder; versus the reservoir the +0.15 margin holds on 1/5 |
| V08_IMPROVES_G1 | 4/5 | credited, narrowed | seed 12 is +0.042; about 87% of the gain is the read policy |
| V08_IMPROVES_RETENTION | 4/5 | credited, renamed | A-after-B interference (+0.129); seed 13 misses by 0.0014; training-side; costs R5 0/5 and revision 0.38 vs 0.53 |
| ARCHIVE_DISCONNECTED | 5/5 | credited, by construction | `respond` never reads the archive; it still shapes T via sleep |
| R4, R5, R6 | 2/5, 0/5, 0/5 | not credited | need all 5 |
| GEN_G2, CE_G2, BEATS_G2, GUARDED | 0/5 | not credited | candidate 0.275 vs chance 0.25 |
| PROTO_IMPROVES_G2 | 2/5 | not met | 0.281 vs 0.275 |
| GEN_G2_BEATS_DIGITAL (W1, unguarded) | 4/5 | **not citable** | KV 0.015, reservoir exactly 0.000 |

## Narrowings by Review punch

- **P2-1.** Credit is "passes the criterion, above v0.7 on 4/5", not "learns better" or "best organism". It is below the v0.6 organ and not separated from the reservoir.
- **P2-2.** Cite "G1 vs the kv-equal-bytes recall store" only.
- **P2-3.** Report 6 cues, this draw, seed 13 via vote_fam, A24 0/5. Not a robust rung.
- **P2-4.** Say "A-after-B interference", with the costs. No retention-over-time claim.
- **P2-5.** Relative only. The sleep-free organ gets 0.93, so replay is not shown to beat alternatives.
- **P2-6.** No G2 claim; the unguarded token is not citable.
- **P3.** Cosmetic: stale `theta_new 0.60` docstring, unlabelled unguarded token in stdout, `candidate: true` on the v06 row. Attempt-1 b1b80311 has no results and is not the candidate. The 0.05 bars are about 1.2 evaluation SE.

## What the PREREG did not anticipate

1. **The v06-organ comparison.** The PREREG gave v06-organ no role or criterion. The organ alone, with no registers and no sleep, beats the candidate on G1, G2, B and A24 and ties on A. The candidate leads it only on A-after-B (0.858 vs 0.251). On W1 generalization comes from the organ and its codes; registers and sleep cost about 0.10 on G1 and buy interference resistance. The comparison is descriptive, since v06-organ has no frozen or shuffled controls here, but it bars crediting the two-system design with generalization.
2. **GEN_G1 does not discriminate.** KV (0.557) and the reservoir (0.765) pass it 5/5, so G1 is partly solvable by similarity matching.
3. **IMPROVES_G1 is mostly a read-out change** on identical state. The PREREG expected a learning gain.
4. **Random replay is not an independent control.** The Review found the cold commit rejected 5 of 6 sleeps on seed 11.

## Priors against outcomes

Surprises: R2 (prior 0.3, passed 5/5; the prior counted dev as 6/8 where it was 7/8) and RETENTION (0.45, passed 4/5). PROTO (0.3) failed. All other calls held. Mean Brier over the 15 stated priors is 0.072. G1 came in at 0.835, below dev 0.88.

## Citable summary

On fresh seeds 11-15 in W1, the v0.8 candidate (v0.7 two-system + reconsolidation gate + vote_fam read) passed R2 on 5/5 seeds (mean A 0.925, 6 cues, seed 13 dependent on the read policy) and failed R4, R5, R6 and GEN_G2. It passed the G1 half-copy criterion on 5/5 seeds (0.835), which KV and the reservoir also pass. It exceeded its own no/random-replay controls (relative only) and a KV recall store at equal bytes on G1. Against v0.7 it improved G1 (about 87% via the read policy) and A-after-B interference on 4/5 seeds each, at a revision cost. It scores below the sleep-free v0.6 organ on G1 (0.835 vs 0.931) and mean G2, so the run does not support registers plus sleep as the source of generalization. Rung 0, this organism, W1's codes and splits; no capability, growth, substrate-advantage, retention-over-time, G2 or digital-baseline claim; unguarded GEN_G2_BEATS_DIGITAL is not citable.
