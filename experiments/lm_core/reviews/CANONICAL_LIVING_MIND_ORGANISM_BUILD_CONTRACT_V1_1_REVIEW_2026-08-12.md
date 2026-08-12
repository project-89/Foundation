# Canonical Living Mind organism build contract v1.1 — fresh architecture review

**Verdict:** `FATAL`

**Review kind:** `built_rig` (static architecture/build-contract review only)

**Reviewed submitted HEAD:**
`3616660f5c1c9efa6146f71beee04d2fb3747b29`

**Reviewed submitted tree:**
`ec0f86a4c0e9b8100244bd09572718cfbfbd2eef`

**Source-only contract commit:**
`46db22eb2a20cf2dc3a60d743c465d211f886c2b`

**Source-only parent:**
`7bbbbd32a30454a0046832637da054522f31b9b0`

**Contract:**
`experiments/lm_core/protocols/CANONICAL_LIVING_MIND_ORGANISM_BUILD_CONTRACT_V1_1.md`

**Contract Git blob / SHA-256 / size:**
`634195a889ff72426aa830e7f918ebd47df95bec` /
`3b62a725b926738c9ef2b93e540c6d6043eee17ed19719715cdfcfb0a5dac739` /
22,644 bytes, 423 lines

**Bound work item:** `LMWORK-0031`

**Bound submission event:**
`20260812T021553Z-LM-CORE-RIG-decision-01d83b338185`

**Referee session:**
`20260812T023601Z-fresh-lm-core-software-referee-ec8c978c`

## 1. Scope and independence

This was a fresh, read-only attack on the exact submitted v1.1 contract, the
controlling `NURSERY_GROWTH_GATE_V1.md`, the canonical architecture, the
predecessor v1 contract, its official FATAL review and event, the mechanism and
evidence ledgers, and the exact `LMWORK-0031` work contract. The referee did not
author v1 or v1.1, did not implement a mechanism, did not create a machine
companion, did not execute science, and did not adjudicate or grant evidence,
integration, capability, or rung credit.

This verdict answers only whether these exact bytes may authorize the next
machine-companion/build specification. It is not a verdict on whether a Living
Mind can be built.

## 2. Identity and preservation checks that passed

- Submitted HEAD and tree match the handoff exactly, and the worktree was clean
  at review start.
- The source-only v1.1 commit has sole parent
  `7bbbbd32a30454a0046832637da054522f31b9b0` and adds exactly the one 423-line
  contract file.
- Predecessor v1 remains Git blob
  `89b89c34942e3ae70fa9cf8f2176c988ddc51ab7`, SHA-256
  `4abb0df9d04c8a9e1069ca2cbde7ada6cc09883f297882eeac9b462039f69a73`.
- The official v1 FATAL report remains Git blob
  `dcc2334140b53255f8a192dcea929ca69256e49a`, SHA-256
  `9faef156ab677cf01f72e287263d7c40a4a9e6931e5688f3e59791da09ad1325`.
- The official v1 referee event remains Git blob
  `e33ad1fcc7a27b9ba02703ceea018cf4a7b17b6e`, and all three predecessor
  objects are byte-identical to their committed authority history.
- The pre-review strict control-plane check passed at 30 claims, 19 packets,
  703 events, 18 organs, and 280 Lean nodes.
- The amendment's authority ceiling is honest: a PASS would have authorized
  only a distinct machine-companion/build specification, not implementation,
  execution, evidence, integration, capability, or rung credit.
- No runner, seed, fixture, pilot, scientific number, result, generated view,
  or evidence transition appears in the source-only generation.

## 3. Attack of the predecessor findings

The amendment performs substantial and real repairs. A FATAL here does not
erase them.

| predecessor finding | v1.1 result |
| --- | --- |
| F1 external `Decision` / untyped outcome | `Decision` is removed and AGENCY is the sole producer. The consequence is WORLD- and action-parented. The remaining delivery-clock defect below prevents full F1 closure. |
| F2 four state partitions | PASS at design level. Sections 3.1–3.3 use exactly Nursery's three disjoint projections and put current ephemeral buffers inside causal execution metadata. |
| F3 renamed C4 | The C4 name is repaired: it remains homeostatic schedule adaptation, and readout is not renamed C4. The new cross-recipient clock contradiction below still makes the total clock contract non-executable. |
| F4 wrong profile and no candidate path | PASS at design level. The enabled/disabled sets match Nursery exactly; disabled required producers receive named noninformative bindings; the retained-state → THOUGHT candidate/uncertainty → AGENCY decision → MOUTH route is present. The machine-readable Nursery profile still correctly remains future work. |
| F5 arm-keyed nuisance | PASS. The shared nuisance key is the exact arm-, lineage-, control-, and pair-free Nursery key, while any stochastic intervention uses a separate named domain. |
| F6 identity-mutating ablation | PASS. An ablation is an external, parented child-control-lineage intervention that preserves immutable identity; a feature-selector change is a new configured lineage. |
| F7 external-L0 truth tunnel | PASS at this profile and design scope. LANGUAGE is hard-disabled, and a later profile is denied evaluator/WORLD/score/future/checkpoint/control/repository/network/filesystem/IPC access by default with output-parent receipts. |
| separate scientific MVP authority | PASS. Nursery remains the first scientific target and stays non-executable pending its own reviewed implementation and runtime prerequisites. |

