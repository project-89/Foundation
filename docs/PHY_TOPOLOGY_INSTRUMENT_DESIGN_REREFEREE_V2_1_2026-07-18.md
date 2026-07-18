# PHY topology-instrument contract v2.1 — adversarial design rereferee

Verdict: **FATAL**

Packet: `PHY-TOPOLOGY-INSTRUMENT-CONTRACT`

Review kind: `design`

Referee: `codex-phy-topology-referee` (fresh rereview actor; not the author,
integrator, future builder, executor, or adjudicator)

Reviewed candidate: `d1896c098ed0893bfc9472f9e72d5a850abc4950`

Reviewed tree: `d909513970125f74d4e453c3adeae44a94c210a9`

Branch observed: `codex/phy-nucleogenesis-audit`

The candidate worktree was exact and clean before review. This report does not
repair or reinterpret any candidate, source, Lean, schema, catalog,
preregistration, packet, claim, generated view, or receipt byte. No Rust build,
fixture materialization, mutation, rig, simulation, calibration, verdict, or
scientific execution was run.

## 1. Bottom line

V2.1 closes the original unreachable-token defect and most of the original
scientific-payload defect. It also closes the two holes found by the author's
pre-rereview self-audit: track-specific token enums are disjoint and artifact
properties now carry property-specific encodings.

It nevertheless cannot authorize a builder. Two independent defects are each
fatal to the immutable design:

1. The schema accepts a `smooth-trivial-null` current fixture after its required
   `smooth_interval_certificate` property is deleted. The advertised planted
   schema suite therefore passes only seven of eight invalid cases, contrary to
   receipt `999df0781b59` and the author handoff.
2. Mandatory negative mutation M07 targets fixture ID `A0-L1`, which does not
   exist in the normative v2.1 catalog. The catalog calls the control
   `A0-L1-PARALLEL`. Because the complete M01--M12 cohort is required and skips
   are forbidden, M07 cannot be materialized from the frozen bytes without an
   unreviewed alias or a versioned repair.

This is a design-eligibility verdict only. There is still no built instrument
and no scientific result to adjudicate.

## 2. Exact state and review cohort

### Candidate and pre-write Foundation state

Before opening the sole report-only writer session, I ran the required exact
state and read-only control-plane checks:

- `git rev-parse HEAD^{commit}` returned
  `d1896c098ed0893bfc9472f9e72d5a850abc4950`.
- `git rev-parse HEAD^{tree}` returned
  `d909513970125f74d4e453c3adeae44a94c210a9`.
- `git status --short --branch` showed the expected branch and no changed path.
- `./foundationctl check --strict` passed with 36 claims, 12 packets, 248
  durable events, 18 organs, and 188 Lean nodes.
- `./foundationctl status`, `./foundationctl next`, and
  `./foundationctl sessions` were read. The only pre-existing lease then was
  the unrelated `LM-WIRE-CONTENT-ADDRESS` author lease. It did not overlap this
  report path.

The sole successful rereferee writer lease was
`20260718T033832Z-codex-phy-topology-referee-d8161e7c`, scoped only to this
report. A later duplicate start attempt created no lease and was rejected by
the one-writer guard.

The v1 reviewed candidate
`659e316eab03240fc385494b1159c600fb8cc235` is an ancestor of the v2.1
candidate. I read the complete ancestry through the v1 report/event/handoff,
v2 repair/receipts/integration, v2 immutability self-audit, v2.1 amendment and
receipts, generated-view refresh, and final integrator handoff. The salient
handoffs are:

- v1 author: `20260718T015409Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-handoff-cc267830e243`
- v1 FATAL referee: `20260718T021556Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-handoff-1dc13ed5ece2`
- v2 author: `20260718T024321Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-handoff-08d19d87c1e4`
- v2 integrator: `20260718T025857Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-handoff-d8256074667a`
- v2 immutability self-audit: `20260718T030417Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-handoff-96218e8d6705`
- v2.1 author: `20260718T031245Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-handoff-40f9c6a65485`
- v2.1 integrator: `20260718T031813Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-handoff-e044ed08667a`

### Binding receipt cohort

Each receipt event commit is an ancestor of the candidate. Each current
artifact hash independently matches its receipt payload. This rereview binds
exactly the requested current cohort:

| Artifact | Receipt event | SHA-256 |
|---|---|---|
| topology source snapshot | `20260718T014800Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-d3d7d9f0b6bd` | `c51474f0e51ce9822240fc3f7e0b345e07ecfcffbec8f20b0d5232ea9d33e647` |
| frame source snapshot | `20260718T014932Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-1718c1de6259` | `b580058e8e159e3da8d19c439464ec06a1bf4e5cd45c4d2bfa7a46fb139f558c` |
| graph source snapshot | `20260718T014932Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-23e69bfc6720` | `1d1aa871868319da866f27c357b1c91256924bc2e904cf8bef2f0e9fa1f87b06` |
| corrected source manifest | `20260718T015255Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-ef8190ef6589` | `a43aee12fee45d5b215c820e76dd0a1aa8e40010c2fece635f42cb432323758f` |
| Lean module v2 | `20260718T024133Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-b538df84e228` | `fc6b8ec60610ef139e80e8b7e68396d4b70f3666d2a375a3cc52dc093a131934` |
| Lean aggregator | `20260718T024134Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-57a2d2ee2987` | `06316b99e6fe61a3e2b0688f573f45caaca50ce2a1df519331134e7c23b44001` |
| unchanged negative contract v2 | `20260718T024133Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-4abecabd9be7` | `d47e6b2d595f238a9e82ddd11b12358a886bd1b44478f9ba6b3c7432dd60b942` |
| generated registry | `20260718T025402Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-9d7709de37be` | `79636d9e4369e696c1dc9f0acc19abafee5491097e5651d8250a0afd4a88fd1b` |
| fixture schema v2.1 | `20260718T031129Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-999df0781b59` | `963ca863095ce2087b609549fd8ab35deba4ea1fa13ff8e0ff048f9bb3692fc9` |
| fixture catalog v2.1 | `20260718T031129Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-607406be4f48` | `93593186737d629880cdaa56cdf607b8578d15c32514bab337e6c010274476e1` |
| preregistration v2.1 | `20260718T031129Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-961708b73994` | `4a9f15f9c831e74e4799142f7eadcb34c73861dff39e0a7058669d2217edba1a` |

The superseded v2 schema, catalog, and preregistration were read as immutable
history, with SHA-256 values
`b4c353417ab99e2e2d7737cdb7fbd7e87bca1dcecd07d506253e725e7cd1bbe1`,
`313bbf64eb8a9a11951dcf6592980f28e8c96baa5da3de065462119f7c11a144`,
and `08ff031095080b0298bc561882a9e9f0c98d031c1915985b7a1a037fbd9bddf0`.
They are deliberately not in the binding cohort.

## 3. Independent schema replay

I used Python 3.11.7 and `jsonschema` 4.25.1 from the parent's pinned `.venv`,
with the candidate worktree as the working directory. No fixture file was
created: all test instances were isolated in memory from minimal otherwise
valid current- and successor-track manifests.

`Draft202012Validator.check_schema(schema)` passed. Both positive controls also
passed:

| Case | Expected | Observed |
|---|---|---|
| otherwise-valid current-track manifest | valid | valid |
| otherwise-valid successor-track manifest | valid | valid |

The eight planted invalid cases produced:

| Invalid mutation | Expected | Observed |
|---|---|---|
| cross-track fixture class | rejected | rejected |
| missing oriented source orientation | rejected | rejected |
| weakened exact-null policy | rejected | rejected |
| delete `current_payload.smooth_interval_certificate` from `smooth-trivial-null` | rejected | **valid** |
| current track carrying successor token | rejected | rejected |
| successor track carrying current token | rejected | rejected |
| source complex carrying the wrong property encoding | rejected | rejected |
| current frame artifact carrying the wrong property encoding | rejected | rejected |

Meta-validation is therefore PASS, positive acceptance is 2/2, and invalid
rejection is **7/8**, not 8/8.

### F1 — smooth certificate absence is schema-valid

The mechanism is direct. `$defs.currentPayload.required` names 14 properties
but omits both optional auxiliaries, including
`smooth_interval_certificate`. The `smooth-trivial-null` conditional constrains
the property to `intervalArtifact` when present, but its nested
`current_payload` schema contains no `required` array. JSON Schema does not make
a property mandatory merely because `properties` describes it.

