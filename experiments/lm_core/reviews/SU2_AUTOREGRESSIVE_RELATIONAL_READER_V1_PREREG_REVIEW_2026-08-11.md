# SU(2) autoregressive relational reader v1 — preregistration review

Date: 2026-08-11
Reviewer actor: `fresh-lm-core-software-referee`
Reviewed base: `a5c4a26690d6a42819bb3ff4d31badcefd1b92eb`
Reviewed artifact: `experiments/lm_core/protocols/SU2_AUTOREGRESSIVE_RELATIONAL_READER_V1.md`
Artifact SHA-256: `db19f4c657f069bec5997b848e9065cd92210819fd728475cbae78a1b485dc43`
Artifact size: 35,168 bytes / 727 lines
Verdict: **PASS**

## Scope

This PASS makes the exact design eligible for implementation review only. It authorizes no runner execution and establishes no storage, retention, routing, planning, integration, rung, or Living Mind capability.

## Load-bearing checks

- The task is a fresh `L=3` held-out-token and held-out-geometry reader qualification. The true order, permutation index, answer-conditioned candidate list, pristine carrier, and evaluator truth are unavailable at inference.
- Training and evaluation use separate root lineages. Evaluation roots are released only after training terminates, the fitted weights and their digest are frozen, and the trainer process is dead.
- The reader is autoregressive and non-factorial by contract. Its complete preprocessing and inference census forbids permutation tables, label indexes, dense permutation graphs, neighbor graphs, and hidden exhaustive candidate work.
- Quaternion convention, multiplication order, carrier formation, canonical decoded order, binary64 evaluation order, optimizer, stopping law, and RNG domain are frozen.
- `GLOROT` is included in the exhaustive counter-stream inventory and is legal only for the sole root-scoped `MODEL_INIT` and `PLANT_MODEL_INIT` streams.
- `ORDER_SHUFFLE` is bounded to attempts `0..4095`; exhaustion yields `RUN_INVALID` with no replacement or continued draw.
- Token validation uses the exact left-fold binary64 squared norm `n2`, then `abs(n2 - 1.0) <= 0x1.0p-49`. One upward ulp at `1.0` is defined as `2^-52`; no square-root or local-ulp ambiguity remains.
- The U(1) null uses exact modular integer accumulation before the frozen conversion step, while all six nuisance carriers are byte-identical across matched arms.
- MAIN and PLANT resource envelopes are separate and exact. A hostile evaluator-decoy must be rejected, and total verdict precedence makes instrument, severance, and resource failures dominate any positive score.

## Hostile review history

Earlier drafts were rejected for evaluation-root leakage, underspecified numerical and RNG semantics, ambiguous output order, a non-exact U(1) control, mismatched resource ceilings, incomplete verdict precedence, an omitted initialization stream, an unbounded shuffle loop, and ambiguous norm tolerance. The final bytes close those defects without changing the scientific question.

## Remaining hard stops

A separate builder may implement only these frozen bytes. The implementation, exact command, resource census, severance, planted control, and all negative arms require a distinct built-software review before any geometry or scoring execution. Failure of a prerequisite is a terminal design outcome, not permission to tune.
