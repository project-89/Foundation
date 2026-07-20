# OPS program-integration custody v1.3 current-head prereg referee

Date: 2026-07-20
Packet: `OPS-PROGRAM-INTEGRATION-CUSTODY`
Role: `referee`
Actor: `fresh-program-custody-prereg-referee`
Review kind: `prereg`
Verdict: **PASS**
Outcome token: `OPS-PROGRAM-INTEGRATION-CUSTODY-V1-3-PREREG-PASS`

## Scope, procedural freshness, and authority

This is a new current-head, role-separated, FATAL-capable review of the exact
v1.3 freeze candidate. The stable actor label is reused for lifecycle
continuity; the review ran in a new Codex task, branch, worktree, session, and
commit lineage. That is procedural separation, not an independent person or
model and not scientific replication.

The review began from exact clean commit
`add21274e5d0f69f93fb238b3b3245286c004d4b`, tree
`ea82cc4ecaf4fb064802cb0b954e585bc48c211d`, on branch
`codex/program-custody-v13-current-referee`. Session
`20260720T230911Z-fresh-program-custody-prereg-referee-24d6b524` leases only
this report, the custody packet, and the two generated program views.

Before writing this report I independently read the applicable operating
protocol, policy and schemas, current packet, v1.0-v1.3 manifests, v1.0 FATAL
report, v1.1 STOP scar, v1.2 PASS report and build STOP, current receipts and
lifecycle events, and the exact Git objects named by v1.3. I recomputed the
ancestry, path, blob, WIP, lifecycle, and event bindings from objects rather
than accepting the author handoff as evidence.

This PASS authorizes only the exact review-bound `proposed -> frozen`
transaction. It authorizes no merge, renderer against merged ancestry, build,
test, Lake/full CI, execution, science, runtime application, semantic hostile
surface, WIRE recovery, N2, claim promotion, theorem promotion, or Living Mind
rung credit.

## Exact current candidate and receipt

- V1.3 manifest introduction: commit
  `7f8ae244d808ad259da2b44aa8f3929d413e6017`, tree
  `eda0a8bc3a54837dc3344cc6de495c4d875f89c3`.
- Manifest path:
  `docs/referee_transcripts/CONTROL_PLANE_PROGRAM_INTEGRATION_CUSTODY_PREREG_MANIFEST_V1_3_2026-07-20.json`.
- Manifest Git blob: `c0bbfe3ef1797fbef57dfcfd305f399e7408a7fc`.
- Manifest size and SHA-256: 42,093 bytes,
  `b4d79437418eee32fd5c600d75fa37d81706aafad5452160059cf6ed14bba76d`.
- Sole reviewed freeze-candidate receipt:
  `20260720T224256Z-OPS-PROGRAM-INTEGRATION-CUSTODY-artifact-70c4be8cec36`.
- Receipt content SHA-256:
  `70c4be8cec36c5d8c36e782f5b128390617070a6d75650313d1d7314ad431541`.
- Receipt file SHA-256:
  `236fe6a997cc11fe6c9dccd873de7bad621a90c8308ff9178f511f2004d02701`.
- Receipt introduction: commit
  `ccf15faed26c6e70632f53b8fae8ddbf6aaa2da0`; its payload binds the exact
  manifest commit, path, 42,093 bytes, SHA-256, author, role, and session.
- Assigned-author `blocked -> proposed` event:
  `20260720T224635Z-OPS-PROGRAM-INTEGRATION-CUSTODY-transition-bbd6e7e7b95f`,
  introduced with the packet at
  `b9229a7920cc77022dd6c80236dc1babf7ec36d5`.

The current packet is exactly `proposed`; its latest history entry is that
author transition. V1.0 and v1.1 are `superseded`, v1.2 is `frozen`, and v1.3
is `present`. The exact legal PASS rotation is therefore v1.3
`present -> frozen` and v1.2 `frozen -> superseded`, with v1.0 and v1.1
unchanged. Reviewing an old or additional receipt is STOP.

At the current baseline, `foundationctl check --strict` passes at 26 claims,
10 packets, 246 events, 18 organs, and 187 Lean nodes. Canonical
`foundationctl render --check` reports current views. The worktree is clean.

## Immutable negative ancestry remains load-bearing

### V1.0 FATAL

