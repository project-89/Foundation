/-
Rung 0 (substrate) — CONDITIONAL SAFE-DIRECTION BARRIER LOGIC.

This file closes one purely logical hole in the quarantined N2/C9 theory scout:
a lower energy enclosure on a sphere is useful only if every continuous escape
path must cross that sphere.  The theorem below supplies exactly that direction
and specializes it to a positive quadratic enclosure on a closed ball.

HONEST SCOPE: no C9 or full-N1 energy is instantiated; no stationary root,
positive Hessian enclosure, radius, decoder margin, second root, continuation,
basin, reachability, or steering witness is constructed.  This is a conditional
path-crossing implication, not C9 feasibility evidence.

HONEST STATUS: proven (kernel checked; no `sorry`, no new axiom).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.CycleWinding

namespace Foundation.Rung0
open Foundation.Meta

/-- Every continuous path from `x0` to a point at distance at least `r`
crosses the radius-`r` sphere.  This is the topological direction missing from
a sampled high chord: it quantifies over an arbitrary continuous escape path,
not over one proposed path. -/
theorem continuousPath_crosses_sphere {E : Type*} [PseudoMetricSpace E]
    {x0 y : E} (gamma : Path x0 y) (r : ℝ) (hr : 0 ≤ r)
    (hy : r ≤ dist y x0) :
    ∃ t : unitInterval, dist (gamma t) x0 = r := by
  let f : unitInterval → ℝ := fun t ↦ dist (gamma t) x0
  have hf : Continuous f := gamma.continuous.dist continuous_const
  have hrange : r ∈ Set.range f := by
    apply intermediate_value_univ (0 : unitInterval) (1 : unitInterval) hf
    constructor
    · simpa [f] using hr
    · simpa [f] using hy
  rcases hrange with ⟨t, ht⟩
  exact ⟨t, ht⟩

/-- Safe-direction escape-barrier theorem.

If every point on the radius-`r` sphere around a root has energy gap at least
`barrier`, then every continuous path from that root to any point outside that
sphere contains a point with at least that energy gap.  The hypothesis is a
*lower* boundary enclosure, so the conclusion cannot be manufactured by a high
sampled chord.

This remains a conditional theorem: it does not construct a full-energy C9
root, validate a sphere enclosure, choose a positive radius, or prove that two
decoded roots lie on opposite sides of the sphere. -/
theorem lowerEscapeBarrier_of_boundary_and_path {E : Type*} [PseudoMetricSpace E]
    (H : E → ℝ) {x0 y : E} (gamma : Path x0 y) (r barrier : ℝ)
    (hr : 0 ≤ r) (hy : r ≤ dist y x0)
    (hboundary : ∀ x, dist x x0 = r → barrier ≤ H x - H x0) :
    ∃ t : unitInterval, barrier ≤ H (gamma t) - H x0 := by
  obtain ⟨t, ht⟩ := continuousPath_crosses_sphere gamma r hr hy
  exact ⟨t, hboundary (gamma t) ht⟩

/-- Ball-local specialization used by a validated strong-convexity enclosure.
Only the closed radius-`r` ball needs the quadratic lower bound; the proof uses
it on the boundary point forced by path crossing. -/
theorem lowerEscapeBarrier_of_ballQuadraticLower {E : Type*}
    [PseudoMetricSpace E] (H : E → ℝ) {x0 y : E} (gamma : Path x0 y)
    (m r : ℝ) (hr : 0 ≤ r) (hy : r ≤ dist y x0)
    (hquad : ∀ x, dist x x0 ≤ r →
      H x0 + m * dist x x0 ^ 2 / 2 ≤ H x) :
    ∃ t : unitInterval, m * r ^ 2 / 2 ≤ H (gamma t) - H x0 := by
  apply lowerEscapeBarrier_of_boundary_and_path H gamma r (m * r ^ 2 / 2)
      hr hy
  intro x hx
  exact isolationBarrier_of_quadraticLower H x x0 m r (hquad x hx.le) hx

/-- Positive safe-direction barrier capstone.  Strictly positive curvature and
radius turn a validated quadratic enclosure on the closed ball into a strictly
positive energy barrier along an arbitrary continuous escape path. -/
theorem positiveLowerEscapeBarrier_of_ballQuadraticLower {E : Type*}
    [PseudoMetricSpace E] (H : E → ℝ) {x0 y : E} (gamma : Path x0 y)
    (m r : ℝ) (hm : 0 < m) (hr : 0 < r) (hy : r ≤ dist y x0)
    (hquad : ∀ x, dist x x0 ≤ r →
      H x0 + m * dist x x0 ^ 2 / 2 ≤ H x) :
    0 < m * r ^ 2 / 2 ∧
      ∃ t : unitInterval, m * r ^ 2 / 2 ≤ H (gamma t) - H x0 := by
  constructor
  · positivity
  · exact lowerEscapeBarrier_of_ballQuadraticLower H gamma m r hr.le hy hquad

def node_positiveLowerEscapeBarrier_of_ballQuadraticLower : NodeMeta :=
  { decl := ``positiveLowerEscapeBarrier_of_ballQuadraticLower, rung := 0, kind := .proven, root := .mathematics,
    title := "A positive quadratic enclosure on a closed ball forces every continuous path escaping its positive radius to encounter a strictly positive gap m*r^2/2",
    paper := "docs/N2_STRICT_MINIMUM_SAFE_BARRIER_2026-07-12.md (conditional path-crossing implication; no C9 root or enclosure witness)" }

end Foundation.Rung0
