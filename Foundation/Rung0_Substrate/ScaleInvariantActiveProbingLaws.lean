/-
Rung 0 (substrate) — SCALE-INVARIANT ACTIVE PROBING LAWS (Module 17 v3 — Fable 5.2 Round-2 Remediated):
ASYMMETRIC BALL SEPARATION (APOLLONIUS ADDITIVELY-WEIGHTED VORONOI VS. UNWEIGHTED CENTROID),
OVERLAPPING-REGIME ADDITIVE-MARGIN SCALE-COLLAPSE OBSTRUCTION,
PURE-VS-MIXED BINARY EMPIRICAL-QUANTILE FIXED-POINT DEGENERACY AND FISHER SNR RESOLUTION,
AND FINITE EMPIRICAL ONE-SIDED CANTELLI TAIL BOUND WITH EXACT BINARY-FAMILY BRIDGE EQUALITY.

Pure finite-dimensional Euclidean and finite-sample algebraic laws (`root := .mathematics`,
`rung := 0`, zero substrate-spine objects; imports `euclidNorm` from `LivingMindZMathBridge`
purely as standard Euclidean `ℓ²` norm on `Fin n → ℝ`). Zero `sorry`, zero warnings, standard
axioms only (`[propext, Classical.choice, Quot.sound]`).

WHAT IS PROVEN (11 registered headline theorems, kernel-checked):
1. **Part 1 — Asymmetric Ball Separation, Scale-Invariant Ratio & Apollonius vs. Unweighted Centroid:**
   - `asym_sepRatio_regime_trichotomy_and_scale_invariance`: for `η₁ + η₂ > 0`, proves exact
     trichotomy (`1 < sepRatio ↔ 0 < asymMargin`, `= 1 ↔ = 0`, `< 1 ↔ < 0`), exact positive scale
     invariance of `sepRatio`, and linear scaling `c * asymMargin` of `asymMargin`.
   - `apollonius_shifted_two_sided_identification`: for ANY `η₁, η₂ : ℝ` with
     `η₁ + η₂ < Δ ≤ ‖μ₁ - μ₂‖` (covering `η₁ = η₂ = 0` as well as asymmetric positive radii),
     the additively-weighted Apollonius Voronoi rule `‖obs - μ₁‖ - η₁ < ‖obs - μ₂‖ - η₂` certifies
     100% two-sided identification across both closed balls `B(μ₁, η₁)` and `B(μ₂, η₂)` with
     margin `≥ Δ - (η₁ + η₂) > 0`.
   - `unweighted_centroid_asymmetric_failure_and_max_radius_criterion`:
     (a) proves `2 * max η₁ η₂ < Δ ≤ ‖μ₁ - μ₂‖` suffices for 100% two-sided **unweighted**
         nearest-centroid identification with margin `≥ Δ - 2 * max η₁ η₂ > 0`;
     (b) concrete `n = 2` strictly-positive-radius disjoint-ball witness (`μ₁ = ![0, 0]`,
         `μ₂ = ![1, 0]`, `η₁ = 1/10 > 0`, `η₂ = 4/5 > 0`, `Δ = 1`, `sepRatio = 10/9 > 1`)
         and interior Class-2 observation `obs = ![7/20, 0]` (`‖obs - μ₂‖ < 4/5`) that strictly
         misclassifies under unweighted nearest centroid (`‖obs - μ₁‖ < ‖obs - μ₂‖`) yet is
         classified correctly under Apollonius comparison with exact margin `2/5`.
2. **Part 2 — Overlapping-Regime Additive-Margin Scale-Collapse Obstruction:**
   - `additive_margin_scale_collapse_obstruction`: for ANY overlapping probe `A` (`0 < Δ_A < η_A`)
     and ANY strictly inferior probe `B` (`0 < η_B`, `Δ_B / η_B < Δ_A / η_A`), proves
     `c₀ := (η_A - Δ_A) / (η_B - Δ_B) > 0` and for EVERY `0 < c < c₀`:
     `(c * Δ_B) - (c * η_B) > Δ_A - η_A` while `(c * Δ_B) / (c * η_B) < Δ_A / η_A`.
   - `scale_collapse_zero_signal_corollary`: derived directly from Theorem 2a at `c = 1`; any
     zero-signal probe (`Δ_B = 0`, `0 < η_B < η_A - Δ_A`) strictly beats `A` under additive margin
     while scoring `0 < Δ_A / η_A` under scale-invariant ratio.
3. **Part 3 — Pure-vs-Mixed Binary Empirical Lower-Quantile Fixed Point & Fisher SNR Resolution:**
   - `isLowerEmpQuantile_unique` (helper): exact uniqueness of the lower/inverse-CDF empirical
     quantile `IsLowerEmpQuantile r q t`.
   - `binary_pure_cell_quantile_fixed_point`: for ANY distinct `v₀ ≠ v₁ : Fin n → ℝ`, pure Class 1
     (`μ₁ = v₀`, `η₁ = 0`) and finite Class-2 sample `xs : Fin N → (Fin n → ℝ)` taking `v₀` on
     `k` indices (`1/2 < p := k / N < 1`) and `v₁` on `N - k` indices, and ANY quantile level
     `0 < q ≤ p`:
     (a) `μ₂ = (1/N) ∑ xs = p • v₀ + (1 - p) • v₁`, `Δ = ‖μ₁ - μ₂‖ = (1 - p) * d = ‖v₀ - μ₂‖ < p * d = ‖v₁ - μ₂‖`;
     (b) formally proves **`IsLowerEmpQuantile (fun i => ‖xs i - μ₂‖) q Δ`** AND uniqueness
         (`∀ t, IsLowerEmpQuantile ... q t → t = Δ`), so the unique empirical lower `q`-quantile
         radius equals `Δ` exactly;
     (c) at `η₁ = 0, η₂ = Δ`, BOTH `asymMargin Δ 0 Δ = 0` AND `sepRatio Δ 0 Δ = 1`, even though
         every `v₀` sample in Class 2 (fraction `p > 1/2`) strictly misclassifies to Class 1 under
         **unweighted nearest centroid** (`‖v₀ - μ₁‖ = 0 < Δ = ‖v₀ - μ₂‖`; under the Apollonius
         rule at `η₁ = 0, η₂ = Δ`, the `v₀` samples tie at `0 = 0`).
   - `binary_fisher_snr_breaks_quantile_degeneracy`: proves exact variance identity
     `σ₂² = p * (1 - p) * d²`, `σ_pool = d * √(p * (1 - p) / 2)`, exact scale-invariant
     `((1 - p) * d) / σ_pool = binaryFisherSNR p = √(2 * (1 - p) / p) > 0`, strict monotonicity
     (decreasing on `(0, 1)`), `< √(2/3)` for all `p ∈ (3/4, 1)`, and `∀ ε > 0, ∃ p ∈ (3/4, 1), binaryFisherSNR p < ε`.
4. **Part 4 — Finite Empirical One-Sided Cantelli Bound, Sharpness & Exact Part 3↔4 Bridge:**
   - `finite_empirical_cantelli_bound`: for ANY nonempty finite sample `x : Fin N → ℝ` and `t > 0`,
     proves `(K : ℝ) / (N : ℝ) ≤ empVar x / (empVar x + t²)`; when `σ > 0` and `empVar x = σ²`,
     equals `1 / (1 + (t / σ)²)`, strictly decreasing in `t / σ ≥ 0`.
   - `finite_empirical_cantelli_sharp`: for every `m ≥ 1`, explicit `(m + 1)`-point sample achieves
     exact equality `K / (m + 1) = empVar / (empVar + m²) = 1 / (m + 1)`.
   - `binary_family_attains_exact_cantelli_equality`: **exact algebraic bridge unifying Parts 3 & 4!**
     On the Part 3 binary sample `xs`, projecting `xs i - μ₂` onto `u := (1 / d) • (v₀ - v₁)`
     produces centered 1D scores (`empMean = 0`, `empVar = p * (1 - p) * d²`) whose exceedance
     fraction at threshold `t = Δ := (1 - p) * d` equals `p = k / N` and attains **EXACT Cantelli
     equality**:
     `K / N = p = empVar score / (empVar score + Δ²) = 1 / (1 + (binaryFisherSNR p)² / 2)`!
5. **Part 5 — Non-Vacuity Witness (`module17_nonvacuity_witness`):**
   - Explicitly instantiates Theorems 1b (both balls with Apollonius margin `≥ 1/10`), 1c(a)
     (Class-1 side), 1c(b), 2b (hence 2a at `c = 1`), 3a, 3b (the `√(2/3)` bound), 4b, and 4c with
     concrete rational vectors and numbers visible directly in the theorem statement. Theorems 1a
     and 4a are not separately invoked here; their hypotheses are trivially satisfiable.

HARD BOUNDARY (do not round up):
- (i) Pure deterministic finite-dimensional Euclidean and finite-sample algebraic laws
      (`root := .mathematics`); no empirical accuracy, statistical quantile estimation variance, or
      `> 2`-hypothesis policy is formalized here.
- (ii) `binary_pure_cell_quantile_fixed_point` formalizes the exact **lower / inverse-CDF empirical
       quantile** `IsLowerEmpQuantile` (`least t with #{≤ t} ≥ q * N`, requiring `0 < q ≤ p` and
       `p > 1/2`). For linear-interpolated (NumPy type-7) quantiles, equality `Q_type7 = Δ` requires
       the stricter condition `q ≤ (k - 1) / (N - 1)`: at `q = 3/4` this coincides with strict
       `q < k / N` by integrality (e.g., `N = 5, k = 4`), whereas at the equality boundary `q = p`
       (e.g., `N = 4, k = 3, q = 3/4`) `IsLowerEmpQuantile` equals `Δ` while type-7 interpolation
       strictly exceeds `Δ`.
- (iii) Theorem 1b proves sufficiency of `η₁ + η₂ < Δ` for Apollonius-shifted identification, and
        Theorem 1c proves sufficiency of `2 * max η₁ η₂ < Δ` for unweighted nearest-centroid
        identification plus one strict disjoint-ball counterexample; general converses are not
        formalized here.
- (iv) `finite_empirical_cantelli_bound` is a distribution-free worst-case upper bound from mean
       and variance alone; Theorem 4c proves the two-point binary family attains that bound with
       equality along the separation axis.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.LivingMindZMathBridgeLaws

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.ScaleInvariantActiveProbing

open Foundation.Meta Foundation.Rung0.LivingMindZMathBridge
open scoped BigOperators

/-! ## Part 1: Asymmetric Ball Separation, Scale-Invariant Ratio & Apollonius vs. Unweighted Centroid -/

section AsymmetricBallSeparation

/-- Asymmetric additive ball-separation margin `Δ - (η₁ + η₂)`. -/
def asymMargin (Δ η₁ η₂ : ℝ) : ℝ := Δ - (η₁ + η₂)

/-- Scale-invariant asymmetric ball-separation ratio `Δ / (η₁ + η₂)`. -/
noncomputable def sepRatio (Δ η₁ η₂ : ℝ) : ℝ := Δ / (η₁ + η₂)

/-- **Theorem 1a (Regime Trichotomy & Positive Scale Invariance):**
    For positive combined noise radius `η₁ + η₂ > 0`, `sepRatio` and `asymMargin` share the exact
    critical threshold (`sepRatio = 1 ↔ asymMargin = 0`), while `sepRatio` is strictly invariant
    under positive rescaling `c > 0` and `asymMargin` scales linearly with `c`. -/
