---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-review-003m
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
  - doc_id: coherence-bridge-result-003l
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [filter passivity, matched work, control reconstruction]

# SYNCHRONIZATION
last_sync: 2026-12-16
sync_notes: Record the pre-run checks of the proofs, ledgers and matched recovery decision.
---

# Can delayed motion masquerade as recovery?

The new filter lets a steady drive through, but it can also postpone some
of a brief kick. We checked the amount of motion left over at the end.
The practice releases passed their accounting checks. We kept work from
changing the support separate from work the support does as the walls
move. Next the fresh releases must show whether the walls actually stay
in range.

## Technical Details & Receipts

R1 pre-run review of [CB-003M](cb-003m.md). Practice data came from
synthetic inputs and earlier archives only.

* [RateFilter.lean](RateFilter.lean) and [FilterWork.lean](FilterWork.lean)
  compiled before new launches. All 18 theorems checked with warnings fatal,
  no placeholders and only propext, Classical.choice and Quot.sound.
  Attenuation is for a prescribed rate input. The proofs give no stability
  result for the nonlinear feedback system.
* Recomputed all 32 start records from J. The 960 new keys were distinct
  and disjoint from 1,376 prior seed slots. Both control laws reproduced
  all 384 archived L trajectories exactly from their measurements.
* Practice path checks included 192 mock paths with 30 losses plus
  4 separate cases covering positivity corrections and losses at the
  final update for C and D. Maximum filter replay error was below
  2.78×10⁻¹⁶. The full 768-path mock rebuilt the raw summary and manifest.
  The largest work check residual was below 1.75×10⁻¹⁴. Positive,
  negative and withheld verdicts were exercised.
* Independent R1 review reconstructed all 768 mock paths, start metrics,
  stream assignments, support transfer and rate work. Maximum state and
  work discrepancies were below 8.89×10⁻¹⁶ and 8.72×10⁻¹⁷. The 9 paired
  tails agreed with separate binomial calculations, and the Holm results
  agreed with all subset Bonferroni tests. The reviewer checked the
  target and withholding rules. No scientific blocker was found.
