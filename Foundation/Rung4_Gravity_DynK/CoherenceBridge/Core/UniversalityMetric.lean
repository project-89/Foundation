/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.UniversalityMetric`
- Milestone: `CB-004` (3D living-bowl universality, PPN gamma=0 & clocks)
- Track / Clearinghouse Tier: `Core` (Mode B trunk-intake candidate)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/UniversalityMetric.lean`, sha256 `b0eac0c880f6689dd6e06ae35ca7fc58c7b249c4378243d9ba4b2ed041b7041d`)
- Declarations: `23` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-004 formal companion: 3D living-lattice probe and clock universality,
conditional optical-metric PPN γ identification, discrete ray deflection
and transit-time sign flip, identical-eigenvector bound defect clocks,
site-mean-preserving scalar projection, exact nonlinear two-sheet CLR work
balance, and harmonic periodic momentum summation by parts.

All results are strictly algebraic/analytic identities with explicit scope
hypotheses; total closed-system environmental energy-momentum conservation
is intentionally not claimed here.
-/
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Data.Matrix.Mul
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.Core.UniversalityMetric
noncomputable section

open scoped BigOperators

/-! ## 1. CB-002 clock law, conditional optical-metric γ_PPN, and unit-shift behavior -/

/-- Wave-speed log slope `a(p) = (1 - p) / 2` from CB-002 `Clock.lean`. -/
def a (p : ℝ) : ℝ := (1 - p) / 2

/-- Coordinate wave speed `exp(a(p) * u)` at log stiffness change `u = log(K / K_∞)`. -/
def speed (p u : ℝ) : ℝ := Real.exp (a p * u)

/-- Co-located clock-to-wave ratio `exp((w - a(p)) * u)` from CB-002 `Clock.lean`. -/
def ratio (p w u : ℝ) : ℝ := Real.exp (w * u) / speed p u

theorem ratio_eq (p w u : ℝ) : ratio p w u = Real.exp ((w - a p) * u) := by
  rw [ratio, speed, ← Real.exp_sub, sub_mul]

/-- CB-002 common-shift invariance of the co-located clock-to-wave ratio. -/
theorem common_shift_invariance (p w d u : ℝ) :
    ratio (p - 2 * d) (w + d) u = ratio p w u := by
  rw [ratio_eq, ratio_eq]
  unfold a
  congr 1
  ring

/-- Conditional optical-metric spatial-curvature parameter `γ_PPN = (a(p) - w) / w`
under fixed lattice cell length and material proper time `dτ / dt = exp(w u)`. -/
def gammaPPN (p w : ℝ) : ℝ := (a p - w) / w

/-- With `w ≠ 0`, the optical null condition `exp(2 w u) dt² = exp(-2 γ w u) dx²`
gives coordinate light speed `exp((1 + γ_PPN(p, w)) w u) = speed(p, u)`. -/
theorem optical_metric_null_speed {p w : ℝ} (hw : w ≠ 0) (u : ℝ) :
    Real.exp ((1 + gammaPPN p w) * w * u) = speed p u := by
  rw [speed, gammaPPN]
  congr 1
  field_simp [hw]
  ring

/-- For the native two-sheet optical clock (`w = a(p) ≠ 0`), `γ_PPN = 0` (scalar lapse)
and the co-located clock-to-wave ratio is identically `1`. -/
theorem two_sheet_optical_clock_gamma_zero {p : ℝ} (ha : a p ≠ 0) (u : ℝ) :
    gammaPPN p (a p) = 0 ∧ ratio p (a p) u = 1 := by
  constructor
  · rw [gammaPPN, div_eq_iff ha, zero_mul, sub_self]
  · rw [ratio_eq, sub_self, zero_mul, Real.exp_zero]

/-- Achieving `γ_PPN = 1` (Einstein-like equal spatial and temporal curvature)
requires the wave speed to drop twice as fast as the local material clock (`a(p) = 2 w`). -/
theorem einstein_gr_requires_double_wave_slope {p w : ℝ} (hw : w ≠ 0) :
    gammaPPN p w = 1 ↔ a p = 2 * w := by
  rw [gammaPPN, div_eq_iff hw]
  constructor <;> intro h <;> linarith