The static required-input census also found no additional omitted producer:
every required input on the intended enabled set is nominally sourced by an
enabled canonical producer, a permitted exogenous channel, or one of the named
profile constants. No new RNG, ablation-identity, state-partition, L0, evidence-
ceiling, or historical-negative laundering defect was found.

## 4. Fatal finding — one consequence record cannot inhabit three clocks

V1.1 section 2 defines one record with one recipient set and the singular
fields:

```text
produced_clock = C5,
delivered_clock = next_C1,
realized_latency = one_C5_to_next_C1
```

The contract then binds **the same section-2 record** to all of
`TEMPORAL.outcome`, `THOUGHT.outcome_history`, and `AGENCY.outcome`, projected
only to each port's declared fields. It simultaneously states that every
interface retains the producer clock, consumer clock, latency, and phase
semantics already present in `program/architecture/living_mind.json`.

Those obligations cannot all be true:

| recipient port | canonical architecture delivery |
| --- | --- |
| `TEMPORAL.outcome` | producer C5 → consumer C5, `same_epoch`, `same_epoch_after_producer` |
| `THOUGHT.outcome_history` | producer C5 → consumer C2, `next_epoch`, `previous_epoch_value` |
| `AGENCY.outcome` | producer C5 → consumer C5, `same_epoch`, `same_epoch_after_producer` |

The organ port declarations independently restrict those required ports to C5,
C2, and C5 respectively. There is no registered C1 outcome input port or
profile delivery edge for any of them.

The controlling Nursery contract, however, freezes WORLD completion at the
action's C5 and delivery of the corresponding **TEMPORAL consequence** at the
immediately following C1, with exactly one C5 → next-C1 interval. Nursery's
operation table repeats that delayed-credit law.

This is not repaired by saying that the record reaches an untyped input
boundary at C1 and is consumed later. V1.1 says external inputs are copied only
into exact registered ports and causal metadata needed to receipt delivery. A
C1 staging buffer, a later redelivery operation, and its read-from parent do not
exist in the contract or architecture. Inventing them in the future companion
would make the companion choose an unregistered port, operation, clock, and
latency—the exact condition that both Nursery and `LMWORK-0031` order the
builder to stop on.

Therefore every possible implementation violates at least one controlling
object:

1. Deliver all projections at next C1 and violate all three architecture port
   clocks and target edges.
2. Use the current architecture target deliveries and violate the amendment's
   exact record plus Nursery's next-C1 TEMPORAL law.
3. Add an unstated staging/redelivery buffer and violate required-port, state-
   schema, and registered-operation closure.

The amendment's own hard stops require exact consequence clock/latency parents
and forbid any C0–C5 mismatch. The work contract separately stops if canonical
clock meanings are redefined or a required port remains unbound. The clock
contradiction is consequently load-bearing, not a future documentation punch.

### Related epoch-parent ambiguity

The same repair must index the action path by epoch. Canonical
`IF-AGENCY-MOUTH-DECISION` is C5 → C5 `next_epoch`, and canonical
`IF-MOUTH-WORLD` is also C5 → C5 `next_epoch`. The prose path
`AGENCY.decision → MOUTH.action → WORLD transition → consequence` is lawful
only across those delayed edges, not as a same-C5 combinational chain. Without
source and consumer epoch identities, `previous_action_id` and its action and
transition hashes can be individually valid while referring to the wrong
pipeline episode. This is part of the same missing delivery grammar, not a
separate scientific claim.

## 5. Smallest lawful repair

Preserve v1, this v1.1, both FATAL reviews, and their official events. A
versioned v1.2 must do only the following before another review:

1. Split the immutable WORLD consequence **production** object from a sorted,
   complete target-delivery array. Each delivery must name the exact recipient
   organ and port, producer and consumer event/epoch, producer and consumer
   clock, latency, phase ordering, projected payload digest, source consequence
   digest, and read-from parent.
2. Resolve the controlling-source conflict explicitly. The narrowest repair is
   a separately reviewed architecture descendant that changes or adds the
   TEMPORAL consequence port/edge to Nursery's frozen next-C1 law. V1.2 must
   bind that exact architecture identity; it may not silently reinterpret the
   current C5 target.
3. Keep THOUGHT and AGENCY deliveries separate at their registered clocks, or
   amend those architecture edges through the same reviewed process. A single
   `delivered_clock` may not stand for a heterogeneous recipient set.
4. Freeze an epoch-indexed recurrence for AGENCY decision, MOUTH rendering,
   WORLD action consumption, WORLD transition, consequence production, and all
   target deliveries. Hostile tests must swap an adjacent decision, action,
   transition, and recipient delivery while resealing every other field.

No state partition, profile set, RNG law, ablation identity, or L0 rule needs to
be reopened for this repair.

## 6. Disposition

`FATAL` is required because the exact contract claims both Nursery and canonical
architecture clock authority while defining a consequence delivery that cannot
satisfy either as a complete enabled-graph object. This leaves a builder to
invent a port/clock/latency choice and can misparent the very WORLD/action
consequence introduced to close the predecessor's supplied-outcome seam.

Do not authorize the machine companion or a build specification from these
bytes. A versioned v1.2 and any required architecture descendant need a new
source-only commit and a genuinely fresh, FATAL-capable review. This report
performs no adjudication and grants no credit.