theorem asym_sepRatio_regime_trichotomy_and_scale_invariance
    (Δ η₁ η₂ : ℝ) (hη : 0 < η₁ + η₂) :
    (1 < sepRatio Δ η₁ η₂ ↔ 0 < asymMargin Δ η₁ η₂) ∧
    (sepRatio Δ η₁ η₂ = 1 ↔ asymMargin Δ η₁ η₂ = 0) ∧
    (sepRatio Δ η₁ η₂ < 1 ↔ asymMargin Δ η₁ η₂ < 0) ∧
    (∀ c : ℝ, 0 < c →
      sepRatio (c * Δ) (c * η₁) (c * η₂) = sepRatio Δ η₁ η₂ ∧
      asymMargin (c * Δ) (c * η₁) (c * η₂) = c * asymMargin Δ η₁ η₂) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · unfold sepRatio asymMargin
    rw [one_lt_div hη]
    constructor <;> intro h <;> linarith
  · unfold sepRatio asymMargin
    rw [div_eq_one_iff_eq (ne_of_gt hη)]
    constructor <;> intro h <;> linarith
  · unfold sepRatio asymMargin
    rw [div_lt_one hη]
    constructor <;> intro h <;> linarith
  · intro c hc
    constructor
    · unfold sepRatio
      have hc0 : c ≠ 0 := ne_of_gt hc
      have hfactor : c * η₁ + c * η₂ = c * (η₁ + η₂) := by ring
      rw [hfactor, mul_div_mul_left Δ (η₁ + η₂) hc0]
    · unfold asymMargin
      ring

/-- **Theorem 1b (Apollonius Additively-Weighted Voronoi Two-Sided Exact Identification):**
    Whenever `η₁ + η₂ < Δ ≤ ‖μ₁ - μ₂‖` (covering both `η₁ = η₂ = 0` and asymmetric positive radii;
    equivalent to `1 < sepRatio Δ η₁ η₂` whenever `0 < η₁ + η₂`), the additively-weighted Apollonius
    Voronoi rule `‖obs - μ₁‖ - η₁ < ‖obs - μ₂‖ - η₂` certifies 100% two-sided identification across
    both closed balls `B(μ₁, η₁)` and `B(μ₂, η₂)` with margin `≥ asymMargin Δ η₁ η₂ > 0`. -/
theorem apollonius_shifted_two_sided_identification {n : ℕ}
    (μ₁ μ₂ : Fin n → ℝ) (Δ η₁ η₂ : ℝ)
    (hΔ : Δ ≤ euclidNorm (μ₁ - μ₂))
    (hsep : η₁ + η₂ < Δ) :
    (∀ obs : Fin n → ℝ, euclidNorm (obs - μ₁) ≤ η₁ →
      (euclidNorm (obs - μ₂) - η₂) - (euclidNorm (obs - μ₁) - η₁) ≥ asymMargin Δ η₁ η₂ ∧
      euclidNorm (obs - μ₁) - η₁ < euclidNorm (obs - μ₂) - η₂) ∧
    (∀ obs : Fin n → ℝ, euclidNorm (obs - μ₂) ≤ η₂ →
      (euclidNorm (obs - μ₁) - η₁) - (euclidNorm (obs - μ₂) - η₂) ≥ asymMargin Δ η₁ η₂ ∧
      euclidNorm (obs - μ₂) - η₂ < euclidNorm (obs - μ₁) - η₁) := by
  have hmargin : 0 < asymMargin Δ η₁ η₂ := by unfold asymMargin; linarith
  constructor
  · intro obs hobs
    have htri : euclidNorm (μ₁ - μ₂) ≤ euclidNorm (μ₁ - obs) + euclidNorm (obs - μ₂) :=
      euclidNorm_sub_le μ₁ obs μ₂
    rw [euclidNorm_sub_comm μ₁ obs] at htri
    have hgap : (euclidNorm (obs - μ₂) - η₂) - (euclidNorm (obs - μ₁) - η₁) ≥ asymMargin Δ η₁ η₂ := by
      unfold asymMargin; linarith
    exact ⟨hgap, by linarith [hmargin]⟩
  · intro obs hobs
    have htri : euclidNorm (μ₁ - μ₂) ≤ euclidNorm (μ₁ - obs) + euclidNorm (obs - μ₂) :=
      euclidNorm_sub_le μ₁ obs μ₂
    rw [euclidNorm_sub_comm μ₁ obs] at htri
    have hgap : (euclidNorm (obs - μ₁) - η₁) - (euclidNorm (obs - μ₂) - η₂) ≥ asymMargin Δ η₁ η₂ := by
      unfold asymMargin; linarith
    exact ⟨hgap, by linarith [hmargin]⟩

/-- Helper: concrete Euclidean norm of `![x, 0]` on `Fin 2 → ℝ`. -/
lemma euclidNorm_fin2_axis (x : ℝ) : euclidNorm (![x, 0] : Fin 2 → ℝ) = |x| := by
  unfold euclidNorm dotProduct
  simp [Fin.sum_univ_two, Real.sqrt_mul_self_eq_abs]

/-- **Theorem 1c (Unweighted Nearest-Centroid Criterion & Strictly-Positive Asymmetric Witness):**
    (a) `2 * max η₁ η₂ < Δ ≤ ‖μ₁ - μ₂‖` suffices for 100% two-sided **unweighted** nearest-centroid
        identification with margin `≥ Δ - 2 * max η₁ η₂ > 0`.
    (b) Conversely, strictly disjoint balls with strictly positive radii `η₁ = 1/10, η₂ = 4/5, Δ = 1`
        (`sepRatio = 10/9 > 1`) fail unweighted nearest centroid on the strictly interior Class-2
        observation `obs = ![7/20, 0]` (`‖obs - μ₂‖ < 4/5`, `‖obs - μ₁‖ < ‖obs - μ₂‖`), while
        succeeding under Apollonius comparison with exact margin `(7/20 - 1/10) - (13/20 - 4/5) = 2/5`. -/
theorem unweighted_centroid_asymmetric_failure_and_max_radius_criterion :
    (∀ {n : ℕ} (μ₁ μ₂ : Fin n → ℝ) (Δ η₁ η₂ : ℝ),
      Δ ≤ euclidNorm (μ₁ - μ₂) →
      2 * max η₁ η₂ < Δ →
      (∀ obs : Fin n → ℝ, euclidNorm (obs - μ₁) ≤ η₁ →
        euclidNorm (obs - μ₂) - euclidNorm (obs - μ₁) ≥ Δ - 2 * max η₁ η₂ ∧
        euclidNorm (obs - μ₁) < euclidNorm (obs - μ₂)) ∧
      (∀ obs : Fin n → ℝ, euclidNorm (obs - μ₂) ≤ η₂ →
        euclidNorm (obs - μ₁) - euclidNorm (obs - μ₂) ≥ Δ - 2 * max η₁ η₂ ∧
        euclidNorm (obs - μ₂) < euclidNorm (obs - μ₁))) ∧
    (let μ₁ : Fin 2 → ℝ := ![0, 0]
     let μ₂ : Fin 2 → ℝ := ![1, 0]
     let obs : Fin 2 → ℝ := ![(7 : ℝ) / 20, 0]
     let η₁ : ℝ := 1 / 10
     let η₂ : ℝ := 4 / 5
     let Δ : ℝ := 1
     0 < η₁ ∧ 0 < η₂ ∧
     euclidNorm (μ₁ - μ₂) = Δ ∧
     sepRatio Δ η₁ η₂ = (10 : ℝ) / 9 ∧
     1 < sepRatio Δ η₁ η₂ ∧
     euclidNorm (obs - μ₂) < η₂ ∧
     euclidNorm (obs - μ₁) < euclidNorm (obs - μ₂) ∧
     (euclidNorm (obs - μ₁) - η₁) - (euclidNorm (obs - μ₂) - η₂) = (2 : ℝ) / 5) := by
  constructor
  · intro n μ₁ μ₂ Δ η₁ η₂ hΔ hmax
    have h1 : η₁ ≤ max η₁ η₂ := le_max_left η₁ η₂
    have h2 : η₂ ≤ max η₁ η₂ := le_max_right η₁ η₂
    constructor
    · intro obs hobs
      have htri : euclidNorm (μ₁ - μ₂) ≤ euclidNorm (μ₁ - obs) + euclidNorm (obs - μ₂) :=
        euclidNorm_sub_le μ₁ obs μ₂
      rw [euclidNorm_sub_comm μ₁ obs] at htri
      have hgap : euclidNorm (obs - μ₂) - euclidNorm (obs - μ₁) ≥ Δ - 2 * max η₁ η₂ := by linarith
      exact ⟨hgap, by linarith⟩
    · intro obs hobs
      have htri : euclidNorm (μ₁ - μ₂) ≤ euclidNorm (μ₁ - obs) + euclidNorm (obs - μ₂) :=
        euclidNorm_sub_le μ₁ obs μ₂
      rw [euclidNorm_sub_comm μ₁ obs] at htri
      have hgap : euclidNorm (obs - μ₁) - euclidNorm (obs - μ₂) ≥ Δ - 2 * max η₁ η₂ := by linarith
      exact ⟨hgap, by linarith⟩
  · have hμ : (![(0 : ℝ), 0] : Fin 2 → ℝ) - ![1, 0] = ![-1, 0] := by
      ext i; fin_cases i <;> norm_num
    have hs1 : (![(7 : ℝ) / 20, 0] : Fin 2 → ℝ) - ![0, 0] = ![(7 : ℝ) / 20, 0] := by
      ext i; fin_cases i <;> norm_num
    have hs2 : (![(7 : ℝ) / 20, 0] : Fin 2 → ℝ) - ![1, 0] = ![-(13 : ℝ) / 20, 0] := by
      ext i; fin_cases i <;> norm_num
    refine ⟨by norm_num, by norm_num, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · rw [hμ, euclidNorm_fin2_axis]; norm_num
    · unfold sepRatio; norm_num
    · unfold sepRatio; norm_num
    · rw [hs2, euclidNorm_fin2_axis]; norm_num
    · rw [hs1, hs2, euclidNorm_fin2_axis, euclidNorm_fin2_axis]; norm_num
    · rw [hs1, hs2, euclidNorm_fin2_axis, euclidNorm_fin2_axis]; norm_num

end AsymmetricBallSeparation

/-! ## Part 2: Overlapping-Regime Additive-Margin Scale-Collapse Obstruction -/

section ScaleCollapseObstruction

/-- **Theorem 2a (Additive-Margin Scale-Collapse Obstruction in the Overlapping Regime):**
    Let Probe A be ANY informative overlapping probe (`0 < Δ_A < η_A`, combined radius `η_A = η₁A + η₂A`),
    and let Probe B be ANY strictly inferior probe (`0 < η_B`, `Δ_B / η_B < Δ_A / η_A`).
    Then `η_B - Δ_B > 0` and for EVERY scale factor `0 < c < c₀ := (η_A - Δ_A) / (η_B - Δ_B)`:
      1. **Additive inversion:** `(c * Δ_B) - (c * η_B) > Δ_A - η_A`,
      2. **Ratio preservation:** `(c * Δ_B) / (c * η_B) < Δ_A / η_A`. -/
