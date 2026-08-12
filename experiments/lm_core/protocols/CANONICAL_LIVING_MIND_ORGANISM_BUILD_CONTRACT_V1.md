# Canonical Living Mind organism build contract v1

**Status:** design-only build contract. No implementation, runner, seed, pilot,
scientific result, evidence transition, integration, capability, or rung credit.

**Work item:** `LMWORK-0030` under `LM-CORE-RIG`

**Authority:** Foundation commit
`255460171577dc18622f302de8e5bbbdb1147b8f`, tree
`057b952fed6fd0697c95580f796f05e791058b2e`

**Claim:** `20260812T012137Z-LMWORK-0030-7263c11e`

This document sits *beneath* the reviewed
`NURSERY_GROWTH_GATE_V1.md`. The Nursery document freezes the scientific
question and its controls. This document defines the one organism that a later
builder must implement before that gate can run. It does not reopen or weaken
the Nursery contract.

## 1. The animal, not the pile

The build target is one persistent process-state lineage governed by one total
transition:

```text
step : OrganismState × PublicInput × ExternalOutcome? × Decision
       → OrganismState × PublicOutput × EventSlice
```

Every enabled mechanism participates through this transition. A result made by
separately initialized rigs, a reader rebuilt from the answer, or a state copied
from a control arm is not a result of this organism.

The first executable target is deliberately small:

> One language-free organism senses a finite world, chooses an action, receives
> an outcome through a lawful local credit path, changes its own durable state,
> survives a real process restart, and later behaves better because of that
> retained change.

That is the minimum `MVP-GROWTH-0`. The reviewed Nursery gate adds learning B,
selective revision, and transfer. Continuous thought, non-abelian journey state,
and language come later. None may be smuggled into the MVP as an oracle.

## 2. Canonical sources and precedence

A builder must resolve conflicts in this order:

1. `program/architecture/living_mind.json` — organ, clock, port, profile, and
   exogenous-channel authority.
2. `program/living_mind/work_registry.json` — exact authorized work and stop
   conditions.
3. `program/living_mind/evidence.json` — empirical status, corrections,
   retractions, and limitations.
4. `experiments/lm_core/mechanisms.json` — implementation compatibility state;
   it may never promote central evidence.
5. `NURSERY_GROWTH_GATE_V1.md` — scientific gate and verdict contract.
6. This document — executable organism shape beneath that gate.

Generated views are pure views. Prose memory, chat receipts, branch names, and
local status summaries never override these sources.

At this authority commit there are 18 registered organs and 280 registered Lean
declarations. Only BODY has a non-noop adapter. BODY is a reviewed-with-
narrowing development demonstration, not independently validated and not
integrated. The other 17 adapters are no-op scaffolds. This is the starting
condition, not an embarrassment to hide.

## 3. State is a typed partition

Every byte reachable by the organism belongs to exactly one leaf of one of four
partitions:

```text
OrganismState = {
  identity: ImmutableIdentity,
  durable: DurableOwnedState,
  episode: EphemeralOwnedState,
  causal: CausalMetadata
}
```

### 3.1 Immutable identity

The identity partition contains:

- `organism_id` and lineage root;
- exact architecture, mechanism registry, implementation manifest, and
  protocol digests;
- enabled/disabled feature flags;
- topology, dimensions, public vocabulary, and frozen numeric configuration;
- schema and serialization versions.

No transition may change an identity leaf. A configuration change creates a
new organism lineage and cannot count as learning.

### 3.2 Durable owned state

The durable partition contains only state that may causally affect behavior
after an episode or restart:

- learned couplings or local parameters;
- retained carrier state;
- persistent eligibility summaries explicitly allowed by a reviewed protocol;
- archive entries the organism can lawfully retrieve;
- learned policy state.

Every leaf has exactly one owning organ, one schema, one write clock, and a
declared reader allowlist. A durable leaf cannot be reconstructed from evaluator
truth at restart.

### 3.3 Ephemeral owned state

The episode partition contains current physical phase/frame state, sensory
buffers, local traces, current query, and transient action-selection state. It
may carry information within the current episode only. A field that affects a
post-restart answer is durable by definition, regardless of its name.

### 3.4 Causal metadata

The causal partition contains state version, previous full-state digest,
clock/episode counters, semantic RNG coordinates, receipt frontier, process
nonce, and event-parent identifiers. It is audit evidence and may not be read as
task memory or policy.

### 3.5 Things outside the animal

The following never enter any organism partition:

- hidden world rule, answer, expected action, score, or future curriculum;
- pristine carrier or pre-learning checkpoint;
- evaluator truth and control-arm state;
- repository checkout, Foundation ledger, or reviewer verdict;
- language-model hidden state when LANGUAGE is a removable external surface.

An evaluator joins public output to hidden truth outside the organism and emits
a score event that the organism cannot read. If a later learning rule consumes
outcome, the world emits a separate bounded `EX-OUTCOME` payload whose content
and recipient are frozen independently of the score.

## 4. One transition, six clocks

One macro-step has the canonical C0–C5 order. Disabled organs emit explicit
`disabled_noop` receipts; they do not disappear from the trace.

| clock | transition phase | allowed work |
| --- | --- | --- |
| C0 | sense and physical settle | WORLD emits public observation; EAR encodes; BODY advances the exact physical state |
| C1 | local trace/update preparation | BINDING/SEPARATION form local structure; TEMPORAL updates eligibility; LEARNING computes owner-local proposals |
| C2 | committed internal write | owner validates and applies a bounded update; WIRE/RETENTION writes occur only through registered ports |
| C3 | internal retrieval/replay | ARCHIVE or RETENTION may return content through a declared query; no evaluator truth is reachable |
| C4 | readout | carrier-native readouts produce typed candidate actions or internal propositions |
| C5 | decision and actuation | AGENCY selects one decision; MOUTH alone renders the selected public action to WORLD |

Each read points to the exact write it consumed. Each write points to its prior
owner state and all data-parent reads. A downstream event may not cite a future
clock, another control lineage, or an unregistered namespace. The next state
hash binds the ordered event slice.

The transition must be total over declared inputs. An invalid port, unknown
flag, failed numerical precondition, missing parent, or non-finite value emits a
typed terminal failure; it may not silently no-op or substitute a default.

## 5. Ownership and port law

For every mutable leaf the machine-readable companion must declare:

```text
path, owner, persistence, schema, read_clocks, write_clock,
authorized_readers, update_rule_id, feature_flag, reset_rule,
ablation_rule, serialization_rule
```

The later validator must prove:

- the declared paths exactly partition all mutable leaves;
- one and only one owner exists per path;
- only the owner writes it;
- every cross-organ read has an immutable grant naming owner, key, requester,
  clock, and purpose;
- evaluator/world truth has no grant into organism state;
- a disabled feature has no reachable writes and no residual cache;
- ablation changes only its named leaves and records a parented intervention.

No shared Python object, module global, hidden cache, environment variable,
temporary file, or process-local singleton may carry task information around
the port law.

## 6. Deterministic randomness

All stochastic roles use the existing semantic RNG law: a canonical record over
`root_seed, organ, arm, episode, replicate, component, operation, sample`,
SHA-256, then eight big-endian `u32` words into `SeedSequence/PCG64DXSM`.

Different semantic roles use different coordinates. Matched controls reuse the
same nuisance coordinates and differ only at the named intervention. Raw draws
are retained where a statistical null depends on their law. A process nonce is
custody metadata, never an RNG seed. A fresh process must reproduce trajectory
substance while producing a different full run/custody digest.

No worker chooses or replaces a scoring seed. Burned, calibration, regression,
and scoring cohorts are separate typed sets. An interrupted scoring attempt is
preserved and consumes its seed unless its preregistration explicitly says
otherwise.

## 7. Feature flags and ablations

Every architecture organ retains its canonical flag:

```text
organ.world       organ.body        organ.learning
organ.ear         organ.binding     organ.retention
organ.separation  organ.mouth       organ.wire
organ.n2          organ.temporal    organ.archive
organ.homeostat   organ.thought     organ.agency
organ.language    organ.pi          organ.analog
```

In addition, each nontrivial adapter mechanism has a versioned selector beneath
its organ flag, for example `body.u1_reciprocal_v1` or
`wire.su2_holonomy_v1`. Exactly one selector per enabled organ is active unless
the profile explicitly declares a composition.

An ablation is a parented transition, not a second hand-built rig. It preserves
identity except for an externally declared intervention envelope, starts from
the exact parent state, changes only named owned leaves or gates, and can never
rejoin the main lineage.

Required generic ablations are:

- plasticity frozen;
- durable memory reset;
- outcome shuffled with draw receipts;
- carrier corruption and carrier replacement;
- readout disabled or corrupted;
- maintenance disabled;
- external lookup absent;
- answer-leak sentinel;
- restart from the pre-learning checkpoint.

## 8. Current mechanism crosswalk

The table records current truth, not desired truth. “Formal” means a theorem
about explicit premises; it does not mean the runtime mechanism is implemented.

