# PHY topology-instrument contract v2.2 — adversarial design rereferee

Verdict: **PASS**

Packet: `PHY-TOPOLOGY-INSTRUMENT-CONTRACT`

Review kind: `design`

Referee: `codex-phy-topology-referee` (fresh v2.2 rereview; not the author,
integrator, future builder, built-rig referee, executor, or adjudicator)

Scientific candidate: `f43f388474fdef41df8937e5534887ddfac5aa90`

Scientific candidate tree: `f5bb116a0acf63335b0d71d1a9b94bb86e8a5cf7`

Branch observed: `codex/phy-nucleogenesis-audit`

The candidate was exact and clean before review. This report changes no
candidate, source, Lean, schema, catalog, preregistration, regression, claim,
packet, generated view, or receipt byte. It authorizes only the next design
rung described below. It is not a built-rig review or scientific verdict.

## 1. Bottom line

V2.2 closes both v2.1 FATALs and all four bounded punches. I found no new
contradiction, unreachable successor decision, false validation result, or
design-stage provenance break.

The persistent checker independently passes Draft 2020-12 meta-validation,
seven positive manifests, all fifteen named single-leaf invalid manifests, the
exact ordered M01--M12 mutation cohort, exact catalog target resolution, and
the explicit M07 target `A0-L1-PARALLEL`. Inspection of the checker confirms
that it only reads the schema, catalog, and negative-contract JSON, constructs
manifests in memory, and prints design status. It has no payload-write, Rust,
estimator, mutation-execution, or scientific-token path.

The old scars remain visible: the v1 combined-token/oriented-payload FATAL, the
v2.1 optional-smooth/unresolved-M07 FATAL, and v2.1 receipt
`999df0781b59`'s false 8/8 claim are preserved rather than reinterpreted.

This PASS establishes only eligibility for a separate content-addressed
builder. It proves no payload content, cross-count equality, independent-source
boundary, Rust conformance, estimator correctness, topology, continuum limit,
or physical interpretation.

## 2. Exact state, ancestry, and review cohort

### Pre-write state

Before opening the sole report writer lease, I ran the required read-only
control-plane checks:

- `git rev-parse HEAD^{commit}` returned
  `f43f388474fdef41df8937e5534887ddfac5aa90`.
- `git rev-parse HEAD^{tree}` returned
  `f5bb116a0acf63335b0d71d1a9b94bb86e8a5cf7`.
- `git status --porcelain=v2 --branch` showed the expected branch and no
  changed path.
- `./foundationctl check --strict` passed with 36 claims, 12 packets, 258
  events, 18 organs, and 188 Lean nodes.
- `./foundationctl status`, `next`, and `sessions` were read before any write.
  The two live leases were unrelated `LM-SEMANTIC-EAR-MOUTH` and
  `LM-WIRE-CONTENT-ADDRESS` work and did not overlap this report.

The only successful referee writer lease is
`20260718T044441Z-codex-phy-topology-referee-f8108daf`, scoped solely to this
report path.

No nested-agent output is used in this verdict. Temporary second-eyes tasks
were interrupted by campaign coordination before producing review evidence;
every finding and validation recorded here was independently reproduced in
this referee turn from actual bytes.

### Ancestry

The closed v2.1 FATAL handoff commit
`9edbbef817155e6fcbf84b4fb76143e7503ca163` is an ancestor of the scientific
candidate through exactly:

1. `e7da0108d99a6e07063272d6a64789e59bd5f83e` — versioned v2.2 repair bytes;
2. `bbed9bb65814187d740459154c4d9340588e7f42` — v2.2 receipts;
3. `82a2abc270ddf9ef66db9e17992adae40221b6ed` — author handoff;
4. `7b2d05fd55d77274c6685cb81f9db4faa6dd7d30` — deterministic program views; and
5. `f43f388474fdef41df8937e5534887ddfac5aa90` — integrator handoff.

I read both prior FATAL reports and their referee/handoff events. Their exact
report hashes remain:

