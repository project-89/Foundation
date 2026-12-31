---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-review-003e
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
  - doc_id: coherence-bridge-result-003d
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [matched action, equilibrium, static susceptibility, scientific review]

# SYNCHRONIZATION
last_sync: 2026-12-15
sync_notes: Record three independent pre-run agent reviews and dispositions.
---

# CB-003E · Internal scientific review

## Story Emerging from the Data

The reviewers found the same matched source and restoring term by independent
routes. They identified two ways the interpretation could outrun the data.
Reflection averaging can hide an asymmetric living state. Repeatedly maximizing
a noisy response can make a preferred direction look more reproducible than
it is. Both concerns led to stricter decision checks before the lock.

This is the author's summary of three independent agent reviews of the
implementation. The reviewers read code and mathematical assumptions. They
did not execute target simulations. The previous CB-003C pilot and original
profiles were available during design. An exploratory first-order calculation
with the old response informed the choice to test for loss of positive
stiffness. The old covariance does not enter the new estimator.

## R1 findings

* **Physical and mathematical normalization.** The per-loop coefficients
  agree with an explicit adjacent-edge calculation. The number of cells
  enters the response once. The derivative of the cost, off-equilibrium
  drift term, direction normalization and sign of the source agree with
  the intended matched action. The Lean proof uses finite sums and takes
  the projected dynamical inequality as an input. A pole exclusion would
  require a population bound and a justified positive spectral model.
* **Estimator and controls.** The separate chain seeds, same-sweep covariance
  across independent replicas, equal link-start weighting, fixed-control
  response and new shifted-source chains are consistent. The reviewer
  pointed out that split maxima need not identify the same direction and
  that the profile reflected for the control should be compared with the
  measured living mean. Both held-out Rayleigh quotients now enter the low
  estimate, and the shift due to reflection must pass the K tolerances.
* **Active graph and stability.** The third reviewer checked surviving
  degree counts, the vertical source, graph exit, clipping and the sign
  of the Newton correction. The negative-stiffness flag now also requires
  the estimate minus twice the matrix jackknife scale to exceed one.
  Its interpretation remains a diagnostic of this particular sample.

No blocking scientific findings remained. The stricter screens do not
alter sampling. The author reran the synthetic end-to-end test after the
changes. It exercised living histories, readback, fixed and shifted controls
with a mock loop stream. The maximum scaled tilt discrepancy was below
6×10⁻¹¹. The actual engine has separate tests in the [locked run](cb-003e.md).

The shifted source comparison is confined to the smallest box. Its error
scale omits uncertainty in the in-sample reweighting prediction. Sensitivity
estimates are descriptive. They do not certify a simultaneous confidence
bound, a thermodynamic limit or convergence to a unique equilibrium.
