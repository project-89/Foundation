# Content-addressed wire: exact-key clamped microcosm replication

**Packet:** LM-WIRE-CONTENT-ADDRESS

**Date:** 2026-07-18
**Status:** AUTHOR CANDIDATE — no calibration, smoke, or verdict execution is authorized until
this exact file has a committed artifact receipt, the packet is PROPOSED, and a fresh-context
preregistration referee has frozen or blocked it.

## 0. The question and the cage around the answer

This experiment asks one narrow question:

> On a freshly frozen N=24 follow-up using the parent node roles, topology, and beta=8 row
> operator, does a state-conditioned, row-normalized
> coupling deliver the fresh payload attached to an exactly matching externally supplied key
> better than content-blind couplings, and which local operator choices carry that result?

The primary test replicates the scoped exact-key delivery phenomenon and then isolates mechanisms;
it is not an exact protocol replication. In particular, it adds field-only PREP and removes the
parent retraction's additive normalization epsilon. It is not a test of retained memory,
semantic keys, learned query/key/value maps, language, N2 basin steering, separatrix crossing,
continual learning, biological implementation, or the full Living Mind architecture.

The strongest lawful positive token is:

    CLAMPED-CONTENT-WIRE-MICROCOSM-REPLICATED

Here “clamped” means continuously **field-pinned**, not hard state overwrite. “Wire” means fresh
payload delivery while the source bank and query address remain externally supported. It does not
mean recall after cue removal.

LM-ROUTING-DIRECTIONAL remains FRONTIER regardless of the outcome. This packet cannot edit its
claim record or the architecture records.

## 1. Parent record and mandatory errata

The mine result being replicated is parent commit
16f469589c46948ab15b5cee2a02616f8dd93a09. The new rig must preserve these discrepancies rather
than polishing them away:

1. The parent preregistration describes N=40 with four KEY plus four VALUE nodes per bank. The
   executed code and result JSON use N=24: eight QUERY nodes plus four banks of four SOURCE nodes.
2. The parent preregistration’s original anchored-readout task was replaced after smoke exposed an
   anchor leak. The executed address/payload split is a disclosed post-preregistration DEV-1.
3. optimize_static defaults to a budget of 1,800 in the committed script. The persisted headline
   result was invoked with 24,000 counted sub-simulations. Both numbers must appear in every report.
4. The parent report’s phrase that static coupling “provably” cannot route is unsupported. The
   result concerns the tested static parameterization and search budget only.
5. The arm named content_clipexp used sim_floor=0 and therefore did not clip. It used beta=6 with
   unshifted exponentials. content_softmax used beta=8 with row-max subtraction. They were not a
   single identical operator under two numerically equivalent spellings because the additive
   epsilon makes exact row-scale invariance false.
6. The later energy scout found raw pair-local accuracy 0.285, symmetric-degree-normalized
   accuracy 0.999, and row-normalized accuracy 1.000. Raw gain, competition, normalization, and
   symmetry were confounded; raw failure is not evidence that normalization alone is necessary.
7. The Foundation steering development probe is not positive evidence for native content routing:
   its 1.000 arm used full-state oracle actuation p_i=cue_i over 478 free sites. Its actual
   self-referential attention arm and compact band cue both scored 0.125.
8. The parent executed each 150-step trial directly from a random state while fields and wire
   co-evolved, and retracted with division by norm+1e-12. This follow-up deliberately inserts 50
   wire-off field-preparation steps and divides by the computed norm without additive epsilon.
   “Replicated” below is scoped to the exact-key delivery phenomenon and vehicle family, not
   bitwise or protocol identity.

These facts are verifier-visible provenance, not optional discussion.

## 2. Frozen vehicle

### 2.1 Dimensions, roles, and topology

- State dimension D=16, split into address coordinates A=0..7 and payload coordinates C=8..15.
- M=4 source banks.
- N_QUERY=8 query nodes, indices 0..7.
- N_SOURCE_PER_BANK=4 source nodes.
- N=8 + 4*4 = 24.
- Query nodes form a bidirectional complete subgraph with no self edges.
- Every query node is connected in both directions to every source node.
- Source nodes have no source-to-source edges.
- The binary mask is identical in every dynamical arm and has a zero diagonal.

