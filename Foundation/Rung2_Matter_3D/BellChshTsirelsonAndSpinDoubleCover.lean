/-
Rung 2 (matter / 3D) — BELL–CHSH CLASSICAL LHV BOUND (`|S| ≤ 2`), QUANTUM `SU(2)` BELL-SINGLET
VIOLATION (`2√2`), UNIVERSAL FINITE-DIMENSIONAL TSIRELSON SUM-OF-SQUARES BOUND (`|S| ≤ 2√2`),
AND CONTINUOUS SURJECTIVE DOUBLE COVER `unitary ℍ ≅ SU(2) → SO(3)` WITH EXACT KERNEL `{±1}`
AND `4π` SPINOR SIGN-FLIP PATH (Module 36).

Formalizes two foundational quantum-correlation and spinor-geometry pillars directly atop
`Foundation.Rung2.Dirac` (`σx`, `σy`, `chiralΓ`) and `Foundation.Upstream.QuaternionSU2`
(`Quaternion.toMatrixℂ`, `Quaternion.unitaryMulEquivSpecialUnitaryGroup`):

1. **Bell–CHSH Classical LHV Ceiling, Quantum Spin-Singlet Violation & Tsirelson SOS Bound
   (`bell_chsh_lhv_bound_singlet_violation_and_tsirelson_sos`, `rung := 2, root := .mathematics`):**
   - **(1a) Classical Local Hidden Variable (LHV) Bell–CHSH Ceiling (`|S| ≤ 2`):**
     1. Pointwise bound: for all `a₀, a₁, b₀, b₁ ∈ [-1, 1]`,
        `|a₀ b₀ + a₀ b₁ + a₁ b₀ - a₁ b₁| ≤ 2` (attaining `2` at `a₀ = a₁ = b₀ = b₁ = 1`);
     2. Finite-ensemble LHV bound: for ANY finite hidden-variable space `Λ`, probability weights
        `p : Λ → ℝ` (`p ≥ 0, ∑ p = 1`), and local bounded response functions `A₀, A₁, B₀, B₁ : Λ → ℝ`
        (`|A_x(λ)| ≤ 1, |B_y(λ)| ≤ 1`), `|E(A₀, B₀) + E(A₀, B₁) + E(A₁, B₀) - E(A₁, B₁)| ≤ 2`;
     3. Continuous measure-theoretic LHV bound: for ANY probability space `(Λ, μ)`
        (`IsProbabilityMeasure μ`) and ANY local bounded response functions `A₀, A₁, B₀, B₁ : Λ → ℝ`
        (`∀ λ, |A_x(λ)| ≤ 1, |B_y(λ)| ≤ 1`) with integrable products `A_x * B_y`,
        `|∫ A₀ B₀ dμ + ∫ A₀ B₁ dμ + ∫ A₁ B₀ dμ - ∫ A₁ B₁ dμ| ≤ 2`
        (formally ruling out any classical local, measurement-independent `S¹` oscillator
        phase-locking model — with setting-independent distribution `μ` — of EPR correlations
        exceeding `2`).
   - **(1b) Quantum Two-Qubit (`ℂ² ⊗ ℂ²`) Spin-Singlet Correlation Law & `2√2` CHSH Violation:**
     Using `Foundation.Rung2.Dirac`'s Pauli matrices (`σx`, `σy`, `chiralΓ = σz`), defines
     `pauliVec v := v 0 • σx + v 1 • σy + v 2 • chiralΓ` (`v : Fin 3 → ℝ`) and the two-qubit
     Kronecker observable `Matrix.kroneckerMap (· * ·) (pauliVec a) (pauliVec b)` on `Fin 2 × Fin 2`,
     plus the Bell singlet `bellSinglet : Fin 2 × Fin 2 → ℂ` (`(|01⟩ - |10⟩) / √2`):
     1. Pauli Bloch observable properties: `(pauliVec v)ᴴ = pauliVec v`,
        `pauliVec v * pauliVec v = (∑ μ, v μ ^ 2 : ℂ) • 1` (involution on unit sphere `S²`),
        and `(pauliVec v).trace = 0`;
     2. Singlet normalization `dotProduct (star bellSinglet) bellSinglet = 1`, exact global `SU(2)`
        invariance `(Matrix.kroneckerMap (· * ·) U.1 U.1) *ᵥ bellSinglet = bellSinglet` for EVERY
        `U : Matrix.specialUnitaryGroup (Fin 2) ℂ`, and exact singlet correlation law
        `dotProduct (star bellSinglet) ((pauliVec a ⊗ₖ pauliVec b) *ᵥ bellSinglet) = -(∑ μ, a μ * b μ)`
        for EVERY `a, b : Fin 3 → ℝ`;
     3. Explicit optimal CHSH unit-vector witness (`a₀ = (0,0,1)`, `a₁ = (1,0,0)`,
        `b₀ = (-1/√2, 0, -1/√2)`, `b₁ = (1/√2, 0, -1/√2)`): all four vectors are unit, all four
        two-qubit observables `pauliVec a_x ⊗ₖ 1` and `1 ⊗ₖ pauliVec b_y` are commuting Hermitian
        involutions, and the CHSH expectation equals `(2 * Real.sqrt 2 : ℂ)` (`2 < 2 * Real.sqrt 2`).
   - **(1c) Universal Finite-Dimensional Tsirelson Sum-of-Squares Upper Bound (`|S| ≤ 2√2`):**
     For ANY finite index type `ι` (`[Fintype ι] [DecidableEq ι]`), ANY commuting Hermitian
     involutions `A₀, A₁, B₀, B₁ : Matrix ι ι ℂ` (`A_iᴴ = A_i`, `B_jᴴ = B_j`, `A_i * A_i = 1`,
     `B_j * B_j = 1`, `A_i * B_j = B_j * A_i`), and CHSH operator `ℬ := A₀ * B₀ + A₀ * B₁ + A₁ * B₀ - A₁ * B₁`:
     1. Exact algebraic Sum-of-Squares (SOS) operator identities:
        `((2 * Real.sqrt 2 : ℝ) : ℂ) • 1 - ℬ = ((1 / Real.sqrt 2 : ℝ) : ℂ) • (R₁ᴴ * R₁ + R₂ᴴ * R₂)` and
        `((2 * Real.sqrt 2 : ℝ) : ℂ) • 1 + ℬ = ((1 / Real.sqrt 2 : ℝ) : ℂ) • (S₁ᴴ * S₁ + S₂ᴴ * S₂)`
        for `R₁, R₂ = (1/√2)(A₀ ± A₁) - B_{0,1}` and `S₁, S₂ = (1/√2)(A₀ ± A₁) + B_{0,1}`;
     2. For EVERY normalized pure state `ψ : ι → ℂ` (`dotProduct (star ψ) ψ = 1`):
        `(dotProduct (star ψ) (ℬ *ᵥ ψ)).im = 0` and
        `|(dotProduct (star ψ) (ℬ *ᵥ ψ)).re| ≤ 2 * Real.sqrt 2`
        (matching the Bell-singlet witness `2√2` sharply!).

2. **Continuous Surjective Double Cover `unitary ℍ ≅ SU(2) → SO(3)`, Exact Kernel `{±1}`, & `4π`
   Spinor Sign-Flip Geometry
   (`su2_quaternion_so3_double_cover_kernel_surjectivity_and_spinor_rotation`,
   `rung := 2, root := .mathematics`):**
   Built directly atop `Foundation.Upstream.QuaternionSU2.unitaryMulEquivSpecialUnitaryGroup`:
   - **(2a) Canonical Unit-Quaternion Adjoint Double Cover `quatToSO3 : unitary ℍ →* SO(3)`:**
     1. Exact pure-imaginary conjugation identity:
        `u.1 * imQuat v * star u.1 = imQuat ((quatToSO3 u).1 *ᵥ v)` for all `u : unitary ℍ, v : Fin 3 → ℝ`;
     2. Genuine `Matrix.specialOrthogonalGroup (Fin 3) ℝ` membership (`Rᵀ * R = 1 ∧ R * Rᵀ = 1 ∧ R.det = 1`),
        bundled group homomorphism `quatToSO3`, and continuity `Continuous quatToSO3`;
     3. **Exact Kernel `{1, -1}`:** `quatToSO3 u = 1 ↔ u.1 = 1 ∨ u.1 = -1` (with `(-1 : ℍ) ∈ unitary ℍ`
        and `(-1 : ℍ) ≠ 1`), so fibers are exact antipodal pairs `quatToSO3 u = quatToSO3 w ↔ u.1 = w.1 ∨ u.1 = -w.1`;
     4. **Full Surjectivity (`Function.Surjective quatToSO3`):** Explicit pole-safe ZYZ Euler-angle
        factorization using `quatRotK` and `quatRotJ` (zero branch singularities).
   - **(2b) Genuine `SU(2) →* SO(3)` Pauli-Adjoint Double Cover `su2PauliToSO3` & `2π`/`4π` Spinor Path:**
     Conjugating `quatToSO3 ∘ unitaryMulEquivSpecialUnitaryGroup.symm` by the `x ↔ z` swap
     involution `swapXZMat` matching `QuaternionSU2.toMatrixℂ`'s Pauli convention:
     1. Exact Pauli-vector adjoint identity:
        `U.1 * pauliVec v * U.1ᴴ = pauliVec ((su2PauliToSO3 U).1 *ᵥ v)` for every
        `U : Matrix.specialUnitaryGroup (Fin 2) ℂ` and `v : Fin 3 → ℝ`;
     2. `Continuous su2PauliToSO3`, `Function.Surjective su2PauliToSO3`, exact kernel
        `su2PauliToSO3 U = 1 ↔ U.1 = 1 ∨ U.1 = -1` (with `(-1 : Matrix (Fin 2) (Fin 2) ℂ) ≠ 1`),
        and antipodal fibers `su2PauliToSO3 U = su2PauliToSO3 V ↔ U.1 = V.1 ∨ U.1 = -V.1`;
     3. **Continuous `2π` Sign-Flip / `4π` Return Spinor Path (`spinZ θ : SU(2)`):**
        `Continuous spinZ`, `(spinZ 0).1 = 1`, exact right-handed spatial `z`-rotation
        `(su2PauliToSO3 (spinZ θ)).1 = rotZMat θ` for EVERY `θ : ℝ`,
        at `θ = 2π`: `(su2PauliToSO3 (spinZ (2 * π))).1 = 1` YET `(spinZ (2 * π)).1 = -1 ≠ 1`
        (flipping every spinor `ψ ↦ -ψ`), and at `θ = 4π`: `(spinZ (4 * π)).1 = 1`.

HARD BOUNDARY (do not round up):
- **Bell–CHSH & Tsirelson Scope (Part 1):** Certifies classical deterministic, finite-ensemble, and
  general probability-measure LHV bounds (`|S| ≤ 2`), the two-qubit spin-singlet `2√2` violation,
  and the universal finite-dimensional pure-state Tsirelson SOS bound (`|S| ≤ 2√2`). Does NOT
  formalize infinite-dimensional `C*`-algebra / GNS Tsirelson bounds, density-matrix mixed states
  directly (though convex combinations of pure states inherit `|S| ≤ 2√2`), or loophole-free
  experimental Bell statistics. Formally refutes any local, measurement-independent (setting-
  independent `μ`) classical `S¹` phase-locking account of `2√2` EPR correlations; deriving
  multi-particle Hilbert-space tensor-product structure from a single-body classical oscillator
  lattice remains an open foundational problem.
- **Double-Cover & Spinor Scope (Part 2):** Proves the algebraic and continuous group double cover
  `unitary ℍ ≅ SU(2) → SO(3)` (continuous surjective homomorphism with exact kernel `{±1}`,
  explicit `2π` sign-flip / `4π` return loop, and exact Pauli adjoint action). Does NOT formalize
  Mathlib covering-space `IsCoveringMap`, fundamental groups `π₁(SO(3)) ≅ ℤ/2ℤ` or `π₁(S³) = 1`,
  relativistic 4-component Dirac spinor QFT, or the spin-statistics theorem.
- **Rooting classification:** Both master theorems are honestly marked `root := .mathematics`
  (building on `Foundation.Rung2.Dirac` and `Foundation.Upstream.QuaternionSU2`).