The catalog and preregistration say the S0 control has an explicit homotopy and
an independently frozen outward interval certificate, and the Track A
decision rule requires the interval to contain zero. A schema-valid manifest
can omit the only addressed interval certificate while still naming itself
`smooth-trivial-null` and claiming the certified-interval criterion. The
scientific null is therefore not sealed by the frozen machine contract.

Receipt `999df0781b59` says the missing-smooth planted invalid case passed. The
v2.1 author handoff repeats that all eight invalid cases passed. Independent
replay falsifies that validation assertion. This is a receipt-integrity defect
in addition to the schema defect; it is not cured by the prose preflight.

Required closure: create a new immutable schema version whose smooth-class
branch structurally requires a non-null interval artifact, and replay deletion
of the property (not merely replacement by `null`) as the planted negative.
Receipt the actual command and outcomes.

### F2 — mandatory M07 addresses no catalog control

The unchanged negative contract defines M07 as:

`{"kind":"deduplicate-parallel-destinations","fixture_id":"A0-L1"}`

The normative v2.1 catalog has no `A0-L1` control. Its raw-multiplicity
adversary is `A0-L1-PARALLEL`. The preregistration requires the complete
content-addressed M01--M12 default cohort and forbids a reviewed run that skips
or silently rewrites a mutation.

Thus an exact builder cannot select M07's target from the frozen catalog. It
must either fail materialization, invent an undocumented alias, or change a
receipted artifact. All three defeat the point of immutable preregistration.
The negative suite's raw-edge lockpick is lying beside the door with the wrong
key label.

Required closure: version the negative contract and bind the exact normative
control ID (or version both catalog and contract around one explicit alias
rule), then receipt and rereview the complete cohort. Do not overwrite the v2
negative contract.

Either F1 or F2 independently requires FATAL.

## 4. Closure of the v1 FATAL and punches

| Prior finding | V2.1 adjudication | Evidence and residue |
|---|---|---|
| F1 combined current/successor predicate made `TOPOLOGY_INSTRUMENT_VALID` unreachable | **CLOSED** | Track A characterization/null results and Track B degree validity are separate. Track B validity no longer depends on making the frozen current expression zero. Both Track B branches are mechanically reachable. |
| F2 oriented experiment was not structurally addressable | **CLOSED for the original defect** | `orientedPayload` requires explicit source/target complexes, orientations, simplicial map, subdivision transport, selected cell, certificate input/trace/result, and a homotopy slot, all property-typed and content-addressed. Empty-cardinality and class-specific looseness remain additional punches below. |
| P1 smooth-trivial control absent | **PARTIAL / OPEN by F1** | S0 now has a concrete construction, scales, homotopy, and interval criterion, but the schema still permits its interval certificate to disappear. |
| P2 pure-gauge Lean proof stopped at a duplicated pair | **CLOSED at ideal-real design scope** | The v2 module proves two independently chosen outgoing links, four raw entries, all six pairs, a site value, and finite total equality. It remains intentionally a theorem about the stated real model, not Rust conformance. |
| P3 no cutoff/branch adversaries | **CLOSED at design scope** | The catalog freezes below/at/above binary32 cutoff words for both signs and an `atan` versus `atan2` quadrant discriminator. No execution has occurred. |
| P4 numeric/evaluation policy prose-permissive | **SUBSTANTIALLY CLOSED** | Track-specific exact/bitwise policies and structured ordered artifacts are present; property-specific encodings reject the tested substitution. Cutoff/branch `scalar_trace_case` is still not class-required. |
| P5 default negative suite was prose only | **OPEN / FATAL by F2** | M01--M12 are hashed and no-skip in prose, but M07 cannot resolve its frozen target. |
| P6 compile/generated provenance incomplete | **CLOSED for registry integration; ledger residue** | Direct and aggregator compilation pass in a pinned environment, registry has 188 nodes, and only the identity theorem is registered. The generated-view one-event lag is expected. The claim record remains stale at v2. |
| self-audit: cross-track expected tokens | **CLOSED** | Current and successor token enums are disjoint; both planted cross-track token cases reject. |
| self-audit: property/encoding substitution | **CLOSED for the addressed fields** | Complex and frame properties reject the planted wrong encodings. |

## 5. Additional blocking punches

These punches are not needed to reach FATAL, but they must not be smuggled
through a later built-candidate review as harmless prose.