The mask therefore gives each query row 23 allowed neighbors and each source row eight. Because
sixteen nonnegative source row budgets would require total source-to-query mass 16 while all eight
query row budgets contain total mass only eight, no nonnegative symmetric row-stochastic operator
supported on this mask exists. Symmetric-family arms below are therefore family comparisons, not
pure transpose-asymmetry interventions.

### 2.2 Worlds, exact keys, and fresh values

Each world contains four address keys alpha_r. For a world root, NumPy PCG64 draws a 4x8 matrix of
independent standard normals. Every row is divided by its computed float64 Euclidean norm after a
fail-closed norm-greater-than-1e-12 guard. No additive epsilon is used; the frozen norm-error gate
still governs the rounded result.

On each trial:

- the target p is balanced over 0,1,2,3;
- the query field contains alpha_p in the address half and zero in the payload half;
- each source bank r contains its exact alpha_r plus a fresh independent payload c_r;
- each c_r is an independently drawn Gaussian vector in R^8 divided by its computed float64 norm
  without additive epsilon;
- the four payloads, initial node states, and target order are redrawn for that trial.

Keys are supplied externally, exact, and reused within a world. Payloads are fresh per trial. The
address and payload subspaces are wired orthogonal by construction. This is a deliberate
attention microcosm and a major limitation.

### 2.3 Fields and state preparation

The frozen fields are:

    F_QUERY = 3.0 * [alpha_p, 0]
    F_SOURCE(r) = 6.0 * [alpha_r, c_r]

The source target direction is therefore [alpha_r,c_r]/sqrt(2). These are soft continuous fields,
not hard clamps.

Every trial starts from an independently drawn N x D standard Gaussian state divided row-wise by
the computed float64 norms without additive epsilon and with the same zero guard. PREP runs 50
synchronous steps with the topology mask hard off and fields on. The resulting prepared state is
copied bit-identically into every arm for that trial. A prepared state is never reused across
trials.

PREP must satisfy, for every trial:

- every query node has cosine at least 0.99 to [alpha_p,0];
- every query payload-half norm is at most 0.05;
- every source node has cosine at least 0.99 to [alpha_r,c_r]/sqrt(2);
- every state row has absolute norm error at most 5e-13.

One PREP failure invalidates the relevant world and records failure code VEHICLE-PREP-FAIL under
the primary VEHICLE-INVALID-CONTENT-WIRE token. There is no rejection, replacement, retry, or seed
re-roll.

### 2.4 Transport dynamics

TRANSPORT runs 150 synchronous float64 steps with dt=0.1. The primary panel leaves both query and
source fields on throughout.

For dynamical state x and an arm-specific K:

    h_i = sum_j K_ij x_j + F_i
    tangent_i = h_i - dot(h_i,x_i) x_i
    y_i = x_i + dt * tangent_i
    x_i_next = y_i / norm(y_i)

Any norm(y_i) at or below 1e-12, NaN, infinity, shape drift, or mask violation is a hard vehicle
failure. Division by the computed float64 norm without additive epsilon is used. This removes the
parent retraction's systematic inward bias, but floating-point states remain governed by the norm
error gate and the displayed tangent projection remains a numerical approximation to its
mathematical sphere counterpart.

The runtime row epsilon is EPS=1e-12 wherever a row denominator is specified below. The verifier
must distinguish the ideal row-normalized operator from the epsilon-stabilized runtime operator.

### 2.5 Readout and delivery observables

Let q be the unnormalized mean payload-half vector over the eight query nodes. Persist:

- payload norm r = norm(q);
- raw bank scores z_r = dot(q,c_r);
- predicted bank argmax_r z_r;
- raw target projection z_p;
- raw margin z_p - max_(r != p) z_r;
- the same cosine scores when r>1e-12, for comparison with the parent;
- per-step query and source wire-force norms;
- per-step query address fidelity;
- per-step source key, payload, and joint-target fidelity.

Accuracy alone is not accepted as delivery. For the primary A arm, every world must also have:

- median final payload norm greater than 0.10;
- median raw target projection greater than 0.05;
- median raw target margin greater than 0.02;
- minimum source joint-target cosine over persisted transport snapshots at least 0.95.

Failure of a magnitude/fidelity gate prevents the positive replication token even if normalized
classification accuracy is high.

