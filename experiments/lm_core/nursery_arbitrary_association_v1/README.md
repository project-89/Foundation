# Two histories, one cue: arbitrary supervised association

This toy asks whether the same source cue selects different supplied output
patterns after two different teaching histories. It follows the target-neutral
cue development result without inheriting its identity/copy-compatible mapping.

The complete pre-outcome contract is `protocol.json`. It is committed before
implementation and before training or evaluation RNG. H1 teaches 3,5,2,1,4;
H2 teaches 4,3,5,2,1 for cues 1 through 5. Neither mapping is identity, and every
cue has a different output across histories. Both start from zero A and use
the same fixed supervised CNLMS schedule on the same supplied P5 carrier.

Recall receives the learned matrix and source cue, not the teaching table or
an output teacher. A separate teacher oracle checks vehicle entry. Disabled
learning, no cue, norm-matched fixed identity and random-phase maps attack
learning dependence, cue dependence and the earlier copying explanation.
No arm gets a sweep, seed rejection, early stopping or outcome-driven repair.

There are 32 independent random starts, crossed with five cues and two fixed
histories: 320 rows per arm, not 320 independent training replications. Pulse
and release each last 20 simulated time units. Release starts from literal
pulse endpoints and uses only the unchanged carrier. Individual retention
turnover is reported separately from the quantized endpoint-accuracy gate.

The experiment is explicitly unassigned to an architecture rung and earns only
development evidence. Supervised finite association is not unseen-rule
generalization, new-memory writing, an EP result, a dynamics advantage over a
linear map, a continual learner, or a complete Living Mind.

Run only after ordinary `researchctl` registration; retain the single attempt
even if negative. Independent software/results Review and a separate terminal
Decision remain mandatory. No full Lean/release suite is needed for this toy.
