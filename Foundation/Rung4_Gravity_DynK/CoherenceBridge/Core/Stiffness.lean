/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.Stiffness`
- Milestone: `CB-003E` (Finite-Gibbs susceptibility & <99% pole exclusion)
- Track / Clearinghouse Tier: `Core` (Mode B trunk-intake candidate)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/Stiffness.lean`, sha256 `7609e39c86277432f90f655f622b22f89ad001230d44f89834a3798eb75db1e6`)
- Declarations: `7` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003E. Conditional static response and pole exclusion.

The Gibbs results are exact for a nonempty finite ensemble. At volume V
the base weights are exp(V * u i) and the matched source adds t * X i
to the per-cell exponent u i. Foundation's finite-temperature tilt lemma
provides the normalized derivative. The compact SU(5) integral requires
its own differentiation argument. No mixing, sample accuracy or
identification with a dynamical oscillator spectrum is asserted here.

For a complex coupling mode k = p + i q, real symmetric forms evaluate
as their sums on p and q. The CB-003D regular-pole inequality is a premise
in the final section. G denotes the squared gap, x²+y² the squared pole radius.
-/
import Foundation.Rung0_Substrate.FiniteTempEP
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.Core.Stiffness
noncomputable section
open Finset Foundation.Rung0

/-- The same observable can be computed using a coupling direction z
against B A P, or by applying the transpose source Aᵀ B z to P. -/
theorem matched_source {α β : Type*} [Fintype α] [Fintype β]
    (A : α → β → ℝ) (B z : α → ℝ) (P : β → ℝ) :
    (∑ i, (B i * z i) * ∑ j, A i j * P j) =
      ∑ j, (∑ i, A i j * (B i * z i)) * P j := by
  simp only [Finset.mul_sum, Finset.sum_mul]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => by ring

section FiniteGibbs
variable {ι : Type*} [Fintype ι] [Nonempty ι] {V : ℝ} (u X : ι → ℝ)

/-- Positive tilt of the mean of any fixed observable Y along X. -/
theorem positive_tilt (V : ℝ) (Y : ι → ℝ) :
    HasDerivAt (fun t => gibbsMeanOf V (fun i => u i + t * X i) Y)
      (V * gibbsCov V u Y X) 0 := by
  have h := gibbsTilt_hasDerivAt V u X Y
  have hneg : HasDerivAt (fun t : ℝ => -t) (-1) 0 := (hasDerivAt_id (0 : ℝ)).neg
  have hn : HasDerivAt (fun s => gibbsMeanOf V (fun i => u i - s * X i) Y)
      (-(V * gibbsCov V u Y X)) (-(0 : ℝ)) := by simpa using h
  simpa [Function.comp_def] using hn.comp 0 hneg

/-- Directional feedback for Y = X, retaining the per-cell volume factor. -/
theorem finite_response (V : ℝ) :
    HasDerivAt (fun t => gibbsMeanOf V (fun i => u i + t * X i) X)
      (V * (gibbsMeanOf V u (fun i => X i ^ 2) - (gibbsMeanOf V u X)^2)) 0 := by
  simpa only [gibbsCov, pow_two] using positive_tilt u X V X

def pressure (V t : ℝ) := Real.log (∑ i, Real.exp (V * (u i + t * X i))) / V

