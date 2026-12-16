/-
The exact discrete bond tail when alignment stays constant. Every positive
start tends monotonically to the attracting branch, including zero at the
threshold. No uniform rate, finite stopping time or moving-geometry limit
is asserted. All scalar bounds apply at every finite iteration.
-/
import Tools.RotorBondStep

set_option autoImplicit false
noncomputable section
namespace RotorLimit
open Filter Topology RotorBondStep
open Foundation.Bessel (I0 R0 R0_strictMonoOn continuous_R0)
open Foundation.Rung0 (R0_zero)
open Foundation.Rung0.CliffordMotherPrimitive (R_U1_eq_R0)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedCliffordCLR_U1_existsUnique_iff alignedCliffordCLR_neg_of_le_four
   R_U1_div_id_strictAntiOn)

/-- Specify the attracting branch. Zero is a fixed point even above threshold,
but is excluded there because we consider strictly positive starts. -/
def Target (c z : ℝ) : Prop :=
  (z = 0 ∧ c * 6 ≤ 4) ∨ (0 < z ∧ step c z = z)

variable {c z x : ℝ}

theorem exists_target (c : ℝ) : ∃ z, Target c z := by
  rcases le_or_gt (c * 6) 4 with h | h
  · exact ⟨0, Or.inl ⟨rfl, h⟩⟩
  have hp : 0 < c := by linarith
  obtain ⟨a, ⟨ha, he⟩, _⟩ :=
    (alignedCliffordCLR_U1_existsUnique_iff one_pos (by norm_num : (0 : ℝ) < 6) hp).2 h
  exact ⟨a, Or.inr ⟨ha, by rw [step, he, add_zero]⟩⟩

private theorem zero_fixed (c : ℝ) : step c 0 = 0 := by
  rw [(step_eq c 0).2, R0_zero]
  ring

theorem Target.fixed (hz : Target c z) : 0 ≤ z ∧ step c z = z := by
  rcases hz with ⟨rfl, _⟩ | ⟨hp, he⟩
  · exact ⟨le_rfl, zero_fixed c⟩
  · exact ⟨hp.le, he⟩

/-- In fact nonnegative alignment suffices for strict order preservation. -/
theorem increasing (hc : 0 ≤ c) : StrictMonoOn (step c) (Set.Ici (0 : ℝ)) := by
  intro a ha b hb hab
  rw [(step_eq c a).2, (step_eq c b).2]
  linarith only [hab, mul_le_mul_of_nonneg_left (R0_strictMonoOn ha hb hab).le hc]

