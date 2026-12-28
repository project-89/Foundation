import Foundation.Rung0_Substrate.ElasticSlipDrain
import Foundation.Rung0_Substrate.CliffordMotherPrimitive

/-!
# A living circle bond with a rotating connection

θ is a site phase difference, α the oriented link angle, ψ = θ − α.
The two orientations each carry half the bond weight. The strength
uses the exact spine CLR. A free connection can wind on the real lift.
A quadratic spring on that lift is a different, frame-dependent law.

We separate continuous solutions from a matched Euler comparison. The
latter retains the preceding elastic backbone on both arms, changing
only the direction law. Relative equilibrium solves the living law.
Capture and robustness to perturbations are separate questions.
-/

namespace Foundation.Rung0.LivingDirectionalTransport

open Foundation.Meta Foundation.Bessel JointCoherenceAscent
open CliffordMotherPrimitive PacemakerCycle AutonomousElasticSlip
open ElasticCoherenceAscent ElasticSlipDrain Real Filter Set Topology
open scoped Matrix

noncomputable section

def weights (k : ℝ) : Fin 2 → Fin 2 → ℝ := !![0, k/2; k/2, 0]
def twist (a : ℝ) : Fin 2 → Fin 2 → ℝ := !![0, a; -a, 0]
def site (θ : ℝ) : Fin 2 → ℝ := ![θ,0]
def unit (t : ℝ) : ℂ := Complex.exp ((t:ℂ)*Complex.I)

def linkEnergy (θ k a : ℝ) : ℝ :=
  motherEnergy (weights k) (fun i j => !![unit (twist a i j)]) (fun i => !![unit (site θ i)])

/-- The reciprocal pair in both mother primitives, at arbitrary twist. -/
theorem mother_pair (θ k a : ℝ) :
    cliffordMotherEnergy traceCl02 (weights k)
      (fun i j => complexToCl02 (unit (twist a i j))) (fun i => complexToCl02 (unit (site θ i))) =
      linkEnergy θ k a ∧ linkEnergy θ k a = -(k*cos (θ-a)) := by
  unfold linkEnergy motherEnergy cliffordMotherEnergy
  constructor
  · simp only [cliffordBond_cl02_eq_matrixBond]
  · simp only [unit, matrixBond_scalar_eq_cos, bondArg]
    simp [Fin.sum_univ_two,weights,site,twist]
    rw [show -θ + a = -(θ-a) by ring, cos_neg]
    ring

