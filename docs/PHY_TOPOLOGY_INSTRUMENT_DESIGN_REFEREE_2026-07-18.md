# PHY topology-instrument contract — adversarial design referee

Verdict: **FATAL**

Packet: `PHY-TOPOLOGY-INSTRUMENT-CONTRACT`

Review kind: `design`

Referee: `codex-phy-topology-referee` (fresh actor; not the design author)

Reviewed candidate: `659e316eab03240fc385494b1159c600fb8cc235`

Reviewed tree: `8ab75a561ec00324da497aebff47ce208619810e`

Branch observed: `codex/phy-nucleogenesis-audit`

The candidate worktree was clean at the start of review. This report does not
repair or reinterpret the candidate. No Rust build, fixture materialization,
rig, negative suite, simulation, calibration, or scientific execution was run.

## 1. Exact review cohort

I reviewed the exact candidate files and the following current receipts. The
older manifest and preregistration receipts ending in `ff6bba8a373a` and
`5e33ab2a3543` were read as history but are deliberately not in the binding
cohort because corrected receipts supersede their content for this review.

| Artifact | Current receipt |
|---|---|
| topology source import | `20260718T014800Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-d3d7d9f0b6bd` |
| frame source import | `20260718T014932Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-1718c1de6259` |
| graph source import | `20260718T014932Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-23e69bfc6720` |
| Lean direct compile | `20260718T014932Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-65e9c442b068` |
| fixture schema | `20260718T014932Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-5ee95f2870ed` |
| corrected source manifest | `20260718T015255Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-ef8190ef6589` |
| corrected preregistration | `20260718T015255Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-0c65a688546c` |

The author handoff
`20260718T015409Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-handoff-cc267830e243`
was also read in full.

## 2. Read-only verification

### Foundation state

- `git HEAD` was exactly the reviewed candidate; `git status --porcelain=v2`
  was empty.
- `./foundationctl check --strict` passed at the candidate with
  `36 claims, 12 packets, 229 events, 18 organs, 187 Lean nodes`.
- `./foundationctl status`, `next`, and `sessions` were run before any write.
  The only pre-existing writer lease was for `OPS-CONTROL-PLANE` on unrelated
  paths.
- `generated/registry.yaml` reports 187 nodes but contains no
  `TopologyInstrument` declaration. The claim correctly leaves
  `formalization.lean_decls` empty and says registry integration is deferred.
  `generated/program_status.md`, however, is stale at 26 claims, 9 packets and
  142 events and does not show this packet, while the live strict graph reports
  36/12/229.

### Parent custody and exact bytes

Both recorded parent observations exist and form one ancestry:

| Observation | Commit | Tree |
|---|---|---|
| audited capture | `bb6aa28959148f6a24e6b17399af6a6b9eaffea0` | `ce86a30add8716ef78d1f6acaa1eb8b8e5f3c640` |
| import observation/current parent HEAD | `bb966df05ba27dfc02e1f535262cf9699f8a1eb9` | `37bfc4af1647ae83db46cd0110815cbe3451babb` |

`bb6aa289` is an ancestor of `bb966df0` through exactly `3864e8bb` and
`bb966df0`. A scoped Git diff between the observations is empty for the three
source files, and the current scoped parent worktree status is clean. The
current global status reproduces the corrected manifest exactly:
SHA-256 `a4ef64282cb0ad8bbd32a0c6f05e65450679b073178c4800128c85766d499161`,
84 entries, 17 tracked changes and 67 untracked entries.

| Source | Blob at both heads | Bytes | Worktree/Foundation SHA-256 |
|---|---|---:|---|
| `lattice_engine/src/topology.rs` | `92ae60f1b8d492300a23e57ebe79c1696778e46a` | 17672 | `c51474f0e51ce9822240fc3f7e0b345e07ecfcffbec8f20b0d5232ea9d33e647` |
| `lattice_engine/src/frame.rs` | `7179dc17be53e4fbe974747e3d0d7b436b4c85f5` | 23635 | `b580058e8e159e3da8d19c439464ec06a1bf4e5cd45c4d2bfa7a46fb139f558c` |
| `lattice_engine/src/graph.rs` | `2f2f3010a0837edf1df23d2ded9bb70e7f7ab739` | 9087 | `1d1aa871868319da866f27c357b1c91256924bc2e904cf8bef2f0e9fa1f87b06` |

Byte-for-byte `cmp` between each live parent file and its Foundation snapshot
passed. The semantic source closure is adequate for static inspection of the
three named charge functions: the target paths use the three matrix operations,
`SparseGraph` fields, and `build_site_neighbors`, all present in the snapshots.
A reproducible full-crate build is correctly excluded and remains open.

