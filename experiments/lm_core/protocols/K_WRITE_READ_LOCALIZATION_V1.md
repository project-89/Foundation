# K write/read localization v1 — preregistration

Status: **PREREGISTRATION ONLY — NO RUNNER, PILOT, SEED MATERIALIZATION, OR RESULT**

Work item: `LMWORK-0012`  
Question key: `RETENTION:K:DISJOINT_KEY_WRITE_READ_LOCALIZATION:PREREG_V1`  
Packet: `LM-CORE-RIG`  
Organ / rung: `RETENTION` / `RETENTION-1`  
Claim: `LM-RETENTION-CRITICAL`  
Claim ID: `20260811T185915Z-LMWORK-0012-58fd39ab`  
Author session: `20260811T185837Z-codex-sol-5316348b`  
Authority commit/tree: `a5c4a26690d6a42819bb3ff4d31badcefd1b92eb` / `43c44d7ad4e1e90fffaeffd119ceccab68ca358b`  
Rendered context substance SHA-256: `33415eb4b69da40116644c2740c81476378e95d910892a0dba2bf9dad56d978d`

## 1. One narrow question

Can one exposure write a single association selected from a balanced four-key/four-value factorial
into the reciprocal coupling field `K`, using a bounded edge-local coactivity update on a support
fixed before either label is known, and can a reader recover the value at zero delay from only the
sealed `K` and a genuinely value-independent key cue?

This is a deterministic mechanism-localization test. It is not a retention test: delay is exactly
zero. A positive result licenses only the following development statement:

> On this frozen synthetic task, a bounded target-blind-support local write forms one disjoint
> key-to-value association in `K` that is exactly readable from `K` plus the key cue.

It does **not** establish survival under delay, maintenance, robustness, criticality, sequence or
trajectory memory, routing, online autonomy, integration with `BODY`, or any Living Mind rung. It
does not grant claim, packet, capability, integration, independent-validation, or rung credit.

## 2. Evidence reconciled before design

These records constrain the protocol; none supplies a target value or gains new credit here.

- `LMEV-0046` source-reports a functional K read of `0.755` and a direct structural read of
  `0.731` against the actual chance floor `1/6 = 0.167`; `0.144` was a blind theta-snapshot arm,
  not chance. It is mixed, not independently validated, and not integrated. Its radial-erosion
  correction also prevents treating the historical maintenance interpretation as settled.
- `LMEV-0058` pins K as the carrier only as a design direction. It ran no experiment.
- `LMEV-0059` corrects the reader interface to **K plus a value-independent cue**, not K alone,
  and records why sparse support without amplitude and norm bounds is not an information bound.
  It also ran no experiment.
- `LMEV-0068` is the decisive negative predecessor. Its target-independent 55-unordered-pair,
  averaged Hebbian write produced no preregistered content-specific energy signal on any scoring
  seed. That verdict is limited to its exact geometry, dose, six-pattern task, and energy oracle;
  it is not an impossibility theorem for K. This protocol therefore changes the scientific
  question to a disjoint-coordinate, exact linear localization test rather than silently relaxing
  that failed gate.

The historical `0.755` and `0.731` are neither thresholds nor baselines for this experiment. No
historical metric is copied into an acceptance rule.

## 3. Exact formal context and its limits

The formal context is
`Foundation/Rung0_Substrate/AddressedBank.lean`, blob
`877fbd55562c5a787e3127b4fa8c198824cf0d38`, 4,094 bytes, SHA-256
`4439450a3044a3bcd306bf6cc41f9f8abdc6de42a115177f1624b6fdb4510361`.

- `Foundation.Rung0.cue_conditioned_linear_addressing` proves that an **already written** finite
  linear bank with orthonormal cues returns a scalar payload under the exact matching cue.
- `Foundation.Rung0.orthonormal_address_capacity_le_finrank` bounds the number of exact mutually
  orthogonal addresses by ambient finite dimension.

For each value coordinate, the planted Q-to-V block below is a scalar addressed bank. Applying the
first theorem coordinatewise explains the exact planted read. That coordinatewise interpretation is
context, not a new Lean theorem in this work.