/-- Unlike the local clock-to-wave ratio, `γ_PPN` is NOT invariant under a common
time-unit shift `(p, w) ↦ (p - 2 d, w + d)` whenever `a(p) ≠ w` and `d ≠ 0`. -/
theorem ppn_gamma_not_common_shift_invariant {p w d : ℝ}
    (hw : w ≠ 0) (hwd : w + d ≠ 0) (hdiff : a p ≠ w) (hd : d ≠ 0) :
    gammaPPN (p - 2 * d) (w + d) ≠ gammaPPN p w := by
  intro heq
  rw [gammaPPN, gammaPPN] at heq
  have hnum : a (p - 2 * d) - (w + d) = a p - w := by
    unfold a
    ring
  rw [hnum, div_eq_div_iff hwd hw] at heq
  have hzero : (a p - w) * d = 0 := by linarith
  rcases mul_eq_zero.mp hzero with h1 | h2
  · exact hdiff (sub_eq_zero.mp h1)
  · exact hd h2

/-- Under homogeneous stiffness scaling `K > 0`, two native material clocks with
background gaps `μ₁, μ₂ > 0` maintain an exact `K`-independent frequency ratio. -/
theorem native_homogeneous_frequency_ratio {μ₁ μ₂ K : ℝ} (hK : 0 < K) :
    (μ₁ * Real.sqrt K) / (μ₂ * Real.sqrt K) = μ₁ / μ₂ := by
  have hs : Real.sqrt K ≠ 0 := (Real.sqrt_pos.mpr hK).ne'
  exact mul_div_mul_right μ₁ μ₂ hs

/-! ## 2. Axial discrete dispersion, WEP deflection kernel, and PPN γ inversions -/

/-- 1D axial discrete Laplacian symbol `D(k) = 4 sin²(k / 2)`. -/
def disp1D (k : ℝ) : ℝ := 4 * Real.sin (k / 2) ^ 2

/-- Background squared dispersion `ω₀²(μ, k) = μ² + 4 sin²(k / 2)`. -/
def omega0Sq (μ k : ℝ) : ℝ := μ ^ 2 + disp1D k

/-- Squared axial group velocity `v_g² = sin²(k) / ω₀²(μ, k)`. -/
def vgSq (μ k : ℝ) : ℝ := Real.sin k ^ 2 / omega0Sq μ k

lemma sin_eq_two_sin_cos_half (k : ℝ) :
    Real.sin k = 2 * Real.sin (k / 2) * Real.cos (k / 2) := by
  have h := Real.sin_two_mul (k / 2)
  have h2 : 2 * (k / 2) = k := by ring
  rw [h2] at h
  exact h

/-- Exact algebraic separation between the axial native deflection kernel `1 / v_g²`
and the external fixed-mass deflection kernel `sec²(k / 2) = 1 / cos²(k / 2)`. -/
theorem native_deflection_kernel_minus_fixed {μ k : ℝ} (hsin : Real.sin k ≠ 0) :
    1 / vgSq μ k - 1 / Real.cos (k / 2) ^ 2 = μ ^ 2 / Real.sin k ^ 2 := by
  have hhalf : Real.sin k = 2 * Real.sin (k / 2) * Real.cos (k / 2) :=
    sin_eq_two_sin_cos_half k
  have hcos : Real.cos (k / 2) ≠ 0 := by
    intro hc
    apply hsin
    rw [hhalf, hc, mul_zero]
  have hsin_sq : Real.sin k ^ 2 = disp1D k * Real.cos (k / 2) ^ 2 := by
    rw [disp1D, hhalf]
    ring
  rw [vgSq, omega0Sq, one_div_div]
  have hsin2 : Real.sin k ^ 2 ≠ 0 := pow_ne_zero 2 hsin
  have hcos2 : Real.cos (k / 2) ^ 2 ≠ 0 := pow_ne_zero 2 hcos
  field_simp [hsin2, hcos2]
  linear_combination -hsin_sq

