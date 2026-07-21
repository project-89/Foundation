# OPS program-integration custody v1.3.2 prereg referee

Date: 2026-07-20/21
Packet: `OPS-PROGRAM-INTEGRATION-CUSTODY`
Role: `referee`
Actor: `fresh-program-custody-prereg-referee`
Review kind: `prereg`
Verdict: **FATAL**
Outcome token: `OPS-PROGRAM-INTEGRATION-CUSTODY-V1-3-2-PREREG-STOP`

## Scope and authority

This is a new current-head, role-separated, FATAL-capable static review of the
exact v1.3.2 freeze candidate. The stable actor label is reused for lifecycle
continuity; the review ran under new session
`20260721T001945Z-fresh-program-custody-prereg-referee-807920b2` in a distinct
worktree and branch. This is procedural separation, not an independent person,
model, or scientific replication.

The review began from exact clean commit
`1cbd2054ae9abe8157fef438518db287ba816a3a`, tree
`81acd43f1db3e8c49ff47c7de7bb5d941b7382df`, on branch
`codex/program-custody-v132-referee`. Before this report was written,
`foundationctl check --strict` and `foundationctl render --check` both exited
zero and the worktree was clean. No test, Lake build, full CI, merge, renderer
write, experiment, execution, science, WIRE, semantic-hostile operation, N2,
runtime application, claim promotion, theorem promotion, or Living Mind rung
action occurred.

This FATAL authorizes only one review-bound `proposed -> referee_blocked`
transaction, its deterministic view closeout, and a versioned author repair.
It grants no merge, build, test, CI, integration, execution, science, claim,
theorem, or rung authority.

## Exact candidate and sole reviewed receipt

- V1.3.2 manifest introduction: commit
  `075f0361b527db4e307834dd13fd4ccc8dec6b7e`, tree
  `8c2830aa3b133e3988726c848cb4429fe0a7248c`.
- Manifest path:
  `docs/referee_transcripts/CONTROL_PLANE_PROGRAM_INTEGRATION_CUSTODY_PREREG_MANIFEST_V1_3_2_2026-07-20.json`.
- Manifest Git blob: `e0efea67b88636576b503729913608fe2ac4129c`.
- Manifest size and SHA-256: 16,488 bytes,
  `0b3668492ad4d0a4d4b0456fdcfc6f9e9aa615d8a1355b4dd83370c5bfb42120`.
- Sole reviewed receipt:
  `20260721T001349Z-OPS-PROGRAM-INTEGRATION-CUSTODY-artifact-af4b0e786eef`.
- Receipt content SHA-256:
  `af4b0e786eefec68a3bd7670a10612fa7c20f78e3738500d3f1ddbc82650585e`.
- Receipt file SHA-256:
  `a22e4f0f911d3c4fb7e35ee47e59776849bd83b6e01a0decaf90865a50ff805c`.
- Receipt introduction: exact two-path commit
  `c1dff002bf7cd2d5d5865bcc729a89ac5c377f39`, tree
  `b466dc28667f27c4edc895fb2bda7a52005ee2f4`, sole parent
  `075f0361b527db4e307834dd13fd4ccc8dec6b7e`.
- Author closeout: commit
  `1cbd2054ae9abe8157fef438518db287ba816a3a`, tree
  `81acd43f1db3e8c49ff47c7de7bb5d941b7382df`, sole parent
  `c1dff002bf7cd2d5d5865bcc729a89ac5c377f39`. It changes exactly the author
  handoff event and the two canonical generated views.
- Author handoff event:
  `20260721T001523Z-OPS-PROGRAM-INTEGRATION-CUSTODY-handoff-dd335da3ebd5`,
  content SHA-256
  `dd335da3ebd59fce715f65de401b8d4d75fe31b09d4dbd2e327f950fa5bc5664`,
  file SHA-256
  `740f8011a1ba1fa4da2ba4eb822e059678a842f740c254ffbdf6e1655ad70525`.

The packet is `proposed`; the author session is closed. The packet has exactly
one v1.3.2 freeze-candidate receipt in `present` status. The older active
freeze candidates are v1.2 `frozen`, v1.3 `present`, and v1.3.1 `present`.
No artifact status is rotated by this FATAL.

## Sources independently inspected

I read the complete v1.3, v1.3.1, and v1.3.2 manifests; the committed v1.3
PASS report; the complete custody packet, policy, packet/event schemas, and
program README; the review-bound artifact rotation, historical replay,
prospective override validation, `record-referee`, transition, handoff, and
renderer implementation in `foundationctl`; and the corresponding unit and
integration regressions. I also inspected the exact stopped v1.3 and v1.3.1
worktrees read-only and recomputed R-prime and its binding tables directly from
Git objects.

## Preserved negative ancestry

### V1.3 literal STOP

The committed v1.3 report remains 16,609 bytes at SHA-256
`278640b2e7b5c88a4775a8c797b673b997d52f439e380800ebd1df880594ca30`.
Its uncommitted stopped packet and events remain byte-for-byte preserved in the
old worktree:

- packet: 35,331 bytes, SHA-256
  `26d859192b91a25469796dfd807fe962ca9ebe035885cde0ff709af47dcf000a`,
  binary diff SHA-256
  `db5cea247ffae0cb602dfa0fe3fc4c378f90a99ed1e968253c007d56afa741c4`;
- failed referee event: 1,540 bytes, SHA-256
  `be02db5ea0c2ca0f7ce0962b5d9ecd1554511ddae01eb9fbd60f29fdd8a6df17`;
- failed transition event: 2,018 bytes, SHA-256
  `6e4898980cc43e9c33f5fd2dca05f6a2accbc496d9185cb120cf2cc5f1057874`;
- blocked handoff fossil: 1,543 bytes, SHA-256
  `c55d842e79f06c62fc30fbbf7f138e150a1e9122ae952b9867ab53425eee1676`.

Those paths are absent from the clean v1.3.2 lineage and retain no transition
authority.

### V1.3.1 FATAL-as-written

V1.3.1 remains 15,006 bytes at SHA-256
`f8e65c603494f563b99bb99c0565a8f2a6481fa4ee1d3b9cc887e5aebe4a789a`.
Its receipt registration remains exact commit
`60b94082f59df2bffdcd25e54c1981e7d464ab11`, tree
`df67f3028ef2d7f8a92a2820b577e0ccf875e3bc`. The uncommitted blocked handoff
fossil remains 1,500 bytes at SHA-256
`3a918cc10f0b19db52157022ab89f6ac81294c98e74e61ea5b3473b35253713a`.
The old worktree contains exactly that one untracked fossil. It has not been
adopted, replayed, or entered into this lineage.

V1.3.2 correctly acknowledges the two earlier version-substitution defects and
the impossible post-event pre-render check. This review does not erase those
repairs merely because v1.3.2 has new defects.

## R-prime and custody facts that pass

R-prime recomputes exactly:

| Binding | Exact value |
|---|---|
| Commit | `220b5b868e95578e715e5fe458c8f36e82835af2` |
| Tree | `02096394d285b88155b99e24546511bd8d94e6e0` |
| Ordered parents | `3fcf2f964f5aba4a0251fefe6c3d3ef758b92be2`, `5c7845ad9dde4f8c309f225618173504f450fc77` |
| Parent merge base | `63d4439e498f02004c3ea89db241d9f03db78f4c` |
| Parent divergence | 49 first-only / 42 second-only |
| Imported cohort | 123 paths; 110 additions / 13 modifications |
| Cohort path-list SHA-256 | `74fd6a3825f35db915cd25aaef14023f3b268e616e4ee5c76730a2e57ddde752` |
| Non-view cohort | 121 paths; path-list SHA-256 `57645b39f17e0a7775d2dd0d44549bd7da2a1e2288e8af48b3bc4aa459017955` |
| Non-view binding table | 23,666 bytes; SHA-256 `b75f1f7a1bfd4d4a920b5caedea8e9fca1f3fad0ca9cfacc91b6db4e99853be6` |
| All-path binding table | 23,971 bytes; SHA-256 `2a77b0a13a052dfad61bbd499e369089280dc637ab7db16212e43a795945d863` |

