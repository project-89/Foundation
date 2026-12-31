---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-review-003i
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
  - doc_id: coherence-bridge-result-003h
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [matched copies, controls, scientific review]

# SYNCHRONIZATION
last_sync: 2026-12-15
sync_notes: Record the independent pre-run reviews and software checks.
---

# Can a moving wall look like it recovered?

The main risk was that the pushed copies might draw together while drifting
past their starting point. The test caught this in practice cases. The
copies start with identical links, and the analysis checks both the gap
between them and how far each group moved from its intended setting.

The independent checks found no blocking issue. The next step is to see
whether fresh samples support the chosen load and whether matching actually
helps. Common random draws at launch may go out of step as the paths evolve.

## Technical Details & Receipts

This is the R1 internal pre-run scientific review for [CB-003I](cb-003i.md).
The reviewers used prior CB-003H data and synthetic examples. No new target
gauge simulations were run during development.

* **Physics, controls and proof.** The reviewer checked the C kernel's
  mutable state, independent generator allocation, link copying and marginal
  evolution. All 7 Lean statements compiled with warnings fatal. A separate
  symmetry-reduced solve, inverse-block stiffness calculation and pairwise
  replica covariance reproduced all 20 sensitivity splits on both archived
  bank subsets at their original anchor to 3.26×10⁻¹². Recentered mocks at
  the proposed launches matched within 4.16×10⁻¹⁴. Using archived samples at
  an incompatible base without recentering triggered the overlap guard.
  Independent mock streams exercised 96 paths including 69 first exits.
* **Driver and verdict.** A separate reviewer checked the 112 seed values
  against each other and against H. A covariance calculation on 256 synthetic
  triplet ensembles reproduced the paired gain scale within 1.12×10⁻¹⁶.
  Neutral, inward, outward, shared drift, displaced midpoint and losses at
  31, 32, 33 and 64 behaved as planned. The center cancels in the gain,
  which makes the additional displacement and drift checks essential.
* **Implementation tests.** Identical zero-kick mock copies stayed identical.
  An early inconsistent mock returned loops different from its own state and
  failed the launch measurement check. Correcting the mock exercised 24 paths
  including 8 losses with a maximum replay discrepancy below 4.5×10⁻¹⁶.
  A synthetic end-to-end run reproduced its hashes and summary. These checks
  exercise the software only. The applied load, finite box and short run cannot
  establish a self-sustaining field or gravitational response.