### P1 — class-specific payload relations remain loose

`gauge_links` is required but nullable for every current payload, including
`local-pure-gauge-null` and `smooth-trivial-null`. `scalar_trace_case` is
optional for cutoff and branch adversaries. `smooth_homotopy_certificate` is a
required property on every successor payload but may be null, including the
nonconstant K0-STAR control whose catalog specifically requires a contraction
certificate. These catalog semantics are not expressed by class-discriminated
schema branches.

The later rig may enforce normative catalog/preflight relations, but a design
that advertises structural sealing should encode the relations it can encode.
The clean closure is a class-discriminated `oneOf` or equivalent required-field
matrix, with planted deletion/null cases for every mandatory auxiliary.

### P2 — addressed scientific artifacts may be empty by schema alone

The generic `dataArtifact` permits `bytes = 0` and `count = 0`. That is
appropriate for some traces, but the same unrestricted base is used for source
and target complexes, orientations, maps, selected cells, and certificate
results that cannot all be empty in the frozen controls. Cardinality relations
live only in prose preflight. Add property/class-specific positive minima and
cross-count checks where JSON Schema can express them; freeze the remainder in
an executable preflight contract.

### P3 — the claim ledger does not bind the reviewed version

The packet correctly lists v2.1 schema/catalog/preregistration and asks for the
v2.1 rereview. The claim evidence array stops at the v2 schema/catalog/
preregistration, and its `next_obligation` asks for rereview of the “exact v2
artifact.” This does not alter the bytes reviewed here, but the claim is not a
current machine-addressable evidence ledger. A later version must update the
claim without laundering this FATAL as evidence of design PASS.

### P4 — one canonical-encoding sentence is self-contradictory

The catalog says “finite numbers forbidden” while the catalog itself uses JSON
integers and the intended prohibition is evidently nonfinite numbers. The
schema separately forbids NaN/infinity through JSON and hex-word conventions,
so this is not a fatal ambiguity, but the sentence should say “nonfinite.”

## 6. Lean and registry verification

I first confirmed no Lean or Lake process from another user was active. The
primary pinned environment was:

- working directory:
  `/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/foundation`
- primary Foundation HEAD:
  `70f63289020e57a6466ec09987dcd1fe4c45aa47`
- toolchain: `leanprover/lean4:v4.31.0-rc1`
- mathlib: `d568c8c09630de097a046763c17b9ea99f95f950`
- root candidate:
  `/Users/parzival/.codex/worktrees/35d0/foundation`
- primary `LEAN_PATH`: the Lake-emitted paths for Cli, batteries, Qq, aesop,
  proofwidgets, importGraph, LeanSearchClient, plausible, mathlib, the primary
  Foundation build, and the pinned Lean library, in that order.

Direct compilation from that working directory with
`lake env lean <exact-candidate-TopologyInstrument.lean>` passed. Every printed
axiom report used only `propext`, `Classical.choice`, and `Quot.sound`.

For the aggregator check, a first direct-root attempt failed Lean's module-root
restriction, and a first temporary overlay lacked the primary
`Foundation.Meta.olean`. The successful replay copied the primary compiled
`Foundation` olean tree to temporary overlay
`/tmp/phy-topology-v21-lean.8UMuy8`, overwrote the topology olean by compiling
the exact candidate module, and used
`LEAN_PATH=/tmp/phy-topology-v21-lean.8UMuy8:<primary-lake-LEAN_PATH>` to compile
the exact candidate `Foundation.lean`. It passed. The temporary overlay was
removed. These setup failures are machinery diagnostics, not theorem failures.

The generated registry hash is
`79636d9e4369e696c1dc9f0acc19abafee5491097e5651d8250a0afd4a88fd1b`.
Its declared and actual node counts are both 188. Exactly one registered
declaration contains `TopologyInstrument`:

`Foundation.Rung2.TopologyInstrument.identityTotalRef_diamond_contract`

The pure-gauge declarations are compiled module evidence and are not falsely
represented as registry nodes. `Foundation.lean` imports the module.

The committed program status and graph represent 247 events; live strict state
at the candidate has 248. This is the expected immutable-snapshot lag of
exactly one event: the integrator rendered through the author handoff and then
recorded its own post-snapshot handoff. It is not evidence of view tampering.

