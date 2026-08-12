# Canonical Living Mind organism scheduler and transaction law v1

**Status:** design-only scheduler/transaction contract. No architecture or
interface mutation, schema implementation, machine companion, code, runner,
fixture, seed, pilot, scientific execution, result, evidence admission,
integration, capability, adapter, organ, or rung credit.

**Work item:** `LMWORK-0037` under packet `LM-CORE-RIG`

**Authority:** Foundation commit
`875f95aff5797120cbbc3c326b3688803eb0bebe`, tree
`7b80a801badd81f00d9963bb654c0ee56320e7d7`

**Author session:** `20260812T054415Z-claude-fable-7bf1bec6`

**Claim receipt:** `20260812T054628Z-LMWORK-0037-ab5d1725`

**Context receipt:**
`c0fbae696172e2763d7741b81cf029f9568fb77583baa5e5c5d11db0afe50d65`

This document is the narrow successor required by the blocked
`LMWORK-0036` handoff. It preserves
`CANONICAL_LIVING_MIND_ORGANISM_BUILD_CONTRACT_V1_2.md`,
`NURSERY_GROWTH_GATE_V1.md`, `program/architecture/living_mind.json`, every
interface and evidence byte, and the two exact blocker events
`20260812T052019Z-LM-CORE-RIG-decision-9c1cedb97480` and
`20260812T052043Z-LM-CORE-RIG-handoff-5b2bd6291194` unchanged.

Where this design identifies a conflict in those preserved predecessors, it
does not silently reinterpret the old byte. Section 11 names a future
versioned amendment and every affected semantic JSON leaf. Until that separate
amendment passes fresh review, the architecture/protocol split remains a hard
build blocker.

## 1. Authority ceiling and the one frozen choice

The scheduler model is **single in flight with capacity exactly one**. It is
not a configurable pipeline:

```text
SOURCE_CAPACITY = 1
QUEUE_POSITIONS = {0}
ADMISSION_WHILE_OCCUPIED = reject_without_enqueue
CLOCK_ORDER = C0, C1, C2, C3, C4, C5, repeat
```

An admitted `Act` decision reserves the sole slot before any MOUTH or WORLD
side effect. No second decision of any tag is admitted while the slot is
occupied. Clock occurrences continue in canonical order so that the reserved
transaction can drain. This choice is immutable identity for the future
Nursery lineage. Capacity, queue policy, clock order, owner set, or drain
schedule cannot become a build flag.

The maximum claim of a passing review is:

> A design-only scheduler and transaction contract can make the Nursery
> consequence path total by reserving one source slot, binding every transport
> to independent per-clock occurrence coordinates, and withholding new action
> admission until every required consequence consumer and enabled parameter
> owner closes exactly once.

This is not evidence that an implementation has those properties or that any
organ learns. In particular, it does not revive the stopped v1.3 draft, apply
v1.2's proposed seven-leaf architecture delta, create the Nursery profile, or
authorize a run.

## 2. Coordinate systems that may never be conflated

The future companion must maintain all of these independent coordinates.
Equality in one coordinate never implies equality in another.

| coordinate | canonical value | increment rule |
| --- | --- | --- |
| lineage | `lineage_id` | immutable for the main organism; a control has a distinct lineage |
| transaction sequence | unsigned `transaction_sequence` | increments only when an `Act` reservation succeeds |
| action-cycle epoch | unsigned `action_cycle_epoch = a` | increments with the same successful reservation; does not advance during drain |
| global scheduler round | unsigned `round = r` | increments after the round's C5 occurrence commits |
| clock occurrence | `(clock_id, occurrence_index)` | only the named clock's counter increments when that occurrence commits |
| scheduler step | unsigned `scheduler_step` | increments on every committed clock occurrence |
| queue position | `(slot_index = 0, slot_generation)` | generation increments on every successful reservation and is never reused |
| emission | `(transaction_id, edge_id, emission_ordinal)` | ordinal is frozen by the receipt inventory in §6 |
| consumption | `(transaction_id, emission_id, consumer, occurrence)` | exactly one legal consumption per required emission |
| owner delta | `(transaction_id, owner, parameter_id)` | exactly one per §7 owner key |
| owner application | `(transaction_id, owner_delta_id, application_occurrence)` | exactly one per owner delta |
| terminal disposition | `(transaction_id, terminal_kind, terminal_receipt_id)` | exactly one final transaction disposition |