- v1: `1de0a4cdb360534fdcf3a34da8ff554864242e6ed247e79598641b678a993b1b`;
- v2.1: `3a717e1d8a280d02178c3d80bb1ca421b79cdeeeeddb0402c35cbff2fce472a9`.

The v2.2 author and integrator handoffs are
`20260718T041751Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-handoff-a94cd0d60e22`
and
`20260718T042540Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-handoff-86c26147726e`.

### Binding receipt cohort

Every event introduction commit is an ancestor of the scientific candidate.
Every payload SHA-256 and byte count matches the current artifact. This review
binds exactly the requested current cohort:

| Artifact | Receipt | SHA-256 |
|---|---|---|
| topology source snapshot | `20260718T014800Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-d3d7d9f0b6bd` | `c51474f0e51ce9822240fc3f7e0b345e07ecfcffbec8f20b0d5232ea9d33e647` |
| frame source snapshot | `20260718T014932Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-1718c1de6259` | `b580058e8e159e3da8d19c439464ec06a1bf4e5cd45c4d2bfa7a46fb139f558c` |
| graph source snapshot | `20260718T014932Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-23e69bfc6720` | `1d1aa871868319da866f27c357b1c91256924bc2e904cf8bef2f0e9fa1f87b06` |
| source manifest | `20260718T015255Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-ef8190ef6589` | `a43aee12fee45d5b215c820e76dd0a1aa8e40010c2fece635f42cb432323758f` |
| retained Lean module | `20260718T024133Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-b538df84e228` | `fc6b8ec60610ef139e80e8b7e68396d4b70f3666d2a375a3cc52dc093a131934` |
| retained aggregator | `20260718T024134Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-57a2d2ee2987` | `06316b99e6fe61a3e2b0688f573f45caaca50ce2a1df519331134e7c23b44001` |
| retained registry | `20260718T025402Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-9d7709de37be` | `79636d9e4369e696c1dc9f0acc19abafee5491097e5651d8250a0afd4a88fd1b` |
| v2.2 parent observation | `20260718T040620Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-c558574ff99f` | `0c7d7817750b1af3a5eeae366ca2e92d4baa30b39704b9a991c73d746345df9f` |
| v2.2 negative contract | `20260718T040821Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-cebdc019a6a0` | `c5a331305b53030fd97450cc6a6a0045e05885058ab5afce8d9353b2df8df85e` |
| v2.2 schema | `20260718T041007Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-3f1e803eed52` | `4581e41fd8c43ee48b3b6dde7ea418552b3e710583dc69270dcf6ea0bf8b5f73` |
| v2.2 persistent checker | `20260718T041146Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-03a287076839` | `64cd0b2d56c9206f500ba02c66372280f9390a81e0eec6d4a691359ed8451f00` |
| v2.2 catalog | `20260718T041332Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-352e0711b443` | `d51ce5fda482cfb49150b920c7f3d28d1e13c1ba441e9091e011ea27b11c1312` |
| v2.2 preregistration | `20260718T041516Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-deefe65fce94` | `ee1a79a4a36a355339e033f8d191b46861663db59dda683a78d575d75c317408` |

The superseded v2/v2.1 schema, catalog, preregistration, and v2 negative
contract were read and hash-checked as history. They are not current freeze
receipts. The old v2 negative contract remains exactly
`d47e6b2d595f238a9e82ddd11b12358a886bd1b44478f9ba6b3c7432dd60b942`
and still contains the broken `A0-L1` target.

## 3. Persistent checker: source audit and independent replay

I read all 385 lines of
`PHY_TOPOLOGY_INSTRUMENT_SCHEMA_REGRESSIONS_V2_2_2026-07-18.py` before running
it. Its execution surface is bounded:

- imports are standard-library copy/hash/JSON/path helpers plus
  `Draft202012Validator`;
- the only filesystem inputs are the exact v2.2 schema, catalog, and negative
  contract adjacent to the checker;
- `artifact` and `source` create dictionary descriptions, not files;
- all manifests and mutations are in-memory dictionaries or deep copies;
- there is no file-open write mode, `write_*`, subprocess, Rust import,
  estimator, fixture generator, mutation runner, scientific token computation,
  or network operation; and
