/-
One conditional field within a living lattice. Couplings are instantaneous
arguments, possibly time-dependent. The bond energy alone supplies neither a
thermal law nor a clock. The density comparisons assume a Boltzmann weight
against a common uniform angular measure, with a supplied normalizer.
-/
import Foundation.Rung0_Substrate.CliffordMotherPrimitive

set_option autoImplicit false
noncomputable section
namespace DirectPhaseField
open Foundation.Rung0 Foundation.Rung0.CliffordMotherPrimitive Foundation.Bessel
open Real Filter Topology

/-- Center at index 0, terminals at angles 0, 0 and π/2. The Mother Primitive
sums ordered pairs, so each undirected edge carries half its weight each way. -/
def weights (k l m : ℝ) : Fin 4 → Fin 4 → ℝ :=
  ![![0, k/2, l/2, m/2], ![k/2, 0, 0, 0], ![l/2, 0, 0, 0], ![m/2, 0, 0, 0]]

def angles (θ : ℝ) : EuclideanSpace ℝ (Fin 4) := WithLp.toLp 2 ![θ, 0, 0, π/2]

/-- Alignment score is the negative of the untwisted Clifford Mother Energy. -/
def score (k l m θ : ℝ) : ℝ :=
  -cliffordMotherEnergy traceCl02 (weights k l m) (fun _ _ => 1)
    (fun i => complexToCl02 (Complex.exp ((angles θ i : ℂ) * Complex.I)))

theorem score_eq (k l m θ : ℝ) :
    score k l m θ = (k + l) * cos θ + m * sin θ := by
  unfold score
  rw [cliffordMotherEnergy_cl02_eq_kuramoto]
  simp [kuramotoEnergy, Fin.sum_univ_four, weights, angles, Real.cos_sub]
  ring

/-- Torque before applying any kinetic coefficient. This is a partial derivative. -/
theorem torque (k l m θ : ℝ) :
    HasDerivAt (score k l m) (m * cos θ - (k + l) * sin θ) θ := by
  rw [show score k l m = fun x => (k + l) * cos x + m * sin x from funext (score_eq k l m)]
  convert ((Real.hasDerivAt_cos θ).const_mul (k + l)).add
    ((Real.hasDerivAt_sin θ).const_mul m) using 1
  ring

/-- A weight at a specified angle. In a continuum its value is a density,
not the probability mass of that angle. -/
def weight (β Z k l m θ : ℝ) : ℝ := exp (β * score k l m θ) / Z

theorem log_ratio (β k l m : ℝ) {Z : ℝ} (hZ : 0 < Z) :
    log (weight β Z k l m 0 / weight β Z k l m (π/2)) = β * (k + l - m) := by
  unfold weight
  rw [div_div_div_cancel_right₀ hZ.ne', ← Real.exp_sub, Real.log_exp, score_eq, score_eq]
  simp
  ring

/-- The alternative J = log I₀ is strictly superadditive at positive arguments:
the gain from adding l to k exceeds the gain from adding l to zero. -/
theorem logI0_superadditive {k l : ℝ} (hk : 0 < k) (hl : 0 < l) :
    log (I0 k) + log (I0 l) < log (I0 (k+l)) := by
  let g : ℝ → ℝ := fun x => log (I0 (k+x)) - log (I0 x)
  have hd (x : ℝ) : HasDerivAt g (R0 (k+x) - R0 x) x := by
    have ha := (hasDerivAt_log_I0 (k+x)).comp x ((hasDerivAt_id' x).const_add k)
    simpa only [g, Function.comp_def, mul_one] using! ha.sub (hasDerivAt_log_I0 x)
  have hm : StrictMonoOn g (Set.Ici 0) := by
    apply strictMonoOn_of_deriv_pos (convex_Ici 0)
    · exact fun x _ => (hd x).continuousAt.continuousWithinAt
    intro x hx
    rw [interior_Ici, Set.mem_Ioi] at hx
    rw [(hd x).deriv]
    exact sub_pos.mpr (R0_strictMonoOn hx.le (add_pos hk hx).le (lt_add_of_pos_left _ hk))
  have h := hm (Set.self_mem_Ici : (0 : ℝ) ∈ Set.Ici 0) hl.le hl
  simp only [g, add_zero, I0_zero, Real.log_one, sub_zero] at h
  linarith

/-- For any positive k,l, some positive m makes the two fields prefer opposite
directions in their density comparison. Z and W may differ. This is a claim at
a given configuration, not a claim about equilibration along a moving path. -/
theorem opposite_preferences {β k l Z W : ℝ} (hβ : 0 < β) (hk : 0 < k) (hl : 0 < l)
    (hZ : 0 < Z) (hW : 0 < W) :
    ∃ m ∈ Set.Ioo 0 (k+l),
      0 < log (weight β Z k l m 0 / weight β Z k l m (π/2)) ∧
      log (weight β W (log (I0 k)) (log (I0 l)) (log (I0 m)) 0 /
        weight β W (log (I0 k)) (log (I0 l)) (log (I0 m)) (π/2)) < 0 := by
  have hs := logI0_superadditive hk hl
  have hc := (hasDerivAt_log_I0 (k+l)).continuousAt
  have hev : ∀ᶠ m in 𝓝[<] (k+l), log (I0 k) + log (I0 l) < log (I0 m) ∧
      m ∈ Set.Ioo 0 (k+l) :=
    ((Filter.Tendsto.eventually hc (lt_mem_nhds hs)).filter_mono nhdsWithin_le_nhds).and
      (Ioo_mem_nhdsLT (add_pos hk hl))
  obtain ⟨m, hm, hmem⟩ := hev.exists
  refine ⟨m, hmem, ?_⟩
  rw [log_ratio _ _ _ _ hZ, log_ratio _ _ _ _ hW]
  exact ⟨mul_pos hβ (sub_pos.mpr hmem.2), mul_neg_of_pos_of_neg hβ (sub_neg.mpr hm)⟩

#print axioms score_eq
#print axioms torque
#print axioms log_ratio
#print axioms logI0_superadditive
#print axioms opposite_preferences
end DirectPhaseField
