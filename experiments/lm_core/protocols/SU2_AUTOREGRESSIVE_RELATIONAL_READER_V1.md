# SU(2) AUTOREGRESSIVE RELATIONAL READER v1 — preregistration

**Status:** design only; no runner, pilot, geometry, seed value, fitted weight,
scientific number, or result exists under this protocol. This file must be
committed alone and independently reviewed before implementation begins.

**Work item:** `LMWORK-0013`

**Question:** `WIRE:SU2:AUTOREGRESSIVE_RELATIONAL_READER:PREREG_V1`

**Authority before this file exists:**
`a5c4a26690d6a42819bb3ff4d31badcefd1b92eb`

**Authority tree:** `43c44d7ad4e1e90fffaeffd119ceccab68ca358b`

**Context:** `/tmp/LMWORK-0013-context-live.json`, internal
`context_sha256 = c80358cffbb9d153c4909e41bc0be5eb6d14aa7495049b34226a44e3f42eaa2d`

**Author session:** `20260811T191127Z-codex-sol-02329632`

**Claim lease:** `20260811T191156Z-LMWORK-0013-354382ee`

## 0. The narrow question

Can one fixed, exact-quaternion, permutation-equivariant, relational and
autoregressive reader recover the temporal order of three known tokens from a
supplied SU(2) group word on geometries not used to fit the reader, without an
order argument, a permutation class, an exhaustive candidate set, a factorial
index, a dense permutation graph, or hidden factorial preprocessing?

The reader receives a legitimate query cue: the **unordered** set of the three
token identities paired with their public SU(2) encodings. It also receives one
post-seal carrier quaternion. It does not receive the order, a rank, a first or
last token, an order-specific candidate list, an oracle score, a pristine
pre-corruption carrier, or an episode manifest.

This is a reader-qualification experiment only. A positive result does **not**
establish that BODY or WIRE learned, wrote, stored, retained, routed, planned,
acted on, or autonomously generated a sequence. The carrier is constructed by
the external instrument immediately before the read. There is no delay,
maintenance, substrate evolution, or organism update in v1.

## 1. What the existing record permits—and does not

- `LMEV-0009` binds the kernel-clean non-abelian algebra and transport cohort.
  It explicitly says that no SU(2) task carrier was thereby run or measured.
- `LMEV-0048` reports order-sensitive SU(2) geometry but no qualified frozen
  reader; it also records that the local BCH route is closed at the tested
  generator scale.
- `LMEV-0049` voids the original composition positive because the true order
  reached the reader after the delay. This protocol treats post-seal truth
  reachability as fatal even if accuracy is otherwise perfect.
- `LMEV-0052` leaves held-out, end-to-end non-enumerative sequence reading open.
  Its exhaustive oracle is information-presence evidence only; its PAIRCOM,
  PEEL, rank and ASCENT families are not inherited here.
- `Foundation.Rung0.no_single_secondOrder_reader_6_to_3` rules out injective
  recovery by one real-linear six-to-three observation surrogate. It does not
  rule out this nonlinear, cue-conditioned, multi-relation reader.
- `Foundation.Rung0.bracket_smul_smul` and `plaquette_so3` establish a
  non-degenerate bilinear bracket witness. They do not prove that the carrier
  stores order or that this reader works.

No formal theorem is treated as empirical reader evidence, and no empirical
result in this protocol modifies a Lean claim.

## 2. Exact quaternion and carrier convention

All scientific arithmetic is IEEE-754 binary64, round-to-nearest ties-to-even,
on a pinned single-threaded CPU runtime. No fused multiply-add may be introduced
unless the built candidate and independent replay both bind the same operation
trace. Non-finite values are an immediate `RUN_INVALID`.

Every displayed arithmetic expression is a normative binary64 syntax tree:
each primitive add, subtract, multiply, divide or square root rounds before its
parent executes. Coordinate folds use `(w,x,y,z)` order for four-vectors and
`(x,y,z)` order for three-vectors. Thus squared norm is
`(((w*w + x*x) + y*y) + z*z)`. For second vector `(a,b,c)`, dot is
`((x*a + y*b) + z*c)` and cross is
`(y*c-z*b, z*a-x*c, x*b-y*a)`. Each vector coordinate in Hamilton
multiplication adds the matching coordinate of `w*(a,b,c)`, then that of
`s*(x,y,z)`, then the cross coordinate.
Matrix dot products and set sums use the canonical loop orders stated below.
`sqrt`, `tanh`, `exp`, `log`, `sin`, and `cos` resolve only to the hashed libm
symbols in the toolchain manifest. No algebraically equivalent reassociation,
extended-precision register, vector reduction, or implicit library RNG is an
allowed implementation.

