# Organism v0.5: the honest checkpoint (registered run design)

This is step 1 of the order agreed on 2026-09-27 (`docs/reviews/nursery_reflection_2026-09-26/README.md`):
before any further organ work, measure where the organism stands against the Gate's own comparison arms
(GATE_SCOPED_v0.md §5), on registered seeds.

## The organism

The design is fixed; it was chosen by dev diagnostics on seeds 101–103 only (`artifacts/dev_diagnostics/`).

- **Body:** Stuart–Landau amplitude-phase units on a Hermitian energy, a verified gradient system
  (`smoke_physics.py`).
  - 16 sensory + 16 output units, supercritical;
  - 32 hidden units in 16 registers of 2, subcritical and bistable;
  - inhibition between registers (λ = 1);
  - a random P–H projection (0.3);
  - no direct P–L bonds; L–L and P–P not plastic.
- **Learning:** SegregatedEP, ported from the canon.
  - winner-take-all gated read;
  - universal-vigilance search (ρ = 0.5, up to 8 resets);
  - mismatch-gated writes: EP contrast on the engaged register's bonds (η 0.05, ν 1.0);
  - CRM running-mean keys;
  - commit after 6 consecutive correct engagements, then hold (frozen).
- **Checkpoint:** saves the organism's complete state together with the learner-held register state
  (commitments, key counts).

## Arms

| Arm | Role |
|---|---|
| v05-seg-crm (native, shuffled, frozen) | **rung candidate** |
| gaussian-twin (native, shuffled, frozen) | §5 non-oscillator local learner: the same rule on a linear Gaussian field. It isolates what the oscillator physics contributes |
| v05-no-hold | canon control (never freezes) |
| v05-shared-read | canon control (no winner-take-all) |
| kv-equal-bytes (native, shuffled, frozen) | §5 KV organism: exact store at equal memory bytes (77 entries of 264 bytes vs the organism's plastic couplings) |
| reservoir (native, shuffled, frozen) | a fixed random projection plus an online softmax readout |

**Deferred §5 arms, stated rather than dropped:**

- **Backprop-trained oscillator upper bound:** needs differentiation through the Langevin settle.
- **Heat accounting:** needs a thermodynamic ledger that subtracts frozen-body injection heat.

Both are follow-ups.

## Gate

- **Thresholds:** unchanged.
- **Seeds:** registered seeds 1–5, never touched by v0.5 dev and the same as v0.3's registered run.
- **R3:** tests restart fidelity only.
- **Rungs:** only v05-seg-crm is a rung candidate.
- **Expected by the dev evidence:** the KV store solves W0 (plumbing smoke: A 0.94, A after B 0.90 at 2
  episodes per cue). That is the point of the checkpoint: W0 cannot tell a mind from a cache. Step 2
  upgrades the world.