The six per-clock counters are serialized separately as
`next_occurrence.C0` through `next_occurrence.C5`. Even though v1 executes one
occurrence of each clock in every full round, the counters are not replaced by
`round`, `episode`, or `action_cycle_epoch`.

The v1.2 fields `source_epoch=e` and `delivery_epoch=e+1` are therefore too
ambiguous to govern a build. The future receipt version in §11 replaces them
with `source_action_cycle_epoch`, `source_clock_occurrence`,
`consumer_clock_occurrence`, and `transaction_stage`. The preserved v1.2 prose
remains historical design ancestry; no later action cycle `a+1` exists while
transaction `a` is draining.

## 3. Canonical identities and digest law

All objects use RFC 8785 canonical JSON encoded as UTF-8. Arrays whose order is
not otherwise semantic are duplicate-free and sorted by bytewise UTF-8 order.
Every digest is lowercase 64-hex SHA-256.

### 3.1 Transaction identity

On successful reservation, the scheduler computes:

```text
TransactionIdentitySubstance = {
  schema = "foundation.organism-transaction-identity.v1",
  organism_id,
  lineage_id,
  transaction_sequence,
  action_cycle_epoch,
  queue_position = {capacity = 1, slot_index = 0, slot_generation},
  decision_id,
  decision_event_sha256,
  decision_gate_event_sha256,
  reservation_clock_occurrence,
  prior_terminal_receipt_sha256
}

transaction_id = SHA256(
  "FOUNDATION/ORGANISM-TRANSACTION/V1\0" ||
  JCS(TransactionIdentitySubstance)
)
```

The transaction ID never changes during recovery. Replacing a source receipt
with another transaction ID changes the digest substance and is a replay, not
a retry.

### 3.2 Receipt envelope

Every canonical receipt, without exception, has this envelope:

```text
ReceiptEnvelope = {
  schema,
  receipt_kind,
  receipt_id,
  transaction_id,
  organism_id,
  lineage_id,
  source_action_cycle_epoch,
  queue_position = {capacity = 1, slot_index = 0, slot_generation},
  transaction_stage,
  emitting_clock_occurrence = {
    clock_id, occurrence_index, round, scheduler_step,
    occurrence_receipt_sha256
  },
  consuming_clock_occurrence = null | {
    clock_id, occurrence_index, round, scheduler_step,
    occurrence_receipt_sha256
  },
  parent_receipt_sha256s,
  payload_schema_sha256,
  payload_sha256,
  terminal_disposition,
  receipt_sha256
}
```

`parent_receipt_sha256s` is nonempty except for the lineage-genesis clock
receipt, duplicate-free, bytewise sorted, and set-equal to the parents required
by §§5–7. A receipt that has not reached its kind-specific terminal disposition
is not a canonical receipt; it is a provisional journal event and cannot enter
a checkpoint, score, review, or evidence object.

For receipt kind `K`, excluding only `receipt_sha256`:

```text
receipt_sha256 = SHA256(
  "FOUNDATION/ORGANISM-SCHEDULER-RECEIPT/V1/" || ASCII(K) || "\0" ||
  JCS(receipt_without_receipt_sha256)
)

receipt_id = "LMTX-" || first_24_lower_hex(receipt_sha256)
```

Kind-specific terminal values are frozen:

| kind | legal `terminal_disposition` |
| --- | --- |
| `clock_occurrence` | `occurrence_committed` |
| `source_admission` | `reserved_act`, `rejected_busy`, or `closed_non_act_no_world_source` |
| `emission` | `emitted_once` |
| `consumption` | `consumed_once` |
| `owner_delta` | `delta_closed_once` |
| `owner_application` | `applied_once` |
| `transaction_terminal` | `completed` or `recovered_completed` |
| `invalidity` | `invalid_fatal` |

There is no `pending`, `unknown`, author-defined, or omitted canonical
disposition. Provisional events remain in the atomic scheduler journal until a
kind-specific receipt closes them.

