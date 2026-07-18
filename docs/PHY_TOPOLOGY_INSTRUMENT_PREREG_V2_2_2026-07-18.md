# PHY topology-instrument contract — design preregistration v2.2

Status: **SECOND-FATAL REPAIRED DESIGN CANDIDATE; EXECUTION FORBIDDEN**

Packet: `PHY-TOPOLOGY-INSTRUMENT-CONTRACT`

Date: 2026-07-18

## 1. Immutable scar custody

V2.2 is a new design version. It does not edit or replace v1, v2, v2.1, either
FATAL report, any receipt, or any handoff.

The v2.1 rereview bound scientific candidate
`d1896c098ed0893bfc9472f9e72d5a850abc4950` and issued **FATAL**:

- report:
  `docs/PHY_TOPOLOGY_INSTRUMENT_DESIGN_REREFEREE_V2_1_2026-07-18.md`
- report SHA-256:
  `3a717e1d8a280d02178c3d80bb1ca421b79cdeeeeddb0402c35cbff2fce472a9`
- referee event:
  `20260718T034757Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-referee-83f9a4038e68`
- referee handoff:
  `20260718T034940Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-handoff-f21950f40f18`
- closed FATAL chain commit:
  `9edbbef817155e6fcbf84b4fb76143e7503ca163`

The rereview proved that the v2.1 receipt
`20260718T031129Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-999df0781b59`
overstated its planted suite. Deleting only
`current_payload.smooth_interval_certificate` from an otherwise-valid smooth
fixture remained schema-valid. The isolated suite was 7/8, not 8/8.

The rereview also proved that mandatory negative M07 named nonexistent
`fixture_id=A0-L1`, while the normative catalog exposed only
`A0-L1-PARALLEL`. Because all M01–M12 mutations are mandatory and aliases were
not authorized, v2.1 could not materialize that cohort without inventing a
target.

Those failed bytes and the false receipt remain visible. V2.2 does not reinterpret
them as success.

## 2. Exact v2.2 cohort

| Artifact | SHA-256 |
|---|---|
| later moving-parent observation | `0c7d7817750b1af3a5eeae366ca2e92d4baa30b39704b9a991c73d746345df9f` |
| exact source custody manifest, unchanged | `a43aee12fee45d5b215c820e76dd0a1aa8e40010c2fece635f42cb432323758f` |
| Lean ideal-real module, unchanged | `fc6b8ec60610ef139e80e8b7e68396d4b70f3666d2a375a3cc52dc093a131934` |
| corrected default-negative contract v2.2 | `c5a331305b53030fd97450cc6a6a0045e05885058ab5afce8d9353b2df8df85e` |
| fixture schema v2.2 | `4581e41fd8c43ee48b3b6dde7ea418552b3e710583dc69270dcf6ea0bf8b5f73` |
| persistent schema/target regression program | `64cd0b2d56c9206f500ba02c66372280f9390a81e0eec6d4a691359ed8451f00` |
| fixture/control catalog v2.2 | `d51ce5fda482cfb49150b920c7f3d28d1e13c1ba441e9091e011ea27b11c1312` |

Any later build must bind these exact bytes. A mismatch fails provenance before
scientific code is imported or invoked.

## 3. Fatal closure

### F1 — missing smooth certificate

The v2.2 smooth-trivial conditional now both:

1. lists `smooth_interval_certificate` in the nested `required` array; and
2. constrains the present value to `intervalArtifact`.

It is no longer possible for the field to disappear while the conditional
passes. The persistent checker starts with one valid smooth fixture, deletes
only that field, and requires rejection.

### F2 — unresolved M07 target

The immutable v2 negative contract remains at SHA-256
`d47e6b2d595f238a9e82ddd11b12358a886bd1b44478f9ba6b3c7432dd60b942`.
The new v2.2 negative contract changes only the versioned repair envelope and
M07's target from `A0-L1` to the exact normative catalog control
`A0-L1-PARALLEL`.

The v2.2 target-resolution contract forbids aliases. The persistent checker
requires exact mutation membership `M01` through `M12` in order and rejects
every `operation.fixture_id` absent from the bound catalog's exact
`control_id` set.

## 4. Bounded structural repairs

V2.2 also closes the rereview's bounded schema punches before asking for another
verdict:

- `local-pure-gauge-null` and `smooth-trivial-null` require non-null,
  matrix-encoded `gauge_links`;
- `cutoff-adversary` and `atan-branch-adversary` require a non-null
  `scalar_trace_case`;
- `K0-STAR-NONCONSTANT` requires a non-null, correctly encoded smooth
  homotopy certificate;
- every addressed data artifact in a normative manifest has positive byte and
  item counts;
- the catalog's canonical-JSON sentence now correctly forbids nonfinite
  numbers rather than contradictorily forbidding finite numbers;
- the claim and packet ledgers name the v2.1 and v2.2 history rather than
  presenting v2 as the final exact cohort.