The current left endpoint intersects R-prime on exactly
`generated/program_graph.json` and `generated/program_status.md`, at path-list
SHA-256
`20b79d0b9e235af3574486009df604db98073c6a3aa4c6694c6af9b07156088f`.
R-prime retains `OPS-DOMAIN-ROLE-SCOPE:retired`,
`OPS-CONTROL-PLANE:ready_to_fire`, and `PHY-FLUID-MIGRATION:proposed`; the
unchanged policy limits are five active packets and two active operations
packets. The future mechanical union described by v1.3 still yields the exact
five-active/two-operations matrix. The two outside-authority domain orphan
files remain outside the cohort and carry no authority.

The M0/M1 vehicle, exact V1_3_2 build-manifest and built-referee substitutions,
one-full-CI chronology, ordinary-commit constraints, no-bypass host-security
boundary, and all no-science exclusions are internally coherent when read in
isolation. They do not cure the two load-bearing findings below.

## FATAL finding F1: machine next-action truth contradicts completed custody

At exact clean reviewed HEAD, the packet's required `next_action` still begins:

> A separately leased codex-program-custody-author must write only the
> versioned v1.3.2 preregistration amendment ... Then register a wholly new
> freeze candidate, hand off, and stop for a new ... referee.

Canonical `generated/program_status.md` reproduces that instruction on the
active packet row. The generated views are byte-current; this is not a stale
renderer problem. It is stale machine truth rendered correctly.

That instruction is causally false at the reviewed candidate. Commit
`075f0361...` already introduced the v1.3.2 amendment, commit `c1dff002...`
already registered its sole receipt, and commit `1cbd2054...` already closed
the author session and rendered the event. The handoff event correctly says to
stop for this referee, but durable handoff prose does not override the packet,
which the README defines as the lifecycle and next-legal-transition source of
truth.

Following the packet repeats a completed author/receipt transaction and
violates v1.3.2's exact-once and no-retry rules. Following the handoff instead
requires ignoring contradictory packet machine truth. A freeze candidate may
not force the next actor to choose which of two durable authorities is real.
This is load-bearing because the future L-prime topology and dynamic event
inventory depend on exactly one author generation and exactly one receipt.

Required repair: a new version must make packet `next_action`, final canonical
views, and the closing handoff agree on the exact next legal actor and action.
The repair must say that the already committed v1.3.2 author/receipt/handoff
cohort is immutable negative ancestry and must not be rerun.

## FATAL finding F2: the claimed finite L-prime surface does not freeze old paths

V1.3.2 correctly replaces the old generation labels, but its
`future_l_prime_binding_override.finite_allowed_surface` is not a closed finite
mutation set. It explicitly includes the live paths for the v1.3 and v1.3.1
manifests and referee reports in addition to the v1.3.2 paths. At current HEAD:

- v1.3 manifest blob is
  `c0bbfe3ef1797fbef57dfcfd305f399e7408a7fc`;
- v1.3 referee-report blob is
  `3517796800f8d72a2a27fa53b8b7b6e730bb74da`;
- v1.3.1 manifest blob is
  `88ef955f35285fa7b06c2a9d0174fe9c871345e7`;
- the v1.3.1 referee-report path is absent, as are the v1.3.1 build-manifest and
  built-referee paths.

The amendment binds historical introduction commits and hashes in other
sections, but it does not require these exact current blobs and exact absences
to remain unchanged at L-prime. Its cumulative topology test checks whether a
changed path is in the listed surface; an edit to a listed old path, or an
introduction at the listed-but-currently-absent v1.3.1 report path, therefore
passes the path-membership predicate. Saying that old objects have no authority
does not prove that their current paths were not changed. Nor may the future
build manifest cure this by binding whatever bytes it encounters: that would
make the later builder choose the supposedly frozen input surface.

