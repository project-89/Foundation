---
doc_id: foundation-capital-recovery-protocol-001
version: 1.0.0
last_updated: 2026-12-16
status: preregistered
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-contact-projection-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, projection, contact exchange, coherence capital]
last_sync: 2026-12-16
sync_notes: Fresh numerical extension. Preserve the prior lock.
---

# Can we predict which exchanges will surpass their starting level?

The earlier forecast stopped before some replacements had time to mature.
We saw the later recoveries after the fact. Here we ask whether a longer
forecast can pick them out in advance in new settings. A simple alternative
assumes the current trend just continues.

## Technical Details & Receipts

This is a separate prospective extension prompted by the exploratory time 48
observation in the [first report](../contact-projection/README.md). It cannot
change the original result at 24. Use the [same plant, supplied opening, local
calibration and two metrics](../contact-projection/protocol.md) and the same
release cost. Use the full grid below without thinning. The mechanism and
horizon are informed by the previous results. The cases are new. Each input
axis is disjoint from the original. No fit, pilot grid or neural model.

- b ∈ {1.875, 2.625, 3.375}, seed ∈ {1.1, 1.25, 1.55, 1.7},
  pin ∈ {.015, .075, .24}, speed pairs (.025, .7), (.08, .3).
  All 144 settings, 72 pairs, PCG64 shuffle 25019. No population inference.
- [Predictor](../../../Tools/capital_recovery.py) takes b, seed and the
  four local probe observations. Reuse the reduced forecast through 24.
  Continue through 48 with the same step, approximate brace, contact dynamics
  and estimated support. Set the unloaded latch to its limiting position
  from time 24 (angular difference <2e−13). No new measurements.
- [Driver](../../../Tools/capital_trial.py) hashes predictions, choices
  and states at 0, 2, 12, 24, 48 before either full continuation runs.
  Version all sources, including the earlier lock's inputs, in a clean
  tree. Keep full integer-sampled trajectories and SHA-256 sidecars.

**Primary label.** Given pre-action capital C₀, require release capital at
2 below C₀ and at 48 above **all** of C₀, contemporaneous hold and release
at 24. Also require F at 48 above contemporaneous hold F. All comparisons
strict by 1e−9. This is sampled recovery, with no monotonicity requirement
between observations. Apply the same rule to forecasts. Report absolute
growth alone separately. Audit exchanges at 48 using the earlier physical
criterion with all prior integer samples.

**Controls.** Frozen K, rounded probe to 6 decimals, no calibrated support
and shuffled information (swap the last two readings within each pair) use
the same long model. Include always hold, always open, F advantage alone at
24 and at 48, the joint test at 24 versus 12, and a straight extrapolation
from the same short living branch estimates. For the latter set time 48
values of hold C, release C and F advantage to their time 24 values plus
twice the change from 12 to 24. Apply the full rule. No clipping or tuning.

**Gates**, reported independently, all on joint labels.

- Opportunity requires ≥8 positives, ≥6 opposite pairs and a verified
  exchange in every positive.
- Discrimination requires precision and recall each ≥75%, ≥6 opposite
  pairs and both predictions correct in ≥75% of those pairs. Empty positive
  denominators receive zero.
- Benefit requires strictly more correct than every control other than
  frozen and rounded. Feedback requires strictly more correct than frozen.
- Precision sensitivity requires rounded precision and recall each ≥75%.

Recompute totals from saved paths and forecasts. Independently reconstruct
both actions, halve the plant step and report label changes without replacing
the original labels. Check deterministic bytes with a second clean run.
Timing, accuracy and recovery all pertain to this constructed system.
The test supplies the possible actions, an actuator and a known model family.
