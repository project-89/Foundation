# SEMANTIC EAR → BODY → MOUTH — PREREGISTRATION v1.2

*Second repair candidate, 2026-07-11. Packet `LM-SEMANTIC-EAR-MOUTH`. This is a preregistration, not a
result. No rig, scout, smoke, calibration, or verdict from this vehicle existed when these bytes were
written. An independent referee may return **FATAL**; no implementation or compute is authorized before
an exact content-addressed PASS.*

This file supersedes v1.1 scientifically without modifying either earlier artifact. The receipt-valid v1 remains at
`docs/SEMANTIC_EAR_MOUTH_PREREG.md`, commit `bc70d2c1dbc075f190ca0a074fef8208be488608`, SHA-256
`150239a6edf90adb9fe3ec493d828dc2d0ed8bae203a1cf02d54c119a77b5bee`, and is blocked by the fresh referee
report `docs/referee_transcripts/SEMANTIC_EAR_MOUTH_PREREG_REFEREE_2026-07-11.md` at `16e9ba8`
(`FATAL`, F1–F8). The immutable v1.1 remains at
`docs/SEMANTIC_EAR_MOUTH_PREREG_V1_1.md`, scientific commit
`b91e15126b7c3987e70f1013d1beefb474bb59c9`, SHA-256
`15bffb88a30d9f55c07b9226446594f481909de2a69f4759480b146a47fe11ea`, 30,522 bytes. A second fresh
referee found its remaining F1–F6 under-specifications: metric-private selection, incomplete rewire and
label-shuffle RNG contracts, non-algebraic token prose, two omitted baseline-forward budget terms,
ambiguous geometry pair weights, and ambiguous baseline noise carriers. This v1.2 repairs exactly those
defects. Packet/artifact/referee receipts are append-only lifecycle records outside these scientific bytes.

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
There are exactly 128 TRAIN and 64 SELECT and 64 VERDICT pair ids. Within a split, canonical episode order
is `(pair_rank,t,l)` with `t` then `l` varying fastest, and canonical episode index is
`e(r,t,l)=4*r+2*t+l`. All per-example arm arrays use this order.

All exact physical ties and MOUTH-OFF use `tie_action = pair_rank mod 2`, constant across the four
counterfactuals. Therefore OFF has action accuracy exactly `0.50`, target-flip `0`, and layout-flip `0`.
D0 reads the one content-independent initial mouth state for the model seed; its action is constant across
every pair (or uses the same tie rule on exact equality), so its action accuracy is exactly `0.50` and both
flip metrics are `0`. G0 and G3 assert these identities rather than trusting episode order.

One sensory realization per pair adds independent Gaussian field noise with `sigma=0.02`, clipped
to `[-0.06,0.06]`. Write the first 12 values as `nu_E∈R^12`, in field-row order `Pc[0..5],Ps[0..5]`,
and the last four as `nu_W∈R^4`, in world-site order. The physical semantic field is exactly
`P*x+nu_E`; the physical world field is `w_tilde=w(l)+nu_W`. All four `(t,l)` counterfactuals with a
fixed pair id share the identical 16-value row: neither changing target nor changing layout changes
noise; only the deterministic `w(l)` term changes on a layout flip. No noise value encodes `t`, `l`, or
`a*`.

### 1.4 Frozen seeds and RNG independence

- calibration model seeds: `C={4101,4102,4103}`;
- verdict model seeds: `V={5101,5102,5103,5104,5105,5106,5107,5108,5109,5110}`;
- mutation/self-test seed: `990099`;
- RNG: NumPy `Generator(PCG64)` only; Python `hash()` forbidden.

For model seed `m`, component code `c`, local id `u`, use
`seed=1_000_000*m+10_000*c+u`, with codes
`1=theta0`, `2=ear-init`, `3=mouth-init`, `5=HASH`, `6=label-shuffle`, `7=noise`,
`8=baseline-init`, `9=rewire-stream`. Codes 1,2,3,5,6,7 always use `u=0`; they are independent of
candidate id. M1 has no RNG. Baseline initializations use the candidate's preregistered `u∈{0,1}`.

Component 7 makes exactly one call per model seed:

```text
R7 = Generator(PCG64(seed(m,7,0))).standard_normal(size=(256,16), dtype=float64)
NOISE = clip(0.02*R7, -0.06, +0.06)
```

The first axis is the global lexicographic rank of `(c,v,s,q)` over all `4^4=256` tuples and the second is
`[nu_E[0..11],nu_W[0..3]]`. Split rows are gathered without reordering; target and layout both duplicate
the row. No draw is skipped, replayed, split-resampled, candidate-resampled, or
arm-resampled. The raw `R7`, clipped `NOISE`, split pair-noise tables, and duplicated episode-noise tables
are C-contiguous `<f8` and separately SHA-256 hashed.

Component 6 makes exactly one raw call on the canonical 512 TRAIN episodes:

```text
R6 = Generator(PCG64(seed(m,6,0))).bit_generator.random_raw(size=(512,))  # uint64
```

For each true action stratum `y∈{0,1}`, sort its 256 canonical episode indices by the exact ascending key
`(R6[i],i)`; flip the labels of ranks `0..127` and retain ranks `128..255`. Thus each stratum changes
exactly 128 labels, total label agreement is exactly `0.50`, and balance remains exact. The one draw array,
two 256-entry ordered stratum-index arrays, one 256-entry sorted flip-index array, one 512-byte Boolean
mask with exactly 256 true entries, and 512 shuffled labels are C-order little-endian (`<u8`, `<i8`,
`<i8`, one byte per Boolean, `<i8`) and hashed; the flip-index array is the ascending numeric sort of the
concatenated 128 selected indices from stratum 0 and 128 from stratum 1. A raw-draw tie is broken only by
lower canonical episode index.

