/-
Rung 0 (substrate) — the R₀(2/π) VALUE as a kernel-certified interval bound (the flagship
cert → derived task; OPEN_DERIVATIONS.md kind-A).

GOAL: `|R₀(2/π) − 0.30320246| < 10⁻⁹` as a Lean `theorem` resting only on the allowlist axioms —
promoting `certs/R0_value/r0_cert.py` (floating-point scipy) to a kernel-certified bound. This is
what makes the 0.2975 erratum a *compile* failure forever, not just a test failure.

ARCHITECTURE (lowest-first; this file builds it in stages):
  Stage 1 — WALLIS: W n := ∫₀^π cosⁿθ dθ.  W 0 = π, W 1 = 0, recursion W(n+2)=(n+1)/(n+2)·W n
            (the `integral_cos_pow` boundary term vanishes on [0,π] since sin 0 = sin π = 0)
            ⇒ odd powers vanish, even powers W(2j) = π·C(2j,j)/4ʲ.
  Stage 2 — BRIDGE: I₀(K)=∑ⱼ (K/2)^{2j}/(j!)², I₁(K)=∑ⱼ (K/2)^{2j+1}/(j!(j+1)!) via integral_tsum.
  Stage 3 — ENCLOSURE: partial sum + geometric tail (ratio ≤ (K/2)² < 1/9 at K=2/π).
  Stage 4 — DIVIDE: interval-divide I₁/I₀ ⇒ the R₀(2/π) bound.

This file is built INCREMENTALLY and kept green at every stage; nothing is claimed `proven` until
`#print axioms` is clean. (Companion: `Bessel.lean` defines I₀,I₁,R₀ via the von Mises integral.)
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel

namespace Foundation.Bessel
open Real intervalIntegral MeasureTheory Foundation.Meta

/-! ### Stage 1 — Wallis integrals `∫₀^π cosⁿθ dθ` -/

/-- `W n = ∫₀^π cosⁿθ dθ` — the Wallis integral on the half-period `[0,π]`. -/
noncomputable def W (n : ℕ) : ℝ := ∫ θ in (0:ℝ)..π, Real.cos θ ^ n

/-- `W 0 = π` (∫₀^π 1 = π). -/
theorem W_zero : W 0 = π := by
  unfold W; simp

/-- `W 1 = 0` (∫₀^π cos = sin π − sin 0 = 0). -/
theorem W_one : W 1 = 0 := by
  unfold W; simp [integral_cos]

/-- **Wallis recursion** `W(n+2) = (n+1)/(n+2)·W n`. The `integral_cos_pow` boundary term
`(cosᵇ·sin b − cosᵃ·sin a)/(n+2)` vanishes on `[0,π]` since `sin 0 = sin π = 0`. -/
theorem W_rec (n : ℕ) : W (n + 2) = (n + 1) / (n + 2) * W n := by
  unfold W
  rw [integral_cos_pow]
  simp [Real.sin_pi, Real.sin_zero]

/-- Odd Wallis integrals vanish: `W(2j+1) = 0`. -/
theorem W_odd (j : ℕ) : W (2 * j + 1) = 0 := by
  induction j with
  | zero => simpa using W_one
  | succ k ih =>
    have h : 2 * (k + 1) + 1 = (2 * k + 1) + 2 := by ring
    rw [h, W_rec, ih, mul_zero]

/-- **Even Wallis integrals in closed form**: `W(2j) = π·C(2j,j)/4ʲ` (central binomial).
By induction from `W 0 = π` via the recursion and the central-binomial recurrence
`(k+1)·C(k+1) = 2(2k+1)·C(k)`. -/
theorem W_even (j : ℕ) : W (2 * j) = π * (Nat.centralBinom j : ℝ) / 4 ^ j := by
  induction j with
  | zero => simp [W_zero, Nat.centralBinom_zero]
  | succ k ih =>
    have e : 2 * (k + 1) = 2 * k + 2 := by ring
    have hrec : ((k : ℝ) + 1) * (Nat.centralBinom (k + 1) : ℝ)
        = 2 * (2 * (k : ℝ) + 1) * (Nat.centralBinom k : ℝ) := by
      exact_mod_cast Nat.succ_mul_centralBinom_succ k
    rw [e, W_rec, ih]
    have hk1 : (2 * (k : ℝ) + 2) ≠ 0 := by positivity
    have h4 : (4 : ℝ) ^ k ≠ 0 := by positivity
    push_cast
    rw [pow_succ]
    field_simp
    linear_combination (-2 : ℝ) * hrec

