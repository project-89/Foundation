/-
A conditional, discrete, mean-field example. The binary phase restriction, Gibbs
refresh and order of the two substeps are modeling choices. The bonds and living
drift are the existing ones. These lemmas do not assume adiabatic equilibration.
-/
import Foundation.Rung0_Substrate.GibbsMetric
import Foundation.Rung0_Substrate.HellmannFeynman
import Foundation.Rung0_Substrate.JointCoherenceAscent
import Foundation.Rung0_Substrate.ProjectedAscent
import Foundation.Rung0_Substrate.FiniteNonequilibriumFreeEnergy
import Foundation.Rung2_Matter_3D.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds

set_option autoImplicit false
noncomputable section
namespace OscillatorClosure
open Foundation.Rung0 Foundation.Rung0.JointCoherenceAscent Foundation.Bessel
open Foundation.Rung0.CliffordMotherPrimitive
open Foundation.Rung0.FiniteNonequilibriumFreeEnergy
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedCliffordCLR_U1 alignedU1Potential alignedCliffordCLR_U1_eq_clrDrift
    alignedCliffordCLR_U1_is_gradient)

def phase (h : Bool) : ℂ := if h then 1 else Complex.I

theorem phase_rotor (s : Bool) : IsSpinRotor (complexToCl02 (phase s)) := by
  apply complexToCl02_isSpinRotor
  cases s <;> simp [phase]

/-- The alignment table is the actual Clifford scalar pairing on two rotors. -/
theorem bond_table (s t : Bool) :
    cliffordBond traceCl02 1 (complexToCl02 (phase s)) (complexToCl02 (phase t)) =
      if s = t then 1 else 0 := by
  unfold cliffordBond
  rw [reverse_complexToCl02, mul_one, ← map_mul, traceCl02_complexToCl02]
  cases s <;> cases t <;> simp [phase]

