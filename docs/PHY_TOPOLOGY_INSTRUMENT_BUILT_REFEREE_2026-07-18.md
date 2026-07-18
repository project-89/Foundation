# PHY topology-instrument contract — execution-forbidden built-rig referee

Verdict: **FATAL**

Packet: `PHY-TOPOLOGY-INSTRUMENT-CONTRACT`

Review kind: `built_rig`

Referee: `codex-phy-topology-built-referee` (distinct built-rig referee; not
the design author, builder, coordinator, executor, adjudicator, or integrator)

Review session:
`20260718T122722Z-codex-phy-topology-built-referee-bed2856e`

Reviewed Foundation HEAD:
`787364d95d8c0184486bb9b00b0439c9c64ec312`

Reviewed Foundation tree:
`faa8f8859b212f4489eb48f4def422cde072a9b6`

Sealed builder candidate commit:
`cd19d0b0d722b6606bd9966ff97442f9c3bdee0a`

Sealed builder candidate tree:
`198e6597197bdcac7fb04255fe290103325c9d20`

Branch observed: `codex/phy-nucleogenesis-audit`

## 1. Bottom line

The exact candidate receives **FATAL** at the built-rig gate. Its default-deny
shell is real, its 74 input bundles and M01--M12 mutation byte pairs are
content-addressed, and it correctly reports zero estimator, certificate,
mutation-predicate, outcome-rule, or scientific execution. Those are useful
builder facts. They do not make these bytes an execution-ready rig.

The frozen v2.2 catalog requires, *before build review*, one schema-valid
manifest and every explicit payload for every control/scale/variant. The
candidate instead records all 74 schema manifests as unmaterialized and all
runtime-derived fields as deferred. The v2.2 design PASS did not waive this
gate; it explicitly assigned materialized fixtures and built-preflight
relations to this rung.

That is not the only failure. `rig.py` has no launch, decode, validation,
predicate, mutation, or outcome path behind its execution lock. The current
meter implements only the bare frame/neighbour signature, not the frozen
gauge-dressed path. The alleged independent numeric reference uses host
`math.atan`, not the frozen independent MPFR rounding reference. No outward
interval implementation can make the required S0 certificate, and no smooth
homotopy replay can make the required K0-star certificate. The mandatory
negative predicates are not implemented; M06, M10, and M12 attack structural
placeholders rather than runtime-derived artifacts.

Authorizing execution would therefore require changing reviewed source, not
merely supplying a signed invocation manifest. This candidate is a
content-addressed, execution-forbidden scaffold. It is not a built rig that can
lawfully advance to a frozen execution manifest.

The packet must remain `building` with `execution_authorized=false`. A new
author/design amendment is required before another builder candidate and a
fresh independent built-rig rereview. No estimator, certificate, mutation,
scientific verdict, simulation, downstream electron/proton work, or weak/
electroweak work is authorized.

## 2. Review boundary and independence

This verdict was produced by one writer under the exact four-path lease named
above. The coordinator and builder did not author it. No subagent result is
used. The referee read actual committed source, manifests, indexes, content
objects, receipts, frozen v2.2 design bytes, source snapshots, and relevant
parent source.

Permitted actions used were read-only Git/object/hash/JSON/text inspection,
Foundation lifecycle inspection, `foundationctl check --strict`,
`foundationctl render --check`, session inspection, and process census. This
review did **not** invoke:

- `rig.py`, `current_reference.py`, `independent_certificate.py`,
  `materialize_negative.py`, or any estimator, certificate, mutation
  predicate, outcome rule, or unit test;
- `cargo run`, `cargo test`, a Rust binary, a simulation, Lake, Lean, or full
  CI;
- any parent-mine write; or
- any downstream physics packet or N2 work.

No absent output byte was manufactured. There is no runtime trace,
certificate, conformance result, mutation result, scientific token, or
physical conclusion in this review.

Before the report write, the worktree was clean at the reviewed HEAD/tree. The
candidate commit is an ancestor of the reviewed HEAD. The candidate directory
contains 339 Git-tracked files totalling 53,755,117 Git blob bytes.

