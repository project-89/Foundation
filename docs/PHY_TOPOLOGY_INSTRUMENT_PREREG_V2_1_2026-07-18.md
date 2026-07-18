# PHY topology-instrument contract — design preregistration v2.1

Status: **SELF-AUDIT REPAIRED DESIGN CANDIDATE; EXECUTION FORBIDDEN**

Packet: `PHY-TOPOLOGY-INSTRUMENT-CONTRACT`

Date: 2026-07-18

## 1. Version and scar custody

This is a new immutable design version. It does not edit away v1, its FATAL
review, or the receipted v2 candidate.

- v1 preregistration SHA-256:
  `a1a4c1464524788761fae2a2e756d3c768eaeb1c486b35c8a9b73d0359137d50`
- v1 FATAL report:
  `docs/PHY_TOPOLOGY_INSTRUMENT_DESIGN_REFEREE_2026-07-18.md`
- FATAL event:
  `20260718T021512Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-referee-e1ddb20ae12f`
- FATAL handoff:
  `20260718T021556Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-handoff-1dc13ed5ece2`
- v2 preregistration SHA-256:
  `08ff031095080b0298bc561882a9e9f0c98d031c1915985b7a1a037fbd9bddf0`
- v2 schema/catalog SHA-256:
  `b4c353417ab99e2e2d7737cdb7fbd7e87bca1dcecd07d506253e725e7cd1bbe1` /
  `313bbf64eb8a9a11951dcf6592980f28e8c96baa5da3de065462119f7c11a144`
- v2 immutability/self-audit handoff:
  `20260718T030417Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-handoff-96218e8d6705`

V1 failed because it made successor validity depend on an already-failed legacy
null and because its schema could not address the oriented complexes, maps,
orientations, subdivisions, and independent certificates it claimed to test.
The additional punches were an unfrozen smooth null, an under-composed
pure-gauge theorem, absent cutoff/branch adversaries, prose-permissive numeric
policy, prose-only default negatives, stale generated views, and incomplete
Lean working-directory provenance.

V2 repaired those FATAL defects. Pre-rereview self-audit then found two narrower
schema holes: a current fixture could still carry a successor token, and an
explicit scientific field could carry the wrong allowed encoding. V2.1 keeps
v2 immutable while adding track-specific token enums and property-specific
encoding constraints. No Rust build, fixture materialization, reference
implementation, mutation execution, simulation, calibration, or scientific
verdict is authorized.

## 2. Exact v2.1 design cohort

| Artifact | SHA-256 |
|---|---|
| exact source custody manifest | `a43aee12fee45d5b215c820e76dd0a1aa8e40010c2fece635f42cb432323758f` |
| Lean ideal-real module v2 (unchanged) | `fc6b8ec60610ef139e80e8b7e68396d4b70f3666d2a375a3cc52dc093a131934` |
| fixture schema v2.1 | `963ca863095ce2087b609549fd8ab35deba4ea1fa13ff8e0ff048f9bb3692fc9` |
| fixture/control catalog v2.1 | `93593186737d629880cdaa56cdf607b8578d15c32514bab337e6c010274476e1` |
| default-negative contract v2 (reused unchanged) | `d47e6b2d595f238a9e82ddd11b12358a886bd1b44478f9ba6b3c7432dd60b942` |

The source closure remains the three verbatim snapshots of `topology.rs`,
`frame.rs`, and `graph.rs`. Both moving-parent observations, exact blobs,
SHA-256 values, dirty-state censuses, and the empty scoped diff are preserved in
the custody manifest. V2.1 does not claim a reproducible full Rust crate: the
complete crate/toolchain envelope remains a future built-candidate obligation.

Any mismatch in this cohort emits only `RIG_INVALID_PROVENANCE` before importing
or invoking scientific code.

## 3. Two objects, two decisions

V2.1 has two disjoint tracks. An execution manifest selects exactly one track.
No predicate from the legacy track appears in the successor's validity
conjunction.

### Track A — current-meter characterization

Object: the exact parent bare, per-site, and dressed Rust functions.

Conformance tokens:

- `CURRENT_METER_CHARACTERIZATION_CONFORMANT`
- `CURRENT_METER_CHARACTERIZATION_NONCONFORMANT`

Scientific-null tokens:

- `CURRENT_METER_NULL_VALID`
- `CURRENT_METER_NULL_INVALID`

Conformance asks whether Rust matches an independent binary32-aware reference
at every local operation and prefix. Null validity asks whether the exact
identity, global-rotation, and local pure-gauge controls return signed zero.
Conformance can pass while null validity fails. The Lean ideal-real theorem
predicts `CURRENT_METER_NULL_INVALID`; that prediction is frozen before Rust
execution and does not tune a tolerance.

Track A can never emit `TOPOLOGY_INSTRUMENT_VALID`. Reproducing legacy code does
not promote it into topology.

### Track B — successor oriented finite-degree instrument

Object: a future, separately sourced estimator on explicit oriented finite
complexes.

Scientific tokens:

- `TOPOLOGY_INSTRUMENT_VALID`
- `TOPOLOGY_INSTRUMENT_INVALID`

The valid token is reachable if and only if the successor passes its own exact
degree-zero, +1, -1, additivity, relabeling, orientation, subdivision, and
independent-certificate predicates. The preserved legacy failure neither helps
nor blocks that decision.

The lattice-frame-to-oriented-complex adapter is absent and remains open. A
Track B pass therefore certifies only a finite integer instrument, not a parent
SO(3) texture, π3 continuum charge, particle, baryon, electron, proton, atom,
nucleus, force, or realization in nature.

## 4. Machine-sealed fixture language

Every future fixture must validate against the v2.1 schema. The schema uses
`if/then` track and class constraints:

- current-meter fixtures require current payloads, binary32 policy, raw and
  deduplicated graph artifacts, ordered pair schedules, every local/prefix/site
  value, and a separately addressed current-reference source;
- successor fixtures require exact-integer policy plus addressed source and
  target complexes, both orientation chains, the simplicial map, subdivision
  transport, selected target cell, certificate input bundle, trace, result,
  successor estimator source, and independent certificate source;
- current fixtures cannot claim known degree; successor fixtures cannot borrow
  current adversary classes;
- degree classes structurally fix independent degree to 0, +1, -1, or +2;
- exact identity/global/local nulls structurally require bitwise signed zero;
- smooth current nulls structurally require a frozen interval certificate;
- the negative-contract hash is mandatory.

V2.1 additionally constrains `expected_track_token` by track and constrains the
encoding of each explicit property: graph words, matrices, pair schedules,
prefixes, complexes, orientations, maps, subdivision transports, selected
cells, certificate traces/results, homotopies, intervals, and evaluation order
cannot be interchanged merely because both encodings exist in the global enum.

Each addressed artifact has a bundle-relative path, SHA-256, byte count, item
count, and constrained encoding. The signed-preimage input bundle repeats the
explicit source/target/map/orientation/subdivision/selected-cell hashes, and
preflight requires exact equality. A free-form payload role cannot substitute
for a missing scientific object.

Fixture identity is SHA-256 of RFC 8785 canonical JSON after removing only the
`fixture_id` field. Symlinks, traversal, NaN, infinity, undeclared files, count
mismatches, and post-review mutations are forbidden.

## 5. Frozen controls

The v2.1 control catalog is normative. This section summarizes it; the catalog's
machine-addressable algorithms and fields control any later materialization.

### Track A controls

