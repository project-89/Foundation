# Canonical Living Mind organism build contract v1.1 — design amendment

**Status:** design-only amendment. No machine companion, implementation,
runner, seed, fixture, pilot, scientific execution, result, evidence
transition, integration, capability, or rung credit.

**Work item:** `LMWORK-0031` under packet `LM-CORE-RIG`

**Authority:** Foundation commit
`7bbbbd32a30454a0046832637da054522f31b9b0`, tree
`74481b707f1b1557985b0a671843e3bd72a5a5c7`

**Author session:** `20260812T020918Z-claude-fable-45b99749`

**Claim receipt:** `20260812T020949Z-LMWORK-0031-660a3d23`

This is a versioned successor to
`CANONICAL_LIVING_MIND_ORGANISM_BUILD_CONTRACT_V1.md`. It preserves v1 and the
official v1 `FATAL` review byte-for-byte. Where this amendment conflicts with
v1, this amendment governs. The controlling
`NURSERY_GROWTH_GATE_V1.md` and `program/architecture/living_mind.json` remain
above both versions and are not weakened.

## 1. Maximum authority and explicit non-authority

This document defines the shape of a future canonical organism build. It does
not demonstrate that any mechanism works. In particular, it does not upgrade
the current state: BODY is the sole non-noop adapter and is only a narrow
development demonstration; the other seventeen organ adapters remain no-op
scaffolds.

A passing review of these bytes authorizes, at most, a separately registered
machine-companion/build specification. It does not authorize implementation or
scientific execution. Any scientific MVP or Nursery run requires a distinct,
reviewed preregistration naming its exact task, exposure budget, cohorts,
controls, scoring, stopping rules, and absolute verdict precedence. Nursery v1
is such a scientific preregistration, but it remains non-executable until its
separately reviewed implementation and runtime preconditions exist.

The first executable scientific target is not redefined here. It is the exact
Nursery profile and world already frozen in `NURSERY_GROWTH_GATE_V1.md`. The
name `PROFILE-MVP-GROWTH-0` is retired from this contract because v1 used it for
a different immutable feature identity while describing it as the same
organism. A future smaller qualification profile is a separate lineage and
cannot carry state, evidence, or “same organism” credit into Nursery.

## 2. The one total transition

The organism is one content-bound lineage governed by one total transition:

```text
step : OrganismState
     × PublicObservation
     × PriorWorldConsequence?
     × DeclaredExternalWork
     × GenericGoal
     → OrganismState × PublicOutput × EventSlice
```

There is no caller-provided `Decision`, action, answer, expected action, target,
score, evaluator truth, hidden WORLD state, control state, or future schedule.
`AGENCY` is the sole producer of `Decision`; `MOUTH` is the sole renderer of
that decision into `WORLD.action`.

`PriorWorldConsequence?` is either absent at lineage birth or exactly:

```text
PriorWorldConsequence = {
  world_transition_id,
  world_transition_event_sha256,
  previous_action_id,
  previous_action_event_sha256,
  recipient_organ_ids,
  consequence_payload,
  produced_clock = C5,
  delivered_clock = next_C1,
  realized_latency = one_C5_to_next_C1,
  observation_parent_sha256,
  transition_parent_sha256,
  action_parent_sha256
}
```

The value must be emitted by WORLD after the named MOUTH action, must name the
same action and recipient set as the WORLD transition, and must arrive only at
the architecture-declared consumers through registered interfaces. It is not a
score and cannot be constructed by the evaluator. A missing, extra, late,
unparented, recipient-mismatched, action-mismatched, or transition-mismatched
consequence is a typed terminal failure. No default outcome is substituted.

The input boundary is a transport boundary, not an ownership exception.
`PublicObservation`, `PriorWorldConsequence`, `DeclaredExternalWork`, and
`GenericGoal` are copied only into the exact registered input ports and causal
metadata needed to receipt delivery. Any organism-usable task information that
survives the episode belongs in durable owned state and must have been written
through an owner-authorized update.

## 3. Exact Nursery state partition

The serialization has exactly the three disjoint top-level projections frozen
by Nursery v1:

```text
OrganismState = {
  immutable_identity_config,
  durable_learning_payload,
  causal_execution_metadata
}
```

### 3.1 `immutable_identity_config`

