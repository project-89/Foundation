---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-review-003y
version: 1.0.0
last_updated: 2026-12-17
status: complete
author: Neon
contributors: [Astra]

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-program-001
    relationship: extends
child_docs: []
related_docs:
  - doc_id: coherence-bridge-study-003y
    relationship: documents

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [pre-run audit, support withdrawal, detachment semantics, variable-load accounting]

# SYNCHRONIZATION
last_sync: 2026-12-17
sync_notes: Record independent Astra R1 pre-run audit, 99-case detachment stress, and resolution of all four P2 notes.
---

# Is the support-withdrawal test fair before we run fresh starts?

An independent reviewer audited the protocol, formal proofs, batch-scaled
schedules, controllers, detachment handling, variable-load work accounting, and
statistical tests before generating any fresh trajectories. The audit found no
reachable scientific blockers. The controls cleanly isolate sustained interior
pacing against the strongest three-burst competitor, turning off the
surroundings' reaction erased every within-regime policy difference while
keeping the different support levels separated, and early wall detachment never
manufactures artificial recovery scores.

One minor reporting detail was refined before lock: when a wall disconnects,
the simulator also deletes its neighboring vertical link, so the saved trigger
mask was tightened to mark only coordinates whose raw pre-projection value
crossed the threshold.

## Technical Details & Receipts

* **Independent R1 verdict (Astra):** `CLEAR WITH MINOR FIXES` — **0 P0, 0 P1**,
  4 non-blocking P2 observations.
* **Lean verification:** All eight exports in [SupportHandoff.lean](SupportHandoff.lean)
  recompiled with warnings fatal and matched [receipts/lean-003y.log](receipts/lean-003y.log)
  byte-for-byte with standard axioms only (`propext`, `Classical.choice`, `Quot.sound`).
* **Schedule & forecast checks:** P calibration, affine model, and
  [inputs/handoff-003y.json](inputs/handoff-003y.json) (`SHA-256: d40fd2a62ef03e167aa04f9e3e6e9726237ef2296fa6cfeb7fcec7999544ddb3`)
  rebuilt byte-exactly. Exhaustive search over all 969 three-write schedules in
  `d = 0..18` confirmed `(0, 1, 3)` is uniquely strongest. Independent
  batch-scaled executed forecasts matched within `2.78×10⁻¹⁷`.
* **Seed separation & archived negative control:** All 160 fresh seeds were
  verified disjoint from all 2,016 archived CB-003P–X seeds.
  [handoff_rehearse.py](handoff_rehearse.py) erased every within-regime policy
  difference across all 32 archived starts (`32/32` ties across all 4 tests),
  while `full_support`, `half_off`, and `full_off` separated cleanly under
  their distinct external loads. Maximum residuals were `5.00×10⁻¹⁵` (work),
  `5.55×10⁻¹⁶` (jump/distance), `6.66×10⁻¹⁶` (state), and `3.41×10⁻¹³` (source).
* **Detachment & ledger stress:** 99 controlled detachment cases across all 11
  reduced-support arms exercised exits at updates `13, 15, 16, 19, 20, 21, 31, 32`.
  Raw-proposal Euler closure, separate projection deltas, variable-load source
  telescoping, survival-first ranking, and 1,000 synthetic 4-test Holm families
  all matched independent reconstruction (`1.16×10⁻¹⁴` max work discrepancy;
  `1.12×10⁻¹⁶` max sign-test discrepancy).
* **Pre-lock resolution of all 4 P2 notes:**
  1. Updated [handoff_paths.py](handoff_paths.py) to record raw pre-projection
     threshold crossings (`raw_k <= 0.08` or `raw_k >= 6.0`) in `exit_coords`.
  2. Replaced the silent clipping fallback in [handoff_ledger.py](handoff_ledger.py)
     with `assert not substep_clipped`.
  3. Clarified the `0.90` warning window (`1..20`) and separated in-summary
     versus post-lock diagnostics in [cb-003y.md](cb-003y.md).
  4. Tightened the completion message in [handoff_audit.py](handoff_audit.py)
     to reflect its exact independent check scope.

No fresh confirmatory trajectory was generated prior to the pre-run lock commit.
