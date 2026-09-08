# SH-03 / SH-04 source bundle: verified formal components

Three proof owners contain **90 explicitly named theorems**: bounded
prediction-to-phase actuation, finite frozen-epoch trajectory machinery,
and preparatory delayed-label eligibility. They are intended for one later
bulk integration, not three releases. Main, the formal registry, native
WorkSpecs, hypothesis states and capability credit are unchanged.

The exact final proof-source commit is
`e486fda29719d3c571d77b290eba2ad66c5423ce`.

| Owner | Source SHA-256 | Named theorems | All-owned theorem declarations |
|---|---|---:|---:|
| BoundedSuccessorActuation.lean | a1d0cce21db76945c895f2d84163d2b4799ea8414d06623e30e9fe5dac77cd91 | 45 | 68 |
| FiniteSuccessorTrajectories.lean | 1e9e1111863a795f57eb9b2c4059baab009e5de7cf9f02ed2bffcc5bb37b595f | 24 | 57 |
| DelayedSuccessorEligibility.lean | 8c6598666ab223127139a9f8dfe89c7b3d3ec5380cd3207d5daf7b5252d1ecf8 | 21 | 37 |

The rightmost counts include Lean-generated helpers, not additional
independent scientific claims. The same audit also checks 304 inherited
SH-01 and 76 inherited SH-02 declarations: 542 total, all with forbidden=0.
These are owned theorem counts, not the global registered-node count.

## Verification and preserved failures

Final focused builds 022/023/024 all exit 0 with genuinely empty logs.
The unchanged all-owned auditor exits 0 in call 025, taking 289.502142
seconds inside the frozen 300-second cap. Its raw log SHA-256 is
`c87f66dfb92eb15974012b7e10844b33be66c55c78e099a3d97f6d4a045ad357`.
It checks every owned declaration, rejects namespace escapes/new axioms,
and allows only propext, Classical.choice and Quot.sound transitively.

The original attempt used 25 compiler/audit calls: 22 builds and 3 audits.
Calls 001,003,005,007,009,012,016,018,021 failed and remain preserved.
No call timed out. Final verification finished 2793.472180 seconds after
the original begin, inside the single 7200-second/90-call budget. There was
no new attempt, changed tolerance, replacement learning law, copied cache,
parallel compiler or weakened audit. All 25 source-snapshot/log receipts
and the frozen contract/driver/auditor hashes were rehashed by the author
with no mismatch.

The first independent review returned FATAL for the original source because
margin-only admission accepted a phase outside its decoder domain. The
single semantic correction checks domain AND margin and proves rejection
of the actual all-hold-query / errors (0,-1) counterexample. Two strict
namespace-audit failures required proof-script-only cleanup; both failures
and all source deltas remain visible. See AUTHOR_VERIFICATION_FAILURES.md.
The independent corrected recheck returned PASS-with-punches for the exact
final source. Its reserved archive path is
docs/referee_transcripts/SUBSTRATE_HYBRID_SH03_SH04_BUNDLE_2026-09-08.md;
that exact-source verdict is distinct from compiler verification and from
any future release gate.

## What remains open

BUNDLE.md states the complete ceilings. The servo is a named discrete
controller, not autonomous Kuramoto basin routing. Scalar-port disposition
is not full Nursery owner/version/full-device rollback. Kernel trace-law
probability plus pointwise/per-hop physical bridges is not a whole-array
pushforward theorem. Safe execution reads exact phases, and resource bounds
remain conditional on SmallErrors. Lifetime 8 expires at delay 8.

The eight-hop lower bound is only about 0.3937% conditional on successful
acquisition, versus 0.3906% for the untrained kernel. This is not accurate
long-range planning or an oscillator-specific performance advantage.
Delayed labels are **SH-04b preparation**, not useful reward-only or
multi-event structural credit. Full SH-04 and SH-05 advancement remain open.

Next: preserve closed author/reviewer custody and carry all three owners
through one scoped registry/integration/readiness/fused-gate boundary when
the next bulk merge is requested. No full CI, release fuse or main cutover
was consumed in this source-authoring bundle.
