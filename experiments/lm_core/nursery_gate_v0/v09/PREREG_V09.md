# Nursery organism v0.9: registered run (pre-registration)

**Status:** frozen before the registered run.
- Predecessor: v0.8 (Work lmw2-dd13f68e, Decision 9b040d5f, narrowed grant). The sleep-free v0.6 organ beat v0.8 on
  G1, G2, B and A24.
- Dev record: `DESIGN.md` (D1–D12, C1–C5, L1–L2).

## Candidate (`gate_v09.py`, `TwoSystemV09`)

The v0.8 learner (v0.7 two-system + reconsolidation gate θ_protect 0.70), with training unchanged, plus two changes.

**1. Body: the EAR cue clamp on P is 16× W1's (clamp_strength 6 → 96). This is a body-physics change.**
- **Mechanism (dev C1–C5).** The triadic organ is an energy term, so it is reciprocal: the coupling that reads the
  sensory pairs also torques them. At W1's clamp this back-action corrupts the features the organ reads.
- **Implanted-organ evidence.** An implanted least-squares organ reaches its feature-space accuracy (0.98 / 0.91 at
  12 / 24 cues) only at clamp ×16. The back-action edge scales exactly with the clamp (C5).
- **Formal.** `Foundation/Rung0_Substrate/ReciprocalBackAction.lean` (dev; not yet imported or registered):
  - energy couplings force equal and opposite torque;
  - the exact two-body capture law;
  - a certified readout linear in clamp stiffness.

**2. Read: ORGAN-ONLY.** Every hidden register is quenched at answer time; the organ T and the pairwise couplings
answer. Registers still gate writes, archive experience and drive sleep replay; they do not answer.

## Arms

| Arm | Roles | Purpose |
|---|---|---|
| v09-candidate | native, shuffled, frozen | the candidate |
| v09-vote | native | same body and training, v0.8's vote_fam read; isolates the read policy |
| v09-no-replay, v09-random-replay | native | consolidation controls (×16, organ read) |
| v08-candidate | native | the registered predecessor (W1 clamp, vote_fam), paired |
| v06-organ | native | the plain single-system organ (W1 clamp) |
| kv-equal-bytes, reservoir | all three | equal-storage baselines (as v0.7/v0.8) |

- W1 and every suite are unchanged.
- **Seeds 21–25 are fresh.** Dev used 101–108, v0.7 used 1–5 and v0.8 used 11–15.

## Criteria (`analyze_v09.py`)

