# SEMANTIC EAR → BODY → MOUTH — FROZEN PREREGISTRATION

*Candidate v1.0, 2026-07-11. Packet `LM-SEMANTIC-EAR-MOUTH`. This is a preregistration, not a
result. No rig, smoke result, calibration result, or verdict from this vehicle existed when these
bytes were written. An independent referee may return **FATAL**. Until that referee returns PASS and
the reviewed bytes are committed, nobody is authorized to build or run even a scout of this vehicle.*

Frozen future paths: rig `experiments/ep_kuramoto/semantic_ear_mouth.py`; schema
`experiments/ep_kuramoto/semantic_ear_mouth.schema.json`; calibration artifact
`experiments/ep_kuramoto/semantic_ear_mouth_calibration.json`; verdict artifact
`experiments/ep_kuramoto/semantic_ear_mouth_results.json`. Required modes are `--smoke`, `--calibrate`,
and `--run --confirm-verdict`.

The old rolling-grammar vehicle is inherited as a formal `VEHICLE-INFEASIBLE` result: its exact-gradient
BPTT ceiling was `[0.300, 0.250, 0.150]` at chance `0.25`. It did not test a learned mouth. This vehicle
does not repair, rescale, or rerun that grammar. It asks a smaller one-step question with an upstream
oracle gate, so a dead vehicle consumes no physical-training compute.

## 0. Frozen question and negative scope

Can one centered, local two-settle rule learn both:

1. a bounded periodic semantic ear that maps recombined surface instructions into a useful drive; and
2. a physical two-action mouth that reads a reciprocal oscillator body,

on held-out recombinations of seen semantic atoms, strongly enough to choose the rewarded object in a frozen
two-object world?

The result has three independently adjudicated estimands:

- **EAR-2:** the learned ear must beat the best fixed class-consistent M-1 map and the best
  meaning-blind hash, and must fail under a semantic scramble.
- **SEPARATION-2:** held-out paraphrase/style recombinations must form target-consistent settled geometry, and that geometry
  must be used causally rather than merely probe-readable.
- **MOUTH-3:** the trained mouth must contribute beyond the identical untrained mouth and mouth-off.

A joint PASS requires all three. Passing would be evidence only for this finite synthetic sensorimotor
vehicle. It is **not** evidence of natural language, syntax acquisition, memory, continual learning,
thought, agency, autonomy, consciousness, scale invariance, resource advantage, or a complete mind. The
three input symbols are presented simultaneously in fixed slots; they are not a language stream. The
action ends the episode; there is no self-chosen goal or closed-loop policy.

## 1. Exact grounded object

### 1.1 World latent, observation, action, and consequence

Each episode contains one amber object and one teal object. Freeze:

- target meaning `t ∈ {0,1}` (`0=amber`, `1=teal`);
- layout `l ∈ {0,1}` (`0=amber-left/teal-right`, `1=teal-left/amber-right`);
- rendered action `a ∈ {0,1}` (`0=LEFT`, `1=RIGHT`);
- correct action `a* = t XOR l`;
- consequence `reward(a)=+1` if `a=a*`, otherwise `-1`.

Every semantic form is emitted once at each layout before any noise replicate is added. Thus target,
layout, and action are exactly balanced; instruction alone and world alone are each exactly at chance.
`a*` is computed only by the evaluator and the task nudge. It is never an input feature.

The world channel is fixed and not learned. Four dedicated body sites receive
`w(l)=[+1,-1,-1,+1]` for `l=0` and `-w(0)` for `l=1` as bounded Zeeman field components. This records
which property is on which side without supplying the target. The action is not a symbolic report: the
frozen world evaluator applies it to the chosen side and records the stated consequence.

### 1.2 Surface semantics: seen atoms, held-out compositions

The synthetic instruction has three morpheme types:

- color synonyms `A0..A3` for amber and `T0..T3` for teal;
- task-equivalent verbs `V0..V3`;
- semantically inert styles `S0..S3`.

The four templates are exactly:

```text
q=0: [Vv, Ct,c, Ss]       q=1: [Ss, Vv, Ct,c]
q=2: [Ct,c, Ss, Vv]       q=3: [Vv, Ss, Ct,c]
```

where `Ct,c` is `Ac` when `t=0` and `Tc` when `t=1`. A surface variant is the full tuple
`(t,c,v,s,q)`. The model receives a fixed `3 x 16` slot-by-token one-hot array, flattened and divided
by `sqrt(3)`; it never receives the tuple, its residue, or the latent `t`.

All `2*4^4=512` variants are enumerated. Let

```text
r(c,v,s,q) = (c + v + 2*s + q) mod 8.
TRAIN  = r in {0,1,2,3}
SELECT = r in {4,5}
VERDICT= r in {6,7}
```

These sets are disjoint combinations. The rig must assert before any optimization that every token,
every template, every active slot-token coordinate occurring in SELECT or VERDICT also occurs in TRAIN,
and that every atomic factor occurs in all three splits. Failure is `RIG-INVALID-LEAKAGE`. This is
recombination across held-out paraphrase/style bundles, not an impossible unseen lookup row.

### 1.3 Trial construction and frozen seeds

For each variant and both layouts, make one sensory realization. It adds independent Gaussian
field noise with `sigma=0.02` to each active semantic and world field component, then clips only the
external noise to `[-0.06,0.06]`. The paired counterfactual shares the same noise and changes exactly one
of `(t,l)`.

- generator algorithm: NumPy `Generator(PCG64)` only; Python `hash()` is forbidden;
- calibration/model seeds: `C={4101,4102,4103}`;
- verdict/model seeds: `V={5101,5102,5103,5104,5105,5106,5107,5108,5109,5110}`;
- mutation/self-test seed: `990099`.

RNG namespaces are frozen. For model seed `m`, component code `c`, and local id `j`, use
`seed=1_000_000*m+10_000*c+j`, with codes: `1=theta0`, `2=ear-init`, `3=mouth-init`, `4=M1`, `5=HASH`,
`6=label-shuffle`, `7=sensory-noise`, `8=baseline-init`, `9=phase-shuffle`. `theta0` and sensory noise use
`j=0`, so every arm/candidate receives common random numbers. The sensory RNG is consumed in canonical
lexicographic `(variant,layout,field-component)` order. Candidate-dependent parameters use the candidate
id as `j`; baseline initialization uses local ids `{0,1}`. Any other RNG call is invalid.

Calibration seeds may operate only on TRAIN and SELECT variants. SAME-VEHICLE BPTT chooses one global
candidate id from the frozen menu; that single id is then immutable for every physical arm. Verdict seeds train that one id on TRAIN
and score VERDICT once; they never evaluate or select on SELECT. No model is refit on SELECT. No threshold,
grid, token, or sample count may change after calibration. Calibration numbers are instrument/vehicle
evidence, never scientific verdict evidence.

## 2. Exact physical vehicle

### 2.1 Reciprocal body

The reciprocal body has 22 phase oscillators: semantic ear sites `E=0..5`, fixed world sites `W=6..9`,
hidden sites `H=10..17`, and readout sites `R=18..21`. Its undirected graph is the circulant graph on `Z_22`
with edges `{i,i+1}` and `{i,i+5}` counted once. Every bond has the selected positive magnitude `K`; no
directed force, natural-frequency tilt, homeostat mutation, temporal carry, archive, or language channel
is present during free or nudged settles.

Two additional mouth rotors `M_LEFT=22` and `M_RIGHT=23` make the full physical system `N=24`. They are
not members of the circulant body. They couple only to `R` through the trainable periodic mouth energy
defined in §2.3.

For an episode input `x`, the energy is

```text
H_body(theta;x) = -K sum_{undirected (i,j)} cos(theta_i-theta_j)
                  -sum_{i in E} [fc_i(x) cos(theta_i) + fs_i(x) sin(theta_i)]
                  -sum_{i in W} w_i(l) cos(theta_i).
```

