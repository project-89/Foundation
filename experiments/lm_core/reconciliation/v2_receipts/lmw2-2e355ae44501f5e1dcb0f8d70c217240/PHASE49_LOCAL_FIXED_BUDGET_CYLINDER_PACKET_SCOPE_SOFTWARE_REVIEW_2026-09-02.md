# Phase49 local fixed-budget cylinder packet scope — software Review

Verdict: `PASS`

Punches: `[]`

Review kind: `software`

Reviewer: `fresh-lm-core-software-referee` / `software_reviewer`

Reviewer session: `20260902T135205Z-fresh-lm-core-software-referee-222dfadb`

This is a fresh static custody review in an isolated clean worktree rooted at
the producer's exact final tip. I authenticated committed Git objects,
canonical JSON, hashes, modes, topology, roles, the single-run record, and the
claim ceiling. I did not rerun the registered packet-mutating command; inspect,
create, or change Lean source; invoke Lean, Lake, a build, or render; publish a
Decision; mutate the packet; or move `main`.

## Authority and separation

- Work: `lmw2-2e355ae44501f5e1dcb0f8d70c217240`.
- WorkSpec: `ecf3a4f2d75dcc3fc4d2fbf5ae6b001f7cda625213d3d0f5bf62ed65b011edd4`.
  Its canonical object digest recomputes exactly. The file is 8,903 bytes,
  mode `100644`, Git blob `76c7a34b07a97d64dcb5d83907cd54703273c63b`,
  and raw SHA-256
  `2c0ac3f2f1b8a02e978fc94373b7f8aac1ede08cc5d23345772ac7994e0088d7`.
- Candidate: `c18925fbd3b16dccc4688f5b2610a875fa9b7310633da4b2da4edad655ee20d9`.
  Its canonical object digest recomputes exactly. The file is 3,436 bytes,
  mode `100644`, Git blob `ab332f616b991086db16a1bd2bdc5bed34547a44`,
  and raw SHA-256
  `d1255aeef44850aeef95c0a73177f98bc96fada997350990e5444dd0a060537a`.
- Author: `codex-retention-sensitivity-v12-author` /
  `20260902T131650Z-codex-retention-sensitivity-v12-author-6b57d25f`.
- Producer: `codex-retention-builder-v1-4` /
  `20260902T134414Z-codex-retention-builder-v1-4-e6226097`.

The reviewer actor and session are distinct from both author and producer.
`LM-CORE-RIG` assigns `built_rig_referee` to this reviewer actor. The WorkSpec
permits `software_reviewer`, requires both relevant separations, has generation
zero and no dependencies, requires one software Review, and requires neither a
RunReceipt nor a separate executor. The pre-publication software-review budget
was allowed with zero used and two remaining.

## Exact 102-to-103 append

The Candidate parent is clean authority commit
`4050eac6f37e7cf17d1e0a51c4dde85e9148593a` / tree
`bc57c01122004110a1de5153f8e8e29e3c686aca`. Its canonical packet is mode
`100644`, 10,256 bytes, Git blob
`596bfa529b605237c604de8e486d6207733e33b0`, SHA-256
`b172bdbd7a204475d7a237f9b4408b385d8007d68da40a55c8c21e429bcbca16`,
and has 102 unique `write_scope` entries.

Candidate commit `300c36824f11c4fe7f76ccd61a3de197af94edd6` / tree
`06ed79e325016599f0549b9c3206eee60480b19a` has a canonical packet of mode
`100644`, 10,376 bytes, Git blob
`6ae3e604b60d25ec66dc3867ad9d2097e75a46e9`, SHA-256
`378738371a1d767153d703de7114fe6da046bbb710acd82cc8fc4d8b3c240156`,
and 103 unique entries. The first 102 entries are equal in order. The sole new,
terminal entry is
`Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetCylinderCompatibility.lean`,
once, immediately after the Phase48 local-volume rate-stabilization path. Every
non-`write_scope` field is equal and `role_write_scope` remains absent.

## One-run receipt and Candidate inventory