Component 9 uses parent ids `LEARNED=0,M1=1,HASH=2,UNTRAINED=3`, stream ids `s=0..11`, split ids
`SELECT=1,VERDICT=2`, and local id `u=1000*parent_id+10*s+split_id`. For each `(m,parent,s,split)`, make
exactly one call

```text
Q = Generator(PCG64(seed(m,9,u))).integers(
      low=0, high=23, size=(n_pair,), dtype=int64, endpoint=False)
```

where `n_pair=64` for SELECT and VERDICT. Define `PERM23` exactly as
`tuple(p for p in itertools.permutations((0,1,2,3)) if p != (0,1,2,3))` under the Python standard
library's lexicographic input order; its `<i8` C-order SHA-256 is
`5c2322484458ecd1d7c408a762b225dc81940767266b3ad681769e2ce0331969`. Pair rank `r` uses
`pi=PERM23[Q[r]]` and reattaches unchanged coefficient endpoint `J[...,k]` to body readout rotor
`R[pi[k]]`. The inverse convention is forbidden. The same `pi` is used for all four `(t,l)` episodes of
that pair id. The 64 draws, materialized `64 x 4` permutation array, and `256 x 4` episode-expanded array
are `<i8` C-order and hashed. No rejection sampling, shuffle call, identity substitution, per-episode draw,
or second RNG call exists.

Any other RNG call or consumption order is invalid.

Physical candidate id changes only the operating tuple `(K,depth,beta,lr)`. It cannot change initial ear,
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
  -sum_{i in E}[(fc_i(x)+nu_E[i])cos(theta_i)]
  -sum_{i in E}[(fs_i(x)+nu_E[6+i])sin(theta_i)]
  -sum_{i in W} w_tilde_i(l)cos(theta_i).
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
12 of the 24 permutations are evaluated on calibration SELECT; the single §3.4 winner is frozen for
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
  calibration SELECT separately for that ear, and its single §3.4 winner freezes for verdict.

REWIRED preserves the multiset of J values and examples, not body or mouth phase marginals. It is a
wiring-and-resettle intervention, not a post-settle phase shuffle.

### 2.4 Mouth-cut primary geometry and route cuts

Primary SEPARATION-2 geometry is measured after **MOUTH-CUT**: set every `J=0`, remove mouth feedback,
reset the common theta0, and settle `H_body` at the globally selected `(K,depth)`. The geometry vector is
`[cos(theta_{H∪R}),sin(theta_{H∪R})]`. This identical procedure is used for every ear level; trained
mouth bytes cannot create its clusters. Geometry under each trained mouth is reported separately as
`G_joint` and can never fire SEPARATION-2.

The VERDICT geometry pair arrays are materialized before any state is scored. With local verdict episode
index `e(r,t,l)=4*r+2*t+l`, for each layout `l` construct in the written nested-loop order:

```text
S_l = [(e(r,t,l),e(s,t,l)) for t in [0,1]
                              for r in range(64) for s in range(r+1,64)]
X_l = [(e(r0,0,l),e(r1,1,l)) for r0 in range(64) for r1 in range(64)]
M_l = [(e(r,0,l),e(r,1,l)) for r in range(64)]
```

`S_l` has 4,032 **unordered**, distinct-surface, same-target pairs; reverse pairs and self-pairs are absent.
`X_l` has 4,096 target-oriented **all-cross** pairs; it includes the 64 matched-surface pairs `M_l` but
never adds their reverse orientation. `M_l` is recorded as a diagnostic subset only: G_cut uses all of
`X_l`, not matched-only contrasts. All index arrays are C-order `<i8`. Freeze these SHA-256 values:

| array | layout 0 | layout 1 |
|---|---|---|
| `S_l` | `c0c9239aa10f0d51579b0c465121dcdc7a0d5d5077522d17cdad79eb4e150731` | `d7c68273c532793f9593875d3390407c2a98b1aeb2b3ce89358d316a137b0104` |
| `X_l` | `bf8d6b1a31673a0dccf136b8dee8c8e7ce0906bbc2b377c6e4eb12837e3f7646` | `38bce3cd1053543c8008f677600f1ba16ca5b80aeb9f24b666c202a10c40ad26` |
| `M_l` | `ef50243d768f62e2ab4f9a175909842d05fd70985409d04471c1d29490c9a9eb` | `b075eff539c03b8a49704b18ac1368a49a82c1467003ce6b4f63a691959801b4` |

Weights are C-order `<f8`: `wS=full(4032,1/4032)`, SHA-256
`15eafdea1e55e6e0355c5dda566aa8ae8717dbda870e66a74819f37a49e432a4`; `wX=full(4096,1/4096)`,
SHA-256 `e10c380eb61db0a578df4851abb1fb37be07e34dacf8189b86eb2c171f049ea4`; diagnostic
`wM=full(64,1/64)`, SHA-256 `25493ecc62734a68fad443881a595d122cb7a93ddf9d07e5ec2060baf84f03fd`.
Layout weights are exactly `<f8 [0.5,0.5]>`, SHA-256
`606e5166986dd9f186277d16e3d18bae3887a944a829487b59fd8672bbb20251`. Materialize
`g_i=v_i/||v_i||_2` from the written cosine/sine geometry vector `v_i`; its norm is positive (indeed
`sqrt(12)` up to float64 rounding) or provenance fails. Seedwise

```text
G_cut = sum_l 0.5 * (sum_(i,j in S_l) wS*cos(g_i,g_j)
                     - sum_(i,j in X_l) wX*cos(g_i,g_j)).
```

No stochastic subsampling, ordered doubling, class-size reweighting, matched-only replacement, diagonal
deletion from `X_l`, or seed pooling is permitted. G0A regenerates and hashes all arrays and weights.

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

The lists are traversed left to right by `itertools.product(K,depth,beta,lr)`, so the rightmost `lr`
varies fastest and `j=11` is `(1.50,96,0.05,0.03)`.

