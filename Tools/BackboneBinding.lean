/-
Bounded 3D coordination saturation and joint living backbone/site CliffordCLR descent.

Extends `Tools/FoldCapacity.lean` and the rational site-saturation form of
`Tools/PeptideWater.lean` to:
1. Kissing-number-bounded rational 3D site coordination `rSat n S = n + (12 - n) S / ((12 - n) + S)`
   with exact bounds `n ≤ rSat n S < 12`, exact compression identity, literal terminal
   boundary `rSat 2 0 = 2`, and strict monotonicity.
2. Exact interior (`n = 4`, `H = 8`) supercritical and fast-recovery neighbor-sum
   thresholds under rational saturation: `B(S) · rSat 4 S > 4 ↔ S² - 3 S - 24 > 0`
   (`S > (3 + √105) / 2`) and `B(S) · rSat 4 S > 8 ↔ S > 24`.
3. Uniform equilibrium free-energy bounds via `0 ≤ log I₀(K) ≤ K`:
   `-c² r / 4 ≤ V_min(c, r) ≤ 0`, yielding `-3 < V_min(c, rSat n S) ≤ 0`
   (weighted site floor `-4.8`) and `-3/2 ≤ V_min(c, 6) ≤ 0` (weighted HB floor `-33`).
4. Invariant coupling boxes `0 ≤ K_g ≤ 6` (sites under `rSat`) and `0 < K_hb ≤ 3`
   (backbone H-bond edges at `r = 6`).
5. Exact simultaneous fixed-geometry discrete Lyapunov descent for coupled site and
   backbone hydrogen-bond CliffordCLR updates, plus exact cancellation of the quadratic
   HB penalty across fixed-coupling geometry proposals.

HONEST SCOPE:
- Exact real-number algebra and fixed-geometry scalar CLR dynamics.
- Does not claim convergence of the discrete coupled backbone/rotamer search,
  floating-point error bounds, physical necessity of the sphere-packing ceiling for
  distance-weighted Cα sums, or biological fold recovery.
-/
import Foundation.Rung3_Biology.LivingPeptideCliffordRotorsAndKineticAnnealing
import Foundation.Rung0_Substrate.ProjectedAscent

set_option autoImplicit false
noncomputable section
namespace BackboneBinding

open Foundation Foundation.Bessel Foundation.Rung0 Set
open Foundation.Rung0.CliffordMotherPrimitive (R_U1_eq_R0)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedCliffordCLR_U1 alignedCliffordCLR_U1_existsUnique_iff)
open Foundation.Rung3.LivingPeptideCliffordRotorsAndKineticAnnealing
  (edgeClrPotential edgeClrPotential_unique_min_subcrit
   edgeClrPotential_unique_min_supercrit log_I0_zero log_I0_nonneg)

/-! ## Section 1: Rational Saturation & Bounded 3D Coordination -/

/-- Rational saturation with finite remaining capacity `H > 0` (mirrors `PeptideWater.sat`). -/
def sat (H S : ℝ) : ℝ := H * S / (H + S)

/-- Kissing-number-capped (`12`) 3D local site coordination for `n` local neighbors and
non-local Cα shell sum `S ≥ 0`. -/
def rSat (n S : ℝ) : ℝ := n + sat (12 - n) S

/-- Smooth local burial fraction from non-local Cα shell sum `S ≥ 0`. -/
def burial (S : ℝ) : ℝ := S / (6 + S)

/-- Effective interior (`n = 4`) saturated product `B(S) · rSat 4 S` under full pairing. -/
def satProductInterior (S : ℝ) : ℝ := burial S * rSat 4 S

theorem sat_bounds {H S : ℝ} (hH : 0 < H) (hS : 0 ≤ S) :
    0 ≤ sat H S ∧ sat H S < H := by
  unfold sat
  refine ⟨by positivity, (div_lt_iff₀ (by positivity : 0 < H + S)).2 ?_⟩
  nlinarith