## 7. Parent/source custody

The corrected source manifest preserves audited capture
`bb6aa28959148f6a24e6b17399af6a6b9eaffea0` and import observation
`bb966df05ba27dfc02e1f535262cf9699f8a1eb9`. Their scoped blobs and Foundation
snapshots remain exact.

At 2026-07-18T03:37:23Z I independently observed the moving parent at:

- HEAD `50ddf16b97086579e07b71baa79c84bb62da6d52`
- tree `849822f45b608a081d7b056407f6c2ea049c2581`
- global `git status --porcelain=v1 -z` SHA-256
  `7f5252fa00e5cf4cc057fbc0f8ebee83c6cbbae37e3a98f74f2bfecd58de7fc0`
- 82 global status entries: 17 tracked and 65 untracked

The global dirty digest had changed during the rereview, which is why custody
must ride scoped immutable bytes instead of the palace's moving carpet. The
current HEAD descends from `bb966df0` by one unrelated commit. The scoped Git
diff from `bb966df0` and scoped worktree status are empty for the three source
files. Current parent blobs, SHA-256 values, byte counts, and live-to-snapshot
`cmp` results are:

| Source | Blob | SHA-256 | Bytes | Snapshot comparison |
|---|---|---|---:|---|
| `topology.rs` | `92ae60f1b8d492300a23e57ebe79c1696778e46a` | `c51474f0e51ce9822240fc3f7e0b345e07ecfcffbec8f20b0d5232ea9d33e647` | 17672 | PASS |
| `frame.rs` | `7179dc17be53e4fbe974747e3d0d7b436b4c85f5` | `b580058e8e159e3da8d19c439464ec06a1bf4e5cd45c4d2bfa7a46fb139f558c` | 23635 | PASS |
| `graph.rs` | `2f2f3010a0837edf1df23d2ded9bb70e7f7ab739` | `1d1aa871868319da866f27c357b1c91256924bc2e904cf8bef2f0e9fa1f87b06` | 9087 | PASS |

The parent was not modified.

## 8. What the design gets right

- Track A and Track B are separate instruments with separate evidence and
  tokens. Neither borrows the other's validity.
- The current meter's extensive negative identity floor remains disclosed and
  is not renamed topology or a finite-size correction.
- The oriented controls now address complexes, orientations, maps,
  subdivisions, selected cells, traces, results, and source independence.
- The catalog freezes exact degree 0, +1, -1, and additive +2 examples at
  levels 0, 1, and 2, including a nonconstant contractible degree-zero map.
- Current-meter controls expose raw versus deduplicated multiplicity,
  binary32 evaluation order, all six degree-four pairs, cutoff words for both
  signs, and the `atan`/`atan2` branch distinction.
- The pure-gauge convention and its finite ideal-real composition are coherent
  for the stated left action.
- Source, author/referee, builder/reviewer, executor/adjudicator, and
  current/successor boundaries are stated without borrowing physical meaning.
- No current Rust expression, Lean theorem, or design token is promoted to a
  particle, baryon, fermion, force, mass, nucleus, nature, or continuum theorem.

These are real repairs. They do not erase the two broken machine edges above.

## 9. Decision and next falsifiable rung

The exact candidate is **FATAL** and remains blocked at the design gate. Do not
build the Rust rig, materialize fixtures, run mutations, create an execution
manifest, execute a simulation, adjudicate scientific validity, or open any
downstream electron, proton, force, atomic, nuclear, nucleogenesis, genesis, or
large-scale packet from this design.

The next lawful rung is a new immutable version that:

1. makes the smooth interval certificate structurally required and non-null for
   `smooth-trivial-null`, with a planted property-deletion regression;
2. versions the negative contract so M07 names the exact catalog control and
   the all-twelve cohort is mechanically resolvable;
3. tightens the class-specific payload/cardinality relations described in P1
   and P2, or freezes an executable content-addressed preflight that proves
   them before target invocation;
4. updates the claim evidence/obligation to the new exact version while
   preserving v1 and v2.1 FATAL history; and
5. receipts the exact repaired cohort with truthful validation outputs and
   obtains another fresh FATAL-capable design review.

Only a later design PASS may authorize a separate builder. The heap has yielded
two useful teeth; neither may be polished into a permission slip.
