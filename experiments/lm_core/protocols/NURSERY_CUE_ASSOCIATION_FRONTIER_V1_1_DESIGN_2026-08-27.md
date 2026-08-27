# Nursery Cue-Association Frontier V1.1 design

## Question

Does the activated completion-gated running-mean association create learned cue
entry and autonomous retention across P2-P5 under the unchanged V1 arms, gates,
thresholds, and terminal order?

## Frozen semantic delta

The original 0.25-unit cue/teacher presentation, clamp schedule `(8,4,2,1)`,
ascending targets, zero initial association, gain 8, and online global running
mean are unchanged. Plasticity remains closed at the teacher-clamped transient
endpoint. That endpoint then evolves for the existing 20-unit autonomous
shared-carrier interval with cue, teacher, and association absent. Its completed
local correlation is the sole label admitted to the running mean.

The activated V1 `completion_gated_observation` and `train_association` function
objects are imported directly. No target-index bank, inverse, oracle label,
gain/duration sweep, threshold change, arm change, retry, early stop, selection
set, or frontier reinterpretation is permitted.

## Custody and envelopes

- Experiment: `NURSERY_CUE_ASSOCIATION_FRONTIER_V1_1`
- Protocol: `NURSERY_CUE_ASSOCIATION_FRONTIER_V1_1_GOVERNED`
- Command: `RUN_NURSERY_CUE_ASSOCIATION_FRONTIER_V1_1_SCIENTIFIC`
- Question key: `SCIENTIFIC:NURSERY:CUE_ASSOCIATION_FRONTIER:FINITE_FOUR_SEED:V1_1`
- Output: `experiments/lm_core/results/nursery_cue_association_frontier_v1_1/governed-v1-1`
- Lease: `experiments/lm_core/execution_leases/nursery_cue_association_frontier_v1_1/governed-v1-1.json`

The four scientific seeds are held only as textual tokens in the model,
preregistration, and this reviewed custody closure. Conversion is forbidden
until packet-assigned executor custody. The exact four-file sealed corpus remains
bounded by 5,000,000 bytes.

## Claim ceiling

This protocol can produce only finite simulated Rung-0 evidence for the exact
fresh four-seed P2-P5 assay. It grants no learned-memory-write, arbitrary cue
learning, generalization, capacity, biology, Nursery, Living Mind, architecture,
safety, or capability credit without independent result Review and Decision.