theorem sat_loss {H S : ℝ} (hH : 0 < H) (hS : 0 ≤ S) :
    S - sat H S = S ^ 2 / (H + S) := by
  have hden : H + S ≠ 0 := by linarith
  unfold sat
  field_simp [hden]
  ring

theorem sat_increment {H S d : ℝ} (hH : 0 < H) (hS : 0 ≤ S) (hd : 0 ≤ d) :
    sat H (S + d) - sat H S = H ^ 2 * d / ((H + S) * (H + (S + d))) := by
  have h1 : H + S ≠ 0 := by linarith
  have h2 : H + (S + d) ≠ 0 := by linarith
  unfold sat
  field_simp [h1, h2]
  ring

theorem sat_strictMono {H : ℝ} (hH : 0 < H) : StrictMonoOn (sat H) (Ici (0 : ℝ)) := by
  intro x hx y _ hxy
  have hx0 : 0 ≤ x := hx
  have hd : 0 < y - x := sub_pos.mpr hxy
  have hinc := sat_increment hH hx0 hd.le
  rw [show x + (y - x) = y by ring] at hinc
  apply sub_pos.mp
  rw [hinc]
  have hy0 : 0 ≤ y := hx0.trans hxy.le
  positivity

theorem rSat_bounds {n S : ℝ} (hn : n < 12) (hS : 0 ≤ S) :
    n ≤ rSat n S ∧ rSat n S < 12 ∧ rSat n S ≤ n + S := by
  have hH : 0 < 12 - n := by linarith
  obtain ⟨h0, hlt⟩ := sat_bounds hH hS
  have hloss := sat_loss hH hS
  have hsq : 0 ≤ S ^ 2 / (12 - n + S) := by positivity
  unfold rSat
  refine ⟨by linarith, by linarith, by linarith⟩

theorem rSat_compression {n S : ℝ} (hn4 : n ≤ 4) (hS : 0 ≤ S) :
    (n + S) - rSat n S = S ^ 2 / ((12 - n) + S) := by
  have hH : 0 < 12 - n := by linarith
  unfold rSat
  linarith [sat_loss hH hS]

theorem rSat_terminal_zero : rSat 2 0 = 2 := by
  unfold rSat sat
  norm_num

theorem rSat_strictMono {n : ℝ} (hn4 : n ≤ 4) : StrictMonoOn (rSat n) (Ici (0 : ℝ)) := by
  have hH : 0 < 12 - n := by linarith
  intro x hx y hy hxy
  unfold rSat
  linarith [sat_strictMono hH hx hy hxy]

/-! ## Section 2: Exact Interior Activation & Fast-Recovery Thresholds -/

theorem satProductInterior_eq {S : ℝ} (hS : 0 ≤ S) :
    satProductInterior S = S * (32 + 12 * S) / ((6 + S) * (8 + S)) := by
  have h6 : 6 + S ≠ 0 := by linarith
  have h8 : 8 + S ≠ 0 := by linarith
  unfold satProductInterior burial rSat sat
  field_simp [h6, h8]
  ring

theorem interior_sat_supercrit_iff {S : ℝ} (hS : 0 ≤ S) :
    4 < satProductInterior S ↔ 0 < S ^ 2 - 3 * S - 24 := by
  rw [satProductInterior_eq hS]
  have hden : 0 < (6 + S) * (8 + S) := by positivity
  rw [lt_div_iff₀ hden]
  constructor <;> intro h <;> nlinarith

theorem interior_sat_supercrit_sqrt_iff {S : ℝ} (hS : 0 ≤ S) :
    4 < satProductInterior S ↔ (3 + Real.sqrt 105) / 2 < S := by
  rw [interior_sat_supercrit_iff hS]
  have hsq : Real.sqrt 105 ^ 2 = 105 := Real.sq_sqrt (by norm_num)
  have hsqrt_pos : 0 < Real.sqrt 105 := Real.sqrt_pos.mpr (by norm_num)
  constructor
  · intro h
    have h1 : Real.sqrt 105 ^ 2 < (2 * S - 3) ^ 2 := by nlinarith
    have h2 : 0 < 2 * S - 3 := by nlinarith
    have h3 : Real.sqrt 105 < 2 * S - 3 := by nlinarith
    linarith
  · intro h
    have h1 : Real.sqrt 105 < 2 * S - 3 := by linarith
    have h2 : Real.sqrt 105 ^ 2 < (2 * S - 3) ^ 2 := by nlinarith
    nlinarith

