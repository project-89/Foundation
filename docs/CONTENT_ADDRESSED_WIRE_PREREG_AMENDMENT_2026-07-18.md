# Content-addressed wire: exact-key clamped microcosm replication

**Packet:** LM-WIRE-CONTENT-ADDRESS

**Date:** 2026-07-18
**Status:** AUTHOR AMENDMENT CANDIDATE AFTER FATAL — no calibration, smoke, or verdict execution
is authorized until this exact amended file has a committed artifact receipt, the packet has
returned from REFEREE_BLOCKED to PROPOSED, and a new fresh-context preregistration referee has
moved it to FROZEN. A new FATAL/REFEREE_BLOCKED disposition authorizes only another amendment.

## 0. The question and the cage around the answer

This experiment separates two narrow questions that the blocked candidate had improperly mixed:

> First, does the parent's fixed beta=8 state-conditioned row operator reproduce exact-key fresh
> payload delivery against only fixed content-blind nulls? Second, under genuinely symmetric
> held-out selection, does the corresponding content-conditioned family outperform a capacity-,
> budget-, gain-, and selection-matched static family on untouched worlds?

The fixed R-panel replicates the scoped exact-key delivery phenomenon and then isolates mechanisms;
the separate C-panel tests matched family capability. Neither is an exact protocol replication.
In particular, this vehicle adds field-only PREP and removes the parent retraction's additive
normalization epsilon. It is not a test of retained memory, semantic keys, learned query/key/value
maps, language, N2 basin steering, separatrix crossing, continual learning, biological
implementation, or the full Living Mind architecture.

The fixed-reproduction positive token is:

    CLAMPED-CONTENT-WIRE-MICROCOSM-REPLICATED

The separate matched-capability advantage token is:

    MATCHED-CONTENT-ADVANTAGE-CONTENT-WIRE

Neither token promotes the frontier architecture claim.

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

### 1.1 Amendment ledger for the FATAL review

This candidate supersedes only the blocked preregistration bytes; it does not erase the FATAL
record. Its four required repairs are explicit:

The preserved predecessor is docs/CONTENT_ADDRESSED_WIRE_PREREG_2026-07-18.md at SHA-256
1440443cc5c70364678d23ea47ee3c5f7b740f56b3e3160e66741741521a7d58 and receipt
20260718T031701Z-LM-WIRE-CONTENT-ADDRESS-artifact-f97d54aa813b. The controlling FATAL is
docs/referee_transcripts/CONTENT_ADDRESSED_WIRE_PREREG_REFEREE_2026-07-18.md, durably recorded by
event 20260718T033139Z-LM-WIRE-CONTENT-ADDRESS-referee-22c24cc0b175. This amendment has a new path
precisely so those historical content-addresses remain verifiable.

1. **Selection:** the fixed historical R-panel and matched-selection capability panel are separate.
   No selected arm can gate or be compared inferentially with fixed A_R. A_C and H_C receive the
   same 25-parameter domain, row/gain constraint, innovations, folds, objective, 768 evaluations,
   trials, and compute.
2. **Randomness:** section 4 freezes a versioned byte grammar, exact namespace/root map, complete
   draw table, deterministic target ordering, intervention reuse, literal quarantine hash, seven
   test vectors, and an exact 2,965-record inventory.
3. **Inference:** section 6 treats each 64-trial world panel as one replicate. Pooled trial
   intervals are descriptive only; every gating component uses an exact eight-world sign test in
   an intersection-union construction.
4. **Interventions:** section 5 fixes old-to-new permutation equations and interprets no-match as
   absolute abstention with source-mass, response-norm, and payload-projection ceilings.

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
- the four payloads and initial node states are redrawn for every trial; the balanced target order
  is drawn exactly once per world by section 4.4.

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

Unless a named NumPy call is frozen explicitly, every displayed `sum`, `dot`, `norm`, `mean`, and
`exp` uses these scalar primitives. Products are individually cast to np.float64; sums use
math.fsum over the displayed ascending index order followed by one np.float64 cast; dot_n applies
that rule to products over coordinates 0..n-1; norm_n is
np.float64(math.sqrt(float(dot_n(v,v)))); mean divides the corresponding math.fsum once by the
exact integer count; and exp is np.float64(math.exp(float(argument))). Matrix-vector wire sums use
sender index j=0..23 separately for each coordinate. Fused multiply-add, BLAS dot/reduction,
vectorized reassociation, unordered reduction, and implicit extended-precision accumulators are
forbidden. These primitives also govern PREP, scoring, cosine, operator construction, and verifier
recomputation.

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

For every 64-trial world median, require finite binary64 values, stable-sort pairs
`(value,trial_index)` ascending, set lo=value[31] and hi=value[32], and compute exactly
`np.float64(lo + np.float64((hi-lo)/np.float64(2.0)))`. No lower/upper median, quantile library,
display rounding, or tolerance is allowed. Endpoint observables use x_150 after the 150th update.

Persist state snapshots x_tau at every tau=0..150, where x_0 is the PREP output and x_tau for
tau=1..150 is the post-update state. The minimum source joint-target cosine gate ranges over all
151 snapshots, all sixteen source nodes, and all 64 trials in the world. Wire forces are evaluated
and persisted at TRANSPORT input states tau=0..149. These index sets are identical for A_R and any
instantiated capability arm.

Accuracy alone is not accepted as delivery. For the primary A_R arm, every world must also have:

- median final payload norm greater than 0.10;
- median raw target projection greater than 0.05;
- median raw target margin greater than 0.02;
- minimum source joint-target cosine over persisted transport snapshots at least 0.95.

Failure of a magnitude/fidelity gate prevents the positive replication token even if normalized
classification accuracy is high.

## 3. Arms

All dynamical arms receive the same prepared states, fields, topology, dt, and 150-step budget.
No verdict trajectory receives the target label, answer index, matched payload, or desired final
query state as an input. The quarantined capability-panel optimizers consume calibration target
labels through one shared frozen objective; they never consume verdict labels.

For full-state scoring S_ij=dot(x_i,x_j). For address-only scoring
S^A_ij=dot(x_i[A],x_j[A]) without renormalizing the sub-vectors.

The exact parent row operator at beta=8 is:

    Z_ij = beta * S_ij
    Z_ij = Z_ij - max_k Z_ik        # maximum taken before masking, as in parent code
    Wshift_ij = exp(Z_ij) * MASK_ij
    Aeps_ij = Wshift_ij / (sum_k Wshift_ik + EPS)

No manual tuning of the historical A_R arm is allowed.

### 3.1 Fixed historical replication panel

This panel estimates fixed-setting reproduction, not optimized-family capability. No R-panel arm
uses calibration labels or selects an operating point.

| ID | Frozen name | Definition | Role |
|---|---|---|---|
| A_R | ROW-FULL-DYN-FIXED | Parent beta=8 full-state Aeps, recomputed every step | Primary fixed reproduction |
| J_R | STATIC-ROW-UNIFORM-FIXED | K_ij=MASK_ij/(degree_i+EPS), with forbidden/diagonal entries zero | Fixed content-blind null |
| K_R | STATIC-ROW-RANDOM-FIXED | One preregistered directed normal-logit matrix, row normalized once | Fixed content-blind null |
| L_R | NO-WIRE | K=0 | Field/preparation leakage control |

No selected arm gates, invalidates, or strengthens the R-panel token. In particular, no A_R:H_C
contrast appears in an R-panel verdict or inferential statement.

For K_R, PCG64 under the exact STATIC_RANDOM_MATRIX seed record draws one 24x24 standard-normal
matrix R in row-major order. For allowed edges only, subtract each row's allowed maximum from R,
exponentiate, divide by the allowed-row sum plus EPS, and zero forbidden/diagonal entries. Gain is
one. This one directed matrix is held across every world and trial.

### 3.2 Mechanism diagnostics

These arms inherit fixed A_R settings and never gate either panel:

| ID | Frozen name | Definition |
|---|---|---|
| B | ROW-FULL-FROZEN0 | A_R matrix computed once from PREP and held through TRANSPORT |
| C | ROW-ADDR-DYN | A_R form using unrenormalized address-only score, recomputed each step |
| D | ROW-ADDR-FROZEN0 | C matrix computed once from PREP and held |
| E | SYMPART-FULL-DYN | K0=(A_R+A_R^T)/2 each step, times frozen gamma_E |
| F | DEGSYM-FULL-DYN | W=MASK*exp(8*S); K0_ij=W_ij/sqrt(d_i*d_j+EPS), times gamma_F |
| G | PAIRLOCAL-RAW-FULL-DYN | K0=MASK*exp(8*S), no row/state-global normalization, times gamma_G |
| I | DIRECT-QKV | Analytic beta=8 key/value comparator |

