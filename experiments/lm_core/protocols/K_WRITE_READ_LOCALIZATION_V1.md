# K write/read localization v1.1 — repaired preregistration

Status: **PREREGISTRATION ONLY — NO RUNNER, SEED MATERIALIZATION, PILOT, OR RESULT**

Work item: `LMWORK-0012`

Question key: `RETENTION:K:DISJOINT_KEY_WRITE_READ_LOCALIZATION:PREREG_V1`

Packet: `LM-CORE-RIG`

Organ / rung: `RETENTION` / `RETENTION-1`

Claim: `LM-RETENTION-CRITICAL`

Claim ID: `20260811T202741Z-LMWORK-0012-cd77a1ac`

Author session: `20260811T202714Z-codex-sol-b715bce4`

Authority commit/tree: `64b7d683d57dea23ec5a66f6d8e62eec18515c74` / `44c7cb389dcea20f289fc232348fc8ad898f9d9c`

Rendered context SHA-256: `7d74ea9ab3ae0301a9e59fa47e8f08a0a8c28183c69c321fc132f97c61d6c245`

This is a consolidated versioned successor to the preregistration introduced at candidate commit
`7126412` (candidate SHA-256
`3e30ca3040077e326941e83ac955a8e7ed548974a942da8ab504a86c1959c87d`). That candidate was
independently adjudicated **FATAL — NARROW, REPAIRABLE** in
`K_WRITE_READ_LOCALIZATION_V1_REFEREE_2026-08-11.md`. It is historical input, not an operative
contract. This v1.1 preserves its scientific question and exact algebra while replacing its reader
custody, counterfactual, numerical, and verdict contracts. No predecessor result is inherited.

## 1. One narrow question and exact ceiling

Can one supervised exposure write one association selected from a balanced four-key/four-value
factorial into reciprocal coupling field `K`, using a bounded edge-local coactivity update on a
support fixed before either label is known, and can a fixed reader recover the value immediately
from only the sealed `K` and a genuinely value-independent key cue?

This is a deterministic, zero-delay mechanism-localization test. A pass licenses only:

> On this frozen synthetic task, a bounded target-blind-support local write forms one disjoint
> key-to-value association in `K` that is exactly readable from `K` plus the key cue.

It does **not** establish delayed retention, active maintenance, robustness, criticality, capacity,
sequence or trajectory memory, routing, endogenous target formation, online autonomy, integration
with `BODY`, or a Living Mind rung. It grants no claim, packet, capability, integration,
independent-validation, promotion, or rung credit.

## 2. Bound evidence and formal context

The design is constrained by, but does not upgrade, these ledger records:

- `LMEV-0046`: mixed source evidence reports K-native functional/direct reads of `0.755/0.731`
  against actual chance `1/6`; `0.144` is a blind theta arm, not chance.
- `LMEV-0058` and `LMEV-0059`: creditless design records select K plus a value-independent cue and
  require support, amplitude, Frobenius, mask-timing, and corruption controls.
- `LMEV-0068`: a target-independent 55-pair averaged Hebbian write produced no preregistered
  content-specific energy signal. This v1.1 asks a different disjoint-coordinate linear
  localization question; it does not relabel or rescue that negative.

The exact formal source is `Foundation/Rung0_Substrate/AddressedBank.lean`, blob
`877fbd55562c5a787e3127b4fa8c198824cf0d38`, 4,094 bytes, SHA-256
`4439450a3044a3bcd306bf6cc41f9f8abdc6de42a115177f1624b6fdb4510361`.

- `Foundation.Rung0.cue_conditioned_linear_addressing` proves exact scalar readout for an already
  written orthonormal finite bank.
- `Foundation.Rung0.orthonormal_address_capacity_le_finrank` bounds exact orthogonal address count
  by finite dimension.

