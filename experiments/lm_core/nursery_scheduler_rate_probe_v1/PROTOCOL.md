# Nursery scheduler/rate probe V1 — development contract

Tier: seedless engineering preparation. Architecture: explicitly unassigned.
No registered experiment, scientific run, learning evidence, or credit.
Commit this contract before the implementation and developer checks.

## One question

Does a bounded finite scheduler preserve raw rates when choosing an event,
advancing its clock, and resuming from an event-boundary checkpoint?

For supplied nonnegative rational rates q_i, let Q = sum(q_i). Given an
external rational mark u in [0,1), choose the first channel whose cumulative
rate strictly exceeds u*Q. Given an external positive rational hazard h,
advance time by h/Q. Q=0 is absorbing: consume neither mark nor time.
Zero-rate channels never fire. Channel labels are unique; order is explicit.

These are deterministic transforms of supplied inputs. We do NOT sample a
uniform or exponential law. h is not physical elapsed time. Calling h/Q an
exponential holding time requires a separately validated unit-exponential
source and state-dependent rate provider. No rate row is claimed to be the
Lean learner's physical rate row.

## Fixed checks and stop rule

One initial developer suite, one focused correction if a defect appears; keep
the first failure. No scientific seeds, random draws, assay, or parameter sweep.
At most 64 rows, 32 channels per row, 64 supplied mark/hazard pairs.

1. Unequal-rate row (1,3): exact categorical partition and boundary ownership.
2. Zero rates, all-zero absorption, malformed/negative/float/bool inputs.
3. Multiply every rate by 5: same chosen channel and delay divided by 5.
4. Add outside channel rate 6 to core rate 2: core event probability changes
   from 1 to 1/4, but Q times that probability remains 2. A counterfeit unit
   clock instead gives 1/4 and must be detected. This is an algebraic generator
   check, not a shared pathwise coupling or volume-limit experiment.
5. Distinct channel labels may have the same projected destination: sum their
   raw rates when computing a projected generator; do not silently deduplicate.
6. Explicit frozen rate-row sequence: resumptions at every event boundary agree
   exactly with uninterrupted replay, including a fresh interpreter boundary.
   Reject changed tape identity, changed elapsed time, and malformed offsets.
7. The reference categorical selector uses rational interval membership, not
   the producer's cumulative-search function.

A failing required check blocks this instrument. Passing proves only these
bounded software properties. All test fixtures are public development inputs.
The suite may be repeated only for a new reviewed source/correction obligation,
not as a way to rerun earlier nursery assays.

## Source lineage and missing connection

Base: `a9be0b619ee46ae2572164fbdc09bfc6dee1f81a` (Phase51 main).
`SizeParametricStarChainJointAdaptiveProcessLocalVolumeRateStabilization.lean`
defines `localVolumeAddressedRawRate` without a budget or full-row normalization;
`localVolumeAddressedRawRate_eq` states its thermal energy-increment formula.
`CountableMarkedLocalClocks.lean` supplies mathematical count/mark measures and
independence statements, not an executable PRNG or this scheduler.

The pending `nursery_finite_law_bridge_v1` is an externally addressed update,
not a clock. It is intentionally not imported here and remains unchanged.
Connection requires exact field/phase-to-rate translation, address multiplicity,
budget-stop semantics, and a law-matched entropy source. No Lean or floating-
point refinement, nonexplosion, infinite-volume simulation, or native continual
learning is established by this scaffold.