### Lean

The exact candidate module has SHA-256
`7044bbdceb5c68ee63986e68c60239be0dec9d948c018771a71c15c8fc6d1614`.
Running the recorded command from the candidate worktree failed because that
worktree has no compiled `Mathlib.olean`; the receipt does not record its
working directory. Running the same command from the pinned primary Foundation
environment (Lean `v4.31.0-rc1`, mathlib
`d568c8c09630de097a046763c17b9ea99f95f950`) passed. Every printed theorem used
only `propext`, `Classical.choice`, and `Quot.sound`.

This confirms only the ideal-real definitions in the file. It does not refine
Rust `f32`, `atan`, the denominator cutoff, evaluation order, raw adjacency, or
homotopy degree. The module itself states that boundary correctly.

## 3. Fatal findings

### F1 — `TOPOLOGY_INSTRUMENT_VALID` is mechanically unreachable

Preregistration section 8 permits `TOPOLOGY_INSTRUMENT_VALID` only if **all
current** constant/gauge nulls are exact zero **and** a future oriented-degree
candidate passes K0/K1/K-1/KADD. But the same preregistration and the compiled
Lean theorem freeze that the current identity null is strictly nonzero for
every positive declared size. Therefore no unchanged implementation of this
design can emit the valid token. A perfect successor is still forced to
`TOPOLOGY_INSTRUMENT_INVALID` by the intentionally retained current meter.

This is not merely an expected negative. It conflates two different objects
(current-meter characterization and successor validation) into one conjunction
whose positive branch is impossible. It violates the repository's both-way
token rule and repeats the pre-doomed-instrument failure mode. The design cannot
authorize a builder while its headline decision rule cannot lose in both
directions.

Required closure: version the design and give the current characterization and
the successor instrument separate predicates/tokens. A current conformance
token may coexist with a current scientific-invalid token; a successor-valid
token must not depend on making the frozen current expression return zero.

### F2 — the fixture schema cannot seal the oriented-degree experiment it requires

The schema carries only a bare `oriented_cells_sha256`, with no required path,
byte count, count, encoding, incidence data, or orientation convention. It has
no required source complex, target complex, simplicial vertex map, target
tetrahedron, subdivision transport map, or source/target orientation payload.
Likewise `independent_degree.certificate_sha256` has no path, byte count, or
required payload relation. `payloads[].role` is an unconstrained string, so a
schema-valid fixture may omit every one of those scientific objects while
claiming an independent degree.

The schema also does not condition `fixture_class` on `instrument_track` or
enforce the prose relations among `scientific_null`, oriented cells and
`independent_degree`. For example, it permits a current-Rust record labelled as
a known-degree fixture and an oriented candidate with no independently bound
map/certificate semantics. The `x_preflight_invariants` prose is not JSON
Schema validation.

Consequently K0, K1, K-1, KADD, M03, and M10 are not canonically representable
or independently replayable under the frozen schema. The mathematical examples
are plausible only after orientation conventions are supplied: constant 0,
identity +1, an odd target transposition -1, and a disjoint-chain sum +2. But a
hash with no addressed bytes cannot establish that the materialized complex,
map, or signed-preimage certificate is the object described in prose.

Required closure: version the schema; add explicit required, content-addressed
source-complex, target-complex, map, oriented-cell, subdivision, and certificate
artifacts with path/hash/bytes/count/encoding; impose track/class-dependent
`if/then` or `oneOf` constraints; and bind the certificate implementation and
its independence boundary separately from the candidate estimator and fixture
generator.

Either F1 or F2 is sufficient for FATAL.

## 4. Additional blocking punches

### P1 — the required smooth-trivial control is not frozen

The packet success criteria require smooth trivial controls. The schema merely
lists `smooth-trivial-null` as an enum value; the preregistration names no such
construction, scales, expected local pattern, or independent triviality
certificate. An enum is not a fixture. `N3-PG` also omits an explicit graph/size
schedule. Freeze actual controls before rereview.

### P2 — the pure-gauge Lean claim stops at one duplicated pair

The convention itself is coherent: with left-acting site frames,
`V_ij = R_i R_j^T` makes `R_i^T V_ij R_j = I`, and reverse links transpose
correctly. But `localGaugeEquivalentIdentity_summand` feeds the same one link
twice into one matrix-pair summand. It does not compose four distinct outgoing
links, six unordered pairs, a local result, or a finite total for `N3-PG`.
The preregistration's phrase “the same nonzero floor” is therefore stronger than
the compiled pure-gauge theorem. Prove the site/total composition or narrow the
formal claim.

