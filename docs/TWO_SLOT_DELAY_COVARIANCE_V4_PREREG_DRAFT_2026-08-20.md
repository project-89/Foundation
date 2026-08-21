# Two-Slot Delay Covariance V4 — preregistration draft v2

Date: 2026-08-20

Status: **DRAFT / CREDIT FALSE / EXECUTION NOT AUTHORIZED**

Backlog parent: `RSCH-d52f196559117e4cef6f`

The exact machine-readable draft is
`docs/TWO_SLOT_DELAY_COVARIANCE_V4_FREEZE_DRAFT_2026-08-20.json`. Its derived seed rows are sealed in
`docs/TWO_SLOT_DELAY_COVARIANCE_V4_SEED_MANIFEST_DRAFT_2026-08-20.jsonl`. Neither artifact is a
WorkSpec, implementation, lease, Candidate, permission to simulate, or permission to draw a score.

## 1. The narrow question

Can a reciprocal two-slot oscillator memory learn a **supplied one-transition association** when the
arrow is carried by immutable previous/live ports? Can a simultaneous exchange of coordinates and
ports preserve the computation under paired randomness, while one-sided interventions damage forward
readout?

The experiment can support only that finite five-label toy. It cannot establish temporal discovery,
unseen-edge generalization, an asymmetric learned current, or exact EP-to-ridge refinement. It proves
no nonzero novelty, protected-rank growth, semantic task learning beyond the declared score, N2,
hardware, a Nursery event, or a Living Mind.

## 2. The scar stays visible

The original teacher-lattice pilots are commits `a83bbee085ef683a1cd28044f3ea43159de1feef`
and `bbcdab4baffac40423d07485bbbc4b3a8912c9ed` in the historical coherence-lattice tree.

The later V3 Candidate `66e22fa7` is immutable `INVALID-WRITE`: its scramble arm produced
`[23,23,24,24,23,24,24,24,23,23]` writes against 24 required per unit. Its nominal simultaneous
slot-swap arm retained mean fidelity `1.00` for Hebbian learning and `0.93` for the EP-shaped arm.
That was not a failed destructive control. Training coordinates and external ports were swapped
together, so the arm was a conjugate description of the same machine.

V4 does not repair or rerun V3. It asks the corrected covariance question on fresh stochastic
realizations. Every mechanism, numerical constant, arm, threshold, and gate remains explicitly
pilot-informed; only the namespace, units, seed manifest, and resulting realizations are fresh.

## 3. Frozen mechanism and ports

The teacher is a reciprocal ten-node ring with labels `[-2,-1,0,1,2]`. The forward map is the
five-cycle in that order and the reverse map is its inverse. The student has two typed sixteen-node
slots:

- `P`, the previous-register role;
- `L`, the live-register role.

Normal training presents `(b_t,b_{t+1})` at `(P,L)`. Normal query clamps `b_t` at `P` and reads only
`L`. Port identity is frozen before execution. The student coupling is one real reciprocal matrix.
Each unordered-pair update is computed once in canonical logical order and mirrored. Independently
computed directed entries followed by averaging are forbidden.

All five logical edges are trained for eight passes. Held-out means fresh initial phases, thermal
increments, and teacher traces—not an unseen edge. Cue jitter is exactly zero in training and query,
so there is no jitter stream, draw, transform, or hidden covariance action.

The exact operational constants are in the JSON. The load-bearing EP values are not left to an
implementer’s mood:

| quantity | frozen value or status |
|---|---|
| student inverse temperature `beta_T` | `20.0` |
| centered nudge magnitude | `0.1` |
| EP step size | `0.05` |
| weight decay | `0.01` |
| live-code loss | mean `1-cos` error over the 16 logical `L` phases |
| free / signed sampling | 600 burn-in steps, 64 samples, stride 4 |
| `exactGradient` | `UNAVAILABLE`, never filled by the measured contrast |
| `idealGain` | `UNAVAILABLE`, because no protected parameter chart is certified |

