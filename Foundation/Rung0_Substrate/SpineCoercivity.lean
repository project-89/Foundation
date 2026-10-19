/-
Rung 0 (substrate) — THE BODY ENERGY IS BOUNDED BELOW, WITH AN EXPLICIT CONSTANT (AUDIT TG4; LEGALITY L3).

THE ORGANISM PIECE (`legality/body_legality.py` L3; `w1/organism_w1.py`; `v05/organism.py` `mu_g_vectors`): a settle
descends, or samples at temperature T, one explicit energy
  `H(w) = Σ_k V_k(|w_k|²) − ½ Re w†Cw + λ Σ_{a<b} A_a A_b − Re Σ_τ T_τ conj(w_i) w_j w_k − Re Σ_k conj(w_k) u_k`,
  `V(ρ) = −(μ/2)ρ − (g/4)ρ² + (s/6)ρ³`,
with the P and L units quartic (`g = −1, s = 0`) and the hidden units sextic (`s > 0`). `exp(−H/T)` is a probability
density, and a settle a sample of one Gibbs law, only if `H` is bounded below. L3 checks this on a grid `|w_k| ≤ 30`;
it reported `all_units_coercive = False` on seed 104.

WHAT IS PROVEN (kernel-checked; Mathlib):
* `cubic_lower`, `quartic_lower`: explicit lower bounds for `d x³ − p x² − r x` (x ≥ 0) and `(γ/2) x² − B x`.
* `site_lower`: one unit's energy `V(a²) − κ a² − τ a³ − ν a` (a ≥ 0) is at least `−siteM`, an explicit constant,
  whenever the unit is sextic (`s > 0`) or quartic (`s = 0, g < 0`). The cubic and linear terms are absorbed by AM-GM
  (`a³ ≤ (a² + a⁴)/2`, `a ≤ (1 + a²)/2`, `τ a³ ≤ (γ/2) a⁴ + τ²/(2γ) a²`).
* `pair_lower`: the organism's pair energy (SpineGauge.cartesianEnergy, the twisted spine A_H) is at least
  `−Σ_k κ_k |w_k|²`, `κ_k = (Σ_j |C_kj| + Σ_j |C_jk|)/4` (Gershgorin form; no operator norm, any complex C).
* `triad_lower`: the three-body term is at least `−Σ_k τ_k |w_k|³`, `τ_k = Σ_τ |T_τ| · #(slots of τ at k)/3` (AM-GM).
* `drive_lower`: the drive term is at least `−Σ_k |u_k| |w_k|`.
* `slBody_bounded_below` (ROOTED: twisted A_H + Stuart–Landau + drive) and `body_bounded_below` (adds the proposed
  laws A_inh and A_T): if every unit is sextic or quartic (and λ ≥ 0), then `H(w) ≥ −Σ_k siteM_k` for EVERY `w`,
  with `siteM_k` explicit in `(μ_k, g_k, s_k, κ_k, τ_k, |u_k|)`.

