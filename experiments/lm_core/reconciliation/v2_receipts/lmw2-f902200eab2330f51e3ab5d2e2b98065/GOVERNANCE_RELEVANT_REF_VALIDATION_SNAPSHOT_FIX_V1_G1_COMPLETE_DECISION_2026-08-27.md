# Governance Relevant-Ref Validation Snapshot Fix V1 — generation-1 COMPLETE Decision

**Disposition:** `complete`

**Credit:** `false`; exact-byte engineering qualification and protected activation only.

This one Decision jointly qualifies and protected-activates exactly two generation-1 postimages.
There is no activation sequel and no authority beyond the WorkSpec's rung-0 engineering ceiling.

## Exact causal closure

- Work: `lmw2-f902200eab2330f51e3ab5d2e2b98065`, generation `1`.
- WorkSpec:
  `81e0712b1b610fca6b910338a324c4e235fe131f1555cdef825fc5a78c8639ac`.
- Generation-0 corrected Decision:
  `bb66776b8387fdd4106376723ccbda2c8334d7ec1e45adb6442033347345aa80`.
  It denied generation 0 and authorized exactly the generation-1 repair now adjudicated.
- Candidate:
  `b5cb3a7513be606cb4904973784bfd0276ead375a9f51296e582664389e5e4f1`.
- Candidate commit/tree:
  `c4559f409596e0f1a4e06b670ebe13d18793f1bc` /
  `1fe94b6639910e7834546586b493728492b3e18d`.
- Candidate clean parent commit/tree:
  `054c12a2663ad0340213064154d450b8aad57f25` /
  `b68d02c516d812016a609bfed0577791746955b1`.
- Sole applicable SOFTWARE Review:
  `c37cea32145051820b14e39798047f60c9a635604cdb672ecf2eab65b2962712`, verdict
  `PASS`, with no punches.
- Review report:
  `experiments/lm_core/reconciliation/v2_receipts/lmw2-f902200eab2330f51e3ab5d2e2b98065/GOVERNANCE_RELEVANT_REF_VALIDATION_SNAPSHOT_FIX_V1_G1_SOFTWARE_REVIEW_PASS_2026-08-27.md`,
  9,607 bytes, SHA-256
  `9c69ff462d14bb914b8d6bea1b25d4f181a460bc8dbbb04df44af1a579e23932`.
- Integration and valid Review publication commit/tree:
  `212af5568ebd1e1c72bf6c6c0cd9867175920814` /
  `c124b6adc1f52d63c93f943925f2932dda61410c`.

The WorkSpec, Candidate, and Review recompute to their canonical digests. The WorkSpec binds the
generation-0 predecessor and corrected Decision, the prerequisite HEAD-ancestral census COMPLETE
Decision, the original question and dependency, and one matching generation-1 correction edge.
The Candidate is the sole-parent child of its clean seal, its valid publication adds only the named
Candidate object, and its exact donor surface is confined to two source/test postimages plus the
generation-bound operational receipt. Author, producer, reviewer, and Decision-maker custody
satisfy every required actor/session separation.

## The repaired invariant

Generation 0 left a small but fatal hole: an absent or packed-only relevant ref without a reflog
could perform endpoint-preserving ABA while its value, loose path, and reflog all returned to their
initial observations.

Generation 1 closes that hole at admission. `_capture_relevant_ref_lease` brackets the exact live
value read with storage captures, rejects in-flight storage drift, and admits the relevant ref only
when at least one per-ref loose-file or reflog-file lease is a real mutation witness. An absent ref
with neither witness and a packed-only no-reflog ref both fail closed before the frozen authority
query executes and before the ref enters the relevant lease set. An accepted loose or
reflog-backed ref retains its exact endpoint and full file identity through repeated boundary
capture, so ordinary drift and Git-mediated `S -> T -> S` remain terminal.

The two new focused hostiles exercise the formerly open cases directly. One drives an initially
absent, reflog-free relevant ref through absent `-> T ->` absent. The other drives a packed-only,
no-reflog ref through `S -> T -> S`, restores its endpoint, repacks/prunes loose storage, and proves
no reflog exists. Both observe fail-closed rejection before frozen query execution, prove the ref
was never admitted, and prove cleanup of the temporary view and context state. The sole Review
finds both attacks resisted.

## Preserved frozen-view and history guarantees