Thus the experimental arm is `CENTERED_EP_SHAPED`. Its finite-time continuous Langevin run does not
instantiate the Lean file’s exact finite-ensemble Gibbs derivative merely by sharing notation.
The sign convention is frozen: free energy is `H`; the minus phase is `H+nudge*loss` (tilt parameter
`lambda=-nudge`); the plus phase is `H-nudge*loss` (`lambda=+nudge`); the measured contrast is
`(mean_O_minus-mean_O_plus)/(2*nudge)`.

## 4. Simultaneous exchange is a pointwise covariance control

Let `Pi(P,L)=(L,P)`. For each learning rule, normal and simultaneous arms form an explicit pair:

- `COV_H_NORMAL_SIMULTANEOUS`;
- `COV_E_NORMAL_SIMULTANEOUS`.

Each pair consumes one base logical random array per declared stage. The normal arm receives it
directly. The simultaneous arm receives exactly `Pi(base_array)`. It is forbidden to derive or
instantiate a second seed for the simultaneous arm. Initial states, Langevin increments, codebooks,
clamps, read ports, coupling indices, samples, and telemetry all receive the same permutation. Query
randomness follows the identical rule.

All arithmetic iterates canonical logical unordered pairs before mapping to physical indices. After
applying `Pi^-1`, every decoded label, tie flag, commanded teacher label, logical write record, RNG-row
reference, stage telemetry hash, delta hash, and coupling hash must be byte-identical to its normal
partner. “Not significantly different” cannot pass this gate. Only separately reported raw physical
phase arrays may use a pre-execution implementation-derived tolerance.

This is the right sharp blade: if covariance fails under paired inputs, either the implementation is
not equivariant or a supposedly fixed port leaked into the dynamics.

## 5. The adjoint does not get a crown for free

For an ideal supplied map `T`, the reciprocal block

\[
R_T(p,\ell)=(T^\dagger\ell,Tp)
\]

has a forward and an adjoint face. But a **learned** cross-block `B` is not definitionally `T`.
Swapping only training or only reading exposes a transpose/adjoint operation; it does not, by algebra
alone, guarantee the reverse five-cycle.

The primary one-sided test is therefore only destructive: normal forward fidelity must exceed the
train-only or read-only control’s forward fidelity. Reverse behavior is conditional on a frozen
learned-block witness. Before stochastic query scoring, the validator computes from canonical `B`:

\[
\begin{aligned}
s_{\mathrm{fwd}}(v\mid w)&=c_L(v)^\top Bc_P(w),\\
s_{\mathrm{adj}}(v\mid w)&=c_P(v)^\top B^\top c_L(w).
\end{aligned}
\]

A unit is adjoint-witnessed only if, for all five labels, the first score has unique positive-margin
argmax `forward_map(w)` and the second has unique positive-margin argmax `reverse_map(w)`. Every margin
and the canonical block hash is retained. Failure is scientific information, not invalidity, and it
cannot be transmuted into a reverse-cycle claim.

`SUPPORTED-TOY` requires the destructive forward tests but says nothing categorical about learned
adjoints. `SUPPORTED-ADJOINT-TOY` additionally requires all unit witnesses and eight conditional
comparisons: four reverse-minus-forward endpoints and four reverse-minus-chance endpoints.

## 6. Controls with exact wounds

The controls are:

- train-only slot exchange;
- read-only slot exchange of a copied normal artifact;
- live/live pairing;
- pass-varying shuffled targets;
- a cue-only permutation;
- no write;
- incomplete-write and one-ulp asymmetry validator mutants.

Their label mappings are equations, not implementation folklore. For source index `i`, let
`w=labels_in_order[i]` and `y=forward_map(w)`. Normal training uses `(P,L)=(w,y)`. The live/live
control commands and validates the same teacher transition `w->y` but trains with

```text
(P_label,L_label)=(y,y).
```

It is queried normally—clamp `w` at `P`, read `L`, and score against `y`. Thus it removes the typed
previous/live pairing without quietly changing the scientific target.

The cue permutation is frozen as

```text
-2 -> -1,  -1 -> -2,  0 -> 1,  1 -> 2,  2 -> 0
```

It is a fixed-point-free bijection and not an automorphism of the directed successor cycle. For every
source `w` and query replica, the exact control tuple is

