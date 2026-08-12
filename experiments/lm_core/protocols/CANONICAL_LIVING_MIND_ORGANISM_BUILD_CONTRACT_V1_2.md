# Canonical Living Mind organism build contract v1.2 — delivery amendment

**Status:** design-only amendment. No architecture mutation, machine companion,
implementation, runner, fixture, seed, pilot, scientific execution, result,
evidence transition, integration, capability, or rung credit.

**Work item:** `LMWORK-0035` under packet `LM-CORE-RIG`

**Authority:** Foundation commit
`5b6b8e0a78d0f36e40972ac54582be6ccf279bd0`, tree
`4654671229666dfed2c17fe52fc9107a6a3e0942`

**Author session:** `20260812T033718Z-claude-fable-92d2d84d`
**Claim receipt:** `20260812T033807Z-LMWORK-0035-a16e8457`

This is the narrow successor to
`CANONICAL_LIVING_MIND_ORGANISM_BUILD_CONTRACT_V1_1.md`. V1, v1.1, both official
`FATAL` reviews, their events, and `NURSERY_GROWTH_GATE_V1.md` remain immutable.
Where this amendment is silent, every v1.1 obligation governs unchanged. Where
it speaks, it replaces only v1.1's singular `PriorWorldConsequence` and its
clock/delivery prose. No other seam is reopened.

## 1. Authority ceiling and wholesale inheritance

A passing review authorizes at most a separate architecture-delta proposal and,
after that delta is independently accepted, a separately registered machine
companion/build specification. It authorizes neither edit here. Nursery remains
the first scientific target and remains non-executable.

All v1.1 normative clauses, hard stops, and review attacks are incorporated by
reference. In particular, these seven closures are wholesale requirements:

1. `Decision` is never caller supplied; AGENCY alone selects it, MOUTH alone
   renders it, and WORLD alone produces consequences after the rendered action.
2. `OrganismState` has exactly the three disjoint Nursery projections:
   `immutable_identity_config`, `durable_learning_payload`, and
   `causal_execution_metadata`; ephemeral buffers remain in the third.
3. C0–C5 retain their canonical meanings; C4 is homeostatic schedule adaptation
   and is never renamed readout.
4. The sole target is exact `PROFILE-NURSERY-GROWTH-V1`, including its enabled
   and disabled sets, identity-bound noninformative constants, complete required-
   port closure, and RETENTION→THOUGHT→AGENCY→MOUTH→WORLD route.
5. Shared nuisance uses the arm-, lineage-, control-, and pair-free Nursery key;
   intervention randomness, if later authorized, uses a separate named domain.
6. An ablation is an external parented child-lineage intervention preserving
   immutable identity; a feature change is a new configured lineage.
7. LANGUAGE/L0 is absent in Nursery; any later L0 boundary is deny-by-default
   with the exact v1.1 input, output, resource, and parent closure.

The exact profile constants, external-work accounting, goal restriction, state
partition, owner/read allowlists, action arbitration, RNG grammar, control
lineages, L0 denial, build ladder, and evidence ceiling remain v1.1 bytes in
force. A future builder may not reinterpret this incorporation as discretion.

## 2. Production object and target-specific receipts

The optional step input formerly named `PriorWorldConsequence?` is replaced by
`WorldDeliverySet?`. It is absent only at lineage birth. Otherwise it contains
one immutable WORLD production object and exactly one receipt for each declared
consumer; there is no generic consequence record.

```text
WorldConsequenceProduction = {
  schema = "foundation.world-consequence-production.v1.2",
  producer = {organ = WORLD, port = outcome, clock = C5},
  source_epoch = e,
  source_decision = {decision_id, decision_event_sha256},
  source_action = {
    action_id, action_event_sha256,
    payload_schema_sha256, payload_sha256
  },
  world_transition = {
    world_transition_id, world_transition_event_sha256,
    transition_parent_event_sha256s
  },
  observation_parent_sha256,
  consequence_payload_schema_sha256,
  consequence_payload_sha256,
  production_event_sha256
}

WorldDeliveryReceipt = {
  schema = "foundation.world-delivery-receipt.v1.2",
  receipt_id,
  source_consequence_sha256,
  producer = {organ = WORLD, port = outcome, clock = C5},
  source_epoch = e,
  delivery_epoch = e + 1,
  source_decision = {decision_id, decision_event_sha256},
  source_action = {
    action_id, action_event_sha256,
    payload_schema_sha256, payload_sha256
  },
  world_transition = {
    world_transition_id, world_transition_event_sha256,
    transition_parent_event_sha256s
  },
  recipient = {organ, port},
  producer_clock = C5,
  consumer_clock,
  latency = {basis_clock, min_ticks = 1, max_ticks = 1, delivery},
  phase = {producer_phase, consumer_phase, ordering},
  projected_payload_schema_sha256,
  projected_payload_sha256,
  read_from_parent_sha256,
  receipt_sha256
}
```

Every `*_sha256` is lowercase 64-hex SHA-256 over the named immutable bytes.
`transition_parent_event_sha256s` is a nonempty, duplicate-free, bytewise-sorted
array containing at least the exact MOUTH action event and the prior WORLD-state
event; the transition event itself binds that array. The decision and action
identities must match their parent events. The projected payload must be a
schema-legal projection of the one source consequence, never a reconstructed,
defaulted, evaluator-authored, or independently signed value.

`receipt_sha256` is
`SHA256("FOUNDATION/WORLD-DELIVERY-RECEIPT/V1.2\0" || JCS(receipt_without_receipt_sha256))`,
where `JCS` is RFC 8785 canonical JSON encoded as UTF-8. The production digest
uses the parallel domain
`FOUNDATION/WORLD-CONSEQUENCE-PRODUCTION/V1.2\0`. Path location, object identity,
and an author's assertion grant no authority without recomputation.

The complete receipt array is sorted by
`(delivery_epoch, consumer_clock order C1<C2<C3<C4<C5, recipient.organ,
recipient.port)`. Its key set is exactly the reviewed consumer set. Missing,
extra, duplicate, unsorted, schema-invalid, or digest-invalid receipts fail
closed before any recipient read.

## 3. Frozen recurrence and delivery matrix

The logical action-cycle recurrence is exactly:

```text
Decision_e -> MOUTH_e -> WORLD transition_e -> delivery receipts_{e+1}
```

Here `e` is the action-cycle lineage epoch, not permission for a combinational
C5 read. Each decision, gate, MOUTH render, WORLD action consumption, transition,
production, and delivery retains its own event identity and registered clock-
edge receipt. The two action-path arrows preserve the canonical interface
transport metadata; all events also bind the shared action-cycle epoch `e`.

`MOUTH_e` parents the exact `Decision_e` and matching gate. `WORLD transition_e`
parents the exact MOUTH action. The production object parents that transition,
action, and decision. Every delivery receipt parents that production object and
names `source_epoch=e`, `delivery_epoch=e+1`. No object from epoch `e` may enter
a prior-world-consequence input in epoch `e`.

Subject to the separately reviewed architecture delta in §4, the complete
target matrix is:

| recipient | source → delivery | latency | phase/order |
| --- | --- | --- | --- |
| `TEMPORAL.outcome` | `C5_e → C1_{e+1}` | one C5-to-next-C1 interval, `next_epoch` | `after_C5_commit → before_C1_read`, `previous_epoch_value` |
| `THOUGHT.outcome_history` | `C5_e → C2_{e+1}` | one tick, `next_epoch` | `after_C5_commit → before_C2_read`, `previous_epoch_value` |
| `AGENCY.outcome` | `C5_e → C5_{e+1}` | one tick, `next_epoch` | `after_C5_commit → before_C5_read`, `previous_epoch_value` |

Each row has a distinct receipt and projected payload digest. A C1 receipt
cannot satisfy C2 or C5; a C2 receipt cannot satisfy C1 or C5; a C5 receipt
cannot satisfy C1 or C2. Matching payload bytes do not make receipts
interchangeable. Recipient, port, source epoch, delivery epoch, source action,
transition parents, clocks, latency, phase, schema, and digest must all match.

## 4. Exact later LM-ARCH-V3 delta — stated, not applied

The current `program/architecture/living_mind.json` remains authority and is not
edited by this work. It currently conflicts with Nursery's delayed-credit law.
A separate LM-ARCH-V3 lane must review and atomically apply this exact narrow
delta before any companion/build work:

1. In organ `TEMPORAL`, input port `outcome`, replace `clocks: ["C5"]` with
   `clocks: ["C1"]`; change no other TEMPORAL port or clock declaration.
2. In exogenous channel `EX-OUTCOME`, target `TEMPORAL.outcome`, replace
   `consumer_clock: "C5"` with `"C1"`; keep producer `WORLD.outcome` at C5;
   keep `min_ticks=max_ticks=1`; replace `delivery: "same_epoch"` with
   `"next_epoch"`; replace `consumer_phase: "before_C5_read"` with
   `"before_C1_read"`; replace ordering `"same_epoch_after_producer"` with
   `"previous_epoch_value"`.
