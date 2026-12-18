/-
Geometry-coordinated CliffordCLR site capacity and discrete Lyapunov descent.

Lifts the fixed coordination `r = 6` bond step (`Tools/RotorBondStep.lean`) to
arbitrary local 3D geometric coordination `r ≥ 2`, proves the exact interior
supercritical and fast-recovery neighbor-sum thresholds for `B(S) = S/(6+S)`
and `r_interior(S) = 4 + S`, formalizes the absorbing-zero boundary (`K = 0`),
establishes exact fixed-geometry discrete Lyapunov descent with rate `(1 - 1/r)`
via convexity of `log I₀`, and proves variational monotonicity and one-sided
envelope bounds for the equilibrium free energy `V_min(c, r)`.

HONEST SCOPE:
- Exact real-number algebra and fixed-geometry scalar CLR dynamics per site.
- Does not claim convergence of the discrete coupled backbone/rotamer search or
  sequence-only protein folding.
-/
import Foundation.Rung3_Biology.LivingPeptideCliffordRotorsAndKineticAnnealing
import Foundation.Rung0_Substrate.ProjectedAscent

set_option autoImplicit false
noncomputable section
namespace FoldCapacity

open Foundation Foundation.Bessel Foundation.Rung0 Set
open Foundation.Rung0.CliffordMotherPrimitive (R_U1_eq_R0)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedCliffordCLR_U1 alignedCliffordCLR_U1_existsUnique_iff)
open Foundation.Rung3.LivingPeptideCliffordRotorsAndKineticAnnealing
  (edgeClrPotential edgeClrPotential_unique_min_subcrit
   edgeClrPotential_unique_min_supercrit log_I0_zero log_I0_nonneg)

