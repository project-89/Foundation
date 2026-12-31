---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-review-003l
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
  - doc_id: coherence-bridge-result-003k
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [feedback, exchange, matched controls]

# SYNCHRONIZATION
last_sync: 2026-12-16
sync_notes: Record independent review, practice releases and replay checks.
---

# Are the comparisons fair?

We wanted to change how much of the sampled motion drives the walls while
leaving their time to settle alone. The practice runs passed. Even the
version that reads fewer measurements advances the links on every sweep.
The elastic partner starts where the wall was pushed and cannot look up
its home position.

The tests also caught the difference between quieter motion and actual
recovery. A quieter wall can still fail if it stays too far from home.
Next we can run the matched releases on fresh fluctuations.

## Technical Details & Receipts

R1 review of the [protocol](cb-003l.md) before target launches. Practice
tests used archived inputs and mock chains only.

* All 32 starts and applied loads reproduced from the J archives. All
  768 new seeds (576 gauge streams and 192 masks) are distinct from
  each other and the 544 prior J/K launch and release slots.
  The 64 J calibration seeds are also below the new range.
* The [path checks](average_paths.py) reproduced the earlier update on all
  192 archived full trajectories. Separate mocks covered 108 paths with
  12 losses, including 2 final-step elastic exits. Maximum step and source
  errors were below 3.56×10⁻¹⁵ and 3.42×10⁻¹³.
* A complete 576-path mock exercise reproduced the manifest and summary.
  Synthetic positive cases passed each comparison in turn. Identical
  conditions, a quiet but unrecovered condition and a failed validity
  check did not earn a complete pass.
* The 7 [Lean identities](DriveAveraging.lean) compiled with warnings
  fatal at the pinned Foundation revision, using only standard axioms.
  The conditional mask identity does not imply a reduction in stochastic
  drift along a changed path. The decaying internal gap belongs to K and
  S in one arm. It says nothing directly about the gap between pushes.
* Independent review rebuilt all 576 mock trajectories' outcomes and
  the 6 metrics per start and mode. It checked the one-sided tails on
  1,122 directional sign tables and 100 six-test Holm families against
  all Bonferroni intersections. Practice losses at 24 and 32 withheld
  comparisons and targets. No blocking findings.
