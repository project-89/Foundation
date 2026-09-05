# Target-neutral cue recall — finite development probe

Architecture assignment: unassigned; instruments LMHYP-0035, no capability credit.

Question: can the frozen learned association use a source cue to select and retain
one of five supplied harmonic patterns when the initial state does not encode
which pattern was requested?

This is a new registered toy/development experiment, not a rewritten V1.4 result
or a new scientific publication adapter. V1.4 remains immutable. Its accepted
Decision is an exact prerequisite. No runtime/control-plane/Lean changes.

## Frozen comparison

The machine protocol is protocol.json. Four fresh fixed seeds each supply one
bank of 16 independent uniform phase vectors. Every requested target, every arm,
and both source/output portions start from the same bank, with no filtering or
target-dependent RNG. Neutral means independent of requested identity; a random
state can happen to resemble a stored pattern. Testing all five requests on every
initial state prevents that accident becoming target information.

Only P5 is tested: 4 seeds x 16 starts x 5 requested targets = 320 trials per arm.
Training reuses the exact V1.2 complex NLMS trainer exposed by V1.4, once, without
changing its schedule. The five supplied memories are not learned by this test.
Frozen carrier, cue and association strengths, dt, pulse and release durations
are inherited. No sweep, tuning, early stopping, seed selection or retry.

Arms: learned/correct cue; learned/no cue; untrained/correct cue; learned/wrong
cue (cyclic successor of the requested target); target-specific single-well
oracle during pulse. All release in the same P5 carrier with no cue, association
drive or teacher. The oracle is a target-informed feasibility control, never
credited as learned recall. No target-conditioned teacher operates in inference.
No-cue receives an all-zero target vector as well as zero cue strength.

Each seed and each target must meet cue and release accuracy >= .75, median
output error <= .25, and accuracy drop <= .05. Additionally every seed must gain
at least .30 balanced-target accuracy over BOTH no-cue and untrained at BOTH
endpoints. Wrong-cue requested-target release accuracy must be <= .25 per seed.
Oracle absolute entry/retention must pass every seed/target or the vehicle is
inconclusive. These thresholds and token priority freeze before results.
Targets/seeds cannot be rescued by pooling. P1 and a prefix-frontier claim are
absent. The inherited near-zero residual comparator does not decide this test.

No-cue has identical terminal state for every requested label on a given start,
so its balanced five-target correctness is at most 1/5 by construction. That is
the information-removal control, not a claim that random initialization is
outside all attraction basins. Untrained with correct cue is the strongest
competing account that the carrier/cue alone, without the learned path, suffices.
The cyclic wrong-cue trajectory duplicates another correct-cue trajectory with a
different requested label. Its gate is confusion-matrix consistency, not extra
independent evidence or exhaustive arbitrary cue permutation robustness.
There are 64 independently generated initial states, not 320 independent draws.
A norm-matched alternative association is not tested: training-rule superiority
over other equally strong maps is outside this probe's claim.

## Custody and verification

Retain initial, cue-end and release-end phase arrays, distance/rank receipts,
the learned complex matrix, training receipt, all per-target metrics, hashes,
exact source commit and environment versions. Pure frozen arithmetic tests and
pre-run independent source review precede registered execution. Fresh result
inspection checks state-to-distance arithmetic and neutrality; it is not a
second dynamics run. Native toy Candidate, independent software/results Review
and separate Decision settle development evidence only.

Read-only qualification:
`experiments/lm_core/run_exact_python.sh experiments/lm_core/nursery_target_neutral_cue_v1/test_contract.py`

Execution only through the registered manifest's researchctl command. A failed
run remains a failed run. Source changes after a result need a new experiment.
