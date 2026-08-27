# Governance Relevant-Ref Validation Snapshot Fix V1 — independent software Review

**Verdict:** `FATAL`

**Mode:** static source, Git-object, Candidate, and committed-receipt audit only. I did not rerun
the focused selectors, invoke a checker or validator, execute or inspect science, recover a run, or
touch `main`.

## Custody and exact surface

- Work: `lmw2-f902200eab2330f51e3ab5d2e2b98065`.
- WorkSpec: `3a17564faae725fcbc9b463999093a51b14e7f4c9c236ec83f41e326816497b5`; its
  canonical object digest recomputes exactly. It grants only credit-false rung-0 engineering
  qualification and protected activation of two exact source postimages.
- Candidate: `18c8f836365ca86ff4c90e8b3ee678ecbaf5a7510246106b3a12dc6baaa77074`; its
  canonical object digest recomputes exactly.
- Candidate commit/tree:
  `9a6b48c31340c925ef6cb303e3fb4e51a0afbfce` /
  `42a1ae0f5936776b5fcc2b71c26b932d0f939a04`.
- Its sole parent is the clean authority commit/tree
  `7bda1643a256fe2ea8af48b5750390a5c317c65e` /
  `5caf42723704183ffbe616afaf8cdee7ab159900`, exactly matching the Candidate seal.
- The valid Candidate publication commit/tree is
  `a95f891dfa0ae4f0157a10f1d0b951912ce41903` /
  `b0f761a0b8d7177e016aaf72fd567003afc9b028`; it is the sole-parent child of the
  Candidate commit and adds only the named Candidate object.
- Producer custody closed cleanly at commit/tree
  `1469c633b0e00ad16668878f639b385dcc645648` /
  `07444c9c92fb6c4b6a0ed57c2bd1e41c2d4f20fe`, adding only its handoff event after
  the valid publication.
- Producer actor/session are `codex-retention-builder-v1-4` /
  `20260827T120337Z-codex-retention-builder-v1-4-2142bec4`; this reviewer actor and
  session are distinct.

The Candidate changes exactly the two authorized donor postimages and its generated operational
receipt:

| Path | Change | Mode | Git blob | SHA-256 | Bytes |
|---|---|---:|---|---|---:|
| `experiments/lm_core/command_center/work_objects.py` | modified | `100644` | `40dc25ec5a4ce9c807fb2d08fd08218e97cabca3` | `4db91d4b15d5b7e5c44acf6d2008e86c521a7453f69dc15dffdf8e72477ae184` | 189,708 |
| `experiments/lm_core/tests/test_work_objects.py` | modified | `100644` | `6b85201992e2be24689adc7b5375eeee08977e2b` | `2021cc401b8e531bff165ebdbdc5a68bc30a025f6b2692dc88d71c0ab8f89f22` | 97,348 |
| `experiments/lm_core/reconciliation/v2_receipts/lmw2-f902200eab2330f51e3ab5d2e2b98065/QUALIFY_RELEVANT_REF_VALIDATION_SNAPSHOT_FIX_V1.g0.3a17564faae725fcbc9b463999093a51b14e7f4c9c236ec83f41e326816497b5.operational.json` | added | `100644` | `9200f7379ae891ff51038b2c9e7f02efd7d8e05d` | `20cf256a62ebe28271300e5ade28272eebd4ea15938d28e54219f61b3984962f` | 3,436 |

Both source blobs are byte-identical to donor
`cd65aa6b00fe7f05c9e53a47c5fa5dae56a3ee85` / tree
`a452dd83d4239e3de2132653270a08c009b1aef9`, against the WorkSpec-bound base
`98438ba07c26451a8fd40abc0a144f8c222ef73f` / tree
`0a3d6246d4fad78a386376f6a3f9ca557a336e07`. The Candidate parent carries the same
two base blobs. There is no rename, deletion, schema, publisher, router, science, result, or extra
source change.

## What resists

The central speed repair is narrow and mechanically coherent. `_git_ref_snapshot_once` still
materializes the captured namespace into a private Git directory backed only by the immutable
object store. Authority queries use that private `GIT_DIR`; there is no live-ref fallback. Moving
an unrelated branch after capture cannot change frozen query results and is no longer compared at
the validation boundary.

`HEAD` itself is always leased by file identity and exact raw bytes. An attached HEAD also leases
its symbolic target, while `_bind_relevant_ref` recursively leases captured symbolic-ref targets.
Ordinary endpoint drift of those refs is rejected. Direct-to-symbolic, symbolic-to-direct, and
same-OID symbolic retargets change the HEAD lease and are rejected. Nested snapshots share the
outer state; persistent object readers, query/validation/blob/ancestry caches, temporary Git views,
and terminal-unbound directory descriptors retain complete success/failure cleanup.

