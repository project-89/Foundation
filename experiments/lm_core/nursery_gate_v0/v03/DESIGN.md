# Nursery organism v0.3: design

v0.3 grows the same organism. It adds new organs and structure; it is not a new carrier. The world, cues,
decoder, EP rule family, operating point and Gate thresholds are all inherited from v0.2. The v0.2 files one
level up stay unchanged, so the registered milestone-1 run remains reproducible at HEAD.

## Why v0.3 (what the v0.2 diagnostics showed, 2026-09-26, creditless)

1. **The flat v0.2 body is capacity-bound.** It has 32 oscillators, none hidden, so each output settles to
   the angle of a real-weighted sum of input phasors. That is essentially a linear phase readout.
   - A *designed* least-squares coupling (non-native, existence check only) reaches 0.68 to 0.80 on 6
     associations, about 0.56 on the 12 A+B associations, and near chance by 24–96.
   - So R4 is out of reach for this body regardless of the learner.
2. **The native learner was under-trained, not broken.** At 7x the milestone-1 budget it reaches 0.69 to
   0.81 on A, and it moves toward the designed solution (cosine about 0.78). Its couplings stayed tiny
   (|K| ≤ 0.4, against a cap of 6).
3. **Canonical NPD was 0 in every arm.** Learning grew no nested structure; dense learned couplings collapse
   into a single phase-locked block.

These results line up with the program's foundations. Coherence capital C = I_phase · rho, with
rho = N·K̄·B_fb·(1 + β·NPD), grows through both alignment and structural richness. Full coherence forces
NPD = 0 (`NestedDepth.lean`, `not_splits_of_coherent`). The NestedDepth reframe states that deep NPD *is*
native pattern separation: "a tree of distinguishable basins... from structure, not from an encoder."

## What grows

| Organ | v0.2 | v0.3 | Formal anchor |
|---|---|---|---|
| BODY | 16 P + 16 L, real symmetric K | + a hidden population H (32 oscillators); Hermitian coupling option | Hermitian drift = −∂H/∂θ (`smoke_test.py`); real case identical to v0.2 |
| STRUCTURE | all-to-all | *dense* H, or *modular* H: 4 modules of 8, dense inside, 2 random links per module pair, positive intra-module seed (each module can lock into a meta-oscillator) | NPD definitions (`NestedDepth.lean`); `NestedAddressCount.lean` (representational ceiling only) |
| COUPLING | real K_kj = K_jk | Hermitian C_kj = conj(C_jk): a bond magnitude plus an antisymmetric phase offset | `Cancellation.lean` (a real antisymmetric part is invisible); `NonreciprocalFlow.lean` (directed real K has no energy); `docs/DELTA_QUESTION_2026-07-08.md` + `Zeeman.lean zeemanEarPhaseEP` (Hermitian offsets keep an energy and are EP-trainable) |
| LEARNING | centered EP on Re⟨z z^H⟩ | same rule. Real bodies keep Re(M); Hermitian bodies use the complex contrast; hidden units are free in all phases (Boltzmann form) | F1 `CoherenceContrastKL` for the real finite case. The Hermitian case is linear in the energy, which the general finite-ensemble `finiteTempEP` covers; the continuum caveat of the 2026-09-22 review applies equally to both |
| INSTRUMENT | none | coherence capital readout: canonical C, I_phase, rho, NPD, K̄, B_fb from a vendored, hash-checked `canon_metrics.py`; plus a declared meta-oscillator readout (group lock, meta-PAS). Measured at every learning checkpoint, in both cue-driven and resting states | LT-01 Def 1.7, 1.10, 2.1; `UniversalCoherenceProduction.lean` |

## Arms (registered run)

Six bodies form a 3 × 2 factorial:

| | real | Hermitian |
|---|---|---|
| flat (v0.2 body) | flat-real | flat-herm |
| dense hidden (64 oscillators) | dense-real | dense-herm |
| modular hidden (64 oscillators) | modular-real | modular-herm |

- Every body has its own plasticity-frozen and outcome-shuffled controls, grown from the same initial body
  and seed.
- *flat → dense* isolates the hidden population.
- *dense → modular* isolates nested structure at equal oscillator count. Edge count differs (the modular
  body has fewer H–H bonds), so this is not LMHYP-0031's fully matched surface.
- *real → Hermitian* isolates the bond phase offset.

## Gate (thresholds unchanged; the v0.2 review findings reconciled to GATE_SCOPED_v0.md)

- **gain** = A accuracy after learning A, minus the same organism's own pre-learning accuracy.
- **R2:** A ≥ 0.70, and A beats the larger of the frozen and shuffled controls by ≥ 0.20 (same body, same seed).
- **R3:** at least 90% of the gain is retained through delay plus a real process restart. The restart
  answers must be byte-identical to both the in-process restore and the pre-kill organism.
- **R4:** B meets R2's criterion, including its margin over controls, and A keeps ≥ 80% of its gain.
- A rung passes only if all 5 seeds pass.

## Capital readouts (observational, no rung)

- **Growth curve:** C and each of its factors per checkpoint (pre, after R1, every 16 episodes per cue
  through A, after the delay, every 16 through B), in cue-driven and resting states.
- **Question:** does learning raise capital or any of its factors? Is NPD ever above 0? Do modules act as
  meta-oscillators (group lock near 1) that are not all synchronized (meta-PAS below 1)?
- **Declared adaptations of the canon instrument:**
  - K̄ and B_fb are computed on |C|.
  - NPD's gate is the canon's in-phase test, so a Hermitian pair locked at an offset reads as unlocked.
  - β_npd = 0.1 is the canon's named free postulate, so every factor is reported separately.

## Operating point

- **Inherited from v0.2:** dt 0.01, β 20, clamp 6, cap 6, 856-step EP phases, 800-step queries, ν 0.1,
  decay 0.01, 4 chains per episode, 24 evaluation repeats, 2000-step delay.
- **Chosen by the development pilot (`pilot.py`, dev seeds 101–102, rule fixed before running):** the
  shared **η = 0.05** and the hidden initial coupling scale **0.1** (`artifacts/dev_pilot/README.md`).
- **Fixed in advance:** a budget of 96 episodes per cue for A and for B. The milestone-1 budget (16) was far
  too short.

## Not in v0.3

- Autonomous growth: adding or removing oscillators or bonds.
- NPD-gated writes and capital-driven plasticity.
- Oracle and scaffold arms (their v0.2 results stand).
- R5/R6, and action-contingent consequences.
- The fully matched LMHYP-0031 surface, and a capacity ladder beyond 12 associations.