## 4. Total clock scheduler and source admission

### 4.1 Occurrence law

The scheduler state always names exactly one `next_clock`. Starting at C0, a
successful atomic step advances:

```text
C0 -> C1 -> C2 -> C3 -> C4 -> C5 -> C0 of round + 1.
```

Every occurrence emits one `clock_occurrence` receipt, including an occurrence
that performs no transaction work. Skipping, duplicating, swapping, or
inventing a clock is invalid. The next occurrence counters and `next_clock`
are committed in the same atomic state transition as all work performed at
that occurrence.

### 4.2 Admission at C5

The sole action reservation point is `before_C5_read` while the slot is empty.
The exact AGENCY decision and gate must already be receipt-valid and share one
action identity.

- If the decision tag is `Act`, the scheduler reserves slot 0, increments
  `transaction_sequence`, `action_cycle_epoch`, and `slot_generation`, emits
  `source_admission/reserved_act`, and closes admission.
- If the decision tag is not `Act`, the scheduler emits
  `source_admission/closed_non_act_no_world_source`, does not reserve or
  increment an action coordinate, does not call MOUTH or WORLD, and permits no
  durable-learning mutation under this transaction law. A future non-Act
  operation that needs durable mutation requires its own registered
  transaction contract; it cannot borrow a Nursery consequence ID.
- If the slot is occupied, every attempted decision, including another `Act`
  or a non-Act tag, receives `source_admission/rejected_busy`. It is not queued,
  renumbered, converted to another tag, rendered by MOUTH, consumed by WORLD,
  or permitted to mutate durable state.

The scheduler never manufactures `Wait`, replaces AGENCY's decision, or
supplies an action. It only admits or rejects the exact decision at the frozen
boundary. Rejection changes causal execution metadata through its parented
receipt and nothing else.

### 4.3 Reservation-to-source path

Let `r0` be the round whose C5 occurrence reserves action-cycle `a`.

1. At `C5(r0)`, AGENCY's exact decision and gate reserve the slot.
2. At `C5(r0+1)`, MOUTH consumes that decision through
   `IF-AGENCY-MOUTH-DECISION` and emits the sole typed action. The consumption
   parents the admission; the action emission parents that consumption and the
   matching gate.
3. At `C5(r0+2)`, WORLD consumes that action through `IF-MOUTH-WORLD`, commits
   exactly one world transition, and emits exactly one
   `WorldConsequenceProduction`. The production parents the decision,
   admission, MOUTH consumption, action emission, WORLD consumption, prior
   WORLD state, and transition event.

The same action-cycle epoch `a` spans all three rounds. The intervening C5
occurrences admit no additional decision because the slot is occupied. A
missing production does not time out into a default consequence; it produces
an `invalid_fatal` transaction and no scientific score.

## 5. Exact consequence and learning schedule

Let `c1` be the first C1 occurrence strictly after WORLD production at
`C5(r0+2)`. The complete source-delivery inventory remains the three v1.2
consumers, now occurrence-bound:

| stage | exact occurrence | required work |
| --- | --- | --- |
| source deliveries | `C1(c1)` / round `r0+3` | TEMPORAL consumes its exact consequence projection and emits credit |
| source deliveries | first `C2` after production / round `r0+3` | THOUGHT consumes `outcome_history` |
| source deliveries | first `C5` after production / round `r0+3` | AGENCY consumes `outcome`; source admission remains closed |
| credit consumption | `C1(c1+1)` / round `r0+4` | LEARNING consumes the exact TEMPORAL credit and emits the complete owner-delta fan-out |
| early owner applications | first `C2` after LEARNING emission / round `r0+4` | AGENCY then THOUGHT apply their respective deltas in bytewise owner order |
| early owner application | first `C3` after LEARNING emission / round `r0+4` | ARCHIVE applies its delta |
| final owner applications | `C1(c1+2)` / round `r0+5` | BODY, EAR, MOUTH, then TEMPORAL apply their deltas in bytewise owner order |
| terminalization | after the final C1 application set | set-equality checks pass; terminal receipt commits; slot is cleared |