This is a reciprocal Kuramoto energy plus a bounded periodic Zeeman field. It is not the engine's
unbounded omega tilt. Every trial starts from the same seed-specific phase vector drawn uniformly from
`[-0.05,0.05]^24`; the vector is content-independent and its hash is recorded. There is no state carry
between examples.

Settle uses deterministic gradient descent with the conservative fixed step
`eta=0.20/(4*K + 5.0 + 1e-12)`. Candidate depths are `{48,96}`. A depth snapshot is a prefix of one
immutable trajectory clone. A max-depth state may not initialize another example, K candidate, arm,
training epoch, or shallower-depth candidate. Every K/arm/candidate starts from independently cloned,
byte-identical initial parameters and trial states. Energy must be non-increasing up to `1e-10` per step;
the selected free and nudged endpoints must have median `||grad H||_inf <= 2e-3` and 99th percentile
`<=1e-2` on SELECT. Otherwise the vehicle is invalid, not negative.

### 2.2 Learned soft ear and fixed-ear controls

For the learned ear,

```text
fc_i(x) = <Pc_i, x>       fs_i(x) = <Ps_i, x>,        i in E.
```

`Pc,Ps` are the only ear parameters. Each row is projected after every update onto the closed unit
L2-ball. The energy is affine in every parameter and its sufficient statistics are local products
`-x_j cos(theta_i)` and `-x_j sin(theta_i)`. In polar form this is a soft Zeeman magnitude/phase field;
no input oscillator is hard-clamped. The row projection is applied after, never during, a contrast.
Because `||x||_2=1`, the learned 12-component Cartesian field has norm at most `sqrt(12)`.

The factorial ear levels are:

1. **LEARNED:** train `Pc,Ps` from the frozen candidate initialization using the centered contrast.
2. **M1:** a frozen, class-consistent imported-meaning map. It uses the evaluator's frozen lexicon only
   to map every `Ac` to semantic vector `(-1,0)` and every `Tc` to `(1,0)`; verbs/styles map to zero.
   A candidate's frozen Gaussian orthoprojector maps that two-vector to a 12-component Cartesian field
   of norm exactly `sqrt(12)`, the learned arm's maximum rather than a weakened gain. Thus all synonyms
   of a target receive exactly the same field. M1 imports perfect target
   semantics but is alignment-blind and never updates. It uses the same global candidate id as every arm,
   with no private projector sweep.
   **The learned ear must beat M1 by the frozen margin for EAR-2 PASS; matching it is only a partial.**
3. **HASH:** a fixed field keyed by the SHA-256 serialization of the rendered three token ids plus the
   candidate seed, then expanded through PCG64 and normalized to the same field norm as M1. It sees no
   latent tuple or label. Different recombinations have independent codes. It uses the same global id.
4. **UNTRAINED:** exact initial `Pc,Ps` bytes of the corresponding LEARNED candidate, frozen forever;
   only its mouth trains. This is the matched random-embedding control that can win if random features
   already solve the task.

The **SCRAMBLED-EAR** intervention is applied to the exact calibration-chosen LEARNED model: swap all amber
synonym input columns with teal synonym columns using the lexicographically first 12 of the `4!=24`
permutations `pi`: `Ac <-> T_pi(c)` with the inverse mapping on teal, while leaving verb, style, slot,
body, mouth, and all trained bytes unchanged.
Calibration selects the best of those 12 and verdict uses only that frozen bijection. Treatment and
scramble therefore each had 12 selection candidates, while the causal comparison shares one trained
model. This is a semantic cut, not a reinitialized weak null.

### 2.3 Learned physical mouth

The two mouth rotors `m_a=theta_{M_a}` are joined to each readout rotor by Cartesian periodic coupling
parameters:

```text
H_mouth(theta,m;J) = -sum_{a in {LEFT,RIGHT}, r in R}
    [Jc_{a,r} cos(m_a-theta_r) + Js_{a,r} sin(m_a-theta_r)].
H_total = H_body + H_mouth.
```

