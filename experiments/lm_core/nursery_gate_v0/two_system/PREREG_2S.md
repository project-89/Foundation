# Organism v0.7, the two-system organism, on W1 (pre-registration)

**Status:** frozen before the registered run. Michael, 2026-09-27: "let's do the two system organism next ... K fast
and K slow, with a flash archive memory". This is the first preregistration made under the new prior-art rule
(`../../RESEARCH_AGENT_GUIDE.md` step 1b).

## What was read first

- **`PRIOR_ART.md`** is the design-stage sweep: 9 Sonnet agents across Lean, the ledger, experiments and all refs,
  and the parent repo; 0 items refuted.
- **`DEEP_READ.md`** covers the primary sources, read in full by 4 Sonnet readers:
  - Flash/MNEME;
  - the LT-181 K_fast/K_slow ratchet and its four failures;
  - segregated consolidation and arbitration;
  - Foundation's acceptance tests and legality frame.

**What they establish:**

- Segregation, not replay, protects retention (`RetentionPlasticity.lean`; CONTINUAL_LOOP; TWO_VARIABLE_SUBSTRATE).
- Replay into a shared store erases per-item content.
- No consolidation or replay code exists anywhere in the program, and the Flash SLEEP theorem M9 is open.
- Archive keys must be literal cues, never derived fingerprints (failed three times).
- This experiment is the `next_obligation` of `program/claims/LM-ARCHIVE-REPLAY.json` and a test of the open
  LMHYP-0012.

## The organism (`DESIGN.md`, `learners_2s.py`, `gate_2s.py`)

**The design rule:** per-item content lives only in segregated fast registers. The shared triadic organ receives only
what survives a consistency filter: interleaved replay of the organism's own successes, followed by heterosynaptic
pruning.

| Component | What it does |
|---|---|
| **FAST** | 16 registers; nearest-key addressing (theta_new = 0.5); the W1 reward rule; the gate: success closes a committed register, mismatch opens it; least-recently-used recycling |
| **ARCHIVE** | the organism's surprising successes (literal cue, action, register), FIFO 128. Invalidated at the reconsolidation boundary. **Never read at action time** |
| **SLOW** | the triadic organ T. Written only in sleep: 288 replays per sleep, balanced over the organism's own addresses, EP triple-moment contrast, heterosynaptic pruning |
| **COLD COMMIT** | a sleep is accepted only if the organ's accuracy on the archive does not fall; otherwise T is restored exactly |
| **READ** | exclusive arbitration. A familiar cue is answered by its register with the organ disengaged; a novel cue by the organ with the registers quenched. In training, the organ proposes for a novel cue only at decode confidence ≥ 0.85 |
| **SLEEP** | after every day of 16 episodes per cue |

Every choice was fixed on **dev seeds 101 and 102 only**. Seed 103 was used only for the harness crash smoke (4
episodes per cue) and for the archive-disconnected check test. Both logs are archived in `artifacts/dev/`. The dev
history is DESIGN.md's dev log, items 1-7.

## Arms (`gate_2s.py`), seeds 1-5, 96 episodes per cue in every suite

