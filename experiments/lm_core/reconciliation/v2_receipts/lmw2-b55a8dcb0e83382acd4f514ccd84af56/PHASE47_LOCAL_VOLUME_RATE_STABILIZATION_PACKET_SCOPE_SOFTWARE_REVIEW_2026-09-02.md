# Phase47 local-volume rate-stabilization packet scope — software Review

Verdict: `PASS`

Punches: `[]`

Review kind: `software`

Reviewer: `fresh-lm-core-software-referee` / `software_reviewer`

Reviewer session: `20260902T042258Z-fresh-lm-core-software-referee-d7fe0917`

This is a fresh static custody review in an isolated clean worktree rooted at
the producer's final tip. I authenticated committed Git objects, canonical
JSON, hashes, modes, topology, roles, and claim boundaries. I did not rerun the
registered packet-mutating command; inspect, create, or change Lean source;
invoke Lean, Lake, a build, or render; publish a Decision; or move `main`.

## Exact authority and separation

- Work: `lmw2-b55a8dcb0e83382acd4f514ccd84af56`.
- WorkSpec: `b63a76711754d1850bf900eb73c1f8ef8309f95984d9bcdb2267bcb5bba58ba2`.
  Its canonical object digest recomputes exactly. The file is 8,190 bytes,
  Git blob `c9182ff8dfeb2f2a3a3dc0d19502a8c7ca76260e`, and raw SHA-256
  `2c2f3123e87c5151942ffbc4d3f107976f0155458c1c2dbf7e608b537f40b386`.
- Candidate: `149983061dacd895eb29321851df10ce1fb55c28a10e22fb1c46a0840a36fa8b`.
  Its canonical object digest recomputes exactly. The file is 3,456 bytes,
  Git blob `d931396eb1887ec0443043b5c358e6eb90d42a81`, and raw SHA-256
  `63f3624b86232b61da9f7c5d93b45c9771967626018ca6498ebc041d23dcc731`.
- Author: `codex-retention-sensitivity-v12-author` /
  `20260902T034757Z-codex-retention-sensitivity-v12-author-eb05d1df`.
- Producer: `codex-retention-builder-v1-4` /
  `20260902T040901Z-codex-retention-builder-v1-4-ba487593`.

The reviewer actor and session are distinct from both author and producer.
`LM-CORE-RIG` assigns `built_rig_referee` to the reviewer actor. The WorkSpec
permits `software_reviewer`, requires author/reviewer and producer/reviewer
separation, uses the engineering gate at generation zero, has no dependencies,
requires exactly one software Review, and requires neither an immutable
RunReceipt nor a separate executor. Before publication, the software-review
budget reported `allowed=True`, zero used, and two remaining.

## Exact packet append

The Candidate-parent packet at commit
`81a41b0d10563d22414f5f01f79a60392933c41a` / tree
`c538121dd57da4c00f3091fe6f92a4ebcd5991a6` is canonical stable JSON with:

- mode `100644`;
- Git blob `a5ea6c4185568bc84fdf71c1d3f416088e6c7960`;
- 10,145 bytes;
- SHA-256 `e16ee666189a89625d730143c3390c4a19127b2cc303ee8caa7213e38e131420`;
  and
- 101 unique `write_scope` entries.

The Candidate postimage at commit
`8a60d6e16fbd878bad9934b2fc4b4a73381852b7` / tree
`d7f0e399fe7438acb8d3c42cf7c8fbb9ba592451` is canonical stable JSON with:

- mode `100644`;
- Git blob `596bfa529b605237c604de8e486d6207733e33b0`;
- 10,256 bytes;
- SHA-256 `b172bdbd7a204475d7a237f9b4408b385d8007d68da40a55c8c21e429bcbca16`;
  and
- 102 unique `write_scope` entries.

The first 101 entries are byte-order preserved. The sole appended entry is the
literal terminal path
`Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcessLocalVolumeRateStabilization.lean`,
once, immediately after
`Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcessLocalSelectedStarTraceContinuousTime.lean`.
Every non-`write_scope` JSON field is equal, `role_write_scope` remains absent,
and reconstructing the prescribed tail replacement yields the exact postimage.
Injection, reordering, duplication, truncation, mode drift, or other-field
mutation therefore breaks the sealed byte, SHA-256, Git-blob, or predicate
binding.

