# OPS program-integration custody v1.2 prereg referee

Date: 2026-07-18
Packet: `OPS-PROGRAM-INTEGRATION-CUSTODY`
Role: `referee`
Actor: `fresh-program-custody-prereg-referee`
Review kind: `prereg`
Verdict: **PASS**
Outcome token: `OPS-PROGRAM-INTEGRATION-CUSTODY-V1-2-PREREG-PASS`

## Scope, independence, and authority

This is a genuinely fresh review of the exact v1.2 freeze candidate. I began
from the clean branch `codex/living-mind-program-lead` at
`6845ec8c1fd250929022410882d3edbd9fdd9b8d`, tree
`4fbad7ee1f36582ab8762481655702981dc1fba7`. I did not inherit the prior
audit conclusions. I independently read the repository protocol, live state,
control-plane policy and schemas, assigned packet and claim, all three versioned
manifests, the v1.0 FATAL report and lifecycle events, the v1.1 unreceipted
STOP scar, and the exact v1.2 receipt, author transition, and handoff.

Before touching durable state I opened write session
`20260718T195600Z-fresh-program-custody-prereg-referee-92c91cdf` with a lease
over exactly four paths:

- this new v1.2 report;
- `program/packets/OPS-PROGRAM-INTEGRATION-CUSTODY.json`;
- `generated/program_graph.json`; and
- `generated/program_status.md`.

The author handoff made the two generated views one event stale. Canonical
`foundationctl render` changed only those two files, and only their event count
from 227 to 228. I committed that mechanical repair separately at
`d6173bd7f48378b7564911f7002d677ffbb2afe6`, tree
`52807bf289b704cc3a16e1d66d1f70892a748898`. The exact post-render baseline
passed strict validation at 26 claims, 10 packets, 228 events, 18 organs, and
187 Lean nodes; `foundationctl render --check` reported current views.

This PASS is operations-governance-only. It authorizes only the packet's
review-bound freeze. It grants no builder, merge, full-CI, executor,
adjudicator, integration, science, claim, theorem, or architecture-rung
authority. No working-tree merge, build, Lake/full-CI run, WIRE recovery,
semantic hostile rig, N2 work, production runtime, topology, nucleogenesis,
Navier-Stokes, CLR, PDE, physics, empirical run, claim promotion, or rung
closure occurred in this review.

## Exact reviewed candidate and receipt chain

- V1.2 manifest commit:
  `8615a267fc1c847ca202bb678ed76aa2f32551ad`, tree
  `e8a33df223c974341bb3d4d4df759d264f3becab`.
- V1.2 manifest: 35,544 bytes, SHA-256
  `f210d64f50315e9388af1452ab7bce4a4b229e6f959d7a9ea2ffc9899ed51c46`.
- Freeze-candidate receipt:
  `20260718T193855Z-OPS-PROGRAM-INTEGRATION-CUSTODY-artifact-65508b4ca08f`,
  content SHA-256
  `65508b4ca08f57c7127126d49371e87d391f10270c515259678161813afcd8fe`,
  event-file SHA-256
  `c1cef449d30a27039d4988a9d84ca229fdbe341b34299051e59fd701c0822644`.
- The receipt first appears at
  `6585712a7d3e8bbe31565845ca1693e854117b99` and binds the exact manifest
  commit, path, byte count, SHA-256, author, role, and session.
- The assigned-author `referee_blocked -> proposed` event is
  `20260718T194453Z-OPS-PROGRAM-INTEGRATION-CUSTODY-transition-cf82aa579393`;
  it first appears with the packet mutation at
  `d261db6e34b3d9b3c9e026b0d5af97c56ae91899`.
- The closing author handoff is
  `20260718T195002Z-OPS-PROGRAM-INTEGRATION-CUSTODY-handoff-0cdd99bfd205`,
  first introduced at the instructed starting commit
  `6845ec8c1fd250929022410882d3edbd9fdd9b8d`.

The packet is exactly `proposed`. V1.0, v1.1, and v1.2 are three distinct
`present` freeze candidates; none was hand-promoted or hand-superseded. The
current prerequisite `OPS-CONTROL-PLANE` packet is exactly `building`, an
explicitly accepted prerequisite stage. At the frozen reviewed OPS commit
`63d4439e498f02004c3ea89db241d9f03db78f4c`, that packet is
`ready_to_fire` with its exact verified built candidate and current-head
software review. Neither state grants this packet scientific authority.

## Immutable failure chain preserved

### V1.0 FATAL

