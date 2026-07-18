# PHY topology-instrument contract — design preregistration v1

Status: **DESIGN CANDIDATE; EXECUTION FORBIDDEN**

Packet: `PHY-TOPOLOGY-INSTRUMENT-CONTRACT`

Date: 2026-07-18

Scientific outcome tokens: `TOPOLOGY_INSTRUMENT_VALID` / `TOPOLOGY_INSTRUMENT_INVALID`

Machinery token: `RIG_INVALID_PROVENANCE`

## 1. Question and boundary

The first question is deliberately small:

> Does an exact finite instrument return the declared null, sign, degree,
> multiplicity, and gauge-action behavior on independently specified fixtures,
> and do Rust, Lean, and an independent reference agree on the same bytes?

This packet does **not** test or establish a physical Skyrmion, electron, proton,
baryon number, electric charge, spin, fermionic statistics, mass, atom, nucleus,
force, continuum law, creation from vacuum, or nucleosynthesis. A finite
instrument certificate is not evidence that nature instantiates its model.

The current parent Rust functions are first characterized as written. A second,
separate oriented-finite-complex candidate may later earn a topology-degree
contract. The current functions do not inherit that candidate's credibility.

No Rust build, fixture materialization, conformance rig, negative-regression
execution, simulation, calibration, or scientific verdict is authorized by this
document. Existing outputs remain retrospective provenance only.

## 2. Frozen source custody

The exact semantic closure is three clean tracked parent files at parent commit
`bb6aa28959148f6a24e6b17399af6a6b9eaffea0`:

| File | Blob | SHA-256 |
|---|---|---|
| `lattice_engine/src/topology.rs` | `92ae60f1b8d492300a23e57ebe79c1696778e46a` | `c51474f0e51ce9822240fc3f7e0b345e07ecfcffbec8f20b0d5232ea9d33e647` |
| `lattice_engine/src/frame.rs` | `7179dc17be53e4fbe974747e3d0d7b436b4c85f5` | `b580058e8e159e3da8d19c439464ec06a1bf4e5cd45c4d2bfa7a46fb139f558c` |
| `lattice_engine/src/graph.rs` | `2f2f3010a0837edf1df23d2ded9bb70e7f7ab739` | `1d1aa871868319da866f27c357b1c91256924bc2e904cf8bef2f0e9fa1f87b06` |

The complete custody record and verbatim Foundation snapshots are in
`PHY_TOPOLOGY_INSTRUMENT_SOURCE_MANIFEST_2026-07-18.json`. The parent repository
was dirty outside this closure. A future Rust build must freeze a complete crate
and toolchain envelope in a new execution manifest; the present host Rust tools
are observations, not pins.

During immutable import receipt creation, the parent head advanced to
`bb966df05ba27dfc02e1f535262cf9699f8a1eb9` through two unrelated descendant
commits. The scoped git diff is empty, and all three blob OIDs and SHA-256 values
are unchanged. Both head/status observations are preserved; the contract binds
the exact bytes rather than pretending a moving branch name is immutable.

Any source, dependency, fixture, schema, toolchain, compiler flag, platform,
reference, or Lean-module hash mismatch stops before scientific computation and
emits only `RIG_INVALID_PROVENANCE`.

## 3. What the current expression actually says

For identity matrices, the exact-real transcription has

```text
tr(A) = tr(B) = tr(A B) = 3
numerator   = 3 - 3*3 + 3 + 3 - 1 = -1
denominator = 1 + 3 + 3 + 3       = 10
pair        = atan(-1/10)
```

A degree-four entry list has six unordered index pairs, so

```text
q_local = 6*atan(-1/10)/(4*pi) < 0
N(L)    = 2*L^3
q_total = 3*L^3*atan(-1/10)/pi < 0  for L > 0.
```

`Foundation/Rung2_Matter_3D/TopologyInstrument.lean` proves this ideal-real
identity floor, its extensive scaling, invariance of bare relative matrices
under a common exact orthogonal left action, and the same nonzero floor for
global-rotation and a specified exact pure-gauge identity construction.

This is not a binary32 theorem. Rust uses `f32`, `f32::atan`, an `f32` value of
π, a silent denominator cutoff, and sequential accumulation. Bare total and the
sum of divided per-site values need not be bitwise equal. Those facts are
separate conformance obligations.

The current API contains no coordinates, oriented 3-cells, tetrahedra, boundary
complex, cell orientation, or SU(2) lift. Therefore its name and topological
comment do not make the expression a signed π3 degree.

## 4. Frozen hypotheses

### H-current-characterization

For well-formed frozen inputs, the current Rust bare, per-site, and dressed
functions agree with an independent binary32-aware reference at every exposed
pair contribution, local prefix, site result, and total within the numeric
policy below.

