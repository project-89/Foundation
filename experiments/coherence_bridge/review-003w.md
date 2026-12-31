---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-review-003w
version: 1.0.0
last_updated: 2026-12-17
status: complete
author: Codex
contributors: []

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-program-001
    relationship: extends
child_docs: []
related_docs:
  - doc_id: coherence-bridge-study-003w
    relationship: documents

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [stopping time, common history, schedule controls]

# SYNCHRONIZATION
last_sync: 2026-12-17
sync_notes: Check clock causality, storage accounting and archived playback.
---

# Is the generator choosing before it sees the result?

The generator must make its choice while it can still act. We checked
that matching histories give the same choice, and we can recover the
choice independently from the observations available at the time.
Every timing rule tied when we prevented the surroundings from
reacting to the intervention. We can now test the clock with the
surroundings free to respond.

## Technical Details & Receipts

* [Seven local Lean exports](receipts/lean-003w.log) compiled with
  warnings fatal and standard axioms. The proof assumes agreement of
  pre-action observations. The sampler checks the actual prefixes.
* The initial [archived Q rehearsal](clock_rehearse.py) caught an
  incorrect copy check against the live coordinates. The corrected
  check compares the link measurement with the last plaquette reading.
  All 32 archived starts then passed with independent reconstruction
  of all decisions. All 12 tests tied under observation playback.
  Maximum residuals were below 4.50×10⁻¹⁵ for work, 8.57×10⁻¹⁸ for
  jumps, 6.67×10⁻¹⁶ for state and 3.42×10⁻¹³ for source.
* The P model rebuilt exactly. Reapplying the fixed update-8 branch to
  V's archived adaptive paths reproduced all 384 post-write partner
  arrays exactly. We retain V's amount rule and delivery-time steering.
* The independent R1 check found no reachable blocker. All 224 keys
  were distinct and disjoint from P–V. All 561 possible paired sign
  counts matched SciPy within 1.12×10⁻¹⁶. On archived V records the
  live clock differed from plan on only 16/128 histories, so this
  comparison may have few discordant pairs. No new simulation preceded
  the lock. The schedules and thresholds were kept unchanged.
