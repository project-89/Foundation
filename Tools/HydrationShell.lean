/-
Short-range first-shell backbone occlusion, split hydration geometry, and
consistent living-state hydrophobic saturation cap (Rung 31 Phase 5).

Self-contained against `Foundation.*` and `Mathlib.*`, formally certifying eight
theorem families:
1. Quintic switch monotonicity on `[0, 1]`, falling-switch bounds, and pointwise
   short-window dominance `fall 4 7 d ≤ fall (11/2) (21/2) d`.
2. Sum dominance `S_fs40 ≤ S_iso`, burial dominance `B(6, S_fs40) ≤ B(6, S_iso)`,
   and fixed-credit polar dominance `max(B_fs40 - I, 0) ≤ max(B_iso - I, 0)`.
3. Exact 3D spherical weighted-volume moment
   `∫_0^a r² dr + ∫_a^b r² q((b - r)/(b - a)) dr = (1/3) (m³ + 3 m (b - a)² / 28)`
   (`m = (a + b) / 2`) and exact short-to-long volume ratio `4807 / 14936`.
4. Finite multigraph incidence conservation (`∑_i z_i = 2 ∑_e g_e`), positive-part
   cap rewrite (`∑_e w_e V_e + ∑_i z_i²/(h_i+z_i) = ∑_e max(w_e V_e, 0) - ∑_i h_i z_i/(h_i+z_i)`),
   and 3-phase averaging with independent per-phase saturation.
5. Componentwise monotonicity of living-cap NP energy in edge potentials `V_e`.
6. Exact equilibrium shielding identity (`E_live(K*, c) = E_eq(c)`), nonnegative
   living NP lag (`0 ≤ L_NP`), and exact pair-lag upper bound (`L_NP ≤ L_pair`).
7. Fixed-coupling alignment monotonicity (`c' ≥ c → E_live(K, c') ≤ E_live(K, c)`)
   and impossibility of same-direction opposition (`all_nonneg` / `all_nonpos`).
8. Simultaneous fixed-geometry discrete Lyapunov descent for coupled living
   backbone H-bond (`r = 6`, preserving exact `55/3` quadratic descent margin)
   and living-cap 3-phase nonpolar (`r = 6`, nonincrease through nonlinear
   saturation) under the unmodified simultaneous `step6` CliffordCLR map.

HONEST SCOPE:
- Exact real-number algebra, 1D radial integrals, finite multigraph sums, and
  fixed-geometry scalar CLR dynamics.
- Does not claim `[4, 7]` is explicit water occupancy, does not derive `K = 6`
  uniquely from geometry, and does not certify floating-point execution or
  empirical fold recovery.
-/
import Foundation.Rung3_Biology.LivingPeptideCliffordRotorsAndKineticAnnealing
import Foundation.Rung0_Substrate.ProjectedAscent
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

set_option autoImplicit false
noncomputable section
namespace HydrationShell

open Foundation Foundation.Bessel Foundation.Rung0 Set intervalIntegral
open Foundation.Rung0.CliffordMotherPrimitive (R_U1_eq_R0)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedCliffordCLR_U1)
open Foundation.Rung3.LivingPeptideCliffordRotorsAndKineticAnnealing
  (edgeClrPotential log_I0_zero log_I0_nonneg)

/-! ## Section 1: Quintic Monotonicity & Short-Window Radial Dominance -/

/-- LP099 C² quintic ramp `10u³ - 15u⁴ + 6u⁵`. -/
def quintic (u : ℝ) : ℝ := u ^ 3 * (10 + u * (-15 + 6 * u))

/-- Rational burial saturation `B(K, S) = S / (K + S)`. -/
def burial (K S : ℝ) : ℝ := S / (K + S)

/-- Saturated Michaelis–Menten hydrophobic reward `H * x / (H + x)`. -/
def sat (H x : ℝ) : ℝ := H * x / (H + x)

/-- Excess saturation penalty `z² / (h + z)` for load `z` and capacity `h > 0`. -/
def excess (h z : ℝ) : ℝ := z ^ 2 / (h + z)

/-- Global minimizer witness for `edgeClrPotential r c` on `K ≥ 0`. -/
def MinimizerGen (r c k : ℝ) : Prop :=
  0 ≤ k ∧ ∀ x : ℝ, 0 ≤ x → edgeClrPotential r c k ≤ edgeClrPotential r c x

/-- Fixed-coordination `r = 6`, `η = 1` discrete CliffordCLR update. -/
def step6 (c K : ℝ) : ℝ := K + alignedCliffordCLR_U1 1 6 c K

theorem quintic_complement (u : ℝ) : quintic u + quintic (1 - u) = 1 := by
  unfold quintic; ring

theorem quintic_mem_Icc {u : ℝ} (hu : u ∈ Icc (0 : ℝ) 1) : quintic u ∈ Icc (0 : ℝ) 1 := by
  rcases hu with ⟨h0, h1⟩
  have h1u : 0 ≤ 1 - u := by linarith
  have hlo : 0 ≤ quintic u := by
    have hrewrite : quintic u = u ^ 3 * (1 + 3 * (1 - u) + 6 * (1 - u) ^ 2) := by
      unfold quintic; ring
    rw [hrewrite]; positivity
  have hhi : quintic u ≤ 1 := by
    have hcomp := quintic_complement u
    have hother : 0 ≤ quintic (1 - u) := by
      have hrewrite : quintic (1 - u) = (1 - u) ^ 3 * (1 + 3 * u + 6 * u ^ 2) := by
        unfold quintic; ring
      rw [hrewrite]; positivity
    linarith
  exact ⟨hlo, hhi⟩

theorem quintic_deriv (u : ℝ) :
    HasDerivAt quintic (30 * u ^ 2 * (1 - u) ^ 2) u := by
  have h : quintic = fun x : ℝ => 10 * x ^ 3 - 15 * x ^ 4 + 6 * x ^ 5 := by
    funext x; unfold quintic; ring
  rw [h]
  have hd : HasDerivAt (fun x : ℝ => 10 * x ^ 3 - 15 * x ^ 4 + 6 * x ^ 5)
      (10 * (3 * u ^ 2) - 15 * (4 * u ^ 3) + 6 * (5 * u ^ 4)) u := by
    have h1 := ((hasDerivAt_pow 3 u).const_mul (10 : ℝ))
    have h2 := ((hasDerivAt_pow 4 u).const_mul (15 : ℝ))
    have h3 := ((hasDerivAt_pow 5 u).const_mul (6 : ℝ))
    exact (h1.sub h2).add h3
  convert hd using 1
  ring

