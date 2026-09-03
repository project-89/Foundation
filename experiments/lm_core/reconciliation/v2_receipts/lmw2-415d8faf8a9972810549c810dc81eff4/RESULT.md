# IV-03: count/core update bridge — result and handoff

IV-03 is the next infinite-volume-track step, not original roadmap Phase50
(topology generalization) or completion of original Phase51 (infinite volume).

## What was established

For a fixed budget and B < r < innerVolume <= outerVolume, matching counts
and halo phases, actual-field adaptedness, explicit active nonalignment, and
one matching core site/direction give equal successor count/core observations.
Outside-core proposals, including the halo endpoint, preserve exact history
and core phase within each volume under the same buffer/nonalignment contract.

The controls include an active B=1/r=2 volume-3/4 witness, a B=r strict-buffer
obstruction, an already-aligned outside-site-7 obstruction, and zero-budget
whole-state stopping. The obstruction witnesses are ambient, not assertions
about canonically reachable states.

## Qualification

The exact 535-line source is
[the Lean module](../../../../../Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetCoreUpdateCompatibility.lean).
Its SHA-256 is
`267e71ad366902327e9cde9cd7d2b1e9a4da20efe2d86e7c37a5b8846a51e84b`.

The one focused qualification passed: 8,598 build jobs; audit
`theorems=44 forbidden=0 required=6`; seven input hashes checked before and
after; unchanged source; empty stderr. Its recorded duration was 425.8 seconds
with a 900-second limit. No qualification retry or Phase49 run occurred.

Work `lmw2-415d8faf8a9972810549c810dc81eff4` binds WorkSpec
`bea29f5678e17538416f647cba44726ace70cec828d9c6c228215511c6208f61`,
Candidate `6ba8077e8b99855e6e017a6fca5ba84e6104c597a0c0567cda3b8aba50beff51`,
and software PASS Review
`3278006fa52fa97eafc1b8f47f9cd4c51fd6606483feb597d196f8001346b79a`.
See [independent software review](IV03_CORE_UPDATE_QUALIFICATION_SOFTWARE_REVIEW_2026-09-03.md).

The independent [Decision](IV03_CORE_UPDATE_QUALIFICATION_DECISION_2026-09-03.md)
is COMPLETE at
`f5a220d6540658afbc40b65880ddaf2dd60fcd054cf9e0d07afa088afe9e109b`.
Its scoped closure check passed with no blockers. The qualification branch is
`codex/run-dc81eff4-20260903t044125z-7227964b`.

## Main versus held closure

The exact source bundle passed one fused three-suite gate and native main
cutover at `7b8912f74a8ff466f2d4879a393c958f3d99c1ea`. Native registration
then advanced clean main to `f03e55a0035417b8f494d92c26c2c7d5e2372e9b`
without altering the source.

The focused receipt, Candidate, Review, Decision, and this handoff are later
qualification-branch records. They are held for the next shared release; the
earlier source-adoption attestation does not cover them. The source-adoption
referee archive separately remains on
`codex/iv03-core-update-preparation-20260903` at
`122a74d53f583e4833934f05dede5f1daf786d1c`.
No second full gate was launched just for these later records.

The first post-handoff check passed strict structure validation (31 claims,
20 packets, 1,796 events, 18 organs, 535 registered Lean nodes) but found the
inventory stale. A read-only comparison isolated 1,376 source-authority anchor
differences: the rendered handoff used snapshot `08f8958a`, while committing
its event advanced the required snapshot to `7c38fa56`. No proof or Work
object changed. The repair is native rendering after that event commit,
followed by a generated-only commit, not a control-plane code change.

The projection-settled result is pinned at branch
`codex/iv03-qualified-closure-20260903`. The runtime branch may additionally
contain the final ordinary session-close event as an archival descendant;
that later event is not part of the projection-current held candidate.

## Boundaries and next work

The toolchain and verified compiled cache remain trusted; this is not a
hermetic rebuild or executable/olean-byte attestation. Count is global
bookkeeping. No reachable-state closure, full-history/field transport,
aggregate generator, normalized kernel/path law, local-clock construction,
nonexplosion, infinite-volume existence/convergence, registry promotion,
scientific, runtime/device, integration, capability, or rung credit follows.

The next roadmap obligation is reachable-state/controller/field and full-joint
local compatibility, followed by local-clock well-posedness and finite-volume
convergence. This handoff does not preregister or execute those future steps.
The historical roadmap/intake snapshots remain unchanged as dated plans.

Authoring Work `lmw2-1244cc85ea34f80e3080ed1f8af8d641` remains operationally
withdrawn, not canonically qualified. Preserve its six developer invocations
and three failed elaboration diagnostics. On a new host, verify/reapply its
local dispatch stop before automatic scheduling. The pre-publication rejected
author-role registration created no execution; its failed worktree is retained.
Phase49 V1 remains blocked, Phase49 V2 remains accepted, and neither was rerun.

The separate governance-fixture optimization branch and the user's original
worktree/untracked files were left untouched.