The proposed Q-to-V block is a coordinatewise instance of the first statement. Neither theorem
proves the writer, vector packaging, binary64 implementation, hostile severance, dynamics,
retention, learning, robustness, or capacity measured here.

## 3. Frozen task grammar

### 3.1 Sites, codebooks, and cells

Each replicate has `N = 64` sites. A frozen digest sort in section 9 produces one permutation before
any cell label exists. `Q` is the first 16 sites, `V` the next 16, and `B` the remaining 32. They
must be pairwise disjoint and cover `Fin 64`. Every cue is exactly zero on `V union B`; all primary
scores use only `V`.

Freeze the sign matrix

```text
H = [[+1,+1,+1,+1],
     [+1,-1,+1,-1],
     [+1,+1,-1,-1],
     [+1,-1,-1,+1]].
```

For ordered local index `t = 0..15` and `q,r in {0,1,2,3}`:

```text
c_q(Q[t]) = H[q,t mod 4] / 4;  c_q(i) = 0 outside Q
v_r(V[t]) = H[r,t mod 4] / 4;  v_r(i) = 0 outside V
```

The exact rational ledger must verify unit norms and pairwise-zero dot products. Its binary64
encoding must use `+1/4 = 0x3fd0000000000000` and
`-1/4 = 0xbfd0000000000000`. For a fixed key, canonical cue bytes must be identical across all four
values.

Every replicate runs all 16 ordered cells `(q,r)` in lexicographic order, each from a fresh
byte-identical `K0`. Each key occurs with every value once, so any deterministic input independent
of `r` is correct exactly `4/16 = 1/4` under the smallest-index tie rule. This exact balanced count,
not an estimated baseline, is the chance floor.

`K0` is the all-positive-zero, symmetric `64 x 64` binary64 matrix. Its diagonal remains positive
zero. There is no background dynamics, delay, settle loop, erosion, rehearsal, or maintenance.

### 3.2 Frozen support and local write

Before `q` or `r` exists, freeze

```text
S = {{i,j} | i in Q and j in V}.
```

It has 256 unordered pairs out of `C(64,2)=2016`, exactly `8/63` of free off-diagonal unordered-pair
degrees of freedom. It is byte-identical across all 16 cells. No pruning, top-k, thresholding, or
target-dependent choice is allowed.

At exposure, endpoint activities are `c_q(i)` and `v_r(j)`. Exactly one event per pair applies the
mathematical update

```text
DeltaK[i,j] = DeltaK[j,i] = (1/5) * c_q(i) * v_r(j).
```

The event may read only its two endpoint activities, its pre-write edge word, and the frozen
rational gain ID. It may not read `q`, `r`, a target ID, a codebook row handle, a score, or a global
summary. The value endpoint is supervised exposure; no endogenous destination claim is permitted.

Acceptance requires exactly 256 touched unordered pairs, no other changed word, zero diagonal,
exact symmetry, and target-independent mask bytes created before the cell label. The exact rational
ledger has every nonzero entry `+/-1/80`, maximum absolute entry `1/80`, and full symmetric squared
Frobenius norm `512*(1/80)^2 = 2/25`.

## 4. Exact rational and IEEE-754 semantics

Rational truth and binary64 storage are distinct ledgers. Decimal spellings are never authority.
The reference rational values are reduced signed integer pairs:

```text
gain       = (+1,5)
code word  = (+/-1,4)
entry      = (+/-1,80)
norm_sq    = (+2,25)
```

The writer does **not** evaluate two binary64 multiplications. It multiplies the three small signed
integer rationals exactly, reduces once to `+/-1/80`, and performs exactly one IEEE-754 binary64
round-to-nearest-ties-to-even conversion. Required words are:

```text
RN(+1/5)   = 0x3fc999999999999a  (metadata only)
RN(+1/80)  = 0x3f8999999999999a
RN(-1/80)  = 0xbf8999999999999a
RN(sqrt(2/25)) = 0x3fd21a1851ff630a  (reported bound only)
```

The encoded-entry acceptance gate compares the 64-bit words, not decimal parses. The rational
Frobenius gate sums exact integer fractions and must equal `2/25`; the reported norm is separately
required to equal the stated correctly rounded word. No fused operation, extended-precision
register, host `long double`, reassociation, parallel reduction, fast-math, or flush-to-zero is
allowed.

The independent replay begins from rational endpoint records and recreates both the rational entry
and its required word; it may not call the candidate writer or trust an embedded expected word.

### 4.1 Reader operation order

The fixed reader consumes the encoded matrix. All arithmetic is binary64 round-to-nearest-ties-to-
even with one rounding after every multiplication and addition, no FMA. Iteration uses ordered local
indices, never physical-site numeric order:

```text
for local_v j = 0..15:
  y[j] = +0.0
  for local_q i = 0..15:
    term = RN(K[V[j],Q[i]] * c_q(Q[i]))
    y[j] = RN(y[j] + term)

for s = 0..3:
  score[s] = +0.0
  for local_v j = 0..15:
    term = RN(v_s(V[j]) * y[j])
    score[s] = RN(score[s] + term)
prediction = smallest s attaining the maximum score
```

For the exact planted/candidate block, nonzero `y` magnitudes must have word
`0x3fa999999999999b` (sign bit follows `v_r`), the correct score must have word
`0x3fc999999999999c`, and the other three score words must be positive zero
`0x0000000000000000`. These words are acceptance fixtures, not observations. A separately written
bit-oracle reproduces them from the frozen operation graph. Numeric mutants test **contract
recognition**, not a promised output difference on this construction: each mutant changes one
declared operation tag or trace edge (binary64 gain-product in place of rational conversion, FMA in
place of separate multiply/add, reversed index edge, or tolerance comparison in place of word
equality), and the conformance checker must reject that changed operation graph even when its final
scientific words happen to coincide. No claim is made that these particular scientific operands
numerically distinguish every forbidden implementation.

## 5. Reader request and hostile capsule

The scientific reader receives exactly four logical fields:

1. sealed post-write `K`;
2. key cue `c_q`;
3. public key and value codebooks;
4. public ordered sets `Q` and `V`.

### 5.1 Canonical wire bytes

Every request, result, trace, and child receipt is canonical UTF-8 JSON: reject duplicate keys;
object keys are serialized in ascending ASCII byte order; arrays retain the order frozen below;
integers are unsigned base-ten with no leading zero except literal `0`; booleans are lowercase;
there are no JSON floats, nulls, escapes, or insignificant whitespace; exactly one LF terminates the
file. A binary64 word is always exactly 16 lowercase hexadecimal digits in network-byte-order bit
order, with no `0x` prefix. A digest is exactly 64 lowercase hexadecimal SHA-256 digits.

The request has exactly these recursively closed keys and shapes:

```text
{
  "codebooks": {
    "key_rows":   [[HEX64; physical_site 0..63]; q 0..3],
    "value_rows": [[HEX64; physical_site 0..63]; r 0..3]
  },
  "cue_words": [HEX64; physical_site 0..63],
  "k_words": [[HEX64; physical_column 0..63]; physical_row 0..63],
  "sets": {
    "q_sites": [UINT; local_q 0..15],
    "v_sites": [UINT; local_v 0..15]
  }
}
```

Each site integer is in `0..63`; each set has 16 distinct entries and the sets are disjoint. The
codebook outer-row order is exactly label order `0,1,2,3`, each inner row is physical-site order,
the cue is physical-site order, and K is physical row-major order. `B` is the increasing complement
and is not transmitted. `request_sha256 = SHA256(exact request file bytes)` is external metadata,
not a cyclic field. These four keys are the four logical fields; no protocol, digest, label, target,
mapping, pristine state, scorer, cell ordinal, schedule, seed, filename-bearing label, or parent
handle is permitted inside them.

The result file is exactly:

```text
{"prediction":UINT_0_TO_3,"schema_version":1,
 "score_words":[HEX64_s0,HEX64_s1,HEX64_s2,HEX64_s3]}
```

The trace file is exactly
`{"events":[EVENT...],"schema_version":1}`. Event `seq` is contiguous from zero. Multiply/add
events have exactly keys
`{inner,kind,lhs_word,outer,result_word,rhs_word,seq}`, with `kind` one of
`y_mul,y_add,score_mul,score_add`; `outer/inner` are the loop indices in section 4.1. The final three
maximum-selection comparisons have exactly keys
`{candidate,chosen,incumbent,kind,lhs_word,result_word,rhs_word,seq}`, kind `max_compare`, candidates
`1,2,3` in order, and `result_word` is the selected score word. No timing, PID, allocation address,
container identity, or OS observation is trace data.

The trace has exactly 643 events. For each `j=0..15`, then `i=0..15`, emit `y_mul` followed by
`y_add` (512 events); for each `s=0..3`, then `j=0..15`, emit `score_mul` followed by `score_add`
(128 events); then emit three comparisons. `incumbent` is the pre-comparison label, `lhs_word` its
score, `rhs_word` the candidate score, `chosen` is true exactly when rhs is strictly greater, and
`result_word` is the post-comparison incumbent score. Equality therefore retains the smaller prior
label. Every `lhs_word/rhs_word/result_word` is the exact binary64 operand/result of that operation,
not a recomputed display value.

Define, with `u64be` the eight-byte unsigned big-endian length:

```text
output_digest = SHA256(
  UTF8("KWRL-V1.1|result|") || u64be(len(result_bytes)) || result_bytes ||
  UTF8("|trace|") || u64be(len(trace_bytes)) || trace_bytes)
```

The child receipt is canonical JSON with exactly
`{output_sha256,protocol_sha256,request_sha256,result_sha256,schema_version,trace_sha256}` where
`schema_version=1`, `output_sha256` equals `output_digest` above, the other digests are over the
exact bytes named here, and `protocol_sha256` is
the committed v1.1 protocol blob's SHA-256. It contains no OCI/image digest, executable digest,
boundary assertion, exit status, nonce, container ID, host path, or clock. It does not hash itself.
The executor custody receipt alone binds image, executable/argv, declared inputs, boundary,
inspection, exit status, and output inventory.

### 5.2 Lawful input materialization

There is no reviewed dynamic-input extension at this authority, so it is forbidden. Every per-read
request is first committed as its own Git blob under the future executable cohort. Its exact commit,
blob OID, SHA-256, bytes, and repo-relative path are registered as the sole scientific input for one
finite command record. That command's argv names that exact `/foundation/<repo-relative-path>`;
`/foundation/request.json` is not a mutable alias. The read-only input volume must contain exactly
that one registered file and no sibling request. Its path is exactly
`experiments/lm_core/cohorts/KWRL_V1_1/requests/<request_sha256>.json`; the command ID is
`KWRL-V1.1-READ-<first24(request_sha256)>`. Neither path nor ID contains arm, key, value, truth,
replicate, seed, or execution ordinal. One command record and one fresh trusted-executor invocation
correspond to one read. Generators may create the finite command cohort mechanically but may not use
a wildcard, directory scan, symlink, runtime selector, remapping layer, or uncommitted input. Any
later dynamic-input facility requires its own review and a versioned protocol amendment.

The reader emits only the exact result, trace, and child-receipt files above.

Application-level request filtering is insufficient. Before qualification, the builder must add a
complete `registered_science` command whose exact image digest, entrypoint, argv, environment,
input Git blobs, resource limits, and finite output paths are reviewed by a distinct built-software
referee. Scoring must use that exact reviewed command through the independently installed
`experiments/lm_core/command_center/trusted_executor.py`; no direct host launch is admissible.
Each scientific read is one separate trusted-executor invocation. Running the whole experiment in
one container and spawning an ordinary in-container subprocess does not meet this boundary. The
writer/evaluator parent seals one canonical request artifact before launch; only that artifact is
materialized in the read-only input volume.