For F and G, W is the unshifted binary-masked affinity
`W_ij=MASK_ij*np.float64(math.exp(np.float64(8.0*S_ij)))`, with forbidden/diagonal entries exactly
zero. For F only, `d_i=math.fsum(float(W_ik) for k=0..23)` in sender-index order, followed by one
float64 cast, and `K0_ij=W_ij/np.float64(math.sqrt(float(np.float64(d_i*d_j+EPS))))` on allowed
edges. Thus d_i is the weighted unshifted row sum, never the binary mask degree 23 or 8.

B and D remain state-conditioned per trial and are not static controls. E/F/G use one label-blind
calibration-only nuisance scalar. On A_R reference trajectories define f_U,0 as each unscaled
query wire force and choose, for U in {A_R,E,F,G}:

    gamma_U = sum ||f_U,0||*||f_A_R,0|| / sum ||f_U,0||^2

Thus gamma_A_R=1. A zero/nonfinite denominator or failed calibration reference guard is fatal only
to the affected E/F/G diagnostic: persist a PASS-auditable explicit diagnostic-null record and do
not instantiate that arm on verdict worlds. It never blocks either scientific panel. Defined
scalars are fixed globally before verdict streams; no per-step, per-world, per-trial, label, or
verdict matching is allowed. These underidentified family comparisons support no superiority,
equivalence, or energy-legality token.

Precisely, for every calibration world in index order, trial in index order, TRANSPORT input state
tau=0..149, and query i=0..7, evaluate each unscaled operator on the bit-identical A_R reference
state and set f_U,0=sum_j K_U,0(i,j)*x_j before adding fields or projecting tangent. For a 16-vector
v define force_norm(v)=math.sqrt(math.fsum(float(v_d)*float(v_d) for d=0..15)). Accumulate each
displayed numerator and denominator with math.fsum over that lexicographic observation order and
cast their quotient once to float64. This consumes no label and no additional RNG. The assigned
executor computes these scalars in the calibration-only process even if a capability family is
invalid; capability_selection.json persists a scalar-or-diagnostic-null record and sufficient
statistics for each of E/F/G, the auditor recomputes them, and execution_manifest.json binds them.

For I, compute bank logits l_r=8*dot(alpha_p,alpha_r), subtract max_r l_r, and set
w_r=exp(l_r)/(sum_s exp(l_s)+EPS). Its delivered vector is q_I=sum_r w_r*c_r; its bank scores are
dot(q_I,c_r), matching the dynamical readout. I has no state trajectory. Every argmax in every arm,
intervention, optimizer objective, and verifier breaks an exact tie in favor of the smallest bank
index.

### 3.3 Matched-selection capability panel

This separate panel compares two selected families and never changes the historical R-panel result:

- A_C = CAP-ROW-FULL-DYN;
- H_C = CAP-STATIC-ROW.

Set T(Q)=0 and T(S_r)=r+1. In every b_ij expression i is the receiver and j is the sender. Both
arms receive one selected 25-vector theta in [-8,8]^25 with block prior
b_ij(theta)=theta_(5*T(i)+T(j)). On allowed edges:

    logits_A_C(i,j) = b_ij(theta) + 8*dot(x_i,x_j)
    logits_H_C(i,j) = b_ij(theta)

Each row subtracts its allowed-edge maximum, exponentiates, and divides by the positive allowed
sum with no additive epsilon. Forbidden and diagonal entries are zero. Both operators therefore
have exact algebraic row mass one in the implemented float expression up to the frozen residual
tolerance; global gain is fixed at one. They have the same mask, topology, 25 selected scalars,
parameter box, row/force budget bound, drive, settle budget, calibration trials, folds, objective,
candidate innovations, and compute. The sole family difference is A_C's fixed parameter-free
content term and its recomputation.

For each family independently:

- initial mean is `np.zeros(25,dtype=np.float64)`;
- run exactly 24 generations x 32 candidates = 768 evaluations;
- both families use the identical frozen innovation z_(g,k);
- set float64 s_0=1.0; use sigma_g=max(float64(0.10),s_g), then after the generation set
  s_(g+1)=float64(s_g*float64(0.90));
- for each coordinate in order compute product=float64(sigma_g*z_m),
  raw=float64(mean_m+product), then clip by scalar comparisons to the exact float64 endpoints
  -8.0 and 8.0; fused multiply-add and vectorized reassociation are forbidden;
- every candidate uses all eight calibration worlds and the same 32 balanced prepared trials/world;
- folds by world positions are exactly {0,4}, {1,5}, {2,6}, {3,7};
- candidate ordering is frozen exactly below;
- while the family has not previously been invalidated, if at least eight candidates are valid,
  order the top eight by that score and set each next-mean coordinate m to
  np.float64(math.fsum(float(theta_e[m]) for e in rank order)/8.0);
- if the family remains valid, its final winner is the best of all 768 by the same ordering;
  otherwise it emits the frozen null record.

Each fold contains exactly 64 trials. In fold order 0..3, compute `fold_success_f` as an exact
integer count and `fold_margin_f` with math.fsum over float(raw_margin) in ascending world index then
trial index. Do not divide: equal fold sizes make the integer counts and margin sums order-equivalent
to their means without adding rounding. A valid candidate's lexicographic score is, in order:

1. larger min_f(fold_success_f);
2. larger sum_f(fold_success_f), with the integer sum in fold order;
3. larger min_f(fold_margin_f);
4. larger math.fsum(fold_margin_f for f=0..3);
5. smaller parameter_norm(theta);
6. lexicographically smaller lowercase candidate_hash;
7. smaller generation;
8. smaller candidate_index.

All margin score values must be finite binary64 values. Comparisons are exact, with no displayed
rounding, tolerance, quantization, or platform-dependent unstable sort. The same stable comparator
orders candidates within a generation and across all generations.

parameter_norm(theta) is computed without BLAS or numpy.linalg: initialize float64 acc=0, then in
coordinate order m=0..24 assign acc=float64(acc+float64(theta_m*theta_m)), and finally take
np.float64(math.sqrt(float(acc))). Display-rounded values never participate in selection. Define
exactly:

    candidate_bytes = ASCII("LM-WIRE-CANDIDATE-V1") || 0x00 ||
                      np.asarray(theta,dtype="<f8").tobytes(order="C")
    candidate_hash = SHA256(candidate_bytes).hexdigest()

Different theta bytes with one hash invalidate the capability panel.

A candidate is valid iff all 256 calibration transports complete at the frozen budgets with every
required value finite and every shape, mask, zero-diagonal, retraction-norm, state-norm, and row-mass
residual within its frozen tolerance. PREP failure invalidates the capability panel globally, not
one candidate. Accuracy, margin, delivery magnitude, and source fidelity are outcomes, not
candidate-validity filters. Invalid candidates have reason codes and null objective scores; they
sort after valid candidates and among themselves by hash, generation, and index. Fewer than eight
valid candidates in any generation irreversibly marks that family and the capability panel invalid.
For deterministic fail-closed continuation set mean_(g+1)=mean_g unchanged and still generate,
attempt, and persist every remaining candidate/trial slot. Once invalidated, this unchanged last
lawful mean has precedence for every later generation even if a later generation happens to contain
eight or more valid candidate records. No winner is emitted for an invalid family. Thus both traces
always contain exactly 768 candidate rows and 196,608 scheduled
calibration transports, including explicit failure records.

The built candidate freezes the calibration launch as an argv array, never a shell string:

    CALIBRATION_ARGV =
      [BOUND_SYS_EXECUTABLE,
       "experiments/lm_wire_content_address/content_addressed_wire.py",
       "--calibration",
       "--output",
       "experiments/lm_wire_content_address/capability_selection.json"]

It also freezes, before any calibration result exists, these later argv arrays:

    SELECTION_AUDIT_ARGV =
      [BOUND_SYS_EXECUTABLE,
       "experiments/lm_wire_content_address/verify_content_addressed_wire.py",
       "--selection",
       "experiments/lm_wire_content_address/capability_selection.json"]

    VERDICT_RUN_ARGV =
      [BOUND_SYS_EXECUTABLE,
       "experiments/lm_wire_content_address/content_addressed_wire.py",
       "--verdict",
       "--manifest",
       "experiments/lm_wire_content_address/execution_manifest.json",
       "--output",
       "experiments/lm_wire_content_address/content_addressed_wire_results.json"]

    VERDICT_VERIFY_ARGV =
      [BOUND_SYS_EXECUTABLE,
       "experiments/lm_wire_content_address/verify_content_addressed_wire.py",
       "--manifest",
       "experiments/lm_wire_content_address/execution_manifest.json",
       "--results",
       "experiments/lm_wire_content_address/content_addressed_wire_results.json",
       "--output-verdict",
       "experiments/lm_wire_content_address/content_addressed_wire_verdict.json"]

    ADJUDICATION_VERIFY_ARGV =
      [BOUND_SYS_EXECUTABLE,
       "experiments/lm_wire_content_address/verify_content_addressed_wire.py",
       "--manifest",
       "experiments/lm_wire_content_address/execution_manifest.json",
       "--results",
       "experiments/lm_wire_content_address/content_addressed_wire_results.json",
       "--verdict",
       "experiments/lm_wire_content_address/content_addressed_wire_verdict.json",
       "--check-only"]

