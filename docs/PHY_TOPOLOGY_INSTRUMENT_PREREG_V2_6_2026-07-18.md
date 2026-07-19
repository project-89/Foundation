# PHY topology instrument contract v2.6 — source-operation coverage amendment

Date: 2026-07-18
Packet: `PHY-TOPOLOGY-INSTRUMENT-CONTRACT`
Status: **design-only author candidate; unreviewed, unbuilt, unexecuted**
packet stage `building`
`execution_authorized: false`

## 1. Boundary and immutable scars

This is one new versioned author/design amendment. It changes no v2.4 or older
artifact, receipt, report, event, handoff, status, transition or result byte.
In particular it preserves:

- the v1 design FATAL event
  `20260718T021512Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-referee-e1ddb20ae12f`;
- the v2.1 design FATAL event
  `20260718T034757Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-referee-83f9a4038e68`;
- the accepted v2.2 built-rig FATAL event
  `20260718T124600Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-referee-67dc674eb4a6`,
  report commit `acd9843cbb4ac15c5d431777d90514134e8d185a`, failed
  candidate `cd19d0b0d722b6606bd9966ff97442f9c3bdee0a` and all seven
  built-candidate receipts; and
- the fresh v2.3 design FATAL report at commit
  `b7c468142adc51614154112c6b13567a8415337d`, SHA-256
  `682192c1a228725d7fa0a3bc6942a19e54a66e2d7d8aaa5e3f5598c1d0333f80`,
  its six exact design receipts, and handoff HEAD/tree
  `ee906b716315c6a320d5207d43bf423133b9e883` /
  `9a0b60ec9bdb56e313c22280a8c8754e97d8b4e2`; and
- the sealed v2.4 author candidate commit/tree
  `3d6774ed8aa4d5b7b911859f9da685819a6c34a6` /
  `4f0467ad66629dbccb9c1220f38b338145746bf2`, atomic six-receipt
  commit/tree `f7629b3f27062b218db1ddc67dc597e4045e4e85` /
  `b73319d5f680b9ec681a3f0c9fb2e50e0b3c026e`, and durable handoff
  HEAD/tree `08346a3490e6a30f5384a91a9212b229f0c35a53` /
  `f7677b642f4a0a5595bc94f0638314e5092f5b60`, including all six
  v2.4 design receipts.

A polished successor cannot erase a failed predecessor. This design earns no
claim, rung, build, execution, conformance, scientific or particle credit.

### Retained negative design finding — first v2.4 schema attempt

The first static v2.4 schema regression exited `1`. A correctly shaped
`K0-STAR-NONCONSTANT` positive input was rejected at the top-level `oneOf`
because the nested generic-successor expected-token conditional collided with
the K0-star-specific both-way token tuple. No machinery, estimator,
certificate, mutation, Rust or scientific path ran.

The exact schema-only repair excluded `K0-STAR-NONCONSTANT` from the generic
successor token conditional while retaining its specialized exact tuple
`[TOPOLOGY_INSTRUMENT_VALID, SUCCESSOR_ESTIMATOR_K0_MISMATCH]`. Any later
static PASS is post-repair evidence only. It does not retroactively turn the
first failed attempt into a pass or erase it from the design record.

<!-- INITIAL_SCHEMA_FAILURE_JSON
{
  "attempt": "first-v2.4-static-schema-regression",
  "exit_code": 1,
  "object": "K0-STAR-NONCONSTANT-positive-input",
  "schema_layer": "top-level-oneOf-via-nested-composition",
  "cause": "generic-successor-token-conditional-collided-with-K0-star-specialized-both-way-token-tuple",
  "machinery_ran": false,
  "science_ran": false,
  "repair": "exclude-K0-STAR-NONCONSTANT-from-the-generic-successor-token-conditional-and-retain-its-specialized-exact-token-tuple",
  "pass_scope": "post-repair-only-not-retroactive-erasure"
}
END_INITIAL_SCHEMA_FAILURE_JSON -->

### Retained negative design finding — post-refactor static attempt 1