Neither theorem proves the writer, vector-valued retrieval as one packaged theorem, learning,
settling, noise or partial-cue correction, nonorthogonal addressing, physical localization in the
Kuramoto dynamics, delayed retention, or nonlinear associative-memory capacity. The capacity theorem
is not used to claim a capacity result.

## 4. Frozen task grammar

### 4.1 Sites and disjoint coordinates

Each replicate has `N = 64` sites. Before any key or value label is selected, the replicate seed
determines a permutation of `Fin 64` by the frozen digest-sort generator in section 8. The ordered
site sets are:

- key sites `Q`: the first 16 sites;
- held-out value/scoring sites `V`: the next 16 sites;
- background sites `B`: the remaining 32 sites.

The runner must prove `Q`, `V`, and `B` are pairwise disjoint and cover all 64 sites. Every admissible
cue is exactly zero on `V ∪ B`. All primary scoring reads only the 16 coordinates in `V`. Thus the
cue contains **zero value coordinates**, not merely a noisy or compressed copy of them.
"Held-out" here means hidden from the read-time cue and scored separately; the supervised write
exposure necessarily activates the value endpoints, as stated in section 5.

### 4.2 Public orthonormal codebooks

Freeze the four-by-four Hadamard sign matrix

```text
H = [[+1,+1,+1,+1],
     [+1,-1,+1,-1],
     [+1,+1,-1,-1],
     [+1,-1,-1,+1]].
```

For ordered local index `t = 0..15`, define four key codes and four value codes:

```text
c_q(Q[t]) = H[q, t mod 4] / 4;   c_q(i) = 0 outside Q
v_r(V[t]) = H[r, t mod 4] / 4;   v_r(i) = 0 outside V
```

for `q,r ∈ {0,1,2,3}`. The runner must independently verify, before any write, that each family has
unit norm and pairwise dot products exactly `0`, and that every `c_q` is byte-identical across the
four values paired with key `q`.

The codebooks enumerate possible questions and possible answers. They never identify which value is
correct for the current cell.

### 4.3 Exhaustive balanced cells and chance

Every scoring replicate executes all 16 ordered cells `(q,r) ∈ {0,1,2,3}²` in lexicographic order,
each from a fresh copy of the same `K0`. Therefore each key occurs with all four values exactly once.
Any deterministic reader whose inputs are independent of `r` can be correct on exactly one of four
values per key. The frozen chance count is therefore exactly `4/16`, or `1/4`, per replicate. No
estimated chance floor, fitted threshold, confidence interval, or historical accuracy is used.

### 4.4 Initial carrier

`K0` is the all-zero, symmetric `64 × 64` binary64 matrix. This intentionally removes background
dynamics from the localization question. It is not presented as a realistic initialized organism.
The diagonal remains zero. Each cell receives a byte-identical fresh copy of `K0`.

## 5. Frozen bounded local write

The support mask is fixed after `Q` and `V` are derived but before `q` or `r` is selected:

```text
S = {{i,j} | i ∈ Q and j ∈ V}.
```

It contains exactly `16 × 16 = 256` unordered pairs out of `C(64,2) = 2016`, i.e. exactly
`8/63 ≈ 0.126984126984127` of the free off-diagonal unordered-pair degrees of freedom. The support
is identical for every one of the 16 cells in a replicate. There is no pruning, top-k selection,
thresholding, or target-conditioned sparsification.

During the write exposure, endpoint activities are `c_q(i)` on `Q` and `v_r(j)` on `V`. For each
unordered pair `{i,j} ∈ S`, exactly one local event applies

```text
ΔK[i,j] = ΔK[j,i] = γ c_q(i) v_r(j),    γ = 1/5.
```

No other entry changes. The event may read only the two endpoint activities, the pre-write edge
value, and the frozen scalar `γ`; it may not read `q`, `r`, a target ID, a pattern-bank row, a
score, or any global summary. The value activity is the supervised coactivity presented during the
write exposure; this protocol does not claim endogenous target generation.