- the only side effect in `main` is four printed design-status lines.

I used this verified environment:

- working directory:
  `/Users/parzival/.codex/worktrees/35d0/foundation`
- executable:
  `/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/.venv/bin/python`
- Python `3.11.7`
- `jsonschema` `4.25.1`

The exact checker output was:

```text
schema-v2.2-draft-2020-12-meta-pass
schema-v2.2-7-positive-15-isolated-negative-tests-pass
negative-v2.2-m01-m12-exact-target-resolution-pass
design-only: no fixture materialization, Rust import, estimator, or science run
```

The worktree was clean both before and after. `check_schema` performs the
requested Draft 2020-12 meta-validation.

### Positive coverage

The checker validates these seven independently constructed baselines before
any mutation:

1. current bare identity;
2. current smooth periodic null with links and interval certificate;
3. current local pure gauge with links;
4. current cutoff adversary with scalar trace;
5. current `atan` branch adversary with scalar trace;
6. successor degree +1; and
7. successor nonconstant contractible-star degree zero with homotopy.

### Isolated negative coverage

Each invalid is a deep copy of one already-valid baseline with one leaf
deleted, nulled, or changed. All fifteen reject:

1. cross-track class;
2. missing source orientation;
3. weakened exact-null bound;
4. deleted smooth interval property;
5. current track carrying a successor token;
6. successor track carrying a current token;
7. wrong complex encoding;
8. wrong frame encoding;
9. null smooth gauge links;
10. null local-pure-gauge links;
11. missing cutoff scalar trace;
12. missing `atan` scalar trace;
13. null K0-STAR homotopy;
14. zero-byte data artifact; and
15. zero-count data artifact.

Because every baseline passes first and each negative differs at one leaf,
rejection cannot be inherited from an invalid baseline. The checker requires
rejection, not a particular diagnostic message; that is sufficient for these
structural design locks.

### Negative cohort and target resolution

The checker also verifies:

- its hard-coded v2.2 negative SHA equals the file hash;
- the catalog binds the exact schema and negative hashes;
- mutation IDs equal `[M01, ..., M12]` in that exact order;
- every `operation.fixture_id`, if present, is an exact member of the union of
  current and successor catalog `control_id` values;
- aliases are not consulted; and
- M07 equals `A0-L1-PARALLEL` exactly.

This is the machine closure missing from v2.1.

## 4. Closure adjudication

### V2.1 FATALs and punches

| Finding | V2.2 result | Exact closure |
|---|---|---|
| F1: deleting the smooth interval remained valid | **CLOSED** | The smooth class branch now has nested `required: [smooth_interval_certificate]` and constrains the present value to `intervalArtifact`; deletion rejects. |
| F2: M07 targeted nonexistent `A0-L1` | **CLOSED** | A new immutable negative contract names `A0-L1-PARALLEL`; the catalog contains exactly that control; aliases are forbidden; target resolution passes. |
| P1: class-specific auxiliaries nullable/optional | **CLOSED** | Local/smooth links are required and non-null; cutoff/branch scalar traces are required objects; K0-STAR homotopy is required and non-null. |
| P2: addressed artifacts could be empty | **CLOSED for normative manifests** | Generic data artifacts now require `bytes >= 1` and `count >= 1`; both isolated zero mutations reject. |
| P3: claim ledger stopped at v2 | **CLOSED** | Claim evidence and obligation list v2.1 FATAL plus all six current v2.2 artifacts; packet findings and next action agree. |
| P4: catalog said finite numbers were forbidden | **CLOSED** | Canonical JSON now says nonfinite numbers are forbidden. |

### Original v1 FATALs and P1--P6