Its working directory is the repository root. The subprocess receives only these scientifically
relevant environment keys and exact ASCII values: PYTHONHASHSEED=0, PYTHONNOUSERSITE=1,
OMP_NUM_THREADS=1, OPENBLAS_NUM_THREADS=1, MKL_NUM_THREADS=1, VECLIB_MAXIMUM_THREADS=1,
NUMEXPR_NUM_THREADS=1, LC_ALL=C, and TZ=UTC. BOUND_SYS_EXECUTABLE is the resolved absolute
`sys.executable` recorded by built_candidate.json.

The frozen runtime-identity object contains the resolved interpreter path and SHA-256, sys.version,
implementation and cache tag, OS/platform/machine, NumPy and SciPy versions, their installed
distribution-RECORD hashes, the requirements-certs.txt hash, canonical NumPy configuration hash,
and BLAS/LAPACK library, version, and threading identity. built_candidate.json binds that object,
all five exact argv arrays and their shared environment, the required executor, auditor, and
adjudicator actors,
and the clean bound_science_commit before READY_TO_FIRE. execution_manifest.json must reproduce the
prebound verdict argv/environment byte-for-byte; selection output cannot change launch shape,
paths, runtime, or budgets.

Commit identity is split because the control-plane transitions required to authorize a launch
necessarily occur after the scientific bytes are committed. `bound_science_commit` is the full
40-hex commit recorded in built_candidate.json at which the following immutable-science paths have
their recorded SHA-256 values:

- docs/CONTENT_ADDRESSED_WIRE_PREREG_AMENDMENT_2026-07-18.md;
- experiments/lm_wire_content_address/content_addressed_wire.py;
- experiments/lm_wire_content_address/verify_content_addressed_wire.py;
- experiments/lm_wire_content_address/content_addressed_wire_smoke.json; and
- requirements-certs.txt.

The built-candidate artifact receipt supplies `built_candidate_commit`: exactly the receipt event's
top-level full `commit`, whose tree contains the receipted built_candidate.json bytes.
`built_review_commit` is the later clean HEAD from which foundationctl records the built-rig
referee event. It contains the already committed built-candidate receipt and packet metadata; the
referee event's top-level commit and `reviewed_commit` must both equal built_review_commit. The
calibration `calibration_launch_commit` is the still-later clean HEAD captured immediately before
CALIBRATION_ARGV is spawned. Its tree contains the built-rig report, referee event, `building` to
`ready_to_fire` transition event, and corresponding packet update.

These form three linear intervals: bound_science_commit..built_candidate_commit,
built_candidate_commit..built_review_commit, and
built_review_commit..calibration_launch_commit. No commit in any interval may be a merge. The first
may only add built_candidate.json plus the packet/event-only builder records allowed below. The
second may only commit the built-candidate receipt, its packet update, and assigned-builder handoff.
The third may only commit the built-rig report/referee/transition records described below. All
immutable-science blob hashes must match at every commit. Across the three intervals, changed paths
are limited to:

- program/packets/LM-WIRE-CONTENT-ADDRESS.json;
- newly added program/events/*-LM-WIRE-CONTENT-ADDRESS-*.json objects whose `packet` is exactly
  LM-WIRE-CONTENT-ADDRESS, whose content hash validates, and whose actor/session/role and event kind
  are authorized by this packet; and
- the newly added exact built-rig report
  docs/referee_transcripts/CONTENT_ADDRESSED_WIRE_BUILT_RIG_REFEREE_2026-07-18.md.

The packet JSON exception is structural, not blanket write permission. `$schema`, id, title, lane,
claim_ids, priority, work_kind, objective, success_criteria, prerequisites, roles, write_scope, all
unknown top-level keys, artifact count/order, and every artifact path/kind/repo/gate_role/
legacy_import field are byte-for-byte frozen. Only stage, next_action, and an event-backed
append-only history suffix may change generally; the old history must be an exact prefix. Artifact
metadata is phase-local: in the first interval only the declared rig, verifier, and smoke records
may gain status/sha256/bytes/commit/receipt_event_id values derived one-for-one from the authorized
builder artifact events; in the second only the built-candidate record may gain those exact
receipt-derived values and move expected to verified; in the third only the built-rig-review record
may move expected to present under the exact PASS referee event.
Every other artifact object and field, especially the superseded
predecessor, dependency lock, formal boundary, and parent/import records, must be byte-identical.
The later selection and manifest intervals have their own equally narrow mutations in section 8.
The first interval permits only builder-role
artifact events for the declared rig, verifier, or smoke paths and assigned-builder handoffs. The
second permits exactly the builder-role built-candidate artifact receipt and an optional assigned-
builder handoff. The third permits exactly one assigned-built-rig-referee event with
review_kind=built_rig and verdict=PASS,
reviewed_commit=built_review_commit, top-level commit=built_review_commit, and the exact report
path/hash, with artifact_receipt_ids exactly the one-element built-candidate receipt set; its
`building` to `ready_to_fire` transition; and an optional assigned-built-rig-referee
handoff. Decision events and every other event kind/role/payload are forbidden in all three
intervals. The built-rig report is bound by that referee event, not by an artifact-receipt event.

No deletion, rename, event/report modification, other packet, generated registry/view, source,
lock or other experiment-artifact path is allowed in any interval. The launch
preflight checks `git merge-base --is-ancestor` across all three intervals, rejects every merge,
walks every commit rather than only the net diff, validates the added events and referee binding,
runs the strict registry check, recomputes every immutable-science hash, and requires an empty
worktree. It persists all three ordered commit lists plus each per-commit name-status and blob
SHA-256 as the calibration ancestry proof. Thus `bound_science_commit` identifies the scientific vehicle while
`calibration_launch_commit` honestly identifies the later control-plane-authorized launch.
Any calibration ancestry, packet-structure, receipt, report, hash, strict-registry, or clean-state
failure launches no calibration process, creates no selection/manifest/token, and requires the
executor to move `ready_to_fire` to `blocked`.

Only the packet's assigned executor, after READY_TO_FIRE and at a calibration launch commit that
passes that proof, may launch the calibration-only process. The author, builder, preregistration
referee, and built-rig referee may not run calibration roots, and the executor cannot edit the bound
rig or verifier. The calibration process cannot construct or advance a VERDICT PCG64 generator or
materialize a VERDICT random draw or trial array. It persists capability_selection.json with both
complete traces and, for each family, either its winner or an explicit null plus invalidity reasons,
the executor actor/session, bound_science_commit, built_candidate_commit, built_review_commit,
calibration_launch_commit and branch,
the complete ancestry proof, clean-status assertion, exact argv and environment, and the
runtime-identity object, then terminates. The auditor requires byte-equality
of every prebound launch/provenance field and verifies that the executor did not edit the bound
preregistration, rig, verifier, built-candidate, or dependency-lock bytes.

A fresh packet auditor runs the bound verifier's exact `--selection capability_selection.json`
mode, recomputes both traces and family-result records, and records an artifact-review event bound to
the committed selection receipt. execution_manifest.json must bind that PASS event, selection
receipt, selection hash, selection_commit, selection_review_commit, verifier hash and command, and
both family-result records before
any verdict process can launch. When both winners exist, verdict evaluates only those winners on
untouched verdict worlds. If either family is invalid, the capability panel emits its invalid token
without instantiating undefined selected arms; the R-panel and diagnostics still run.

An auditor PASS certifies exact provenance, runtime identity, symmetry, completeness, budgets,
recomputation, and the frozen decision rule; it may honestly certify a complete lawful trace whose
family-result record is an explicit null and therefore has no winner. A malformed artifact,
provenance/runtime mismatch, asymmetric budget,
incomplete trace, recomputation mismatch, or nonzero verifier exit instead requires a FATAL audit.
Then no execution manifest or experiment token may be created, and the executor moves
READY_TO_FIRE to BLOCKED. Such a pre-execution failure is not CAPABILITY-PANEL-INVALID.

## 4. Seed firewall, balance, and budgets

### 4.1 Canonical seed preimage

Every PRNG seed is SHA-256 of these exact ASCII bytes:

    LM-WIRE-SEED-V1\n
    packet_id=LM-WIRE-CONTENT-ADDRESS\n
    namespace={namespace}\n
    root={root}\n
    world_index={world_index}\n
    trial_index={trial_index}\n
    arm={arm}\n
    generation={generation}\n
    candidate_index={candidate_index}\n
    substream={substream}\n

Each displayed `\n` is notation for one byte 0x0a, including the final newline; the backslash and
letter n are never encoded. BOM, CR, spaces, quoting, escaping, leading zeros, a plus sign, and
extra fields are forbidden. Integers are canonical base-10 ASCII; -1 is the sole negative
sentinel. World objects use trial_index=-1. Global objects use world_index=trial_index=-1.
Non-optimizer objects use generation=candidate_index=-1.

Allowed namespaces are exactly SMOKE, CALIBRATION, VERDICT, GLOBAL. Allowed arm fields are exactly
NONE, A, PAIR, K. Allowed substreams are exactly the seven names in section 4.3.

Let digest=SHA256(preimage) and
seed64=int.from_bytes(digest[0:8],"little",signed=False). Persist the complete digest, unsigned
decimal seed64, and field tuple. seed64 may exceed signed-int64 range.

Every record creates exactly:

    numpy.random.Generator(numpy.random.PCG64(seed64))

default_rng, global NumPy state, PCG64DXSM, SeedSequence.spawn, advance, jumped, shared generators,
and hidden diagnostic draws are forbidden.

The RNG transform runtime is frozen to numpy==2.3.4 in requirements-certs.txt: 162 bytes, Git
commit 1cf559f0b945660fe462f2bd75e83e6a6aa548c1, SHA-256
f996c1a1a916e69fe128d2dbd1db957f07fc7e683a0ddebae6e626895bbd5bb3.
built_candidate.json must bind this exact lock hash; changing it is a scientific amendment.

### 4.2 Frozen roots and world map

| Namespace | world_index -> root |
|---|---|
| SMOKE | 0->717001, 1->717003 |
| CALIBRATION | 0->717011, 1->717013, 2->717017, 3->717019, 4->717023, 5->717029, 6->717031, 7->717037 |
| VERDICT | 0->717101, 1->717103, 2->717107, 3->717109, 4->717121, 5->717127, 6->717133, 7->717139 |

The matched optimizer root is 717041. The fixed random-static root is 717043. Their world index is
-1. Any other mapping is invalid.

### 4.3 Complete draw table

Each row creates a fresh PCG64, makes exactly one listed call, and discards it. Arrays retain
NumPy C-order.

| Substream | Seed-record fields | Exact call |
|---|---|---|
| WORLD_KEYS | Once/world; arm=NONE; trial/gen/candidate=-1 | standard_normal(size=(4,8),dtype=float64) |
| TARGET_ORDER | Once/world; same sentinels | bit_generator.random_raw(n_trials) |
| TRIAL_PAYLOADS | Once/trial; arm=NONE; gen/candidate=-1 | standard_normal(size=(4,8),dtype=float64) |
| TRIAL_INITIAL_STATE | Once/trial; arm=NONE; gen/candidate=-1 | standard_normal(size=(24,16),dtype=float64) |
| INTERVENTION_NO_MATCH_GAUSSIAN | Once/smoke or verdict trial; arm=A | standard_normal(size=(8,),dtype=float64) |
| MATCHED_OPT_CANDIDATE_Z | SMOKE root 717041, g=0..1, k=0..31; CALIBRATION root 717041, g=0..23, k=0..31; world/trial=-1; arm=PAIR | standard_normal(size=(25,),dtype=float64) |
| STATIC_RANDOM_MATRIX | Once; GLOBAL root 717043; world/trial/gen/candidate=-1; arm=K | standard_normal(size=(24,24),dtype=float64) |

The one MATCHED_OPT_CANDIDATE_Z innovation is used by both A_C and H_C at its generation/candidate;
their adaptive means evolve independently. No generator is reused.

### 4.4 Deterministic target balance

Trial counts are exactly eight per smoke world, 32 per calibration world, and 64 per verdict world.
For occurrence s=0..n-1 set base[s]=s mod 4. Stable-sort occurrence indices by
(int(raw[s]),s), where raw is the TARGET_ORDER uint64 array. If the resulting indices are perm:

    target[trial_index] = base[perm[trial_index]]

Every target therefore appears exactly n/4 times; the index breaks raw-word ties.

### 4.5 Intervention reuse and no hidden draws

Query swap, key derangement, payload derangement, DIRECT-QKV, E/F/G gain matching, and
source-field-off consume no RNG. They reuse the base trial keys, payloads, and initial state.
Wrong/no-match reuses base payloads and initial state and consumes only its named Gaussian record.
Retries, rejection sampling, alternate orthogonal vectors, seed replacement, and added diagnostic
draws are forbidden. A failed guard invalidates the world.

### 4.6 Frozen quarantine manifest

The literal prior-seed quarantine is the following compact JSON array plus one final LF:

    [0,1,2,3,4,7,8,9,10,11,1000,1001,1002,1003,1004,2000,2001,2002,2003,2004,9000,9001,9002,424242,424243,424244,424245,424246,424247,424248,424249,424250,424251,424275,424276,424277,424278,424279,424282,424283,424284,424285,424286,424289,424290,424291,424292,424293,424296,424297,424298,424299,424300,424303,424304,424305,424306,424307,425275,425276,425277,425278,425279,425282,425283,425284,425285,425286,425289,425290,425291,425292,425293,425296,425297,425298,425299,425300,425303,425304,425305,425306,425307]

Its SHA-256 is 712e1763b0af2e2b9fcde97141649b303a99e913726fd7a73ab2a9aa709c651c.
The verifier reconstructs these exact bytes and rejects any root or derived seed64 in the set.
There is no runtime source scan.

### 4.7 Seed test vectors

| Fields (namespace,root,world,trial,arm,g,k,substream) | Bytes | SHA-256 | uint64 little-endian |
|---|---:|---|---:|
| VERDICT,717101,0,-1,NONE,-1,-1,WORLD_KEYS | 172 | fc822178ee3ad49000c786d2fcaff31432d4bcb6b3af9402232fcc0570be5b92 | 10436031032416371452 |
| VERDICT,717101,0,-1,NONE,-1,-1,TARGET_ORDER | 174 | 89c42a01c7e7effc209dabe403c818b70e14c32aa4a5a8aed43b74a08d0c095a | 18226041058895774857 |
| VERDICT,717101,0,0,NONE,-1,-1,TRIAL_PAYLOADS | 175 | 77a2d7bb07e47a60717e429d4aacd83af18e24819cd9bced5140f996b885b578 | 6952119696667157111 |
| VERDICT,717139,7,63,NONE,-1,-1,TRIAL_INITIAL_STATE | 181 | 1daa3f117ccb4b6a5f96d4cbb7750b33c2ebe9a2f72f17deca98a42fbbc49b54 | 7659439324999428637 |
| VERDICT,717101,0,0,A,-1,-1,INTERVENTION_NO_MATCH_GAUSSIAN | 188 | 4fc6c01191b478633c6f1c892b6107efef093811966bf6c919a5112271872102 | 7167677342121248335 |
| CALIBRATION,717041,-1,-1,PAIR,0,0,MATCHED_OPT_CANDIDATE_Z | 188 | 722ef1923e870a6cb60bd66a722c16dc83824c459e9208656f5d8b6a6bf737ff | 7785183608686325362 |
| GLOBAL,717043,-1,-1,K,-1,-1,STATIC_RANDOM_MATRIX | 179 | 8f22b470513b705175da8a67dd4460f8a60c797c40954fb26a71726d46efd1c6 | 5868255535432999567 |

The exact inventory is 2,965 unique records: 52 smoke world/trial records, 528 calibration
world/trial records, 1,552 verdict records, 832 optimizer innovations, and one fixed random
matrix. The verifier requires the exact tuple inventory and count, reproduces all seven vectors,
and rejects missing, extra, duplicate, malformed, colliding, or quarantined records.

For artifact binding, inventory_bytes is the concatenation, with no added separator, of all 2,965
complete seed preimages sorted in ascending unsigned bytewise lexicographic order. Every preimage
already ends in LF. inventory_bytes is exactly 544,699 bytes and SHA256(inventory_bytes) is
ef43b50a1cda2562e52ffea4c58f1cfce3195a9ba0759064d4a9d86e4f50dd3a.
built_candidate.json must store this exact digest.

The eight verdict worlds are the replication units. Nodes are mechanism components and trials are
repeated observations conditional on a world.

Smoke uses exactly eight balanced trials per smoke world and exactly two optimizer generations.
Smoke outputs live under a separate path and can never satisfy a verdict gate. Smoke can repair
software defects only. Changing a scientific value, arm, threshold, seed, selection rule, or token
requires a disclosed amendment, new artifact hash, new referee review, and re-freeze.

No result-dependent stopping, replacement, extension, or re-roll is allowed. All defined frozen
arms execute and persist even after an early gate has failed. If capability selection has no lawful
winner, the explicit null and every scheduled failure record persist while the independent R-panel
and diagnostics continue.

## 5. Causal interventions

Interventions are paired conditional observations, not extra replicates. Apply all four to A_R.
When both capability winners exist, apply them separately to frozen A_C and H_C. Otherwise no
capability intervention is instantiated and CAPABILITY-PANEL-INVALID fires.

Let T(r)=(r+1) mod 4 and Tinv(r)=(r+3) mod 4. Arrays use the convention “old item moves to new
index.”

1. **Query swap.** q'=alpha_(T(p)); banks are unchanged. Expected payload identity is c_(T(p));
   original identity is c_p.
2. **Key permutation.** key_new[T(r)]=alpha_r, equivalently
   key_new[s]=alpha_(Tinv(s)); payload_new[s]=c_s. Query alpha_p matches physical bank T(p).
   Expected identity is c_(T(p)); original identity is c_p.
3. **Payload permutation.** payload_new[T(r)]=c_r, equivalently
   payload_new[s]=c_(Tinv(s)); key_new[s]=alpha_s. Query alpha_p matches physical bank p, whose
   expected identity is c_(Tinv(p)); original identity is c_p.
4. **Wrong/no-match abstention.** Form QKEY=[alpha_0,...,alpha_3] as an 8x4 column matrix and call
   numpy.linalg.qr(QKEY,mode="reduced"). Every abs(diag(R)) must exceed 1e-10. Use the named paired
   Gaussian g, form u0=g-Q*(Q^T*g), require norm(u0)>1e-10, and divide by its computed float64 norm
   without additive epsilon. No retry or alternate draw.

Every intervention starts from the base trial's exact pre-PREP initial N x D state, not from the
base prepared state. Before any dynamics, construct the intervened query and source fields from the
equations above: query swap changes the query field; key permutation changes each physical source
bank's key and source field; payload permutation changes each physical source bank's payload and
source field; no-match changes only the query field. Run a fresh full 50-step mask-off PREP with
those intervened fields, then apply every section 2.3 gate with the intervened query direction and
each physical source bank's intervened [key,payload]/sqrt(2) target. A failure invalidates that
world/panel without retry. Only then run the full 150-step TRANSPORT with the same intervened fields
held on and the tested arm's frozen operator. Thus interventions share all stochastic objects with
their base trial but never reuse a state prepared under a different field.

Immediately after no-match PREP, exclude query-query edges and define for each query row i:

    b_(i,r) = sum_(j in SOURCE_r) exp(8*dot(x_i[A],x_j[A]))
    pi_(i,r) = b_(i,r) / sum_s b_(i,s)

after a positive finite guard on every denominator. Every query row must have
max_r(pi_(i,r))<=0.30 and normalized natural-log entropy
-sum_r(pi_(i,r)*log(pi_(i,r)))/log(4)>=0.98.

For the actual runtime operator of the tested arm define per no-match trial:

    source_mass = max_(tau=0..149, query i) sum_(j in SOURCE) K_ij(tau)
    q_final = mean_(i in QUERY) x_i[C] at x_150
    response_norm = norm(q_final)
    max_projection = max_r abs(dot(q_final,c_r))

The trial abstains iff source_mass<=0.05, response_norm<=0.05, and max_projection<=0.05. Endpoint
argmax labels are reported but never gated because an abstaining vector has no physical bank label
and the tie rule can manufacture a favorite.

All redirect scores remain indexed by original payload identities c_0..c_3. No convention may be
inverted in reporting. Section 6 freezes the world counts for redirects, original-identity
destruction, and abstention.

## 6. Frozen statistics and primary verdict

### 6.1 Replication unit and exact sign tests

One verdict world plus its 64 balanced trials is one independent replicate. A node is a mechanism
component and a trial is a repeated conditional observation. Pooled 512-trial Wilson intervals are
reported as conditional descriptions only and never gate a token.

Every reported pooled Bernoulli interval is the two-sided 99% Wilson score interval with
z=2.5758293035489004, n=512, phat=x/n, and the exact formula

    den = 1 + z^2/n
    center = (phat + z^2/(2*n))/den
    half = z/den * sqrt(phat*(1-phat)/n + z^2/(4*n^2))
    interval = [center-half, center+half]

evaluated in the displayed operation order with binary64 and `math.sqrt`. These intervals describe
only the frozen conditional trial pool and carry no token or cross-world inference.

For any binary world predicate Z, test H0:Pr(Z_W=1)<=1/2 against H1:Pr(Z_W=1)>1/2 with the exact
one-sided sign test:

    S = sum_(w=0..7) Z_w
    p = sum_(j=S..8) choose(8,j) * 2^-8

At alpha=0.01 only S=8 passes: p(8/8)=1/256=0.00390625; p(7/8)=0.03515625. The one-sided 99%
Clopper-Pearson lower bound on world-pass probability after 8/8 is 0.01^(1/8)=0.562341.
Therefore the supported generalization is only that more than half of fresh 64-trial world panels
cross each bar. It is not a statement that population mean accuracy exceeds 0.90 or that 90% of
worlds pass.

The positive outcomes below are intersection-union tests: every elementary component must reject
at 0.01. No Bonferroni adjustment is needed because the global null is the union of component
nulls. Max-over-controls and conjunction-over-interventions absorb their internal multiplicity.
Equality at a strict bar fails.

### 6.2 Fixed R-panel world predicates

For world w let x_A, x_J, and x_K be successes out of 64 and b_w=max(x_J,x_K). Integer bars are:

- A_R >0.90 iff x_A>=58;
- both fixed blind controls <0.50 iff b_w<=31;
- A_R minus best fixed control >0.40 iff x_A-b_w>=26.

Delivery world-pass requires all section 2.5 medians/fidelities for A_R plus minimum source
joint-target cosine 0.95 for A_R/J_R/K_R/L_R. L_R is a leakage failure if its median final payload
norm exceeds 0.05 in any world.

For each of query-swap, key-permutation, and payload-permutation, a world redirect-pass requires
at least 58 expected-identity selections and at most 31 original-identity selections. One redirect
world predicate is the conjunction over all three. No-match world-pass requires at least 58 of 64
trials to satisfy the absolute abstention predicate in section 5.

Define separate binary predicates for A accuracy, fixed-blind rejection, paired gap, delivery,
redirects, and no-match. Every predicate must pass 8/8 exact sign tests for the replication token.

### 6.3 Exactly one R-panel token

The token tree is evaluated only after artifact hashes, provenance, runtime identity, seed
inventory, required records, and verifier recomputation all pass. A mismatch in those external
artifact/lifecycle checks yields no experiment token and blocks adjudication; it is not a
scientific vehicle outcome.

Evaluate in order:

1. VEHICLE-INVALID-CONTENT-WIRE — otherwise an authenticated PREP or runtime numerical guard,
   frozen mask/budget invariant, source fidelity, or L_R leakage gate fails;
2. FIXED-CONTENT-WIRE-GATE-NOT-MET — otherwise the A_R absolute accuracy/delivery world tests fail;
3. FIXED-CONTENT-BLIND-NULL-NOT-REJECTED — otherwise J_R/K_R below-0.50 or the fixed paired-gap
   world test fails;
4. CLAMPED-CONTENT-WIRE-MICROCOSM-REPLICATED — otherwise all A_R delivery, fixed-null, redirect,
   and no-match world tests pass 8/8;
5. INCONCLUSIVE-CONTENT-WIRE — every other valid R-panel result.

The positive token means all eight preregistered, field-pinned exact-key world panels crossed every
fixed-setting bar, and the sign/IUT rejects at 1% the composite null that any required bar is
crossed in at most half of such world panels. A selected arm cannot affect this outcome.

### 6.4 Exactly one matched-capability token

When both winners exist, apply the same world construction to frozen A_C and H_C. Otherwise these
world predicates are not instantiated and CAPABILITY-PANEL-INVALID fires. An instantiated arm's
full wire gate requires its accuracy, delivery magnitude/fidelity, three redirects, and no-match
predicates to pass 8/8. Content advantage additionally requires H_C<=31 successes in every world,
A_C-H_C>=26 in every world, and both associated sign tests at 8/8.

For U in {A_C,H_C}, delivery world-pass uses exactly the section 2.5 numeric bars with U
substituted for A_R: median payload norm >0.10, median raw target projection >0.05, median raw
target margin >0.02, and minimum source joint-target cosine >=0.95.

Evaluate in order:

1. CAPABILITY-PANEL-INVALID — one or both PASS-audited family-result records are lawful explicit
   nulls, or an instantiated capability arm has a complete authenticated record of hitting a
   preregistered runtime numerical guard;
2. MATCHED-STATIC-MEETS-WIRE-GATE — H_C passes the complete full-wire gate;
3. MATCHED-CONTENT-WIRE-GATE-NOT-MET — A_C fails its complete full-wire gate;
4. MATCHED-CONTENT-ADVANTAGE-CONTENT-WIRE — A_C passes, H_C is rejected below 0.50, and the paired
   gap passes, all at 8/8 world sign tests;
5. MATCHED-CAPABILITY-INCONCLUSIVE — every other valid capability result.

If H_C reaches 0.50 in any world without passing its complete wire gate, persist
matched_static_reaches_0p50=true; it blocks content advantage but does not earn a static-suffices
token. R-panel and capability tokens coexist and every report displays both.

An artifact/hash/provenance/runtime-identity mismatch, missing or extra required record, asymmetric
selection trace, or verifier disagreement is outside this token tree: the verifier fails closed,
no verdict artifact or experiment token is accepted, and lifecycle adjudication is blocked.

### 6.5 Direct endpoint-label agreement

I is an analytic comparator, not a blind control. DIRECT-QKV-ENDPOINT-LABEL-AGREEMENT fires only
after the R-panel replication token and only if, in every world, I has at least 58 correct labels
and A_R/I have zero paired predicted-label disagreements. Apply separate 8/8 exact sign tests to
both world predicates.

This token asserts endpoint label agreement on the frozen vehicle only—not vector, margin,
operator, trajectory, representation, learning, semantic, or general attention equivalence.

### 6.6 Mechanism readout

Report paired world observations for A_R:B, C:D, A_R:C, B:D, A_R:E/F/G, and the separate
A_C:H_C panel. An E/F/G diagnostic-null is reported in place of its undefined contrast. Defined
B-G arms are descriptive diagnostics:

- B matching A_R means per-step recomputation was not required after PREP-time conditioning;
- C matching A_R means payload feedback was not required;
- E/F matching A_R means instantaneous transpose asymmetry was not required in that family, not
  that a pure asymmetry ablation passed;
- G failure means only that the force-matched pair-local raw family failed on this vehicle.

Every interaction and underidentified contrast is persisted. No mechanism label promotes the
claim or architecture.

## 7. Source-field-off diagnostic

After the primary panel, A_R is rerun on the same verdict trial specifications with source fields
removed at the first TRANSPORT step while the query address field remains on. It copies the base
A_R trial's exact post-PREP x_0 bytes; it does not rerun PREP or consume RNG. There is no added
training or gain change. Source fidelity/decay is persisted but is deliberately not a validity gate
for this panel.

The verifier emits exactly one source-field-off diagnostic:

- SOURCE-FIELD-OFF-NOT-SHOWN — the primary replication token did not fire, or the field-off panel
  has its own authenticated runtime numerical-guard failure;
- UNCLAMPED-STATE-CARRY — the primary replication token fired and all eight field-off worlds pass
  the A_R integer accuracy and delivery-magnitude predicates, giving the exact 8/8 sign-test
  result, with source fidelity and causal interventions excluded;
- EXOGENOUS-SOURCE-CLAMP-DEPENDENT — the primary replication token fired, the field-off panel is
  numerically valid, and those query-delivery gates fail.

UNCLAMPED-STATE-CARRY means only that a prepared transient source state carried the signal for 150
steps. It is not a retained attractor, memory, latch, or cue-removal result.

## 8. Machine-verifier and artifact contract

The builder must create:

- experiments/lm_wire_content_address/content_addressed_wire.py
- experiments/lm_wire_content_address/verify_content_addressed_wire.py
- experiments/lm_wire_content_address/content_addressed_wire_smoke.json
- experiments/lm_wire_content_address/built_candidate.json

After READY_TO_FIRE, the assigned executor must create:

- experiments/lm_wire_content_address/capability_selection.json

After the selection audit passes, the assigned executor creates and receipts only:

- experiments/lm_wire_content_address/execution_manifest.json

It then moves READY_TO_FIRE to RUNNING. Only after RUNNING may it instantiate VERDICT generators
and create:

- experiments/lm_wire_content_address/content_addressed_wire_results.json
- experiments/lm_wire_content_address/content_addressed_wire_verdict.json

The rig defaults to smoke. Verdict execution requires an explicit --verdict flag and an exact
verified execution manifest. Smoke, calibration, and verdict artifacts have distinct paths and
cannot overwrite one another.

The required config hash is not a phantom file or an author-chosen digest. The rig and verifier
each independently construct one JSON object named FROZEN_CONFIG with exactly these ASCII keys and
no extras: `schema`, `packet_id`, `prereg_sha256`, `vehicle`, `topology`, `dynamics`, `arms`,
`selection`, `seeds`, `interventions`, `statistics`, `diagnostics`, `tolerances`, `token_sets`, and
`launch_contract`. `schema` is `LM-WIRE-FROZEN-CONFIG-V1`; packet_id and prereg_sha256 are the exact
packet and frozen amended-prereg identities. The remaining values are structural JSON
objects/arrays, never prose references:

- vehicle/topology contain every literal dimension, index set, role, key vector, address/content
  slice, source/query node list, and the complete 24x24 integer mask from section 2;
- dynamics contains every PREP/TRANSPORT step count, dt, EPS, field/clamp, scalar-arithmetic,
  retraction, snapshot, and numerical-guard constant from sections 2.3--2.5;
- arms/selection contain every arm ID and literal operator choice, parameter order/domain, fold,
  objective, comparator, adaptive update, validity rule, budget, and tie-break from section 3;
- seeds contains the byte grammar/version, complete namespace/root/world map, draw table, inventory
  count/hash, quarantine bytes/hash, target-balance rule, and seven vectors from section 4;
- interventions/statistics/diagnostics contain every permutation, no-match ceiling, replication
  unit, median rule, world predicate, integer threshold, sign/IUT rule, descriptive interval rule,
  E/F/G null contract, factorial contrast, direct comparator, and field-off rule in sections 5--7;
- tolerances/token_sets contain every numeric residual and all four complete finite output sets; and
- launch_contract contains the five exact argv arrays, cwd, environment, actor assignments, runtime
  requirements, generator firewall, and all named commit/path cages in sections 3.3, 8, and 10.

Every set is encoded as its displayed sorted array; every table as a displayed-order array of
objects; every integer as a JSON integer; every float as the exact finite Python float serialized by
the pinned interpreter. Config bytes are exactly
`json.dumps(FROZEN_CONFIG,sort_keys=True,separators=(",",":"),ensure_ascii=True,allow_nan=False).encode("ascii")`.
`frozen_config_sha256` is the lowercase SHA-256 hex digest of those bytes. built_candidate.json
embeds both FROZEN_CONFIG and its digest; the verifier reconstructs the object independently and
requires object equality, byte equality, and digest equality. capability_selection.json,
execution_manifest.json, raw results, and verdict repeat the digest. A missing/extra key, alternate
serialization, or mismatch is fatal.

built_candidate.json binds packet ID, prereg hash and commit, rig hash, verifier hash, Python
dependency lock hash, frozen_config_sha256, smoke command, smoke artifact hash, the exact seed-inventory
digest, full R-panel/diagnostic/capability arm lists, bound_science_commit, frozen runtime
identity, shared launch environment, and all five prebound calibration/audit/verdict/adjudication
argv arrays.

The assigned built-rig referee creates
docs/referee_transcripts/CONTENT_ADDRESSED_WIRE_BUILT_RIG_REFEREE_2026-07-18.md. Its exact report
path, SHA-256, reviewed built_review_commit, and PASS outcome are bound
by the built-rig referee event. That reviewed tree contains and binds the already receipted
built_candidate_commit. The report uses referee-event binding, not an artifact
receipt, and the calibration preflight verifies both the event and report bytes.

capability_selection.json binds the built-candidate receipt and contains both complete 768-row
candidate traces, two family-result records each holding either a winner or an explicit null, the
shared innovation digests, separate adaptive means,
fold scores, objective components, validity codes, candidate hashes, exact calibration transport
counts, the E/F/G scalar-or-diagnostic-null records and sufficient statistics, and a symmetry certificate. It is
created in a calibration-only process that cannot
construct or advance a VERDICT generator or materialize a VERDICT draw/trial array.

`selection_commit` is the clean, single-parent direct child of calibration_launch_commit whose only
change is addition of capability_selection.json. The verified selection receipt's top-level commit
must equal selection_commit. `selection_review_commit` is the next clean, single-parent direct
child. Its only changes are that receipt event, the structurally caged packet update that gives only
the capability-selection record its receipt-derived present metadata, and the assigned executor's
handoff event. Stage, history, and next_action remain byte-identical. The fresh assigned auditor
launches prebound SELECTION_AUDIT_ARGV from exactly selection_review_commit as an argv array without
a shell, from the repository root, using the same prebound environment, interpreter, runtime
identity, bound-science bytes, and verifier hash.

The auditor records exact argv/environment, runtime equality, bound_science_commit,
built_candidate_commit, built_review_commit, calibration_launch_commit, selection_commit,
selection_review_commit, the calibration ancestry proof, and observed verifier exit. Only exit zero
may produce a PASS review bound to exactly the selection receipt. The assigned auditor creates:

- docs/referee_transcripts/CONTENT_ADDRESSED_WIRE_SELECTION_AUDIT_2026-07-18.md

The audit event's top-level commit and `reviewed_commit` both equal selection_review_commit; its
artifact_receipt_ids set is exactly the selection receipt. `manifest_parent_commit` is the next
clean, single-parent direct child. Its only changes are the audit report, that canonical PASS event,
the assigned auditor's handoff event, and a structurally caged packet update that moves only the
capability-selection record from present to verified and the selection-audit record from expected
to present. Stage, history, next_action, and every other packet field remain byte-identical. No
other commit, path, event, artifact metadata, merge, deletion, rename, or existing-file mutation is
permitted from calibration_launch_commit through manifest_parent_commit. A FATAL or nonzero audit
is committed honestly but authorizes no manifest, generator, draw, or token and requires
`ready_to_fire` to `blocked`.

execution_manifest.json is created from a clean `manifest_parent_commit`; it records that full
commit, branch, clean-before-write assertion, bound_science_commit, built_candidate_commit,
built_review_commit, calibration_launch_commit, selection_commit, selection_review_commit, both
completed ancestry proofs, frozen_config_sha256, runtime identity, NumPy/SciPy versions, BLAS identity, exact command, all
roots and namespaces, output paths, the built-candidate receipt, the committed capability-selection
receipt and family-result records, the E/F/G scalar-or-null records, the selection-audit event ID
and reviewed commit, the verifier command, and verifier exit status zero.
The manifest does not pretend to contain its own future Git identity: its verified artifact receipt
supplies `manifest_commit`, exactly that event's top-level full `commit`, whose tree contains those
exact receipted bytes. manifest_commit must be the single-parent direct child of
manifest_parent_commit, and that edge's only name-status entry is addition of
experiments/lm_wire_content_address/execution_manifest.json. Every preregistration, rig, verifier,
smoke, dependency-lock, frozen-config, built-candidate, capability-selection, selection-audit, report, runtime,
and seed-inventory hash must remain identical across the edge.

`manifest_receipt_commit` is the next clean, single-parent direct child. Its only changes are one
newly added canonical executor-role artifact event whose payload path is execution_manifest.json
and whose top-level commit equals manifest_commit, plus a packet update that moves only the
execution-manifest record from expected to verified and adds exactly that receipt-derived
sha256/bytes/commit/receipt_event_id. Packet stage, history, next_action, and every other artifact
remain byte-identical. The
executor invokes the clean-required `ready_to_fire` to `running` transition from exactly
manifest_receipt_commit. `verdict_launch_commit` is the next clean, single-parent direct child and
the HEAD captured immediately before VERDICT_RUN_ARGV; its only changes are that one
executor/session transition event, whose top-level commit equals manifest_receipt_commit, and the
packet's exact `ready_to_fire` to `running` stage/history/next_action delta. Every artifact object is
byte-identical. No additional commit, merge, handoff, decision, referee event, report,
source, lock, preregistration, experiment artifact, other packet, generated
registry/view, deletion, rename, or modification of an existing event is allowed in this
three-edge manifest chain. An interrupted executor must block rather than widen or resume it.

Before verdict launch, the executor and verifier prove every direct-parent edge and exact
name-status/blob-hash set in the manifest chain and repeat the immutable-hash checks used for
calibration. They additionally require byte-identical
built_candidate.json, capability_selection.json, the selection-audit report,
execution_manifest.json, and their bound receipts; recompute all preregistration, rig, verifier,
smoke, dependency-lock, FROZEN_CONFIG bytes/hash, runtime, and seed-inventory hashes; run the strict registry
check; and require a clean worktree. Raw results and the verdict persist bound_science_commit,
built_candidate_commit, built_review_commit, calibration_launch_commit, selection_commit,
selection_review_commit, manifest_parent_commit, manifest_commit, manifest_receipt_commit,
verdict_launch_commit, the complete calibration and selection ancestry proofs, and the three-edge
manifest proof. Verdict execution
fails closed on dirty state, non-ancestry, a merge or disallowed path in any lineage, a missing
selection/manifest receipt or audit, or any hash/provenance mismatch.

At RUNNING, after that preflight passes, the executor launches prebound VERDICT_RUN_ARGV with the
shared environment/runtime; it writes only canonical raw results and must exit zero. The executor
then launches prebound VERDICT_VERIFY_ARGV. Only a complete verifier pass and exit zero may
atomically create content_addressed_wire_verdict.json; otherwise no verdict artifact or token is
accepted.

The verdict artifact itself contains at minimum: packet ID; bound-science, built-candidate,
built-review, calibration-launch, selection, selection-review, manifest-parent, manifest,
manifest-receipt, and verdict-launch Git commits; both launch branches, clean statuses, the complete
calibration and selection ancestry proofs, and the three-edge manifest proof; prereg
path/hash/commit/receipt; rig, verifier, dependency-lock, and
FROZEN_CONFIG/frozen_config_sha256; built-candidate hashes/receipts; execution-manifest
path/hash/commit/receipt; capability-selection
path/hash/commit/receipt and audit event; runtime identity; exact cwd, environment, VERDICT_RUN_ARGV,
and VERDICT_VERIFY_ARGV; every namespace/root and the complete seed-inventory digest; every used
seed tuple/full digest/seed64; raw-results path/SHA-256/byte count; verifier hash, exit_code=0, and
recomputation status; every failed guard; and the emitted finite outcomes below.

The verdict embeds these complete allowed sets and exactly one emitted member of each first, second,
and fourth set:

- R-panel: VEHICLE-INVALID-CONTENT-WIRE, FIXED-CONTENT-WIRE-GATE-NOT-MET,
  FIXED-CONTENT-BLIND-NULL-NOT-REJECTED, CLAMPED-CONTENT-WIRE-MICROCOSM-REPLICATED,
  INCONCLUSIVE-CONTENT-WIRE;
- capability: CAPABILITY-PANEL-INVALID, MATCHED-STATIC-MEETS-WIRE-GATE,
  MATCHED-CONTENT-WIRE-GATE-NOT-MET, MATCHED-CONTENT-ADVANTAGE-CONTENT-WIRE,
  MATCHED-CAPABILITY-INCONCLUSIVE;
- direct comparator: null or DIRECT-QKV-ENDPOINT-LABEL-AGREEMENT;
- field-off diagnostic: SOURCE-FIELD-OFF-NOT-SHOWN, UNCLAMPED-STATE-CARRY,
  EXOGENOUS-SOURCE-CLAMP-DEPENDENT.

Unknown, multiple, absent-required, or internally inconsistent token values make the verifier fail
without accepting a verdict artifact.

Raw results persist, at minimum:

- every world/trial specification and derived-seed digest;
- target order, keys, payloads, and prepared-state hash;
- every arm prediction, raw score vector, payload norm, target projection, margin, trajectory
  summary, source/query fidelity, wire-force norms, and runtime;
- the distinct A_R, A_C, and H_C identities and both complete capability candidate traces and
  family-result records;
- E/F/G scalar-or-diagnostic-null calibration records and sufficient statistics;
- every intervention and source-field-off observation;
- all failures without filtering;
- operator snapshots sufficient to reconstruct the formal/runtime seam.

The independent verifier recomputes from raw artifacts:

1. file hashes, bound-science/built-candidate/built-review/calibration-launch/selection/selection-
   review/manifest-parent/manifest/manifest-receipt/verdict-launch commit identities, the complete
   non-merge calibration and selection ancestry proofs, three exact direct-parent manifest edges,
   and every per-commit path
   allowlists, clean launch states, provenance, and the no-verdict-before-committed-selection-and-
   manifest barriers;
2. the canonical seed grammar, literal quarantine hash, seven test vectors, exact 2,965-tuple
   inventory, uniqueness, root/derived-seed disjointness, and one-call PCG64 consumption contract;
3. exact target balance, trial pairing, prepared-state identity, arm completeness, and budgets;
4. separation of fixed R-panel inference from selected capability inference, with no A_R:H_C
   comparison or selected-arm influence on the R token;
5. both 768-candidate traces, shared innovation tensor, independent means, identical folds,
   objective, validity rules, 25-parameter box, transport counts, row mass, gain, and family-result
   records;
6. dynamics spot-checks and all scores, margins, descriptive intervals, eight-world predicates,
   exact sign/IUT calculations, interventions, abstention metrics, and both finite token sets;
7. mask symmetry and degrees;
8. unshifted W=MASK*exp(beta*S), raw reciprocity, nonnegativity, and row masses;
9. ideal W/d unit row sums and detailed-balance residuals;
10. runtime Wshift/(dshift+EPS) row sums versus dshift/(dshift+EPS);
11. for ideal unshifted A0=W/d, detailed balance and the row-mass inequality sufficient for
   transpose asymmetry; runtime Aeps asymmetry is reported separately;
12. the row shift factors c_i satisfying Wshift_ij=c_i*W_ij, ideal row-scale invariance, and the
   epsilon-modified runtime relation Aeps,shift_ij=W_ij/(d_i+EPS/c_i);
13. norm-error and tangent residual tolerances.

No generated result is accepted directly from the launch worktree. `verdict_artifact_commit` must
be the clean, single-parent direct child of verdict_launch_commit, and its only changes are addition
of content_addressed_wire_results.json and content_addressed_wire_verdict.json. The two verified
artifact receipts must each name verdict_artifact_commit at top level and exactly match those
files. `verdict_receipt_commit` is the next clean, single-parent direct child; its only changes are
those two canonical executor artifact events and the structurally caged packet metadata for the raw
and gate-role verdict records, both moved to verified with exact receipt-derived identity. Stage,
history, next_action, and every other artifact remain byte-identical.

The executor invokes `running` to `adjudicating` from exactly verdict_receipt_commit.
`adjudication_review_commit` is the next clean, single-parent direct child; its only changes are that
transition event, its structurally caged packet stage/history/next_action update, and the assigned
executor's handoff event; every artifact object remains byte-identical. The fresh adjudicator launches ADJUDICATION_VERIFY_ARGV from exactly this
commit. Its referee event has top-level commit=reviewed_commit=adjudication_review_commit and
artifact_receipt_ids equal to the one-element set containing only the gate-role verdict receipt.
The report separately verifies the raw receipt and its exact hash/byte identity against the verdict.

`adjudication_terminal_commit` is the final clean, single-parent direct child. Its only changes are
the exact adjudication report, canonical adjudicator referee event, the policy-valid adjudicator
terminal transition and packet stage/history/next_action update, the artifact-adjudication record's
expected-to-present change under that exact referee event, and the assigned adjudicator's handoff
event; every other artifact object remains byte-identical. A PASS may
move to complete or void only as section 10 specifies; FATAL moves to blocked and accepts no
interpretation. No merge, additional commit, unrelated packet/artifact metadata, source, generated
view, deletion, rename, or existing-file mutation is permitted anywhere in this four-edge verdict
tail. The adjudication report persists and recomputes the tail through adjudication_review_commit
and freezes the one legal prospective terminal delta; it cannot claim knowledge of its future
containing commit. After commit, ADJUDICATION_VERIFY_ARGV is rerun read-only at
adjudication_terminal_commit and, together with `foundationctl check --strict`, recomputes that last
parent edge, name-status/blob SHA-256 set, receipt/event hashes, and packet-field delta. This
post-commit check writes nothing and cannot alter the report or terminal tree.

Frozen numeric residual tolerances are 1e-12 absolute and 1e-10 relative unless a stricter gate is
stated above. The verifier fails closed on a missing required arm, unknown field, nonfinite number,
post-freeze mutation, budget drift, token outside the finite set, or provenance mismatch. E/F/G may
be absent only when their PASS-audited explicit diagnostic-null records exactly satisfy section 3.2;
all other omissions fail closed.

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

1. Author commits this amended candidate while the packet remains REFEREE_BLOCKED.
2. The author-role session records its exact artifact receipt, updates the packet artifact identity,
   and moves REFEREE_BLOCKED to PROPOSED.
3. A fresh preregistration referee reviews the exact candidate commit and receipt set.
4. PASS or PASS-WITH-PUNCHES plus closed punches may move PROPOSED to FROZEN. FATAL moves it to
   REFEREE_BLOCKED.
5. Only then may the builder write rig/verifier bytes and run smoke; the builder cannot run
   CALIBRATION or VERDICT roots. The builder commits the prereg/rig/verifier/smoke/lock bytes as
   bound_science_commit, creates built_candidate.json from that clean identity, then commits and
   receipts the built-candidate artifact without permitting an immutable-science edit anywhere in
   the history; committing that receipt and packet metadata produces clean built_review_commit.
6. A fresh built-rig referee must verify exact built_review_commit, including its receipt-derived
   built_candidate_commit, then write the frozen built-rig report before READY_TO_FIRE.
7. Only the assigned executor, at READY_TO_FIRE and after the three-interval calibration ancestry
   preflight passes, may run the calibration-only selection process. It persists
   bound_science_commit, built_candidate_commit, built_review_commit, calibration_launch_commit,
   and the proof, then commits capability_selection.json as selection_commit and commits its
   receipt as selection_review_commit.
8. A fresh assigned auditor independently verifies the exact selection artifact. A FATAL audit
   permits no token or manifest; the executor moves READY_TO_FIRE to BLOCKED. A receipt-bound PASS
   may include a faithfully verified explicit null family-result record. Committing the exact PASS
   audit report/event, auditor handoff, and phase-local packet update produces
   manifest_parent_commit. Only then may the
   executor create the execution manifest from that identity, commit its exact bytes as
   manifest_commit, commit its receipt as manifest_receipt_commit, perform the clean
   READY_TO_FIRE-to-RUNNING transition from that identity, and commit the transition as
   verdict_launch_commit.
9. Only the executor may then run verdict roots, and only after the manifest-to-launch ancestry
   preflight passes; only the adjudicator may interpret the persisted verdict. No VERDICT PCG64
   generator may be constructed or advanced, and no VERDICT random draw or trial array may be
   materialized, before the selection, execution-manifest, and verdict-launch ancestry barriers
   pass.
   Static construction and SHA-256 hashing of canonical VERDICT preimage bytes for the frozen
   inventory and test-vector checks is required and does not instantiate a generator or consume
   PRNG state.
10. From the persisted verdict_launch_commit the executor launches the prebound run and
    verdict-verifier argv arrays. After both return zero, it commits only raw results and verdict as
    verdict_artifact_commit, commits their two receipts and packet identities as
    verdict_receipt_commit, then commits only its RUNNING-to-ADJUDICATING transition and handoff as
    adjudication_review_commit. A run/verifier, receipt, or ancestry failure instead moves RUNNING
    to BLOCKED and emits no accepted token.
11. The fresh assigned adjudicator launches prebound ADJUDICATION_VERIFY_ARGV read-only with the
    same runtime from exactly adjudication_review_commit, writes
    docs/referee_transcripts/CONTENT_ADDRESSED_WIRE_ARTIFACT_ADJUDICATION_2026-07-18.md, and records
    a PASS/FATAL artifact review whose top-level and reviewed commit are both that identity and
    whose sole bound receipt is the exact gate-role verdict receipt—the only receipt set permitted
    by policy. The report separately verifies the packet's raw-results receipt
    against the raw hash/bytes embedded in that verdict. FATAL moves ADJUDICATING to BLOCKED with no
    accepted interpretation.
12. After a PASS review, VEHICLE-INVALID-CONTENT-WIRE moves ADJUDICATING to VOID; every other valid
    finite R/capability outcome, including negative or inconclusive outcomes, moves it to COMPLETE.
    The report, referee event, transition, and handoff alone form adjudication_terminal_commit.
    This packet does not promote or refute LM-ROUTING-DIRECTIONAL; that claim remains FRONTIER.

No verdict seed has been run while authoring this document. A negative, void, or inconclusive
outcome is retained. Thresholds do not bend, failed worlds are not replaced, and no successor
vehicle is smuggled into this packet.

The next retained-memory question belongs in a separately created and refereed
LM-WIRE-RETAINED-LATCH packet: compact key-only cue, source removal, relaxation, basin/latch
certification, and full stored payload recovery. Nothing here answers it.