**Gate rungs and generalization (W1's `analyze_w1`, unchanged):**
- R2, R4, R5 and R6 need all 5 seeds.
- GEN_G1 and GEN_G2 need ≥ 4/5, against the candidate's own frozen and shuffled controls.

**Candidate tokens (≥ 4 of 5 seeds):**

| Token | Pass condition |
|---|---|
| **GEN_G2_BEATS_DIGITAL_GUARDED (PRIMARY)** | G2 ≥ 0.40 AND ≥ max(kv-equal-bytes, reservoir) + 0.15 |
| V09_BEATS_V06_G2 | G2 ≥ v06-organ G2 + 0.10 |
| V09_IMPROVES_G2 | G2 ≥ v08-candidate G2 + 0.15 |
| V09_IMPROVES_A24 | ladder A24 ≥ v08-candidate A24 + 0.10 |
| CONSOLIDATION_EFFICACY_G1/G2 | ≥ 0.40 and ≥ max(no-replay, random-replay) + 0.15 (RELATIVE ONLY) |
| BEATS_EQUAL_STORAGE_G1/G2 | ≥ 0.40 and ≥ kv-equal-bytes + 0.15 |
| ARCHIVE_DISCONNECTED | every seed |

**Why G2 is primary.** The rule is action = (f1 + f2) mod 4, phase ADDITION. Per W1's design, no pairwise coupling,
lookup or linear readout of the cue phasors represents it. The equal-storage digital baselines score about 0 on it.

**Not citable.** W1's unguarded GEN_G2_BEATS_DIGITAL is removed from the printed rungs. A below-chance digital
baseline can manufacture it (v0.7 P1).

**Descriptive only:**
- the read policy (candidate vs v09-vote);
- retention (A after B vs v0.8);
- B per seed;
- revision;
- all arm means.

## Stated prior (from dev seeds 101–104; written so it can be wrong)

| Criterion | P(pass) | Dev basis |
|---|---|---|
| R2 | 0.75 | A ≥ 0.86 on 4/4 (bandit controls at ×16 not run in dev) |
| R4 | 0.25 | organ-read B 0.76 / 0.82 / 0.67 / 0.80; one seed below 0.70 |
| R5, R6 | < 0.05 | revision 0.16 (the gate blocks it); no chaining mechanism |
| GEN_G1 | 0.90 | 0.99 vs controls ≤ 0.34, 4/4 |
| GEN_G2 | 0.55 | organ 0.60 / 0.63 / 0.74 / 0.42 vs controls ≤ 0.32; 4/4, the weakest seed at 0.42 |
| **GEN_G2_BEATS_DIGITAL_GUARDED** | **0.55** | digital about 0; equivalent to G2 ≥ 0.40 |
| V09_BEATS_V06_G2 | 0.45 | +0.33 / +0.24 / +0.21 / −0.05 over v0.6 (dev) |
| V09_IMPROVES_G2 | 0.75 | +0.30 / +0.39 / +0.51 / +0.25 over v0.8 |
| V09_IMPROVES_A24 | 0.45 | +0.18 / +0.12 / +0.19 / +0.00 |
| CONSOLIDATION_EFFICACY_G1 | 0.85 | the organ learns only through replay |
| CONSOLIDATION_EFFICACY_G2 | 0.55 | follows G2 ≥ 0.40 |
| BEATS_EQUAL_STORAGE_G1 | 0.90 | KV about 0.56 |
| BEATS_EQUAL_STORAGE_G2 | 0.55 | KV about 0.02 |
| ARCHIVE_DISCONNECTED | 0.95 | the organ read never touches the archive |

**Expected overall:**
- R2, GEN_G1 and the G1 tokens pass.
- G2 is about a coin flip that leans pass. It is the result that matters.
- R4 likely fails narrowly; R5 and R6 fail.

## Disclosures

1. **The clamp ×16 and the organ read were SELECTED on dev seeds 101–104** (D10, D11, D11b). Selection on dev
   inflates expectations. v0.8's G1 shrank from 0.88 (dev) to 0.835 (registered); similar shrinkage is expected here.
2. **The clamp change is a body change, not a learning rule.** The registered run cannot separate "a better body"
   from "a better organism" beyond the arms above.
3. **The clamp is not a universal improvement.**
   - The online single-system v0.6 learner COLLAPSES at ×16 (dev D10: G1 0.29). It is therefore compared at W1's
     clamp.
   - ×4 loses G2 (D11b).
   - A trained small organ cap at W1's clamp gives no gain (D12), although the implanted equivalent did (C5).
4. **The reciprocity theorem's g\* claim overstated.** The back-action EDGE scales with κ as predicted, but the argmax
   coupling did not move: a noise edge outside the theorem pins it (C5). The registered run does not test the
   theorem.
5. **Earlier bugs:** dev D8's first settle-length run was a no-op patch (kept as a BUGGED log, fixed); v0.8's B1
   harness bug; the A3 encoding bug.

## Claim ceiling

Rung 0, development evidence:
- bounded to this organism, W1's Fourier codes and these splits;
- no capability, growth, substrate-advantage-in-general, retention-over-time or physical-law claim.

A GEN_G2_BEATS_DIGITAL_GUARDED pass would support exactly this: on W1's phase-addition rule, this organism's held-out
G2 accuracy exceeds equal-storage digital baselines by ≥ 0.15 on ≥ 4/5 fresh seeds.

**Hypothesis links** (as v0.7/v0.8):
- LMHYP-0012, `test`, primary;
- LMHYP-0009 and LMHYP-0010, `test`, secondary.