The dynamic event clause itself is recoverable from the exact-once lifecycle:
from bootstrap `aac9373358149a04b55830fd3f8827f0640592fe` through L-prime it
must contain exactly the committed v1.3.2 author artifact and handoff events,
then exactly one official v1.3.2 referee event, one freeze-or-block transition
event, one referee handoff event, and—on a later PASS lineage only—one builder
transition event. A seventh event is an extra cumulative path and STOP. But the
static old-path surface has no equivalent exact endpoint table.

Required repair: a new version must separate immutable historical carriers
from paths allowed to change after bootstrap. It must bind every old live path
to exact bootstrap and L-prime blob identity and every expected-absent old path
to continued absence. The mutable static set through L-prime must contain only
the exact current-generation manifest/report, packet, and two derived views.
The dynamic event class must be reduced to an explicit role/kind/count grammar
and each resulting event identity must be bound in the V1_3_3 build manifest.
Any old-path edit or formerly absent old-path introduction must be STOP even if
the path appears in packet write scope.

## Transaction and artifact-rotation review

The v1.3.2 event/view sequencing repair is technically sound:

1. report-only committed current head with strict and render-check green;
2. one `record-referee` event and one supported transition sharing the clean
   reviewed report head;
3. prospective validation with packet/event overrides and live transition ID;
4. identity-only inspection while the three-path transaction is uncommitted;
5. one ordinary three-path introduction commit;
6. immediate postcommit strict, with views truthfully stale;
7. one complete handoff, one canonical render, and one handoff-plus-two-view
   closeout commit; and
8. final strict, render-check, clean status, and closed session.

For a future exact PASS, policy rotation would correctly promote only the sole
new current-generation receipt and supersede causally older active candidates.
For this FATAL, `proposed -> referee_blocked` has no artifact gate and must leave
all receipt statuses unchanged. The official FATAL event must bind only receipt
`20260721T001349Z-OPS-PROGRAM-INTEGRATION-CUSTODY-artifact-af4b0e786eef`.

## Adversarial disposition

The following attacks are rejected by the parts of v1.3.2 that pass:

- substituting V1_3 or V1_3_1 build/report paths for V1_3_2;
- reviewing an old or mixed receipt cohort;
- hand-editing artifact status instead of policy rotation;
- rendering while the review transaction is uncommitted;
- standalone strict or render-check in the uncommitted review window;
- a fourth transaction path, second review, second transition, retry, amend,
  reset, stash, hook bypass, direct ref, synthetic object, or copied event;
- pre-M0 rendering, ours/theirs resolution, non-view merge drift, or a
  synthetic M0;
- WIP relaxation, orphan adoption, historical runner execution, tested-object
  relabeling, or substantive post-C drift; and
- any semantic-hostile, WIRE, N2, runtime, physics, experiment, claim, theorem,
  or rung action.

The candidate nevertheless fails the more elementary attacks: obey the packet
next action literally, and change or introduce an old versioned path that the
purported finite surface itself lists. Both attacks reach contradictory or
underdetermined governance before M0. Neither can be closed by referee prose.

## Verdict

**FATAL.** V1.3.2 successfully repairs the prior generation-label and
event/view-order defects, and its R-prime/M0/M1 vehicle remains promising. It
does not present truthful current machine direction, and it does not close the
static old-path portion of the future L-prime surface. Therefore it cannot be
frozen and cannot authorize a builder, merge, render against merged ancestry,
test, CI, integration, execution, science, or evidence promotion.

Record this FATAL against only receipt
`20260721T001349Z-OPS-PROGRAM-INTEGRATION-CUSTODY-artifact-af4b0e786eef`.
Then perform only the supported `proposed -> referee_blocked` transaction,
leaving all artifact statuses unchanged, set the packet next action to a new
versioned author repair of F1 and F2, close the referee session with exactly the
handoff event plus two canonical views, and stop. Preserve v1.3, v1.3.1, and
v1.3.2 as negative governance ancestry. No merge, build, test, Lake/full CI,
execution, integration, science, runtime, semantic hostile surface, WIRE, N2,
claim, theorem, or rung action is authorized.