The first full static regression after the explicit-predicate, exact-cohort,
typed-carrier and cross-object-join refactor also exited `1`. Resolution of an
authority packet snapshot failed its byte/hash assertion. The synthetic early
invalid and machinery-validation results shared one cohort input ID but carried
different phase-specific source/config/signed bindings; the draft derived both
execution/packet paths from the input ID alone and silently overwrote one path.
No machinery, mutation predicate, certificate, MPFR library, Rust, estimator or
science path ran.

The schema-only/static-model repair derives the authority path from the full
canonical authority preimage—input ID, signed invocation, source, configuration,
toolchain, seeds, policy and exact command digests—rejects unequal bytes at any
reused synthetic path, clears the in-memory store per run, and plants a
same-input/different-phase collision regression. Any later PASS is post-repair
only and does not erase this failure.

<!-- POST_REFACTOR_STATIC_FAILURES_JSON
[
  {
    "attempt": "post-refactor-static-regression-1",
    "exit_code": 1,
    "failure": "authority-packet-snapshot-byte-hash-resolution-assertion",
    "cause": "input-id-only-authority-path-aliased-different-phase-binding-bytes",
    "machinery_ran": false,
    "science_ran": false,
    "repair": "full-canonical-authority-preimage-address-plus-unequal-path-collision-rejection-and-same-input-different-phase-regression",
    "pass_scope": "future-post-repair-only-not-retroactive-erasure"
  }
]
END_POST_REFACTOR_STATIC_FAILURES_JSON -->

### Author repair findings — replacement read-only consistency review

A replacement read-only consistency review found two material defects before
commit. First, the draft reused bounds `[-1,1]` for the nominal
`S0_EXCLUDES_ZERO` scenario and could trust stored Boolean/classification
labels. The repair uses actual excluding bounds `[1,2]`, requires construction,
certificate and replay bounds to agree, derives inclusion and classification
only from parsed bounds plus validity, and attacks Boolean, label and bound
disagreement. Second, the draft did not close duplicate-terminal or
post-terminal MPFR chains. The repair requires exactly one terminal, requires
it to be last, requires all prior records to escalate with both calls false,
requires the terminal calls true, and attacks both duplicate-terminal and
post-terminal constructions. This review and repair were design-only: no S0,
MPFR, machinery or science implementation ran.

<!-- AUTHOR_REPAIR_FINDINGS_JSON
[
  {
    "id": "AR1-S0-BOUNDS-DERIVED-SIGN",
    "review_class": "replacement-read-only-consistency-review",
    "prior_defect": "excluding-scenario-reused-minus-one-to-one-and-trusted-stored-boolean-or-label",
    "repair": "use-one-to-two-excluding-bounds-require-construction-certificate-replay-agreement-and-derive-sign-from-bounds-plus-validity",
    "attacks": ["boolean-vs-bounds", "label-vs-bounds", "certificate-vs-construction-replay-bounds"],
    "machinery_ran": false,
    "science_ran": false
  },
  {
    "id": "AR2-MPFR-TERMINAL-CHAIN",
    "review_class": "replacement-read-only-consistency-review",
    "prior_defect": "duplicate-terminals-and-records-after-terminal-were-not-closed",
    "repair": "exactly-one-terminal-terminal-last-prior-calls-false-and-escalating-terminal-calls-true",
    "attacks": ["duplicate-terminal", "post-terminal-record"],
    "machinery_ran": false,
    "science_ran": false
  }
]
END_AUTHOR_REPAIR_FINDINGS_JSON -->

### Retained nonofficial v2.4 adversarial finding — author input, not a verdict

After v2.4 was sealed, one genuinely fresh read-only adversary found a concrete
surviving design defect. The prereg required a proof record for every named
reference operation, but the static carrier froze only
`["atan-ratio"]`. The schema also placed `maxContains: 1` on the entire
flat record array, so a truthful multi-operation carrier with one terminal per
operation was impossible to represent.