`Jc,Js` are 16 mouth-owned parameters. For each action, its eight concatenated `Jc/Js` entries are
projected after updates to the closed unit L2-ball.
The energy is reciprocal, bounded, and affine in every mouth parameter; sufficient statistics are the
local values `-cos(m_a-theta_r)` and `-sin(m_a-theta_r)` on an actual `R–M` bond. The two action scores are `cos(m_LEFT)` and
`cos(m_RIGHT)`. Decode takes the larger score, with exact ties resolved by the frozen alternating balanced
schedule `episode_index mod 2`, never by label order.

For target action `y`, the task cost is the bounded two-score cross entropy

```text
C(m;y) = log(exp(cos(m_LEFT)) + exp(cos(m_RIGHT))) - cos(m_y).
```

The nudged energy is exactly `H_total + lambda*C`, for `lambda in {+beta,-beta}`. Thus the nudge acts on
physical mouth phases, while both ear and mouth parameters remain members of the unnudged energy. This is
the one shared energy contrast whose local statistics update both organs.

For every ear level, first fit one parent with a TRAINED mouth (and train its ear only for LEARNED). Then
score three mouth levels as paired post-fit states of the exact same selected ear/body:

- **TRAINED:** centered local contrast updates mouth parameters;
- **UNTRAINED:** substitute the exact initial mouth bytes of that candidate after parent fitting, with no
  ear/body retraining or reselection;
- **OFF:** cut all `R–M` couplings and emit the balanced tie schedule; it is a causal mouth cut, not a
  zeroed post-hoc score.

**D0** is the selected trained model evaluated on its recorded content-independent initial phase vector
before any gradient step. Sensory fields and mouth bonds are present in the energy but have not altered
state; trained bytes, examples, and tie rule are otherwise identical. It is an intervention, not another
selected arm.

**PHASE-SHUFFLE** is a paired mouth intervention on the exact selected parent. For each episode, a frozen
stream seed assigns a uniformly drawn nonidentity permutation of the four `R` endpoint labels, reconnects
the unchanged mouth couplings accordingly, resets the same initial state, and re-settles. Twelve stream
seeds are tried on calibration SELECT; the best null seed is frozen for verdict. Marginal phases, body,
ear, mouth parameters, examples, and compute are preserved; only which readout site reaches which mouth
bond is destroyed.

Two further interventions use the exact selected LEARNED/TRAINED bytes: **WORLD-CUT** zeros the four
world Zeeman fields; **EAR–BODY-CUT** zeros every circulant bond crossing from `E` to its complement while
leaving within-E bonds and semantic fields intact. Neither intervention retrains or reselects. They test
the object route and the semantic-ear bridge separately; each must lose by `DELTA_ACTION` and
`DELTA_FLIP` for the composite PASS. WORLD-CUT removes both the base world field and its noise; no layout
trace survives the cut.

This is a full `4 ears x 3 mouth states` factorial, plus the paired PHASE-SHUFFLE intervention. The
MOUTH-3 estimand is the within-ear paired effect of
TRAINED over `max(UNTRAINED,OFF,PHASE-SHUFFLE,D0)`, primarily under LEARNED and secondarily under M1. No best-ear
look-elsewhere is allowed in the mouth claim.

### 2.4 Local update and scheduler receipt

For every training example, first settle `H_total`, then clone that exact free endpoint into two settles
of `H_total+beta*C` and `H_total-beta*C`. For every owned parameter `p`, define
`g_p=(stat_p(+beta)-stat_p(-beta))/(2*beta)` and apply gradient descent
`p <- Project(p - lr*(g_p + 1e-4*p))`. Free, plus, and minus phases, statistics, gradients, and parameter
hashes are recorded. The whole three-slot instruction and the world frame are present simultaneously in
this one additive field, so every active token-coordinate parameter receives the same task nudge; there
is no per-token surrogate target.

During the entire contrast the body K, task input, initial state, world layout, noise, mouth bytes used to
form the nudge, overlay, homeostat, and evaluator are frozen. A machine-readable receipt must assert
`overlay=false`, `homeostat_mutation=false`, `carry=false`, and identical non-nudge bytes for the three
settles. A receipt failure is `RIG-INVALID-SCHEDULER`.