All candidates share identical initial/data/control bytes. SAME-VEHICLE BPTT uses the identical raw input,
graph, finite dynamics, ear, mouth, loss, bounds, TRAIN/SELECT split, 16 epochs, and `1e-4` decay; only exact
reverse-mode differentiation through the unroll replaces the local contrast. BPTT uses the same
full-batch update `p <- Project[p-lr*(g_BPTT+1e-4*p)]`; it receives no Adam, minibatch, early stopping, or
extra optimizer state.

BPTT selects one global `j*` by the exact one-winner rule in §3.4. Every physical parent
`{LEARNED,M1,HASH,UNTRAINED,LABEL-SHUFFLE}` uses exactly `j*`. No physical arm gets private K/depth/lr or
RNG selection. Verdict seeds train only `j*` on TRAIN and never evaluate SELECT.

LABEL-SHUFFLE uses the component-6 raw-ranking transform in §1.4 and therefore remains exactly balanced
with exactly 0.50 label agreement. SELECT and VERDICT labels remain correct.

### 3.3 Nonphysical nulls and ceilings

Each baseline receives the same TRAIN/SELECT episodes and exact pair-shared sensory bytes. For every
model seed and split, construct these C-order `<f8` tensors in canonical episode order:

```text
s       = [x[0..47], nu_E[0..11]]                              # 60
z_raw   = [x[0..47], nu_E[0..11], w_tilde[0..3]]               # 64
z_LB(P) = [P*x + nu_E, w_tilde]                                # 16
z_BI    = [s[0..59], w_tilde[0..3], vec_C(s outer w_tilde)]    # 304
```

`vec_C` orders `(s_i*w_tilde_j)` by `i=0..59`, then `j=0..3` fastest. Thus `z_raw` has shapes
`(512,64)/(256,64)/(256,64)` on TRAIN/SELECT/VERDICT; `z_LB` has
`(512,16)/(256,16)/(256,16)` after its current bounded ear; and `z_BI` has
`(512,304)/(256,304)/(256,304)`. DIRECT-LINEAR and MLP receive `z_raw`; LINEAR-BYPASS receives only
`z_LB(P_b)` where `P_b` is its learned bounded `12 x 48` ear; BILINEAR receives only `z_BI`. Every one of
the 12 semantic and four world-noise bytes therefore reaches every baseline: semantic noise is explicit
in raw/bilinear inputs and added after `P_b` for LINEAR-BYPASS; world noise appears only inside
`w_tilde=w(l)+nu_W`. No baseline receives a clean `w(l)`, a noiseless private view, a resampled draw, a
target/layout tuple, or the correct action.

Before optimization, hash per `(model_seed,split)` the source `x`, pair-noise, episode-expanded noise,
`w_tilde`, `s`, `z_raw`, and `z_BI` tensors as SHA-256 of C-order bytes after explicit conversion to
little-endian `<f8`. At each LINEAR-BYPASS evaluation also record separate SHA-256 values for the
`<f8` C-order `P_b` bytes and the resulting `<f8` C-order `z_LB` bytes.
All 12 candidates within a family must have identical source tensor hashes; physical and baseline arms
must have identical pair-noise hashes. Any shape, column order, duplication, omission, clean/noisy-world
substitution, independent noise draw, or hash mismatch is `RIG-INVALID-PROVENANCE`.

Each baseline has exactly 12 calibration candidates over
`lr={1e-4,3e-4,1e-3}`, `weight_decay={0,1e-4}`, and initialization `u∈{0,1}`, for 200 epochs:

- **DIRECT-LINEAR:** affine `64 -> 2` readout on `z_raw`, no interaction;
- **CONVENTIONAL-MLP:** `64-ReLU-64-ReLU-2` on `z_raw`;
- **LINEAR-BYPASS:** bounded `P_b:12 x 48` plus affine `16 -> 2` head on `z_LB(P_b)`, no oscillator;
- **BILINEAR-BYPASS-CEILING:** affine two-action head on exact
  `z_BI=[s,w_tilde,vec_C(s outer w_tilde)]` features (`60+4+240=304`), no oscillator.

LINEAR-BYPASS is an honestly algebraically linear no-body null and remains a must-beat composite control.
BILINEAR-BYPASS must clear the informativeness gate and is always reported as a nonlinear ceiling; the
physical system is not required to beat it, and no efficiency claim follows from either ordering.
For each shared-noise pair, a DIRECT or LINEAR-BYPASS logit difference has the additive form
`g(surface,target,nu_E)+h(layout,nu_W)` with no target-layout product. The four strict XOR inequalities
sum to a contradiction; exact ties use one pair-constant action and are correct on exactly two of four
counterfactuals. Appending the pair-shared nuisance bytes does not alter that argument.

All four minimize mean two-action log-sum-exp cross-entropy in one full batch using classic Adam with
`beta1=0.9`, `beta2=0.999`, `epsilon=1e-8`, standard bias correction, zero moments, and no early stopping.
Candidate weight decay is coupled L2 added to weight gradients; biases are not decayed. LINEAR-BYPASS ear
rows are projected to the unit ball after every Adam update; no other baseline weight is projected.

Candidate id is the lexicographic product `(lr,weight_decay,u)` with the lists in written order, `u`
fastest. Each `(family,m,u)` creates one `Generator(PCG64(seed(m,8,u)))`; biases and Adam moments are
zeros and consume no draws. Calls and weight shapes `(fan_out,fan_in)` are exactly: DIRECT Glorot-uniform
`(2,64)`; MLP Glorot-uniform `(64,64)`, `(64,64)`, `(2,64)` in that order; LINEAR-BYPASS one
`standard_normal(size=(12,48),dtype=float64)` row-normalized to `0.10`, then Glorot-uniform `(2,16)`;
BILINEAR Glorot-uniform `(2,304)`. No generator reset occurs between a family's written calls. Every raw
and normalized matrix is `<f8` C-order hashed. Initialization matrix shapes, candidate ids, tensor
hashes, and fan-in/out limits are recorded before training. Each family selects exactly one candidate by §3.4; that complete
`(lr,weight_decay,u)` is used for every verdict seed.