| Arm | Roles | Role in the test |
|---|---|---|
| **v07-two-system** (CANDIDATE) | native, shuffled, frozen | the full organism |
| v07-no-replay | native | sleep off; the organ stays exactly zero (LM-ARCHIVE-REPLAY's no-replay arm) |
| v07-random-replay | native | sleep replays archived cues with uniformly random actions (the random-replay arm) |
| v07-no-arbitration | native | both pathways are always read |
| v06-organ | native | the W1 candidate, as reference |
| kv-equal-bytes | native, shuffled, frozen | exact store at the candidate's strict total bytes (couplings touching H + T + the archive at capacity = 81,152 B, 307 entries) |
| reservoir | native, shuffled, frozen | digital reference |

## Criteria (frozen; `analyze_2s.py`, which imports `../w1/analyze_w1.py` unchanged)

**Per arm, W1's cells:**
- Gate rungs R2, R4, R5 and R6: all 5 seeds must pass.
- GEN_G1 and GEN_G2: ≥ 4 of 5 seeds, with held-out ≥ 0.40 and ≥ 0.15 above max(frozen, shuffled).
- The ladder is description.

**Candidate only: LM-ARCHIVE-REPLAY's falsifiers, each needing ≥ 4 of 5 seeds:**

| Token | Pass condition |
|---|---|
| **CONSOLIDATION_EFFICACY_G1 / _G2** | candidate held-out ≥ 0.40 and ≥ max(no-replay, random-replay held-out) + 0.15 |
| **BEATS_EQUAL_STORAGE_G1 / _G2** | candidate held-out ≥ 0.40 and ≥ kv-equal-bytes held-out + 0.15 |
| **ARCHIVE_DISCONNECTED** (every seed) | in a fresh candidate trained for 2 days, emptying the archive leaves every answer identical |

- The absolute 0.40 floor is the W1 lesson: a comparison arm scoring below chance must not manufacture a pass.
- Held-out combinations never occur in the archive, so exact lookup cannot answer them.

## Stated prior (from dev pilot 2, seeds 101-102; written so it can be wrong)

These are the builder's probabilities that each registered criterion passes on seeds 1-5. They come from
pilot 2 (`DESIGN.md` dev log item 8) and W1's registered analysis.

| Criterion | P(pass) | Basis |
|---|---|---|
| R2 (all 5 seeds) | 0.8 | dev 2/2, A ≈ 0.95 against controls ≤ 0.33 |
| R4 (all 5 seeds) | 0.2 | dev 1/2; learning B is the weak link (B = 0.52 on seed 102) |
| R5 (all 5 seeds) | 0.05 | dev revision acc 0.25 and 0.125 |
| R6, ladder A12/A24 | < 0.05 | dev fail; no recurrence organ; T cannot hold per-item content |
| GEN_G1 (≥ 4/5) | 0.7 | dev 2/2 with margins 0.31-0.52 over frozen/shuffled |
| GEN_G2 (≥ 4/5) | 0.1 | dev 0/2 (held-out 0.31-0.38, under the 0.40 floor) |
| CONSOLIDATION_EFFICACY_G1 (≥ 4/5) | 0.6 | dev 2/2; the random-replay control is volatile (0.03-0.40) |
| CONSOLIDATION_EFFICACY_G2 (≥ 4/5) | 0.1 | dev 0/2 (floor) |
| BEATS_EQUAL_STORAGE_G1 (≥ 4/5) | 0.25 | W1's KV reached G1 0.58 at the smaller W1 budget; the margin needed is 0.15 over it |
| BEATS_EQUAL_STORAGE_G2 (≥ 4/5) | 0.05 | candidate G2 is under the floor |
| ARCHIVE_DISCONNECTED (every seed) | 0.9 | verified on dev seed 103 |

**Expected overall.** Replay consolidation should help G1 over the no-replay and random-replay controls. It should
not reach G2, and it should not beat an equal-storage exact store. Most of LM-ARCHIVE-REPLAY's falsifiers are
therefore expected to fire: the stated expectation is a mostly negative result on consolidation.

**Descriptive expectations (not criteria):**
- the candidate's G1 held-out lies below v06-organ's (0.92 in W1) and below no-arbitration's;
- the candidate's retention (A after B) lies above no-arbitration's.

## Claim ceiling

Rung 0: development evidence only. Any consolidation-efficacy or generalization pass is bounded to this organism,
W1's Fourier codes and these splits. There is no capability, growth, substrate-advantage, retention-over-time or
physical-law claim.

Hypothesis links:
- **LMHYP-0012** (archive consolidation without truth leakage), relation `test`, primary;
- **LMHYP-0009** (R4) and **LMHYP-0010** (R5), relation `test`, secondary.
