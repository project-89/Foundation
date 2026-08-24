# Lohe continuous-depth limit formal review

Verdict: **PASS**, bounded to the exact Rung-0 conditional numerical-analysis claim.

## Frozen authority and candidate

- WorkSpec: `9fb4d67365afdcea08ad5845debdbf35d76ce73ad95462476b50f620c757a46b`
- Candidate: `94816fc353c3b50c4870a64be572b30ec21c54a415ece09cfd0b61a874c9a9b4`
- candidate commit/tree: `0f822be1d121172390b96d3d5a3b64ad4325bea6` / `09d6900df23841b1acec9f564f0f615613842931`
- clean authority commit/tree: `3954e7203b49a67041c464467123f5960f995f85` / `72a307bb4c058c26043629883c5c1456813c23be`
- exact source: `Foundation/Rung0_Substrate/LoheContinuousDepthLimit.lean`, SHA-256 `c9e27cea7b156e7f69f069aefc04261a503ea4504c15a2954519fa78c95959c1`, 8,210 bytes

The Candidate is a receipt-only child of its declared clean authority. Its sole changed path is the
registered focused-command receipt, whose bytes, blob, SHA-256, command, environment, authority,
stdout, stderr, and exit status match the Candidate inventory. Both dependency bindings resolve to
complete Decisions at their exact full-length WorkSpec and Decision digests.

## Build evidence

The one registered command was
`lake --no-cache build Foundation.Rung0_Substrate.LoheContinuousDepthLimit`. The trusted run passed
once in 124.026399 seconds with exit code zero, 31,189 stdout bytes at SHA-256
`b161eb76831e33b71b7e49952e6c7699d493f652a71fbbcde37dcf14cb7729ce`, and empty stderr. Runtime
receipt `4e0dc8e219ad6a50f1977ef1076f74419800a231046226c9da46868a654bc044`
records verified copy-on-write `clonefile` cache use, 8,113 verified artifacts, and 8,492 up-to-date
jobs in both source and worktree verification. This review did not rerun Lean or broad CI.

## Theorem-surface audit

The exact source contains no visible `sorry`, `admit`, new `axiom`, or `unsafe` proof escape. It
proves only the encoded chain:

1. the predecessor module's normalization-versus-Euler bound is exposed explicitly as a quadratic
   **geometric retraction defect**, not as ODE local truncation error;
2. supplied step stability and supplied local quadratic reference defect imply a nonautonomous
   one-step error recurrence;
3. the recurrence implies a discrete Grönwall estimate;
4. setting `h = 1/N` with nonnegative uniform constants and zero initial error gives the stated
   `(τ exp L)/N` endpoint bound; and
5. a depth-indexed family satisfying those explicit uniform premises converges in terminal distance
   to its supplied reference path.

The final theorem takes the reference trajectory, stability bound, local defect bound, and uniform
constants as premises. It constructs no exact solution and does not prove that the reference is an
ODE solution. The module does not infer local truncation from the retraction defect, establish
regularity of a transformer-derived field, identify LayerNorm/RMSNorm with the encoded geometry, or
show that any trained finite transformer lies in the residual-depth asymptotic regime.

## Adversarial attacks resisted

- **WorkSpec/source substitution:** full 64-hex digests, exact 8,210-byte source, dependency
  Decisions, and Candidate ancestry agree.
- **Receipt/cache substitution:** the durable receipt and trusted runtime receipt agree on argv,
  environment, authority, output hashes, exit zero, and verified copy-on-write cache state.
- **Proof escape:** no visible kernel-bypassing declaration was found in the frozen source.
- **Claim inflation:** PASS grants conditional stability-plus-consistency error propagation and
  convergence only. It grants no exact ODE existence, no transformer-field regularity, no trained
  transformer convergence, no empirical identification, no integration, and no capability credit.

No punches remain within the registered claim ceiling.