The repair does not resurrect repository-wide drift rejection. The captured ref namespace still
materializes a private immutable Git directory for frozen authority queries, including frozen
`--all` history, while the initial relevant set contains only raw `HEAD`. A direct or recursively
symbolic HEAD target and an explicitly queried full ref or alias bind through the same witnessed
path. A captured but unqueried sibling ref never enters boundary recapture; unrelated loose or
packed ref movement therefore remains irrelevant and cannot abort validation.

Authority commands and the persistent object reader remain directed at the private captured
`GIT_DIR` over the immutable object store. There is no live-ref fallback. Raw HEAD bytes and file
identity, direct/symbolic transitions, same-OID symbolic retargets, relevant symbolic-target drift,
ordinary relevant endpoint drift, and accepted-state ABA remain fail-closed. Nested snapshots
share the outer state, and success, body failure, bind failure, worker failure, and initially
unbound exits preserve complete worker, descriptor, cache, temporary-view, and `ContextVar`
cleanup.

The inherited HEAD-ancestral object census remains intact: nonancestor deletion/re-add scars are
irrelevant; every HEAD-lineage delete or delete/re-add is fatal; and merged sibling introductions
authenticate only at their original sole-parent commit. Stable JSON bytes, exact self-digests,
declared parent/tree, exact blobs, sole-parent introduction, HEAD ancestry, Candidate clean seals,
duplicate/deletion guards, and no-replace publication semantics are unchanged.

## Exact protected activation

This Decision grants only credit-false exact-byte qualification and protected activation of these
two regular mode-`100644` postimages from donor
`28d7d7275287b336681848be11d71c01a7e91eb8` / tree
`f24b9177e6412b9b601b164c1aaa8680014cebd0`, against WorkSpec-bound base
`350ea13750142988920ad1a61c1878e1d0a3a644` / tree
`a4cb6a3551aa623b54b3d7435429a3b596b8f076`:

1. `experiments/lm_core/command_center/work_objects.py` — SHA-256
   `2786cdf23295edf49d6f15a8272d9f876d45c0b4b9a16d090ef5daa1ba832e0d`, Git blob
   `d4f3d465c16b478fa97323082cb18196f00df656`, 189,760 bytes.
2. `experiments/lm_core/tests/test_work_objects.py` — SHA-256
   `d7c5ac520eb0ee5e9918242d1af5e7b9e6d4f18ef828eb5db985c8c191d98daf`, Git blob
   `0ec707be8fab5ee1d65e05fe8a7d5e4187abb77d`, 104,425 bytes.

The 3,739-byte focused operational receipt at SHA-256
`7c321138846a0a12fcade9c31fa96c68e7ea402c643b570c6fe2889d0c470489` remains immutable
evidence only. It records exit code `0`, `passed: true`, exact command/environment custody, nine
snapshot/ref selectors, two inherited HEAD-census selectors, stdout SHA-256
`34ad2d1c92e7376ec46b0a38ef0bf5908480571267dddbd2a9e2835c986f96f7`, and stderr SHA-256
`e48d1a4185853da5d4cc4f3065c89f5772844af31d04c5569f1824b17db7cb7c`.
It is not a third activated source postimage and grants no execution or result authority.

## Credit and authority ceiling

This COMPLETE disposition settles the bounded engineering question only: the frozen validation
view can ignore unrelated ref movement while remaining fail-closed for direct or symbolic HEAD
drift, explicitly queried relevant-ref drift, and relevant-ref ABA, because relevant refs without
a backend-stable per-ref witness are refused before authority is yielded.

No separate activation Work, activation sequel, generation 2, corrective successor, science or
scientific retry, RNG/seed/corpus/result or preserved-run access, execution, rerun, recovery,
RunReceipt or result publication, empirical or theorem result, lease, publication-fence mutation,
incident, recovery artifact, journal, Nursery, Living Mind, biological, architectural, safety,
promotion, capability, or other credit is authorized. `foundationctl`, schemas, routers,
publishers, qualification machinery, and every surface outside the two exact postimages remain
unchanged and receive no new authority from this Decision.

## Adjudication mode

This Decision authenticates committed authority objects, Git topology, exact bytes, the focused
receipt, and the independent Review statically. It runs no tests, checker, global validator,
science, RNG, recovery, or rerun. The repair is small, ugly, and alive: a ref without a trustworthy
scar does not get to whisper authority into the frozen warren.