The v1.0 manifest remains 18,751 bytes at SHA-256
`743d9e673804d1f1770413b70ef0c61ee9f39ca4be7da460779e1710b170ad82`.
Its receipt is
`20260718T180219Z-OPS-PROGRAM-INTEGRATION-CUSTODY-artifact-e44e0dc3fc10`.
The immutable FATAL report remains at SHA-256
`023b893e3e71e3789888ce8fd1192b358181f2be78a04487c17d2d6eb71efbb3`.
The official FATAL event
`20260718T182716Z-OPS-PROGRAM-INTEGRATION-CUSTODY-referee-b8eab9627fa9`
and `proposed -> referee_blocked` transition
`20260718T182810Z-OPS-PROGRAM-INTEGRATION-CUSTODY-transition-532a10516983`
first appear together at
`fb0a43af25d0b61147e780b89e055e13552bb85a`.

That FATAL was correct: v1.0 froze zero overlap only at the anchor while its
own lifecycle descendant already both-touched the two imported views, then
made every both-touched path an unconditional STOP. V1.2 does not rewrite or
soften that verdict.

### V1.1 STOP-NO-TRANSITION

The v1.1 manifest remains 27,781 bytes at SHA-256
`2f7fe24a71c0d27e21665743b5d35124037ba1be3a4e43843c25d1abb64ec4b7`.
Its sole truthful receipt is
`20260718T185409Z-OPS-PROGRAM-INTEGRATION-CUSTODY-artifact-e9b528b4b6bd`,
first introduced at
`45d1084cc41aa81bcda95aab8a8c9fa920c44d7d`. The independent audit stopped
before a referee receipt or lifecycle transition. The durable packet scar and
handoff `20260718T190659Z-OPS-PROGRAM-INTEGRATION-CUSTODY-handoff-73c616114c5f`
preserve exactly three findings:

1. an endpoint-only tail could hide a changed-then-restored unauthorized path;
2. the exact frozen-to-building event, introduction, actor/session/role, and
   live `building` stage were not bound; and
3. the overlap/conflict computation did not freeze no-rename/no-copy argv,
   parsing, locale, serialization, or ambiguity controls.

V1.1 remains present evidence, not approved evidence. V1.2 is a descendant
candidate, not an in-place repair or an erasure of the heap.

## Independent anchor, cohort, and byte recomputation

I recomputed these values from Git objects rather than transcribing them:

| Binding | Recomputed value |
|---|---|
| Program anchor `A` | `089616b14314295e9b5bf41b46ea9bfd7d57e01f` |
| Anchor tree | `4fe337a155bdddaed628b86541c9494dd92797e1` |
| Reviewed OPS `O` | `63d4439e498f02004c3ea89db241d9f03db78f4c` |
| OPS tree | `965e18722a7f34775338b94733dbd43d6533a706` |
| Merge base | `b2d48aef5e0dc446ec3be7eda0d1db7cf7bb3431` |
| Exclusive divergence | 48 program-only / 75 OPS-only commits |
| Exact anchor merge tree | `045d48f4f0c57c43c3e9b1cfae155a0f6a724b7d` |
| Anchor conflicts / both-touched paths | 0 / 0 |
| Imported right endpoint | 76 paths, `bb1ee598260cea645685ebf3cad50fdeb61d3c6365d3528d421c48a9cd4488dc` |
| Immutable non-view subset | 74 paths, `3e8e7c1dbd866ff698500ce3e5088904e771093536f6a5846de920bc0abc0f5c` |
| Immutable blob-binding table | 74 rows, `a140629ca85b0ad31c79f5b87fdc05eb79fe010bc2f0fa6005acf0a1fea32316` |
| Derived-view subset | 2 paths, `20b79d0b9e235af3574486009df604db98073c6a3aa4c6694c6af9b07156088f` |

The 74-path set and two-view set are disjoint and their union is exactly the
76-path imported cohort. Every one of the 74 anchor-tree entries matches the
reviewed OPS mode, type, object ID, byte count, and content SHA-256. The
historical whitespace scar
`docs/DOMAIN_ROLE_SCOPE_AMENDMENT_2026-07-17.md` is exactly 4,604 bytes at
SHA-256
`36b724a1c8c4f4886e181c1b67bc3e6c24f9600dd4da4acea71c5ed195fc62a0`;
lines 3 and 4 still end in two spaces plus LF. Those bytes are protected, not
cleaned.

## F1 — cumulative sole-first-parent custody

**PASS.** The protocol closes endpoint concealment mechanically:

- `A` must be an ancestor of builder-left parent `L`;
- `rev-list --first-parent --reverse A..L` must equal the complete exclusive
  `rev-list --reverse A..L` commit set;
- every listed commit must have exactly one parent, equal to `A` or the
  immediately preceding commit;
