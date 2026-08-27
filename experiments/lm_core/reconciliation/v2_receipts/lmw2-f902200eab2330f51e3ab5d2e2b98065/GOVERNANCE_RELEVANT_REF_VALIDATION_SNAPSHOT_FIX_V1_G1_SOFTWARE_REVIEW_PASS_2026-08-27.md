# Governance Relevant-Ref Validation Snapshot Fix V1 — generation-1 independent software Review

**Verdict:** `PASS`

**Mode:** static source, Git-object, correction-edge, Candidate, and committed-receipt audit only.
I did not rerun the focused selectors, invoke a checker or validator, execute or inspect science,
recover a run, or touch `main`.

## Custody, correction authority, and exact surface

- Work: `lmw2-f902200eab2330f51e3ab5d2e2b98065`, generation `1`.
- WorkSpec:
  `81e0712b1b610fca6b910338a324c4e235fe131f1555cdef825fc5a78c8639ac`; its
  canonical object digest recomputes exactly.
- The generation-0 corrected Decision is
  `bb66776b8387fdd4106376723ccbda2c8334d7ec1e45adb6442033347345aa80`; its
  canonical object digest recomputes exactly. It denies generation 0 and authorizes exactly one
  generation-1 repair of `P1_REFLOG_FREE_RELEVANT_REF_ABA_UNDETECTED`. The generation-1 WorkSpec
  names that Decision, the exact predecessor WorkSpec, and one matching correction edge without
  widening source, execution, recovery, or credit authority.
- The prerequisite HEAD-ancestral census Decision is
  `eb039375e6b269569167e26a97f5c278a5d3df2455e42b9186af98785ee3cd39`, bound by
  the WorkSpec and ancestral to this Candidate.
- Candidate:
  `b5cb3a7513be606cb4904973784bfd0276ead375a9f51296e582664389e5e4f1`; its
  canonical object digest recomputes exactly.
- Candidate commit/tree:
  `c4559f409596e0f1a4e06b670ebe13d18793f1bc` /
  `1fe94b6639910e7834546586b493728492b3e18d`.
- Its sole parent is the clean authority commit/tree
  `054c12a2663ad0340213064154d450b8aad57f25` /
  `b68d02c516d812016a609bfed0577791746955b1`, exactly matching the Candidate
  seal.
- The valid Candidate publication commit/tree is
  `355af70c0909961bd611c004d3e05d21ca853b9a` /
  `ff77354e1e0e9daeb2f6eae5c35d7bea18ff112b`; it is the sole-parent child of the
  Candidate commit and adds only the named Candidate object.
- Producer custody closed cleanly at commit/tree
  `d30f9e0cd0a6eea04cc5ca2686bbea0d49ef3a3d` /
  `1596998bec6a9568fa57fc8e68aa493e54371166`, adding only its handoff event after
  the valid publication.
- Producer actor/session are `codex-retention-builder-v1-4` /
  `20260827T123958Z-codex-retention-builder-v1-4-04d32e84`; this reviewer actor and
  session are distinct.

The Candidate changes exactly the two authorized donor postimages and its generated generation-1
operational receipt:

| Path | Change | Mode | Git blob | SHA-256 | Bytes |
|---|---|---:|---|---|---:|
| `experiments/lm_core/command_center/work_objects.py` | modified | `100644` | `d4f3d465c16b478fa97323082cb18196f00df656` | `2786cdf23295edf49d6f15a8272d9f876d45c0b4b9a16d090ef5daa1ba832e0d` | 189,760 |
| `experiments/lm_core/tests/test_work_objects.py` | modified | `100644` | `0ec707be8fab5ee1d65e05fe8a7d5e4187abb77d` | `d7c5ac520eb0ee5e9918242d1af5e7b9e6d4f18ef828eb5db985c8c191d98daf` | 104,425 |
| `experiments/lm_core/reconciliation/v2_receipts/lmw2-f902200eab2330f51e3ab5d2e2b98065/QUALIFY_RELEVANT_REF_VALIDATION_SNAPSHOT_FIX_V1.g1.81e0712b1b610fca6b910338a324c4e235fe131f1555cdef825fc5a78c8639ac.operational.json` | added | `100644` | `167f54f4d30a0968d253fc71619066b302cf0714` | `7c321138846a0a12fcade9c31fa96c68e7ea402c643b570c6fe2889d0c470489` | 3,739 |

Both source blobs are byte-identical to donor
`28d7d7275287b336681848be11d71c01a7e91eb8` / tree
`f24b9177e6412b9b601b164c1aaa8680014cebd0`, against the WorkSpec-bound base
`350ea13750142988920ad1a61c1878e1d0a3a644` / tree
`a4cb6a3551aa623b54b3d7435429a3b596b8f076`. The Candidate parent carries the
same two base blobs. There is no rename, deletion, schema, publisher, router, qualification
machinery, science, result, or extra source change.

## The generation-0 hole is closed

Generation 0 accepted an absent or packed-only relevant ref even when neither its loose path nor
its reflog supplied a mutation witness. That allowed a reflog-free absent `-> T ->` absent or
packed-only `S -> T -> S` round trip to end with every leased observation unchanged.