## 3. Arms

All dynamical arms receive the same prepared states, fields, topology, dt, and 150-step budget.
No verdict trajectory receives the target label, answer index, matched payload, or desired final
query state as an input. H's quarantined calibration optimizer does consume calibration target
labels through its frozen accuracy/margin objective; it never consumes verdict labels.

For full-state scoring S_ij=dot(x_i,x_j). For address-only scoring
S^A_ij=dot(x_i[A],x_j[A]) without renormalizing the sub-vectors.

The exact parent row operator at beta=8 is:

    Z_ij = beta * S_ij
    Z_ij = Z_ij - max_k Z_ik        # maximum taken before masking, as in parent code
    Wshift_ij = exp(Z_ij) * MASK_ij
    Aeps_ij = Wshift_ij / (sum_k Wshift_ik + EPS)

No manual tuning of A is allowed.

| ID | Frozen name | Definition | What it can diagnose |
|---|---|---|---|
| A | ROW-FULL-DYN | Parent beta=8 full-state Aeps, recomputed every step | Primary replication |
| B | ROW-FULL-FROZEN0 | A matrix computed once from the prepared state and held for TRANSPORT | Recompute sensitivity at A’s operating point |
| C | ROW-ADDR-DYN | Aeps from address-only score, recomputed every step | Payload-feedback sensitivity, with score-scale caveat |
| D | ROW-ADDR-FROZEN0 | C matrix computed at prepared state and held | Address-only recompute sensitivity |
| E | SYMPART-FULL-DYN | K0=(A+A^T)/2 each step, times one frozen calibration scalar gamma_E | Symmetric-part family comparison; not pure asymmetry |
| F | DEGSYM-FULL-DYN | W=MASK*exp(beta*S); K0_ij=W_ij/sqrt(d_i*d_j+EPS), times frozen gamma_F | Symmetric degree-normalized family comparison |
| G | PAIRLOCAL-RAW-FULL-DYN | K0=MASK*exp(beta*S), with no row/state-global normalization, times frozen gamma_G | Pair-local raw family comparison |
| H | STATIC-ROW-OPT | One trial-independent directed block-static row operator selected only on calibration worlds | Strong searched content-blind control |
| I | DIRECT-QKV | Non-oscillator beta=8 softmax over dot(alpha_p,alpha_r), weighted fresh payload sum | Analytic task ceiling/comparator |
| J | STATIC-ROW-UNIFORM | MASK divided by each fixed row degree plus EPS | Fixed content-blind baseline |
| K | STATIC-ROW-RANDOM | One fixed directed iid-normal-logit matrix, row normalized once | Fixed content-blind random baseline |
| L | NO-WIRE | K=0 | Field/preparation leakage baseline |

B and D are state-conditioned per trial. They are not static/content-blind controls and are never
counted under “best static.”

### 3.1 Calibration-only gain matching for E, F, and G

E/F/G use beta=8 and a single positive scalar each, fixed globally before verdict worlds.
On all calibration trials, replay A and record its tangent-projected query wire force f_A at every
transport step. Evaluate the unscaled candidate-family force f_0 on those same A reference states.
Choose:

    gamma = sum ||f_0||*||f_A|| / sum ||f_0||^2

over all query nodes, steps, trials, and calibration worlds, with a zero-denominator hard failure.
The scalar is persisted at full float precision and then held constant on candidate-family
trajectories and all verdict worlds. No per-step, per-world, per-trial, or verdict gain matching is
permitted.

This matches one effective-force moment only. E/F/G still mix symmetry, competition,
normalization, row mass, and trajectory effects. Their contrasts are explicitly underidentified.

### 3.2 Static optimized arm H

H receives more selection privilege than A, which is fixed:

- parameterization: a directed 5x5 block-logit matrix over node types
  QUERY,SOURCE_0,...,SOURCE_3 plus one log wire-gain;
- candidate vector: length 26; entries 0..24 are the row-major block logits with
  index 5*receiver_type+sender_type, and entry 25 is log wire-gain;
- sampling: for generation g=0..23 and candidate k=0..31, draw z in R^26 from independent standard
  normals in deterministic PCG order and form v=mean+sigma_g*z with
  sigma_g=max(0.10,0.90^g); clip entries 0..24 to [-8,8] and entry 25 to [-4,4] before evaluation;