| organ | formal/evidence anchor | rig status at authority | role and gate |
| --- | --- | --- | --- |
| WORLD | `LM-WORLD-ACTION-LOOP`; source-reported composition evidence only | no-op, not imported | finite causal nursery; required in MVP-0; world truth stays external |
| BODY | `kuramoto_hasGradientAt`, `kuramoto_gradientFlow_descent`, `restrictedKuramotoFlow_velocity`; `LMEV-0006` | U(1) causal seam; dev demonstration, reviewed with narrowing, unintegrated | physical substrate; already unit-qualified, still needs a multi-organ seam |
| LEARNING | `symUpdate_globalScalar_null`, `symUpdate_differenced_active`, finite-EP identities; `LMEV-0008` | no-op | local, structured outcome modulation; uniform scalar broadcast is forbidden; MVP blocker |
| EAR | mouth/Zeeman input identities are partial formal ingredients | no-op; historical semantic surface quarantined | language-free public observation encoder in MVP; no teacher geometry |
| BINDING | grounded-symbol theorems are conditional; joint-relaxation evidence is not imported | no-op | disjoint key/value binding; MVP blocker |
| RETENTION | `retention_forces_zero_plasticity`, `segregated_escape`; `LMEV-0046` mixed and unreviewed, `LMEV-0068` reviewed negative for the bounded sparse writer | no-op | durable carrier; the current local writer is not assumed to work; primary MVP blocker |
| SEPARATION | cancellation and null-broadcast nodes | no-op | keeps keys/outcomes/owners distinct; required for truthful controls |
| MOUTH | `mouthCouplingEP_affine`, `wta_clean_winner_iff`; dynamical winner selection remains open | no-op | sole public actuator; static WTA algebra is not an action policy; MVP blocker |
| WIRE | `twistedBondEnergy_channel_split`, `twistedTwist_active`, `directNonreciprocalFlow_no_scalarPotential`; pure-gauge routes are known nonfunctional | no-op | later directed/addressed connection; off in MVP-0 unless a reviewed minimal port requires it |
| N2 | no executable authority; historical completeness/positive-enclosure gaps | no-op and prohibited | off through Nursery; later predictive controller only |
| TEMPORAL | local eligibility algebra and null-broadcast boundary; runtime refinement open | no-op | delayed local credit; required in MVP-0 if outcome is delayed |
| ARCHIVE | evidence and architecture define replay boundary, not a validated adapter | no-op | checkpoint/restart custody first; organism-readable replay enters only after a separate gate |
| HOMEOSTAT | no current canonical adapter evidence | no-op | later viability regulation; not used to manufacture MVP success |
| THOUGHT | no canonical non-settling useful-dynamics result | no-op | later endogenous question/itinerancy stage; no “circulation = thought” proxy |
| AGENCY | finite action arbitration exists architecturally; no validated policy | no-op | chooses one action from organism state; MVP blocker |
| LANGUAGE | `groundedSymbol_*` gives conditional interface laws; causal protocol remains blocked pending N2 repair/review | no-op | frozen removable ear/mouth after nonverbal growth; never part of MVP evidence |
| PI | no validated deployment adapter | no-op | post-validation scale/deployment only |
| ANALOG | no validated deployment adapter | no-op | post-validation physical transfer only |

Non-abelian mathematics is present and real:
`plaquette_so3`, `network_composition_descent`,
`network_su2N_certified`, and the SU(2) bridge chain. Runtime use is absent.
`LMEV-0048` reports order-sensitive encoding but no certified reader;
`LMEV-0052` leaves held-out non-enumerative reading open. Therefore SU(2)
journey/sequence state is a later adapter with its own qualification, not a
hidden feature of the U(1) BODY.

## 9. Build profiles

### 9.1 `PROFILE-MVP-GROWTH-0`

Enabled: WORLD, BODY, EAR, BINDING, SEPARATION, LEARNING, RETENTION,
TEMPORAL, MOUTH, AGENCY.

Disabled: WIRE, N2, ARCHIVE replay, HOMEOSTAT, THOUGHT, LANGUAGE, PI, ANALOG.
Checkpoint/restart is supplied by the trusted supervisor; no organism-readable
archive is enabled.

This profile may be built only after each enabled non-BODY adapter has passed
its unit and seam gates. Its sole maximum result is adaptation + learning +
restart retention in a finite language-free world. It does not test cumulative
growth, revision, or transfer.

### 9.2 `PROFILE-NURSERY-GROWTH-1`

Same organism and adapter bytes as MVP-0, with the reviewed curricula A/B,
world revision, and held-out recombination. Passing it earns only the narrow
development sentence frozen in `NURSERY_GROWTH_GATE_V1.md`.