`c1`, `c1+1`, and `c1+2` are consecutive **C1 occurrence indices**, not action
epochs. This is the exact meaning behind the earlier local shorthand
`consequence a -> C1(a+1) -> C1(a+2) -> C1(a+3)`: the three C1 stages are real,
but the parenthetical arithmetic is transaction-relative occurrence order.

From successful Act reservation to transaction terminalization the schedule is
finite and exact: two later C5 occurrences reach WORLD production, then three
successive C1 occurrences reach final owner application. No timer, optional
latency, retry, early completion, or builder-selected drain length exists.

During all drain rounds, the ordinary C0–C5 occurrence order continues. A C5
may deliver AGENCY's source consequence or emit a busy rejection, but cannot
reserve another source until the terminal receipt has atomically cleared the
slot.

## 6. Receipt inventory and parent algebra

The receipt inventory for a successful Act transaction is set-equal to the
following semantic keys. Count equality alone is insufficient.

### 6.1 Source and transport

```text
one source_admission(a)
one mouth_decision_consumption(a)
one mouth_action_emission(a)
one world_action_consumption(a)
one world_consequence_production(a)

for target in {
  TEMPORAL.outcome@C1,
  THOUGHT.outcome_history@C2,
  AGENCY.outcome@C5
}:
  one consequence_emission(a,target)
  one consequence_consumption(a,target)
```

Every consequence emission parents the one production. Every consumption
parents its target-specific emission and the exact consuming clock occurrence.
Equal projected payload bytes do not make targets interchangeable.

### 6.2 Credit and fan-out

TEMPORAL credit emission parents its consequence consumption, the exact
retained/eligibility trace reads, and its C1 occurrence. LEARNING credit
consumption parents that emission and its later C1 occurrence. Every owner
delta parents the LEARNING consumption, exact local-statistics reads, exact
agency gate, previous owner state, and the one LEARNING occurrence.

Every owner application parents exactly one owner delta, the immediately prior
state of that owner, its application occurrence, and no adjacent transaction.
The transaction terminal parents the complete bytewise-sorted set of source,
transport, credit, owner-delta, and owner-application receipt digests plus the
last occurrence receipts needed to prove the schedule.

Receipt construction is two-level:

1. append-only provisional scheduler events are atomically committed as work
   happens; and
2. kind-specific canonical receipts close those events with the immediate
   terminal disposition in §3.2.

The final transaction receipt does not rewrite any prior receipt. It binds the
closed receipt set and proves completeness by semantic-key set equality.

## 7. All-enabled-owner fan-out

For exact `PROFILE-NURSERY-GROWTH-V1`, the enabled trainable-parameter owner set
is mechanically derived from the architecture organ records, not copied from
v1.1's incomplete prose list. It is exactly:

| owner | parameter | application clock | registered interface |
| --- | --- | --- | --- |
| `AGENCY` | `agency_action_policy` | C2 | `IF-LEARNING-AGENCY` |
| `ARCHIVE` | `archive_retrieval_consolidation` | C3 | `IF-LEARNING-ARCHIVE` |
| `BODY` | `body_reciprocal_couplings` | C1 | `IF-LEARNING-BODY` |
| `EAR` | `ear_soft_zeeman_map` | C1 | `IF-LEARNING-EAR` |
| `MOUTH` | `mouth_periodic_readout` | C1 | `IF-LEARNING-MOUTH` |
| `TEMPORAL` | `temporal_trace_parameters` | C1 | `IF-LEARNING-TEMPORAL-PARAM` |
| `THOUGHT` | `thought_transition_commit` | C2 | `IF-LEARNING-THOUGHT` |

`RETENTION`, `WORLD`, and `LEARNING` currently declare no trainable parameter
and therefore have no owner branch. Disabled organs have no branch even though
global architecture interfaces exist for other profiles. Adding or removing a
trainable parameter changes the set and requires a new reviewed scheduler
version.

LEARNING emits exactly one shaped `OwnerDeltaReceipt` for every row, sorted by
`(owner, parameter_id)`. If the lawful update is zero, its canonical all-zero
delta is still emitted and the owner still applies it; unchanged parameter
bytes do not erase the required application receipt. This rule establishes
transaction closure, not scientific usefulness or legality of a particular
learning rule.