| Control | Frozen scales/variants | Purpose |
|---|---|---|
| `C0-IDENTITY-TRACE` | one explicit degree-four site | expose traces `(3,3,3)`, numerator `-1`, denominator `10`, six negative pair words |
| `N0-BARE-IDENTITY` | `L=2,4,8,16` | exact-zero bare constant-map null versus extensive reference floor |
| `N1-DRESSED-IDENTITY` | `L=2,4,8,16` | exact-zero dressed constant-map null versus raw-entry floor |
| `N2-GLOBAL-G24` | all 24 exact proper signed-permutation frames at `L=2` | exact global-rotation null |
| `N3-LOCAL-PURE-GAUGE-G24` | `L=2,4,8,16` | exact local gauge-equivalent null with `V_ij=R_i R_j^T` |
| `S0-SMOOTH-PERIODIC-RZ` | `L=8,16,32` | nonconstant smooth periodic pure-gauge null with explicit `t`-homotopy and outward interval certificate |
| `A0-L1-PARALLEL` | `L=1` | bare dedup degree one versus dressed raw outdegree four |
| `A1-OUTGOING-ORDER` | four frozen per-site orderings at `L=2` | expose binary32 prefix/order dependence |
| `CUT-POS-NEG` | below/at/above cutoff for both signs | test strict `abs(denom) > 1e-8f32` branch |
| `BRANCH-ATAN-VS-ATAN2` | numerator `-4`, denominator `-2` | distinguish source `atan(n/d)` from quadrant-preserving `atan2` |
| `SHAPE-REJECT` | seven malformed variants | ensure rejection before target invocation |

The cutoff words are frozen as `322bcc76/77/78` and
`b22bcc76/77/78`. The branch control uses center `I`, neighbor `-I`, and
neighbor zero, so the source ratio is positive while `atan2(-4,-2)` is in the
third quadrant. These are semantic adversaries, not merely source-hash checks.

The smooth control uses
`theta_i=(1/16)*sin(2*pi*ix/L)` and
`theta_i(t)=t*theta_i`. MPFR at 256 bits generates stored matrices/links with a
single round to binary32. The independent outward error certificate and its
bound are frozen before Rust execution. This interval rule does not weaken the
bitwise-zero rule for exact identity and G24 pure-gauge controls.

### Track B controls

The canonical oriented base is
`∂[0,1,2,3,4] = Σ_i (-1)^i [0,...,omit i,...,4]`. Source and target bytes,
orientations, maps, selected cell, and every certificate trace are explicit.

| Control | Vertex map | Exact degree |
|---|---|---:|
| `K0-CONSTANT` | `[0,0,0,0,0]` | 0 |
| `K0-STAR-NONCONSTANT` | `[0,1,2,3,0]`; image in a contractible target tetrahedron | 0 |
| `K1-IDENTITY` | `[0,1,2,3,4]` | +1 |
| `K-1-SWAP01` | `[1,0,2,3,4]` | -1 |
| `KADD-TWO-IDENTITIES` | two disjoint oriented source components, each identity | +2 in disjoint-chain scope only |

Every case runs at canonical barycentric-subdivision levels 0, 1, and 2. The
catalog freezes vertex numbering, orientation transport, map transport, and
selected-cell descent. The independent signed-preimage certificate emits one
trace record per source top-cell and sums exact integers. It may not import the
successor estimator or fixture generator. Subdivision agreement is finite scale
certification, not a continuum-limit theorem.

## 6. Lean scope

The v2 Lean module retains the v1 identity-floor and global algebra. It adds:

- `localGaugeEquivalentPair_summand` for two independently chosen outgoing
  pure-gauge links;
- `pureGaugeDegreeFourLocalRef_eq` for four raw outgoing entries and all six
  unordered index pairs;
- `pureGaugeSiteRef_eq` for a four-entry neighbor schedule that permits repeated
  targets; and
- `pureGaugeFiniteTotalRef_eq` for the finite sum over all sites.

These remain ideal-real matrix theorems. They do not model Rust `f32`, libm,
the cutoff, panics, graph shape, or topology degree. The module is imported by
`Foundation.lean`; generated registry/status integration and a full gate must
be completed under a separate non-overlapping integrator lease before any claim
lists the declarations as registry-certified.

The reproducible direct-compile record must include both command and working
directory:

```text
cwd=/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/foundation
/Users/parzival/.elan/bin/lake env lean \
  /Users/parzival/.codex/worktrees/35d0/foundation/Foundation/Rung2_Matter_3D/TopologyInstrument.lean
```

The bare command from the linked worktree previously failed because its local
package clone lacked compiled `Mathlib.olean`; that failed machinery attempt is
preserved and is not a theorem failure.

## 7. Numeric and order contract