/-- For every nonzero rest mass `μ ≠ 0` and axial carrier `sin k ≠ 0`,
the external fixed-mass deflection kernel is strictly weaker than the native kernel. -/
theorem fixed_mass_deflection_strictly_weaker {μ k : ℝ}
    (hsin : Real.sin k ≠ 0) (hμ : μ ≠ 0) :
    1 / Real.cos (k / 2) ^ 2 < 1 / vgSq μ k := by
  have hdiff := native_deflection_kernel_minus_fixed (μ := μ) (k := k) hsin
  have hpos : 0 < μ ^ 2 / Real.sin k ^ 2 := div_pos (sq_pos_of_ne_zero hμ) (sq_pos_of_ne_zero hsin)
  linarith

/-- Continuum PPN deflection ratio `R_α(γ, β) = (1 + γ β²) / ((1 + γ) β²)`. -/
def continuumDeflectionRatio (γ β : ℝ) : ℝ := (1 + γ * β ^ 2) / ((1 + γ) * β ^ 2)

/-- Exact algebraic inversion of the continuum PPN deflection ratio. -/
theorem continuum_ppn_gamma_inversion {γ β : ℝ}
    (hβ : β ≠ 0) (hβ1 : β ^ 2 ≠ 1) (hγ : 1 + γ ≠ 0) :
    let R := continuumDeflectionRatio γ β
    (1 - β ^ 2 * R) / (β ^ 2 * (R - 1)) = γ := by
  intro R
  have hβ2 : β ^ 2 ≠ 0 := pow_ne_zero 2 hβ
  have hR_sub : R - 1 = (1 - β ^ 2) / ((1 + γ) * β ^ 2) := by
    dsimp [R, continuumDeflectionRatio]
    field_simp [hγ, hβ2]
    ring
  have hden : β ^ 2 * (R - 1) ≠ 0 := by
    rw [hR_sub]
    have h1 : 1 - β ^ 2 ≠ 0 := sub_ne_zero.mpr (Ne.symm hβ1)
    have h2 : (1 + γ) * β ^ 2 ≠ 0 := mul_ne_zero hγ hβ2
    exact mul_ne_zero hβ2 (div_ne_zero h1 h2)
  rw [div_eq_iff hden]
  dsimp [R, continuumDeflectionRatio]
  field_simp [hγ, hβ2]
  ring

/-- Astra's discrete PPN comparator deflection ratio `R_γ(γ, β, f_m) = (1 + γ f_m) / (β² (1 + γ))`
for `ω_γ² = (1 + 2 Φ) [μ² + (1 + 2 γ Φ) D]` with kinetic fraction `f_m = D / (μ² + D)`. -/
def discreteComparatorRatio (γ β fm : ℝ) : ℝ := (1 + γ * fm) / (β ^ 2 * (1 + γ))

/-- Exact algebraic inversion of the discrete comparator deflection ratio. -/
theorem discrete_comparator_gamma_inversion {γ β fm : ℝ}
    (hβ : β ≠ 0) (hfm : fm ≠ 1) (hγ : 1 + γ ≠ 0) :
    let R := discreteComparatorRatio γ β fm
    (1 - β ^ 2 * R) / (β ^ 2 * R - fm) = γ := by
  intro R
  have hβ2 : β ^ 2 ≠ 0 := pow_ne_zero 2 hβ
  have hden_eq : β ^ 2 * R - fm = (1 - fm) / (1 + γ) := by
    dsimp [R, discreteComparatorRatio]
    field_simp [hβ2, hγ]
    ring
  have hden : β ^ 2 * R - fm ≠ 0 := by
    rw [hden_eq]
    exact div_ne_zero (sub_ne_zero.mpr (Ne.symm hfm)) hγ
  rw [div_eq_iff hden]
  dsimp [R, discreteComparatorRatio]
  field_simp [hβ2, hγ]
  ring

/-! ## 3. Exact axial discrete transit-time derivatives and sign reversal -/

