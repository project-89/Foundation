---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-review-003b
version: 1.0.0
last_updated: 2026-12-15
status: closed
author: Codex
contributors: []

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-program-001
    relationship: extends
child_docs: []
related_docs:
  - doc_id: coherence-bridge-result-003
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [slab, gauge projection, spectral analysis, adversarial review]

# SYNCHRONIZATION
last_sync: 2026-12-15
sync_notes: Record pre-run R1 findings and resolutions.
---

# CB-003B internal adversarial review

## Story Emerging from the Data

A wave at the wall can disappear in a gauge-invariant measurement. Even when
a pair of waves survives that measurement, the archived update removes every
signal that changes sign between the walls. The proposed test must keep these
two projections separate.

## Round 1

Three internal reviewers independently audited distinct parts of the work
before the target run. They read the implementation and pinned sources. The
methods reviewer also read the locked criteria while the derivation appendix
was being completed. No reviewer executed the target grid.

* **Transverse physics and path lemmas.** Checked the two temporal roots,
  spatial curl projection, mixed links, the transverse double cover, parity
  factors and the open path in Slab.lean. Checked 16 input rows and five source
  hashes. One minor wording fix in the Lean comments clarifies that a positive
  floor suffices for the uniform-mode bound. The exact condition for decay of
  its residue is divergence of total layer weight.
* **Driven wall.** Checked the SU(5) determinant, mirror average, coordination,
  orientation weight, sine sign and response to a source coupled to half the
  sum or difference. With the Wilson trace normalization the common factor 12
  cancels in the driven channel. The matched c* can differ from the archive.
  Separate any g≤0 cases from stable relaxation and retain the disconnected row.
* **Methods.** Checked all six tests against the code. The mirror projection
  and frozen nulls are algebraic controls. The direct integration checks the
  unprojected dynamics. The difference trace describes a readout prior to
  averaging. The archive does not contain that time series.

All three reviews found no blocking defect in the stated scope. The protocol
records these qualifications. No numerical rule changed. The additional
light-mode inequality was developed after the initial path review and has
a separate check. No further pre-run round is required for wording changes.