## Sole command receipt and Candidate inventory

The WorkSpec registers one command only:
`AMEND_LOCAL_VOLUME_RATE_STABILIZATION_SCOPE`. The Foundation stable-JSON
SHA-256 of its exact argv recomputes as
`33716126cb5f83e55549b3b76dccfccf70436192fdc5a992ad87c7c3e9d41c08`;
the expected and actual environment maps both recompute to
`42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`.

The sole committed focused receipt is
`AMEND_LOCAL_VOLUME_RATE_STABILIZATION_SCOPE.g0.b63a76711754d1850bf900eb73c1f8ef8309f95984d9bcdb2267bcb5bba58ba2.operational.json`.
It is canonical stable JSON, mode `100644`, 5,177 bytes, Git blob
`b054f7b3df428bd72b53bd5fdaa6492fa969b151`, and SHA-256
`f8ab17f684204afb6ff619b5080bac0e6d837a78bff1ff7f96fdb891e96a7c46`.
It binds the exact Work, WorkSpec, authority commit/tree, command argv,
environment, and producer actor/session. It records one passed attempt, exit
zero, empty stderr, and a 484-byte deterministic success line with SHA-256
`e8a783d0745534454b708a43547e5163390ecbb96063d3db22c9b9aa0733e81a`.
I independently reconstructed that line from the registered command and packet
postimage without executing the command.

The Candidate has one focused-receipt row and exactly two sorted changed paths:
the added receipt and modified packet. Its two-row inventory exactly matches
the Candidate tree for change kind, mode, Git blob, bytes, and SHA-256. Its
clean-main seal binds the exact parent above, its sole predecessor is the exact
WorkSpec, and its producer identity matches the receipt.

## One-attempt linear custody

The producer closure is linear and sole-parent:

1. `8a60d6e16fbd878bad9934b2fc4b4a73381852b7` has sole parent
   `81a41b0d10563d22414f5f01f79a60392933c41a` and changes only the packet and
   focused receipt.
2. `6239a467e33b55a67bdaad68e3744a3121113897` has sole parent `8a60d6e1...`
   and adds only the immutable Candidate object.
3. Producer tip `1bc11e59c7bb59ed64adf2a51086bf9815aeb342` / tree
   `e2e686cd280f33e400d9e1baa05d5dd47b0bd50d` has sole parent `6239a467...`
   and adds only the completed producer handoff event.

At that tip, the Work namespace contains exactly one WorkSpec and one Candidate:
there is no competing Candidate, Review, Decision, RunReceipt, correction, or
supersession. The receipt root contains exactly the single operational receipt.

## Source absence and claim ceiling

The newly authorized Lean path is absent from the filesystem and from Git at
the Candidate parent, Candidate commit, Candidate-publication commit, and
producer tip. No Candidate delta path ends in `.lean`. The evidence therefore
authorizes a packet path name only; it contains no source bytes or build,
elaboration, theorem, import, NodeMeta, umbrella, or formal result.

The registered claim is creditless and capped at rung 0. This PASS grants no
selector or selector-existence result; guard-locality; local-rate,
rate-stabilization, or volume-uniform-rate conclusion; generator; PMF; kernel;
cadlag; Feller; tightness; Markov or strong-Markov structure; process;
projectivity; convergence; nonexplosion or uniform nonexplosion;
infinite-volume existence; thermodynamic limit; runtime; scientific or
empirical evidence; capability; integration; or architecture-rung credit.

## Control-plane checks and attacks

Before this Review, `lm-work-object-check` returned `PASS`, stage
`candidate_submitted`, clean merge state, exactly two objects, and the sole
blocker `missing_review:software`; next role/action were
`software_reviewer`/`review_software`. Strict program checking passed with 31
claims, 20 packets, 1,756 events, 18 organs, and 535 Lean nodes.

The authenticated seals resist actor/session or generation substitution;
packet injection, reorder, duplicate, truncation, and other-field drift;
command argv, environment, receipt, or stream substitution; Candidate seal or
inventory transplant; sole-parent lineage transplant; Lean-source smuggling;
and claim or credit laundering.

## Verdict

`PASS`, with `punches=[]`. The exact one-attempt Candidate is fit only for a
separate Decision over the creditless 101-to-102 packet-scope append. This
Review does not authorize any Lean source or scientific/formal conclusion.
