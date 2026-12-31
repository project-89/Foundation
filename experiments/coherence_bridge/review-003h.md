---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-review-003h
version: 1.0.0
last_updated: 2026-12-15
status: complete
author: Codex
contributors: []

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-program-001
    relationship: extends
child_docs: []
related_docs:
  - doc_id: coherence-bridge-result-003g
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [CliffordCLR, independent review, perturbation]

# SYNCHRONIZATION
last_sync: 2026-12-15
sync_notes: Record pre-run reviews and baseline correction.
---

# Would the test mistake a stationary wall for a recovering one?

The review found a small but real problem in the starting readout.
Rounding could make the simulated wall appear to have already returned
slightly toward balance before it had moved. We corrected that and
checked that a stationary start is neutral. Separate tests still distinguish
a shrinking push from a growing one. The next test uses fresh samples
and keeps wall losses visible.

## Technical Details & Receipts

These are the R1 internal pre-run checks of [CB-003H](cb-003h.md).
Reviewers used source inspection, archived CB-003G data and mock streams.
No new target link runs were available.

* **Physics and statistics.** A reviewer independently reconstructed the
  matched tilt, reflected moments and interior response. Across five old
  profiles discrepancies were below 4.1×10⁻¹⁴ in covariance, 5.7×10⁻¹⁰
  in slope and 2.8×10⁻⁹ in the tangent. The independent check also
  exercised the split estimates and censoring rule.
* **Driver and losses.** A separate reviewer verified the 112 distinct
  possible seeds, disjointness from the earlier run, and the extracted
  anchor. Across 64 mock release chains, 5,064 updates and 32 losses,
  exactly 16 first losses were direct wall crossings. Boundary cases
  included loss immediately before, at and after the primary comparison.
  Replay recovered every proposal and final state exactly and matched
  source coefficients to within 1.2×10⁻¹³.
* **Correction.** Both reviewers found the same P2 at update zero.
  Floating point gain was 0.9999999999999964. Set initial gain to 1 and
  suppress deviations smaller than 10⁻¹² from unity. The author's rerun
  verified neutral, contracting and diverging mocks at the comparison
  step and a neutral launch. This bounded correction leaves the physical
  law unchanged.

An author mock also exercised the sampling driver and independent
reconstruction with archived loops repeated in place of the gauge kernel.
The mock is a software check only. The clean run and its replay are
separate from these development checks.