A quaternion is the ordered real tuple

```text
q = (w, x, y, z) = (w, v),  v = (x,y,z).
```

Hamilton multiplication is **left-to-right as written**:

```text
(w,v) ⊗ (s,u) = (w*s - v·u,  w*u + s*v + v×u).
```

Conjugation is `q* = (w,-x,-y,-z)`. Every generated token is normalized once;
for a unit quaternion, inverse is exactly the conjugate operation in the code:
`q⁻¹ := q*`. The identity is `(1,0,0,0)`. The scalar trace coordinate is
`τ(q) := w`, one half of the complex `2×2` SU(2) trace.

There is **no** `q ~ -q` quotient. Those are distinct SU(2) elements even though
they induce the same SO(3) rotation. There is no sign canonicalization, matrix
projection, logarithm, exponential, principal branch, BCH series, tangent-space
approximation, or commutator-axis feature in the primary path.

For temporal order `(t₁,t₂,t₃)` and public token quaternions `q_t`, the
external write instrument starts from `H₀ = 1` and left-multiplies:

```text
H₁ = q_t₁ ⊗ H₀
H₂ = q_t₂ ⊗ H₁
H₃ = q_t₃ ⊗ H₂ = q_t₃ ⊗ q_t₂ ⊗ q_t₁.
```

Products and autoregressive residuals are not renormalized; doing so would be a
different carrier/read map. Norm drift is recorded and independently replayed.
`H₃` is the sole episode-specific carrier passed across the truth seal. The
write instrument is not an organism organ and earns no write or storage credit.
An independent convention oracle must reproduce every token norm and carrier
coordinate from the recorded tokens and order before reader scoring is opened.

## 3. Geometry and cohort generation

### 3.1 Two-stage root release without evaluation preview

No root value may be computed, printed, stored, searched, or previewed until:

1. this preregistration has a commit `P`;
2. a runner-only built candidate has a commit `B`;
3. a genuinely fresh built-software referee has issued a committed PASS event
   whose `content_sha256` is `R`; and
4. the control plane has released the run.

After those conditions, the trusted coordinator takes exactly the first 32
bytes returned by one source-bound OS CSPRNG call as `TRAIN_RELEASE_NONCE`; no
retry, inspection, selection, or redraw is legal. The first-stage 32-byte root
for role `role` and index `i` is

```text
SHA256(
  UTF8("LM-SU2-TRACESET-AR-V1|TRAIN") || 0x00 ||
  HEX-DECODE(P) || HEX-DECODE(B) || HEX-DECODE(R) || 0x00 ||
  TRAIN_RELEASE_NONCE || 0x00 ||
  UTF8(role) || 0x00 || U64_BE(i)
).
```

Only `MODEL_INIT`, `PLANT_MODEL_INIT`, and `TRAIN` are legal first-stage roles.
The trainer receives those derived roots, the frozen source/toolchain, and
nothing else. In particular, `VALID`, `TEST`, their root secret, their geometry,
their episode identities, and their carriers do not yet exist.

The trainer performs exactly the fitting procedure in §4.4 for MAIN and
PLANTED_LOCAL. Canonical model bytes are the ASCII protocol/model identifier,
NUL, followed for each tensor in §4.4 order by its NUL-terminated name, unsigned
big-endian 64-bit rank and dimensions, then every IEEE-754 binary64 word in
unsigned big-endian byte order. Hashes
`W_MAIN=SHA256(canonical_MAIN_bytes)` and
`W_PLANT=SHA256(canonical_PLANT_bytes)` and the bytes themselves are durably
sealed. The trainer and every
descendant are then killed. A custody walker must prove no process, descriptor,
IPC endpoint, shared-memory object, mutable cache, or trainer-readable temporary
survives.

Only after both weight hashes and the trainer-death receipt are durably sealed
does the trusted coordinator take exactly the first 32 bytes from a new
source-bound OS CSPRNG call as `EVAL_RELEASE_NONCE`, again with no redraw. This
nonce must not have existed while the trainer was alive and is never released
to a trainer. The second-stage root is

```text
SHA256(
  UTF8("LM-SU2-TRACESET-AR-V1|EVAL") || 0x00 ||
  HEX-DECODE(P) || HEX-DECODE(B) || HEX-DECODE(R) || 0x00 ||
  W_MAIN || W_PLANT || 0x00 || EVAL_RELEASE_NONCE || 0x00 ||
  UTF8(role) || 0x00 || U64_BE(i)
).
```