/-- Native axial group-velocity log sensitivity `d(log v_g) / dΦ = 2 - cos(k) / v_g²`
at conserved frequency `ω = exp(Φ) ω₀(k)`. Positive means Shapiro delay (`ΔT > 0`) in a
bowl (`Φ < 0`); negative means gravitational speed-up (`ΔT < 0`). -/
def nativeTransitDeriv (μ k : ℝ) : ℝ := 2 - Real.cos k / vgSq μ k

/-- External fixed-mass axial group-velocity log sensitivity `d(log v_g) / dΦ = sec²(k / 2)`. -/
def fixedTransitDeriv (k : ℝ) : ℝ := 1 / Real.cos (k / 2) ^ 2

/-- For a massless axial signal (`μ = 0`), `nativeTransitDeriv 0 k = 1 / cos²(k / 2) > 0`:
an axial massless wave always suffers positive Shapiro delay in a depressed bowl. -/
theorem null_always_shapiro_delayed {k : ℝ}
    (hsin_half : Real.sin (k / 2) ≠ 0) (hcos_half : Real.cos (k / 2) ≠ 0) :
    nativeTransitDeriv 0 k = 1 / Real.cos (k / 2) ^ 2 ∧ 0 < nativeTransitDeriv 0 k := by
  have hv : vgSq 0 k = Real.cos (k / 2) ^ 2 := by
    rw [vgSq, omega0Sq, disp1D, sin_eq_two_sin_cos_half]
    have hs2 : Real.sin (k / 2) ^ 2 ≠ 0 := pow_ne_zero 2 hsin_half
    field_simp [hs2]
    ring
  have hcos_double : Real.cos k = 2 * Real.cos (k / 2) ^ 2 - 1 := by
    have h := Real.cos_two_mul (k / 2)
    have h2 : 2 * (k / 2) = k := by ring
    rw [h2] at h
    exact h
  have hc2 : Real.cos (k / 2) ^ 2 ≠ 0 := pow_ne_zero 2 hcos_half
  have heq : nativeTransitDeriv 0 k = 1 / Real.cos (k / 2) ^ 2 := by
    rw [nativeTransitDeriv, hv, hcos_double]
    field_simp [hc2]
    ring
  exact ⟨heq, by rw [heq]; exact div_pos one_pos (sq_pos_of_ne_zero hcos_half)⟩

/-- Exact axial sign-flip threshold for a native massive probe:
gravitational speed-up (`nativeTransitDeriv < 0`) occurs iff `2 v_g² < cos k`. -/
theorem native_transit_sign_flip_iff {μ k : ℝ} (hsin : Real.sin k ≠ 0) :
    nativeTransitDeriv μ k < 0 ↔ 2 * vgSq μ k < Real.cos k := by
  have hhalf := sin_eq_two_sin_cos_half k
  have hsin_h : Real.sin (k / 2) ≠ 0 := by
    intro hs; apply hsin; rw [hhalf, hs, mul_zero, zero_mul]
  have hom_pos : 0 < omega0Sq μ k := by
    rw [omega0Sq, disp1D]
    have h1 : 0 ≤ μ ^ 2 := sq_nonneg μ
    have h2 : 0 < 4 * Real.sin (k / 2) ^ 2 := mul_pos (by norm_num) (sq_pos_of_ne_zero hsin_h)
    linarith
  have hv_pos : 0 < vgSq μ k := div_pos (sq_pos_of_ne_zero hsin) hom_pos
  rw [nativeTransitDeriv, sub_neg, lt_div_iff₀ hv_pos]

/-- An axial external fixed-mass probe always has `d(log v_g) / dΦ > 0`
(Shapiro delay only; never gravitational speed-up along the axis). -/
theorem fixed_mass_axial_always_shapiro_delayed {k : ℝ} (hcos_half : Real.cos (k / 2) ≠ 0) :
    0 < fixedTransitDeriv k :=
  div_pos one_pos (sq_pos_of_ne_zero hcos_half)

/-! ## 4. Identical-eigenvector bound defect clocks and first-order Rayleigh redshift -/

