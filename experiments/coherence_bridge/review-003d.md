---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-review-003d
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
  - doc_id: coherence-bridge-result-003c
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [science review, temporal response, energy accounting, SU(5)]

# SYNCHRONIZATION
last_sync: 2026-12-15
sync_notes: Record three primary audits, the control review and one numerical correction.
---

# CB-003D · Pre-run adversarial review

## Story Emerging from the Data

Independent reviewers reproduced the three calculations on synthetic inputs.
They caught a loss of accuracy for weak vertical couplings and clarified
which motions a wall probe can see. The energy control changes the gauge
weights. The review found no basis for giving the two clocks a common unit.

The four reviews below are independent agent reviews of the corresponding
code and equations. They are summarized here by the author. They do not
constitute external peer review. The archived target was reserved for
execution after the lock. The prior CB-003C results were already known.

### Interior reduction

A reviewer compared the parity recurrence with the full 23-variable evolution
and the integrated response with a separate matrix inverse calculation on
synthetic inputs. Absolute disagreements were at most 1.12×10⁻¹⁴ and
2.05×10⁻¹⁴ respectively. An example with complex generator modes invisible
to the wall showed why a generator spectrum alone cannot count observable
poles. The protocol now distinguishes source choices, finite signed areas,
continuous memory and sampled recurrence.

### Work and reachability

A second reviewer checked the initial six storage lemmas and the geometry,
orientation and counts against pinned LP073b, lines 778–812, 1152–1185 and
2189–2288. A nonuniform synthetic 23-coordinate path at ρ=100 reproduced
the drift within 3.1×10⁻¹⁶. Independent integration of −∮ KᵀB dP agreed
within 2.9×10⁻¹⁷. The histories are externally controlled. Changing direction
also changes the link inputs required by the living law.

### Gauge reconstruction

A third reviewer checked the signed residues against an independent full
link Hessian pseudoinverse, including both vertical links. Maximum absolute
disagreement was 9.22×10⁻¹⁶ on synthetic small slabs. Periodic plane
correlations at T=256 checked normalization through lag 10 and the static
sum. The continuum log source contributes a factor on one vertex only.

The original 256 midpoint quadrature missed the declared tolerance for
synthetic uniform five-layer controls at v=0.1 and 0.01. The latter reached
3.46×10⁻⁵ scaled error. We increased the pre-run rule to 2,048 points.
The focused verification of that change reduced both errors below 2×10⁻¹⁴.
The spectral formula was unchanged. This check addressed the only numerical
issue found. It gives no universal convergence guarantee for arbitrary gaps.

### Matched action and transfer algebra

A fourth reviewer examined the added affine matching lemma and power control,
and checked the transfer assumptions and Lean files. An independent full-vector
calculation on a nonuniform synthetic profile reproduced the integrated matched
work to 2.21×10⁻¹⁸. The uniqueness claim needs fixed mobility and independent
inputs on one active branch. Terms independent of K remain free. The reciprocal
oscillator storage applies to a realization of the cross response between the
bare readout and generator source. It cannot identify the microscopic energy.

No blocking scientific findings remained. All results stay conditional on
the [declared inputs and interpretation limits](cb-003d.md).