Only `VALID` and `TEST` are legal second-stage roles. Their complete root
manifest is therefore cryptographically downstream of the frozen weights and a
post-training secret. A fresh evaluator process receives the frozen weights and
second-stage roots but no optimizer or training capability. Any evaluation
root materialization before trainer death, any trainer access to the second
stage, or any weight change after it is `TRUTH_SEVERANCE_FAIL`.

Roles and counts are frozen as:

```text
MODEL_INIT: 1 root
PLANT_MODEL_INIT: 1 root
TRAIN:     32 roots, 384 episodes per root
VALID:      8 roots, 384 episodes per root
TEST:       8 roots, 768 episodes per root
```

The roles and stages are domain-separated and no root can migrate between them.
The two release nonces and their exact CSPRNG receipts are retained for
independent reconstruction after the run but remain capability-separated as
above. `VALID` is reported only after the weights are frozen and cannot select
a checkpoint, architecture, threshold, seed, feature, or training duration.
The final epoch is always scored. The eight test roots are a resource-bounded
robustness panel, not eight IID organisms.

### 3.2 Counter stream and unit-quaternion sampler

For root `r`, stream name `d`, and counter `k`, a block is

```text
SHA256(r || 0x00 || UTF8(d) || 0x00 || U64_BE(k)).
```

Its four consecutive unsigned big-endian 64-bit words become

```text
x_j = 2 * (((word_j >> 11) + 0.5) / 2^53) - 1,  j=0..3.
```

Evaluate

```text
s = (((x_0*x_0 + x_1*x_1) + x_2*x_2) + x_3*x_3)
```

with the rounded operation tree from §2. Reject a block unless
`2^-40 <= s <= 1`; otherwise advance `k`. Accept
`q_j = x_j/sqrt(s)` in coordinate order. Then independently evaluate the
**squared norm**, not the norm,

```text
n2 = (((q_0*q_0 + q_1*q_1) + q_2*q_2) + q_3*q_3)
norm2_ok := abs(n2 - 1.0) <= 0x1.0p-49.
```

Every multiply, add and the subtraction inside `abs` rounds to binary64 in the
displayed order. Here one stated ulp is explicitly the upward spacing at
binary64 `1.0`, `nextafter(1.0,+infinity)-1.0 = 2^-52`; therefore the frozen
bound `0x1.0p-49` is exactly eight such ulps. No local-ulp, downward-spacing, or
extra square root interpretation is legal. Token construction consumes accepted
blocks in counter order. Each geometry root has a pool of 48 token quaternions
with token identities `(root-role, root-index, token-index)`. Duplicate raw
blocks, duplicate token quaternions, failure of `norm2_ok`, or more than 4096
rejections is `GEOMETRY_INVALID`; there is no replacement root.

Within a named stream, digest blocks and then their four words are consumed in
ascending order. `randbelow(n)` consumes a fresh unsigned 64-bit word, accepts it
only below `floor(2^64/n)*n`, and returns its remainder modulo `n`; rejected
words are discarded. Fisher-Yates uses this `randbelow` at indices 2 then 1.

The exact stream domains are:

```text
GLOROT
TOKEN_POOL
TOKEN_SET\0<U64_BE(episode_index)>
ORDER\0<U64_BE(episode_index)>
CORRUPT\0<U64_BE(episode_index)>
ORDER_SHUFFLE\0<U64_BE(episode_index)>
U1_PHASE\0<U64_BE(token_index)>
```

This list is exhaustive; every other stream-domain byte string is invalid.
Angle brackets describe raw bytes, not ASCII. `GLOROT` is root-scoped and legal
only with the sole `MODEL_INIT` root for MAIN or the sole `PLANT_MODEL_INIT`
root for PLANTED_LOCAL; each starts at block counter zero and no word crosses
between them. `TOKEN_POOL` alone constructs the
48-token root pool. Every episode-scoped stream includes its index in the domain
above and starts at block counter zero; no episode inherits a cursor from
another episode. `U1_PHASE` is token-scoped and likewise starts at zero. Each
episode selects three distinct token indices using unbiased rejection from its
`TOKEN_SET` stream, then generates one temporal order by a three-element
Fisher-Yates shuffle from the independent `ORDER` stream. Only that one
length-three order exists for the episode. There is no six-class order ID and no
list of the six possible orders. Token-set selection, order, control corruption,
and initialization use the disjoint counter streams above. Training-batch order
instead uses the source-separated direct digest in §4.4 and consumes no counter
stream word.

## 4. The primary reader: `TRACESET_AR`

### 4.1 Exact trace-word features

