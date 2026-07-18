# OPS program-integration custody v1.0 prereg referee

Date: 2026-07-18
Packet: `OPS-PROGRAM-INTEGRATION-CUSTODY`
Role: `referee`
Actor: `fresh-program-custody-prereg-referee`
Review kind: `prereg`
Verdict: **FATAL**
Outcome token: `OPS-PROGRAM-INTEGRATION-CUSTODY-STOP`

## Scope and independence

This is a fresh proposed-stage review of the exact v1.0 custody
preregistration. I independently read the applicable repository instructions,
policy, packet/event schemas, packet, manifest, receipt, bootstrap events, and
reviewed OPS lineage. I recomputed the Git object, path-cohort, role, artifact,
and lifecycle facts from repository objects. Earlier summaries were treated as
claims to test, not as evidence.

The review authorizes no merge, build, test, Lake/full-CI run, execution,
claim promotion, theorem promotion, science, WIRE recovery, semantic hostile
surface, N2 work, production-runtime action, or architecture-rung credit.

## Exact reviewed objects

- Current post-render review baseline:
  `c310a4465293470823f465230949ab125d65a0c4`, tree
  `c2bbf13e6bbf03ae3a65d5489f1df739b24c6b4d`.
- Prereg candidate:
  `180f79629e9c9241a748e1a41cd722e1eb87c354`, tree
  `7fc79af037a6107f67167989a1d9977cb7130f32`.
- Manifest:
  `docs/referee_transcripts/CONTROL_PLANE_PROGRAM_INTEGRATION_CUSTODY_PREREG_MANIFEST_V1_0_2026-07-18.json`,
  18,751 bytes, SHA-256
  `743d9e673804d1f1770413b70ef0c61ee9f39ca4be7da460779e1710b170ad82`.
- Freeze-candidate receipt:
  `20260718T180219Z-OPS-PROGRAM-INTEGRATION-CUSTODY-artifact-e44e0dc3fc10`,
  content SHA-256
  `e44e0dc3fc107cf34406d53a1ff9e7c8d4f9894d03a795047a33307a3f3feeb0`,
  event-file SHA-256
  `f08d2c51d63fd4dee38b34255d3c3d2725d303e19b8e922369bc140179305efb`.
- The packet has exactly one `freeze_candidate`, and it is `present`.

Before this report, the required one-event generated-view lag was repaired in
the separately scoped commit `c310a4465293470823f465230949ab125d65a0c4`.
`foundationctl check --strict` then passed at 26 claims, 10 packets, 219
events, 18 organs, and 187 Lean nodes; `foundationctl render --check` reported
current views.

## Recomputed facts that pass

The following v1.0 facts are exact:

- program anchor/tree:
  `089616b14314295e9b5bf41b46ea9bfd7d57e01f` /
  `4fe337a155bdddaed628b86541c9494dd92797e1`;
- reviewed OPS/tree:
  `63d4439e498f02004c3ea89db241d9f03db78f4c` /
  `965e18722a7f34775338b94733dbd43d6533a706`;
- merge base:
  `b2d48aef5e0dc446ec3be7eda0d1db7cf7bb3431`;
- anchor divergence: 48 program-only and 75 OPS-only commits;
- exact anchor no-ff prospective tree:
  `045d48f4f0c57c43c3e9b1cfae155a0f6a724b7d`;
- anchor conflict count zero and anchor both-touched count zero;
- imported cohort: 76 paths, serialized-list SHA-256
  `bb1ee598260cea645685ebf3cad50fdeb61d3c6365d3528d421c48a9cd4488dc`;
- packet write scope: 81 unique exact file paths, serialized-list SHA-256
  `b7dc3e23d006ff277786d5c626ebe31f9fbba1a379a6889a16ec316596b41ef0`;
- the five non-import additions are exactly this packet, the v1.0 prereg
  manifest/report, and the v1.0 build manifest/report;
- no scope is a wildcard, trailing-slash directory, or existing-directory
  surrogate;
- all eight assigned role actors are distinct, including every policy-required
  author/referee, builder/built-referee, executor/adjudicator, and
  author/adjudicator pair;
- the reviewed OPS object is `ready_to_fire`, has one verified
  `built_candidate`, and contains the fresh current-head software PASS and
  same-transaction `building -> ready_to_fire` seal;