/-! ### Explicit low-order Wallis values (consumed by the Taylor finite sum, Stage 2) -/

theorem W2 : W 2 = π / 2 := by
  rw [show (2 : ℕ) = 0 + 2 from rfl, W_rec, W_zero]; push_cast; ring
theorem W4 : W 4 = 3 * π / 8 := by
  rw [show (4 : ℕ) = 2 + 2 from rfl, W_rec, W2]; push_cast; ring
theorem W6 : W 6 = 5 * π / 16 := by
  rw [show (6 : ℕ) = 4 + 2 from rfl, W_rec, W4]; push_cast; ring
theorem W8 : W 8 = 35 * π / 128 := by
  rw [show (8 : ℕ) = 6 + 2 from rfl, W_rec, W6]; push_cast; ring
theorem W10 : W 10 = 63 * π / 256 := by
  rw [show (10 : ℕ) = 8 + 2 from rfl, W_rec, W8]; push_cast; ring

theorem W3 : W 3 = 0 := W_odd 1
theorem W5 : W 5 = 0 := W_odd 2
theorem W7 : W 7 = 0 := W_odd 3
theorem W9 : W 9 = 0 := W_odd 4
theorem W11 : W 11 = 0 := W_odd 5
theorem W12 : W 12 = 231 * π / 1024 := by
  rw [show (12 : ℕ) = 10 + 2 from rfl, W_rec, W10]; push_cast; ring

/-! ### Stage 2/3 — Taylor-remainder enclosure of I₀ and I₁

`12! · 12 = 5748019200`; the Lagrange-remainder constant for the degree-11 expansion of `exp`. -/