This is a finite-depth deterministic T=0 estimator. `FiniteTempEP.lean` proves an exact derivative only
for an exact finite Gibbs ensemble, and the T=0 envelope form is carried rather than proven here. A PASS
is empirical runtime evidence; it does not upgrade the estimator to a theorem.

## 3. Frozen selection budgets and compute arithmetic

Selection happens once on the three calibration seeds, never again on a verdict seed. SAME-VEHICLE BPTT
receives exactly 12 candidate evaluations and selects one **global operating cell**. Candidate id
`j=0..11` is the complete lexicographic product

```text
K in [0.30,0.90,1.50]
depth in [48,96]
beta = 0.05
lr in [0.01,0.03]
```

The table is materialized and hashed before optimization. `epochs=16`, L2 decay is `1e-4`, and no early
stopping occurs. Candidate id also pins the LEARNED/UNTRAINED initial ear bytes, initial mouth bytes, M1
projector, and HASH seed.

The 512 TRAIN episodes of a seed are one vectorized full batch of independent 24-rotor trajectories.
At each epoch, compute a free, plus, and minus settle for every episode in parallel, average the local
statistics over the batch, and apply one update. This is batch EP, not one shared physical state: episode
states and nudges never interact. SELECT has 256 episodes and is evaluation-only. VERDICT has 256 episodes
and is touched only by final scoring.

**SAME-VEHICLE BPTT** uses identical raw inputs, graph, finite-depth dynamics, ear and mouth blocks, loss,
parameter bounds, initialization family, TRAIN/SELECT split, and candidate table. Exact reverse-mode
differentiation through the finite unroll is the only replacement for the local contrast.

Select the BPTT candidate by the mean over the three calibration SELECT seeds, lexicographically: highest
action accuracy; highest worst-counterfactual flip accuracy; lower TRAIN loss; smaller candidate id. The
chosen `j*` is frozen in the calibration artifact. Every local-contrast parent in
`{LEARNED,M1,HASH,UNTRAINED,LABEL-SHUFFLE}` then uses exactly `j*`; no physical arm receives private
operating-point or learning-rate selection. This estimand asks which ear/mouth mechanisms work at one
oracle-certified physical operating cell. Each verdict seed trains only `j*` from scratch on its TRAIN
batch and scores VERDICT; it neither loads nor evaluates SELECT. Candidate state may never seed another
candidate, arm, or seed.

LABEL-SHUFFLE uses component-6 PCG64 to permute indices separately inside the true-0 and true-1 TRAIN
strata, then flips the first half of each stratum. Its labels are therefore exactly balanced and agree
with truth on exactly `0.50` of TRAIN. SELECT and VERDICT labels remain correct. It never receives a
candidate sweep of its own.

The following nonphysical comparators each receive exactly 12 calibration candidates; this advantages
the nulls/ceilings rather than the physical treatment:

- **DIRECT-LINEAR:** L2 logistic readout on the raw instruction and world vectors, no interaction terms.
- **CONVENTIONAL-MLP:** two-layer `64-ReLU-64-ReLU-2` network on the same raw vectors, Adam for 200 epochs.
- **BODY-BYPASS:** the learned ear's 12 field components plus four world components go directly to a
  two-action affine readout with 34 parameters; no oscillator settle, mouth rotor, or hidden feature is
  present. It has more parameters than the 16-parameter physical mouth and is intentionally steelmanned.

Optimizer candidates for conventional baselines are the 12-row Cartesian product
`lr={1e-4,3e-4,1e-3}`, `weight_decay={0,1e-4}`, and two initialization seeds. Architecture and epoch count
do not sweep. No table may be pruned after scores.