theorem quintic_monoOn : MonotoneOn quintic (Icc (0 : ℝ) 1) := by
  apply monotoneOn_of_deriv_nonneg (convex_Icc 0 1)
  · intro u _; exact (quintic_deriv u).continuousAt.continuousWithinAt
  · intro u _; exact (quintic_deriv u).differentiableAt.differentiableWithinAt
  · intro u _
    rw [(quintic_deriv u).deriv]
    positivity

/-- Clipped C² quintic falling radial switch `w_{a,b}(d)`: `1` for `d ≤ a`, `0` for `d ≥ b`. -/
def fall (a b d : ℝ) : ℝ :=
  if d ≤ a then 1 else if b ≤ d then 0 else quintic ((b - d) / (b - a))

theorem fall_of_le {a b d : ℝ} (hd : d ≤ a) : fall a b d = 1 := by
  unfold fall; exact if_pos hd

theorem fall_of_ge {a b d : ℝ} (hab : a < b) (hd : b ≤ d) : fall a b d = 0 := by
  unfold fall
  have hnot : ¬ d ≤ a := by linarith
  rw [if_neg hnot, if_pos hd]

theorem fall_mem_Icc {a b d : ℝ} : fall a b d ∈ Icc (0 : ℝ) 1 := by
  unfold fall
  split_ifs with h1 h2
  · exact ⟨by norm_num, le_rfl⟩
  · exact ⟨le_rfl, by norm_num⟩
  · apply quintic_mem_Icc
    have hba : 0 < b - a := by linarith
    exact ⟨div_nonneg (by linarith) hba.le, (div_le_one hba).2 (by linarith)⟩

theorem fall_antitone {a b d₁ d₂ : ℝ} (hab : a < b) (hd : d₁ ≤ d₂) :
    fall a b d₂ ≤ fall a b d₁ := by
  have hba : 0 < b - a := by linarith
  unfold fall
  split_ifs with h2a h2b h1a h1b h1a' h1b' h1a'' h1b''
  all_goals try exact le_rfl
  all_goals try norm_num
  all_goals try linarith
  · exact (quintic_mem_Icc ⟨div_nonneg (by linarith) hba.le, (div_le_one hba).2 (by linarith)⟩).1
  · exact (quintic_mem_Icc ⟨div_nonneg (by linarith) hba.le, (div_le_one hba).2 (by linarith)⟩).2
  · apply quintic_monoOn
    · exact ⟨div_nonneg (by linarith) hba.le, (div_le_one hba).2 (by linarith)⟩
    · exact ⟨div_nonneg (by linarith) hba.le, (div_le_one hba).2 (by linarith)⟩
    · exact div_le_div_of_nonneg_right (by linarith) hba.le

/-- Pointwise short-window dominance: for nested cutoffs `a₁ ≤ a₂` and `b₁ ≤ b₂`,
`fall a₁ b₁ d ≤ fall a₂ b₂ d` for every distance `d`. -/
theorem fall_le_of_nested {a₁ b₁ a₂ b₂ d : ℝ}
    (h1 : a₁ < b₁) (h2 : a₂ < b₂) (ha : a₁ ≤ a₂) (hb : b₁ ≤ b₂) :
    fall a₁ b₁ d ≤ fall a₂ b₂ d := by
  have hba1 : 0 < b₁ - a₁ := by linarith
  have hba2 : 0 < b₂ - a₂ := by linarith
  unfold fall
  split_ifs with hda1 hdb1 hda2 hdb2 hda2' hdb2' hda2'' hdb2''
  all_goals try exact le_rfl
  all_goals try linarith
  · exact (quintic_mem_Icc ⟨div_nonneg (by linarith) hba2.le, (div_le_one hba2).2 (by linarith)⟩).1
  · exact (quintic_mem_Icc ⟨div_nonneg (by linarith) hba1.le, (div_le_one hba1).2 (by linarith)⟩).2
  · apply quintic_monoOn
    · exact ⟨div_nonneg (by linarith) hba1.le, (div_le_one hba1).2 (by linarith)⟩
    · exact ⟨div_nonneg (by linarith) hba2.le, (div_le_one hba2).2 (by linarith)⟩
    · rw [div_le_div_iff₀ hba1 hba2]
      have h_id : (b₂ - d) * (b₁ - a₁) - (b₁ - d) * (b₂ - a₂) =
          (b₂ - b₁) * (d - a₁) + (a₂ - a₁) * (b₁ - d) := by ring
      have h_nn : 0 ≤ (b₂ - b₁) * (d - a₁) + (a₂ - a₁) * (b₁ - d) := by
        have : 0 ≤ b₂ - b₁ := by linarith
        have : 0 ≤ d - a₁ := by linarith
        have : 0 ≤ a₂ - a₁ := by linarith
        have : 0 ≤ b₁ - d := by linarith
        positivity
      linarith

theorem fall_fs40_le_iso (d : ℝ) : fall 4 7 d ≤ fall (11 / 2) (21 / 2) d :=
  fall_le_of_nested (by norm_num) (by norm_num) (by norm_num) (by norm_num)

/-! ## Section 2: Sum, Burial & Fixed-Credit Polar Dominance -/

theorem sum_fs40_le_iso {ι : Type*} (s : Finset ι) (d : ι → ℝ) :
    (∑ j ∈ s, fall 4 7 (d j)) ≤ ∑ j ∈ s, fall (11 / 2) (21 / 2) (d j) :=
  Finset.sum_le_sum fun j _ => fall_fs40_le_iso (d j)

theorem burial_mono {K S₁ S₂ : ℝ} (hK : 0 < K) (h1 : 0 ≤ S₁) (h12 : S₁ ≤ S₂) :
    burial K S₁ ≤ burial K S₂ := by
  unfold burial
  have h2 : 0 ≤ S₂ := h1.trans h12
  rw [div_le_div_iff₀ (by linarith) (by linarith)]
  nlinarith