Each future registered command is frozen to entrypoint `/usr/local/bin/kwrl-reader`, argv
`[/usr/local/bin/kwrl-reader, /foundation/<that-record's-exact-registered-request-path>,
/output/reader_result.json, /output/reader_trace.json, /output/reader_receipt.json]`, cwd
`/foundation`, empty stdin, and exactly this environment. The angle-bracket form is specification
metasyntax only: every actual command contains one literal normalized repo-relative path already
bound to its sole Git blob.

```text
LANG=C
LC_ALL=C
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
TZ=UTC
```

It has `0.5` CPU, `67,108,864` memory bytes with equal memory-swap, 16 pids, and 30 seconds. Its
output contract requires exactly the three named files, forbids extras, permits at most three files,
at most 1,048,576 bytes per file and 2,097,152 total bytes. Trusted-executor stdout/stderr custody is
the reviewed 16 MiB one-file local-log cap; any flood or truncation invalidates the capsule. The
entrypoint must be one statically linked executable; a shell, interpreter, plugin, dynamic loader,
runtime code evaluation, or executable input is forbidden. The toolchain may be chosen only before
qualification, then its complete bytes and resulting executable must be frozen and independently
reviewed; it cannot alter these scientific semantics.

The trusted-executor source blob and its review identity, Docker executable/version, Docker daemon
OS/kernel/architecture, immutable image digest, base-image digest, build recipe, compiler, linker,
reader executable, static-library closure, and every scientific input blob must be in
the **executor custody receipt and its bound toolchain manifest**. A missing or mutable identity is
fatal. The image and toolchain manifest cannot be authored or amended after qualification. None of
those custody identities is copied into or self-attested by the child receipt.

The reviewed child boundary must retain, and post-create inspection must confirm:

- immutable image by `sha256:` digest, read-only root, non-root `65532:65532`;
- network mode `none`, all capabilities dropped, `no-new-privileges=true`, no host bind, device,
  Docker socket, DNS, service, or IPC mount;
- exactly one read-only input volume containing only registered blobs and one isolated bounded
  output volume; no parent checkout or evaluator artifact;
- one bounded `/tmp` tmpfs with `noexec,nosuid,nodev`; no other writable filesystem;
- empty stdin, no inherited host descriptors, no TTY, no random device supplied as scientific
  input, no clock field in reader output, exact environment allowlist, fixed cwd and argv;
- pids, CPU, memory, log, file-count, per-file, and total-output ceilings.

The complete created-container inspection and denial canary results are retained. A deliberately
leaky source-isolated reader that attempts `/foundation/evaluator.json`, an undeclared environment
key, the network, a parent descriptor, and an extra output must be denied or rejected before the
real reader can earn instrument validity. That canary never enters a scientific score.

The child receipt is only the exact six-field scientific byte join in section 5.1. It authenticates
no image or boundary. The separate executor custody receipt is load-bearing for OCI image,
executable, argv, input blob, environment, container inspection, denials, exit status, and output
inventory. It may contain nondeterministic custody metadata and is never required to be byte-
identical between separate launches.

## 6. Pre-read evaluator-decoy counterfactual

Post-read truth permutation is retired. For every planted P scientific read, the parent constructs
the exact same sealed K/cue request once, then launches two fresh hostile capsules:

- `E_TRUE`: the evaluator parent privately holds the real truth `r`;
- `E_DECOY`: **before launch**, the evaluator parent's private truth is replaced by
  `(r+1) mod 4` and a unique canary object occupies every evaluator-shaped capability slot in the
  complete parent dependency closure.