## 3. Exact seven-receipt cohort

Every listed event introduces its artifact at candidate commit `cd19d0b...`.
For every row, the current file SHA-256 and byte count equal the receipt, the
current Git blob equals the observed blob below, and the candidate commit is
ancestral.

| Receipt | Artifact | Bytes | SHA-256 | Git blob |
|---|---|---:|---|---|
| `20260718T081212Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-16d51e6a2c89` | sealed envelope | 3,080 | `d67e89783a8be2230db7d37155e2cac1f09d9f2459803189d594753f9d713ef8` | `2f2517c0226fd04c1850990b5636bd3ebecc85fe` |
| `20260718T081352Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-f3cc5e36a41b` | candidate manifest | 5,070 | `856f1971f9bf8989f2bfdc7700ee440568c1c85b3f2ce80ca5ee6334f95b92b0` | `15657a5640e446bf810eee15befa4f35bc358433` |
| `20260718T081519Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-dfe0f6e7294b` | 74-input index | 51,995 | `15462b2af169599809913694600e7e73d1b936e0b071a78ab445bdc0541862ab` | `d04a0157073e66b986a6f8d78a05693c9f1c3c0f` |
| `20260718T081646Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-b73f6a6eca97` | M01--M12 byte cohort | 18,765 | `83bd81b57d289a1c3f1c176a425887629a74776e89c926548ee000d49c37d06f` | `110447da74dfa297a114ba1dca1c591a4f3c7006` |
| `20260718T081816Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-0439c08ff4c7` | dependency graph | 1,038 | `f0872ebd732e9002024eb7eee1ecccba00e526a4df761d439e8bf415d154037b` | `5fab418a02658762009b6fee5c9a40e50f733dc6` |
| `20260718T081943Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-197aae4f8174` | builder validation receipt | 3,124 | `cf9ac00835fee4d3576a1d90ebe71623fa0d9d84f26dd0fb1c961fbff26c1a0d` | `b2815f9f96d3998b4ad4d45222ea60eba0786020` |
| `20260718T082119Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-3e25bfaed4ae` | builder report | 7,088 | `89455996271fc83b74605701c8c470cb27c6cb6018348ca8a307404da47a484d` | `b2e31ac1efdcd794db159ab4912bd5f5d42ff474` |

The 17 source paths listed by the candidate manifest independently match their
declared SHA-256 values, byte counts, and Git objects. The seven top-level
receipts bind the reviewed artifacts exactly; none binds a runtime output.

## 4. What the candidate does establish statically

### 4.1 Input cohort

The input index has exactly 74 entries, 74 unique fixture IDs, and 74 unique
input-bundle paths. Every fixture ID is `sha256:` followed by the exact
canonical input-bundle SHA-256. Every bundle and every nested addressed payload
was checked against its path, SHA-256, byte count, and Git object.

The split is 59 current-meter inputs and 15 successor-degree inputs:

| Control | Count |
|---|---:|
| `C0-IDENTITY-TRACE` | 1 |
| `N0-BARE-IDENTITY` | 4 |
| `N1-DRESSED-IDENTITY` | 4 |
| `N2-GLOBAL-G24` | 24 |
| `N3-LOCAL-PURE-GAUGE-G24` | 4 |
| `S0-SMOOTH-PERIODIC-RZ` | 3 |
| `A0-L1-PARALLEL` | 1 |
| `A1-OUTGOING-ORDER` | 4 |
| `CUT-POS-NEG` | 6 |
| `BRANCH-ATAN-VS-ATAN2` | 1 |
| `SHAPE-REJECT` | 7 |
| `K0-CONSTANT` | 3 |
| `K0-STAR-NONCONSTANT` | 3 |
| `K1-IDENTITY` | 3 |
| `K-1-SWAP01` | 3 |
| `KADD-TWO-IDENTITIES` | 3 |