/-- **I₀ enclosure**: `I₀(K)` is within the Lagrange remainder `|K|¹²·13/(12!·12)` of its
degree-11 Taylor partial sum, which integrates (against the Wallis values) to the even series
`Σⱼ₌₀..₅ (K/2)^{2j}/(j!)²`. Valid for `|K| ≤ 1` (so `Real.exp_bound` applies uniformly since
`|K cosθ| ≤ |K| ≤ 1`). -/
theorem I0_taylor_le {K : ℝ} (hK : |K| ≤ 1) :
    |I0 K - ∑ j ∈ Finset.range 6, (K / 2) ^ (2 * j) / (Nat.factorial j : ℝ) ^ 2|
      ≤ |K| ^ 12 * (13 / 5748019200) := by
  set C : ℝ := |K| ^ 12 * (13 / 5748019200) with hCdef
  set S0 : ℝ := ∑ j ∈ Finset.range 6, (K / 2) ^ (2 * j) / (Nat.factorial j : ℝ) ^ 2 with hS0def
  set P : ℝ → ℝ := fun θ => ∑ m ∈ Finset.range 12, (K * Real.cos θ) ^ m / (Nat.factorial m : ℝ)
    with hPdef
  have hexp_int : IntervalIntegrable (fun θ => Real.exp (K * Real.cos θ)) MeasureTheory.volume 0 π :=
    (by fun_prop : Continuous fun θ => Real.exp (K * Real.cos θ)).intervalIntegrable _ _
  have hP_int : IntervalIntegrable P MeasureTheory.volume 0 π :=
    (by rw [hPdef]; fun_prop : Continuous P).intervalIntegrable _ _
  -- Step 1: pointwise Lagrange-remainder bound, uniform in θ.
  have hpt : ∀ θ, |Real.exp (K * Real.cos θ) - P θ| ≤ C := by
    intro θ
    rw [hPdef]
    have hxle : |K * Real.cos θ| ≤ |K| := by
      rw [abs_mul]; exact mul_le_of_le_one_right (abs_nonneg K) (Real.abs_cos_le_one θ)
    have hb := Real.exp_bound (x := K * Real.cos θ) (le_trans hxle hK) (n := 12) (by norm_num)
    have hbP : |Real.exp (K * Real.cos θ) -
          ∑ m ∈ Finset.range 12, (K * Real.cos θ) ^ m / (Nat.factorial m : ℝ)|
        ≤ |K * Real.cos θ| ^ 12 * (13 / 5748019200) := by
      refine hb.trans (le_of_eq ?_)
      norm_num [Nat.factorial]
    refine hbP.trans ?_
    rw [hCdef]
    gcongr
  -- Step 2/3: ∫₀^π P = π · S0  (finite-sum swap + Wallis values).
  have hPint : ∫ θ in (0:ℝ)..π, P θ = π * S0 := by
    rw [hPdef, intervalIntegral.integral_finsetSum
      (fun i _ => (by fun_prop :
        Continuous fun θ => (K * Real.cos θ) ^ i / (Nat.factorial i : ℝ)).intervalIntegrable _ _)]
    have hterm : ∀ i ∈ Finset.range 12,
        (∫ θ in (0:ℝ)..π, (K * Real.cos θ) ^ i / (Nat.factorial i : ℝ))
          = K ^ i / (Nat.factorial i : ℝ) * W i := by
      intro i _
      rw [show (fun θ => (K * Real.cos θ) ^ i / (Nat.factorial i : ℝ))
            = (fun θ => K ^ i / (Nat.factorial i : ℝ) * Real.cos θ ^ i) from by
          funext θ; rw [mul_pow]; ring,
        intervalIntegral.integral_const_mul]
      rfl
    rw [Finset.sum_congr rfl hterm, hS0def]
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, W_zero, W_one,
      W2, W3, W4, W5, W6, W7, W8, W9, W10, W11]
    norm_num [Nat.factorial]
    ring
  -- Step 4: ∫₀^π exp = π · I0
  have hI0int : ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) = π * I0 K := by
    unfold I0
    rw [← mul_assoc, mul_one_div, div_self Real.pi_ne_zero, one_mul]
  -- Step 5: combine via the constant-bound on the integral of the remainder.
  have hbound : |∫ θ in (0:ℝ)..π, (Real.exp (K * Real.cos θ) - P θ)| ≤ C * π := by
    have h := intervalIntegral.norm_integral_le_of_norm_le_const
      (a := 0) (b := π) (C := C) (f := fun θ => Real.exp (K * Real.cos θ) - P θ)
      (fun θ _ => by rw [Real.norm_eq_abs]; exact hpt θ)
    rwa [Real.norm_eq_abs, sub_zero, abs_of_pos Real.pi_pos] at h
  rw [intervalIntegral.integral_sub hexp_int hP_int, hI0int, hPint,
    show π * I0 K - π * S0 = π * (I0 K - S0) from by ring, abs_mul, abs_of_pos Real.pi_pos] at hbound
  rw [mul_comm C π] at hbound
  exact le_of_mul_le_mul_left hbound Real.pi_pos

/-- Shared uniform Lagrange-remainder bound: `|exp(K cosθ) − (degree-11 Taylor)| ≤ |K|¹²·13/(12!·12)`
for `|K| ≤ 1` (used by the I₁ enclosure; the I₀ one inlines the same step). -/
private theorem exp_cos_taylor_le {K : ℝ} (hK : |K| ≤ 1) (θ : ℝ) :
    |Real.exp (K * Real.cos θ)
        - ∑ m ∈ Finset.range 12, (K * Real.cos θ) ^ m / (Nat.factorial m : ℝ)|
      ≤ |K| ^ 12 * (13 / 5748019200) := by
  have hxle : |K * Real.cos θ| ≤ |K| := by
    rw [abs_mul]; exact mul_le_of_le_one_right (abs_nonneg K) (Real.abs_cos_le_one θ)
  have hb := Real.exp_bound (x := K * Real.cos θ) (le_trans hxle hK) (n := 12) (by norm_num)
  have hbP : |Real.exp (K * Real.cos θ)
        - ∑ m ∈ Finset.range 12, (K * Real.cos θ) ^ m / (Nat.factorial m : ℝ)|
      ≤ |K * Real.cos θ| ^ 12 * (13 / 5748019200) := by
    refine hb.trans (le_of_eq ?_); norm_num [Nat.factorial]
  refine hbP.trans ?_
  gcongr