Each owner applies only its own delta and emits exactly one
`OwnerApplicationReceipt`. An application receipt binds old parameter digest,
delta digest, new parameter digest, owner, parameter, interface, application
clock occurrence, and exact transaction. There is no BODY-only surrogate,
aggregate “all owners” bit, implicit no-op, duplicated application, or
application inferred from equal before/after bytes.

Completion requires semantic-key set equality against all seven owner deltas
and all seven owner applications. The application schedule in §5 is normative;
reordering applications at the same clock is invalid even when owners are
disjoint and final bytes match.

## 8. Completion, quiescence, scoring, and checkpoints

These states are distinct:

- **transaction complete:** the terminal receipt is committed, all required
  receipt and owner sets are exact, and slot 0 is atomically cleared;
- **admission-ready:** transaction complete and no explicit drain barrier is
  pending, so a later C5 may reserve a new Act;
- **quiescent:** transaction complete, the slot and every provisional/event,
  emission, consumption, delta, application, and recovery queue are empty, an
  admission-closed C5 barrier has committed, and `next_clock=C0` for the next
  round;
- **checkpointed:** a canonical state checkpoint and checkpoint receipt have
  been atomically written from a quiescent state and independently hashed.

A training phase, evaluation fork, score request, normal termination request,
or restart checkpoint request sets `drain_barrier_requested=true` before its
last possible source admission. After the current transaction completes,
admission remains closed through the round's C5. That C5 emits a no-source
barrier receipt; the atomic transition to the following C0 establishes
quiescence.

Scoring is legal only from a quiescent one-query fork after its action's entire
transaction has completed. A WORLD door observation may exist earlier, but no
learning, retention, revision, transfer, or post-update behavioral claim is
scored before all seven owner applications and the quiescent barrier.

Normal checkpoint, process termination, and the Nursery `S_A` restart boundary
are legal only from quiescence. A checkpoint contains no pending receipt,
reserved source, provisional event, or latent redelivery. It binds:

```text
checkpoint_scheduler = {
  mode = "QUIESCENT",
  next_clock = "C0",
  next_round,
  next_occurrence = {C0, C1, C2, C3, C4, C5},
  next_scheduler_step,
  next_transaction_sequence,
  next_action_cycle_epoch,
  next_slot_generation,
  slot = null,
  pending_receipt_ids = [],
  pending_owner_keys = [],
  last_terminal_receipt_sha256,
  terminal_frontier_sha256,
  drain_barrier_receipt_sha256
}
```

Checkpoint creation does not reset any coordinate. Termination before the
checkpoint file and containing directory are durably synced is invalid.

## 9. Restart and crash recovery are different operations

### 9.1 Deliberate Nursery restart

The deliberate post-A process kill uses only the quiescent checkpoint from
§8. The fresh process nonce changes, but every scheduler cursor is restored
exactly. The new process begins at the stored C0 occurrence with slot empty and
no provisional event. It may not reconstruct a receipt from historical
durable state, redeliver the last consequence, reopen the last transaction, or
reuse its slot generation.

The restart receipt parents the checkpoint receipt and prior terminal frontier.
It is a causal-execution transition, not learning. Any latent delivery after
restart is `INVALID_LINEAGE` under Nursery v1.

### 9.2 Unexpected crash recovery

Every scheduler occurrence is one atomic compare-and-swap state transition:
the new organism state, owner mutation if any, provisional events, closed
receipts, queue state, deduplication frontier, and next cursor are serialized
together; the temporary file is synced; one atomic rename publishes it; and
the containing directory is synced. No visible owner or WORLD mutation may
precede that publication in the Nursery's in-state world.

Recovery selects the unique highest valid state on the parent-hash chain:

- if publication did not occur, the prior state and cursor remain authority and
  the same deterministic step is reenacted under the same transaction ID;
- if publication occurred, the advanced cursor and closed-receipt frontier are
  authority and the step is not reenacted;
- if two heads, a missing parent, a digest mismatch, unsynced external side
  effect, or an unbound mutable world exists, recovery fails closed.

An in-flight crash restores the exact slot, stage, branch map, per-clock
cursors, source objects, owner receipts, and slot generation and resumes the
same transaction. It never allocates a new transaction ID, RNG coordinate,
action epoch, queue position, or receipt for already closed work. Completion
after such recovery uses `recovered_completed`.

