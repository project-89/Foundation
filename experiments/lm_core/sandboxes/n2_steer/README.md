# N2 steering secondary panel

This adapter runs the preregistered `K_int=0.3` secondary from the historical
N2 steering probe while placing its immutable result under LM-CORE-RIG's own
write scope. It changes neither the mechanism nor the frozen parameters.

`--check-only` imports the exact historical module and reports the frozen
coupling without building a catalog or initializing a cohort. `--execute`
requires a new repository-relative output file and calls `run_cell(0.3,
False, output)` exactly once.

The claim ceiling is rung 0: this is disclosed development evidence, not a
feasibility token or proof.