### P3 — `atan`, `atan2`, and cutoff behavior lack adversarial fixtures

The source hazard is correctly named: Rust uses `atan(n/d)` and silently emits
zero when `|d| <= 1e-8f32`. But C0 exercises only positive denominator 10.
There are no frozen scalar/matrix fixtures just below, at, and just above the
cutoff, with both denominator signs, or in a quadrant where `atan` and `atan2`
differ by a branch. M08 is caught by source-hash mismatch and therefore does
not validate that the independent reference understands the branch/cutoff
semantics. Add semantic adversaries, not only provenance mutations.

### P4 — canonical numeric policy is prose-permissive

The schema allows `comparison.mode = exact` or `bitwise` with a nonzero bound,
and allows arbitrary representations and modes independent of track. It also
stores `evaluation_order` as an unconstrained string. Thus the schema itself
does not enforce the preregistered exact-zero rule, exact-integer degree rule,
or structured binary32 accumulation order. A1-PERM acknowledges f32
nonassociativity, and the manifest correctly notes that bare accumulation need
not be bitwise equal to the sum of divided per-site values, but the fixture
language cannot bind the prefix order it says must be exposed. Encode these
relations structurally and freeze ordered contribution indices.

### P5 — the negative suite is default only in prose

The ten mutations are useful and the preregistration correctly forbids a
skip-negatives reviewed run. But neither the fixture schema nor another current
content-addressed design artifact requires the mutation IDs, mutation bytes,
expected first-false predicates, or the all-ten default invocation. This must
become a hashed built-candidate contract before a built-rig review; otherwise a
builder can produce a schema-valid bundle that silently omits the very controls
that make the instrument bite.

### P6 — generated and compile provenance need closure

The deferred `Foundation.lean` import is honest and correct under the unrelated
lease; this report does not count the new node as registry-certified. Before
any formal claim edge is added, a non-overlapping integrator must import the
module, regenerate the registry and generated status, and rerun the complete
gate. The stale generated program view must not remain a competing ledger.
Also record the working directory/environment identity for direct Lean
compilation: the bare command passes in the primary environment and fails from
the candidate worktree.

## 5. Gates that the candidate handled correctly

- Raw versus deduplicated multiplicity is identified precisely. At `L=1`, the
  graph builder creates four parallel input bonds; bare neighbor construction
  deduplicates them to one neighbor and skips the sum, while dressed evaluation
  consumes four raw outgoing entries and six index pairs.
- The extensive identity floor is not laundered as a finite-size or periodic
  correction. Exact-zero constant-map acceptance is the right scientific null
  for the exact identity/pure-gauge fixtures.
- Binary32 nonassociativity, libm/toolchain dependence, prefix order and the
  bare/per-site mismatch risk are disclosed rather than hidden.
- The pure-gauge matrix multiplication convention is algebraically consistent
  for the stated left action, subject to P2's missing composition theorem.
- The absence of oriented 3-cells, a boundary complex, cell orientation and an
  `SO(3) -> SU(2)` lift is explicit. No current function is promoted to π3,
  baryon, fermion, particle, mass, force, atom, nucleus, or nature evidence.
- Moving-parent custody is strong: both heads, trees, dirty-state summaries,
  exact blobs, worktree hashes and verbatim snapshots survive independent
  verification.
- Author/referee, builder/built-rig-referee, executor/adjudicator and current
  actor identities are separated.
- Execution prohibition is unambiguous. No downstream physics or simulation is
  authorized by this review.

## 6. Decision and next falsifiable rung

The exact candidate is **FATAL** and must remain at a blocked design gate. Do
not build the Rust rig, materialize fixtures, run mutations, execute a
simulation, import the module into the registry as though this review passed,
or open a downstream particle/force/atomic/nuclear packet.

The next falsifiable rung is a new immutable design version that:

1. separates current-meter characterization from successor validity so both
   scientific branches are reachable;
2. supplies a schema that can actually encode and content-address every source,
   target, map, orientation, subdivision and independent certificate byte;
3. freezes the missing smooth-trivial and cutoff/quadrant adversaries;
4. composes the pure-gauge theorem to the real local/site/total fixture; and
5. encodes f32 order, exact-zero policy and the default mutation suite as data,
   not commentary.

That amended candidate needs new hashes, a new complete receipt cohort and a
fresh FATAL-capable design review. Only a later design PASS may authorize a
separate builder.