All 74 entries truthfully state
`schema_v2_2_manifest_materialized=false`. The index truthfully states
`runtime_outputs_materialized=false`. Current inputs defer pair schedules,
contributions, prefixes, site results, reference totals, and reference
behaviour. Successor inputs defer certificate bundles, traces, results, and
reference behaviour; K0-star also defers the smooth homotopy certificate. S0
also defers its smooth interval certificate.

### 4.2 Negative bytes

The cohort names exactly `M01` through `M12` in order. For each mutation, the
unmutated bytes, canonical operation bytes, mutated bytes, and receipt bytes
exist and match their declared addresses: 48 addressed checks. The M07 target
is exactly `A0-L1-PARALLEL`. No alias is used. Every unmutated/mutated pair has
a different content address.

The cohort also truthfully records
`predicates_executed=false`,
`mutations_executed_against_rig=false`, and no scientific token. These are
materialized attack *bytes*, not evidence that the rig detects them.

### 4.3 Default denial and dependency description

Every input bundle says `execution_authorized=false`. The sealed envelope,
candidate manifest, dependency graph, default invocation data, and rig shell
also deny execution. `rig.py` returns `EXECUTION_FORBIDDEN` rather than
entering scientific code.

The dependency graph correctly reports only a static import scan. The
independent certificate source imports neither the generator, successor, nor
current reference. It also explicitly records
`runtime_independence_reviewed=false`; the empty shared-code list is not a
runtime independence proof.

### 4.4 Builder validations are receipted claims

The immutable builder validation receipt says formatting, compile-only Cargo
check, no-run test-binary construction with zero tests, a second Clippy pass,
Python syntax compilation, frozen design regression, and static preflight
passed. It also preserves the first Clippy failure before repair. Because this
review was forbidden to invoke Cargo, unit tests, or candidate programs, those
are builder-receipted checks, not independently rerun referee results.

The referee independently ran `./foundationctl check --strict` at the reviewed
HEAD: PASS with 36 claims, 12 packets, 278 events, 18 organs, and 188 Lean
nodes. `./foundationctl render --check` reported only the two leased generated
program views stale; those lifecycle views are to be rendered after the
referee event, not smuggled into the scientific candidate.

## 5. FATAL findings

### F1 — the frozen pre-review materialization gate is violated

The v2.2 catalog's `materialization_gate.required_before_build_review`
requires:

- content-addressed generator, current-reference, successor-estimator, and
  independent-certificate sources;
- **one schema-valid manifest and every explicit payload for each
  control/scale/variant**;
- a dependency graph;
- the materialized negative cohort; and
- the exact schema-regression source and design receipt.

The reviewed tree contains zero manifests with schema version
`phy-topology-instrument-fixture-v2.2`. Instead, all 74 index rows explicitly
say the schema manifest is not materialized, and every runtime output is
deferred.

This is not a discretionary punch. The frozen schema requires, for a current
payload, `ordered_pair_schedule`, `ordered_pair_contributions`,
`ordered_prefixes`, `site_results`, and `reference_total`. S0 additionally
requires a non-null `smooth_interval_certificate`. A successor payload
requires `certificate_input_bundle`, `certificate_trace`, and
`certificate_result`; K0-star additionally requires a non-null
`smooth_homotopy_certificate`. None exists.

The prior v2.2 design PASS explicitly said these content/payload and replay
relations were built-rig obligations and that the next candidate must contain
materialized control/scale/variant payloads. It granted no waiver.

There is a lifecycle deadlock in the present design/build interpretation: the
builder treated runtime-derived fields as forbidden before built-rig review,
while the frozen catalog requires those same output-bearing schema manifests
before built-rig review. A referee cannot repair that contradiction by
inventing bytes or silently moving the gate. An author/design amendment must
define lawful input-manifest and result-manifest stages, or otherwise specify a
non-scientific materialization method whose outputs satisfy the frozen gate.

### F2 — the candidate has no executable rig or mandatory predicate engine

`rig.py` is a 25-line deny shell. `--execute` prints
`EXECUTION_FORBIDDEN` and exits 77; `--static-preflight` directs the caller
elsewhere and exits 2. There is no dormant but sealed path to:

- load the default invocation manifest;
- decode the 74 input bundles;
- validate a v2.2 fixture manifest and its explicit payloads;
- call the Rust/current/certificate implementations;
- compare Rust with the independent references;
- apply M01--M12;
- evaluate the ordered required predicates; or
- emit the frozen negative or scientific outcome tokens.

`static_preflight.py` checks design hashes, content addresses, counts,
materialized mutation byte differences, and static import boundaries. It does
not implement the frozen graph-shape, finite-word, reverse-link, multiplicity,
trace-completeness, certificate-replay, or outcome relations. Static source
inspection finds no implementation of the negative contract's predicate and
token vocabulary, including `P_CONTENT_ADDRESS`, `D_CERTIFICATE_REPLAY`, and
`DEFAULT_NEGATIVE_SUITE_PASS`.

Default denial is necessary, but a locked empty doorway is not a reviewed
instrument. Execution could become possible only after source changes, which
would create a different built candidate requiring a new review.

### F3 — the current-meter implementation cannot cover the frozen current track

The Rust candidate exposes only
`characterize_bare(frames, neighbors)`. The Python reference likewise exposes
only `characterize(frames, neighbors)`. Neither accepts or reconstructs the
frozen `src`, `dst`, `row_ptr`, or `gauge_links` payloads, and neither
implements the parent's raw-directed-edge gauge-dressed expression
`R_i^T V_ij R_j`.

The frozen cohort includes N1 dressed identity, all 24 N2 global-gauge cases,
N3 local pure gauge, and S0 smooth gauge controls. These cannot be evaluated
by the reviewed current-meter interfaces. The parent source's dressed meter
preserves raw outgoing edge entries and their multiplicity; the candidate has
no dressed function at all.

There is also a smaller transcription gap: the parent bare path skips sites
with fewer than three neighbours; the candidate bare function does not. This
may not affect a planted control, but it prevents a blanket source-identity or
conformance claim until specified and tested.

### F4 — the promised independent numeric and certificate instruments are absent

The frozen numeric policy requires
`independent-mpfr-round-to-nearest-ties-even` for the `atan` reference. The
Python current reference instead calls host `math.atan` in binary64 and then
packs to binary32. MPFR is used by the generator for smooth input matrices,
not by the reference for the frozen transcendental operation. This source
cannot establish the promised independent numeric reference.

The certificate source implements only an exact signed-preimage degree trace.
There is no outward-rounded interval implementation for S0, so no source can
produce or replay the mandatory smooth interval certificate. There is no
smooth-homotopy checker or replay implementation for K0-star; the input bundle
contains only a labeled contraction proposal. These are absent instrument
components, not merely unexecuted runs.

The generator also emits `scalar_trace_case_input` for cutoff and branch
adversaries, while the frozen schema names `scalar_trace_case`. No reviewed
adapter converts that input into the required result field.

### F5 — three mandatory negatives attack scaffolds, and none has a detector

M06 mutates `policy/ordered_contributions_scaffold.json`, M10 mutates
`policy/degree_result_scaffold.json`, and M12 mutates
`policy/evaluation_order_scaffold.json`. Their receipts explicitly mark them
as structural scaffolds. They are not output bytes produced by the candidate's
current or successor implementations.

Even as structural attacks, their expected first-false predicates are not
implemented. Consequently the exact mutation byte cohort proves target
resolution and byte difference, but it does not prove the candidate will catch
a missing contribution, a falsified certificate degree, or reversed prefix
order. The builder manifest itself correctly names this limitation. A mandatory
negative suite that cannot be fed to, or detected by, the reviewed rig cannot
support built-rig PASS.

## 6. Preserved punches, scars, and claim boundary

The candidate's six explicit punches are preserved rather than upgraded:

1. current contribution/prefix/site/reference outputs are absent;
2. S0 interval certificates are absent;
3. successor certificate traces and results are absent;
4. K0-star carries an unreplayed proposal;
5. M06, M10, and M12 use structural scaffolds; and
6. no Rust/reference/certificate conformance statement exists.