- every parent-to-child path set is computed with
  `diff.renames=false`, `--no-renames`, `-z`, and the frozen safe-path parser;
- authority is checked against the cumulative union of every per-commit path
  set, never merely the endpoint diff; and
- the endpoint control and cumulative-minus-endpoint modify/restore set are
  both recorded rather than allowed to erase history.

Thus a change followed by restoration remains in the cumulative union and is
STOP if unauthorized. A clean side merge is also STOP even if it leaves no
endpoint delta: its second parent violates the sole-parent topology and its
exclusive commits break first-parent/all-exclusive equality.

As a historical cross-check, the frozen authoring baseline
`3482b1b04ab799e655fe55d964b2272fb355db1a` independently recomputes to 17
first-parent and 17 all-exclusive commits, zero side merges, 16 cumulative and
16 endpoint paths, zero modify/restore-only paths, topology SHA-256
`66913b604f77277cc90ba6ab109bb8815064e5b4a91583b62ad185a45d3680e0`,
and per-commit table SHA-256
`47f759f6860acae2461c917b2e96ff56b85eb15f955dbdb7e10c00f4e8dcd1fc`.

At the exact post-render review baseline the same independent algorithm finds
25 first-parent and 25 all-exclusive commits, exact set equality, zero bad
parent links, 20 cumulative and endpoint paths at SHA-256
`def0e080db7a858efbe44b32d5ddf22b627507dcfda1327e0b1d625b16b89ff5`,
and zero modify/restore-only paths. These current counts are diagnostics, not a
substitute for the builder's mandatory recomputation through its later exact
`L`.

The allowed surface is finite and typed. The historical bootstrap decision's
absent `payload.role` is explicitly preserved as absence. Every other event
must bind its exact JSON identity, event kind, actor, role presence/value,
session presence/value, content SHA-256, and introduction commit. A prefix or
packet string alone grants nothing.

## F2 — exact review/freeze and later builder transition

**PASS.** V1.2 makes the two causal boundaries separately testable.

For this prereg gate, the official PASS event and `proposed -> frozen`
transition must be created in one uncommitted transaction, first introduced in
one commit, and accompanied there by the exact packet history and artifact
rotation. The transition must name the PASS event as
`payload.evidence_event_id`. Their full UTC event keys are `(at,id)`, and the
PASS key must be strictly less than the freeze key. Same timestamp alone,
listing order, prose order, different introductions, missing keys, inversion,
or evidence substitution is STOP.

For the later build boundary, only actor `codex-program-custody-builder` in the
assigned `builder` role may create `frozen -> building`. Its exact event path
must be absent from the sole parent of its introduction commit and first appear
there with the bound content. The shared PASS/freeze introduction and later
builder-transition introduction must occur in that order on the exact F1
first-parent chain. At `L`, the packet must be exactly `building`, its latest
history entry must name that exact transition, and exactly one transition for
the v1.2 frozen generation may exist. Stale, missing, duplicate, wrong-actor,
wrong-session, wrong-role, wrong-from/to, or later-overridden transitions all
STOP before anchor construction.

The eight assigned role actors are distinct. In particular, author/referee,
builder/built-rig-referee, executor/adjudicator, and author/adjudicator
separation holds. This referee has no authority to perform the later builder,
built-review, execution, adjudication, or integration roles.

The review-bound rotation is exact and causal. The v1.0 receipt introduction
is a strict ancestor of the v1.1 receipt introduction, which is a strict
ancestor of the v1.2 receipt introduction. Reviewing only exact v1.2 receipt
`...65508b4ca08f` yields exactly these legal status updates:

- v1.2: `present -> frozen`;
- v1.0: `present -> superseded`; and
- v1.1: `present -> superseded`.

Any extra reviewed receipt, incomplete same-introduction cohort, different
status delta, or non-older supersession is rejected by the control plane and by
the manifest.

## F3 — exact no-rename conflict and renderer-only resolution

**PASS.** The fixed configuration closes the ambiguity that killed v1.1:

- both endpoints are merge-base-relative to exact `A`;
- both path and raw-status commands disable rename detection and never enable
  copy detection;
- NUL records are parsed as raw bytes, safety-validated, UTF-8 decoded,
  byte-sorted under `LC_ALL=C`, deduplicated, and serialized with one LF per
  path;
- any interpreted `Rnn` or `Cnn` status is STOP;
- the right endpoint must be exactly the 76-path `bb1ee598...` cohort;
- the intersection must be exactly both generated views and no 74-path
  immutable blob; and
- merge exit 1 is accepted only when the complete unmerged path set is exactly
  those two views with complete bound index-stage tuples.

