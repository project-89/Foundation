# SEMANTIC EAR → BODY → MOUTH — PREREGISTRATION v1.1

*Repair candidate, 2026-07-11. Packet `LM-SEMANTIC-EAR-MOUTH`. This is a preregistration, not a
result. No rig, scout, smoke, calibration, or verdict from this vehicle existed when these bytes were
written. An independent referee may return **FATAL**; no implementation or compute is authorized before
an exact content-addressed PASS.*

This file supersedes v1 scientifically without modifying it. The receipt-valid v1 remains at
`docs/SEMANTIC_EAR_MOUTH_PREREG.md`, commit `bc70d2c1dbc075f190ca0a074fef8208be488608`, SHA-256
`150239a6edf90adb9fe3ec493d828dc2d0ed8bae203a1cf02d54c119a77b5bee`, and is blocked by the fresh referee
report `docs/referee_transcripts/SEMANTIC_EAR_MOUTH_PREREG_REFEREE_2026-07-11.md` at `16e9ba8`
(`FATAL`, F1–F8). Every repair is explicit below.

Frozen future paths:

- rig: `experiments/ep_kuramoto/semantic_ear_mouth.py`;
- schema: `experiments/ep_kuramoto/semantic_ear_mouth.schema.json`;
- calibration: `experiments/ep_kuramoto/semantic_ear_mouth_calibration.json`;
- verdict: `experiments/ep_kuramoto/semantic_ear_mouth_results.json`;
- modes: `--smoke`, `--calibrate`, and `--run --confirm-verdict`.

The dead rolling-grammar vehicle remains `VEHICLE-INFEASIBLE`: its exact-gradient BPTT ceiling was
`[0.300,0.250,0.150]` at chance `0.25`. It is not repaired, rerun, or rescaled here.

## 0. Frozen question and negative scope

Can one centered local two-settle rule learn both a bounded periodic semantic ear and a physical
two-action mouth, using a reciprocal oscillator body, strongly enough to act correctly on held-out
recombinations of seen semantic atoms in a frozen two-object world?

Three claims and one composite integrity hypothesis are separately adjudicated:

- **EAR-2:** a learned ear beats legal fixed M-1, meaning-blind HASH, frozen UNTRAINED ear, and a
  semantic scramble.
- **SEPARATION-2:** mouth-cut body states organize held-out recombinations by target meaning, and that
  organization is used causally.
- **MOUTH-3:** a trained physical mouth contributes beyond untrained, off, rewired, and depth-zero mouths.
- **COMPOSITE:** the full route survives label, linear-bypass, world-route, and ear-bridge cuts.

A joint PASS is evidence only for this finite synthetic one-step sensorimotor vehicle. It is not evidence
of natural language, syntax acquisition, sequence memory, continual learning, thought, agency, autonomy,
consciousness, scale invariance, resource advantage, or a complete mind. Three symbols are supplied
simultaneously in fixed slots; the episode ends after one externally requested action.

## 1. Exact grounded object

### 1.1 World, action, and consequence

Each episode contains one amber and one teal object. Freeze:

- target `t ∈ {0,1}` (`0=amber`, `1=teal`);
- layout `l ∈ {0,1}` (`0=amber-left`, `1=teal-left`);
- action `a ∈ {0,1}` (`0=LEFT`, `1=RIGHT`);
- correct action `a* = t XOR l`;
- reward `+1` exactly when `a=a*`, otherwise `-1`.

The evaluator alone computes `a*`; it is never an input. Four dedicated world sites receive the fixed
bounded field `w(0)=[+1,-1,-1,+1]` and `w(1)=-w(0)`. Instruction alone and world alone are each exactly
at chance. The action selects a physical side and the evaluator records the consequence.

### 1.2 Seen atoms, held-out compositions

Token order is frozen as

```text
[A0,A1,A2,A3,T0,T1,T2,T3,V0,V1,V2,V3,S0,S1,S2,S3].
```

`A*` and `T*` are four synonyms for amber and teal; `V*` are task-equivalent verbs; `S*` are inert styles.
Templates are exactly:

```text
q=0 [Vv,Ct,c,Ss]   q=1 [Ss,Vv,Ct,c]
q=2 [Ct,c,Ss,Vv]   q=3 [Vv,Ss,Ct,c].
```