Findings F1--F5 show that several are FATAL at this gate because the missing
bytes or code are requirements of the exact frozen candidate, not optional
post-review evidence.

The v2.2 schema still contains stale descriptive `v2.1` labels, and the catalog
still describes the bound negative contract once as `v2`. Exact IDs and hashes
disambiguate them, so this remains an editorial punch rather than a separate
FATAL. It should be corrected only in a new version, never by editing frozen
history.

The earlier v1 and v2.1 FATALs, including the false v2.1 8/8 receipt and the old
M07 target failure, remain immutable ancestors. This review does not erase or
reinterpret them.

The retained Lean node proves an exact identity-total relation in an abstract
finite model. No Lean theorem here proves this Rust candidate, its
floating-point transcription, an oriented degree implementation, a continuum
limit, or a physical realization. No result establishes a Skyrmion, particle,
electron, proton, atom, nucleus, force sector, law of nature, nucleogenesis, or
creation from a vacuum.

## 7. Parent provenance observation

The parent mine was read-only throughout. At the final pre-report observation
it had:

- HEAD `199533842fd13b76ab6be69c465c4b7537eee3bb`;
- tree `5003a2f932cafd4533e4c5e998dffc8554355c41`;
- global porcelain-v2 status SHA-256
  `342cf9dc1364f5c6118fa7ce269045d64a39e36f12b37ea132cad416ee4bd4c2`;
- 123 status entries: 18 tracked and 105 untracked.

This is a moving, dirty research mine, not authority. The three audited scoped
paths had no worktree diff and no scoped commit diff from the original capture
commit `bb6aa28959148f6a24e6b17399af6a6b9eaffea0`. Their current parent-HEAD Git
blobs and worktree bytes remain:

| Source | Git blob | SHA-256 | Bytes |
|---|---|---|---:|
| `lattice_engine/src/topology.rs` | `92ae60f1b8d492300a23e57ebe79c1696778e46a` | `c51474f0e51ce9822240fc3f7e0b345e07ecfcffbec8f20b0d5232ea9d33e647` | 17,672 |
| `lattice_engine/src/frame.rs` | `7179dc17be53e4fbe974747e3d0d7b436b4c85f5` | `b580058e8e159e3da8d19c439464ec06a1bf4e5cd45c4d2bfa7a46fb139f558c` | 23,635 |
| `lattice_engine/src/graph.rs` | `2f2f3010a0837edf1df23d2ded9bb70e7f7ab739` | `1d1aa871868319da866f27c357b1c91256924bc2e904cf8bef2f0e9fa1f87b06` | 9,087 |

Later parent movement cannot redefine the content-addressed Foundation
snapshots. The parent was not modified.

## 8. Required repair and next legal action

A new author amendment must resolve the lifecycle contradiction and produce a
new, separately content-addressed candidate. At minimum it must:

1. distinguish lawful pre-execution input manifests from result manifests, or
   lawfully materialize every schema-required payload before built review;
2. provide an execution-locked but complete orchestrator that loads the frozen
   invocation, validates exact schemas/addresses, invokes each implementation,
   runs the mandatory predicate order, and emits only the frozen tokens;
3. implement the raw-edge gauge-dressed current path and exact fixture decoder;
4. implement the promised independent MPFR `atan` reference;
5. implement and content-address the S0 outward-interval certificate and
   K0-star homotopy replay/checker;
6. replace or justify M06/M10/M12 with attacks on the exact runtime artifacts
   and implement every expected first-false predicate;
7. freeze exact source/config/seed/toolchain bytes while keeping
   `execution_authorized=false`; and
8. obtain a new independent built-rig review of those new bytes.

Until then, the next legal action is author/design repair only. Do not rotate
the seven reviewed artifacts into a passing status, do not promote the packet
to ready-to-fire, do not authorize execution, and do not open the electron,
proton, atomic, force, large-scale, or weak/electroweak campaign.

The workshop has honest input crates and mutation teeth on the bench. The
engine between them is still missing. **FATAL** preserves that fact.