At a decoding stage let `R` be the current residual carrier, `S` the unordered
remaining token map, `c in S` a candidate for the **latest** remaining token,
and `j in S ∖ {c}` another token. Define the 12-vector

```text
p(R,c,j) = [
  τ(c),
  τ(j),
  τ(R),
  τ(c ⊗ j),
  τ(c⁻¹ ⊗ j),
  τ(c ⊗ R),
  τ(c⁻¹ ⊗ R),
  τ(j ⊗ R),
  τ(j⁻¹ ⊗ R),
  τ(c ⊗ j ⊗ R⁻¹),
  τ(j ⊗ c ⊗ R⁻¹),
  τ(c⁻¹ ⊗ R ⊗ j⁻¹)
].
```

These are exact finite group products followed by the scalar trace coordinate.
They are nonperturbative and invariant under one simultaneous SU(2)
conjugation of `R` and every token. The two oriented three-word traces are not
collapsed into an unordered pair statistic.

This is common-frame conjugation invariance, not a theorem of covariance under
independent local gauge changes. The public token encodings and carrier must be
expressed in the same frozen frame. No local-gauge or connection-routing claim
may be inferred from this experiment.

### 4.2 Fixed shared set network

The pair encoder is shared for every `(c,j)`:

```text
Φ(p) = tanh(WΦ2 * tanh(WΦ1*p + bΦ1) + bΦ2)
WΦ1: 48×12, bΦ1: 48, WΦ2: 48×48, bΦ2: 48.
```

Candidate `c` receives the order-free sum

```text
e_c = sum_{j in S ∖ {c}} Φ(p(R,c,j)).
```

Canonical public token identity is the tuple
`(root-role, root-index, token-index)` serialized as length-prefixed ASCII role
followed by two unsigned big-endian 64-bit integers. At every stage candidates
`c` are enumerated in lexicographically ascending serialized-identity order;
for each candidate, `j` is enumerated in the same order. The sum defining
`e_c` is a binary64 left fold in that exact `j` order. Token identity is legal
only as a map key, enumeration key, and emitted identifier; no byte or numeric
function of it may enter `p`, a learned feature, or a score.

Its seven self/stage values are

```text
u_c = [τ(R), τ(c), τ(c⁻¹⊗R), |S|/3,
       1[|S|=3], 1[|S|=2], 1].
```

The shared score head is

```text
ρ([e_c,u_c]) = wρ * tanh(Wρ2 * tanh(Wρ1*[e_c,u_c] + bρ1) + bρ2) + bρ
Wρ1: 48×55, bρ1: 48, Wρ2: 48×48, bρ2: 48,
wρ: 1×48, bρ: 1.
```

The model has exactly **8,065** trainable binary64 scalars. There is no token-ID
embedding, positional embedding, geometry-specific parameter, per-order
parameter, recurrent hidden state, attention cache, lookup table, or fitted
preprocessor. Reordering the input container leaves every candidate score
unchanged; relabeling tokens relabels the corresponding scores and output.

### 4.3 Autoregressive decode

Start with `R := H₃` and the unordered three-token set. At `|S|=3` and then
`|S|=2`:

1. compute every candidate score by the shared rule above;
2. compare scores in canonical candidate order and require a unique binary64
   maximum;
3. name the first-stage winner `first_winner` and the second-stage winner
   `second_winner`; each is the latest token in its then-current suffix;
4. update `R := q_winner⁻¹ ⊗ R`; and
5. remove that token from `S`.

The last remaining token is the earliest. The exact successful output is

```text
(last_remaining, second_winner, first_winner).
```

No dictionary iteration order, score-sort stability, or arbitrary tie-break may
affect this tuple. On an exact score tie, the reader emits instead the canonical
no-credit object

```text
{status:"AMBIGUOUS", stage_size:|S|,
 tied_candidate_ids:[identities in canonical order], decoded_order:null}.
```

A MAIN ambiguity is terminal `READER_AMBIGUOUS`; a PLANTED_LOCAL or null-arm
ambiguity counts as an incorrect prediction and can earn no credit. The emitted
successful tuple is the only full-order object the reader may construct. It is
never fed back as a candidate, label class, or search key.

This is not `PAIRCOM`: it uses no commutator/cross-product axis, sign
calibration, pairwise win, or Copeland aggregation. It is not `PEEL_BIDIR`: it
never chooses a left-versus-right side and never scores residual norm. It is not
BCH: it uses no logarithm or local series. Source copying or imports from any of
those readers is an absolute stop.

### 4.4 Frozen fitting and numerical procedure

