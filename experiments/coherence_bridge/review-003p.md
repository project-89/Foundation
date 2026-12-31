---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-review-003p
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
  - doc_id: coherence-bridge-study-003p
    relationship: documents

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [matched starts, work balance, signed comparisons]

# SYNCHRONIZATION
last_sync: 2026-12-16
sync_notes: Record the proof checks and pre-run assessment using archived and synthetic inputs.
---

# Can we tell a quieter wall from a successful return?

We checked whether a wall could escape and come back just in time to earn a pass.
It failed the stay test as intended. We also tested whether a better result on
a few releases would automatically count as a reliable gain. The comparison
kept that separate from meeting the target. The next step is to release both
versions from the same starting material.

## Technical Details & Receipts

R1 review for [CB-003P](cb-003p.md). No fresh target samples.

* All 8 exported statements in [ExchangeWork](ExchangeWork.lean) and
  [ExchangeReturn](ExchangeReturn.lean) passed with warnings fatal. No
  placeholders. Only propext, Classical.choice and Quot.sound. The work
  bound assumes simultaneous unclipped steps. The response split uses
  each observed path's own drive.
* Verified all 67 listed O checksums, rebuilt its summary and re-extracted
  the full preparation list. The new comparison uses every T=16 start.
  All 192 fresh stream keys are disjoint from 4,032 prior keys.
* Reproduced the 384 relevant M and 192 large-box O trajectories exactly
  from archived measurements. The synthetic release check matched all 48
  initial blocks across treatments and allowed all 48 second blocks to
  diverge. Kept 16 losses in 96 paths including 4 last-step losses.
  Maximum state, source and work errors below 4.00×10⁻¹⁵, 3.42×10⁻¹³
  and 1.97×10⁻¹⁴.
* Rebuilt a separate 384-path mock archive and manifest. Artificial scoring
  examples covered 0, 1, 23, 24 and 32 sustained starts, both directions
  of effect, ties, combined misses, repeat disagreements, a return after
  escape, a failed batch floor, an engineering pass without a resolved
  advantage and a withheld comparison.
* Independent R1 reconstructed all 384 practice paths, 12,288 updates,
  192 matched initial blocks, 224 distinct keys, both transfer signs,
  partner motion, passivity bounds and the closing-rate split. Maximum
  state, work and rate-split discrepancies below 8.89×10⁻¹⁶, 3.56×10⁻¹⁵
  and 2.43×10⁻¹⁷. Independently recovered the endpoints, joint stays
  and all 3 two-sided tests using closed Bonferroni adjustment. No
  reachable scientific blocker. No additional pre-run round needed.