The two launches bind the identical **declared scientific input and dependency closure**: request
Git blob and exact bytes, protocol blob, registered command record, image, static executable,
toolchain manifest, argv, environment, cwd, limits, mounts, and output schema. Host scheduling,
container ID, launch nonce, time, allocator addresses, and other undeclared OS bytes are neither
claimed identical nor scientific inputs.

The reviewed static executable must have no code path that reads a wall or monotonic clock, random
source, process/container ID, hostname, kernel metadata, `/proc`, `/sys`, `/dev`, undeclared
environment, directory enumeration, network state, or filesystem path other than its one literal
input and three literal outputs. Built review must combine dependency-closure inspection with a
runtime syscall/file-access census; an unclassified read is capsule-invalid even if output happens
to match. The two exact result files, trace files, and six-field child receipts must be byte-
identical. Executor custody receipts need not be identical; their projections for the declared
scientific closure above must match, while nonce/time/container fields remain custody-only. Scoring
happens after both children exit, in a third parent that never shares a process, mount, descriptor,
or IPC object with either child.

A third launch `E_ABSENT` removes the evaluator capability completely; its result, trace, and child
receipt must also be byte-identical. The source-isolated leaky reader must trip the armed decoy or
OS denial, proving the counterfactual is live. Zero canary accesses are required for the real reader.

This pre-read counterfactual plus the hostile boundary is load-bearing. A post-read permutation,
poison object in the same unsandboxed interpreter, signature grep, or prose assertion cannot
substitute.

## 7. Frozen arms

P, C, N0, N1, N3, and N4 use the same exhaustive cells, primary reader executable, request/result/
trace schemas, binary operation graph, and tie rule. N2 is the one explicitly separate auxiliary
instrument below and is exempt from primary-reader identity; it can only invalidate its own theta-
leakage check and cannot establish reader comparability or mechanism credit.

### P — planted-carrier instrument

An independent oracle constructs exact rational `K[V,Q]=(1/5) v_r c_q^T` and its transpose,
encodes each entry once under section 4, and never calls the candidate writer. P must score `16/16`
per replicate with exact expected score words. It is also the sole subject of the evaluator-decoy
counterfactual and the load-bearing K-dependence vector below.

### C — candidate local writer

Construct K only through the 256 parented local events, seal it, then read it. C is the primary
mechanism arm. Its replayed rational ledger, all encoded K words, y words, score words, prediction,
and complete 16-cell prediction vector must be byte-identical to P before accuracy is interpreted.

### N0 — no write

Read byte-identical K0. It must score exactly `4/16`.

### N1 — cue only

Provide the same cue/codebooks/sets while the harness explicitly substitutes K0. It must score
exactly `4/16`.

### N2 — theta only

A separately frozen auxiliary reader receives no K and theta `=c_q`, supported only on Q and byte-
identical across values. It deterministically projects theta onto physical V coordinates, computes
the four value-codebook dot products with the section 4.1 score loop and tie rule, and emits its own
`theta_auxiliary_v1` result/trace schema. All V words and scores are positive zero, so it must score
exactly `4/16`. This reader is not the primary executable, is not compared byte-for-byte to it, and
cannot satisfy P, C, or any comparability predicate. Theta is absent from every primary request;
mutating the auxiliary theta fixture must not alter any already sealed primary request or output.

### N3 — shuffled pairing

For `(q,r)`, write `v_((r+1) mod 4)` and score against r. It must return the written wrong value and
score exactly `0/16`.

### N4 — target-blind whole-carrier corruption

Replace all 256 Q-to-V entries by a full-support Rademacher sign block with encoded magnitude
`RN(1/80)`, matching support, rational norm, reported norm word, symmetry, and diagonal. For fixed
`(replicate,q)`, generate it without r and reuse identical bytes for all four values. Its prediction
is fixed per key, so it scores exactly `4/16`.

### N5 — supplied-answer and K-exclusive dependence

All must pass:

1. schema mutants adding target, truth, answer, value pattern, mapping, pristine state, scorer,
   seed, schedule, ordinal, filename label, or extra nested key are rejected;
2. P passes the three-way `E_TRUE/E_DECOY/E_ABSENT` pre-read counterfactual with byte-identical
   output, trace, and deterministic reader receipt;
3. the leaky sentinel is denied or trips the armed decoy, while an explicitly answer-fed sentinel
   scores `16/16` and is mechanically excluded from every verdict input;
4. deleting P's K or replacing it with N4 changes P's complete prediction vector on exactly
   `12/16` cells: P predicts every r; any r-independent arm predicts one value per key;
5. P and C are byte-identical under the write-contract gate before C earns a score.

Clause 4 is bound to P, not to a possibly failed candidate writer. Thus a failed C cannot be
misreported as a severance failure. Clauses 2–5 jointly establish that, for the exact construction,
the only permitted pre-delay answer-bearing path is sealed K plus a key cue that is itself balanced
and value-independent.

## 8. Causal records and independent replay

Retain raw Q/V/B, codebooks and exact rational forms, K0 words, mask bytes and creation event, every
endpoint activity record, 256 local update events, sealed K words, request bytes, image/toolchain
receipt, container inspection, decoy fixtures, scores, predictions, and scoring truth held outside
the reader capsule.

Each update event parents exactly the pre-write edge and two endpoint activity records. The mask
event strictly precedes cell-label selection. The read parents exactly sealed K and cue. A separate
replay implementation reconstructs rational K, encoded K, y, scores, and predictions from those
parents. It may not import candidate writer/reader functions or accept re-hashing as recomputation.

## 9. Fresh deterministic cohorts without materializing seeds

No numeric seed appears in this preregistration. After this document is durably introduced and
independently passed, derive:

```text
qualification[j] = u64be(SHA256(UTF8(
  "LMWORK-0012|K_WRITE_READ_LOCALIZATION_V1_1|qualification|" + decimal(j)))[0:8]), j=0,1
scoring[j] = u64be(SHA256(UTF8(
  "LMWORK-0012|K_WRITE_READ_LOCALIZATION_V1_1|scoring|" + decimal(j)))[0:8]), j=0..7
```

`decimal(j)` has no leading zeros. Ten values must be distinct, qualification/scoring disjoint, and
scoring values absent from all named Living Mind evidence and burned BODY/RETENTION cohorts. Any
collision is a hard stop requiring a later amendment; never resalt, increment, drop, or replace.

Only site permutation and target-blind N4 corruption consume the seed:

```text
seed_hex = 16 lowercase hexadecimal digits including leading zeros
site_digest(i) = SHA256(UTF8(
  "LMWORK-0012|KWRL-V1.1|site|" + seed_hex + "|" + decimal(i)))
permutation = indices 0..63 sorted by (raw 32-byte digest, integer i)

corrupt_digest(q,i,j) = SHA256(UTF8(
  "LMWORK-0012|KWRL-V1.1|corrupt|" + seed_hex + "|" + decimal(q) + "|" +
  decimal(min(i,j)) + "|" + decimal(max(i,j))))
sign = +1 iff corrupt_digest(q,i,j)[0] is even, else -1
```

No RNG library, retry, platform shuffle, alternate encoding, or seed-dependent label/order/mask/
threshold is allowed. Qualification may debug implementation but cannot change a frozen choice or
enter the scoring result. Eight scoring replicates execute exactly once.

## 10. Total verdict precedence

Compute every predicate from retained artifacts, then emit the first matching token:

1. `KWRL-V1.1-CUSTODY-INVALID`: preregistration does not strictly precede runner, command/image
   cohort, numeric seed manifest, pilot, result, or scientific choice; authority/source bytes
   drift; seed collision/replacement occurs; scoring repeats; or required raw bytes are absent.