This projection contains `organism_id`, lineage root, exact architecture and
mechanism-registry identities, implementation manifest, serialization/schema
versions, exact enabled/disabled profile, topology, dimensions, public action
vocabulary, declared external-work schema, constants, and all frozen numerical
configuration. No transition changes a leaf. A changed selector or feature
configuration creates a new configured lineage.

### 3.2 `durable_learning_payload`

This projection contains every organism-readable learned field that may affect
behavior after an episode or restart: owner-scoped learned parameters,
retained carrier state, permitted persistent local summaries, organism-owned
archive entries, and learned policy state. Every leaf has one owner, one write
clock, one update rule, and an exact reader allowlist. Nothing is rebuilt from
the evaluator, WORLD truth, a pristine carrier, or a pre-learning state.

### 3.3 `causal_execution_metadata`

This projection contains state version, previous full-state digest, C0–C5 and
episode counters, process nonce, semantic-randomness coordinates and receipts,
event frontier, and **all current ephemeral buffers**. Those buffers include
current physical phase/frame state, sensory buffers, current query, current
eligibility/trace buffers, and transient action-selection state. They may
transport information only within the current episode. They cannot be read as
post-restart task memory or policy.

The three projections are a complete partition: every reachable state leaf
occurs exactly once, their union equals the complete state schema, and no leaf
is outside them. Each projection has its own canonical digest and the ordered
three digests determine `state_sha256`. The future machine companion must
generate the durable carrier-path manifest from the durable schema. Added,
missing, duplicated, cross-projection, or unclassified leaves are fatal.

The following remain outside all three projections: evaluator truth, score,
hidden WORLD rule, answer, expected action, future curriculum, pristine
carrier, pre-learning checkpoint, control-arm state, repository content,
reviewer state, and any external L0 hidden state.

## 4. Canonical clocks, copied without reinterpretation

The macro-step uses the architecture meanings exactly:

| clock | canonical meaning | permitted Nursery work |
| --- | --- | --- |
| `C0` | fast physical settle | receive prior WORLD observation; EAR encoding; BODY settle; retention observation |
| `C1` | local two-phase learning update | local statistics, temporal credit, owner-scoped update proposals and applications |
| `C2` | directed transition and thought step | retained-state read, THOUGHT candidate/uncertainty, AGENCY internal selection, registered directed/write events |
| `C3` | archive replay and consolidation | organism-owned episode selection, retrieval, and consolidation |
| `C4` | homeostatic schedule adaptation | consume the frozen noninformative schedule while HOMEOSTAT is disabled; no readout is renamed C4 |
| `C5` | world action and consequence | AGENCY decision gate/decision, MOUTH sole action, WORLD transition, observation and consequence |

Readout is not a new clock. MOUTH may produce its body-conditioned confidence
at its architecture-declared C2 phase before THOUGHT consumes that confidence;
THOUGHT then emits candidate and uncertainty, AGENCY selects, and MOUTH renders
the selected action at C5. `IF-AGENCY-THOUGHT` is its declared previous-epoch
gate, which prevents a same-epoch AGENCY/THOUGHT cycle. Every other interface
uses the producer/consumer clock, latency, and phase semantics already present
in `program/architecture/living_mind.json`. This document cannot alter them.

Each read names the exact write it consumed. Each write names the prior owner
state and every data-parent read. Future-clock, cross-control-lineage,
unregistered-namespace, or undeclared-constant parents are terminal failures.

## 5. One exact executable profile

The sole build target is `PROFILE-NURSERY-GROWTH-V1`.

Enabled organs are exactly:

```text
{WORLD, EAR, BODY, RETENTION, TEMPORAL, LEARNING,
 ARCHIVE, THOUGHT, AGENCY, MOUTH}
```

Disabled organs are exactly:

```text
{BINDING, SEPARATION, WIRE, N2, HOMEOSTAT, LANGUAGE, PI, ANALOG}
```

These bytes live in immutable identity. There is no optional organ, alias,
runtime flag, MVP subset, or state-carrying promotion between profiles.
Disabled organs cannot run, read, write, allocate a task-bearing cache, or
parent an event.

### 5.1 Real organism-owned action path

The load-bearing path is:

```text
WORLD.observation
  -> EAR.phase_drive
  -> BODY.phase_state
  -> RETENTION.trace
  -> THOUGHT.trajectory + THOUGHT.uncertainty
  -> AGENCY.decision + AGENCY.decision_gate
  -> MOUTH.action
  -> WORLD transition
  -> typed PriorWorldConsequence at next C1
  -> TEMPORAL.credit_signal
  -> LEARNING.parameter_delta
  -> owner-applied BODY/RETENTION/THOUGHT/AGENCY/MOUTH updates
  -> later retained-state-dependent action.
```

The candidate and uncertainty are computed from the current retained trace,
current observation-derived body state, organism-owned archive state, lawful
prior consequences, and the identity-bound noninformative inputs below. They
cannot contain or be reconstructed from a correct action. AGENCY receives no
alternate candidate source. MOUTH receives no alternate decision source. The
action field is absent from all external inputs.

This use of THOUGHT is the architecture-required candidate interface only. It
does not demonstrate continuous useful thought, counterfactual search, or any
THOUGHT rung.

### 5.2 Required-port closure

Every required port on the enabled graph is bound either to an enabled producer
through a canonical interface or to one of the frozen, identity-bound,
noninformative bindings below. “Disabled” alone never supplies a value.

| consumer port(s) | exact binding | why noninformative / permitted |
| --- | --- | --- |
| `BODY.homeostatic_schedule`, `THOUGHT.homeostatic_schedule`, `AGENCY.homeostatic_schedule` | `CONST-NURSERY-SCHEDULE`: one frozen valid schedule, digest in immutable identity | HOMEOSTAT is disabled; the value depends on no task, arm, outcome, target, or score |
| `BODY.directed_force` | `CONST-ZERO-DIRECTED-FORCE`: exact all-zero typed field | WIRE is disabled; zero adds no directed information or work |
| `THOUGHT.binding_state` | `CONST-EMPTY-BINDING`: canonical empty structured state plus absence receipt | BINDING is disabled; contains no key, value, label, or class information |
| `THOUGHT.predictive_target` | `CONST-NO-PREDICTION`: canonical empty distribution/absence receipt, never a uniform class guess | N2 is disabled; contains no destination, target, answer, or evaluator value |
| `LEARNING.task_nudge` | `CONST-ZERO-TASK-NUDGE`: exact zero field | Nursery forbids `EX-NUDGE`; all task effect must arrive through local statistics and typed temporal credit |
| `EAR.teacher_geometry` | absent optional value with `CONST-NO-TEACHER` receipt | Nursery forbids `EX-TEACHER`; the architecture marks this port optional |
| `ARCHIVE.external_write_selection` | absent optional value with `CONST-NO-EXTERNAL-ARCHIVE-WRITE` receipt | Nursery forbids `EX-ARCHIVE-DATA`; AGENCY's registered gate selects organism-owned writes |
| `ARCHIVE.semantic_margins` | `CONST-EMPTY-SEMANTIC-MARGINS`: canonical empty margin set plus absence receipt | SEPARATION is disabled; contains no candidate, rank, score, class, or answer information |
| `BODY.bath_and_work`, `THOUGHT.external_work` | one declared `EX-WORK` record split only by named consumer fields and accounting parents | supplies energy/work, never target, action, answer, score, or candidate |
| `THOUGHT.goal`, `AGENCY.goal` | one generic `EX-GOAL` record | only the frozen generic nursery goal; it cannot name the correct door/action for a cue |
| `TEMPORAL.outcome`, `THOUGHT.outcome_history`, `AGENCY.outcome` | the same §2 typed `PriorWorldConsequence`, projected only to each port's declared fields | WORLD-produced causal consequence, not evaluator score or an answer label; all projections retain the same action/transition parents |

All remaining required input ports are bound to canonical enabled-organ
interfaces. The future companion must enumerate them mechanically and prove
set equality with the architecture's required-port set. At minimum this
includes WORLD←MOUTH action; EAR←WORLD/BODY/LEARNING/ARCHIVE/AGENCY; BODY←EAR/
LEARNING; RETENTION←BODY/THOUGHT; TEMPORAL←LEARNING/RETENTION/WORLD/AGENCY;
LEARNING←BODY/TEMPORAL/AGENCY; ARCHIVE←EAR/TEMPORAL/LEARNING/AGENCY;
THOUGHT←RETENTION/MOUTH/TEMPORAL/ARCHIVE/AGENCY/LEARNING; AGENCY←WORLD/
THOUGHT/ARCHIVE/MOUTH/LEARNING; and MOUTH←BODY/LEARNING/AGENCY.