CONSEQUENCES FOR THE KNOBS:
* Boundedness holds for EVERY coupling C and EVERY triad tensor T: a quartic unit's `a⁴` dominates any cubic triad
  term. So `T_ROW_CAP` (1.10) is not a legality condition. It is the clip-avoidance condition its docstring derives
  (keep the energy's minimum inside the amplitude box), and L3's verdict on seed 104 cannot mean an unbounded energy:
  every W1 unit is quartic (P, L: `g = −1, s = 0`) or sextic (hidden: `s6_h = 1`), so the failing part is the grid's
  own test (the flag also asks for the site minimum inside `|w| ≤ 30` and a rise at the grid's end).
* What T controls is the DEPTH: a quartic unit's constant grows like `τ⁴/|g|³` (exactly `27 τ⁴/(256 γ³)` for
  `γ a⁴ − τ a³`), which is how a large triad drives amplitudes into the clip.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.SpineGauge
import Foundation.Rung0_Substrate.SpineStuartLandau
import Foundation.Rung0_Substrate.SpineInhibition
import Foundation.Rung0_Substrate.SpineTriad

namespace Foundation.Rung0.SpineCoercivity

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.SpineStuartLandau (landau)
open Foundation.Rung0.SpineGauge (cartesianEnergy)
open Foundation.Rung0.SpineInhibition (inhEnergy inhEnergy_nonneg)
open Foundation.Rung0.SpineTriad (triEnergy triTerm)

variable {n M : ℕ} {ι : Type*} [Fintype ι]

/-! ## 1. One-variable bounds -/

/-- The cut of the cubic bound: `R = 1 + (p + r)/d`. -/
noncomputable def cubR (d p r : ℝ) : ℝ := 1 + (p + r) / d

/-- The cubic bound's constant: `p R² + r R`. -/
noncomputable def cubM (d p r : ℝ) : ℝ := p * cubR d p r ^ 2 + r * cubR d p r

/-- For `x ≥ 0`, `d > 0`, `p, r ≥ 0`: `d x³ − p x² − r x ≥ −(p R² + r R)`, `R = 1 + (p + r)/d`. Below `R` the cubic
term is nonnegative and the others are bounded; above it `d x³ ≥ (d + p + r) x² ≥ p x² + r x`. -/
theorem cubic_lower {d p r x : ℝ} (hd : 0 < d) (hp : 0 ≤ p) (hr : 0 ≤ r) (hx : 0 ≤ x) :
    -cubM d p r ≤ d * x ^ 3 - p * x ^ 2 - r * x := by
  unfold cubM
  have hq : 0 ≤ (p + r) / d := div_nonneg (add_nonneg hp hr) hd.le
  have hR1 : 1 ≤ cubR d p r := by unfold cubR; linarith
  have hdR : d * cubR d p r = d + (p + r) := by
    unfold cubR; field_simp
  set R := cubR d p r
  by_cases hxR : x ≤ R
  · have h1 : 0 ≤ d * x ^ 3 := by positivity
    have h2 : p * x ^ 2 ≤ p * R ^ 2 := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hx hxR 2) hp
    have h3 : r * x ≤ r * R := mul_le_mul_of_nonneg_left hxR hr
    linarith
  · push_neg at hxR
    have hx1 : 1 ≤ x := le_trans hR1 hxR.le
    have h1 : d * R * x ^ 2 ≤ d * x ^ 3 := by
      have : d * R * x ^ 2 ≤ d * x * x ^ 2 :=
        mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hxR.le hd.le) (sq_nonneg x)
      linarith [show d * x * x ^ 2 = d * x ^ 3 by ring]
    have h2 : x ≤ x ^ 2 := by nlinarith
    have h3 : r * x ≤ r * x ^ 2 := mul_le_mul_of_nonneg_left h2 hr
    have h4 : 0 ≤ p * R ^ 2 + r * R := by
      have : 0 ≤ R := by linarith
      positivity
    have h5 : d * R * x ^ 2 = (d + (p + r)) * x ^ 2 := by rw [hdR]
    nlinarith [sq_nonneg x]

/-- `(γ/2) x² − B x ≥ −B²/(2γ)` for `γ > 0`. -/
theorem quartic_lower {γ B x : ℝ} (hγ : 0 < γ) : -(B ^ 2 / (2 * γ)) ≤ γ / 2 * x ^ 2 - B * x := by
  have h : γ / 2 * x ^ 2 - B * x + B ^ 2 / (2 * γ) = γ / 2 * (x - B / γ) ^ 2 := by
    field_simp; ring
  have : 0 ≤ γ / 2 * (x - B / γ) ^ 2 := by positivity
  linarith

/-- AM-GM for the cube: `a³ ≤ (a² + a⁴)/2` (`a²(a − 1)² ≥ 0`). -/
theorem cube_le (a : ℝ) : a ^ 3 ≤ (a ^ 2 + (a ^ 2) ^ 2) / 2 := by
  nlinarith [mul_nonneg (sq_nonneg a) (sq_nonneg (a - 1))]

/-- `a ≤ (1 + a²)/2`. -/
theorem lin_le (a : ℝ) : a ≤ (1 + a ^ 2) / 2 := by nlinarith [sq_nonneg (a - 1)]