theorem burial_fs40_le_iso {S_fs S_iso : ℝ} (hS : 0 ≤ S_fs) (hle : S_fs ≤ S_iso) :
    burial 6 S_fs ≤ burial 6 S_iso :=
  burial_mono (by norm_num) hS hle

theorem polar_fixed_credit_mono {B₁ B₂ I : ℝ} (hB : B₁ ≤ B₂) :
    max (B₁ - I) 0 ≤ max (B₂ - I) 0 :=
  max_le_max_right 0 (by linarith)

/-! ## Section 3: Exact 3D Weighted Spherical Volume Integral & Ratio `4807 / 14936` -/

/-- Exact weighted radial moment `∫_0^a r² dr + ∫_a^b r² q((b - r)/(b - a)) dr
= (1/3)(m³ + 3 m (b - a)² / 28)` where `m = (a + b) / 2`. Multiplying by `4π`
gives the exact 3D weighted spherical volume. -/
theorem radial_volume_moment {a b : ℝ} (hab : a < b) :
    (∫ r in (0 : ℝ)..a, r ^ 2) +
      (∫ r in a..b, r ^ 2 * quintic ((b - r) / (b - a))) =
    ((a + b) / 2) ^ 3 / 3 + ((a + b) / 2) * (b - a) ^ 2 / 28 := by
  have hba : b - a ≠ 0 := sub_ne_zero.mpr hab.ne'
  have h1 : (∫ r in (0 : ℝ)..a, r ^ 2) = a ^ 3 / 3 := by
    have hF : ∀ x ∈ uIcc (0 : ℝ) a, HasDerivAt (fun t : ℝ => t ^ 3 / 3) (x ^ 2) x := by
      intro x _
      have hd := (hasDerivAt_pow 3 x).div_const (3 : ℝ)
      convert hd using 1; ring
    rw [integral_eq_sub_of_hasDerivAt hF ((continuous_pow 2).intervalIntegrable 0 a)]
    ring
  set w : ℝ := b - a
  let F : ℝ → ℝ := fun u =>
    b ^ 2 * (5 / 2 * u ^ 4 - 3 * u ^ 5 + u ^ 6) -
    2 * b * w * (2 * u ^ 5 - 5 / 2 * u ^ 6 + 6 / 7 * u ^ 7) +
    w ^ 2 * (5 / 3 * u ^ 6 - 15 / 7 * u ^ 7 + 3 / 4 * u ^ 8)
  have hF_deriv : ∀ u : ℝ, HasDerivAt F ((b - w * u) ^ 2 * quintic u) u := by
    intro u
    have hd : HasDerivAt F
        (b ^ 2 * (5 / 2 * (4 * u ^ 3) - 3 * (5 * u ^ 4) + 6 * u ^ 5) -
         2 * b * w * (2 * (5 * u ^ 4) - 5 / 2 * (6 * u ^ 5) + 6 / 7 * (7 * u ^ 6)) +
         w ^ 2 * (5 / 3 * (6 * u ^ 5) - 15 / 7 * (7 * u ^ 6) + 3 / 4 * (8 * u ^ 7))) u := by
      dsimp only [F]
      have p1 := (((hasDerivAt_pow 4 u).const_mul (5 / 2 : ℝ)).sub
        ((hasDerivAt_pow 5 u).const_mul (3 : ℝ))).add (hasDerivAt_pow 6 u)
      have p2 := (((hasDerivAt_pow 5 u).const_mul (2 : ℝ)).sub
        ((hasDerivAt_pow 6 u).const_mul (5 / 2 : ℝ))).add
        ((hasDerivAt_pow 7 u).const_mul (6 / 7 : ℝ))
      have p3 := (((hasDerivAt_pow 6 u).const_mul (5 / 3 : ℝ)).sub
        ((hasDerivAt_pow 7 u).const_mul (15 / 7 : ℝ))).add
        ((hasDerivAt_pow 8 u).const_mul (3 / 4 : ℝ))
      exact ((p1.const_mul (b ^ 2)).sub (p2.const_mul (2 * b * w))).add (p3.const_mul (w ^ 2))
    convert hd using 1
    unfold quintic; ring
  let G : ℝ → ℝ := fun r => -w * F ((b - r) / w)
  have hG : ∀ r ∈ uIcc a b, HasDerivAt G (r ^ 2 * quintic ((b - r) / w)) r := by
    intro r _
    have hu : HasDerivAt (fun x : ℝ => (b - x) / w) (-1 / w) r := by
      have hsub : HasDerivAt (fun x : ℝ => b - x) (-1 : ℝ) r := by
        have h1 : HasDerivAt (fun x : ℝ => b - x) (0 - 1) r :=
          (hasDerivAt_const r b).sub (hasDerivAt_id r)
        simpa using h1
      simpa using hsub.div_const w
    have hcomp := ((hF_deriv ((b - r) / w)).comp r hu).const_mul (-w)
    convert hcomp using 1
    have hr : b - w * ((b - r) / w) = r := by
      rw [mul_div_cancel₀ _ hba]; ring
    rw [hr]
    field_simp [hba]
  have hcont : Continuous (fun r : ℝ => r ^ 2 * quintic ((b - r) / w)) := by
    unfold quintic; fun_prop
  have h2 : (∫ r in a..b, r ^ 2 * quintic ((b - r) / w)) = G b - G a :=
    integral_eq_sub_of_hasDerivAt hG (hcont.intervalIntegrable a b)
  rw [h1, h2]
  have hbb : (b - b) / w = 0 := by simp
  have hba1 : (b - a) / w = 1 := div_self hba
  dsimp only [G]
  rw [hbb, hba1]
  dsimp only [F]
  simp only [w]
  ring