Training is supervised reader fitting, not organism learning. Teacher forcing
supplies only the next local candidate at the two nontrivial suffix decisions.
Labels have shape `batch × 2` and each label is an index into the current set of
size three or two. No permutation class, rank vector, all-order target, or
factorial vocabulary exists.

- runtime: pinned Python, interpreter, libm and numerical-library bytes, pinned
  CPU feature mask, one thread, no BLAS, no FMA, and no fast-math;
- dtype: binary64 for inputs, weights, optimizer state, elementary functions,
  gradients and loss; all constants are parsed once under the pinned runtime and
  their resulting 64-bit words are recorded before training;
- parameter serialization and initialization order:
  `WΦ1, bΦ1, WΦ2, bΦ2, Wρ1, bρ1, Wρ2, bρ2, wρ, bρ`, each matrix
  row-major and each vector ascending index;
- every bias is initialized to exact positive binary64 zero. For each weight
  tensor, with its displayed `(fan_out,fan_in)`, set
  `limit=sqrt(6/(fan_in+fan_out))`. Consecutive words from the model's sole
  `GLOROT` counter stream, digest block then word `0..3`, map as
  `u=((word >> 11)+0.5)/2^53` and `weight=(2*u-1)*limit`, in the serialization
  order above. MAIN uses only `MODEL_INIT`; PLANTED_LOCAL uses only
  `PLANT_MODEL_INIT`. There is no library initializer;
- batch size: exactly 256 episodes; the 32 TRAIN roots times 384 episodes form
  exactly 12,288 episodes and 48 complete batches per epoch, with no remainder;
- epochs: exactly 64, hence exactly 3,072 optimizer steps;
- for epoch `e=0..63`, each episode `(train_root_index, episode_index)` receives
  sort key
  `SHA256(TRAIN_root || 0x00 || UTF8("BATCH-ORDER") || 0x00 || U64_BE(e) ||
  U64_BE(episode_index))`; sort by the 32 key bytes, then the episode tuple as an
  deterministic collision tie-break. MAIN and PLANTED_LOCAL use this same order;
- candidate softmax uses canonical candidate order, `m=max(scores)`, then
  `log(sum_i exp(score_i-m))-(score_truth-m)`. The sum is a left fold. Batch
  loss is the left-folded sum of the two decision losses for each episode in
  batch order, multiplied once by exact binary64 `1/512`;
- `tanh`, `exp`, `log` and `sqrt` are the exact functions from the hashed pinned
  libm. Every dot product loops input index upward; matrix rows loop upward;
  reverse-mode operations execute in reverse source-graph order; gradient
  contributions are accumulated decision, episode, then parameter in the
  canonical orders above. Parallel, vector, or tree reductions are forbidden;
- AdamW constants are `lr=0.001`, `beta1=0.9`, `beta2=0.999`, `eps=1e-8`, and
  `weight_decay=1e-4`. Every scalar starts with `m=+0.0`, `v=+0.0`; power states
  start at `beta1_pow=1.0`, `beta2_pow=1.0`. At 1-based step `t`, first update
  powers by `beta1_pow := beta1_pow*beta1` and
  `beta2_pow := beta2_pow*beta2`, then in parameter serialization order compute

  ```text
  m := beta1*m + (1-beta1)*g
  v := beta2*v + (1-beta2)*(g*g)
  mhat := m/(1-beta1_pow)
  vhat := v/(1-beta2_pow)
  adaptive := lr*(mhat/(sqrt(vhat)+eps))
  decayed := p - lr*weight_decay*p   # weight tensors and wρ only
  p := decayed - adaptive
  ```

  Bias vectors and `bρ` are the no-decay group and use `p := p-adaptive`.
  Parentheses and statement order above are normative; no fused or algebraically
  rearranged implementation is equivalent for this protocol;
- no dropout, clipping, schedule, early stop, restart, hyperparameter sweep,
  validation selection, calibration, or post-fit threshold choice;
- the final update of epoch 64 is the sole frozen reader. Its canonical bytes
  are hashed before the trainer dies as required by §3.1.

Every stream domain and episode coordinate is recorded; no stateful library RNG
is permitted anywhere. Any elementary-function, reduction, initialization,
batch-order, gradient, optimizer-state, final-weight, inference, or control
output disagreement under the bound replay is `NONDETERMINISTIC_EXECUTION`,
before scientific scoring.

## 5. No-factorial construction and resource audit

Except for the six-literal U1 commutativity assertion in §7, the ban covers
source, preprocessing, training, validation, inference, controls, reporting
helpers, cached artifacts, and library calls. None may construct, iterate, rank,
unrank, index, label, cache, or graph the complete order set.
Specifically forbidden are `itertools.permutations`, factorial-derived array
sizes, next-permutation routines, order-class centroids, all-order forward
tables, candidate-order beams, permutation IDs, dense order-neighbor graphs,
and an equivalent object hidden behind memoization or a subprocess.

For one `L=3` inference, both envelopes have exactly 8 ordered
`(candidate,other)` feature evaluations (`3*2 + 2*1`), 5 candidate scores
(`3 + 2`), and 1,248 `tanh` scalar evaluations. Their separate mandatory
resource envelopes are:

| reader | parameters | neural multiply-accumulates | live-scalar cap |
| --- | ---: | ---: | ---: |
| MAIN, 12-value pair input | exactly 8,065 | exactly 48,000 | at most 9,000 |
| PLANTED_LOCAL, 13-value pair input | exactly 8,113 | exactly 48,384 | at most 9,100 |

The additional 384 PLANTED_LOCAL MACs are exactly `8 * 48`, one added input
times 48 first-layer outputs for each pair evaluation. A shared or mislabeled
counter envelope is `COMPLEXITY_CONTRACT_FAIL`. Each inference additionally has
at most 200 Hamilton products and at most 5 cached conjugates/inverses. No
order-valued object may exist except the one episode truth before seal, the one
decoded output after inference, and the narrowly isolated U1 commutativity
fixture below; the latter is never reader input, preprocessing, or a candidate
set.

The built candidate must expose counters around the sole Hamilton-product,
trace-word, layer, allocation and decode-entry functions. A static AST/import
walk and a runtime allocation census must cover the main process and every
child. Preprocessing is streamed; no full training corpus tensor is permitted.
Peak logical tensor bytes and OS RSS are recorded for training and inference.
Any missing counter, unclassified collection axis, cap exceedance, or factorial
object is `COMPLEXITY_CONTRACT_FAIL`, regardless of accuracy.

The only asymptotic statement permitted is that this specified `L=3` reader's
candidate/pair structure is quadratic in the number of remaining tokens. This
experiment does not establish a useful reader for `L>3` or a complexity lower
bound for any other reader class.

## 6. Seal, custody and legitimate information flow

The training process may access TRAIN truth only to construct `H₃` and the two
teacher-forcing labels. It never receives VALID or TEST roots. The fresh
evaluation parent may access one VALID/TEST truth only to construct that
episode's carrier and later score the child output. Immediately after carrier
construction it seals the truth object. TEST runs the reader in a fresh
deny-by-default child process whose
serialized input is exactly:

```text
protocol/version hashes; frozen weight hash; H₃; unordered
{token_id -> quaternion}; and fixed reader constants.
```

The child receives no root bytes, release nonce, episode seed, order, rank,
answer, manifest path,
writer state, pristine alternate carrier, evaluator object, filesystem, network,
environment secret, shared cache, clock, random source, or IPC endpoint beyond
its input and output pipes. The reader is deterministic and consumes no RNG.
Scoring occurs in a distinct parent only after the child exits.

A poison truth object raises on every method, indexing, conversion, copy,
serialization and comparison operation. In addition, **before every scientific
read**, the evaluator arms a hostile decoy in every evaluator-shaped parent
namespace and capability slot known to the complete dependency closure. Its
false order is the one-step cyclic rotation `(t2,t3,t1)`, its canary is unique to
the episode, and every access raises while incrementing an external counter.
The decoy and its canary must be absent from serialized child bytes and child
maps. Actual MAIN output must be byte-identical with the armed decoy and with
the evaluator capability wholly absent. Before scoring, a source-isolated
intentionally leaky reader must be denied or trip the decoy, proving the test is
live; that fixture can earn no reader credit. Post-seal truth and decoy access
counts must both be exactly zero. Reader signatures, serialized bytes, OS
access denials, decoy receipts and child process maps are retained. Any truth or
decoy reachability, or any output difference, is `TRUTH_SEVERANCE_FAIL`;
accuracy is not interpreted.

## 7. Frozen controls

Every control uses the same TEST episodes, token sets, and process boundary.
Controls 2–6 use frozen MAIN weights and MAIN reader code, with only the named
input transformation. PLANTED_LOCAL alone uses its separately frozen weight
bytes and the one explicitly widened input in control 1.

