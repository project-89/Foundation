# Normalization-flow obstruction source software review — 2026-08-19

Verdict: **PASS** for exact Candidate
`9eb4c8b9b58cbcaccdd1c9dd3b75cd2eb870be1e62c917f64dbb737748581337`
under WorkSpec
`3c69c81586b95e323f4472e3ca1d4578e4d778d3c4cc06bd84ccfab150c90dd9`.

This is one independent, creditless source-custody software review. It does
not rerun Lean, assert elaboration, grant theorem credit, identify a trained
transformer with the abstract block, or promote LMHYP-0028 scientifically.

## Exact custody audit

The clean authority parent is commit
`114302aee75a1ed431b6125a4f54748c6db0f975`, tree
`fba0eb2cf02c1412e1a07ee6d0c8c67f7f00c923`. Candidate source commit
`10a4ea887a559a01bc65b846b33fe4947291ed0a`, tree
`3b51010bd5cf6ec602765d00d0a900593697b5d4`, changes exactly:

1. `Foundation/Rung0_Substrate/NormalizationFlowObstruction.lean`
2. `experiments/lm_core/reconciliation/v2_receipts/lmw2-916df5b19b76645f16a188bfed9bef3a/STAGE_LMFORMAL_LOHE_OBSTRUCTION_SOURCE.operational.json`

The Lean source is exactly 5,370 bytes with SHA-256
`aa3e86178954706951c5d76de2879db68971c1492ff05a8ad5fc3dc48ac3a1b4`.
The focused receipt is exactly 4,593 bytes with SHA-256
`b328777ae2cd86cdb51fd81d0bc8d30686c26e796472c301bac7b57e3578ec89`;
it records exit code zero and empty stdout/stderr for the exact registered
byte-staging command. Both changed paths are within the WorkSpec and
`LM-CORE-RIG` packet write scopes. Candidate publication commit `bbda74b`
adds only the sealed Candidate object; close commit `ca4c927` adds only its
handoff event. The exact Candidate object digest recomputes and the affected
v2 closure validates with only the expected missing-software-review blocker.

The source contains no `sorry`, `admit`, `axiom`, `unsafe`, or `IO`. This is a
textual source audit only; no Lean command was executed by this reviewer.

## Corrected mathematical boundary

The module does **not** repeat the overbroad LMHYP-0026 inference that merely
containing a non-injective normalization makes a residual block
non-injective. It proves the obstruction only from either:

- explicit non-injectivity of the whole block; or
- `FactorsThrough block normalization` together with non-injectivity of the
  normalization, which formalizes that all output information passes through
  normalization and excludes an injectivity-restoring bypass.

The conclusion is limited to inequality with a time slice of a genuine
two-sided `Flow` on the same unquotiented ambient space. The source explicitly
leaves normalized quotients, differential-algebraic systems, hybrid
projection/reset systems, and genuinely discrete maps open, and it does not
claim that local Lipschitz regularity alone supplies a global backward flow.

## Adversarial result

- Source or receipt substitution: resisted.
- Extra-path or packet-scope smuggling: resisted.
- Placeholder, unsafe, or effectful source escape: resisted.
- LMHYP-0026 overclaim revival: resisted.
- Lean-build or theorem-credit laundering through source custody: resisted.

This PASS permits only a distinct adjudicator to settle the exact source-stage
claim ceiling.
