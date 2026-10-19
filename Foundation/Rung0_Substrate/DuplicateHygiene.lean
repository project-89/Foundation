/-
Rung 0 (mathematics, used by the organism's controller) — THE SAME-STIMULUS MERGE BOUNDARY (d202 duplicate hygiene).

THE ORGANISM PIECE (v15 `learner_v015._theta_merge__V010z2`, `combined_arms.DupFreeMixin`): two registers whose keys
were built from n₁ and n₂ observations of the SAME stimulus have expected key overlap `S(n₁) S(n₂)/ρ` (the L1 law's
key-to-key form); a register keyed on a near copy at code overlap c has `c` times that. The merge boundary is the
midpoint of the same-stimulus overlap and the largest overlap among committed memories with different actions (the
near copies the world has shown). d202 frees, when a register commits, every UNCOMMITTED register whose key overlaps it
at or above that boundary: a spare duplicate of the stimulus, which a near copy would otherwise capture with the
original's key (DESIGN 9.15, d199).

WHAT IS PROVEN (kernel-checked; Mathlib + L1Law):
* `keyOverlap_eq_moment_ratio`: `n₁ n₂ ρ / √((n₁ + n₁(n₁−1)ρ)(n₂ + n₂(n₂−1)ρ)) = S(n₁) S(n₂)/ρ`: E⟨K₁, K₂⟩ = n₁ n₂ ρ and
  E|K_i|² = n_i + n_i(n_i − 1)ρ for unit observations whose distinct pairs overlap ρ.
* `copyOverlap_eq`: for a copy whose observations overlap the original's `c ρ` on average, the ratio is `c S(n₁)S(n₂)/ρ`.
* `mergeBoundary_separates`: with `same = S(n₁)S(n₂)/ρ > 0`, a copy at `0 ≤ c < 1` and the boundary
  `θ = (same + c·same)/2`, `c·same < θ < same`: at the expected overlaps the rule frees a same-stimulus spare and keeps
  every copy at or below the observed near-copy overlap. Nothing is tuned: both ends are the L1 law and the world's
  own near copies.

SCOPE: expected overlaps, as `L1Law`; the sampling spread is not modelled.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.L1Law

namespace Foundation.Rung0.DuplicateHygiene

open Foundation.Meta Foundation.Rung0.L1Law

/-- **THE KEY-TO-KEY L1 LAW.** Two same-stimulus keys of `n₁` and `n₂` observations: moment ratio `= S(n₁)S(n₂)/ρ`. -/
theorem keyOverlap_eq_moment_ratio (ρ : ℝ) (n₁ n₂ : ℕ) (h₁ : 1 ≤ n₁) (h₂ : 1 ≤ n₂) (hρ0 : 0 < ρ) (hρ1 : ρ ≤ 1) :
    ((n₁ : ℝ) * n₂ * ρ) / Real.sqrt ((n₁ + n₁ * (n₁ - 1) * ρ) * (n₂ + n₂ * (n₂ - 1) * ρ)) =
      sLaw ρ n₁ * sLaw ρ n₂ / ρ := by
  rw [← sLaw_eq_moment_ratio ρ n₁ h₁ hρ0.le hρ1, ← sLaw_eq_moment_ratio ρ n₂ h₂ hρ0.le hρ1]
  have hn₁ : (0 : ℝ) < n₁ := by exact_mod_cast h₁
  have hn₂ : (0 : ℝ) < n₂ := by exact_mod_cast h₂
  have hA₁ : 0 ≤ (n₁ : ℝ) + n₁ * (n₁ - 1) * ρ := by
    have : 0 ≤ (n₁ : ℝ) - 1 := by have : (1 : ℝ) ≤ n₁ := by exact_mod_cast h₁
                                  linarith
    positivity
  rw [Real.sqrt_mul hA₁]
  have hs₁ : 0 < Real.sqrt ((n₁ : ℝ) + n₁ * (n₁ - 1) * ρ) := by
    apply Real.sqrt_pos.mpr
    have : 0 ≤ (n₁ : ℝ) * (n₁ - 1) * ρ := by
      have : 0 ≤ (n₁ : ℝ) - 1 := by have : (1 : ℝ) ≤ n₁ := by exact_mod_cast h₁
                                    linarith
      positivity
    linarith
  have hs₂ : 0 < Real.sqrt ((n₂ : ℝ) + n₂ * (n₂ - 1) * ρ) := by
    apply Real.sqrt_pos.mpr
    have : 0 ≤ (n₂ : ℝ) * (n₂ - 1) * ρ := by
      have : 0 ≤ (n₂ : ℝ) - 1 := by have : (1 : ℝ) ≤ n₂ := by exact_mod_cast h₂
                                    linarith
      positivity
    linarith
  field_simp

/-- **A NEAR COPY'S KEY OVERLAP** is `c` times the same-stimulus value, when the copy's observations overlap the
original's `c ρ` on average. -/
theorem copyOverlap_eq (ρ c : ℝ) (n₁ n₂ : ℕ) (h₁ : 1 ≤ n₁) (h₂ : 1 ≤ n₂) (hρ0 : 0 < ρ) (hρ1 : ρ ≤ 1) :
    ((n₁ : ℝ) * n₂ * (c * ρ)) / Real.sqrt ((n₁ + n₁ * (n₁ - 1) * ρ) * (n₂ + n₂ * (n₂ - 1) * ρ)) =
      c * (sLaw ρ n₁ * sLaw ρ n₂ / ρ) := by
  rw [← keyOverlap_eq_moment_ratio ρ n₁ n₂ h₁ h₂ hρ0 hρ1]
  ring

/-- **THE MERGE BOUNDARY SEPARATES SPARES FROM COPIES.** For `same > 0` and a copy at `0 ≤ c < 1`, the midpoint
`θ = (same + c·same)/2` lies strictly between the copy's overlap and the same-stimulus overlap. -/
theorem mergeBoundary_separates {same c : ℝ} (hs : 0 < same) (hc1 : c < 1) :
    c * same < (same + c * same) / 2 ∧ (same + c * same) / 2 < same := by
  have : c * same < same := by nlinarith
  constructor <;> linarith

/-! ## Registered nodes -/

def node_keyOverlap_eq_moment_ratio : NodeMeta :=
  { decl := ``keyOverlap_eq_moment_ratio, rung := 0, kind := .proven, root := .mathematics,
    title := "The key-to-key L1 law: two same-stimulus keys of n1 and n2 observations have moment ratio S(n1) S(n2)/rho",
    paper := "DuplicateHygiene.lean; v15 learner_v015._theta_merge" }

def node_copyOverlap_eq : NodeMeta :=
  { decl := ``copyOverlap_eq, rung := 0, kind := .proven, root := .mathematics,
    title := "A near copy's key overlap is c times the same-stimulus key overlap",
    paper := "DuplicateHygiene.lean" }

def node_mergeBoundary_separates : NodeMeta :=
  { decl := ``mergeBoundary_separates, rung := 0, kind := .proven, root := .mathematics,
    title := "The merge boundary (midpoint of the same-stimulus and near-copy key overlaps) frees same-stimulus spares and keeps copies, at the expected overlaps (d202 duplicate hygiene)",
    paper := "DuplicateHygiene.lean; v15/combined_arms.DupFreeMixin; DESIGN 9.15" }

end Foundation.Rung0.DuplicateHygiene