/-- Adding a constant diagonal shift `c I` to an operator preserves every eigenvector
and shifts its eigenvalue by exactly `c`. Applies to both flat-space reference clocks
and external fixed-mass clocks at every inhomogeneous snapshot (`ω_B² - ω_A² = c`). -/
theorem constant_shift_preserves_eigenvector {n : Type*} [Fintype n] [DecidableEq n]
    (L : Matrix n n ℝ) (v : n → ℝ) (lam c : ℝ) (heig : L.mulVec v = lam • v) :
    (L + c • (1 : Matrix n n ℝ)).mulVec v = (lam + c) • v := by
  rw [Matrix.add_mulVec, Matrix.smul_mulVec, Matrix.one_mulVec, heig, add_smul]

/-- For two external fixed-mass clocks sharing a common eigenvector (`L_B = L_A + c I`)
and therefore experiencing the exact same first-order bond perturbation `δE_bond`,
their fractional frequency-shift ratio equals `λ_B / λ_A` identically. -/
theorem fixed_clock_rayleigh_ratio_exact {lamA lamB dE : ℝ}
    (hA : lamA ≠ 0) (hB : lamB ≠ 0) (hdE : dE ≠ 0) :
    (dE / (2 * lamA)) / (dE / (2 * lamB)) = lamB / lamA := by
  field_simp [hA, hB, hdE]

/-- First-order Rayleigh fractional frequency shift of a bound two-sheet mode with
bond perturbation `δE_bond` and rung perturbation `δE_rung` around total flat eigenvalue
`λ = E_bond + E_rung`. Under uniform scalar scaling `δE_bond = 2 Φ E_bond` and
`δE_rung = 2 Φ E_rung`, the fractional shift equals `Φ` independently of composition. -/
theorem native_rayleigh_homogeneous_universal {E_bond E_rung Phi : ℝ}
    (hE : E_bond + E_rung ≠ 0) :
    ((2 * Phi * E_bond) + (2 * Phi * E_rung)) / (2 * (E_bond + E_rung)) = Phi := by
  field_simp [hE]

/-- In an inhomogeneous bowl, the first-order Rayleigh shift of a native mode decomposes
cleanly into the uniform reference potential `Φ₀` plus an explicit inhomogeneity residual. -/
theorem native_inhomogeneous_rayleigh_decomposition
    {E_bond E_rung dE_bond dE_rung Phi0 : ℝ} (hE : E_bond + E_rung ≠ 0) :
    (dE_bond + dE_rung) / (2 * (E_bond + E_rung)) =
      Phi0 + ((dE_bond - 2 * Phi0 * E_bond) + (dE_rung - 2 * Phi0 * E_rung)) /
        (2 * (E_bond + E_rung)) := by
  field_simp [hE]
  ring

/-! ## 5. Canonical site-mean-preserving scalar projection `P = Aᵀ (A Aᵀ)⁺ A` -/

/-- If `G` is a generalized inverse of `A Aᵀ` on the range of `A` (i.e. `A * Aᵀ * G * A = A`),
then the canonical projection `P = Aᵀ * G * A` preserves site means identically (`A * P = A`)
and its residual `(1 - P)` has identically zero site mean (`A * (1 - P) = 0`). -/
theorem canonical_scalar_projection_preserves_site_mean
    {V E : Type*} [Fintype V] [Fintype E] [DecidableEq V] [DecidableEq E]
    (A : Matrix V E ℝ) (G : Matrix V V ℝ)
    (hpinv : A * A.transpose * G * A = A) :
    let P := A.transpose * G * A
    A * P = A ∧ A * (1 - P) = 0 := by
  intro P
  have hAP : A * P = A := by
    dsimp [P]
    calc
      A * (A.transpose * G * A) = A * A.transpose * G * A := by simp [Matrix.mul_assoc]
      _ = A := hpinv
  constructor
  · exact hAP
  · rw [Matrix.mul_sub, Matrix.mul_one, hAP, sub_self]

/-! ## 6. Exact nonlinear two-sheet CLR instantaneous discrete work balance -/