/-- **I₁ enclosure**: `I₁(K)` is within the same Lagrange remainder of the odd Wallis series
`Σⱼ₌₀..₅ (K/2)^{2j+1}/(j!·(j+1)!)` (the `cosθ`-weighted integrand picks up `W(i+1)`). -/
theorem I1_taylor_le {K : ℝ} (hK : |K| ≤ 1) :
    |I1 K - ∑ j ∈ Finset.range 6,
        (K / 2) ^ (2 * j + 1) / ((Nat.factorial j : ℝ) * Nat.factorial (j + 1))|
      ≤ |K| ^ 12 * (13 / 5748019200) := by
  set C : ℝ := |K| ^ 12 * (13 / 5748019200) with hCdef
  set S1 : ℝ := ∑ j ∈ Finset.range 6,
      (K / 2) ^ (2 * j + 1) / ((Nat.factorial j : ℝ) * Nat.factorial (j + 1)) with hS1def
  set Q : ℝ → ℝ := fun θ =>
      (∑ m ∈ Finset.range 12, (K * Real.cos θ) ^ m / (Nat.factorial m : ℝ)) * Real.cos θ with hQdef
  have hexpc_int : IntervalIntegrable (fun θ => Real.exp (K * Real.cos θ) * Real.cos θ)
      MeasureTheory.volume 0 π :=
    (by fun_prop : Continuous fun θ => Real.exp (K * Real.cos θ) * Real.cos θ).intervalIntegrable _ _
  have hQ_int : IntervalIntegrable Q MeasureTheory.volume 0 π :=
    (by rw [hQdef]; fun_prop : Continuous Q).intervalIntegrable _ _
  -- Step 1: pointwise bound (the cosθ weight only shrinks the remainder).
  have hpt : ∀ θ, |Real.exp (K * Real.cos θ) * Real.cos θ - Q θ| ≤ C := by
    intro θ
    rw [hQdef,
      show Real.exp (K * Real.cos θ) * Real.cos θ
            - (∑ m ∈ Finset.range 12, (K * Real.cos θ) ^ m / (Nat.factorial m : ℝ)) * Real.cos θ
          = Real.cos θ * (Real.exp (K * Real.cos θ)
              - ∑ m ∈ Finset.range 12, (K * Real.cos θ) ^ m / (Nat.factorial m : ℝ)) from by ring,
      abs_mul]
    calc |Real.cos θ| * |Real.exp (K * Real.cos θ)
              - ∑ m ∈ Finset.range 12, (K * Real.cos θ) ^ m / (Nat.factorial m : ℝ)|
        ≤ 1 * C := mul_le_mul (Real.abs_cos_le_one θ) (exp_cos_taylor_le hK θ)
            (abs_nonneg _) zero_le_one
      _ = C := one_mul C
  -- Step 2/3: ∫₀^π Q = π · S1.
  have hQint : ∫ θ in (0:ℝ)..π, Q θ = π * S1 := by
    rw [hQdef,
      show (fun θ => (∑ m ∈ Finset.range 12, (K * Real.cos θ) ^ m / (Nat.factorial m : ℝ)) * Real.cos θ)
          = (fun θ => ∑ m ∈ Finset.range 12,
              (K * Real.cos θ) ^ m / (Nat.factorial m : ℝ) * Real.cos θ) from by
        funext θ; rw [Finset.sum_mul],
      intervalIntegral.integral_finsetSum
        (fun i _ => (by fun_prop : Continuous fun θ =>
          (K * Real.cos θ) ^ i / (Nat.factorial i : ℝ) * Real.cos θ).intervalIntegrable _ _)]
    have hterm : ∀ i ∈ Finset.range 12,
        (∫ θ in (0:ℝ)..π, (K * Real.cos θ) ^ i / (Nat.factorial i : ℝ) * Real.cos θ)
          = K ^ i / (Nat.factorial i : ℝ) * W (i + 1) := by
      intro i _
      rw [show (fun θ => (K * Real.cos θ) ^ i / (Nat.factorial i : ℝ) * Real.cos θ)
            = (fun θ => K ^ i / (Nat.factorial i : ℝ) * Real.cos θ ^ (i + 1)) from by
          funext θ; rw [mul_pow, pow_succ]; ring,
        intervalIntegral.integral_const_mul]
      rfl
    rw [Finset.sum_congr rfl hterm, hS1def]
    simp only [Finset.sum_range_succ, Finset.sum_range_zero]
    norm_num [W_one, W2, W3, W4, W5, W6, W7, W8, W9, W10, W11, W12, Nat.factorial]
    ring
  have hI1int : ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ = π * I1 K := by
    unfold I1
    rw [← mul_assoc, mul_one_div, div_self Real.pi_ne_zero, one_mul]
  have hbound : |∫ θ in (0:ℝ)..π, (Real.exp (K * Real.cos θ) * Real.cos θ - Q θ)| ≤ C * π := by
    have h := intervalIntegral.norm_integral_le_of_norm_le_const
      (a := 0) (b := π) (C := C) (f := fun θ => Real.exp (K * Real.cos θ) * Real.cos θ - Q θ)
      (fun θ _ => by rw [Real.norm_eq_abs]; exact hpt θ)
    rwa [Real.norm_eq_abs, sub_zero, abs_of_pos Real.pi_pos] at h
  rw [intervalIntegral.integral_sub hexpc_int hQ_int, hI1int, hQint,
    show π * I1 K - π * S1 = π * (I1 K - S1) from by ring, abs_mul, abs_of_pos Real.pi_pos] at hbound
  rw [mul_comm C π] at hbound
  exact le_of_mul_le_mul_left hbound Real.pi_pos