### 3.4 One winner per search; no metric-private selection

All action, flip, and trainable-candidate loss scores use final post-update checkpoints only. There is no
best epoch, early stop, interpolation, per-seed winner, per-metric winner, or verdict reselection. For a
trainable candidate, `L[h,m]` is one new forward-only full-TRAIN score after update 16 (BPTT) or update 200
(baseline), with no update; §7 budgets those calls separately. For a fixed post-fit transform, `L` is its
final SELECT task cross-entropy. Define:

```text
A[h,m] = SELECT action accuracy at the frozen final checkpoint
F[h,m] = min(SELECT target-flip accuracy, SELECT layout-flip accuracy)
L[h,m] = final post-update TRAIN loss or fixed-transform SELECT loss just defined
S(h)   = ( mean_m A[h,m], min_m F[h,m], -mean_m L[h,m], -id(h) ).
```

Compare `S` lexicographically from left to right, maximizing every coordinate. Float64 equality advances
to the next coordinate; `-id` makes lower integer id the final tie winner. Every batch loss is an
episode-order float64 left fold divided once by batch size; `mean_m` is a model-seed-list-order float64
left fold divided once by three. Accuracies are exact integer counts divided by the written batch size.
Hash every per-seed component,
aggregated tuple, total ordering, and winner. The four searches are exactly:

1. **BPTT physics:** `h=j=0..11`; `A,F` use SELECT and `L` uses the reset/free-settled full TRAIN batch,
   both at the bytes after exactly update 16. This one winner is global `j*`.
2. **Baseline family:** independently for each of the four named families, `h=0..11`; final means after
   exactly update 200; `A,F` use SELECT and `L` uses full TRAIN, both at those final bytes. One complete
   hyperparameter/init candidate wins per family.
3. **SCRAMBLED:** `id=0..11` is the first 12 lexicographic permutations specified in §2.2; parent bytes
   are fixed; `A,F,L` all use SELECT, with `L` the SELECT task cross-entropy. Exactly one permutation wins
   globally across the three calibration seeds and is applied to every verdict seed.
4. **REWIRED:** independently for each parent id `0..3`, `id=stream=0..11`; parent/J bytes are fixed;
   `A,F,L` all use SELECT after reset/resettle, with `L` the SELECT task cross-entropy. Exactly one stream
   wins per parent across all three calibration seeds and that same stream id generates the preregistered
   component-9 VERDICT rewires for all ten verdict seeds.

For BPTT, `min_m F` is literally the minimum over the three seedwise registered flips, hence the minimum
over all six `(seed,flip-kind)` accuracies. TRAIN loss is measured only after epoch/update 16 and averaged
over the three seeds in seed-list order. Baseline TRAIN loss is measured only after update 200. Any other
epoch or pre-update loss is invalid.
For null transforms the tuple deliberately chooses the strongest coherent null, but never chooses one
transform for action and another for flip. A missing score component, alternate aggregation, reordered
tuple, transformed metric, nonfinal epoch, or multiple winner is `RIG-INVALID-PROVENANCE`.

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

For executable adjudication, freeze Booleans `P,G0A,GB,G0B,G1,G2S,G2R,G2N,G3` in that order. `P` is the
conjunction of every provenance/finite/hash/dtype requirement; each `G*` is the conjunction of every
`must/require/assert` sentence in its named subsection. Within G2, `G2S` contains energy monotonicity and
endpoint-gradient settle limits; `G2R` contains checkpoint/batch/id/objective/restore identity plus every
positive BPTT/FD/EP ruler inequality; `G2N` contains every literal-zero null inequality. Emit the first
false branch exactly:

```text
not P    -> RIG-INVALID-PROVENANCE
not G0A  -> VEHICLE-INFEASIBLE-GENERATOR-OR-RULER
not GB   -> VEHICLE-INFEASIBLE-BUDGET
not G0B  -> VEHICLE-INFEASIBLE-GENERATOR-OR-RULER
not G1   -> VEHICLE-INFEASIBLE-SAME-PHYSICS-BPTT
not G2S  -> RIG-INVALID-SETTLE
not G2R  -> RIG-INVALID-SCHEDULER
not G2N  -> RIG-INVALID-LOCAL-GRADIENT
not G3   -> RIG-INVALID-G3-SELFTEST
all true -> authorize physical calibration and §6 adjudication
```

An effective later predicate includes all earlier Booleans. Equality at a gate passes exactly where its
inequality is written `<=` or `>=`; no tolerance exists unless explicitly written.

### G0A — structural generator and analytic controls

Assert all §1 counts/coverage/hashes; oracle accuracy `1.0`; exact instruction-only/world-only label
balance; the complete M1 legal-class census; OFF/D0 paired identities; and byte-stable planted geometry
fixtures. Also regenerate the literal PERM23 and `S_l/X_l/M_l` index/weight hashes; record HASH row norms
and full-design field-norm extrema; materialize every baseline feature shape/order/hash; and assert every
row is legal. G0A verifies component-6/7/9 draw counts, local ids, expansion maps, and pair sharing without
running an optimizer.

### GB — pre-campaign complete budget projection