/-- Nonlinear two-sheet Hamiltonian with bond stiffnesses `k` and site rung weights `M`. -/
def twoSheetH {V E : Type*} [Fintype V] [Fintype E]
    (T_kin : ℝ) (k : E → ℝ) (bondExc : E → ℝ)
    (muSq M rungExc : V → ℝ) : ℝ :=
  T_kin + ∑ e : E, k e * bondExc e + ∑ i : V, (1 / 2 : ℝ) * muSq i * M i * rungExc i

/-- Across an instantaneous CLR coupling update `k ↦ k + Δk`, `M ↦ M + ΔM` with phase
coordinates and momenta `(q, p)` held fixed, the exact nonlinear probe energy jump equals
the discrete bond work plus rung work. -/
theorem two_sheet_clr_discrete_work_balance {V E : Type*} [Fintype V] [Fintype E]
    (T_kin : ℝ) (k dk bondExc : E → ℝ) (muSq M dM rungExc : V → ℝ) :
    twoSheetH T_kin (fun e => k e + dk e) bondExc muSq (fun i => M i + dM i) rungExc
      - twoSheetH T_kin k bondExc muSq M rungExc =
    (∑ e : E, dk e * bondExc e) +
      ∑ i : V, (1 / 2 : ℝ) * muSq i * dM i * rungExc i := by
  unfold twoSheetH
  have hb :
      (∑ e : E, (k e + dk e) * bondExc e) - ∑ e : E, k e * bondExc e =
        ∑ e : E, dk e * bondExc e := by
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun e _ => ?_
    ring
  have hr :
      (∑ i : V, (1 / 2 : ℝ) * muSq i * (M i + dM i) * rungExc i) -
          ∑ i : V, (1 / 2 : ℝ) * muSq i * M i * rungExc i =
        ∑ i : V, (1 / 2 : ℝ) * muSq i * dM i * rungExc i := by
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    ring
  linarith

/-! ## 7. Exact harmonic periodic spatial momentum summation by parts -/