This hypothesis may pass even when the instrument is scientifically invalid.
Conformance means “we reproduced the code,” not “the code measures topology.”

### H-current-null

The current instrument is a valid topology charge only if every exact constant
and declared gauge-equivalent constant fixture returns exact signed zero. The
Lean ideal-real theorem predicts failure. The prediction is frozen before any
Rust conformance execution and may not be relaxed after observing output.

### H-finite-degree

A successor oriented-finite-complex instrument is valid only if its integer
degree equals independently certified degree 0, +1, and -1 fixtures, flips sign
under orientation reversal, is invariant under allowed relabelings, and obeys
its explicitly scoped chain additivity law at every frozen subdivision level.

### H-bridge

No lattice frame, SO(3) field, gauge link, smooth field, or physical texture is
assigned the successor's integer degree until a separately reviewed adapter
defines the oriented domain complex, target representation, lift convention,
boundary conditions, singular cases, and refinement law. This bridge is open.

## 5. Frozen fixtures

Every future fixture must validate against
`PHY_TOPOLOGY_INSTRUMENT_FIXTURE_SCHEMA_2026-07-18.json`, use content-addressed
materialized payloads, and expose raw adjacency, deduplicated adjacency, every
matrix/link word, every local contribution, and the total.

### Current-Rust characterization set

| ID | Construction | Required observation |
|---|---|---|
| `C0` | Scalar traces `(3,3,3)` | Numerator `-1`, denominator `10`, nonzero negative pair summand |
| `N0-L2/4/8/16` | `DiamondGraph::cubic_3d(L)`, identity frames | Bare and per-site identity floor; local pattern and extensive total exposed |
| `N1-L2/4/8/16` | Same graph, identity frames and identity links | Dressed raw-edge identity floor exposed separately from bare deduplication |
| `N2-G24` | Each of the 24 exact determinant-+1 signed-permutation matrices as a common frame, identity links | Same global-rotation null behavior; all arithmetic inputs are 0/±1 binary32 |
| `N3-PG` | Site frame `R_i = G24[i mod 24]`; directed link `V_ij = R_i R_j^T` | Every dressed relative matrix is exact identity; a valid charge must be zero |
| `A0-L1` | `DiamondGraph::cubic_3d(1)`, identity data | Bare uses one deduplicated neighbor and returns zero; dressed sees four raw parallel outgoing entries and exposes the multiplicity floor |
| `A1-PERM` | Frozen permutations of raw outgoing-edge order | Exact-real value is unchanged; binary32 prefix and total order sensitivity are reported, never hidden by sorting |
| `A2-SHAPE` | Wrong lengths, out-of-range indices, nonfinite word, inconsistent `n_edges`, and broken reverse-link relation | Preflight rejection only; target functions are never invoked |

The exact constant-map null is bitwise `+0x00000000` or `-0x00000000`. A
nonzero tolerance is forbidden for this null. The current identity floor is not
eligible to be called a periodic-boundary correction or accepted by widening a
threshold.

### Oriented-finite-complex calibration set

The initial exact calibration domain and target are the canonically oriented
boundary of a 4-simplex, `∂Δ4`, which is a finite triangulation of S3. The
independent certificate uses signed preimage counting of a fixed oriented target
tetrahedron and does not call the candidate estimator.

| ID | Map | Independent degree |
|---|---|---:|
| `K0-CONST` | Every source vertex maps to target vertex 0; degenerate images contribute zero | 0 |
| `K1-ID` | Vertex identity map | +1 |
| `K-1-SWAP01` | Identity followed by target-vertex transposition `(0 1)` | -1 |
| `KADD` | Explicit disjoint oriented-chain sum of two `K1-ID` components | +2 under chain-additivity scope only |

The same four cases are materialized at subdivision levels 0, 1, and 2 using a
frozen canonical barycentric-subdivision algorithm. The certificate transports
the declared simplicial map and recomputes signed preimages independently at
each level. A subdivision result is not evidence of a continuum limit; it is
only finite scale certification.

No physical field fixture is in this calibration set. The lattice-to-complex
adapter remains open under H-bridge.

## 6. Numeric contract

The finite-degree track is exact integer/rational arithmetic. Every expected
degree, sign, orientation, degeneracy, and additivity check is exact; there is
no tolerance.

The current-Rust track must freeze all IEEE-754 binary32 inputs as hexadecimal
words and the exact Rust target triple, compiler, standard library, flags, and
evaluation order. The independent reference must use a separately authored
MPFR/interval or bit-level implementation and may not import the Rust charge
functions.