Generation 1 makes the smallest coherent repair. `_capture_relevant_ref_lease` brackets the exact
live ref-value read with two storage captures, rejects in-flight storage drift, and now refuses the
ref unless at least one per-ref storage lease is a real file. Thus:

1. An absent ref with absent loose and reflog paths is rejected with
   `no backend-stable ABA witness`; `_run_git_query` has not yet executed its frozen authority
   command, and the ref is never admitted to `relevant_refs`.
2. A packed-only, no-reflog ref is rejected at the same bind point. A move/restore/repack cannot
   hide behind endpoint equality because the state is categorically inadmissible rather than
   treated as witnessed.
3. An accepted loose or reflog-backed ref retains its exact value and full mutation-sensitive file
   identity. The same capture is repeated at boundary validation, so ordinary endpoint drift and
   Git-mediated `S -> T -> S` ABA remain terminal.

The new hostiles exercise both formerly accepted states. Each injects the round trip inside the
value-capture seam, observes the fail-closed exception before the frozen query, verifies that the
ref was not admitted, and exits with the temporary view and `ContextVar` cleaned. The packed case
also proves the endpoint is restored, loose storage is pruned, and no reflog exists; its rejection
therefore depends on the new admission law rather than accidental endpoint drift.

## Relevance filtering and frozen authority remain intact

The repair does not reintroduce the old repository-wide lease. `_git_ref_snapshot_once` keeps all
captured names only to materialize a private immutable Git namespace; its initial relevant set
contains raw `HEAD` alone. `_remember_git_root` routes a resolved symbolic HEAD target through the
same witness-bearing `_bind_relevant_ref` path before the context yields. Explicit revision atoms
bind only their exact captured full names/aliases, recursively binding any symbolic target chain.
An unborn symbolic HEAD target is bound if a later authority query actually consumes `HEAD`; if it
has no witness it fails closed before that query. A captured but unqueried sibling ref never enters
the relevant lease set, so movement of an unrelated loose or packed ref cannot abort the boundary.

Every authority command still runs with the private captured `GIT_DIR`, and the persistent
`cat-file` worker receives the same frozen environment. The live repository is consulted only to
establish or recheck repository identity and mutation sensors; no validation answer falls back to
the live ref namespace. Cached queries therefore cannot mix pre- and post-movement answers.

Raw `HEAD` bytes and file identity remain continuously leased. Attached HEAD binds its current
target when it resolves, and explicit relevant symbolic refs recursively bind their targets.
Direct-to-symbolic, symbolic-to-direct, same-OID HEAD retargets, relevant target movement, ordinary
endpoint drift, and accepted-state ABA all remain fail-closed. Nested snapshots share the outer
state. Success, body failure, binding failure, worker failure, and terminal-unbound paths retain
complete cleanup of workers, query/validation/blob/ancestry caches, temporary views, directory
descriptors, and context bindings.

## Inherited object-history and publication gates

The previous HEAD-ancestral history repair is untouched. Singleton and batched addition/deletion
censuses remain rooted at frozen `HEAD`: a nonancestor delete/re-add scar is excluded, a
HEAD-lineage delete/re-add remains fatal, and a merged sibling introduction is attributed to its
original sole-parent commit rather than the merge. Stable JSON bytes, object self-digests,
sole-parent introduction, declared prepublication tree, exact blob equality, HEAD ancestry,
duplicate/deletion checks, Candidate clean seals, and no-replace publication remain unchanged.

## Committed qualification receipt

The 3,739-byte operational receipt is SHA-256
`7c321138846a0a12fcade9c31fa96c68e7ea402c643b570c6fe2889d0c470489`.
It binds the exact Work, generation-1 WorkSpec, authority commit/tree, producer actor/session,
command ID, base, donor, two transplanted paths, nine snapshot/ref selectors, two inherited
HEAD-census selectors, two cache roots, expected and actual environment SHA-256
`42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`,
stdout at 1,884 bytes / SHA-256
`34ad2d1c92e7376ec46b0a38ef0bf5908480571267dddbd2a9e2835c986f96f7`, stderr at
1,078 bytes / SHA-256
`e48d1a4185853da5d4cc4f3065c89f5772844af31d04c5569f1824b17db7cb7c`,
`command_outcome: passed`, `passed: true`, and exit code `0`. This Review authenticates that
immutable evidence without rerunning it.

## Verdict and ceiling

All attacked invariants resist. The specific generation-0 reflog-free ABA defect is closed by
refusing every relevant ref state that lacks a per-ref mutation witness; the fix does not restore
global unrelated-ref drift aborts or weaken frozen-query, HEAD/symbolic-target, cleanup,
HEAD-history, byte, ancestry, or publication gates.

`PASS` supports only the WorkSpec's credit-false rung-0 exact-byte engineering qualification and
protected activation of the two named source/test postimages, contingent on one independent
`COMPLETE` Decision. It grants no separate activation sequel, science, Nursery or Living Mind
claim, empirical or theorem result, retry, recovery, result publication, RNG/seed/corpus/result or
preserved-run access, lease, publication-fence, incident, recovery artifact, journal, architecture,
safety, promotion, capability, or other credit.
