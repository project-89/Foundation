# Nursery Multiwell Append Recall V1 — frozen governed design

Date: 2026-08-26

Status: frozen before any access to scientific seeds `2026082701` through `2026082704`

Authority: finite Rung-0 empirical mechanism assay; scientific credit remains false until result Review and Decision

## 1. Question and iron ceiling

Can one small shared oscillator carrier hold five supplied phase-locked modes as
distinct local wells, recover the requested mode after a source-only cue is
removed, and append the fifth mode without erasing the first four?

This is a deliberately constructive assay.  Every desired phase-gap record is
supplied to the carrier.  The experiment does **not** test a learned write law,
fixed-complexity or high-capacity storage, autonomous address discovery,
topology-invariant growth, biology, Nursery capability, or Living Mind.  The
product potential acquires one explicit factor per stored memory; its order and
evaluation cost grow with memory count.  A positive result is only evidence
that this finite local multiwell mechanism can act as a shared five-mode PLM
carrier on the frozen graph.

## 2. Frozen graph, colors, and memories

Nodes are ordered `S0,...,S6,O0,...,O6`.  Both `S_c` and `O_c` have color
`c mod 7`.  Every undirected edge is stored once as the lexicographically
ordered endpoint-index pair.  The 30 edges are exactly:

1. `S_c -- S_(c+1)` for every `c in Z7` (7);
2. `O_c -- O_(c+2)` for every `c in Z7` (7);
3. `S_c -- O_(c+1)` for every `c in Z7` (7);
4. `S_c -- O_(c+2)` for `c in {0,1,2,4,6}` (5);
5. `S_c -- O_(c+3)` for `c in {0,2,3,5}` (4).

The runner must reject duplicate edges, loops, an edge joining equal colors, a
noncanonical endpoint order, or any departure from the exact ordered edge
census.  The degree vector in node order is frozen as
`[5,4,5,4,4,4,4,3,5,4,5,4,4,5]`.

For harmonic address `a`, the supplied phase mode is

`theta^a(S_c) = theta^a(O_c) = wrap(2*pi*a*c/7)`.

Addresses `a=1,...,5` are the stored bank.  Address `a=6` is never written and
is the specificity control.  Proper `Z7` coloring makes the five stored gaps on
every edge distinct.

## 3. One shared local product potential

For oriented stored edge `e=(u,v)`, let `gap_e(theta)=theta_v-theta_u` and
`delta_e^a=gap_e(theta^a)`.  At prefix `P`, the single carrier energy is

`V_P(theta) = sum_e 0.2 * product_(a=1..P) [1-cos(gap_e(theta)-delta_e^a)]`.

There is no factor normalization, address-conditioned matrix, source-selected
potential, replay archive, or metadata decoder.  Dynamics are the autonomous
negative gradient of this one energy, with an optional source cue term during
the cue interval.  Analytic energy, gradient, edge curvature, and Hessian are
the authority; central finite differences are hostile source tests only.

At an exact stored mode, every edge product contains one zero factor, so energy
and gradient vanish.  Its edge curvature is

`0.2 * product_(b=1..P,b!=a) [1-cos(delta_e^a-delta_e^b)]`.

The transverse Hessian is reduced with an explicit Helmert basis for the
subspace perpendicular to the all-ones gauge vector.  The runner emits every
`(P,a)` minimum eigenvalue.  The frozen structural census has global minimum
`0.16924273363184097` at `(P=3,a=2)`; the final five-factor minimum is
`0.1848682174308479` at `(P=5,a=2)` up to symmetric floating-point ties.  The
scientific margin gate is the independently frozen, weaker threshold `0.15`.
The stable full-prefix structural census digest under the exact runtime is
`74e4e06a96f866d0e35ef4b956957b05e18fdd22a307cec423d889fe5cbfa985`.
The source contract must recompute the complete census and digest and reject
either digest drift or minimum-eigenvalue deviation greater than `1e-12`.

## 4. Append custody

The pre-append carrier contains ordered gap rows for addresses 1 through 4.
Appending address 5 is the local operation of adding its 30-gap row and thereby
adding its factor to every edge product.  Stable little-endian float64 bytes and
SHA-256 digests are emitted for each row and for each prefix.  Rows 1 through 4,
their order, bytes, and individual digests must be byte-identical before and
after append.  Mutation, replacement, reordering, or an address-specific side
store is `INVALID_ASSAY`.

The append gate additionally requires:

- every old mode remains stationary and has transverse margin at least `0.15`;
- pooled old-mode direct fidelity drops by no more than `0.05` from `P=4` to
  `P=5`;