3. In the same channel, leave `THOUGHT.outcome_history` at C2 with its existing
   `next_epoch`/`previous_epoch_value` law.
4. For `AGENCY.outcome`, retain consumer clock C5 and one tick, but replace
   `same_epoch` with `next_epoch` and `same_epoch_after_producer` with
   `previous_epoch_value`; its phases remain `after_C5_commit` and
   `before_C5_read`.
5. Add no staging port, alternate outcome channel, optional latency, new organ,
   new clock, profile flag, or generic delivery object. Bind the reviewed
   descendant's commit/tree/schema identities in the later build specification.

Until that separate delta passes fresh review, the architecture/protocol split
is an explicit blocker. This document is not authority to perform the edit.

## 5. Closure table

| inherited finding | v1.2 disposition | forbidden regression |
| --- | --- | --- |
| v1 F1: external decision/untyped outcome | AGENCY/MOUTH/WORLD ownership remains; production plus per-target receipts replace the generic record | caller decision, evaluator consequence, default, mismatched parent |
| v1 F2: four state partitions | exact three v1.1 projections unchanged | fourth partition, omitted/duplicated leaf, metadata as memory |
| v1 F3: renamed C4 | canonical C0–C5 unchanged; only declared delivery edges differ after §4 review | readout called C4 or undeclared staging clock |
| v1 F4: wrong profile/missing route | exact Nursery partition, constants, port closure, and retained→THOUGHT→AGENCY→MOUTH route unchanged | alias profile, bypass, informative constant, unbound port |
| v1 F5: arm-keyed nuisance | exact shared nuisance and separate intervention domains unchanged | arm/lineage key, cursor, adapter RNG |
| v1 F6: identity-mutating ablation | exact external parented child-lineage law unchanged | feature mutation called ablation, rejoin, control-ID read |
| v1 F7: L0 truth tunnel | LANGUAGE absent and later deny-by-default closure unchanged | hidden truth, state, network, filesystem, IPC, unparented output |
| v1.1 delivery FATAL | target-specific immutable receipts, recurrence, and exact later architecture delta are frozen in §§2–4 | generic reuse, same-epoch laundering, replay, clock split |

Every row is a design obligation only. None demonstrates implementation,
scientific validity, integration, autonomy, learning, memory, or capability.

## 6. Mandatory hostile cases and hard stops

A fresh FATAL-capable reviewer must reject these cases even when every digest is
resealed consistently around the mutation:

1. one generic receipt is reused for C1, C2, and C5 consumers;
2. recipient organ or port is changed while payload bytes remain equal;
3. source or delivery epoch is off by one, omitted, or swapped;
4. epoch `e` WORLD truth reaches TEMPORAL, LEARNING, THOUGHT, or AGENCY as a
   prior consequence during epoch `e`;
5. a decision, MOUTH action, WORLD transition, prior WORLD state, or declared
   transition parent is missing or belongs to an adjacent action cycle;
6. basis clock, min/max ticks, delivery mode, phase, or realized latency differs
   from the target matrix;
7. a valid old receipt is replayed after restart, across action IDs, across
   lineages, or into a later delivery epoch;
8. protocol timing is updated while architecture timing remains old, or vice
   versa;
9. adjacent `Decision`, MOUTH action, WORLD transition, or target-delivery
   objects are swapped while all unrelated fields are resealed;
10. two recipients share `receipt_id` or one projection is accepted without
    recomputing its schema, source, and receipt digests;
11. a staging buffer, caller path, external score, evaluator truth, or alternate
    outcome channel is used to bridge the clock mismatch;
12. any v1.1 closure, predecessor byte, scientific boundary, or review
    separation is weakened to make the delivery test pass.

Any such case is a contract failure, not a scientific result. Stop before an
architecture edit or build if any field remains a builder choice, the §4 delta
is not independently reviewed, target inventory is not set-equal, or the
architecture descendant is not content-bound.

## 7. Required next boundary

Commit this amendment alone as source, then obtain a genuinely fresh contract
review. A review that finds nothing is a failed review. Only after a PASS may a
separate LM-ARCH-V3 work item propose the exact §4 bytes; that proposal needs
its own fresh review. Only the accepted architecture descendant can unblock a
separately registered companion/build contract. No implementation, runner,
seed, experiment, result, evidence admission, or rung transition is authorized
by this lineage.
