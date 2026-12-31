---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-review-003k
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
  - doc_id: coherence-bridge-result-003j
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [exchangeability, repeated trials, input recovery]

# SYNCHRONIZATION
last_sync: 2026-12-16
sync_notes: Record independent pre-run checks and seed correction.
---

# Can a common drift look like a prediction?

Our test compares starts prepared alike. When the practice trials gave
a whole group the same offset, that offset disappeared from the comparison.
When one starting state repeatedly drifted farther than its match, the
test picked that up. We also checked that a failed release could not open
the next stage.

The implementation review caught an overlap in an early plan for random
draws. We corrected it before the run and verified that every release
uses a separate stream. The next step is to test the archived starting
states with fresh fluctuations.

## Technical Details & Receipts

R1 internal pre-run review of [CB-003K](cb-003k.md). Tests used archived J
inputs, synthetic data and mock chains only. No target gauge draws.

* **Starts and streams.** The initial proposed seed stride of 10 could
  overlap C with A of the following state. The implemented stride of 16
  separates all 384 possible new streams from each other and the previous
  224 seeds. Only warmup seeds repeat. All 32 input rows reproduced.
  Independent initial-rate calculations agreed to 9.72×10⁻¹⁷.
* **Paths.** Mock tests exercised 120 trajectories, including 8 direct
  wall failures at updates 12 and 32. The largest reconstruction error
  was 6.66×10⁻¹⁶ for steps and 3.41×10⁻¹³ for sources. Synthetic full
  runs exercised both paths of the conditional driver and reproduced the
  complete summaries and hashes. A mock branch override was used to
  exercise the no-confirmation path.
* **Review.** The independent reviewer checked 5 Lean identities with
  warnings fatal. Separate enumeration of 65,536 permutations reproduced
  128 tails and 64 Holm adjustments. The agreement identities matched
  to 3.34×10⁻¹⁶. All 152 nonempty sign tables for the conditional stage
  agreed with separate binomial calculations to 1.12×10⁻¹⁶. Synthetic
  offsets, matched differences, single-endpoint failures and losses at
  the final step gave the expected decisions.
* **Scope.** Exchangeability within matched pairs is an assumption.
  The contrast tests address relative ordering. Absolute direction is a
  descriptive check. If triggered, C tests on new streams at the same
  states and cannot establish performance on new states.
