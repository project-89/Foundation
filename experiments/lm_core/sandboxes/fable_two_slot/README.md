# Fable Lane B: two-slot successor memory

This directory is the self-contained confirmatory implementation of audited
Lane B V3. It tests a small symmetric associative memory under explicitly
supplied temporal, slot, cue, teacher, readout, and actuation wires. It does not
claim an N2 revival, and its EP arm is EP-inspired rather than certified EP.

Qualify without consuming the cohort:

    experiments/lm_core/run_exact_python.sh experiments/lm_core/sandboxes/fable_two_slot/tests/test_runner.py

The exact execution command is registered through `researchctl`, which creates
an isolated worktree, a normal builder session, a running activity record, and
an operational receipt. The repository-relative output directory must not
already exist. There are no retries.

Frozen inputs:

- `lane_b_config_v3.json` — SHA-256 `54afa54a3aede273844d4769d481c8e86c262523f1637e7a86297cc0d1972d38`
- `environment_contract.json` — exact CPython 3.12.11 / NumPy 2.2.6 environment
- `execution_contract.json` — preserved superseded executor design evidence;
  it is not the active dispatch contract
