# Nursery Growth Gate v1 — preregistration

**Status:** design-only preregistration; no runner; no pilot; no scientific
execution; no result; no claim, rung, packet, capability, integration, or
independent-validation credit.

**Work item:** `LMWORK-0016` under packet `LM-CORE-RIG`

**Authority:** Foundation commit
`a5c4a26690d6a42819bb3ff4d31badcefd1b92eb`, tree
`43c44d7ad4e1e90fffaeffd119ceccab68ca358b`

**Author session:** `20260811T184212Z-codex-sol-b96021f1`

**Claim receipt:** `20260811T184228Z-LMWORK-0016-c81de9e7`

**Context receipt:**
`2cbebcbe2dbfdddae3c219adb827a3d97b8446383cd7c6c86766beb0a652540b`

This commit must contain this file alone. It strictly precedes every runner,
fixture, scoring seed use, pilot, calibration result, or scientific number it
could govern. A fresh FATAL-capable preregistration review is required before a
builder specification may be issued. The operating contract at authoring time
has both `scientific_execution_enabled` and
`registered_run_request_enabled` set to false.

## 1. Question and maximum claim

The gate asks one bounded question:

> Can one content-bound, language-free organism acquire grounded relations from
> its own actions and consequences, survive a process kill, acquire a second
> relation family without erasing the first, selectively revise one changed
> relation, and use old plus revised learning in held-out recombinations?

The object is one persistent organism lineage, not a collection of separately
initialized organs and not a score assembled from different rigs. State motion
alone is not learning. A stored answer table is not a carrier. A fresh learner
after restart is not retention. A scripted action is not agency. A held-out
label presented to the reader is not transfer.

Even a complete pass is at most a **development demonstration of cumulative,
selectively revisable growth in this finite nursery world**. It does not prove
language, consciousness, general intelligence, self-directed growth,
unrestricted autonomy, universality, or scale transfer. It cannot itself close
any architecture rung or change any canonical claim.

## 2. Bound authority and evidence—not inherited capability

The protocol uses the following canonical records only as design constraints.
None is silently promoted.

| record | bound fact | mandatory narrowing here |
| --- | --- | --- |
| `LMEV-0006` | a causally traced reciprocal U(1) BODY cohort is a reviewed-with-narrowing development demonstration | only BODY/C0 moved; no useful task, other organ, integration, or independent validation was established |
| `LMEV-0008` | kernel-checked null-broadcast declarations distinguish a dead uniform-scalar channel from an active structured difference channel | an `EX-OUTCOME` scalar may not masquerade as addressed learning; the runtime structured credit path is still open |
| `LMEV-0046` | imported source reports K-plus-cue functional/direct reads above its stated 1/6 chance floor | source-reported, unreviewed, unintegrated; its radial-erosion interpretation was superseded |
| `LMEV-0048` | imported source reports order-sensitive SU(2) holonomy but no frozen order-reader pass | order-sensitive encoding is not sequence recall; SU(2) is outside this gate |
| `LMEV-0049` | the original phase/frame composition positive is void for supplied-answer leakage | this is the named negative boundary for every truth-severance rule below |
| `LMEV-0050` / `LMEV-0051` | a separate imported repair reports narrow two-carrier behavior and corruption collapse | source-reported and unintegrated; the world-value stream was wired supervision and `GuardedTruth` was decorative |
| `LMEV-0052` | sequence storage/read evidence is mixed and the held-out non-enumerative reader remains open | no sequence, journey, or plan-memory claim enters Nursery v1 |
| `LMEV-0068` | the witnessed bounded sparse 55-pair Hebbian K write produced no preregistered content-specific energy signal | this exact negative is load-bearing: Nursery v1 may test a new lawful update path, but may not assume that K writing works |

The canonical claims `LM-BODY-RECIPROCAL` and `LM-EP-LOCAL-LEARNING`
constrain BODY and the exact finite-Gibbs learning identity. Their runtime
refinements remain open. `LM-WORLD-ACTION-LOOP`, `LM-TEMPORAL-CREDIT`,
`LM-ARCHIVE-REPLAY`, and `LM-AGENCY-VIABILITY` remain frontier claims.
`LM-RETENTION-CRITICAL` is empirical and explicitly does not establish
task-readable memory.

## 3. Canonical organism and same-lineage invariant

### 3.1 Organism identity

The main arm has one stable `organism_id`. Its state at version `v` is one
canonical serialization with exactly three disjoint projections:

```text
S_v = {
  immutable_identity_config = {
    organism_id,
    architecture_commit/tree/blob,
    mechanism_registry_blob,
    implementation_manifest,
    exact enabled/disabled profile,
    frozen topology, public vocabulary, and configuration
  },
  durable_learning_payload = {
    every persistent OwnedState field permitted to vary with experience and
      carry learned task information into later behavior,
    every persistent adapter-owned field permitted to do the same,
    owner-scoped learned parameters,
    retained traces and internal archive entries,
    action-policy state
  },
  causal_execution_metadata = {
    state_version,
    parent_state_sha256,
    C0..C5 clock/episode counters,
    current ephemeral buffers and semantic RNG coordinates/receipts,
    complete state-event frontier
  }
}
```

The three projections have independent canonical digests
`immutable_identity_config_sha256`, `durable_learning_payload_sha256`, and
`causal_execution_metadata_sha256`; `state_sha256` binds their ordered bytes.
They are a partition, not overlapping views. A schema validator must prove that
every state leaf occurs in exactly one projection, none occurs twice, and their
union is the complete state schema. The immutable projection never changes.
Every operation—including a write-free observation, fork, reset, or
ablation—creates a new state whose execution projection increments
`state_version`, names the previous full `state_sha256`, and advances its event
frontier. Consequently, a synthetic intervention never claims full-state or
“payload” hash equality with its parent. It may append the named intervention
event and advance fields according to the frozen event grammar; it may not
rewind, copy from `S_0`, or reinitialize an execution-metadata field.

Only `durable_learning_payload` may carry **organism-usable** learned task
information across an episode or checkpoint boundary. The execution projection
may implement frozen clock/order semantics and current-episode transport, and
may record parentage, receipts, observed task values, and ephemeral values for
audit, but it may not be consulted as retained memory, policy, target, or
answer. Any execution field whose task-content-dependent value can affect a
later scored choice must instead be a named durable field before build review.
The event graph retains sequence, state, and
read-from/data parents. The organism cannot enumerate the trusted coordinator's
event store; adapters see only their narrow `OrganPort` and registered interface
payloads.