- expansion: for each receiver node i and allowed sender j, use the corresponding clipped block
  logit, subtract the maximum over i's allowed senders, exponentiate, divide by the allowed-row sum
  plus EPS, zero every forbidden/diagonal entry, and multiply by exp(v_25); the resulting matrix is
  then fixed for every trial;
- bounds: logits clipped to [-8,8], log gain clipped to [-4,4];
- optimizer seed namespace: STATIC_OPT/717041;
- deterministic evolution search: initial mean is the all-zero vector; after each generation,
  candidates are sorted by the frozen selection order below and the next mean is the arithmetic
  mean of the eight selected clipped vectors;
- exactly 768 candidate evaluations;
- every candidate is evaluated on the same 32 balanced trials in each of eight calibration worlds,
  or 24,576 transports per calibration world and 196,608 transports total;
- selection order: highest equal-world-weighted accuracy, then highest equal-world-weighted raw
  margin, then smallest parameter norm, then lexicographically smallest candidate hash;
- invalid candidate: any nonfinite internal value, dynamics guard failure, or source joint-target
  fidelity below 0.95 is persisted as valid=false with explicit reason codes and JSON null accuracy
  and margin fields; valid candidates sort ahead of every invalid candidate, invalid candidates
  sort by candidate hash, and if a generation or the complete search has no valid candidate the
  vehicle is invalid.

All candidates, scores, generation bests, selected parameters, and the last-six-generation
saturation diagnostic are persisted. This is a generous finite searched control, not a proof of a
static ceiling and not an exhaustive search over arbitrary 24x24 operators.

J and K are not optimized. For K, PCG64 under STATIC_RANDOM/717043 draws one 24x24 standard-normal
matrix R in row-major order. For allowed edges only, subtract each row's allowed maximum from R,
exponentiate, divide by the allowed-row sum plus EPS, and zero forbidden/diagonal entries. Gain is
one. This one directed matrix is held across every world and trial.

For I, compute bank logits l_r=8*dot(alpha_p,alpha_r), subtract max_r l_r, and set
w_r=exp(l_r)/(sum_s exp(l_s)+EPS). Its delivered vector is q_I=sum_r w_r*c_r; its bank scores are
dot(q_I,c_r), matching the dynamical readout. I has no state trajectory. Every argmax in every arm,
intervention, optimizer objective, and verifier breaks an exact tie in favor of the smallest bank
index.

## 4. Seed firewall, balance, and budgets

All derived randomness is produced by SHA-256 of:

    packet_id | namespace | root | world_index | trial_index | substream

The first eight digest bytes, interpreted unsigned little-endian, seed NumPy PCG64. Substreams for
keys, payloads, initial state, target order, optimizer, random-static, and interventions are
disjoint.

Frozen roots:

- smoke only: {717001, 717003};
- calibration worlds: {717011,717013,717017,717019,717023,717029,717031,717037};
- verdict worlds: {717101,717103,717107,717109,717121,717127,717133,717139};
- static optimizer: 717041;
- fixed random static: 717043.

The parent router families 0..4, 7..11, 1000..1004, and 2000..2004 and every explicit seed found in
the listed Foundation development artifacts are quarantined. The verifier scans the frozen source
artifacts and fails if a verdict root or derived seed collides with a disclosed integer seed.

Each calibration world has 32 trials, exactly eight per target. Each verdict world has 64 trials,
exactly sixteen per target. Order is deterministically permuted. The eight verdict worlds are the
replication units; nodes are mechanism components, and trials are repeated observations conditional
on a world.

Smoke may use at most eight balanced trials per smoke world and at most two generations of H.
Smoke outputs live under a separate path and can never satisfy a verdict gate. Smoke can repair
software defects only. Changing a scientific value, arm, threshold, seed, selection rule, or token
requires a disclosed amendment, new artifact hash, new referee review, and re-freeze.

No result-dependent stopping, replacement, extension, or re-roll is allowed. All arms execute and
persist even after an early gate has failed.

## 5. Causal interventions

Interventions use A with the frozen beta, paired world/trial randomness, and the same budget. They
are diagnostics paired to the verdict observations, not new independent replicates.