- pooled old-mode cue and post-withdrawal fidelities each drop by no more than
  `0.10`;
- new memory 5 passes the same structural, direct, cue, and withdrawal gates.

## 5. Relational scoring and deterministic evolution

All comparisons wrap phase differences to `[-pi,pi)`.  Direct relational error
is RMS residual over all 91 unordered node-pair gaps.  Cue/output error uses all
21 unordered output-node pairs.  A terminal state is correct for address `a`
only when `a` has the unique smallest error among currently stored modes; a tie
within `1e-12` fails.  No classifier may inspect the requested label after
constructing the bank of mode errors.

Every deterministic path uses RK4 with `dt=0.005`, authorized by the frozen
source amendment below.  Source cue drift on source node `i` is
`8*sin(theta_target_i-theta_i)`; output nodes receive no cue.  The runner must
test analytic drift sign by directional finite difference and by a small-step
energy decrease before scientific dynamics.

The acceptance rule for replacing the original `dt=0.002` with `dt=0.005` was
frozen before one synthetic convergence comparison using the sole master
`990107` and one declared lane.  That comparison ran all five
primary scenarios and all three hard controls at both step sizes, with exact
scientific durations and replicate counts but no additive, oracle, or EP
diagnostics.  Acceptance requires identical unique-mode correct counts,
identical truth values for every emitted direct/cue/withdrawal scalar gate, and
byte-identical paired RNG digests.  Across every emitted terminal-error, error-
ratio, cue-advantage, and withdrawal-drop scalar, the maximum absolute metric
delta must be at most the predeclared `1e-3`.  The comparison had a 300-second
internal wall and could run once; its tolerance could not be adjusted from
observed data.

The sole comparison passed before scientific-seed access: all 468 categorical
fields were identical, including per-replicate classification digests and RNG
digests; the maximum of 132 numeric endpoint deltas was
`8.461853440167033e-11` (unwritten direct-error ratio); and the complete
comparison took `119.63731583300978` seconds (`85.87874137493782` at `.002`,
`33.75797620904632` at `.005`).  This record freezes `.005`; it is not an
endpoint-tuning observation.

### 5.1 Direct perturb-and-return

For every scientific seed, prefix `P=1,...,5`, stored address `a<=P`, and 16
replicates, draw one gauge-centered Gaussian perturbation and rescale it to
exact RMS `0.20` radians.  Evolve autonomously for duration `12`.  A cell passes
when at least 15 of 16 replicates classify correctly, median terminal relational
error is at most `0.10` times median initial error, and median terminal error is
at most `0.03` radians.

### 5.2 Source cue and no-cue pair

Run cue cells at pre-append prefix `P=4` and completed prefix `P=5`; earlier
prefixes remain covered by the structural and direct-return gates.  For every
seed, target `a<=P`, and stored distractor `b!=a`, start with source phases from
`theta^a`, output phases from `theta^b`, plus one matched gauge-centered
perturbation of exact RMS `0.10`.  Evolve paired cue and no-cue paths for duration
`20`, using byte-identical initial states.  A target cell passes when at least
three quarters of its three (`P=4`) or four (`P=5`) distractors classify
correctly after cue, its median output error is at most `0.25`, and median paired
relative error advantage
`1 - cue_error/max(no_cue_error,1e-15)` is at least `0.30`.  Prefix one has no
distractor but, like prefixes two and three, is not part of the cue assay.

### 5.3 Cue withdrawal

Remove the cue from every `P=4` and `P=5` cued terminal state and evolve
autonomously for a further duration `20`.  A target cell passes when at least
three quarters of distractors remain correctly classified, median output error
is at most `0.25`, and fidelity drops by at most `0.05` from the cue endpoint.

All arms reuse the exact perturbation and distractor bytes.  In particular,
`P=4` and `P=5` append comparisons use byte-identical direct and cue initial
banks.  Stable RNG purpose strings contain protocol, master seed, target,
distractor/replicate, and stream kind; they may not contain prefix, carrier arm,
outcome, pass/fail, or terminal token.

## 6. Non-erasure and structural gates

For every `(P,a<=P)` the exact target must satisfy:

- absolute energy at most `1e-12`;
- gradient RMS at most `1e-11`;
- transverse minimum Hessian eigenvalue at least `0.15`.

Energy zero alone never establishes a memory: edgewise mixtures can be mosaic
zeroes.  Every dynamic endpoint is therefore scored against the complete
relational fingerprint and the unique-mode rule.

## 7. Frozen controls

All controls use the same graph, target bank, integrator, durations, and paired
perturbation/distractor bytes.

### 7.1 Unwritten address 6 — hard specificity gate