V1.0 remains 18,751 bytes at SHA-256
`743d9e673804d1f1770413b70ef0c61ee9f39ca4be7da460779e1710b170ad82`.
Its official FATAL remains correct: the contract froze zero overlap only at
the old anchor, then made every later both-touched path fatal even though its
own lifecycle necessarily changed both generated views. V1.3 neither rewrites
nor rounds up that result.

### V1.1 STOP-NO-TRANSITION

V1.1 remains 27,781 bytes at SHA-256
`2f7fe24a71c0d27e21665743b5d35124037ba1be3a4e43843c25d1abb64ec4b7`.
It received a truthful artifact receipt but no official referee transition.
Its three load-bearing failures remain: endpoint-only custody could conceal a
modify-restore path, the exact builder event/live stage was not bound, and the
overlap protocol did not freeze rename/copy/parser/serialization behavior.

### V1.2 PASS then build STOP

V1.2 remains 35,544 bytes at SHA-256
`f210d64f50315e9388af1452ab7bce4a4b229e6f959d7a9ea2ffc9899ed51c46`.
Its prereg PASS and frozen status are real. Its build STOP is equally real:
the uncommitted merge could not be rendered truthfully because right-parent
records were not yet in committed `HEAD`, and the prospective union exceeded
policy at six active packets and three operations packets. The PTY-only failed
render, conflict-marker hashes, immutable transcripts, and authorized merge
abort remain scars. V1.3 changes the vehicle, not that verdict.

## Current recovery and view provenance

The v1.3 author lineage from bootstrap
`ba8db4582337103b3413b84014a18bc79267e17d` to current head is a sole-parent
chain of exactly five commits:

1. `7f8ae244...` adds only the v1.3 manifest;
2. `ccf15fae...` adds only the receipt event and packet registration;
3. `b9229a79...` adds only the author transition event and packet transition;
4. `eb75d23c...` adds the author handoff and refreshes only the two views; and
5. `add21274...` adds the view-recovery handoff and refreshes only the two views.

The first-parent and all-exclusive commit lists are identical. Every commit
has exactly one parent equal to the previous item or bootstrap. The cumulative
path surface is the v1.3 manifest/report-lifecycle surface; no merge, build,
test, CI, science, or unrelated packet path appears.

The crash-recovery scar is truthful and bounded. Accepted author session
`20260720T221901Z-codex-program-custody-author-6e612514` began at exact
bootstrap, used the assigned author role and four-path scope, adopted the
already prepared 42,093-byte candidate without amending it, then closed via
the durable handoff. The crash does not confer extra authority.

The author handoff itself made the generated views one event stale. The later
integrator recovery changed exactly one disclosed handoff event plus
`generated/program_graph.json` and `generated/program_status.md`; the manifest,
receipt, packet, and candidate did not drift. Current strict and render checks
are green.

The duplicate-session scar is also bounded rather than hidden. Accepted
integrator session
`20260720T225628Z-codex-program-custody-integrator-abcb5f6d` is the sole
persisted session for that worktree and closed complete. Its durable handoff
records that a second identical start request overlapped after a silent yield
and was rejected by the one-writer rule with exit 2 and no repository
mutation. This review does not reenact or probe the rejection. The scar is
provenance only and grants no second lease or lifecycle authority.

## Old anchor and exact R-prime recomputation

The legacy packet fields remain an exact protected subset, not a conflicting
candidate. Old anchor `3fcf2f964f5aba4a0251fefe6c3d3ef758b92be2` has tree
`045d48f4f0c57c43c3e9b1cfae155a0f6a724b7d`, ordered parents
`[089616b14314295e9b5bf41b46ea9bfd7d57e01f,
63d4439e498f02004c3ea89db241d9f03db78f4c]`, merge base
`b2d48aef5e0dc446ec3be7eda0d1db7cf7bb3431`, divergence 48/75, and exact
76-path cohort SHA-256
`bb1ee598260cea645685ebf3cad50fdeb61d3c6365d3528d421c48a9cd4488dc`.
It is preserved as R-prime's first parent.

I independently recomputed R-prime as follows:

| Binding | Exact value |
|---|---|
| Commit | `220b5b868e95578e715e5fe458c8f36e82835af2` |
| Tree | `02096394d285b88155b99e24546511bd8d94e6e0` |
| Ordered parents | `3fcf2f964f5aba4a0251fefe6c3d3ef758b92be2`, `5c7845ad9dde4f8c309f225618173504f450fc77` |
| Parent trees | `045d48f4f0c57c43c3e9b1cfae155a0f6a724b7d`, `bb1c59b65fa43d9562758a3bd45d86274ddc6430` |
| Parent merge base | `63d4439e498f02004c3ea89db241d9f03db78f4c` |
| Parent divergence | 49 first-only / 42 second-only |
| First-parent endpoint | 72 paths, SHA-256 `17c5e74c3448e2f032a46af9f40606a0697d29e3f34410b9778fc92ab4153078` |
| Second-parent endpoint | 50 paths, SHA-256 `a56318467bf6fb0af2e248b2d4da8677c6d5212e9da379b3812a4da80084956b` |
| Parent endpoint intersection | 0 paths, empty SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

Against integration base
`089616b14314295e9b5bf41b46ea9bfd7d57e01f`, R-prime changes exactly 123
paths at newline-list SHA-256
`74fd6a3825f35db915cd25aaef14023f3b268e616e4ee5c76730a2e57ddde752`.
The no-rename status census is exactly 110 additions, 13 modifications, zero
deletions, zero renames, and zero copies.

The 121 non-view paths have path-list SHA-256
`57645b39f17e0a7775d2dd0d44549bd7da2a1e2288e8af48b3bc4aa459017955`.
Their exact `path/mode/type/object/bytes/content-SHA` table is 23,666 bytes at
SHA-256
`b75f1f7a1bfd4d4a920b5caedea8e9fca1f3fad0ca9cfacc91b6db4e99853be6`.
The all-123 control table is 23,971 bytes at SHA-256
`2a77b0a13a052dfad61bbd499e369089280dc637ab7db16212e43a795945d863`.
All 123 objects are blobs; 122 have mode `100644`; only `foundationctl` has
mode `100755`.

The historical whitespace carrier is still 4,604 bytes at SHA-256
`36b724a1c8c4f4886e181c1b67bc3e6c24f9600dd4da4acea71c5ed195fc62a0`.
Its trailing spaces remain protected audit bytes, not formatting authority.

## Domain retirement and orphan boundary

R-prime's second parent contains exact retirement transition
`20260720T212302Z-OPS-DOMAIN-ROLE-SCOPE-transition-1c1907d0f6b9`, introduced
at `683159f31dc796c84a654014161fc1b1c67bdffc`, and handoff
`20260720T212703Z-OPS-DOMAIN-ROLE-SCOPE-handoff-c5ea43df3e5d`, introduced at
`5c7845ad9dde4f8c309f225618173504f450fc77`. The packet is exactly
`retired` at that parent.

The two outside-authority v1.2.2 orphan identities are named only by byte
count and SHA-256 in the immutable retirement record. They are absent from the
123-path cohort. V1.3 explicitly forbids adopting or executing them. The
historical committed runners within the cohort are inert custody bytes, not
capability or execution authority.

## Dynamic L-prime and two-view intersection

At the current review baseline, the left endpoint from integration base has 45
paths at SHA-256
`4eb67083f176b959329b4c669107dd0ea1ece0a42c15489a4a4378459ce6514a`.
Its intersection with R-prime's 123 paths is exactly:

- `generated/program_graph.json`
- `generated/program_status.md`

The two-path digest is
`20b79d0b9e235af3574486009df604db98073c6a3aa4c6694c6af9b07156088f`.
The future report, PASS/freeze, handoff, view refresh, and builder transition
remain inside the finite allowed left surface, so they do not add a non-view
intersection. The builder must nevertheless recompute the complete sole-parent
cumulative union at dynamic L-prime. Endpoint-only checking is insufficient;
any side merge, modify-restore concealment, stale event, wrong actor/session/
role, or extra intersection is STOP before M0.

## WIP and policy recomputation

The WIP limits are unchanged at five active packets globally and two active
operations packets. The R-prime policy adds the already reviewed
non-promoting `domain_architect` role machinery but does not relax either WIP
limit.

The mechanical packet union, after the assigned builder changes only custody
`frozen -> building`, yields exactly:

- `FND-LEAN-MIND-BRIDGES:proposed:formal`
- `LM-SEMANTIC-EAR-MOUTH:built_referee_blocked:empirical`
- `OPS-CONTROL-PLANE:ready_to_fire:operations`
- `OPS-PROGRAM-INTEGRATION-CUSTODY:building:operations`
- `PHY-FLUID-MIGRATION:proposed:formal`

`OPS-DOMAIN-ROLE-SCOPE` remains retired. Thus M0 has exactly five active
packets and exactly two operations packets. A different matrix is not a punch;
it is STOP. No policy edit or WIP exception is authorized.