A variant is `(t,c,v,s,q)`. The model sees only the flattened `3 x 16` slot-token one-hot array divided
by `sqrt(3)`. It never sees the tuple, residue, or latent target. Enumerate all `2*4^4=512` variants and
freeze

```text
r(c,v,s,q) = (c+v+2*s+q) mod 8
TRAIN   r in {0,1,2,3}   = 256 variants, 512 layout episodes
SELECT  r in {4,5}       = 128 variants, 256 layout episodes
VERDICT r in {6,7}       = 128 variants, 256 layout episodes.
```

Before optimization, assert split disjointness; exact target/layout/action balance; all 16 atoms in every
split; all 48 active slot-token coordinates in every split; and
`active_coords(SELECT ∪ VERDICT) ⊆ active_coords(TRAIN)`. Verdict tests recombination, never unseen
lexeme rows.

### 1.3 Pair identity, OFF, D0, and common noise

The shared counterfactual key is
`pair_id = split || c || v || s || q || model_seed`. Its four `(t,l)` episodes share this id and the same
12 semantic plus four world noise values. Canonical pair rank is lexicographic `(c,v,s,q)` within a split.

All exact physical ties and MOUTH-OFF use `tie_action = pair_rank mod 2`, constant across the four
counterfactuals. Therefore OFF has action accuracy exactly `0.50`, target-flip `0`, and layout-flip `0`.
D0 reads the one content-independent initial mouth state for the model seed; its action is constant across
every pair (or uses the same tie rule on exact equality), so its action accuracy is exactly `0.50` and both
flip metrics are `0`. G0 and G3 assert these identities rather than trusting episode order.

One sensory realization per variant/layout adds independent Gaussian field noise with `sigma=0.02`,
clipped to `[-0.06,0.06]`. Pair counterfactuals share the draw; no noise value encodes `t`, `l`, or `a*`.

### 1.4 Frozen seeds and RNG independence

- calibration model seeds: `C={4101,4102,4103}`;
- verdict model seeds: `V={5101,5102,5103,5104,5105,5106,5107,5108,5109,5110}`;
- mutation/self-test seed: `990099`;
- RNG: NumPy `Generator(PCG64)` only; Python `hash()` forbidden.

For model seed `m`, component code `c`, local id `u`, use
`seed=1_000_000*m+10_000*c+u`, with codes
`1=theta0`, `2=ear-init`, `3=mouth-init`, `5=HASH`, `6=label-shuffle`, `7=noise`,
`8=baseline-init`, `9=rewire-stream`. Codes 1,2,3,5,6,7 always use `u=0`; they are independent of
candidate id. M1 has no RNG. Baseline initializations alone use preregistered `u∈{0,1}`. Noise is consumed
in lexicographic `(variant,layout,field-component)` order. Any other RNG call is invalid.

Candidate id changes only the physical operating tuple `(K,depth,beta,lr)`. It cannot change initial ear,
mouth, HASH, M1, body, label control, or data bytes. This closes treatment-favored RNG selection.

Every physical, EP, FD, BPTT, baseline, metric, and adjudication array/intermediate is IEEE-754 `float64`;
integer ids/seeds are signed 64-bit. Float32, mixed precision, fused reduced-precision kernels, NaN, or
infinity are invalid. The exact autodiff framework/version and deterministic-operation flags are recorded.

Initialization bytes are also frozen, not merely seeded:

- `theta0`: 24 row-major PCG64 draws from `Uniform[-0.05,0.05]`;
- `P0`: 12 x 48 row-major standard-normal draws; normalize each nonzero row to L2 norm exactly `0.10`;
- `J0`: for each action, eight row-major standard-normal draws ordered
  `[Jc[a,0..3],Js[a,0..3]]`; normalize each nonzero eight-vector to norm exactly `0.10`;
- HASH: one 12 x 48 row-major standard-normal matrix; normalize every nonzero row to norm exactly `1`;
- baseline matrices: Glorot uniform
  `[-sqrt(6/(fan_in+fan_out)),+sqrt(6/(fan_in+fan_out))]`, row-major, biases zero; the LINEAR-BYPASS
  ear uses standard-normal rows normalized to `0.10` as P0.

A zero raw norm, wrong layout/order, or initialization projection other than the stated normalization is
`RIG-INVALID-PROVENANCE`.

## 2. Physical vehicle and factorial controls

### 2.1 Reciprocal body