theorem interior_sat_fast_recovery_iff {S : ℝ} (hS : 0 ≤ S) :
    8 < satProductInterior S ↔ 24 < S := by
  rw [satProductInterior_eq hS]
  have hden : 0 < (6 + S) * (8 + S) := by positivity
  rw [lt_div_iff₀ hden]
  constructor <;> intro h <;> nlinarith

theorem satProductInterior_lt_twelve {S : ℝ} (hS : 0 ≤ S) :
    satProductInterior S < 12 := by
  have hB : burial S < 1 := by
    unfold burial
    rw [div_lt_one (by linarith : 0 < 6 + S)]
    linarith
  have hB0 : 0 ≤ burial S := by unfold burial; positivity
  obtain ⟨hr0, hr12, _⟩ := rSat_bounds (n := 4) (by norm_num) hS
  unfold satProductInterior
  nlinarith

theorem satProductInterior_strictMono :
    StrictMonoOn satProductInterior (Ici (0 : ℝ)) := by
  intro a ha b hb hab
  have ha0 : 0 ≤ a := ha
  have hb0 : 0 ≤ b := hb
  have hB_mono : burial a < burial b := by
    unfold burial
    rw [div_lt_div_iff₀ (by linarith) (by linarith)]
    nlinarith
  have hr_mono : rSat 4 a < rSat 4 b := rSat_strictMono le_rfl ha hb hab
  have hBa : 0 ≤ burial a := by unfold burial; positivity
  have hra : 0 < rSat 4 a := by
    have := (rSat_bounds (n := 4) (by norm_num) ha0).1
    linarith
  unfold satProductInterior
  nlinarith

/-! ## Section 3: Uniform Free-Energy Floor & Bessel Support -/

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

/-- Upper linear envelope `log I₀(K) ≤ K` on `[0, ∞)` (strict for `K > 0`). -/
theorem log_I0_le_self {K : ℝ} (hK : 0 ≤ K) : Real.log (I0 K) ≤ K := by
  rcases hK.eq_or_lt with rfl | hpos
  · rw [log_I0_zero]
  · have hup := (log_bounds le_rfl hpos).2
    rw [log_I0_zero, sub_zero, sub_zero] at hup
    have hR : R0 K < 1 := R0_lt_one K
    nlinarith

