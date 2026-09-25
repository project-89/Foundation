# Relocation note

This folder was developed in a session scratch directory on 2026-09-22 and moved here on 2026-09-25
without code changes.
- **Core code:** `negloop/`, `run_stage1.py`, `tests/` and `scripts/` use no absolute paths.
- **Post-hoc analysis scripts** under `results/analysis/` still reference the original scratch
  location. They are kept as a historical record.
- **Frozen preregistration and hashes:** `PREREG_STAGE1_RUN.md` and
  `results/prereg_hashes_stage1.txt`.

Status: a creditless toy development run, not registered through researchctl. Its result: stage 1
does not pass; see `results/analysis/STAGE1_RESULTS.md`.