Track A freezes binary32 inputs as hexadecimal words. Matrix operations are
bitwise, `atan` is compared with an independently authored MPFR reference at a
maximum one ULP, and exact identity/G24 null acceptance is only signed zero
`00000000` or `80000000` with bound 0.

The catalog freezes every multiplication/addition parenthesization, site/pair
loop order, bare/per-site/dressed division location, and required local prefix.
The schema requires addressed ordered-pair, contribution, prefix, site, and
evaluation-order artifacts. No free-form `evaluation_order` string or nonzero
bound can satisfy v2.1.

Track B uses exact integer equality with bound 0. There is no floating-point
degree tolerance.

## 8. Default planted negatives

The unchanged v2 negative contract is a required hashed design artifact. Default mode has
no skip flag, requires all mutations, and forbids scientific scoring until the
complete cohort emits `DEFAULT_NEGATIVE_SUITE_PASS`.

It freezes mutations `M01` through `M12`, their target roles, canonical mutation
operations, ordered first-false predicates, and expected tokens. They cover
source/dependency drift, orientation sign, gauge-action corruption, tolerance
weakening, local omission, raw-edge deduplication, `atan2` substitution,
payload reordering, forged degree, missing default mutation, and prefix-order
corruption.

At build time every unmutated/mutated artifact path, SHA-256, byte count, and
canonical mutation record must be materialized and bound into one reviewed
cohort. Negative tokens are machinery evidence and may never masquerade as a
scientific result.

## 9. Decision algorithms

Preflight predicates are evaluated first. Any source, schema, hash, byte-count,
path, shape, finiteness, toolchain, platform, role, policy, default-negative, or
review-cohort failure emits only `RIG_INVALID_PROVENANCE`.

### Track A

1. If every exposed Rust operation/prefix/site/total satisfies the frozen
   independent-reference policy, emit
   `CURRENT_METER_CHARACTERIZATION_CONFORMANT`; otherwise emit
   `CURRENT_METER_CHARACTERIZATION_NONCONFORMANT`.
2. Independently, if every exact identity/global/G24/local-pure-gauge null is
   signed zero and the smooth interval control contains zero, emit
   `CURRENT_METER_NULL_VALID`; otherwise emit `CURRENT_METER_NULL_INVALID`.
3. Report both tokens. Neither result changes Track B or establishes topology.

### Track B

1. Replay the independent certificate from explicit bytes before comparing the
   candidate.
2. Emit `TOPOLOGY_INSTRUMENT_VALID` only if K0 constant, K0 nonconstant, K1,
   K-1, KADD, orientation/relabeling, and all level-0/1/2 predicates pass exactly
   and the default negative cohort passed.
3. Otherwise emit `TOPOLOGY_INSTRUMENT_INVALID` with first-false predicate and
   every evaluated failure.

Both branches of each track are mechanically reachable. There is no combined
legacy/successor conjunction.

## 10. Actor and execution gates

| Phase | Actor |
|---|---|
| v2.1 design author | `codex-phy-topology-author` |
| v2.1 design referee | `codex-phy-topology-referee` on a new exact receipt cohort |
| registry integrator | `codex-phy-topology-integrator` with non-overlapping generated-file lease |
| builder | `codex-phy-topology-builder`, only after design PASS |
| built-rig referee | fresh `codex-phy-topology-built-referee` |
| executor | `foundation-ci` |
| adjudicator | fresh `fresh-phy-topology-adjudicator` |

The author does not referee. The builder does not perform built review or
adjudication. The executor changes no bytes. Existing retrospective outputs are
not preregistered replication.

Before any Rust build or materialization, v2.1 needs exact committed artifact
receipts, registry integration, strict/full Lean gates, and a fresh FATAL-capable
design rereview. Before any execution, it additionally needs a complete frozen
crate/toolchain/reference/fixture/mutation bundle and built-rig PASS.

Electron, proton, atomic, force, nucleogenesis, transmutation, genesis, universe,
and large-scale packets remain closed. Weak/electroweak mixing and W/Z masses
remain explicitly open and unimplemented.