private theorem log_bounds {a b : ℝ} (ha : 0 ≤ a) (hab : a < b) :
    R0 a * (b - a) ≤ Real.log (I0 b) - Real.log (I0 a) ∧
    Real.log (I0 b) - Real.log (I0 a) ≤ R0 b * (b - a) := by
  obtain ⟨x, hx, he⟩ := exists_hasDerivAt_eq_slope (fun k => Real.log (I0 k)) R0 hab
    (fun k _ => (hasDerivAt_log_I0 k).continuousAt.continuousWithinAt)
    (fun k _ => hasDerivAt_log_I0 k)
  have hx0 := ha.trans hx.1.le
  rw [← (eq_div_iff (sub_ne_zero.mpr hab.ne')).mp he]
  exact ⟨mul_le_mul_of_nonneg_right (R0_strictMonoOn ha hx0 hx.1).le (sub_nonneg.mpr hab.le),
    mul_le_mul_of_nonneg_right (R0_strictMonoOn hx0 (ha.trans hab.le) hx.2).le
      (sub_nonneg.mpr hab.le)⟩

/-- Convexity tangent support for `log I₀` on `[0, ∞)` (mirrors `RotorBondStep.log_support`). -/
theorem log_support {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) :
    R0 a * (b - a) ≤ Real.log (I0 b) - Real.log (I0 a) := by
  rcases lt_trichotomy a b with h | h | h
  · exact (log_bounds ha h).1
  · simp [h]
  · linarith only [(log_bounds hb h).2]

/-! ## Section 1: 3D Geometric Coordination Thresholds -/

/-- Smooth local burial fraction from non-local Cα neighbor sum `S ≥ 0`. -/
def burial (S : ℝ) : ℝ := S / (6 + S)

/-- Total 3D coordination for an interior site (`4` local `1 ≤ |j-i| ≤ 2` neighbors + `S`). -/
def coordInterior (S : ℝ) : ℝ := 4 + S

/-- Effective saturated product `B(S) · r_interior(S)` when internal pairing covers burial. -/
def saturatedProduct (S : ℝ) : ℝ := burial S * coordInterior S

theorem interior_supercrit_iff {S : ℝ} (hS : 0 ≤ S) :
    4 < saturatedProduct S ↔ 24 < S ^ 2 := by
  have hden : 0 < 6 + S := by linarith
  unfold saturatedProduct burial coordInterior
  rw [div_mul_eq_mul_div, lt_div_iff₀ hden]
  constructor <;> intro h <;> nlinarith

theorem interior_fast_recovery_iff {S : ℝ} (hS : 0 ≤ S) :
    8 < saturatedProduct S ↔ 52 < (S - 2) ^ 2 := by
  have hden : 0 < 6 + S := by linarith
  unfold saturatedProduct burial coordInterior
  rw [div_mul_eq_mul_div, lt_div_iff₀ hden]
  constructor <;> intro h <;> nlinarith

theorem interior_product_strictMono :
    StrictMonoOn saturatedProduct (Ici (0 : ℝ)) := by
  intro a ha b hb hab
  have ha0 : 0 ≤ a := ha
  have hb0 : 0 ≤ b := hb
  have hda : 0 < 6 + a := by linarith
  have hdb : 0 < 6 + b := by linarith
  unfold saturatedProduct burial coordInterior
  rw [div_mul_eq_mul_div, div_mul_eq_mul_div, div_lt_div_iff₀ hda hdb]
  have hdiff : b * (4 + b) * (6 + a) - a * (4 + a) * (6 + b) =
      (b - a) * (24 + 6 * (a + b) + a * b) := by ring
  have hpos : 0 < (b - a) * (24 + 6 * (a + b) + a * b) :=
    mul_pos (sub_pos.mpr hab) (by nlinarith)
  linarith

/-- Near-zero discrete idle-followed-by-active multiplier beats unity iff `c r (r - 2) > 8 (r - 1)`. -/
theorem discrete_idle_active_gt_one_iff {r c : ℝ} (hr : 2 < r) :
    1 < (1 - 2 / r) * (1 - 2 / r + c / 2) ↔ 8 * (r - 1) < c * r * (r - 2) := by
  have hr0 : 0 < r := by linarith
  have hsq : 0 < r ^ 2 := by positivity
  have hid : (1 - 2 / r) * (1 - 2 / r + c / 2) - 1 =
      (c * r * (r - 2) - 8 * (r - 1)) / (2 * r ^ 2) := by
    field_simp [hr0.ne']
    ring
  constructor <;> intro h
  · have hpos : 0 < (c * r * (r - 2) - 8 * (r - 1)) / (2 * r ^ 2) := by linarith
    have hnum := (div_pos_iff_of_pos_right (by positivity : 0 < 2 * r ^ 2)).mp hpos
    linarith
  · have hpos : 0 < (c * r * (r - 2) - 8 * (r - 1)) / (2 * r ^ 2) :=
      div_pos (by linarith) (by positivity)
    linarith

/-! ## Section 2: General Coordination Discrete CLR Step & Lyapunov Descent -/

/-- Unit-step (`η = 1`) explicit CliffordCLR bond update at arbitrary local coordination `r`. -/
def stepGen (r c K : ℝ) : ℝ := K + alignedCliffordCLR_U1 1 r c K

theorem stepGen_eq (r c K : ℝ) :
    stepGen r c K = K + clrDrift 1 r c K ∧ stepGen r c K = K + c * R0 K - 2 * K / r := by
  unfold stepGen alignedCliffordCLR_U1 clrDrift
  rw [R_U1_eq_R0]
  exact ⟨rfl, by ring⟩

/-- Zero coupling is strictly absorbing regardless of subsequent alignment or coordination. -/
theorem absorbing_zero (r c : ℝ) : stepGen r c 0 = 0 := by
  rw [(stepGen_eq r c 0).2, R0_zero]
  ring

/-- Nonnegativity is preserved for every `r ≥ 2`, including terminal sites with `r = 2`. -/
theorem stepGen_nonneg {r c K : ℝ} (hr : 2 ≤ r) (hc : 0 ≤ c) (hK : 0 ≤ K) :
    0 ≤ stepGen r c K := by
  rw [(stepGen_eq r c K).2]
  have hr0 : 0 < r := by linarith
  have hR : 0 ≤ R0 K := by
    rcases hK.eq_or_lt with rfl | hpos
    · rw [R0_zero]
    · exact (div_pos (I1_pos K hpos) (I0_pos K)).le
  have hterm : 2 * K / r ≤ K := by
    rw [div_le_iff₀ hr0]
    nlinarith
  have hmul : 0 ≤ c * R0 K := mul_nonneg hc hR
  linarith

/-- Strict positivity is preserved whenever `r > 2` and `K > 0`. -/
theorem stepGen_pos {r c K : ℝ} (hr : 2 < r) (hc : 0 ≤ c) (hK : 0 < K) :
    0 < stepGen r c K := by
  rw [(stepGen_eq r c K).2]
  have hr0 : 0 < r := by linarith
  have hR : 0 < R0 K := div_pos (I1_pos K hK) (I0_pos K)
  have hterm : 2 * K / r < K := by
    rw [div_lt_iff₀ hr0]
    nlinarith
  have hmul : 0 ≤ c * R0 K := mul_nonneg hc hR.le
  linarith

/-- Any upper envelope `B ≥ max(K, c r / 2)` is invariant under the discrete update. -/
theorem stepGen_le_bound {r c K B : ℝ} (hr : 2 ≤ r) (hc : 0 ≤ c)
    (hKB : K ≤ B) (hcr : c * r / 2 ≤ B) :
    stepGen r c K ≤ B := by
  rw [(stepGen_eq r c K).2]
  have hr0 : 0 < r := by linarith
  have hR : R0 K < 1 := R0_lt_one K
  have hcR : c * R0 K ≤ c := by
    rcases hc.eq_or_lt with rfl | hcp
    · simp
    · exact (mul_lt_mul_of_pos_left hR hcp).le.trans (by linarith)
  have hstep : K + c - 2 * K / r ≤ B := by
    have h1 : 1 - 2 / r ≥ 0 := by
      have : 2 / r ≤ 1 := (div_le_one hr0).mpr hr
      linarith
    have h2 : (1 - 2 / r) * K ≤ (1 - 2 / r) * B := mul_le_mul_of_nonneg_left hKB h1
    have h3 : (2 / r) * (c * r / 2) ≤ (2 / r) * B :=
      mul_le_mul_of_nonneg_left hcr (by positivity)
    have h4 : (2 / r) * (c * r / 2) = c := by field_simp [hr0.ne']
    have h5 : K + c - 2 * K / r = (1 - 2 / r) * K + c := by ring
    linarith
  linarith

/-- Exact fixed-geometry discrete Lyapunov descent for every `r ≥ 2`, via convexity of `log I₀`. -/
theorem stepGen_descent {r c K : ℝ} (hr : 2 ≤ r) (hc : 0 ≤ c) (hK : 0 ≤ K) :
    edgeClrPotential r c (stepGen r c K) + (1 - 1 / r) * (stepGen r c K - K) ^ 2 ≤
      edgeClrPotential r c K := by
  have hr0 : 0 < r := by linarith
  have hnext := stepGen_nonneg hr hc hK
  have hlog := mul_le_mul_of_nonneg_left (log_support hK hnext) hc
  set Δ := stepGen r c K - K with hΔ_def
  have hstep : stepGen r c K = K + Δ := by linarith
  have hΔeq : Δ = c * R0 K - 2 * K / r := by
    rw [hΔ_def, (stepGen_eq r c K).2]
    ring
  have hcR : c * R0 K = Δ + 2 * K / r := by linarith
  unfold edgeClrPotential
  rw [hstep] at hlog ⊢
  have hquad : (K + Δ) ^ 2 / r - K ^ 2 / r = 2 * K / r * Δ + Δ ^ 2 / r := by
    field_simp [hr0.ne']
    ring
  have hdiff : (K + Δ) ^ 2 / r - c * Real.log (I0 (K + Δ)) -
      (K ^ 2 / r - c * Real.log (I0 K)) =
      (2 * K / r * Δ + Δ ^ 2 / r) - c * (Real.log (I0 (K + Δ)) - Real.log (I0 K)) := by
    linarith
  have hbound : c * (Real.log (I0 (K + Δ)) - Real.log (I0 K)) ≥ (Δ + 2 * K / r) * Δ := by
    have : c * (R0 K * (K + Δ - K)) = (c * R0 K) * Δ := by ring
    rw [hcR] at this
    linarith
  have hcoeff : (1 - 1 / r) * Δ ^ 2 = Δ ^ 2 - Δ ^ 2 / r := by ring
  linarith

theorem stepGen_descent_terminal {r c K : ℝ} (hr : 2 ≤ r) (hc : 0 ≤ c) (hK : 0 ≤ K) :
    edgeClrPotential r c (stepGen r c K) + (1 / 2) * (stepGen r c K - K) ^ 2 ≤
      edgeClrPotential r c K := by
  have h1 := stepGen_descent hr hc hK
  have hinv : 1 / r ≤ 1 / 2 := one_div_le_one_div_of_le (by norm_num) hr
  have hsq : 0 ≤ (stepGen r c K - K) ^ 2 := sq_nonneg _
  nlinarith

theorem stepGen_descent_interior {r c K : ℝ} (hr : 4 ≤ r) (hc : 0 ≤ c) (hK : 0 ≤ K) :
    edgeClrPotential r c (stepGen r c K) + (3 / 4) * (stepGen r c K - K) ^ 2 ≤
      edgeClrPotential r c K := by
  have h1 := stepGen_descent (by linarith : 2 ≤ r) hc hK
  have hinv : 1 / r ≤ 1 / 4 := one_div_le_one_div_of_le (by norm_num) hr
  have hsq : 0 ≤ (stepGen r c K - K) ^ 2 := sq_nonneg _
  nlinarith

/-- Simultaneous site-heterogeneous discrete descent for any collection of sites with `r i ≥ 2`. -/
theorem weighted_descent_gen {ι : Type*} [Fintype ι] (w r c K : ι → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hr : ∀ i, 2 ≤ r i) (hc : ∀ i, 0 ≤ c i) (hK : ∀ i, 0 ≤ K i) :
    (∑ i, w i * edgeClrPotential (r i) (c i) (stepGen (r i) (c i) (K i))) +
      (1 / 2) * (∑ i, w i * (stepGen (r i) (c i) (K i) - K i) ^ 2) ≤
      ∑ i, w i * edgeClrPotential (r i) (c i) (K i) := by
  rw [Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun i _ => ?_
  rw [mul_left_comm (1 / 2 : ℝ) (w i), ← mul_add]
  exact mul_le_mul_of_nonneg_left (stepGen_descent_terminal (hr i) (hc i) (hK i)) (hw i)

/-! ## Section 3: Equilibrium Free Energy, Variational Monotonicity, and Envelope Bounds -/

/-- Global minimizer of `edgeClrPotential r c` on `[0, ∞)`. -/
def MinimizerGen (r c k : ℝ) : Prop :=
  0 ≤ k ∧ ∀ x : ℝ, 0 ≤ x → edgeClrPotential r c k ≤ edgeClrPotential r c x

theorem minimizer_zero_of_subcrit {r c : ℝ} (hr : 0 < r) (hc : 0 ≤ c) (hsub : c * r ≤ 4) :
    MinimizerGen r c 0 := by
  refine ⟨le_rfl, fun x hx => ?_⟩
  rcases hx.eq_or_lt with rfl | hp
  · exact le_rfl
  · exact (edgeClrPotential_unique_min_subcrit hr hc hsub hp).le

theorem minimizer_pos_of_supercrit {r c : ℝ} (hr : 0 < r) (hsup : 4 < c * r) :
    ∃ k, 0 < k ∧ MinimizerGen r c k ∧ edgeClrPotential r c k < 0 := by
  have hc : 0 < c := by nlinarith
  obtain ⟨k, ⟨hk, heq⟩, _⟩ := (alignedCliffordCLR_U1_existsUnique_iff one_pos hr hc).2 hsup
  have huniq := (edgeClrPotential_unique_min_supercrit one_pos hr hc hk heq).1
  have hmin : MinimizerGen r c k := by
    refine ⟨hk.le, fun x hx => ?_⟩
    rcases eq_or_ne x k with rfl | hne
    · exact le_rfl
    · exact (huniq x hx hne).le
  have h0 : edgeClrPotential r c 0 = 0 := by
    unfold edgeClrPotential
    rw [log_I0_zero]
    ring
  have hneg : edgeClrPotential r c k < 0 := by
    rw [← h0]
    exact huniq 0 le_rfl (ne_of_lt hk)
  exact ⟨k, hk, hmin, hneg⟩

theorem exists_minimizer_gen {r c : ℝ} (hr : 0 < r) (hc : 0 ≤ c) :
    ∃ k, MinimizerGen r c k := by
  rcases le_or_gt (c * r) 4 with hsub | hsup
  · exact ⟨0, minimizer_zero_of_subcrit hr hc hsub⟩
  · obtain ⟨k, _, hmin, _⟩ := minimizer_pos_of_supercrit hr hsup
    exact ⟨k, hmin⟩

theorem vmin_nonpos {r c k : ℝ} (hk : MinimizerGen r c k) :
    edgeClrPotential r c k ≤ 0 := by
  have h0 : edgeClrPotential r c 0 = 0 := by
    unfold edgeClrPotential
    rw [log_I0_zero]
    ring
  rw [← h0]
  exact hk.2 0 le_rfl

/-- Exact one-sided variational tangent inequality capturing both `-log I₀(K*)` and `-K*²/r²`. -/
theorem vmin_variational_upper {r₁ r₂ c₁ c₂ k₁ k₂ : ℝ}
    (hk₁ : MinimizerGen r₁ c₁ k₁) (hk₂ : MinimizerGen r₂ c₂ k₂) :
    edgeClrPotential r₂ c₂ k₂ ≤
      edgeClrPotential r₁ c₁ k₁ - (c₂ - c₁) * Real.log (I0 k₁) +
        k₁ ^ 2 * (1 / r₂ - 1 / r₁) := by
  have hle := hk₂.2 k₁ hk₁.1
  have hid : edgeClrPotential r₂ c₂ k₁ =
      edgeClrPotential r₁ c₁ k₁ - (c₂ - c₁) * Real.log (I0 k₁) +
        k₁ ^ 2 * (1 / r₂ - 1 / r₁) := by
    unfold edgeClrPotential
    ring
  linarith

/-- Equilibrium binding free energy is monotone nonincreasing in both credit `c` and coordination `r`. -/
theorem vmin_antitone {r₁ r₂ c₁ c₂ k₁ k₂ : ℝ}
    (hr₁ : 0 < r₁) (hrr : r₁ ≤ r₂) (hcc : c₁ ≤ c₂)
    (hk₁ : MinimizerGen r₁ c₁ k₁) (hk₂ : MinimizerGen r₂ c₂ k₂) :
    edgeClrPotential r₂ c₂ k₂ ≤ edgeClrPotential r₁ c₁ k₁ := by
  have hvar := vmin_variational_upper hk₁ hk₂
  have hlog : 0 ≤ Real.log (I0 k₁) := log_I0_nonneg hk₁.1
  have hc_term : 0 ≤ (c₂ - c₁) * Real.log (I0 k₁) := mul_nonneg (sub_nonneg.mpr hcc) hlog
  have hinv : 1 / r₂ ≤ 1 / r₁ := one_div_le_one_div_of_le hr₁ hrr
  have hr_term : k₁ ^ 2 * (1 / r₂ - 1 / r₁) ≤ 0 :=
    mul_nonpos_of_nonneg_of_nonpos (sq_nonneg k₁) (sub_nonpos.mpr hinv)
  linarith

theorem lag_nonneg_gen {r c K k : ℝ} (hk : MinimizerGen r c k) (hK : 0 ≤ K) :
    0 ≤ edgeClrPotential r c K - edgeClrPotential r c k :=
  sub_nonneg.mpr (hk.2 K hK)

#print axioms interior_supercrit_iff
#print axioms interior_fast_recovery_iff
#print axioms interior_product_strictMono
#print axioms discrete_idle_active_gt_one_iff
#print axioms stepGen_eq
#print axioms absorbing_zero
#print axioms stepGen_nonneg
#print axioms stepGen_pos
#print axioms stepGen_le_bound
#print axioms stepGen_descent
#print axioms stepGen_descent_terminal
#print axioms stepGen_descent_interior
#print axioms weighted_descent_gen
#print axioms minimizer_zero_of_subcrit
#print axioms minimizer_pos_of_supercrit
#print axioms exists_minimizer_gen
#print axioms vmin_nonpos
#print axioms vmin_variational_upper
#print axioms vmin_antitone
#print axioms lag_nonneg_gen
end FoldCapacity