/-- Exact 3D spherical volume ratio between `[4, 7]` and `[5.5, 10.5]` is `4807 / 14936`. -/
theorem radial_volume_ratio_fs40_to_iso :
    (((4 + 7 : ℝ) / 2) ^ 3 / 3 + ((4 + 7 : ℝ) / 2) * (7 - 4 : ℝ) ^ 2 / 28) /
      ((((11 / 2 : ℝ) + 21 / 2) / 2) ^ 3 / 3 +
        (((11 / 2 : ℝ) + 21 / 2) / 2) * ((21 / 2 : ℝ) - 11 / 2) ^ 2 / 28) =
    4807 / 14936 := by
  norm_num

/-! ## Section 4: Finite Multigraph Incidence & Positive-Part Living Cap Rewrite -/

theorem sat_loss {H x : ℝ} (hH : 0 < H) (hx : 0 ≤ x) :
    x - sat H x = excess H x := by
  unfold sat excess
  have hpos : H + x ≠ 0 := by linarith
  field_simp
  ring

theorem sat_mono {H x y : ℝ} (hH : 0 < H) (hx : 0 ≤ x) (hxy : x ≤ y) :
    sat H x ≤ sat H y := by
  unfold sat
  have hy : 0 ≤ y := hx.trans hxy
  rw [div_le_div_iff₀ (by linarith) (by linarith)]
  have hdiff : H * y * (H + x) - H * x * (H + y) = H ^ 2 * (y - x) := by ring
  have hnn : 0 ≤ H ^ 2 * (y - x) := mul_nonneg (sq_nonneg H) (sub_nonneg.mpr hxy)
  linarith

/-- Living nonnegative half-gain contributed by an edge of weight `w` and potential `V`. -/
def edgeGain (w V : ℝ) : ℝ := max 0 (-(w * V) / 2)

theorem edgeGain_nonneg (w V : ℝ) : 0 ≤ edgeGain w V := le_max_left _ _

theorem edgeGain_antitone {w V₁ V₂ : ℝ} (hw : 0 ≤ w) (hV : V₁ ≤ V₂) :
    edgeGain w V₂ ≤ edgeGain w V₁ := by
  unfold edgeGain
  apply max_le_max_left 0
  have : w * V₁ ≤ w * V₂ := mul_le_mul_of_nonneg_left hV hw
  linarith

theorem edgeGain_identity (w V : ℝ) :
    w * V + 2 * edgeGain w V = max (w * V) 0 := by
  unfold edgeGain
  by_cases h : w * V ≤ 0
  · rw [max_eq_right (by linarith), max_eq_right h]; ring
  · have hpos : 0 < w * V := lt_of_not_ge h
    rw [max_eq_left (by linarith), max_eq_left hpos.le]; ring

/-- Per-residue living load `z_i` in a single phase over finite multigraph edges `ε`
with endpoints `a e, b e : ι`. -/
def residueLoad {ι ε : Type*} [DecidableEq ι] [Fintype ε]
    (a b : ε → ι) (w V : ε → ℝ) (i : ι) : ℝ :=
  (∑ e : ε, if a e = i then edgeGain (w e) (V e) else 0) +
  (∑ e : ε, if b e = i then edgeGain (w e) (V e) else 0)

theorem residueLoad_nonneg {ι ε : Type*} [DecidableEq ι] [Fintype ε]
    (a b : ε → ι) (w V : ε → ℝ) (i : ι) :
    0 ≤ residueLoad a b w V i := by
  unfold residueLoad
  apply add_nonneg
  · exact Finset.sum_nonneg fun e _ => by split_ifs <;> [exact edgeGain_nonneg _ _; exact le_rfl]
  · exact Finset.sum_nonneg fun e _ => by split_ifs <;> [exact edgeGain_nonneg _ _; exact le_rfl]

theorem residueLoad_antitone {ι ε : Type*} [DecidableEq ι] [Fintype ε]
    (a b : ε → ι) (w V₁ V₂ : ε → ℝ)
    (hw : ∀ e, 0 ≤ w e) (hV : ∀ e, V₁ e ≤ V₂ e) (i : ι) :
    residueLoad a b w V₂ i ≤ residueLoad a b w V₁ i := by
  unfold residueLoad
  apply add_le_add
  · refine Finset.sum_le_sum fun e _ => ?_
    split_ifs
    · exact edgeGain_antitone (hw e) (hV e)
    · exact le_rfl
  · refine Finset.sum_le_sum fun e _ => ?_
    split_ifs
    · exact edgeGain_antitone (hw e) (hV e)
    · exact le_rfl

/-- Exact finite multigraph half-load conservation: `∑_i z_i = 2 ∑_e g_e`. -/
theorem sum_residueLoad_eq_two_sum_gain {ι ε : Type*} [DecidableEq ι] [Fintype ι] [Fintype ε]
    (a b : ε → ι) (w V : ε → ℝ) :
    (∑ i : ι, residueLoad a b w V i) = 2 * ∑ e : ε, edgeGain (w e) (V e) := by
  unfold residueLoad
  rw [Finset.sum_add_distrib]
  have h1 : (∑ i : ι, ∑ e : ε, if a e = i then edgeGain (w e) (V e) else 0) =
      ∑ e : ε, edgeGain (w e) (V e) := by
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun e _ => by simp
  have h2 : (∑ i : ι, ∑ e : ε, if b e = i then edgeGain (w e) (V e) else 0) =
      ∑ e : ε, edgeGain (w e) (V e) := by
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun e _ => by simp
  rw [h1, h2]; ring

/-- Single-phase living-cap nonpolar energy `∑_e w_e V_e + ∑_i excess(h_i, z_i)`. -/
def phaseCapLiveEnergy {ι ε : Type*} [DecidableEq ι] [Fintype ι] [Fintype ε]
    (a b : ε → ι) (h : ι → ℝ) (w V : ε → ℝ) : ℝ :=
  (∑ e : ε, w e * V e) + ∑ i : ι, excess (h i) (residueLoad a b w V i)