1. **Query swap.** Replace alpha_p by alpha_q for q=(p+1) mod 4 during PREP and TRANSPORT, leaving
   keys and payloads fixed. The output target becomes payload c_q.
2. **Key permutation.** Apply the fixed derangement r -> (r+1) mod 4 to source keys while leaving
   source payloads at their physical banks. Query alpha_p must follow the physical bank now carrying
   key alpha_p and deliver that bank’s payload, not the original bank label.
3. **Payload permutation.** Keep keys fixed and apply the same derangement to payloads. Query
   alpha_p must deliver the permuted payload physically attached to the matching key.
4. **Wrong/no-match query.** Form the 8x4 column matrix QKEY=[alpha_0,...,alpha_3] and compute
   numpy.linalg.qr(QKEY, mode="reduced"). Every absolute diagonal of R must exceed 1e-10 or the
   world is invalid. Draw one paired Gaussian g, form u0=g-Q*(Q^T*g), require norm(u0)>1e-10, divide
   by its computed float64 norm without additive epsilon, and PREP a separate paired query with u.
   There is no retry or alternate draw.

   Immediately after PREP and before TRANSPORT, exclude query-query edges and define source-bank
   raw address affinity

       b_r = sum_(i in QUERY) sum_(j in SOURCE_r) exp(8*dot(x_i[A],x_j[A]))
       pi_r = b_r / sum_s b_s

   after a positive finite denominator guard. Require max_r pi_r<=0.30 and normalized natural-log
   entropy -sum_r pi_r*log(pi_r)/log(4)>=0.98. No “accuracy” is assigned because there is no correct
   bank. At endpoint, use the standard smallest-index-tie readout; over the 64 paired trials in each
   world, no bank's count divided by 64 may exceed 0.50.

The query-swap, key-permutation, and payload-permutation panels must each clear the same pooled
and per-world A accuracy bars in section 6 for the primary positive token. The no-match diffusion
checks must also pass. Otherwise the result is inconclusive rather than retroactively redefined.

## 6. Frozen statistics and primary verdict

### 6.1 Intervals

For an accuracy p_hat=x/n, the verifier computes the standard Wilson score interval at two-sided
99% confidence (z=2.5758293035489004). Pooled intervals use all 512 verdict trials but are labelled
conditional on the eight frozen worlds.

Let a_w and h_w be A and H accuracy in verdict world w and d_w=a_w-h_w. Worlds receive equal
weight. The preregistered world-level paired lower bound is:

    mean(d_w) - t_(0.99,7) * sample_sd(d_w)/sqrt(8)

with t_(0.99,7)=2.9979515668685277. If sample_sd is exactly zero, the bound is mean(d_w).

### 6.2 Positive replication gates

CLAMPED-CONTENT-WIRE-MICROCOSM-REPLICATED fires only if all of these hold:

1. provenance, hashes, seed firewall, PREP, numerical, mask, and arm-completeness gates pass, and
   A plus every content-blind comparator H/J/K/L maintains minimum source joint-target cosine 0.95
   over persisted transport snapshots;
2. pooled A Wilson 99% lower bound is greater than 0.90;
3. for H, J, K, and L separately, pooled Wilson 99% upper bound is less than 0.50;
4. in every verdict world, observed A accuracy is greater than 0.90 and every H/J/K/L accuracy is
   less than 0.50;
5. in every verdict world d_w is greater than 0.40;
6. the world-level paired 99% lower bound for A-H is greater than 0.40;
7. every A delivery-magnitude gate in section 2.5 passes;
8. all four intervention requirements in section 5 pass.

No rounding is used at a strict inequality.

### 6.3 Exactly one primary token

The verifier evaluates this ordered decision tree and stops at the first matching branch:

1. VEHICLE-INVALID-CONTENT-WIRE — any provenance, preparation, numerical, mask, budget,
   arm-completeness, or A/H/J/K/L source-fidelity invariant fails; persist specific reason codes
   including VEHICLE-PREP-FAIL.
2. TASK-FAILURE-CONTENT-WIRE — otherwise, A pooled Wilson 99% upper is below 0.50. If a static
   control also reaches its bar, persist that fact as a secondary boolean rather than a second
   primary token.