/-- Normalizing the log partition by V cancels the first factor of V. -/
theorem pressure_deriv (hV : 0 < V) (t : ℝ) :
    HasDerivAt (pressure u X V) (gibbsMeanOf V (fun i => u i + t * X i) X) t := by
  have hZ : 0 < ∑ i, Real.exp (V * (u i + t * X i)) :=
    Finset.sum_pos (fun _ _ => Real.exp_pos _) Finset.univ_nonempty
  have hd : ∀ i, HasDerivAt (fun s : ℝ => Real.exp (V * (u i + s * X i)))
      (V * (X i * Real.exp (V * (u i + t * X i)))) t := by
    intro i
    have h := (((hasDerivAt_id t).mul_const (X i)).const_add (u i)).const_mul V
    convert h.exp using 1
    simp only [id_eq]
    ring
  have hsum := HasDerivAt.fun_sum (u := Finset.univ) (fun i _ => hd i)
  convert (hsum.log hZ.ne').div_const V using 1
  unfold gibbsMeanOf
  rw [← Finset.mul_sum]
  field_simp
  simp only [mul_comm]

/-- Along the chosen direction the free energy per cell is cost Φ minus
pressure. Its second derivative at zero is bare curvature minus feedback. -/
theorem static_curvature {Φ : ℝ → ℝ} {κ : ℝ} (hV : 0 < V)
    (hd : Differentiable ℝ Φ) (hκ : HasDerivAt (deriv Φ) κ 0) :
    HasDerivAt (deriv (fun t => Φ t - pressure u X V t))
      (κ - V * gibbsCov V u X X) 0 := by
  have he : deriv (fun t => Φ t - pressure u X V t) =
      fun t => deriv Φ t - gibbsMeanOf V (fun i => u i + t * X i) X := by
    funext t
    exact ((hd t).hasDerivAt.sub (pressure_deriv u X hV t)).deriv
  rw [he]
  exact hκ.sub (positive_tilt u X V X)

end FiniteGibbs

section Pole
variable {α : Type*} {H S : α → ℝ} {p q : α} {b G x y : ℝ}

/-- A uniform real Rayleigh bound controls a complex mode via its real and
imaginary parts. The last hypothesis is the projected CB-003D inequality. -/
theorem pole_floor (hr : ∀ z, S z ≤ b * H z) (hk : 0 < H p + H q)
    (hg : 0 < G)
    (hgap : G * (H p + H q - (S p + S q)) ≤ (x^2 + y^2) * (H p + H q)) :
    G * (1 - b) ≤ x^2 + y^2 := by
  apply (mul_le_mul_iff_left₀ hk).mp
  have hs := mul_le_mul_of_nonneg_left (add_le_add (hr p) (hr q)) hg.le
  linarith only [hs, hgap]

/-- Strictly below 99% excludes a regular pole within one tenth of the
gap, including the boundary. Estimating b from data is a separate step. -/
theorem tenth_exclusion (hr : ∀ z, S z ≤ b * H z) (hk : 0 < H p + H q)
    (hg : 0 < G) (hb : 100 * b < 99)
    (hgap : G * (H p + H q - (S p + S q)) ≤ (x^2 + y^2) * (H p + H q)) :
    G < 100 * (x^2 + y^2) := by
  have h := pole_floor hr hk hg hgap
  linarith only [h, mul_lt_mul_of_pos_left hb hg]

end Pole

#print axioms matched_source
#print axioms positive_tilt
#print axioms finite_response
#print axioms pressure_deriv
#print axioms static_curvature
#print axioms pole_floor
#print axioms tenth_exclusion
end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_static_curvature : NodeMeta :=
  { decl := ``static_curvature,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["IMPORTED: Foundation.Rung0_Substrate.FiniteTempEP.gibbsTilt_hasDerivAt; SCOPE: reciprocal SU(5) slab stiffness cancellation", "PROVENANCE: lock-introduced (CB-003E, sha256=7609e39c86277432)"],
    title := "CB-003E [lock-introduced] — Finite-Gibbs effective stiffness curvature kappa - V*Cov",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Stiffness.lean" }

def node_pole_floor : NodeMeta :=
  { decl := ``pole_floor,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["IMPORTED: FiniteTempEP; SCOPE: links stiffness cancellation to slow-mode proximity", "PROVENANCE: lock-introduced (CB-003E, sha256=7609e39c86277432)"],
    title := "CB-003E [lock-introduced] — Pole frequency floor from residual positive slab stiffness",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Stiffness.lean" }

def node_tenth_exclusion : NodeMeta :=
  { decl := ``tenth_exclusion,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["IMPORTED: FiniteTempEP; SCOPE: clock-free CB-003E screen", "PROVENANCE: lock-introduced (CB-003E, sha256=7609e39c86277432)"],
    title := "CB-003E [lock-introduced] — Strict <99% stiffness cancellation excludes pole within 0.1x bath gap",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Stiffness.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.Core.Stiffness
