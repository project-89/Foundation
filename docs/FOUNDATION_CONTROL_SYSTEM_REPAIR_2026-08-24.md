# Foundation control-system repair — 2026-08-24

## Executive state

The EP V4 scientific computation completed successfully once. The official scientific
family verdict is **NEGATIVE**, with a strong positive centered-EP `E` subresult and no
global, learned-adjoint, generalization, or capability credit. Publication reached the
immutable prepared and evidence-committed journals, but not a RunReceipt or terminal
Decision. Scientific credit therefore remains false.

The overnight expedition exposed real control-plane defects rather than scientific
failures. This repair tranche removes the worst latency and self-hosting traps, preserves
the completed corpus outside Git, and prevents another bulk corpus from entering ordinary
Git history before an external-archive publication path exists.

## Repaired in this tranche

- Replaced per-object Git introduction validation with one bounded history/ancestry
  census and batched tree/blob reads. All deletion, sole-parent, parent-tree, HEAD
  ancestry, and exact-byte checks remain.
- Replaced publisher `revision:path` lookup per corpus file with one exact tree census
  and one streaming hash per unique blob OID.
- Changed activation from “implementation frozen forever at cutover bytes” to
  “historical cutover bytes remain proved; current implementation must be one regular
  blob exactly equal to current Git HEAD.” Dirty or untracked control code still fails.
- Made `foundationctl` and the scientific publisher import the same package
  `work_objects` module instance.
- Added a per-process activation-certificate cache; repeated routing stages no longer
  replay the same closure.
- Fixed explicit scheduling so unselected candidates cannot consume hypothetical
  capacity before the operator's selected Work. Real active occupancy, group limits,
  resource limits, dependencies, and live grandfather claims still block.
- Added a hard 900-second maximum for publish/recover CLI phases.
- Added closed EP V4 successor-adapter routing and kept the base protocol seal honest.
- Fixed the claim-ceiling projection: terminal science compares against the frozen
  scientific `{maximum, forbidden}` layer, while the engineering wrapper remains a
  separate permission layer.
- Preserved empty underlying exceptions by recording their exception class.
- Raised validation ceilings enough to inspect the sealed 189k corpus, but added a
  separate Git-ingestion boundary: more than 10,000 files or 2 GiB must use a verified
  external content-addressed archive. Git is the authority ledger, not the warehouse.
- Added a deterministic external artifact-store primitive: sorted tar entries,
  normalized metadata, single-threaded Zstandard, compressed and uncompressed hashes,
  corpus Merkle binding, idempotent content addressing, 15-minute hard ceiling, and
  corruption/custody tests.
- Fixed the five stale regression failures: generated views, intake census, successor
  WorkSpec/manifest binding, and the activation-inert CLI test.

## Measured state

| Check | Before | After |
|---|---:|---:|
| `lm-schedule --json` | exceeded 120 s | 35–53 s end to end |
| authority-object load and Git validation | dominated the timeout | about 5–10 s for 453 objects |
| scheduler core after module load | unknown/unbounded | about 23 s including activation, projection, and plan |
| strict program check | about 16 s | about 16 s, PASS |
| known-red regression matrix | 5 failures/errors | 0 failures |
| publisher/work/scheduler focused matrix | — | 90 PASS in 68 s |
| executor/intake/Hermes/trusted-executor matrix | — | 73 PASS in 20 s |

The remaining 35–53 second scheduler cost is mostly the legacy compatibility strict
replay. It is no longer dangerous, but it should become one indexed compatibility
snapshot rather than a full program replay on every schedule request.

## EP V4 storage cleanup

The exact isolated evidence commit was
`f80e932bfb669be3c0d2b34504547b53dd52a963` / tree
`ead7ca713604253576a3730aed0372c0a203e128`.

The corpus is preserved at:

`/Users/parzival/FoundationArtifacts/ep-v4-scientific-009-20260824/`

The deterministic compressed archive is 9,744,123,236 bytes with SHA-256
`ee8c45fe88cc23e78b24f24a7fd9d9ca0ce79962db69c4f92a0b5163c7841c76`.
Its decompressed tar SHA-256 is
`4cd746c098bac3c95f6cc7136fe4c06471e72873b5de819556dc77b1be7ba1fa`.
The archive frame, fresh tar reconstruction, 189,036-entry census, and copied run
metadata were verified before deletion.

The isolated 11 GiB worktree and sole branch ref were removed. A 189,052-object unique
OID/path census proved zero intersection with live refs. Only those exact loose objects
were deleted after a reachable-only repack; no broad prune was used. Git connectivity
passes. The object store fell from roughly 9.18 GiB packed plus the worktree payload to
about 65 MiB, and filesystem free space rose to roughly 34 GiB. The immutable cleanup
receipt is `cleanup-receipt.json` in the archive directory.

The archive currently has one local copy. An external SSD or remote mirror is still
required for two-copy scientific preservation.

## Scientific result, compactly

- Governed execution: PASS, exit 0, seed rows consumed: 28,824, hostile mutants: 36.
- Official family token: **NEGATIVE**.
- Centered-EP `E`: forward 0.9817, reverse 0.9733; all 24 positive; all six destructive
  comparisons pass; covariance exact.
- `H`: forward 0.2008, reverse 0.2017; all six controls fail at chance.
- Learned-adjoint witnesses: 0/24 in both families.
- Interpretation: the supplied reciprocal two-slot toy strongly carries the centered
  `E` association under the frozen protocol, but does not support the stronger global,
  adjoint, or generalized mechanism claims.

## Still open — do not pretend otherwise

1. Wire the new deterministic external artifact store into the compact
   external-archive → RunReceipt cutover. The publisher now refuses another large Git
   ingestion, but cannot yet finish a large-corpus RunReceipt directly from the archive.
2. Reconcile EP scientific009 from `00-prepared` + `10-evidence-committed` into a compact
   credit-false RunReceipt without re-running science or reintroducing the 189k Git tree.
3. Replace the scheduler's full legacy compatibility replay with a content-addressed,
   incrementally refreshed compatibility index.
4. Add a true tiny end-to-end harness test: register → reviews → execute → publish →
   injected failure at each journal boundary → recover once → immutable RunReceipt →
   result Review.
5. Add deterministic packed-artifact tests for many tiny files and a few huge files,
   archive mirroring, eviction, restore, and corruption detection.
6. Emit a human-readable experiment journal beside every machine receipt.
7. Mirror the EP archive to a second physical or remote store.

The governing rule is now explicit: **determinism makes a result independently
reproducible; immutable external storage makes the historical result auditable.**