## M0/M1 vehicle review

**PASS.** V1.3 closes the v1.2 committed-HEAD defect without synthetic Git
state:

1. only after committed PASS/freeze and the distinct builder transition, an
   ordinary porcelain merge of exact R-prime into exact L-prime may begin;
2. the only acceptable merge failure is the exact two generated-view conflict;
3. one exact ordinary `git rm --force --` invocation removes both views from
   the index and worktree while preserving every non-view stage-0 entry;
4. an ordinary two-parent commit M0 preserves `[L-prime,R-prime]`, all 121 raw
   bindings, and has both views absent;
5. strict validation runs only after committed `HEAD=M0`; and
6. one unchanged canonical renderer invocation creates sole-parent M1 with
   exactly the two absent views added and no raw drift.

This is not an ours/theirs resolution and does not hand-merge generated files.
M0 makes the right ancestry committed before the renderer validates it; M1 is
the deterministic derived-view layer. Any normal merge, deletion, commit,
strict, render, hook, scope, or host-security refusal is an immediate STOP.

## Tested-object chronology and later gates

The exact tested candidate C is M1, not a later governance head. One and only
one full `/bin/bash ci/check.sh` invocation may occur at exact clean C after
M0/M1 topology, 121 bindings, strict, render, and no-competing-build checks.
Only after that completed receipt may the builder author and receipt a v1.3
build manifest. The fresh built referee must prove all later changes are
enumerated governance descendants and independently recompute the bindings.
Code, raw record, policy, schema, test, renderer, M0/M1, or custody drift means
STOP and a new reviewed version/full CI; prose equivalence is forbidden.

Even a later built PASS authorizes no science or experiment. The packet then
uses a distinct no-execution block and a distinct integrator retirement solely
to preserve ancestry and release operations WIP.

## Host-security boundary

The allowed surface is ordinary porcelain plus read-only inspection. V1.3
explicitly forbids direct ref/index/object manipulation, hook neutralization,
config/attribute weakening, synthetic commits, replacement mechanisms,
concealment, stash, cherry-pick/rebase/squash, ours/theirs strategies, crash or
filesystem probes, ref packing/GC, authority deletion, and retrying around a
denial. No such operation was used in this review. A host or validator refusal
cannot be converted to PASS by workaround.

## Adversarial disposition

All five positive predicates have exact acceptance objects. All twelve
negative predicates retain reachable hard stops:

- historical rewrite or status hand-rotation fails immutable replay;
- 140-path write-scope/123-path cohort conflation fails exact digests;
- side ancestry, modify-restore, stale lifecycle, or copied events fail L-prime
  topology and cumulative custody;
- WIP or policy drift fails the exact active matrix;
- ours/theirs, hand editing, pre-M0 rendering, placeholder content, or
  non-view index drift fails the two-view protocol;
- commit-tree, direct refs, wrong parent order, a third parent, or retained
  views fail ordinary M0 identity;
- committed-M0 strict failure or any 121-binding mismatch stops before M1;
- renderer retry, third-path/raw drift, dependency drift, or a non-A view
  delta fails M1;
- tested-object relabeling or later substantive drift requires a new CI;
- orphan adoption or historical runner execution has no authority; and
- any host-security denial or proposed bypass is a hard STOP.

No negative branch is weakened to a warning or deferred cleanup. I found no
open punch and no load-bearing internal contradiction.

## Verdict

**PASS.** V1.3 preserves the v1.0 FATAL, v1.1 STOP, and v1.2 PASS/build-STOP
history while replacing the premature working-tree renderer with a committed
raw-ancestry M0 and renderer-only M1. Exact R-prime, the 123-path cohort, all
121 raw bindings, domain retirement, WIP limits, lifecycle roles, tested-object
chronology, and the host-security stop surface recompute correctly at the
current head.

Record this verdict against only receipt
`20260720T224256Z-OPS-PROGRAM-INTEGRATION-CUSTODY-artifact-70c4be8cec36`.
Only in the same uncommitted transaction, and before any intervening commit,
may the assigned referee perform `proposed -> frozen`, with the PASS event
`(at,id)` strictly before the transition, transition evidence bound to that
PASS, v1.3 promoted to frozen, and v1.2 superseded. Then render and hand off
with current views and stop. Do not merge, build, test, run full CI, execute,
or grant claim, theorem, science, integration, or rung credit in this referee
session.