/-- Exact positive-part rewrite:
`∑_e w_e V_e + ∑_i z_i²/(h_i+z_i) = ∑_e max(w_e V_e, 0) - ∑_i h_i z_i/(h_i+z_i)`. -/
theorem phaseCapLiveEnergy_rewrite {ι ε : Type*} [DecidableEq ι] [Fintype ι] [Fintype ε]
    (a b : ε → ι) (h : ι → ℝ) (w V : ε → ℝ) (hh : ∀ i, 0 < h i) :
    phaseCapLiveEnergy a b h w V =
      (∑ e : ε, max (w e * V e) 0) -
        ∑ i : ι, sat (h i) (residueLoad a b w V i) := by
  unfold phaseCapLiveEnergy
  have hloss : (∑ i : ι, excess (h i) (residueLoad a b w V i)) =
      (∑ i : ι, residueLoad a b w V i) - ∑ i : ι, sat (h i) (residueLoad a b w V i) := by
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    exact (sat_loss (hh i) (residueLoad_nonneg a b w V i)).symm
  rw [hloss, sum_residueLoad_eq_two_sum_gain, Finset.mul_sum]
  have hcomb : (∑ e : ε, w e * V e) + (∑ e : ε, 2 * edgeGain (w e) (V e)) =
      ∑ e : ε, max (w e * V e) 0 := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun e _ => edgeGain_identity (w e) (V e)
  linarith

/-! ## Section 5: Componentwise Monotonicity in Edge Potentials & 3-Phase Averaging -/

/-- Monotonicity of single-phase living-cap energy in edge potentials `V_e`. -/
theorem phaseCapLiveEnergy_mono {ι ε : Type*} [DecidableEq ι] [Fintype ι] [Fintype ε]
    (a b : ε → ι) (h : ι → ℝ) (w V₁ V₂ : ε → ℝ)
    (hh : ∀ i, 0 < h i) (hw : ∀ e, 0 ≤ w e) (hV : ∀ e, V₁ e ≤ V₂ e) :
    phaseCapLiveEnergy a b h w V₁ ≤ phaseCapLiveEnergy a b h w V₂ := by
  rw [phaseCapLiveEnergy_rewrite a b h w V₁ hh, phaseCapLiveEnergy_rewrite a b h w V₂ hh]
  have hpos : (∑ e : ε, max (w e * V₁ e) 0) ≤ ∑ e : ε, max (w e * V₂ e) 0 :=
    Finset.sum_le_sum fun e _ =>
      max_le_max_right 0 (mul_le_mul_of_nonneg_left (hV e) (hw e))
  have hsat : (∑ i : ι, sat (h i) (residueLoad a b w V₂ i)) ≤
      ∑ i : ι, sat (h i) (residueLoad a b w V₁ i) :=
    Finset.sum_le_sum fun i _ =>
      sat_mono (hh i) (residueLoad_nonneg a b w V₂ i) (residueLoad_antitone a b w V₁ V₂ hw hV i)
  linarith

/-- Monotonicity of `excess(h, z)` on `z ≥ 0` when `h > 0`. -/
theorem excess_mono {h z₁ z₂ : ℝ} (hh : 0 < h) (hz1 : 0 ≤ z₁) (h12 : z₁ ≤ z₂) :
    excess h z₁ ≤ excess h z₂ := by
  unfold excess
  have hz2 : 0 ≤ z₂ := hz1.trans h12
  rw [div_le_div_iff₀ (by linarith) (by linarith)]
  have hdiff : z₂ ^ 2 * (h + z₁) - z₁ ^ 2 * (h + z₂) =
      (z₂ - z₁) * (h * (z₁ + z₂) + z₁ * z₂) := by ring
  have hnn : 0 ≤ (z₂ - z₁) * (h * (z₁ + z₂) + z₁ * z₂) :=
    mul_nonneg (sub_nonneg.mpr h12) (by positivity)
  linarith

/-- Exact phase-local upper bound on living-cap energy shift:
when `V₁ ≤ V₂` componentwise, `E(V₂) - E(V₁) ≤ ∑_e w_e (V₂ e - V₁ e)` because
excess `A(V₂) ≤ A(V₁)`. -/
theorem phaseCapLiveEnergy_diff_le_pair_diff {ι ε : Type*} [DecidableEq ι] [Fintype ι] [Fintype ε]
    (a b : ε → ι) (h : ι → ℝ) (w V₁ V₂ : ε → ℝ)
    (hh : ∀ i, 0 < h i) (hw : ∀ e, 0 ≤ w e) (hV : ∀ e, V₁ e ≤ V₂ e) :
    phaseCapLiveEnergy a b h w V₂ - phaseCapLiveEnergy a b h w V₁ ≤
      ∑ e : ε, w e * (V₂ e - V₁ e) := by
  unfold phaseCapLiveEnergy
  have hcap : (∑ i : ι, excess (h i) (residueLoad a b w V₂ i)) ≤
      ∑ i : ι, excess (h i) (residueLoad a b w V₁ i) :=
    Finset.sum_le_sum fun i _ =>
      excess_mono (hh i) (residueLoad_nonneg a b w V₂ i)
        (residueLoad_antitone a b w V₁ V₂ hw hV i)
  have hpair : (∑ e : ε, w e * V₂ e) - (∑ e : ε, w e * V₁ e) =
      ∑ e : ε, w e * (V₂ e - V₁ e) := by
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun e _ => by ring
  linarith

/-- 3-phase averaged living-cap nonpolar energy: each phase `p : Fin 3` uses full
physical edge weights `w e`, evaluates nonlinear saturation independently, and
averages across the three tip phases. -/
def npCapLiveEnergy {ι ε : Type*} [DecidableEq ι] [Fintype ι] [Fintype ε]
    (a b : ε → ι) (h : ι → ℝ) (w : ε → ℝ) (c K : Fin 3 → ε → ℝ) : ℝ :=
  (∑ p : Fin 3, phaseCapLiveEnergy a b h w (fun e => edgeClrPotential 6 (c p e) (K p e))) / 3

/-- 3-phase averaged nonpolar pair-only lag `L_pair` relative to equilibrium minimizers `K*`. -/
def npPairLag {ε : Type*} [Fintype ε]
    (w : ε → ℝ) (c K Kstar : Fin 3 → ε → ℝ) : ℝ :=
  (∑ p : Fin 3, ∑ e : ε,
    w e * (edgeClrPotential 6 (c p e) (K p e) - edgeClrPotential 6 (c p e) (Kstar p e))) / 3

/-! ## Section 6: Equilibrium Identity, Nonnegative Living Lag & Pair-Lag Upper Bound -/