The exact falsifier was a schema- and semantic-valid favorable S0 result with
only one two-record `atan-ratio` chain and no independent-rounding evidence
for matrix products, traces, numerator/denominator arithmetic, prefix
accumulation or normalization. This memo was **nonofficial**: it created no
Foundation session, role, report file, event, referee verdict, transition,
artifact rotation or promotion. V2.6 records it only as an author design
finding.

<!-- NONOFFICIAL_V2_4_FINDING_JSON
{
  "authority": "nonofficial-read-only-adversarial-author-input",
  "official_referee_event": null,
  "finding": "v2.4-carrier-schedule-singleton-atan-ratio-and-global-one-terminal-contradiction",
  "falsifier": "favorable-S0-schema-and-semantic-valid-without-matrix-trace-numerator-denominator-prefix-normalization-rounding-chains",
  "v2_4_candidate_commit": "3d6774ed8aa4d5b7b911859f9da685819a6c34a6",
  "amendment_scope": "new-v2.6-bytes-only",
  "execution_ran": false,
  "science_ran": false
}
END_NONOFFICIAL_V2_4_FINDING_JSON -->

### Retained tooling miss — wrong host interpreter

Before any v2.6 JSON/schema/regression validator ran, a digest-only module
import attempted system `python3` and exited `1` with exact error
`ModuleNotFoundError: No module named 'jsonschema'`. It imported no draft,
derived no schedule and ran no topology machinery. Program lead authorized one
retry with the already-established Foundation certificate interpreter
`/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/.venv/bin/python`
(Python 3.11.7). That design-only import computed count `455`, schedule
SHA-256
`05ad24491a52d5c7fe87ea5190fd3bb350cb5418a7a435febc78f1a4fb7f25ea`,
first/last IDs and mixed branch pattern `[true,false,true]`; it did not call
`main`, a validator, MPFR, Rust or any topology implementation.

<!-- V2_6_TOOLING_MISS_JSON
{
  "attempt": "system-python-digest-only-module-import",
  "exit_code": 1,
  "error": "ModuleNotFoundError: No module named 'jsonschema'",
  "validator_ran": false,
  "topology_machinery_ran": false,
  "authorized_retry_interpreter": "/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/.venv/bin/python",
  "authorized_retry_python": "3.11.7",
  "retry_exit_code": 0,
  "derived_operation_count": 455,
  "derived_schedule_sha256": "05ad24491a52d5c7fe87ea5190fd3bb350cb5418a7a435febc78f1a4fb7f25ea"
}
END_V2_6_TOOLING_MISS_JSON -->

## 2. Inherited v2.4 repairs

V2.6 retains the following F1–F4 repairs without weakening them.

### F1 — closed result carrier sets

Future result outputs are closed role-keyed objects, not an open array. Four
nonoverlapping result phases have exact carrier sets:

1. an early machinery-invalid prefix has only provenance, event-semantics,
   first-false and outcome carriers;
2. complete machinery has exact 74-input, two detector-vector, M01–M12,
   mutation-replay, scale, S0, K0, provenance/source/event/authority/toolchain
   and outcome carriers;
3. S0 current science has the addressed complete-machinery ancestor, all
   current operation/site/total, independent rounding/typed MPFR, S0 replay,
   scale/mutation/provenance/event/authority and outcome carriers; and
4. K0-star successor science has the addressed complete-machinery ancestor,
   signed-preimage/degree, contiguity/chain replay,
   scale/mutation/provenance/event/authority and outcome carriers.

Every role is structurally mandatory; foreign roles are forbidden; paths and
content digests must each be independently pairwise unique with no alias
allowlist. The result discriminants must equal
the resolved addressed input bytes. A token-only favorable result is invalid.

### F2 — exact control and detector identities

The schema freezes these implications:

- `S0-SMOOTH-PERIODIC-RZ` implies current track, `smooth-trivial-null`,
  `gauge-dressed-normative`, nonnull S0 triviality input, null scalar
  adversary, and no subdivision level;