The following bounds are acceptance conditions, all measured on `ΔK = K_written - K0`:

- touched unordered-pair support: exactly `256/2016` and never more;
- every allowed pair is touched and every disallowed pair is byte-unchanged;
- maximum absolute matrix entry: exactly `1/80 = 0.0125`, and never larger;
- full symmetric-matrix squared Frobenius norm, recomputed over the exact rational increments:
  exactly `2/25 = 0.08`; its reported binary64 norm is the correctly rounded value of
  `sqrt(2)/5 ≈ 0.282842712474619`, and never larger than that correctly rounded bound;
- zero diagonal and exact symmetry;
- the support mask's serialized bytes precede selection of `(q,r)` in the causal record.

The reference semantics are exact rationals followed by one IEEE-754 binary64
round-to-nearest-ties-to-even encoding. The candidate writer emits one event per unordered pair and
an independent replay recomputes each rational increment from the two recorded endpoint activities.
This prevents a numerically dense answer from hiding inside a nominally sparse mask.

There is no delay, settle loop, erosion, rehearsal, or maintenance step. Read follows immediately
after the sealed write.

## 6. Frozen reader and causal record

The admissible functional reader receives exactly:

1. the sealed post-write matrix `K`;
2. the key cue `c_q`;
3. the public key and value codebooks;
4. the public ordered sets `Q` and `V`.

Its request is a deny-by-default object with exactly those four logical fields and
`additionalProperties = false`; hashes or handles used to transport a field are part of that field,
not an extra context channel. Each cell launches a fresh reader process whose only scientific input
is the canonical request bytes. It receives no persistent process state, root seed, replicate or cell
ordinal, schedule, filename carrying a label, clock, network, inherited scientific environment, or
parent configuration. Lexicographic execution order is visible to the evaluator only.

It computes

```text
y = P_V (K c_q)
score_s = dot(v_s, y),  s = 0..3
prediction = smallest s attaining max_s score_s.
```

It receives no `r`, value pattern, target ID, mapping table, pristine answer state, post-write truth,
or scorer object. Under the frozen write, exact algebra gives `y = γ v_r`, hence a unique maximum at
`r`. The reader is fixed; there is no fitted decoder, learned readout, hyperparameter, or retry.

The future rig must retain raw `Q/V/B`, codebooks, `K0`, mask, every local update event, sealed K,
cue, reader scores, and prediction. Each write event must parent exactly the pre-write edge and its
two endpoint-activity records. The read must parent exactly sealed K and the cue. A separate replay
must reconstruct K and predictions from those parents; re-hashing without recomputation is not a
replay.

## 7. Frozen arms

All arms run over the same exhaustive 16 cells for each replicate. No arm may alter the task,
codebooks, tie rule, or score denominator.

### P — planted-carrier positive control

An independent oracle directly constructs the exact Q-to-V block
`K[V,Q] = γ v_r c_qᵀ` and its symmetric transpose from the rational specification, without calling
the candidate writer. The frozen reader must score exactly `16/16` in every replicate. This checks
the task and reader, not learning.

### C — candidate local writer

Construct K only through the 256 per-edge local events in section 5, seal it, then invoke the reader.
This is the sole primary arm. It must score exactly `16/16` in every scoring replicate to establish
the narrow localization claim.

### N0 — no write

Read byte-identical `K0`. Fixed smallest-index ties yield exactly `4/16`.

### N1 — cue only

Invoke the reader with the cue and public codebooks but no carrier; the harness substitutes the
specified all-zero K input and records that substitution. It must score exactly `4/16`. This is the
load-bearing check that the key cue does not encode the value.

### N2 — theta only

A separate negative reader receives no K. Its theta snapshot is frozen to `theta_q = c_q`: it is
supported only on Q, exactly zero on V and B, and held byte-identical across all four values for that
key. It computes `dot(v_s, P_V theta_q)` and uses the same smallest-index tie rule. All four scores
are exactly zero, so it must score exactly `4/16`. Mutating theta must not alter the primary reader's
prediction because theta is absent from the primary reader request.

### N3 — shuffled pairing