theorem vmin_nonpos {r c k : ℝ} (hk : MinimizerGen r c k) :
    edgeClrPotential r c k ≤ 0 := by
  have h0 : edgeClrPotential r c 0 = 0 := by
    unfold edgeClrPotential; rw [log_I0_zero]; ring
  rw [← h0]; exact hk.2 0 le_rfl

/-- Exact equilibrium shielding identity: at `K = K*(c)`, every edge satisfies
`V_min ≤ 0`, so `edgeGain w V_min = -w V_min / 2`, matching `water::Solver::measure`
identically. -/
theorem npCapLive_eq_at_eq {ι ε : Type*} [DecidableEq ι] [Fintype ι] [Fintype ε]
    (w : ε → ℝ) (c Kstar : Fin 3 → ε → ℝ)
    (hmin : ∀ p e, MinimizerGen 6 (c p e) (Kstar p e)) (hw : ∀ e, 0 ≤ w e) :
    ∀ p e, edgeGain (w e) (edgeClrPotential 6 (c p e) (Kstar p e)) =
      -(w e * edgeClrPotential 6 (c p e) (Kstar p e)) / 2 := by
  intro p e
  unfold edgeGain
  have hv : edgeClrPotential 6 (c p e) (Kstar p e) ≤ 0 := vmin_nonpos (hmin p e)
  have hmul : w e * edgeClrPotential 6 (c p e) (Kstar p e) ≤ 0 :=
    mul_nonpos_of_nonneg_of_nonpos (hw e) hv
  exact max_eq_right (by linarith)

/-- Nonnegativity AND exact pair-lag upper bound of living-cap NP lag:
`0 ≤ E_live(K, c) - E_live(K*, c) ≤ L_pair(K, K*, c)`. -/
theorem npCapLive_lag_bounds {ι ε : Type*} [DecidableEq ι] [Fintype ι] [Fintype ε]
    (a b : ε → ι) (h : ι → ℝ) (w : ε → ℝ) (c K Kstar : Fin 3 → ε → ℝ)
    (hh : ∀ i, 0 < h i) (hw : ∀ e, 0 ≤ w e)
    (hK : ∀ p e, 0 ≤ K p e) (hmin : ∀ p e, MinimizerGen 6 (c p e) (Kstar p e)) :
    0 ≤ npCapLiveEnergy a b h w c K - npCapLiveEnergy a b h w c Kstar ∧
    npCapLiveEnergy a b h w c K - npCapLiveEnergy a b h w c Kstar ≤
      npPairLag w c K Kstar := by
  unfold npCapLiveEnergy npPairLag
  have hle_p : ∀ p : Fin 3,
      phaseCapLiveEnergy a b h w (fun e => edgeClrPotential 6 (c p e) (Kstar p e)) ≤
      phaseCapLiveEnergy a b h w (fun e => edgeClrPotential 6 (c p e) (K p e)) := by
    intro p
    exact phaseCapLiveEnergy_mono a b h w _ _ hh hw fun e => (hmin p e).2 (K p e) (hK p e)
  have hup_p : ∀ p : Fin 3,
      phaseCapLiveEnergy a b h w (fun e => edgeClrPotential 6 (c p e) (K p e)) -
        phaseCapLiveEnergy a b h w (fun e => edgeClrPotential 6 (c p e) (Kstar p e)) ≤
      ∑ e : ε, w e * (edgeClrPotential 6 (c p e) (K p e) - edgeClrPotential 6 (c p e) (Kstar p e)) := by
    intro p
    exact phaseCapLiveEnergy_diff_le_pair_diff a b h w _ _ hh hw fun e =>
      (hmin p e).2 (K p e) (hK p e)
  constructor
  · have hsum := Finset.sum_le_sum (s := Finset.univ) fun p _ => hle_p p
    linarith
  · have hsum := Finset.sum_le_sum (s := Finset.univ) fun p _ => hup_p p
    rw [Finset.sum_sub_distrib] at hsum
    linarith

/-! ## Section 7: Fixed-Coupling Alignment Monotonicity & Zero Same-Direction Opposition -/

theorem edgeClrPotential_antitone_c {r c₁ c₂ K : ℝ} (hc : c₁ ≤ c₂) (hK : 0 ≤ K) :
    edgeClrPotential r c₂ K ≤ edgeClrPotential r c₁ K := by
  unfold edgeClrPotential
  have hlog : 0 ≤ Real.log (I0 K) := log_I0_nonneg hK
  nlinarith

/-- Fixed-coupling alignment monotonicity: increasing `c` coordinatewise cannot increase
living-cap NP energy `E_live(K, c)`. -/
theorem npCapLive_antitone_c {ι ε : Type*} [DecidableEq ι] [Fintype ι] [Fintype ε]
    (a b : ε → ι) (h : ι → ℝ) (w : ε → ℝ) (c₁ c₂ K : Fin 3 → ε → ℝ)
    (hh : ∀ i, 0 < h i) (hw : ∀ e, 0 ≤ w e) (hK : ∀ p e, 0 ≤ K p e)
    (hc : ∀ p e, c₁ p e ≤ c₂ p e) :
    npCapLiveEnergy a b h w c₂ K ≤ npCapLiveEnergy a b h w c₁ K := by
  unfold npCapLiveEnergy
  have hsum :
      (∑ p : Fin 3, phaseCapLiveEnergy a b h w (fun e => edgeClrPotential 6 (c₂ p e) (K p e))) ≤
      ∑ p : Fin 3, phaseCapLiveEnergy a b h w (fun e => edgeClrPotential 6 (c₁ p e) (K p e)) := by
    refine Finset.sum_le_sum fun p _ => ?_
    exact phaseCapLiveEnergy_mono a b h w _ _ hh hw fun e =>
      edgeClrPotential_antitone_c (hc p e) (hK p e)
  linarith