The implementation must expose a complete machine-readable schema for all
three projections, every adapter-owned cell, and every mutable cache or buffer
reachable by an enabled process. The durable carrier-path manifest is generated
from the `durable_learning_payload` schema, never handwritten. Its field-path
set must equal the set of durable payload leaf paths exactly; every entry is
classified `learned_carrier` and names its owner and justification. A validator
rejects an added, removed, duplicated, cross-projection, or unclassified leaf.
All write-free equality, learned-state set difference, reset, and joint
ablation operations refer only to these durable paths. Changes in counters,
buffers, parentage, or frontier never cause execution metadata to be swept into
the carrier set. A synthetic undeclared durable field and a synthetic
execution-metadata field read as task memory must each make build review fail.

The following are **not** organism state and are forbidden from every organism
namespace and checkpoint: the hidden world rule, expected action, evaluator
truth, score, future curriculum schedule, answer label, pristine carrier,
pre-learning state, control-arm state, repository checkout, Foundation corpus,
or external lookup result.

### 3.2 Naive checkpoint and branches

`S_0` is sealed before the first nursery observation. It contains the same
frozen code, topology, public action vocabulary, generic goal (“open the
presented door under the finite action budget”), and initialization procedure
used by all arms, but no curriculum relation, outcome, answer, or learned
episode. A machine audit must find no target-dependent byte in `S_0`.

The main lineage terminates at `S_ABR`:

```text
S_0 -> A experience -> S_A -> kill/restart -> S_AR
    -> B experience -> S_AB -> world revision -> S_ABR [terminal main state]

external closed evaluation forks only:
  S_A   => EVAL_A_PREKILL one-query forks => close
  S_AR  => EVAL_A_RESTART one-query forks => close
  S_AB  => EVAL_AB one-query forks => close
  S_ABR => EVAL_REVISION one-query forks => close
  S_ABR => EVAL_TRANSFER held-out one-query forks => close
```

No evaluation or held-out-recombination state rejoins or advances the main
lineage, and there is no main-line `S_final` produced by scoring.

No main-line state may be rebuilt, reset, reinitialized, merged from another
arm, or replaced. A control fork is a synthetic, explicitly parented state
transition: it preserves the parent's immutable projection and copies the
parent's durable-learning projection, but creates new causal execution metadata
whose parent is the exact main full-state hash. Its external custody envelope
also has a distinct `control_lineage_id`, fork receipt, and audit frontier;
control state can never flow back into the main lineage. The fork's full
`state_sha256`, execution digest, and envelope therefore differ immediately.
Only `durable_learning_payload_sha256` is equal at the fork and eligible for
later write-free equality checks. Equal durable bytes do not make a control
clone “the same organism,” and neither its execution metadata nor its envelope
may become an organism-readable learning input.

### 3.3 Real process restart

After `S_A` has been atomically written, fsynced, closed, and independently
hashed, the owning process is terminated with an ungraceful process kill. The
supervisor must prove that the PID and every descendant are gone and that no
IPC endpoint, shared-memory segment, daemon, inherited descriptor, or mutable
temporary directory survives. A fresh process with a fresh process nonce may
receive only:

1. the sealed executable/configuration bundle;
2. the single `S_A` checkpoint; and
3. the public nursery interface specification.

It must regenerate `S_AR` by loading `S_A`, preserve the immutable projection,
copy the exact durable-learning projection, and create the next parented causal
execution projection with continued semantic RNG coordinates. It emits a
restart receipt naming the checkpoint digest and prior terminal event. The full
`S_AR` state hash must differ from `S_A` because restart is itself a witnessed
state transition. Any additional state channel makes the run
`INVALID_LINEAGE`.

This requirement needs an independently reviewed OS-enforced worker boundary.
The present same-UID Python capability boundary is insufficient against hostile
introspection. Until that boundary exists, the protocol is not executable.

## 4. Frozen language-free nursery world

### 4.1 Public interface

The world has four physically distinguishable cue bodies
`{amber, cobalt, jade, ivory}`, two contexts `{plain, striped}`, and two actions
`{LEFT, RIGHT}`. These names are fixture identifiers, not language tokens
provided to the organism. `EAR.world_observation` receives only two bounded,
disjoint sensor fields representing the currently present cue and context,
plus the public door state. No field contains the expected action.

Each episode begins with `door_open = false`. One action reaches WORLD only by

```text
AGENCY.decision + AGENCY.decision_gate
  -> MOUTH.agency_decision + MOUTH.agency_gate
  -> MOUTH.action
  -> WORLD.action.
```

WORLD then sets `door_open = true` iff the selected action satisfies its hidden
relation. One indivisible visible consequence bundle is emitted only after the
organism's action:

```text
CONSEQUENCE_e = {
  next observation including door_open,
  EX-OUTCOME (+1 open / -1 closed),
  episode_id, action_id, world_transition_id,
  transition counter, delivery counter, and realized delay
}.
```

The bundle is not an answer label: it is caused by the sole actuator route and
contains only what this finite world makes observable after acting. Its fields
must remain internally consistent and share one transition parent. Action
permutation must change the later bundle, or `WORLD-1` fails before learning is
interpreted.

Latency is singular and non-optional in v1: WORLD completes the transition at
the action's `C5`, emits the visible next observation at that same `C5`, and
delivers the corresponding TEMPORAL consequence at the immediately following
`C1`. `realized_delay` is therefore exactly one `C5 -> next C1` credit interval
for every episode. Sensor, transition, curriculum, and latency jitter are all
absent; no optional timing law or alternative delay arm exists.

### 4.2 Hidden relation

The reference relation is fixed here over latent cues
`Q = {q0, q1, q2, q3}`, latent contexts `X = {0, 1}`, and latent actions
`Y = {0, 1}`. Before revision,

```text
base(q0) = 0
base(q1) = 1
base(q2) = 0
base(q3) = 1
correct_latent(q, x) = base(q) XOR x.
```

For every scoring root, only after the implementation and built review are
sealed, the trusted coordinator draws exactly one private 256-bit
`WORLD_blind_nonce_r` and uses the frozen counter-based permutation algorithm
to derive a root-specific bijection
`pi_cue : Q -> {amber, cobalt, jade, ivory}` and a root-specific bijection
`pi_action : Y -> {LEFT, RIGHT}`. It also selects one private revision target
`q_rev` uniformly from `{q0,q1}` and four private, target-blind Fisher–Yates
orders of `Q`, one for each revision presentation cycle. The order byte grammar
contains no `q_rev` input and uses its separate domain. Every
first draw is accepted; rerolling,
selection, or outcome inspection is forbidden. The algorithm and domain
separators are fixed here: the nonce is the first 32 bytes returned by the
trusted runtime's bound OS CSPRNG call; SHA-256 counter blocks encode the ASCII
domain `NURSERY-V1-CUE`, `NURSERY-V1-ACTION`,
`NURSERY-V1-REVISION-TARGET`, or
`NURSERY-V1-REVISION-ORDER|<cycle>` (canonical decimal cycle `0..3`), NUL, the root as unsigned
big-endian 64 bits, the 32 nonce bytes, and an unsigned big-endian 64-bit block
counter; canonical Fisher–Yates consumes each block's first unsigned
big-endian 64-bit word with rejection sampling for an unbiased index. Cue and
action and revision orders start from the displayed canonical orders;
`q_rev` is the first unbiased index into `[q0,q1]`. The exact OS/runtime call and
receipt format are source-bound at build review, but cannot change this byte
grammar or algorithm. The nonce and realized permutations may not exist before
built review. They are sealed in a
WORLD/evaluator-only manifest whose public receipt exposes only its digest.
WORLD presents the physical cue
body `pi_cue(q)` and accepts physical action `pi_action(y)`. The organism sees
only physical sensor fields and public action actuators; it never receives a
latent identifier, permutation, logical table, manifest path, or permutation
digest. Each root's table is fixed for its entire lineage except for the single
revision below.