def rotation (a : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![cos a, -sin a; sin a, cos a]

/-- The same alignment is the real planar overlap with a transported
unit axis. The transport is orthogonal with positive orientation. -/
theorem planar_transport (θ a : ℝ) :
    (rotation a)ᵀ * rotation a = 1 ∧ (rotation a).det = 1 ∧
    (![cos θ,sin θ] : Fin 2 → ℝ) ⬝ᵥ (rotation a *ᵥ ![1,0]) = cos (θ-a) := by
  refine ⟨?_,?_,?_⟩
  · ext i j
    fin_cases i <;> fin_cases j <;>
      simp [rotation, Matrix.mul_apply, Fin.sum_univ_two] <;> nlinarith [sin_sq_add_cos_sq a]
  · rw [rotation, Matrix.det_fin_two]
    simp
    nlinarith [sin_sq_add_cos_sq a]
  · simp [Matrix.mulVec, dotProduct, rotation, Fin.sum_univ_two, cos_sub]

def torque (θ k a : ℝ) : ℝ := k*sin (θ-a)
def turn (γ : ℝ → ℝ) (θ k a slope : ℝ) : ℝ := γ k * (torque θ k a - slope)

def capital (r : ℝ) (V : ℝ → ℝ) (θ k a : ℝ) : ℝ :=
  -linkEnergy θ k a - clrCost r k - V a

def production (η r : ℝ) (γ : ℝ → ℝ) (θ k a slope : ℝ) : ℝ :=
  2*(torque θ k a)^2 + (Spine.clr η r⁻¹ (θ-a) k)^2 / clrMobility η k +
    γ k * (torque θ k a - slope)^2

def power (Δ θ k a : ℝ) : ℝ := -Δ * torque θ k a

variable {η r Δ k a z g : ℝ} {γ : ℝ → ℝ}

private lemma mobility_pos (hη : 0 < η) (hk : 0 < k) :
    0 < clrMobility η k := mul_pos hη (R0_pos_lt_self _ hk).1

private lemma square_rate (hη : 0 < η) (hr : 0 < r) (hk : 0 < k) (ψ : ℝ) :
    (Spine.clr η r⁻¹ ψ k)^2 / clrMobility η k =
      Spine.clr η r⁻¹ ψ k * (cos ψ - clrCostSlope r k) := by
  rw [Spine.clr_eq_clrDrift, one_div, inv_inv,
    clrDrift_eq_mobility_form η r _ _ hk hr.ne']
  have hm := mobility_pos hη hk
  field_simp
  ring

/-- Exact continuous joint balance for a differentiable anchor, including
the free case V = 0. The only explicit drive here is detuning. -/
theorem joint_rate {θ K α V : ℝ → ℝ} {t v : ℝ} (hη : 0 < η) (hr : 0 < r)
    (hk : 0 < K t) (hv : HasDerivAt V v (α t))
    (hθ : HasDerivAt θ (phaseRate Δ (θ t - α t) (K t)) t)
    (hK : HasDerivAt K (Spine.clr η r⁻¹ (θ t - α t) (K t)) t)
    (ha : HasDerivAt α (turn γ (θ t) (K t) (α t) v) t) :
    HasDerivAt (fun u => capital r V (θ u) (K u) (α u))
      (production η r γ (θ t) (K t) (α t) v + power Δ (θ t) (K t) (α t)) t := by
  have eq : (fun u => capital r V (θ u) (K u) (α u)) =
      fun u => K u*cos (θ u-α u) - clrCost r (K u) - V (α u) := by
    funext u
    rw [capital, (mother_pair _ _ _).2,neg_neg]
  rw [eq,production,square_rate hη hr hk]
  refine (((hK.mul (hθ.sub ha).cos).sub ((clrCost_hasDerivAt _ _ hk).comp t hK)).sub
    (hv.comp t ha)).congr_deriv ?_
  simp only [Pi.sub_apply,phaseRate,adlerField,turn,power,torque]
  ring

/-- Nonnegative internal production, with phase, strength and direction
all mobile. The signed power in the driven balance is separate. -/
theorem production_nonneg (hη : 0 < η) (hk : 0 < k) (hg : 0 ≤ γ k) (r θ a v : ℝ) :
    0 ≤ production η r γ θ k a v :=
  add_nonneg (add_nonneg (by positivity) (div_nonneg (sq_nonneg _) (mobility_pos hη hk).le))
    (mul_nonneg hg (sq_nonneg _))

/-- Constant local changes of frame. The shift is the difference of the
two site shifts. A moving frame would require velocity corrections. -/
theorem free_gauge (η r Δ θ k a φ : ℝ) (γ : ℝ → ℝ) :
    capital r (fun _ => 0) (θ+φ) k (a+φ) = capital r (fun _ => 0) θ k a ∧
    phaseRate Δ ((θ+φ)-(a+φ)) k = phaseRate Δ (θ-a) k ∧
    Spine.clr η r⁻¹ ((θ+φ)-(a+φ)) k = Spine.clr η r⁻¹ (θ-a) k ∧
    turn γ (θ+φ) k (a+φ) 0 = turn γ θ k a 0 := by
  simp only [capital, (mother_pair _ _ _).2, turn, torque, add_sub_add_right_eq_sub, and_self]

/-! ## Locking in the relative angle -/

def reduced (Δ g k ψ : ℝ) := adlerField Δ ((2+g)*k) ψ

theorem relative_rate (Δ θ k a : ℝ) (γ : ℝ → ℝ) :
    phaseRate Δ (θ-a) k - turn γ θ k a 0 = reduced Δ (γ k) k (θ-a) := by
  unfold phaseRate turn torque reduced adlerField
  ring

/-- Exact instantaneous phase condition at the current K. This alone
says nothing about the sign of the strength velocity. -/
theorem phase_window (hg : 0 ≤ g) (hk : 0 < k) (Δ : ℝ) :
    (∃ ψ, reduced Δ g k ψ = 0) ↔ |Δ| ≤ (2+g)*k :=
  adler_locks_iff (by positivity)

def Locked (η r Δ g k ψ : ℝ) : Prop :=
  reduced Δ g k ψ = 0 ∧ Spine.clr η r⁻¹ ψ k = 0

private lemma force_zero (hη : 0 < η) (hr : 0 < r) (hk : 0 < k) (ψ : ℝ) :
    Spine.clr η r⁻¹ ψ k = 0 ↔ clrCostSlope r k = cos ψ := by
  rw [Spine.clr_eq_clrDrift, one_div, inv_inv, clrDrift_eq_mobility_form _ _ _ _ hk hr.ne']
  simp [(mobility_pos hη hk).ne', sub_eq_zero]

/-- The exact positive relative-equilibrium locus also balances CLR.
The two required trigonometric components must fit on one circle. -/
theorem lock_curve (hη : 0 < η) (hr : 0 < r) (hg : 0 ≤ g) (hk : 0 < k) (Δ : ℝ) :
    (∃ ψ, Locked η r Δ g k ψ) ↔ (Δ/((2+g)*k))^2 + (clrCostSlope r k)^2 = 1 := by
  have pos : 0 < (2+g)*k := by positivity
  have phase (ψ : ℝ) : reduced Δ g k ψ = 0 ↔ Δ/((2+g)*k) = sin ψ := by
    rw [reduced, adlerField, sub_eq_zero, div_eq_iff pos.ne', mul_comm (sin ψ)]
  constructor
  · rintro ⟨ψ,hp,hf⟩
    rw [(phase ψ).mp hp, (force_zero hη hr hk ψ).mp hf, sin_sq_add_cos_sq]
  intro eq
  have slope : 0 < clrCostSlope r k :=
    div_pos (by positivity) (mul_pos hr (R0_pos_lt_self _ hk).1)
  have hb : (Δ/((2+g)*k))^2 ≤ 1 := by linarith [sq_nonneg (clrCostSlope r k)]
  refine ⟨arcsin (Δ/((2+g)*k)), (phase _).mpr (sin_arcsin (by nlinarith) (by nlinarith)).symm,
    (force_zero hη hr hk _).mpr ?_⟩
  rw [cos_arcsin, show 1-(Δ/((2+g)*k))^2 = (clrCostSlope r k)^2 by linarith,
    sqrt_sq slope.le]

/-- Exact work at a free relative equilibrium. The torque is Δ/(2+γ),
and the transport winds at γΔ/(2+γ). The internal gain is paid in full. -/
theorem lock_accounting (hg : 0 ≤ γ k) (hl : Locked η r Δ (γ k) k z) (a : ℝ) :
    torque (z+a) k a = Δ/(2+γ k) ∧
    turn γ (z+a) k a 0 = γ k*Δ/(2+γ k) ∧
    production η r γ (z+a) k a 0 = Δ^2/(2+γ k) ∧
    power Δ (z+a) k a = -(Δ^2/(2+γ k)) := by
  have hn : 0 < 2 + γ k := by positivity
  have ht : torque (z+a) k a = Δ/(2+γ k) := by
    rw [torque,add_sub_cancel_right,eq_div_iff hn.ne']
    have h := hl.1
    unfold reduced adlerField at h
    linarith only [h]
  refine ⟨ht,?_,?_,?_⟩
  · rw [turn,ht]
    ring
  · rw [production,ht,add_sub_cancel_right,hl.2]
    simp only [sq,zero_mul,zero_div,add_zero,sub_zero]
    field_simp
  · rw [power,ht]
    ring

/-- A genuine continuous relative equilibrium with moving phase and link.
No existence theorem is needed: the trajectories are explicit. -/
theorem rotating_solution (hl : Locked η r Δ (γ k) k z) (t : ℝ) :
    let v := γ k * (k*sin z)
    let θ := fun u : ℝ => z+v*u
    let α := fun u : ℝ => v*u
    HasDerivAt θ (phaseRate Δ (θ t - α t) k) t ∧
    HasDerivAt (fun _ : ℝ => k) (Spine.clr η r⁻¹ (θ t - α t) k) t ∧
    HasDerivAt α (turn γ (θ t) k (α t) 0) t := by
  intro v θ α
  have ha : HasDerivAt α v t := by simpa [α] using (hasDerivAt_id' t).const_mul v
  have diff : θ t - α t = z := add_sub_cancel_right _ _
  have vel : turn γ (θ t) k (α t) 0 = v := by rw [turn,torque,diff,sub_zero]
  have h := relative_rate Δ (θ t) k (α t) γ
  rw [vel,diff,hl.1] at h
  rw [diff,hl.2,vel,sub_eq_zero.mp h]
  exact ⟨ha.const_add z,hasDerivAt_const _ _,ha⟩

/-! ## An anchor on the lifted angle -/

/-- A quadratic anchor on the real lift is not periodic in the link angle. -/
def anchor (b a : ℝ) := b/2*a^2

theorem anchor_derivative (b a : ℝ) : HasDerivAt (anchor b) (b*a) a := by
  refine ((hasDerivAt_pow 2 a).const_mul (b/2)).congr_deriv ?_
  norm_num
  ring

/-- Exact anchored rest. The spring balances Δ/2, returning the phase
and strength conditions to the fixed-link curve. -/
theorem anchored_rest {b : ℝ} (hg : 0 < γ k) (θ : ℝ) :
    (phaseRate Δ (θ-a) k = 0 ∧ Spine.clr η r⁻¹ (θ-a) k = 0 ∧
      turn γ θ k a (b*a) = 0) ↔
    Locked η r Δ 0 k (θ-a) ∧ b*a = Δ/2 := by
  have eq : reduced Δ 0 k (θ-a) = phaseRate Δ (θ-a) k := by simp [reduced,phaseRate]
  unfold Locked
  rw [eq,turn,mul_eq_zero,or_iff_right hg.ne',sub_eq_zero]
  unfold phaseRate adlerField torque
  constructor
  · rintro ⟨hp,hk,ha⟩
    exact ⟨⟨hp,hk⟩,by linarith⟩
  rintro ⟨⟨hp,hk⟩,ha⟩
  exact ⟨hp,hk,by linarith⟩

/-- Reversing only the site difference while keeping the oriented tilt
fixed. Both sine factors are necessary. Reversing the link as well restores
reciprocity, so this is not a violation of reciprocal bond symmetry. -/
theorem order_contrast (θ a : ℝ) :
    cos (θ-a) - cos (-θ-a) = 2*sin θ*sin a ∧
    (cos (θ-a) ≠ cos (-θ-a) ↔ sin θ ≠ 0 ∧ sin a ≠ 0) ∧
    cos (-θ- -a) = cos (θ-a) := by
  have d : cos (θ-a) - cos (-θ-a) = 2*sin θ*sin a := by
    rw [cos_sub,cos_sub,cos_neg,sin_neg]
    ring
  refine ⟨d,?_,?_⟩
  · rw [← sub_ne_zero, d]
    simp
  · rw [show -θ- -a = -(θ-a) by ring,cos_neg]

/-- An elastic anchor confines the lifted angle whenever its restoring
force at the wall exceeds the largest bond torque. -/
theorem anchor_confines {θ K α : ℝ → ℝ} {b A B T : ℝ}
    (hA : 0 < A) (hb : B < b*A) (init : |α 0| ≤ A)
    (hK : ∀ u ∈ Icc 0 T, |K u| ≤ B)
    (hg : ∀ u ∈ Icc 0 T, 0 < γ (K u))
    (flow : ∀ u ∈ Icc 0 T, HasDerivAt α (turn γ (θ u) (K u) (α u) (b*α u)) u) :
    ∀ u ∈ Icc 0 T, |α u| ≤ A := by
  let f := fun u => (α u)^2
  let d := fun u => 2*α u*turn γ (θ u) (K u) (α u) (b*α u)
  have der (u) (hu : u ∈ Icc 0 T) : HasDerivAt f (d u) u := by
    refine ((flow u hu).pow 2).congr_deriv ?_
    simp [d]
  have cont : ContinuousOn f (Icc 0 T) := fun u hu => (der u hu).continuousAt.continuousWithinAt
  have right : ∀ u ∈ Ico 0 T, HasDerivWithinAt f (d u) (Ici u) u :=
    fun u hu => (der u (Ico_subset_Icc_self hu)).hasDerivWithinAt
  have startBound : f 0 ≤ A^2 := by unfold f; nlinarith [sq_abs (α 0),abs_nonneg (α 0)]
  have wall := image_le_of_deriv_right_lt_deriv_boundary cont right
    (B := fun _ => A^2) startBound (fun u => hasDerivAt_const u (A^2)) (fun u hu eq => by
      have mem := Ico_subset_Icc_self hu
      change (α u)^2 = A^2 at eq
      have ha : |α u| = A := by nlinarith [sq_abs (α u),abs_nonneg (α u)]
      have tau : |torque (θ u) (K u) (α u)| ≤ B := by
        rw [torque,abs_mul]
        exact (mul_le_of_le_one_right (abs_nonneg _) (abs_sin_le_one _)).trans (hK u mem)
      have low := le_abs_self (α u * torque (θ u) (K u) (α u))
      rw [abs_mul,ha] at low
      have neg : α u * (torque (θ u) (K u) (α u) - b*α u) < 0 := by
        linarith only [low,mul_le_mul_of_nonneg_left tau hA.le,mul_lt_mul_of_pos_left hb hA,
          congrArg (fun z : ℝ => b*z) eq]
      unfold d turn
      linarith only [mul_neg_of_pos_of_neg (hg u mem) neg])
  intro u hu
  have le : (α u)^2 ≤ A^2 := wall hu
  nlinarith [sq_abs (α u), abs_nonneg (α u)]

/-- Bounded travel buys finite phase delay. A constant mismatch on an
arbitrarily long interval cannot exceed twice the strength ceiling. -/
theorem travel_bound {θ K α : ℝ → ℝ} {A B T : ℝ} (ht : 0 ≤ T)
    (hK : ∀ u ∈ Icc 0 T, K u ∈ Icc 0 B)
    (ha : ∀ u ∈ Icc 0 T, |α u| ≤ A)
    (flow : ∀ u ∈ Icc 0 T, HasDerivAt θ (phaseRate Δ (θ u - α u) (K u)) u) :
    (|Δ|-2*B)*T ≤ |(θ T - α T) - (θ 0 - α 0)| + 2*A := by
  have c : ContinuousOn θ (Icc 0 T) := fun u hu => (flow u hu).continuousAt.continuousWithinAt
  have d : DifferentiableOn ℝ θ (interior (Icc 0 T)) :=
    fun u hu => (flow u (interior_subset hu)).differentiableAt.differentiableWithinAt
  have range (u) (hu : u ∈ interior (Icc 0 T)) : deriv θ u ∈ Icc (Δ-2*B) (Δ+2*B) := by
    have mem := interior_subset hu
    rw [(flow u mem).deriv]
    obtain ⟨l,r⟩ := adlerField_bounds Δ (2*K u) (θ u-α u) (by linarith [(hK u mem).1])
    unfold phaseRate
    constructor <;> linarith [(hK u mem).2]
  have h0 := left_mem_Icc.mpr ht
  have hT := right_mem_Icc.mpr ht
  have lo := (convex_Icc 0 T).mul_sub_le_image_sub_of_le_deriv c d
    (fun u hu => (range u hu).1) 0 h0 T hT ht
  have hi := (convex_Icc 0 T).image_sub_le_mul_sub_of_deriv_le c d
    (fun u hu => (range u hu).2) 0 h0 T hT ht
  obtain ⟨a0,b0⟩ := abs_le.mp (ha _ h0)
  obtain ⟨aT,bT⟩ := abs_le.mp (ha _ hT)
  rcases le_total 0 Δ with l | l
  · rw [abs_of_nonneg l]
    linarith [le_abs_self ((θ T - α T) - (θ 0 - α 0))]
  rw [abs_of_nonpos l]
  linarith [neg_le_abs ((θ T - α T) - (θ 0 - α 0))]

/-! ## A survival criterion independent of the anchor law -/

/-- Accumulated signed support less leakage, per unit strength. -/
def net (η r : ℝ) (θ K α : ℝ → ℝ) (T : ℝ) : ℝ :=
  ∫ u in (0:ℝ)..T, η * (R_U1 (K u) / K u * cos (θ u-α u) - 2/r)

/-- Exact boundary for a positive bulk CLR trajectory, including bounded
transport. A permanent floor needs bounded cumulative deficit. Drain needs
deficit tending to infinity. The criteria leave room for intermittent lows. -/
theorem survival_test {θ K α : ℝ → ℝ}
    (hθ : ContinuousOn θ (Ici 0)) (ha : ContinuousOn α (Ici 0))
    (hk : ∀ u ≥ 0, 0 < K u)
    (flow : ∀ u ≥ 0, HasDerivAt K (Spine.clr η r⁻¹ (θ u-α u) (K u)) u) :
    (∀ T ≥ 0, log (K T) = log (K 0) + net η r θ K α T) ∧
    ((∃ ε : ℝ, 0 < ε ∧ ∀ T ≥ 0, ε ≤ K T) ↔
      ∃ L : ℝ, ∀ T ≥ 0, L ≤ net η r θ K α T) ∧
    (Tendsto K atTop (𝓝 0) ↔ Tendsto (net η r θ K α) atTop atBot) := by
  have balance (T : ℝ) (ht : 0 ≤ T) : log (K T) = log (K 0) + net η r θ K α T := by
    have hK : ContinuousOn K (Icc 0 T) := fun u hu =>
      (flow u hu.1).continuousAt.continuousWithinAt
    have inc : Icc 0 T ⊆ Ici 0 := fun _ hu => hu.1
    have cont : ContinuousOn (fun u => η * (R0 (K u) / K u * cos (θ u-α u) - 2/r)) (Icc 0 T) :=
      continuousOn_const.mul ((((continuous_R0.comp_continuousOn hK).div hK
        (fun u hu => (hk u hu.1).ne')).mul (continuous_cos.comp_continuousOn ((hθ.mono inc).sub (ha.mono inc)))).sub continuousOn_const)
    have d (u) (hu : u ∈ uIcc 0 T) : HasDerivAt (fun t => log (K t))
        (η * (R0 (K u) / K u * cos (θ u-α u) - 2/r)) u := by
      rw [uIcc_of_le ht] at hu
      have pos := hk u hu.1
      refine ((flow u hu.1).log pos.ne').congr_deriv ?_
      rw [Spine.clr,div_eq_iff pos.ne']
      field_simp
    unfold net
    simp_rw [R_U1_eq_R0]
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt d (cont.intervalIntegrable_of_Icc ht)]
    ring
  refine ⟨balance,⟨?_,?_⟩,⟨?_,?_⟩⟩
  · rintro ⟨ε,he,low⟩
    exact ⟨log ε - log (K 0), fun T ht => by linarith [balance T ht,log_le_log he (low T ht)]⟩
  · rintro ⟨L,low⟩
    refine ⟨exp (log (K 0)+L),exp_pos _,fun T ht => ?_⟩
    rw [← log_le_log_iff (exp_pos _) (hk T ht),log_exp,balance T ht]
    exact add_le_add_right (low T ht) _
  · intro lim
    have neg := tendsto_log_nhdsGT_zero.comp (show Tendsto K atTop (𝓝[>] 0) from
      tendsto_nhdsWithin_iff.mpr ⟨lim,(eventually_ge_atTop 0).mono fun u hu => hk u hu⟩)
    apply tendsto_atBot.mpr
    intro b
    filter_upwards [eventually_ge_atTop (0:ℝ),neg.eventually (eventually_le_atBot (log (K 0)+b))]
      with u hu h
    change log (K u) ≤ _ at h
    linarith [balance u hu]
  · intro lim
    have neg : Tendsto (fun u => log (K u)) atTop atBot := by
      apply tendsto_atBot.mpr
      intro b
      filter_upwards [eventually_ge_atTop (0:ℝ),lim.eventually (eventually_le_atBot (b-log (K 0)))]
        with u hu h
      linarith [balance u hu]
    exact (Real.tendsto_exp_atBot.comp neg).congr' ((eventually_ge_atTop 0).mono
      fun u hu => exp_log (hk u hu))

/-! ## A matched fixed, free and spring-anchored comparison -/

/-- Exact cosine needed by the previous witness at unit strength.
The mobility is selected analytically to meet both rest equations. -/
def target := clrCostSlope 8 1
def offset := arccos target
def detuning := 16*π
def mobility := detuning / sin offset - 2
def windingRate := mobility * sin offset

private lemma target_bounds : 1/2 < target ∧ target < 2/3 := by
  have lo := (R0_pos_lt_self 1 zero_lt_one).1
  have hi := SettledLattice.R0_lt_half zero_lt_one
  have low : 3/8 < R0 1 := by nlinarith [scha_sharp 1 zero_lt_one]
  unfold target clrCostSlope
  rw [lt_div_iff₀ (by positivity),div_lt_iff₀ (by positivity)]
  constructor <;> linarith

private lemma trig : cos offset = target ∧ 0 < sin offset := by
  unfold offset
  obtain ⟨l,u⟩ := target_bounds
  exact ⟨cos_arccos (by linarith) (by linarith),
    sin_pos_of_pos_of_lt_pi (arccos_pos.mpr (by linarith)) (arccos_lt_pi.mpr (by linarith))⟩

private lemma high : 2 < detuning := by unfold detuning; linarith [pi_gt_three]

/-- The original detuning lies outside the fixed phase window, but
admits a free co-rotating state at exactly the same strength and cost. -/
theorem witness_lock :
    (¬ ∃ ψ, reduced detuning 0 1 ψ = 0) ∧
    1/2 < cos offset ∧ 0 < mobility ∧ 0 < windingRate ∧
    Locked 1 8 detuning mobility 1 offset := by
  have hm : 0 < mobility := by
    rw [mobility,sub_pos,lt_div_iff₀ trig.2]
    linarith [sin_le_one offset,high]
  refine ⟨?_,target_bounds.1.trans_eq trig.1.symm,hm,mul_pos hm trig.2,?_,?_⟩
  · rw [phase_window le_rfl zero_lt_one]
    linarith [le_abs_self detuning, high]
  · unfold reduced adlerField mobility
    have hs := trig.2
    field_simp
    ring
  · exact (force_zero zero_lt_one (by norm_num) zero_lt_one _).mpr trig.1.symm

/-- A lifted direction and phase plus the same two strength coordinates
as the fixed control. The spring stiffness b vanishes in the free arm. -/
structure State where
  θ : ℝ
  α : ℝ
  bond : Bond

def observed (x : State) : Pair := ⟨x.θ - x.α,x.bond⟩
def velocity (g b : ℝ) (x : State) : ℝ := turn (fun _ => g) x.θ x.bond.fast x.α (b*x.α)

def advanceLink (g b : ℝ) (x : State) : State :=
  ⟨x.θ + dt*phaseRate detuning (x.θ-x.α) x.bond.fast,
    x.α + dt*velocity g b x, step rates dt (cos (x.θ-x.α)) x.bond⟩

def path (g b : ℝ) : ℕ → State
  | 0 => ⟨offset,0,⟨1,1⟩⟩
  | n+1 => advanceLink g b (path g b n)

/-- In the link frame the previous Euler map sees exactly the residual
detuning. This holds step by step with a moving, anchored link. -/
theorem projected_step (g b : ℝ) (x : State) :
    observed (advanceLink g b x) = tick (detuning - velocity g b x) (observed x) := by
  simp only [observed,advanceLink,tick,advance,phaseRate,adlerField]
  congr 1
  ring

/-- Exact all-step solution. The bond is never clamped. Both strength
velocities vanish by equilibrium, and the connection advances at every step. -/
theorem free_orbit (n : ℕ) :
    path mobility 0 n =
      ⟨offset + n*dt*windingRate,n*dt*windingRate,⟨1,1⟩⟩ := by
  have hl := witness_lock.2.2.2.2
  have phase : phaseRate detuning offset 1 = windingRate := by
    have h := hl.1
    unfold reduced adlerField at h
    unfold phaseRate adlerField windingRate
    linarith only [h]
  have fast : fastRate rates (cos offset) 1 1 = 0 := by
    have h := hl.2
    rw [Spine.clr_eq_clrDrift,one_div,inv_inv] at h
    simp [fastRate,structuralDrift,rates,h]
  induction n with
  | zero => simp [path]
  | succ n ih =>
    rw [path,ih]
    simp only [advanceLink,velocity,turn,torque,step,slowRate,add_sub_cancel_right,
      phase,fast,sub_self,zero_mul,mul_zero,sub_zero,add_zero,Nat.cast_add,Nat.cast_one]
    unfold windingRate
    congr 1 <;> ring

/-! ## What bounded travel cannot do -/

/-- For a quadratic spring the torque, not the bare mobility, fixes
the anchor displacement at rest. No positive static rest exists
anywhere at detuning at least r, since R₀(k) < 1. -/
theorem anchored_ceiling {b θ : ℝ} (hg : 0 < γ k) (hη : 0 < η) (hr : 0 < r) (hk : 0 < k)
    (rest : phaseRate Δ (θ-a) k = 0 ∧ Spine.clr η r⁻¹ (θ-a) k = 0 ∧
      turn γ θ k a (b*a) = 0) :
    |Δ| ≤ 2*k ∧ 2*k < r := by
  have lock := ((anchored_rest hg θ).mp rest).1
  have window := (phase_window (g := 0) le_rfl hk Δ).mp ⟨_,lock.1⟩
  have slope := ((force_zero hη hr hk _).mp lock.2).trans_le (cos_le_one _)
  have bound := (div_le_one (mul_pos hr (R0_pos_lt_self _ hk).1)).mp slope
  exact ⟨by simpa using window, bound.trans_lt (mul_lt_of_lt_one_right hr (R0_lt_one _))⟩

/-- Confinement is compatible with survival. At smaller, still positive
detuning an anchor of unit stiffness supports a stationary tilted state
at the same unit strength, for every strictly positive link mobility. -/
theorem anchored_example (hg : 0 < γ 1) :
    let a := sin offset
    let θ := offset + a
    let Δ := 2*a
    0 < Δ ∧ phaseRate Δ (θ-a) 1 = 0 ∧ Spine.clr 1 (8:ℝ)⁻¹ (θ-a) 1 = 0 ∧
      turn γ θ 1 a (1*a) = 0 := by
  intro a θ Δ
  refine ⟨mul_pos (by norm_num) trig.2,(anchored_rest hg θ).mpr ?_⟩
  rw [show θ-a = offset by exact add_sub_cancel_right _ _]
  refine ⟨⟨?_,witness_lock.2.2.2.2.2⟩,?_⟩
  · unfold reduced adlerField Δ a
    ring
  · unfold Δ
    ring

/-- Includes the fixed-link control g = 0. For positive spring stiffness
the Euler spring update must be a convex interpolation. -/
structure SlowLink (g b : ℝ) : Prop where
  mobile : 0 ≤ g
  speed : g ≤ 1/16
  spring : 0 ≤ b
  step : dt*g*b ≤ 1

variable {b : ℝ}

private lemma slow_control (h : SlowLink g b) (x : State)
    (hk : x.bond.fast ∈ Ioc (0:ℝ) (26/25)) (ha : |b*x.α| ≤ 26/25) :
    |b*(advanceLink g b x).α| ≤ 26/25 ∧ Band (detuning - velocity g b x) := by
  have ht : |torque x.θ x.bond.fast x.α| ≤ 26/25 := by
    rw [torque,abs_mul,abs_of_pos hk.1]
    exact (mul_le_of_le_one_right hk.1.le (abs_sin_le_one _)).trans hk.2
  have pos := mul_nonneg (mul_nonneg (show 0 ≤ dt by norm_num [dt]) h.mobile) h.spring
  have diff := sub_nonneg.mpr h.step
  constructor
  · have eq : b*(advanceLink g b x).α = (1-dt*g*b)*(b*x.α) +
        dt*g*b*torque x.θ x.bond.fast x.α := by
      simp only [advanceLink,velocity,turn]
      ring
    rw [eq]
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul,abs_mul (dt*g*b),abs_of_nonneg diff,abs_of_nonneg pos]
    linarith only [mul_le_mul_of_nonneg_left ha diff,mul_le_mul_of_nonneg_left ht pos]
  · have small : |velocity g b x| ≤ 1/4 := by
      rw [velocity,turn,abs_mul,abs_of_nonneg h.mobile]
      have bound := (abs_sub _ _).trans (add_le_add ht ha)
      linarith only [mul_le_mul_of_nonneg_left bound h.mobile,h.speed]
    unfold Band dt detuning
    rw [abs_le]
    constructor <;> linarith [(abs_le.mp small).1,(abs_le.mp small).2]

private lemma corr (t : ℝ) : |correct t| ≤ 1/64 := by
  rw [correct,abs_le]
  constructor <;> linarith [sin_le_one t,neg_one_le_sin t,cos_le_one t,neg_one_le_cos t]

private lemma controlled (h : SlowLink g b) (n : ℕ) :
    let x := path g b n
    |b*x.α| ≤ 26/25 ∧ x.bond.fast ∈ Ioc (0:ℝ) (26/25) ∧
    x.bond.slow ∈ Ioc (0:ℝ) (26/25) ∧ adjusted (observed x) ≤ 1/64 ∧
    budget (observed x) ≤ 1/64+5 - n/6400 := by
  induction n with
  | zero =>
    have low := (abs_le.mp (corr offset)).1
    have ht : adjusted (observed (path g b 0)) ≤ 1/64 := by
      simp only [path,observed,adjusted,sub_zero,log_one]
      linarith
    refine ⟨by norm_num [path],by norm_num [path,mem_Ioc],by norm_num [path,mem_Ioc],ht,?_⟩
    simp only [budget,observed,path,Nat.cast_zero,zero_div,sub_zero,mul_one] at ht ⊢
    linarith only [ht]
  | succ n ih =>
    let x := path g b n
    obtain ⟨ha,hf,hs,ht,hB⟩ := ih
    obtain ⟨ha',band⟩ := slow_control h x hf ha
    have one := adjusted_loss band (observed x) hf.1 hs ht 1
    have hid : orbit rates dt (detuning - velocity g b x) (observed x) 1 =
        observed (advanceLink g b x) := (projected_step g b x).symm
    dsimp only at one
    rw [hid] at one
    refine ⟨ha',one.1,one.2.1,one.2.2.1,?_⟩
    change budget (observed (advanceLink g b x)) ≤ _
    have loss := one.2.2.2
    change budget (observed x) ≤ _ at hB
    push_cast at loss ⊢
    linarith only [loss,hB]

/-- The scalar drain proof applies to a changing effective detuning,
including fixed transport and a nontrivial range of slow anchored links. -/
theorem slow_drain (h : SlowLink g b) (n : ℕ) :
    |b*(path g b n).α| ≤ 26/25 ∧
    (path g b n).bond.fast ∈ Ioc (0:ℝ) (envelope n) ∧
    (path g b n).bond.slow ∈ Ioc (0:ℝ) (2*envelope n) := by
  have fast (i : ℕ) : (path g b i).bond.fast ∈ Ioc (0:ℝ) (envelope i) := by
    obtain ⟨_,hf,hs,_,loss⟩ := controlled h i
    refine ⟨hf.1,(log_le_iff_le_exp hf.1).mp ?_⟩
    simp only [budget,adjusted,observed] at loss
    linarith only [loss,hs.1,(abs_le.mp (corr ((path g b i).θ - (path g b i).α))).2]
  refine ⟨(controlled h n).1,fast n,(controlled h n).2.2.1.1,?_⟩
  induction n with
  | zero =>
    change 1 ≤ 2*envelope 0
    unfold envelope
    norm_num
    linarith [add_one_le_exp 6]
  | succ n ih =>
    have lower : (1 - 1/6400)*envelope n ≤ envelope (n+1) := by
      unfold envelope
      rw [show 6-((↑(n+1 : ℕ) : ℝ))/6400 = -1/6400+(6-(n:ℝ)/6400) by push_cast; ring, exp_add]
      exact mul_le_mul_of_nonneg_right (by linarith [add_one_le_exp (-1/6400)]) (exp_pos _).le
    rw [path]
    simp only [advanceLink,step,slowRate,dt,rates]
    linarith only [lower,ih,(fast n).2,(fast n).1]

/-- Both working and stored strength vanish in the slow-link regime. -/
theorem slow_limit (h : SlowLink g b) :
    Tendsto (fun n => (path g b n).bond.fast) atTop (𝓝 0) ∧
    Tendsto (fun n => (path g b n).bond.slow) atTop (𝓝 0) := by
  have lim : Tendsto envelope atTop (𝓝 0) := by
    have eq : envelope = fun n : ℕ => exp 6 * exp (-1/6400) ^ n := by
      funext n
      rw [envelope, ← exp_nat_mul, ← exp_add]
      congr 1
      ring
    rw [eq]
    simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one (exp_pos (-1/6400)).le
      (exp_lt_one_iff.mpr (by norm_num))).const_mul (exp 6)
  exact ⟨squeeze_zero (fun n => (slow_drain h n).2.1.1.le) (fun n => (slow_drain h n).2.1.2) lim,
    squeeze_zero (fun n => (slow_drain h n).2.2.1.le) (fun n => (slow_drain h n).2.2.2)
      (by simpa using lim.const_mul 2)⟩

/-- Identical initial data and elastic laws. The free rotating solution
persists while both the fixed link and a mobile spring control drain.
The latter control has a different mobility from the free solution. -/
theorem matched_survival :
    path mobility 0 0 = path 0 0 0 ∧ path mobility 0 0 = path (1/16) 1 0 ∧
    (∀ n, (path mobility 0 n).bond.fast = 1 ∧ (path mobility 0 n).bond.slow = 1 ∧
      1/2 < cos (observed (path mobility 0 n)).angle ∧
      (path mobility 0 n).α < (path mobility 0 (n+1)).α) ∧
    Tendsto (fun n => (path 0 0 n).bond.fast) atTop (𝓝 0) ∧
    (∀ n, |(path (1/16) 1 n).α| ≤ 26/25) ∧
    Tendsto (fun n => (path (1/16) 1 n).bond.fast) atTop (𝓝 0) := by
  have fixed : SlowLink 0 0 := by constructor <;> norm_num [dt]
  have spring : SlowLink (1/16) 1 := by constructor <;> norm_num [dt]
  refine ⟨rfl,rfl,?_,(slow_limit fixed).1,fun n => by simpa using (slow_drain spring n).1,
    (slow_limit spring).1⟩
  intro n
  rw [free_orbit,free_orbit]
  refine ⟨rfl,rfl,?_,?_⟩
  · simpa only [observed,add_sub_cancel_right] using witness_lock.2.1
  · simp only [Nat.cast_add,Nat.cast_one,dt]
    linarith only [witness_lock.2.2.2.1]

end

def node_mother_pair : NodeMeta :=
  { decl := ``mother_pair, rung := 0, kind := .proven, root := .mathematics,
    title := "Reciprocal twisted circle energy agrees with both mother formulations",
    paper := "LivingDirectionalTransport.lean" }

def node_planar_transport : NodeMeta :=
  { decl := ``planar_transport, rung := 0, kind := .proven, root := .mathematics,
    title := "Planar rotation has determinant one and realizes the same transported alignment",
    paper := "LivingDirectionalTransport.lean" }

def node_joint_rate : NodeMeta :=
  { decl := ``joint_rate, rung := 0, kind := .proven, root := .spine,
    title := "Joint capital rate splits into phase, CLR and link production plus signed detuning work",
    paper := "LivingDirectionalTransport.lean" }

def node_production_nonneg : NodeMeta :=
  { decl := ``production_nonneg, rung := 0, kind := .proven, root := .spine,
    title := "Joint internal production is nonnegative for positive strength and nonnegative link mobility",
    paper := "LivingDirectionalTransport.lean" }

def node_free_gauge : NodeMeta :=
  { decl := ``free_gauge, rung := 0, kind := .proven, root := .spine,
    title := "Free capital and all three velocities are invariant under constant local changes of frame",
    paper := "LivingDirectionalTransport.lean" }

def node_relative_rate : NodeMeta :=
  { decl := ``relative_rate, rung := 0, kind := .proven, root := .mathematics,
    title := "Link mobility adds to phase feedback in the relative angle",
    paper := "LivingDirectionalTransport.lean" }

def node_phase_window : NodeMeta :=
  { decl := ``phase_window, rung := 0, kind := .proven, root := .mathematics,
    title := "The exact instantaneous phase window widens with link mobility",
    paper := "LivingDirectionalTransport.lean" }

def node_lock_curve : NodeMeta :=
  { decl := ``lock_curve, rung := 0, kind := .proven, root := .mathematics,
    title := "Relative rest of a positive living bond also requires the CLR cost slope on the same circle",
    paper := "LivingDirectionalTransport.lean" }

def node_lock_accounting : NodeMeta :=
  { decl := ``lock_accounting, rung := 0, kind := .proven, root := .mathematics,
    title := "At relative rest the detuning work cancels internal production and the link winds at a prescribed rate",
    paper := "LivingDirectionalTransport.lean" }

def node_rotating_solution : NodeMeta :=
  { decl := ``rotating_solution, rung := 0, kind := .proven, root := .mathematics,
    title := "A free relative equilibrium gives an explicit continuous solution of all three laws",
    paper := "LivingDirectionalTransport.lean" }

def node_anchor_derivative : NodeMeta :=
  { decl := ``anchor_derivative, rung := 0, kind := .proven, root := .mathematics,
    title := "The quadratic anchor on the lifted link has linear restoring slope",
    paper := "LivingDirectionalTransport.lean" }

def node_anchored_rest : NodeMeta :=
  { decl := ``anchored_rest, rung := 0, kind := .proven, root := .mathematics,
    title := "Anchored rest requires fixed-link balance and spring torque equal to half the detuning",
    paper := "LivingDirectionalTransport.lean" }

def node_order_contrast : NodeMeta :=
  { decl := ``order_contrast, rung := 0, kind := .proven, root := .mathematics,
    title := "Site reversal at fixed tilt distinguishes orders exactly when both sines are nonzero",
    paper := "LivingDirectionalTransport.lean" }

def node_anchor_confines : NodeMeta :=
  { decl := ``anchor_confines, rung := 0, kind := .proven, root := .mathematics,
    title := "A spring confines lifted travel when its boundary torque dominates the bond torque",
    paper := "LivingDirectionalTransport.lean" }

def node_travel_bound : NodeMeta :=
  { decl := ``travel_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "Bounded link travel cannot absorb indefinite relative drift above the fixed phase window",
    paper := "LivingDirectionalTransport.lean" }

def node_survival_test : NodeMeta :=
  { decl := ``survival_test, rung := 0, kind := .proven, root := .mathematics,
    title := "Cumulative support less leakage characterizes a positive floor and convergence to zero for bulk CLR",
    paper := "LivingDirectionalTransport.lean" }

def node_witness_lock : NodeMeta :=
  { decl := ``witness_lock, rung := 0, kind := .proven, root := .mathematics,
    title := "A positive free relative equilibrium exceeds the fixed phase window at the previous detuning",
    paper := "LivingDirectionalTransport.lean" }

def node_projected_step : NodeMeta :=
  { decl := ``projected_step, rung := 0, kind := .proven, root := .mathematics,
    title := "The projected elastic Euler step sees exactly the detuning remaining after link motion",
    paper := "LivingDirectionalTransport.lean" }

def node_free_orbit : NodeMeta :=
  { decl := ``free_orbit, rung := 0, kind := .proven, root := .mathematics,
    title := "The matched free Euler trajectory keeps both strengths at unity while the link turns",
    paper := "LivingDirectionalTransport.lean" }

def node_anchored_ceiling : NodeMeta :=
  { decl := ``anchored_ceiling, rung := 0, kind := .proven, root := .mathematics,
    title := "Positive static rest with a mobile spring requires detuning magnitude below the coordination",
    paper := "LivingDirectionalTransport.lean" }

def node_anchored_example : NodeMeta :=
  { decl := ``anchored_example, rung := 0, kind := .proven, root := .mathematics,
    title := "A tilted stationary unit bond survives a positive detuning under a quadratic anchor",
    paper := "LivingDirectionalTransport.lean" }

def node_slow_drain : NodeMeta :=
  { decl := ``slow_drain, rung := 0, kind := .proven, root := .mathematics,
    title := "Explicit decay envelopes persist for slow link motion with a convex spring step",
    paper := "LivingDirectionalTransport.lean" }

def node_slow_limit : NodeMeta :=
  { decl := ``slow_limit, rung := 0, kind := .proven, root := .mathematics,
    title := "Both elastic strengths tend to zero under the slow link bounds",
    paper := "LivingDirectionalTransport.lean" }

def node_matched_survival : NodeMeta :=
  { decl := ``matched_survival, rung := 0, kind := .proven, root := .mathematics,
    title := "The same elastic seed persists with tuned free rotation and drains with fixed or slowly anchored transport",
    paper := "LivingDirectionalTransport.lean" }

end Foundation.Rung0.LivingDirectionalTransport