The previous HEAD-ancestral object-history repair is not weakened. Addition, deletion, and parent
graph censuses remain rooted at frozen `HEAD`; a nonancestor side-scar deletion is excluded, a
HEAD-lineage delete/re-add remains fatal, and a merged sibling introduction resolves at its
original sole-parent commit. Stable bytes, declared parent/tree, exact blob equality, ancestry,
and no-replace publication checks remain intact.

## Fatal exploit: relevant ref ABA can leave no leased trace

The WorkSpec asks whether every relevant-ref ABA remains fail-closed and explicitly claims that
exact values plus loose-ref and reflog identities reject `S -> T -> S`. The implementation does
not establish that invariant.

`_git_ref_storage_lease` captures only two per-ref paths: the loose ref file and its reflog. It
does not capture `packed-refs`, a reftable, or any other backing store. `_capture_relevant_ref_lease`
then combines those two identities with the current resolved value. The boundary merely repeats
the same capture and compares the tuples.

A relevant ref can therefore have no leased mutation witness:

1. The frozen namespace contains no `refs/tags/probe`, and an explicit authority query binds that
   absent full ref. Its frozen value, live value, loose file, and reflog are all absent.
2. During the snapshot, another writer creates `refs/tags/probe` at `T` and deletes it again.
   With the normal files backend, tag reflogs need not exist; the loose file is absent again after
   deletion.
3. At the boundary, `_git_exact_ref_value` again returns absent and both storage leases again read
   `("absent",)`. `_validate_relevant_git_refs` therefore accepts the snapshot despite the complete
   absent-to-`T`-to-absent ABA.

An existing packed ref with no reflog has the same defect: move it through `T`, restore `S`, and
repack/prune so the loose path is absent again. The changed `packed-refs` identity is not leased;
the exact endpoint and both leased per-ref paths equal their starting values.

This is not a live-query mixing bug—the frozen view remains coherent. It is a direct counterexample
to the stronger, expressly authorized mutation-sensitive ABA claim. The named hostile covers a
branch with a reflog, where appended reflog bytes happen to expose the ABA; it does not cover an
absent, packed-only, tag, bare-repository, or otherwise reflog-free relevant ref. No WorkSpec
constraint limits relevant refs to an existing loose branch with a durable reflog.

The repair must either install a mutation witness for every accepted relevant-ref storage state or
fail closed when no per-ref ABA witness exists. A focused hostile must bind a reflog-free absent or
packed relevant ref, perform the round trip, and require terminal rejection. Activation of the
current postimages is forbidden.

## Committed qualification receipt and capacity scar

The 3,436-byte committed operational receipt is SHA-256
`20cf256a62ebe28271300e5ade28272eebd4ea15938d28e54219f61b3984962f`. It binds the exact
Work, generation-0 WorkSpec, authority commit/tree, producer actor/session, command ID, base,
donor, two transplanted paths, nine named selectors, two cache roots, expected and actual
environment SHA-256 `42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`,
stdout at 1,610 bytes / SHA-256
`7a587efd3c75d094ad5ab8d4a9c0eb15ce1614d458b38dccd4f5366885055a30`, stderr at
882 bytes / SHA-256 `1ee612bc28319e78fbed82ef1c4ea6b6e68b25aead663f99ce070b950abd1792`,
`command_outcome: passed`, `passed: true`, and exit code `0`. This Review authenticates that
immutable evidence without rerunning it; the missing hostile explains why the passing receipt
does not settle the fatal counterexample.

The earlier 5-GiB pre-custody capacity refusal did not enter command custody, publish a competing
Candidate, or alter this receipt. It is a non-command capacity scar, not a failed execution or a
basis for rerun/recovery semantics.

## Verdict and ceiling

The unrelated-ref speed repair, frozen namespace, relevant endpoint drift, HEAD identity,
symbolic-target, cleanup, terminal-unbound, and inherited HEAD-census attacks resist. Relevant-ref
ABA does not. That exploited P1 punch is dispositive against the WorkSpec question and exact claim.

This `FATAL` grants no qualification, activation, credit, sequel, science or Nursery claim,
empirical or theorem result, capability or safety claim, retry, recovery, result publication,
lease, publication-fence, incident, recovery-artifact, or journal authority. A causally new
corrected generation is required.
