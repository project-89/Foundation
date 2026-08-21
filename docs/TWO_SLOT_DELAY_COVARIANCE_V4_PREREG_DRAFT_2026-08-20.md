# Two-Slot Delay Covariance V4 — preregistration draft

Date: 2026-08-20

Status: **DRAFT / CREDIT FALSE / EXECUTION NOT AUTHORIZED**

Backlog parent: `RSCH-d52f196559117e4cef6f`

The exact machine-readable freeze draft is
`docs/TWO_SLOT_DELAY_COVARIANCE_V4_FREEZE_DRAFT_2026-08-20.json`. This prose explains why each
gate exists. Neither file is a WorkSpec, lease, frozen implementation, Candidate, or permission to
draw a number.

## 1. Question

Can a reciprocal two-slot oscillator memory learn a supplied one-transition successor association
when the arrow of time is carried by fixed previous/live ports—and do coordinate-covariant and
one-sided slot interventions behave as the reciprocal-block theorem predicts?

The experiment may support only that narrow toy statement. It cannot establish temporal discovery,
unseen-edge generalization, an asymmetric learned current, certified EP-to-ridge equality, N2,
hardware, a Nursery event, or a Living Mind.

## 2. Immutable scars

The original teacher-lattice pilots are commits `a83bbee085ef683a1cd28044f3ea43159de1feef`
and `bbcdab4baffac40423d07485bbbc4b3a8912c9ed` in the historical coherence-lattice tree.

The later V3 Candidate `66e22fa7` is not a near-pass. It is an immutable `INVALID-WRITE` result:
the scramble arm produced `[23,23,24,24,23,24,24,24,23,23]` writes against 24 required per unit.
Its nominal SWAPPED arm nevertheless retained mean fidelity `1.00` for Hebbian learning and `0.93`
for the EP-shaped arm. That is the expected signature of swapping the stored coordinates and the
external ports together: a conjugate description, not a destructive null.

V4 does not repair or rerun V3. It changes the scientific question and preserves the failure.

## 3. Frozen mechanism

The teacher is a reciprocal ten-node ring with five winding labels `[-2,-1,0,1,2]`. Forward order
is the five-cycle `w ↦ w+1 (mod 5)` in that label order; reverse order is its inverse. The student
has two typed sixteen-node slots:

- `P`: the previous-register role;
- `L`: the live-register role.

Normal training presents `(b_t,b_{t+1})` at `(P,L)`. Normal query clamps `b_t` at `P` and reads only
`L`. Port identity is fixed before any run. The student coupling is one real reciprocal matrix. Each
unordered pair update is computed once and mirrored; independently computed directed entries followed
by post-hoc averaging are forbidden.

The bank is deliberately a five-cycle rather than the exposed three-cycle. All five logical edges
are trained. Held-out evaluation means fresh starts, phases, jitter, and teacher trajectories—not an
unseen edge. That ceiling is part of the result, not fine print.

## 4. The intervention algebra

For an oriented supplied map `T`, the reciprocal carrier is

\[
R_T(p,\ell)=(T^\dagger\ell,Tp).
\]

Therefore:

1. Normal `P`-clamp/`L`-read returns `Tp`.
2. Swapping the stored coordinates **and** the clamp/read ports returns the same `Tp`. V4 requires
   query-by-query agreement after canonical unpermutation. This is a preservation control.
3. Swapping training coordinates only, or read ports only, exposes `T†p`. On the five-cycle,
   `T†` is the reverse cycle and never equals the forward successor. These are the destructive
   controls that can actually bite.

The other controls are live/live pairing, balanced time-shuffled targets, cue-only permutation,
and no write. None is allowed to mutate port semantics silently.

## 5. No more missing writes

Each ordinary trained unit/arm has exactly 40 expected write IDs:

```text
unit / arm / pass(0..7) / source_label(-2..2)
```

Every accepted write records the previous/live labels, teacher validation, `K_before`, `delta`, and
`K_after` SHA-256 values, reciprocity result, and write-applied bit. The observed ID set must equal
the expected Cartesian product exactly, with a continuous hash chain and no missing, duplicate,
extra, retried, or replacement writes. A failed teacher transition is logged, never retried, and
makes the ordinary arm `INVALID-WRITE`.

A disposable mutant deletes the lexicographically final write. It must be rejected as
`INVALID-WRITE-SENTINEL` before scoring. A second mutant changes one directed matrix entry and must
be rejected as `INVALID-RECIPROCITY`. If either corpse walks through the gate, the validator—not the
science—is invalid.

## 6. EP boundary

The EP arm uses the centered convention

\[
\frac{O_- - O_+}{2\,\text{nudge}}.
\]

It must emit free, minus, plus, settle, sampling, calibration, observation, projection, device-write,
and EP/local-gain-alignment telemetry. The companion formal candidate proves that these debts add to
the exact update residual. It also proves why an additional alignment receipt is necessary: a thermal
expected-loss gradient is not definitionally the ridge-protected local correction gain.

Consequently this experiment may compare a centered-EP-shaped write with the Hebbian association,
but may not call the EP write a protected Nursery update merely because successor fidelity is high.

## 7. Freshness and inference

Twenty-four independent units use IDs `1000..1023` under the never-used namespace
`two-slot-delay-covariance-v4-20260820-frozen`. Seeds are hash-derived per logical stream. The preflight
may verify derivation, uniqueness, excluded-namespace separation, and noncollision with literal pilot
seeds `[7,17,27]`; it may not simulate, score, preview, discard, or replace a seed.

Each unit contributes one fidelity per arm from 50 balanced queries. Queries are repeated observations,
not 1,200 independent trials. The exact chance reference is `1/5`. Gates use unit-level bootstrap
intervals and exact one-sided sign tests with Holm correction. No fidelity threshold is copied from
V3; the primary bar is a lower confidence bound strictly above the five-label chance level.

The simultaneous covariance gate is stronger than “not significantly different”: decoded labels,
ties, commanded teacher labels, canonicalized learned matrices, and logical write records must match
their paired normal arm after slot unpermutation. Raw phase tolerances must be derived from the frozen
floating-point operation graph before implementation review, never fitted from the Candidate.

For each one-sided swap, reverse-map fidelity must exceed forward-map fidelity and reverse fidelity
must exceed chance. This directly tests the adjoint prediction rather than asking only for generic
performance loss.

## 8. Required lifecycle

Before any execution, a successor must provide all of the following:

1. a governed WorkSpec naming exact read/write paths and this draft’s reviewed successor;
2. a frozen implementation and validator with fresh hostile review;
3. an exact environment/container identity and a derived raw-phase tolerance;
4. a seed-only preflight that cannot settle or score the model;
5. a one-shot execution lease and immutable output target;
6. independent results review and adjudication.

The lawful terminal labels are ordered fail-closed:
`INVALID-ENVIRONMENT`, `INVALID-SEED`, `INVALID-EXECUTION`, `INVALID-WRITE`,
`INVALID-RECIPROCITY`, `INVALID-VALIDATOR`, `NEGATIVE`, and finally `SUPPORTED-TOY`.

The little machine does not get to say “I learned a sequence” merely because a number looks pretty.
It must show every write, keep the carrier reciprocal, survive controls that know the difference
between a relabeling and a wound, and state exactly where the arrow entered.