theorem additive_margin_scale_collapse_obstruction
    (Δ_A η_A Δ_B η_B : ℝ)
    (hΔA : 0 < Δ_A) (hA_ov : Δ_A < η_A)
    (hηB : 0 < η_B)
    (hinf : Δ_B / η_B < Δ_A / η_A) :
    0 < η_B - Δ_B ∧
    0 < (η_A - Δ_A) / (η_B - Δ_B) ∧
    (∀ c : ℝ, 0 < c → c < (η_A - Δ_A) / (η_B - Δ_B) →
      (Δ_A - η_A < (c * Δ_B) - (c * η_B)) ∧
      ((c * Δ_B) / (c * η_B) < Δ_A / η_A)) := by
  have hηA : 0 < η_A := lt_trans hΔA hA_ov
  have hlt1 : Δ_A / η_A < 1 := (div_lt_one hηA).mpr hA_ov
  have hBlt1 : Δ_B / η_B < 1 := lt_trans hinf hlt1
  have hB_ov : Δ_B < η_B := (div_lt_one hηB).mp hBlt1
  have hnum : 0 < η_A - Δ_A := sub_pos.mpr hA_ov
  have hden : 0 < η_B - Δ_B := sub_pos.mpr hB_ov
  have hc0 : 0 < (η_A - Δ_A) / (η_B - Δ_B) := div_pos hnum hden
  refine ⟨hden, hc0, ?_⟩
  intro c hc hlt
  have hmul : c * (η_B - Δ_B) < η_A - Δ_A := (lt_div_iff₀ hden).mp hlt
  constructor
  · linarith
  · rw [mul_div_mul_left Δ_B η_B (ne_of_gt hc)]
    exact hinf

/-- **Theorem 2b (Zero-Signal Collapse Corollary):**
    Direct corollary of Theorem 2a at `c = 1`: ANY zero-signal probe (`Δ_B = 0`) with spread
    `0 < η_B < η_A - Δ_A` strictly beats `A` under additive margin while scoring `0 < Δ_A / η_A`
    under scale-invariant ratio. -/
theorem scale_collapse_zero_signal_corollary
    (Δ_A η_A η_B : ℝ) (hΔA : 0 < Δ_A) (hA_ov : Δ_A < η_A)
    (hηB : 0 < η_B) (hsmall : η_B < η_A - Δ_A) :
    (Δ_A - η_A < (0 : ℝ) - η_B) ∧
    ((0 : ℝ) / η_B = 0) ∧
    ((0 : ℝ) / η_B < Δ_A / η_A) := by
  have hηA : 0 < η_A := lt_trans hΔA hA_ov
  have hinf : (0 : ℝ) / η_B < Δ_A / η_A := by
    rw [zero_div]; exact div_pos hΔA hηA
  have hobs := (additive_margin_scale_collapse_obstruction Δ_A η_A 0 η_B hΔA hA_ov hηB hinf).2.2 1 one_pos (by
    rw [sub_zero, one_lt_div hηB]; exact hsmall)
  exact ⟨by linarith [hobs.1], zero_div η_B, hinf⟩

end ScaleCollapseObstruction

/-! ## Part 3: Pure-vs-Mixed Binary Lower-Quantile Fixed Point & Fisher SNR Resolution -/

section BinaryQuantileFixedPoint

/-- Exact **lower / inverse-CDF empirical `q`-quantile** predicate on a finite sample `r : Fin N → ℝ`:
    `t` is the least real number such that at least `q * N` sample entries satisfy `r i ≤ t`. -/
def IsLowerEmpQuantile {N : ℕ} (r : Fin N → ℝ) (q t : ℝ) : Prop :=
  q * (N : ℝ) ≤ ((Finset.univ.filter fun i : Fin N => r i ≤ t).card : ℝ) ∧
  ∀ s : ℝ, s < t → ((Finset.univ.filter fun i : Fin N => r i ≤ s).card : ℝ) < q * (N : ℝ)

/-- Uniqueness of the lower empirical quantile `IsLowerEmpQuantile`. -/
lemma isLowerEmpQuantile_unique {N : ℕ} {r : Fin N → ℝ} {q t₁ t₂ : ℝ}
    (h1 : IsLowerEmpQuantile r q t₁) (h2 : IsLowerEmpQuantile r q t₂) : t₁ = t₂ := by
  rcases lt_trichotomy t₁ t₂ with hlt | heq | hgt
  · exact absurd h1.1 (not_le.mpr (h2.2 t₁ hlt))
  · exact heq
  · exact absurd h2.1 (not_le.mpr (h1.2 t₂ hgt))

/-- Exact scale-invariant pooled Fisher SNR on a pure-vs-mixed binary probe (`v₀` fraction `p` in
    Class 2, `100%` `v₀` in Class 1): `√(2 * (1 - p) / p)`. -/
noncomputable def binaryFisherSNR (p : ℝ) : ℝ := Real.sqrt (2 * (1 - p) / p)

/-- **Theorem 3a (Pure-vs-Mixed Binary Lower-Quantile Fixed-Point Degeneracy):**
    For ANY two distinct embedding vectors `v₀ ≠ v₁ : Fin n → ℝ` (`d := ‖v₀ - v₁‖ > 0`), pure
    Class 1 (`μ₁ = v₀`, `η₁ = 0`), a finite Class-2 sample `xs : Fin N → (Fin n → ℝ)` (`0 < N`)
    taking `v₀` on `k` indices (`1/2 < p := k / N < 1`) and `v₁` on `N - k` indices, and ANY
    quantile level `0 < q ≤ p`:
    1. Exact sample mean `μ₂ := p • v₀ + (1 - p) • v₁ = (1/N) ∑ xs` satisfies
       `Δ := ‖μ₁ - μ₂‖ = (1 - p) * d = ‖v₀ - μ₂‖ < p * d = ‖v₁ - μ₂‖`.
    2. **Formally proves** `IsLowerEmpQuantile (fun i => ‖xs i - μ₂‖) q Δ` AND uniqueness
       (`∀ η₂, IsLowerEmpQuantile (fun i => ‖xs i - μ₂‖) q η₂ → η₂ = Δ`).
    3. For the unique lower `q`-quantile radius `η₂` of Class 2 (with `η₁ = 0`), BOTH
       `asymMargin Δ 0 η₂ = 0` AND `sepRatio Δ 0 η₂ = 1`, even though every `v₀` sample in Class 2
       (fraction `p > 1/2`, arbitrarily close to `1`) strictly misclassifies to Class 1 under
       unweighted nearest centroid (`‖v₀ - μ₁‖ = 0 < Δ = ‖v₀ - μ₂‖`; under the Apollonius rule at
       `η₁ = 0, η₂ = Δ`, the `v₀` samples tie at `0 = 0`). -/