/-- Equilibrium shielding is also antitone in `c`. -/
theorem npEq_antitone_c {ι ε : Type*} [DecidableEq ι] [Fintype ι] [Fintype ε]
    (a b : ε → ι) (h : ι → ℝ) (w : ε → ℝ) (c₁ c₂ K₁ K₂ : Fin 3 → ε → ℝ)
    (hh : ∀ i, 0 < h i) (hw : ∀ e, 0 ≤ w e) (hc : ∀ p e, c₁ p e ≤ c₂ p e)
    (hm₁ : ∀ p e, MinimizerGen 6 (c₁ p e) (K₁ p e))
    (hm₂ : ∀ p e, MinimizerGen 6 (c₂ p e) (K₂ p e)) :
    npCapLiveEnergy a b h w c₂ K₂ ≤ npCapLiveEnergy a b h w c₁ K₁ := by
  have h1 : npCapLiveEnergy a b h w c₂ K₂ ≤ npCapLiveEnergy a b h w c₂ K₁ := by
    unfold npCapLiveEnergy
    have hsum :
        (∑ p : Fin 3, phaseCapLiveEnergy a b h w (fun e => edgeClrPotential 6 (c₂ p e) (K₂ p e))) ≤
        ∑ p : Fin 3, phaseCapLiveEnergy a b h w (fun e => edgeClrPotential 6 (c₂ p e) (K₁ p e)) := by
      refine Finset.sum_le_sum fun p _ => ?_
      exact phaseCapLiveEnergy_mono a b h w _ _ hh hw fun e =>
        (hm₂ p e).2 (K₁ p e) (hm₁ p e).1
    linarith
  exact h1.trans (npCapLive_antitone_c a b h w c₁ c₂ K₁ hh hw (fun p e => (hm₁ p e).1) hc)

/-- Impossibility of same-direction opposition: whenever `c₂ ≥ c₁` (all_nonneg) or
`c₂ ≤ c₁` (all_nonpos) coordinatewise, the living-cap energy change and the
equilibrium energy change satisfy `ΔE_live * ΔE_eq ≥ 0`. -/
theorem no_same_direction_opposition {ι ε : Type*} [DecidableEq ι] [Fintype ι] [Fintype ε]
    (a b : ε → ι) (h : ι → ℝ) (w : ε → ℝ) (c₁ c₂ K K₁ K₂ : Fin 3 → ε → ℝ)
    (hh : ∀ i, 0 < h i) (hw : ∀ e, 0 ≤ w e) (hK : ∀ p e, 0 ≤ K p e)
    (hm₁ : ∀ p e, MinimizerGen 6 (c₁ p e) (K₁ p e))
    (hm₂ : ∀ p e, MinimizerGen 6 (c₂ p e) (K₂ p e))
    (hsame : (∀ p e, c₁ p e ≤ c₂ p e) ∨ (∀ p e, c₂ p e ≤ c₁ p e)) :
    0 ≤ (npCapLiveEnergy a b h w c₂ K - npCapLiveEnergy a b h w c₁ K) *
        (npCapLiveEnergy a b h w c₂ K₂ - npCapLiveEnergy a b h w c₁ K₁) := by
  rcases hsame with hup | hdn
  · have hL : npCapLiveEnergy a b h w c₂ K - npCapLiveEnergy a b h w c₁ K ≤ 0 :=
      sub_nonpos.mpr (npCapLive_antitone_c a b h w c₁ c₂ K hh hw hK hup)
    have hE : npCapLiveEnergy a b h w c₂ K₂ - npCapLiveEnergy a b h w c₁ K₁ ≤ 0 :=
      sub_nonpos.mpr (npEq_antitone_c a b h w c₁ c₂ K₁ K₂ hh hw hup hm₁ hm₂)
    exact mul_nonneg_of_nonpos_of_nonpos hL hE
  · have hL : 0 ≤ npCapLiveEnergy a b h w c₂ K - npCapLiveEnergy a b h w c₁ K :=
      sub_nonneg.mpr (npCapLive_antitone_c a b h w c₂ c₁ K hh hw hK hdn)
    have hE : 0 ≤ npCapLiveEnergy a b h w c₂ K₂ - npCapLiveEnergy a b h w c₁ K₁ :=
      sub_nonneg.mpr (npEq_antitone_c a b h w c₂ c₁ K₂ K₁ hh hw hdn hm₂ hm₁)
    exact mul_nonneg hL hE

/-! ## Section 8: Joint Simultaneous Discrete Lyapunov Descent (HB + Living-Cap NP) -/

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

theorem log_support {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) :
    R0 a * (b - a) ≤ Real.log (I0 b) - Real.log (I0 a) := by
  rcases lt_trichotomy a b with h | h | h
  · exact (log_bounds ha h).1
  · simp [h]
  · linarith only [(log_bounds hb h).2]

theorem step6_eq (c K : ℝ) : step6 c K = K + c * R0 K - K / 3 := by
  unfold step6 alignedCliffordCLR_U1
  rw [R_U1_eq_R0]
  ring

theorem step6_nonneg {c K : ℝ} (hc : 0 ≤ c) (hK : 0 ≤ K) : 0 ≤ step6 c K := by
  rw [step6_eq]
  have hR : 0 ≤ R0 K := by
    rcases hK.eq_or_lt with rfl | hpos
    · rw [R0_zero]
    · exact (div_pos (I1_pos K hpos) (I0_pos K)).le
  have hmul : 0 ≤ c * R0 K := mul_nonneg hc hR
  linarith

theorem step6_descent {c K : ℝ} (hc : 0 ≤ c) (hK : 0 ≤ K) :
    edgeClrPotential 6 c (step6 c K) + (5 / 6) * (step6 c K - K) ^ 2 ≤
      edgeClrPotential 6 c K := by
  have hnext := step6_nonneg hc hK
  have hlog := mul_le_mul_of_nonneg_left (log_support hK hnext) hc
  set Δ := step6 c K - K with hΔ_def
  have hstep : step6 c K = K + Δ := by linarith
  have hcR : c * R0 K = Δ + K / 3 := by
    have : Δ = c * R0 K - K / 3 := by rw [hΔ_def, step6_eq]; ring
    linarith
  unfold edgeClrPotential
  rw [hstep] at hlog ⊢
  have hbound : c * (Real.log (I0 (K + Δ)) - Real.log (I0 K)) ≥ (Δ + K / 3) * Δ := by
    have : c * (R0 K * (K + Δ - K)) = (c * R0 K) * Δ := by ring
    rw [hcR] at this
    linarith
  linarith