GB runs before the full BPTT sweep, using fixed worst-case candidate `j=11` at depth 96 and initial
parameter bytes. Use `perf_counter_ns`; for each unit time exactly three machinery-only repetitions and
take their maximum integer nanoseconds. Units are: `EP512`, one depth-96 batch-512 free/plus/minus update
triple including statistic reduction, parameter update, and projection; `F256`, one depth-96 batch-256
forward-only settle and scoring reduction; `F512`, one depth-96 batch-512 forward-only unroll and scoring
reduction; `B512_raw`, one depth-96 batch-512 BPTT forward+backward, parameter update, and projection;
`FD_E256` and `FD_M256`, respectively
one four-forward five-point ear or mouth coordinate at depth 96 and batch 256; for each baseline family
`f`, `OPT_f`, one full TRAIN batch-512 optimizer epoch at its actual feature width, and `SCORE_f`, one
forward-only batch-256 score at its actual feature width, plus `SCORE512_f`, one post-update forward-only
batch-512 TRAIN score at that width; and `IO`, one representative write/read/SHA checkpoint. Baseline
widths are exactly DIRECT=64, MLP=64, LINEAR-BYPASS=dynamic 16 after its current
`P_b`, and BILINEAR=304. Define `B512=max(B512_raw,3*F512)`, so backward is charged at least twice its
forward.

Project only by the exact integer formulas in §7. All smaller batches/depths are conservatively charged
at these depth-96 units; no trajectory-step division or linear-scaling assumption is allowed. Let `R` be
the integer sum of count-times-unit products including I/O; apply overhead once as
`projected_ns=(5*R+3)//4 = ceil(1.25*R)`. Compare integers to `90*60*10^9` and `180*60*10^9`; decimal
seconds/minutes are renderings only. Timing values are instrument-only. Failure emits the budget token
before the 12-cell sweep; grids, seeds, epochs, coordinates, or arms cannot shrink.

### G0B — empirical ruler and bypass pre-cert

For the single §3.4 winner of each family, on every calibration seed DIRECT-LINEAR and LINEAR-BYPASS
SELECT action accuracies must each lie in `[0.47,0.53]`; MLP and BILINEAR-BYPASS SELECT action must be `>=0.95` and flip
`>=0.90`.
A planted semantic cluster must give geometry gap `>=0.50`; iid Gaussian must give `|gap|<=0.05`.

### G1 — exact same-vehicle BPTT

At calibration seed `4101`, candidate `j=0`, epoch-zero physical initialization, full 256-example SELECT
batch, common theta0/noise, and mean free-settled task cost C with decay/projection excluded, compare the
same 32 ear ids later enumerated in G2 and all 16 mouth coordinates. Temporary unconstrained five-point FD
at `h=1e-4` must match reverse-mode BPTT:
cosine `>=0.99999`, relative L2 error `<=1e-4`, sign agreement `>=0.99`, block norm `>1e-6`. SAME-VEHICLE
BPTT then selects `j*` and must reach mean SELECT action `>=0.90`, every seed `>=0.85`, and mean worst-flip
`>=0.85`: algebraically, `mean_m A[j*,m]>=0.90`, `min_m A[j*,m]>=0.85`, and
`mean_m F[j*,m]>=0.85`. No margin over a known-linear bypass is part of G1.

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
extra transform candidate; any score-tuple field/order/aggregation/final-epoch/tie change; per-seed or
per-metric winner; multiple winners; changed baseline family winner on verdict; component-6 changed raw
draw shape, stratum ordering, tie rule, half-mask, balance, or hash; component-7 resampling or target/layout
dependence; component-9 changed local id, draw range/shape/count, PERM23 order/hash, mapping direction,
identity admission, per-episode draw, or failure to share all four pair counterfactuals; BILINEAR promoted
to must-beat; clean/noiseless private baseline input; any baseline feature omission/reorder/reshape/hash;
mouth-on primary geometry; ordered doubling, matched-only cross set, missing cross diagonal, wrong geometry
weight/hash; missing fourth Holm hypothesis; changed `>=`/`>`/zero convention, permutation statistic,
Holm equality/tie/order, or any terminal predicate; unreachable terminal token; REWIRED mislabeled
phase-preserving; OFF/D0 reindexed across a pair; changed verdict label; float32/mixed precision; changed
BPTT or baseline optimizer; dirty prereg; changed adjudicator; missing artifact field; or omission of either
baseline SELECT/verdict scoring term, either post-update TRAIN-loss tie score, or substitution of a
batch-256 baseline timing for its batch-512 timing. Any unexpected mutation survival emits
`RIG-INVALID-G3-SELFTEST` and stops.

## 5. Frozen metrics and multiplicity

Primary action accuracy uses 256 balanced VERDICT episodes per seed. For arm `X` and verdict seed index
`i=0..9`, write `A_X[i]` for action accuracy, `T_X[i]` for target-flip accuracy, `Q_X[i]` for layout-flip
accuracy, and `F_X[i]=min(T_X[i],Q_X[i])`. With `a_X(r,t,l)` the emitted binary action after §1.3 tie
resolution, freeze

```text
T_X[i] = (1/128) sum_(r=0..63,l=0..1)
           1[a_X(r,0,l)=l and a_X(r,1,l)=1-l]
Q_X[i] = (1/128) sum_(r=0..63,t=0..1)
           1[a_X(r,t,0)=t and a_X(r,t,1)=1-t].
```

Thus a flip succeeds only when both shared-pair endpoints take the oracle-required opposing actions;
OFF/D0 are exactly zero. Calibration uses the identical formula with its 64 SELECT pair ids. No example
or seed pooling is permitted. `FULL` and `TRAINED_MOUTH_under_LEARNED` both name the same
LEARNED-ear/TRAINED-mouth parent.

Primary seedwise geometry `G_X[i]` is the exact §2.4 weighted `G_cut` from MOUTH-CUT states. `G_joint`
under trained mouth is diagnostic only.

Thresholds:

```text
DELTA_ACTION=0.05      DELTA_FLIP=0.05      DELTA_GEOMETRY=0.10
USEFUL_ACTION=0.80     USEFUL_FLIP=0.75     USEFUL_GEOMETRY=0.15
NONINFERIOR_M1=0.03    ALPHA_FAMILY=0.01
```

For every named paired difference vector `d=(d[0],...,d[9])`, sum in index order using IEEE-754 float64
left folds; NaN or infinity is provenance failure. Define

```text
T_obs(d) = foldl_float64(+, 0.0, d[0],...,d[9])
T_b(d)   = foldl_float64(+, 0.0,
             (+d[i] if bit_i(b)=1 else -d[i]) for i=0..9)
q(d)     = count{b in 0..1023 : T_b(d) >= T_obs(d)}
p(d)     = q(d) / 1024
Pos(d)   = count{i : d[i] > 0.0}
Core_delta(d) = (T_obs(d)/10 >= delta) and (Pos(d) >= 9).
```

The comparison in `q` is `>=`: permutation ties count against the claim. Exact zero is not positive in
`Pos`, but its two signs remain separately enumerated in `q`; there is no random zero sign, mid-p,
plus-one correction, tolerance, or discarded duplicate. Bit 0 controls seed index 0 and mask 1023 is the
observed all-plus assignment. `Core_delta` uses `>=` at the mean threshold. Report integer `q` as the
primary p-value representation and the decimal `q/1024` only as a rendering.
Every `mean_i` below is the same seed-index-order float64 left fold divided once by 10.

Named null sets are collapsed pointwise and separately by metric before differences are formed:

```text
FIXED    = max(M1,HASH,UNTRAINED)
RANDOM   = max(HASH,UNTRAINED)
MOUTH(P) = max(UNTRAINED-MOUTH,MOUTH-OFF,REWIRED-MOUTH-RESETTLE,D0)
ROUTE    = max(LINEAR-BYPASS,DIRECT-LINEAR,LABEL-SHUFFLE,WORLD-CUT,EAR-BODY-CUT)
```

For example `A_FIXED[i]=max_X A_X[i]` over the written set and likewise for `F` and `G`; the arm attaining
the maximum may differ by seed and metric, but §3.4 still supplies one immutable trained/null object per
named arm. BILINEAR, MLP, and SAME-VEHICLE BPTT are ceilings, outside must-beat sets.

Define exact reusable Boolean predicates:

```text
Useful(X)       := mean_i A_X[i] >= 0.80 and mean_i F_X[i] >= 0.75
Strong_delta(X,Y) := Core_delta(A_X-A_Y) and Core_delta(F_X-F_Y)
Resolved_delta(X,Y) := Strong_delta(X,Y)
                       and q(A_X-A_Y)*100 <= 1024
                       and q(F_X-F_Y)*100 <= 1024
NoninferiorM1   := mean_i(A_LEARNED-A_M1) >= -0.03
                   and mean_i(F_LEARNED-F_M1) >= -0.03
RawRise         := mean_i(A_LEARNED-A_FIXED) >= 0.05
GeometryUseful  := mean_i G_LEARNED[i] >= 0.15
GeometryStrong  := Core_0.10(G_LEARNED-G_FIXED)
GeometryResolved(X,Y) := Core_0.10(G_X-G_Y) and q(G_X-G_Y)*100 <= 1024
```

`Resolved` is therefore no longer prose: it is a two-metric 0.01 raw sign-permutation resolution with the
registered scientific margin and 9/10 strict-positive rule. These raw-resolution predicates only route
negative/partial descriptive tokens; they never substitute for Holm in a PASS.

Exactly four positive hypotheses enter Holm at family alpha `0.01`:

```text
p_action_fixed          = p(A_LEARNED-A_FIXED)
p_flip_fixed            = p(F_LEARNED-F_FIXED)
p_action_scramble_drop  = p(A_LEARNED-A_SCRAMBLED)
p_flip_scramble_drop    = p(F_LEARNED-F_SCRAMBLED)
p_Gcut_fixed            = p(G_LEARNED-G_FIXED)
p_action_mouth_nulls    = p(A_TRAINED_under_LEARNED-A_MOUTH(LEARNED))
p_flip_mouth_nulls      = p(F_TRAINED_under_LEARNED-F_MOUTH(LEARNED))
p_action_route_nulls    = p(A_FULL-A_ROUTE)
p_flip_route_nulls      = p(F_FULL-F_ROUTE)
```

1. `p_EAR=max(p_action_fixed,p_flip_fixed,p_action_scramble_drop,p_flip_scramble_drop)`;
2. `p_SEPARATION=max(p_Gcut_fixed,p_EAR)`;
3. `p_MOUTH=max(p_action_mouth_nulls,p_flip_mouth_nulls)`;
4. `p_COMPOSITE=max(p_action_route_nulls,p_flip_route_nulls)`.

where every displayed `p_*` is the `q/1024` from the corresponding paired vector and `max` is equivalently
integer maximum of its `q` numerators. Freeze hypothesis ids `EAR=0,SEPARATION=1,MOUTH=2,COMPOSITE=3`.
Sort `(q,id)` ascending, so lower id breaks an exact p tie. At zero-based sorted rank `k`, equality passes
and the exact integer test is

```text
q * 100 * (4-k) <= 1024.
```

Stop on the first false test. `Holm(X)` is true iff every sorted test through and including hypothesis X's
rank is true; the first failed and every later hypothesis are false. This fixes thresholds
`0.01/4,0.01/3,0.01/2,0.01`, ties, equality, and zero behavior without decimal rounding.

Partial/negative tokens cannot promote a claim and do not escape this family through a different p-value.
No pooled-example, standard-error-only, best-seed, or post-calibration threshold can fire a token.

## 6. Exhaustive scientific tokens

After all gates pass, evaluate each axis top-to-bottom. For branch predicates `B1,...,Bk`, token `j` fires
iff `Bj` is true and every earlier `B` is false; a residual fires iff every earlier `B` is false. Thus the
following is executable Boolean algebra, not interpretive prose.

### EAR-2

