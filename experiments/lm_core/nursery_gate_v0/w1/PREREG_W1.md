# World W1, first registered run: the triadic binding organ against a cache (pre-registration)

**Status:** frozen before the registered run. This is step 2 of the order agreed with Michael on 2026-09-27, run as
the lean W1: phase-binding generalization, plus R5 revision, R6 chaining and a small capacity ladder, with W0 organ
tuning paused.

## Why W1

At equal bytes, a KV store essentially solved W0: A 0.98, and A after B was lost only to FIFO eviction. W0 could not
tell a mind from a cache. W1 (`../world1.py`) restores the Gate's action-contingent world, and adds two tests that a
cache cannot pass trivially:

- a capacity ladder;
- compositional generalization to held-out factor combinations.

The codes are Z4 Fourier patterns, so the rule G2 = (f1 + f2) mod 4 is phase addition. That is the group operation
the U(1) substrate natively composes (`GaugeRooting.lean`: phases compose by sum, never by product).

## Organism v0.6 and its learner (`organism_w1.py`, `learners_w1.py`)

**The binding organ.** It adds one energy term:

    H_T = −Re Σ_{i∈L, j<k∈P} T_ijk conj(w_i) w_j w_k

- At a locked optimum it places θ_j + θ_k + arg T on the output.
- The dynamics stay a gradient system, and T's EP estimator is the contrast of the triple moment.
- It was proposed in intake `NURSERY_GENERALIZED_LEARNING_SHARED_CAUSAL_MODES_2026-08-26.md`. That proposal is the
  charge-0 form; this organ is the charge-1 form, and the EAR clamp fixes its frame.

**Learning (RewardSegEP).**

- The world returns only success or failure for the action MOUTH decodes.
- On success: one symmetric EP contrast toward the taken action. T's rate is η_T = 0.002.
- On failure: depression of the resonant register's output bonds, and the write gate reopens (the Growth Gate V1
  revision rule).
- **Heterosynaptic pruning of T** (κ_T = 0.04).

Every one of these choices was fixed on dev seeds 101–103 only; see `artifacts/dev_w1/README.md`. Each came from a
dev finding:

1. The draft's "away" nudge reinforces the failed action, because MOUTH is global-phase invariant.
2. η_T = 0.05 saturates the output.
3. Hebbian accumulation over 10 of 16 combinations anti-generalizes: the residual equals minus the held-out
   complement.
4. Pruning fixes it. The noise-free decode of the learned T is correct on every held-out combination.
5. T depression on failure passes R5 but wrecks everything else (the shared carrier), so it is off.

## Arms (`gate_w1.py`)

| Arm | Roles | What it is |
|---|---|---|
| **v06-organ** (CANDIDATE) | native, shuffled, frozen | the binding organ alone; the hidden population is reduced to one silenced pair |
| v06-bind | native | reference: the v0.5 body (16 registers) plus the organ |
| v05-reward | native | reference: the v0.5 body with the same reward learner, no organ |
| kv-equal-bytes | native, shuffled, frozen | exact FIFO store of (cue, action, reward) at the candidate's 35,600 plastic bytes (134 entries) |
| reservoir | native, shuffled, frozen | random complex features and a REINFORCE softmax policy |

- **Shuffled:** the reward is drawn at the chance rate 0.25, independent of the action, from a dedicated RNG.
- **Frozen:** no plasticity.
- **Deferred §5 arms** (still): the backprop upper bound and heat accounting. The Gaussian twin is not re-run; it
  collapsed on W0.

**Seeds:** 1–5. **Budget:** 96 episodes per cue in every suite. Each suite uses a fresh organism.

## Criteria (frozen; `analyze_w1.py`)

**Gate rungs.** These use the GATE_SCOPED_v0 thresholds, and a rung needs ALL seeds to pass.

| Rung | Pass condition |
|---|---|
| R2 | bandit A ≥ 0.70, and A − max(frozen A, shuffled A) ≥ 0.20 |
| R4 | B meets R2 against its own controls, and A after B − A_pre ≥ 0.80 × gain_A (with gain_A > 0) |
| R5 | see below |
| R6 | chained x → a(o(x)) ≥ 0.50, and ≥ 0.15 above max(A-only, B-only) |

R5 has four parts, all required:

- after 10 episodes of the changed cue, its new-rule accuracy is ≥ 0.70;
- the other cues move < 0.10 (mean absolute change);
- after an idle delay and a byte-exact restore, the new rule is still ≥ 0.70 (no resurrection);
- the frozen control's new-rule accuracy stays < 0.70.

R3 restart fidelity was established at W0. W1 uses an in-process byte-exact restore only, inside R5.

**Generalization.** These are not Gate rungs; an arm passes with ≥ 4 of 5 seeds.

- **GEN_G1 and GEN_G2:** held-out accuracy ≥ 0.40 (chance 0.25 + 0.15), and ≥ 0.15 above max(frozen, shuffled)
  held-out.
- **GEN_G2_BEATS_DIGITAL:** the candidate's G2 held-out is ≥ max(KV, reservoir G2 held-out) + 0.15 on the same
  seed.

**Ladder.** Accuracy at A12 and A24, with the R2 criterion applied at each size. This is reported as description.

## Stated prior (dev seeds 101–102; written so it can be wrong)

| Criterion | Prior |
|---|---|
| v06-organ R2 | **PASS** (dev A 0.965 on both seeds) |
| v06-organ R4 | **FAIL** (the organ is a shared carrier; dev A after B 0.29) |
| v06-organ R5 | **FAIL** (dev: one seed of two) |
| v06-organ R6 | **FAIL** (no path from the organism's own outcome state back to action; the expected fail named in the draft) |
| **GEN_G1** | **PASS** (dev held-out 0.93–0.94, where KV was 0.47–0.56 and the reservoir 0.58–0.73) |
| **GEN_G2** | **uncertain, predicted FAIL** (dev held-out 0.53 on one seed and 0.23 on the other). The organ learns the addition law under supervision (noise-free decode 1.0), but under reward alone it generalizes on only some splits. |
| KV and reservoir | G2 held-out **below chance** (dev 0.00–0.06); KV fails R4 by eviction |

## Claim ceiling

Rung 0: development evidence only. The run reports, per arm and per rung, how organism v0.6 and the comparison arms
do on W1 at the frozen thresholds. It makes no capability, growth, substrate-advantage, retention-over-time or
physical-law claim.

A generalization pass would support only this statement:

> This organ, trained by reward on 10 factor combinations, answered held-out combinations above chance and above its
> controls on this world's Fourier codes.

It would not say anything about generalization in general.

Hypothesis links:

- **LMHYP-0009** (learn B without erasing A): R4, relation `test`, primary.
- **LMHYP-0010** (selective revision): R5, relation `test`, secondary.