No constant may replace an enabled producer or a learned value. A future
builder finding another unbound required port must stop and amend the reviewed
contract rather than improvise.

## 6. Randomness: shared nuisance is not intervention randomness

The exact Nursery shared-nuisance law governs. The coordinator expands one
root-level `NUISANCE_r` table before any fork. Its arm-free semantic key is:

```text
(root, clock, phase, episode, component, operation, sample)
```

The key cannot include `arm`, `lineage`, `control_lineage_id`,
`comparison_pair_id`, verdict, score, or outcome. Main and controls cite the
same table digest and use byte-identical values at every common coordinate.
There is no stateful cursor and no adapter-local RNG.

If a later reviewed protocol requires stochastic intervention values, they
come from a separately named domain and key:

```text
INTERVENTION/<intervention_id>/V<n>\0
(root, intervention_id, target_path, event_ordinal, sample)
```

Those draws are intervention payloads, not nuisance, and are never asserted
equal to main-arm nuisance. Nursery v1's current reset, consequence shuffle,
and complement interventions are deterministic and consume no intervention
draw. A process nonce is custody metadata and never seeds either domain.

## 7. Identity, controls, and ablations

An ablation never mutates an immutable feature flag. It is an external,
parented intervention applied to a closed child control lineage:

```text
AblationEnvelope = {
  intervention_id,
  main_parent_state_sha256,
  child_control_lineage_id,
  immutable_identity_config_sha256,
  named target paths or gates,
  replacement operator and payload digest,
  intervention event and custody parents
}
```

The child preserves the exact immutable identity bytes and copies the parent's
durable payload before the named intervention. Its full state digest differs
because causal execution metadata advances. It cannot rejoin main. A feature
selector or organ-flag change is instead a new configured lineage and cannot
be called an ablation or same-organism control.

Every read observes the externally applied intervention through its ordinary
port. No adapter may discover `control_lineage_id`, arm name, expected verdict,
or evaluator state. Controls receive the same shared nuisance bytes. The
intervention envelope is custody evidence outside organism-readable state.

## 8. External L0 is absent here and closed for later use

LANGUAGE is disabled in Nursery. No L0 process starts, allocates hidden state,
opens IPC, or emits a byte during this profile.

A later LANGUAGE profile requires a new reviewed contract with a deny-by-
default process boundary. Its complete input allowlist may contain only:

- a content-bound public sensory/language payload intentionally presented to
  the organism;
- an organism-owned query or rendering request through a registered LANGUAGE
  input port;
- a frozen model/tokenizer/config manifest;
- explicitly budgeted deterministic inference metadata.

Its output allowlist may contain only the registered bounded embedding,
tangent/coupling, token, or rendering payload plus a receipt binding every
returned byte to allowed input parents.

Everything else is denied, including evaluator truth, hidden WORLD state,
correct action, answer, expected output, score, future curriculum or schedule,
checkpoint, pre-learning state, pristine carrier, control arm or lineage,
repository or Foundation corpus access, reviewer/ledger state, network, shell,
filesystem beyond sealed model/config handles, undeclared clock/randomness,
and undeclared IPC. L0 weights and hidden state remain outside organism state.
Any missing parent, extra input/output byte, side channel, or denied resource
is terminal. Model swap and complete LANGUAGE removal remain mandatory later
controls; L0 can never launder truth around the organism boundary.

## 9. Build and review ladder

No implementation follows directly from this text. The sequence is:

1. fresh architecture review of these exact bytes;
2. separately registered machine companion and build specification;
3. content-bound schemas for the three projections, ports, constants, event
   grammar, lineage, RNG domains, external-work accounting, and L0 denial;
4. deterministic unit qualification and hostile mutants;
5. causal single-organ and pairwise seams, including producer-corruption tests;
6. fresh built review of exact source and dependency closure;
7. a separately reviewed registered run request under Nursery v1;
8. one custody-controlled execution; independent replay and results review;
9. only then, evidence-ledger adjudication.