/-- On a periodic ring `ZMod N`, the harmonic bond-gradient contribution to the rate of
change of centered wave momentum `P = -∑ p_y (q_{y+1} - q_{y-1}) / 2` satisfies an exact
summation-by-parts identity. In particular, it vanishes identically for uniform `K`,
whereas nonlinear sine bonds carry an additional finite-amplitude residual not claimed
to vanish here. -/
theorem harmonic_periodic_momentum_balance (N : ℕ) [NeZero N]
    (K q : ZMod N → ℝ) :
    (∑ y : ZMod N,
        (K y * (q (y + 1) - q y) + K (y - 1) * (q (y - 1) - q y)) *
          ((q (y + 1) - q (y - 1)) / 2)) =
    ∑ y : ZMod N,
      (K y - K (y - 1)) * (q (y + 1) - q y) * (q y - q (y - 1)) / 2 := by
  have hshift1 :
      (∑ y : ZMod N, K y * (q (y + 1) - q y) ^ 2 / 2) =
        ∑ y : ZMod N, K (y - 1) * (q y - q (y - 1)) ^ 2 / 2 := by
    refine Fintype.sum_equiv (Equiv.addRight (1 : ZMod N)) _ _ (fun y => ?_)
    simp [add_sub_cancel_right]
  have hdiff :
      (∑ y : ZMod N,
          (K y * (q (y + 1) - q y) + K (y - 1) * (q (y - 1) - q y)) *
            ((q (y + 1) - q (y - 1)) / 2)) -
        (∑ y : ZMod N,
          (K y - K (y - 1)) * (q (y + 1) - q y) * (q y - q (y - 1)) / 2) =
      (∑ y : ZMod N, K y * (q (y + 1) - q y) ^ 2 / 2) -
        ∑ y : ZMod N, K (y - 1) * (q y - q (y - 1)) ^ 2 / 2 := by
    rw [← Finset.sum_sub_distrib, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun y _ => ?_
    ring
  linarith

theorem harmonic_periodic_momentum_zero_uniform (N : ℕ) [NeZero N]
    (K0 : ℝ) (q : ZMod N → ℝ) :
    (∑ y : ZMod N,
        (K0 * (q (y + 1) - q y) + K0 * (q (y - 1) - q y)) *
          ((q (y + 1) - q (y - 1)) / 2)) = 0 := by
  rw [harmonic_periodic_momentum_balance]
  simp

#print axioms ratio_eq
#print axioms common_shift_invariance
#print axioms optical_metric_null_speed
#print axioms two_sheet_optical_clock_gamma_zero
#print axioms einstein_gr_requires_double_wave_slope
#print axioms ppn_gamma_not_common_shift_invariant
#print axioms native_homogeneous_frequency_ratio
#print axioms native_deflection_kernel_minus_fixed
#print axioms fixed_mass_deflection_strictly_weaker
#print axioms continuum_ppn_gamma_inversion
#print axioms discrete_comparator_gamma_inversion
#print axioms null_always_shapiro_delayed
#print axioms native_transit_sign_flip_iff
#print axioms fixed_mass_axial_always_shapiro_delayed
#print axioms constant_shift_preserves_eigenvector
#print axioms fixed_clock_rayleigh_ratio_exact
#print axioms native_rayleigh_homogeneous_universal
#print axioms native_inhomogeneous_rayleigh_decomposition
#print axioms canonical_scalar_projection_preserves_site_mean
#print axioms two_sheet_clr_discrete_work_balance
#print axioms harmonic_periodic_momentum_balance
#print axioms harmonic_periodic_momentum_zero_uniform

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_two_sheet_optical_clock_gamma_zero : NodeMeta :=
  { decl := ``two_sheet_optical_clock_gamma_zero,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: 3D living scalar-K bowl with frozen site inertia; SCOPE: explains CB-004 gamma=0 forward model", "PROVENANCE: lock-introduced (CB-004, sha256=b0eac0c880f6689d)"],
    title := "CB-004 [lock-introduced] — Two-sheet optical clock gives lapse-only PPN gamma = 0",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/UniversalityMetric.lean" }

def node_einstein_gr_requires_double_wave_slope : NodeMeta :=
  { decl := ``einstein_gr_requires_double_wave_slope,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: isotropic weak-field metric dictionary; SCOPE: separates lapse-only gamma=0 from full gamma=1", "PROVENANCE: lock-introduced (CB-004, sha256=b0eac0c880f6689d)"],
    title := "CB-004 [lock-introduced] — Einstein gamma = 1 requires doubled null-wave slope",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/UniversalityMetric.lean" }

def node_native_transit_sign_flip_iff : NodeMeta :=
  { decl := ``native_transit_sign_flip_iff,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: native vs fixed-mass wavepacket dispersion; SCOPE: CB-004/006 opposite-sign transit diagnostic", "PROVENANCE: lock-introduced (CB-004, sha256=b0eac0c880f6689d)"],
    title := "CB-004 [lock-introduced] — Exact early-vs-late massive transit sign-flip criterion",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/UniversalityMetric.lean" }

def node_native_rayleigh_homogeneous_universal : NodeMeta :=
  { decl := ``native_rayleigh_homogeneous_universal,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: opposite-composition bound clocks on shared living K; SCOPE: single-family LPI reconciliation", "PROVENANCE: lock-introduced (CB-004, sha256=b0eac0c880f6689d)"],
    title := "CB-004 [lock-introduced] — Homogeneous native Rayleigh clock universality (c_local = 1)",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/UniversalityMetric.lean" }

def node_two_sheet_clr_discrete_work_balance : NodeMeta :=
  { decl := ``two_sheet_clr_discrete_work_balance,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: continuing-CLR wavepacket passage with backreaction; SCOPE: open-system energy accounting", "PROVENANCE: lock-introduced (CB-004, sha256=b0eac0c880f6689d)"],
    title := "CB-004 [lock-introduced] — Exact discrete energy-work balance during live dK/dt passage",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/UniversalityMetric.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.Core.UniversalityMetric