HONEST STATUS: `proven` (kernel-certified, no axioms beyond `[propext, Classical.choice, Quot.sound]`,
zero `sorry`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung2_Matter_3D.Dirac
import Foundation.Upstream.QuaternionSU2

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover

open MeasureTheory
open scoped Matrix Quaternion
open Foundation.Meta Foundation.Rung2

noncomputable section

/-! ## Part 1: Bell–CHSH Classical LHV Ceiling, Quantum Singlet Violation & Tsirelson SOS Bound -/

section BellChshAndTsirelson

/-- Pointwise CHSH algebraic combination `a₀ b₀ + a₀ b₁ + a₁ b₀ - a₁ b₁`. -/
def chshCombo (a₀ a₁ b₀ b₁ : ℝ) : ℝ :=
  a₀ * b₀ + a₀ * b₁ + a₁ * b₀ - a₁ * b₁

/-- **Pointwise Deterministic / Bounded-Response CHSH Bound (`|S| ≤ 2`):**
For all real numbers `a₀, a₁, b₀, b₁ ∈ [-1, 1]`, `|a₀ b₀ + a₀ b₁ + a₁ b₀ - a₁ b₁| ≤ 2`. -/
theorem chsh_pointwise_bound (a₀ a₁ b₀ b₁ : ℝ)
    (ha₀ : |a₀| ≤ 1) (ha₁ : |a₁| ≤ 1) (hb₀ : |b₀| ≤ 1) (hb₁ : |b₁| ≤ 1) :
    |chshCombo a₀ a₁ b₀ b₁| ≤ 2 := by
  have hb₀' : -1 ≤ b₀ ∧ b₀ ≤ 1 := abs_le.mp hb₀
  have hb₁' : -1 ≤ b₁ ∧ b₁ ≤ 1 := abs_le.mp hb₁
  have hfact : chshCombo a₀ a₁ b₀ b₁ = a₀ * (b₀ + b₁) + a₁ * (b₀ - b₁) := by
    unfold chshCombo; ring
  rw [hfact]
  have htri : |a₀ * (b₀ + b₁) + a₁ * (b₀ - b₁)| ≤ |b₀ + b₁| + |b₀ - b₁| := by
    calc |a₀ * (b₀ + b₁) + a₁ * (b₀ - b₁)|
        ≤ |a₀ * (b₀ + b₁)| + |a₁ * (b₀ - b₁)| := abs_add_le _ _
      _ = |a₀| * |b₀ + b₁| + |a₁| * |b₀ - b₁| := by rw [abs_mul, abs_mul]
      _ ≤ 1 * |b₀ + b₁| + 1 * |b₀ - b₁| := by gcongr
      _ = |b₀ + b₁| + |b₀ - b₁| := by ring
  have hsum_le : |b₀ + b₁| + |b₀ - b₁| ≤ 2 := by
    rcases le_total 0 (b₀ + b₁) with h1 | h1 <;> rcases le_total 0 (b₀ - b₁) with h2 | h2
    · rw [abs_of_nonneg h1, abs_of_nonneg h2]; linarith
    · rw [abs_of_nonneg h1, abs_of_nonpos h2]; linarith
    · rw [abs_of_nonpos h1, abs_of_nonneg h2]; linarith
    · rw [abs_of_nonpos h1, abs_of_nonpos h2]; linarith
  linarith

/-- **Finite-Ensemble Classical LHV Bell–CHSH Bound (`|S| ≤ 2`):**
For any finite hidden-variable ensemble `(Λ, p)` (`p ≥ 0, ∑ p = 1`) and local bounded response
functions `A₀, A₁, B₀, B₁ : Λ → ℝ` (`|A_x(λ)| ≤ 1, |B_y(λ)| ≤ 1`), the CHSH combination of
correlators `E(A, B) = ∑ λ, p λ * A λ * B λ` satisfies `|S| ≤ 2`. -/
theorem chsh_finite_lhv_bound {Λ : Type*} [Fintype Λ]
    (p : Λ → ℝ) (hp : ∀ l, 0 ≤ p l) (hsum : ∑ l, p l = 1)
    (A₀ A₁ B₀ B₁ : Λ → ℝ)
    (hA₀ : ∀ l, |A₀ l| ≤ 1) (hA₁ : ∀ l, |A₁ l| ≤ 1)
    (hB₀ : ∀ l, |B₀ l| ≤ 1) (hB₁ : ∀ l, |B₁ l| ≤ 1) :
    |(∑ l, p l * A₀ l * B₀ l) + (∑ l, p l * A₀ l * B₁ l) +
     (∑ l, p l * A₁ l * B₀ l) - (∑ l, p l * A₁ l * B₁ l)| ≤ 2 := by
  have hrew : (∑ l, p l * A₀ l * B₀ l) + (∑ l, p l * A₀ l * B₁ l) +
      (∑ l, p l * A₁ l * B₀ l) - (∑ l, p l * A₁ l * B₁ l) =
      ∑ l, p l * chshCombo (A₀ l) (A₁ l) (B₀ l) (B₁ l) := by
    rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun l _ => ?_
    unfold chshCombo; ring
  rw [hrew]
  calc |∑ l, p l * chshCombo (A₀ l) (A₁ l) (B₀ l) (B₁ l)|
      ≤ ∑ l, |p l * chshCombo (A₀ l) (A₁ l) (B₀ l) (B₁ l)| := Finset.abs_sum_le_sum_abs _ _
    _ = ∑ l, p l * |chshCombo (A₀ l) (A₁ l) (B₀ l) (B₁ l)| := by
        refine Finset.sum_congr rfl fun l _ => ?_
        rw [abs_mul, abs_of_nonneg (hp l)]
    _ ≤ ∑ l, p l * 2 := by
        refine Finset.sum_le_sum fun l _ => ?_
        exact mul_le_mul_of_nonneg_left (chsh_pointwise_bound _ _ _ _ (hA₀ l) (hA₁ l) (hB₀ l) (hB₁ l)) (hp l)
    _ = 2 := by rw [← Finset.sum_mul, hsum, one_mul]

/-- **Continuous Probability-Measure Classical LHV Bell–CHSH Bound (`|S| ≤ 2`):**
For ANY probability measure space `(Λ, μ)` (including continuous `S¹` oscillator phase spaces) and
ANY local bounded response functions `A₀, A₁, B₀, B₁ : Λ → ℝ` (`|A_x(λ)| ≤ 1, |B_y(λ)| ≤ 1`) with
integrable products `A_x * B_y`, the CHSH correlator satisfies `|S| ≤ 2`. -/
theorem chsh_measure_lhv_bound {Λ : Type*} [MeasurableSpace Λ]
    (μ : Measure Λ) [IsProbabilityMeasure μ]
    (A₀ A₁ B₀ B₁ : Λ → ℝ)
    (hA₀ : ∀ l, |A₀ l| ≤ 1) (hA₁ : ∀ l, |A₁ l| ≤ 1)
    (hB₀ : ∀ l, |B₀ l| ≤ 1) (hB₁ : ∀ l, |B₁ l| ≤ 1)
    (hi00 : Integrable (fun l => A₀ l * B₀ l) μ)
    (hi01 : Integrable (fun l => A₀ l * B₁ l) μ)
    (hi10 : Integrable (fun l => A₁ l * B₀ l) μ)
    (hi11 : Integrable (fun l => A₁ l * B₁ l) μ) :
    |(∫ l, A₀ l * B₀ l ∂μ) + (∫ l, A₀ l * B₁ l ∂μ) +
     (∫ l, A₁ l * B₀ l ∂μ) - (∫ l, A₁ l * B₁ l ∂μ)| ≤ 2 := by
  have hi_sum2 : Integrable (fun l => A₀ l * B₀ l + A₀ l * B₁ l) μ := hi00.add hi01
  have hi_sum3 : Integrable (fun l => A₀ l * B₀ l + A₀ l * B₁ l + A₁ l * B₀ l) μ := hi_sum2.add hi10
  have h1 : (∫ l, A₀ l * B₀ l ∂μ) + (∫ l, A₀ l * B₁ l ∂μ) =
      ∫ l, (A₀ l * B₀ l + A₀ l * B₁ l) ∂μ := (integral_add hi00 hi01).symm
  have h2 : (∫ l, (A₀ l * B₀ l + A₀ l * B₁ l) ∂μ) + (∫ l, A₁ l * B₀ l ∂μ) =
      ∫ l, (A₀ l * B₀ l + A₀ l * B₁ l + A₁ l * B₀ l) ∂μ := (integral_add hi_sum2 hi10).symm
  have h3 : (∫ l, (A₀ l * B₀ l + A₀ l * B₁ l + A₁ l * B₀ l) ∂μ) - (∫ l, A₁ l * B₁ l ∂μ) =
      ∫ l, chshCombo (A₀ l) (A₁ l) (B₀ l) (B₁ l) ∂μ := (integral_sub hi_sum3 hi11).symm
  rw [h1, h2, h3]
  have hint : Integrable (fun l => chshCombo (A₀ l) (A₁ l) (B₀ l) (B₁ l)) μ := hi_sum3.sub hi11
  calc |∫ l, chshCombo (A₀ l) (A₁ l) (B₀ l) (B₁ l) ∂μ|
      ≤ ∫ l, |chshCombo (A₀ l) (A₁ l) (B₀ l) (B₁ l)| ∂μ := abs_integral_le_integral_abs
    _ ≤ ∫ _ : Λ, (2 : ℝ) ∂μ := by
        refine integral_mono hint.abs (integrable_const (2 : ℝ)) ?_
        intro l
        exact chsh_pointwise_bound _ _ _ _ (hA₀ l) (hA₁ l) (hB₀ l) (hB₁ l)
    _ = 2 := by
        rw [integral_const, probReal_univ, one_smul]

/-- Spin-`1/2` Bloch Pauli observable `σ(v) = v₀ σ_x + v₁ σ_y + v₂ σ_z` built directly atop
`Foundation.Rung2.Dirac`'s `σx`, `σy`, `chiralΓ`. -/
def pauliVec (v : Fin 3 → ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  (v 0 : ℂ) • σx + (v 1 : ℂ) • σy + (v 2 : ℂ) • chiralΓ

/-- Explicit entries of `pauliVec v = !![v₂, v₀ - i v₁; v₀ + i v₁, -v₂]`. -/
lemma pauliVec_eq_matrix (v : Fin 3 → ℝ) :
    pauliVec v = !![(v 2 : ℂ), (v 0 : ℂ) - Complex.I * (v 1 : ℂ);
                    (v 0 : ℂ) + Complex.I * (v 1 : ℂ), -(v 2 : ℂ)] := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [pauliVec, σx, σy, chiralΓ] <;> ring

lemma pauliVec_00 (v : Fin 3 → ℝ) : pauliVec v 0 0 = (v 2 : ℂ) := by
  rw [pauliVec_eq_matrix]; rfl

lemma pauliVec_01 (v : Fin 3 → ℝ) : pauliVec v 0 1 = (v 0 : ℂ) - Complex.I * (v 1 : ℂ) := by
  rw [pauliVec_eq_matrix]; rfl

lemma pauliVec_10 (v : Fin 3 → ℝ) : pauliVec v 1 0 = (v 0 : ℂ) + Complex.I * (v 1 : ℂ) := by
  rw [pauliVec_eq_matrix]; rfl

lemma pauliVec_11 (v : Fin 3 → ℝ) : pauliVec v 1 1 = -(v 2 : ℂ) := by
  rw [pauliVec_eq_matrix]; rfl

/-- **Pauli Bloch Observable Properties:**
For every `v : Fin 3 → ℝ`: `(pauliVec v)ᴴ = pauliVec v` (Hermitian),
`pauliVec v * pauliVec v = (∑ μ, v μ ^ 2 : ℂ) • 1` (involution on `S²`), and `trace = 0`. -/
theorem pauliVec_properties (v : Fin 3 → ℝ) :
    (pauliVec v)ᴴ = pauliVec v ∧
    pauliVec v * pauliVec v = (((∑ μ : Fin 3, v μ ^ 2 : ℝ) : ℂ)) • (1 : Matrix (Fin 2) (Fin 2) ℂ) ∧
    (pauliVec v).trace = 0 := by
  refine ⟨?_, ?_, ?_⟩
  · ext i j
    fin_cases i <;> fin_cases j <;>
      simp [Matrix.conjTranspose_apply, pauliVec_00, pauliVec_01, pauliVec_10, pauliVec_11]
    ring
  · rw [pauliVec_eq_matrix, Matrix.mul_fin_two]
    ext i j
    fin_cases i <;> fin_cases j <;> apply Complex.ext <;> simp [Fin.sum_univ_three, sq] <;> ring
  · rw [pauliVec_eq_matrix, Matrix.trace_fin_two]
    simp

/-- Two-qubit Kronecker tensor product `A ⊗ₖ B` on `Fin 2 × Fin 2`. -/
def kron2 (A B : Matrix (Fin 2) (Fin 2) ℂ) : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ :=
  Matrix.kroneckerMap (· * ·) A B

/-- Normalized two-qubit Bell spin-singlet state `|Ψ⁻⟩ = (|01⟩ - |10⟩) / √2`. -/
def bellSinglet : Fin 2 × Fin 2 → ℂ
  | (0, 0) => 0
  | (0, 1) => ((1 / Real.sqrt 2 : ℝ) : ℂ)
  | (1, 0) => -((1 / Real.sqrt 2 : ℝ) : ℂ)
  | (1, 1) => 0

/-- **Bell Spin-Singlet Normalization, Global `SU(2)` Invariance & Exact Correlation Law `-a · b`:**
1. Unit normalization: `dotProduct (star bellSinglet) bellSinglet = 1`;
2. Exact global `SU(2)` invariance: `(U ⊗ₖ U) *ᵥ bellSinglet = bellSinglet` for EVERY
   `U ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ`;
3. Exact correlation law: `⟨Ψ⁻, (σ(a) ⊗ₖ σ(b)) Ψ⁻⟩ = -(∑ μ, a μ * b μ)` for EVERY `a, b : Fin 3 → ℝ`. -/
theorem bellSinglet_norm_su2_invariance_and_correlation :
    dotProduct (star bellSinglet) bellSinglet = 1 ∧
    (∀ U : Matrix.specialUnitaryGroup (Fin 2) ℂ,
      kron2 U.1 U.1 *ᵥ bellSinglet = bellSinglet) ∧
    (∀ a b : Fin 3 → ℝ,
      dotProduct (star bellSinglet) (kron2 (pauliVec a) (pauliVec b) *ᵥ bellSinglet) =
        -((∑ μ : Fin 3, a μ * b μ : ℝ) : ℂ)) := by
  have hinv_sq : ((Real.sqrt 2 : ℂ)⁻¹) * ((Real.sqrt 2 : ℂ)⁻¹) = ((2 : ℂ)⁻¹) := by
    rw [← mul_inv, ← Complex.ofReal_mul, Real.mul_self_sqrt (by norm_num)]
    norm_num
  have hnorm : dotProduct (star bellSinglet) bellSinglet = 1 := by
    simp [dotProduct, Fintype.sum_prod_type, Fin.sum_univ_two, bellSinglet, hinv_sq]
    norm_num
  have hsu2 : ∀ U : Matrix.specialUnitaryGroup (Fin 2) ℂ,
      kron2 U.1 U.1 *ᵥ bellSinglet = bellSinglet := by
    intro U
    have hdet : U.1 0 0 * U.1 1 1 - U.1 0 1 * U.1 1 0 = 1 := by
      have hd := (Matrix.mem_specialUnitaryGroup_iff.mp U.2).2
      simpa [Matrix.det_fin_two] using hd
    ext ⟨i, j⟩
    simp only [Matrix.mulVec, dotProduct, Fintype.sum_prod_type, Fin.sum_univ_two,
      kron2, Matrix.kroneckerMap_apply, bellSinglet]
    fin_cases i <;> fin_cases j <;>
      simp only [Fin.mk_zero, Fin.mk_one, mul_zero, add_zero, zero_add, mul_neg]
    · ring
    · linear_combination ((1 / Real.sqrt 2 : ℝ) : ℂ) * hdet
    · linear_combination -((1 / Real.sqrt 2 : ℝ) : ℂ) * hdet
    · ring
  have hcorr : ∀ a b : Fin 3 → ℝ,
      dotProduct (star bellSinglet) (kron2 (pauliVec a) (pauliVec b) *ᵥ bellSinglet) =
        -((∑ μ : Fin 3, a μ * b μ : ℝ) : ℂ) := by
    intro a b
    simp [dotProduct, Matrix.mulVec, Fintype.sum_prod_type, Fin.sum_univ_two,
      kron2, Matrix.kroneckerMap_apply, bellSinglet, Fin.sum_univ_three,
      pauliVec_00, pauliVec_01, pauliVec_10, pauliVec_11]
    have hI2 : Complex.I ^ 2 = -1 := Complex.I_sq
    have hinv_pow : ((Real.sqrt 2 : ℂ)⁻¹) ^ 2 = ((2 : ℂ)⁻¹) := by rw [sq, hinv_sq]
    linear_combination
      (-(a 0 * b 0 + a 1 * b 1 + a 2 * b 2) : ℂ) * (2 * hinv_pow) +
      ((Real.sqrt 2 : ℂ)⁻¹) ^ 2 * ((a 1 : ℂ) * (b 1 : ℂ) * (2 * hI2))
  exact ⟨hnorm, hsu2, hcorr⟩

/-- Polymorphic CHSH quantum operator `ℬ = A₀ B₀ + A₀ B₁ + A₁ B₀ - A₁ B₁` on any finite basis `ι`. -/
def chshOp {ι : Type*} [Fintype ι] [DecidableEq ι]
    (A₀ A₁ B₀ B₁ : Matrix ι ι ℂ) : Matrix ι ι ℂ :=
  A₀ * B₀ + A₀ * B₁ + A₁ * B₀ - A₁ * B₁

/-- Positivity of `⟨ψ, Mᴴ M ψ⟩`: for any matrix `M` and vector `ψ` on a finite basis `ι`,
`(dotProduct (star ψ) ((Mᴴ * M) *ᵥ ψ)).im = 0` and `0 ≤ (dotProduct (star ψ) ((Mᴴ * M) *ᵥ ψ)).re`. -/
lemma inner_conjTranspose_mul_self_nonneg {ι : Type*} [Fintype ι]
    (M : Matrix ι ι ℂ) (ψ : ι → ℂ) :
    (dotProduct (star ψ) ((Mᴴ * M) *ᵥ ψ)).im = 0 ∧
    0 ≤ (dotProduct (star ψ) ((Mᴴ * M) *ᵥ ψ)).re := by
  have hvec : star ψ ᵥ* Mᴴ = star (M *ᵥ ψ) := by
    ext j
    simp only [Matrix.vecMul, Matrix.mulVec, dotProduct, Pi.star_apply, Matrix.conjTranspose_apply]
    rw [star_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [star_mul, mul_comm]
  have heq : dotProduct (star ψ) ((Mᴴ * M) *ᵥ ψ) = dotProduct (star (M *ᵥ ψ)) (M *ᵥ ψ) := by
    rw [← Matrix.mulVec_mulVec, Matrix.dotProduct_mulVec, hvec]
  rw [heq]
  simp only [dotProduct, Pi.star_apply, Complex.re_sum, Complex.im_sum]
  constructor
  · refine Finset.sum_eq_zero fun i _ => ?_
    simp [Complex.mul_im]; ring
  · refine Finset.sum_nonneg fun i _ => ?_
    simp only [Complex.star_def, Complex.conj_re, Complex.conj_im, Complex.mul_re]
    have hsq : ((M *ᵥ ψ) i).re * ((M *ᵥ ψ) i).re - -((M *ᵥ ψ) i).im * ((M *ᵥ ψ) i).im =
        ((M *ᵥ ψ) i).re ^ 2 + ((M *ᵥ ψ) i).im ^ 2 := by ring
    rw [hsq]
    positivity

/-- **Universal Finite-Dimensional Tsirelson Sum-of-Squares (SOS) Theorem (`|⟨ψ, ℬ ψ⟩| ≤ 2√2`):**
For ANY finite index type `ι` (`[Fintype ι] [DecidableEq ι]`, including `Fin n` and `Fin 2 × Fin 2`)
and ANY commuting Hermitian involutions `A₀, A₁, B₀, B₁ : Matrix ι ι ℂ`:
1. Exact operator SOS decompositions:
   `2√2 I - ℬ = (1/√2) (R₁ᴴ R₁ + R₂ᴴ R₂)` and `2√2 I + ℬ = (1/√2) (S₁ᴴ S₁ + S₂ᴴ S₂)`;
2. For EVERY normalized pure state `ψ : ι → ℂ` (`dotProduct (star ψ) ψ = 1`):
   `⟨ψ, ℬ ψ⟩` is real (`im = 0`) and `|(⟨ψ, ℬ ψ⟩).re| ≤ 2√2`. -/
theorem tsirelson_sos_upper_bound {ι : Type*} [Fintype ι] [DecidableEq ι]
    (A₀ A₁ B₀ B₁ : Matrix ι ι ℂ)
    (hA₀H : A₀ᴴ = A₀) (hA₁H : A₁ᴴ = A₁) (hB₀H : B₀ᴴ = B₀) (hB₁H : B₁ᴴ = B₁)
    (hA₀sq : A₀ * A₀ = 1) (hA₁sq : A₁ * A₁ = 1) (hB₀sq : B₀ * B₀ = 1) (hB₁sq : B₁ * B₁ = 1)
    (h00 : A₀ * B₀ = B₀ * A₀) (h01 : A₀ * B₁ = B₁ * A₀)
    (h10 : A₁ * B₀ = B₀ * A₁) (h11 : A₁ * B₁ = B₁ * A₁) :
    let c : ℂ := ((1 / Real.sqrt 2 : ℝ) : ℂ)
    let R₁ := c • (A₀ + A₁) - B₀
    let R₂ := c • (A₀ - A₁) - B₁
    let S₁ := c • (A₀ + A₁) + B₀
    let S₂ := c • (A₀ - A₁) + B₁
    (((2 * Real.sqrt 2 : ℝ) : ℂ) • (1 : Matrix ι ι ℂ) - chshOp A₀ A₁ B₀ B₁ =
      c • (R₁ᴴ * R₁ + R₂ᴴ * R₂)) ∧
    (((2 * Real.sqrt 2 : ℝ) : ℂ) • (1 : Matrix ι ι ℂ) + chshOp A₀ A₁ B₀ B₁ =
      c • (S₁ᴴ * S₁ + S₂ᴴ * S₂)) ∧
    (∀ ψ : ι → ℂ, dotProduct (star ψ) ψ = 1 →
      (dotProduct (star ψ) (chshOp A₀ A₁ B₀ B₁ *ᵥ ψ)).im = 0 ∧
      |(dotProduct (star ψ) (chshOp A₀ A₁ B₀ B₁ *ᵥ ψ)).re| ≤ 2 * Real.sqrt 2) := by
  set c : ℂ := ((1 / Real.sqrt 2 : ℝ) : ℂ)
  have hsq2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hsqrt2_ne : Real.sqrt 2 ≠ 0 := Real.sqrt_ne_zero'.mpr (by norm_num)
  have hc_star : star c = c := by simp [c]
  have hc_sq : c * c = ((1 / 2 : ℝ) : ℂ) := by
    simp only [c, ← Complex.ofReal_mul]
    congr 1; field_simp [hsqrt2_ne]; rw [hsq2]
  have hc_four : c * (4 : ℂ) = ((2 * Real.sqrt 2 : ℝ) : ℂ) := by
    have h4 : (4 : ℂ) = ((4 : ℝ) : ℂ) := by norm_num
    rw [h4]; simp only [c, ← Complex.ofReal_mul]
    congr 1; field_simp [hsqrt2_ne]; rw [hsq2]; ring
  have hc_two : c * (2 : ℂ) * c = 1 := by
    have h2 : (2 : ℂ) = ((2 : ℝ) : ℂ) := by norm_num
    rw [h2]; simp only [c, ← Complex.ofReal_mul]
    have : (1 / Real.sqrt 2) * 2 * (1 / Real.sqrt 2) = 1 := by
      field_simp [hsqrt2_ne]; rw [hsq2]
    rw [this]; simp
  have hcsos_core : ∀ (D₀ D₁ : Matrix ι ι ℂ),
      D₀ᴴ = D₀ → D₁ᴴ = D₁ → D₀ * D₀ = 1 → D₁ * D₁ = 1 →
      A₀ * D₀ = D₀ * A₀ → A₀ * D₁ = D₁ * A₀ → A₁ * D₀ = D₀ * A₁ → A₁ * D₁ = D₁ * A₁ →
      c • ((c • (A₀ + A₁) - D₀)ᴴ * (c • (A₀ + A₁) - D₀) +
           (c • (A₀ - A₁) - D₁)ᴴ * (c • (A₀ - A₁) - D₁)) =
        ((2 * Real.sqrt 2 : ℝ) : ℂ) • (1 : Matrix ι ι ℂ) - chshOp A₀ A₁ D₀ D₁ := by
    intro D₀ D₁ hD₀H hD₁H hD₀sq hD₁sq hc00 hc01 hc10 hc11
    have hH1 : (c • (A₀ + A₁) - D₀)ᴴ = c • (A₀ + A₁) - D₀ := by
      rw [Matrix.conjTranspose_sub, Matrix.conjTranspose_smul, hc_star,
        Matrix.conjTranspose_add, hA₀H, hA₁H, hD₀H]
    have hH2 : (c • (A₀ - A₁) - D₁)ᴴ = c • (A₀ - A₁) - D₁ := by
      rw [Matrix.conjTranspose_sub, Matrix.conjTranspose_smul, hc_star,
        Matrix.conjTranspose_sub, hA₀H, hA₁H, hD₁H]
    rw [hH1, hH2]
    have h1 : (c • (A₀ + A₁) - D₀) * (c • (A₀ + A₁) - D₀) =
        (2 : ℂ) • (1 : Matrix ι ι ℂ) +
        ((1 / 2 : ℝ) : ℂ) • (A₀ * A₁ + A₁ * A₀) - (2 * c) • (A₀ * D₀ + A₁ * D₀) := by
      have hexp : (c • (A₀ + A₁) - D₀) * (c • (A₀ + A₁) - D₀) =
          (c * c) • ((A₀ + A₁) * (A₀ + A₁)) - c • ((A₀ + A₁) * D₀) - c • (D₀ * (A₀ + A₁)) + D₀ * D₀ := by
        simp only [sub_mul, mul_sub, Matrix.smul_mul, Matrix.mul_smul, smul_smul]
        abel
      have hAA : (A₀ + A₁) * (A₀ + A₁) = (2 : ℂ) • (1 : Matrix ι ι ℂ) + (A₀ * A₁ + A₁ * A₀) := by
        simp only [add_mul, mul_add, hA₀sq, hA₁sq, two_smul]
        abel
      have hDA : D₀ * (A₀ + A₁) = (A₀ + A₁) * D₀ := by
        simp only [mul_add, add_mul, hc00, hc10]
      rw [hexp, hc_sq, hAA, hDA, hD₀sq, smul_add, smul_smul]
      have hhalf2 : ((1 / 2 : ℝ) : ℂ) * (2 : ℂ) = 1 := by norm_num
      rw [hhalf2, one_smul]
      simp only [add_mul]
      module
    have h2 : (c • (A₀ - A₁) - D₁) * (c • (A₀ - A₁) - D₁) =
        (2 : ℂ) • (1 : Matrix ι ι ℂ) -
        ((1 / 2 : ℝ) : ℂ) • (A₀ * A₁ + A₁ * A₀) - (2 * c) • (A₀ * D₁ - A₁ * D₁) := by
      have hexp : (c • (A₀ - A₁) - D₁) * (c • (A₀ - A₁) - D₁) =
          (c * c) • ((A₀ - A₁) * (A₀ - A₁)) - c • ((A₀ - A₁) * D₁) - c • (D₁ * (A₀ - A₁)) + D₁ * D₁ := by
        simp only [sub_mul, mul_sub, Matrix.smul_mul, Matrix.mul_smul]
        module
      have hAA : (A₀ - A₁) * (A₀ - A₁) = (2 : ℂ) • (1 : Matrix ι ι ℂ) - (A₀ * A₁ + A₁ * A₀) := by
        simp only [sub_mul, mul_sub, hA₀sq, hA₁sq, two_smul]
        abel
      have hDA : D₁ * (A₀ - A₁) = (A₀ - A₁) * D₁ := by
        simp only [mul_sub, sub_mul, hc01, hc11]
      rw [hexp, hc_sq, hAA, hDA, hD₁sq, smul_sub, smul_smul]
      have hhalf2 : ((1 / 2 : ℝ) : ℂ) * (2 : ℂ) = 1 := by norm_num
      rw [hhalf2, one_smul]
      simp only [sub_mul]
      module
    rw [h1, h2]
    have hsum :
        ((2 : ℂ) • (1 : Matrix ι ι ℂ) +
          ((1 / 2 : ℝ) : ℂ) • (A₀ * A₁ + A₁ * A₀) - (2 * c) • (A₀ * D₀ + A₁ * D₀)) +
        ((2 : ℂ) • (1 : Matrix ι ι ℂ) -
          ((1 / 2 : ℝ) : ℂ) • (A₀ * A₁ + A₁ * A₀) - (2 * c) • (A₀ * D₁ - A₁ * D₁)) =
        (4 : ℂ) • (1 : Matrix ι ι ℂ) - (2 * c) • chshOp A₀ A₁ D₀ D₁ := by
      unfold chshOp
      module
    rw [hsum, smul_sub, smul_smul, smul_smul, hc_four]
    have hc2c : c * (2 * c) = 1 := by rw [← mul_assoc]; exact hc_two
    rw [hc2c, one_smul]
  have hsos_minus :
      ((2 * Real.sqrt 2 : ℝ) : ℂ) • (1 : Matrix ι ι ℂ) - chshOp A₀ A₁ B₀ B₁ =
        c • ((c • (A₀ + A₁) - B₀)ᴴ * (c • (A₀ + A₁) - B₀) +
             (c • (A₀ - A₁) - B₁)ᴴ * (c • (A₀ - A₁) - B₁)) :=
    (hcsos_core B₀ B₁ hB₀H hB₁H hB₀sq hB₁sq h00 h01 h10 h11).symm
  have hsos_plus :
      ((2 * Real.sqrt 2 : ℝ) : ℂ) • (1 : Matrix ι ι ℂ) + chshOp A₀ A₁ B₀ B₁ =
        c • ((c • (A₀ + A₁) + B₀)ᴴ * (c • (A₀ + A₁) + B₀) +
             (c • (A₀ - A₁) + B₁)ᴴ * (c • (A₀ - A₁) + B₁)) := by
    have hcore := hcsos_core (-B₀) (-B₁)
      (by rw [Matrix.conjTranspose_neg, hB₀H])
      (by rw [Matrix.conjTranspose_neg, hB₁H])
      (by simp [hB₀sq]) (by simp [hB₁sq])
      (by simp [h00]) (by simp [h01]) (by simp [h10]) (by simp [h11])
    have hchsh_neg : chshOp A₀ A₁ (-B₀) (-B₁) = -chshOp A₀ A₁ B₀ B₁ := by
      unfold chshOp; simp only [Matrix.mul_neg]; abel
    rw [hchsh_neg, sub_neg_eq_add] at hcore
    simpa [sub_neg_eq_add] using hcore.symm
  have hbound : ∀ ψ : ι → ℂ, dotProduct (star ψ) ψ = 1 →
      (dotProduct (star ψ) (chshOp A₀ A₁ B₀ B₁ *ᵥ ψ)).im = 0 ∧
      |(dotProduct (star ψ) (chshOp A₀ A₁ B₀ B₁ *ᵥ ψ)).re| ≤ 2 * Real.sqrt 2 := by
    intro ψ hψ
    have h_eval : ∀ (M₁ M₂ : Matrix ι ι ℂ),
        (dotProduct (star ψ) ((c • (M₁ᴴ * M₁ + M₂ᴴ * M₂)) *ᵥ ψ)).im = 0 ∧
        0 ≤ (dotProduct (star ψ) ((c • (M₁ᴴ * M₁ + M₂ᴴ * M₂)) *ᵥ ψ)).re := by
      intro M₁ M₂
      have h1 := inner_conjTranspose_mul_self_nonneg M₁ ψ
      have h2 := inner_conjTranspose_mul_self_nonneg M₂ ψ
      have hlin : dotProduct (star ψ) ((c • (M₁ᴴ * M₁ + M₂ᴴ * M₂)) *ᵥ ψ) =
          c * (dotProduct (star ψ) ((M₁ᴴ * M₁) *ᵥ ψ) + dotProduct (star ψ) ((M₂ᴴ * M₂) *ᵥ ψ)) := by
        rw [Matrix.smul_mulVec, Matrix.add_mulVec, dotProduct_smul, dotProduct_add, smul_eq_mul]
      rw [hlin]
      have hcpos : 0 ≤ (1 / Real.sqrt 2 : ℝ) := by positivity
      constructor
      · simp only [c, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, Complex.add_im, h1.1, h2.1]
        ring
      · simp only [c, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, Complex.add_re,
          Complex.add_im, h1.1, h2.1]
        nlinarith [h1.2, h2.2]
    have hm := h_eval (c • (A₀ + A₁) - B₀) (c • (A₀ - A₁) - B₁)
    have hp := h_eval (c • (A₀ + A₁) + B₀) (c • (A₀ - A₁) + B₁)
    rw [← hsos_minus] at hm
    rw [← hsos_plus] at hp
    have hsub_val : dotProduct (star ψ)
        ((((2 * Real.sqrt 2 : ℝ) : ℂ) • (1 : Matrix ι ι ℂ) - chshOp A₀ A₁ B₀ B₁) *ᵥ ψ) =
        ((2 * Real.sqrt 2 : ℝ) : ℂ) - dotProduct (star ψ) (chshOp A₀ A₁ B₀ B₁ *ᵥ ψ) := by
      rw [Matrix.sub_mulVec, Matrix.smul_mulVec, Matrix.one_mulVec, dotProduct_sub,
        dotProduct_smul, hψ, smul_eq_mul, mul_one]
    have hadd_val : dotProduct (star ψ)
        ((((2 * Real.sqrt 2 : ℝ) : ℂ) • (1 : Matrix ι ι ℂ) + chshOp A₀ A₁ B₀ B₁) *ᵥ ψ) =
        ((2 * Real.sqrt 2 : ℝ) : ℂ) + dotProduct (star ψ) (chshOp A₀ A₁ B₀ B₁ *ᵥ ψ) := by
      rw [Matrix.add_mulVec, Matrix.smul_mulVec, Matrix.one_mulVec, dotProduct_add,
        dotProduct_smul, hψ, smul_eq_mul, mul_one]
    rw [hsub_val] at hm
    rw [hadd_val] at hp
    simp only [Complex.sub_im, Complex.sub_re, Complex.add_re, Complex.ofReal_im, Complex.ofReal_re] at hm hp
    refine ⟨by linarith, abs_le.mpr ⟨by linarith, by linarith⟩⟩
  exact ⟨hsos_minus, hsos_plus, hbound⟩

/-- Concrete optimal CHSH unit vectors for the Bell spin-singlet `2√2` witness. -/
def chshA0 : Fin 3 → ℝ := ![0, 0, 1]
def chshA1 : Fin 3 → ℝ := ![1, 0, 0]
def chshB0 : Fin 3 → ℝ := ![-(1 / Real.sqrt 2), 0, -(1 / Real.sqrt 2)]
def chshB1 : Fin 3 → ℝ := ![1 / Real.sqrt 2, 0, -(1 / Real.sqrt 2)]

/-- **Explicit Quantum Bell-Singlet CHSH Violation Witness (`S = 2√2 > 2`):**
The four observables `A_x = σ(a_x) ⊗ₖ I₂`, `B_y = I₂ ⊗ₖ σ(b_y)` satisfy all Tsirelson hypotheses
(commuting Hermitian involutions on `Fin 2 × Fin 2`), and on the normalized `SU(2)`-invariant Bell
singlet `|Ψ⁻⟩` attain exact CHSH expectation `2√2 > 2` (saturating Tsirelson's bound and violating
every classical LHV ceiling `|S| ≤ 2`). -/
theorem bellSinglet_chsh_optimal_witness :
    let A₀ := kron2 (pauliVec chshA0) 1
    let A₁ := kron2 (pauliVec chshA1) 1
    let B₀ := kron2 1 (pauliVec chshB0)
    let B₁ := kron2 1 (pauliVec chshB1)
    (∑ μ : Fin 3, chshA0 μ ^ 2 = 1) ∧ (∑ μ : Fin 3, chshA1 μ ^ 2 = 1) ∧
    (∑ μ : Fin 3, chshB0 μ ^ 2 = 1) ∧ (∑ μ : Fin 3, chshB1 μ ^ 2 = 1) ∧
    A₀ᴴ = A₀ ∧ A₁ᴴ = A₁ ∧ B₀ᴴ = B₀ ∧ B₁ᴴ = B₁ ∧
    A₀ * A₀ = 1 ∧ A₁ * A₁ = 1 ∧ B₀ * B₀ = 1 ∧ B₁ * B₁ = 1 ∧
    A₀ * B₀ = B₀ * A₀ ∧ A₀ * B₁ = B₁ * A₀ ∧ A₁ * B₀ = B₀ * A₁ ∧ A₁ * B₁ = B₁ * A₁ ∧
    dotProduct (star bellSinglet) (chshOp A₀ A₁ B₀ B₁ *ᵥ bellSinglet) = ((2 * Real.sqrt 2 : ℝ) : ℂ) ∧
    (2 : ℝ) < 2 * Real.sqrt 2 := by
  have hsq2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hsqrt2_ne : Real.sqrt 2 ≠ 0 := Real.sqrt_ne_zero'.mpr (by norm_num)
  have huA0 : ∑ μ : Fin 3, chshA0 μ ^ 2 = 1 := by simp [chshA0, Fin.sum_univ_three]
  have huA1 : ∑ μ : Fin 3, chshA1 μ ^ 2 = 1 := by simp [chshA1, Fin.sum_univ_three]
  have huB0 : ∑ μ : Fin 3, chshB0 μ ^ 2 = 1 := by
    simp [chshB0, Fin.sum_univ_three]; field_simp [hsqrt2_ne]; norm_num
  have huB1 : ∑ μ : Fin 3, chshB1 μ ^ 2 = 1 := by
    simp [chshB1, Fin.sum_univ_three]; field_simp [hsqrt2_ne]; norm_num
  have hk_mul : ∀ (P Q R S : Matrix (Fin 2) (Fin 2) ℂ),
      kron2 P Q * kron2 R S = kron2 (P * R) (Q * S) := by
    intro P Q R S
    exact (Matrix.mul_kronecker_mul P R Q S).symm
  have hk_one : kron2 (1 : Matrix (Fin 2) (Fin 2) ℂ) 1 = 1 := by
    ext ⟨i, j⟩ ⟨k, l⟩
    simp [kron2, Matrix.kroneckerMap_apply, Matrix.one_apply, Prod.ext_iff]
    split_ifs <;> simp_all
  have hk_conj : ∀ (P Q : Matrix (Fin 2) (Fin 2) ℂ),
      (kron2 P Q)ᴴ = kron2 Pᴴ Qᴴ := by
    intro P Q
    ext ⟨i, j⟩ ⟨k, l⟩
    simp [kron2, Matrix.conjTranspose_apply, Matrix.kroneckerMap_apply]
  have hA0H : (kron2 (pauliVec chshA0) 1)ᴴ = kron2 (pauliVec chshA0) 1 := by
    rw [hk_conj, (pauliVec_properties chshA0).1, Matrix.conjTranspose_one]
  have hA1H : (kron2 (pauliVec chshA1) 1)ᴴ = kron2 (pauliVec chshA1) 1 := by
    rw [hk_conj, (pauliVec_properties chshA1).1, Matrix.conjTranspose_one]
  have hB0H : (kron2 1 (pauliVec chshB0))ᴴ = kron2 1 (pauliVec chshB0) := by
    rw [hk_conj, Matrix.conjTranspose_one, (pauliVec_properties chshB0).1]
  have hB1H : (kron2 1 (pauliVec chshB1))ᴴ = kron2 1 (pauliVec chshB1) := by
    rw [hk_conj, Matrix.conjTranspose_one, (pauliVec_properties chshB1).1]
  have hA0sq : kron2 (pauliVec chshA0) 1 * kron2 (pauliVec chshA0) 1 = 1 := by
    rw [hk_mul, (pauliVec_properties chshA0).2.1, huA0]; simp [hk_one]
  have hA1sq : kron2 (pauliVec chshA1) 1 * kron2 (pauliVec chshA1) 1 = 1 := by
    rw [hk_mul, (pauliVec_properties chshA1).2.1, huA1]; simp [hk_one]
  have hB0sq : kron2 1 (pauliVec chshB0) * kron2 1 (pauliVec chshB0) = 1 := by
    rw [hk_mul, (pauliVec_properties chshB0).2.1, huB0]; simp [hk_one]
  have hB1sq : kron2 1 (pauliVec chshB1) * kron2 1 (pauliVec chshB1) = 1 := by
    rw [hk_mul, (pauliVec_properties chshB1).2.1, huB1]; simp [hk_one]
  have hcomm : ∀ (P Q : Matrix (Fin 2) (Fin 2) ℂ),
      kron2 P 1 * kron2 1 Q = kron2 1 Q * kron2 P 1 := by
    intro P Q; rw [hk_mul, hk_mul, mul_one, one_mul, mul_one, one_mul]
  have hval : dotProduct (star bellSinglet)
      (chshOp (kron2 (pauliVec chshA0) 1) (kron2 (pauliVec chshA1) 1)
              (kron2 1 (pauliVec chshB0)) (kron2 1 (pauliVec chshB1)) *ᵥ bellSinglet) =
      ((2 * Real.sqrt 2 : ℝ) : ℂ) := by
    unfold chshOp
    have hm : ∀ (a b : Fin 3 → ℝ),
        kron2 (pauliVec a) 1 * kron2 1 (pauliVec b) = kron2 (pauliVec a) (pauliVec b) := by
      intro a b; rw [hk_mul, mul_one, one_mul]
    rw [hm, hm, hm, hm, Matrix.sub_mulVec, Matrix.add_mulVec, Matrix.add_mulVec,
      dotProduct_sub, dotProduct_add, dotProduct_add,
      bellSinglet_norm_su2_invariance_and_correlation.2.2,
      bellSinglet_norm_su2_invariance_and_correlation.2.2,
      bellSinglet_norm_su2_invariance_and_correlation.2.2,
      bellSinglet_norm_su2_invariance_and_correlation.2.2]
    have hd00 : ∑ μ : Fin 3, chshA0 μ * chshB0 μ = -(1 / Real.sqrt 2) := by
      simp [chshA0, chshB0, Fin.sum_univ_three]
    have hd01 : ∑ μ : Fin 3, chshA0 μ * chshB1 μ = -(1 / Real.sqrt 2) := by
      simp [chshA0, chshB1, Fin.sum_univ_three]
    have hd10 : ∑ μ : Fin 3, chshA1 μ * chshB0 μ = -(1 / Real.sqrt 2) := by
      simp [chshA1, chshB0, Fin.sum_univ_three]
    have hd11 : ∑ μ : Fin 3, chshA1 μ * chshB1 μ = 1 / Real.sqrt 2 := by
      simp [chshA1, chshB1, Fin.sum_univ_three]
    rw [hd00, hd01, hd10, hd11]
    simp only [Complex.ofReal_neg, neg_neg, sub_neg_eq_add, ← Complex.ofReal_add]
    congr 1
    field_simp [hsqrt2_ne]
    rw [hsq2]; ring
  have hgt2 : (2 : ℝ) < 2 * Real.sqrt 2 := by
    have h1 : (1 : ℝ) < Real.sqrt 2 := by
      have : (1 : ℝ) ^ 2 < Real.sqrt 2 ^ 2 := by rw [hsq2]; norm_num
      nlinarith [Real.sqrt_nonneg 2]
    linarith
  exact ⟨huA0, huA1, huB0, huB1, hA0H, hA1H, hB0H, hB1H,
    hA0sq, hA1sq, hB0sq, hB1sq,
    hcomm _ _, hcomm _ _, hcomm _ _, hcomm _ _, hval, hgt2⟩

/-- **Explicit Tsirelson Saturation Bridge:** Applying `tsirelson_sos_upper_bound` directly to the
two-qubit Bell-singlet optimal witness `(A₀, A₁, B₀, B₁)` certifies that `bellSinglet` attains the
exact finite-dimensional Tsirelson ceiling `2√2` while every normalized two-qubit state `ψ` satisfies
`|(⟨ψ, ℬ_opt ψ⟩).re| ≤ 2√2`. -/
theorem bellSinglet_chsh_saturates_tsirelson :
    let A₀ := kron2 (pauliVec chshA0) 1
    let A₁ := kron2 (pauliVec chshA1) 1
    let B₀ := kron2 1 (pauliVec chshB0)
    let B₁ := kron2 1 (pauliVec chshB1)
    (dotProduct (star bellSinglet) (chshOp A₀ A₁ B₀ B₁ *ᵥ bellSinglet)).re = 2 * Real.sqrt 2 ∧
    ∀ ψ : Fin 2 × Fin 2 → ℂ, dotProduct (star ψ) ψ = 1 →
      |(dotProduct (star ψ) (chshOp A₀ A₁ B₀ B₁ *ᵥ ψ)).re| ≤ 2 * Real.sqrt 2 := by
  have hw := bellSinglet_chsh_optimal_witness
  dsimp only at hw ⊢
  rcases hw with ⟨_, _, _, _, hA0H, hA1H, hB0H, hB1H, hA0sq, hA1sq, hB0sq, hB1sq,
    hc00, hc01, hc10, hc11, hval, _⟩
  refine ⟨by rw [hval]; simp, fun ψ hψ => ?_⟩
  exact ((tsirelson_sos_upper_bound _ _ _ _ hA0H hA1H hB0H hB1H
    hA0sq hA1sq hB0sq hB1sq hc00 hc01 hc10 hc11).2.2 ψ hψ).2

/-- **Explicit Bell–CHSH No-Go Bridge:** No local, measurement-independent (setting-independent `μ`)
probability-measure hidden-variable model `(Λ, μ, A₀, A₁, B₀, B₁)` with `|A_x|, |B_y| ≤ 1` and
integrable products can reproduce the Bell spin-singlet CHSH expectation `2√2`. -/
theorem no_measure_lhv_reproduces_singlet_chsh
    {Λ : Type*} [MeasurableSpace Λ] (μ : Measure Λ) [IsProbabilityMeasure μ]
    (A₀ A₁ B₀ B₁ : Λ → ℝ)
    (hA₀ : ∀ l, |A₀ l| ≤ 1) (hA₁ : ∀ l, |A₁ l| ≤ 1)
    (hB₀ : ∀ l, |B₀ l| ≤ 1) (hB₁ : ∀ l, |B₁ l| ≤ 1)
    (hi00 : Integrable (fun l => A₀ l * B₀ l) μ)
    (hi01 : Integrable (fun l => A₀ l * B₁ l) μ)
    (hi10 : Integrable (fun l => A₁ l * B₀ l) μ)
    (hi11 : Integrable (fun l => A₁ l * B₁ l) μ) :
    (∫ l, A₀ l * B₀ l ∂μ) + (∫ l, A₀ l * B₁ l ∂μ) +
      (∫ l, A₁ l * B₀ l ∂μ) - (∫ l, A₁ l * B₁ l ∂μ) ≠ 2 * Real.sqrt 2 := by
  intro heq
  have hle := chsh_measure_lhv_bound μ A₀ A₁ B₀ B₁ hA₀ hA₁ hB₀ hB₁ hi00 hi01 hi10 hi11
  rcases bellSinglet_chsh_optimal_witness with
    ⟨_, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, hgt⟩
  rw [heq, abs_of_nonneg (by positivity)] at hle
  linarith

/-- **Master Packaged Theorem 1 (Module 36 — Bell–CHSH, Spin-Singlet Violation & Tsirelson SOS):**
Unifies:
- **(1a)** Pointwise, finite-ensemble, and continuous probability-measure classical LHV bounds
  `|S| ≤ 2` (with sharpness witness `chshCombo 1 1 1 1 = 2`);
- **(1b)** Pauli Bloch observable properties (`pauliVec` built on `Dirac.lean`), Bell spin-singlet
  unit norm, exact global `SU(2)` invariance `(U ⊗ₖ U) |Ψ⁻⟩ = |Ψ⁻⟩`, exact correlation law `-a · b`,
  and optimal CHSH violation witness attaining `2√2 > 2`;
- **(1c)** Universal finite-dimensional Tsirelson operator SOS identities and pure-state bound
  `|(⟨ψ, ℬ ψ⟩).re| ≤ 2√2` with `(⟨ψ, ℬ ψ⟩).im = 0` on ANY finite basis `ι`. -/
theorem bell_chsh_lhv_bound_singlet_violation_and_tsirelson_sos :
    -- (1a) Classical LHV Bell-CHSH ceiling |S| <= 2 (pointwise, finite, continuous probability measure)
    ((∀ a₀ a₁ b₀ b₁ : ℝ, |a₀| ≤ 1 → |a₁| ≤ 1 → |b₀| ≤ 1 → |b₁| ≤ 1 →
        |chshCombo a₀ a₁ b₀ b₁| ≤ 2) ∧
     chshCombo 1 1 1 1 = 2 ∧
     (∀ (Λ : Type) [Fintype Λ] (p : Λ → ℝ), (∀ l, 0 ≤ p l) → (∑ l, p l = 1) →
       ∀ (A₀ A₁ B₀ B₁ : Λ → ℝ),
         (∀ l, |A₀ l| ≤ 1) → (∀ l, |A₁ l| ≤ 1) → (∀ l, |B₀ l| ≤ 1) → (∀ l, |B₁ l| ≤ 1) →
         |(∑ l, p l * A₀ l * B₀ l) + (∑ l, p l * A₀ l * B₁ l) +
          (∑ l, p l * A₁ l * B₀ l) - (∑ l, p l * A₁ l * B₁ l)| ≤ 2) ∧
     (∀ (Λ : Type) [MeasurableSpace Λ] (μ : Measure Λ) [IsProbabilityMeasure μ]
       (A₀ A₁ B₀ B₁ : Λ → ℝ),
       (∀ l, |A₀ l| ≤ 1) → (∀ l, |A₁ l| ≤ 1) → (∀ l, |B₀ l| ≤ 1) → (∀ l, |B₁ l| ≤ 1) →
       Integrable (fun l => A₀ l * B₀ l) μ → Integrable (fun l => A₀ l * B₁ l) μ →
       Integrable (fun l => A₁ l * B₀ l) μ → Integrable (fun l => A₁ l * B₁ l) μ →
       |(∫ l, A₀ l * B₀ l ∂μ) + (∫ l, A₀ l * B₁ l ∂μ) +
        (∫ l, A₁ l * B₀ l ∂μ) - (∫ l, A₁ l * B₁ l ∂μ)| ≤ 2)) ∧
    -- (1b) Quantum two-qubit Pauli observables, SU(2)-invariant Bell singlet, -a·b law & 2√2 violation
    ((∀ v : Fin 3 → ℝ,
        (pauliVec v)ᴴ = pauliVec v ∧
        pauliVec v * pauliVec v = (((∑ μ : Fin 3, v μ ^ 2 : ℝ) : ℂ)) • (1 : Matrix (Fin 2) (Fin 2) ℂ) ∧
        (pauliVec v).trace = 0) ∧
     dotProduct (star bellSinglet) bellSinglet = 1 ∧
     (∀ U : Matrix.specialUnitaryGroup (Fin 2) ℂ,
       kron2 U.1 U.1 *ᵥ bellSinglet = bellSinglet) ∧
     (∀ a b : Fin 3 → ℝ,
       dotProduct (star bellSinglet) (kron2 (pauliVec a) (pauliVec b) *ᵥ bellSinglet) =
         -((∑ μ : Fin 3, a μ * b μ : ℝ) : ℂ)) ∧
     (let A₀ := kron2 (pauliVec chshA0) 1
      let A₁ := kron2 (pauliVec chshA1) 1
      let B₀ := kron2 1 (pauliVec chshB0)
      let B₁ := kron2 1 (pauliVec chshB1)
      (∑ μ : Fin 3, chshA0 μ ^ 2 = 1) ∧ (∑ μ : Fin 3, chshA1 μ ^ 2 = 1) ∧
      (∑ μ : Fin 3, chshB0 μ ^ 2 = 1) ∧ (∑ μ : Fin 3, chshB1 μ ^ 2 = 1) ∧
      A₀ᴴ = A₀ ∧ A₁ᴴ = A₁ ∧ B₀ᴴ = B₀ ∧ B₁ᴴ = B₁ ∧
      A₀ * A₀ = 1 ∧ A₁ * A₁ = 1 ∧ B₀ * B₀ = 1 ∧ B₁ * B₁ = 1 ∧
      A₀ * B₀ = B₀ * A₀ ∧ A₀ * B₁ = B₁ * A₀ ∧ A₁ * B₀ = B₀ * A₁ ∧ A₁ * B₁ = B₁ * A₁ ∧
      dotProduct (star bellSinglet) (chshOp A₀ A₁ B₀ B₁ *ᵥ bellSinglet) = ((2 * Real.sqrt 2 : ℝ) : ℂ) ∧
      (2 : ℝ) < 2 * Real.sqrt 2)) ∧
    -- (1c) Universal finite-dimensional Tsirelson SOS upper bound |⟨ψ, ℬ ψ⟩| ≤ 2√2
    (∀ (ι : Type) [Fintype ι] [DecidableEq ι] (A₀ A₁ B₀ B₁ : Matrix ι ι ℂ),
      A₀ᴴ = A₀ → A₁ᴴ = A₁ → B₀ᴴ = B₀ → B₁ᴴ = B₁ →
      A₀ * A₀ = 1 → A₁ * A₁ = 1 → B₀ * B₀ = 1 → B₁ * B₁ = 1 →
      A₀ * B₀ = B₀ * A₀ → A₀ * B₁ = B₁ * A₀ → A₁ * B₀ = B₀ * A₁ → A₁ * B₁ = B₁ * A₁ →
      let c : ℂ := ((1 / Real.sqrt 2 : ℝ) : ℂ)
      let R₁ := c • (A₀ + A₁) - B₀
      let R₂ := c • (A₀ - A₁) - B₁
      let S₁ := c • (A₀ + A₁) + B₀
      let S₂ := c • (A₀ - A₁) + B₁
      (((2 * Real.sqrt 2 : ℝ) : ℂ) • (1 : Matrix ι ι ℂ) - chshOp A₀ A₁ B₀ B₁ =
        c • (R₁ᴴ * R₁ + R₂ᴴ * R₂)) ∧
      (((2 * Real.sqrt 2 : ℝ) : ℂ) • (1 : Matrix ι ι ℂ) + chshOp A₀ A₁ B₀ B₁ =
        c • (S₁ᴴ * S₁ + S₂ᴴ * S₂)) ∧
      (∀ ψ : ι → ℂ, dotProduct (star ψ) ψ = 1 →
        (dotProduct (star ψ) (chshOp A₀ A₁ B₀ B₁ *ᵥ ψ)).im = 0 ∧
        |(dotProduct (star ψ) (chshOp A₀ A₁ B₀ B₁ *ᵥ ψ)).re| ≤ 2 * Real.sqrt 2)) := by
  refine ⟨⟨chsh_pointwise_bound, by unfold chshCombo; norm_num, ?_, ?_⟩,
    ⟨pauliVec_properties, bellSinglet_norm_su2_invariance_and_correlation.1,
     bellSinglet_norm_su2_invariance_and_correlation.2.1,
     bellSinglet_norm_su2_invariance_and_correlation.2.2,
     bellSinglet_chsh_optimal_witness⟩,
    fun ι _ _ A₀ A₁ B₀ B₁ => tsirelson_sos_upper_bound A₀ A₁ B₀ B₁⟩
  · intro Λ _ p hp hsum A₀ A₁ B₀ B₁ hA₀ hA₁ hB₀ hB₁
    exact chsh_finite_lhv_bound p hp hsum A₀ A₁ B₀ B₁ hA₀ hA₁ hB₀ hB₁
  · intro Λ _ μ _ A₀ A₁ B₀ B₁ hA₀ hA₁ hB₀ hB₁ hi00 hi01 hi10 hi11
    exact chsh_measure_lhv_bound μ A₀ A₁ B₀ B₁ hA₀ hA₁ hB₀ hB₁ hi00 hi01 hi10 hi11

end BellChshAndTsirelson

/-! ## Part 2: Continuous Surjective Double Cover `unitary ℍ ≅ SU(2) → SO(3)` & `4π` Spinor Path -/

section SpinDoubleCover

/-- Pure-imaginary quaternion embedding `ℝ³ ↪ Im(ℍ)`, `v ↦ v₀ i + v₁ j + v₂ k`. -/
def imQuat (v : Fin 3 → ℝ) : ℍ :=
  ⟨0, v 0, v 1, v 2⟩

lemma imQuat_injective : Function.Injective imQuat := by
  intro u v h
  ext μ
  fin_cases μ
  · exact congrArg QuaternionAlgebra.imI h
  · exact congrArg QuaternionAlgebra.imJ h
  · exact congrArg QuaternionAlgebra.imK h

/-- Explicit homogeneous `3 × 3` adjoint matrix `R(q)` associated with quaternion `q = w + x i + y j + z k`,
satisfying `q * imQuat v * star q = imQuat (quatToSO3Mat q *ᵥ v)` identically for EVERY `q : ℍ`,
with `R(star q) = R(q)ᵀ` and `det R(q) = (normSq q)³`. -/
def quatToSO3Mat (q : ℍ) : Matrix (Fin 3) (Fin 3) ℝ :=
  !![q.re ^ 2 + q.imI ^ 2 - q.imJ ^ 2 - q.imK ^ 2, 2 * (q.imI * q.imJ - q.re * q.imK), 2 * (q.imI * q.imK + q.re * q.imJ);
     2 * (q.imI * q.imJ + q.re * q.imK), q.re ^ 2 - q.imI ^ 2 + q.imJ ^ 2 - q.imK ^ 2, 2 * (q.imJ * q.imK - q.re * q.imI);
     2 * (q.imI * q.imK - q.re * q.imJ), 2 * (q.imJ * q.imK + q.re * q.imI), q.re ^ 2 - q.imI ^ 2 - q.imJ ^ 2 + q.imK ^ 2]

/-- Exact quaternion conjugation identity on pure-imaginary quaternions (holds for ALL `q : ℍ`!). -/
theorem quat_conj_imQuat (q : ℍ) (v : Fin 3 → ℝ) :
    q * imQuat v * star q = imQuat (quatToSO3Mat q *ᵥ v) := by
  apply Quaternion.ext <;>
    simp [imQuat, quatToSO3Mat, Matrix.mulVec, dotProduct, Fin.sum_univ_three,
      Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul] <;>
    ring

lemma quatToSO3Mat_one : quatToSO3Mat (1 : ℍ) = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [quatToSO3Mat]

lemma quatToSO3Mat_star (q : ℍ) : quatToSO3Mat (star q) = (quatToSO3Mat q)ᵀ := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [quatToSO3Mat] <;> ring

lemma quatToSO3Mat_mul (p q : ℍ) : quatToSO3Mat (p * q) = quatToSO3Mat p * quatToSO3Mat q := by
  have hmv : ∀ v : Fin 3 → ℝ,
      quatToSO3Mat (p * q) *ᵥ v = (quatToSO3Mat p * quatToSO3Mat q) *ᵥ v := by
    intro v
    apply imQuat_injective
    rw [← quat_conj_imQuat (p * q) v, ← Matrix.mulVec_mulVec, ← quat_conj_imQuat p, ← quat_conj_imQuat q]
    simp [star_mul, mul_assoc]
  ext i j
  have hcol := congr_fun (hmv (Pi.single j 1)) i
  simpa [Matrix.mulVec_single] using hcol

lemma quatToSO3Mat_det (q : ℍ) : (quatToSO3Mat q).det = Quaternion.normSq q ^ 3 := by
  rw [Matrix.det_fin_three]
  simp [quatToSO3Mat, Quaternion.normSq_def']
  ring

/-- Every unit quaternion maps into the genuine special orthogonal group `SO(3)`. -/
theorem quatToSO3Mat_mem_SO3 (q : ℍ) (hq : Quaternion.normSq q = 1) :
    quatToSO3Mat q ∈ Matrix.specialOrthogonalGroup (Fin 3) ℝ := by
  rw [Matrix.mem_specialOrthogonalGroup_iff, Matrix.mem_orthogonalGroup_iff']
  refine ⟨?_, ?_⟩
  · rw [← quatToSO3Mat_star, ← quatToSO3Mat_mul, Quaternion.star_mul_self, hq,
      Quaternion.coe_one, quatToSO3Mat_one]
  · rw [quatToSO3Mat_det, hq]; norm_num

/-- **Canonical Unit-Quaternion Adjoint Homomorphism `quatToSO3 : unitary ℍ →* SO(3)`.** -/
def quatToSO3 : unitary ℍ →* Matrix.specialOrthogonalGroup (Fin 3) ℝ where
  toFun u := ⟨quatToSO3Mat u.1, quatToSO3Mat_mem_SO3 u.1 (Quaternion.normSq_eq_one_of_mem_unitary u.2)⟩
  map_one' := Subtype.ext quatToSO3Mat_one
  map_mul' u w := Subtype.ext (quatToSO3Mat_mul u.1 w.1)

/-- Continuity of `quatToSO3 : unitary ℍ → SO(3)`. -/
theorem continuous_quatToSO3 : Continuous quatToSO3 := by
  refine Continuous.subtype_mk ?_ _
  refine continuous_matrix fun i j => ?_
  have hre : Continuous (fun u : unitary ℍ => u.1.re) :=
    Quaternion.continuous_re.comp continuous_subtype_val
  have hi : Continuous (fun u : unitary ℍ => u.1.imI) :=
    Quaternion.continuous_imI.comp continuous_subtype_val
  have hj : Continuous (fun u : unitary ℍ => u.1.imJ) :=
    Quaternion.continuous_imJ.comp continuous_subtype_val
  have hk : Continuous (fun u : unitary ℍ => u.1.imK) :=
    Quaternion.continuous_imK.comp continuous_subtype_val
  fin_cases i <;> fin_cases j <;>
    simp only [quatToSO3Mat, Matrix.of_apply, Matrix.cons_val'] <;>
    fun_prop

/-- **Exact Kernel `= {1, -1}` of `quatToSO3 : unitary ℍ →* SO(3)`:**
`quatToSO3 u = 1 ↔ u.1 = 1 ∨ u.1 = -1` (where `(-1 : ℍ) ∈ unitary ℍ` and `(-1 : ℍ) ≠ 1`),
and two unit quaternions induce the same rotation iff `u.1 = w.1 ∨ u.1 = -w.1`. -/
theorem quatToSO3_kernel_and_fibers :
    ((-1 : ℍ) ∈ unitary ℍ) ∧
    (∀ u : unitary ℍ, quatToSO3 u = 1 ↔ u.1 = 1 ∨ u.1 = -1) ∧
    (∀ u w : unitary ℍ, quatToSO3 u = quatToSO3 w ↔ u.1 = w.1 ∨ u.1 = -w.1) ∧
    ((-1 : ℍ) ≠ 1) := by
  have hneg_mem : (-1 : ℍ) ∈ unitary ℍ := by
    rw [Unitary.mem_iff]; simp
  have hker : ∀ u : unitary ℍ, quatToSO3 u = 1 ↔ u.1 = 1 ∨ u.1 = -1 := by
    intro u
    have hu : Quaternion.normSq u.1 = 1 := Quaternion.normSq_eq_one_of_mem_unitary u.2
    have hnorm : u.1.re ^ 2 + u.1.imI ^ 2 + u.1.imJ ^ 2 + u.1.imK ^ 2 = 1 := by
      simpa [Quaternion.normSq_def'] using hu
    constructor
    · intro h1
      have hm : quatToSO3Mat u.1 = 1 := congrArg Subtype.val h1
      have h00 : (quatToSO3Mat u.1) 0 0 = 1 := by rw [hm]; simp
      have h11 : (quatToSO3Mat u.1) 1 1 = 1 := by rw [hm]; simp
      have h22 : (quatToSO3Mat u.1) 2 2 = 1 := by rw [hm]; simp
      change u.1.re ^ 2 + u.1.imI ^ 2 - u.1.imJ ^ 2 - u.1.imK ^ 2 = 1 at h00
      change u.1.re ^ 2 - u.1.imI ^ 2 + u.1.imJ ^ 2 - u.1.imK ^ 2 = 1 at h11
      change u.1.re ^ 2 - u.1.imI ^ 2 - u.1.imJ ^ 2 + u.1.imK ^ 2 = 1 at h22
      have hi0 : u.1.imI = 0 := by nlinarith
      have hj0 : u.1.imJ = 0 := by nlinarith
      have hk0 : u.1.imK = 0 := by nlinarith
      have hre_sq : u.1.re ^ 2 = 1 := by nlinarith
      rcases sq_eq_one_iff.mp hre_sq with hpos | hneg
      · left; apply Quaternion.ext <;> simp [hpos, hi0, hj0, hk0]
      · right; apply Quaternion.ext <;> simp [hneg, hi0, hj0, hk0]
    · intro h
      apply Subtype.ext
      change quatToSO3Mat u.1 = 1
      rcases h with h1 | hm1
      · rw [h1, quatToSO3Mat_one]
      · rw [hm1]; ext i j; fin_cases i <;> fin_cases j <;> simp [quatToSO3Mat]
  have hfib : ∀ u w : unitary ℍ, quatToSO3 u = quatToSO3 w ↔ u.1 = w.1 ∨ u.1 = -w.1 := by
    intro u w
    have hiff : quatToSO3 u = quatToSO3 w ↔ quatToSO3 (u * w⁻¹) = 1 := by
      constructor
      · intro h; rw [map_mul, map_inv, h, mul_inv_cancel]
      · intro h
        have := congrArg (· * quatToSO3 w) h
        rw [map_mul, map_inv, inv_mul_cancel_right, one_mul] at this
        exact this
    rw [hiff, hker (u * w⁻¹)]
    have hmul_val : (u * w⁻¹).1 = u.1 * star w.1 := rfl
    have hw_inv : w.1 * star w.1 = 1 := w.2.2
    have hstar_w : star w.1 * w.1 = 1 := w.2.1
    rw [hmul_val]
    constructor
    · rintro (h | h)
      · left; calc u.1 = u.1 * (star w.1 * w.1) := by rw [hstar_w, mul_one]
          _ = (u.1 * star w.1) * w.1 := by rw [mul_assoc]
          _ = w.1 := by rw [h, one_mul]
      · right; calc u.1 = u.1 * (star w.1 * w.1) := by rw [hstar_w, mul_one]
          _ = (u.1 * star w.1) * w.1 := by rw [mul_assoc]
          _ = -w.1 := by rw [h, neg_one_mul]
    · rintro (h | h)
      · left; rw [h, hw_inv]
      · right; rw [h, neg_mul, hw_inv]
  have hne : (-1 : ℍ) ≠ 1 := by
    intro h
    have := congrArg QuaternionAlgebra.re h
    norm_num at this
  exact ⟨hneg_mem, hker, hfib, hne⟩

/-- Helper: every point `(c, s)` on the unit circle `S¹` is `(cos θ, sin θ)` for `θ = Complex.arg ⟨c, s⟩`. -/
lemma exists_angle_cos_sin (c s : ℝ) (hcs : c ^ 2 + s ^ 2 = 1) :
    ∃ θ : ℝ, Real.cos θ = c ∧ Real.sin θ = s := by
  let z : ℂ := ⟨c, s⟩
  have hns : Complex.normSq z = 1 := by
    simp only [z, Complex.normSq_apply]; nlinarith
  have hnorm : ‖z‖ = 1 := by
    rw [Complex.norm_def, hns, Real.sqrt_one]
  have hne : z ≠ 0 := by
    intro h0; rw [h0, norm_zero] at hnorm; norm_num at hnorm
  refine ⟨z.arg, ?_, ?_⟩
  · rw [Complex.cos_arg hne, hnorm, div_one]
  · rw [Complex.sin_arg, hnorm, div_one]

/-- Unit quaternion generating rotation by angle `θ` around the `k`-axis (`i`/`j` plane):
`q_k(θ) = cos(θ/2) + sin(θ/2) k`. -/
def quatRotK (θ : ℝ) : unitary ℍ :=
  ⟨⟨Real.cos (θ / 2), 0, 0, Real.sin (θ / 2)⟩, by
    rw [Unitary.mem_iff]
    have hns : Quaternion.normSq (⟨Real.cos (θ / 2), 0, 0, Real.sin (θ / 2)⟩ : ℍ) = 1 := by
      simp only [Quaternion.normSq_def']; linarith [Real.cos_sq_add_sin_sq (θ / 2)]
    exact ⟨by rw [Quaternion.star_mul_self, hns]; exact Quaternion.coe_one,
           by rw [Quaternion.self_mul_star, hns]; exact Quaternion.coe_one⟩⟩

/-- Unit quaternion generating rotation by angle `θ` around the `j`-axis (`k`/`i` plane):
`q_j(θ) = cos(θ/2) + sin(θ/2) j`. -/
def quatRotJ (θ : ℝ) : unitary ℍ :=
  ⟨⟨Real.cos (θ / 2), 0, Real.sin (θ / 2), 0⟩, by
    rw [Unitary.mem_iff]
    have hns : Quaternion.normSq (⟨Real.cos (θ / 2), 0, Real.sin (θ / 2), 0⟩ : ℍ) = 1 := by
      simp only [Quaternion.normSq_def']; linarith [Real.cos_sq_add_sin_sq (θ / 2)]
    exact ⟨by rw [Quaternion.star_mul_self, hns]; exact Quaternion.coe_one,
           by rw [Quaternion.self_mul_star, hns]; exact Quaternion.coe_one⟩⟩

/-- Standard right-handed `z`-axis (`k`-axis) rotation matrix `rotZMat θ ∈ SO(3)`. -/
def rotZMat (θ : ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  !![Real.cos θ, -Real.sin θ, 0;
     Real.sin θ,  Real.cos θ, 0;
     0,           0,          1]

/-- Standard right-handed `y`-axis (`j`-axis) rotation matrix `rotYMat θ ∈ SO(3)`. -/
def rotYMat (θ : ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  !![ Real.cos θ, 0, Real.sin θ;
      0,          1, 0;
     -Real.sin θ, 0, Real.cos θ]

lemma quatToSO3_rotK (θ : ℝ) : (quatToSO3 (quatRotK θ)).1 = rotZMat θ := by
  have hc : Real.cos θ = Real.cos (θ / 2) ^ 2 - Real.sin (θ / 2) ^ 2 := by
    have h2 : θ = 2 * (θ / 2) := by ring
    conv_lhs => rw [h2]
    exact Real.cos_two_mul' (θ / 2)
  have hs : Real.sin θ = 2 * Real.sin (θ / 2) * Real.cos (θ / 2) := by
    have h2 : θ = 2 * (θ / 2) := by ring
    conv_lhs => rw [h2]
    exact Real.sin_two_mul (θ / 2)
  have h1 : Real.cos (θ / 2) ^ 2 + Real.sin (θ / 2) ^ 2 = 1 := Real.cos_sq_add_sin_sq (θ / 2)
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [quatToSO3, quatToSO3Mat, quatRotK, rotZMat, hc, hs, h1] <;> ring

lemma quatToSO3_rotJ (θ : ℝ) : (quatToSO3 (quatRotJ θ)).1 = rotYMat θ := by
  have hc : Real.cos θ = Real.cos (θ / 2) ^ 2 - Real.sin (θ / 2) ^ 2 := by
    have h2 : θ = 2 * (θ / 2) := by ring
    conv_lhs => rw [h2]
    exact Real.cos_two_mul' (θ / 2)
  have hs : Real.sin θ = 2 * Real.sin (θ / 2) * Real.cos (θ / 2) := by
    have h2 : θ = 2 * (θ / 2) := by ring
    conv_lhs => rw [h2]
    exact Real.sin_two_mul (θ / 2)
  have h1 : Real.cos (θ / 2) ^ 2 + Real.sin (θ / 2) ^ 2 = 1 := Real.cos_sq_add_sin_sq (θ / 2)
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [quatToSO3, quatToSO3Mat, quatRotJ, rotYMat, hc, hs, h1] <;> ring

/-- **Explicit Pole-Safe Surjectivity of `quatToSO3 : unitary ℍ →* SO(3)` (ZYZ Euler Factorization):**
Every `R ∈ SO(3)` is the image `quatToSO3 u` of a unit quaternion `u ∈ unitary ℍ`. -/
theorem quatToSO3_surjective : Function.Surjective quatToSO3 := by
  intro R
  -- Step 1: Extract the third column v = R e₂ (unit vector in ℝ³)
  have hRT : R.1ᵀ * R.1 = 1 :=
    (Matrix.mem_orthogonalGroup_iff' (Fin 3) ℝ).mp (Matrix.mem_specialOrthogonalGroup_iff.mp R.2).1
  have hv_unit : R.1 0 2 ^ 2 + R.1 1 2 ^ 2 + R.1 2 2 ^ 2 = 1 := by
    have h22 := congrFun (congrFun hRT 2) 2
    simp only [Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_three, Matrix.one_apply_eq] at h22
    nlinarith
  -- Step 2: Find q₁ = quatRotK α so (quatToSO3 q₁ * R) e₂ = ![r, 0, R 2 2] with r = √(v₀² + v₁²) ≥ 0
  set r := Real.sqrt (R.1 0 2 ^ 2 + R.1 1 2 ^ 2)
  have hr_sq : r ^ 2 = R.1 0 2 ^ 2 + R.1 1 2 ^ 2 := Real.sq_sqrt (by positivity)
  have hstep1 : ∃ q₁ : unitary ℍ,
      (quatToSO3 q₁ * R).1 0 2 = r ∧ (quatToSO3 q₁ * R).1 1 2 = 0 ∧ (quatToSO3 q₁ * R).1 2 2 = R.1 2 2 := by
    by_cases hr0 : r = 0
    · refine ⟨1, ?_, ?_, ?_⟩
      · have h0 : R.1 0 2 = 0 := by nlinarith
        simp [hr0, h0]
      · have h1 : R.1 1 2 = 0 := by nlinarith
        simp [h1]
      · simp
    · have hcs : (R.1 0 2 / r) ^ 2 + (-(R.1 1 2 / r)) ^ 2 = 1 := by
        field_simp [hr0]; linarith
      obtain ⟨α, hcosα, hsinα⟩ := exists_angle_cos_sin (R.1 0 2 / r) (-(R.1 1 2 / r)) hcs
      refine ⟨quatRotK α, ?_, ?_, ?_⟩
      · change ((quatToSO3 (quatRotK α)).1 * R.1) 0 2 = r
        rw [quatToSO3_rotK]
        simp [rotZMat, Matrix.mul_apply, Fin.sum_univ_three, hcosα, hsinα]
        field_simp [hr0]; linarith
      · change ((quatToSO3 (quatRotK α)).1 * R.1) 1 2 = 0
        rw [quatToSO3_rotK]
        simp [rotZMat, Matrix.mul_apply, Fin.sum_univ_three, hcosα, hsinα]
        field_simp [hr0]; ring
      · change ((quatToSO3 (quatRotK α)).1 * R.1) 2 2 = R.1 2 2
        rw [quatToSO3_rotK]
        simp [rotZMat, Matrix.mul_apply, Fin.sum_univ_three]
  obtain ⟨q₁, h10, h11, h12⟩ := hstep1
  -- Step 3: Find q₂ = quatRotJ β rotating ![r, 0, R 2 2] to ![0, 0, 1]
  have hcs2 : R.1 2 2 ^ 2 + (-r) ^ 2 = 1 := by linarith
  obtain ⟨β, hcosβ, hsinβ⟩ := exists_angle_cos_sin (R.1 2 2) (-r) hcs2
  set T : Matrix.specialOrthogonalGroup (Fin 3) ℝ := quatToSO3 q₁ * R
  let S : Matrix.specialOrthogonalGroup (Fin 3) ℝ := quatToSO3 (quatRotJ β * q₁) * R
  have hS_col2 : S.1 0 2 = 0 ∧ S.1 1 2 = 0 ∧ S.1 2 2 = 1 := by
    have hSmul : S.1 = (quatToSO3 (quatRotJ β)).1 * T.1 := by
      simp [S, T, map_mul, mul_assoc]
    rw [hSmul, quatToSO3_rotJ]
    refine ⟨?_, ?_, ?_⟩
    · simp [rotYMat, Matrix.mul_apply, Fin.sum_univ_three, h10, h12, hcosβ, hsinβ]
      ring
    · simp [rotYMat, Matrix.mul_apply, Fin.sum_univ_three, h11]
    · simp [rotYMat, Matrix.mul_apply, Fin.sum_univ_three, h10, h12, hcosβ, hsinβ]
      linarith
  -- Step 4: Since S ∈ SO(3) fixes e₂, S is an exact z-axis rotation rotZMat γ
  have hS_orthL : S.1ᵀ * S.1 = 1 :=
    (Matrix.mem_orthogonalGroup_iff' (Fin 3) ℝ).mp (Matrix.mem_specialOrthogonalGroup_iff.mp S.2).1
  have hS_orthR : S.1 * S.1ᵀ = 1 :=
    (Matrix.mem_orthogonalGroup_iff (Fin 3) ℝ).mp (Matrix.mem_specialOrthogonalGroup_iff.mp S.2).1
  have hS_det : S.1.det = 1 := (Matrix.mem_specialOrthogonalGroup_iff.mp S.2).2
  have hS_row2 : S.1 2 0 = 0 ∧ S.1 2 1 = 0 := by
    have h22 := congrFun (congrFun hS_orthR 2) 2
    simp only [Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_three,
      Matrix.one_apply_eq, hS_col2.2.2] at h22
    exact ⟨by nlinarith, by nlinarith⟩
  have hS00_sq : S.1 0 0 ^ 2 + S.1 1 0 ^ 2 = 1 := by
    have h00 := congrFun (congrFun hS_orthL 0) 0
    simp only [Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_three,
      Matrix.one_apply_eq, hS_row2.1] at h00
    nlinarith
  have hS01_eq : S.1 0 1 = -S.1 1 0 ∧ S.1 1 1 = S.1 0 0 := by
    have h01 := congrFun (congrFun hS_orthL 0) 1
    simp only [Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_three, hS_row2.1, hS_row2.2] at h01
    have h01' : S.1 0 0 * S.1 0 1 + S.1 1 0 * S.1 1 1 = 0 := by
      simpa using h01
    have hdet' : S.1 0 0 * S.1 1 1 - S.1 0 1 * S.1 1 0 = 1 := by
      rw [Matrix.det_fin_three, hS_col2.1, hS_col2.2.1, hS_col2.2.2, hS_row2.1, hS_row2.2] at hS_det
      linarith
    have h1 : (S.1 0 1 + S.1 1 0) * (S.1 0 0 ^ 2 + S.1 1 0 ^ 2) = 0 := by
      linear_combination S.1 0 0 * h01' - S.1 1 0 * hdet' + S.1 1 0 * hS00_sq
    have h2 : (S.1 1 1 - S.1 0 0) * (S.1 0 0 ^ 2 + S.1 1 0 ^ 2) = 0 := by
      linear_combination S.1 1 0 * h01' + S.1 0 0 * hdet' - S.1 0 0 * hS00_sq
    rw [hS00_sq, mul_one] at h1 h2
    exact ⟨by linarith, by linarith⟩
  obtain ⟨γ, hcosγ, hsinγ⟩ := exists_angle_cos_sin (S.1 0 0) (S.1 1 0) hS00_sq
  have hS_eq : quatToSO3 (quatRotK γ) = S := by
    apply Subtype.ext
    rw [quatToSO3_rotK]
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [rotZMat, hcosγ, hsinγ, hS_col2.1, hS_col2.2.1, hS_col2.2.2,
        hS_row2.1, hS_row2.2, hS01_eq.1, hS01_eq.2]
  -- Step 5: Invert (quatRotJ β * q₁) to recover u with quatToSO3 u = R
  refine ⟨(quatRotJ β * q₁)⁻¹ * quatRotK γ, ?_⟩
  rw [map_mul, hS_eq]
  change quatToSO3 (quatRotJ β * q₁)⁻¹ * (quatToSO3 (quatRotJ β * q₁) * R) = R
  rw [← mul_assoc, ← map_mul, inv_mul_cancel, map_one, one_mul]

/-- Involution matrix `P = swap(x ↔ z)` matching `QuaternionSU2.toMatrixℂ`'s basis convention
(`i ↦ i σ_z`, `j ↦ i σ_y`, `k ↦ i σ_x`). -/
def swapXZMat : Matrix (Fin 3) (Fin 3) ℝ :=
  !![0, 0, 1; 0, 1, 0; 1, 0, 0]

lemma swapXZMat_sq : swapXZMat * swapXZMat = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [swapXZMat, Matrix.mul_apply, Fin.sum_univ_three]

lemma swapXZMat_transpose : swapXZMatᵀ = swapXZMat := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [swapXZMat]

lemma swapXZMat_det : swapXZMat.det = -1 := by
  simp [swapXZMat, Matrix.det_fin_three]

/-- Exact algebra bridge between `Foundation.Upstream.QuaternionSU2.toMatrixℂ` and `pauliVec`:
`Complex.I • pauliVec v = Quaternion.toMatrixℂ (imQuat (swapXZMat *ᵥ v))`. -/
lemma I_smul_pauliVec_eq_toMatrixℂ (v : Fin 3 → ℝ) :
    Complex.I • pauliVec v = Quaternion.toMatrixℂ (imQuat (swapXZMat *ᵥ v)) := by
  rw [pauliVec_eq_matrix]
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Quaternion.toMatrixℂ_apply, Quaternion.toMatrixℂFun, imQuat, swapXZMat,
      Matrix.mulVec, dotProduct, Fin.sum_univ_three, Complex.ext_iff]

/-- Clean helper extracting `toMatrixℂ (symm U) = U` directly from `unitaryMulEquivSpecialUnitaryGroup`. -/
lemma toMatrixℂ_symm_eq (U : Matrix.specialUnitaryGroup (Fin 2) ℂ) :
    Quaternion.toMatrixℂ (Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm U).1 = U.1 :=
  congrArg Subtype.val (Quaternion.unitaryMulEquivSpecialUnitaryGroup.apply_symm_apply U)

/-- **Genuine `SU(2) →* SO(3)` Pauli-Adjoint Double Cover (`su2PauliToSO3`):**
Composes `Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm` (`SU(2) ≃* unitary ℍ`), `quatToSO3`,
and `swapXZMat`-conjugation so that `U * pauliVec v * Uᴴ = pauliVec (su2PauliToSO3 U *ᵥ v)`
holds directly in standard `(x, y, z)` Pauli coordinates. -/
def su2PauliToSO3 : Matrix.specialUnitaryGroup (Fin 2) ℂ →* Matrix.specialOrthogonalGroup (Fin 3) ℝ where
  toFun U :=
    let R := (quatToSO3 (Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm U)).1
    ⟨swapXZMat * R * swapXZMat, by
      have hR := (quatToSO3 (Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm U)).2
      rw [Matrix.mem_specialOrthogonalGroup_iff, Matrix.mem_orthogonalGroup_iff'] at hR ⊢
      refine ⟨?_, ?_⟩
      · calc (swapXZMat * R * swapXZMat)ᵀ * (swapXZMat * R * swapXZMat)
            = swapXZMat * Rᵀ * (swapXZMat * swapXZMat) * R * swapXZMat := by
                simp [Matrix.transpose_mul, swapXZMat_transpose, Matrix.mul_assoc]
          _ = swapXZMat * (Rᵀ * R) * swapXZMat := by rw [swapXZMat_sq]; simp [Matrix.mul_assoc]
          _ = 1 := by rw [hR.1]; simp [swapXZMat_sq]
      · rw [Matrix.det_mul, Matrix.det_mul, swapXZMat_det, hR.2]; norm_num⟩
  map_one' := by
    apply Subtype.ext
    simp [map_one, swapXZMat_sq]
  map_mul' U V := by
    apply Subtype.ext
    simp only [map_mul, Submonoid.coe_mul]
    calc swapXZMat * ((quatToSO3 (Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm U)).1 *
            (quatToSO3 (Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm V)).1) * swapXZMat
        = swapXZMat * (quatToSO3 (Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm U)).1 *
            (swapXZMat * swapXZMat) *
            (quatToSO3 (Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm V)).1 * swapXZMat := by
              rw [swapXZMat_sq]; simp [Matrix.mul_assoc]
      _ = (swapXZMat * (quatToSO3 (Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm U)).1 * swapXZMat) *
            (swapXZMat * (quatToSO3 (Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm V)).1 * swapXZMat) := by
              simp [Matrix.mul_assoc]

/-- **Exact Pauli-Vector Adjoint Action of `SU(2)`:**
For every `U ∈ SU(2)` and `v ∈ ℝ³`, `U * σ(v) * Uᴴ = σ(su2PauliToSO3 U *ᵥ v)`. -/
theorem su2_pauli_adjoint_action (U : Matrix.specialUnitaryGroup (Fin 2) ℂ) (v : Fin 3 → ℝ) :
    U.1 * pauliVec v * U.1ᴴ = pauliVec ((su2PauliToSO3 U).1 *ᵥ v) := by
  set u := Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm U
  have hU : U.1 = Quaternion.toMatrixℂ u.1 := (toMatrixℂ_symm_eq U).symm
  have hI : Complex.I • (U.1 * pauliVec v * U.1ᴴ) =
      Complex.I • pauliVec ((su2PauliToSO3 U).1 *ᵥ v) := by
    calc Complex.I • (U.1 * pauliVec v * U.1ᴴ)
        = U.1 * (Complex.I • pauliVec v) * U.1ᴴ := by simp
      _ = Quaternion.toMatrixℂ u.1 * Quaternion.toMatrixℂ (imQuat (swapXZMat *ᵥ v)) *
            Quaternion.toMatrixℂ (star u.1) := by
            rw [hU, Quaternion.toMatrixℂ_conjTranspose, I_smul_pauliVec_eq_toMatrixℂ]
      _ = Quaternion.toMatrixℂ (u.1 * imQuat (swapXZMat *ᵥ v) * star u.1) := by simp [map_mul]
      _ = Quaternion.toMatrixℂ (imQuat ((quatToSO3 u).1 *ᵥ (swapXZMat *ᵥ v))) := by
            rw [quat_conj_imQuat u.1]; rfl
      _ = Quaternion.toMatrixℂ (imQuat (swapXZMat *ᵥ ((su2PauliToSO3 U).1 *ᵥ v))) := by
            have hmv : swapXZMat *ᵥ ((su2PauliToSO3 U).1 *ᵥ v) = (quatToSO3 u).1 *ᵥ (swapXZMat *ᵥ v) := by
              change swapXZMat *ᵥ ((swapXZMat * (quatToSO3 u).1 * swapXZMat) *ᵥ v) =
                (quatToSO3 u).1 *ᵥ (swapXZMat *ᵥ v)
              rw [Matrix.mulVec_mulVec, ← Matrix.mul_assoc, ← Matrix.mul_assoc, swapXZMat_sq,
                one_mul, Matrix.mulVec_mulVec]
            rw [hmv]
      _ = Complex.I • pauliVec ((su2PauliToSO3 U).1 *ᵥ v) := (I_smul_pauliVec_eq_toMatrixℂ _).symm
  exact smul_right_injective _ Complex.I_ne_zero hI

/-- Continuity of `su2PauliToSO3 : SU(2) →* SO(3)`. -/
theorem continuous_su2PauliToSO3 : Continuous su2PauliToSO3 := by
  have hsymm_cont : Continuous (fun U : Matrix.specialUnitaryGroup (Fin 2) ℂ =>
      (Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm U).1) := by
    let q1 : ℍ := 1
    let qI : ℍ := ⟨0, 1, 0, 0⟩
    let qJ : ℍ := ⟨0, 0, 1, 0⟩
    let qK : ℍ := ⟨0, 0, 0, 1⟩
    have hformula : ∀ U : Matrix.specialUnitaryGroup (Fin 2) ℂ,
        (Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm U).1 =
          (U.1 0 0).re • q1 + (U.1 0 0).im • qI + (U.1 0 1).re • qJ + (U.1 0 1).im • qK := by
      intro U
      have hU : Quaternion.toMatrixℂ (Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm U).1 = U.1 :=
        toMatrixℂ_symm_eq U
      have h00 : (⟨(Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm U).1.re,
                    (Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm U).1.imI⟩ : ℂ) = U.1 0 0 :=
        congrFun (congrFun hU 0) 0
      have h01 : (⟨(Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm U).1.imJ,
                    (Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm U).1.imK⟩ : ℂ) = U.1 0 1 :=
        congrFun (congrFun hU 0) 1
      have hre : (Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm U).1.re = (U.1 0 0).re :=
        congrArg Complex.re h00
      have himI : (Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm U).1.imI = (U.1 0 0).im :=
        congrArg Complex.im h00
      have himJ : (Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm U).1.imJ = (U.1 0 1).re :=
        congrArg Complex.re h01
      have himK : (Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm U).1.imK = (U.1 0 1).im :=
        congrArg Complex.im h01
      apply Quaternion.ext <;> simp [q1, qI, qJ, qK, hre, himI, himJ, himK]
    have heq : (fun U : Matrix.specialUnitaryGroup (Fin 2) ℂ =>
        (Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm U).1) =
        fun U => (U.1 0 0).re • q1 + (U.1 0 0).im • qI + (U.1 0 1).re • qJ + (U.1 0 1).im • qK :=
      funext hformula
    rw [heq]
    have hc00 : Continuous (fun U : Matrix.specialUnitaryGroup (Fin 2) ℂ => U.1 0 0) :=
      (continuous_apply 0).comp ((continuous_apply 0).comp continuous_subtype_val)
    have hc01 : Continuous (fun U : Matrix.specialUnitaryGroup (Fin 2) ℂ => U.1 0 1) :=
      (continuous_apply 1).comp ((continuous_apply 0).comp continuous_subtype_val)
    have h1 : Continuous (fun U : Matrix.specialUnitaryGroup (Fin 2) ℂ => (U.1 0 0).re) :=
      Complex.continuous_re.comp hc00
    have h2 : Continuous (fun U : Matrix.specialUnitaryGroup (Fin 2) ℂ => (U.1 0 0).im) :=
      Complex.continuous_im.comp hc00
    have h3 : Continuous (fun U : Matrix.specialUnitaryGroup (Fin 2) ℂ => (U.1 0 1).re) :=
      Complex.continuous_re.comp hc01
    have h4 : Continuous (fun U : Matrix.specialUnitaryGroup (Fin 2) ℂ => (U.1 0 1).im) :=
      Complex.continuous_im.comp hc01
    exact (((h1.smul continuous_const).add (h2.smul continuous_const)).add
      (h3.smul continuous_const)).add (h4.smul continuous_const)
  have hsymm_sub : Continuous (Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm :
      Matrix.specialUnitaryGroup (Fin 2) ℂ → unitary ℍ) :=
    Continuous.subtype_mk hsymm_cont _
  have hR_cont : Continuous (fun U : Matrix.specialUnitaryGroup (Fin 2) ℂ =>
      (quatToSO3 (Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm U)).1) :=
    continuous_subtype_val.comp (continuous_quatToSO3.comp hsymm_sub)
  refine Continuous.subtype_mk ?_ _
  exact (continuous_const.mul hR_cont).mul continuous_const

/-- **Surjectivity, Exact Kernel `{1, -1}`, & Antipodal Fibers of `su2PauliToSO3 : SU(2) →* SO(3)`:** -/
theorem su2PauliToSO3_surjective_and_kernel :
    Function.Surjective su2PauliToSO3 ∧
    (∀ U : Matrix.specialUnitaryGroup (Fin 2) ℂ,
      su2PauliToSO3 U = 1 ↔ U.1 = 1 ∨ U.1 = -1) ∧
    (∀ U V : Matrix.specialUnitaryGroup (Fin 2) ℂ,
      su2PauliToSO3 U = su2PauliToSO3 V ↔ U.1 = V.1 ∨ U.1 = -V.1) ∧
    ((-1 : Matrix (Fin 2) (Fin 2) ℂ) ≠ 1) := by
  have hsurj : Function.Surjective su2PauliToSO3 := by
    intro R
    let R' : Matrix.specialOrthogonalGroup (Fin 3) ℝ := ⟨swapXZMat * R.1 * swapXZMat, by
      have hR := R.2
      rw [Matrix.mem_specialOrthogonalGroup_iff, Matrix.mem_orthogonalGroup_iff'] at hR ⊢
      refine ⟨?_, ?_⟩
      · calc (swapXZMat * R.1 * swapXZMat)ᵀ * (swapXZMat * R.1 * swapXZMat)
            = swapXZMat * R.1ᵀ * (swapXZMat * swapXZMat) * R.1 * swapXZMat := by
                simp [Matrix.transpose_mul, swapXZMat_transpose, Matrix.mul_assoc]
          _ = swapXZMat * (R.1ᵀ * R.1) * swapXZMat := by rw [swapXZMat_sq]; simp [Matrix.mul_assoc]
          _ = 1 := by rw [hR.1]; simp [swapXZMat_sq]
      · rw [Matrix.det_mul, Matrix.det_mul, swapXZMat_det, hR.2]; norm_num⟩
    obtain ⟨u, hu⟩ := quatToSO3_surjective R'
    refine ⟨Quaternion.unitaryMulEquivSpecialUnitaryGroup u, ?_⟩
    apply Subtype.ext
    change swapXZMat * (quatToSO3 (Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm
      (Quaternion.unitaryMulEquivSpecialUnitaryGroup u))).1 * swapXZMat = R.1
    rw [MulEquiv.symm_apply_apply, hu]
    change swapXZMat * (swapXZMat * R.1 * swapXZMat) * swapXZMat = R.1
    rw [← Matrix.mul_assoc, ← Matrix.mul_assoc, swapXZMat_sq, one_mul, Matrix.mul_assoc,
      swapXZMat_sq, mul_one]
  have hker : ∀ U : Matrix.specialUnitaryGroup (Fin 2) ℂ,
      su2PauliToSO3 U = 1 ↔ U.1 = 1 ∨ U.1 = -1 := by
    intro U
    set u := Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm U
    have hU : U.1 = Quaternion.toMatrixℂ u.1 := (toMatrixℂ_symm_eq U).symm
    have hconj1 : su2PauliToSO3 U = 1 ↔ quatToSO3 u = 1 := by
      constructor
      · intro h1
        have hm : swapXZMat * (quatToSO3 u).1 * swapXZMat = 1 := congrArg Subtype.val h1
        apply Subtype.ext
        calc (quatToSO3 u).1 = swapXZMat * (swapXZMat * (quatToSO3 u).1 * swapXZMat) * swapXZMat := by
              rw [← Matrix.mul_assoc, ← Matrix.mul_assoc, swapXZMat_sq, one_mul,
                Matrix.mul_assoc, swapXZMat_sq, mul_one]
          _ = swapXZMat * 1 * swapXZMat := by rw [hm]
          _ = 1 := by rw [mul_one, swapXZMat_sq]
      · intro h1
        apply Subtype.ext
        change swapXZMat * (quatToSO3 u).1 * swapXZMat = 1
        rw [h1]; simp [swapXZMat_sq]
    rw [hconj1, quatToSO3_kernel_and_fibers.2.1 u, hU]
    constructor
    · rintro (h | h)
      · left; rw [h, map_one]
      · right; rw [h, map_neg, map_one]
    · rintro (h | h)
      · left; exact Quaternion.toMatrixℂ_injective (by rw [h, map_one])
      · right; exact Quaternion.toMatrixℂ_injective (by rw [h, map_neg, map_one])
  have hfiber : ∀ U V : Matrix.specialUnitaryGroup (Fin 2) ℂ,
      su2PauliToSO3 U = su2PauliToSO3 V ↔ U.1 = V.1 ∨ U.1 = -V.1 := by
    intro U V
    have hinv : su2PauliToSO3 U = su2PauliToSO3 V ↔ su2PauliToSO3 (U * V⁻¹) = 1 := by
      rw [map_mul, map_inv, mul_inv_eq_one]
    rw [hinv, hker (U * V⁻¹)]
    have hmul : (U * V⁻¹).1 = U.1 * V⁻¹.1 := rfl
    have hVinvV : V⁻¹.1 * V.1 = 1 := congrArg Subtype.val (inv_mul_cancel V)
    have hVVinv : V.1 * V⁻¹.1 = 1 := congrArg Subtype.val (mul_inv_cancel V)
    rw [hmul]
    constructor
    · rintro (h | h)
      · left
        calc U.1 = U.1 * (V⁻¹.1 * V.1) := by rw [hVinvV, mul_one]
          _ = (U.1 * V⁻¹.1) * V.1 := by rw [Matrix.mul_assoc]
          _ = V.1 := by rw [h, one_mul]
      · right
        calc U.1 = U.1 * (V⁻¹.1 * V.1) := by rw [hVinvV, mul_one]
          _ = (U.1 * V⁻¹.1) * V.1 := by rw [Matrix.mul_assoc]
          _ = -V.1 := by rw [h, neg_mul, one_mul]
    · rintro (h | h)
      · left; rw [h, hVVinv]
      · right; rw [h, neg_mul, hVVinv]
  have hne : (-1 : Matrix (Fin 2) (Fin 2) ℂ) ≠ 1 := by
    intro h
    have := congrFun (congrFun h 0) 0
    simp at this
    norm_num at this
  exact ⟨hsurj, hker, hfiber, hne⟩

/-- Continuous 1-parameter `SU(2)` spin-1/2 `z`-rotation path `spinZ θ ∈ SU(2)`,
constructed from `q_z(θ) = cos(θ/2) - sin(θ/2) i ∈ unitary ℍ` (matching `diag(e^{-iθ/2}, e^{iθ/2})`). -/
def spinZQuat (θ : ℝ) : unitary ℍ :=
  ⟨⟨Real.cos (θ / 2), -Real.sin (θ / 2), 0, 0⟩, by
    rw [Unitary.mem_iff]
    have hns : Quaternion.normSq (⟨Real.cos (θ / 2), -Real.sin (θ / 2), 0, 0⟩ : ℍ) = 1 := by
      simp only [Quaternion.normSq_def']; linarith [Real.cos_sq_add_sin_sq (θ / 2)]
    exact ⟨by rw [Quaternion.star_mul_self, hns]; exact Quaternion.coe_one,
           by rw [Quaternion.self_mul_star, hns]; exact Quaternion.coe_one⟩⟩

def spinZ (θ : ℝ) : Matrix.specialUnitaryGroup (Fin 2) ℂ :=
  Quaternion.unitaryMulEquivSpecialUnitaryGroup (spinZQuat θ)

/-- **Continuous `2π` Sign-Flip / `4π` Return Spin-1/2 Path Theorem:**
Along the continuous loop `θ ↦ spinZ θ ∈ SU(2)`:
1. `Continuous spinZ` and `(spinZ 0).1 = 1`;
2. `(su2PauliToSO3 (spinZ θ)).1 = rotZMat θ` (exact right-handed spatial `z`-rotation by `θ`);
3. At `θ = 2π` (a full `360°` spatial rotation): `(su2PauliToSO3 (spinZ (2 * π))).1 = 1` YET
   `(spinZ (2 * π)).1 = -1` (flipping every spinor `ψ ↦ -ψ`);
4. At `θ = 4π` (a full `720°` double rotation): `(spinZ (4 * π)).1 = 1`. -/
theorem spinZ_double_cover_4pi_path :
    Continuous spinZ ∧
    (spinZ 0).1 = 1 ∧
    (∀ θ : ℝ, (su2PauliToSO3 (spinZ θ)).1 = rotZMat θ) ∧
    (su2PauliToSO3 (spinZ (2 * Real.pi))).1 = 1 ∧
    (spinZ (2 * Real.pi)).1 = -1 ∧
    (∀ ψ : Fin 2 → ℂ, (spinZ (2 * Real.pi)).1 *ᵥ ψ = -ψ) ∧
    (spinZ (4 * Real.pi)).1 = 1 := by
  have hcont : Continuous spinZ := by
    refine Continuous.subtype_mk ?_ _
    refine continuous_matrix fun i j => ?_
    fin_cases i <;> fin_cases j
    · have hfn : (fun θ : ℝ => (spinZ θ).1 0 0) =
          fun θ => (Real.cos (θ / 2) : ℂ) + ((-Real.sin (θ / 2) : ℝ) : ℂ) * Complex.I := by
        ext θ
        change (⟨Real.cos (θ / 2), -Real.sin (θ / 2)⟩ : ℂ) = _
        apply Complex.ext <;>
          simp only [Complex.add_re, Complex.add_im, Complex.mul_re, Complex.mul_im,
            Complex.ofReal_re, Complex.ofReal_im, Complex.I_re, Complex.I_im] <;> ring
      change Continuous (fun θ : ℝ => (spinZ θ).1 0 0)
      rw [hfn]; fun_prop
    · have hfn : (fun θ : ℝ => (spinZ θ).1 0 1) = fun _ => (0 : ℂ) := by
        ext θ; change (⟨0, 0⟩ : ℂ) = 0; apply Complex.ext <;> simp
      change Continuous (fun θ : ℝ => (spinZ θ).1 0 1)
      rw [hfn]; exact continuous_const
    · have hfn : (fun θ : ℝ => (spinZ θ).1 1 0) = fun _ => (0 : ℂ) := by
        ext θ; change (⟨-0, 0⟩ : ℂ) = 0; apply Complex.ext <;> simp
      change Continuous (fun θ : ℝ => (spinZ θ).1 1 0)
      rw [hfn]; exact continuous_const
    · have hfn : (fun θ : ℝ => (spinZ θ).1 1 1) =
          fun θ => (Real.cos (θ / 2) : ℂ) + (Real.sin (θ / 2) : ℂ) * Complex.I := by
        ext θ
        change (⟨Real.cos (θ / 2), -(-Real.sin (θ / 2))⟩ : ℂ) = _
        apply Complex.ext <;>
          simp only [Complex.add_re, Complex.add_im, Complex.mul_re, Complex.mul_im,
            Complex.ofReal_re, Complex.ofReal_im, Complex.I_re, Complex.I_im] <;> ring
      change Continuous (fun θ : ℝ => (spinZ θ).1 1 1)
      rw [hfn]; fun_prop
  have h0 : (spinZ 0).1 = 1 := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [spinZ, spinZQuat, Quaternion.unitaryMulEquivSpecialUnitaryGroup,
        Quaternion.unitaryToSpecialUnitaryGroup, Quaternion.toMatrixℂ_apply,
        Quaternion.toMatrixℂFun, Complex.ext_iff]
  have hrot : ∀ θ : ℝ, (su2PauliToSO3 (spinZ θ)).1 = rotZMat θ := by
    intro θ
    have hc : Real.cos θ = Real.cos (θ / 2) ^ 2 - Real.sin (θ / 2) ^ 2 := by
      have h2 : θ = 2 * (θ / 2) := by ring
      conv_lhs => rw [h2]; exact Real.cos_two_mul' (θ / 2)
    have hs : Real.sin θ = 2 * Real.sin (θ / 2) * Real.cos (θ / 2) := by
      have h2 : θ = 2 * (θ / 2) := by ring
      conv_lhs => rw [h2]; exact Real.sin_two_mul (θ / 2)
    have h1 : Real.cos (θ / 2) ^ 2 + Real.sin (θ / 2) ^ 2 = 1 := Real.cos_sq_add_sin_sq (θ / 2)
    have hsymm : Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm (spinZ θ) = spinZQuat θ :=
      MulEquiv.symm_apply_apply _ _
    change swapXZMat * (quatToSO3 (Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm (spinZ θ))).1 * swapXZMat =
      rotZMat θ
    rw [hsymm]
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [swapXZMat, quatToSO3, quatToSO3Mat, spinZQuat, rotZMat, Matrix.mul_apply,
        Fin.sum_univ_three, hc, hs, h1] <;> ring
  have h2pi_so3 : (su2PauliToSO3 (spinZ (2 * Real.pi))).1 = 1 := by
    rw [hrot]
    ext i j; fin_cases i <;> fin_cases j <;> simp [rotZMat]
  have h2pi_su2 : (spinZ (2 * Real.pi)).1 = -1 := by
    ext i j
    have hhalf : 2 * Real.pi / 2 = Real.pi := by ring
    fin_cases i <;> fin_cases j <;>
      simp [spinZ, spinZQuat, Quaternion.unitaryMulEquivSpecialUnitaryGroup,
        Quaternion.unitaryToSpecialUnitaryGroup, Quaternion.toMatrixℂ_apply,
        Quaternion.toMatrixℂFun, hhalf, Complex.ext_iff]
  have h2pi_flip : ∀ ψ : Fin 2 → ℂ, (spinZ (2 * Real.pi)).1 *ᵥ ψ = -ψ := by
    intro ψ; rw [h2pi_su2, Matrix.neg_mulVec, Matrix.one_mulVec]
  have h4pi_su2 : (spinZ (4 * Real.pi)).1 = 1 := by
    ext i j
    have hhalf : 4 * Real.pi / 2 = 2 * Real.pi := by ring
    fin_cases i <;> fin_cases j <;>
      simp [spinZ, spinZQuat, Quaternion.unitaryMulEquivSpecialUnitaryGroup,
        Quaternion.unitaryToSpecialUnitaryGroup, Quaternion.toMatrixℂ_apply,
        Quaternion.toMatrixℂFun, hhalf, Complex.ext_iff]
  exact ⟨hcont, h0, hrot, h2pi_so3, h2pi_su2, h2pi_flip, h4pi_su2⟩

/-- **Master Packaged Theorem 2 (Module 36 — Continuous Surjective Double Cover `unitary ℍ ≅ SU(2) → SO(3)`):**
Unifies:
- **(2a)** Canonical unit-quaternion adjoint double cover `quatToSO3 : unitary ℍ →* SO(3)`:
  pure-imaginary conjugation identity, continuity, full surjectivity (ZYZ Euler factorization),
  exact kernel `{1, -1}` (`(-1 : ℍ) ≠ 1`), and antipodal fiber characterization;
- **(2b)** Genuine `SU(2) →* SO(3)` Pauli-adjoint double cover `su2PauliToSO3` built directly atop
  `Foundation.Upstream.QuaternionSU2.unitaryMulEquivSpecialUnitaryGroup`: exact Pauli adjoint
  action `U σ(v) Uᴴ = σ(R v)`, continuity, full surjectivity, exact kernel `{1, -1}` (`-1 ≠ 1`),
  antipodal fiber characterization, and continuous `2π` sign-flip / `4π` return spinor rotation
  path `spinZ θ`. -/
theorem su2_quaternion_so3_double_cover_kernel_surjectivity_and_spinor_rotation :
    -- (2a) Canonical unitary ℍ →* SO(3) adjoint double cover
    ((∀ (u : unitary ℍ) (v : Fin 3 → ℝ),
        u.1 * imQuat v * star u.1 = imQuat ((quatToSO3 u).1 *ᵥ v)) ∧
     Continuous quatToSO3 ∧
     Function.Surjective quatToSO3 ∧
     ((-1 : ℍ) ∈ unitary ℍ) ∧
     (∀ u : unitary ℍ, quatToSO3 u = 1 ↔ u.1 = 1 ∨ u.1 = -1) ∧
     (∀ u w : unitary ℍ, quatToSO3 u = quatToSO3 w ↔ u.1 = w.1 ∨ u.1 = -w.1) ∧
     ((-1 : ℍ) ≠ 1)) ∧
    -- (2b) Genuine SU(2) →* SO(3) Pauli-adjoint double cover & 2π/4π spinor sign-flip path
    ((∀ (U : Matrix.specialUnitaryGroup (Fin 2) ℂ) (v : Fin 3 → ℝ),
        U.1 * pauliVec v * U.1ᴴ = pauliVec ((su2PauliToSO3 U).1 *ᵥ v)) ∧
     Continuous su2PauliToSO3 ∧
     Function.Surjective su2PauliToSO3 ∧
     (∀ U : Matrix.specialUnitaryGroup (Fin 2) ℂ, su2PauliToSO3 U = 1 ↔ U.1 = 1 ∨ U.1 = -1) ∧
     (∀ U V : Matrix.specialUnitaryGroup (Fin 2) ℂ,
       su2PauliToSO3 U = su2PauliToSO3 V ↔ U.1 = V.1 ∨ U.1 = -V.1) ∧
     ((-1 : Matrix (Fin 2) (Fin 2) ℂ) ≠ 1) ∧
     Continuous spinZ ∧
     (spinZ 0).1 = 1 ∧
     (∀ θ : ℝ, (su2PauliToSO3 (spinZ θ)).1 = rotZMat θ) ∧
     (su2PauliToSO3 (spinZ (2 * Real.pi))).1 = 1 ∧
     (spinZ (2 * Real.pi)).1 = -1 ∧
     (∀ ψ : Fin 2 → ℂ, (spinZ (2 * Real.pi)).1 *ᵥ ψ = -ψ) ∧
     (spinZ (4 * Real.pi)).1 = 1) := by
  refine ⟨⟨fun u v => quat_conj_imQuat u.1 v,
    continuous_quatToSO3, quatToSO3_surjective,
    quatToSO3_kernel_and_fibers.1, quatToSO3_kernel_and_fibers.2.1,
    quatToSO3_kernel_and_fibers.2.2.1, quatToSO3_kernel_and_fibers.2.2.2⟩,
    ⟨su2_pauli_adjoint_action, continuous_su2PauliToSO3,
     su2PauliToSO3_surjective_and_kernel.1, su2PauliToSO3_surjective_and_kernel.2.1,
     su2PauliToSO3_surjective_and_kernel.2.2.1, su2PauliToSO3_surjective_and_kernel.2.2.2,
     spinZ_double_cover_4pi_path.1, spinZ_double_cover_4pi_path.2.1,
     spinZ_double_cover_4pi_path.2.2.1, spinZ_double_cover_4pi_path.2.2.2.1,
     spinZ_double_cover_4pi_path.2.2.2.2.1, spinZ_double_cover_4pi_path.2.2.2.2.2.1,
     spinZ_double_cover_4pi_path.2.2.2.2.2.2⟩⟩

end SpinDoubleCover

/-! ## Registered Rung-2 NodeMeta Entries -/

section RegisteredNodes

def node_bell_chsh_lhv_bound_singlet_violation_and_tsirelson_sos : NodeMeta :=
  { decl := ``bell_chsh_lhv_bound_singlet_violation_and_tsirelson_sos,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: classical pointwise, finite-ensemble, and general probability-measure LHV CHSH correlators; Foundation.Rung2.Dirac Pauli Bloch observables pauliVec, two-qubit Kronecker observables on Fin 2 × Fin 2, normalized SU(2)-invariant Bell singlet bellSinglet, and finite-dimensional commuting Hermitian involutions A₀, A₁, B₀, B₁ on any finite basis ι",
      "SCOPE: exact |S| ≤ 2 classical LHV bound (formally ruling out local, measurement-independent classical S¹ phase-locking accounts of 2√2 EPR correlations), exact singlet correlation -a·b, optimal 2√2 > 2 violation, and universal finite-dimensional pure-state Tsirelson SOS upper bound |⟨ψ, ℬ ψ⟩| ≤ 2√2; does NOT formalize infinite-dimensional C*-algebra GNS bounds, direct mixed density-matrix states, or loophole-free Bell test statistics"
    ],
    title := "BELL–CHSH CLASSICAL LHV CEILING (|S| ≤ 2), SU(2)-INVARIANT SPIN-SINGLET VIOLATION (2√2) & TSIRELSON SOS BOUND (|S| ≤ 2√2): proves pointwise, finite-ensemble, and continuous probability-measure LHV bounds |S| ≤ 2, proves exact Pauli Bloch algebra (on Dirac.lean), SU(2) invariance (U⊗U)|Ψ⁻⟩=|Ψ⁻⟩, exact correlation -a·b, and optimal 2√2 > 2 violation on the two-qubit Bell singlet, and proves the exact Tsirelson sum-of-squares operator identities and universal finite-dimensional pure-state ceiling |⟨ψ, ℬ ψ⟩| ≤ 2√2",
    paper := "Foundation/Rung2_Matter_3D/BellChshTsirelsonAndSpinDoubleCover.lean (Module 36, Part 1)" }

def node_su2_quaternion_so3_double_cover_kernel_surjectivity_and_spinor_rotation : NodeMeta :=
  { decl := ``su2_quaternion_so3_double_cover_kernel_surjectivity_and_spinor_rotation,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: Foundation.Upstream.QuaternionSU2 (unitary ℍ ≃* Matrix.specialUnitaryGroup (Fin 2) ℂ), pure-imaginary quaternion adjoint homomorphism quatToSO3 : unitary ℍ →* Matrix.specialOrthogonalGroup (Fin 3) ℝ, Pauli-vector adjoint homomorphism su2PauliToSO3 : SU(2) →* SO(3), and continuous 1-parameter spinor rotation path spinZ : ℝ → SU(2)",
      "SCOPE: continuous surjective group double cover unitary ℍ ≅ SU(2) → SO(3) with exact kernel {1, -1} and antipodal fibers, explicit pole-safe ZYZ Euler surjectivity, exact Pauli conjugation U σ(v) Uᴴ = σ(R v), and 2π sign-flip / 4π return spinor loop; does NOT formalize topological IsCoveringMap, π₁(SO(3)) ≅ ℤ/2ℤ, π₁(S³) = 1, relativistic 4-spinor QFT, or the spin-statistics theorem"
    ],
    title := "CONTINUOUS SURJECTIVE DOUBLE COVER unitary ℍ ≅ SU(2) → SO(3) & 4π SPINOR SIGN-FLIP PATH: proves both quatToSO3 : unitary ℍ →* SO(3) and su2PauliToSO3 : SU(2) →* SO(3) (via QuaternionSU2) are continuous surjective group homomorphisms with exact kernel {1, -1} and exact pure-imaginary / Pauli adjoint actions, and certifies the continuous 1-parameter spin-1/2 loop spinZ θ where θ = 2π yields identity in SO(3) yet -1 ≠ 1 on spinors while θ = 4π restores +1",
    paper := "Foundation/Rung2_Matter_3D/BellChshTsirelsonAndSpinDoubleCover.lean (Module 36, Part 2)" }

end RegisteredNodes

end

end Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover
