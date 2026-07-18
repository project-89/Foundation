# Topology instrument candidate

This directory is the execution-forbidden builder candidate for
`PHY-TOPOLOGY-INSTRUMENT-CONTRACT`.

It contains four deliberately separate implementations:

- `generator/fixture_generator.py` materializes deterministic **input** bytes;
- `reference/current_reference.py` specifies the independent current-meter
  reference but is not invoked in this build;
- `src/current_meter.rs` and `src/successor.rs` are compile-only Rust
  candidates; and
- `reference/independent_certificate.py` specifies the separately authored
  signed-preimage certificate and imports neither generator nor Rust code.

`rig.py` has no scientific launch path in this candidate. It can only explain
the gate. The builder may run `static_preflight.py`, materialize input fixtures,
materialize planted mutation bytes, and compile sources. It may not call any
estimator, certificate, mutation predicate, outcome rule, or simulation.

The frozen v2.2 fixture schema requires runtime-derived contribution traces,
prefixes, site totals, current-reference totals, certificate traces, and
certificate results. Those fields are intentionally absent from this builder
bundle. `fixtures/index.json` records each missing field under
`deferred_runtime_outputs`; no placeholder is represented as evidence.

