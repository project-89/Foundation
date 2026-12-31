---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-review-003t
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
  - doc_id: coherence-bridge-study-003t
    relationship: documents

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [timing, choice isolation, scientific review]

# SYNCHRONIZATION
last_sync: 2026-12-16
sync_notes: Record the timing review and common-clock rehearsal.
---

# Does an earlier correction get an easier test?

We checked that each copy faces the same deadline after the push. The
main comparison uses the same reading and direction regardless of the
wait. Changing the later outcomes in practice data left the choices
unchanged. When the surroundings could no longer react to the write,
all timings tied. We can now test whether earlier action helps once
the surroundings respond freely.

## Technical Details & Receipts

* [Archived Q playback](timing_rehearse.py) used 32 preparations. All
  late outcomes tied. Maximum state, source, jump and work discrepancies
  were below 6.67×10⁻¹⁶, 3.42×10⁻¹³, 2.28×10⁻¹⁸ and 4.50×10⁻¹⁵.
* [Independent scoring](timing_audit.py) concatenates every segment on
  the shock clock before cutting out the window. It reproduced the
  decisions and closed Bonferroni adjustment on practice outcomes.
  Synthetic changes to late rows left all choices unchanged.
* [Five local statements](receipts/lean-003t.log) passed with warnings
  fatal, using only propext, Classical.choice and Quot.sound. They describe
  measured trajectories. They cannot prove an advantage from timing alone.
* The independent R1 review found no reachable blocker. No second round
  was required. On five archived preparations the sham and both delay-4
  signs matched the S playback exactly. Sentinel checks recovered updates
  12…20 inclusive. All 224 keys are distinct and disjoint from calibration.
  Sign-test probabilities for all 561 possible counts matched SciPy to
  within 1.12×10⁻¹⁶. No fresh draws preceded the lock.