For each `atan` call the reference records a correctly rounded binary32 target
and adjacent representable interval. Rust passes the transcendental step only
if its word lies within one ULP of that target. All preceding 0/±1 matrix
arithmetic and all exact-zero null checks are bitwise. Every pair value and
every sequential prefix is exposed; total acceptance is derived from the local
intervals and the frozen accumulation order, not from an after-the-fact global
tolerance.

NaN, infinity, silent missing values, missing local traces, or a tolerance field
that differs from the reviewed manifest is a machinery failure.

## 7. Default automatic negative regressions

The later rig has one default mode. That mode runs all positive machinery checks
and all planted mutations below before it can emit a scientific token. A flag
that skips negatives is forbidden in reviewed execution.

| Mutation | Planted defect | Required first detection |
|---|---|---|
| `M01` | Flip one byte in a frozen Rust source snapshot | Source hash preflight; `RIG_INVALID_PROVENANCE` |
| `M02` | Delete or substitute `mat3_trace` dependency bytes | Transitive-closure hash preflight; `RIG_INVALID_PROVENANCE` |
| `M03` | Reverse one oriented tetrahedron without changing expected +1 | Orientation/sign check |
| `M04` | Construct pure-gauge link in the wrong multiplication order | `N3-PG` exact-relative/null check |
| `M05` | Change constant-null acceptance from exact zero to `0.1` | Reviewed-policy hash mismatch before scoring |
| `M06` | Omit one pair/local contribution while retaining total-only output | Local-contribution completeness check |
| `M07` | Deduplicate raw dressed parallel edges | `A0-L1` semantic-drift characterization |
| `M08` | Replace `atan(n/d)` with `atan2(n,d)` without versioning | Source/conformance mismatch |
| `M09` | Remove or reorder a payload after fixture hashing | Content-address/preflight failure |
| `M10` | Forge known degree while keeping candidate output | Independent signed-preimage certificate failure |

Each mutation has a frozen expected first-false predicate. The rig passes its
negative suite only if every mutation is caught at that predicate and no
mutation reaches scientific scoring.

## 8. Decision rule and both-way tokens

Preflight is evaluated before importing or invoking scientific code.

1. Any provenance, schema, role, hash, shape, finiteness, toolchain, platform,
   code/config freeze, or negative-suite failure emits only
   `RIG_INVALID_PROVENANCE`. It consumes no scientific outcome token.
2. After a clean preflight, emit `TOPOLOGY_INSTRUMENT_VALID` only if all current
   constant/gauge nulls are exact zero, all local conformance checks pass, and
   the exact finite-degree candidate passes K0, K1, K-1, KADD, relabeling,
   orientation, and all three subdivision levels.
3. Otherwise emit `TOPOLOGY_INSTRUMENT_INVALID` and identify the first failing
   predicate plus all evaluated failures. No partial pass may be reported as a
   physical topology result.

The expected outcome for the current parent expression under this frozen rule
is `TOPOLOGY_INSTRUMENT_INVALID`, because the ideal-real identity theorem gives
a strict nonzero floor. That expectation does not waive the future independent
Rust/reference characterization and cannot be used to tune the rig.

Weak/electroweak physics, W/Z masses, and electroweak mixing remain explicitly
open and outside this packet.

## 9. Actor separation and immutable lifecycle

| Phase | Actor | May do |
|---|---|---|
| Design author | `codex-phy-topology-author` | Source custody, Lean theorem, schema, preregistration |
| Design referee | fresh `codex-phy-topology-referee` | Adversarial review of an exact committed candidate |
| Builder | `codex-phy-topology-builder` | Implement reference, rig, fixtures, and default negatives after design PASS |
| Built-rig referee | fresh `codex-phy-topology-built-referee` | Review frozen code/config/toolchains/fixtures and planted controls |
| Executor | `foundation-ci` | Execute the unchanged reviewed bundle once authorized |
| Adjudicator | fresh `fresh-phy-topology-adjudicator` | Bind receipts and issue the scientific verdict |

The author may not referee their own candidate. The builder may not conduct the
built-rig review or final adjudication. The executor may not change bytes. A
preregistration amendment is a new version, new hashes, and new design review;
it never edits this version in place after receipt.

## 10. Gates before any larger run

Atomic, force-sector, particle, nucleogenesis, transmutation, and large-scale
simulations remain closed until all of the following exist on one unchanged
ancestry:

1. design-referee PASS on this source/Lean/schema/preregistration candidate;
2. separately committed Rust/reference rig and materialized fixtures;
3. default automatic negatives passing under a built-rig referee;
4. frozen execution manifest with exact code, configs, platform, toolchains,
   payload hashes, and outcome tokens;
5. scale-certified exact finite-degree instrument;
6. executor receipt and fresh adjudication.

Even then, only the finite instrument is certified. Electron and proton slices
must separately establish their discriminating observables and adversarial
alternatives. Topological persistence alone is never particle identity.