These constraints do not prove that future payload bytes satisfy their declared
semantics. Content hashes, counts, cross-artifact equality, independent source
boundaries, and replay remain built-rig preflight obligations.

## 5. Preserved decision boundary

The two tracks remain disjoint.

Track A emits only:

- `CURRENT_METER_CHARACTERIZATION_CONFORMANT` or
  `CURRENT_METER_CHARACTERIZATION_NONCONFORMANT`; and
- `CURRENT_METER_NULL_VALID` or `CURRENT_METER_NULL_INVALID`.

Track B emits only:

- `TOPOLOGY_INSTRUMENT_VALID`; or
- `TOPOLOGY_INSTRUMENT_INVALID`.

The ideal-real Lean theorem predicts a strictly negative extensive identity
floor for the current meter. Reproducing that failure may establish
conformance, but cannot emit `TOPOLOGY_INSTRUMENT_VALID`.

A future Track B design pass certifies at most eligibility to build an oriented
finite-integer instrument. It does not certify an adapter from lattice frames,
a continuum limit, a Skyrmion, an electron, a proton, an atom, a nucleus, a
force, a law of nature, or physical realization.

## 6. Persistent design regression

Exact command used:

```text
cwd=/Users/parzival/.codex/worktrees/35d0/foundation
/Users/parzival/.cache/uv/archive-v0/sPN8gydjnv0dXw_odlATr/bin/python \
  docs/PHY_TOPOLOGY_INSTRUMENT_SCHEMA_REGRESSIONS_V2_2_2026-07-18.py
Python 3.11.7
jsonschema 4.25.1
```

Expected output:

```text
schema-v2.2-draft-2020-12-meta-pass
schema-v2.2-7-positive-15-isolated-negative-tests-pass
negative-v2.2-m01-m12-exact-target-resolution-pass
design-only: no fixture materialization, Rust import, estimator, or science run
```

The seven valid exemplars cover current identity, smooth, local pure gauge,
cutoff, atan-branch, successor +1, and successor contractible-star degree zero.
The fifteen single-leaf invalid mutations cover:

1. cross-track class;
2. missing orientation;
3. weakened exact-null bound;
4. missing smooth interval certificate;
5. current fixture carrying a successor token;
6. successor fixture carrying a current token;
7. wrong complex encoding;
8. wrong frame encoding;
9. smooth fixture with null gauge links;
10. local-pure-gauge fixture with null gauge links;
11. cutoff fixture missing scalar trace;
12. atan-branch fixture missing scalar trace;
13. K0-star fixture with null homotopy;
14. zero-byte addressed artifact; and
15. zero-item addressed artifact.

These are in-memory schema exemplars, not materialized scientific fixtures.
Their PASS is evidence about the manifest language and target-resolution
relation only.

## 7. Moving-parent observation

The parent mine was read-only at the v2.2 capture:

- HEAD: `50ddf16b97086579e07b71baa79c84bb62da6d52`
- tree: `849822f45b608a081d7b056407f6c2ea049c2581`
- dirty-status SHA-256:
  `fe3151556f39d0aea29e0030812fbff54dae7bbc23a8b91d4f51e4601ffd68ee`
- status entries at capture: 83 = 17 tracked changed + 66 untracked
- the original audited head
  `bb6aa28959148f6a24e6b17399af6a6b9eaffea0` is an ancestor;
- the scoped commit diff and scoped worktree diff for `topology.rs`,
  `frame.rs`, and `graph.rs` were empty;
- all three blob OIDs, SHA-256 values, byte counts, and snapshot comparisons
  remained exact.

The fixture source binding deliberately retains the audited capture head plus
content hashes. Later parent movement cannot silently redefine the object.

## 8. Explicitly absent

No v2.2 action has:

- built or imported the Rust crate;
- created a fixture payload or certificate payload;
- authored a Rust/reference/successor/certificate implementation;
- executed M01–M12;
- run a topology estimator or scientific verdict;
- calibrated a tolerance;
- launched a genesis, particle, atomic, nuclear, force, universe, or other
  simulation;
- opened electron, proton, conformance, atomic, nuclear, force, or downstream
  physics packets; or
- implemented weak/electroweak physics.

No Lake or full-CI run belongs to this repair. The single-Lake slot is
coordinated separately; the unchanged Lean module remains bound to its prior
compile and registry receipts.

## 9. Next gate

A fresh FATAL-capable design referee must review the exact committed and
receipted v2.2 cohort. The referee must independently rerun the persistent
regression, inspect the two FATAL closures and bounded punches, verify source
custody and receipt hashes, and preserve the distinction between design
eligibility and instrument validity.

Before design PASS:

- do not build the rig;
- do not materialize fixtures;
- do not execute mutations;
- do not run Rust or simulations;
- do not open downstream packets.

After design PASS, the next legal rung is only a content-addressed builder
candidate containing the generator, current reference, successor finite-degree
estimator, independent signed-preimage certificate, materialized fixtures, and
default negative cohort. That candidate still requires a distinct built-rig
referee before any execution.