3. STATIC-SUFFICES-CONTENT-WIRE — otherwise, any H/J/K content-blind observed pooled accuracy is
   at least 0.50.
4. CLAMPED-CONTENT-WIRE-MICROCOSM-REPLICATED — otherwise, every positive gate above passes.
5. INCONCLUSIVE-CONTENT-WIRE — every other valid outcome.

STATIC-SUFFICES names this finite vehicle and tested controls only.

### 6.4 Direct comparator token

DIRECT-QKV is an analytic ceiling, not a content-blind control. The secondary token
DIRECT-ATTENTION-EQUIVALENT fires only if:

- the primary replication token fires;
- I independently clears the pooled and every-world A accuracy thresholds;
- A and I are evaluated on the same 512 prepared trial specifications; and
- there are zero A/I predicted-label disagreements in every world.

With zero disagreements in 512 paired observations, the exact one-sided 99% Clopper-Pearson upper
bound is 1-0.01^(1/512)=0.008954, below the frozen delta=0.02.

The token means endpoint classification agreement on these frozen exact-key worlds. It does not
mean operator, trajectory, representation, learning, semantic, or general attention equivalence.

### 6.5 Mechanism readout

The verifier reports paired per-world differences and raw observables for A:B, C:D, A:C, B:D,
A:E, A:F, A:G, and A:H/J/K/L. These are attribution diagnostics, not additional primary tests.

- If B matches A, report that per-step recomputation was not required after the state-conditioned
  operator was formed at PREP.
- If C matches A, report that payload feedback in the affinity was not required.
- If E or F matches A, report that instantaneous transpose asymmetry was not required on that
  family; do not call the comparison a pure ablation.
- If G fails after calibration-only force matching, report failure of that pair-local raw family
  on this vehicle, not necessity of row normalization in general.

Every interaction and every underidentified contrast is persisted. No mechanism label can promote
the claim or architecture.

## 7. Source-field-off diagnostic

After the primary panel, A is rerun on the same verdict trial specifications with source fields
removed at the first TRANSPORT step while the query address field remains on. There is no added
training or gain change. Source fidelity/decay is persisted but is deliberately not a validity gate
for this panel.

The verifier emits exactly one source-field-off diagnostic:

- SOURCE-FIELD-OFF-NOT-SHOWN — the primary replication token did not fire, or the field-off panel
  has its own numerical/provenance failure;
- UNCLAMPED-STATE-CARRY — the primary replication token fired and the field-off panel passes A's
  pooled/per-world accuracy, payload-norm, target-projection, and raw-margin gates, excluding the
  source-fidelity and causal-intervention gates;
- EXOGENOUS-SOURCE-CLAMP-DEPENDENT — the primary replication token fired, the field-off panel is
  numerically valid, and those query-delivery gates fail.

UNCLAMPED-STATE-CARRY means only that a prepared transient source state carried the signal for 150
steps. It is not a retained attractor, memory, latch, or cue-removal result.

## 8. Machine-verifier and artifact contract

The builder must create:

- experiments/lm_wire_content_address/content_addressed_wire.py
- experiments/lm_wire_content_address/verify_content_addressed_wire.py
- experiments/lm_wire_content_address/built_candidate.json

The executor must create:

- experiments/lm_wire_content_address/execution_manifest.json
- experiments/lm_wire_content_address/content_addressed_wire_results.json
- experiments/lm_wire_content_address/content_addressed_wire_verdict.json

The rig defaults to smoke. Verdict execution requires an explicit --verdict flag and an exact
verified execution manifest. Smoke, calibration, and verdict artifacts have distinct paths and
cannot overwrite one another.

built_candidate.json binds packet ID, prereg hash and commit, rig hash, verifier hash, frozen config
hash, Python dependency lock hash, smoke command, smoke artifact hash, and the full arm list.

execution_manifest.json additionally binds Git commit, branch, clean-worktree assertion, runtime
identity, NumPy/SciPy versions, BLAS identity, exact command, all roots and namespaces, output
paths, and the built-candidate receipt. Verdict execution fails closed on dirty state or mismatch.

Raw results persist, at minimum:

- every world/trial specification and derived-seed digest;
- target order, keys, payloads, and prepared-state hash;
- every arm prediction, raw score vector, payload norm, target projection, margin, trajectory
  summary, source/query fidelity, wire-force norms, and runtime;
