/-
Rung 0 (substrate) — finite weighted vorticity-gradient algebra.

This file migrates only the domain handoff's first rigorous fluid rung: a finite
real-inner-product identity. It is the chart-local algebra behind writing a
nonzero vorticity vector as `ω = a n`, but the theorem below contains no division
by `a`, no zero-vorticity-set convention, no PDE regularity claim, no numerical
evidence, and no Navier-Stokes existence/regularity consequence.

The essential hypothesis is orthogonality of the direction derivative:
`inner n (dn j) = 0`. Mutation/falsifier: if that premise is removed, take
`V = ℝ`, singleton coordinate type, `a = da = n = dn = 1`. Then
`domega = 2`, so the left side is `4`, while the right side is `1 + 1 = 2`.
-/
import Mathlib
import Foundation.Meta

open scoped BigOperators RealInnerProductSpace

namespace Foundation.Rung0
open Foundation.Meta

/-- The finite algebraic gradient component
`dω_j = (da_j) n + a (dn_j)`. -/
noncomputable def fluidDomega {J V : Type*}
    [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (a : ℝ) (da : J → ℝ) (n : V) (dn : J → V) (j : J) : V :=
  (da j) • n + a • dn j

/-- Pointwise squared-norm expansion. Under `inner n n = 1` and
`inner n (dn j) = 0`, the cross term vanishes exactly. -/
theorem fluidWeightedGradientDecomposition_pointwise {J V : Type*}
    [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (a : ℝ) (da : J → ℝ) (n : V) (dn : J → V)
    (hn : inner ℝ n n = 1) (horth : ∀ j, inner ℝ n (dn j) = 0) (j : J) :
    ‖fluidDomega a da n dn j‖ ^ 2 =
      (da j) ^ 2 + a ^ 2 * ‖dn j‖ ^ 2 := by
  rw [← real_inner_self_eq_norm_sq]
  unfold fluidDomega
  rw [inner_add_add_self]
  have hsym : inner ℝ (dn j) n = 0 := by
    rw [real_inner_comm, horth j]
  simp only [real_inner_smul_left, real_inner_smul_right, hn, horth j, hsym,
    mul_zero, add_zero]
  rw [real_inner_self_eq_norm_sq]
  ring_nf

/-- Finite weighted vorticity-gradient decomposition. This is only finite
inner-product algebra: no division by `a`, no global chart, and no PDE
regularity conclusion. -/
theorem fluidWeightedGradientDecomposition {J V : Type*} [Fintype J]
    [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (a : ℝ) (da : J → ℝ) (n : V) (dn : J → V)
    (hn : inner ℝ n n = 1) (horth : ∀ j, inner ℝ n (dn j) = 0) :
    (∑ j, ‖fluidDomega a da n dn j‖ ^ 2) =
      (∑ j, (da j) ^ 2) + a ^ 2 * (∑ j, ‖dn j‖ ^ 2) := by
  classical
  rw [Finset.sum_congr rfl
    (fun j _ => fluidWeightedGradientDecomposition_pointwise a da n dn hn horth j)]
  rw [Finset.sum_add_distrib, Finset.mul_sum]

/-- The weighted direction term is bounded by the full finite gradient energy.
This is the only inequality extracted here; it has no standalone PDE absorption
or regularity content. -/
theorem fluidWeightedDirectionTerm_le_gradient {J V : Type*} [Fintype J]
    [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (a : ℝ) (da : J → ℝ) (n : V) (dn : J → V)
    (hn : inner ℝ n n = 1) (horth : ∀ j, inner ℝ n (dn j) = 0) :
    a ^ 2 * (∑ j, ‖dn j‖ ^ 2) ≤
      (∑ j, ‖fluidDomega a da n dn j‖ ^ 2) := by
  rw [fluidWeightedGradientDecomposition a da n dn hn horth]
  exact le_add_of_nonneg_left (Finset.sum_nonneg fun j _ => sq_nonneg (da j))

/-- Node record: finite weighted vorticity-gradient decomposition. -/
def node_fluidWeightedGradientDecomposition : NodeMeta :=
  { decl := ``fluidWeightedGradientDecomposition, rung := 0, kind := .proven, root := .unrooted,
    title := "Finite weighted vorticity-gradient algebra: if ⟪n,n⟫=1 and ⟪n,dn_j⟫=0, then ∑‖(da_j)n+a dn_j‖² = ∑(da_j)² + a²∑‖dn_j‖²",
    paper := "docs/FLUID_DYNAMICS_NS_DOMAIN_HANDOFF_2026-07-17.md §6; finite algebra only, no NS regularity claim" }

/-- Node record: finite weighted direction term bounded by total gradient. -/
def node_fluidWeightedDirectionTerm_le_gradient : NodeMeta :=
  { decl := ``fluidWeightedDirectionTerm_le_gradient, rung := 0, kind := .proven, root := .unrooted,
    title := "Finite weighted direction term bound: a²∑‖dn_j‖² ≤ ∑‖(da_j)n+a dn_j‖² under unit-direction and orthogonality hypotheses",
    paper := "docs/FLUID_DYNAMICS_NS_DOMAIN_HANDOFF_2026-07-17.md §6; orthogonality mutation V=ℝ, singleton, all ones gives 4≠2" }

end Foundation.Rung0