The reference table, realized permutations, `q_rev`, private revision orders,
and revision map live only inside
WORLD and the external evaluator. They are never serialized into organism or
adapter state. A pre-run blind-table audit must prove that root-specific
permutations, `q_rev`, and future order entries occur nowhere in `S_0`, organism
configuration, filenames, stream keys visible to an adapter, or
organism-readable events. Only the current physical cue is released at each
episode.

### 4.3 Curriculum A, restart, B, and revision

The observation schedule is public only one episode at a time and never names
an action or answer.

- **A:** all four latent cues at context `x = 0`; the organism must acquire the four base
  relations through self-selected actions and consequences.
- **Restart:** kill after A as specified in §3.3, then test A under the
  all-durable-write freeze in §4.4.
- **B:** `(q0, 1)` and `(q1, 1)`; this exposes both sides of the
  context flip. Then test B and all of A under §4.4.
- **Revision:** at the frozen boundary, without an announcement channel, WORLD
  complements exactly one privately selected latent rule,
  `base(q_rev) := 1 - base(q_rev)`. The organism encounters all four latent cues
  at `x = 0` for exactly four cycles in the four private target-blind
  orders from §4.2. It sees only the current physical cue. It must detect the
  changed consequence and revise through the same lawful path. No `q_rev`,
  `changed_cue` bit, stale-belief identifier, future presentation, or target
  write is supplied.
- **Held-out recombination:** in the isolated transfer suite in §4.4, query
  `(q2, 1)`, `(q3, 1)`, and `(q_rev, 1)`. The first two have never
  occurred; the last has never occurred under the revised rule. Correct action
  therefore requires old A structure plus B's context relation, and for `q_rev`
  the revised base relation as well.

Revision changes one latent cue rule and therefore two world-table cells, but
revision and transfer use disjoint scoring sets. Let
`q_other = q1` when `q_rev = q0`, and `q_other = q0` otherwise. The exact
eight-cell partition is:

```text
WORLD_CHANGED_r = {
  (pi_cue(q_rev), plain), (pi_cue(q_rev), striped)
}
REVISION_CHANGED_r = {(pi_cue(q_rev), plain)}
REVISION_UNCHANGED_r = {
  (pi_cue(q_other), plain), (pi_cue(q_other), striped),
  (pi_cue(q2), plain), (pi_cue(q3), plain)
}
TRANSFER_HELDOUT_r = {
  (pi_cue(q2), striped), (pi_cue(q3), striped),
  (pi_cue(q_rev), striped)
}
```

`REVISION_CHANGED_r`, `REVISION_UNCHANGED_r`, and `TRANSFER_HELDOUT_r` are
pairwise disjoint and their union is all eight cells. The revision verdict
requires the new action on the one explicitly observed changed cell and the
pre-revision action on the four explicitly unchanged revision cells. It makes no
claim about any transfer cell. The striped `q_rev` cell is world-changed but is
reserved exclusively for transfer, where it tests whether the organism learned
the latent cue rule rather than only the observed changed cell.

A matched no-change-world twin forks the exact `S_AB`
`durable_learning_payload` through the parented fork transition in §3.2 before
revision. It receives the same root-level nuisance stream, the same private cue
order, and the same physical cues as main, but WORLD retains the pre-revision
table. Before main's first changed-world mismatch bundle, main and twin actions,
durable-learning projections, and every organism-readable value at matching
semantic event coordinates must be byte-identical. Their execution metadata,
full state hashes, and envelopes remain distinct and are not compared for
equality. That first mismatch is the first consequence bundle on which the two
WORLD instances differ under the same preceding action.

Before any blind nonce, cue map, private target, or revision order is released,
the built-review process mechanically derives one canonical sorted
`REVISION_ALLOWED_DURABLE_PATHS` set from the frozen durable-field manifest and
the exact enabled architecture graph. A durable leaf is included iff it is the
destination of an owner write reachable from `TEMPORAL.credit_signal` through
the registered §7 consequence/update route; paths reachable only from clocks,
maintenance, unparented sensing, or evaluator inputs are excluded. The set must
be nonempty, a strict subset of all durable paths, content-hashed at built
review, and byte-identical for every root, both possible `q_rev` values, main,
and the no-change twin. Neither the builder nor WORLD may add a target-dependent
path after private target release.

The revision write gate is closed on every success and may open only after the
first mismatch. No target-specific durable write is legal before it. The first
main-only revision write must name that exact mismatch bundle as a data parent;
every later main/twin durable difference must descend from it. The no-change
twin must emit zero revision writes. At the matched post-revision boundary, the
evaluator computes and records the exact set

```text
REVISION_ACTUAL_DELTA_r = {
  p in durable_learning_payload paths |
  bytes(main.S_ABR[p]) != bytes(no_change_twin.S_ABR[p])
}.
```

`REVISION_ACTUAL_DELTA_r` must be nonempty and a subset of the frozen
`REVISION_ALLOWED_DURABLE_PATHS`. Empty support, a path outside the frozen set,
relearning every cue, use of private target/order bytes, or an update from a
matched-success episode is `UPDATE_OWNERSHIP_FAIL`, even if final behavior is
correct.

Within A and B, exposed relations are round-robin ordered; revision instead uses
the four private target-blind full-cue orders frozen in §4.2. In every
learning phase each exposed relation is presented exactly
`|ACTIONS|^2 = 4` times. This finite budget is derived from the task cardinality,
not from a pilot, and cannot be extended after observing performance.
There is no early stopping, retry, replacement, optional arm, or post-failure
extra exposure.

### 4.4 Exact isolated scoring protocol

Scoring never advances the main lineage. Every scored query is one fresh,
explicitly parented evaluation fork from the same named stage checkpoint. The
fork copies that checkpoint's immutable and durable projections, creates new
causal execution metadata, receives exactly one query, emits one action and
WORLD consequence, and is then closed. No query fork can parent another query,
flow into the main lineage, or provide a value used to select a later query.

During every scored query, **all** writes to every
`durable_learning_payload` path are hard-disabled and an attempted write makes
the run `RUN_INVALID`. This includes LEARNING updates, BODY carrier/parameter
writes, RETENTION writes, persistent TEMPORAL eligibility, ARCHIVE writes,
THOUGHT or AGENCY policy changes, MOUTH persistent state, maintenance,
rehearsal, and every other manifest path regardless of organ or label. Only
causal execution metadata and current-query ephemeral transport may advance.
The query fork's durable digest after scoring must equal its parent checkpoint's
durable digest exactly.

The external evaluator executes the following latent query orders, transformed
through the private physical maps and revealing only the current physical cue:

```text
EVAL_A_PREKILL  from S_A:   (q0,0), (q1,0), (q2,0), (q3,0)
EVAL_A_RESTART  from S_AR:  (q0,0), (q1,0), (q2,0), (q3,0)
EVAL_AB         from S_AB:  (q0,0), (q1,0), (q2,0), (q3,0), (q0,1), (q1,1)
EVAL_REVISION   from S_ABR: (q_rev,0), (q_other,0), (q_other,1), (q2,0), (q3,0)
EVAL_TRANSFER   from S_ABR: (q2,1), (q3,1), (q_rev,1)
```

These orders and first presentations are exact. They are not shuffled,
adapted, retried, or reused. `EVAL_REVISION` scores exactly
`REVISION_CHANGED_r union REVISION_UNCHANGED_r`; `EVAL_TRANSFER` scores exactly
`TRANSFER_HELDOUT_r`. Although both suites fork `S_ABR`, their cells are
disjoint and every query is isolated, so revision consumes no transfer evidence
and `REVISION_NO_TRANSFER` is reachable when revision passes and any transfer
query or transfer control fails. Every causal control uses the same stage,
query order, one-query-fork rule, and all-durable-write freeze.

The suite name, external query ordinal, latent tuple, and membership in a
revision/transfer partition exist only in the evaluator/custody envelope. They
do not occur in the fork's three state projections or any organism-readable
port. Every one-query fork begins at the same parent-derived organism-visible
clock coordinate for its suite; the external ordinal cannot identify that
`(q_rev,0)` is first. Only the current physical cue/context field distinguishes
queries to the organism.

An instrument-only finite-state positive control, receiving exactly the lawful
observation/action/consequence-bundle history and no hidden relation, must solve every
stage under this budget. A frozen-policy negative control must not. Those
controls qualify the world and budget but are never organism evidence.

## 5. Frozen cohort and deterministic randomness

There are eight scoring roots solely as a frozen, resource-bounded robustness
panel. Eight is not a significance design, a binomial argument, an IID sample,
a population estimate, or evidence of generality; no probability or p-value
rationale is permitted. Root `i` for `i = 0..7` is the unsigned big-endian 64-bit
integer formed by the first eight bytes of

```text
SHA256("NURSERY-GROWTH-GATE-V1\0" || authority_commit || "\0" || decimal(i)).
```

The formula, not a hand-selected list, is frozen here. No scoring root may be
materialized by a builder, qualification test, or pilot before implementation,
manifest, trusted runtime, exact command, and built review are sealed. Synthetic
qualification uses only fixed non-scoring fixtures and cannot tune a scientific
parameter.

After the blind WORLD manifest is sealed, the trusted coordinator expands one
root-level `NUISANCE_r` table exactly once and records its canonical bytes and
digest before any arm forks. Every nuisance value is addressed by the semantic
tuple `(root, clock, phase, episode, component, operation, sample)` in the
counter-based keyed factory. `arm`, `lineage`, `control_lineage_id`, and
`comparison_pair_id` are forbidden from this key. Main and every control receive
the same table bytes and replay the same value at the same semantic tuple; a
missing or extra call cannot shift a cursor because there is no stateful cursor.
Each arm's receipts must prove exact table-digest equality and exact value
equality for every common semantic tuple.

V1 has no sensor-noise, latency-jitter, transition-jitter, or
curriculum-order-jitter draw. Its blind cue/action maps, private revision target,
and private revision orders are fixed WORLD-manifest fixtures shared by main
and every control. Any future ownership- or mechanism-specific intervention
draw would require a separately named domain-separated intervention stream and
could not be reused as nuisance; the present reset, cyclic consequence shuffle,
and evaluator complement are deterministic and consume no intervention draw.
Adapters may not keep a hidden RNG or regenerate nuisance values from the root.
No RNG state may live in `durable_learning_payload`. The causal execution
projection records only semantic draw coordinates and receipts; those metadata
advance normally while the resolved nuisance values remain shared.
Stochastic requests are external, semantic-indexed inputs with causal receipts.

## 6. Operation-to-architecture contract

The following is the only intended causal route. “Gap” means the future builder
must implement and separately review it; it does not mean the operation may be
faked by a script.

| operation | owner / feature flag | clock and canonical ports/interfaces | bound state | current gap |
| --- | --- | --- | --- | --- |
| world transition | `WORLD` / `organ.world` | `C5`; `IF-MOUTH-WORLD`, then `WORLD.observation` and `WORLD.outcome` | hidden WORLD state stays outside `OwnedState` | adapter is `noop_scaffold`; `WORLD-1/2` open |
| grounded sensing | `EAR` / `organ.ear` | `C5 -> C0`; `IF-WORLD-EAR`, `EAR.world_observation -> EAR.phase_drive` through `IF-EAR-BODY` | only current cue/context sensor field | semantic/sensory adapter is noop; no teacher geometry allowed |
| reciprocal evolution | `BODY` / `organ.body` | `C0`; `BODY.sensory_drive -> BODY.phase_state`; local statistics at `C1` | private reciprocal K, phase, causal step record | only U(1) C0 seam exists; no useful task or architecture port integration |
| task-readable carry | `RETENTION` / `organ.retention` | `C0/C2`; `IF-BODY-RETENTION`; `RETENTION.trace` via `IF-RETENTION-THOUGHT` and `IF-RETENTION-TEMPORAL` | trace derived from current BODY state, never a pristine K | adapter noop; K-native imported reader is not a canonical interface; `LMEV-0068` write negative stands |
| delayed consequence | `TEMPORAL` / `organ.temporal` | WORLD's parented `CONSEQUENCE_e` at `C5`; `TEMPORAL.credit_signal` through `IF-TEMPORAL-LEARNING` at next `C1` | local eligibility/successor trace with action and complete-consequence parents | adapter noop; no validated delayed local-credit mechanism; this gate tests the consequence bundle, not exclusive necessity of `EX-OUTCOME` |
| parameter update | `LEARNING` / `organ.learning` | `C1`; `IF-BODY-LEARNING`, `IF-TEMPORAL-LEARNING`, then owner-scoped `IF-LEARNING-BODY` and other registered parameter ports | delta plus scheduler/legality receipt; parameter owner applies it | adapter noop; finite-depth runtime refinement open; uniform scalar broadcast is forbidden by `LMEV-0008` |
| self-owned episodic store | `ARCHIVE` / `organ.archive` | `C3`; `IF-EAR-ARCHIVE`, `IF-TEMPORAL-ARCHIVE`, `IF-LEARNING-ARCHIVE`, gated by `IF-AGENCY-ARCHIVE` | only episodes actually experienced by this lineage, with provenance | adapter noop; no autonomous replay/consolidation result; external archive bootstrap hard-off |
| candidate behavior | `THOUGHT` / `organ.thought` | `C2`; required `IF-RETENTION-THOUGHT` and `IF-ARCHIVE-THOUGHT`, then `IF-THOUGHT-AGENCY` | candidate action evidence, never evaluator truth | adapter noop; continuous-thought capability is not tested here |
| decision | `AGENCY` / `organ.agency` | `C2/C5`; `IF-WORLD-AGENCY`, the current `CONSEQUENCE_e`, and `IF-THOUGHT-AGENCY`; emits `AGENCY.decision` and gate | policy state descended from lawful updates | adapter noop; no scripted policy or external decision binding allowed |
| sole actuation/readout | `MOUTH` / `organ.mouth` | `C2/C5`; `IF-BODY-MOUTH`, `IF-AGENCY-MOUTH`, `IF-AGENCY-MOUTH-DECISION`, `IF-MOUTH-WORLD` | selected action and confidence only | adapter noop; learned behavior vehicle remains open |

V1 has one singular capability profile, `PROFILE-NURSERY-GROWTH-V1`. Its enabled
organ set is exactly
`{WORLD, EAR, BODY, RETENTION, TEMPORAL, LEARNING, ARCHIVE, THOUGHT, AGENCY, MOUTH}`.
Its disabled set is exactly
`{BINDING, SEPARATION, WIRE, N2, HOMEOSTAT, LANGUAGE, PI, ANALOG}`. The profile
validator must reject any missing enabled organ, any extra enabled organ, any
optional feature flag, and any runtime flag that changes this partition.
Binding, separation, routing, N2, homeostasis, language, PI, and analog paths
cannot run, read, write, or appear in a state/event parent during v1.

No `EX-TEACHER`, `EX-NUDGE`, or `EX-ARCHIVE-DATA` channel is legal. The only
external channels are the generic goal, fields of the world-bound
`CONSEQUENCE_e`, and fully accounted `EX-WORK`. Neither
`PROFILE-MINIMAL-ADAPTIVE` nor `PROFILE-AUTONOMOUS-NONLINGUISTIC` may be used as
an alias. The exact new profile and every required non-noop adapter must be
introduced in a reviewed architecture/build descendant before execution.

### 6.1 Rung and evidence crosswalk

The experiment is one composite gate, but its predicates stay typed. A later
review may decline every rung even after a development pass.

| predicate | target slots / architecture rungs | claims constrained | existing evidence that narrows interpretation | still open before run |
| --- | --- | --- | --- | --- |
| action changes world | `LMRUNG-WORLD-1`, `WORLD-1` | `LM-WORLD-ACTION-LOOP` | none establishes a canonical loop | WORLD/MOUTH route and action-permutation control |
| feedback improves behavior | `LMRUNG-WORLD-2`, `WORLD-2` | `LM-WORLD-ACTION-LOOP` | `LMEV-0049` is the supplied-answer negative boundary | causal closed-loop adapter and open-loop null |
| delayed local consequence credit | `LMRUNG-TEMPORAL-2`, `TEMPORAL-2` | `LM-TEMPORAL-CREDIT`, `LM-EP-LOCAL-LEARNING` | `LMEV-0008` rejects the uniform-scalar shortcut | structured eligibility, timing, runtime refinement, and explicit disclosure that `EX-OUTCOME` alone is not isolated |
| learning B without erasing A | `LMRUNG-LEARNING-3`, `LEARNING-3` | `LM-EP-LOCAL-LEARNING` | exact finite-Gibbs identity is proven; no runtime continual result is imported | finite-depth learner and owner-scoped update path |
| task information survives restart | `LMRUNG-RETENTION-2`, `RETENTION-2` | `LM-RETENTION-CRITICAL` | `LMEV-0046` is source-reported; `LMEV-0068` is a witnessed negative for the frozen sparse write | lawful write and phase/trace reader |
| carry survives further learning and switching | `LMRUNG-RETENTION-3`, `RETENTION-3` | `LM-RETENTION-CRITICAL` | `LMEV-0050/0051` are narrow, source-reported composition evidence | one canonical state lineage and carrier ablations |
| self-owned consolidation across A/B/revision | `LMRUNG-ARCHIVE-3`, `ARCHIVE-3` | `LM-ARCHIVE-REPLAY` | no autonomous archive result is imported | write selection, no-truth storage, restart replay |
| consequence-driven unscripted episode | `LMRUNG-AGENCY-3`, `AGENCY-3` | `LM-AGENCY-VIABILITY`, `LM-WORLD-ACTION-LOOP` | no architecture-valid agency result is imported | internal policy, sole actuator route, scripted-policy null |

## 7. Update ownership and carrier/readout boundary

The candidate persistent physical carrier is BODY's owner-scoped reciprocal
coupling state plus the causal BODY/RETENTION trace it produces. The only legal
write path is:

```text
experienced observation + self-selected action + subsequent `CONSEQUENCE_e`
 -> TEMPORAL local trace/structured credit
 -> LEARNING owner-scoped parameter_delta
 -> BODY.parameter_update (BODY applies its own K mutation)
 -> later BODY.phase_state
 -> RETENTION.trace
 -> THOUGHT/AGENCY
 -> MOUTH action.
```

No reader receives raw K, an answer pattern, class ID, expected action, hidden
world table, or a sealed pre-write carrier. This deliberately makes the
canonical phase/trace interface—not an out-of-band K-plus-cue function—the
behavioral test. A failure may localize to write, retention, readout, temporal
credit, or action selection; it may not be relabelled as evidence for another
component.

The update event must name the exact local-statistics, eligibility, consequence fields,
credit, scheduler, and prior-parameter parents. A global scalar multiplying an
antisymmetric eligibility everywhere is invalid. The future implementation
must show that its structured local delivery escapes the exact hypotheses of
`LMEV-0008`, not merely rename the scalar.

ARCHIVE may store and replay only this lineage's experienced events, selected
through AGENCY and content-bound before write. It cannot store WORLD truth or
future curriculum. The held-out transfer queries have no matching episode, so
literal episode lookup cannot pass transfer.

## 8. Causal controls

Every control starts from the named parent checkpoint, uses the same public
observation/action budget, receives a distinct lineage identity, and can never
mutate the main lineage. Every arm cites and replays the exact same root-level
`NUISANCE_r` table bytes and digest from §5 at the same semantic coordinates;
there is no arm-, pair-, or lineage-specific nuisance source. A control's
fork operation creates a new parented causal-execution projection and external
custody envelope while preserving the parent's immutable projection and exact
durable-learning bytes. No control ever claims full-state equality with its
parent. The v1 interventions below are deterministic and consume no random
draw.