- the current program-side prerequisite is `building`, which is an explicitly
  acceptable stage;
- the historical whitespace scar is 4,604 bytes at SHA-256
  `36b724a1c8c4f4886e181c1b67bc3e6c24f9600dd4da4acea71c5ed195fc62a0`;
- relative to bootstrap base `089616b...`, the authorized bootstrap introduced
  exactly the new-packet decision and OPS closure-handoff event paths; and
- the prereg candidate, receipt introduction, packet binding, render, and
  author handoff have the required ancestry and preserve the disclosed
  precommit-baseline-RED/postcommit-PASS scar.

These passes do not cure the fatal construction defect below.

## FATAL finding F1: the frozen build law rejects its own lifecycle descendant

The manifest freezes zero both-touched paths only for the *anchor* merge
`089616b... + 63d4439...`. It then requires that custody object to be
ancestry-merged into the descendant carrying this packet's lifecycle. The
actual descendant is already different from the anchor, but v1.0 neither binds
the actual incorporation parents/tree nor gives a lawful exception for the
overlap it has already created.

At exact review baseline `c310a446...`, the lifecycle descendant differs from
anchor `089616b...` on exactly eight paths. Their LC_ALL=C-sorted newline-list
SHA-256 is
`228d4ca8058eb26748fa78630fb3df75678c22cd7ace1c9569df7d0ddc1e28c4`:

1. `docs/referee_transcripts/CONTROL_PLANE_PROGRAM_INTEGRATION_CUSTODY_PREREG_MANIFEST_V1_0_2026-07-18.json`
2. `generated/program_graph.json`
3. `generated/program_status.md`
4. `program/events/20260718T175015Z-OPS-PROGRAM-INTEGRATION-CUSTODY-decision-3008d5981d70.json`
5. `program/events/20260718T175723Z-OPS-CONTROL-PLANE-handoff-66782d1dc3d3.json`
6. `program/events/20260718T180219Z-OPS-PROGRAM-INTEGRATION-CUSTODY-artifact-e44e0dc3fc10.json`
7. `program/events/20260718T180858Z-OPS-PROGRAM-INTEGRATION-CUSTODY-handoff-7d2858d624a4.json`
8. `program/packets/OPS-PROGRAM-INTEGRATION-CUSTODY.json`

That set intersects the frozen 76-path imported cohort on exactly two paths,
with sorted-list SHA-256
`20b79d0b9e235af3574486009df604db98073c6a3aa4c6694c6af9b07156088f`:

- `generated/program_graph.json`
- `generated/program_status.md`

This is not a merely cosmetic observation. The frozen build contract says,
without exception, that **any conflict or both-touched path is STOP, not hand
resolution**. Its separate instruction to regenerate generated views only
*after* raw ancestry incorporation cannot authorize forming a raw merge that
the preceding rule already forbids. Choosing an ours/theirs/generated-file
resolution would add an unreviewed rule. Further referee/transition/handoff
events cannot remove this existing overlap.

Therefore v1.0 freezes a build vehicle that cannot lawfully reach its own
integration step. Passing it by treating generated views as an implicit
exception would weaken the prereg after seeing the exact collision. The correct
result is FATAL, not PASS-WITH-PUNCHES.

## Required versioned repair

Do not edit v1.0 in place. A fresh author version must, before another review:

1. preserve the exact anchor custody object and its 76-path imported cohort;
2. bind the actual lifecycle-descendant and custody-object incorporation
   parents, merge tree, and path delta at the build boundary;
3. state an explicit, narrow exception for exactly the two generated views,
   permitting only deterministic post-raw-record regeneration and forbidding
   hand merge;
4. keep every other both-touched path or conflict as STOP;
5. seal the actual post-regeneration view blobs/tree in the build manifest
   before built review; and
6. retain every current authority boundary: no claim/science/execution/WIRE/
   semantic-hostile/N2/runtime/physics authority.

## Verdict

**FATAL.** The exact anchor census is sound, but the lifecycle-incorporation
contract is internally non-executable under its own unconditional
both-touched-path rule. The packet must move `proposed -> referee_blocked` with
the sole present freeze candidate remaining unpromoted. No merge or repair is
authorized in this referee session.