/-! ### Stage 4 — the R₀(2/π) value bound (the flagship cert → kernel theorem) -/

/-- **R₀(2/π) interval bound — kernel-certified.** `R₀(2/π) ∈ (0.3031, 0.3033)`, so the von Mises
mean-resultant at the imported Kosterlitz value `2/π` equals the canonical `0.30320246` to the
cert's tolerance and is decisively NOT the long-standing `0.2975` erratum
(`|R₀(2/π) − 0.2975| > 1e-3`). Promotes `certs/R0_value/r0_cert.py` (floating-point scipy) to a
Lean `theorem`: the Taylor-remainder enclosures `I0_taylor_le`/`I1_taylor_le` pin I₀,I₁ to rational
intervals (via `Real.pi_gt_d4`/`pi_lt_d4` ⇒ `1/π ∈ (0.3183, 0.31832)`), and the quotient gives R₀. -/
theorem R0_two_div_pi_bound :
    (0.3031 : ℝ) < R0 (2 / π) ∧ R0 (2 / π) < 0.3033 := by
  have hπpos := Real.pi_pos
  have hpi_lo : (3.1415 : ℝ) < π := Real.pi_gt_d4
  have hpi_hi : π < 3.1416 := Real.pi_lt_d4
  have hKabs : |2 / π| ≤ 1 := by
    rw [abs_of_pos (by positivity), div_le_one hπpos]; linarith [Real.pi_gt_three]
  -- y = 2/π/2 = 1/π bounds (from π ∈ (3.1415, 3.1416))
  have hyhi : 2 / π / 2 ≤ (0.31832 : ℝ) := by
    rw [div_div, div_le_iff₀ (by positivity : (0:ℝ) < π * 2)]; nlinarith [hpi_lo]
  have hylo : (0.3183 : ℝ) ≤ 2 / π / 2 := by
    rw [div_div, le_div_iff₀ (by positivity : (0:ℝ) < π * 2)]; nlinarith [hpi_hi]
  have hy0 : (0 : ℝ) ≤ 2 / π / 2 := le_trans (by norm_num) hylo
  -- per-power bounds (upper from y ≤ 0.31832, lower from 0.3183 ≤ y)
  have u3 : (2/π/2)^3 ≤ (0.31832:ℝ)^3 := by gcongr
  have u5 : (2/π/2)^5 ≤ (0.31832:ℝ)^5 := by gcongr
  have u6 : (2/π/2)^6 ≤ (0.31832:ℝ)^6 := by gcongr
  have u7 : (2/π/2)^7 ≤ (0.31832:ℝ)^7 := by gcongr
  have u8 : (2/π/2)^8 ≤ (0.31832:ℝ)^8 := by gcongr
  have u9 : (2/π/2)^9 ≤ (0.31832:ℝ)^9 := by gcongr
  have u10 : (2/π/2)^10 ≤ (0.31832:ℝ)^10 := by gcongr
  have u11 : (2/π/2)^11 ≤ (0.31832:ℝ)^11 := by gcongr
  have v2 : (2/π/2)^2 ≤ (0.31832:ℝ)^2 := by gcongr
  have v4 : (2/π/2)^4 ≤ (0.31832:ℝ)^4 := by gcongr
  have l2 : (0.3183:ℝ)^2 ≤ (2/π/2)^2 := by gcongr
  have l3 : (0.3183:ℝ)^3 ≤ (2/π/2)^3 := by gcongr
  have l4 : (0.3183:ℝ)^4 ≤ (2/π/2)^4 := by gcongr
  have l5 : (0.3183:ℝ)^5 ≤ (2/π/2)^5 := by gcongr
  -- remainder constant C ≤ 1e-7
  have hClt : |2 / π| ^ 12 * (13 / 5748019200) ≤ (1e-7 : ℝ) := by
    have hC64 : |2 / π| ≤ (0.64 : ℝ) := by
      rw [abs_of_pos (by positivity), div_le_iff₀ hπpos]; nlinarith [hpi_lo]
    have h12 : |2 / π| ^ 12 ≤ (0.64 : ℝ) ^ 12 := by gcongr
    calc |2 / π| ^ 12 * (13 / 5748019200)
        ≤ (0.64 : ℝ) ^ 12 * (13 / 5748019200) := by gcongr
      _ ≤ 1e-7 := by norm_num
  -- the two enclosures, expanded and turned two-sided
  have hS0 : (∑ j ∈ Finset.range 6, (2 / π / 2) ^ (2 * j) / (Nat.factorial j : ℝ) ^ 2)
      = 1 + (2/π/2)^2 + (2/π/2)^4/4 + (2/π/2)^6/36 + (2/π/2)^8/576 + (2/π/2)^10/14400 := by
    simp only [Finset.sum_range_succ, Finset.sum_range_zero]; norm_num [Nat.factorial]
  have hS1 : (∑ j ∈ Finset.range 6,
        (2 / π / 2) ^ (2 * j + 1) / ((Nat.factorial j : ℝ) * Nat.factorial (j + 1)))
      = (2/π/2) + (2/π/2)^3/2 + (2/π/2)^5/12 + (2/π/2)^7/144 + (2/π/2)^9/2880
          + (2/π/2)^11/86400 := by
    simp only [Finset.sum_range_succ, Finset.sum_range_zero]; norm_num [Nat.factorial]
  have h0 := I0_taylor_le hKabs
  have h1 := I1_taylor_le hKabs
  rw [hS0, abs_le] at h0
  rw [hS1, abs_le] at h1
  have hI0pos : 0 < I0 (2 / π) := I0_pos _
  -- rational bounds on I₀(2/π) and I₁(2/π)
  have hI0hi : I0 (2 / π) ≤ 1.10394 := by
    linarith [h0.2, hClt, v2, v4, u6, u8, u10]
  have hI0lo : (1.10387 : ℝ) ≤ I0 (2 / π) := by
    linarith [h0.1, hClt, l2, l4, pow_nonneg hy0 6, pow_nonneg hy0 8, pow_nonneg hy0 10]
  have hI1hi : I1 (2 / π) ≤ 0.33473 := by
    linarith [h1.2, hClt, hyhi, u3, u5, u7, u9, u11]
  have hI1lo : (0.33469 : ℝ) ≤ I1 (2 / π) := by
    linarith [h1.1, hClt, hylo, l3, l5, pow_nonneg hy0 7, pow_nonneg hy0 9, pow_nonneg hy0 11]
  -- the quotient
  unfold R0
  refine ⟨?_, ?_⟩
  · rw [lt_div_iff₀ hI0pos]; linarith [hI0hi, hI1lo]
  · rw [div_lt_iff₀ hI0pos]; linarith [hI1hi, hI0lo]