/-- `τ a³ ≤ (γ/2) a⁴ + τ²/(2γ) a²` for `γ > 0` (`(γ/2)(a² − (τ/γ) a)² ≥ 0`). -/
theorem cube_le_quartic {γ τ a : ℝ} (hγ : 0 < γ) :
    τ * a ^ 3 ≤ γ / 2 * (a ^ 2) ^ 2 + τ ^ 2 / (2 * γ) * a ^ 2 := by
  have h : γ / 2 * (a ^ 2) ^ 2 + τ ^ 2 / (2 * γ) * a ^ 2 - τ * a ^ 3 = γ / 2 * (a ^ 2 - τ / γ * a) ^ 2 := by
    field_simp; ring
  have : 0 ≤ γ / 2 * (a ^ 2 - τ / γ * a) ^ 2 := by positivity
  linarith

/-! ## 2. One unit -/

/-- A sextic unit's constant (`s > 0`). -/
noncomputable def sexticM (μ g s κ τ ν : ℝ) : ℝ :=
  cubM (s / 6) (max 0 (g / 4 + τ / 2)) (max 0 (μ / 2 + κ + τ / 2 + ν / 2)) + ν / 2

/-- A quartic unit's constant (`s = 0`, `g < 0`; `γ = −g/4`). -/
noncomputable def quarticM (μ g κ τ ν : ℝ) : ℝ :=
  (max 0 (μ / 2 + κ + τ ^ 2 / (2 * (-g / 4)) + ν / 2)) ^ 2 / (2 * (-g / 4)) + ν / 2

/-- One unit's constant. -/
noncomputable def siteM (μ g s κ τ ν : ℝ) : ℝ := if 0 < s then sexticM μ g s κ τ ν else quarticM μ g κ τ ν

