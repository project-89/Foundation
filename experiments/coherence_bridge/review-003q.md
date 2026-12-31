---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-review-003q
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
  - doc_id: coherence-bridge-study-003q
    relationship: documents

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [forecast leakage, independent reconstruction, response calibration]

# SYNCHRONIZATION
last_sync: 2026-12-16
sync_notes: Record the scientific review before the fresh releases.
---

# Can the wall accidentally supply its own target?

The test is meant to ask whether the interior tells us something about
where the walls are going. Changing the wall and partner readings changed
none of the target locations. An independent calculation also reproduced
the forecasts. The interior may still remember earlier wall motion. The
next step is to test prediction on fresh releases and reserve the causal
question for a separate intervention.

## Technical Details & Receipts

One pre-release scientific review, using the [protocol](cb-003q.md), archived
data and synthetic inputs. No target-world observations. No blocker or second
round required.

* Verified P's manifest and regenerated the calibration from the archived
  fixed-profile warmups. The independent reviewer reweighted the same loops
  by the action using perturbations ±10⁻⁵ along all 21 directions. Maximum
  absolute errors were 1.41×10⁻¹⁰ in D and 3.26×10⁻¹⁰ in B. This checks
  the derivative on the empirical distribution, not its equilibrium accuracy.
* All [6 local statements](receipts/lean-003q.log) compiled with warnings
  fatal. Only propext, Classical.choice and Quot.sound were reported. The
  two mobility-scaled gains, about .03536 and .04368, satisfy the bounds
  for the held-target forecast. No stability proof for the actual lattice.
* Direct elastic stepping matched the matrix calculation within 1.12×10⁻¹⁵.
  Synthetic changes to the initial walls and elastic state preserved both
  interior targets bit for bit. The two repeats swap only readings taken
  at the forecast origin. The outcome always follows that origin.
* The runner check recovered P's original 32 summaries and fixed-target
  verdict from its prior records. The 224 new keys were distinct and
  disjoint from 4,224 prior J–P keys. Only matched treatments share release
  streams. The independent reviewer checked all 561 possible sign counts
  against the exact binomial implementation.
* [Separate reconstruction](moving_audit.py) on old P inputs recovered the
  two fixed mean and individual stay counts, forecast and relation losses
  within 1.91×10⁻¹⁶ of the primary code and both test families using closed
  Bonferroni. This rehearsal adds no evidence to Q.