- `CUT-POS-NEG` implies current track, `cutoff-adversary`, bare diagnostic,
  nonnull scalar adversary and null S0 input;
- `BRANCH-ATAN-VS-ATAN2` implies current track,
  `atan-branch-adversary`, bare diagnostic, nonnull scalar adversary and null
  S0 input;
- `K0-STAR-NONCONSTANT` implies successor track, `known-degree-zero`, an exact
  level 0–2, and nonnull contiguity plus integer-chain inputs;
- `DV-CURRENT-CONTRIBUTION-PREFIX` implies exactly `[M06,M12]`; and
- `DV-DEGREE-SIGNED-PREIMAGE` implies exactly `[M10]`.

The design regression attacks deletion, null, typo, suffix, track, fixture,
mode, level, detector subset, superset, reversal and cross-substitution.

### F3 — content-addressed mutation transactions

An immutable outer supervisor binds exactly 74 unique input IDs and exactly
ordered M01–M12. It launches one isolated addressed probe. Each probe carries
deliberate baseline/mutated bytes, a bottom-up acyclic rebind graph, explicit
intentionally stale relations, separate baseline/mutated policy bindings and a
test-only signature preimage. The test signer binds transaction core,
supervisor digest, candidate, baseline/mutated IDs, policy pair, mutation ID
and scope. Its launch, science and final-result capabilities are all false.

The final transaction address is domain-separated SHA-256 over JCS bytes with
`transaction_id` omitted. The exact 25-predicate tuple includes stored order
1–25. Exactly one evaluated `FIRST_FALSE` is permitted; every earlier
applicable row is `PASS`; later rows are not reached. Frozen applicability may
not be mutated into a skip.

The static reference model has no blanket “all other predicates pass” switch.
Every one of the 25 gates is a separate pure function of explicit frozen facts,
and every gate has a planted tamper that makes that exact gate the first false.
M04 and M08 must rebind their changed source bytes before reaching their later
semantic detector; M07 must carry a bounds-valid coherent graph, gauge-link and
reverse-link rebind before raw multiplicity can fail; M11 must re-sign its
nested invocation while leaving the immutable outer M01–M12 authority intact.
The no-overwrite, schema, toolchain/config/seeds, S0, K0, scale,
planted-positive and strongest-null gates are consumed and attacked explicitly.

The exact routes are:

| ID | exact first false | exact token |
|---|---|---|
| M01 | `P_SOURCE_CLOSURE` | `RIG_INVALID_PROVENANCE` |
| M02 | `P_SOURCE_CLOSURE` | `RIG_INVALID_PROVENANCE` |
| M03 | `S_DEGREE_SIGN` | `NEGATIVE_CAUGHT:M03` |
| M04 | `S_PURE_GAUGE_NULL` | `NEGATIVE_CAUGHT:M04` |
| M05 | `P_POLICY_BINDING` | `RIG_INVALID_PROVENANCE` |
| M06 | `C_LOCAL_COMPLETENESS` | `NEGATIVE_CAUGHT:M06` |
| M07 | `C_RAW_MULTIPLICITY` | `NEGATIVE_CAUGHT:M07` |
| M08 | `C_BRANCH_SEMANTICS` | `NEGATIVE_CAUGHT:M08` |
| M09 | `P_CONTENT_ADDRESS` | `RIG_INVALID_PROVENANCE` |
| M10 | `D_CERTIFICATE_REPLAY` | `NEGATIVE_CAUGHT:M10` |
| M11 | `P_DEFAULT_NEGATIVE_COHORT` | `RIG_INVALID_PROVENANCE` |
| M12 | `C_PREFIX_TRACE` | `NEGATIVE_CAUGHT:M12` |

M07 coherently changes graph arrays/counts so shape passes before raw
multiplicity. M09 test-signs the outer envelope while retaining only the nested
payload hash stale. M11 mutates the nested invocation, never the outer runner.
M12 preserves the complete record set so completeness passes before prefix
order fails.

### F4 — validity is not scientific sign