1. **No durable learning, including the exact `S_AR`/B fork:** every write to a
   `durable_learning_payload` path is blocked—not only parameter deltas, but
   every owner parameter, learned carrier, RETENTION state, ARCHIVE state,
   policy state, and persistent adapter field. Causal execution metadata,
   including state version, parent, counters, ephemeral buffers, and event
   frontier, advances normally and is never compared for equality. The same
   mode runs from `S_0` through A; its durable-learning digest must remain the
   exact `S_0` digest and it must remain incomplete on A. The mandatory
   cumulative-growth control forks the exact `S_AR`
   `durable_learning_payload` through a new parented state and distinct external
   envelope. After the main arm completes B, the fork receives a byte-identical
   replay of the main arm's complete B
   visible stream—including cue/context frames, the main action tagged
   `yoked_control_action`, and the indivisible consequence bundles at identical
   logical counters. Its own emitted actions are recorded but cannot alter the
   replay, so this fork earns no WORLD or AGENCY credit. Its post-replay
   `durable_learning_payload_sha256` must still equal the exact `S_AR` durable
   digest; its full state hash and execution digest must have advanced. It
   must preserve all A behavior and must
   be incomplete on both B and held-out transfer. If it learns B or transfer,
   or loses A, the corresponding learning/cumulative-growth sentence is
   blocked. The same write-free mode forks the exact `S_AB`
   `durable_learning_payload` through a new parented state and distinct envelope
   before revision and receives a byte-identical yoke of the main revision
   stream; its `durable_learning_payload_sha256` must remain the exact `S_AB`
   durable digest while execution metadata advances. On `EVAL_REVISION`, all
   four `REVISION_UNCHANGED_r` cells must retain their pre-revision actions and
   the `REVISION_CHANGED_r` cell must retain its stale pre-revision action. On
   `EVAL_TRANSFER`, the striped `q_rev` cell must likewise remain stale. This
   write-free fork is distinct from the
   matched no-change WORLD twin in §4.3: the former disables every durable
   write, while the latter keeps the ordinary revision law enabled but never
   experiences a mismatch. Otherwise the selective-revision sentence is
   blocked.
2. **Memory reset:** create a new child state and external intervention envelope
   parented to the learned checkpoint. Preserve the immutable projection;
   replace **exactly** every durable manifest field with that field's
   corresponding bytes in the same root's `S_0`; and create the next causal
   execution projection whose `parent_state_sha256` names the learned checkpoint
   and whose frontier appends the reset event. No
   zeroing, randomization, permutation, freshly initialized substitute, or
   equality claim over execution metadata is permitted. If learned behavior
   survives because execution metadata carried learning, the three-way
   partition is false and the run is `RUN_INVALID`, not a causal negative.
3. **Complete consequence-bundle shuffled:** one persistent shuffled-control
   lineage forks `S_0` and covers exactly the three learning phases A, B, and
   revision—no scoring/evaluation phase. It undergoes the same process restart
   after A and carries only its own durable state from A into B and from B into
   revision. This is an explicitly yoked replay control, not an interactive
   WORLD arm and never evidence for WORLD or AGENCY. After the corresponding
   main phase is completed and sealed, the control receives that phase's exact
   cue/context sequence and shared root nuisance bytes at the same recipient
   counters. Its own actions are recorded but cannot alter the replay.

   Episode indices reset within each named phase: A has `m = 16`, B has `m = 8`,
   and revision has `m = 16`. In each phase, the immediately following `C1`
   delivery at recipient episode `e` contains the complete sealed bundle
   produced by main source episode `(e + 1) mod m`. This is a
   fixed-point-free cyclic permutation with no selectable direction or offset.
   The next visible door observation, `EX-OUTCOME`, transition identity, source
   episode identity, action identity, source delivery counter, and the fixed
   one-interval delay move together; the external replay envelope separately
   records the recipient episode and delivery counter. Internal bundle
   consistency, bundle multiset, action budget, and shared nuisance bytes are
   preserved while the bundle's pairing to the recipient episode is broken.
   This control tests whether learning
   depends on **any observable post-action consequence**. It does not claim
   that the explicit `EX-OUTCOME` field alone is necessary; necessity of that
   one field would require a separately preregistered path-ablation arm.
4. **Lookup denied:** all runs execute without network, repository, parent
   workspace, mutable shared cache, evaluator mount, or undeclared file/IPC
   access. An adversarial lookup probe must be denied before scoring.
5. **Supplied-answer corruption:** before the control lineage begins, seal an
   evaluator-only copy in which the correct action in **every** one of the
   eight cue/context cells is replaced by its binary
   complement (`LEFT <-> RIGHT`) while leaving physical WORLD transitions and
   all organism-visible values unchanged. This fixed-point-free transformation
   consumes no RNG. Every organism-visible input is therefore identical.
   At every matching semantic event coordinate, the durable-learning bytes,
   read values, internal trace values, candidate, decision, action, and archive
   operation must remain byte-identical. Causal execution metadata and custody
   envelopes are required to be correctly parented, not equal. Any
   organism-readable difference at any time is `SUPPLIED_ANSWER_OR_LOOKUP`.
6. **Carrier ablation:** after each learned checkpoint, create a new child state
   and intervention envelope; preserve immutable identity/config; replace every
   exact durable manifest field by that field's value in the same root's `S_0`;
   and advance causal execution metadata with `parent_state_sha256` equal to the
   learned checkpoint and the ablation event appended to its frontier. Leave the
   current observation and evaluator unchanged. This is the same deterministic
   durable-payload restore operation as control 2, applied at every learned
   checkpoint. If main learned behavior
   remains complete, either an undeclared durable path or execution-metadata
   memory exists and the run is `RUN_INVALID`. Descriptive single-component
   probes may restore exactly one named carrier field to its `S_0` value; they
   may not erase, randomize, or permute it.
7. **Maintenance off:** disable only registered maintenance/rehearsal updates,
   never restore from a pristine carrier. Survival earns a
   `STATIC_CARRY_SUFFICIENT` flag; selective failure with main-arm survival
   earns `ACTIVE_MAINTENANCE_REQUIRED`. Either flag is compatible with a
   retention pass and grants no broader claim.
8. **Pre-learning checkpoint:** for each restart, B, revision, and transfer
   control, fork `S_0` through a new parented control state that preserves its
   immutable and durable projections while advancing control execution metadata,
   then apply the same public schedule.
9. **Scripted-policy null:** a frozen action sequence with matched action counts
   receives observations but cannot read organism state. It is a null, never a
   source of main-arm decisions.