This infrastructure recovery is total for every stage in §§4–7, but it is not
the planned Nursery retention restart and earns no retention evidence. A
future scientific preregistration may classify an unexpected crash as
`RUN_INVALID` even when infrastructure recovery is mechanically sound.

The atomicity claim is limited to the future closed Nursery world serialized in
the organism transaction. A real irreversible external actuator requires a
separate effect protocol and is not authorized by this design.

## 10. Hostile controls and absolute failures

Each control begins from one valid frozen transaction fixture, mutates only the
named feature, reseals every ordinary digest, preserves public budgets, and is
expected to fail the independent transaction validator. A control that cannot
fail makes the design incomplete.

1. **Admission while full:** inject an otherwise valid decision while slot 0 is
   occupied and accept it instead of emitting `rejected_busy`.
2. **Repeated Act during drain:** render or deliver a second action during any
   round from reservation through terminalization.
3. **Non-Act laundering:** relabel a busy Act as Think/Learn/Replay and let it
   mutate durable state or enter WORLD.
4. **Same-clock laundering:** consume TEMPORAL credit at the C1 occurrence that
   emitted it, or apply a C1 owner delta in the occurrence that emitted it.
5. **Missing owner:** omit any one of the seven owner-delta or application keys
   while retaining the aggregate count through a duplicate elsewhere.
6. **Duplicate owner:** apply one owner delta twice with different receipt IDs
   or equal final bytes.
7. **Reordered fan-out:** permute owner-delta order or same-clock application
   order while preserving the set and final parameters.
8. **Queue overflow:** create slot 1, capacity 2, a waiting list, or two active
   slot generations.
9. **Wrong occurrence:** replace a source, credit, or owner occurrence with an
   adjacent round's same clock and reseal every digest.
10. **Target laundering:** use one C1 consequence receipt for C2 or C5, or swap
    recipient/port while payload bytes match.
11. **Early completion:** terminalize after BODY alone, after the first owner,
    or before one of the three source consumers closes.
12. **Early scoring:** score the door state, learning, or transfer before
    transaction terminalization and quiescence.
13. **Dirty checkpoint:** checkpoint with any slot, provisional event, receipt,
    owner key, drain barrier, or next clock other than C0 pending.
14. **Restart redelivery:** reload a quiescent checkpoint and emit any receipt
    descended from the completed transaction.
15. **New-ID replay:** copy a valid emission, delta, or application under a new
    transaction ID or slot generation.
16. **Crash ABA:** crash before or after publication, reuse the old slot
    generation, or both reenact and retain one committed owner mutation.
17. **Clock collapse:** replace per-clock occurrence indices with action epoch,
    episode, global round, or one shared counter.
18. **Default completion:** time out a missing consequence, credit, or owner
    application into a zero/default value and mark the transaction complete.

Any hostile acceptance is a contract `FATAL`, not a partial scientific result.

## 11. Exact future amendment plan — no bytes applied here

The future work must be one versioned, atomically reviewed architecture and
schema proposal. Semantic selectors below are the normative paths; the builder
must resolve them to unique array indices and record those indices and the
pre/post blobs. A missing or multiply matching selector is a hard stop.

### 11.1 Preserve and apply v1.2's seven delivery leaves

In `program/architecture/living_mind.json`:

1. `organs[id=TEMPORAL].input_ports[id=outcome].clocks`:
   `["C5"] -> ["C1"]`.
2. `exogenous_channels[id=EX-OUTCOME].targets[organ=TEMPORAL,port=outcome].consumer_clock`:
   `"C5" -> "C1"`.
3. The same target's `latency.delivery`: `"same_epoch" -> "next_epoch"`.
4. The same target's `phase_semantics.consumer_phase`:
   `"before_C5_read" -> "before_C1_read"`.
5. The same target's `phase_semantics.ordering`:
   `"same_epoch_after_producer" -> "previous_epoch_value"`.
6. `exogenous_channels[id=EX-OUTCOME].targets[organ=AGENCY,port=outcome].latency.delivery`:
   `"same_epoch" -> "next_epoch"`.