/-- **ONE UNIT IS BOUNDED BELOW.** For a sextic (`s > 0`) or quartic (`s = 0, g < 0`) unit and `κ, τ, ν ≥ 0`, the unit's
energy `V(a²) − κ a² − τ a³ − ν a` is at least `−siteM` at every amplitude `a ≥ 0`. -/
theorem site_lower {μ g s κ τ ν a : ℝ} (hunit : 0 < s ∨ (s = 0 ∧ g < 0)) (hτ : 0 ≤ τ) (hν : 0 ≤ ν)
    (ha : 0 ≤ a) :
    -siteM μ g s κ τ ν ≤ landau μ g s (a ^ 2) - κ * a ^ 2 - τ * a ^ 3 - ν * a := by
  unfold siteM landau
  have hc := cube_le a
  have hl := lin_le a
  have hρ : 0 ≤ a ^ 2 := sq_nonneg a
  rcases hunit with hs | ⟨hs0, hg⟩
  · rw [if_pos hs]
    unfold sexticM
    set p := max 0 (g / 4 + τ / 2)
    set r := max 0 (μ / 2 + κ + τ / 2 + ν / 2)
    have hp : g / 4 + τ / 2 ≤ p := le_max_right _ _
    have hr : μ / 2 + κ + τ / 2 + ν / 2 ≤ r := le_max_right _ _
    have hcub := cubic_lower (d := s / 6) (p := p) (r := r) (x := a ^ 2) (by positivity) (le_max_left _ _)
      (le_max_left _ _) hρ
    have e1 : τ * a ^ 3 ≤ τ * ((a ^ 2 + (a ^ 2) ^ 2) / 2) := mul_le_mul_of_nonneg_left hc hτ
    have e2 : ν * a ≤ ν * ((1 + a ^ 2) / 2) := mul_le_mul_of_nonneg_left hl hν
    have e3 : (g / 4 + τ / 2) * (a ^ 2) ^ 2 ≤ p * (a ^ 2) ^ 2 := mul_le_mul_of_nonneg_right hp (by positivity)
    have e4 : (μ / 2 + κ + τ / 2 + ν / 2) * a ^ 2 ≤ r * a ^ 2 := mul_le_mul_of_nonneg_right hr hρ
    have e5 : (a ^ 2) ^ 3 = a ^ 2 * (a ^ 2) ^ 2 := by ring
    nlinarith
  · have hs' : ¬ (0 < s) := by rw [hs0]; exact lt_irrefl 0
    rw [if_neg hs']
    unfold quarticM
    subst hs0
    set γ := -g / 4 with hγdef
    have hγ : 0 < γ := by rw [hγdef]; linarith
    set B := max 0 (μ / 2 + κ + τ ^ 2 / (2 * γ) + ν / 2)
    have hB : μ / 2 + κ + τ ^ 2 / (2 * γ) + ν / 2 ≤ B := le_max_right _ _
    have hq := quartic_lower (γ := γ) (B := B) (x := a ^ 2) hγ
    have e1 := cube_le_quartic (τ := τ) (a := a) hγ
    have e2 : ν * a ≤ ν * ((1 + a ^ 2) / 2) := mul_le_mul_of_nonneg_left hl hν
    have e4 : (μ / 2 + κ + τ ^ 2 / (2 * γ) + ν / 2) * a ^ 2 ≤ B * a ^ 2 := mul_le_mul_of_nonneg_right hB hρ
    have eg : -(g / 4) = γ := by rw [hγdef]; ring
    nlinarith

/-! ## 3. The terms -/

/-- The pair weight of unit `k`: `κ_k = (Σ_j |C_kj| + Σ_j |C_jk|)/4`. -/
noncomputable def pairWeight (C : Fin n → Fin n → ℂ) (k : Fin n) : ℝ := (∑ j, ‖C k j‖ + ∑ j, ‖C j k‖) / 4

theorem pairWeight_nonneg (C : Fin n → Fin n → ℂ) (k : Fin n) : 0 ≤ pairWeight C k := by
  unfold pairWeight; positivity

/-- **THE PAIR ENERGY IS BOUNDED BY THE AMPLITUDES (Gershgorin form).** The organism's pair energy, the twisted spine
A_H (`SpineGauge.cartesianEnergy_eq_twistedEnergy`), is at least `−Σ_k κ_k |w_k|²` for every complex coupling. -/
theorem pair_lower (C : Fin n → Fin n → ℂ) (w : Fin n → ℂ) :
    -∑ k, pairWeight C k * ‖w k‖ ^ 2 ≤ cartesianEnergy C w := by
  unfold cartesianEnergy
  have hterm : ∀ i j, ‖(starRingEnd ℂ) (w i) * C i j * w j‖ ≤ ‖C i j‖ * (‖w i‖ ^ 2 + ‖w j‖ ^ 2) / 2 := by
    intro i j
    rw [norm_mul, norm_mul, Complex.norm_conj]
    have h1 := two_mul_le_add_sq ‖w i‖ ‖w j‖
    have h2 : 0 ≤ ‖C i j‖ := norm_nonneg _
    nlinarith [mul_le_mul_of_nonneg_left h1 h2]
  have hre : (∑ i, ∑ j, (starRingEnd ℂ) (w i) * C i j * w j).re ≤
      ∑ i, ∑ j, ‖C i j‖ * (‖w i‖ ^ 2 + ‖w j‖ ^ 2) / 2 := by
    calc (∑ i, ∑ j, (starRingEnd ℂ) (w i) * C i j * w j).re
        ≤ ‖∑ i, ∑ j, (starRingEnd ℂ) (w i) * C i j * w j‖ := Complex.re_le_norm _
      _ ≤ ∑ i, ‖∑ j, (starRingEnd ℂ) (w i) * C i j * w j‖ := norm_sum_le _ _
      _ ≤ ∑ i, ∑ j, ‖(starRingEnd ℂ) (w i) * C i j * w j‖ :=
          Finset.sum_le_sum (fun i _ => norm_sum_le _ _)
      _ ≤ ∑ i, ∑ j, ‖C i j‖ * (‖w i‖ ^ 2 + ‖w j‖ ^ 2) / 2 :=
          Finset.sum_le_sum (fun i _ => Finset.sum_le_sum (fun j _ => hterm i j))
  have hsplit : ∑ i, ∑ j, ‖C i j‖ * (‖w i‖ ^ 2 + ‖w j‖ ^ 2) / 2 = 2 * ∑ k, pairWeight C k * ‖w k‖ ^ 2 := by
    have e1 : ∑ i, ∑ j, ‖C i j‖ * (‖w i‖ ^ 2 + ‖w j‖ ^ 2) / 2 =
        (∑ i, ∑ j, ‖C i j‖ * ‖w i‖ ^ 2 + ∑ i, ∑ j, ‖C i j‖ * ‖w j‖ ^ 2) / 2 := by
      rw [← Finset.sum_add_distrib, Finset.sum_div]
      refine Finset.sum_congr rfl (fun i _ => ?_)
      rw [← Finset.sum_add_distrib, Finset.sum_div]
      refine Finset.sum_congr rfl (fun j _ => ?_)
      ring
    have e2 : ∑ i, ∑ j, ‖C i j‖ * ‖w j‖ ^ 2 = ∑ k, (∑ j, ‖C j k‖) * ‖w k‖ ^ 2 := by
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl (fun k _ => ?_)
      rw [Finset.sum_mul]
    have e3 : ∑ i, ∑ j, ‖C i j‖ * ‖w i‖ ^ 2 = ∑ k, (∑ j, ‖C k j‖) * ‖w k‖ ^ 2 := by
      refine Finset.sum_congr rfl (fun k _ => ?_)
      rw [Finset.sum_mul]
    rw [e1, e2, e3, ← Finset.sum_add_distrib, Finset.mul_sum, Finset.sum_div]
    refine Finset.sum_congr rfl (fun k _ => ?_)
    unfold pairWeight
    ring
  rw [hsplit] at hre
  linarith

/-- The slots of triad `τ` at unit `k`, as a real count. -/
def slots (tri : ι → Fin n × Fin n × Fin n) (τ : ι) (k : Fin n) : ℝ :=
  (if (tri τ).1 = k then 1 else 0) + (if (tri τ).2.1 = k then 1 else 0) + (if (tri τ).2.2 = k then 1 else 0)

/-- The triad weight of unit `k`: `τ_k = Σ_τ |T_τ| · #(slots of τ at k)/3`. -/
noncomputable def triadWeight (T : ι → ℂ) (tri : ι → Fin n × Fin n × Fin n) (k : Fin n) : ℝ :=
  ∑ τ, ‖T τ‖ * slots tri τ k / 3

theorem slots_nonneg (tri : ι → Fin n × Fin n × Fin n) (τ : ι) (k : Fin n) : 0 ≤ slots tri τ k := by
  unfold slots; split_ifs <;> norm_num

theorem triadWeight_nonneg (T : ι → ℂ) (tri : ι → Fin n × Fin n × Fin n) (k : Fin n) :
    0 ≤ triadWeight T tri k := by
  unfold triadWeight
  exact Finset.sum_nonneg (fun τ _ => by have := slots_nonneg tri τ k; positivity)

/-- AM-GM for three: `xyz ≤ (x³ + y³ + z³)/3` for `x, y, z ≥ 0`. -/
theorem amgm3 {x y z : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z) : x * y * z ≤ (x ^ 3 + y ^ 3 + z ^ 3) / 3 := by
  nlinarith [mul_nonneg (add_nonneg (add_nonneg hx hy) hz)
    (add_nonneg (add_nonneg (sq_nonneg (x - y)) (sq_nonneg (y - z))) (sq_nonneg (z - x)))]

/-- A sum over a triad's three slots, redistributed over units. -/
theorem slots_sum (tri : ι → Fin n × Fin n × Fin n) (τ : ι) (f : Fin n → ℝ) :
    f (tri τ).1 + f (tri τ).2.1 + f (tri τ).2.2 = ∑ k, f k * slots tri τ k := by
  unfold slots
  simp only [mul_add, mul_ite, mul_one, mul_zero, Finset.sum_add_distrib, Finset.sum_ite_eq, Finset.mem_univ,
    if_true]

/-- **THE TRIAD IS BOUNDED BY THE CUBED AMPLITUDES.** `triEnergy ≥ −Σ_k τ_k |w_k|³` (AM-GM on each triad). -/
theorem triad_lower (T : ι → ℂ) (tri : ι → Fin n × Fin n × Fin n) (w : Fin n → ℂ) :
    -∑ k, triadWeight T tri k * ‖w k‖ ^ 3 ≤ triEnergy T tri w := by
  unfold triEnergy
  have hterm : ∀ τ, ‖triTerm (T τ) (w (tri τ).1) (w (tri τ).2.1) (w (tri τ).2.2)‖ ≤
      ‖T τ‖ * ((‖w (tri τ).1‖ ^ 3 + ‖w (tri τ).2.1‖ ^ 3 + ‖w (tri τ).2.2‖ ^ 3) / 3) := by
    intro τ
    unfold triTerm
    rw [norm_mul, norm_mul, norm_mul, Complex.norm_conj]
    have h := amgm3 (norm_nonneg (w (tri τ).1)) (norm_nonneg (w (tri τ).2.1)) (norm_nonneg (w (tri τ).2.2))
    have h2 : 0 ≤ ‖T τ‖ := norm_nonneg _
    nlinarith [mul_le_mul_of_nonneg_left h h2]
  have hre : (∑ τ, triTerm (T τ) (w (tri τ).1) (w (tri τ).2.1) (w (tri τ).2.2)).re ≤
      ∑ τ, ‖T τ‖ * ((‖w (tri τ).1‖ ^ 3 + ‖w (tri τ).2.1‖ ^ 3 + ‖w (tri τ).2.2‖ ^ 3) / 3) := by
    calc _ ≤ ‖∑ τ, triTerm (T τ) (w (tri τ).1) (w (tri τ).2.1) (w (tri τ).2.2)‖ := Complex.re_le_norm _
      _ ≤ ∑ τ, ‖triTerm (T τ) (w (tri τ).1) (w (tri τ).2.1) (w (tri τ).2.2)‖ := norm_sum_le _ _
      _ ≤ _ := Finset.sum_le_sum (fun τ _ => hterm τ)
  have hsplit : ∑ τ, ‖T τ‖ * ((‖w (tri τ).1‖ ^ 3 + ‖w (tri τ).2.1‖ ^ 3 + ‖w (tri τ).2.2‖ ^ 3) / 3) =
      ∑ k, triadWeight T tri k * ‖w k‖ ^ 3 := by
    have e : ∀ τ, ‖T τ‖ * ((‖w (tri τ).1‖ ^ 3 + ‖w (tri τ).2.1‖ ^ 3 + ‖w (tri τ).2.2‖ ^ 3) / 3) =
        ∑ k, ‖T τ‖ * slots tri τ k / 3 * ‖w k‖ ^ 3 := by
      intro τ
      rw [slots_sum tri τ (fun k => ‖w k‖ ^ 3), Finset.sum_div, Finset.mul_sum]
      refine Finset.sum_congr rfl (fun k _ => ?_)
      ring
    rw [Finset.sum_congr rfl (fun τ _ => e τ), Finset.sum_comm]
    refine Finset.sum_congr rfl (fun k _ => ?_)
    unfold triadWeight
    rw [Finset.sum_mul]
  rw [hsplit] at hre
  linarith

/-- The drive term: `−Re Σ_k conj(w_k) u_k ≥ −Σ_k |u_k| |w_k|`. -/
theorem drive_lower (u w : Fin n → ℂ) :
    -∑ k, ‖u k‖ * ‖w k‖ ≤ -(∑ k, (starRingEnd ℂ) (w k) * u k).re := by
  have h : (∑ k, (starRingEnd ℂ) (w k) * u k).re ≤ ∑ k, ‖u k‖ * ‖w k‖ := by
    calc _ ≤ ‖∑ k, (starRingEnd ℂ) (w k) * u k‖ := Complex.re_le_norm _
      _ ≤ ∑ k, ‖(starRingEnd ℂ) (w k) * u k‖ := norm_sum_le _ _
      _ = ∑ k, ‖u k‖ * ‖w k‖ := by
          refine Finset.sum_congr rfl (fun k _ => ?_)
          rw [norm_mul, Complex.norm_conj, mul_comm]
  linarith

/-! ## 4. The body -/

/-- The Stuart–Landau body without the proposed laws: twisted A_H (`cartesianEnergy`), the Landau potentials and the
drive. -/
noncomputable def slBodyEnergy (C : Fin n → Fin n → ℂ) (μ g s : Fin n → ℝ) (u w : Fin n → ℂ) : ℝ :=
  cartesianEnergy C w + ∑ k, landau (μ k) (g k) (s k) (‖w k‖ ^ 2) - (∑ k, (starRingEnd ℂ) (w k) * u k).re

/-- The organism's full body energy: `slBodyEnergy` plus between-module inhibition (A_inh) and the triad (A_T). -/
noncomputable def bodyEnergy (C : Fin n → Fin n → ℂ) (μ g s : Fin n → ℝ) (lam : ℝ) (mods : Fin M → Finset (Fin n))
    (T : ι → ℂ) (tri : ι → Fin n × Fin n × Fin n) (u w : Fin n → ℂ) : ℝ :=
  slBodyEnergy C μ g s u w + inhEnergy lam mods w + triEnergy T tri w

/-- **THE STUART–LANDAU BODY IS BOUNDED BELOW (ROOTED).** If every unit is sextic (`s > 0`) or quartic
(`s = 0, g < 0`), then for every configuration `w`,
`slBodyEnergy ≥ −Σ_k siteM(μ_k, g_k, s_k, κ_k, 0, |u_k|)`, for every complex coupling `C`. -/
theorem slBody_bounded_below (C : Fin n → Fin n → ℂ) (μ g s : Fin n → ℝ) (u : Fin n → ℂ)
    (hunit : ∀ k, 0 < s k ∨ (s k = 0 ∧ g k < 0)) (w : Fin n → ℂ) :
    -∑ k, siteM (μ k) (g k) (s k) (pairWeight C k) 0 ‖u k‖ ≤ slBodyEnergy C μ g s u w := by
  unfold slBodyEnergy
  have hp := pair_lower C w
  have hd := drive_lower u w
  have hs : ∀ k, -siteM (μ k) (g k) (s k) (pairWeight C k) 0 ‖u k‖ ≤
      landau (μ k) (g k) (s k) (‖w k‖ ^ 2) - pairWeight C k * ‖w k‖ ^ 2 - 0 * ‖w k‖ ^ 3 - ‖u k‖ * ‖w k‖ :=
    fun k => site_lower (hunit k) le_rfl (norm_nonneg _) (norm_nonneg _)
  have hsum := Finset.sum_le_sum (fun k (_ : k ∈ Finset.univ) => hs k)
  rw [Finset.sum_neg_distrib] at hsum
  simp only [zero_mul, sub_zero, Finset.sum_sub_distrib] at hsum
  linarith

/-- **THE ORGANISM'S BODY ENERGY IS BOUNDED BELOW, FOR EVERY COUPLING AND EVERY TRIAD.** If every unit is sextic or
quartic and `λ ≥ 0`, then for every configuration `w`,
`bodyEnergy ≥ −Σ_k siteM(μ_k, g_k, s_k, κ_k, τ_k, |u_k|)`, with `κ_k` the pair weight and `τ_k` the triad weight. So
`exp(−H/T)` is integrable for every trained `C` and `T`: no cap on `T` is needed for legality. -/
theorem body_bounded_below (C : Fin n → Fin n → ℂ) (μ g s : Fin n → ℝ) {lam : ℝ} (hlam : 0 ≤ lam)
    (mods : Fin M → Finset (Fin n)) (T : ι → ℂ) (tri : ι → Fin n × Fin n × Fin n) (u : Fin n → ℂ)
    (hunit : ∀ k, 0 < s k ∨ (s k = 0 ∧ g k < 0)) (w : Fin n → ℂ) :
    -∑ k, siteM (μ k) (g k) (s k) (pairWeight C k) (triadWeight T tri k) ‖u k‖ ≤
      bodyEnergy C μ g s lam mods T tri u w := by
  unfold bodyEnergy slBodyEnergy
  have hp := pair_lower C w
  have hd := drive_lower u w
  have ht := triad_lower T tri w
  have hi := inhEnergy_nonneg hlam mods w
  have hs : ∀ k, -siteM (μ k) (g k) (s k) (pairWeight C k) (triadWeight T tri k) ‖u k‖ ≤
      landau (μ k) (g k) (s k) (‖w k‖ ^ 2) - pairWeight C k * ‖w k‖ ^ 2 - triadWeight T tri k * ‖w k‖ ^ 3 -
        ‖u k‖ * ‖w k‖ :=
    fun k => site_lower (hunit k) (triadWeight_nonneg T tri k) (norm_nonneg _) (norm_nonneg _)
  have hsum := Finset.sum_le_sum (fun k (_ : k ∈ Finset.univ) => hs k)
  rw [Finset.sum_neg_distrib] at hsum
  simp only [Finset.sum_sub_distrib] at hsum
  linarith

/-! ## Registered nodes -/

def node_cubic_lower : NodeMeta :=
  { decl := ``cubic_lower, rung := 0, kind := .proven, root := .mathematics,
    title := "For x >= 0, d > 0, p, r >= 0: d x^3 - p x^2 - r x >= -(p R^2 + r R) with R = 1 + (p + r)/d",
    paper := "SpineCoercivity.lean" }

def node_quartic_lower : NodeMeta :=
  { decl := ``quartic_lower, rung := 0, kind := .proven, root := .mathematics,
    title := "(gamma/2) x^2 - B x >= -B^2/(2 gamma) for gamma > 0",
    paper := "SpineCoercivity.lean" }

def node_site_lower : NodeMeta :=
  { decl := ``site_lower, rung := 0, kind := .proven, root := .mathematics,
    title := "One sextic or quartic unit's energy V(a^2) - kappa a^2 - tau a^3 - nu a is bounded below by an explicit constant (AM-GM absorbs the cubic and linear terms)",
    paper := "SpineCoercivity.lean; legality/body_legality.py L3" }

def node_pair_lower : NodeMeta :=
  { decl := ``pair_lower, rung := 0, kind := .proven, root := .rooted,
    title := "The organism's pair energy (the twisted spine A_H) is at least -sum_k kappa_k |w_k|^2 with kappa_k = (sum_j |C_kj| + sum_j |C_jk|)/4, for every complex coupling",
    paper := "SpineCoercivity.lean; SpineGauge.cartesianEnergy_eq_twistedEnergy" }

def node_triad_lower : NodeMeta :=
  { decl := ``triad_lower, rung := 0, kind := .proven, root := .mathematics,
    imports := ["PROPOSED SPINE LAW A_T: admitting triEnergy to spineRootedObjects is a canon decision owed to Michael"],
    title := "The triad energy is at least -sum_k tau_k |w_k|^3 with tau_k = sum_tau |T_tau| #(slots at k)/3 (AM-GM)",
    paper := "SpineCoercivity.lean; SpineTriad.triEnergy" }

def node_drive_lower : NodeMeta :=
  { decl := ``drive_lower, rung := 0, kind := .proven, root := .mathematics,
    title := "The drive term -Re sum_k conj(w_k) u_k is at least -sum_k |u_k| |w_k|",
    paper := "SpineCoercivity.lean" }

def node_slBody_bounded_below : NodeMeta :=
  { decl := ``slBody_bounded_below, rung := 0, kind := .proven, root := .rooted,
    title := "THE STUART-LANDAU BODY IS BOUNDED BELOW: twisted A_H + Landau + drive >= -sum_k siteM_k (explicit) whenever every unit is sextic or quartic, for every complex coupling",
    paper := "SpineCoercivity.lean; AUDIT TG4" }

def node_body_bounded_below : NodeMeta :=
  { decl := ``body_bounded_below, rung := 0, kind := .proven, root := .mathematics,
    imports := ["PROPOSED SPINE LAWS A_inh and A_T: admitting inhEnergy and triEnergy to spineRootedObjects is a canon decision owed to Michael"],
    title := "THE ORGANISM'S BODY ENERGY IS BOUNDED BELOW FOR EVERY COUPLING AND EVERY TRIAD (explicit constant): legality needs no cap on T; T_ROW_CAP is clip avoidance",
    paper := "SpineCoercivity.lean; legality/body_legality.py L3; AUDIT TG4" }

end Foundation.Rung0.SpineCoercivity