Missing, malformed or nonreplayable S0/K0/estimator bytes are machinery
invalid and science is `NOT_RUN`. Once replay is valid:

- S0 interval contains zero → `CURRENT_METER_NULL_VALID`;
- S0 interval excludes zero → `CURRENT_METER_NULL_INVALID` with machinery
  still valid;
- K0-star replay plus estimator zero → `TOPOLOGY_INSTRUMENT_VALID` for that
  control only; and
- K0-star replay plus a present replayable nonzero estimate →
  `SUCCESSOR_ESTIMATOR_K0_MISMATCH` with machinery still valid.

These routes are a total frozen table. No post-hoc judgment changes them.
Each scientific result must parse its typed classification/result bytes and
match the classification and observed value in its exact addressed
machinery-valid ancestor. S0-contains, S0-excludes, K0-match and K0-mismatch
therefore use distinct addressed scenario ancestors; swapping an ancestor or
substituting a generic sign artifact is invalid.

For S0 specifically, construction, certificate and replay must contain the
same ordered interval bounds. The valid contains-zero design scenario uses
`[-1,1]`; the valid excludes-zero design scenario uses `[1,2]`. Inclusion is
recomputed from those parsed bounds, then classification is derived from that
fact plus replay validity. Stored Boolean and classification labels are only
cross-checks and cannot manufacture either scientific sign.

## 3. V2.6 source-operation coverage repair

### Independent source authority

The carrier schedule is evidence under test, never authority. The future
verifier independently derives the expected operation graph from:

- source manifest SHA-256
  `a43aee12fee45d5b215c820e76dd0a1aa8e40010c2fece635f42cb432323758f`;
- imported `topology.rs` SHA-256
  `c51474f0e51ce9822240fc3f7e0b345e07ecfcffbec8f20b0d5232ea9d33e647`;
- imported `frame.rs` SHA-256
  `b580058e8e159e3da8d19c439464ec06a1bf4e5cd45c4d2bfa7a46fb139f558c`;
- the addressed raw graph and input order; and
- branch facts independently replayed from each exact denominator word,
  sign-bit-cleared absolute word, cutoff `0x322bcc77` and strict comparison.

Changing the carrier schedule and its addresses together cannot change this
expected graph.

### Exact rounded templates

For every raw edge in stored order, dressed construction performs two matrix
products. Each 3×3 row-major result entry expands to three multiplies and two
left-to-right adds, so each matrix product has 45 rounded operations and each
raw dressed edge has 90.

For every source-site outgoing-position pair `a<b`, stored order is retained.
The pair expands to:

1. one 45-operation matrix product;
2. three traces, each with two ordered adds;
3. numerator
   `tr_a*tr_b`, `tr_ab-p0`, `+tr_a`, `+tr_b`, `-1`;
4. denominator `1+tr_a`, `+tr_b`, `+tr_ab`; and
5. only when the exact strict cutoff branch is taken: divide, `atan`, then
   the source-faithful `q_total` prefix add.

A false branch copies the prior prefix exactly and adds no rounded operation.
After all pairs, exactly one `4*pi` multiply and one total-normalization
divide occur.

Transpose, indexing/loop control, sign-clear `abs`, comparison, stored
constants, false-branch prefix copies, serialization and site grouping are
explicitly non-rounded. `current_site_results` may only group already
addressed contribution records; v2.6 adds no per-site sum or normalization.
Any future extra arithmetic carrier must first add a named template and enter
the independently expected schedule.

The exact count law is:

`90*raw_edges + 59*pairs + 3*taken_branches + 2`.

### Fixed mixed-branch guard

The static design fixture has two sites, raw
`src=[0,0,0]`, `dst=[1,1,1]`, edge order `[0,1,2]`, three source-order
pairs and branch pattern `[true,false,true]`. Its frozen guards are:

- operation count `455`;
- schedule SHA-256
  `05ad24491a52d5c7fe87ea5190fd3bb350cb5418a7a435febc78f1a4fb7f25ea`;