### 9.3 `PROFILE-SEQUENCE-2`

Adds WIRE with a separately qualified SU(2) carrier and a fixed held-out
non-enumerative reader. It must first prove zero-delay write/read, corruption
dependence, then delay retention, then plan use. An order tuple or answer may
never enter the reader.

### 9.4 `PROFILE-THOUGHT-3`

Adds HOMEOSTAT and THOUGHT only after a preregistered non-settling mechanism has
a bounded state space, endogenous destination/question signal, carrier-writing
attribution, and useful downstream consequence. Motion alone is unheadlinable.

### 9.5 `PROFILE-LANGUAGE-4`

Adds a frozen external L0 through removable LANGUAGE ports. L0 weights and
hidden state remain outside the organism. The organism learns the tangent/
coupling bridge, and a model-swap control must preserve grounded behavior. The
nonlinguistic profile must still pass with LANGUAGE removed.

## 10. Required test ladder

No level may be skipped by narrative composition.

### L0 — deterministic unit qualification

For each adapter:

- exact input/output schema and owner law;
- deterministic seed replay;
- finite-value and bound checks;
- positive instrument control and negative/null control;
- source-byte manifest and mutation tests for load-bearing premises.

### L1 — causal single-organ seam

The adapter runs through `OrganPort`, not a private harness shortcut. Every read
and write is parented. A fully resealed fabricated trace must pass structural
validation and then fail independent recomputation or semantic walking.

### L2 — pairwise seam

Each new adapter is composed with the already accepted prefix. The recipient
must consume the producer’s actual output. Corrupting or replacing that output
must change behavior toward the frozen control. Supplied-answer locals and
reconstructed carriers are prohibited.

### L3 — persistent-lineage gate

One organism learns, is killed, restarts from its sealed state, and retains the
behavior. A reset-to-naive arm and a frozen-plasticity arm establish learning
and retention separately.

### L4 — Nursery integration

Run the reviewed Nursery Growth Gate: A, restart, B without erasing A,
selective revision, and held-out recombination. Independent replay and a fresh
results referee precede any ledger transition.

### L5 — sequence, thought, and language expansions

Each is a new registered gate with its own controls. They do not retroactively
upgrade Nursery evidence.

## 11. Certificates and review boundary

Every future build cohort must content-bind:

- architecture/profile/owned-state schemas;
- exact source blobs and dependency closure;
- Lean declaration names and the compiled registry identity actually relied on;
- command, interpreter/toolchain, environment, seed classes, and raw inputs;
- deterministic fixture records and hostile mutants;
- reviewer report and official event lineage.

Lean establishes mathematical implications under explicit premises. Portable
certificates check finite algorithms and identities. Empirical protocols test
runtime refinement and causal behavior. None substitutes for another.

An author may build; a distinct fresh reviewer attacks the exact bytes. A
passing design review authorizes only the next build specification. A built
review authorizes only a registered execution request. A scientific result
remains development-tier until its independent review and ledger adjudication.

## 12. Machine-readable companion required before implementation

The next work item must introduce a schema-validated companion generated from
the architecture and mechanism registries, not a hand-maintained second truth.
It must include:

- profile and exact feature selectors;
- complete owned-state path partition;
- port/grant/clock table;
- mechanism → Lean/evidence/implementation/scar mappings;
- test-ladder status with separate `demonstrated`, `reviewed`,
  `independently_validated`, and `integrated` fields;
- build dependencies and blockers.

The generator must fail if an organ, mutable path, interface, evidence record,
or formal declaration is missing or ambiguous. A generated human board is then
a pure rendering of that companion.

## 13. Next lawful work

After a fresh architecture review passes this exact document:

1. build and review the generated companion/validator;
2. implement the smallest missing adapter in the MVP prefix, one at a time;
3. qualify each at L0/L1 and compose it at L2;
4. run MVP-GROWTH-0 only after all its adapters are built-reviewed;
5. run Nursery only after MVP-0 passes and the trusted execution boundary is
   operational;
6. add sequence, thought, and language in that order unless new evidence changes
   the registered frontier.

Current hard blockers are explicit: LEARNING has no runtime refinement;
RETENTION's bounded sparse writer failed to form a recognizable signal;
MOUTH/AGENCY have no validated dynamics; truth-severed cross-organ ports and the
trusted external-worker boundary remain incomplete. The organism is therefore
designed but not yet built. The next honest milestone is not “full mind.” It is
one small animal that truly learns and remembers through its own state.