The body has 22 phase rotors: semantic ear `E=0..5`, world `W=6..9`, hidden `H=10..17`, and readout
`R=18..21`. Its undirected graph on `Z_22` has edges `{i,i+1}` and `{i,i+5}`, counted once, each at positive
selected magnitude `K`. Two mouth rotors `M_LEFT=22`, `M_RIGHT=23` make the complete system `N=24`.

```text
H_body(theta;x,l) = -K sum_edges cos(theta_i-theta_j)
  -sum_{i in E}[fc_i(x)cos(theta_i)+fs_i(x)sin(theta_i)]
  -sum_{i in W} w_i(l)cos(theta_i).
```

No directed force, omega tilt, homeostat mutation, carry, archive, or language channel exists during a
contrast. Every episode resets to the same content-independent `theta0 ~ Uniform[-0.05,0.05]^24` for its
model seed. Settle is deterministic gradient descent with
`eta=0.20/(4*K+5.0+1e-12)` and depth `d∈{48,96}`. Every candidate/arm starts from cloned bytes; a depth
prefix, final state, or parameter array may never initialize another candidate, example, arm, or seed.

Each relevant free/nudged energy must be non-increasing within `1e-10`; on SELECT, endpoint median
`||grad H||_inf<=2e-3` and 99th percentile `<=1e-2`. Failure is instrument invalidity.

### 2.2 Learned ear and legal fixed controls

For output rows `k=0..11` (rows `0..5=Pc`, `6..11=Ps`), the LEARNED ear is

```text
f_k(x) = <P_k,x>,                    ||P_k||_2 <= 1.
```

Rows are projected only after updates. The energy is affine in `P`; local sufficient statistics are
`-x_j cos(theta_i)` or `-x_j sin(theta_i)`. No site is hard-clamped.

Ear levels are:

1. **LEARNED:** train `P` by the centered contrast.
2. **M1:** the explicit fixed legal matrix below; never trained.
3. **HASH:** the fixed component-5 `12 x 48` legal random projection defined in §1.4, applied to the same
   slot-token x; no latent tuple/label enters; never trained.
4. **UNTRAINED:** exact component-2 initial `P` bytes, never trained; its mouth trains.

For M1, freeze

```text
q = [+1,-1,+1,-1,+1,-1,-1,+1,-1,+1,-1,+1]
sigma(A*)=-1, sigma(T*)=+1, sigma(V*)=sigma(S*)=0
M1[k,16*slot+token] = q[k]*sigma(token)/sqrt(24).
```

Thus M1 is an explicit `12 x 48` matrix. Every row has 24 nonzero entries of magnitude `1/sqrt(24)`, so
every row norm is exactly one and M1 is a legal LEARNED parameter state. For any registered phrase,
`M1*x = sigma(target)*q/sqrt(72)`, field norm is exactly `1/sqrt(6)`, synonyms/styles have zero within-target
variance, and teal is the negative of amber. G0 enumerates all 512 designs and records, at tolerance
`1e-12` before external noise: matrix bytes/hash, 12 row norms, coordinate extrema, splitwise field-norm min/max, within-target
variance, and target antisymmetry. No direct semantic vector is emitted outside this matrix.

**SCRAMBLED-EAR** applies to the exact calibration LEARNED parent. For permutation `pi`, swap
`Ac <-> T_pi(c)` with the inverse teal mapping, preserving all trained bytes. The lexicographically first
12 of the 24 permutations are evaluated on calibration SELECT; the best null permutation is frozen for
verdict. This grants the null a conservative transform search but no verdict selection.

### 2.3 Physical mouth and paired mouth interventions

Mouth energy is

```text
H_mouth = -sum_{a in {L,R},r in R}
  [Jc[a,r]cos(m_a-theta_r)+Js[a,r]sin(m_a-theta_r)]
H_total = H_body + H_mouth.
```

`Jc,Js` are 16 trainable energy parameters; each action's eight concatenated entries are projected after
updates to the unit ball. Local statistics are `-cos(m_a-theta_r)` and `-sin(m_a-theta_r)`. Action scores
are `cos(m_L),cos(m_R)`. For correct action `y`,

```text
C(m;y)=log(exp(cos m_L)+exp(cos m_R))-cos(m_y)
H_nudged(lambda)=H_total+lambda*C, lambda in {+beta,-beta}.
```

For each ear, first train one parent with a TRAINED mouth. Paired post-fit states use exactly the same
selected ear/body:

- **UNTRAINED-MOUTH:** restore exact component-3 initial `J` bytes, reset and settle;
- **MOUTH-OFF:** cut all `R–M` bonds and emit the frozen pair action;
- **D0:** no dynamics; use the content-independent initial mouth action;
- **REWIRED-MOUTH-RESETTLE:** for each ear parent, a component-9 stream assigns each episode a nonidentity permutation of
  the four R endpoint labels; reconnect unchanged J, reset, and re-settle. Twelve streams are tried on
  calibration SELECT separately for that ear, and its best null stream freezes for verdict.

REWIRED preserves the multiset of J values and examples, not body or mouth phase marginals. It is a
wiring-and-resettle intervention, not a post-settle phase shuffle.

### 2.4 Mouth-cut primary geometry and route cuts

Primary SEPARATION-2 geometry is measured after **MOUTH-CUT**: set every `J=0`, remove mouth feedback,
reset the common theta0, and settle `H_body` at the globally selected `(K,depth)`. The geometry vector is
`[cos(theta_{H∪R}),sin(theta_{H∪R})]`. This identical procedure is used for every ear level; trained
mouth bytes cannot create its clusters. Geometry under each trained mouth is reported separately as
`G_joint` and can never fire SEPARATION-2.

Two route interventions use exact LEARNED/TRAINED bytes:

- **WORLD-CUT:** remove the complete world field including its noise;
- **EAR–BODY-CUT:** zero every circulant edge crossing from E to its complement, preserving within-E
  bonds and fields.

Neither retrains or reselects. Each must lose action and flip margins for composite PASS.

## 3. Local update, global selection, and bypasses

### 3.1 Centered local update

For each full TRAIN batch, settle `H_total`; clone its endpoint into `H_total+beta*C` and
`H_total-beta*C`; average owned sufficient statistics across independent episodes; then

```text
g_p = (stat_p(+beta)-stat_p(-beta))/(2*beta)
p <- Project[p - lr*(g_p + 1e-4*p)].
```

All three instruction tokens and the world frame are present in the same additive field and receive one
task nudge. During a contrast, input, layout, noise, theta0, K, J used to form C, overlay, homeostat, and
all non-nudge bytes are frozen. Receipts assert `overlay=false`, `homeostat_mutation=false`, `carry=false`.

This is a finite-depth deterministic T=0 estimator. The kernel theorem proves exact finite-Gibbs EP under
its premises; it does not prove this runtime estimator. Any positive is empirical only.

### 3.2 One common physics cell

Candidate `j=0..11` is the complete lexicographic product

```text
K in [0.30,0.90,1.50]
depth in [48,96]
beta = 0.05
lr in [0.01,0.03].
```

All candidates share identical initial/data/control bytes. SAME-VEHICLE BPTT uses the identical raw input,
graph, finite dynamics, ear, mouth, loss, bounds, TRAIN/SELECT split, 16 epochs, and `1e-4` decay; only exact
reverse-mode differentiation through the unroll replaces the local contrast. BPTT uses the same
full-batch update `p <- Project[p-lr*(g_BPTT+1e-4*p)]`; it receives no Adam, minibatch, early stopping, or
extra optimizer state.

BPTT selects one global `j*` by calibration-seed mean SELECT action accuracy, then worst flip accuracy,
then TRAIN loss, then lower id. Every physical parent
`{LEARNED,M1,HASH,UNTRAINED,LABEL-SHUFFLE}` uses exactly `j*`. No physical arm gets private K/depth/lr or
RNG selection. Verdict seeds train only `j*` on TRAIN and never evaluate SELECT.

LABEL-SHUFFLE uses component-6 RNG to rank indices separately within true-0/true-1 TRAIN strata, flips the
first half of each, and therefore remains exactly balanced with exactly 0.50 label agreement. SELECT and
VERDICT labels remain correct.

### 3.3 Nonphysical nulls and ceilings

Each baseline receives the same TRAIN/SELECT variants and exactly 12 calibration candidates over
`lr={1e-4,3e-4,1e-3}`, `weight_decay={0,1e-4}`, and initialization `u∈{0,1}`, for 200 epochs:

- **DIRECT-LINEAR:** affine two-action readout on raw `[x,w]`, no interaction;
- **CONVENTIONAL-MLP:** `64-ReLU-64-ReLU-2` on raw `[x,w]`;
- **LINEAR-BYPASS:** a bounded `12 x 48` ear plus affine two-action head on `[ear(x),w]`, no oscillator;
- **BILINEAR-BYPASS-CEILING:** affine two-action head on exact
  `[x,w,vec(x outer w)]` features (`48+4+192=244`), no oscillator.

LINEAR-BYPASS is an honestly algebraically linear no-body null and remains a must-beat composite control.
BILINEAR-BYPASS must clear the informativeness gate and is always reported as a nonlinear ceiling; the
physical system is not required to beat it, and no efficiency claim follows from either ordering.

All four minimize mean two-action log-sum-exp cross-entropy in one full batch using classic Adam with
`beta1=0.9`, `beta2=0.999`, `epsilon=1e-8`, standard bias correction, zero moments, and no early stopping.
Candidate weight decay is coupled L2 added to weight gradients; biases are not decayed. LINEAR-BYPASS ear
rows are projected to the unit ball after every Adam update; no other baseline weight is projected.

## 4. Gate precedence and exact gradient ruler

Precedence is absolute:

1. provenance failure → `RIG-INVALID-PROVENANCE`;
2. G0A failure → `VEHICLE-INFEASIBLE-GENERATOR-OR-RULER`;
3. GB projection exceeds budget → `VEHICLE-INFEASIBLE-BUDGET`;
4. G0B failure → `VEHICLE-INFEASIBLE-GENERATOR-OR-RULER`;
5. G1 failure → `VEHICLE-INFEASIBLE-SAME-PHYSICS-BPTT`;
6. G2 failure → its named `RIG-INVALID-*` token;
7. G3 failure → `RIG-INVALID-G3-SELFTEST`;
8. only then may physical calibration and verdict tokens run.

No lower-precedence token may overwrite an earlier failure.

### G0A — structural generator and analytic controls

Assert all §1 counts/coverage/hashes; oracle accuracy `1.0`; exact instruction-only/world-only label
balance; the complete M1 legal-class census; OFF/D0 paired identities; and byte-stable planted geometry
fixtures. Also record HASH row norms and full-design field-norm extrema and assert every row is legal.
No optimizer runs in G0A.

### GB — pre-campaign complete budget projection

GB runs before the full BPTT sweep, using fixed worst-case candidate `j=11` at depth 96 and initial
parameter bytes. Time three machinery-only repetitions and take the maximum for: one batch-512
free/plus/minus parent settle; one batch-512 BPTT forward+backward; one batch-256 five-point ear
coordinate; one batch-256 five-point mouth coordinate; one epoch of every baseline family; and one
representative write/read/SHA checkpoint.

Project the exact counts in §7. For every BPTT unit use
`max(measured_forward_plus_backward, 3*measured_forward)` so backward is charged at least `2 x` forward;
multiply total compute and I/O by `1.25`; require calibration `<=90 min`, verdict `<=180 min`. Timing
values are instrument-only. Failure emits the budget token before the 12-cell sweep; grids, seeds, epochs,
coordinates, or arms cannot shrink.

### G0B — empirical ruler and bypass pre-cert

On every calibration seed, DIRECT-LINEAR and LINEAR-BYPASS scores must each lie in `[0.47,0.53]`; MLP and
BILINEAR-BYPASS SELECT action must be `>=0.95` and flip `>=0.90`.
A planted semantic cluster must give geometry gap `>=0.50`; iid Gaussian must give `|gap|<=0.05`.

### G1 — exact same-vehicle BPTT

At calibration seed `4101`, candidate `j=0`, epoch-zero physical initialization, full 256-example SELECT
batch, common theta0/noise, and mean free-settled task cost C with decay/projection excluded, compare the
same 32 ear ids later enumerated in G2 and all 16 mouth coordinates. Temporary unconstrained five-point FD
at `h=1e-4` must match reverse-mode BPTT:
cosine `>=0.99999`, relative L2 error `<=1e-4`, sign agreement `>=0.99`, block norm `>1e-6`. SAME-VEHICLE
BPTT then selects `j*` and must reach mean SELECT action `>=0.90`, every seed `>=0.85`, and mean worst-flip
`>=0.85`. No margin over a known-linear bypass is part of G1.

### G2 — selected-cell local estimator

G2 runs at `j*` on **every** calibration seed. Starting from frozen initialization, train LEARNED by local
EP for exactly four full-TRAIN epochs; hash this `EP-EPOCH-4` checkpoint. Evaluate gradients on the entire
256-example SELECT batch from common theta0/noise. The differentiated objective is mean free-settled task
cost `C`; decay and projection are excluded from all three compared gradients.

Compare:

```text
g_BPTT = exact reverse-mode derivative through selected finite unroll
g_FD   = five-point derivative [f(-2h)-8f(-h)+8f(h)-f(2h)]/(12h), h=1e-4
g_EP   = centered local sufficient-statistic contrast at selected beta.
```

FD perturbations are temporary unconstrained coordinate probes: do not project/retrain; restore exact
checkpoint bytes after every evaluation. Require BPTT-vs-FD cosine `>=0.99999`, relative error `<=1e-4`,
sign `>=0.99`; EP vs each reference cosine `>=0.95`, relative error `<=0.25`, sign `>=0.90`; reference
block norm `>1e-6`; settle and scheduler gates pass.

Ear coordinate ids are exactly:

- for every output row `k=0..11`, `(k, slot=k mod 3, token=A[k mod 4])` and
  `(k, slot=(k+1) mod 3, token=T[(k+1) mod 4])` (24);
- for `k=0..3`, `(k, slot=(k+2) mod 3, token=V[k])` (4);
- for `k=4..7`, `(k, slot=(k+2) mod 3, token=S[k-4])` (4).

Mouth coordinates are all 16 `(Jc/Js,action,readout-site)` entries. The materialized 32+16 ids and hashes
must match this formula.

Constant-cost null: on the same checkpoints/batch, replace `C` by literal zero. Plus/minus states must be
byte-identical, full EP and BPTT block norms `<=1e-10`, and five-point FD at sentinel ids
`ear={first,last}`, `mouth={first,last}` must be `<=1e-10`. A phantom gradient emits
`RIG-INVALID-LOCAL-GRADIENT`. Other failures emit `RIG-INVALID-SETTLE` or `RIG-INVALID-SCHEDULER`.

### G3 — reachability and mutation battery

Planted summaries must reach every gate, every axis branch, and the composite PASS/PARTIAL branches.
Mutations must be rejected for: overlapping split; missing train coordinate; M1 row norm/gain/antisymmetry;
illegal HASH row;
candidate-dependent arm RNG; aliased candidate state; max-depth carry; selected `j*` omitted from G2;
changed G2 checkpoint/epoch/batch/id/h/objective; constant-null phantom gradient; overlay-on; sign flip;
extra transform candidate; BILINEAR promoted to must-beat; mouth-on primary geometry; missing fourth Holm
hypothesis; REWIRED mislabeled phase-preserving; OFF/D0 reindexed across a pair; changed verdict label;
float32/mixed precision; changed BPTT or baseline optimizer; dirty prereg; changed adjudicator; or missing
artifact field. Any unexpected mutation survival emits
`RIG-INVALID-G3-SELFTEST` and stops.

## 5. Frozen metrics and multiplicity

Primary action accuracy uses 256 balanced VERDICT episodes per seed. Target-flip and layout-flip are
computed separately from shared pair ids; registered flip is their minimum.

Primary geometry `G_cut` uses MOUTH-CUT states, within each layout:
`mean(cosine | same target,different surface)-mean(cosine | opposite target)`, then averages layouts.
`G_joint` under trained mouth is diagnostic only.

Thresholds:

```text
DELTA_ACTION=0.05      DELTA_FLIP=0.05      DELTA_GEOMETRY=0.10
USEFUL_ACTION=0.80     USEFUL_FLIP=0.75     USEFUL_GEOMETRY=0.15
NONINFERIOR_M1=0.03    ALPHA_FAMILY=0.01
```

For each paired difference report all ten seed values and exhaustive one-sided sign-permutation p over
`2^10`. A required margin passes only with mean `>=DELTA`, at least 9/10 positive differences, and its
test passes Holm. Named null sets are collapsed pointwise per seed before averaging. Required metrics form
an intersection-union test whose claim p is their maximum.

Exactly four positive hypotheses enter Holm at family alpha `0.01`:

1. `p_EAR=max(p_action_fixed,p_flip_fixed,p_action_scramble_drop,p_flip_scramble_drop)`;
2. `p_SEPARATION=max(p_Gcut_fixed,p_EAR)`;
3. `p_MOUTH=max(p_action_mouth_nulls,p_flip_mouth_nulls)`;
4. `p_COMPOSITE=max(p_action_route_nulls,p_flip_route_nulls)`.

Sort `(p,id)` lexicographically and apply Holm thresholds `0.01/4`, `0.01/3`, `0.01/2`, `0.01` in order,
with stop-on-first-failure. Composite route nulls are pointwise
`max(LINEAR-BYPASS,DIRECT-LINEAR,LABEL-SHUFFLE,WORLD-CUT,EAR–BODY-CUT)`; mouth nulls are pointwise
`max(UNTRAINED-MOUTH,MOUTH-OFF,REWIRED-MOUTH-RESETTLE,D0)`; fixed ear nulls are
`max(M1,HASH,UNTRAINED)`. BILINEAR, MLP, and SAME-VEHICLE BPTT are ceilings, outside must-beat sets.

Partial/negative tokens cannot promote a claim and do not escape this family through a different p-value.
No pooled-example, standard-error-only, best-seed, or post-calibration threshold can fire a token.

## 6. Exhaustive scientific tokens

After all gates pass, evaluate each axis top-to-bottom; last branch is exhaustive.

### EAR-2

- `EAR-2-PASS`: LEARNED/TRAINED is useful; beats pointwise `max(M1,HASH,UNTRAINED)` in action/flip;
  SCRAMBLED loses action/flip; `p_EAR` passes Holm.
- `EAR-2-MATCHES-LEGAL-M1`: LEARNED is useful, within `NONINFERIOR_M1`, beats HASH/UNTRAINED and its
  scramble, but lacks the M1 superiority margin; partial only.
- `EAR-2-LEGAL-M1-STANDS`: legal M1 is useful and resolved better than LEARNED.
- `EAR-2-RANDOM-OR-HASH-STANDS`: LEARNED is not useful or a useful random/hash ear is resolved better.
- `EAR-2-MEANING-NOT-CAUSAL`: raw accuracy rises but scramble or flip survives/fails.
- `EAR-2-UNRESOLVED`: residual.

### SEPARATION-2

- `SEPARATION-2-PASS`: LEARNED `G_cut>=USEFUL_GEOMETRY`, beats pointwise fixed-ear `G_cut` by
  `DELTA_GEOMETRY`, causal EAR conditions pass, and `p_SEPARATION` passes Holm.
- `SEPARATION-2-GEOMETRY-WITHOUT-USE`: mouth-cut geometry passes without causal action.
- `SEPARATION-2-USE-WITHOUT-GEOMETRY`: action passes without mouth-cut geometry.
- `SEPARATION-2-FAIL`: G_cut is nonpositive on at least 9/10 seeds or resolved worse than fixed ears.
- `SEPARATION-2-UNRESOLVED`: residual.

### MOUTH-3

- `MOUTH-3-PASS`: under LEARNED ear, TRAINED mouth is useful and beats pointwise mouth nulls in
  action/flip; `p_MOUTH` passes Holm.
- `MOUTH-3-PASS-ONLY-WITH-LEGAL-M1`: same passes only under M1; partial.
- `MOUTH-3-INERT`: BPTT was informative but trained mouth is resolved no better than mouth nulls.
- `MOUTH-3-UNRESOLVED`: residual.

Composite is `SEMANTIC-EAR-MOUTH-PASS` only when all three axes PASS, full action/flip beats the pointwise
route-null maximum, and `p_COMPOSITE` passes Holm. Otherwise emit
`SEMANTIC-EAR-MOUTH-PARTIAL(<exact-axis-tuple>)`. Always report BPTT, MLP, BILINEAR ceiling gaps and
`G_joint`; none establishes efficiency or language.

## 7. Complete compute ledger and stop rules

All trajectory-step calls below advance a vectorized batch; batch size is stated. At maximum depth 96:

| component | frozen maximum |
|---|---:|
| 12-cell BPTT forward calls, 3 seeds, 16 epochs | `41,472` at batch 512 |
| BPTT backward assumption | `2.0 x` its forward time, so `124,416` forward-equivalent total |
| G1 five-point FD, 48 coords x4 points at j=0 depth48 | `9,216` at batch 256 |
| G1 BPTT reference | `48` at batch 256 plus backward cost |
| 12-cell BPTT SELECT scoring after training | `3*(6*48+6*96) = 2,592` at batch 256 |
| G2 EP-EPOCH-4 checkpoint construction | `3*4*3*96 = 3,456` at batch 512 |
| G2 positive FD, 48 coords x4 points x3 seeds | `55,296` at batch 256 |
| G2 positive EP/BPTT forward settles | `1,152` at batch 256 plus backward cost |
| G2 constant-null FD/EP/BPTT | `5,760` at batch 256 plus backward cost |
| five physical calibration parents | `5*3*16*3*96 = 69,120` at batch 512 |
| SCRAMBLED selection | `12*3*96 = 3,456` at batch 256 |
| REWIRED selection for four ear parents | `4*12*3*96 = 13,824` at batch 256 |
| other exact calibration scoring: 5 parents +4 untrained mouths +4 mouth cuts +2 route cuts | `15*3*96 = 4,320` at batch 256 |
| five physical verdict parents | `5*10*16*3*96 = 230,400` at batch 512 |
| verdict scoring: 5 parents +4 untrained mouths +4 rewired +4 mouth cuts +scramble +2 route cuts | `20*10*96 = 19,200` at batch 256 |

Four baseline families add exactly `4*12*3*200=28,800` calibration batch optimizer steps and
`4*10*200=8,000` verdict steps. Maximum content-addressed checkpoint/artifact operations are 256
calibration and 128 verdict roundtrips. GB measures all kernel, autodiff, optimizer, and I/O units,
projects these exact counts with 25% overhead, and owns the only budget decision.

Smoke is machinery-only after prereg PASS. Builder stops after smoke for distinct built-rig review.
Calibration stops on any gate token. No rerolls, substitute seeds, larger bodies, relaxed thresholds,
reduced grids, or third vehicle family exist inside v1.1. Verdict requires exact reviewed source/prereg
commits and calibration PASS. Executor cannot be author, builder, referee, or adjudicator. Resume is only
from byte-hashed completed-unit artifacts; no partial state may silently enter another unit.

## 8. Required provenance

Calibration/verdict refuse unless prereg and rig are tracked, clean, and exact reviewed blobs. Append-only
schema-valid JSON must include:

- repo/prereg/rig/config/adjudicator commits, SHA-256, bytes, dirty=false;
- command, environment/autodiff versions, float64/determinism flags, platform, UTC times, runtime, exit status;
- variant, split, pair, data, noise and seed hashes;
- M1 and HASH full matrices/legal censuses and initialization bytes;
- candidate table, common RNG checks, every BPTT candidate metric and global j* trace;
- checkpoint/parameter/trajectory hashes and non-alias/carry receipts;
- GB timing units, exact count projection, backward/I/O/overhead arithmetic;
- G0A/GB/G0B/G1–G3 raw checks, exact G2 ids/state/batch/h/vectors, constant null and scheduler receipts;
- per-example actions/rewards for every arm/cut, G_cut and diagnostic G_joint;
- all ten seed estimands, pointwise null maxima, four p-values, Holm trace, and exact tokens.

Scientific promotion additionally requires Git blob identity, durable artifact event, verification command,
and independent adjudication. Chat, bus messages, smoke, calibration, or referee prose alone are not
scientific evidence.

## 9. Fresh referee attack surface

The rereferee must try to return FATAL, including:

1. recompute the M1 row/gain bound and full 512-design census;
2. prove candidate id cannot select arm-specific RNG or fixed-control representations;
3. reproduce G2's selected j*, checkpoint, full batch, 32+16 ids, h, objective, boundary rule, and null;
4. verify LINEAR is honestly incapable and BILINEAR is a ceiling, never a must-beat null;
5. verify only mouth-cut geometry fires SEPARATION and trained-mouth geometry is diagnostic;
6. recompute every trajectory/autodiff/baseline/I/O budget term and GB precedence;
7. execute G3 failure, budget precedence, four-hypothesis Holm, and every terminal branch;
8. verify REWIRED makes no phase-marginal claim and OFF/D0 share pair ids with exact behavior;
9. verify float64 plus physical/BPTT/baseline optimizer bytes are frozen and mutation-tested;
10. confirm no PASS sentence escapes the finite one-step nonlanguage scope.

Any substantive change creates v1.2 and requires a new receipt/review. A clean FATAL remains a successful
instrument outcome; no threshold bends to save the vehicle.