/-- Joint living HB (`r = 6`, weight `22`) + living-cap 3-phase NP (`r = 6`) free energy. -/
def jointHbNpCapLive {ι εₕ εₙ : Type*} [DecidableEq ι] [Fintype ι] [Fintype εₕ] [Fintype εₙ]
    (a b : εₙ → ι) (h : ι → ℝ) (c_hb K_hb : εₕ → ℝ)
    (w_np : εₙ → ℝ) (c_np K_np : Fin 3 → εₙ → ℝ) : ℝ :=
  22 * (∑ e : εₕ, edgeClrPotential 6 (c_hb e) (K_hb e)) +
    npCapLiveEnergy a b h w_np c_np K_np

/-- 3-phase simultaneous discrete Lyapunov nonincrease for living-cap NP
under the unmodified simultaneous `step6` CliffordCLR update. -/
theorem npCapLive_step6_descent {ι ε : Type*} [DecidableEq ι] [Fintype ι] [Fintype ε]
    (a b : ε → ι) (h : ι → ℝ) (w : ε → ℝ) (c K : Fin 3 → ε → ℝ)
    (hh : ∀ i, 0 < h i) (hw : ∀ e, 0 ≤ w e)
    (hc : ∀ p e, 0 ≤ c p e) (hK : ∀ p e, 0 ≤ K p e) :
    npCapLiveEnergy a b h w c (fun p e => step6 (c p e) (K p e)) ≤
      npCapLiveEnergy a b h w c K := by
  unfold npCapLiveEnergy
  have hsum :
      (∑ p : Fin 3, phaseCapLiveEnergy a b h w
        (fun e => edgeClrPotential 6 (c p e) (step6 (c p e) (K p e)))) ≤
      ∑ p : Fin 3, phaseCapLiveEnergy a b h w
        (fun e => edgeClrPotential 6 (c p e) (K p e)) := by
    refine Finset.sum_le_sum fun p _ => ?_
    refine phaseCapLiveEnergy_mono a b h w _ _ hh hw fun e => ?_
    have hd := step6_descent (hc p e) (hK p e)
    have hsq : 0 ≤ (5 / 6 : ℝ) * (step6 (c p e) (K p e) - K p e) ^ 2 := by positivity
    linarith
  linarith

/-- Simultaneous fixed-geometry discrete Lyapunov descent for coupled living backbone
H-bonds (`r = 6`, preserving exact `55/3` quadratic descent margin) and living-cap
3-phase nonpolar contacts (`r = 6`, exact nonincrease through nonlinear saturation). -/
theorem joint_hb_np_cap_live_descent {ι εₕ εₙ : Type*} [DecidableEq ι] [Fintype ι]
    [Fintype εₕ] [Fintype εₙ]
    (a b : εₙ → ι) (h : ι → ℝ) (c_hb K_hb : εₕ → ℝ)
    (w_np : εₙ → ℝ) (c_np K_np : Fin 3 → εₙ → ℝ)
    (hh : ∀ i, 0 < h i) (hchb : ∀ e, 0 ≤ c_hb e) (hKhb : ∀ e, 0 ≤ K_hb e)
    (hwnp : ∀ e, 0 ≤ w_np e) (hcnp : ∀ p e, 0 ≤ c_np p e) (hKnp : ∀ p e, 0 ≤ K_np p e) :
    let K_hb' := fun e => step6 (c_hb e) (K_hb e)
    let K_np' := fun p e => step6 (c_np p e) (K_np p e)
    jointHbNpCapLive a b h c_hb K_hb' w_np c_np K_np' +
      (55 / 3) * (∑ e : εₕ, (K_hb' e - K_hb e) ^ 2) ≤
      jointHbNpCapLive a b h c_hb K_hb w_np c_np K_np := by
  dsimp only
  unfold jointHbNpCapLive
  have hhb :
      (∑ e : εₕ, edgeClrPotential 6 (c_hb e) (step6 (c_hb e) (K_hb e))) +
        (5 / 6) * (∑ e : εₕ, (step6 (c_hb e) (K_hb e) - K_hb e) ^ 2) ≤
      ∑ e : εₕ, edgeClrPotential 6 (c_hb e) (K_hb e) := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    exact Finset.sum_le_sum fun e _ => step6_descent (hchb e) (hKhb e)
  have hnp := npCapLive_step6_descent a b h w_np c_np K_np hh hwnp hcnp hKnp
  linarith

#print axioms quintic_complement
#print axioms quintic_mem_Icc
#print axioms quintic_deriv
#print axioms quintic_monoOn
#print axioms fall_of_le
#print axioms fall_of_ge
#print axioms fall_mem_Icc
#print axioms fall_antitone
#print axioms fall_le_of_nested
#print axioms fall_fs40_le_iso
#print axioms sum_fs40_le_iso
#print axioms burial_mono
#print axioms burial_fs40_le_iso
#print axioms polar_fixed_credit_mono
#print axioms radial_volume_moment
#print axioms radial_volume_ratio_fs40_to_iso
#print axioms sat_loss
#print axioms sat_mono
#print axioms edgeGain_nonneg
#print axioms edgeGain_antitone
#print axioms edgeGain_identity
#print axioms residueLoad_nonneg
#print axioms residueLoad_antitone
#print axioms sum_residueLoad_eq_two_sum_gain
#print axioms phaseCapLiveEnergy_rewrite
#print axioms phaseCapLiveEnergy_mono
#print axioms excess_mono
#print axioms phaseCapLiveEnergy_diff_le_pair_diff
#print axioms vmin_nonpos
#print axioms npCapLive_eq_at_eq
#print axioms npCapLive_lag_bounds
#print axioms edgeClrPotential_antitone_c
#print axioms npCapLive_antitone_c
#print axioms npEq_antitone_c
#print axioms no_same_direction_opposition
#print axioms log_support
#print axioms step6_eq
#print axioms step6_nonneg
#print axioms step6_descent
#print axioms npCapLive_step6_descent
#print axioms joint_hb_np_cap_live_descent
end HydrationShell
