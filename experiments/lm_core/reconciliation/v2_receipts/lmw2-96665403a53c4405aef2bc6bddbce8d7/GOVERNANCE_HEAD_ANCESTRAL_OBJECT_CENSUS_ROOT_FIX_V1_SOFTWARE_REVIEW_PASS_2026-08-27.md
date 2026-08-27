# Governance HEAD-Ancestral Object Census Root Fix V1 — independent software Review

**Verdict:** `PASS`

**Mode:** static source, Git-object, Candidate, and committed-receipt audit only. I did not rerun
the focused selectors, invoke a checker or validator, execute or inspect science, recover a run, or
touch `main`.

## Custody and exact surface

- Work: `lmw2-96665403a53c4405aef2bc6bddbce8d7`.
- WorkSpec: `b1506337d814aefbdd9ef118d1342686af9c6026caf4cd07f36ef0a436217aad`; its
  canonical object digest recomputes exactly. It grants only credit-false engineering
  qualification and protected activation of two exact source postimages.
- Candidate: `ad43e85e55cc5d3770b76003f0da4860028492d2e1e3a61a7d0ba7060a718b69`; its
  canonical object digest recomputes exactly.
- Candidate commit/tree:
  `bb1d7b98a8c63c39a9c26a6a7c0737dec7027f86` /
  `58bd7453ed986fd38ac754f1de9c5f5d88c6860f`.
- Its sole parent is the clean authority commit/tree
  `ff7c7cb1538dc3f6e991bcdaebe73550b00a060e` /
  `04e499643bd44d1ae3c853445c9e7220cd603daf`, exactly matching the Candidate seal.
- Candidate publication commit/tree:
  `04b58a46aa714a7e14a42021638f7b2578971126` /
  `7328f46732abb6c2b14668a7a73469b519d6e03a`; it is the sole-parent child of the
  Candidate commit and adds only the named Candidate object.
- Producer custody closed cleanly at commit/tree
  `d58f381f189e5cafe350b5e6283e28e739452090` /
  `4a09860e481993048c659da869e8b8bf9bbecd2a`, adding only its handoff event after
  publication.
- Producer actor/session are `codex-retention-builder-v1-4` /
  `20260827T113844Z-codex-retention-builder-v1-4-81f6c97c`; this reviewer actor and
  session are distinct.

The Candidate changes exactly the two authorized donor postimages and its generated operational
receipt:

| Path | Change | Mode | Git blob | SHA-256 | Bytes |
|---|---|---:|---|---|---:|
| `experiments/lm_core/command_center/work_objects.py` | modified | `100644` | `3ed2d3685d580cfc2cd554b4aa2f124d19505039` | `21d56e209880ee6aff58bb567c785eab433369b86f388732a14cee79be968d1c` | 179,017 |
| `experiments/lm_core/tests/test_work_objects.py` | modified | `100644` | `cb7bad93580b64c8832e429c310a03f0d943e7f9` | `459154a4bceb7e876f2478d0c508498ba7e025c04f40ee0c74c5e6f5c66a8cba` | 92,556 |
| `experiments/lm_core/reconciliation/v2_receipts/lmw2-96665403a53c4405aef2bc6bddbce8d7/QUALIFY_HEAD_ANCESTRAL_OBJECT_CENSUS_ROOT_FIX_V1.g0.b1506337d814aefbdd9ef118d1342686af9c6026caf4cd07f36ef0a436217aad.operational.json` | added | `100644` | `dc8fbf5c235119068930f437dccf00dda8c1f284` | `4c768c09b5646e93908b0129727c66218e8272abfd77cd2827946b05c60c5ef1` | 2,555 |

Both source blobs are byte-identical to donor
`9973b17923efd45545aead5a7d285c6a48c80ed5` / tree
`ec6e9cc45b5f9f2b120999ccea9d7061f7aa550e`, against the WorkSpec-bound base
`55b51078acb8d64c79cea026edf4909d1e792b53` / tree
`75c89c8270c2971c3e4a56ea1bbf1556d83b33e7`. There is no rename, deletion, schema,
publisher, router, science, result, or extra source change.

