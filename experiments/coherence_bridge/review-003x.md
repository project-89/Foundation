---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-review-003x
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
  - doc_id: coherence-bridge-study-003x
    relationship: documents

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [pre-run audit, carryover bound, nominal distance, archived playback]

# SYNCHRONIZATION
last_sync: 2026-12-17
sync_notes: Record independent Astra R1 pre-run audit, P2 polish, and archived Q negative control.
---

# Is the pacing comparison fair before we run fresh starts?

Before generating any fresh trajectories, an independent reviewer audited the
protocol, formal proofs, schedules, controllers, accounting ledger, and
statistical tests. The review found no scientific blocker. Every controller
uses only information available when it acts, all fresh seeds are disjoint from
earlier experiments, and turning off the surroundings' reaction erased every
policy difference across all nine arms.

One wording point was tightened before lock. The distance-matched control locks
total actuator travel to the sparse schedule's nominal model travel, whereas
realized sparse travel varies slightly across histories as inherited lags
change. We therefore describe it as a nominal-distance additive control and
report actual realized travel for every arm alongside recovery.

## Technical Details & Receipts

* **Independent R1 verdict (Astra):** `CLEAR WITH MINOR FIXES` — **0 P0, 0 P1**,
  4 non-blocking P2 notes.
* **Lean verification:** All nine exports in [CadencePulse.lean](CadencePulse.lean)
  recompiled with warnings fatal and matched [receipts/lean-003x.log](receipts/lean-003x.log)
  byte-for-byte with standard axioms only (`propext`, `Classical.choice`, `Quot.sound`).
* **Schedule & continuity checks:** P calibration, affine model, and carryover
  schedules in [inputs/cadence-003x.json](inputs/cadence-003x.json) rebuilt
  byte-exactly; independent forward propagation matched nominal projections
  within `1.39×10⁻¹⁷`. All 160 CB-003X seeds were verified disjoint from all
  archived CB-003P–W seeds. `w_f6` reproduced all 384 archived CB-003W `f6`
  writes, directions, and amounts bit-for-bit.
* **Archived negative control:** [cadence_rehearse.py](cadence_rehearse.py)
  supplied recorded CB-003Q gauge sweeps to all nine arms. Every arm tied
  identically on all 32 preparations (`32/32` ties across all 7 Holm tests;
  `pacing_passed = False`, `passed = False`). Maximum residuals were
  `4.50×10⁻¹⁵` (work balance), `3.89×10⁻¹⁶` (storage/distance jump),
  `6.66×10⁻¹⁶` (state), and `3.41×10⁻¹³` (source). Independent sequential
  reconstruction of all 36 trajectories on a preparation agreed on every flow
  term within `1.07×10⁻¹⁴`.
* **Statistical audit:** All 561 sign-count combinations matched SciPy and
  1,000 synthetic 7-test Holm families matched exact closed-testing adjustment.
* **Pre-lock resolution of all 4 P2 notes:**
  1. Tightened [cb-003x.md](cb-003x.md) to describe `dense_distance` as a
     nominal-distance additive control and qualify its causal interpretation.
  2. Separated in-summary falsifiers (`dense_distance` vs `sparse`, full ledger)
     from post-lock follow-up diagnostics computed from retained `.npz` arrays.
  3. Updated [cadence_ledger.py](cadence_ledger.py) so `peak_lag` tracks the
     maximum interior lag norm across all Euler substeps and update boundaries.
  4. Added a withheld-verdict (`result is None`) guard to
     [cadence_audit.py](cadence_audit.py).

No fresh confirmatory trajectory was generated prior to the pre-run lock commit.