theorem binary_pure_cell_quantile_fixed_point {n N : ℕ}
    (hN : 0 < N) (v₀ v₁ : Fin n → ℝ) (hne : v₀ ≠ v₁)
    (xs : Fin N → (Fin n → ℝ))
    (hbin : ∀ i : Fin N, xs i = v₀ ∨ xs i = v₁)
    (k : ℕ) (hk_pos : 0 < k) (hk_lt : k < N)
    (hk_card : (Finset.univ.filter fun i : Fin N => xs i = v₀).card = k)
    (q : ℝ) (hq_pos : 0 < q) (hq_le : q ≤ (k : ℝ) / (N : ℝ))
    (hp_gt_half : (1 : ℝ) / 2 < (k : ℝ) / (N : ℝ)) :
    let d := euclidNorm (v₀ - v₁)
    let p : ℝ := (k : ℝ) / (N : ℝ)
    let μ₁ := v₀
    let μ₂ := p • v₀ + (1 - p) • v₁
    let Δ := euclidNorm (μ₁ - μ₂)
    let r : Fin N → ℝ := fun i => euclidNorm (xs i - μ₂)
    (0 < d) ∧
    (μ₂ = ((1 : ℝ) / (N : ℝ)) • ∑ i : Fin N, xs i) ∧
    (Δ = (1 - p) * d) ∧
    (euclidNorm (v₁ - μ₂) = p * d) ∧
    (euclidNorm (v₀ - μ₂) < euclidNorm (v₁ - μ₂)) ∧
    -- Formal empirical lower q-quantile characterization & uniqueness!
    IsLowerEmpQuantile r q Δ ∧
    (∀ η₂ : ℝ, IsLowerEmpQuantile r q η₂ →
      η₂ = Δ ∧ asymMargin Δ 0 η₂ = 0 ∧ sepRatio Δ 0 η₂ = 1) ∧
    -- Yet every v₀ sample in Class 2 (k / N = p > 1/2) strictly misclassifies to Class 1!
    (∀ i : Fin N, xs i = v₀ → euclidNorm (xs i - μ₁) < euclidNorm (xs i - μ₂)) := by
  intro d p μ₁ μ₂ Δ r
  have hN_pos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
  have hN_ne : (N : ℝ) ≠ 0 := ne_of_gt hN_pos
  have hk_lt_r : (k : ℝ) < (N : ℝ) := Nat.cast_lt.mpr hk_lt
  have hp_pos : 0 < p := div_pos (Nat.cast_pos.mpr hk_pos) hN_pos
  have hp_lt1 : p < 1 := (div_lt_one hN_pos).mpr hk_lt_r
  have h1mp_pos : 0 < 1 - p := sub_pos.mpr hp_lt1
  have hd_pos : 0 < d := euclidNorm_pos_of_ne_zero (sub_ne_zero.mpr hne)
  -- Exact sample mean identity
  have hS_split : ∑ i : Fin N, xs i = (k : ℝ) • v₀ + ((N - k : ℕ) : ℝ) • v₁ := by
    let S0 := Finset.univ.filter fun i : Fin N => xs i = v₀
    let S1 := Finset.univ.filter fun i : Fin N => ¬(xs i = v₀)
    have hsum : ∑ i : Fin N, xs i = (∑ i ∈ S0, xs i) + (∑ i ∈ S1, xs i) :=
      (Finset.sum_filter_add_sum_filter_not Finset.univ (fun i : Fin N => xs i = v₀) xs).symm
    have hsum0 : ∑ i ∈ S0, xs i = (k : ℝ) • v₀ := by
      have hcongr : ∑ i ∈ S0, xs i = ∑ _i ∈ S0, v₀ :=
        Finset.sum_congr rfl fun i hi => (Finset.mem_filter.mp hi).2
      rw [hcongr, Finset.sum_const, ← Nat.cast_smul_eq_nsmul ℝ, hk_card]
    have hcard1 : S1.card = N - k := by
      have htot := Finset.card_filter_add_card_filter_not (s := Finset.univ)
        (p := fun i : Fin N => xs i = v₀)
      simp only [Finset.card_univ, Fintype.card_fin] at htot
      have htot' : k + S1.card = N := by simpa [S1, hk_card] using htot
      omega
    have hsum1 : ∑ i ∈ S1, xs i = ((N - k : ℕ) : ℝ) • v₁ := by
      have hcongr : ∑ i ∈ S1, xs i = ∑ _i ∈ S1, v₁ := by
        refine Finset.sum_congr rfl fun i hi => ?_
        have hnot : xs i ≠ v₀ := (Finset.mem_filter.mp hi).2
        rcases hbin i with h0 | h1
        · exact absurd h0 hnot
        · exact h1
      rw [hcongr, Finset.sum_const, ← Nat.cast_smul_eq_nsmul ℝ, hcard1]
    rw [hsum, hsum0, hsum1]
  have hmean : μ₂ = ((1 : ℝ) / (N : ℝ)) • ∑ i : Fin N, xs i := by
    rw [hS_split, smul_add, smul_smul, smul_smul]
    have h1 : (1 : ℝ) / (N : ℝ) * (k : ℝ) = p := by
      change (1 : ℝ) / (N : ℝ) * (k : ℝ) = (k : ℝ) / (N : ℝ); ring
    have h2 : (1 : ℝ) / (N : ℝ) * ((N - k : ℕ) : ℝ) = 1 - p := by
      rw [Nat.cast_sub (le_of_lt hk_lt)]
      change (1 : ℝ) / (N : ℝ) * ((N : ℝ) - (k : ℝ)) = 1 - (k : ℝ) / (N : ℝ)
      field_simp [hN_ne]
    rw [h1, h2]
  have hdiff0 : v₀ - μ₂ = (1 - p) • (v₀ - v₁) := by
    ext j; simp only [μ₂, Pi.sub_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]; ring
  have hdiff1 : v₁ - μ₂ = (-p) • (v₀ - v₁) := by
    ext j; simp only [μ₂, Pi.sub_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]; ring
  have hnorm0 : euclidNorm (v₀ - μ₂) = (1 - p) * d := by
    rw [hdiff0, euclidNorm_smul, abs_of_pos h1mp_pos]
  have hnorm1 : euclidNorm (v₁ - μ₂) = p * d := by
    rw [hdiff1, euclidNorm_smul, abs_neg, abs_of_pos hp_pos]
  have hΔ_eq : Δ = (1 - p) * d := hnorm0
  have hΔ_pos : 0 < Δ := by rw [hΔ_eq]; exact mul_pos h1mp_pos hd_pos
  have h0_lt_1 : euclidNorm (v₀ - μ₂) < euclidNorm (v₁ - μ₂) := by
    rw [hnorm0, hnorm1]; exact mul_lt_mul_of_pos_right (by linarith) hd_pos
  -- Formal IsLowerEmpQuantile proof
  have hquant : IsLowerEmpQuantile r q Δ := by
    constructor
    · have hle_sub : (Finset.univ.filter fun i : Fin N => xs i = v₀) ⊆
          (Finset.univ.filter fun i : Fin N => r i ≤ Δ) := by
        intro i hi
        refine Finset.mem_filter.mpr ⟨Finset.mem_univ i, ?_⟩
        change euclidNorm (xs i - μ₂) ≤ Δ
        rw [(Finset.mem_filter.mp hi).2, hnorm0, hΔ_eq]
      have hk_le : (k : ℝ) ≤ ((Finset.univ.filter fun i : Fin N => r i ≤ Δ).card : ℝ) := by
        rw [← hk_card]; exact Nat.cast_le.mpr (Finset.card_le_card hle_sub)
      have hqN_le_k : q * (N : ℝ) ≤ (k : ℝ) := (le_div_iff₀ hN_pos).mp hq_le
      linarith
    · intro s hs
      have hempty : (Finset.univ.filter fun i : Fin N => r i ≤ s).card = 0 := by
        rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
        intro i _
        change ¬(euclidNorm (xs i - μ₂) ≤ s)
        rcases hbin i with h0 | h1
        · rw [h0, hnorm0, ← hΔ_eq]; linarith
        · rw [h1]; have : Δ < euclidNorm (v₁ - μ₂) := by simpa [Δ, μ₁] using h0_lt_1
          linarith
      rw [hempty, Nat.cast_zero]
      exact mul_pos hq_pos hN_pos
  refine ⟨hd_pos, hmean, hΔ_eq, hnorm1, h0_lt_1, hquant, ?_, ?_⟩
  · intro η₂ hη₂
    have heq : η₂ = Δ := isLowerEmpQuantile_unique hη₂ hquant
    subst heq
    exact ⟨rfl, by unfold asymMargin; ring, by unfold sepRatio; rw [zero_add, div_self (ne_of_gt hΔ_pos)]⟩
  · intro i hxi
    rw [hxi]
    have hzero : euclidNorm (v₀ - μ₁) = 0 := by
      change euclidNorm (v₀ - v₀) = 0; rw [sub_self]; exact euclidNorm_zero
    rw [hzero]; exact hΔ_pos

/-- **Theorem 3b (Variance-Normalized Fisher SNR Breaks the Binary Quantile Fixed-Point Degeneracy):**
    On the exact same pure-vs-mixed binary family (`σ₁² = 0`, `σ₂² = p * ((1 - p) * d)² + (1 - p) * (p * d)²`):
    1. Exact variance `σ₂² = p * (1 - p) * d²`, pooled RMS spread `σ_pool = d * √(p * (1 - p) / 2)`,
       and scale-invariant Fisher SNR `((1 - p) * d) / σ_pool = binaryFisherSNR p > 0` (independent of `d > 0`).
    2. `binaryFisherSNR` is **strictly decreasing** on `(0, 1)`, strictly `< √(2/3)` throughout
       `p ∈ (3/4, 1)`, and satisfies `∀ ε > 0, ∃ p ∈ (3/4, 1), binaryFisherSNR p < ε`. -/
theorem binary_fisher_snr_breaks_quantile_degeneracy :
    (∀ (p d : ℝ), 0 < p → p < 1 → 0 < d →
      let σ₂_sq := p * ((1 - p) * d) ^ 2 + (1 - p) * (p * d) ^ 2
      let σ_pool := Real.sqrt (σ₂_sq / 2)
      σ₂_sq = p * (1 - p) * d ^ 2 ∧
      σ_pool = d * Real.sqrt (p * (1 - p) / 2) ∧
      ((1 - p) * d) / σ_pool = binaryFisherSNR p ∧
      0 < binaryFisherSNR p) ∧
    (∀ p₁ p₂ : ℝ, 0 < p₁ → p₁ < p₂ → p₂ < 1 → binaryFisherSNR p₂ < binaryFisherSNR p₁) ∧
    (∀ p : ℝ, (3 : ℝ) / 4 < p → p < 1 → binaryFisherSNR p < Real.sqrt ((2 : ℝ) / 3)) ∧
    (∀ ε : ℝ, 0 < ε → ∃ p : ℝ, (3 : ℝ) / 4 < p ∧ p < 1 ∧ binaryFisherSNR p < ε) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro p d hp hp1 hd
    have h1mp : 0 < 1 - p := sub_pos.mpr hp1
    have hvar : p * ((1 - p) * d) ^ 2 + (1 - p) * (p * d) ^ 2 = p * (1 - p) * d ^ 2 := by ring
    have hpool : Real.sqrt ((p * ((1 - p) * d) ^ 2 + (1 - p) * (p * d) ^ 2) / 2) =
        d * Real.sqrt (p * (1 - p) / 2) := by
      rw [hvar]
      have hre : p * (1 - p) * d ^ 2 / 2 = d ^ 2 * (p * (1 - p) / 2) := by ring
      rw [hre, Real.sqrt_mul (sq_nonneg d), Real.sqrt_sq (le_of_lt hd)]
    have hsnr_pos : 0 < binaryFisherSNR p := Real.sqrt_pos.mpr (by positivity)
    refine ⟨hvar, hpool, ?_, hsnr_pos⟩
    unfold binaryFisherSNR
    rw [hvar]
    have hσ_pos : 0 < Real.sqrt (p * (1 - p) * d ^ 2 / 2) := Real.sqrt_pos.mpr (by positivity)
    have hrhs_nonneg : 0 ≤ Real.sqrt (2 * (1 - p) / p) := Real.sqrt_nonneg _
    have hlhs_nonneg : 0 ≤ (1 - p) * d / Real.sqrt (p * (1 - p) * d ^ 2 / 2) :=
      div_nonneg (mul_nonneg (le_of_lt h1mp) (le_of_lt hd)) (le_of_lt hσ_pos)
    have hsq_eq :
        ((1 - p) * d / Real.sqrt (p * (1 - p) * d ^ 2 / 2)) ^ 2 =
        (Real.sqrt (2 * (1 - p) / p)) ^ 2 := by
      rw [div_pow, Real.sq_sqrt (by positivity), Real.sq_sqrt (by positivity)]
      field_simp [ne_of_gt hp, ne_of_gt h1mp, ne_of_gt hd]
    nlinarith [sq_nonneg (((1 - p) * d / Real.sqrt (p * (1 - p) * d ^ 2 / 2)) - Real.sqrt (2 * (1 - p) / p))]
  · intro p₁ p₂ hp₁ hlt hp₂
    unfold binaryFisherSNR
    have hp₂_pos : 0 < p₂ := lt_trans hp₁ hlt
    have hnonneg : 0 ≤ 2 * (1 - p₂) / p₂ :=
      div_nonneg (mul_nonneg (by norm_num) (sub_nonneg.mpr (le_of_lt hp₂))) (le_of_lt hp₂_pos)
    apply Real.sqrt_lt_sqrt hnonneg
    rw [div_lt_div_iff₀ hp₂_pos hp₁]
    nlinarith
  · intro p hp34 hp1
    unfold binaryFisherSNR
    have hp_pos : 0 < p := by linarith
    have hnonneg : 0 ≤ 2 * (1 - p) / p :=
      div_nonneg (mul_nonneg (by norm_num) (sub_nonneg.mpr (le_of_lt hp1))) (le_of_lt hp_pos)
    apply Real.sqrt_lt_sqrt hnonneg
    rw [div_lt_div_iff₀ hp_pos (by norm_num : (0 : ℝ) < 3)]
    linarith
  · intro ε hε
    let M : ℝ := max 5 (2 / (ε ^ 2) + 2)
    have hM_ge5 : 5 ≤ M := le_max_left _ _
    have hM_gt : 2 / (ε ^ 2) + 1 < M := by
      have h2 : 2 / (ε ^ 2) + 2 ≤ M := le_max_right _ _
      linarith
    have hM_pos : 0 < M := by linarith
    let p : ℝ := 1 - 1 / M
    have hp34 : (3 : ℝ) / 4 < p := by
      change (3 : ℝ) / 4 < 1 - 1 / M
      have : 1 / M ≤ 1 / 5 := one_div_le_one_div_of_le (by norm_num) hM_ge5
      linarith
    have hp1 : p < 1 := by
      change 1 - 1 / M < 1
      have : 0 < 1 / M := div_pos one_pos hM_pos
      linarith
    refine ⟨p, hp34, hp1, ?_⟩
    unfold binaryFisherSNR
    have hnonneg : 0 ≤ 2 * (1 - p) / p :=
      div_nonneg (mul_nonneg (by norm_num) (sub_nonneg.mpr (le_of_lt hp1))) (by linarith)
    have hlt_sq : 2 * (1 - p) / p < ε ^ 2 := by
      have h1mp : 1 - p = 1 / M := by change 1 - (1 - 1 / M) = 1 / M; ring
      have hp_eq : p = (M - 1) / M := by
        change 1 - 1 / M = (M - 1) / M; field_simp [ne_of_gt hM_pos]
      rw [h1mp, hp_eq]
      have hMm1 : 0 < M - 1 := by linarith
      have hsimp : 2 * (1 / M) / ((M - 1) / M) = 2 / (M - 1) := by
        field_simp [ne_of_gt hM_pos, ne_of_gt hMm1]
      rw [hsimp, div_lt_iff₀ hMm1]
      have hstep : 2 / (ε ^ 2) < M - 1 := by linarith
      have hε2 : 0 < ε ^ 2 := sq_pos_of_pos hε
      have := (div_lt_iff₀ hε2).mp hstep
      linarith
    calc Real.sqrt (2 * (1 - p) / p) < Real.sqrt (ε ^ 2) := Real.sqrt_lt_sqrt hnonneg hlt_sq
      _ = ε := Real.sqrt_sq (le_of_lt hε)

