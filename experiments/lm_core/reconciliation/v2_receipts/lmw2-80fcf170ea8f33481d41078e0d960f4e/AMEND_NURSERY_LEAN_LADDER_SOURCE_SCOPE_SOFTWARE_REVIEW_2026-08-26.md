# Software Review: Nursery Lean-ladder packet scope

Verdict: **PASS**

Target Candidate: `b4dd5095b3bf36918eb90929590077d3b3a94c9078cfb1afa2867d9aa3deabd8`

WorkSpec: `26fd92fcf7a2b377694d7071b0333e4ce0d7776735729a26b891bd7826f86708`

Candidate commit/tree: `a72bf277f72352feca5a29e1e1965ec12458409a` / `6a3e789987993ddadfaea2b7bb9d502aff63fab3`

Producer branch final tip/tree: `b1a1675c61a0c9f692619bc6afb3b4510d32ce2a` / `fd726e4faaa5a7f7145145c36af81bca60fc0061`

## Independent findings

The Candidate is the sole-parent child of clean authority commit `a85dfcb4b3bdbc67964b429ce5cacbd74dd7f356` (tree `f8e1a8612d00cb5aa7c36bc4f4104bb300ae6242`). Its Candidate delta contains exactly two paths: the focused operational receipt and `program/packets/LM-CORE-RIG.json`. Candidate publication adds only the content-addressed Candidate object; execution close adds only its handoff event. The producer worktree is clean at the closed tip.

The packet preimage is exactly 9,274 bytes, SHA-256 `f91deb89a1845a55564a4b0ddfe4126d333c697d162707c7087264c985ad9230`, Git blob `5c3974a6f1adb18f13566c3bf2e1cb7e3fc0e558`. The postimage is exactly 9,840 bytes, SHA-256 `41976a891ada5e7d4fe1dee91db81340396a3c38c07643c3d5a26a10ff909820`, Git blob `8b901376d63841cb572a2fe1024f4a7c8145cb75`.

An independent byte and parsed-object comparison found `write_scope` to be the sole changed packet field. Its original 88 unique entries are preserved as an exact prefix. The postimage has 97 unique entries, with exactly these nine new tail entries, once each and in the registered order:

1. `Foundation/Rung0_Substrate/SupportedStationarityGeometry.lean`
2. `Foundation/Rung0_Substrate/SupportedKuramotoStationarity.lean`
3. `Foundation/Rung0_Substrate/EstimatorDescentMargin.lean`
4. `Foundation/Rung0_Substrate/MultiwellPhaseMemory.lean`
5. `Foundation/Rung0_Substrate/MultiwellPhaseMemoryCurvature.lean`
6. `Foundation/Rung0_Substrate/StrongPLMBasin.lean`
7. `Foundation/Rung0_Substrate/CueWithdrawalRecall.lean`
8. `Foundation/Rung0_Substrate/MassWeightedModeMap.lean`
9. `Foundation/Rung0_Substrate/KuramotoTopologyTransport.lean`

`role_write_scope` remains absent. Every other packet field and its stable-JSON ordering are invariant.

The two-entry Candidate inventory exactly covers the receipt and packet delta and independently matches each path's mode, bytes, SHA-256, and Git blob. The focused receipt is 3,881 bytes with SHA-256 `84e935579be8cbc97a5602adb4a47a890e8ce66d54582ceedb8b26fc398805f9`. It binds the registered argv and environment, authority commit/tree, WorkSpec, producer identity, exit code 0, empty stderr, and the 215-byte stdout SHA-256 `200413f37204025ae39e35200fafe01bc1159b8b03df5f42fc2850985cfbec23`.

One optional affected-object check was invoked exactly once. It emitted no output within 15 seconds and was interrupted under the review's hard wall, with no retry. This is retained as an operational scar and contributes no positive evidence; the PASS rests on the direct byte, topology, receipt, custody, and inventory checks above.

## Adversarial boundary

The amendment earns only future packet path authority. It does not create, inspect, import, qualify, build, execute, or review any Lean source; establish stationarity, curvature, basin, recall, topology transport, capacity, NPD, growth, or substrate claims; run science; or grant formal, empirical, capability, safety, integration, Nursery-wide, Living Mind, or architecture-rung credit. No Lean command, build, CI, generated-view refresh, or scientific seed was run for this review.

No punch remains within this narrow claim ceiling.
