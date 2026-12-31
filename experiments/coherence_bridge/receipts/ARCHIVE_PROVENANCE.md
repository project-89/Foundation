# Coherence Bridge Receipt Archive Provenance

This directory is the canonical public `Foundation` empirical record for the 47-stage Coherence Bridge track (`bridge_audit`, `CB-001`–`CB-016`) and Oscillator Bench `v4.0.3`.

## 1. Verbatim Confirmatory Frontier Archive (`CB-012A`–`CB-016`)

- All per-block JSON receipts, `stage99*.json`, `summary.json`, and `.sha256` sidecars for `cb-012a`, `cb-012b`, `cb-013`, `cb-013b`, `cb-014`, `cb-014b`, `cb-015`, and `cb-016` are archived here verbatim (`177/177` `.sha256` sidecars intact).
- Every locked code, protocol, and Lean file hashed inside each study's `pre_run_bundle_sha256` is preserved byte-identically under `experiments/coherence_bridge/`.
- **Foundation-native audit command:** Run
  ```bash
  python3 experiments/coherence_bridge/verify_foundation_archive.py --require-clean-git
  ```
  This verifies clean Git status on `Foundation`'s `experiments/coherence_bridge/`, all `177/177` `.sha256` sidecars, all eight locked `pre_run_bundle_sha256` digests, and executes all eight confirmatory read-only audits (`CB-012A`–`CB-016`). Six drivers (`dipole_sym_study.py`, `thermo_study.py`, `spin2_gapless_study.py`, `intrinsic_spin2_study.py`, `tension_metric_study.py`, `resonant_energy_study.py`) execute `--audit-only --require-clean-git` natively inside `Foundation`; the two earlier drivers whose locked `get_git_state()` hardcoded the archival `wayfaring` path (`micro_bridge_study.py` for `CB-013` and `bulk5d_study.py` for `CB-013B`) remain **byte-unmodified** on disk so their locked `pre_run_bundle_sha256` digests verify identically, while `verify_foundation_archive.py` supplies an in-memory `Foundation` clean-Git binding during `--audit-only`.

## 2. Historical Early-Campaign Archive (`CB-001`–`CB-011` & `SHA256SUMS`)

- The frozen historical manifest `experiments/coherence_bridge/SHA256SUMS` (`855` entries, originally sealed in `wayfaring @ 839c6de08`) accounts for the early `CB-001`–`CB-011` archive as follows:
  - **`683/683` untouched local entries** (early code, C99 engines, standalone Lean proofs, deterministic checks, and `CB-001`–`CB-011` summary JSON receipts) match `SHA256SUMS` byte-for-byte inside `Foundation`.
  - **`7` historical Markdown narrative/review logs** (`result-008.md`, `result-009.md`, `result-010.md`, `review-008.md`, `review-009.md`, `review-010.md`, `review-011.md`) had private local IDE audit-thread URIs stripped to plain text `(archived audit thread)` during `Foundation` public repository hygiene (exact pre-scrub SHA-256 digests remain preserved verbatim in `wayfaring @ 839c6de08`).
  - **`165` heavy raw early trajectory/block files** (`1` in `cb-006`, `1` in `cb-006b`, `32` in `cb-007`, `32` in `cb-008`, `33` in `cb-009`, `34` in `cb-010`, and `32` in `cb-011`; `1.18 GB` total) are intentionally omitted from `Foundation` so `project-89/Foundation` stays lightweight and fast to clone; all `855/855` entries remain permanently preserved and SHA-256-verified in `wayfaring @ 839c6de08` (`06_intelligence/coherence_lattice/experiments/physics/coherence_bridge/`).

## 3. Paper 07H & Paper 07I Deterministic Figure Inputs

- Every figure in `papers/07h_living_coherence_bridge_and_active_control/` and `papers/07i_living_gravity_frontier_cb012a_cb016/` rebuilds deterministically from files committed inside `Foundation`.