/-- Below the target the update increases, above it the update decreases. -/
theorem direction (hc : 0 ≤ c) (hz : Target c z) (hx : 0 < x) :
    (x < z → x < step c x) ∧ (z < x → step c x < x) := by
  rcases hz with ⟨rfl, hcrit⟩ | ⟨hp, he⟩
  · refine ⟨fun h => (not_lt.mpr hx.le h).elim, fun _ => ?_⟩
    rcases hc.eq_or_lt with h | h
    · rw [← h, (step_eq 0 x).2, zero_mul]
      linarith
    · exact add_lt_of_neg_right x (alignedCliffordCLR_neg_of_le_four one_pos
        (by norm_num : (0 : ℝ) < 6) h hcrit hx).1
  rw [(step_eq c z).2] at he
  have hpos : 0 < c := hc.lt_of_ne (by
    intro h
    rw [← h, zero_mul] at he
    linarith)
  have hratio : c * R0 z / z = 1 / 3 :=
    (div_eq_iff hp.ne').mpr (by linarith)
  have anti : StrictAntiOn (fun y => c * R0 y / y) (Set.Ioi (0 : ℝ)) := by
    intro a ha b hb hab
    dsimp only
    rw [mul_div_assoc, mul_div_assoc]
    apply mul_lt_mul_of_pos_left _ hpos
    simpa only [R_U1_eq_R0] using R_U1_div_id_strictAntiOn ha hb hab
  rw [(step_eq c x).2]
  constructor
  · intro h
    have hlt : 1 / 3 < c * R0 x / x := hratio.symm.trans_lt (anti hx hp h)
    linarith only [(lt_div_iff₀ hx).mp hlt]
  · intro h
    have hlt : c * R0 x / x < 1 / 3 := (anti hp hx h).trans_eq hratio
    linarith only [(div_lt_iff₀ hx).mp hlt]

def orbit (c x : ℝ) (n : ℕ) : ℝ := (step c)^[n] x

private theorem orbit_succ (c x : ℝ) (n : ℕ) :
    orbit c x (n+1) = step c (orbit c x n) :=
  Function.iterate_succ_apply' (step c) n x

private theorem positive (hc : 0 ≤ c) (hx : 0 < x) (n : ℕ) : 0 < orbit c x n := by
  induction n with
  | zero => exact hx
  | succ n ih =>
    rw [orbit_succ, ← zero_fixed c]
    exact increasing hc Set.self_mem_Ici ih.le ih

/-- A single equilibrium suffices to bracket the whole tail, and the
sequence cannot cross that equilibrium in either direction. -/
theorem monotone_tail (hc : 0 ≤ c) (hz : Target c z) (hx : 0 < x) :
    (Monotone (orbit c x) ∧ ∀ n, orbit c x n ≤ z) ∨
    (Antitone (orbit c x) ∧ ∀ n, z ≤ orbit c x n) := by
  have hmono := (increasing hc).monotoneOn
  rcases le_total x z with h | h
  · have upper (n : ℕ) : orbit c x n ≤ z := by
      induction n with
      | zero => exact h
      | succ n ih =>
        rw [orbit_succ]
        exact (hmono (positive hc hx n).le hz.fixed.1 ih).trans_eq hz.fixed.2
    refine Or.inl ⟨monotone_nat_of_le_succ ?_, upper⟩
    intro n
    rw [orbit_succ]
    rcases (upper n).eq_or_lt with he | hl
    · rw [he, hz.fixed.2]
    · exact ((direction hc hz (positive hc hx n)).1 hl).le
  · have lower (n : ℕ) : z ≤ orbit c x n := by
      induction n with
      | zero => exact h
      | succ n ih =>
        rw [orbit_succ]
        exact hz.fixed.2.symm.trans_le (hmono hz.fixed.1 (positive hc hx n).le ih)
    refine Or.inr ⟨antitone_nat_of_succ_le ?_, lower⟩
    intro n
    rw [orbit_succ]
    rcases (lower n).eq_or_lt with he | hl
    · rw [← he, hz.fixed.2]
    · exact ((direction hc hz (positive hc hx n)).2 hl).le

/-- Endpoint values bound both the coupling and the coefficient of the
alignment term in the rotor energy. -/
theorem bracket (hc : 0 ≤ c) (hz : Target c z) (hx : 0 < x) (n : ℕ) :
    orbit c x n ∈ Set.uIcc x z ∧
    Real.log (I0 (orbit c x n)) ∈ Set.uIcc (Real.log (I0 x)) (Real.log (I0 z)) := by
  have hm : MonotoneOn (fun a => Real.log (I0 a)) (Set.Ici (0 : ℝ)) := by
    intro a ha b hb hab
    have hr : 0 ≤ R0 a := R0_zero.symm.trans_le (R0_strictMonoOn.monotoneOn Set.self_mem_Ici ha ha)
    exact sub_nonneg.mp ((mul_nonneg hr (sub_nonneg.mpr hab)).trans (log_support ha hb))
  have hn := (positive hc hx n).le
  rcases monotone_tail hc hz hx with ⟨h, hu⟩ | ⟨h, hl⟩
  · have hlo : x ≤ orbit c x n := h (Nat.zero_le n)
    exact ⟨Set.mem_uIcc_of_le hlo (hu n),
      Set.mem_uIcc_of_le (hm hx.le hn hlo) (hm hn hz.fixed.1 (hu n))⟩
  · have hhi : orbit c x n ≤ x := h (Nat.zero_le n)
    exact ⟨Set.mem_uIcc_of_ge (hl n) hhi,
      Set.mem_uIcc_of_ge (hm hz.fixed.1 hn (hl n)) (hm hn hx.le hhi)⟩

/-- Exact convergence without a claim about how many steps suffice. -/
theorem converges (hc : 0 ≤ c) (hz : Target c z) (hx : 0 < x) :
    Tendsto (orbit c x) atTop (𝓝 z) := by
  have hcont : Continuous (step c) := by
    have e : step c = fun k => k + c * R0 k - k / 3 := funext fun k => (step_eq c k).2
    rw [e]
    exact (continuous_id.add (continuous_const.mul continuous_R0)).sub
      (continuous_id.div_const _)
  obtain ⟨L, hL⟩ : ∃ L, Tendsto (orbit c x) atTop (𝓝 L) := by
    rcases monotone_tail hc hz hx with ⟨h, hu⟩ | ⟨h, hl⟩
    · exact ⟨_, tendsto_atTop_ciSup h ⟨z, by rintro _ ⟨n, rfl⟩; exact hu n⟩⟩
    · exact ⟨_, tendsto_atTop_ciInf h ⟨z, by rintro _ ⟨n, rfl⟩; exact hl n⟩⟩
  have fixed : step c L = L :=
    isFixedPt_of_tendsto_iterate (f := step c) (x := x) hL hcont.continuousAt
  have bounds : min x z ≤ L :=
    ge_of_tendsto hL (Eventually.of_forall fun n => (bracket hc hz hx n).1.1)
  have eq : L = z := by
    rcases lt_trichotomy L z with h | h | h
    · have hn : 0 ≤ L := (le_min hx.le hz.fixed.1).trans bounds
      have hp : 0 < L := (lt_min hx (hn.trans_lt h)).trans_le bounds
      exact ((direction hc hz hp).1 h).ne fixed.symm |>.elim
    · exact h
    · exact ((direction hc hz (hz.fixed.1.trans_lt h)).2 h).ne fixed |>.elim
  rwa [← eq]

#print axioms exists_target
#print axioms Target.fixed
#print axioms increasing
#print axioms direction
#print axioms monotone_tail
#print axioms bracket
#print axioms converges
end RotorLimit