end BinaryQuantileFixedPoint

/-! ## Part 4: Finite Empirical One-Sided Cantelli Bound, Sharpness & Exact Part 3↔4 Bridge -/

section FiniteCantelliBound

/-- Empirical mean `(1/N) ∑ x_i` of a finite sample `x : Fin N → ℝ`. -/
noncomputable def empMean {N : ℕ} (x : Fin N → ℝ) : ℝ :=
  (∑ i : Fin N, x i) / (N : ℝ)

/-- Empirical variance `(1/N) ∑ (x_i - μ)²` of a finite sample `x : Fin N → ℝ`. -/
noncomputable def empVar {N : ℕ} (x : Fin N → ℝ) : ℝ :=
  (∑ i : Fin N, (x i - empMean x) ^ 2) / (N : ℝ)

lemma empVar_nonneg {N : ℕ} (x : Fin N → ℝ) : 0 ≤ empVar x := by
  unfold empVar
  exact div_nonneg (Finset.sum_nonneg fun i _ => sq_nonneg _) (Nat.cast_nonneg N)

lemma sum_centered_eq_zero {N : ℕ} (hN : 0 < N) (x : Fin N → ℝ) :
    ∑ i : Fin N, (x i - empMean x) = 0 := by
  have hN_ne : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hN)
  rw [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  unfold empMean
  field_simp [hN_ne]
  ring

/-- **Theorem 4a (Finite Empirical One-Sided Cantelli / Chebyshev–Cantelli Tail Bound):**
    For ANY nonempty finite sample `x : Fin N → ℝ` (`0 < N`) with empirical mean `μ` and variance
    `v := empVar x`, and ANY threshold `t > 0`:
    1. `(K : ℝ) / (N : ℝ) ≤ v / (v + t²)` where `K = #{i | μ + t ≤ x i}`.
    2. Whenever `σ > 0` and `v = σ²`, `v / (v + t²) = 1 / (1 + (t / σ)²)`.
    3. `r ↦ 1 / (1 + r²)` is strictly decreasing on `[0, ∞)`. -/
theorem finite_empirical_cantelli_bound {N : ℕ} (hN : 0 < N)
    (x : Fin N → ℝ) (t : ℝ) (ht : 0 < t) :
    let μ := empMean x
    let v := empVar x
    let K := (Finset.univ.filter fun i : Fin N => μ + t ≤ x i).card
    ((K : ℝ) / (N : ℝ) ≤ v / (v + t ^ 2)) ∧
    (∀ σ : ℝ, 0 < σ → v = σ ^ 2 →
      v / (v + t ^ 2) = 1 / (1 + (t / σ) ^ 2)) ∧
    (∀ r₁ r₂ : ℝ, 0 ≤ r₁ → r₁ < r₂ →
      1 / (1 + r₂ ^ 2) < 1 / (1 + r₁ ^ 2)) := by
  intro μ v K
  have hN_pos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
  have hN_ne : (N : ℝ) ≠ 0 := ne_of_gt hN_pos
  have hv_nn : 0 ≤ v := empVar_nonneg x
  have hden_pos : 0 < v + t ^ 2 := by positivity
  refine ⟨?_, ?_, ?_⟩
  · by_cases hK0 : K = 0
    · simp only [hK0, Nat.cast_zero, zero_div]
      exact div_nonneg hv_nn (le_of_lt hden_pos)
    · have hK_pos : (0 : ℝ) < (K : ℝ) := Nat.cast_pos.mpr (Nat.pos_of_ne_zero hK0)
      let S := Finset.univ.filter fun i : Fin N => μ + t ≤ x i
      let a : ℝ := v / t
      have ha_nn : 0 ≤ a := div_nonneg hv_nn (le_of_lt ht)
      have hS_lower : (K : ℝ) * (t + a) ≤ ∑ i ∈ S, (x i - μ + a) := by
        have hconst : (K : ℝ) * (t + a) = ∑ _i ∈ S, (t + a) := by
          rw [Finset.sum_const, nsmul_eq_mul]
        rw [hconst]
        exact Finset.sum_le_sum fun i hi => by
          have hxi : μ + t ≤ x i := (Finset.mem_filter.mp hi).2
          linarith
      have hCS : (∑ i ∈ S, (x i - μ + a)) ^ 2 ≤ (K : ℝ) * ∑ i ∈ S, (x i - μ + a) ^ 2 := by
        have h := Finset.sum_mul_sq_le_sq_mul_sq S (fun _ => (1 : ℝ)) (fun i => x i - μ + a)
        simp only [one_mul, one_pow, Finset.sum_const, nsmul_eq_mul, mul_one] at h
        exact h
      have hsub_le : ∑ i ∈ S, (x i - μ + a) ^ 2 ≤ ∑ i : Fin N, (x i - μ + a) ^ 2 :=
        Finset.sum_le_univ_sum_of_nonneg fun i => sq_nonneg _
      have hexpand : ∑ i : Fin N, (x i - μ + a) ^ 2 = (N : ℝ) * (v + a ^ 2) := by
        have h1 : ∑ i : Fin N, (x i - μ + a) ^ 2 =
            (∑ i : Fin N, (x i - μ) ^ 2) + 2 * a * (∑ i : Fin N, (x i - μ)) +
            ∑ _i : Fin N, a ^ 2 := by
          have hterm : ∑ i : Fin N, (x i - μ + a) ^ 2 =
              ∑ i : Fin N, ((x i - μ) ^ 2 + 2 * a * (x i - μ) + a ^ 2) :=
            Finset.sum_congr rfl fun i _ => by ring
          rw [hterm, Finset.sum_add_distrib, Finset.sum_add_distrib, ← Finset.mul_sum]
        rw [h1, sum_centered_eq_zero hN x, mul_zero, add_zero, Finset.sum_const, Finset.card_univ,
            Fintype.card_fin, nsmul_eq_mul]
        have hv_mul : ∑ i : Fin N, (x i - μ) ^ 2 = (N : ℝ) * v := by
          dsimp only [μ, v]; unfold empVar; field_simp [hN_ne]
        rw [hv_mul]; ring
      have hta_pos : 0 < t + a := by linarith
      have hcomb : ((K : ℝ) * (t + a)) ^ 2 ≤ (K : ℝ) * ((N : ℝ) * (v + a ^ 2)) := by
        calc ((K : ℝ) * (t + a)) ^ 2
            ≤ (∑ i ∈ S, (x i - μ + a)) ^ 2 := by nlinarith [mul_pos hK_pos hta_pos, hS_lower]
          _ ≤ (K : ℝ) * ∑ i ∈ S, (x i - μ + a) ^ 2 := hCS
          _ ≤ (K : ℝ) * ∑ i : Fin N, (x i - μ + a) ^ 2 :=
              mul_le_mul_of_nonneg_left hsub_le (le_of_lt hK_pos)
          _ = (K : ℝ) * ((N : ℝ) * (v + a ^ 2)) := by rw [hexpand]
      have hdivK : (K : ℝ) * (t + a) ^ 2 ≤ (N : ℝ) * (v + a ^ 2) := by nlinarith [hK_pos, hcomb]
      have hident : (v + a ^ 2) / (t + a) ^ 2 = v / (v + t ^ 2) := by
        change (v + (v / t) ^ 2) / (t + v / t) ^ 2 = v / (v + t ^ 2)
        have ht_ne : t ≠ 0 := ne_of_gt ht
        have hden_ne : v + t ^ 2 ≠ 0 := ne_of_gt hden_pos
        have hta_ne : t + v / t ≠ 0 := ne_of_gt hta_pos
        field_simp [ht_ne, hden_ne, hta_ne]
        ring
      have hstep : (K : ℝ) / (N : ℝ) ≤ (v + a ^ 2) / (t + a) ^ 2 := by
        rw [div_le_div_iff₀ hN_pos (sq_pos_of_pos hta_pos)]
        linarith
      rwa [hident] at hstep
  · intro σ hσ hv_eq
    rw [hv_eq]
    have hσ_ne : σ ≠ 0 := ne_of_gt hσ
    have hd1 : σ ^ 2 + t ^ 2 ≠ 0 := by positivity
    have hd2 : 1 + (t / σ) ^ 2 ≠ 0 := by positivity
    field_simp [hσ_ne, hd1, hd2]
  · intro r₁ r₂ hr₁ hlt
    have hd1 : 0 < 1 + r₁ ^ 2 := by positivity
    have hsq : r₁ ^ 2 < r₂ ^ 2 := by nlinarith
    exact one_div_lt_one_div_of_lt hd1 (by linarith)

/-- **Theorem 4b (Exact Sharpness of Finite Empirical Cantelli Bound):**
    For every `m : ℕ` (`0 < m`), the `(m + 1)`-point sample `x` taking value `m` at index `0` and
    `-1` at indices `1..m` has mean `0`, variance `m`, and at `t = m` achieves **exact equality**
    `(K : ℝ) / (m + 1 : ℝ) = empVar x / (empVar x + m ^ 2) = 1 / (m + 1)`. -/
theorem finite_empirical_cantelli_sharp (m : ℕ) (hm : 0 < m) :
    let x : Fin (m + 1) → ℝ := fun i => if i = 0 then (m : ℝ) else (-1 : ℝ)
    empMean x = 0 ∧
    empVar x = (m : ℝ) ∧
    ((Finset.univ.filter fun i : Fin (m + 1) => empMean x + (m : ℝ) ≤ x i).card : ℝ) / ((m + 1 : ℕ) : ℝ) =
      empVar x / (empVar x + (m : ℝ) ^ 2) ∧
    empVar x / (empVar x + (m : ℝ) ^ 2) = 1 / ((m : ℝ) + 1) := by
  intro x
  have hm_pos : (0 : ℝ) < (m : ℝ) := Nat.cast_pos.mpr hm
  have hsum_x : ∑ i : Fin (m + 1), x i = 0 := by
    rw [Fin.sum_univ_succ]
    simp only [x, ↓reduceIte, Fin.succ_ne_zero, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
      nsmul_eq_mul]
    ring
  have hmean : empMean x = 0 := by
    unfold empMean; rw [hsum_x, zero_div]
  have hsum_sq : ∑ i : Fin (m + 1), (x i - empMean x) ^ 2 = (m : ℝ) * ((m : ℝ) + 1) := by
    rw [hmean]
    simp only [sub_zero]
    rw [Fin.sum_univ_succ]
    simp only [x, ↓reduceIte, Fin.succ_ne_zero, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
      nsmul_eq_mul]
    ring
  have hvar : empVar x = (m : ℝ) := by
    unfold empVar
    rw [hsum_sq, Nat.cast_add, Nat.cast_one]
    have hm1_ne : (m : ℝ) + 1 ≠ 0 := by linarith
    field_simp [hm1_ne]
  have hfilter : (Finset.univ.filter fun i : Fin (m + 1) => empMean x + (m : ℝ) ≤ x i) = {0} := by
    ext i
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton, hmean, zero_add]
    by_cases hi : i = 0
    · subst hi; simp [x]
    · simp only [x, hi, ↓reduceIte, iff_false, not_le]; linarith
  have hcard : (Finset.univ.filter fun i : Fin (m + 1) => empMean x + (m : ℝ) ≤ x i).card = 1 := by
    rw [hfilter, Finset.card_singleton]
  have hrhs : empVar x / (empVar x + (m : ℝ) ^ 2) = 1 / ((m : ℝ) + 1) := by
    rw [hvar]
    have hm_ne : (m : ℝ) ≠ 0 := ne_of_gt hm_pos
    have hm1_ne : (m : ℝ) + 1 ≠ 0 := by linarith
    have hden_ne : (m : ℝ) + (m : ℝ) ^ 2 ≠ 0 := by positivity
    field_simp [hm_ne, hm1_ne, hden_ne]
    ring
  refine ⟨hmean, hvar, ?_, hrhs⟩
  rw [hcard, Nat.cast_one, Nat.cast_add, Nat.cast_one, hrhs]

