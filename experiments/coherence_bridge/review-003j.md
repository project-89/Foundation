---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-review-003j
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
  - doc_id: coherence-bridge-result-003i
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [individual trials, paired schedules, independent review]

# SYNCHRONIZATION
last_sync: 2026-12-15
sync_notes: Record pre-run review of the scoring, paths and calibration.
---

# Can an average hide an unreliable wall?

Yes. The formal check shows how opposite errors can cancel perfectly
even when every copy falls outside the target. Our practice cases also
caught a lost wall on the final update and a case where the average
hid a large error at an individual wall.

The review found no blocking issue. We will compare the schedules on the
same starting states. The longer schedule changes how much the links
evolve and how much information goes into each update. An advantage for
the schedule would still leave open which change helped.

## Technical Details & Receipts

This is the R1 internal scientific review of [CB-003J](cb-003j.md).
The reviewer used archived controls, source inspection and synthetic
examples before any new target chain was drawn.

* **Independent review.** The reviewer verified all 4 Lean statements
  with warnings fatal. The 224 distinct seeds are disjoint from the
  112 used in CB-003I. On 6 archived control subsets independently
  reconstructed direct loads, stiffness ranges and the constant-bias
  diagnostic differed by at most 7.22×10⁻¹⁶, 1.50×10⁻¹⁵ and 1.79×10⁻¹⁴,
  respectively.
* **Scoring.** All 561 discordant-count combinations agreed with a
  separate binomial survival calculation to 1.12×10⁻¹⁶. Independent
  scoring matched 64 mock designs and boundary cases for late losses,
  sustained return and wall asymmetry. The directional test conditions
  on the prepared states and loads. It tests the per-state null in the
  protocol. Heterogeneous populations with a nonpositive mean effect
  need a different test.
* **Implementation checks.** The path mock exercised 90 trajectories
  including 8 direct wall losses at updates 6, 12, 31 and 32. Maximum
  discrepancy was 6.66×10⁻¹⁶ for proposals and 3.41×10⁻¹³ for sources.
  An end-to-end synthetic run reproduced its summary and hashes. The
  archived profile rebuilt exactly. Mock observations supply no physical
  evidence.
