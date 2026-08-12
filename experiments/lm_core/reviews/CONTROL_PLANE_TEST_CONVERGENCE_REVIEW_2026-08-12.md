# LMWORK-0028 control-plane test convergence review — 2026-08-12

## Verdict

**PASS** for the exact submitted candidate identified below. The change repairs
only synthetic test authority, supplies one current dependency closure to an
isolated historical-clone fixture, refreshes the sanctioned creditless formal
map, and records the corresponding work lifecycle. I found no production
semantic weakening, foreign-history graft, hidden credit, unexpected formal-map
mutation, scope drift, generated-view drift, or dirty candidate state.

This verdict grants no claim, evidence, formal acceptance, scientific result,
integration, experiment-rung status, capability, or gate credit.

## Exact review object

- Work item: `LMWORK-0028`
- Question: `CONTROL:LIVING_MIND:TEST_AND_FORMAL_MAP_CONVERGENCE:V1`
- Review kind: software / built-rig referee
- Referee actor: `fresh-lm-core-software-referee`
- Session: `20260812T005215Z-fresh-lm-core-software-referee-025fa866`
- Branch: `codex/control-plane-test-convergence-2026-08-12`
- Base commit: `55b5b6814790f3d8d2413fdf2ba8a6cd29c0a5ca`
- Submitted HEAD: `23ff808fc4238f270fb1db3d02b9116a4e5addd0`
- Submitted tree: `c0df7c50f0cb977378829e22ada14813195cf0a9`
- Submission event: `20260812T004947Z-LM-CORE-RIG-decision-a57d83459c14`
- Submission event content SHA-256:
  `a57d83459c14246ec4ca933eef0f46cd34a7429462b3b2bc1eb16e68fa31c244`
- Submission event introduction commit:
  `f4d45bb305a198a2157af869f119af1b4917c8f6`
- Submission authority commit:
  `4e1a02cab633baa94d4471044b2a9c34dd9573ad`

The base is an ancestor of HEAD. The range is a linear six-commit, single-parent
lineage with no merge or foreign side history:

1. `d10d6e151cb4e1d788f8ae9f485ddfc07e2b087f` — register the creditless work;
2. `9a5da51087d37885dbcd874e0e77dd927e42c20b` — repair fixtures and refresh the formal map;
3. `6c8b60c51d4c99233bbc6501a5fdb09e1280d07f` — refresh generated views;
4. `4e1a02cab633baa94d4471044b2a9c34dd9573ad` — record the built-candidate handoff;
5. `f4d45bb305a198a2157af869f119af1b4917c8f6` — submit `LMWORK-0028`;
6. `23ff808fc4238f270fb1db3d02b9116a4e5addd0` — refresh the submitted views.

The candidate worktree and index were clean before review and remained clean
after every read-only check. No science, runner, formal checker, rendering write,
event write, staging, commit, or handoff was performed by this review. This
report is the sole review mutation.

## Reviewed paths

The complete base-to-HEAD path set was reviewed:

- `experiments/lm_core/reconciliation/FORMAL_DECLARATION_MAP_2026-08-07.md`
- `experiments/lm_core/reconciliation/formal_map/formal_declaration_map.json`
- `experiments/lm_core/reconciliation/formal_map/formal_declaration_map.tsv`
- `generated/living_mind_inventory.json`
- `generated/program_graph.json`
- `generated/program_status.md`
- `program/events/20260812T002219Z-LM-CORE-RIG-decision-931bce1569ce.json`
- `program/events/20260812T002228Z-LM-CORE-RIG-handoff-5864a8b0237b.json`
- `program/events/20260812T004753Z-LM-CORE-RIG-handoff-097fc5b310cb.json`
- `program/events/20260812T004947Z-LM-CORE-RIG-decision-a57d83459c14.json`
- `program/events/20260812T004957Z-LM-CORE-RIG-handoff-089e08029781.json`
- `program/events/20260812T005106Z-LM-CORE-RIG-handoff-4214b7d49691.json`
- `program/living_mind/work_registry.json`
- `tests/test_foundationctl.py`
- `tests/test_foundationctl_integration.py`

The net path set is contained by the registered `LMWORK-0028` write scope. No
claim, evidence, architecture, packet, schema, production executable, formal
checker, formal-candidate registry, formal-map generator, or scientific source
changed in the candidate range. `git diff --check` was clean.

## Adversarial attacks and evidence

### 1. Production-semantic weakening

The two unit-test changes mutate only fresh test-local objects:

- the claim/resource-limit fixture explicitly places its copied `LMWORK-0012`
  row in `ready` before exercising a claim;
- the batch-registration fixture explicitly places its deep-copied template in
  `ready` before deriving synthetic new records.

No `foundationctl` byte changed. Production still rejects a claim unless the
authoritative work row is exactly `ready`, and batch registration still rejects
new work presented as `complete` or `retired`. The fixture changes therefore do
not revive terminal canonical work or relax either production guard.

The historical-clone integration fixture adds exactly the eager dependency
closure required by current validation:

- `program/living_mind/formal_candidates.json`
- `program/living_mind/formal_candidates.schema.json`
- `experiments/lm_core/formalization/formal_candidate_checker.py`