At the exact post-render baseline, the no-rename left endpoint has 20 paths at
`def0e080db7a858efbe44b32d5ddf22b627507dcfda1327e0b1d625b16b89ff5`;
the right endpoint has 76 paths at `bb1ee598...`; both raw status tables contain
only `A` and `M`, with no `R` or `C`; and their intersection is exactly the two
views at `20b79d0b...`.

As a non-worktree Git-plumbing cross-check, an explicit-base `merge-tree`
calculation over the current left tree and frozen anchor tree exited 1 with
exactly these six stage records and no non-view conflict:

| path | stage 1 | stage 2 | stage 3 |
|---|---|---|---|
| `generated/program_graph.json` | `e1091582517afc57ad94480ac1fc75ff7297bad7` | `5a42fca958b28d02d67bca688acc4b7667a7c15d` | `2f54c4cff7bb67f4ddc4cac8f829b6b5b24a38d7` |
| `generated/program_status.md` | `e4a6fa7972f00193e99783d12b171eef500f923f` | `3f93cc2427b85e2ccc6351937c66b6ffe80504df` | `5aa724d8b67efe0af10d1d18411fbb01de5b1d9a` |

This diagnostic is not the build and creates no integration commit. Future
`L` is dynamic; the assigned builder and built referee must recompute the full
endpoint, raw-status, conflict, and stage tables rather than reuse these
illustrative object IDs.

The only permitted resolution sequence is:

1. snapshot every non-view stage-0 index entry;
2. run canonical `foundationctl render` directly from the fully merged raw
   records while exactly the two views are unmerged;
3. invoke exactly
   `git add -- generated/program_graph.json generated/program_status.md` once;
4. require zero remaining unmerged records, byte-identical non-view index
   entries, exact rendered view blobs, `render --check`, and strict validation;
5. create the no-fast-forward incorporation commit with ordered parents
   `[L,R]`; and
6. recompute all 74 immutable bindings from both the final index and final
   incorporation tree, then require a third independent recomputation by the
   built referee.

Checkout ours/theirs, an automatic retained view, conflict-marker editing,
manual content resolution, a third staged path, a noncanonical generator,
post-render view drift, any remaining unmerged entry, or any non-view index or
final-tree drift is STOP. The `20b79d0b...` value is correctly scoped to the
two-path list; it is not misused as the dynamic rendered-content digest.

## Adversarial predicate result

All four positive predicates have concrete acceptance conditions, and all
thirteen negative mutations retain a reachable STOP:

- modify/restore and side-merge concealment fail F1 topology/union checks;
- missing, stale, malformed, duplicated, or overridden builder transitions
  fail F2 ancestry, identity, uniqueness, or live-stage checks;
- rename/copy interpretation, a third overlap, missing/extra/malformed
  conflicts, manual resolution, or hand-edited views fail F3 before commit;
- anchor/OPS drift and final 74-path drift fail exact object and binding
  equality; and
- PASS/freeze inversion, split introduction, or evidence substitution fails
  the exact event-order contract.

None of these negative branches is converted into a warning, a punch, or a
later cleanup obligation. The instrument can still say no.

## Candidate rotation and later gates

The freeze is not build approval. After the exact atomic rotation, only the
distinct assigned builder may perform `frozen -> building`. The builder must
then bind F1/F2/F3, create the exact ancestry objects, render only the two
views, produce the v1.2 build manifest, run one and only one exact clean full
`/bin/bash ci/check.sh`, preserve its immutable receipt, and stop for the
distinct fresh built-rig referee. That referee may return FATAL and must repeat
the final-tree 74-path comparison. No `ready_to_fire`, integration credit, or
`OPS-CONTROL-INTEGRITY` promotion precedes that PASS.

## Verdict

**PASS.** V1.2 preserves the v1.0 FATAL and v1.1 STOP scars while closing their
load-bearing construction gaps with cumulative linear-tail custody, exact
same-introduction PASS-before-freeze causality, exact later builder event/stage
binding, and a mechanical two-view conflict/render protocol whose final tree
must reproduce all 74 immutable OPS blobs.

Record this PASS against only exact v1.2 receipt
`20260718T193855Z-OPS-PROGRAM-INTEGRATION-CUSTODY-artifact-65508b4ca08f`.
In the same uncommitted transaction, perform `proposed -> frozen`, require PASS
`(at,id) <` freeze `(at,id)`, freeze only v1.2, and supersede v1.0/v1.1.
Then render, strict-check, hand off, and stop. Do not merge, transition
`frozen -> building`, run full CI, or grant any claim, science, integration, or
rung credit in this referee session.