```text
(retained_source,presented_P,scored_target)=(w,cue_perm(w),forward_map(w)).
```

The retained source, query counter, and target never become `cue_perm(w)` or
`forward_map(cue_perm(w))`. Only the presented cue changes; learned matrices, candidate codes,
decoded labels, scoring, and actuation do not.

The time-shuffle pass shifts are exactly `[2,3,4,2,4,3,4,2]` in label-index space. On each pass they
map the five sources bijectively to the five targets, never to self and never to the designated forward
successor. Crucially, teacher validation is against the **commanded shuffled target** for that pass,
not against the forward target. The ledger records both. A failed shuffled transition is not retried
or replaced and makes the arm `INVALID-WRITE`.

## 7. Every write carries its bones

Every trained unit/arm has exactly 40 write IDs:

```text
unit / arm / TRAIN_AFTER_TEACHER_VALIDATION / pass(0..7) / source_label(-2..2)
```

Each event records the scientific and commanded targets, decoded teacher state, exact validation
predicate hash, stage, seed-manifest digest, RNG row IDs and before/after state hashes, beta/nudge/step,
loss and telemetry hashes, raw and canonical `K_before`, `delta`, and `K_after` hashes, reciprocity,
write bit, and hash-chain links. Copied/read-only arms have zero training writes and exact source
lineage.

Hashes cannot eat their own tails. `telemetry_record_sha256` is SHA-256 of the RFC-8785 canonical
telemetry object with `telemetry_record_sha256` omitted. `event_sha256` is SHA-256 of the canonical
write event with `event_sha256` omitted and `previous_event_sha256` retained. Null, empty, zero, and
fixed-point placeholders are forbidden in either preimage.

Each `(unit_id,trained_arm_id)` has its own 40-event chain ordered by
`ordinal=5*pass+source_index`. Its frozen genesis preimage is the UTF-8 string
`two-slot-delay-covariance-v4-ledger-genesis-v1` followed by exactly one NUL byte, whose SHA-256 is
`84b4a8371e4f08eb8a7f21c3a1dd38dae9bad0c87dae2927405e0af1bc0784ab`. Ordinal zero points to this
genesis; every later event points to the immediately preceding `event_sha256`.

Canonical float arrays use a frozen tagged little-endian encoding with shape prefixes; NaN, infinity,
negative zero, and shape ambiguity are rejected. Slot-swapped artifacts are unpermuted to logical
`P`-then-`L` order before canonical hashing.

The observed write set must equal the expected Cartesian product exactly. No missing, duplicate,
extra, retried, replacement, or out-of-stage write is tolerated. A disposable mutant deletes the
lexicographically final event and must die as `INVALID-WRITE-SENTINEL`. Another changes `K[0,16]` by
one ulp without changing `K[16,0]` and must die as `INVALID-RECIPROCITY`. If either corpse walks, the
validator is invalid.

## 8. Eight-debt EP telemetry and its ceiling

The companion Lean artifact proves a **conditional residual decomposition**, not an unconditional
device refinement. Its eight debts are retained separately:

1. device-write;
2. projection;
3. EP-gradient/local-gain alignment;
4. finite nudge;
5. finite settle;
6. sampling;
7. calibration;
8. observation.

Every EP write logs free, minus, plus, sampling, nudge, loss, calibration, observation, projection,
and device-write stage hashes. Minus and plus begin from byte-identical copies of the free terminal
state and reuse the same signed-phase Gaussian increment array; nudge sign is the only changed input.
The machine-readable list is closed: the event field-name set must equal it exactly, including all
loss/target, start/terminal, sample/observable, contrast/status, innovation/direction, and residual
hashes. An extra field is as invalid as a missing one; it cannot become a side channel.

`null` never means zero. Because this toy has no certified exact Gibbs reference and no protected
parameter chart, `exactGradient`, `idealGain`, nudge error, and alignment residual remain explicitly
`UNAVAILABLE/UNASSESSED`. High successor fidelity cannot promote them.