- `EAR-2-PASS`: `B1 := Useful(LEARNED) and Strong_0.05(LEARNED,FIXED) and
  Strong_0.05(LEARNED,SCRAMBLED) and Holm(EAR)`.
- `EAR-2-MATCHES-LEGAL-M1`: `B2 := Useful(LEARNED) and NoninferiorM1 and
  Strong_0.05(LEARNED,RANDOM) and Strong_0.05(LEARNED,SCRAMBLED) and
  not Strong_0.05(LEARNED,M1)`. Partial only.
- `EAR-2-LEGAL-M1-STANDS`: `B3 := Useful(M1) and Resolved_0.05(M1,LEARNED)`.
- `EAR-2-RANDOM-OR-HASH-STANDS`: `B4 := not Useful(LEARNED) or
  (Useful(HASH) and Resolved_0.05(HASH,LEARNED)) or
  (Useful(UNTRAINED) and Resolved_0.05(UNTRAINED,LEARNED))`.
- `EAR-2-MEANING-NOT-CAUSAL`: `B5 := Useful(LEARNED) and RawRise and
  (not Strong_0.05(LEARNED,SCRAMBLED) or mean_i F_LEARNED[i] < 0.75)`.
- `EAR-2-UNRESOLVED`: residual.

### SEPARATION-2

- `SEPARATION-2-PASS`: `B1 := GeometryUseful and GeometryStrong and
  (EAR token = EAR-2-PASS) and Holm(SEPARATION)`.
- `SEPARATION-2-GEOMETRY-WITHOUT-USE`: `B2 := GeometryUseful and GeometryStrong and
  (EAR token != EAR-2-PASS)`.
- `SEPARATION-2-USE-WITHOUT-GEOMETRY`: `B3 := (EAR token = EAR-2-PASS) and
  not (GeometryUseful and GeometryStrong)`.
- `SEPARATION-2-FAIL`: `B4 := count{i:G_LEARNED[i] <= 0.0} >= 9 or
  GeometryResolved(FIXED,LEARNED)`; exact zero counts as nonpositive.
- `SEPARATION-2-UNRESOLVED`: residual.

### MOUTH-3

- `MOUTH-3-PASS`: `B1 := Useful(TRAINED_MOUTH_under_LEARNED) and
  Strong_0.05(TRAINED_MOUTH_under_LEARNED,MOUTH(LEARNED)) and Holm(MOUTH)`.
- `MOUTH-3-PASS-ONLY-WITH-LEGAL-M1`: `B2 := Useful(TRAINED_MOUTH_under_M1) and
  Resolved_0.05(TRAINED_MOUTH_under_M1,MOUTH(M1)) and not
  (Useful(TRAINED_MOUTH_under_LEARNED) and
   Resolved_0.05(TRAINED_MOUTH_under_LEARNED,MOUTH(LEARNED)))`. Partial only.
- `MOUTH-3-INERT`: `B3 := G1_passed and
  (mean_i(A_TRAINED_under_LEARNED-A_MOUTH(LEARNED)) <= 0.0 or
   mean_i(F_TRAINED_under_LEARNED-F_MOUTH(LEARNED)) <= 0.0)`.
- `MOUTH-3-UNRESOLVED`: residual.

Define `B_COMPOSITE := (EAR token=EAR-2-PASS) and (SEPARATION token=SEPARATION-2-PASS) and
(MOUTH token=MOUTH-3-PASS) and Strong_0.05(FULL,ROUTE) and Holm(COMPOSITE)`.
Emit `SEMANTIC-EAR-MOUTH-PASS` iff `B_COMPOSITE`; otherwise emit
`SEMANTIC-EAR-MOUTH-PARTIAL(EAR=<exact token>,SEPARATION=<exact token>,MOUTH=<exact token>,ROUTE_CORE=<0|1>,HOLM=<0|1>)`,
where `ROUTE_CORE` is the Boolean `Strong_0.05(FULL,ROUTE)` and `HOLM` is `Holm(COMPOSITE)`. This string
has no free prose. Always report BPTT, MLP, BILINEAR ceiling gaps and `G_joint`; none establishes
efficiency or language. The BPTT ceiling report is the calibration G1 table only; it is not a verdict arm,
is never paired across unlike seed sets, and authorizes no unbudgeted BPTT verdict training. MLP and
BILINEAR verdict gaps use their ten selected-candidate verdict arms.

## 7. Complete compute ledger and stop rules

Counts are complete timed units, never a trajectory-step count divided by depth. The calibration ledger is:

| component | exact count and GB unit |
|---|---:|
| 12-cell BPTT training, 3 seeds, 16 epochs | `12*3*16 = 576 B512` |
| post-update BPTT TRAIN-loss tie score | `12*3 = 36 F512` |
| G1 five-point FD, 32 ear +16 mouth coordinates | `32 FD_E256 + 16 FD_M256` |
| G1 BPTT reference | `1 B512` |
| 12-cell post-training SELECT scoring | `12*3 = 36 F256` |
| G2 EP-EPOCH-4 checkpoints | `3*4 = 12 EP512` |
| G2 positive five-point FD | `32*3 = 96 FD_E256 + 16*3 = 48 FD_M256` |
| G2 positive EP and BPTT references | `3 EP512 + 3 B512` |
| G2 constant null: two ear +two mouth sentinels per seed | `6 FD_E256 + 6 FD_M256 + 3 EP512 + 3 B512` |
| five physical calibration parents | `5*3*16 = 240 EP512` |
| SCRAMBLED selection | `12*3 = 36 F256` |
| REWIRED selection for four ear parents | `4*12*3 = 144 F256` |
| other physical scoring: 5 parents +4 untrained mouths +4 mouth cuts +2 route cuts | `15*3 = 45 F256` |
| baseline calibration optimization, each family `f` | `12*3*200 = 7,200 OPT_f` |
| post-update baseline TRAIN-loss tie score, each family `f` | `12*3 = 36 SCORE512_f` |
| baseline calibration SELECT scoring, each family `f` | `12*3 = 36 SCORE_f` |
| content-addressed calibration I/O | `256 IO` |