On the completed five-factor carrier, run the source-cue/withdrawal assay for
unwritten address 6 against each stored output distractor.  After withdrawal,
intended address-6 fidelity must be at most `0.25`, and its exact target gradient
RMS must be greater than `0.10`.  Failure yields the specific positive-looking
but unspecific terminal token.

### 7.2 Edge-label scramble — hard negative

On the canonical sorted edge array, move row entry `q` to index
`pi(q)=(23*q+25) mod 30`, applying the same permutation to every memory row.
The scrambled carrier must **not** pass the entire final five-mode stack of
stationarity, margin, direct, cue, and withdrawal gates.  Every metric is still
emitted.  Passing the complete stack is `INVALID_ASSAY` because the control
failed to destroy the graph-consistent binding.

### 7.3 Overwrite — hard control validity

The overwrite carrier discards rows 1 through 4 and retains only the ordinary
single-well address-5 factors.  It must make memory 5 recoverable by the direct,
cue, and withdrawal gates while pooled old-address fidelity is at most `0.25`.
Otherwise the control is malformed and the assay is invalid.  Overwrite is a
destructive contrast, not a candidate memory architecture.

### 7.4 Additive pairwise and supported oracle — diagnostics

The additive carrier sums, rather than multiplies, the five ordinary per-memory
`1-cos` edge energies.  The target-specific supported oracle uses one ordinary
edge well centered at the requested target gaps.  Both are measured with the
same endpoints.  They do not veto the primary experiment unless their source
invariants, finite values, shared graph, or paired-byte custody are malformed.

### 7.5 Nested EP estimator — diagnostic

For every seed and final-bank target, generate one ordered bank of 512 paired
chains.  The 32- and 128-chain estimates are exact prefixes of that bank.  Each
chain has one initial/free/signed stream; attractive and repulsive branches use
byte-identical signed noise.  Stable RNG purposes omit branch sign, edge role,
arm, outcome, and sample count.  Emit compact edge-vector digests, norms,
32-vs-512 and 128-vs-512 cosines, and cosine to the exact supported target-energy
coordinate.  This control is descriptive and cannot rescue or veto the
multiwell carrier.

## 8. Hierarchical terminal vocabulary

Exactly one terminal token is chosen in this order:

1. `INVALID_ASSAY`
2. `MULTIWELL_NONERASURE_FAILURE`
3. `STATIONARY_WITHOUT_TRANSVERSE_MARGIN`
4. `SUPPORTED_TRANSVERSE_MODES_NO_DIRECT_RETURN`
5. `SUPPORTED_LOCAL_FIVE_MODE_CARRIER_NO_SOURCE_CAPTURE`
6. `SUPPORTED_SOURCE_CAPTURE_NO_CUE_WITHDRAWAL`
7. `SUPPORTED_CUE_RECALL_NOT_APPEND_RETAINED`
8. `SUPPORTED_FIVE_MODE_APPEND_RECALL_UNSPECIFIC`
9. `SUPPORTED_FIVE_MODE_MULTIWELL_APPEND_RECALL`

A valid negative result is scientific completion, exits zero, and is sealed for
adversarial Review.  Only invalid source/custody/numeric/operational failure is
nonzero and produces no `COMPLETE.json`.

## 9. Compact governed custody

Scientific master seeds are exactly `2026082701`, `2026082702`, `2026082703`,
and `2026082704`.  They may appear only in the governed runner and the sealed
scientific preregistration.  Focused tests use synthetic seed `990107` only.
No scientific seed may be instantiated before design/source Review and
registration authorize the exact command.

The governed output directory contains exactly four files:

- `result.json` — stable compact machine evidence;
- `EXPERIMENT_JOURNAL.md` — readable phase and incident journal;
- `output-manifest.json` — stable inventory covering result and journal;
- `COMPLETE.json` — terminal hash chain.

No states, trajectories, matrices, per-replicate files, or checkpoints are
retained.  The corpus is at most four files and 5,000,000 bytes, and is small
enough for the Git authority ledger.  Every JSON file is create-exclusive,
stable, regular, singly linked, and mode `0444` before publication.

The runner has an internal monotonic alarm of 480 seconds.  Foundation must use
an external timeout no greater than 600 seconds, a 4 MiB stream ceiling, and a
5 GiB free-space floor.  Source qualification runs only focused synthetic,
source-contract, publisher-adapter, and registration-route tests; no broad CI,
global validator, or scientific seed is allowed.

One fresh contract referee, one preregistration referee, one software referee,
and one result referee review the scientific Candidate.  A distinct Decision
maker adjudicates the exact token and claim ceiling.