- H’s complete candidate trace and selection;
- E/F/G calibration scalars and sufficient statistics;
- every intervention and source-field-off observation;
- all failures without filtering;
- operator snapshots sufficient to reconstruct the formal/runtime seam.

The independent verifier recomputes from raw artifacts:

1. file hashes, committed identities, clean state, provenance, and seed disjointness;
2. exact balance, trial pairing, prepared-state identity, arm completeness, and budgets;
3. dynamics spot-checks and all scores, margins, intervals, world bounds, interventions, and tokens;
4. mask symmetry and degrees;
5. unshifted W=MASK*exp(beta*S), raw reciprocity, nonnegativity, and row masses;
6. ideal W/d unit row sums and detailed-balance residuals;
7. runtime Wshift/(dshift+EPS) row sums versus dshift/(dshift+EPS);
8. for ideal unshifted A0=W/d, detailed balance and the row-mass inequality sufficient for
   transpose asymmetry; runtime Aeps asymmetry is reported separately;
9. the row shift factors c_i satisfying Wshift_ij=c_i*W_ij, ideal row-scale invariance, and the
   epsilon-modified runtime relation Aeps,shift_ij=W_ij/(d_i+EPS/c_i);
10. norm-error and tangent residual tolerances.

Frozen numeric residual tolerances are 1e-12 absolute and 1e-10 relative unless a stricter gate is
stated above. The verifier fails closed on a missing arm, unknown field, nonfinite number,
post-freeze mutation, budget drift, token outside the finite set, or provenance mismatch.

The rig and verifier must keep peak resident memory below 2 GiB, expose checkpoint/resume only at
world boundaries, and produce byte-stable canonical JSON apart from explicitly recorded runtime
duration fields. Resuming cannot change seeds, order, or completed world bytes.

## 9. Formal boundary

Foundation/Rung0_Substrate/ContentAddressedWire.lean kernel-proves:

- positivity of unmasked exponential entries, and reciprocity of raw exponential affinity under
  symmetric score and symmetric mask;
- ideal row-normalization nonnegativity and unit mass;
- ideal detailed balance and a sufficient condition for transpose asymmetry;
- the exact epsilon-stabilized row sum d/(d+epsilon) and strict sub-stochasticity for positive d
  and epsilon;
- a fixed-scalar-K scalar Kuramoto cancellation boundary.

The current kernel does not prove positivity or positive row mass for an arbitrary masked
affinity. This binary vehicle has allowed neighbors and the verifier checks the runtime hypothesis;
the general masked-row positivity lemma remains a named next formal step.

It does not prove this vector-Lohe trajectory, finite Euler stability, routing accuracy,
row-softmax non-gradientness, pair-local vector-Lohe energy legality, degree-normalized routing, or
any token in this document. The verifier checks numerical instances of operator identities; it does
not upgrade empirical outcomes into Lean theorems.

The smallest post-experiment formal candidates are masked-row positivity, epsilon detailed balance
and row deficit, ideal row-scale invariance, symmetric-degree normalization, and an exact-key
softmax gap bound. A product-sphere pair-potential theorem is a separate larger bridge.

## 10. Lifecycle and stop rules

1. Author commits this candidate.
2. An author-role session records its exact artifact receipt, updates the packet artifact identity,
   and moves SCOUT to PROPOSED.
3. A fresh preregistration referee reviews the exact candidate commit and receipt set.
4. PASS or PASS-WITH-PUNCHES plus closed punches may move PROPOSED to FROZEN. FATAL moves it to
   REFEREE_BLOCKED.
5. Only then may the builder write rig/verifier bytes.
6. A fresh built-rig referee must verify the built-candidate manifest before READY_TO_FIRE.
7. Only the executor may run verdict roots; only the adjudicator may interpret the persisted verdict.

No verdict seed has been run while authoring this document. A negative, void, or inconclusive
outcome is retained. Thresholds do not bend, failed worlds are not replaced, and no successor
vehicle is smuggled into this packet.

The next retained-memory question belongs in a separately created and refereed
LM-WIRE-RETAINED-LATCH packet: compact key-only cue, source removal, relaxation, basin/latch
certification, and full stored payload recovery. Nothing here answers it.