- first ID `op:edge:e000:dress-left:r0:c0:mul0`;
- last ID `op:final:normalization-div`; and
- explicit absence of divide, `atan` and prefix-add IDs for false pair
  `s000:a000:b002:e000:e002`.

This fixture is synthetic design-only structure. It is not a materialized
physics input and no MPFR or current-meter implementation ran.

### Exact per-operation chains

Every concrete operation entry has a unique index/ID, opcode, template, exact
source anchor, ordered operands/dataflow, result binding, optional verified
branch guard and domain-separated entry digest. Coverage requires byte-equal
expected/carrier schedules, the exact order, one unique chain per operation,
and no extra, missing or reused chain.

Each chain contains exactly one start record first at 128 bits, at least one
attempt, and exactly one terminal last. Precision doubles through at most 4096.
Every record binds operation index/ID, opcode, template, source anchor and
schedule-entry digest; record IDs/digests and chain IDs/digests are globally
unique. Predecessor digest and precision links are exact. Start/attempt records
have lower-RNDD and upper-RNDU `mpfr_can_round` calls false. The terminal has
both true, with target precision 24 and `MPFR_RNDN`, and both calls bind the
same word independently derived from endpoints, adjacent binary32 words,
midpoint relation and tie-even bit.

The static attacks cover omitted operation, duplicate terminal within a chain,
exact cross-operation record reuse, fully re-addressed schedule self-narrowing,
wrong chain order, missing attempt, wrong working precision, wrong lower,
upper or target rounding mode, wrong target precision, post-terminal record
and favorable-token leakage.

## 4. Three additional frozen boundaries

### Neighbor derivation

The exact parent `build_site_neighbors` semantics are: initialize one list per
site; scan global edge index `e=0..src.len-1`; set `i=src[e]`, `j=dst[e]`; append
`j` iff it is not already in `neighbors[i]`. Never sort. First global occurrence
wins. A future bare diagnostic must address both derived list bytes and the
edge-by-edge append/skip trace. The normative gauge-dressed current retains raw
entries and does not substitute this deduplicated diagnostic.

### Foundation event semantics and lawful launch closure

The built review closure parses actual Foundation `kind=referee` bytes with
`payload.review_kind=built_rig`, verdict, role, reviewed commit, report path and
digest, exact receipt cohort, actor, Git tree derivation, ancestry and
distinctness.

The actual `ready_to_fire -> running` Foundation transition does **not** carry
candidate/input/invocation fields and is insufficient alone. The future
orchestrator must semantically join exact addressed transition bytes and their
Git-introduction packet snapshot to exactly one verified execution-manifest
receipt and signed invocation. No successful join, no launch. That closure is
an unbuilt design obligation.

The prospective result joins one addressed v2.6 input object by its internal
`sha256:JCS(manifest without manifest_id)` identity. Machinery resolves the
entire catalog-derived 59+15 cohort and immutable supervisor; S0 and K0 science
resolve actual cohort members and bind control, track, fixture, mode and level.
Built and authority closures derive ancestry from explicit DAG bytes and role
separation from packet role bytes. Candidate commit/tree,
source/config/toolchain/seeds/policy, command and signed invocation must join
across built review, authority and result; self-attested booleans are not enough.

### MPFR proof-record boundary

The complete §3 schedule and per-operation-chain law is mandatory. The chain
index binds the exact expected schedule digest, ordered chain IDs/digests and
every ordered record ID/digest. MPFR/GMP versions, libraries, headers, binding
source, dependency manifest, reference source, independent verifier source and
trusted-base disclosure remain bound in every record. This is a future
executable conformance proof record, not evidence that MPFR ran and not a Lean
theorem.

## 5. Selection budget, controls and reportability

No scientific arm, hyperparameter, operating point or estimator is selected in
this author cycle. A later input catalog remains the exact inherited 59 current
+ 15 successor controls. Every arm gets the frozen representation, scale and
numeric policy; neither treatment nor null may tune on a reported score.

