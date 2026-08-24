# Generalized Directed Lohe Field formal review

Verdict: **PASS**, limited to the exact Rung-0 structural claim.

## Frozen custody

- Work: `lmw2-9e09c36768d6a119c31bacc0896ff91e`
- WorkSpec: `f4bef76fa5e35d9e11697243d998e9106e6474657233a9eace6b8d97f848a14f`
- Candidate: `ec536719f7543eba24d5b5c173f87e3ec0c8d3e279da093de68a53ce738544d2`
- Candidate commit/tree: `f78bf7175ed4164145ed913dfa97f9af5b0cb2f6` / `e1555439605200fe3278df8265e0d1a18df6f8c8`
- Candidate parent commit/tree: `d49f60aefe0cc4f264ab6feecccce71ab8095e3a` / `601b1f8e950270e9303cb18f7279997f6957d7af`
- Runtime receipt: `c557417d48a5a48b3361c5394ac9fc00e6dc46b084cd7ff44e90bea7688053de`, passed.
- Durable focused receipt bytes: SHA-256 `68535a0b7888023554aaa92d37c598a3af51808a9e2d0668c6436db29a00de00`, 1,723 bytes.
- Frozen Lean source: SHA-256 `29d51c84d7dd334c7d41fd1a88c9bdc083467eb033e68fea0e136ee40ae94a77`, 9,732 bytes.

The clean-main seal is exact. The Candidate is a sole-parent child of the declared authority commit and changes only the durable focused receipt path. The receipt binds the registered argv `lake --no-cache build Foundation.Rung0_Substrate.GeneralizedDirectedLoheField`, authority commit/tree, expected environment, producer, WorkSpec, zero exit code, and stdout/stderr hashes. The runtime projection independently identifies the passed execution receipt above. This review did not rerun Lean or broad CI.

## Declaration audit

The frozen source defines the directed state-dependent matrix coupling
`sum_j a x i j • B i j (x j)` and defines the generalized directed Lohe field as its `tangentProj` at token `i`.

The reviewed theorem slice establishes:

1. `generalizedDirectedLoheField_tangent`: tangency at unit token states.
2. `transformerAttentionWrite_eq_directedMatrixCoupling`: exact equality between the explicit single-head row-softmax Q/K attention write and directed coupling with transport `O.comp V`.
3. `tangentialAttention_eq_generalizedDirectedLoheField`: exact equality after tangent projection at one discrete state.
4. `tangentialAttention_tangent`: projected attention is tangent at a normalized token state.
5. `generalizedDirectedLoheField_linearIsometryEquiv`: covariance only under explicit transformed-weight equality and transport intertwining premises.
6. `attentionWeight_commonIsometry`, `transformerAttentionWrite_commonIsometry`, and `tangentialAttention_commonIsometry`: the attention specialization only when Q, K, V, and O intertwine the common linear isometry.

The algebra is correctly scoped. The score scaling is explicitly absorbed into Q or K; no reciprocity or symmetry of attention is assumed. The common-isometry results are covariance results under named premises, not unconditional invariance of arbitrary learned operators.

## Adversarial boundary checks

- Source placeholder scan: no `sorry`, `admit`, new `axiom`, or `unsafe` declaration occurs in the frozen module.
- The module claims no exact integration of the classical continuous Lohe equation.
- It claims no continuum limit, local truncation bound, finite-step exact flow, or ODE identification.
- It claims nothing about trained-transformer approximation quality, empirical closure, causal interventions, MLP forcing, capability, or performance.
- Its normalization premise is the mathematical unit-state condition used by `tangentProj`; it makes no generic LayerNorm or RMSNorm equivalence claim.

## Disposition

PASS for the WorkSpec's exact rung-0 structural correspondence and focused Lean elaboration receipt. Grant no stronger dynamics, empirical, integration, LayerNorm, capability, or continuum claim. A distinct decision maker must consume this Review before completion.
