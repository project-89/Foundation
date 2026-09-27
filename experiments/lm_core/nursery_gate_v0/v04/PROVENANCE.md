# Provenance of vendored files

`canon_metrics.py` is a byte-identical copy of the canonical coherence-metrics instrument, vendored so
that the registered run is self-contained.

- **Source:** `project89/wayfaring` repository,
  `06_intelligence/coherence_lattice/coherence_lattice/metrics/canon_metrics.py`
- **Last source commit touching it:** `30075d04d67e9aef24a7480ecc90d511ecec1b8b` (2026-08-12)
- **sha256:** `ab6c26c1058dd3deef0613da9f112e3f5ab62d24532c462977955180eafde884`, checked by
  `smoke_test.py`.
- **Canon dials used unchanged:**
  - τ_PLM = 0.30320246 (R0(2/π));
  - τ_PAS = 0.5;
  - β_npd = 0.1 (a named free postulate);
  - activation τ = 0.1.
