# PHY topology-instrument candidate — builder report

Status: **BUILT CANDIDATE; EXECUTION FORBIDDEN; AWAITING NEWLY AUTHORIZED INDEPENDENT BUILT-RIG REFEREE**

Packet: `PHY-TOPOLOGY-INSTRUMENT-CONTRACT`

Date: 2026-07-18

## Decision boundary

This candidate is an addressable workshop rig, not an instrument verdict. It
contains compile-only estimator sources, deterministic input fixtures, and
planted mutation bytes. It contains no scientific execution receipt, runtime
trace, interval result, certificate result, outcome token, topology finding,
particle identity, continuum claim, or physical-law claim.

`execution_authorized` remains `false`. No Rust estimator, independent current
reference, independent certificate, mutation predicate, or rig entrypoint was
called. No unit test was executed. No Lake or full-CI run occurred.

## Lifecycle custody

The lifecycle advanced only after the immutable v2.2 design PASS. Two failed
freeze attempts remain durable:

1. the first refused a stale reviewed commit; and
2. the second refused packet artifacts that lacked exact receipt identity.

The author then bound all fourteen historical freeze rows to their immutable
receipts. The referee froze the newest six-receipt v2.2 cohort and superseded,
without deleting, eight causally older rows. The builder transition was
committed at `bda6626ca08fa3ed598ea1d041e59f1577187354`.

## Exact candidate envelope

The directory contains 339 files totaling 53,755,117 file-payload bytes. The
top-level content addresses are:

| Artifact | SHA-256 | Bytes |
|---|---|---:|
| candidate manifest | `856f1971f9bf8989f2bfdc7700ee440568c1c85b3f2ce80ca5ee6334f95b92b0` | 5,070 |
| fixture input index | `15462b2af169599809913694600e7e73d1b936e0b071a78ab445bdc0541862ab` | 51,995 |
| M01–M12 byte cohort | `83bd81b57d289a1c3f1c176a425887629a74776e89c926548ee000d49c37d06f` | 18,765 |
| dependency graph | `f0872ebd732e9002024eb7eee1ecccba00e526a4df761d439e8bf415d154037b` | 1,038 |
| validation receipt | `cf9ac00835fee4d3576a1d90ebe71623fa0d9d84f26dd0fb1c961fbff26c1a0d` | 3,124 |

The store holds 264 distinct SHA-addressed blobs. Identical graph, identity,
frame, link, and simplicial inputs are deduplicated by content rather than
copied under suggestive names.

## Source and dependency separation

The candidate contains:

- a library-only Rust current-meter transcription;
- a library-only exact signed-preimage successor estimator;
- an independent Python current reference;
- a separately authored Python signed-preimage certificate;
- a Python input generator using standard-library code and system MPFR 4.1.0;
- a default-deny rig shell; and
- separate static preflight and negative-byte materializers.

The certificate imports neither generator, Rust/successor, nor current-reference
code. The static dependency graph passes that source-level check. Runtime
independence has not been tested.

## Input fixture materialization

Seventy-four canonical input bundles were materialized:

| Family | Count |
|---|---:|
| C0 identity trace | 1 |
| N0 bare identity, L=2/4/8/16 | 4 |
| N1 dressed identity, L=2/4/8/16 | 4 |
| N2 global G24 | 24 |
| N3 local pure gauge, L=2/4/8/16 | 4 |
| S0 smooth periodic Rz, L=8/16/32 | 3 |
| A0 L=1 parallel adjacency | 1 |
| A1 four outgoing orders | 4 |
| cutoff boundary cases | 6 |
| atan versus atan2 branch case | 1 |
| malformed preflight controls | 7 |
| five successor controls at levels 0/1/2 | 15 |

Smooth frame/link inputs were generated at MPFR precision 256 and rounded once
to binary32. This is fixture construction only; the outward interval
certificate was not computed.

Every fixture ID is the SHA-256 of its canonical input-bundle preimage. Every
bundle declares its deferred runtime fields and `scientific_evidence=false`.

## Planted mutation bytes

All M01–M12 unmutated and mutated byte pairs, canonical operation bytes, and
per-mutation receipts exist. None was evaluated against the rig.

| Mutation | Materialized target | Honesty note |
|---|---|---|
| M01 | frozen `topology.rs` snapshot | source byte flipped only |
| M02 | frozen `frame.rs` snapshot | `mat3_trace` body deleted only |
| M03 | K1 level-0 source orientation | first oriented cell swapped |
| M04 | fixture-generator source | pure-gauge expression replaced |
| M05 | exact-zero numeric policy | tolerance `1/10` planted |
| M06 | ordered-contribution scaffold | structural-only, not estimator output |
| M07 | actual A0 L=1 raw adjacency | parallel destinations deduplicated |
| M08 | independent current-reference source | atan replaced by atan2 |
| M09 | actual K1 simplicial-map payload | elements swapped, declaration retained |
| M10 | catalog-expectation result scaffold | structural-only, certificate not run |
| M11 | default invocation manifest | M10 removed |
| M12 | evaluation-order scaffold | structural-only, prefixes reversed |

The cohort manifest records `predicates_executed=false`,
`mutations_executed_against_rig=false`, and no emitted scientific token.

## Compile and static checks

The following passed:

- `cargo fmt --all -- --check`;
- `cargo check --locked --all-targets`;
- `cargo test --locked --no-run` (test binary built, zero tests executed);
- second-pass `cargo clippy --locked --all-targets -- -D warnings`;
- Python syntax compilation for every candidate program;
- frozen v2.2 Draft 2020-12, 7-positive/15-negative, and exact M01–M12
  target-resolution regressions; and
- candidate static preflight over all fixture and mutation addresses.

The first Clippy pass failed on one `manual_is_multiple_of` parity idiom in the
successor source. The source was changed to `is_multiple_of(2)` and the second
pass succeeded. The failed pass is retained in the validation receipt.

## Built-rig blockers and punches

The frozen v2.2 schema requires runtime-derived fields inside a schema-valid
fixture: current contributions/prefixes/site/reference totals and successor
certificate traces/results. Creating those bytes would have crossed the
program lead's no-estimator order. They are absent rather than forged.

Consequently:

- no v2.2 schema-valid **scientific** fixture manifest exists yet;
- S0 outward interval certificates are absent;
- signed-preimage traces/results are absent;
- K0-STAR-NONCONSTANT has an unreplayed contraction proposal, not a completed
  homotopy certificate;
- M06, M10, and M12 currently attack labeled structural scaffolds; and
- Rust/reference/certificate conformance remains wholly unrun.

These are mandatory built-rig review questions. A referee finding “nothing”
would be a failed review.

## Next legal action

A newly authorized independent built-rig referee must inspect the exact
committed candidate, source dependency boundary, 74 input bundles, all twelve
mutation byte pairs, and the blockers above. The referee may issue FATAL,
PASS-WITH-PUNCHES, or PASS as the evidence warrants, but may not execute the
rig. Only a later program-lead authorization over a separately frozen execution
manifest could permit estimator, certificate, mutation, outcome, or simulation
execution.

