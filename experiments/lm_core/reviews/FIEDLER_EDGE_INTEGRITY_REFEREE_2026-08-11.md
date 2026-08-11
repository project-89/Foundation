# Fiedler edge-integrity formal candidate — independent software review

Verdict: **PASS**

Work item: `LMFORMAL-0002`  
Candidate introduction commit: `920d30191dbcc561df4e7c843f22d853324348fe`  
Submission event: `20260811T194346Z-LM-CORE-RIG-decision-4134168b0fd8`  
Candidate path: `Foundation/Rung0_Substrate/FiedlerEdgeIntegrity.lean`  
Candidate SHA-256 / bytes: `881eb68b8b0516f3942cc4c2bdc63b1762c9c309282a483379cece45d924d0eb` / `18892`

The reviewer did not author the candidate and performed no scientific run or aggregate integration.

## Mathematical result

The ordered-row Laplacian and one-edge perturbation convention produce exactly
`(v a - v b)^2`; no hidden factor of two enters.  The Hellmann--Feynman calculation is sound:
symmetry cancels the eigenvector-derivative terms, and normalization at `t = 0` fixes the scale.

The specialization to a simple Fiedler eigenpair is not ceremonial.  The one-dimensional
eigenspace premise derives `branch.v 0 = c • f`; the two normalization hypotheses then force
`c^2 = 1`, transferring the branch derivative to the canonical Fiedler edge gap.  Without that
premise the conclusion is false: on equal-weight `K_3`, the positive eigenvalue has multiplicity two,
and a branch vector orthogonal to the perturbed edge can have derivative zero while the chosen
canonical gap-square is positive.

The finite-step corollary refers to the actual `branch.lambda step`.  It proves positivity only under
the explicit strict remainder budget; it neither constructs the eigenbranch nor proves the budget,
connectivity, eigenvalue ordering, routing, learning, or Living Mind capability.

## Mechanical checks

- direct Lean compilation passed against the pinned toolchain and warm dependency cache;
- all six new theorem headlines use only `propext`, `Classical.choice`, and `Quot.sound`;
- no `sorry`, `admit`, new axiom, or unsafe declaration is present;
- replacing the one-dimensional eigenspace clause by `True` makes the proof fail at `hf_simple`;
- removing canonical normalization makes the proof fail at `hf_norm`;
- doubling the edge action breaks the exact pairing and derivative proofs;
- weakening the strict remainder budget to a non-strict one defeats positivity at the boundary;
- substituting `branch.lambda 0` for `branch.lambda step` breaks the actual finite-step seam.

The candidate is suitable for creditless work completion and later, distinct convergence into the
aggregate Foundation import.
