# Canonical Living Mind organism build contract v1.2 — fresh contract review

## Verdict

**PASS** for the exact submitted `LMWORK-0035` design-only amendment.

V1.2 closes the sole surviving v1.1 FATAL seam. It replaces the generic
consequence record with one immutable WORLD production object plus a sorted,
set-exact array of target-specific delivery receipts; freezes the logical
action-cycle recurrence and forbids same-epoch consequence laundering; and
states an exact, separately reviewed LM-ARCH-V3 timing delta without editing the
architecture. Every other v1.1 closure remains inherited unchanged.

This PASS authorizes only the next separately registered architecture-delta
proposal. It grants no implementation, execution, evidence, integration,
capability, organ, adapter, or rung credit.

## Exact identity and review role

- Packet / work: `LM-CORE-RIG` / `LMWORK-0035`
- Question key: `INTEGRATION:CANONICAL_ORGANISM:BUILD_CONTRACT_V1_2`
- Submission event:
  `20260812T034531Z-LM-CORE-RIG-decision-eb9ebfc1175b`
- Submitted HEAD / tree:
  `d0015dec5024d0c2814e5e70da9c57e4529a8513` /
  `bce009a27c9729a292064a6754d7605b01152d15`
- Exact review-start HEAD / tree:
  `468e6aa35f7ba0fd6e20ce7009d751c112c1273c` /
  `8254b5fec60a2852236db710fecdd44b312b59bc`
- Source-only contract commit / tree:
  `d1c4b03079f2b9a301047535b76e4d7b695f6950` /
  `74219118758ceb149ac589bac909123333549e0b`
- Source parent: `5b6b8e0a78d0f36e40972ac54582be6ccf279bd0`
- Contract blob / SHA-256 / bytes / lines:
  `11442fd13230acacbd61cdf7d3f63571f680c6b5` /
  `dc34ce0d63e8c1132d7b85ffce0686d17338240b1d074869745f7898b56b5ed6` /
  `13,353` / `250`
- Referee session:
  `20260812T040453Z-fresh-lm-core-software-referee-1c008afa`

The control-plane tooling records this review under the assigned
`built_rig_referee` role and `software` review kind. Its content is a static
contract review only: no rig, implementation, fixture, qualification, runner,
seed, or scientific object was created or executed.

The source commit adds only the v1.2 contract. The submission descendant adds
only the work submission, author handoff, and `ready` to `submitted` registry
mutation. The later review-pause descendant adds only its immutable handoff.
V1, v1.1, both prior FATAL reports/events, Nursery v1, and the architecture are
unchanged.

## Target-specific receipt attack

The replacement is complete at design level:

| hostile case | disposition |
| --- | --- |
| one generic object reused at C1/C2/C5 | Rejected. `WorldDeliverySet` contains one production and exactly one receipt per reviewed consumer; key-set equality, sorting, uniqueness, schema, and digest checks precede every read. |
| wrong recipient or port | Rejected. Recipient organ and port are hashed receipt fields, and the three matrix rows are explicitly non-interchangeable even when projected payload bytes match. |
| wrong source/delivery epoch or same-epoch laundering | Rejected. Every receipt binds `source_epoch=e`, `delivery_epoch=e+1`; an epoch-e WORLD value is forbidden from any prior-consequence input in epoch e. |
| wrong clock, phase, or latency | Rejected. Producer/consumer clocks, basis clock, one-tick bounds, delivery mode, phases, and ordering are target-bound; the matrix separately freezes C1, C2, and C5 delivery. |
| missing or adjacent parent | Rejected. Production binds decision, MOUTH action, WORLD transition, prior WORLD state, observation parent, and the nonempty sorted transition-parent set; receipt binds that exact production and read-from parent. |
| replay or swapped adjacent cycle | Rejected by the frozen recurrence, action/transition hashes, epoch pair, receipt identity, parent graph, exact current consumer set, and mandatory fully resealed restart/action/lineage/delivery-epoch attacks. |
| missing, extra, duplicate, or partial target inventory | Rejected before recipient access by exact reviewed-consumer set equality and one receipt per target. |

The payload projection cannot be reconstructed, defaulted, independently
signed, or evaluator-authored. Its source, schema, projected bytes, and receipt
are independently domain-separated and recomputed. This closes the supplied-
outcome and generic-recipient ambiguity without turning audit metadata into
organism memory.

## Epoch recurrence attack

The frozen logical recurrence is:

```text
Decision_e -> MOUTH_e -> WORLD transition_e -> delivery receipts_{e+1}
```

Here `e` is explicitly the action-cycle lineage epoch, not a same-C5
combinational permission. Decision, gate, rendered action, WORLD transition,
production, and each delivery retain distinct event identities and registered
clock-edge receipts while sharing the action-cycle identity. The canonical
`IF-AGENCY-MOUTH-DECISION` and `IF-MOUTH-WORLD` transport metadata remain in
force. Thus the recurrence does not collapse their existing next-epoch edges.

Same-epoch consequence use, adjacent-cycle substitution, restart replay,
cross-action reuse, and a delivery whose parent transition belongs to another
cycle are all explicit hard failures. No builder remains free to infer an epoch
or silently stage/redeliver a generic value.

## Deferred architecture delta

The current architecture is accurately identified as contradictory: its
`TEMPORAL.outcome` target remains C5/same-epoch while Nursery requires the
immediately following C1. Section 4 gives an exact narrow successor operation:

1. change only `TEMPORAL.outcome` port clock C5 to C1;
2. change only that EX-OUTCOME target to consumer C1, next-epoch,
   before-C1-read, previous-epoch-value, retaining WORLD C5 and one tick;
3. retain `THOUGHT.outcome_history` at C2 next-epoch;
4. retain `AGENCY.outcome` at C5 but change its delivery/order to next-epoch /
   previous-epoch-value; and
5. add no staging port, alternate channel, optional latency, organ, clock, or
   generic delivery object.

That delta exactly matches the v1.2 target matrix and names the separate
LM-ARCH-V3 review boundary. Protocol-only or architecture-only timing changes
remain forbidden. Until the architecture descendant receives its own fresh
review, companion/build work is blocked.

## Preservation and disposition

V1.2 wholesale-inherits the repaired three-projection state grammar, canonical
C0-C5 meanings, AGENCY/MOUTH/WORLD ownership, exact Nursery profile and
required-port constants, retained-state-to-THOUGHT-to-AGENCY route, shared-
nuisance/intervention split, child-lineage ablation law, and deny-by-default L0
boundary. Its closure and hostile tables explicitly forbid weakening any of
them. No scientific task, mechanism equation, organ set, state projection,
feature flag, ablation, RNG law, or evidence ceiling changes.

The next lawful action is a separately scoped LM-ARCH-V3 proposal containing
only the exact section-4 delta, followed by a new fresh review. Only an accepted,
content-bound architecture descendant may support a separately registered
machine-companion/build contract. Nursery remains non-executable.