/-- Either field can realize the same living drift at prescribed alignment.
The costs and mobilities are different. -/
theorem two_gradients (η r c K : ℝ) (hK : 0 < K) (hr : r ≠ 0) :
    alignedCliffordCLR_U1 η r c K =
      -clrMobility η K * deriv (fun k => clrCost r k - c * k) K ∧
    alignedCliffordCLR_U1 η r c K =
      -η * deriv (alignedU1Potential 1 r c) K := by
  constructor
  · have h : HasDerivAt (fun k => clrCost r k - c * k) (clrCostSlope r K - c * 1) K :=
      (clrCost_hasDerivAt r K hK).sub ((hasDerivAt_id' K).const_mul c)
    rw [alignedCliffordCLR_U1_eq_clrDrift, clrDrift_eq_mobility_form η r c K hK hr, h.deriv]
    ring
  · rw [(alignedCliffordCLR_U1_is_gradient 1 r c K).deriv]
    unfold alignedCliffordCLR_U1
    ring

/-- The corresponding fields in the conditional Boltzmann weights are distinct
at every positive coupling. This is a claim about a single edge, not the sum. -/
theorem field_gap {K : ℝ} (hK : 0 < K) : Real.log (I0 K) < K := by
  have hm : StrictMono zpe :=
    strictMono_of_deriv_pos fun x => by
      rw [(zpe_hasDerivAt x).deriv]
      exact sub_pos.mpr (R0_lt_one x)
  have h := hm hK
  rw [zpe_zero] at h
  exact sub_pos.mp h

/-- A common mobility m maps the negative energy slope in each hidden state
to that state's living drift. The same mobility applied to the marginalized
free energy produces the drift at the Gibbs mean, with all other edges fixed. -/
theorem equilibrium_rate {H : Type*} [Fintype H] [Nonempty H]
    (β η r K m : ℝ) (hβ : 0 < β) (u : ℝ → H → ℝ) (du c : H → ℝ)
    (hd : ∀ i, HasDerivAt (fun k => u k i) (du i) K)
    (hm : ∀ i, m * du i = alignedCliffordCLR_U1 η r (c i) K) :
    -m * deriv (fun k => equilibriumFreeEnergy β (fun i => -u k i)) K =
      alignedCliffordCLR_U1 η r (gibbsMeanOf β (u K) c) K := by
  have g := gibbsFree_hasDerivAt β hβ.ne' u du K hd
  have a := gibbsMeanOf_add β (u K)
      (fun i => (η * R_U1 K) * c i) (fun _ => -(η * (2 * K / r)))
  rw [gibbsMeanOf_smul, gibbsMeanOf_const] at a
  have b : (fun i => (η * R_U1 K) * c i + -(η * (2 * K / r))) =
      fun i => m * du i := by
    funext i
    rw [hm]
    unfold alignedCliffordCLR_U1
    ring
  rw [b, gibbsMeanOf_smul] at a
  unfold equilibriumFreeEnergy gibbsPartition
  simp only [neg_mul_neg]
  rw [g.deriv, neg_div, ← gibbsMeanOf, neg_mul_neg, a]
  unfold alignedCliffordCLR_U1
  ring

/-- In particular the sign of the change in log odds is fixed by the phase preference. -/
theorem edge_log_odds (r c₀ c₁ K : ℝ) :
    alignedU1Potential 1 r c₀ K - alignedU1Potential 1 r c₁ K =
      (c₁ - c₀) * Real.log (Foundation.Bessel.I0 K) := by
  unfold alignedU1Potential
  ring

/-- A row keeps its old state with probability ρ and redraws otherwise.
The first identity is the cross-state detailed balance condition at fixed q.
The second marginalizes a row-vector transition from mass p on true. -/
theorem refresh_balance (p q ρ : ℝ) :
    (1 - q) * ((1 - ρ) * q) = q * ((1 - ρ) * (1 - q)) ∧
    (1 - p) * ((1 - ρ) * q) + p * (ρ + (1 - ρ) * q) = ρ * p + (1 - ρ) * q := by
  constructor <;> ring

/-- Probability of phase true is p. The other phase has mass 1-p. -/
def mix (c₀ c₁ p : ℝ) := (1 - p) * c₀ + p * c₁

def step (h η r c₀ c₁ K p : ℝ) : ℝ :=
  K + h * alignedCliffordCLR_U1 η r (mix c₀ c₁ p) K

/-- Linearity in the alignment is what lets a common coupling evolve by a mean. -/
theorem mean_step (h η r c₀ c₁ K p : ℝ) :
    step h η r c₀ c₁ K p = (1 - p) * (K + h * alignedCliffordCLR_U1 η r c₀ K) +
      p * (K + h * alignedCliffordCLR_U1 η r c₁ K) := by
  unfold step mix alignedCliffordCLR_U1
  ring

def sensitivity (h η c₀ c₁ K : ℝ) := h * η * R_U1 K * (c₁ - c₀)

theorem step_gap (h η r c₀ c₁ K p q : ℝ) :
    step h η r c₀ c₁ K p - step h η r c₀ c₁ K q =
      sensitivity h η c₀ c₁ K * (p - q) := by
  unfold step mix sensitivity alignedCliffordCLR_U1
  ring

theorem sensitive {h η c₀ c₁ K : ℝ} (hh : 0 < h) (hη : 0 < η) (hK : 0 < K)
    (hc : c₁ ≠ c₀) : sensitivity h η c₀ c₁ K ≠ 0 := by
  have hr : 0 < R_U1 K := by
    rw [R_U1_eq_R0]
    exact div_pos (Foundation.Bessel.I1_pos _ hK) (Foundation.Bessel.I0_pos _)
  exact mul_ne_zero (mul_pos (mul_pos hh hη) hr).ne' (sub_ne_zero.mpr hc)

/-- At fixed visible state even an arbitrary common prediction y has this error
floor on two preparations. This includes predictors that read all the other
visible coordinates, provided those are identical in both preparations. -/
theorem one_frame_floor (h η r c₀ c₁ K p q y : ℝ) :
    |sensitivity h η c₀ c₁ K * (p - q)| / 2 ≤
      max |step h η r c₀ c₁ K p - y| |step h η r c₀ c₁ K q - y| := by
  rw [← step_gap h η r]
  have a := abs_sub_le (step h η r c₀ c₁ K p) y (step h η r c₀ c₁ K q)
  rw [abs_sub_comm y] at a
  exact (div_le_iff₀ (by norm_num : (0 : ℝ) < 2)).mpr (by
    linarith [le_max_left |step h η r c₀ c₁ K p - y| |step h η r c₀ c₁ K q - y|,
      le_max_right |step h η r c₀ c₁ K p - y| |step h η r c₀ c₁ K q - y|])

def recover (h η r c₀ c₁ K K' : ℝ) :=
  (K' - step h η r c₀ c₁ K 0) / sensitivity h η c₀ c₁ K

theorem recover_mass {h η c₀ c₁ K : ℝ} (r p : ℝ) (hs : sensitivity h η c₀ c₁ K ≠ 0) :
    recover h η r c₀ c₁ K (step h η r c₀ c₁ K p) = p := by
  unfold recover
  rw [step_gap, sub_zero, mul_comm, mul_div_cancel_right₀ _ hs]

/-- One informative edge at consecutive times suffices. The output edge may
be different. q' is the Gibbs probability at the whole new visible vector. -/
theorem two_frame_update {h η c₀ c₁ K K' : ℝ} (r p ρ q' d₀ d₁ L' : ℝ)
    (hs : sensitivity h η c₀ c₁ K ≠ 0) (hk : K' = step h η r c₀ c₁ K p) :
    step h η r d₀ d₁ L' (ρ * recover h η r c₀ c₁ K K' + (1 - ρ) * q') =
    step h η r d₀ d₁ L' (ρ * p + (1 - ρ) * q') := by
  rw [hk, recover_mass r p hs]

#print axioms phase_rotor
#print axioms bond_table
#print axioms two_gradients
#print axioms field_gap
#print axioms equilibrium_rate
#print axioms edge_log_odds
#print axioms refresh_balance
#print axioms mean_step
#print axioms step_gap
#print axioms sensitive
#print axioms one_frame_floor
#print axioms recover_mass
#print axioms two_frame_update
end OscillatorClosure
