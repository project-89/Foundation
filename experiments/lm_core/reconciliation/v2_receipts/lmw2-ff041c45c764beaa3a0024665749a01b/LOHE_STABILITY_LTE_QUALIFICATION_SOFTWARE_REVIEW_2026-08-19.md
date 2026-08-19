# Lohe stability and local-error qualification — software review

Verdict: **PASS**, bounded to the exact conditional Rung-0 theorem surface.

I independently reviewed WorkSpec `8461aa7e8278daa0896e19d77429f83d3154092e31333eeeb5ad576b130a426f`, Candidate `6d3a0752fbd4a034d5ce6fe72a2cf397371f3b50d1a36b4aa0f3891702ca9801`, and the immutable runtime evidence. The author, producer, and reviewer are distinct. I did not rerun Lean or CI.

## Exact custody and execution

- Candidate parent is clean canonical commit `16f44ba628af2ce627f67186b6d3e019bf9feeba`, tree `22ae584d29f5201bd355d2e9de04b13b995bea9f`.
- Candidate content commit/tree are `367452b4fda763d3870164d68ff41c85f2f777a4` / `8a11b48980ebf7aa374b8e3452ab99a203751fe3`; publication commit is `54bee73bdf7ae9d007d3ff43df0c2fb003441533`.
- Its only changed path is focused receipt `CHECK_LOHE_STABILITY_LTE_EXACT.operational.json`, SHA-256 `b5357ee2cd9fe5b66ddff4d787ed3426c0540f783ed64ecdf0a17e8b3587adb8`, 1,996 bytes. No source or theorem statement changed.
- Runtime receipt `3c6b3c49a5e79dd4631118082c160e05925429a6495264258ea77f3b3d27ba12` and the durable receipt agree on exact argv/environment, exit 0, empty stderr, and stdout SHA-256 `f697ac3250f4ec1f21fbacff1dba7213345a6b5b8e569c9e6f9b83aaeb47f4e8` / 31,104 bytes.
- The runner reports `verified_copy_on_write` with `clonefile`, matching source/worktree cache verification, clean git status, complete lifecycle cleanup, and terminal `Built Foundation.Rung0_Substrate.LoheContinuousDepthLimit` / `Build completed successfully (8509 jobs)` markers. Existing upstream linter warnings are non-fatal and outside this Candidate.
- The command first binds `Foundation/Rung0_Substrate/LoheContinuousDepthLimit.lean` to SHA-256 `446fb493379f2a87f8b982aea48af4e17ba9089e200d9b7f3a0342168e975ca4`, 15,798 bytes, then builds exactly that module under the pinned toolchain.

## Theorem surface and fences

The exact source exposes the exterior-unit-ball normalization lemma, the unit-plus-tangent exterior lemma, normalized-step stability under explicit `0 ≤ h` and pointwise Lipschitz premises, supplied-integral-trajectory Euler error identity, quadratic ambient and normalized local-error bounds, and the existing conditional discrete-Grönwall/inverse-depth convergence chain. Its registered surface remains the geometric defect, normalized-step Lipschitz stability, normalized exact-trajectory local error, inverse-depth endpoint error, and nonautonomous terminal-distance convergence nodes.

No `sorry`, `admit`, new `axiom`, `unsafe`, `IO`, or option-based proof escape appears in the bound source. The proof constructs no ODE solution and infers no field regularity, coefficient interpolation, trained-transformer constant, exact finite-time flow, empirical approximation bound, or capability. “Normalization stability” here is the proved exterior-unit-ball statement, not a global Lipschitz theorem near the origin.

The Candidate therefore satisfies the exact qualification WorkSpec and resists source, command, environment, receipt, cache-mode, theorem-surface, premise-erasure, and claim-expansion substitution.
