---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-review-003o
version: 1.0.0
last_updated: 2026-12-16
status: complete
author: Codex
contributors: []

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-program-001
    relationship: extends
child_docs: []
related_docs:
  - doc_id: coherence-bridge-study-003o
    relationship: documents

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [repeated windows, matched sampling, independent verification]

# SYNCHRONIZATION
last_sync: 2026-12-16
sync_notes: Record pre-release evidence for the two-size test.
---

# Does the score notice a temporary escape?

We tested a case where the walls wandered out and returned just before the
last observation. The score caught the escape. It also recognized when the
repeated releases disagreed, even if the final positions looked perfect.
The practice checks passed. Next we can test whether the size advantage
lasts in fresh releases.

## Technical Details & Receipts

R1 for [CB-003O](cb-003o.md). No fresh target draws in these checks.

* Rebuilt the N summary and verified all 67 listed files before extracting
  the [64 preparation records](inputs/starts-003o.json). The release design
  has 384 distinct fresh keys disjoint from 3,648 previous keys.
* [RepeatHold](RepeatHold.lean) and [WindowMargin](WindowMargin.lean)
  compiled with warnings fatal. All 8 exported proofs have only propext,
  Classical.choice and Quot.sound in their axiom reports. Joint probabilities
  are conditional on repeated-release assumptions. The observed count and
  window identities are deterministic.
* The full-average wrapper reproduced 192 M paths and the first 8 updates
  of 768 matching N arms from archived measurements exactly. The mock loss
  test kept all 8 failures in 48 paths, including 4 on the final update.
  State, source and work residuals were below 7.78×10⁻¹⁶, 3.42×10⁻¹³ and
  1.26×10⁻¹⁴ respectively.
* A separate synthetic 384-path run rebuilt all summaries and the manifest.
  Artificial scoring examples covered 0, 1, 23, 24 and 32 sustained starts,
  an exact tie, repeat disagreement, a combined miss, temporary escape
  followed by perfect endpoints, a failed batch floor and withholding.
* Independent R1 reconstructed all 384 practice paths and 12,288 updates
  from raw arrays, checked 448 distinct keys, work, all per-update moments,
  endpoint and window decisions and all 3 one-sided exact tests with closed
  Bonferroni adjustment. Maximum state and work discrepancies below
  1.12×10⁻¹⁵ and 1.71×10⁻¹⁵. The reviewer checked all proof statements
  and axiom reports. No reachable scientific blocker. No further pre-run
  review needed.