7. The same AGENCY target's `phase_semantics.ordering`:
   `"same_epoch_after_producer" -> "previous_epoch_value"`.

THOUGHT's existing C2 next-epoch target remains unchanged.

### 11.2 Close the two impossible same-C1 owner edges

For both `interfaces[id=IF-LEARNING-EAR]` and
`interfaces[id=IF-LEARNING-MOUTH]`:

1. change `latency.delivery` from `"same_epoch"` to `"next_epoch"`; and
2. change `phase_semantics.ordering` from
   `"same_epoch_after_producer"` to `"previous_epoch_value"`.

Producer/consumer clocks remain C1, min/max remain one, and phases remain
`after_C1_commit -> before_C1_read`. All other owner edges retain their current
clock fields; the occurrence law in §5 makes their realized delivery unique.

### 11.3 Add one root scheduler object

Add exactly one root leaf `scheduler_policy` to
`program/architecture/living_mind.json`, and make it required by
`program/schema/architecture.schema.json`. Its required leaves are:

```text
scheduler_policy = {
  id = "SCHEDULER-NURSERY-SINGLE-IN-FLIGHT-V1",
  profile_id = "PROFILE-NURSERY-GROWTH-V1",
  source_capacity = 1,
  queue_positions = [0],
  clock_order = ["C0","C1","C2","C3","C4","C5"],
  source_admission_clock = "C5",
  source_admission_phase = "before_C5_read",
  occupied_policy = "reject_without_enqueue",
  non_act_policy = "close_without_world_source_or_durable_write",
  quiescent_next_clock = "C0",
  owner_inventory = [the exact seven §7 keys],
  transaction_schema = "program/schema/organism_scheduler_transaction_v1.schema.json",
  checkpoint_requires_quiescence = true
}
```

The architecture schema must use closed objects, fixed enums, integer minima,
`uniqueItems`, and `additionalProperties:false`. Cross-object owner-set,
interface, ordering, and clock-occurrence equality remain named validator
obligations; JSON Schema alone must not claim to prove them.

### 11.4 Add transaction transport leaves

Add one closed `transaction_transport` object to each of these interface
objects:

```text
IF-AGENCY-MOUTH-DECISION  role=decision_delivery
IF-MOUTH-WORLD            role=world_action_delivery
IF-TEMPORAL-LEARNING      role=credit_delivery
IF-LEARNING-AGENCY        role=owner_delta_delivery
IF-LEARNING-ARCHIVE       role=owner_delta_delivery
IF-LEARNING-BODY          role=owner_delta_delivery
IF-LEARNING-EAR           role=owner_delta_delivery
IF-LEARNING-MOUTH         role=owner_delta_delivery
IF-LEARNING-TEMPORAL-PARAM role=owner_delta_delivery
IF-LEARNING-THOUGHT       role=owner_delta_delivery
```

Each object has exactly these leaves:

```text
{
  scheduler_policy_id = "SCHEDULER-NURSERY-SINGLE-IN-FLIGHT-V1",
  role,
  source_transaction_required = true,
  source_action_cycle_required = true,
  producer_occurrence_required = true,
  consumer_occurrence_required = true,
  exact_parent_receipts_required = true,
  queue_position_required = true,
  terminal_disposition_required = true,
  delivery_rule = "first_declared_consumer_occurrence_strictly_after_emission"
}
```

Add the same object, with role `consequence_delivery`, to all three
`EX-OUTCOME` target objects. No other interface is silently enrolled.

### 11.5 Add the receipt and state schemas

Create
`program/schema/organism_scheduler_transaction_v1.schema.json` with closed
definitions for:

```text
TransactionIdentitySubstance
QueuePosition
ClockOccurrence
ReceiptEnvelope
SourceAdmissionReceipt
EmissionReceipt
ConsumptionReceipt
OwnerDeltaReceipt
OwnerApplicationReceipt
TransactionTerminalReceipt
InvalidityReceipt
SchedulerCheckpoint
```

Every concrete receipt requires every §3.2 envelope field. Kind-specific
schemas pin their legal `terminal_disposition` by `const`, not prose.

The future canonical organism-state schema must add exactly this subtree under
`causal_execution_metadata.scheduler`:

```text
{
  schema,
  mode,
  next_clock,
  next_round,
  next_occurrence = {C0,C1,C2,C3,C4,C5},
  next_scheduler_step,
  next_transaction_sequence,
  next_action_cycle_epoch,
  next_slot_generation,
  drain_barrier_requested,
  slot,
  provisional_events,
  pending_receipt_keys,
  pending_owner_keys,
  closed_receipt_frontier_sha256,
  last_terminal_receipt_sha256
}
```

`mode` is exactly
`IDLE | RESERVED | SOURCE_COMMITTED | CREDIT_DRAIN | OWNER_DRAIN |
TERMINALIZING | QUIESCING | QUIESCENT | RECOVERING | INVALID`.
`slot` is null only in IDLE, QUIESCING, or QUIESCENT; otherwise it requires the
complete transaction identity, stage, branch maps, exact source objects, and
queue position. The scheduler subtree remains causal execution metadata and
may not carry learned task memory.

### 11.6 Receipt field replacement from v1.2

The future World production/delivery schema preserves every v1.2 source,
action, transition, payload, and digest field but performs these exact field
changes:

- rename `source_epoch` to `source_action_cycle_epoch`;
- remove `delivery_epoch` and add `transaction_stage`;
- add `transaction_id` and `queue_position`;
- add `source_clock_occurrence` to production;
- add `emitting_clock_occurrence` and `consuming_clock_occurrence` to delivery;
- add `parent_receipt_sha256s` and `terminal_disposition` to every receipt;
- add one target-specific emission receipt and one consumption receipt rather
  than treating payload possession as delivery; and
- bind the final closed inventory through `TransactionTerminalReceipt`.

The future amendment must also replace v1.1 §5.1's incomplete owner phrase
`BODY/RETENTION/THOUGHT/AGENCY/MOUTH` with the mechanically derived seven-key
§7 inventory. This is a named versioned correction, not an edit to v1.1.

## 12. Hard stops and fresh-review attacks

Stop before source commit, review PASS, architecture mutation, or build if:

1. any accepted Act lacks one finite path to all three consequence consumers
   and all seven owner applications;
2. any receipt lacks transaction identity, action-cycle identity, emitting and
   consuming occurrence identities, exact parents, queue position, or a frozen
   terminal disposition;
3. action cycle, round, clock occurrence, episode, transaction sequence, or
   slot generation is inferred from another coordinate;
4. any branch can complete by timeout, default, aggregate count, BODY-only
   application, or equal final bytes;
5. the schedule permits a second action source while slot 0 is occupied;
6. checkpoint, normal restart, termination, or scoring is legal outside
   quiescence;
7. crash recovery can allocate a new transaction ID, repeat a committed side
   effect, lose an uncommitted stage, or choose between two valid heads;
8. one of the semantic selectors in §11 is absent or ambiguous, or a future
   builder needs to choose another leaf;
9. the design is used to claim implementation, experimental validity,
   integration, learning, memory, agency, or rung closure.

A genuinely fresh FATAL-capable reviewer must, at minimum, attack:

1. exact reservation-to-source and source-to-terminal latency arithmetic;
2. every boundary case at crash-before and crash-after atomic publication;
3. simultaneous decision attempts and slot-generation ABA;
4. all-owner set equality when one owner is replaced by a duplicate;
5. same-clock and same-action-epoch laundering;
6. normal restart versus in-flight crash recovery;
7. scoring after WORLD success but before learning drain;
8. non-Act decisions as a hidden durable-write or WORLD path;
9. whether the §11 schema can express every required field while admitting no
   optional terminal state; and
10. whether any proposed leaf weakens Nursery truth severance, three-projection
    state ownership, action ownership, or shared-nuisance rules.

## 13. Required next boundary

Commit this file alone as the source candidate, then submit it creditlessly and
obtain a genuinely fresh contract review. The author may not review it.

A PASS authorizes only a separately registered architecture/schema amendment
implementing the exact §11 plan. That proposal needs its own independent
review. Only after its accepted descendant exists may a separate machine-
companion/build contract define code and hostile fixtures. Scientific launch,
evidence admission, integration, and rung closure remain separately forbidden.