## Static mechanism attack

The production delta is four narrow revision-set substitutions:

1. `_path_introductions` walks `git log HEAD --full-history` instead of `--all`.
2. the singleton deletion census walks `git log HEAD --full-history` instead of `--all`;
3. the batched addition/deletion census walks `git log HEAD --full-history` instead of `--all`;
4. the cached parent graph walks `git rev-list --parents HEAD` instead of `--all HEAD`.

This makes the immutable-object history predicate match the authoritative Candidate graph. A
delete/re-add retained only by a nonancestor side ref is not reachable from `HEAD`, so neither the
singleton nor batched census treats that discarded scar as Candidate history. The added hostile
constructs that exact side scar and requires both validators to return only the original
HEAD-ancestral introduction.

The change does not launder a scar once it enters the authoritative graph. Every deletion in
`HEAD` ancestry remains visible to the `--full-history --diff-filter=D` walk and triggers the same
terminal `deletion/re-add history` error before introduction acceptance. The same hostile then
performs a delete and re-add on the `HEAD` lineage and requires both singleton and batch paths to
fail closed.

A legitimate object first introduced on a sibling branch remains authentic after that sibling is
merged: `git log HEAD --full-history --diff-filter=A` reaches the original sibling commit. The
new hostile advances main independently, merges the sibling, and requires both validators to name
the original introduction—not the merge commit.

The existing binding checks retain their exact implementation. Every discovered introduction must
still be a sole-parent child of the declared prepublication commit; that parent's tree must equal
the declared prepublication tree; the introduced blob must equal Foundation stable-JSON bytes;
and the introduction must be in `HEAD` ancestry. The batched path retains the same duplicate-path,
deletion, parent-list, tree-kind/tree-OID, byte, and ancestry checks. Along a HEAD lineage, a second
addition necessarily carries the still-terminal deletion scar. No-replace publication, stable-byte
parsing and sealing, no-follow reads, Candidate parent/tree sealing, and activation checks are
outside the four-line production delta and remain byte-exact.

The frozen Git-view gate also remains intact. `HEAD` is resolved inside the private immutable query
view captured by `git_validation_snapshot`; the parent graph is now the graph reachable from that
frozen `HEAD`. Existing fallback ancestry checks still execute through the same frozen view. The
only test adjustment changes the expected cached command from
`git rev-list --parents --all HEAD` to `git rev-list --parents HEAD`; the ABA query-deduplication,
symbolic-HEAD identity, ref-drift rejection, worker cleanup, and no-live-fallback assertions are
otherwise untouched.

## Committed qualification receipt

The 2,555-byte committed operational receipt is SHA-256
`4c768c09b5646e93908b0129727c66218e8272abfd77cd2827946b05c60c5ef1`. It binds:

- the exact Work, generation-0 WorkSpec, authority commit/tree, producer actor/session, command ID,
  base, donor, two transplanted paths, three named unittest selectors, and two cache roots;
- expected and actual environment SHA-256
  `42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`;
- captured stdout at 813 bytes / SHA-256
  `4e7830365c76e8a28cb910abdd9679e42988ef33794b47916549464653d9b0dc` and stderr at
  294 bytes / SHA-256
  `e1cc1f8bd9caee7a238b9d7790cd81c0cf406e8c3b433348c34c1fead5fbc8bb`;
- `command_outcome: passed`, `passed: true`, and exit code `0`.

This Review authenticates that immutable evidence without rerunning it.

## Verdict and ceiling

All named attacks resist: off-HEAD scars are excluded, HEAD-ancestral deletion/re-add remains
fatal, merged-sibling provenance resolves to the original introduction, and byte, sole-parent,
tree, no-replace, ancestry, and frozen-view gates are not weakened. There are no punches.

This PASS supports only the WorkSpec's rung-0 exact-byte engineering qualification and protected
activation of the two named postimages, contingent on one independent COMPLETE Decision. It grants
no activation sequel, science or Nursery credit, empirical or theorem result, capability or safety
claim, seed/corpus/result access or reinterpretation, retry, result publication or recovery, lease,
publication-fence, incident, recovery-artifact, or journal authority.