The WorkSpec registers only `AMEND_LOCAL_FIXED_BUDGET_CYLINDER_SCOPE`. The
stable-JSON SHA-256 of its exact argv independently recomputes to
`8f17387f49cad039be03dae7a2b315d822ac4786b742c84edc761d26a67c9dd5`.
Expected and actual environment maps bind to
`42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`.

The receipt root contains exactly one file,
`AMEND_LOCAL_FIXED_BUDGET_CYLINDER_SCOPE.g0.ecf3a4f2d75dcc3fc4d2fbf5ae6b001f7cda625213d3d0f5bf62ed65b011edd4.operational.json`.
It is canonical stable JSON, mode `100644`, 5,354 bytes, Git blob
`db2219c6d05f5e6d74d7991669d3644d1b04c6d9`, and SHA-256
`3163fc3210e35876894ec2b816baae63a7a154cf0e3faea87291c4553b328d30`.
It binds this Work, WorkSpec, authority, command, environment, and producer;
records pass/exit zero, empty stderr, and a 644-byte success line with SHA-256
`633ed6ef6716235542e20fcb71844e37ac521086fbc0ceb5d86c4eebdd291ff5`.
I reconstructed that line from the committed postimage without executing the
command.

`researchctl status` exposes exactly one execution,
`20260902T134411Z-0c217240-amend-local-fixed-budget-8281c6d2`, with operational
receipt SHA-256
`c53d45033726645409facafb22207582d568a30ae1276fb5e9a5da8f233f0d56`.
The Candidate has one focused-receipt row and exactly two sorted changed paths:
the added receipt and modified packet. Its two inventory rows independently
match change kind, mode, Git blob, bytes, and SHA-256.

## Linear custody, absence, and ceiling

The custody spine is sole-parent and exact:

1. Candidate commit `300c3682...` has sole parent `4050eac6...` and changes only
   the packet and focused receipt.
2. Candidate publication `2cfc4a7e79d754d78f564d16438615927f85eb3c` has sole parent
   `300c3682...` and adds only the immutable Candidate object.
3. Producer tip `8636cc4c4c4f62d68560be2ce3e9996737e7cb42` / tree
   `4fa070779815f4f2d7855f2013d5ecbaf39d9d6b` has sole parent `2cfc4a7e...`
   and adds only its completed handoff event.

At the tip, the Work namespace has exactly one WorkSpec and one Candidate, with
no Review, Decision, RunReceipt, correction, supersession, or rival Candidate.
The canonical `main` checkout remains clean at the Candidate authority commit
and tree. The newly scoped Lean path is absent at the authority, Candidate,
Candidate-publication, and producer-tip commits; no Candidate delta is a Lean
file.

The registered claim is creditless and capped at rung 0. It closes neither the
`RSCH-da622ed4f0e74fd717e3` Phase50 nor Phase51 success criterion. This PASS
grants no source, build, theorem, fixed-budget or cylinder compatibility, raw
phase-generator commutation, adapted paired-state conclusion, spatial-buffer
or anchored-interior conclusion, selector, guard-locality, local or
volume-uniform rate, generator, normalized row, kernel, full-joint or
fixed-budget projectivity, projective family, Feller, tightness, cadlag, Markov
process, convergence, nonexplosion, Harris/Kolmogorov construction,
infinite-volume existence, thermodynamic limit, learning limit, runtime,
NodeMeta, umbrella, formal/scientific/capability, integration, or rung credit.

## Checks and verdict

Before publication, `lm-work-object-check` returned `PASS`, stage
`candidate_submitted`, clean merge state, exactly two objects, and sole blocker
`missing_review:software`; next role/action were
`software_reviewer`/`review_software`. Strict program checking passed with 31
claims, 20 packets, 1,770 events, 18 organs, and 535 Lean nodes.

The seals fail closed against actor/session or generation substitution; packet
injection, reorder, duplicate, truncation, mode or other-field drift; argv,
environment, receipt, stream, Candidate-inventory, or lineage transplant; Lean
source smuggling; and scientific-credit laundering.

Verdict: `PASS`, with `punches=[]`. The exact one-attempt Candidate is fit only
for a separate Decision over this creditless packet-path append.