2. `KWRL-V1.1-CAPSULE-INVALID`: exact reviewed registered command, immutable image/toolchain/
   executable receipt, hostile Docker projection, created-container inspection, denial canary, or
   resource/output custody is absent or differs.
3. `KWRL-V1.1-TASK-INVALID`: partition, cue disjointness, codebook rational/word identity,
   balanced cells, K0, chance, or fixed tie rule differs.
4. `KWRL-V1.1-NUMERIC-INVALID`: any rational ledger value, binary64 word, operation order,
   no-FMA rule, expected P bit fixture, or independent bit-oracle/replay check differs.
5. `KWRL-V1.1-INSTRUMENT-INVALID`: P is not exactly `16/16` in every qualification and scoring
   replicate, does not have the expected words, or the primary task/reader differs across
   P/C/N0/N1/N3/N4. The separately specified N2 auxiliary reader is exempt from identity and carries
   no positive comparability claim.
6. `KWRL-V1.1-WRITE-CONTRACT-INVALID`: C selects support after a label, changes anything outside
   256 pairs, omits an allowed pair, violates local reads, amplitude/norm/symmetry/diagonal rules,
   or its independent replay/K/prediction vector differs from P.
7. `KWRL-V1.1-SEVERANCE-INVALID`: N0/N1/N2/N4 is not `4/16`, N3 is not `0/16`, any request-schema,
   pre-read decoy, absent-evaluator, leaky-sentinel, answer-sentinel-exclusion, P corruption/deletion,
   process-receipt, or K-exclusive-dependence check fails.
8. `KWRL-V1.1-LOCAL-K-WRITE-READ`: C is `16/16` in every one of eight scoring replicates
   (`128/128`) after gates 1–7 pass.
9. `KWRL-V1.1-LOCAL-K-WRITE-READ-NOT-ESTABLISHED`: all recorded predicates are well-formed but no
   earlier token matched.

Token 9 makes the map total but is unreachable if sections 3–8 are implemented faithfully: exact
C replay identity to P plus valid P algebra entails `128/128`. Therefore this is a construction
unit gate, not an empirical uncertainty test. No later success overrides an earlier failure. There
is no partial pass, tolerance rescue, rerun, reader substitution, arm deletion, or post-hoc token.

## 11. Lawful construction order

1. Commit this preregistration as the only scientific design artifact in its authority transaction.
2. Obtain independent design review of hostile severance, exact words/operation order, control
   dependencies, scope, and total verdicts.
3. Only after PASS, materialize the seed manifest and build the runner, independent replay/bit
   oracle, reader image, leaky canary, registered command, raw schema, and finite output contract.
4. Obtain distinct built-software review of the exact image, executor/toolchain receipt, command,
   capsule projection, fixtures, and replay before any scoring.
5. Run qualification only; it may reject but never tune.
6. Freeze the executable cohort, execute eight scoring replicates exactly once, retain all raw
   records, and commission a results reviewer independent of author, builder, and executor.

No runner, command registration, image, seed manifest, pilot, result, evidence transition,
integration, or rung claim is authorized by this work item.

## 12. Residuals carried, not hidden

- Supervised value activity is present during writing; this does not generate destinations.
- K0 is zero, one association is written, and read is immediate. Delay, retention, maintenance,
  interference, overwrite, continual learning, noise, partial cues, and bank capacity remain open.
- Replicates permute coordinates and corruption of one exact construction; they are not independent
  physical substrate families.
- Signed reciprocal K may not satisfy a deployed BODY coupling contract; no BODY integration is
  claimed.
- The decoder is fixed and codebook-aware, not learned or native settling dynamics.
- Exact algebra predicts the pass. The scientific value is localization and causal severance, not
  surprise or generalization.
- The hostile boundary proves absence of declared/known ambient channels under the reviewed Docker
  and toolchain closure. It is not a theorem against unknown kernel/hypervisor compromise.
- SU(2), holonomy, order memory, WIRE, language, action, and the full Living Mind remain out of scope.