Those exact current bytes are copied into and committed within the disposable
clone before validation. The historical packet/event graph stays pinned. No
current evidence, claim, architecture, result, or lifecycle history is copied
into the fixture, and the fixture constructs its empty evidence ledger against
its own committed architecture object. The focused historical-clone regression
passed.

### 2. Foreign history and scope contamination

The base-to-HEAD ancestry contains only the six task commits listed above and no
merge. Per-commit path inspection matches registration, the bounded fixture/map
change, view refreshes, handoff/submission events, and the single `ready` to
`submitted` registry transition. There are no unrelated source or authority
objects in the range.

The clone's use of a shared object store does not make unrelated objects
reachable history: it checks out the fixed historical commit
`d3b85b901f3b078758bb408a0bf816104477eb32`, copies the explicit current
dependencies, stages them, and creates a new fixture commit before running the
current control plane.

### 3. Formal-map surprise and hidden credit

The sanctioned generator source is unchanged. Its byte-for-byte `--check`
reported:

> `FORMAL DECLARATION MAP CURRENT: 280 declarations; 232 proven + 1 assumed claim-orphaned; 0 inferred rung mappings`

Independent semantic comparison against the base map found:

- exactly 17 added declarations and no removals;
- every added declaration is `proven`, `claim_orphaned_proven`, and
  `unclassified_for_living_mind`;
- every added row has empty claim, Living Mind claim, organ, rung, frontier, and
  unresolved-claim arrays;
- every credit flag on all 280 rows is `false`;
- all prior 263 declaration rows are semantically unchanged;
- the only changed source binding is the already-current generated proof
  projection: 263 entries / 47,362 canonical bytes /
  `ded921fb49da3fc20e0386f69997838e026f0f5028896052982f4a9b9f3755e2`
  becomes 280 entries / 50,575 canonical bytes /
  `93cdf20126edc6b617a430e5a3b7a4e0de0772c0e4791577d62981c76c0ab494`.

The resulting census is exact: 280 registered, 279 proven, 1 assumed, 232
claim-orphaned proven, 1 claim-orphaned assumed, 235 without a Living Mind claim
link, and zero rung mappings. The base generated inventory already contained
all 280 proof declarations; this change brings the lagging 263-row map up to
that bound projection.

No claim, evidence, architecture, or proof-declaration projection changed
between base and HEAD. In the generated inventory, the only semantic sections
that changed are the six new events, their six file entries plus metadata for
the six intentionally modified source files, and the `LMWORK-0028` work-frontier
projection. That projection remains explicitly
`projection_only_no_dispatch_no_credit` and has no launch candidates.

### 4. Registry and lifecycle integrity

`LMWORK-0028` is absent at the base, is registered as `ready` in `d10d6e1`,
remains `ready` through the built-candidate commit `4e1a02c`, and becomes
`submitted` in `f4d45b`; it remains submitted at reviewed HEAD.

The registration event's work-record digest recomputes exactly to
`e28a2d328b1fa02172fc673e71fc92aee14c1e4be13744ac1553710a95760c03`.
All six new event content digests recompute exactly. The named submission event
is the latest causal submission for this work item, records `credit: false`, and
binds the expected authority commit, claim, context receipt, and transition from
`ready` to `submitted`. Current strict validation accepts the complete lifecycle.

### 5. Determinism, focused execution, and dirty-state attack

Checks were run with bytecode and user-site loading disabled and deterministic
locale/hash/timezone settings where applicable.

- Five focused regressions: **5/5 PASS**
  - claim/resource-limit synthetic-ready fixture;
  - bounded batch-registration synthetic-ready fixture;
  - formal-declaration-map currentness;
  - generated-view determinism and committed-byte equality;
  - historical-clone rendered-handoff/current-view integration.
- `./foundationctl check --strict`: **PASS** — 30 claims, 19 packets, 669
  events, 18 organs, 280 Lean nodes.
- `./foundationctl render --check`: **PASS** — `PROGRAM VIEWS CURRENT`.
- formal-map generator `--check`: **PASS**, with the exact census quoted above.
- Initial and post-check `git status`, index diff, and worktree diff: empty.

The submitted handoff separately records the full control-plane and Living Mind
suite receipts. This independent review used the focused tests needed to attack
the changed seams and did not substitute a new lifecycle receipt for the
submitted one.

## Residual

The real MCP broker integration remains environment-gated. The integration test
requires `FOUNDATION_MCP_PYTHON` and calls `skipTest` when that separately
installed, hash-locked runtime is absent. The submitted full-suite receipt
therefore carries one environment skip, and this referee did not independently
exercise the MCP transport. This is a disclosed nonfatal residual here: MCP
source and production broker semantics are unchanged by LMWORK-0028, and the
touched historical-clone path is covered by the passing focused integration
test.

## Final decision

**PASS.** The exact submitted commit
`23ff808fc4238f270fb1db3d02b9116a4e5addd0`, tree
`c0df7c50f0cb977378829e22ada14813195cf0a9`, is fit for trusted creditless
adjudication of `LMWORK-0028`. The verdict applies only to this exact object and
the submission event bound above.