| Finding | Current adjudication |
|---|---|
| F1 combined current/successor decision | **CLOSED.** Track A characterization/null results and Track B degree validity are disjoint. Successor validity does not depend on making the retained current meter pass its identity null. |
| F2 oriented objects not addressable | **CLOSED.** The successor payload requires typed, content-addressed complexes, orientations, map, subdivision, selected cell, certificate bundle/trace/result, and homotopy slot. |
| P1 smooth control absent | **CLOSED.** S0 has a frozen generator, scales, homotopy, interval policy, links, and now a structurally mandatory certificate. |
| P2 pure-gauge proof stopped at one duplicated pair | **CLOSED at ideal-real design scope.** The unchanged receipted module composes independent outgoing links, four entries, six pairs, a site value, and a finite total. |
| P3 no cutoff or branch adversaries | **CLOSED.** Both-sign below/at/above cutoff words and an `atan`/`atan2` quadrant discriminator are frozen with mandatory scalar traces. |
| P4 numeric/evaluation policy permissive | **CLOSED at manifest-design scope.** Track-specific exact policies, ordered artifacts, and property-specific encodings are structural and regression-tested. |
| P5 default negatives prose-only | **CLOSED at design scope.** The content-addressed M01--M12 contract is required, ordered, no-skip, and exact-target checked. Actual mutation bytes and execution remain future work. |
| P6 compile/registry provenance | **CLOSED at retained design scope.** Exact prior compile/aggregator/registry receipts are ancestral and unchanged; registry cardinality/name are verified below. |

The v2 self-audit's cross-track-token and property-encoding holes remain closed.
The current schema accepts Track A's disjoint token set and Track B's disjoint
valid/invalid token set. The checker supplies a schema-valid successor-valid
baseline; `TOPOLOGY_INSTRUMENT_INVALID` is independently present in the same
Track B enum and decision rule. There is no legacy/current conjunction in the
successor decision, so both successor outcomes are mechanically reachable.

The retained current expression is expected to be characterization-conformant
and scientific-null-invalid on identity. That negative scientific result is an
intended Track A outcome, not a blockage of Track B.

## 5. What JSON Schema proves—and what it does not

The PASS applies to the manifest language and frozen design relations. JSON
Schema proves required presence, non-null branches, types, enums, encodings,
positive declared counts, track/class restrictions, numeric-policy constants,
and the exact-degree constants encoded in its branches.

It does not read payloads or prove that:

- a path resolves safely and its bytes match its declared SHA/count/encoding;
- fixture IDs equal the canonical hash preimage;
- a manifest's `control_id`, class, scale, and concrete bytes reproduce the
  normative catalog entry;
- graph arrays satisfy cross-count, range, reverse-link, or multiplicity rules;
- certificate bundle hashes equal the explicit complex/map/orientation fields;
- an independent certificate implementation has the promised no-import
  dependency boundary;
- Rust and the independent reference agree operation by operation;
- M01--M12 mutation bytes exist or trigger their expected first-false
  predicates; or
- the oriented estimator returns the independently certified degrees.

The preregistration and catalog explicitly defer these to content-addressed
builder materialization and built-rig preflight/review. They are next-rung
obligations, not evidence smuggled into this PASS.

## 6. Lean and generated state, without recompilation

Recovery coordination prohibited Lake, Lean compilation, and full CI. I ran
none of them.

I read the unchanged module and aggregator and verified their current hashes
against ancestral receipts:

- `TopologyInstrument.lean`:
  `fc6b8ec60610ef139e80e8b7e68396d4b70f3666d2a375a3cc52dc093a131934`;
- `Foundation.lean`:
  `06316b99e6fe61a3e2b0688f573f45caaca50ce2a1df519331134e7c23b44001`.

Receipts `b538df84e228` and `57a2d2ee2987` preserve the prior direct and
aggregator passes. This review verifies byte identity and ancestry, not a new
compile.

The registry remains exactly
`79636d9e4369e696c1dc9f0acc19abafee5491097e5651d8250a0afd4a88fd1b`,
with declared and actual cardinality 188. Its only topology declaration is:

`Foundation.Rung2.TopologyInstrument.identityTotalRef_diamond_contract`

The pure-gauge declarations remain compiled-module evidence and are not
misrepresented as registered nodes.