The frozen worst-case physical calibration count is explicit: five parents times three seeds times 16
epochs times three settles times maximum depth 96, or **69,120 vectorized trajectory-step calls**, each
advancing at most `512*24` scalar phases. The 12-cell SAME-VEHICLE BPTT selection adds exactly 41,472
free-settle step calls on the registered mixed-depth table (`3*16*(6*48+6*96)=41,472`); the
all-cells-at-depth-96 envelope would be 55,296. Verdict training, with one frozen id per parent, is at most **230,400** vectorized calls
(`5*10*16*3*96`), plus scoring interventions on 256 episodes. Timing may still emit the budget token, but
the registered campaign is no longer a hidden per-arm candidate sweep on every verdict seed.

## 4. Gates before physical training

Gates execute in this order. On failure, no later stage runs.

### G0 — generator, leakage, and ruler pre-cert

At full verdict scale assert exact balance, split disjointness, atomic-coordinate coverage, byte-stable
dataset hashes, and `oracle a*=t XOR l` accuracy `1.0`. Train/evaluate conventional MLPs using calibration
seeds only. Required on every calibration seed:

- CONVENTIONAL-MLP SELECT accuracy `>=0.95` and flip accuracy `>=0.90`;
- instruction-only MLP and world-only MLP each in `[0.47,0.53]`;
- DIRECT-LINEAR in `[0.47,0.53]`;
- label-permuted planted state in `[0.47,0.53]`;
- a planted target-cluster representation has semantic gap `>=0.50`, while an iid Gaussian
  representation has `|gap|<=0.05`.

Failure emits `VEHICLE-INFEASIBLE-GENERATOR-OR-RULER`, not a substrate verdict.

### G1 — exact same-vehicle oracle/BPTT informativeness

First validate reverse-mode BPTT against a five-point finite difference (`h=1e-4`) on 32 frozen ear and
all 16 mouth coordinates: cosine `>=0.99999`, relative L2 error `<=1e-4`, and sign agreement `>=0.99` for
each block. Then SAME-VEHICLE BPTT must achieve mean SELECT accuracy `>=0.90`, every seed `>=0.85`, mean
flip accuracy `>=0.85`, and exceed BODY-BYPASS by mean `>=0.15`. Failure emits
`VEHICLE-INFEASIBLE-SAME-PHYSICS-BPTT` before local physical training.

### G2 — local estimator and settle validity

On the six preregistered physical candidate ids `{0,2,4,7,9,11}`, compare the centered local contrast
with both BPTT and five-point finite differences on the same coordinates and objective. These ids are not
selected from scores. For ear and mouth separately require
cosine `>=0.95`, relative L2 error `<=0.25`, and sign agreement `>=0.90` on every calibration seed. Require
the BPTT reference block norm to exceed `1e-6`; a smaller norm is an uninformative gradcheck and invalid.
Also require the settle conditions of §2.1 and all scheduler receipts. Failure emits `RIG-INVALID-LOCAL-GRADIENT`,
`RIG-INVALID-SETTLE`, or `RIG-INVALID-SCHEDULER`; it is not evidence against learning.

### G3 — reachability and mutation self-tests

Before real scores, planted summaries must reach every terminal branch in §6. Mutations must be detected:
one overlapping split tuple, one unseen lookup coordinate, one reused K-candidate parameter array, one
max-depth carry, one overlay-on contrast, one sign-flipped gradient, one changed verdict label, one extra
control candidate, one dirty prereg, and one changed adjudicator threshold. A review or self-test that
cannot produce FATAL is itself failed.

## 5. Frozen estimands and statistics

Primary utility is action accuracy on the 256 balanced VERDICT episodes per seed. Compute target-flip and
layout-flip accuracy separately as the fraction of paired interventions whose rendered action changes to
the new correct action; the registered counterfactual metric is their minimum. Utility PASS requires both
the raw action and this worst intervention.

Settled semantic geometry uses
`y=[cos(theta_H∪R),sin(theta_H∪R)]`. Within each layout separately, compute all cross-surface cosine
similarities; `G = mean(sim | same target,different surface) - mean(sim | opposite target)`, then average
layouts. No probe is fit for this primary geometry metric. A diagnostic nearest-centroid probe may be
reported but cannot fire a token.

For paired seed differences, report means, all 10 values, and the exhaustive one-sided sign-permutation
p-value over `2^10` sign assignments. The frozen scientific thresholds are:

```text
DELTA_ACTION = 0.05       DELTA_FLIP = 0.05
DELTA_GEOMETRY = 0.10     USEFUL_ACTION = 0.80
USEFUL_FLIP = 0.75        USEFUL_GEOMETRY = 0.15
alpha_family = 0.01
```

For each claim, compare the treatment to the pointwise strongest named null before averaging. A margin
passes only if mean paired difference is at least its `DELTA`, sign-permutation `p<=0.01`, and at least
9/10 seed differences are positive. Holm correction is applied across the three claim-level p-values.
Each claim-level p-value is the maximum of the p-values for all margins that claim requires (an
intersection-union test); no favorable metric can average away a failed required metric.
No standard-error-only, best-seed, pooled-example, or post-calibration margin can fire a token.

## 6. Exhaustive terminal tokens

Gate tokens have precedence in G0→G3 order. If all gates pass, emit one token on each axis. Within an
axis, evaluate the following branches top-to-bottom; the last branch is exhaustive:

### EAR-2 axis

- `EAR-2-PASS`: LEARNED/TRAINED exceeds pointwise
  `max(M1/TRAINED,HASH/TRAINED,UNTRAINED/TRAINED)` by
  `DELTA_ACTION` and `DELTA_FLIP`, reaches both usefulness floors, and SCRAMBLED-EAR loses at least
  `DELTA_ACTION` and `DELTA_FLIP`, all statistically resolved.
- `EAR-2-MATCHES-IMPORT`: LEARNED is useful and non-inferior to M1 within `0.03`, beats
  `max(HASH,UNTRAINED)` and its scramble, but does not beat M1 by `DELTA_ACTION`. This is partial, not
  EAR-2 PASS.
- `EAR-2-FIXED-M1-STANDS`: M1 is useful and beats LEARNED by a resolved `DELTA_ACTION`. The imported
  semantic map remains better.
- `EAR-2-RANDOM-OR-HASH-STANDS`: LEARNED is not useful, or useful HASH/UNTRAINED beats it by a resolved
  `DELTA_ACTION`; learned semantic alignment was unnecessary or failed.
- `EAR-2-MEANING-NOT-CAUSAL`: LEARNED beats fixed ears in raw accuracy but survives semantic scramble
  or fails flip accuracy.
- `EAR-2-UNRESOLVED`: none of the resolved branches above fires.

### SEPARATION-2 axis

- `SEPARATION-2-PASS`: LEARNED reaches `USEFUL_GEOMETRY`, beats pointwise
  `max(M1,HASH,UNTRAINED)` by
  `DELTA_GEOMETRY`, and EAR-2's scramble/action causal conditions pass.
- `SEPARATION-2-GEOMETRY-WITHOUT-USE`: geometry passes but causal action conditions do not.
- `SEPARATION-2-USE-WITHOUT-GEOMETRY`: causal action passes but geometry does not.
- `SEPARATION-2-FAIL`: LEARNED geometry is at/below zero on at least 9/10 seeds or is resolved worse
  than the strongest fixed ear.
- `SEPARATION-2-UNRESOLVED`: all residual cases.

### MOUTH-3 axis

- `MOUTH-3-PASS`: within the LEARNED ear, TRAINED mouth reaches action/flip usefulness and beats
  pointwise `max(UNTRAINED,OFF,PHASE-SHUFFLE,D0)` by `DELTA_ACTION` and `DELTA_FLIP`.
- `MOUTH-3-PASS-ONLY-WITH-IMPORTED-EAR`: the same test fails under LEARNED but passes under M1.
- `MOUTH-3-INERT`: SAME-VEHICLE BPTT was informative, but trained mouth is resolved no better than its
  `max(UNTRAINED,OFF,PHASE-SHUFFLE,D0)`.
- `MOUTH-3-UNRESOLVED`: all residual cases.

The composite token is the literal tuple of these three axis tokens plus:

- `SEMANTIC-EAR-MOUTH-PASS` only if all three axes PASS, and full LEARNED/TRAINED also beats
  BODY-BYPASS, LABEL-SHUFFLE, DIRECT-LINEAR, D0, WORLD-CUT, and EAR–BODY-CUT by `DELTA_ACTION`
  and `DELTA_FLIP` with corrected `p<=0.01`;
- otherwise `SEMANTIC-EAR-MOUTH-PARTIAL(<exact-axis-tuple>)`.

CONVENTIONAL-MLP and SAME-VEHICLE BPTT are always reported as ceilings. The physical system need not
beat them here, and doing so would not establish efficiency without a separate resource-normalized packet.

## 7. Compute stops and immutable protocol

- Smoke may run only after prereg referee PASS. It exercises generators, dimensions, gradients,
  mutations, artifact writing, and planted adjudication on synthetic data. Smoke metrics cannot alter
  this document or count as calibration/science.
- Builder stops after smoke and hands off source plus artifact hashes to a distinct built-rig referee.
- Calibration runs only after built-rig PASS. Any G0/G1/G2 failure writes its token and stops. There are
  no rerolls, seed substitutions, larger bodies, changed task noise, relaxed thresholds, or third vehicle
  family inside v1.
- Verdict runs only after the exact reviewed source commit, prereg commit, config hash, and calibration
  PASS are frozen. Executor cannot be author, builder, referee, or adjudicator.
- Runtime budget is `90 minutes` calibration and `180 minutes` verdict on the recorded machine. Before
  scoring, a one-candidate timing projection may abort as `VEHICLE-INFEASIBLE-BUDGET`; it may not shrink
  an arm's grid. Resume is allowed only from byte-hashed completed candidate artifacts.

## 8. Required artifacts and provenance

The rig must refuse calibration/verdict unless this file and the rig are tracked, clean, and at the exact
commits approved by their referees. Results are append-only JSON with JSON Schema validation and must include:

- repo commit, prereg blob SHA-256/bytes, rig blob SHA-256/bytes, config/adjudicator hashes, dirty=false;
- Python/NumPy/SciPy/autodiff versions, platform, command, start/end UTC, runtime and exit status;
- complete variant tuples and split hashes; dataset/pair/noise hashes; all frozen seeds;
- candidate table and count, every candidate metric, selected id and tie-break trace for every arm;
- initial/trained parameter hashes, proof that candidates did not alias, trajectory/state hashes;
- G0–G3 raw checks, gradient vectors/coordinates, settle traces and scheduler receipts;
- per-example target/layout/action/reward/prediction for every verdict arm and intervention;
- all 10 per-seed estimands, strongest-null construction, exact sign tests, Holm trace and terminal tuple.

Scientific artifacts may be promoted only when Git blob identity, durable event receipt, verification
command, and independent adjudication are recorded by the Foundation control plane. A bus message, chat
summary, smoke, calibration gate, or referee prose alone is not scientific evidence.

## 9. Referee attack surface

The prereg referee must try to return FATAL, at minimum by attacking:

1. whether M1's imported perfect semantics makes the beat-by-margin EAR estimand unfair or mechanically
   unreachable despite its alignment-blind orientation;
2. whether any slot-token coordinate or generator residue leaks across the three semantic splits;
3. whether BPTT truly sees the exact physical inputs/dynamics scored by EP;
4. whether the task can be solved from instruction, world, side, candidate id, or tie order alone;
5. whether the mouth nudge and local statistics instantiate one legitimate energy contrast;
6. whether selection budgets, mutable arrays, depth prefixes, or scramble choices favor an arm;
7. whether BODY-BYPASS is strong enough to kill a merely direct nonlinear/readout solution;
8. whether geometry and causal utility are separately attributable to EAR, BODY and MOUTH;
9. whether every positive and negative token is executable and exhaustive;
10. whether any PASS sentence escapes the finite synthetic, one-step, nonlanguage scope of §0.

Any substantive change after PASS creates v1.1, requires a new independent review, and invalidates old
smoke/calibration receipts. The clean negative is worth more than a decorated corpse.
