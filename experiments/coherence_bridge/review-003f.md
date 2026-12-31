---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-review-003f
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
  - doc_id: coherence-bridge-result-003e
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [thickness scan, wall threshold, adversarial review]

# SYNCHRONIZATION
last_sync: 2026-12-15
sync_notes: Record three independent pre-run scientific reviews.
---

# CB-003F · Pre-run scientific review

## Story Emerging from the Data

The main risk is confusing a weak wall on its way out with a stable soft
mode. The design keeps candidate equilibria separate from probes during
a decline. It also distinguishes the layer that first crosses the cutoff
from the edges automatically removed by the update rule.

These notes summarize three independent internal agent reviews. The
reviewers used source inspection and synthetic cases. They did not access
the new simulation outcomes. No blocking scientific finding remained.

## R1 dispositions

* **Wall law and formal argument.** The source audit verified the degree,
  the spline numerator R−KR′, the horizontal-only sufficient inequality
  and block clipping. All eight theorems compiled against pinned Foundation.
  The finite-exit argument needs a sustained deficit at the specified
  substeps. Observed crossings are reported at block boundaries. The
  interpolation routine is only called for an all-wall-exit case.
* **Statistics and reflection.** A reviewer independently reconstructed
  covariances from pairwise replica differences for synthetic odd and
  even slabs, including N=5,6,7,12,15. S agreed within 1.60×10⁻¹⁴.
  Repeating the twelve-layer CB-003E calculation on synthetic data
  matched the estimates and sensitivity endpoints within 3.89×10⁻¹⁵.
  A test with negative bare stiffness returned no normalized b. We
  count each of the final 32 updates in the motion check, including
  the step into the tail.
* **Sampling and decisions.** The driver review found distinct file
  names and seeds for all scheduling slots. A synthetic nine-layer path
  exposed the primary horizontal failure before the attached vertical
  deletion and exercised all four possible transient controls. Separate
  mock histories distinguished wall exit, interior exit, mixed survival
  and failure to move. The bracket excludes all transient measurements.
  The reviewer identified a gap in the inherited engine checks for
  T=16. We added the direct L=2,T=16 control. Independent loop products
  agreed within 2.23×10⁻¹⁶ and the column action within 4.11×10⁻¹⁵.

The author's synthetic end-to-end test used a mock gauge stream for
four sizes and reproduced its own JSON summary byte for byte. The test
included a missing landmark when a starting point was already below it.
There is no extrapolation or filling in unavailable levels. The actual
heatbath, profile inputs and [decision rules](cb-003f.md) are locked
separately from these development tests.