Committed program status and graph contain 36 claims, 12 packets, 257 events,
18 organs, and 188 Lean nodes. Live strict state at the scientific candidate
has 258 events. The one-event difference is the expected immutable snapshot
lag: views were rendered through the author handoff before the integrator
recorded its own handoff. The claim frontier and generated views name v2.2.

## 7. Source custody and later moving-parent observation

The v2.2 observation captured the parent at 2026-07-18T03:54:22Z with:

- HEAD `50ddf16b97086579e07b71baa79c84bb62da6d52`;
- tree `849822f45b608a081d7b056407f6c2ea049c2581`;
- global status SHA-256
  `fe3151556f39d0aea29e0030812fbff54dae7bbc23a8b91d4f51e4601ffd68ee`;
- 83 entries: 17 tracked and 66 untracked; and
- empty scoped commit/worktree diffs for topology, frame, and graph.

At 2026-07-18T04:38:39Z I independently observed the same HEAD and tree but a
later global dirty state:

- status SHA-256
  `490fd96fad96f0f140ebfa323d719929f582b1a22204f8d08588f28321daef96`;
- 89 entries: 18 tracked and 71 untracked.

That movement is reported as a later observation, not written into the
immutable capture. The original audited head remains an ancestor. Scoped
status and the scoped commit diff from `bb6aa289` are still empty. Current
parent bytes independently match the Foundation snapshots:

| Source | Current blob | SHA-256 | Bytes | `cmp` |
|---|---|---|---:|---|
| `topology.rs` | `92ae60f1b8d492300a23e57ebe79c1696778e46a` | `c51474f0e51ce9822240fc3f7e0b345e07ecfcffbec8f20b0d5232ea9d33e647` | 17672 | PASS |
| `frame.rs` | `7179dc17be53e4fbe974747e3d0d7b436b4c85f5` | `b580058e8e159e3da8d19c439464ec06a1bf4e5cd45c4d2bfa7a46fb139f558c` | 23635 | PASS |
| `graph.rs` | `2f2f3010a0837edf1df23d2ded9bb70e7f7ab739` | `1d1aa871868319da866f27c357b1c91256924bc2e904cf8bef2f0e9fa1f87b06` | 9087 | PASS |

The parent was untouched.

## 8. Nonblocking observations

Two version labels retain old wording:

- the v2.2 schema's descriptive text and `x_status` still say “v2.1”; and
- the catalog materialization list says “the v2 negative contract.”

These are editorial scars, not ambiguous bindings. The schema `$id`, title,
`schema_version`, lineage block, and negative-contract constant all identify
v2.2. The catalog and preregistration bind the exact v2.2 negative SHA
`c5a331...`, explicitly preserve the broken v2 hash as superseded history, and
forbid aliases. An exact builder can select only the current hash. Future
housekeeping should avoid copying these labels forward, but they do not require
a punch-closure receipt and do not weaken this PASS.

The regression exemplars use pattern-valid placeholder fixture IDs and payload
hashes because they test schema structure in memory. Canonical fixture identity
and payload content are explicitly deferred to built preflight; the checker
does not claim otherwise.

## 9. Explicitly not run or proved

This rereview did not run Lake, Lean compilation, full CI, a Rust build/import,
fixture or certificate materialization, M01--M12 mutations, an estimator, a
simulation, calibration, execution manifest, scientific verdict, or downstream
physics work. It created no payload. It did not modify the parent.

No result here establishes a Skyrmion, particle, electron, proton, mass, force,
atom, nucleus, nucleogenesis process, continuum theorem, law of nature, or
physical realization.

## 10. Decision and next falsifiable rung

The exact v2.2 scientific candidate receives **PASS** at the design gate, with
no punch-closure condition.

The next legal rung is a separate builder candidate containing exact
content-addressed generator, current reference, successor estimator,
independent certificate source, materialized control/scale/variant payloads,
and all M01--M12 mutation bytes. It must implement the catalog/preflight
relations listed in section 5 and remain execution-forbidden.

That candidate requires a fresh built-rig referee. Only a built-rig PASS may
authorize a separately frozen execution manifest and distinct executor. The
design has earned a workshop key, not a crown and not a launch code.
