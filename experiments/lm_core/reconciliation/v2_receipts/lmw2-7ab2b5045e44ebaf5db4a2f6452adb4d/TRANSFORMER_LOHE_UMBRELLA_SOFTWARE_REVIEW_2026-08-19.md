# Transformer–Lohe umbrella integration V3 — software review

Verdict: **PASS**, narrowly bounded to integration visibility.

Reviewed WorkSpec `a54fc34c42d6664a5d7db52f4fd87fd1ce22ffef674e098753b63ad0e4fe3dfc` and Candidate `5c306951abcbe597d2fce5b7c58f1bfc1e2afdfc98d64e6fa7d47ec19a380370`, independently of the author and producer.

## Bound evidence

- Candidate content commit: `45cd5e1b0a9c7d8ed637e63434a0cdb0d4bcc0d6`; tree: `d97abc66851a04e8d0a861bb4296695f9099d5ca`.
- Candidate publication commit: `8b5929b58c6a5b5ebc683384fb7b4af2d0132608`.
- Clean-main parent: commit `18095282504f268f50d5633ab5e573007614b4d8`; tree `6c176ff4b359cac5045684950705ba4926953943`; porcelain digest is the empty SHA-256.
- Candidate changes exactly three paths: `Foundation.lean`, the declared operational receipt, and `generated/registry.yaml`.
- Their SHA-256 values are respectively `ec967cd6f81fd1f75e8bcb45219e1da659f171cd5fbb7722924999282dde97a4`, `3ac2e2e11201a65a0e90d048a587a98a8955baf8ebd437f295e35cc0008cdf6d`, and `3818a93bd5fae7d6ee7af184adf9c65961aac2c0422260fa6d069c2ee7899db9`.
- Runtime receipt `460fa4d0692561f4ad260a844f8aaa10a310fed8925915955b20d75c9ff185aa` binds the exact registered argv and environment, exit code 0, 0-byte stderr, and 44,672-byte stdout (`95ae7661840a77764e5220917974ea3104ef42a9bbfa6a09b138a5e9de2f5e3d`).
- The durable focused receipt agrees with those values. Runtime stdout contains `Built Foundation`, successful `GenViews`, `355 nodes; all proven nodes ⊆ allowlist, no sorry; rung-clean`, and the terminal `LOHE_UMBRELLA_OK` marker. This review did not rerun Lean or CI.

## Dependency and source audit

All five exact dependency Decisions pass object validation and project to `complete` with no blockers:

- continuous-depth limit: `83bafb9c3445c178b558d167694e6a6aa9882d555034fd989ce5b8acb96dbc67`;
- normalization-flow obstruction: `29637a00ba20e9c66d2ba460dc17dee68cb31b761374bbe08714cee5db4394bb`;
- generalized directed Lohe field: `97185b468a6bfe5e079354463662967fbaaa505f072d162c50fc9d51e95b6f21`;
- normalized residual retraction: `e582740c322ef6510650d778954485c7acdb664a7640c3ee5e4c0b181dc8391a`;
- value-current/residual-power bridge: `b6fe12d3aba0a0bae960e8b4edd845d58ca96ec71a24fb95f256cceee3344e75`.

The Candidate preserves the five frozen source SHA-256 values: `29d51c84…`, `368b8dc6…`, `c9e27cea…`, `aa3e8617…`, and `8d984ba4…` in the WorkSpec order.

## Integration audit

`Foundation.lean` inserts exactly five contiguous imports immediately after `FoldCurrentIntegrity`, in this order: generalized field, normalized residual retraction, continuous-depth limit, normalization-flow obstruction, and value-current bridge. No other umbrella text changes.

The generated registry changes node count from 340 to 355 and adds exactly the fifteen declared theorem rows. Each row is uniquely present as `Foundation.Rung0.*`, `rung: 0`, `kind: proven`, and `sorry: false`. Its generator output states the global allowlist and rung checks passed. No source module, axiom allowlist, theorem statement, or hypothesis file changes in the Candidate.

## Adversarial boundaries

- No exact ambient ODE or exact classical Lohe-flow claim is granted.
- No generic-transformer, trained-model, empirical, MLP-forcing, or capability claim is granted.
- The obstruction remains conditional on actual block-level noninjectivity/factorization; normalization merely occurring inside a residual block is not enough.
- The continuum result remains conditional on its supplied stability, defect, and reference hypotheses.
- The value-current result remains conditional and does not identify the proxy with residual power.
- V1 (`lmw2-f90b37e2f665dfd80ea02b0f738c360c`) remains registered without a Candidate or Decision. V2 (`lmw2-9a86d369c0cdda8f3967b89aae6ce967`) likewise remains registered without credit; failed syntax Candidate `f25b746e…` is not a causal input.

The Candidate therefore satisfies its exact WorkSpec and resists dependency substitution, source substitution, receipt substitution, registry/rung inflation, extra-path mutation, and claim-scope inflation.
