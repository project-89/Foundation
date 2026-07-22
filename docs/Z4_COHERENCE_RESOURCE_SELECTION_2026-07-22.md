# Coordination four from finite coherence resources

Date: 2026-07-22  
Lean node: `Foundation/Rung2_Matter_3D/CoherenceResourceSelection.lean`  
Status: kernel theorem with one explicit physical bridge; no empirical or Living Mind rung credit

## 1. Exact result

The new route does **not** derive coordination four from balance, unit bond lengths,
isotropic response, and three-dimensional spanning alone. Those conditions admit both the
tetrahedral four-star and the octahedral six-star.

Instead, it makes a finite-resource selection principle explicit. If a positive total coupling
budget `B` is divided equally over `z` bonds, define

\[
J_B(z) = R_0(B/z)^z.
\]

Here `R₀` is the already-kernelized von Mises coherence response. Lean proves that for every
`B > 0` and positive integers `n < m`,

\[
J_B(m) < J_B(n).
\]

A coherent spanning star in three dimensions needs at least four bonds, and the normalized
tetrahedral star shows that four is feasible. Therefore, among coherent spanning stars, any
maximizer of `J_B` has exactly `z = 4`.

This result contains no numerical BKT coupling and assumes no `z < 6` corridor. The old upper
corridor becomes a corollary once the resource-selection premise is supplied.

## 2. Why the old premises were insufficient

The file constructs the exact octahedral star

\[
\{+e_1,-e_1,+e_2,-e_2,+e_3,-e_3\}.
\]

Lean verifies that one and the same six-vector object is:

- unit-normalized;
- balanced;
- isotropically tight with response `(6/3) I`;
- nonempty; and
- spanning in three dimensions.

The theorem `coherentSpanningCoordination_six` is therefore a machine-checked counterexample to
any claim that those geometric coherence-response conditions alone force `z = 4`. This is the
load-bearing falsifier: removing the new resource objective restores a real `z = 6` model.

## 3. Why the score decreases

For `0 < n < m` and `B > 0`, budget division gives

\[
B/m < B/n.
\]

The existing Foundation kernel proves that `R₀` is strictly increasing for nonnegative coupling
and that at positive coupling

\[
0 < R_0(K) < 1.
\]

Writing `a = R₀(B/m)` and `b = R₀(B/n)` therefore gives `0 < a < b < 1`. The strict comparison is

\[
a^m < a^n < b^n.
\]

This is theorem `fixedBudgetJointCoherence_strictAnti`. It uses no fitted threshold, no selected
integer, and no critical-coupling value.

## 4. The selector theorem

`IsCoherentSpanningCoordination z` requires a single homogeneous star with the five properties
listed in §2. `IsFixedBudgetJointCoherenceOptimal B z` additionally says that its coordination
maximizes `J_B` over every geometrically admissible coordination.

The selector has three load-bearing parts:

1. `coherentSpanningCoordination_ge_four`: the existing three-dimensional rank argument forces
   every admissible coordination to satisfy `4 ≤ z`;
2. `coherentSpanningCoordination_four`: the normalized tetrahedron proves that `z = 4` is actually
   admissible, rather than merely a lower bound;
3. `fixedBudgetJointCoherence_strictAnti`: every larger positive coordination has a strictly
   smaller score.

Together they prove:

```text
fixed_budget_joint_coherence_optimal_forces_z4
  (B > 0)
  (z maximizes J_B over coherent spanning stars)
  : z = 4
```

The corollary `fixed_budget_joint_coherence_optimal_lt_six` proves the previously imported
`z < 6` conclusion from the same explicit premise.

## 5. Evidence and scope ledger

| Statement | Status |
|---|---|
| `R₀(B/z)^z` strictly decreases with positive integer `z` at fixed `B > 0` | proven in Lean |
| The normalized tetrahedral four-star is unit, balanced, tight, and spanning | proven in Lean |
| The octahedral six-star is also unit, balanced, tight, and spanning | proven in Lean; falsifies geometry-only selection |
| Maximizing `J_B` over admissible stars forces `z = 4` | proven in Lean, conditional on the stated objective |
| A physical lattice must optimize the product `R₀(B/z)^z` | explicit physical hypothesis; not derived here |
| Shared bonds behave as independent probabilities | not assumed and not claimed |
| `K_BKT = 2/π` follows | not addressed |
| The fine-structure constant follows | not addressed |
| A Living Mind capability or rung closes | not claimed |

The product should be read as a homogeneous **joint-coherence objective**, not silently as a
probability. `R₀` is an order parameter, and bonds sharing a center may be correlated. A future
physical derivation must explain why simultaneous viability composes multiplicatively, or replace
`J_B` with a correlated joint functional and prove the same strict resource penalty.

## 6. Falsifiers and next bridge

The selector fails as a physical explanation if any of the following occurs:

1. the correct joint-coherence functional is not decreasing with coordination under a fixed total
   resource budget;
2. correlations between incident bonds reverse the product penalty;
3. the physical system does not optimize joint coherence over admissible local stars; or
4. the coupling resource is per-bond rather than fixed per center, so increasing `z` does not dilute
   each bond.

The smallest next theorem is therefore not another integer squeeze. It is a composition bridge:
derive, from an explicit local stochastic or free-energy model, a joint viability functional whose
homogeneous specialization is `R₀(B/z)^z` (or is bounded above by a strictly decreasing function of
`z`). Until that bridge is proved or measured, the honest label is:

> `z = 4` is no longer an imported integer inside the fixed-resource joint-coherence model, but the
> model-to-physics composition law remains an explicit frontier.

