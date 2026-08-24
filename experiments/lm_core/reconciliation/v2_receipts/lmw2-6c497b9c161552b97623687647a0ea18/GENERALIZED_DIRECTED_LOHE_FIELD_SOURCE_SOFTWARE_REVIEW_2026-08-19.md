# Generalized directed Lohe field source software review — 2026-08-19

Verdict: **PASS** for exact Candidate
`b52701b3aa9d44431cbe4ca1de2076565e36e17b031f14afe2041c8716786333`
under WorkSpec
`80f79fa08fbf8d9857ee38c4df8f06e031963d0d49591eeb93492199431d3b3a`.

This is one independent, creditless source-custody software review. It does
not rerun Lean, assert elaboration, grant theorem credit, identify trained
transformer dynamics, establish exact continuous integration, or promote
LMHYP-0022 scientifically.

## Exact custody audit

The clean authority parent is commit
`e5c9af280767cd92ed22fb4595745ec12d5adcd0`, tree
`1a227759dde1ff53805fdd0584485b904b2751f0`. Candidate source commit
`a7d30e4dd4c1f2dc0d51b5523c708f5e1d288a62`, tree
`824c80d5e7b60fdc20b754a0e4763283cd92e4f9`, changes exactly:

1. `Foundation/Rung0_Substrate/GeneralizedDirectedLoheField.lean`
2. `experiments/lm_core/reconciliation/v2_receipts/lmw2-6c497b9c161552b97623687647a0ea18/STAGE_GENERALIZED_DIRECTED_LOHE_FIELD_SOURCE.operational.json`

The Lean source is exactly 9,732 bytes with SHA-256
`29d51c84d7dd334c7d41fd1a88c9bdc083467eb033e68fea0e136ee40ae94a77`.
The focused operational receipt is exactly 5,588 bytes with SHA-256
`a70170cbec93a1ca99673f3594905bfe4801ad55ddffd47b77de051ced0a3151`;
it records exit code zero and empty stdout/stderr for the exact registered
byte-staging command. Both changed paths are within the WorkSpec and
`LM-CORE-RIG` packet write scopes. Candidate publication commit `14f7a8da`
adds only the sealed Candidate object; close commit `d3d8007` adds only its
handoff event. The Candidate object validates, and the affected v2 closure
has only the expected missing-software-review blocker before this Review.

The source contains no `sorry`, `admit`, `axiom`, `unsafe`, or `IO`. This is a
textual source audit only; no Lean command was executed by this reviewer.

## Mathematical boundary

The source defines a state-dependent directed scalar weight and directed
continuous-linear transport, sums their matrix-coupled write, and applies
the rooted `tangentProj`. Tangency is conditional on a unit token state.

For single-head attention it exposes the exact row-softmax mapping through
`attentionScore Q K` and `attentionWeight Q K`, with the value/output
transport explicitly `O.comp V`. The structural equality is algebra at one
discrete state: projected attention equals the generalized directed field.

The common-isometry statements are correctly conditional. Weight invariance
requires Q and K to intertwine the common isometry; complete write covariance
also requires V and O to intertwine it. The general directed-field covariance
requires explicit weight preservation and transport intertwining. No
unconditional learned-operator gauge law is claimed.

The module header and Node metadata preserve the hard ceiling: no classical
Lohe ODE identity, exact finite-time integration, continuous-depth limit,
trained-transformer theorem, empirical small-error regime, or MLP/local-field
correspondence is asserted.

## Adversarial result

- Source or receipt substitution: resisted.
- Extra-path or packet-scope smuggling: resisted.
- Placeholder, unsafe, or effectful source escape: resisted.
- Unconditional covariance or learned-operator invariance: resisted.
- Exact-integration or trained-transformer claim laundering: resisted.
- Lean-build or theorem-credit laundering through source custody: resisted.

This PASS permits only a distinct adjudicator to settle the exact source-stage
claim ceiling.