No level can be skipped by composing prose or importing a prior rig result.
Lean proves implications under explicit premises; certificates verify finite
algorithms; experiments test runtime refinement and causal behavior. None
substitutes for another.

## 10. Mechanical closure of the v1 FATAL findings

| finding | v1 defect | v1.1 closure | required future machine attack |
| --- | --- | --- | --- |
| F1 | caller supplied `Decision` and untyped `ExternalOutcome?` | §2 removes `Decision`; AGENCY alone emits it; the only consequence is the exact prior WORLD-parented typed record | attempt external action/decision, evaluator outcome, recipient/action/latency/parent mismatch, default substitution |
| F2 | four state partitions contradicted Nursery's three | §3 uses exactly the three Nursery projections and places every ephemeral buffer inside causal execution metadata | add, omit, duplicate, or cross-classify a leaf; read execution metadata as restart memory |
| F3 | C4 was renamed readout | §4 copies C0–C5 verbatim; C4 remains homeostatic schedule adaptation; readout/selection use C2/C5 | mutate a clock name/order, move readout to C4, violate interface latency/phase |
| F4 | MVP flags differed from Nursery and lacked a candidate path/required bindings | §5 retires the false MVP alias, freezes the exact Nursery organ partition, closes omitted-producer ports with noninformative constants, and requires RETENTION→THOUGHT→AGENCY→MOUTH→WORLD | required-port set equality; constant-information tests; corrupt THOUGHT candidate/uncertainty and verify AGENCY/action changes |
| F5 | RNG key included `arm` | §6 copies the exact arm-free nuisance grammar and separates any intervention domain | arm/lineage key mutation; table-byte mismatch; cursor or hidden adapter RNG |
| F6 | ablation changed identity-bound flags | §7 makes ablations parented external child-lineage interventions and treats feature changes as new configured lineages | mutate identity; rejoin control; expose control ID; let intervention alter unnamed paths |
| F7 | external L0 could launder truth | §8 disables it here and freezes the later deny-by-default I/O/resource closure | provide evaluator/WORLD/score/future/checkpoint/control/repository/network/IPC input or unparented output |

All seven closures are design obligations. None is an empirical or integration
claim.

## 11. Hard stops

Stop before build or execution if any of the following holds:

- v1 or its official FATAL review bytes differ from the authority history;
- a caller can supply a decision/action or an evaluator can supply consequence;
- a consequence lacks exact WORLD/action/recipient/clock/latency parents;
- the state schema has other than the exact three projections or an ambiguous
  leaf;
- C0–C5 differs from canonical architecture semantics;
- the profile differs from the exact Nursery organ partition;
- a required port is unbound, a constant depends on task/arm/truth, or a
  constant replaces an enabled producer;
- THOUGHT candidate/uncertainty or AGENCY decision can be bypassed by a default,
  script, true action, or external policy;
- shared nuisance contains arm/lineage/control identity, differs between
  matched coordinates, or shares a domain with intervention randomness;
- an ablation mutates immutable identity or a control rejoins main;
- an L0 process can read or emit any byte outside the deny-by-default closure;
- any machine companion, implementation, seed, fixture, pilot, scientific
  number, result, generated view, evidence transition, integration, capability,
  or rung credit appears in this design-only generation.

## 12. Required fresh-review attacks

The next reviewer must attack at least:

1. whether any caller-supplied field can determine AGENCY or WORLD action;
2. whether the typed consequence can be forged, replayed across actions, or
   delivered to an undeclared recipient/time;
3. exact three-projection leaf partition and restart-memory boundary;
4. exact clock names, order, interface phases, and absence of a renamed C4;
5. exact enabled/disabled set and required-port set equality;
6. whether each constant is truly information-free and identity-bound;
7. the causal dependence of AGENCY/action on THOUGHT candidate and uncertainty;
8. nuisance-key arm freedom, intervention domain separation, and hidden RNG;
9. immutable identity across external child-lineage ablation;
10. L0 evaluator/WORLD/score/future/checkpoint/control/repository/network/IPC
    denial and output-parent completeness;
11. preservation of every negative/evidence boundary cited by Nursery v1;
12. absence of implementation, science, or credit claims.

A `FATAL` creates v1.2 by new commit; these bytes are never repaired in place.