/-- Quadratic completion lower bound for `V(K, c, r) = K²/r - c log I₀(K)`. -/
theorem edgeClrPotential_quad_lower {r c K : ℝ} (hr : 0 < r) (hc : 0 ≤ c) (hK : 0 ≤ K) :
    (K - c * r / 2) ^ 2 / r - c ^ 2 * r / 4 ≤ edgeClrPotential r c K := by
  unfold edgeClrPotential
  have hlog := mul_le_mul_of_nonneg_left (log_I0_le_self hK) hc
  have hid : (K - c * r / 2) ^ 2 / r - c ^ 2 * r / 4 = K ^ 2 / r - c * K := by
    field_simp [hr.ne']
    ring
  linarith

theorem edgeClrPotential_lower_bound {r c K : ℝ} (hr : 0 < r) (hc : 0 ≤ c) (hK : 0 ≤ K) :
    -(c ^ 2 * r / 4) ≤ edgeClrPotential r c K := by
  have hq := edgeClrPotential_quad_lower hr hc hK
  have hsq : 0 ≤ (K - c * r / 2) ^ 2 / r := by positivity
  linarith

/-- Global minimizer of `edgeClrPotential r c` on `[0, ∞)`. -/
def MinimizerGen (r c k : ℝ) : Prop :=
  0 ≤ k ∧ ∀ x : ℝ, 0 ≤ x → edgeClrPotential r c k ≤ edgeClrPotential r c x

/-- Uniform boundedness of equilibrium site energy under `r < 12`: `-3 < V_min(c, r) ≤ 0`. -/
theorem vmin_uniform_bounds {r c k : ℝ} (hr0 : 0 < r) (hr12 : r < 12)
    (hc0 : 0 ≤ c) (hc1 : c ≤ 1) (hk : MinimizerGen r c k) :
    (-3 : ℝ) < edgeClrPotential r c k ∧ edgeClrPotential r c k ≤ 0 := by
  have hlow := edgeClrPotential_lower_bound hr0 hc0 hk.1
  have hcsq : c ^ 2 ≤ 1 := by nlinarith
  have hcr : c ^ 2 * r < 12 := by nlinarith
  have h0 : edgeClrPotential r c 0 = 0 := by
    unfold edgeClrPotential; rw [log_I0_zero]; ring
  exact ⟨by linarith, by rw [← h0]; exact hk.2 0 le_rfl⟩

/-- Weighted site equilibrium energy floor: `-4.8 < 1.60 · V_min(c, rSat n S) ≤ 0`. -/
theorem weighted_site_vmin_bounds {n S c k : ℝ} (hn2 : 2 ≤ n) (hn4 : n ≤ 4) (hS : 0 ≤ S)
    (hc0 : 0 ≤ c) (hc1 : c ≤ 1) (hk : MinimizerGen (rSat n S) c k) :
    (-4.8 : ℝ) < 1.60 * edgeClrPotential (rSat n S) c k ∧
      1.60 * edgeClrPotential (rSat n S) c k ≤ 0 := by
  obtain ⟨hrn, hr12, _⟩ := rSat_bounds (n := n) (by linarith) hS
  obtain ⟨hlo, hhi⟩ := vmin_uniform_bounds (by linarith) hr12 hc0 hc1 hk
  exact ⟨by linarith, by linarith⟩

/-- Uniform backbone H-bond (`r = 6`) equilibrium floor: `-3/2 ≤ V_min(c, 6) ≤ 0`. -/
theorem hb_vmin_uniform_bounds {c k : ℝ} (hc0 : 0 ≤ c) (hc1 : c ≤ 1)
    (hk : MinimizerGen 6 c k) :
    (-(3 / 2 : ℝ)) ≤ edgeClrPotential 6 c k ∧ edgeClrPotential 6 c k ≤ 0 := by
  have hlow := edgeClrPotential_lower_bound (by norm_num : (0 : ℝ) < 6) hc0 hk.1
  have hcsq : c ^ 2 ≤ 1 := by nlinarith
  have h0 : edgeClrPotential 6 c 0 = 0 := by
    unfold edgeClrPotential; rw [log_I0_zero]; ring
  exact ⟨by nlinarith, by rw [← h0]; exact hk.2 0 le_rfl⟩

/-! ## Section 4: Coupling Invariants & Joint Discrete Lyapunov Descent -/

/-- Unit-step (`η = 1`) explicit CliffordCLR bond update at coordination `r`. -/
def stepGen (r c K : ℝ) : ℝ := K + alignedCliffordCLR_U1 1 r c K

theorem stepGen_eq (r c K : ℝ) :
    stepGen r c K = K + c * R0 K - 2 * K / r := by
  unfold stepGen alignedCliffordCLR_U1
  rw [R_U1_eq_R0]
  ring

theorem absorbing_zero (r c : ℝ) : stepGen r c 0 = 0 := by
  rw [stepGen_eq, R0_zero]
  ring

theorem stepGen_nonneg {r c K : ℝ} (hr : 2 ≤ r) (hc : 0 ≤ c) (hK : 0 ≤ K) :
    0 ≤ stepGen r c K := by
  rw [stepGen_eq]
  have hr0 : 0 < r := by linarith
  have hR : 0 ≤ R0 K := by
    rcases hK.eq_or_lt with rfl | hpos
    · rw [R0_zero]
    · exact (div_pos (I1_pos K hpos) (I0_pos K)).le
  have hterm : 2 * K / r ≤ K := (div_le_iff₀ hr0).2 (by nlinarith)
  have hmul : 0 ≤ c * R0 K := mul_nonneg hc hR
  linarith

theorem stepGen_pos {r c K : ℝ} (hr : 2 < r) (hc : 0 ≤ c) (hK : 0 < K) :
    0 < stepGen r c K := by
  rw [stepGen_eq]
  have hr0 : 0 < r := by linarith
  have hR : 0 < R0 K := div_pos (I1_pos K hK) (I0_pos K)
  have hterm : 2 * K / r < K := (div_lt_iff₀ hr0).2 (by nlinarith)
  have hmul : 0 ≤ c * R0 K := mul_nonneg hc hR.le
  linarith

theorem stepGen_le_bound {r c K B : ℝ} (hr : 2 ≤ r) (hc : 0 ≤ c)
    (hKB : K ≤ B) (hcr : c * r / 2 ≤ B) :
    stepGen r c K ≤ B := by
  rw [stepGen_eq]
  have hr0 : 0 < r := by linarith
  have hcR : c * R0 K ≤ c := by
    rcases hc.eq_or_lt with rfl | hcp
    · simp
    · exact (mul_lt_mul_of_pos_left (R0_lt_one K) hcp).le.trans (by linarith)
  have h1 : 0 ≤ 1 - 2 / r := by
    have : 2 / r ≤ 1 := (div_le_one hr0).mpr hr
    linarith
  have h2 : (1 - 2 / r) * K ≤ (1 - 2 / r) * B := mul_le_mul_of_nonneg_left hKB h1
  have h3 : (2 / r) * (c * r / 2) ≤ (2 / r) * B := mul_le_mul_of_nonneg_left hcr (by positivity)
  have h4 : (2 / r) * (c * r / 2) = c := by field_simp [hr0.ne']
  have h5 : K + c - 2 * K / r = (1 - 2 / r) * K + c := by ring
  linarith

/-- Invariant coupling box `0 ≤ K_g ≤ 6` for every site under `rSat n S`. -/
theorem site_step_invariant {n S c K : ℝ} (hn2 : 2 ≤ n) (hn4 : n ≤ 4) (hS : 0 ≤ S)
    (hc0 : 0 ≤ c) (hc1 : c ≤ 1) (hK0 : 0 ≤ K) (hK6 : K ≤ 6) :
    0 ≤ stepGen (rSat n S) c K ∧ stepGen (rSat n S) c K ≤ 6 := by
  obtain ⟨hrn, hr12, _⟩ := rSat_bounds (n := n) (by linarith) hS
  have hr2 : 2 ≤ rSat n S := by linarith
  have hcr : c * rSat n S / 2 ≤ 6 := by nlinarith
  exact ⟨stepGen_nonneg hr2 hc0 hK0, stepGen_le_bound hr2 hc0 hK6 hcr⟩

/-- Invariant positive coupling box `0 < K_hb ≤ 3` for every backbone H-bond edge (`r = 6`). -/
theorem hb_step_invariant {c K : ℝ} (hc0 : 0 ≤ c) (hc1 : c ≤ 1) (hK0 : 0 < K) (hK3 : K ≤ 3) :
    0 < stepGen 6 c K ∧ stepGen 6 c K ≤ 3 :=
  ⟨stepGen_pos (by norm_num) hc0 hK0,
   stepGen_le_bound (by norm_num) hc0 hK3 (by linarith)⟩

/-- Exact single-edge fixed-geometry discrete Lyapunov descent for `r ≥ 2`. -/
theorem stepGen_descent {r c K : ℝ} (hr : 2 ≤ r) (hc : 0 ≤ c) (hK : 0 ≤ K) :
    edgeClrPotential r c (stepGen r c K) + (1 - 1 / r) * (stepGen r c K - K) ^ 2 ≤
      edgeClrPotential r c K := by
  have hr0 : 0 < r := by linarith
  have hnext := stepGen_nonneg hr hc hK
  have hlog := mul_le_mul_of_nonneg_left (log_support hK hnext) hc
  set Δ := stepGen r c K - K with hΔ_def
  have hstep : stepGen r c K = K + Δ := by linarith
  have hΔeq : Δ = c * R0 K - 2 * K / r := by rw [hΔ_def, stepGen_eq]; ring
  have hcR : c * R0 K = Δ + 2 * K / r := by linarith
  unfold edgeClrPotential
  rw [hstep] at hlog ⊢
  have hquad : (K + Δ) ^ 2 / r - K ^ 2 / r = 2 * K / r * Δ + Δ ^ 2 / r := by
    field_simp [hr0.ne']; ring
  have hbound : c * (Real.log (I0 (K + Δ)) - Real.log (I0 K)) ≥ (Δ + 2 * K / r) * Δ := by
    have : c * (R0 K * (K + Δ - K)) = (c * R0 K) * Δ := by ring
    rw [hcR] at this
    linarith
  have hcoeff : (1 - 1 / r) * Δ ^ 2 = Δ ^ 2 - Δ ^ 2 / r := by ring
  linarith

/-- Joint CLR energy for polar sites (`w_s`, coordination `r_s`) and backbone H-bonds
(`w_hb`, fixed `r = 6`). -/
def jointEnergy {ι ε : Type*} [Fintype ι] [Fintype ε]
    (w_s : ℝ) (r_s c_s K_s : ι → ℝ)
    (w_hb : ℝ) (c_hb K_hb : ε → ℝ) : ℝ :=
  w_s * (∑ g, edgeClrPotential (r_s g) (c_s g) (K_s g)) +
    w_hb * (∑ e, edgeClrPotential 6 (c_hb e) (K_hb e))

/-- Simultaneous fixed-geometry discrete Lyapunov descent for both living site couplings
and living backbone H-bond couplings. -/
theorem joint_living_descent {ι ε : Type*} [Fintype ι] [Fintype ε]
    {w_s w_hb : ℝ} (hws : 0 ≤ w_s) (hwhb : 0 ≤ w_hb)
    (r_s c_s K_s : ι → ℝ) (c_hb K_hb : ε → ℝ)
    (hr : ∀ g, 2 ≤ r_s g) (hcs : ∀ g, 0 ≤ c_s g) (hKs : ∀ g, 0 ≤ K_s g)
    (hchb : ∀ e, 0 ≤ c_hb e) (hKhb : ∀ e, 0 ≤ K_hb e) :
    let K_s' := fun g => stepGen (r_s g) (c_s g) (K_s g)
    let K_hb' := fun e => stepGen 6 (c_hb e) (K_hb e)
    jointEnergy w_s r_s c_s K_s' w_hb c_hb K_hb' +
      w_s * (∑ g, (1 - 1 / r_s g) * (K_s' g - K_s g) ^ 2) +
      w_hb * (5 / 6) * (∑ e, (K_hb' e - K_hb e) ^ 2) ≤
      jointEnergy w_s r_s c_s K_s w_hb c_hb K_hb := by
  dsimp only
  unfold jointEnergy
  have hsite :
      (∑ g, edgeClrPotential (r_s g) (c_s g) (stepGen (r_s g) (c_s g) (K_s g))) +
        (∑ g, (1 - 1 / r_s g) * (stepGen (r_s g) (c_s g) (K_s g) - K_s g) ^ 2) ≤
      ∑ g, edgeClrPotential (r_s g) (c_s g) (K_s g) := by
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_le_sum fun g _ => stepGen_descent (hr g) (hcs g) (hKs g)
  have hhb :
      (∑ e, edgeClrPotential 6 (c_hb e) (stepGen 6 (c_hb e) (K_hb e))) +
        (5 / 6) * (∑ e, (stepGen 6 (c_hb e) (K_hb e) - K_hb e) ^ 2) ≤
      ∑ e, edgeClrPotential 6 (c_hb e) (K_hb e) := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_le_sum fun e _ => ?_
    have h1 := stepGen_descent (r := 6) (by norm_num) (hchb e) (hKhb e)
    norm_num at h1
    exact h1
  have hsite_w := mul_le_mul_of_nonneg_left hsite hws
  have hhb_w := mul_le_mul_of_nonneg_left hhb hwhb
  linarith

/-- Specialized protein joint descent with the inherited site weight `1.60` and HB weight `22`. -/
theorem protein_joint_descent {ι ε : Type*} [Fintype ι] [Fintype ε]
    (r_s c_s K_s : ι → ℝ) (c_hb K_hb : ε → ℝ)
    (hr : ∀ g, 2 ≤ r_s g) (hcs : ∀ g, 0 ≤ c_s g) (hKs : ∀ g, 0 ≤ K_s g)
    (hchb : ∀ e, 0 ≤ c_hb e) (hKhb : ∀ e, 0 ≤ K_hb e) :
    let K_s' := fun g => stepGen (r_s g) (c_s g) (K_s g)
    let K_hb' := fun e => stepGen 6 (c_hb e) (K_hb e)
    jointEnergy 1.60 r_s c_s K_s' 22 c_hb K_hb' +
      1.60 * (∑ g, (1 - 1 / r_s g) * (K_s' g - K_s g) ^ 2) +
      (55 / 3) * (∑ e, (K_hb' e - K_hb e) ^ 2) ≤
      jointEnergy 1.60 r_s c_s K_s 22 c_hb K_hb := by
  have h := joint_living_descent (w_s := 1.60) (w_hb := 22) (by norm_num) (by norm_num)
    r_s c_s K_s c_hb K_hb hr hcs hKs hchb hKhb
  have hcoeff : (22 : ℝ) * (5 / 6) = 55 / 3 := by norm_num
  simpa [hcoeff] using h

/-- Exact cancellation of the fixed-coupling quadratic HB penalty across backbone proposals. -/
theorem hb_geometry_diff_identity {ε : Type*} [Fintype ε]
    (c₁ c₂ K : ε → ℝ) :
    22 * (∑ e, edgeClrPotential 6 (c₂ e) (K e)) -
      22 * (∑ e, edgeClrPotential 6 (c₁ e) (K e)) =
    -22 * (∑ e, (c₂ e - c₁ e) * Real.log (I0 (K e))) := by
  unfold edgeClrPotential
  rw [← mul_sub, ← Finset.sum_sub_distrib, show (-22 : ℝ) = -(22 : ℝ) by norm_num, neg_mul,
    ← mul_neg, ← Finset.sum_neg_distrib]
  congr 1
  refine Finset.sum_congr rfl fun e _ => ?_
  ring

#print axioms sat_bounds
#print axioms sat_loss
#print axioms sat_increment
#print axioms sat_strictMono
#print axioms rSat_bounds
#print axioms rSat_compression
#print axioms rSat_terminal_zero
#print axioms rSat_strictMono
#print axioms satProductInterior_eq
#print axioms interior_sat_supercrit_iff
#print axioms interior_sat_supercrit_sqrt_iff
#print axioms interior_sat_fast_recovery_iff
#print axioms satProductInterior_lt_twelve
#print axioms satProductInterior_strictMono
#print axioms log_support
#print axioms log_I0_le_self
#print axioms edgeClrPotential_quad_lower
#print axioms edgeClrPotential_lower_bound
#print axioms vmin_uniform_bounds
#print axioms weighted_site_vmin_bounds
#print axioms hb_vmin_uniform_bounds
#print axioms stepGen_eq
#print axioms absorbing_zero
#print axioms stepGen_nonneg
#print axioms stepGen_pos
#print axioms stepGen_le_bound
#print axioms site_step_invariant
#print axioms hb_step_invariant
#print axioms stepGen_descent
#print axioms joint_living_descent
#print axioms protein_joint_descent
#print axioms hb_geometry_diff_identity
end BackboneBinding