1. **PLANTED_LOCAL (positive instrument).** An isolated copy of the architecture
   receives one additional candidate-local scalar equal to `+1` for the true
   next candidate and `-1` otherwise at each of the two steps. It is trained by
   the same fixed procedure and same TRAIN records, from the sole
   domain-separated `PLANT_MODEL_INIT` root. Only after both frozen model hashes
   are sealed and the trainer is dead is it evaluated on the same released
   VALID/TEST episode records as MAIN. Its pair encoder has input width 13
   and therefore exactly 8,113 parameters; every other dimension is unchanged.
   It must achieve at least `0.99` full-order accuracy on every test root. This
   truth-bearing channel is instrument-only, is source-separated from MAIN, and
   its presence in any MAIN byte is `TRUTH_SEVERANCE_FAIL`.
2. **U1.** Let `M=2^53`. For token `t`, take
   `a_t=(first_U64(U1_PHASE(t)) >> 11)` and the exact integer
   `b_t=2*a_t+1`. Its public token angle is
   `theta_t=pi*(float64(b_t)/float64(M))`, where `pi` has binary64 word
   `0x400921fb54442d18`; represent the token as
   `(cos(theta_t),sin(theta_t),0,0)`. The U1 carrier is **not** formed by a
   floating multiplication fold. Compute the exact unsigned modular
   accumulator

   ```text
   B = (b_t1 + b_t2 + b_t3) mod (2*M)
   ```

   and only then convert once:
   `theta_H=pi*(float64(B)/float64(M))` and
   `H_U1=(cos(theta_H),sin(theta_H),0,0)`. Before any U1 score is opened, a
   source-isolated fixture streams the six literal index arrangements
   `(0,1,2),(0,2,1),(1,0,2),(1,2,0),(2,0,1),(2,1,0)`, retains no order table,
   recomputes `B` and `H_U1` for each, and asserts all six carrier byte strings
   are identical. This is the sole fixed-size exception to the no-complete-order
   fixture ban; it is never passed to either reader and cannot select or score a
   candidate. Failure is `U1_CONTROL_FAIL`. The frozen MAIN reader is applied
   without refitting.
3. **CARRIER_CORRUPT.** Replace `H₃` after seal by an independent unit quaternion
   from the `CORRUPT` stream; tokens and labels are unchanged. No norm or scalar
   trace from `H₃` is retained.
4. **ORDER_SHUFFLE.** Within each root and token triple, pair each carrier with a
   separately generated uniform order conditioned to differ from its true
   order. Both marginals remain uniform; the pairing is false. No all-order list
   is built to perform the conditioning. Attempts `0..4095` consume consecutive
   words from that episode's `ORDER_SHUFFLE` stream and apply the exact
   three-element Fisher–Yates procedure. Accept the first unequal order. If all
   4096 attempts equal the true order, emit `RUN_INVALID`; do not replace the
   episode or root, change the offset, or continue drawing.
5. **NO_WRITE.** Replace `H₃` by the identity quaternion. Everything else is
   unchanged.
6. **TRUTH_SEVERANCE.** Run MAIN with the poison object and access-denied child
   boundary described in §6, with the evaluator-decoy armed before the read and
   again with the evaluator capability absent. Zero truth/decoy accesses and
   byte-identical reader outputs across all three forms are required; the leaky
   fixture must trip the armed form.

Controls 2–5 share every nuisance byte with MAIN and are paired episode by
episode. They do not receive distinct policy, geometry, order, or sampling RNG.

## 8. Scores and frozen decision rules

There are `N=768` TEST episodes per root. Chance under the declared uniform
three-element Fisher-Yates reference is the exact rational `1/6`. It is written
as that constant; no factorial routine exists.

For root `r`, with `C_r` exact full-order successes:

```text
MAIN_SIGNAL(r) :=
  15*C_r >= 4*N
  and sum_{k=C_r..N} choose(N,k)*(1/6)^k*(5/6)^(N-k) <= 1/160.
```

The first clause is a frozen practical margin of `0.10` above chance. The second
is the exact one-sided binomial tail with Bonferroni allocation `0.05/8`. It is a
finite reference-model check, not a claim about a population of minds.

For each null control `A` in `{U1,CARRIER_CORRUPT,ORDER_SHUFFLE,NO_WRITE}` and
root `r`:

```text
NULL_CLEAN(A,r) :=
  60*C_A,r <= 13*N
  and (C_r - C_A,r)/N >= 0.10
  and exact paired discordance tail(main <= A) <= 1/640.
```

`13/60` is chance plus `0.05`; `1/640` is `0.05/(8 roots * 4 nulls)`.
For paired MAIN/control outcomes, let `n10` count episodes where MAIN alone is
correct and `n01` episodes where the control alone is correct. The paired tail
is exactly
`P[Binomial(n10+n01, 1/2) >= n10]`; if there are no discordant episodes it is
one. Raw predictions, truth, per-step scores, tie flags and per-root counts are
retained; no pooling can rescue a failed root.