The explicit baseline SELECT row is `4*12*3=144` batch-256 forwards total and is separate from the
`4*7,200=28,800` optimizer epochs. The post-update TRAIN-loss tie row is a separate
`4*12*3=144` batch-512 forwards, and BPTT adds its own 36 batch-512 tie forwards. Collecting like physical
terms gives

```text
R_cal = 583*B512 + 36*F512 + 258*EP512 + 261*F256
        + 134*FD_E256 + 70*FD_M256
        + sum_f(7200*OPT_f + 36*SCORE512_f + 36*SCORE_f)
        + 256*IO.
CAL_PROJECTED_NS = (5*R_cal + 3)//4.
```

The verdict ledger is:

| component | exact count and GB unit |
|---|---:|
| five physical verdict parents | `5*10*16 = 800 EP512` |
| physical verdict scoring: 5 parents +4 untrained mouths +4 rewired +4 mouth cuts +scramble +2 route cuts | `20*10 = 200 F256` |
| baseline verdict optimization, selected candidate of each family `f` | `10*200 = 2,000 OPT_f` |
| baseline verdict scoring, selected candidate of each family `f` | `10 SCORE_f` |
| content-addressed verdict I/O | `128 IO` |

Thus the previously omitted baseline verdict scoring is exactly `4*10=40` batch-256 forwards and

```text
R_verdict = 800*EP512 + 200*F256
            + sum_f(2000*OPT_f + 10*SCORE_f)
            + 128*IO.
VERDICT_PROJECTED_NS = (5*R_verdict + 3)//4.
```

The rig emits all 19 measured maxima (`EP512,F256,F512,B512_raw,FD_E256,FD_M256,IO` plus four each of
`OPT_f`, `SCORE512_f`, and `SCORE_f`) and the derived `B512`; the expanded family arrays are authoritative.
It emits every product above, both raw
sums, overhead numerators, rounded nanoseconds, and Boolean comparisons. G3 recomputes the sums from raw
units and refuses a combined baseline timing, an optimizer/score substitution, double overhead, omitted
I/O, float rounding, or a changed count. GB owns the only budget decision.

Smoke is machinery-only after prereg PASS. Builder stops after smoke for distinct built-rig review.
Calibration stops on any gate token. No rerolls, substitute seeds, larger bodies, relaxed thresholds,
reduced grids, or third vehicle family exist inside v1.2. Verdict requires exact reviewed source/prereg
commits and calibration PASS. Executor cannot be author, builder, referee, or adjudicator. Resume is only
from byte-hashed completed-unit artifacts; no partial state may silently enter another unit.

## 8. Required provenance

Calibration/verdict refuse unless prereg and rig are tracked, clean, and exact reviewed blobs. Append-only
schema-valid JSON must include:

- repo/prereg/rig/config/adjudicator commits, SHA-256, bytes, dirty=false;
- command, environment/autodiff versions, float64/determinism flags, platform, UTC times, runtime, exit status;
- variant, split, pair, data, noise and seed hashes;
- component-6 raw ranks/masks, component-7 pair/episode noise, component-9 PERM23/draw/expanded-rewire hashes;
- M1 and HASH full matrices/legal censuses and initialization bytes;
- every baseline source/feature tensor shape, dtype, column-order and hash, including `z_LB` with its `P_b`;
- candidate table, common RNG checks, all four exact score tables/orderings/single winners, every BPTT
  candidate metric and global j* trace;
- checkpoint/parameter/trajectory hashes and non-alias/carry receipts;
- GB timing units, exact count projection, backward/I/O/overhead arithmetic;
- G0A/GB/G0B/G1–G3 raw checks, exact G2 ids/state/batch/h/vectors, constant null and scheduler receipts;
- per-example actions/rewards for every arm/cut, literal geometry pair/weight hashes, G_cut and diagnostic G_joint;
- all ten seed estimands, pointwise null maxima, every sign-mask numerator, four q/p values, exact Holm
  integer trace, branch Booleans, and exact tokens.

Scientific promotion additionally requires Git blob identity, durable artifact event, verification command,
and independent adjudication. Chat, bus messages, smoke, calibration, or referee prose alone are not
scientific evidence.

## 9. Fresh referee attack surface

The rereferee must try to return FATAL, including:

1. recompute the M1 row/gain bound and full 512-design census;
2. prove candidate id cannot select arm-specific RNG or fixed-control representations and reproduce all
   four one-winner tuples without metric/seed/epoch-private selection;
3. reproduce G2's selected j*, checkpoint, full batch, 32+16 ids, h, objective, boundary rule, and null;
4. regenerate component-6/7/9 draws, local ids, four-way pair sharing, permutation table/mapping, and hashes;
5. verify LINEAR is honestly incapable, every baseline sees exactly the shared 16 nuisance bytes, and
   BILINEAR is a ceiling, never a must-beat null;
6. regenerate geometry index/weight arrays and show all-cross versus matched-only and ordered versus
   unordered choices cannot silently change;
7. recompute every trajectory/autodiff/baseline-optimizer/baseline-score/I/O budget term and GB precedence;
8. enumerate all 1024 signs, exact q numerators, Holm integer comparisons, and every terminal branch;
9. execute the full G3 mutation battery, including all six v1.1 referee blocker families;
10. verify REWIRED makes no phase-marginal claim and OFF/D0 share pair ids with exact behavior;
11. verify float64 plus physical/BPTT/baseline optimizer bytes are frozen and mutation-tested;
12. confirm no PASS sentence escapes the finite one-step nonlanguage scope.

Any substantive change creates v1.3 and requires a new receipt/review. A clean FATAL remains a successful
instrument outcome; no threshold bends to save the vehicle.
