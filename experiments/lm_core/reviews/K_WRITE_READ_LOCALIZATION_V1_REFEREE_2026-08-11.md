# K write/read localization v1 — independent preregistration review

Verdict: **FATAL — NARROW, REPAIRABLE BY A VERSIONED AMENDMENT**

Reviewed work: `LMWORK-0012`  
Reviewed descendant: `6b309c6`  
Candidate commit: `7126412`  
Submission event: `20260811T192304Z-LM-CORE-RIG-decision-36723204317c`  
Candidate path: `experiments/lm_core/protocols/K_WRITE_READ_LOCALIZATION_V1.md`  
Candidate SHA-256 / bytes: `3e30ca3040077e326941e83ac955a8e7ed548974a942da8ab504a86c1959c87d` / `21004`

The reviewer did not author the preregistration, materialize a seed, write a runner, or execute an experiment.

## What passed

The deterministic algebra and accounting are correct:

- the repeated Hadamard key and value codes are unit norm and pairwise orthogonal;
- `P_V (K c_q) = gamma v_r` for the planted and candidate constructions;
- exhaustive balance gives exact chance `4/16 = 1/4`;
- support is `256/2016 = 8/63` unordered bonds;
- each written matrix entry has rational value `+/- 1/80` before binary64 encoding;
- the full symmetric rational squared Frobenius norm is `512/6400 = 2/25`;
- N0, N1, and N2 yield `4/16`, N3 yields `0/16`, and N4 is independent of `r` for a fixed root and key and therefore yields `4/16` while matching support, magnitude, norm, symmetry, and diagonal;
- preregistration custody, explicit zero-delay scope, and non-credit language are honest.

## Fatal findings

1. **Truth severance is asserted, not enforceably tested.** The fresh-process four-field request contract does not bind a deny-by-default operating-system boundary over current directory, environment, inherited descriptors, filesystem, network, process interfaces, and executable/runtime bytes. The current lm_core documentation explicitly says its Python port is not a hostile sandbox.

2. **The evaluator permutation is post-read and therefore tautological.** Permuting truth only after predictions are sealed cannot detect a reader that consumed the original evaluator truth before launch. The replacement must be a pre-read evaluator-decoy counterfactual: launch the reader twice with byte-identical admissible request, K, and cue while external evaluator truth differs, then require the complete reader output, event trace, and process receipt to be byte-identical.

3. **K-dependence is not exclusive K-plus-cue dependence.** Collapse under N4 can coexist with conditional ambient-truth use keyed on planted-carrier structure. The hostile capsule and pre-read counterfactual are both load-bearing.

4. **The numerical contract conflates rational semantics with binary64 identity.** Neither `1/5` nor `1/80` is exactly representable in binary64. A v1.1 amendment must freeze the rational ledger, the required round-to-nearest-ties-to-even bit pattern, and the operation order used by writer and independent replay. Exactness claims must distinguish rational values from encoded floats.

5. **One severance clause has the wrong precedence dependency.** Requiring the candidate C prediction vector to differ from deletion/N4 on exactly `12/16` cells can report `SEVERANCE-INVALID` when the candidate writer simply fails. Bind that perturbation check to planted P, or evaluate it only after C has already passed. State explicitly that under exact writer and reader contracts C equals P, making the final scientific-negative branch unreachable by construction; this remains a mechanism-localization unit gate, not an empirical uncertainty claim.

## Required v1.1 closure

A later immutable amendment must freeze:

- the tested hostile reader capsule and its toolchain/executable receipt;
- the pre-read evaluator-decoy counterfactual;
- exact rational-to-binary64 semantics and operation order;
- corrected severance/verdict dependency;
- removal of trailing whitespace in the successor document.

No seed manifest, runner, qualification, result, evidence transition, integration, or rung credit is authorized by this review.