The strongest current control is S0 smooth triviality with independently
replayed interval. The strongest successor control is nonconstant K0-star with
independent PL contiguity and integer-chain replay. Neither has run. No
scientific positive is reportable until both machinery and its strongest named
null actually run under a fresh preregistered authority.

## 6. Explicit absent evidence and scope firewall

There are no materialized/runtime v2.6 input manifests, detector-vector bytes, transaction bytes,
orchestrator/reference/certificate/detector implementations, Rust builds or
tests, MPFR traces, S0/K0 certificates, scale certificates, mutation results,
built review, execution authority, machinery tokens or scientific tokens.
There was no execution in this author cycle.

Nothing here proves continuum topology, a conserved physical charge, a phase
vortex as an electron, a Skyrmion-like charge as a proton, a bound state, a
particle, a force, a Standard Model, nucleosynthesis, or creation from vacuum.
Lorentz/Dirac structure, fermionic statistics, spin, charge, gauge
representation, locality/unitarity, continuum limit, dimensions,
renormalization and nature-instantiation remain open. Weak/electroweak remains
explicitly open and untouched.

## 7. Review and next legal action

A review that finds nothing is a failed review. The next scientific-program
action is a genuinely fresh, FATAL-capable, nonpromoting official v2.6 design
review after the independent role-capacity repair lands.
However, the current packet role registry has no unconsumed design-referee
role: historical `referee`, `auditor` and `built_rig_referee` mappings are
locked, and `adjudicator` is reserved for final scientific adjudication.
Therefore the program lead must separately authorize a lawful
**role-capacity/review-packet repair** before any fresh v2.6 reviewer starts.
This author cohort does not change the role map and does not self-referee.

Even a later design PASS cannot transition, rotate artifacts, reopen a builder
or authorize execution without separate authority. No build or science follows
automatically.

<!-- DESIGN_COHORT_HASHES_JSON
{
  "PHY_TOPOLOGY_INSTRUMENT_FIXTURE_SCHEMA_V2_6_2026-07-18.json": "__SCHEMA_SHA256__",
  "PHY_TOPOLOGY_INSTRUMENT_FIXTURE_CATALOG_V2_6_2026-07-18.json": "__CATALOG_SHA256__",
  "PHY_TOPOLOGY_INSTRUMENT_NEGATIVE_CONTRACT_V2_6_2026-07-18.json": "__NEGATIVE_SHA256__",
  "PHY_TOPOLOGY_INSTRUMENT_ORCHESTRATOR_CONTRACT_V2_6_2026-07-18.json": "__ORCHESTRATOR_SHA256__",
  "PHY_TOPOLOGY_INSTRUMENT_DESIGN_REGRESSIONS_V2_6_2026-07-18.py": "__REGRESSION_SHA256__"
}
END_DESIGN_COHORT_HASHES_JSON -->

<!-- PRESERVED_RECEIPTS_JSON
{
  "v2_2_built": [
    "20260718T081212Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-16d51e6a2c89",
    "20260718T081352Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-f3cc5e36a41b",
    "20260718T081519Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-dfe0f6e7294b",
    "20260718T081646Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-b73f6a6eca97",
    "20260718T081816Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-0439c08ff4c7",
    "20260718T081943Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-197aae4f8174",
    "20260718T082119Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-3e25bfaed4ae"
  ],
  "v2_3_design": [
    "20260718T161909Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-80b35fdcab85",
    "20260718T162334Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-d59a6a773dde",
    "20260718T163120Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-7ae773f2b860",
    "20260718T163425Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-e968f323aa3f",
    "20260718T163609Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-40e202910483",
    "20260718T163812Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-49b42d1c4beb"
  ],
  "v2_4_design": [
    "20260718T193407Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-0a2abc98daf1",
    "20260718T193511Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-6634b778cd50",
    "20260718T193631Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-bb870518f4b1",
    "20260718T193732Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-12c056591ff4",
    "20260718T193833Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-0592c35e1821",
    "20260718T193938Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-ce42f897e441"
  ]
}
END_PRESERVED_RECEIPTS_JSON -->