/-- **Theorem 4c (Exact Part 3↔4 Bridge: Pure-vs-Mixed Binary Family Attains Exact Cantelli Equality):**
    On ANY finite binary Class-2 sample `xs : Fin N → (Fin n → ℝ)` taking `v₀` on `k` indices
    (`0 < k < N`, `p := k / N`) and `v₁` on `N - k` indices (`v₀ ≠ v₁`, `d := ‖v₀ - v₁‖ > 0`),
    define the normalized separation-axis projection `score i := dotProduct (xs i - μ₂) ((1 / d) • (v₀ - v₁))`.
    Then:
    1. `empMean score = 0` and `empVar score = p * (1 - p) * d ^ 2`;
    2. At threshold `t = Δ := (1 - p) * d`, the exceedance fraction `(K : ℝ) / (N : ℝ)` equals
       `p = k / N` and attains **EXACT Cantelli equality**:
       `(K : ℝ) / (N : ℝ) = p = empVar score / (empVar score + Δ²) = 1 / (1 + (binaryFisherSNR p) ^ 2 / 2)`. -/
theorem binary_family_attains_exact_cantelli_equality {n N : ℕ}
    (hN : 0 < N) (v₀ v₁ : Fin n → ℝ) (hne : v₀ ≠ v₁)
    (xs : Fin N → (Fin n → ℝ))
    (hbin : ∀ i : Fin N, xs i = v₀ ∨ xs i = v₁)
    (k : ℕ) (hk_pos : 0 < k) (hk_lt : k < N)
    (hk_card : (Finset.univ.filter fun i : Fin N => xs i = v₀).card = k) :
    let d := euclidNorm (v₀ - v₁)
    let p : ℝ := (k : ℝ) / (N : ℝ)
    let μ₂ := p • v₀ + (1 - p) • v₁
    let Δ : ℝ := (1 - p) * d
    let u : Fin n → ℝ := (1 / d) • (v₀ - v₁)
    let score : Fin N → ℝ := fun i => dotProduct (xs i - μ₂) u
    empMean score = 0 ∧
    empVar score = p * (1 - p) * d ^ 2 ∧
    ((Finset.univ.filter fun i : Fin N => empMean score + Δ ≤ score i).card : ℝ) / (N : ℝ) = p ∧
    p = empVar score / (empVar score + Δ ^ 2) ∧
    empVar score / (empVar score + Δ ^ 2) = 1 / (1 + (binaryFisherSNR p) ^ 2 / 2) := by
  intro d p μ₂ Δ u score
  have hN_pos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
  have hN_ne : (N : ℝ) ≠ 0 := ne_of_gt hN_pos
  have hp_pos : 0 < p := div_pos (Nat.cast_pos.mpr hk_pos) hN_pos
  have hp_lt1 : p < 1 := (div_lt_one hN_pos).mpr (Nat.cast_lt.mpr hk_lt)
  have h1mp_pos : 0 < 1 - p := sub_pos.mpr hp_lt1
  have hd_pos : 0 < d := euclidNorm_pos_of_ne_zero (sub_ne_zero.mpr hne)
  have hd_ne : d ≠ 0 := ne_of_gt hd_pos
  have hdd : dotProduct (v₀ - v₁) (v₀ - v₁) = d ^ 2 := (euclidNorm_sq (v₀ - v₁)).symm
  -- Exact score values on v₀ and v₁
  have hsc0 : dotProduct (v₀ - μ₂) u = (1 - p) * d := by
    have hdiff0 : v₀ - μ₂ = (1 - p) • (v₀ - v₁) := by
      ext j; simp only [μ₂, Pi.sub_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]; ring
    rw [hdiff0]
    have hdot : dotProduct ((1 - p) • (v₀ - v₁)) ((1 / d) • (v₀ - v₁)) =
        (1 - p) * (1 / d) * dotProduct (v₀ - v₁) (v₀ - v₁) := by
      simp only [dotProduct, Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
      exact Finset.sum_congr rfl fun j _ => by ring
    rw [hdot, hdd]; field_simp [hd_ne]
  have hsc1 : dotProduct (v₁ - μ₂) u = -(p * d) := by
    have hdiff1 : v₁ - μ₂ = (-p) • (v₀ - v₁) := by
      ext j; simp only [μ₂, Pi.sub_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]; ring
    rw [hdiff1]
    have hdot : dotProduct ((-p) • (v₀ - v₁)) ((1 / d) • (v₀ - v₁)) =
        (-p) * (1 / d) * dotProduct (v₀ - v₁) (v₀ - v₁) := by
      simp only [dotProduct, Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
      exact Finset.sum_congr rfl fun j _ => by ring
    rw [hdot, hdd]; field_simp [hd_ne]
  let S0 := Finset.univ.filter fun i : Fin N => xs i = v₀
  let S1 := Finset.univ.filter fun i : Fin N => ¬(xs i = v₀)
  have hcard1 : S1.card = N - k := by
    have htot := Finset.card_filter_add_card_filter_not (s := Finset.univ)
      (p := fun i : Fin N => xs i = v₀)
    simp only [Finset.card_univ, Fintype.card_fin] at htot
    have htot' : k + S1.card = N := by simpa [S1, hk_card] using htot
    omega
  have hsum_sc : ∑ i : Fin N, score i = 0 := by
    have hsp := (Finset.sum_filter_add_sum_filter_not Finset.univ (fun i : Fin N => xs i = v₀) score).symm
    have h0 : ∑ i ∈ S0, score i = (k : ℝ) * ((1 - p) * d) := by
      have hc : ∑ i ∈ S0, score i = ∑ _i ∈ S0, ((1 - p) * d) :=
        Finset.sum_congr rfl fun i hi => by
          change dotProduct (xs i - μ₂) u = (1 - p) * d
          rw [(Finset.mem_filter.mp hi).2]; exact hsc0
      rw [hc, Finset.sum_const, nsmul_eq_mul, hk_card]
    have h1 : ∑ i ∈ S1, score i = ((N - k : ℕ) : ℝ) * (-(p * d)) := by
      have hc : ∑ i ∈ S1, score i = ∑ _i ∈ S1, (-(p * d)) :=
        Finset.sum_congr rfl fun i hi => by
          have hnot : xs i ≠ v₀ := (Finset.mem_filter.mp hi).2
          rcases hbin i with ha | hb
          · exact absurd ha hnot
          · change dotProduct (xs i - μ₂) u = -(p * d); rw [hb]; exact hsc1
      rw [hc, Finset.sum_const, nsmul_eq_mul, hcard1]
    rw [hsp]
    change (∑ i ∈ S0, score i) + (∑ i ∈ S1, score i) = 0
    rw [h0, h1, Nat.cast_sub (le_of_lt hk_lt)]
    change (k : ℝ) * ((1 - (k : ℝ) / (N : ℝ)) * d) + ((N : ℝ) - (k : ℝ)) * (-((k : ℝ) / (N : ℝ) * d)) = 0
    field_simp [hN_ne]; ring
  have hmean : empMean score = 0 := by unfold empMean; rw [hsum_sc, zero_div]
  have hvar : empVar score = p * (1 - p) * d ^ 2 := by
    unfold empVar
    rw [hmean]
    simp only [sub_zero]
    have hsp := (Finset.sum_filter_add_sum_filter_not Finset.univ (fun i : Fin N => xs i = v₀)
      (fun i => (score i) ^ 2)).symm
    have h0 : ∑ i ∈ S0, (score i) ^ 2 = (k : ℝ) * ((1 - p) * d) ^ 2 := by
      have hc : ∑ i ∈ S0, (score i) ^ 2 = ∑ _i ∈ S0, ((1 - p) * d) ^ 2 :=
        Finset.sum_congr rfl fun i hi => by
          change (dotProduct (xs i - μ₂) u) ^ 2 = ((1 - p) * d) ^ 2
          rw [(Finset.mem_filter.mp hi).2, hsc0]
      rw [hc, Finset.sum_const, nsmul_eq_mul, hk_card]
    have h1 : ∑ i ∈ S1, (score i) ^ 2 = ((N - k : ℕ) : ℝ) * (p * d) ^ 2 := by
      have hc : ∑ i ∈ S1, (score i) ^ 2 = ∑ _i ∈ S1, (p * d) ^ 2 :=
        Finset.sum_congr rfl fun i hi => by
          have hnot : xs i ≠ v₀ := (Finset.mem_filter.mp hi).2
          rcases hbin i with ha | hb
          · exact absurd ha hnot
          · change (dotProduct (xs i - μ₂) u) ^ 2 = (p * d) ^ 2
            rw [hb, hsc1]; ring
      rw [hc, Finset.sum_const, nsmul_eq_mul, hcard1]
    rw [hsp]
    change ((∑ i ∈ S0, (score i) ^ 2) + (∑ i ∈ S1, (score i) ^ 2)) / (N : ℝ) = p * (1 - p) * d ^ 2
    rw [h0, h1, Nat.cast_sub (le_of_lt hk_lt)]
    change ((k : ℝ) * ((1 - (k : ℝ) / (N : ℝ)) * d) ^ 2 + ((N : ℝ) - (k : ℝ)) * ((k : ℝ) / (N : ℝ) * d) ^ 2) / (N : ℝ) =
      ((k : ℝ) / (N : ℝ)) * (1 - (k : ℝ) / (N : ℝ)) * d ^ 2
    field_simp [hN_ne]; ring
  have hfilt : (Finset.univ.filter fun i : Fin N => empMean score + Δ ≤ score i) = S0 := by
    ext i
    simp only [S0, Finset.mem_filter, Finset.mem_univ, true_and, hmean, zero_add]
    dsimp only [score]
    rcases hbin i with ha | hb
    · rw [ha, hsc0]; simp [Δ]
    · rw [hb, hsc1]
      have hne' : v₁ ≠ v₀ := hne.symm
      simp only [hne', iff_false, not_le]
      have h1 : 0 < Δ := mul_pos h1mp_pos hd_pos
      have h2 : 0 < p * d := mul_pos hp_pos hd_pos
      linarith
  have hfrac : ((Finset.univ.filter fun i : Fin N => empMean score + Δ ≤ score i).card : ℝ) / (N : ℝ) = p := by
    rw [hfilt, hk_card]
  have hcant : p = empVar score / (empVar score + Δ ^ 2) := by
    rw [hvar]
    have hden : p * (1 - p) * d ^ 2 + Δ ^ 2 ≠ 0 := by positivity
    change p = p * (1 - p) * d ^ 2 / (p * (1 - p) * d ^ 2 + ((1 - p) * d) ^ 2)
    field_simp [hden]
    ring
  have hsnr : empVar score / (empVar score + Δ ^ 2) = 1 / (1 + (binaryFisherSNR p) ^ 2 / 2) := by
    rw [← hcant]
    unfold binaryFisherSNR
    rw [Real.sq_sqrt (by positivity)]
    have hp_ne : p ≠ 0 := ne_of_gt hp_pos
    have hden : 1 + 2 * (1 - p) / p / 2 ≠ 0 := by positivity
    field_simp [hp_ne, hden]
    ring
  exact ⟨hmean, hvar, hfrac, hcant, hsnr⟩

end FiniteCantelliBound

/-! ## Part 5: Comprehensive Non-Vacuity Witness (All Parts 1–4 & Exact Bridge Simultaneously) -/

section NonVacuityWitness

/-- **Theorem 5 (Module 17 Non-Vacuity Witness):**
    Explicitly instantiates Theorems 1b (both balls with Apollonius margin `≥ 1/10`), 1c(a)
    (Class-1 side), 1c(b), 2b (hence 2a at `c = 1`), 3a, 3b (the `√(2/3)` bound), 4b, and 4c with
    concrete rational vectors and numbers directly visible in the theorem statement (Theorems 1a
    and 4a are not separately invoked here; their hypotheses are trivially satisfiable):
    1. Strictly-positive-radius disjoint balls (`μ₁ = ![0,0]`, `μ₂ = ![1,0]`, `η₁ = 1/10`, `η₂ = 4/5`,
       `Δ = 1`, `sepRatio = 10/9`): interior Class-2 observation `obs = ![7/20, 0]` misclassifies
       under unweighted nearest centroid while Apollonius-shifted comparison succeeds with exact
       margin `2/5`; Theorem 1b certifies Apollonius separation with margin `≥ 1/10` on both balls;
       Theorem 1c(a) certifies unweighted nearest centroid on the Class-1 ball at `η₁ = η₂ = 1/4, Δ = 1`.
    2. Scale-collapse witness (`A`: `Δ_A = 4, η_A = 5`; `B`: `Δ_B = 0, η_B = 1/2`, threshold `c₀ = 2`):
       additive margin prefers useless `B` (`-1/2 > -1`) while `sepRatio` prefers `A` (`0 < 4/5`).
    3. Concrete `N = 5, k = 4` (`p = 4/5 > 3/4`) pure-vs-mixed binary probe (`v₀ = ![0,0]`, `v₁ = ![1,0]`):
       formally certifies `IsLowerEmpQuantile` equals `Δ`, `asymMargin Δ 0 Δ = 0`, `sepRatio Δ 0 Δ = 1`,
       `binaryFisherSNR (4/5) = √(1/2) < √(2/3)`, and exact Part 3↔4 Cantelli bridge equality
       `K / 5 = 4/5` and `empVar score / (empVar score + Δ²) = 4/5`.
    4. Exact Cantelli sharpness at `m = 3` (`4`-point sample attaining `1/4 = 3 / (3 + 9)`). -/
theorem module17_nonvacuity_witness :
    -- (1) Concrete strictly-positive disjoint balls (η₁=1/10, η₂=4/5, Δ=1): Apollonius beats unweighted + 1b (both balls) + 1c(a)
    (let μ₁ : Fin 2 → ℝ := ![0, 0]
     let μ₂ : Fin 2 → ℝ := ![1, 0]
     let obs : Fin 2 → ℝ := ![(7 : ℝ) / 20, 0]
     euclidNorm (μ₁ - μ₂) = 1 ∧
     sepRatio 1 ((1 : ℝ) / 10) ((4 : ℝ) / 5) = (10 : ℝ) / 9 ∧
     euclidNorm (obs - μ₂) < (4 : ℝ) / 5 ∧
     euclidNorm (obs - μ₁) < euclidNorm (obs - μ₂) ∧
     (euclidNorm (obs - μ₁) - (1 : ℝ) / 10) - (euclidNorm (obs - μ₂) - (4 : ℝ) / 5) = (2 : ℝ) / 5 ∧
     (∀ z : Fin 2 → ℝ, euclidNorm (z - μ₁) ≤ (1 : ℝ) / 10 →
       (euclidNorm (z - μ₂) - (4 : ℝ) / 5) - (euclidNorm (z - μ₁) - (1 : ℝ) / 10) ≥ (1 : ℝ) / 10 ∧
       euclidNorm (z - μ₁) - (1 : ℝ) / 10 < euclidNorm (z - μ₂) - (4 : ℝ) / 5) ∧
     (∀ z : Fin 2 → ℝ, euclidNorm (z - μ₂) ≤ (4 : ℝ) / 5 →
       (euclidNorm (z - μ₁) - (1 : ℝ) / 10) - (euclidNorm (z - μ₂) - (4 : ℝ) / 5) ≥ (1 : ℝ) / 10 ∧
       euclidNorm (z - μ₂) - (4 : ℝ) / 5 < euclidNorm (z - μ₁) - (1 : ℝ) / 10) ∧
     (∀ z : Fin 2 → ℝ, euclidNorm (z - μ₁) ≤ (1 : ℝ) / 4 →
       euclidNorm (z - μ₁) < euclidNorm (z - μ₂))) ∧
    -- (2) Scale collapse: c₀ = (5 - 4) / (1/2 - 0) = 2, zero-signal B beats A additively, loses on ratio
    (((5 : ℝ) - 4) / ((1 / 2 : ℝ) - 0) = 2 ∧
     (4 : ℝ) - 5 < (0 : ℝ) - (1 / 2 : ℝ) ∧
     (0 : ℝ) / (1 / 2 : ℝ) < (4 : ℝ) / 5) ∧
    -- (3) N=5, k=4 (p=4/5 > 3/4) binary fixed point + formal IsLowerEmpQuantile + exact Cantelli bridge
    (let v₀ : Fin 2 → ℝ := ![0, 0]
     let v₁ : Fin 2 → ℝ := ![1, 0]
     let xs : Fin 5 → (Fin 2 → ℝ) := fun i => if i.val < 4 then v₀ else v₁
     let μ₂ := ((4 : ℝ) / 5) • v₀ + (1 - (4 : ℝ) / 5) • v₁
     let Δ := euclidNorm (v₀ - μ₂)
     let u : Fin 2 → ℝ := (1 / euclidNorm (v₀ - v₁)) • (v₀ - v₁)
     let score : Fin 5 → ℝ := fun i => dotProduct (xs i - μ₂) u
     IsLowerEmpQuantile (fun i => euclidNorm (xs i - μ₂)) ((3 : ℝ) / 4) Δ ∧
     asymMargin Δ 0 Δ = 0 ∧
     sepRatio Δ 0 Δ = 1 ∧
     binaryFisherSNR ((4 : ℝ) / 5) = Real.sqrt ((1 : ℝ) / 2) ∧
     binaryFisherSNR ((4 : ℝ) / 5) < Real.sqrt ((2 : ℝ) / 3) ∧
     ((Finset.univ.filter fun i : Fin 5 => empMean score + ((1 - (4 : ℝ) / 5) * euclidNorm (v₀ - v₁)) ≤ score i).card : ℝ) / 5 =
       (4 : ℝ) / 5 ∧
     empVar score / (empVar score + ((1 - (4 : ℝ) / 5) * euclidNorm (v₀ - v₁)) ^ 2) = (4 : ℝ) / 5) ∧
    -- (4) Exact Cantelli sharpness at m = 3
    (let x : Fin 4 → ℝ := fun i => if i = 0 then (3 : ℝ) else (-1 : ℝ)
     empMean x = 0 ∧ empVar x = 3 ∧
     ((Finset.univ.filter fun i : Fin 4 => empMean x + 3 ≤ x i).card : ℝ) / 4 = 1 / 4 ∧
     empVar x / (empVar x + 3 ^ 2) = 1 / 4) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · have hw := unweighted_centroid_asymmetric_failure_and_max_radius_criterion.2
    have hμ : euclidNorm ((![(0 : ℝ), 0] : Fin 2 → ℝ) - ![1, 0]) = 1 := hw.2.2.1
    have h1b := apollonius_shifted_two_sided_identification
      (![0, 0] : Fin 2 → ℝ) ![1, 0] 1 ((1 : ℝ) / 10) ((4 : ℝ) / 5)
      (le_of_eq hμ.symm) (by norm_num)
    have hmargin : asymMargin 1 ((1 : ℝ) / 10) ((4 : ℝ) / 5) = (1 : ℝ) / 10 := by
      unfold asymMargin; norm_num
    have h1ca := (unweighted_centroid_asymmetric_failure_and_max_radius_criterion.1
      ![0, 0] ![1, 0] 1 ((1 : ℝ) / 4) ((1 : ℝ) / 4) (le_of_eq hμ.symm) (by norm_num)).1
    exact ⟨hw.2.2.1, hw.2.2.2.1, hw.2.2.2.2.2.1, hw.2.2.2.2.2.2.1, hw.2.2.2.2.2.2.2,
           fun z hz => by
             have h := h1b.1 z hz
             rw [hmargin] at h
             exact h,
           fun z hz => by
             have h := h1b.2 z hz
             rw [hmargin] at h
             exact h,
           fun z hz => (h1ca z hz).2⟩
  · have h := scale_collapse_zero_signal_corollary 4 5 (1 / 2) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    exact ⟨by norm_num, h.1, h.2.2⟩
  · let v₀ : Fin 2 → ℝ := ![0, 0]
    let v₁ : Fin 2 → ℝ := ![1, 0]
    let xs : Fin 5 → (Fin 2 → ℝ) := fun i => if i.val < 4 then v₀ else v₁
    have hne : v₀ ≠ v₁ := by
      intro h; have h0 := congrArg (fun f => f 0) h; norm_num [v₀, v₁] at h0
    have hbin : ∀ i : Fin 5, xs i = v₀ ∨ xs i = v₁ := by
      intro i; dsimp only [xs]; split_ifs <;> simp
    have hcard : (Finset.univ.filter fun i : Fin 5 => xs i = v₀).card = 4 := by
      have hset : (Finset.univ.filter fun i : Fin 5 => xs i = v₀) = {0, 1, 2, 3} := by
        ext i; fin_cases i <;> simp [xs, hne.symm]
      rw [hset]; decide
    have h3a := binary_pure_cell_quantile_fixed_point (by norm_num : 0 < 5)
      v₀ v₁ hne xs hbin 4 (by norm_num) (by norm_num) hcard ((3 : ℝ) / 4)
      (by norm_num) (by norm_num) (by norm_num)
    have hq := h3a.2.2.2.2.2.1
    have hfix := h3a.2.2.2.2.2.2.1 _ hq
    have h4c := binary_family_attains_exact_cantelli_equality (by norm_num : 0 < 5)
      v₀ v₁ hne xs hbin 4 (by norm_num) (by norm_num) hcard
    have hsnr_eq : binaryFisherSNR ((4 : ℝ) / 5) = Real.sqrt ((1 : ℝ) / 2) := by
      unfold binaryFisherSNR; norm_num
    have hsnr_lt : binaryFisherSNR ((4 : ℝ) / 5) < Real.sqrt ((2 : ℝ) / 3) :=
      binary_fisher_snr_breaks_quantile_degeneracy.2.2.1 ((4 : ℝ) / 5) (by norm_num) (by norm_num)
    exact ⟨hq, hfix.2.1, hfix.2.2, hsnr_eq, hsnr_lt,
           by simpa only [Nat.cast_ofNat] using h4c.2.2.1,
           by simpa only [Nat.cast_ofNat] using h4c.2.2.2.1.symm⟩
  · have hc := finite_empirical_cantelli_sharp 3 (by norm_num)
    refine ⟨hc.1, by simpa using hc.2.1, ?_, ?_⟩
    · have h1 := hc.2.2.1
      have h2 := hc.2.2.2
      have h3 : ((Finset.univ.filter fun i : Fin 4 => empMean (fun j : Fin 4 => if j = 0 then (3 : ℝ) else (-1 : ℝ)) + 3 ≤ (if i = 0 then (3 : ℝ) else (-1 : ℝ))).card : ℝ) / ((3 + 1 : ℕ) : ℝ) = 1 / ((3 : ℝ) + 1) := by
        simpa using h1.trans h2
      norm_num at h3 ⊢
      exact h3
    · have h2 := hc.2.2.2
      norm_num at h2 ⊢
      exact h2

end NonVacuityWitness

/-! ## Registered Foundation Nodes (Module 17 — 11 Kernel-Checked Theorems, `root := .mathematics`) -/

section RegisteredNodes

def node_asym_sepRatio_regime_trichotomy_and_scale_invariance : NodeMeta :=
  { decl := ``asym_sepRatio_regime_trichotomy_and_scale_invariance,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "ASYMMETRIC BALL-SEPARATION RATIO TRICHOTOMY & SCALE INVARIANCE: for η₁ + η₂ > 0, sepRatio > 1 ↔ asymMargin > 0 (= 1 ↔ = 0, < 1 ↔ < 0), sepRatio is invariant under c > 0, and asymMargin scales linearly with c",
    paper := "Foundation/Rung0_Substrate/ScaleInvariantActiveProbingLaws.lean (Module 17, Part 1)" }

def node_apollonius_shifted_two_sided_identification : NodeMeta :=
  { decl := ``apollonius_shifted_two_sided_identification,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "APOLLONIUS ADDITIVELY-WEIGHTED VORONOI TWO-SIDED IDENTIFICATION: whenever η₁ + η₂ < Δ ≤ ‖μ₁ - μ₂‖, the radius-shifted rule ‖obs - μ₁‖ - η₁ < ‖obs - μ₂‖ - η₂ certifies 100% two-sided identification across both closed balls with margin ≥ Δ - (η₁ + η₂)",
    paper := "Foundation/Rung0_Substrate/ScaleInvariantActiveProbingLaws.lean (Module 17, Part 1)" }

def node_unweighted_centroid_asymmetric_failure_and_max_radius_criterion : NodeMeta :=
  { decl := ``unweighted_centroid_asymmetric_failure_and_max_radius_criterion,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "UNWEIGHTED NEAREST-CENTROID MAX-RADIUS CRITERION & STRICTLY-POSITIVE ASYMMETRIC FAILURE WITNESS: proves 2 * max η₁ η₂ < Δ suffices for two-sided unweighted identification, while disjoint balls with η₁=1/10, η₂=4/5, Δ=1 (sepRatio=10/9 > 1) fail unweighted nearest centroid on an interior Class-2 point yet succeed under Apollonius comparison with margin 2/5",
    paper := "Foundation/Rung0_Substrate/ScaleInvariantActiveProbingLaws.lean (Module 17, Part 1)" }

def node_additive_margin_scale_collapse_obstruction : NodeMeta :=
  { decl := ``additive_margin_scale_collapse_obstruction,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "OVERLAPPING-REGIME ADDITIVE-MARGIN SCALE-COLLAPSE OBSTRUCTION: for any overlapping probe A (0 < Δ_A < η_A) and any strictly inferior probe B (0 < η_B, Δ_B/η_B < Δ_A/η_A), rescaling B by any 0 < c < (η_A - Δ_A)/(η_B - Δ_B) makes additive margin strictly prefer B over A while scale-invariant ratio strictly preserves A > B",
    paper := "Foundation/Rung0_Substrate/ScaleInvariantActiveProbingLaws.lean (Module 17, Part 2)" }

def node_scale_collapse_zero_signal_corollary : NodeMeta :=
  { decl := ``scale_collapse_zero_signal_corollary,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "ZERO-SIGNAL SCALE-COLLAPSE COROLLARY: derived from additive_margin_scale_collapse_obstruction at c = 1; any zero-signal probe (Δ_B = 0) with 0 < η_B < η_A - Δ_A strictly beats any overlapping informative probe A under additive margin while scoring 0 < Δ_A / η_A under ratio",
    paper := "Foundation/Rung0_Substrate/ScaleInvariantActiveProbingLaws.lean (Module 17, Part 2)" }

def node_binary_pure_cell_quantile_fixed_point : NodeMeta :=
  { decl := ``binary_pure_cell_quantile_fixed_point,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "PURE-VS-MIXED BINARY EMPIRICAL LOWER-QUANTILE FIXED-POINT DEGENERACY: when pure Class 1 (v₀, η₁=0) is paired with mixed Class 2 taking v₀ on fraction p = k/N ∈ (1/2, 1) and 0 < q ≤ p, the unique empirical lower q-quantile radius IsLowerEmpQuantile equals Δ = (1-p)d, locking asymMargin = 0 and sepRatio = 1 despite every v₀ sample in Class 2 strictly misclassifying to Class 1 under unweighted nearest centroid",
    paper := "Foundation/Rung0_Substrate/ScaleInvariantActiveProbingLaws.lean (Module 17, Part 3)" }

def node_binary_fisher_snr_breaks_quantile_degeneracy : NodeMeta :=
  { decl := ``binary_fisher_snr_breaks_quantile_degeneracy,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "FISHER SNR BREAKS THE BINARY QUANTILE FIXED-POINT DEGENERACY: proves exact pooled RMS spread d·√(p(1-p)/2) and scale-invariant Fisher SNR = √(2(1-p)/p) > 0 on the pure-vs-mixed binary family, strictly decreasing on (0,1), strictly < √(2/3) on (3/4, 1), and arbitrarily small near p = 1",
    paper := "Foundation/Rung0_Substrate/ScaleInvariantActiveProbingLaws.lean (Module 17, Part 3)" }

def node_finite_empirical_cantelli_bound : NodeMeta :=
  { decl := ``finite_empirical_cantelli_bound,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "FINITE EMPIRICAL ONE-SIDED CANTELLI TAIL BOUND: for any nonempty finite sample x : Fin N → ℝ and t > 0, K / N ≤ empVar x / (empVar x + t²); whenever σ > 0 and empVar x = σ², this equals 1 / (1 + (t / σ)²), strictly decreasing in t / σ ≥ 0",
    paper := "Foundation/Rung0_Substrate/ScaleInvariantActiveProbingLaws.lean (Module 17, Part 4)" }

def node_finite_empirical_cantelli_sharp : NodeMeta :=
  { decl := ``finite_empirical_cantelli_sharp,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EXACT SHARPNESS OF FINITE EMPIRICAL CANTELLI BOUND: for every m ≥ 1, explicit (m + 1)-point sample (m at index 0, -1 on 1..m) attains exact equality K / (m + 1) = empVar / (empVar + m²) = 1 / (m + 1)",
    paper := "Foundation/Rung0_Substrate/ScaleInvariantActiveProbingLaws.lean (Module 17, Part 4)" }

def node_binary_family_attains_exact_cantelli_equality : NodeMeta :=
  { decl := ``binary_family_attains_exact_cantelli_equality,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EXACT PART 3↔4 BRIDGE (BINARY FAMILY ATTAINS CANTELLI EQUALITY): projecting the pure-vs-mixed binary Class-2 sample onto the unit separation axis yields zero-mean variance p(1-p)d² and exact Cantelli equality p = K/N = empVar / (empVar + Δ²) = 1 / (1 + (binaryFisherSNR p)² / 2) at t = Δ",
    paper := "Foundation/Rung0_Substrate/ScaleInvariantActiveProbingLaws.lean (Module 17, Part 4)" }

def node_module17_nonvacuity_witness : NodeMeta :=
  { decl := ``module17_nonvacuity_witness,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "MODULE 17 NON-VACUITY WITNESS (THEOREMS 1b, 1c, 2b/2a, 3a, 3b, 4b, 4c): explicitly witnesses disjoint balls (η₁=1/10, η₂=4/5, Δ=1, Apollonius margin 2/5 vs unweighted failure + 1b both balls ≥ 1/10 + 1c(a) Class-1 side), zero-signal scale-collapse threshold c₀=2, N=5 k=4 (p=4/5 > 3/4) formal IsLowerEmpQuantile fixed point & exact Cantelli bridge 4/5 = empVar/(empVar+Δ²), and m=3 Cantelli sharpness 1/4 = 1/4",
    paper := "Foundation/Rung0_Substrate/ScaleInvariantActiveProbingLaws.lean (Module 17, Part 5)" }

end RegisteredNodes

end Foundation.Rung0.ScaleInvariantActiveProbing

#print axioms Foundation.Rung0.ScaleInvariantActiveProbing.asym_sepRatio_regime_trichotomy_and_scale_invariance
#print axioms Foundation.Rung0.ScaleInvariantActiveProbing.apollonius_shifted_two_sided_identification
#print axioms Foundation.Rung0.ScaleInvariantActiveProbing.unweighted_centroid_asymmetric_failure_and_max_radius_criterion
#print axioms Foundation.Rung0.ScaleInvariantActiveProbing.additive_margin_scale_collapse_obstruction
#print axioms Foundation.Rung0.ScaleInvariantActiveProbing.scale_collapse_zero_signal_corollary
#print axioms Foundation.Rung0.ScaleInvariantActiveProbing.binary_pure_cell_quantile_fixed_point
#print axioms Foundation.Rung0.ScaleInvariantActiveProbing.binary_fisher_snr_breaks_quantile_degeneracy
#print axioms Foundation.Rung0.ScaleInvariantActiveProbing.finite_empirical_cantelli_bound
#print axioms Foundation.Rung0.ScaleInvariantActiveProbing.finite_empirical_cantelli_sharp
#print axioms Foundation.Rung0.ScaleInvariantActiveProbing.binary_family_attains_exact_cantelli_equality
#print axioms Foundation.Rung0.ScaleInvariantActiveProbing.module17_nonvacuity_witness