No numerical residual bound is frozen in this behavioral draft, so no refinement claim is available.
A successor seeking one must freeze nonnegative bounds for all eight debts **before** its execution
lease. Bounds selected from Candidate telemetry are forbidden. The theorem’s zero-residual corollary
also does not prove that innovation is nonzero, protected rank grew, or a semantic task was learned.

## 9. Freshness and seed custody

Twenty-four units use IDs `1000..1023` under namespace
`two-slot-delay-covariance-v4-20260820-frozen-v2`. Every logical stream is enumerated by:

```text
unit / scope / owner / role / counter / distribution / draw_count / u63
```

The message grammar and unsigned-big-endian `u63(SHA-256)` rule are exact in the JSON. Scopes are
`UNIT_SHARED`, `COVARIANCE_PAIR`, `ARM`, and `COMPARISON`; every owner, role, counter interval,
distribution, and draw count is closed. The JSONL manifest contains the resulting rows, sorted and
sealed at 28,824 rows by SHA-256
`b824ff567100f4bb357c3b88c3c184fb7f62eca4d950bd9b0c10107b52ab7af3`.

Counters are bijective coordinate encodings. With pass `p`, source index `i`, query replica `q`, and
slot indices `s(P)=0`, `s(L)=1`, code offsets use `5*s+i`; every training initial/Langevin role uses
`5*p+i`; every teacher/student query role uses `10*i+q`; and a comparison bootstrap uses counter zero
under unit `ALL` and its comparison-ID owner. No alternate counter derivation is permitted.

A seed-only check may verify grammar, values, uniqueness, pilot exclusions, row completeness, and
digest. It may not instantiate the oscillator, settle, sample, score, preview, discard, or replace a
seed. One fresh PCG64 generator is used per manifest row and consumes exactly the declared draws.

## 10. Inference and terminal labels

Each unit contributes one fidelity per arm from 50 balanced queries—ten per label. Those queries are
repeated observations, not 1,200 independent trials. Every directional comparison freezes its left
and right endpoint, `left-right` direction, family ID, and unique bootstrap stream. A unit is a sign
success only when `D_u>0`; zero and ties fail. Missing or selectively omitted endpoints make execution
invalid rather than shrinking the cohort.

The four Holm families are frozen at `alpha=0.05`: primary/reverse chance (4), one-sided forward damage
(4), optional witness-gated adjoint (8), and other destructive controls (8). Within each family, sort
by `(raw_p, comparison_id)` and apply Holm in that order. The exact covariance family has two bytewise
comparisons, no alpha, p-value, or bootstrap RNG. Directional comparisons use 100,000 paired resamples
of 24 unit IDs; their 2.5% lower mean-difference bound must be strictly positive.

The primary lower confidence bound must exceed exact chance `1/5`; it is not copied from V3 fidelity.
Covariance is exact canonical equality. One-sided controls are judged first by forward-fidelity damage,
not by an assumed reverse decode. The optional adjoint token has its own witness and gates.

Terminal selection is deterministic: evaluate this list from top to bottom and emit exactly the first
true token. The stronger token precedes the base token, and the base predicate explicitly excludes the
stronger predicate:

```text
INVALID-ENVIRONMENT
INVALID-SEED
INVALID-EXECUTION
INVALID-WRITE
INVALID-RECIPROCITY
INVALID-VALIDATOR
SUPPORTED-ADJOINT-TOY
SUPPORTED-TOY
NEGATIVE
```

## 11. Required lifecycle

Before any execution, a successor must provide:

1. a governed WorkSpec naming exact read/write paths and this draft’s reviewed successor;
2. a frozen implementation and validator with their hashes filled;
3. an exact environment/container identity;
4. any claimed eight-debt bounds frozen ex ante, or an explicit no-refinement status;
5. a seed-only preflight incapable of settling or scoring;
6. a one-shot execution lease and immutable output target;
7. independent results review and adjudication.

The little machine does not get to say “I learned time” because the ports carried an arrow, or “my
adjoint knows reverse” because a transpose appeared on paper. It must show every write, pair every
covariance particle with its slot-swapped twin, keep all eight debts visible, and stop exactly where
its witness stops.
