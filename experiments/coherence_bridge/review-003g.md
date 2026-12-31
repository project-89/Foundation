---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-review-003g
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
  - doc_id: coherence-bridge-result-003f
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [CliffordCLR, wall loading, adversarial review]

# SYNCHRONIZATION
last_sync: 2026-12-15
sync_notes: Record two pre-run scientific reviews and synthetic checks.
---

# CB-003G · Pre-run review

## Story Emerging from the Data

A clamped wall can sit on an unstable branch. We therefore check the
source with independent links, measure the response when the interior
is allowed to adjust, and separately expose an unconstrained lattice
to a source cycle. The two internal R1 reviewers found no blocking
scientific issues. Neither accessed new gauge runs.

* **Mathematics and statistics.** The reviewer checked the load sign,
  the factor 10, the G-only correction and the conditional Lean statements.
  On all four CB-003F transients, pairwise replica differences and inverse
  quadratic forms reproduced S, E, O and the sensitivity calculations
  to within 6.3×10⁻¹⁵ where defined. The old 0.75 case withheld the
  positive-H screen. We clarified that the inherited full-matrix
  least-squares output has no role in the new decision.
* **Sampling and replay.** All 96 possible seeds are distinct and disjoint
  from CB-003F. The anchor digest and 21 entries agree with its source.
  Synthetic sweeps reproduced 3,072 trace proposals within 6.7×10⁻¹⁶
  and the source coefficients within 3.5×10⁻¹³. One interior failure
  withheld the entire trace. Synthetic losses at each stage of a cycle
  kept precisely the four complete pairs at j = 0.017. The first horizontal
  loss was distinguished from the attached edge removal.

The author also exercised the driver on a mock signal with a known
turn. The synthetic test selected one interpolation, recomputed its
summary byte for byte and withheld the stable near-mode label. Separate
tests excluded a failed interior node, a negative odd direction and
multiple interpolation candidates. The mock data have no evidentiary
role. The [locked protocol](cb-003g.md) requires a separate full simulation
replay in addition to rebuilding summaries from raw arrays.
