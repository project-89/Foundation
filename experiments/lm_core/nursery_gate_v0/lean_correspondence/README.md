# Lean <-> organism correspondence tests

Purpose: for each organism-relevant Lean module (`Foundation/Rung0_Substrate/*.lean`), does the organism code in this
repository (`experiments/lm_core/nursery_gate_v0`) produce what the module's theorems say? One script per Lean module,
`G*/test_<Module>.py`: 51 scripts, 180 rows, in five groups (G1_evidence 3, G2_statistics 5, G3_memory 13, G4_body_ep 16,
G5_successor 14). Each row names the Lean declarations it covers, the organism symbols it calls, the check, a verdict,
the hypothesis gaps and notes; the organism code is imported and called, not re-implemented.

## Verdicts
- MATCH: the organism output agrees with the Lean statement in a check that could have failed.
- PARTIAL: agrees only under stated gaps (Lean hypotheses unmet, bound loose, some claims untestable). A "DESIGN GAP" row is
  a measured shortfall of the organism against its own design target that the Lean never promised, not a Lean violation.
- MISMATCH: the organism contradicts the Lean model (one row: RewardGatedSuccessorCredit row 0, by design: the organism
  depresses on failure, the Lean credit model has no failure branch).
- NOT_IMPLEMENTED: the organism has no counterpart of the Lean concept (inventory, not evidence).
- NOT_TESTABLE: pure algebra or bookkeeping that cannot fail for any organism output (telescoping ledgers, triangle
  inequalities, a proxy fitted from the tested samples), or nothing observable.

## Run
    cd experiments/lm_core/nursery_gate_v0/lean_correspondence
    PY=/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/.venv/bin/python
    nohup $PY run_all.py > /tmp/lean_corr.log 2>&1 &    # all 51 tests, sequential, ~42 min at load ~180 on 10 cores; poll the log
    $PY run_all.py --group G1_evidence                    # a subset (--test Spine too); writes results/summary_subset.json
    $PY run_all.py --update-expected                      # accept the current verdicts (review the git diff first)
    $PY G4_body_ep/test_Spine.py                          # one test alone; its rows land next to it
`run_all.py` is standard library only and launches each test with the venv python (`--python` / `LEAN_CORR_PYTHON`) with
`OMP/OPENBLAS/VECLIB/MKL_NUM_THREADS=1` and `PYTHONDONTWRITEBYTECODE=1`. Tests find the organism code from their own
location; `FOUNDATION_REPO` (repo root, G4) and `NURSERY_SNAPSHOT` (nursery dir) override that. Run on a quiet tree: the
tests import the working-tree modules, and `summary.json` records the git HEAD and the modified tracked files at start.

## Regression contract
`expected_verdicts.json` holds the verdict of every row, keyed by (group, test, row index). `run_all.py` exits 1 if any
verdict differs, a row is missing or new, or a test crashes or times out (the tests themselves exit 0 whenever they run
to completion and nonzero on a crash). A verdict change is therefore a decision: explain it, change the test or the
organism deliberately, rerun, then `--update-expected` and commit the diff. Never edit the json to hide a change.
`results/summary.json` is the latest full run (counts by verdict and group, per-test wall time, verdict changes);
`results/logs/` holds the raw output and is git-ignored.

## What these tests do NOT prove
- Many rows run the real gate / learner code (episode chain, V013d gate arithmetic, EP write) with the oscillator settle
  stubbed or the key match scenario-set, so they certify the discrete layer, not the physics of a settled network.
- Physics rows use small chains (a one-hidden-unit star with exact quadrature, a few dozen units) and few seeds (>= 101);
  they do not show that the trained 64-unit organism behaves that way.
- Lean theorems concern idealised objects (known mu and sigma, orthonormal cues, exact arithmetic). A MATCH is consistency
  on the tested instances within stated tolerances (Monte Carlo rows have sampling error), not a proof about the organism.
- Statements about which came first, the Lean or the organism, are recorded from the design logs, not tested.