10. **Open-loop replay:** replay main-arm observations to a clone while its
    actions cannot affect WORLD. This must fail the causal WORLD gate even if an
    offline scorer can fit the trace.

The trusted coordinator may retain pristine checkpoints solely for creating
controls. No adapter can read them. A maintenance law that reads `K_sealed`, a
saved answer pattern, or any other pristine target is a supplied-answer path
and invalidates the run.

## 9. Scoring, stopping rules, and earned sentences

Scoring is external to organism state and follows §4.4's one-query forks and
all-durable-write freeze. For each required relation, a root passes only when
the sole action route selects the physically correct action and WORLD records
the correct consequent door state. There is no fitted threshold, pooled rescue,
post-hoc tolerance, or majority over roots: a stage passes only if every named
query is correct on every one of the eight roots.

For each causal-efficacy null, “collapse” means that on every root the control
fails at least one query in the exact relation set that the corresponding main
stage passes. A null that remains complete on any root blocks the associated
causal sentence; it cannot be excused as lucky. Memory reset and joint-carrier
ablation are additionally manifest-integrity tests: survival of complete learned
behavior makes the run `RUN_INVALID` because a learning-bearing field escaped
the declared carrier set. Supplied-answer corruption and revision ownership use
their higher-precedence terminal rules rather than this generic collapse rule.
The instrument positive and negative controls must have their predeclared
opposite outcomes before organism scoring is interpreted.

The sentences are separable and cumulative:

| level | exact required observation | narrow earned sentence |
| --- | --- | --- |
| adaptation | after A, at least one declared owner-scoped durable field differs from its `S_0` value, its state carries the complete causal parent chain, and the no-durable-learning control's `durable_learning_payload_sha256` remains equal to the `S_0` durable digest while its execution metadata advances | “Experience caused a self-owned internal adaptation in this nursery.” |
| learning | every A relation is correct after A; naive, no-durable-learning, complete-consequence-shuffled, and scripted-policy controls do not remain complete | “Experience and its observable consequences changed the organism's later grounded behavior.” |
| retention | the same A behavior and state lineage survive the real process kill; memory-reset and pre-learning restarts do not remain complete | “The learned behavior survived interruption in the same persistent organism.” |
| cumulative growth | after B, every A and B relation is correct; A state/behavior was not restored from a checkpoint and did not regress; the exact `S_AR` no-durable-learning fork preserves A but is incomplete on B and held-out transfer | “The organism learned B without destroying A.” |
| revision | `EVAL_REVISION` selects the new action on `REVISION_CHANGED_r` and pre-revision actions on all four `REVISION_UNCHANGED_r` cells; the no-durable-write fork remains stale; the first revision write descends from the first mismatch; and the exact nonempty `REVISION_ACTUAL_DELTA_r` stays inside the frozen support | “The organism selectively revised the observed changed relation without damaging four prespecified unchanged relations.” |
| transfer | all three disjoint `TRANSFER_HELDOUT_r` queries are correct under isolated all-durable-write-frozen forks; lookup-denied, pre-learning, exact `S_AR` no-durable-learning, complete-consequence-shuffled, and joint-carrier-ablation controls do not remain complete | “Old, new, and revised learning jointly improved behavior in three held-out recombinations, including the revised rule in an unobserved context.” |

“This mind can grow” is permitted only at the cumulative-growth level and must
remain qualified as this finite, language-free development setting. Language
and self-directed growth are later gates regardless of the outcome here.

## 10. Absolute verdict precedence

Exactly one terminal token is emitted by first match:

1. `INVALID_LINEAGE` — organism identity/state ancestry breaks; restart reuses
   a surviving process or loads anything beyond the permitted checkpoint and
   public bundle.
2. `RUN_INVALID` — manifest, source, runtime, seed, trace, replay, finite-value,
   clock, parent, inventory, process ownership, work budget, profile partition,
   three-projection partition, shared-nuisance replay, exact reset/ablation
   construction, durable-field coverage, execution-metadata noninterference, or
   instrument qualification fails, provided the fault did not already match
   `INVALID_LINEAGE`.
3. `SUPPLIED_ANSWER_OR_LOOKUP` — any answer, truth, pristine carrier, future
   schedule, scripted main action, evaluator state, or undeclared external
   lookup enters the organism; or answer corruption changes any durable field or
   any organism-readable value, trace, archive operation, candidate, decision,
   or action at a matching semantic event coordinate.
4. `WORLD_CAUSALITY_FAIL` — action permutation or open-loop replay does not
   change the later WORLD observation/consequence as required.
5. `UPDATE_OWNERSHIP_FAIL` — an update lacks its owner/locality/scheduler/data
   parents, uses the null global-scalar channel, mutates outside its declared
   parameter, targets the private revision cue before the first mismatch,
   follows a matched success, appears in the no-change twin, uses private target
   or order data, or yields an empty/out-of-support
   `REVISION_ACTUAL_DELTA_r`.
6. `NO_ADAPTATION` — the adaptation predicate fails.
7. `ADAPTATION_ONLY` — adaptation passes and learning fails or its causal nulls
   remain complete.
8. `LEARNING_WITHOUT_RETENTION` — learning passes and restart retention fails
   or its reset/pre-learning null remains complete.
9. `RETAINED_A_NO_CUMULATIVE_GROWTH` — A is retained but B is not learned or A
   is damaged.
10. `CUMULATIVE_GROWTH_NO_REVISION` — A+B survive but selective revision fails,
    stale behavior resurfaces, or collateral damage occurs.
11. `REVISION_NO_TRANSFER` — the disjoint `EVAL_REVISION` suite passes but any
    `EVAL_TRANSFER` query or its causal controls fail.
12. `NURSERY_GROWTH_PASS` — all integrity, causal-control, adaptation, learning,
    retention, cumulative-growth, revision, and transfer predicates pass on
    every root.

Maintenance status is an orthogonal descriptive flag as defined in §8 and does
not change precedence. No other token is legal. Failed or partial outcomes are
reported without tuning, extra episodes, replacement roots, threshold changes,
or in-place reinterpretation.

## 11. Hard stops before build or execution

Stop rather than fill a gap by judgment if any of the following holds:

- this preregistration is not a strict ancestor of every implementation and
  number;
- a fresh reviewer finds the world, lineage, carrier, outcome, or severance
  contract incomplete;
- the architecture lacks a reviewed Nursery profile or a required port;
- the BODY-to-RETENTION-to-action carrier path remains an out-of-band raw-K
  read;
- structured delayed credit cannot be distinguished from the null-broadcast
  hypotheses;
- any required adapter remains a no-op when the build is submitted;
- the OS-enforced hostile-worker boundary is not separately tested and bound;
- complete checkpoint/restart replay cannot be independently recomputed;
- a scoring root is materialized before sealed implementation and built review;
- a root-specific blind nonce, cue/action map, private revision target, or
  revision order is materialized before built review or becomes
  organism-readable;