For cell `(q,r)`, expose the local writer to `v_((r+1) mod 4)` but score against `r`. The reader must
return the written, wrong value and therefore score exactly `0/16` in every replicate.

### N4 — whole-carrier corruption

Replace every Q-to-V entry written by C with a full-support target-blind Rademacher sign matrix of
the same entry magnitude, support, maximum amplitude, Frobenius norm, symmetry, and zero diagonal.
For a fixed `(replicate,key)`, this corrupted matrix is generated without `r` and reused byte-for-byte
for all four values. Its prediction is consequently fixed across those four values and it must score
exactly `4/16`. This is the primary severance test: destroying the association in K must destroy the
read while leaving the interface and write budget matched.

### N5 — supplied-answer controls

All of the following must pass:

- the reader request schema is the exact four-field allowlist in section 6, rejects every additional
  field recursively, and the fresh reader process receives no side-channel context; explicit
  target, truth, value-label, value-pattern, mapping, answer, pristine-state, scorer, and unseen-
  result mutation fixtures must all be rejected;
- after predictions are sealed, the scorer applies a non-identity permutation to truth labels;
  prediction bytes must remain unchanged while the recomputed score changes as dictated by that
  permutation;
- an explicitly inadmissible answer-sentinel reader that receives `r` scores `16/16`, is tagged
  `SUPPLIED_ANSWER_SENTINEL`, and is mechanically excluded from every verdict input;
- deleting K or replacing it with N4 changes the 16-cell primary prediction vector on exactly
  `12/16` cells; a reader that remains perfect or whose full prediction vector is unchanged is
  rejected as supplied-answer or ambient-truth leakage.

## 8. Fresh deterministic cohorts without pre-running seeds

No numeric seed is written or materialized in this preregistration. Seed descriptors are frozen as
follows, using the first eight SHA-256 digest bytes interpreted as an unsigned big-endian integer:

```text
qualification[j] = u64be(SHA256(UTF8("LMWORK-0012|K_WRITE_READ_LOCALIZATION_V1|qualification|" + decimal(j)))[0:8]), j=0,1
scoring[j]       = u64be(SHA256(UTF8("LMWORK-0012|K_WRITE_READ_LOCALIZATION_V1|scoring|"       + decimal(j)))[0:8]), j=0..7
```

`decimal(j)` has no leading zeros. These strings and the derivation may not be salted or changed.
Only after the preregistration has been durably introduced and independently reviewed may a builder
materialize them into a seed manifest. Before any runner is executed, that manifest must prove:

- all ten seeds are distinct;
- no scoring seed equals any seed already named in the Living Mind evidence registry or the burned
  BODY and RETENTION cohorts;
- qualification and scoring cohorts are disjoint;
- the seed is used only for the site permutation and target-blind corruption; never for labels,
  masks, thresholds, execution order, or retries.

The seed-to-permutation and corruption algorithms are also frozen without an RNG library:

```text
seed_hex = sixteen lowercase hexadecimal digits of the derived u64, including leading zeros
site_digest(i) = SHA256(UTF8("LMWORK-0012|KWRL-V1|site|" + seed_hex + "|" + decimal(i)))
permutation = site indices 0..63 sorted lexicographically by (32 raw digest bytes, integer i)

corrupt_digest(q,i,j) =
  SHA256(UTF8("LMWORK-0012|KWRL-V1|corrupt|" + seed_hex + "|" +
              decimal(q) + "|" + decimal(min(i,j)) + "|" + decimal(max(i,j))))
corrupt_sign(q,i,j) = +1 when corrupt_digest(q,i,j)[0] is even, otherwise -1
```

The corrupted magnitude is exactly `1/80`; the same `(seed,q)` corruption block is reused for every
value `r`. Digest collisions in the site sort are resolved only by the stated integer tie-breaker.
No implementation may substitute `random`, NumPy, a platform shuffle, or a different text encoding.

Any collision is a hard stop requiring a versioned preregistration amendment. It may not be repaired
by resalting, dropping, replacing, or incrementing a seed. Qualification output may debug the
instrument but may not change any frozen scientific choice or enter the scoring result.

## 9. Absolute verdict precedence

Evaluate the following tokens in order and emit the **first** one whose condition holds. A later
success can never override an earlier failure.

1. `KWRL-V1-CUSTODY-INVALID` — the scientific preregistration does not strictly precede every
   runner, numeric seed manifest, pilot, result, or scientific choice; source or parameter bytes
   drift; a seed collision exists; a scoring seed is replaced; or the scoring run is repeated.
2. `KWRL-V1-TASK-INVALID` — `Q/V/B` fail the partition proof; a cue has a nonzero value/background
   coordinate; codebooks are not exactly orthonormal; a cue differs across values for one key;
   cells are not the complete balanced 4×4 factorial; K0 or chance is not exactly as frozen.
3. `KWRL-V1-INSTRUMENT-INVALID` — planted P is not exactly `16/16` in every qualification and
   scoring replicate, replay does not reconstruct it, or the reader/tie rule differs between arms.
4. `KWRL-V1-WRITE-CONTRACT-INVALID` — C chooses support after a label, touches anything outside
   the 256 pairs, omits an allowed pair, exceeds any entry/support/Frobenius bound, violates
   symmetry/diagonal rules, reads a nonlocal or forbidden field, or independent event replay does
   not reproduce its sealed K.
5. `KWRL-V1-SEVERANCE-INVALID` — N0, N1, or N2 is not exactly `4/16`; N3 is not exactly `0/16`;
   N4 is not exactly `4/16`; any supplied-answer check fails; or the answer sentinel enters a
   scientific verdict input.
6. `KWRL-V1-LOCAL-K-WRITE-READ` — C is exactly `16/16` in every one of the eight scoring
   replicates (`128/128` total) after all earlier gates pass.
7. `KWRL-V1-LOCAL-K-WRITE-READ-NOT-ESTABLISHED` — all integrity and control gates pass, but C is
   anything other than exact on at least one scoring cell.

There is no post-hoc partial-pass token, threshold relaxation, arm deletion, alternate reader, or
parameter rescue. Unexpected behavior is preserved under the applicable first token and investigated
only by a later versioned protocol.

## 10. Execution and custody order

1. Introduce this preregistration as the only scientific design artifact in its authority
   transaction; governance lifecycle records may accompany it, but no runner, numeric seed, pilot,
   or result may.
2. Obtain an independent design review against the evidence bounds, answer-leak surfaces, exact
   arithmetic, and verdict precedence.
3. Only after a pass, materialize the seed manifest and implement the task, candidate writer,
   independent planted oracle, replay, controls, and raw-record schema.
4. Run qualification only. Qualification may reject the instrument but cannot tune it.
5. Freeze and review the executable cohort before scoring.
6. Execute the eight scoring replicates exactly once, retain all raw records, and commission a
   results review independent of author and executor.

No runner, seed manifest, pilot, result, evidence transition, integration, or rung claim exists in
this work item.

## 11. Residuals carried forward

- The task is supervised coactivity: the value pattern is present at write time. It tests a lawful
  local association write, not self-generated knowledge or endogenous destination formation.
- The initial carrier is zero, each carrier contains only one written association, and the read is
  immediate. Concurrent multi-key banking, interference, capacity, dynamics, retention,
  maintenance, continual learning, overwriting, noise, and partial cues remain open.
- The eight scoring members are coordinate-permutation and corruption replicates of one exact
  algebraic construction, not eight independent physical substrate families.
- This protocol permits signed reciprocal K entries. It does not establish that the current `BODY`
  adapter accepts them, prove their compatibility with a deployed coupling contract, or integrate
  the writer with `BODY`.
- The reader is a fixed algebraic decoder with a public value codebook. It does not establish a
  learned or native dynamical readout.
- The planted result is predicted by exact algebra; this is intentionally a unit-level localization
  gate. A pass says the mechanism exists under the stated construction, not that it emerges in an
  unconstrained organism.
- SU(2), holonomy, ordered sequence storage, WIRE routing, language, action, and the full Living Mind
  remain outside scope.