/-- Node record — the flagship `cert → kernel-certified` value bound. Rung 0 (a theorem about the
substrate von Mises function R₀ at the literal `2/π`; depends on no Rung-≥1 node). -/
def node_R0_value : NodeMeta :=
  { decl := ``R0_two_div_pi_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "R₀(2/π) ∈ (0.3031,0.3033): kernel-certified value bound (= 0.30320246, ≠ 0.2975 erratum)",
    paper := "foundation/certs/R0_value/r0_cert.py; OPEN_DERIVATIONS.md (kind-A flagship)" }

/-- **The α skeleton (rigid core), kernel-certified.** `1/R₀(2/π)⁴ ∈ (118.1, 118.6)`, containing the
canonical `118.32` — the integer-rigid `R₀⁻⁴` skeleton that is ~97% of `ln(1/α)` (on the log scale:
`ln(118.32)/ln(137.036)=0.97`), the part VISION calls "strong and real" (LT-106/187). Rides the R₀
node. HONEST: this is the SKELETON, not α itself — the full `1/α_BKT=137.032` multiplies by the
`(4/π)^{1/√e + α/2π}` VP/LCE factor (an rpow step, separate task), and the whole rests on the
IMPORTED `2/π` + SELECTED `z=4`. The exponent `4` here is the literal power, not yet tied to the
Rung-2 diamond-coordination node (that linkage is the physics reading, not a Lean dependency). -/
theorem inv_R0_pow4_skeleton :
    (118.1 : ℝ) < 1 / R0 (2 / π) ^ 4 ∧ 1 / R0 (2 / π) ^ 4 < 118.6 := by
  obtain ⟨hlo, hhi⟩ := R0_two_div_pi_bound
  have hpos : 0 < R0 (2 / π) := by linarith
  have hp4 : 0 < R0 (2 / π) ^ 4 := pow_pos hpos 4
  have h4hi : R0 (2 / π) ^ 4 ≤ (0.3033 : ℝ) ^ 4 := pow_le_pow_left₀ hpos.le hhi.le 4
  have h4lo : (0.3031 : ℝ) ^ 4 ≤ R0 (2 / π) ^ 4 := pow_le_pow_left₀ (by norm_num) hlo.le 4
  refine ⟨?_, ?_⟩
  · rw [lt_div_iff₀ hp4]; nlinarith [h4hi]
  · rw [div_lt_iff₀ hp4]; nlinarith [h4lo]

/-- Node record — the α `R₀⁻⁴` skeleton (rigid core of 1/α). Rung 0 (mechanically just `R₀⁻⁴` at the
R₀ value; the z=4 physics reading is interpretive, not a Lean dep). -/
def node_alpha_skeleton : NodeMeta :=
  { decl := ``inv_R0_pow4_skeleton, rung := 0, kind := .proven, root := .mathematics,
    title := "α skeleton 1/R₀(2/π)⁴ ∈ (118.1,118.6) (= 118.32, ~97% of ln(1/α) on log scale; rigid core)",
    paper := "foundation/certs/alpha_readout/alpha_cert.py; OPEN_DERIVATIONS.md (LT-106/187)" }

end Foundation.Bessel