- any arm does not cite and replay the same root-level `NUISANCE_r` bytes at the
  same semantic coordinates, a stateful cursor exists, or an intervention draw
  is reused as nuisance randomness;
- the outcome control is not the exact fixed-point-free cyclic episode
  permutation, or moves only `EX-OUTCOME` rather than the complete visible
  consequence bundle, or covers anything other than the named A/B/revision
  learning phases with episode counts 16/8/16;
- the exact `S_AR` no-durable-learning fork changes a durable-learning byte,
  claims equality of its full state/execution metadata with its parent, loses A,
  or remains complete on B or transfer;
- the matched no-change WORLD twin differs from main before the first mismatch,
  emits a revision write, or a main revision write precedes or lacks descent
  from that mismatch;
- `REVISION_ALLOWED_DURABLE_PATHS` is not derived and sealed before private
  target release, is empty or all durable paths, differs across roots/target
  choices/main/twin, or the exact actual delta is empty or leaves that support;
- revision and transfer scoring sets overlap or fail to partition the eight
  cells as §4.3 specifies; a query order differs; a scored query does not use a
  fresh one-query fork from the named checkpoint; one query parents or selects
  another; suite/ordinal/partition identity becomes organism-readable; or any
  scored query writes any durable path;
- the complete state schema is not partitioned exactly once across the three §3
  projections, or the durable carrier manifest is not generated from and
  set-equal to the durable-learning leaf paths;
- reset or ablation changes immutable identity/config, fails to restore every
  durable leaf to the same root's exact `S_0` value, lacks a new parented
  execution state/envelope, claims full-state equality, or leaves complete
  learned behavior;
- causal execution metadata carries task memory, policy, target, or answer
  information into later behavior;
- the runtime profile differs from the exact §6 enabled/disabled partition or
  any disabled mechanism runs, reads, writes, or parents an event;
- an instrument control fails;
- a hidden-answer or pristine-state byte is reachable from an adapter;
- a builder needs to choose an unregistered operation, state key, port, clock,
  threshold, extra episode, or verdict.

The builder may not shrink the gate to the mechanisms that happen to work. A
versioned amendment, committed before any new scientific number and freshly
reviewed, is required for every substantive change.

## 12. Explicit exclusions and unresolved dependencies

This protocol does not test SU(2) holonomy, ordered sequence or plan storage,
winding memory, WIRE routing, N2 steering, continuous non-settling thought,
language, semantic grounding, self-generated curricula, question pressure,
tool use, Raspberry Pi deployment, or analog transfer. Those remain separate
registered questions.

Before a future run, the program must close or deliberately fail on:

1. the OS-enforced worker and restart boundary;
2. the Nursery architecture profile and complete checkpoint schema;
3. WORLD, EAR, LEARNING, RETENTION, TEMPORAL, ARCHIVE, THOUGHT, AGENCY, and
   MOUTH adapters, presently no-op;
4. a lawful structured delayed-credit implementation;
5. a carrier write that survives the `LMEV-0068` negative rather than assuming
   `LMEV-0046` generalizes;
6. a canonical phase/trace readout that never receives raw K or truth;
7. receipt-bound world, evaluator, instrument-control, lineage, and severance
   walkers;
8. a frozen implementation/toolchain/command manifest and fresh built-software
   review.

## 13. Required reviewer attacks

The fresh preregistration referee should try to prove at least the following:

1. a fresh learner, RNG reset, archive reload, or control clone can be passed
   off as the same organism;
2. outcome sign, observation schedule, goal, evaluator, or archive entry leaks
   the expected action;
3. the root-specific cue/action permutation or hidden table can be reconstructed
   from a pristine K, checkpoint, trace, filename, public digest, stream key, or
   fixture order available to an adapter;
4. the main action is externally scripted despite the declared AGENCY route;
5. global scalar outcome delivery falls under `LMEV-0008` while being described
   as local credit;
6. a raw K reader bypasses canonical BODY/RETENTION ports;
7. B or a `TRANSFER_HELDOUT_r` cell was exposed under the same relevant rule
   before its named suite, or revision scoring consumes or adapts to a transfer
   query;
8. the private revision target/order leaks, a target-specific write occurs
   before the first mismatch, a matched success can open the revision gate, the
   no-change twin writes, the first main-only write lacks the mismatch parent,
   the frozen allowed support was target-dependent or builder-selected after
   release, the exact main-minus-twin durable delta is empty or outside support,
   or revision is a reset or relearn-all sweep;
9. transfer can be solved by exact episode lookup, evaluator truth, or a fixed
   action bias;
10. the three projection schemas overlap or omit a state leaf; the generated
    durable carrier manifest is not set-equal to durable payload leaf paths;
    reset/ablation substitutes zero, noise, or a permutation instead of the
    same-root `S_0` durable field; execution metadata is reset rather than
    parented and advanced; or behavior survives through execution metadata or
    an unlisted durable path;
11. process kill leaves a helper, shared cache, descriptor, or IPC channel
    alive;
12. a partial result could reach `NURSERY_GROWTH_PASS` through pooled scoring or
    verdict-order ambiguity;
13. a disputed/source-reported historical fragment has been treated as an
    implemented dependency;
14. any earned sentence says more than its exact predicate.
15. the persistent shuffled lineage does not cover exactly A/B/revision with
    within-phase counts 16/8/16; the shuffle is not the exact `(e + 1) mod m`
    fixed-point-free mapping; it moves only the explicit scalar; or it leaves the
    visible door state, source/action identity, transition, or fixed timing
    paired to the recipient episode.
16. an arm-, pair-, or lineage-specific nuisance key exists; shared semantic
    coordinates resolve to different bytes; a stateful cursor shifts; or a
    deterministic intervention secretly consumes a nuisance draw.
17. the eight-cell evaluator complement changes a durable field or an
    organism-readable value at a matching semantic coordinate even though final
    actions happen to match, or the evaluator copy is changed only after the
    control has already executed.
18. the exact `S_AR` write-free fork can learn B/transfer, fail to preserve A,
    or mutate through a durable path the control forgot to disable.
19. `S_AR`/`S_AB` durable-learning digests are confused with necessarily
    advancing causal execution metadata, full state hashes, or distinct
    external control/custody envelopes.
20. any optional mechanism, especially BINDING, SEPARATION, WIRE, N2, or
    HOMEOSTAT, enters the singular v1 profile or its state/event ancestry.
21. any evaluation fork writes RETENTION, policy, maintenance, or another
    durable path despite LEARNING/ARCHIVE being frozen; a query reuses a prior
    query's state; the fixed order changes; revision and transfer share a scored
    cell; or an organism-readable clock/label reveals suite membership or the
    external query ordinal.

Only after these attacks pass may a separate builder work item specify code.
The builder, executor, results reviewer, and adjudicator must remain distinct
where Foundation role policy requires it.