## 9. Absolute terminal-token precedence

Exactly one terminal token is emitted by first match:

1. `RUN_INVALID` — ancestry, hashes, toolchain, finite arithmetic, root
   authorization before the built-referee/control-plane release, episode counts,
   quaternion convention, process ownership, or record completeness fails,
   except for a more specific token below.
2. `GEOMETRY_INVALID` — any token sampler rejection cap, raw-block/token
   duplicate, norm bound, role/domain separation, episode stream, or independent
   geometry reconstruction check fails.
3. `NONDETERMINISTIC_EXECUTION` — any initialization, batch order, elementary
   function, reduction, gradient, optimizer state, frozen weight byte,
   inference, control output, or independent execution replay disagrees.
4. `COMPLEXITY_CONTRACT_FAIL` — any forbidden import/object/class/graph/search,
   missing operation or memory audit, or cap exceedance occurs.
5. `TRUTH_SEVERANCE_FAIL` — VALID/TEST reaches a live trainer; truth, order,
   rank, pristine carrier, manifest,
   answer-conditioned candidate or instrument-only plant reaches MAIN after
   seal; poison/decoy access is nonzero; the leaky fixture does not trip; or
   reader output changes across absent/poison/decoy replay.
6. `READER_AMBIGUOUS` — an exact candidate-score tie occurs on any MAIN TEST
   episode. The canonical ambiguity object in §4.3 is retained, no arbitrary
   order receives credit, and score-control outcomes are not interpreted.
7. `PLANTED_CONTROL_FAIL` — `PLANTED_LOCAL < 0.99` on any TEST root, counting a
   planted ambiguity as incorrect.
8. `U1_CONTROL_FAIL` — the six-carrier byte assertion or `NULL_CLEAN(U1,r)`
   fails on any root.
9. `CARRIER_CORRUPTION_FAIL` — `NULL_CLEAN(CARRIER_CORRUPT,r)` fails on any root.
10. `ORDER_SHUFFLE_FAIL` — `NULL_CLEAN(ORDER_SHUFFLE,r)` fails on any root.
11. `NO_WRITE_CONTROL_FAIL` — `NULL_CLEAN(NO_WRITE,r)` fails on any root.
12. `SU2_RELATIONAL_READER_QUALIFIED` — `MAIN_SIGNAL(r)` holds on all eight
    roots.
13. `SU2_RELATIONAL_SIGNAL_WEAK` — the exact binomial-tail clause holds on all
    roots but the practical-margin clause fails on at least one.
14. `SU2_RELATIONAL_READER_NOT_QUALIFIED` — every remaining complete run.

Only token 12 licenses the sentence:

> On this fresh held-out L=3 geometry cohort, the fixed TRACESET_AR reader
> extracted temporal order above its frozen practical and reference-model bars
> from the supplied SU(2) carrier without a factorial search object.

It never licenses “sequence memory,” “plan storage,” “routing,” “learning,” or
“the mind read its own thought.” Tokens 13 and 14 are valid negative outcomes,
not reasons to add a reader, alter a feature, inspect a root, or rerun.

## 10. Pre-run hard stops and deliverables

Stop before execution if:

- this file is not a strict ancestor of every implementation and number;
- any root is materialized before the committed built-referee PASS;
- a VALID/TEST root or `EVAL_RELEASE_NONCE` exists before both weight hashes are
  sealed and every trainer process is proven dead, or a frozen weight changes
  afterward;
- a builder changes a convention, feature, width, optimizer, epoch, cohort,
  control, threshold, operation cap or verdict;
- a prior PAIRCOM, PEEL, BCH, BRUTE or ASCENT implementation is imported,
  copied, adapted or used for calibration;
- any `L!`-indexed object other than the isolated six-literal U1 byte-identity
  fixture exists anywhere in the dependency closure;
- the exact scalar numerical executor, source/operation/allocation auditor,
  two-stage trainer/evaluator boundary, or hostile reader boundary is absent;
  or
- the independent convention oracle, planted control, U1 modular assertion,
  truth poison, or pre-read evaluator decoy cannot be built exactly as frozen.

A versioned amendment committed before any new number and freshly reviewed is
required to change this contract. The future result cohort must include the
preregistration, amendment chain if any, runner and full dependency manifest,
toolchain, both release-nonce receipts, trainer-death receipt, source audit,
operation/memory traces, frozen model bytes, raw episode/prediction records,
all controls, decoy/leaky-fixture receipts, independent reconstruction, verdict,
and fresh results review. No runner, pilot, result, packet transition, rung
credit, or architecture claim belongs to the present author task.
