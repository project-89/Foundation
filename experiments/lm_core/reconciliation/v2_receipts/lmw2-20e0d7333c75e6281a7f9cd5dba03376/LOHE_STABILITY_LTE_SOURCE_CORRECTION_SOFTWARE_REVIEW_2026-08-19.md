# Lohe stability and local-error source correction — software review

Verdict: **PASS**, bounded to source custody only.

I independently reviewed WorkSpec `048916aca63e7f51db183ae7b3e82037c18f2e04ec32414a4758e0dd1b46656c` and Candidate `6e2816fc8091985265ad5dee62ac9ca572095e923003014f7691d0afd40ac71c`. The author, producer, and this reviewer are distinct.

## Exact custody

- The Candidate binds clean-main parent `89c434e66a8e41eb85146a2dc5ab5f27b783df91`, source commit `97129cb718f0d52efdfed818d05c8cdd3dd20a4c`, tree `d264ec5ee31bc4af42be0d99e1a90f388b15a975`, and publication commit `4307072f35bc208a7fecae5826197e5770bb239e`.
- Its changed-path inventory is exactly `Foundation/Rung0_Substrate/LoheContinuousDepthLimit.lean` plus the authorized focused command receipt.
- The source preimage is SHA-256 `c9e27cea7b156e7f69f069aefc04261a503ea4504c15a2954519fa78c95959c1`, 8,210 bytes. The staged source is SHA-256 `446fb493379f2a87f8b982aea48af4e17ba9089e200d9b7f3a0342168e975ca4`, 15,798 bytes.
- Focused receipt `207d7fef9c5f1625b215f5bd309607afdc36a37a9c8a1a568104efb31c888a6f` binds the registered byte replacement, exact environment, exit code 0, empty stdout, and empty stderr.
- Failed predecessor WorkSpec `3c4289079704ba49d1dd17f81dd7fe671b5f9d47154e66b97a5963768a357471` has no Candidate. Its failure receipt records `mutation.attempted: false` and remains outside this Candidate's causal inputs.

## Source audit

The patch makes one namespace-opening change, `open NormedSpace`, and adds exactly this six-theorem spine:

1. `norm_normalize_sub_normalize_le_of_one_le`: radial normalization is nonexpansive when both inputs lie outside the unit ball.
2. `one_le_norm_add_smul_of_unit_tangent`: a unit state plus a tangent Euler increment remains outside the unit ball.
3. `normalizedResidualUpdate_dist_le_of_lipschitz`: an explicit pointwise field bound and `0 ≤ h` yield the Euler stability factor.
4. `ode_integral_euler_error_eq`: for a supplied exact integral trajectory, ambient Euler error is the integral of field variation.
5. `ode_ambientEuler_localError_le`: an explicit linear along-trajectory variation bound yields quadratic ambient local error.
6. `normalizedResidualUpdate_ode_localError_le`: triangle composition adds geometric retraction defect to that supplied ambient local-error bound.

It adds exactly two `NodeMeta` values, for the normalized-step stability theorem and the combined local-error theorem. Existing continuous-depth statements are unchanged. Static inspection found no `sorry`, `admit`, new `axiom`, `unsafe`, `IO`, or option-based proof escape. This review deliberately did not rerun Lean or broad CI.

## Claim boundaries

- No ODE solution is constructed; the exact integral identity and integrability are hypotheses.
- No global or trained-transformer Lipschitz constant, softmax regularity theorem, or measured constant is inferred.
- No finite transformer is identified with an exact continuous Lohe flow.
- No formal theorem credit or build qualification is granted at this source stage.
- The generated registry and umbrella integration are not changed by this Candidate.

The Candidate therefore satisfies its correction-only WorkSpec and resists source/receipt substitution, extra-path smuggling, proof escape, premise erasure, claim expansion, and stale failed-attempt credit.
