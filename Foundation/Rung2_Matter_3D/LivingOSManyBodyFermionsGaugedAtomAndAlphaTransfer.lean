/-
  Foundation/Rung2_Matter_3D/LivingOSManyBodyFermionsGaugedAtomAndAlphaTransfer.lean
  (Module 97 — Rung 2.4B: Many-Body Osterwalder–Schrader Reconstruction & Unsigned-Bosonic
   No-Go Wall, General-`M` CAR Fock Space & Exact 1-Body/2-Body Slater–Condon Recovery of
   Module 95's Complex Stiefel Functional, Compact `U(1)` Living Lattice Maxwell/Gauss/Thomson
   Principle & Unrestricted Living Electric Flux-Concentration Obstruction, Exact Relativistic
   Dirac `1s` `α_EM`-Band Sensitivity, and Strictly Irreducible `.rooted` Living OS-to-Atomic
   Substrate Bridge)

  Directly extends and connects:
    - `Foundation.Rung0.CliffordMotherPrimitive` (`traceCl02`, `complexToCl02`,
      `cliffordBond_cl02_eq_matrixBond`, `R_U1`, `R_SU2`)
    - `Foundation.Rung0.CliffordSpin10SU5AndTrialityThreeGenerations` (Module 86: `M = 5` CAR Fock
      space generalized here to arbitrary `M : ℕ`)
    - `Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler` (Module 40: `osKernel`, `osForm`,
      `os_reflection_positivity_and_tensor_factorization`, `IsValidPath`, `stepSrc`, `stepDst`)
    - `Foundation.Rung2.LivingHotSoupDerrickVirialAndSolitonEmergence` (Module 93: `E_clr`,
      `B_bag`, `K_vac`, `R_plus`, `phiPlus`, `phiPlusSlope`, `clrDriftPlus`, `K_eq`,
      `LivingSolitonEmergencePackage`)
    - `Foundation.Rung2.LivingMultiNucleonPlatonicSkyrmionsAndBindingClosure` (Module 94:
      `softeningExcess`, `softeningExcess_hasDerivAt`, `softeningExcess_deriv_nonneg`,
      `softeningExcess_deriv_pos`)
    - `Foundation.Rung2.LivingStiefelManifoldPeriodicTableAndCouplingAtlas` (Module 95:
      `realFrob`, `stiefelProj`, `electronicEnergy`, `stiefelMinEnergy`, `stiefelGroundMat`,
      `livingDielectricEnergy`, `livingDielectricEnergy_clr_lyapunov`)

  Five load-bearing theorem parts (`0 sorry`, strictly `[propext, Classical.choice, Quot.sound]`,
  `0 native_decide`, `0 set_option`, `0` custom axioms, `0` warnings):
    Part 1 (`.mathematics`): Many-Body `N`-Particle OS Reflection Positivity, Exact `S_N`
            1D-Character Dichotomy (`{χ_+, χ_-}`), Orthogonal Sector Projectors (`P_±`), and
            **No-Go Wall #1 — Exact Unsigned-Bosonic Transfer-Matrix Obstruction & Zero-PF
            Bosonic Ground-State Selection**.
    Part 2 (`.mathematics`): General-`M` Jordan–Wigner CAR Fock Space (`M = 5` matching Module 86),
            Exact Slater-Determinant Map `St(N, M) → Λ^N(ℂ^M)`, Exact Cauchy–Binet / Löwdin
            Overlap, **Exact 1-Body & 2-Body Slater–Condon Recovery of Module 95's
            `electronicEnergy h (hartreeFockL W) X`**, Rayleigh–Ritz Variational Ceiling &
            Non-Interacting Saturation, Joint Living Variational Ordering, and Reference-Subtracted
            Living Screening Sign (`ΔU_net ≥ 0`).
    Part 3 (`.mathematics`): Compact `U(1)` Covariant Hopping (`cliffordBond traceCl02`), Exact
            Discrete Gauss's Law & Fixed-Positive-Dielectric Thomson Variational Principle,
            **No-Go Wall #2 — Exact Unrestricted Living Electric Flux-Concentration Obstruction
            (`0 ≤ U_a(f_filament) ≤ C u_* B_bag a² → 0`)**, Smooth Ungauged Shared-`K_e` `O(a²)`
            Attenuation vs. Frozen 3D Lattice Coulomb Continuum Symbol (`O(a^0)`), and Exact 3D
            Naive Lattice Dirac 8-Corner Doubling vs. Wilson–Dirac 7-Doubler Mass Lift.
    Part 4 (`.mathematics`): Exact Relativistic Dirac `1s` Rationalized Binding Energy
            Monotonicity, Strict Concavity, Uniform Interval Lipschitz Bound on `[c_lo, c_hi]`,
            and Exact Fixed-`m_e c_phys²` Unit-Conversion Scaling (`Ha ∝ c⁻²`, `u_*^{a.u.} ∝ c⁵`).
    Part 5 (`.rooted`, `eft_interface_bridged`): Strictly Irreducible (`2` data / `2` proof own
            fields, zero dead fields, zero piggybacking) `LivingOSFermionicAtomicBridgePackage`
            chaining `SubstrateSpec S` + `LivingSolitonEmergencePackage S` → Slater 1-RDM
            neutrality → Thomson flux → strictly negative initial living `CliffordCLR` drift and
            free-energy descent → simultaneous constructive `O(a²)` flux-concentration ceiling →
            signed reference-subtracted screening shift, with concrete non-vacuous 2-vertex witness.
-/

import Foundation.Rung0_Substrate.CliffordMotherPrimitive
import Foundation.Rung0_Substrate.CliffordSpin10SU5AndTrialityThreeGenerations
import Foundation.Rung2_Matter_3D.LatticeYangMillsOSTensorBornAndKaehler
import Foundation.Rung2_Matter_3D.LivingStiefelManifoldPeriodicTableAndCouplingAtlas

namespace Foundation.Rung2.LivingOSManyBodyFermionsGaugedAtomAndAlphaTransfer

open scoped BigOperators Matrix ComplexConjugate ComplexOrder
open Real Finset Set Matrix Filter Topology
open Foundation.Meta
open Foundation.Rung0.CliffordMotherPrimitive
  (Q_neg traceCl02 complexToCl02 cliffordBond cliffordBond_cl02_eq_matrixBond)
open Foundation.Rung2.UnifiedPhysicsInterface (SubstrateSpec canonicalSubstrate_exists)
open Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler
  (IsValidPath stepSrc stepDst osKernel osForm
   os_reflection_positivity_and_tensor_factorization)
open Foundation.Rung2.LivingHotSoupDerrickVirialAndSolitonEmergence
  (R_plus R_plus_bounds phiPlus phiPlusSlope phiPlusSlopeDeriv phiPlusSlope_hasDerivAt
   clrDriftPlus clrDriftPlus_eq_mobility_form bondFreeEnergy e_vac K_eq K_eq_spec
   K_eq_nonneg K_eq_monotone K_eq_continuous K_eq_hasDerivAt K_vac K_vac_pos B_bag B_bag_pos
   E_clr E_clr_zero E_clr_bounds E_clr_le_bondFreeEnergy E_clr_lt_frozen_tangent s_melt
   s_melt_pos LivingSolitonEmergencePackage canonical_living_soliton_instantiation)
open Foundation.Rung2.LivingMultiNucleonPlatonicSkyrmionsAndBindingClosure
  (softeningExcess softeningExcess_zero softeningExcess_nonneg softeningExcess_pos
   softeningExcess_hasDerivAt softeningExcess_deriv_monotone softeningExcess_deriv_nonneg
   softeningExcess_deriv_pos)
open Foundation.Rung2.LivingStiefelManifoldPeriodicTableAndCouplingAtlas
  (realFrob frobNormSq stiefelProj electronicEnergy realFrob_eq_trace_re
   stiefelMinEnergy stiefelGroundMat stiefel_ky_fan_lower_bound
   livingDielectricEnergy livingDielectricEnergy_clr_lyapunov)

noncomputable section

/-! ##########################################################################################
    PART 1 — MANY-BODY `N`-PARTICLE OS REFLECTION POSITIVITY, EXACT `S_N` 1D-CHARACTER
             DICHOTOMY, SECTOR PROJECTORS & UNSIGNED-BOSONIC TRANSFER-MATRIX NO-GO WALL
    ########################################################################################## -/

section ManyBodyOSAndUnsignedNoGo

/-- `N`-particle configuration space `Ω^N = Fin N → Ω`. -/
abbrev Config (N : ℕ) (Ω : Type*) := Fin N → Ω

/-- `N`-particle complex wavefunction space `Config N Ω → ℂ`. -/
abbrev Wave (N : ℕ) (Ω : Type*) := Config N Ω → ℂ

/-- Feature matrix `A_{α, x} = √(λ_α) f_α(x)` realizing a single-site OS kernel as `Z = Aᴴ A`. -/
def osFeatureMat {Ω κ : Type*} (lam : κ → ℝ) (f : κ → Ω → ℂ) : Matrix κ Ω ℂ :=
  Matrix.of fun α x => ((Real.sqrt (lam α) : ℝ) : ℂ) * f α x

/-- Exact Gram factorization `Aᴴ * A = osKernel lam f` for `lam ≥ 0`. -/
theorem osFeatureMat_conjTranspose_mul {Ω κ : Type*} [Fintype κ]
    (lam : κ → ℝ) (hlam : ∀ α, 0 ≤ lam α) (f : κ → Ω → ℂ) :
    (osFeatureMat lam f)ᴴ * osFeatureMat lam f = osKernel lam f := by
  ext x y
  simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, osFeatureMat, osKernel,
    Matrix.of_apply, star_mul', Complex.star_def, Complex.conj_ofReal]
  refine Finset.sum_congr rfl fun α _ => ?_
  have hsq : ((Real.sqrt (lam α) : ℝ) : ℂ) * ((Real.sqrt (lam α) : ℝ) : ℂ) = (lam α : ℂ) := by
    rw [← Complex.ofReal_mul, Real.mul_self_sqrt (hlam α)]
  calc (Real.sqrt (lam α) : ℂ) * (starRingEnd ℂ) (f α x) * ((Real.sqrt (lam α) : ℂ) * f α y)
      = ((Real.sqrt (lam α) : ℂ) * (Real.sqrt (lam α) : ℂ)) *
          (starRingEnd ℂ) (f α x) * f α y := by ring
    _ = (lam α : ℂ) * (starRingEnd ℂ) (f α x) * f α y := by rw [hsq]

/-- Exact OS-to-`ℓ²` Hilbert-space isometry `⟨F, G⟩_OS = ⟨A F, A G⟩_{ℓ²(κ)}`.
(Honest scope: this maps isometrically onto `LinearMap.range A`; surjectivity onto all of
`κ → ℂ` requires a full-rank hypothesis on `A`.) -/
theorem osForm_eq_feature_inner {Ω κ : Type*} [Fintype Ω] [Fintype κ]
    (lam : κ → ℝ) (hlam : ∀ α, 0 ≤ lam α) (f : κ → Ω → ℂ) (F G : Ω → ℂ) :
    osForm (osKernel lam f) F G =
      dotProduct (star (osFeatureMat lam f *ᵥ F)) (osFeatureMat lam f *ᵥ G) := by
  unfold osForm
  rw [← osFeatureMat_conjTranspose_mul lam hlam f, ← Matrix.mulVec_mulVec,
    Matrix.dotProduct_mulVec]
  congr 1
  ext α
  simp only [Matrix.vecMul, Matrix.mulVec, dotProduct, Pi.star_apply, Matrix.conjTranspose_apply]
  rw [star_sum]
  refine Finset.sum_congr rfl fun x _ => ?_
  rw [star_mul, mul_comm]

/-- `N`-particle product OS transfer kernel `Z_N` constructed directly via Module 40's `osKernel`
on the product mode space `Fin N → κ`. -/
def osKernelN (N : ℕ) {Ω κ : Type*} [Fintype κ]
    (lam : κ → ℝ) (f : κ → Ω → ℂ) : Matrix (Config N Ω) (Config N Ω) ℂ :=
  osKernel (fun α : Fin N → κ => ∏ p : Fin N, lam (α p))
    (fun α x => ∏ p : Fin N, f (α p) (x p))

/-- Exact entrywise product factorization `osKernelN N lam f x y = ∏_p osKernel lam f (x p) (y p)`. -/
theorem osKernelN_apply_eq_prod (N : ℕ) {Ω κ : Type*} [Fintype κ]
    (lam : κ → ℝ) (f : κ → Ω → ℂ) (x y : Config N Ω) :
    osKernelN N lam f x y = ∏ p : Fin N, osKernel lam f (x p) (y p) := by
  unfold osKernelN osKernel
  simp only [Matrix.of_apply]
  rw [Fintype.prod_sum]
  refine Finset.sum_congr rfl fun α _ => ?_
  simp only [Complex.ofReal_prod, star_prod]
  rw [← Finset.prod_mul_distrib, ← Finset.prod_mul_distrib]

/-- Exact `N`-particle OS reflection positivity & PSD directly via Module 40's public
`os_reflection_positivity_and_tensor_factorization`. -/
theorem osKernelN_posSemidef_and_reflection_pos (N : ℕ) {Ω κ : Type*} [Fintype Ω] [Fintype κ]
    (lam : κ → ℝ) (hlam : ∀ α, 0 ≤ lam α) (f : κ → Ω → ℂ) :
    (osKernelN N lam f).PosSemidef ∧
    (∀ F : Wave N Ω, (osForm (osKernelN N lam f) F F).im = 0 ∧
      0 ≤ (osForm (osKernelN N lam f) F F).re) := by
  have hprod_nn : ∀ α : Fin N → κ, 0 ≤ ∏ p : Fin N, lam (α p) :=
    fun α => Finset.prod_nonneg fun p _ => hlam (α p)
  have h40 := os_reflection_positivity_and_tensor_factorization
    (Ω₁ := Config N Ω) (Ω₂ := Fin 1) (κ₁ := Fin N → κ) (κ₂ := Fin 1)
    (fun α => ∏ p : Fin N, lam (α p)) hprod_nn (fun α x => ∏ p : Fin N, f (α p) (x p))
    (fun _ => (1 : ℝ)) (fun _ => zero_le_one) (fun _ _ => (1 : ℂ))
  exact ⟨h40.1, h40.2.1⟩

/-- Left unitary slot-permutation matrix `(permMat σ *ᵥ Ψ) x = Ψ (fun p => x (σ p))` on `Config N Ω`. -/
def permMat (N : ℕ) (Ω : Type*) [DecidableEq Ω] (σ : Equiv.Perm (Fin N)) :
    Matrix (Config N Ω) (Config N Ω) ℂ :=
  Matrix.of fun x y => if y = fun p => x (σ p) then 1 else 0

lemma permMat_mulVec {N : ℕ} {Ω : Type*} [Fintype Ω] [DecidableEq Ω]
    (σ : Equiv.Perm (Fin N)) (Ψ : Wave N Ω) (x : Config N Ω) :
    (permMat N Ω σ *ᵥ Ψ) x = Ψ (fun p => x (σ p)) := by
  simp only [Matrix.mulVec, dotProduct, permMat, Matrix.of_apply, ite_mul, one_mul, zero_mul,
    Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte]

lemma permMat_one {N : ℕ} {Ω : Type*} [DecidableEq Ω] :
    permMat N Ω 1 = 1 := by
  ext x y
  simp only [permMat, Matrix.of_apply, Matrix.one_apply, Equiv.Perm.coe_one, id_eq]
  by_cases h : x = y
  · subst h; simp
  · simp [h, Ne.symm h]

lemma permMat_mul {N : ℕ} {Ω : Type*} [Fintype Ω] [DecidableEq Ω]
    (σ τ : Equiv.Perm (Fin N)) :
    permMat N Ω σ * permMat N Ω τ = permMat N Ω (σ * τ) := by
  ext x y
  simp only [Matrix.mul_apply, permMat, Matrix.of_apply, ite_mul, one_mul, zero_mul,
    Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte]
  have heq : (y = fun p => x (σ (τ p))) ↔ (y = fun p => x ((σ * τ) p)) := by
    constructor <;> (intro h; subst h; funext p; rfl)
  by_cases h : y = fun p => x ((σ * τ) p)
  · rw [if_pos (heq.mpr h), if_pos h]
  · rw [if_neg (fun h' => h (heq.mp h')), if_neg h]

lemma permMat_conjTranspose {N : ℕ} {Ω : Type*} [DecidableEq Ω]
    (σ : Equiv.Perm (Fin N)) :
    (permMat N Ω σ)ᴴ = permMat N Ω σ⁻¹ := by
  ext x y
  simp only [Matrix.conjTranspose_apply, permMat, Matrix.of_apply]
  have heq : (x = fun p => y (σ p)) ↔ (y = fun p => x (σ⁻¹ p)) := by
    constructor
    · intro h; funext p; rw [h]; simp
    · intro h; funext p; rw [h]; simp
  by_cases h : y = fun p => x (σ⁻¹ p)
  · rw [if_pos (heq.mpr h), if_pos h]; simp
  · rw [if_neg (fun h' => h (heq.mp h')), if_neg h]; simp

/-- Every `N`-particle product OS kernel `osKernelN` commutes with the full `S_N` permutation action. -/
theorem permMat_comm_osKernelN (N : ℕ) {Ω κ : Type*} [Fintype Ω] [DecidableEq Ω] [Fintype κ]
    (lam : κ → ℝ) (f : κ → Ω → ℂ) (σ : Equiv.Perm (Fin N)) :
    permMat N Ω σ * osKernelN N lam f = osKernelN N lam f * permMat N Ω σ := by
  ext x y
  simp only [Matrix.mul_apply, permMat, Matrix.of_apply]
  have hl : ∑ z : Config N Ω, (if z = fun p => x (σ p) then (1 : ℂ) else 0) * osKernelN N lam f z y =
      osKernelN N lam f (fun p => x (σ p)) y := by
    simp [Finset.sum_ite_eq']
  have hr : ∑ z : Config N Ω, osKernelN N lam f x z * (if y = fun p => z (σ p) then (1 : ℂ) else 0) =
      osKernelN N lam f x (fun p => y (σ⁻¹ p)) := by
    have hrew : ∀ z : Config N Ω, (if y = fun p => z (σ p) then (1 : ℂ) else 0) =
        (if z = fun p => y (σ⁻¹ p) then (1 : ℂ) else 0) := by
      intro z
      have heq : (y = fun p => z (σ p)) ↔ (z = fun p => y (σ⁻¹ p)) := by
        constructor
        · intro h; funext p; rw [h]; simp
        · intro h; funext p; rw [h]; simp
      by_cases hz : z = fun p => y (σ⁻¹ p)
      · rw [if_pos (heq.mpr hz), if_pos hz]
      · rw [if_neg (fun h => hz (heq.mp h)), if_neg hz]
    simp_rw [hrew]
    simp
  rw [hl, hr, osKernelN_apply_eq_prod, osKernelN_apply_eq_prod]
  refine Fintype.prod_equiv σ _ _ fun p => ?_
  simp

/-- Cast of permutation sign `Equiv.Perm.sign σ ∈ {±1}` into `ℂ`. -/
def permSignC {N : ℕ} (σ : Equiv.Perm (Fin N)) : ℂ :=
  ((Equiv.Perm.sign σ : ℤ) : ℂ)

lemma permSignC_one {N : ℕ} : permSignC (1 : Equiv.Perm (Fin N)) = 1 := by
  simp [permSignC]

lemma permSignC_mul {N : ℕ} (σ τ : Equiv.Perm (Fin N)) :
    permSignC (σ * τ) = permSignC σ * permSignC τ := by
  unfold permSignC
  rw [map_mul, Units.val_mul, Int.cast_mul]

lemma permSignC_inv {N : ℕ} (σ : Equiv.Perm (Fin N)) :
    permSignC σ⁻¹ = permSignC σ := by
  unfold permSignC
  rw [map_inv]
  rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with h | h <;> simp [h]

lemma permSignC_star {N : ℕ} (σ : Equiv.Perm (Fin N)) :
    star (permSignC σ) = permSignC σ := by
  unfold permSignC
  simp

lemma permSignC_mul_self {N : ℕ} (σ : Equiv.Perm (Fin N)) :
    permSignC σ * permSignC σ = 1 := by
  unfold permSignC
  rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with h | h <;> simp [h]

lemma permSignC_swap {N : ℕ} {a b : Fin N} (hab : a ≠ b) :
    permSignC (Equiv.swap a b) = -1 := by
  unfold permSignC
  rw [Equiv.Perm.sign_swap hab]
  simp

/-- **Exact `S_N` 1D-Character Dichotomy (`N ≥ 2`):**
every 1-dimensional complex character `χ : Equiv.Perm (Fin N) →* ℂˣ` equals EITHER the trivial
Bosonic character `χ_+ ≡ 1` OR the alternating Fermionic sign character `χ_- = sign`.
(Honest scope: this classifies 1D characters; higher-dimensional irreps of `S_N` exist for `N ≥ 3`.) -/
theorem sn_one_dim_character_dichotomy {N : ℕ} (hN : 2 ≤ N)
    (χ : Equiv.Perm (Fin N) →* ℂˣ) :
    (∀ σ, (χ σ : ℂ) = 1) ∨ (∀ σ, (χ σ : ℂ) = permSignC σ) := by
  let i0 : Fin N := ⟨0, by omega⟩
  let i1 : Fin N := ⟨1, by omega⟩
  have h01 : i0 ≠ i1 := by
    intro h
    have := congrArg Fin.val h
    simp [i0, i1] at this
  let s0 : Equiv.Perm (Fin N) := Equiv.swap i0 i1
  have hs0_sq : (χ s0 : ℂ) * (χ s0 : ℂ) = 1 := by
    have h1 : s0 * s0 = 1 := Equiv.swap_mul_self i0 i1
    have h2 : χ s0 * χ s0 = 1 := by rw [← map_mul, h1, map_one]
    simpa using congrArg Units.val h2
  have hs0_pm : (χ s0 : ℂ) = 1 ∨ (χ s0 : ℂ) = -1 := by
    have hfac : ((χ s0 : ℂ) - 1) * ((χ s0 : ℂ) + 1) = 0 := by linear_combination hs0_sq
    rcases mul_eq_zero.mp hfac with h | h
    · left; exact sub_eq_zero.mp h
    · right; exact eq_neg_of_add_eq_zero_left h
  have hswap_eq : ∀ a b : Fin N, a ≠ b → (χ (Equiv.swap a b) : ℂ) = (χ s0 : ℂ) := by
    intro a b hab
    obtain ⟨g, hg⟩ := isConj_iff.mp (Equiv.Perm.isConj_swap hab h01)
    have hmap : χ g * χ (Equiv.swap a b) * (χ g)⁻¹ = χ s0 := by
      rw [← map_mul, ← map_inv, ← map_mul, hg]
    have hcomm : χ (Equiv.swap a b) = χ s0 := by
      calc χ (Equiv.swap a b) = (χ g * (χ g)⁻¹) * χ (Equiv.swap a b) := by simp
        _ = χ g * χ (Equiv.swap a b) * (χ g)⁻¹ := by rw [mul_assoc, mul_comm (χ g)⁻¹, ← mul_assoc]
        _ = χ s0 := hmap
    exact congrArg Units.val hcomm
  rcases hs0_pm with h1 | hm1
  · left
    intro σ
    induction σ using Equiv.Perm.swap_induction_on' with
    | one => simp
    | mul_swap f a b hab ih =>
      rw [map_mul, Units.val_mul, ih, hswap_eq a b hab, h1, mul_one]
  · right
    intro σ
    induction σ using Equiv.Perm.swap_induction_on' with
    | one => simp [permSignC_one]
    | mul_swap f a b hab ih =>
      rw [map_mul, Units.val_mul, ih, hswap_eq a b hab, hm1, permSignC_mul, permSignC_swap hab]

/-- Bosonic (`signFlag = false`) and Fermionic (`signFlag = true`) orthogonal sector projectors
`P_± = (1 / N!) ∑_{σ ∈ S_N} χ_±(σ) U_σ`. -/
def sectorProj (N : ℕ) (Ω : Type*) [DecidableEq Ω] (signFlag : Bool) :
    Matrix (Config N Ω) (Config N Ω) ℂ :=
  ((N.factorial : ℝ) : ℂ)⁻¹ •
    ∑ σ : Equiv.Perm (Fin N), (if signFlag then permSignC σ else (1 : ℂ)) • permMat N Ω σ

/-- Bosonic symmetric sector projector `P_+`. -/
abbrev symProj (N : ℕ) (Ω : Type*) [DecidableEq Ω] : Matrix (Config N Ω) (Config N Ω) ℂ :=
  sectorProj N Ω false

/-- Fermionic antisymmetric sector projector `P_-`. -/
abbrev antisymProj (N : ℕ) (Ω : Type*) [DecidableEq Ω] : Matrix (Config N Ω) (Config N Ω) ℂ :=
  sectorProj N Ω true

private lemma sectorChar_mul (signFlag : Bool) {N : ℕ} (σ τ : Equiv.Perm (Fin N)) :
    (if signFlag then permSignC (σ * τ) else (1 : ℂ)) =
      (if signFlag then permSignC σ else (1 : ℂ)) * (if signFlag then permSignC τ else (1 : ℂ)) := by
  cases signFlag <;> simp [permSignC_mul]

private lemma sectorChar_inv (signFlag : Bool) {N : ℕ} (σ : Equiv.Perm (Fin N)) :
    (if signFlag then permSignC σ⁻¹ else (1 : ℂ)) = (if signFlag then permSignC σ else (1 : ℂ)) := by
  cases signFlag <;> simp [permSignC_inv]

private lemma sectorChar_star (signFlag : Bool) {N : ℕ} (σ : Equiv.Perm (Fin N)) :
    star (if signFlag then permSignC σ else (1 : ℂ)) =
      (if signFlag then permSignC σ else (1 : ℂ)) := by
  cases signFlag <;> simp [permSignC_star]

/-- Exact Hermiticity, idempotence, mutual orthogonality (`N ≥ 2`), `S_N`-commutation, and OS
reflection-positivity preservation of `symProj` (`P_+`) and `antisymProj` (`P_-`). -/
theorem sectorProj_properties {N : ℕ} {Ω : Type*} [Fintype Ω] [DecidableEq Ω] :
    (∀ b : Bool, (sectorProj N Ω b)ᴴ = sectorProj N Ω b) ∧
    (∀ b : Bool, sectorProj N Ω b * sectorProj N Ω b = sectorProj N Ω b) ∧
    (2 ≤ N → symProj N Ω * antisymProj N Ω = 0 ∧ antisymProj N Ω * symProj N Ω = 0) ∧
    (∀ (b : Bool) (H : Matrix (Config N Ω) (Config N Ω) ℂ),
      (∀ σ, permMat N Ω σ * H = H * permMat N Ω σ) →
      sectorProj N Ω b * H = H * sectorProj N Ω b) ∧
    (∀ (b : Bool) (Z : Matrix (Config N Ω) (Config N Ω) ℂ),
      Z.PosSemidef → ((sectorProj N Ω b)ᴴ * Z * sectorProj N Ω b).PosSemidef) := by
  have hfact_ne : ((N.factorial : ℝ) : ℂ) ≠ 0 := by
    exact_mod_cast Nat.factorial_ne_zero N
  have hcard : (Fintype.card (Equiv.Perm (Fin N)) : ℂ) = ((N.factorial : ℝ) : ℂ) := by
    simp [Fintype.card_perm, Fintype.card_fin]
  have hherm : ∀ b : Bool, (sectorProj N Ω b)ᴴ = sectorProj N Ω b := by
    intro b
    unfold sectorProj
    rw [Matrix.conjTranspose_smul, Complex.star_def, map_inv₀, Complex.conj_ofReal,
      Matrix.conjTranspose_sum]
    congr 1
    refine Fintype.sum_equiv (Equiv.inv (Equiv.Perm (Fin N))) _ _ fun σ => ?_
    simp only [Equiv.inv_apply, Matrix.conjTranspose_smul, permMat_conjTranspose,
      sectorChar_star, sectorChar_inv]
  have hidem : ∀ b : Bool, sectorProj N Ω b * sectorProj N Ω b = sectorProj N Ω b := by
    intro b
    unfold sectorProj
    rw [Matrix.smul_mul, Matrix.mul_smul, smul_smul, Finset.sum_mul]
    simp_rw [Finset.mul_sum, Matrix.smul_mul, Matrix.mul_smul, smul_smul, permMat_mul]
    have hinner : ∀ σ : Equiv.Perm (Fin N),
        ∑ τ : Equiv.Perm (Fin N),
          ((if b then permSignC σ else (1 : ℂ)) * (if b then permSignC τ else (1 : ℂ))) •
            permMat N Ω (σ * τ) =
        ∑ ρ : Equiv.Perm (Fin N),
          (if b then permSignC ρ else (1 : ℂ)) • permMat N Ω ρ := by
      intro σ
      refine Fintype.sum_equiv (Equiv.mulLeft σ) _ _ fun τ => ?_
      change ((if b then permSignC σ else (1 : ℂ)) * (if b then permSignC τ else (1 : ℂ))) •
          permMat N Ω (σ * τ) =
        (if b then permSignC (σ * τ) else (1 : ℂ)) • permMat N Ω (σ * τ)
      rw [sectorChar_mul]
    simp_rw [hinner]
    rw [Finset.sum_const, Finset.card_univ, ← Nat.cast_smul_eq_nsmul ℂ, hcard, smul_smul]
    have hinv : ((N.factorial : ℝ) : ℂ)⁻¹ * ((N.factorial : ℝ) : ℂ)⁻¹ * ((N.factorial : ℝ) : ℂ) =
        ((N.factorial : ℝ) : ℂ)⁻¹ := by
      field_simp [hfact_ne]
    rw [hinv]
  have horth : 2 ≤ N → symProj N Ω * antisymProj N Ω = 0 ∧ antisymProj N Ω * symProj N Ω = 0 := by
    intro hN
    let i0 : Fin N := ⟨0, by omega⟩
    let i1 : Fin N := ⟨1, by omega⟩
    have h01 : i0 ≠ i1 := by intro h; have := congrArg Fin.val h; simp [i0, i1] at this
    let s0 : Equiv.Perm (Fin N) := Equiv.swap i0 i1
    have hsum_sign : ∑ τ : Equiv.Perm (Fin N), permSignC τ = 0 := by
      have heq : ∑ τ : Equiv.Perm (Fin N), permSignC τ =
          ∑ τ : Equiv.Perm (Fin N), permSignC (s0 * τ) :=
        (Fintype.sum_equiv (Equiv.mulLeft s0) _ _ fun _ => rfl).symm
      have hneg : ∑ τ : Equiv.Perm (Fin N), permSignC (s0 * τ) =
          -(∑ τ : Equiv.Perm (Fin N), permSignC τ) := by
        rw [← Finset.sum_neg_distrib]
        refine Finset.sum_congr rfl fun τ _ => ?_
        rw [permSignC_mul, permSignC_swap h01]; ring
      have h2 : (2 : ℂ) * (∑ τ : Equiv.Perm (Fin N), permSignC τ) = 0 := by
        linear_combination heq + hneg
      exact (mul_eq_zero.mp h2).resolve_left (by norm_num)
    have hmul_zero : ∀ (b₁ b₂ : Bool), b₁ ≠ b₂ →
        sectorProj N Ω b₁ * sectorProj N Ω b₂ = 0 := by
      intro b₁ b₂ hne
      unfold sectorProj
      rw [Matrix.smul_mul, Matrix.mul_smul, smul_smul, Finset.sum_mul]
      simp_rw [Finset.mul_sum, Matrix.smul_mul, Matrix.mul_smul, smul_smul, permMat_mul]
      have hrew : ∑ σ : Equiv.Perm (Fin N), ∑ τ : Equiv.Perm (Fin N),
            ((if b₁ then permSignC σ else (1 : ℂ)) * (if b₂ then permSignC τ else (1 : ℂ))) •
              permMat N Ω (σ * τ) =
          ∑ ρ : Equiv.Perm (Fin N),
            (∑ σ : Equiv.Perm (Fin N),
              (if b₁ then permSignC σ else (1 : ℂ)) *
              (if b₂ then permSignC (σ⁻¹ * ρ) else (1 : ℂ))) • permMat N Ω ρ := by
        have hstep : ∀ σ : Equiv.Perm (Fin N),
            ∑ τ : Equiv.Perm (Fin N),
              ((if b₁ then permSignC σ else (1 : ℂ)) * (if b₂ then permSignC τ else (1 : ℂ))) •
                permMat N Ω (σ * τ) =
            ∑ ρ : Equiv.Perm (Fin N),
              ((if b₁ then permSignC σ else (1 : ℂ)) *
               (if b₂ then permSignC (σ⁻¹ * ρ) else (1 : ℂ))) • permMat N Ω ρ := by
          intro σ
          refine Fintype.sum_equiv (Equiv.mulLeft σ) _ _ fun τ => ?_
          change ((if b₁ then permSignC σ else (1 : ℂ)) * (if b₂ then permSignC τ else (1 : ℂ))) •
              permMat N Ω (σ * τ) =
            ((if b₁ then permSignC σ else (1 : ℂ)) *
             (if b₂ then permSignC (σ⁻¹ * (σ * τ)) else (1 : ℂ))) • permMat N Ω (σ * τ)
          rw [inv_mul_cancel_left]
        simp_rw [hstep]
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun ρ _ => ?_
        rw [Finset.sum_smul]
      rw [hrew]
      have hzero_coeff : ∀ ρ : Equiv.Perm (Fin N),
          ∑ σ : Equiv.Perm (Fin N),
            (if b₁ then permSignC σ else (1 : ℂ)) *
            (if b₂ then permSignC (σ⁻¹ * ρ) else (1 : ℂ)) = 0 := by
        intro ρ
        cases b₁ <;> cases b₂
        · exact absurd rfl hne
        · simp only [Bool.false_eq_true, ↓reduceIte, one_mul, permSignC_mul, permSignC_inv]
          rw [← Finset.sum_mul, hsum_sign, zero_mul]
        · simp only [↓reduceIte, Bool.false_eq_true, mul_one, hsum_sign]
        · exact absurd rfl hne
      simp only [hzero_coeff, zero_smul, Finset.sum_const_zero, smul_zero]
    exact ⟨hmul_zero false true (by decide), hmul_zero true false (by decide)⟩
  have hcomm : ∀ (b : Bool) (H : Matrix (Config N Ω) (Config N Ω) ℂ),
      (∀ σ, permMat N Ω σ * H = H * permMat N Ω σ) →
      sectorProj N Ω b * H = H * sectorProj N Ω b := by
    intro b H hH
    unfold sectorProj
    rw [Matrix.smul_mul, Matrix.mul_smul, Finset.sum_mul, Finset.mul_sum]
    congr 1
    refine Finset.sum_congr rfl fun σ _ => ?_
    rw [Matrix.smul_mul, Matrix.mul_smul, hH σ]
  have hpsd : ∀ (b : Bool) (Z : Matrix (Config N Ω) (Config N Ω) ℂ),
      Z.PosSemidef → ((sectorProj N Ω b)ᴴ * Z * sectorProj N Ω b).PosSemidef := by
    intro b Z hZ
    simpa [Matrix.mul_assoc] using hZ.conjTranspose_mul_mul_same (sectorProj N Ω b)
  exact ⟨hherm, hidem, horth, hcomm, hpsd⟩

/-- Entrywise modulus wavefunction `(|ψ|)(x) = ‖ψ x‖ ∈ ℝ_{≥ 0} ⊂ ℂ`. -/
def absWave {N : ℕ} {Ω : Type*} (ψ : Wave N Ω) : Wave N Ω :=
  fun x => ((‖ψ x‖ : ℝ) : ℂ)

lemma absWave_normSq_sum {N : ℕ} {Ω : Type*} [Fintype Ω] (ψ : Wave N Ω) :
    ∑ x : Config N Ω, Complex.normSq (absWave ψ x) = ∑ x : Config N Ω, Complex.normSq (ψ x) := by
  refine Finset.sum_congr rfl fun x _ => ?_
  simp only [absWave, Complex.normSq_ofReal]
  rw [← sq, Complex.sq_norm]

/-- Full `S_N`-symmetry of `absWave ψ` whenever `ψ` is antisymmetric under `S_N`. -/
theorem absWave_sym_of_antisym {N : ℕ} {Ω : Type*} [Fintype Ω] [DecidableEq Ω]
    (ψ : Wave N Ω)
    (hanti : ∀ σ : Equiv.Perm (Fin N), permMat N Ω σ *ᵥ ψ = permSignC σ • ψ) :
    (∀ σ : Equiv.Perm (Fin N), permMat N Ω σ *ᵥ absWave ψ = absWave ψ) ∧
    symProj N Ω *ᵥ absWave ψ = absWave ψ := by
  have hsym : ∀ σ : Equiv.Perm (Fin N), permMat N Ω σ *ᵥ absWave ψ = absWave ψ := by
    intro σ
    ext x
    rw [permMat_mulVec]
    have hx := congrFun (hanti σ) x
    rw [permMat_mulVec] at hx
    simp only [Pi.smul_apply, smul_eq_mul] at hx
    have hnorm : ‖ψ (fun p => x (σ p))‖ = ‖ψ x‖ := by
      rw [hx, norm_mul]
      unfold permSignC
      rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with h | h <;> simp [h]
    unfold absWave
    rw [hnorm]
  refine ⟨hsym, ?_⟩
  ext x
  unfold symProj sectorProj
  have hfact_ne : ((N.factorial : ℝ) : ℂ) ≠ 0 := by exact_mod_cast Nat.factorial_ne_zero N
  have hcard : (Fintype.card (Equiv.Perm (Fin N)) : ℂ) = ((N.factorial : ℝ) : ℂ) := by
    simp [Fintype.card_perm, Fintype.card_fin]
  simp only [Bool.false_eq_true, ↓reduceIte, one_smul, Matrix.smul_mulVec, Pi.smul_apply,
    smul_eq_mul]
  have hsum : (∑ σ : Equiv.Perm (Fin N), permMat N Ω σ) *ᵥ absWave ψ =
      ((N.factorial : ℝ) : ℂ) • absWave ψ := by
    ext y
    simp only [Matrix.sum_mulVec, Finset.sum_apply, hsym, Finset.sum_const, Finset.card_univ,
      nsmul_eq_mul, hcard, Pi.smul_apply, smul_eq_mul]
  rw [hsum]
  simp only [Pi.smul_apply, smul_eq_mul]
  rw [← mul_assoc, inv_mul_cancel₀ hfact_ne, one_mul]

/-- **NO-GO WALL #1 (Quantitative Exchange-Sign Penalty):**
for ANY real transfer matrix `T : Matrix (Config N Ω) (Config N Ω) ℝ` with uniform strictly
positive floor `0 < m ≤ T x y`, ANY swap `τ = Equiv.swap a b` (`a ≠ b`), and ANY `ψ : Wave N Ω`
with `permMat τ *ᵥ ψ = -ψ`:
`⟨|ψ|, T |ψ|⟩ - Re ⟨ψ, T ψ⟩ ≥ 2 m ∑_x |ψ_x|²` (strictly `> 0` whenever `ψ ≠ 0`). -/
theorem unsigned_transfer_exchange_penalty {N : ℕ} {Ω : Type*} [Fintype Ω] [DecidableEq Ω]
    (T : Matrix (Config N Ω) (Config N Ω) ℝ) {m : ℝ} (hm : 0 < m)
    (hT : ∀ x y, m ≤ T x y)
    {a b : Fin N} (_hab : a ≠ b) (ψ : Wave N Ω)
    (hanti : permMat N Ω (Equiv.swap a b) *ᵥ ψ = -ψ) :
    let Tℂ := T.map Complex.ofReal
    2 * m * ∑ x : Config N Ω, Complex.normSq (ψ x) ≤
      (dotProduct (star (absWave ψ)) (Tℂ *ᵥ absWave ψ)).re -
      (dotProduct (star ψ) (Tℂ *ᵥ ψ)).re := by
  dsimp only
  let τ : Equiv.Perm (Fin N) := Equiv.swap a b
  have hτ_inv : τ⁻¹ = τ := Equiv.swap_inv a b
  have hψτ : ∀ x : Config N Ω, ψ (fun p => x (τ p)) = -ψ x := by
    intro x
    have hx := congrFun hanti x
    rw [permMat_mulVec] at hx
    simpa [τ] using hx
  have hterm_re : ∀ x y : Config N Ω,
      (star (absWave ψ x) * ((T x y : ℂ) * absWave ψ y)).re -
      (star (ψ x) * ((T x y : ℂ) * ψ y)).re =
      T x y * (‖ψ x‖ * ‖ψ y‖ - (star (ψ x) * ψ y).re) := by
    intro x y
    simp only [absWave, Complex.star_def, Complex.conj_ofReal, ← Complex.ofReal_mul,
      Complex.ofReal_re]
    have hmul : (starRingEnd ℂ) (ψ x) * ((T x y : ℂ) * ψ y) =
        (T x y : ℂ) * ((starRingEnd ℂ) (ψ x) * ψ y) := by ring
    rw [hmul, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero]
    ring
  have hdiff : (dotProduct (star (absWave ψ)) (T.map Complex.ofReal *ᵥ absWave ψ)).re -
      (dotProduct (star ψ) (T.map Complex.ofReal *ᵥ ψ)).re =
      ∑ x : Config N Ω, ∑ y : Config N Ω, T x y * (‖ψ x‖ * ‖ψ y‖ - (star (ψ x) * ψ y).re) := by
    simp only [dotProduct, Matrix.mulVec, Matrix.map_apply, Pi.star_apply, Finset.mul_sum,
      Complex.re_sum]
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun x _ => ?_
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun y _ => hterm_re x y
  rw [hdiff]
  have hpair_nn : ∀ x y : Config N Ω, 0 ≤ T x y * (‖ψ x‖ * ‖ψ y‖ - (star (ψ x) * ψ y).re) := by
    intro x y
    have hTnn : 0 ≤ T x y := le_trans hm.le (hT x y)
    have hcs : (star (ψ x) * ψ y).re ≤ ‖ψ x‖ * ‖ψ y‖ := by
      calc (star (ψ x) * ψ y).re ≤ ‖star (ψ x) * ψ y‖ := Complex.re_le_norm _
        _ = ‖ψ x‖ * ‖ψ y‖ := by rw [norm_mul, norm_star]
    exact mul_nonneg hTnn (sub_nonneg.mpr hcs)
  have hrow : ∀ x : Config N Ω,
      2 * m * Complex.normSq (ψ x) ≤
        ∑ y : Config N Ω, T x y * (‖ψ x‖ * ‖ψ y‖ - (star (ψ x) * ψ y).re) := by
    intro x
    let xτ : Config N Ω := fun p => x (τ p)
    have hsingle : T x xτ * (‖ψ x‖ * ‖ψ xτ‖ - (star (ψ x) * ψ xτ).re) ≤
        ∑ y : Config N Ω, T x y * (‖ψ x‖ * ‖ψ y‖ - (star (ψ x) * ψ y).re) :=
      Finset.single_le_sum (fun y _ => hpair_nn x y) (Finset.mem_univ xτ)
    have heval : T x xτ * (‖ψ x‖ * ‖ψ xτ‖ - (star (ψ x) * ψ xτ).re) =
        2 * T x xτ * Complex.normSq (ψ x) := by
      change T x xτ * (‖ψ x‖ * ‖ψ (fun p => x (τ p))‖ - (star (ψ x) * ψ (fun p => x (τ p))).re) = _
      rw [hψτ x, norm_neg, mul_neg, Complex.neg_re]
      have hsq : ‖ψ x‖ * ‖ψ x‖ = Complex.normSq (ψ x) := by
        rw [← sq, Complex.sq_norm]
      have hre : (star (ψ x) * ψ x).re = Complex.normSq (ψ x) := by
        simp only [Complex.normSq_apply, Complex.mul_re, Complex.star_def,
          Complex.conj_re, Complex.conj_im]; ring
      rw [hsq, hre]; ring
    rw [heval] at hsingle
    have hmle : 2 * m * Complex.normSq (ψ x) ≤ 2 * T x xτ * Complex.normSq (ψ x) := by
      have h1 := hT x xτ
      have h2 := Complex.normSq_nonneg (ψ x)
      nlinarith
    exact le_trans hmle hsingle
  calc 2 * m * ∑ x : Config N Ω, Complex.normSq (ψ x)
      = ∑ x : Config N Ω, 2 * m * Complex.normSq (ψ x) := Finset.mul_sum _ _ _
    _ ≤ ∑ x : Config N Ω, ∑ y : Config N Ω, T x y * (‖ψ x‖ * ‖ψ y‖ - (star (ψ x) * ψ y).re) :=
        Finset.sum_le_sum fun x _ => hrow x

/-- **NO-GO WALL #1 (Zero-Perron–Frobenius Bosonic Ground-State Selection):**
for ANY real `S_N`-covariant transfer matrix `T` with uniform strictly positive floor `0 < m ≤ T x y`,
EVERY eigenvector `v` of `T` whose real eigenvalue `lamMax` satisfies the global counting-`ℓ²`
Rayleigh variational upper bound `hmax` (`∀ w, Re ⟨w, T w⟩ ≤ lamMax ‖w‖²` — e.g. any real symmetric
strictly positive `S_N`-covariant kernel with maximal eigenvalue `lamMax`) MUST be strictly Bosonic
(`S_N`-symmetric): `∀ σ, permMat σ *ᵥ v = v` (and `antisymProj *ᵥ v = 0` for `2 ≤ N`).
(Honest scope: requires the explicit Rayleigh bound `hmax` in the counting-space `ℓ²` norm together
with entrywise strict positivity and `S_N`-covariance; disconnected spin blocks require restricting
to an irreducible block or primitive positive power, and signed excited sectors still coexist.) -/
theorem unsigned_transfer_ground_state_is_bosonic {N : ℕ} {Ω : Type*} [Fintype Ω] [DecidableEq Ω]
    (T : Matrix (Config N Ω) (Config N Ω) ℝ) {m : ℝ} (hm : 0 < m)
    (hT : ∀ x y, m ≤ T x y)
    (hcov : ∀ σ : Equiv.Perm (Fin N), permMat N Ω σ * T.map Complex.ofReal =
      T.map Complex.ofReal * permMat N Ω σ)
    {lamMax : ℝ} (v : Wave N Ω)
    (heig : T.map Complex.ofReal *ᵥ v = (lamMax : ℂ) • v)
    (hmax : ∀ w : Wave N Ω,
      (dotProduct (star w) (T.map Complex.ofReal *ᵥ w)).re ≤
        lamMax * ∑ x : Config N Ω, Complex.normSq (w x)) :
    ∀ σ : Equiv.Perm (Fin N), permMat N Ω σ *ᵥ v = v := by
  have hswap_fix : ∀ (a b : Fin N), a ≠ b → permMat N Ω (Equiv.swap a b) *ᵥ v = v := by
    intro a b hab
    let τ : Equiv.Perm (Fin N) := Equiv.swap a b
    let w : Wave N Ω := v - permMat N Ω τ *ᵥ v
    have hτ2 : τ * τ = 1 := Equiv.swap_mul_self a b
    have hw_anti : permMat N Ω τ *ᵥ w = -w := by
      change permMat N Ω τ *ᵥ (v - permMat N Ω τ *ᵥ v) = -(v - permMat N Ω τ *ᵥ v)
      rw [Matrix.mulVec_sub, Matrix.mulVec_mulVec, permMat_mul, hτ2, permMat_one, Matrix.one_mulVec]
      abel
    have hw_eig : T.map Complex.ofReal *ᵥ w = (lamMax : ℂ) • w := by
      change T.map Complex.ofReal *ᵥ (v - permMat N Ω τ *ᵥ v) =
        (lamMax : ℂ) • (v - permMat N Ω τ *ᵥ v)
      rw [Matrix.mulVec_sub, heig, Matrix.mulVec_mulVec, ← hcov τ, ← Matrix.mulVec_mulVec, heig,
        Matrix.mulVec_smul, smul_sub]
    have hw_ray : (dotProduct (star w) (T.map Complex.ofReal *ᵥ w)).re =
        lamMax * ∑ x : Config N Ω, Complex.normSq (w x) := by
      rw [hw_eig, dotProduct_smul, smul_eq_mul, Complex.mul_re, Complex.ofReal_re,
        Complex.ofReal_im, zero_mul, sub_zero]
      congr 1
      simp only [dotProduct, Pi.star_apply, Complex.re_sum]
      refine Finset.sum_congr rfl fun x _ => ?_
      simp only [Complex.normSq_apply, Complex.mul_re, Complex.star_def,
        Complex.conj_re, Complex.conj_im]; ring
    have hpen := unsigned_transfer_exchange_penalty T hm hT hab w hw_anti
    dsimp only at hpen
    have habs_le := hmax (absWave w)
    rw [absWave_normSq_sum] at habs_le
    have hsum_le0 : 2 * m * ∑ x : Config N Ω, Complex.normSq (w x) ≤ 0 := by
      linarith
    have hsum_nn : 0 ≤ ∑ x : Config N Ω, Complex.normSq (w x) :=
      Finset.sum_nonneg fun x _ => Complex.normSq_nonneg _
    have hsum_eq0 : ∑ x : Config N Ω, Complex.normSq (w x) = 0 := by nlinarith
    have hw0 : w = 0 := by
      ext x
      have hx : Complex.normSq (w x) = 0 :=
        (Finset.sum_eq_zero_iff_of_nonneg (fun y _ => Complex.normSq_nonneg _)).mp hsum_eq0
          x (Finset.mem_univ x)
      exact Complex.normSq_eq_zero.mp hx
    exact (sub_eq_zero.mp hw0).symm
  intro σ
  induction σ using Equiv.Perm.swap_induction_on' with
  | one => rw [permMat_one, Matrix.one_mulVec]
  | mul_swap f a b hab ih =>
    rw [← permMat_mul, ← Matrix.mulVec_mulVec, hswap_fix a b hab, ih]

/-- **HEADLINE PART 1 (`.mathematics`) — MANY-BODY OS REFLECTION POSITIVITY, `S_N` 1D-CHARACTER
DICHOTOMY, SECTOR PROJECTORS & EXACT UNSIGNED-BOSONIC TRANSFER-MATRIX NO-GO WALL:** -/
theorem many_body_os_character_dichotomy_and_unsigned_no_go_law :
    (∀ (N : ℕ) {Ω κ : Type} [Fintype Ω] [DecidableEq Ω] [Fintype κ]
      (lam : κ → ℝ) (_ : ∀ α, 0 ≤ lam α) (f : κ → Ω → ℂ),
      (osKernelN N lam f).PosSemidef ∧
      (∀ F : Wave N Ω, (osForm (osKernelN N lam f) F F).im = 0 ∧
        0 ≤ (osForm (osKernelN N lam f) F F).re) ∧
      (∀ σ : Equiv.Perm (Fin N), permMat N Ω σ * osKernelN N lam f =
        osKernelN N lam f * permMat N Ω σ)) ∧
    (∀ {N : ℕ}, 2 ≤ N → ∀ χ : Equiv.Perm (Fin N) →* ℂˣ,
      (∀ σ, (χ σ : ℂ) = 1) ∨ (∀ σ, (χ σ : ℂ) = permSignC σ)) ∧
    (∀ (N : ℕ) {Ω : Type} [Fintype Ω] [DecidableEq Ω]
      (T : Matrix (Config N Ω) (Config N Ω) ℝ) {m : ℝ}, 0 < m → (∀ x y, m ≤ T x y) →
      (∀ σ : Equiv.Perm (Fin N), permMat N Ω σ * T.map Complex.ofReal =
        T.map Complex.ofReal * permMat N Ω σ) →
      ∀ {lamMax : ℝ} (v : Wave N Ω),
      T.map Complex.ofReal *ᵥ v = (lamMax : ℂ) • v →
      (∀ w : Wave N Ω, (dotProduct (star w) (T.map Complex.ofReal *ᵥ w)).re ≤
        lamMax * ∑ x : Config N Ω, Complex.normSq (w x)) →
      ∀ σ : Equiv.Perm (Fin N), permMat N Ω σ *ᵥ v = v) :=
  ⟨fun N {_ _} _ _ _ lam hlam f =>
      ⟨(osKernelN_posSemidef_and_reflection_pos N lam hlam f).1,
       (osKernelN_posSemidef_and_reflection_pos N lam hlam f).2,
       fun σ => permMat_comm_osKernelN N lam f σ⟩,
   fun hN χ => sn_one_dim_character_dichotomy hN χ,
   fun _ {_} _ _ T {_} hm hT hcov {_} v heig hmax =>
      unsigned_transfer_ground_state_is_bosonic T hm hT hcov v heig hmax⟩

end ManyBodyOSAndUnsignedNoGo

/-! ##########################################################################################
    PART 2 — GENERAL-`M` CAR FOCK SPACE, EXACT SLATER–CONDON 1-BODY & 2-BODY RECOVERY OF
             MODULE 95'S COMPLEX STIEFEL FUNCTIONAL, VARIATIONAL CEILING & LIVING SIGNS
    ########################################################################################## -/

section GeneralCARAndSlaterCondon

/-! ### 2A. General-`M` Jordan–Wigner CAR Fock Space (`Λ•(ℂ^M)`) & Free Fock OS Trace -/

/-- Basis states of the `2^M`-dimensional fermionic Fock space `Λ•(ℂ^M)`. -/
abbrev FockStateM (M : ℕ) := Finset (Fin M)

/-- The `2^M`-dimensional complex fermionic Fock space `Λ•(ℂ^M)`. -/
abbrev FockSpaceM (M : ℕ) := FockStateM M → ℂ

/-- General-`M` Jordan–Wigner sign `(-1)^{|{j ∈ s | j < k}|}`. -/
def jwSignM {M : ℕ} (k : Fin M) (s : FockStateM M) : ℂ :=
  if Even (s.filter (· < k)).card then 1 else -1

private lemma jwSignM_mul_self {M : ℕ} (k : Fin M) (s : FockStateM M) :
    jwSignM k s * jwSignM k s = 1 := by
  unfold jwSignM; split_ifs <;> norm_num

private lemma jwSignM_star {M : ℕ} (k : Fin M) (s : FockStateM M) :
    star (jwSignM k s) = jwSignM k s := by
  unfold jwSignM; split_ifs <;> simp

private lemma jwSignM_erase_self {M : ℕ} (k : Fin M) (s : FockStateM M) :
    jwSignM k (s.erase k) = jwSignM k s := by
  unfold jwSignM
  have hf : (s.erase k).filter (· < k) = s.filter (· < k) := by
    ext j; simp only [Finset.mem_filter, Finset.mem_erase]
    exact ⟨fun ⟨⟨_, hj⟩, hlt⟩ => ⟨hj, hlt⟩, fun ⟨hj, hlt⟩ => ⟨⟨ne_of_lt hlt, hj⟩, hlt⟩⟩
  rw [hf]

private lemma jwSignM_insert_self {M : ℕ} (k : Fin M) (s : FockStateM M) :
    jwSignM k (insert k s) = jwSignM k s := by
  unfold jwSignM
  have hf : (insert k s).filter (· < k) = s.filter (· < k) := by
    ext j; simp only [Finset.mem_filter, Finset.mem_insert]
    exact ⟨fun ⟨h, hlt⟩ => ⟨h.resolve_left (ne_of_lt hlt), hlt⟩, fun ⟨hj, hlt⟩ => ⟨Or.inr hj, hlt⟩⟩
  rw [hf]

private lemma jwSignM_erase_of_lt {M : ℕ} {j k : Fin M} (hjk : j < k)
    {s : FockStateM M} (hj : j ∈ s) :
    jwSignM k (s.erase j) = -jwSignM k s := by
  have hmem : j ∈ s.filter (· < k) := Finset.mem_filter.mpr ⟨hj, hjk⟩
  have hfilt : (s.erase j).filter (· < k) = (s.filter (· < k)).erase j := by
    ext x; simp only [Finset.mem_filter, Finset.mem_erase]; tauto
  have hcard : ((s.erase j).filter (· < k)).card + 1 = (s.filter (· < k)).card := by
    rw [hfilt]; exact Finset.card_erase_add_one hmem
  have hpar : Even ((s.erase j).filter (· < k)).card ↔ ¬Even (s.filter (· < k)).card := by
    rw [← hcard, Nat.even_add_one]; simp
  unfold jwSignM
  by_cases h : Even (s.filter (· < k)).card
  · simp [h, show ¬Even ((s.erase j).filter (· < k)).card from fun he => hpar.mp he h]
  · simp [h, hpar.mpr h]

private lemma jwSignM_erase_of_gt {M : ℕ} {j k : Fin M} (hkj : k < j) (s : FockStateM M) :
    jwSignM k (s.erase j) = jwSignM k s := by
  have hfilt : (s.erase j).filter (· < k) = s.filter (· < k) := by
    ext x; simp only [Finset.mem_filter, Finset.mem_erase]
    exact ⟨fun ⟨⟨_, hx⟩, hlt⟩ => ⟨hx, hlt⟩,
      fun ⟨hx, hlt⟩ => ⟨⟨ne_of_lt (lt_trans hlt hkj), hx⟩, hlt⟩⟩
  unfold jwSignM; rw [hfilt]

private lemma jwSignM_insert_of_lt {M : ℕ} {j k : Fin M} (hjk : j < k)
    {s : FockStateM M} (hj : j ∉ s) :
    jwSignM k (insert j s) = -jwSignM k s := by
  have hmem : j ∉ s.filter (· < k) := fun h => hj (Finset.mem_filter.mp h).1
  have hfilt : (insert j s).filter (· < k) = insert j (s.filter (· < k)) := by
    ext x; simp only [Finset.mem_filter, Finset.mem_insert]
    constructor
    · rintro ⟨rfl | hx, hlt⟩
      · exact Or.inl rfl
      · exact Or.inr ⟨hx, hlt⟩
    · rintro (rfl | ⟨hx, hlt⟩)
      · exact ⟨Or.inl rfl, hjk⟩
      · exact ⟨Or.inr hx, hlt⟩
  have hcard : ((insert j s).filter (· < k)).card = (s.filter (· < k)).card + 1 := by
    rw [hfilt, Finset.card_insert_of_notMem hmem]
  have hpar : Even ((insert j s).filter (· < k)).card ↔ ¬Even (s.filter (· < k)).card := by
    rw [hcard, Nat.even_add_one]
  unfold jwSignM
  by_cases h : Even (s.filter (· < k)).card
  · simp [h, show ¬Even ((insert j s).filter (· < k)).card from fun he => hpar.mp he h]
  · simp [h, hpar.mpr h]

private lemma jwSignM_insert_of_gt {M : ℕ} {j k : Fin M} (hkj : k < j) (s : FockStateM M) :
    jwSignM k (insert j s) = jwSignM k s := by
  have hfilt : (insert j s).filter (· < k) = s.filter (· < k) := by
    ext x; simp only [Finset.mem_filter, Finset.mem_insert]
    exact ⟨fun ⟨h, hlt⟩ => ⟨h.resolve_left (ne_of_lt (lt_trans hlt hkj)), hlt⟩,
      fun ⟨hx, hlt⟩ => ⟨Or.inr hx, hlt⟩⟩
  unfold jwSignM; rw [hfilt]

/-- General-`M` fermionic creation operator `a_k† : End_ℂ(FockSpaceM M)`. -/
def createOpM {M : ℕ} (k : Fin M) : Module.End ℂ (FockSpaceM M) where
  toFun ψ s := if k ∈ s then jwSignM k s * ψ (s.erase k) else 0
  map_add' _ _ := by funext s; simp only [Pi.add_apply]; split_ifs <;> ring
  map_smul' _ _ := by funext s; simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply]; split_ifs <;> ring

/-- General-`M` fermionic annihilation operator `a_k : End_ℂ(FockSpaceM M)`. -/
def annihOpM {M : ℕ} (k : Fin M) : Module.End ℂ (FockSpaceM M) where
  toFun ψ s := if k ∉ s then jwSignM k s * ψ (insert k s) else 0
  map_add' _ _ := by funext s; simp only [Pi.add_apply]; split_ifs <;> ring
  map_smul' _ _ := by funext s; simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply]; split_ifs <;> ring

/-- General-`M` occupation number operator `N_k = a_k† a_k`. -/
def numberOpM {M : ℕ} (k : Fin M) : Module.End ℂ (FockSpaceM M) :=
  createOpM k * annihOpM k

/-- Exact `M = 5` specialization matching Module 86's `createOp`, `annihOp`, `numberOp` identically. -/
theorem createOpM_five_eq_mod86 (k : Fin 5) :
    createOpM k = Foundation.Rung0.CliffordSpin10SU5AndTrialityThreeGenerations.createOp k ∧
    annihOpM k = Foundation.Rung0.CliffordSpin10SU5AndTrialityThreeGenerations.annihOp k ∧
    numberOpM k = Foundation.Rung0.CliffordSpin10SU5AndTrialityThreeGenerations.numberOp k := by
  refine ⟨?_, ?_, ?_⟩
  · apply LinearMap.ext; intro ψ; funext s; rfl
  · apply LinearMap.ext; intro ψ; funext s; rfl
  · apply LinearMap.ext; intro ψ; funext s; rfl

/-- Exact adjointness `⟨a_k† ψ, φ⟩ = ⟨ψ, a_k φ⟩` on `FockSpaceM M`. -/
theorem createOpM_adjoint_annihOpM {M : ℕ} (k : Fin M) (ψ φ : FockSpaceM M) :
    dotProduct (star (createOpM k ψ)) φ = dotProduct (star ψ) (annihOpM k φ) := by
  unfold dotProduct
  simp only [Pi.star_apply, createOpM, annihOpM, LinearMap.coe_mk, AddHom.coe_mk]
  have hl : ∑ s : FockStateM M,
      star (if k ∈ s then jwSignM k s * ψ (s.erase k) else 0) * φ s =
      ∑ s ∈ (Finset.univ.filter (fun s : FockStateM M => k ∈ s)),
        jwSignM k s * star (ψ (s.erase k)) * φ s := by
    rw [Finset.sum_filter]
    refine Finset.sum_congr rfl fun s _ => ?_
    by_cases hk : k ∈ s
    · simp [hk, star_mul', jwSignM_star]
    · simp [hk]
  have hr : ∑ t : FockStateM M,
      star (ψ t) * (if k ∉ t then jwSignM k t * φ (insert k t) else 0) =
      ∑ t ∈ (Finset.univ.filter (fun t : FockStateM M => k ∉ t)),
        jwSignM k t * star (ψ t) * φ (insert k t) := by
    rw [Finset.sum_filter]
    refine Finset.sum_congr rfl fun t _ => ?_
    by_cases hk : k ∉ t
    · simp [hk]; ring
    · simp [hk]
  rw [hl, hr]
  refine Finset.sum_bij (fun s _ => s.erase k) ?_ ?_ ?_ ?_
  · intro s hs
    exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, Finset.notMem_erase k s⟩
  · intro s₁ hs₁ s₂ hs₂ heq
    have h1 := (Finset.mem_filter.mp hs₁).2
    have h2 := (Finset.mem_filter.mp hs₂).2
    rw [← Finset.insert_erase h1, ← Finset.insert_erase h2, heq]
  · intro t ht
    have hnt := (Finset.mem_filter.mp ht).2
    exact ⟨insert k t, Finset.mem_filter.mpr ⟨Finset.mem_univ _, Finset.mem_insert_self k t⟩,
      Finset.erase_insert hnt⟩
  · intro s hs
    have hk := (Finset.mem_filter.mp hs).2
    rw [jwSignM_erase_self, Finset.insert_erase hk]

/-- Exact CAR algebra (`{a_j†, a_k†} = 0`, `{a_j, a_k} = 0`, `{a_j, a_k†} = δ_{jk} · 1`),
idempotent occupation exclusion `N_k² = N_k`, and exact free second-quantized Fock trace
`∑_s ∏_{k ∈ s} μ_k = ∏_k (1 + μ_k)`. -/
theorem general_car_fock_and_free_trace {M : ℕ} :
    (∀ j k : Fin M, createOpM j * createOpM k + createOpM k * createOpM j = 0) ∧
    (∀ j k : Fin M, annihOpM j * annihOpM k + annihOpM k * annihOpM j = 0) ∧
    (∀ j k : Fin M, annihOpM j * createOpM k + createOpM k * annihOpM j =
      if j = k then 1 else 0) ∧
    (∀ k : Fin M, numberOpM k * numberOpM k = numberOpM k) ∧
    (∀ μ : Fin M → ℝ, ∑ s : FockStateM M, ∏ k ∈ s, μ k = ∏ k : Fin M, (1 + μ k)) := by
  have hcc : ∀ j k : Fin M, createOpM j * createOpM k + createOpM k * createOpM j = 0 := by
    intro j k; apply LinearMap.ext; intro ψ; funext s
    change createOpM j (createOpM k ψ) s + createOpM k (createOpM j ψ) s = 0
    simp only [createOpM, LinearMap.coe_mk, AddHom.coe_mk]
    rcases lt_trichotomy j k with hjk | rfl | hkj
    · by_cases hj : j ∈ s <;> by_cases hk : k ∈ s
      · have hkj_ne : k ≠ j := ne_of_gt hjk
        have hjk_ne : j ≠ k := ne_of_lt hjk
        have hk' : k ∈ s.erase j := Finset.mem_erase.mpr ⟨hkj_ne, hk⟩
        have hj' : j ∈ s.erase k := Finset.mem_erase.mpr ⟨hjk_ne, hj⟩
        simp only [hj, hk, hk', hj', ↓reduceIte, Finset.erase_right_comm,
          jwSignM_erase_of_lt hjk hj, jwSignM_erase_of_gt hjk s]
        ring
      · have hk' : k ∉ s.erase j := fun h => hk (Finset.mem_of_mem_erase h)
        simp [hj, hk, hk']
      · have hj' : j ∉ s.erase k := fun h => hj (Finset.mem_of_mem_erase h)
        simp [hj, hk, hj']
      · simp [hj, hk]
    · by_cases hj : j ∈ s <;> simp [hj]
    · by_cases hj : j ∈ s <;> by_cases hk : k ∈ s
      · have hkj_ne : k ≠ j := ne_of_lt hkj
        have hjk_ne : j ≠ k := ne_of_gt hkj
        have hk' : k ∈ s.erase j := Finset.mem_erase.mpr ⟨hkj_ne, hk⟩
        have hj' : j ∈ s.erase k := Finset.mem_erase.mpr ⟨hjk_ne, hj⟩
        simp only [hj, hk, hk', hj', ↓reduceIte, Finset.erase_right_comm,
          jwSignM_erase_of_lt hkj hk, jwSignM_erase_of_gt hkj s]
        ring
      · have hk' : k ∉ s.erase j := fun h => hk (Finset.mem_of_mem_erase h)
        simp [hj, hk, hk']
      · have hj' : j ∉ s.erase k := fun h => hj (Finset.mem_of_mem_erase h)
        simp [hj, hk, hj']
      · simp [hj, hk]
  have haa : ∀ j k : Fin M, annihOpM j * annihOpM k + annihOpM k * annihOpM j = 0 := by
    intro j k; apply LinearMap.ext; intro ψ; funext s
    change annihOpM j (annihOpM k ψ) s + annihOpM k (annihOpM j ψ) s = 0
    simp only [annihOpM, LinearMap.coe_mk, AddHom.coe_mk]
    rcases lt_trichotomy j k with hjk | rfl | hkj
    · by_cases hj : j ∉ s <;> by_cases hk : k ∉ s
      · have hk' : k ∉ insert j s := by simp [ne_of_gt hjk, hk]
        have hj' : j ∉ insert k s := by simp [ne_of_lt hjk, hj]
        simp only [hj, hk, hk', hj', not_false_eq_true, ↓reduceIte, Finset.insert_comm,
          jwSignM_insert_of_lt hjk hj, jwSignM_insert_of_gt hjk s]
        ring
      · push Not at hk
        have hk' : k ∈ insert j s := Finset.mem_insert_of_mem hk
        simp [hj, hk, hk']
      · push Not at hj
        have hj' : j ∈ insert k s := Finset.mem_insert_of_mem hj
        simp [hj, hk, hj']
      · simp [hj, hk]
    · by_cases hj : j ∉ s <;> simp [hj]
    · by_cases hj : j ∉ s <;> by_cases hk : k ∉ s
      · have hk' : k ∉ insert j s := by simp [ne_of_lt hkj, hk]
        have hj' : j ∉ insert k s := by simp [ne_of_gt hkj, hj]
        simp only [hj, hk, hk', hj', not_false_eq_true, ↓reduceIte, Finset.insert_comm,
          jwSignM_insert_of_lt hkj hk, jwSignM_insert_of_gt hkj s]
        ring
      · push Not at hk
        have hk' : k ∈ insert j s := Finset.mem_insert_of_mem hk
        simp [hj, hk, hk']
      · push Not at hj
        have hj' : j ∈ insert k s := Finset.mem_insert_of_mem hj
        simp [hj, hk, hj']
      · simp [hj, hk]
  have hac : ∀ j k : Fin M, annihOpM j * createOpM k + createOpM k * annihOpM j =
      if j = k then 1 else 0 := by
    intro j k; apply LinearMap.ext; intro ψ; funext s
    change annihOpM j (createOpM k ψ) s + createOpM k (annihOpM j ψ) s =
      ((if j = k then (1 : Module.End ℂ (FockSpaceM M)) else 0) ψ) s
    simp only [annihOpM, createOpM, LinearMap.coe_mk, AddHom.coe_mk]
    rcases lt_trichotomy j k with hjk | rfl | hkj
    · have hne : j ≠ k := ne_of_lt hjk
      simp only [hne, ↓reduceIte, LinearMap.zero_apply, Pi.zero_apply]
      by_cases hj : j ∉ s <;> by_cases hk : k ∈ s
      · have hk' : k ∈ insert j s := Finset.mem_insert_of_mem hk
        have hj' : j ∉ s.erase k := fun h => hj (Finset.mem_of_mem_erase h)
        have hcomm : (insert j s).erase k = insert j (s.erase k) :=
          Finset.erase_insert_of_ne hne
        simp only [hj, hk, hk', hj', not_false_eq_true, ↓reduceIte, hcomm,
          jwSignM_insert_of_lt hjk hj, jwSignM_erase_of_gt hjk s]
        ring
      · have hk' : k ∉ insert j s := by simp [hne.symm, hk]
        simp [hj, hk, hk']
      · push Not at hj
        have hj' : j ∈ s.erase k := Finset.mem_erase.mpr ⟨hne, hj⟩
        simp [hj, hk, hj']
      · simp [hj, hk]
    · simp only [↓reduceIte, Module.End.one_apply]
      by_cases hj : j ∈ s
      · have hnot : j ∉ s.erase j := Finset.notMem_erase j s
        simp only [hj, hnot, not_true_eq_false, not_false_eq_true, ↓reduceIte, zero_add,
          Finset.insert_erase hj, jwSignM_erase_self]
        rw [← mul_assoc, jwSignM_mul_self, one_mul]
      · simp only [hj, not_false_eq_true, ↓reduceIte, Finset.mem_insert_self, add_zero,
          Finset.erase_insert hj, jwSignM_insert_self]
        rw [← mul_assoc, jwSignM_mul_self, one_mul]
    · have hne : j ≠ k := ne_of_gt hkj
      simp only [hne, ↓reduceIte, LinearMap.zero_apply, Pi.zero_apply]
      by_cases hj : j ∉ s <;> by_cases hk : k ∈ s
      · have hk' : k ∈ insert j s := Finset.mem_insert_of_mem hk
        have hj' : j ∉ s.erase k := fun h => hj (Finset.mem_of_mem_erase h)
        have hcomm : (insert j s).erase k = insert j (s.erase k) :=
          Finset.erase_insert_of_ne hne
        simp only [hj, hk, hk', hj', not_false_eq_true, ↓reduceIte, hcomm,
          jwSignM_insert_of_gt hkj s, jwSignM_erase_of_lt hkj hk]
        ring
      · have hk' : k ∉ insert j s := by simp [hne.symm, hk]
        simp [hj, hk, hk']
      · push Not at hj
        have hj' : j ∈ s.erase k := Finset.mem_erase.mpr ⟨hne, hj⟩
        simp [hj, hk, hj']
      · simp [hj, hk]
  have hnum : ∀ k : Fin M, numberOpM k * numberOpM k = numberOpM k := by
    intro k; apply LinearMap.ext; intro ψ; funext s
    have hact : ∀ (φ : FockSpaceM M) (t : FockStateM M),
        numberOpM k φ t = if k ∈ t then φ t else 0 := by
      intro φ t
      change createOpM k (annihOpM k φ) t = _
      simp only [createOpM, annihOpM, LinearMap.coe_mk, AddHom.coe_mk]
      by_cases hk : k ∈ t
      · simp only [hk, Finset.notMem_erase, not_false_eq_true, ↓reduceIte,
          Finset.insert_erase hk, jwSignM_erase_self]
        rw [← mul_assoc, jwSignM_mul_self, one_mul]
      · simp [hk]
    change numberOpM k (numberOpM k ψ) s = numberOpM k ψ s
    rw [hact, hact]
    by_cases hk : k ∈ s <;> simp [hk]
  have htr : ∀ μ : Fin M → ℝ, ∑ s : FockStateM M, ∏ k ∈ s, μ k = ∏ k : Fin M, (1 + μ k) := by
    intro μ
    rw [Finset.prod_one_add]
    have huniv : (Finset.univ : Finset (Finset (Fin M))) = Finset.powerset Finset.univ := by
      ext s; simp
    rw [huniv]
  exact ⟨hcc, haa, hac, hnum, htr⟩

/-! ### 2B. Exact Slater-Determinant Map `St(N, M) → Λ^N(ℂ^M)` & Cauchy–Binet Overlap -/

/-- Exact normalized Slater-determinant map `St(N, M) → Λ^N(ℂ^M)`:
`(slaterDet X)(i) = (1 / √(N!)) * det (fun p q => X (i p) q)`.
(Not injective on raw `St(N, M)` because `slaterDet (X * Q) = det Q • slaterDet X`, so right `SU(N)`
orbits map to the same normalized wavefunction; injectivity holds only modulo the quotient.) -/
def slaterDet {M N : ℕ} (X : Matrix (Fin M) (Fin N) ℂ) (i : Fin N → Fin M) : ℂ :=
  ((Real.sqrt (N.factorial : ℝ) : ℝ) : ℂ)⁻¹ * (X.submatrix i id).det

/-- Exact antisymmetry of `slaterDet X` under `S_N`, Pauli exclusion on repeated orbitals,
dimensional vanishing for `M < N`, and exact `U(N)` determinant-phase covariance. -/
theorem slaterDet_antisym_pauli_and_unitary_cov {M N : ℕ}
    (X : Matrix (Fin M) (Fin N) ℂ) :
    (∀ σ : Equiv.Perm (Fin N), permMat N (Fin M) σ *ᵥ slaterDet X = permSignC σ • slaterDet X) ∧
    (antisymProj N (Fin M) *ᵥ slaterDet X = slaterDet X) ∧
    (∀ (i : Fin N → Fin M) {p q : Fin N}, p ≠ q → i p = i q → slaterDet X i = 0) ∧
    (M < N → slaterDet X = 0) ∧
    (∀ Q : Matrix (Fin N) (Fin N) ℂ, slaterDet (X * Q) = Q.det • slaterDet X) := by
  have hanti : ∀ σ : Equiv.Perm (Fin N),
      permMat N (Fin M) σ *ᵥ slaterDet X = permSignC σ • slaterDet X := by
    intro σ
    ext i
    rw [permMat_mulVec]
    simp only [slaterDet, Pi.smul_apply, smul_eq_mul]
    have hsub : X.submatrix (fun p => i (σ p)) id = (X.submatrix i id).submatrix (fun p => σ p) id := rfl
    rw [hsub, Matrix.det_permute]
    unfold permSignC; ring
  have hproj : antisymProj N (Fin M) *ᵥ slaterDet X = slaterDet X := by
    ext i
    unfold antisymProj sectorProj
    have hfact_ne : ((N.factorial : ℝ) : ℂ) ≠ 0 := by exact_mod_cast Nat.factorial_ne_zero N
    have hcard : (Fintype.card (Equiv.Perm (Fin N)) : ℂ) = ((N.factorial : ℝ) : ℂ) := by
      simp [Fintype.card_perm, Fintype.card_fin]
    simp only [↓reduceIte, Matrix.smul_mulVec, Pi.smul_apply, smul_eq_mul]
    have hsum : (∑ σ : Equiv.Perm (Fin N), permSignC σ • permMat N (Fin M) σ) *ᵥ slaterDet X =
        ((N.factorial : ℝ) : ℂ) • slaterDet X := by
      ext j
      simp only [Matrix.sum_mulVec, Matrix.smul_mulVec, Finset.sum_apply, hanti,
        Pi.smul_apply, smul_eq_mul]
      have hterm : ∀ σ : Equiv.Perm (Fin N),
          permSignC σ * (permSignC σ * slaterDet X j) = slaterDet X j := by
        intro σ; rw [← mul_assoc, permSignC_mul_self, one_mul]
      simp_rw [hterm, Finset.sum_const, Finset.card_univ, nsmul_eq_mul, hcard]
    rw [hsum]; simp only [Pi.smul_apply, smul_eq_mul]
    rw [← mul_assoc, inv_mul_cancel₀ hfact_ne, one_mul]
  have hpauli : ∀ (i : Fin N → Fin M) {p q : Fin N}, p ≠ q → i p = i q → slaterDet X i = 0 := by
    intro i p q hpq hi
    unfold slaterDet
    have hrow : (X.submatrix i id) p = (X.submatrix i id) q := by
      funext a; simp [Matrix.submatrix_apply, hi]
    rw [Matrix.det_zero_of_row_eq hpq hrow, mul_zero]
  have hdim : M < N → slaterDet X = 0 := by
    intro hMN
    ext i
    have hlt : Fintype.card (Fin M) < Fintype.card (Fin N) := by simpa using hMN
    obtain ⟨p, q, hpq, hi⟩ := Fintype.exists_ne_map_eq_of_card_lt i hlt
    exact hpauli i hpq hi
  have hcov : ∀ Q : Matrix (Fin N) (Fin N) ℂ, slaterDet (X * Q) = Q.det • slaterDet X := by
    intro Q
    ext i
    simp only [slaterDet, Pi.smul_apply, smul_eq_mul]
    have hsub : (X * Q).submatrix i id = X.submatrix i id * Q := by
      ext p q; simp [Matrix.submatrix_apply, Matrix.mul_apply]
    rw [hsub, Matrix.det_mul]; ring
  exact ⟨hanti, hproj, hpauli, hdim, hcov⟩

/-- **Exact Cauchy–Binet / Löwdin Slater Overlap Identity:**
for ALL `X, Y : Matrix (Fin M) (Fin N) ℂ`, `⟨slaterDet X, slaterDet Y⟩ = det (Xᴴ * Y)`.
In particular, on the complex Stiefel manifold `St(N, M)` (`Xᴴ * X = 1`), `‖slaterDet X‖² = 1`. -/
theorem slaterDet_overlap_eq_det {M N : ℕ} (X Y : Matrix (Fin M) (Fin N) ℂ) :
    dotProduct (star (slaterDet X)) (slaterDet Y) = (Xᴴ * Y).det := by
  have hfact_pos : (0 : ℝ) < (N.factorial : ℝ) := by exact_mod_cast Nat.factorial_pos N
  have hfact_ne : ((N.factorial : ℝ) : ℂ) ≠ 0 := by exact_mod_cast hfact_pos.ne'
  have hsqrt_sq : ((Real.sqrt (N.factorial : ℝ) : ℝ) : ℂ)⁻¹ *
      ((Real.sqrt (N.factorial : ℝ) : ℝ) : ℂ)⁻¹ = ((N.factorial : ℝ) : ℂ)⁻¹ := by
    rw [← mul_inv, ← Complex.ofReal_mul, Real.mul_self_sqrt hfact_pos.le]
  have hraw : ∑ i : Fin N → Fin M,
      star (X.submatrix i id).det * (Y.submatrix i id).det =
      ((N.factorial : ℝ) : ℂ) * (Xᴴ * Y).det := by
    have h1 : ∀ i : Fin N → Fin M,
        star (X.submatrix i id).det * (Y.submatrix i id).det =
        ∑ σ : Equiv.Perm (Fin N),
          (permSignC σ * ∏ p : Fin N, star (X (i (σ p)) p)) * (Y.submatrix i id).det := by
      intro i
      rw [Matrix.det_apply', star_sum, Finset.sum_mul]
      refine Finset.sum_congr rfl fun σ _ => ?_
      simp only [star_mul', star_prod, Matrix.submatrix_apply, id_eq]
      congr 2
      simp [permSignC]
    simp_rw [h1]
    rw [Finset.sum_comm]
    have hσ_const : ∀ σ : Equiv.Perm (Fin N),
        ∑ i : Fin N → Fin M,
          (permSignC σ * ∏ p : Fin N, star (X (i (σ p)) p)) * (Y.submatrix i id).det =
        (Xᴴ * Y).det := by
      intro σ
      have hreidx : ∑ i : Fin N → Fin M,
            (permSignC σ * ∏ p : Fin N, star (X (i (σ p)) p)) * (Y.submatrix i id).det =
          ∑ j : Fin N → Fin M,
            (∏ p : Fin N, star (X (j p) p)) * (Y.submatrix j id).det := by
        refine Fintype.sum_equiv (Equiv.arrowCongr σ.symm (Equiv.refl (Fin M))) _ _ fun i => ?_
        have hcomp : Equiv.arrowCongr σ.symm (Equiv.refl (Fin M)) i = i ∘ σ := by
          funext p; simp [Equiv.arrowCongr]
        rw [hcomp]
        have hdetY : (Y.submatrix (i ∘ σ) id).det = permSignC σ * (Y.submatrix i id).det := by
          have hs : Y.submatrix (i ∘ σ) id = (Y.submatrix i id).submatrix σ id := rfl
          rw [hs, Matrix.det_permute]; rfl
        rw [hdetY]
        calc (permSignC σ * ∏ p : Fin N, star (X (i (σ p)) p)) * (Y.submatrix i id).det
            = (∏ p : Fin N, star (X (i (σ p)) p)) * (permSignC σ * (Y.submatrix i id).det) := by ring
          _ = (∏ p : Fin N, star (X ((i ∘ σ) p) p)) * (permSignC σ * (Y.submatrix i id).det) := rfl
      rw [hreidx]
      have hexpY : ∀ j : Fin N → Fin M,
          (∏ p : Fin N, star (X (j p) p)) * (Y.submatrix j id).det =
            ∑ τ : Equiv.Perm (Fin N),
              (∏ p : Fin N, star (X (j p) p)) *
                ((Equiv.Perm.sign τ : ℤ) * ∏ p : Fin N, Y (j (τ p)) p) := by
        intro j
        rw [Matrix.det_apply', Finset.mul_sum]
        refine Finset.sum_congr rfl fun τ _ => by
          simp only [Matrix.submatrix_apply, id_eq]
      simp_rw [hexpY]
      rw [Finset.sum_comm]
      rw [Matrix.det_apply']
      refine Finset.sum_congr rfl fun τ _ => ?_
      change _ = (Equiv.Perm.sign τ : ℤ) * ∏ p : Fin N, (Xᴴ * Y) (τ p) p
      have hpull : ∑ j : Fin N → Fin M,
            (∏ p : Fin N, star (X (j p) p)) * ((Equiv.Perm.sign τ : ℤ) * ∏ p : Fin N, Y (j (τ p)) p) =
          (Equiv.Perm.sign τ : ℤ) * ∑ j : Fin N → Fin M,
            ∏ p : Fin N, (star (X (j p) p) * Y (j p) (τ⁻¹ p)) := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun j _ => ?_
        have hYre : ∏ p : Fin N, Y (j (τ p)) p = ∏ p : Fin N, Y (j p) (τ⁻¹ p) := by
          refine Fintype.prod_equiv τ _ _ fun p => ?_
          simp
        rw [hYre, mul_left_comm, ← Finset.prod_mul_distrib]
      rw [hpull]
      have hps : ∑ j : Fin N → Fin M, ∏ p : Fin N, (star (X (j p) p) * Y (j p) (τ⁻¹ p)) =
          ∏ p : Fin N, (Xᴴ * Y) p (τ⁻¹ p) := by
        trans ∏ p : Fin N, ∑ m : Fin M, star (X m p) * Y m (τ⁻¹ p)
        · exact (Fintype.prod_sum (fun p m => star (X m p) * Y m (τ⁻¹ p))).symm
        · refine Finset.prod_congr rfl fun p _ => rfl
      rw [hps]
      have hreprod : ∏ p : Fin N, (Xᴴ * Y) p (τ⁻¹ p) = ∏ p : Fin N, (Xᴴ * Y) (τ p) p := by
        refine (Fintype.prod_equiv τ _ _ fun p => ?_).symm
        simp
      rw [hreprod]
    simp_rw [hσ_const, Finset.sum_const, Finset.card_univ, nsmul_eq_mul,
      Fintype.card_perm, Fintype.card_fin]
    norm_cast
  unfold dotProduct slaterDet
  simp only [Pi.star_apply, star_mul', Complex.star_def, map_inv₀, Complex.conj_ofReal]
  have hpull : ∑ i : Fin N → Fin M,
      ((Real.sqrt (N.factorial : ℝ) : ℝ) : ℂ)⁻¹ * (starRingEnd ℂ) (X.submatrix i id).det *
      (((Real.sqrt (N.factorial : ℝ) : ℝ) : ℂ)⁻¹ * (Y.submatrix i id).det) =
      (((Real.sqrt (N.factorial : ℝ) : ℝ) : ℂ)⁻¹ *
       ((Real.sqrt (N.factorial : ℝ) : ℝ) : ℂ)⁻¹) *
      ∑ i : Fin N → Fin M, star (X.submatrix i id).det * (Y.submatrix i id).det := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => by simp only [Complex.star_def]; ring
  rw [hpull, hsqrt_sq, hraw, ← mul_assoc, inv_mul_cancel₀ hfact_ne, one_mul]

/-- Exact unit normalization of `slaterDet X` on the complex Stiefel manifold `St(N, M)`. -/
theorem slaterDet_norm_one_on_stiefel {M N : ℕ} {X : Matrix (Fin M) (Fin N) ℂ}
    (hX : Xᴴ * X = 1) :
    dotProduct (star (slaterDet X)) (slaterDet X) = 1 := by
  rw [slaterDet_overlap_eq_det, hX, Matrix.det_one]

/-! ### 2C. Exact 1-Body & 2-Body Slater–Condon Theorem via Matrix-Unit Mixed Finite Difference -/

/-- Rank-1 matrix unit `(matUnit a k) i j = δ_{i a} δ_{j k}`. -/
def matUnit {M : ℕ} (a k : Fin M) : Matrix (Fin M) (Fin M) ℂ :=
  Matrix.of fun i j => if i = a ∧ j = k then 1 else 0

/-- Many-body 1-body operator `(oneBodyOp h *ᵥ Ψ) i = ∑_p ∑_k h (i p) k * Ψ (update i p k)`. -/
def oneBodyOp {M N : ℕ} (h : Matrix (Fin M) (Fin M) ℂ) :
    Matrix (Fin N → Fin M) (Fin N → Fin M) ℂ :=
  Matrix.of fun i j => ∑ p : Fin N, ∑ k : Fin M, if j = Function.update i p k then h (i p) k else 0

lemma oneBodyOp_mulVec {M N : ℕ} (h : Matrix (Fin M) (Fin M) ℂ)
    (Ψ : Wave N (Fin M)) (i : Fin N → Fin M) :
    (oneBodyOp h *ᵥ Ψ) i = ∑ p : Fin N, ∑ k : Fin M, h (i p) k * Ψ (Function.update i p k) := by
  simp only [Matrix.mulVec, dotProduct, oneBodyOp, Matrix.of_apply, Finset.sum_mul]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun p _ => ?_
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun k _ => ?_
  simp [ite_mul]

/-- Many-body 2-body symmetric pair interaction operator
`(twoBodyOp W *ᵥ Ψ) i = (1/2) ∑_{p ≠ q} ∑_{k, l} W (i p) (i q) k l * Ψ (update (update i p k) q l)`. -/
def twoBodyOp {M N : ℕ} (W : Fin M → Fin M → Fin M → Fin M → ℂ) :
    Matrix (Fin N → Fin M) (Fin N → Fin M) ℂ :=
  Matrix.of fun i j =>
    ((1 / 2 : ℝ) : ℂ) * ∑ p : Fin N, ∑ q : Fin N,
      if p ≠ q then
        ∑ k : Fin M, ∑ l : Fin M,
          if j = Function.update (Function.update i p k) q l then W (i p) (i q) k l else 0
      else 0

lemma twoBodyOp_mulVec {M N : ℕ} (W : Fin M → Fin M → Fin M → Fin M → ℂ)
    (Ψ : Wave N (Fin M)) (i : Fin N → Fin M) :
    (twoBodyOp W *ᵥ Ψ) i =
      ((1 / 2 : ℝ) : ℂ) * ∑ p : Fin N, ∑ q : Fin N,
        if p ≠ q then
          ∑ k : Fin M, ∑ l : Fin M,
            W (i p) (i q) k l * Ψ (Function.update (Function.update i p k) q l)
        else 0 := by
  simp only [Matrix.mulVec, dotProduct, twoBodyOp, Matrix.of_apply]
  simp_rw [mul_assoc, ← Finset.mul_sum]
  congr 1
  simp_rw [Finset.sum_mul]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun p _ => ?_
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun q _ => ?_
  by_cases hpq : p ≠ q
  · simp_rw [if_pos hpq, Finset.sum_mul]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun l _ => ?_
    simp [ite_mul]
  · simp only [hpq, ↓reduceIte, zero_mul, Finset.sum_const_zero]

/-- Rank-1 Weinstein–Aronszajn determinant identity `det (1 + Xᴴ E_{a,k} X) = 1 + (X Xᴴ)_{k,a}`. -/
private lemma det_one_add_matUnit {M N : ℕ} (X : Matrix (Fin M) (Fin N) ℂ) (a k : Fin M) :
    (1 + Xᴴ * matUnit a k * X).det = 1 + stiefelProj X k a := by
  let U : Matrix (Fin N) (Fin 1) ℂ := Matrix.of fun p _ => Xᴴ p a
  let V : Matrix (Fin 1) (Fin N) ℂ := Matrix.of fun _ q => X k q
  have hUV : Xᴴ * matUnit a k * X = U * V := by
    ext p q
    simp only [Matrix.mul_apply, matUnit, Matrix.of_apply, U, V, Fin.sum_univ_one]
    have h1 : ∀ r : Fin M,
        (∑ s : Fin M, Xᴴ p s * (if s = a ∧ r = k then (1 : ℂ) else 0)) * X r q =
        if r = k then Xᴴ p a * X k q else 0 := by
      intro r
      by_cases hr : r = k
      · subst hr; simp [Finset.sum_ite_eq']
      · simp [hr]
    simp_rw [h1]
    simp
  rw [hUV, Matrix.det_one_add_mul_comm]
  have hVU : ((1 : Matrix (Fin 1) (Fin 1) ℂ) + V * U) 0 0 = 1 + stiefelProj X k a := by
    simp only [Matrix.add_apply, Matrix.one_apply_eq, Matrix.mul_apply, U, V, Matrix.of_apply,
      stiefelProj, Matrix.conjTranspose_apply]
  rw [Matrix.det_fin_one, hVU]

/-- Rank-2 Weinstein–Aronszajn determinant identity:
`det (1 + Xᴴ (E_{a,k} + E_{b,l}) X) = (1 + P_{k,a})(1 + P_{l,b}) - P_{k,b} P_{l,a}`. -/
private lemma det_one_add_two_matUnits {M N : ℕ} (X : Matrix (Fin M) (Fin N) ℂ)
    (a b k l : Fin M) :
    (1 + Xᴴ * (matUnit a k + matUnit b l) * X).det =
      (1 + stiefelProj X k a) * (1 + stiefelProj X l b) -
        stiefelProj X k b * stiefelProj X l a := by
  let U : Matrix (Fin N) (Fin 2) ℂ := Matrix.of fun p c => if c = 0 then Xᴴ p a else Xᴴ p b
  let V : Matrix (Fin 2) (Fin N) ℂ := Matrix.of fun r q => if r = 0 then X k q else X l q
  have hUV : Xᴴ * (matUnit a k + matUnit b l) * X = U * V := by
    ext p q
    simp only [Matrix.mul_add, Matrix.add_apply, Matrix.mul_apply,
      matUnit, Matrix.of_apply, U, V, Fin.sum_univ_two, ↓reduceIte, one_ne_zero]
    have hunit : ∀ (c d : Fin M),
        ∑ r : Fin M, (∑ s : Fin M, Xᴴ p s * (if s = c ∧ r = d then (1 : ℂ) else 0)) * X r q =
          Xᴴ p c * X d q := by
      intro c d
      have h1 : ∀ r : Fin M,
          (∑ s : Fin M, Xᴴ p s * (if s = c ∧ r = d then (1 : ℂ) else 0)) * X r q =
          if r = d then Xᴴ p c * X d q else 0 := by
        intro r
        by_cases hr : r = d
        · subst hr; simp [Finset.sum_ite_eq']
        · simp [hr]
      simp_rw [h1]
      simp
    simp_rw [add_mul, Finset.sum_add_distrib]
    rw [hunit a k, hunit b l]
  rw [hUV, Matrix.det_one_add_mul_comm, Matrix.det_fin_two]
  have hVU : ∀ (r c : Fin 2), (V * U) r c =
      stiefelProj X (if r = 0 then k else l) (if c = 0 then a else b) := by
    intro r c
    simp only [Matrix.mul_apply, U, V, Matrix.of_apply, stiefelProj]
    fin_cases r <;> fin_cases c <;> simp
  simp [Matrix.add_apply, hVU]

/-- Row-replacement finite difference for a single matrix unit `E_{a,k}` on an injective tuple `i`. -/
private lemma slaterDet_matUnit_diff {M N : ℕ} (X : Matrix (Fin M) (Fin N) ℂ)
    (a k : Fin M) (i : Fin N → Fin M) (hinj : Function.Injective i) :
    slaterDet (((1 : Matrix (Fin M) (Fin M) ℂ) + matUnit a k) * X) i - slaterDet X i =
      ∑ p : Fin N, if i p = a then slaterDet X (Function.update i p k) else 0 := by
  have hrow_eq : ∀ m q, (((1 : Matrix (Fin M) (Fin M) ℂ) + matUnit a k) * X) m q =
      X m q + if m = a then X k q else 0 := by
    intro m q
    rw [Matrix.add_mul, Matrix.one_mul]
    simp only [Matrix.add_apply, Matrix.mul_apply, matUnit, Matrix.of_apply]
    congr 1
    by_cases hm : m = a
    · subst hm; simp
    · simp [hm]
  by_cases hex : ∃ p₀ : Fin N, i p₀ = a
  · obtain ⟨p₀, hp₀⟩ := hex
    have hsum : (∑ p : Fin N, if i p = a then slaterDet X (Function.update i p k) else 0) =
        slaterDet X (Function.update i p₀ k) := by
      rw [Finset.sum_eq_single p₀]
      · simp [hp₀]
      · intro p _ hp
        have hne : i p ≠ a := fun h => hp (hinj (h.trans hp₀.symm))
        simp [hne]
      · intro h; exact absurd (Finset.mem_univ _) h
    rw [hsum]
    unfold slaterDet
    rw [← mul_sub]
    congr 1
    have hmat : (((1 : Matrix (Fin M) (Fin M) ℂ) + matUnit a k) * X).submatrix i id =
        (X.submatrix i id).updateRow p₀ ((X.submatrix i id) p₀ + fun q => X k q) := by
      ext p q
      simp only [Matrix.submatrix_apply, id_eq, hrow_eq, Matrix.updateRow_apply]
      by_cases hp : p = p₀
      · subst hp; simp [hp₀]
      · have hne : i p ≠ a := fun h => hp (hinj (h.trans hp₀.symm))
        simp [hp, hne]
    have hupd : X.submatrix (Function.update i p₀ k) id =
        (X.submatrix i id).updateRow p₀ (fun q => X k q) := by
      ext p q
      simp only [Matrix.submatrix_apply, id_eq, Matrix.updateRow_apply, Function.update_apply]
      by_cases hp : p = p₀ <;> simp [hp]
    rw [hmat, Matrix.det_updateRow_add, Matrix.updateRow_eq_self, hupd]
    ring
  · push Not at hex
    have hsum : (∑ p : Fin N, if i p = a then slaterDet X (Function.update i p k) else 0) = 0 :=
      Finset.sum_eq_zero fun p _ => by simp [hex p]
    rw [hsum]
    have hmat : (((1 : Matrix (Fin M) (Fin M) ℂ) + matUnit a k) * X).submatrix i id = X.submatrix i id := by
      ext p q; simp [Matrix.submatrix_apply, hrow_eq, hex p]
    simp [slaterDet, hmat]

/-- Mixed 2nd finite difference for two matrix units `E_{a,k}, E_{b,l}` on an injective tuple `i`. -/
private lemma slaterDet_two_matUnits_mixed_diff {M N : ℕ} (X : Matrix (Fin M) (Fin N) ℂ)
    (a b k l : Fin M) (i : Fin N → Fin M) (hinj : Function.Injective i) :
    slaterDet (((1 : Matrix (Fin M) (Fin M) ℂ) + matUnit a k + matUnit b l) * X) i -
      slaterDet (((1 : Matrix (Fin M) (Fin M) ℂ) + matUnit a k) * X) i -
      slaterDet (((1 : Matrix (Fin M) (Fin M) ℂ) + matUnit b l) * X) i +
      slaterDet X i =
      ∑ p : Fin N, ∑ q : Fin N,
        if p ≠ q ∧ i p = a ∧ i q = b then
          slaterDet X (Function.update (Function.update i p k) q l)
        else 0 := by
  have hrow1 : ∀ (c d : Fin M) m r,
      (((1 : Matrix (Fin M) (Fin M) ℂ) + matUnit c d) * X) m r =
        X m r + if m = c then X d r else 0 := by
    intro c d m r
    rw [Matrix.add_mul, Matrix.one_mul]
    simp only [Matrix.add_apply, Matrix.mul_apply, matUnit, Matrix.of_apply]
    congr 1
    by_cases hm : m = c
    · subst hm; simp
    · simp [hm]
  have hrow2 : ∀ m r,
      (((1 : Matrix (Fin M) (Fin M) ℂ) + matUnit a k + matUnit b l) * X) m r =
        X m r + (if m = a then X k r else 0) + (if m = b then X l r else 0) := by
    intro m r
    rw [Matrix.add_mul, Matrix.add_mul, Matrix.one_mul]
    simp only [Matrix.add_apply, Matrix.mul_apply, matUnit, Matrix.of_apply]
    congr 1
    · congr 1
      by_cases hm : m = a
      · subst hm; simp
      · simp [hm]
    · by_cases hm : m = b
      · subst hm; simp
      · simp [hm]
  by_cases hab : a = b
  · subst hab
    have hrhs : (∑ p : Fin N, ∑ q : Fin N,
        if p ≠ q ∧ i p = a ∧ i q = a then
          slaterDet X (Function.update (Function.update i p k) q l)
        else 0) = 0 := by
      refine Finset.sum_eq_zero fun p _ => Finset.sum_eq_zero fun q _ => ?_
      split_ifs with h
      · exact absurd (hinj (h.2.1.trans h.2.2.symm)) h.1
      · rfl
    rw [hrhs]
    by_cases hex : ∃ p₀ : Fin N, i p₀ = a
    · obtain ⟨p₀, hp₀⟩ := hex
      unfold slaterDet
      have hA : ((1 + matUnit a k) * X).submatrix i id =
          (X.submatrix i id).updateRow p₀ ((X.submatrix i id) p₀ + fun r => X k r) := by
        ext p r; simp only [Matrix.submatrix_apply, id_eq, hrow1, Matrix.updateRow_apply]
        by_cases hp : p = p₀
        · subst hp; simp [hp₀]
        · have hne : i p ≠ a := fun h => hp (hinj (h.trans hp₀.symm))
          simp [hp, hne]
      have hB : ((1 + matUnit a l) * X).submatrix i id =
          (X.submatrix i id).updateRow p₀ ((X.submatrix i id) p₀ + fun r => X l r) := by
        ext p r; simp only [Matrix.submatrix_apply, id_eq, hrow1, Matrix.updateRow_apply]
        by_cases hp : p = p₀
        · subst hp; simp [hp₀]
        · have hne : i p ≠ a := fun h => hp (hinj (h.trans hp₀.symm))
          simp [hp, hne]
      have hAB : ((1 + matUnit a k + matUnit a l) * X).submatrix i id =
          (X.submatrix i id).updateRow p₀
            (((X.submatrix i id) p₀ + fun r => X k r) + fun r => X l r) := by
        ext p r; simp only [Matrix.submatrix_apply, id_eq, hrow2, Matrix.updateRow_apply]
        by_cases hp : p = p₀
        · subst hp; simp [hp₀]
        · have hne : i p ≠ a := fun h => hp (hinj (h.trans hp₀.symm))
          simp [hp, hne]
      rw [hAB, hA, hB, Matrix.det_updateRow_add, Matrix.det_updateRow_add, Matrix.det_updateRow_add,
        Matrix.updateRow_eq_self]
      ring
    · push Not at hex
      have h1 : ((1 + matUnit a k) * X).submatrix i id = X.submatrix i id := by
        ext p r; simp [Matrix.submatrix_apply, hrow1, hex p]
      have h2 : ((1 + matUnit a l) * X).submatrix i id = X.submatrix i id := by
        ext p r; simp [Matrix.submatrix_apply, hrow1, hex p]
      have h12 : ((1 + matUnit a k + matUnit a l) * X).submatrix i id = X.submatrix i id := by
        ext p r; simp [Matrix.submatrix_apply, hrow2, hex p]
      simp [slaterDet, h1, h2, h12]
  · by_cases hexA : ∃ p₀ : Fin N, i p₀ = a
    · by_cases hexB : ∃ q₀ : Fin N, i q₀ = b
      · obtain ⟨p₀, hp₀⟩ := hexA
        obtain ⟨q₀, hq₀⟩ := hexB
        have hpq0 : p₀ ≠ q₀ := fun h => hab (hp₀.symm.trans (by rw [h, hq₀]))
        have hrhs : (∑ p : Fin N, ∑ q : Fin N,
            if p ≠ q ∧ i p = a ∧ i q = b then
              slaterDet X (Function.update (Function.update i p k) q l)
            else 0) = slaterDet X (Function.update (Function.update i p₀ k) q₀ l) := by
          rw [Finset.sum_eq_single p₀]
          · rw [Finset.sum_eq_single q₀]
            · simp [hpq0, hp₀, hq₀]
            · intro q _ hq
              have hne : i q ≠ b := fun h => hq (hinj (h.trans hq₀.symm))
              simp [hne]
            · intro h; exact absurd (Finset.mem_univ _) h
          · intro p _ hp
            refine Finset.sum_eq_zero fun q _ => ?_
            have hne : i p ≠ a := fun h => hp (hinj (h.trans hp₀.symm))
            simp [hne]
          · intro h; exact absurd (Finset.mem_univ _) h
        rw [hrhs]
        unfold slaterDet
        let M0 := X.submatrix i id
        have hA : ((1 + matUnit a k) * X).submatrix i id =
            M0.updateRow p₀ (M0 p₀ + fun r => X k r) := by
          ext p r; simp only [Matrix.submatrix_apply, id_eq, hrow1, Matrix.updateRow_apply, M0]
          by_cases hp : p = p₀
          · subst hp; simp [hp₀]
          · have hne : i p ≠ a := fun h => hp (hinj (h.trans hp₀.symm))
            simp [hp, hne]
        have hB : ((1 + matUnit b l) * X).submatrix i id =
            M0.updateRow q₀ (M0 q₀ + fun r => X l r) := by
          ext p r; simp only [Matrix.submatrix_apply, id_eq, hrow1, Matrix.updateRow_apply, M0]
          by_cases hp : p = q₀
          · subst hp; simp [hq₀]
          · have hne : i p ≠ b := fun h => hp (hinj (h.trans hq₀.symm))
            simp [hp, hne]
        have hAB : ((1 + matUnit a k + matUnit b l) * X).submatrix i id =
            (M0.updateRow p₀ (M0 p₀ + fun r => X k r)).updateRow q₀ (M0 q₀ + fun r => X l r) := by
          ext p r
          simp only [Matrix.submatrix_apply, id_eq, hrow2, Matrix.updateRow_apply, M0]
          by_cases hq : p = q₀
          · subst hq; simp [hq₀, Ne.symm hab]
          · by_cases hp : p = p₀
            · subst hp; simp [hp₀, hab, hpq0]
            · have hna : i p ≠ a := fun h => hp (hinj (h.trans hp₀.symm))
              have hnb : i p ≠ b := fun h => hq (hinj (h.trans hq₀.symm))
              simp [hq, hp, hna, hnb]
        have hupd : X.submatrix (Function.update (Function.update i p₀ k) q₀ l) id =
            (M0.updateRow p₀ (fun r => X k r)).updateRow q₀ (fun r => X l r) := by
          ext p r
          simp only [Matrix.submatrix_apply, id_eq, Matrix.updateRow_apply, Function.update_apply, M0]
          by_cases hq : p = q₀
          · subst hq; simp
          · by_cases hp : p = p₀ <;> simp [hq, hp, hpq0]
        have hcomm_r : ∀ (u v : Fin N → ℂ),
            (M0.updateRow p₀ u).updateRow q₀ v = (M0.updateRow q₀ v).updateRow p₀ u := by
          intro u v; ext p r
          simp only [Matrix.updateRow_apply]
          by_cases hq : p = q₀
          · subst hq; simp [Ne.symm hpq0]
          · by_cases hp : p = p₀ <;> simp [hq, hp, hpq0]
        rw [hAB, hA, hB, hupd]
        rw [Matrix.det_updateRow_add (M0.updateRow p₀ (M0 p₀ + fun r => X k r)) q₀ (M0 q₀) (fun r => X l r)]
        rw [hcomm_r _ (M0 q₀), Matrix.updateRow_eq_self,
          hcomm_r _ (fun r => X l r), Matrix.det_updateRow_add, Matrix.det_updateRow_add,
          Matrix.det_updateRow_add, Matrix.updateRow_eq_self, Matrix.updateRow_eq_self,
          ← hcomm_r (M0 p₀) (fun r => X l r), Matrix.updateRow_eq_self,
          hcomm_r (fun r => X k r) (fun r => X l r)]
        change _ = _
        dsimp only [M0]
        ring
      · push Not at hexB
        have hrhs : (∑ p : Fin N, ∑ q : Fin N,
            if p ≠ q ∧ i p = a ∧ i q = b then
              slaterDet X (Function.update (Function.update i p k) q l)
            else 0) = 0 :=
          Finset.sum_eq_zero fun p _ => Finset.sum_eq_zero fun q _ => by simp [hexB q]
        rw [hrhs]
        have hB : ((1 + matUnit b l) * X).submatrix i id = X.submatrix i id := by
          ext p r; simp [Matrix.submatrix_apply, hrow1, hexB p]
        have hAB : ((1 + matUnit a k + matUnit b l) * X).submatrix i id =
            ((1 + matUnit a k) * X).submatrix i id := by
          ext p r; simp [Matrix.submatrix_apply, hrow1, hrow2, hexB p]
        simp [slaterDet, hB, hAB]
    · push Not at hexA
      have hrhs : (∑ p : Fin N, ∑ q : Fin N,
          if p ≠ q ∧ i p = a ∧ i q = b then
            slaterDet X (Function.update (Function.update i p k) q l)
          else 0) = 0 :=
        Finset.sum_eq_zero fun p _ => Finset.sum_eq_zero fun q _ => by simp [hexA p]
      rw [hrhs]
      have hA : ((1 + matUnit a k) * X).submatrix i id = X.submatrix i id := by
        ext p r; simp [Matrix.submatrix_apply, hrow1, hexA p]
      have hAB : ((1 + matUnit a k + matUnit b l) * X).submatrix i id =
          ((1 + matUnit b l) * X).submatrix i id := by
        ext p r; simp [Matrix.submatrix_apply, hrow1, hrow2, hexA p]
      simp [slaterDet, hA, hAB]

/-- **Exact 1-Body Slater–Condon Theorem on `St(N, M)`:**
for ANY `X ∈ St(N, M)` (`Xᴴ * X = 1`) and ANY `h : Matrix (Fin M) (Fin M) ℂ`,
`⟨slaterDet X, oneBodyOp h *ᵥ slaterDet X⟩ = (h * stiefelProj X).trace`
(whose real part equals `Module 95`'s `realFrob h (stiefelProj X)` when `hᴴ = h`). -/
theorem slater_condon_one_body {M N : ℕ} {X : Matrix (Fin M) (Fin N) ℂ}
    (hX : Xᴴ * X = 1) (h : Matrix (Fin M) (Fin M) ℂ) :
    dotProduct (star (slaterDet X)) (oneBodyOp h *ᵥ slaterDet X) = (h * stiefelProj X).trace := by
  have hunit : ∀ a k : Fin M,
      ∑ i : Fin N → Fin M, star (slaterDet X i) *
        (∑ p : Fin N, if i p = a then slaterDet X (Function.update i p k) else 0) =
      stiefelProj X k a := by
    intro a k
    have hlhs : ∑ i : Fin N → Fin M, star (slaterDet X i) *
          (∑ p : Fin N, if i p = a then slaterDet X (Function.update i p k) else 0) =
        dotProduct (star (slaterDet X)) (slaterDet ((1 + matUnit a k) * X)) -
        dotProduct (star (slaterDet X)) (slaterDet X) := by
      unfold dotProduct
      simp only [Pi.star_apply, ← Finset.sum_sub_distrib, ← mul_sub]
      refine Finset.sum_congr rfl fun i _ => ?_
      by_cases hinj : Function.Injective i
      · rw [slaterDet_matUnit_diff X a k i hinj]
      · have hzero : slaterDet X i = 0 := by
          unfold Function.Injective at hinj; push Not at hinj
          obtain ⟨p, q, hi, hpq⟩ := hinj
          exact (slaterDet_antisym_pauli_and_unitary_cov X).2.2.1 i hpq hi
        simp [hzero]
    rw [hlhs, slaterDet_overlap_eq_det, slaterDet_overlap_eq_det]
    have hmul : Xᴴ * ((1 + matUnit a k) * X) = 1 + Xᴴ * matUnit a k * X := by
      rw [Matrix.add_mul, Matrix.one_mul, Matrix.mul_add, hX, Matrix.mul_assoc]
    rw [hmul, hX, Matrix.det_one, det_one_add_matUnit]; ring
  calc dotProduct (star (slaterDet X)) (oneBodyOp h *ᵥ slaterDet X)
      = ∑ i : Fin N → Fin M, star (slaterDet X i) *
          ∑ p : Fin N, ∑ k : Fin M, h (i p) k * slaterDet X (Function.update i p k) := by
        unfold dotProduct; simp_rw [oneBodyOp_mulVec]; rfl
    _ = ∑ a : Fin M, ∑ k : Fin M, h a k *
          (∑ i : Fin N → Fin M, star (slaterDet X i) *
            ∑ p : Fin N, if i p = a then slaterDet X (Function.update i p k) else 0) := by
        trans ∑ i : Fin N → Fin M, ∑ a : Fin M, ∑ k : Fin M,
            h a k * (star (slaterDet X i) *
              ∑ p : Fin N, if i p = a then slaterDet X (Function.update i p k) else 0)
        · refine Finset.sum_congr rfl fun i _ => ?_
          rw [Finset.mul_sum]
          have hrew : ∀ p : Fin N,
              star (slaterDet X i) * ∑ k : Fin M, h (i p) k * slaterDet X (Function.update i p k) =
              ∑ a : Fin M, ∑ k : Fin M,
                if i p = a then h a k * (star (slaterDet X i) * slaterDet X (Function.update i p k))
                else 0 := by
            intro p
            rw [Finset.mul_sum]
            symm
            rw [Finset.sum_comm]
            refine Finset.sum_congr rfl fun k _ => ?_
            simp [Finset.sum_ite_eq]; ring
          simp_rw [hrew]
          rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun a _ => ?_
          rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun k _ => ?_
          rw [Finset.mul_sum, Finset.mul_sum]
          refine Finset.sum_congr rfl fun p _ => by split_ifs <;> ring
        · rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun a _ => ?_
          rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun k _ => ?_
          rw [Finset.mul_sum]
    _ = ∑ a : Fin M, ∑ k : Fin M, h a k * stiefelProj X k a := by
        refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun k _ => by rw [hunit a k]
    _ = (h * stiefelProj X).trace := by
        simp [Matrix.trace, Matrix.diag, Matrix.mul_apply]

/-- **Exact 2-Body Slater–Condon Theorem on `St(N, M)` (Direct Hartree minus Fock Exchange):**
for ANY `X ∈ St(N, M)` (`Xᴴ * X = 1`) and ANY 2-body tensor `W : Fin M → Fin M → Fin M → Fin M → ℂ`,
`⟨slaterDet X, twoBodyOp W *ᵥ slaterDet X⟩ = (1/2) ∑_{a,b,k,l} W a b k l * (P k a * P l b - P k b * P l a)`
where `P = stiefelProj X = X * Xᴴ`. -/
theorem slater_condon_two_body {M N : ℕ} {X : Matrix (Fin M) (Fin N) ℂ}
    (hX : Xᴴ * X = 1) (W : Fin M → Fin M → Fin M → Fin M → ℂ) :
    dotProduct (star (slaterDet X)) (twoBodyOp W *ᵥ slaterDet X) =
      ((1 / 2 : ℝ) : ℂ) * ∑ a : Fin M, ∑ b : Fin M, ∑ k : Fin M, ∑ l : Fin M,
        W a b k l * (stiefelProj X k a * stiefelProj X l b - stiefelProj X k b * stiefelProj X l a) := by
  have hunit2 : ∀ a b k l : Fin M,
      ∑ i : Fin N → Fin M, star (slaterDet X i) *
        (∑ p : Fin N, ∑ q : Fin N,
          if p ≠ q ∧ i p = a ∧ i q = b then
            slaterDet X (Function.update (Function.update i p k) q l)
          else 0) =
      stiefelProj X k a * stiefelProj X l b - stiefelProj X k b * stiefelProj X l a := by
    intro a b k l
    have hlhs : ∑ i : Fin N → Fin M, star (slaterDet X i) *
          (∑ p : Fin N, ∑ q : Fin N,
            if p ≠ q ∧ i p = a ∧ i q = b then
              slaterDet X (Function.update (Function.update i p k) q l)
            else 0) =
        dotProduct (star (slaterDet X)) (slaterDet ((1 + matUnit a k + matUnit b l) * X)) -
        dotProduct (star (slaterDet X)) (slaterDet ((1 + matUnit a k) * X)) -
        dotProduct (star (slaterDet X)) (slaterDet ((1 + matUnit b l) * X)) +
        dotProduct (star (slaterDet X)) (slaterDet X) := by
      unfold dotProduct
      simp only [Pi.star_apply, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun i _ => ?_
      by_cases hinj : Function.Injective i
      · rw [← slaterDet_two_matUnits_mixed_diff X a b k l i hinj]; ring
      · have hzero : slaterDet X i = 0 := by
          unfold Function.Injective at hinj; push Not at hinj
          obtain ⟨p, q, hi, hpq⟩ := hinj
          exact (slaterDet_antisym_pauli_and_unitary_cov X).2.2.1 i hpq hi
        simp [hzero]
    rw [hlhs, slaterDet_overlap_eq_det, slaterDet_overlap_eq_det, slaterDet_overlap_eq_det,
      slaterDet_overlap_eq_det]
    have hm1 : Xᴴ * ((1 + matUnit a k) * X) = 1 + Xᴴ * matUnit a k * X := by
      rw [Matrix.add_mul, Matrix.one_mul, Matrix.mul_add, hX, Matrix.mul_assoc]
    have hm2 : Xᴴ * ((1 + matUnit b l) * X) = 1 + Xᴴ * matUnit b l * X := by
      rw [Matrix.add_mul, Matrix.one_mul, Matrix.mul_add, hX, Matrix.mul_assoc]
    have hm12 : Xᴴ * ((1 + matUnit a k + matUnit b l) * X) =
        1 + Xᴴ * (matUnit a k + matUnit b l) * X := by
      rw [add_assoc, Matrix.add_mul, Matrix.one_mul, Matrix.mul_add, hX, Matrix.mul_assoc]
    rw [hm12, hm1, hm2, hX, Matrix.det_one, det_one_add_two_matUnits, det_one_add_matUnit,
      det_one_add_matUnit]
    ring
  unfold dotProduct
  simp only [Pi.star_apply, twoBodyOp_mulVec]
  simp_rw [← mul_assoc, mul_comm (star (slaterDet X _)) ((1 / 2 : ℝ) : ℂ), mul_assoc,
    ← Finset.mul_sum]
  congr 1
  trans ∑ a : Fin M, ∑ b : Fin M, ∑ k : Fin M, ∑ l : Fin M,
      W a b k l * (∑ i : Fin N → Fin M, star (slaterDet X i) *
        ∑ p : Fin N, ∑ q : Fin N,
          if p ≠ q ∧ i p = a ∧ i q = b then
            slaterDet X (Function.update (Function.update i p k) q l)
          else 0)
  · trans ∑ i : Fin N → Fin M, ∑ a : Fin M, ∑ b : Fin M, ∑ k : Fin M, ∑ l : Fin M,
        W a b k l * (star (slaterDet X i) *
          ∑ p : Fin N, ∑ q : Fin N,
            if p ≠ q ∧ i p = a ∧ i q = b then
              slaterDet X (Function.update (Function.update i p k) q l)
            else 0)
    · refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum]
      have hrew : ∀ p : Fin N,
          star (slaterDet X i) * (∑ q : Fin N, if p ≠ q then
            ∑ k : Fin M, ∑ l : Fin M,
              W (i p) (i q) k l * slaterDet X (Function.update (Function.update i p k) q l) else 0) =
          ∑ a : Fin M, ∑ b : Fin M, ∑ k : Fin M, ∑ l : Fin M,
            ∑ q : Fin N,
              if p ≠ q ∧ i p = a ∧ i q = b then
                W a b k l * (star (slaterDet X i) *
                  slaterDet X (Function.update (Function.update i p k) q l))
              else 0 := by
        intro p
        rw [Finset.mul_sum]
        have hqrew : ∀ q : Fin N,
            star (slaterDet X i) * (if p ≠ q then
              ∑ k : Fin M, ∑ l : Fin M,
                W (i p) (i q) k l * slaterDet X (Function.update (Function.update i p k) q l) else 0) =
            ∑ a : Fin M, ∑ b : Fin M, ∑ k : Fin M, ∑ l : Fin M,
              if p ≠ q ∧ i p = a ∧ i q = b then
                W a b k l * (star (slaterDet X i) *
                  slaterDet X (Function.update (Function.update i p k) q l))
              else 0 := by
          intro q
          by_cases hpq : p ≠ q
          · have hand : ∀ P : Prop, (p ≠ q ∧ P) ↔ P := fun _ => and_iff_right hpq
            rw [if_pos hpq]
            simp_rw [hand]
            symm
            rw [Finset.sum_eq_single (i p)]
            · rw [Finset.sum_eq_single (i q)]
              · simp only [true_and, ↓reduceIte, Finset.mul_sum]
                refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun l _ => by ring
              · intro b _ hb
                refine Finset.sum_eq_zero fun k _ => Finset.sum_eq_zero fun l _ => by
                  simp [Ne.symm hb]
              · intro h; exact absurd (Finset.mem_univ _) h
            · intro a _ ha
              refine Finset.sum_eq_zero fun b _ => Finset.sum_eq_zero fun k _ =>
                Finset.sum_eq_zero fun l _ => by simp [Ne.symm ha]
            · intro h; exact absurd (Finset.mem_univ _) h
          · simp only [hpq, false_and, ↓reduceIte, mul_zero, Finset.sum_const_zero]
        simp_rw [hqrew]
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun a _ => ?_
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun b _ => ?_
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun k _ => ?_
        rw [Finset.sum_comm]
      simp_rw [hrew]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun a _ => ?_
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun b _ => ?_
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun k _ => ?_
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun l _ => ?_
      rw [Finset.mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun p _ => ?_
      rw [Finset.mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun q _ => by split_ifs <;> ring
    · rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun a _ => ?_
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun b _ => ?_
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun k _ => ?_
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun l _ => ?_
      rw [Finset.mul_sum]
  · refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ =>
      Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun l _ => by rw [hunit2 a b k l]

/-- Exact Hartree–Fock interaction linear operator `L_W(A)_{a k} = ∑_{b l} (W a b k l - W a b l k) A l b`
directly feeding into Module 95's `electronicEnergy h L X` and `electronicEnergy_hasDerivAt`. -/
def hartreeFockL {M : ℕ} (W : Fin M → Fin M → Fin M → Fin M → ℂ) :
    Matrix (Fin M) (Fin M) ℂ →ₗ[ℝ] Matrix (Fin M) (Fin M) ℂ where
  toFun A := Matrix.of fun a k => ∑ b : Fin M, ∑ l : Fin M, (W a b k l - W a b l k) * A l b
  map_add' A B := by
    ext a k; simp only [Matrix.of_apply, Matrix.add_apply, mul_add, Finset.sum_add_distrib]
  map_smul' r A := by
    ext a k
    simp only [Matrix.of_apply, Matrix.smul_apply, RingHom.id_apply,
      Complex.real_smul, Finset.mul_sum]
    refine Finset.sum_congr rfl fun b _ => Finset.sum_congr rfl fun l _ => by ring

/-- Exact Hermiticity preservation, Frobenius self-adjointness, and **EXACT RECOVERY OF MODULE 95'S
`electronicEnergy h (hartreeFockL W) X`** directly from the many-body OS Slater expectation value! -/
theorem slater_condon_recovers_module95_electronicEnergy {M N : ℕ}
    (h : Matrix (Fin M) (Fin M) ℂ) (hh : hᴴ = h)
    (W : Fin M → Fin M → Fin M → Fin M → ℂ)
    (hWherm : ∀ a b k l, W a b k l = star (W k l a b))
    (hWsym : ∀ a b k l, W b a l k = W a b k l) :
    (∀ P : Matrix (Fin M) (Fin M) ℂ, Pᴴ = P → (hartreeFockL W P)ᴴ = hartreeFockL W P) ∧
    (∀ A B : Matrix (Fin M) (Fin M) ℂ,
      realFrob A (hartreeFockL W B) = realFrob (hartreeFockL W A) B) ∧
    (∀ {X : Matrix (Fin M) (Fin N) ℂ}, Xᴴ * X = 1 →
      (dotProduct (star (slaterDet X)) ((oneBodyOp h + twoBodyOp W) *ᵥ slaterDet X)).re =
        electronicEnergy h (hartreeFockL W) X) := by
  have hLherm : ∀ P : Matrix (Fin M) (Fin M) ℂ, Pᴴ = P → (hartreeFockL W P)ᴴ = hartreeFockL W P := by
    intro P hP
    ext a k
    simp only [Matrix.conjTranspose_apply, hartreeFockL, LinearMap.coe_mk, AddHom.coe_mk,
      Matrix.of_apply, star_sum, star_mul', star_sub]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun b _ => Finset.sum_congr rfl fun l _ => ?_
    have hPbl : star (P b l) = P l b := by
      have := congrFun (congrFun hP l) b
      simpa [Matrix.conjTranspose_apply] using this
    have h1 : star (W k l a b) = W a b k l := (hWherm a b k l).symm
    have h2 : star (W k l b a) = W a b l k := by
      rw [← hWsym k l b a, ← hWherm a b l k]
    rw [hPbl, h1, h2]
  have hLsa : ∀ A B : Matrix (Fin M) (Fin M) ℂ,
      realFrob A (hartreeFockL W B) = realFrob (hartreeFockL W A) B := by
    intro A B
    rw [realFrob_eq_trace_re, realFrob_eq_trace_re]
    simp only [Matrix.trace, Matrix.diag, Matrix.mul_apply, Matrix.conjTranspose_apply,
      hartreeFockL, LinearMap.coe_mk, AddHom.coe_mk, Matrix.of_apply, Complex.re_sum]
    have hl : ∑ k : Fin M, ∑ a : Fin M,
        (star (A a k) * ∑ b : Fin M, ∑ l : Fin M, (W a b k l - W a b l k) * B l b).re =
        ∑ a : Fin M, ∑ b : Fin M, ∑ k : Fin M, ∑ l : Fin M,
          (star (A a k) * (W a b k l - W a b l k) * B l b).re := by
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun a _ => ?_
      trans ∑ k : Fin M, ∑ b : Fin M, ∑ l : Fin M,
          (star (A a k) * (W a b k l - W a b l k) * B l b).re
      · refine Finset.sum_congr rfl fun k _ => ?_
        simp_rw [Finset.mul_sum, Complex.re_sum, mul_assoc]
      · rw [Finset.sum_comm]
    have hr : ∑ l : Fin M, ∑ b : Fin M,
        (star (∑ a : Fin M, ∑ k : Fin M, (W b a l k - W b a k l) * A k a) * B b l).re =
        ∑ a : Fin M, ∑ b : Fin M, ∑ k : Fin M, ∑ l : Fin M,
          (star (A a k) * (W a b k l - W a b l k) * B l b).re := by
      -- Expand inner sums, keeping names `(l', b', k', a')` -> `(l, b, k, a)`
      have hexp : ∑ l : Fin M, ∑ b : Fin M,
            (star (∑ a : Fin M, ∑ k : Fin M, (W b a l k - W b a k l) * A k a) * B b l).re =
          ∑ b : Fin M, ∑ l : Fin M, ∑ k : Fin M, ∑ a : Fin M,
            (star (A a k) * (W a b k l - W a b l k) * B l b).re := by
        refine Finset.sum_congr rfl fun b _ => Finset.sum_congr rfl fun l _ => ?_
        simp_rw [star_sum, Finset.sum_mul, Complex.re_sum, star_mul', star_sub]
        refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun a _ => ?_
        have hw1 : star (W l k b a) = W a b k l := by
          rw [← hWsym l k b a, ← hWherm a b k l]
        have hw2 : star (W l k a b) = W a b l k := (hWherm a b l k).symm
        rw [hw1, hw2]; congr 1; ring
      rw [hexp, Finset.sum_comm]
      -- Now `∑ l, ∑ b, ∑ k, ∑ a`: move `a` outermost, then `b`, then `k`, then `l`
      have hs1 : ∑ l : Fin M, ∑ b : Fin M, ∑ k : Fin M, ∑ a : Fin M,
            (star (A a k) * (W a b k l - W a b l k) * B l b).re =
          ∑ b : Fin M, ∑ k : Fin M, ∑ a : Fin M, ∑ l : Fin M,
            (star (A a k) * (W a b k l - W a b l k) * B l b).re := by
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun b _ => ?_
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun k _ => ?_
        rw [Finset.sum_comm]
      rw [hs1]
      trans ∑ b : Fin M, ∑ a : Fin M, ∑ k : Fin M, ∑ l : Fin M,
          (star (A a k) * (W a b k l - W a b l k) * B l b).re
      · refine Finset.sum_congr rfl fun b _ => Finset.sum_comm
      · exact Finset.sum_comm
    rw [hl, hr]
  have henergy : ∀ {X : Matrix (Fin M) (Fin N) ℂ}, Xᴴ * X = 1 →
      (dotProduct (star (slaterDet X)) ((oneBodyOp h + twoBodyOp W) *ᵥ slaterDet X)).re =
        electronicEnergy h (hartreeFockL W) X := by
    intro X hX
    rw [Matrix.add_mulVec, dotProduct_add, Complex.add_re,
      slater_condon_one_body hX h, slater_condon_two_body hX W]
    unfold electronicEnergy
    have h1 : ((h * stiefelProj X).trace).re = realFrob h (stiefelProj X) := by
      rw [realFrob_eq_trace_re, hh]
    have hP : (stiefelProj X)ᴴ = stiefelProj X := by
      unfold stiefelProj; rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose]
    have h2 : (((1 / 2 : ℝ) : ℂ) * ∑ a : Fin M, ∑ b : Fin M, ∑ k : Fin M, ∑ l : Fin M,
        W a b k l * (stiefelProj X k a * stiefelProj X l b - stiefelProj X k b * stiefelProj X l a)).re =
        (1 / 2 : ℝ) * realFrob (stiefelProj X) (hartreeFockL W (stiefelProj X)) := by
      rw [Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero]
      congr 1
      rw [realFrob_eq_trace_re, hP]
      simp only [Matrix.trace, Matrix.diag, Matrix.mul_apply, hartreeFockL, LinearMap.coe_mk,
        AddHom.coe_mk, Matrix.of_apply]
      trans (∑ a : Fin M, ∑ k : Fin M, ∑ b : Fin M, ∑ l : Fin M,
          (W a b k l - W a b l k) * stiefelProj X k a * stiefelProj X l b).re
      · congr 1
        have hstep1 : ∑ a : Fin M, ∑ b : Fin M, ∑ k : Fin M, ∑ l : Fin M,
              W a b k l * (stiefelProj X k a * stiefelProj X l b -
                stiefelProj X k b * stiefelProj X l a) =
            (∑ a : Fin M, ∑ b : Fin M, ∑ k : Fin M, ∑ l : Fin M,
              W a b k l * stiefelProj X k a * stiefelProj X l b) -
            (∑ a : Fin M, ∑ b : Fin M, ∑ k : Fin M, ∑ l : Fin M,
              W a b k l * stiefelProj X k b * stiefelProj X l a) := by
          simp_rw [← Finset.sum_sub_distrib]
          refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ =>
            Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun l _ => by ring
        have hswap : ∑ a : Fin M, ∑ b : Fin M, ∑ k : Fin M, ∑ l : Fin M,
              W a b k l * stiefelProj X k b * stiefelProj X l a =
            ∑ a : Fin M, ∑ b : Fin M, ∑ k : Fin M, ∑ l : Fin M,
              W a b l k * stiefelProj X k a * stiefelProj X l b := by
          refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
          rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun l _ => by ring
        rw [hstep1, hswap]
        simp_rw [← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl fun a _ => ?_
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun b _ =>
          Finset.sum_congr rfl fun l _ => by ring
      · congr 1
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun a _ => ?_
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun b _ => ?_
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun l _ => by ring
    rw [h1, h2]
  exact ⟨hLherm, hLsa, henergy⟩

/-! ### 2D. Three Clean Variational Statements (Rayleigh–Ritz Ceiling + Non-Interacting
        Saturation, Unsubtracted Living Ordering, and Reference-Subtracted Screening Sign) -/

/-- **Variational Statement 1 (Rayleigh–Ritz Ceiling & Exact Non-Interacting Saturation):**
1. For ANY many-body Hamiltonian `H_N`, any lower bound `E_0` on the antisymmetric sector
   `Im(P_-)` satisfies `E_0 ≤ Re ⟨slaterDet X, H_N slaterDet X⟩` for every `X ∈ St(N, M)`
   (so `E_corr := E_0 - E_HF ≤ 0`);
2. At `W = 0` for diagonal `h = diagonal lam` (`Monotone lam`, `1 ≤ N ≤ M`), EVERY normalized
   antisymmetric state `Ψ ∈ Im(P_-)` satisfies `stiefelMinEnergy lam N hNM ≤ Re ⟨Ψ, oneBodyOp h Ψ⟩`,
   attained identically by `slaterDet (stiefelGroundMat M N hNM)`! -/
theorem rayleigh_ritz_ceiling_and_free_saturation {M N : ℕ} :
    (∀ (H_N : Matrix (Fin N → Fin M) (Fin N → Fin M) ℂ) (E_0 : ℝ),
      (∀ Ψ : Wave N (Fin M), antisymProj N (Fin M) *ᵥ Ψ = Ψ →
        dotProduct (star Ψ) Ψ = 1 → E_0 ≤ (dotProduct (star Ψ) (H_N *ᵥ Ψ)).re) →
      ∀ {X : Matrix (Fin M) (Fin N) ℂ}, Xᴴ * X = 1 →
        E_0 ≤ (dotProduct (star (slaterDet X)) (H_N *ᵥ slaterDet X)).re) ∧
    (0 < N → ∀ (hNM : N ≤ M) (lam : Fin M → ℝ), Monotone lam →
      let h : Matrix (Fin M) (Fin M) ℂ := Matrix.diagonal (fun m => (lam m : ℂ))
      (∀ Ψ : Wave N (Fin M),
        (∀ σ : Equiv.Perm (Fin N), permMat N (Fin M) σ *ᵥ Ψ = permSignC σ • Ψ) →
        (∑ i : Fin N → Fin M, Complex.normSq (Ψ i) = 1) →
        stiefelMinEnergy lam N hNM ≤ (dotProduct (star Ψ) (oneBodyOp h *ᵥ Ψ)).re) ∧
      (dotProduct (star (slaterDet (stiefelGroundMat M N hNM)))
        (oneBodyOp h *ᵥ slaterDet (stiefelGroundMat M N hNM))).re =
        stiefelMinEnergy lam N hNM) := by
  constructor
  · intro H_N E_0 hlow X hX
    exact hlow (slaterDet X) (slaterDet_antisym_pauli_and_unitary_cov X).2.1
      (slaterDet_norm_one_on_stiefel hX)
  · intro hN hNM lam hmono h
    have hdiag_act : ∀ (Ψ : Wave N (Fin M)),
        (dotProduct (star Ψ) (oneBodyOp h *ᵥ Ψ)).re =
          ∑ i : Fin N → Fin M, (∑ p : Fin N, lam (i p)) * Complex.normSq (Ψ i) := by
      intro Ψ
      unfold dotProduct
      simp only [Pi.star_apply, oneBodyOp_mulVec, Complex.re_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      have hterm : ∑ p : Fin N, ∑ k : Fin M, h (i p) k * Ψ (Function.update i p k) =
          (∑ p : Fin N, (lam (i p) : ℂ)) * Ψ i := by
        rw [Finset.sum_mul]
        refine Finset.sum_congr rfl fun p _ => ?_
        rw [Finset.sum_eq_single (i p)]
        · simp [h, Function.update_eq_self]
        · intro k _ hk; simp [h, Matrix.diagonal_apply_ne _ (Ne.symm hk)]
        · intro hm; exact absurd (Finset.mem_univ _) hm
      rw [hterm, ← Complex.ofReal_sum]
      have hre : (star (Ψ i) * ((∑ p : Fin N, lam (i p) : ℝ) * Ψ i)).re =
          (∑ p : Fin N, lam (i p)) * Complex.normSq (Ψ i) := by
        have hm : star (Ψ i) * ((∑ p : Fin N, lam (i p) : ℝ) * Ψ i) =
            ((∑ p : Fin N, lam (i p) : ℝ) : ℂ) * (star (Ψ i) * Ψ i) := by ring
        rw [hm, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero]
        congr 1
        simp only [Complex.normSq_apply, Complex.mul_re, Complex.star_def,
          Complex.conj_re, Complex.conj_im]; ring
      exact hre
    constructor
    · intro Ψ hanti hnorm
      rw [hdiag_act Ψ]
      have hbound : ∀ i : Fin N → Fin M,
          stiefelMinEnergy lam N hNM * Complex.normSq (Ψ i) ≤
            (∑ p : Fin N, lam (i p)) * Complex.normSq (Ψ i) := by
        intro i
        by_cases hinj : Function.Injective i
        · refine mul_le_mul_of_nonneg_right ?_ (Complex.normSq_nonneg _)
          -- For injective `i : Fin N → Fin M`, sorting its image shows `∑_{k < N} lam k ≤ ∑_p lam (i p)`
          let S : Finset (Fin M) := Finset.univ.image i
          have hcard : S.card = N := by
            rw [Finset.card_image_of_injective _ hinj, Finset.card_univ, Fintype.card_fin]
          have hsumS : ∑ p : Fin N, lam (i p) = ∑ m ∈ S, lam m := by
            rw [Finset.sum_image (fun p _ q _ h => hinj h)]
          rw [hsumS]
          -- Compare `S` against `I = {m : Fin M | m.1 < N}` via the threshold `μ = lam (N - 1)`
          let idxF : Fin M := ⟨N - 1, lt_of_lt_of_le (Nat.sub_lt hN zero_lt_one) hNM⟩
          let μ : ℝ := lam idxF
          let I : Finset (Fin M) := Finset.univ.filter (fun m : Fin M => m.1 < N)
          have hcardI : I.card = N := by
            have hbij : I = Finset.univ.image (fun k : Fin N => (⟨k.1, lt_of_lt_of_le k.2 hNM⟩ : Fin M)) := by
              ext m; simp only [I, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image]
              exact ⟨fun hm => ⟨⟨m.1, hm⟩, Fin.ext rfl⟩, fun ⟨k, hk⟩ => hk ▸ k.2⟩
            rw [hbij, Finset.card_image_of_injective]
            · simp
            · intro a b hab; exact Fin.ext (by simpa using congrArg Fin.val hab)
          have hsumI : ∑ m ∈ I, lam m = stiefelMinEnergy lam N hNM := by
            unfold stiefelMinEnergy
            symm
            refine Finset.sum_bij (fun (k : Fin N) _ => (⟨k.1, lt_of_lt_of_le k.2 hNM⟩ : Fin M))
              (fun k _ => Finset.mem_filter.mpr ⟨Finset.mem_univ _, k.2⟩)
              (fun a _ b _ hab => Fin.ext (by simpa using congrArg Fin.val hab))
              (fun m hm => ⟨⟨m.1, (Finset.mem_filter.mp hm).2⟩, Finset.mem_univ _, Fin.ext rfl⟩)
              (fun _ _ => rfl)
          rw [← hsumI]
          have hshiftS : ∑ m ∈ S, lam m - (N : ℝ) * μ = ∑ m ∈ S, (lam m - μ) := by
            rw [Finset.sum_sub_distrib, Finset.sum_const, hcard, nsmul_eq_mul]
          have hshiftI : ∑ m ∈ I, lam m - (N : ℝ) * μ = ∑ m ∈ I, (lam m - μ) := by
            rw [Finset.sum_sub_distrib, Finset.sum_const, hcardI, nsmul_eq_mul]
          suffices hdiff : ∑ m ∈ I, (lam m - μ) ≤ ∑ m ∈ S, (lam m - μ) by linarith
          have hpart : ∀ A B : Finset (Fin M), A ∩ B ∪ A \ B = A := by
            intro A B; ext m; simp only [Finset.mem_union, Finset.mem_inter, Finset.mem_sdiff]; tauto
          have h1 : ∑ m ∈ I, (lam m - μ) =
              ∑ m ∈ I ∩ S, (lam m - μ) + ∑ m ∈ I \ S, (lam m - μ) := by
            rw [← Finset.sum_union (Finset.disjoint_sdiff.mono_left Finset.inter_subset_right),
              hpart I S]
          have h2 : ∑ m ∈ S, (lam m - μ) =
              ∑ m ∈ S ∩ I, (lam m - μ) + ∑ m ∈ S \ I, (lam m - μ) := by
            rw [← Finset.sum_union (Finset.disjoint_sdiff.mono_left Finset.inter_subset_right),
              hpart S I]
          rw [h1, h2, Finset.inter_comm S I]
          have hneg : ∑ m ∈ I \ S, (lam m - μ) ≤ 0 := by
            refine Finset.sum_nonpos fun m hm => ?_
            have hlt : m.1 < N := (Finset.mem_filter.mp (Finset.mem_sdiff.mp hm).1).2
            exact sub_nonpos.mpr (hmono (Nat.le_sub_one_of_lt hlt))
          have hpos : 0 ≤ ∑ m ∈ S \ I, (lam m - μ) := by
            refine Finset.sum_nonneg fun m hm => ?_
            have hge : ¬(m.1 < N) := fun hlt =>
              (Finset.mem_sdiff.mp hm).2 (Finset.mem_filter.mpr ⟨Finset.mem_univ _, hlt⟩)
            have hle : idxF ≤ m := by change N - 1 ≤ m.1; omega
            exact sub_nonneg.mpr (hmono hle)
          linarith
        · have hzero : Ψ i = 0 := by
            unfold Function.Injective at hinj; push Not at hinj
            obtain ⟨p, q, hi, hpq⟩ := hinj
            have hsw := congrFun (hanti (Equiv.swap p q)) i
            rw [permMat_mulVec, permSignC_swap hpq] at hsw
            have hfix : (fun r => i (Equiv.swap p q r)) = i := by
              funext r
              by_cases hrp : r = p
              · subst hrp; simp [hi]
              · by_cases hrq : r = q
                · subst hrq; simp [hi]
                · simp [Equiv.swap_apply_of_ne_of_ne hrp hrq]
            rw [hfix] at hsw
            simp only [Pi.smul_apply, smul_eq_mul, neg_one_mul] at hsw
            have h2 : (2 : ℂ) * Ψ i = 0 := by linear_combination hsw
            exact (mul_eq_zero.mp h2).resolve_left (by norm_num)
          simp [hzero]
      calc stiefelMinEnergy lam N hNM
          = stiefelMinEnergy lam N hNM * ∑ i : Fin N → Fin M, Complex.normSq (Ψ i) := by
            rw [hnorm, mul_one]
        _ = ∑ i : Fin N → Fin M, stiefelMinEnergy lam N hNM * Complex.normSq (Ψ i) :=
            Finset.mul_sum _ _ _
        _ ≤ ∑ i : Fin N → Fin M, (∑ p : Fin N, lam (i p)) * Complex.normSq (Ψ i) :=
            Finset.sum_le_sum fun i _ => hbound i
    · have hX := (stiefel_ky_fan_lower_bound hN hNM lam hmono).2.1
      rw [slater_condon_one_body hX h]
      simp only [Matrix.trace, Matrix.diag, Matrix.mul_apply, h, Matrix.diagonal_apply,
        ite_mul, zero_mul, Finset.sum_ite_eq, Finset.mem_univ, ↓reduceIte, Complex.re_sum,
        Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero]
      have hdiagP : ∀ m : Fin M, (stiefelProj (stiefelGroundMat M N hNM) m m).re =
          if m.1 < N then 1 else 0 := by
        intro m
        simp only [stiefelProj, Matrix.mul_apply, Matrix.conjTranspose_apply, stiefelGroundMat,
          Complex.re_sum]
        by_cases hm : m.1 < N
        · rw [if_pos hm, Finset.sum_eq_single (⟨m.1, hm⟩ : Fin N)]
          · simp
          · intro a _ ha
            have hne : m.1 ≠ a.1 := fun h => ha (Fin.ext h.symm)
            simp [hne]
          · intro h; exact absurd (Finset.mem_univ _) h
        · rw [if_neg hm]
          refine Finset.sum_eq_zero fun a _ => ?_
          have hne : m.1 ≠ a.1 := by omega
          simp [hne]
      simp_rw [hdiagP, mul_ite, mul_one, mul_zero]
      rw [← Finset.sum_filter]
      symm
      unfold stiefelMinEnergy
      refine Finset.sum_bij (fun (k : Fin N) _ => (⟨k.1, lt_of_lt_of_le k.2 hNM⟩ : Fin M))
        (fun k _ => Finset.mem_filter.mpr ⟨Finset.mem_univ _, k.2⟩)
        (fun a _ b _ hab => Fin.ext (by simpa using congrArg Fin.val hab))
        (fun m hm => ⟨⟨m.1, (Finset.mem_filter.mp hm).2⟩, Finset.mem_univ _, Fin.ext rfl⟩)
        (fun _ _ => by simp)

/-- **Variational Statements 2 & 3 (Joint Unsubtracted Living Ordering AND Reference-Subtracted
Screening Sign `ΔU_net ≥ 0`, Resolving the `EXP-LP-095` Sign Convention):**
1. Before bare-nucleus reference subtraction, the relaxed living equilibrium free energy lies
   at or below the frozen vacuum energy (`E_clr r s ≤ K_vac r * s`);
2. After subtracting the separately relaxed bare-nuclear vacuum energy (`EXP-LP-095` convention),
   `ΔU_net = ∑_e w_e u_* (softeningExcess r (s_nuc e) - softeningExcess r (s_tot e))` satisfies
   `0 ≤ ΔU_net` whenever electron screening reduces field strain (`0 ≤ s_tot e ≤ s_nuc e`), and
   `0 < ΔU_net` whenever any positive-weight node has strict screening `s_tot e < s_nuc e`! -/
theorem living_unsubtracted_ordering_and_reference_subtracted_screening_sign
    {ι : Type*} [Fintype ι] {r uStar : ℝ} (hr : 4 < r) (hu : 0 < uStar)
    (w s_nuc s_tot : ι → ℝ) (hw : ∀ i, 0 ≤ w i)
    (hst : ∀ i, 0 ≤ s_tot i) (hscr : ∀ i, s_tot i ≤ s_nuc i) :
    (∑ i : ι, w i * uStar * E_clr r (s_tot i) ≤
      ∑ i : ι, w i * uStar * (K_vac r * s_tot i)) ∧
    (0 ≤ ∑ i : ι, w i * uStar * (softeningExcess r (s_nuc i) - softeningExcess r (s_tot i))) ∧
    ((∃ i : ι, 0 < w i ∧ s_tot i < s_nuc i) →
      0 < ∑ i : ι, w i * uStar * (softeningExcess r (s_nuc i) - softeningExcess r (s_tot i))) := by
  have hr0 : 0 < r := by linarith
  have hmono_se : ∀ a b : ℝ, 0 ≤ a → a ≤ b → softeningExcess r a ≤ softeningExcess r b := by
    intro a b ha hab
    rcases eq_or_lt_of_le hab with rfl | hlt
    · exact le_rfl
    · have hderiv : ∀ x ∈ Set.Icc a b,
          HasDerivAt (softeningExcess r) (K_vac r - K_eq r (1 - x)) x :=
        fun x _ => softeningExcess_hasDerivAt hr0 x
      have hnn : ∀ x ∈ Set.Icc a b, 0 ≤ K_vac r - K_eq r (1 - x) :=
        fun x hx => softeningExcess_deriv_nonneg hr0 (le_trans ha hx.1)
      exact monotoneOn_of_deriv_nonneg (convex_Icc a b)
        (fun x hx => (hderiv x hx).continuousAt.continuousWithinAt)
        (fun x hx => (hderiv x (interior_subset hx)).differentiableAt.differentiableWithinAt)
        (fun x hx => by rw [(hderiv x (interior_subset hx)).deriv]; exact hnn x (interior_subset hx))
        ⟨le_rfl, hab⟩ ⟨hab, le_rfl⟩ hab
  have hstrict_se : ∀ a b : ℝ, 0 ≤ a → a < b → softeningExcess r a < softeningExcess r b := by
    intro a b ha hab
    have hderiv : ∀ x ∈ Set.Icc a b,
        HasDerivAt (softeningExcess r) (K_vac r - K_eq r (1 - x)) x :=
      fun x _ => softeningExcess_hasDerivAt hr0 x
    have hpos : ∀ x ∈ interior (Set.Icc a b), 0 < K_vac r - K_eq r (1 - x) := by
      intro x hx
      rw [interior_Icc] at hx
      exact softeningExcess_deriv_pos hr (lt_of_le_of_lt ha hx.1)
    exact strictMonoOn_of_deriv_pos (convex_Icc a b)
      (fun x hx => (hderiv x hx).continuousAt.continuousWithinAt)
      (fun x hx => by rw [(hderiv x (interior_subset hx)).deriv]; exact hpos x hx)
      ⟨le_rfl, hab.le⟩ ⟨hab.le, le_rfl⟩ hab
  refine ⟨?_, ?_, ?_⟩
  · refine Finset.sum_le_sum fun i _ => ?_
    have hse := softeningExcess_nonneg hr (hst i)
    unfold softeningExcess at hse
    exact mul_le_mul_of_nonneg_left (by linarith) (mul_nonneg (hw i) hu.le)
  · refine Finset.sum_nonneg fun i _ => ?_
    exact mul_nonneg (mul_nonneg (hw i) hu.le) (sub_nonneg.mpr (hmono_se _ _ (hst i) (hscr i)))
  · rintro ⟨i₀, hwi₀, hlti₀⟩
    refine Finset.sum_pos' (fun i _ =>
      mul_nonneg (mul_nonneg (hw i) hu.le) (sub_nonneg.mpr (hmono_se _ _ (hst i) (hscr i))))
      ⟨i₀, Finset.mem_univ i₀,
        mul_pos (mul_pos hwi₀ hu) (sub_pos.mpr (hstrict_se _ _ (hst i₀) hlti₀))⟩

/-- **HEADLINE PART 2 (`.mathematics`) — GENERAL-`M` CAR FOCK SPACE, EXACT 1-BODY & 2-BODY
SLATER–CONDON RECOVERY OF MODULE 95, RAYLEIGH–RITZ CEILING & LIVING SCREENING SIGN:** -/
theorem general_car_slater_condon_module95_recovery_and_variational_law :
    (∀ {M : ℕ},
      (∀ j k : Fin M, createOpM j * createOpM k + createOpM k * createOpM j = 0) ∧
      (∀ j k : Fin M, annihOpM j * annihOpM k + annihOpM k * annihOpM j = 0) ∧
      (∀ j k : Fin M, annihOpM j * createOpM k + createOpM k * annihOpM j =
        if j = k then 1 else 0) ∧
      (∀ k : Fin M, numberOpM k * numberOpM k = numberOpM k) ∧
      (∀ μ : Fin M → ℝ, ∑ s : FockStateM M, ∏ k ∈ s, μ k = ∏ k : Fin M, (1 + μ k))) ∧
    (∀ {M N : ℕ} (X Y : Matrix (Fin M) (Fin N) ℂ),
      dotProduct (star (slaterDet X)) (slaterDet Y) = (Xᴴ * Y).det) ∧
    (∀ {M N : ℕ} (h : Matrix (Fin M) (Fin M) ℂ), hᴴ = h →
      ∀ (W : Fin M → Fin M → Fin M → Fin M → ℂ),
      (∀ a b k l, W a b k l = star (W k l a b)) →
      (∀ a b k l, W b a l k = W a b k l) →
      (∀ P : Matrix (Fin M) (Fin M) ℂ, Pᴴ = P → (hartreeFockL W P)ᴴ = hartreeFockL W P) ∧
      (∀ A B : Matrix (Fin M) (Fin M) ℂ,
        realFrob A (hartreeFockL W B) = realFrob (hartreeFockL W A) B) ∧
      (∀ {X : Matrix (Fin M) (Fin N) ℂ}, Xᴴ * X = 1 →
        (dotProduct (star (slaterDet X)) ((oneBodyOp h + twoBodyOp W) *ᵥ slaterDet X)).re =
          electronicEnergy h (hartreeFockL W) X)) ∧
    (∀ {M N : ℕ}, 0 < N → ∀ (hNM : N ≤ M) (lam : Fin M → ℝ), Monotone lam →
      let h : Matrix (Fin M) (Fin M) ℂ := Matrix.diagonal (fun m => (lam m : ℂ))
      (∀ Ψ : Wave N (Fin M),
        (∀ σ : Equiv.Perm (Fin N), permMat N (Fin M) σ *ᵥ Ψ = permSignC σ • Ψ) →
        (∑ i : Fin N → Fin M, Complex.normSq (Ψ i) = 1) →
        stiefelMinEnergy lam N hNM ≤ (dotProduct (star Ψ) (oneBodyOp h *ᵥ Ψ)).re) ∧
      (dotProduct (star (slaterDet (stiefelGroundMat M N hNM)))
        (oneBodyOp h *ᵥ slaterDet (stiefelGroundMat M N hNM))).re =
        stiefelMinEnergy lam N hNM) :=
  ⟨fun {_} => general_car_fock_and_free_trace,
   fun X Y => slaterDet_overlap_eq_det X Y,
   fun h hh W hWh hWs => slater_condon_recovers_module95_electronicEnergy h hh W hWh hWs,
   fun hN hNM lam hmono => rayleigh_ritz_ceiling_and_free_saturation.2 hN hNM lam hmono⟩

end GeneralCARAndSlaterCondon

/-! ##########################################################################################
    PART 3 — COMPACT `U(1)` LIVING LATTICE GAUGE THEORY (`Cl⁺_{0,2}`), THOMSON PRINCIPLE,
             UNRESTRICTED LIVING ELECTRIC FLUX-CONCENTRATION NO-GO WALL, `O(a²)` VS. `O(a^0)`
             CONTINUUM SCALING & 3D WILSON–DIRAC DOUBLER LIFT
    ########################################################################################## -/

section CompactU1LivingLatticeAndFluxConcentrationNoGo

/-- Compact `U(1)` gauge-covariant hopping bond built directly from `CliffordMotherPrimitive`:
`u1CovariantBond U ψ e = cliffordBond traceCl02 (complexToCl02 (U e)) (complexToCl02 (ψ (src e)))
(complexToCl02 (ψ (dst e)))`. -/
def u1CovariantBond {V E : Type*} (src dst : E → V) (U : E → ℂ) (ψ : V → ℂ) (e : E) : ℝ :=
  cliffordBond traceCl02 (complexToCl02 (U e)) (complexToCl02 (ψ (src e)))
    (complexToCl02 (ψ (dst e)))

/-- Ordered `U(1)` Wilson path holonomy along an oriented edge list. -/
def u1OrientedLink {E : Type*} (U : E → ℂ) (e : E) (dir : Bool) : ℂ :=
  if dir then U e else star (U e)

def u1WilsonPath {E : Type*} (U : E → ℂ) : List (E × Bool) → ℂ
  | [] => 1
  | s :: rest => u1OrientedLink U s.1 s.2 * u1WilsonPath U rest

/-- Local `U(1)^V` gauge transformation on links and site spinors. -/
def u1GaugeLink {V E : Type*} (src dst : E → V) (g : V → ℂ) (U : E → ℂ) : E → ℂ :=
  fun e => g (src e) * U e * star (g (dst e))

def u1GaugeSite {V : Type*} (g : V → ℂ) (ψ : V → ℂ) : V → ℂ :=
  fun v => g v * ψ v

/-- Exact specialization of `u1CovariantBond` to `Re (ψ̄_{src} U_e ψ_{dst})` and exact local
`U(1)^V` gauge invariance of both covariant hopping and Wilson plaquette holonomies. -/
theorem u1_covariant_bond_and_wilson_gauge_invariance {V E : Type*}
    (src dst : E → V) (g : V → ℂ) (hg : ∀ v, star (g v) * g v = 1)
    (U : E → ℂ) (ψ : V → ℂ) :
    (∀ e : E, u1CovariantBond src dst U ψ e = (star (ψ (src e)) * U e * ψ (dst e)).re) ∧
    (∀ e : E, u1CovariantBond src dst (u1GaugeLink src dst g U) (u1GaugeSite g ψ) e =
      u1CovariantBond src dst U ψ e) ∧
    (∀ {v₀ v₁ : V} {p : List (E × Bool)}, IsValidPath src dst v₀ v₁ p →
      u1WilsonPath (u1GaugeLink src dst g U) p = g v₀ * u1WilsonPath U p * star (g v₁)) := by
  have hspec : ∀ (U' : E → ℂ) (ψ' : V → ℂ) (e : E),
      u1CovariantBond src dst U' ψ' e = (star (ψ' (src e)) * U' e * ψ' (dst e)).re := by
    intro U' ψ' e
    unfold u1CovariantBond
    rw [cliffordBond_cl02_eq_matrixBond]
    simp [Matrix.trace, Matrix.mul_apply, Matrix.conjTranspose_apply, mul_assoc]
  have hmul_g : ∀ v : V, g v * star (g v) = 1 := fun v => by rw [mul_comm, hg v]
  have hbond : ∀ e : E, u1CovariantBond src dst (u1GaugeLink src dst g U) (u1GaugeSite g ψ) e =
      u1CovariantBond src dst U ψ e := by
    intro e
    rw [hspec, hspec]
    unfold u1GaugeLink u1GaugeSite
    rw [star_mul']
    have heq : star (g (src e)) * star (ψ (src e)) * (g (src e) * U e * star (g (dst e))) *
          (g (dst e) * ψ (dst e)) = star (ψ (src e)) * U e * ψ (dst e) := by
      calc star (g (src e)) * star (ψ (src e)) * (g (src e) * U e * star (g (dst e))) *
            (g (dst e) * ψ (dst e))
          = star (ψ (src e)) * (star (g (src e)) * g (src e)) * U e *
            ((star (g (dst e)) * g (dst e)) * ψ (dst e)) := by ring
        _ = star (ψ (src e)) * U e * ψ (dst e) := by rw [hg (src e), hg (dst e)]; ring
    rw [heq]
  have hpath : ∀ {v₀ v₁ : V} {p : List (E × Bool)}, IsValidPath src dst v₀ v₁ p →
      u1WilsonPath (u1GaugeLink src dst g U) p = g v₀ * u1WilsonPath U p * star (g v₁) := by
    intro v₀ v₁ p hp
    induction hp with
    | nil v => rw [u1WilsonPath, u1WilsonPath, mul_one, hmul_g v]
    | @cons v₀ v₁ v₂ s rest hsrc hdst _ ih =>
      simp only [u1WilsonPath]
      have hstep : u1OrientedLink (u1GaugeLink src dst g U) s.1 s.2 =
          g v₀ * u1OrientedLink U s.1 s.2 * star (g v₁) := by
        cases hs : s.2
        · simp only [stepSrc, stepDst, hs, Bool.false_eq_true, ↓reduceIte] at hsrc hdst
          simp only [u1OrientedLink, Bool.false_eq_true, ↓reduceIte, u1GaugeLink,
            star_mul', star_star, hsrc, hdst]
          ring
        · simp only [stepSrc, stepDst, hs, ↓reduceIte] at hsrc hdst
          simp only [u1OrientedLink, ↓reduceIte, u1GaugeLink, hsrc, hdst]
      rw [hstep, ih]
      calc g v₀ * u1OrientedLink U s.1 s.2 * star (g v₁) * (g v₁ * u1WilsonPath U rest * star (g v₂))
          = g v₀ * u1OrientedLink U s.1 s.2 * (star (g v₁) * g v₁) *
              u1WilsonPath U rest * star (g v₂) := by ring
        _ = g v₀ * (u1OrientedLink U s.1 s.2 * u1WilsonPath U rest) * star (g v₂) := by
            rw [hg v₁]; ring
  exact ⟨hspec U ψ, hbond, hpath⟩

/-- Discrete graph divergence `(B f)_x = ∑_{src e = x} f_e - ∑_{dst e = x} f_e`. -/
def graphDiv {V E : Type*} [Fintype E] [DecidableEq V]
    (src dst : E → V) (f : E → ℝ) (x : V) : ℝ :=
  (∑ e : E, if src e = x then f e else 0) - (∑ e : E, if dst e = x then f e else 0)

/-- Discrete graph gradient `(Bᵀ φ)_e = φ(src e) - φ(dst e)`. -/
def graphGrad {V E : Type*} (src dst : E → V) (φ : V → ℝ) (e : E) : ℝ :=
  φ (src e) - φ (dst e)

/-- Exact discrete summation by parts `∑_x φ_x (B f)_x = ∑_e (Bᵀ φ)_e f_e` and global
neutrality necessity `∑_x (B f)_x = 0` on any finite closed graph. -/
theorem graphDiv_adjoint_and_global_neutrality {V E : Type*} [Fintype V] [Fintype E] [DecidableEq V]
    (src dst : E → V) (f : E → ℝ) (φ : V → ℝ) :
    (∑ x : V, φ x * graphDiv src dst f x = ∑ e : E, graphGrad src dst φ e * f e) ∧
    (∑ x : V, graphDiv src dst f x = 0) := by
  have hadj : ∀ ψ : V → ℝ, ∑ x : V, ψ x * graphDiv src dst f x = ∑ e : E, graphGrad src dst ψ e * f e := by
    intro ψ
    unfold graphDiv graphGrad
    simp_rw [mul_sub, Finset.sum_sub_distrib, Finset.mul_sum]
    rw [Finset.sum_comm, Finset.sum_comm (s := Finset.univ) (t := Finset.univ)
      (f := fun x e => ψ x * if dst e = x then f e else 0)]
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun e _ => ?_
    have h1 : ∑ x : V, ψ x * (if src e = x then f e else 0) = ψ (src e) * f e := by
      rw [Finset.sum_eq_single (src e)]
      · simp
      · intro x _ hx; simp [Ne.symm hx]
      · intro h; exact absurd (Finset.mem_univ _) h
    have h2 : ∑ x : V, ψ x * (if dst e = x then f e else 0) = ψ (dst e) * f e := by
      rw [Finset.sum_eq_single (dst e)]
      · simp
      · intro x _ hx; simp [Ne.symm hx]
      · intro h; exact absurd (Finset.mem_univ _) h
    rw [h1, h2]; ring
  have hneut : ∑ x : V, graphDiv src dst f x = 0 := by
    have h1 := hadj (fun _ => (1 : ℝ))
    simpa [graphGrad] using h1
  exact ⟨hadj φ, hneut⟩

/-- Fixed-positive-dielectric electric field energy `U(R, f) = (1/2) ∑_e R_e f_e²`. -/
def thomsonEnergy {E : Type*} [Fintype E] (R f : E → ℝ) : ℝ :=
  (1 / 2 : ℝ) * ∑ e : E, R e * (f e) ^ 2

/-- **Exact Fixed-Positive-Dielectric Thomson Variational Principle:**
for any fixed positive edge resistances `0 < R e`, if `φ` solves the weighted discrete Poisson
equation `B (R⁻¹ Bᵀ φ) = q` and `f_* e = (R e)⁻¹ * (Bᵀ φ)_e`, then:
1. `f_*` satisfies exact discrete Gauss's law `B f_* = q`;
2. For EVERY Gauss-admissible flux `f` (`B f = q`),
   `thomsonEnergy R f - thomsonEnergy R f_* = (1/2) ∑_e R_e (f_e - f_{*,e})² ≥ 0`,
   with equality iff `f = f_*` (unique optimal flux!);
3. Exact dual electrostatic energy identity: `thomsonEnergy R f_* = (1/2) ∑_x q_x φ_x`. -/
theorem fixed_dielectric_thomson_principle {V E : Type*} [Fintype V] [Fintype E] [DecidableEq V]
    (src dst : E → V) (R : E → ℝ) (hR : ∀ e, 0 < R e)
    (q : V → ℝ) (φ : V → ℝ)
    (hpois : ∀ x, graphDiv src dst (fun e => (R e)⁻¹ * graphGrad src dst φ e) x = q x) :
    let f_star : E → ℝ := fun e => (R e)⁻¹ * graphGrad src dst φ e
    (∀ x, graphDiv src dst f_star x = q x) ∧
    (thomsonEnergy R f_star = (1 / 2 : ℝ) * ∑ x : V, q x * φ x) ∧
    (∀ f : E → ℝ, (∀ x, graphDiv src dst f x = q x) →
      thomsonEnergy R f - thomsonEnergy R f_star =
        (1 / 2 : ℝ) * ∑ e : E, R e * (f e - f_star e) ^ 2 ∧
      thomsonEnergy R f_star ≤ thomsonEnergy R f ∧
      (thomsonEnergy R f = thomsonEnergy R f_star ↔ f = f_star)) := by
  intro f_star
  have hdual : thomsonEnergy R f_star = (1 / 2 : ℝ) * ∑ x : V, q x * φ x := by
    unfold thomsonEnergy
    congr 1
    have hadj := (graphDiv_adjoint_and_global_neutrality src dst f_star φ).1
    have hq : ∑ x : V, q x * φ x = ∑ x : V, φ x * graphDiv src dst f_star x := by
      refine Finset.sum_congr rfl fun x _ => by rw [hpois x]; ring
    rw [hq, hadj]
    refine Finset.sum_congr rfl fun e _ => ?_
    have hRe : R e ≠ 0 := (hR e).ne'
    dsimp [f_star]; field_simp [hRe]
  refine ⟨hpois, hdual, fun f hf => ?_⟩
  have hcross : ∑ e : E, R e * f_star e * (f e - f_star e) = 0 := by
    have h1 : ∑ e : E, R e * f_star e * (f e - f_star e) =
        ∑ e : E, graphGrad src dst φ e * (f e - f_star e) := by
      refine Finset.sum_congr rfl fun e _ => ?_
      have hRe : R e ≠ 0 := (hR e).ne'
      dsimp [f_star]; field_simp [hRe]
    rw [h1, ← (graphDiv_adjoint_and_global_neutrality src dst (fun e => f e - f_star e) φ).1]
    refine Finset.sum_eq_zero fun x _ => ?_
    have hdiv0 : graphDiv src dst (fun e => f e - f_star e) x = 0 := by
      unfold graphDiv
      have hsub : (∑ e : E, if src e = x then f e - f_star e else 0) -
            (∑ e : E, if dst e = x then f e - f_star e else 0) =
          graphDiv src dst f x - graphDiv src dst f_star x := by
        unfold graphDiv
        have hs1 : ∑ e : E, (if src e = x then f e - f_star e else 0) =
            (∑ e : E, if src e = x then f e else 0) - (∑ e : E, if src e = x then f_star e else 0) := by
          rw [← Finset.sum_sub_distrib]
          refine Finset.sum_congr rfl fun e _ => by split_ifs <;> ring
        have hs2 : ∑ e : E, (if dst e = x then f e - f_star e else 0) =
            (∑ e : E, if dst e = x then f e else 0) - (∑ e : E, if dst e = x then f_star e else 0) := by
          rw [← Finset.sum_sub_distrib]
          refine Finset.sum_congr rfl fun e _ => by split_ifs <;> ring
        rw [hs1, hs2]; ring
      rw [hsub, hf x, hpois x, sub_self]
    rw [hdiv0, mul_zero]
  have hsq : thomsonEnergy R f - thomsonEnergy R f_star =
      (1 / 2 : ℝ) * ∑ e : E, R e * (f e - f_star e) ^ 2 := by
    unfold thomsonEnergy
    have halg : ∑ e : E, R e * (f e) ^ 2 - ∑ e : E, R e * (f_star e) ^ 2 =
        ∑ e : E, R e * (f e - f_star e) ^ 2 + 2 * ∑ e : E, R e * f_star e * (f e - f_star e) := by
      rw [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun e _ => by ring
    linarith
  have hnn : 0 ≤ (1 / 2 : ℝ) * ∑ e : E, R e * (f e - f_star e) ^ 2 :=
    mul_nonneg (by norm_num) (Finset.sum_nonneg fun e _ => mul_nonneg (hR e).le (sq_nonneg _))
  refine ⟨hsq, by linarith, ?_⟩
  constructor
  · intro heq
    have hsum0 : ∑ e : E, R e * (f e - f_star e) ^ 2 = 0 := by linarith
    ext e
    have he0 : R e * (f e - f_star e) ^ 2 = 0 :=
      (Finset.sum_eq_zero_iff_of_nonneg (fun e' _ =>
        mul_nonneg (hR e').le (sq_nonneg _))).mp hsum0 e (Finset.mem_univ e)
    have hsq0 : (f e - f_star e) ^ 2 = 0 := (mul_eq_zero.mp he0).resolve_left (hR e).ne'
    exact sub_eq_zero.mp (sq_eq_zero_iff.mp hsq0)
  · rintro rfl; rfl

/-- Dimensionless living electric bond strain `s_e = (2π f_e²) / (a⁴ u_* K_vac)` under Module 95's
constitutive law (`f_e = a² D_e / (4π)`). -/
def edgeStrain (a uStar Kvac f_e : ℝ) : ℝ :=
  (2 * Real.pi * f_e ^ 2) / (a ^ 4 * uStar * Kvac)

/-- Unrestricted equilibrium living electric energy `U_a(f) = a³ u_* ∑_e E_clr(r, s_e(f_e))`. -/
def livingElectricEnergy {E : Type*} [Fintype E] (r a uStar : ℝ) (f : E → ℝ) : ℝ :=
  a ^ 3 * uStar * ∑ e : E, E_clr r (edgeStrain a uStar (K_vac r) (f e))

/-- 1D oriented filament flux carrying charge `Q` strictly along the edge path `p`. -/
def filamentFlux {E : Type*} [DecidableEq E] : List (E × Bool) → ℝ → E → ℝ
  | [], _, _ => 0
  | s :: rest, Q, e => (if s.1 = e then (if s.2 then Q else -Q) else 0) + filamentFlux rest Q e

/-- Dipole charge distribution `+Q` at `v_plus` and `-Q` at `v_minus`. -/
def dipoleCharge {V : Type*} [DecidableEq V] (v_plus v_minus : V) (Q : ℝ) (x : V) : ℝ :=
  (if x = v_plus then Q else 0) - (if x = v_minus then Q else 0)

/-- Exact discrete Gauss's law for any 1D oriented filament path `p` from `v_plus` to `v_minus`. -/
theorem graphDiv_filamentFlux {V E : Type*} [Fintype E] [DecidableEq V] [DecidableEq E]
    (src dst : E → V) (Q : ℝ) :
    ∀ {v₀ v₁ : V} {p : List (E × Bool)}, IsValidPath src dst v₀ v₁ p →
      ∀ x : V, graphDiv src dst (filamentFlux p Q) x = dipoleCharge v₀ v₁ Q x := by
  intro v₀ v₁ p hp
  induction hp with
  | nil v =>
    intro x
    simp [graphDiv, filamentFlux, dipoleCharge]
  | @cons v₀ v₁ v₂ s rest hsrc hdst _ ih =>
    intro x
    have hlin : graphDiv src dst (filamentFlux (s :: rest) Q) x =
        graphDiv src dst (fun e => if s.1 = e then (if s.2 then Q else -Q) else 0) x +
        graphDiv src dst (filamentFlux rest Q) x := by
      unfold graphDiv
      have hcons : ∀ e : E, filamentFlux (s :: rest) Q e =
          (if s.1 = e then (if s.2 then Q else -Q) else 0) + filamentFlux rest Q e := fun _ => rfl
      simp_rw [hcons]
      have h1 : ∑ e : E, (if src e = x then
            (if s.1 = e then (if s.2 then Q else -Q) else 0) + filamentFlux rest Q e else 0) =
          (∑ e : E, if src e = x then (if s.1 = e then (if s.2 then Q else -Q) else 0) else 0) +
          (∑ e : E, if src e = x then filamentFlux rest Q e else 0) := by
        rw [← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun e _ => by split_ifs <;> ring
      have h2 : ∑ e : E, (if dst e = x then
            (if s.1 = e then (if s.2 then Q else -Q) else 0) + filamentFlux rest Q e else 0) =
          (∑ e : E, if dst e = x then (if s.1 = e then (if s.2 then Q else -Q) else 0) else 0) +
          (∑ e : E, if dst e = x then filamentFlux rest Q e else 0) := by
        rw [← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun e _ => by split_ifs <;> ring
      rw [h1, h2]; ring
    have hstep : graphDiv src dst (fun e => if s.1 = e then (if s.2 then Q else -Q) else 0) x =
        dipoleCharge v₀ v₁ Q x := by
      unfold graphDiv dipoleCharge
      have hs1 : ∑ e : E, (if src e = x then (if s.1 = e then (if s.2 then Q else -Q) else 0) else 0) =
          if src s.1 = x then (if s.2 then Q else -Q) else 0 := by
        rw [Finset.sum_eq_single s.1]
        · simp
        · intro e _ he; simp [Ne.symm he]
        · intro h; exact absurd (Finset.mem_univ _) h
      have hs2 : ∑ e : E, (if dst e = x then (if s.1 = e then (if s.2 then Q else -Q) else 0) else 0) =
          if dst s.1 = x then (if s.2 then Q else -Q) else 0 := by
        rw [Finset.sum_eq_single s.1]
        · simp
        · intro e _ he; simp [Ne.symm he]
        · intro h; exact absurd (Finset.mem_univ _) h
      rw [hs1, hs2]
      cases hs : s.2
      · simp only [stepSrc, stepDst, hs, Bool.false_eq_true, ↓reduceIte] at hsrc hdst
        rw [hsrc, hdst]
        by_cases hx0 : x = v₀ <;> by_cases hx1 : x = v₁
        · subst hx0; simp [hx1]
        · subst hx0; simp [hx1, Ne.symm hx1]
        · subst hx1; simp [hx0, Ne.symm hx0]
        · simp [hx0, hx1, Ne.symm hx0, Ne.symm hx1]
      · simp only [stepSrc, stepDst, hs, ↓reduceIte] at hsrc hdst
        rw [hsrc, hdst]
        by_cases hx0 : x = v₀ <;> by_cases hx1 : x = v₁
        · subst hx0; simp [hx1]
        · subst hx0; simp [hx1, Ne.symm hx1]
        · subst hx1; simp [hx0, Ne.symm hx0]
        · simp [hx0, hx1, Ne.symm hx0, Ne.symm hx1]
    rw [hlin, hstep, ih x]
    unfold dipoleCharge; ring

private lemma filamentFlux_eq_zero_of_not_mem {E : Type*} [DecidableEq E]
    (p : List (E × Bool)) (Q : ℝ) {e : E} (he : ∀ s ∈ p, s.1 ≠ e) :
    filamentFlux p Q e = 0 := by
  induction p with
  | nil => rfl
  | cons s rest ih =>
    unfold filamentFlux
    have hs : s.1 ≠ e := he s (List.mem_cons_self)
    have hr : filamentFlux rest Q e = 0 := ih fun t ht => he t (List.mem_cons_of_mem s ht)
    simp [hs, hr]

/-- **NO-GO WALL #2 — Exact Unrestricted Living Electric Flux-Concentration Obstruction:**
because Module 93 proved `0 ≤ E_clr r s ≤ B_bag r`, routing ALL electric flux `Q` along a single
1D lattice edge path `p` of length `L_edges = p.length` satisfies exact discrete Gauss's law
`graphDiv (filamentFlux p Q) = dipoleCharge v_+ v_- Q` while costing at most
`(p.length : ℝ) * a³ * u_* * B_bag r`. For fixed physical separation `d` (`p.length * a ≤ C`),
the infimum electric energy collapses to ZERO as `O(a²)` (`≤ C * u_* * B_bag r * a² → 0`),
proving that unrestricted equilibrium living minimization cannot preserve a `1/r` Coulomb field
without either staying on the smooth unmelted branch (high `u_*` / finite-time dynamical trapping)
or introducing explicit UV regularization (`|∇K|²` or positive stiffness floor `K_min > 0`). -/
theorem living_electric_flux_concentration_no_go {V E : Type*} [Fintype E]
    [DecidableEq V] [DecidableEq E]
    (src dst : E → V) {r a uStar : ℝ} (hr : 4 < r) (ha : 0 < a) (hu : 0 < uStar)
    (Q : ℝ) {v₀ v₁ : V} {p : List (E × Bool)} (hp : IsValidPath src dst v₀ v₁ p) :
    (∀ x, graphDiv src dst (filamentFlux p Q) x = dipoleCharge v₀ v₁ Q x) ∧
    (0 ≤ livingElectricEnergy r a uStar (filamentFlux p Q) ∧
      livingElectricEnergy r a uStar (filamentFlux p Q) ≤
        (p.length : ℝ) * a ^ 3 * uStar * B_bag r) ∧
    (∀ C : ℝ, (p.length : ℝ) * a ≤ C →
      livingElectricEnergy r a uStar (filamentFlux p Q) ≤ C * uStar * B_bag r * a ^ 2) := by
  have hKvac : 0 < K_vac r := K_vac_pos hr
  have hstrain_nn : ∀ e : E, 0 ≤ edgeStrain a uStar (K_vac r) (filamentFlux p Q e) := by
    intro e; unfold edgeStrain; positivity
  let supp : Finset E := (p.map Prod.fst).toFinset
  have hcard : supp.card ≤ p.length := by
    calc supp.card ≤ (p.map Prod.fst).length := List.toFinset_card_le _
      _ = p.length := List.length_map _
  have hsum_supp : ∑ e : E, E_clr r (edgeStrain a uStar (K_vac r) (filamentFlux p Q e)) =
      ∑ e ∈ supp, E_clr r (edgeStrain a uStar (K_vac r) (filamentFlux p Q e)) := by
    symm
    refine Finset.sum_subset (Finset.subset_univ supp) fun e _ hne => ?_
    have hnot : ∀ s ∈ p, s.1 ≠ e := by
      intro s hs hse
      apply hne
      rw [List.mem_toFinset, List.mem_map]
      exact ⟨s, hs, hse⟩
    rw [filamentFlux_eq_zero_of_not_mem p Q hnot]
    simp [edgeStrain, E_clr_zero]
  have hsum_nn : 0 ≤ ∑ e : E, E_clr r (edgeStrain a uStar (K_vac r) (filamentFlux p Q e)) :=
    Finset.sum_nonneg fun e _ => (E_clr_bounds hr (hstrain_nn e)).1
  have hsum_le : ∑ e : E, E_clr r (edgeStrain a uStar (K_vac r) (filamentFlux p Q e)) ≤
      (p.length : ℝ) * B_bag r := by
    rw [hsum_supp]
    calc ∑ e ∈ supp, E_clr r (edgeStrain a uStar (K_vac r) (filamentFlux p Q e))
        ≤ ∑ _e ∈ supp, B_bag r := Finset.sum_le_sum fun e _ => (E_clr_bounds hr (hstrain_nn e)).2
      _ = (supp.card : ℝ) * B_bag r := by rw [Finset.sum_const, nsmul_eq_mul]
      _ ≤ (p.length : ℝ) * B_bag r :=
          mul_le_mul_of_nonneg_right (by exact_mod_cast hcard) (B_bag_pos hr).le
  have hU_nn : 0 ≤ livingElectricEnergy r a uStar (filamentFlux p Q) := by
    unfold livingElectricEnergy; positivity
  have hU_le : livingElectricEnergy r a uStar (filamentFlux p Q) ≤
      (p.length : ℝ) * a ^ 3 * uStar * B_bag r := by
    unfold livingElectricEnergy
    have h1 := mul_le_mul_of_nonneg_left hsum_le (mul_nonneg (pow_nonneg ha.le 3) hu.le)
    linarith
  refine ⟨graphDiv_filamentFlux src dst Q hp, ⟨hU_nn, hU_le⟩, fun C hC => ?_⟩
  have h2 : (p.length : ℝ) * a ^ 3 * uStar * B_bag r ≤ C * uStar * B_bag r * a ^ 2 := by
    have hfac : (p.length : ℝ) * a ^ 3 * uStar * B_bag r =
        ((p.length : ℝ) * a) * (uStar * B_bag r * a ^ 2) := by ring
    have hfac2 : C * uStar * B_bag r * a ^ 2 = C * (uStar * B_bag r * a ^ 2) := by ring
    rw [hfac, hfac2]
    exact mul_le_mul_of_nonneg_right hC (by positivity [B_bag_pos hr])
  exact le_trans hU_le h2

/-- Exact frozen 3D cubic lattice Laplacian Fourier symbol
`λ_a(k) = (4 / a²) ∑_{μ=0}^2 sin²(a k_μ / 2)`. -/
def latLaplacianSymbol (a : ℝ) (k : Fin 3 → ℝ) : ℝ :=
  (4 / a ^ 2) * ∑ μ : Fin 3, (Real.sin (a * k μ / 2)) ^ 2

/-- **Frozen 3D Lattice Coulomb Plane-Wave Persistence (`O(a^0)`) vs. Smooth Ungauged Shared-`K_e`
Overlap Attenuation (`O(a²)`):**
1. For every nonzero wavevector `k : Fin 3 → ℝ`, `latLaplacianSymbol a k → ∑_μ (k μ)² > 0` as
   `a → 0⁺`, so the lattice Coulomb Green symbol `1 / latLaplacianSymbol a k → 1 / ‖k‖² > 0`
   persists at `O(a^0)`;
2. Conversely, for smooth bounded-gradient ungauged profiles (`s₁, s₂ ≤ M_s a²`) on `N_vol ≤ V / a³`
   bonds with linear slope ceiling `K_vac - K_eq(1 - s) ≤ L_K s`, the shared-`K_e` overlap energy
   `a * ∑ (E_clr(s₁) + E_clr(s₂) - E_clr(s₁ + s₂))` is bounded by `4 V L_K M_s² a² = O(a²)`. -/
theorem frozen_coulomb_symbol_persistence_vs_ungauged_a_sq {r : ℝ} (hr : 4 < r) :
    (∀ k : Fin 3 → ℝ,
      Tendsto (fun a : ℝ => latLaplacianSymbol a k) (𝓝[>] 0) (𝓝 (∑ μ : Fin 3, (k μ) ^ 2))) ∧
    (∀ {L_K M_s V a : ℝ} {ι : Type} [Fintype ι] (s₁ s₂ : ι → ℝ),
      0 < a → 0 ≤ L_K → 0 ≤ M_s → 0 ≤ V →
      (Fintype.card ι : ℝ) ≤ V / a ^ 3 →
      (∀ i, 0 ≤ s₁ i ∧ s₁ i ≤ M_s * a ^ 2) →
      (∀ i, 0 ≤ s₂ i ∧ s₂ i ≤ M_s * a ^ 2) →
      (∀ s : ℝ, 0 ≤ s → s ≤ 2 * M_s * a ^ 2 → K_vac r - K_eq r (1 - s) ≤ L_K * s) →
      0 ≤ a * ∑ i : ι, (E_clr r (s₁ i) + E_clr r (s₂ i) - E_clr r (s₁ i + s₂ i)) ∧
      a * ∑ i : ι, (E_clr r (s₁ i) + E_clr r (s₂ i) - E_clr r (s₁ i + s₂ i)) ≤
        4 * V * L_K * M_s ^ 2 * a ^ 2) := by
  have hr0 : 0 < r := by linarith
  constructor
  · intro k
    have hcoord : ∀ μ : Fin 3,
        Tendsto (fun a : ℝ => (4 / a ^ 2) * (Real.sin (a * k μ / 2)) ^ 2)
          (𝓝[>] 0) (𝓝 ((k μ) ^ 2)) := by
      intro μ
      have hderiv : HasDerivAt (fun a : ℝ => Real.sin (a * k μ / 2)) (k μ / 2) 0 := by
        have hlin : HasDerivAt (fun a : ℝ => a * (k μ / 2)) (k μ / 2) 0 := by
          simpa using (hasDerivAt_id (0 : ℝ)).mul_const (k μ / 2)
        have h1 : HasDerivAt (fun a : ℝ => Real.sin (a * (k μ / 2)))
            (Real.cos (0 * (k μ / 2)) * (k μ / 2)) 0 :=
          hlin.sin
        simpa [mul_div_assoc] using h1
      have hslope := (hasDerivAt_iff_tendsto_slope.mp hderiv).mono_left
        (nhdsWithin_mono (0 : ℝ) fun a ha => (Set.mem_Ioi.mp ha).ne')
      have hsq := (hslope.mul hslope).const_mul (4 : ℝ)
      have hlim : (4 : ℝ) * ((k μ / 2) * (k μ / 2)) = (k μ) ^ 2 := by ring
      rw [hlim] at hsq
      refine hsq.congr' ?_
      filter_upwards [self_mem_nhdsWithin] with a ha
      have hane : a ≠ 0 := (Set.mem_Ioi.mp ha).ne'
      simp only [slope_def_field, zero_mul, zero_div, Real.sin_zero, sub_zero]
      field_simp [hane]
    have hsum := tendsto_finsetSum (Finset.univ : Finset (Fin 3)) fun μ _ => hcoord μ
    refine hsum.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with a _
    unfold latLaplacianSymbol
    rw [Finset.mul_sum]
  · intro L_K M_s V a ι _ s₁ s₂ ha hLK hMs hV hcard hs₁ hs₂ hlip
    have hse_le : ∀ s : ℝ, 0 ≤ s → s ≤ 2 * M_s * a ^ 2 →
        softeningExcess r s ≤ L_K * s ^ 2 := by
      intro s hs0 hs_ub
      have hcont : Continuous (fun t => K_vac r - K_eq r (1 - t)) :=
        continuous_const.sub ((K_eq_continuous hr0).comp (continuous_const.sub continuous_id))
      have hftc : softeningExcess r s = ∫ t in (0 : ℝ)..s, (K_vac r - K_eq r (1 - t)) := by
        have h := intervalIntegral.integral_eq_sub_of_hasDerivAt
          (fun t _ => softeningExcess_hasDerivAt hr0 t) (hcont.intervalIntegrable 0 s)
        rw [softeningExcess_zero, sub_zero] at h
        exact h.symm
      rw [hftc]
      calc ∫ t in (0 : ℝ)..s, (K_vac r - K_eq r (1 - t))
          ≤ ∫ _t in (0 : ℝ)..s, (L_K * s) := by
            refine intervalIntegral.integral_mono_on hs0
              (hcont.intervalIntegrable 0 s) (intervalIntegrable_const) fun t ht => ?_
            exact le_trans (hlip t ht.1 (le_trans ht.2 hs_ub))
              (mul_le_mul_of_nonneg_left ht.2 hLK)
        _ = L_K * s ^ 2 := by rw [intervalIntegral.integral_const, sub_zero]; simp [sq]; ring
    have hterm_nn : ∀ i : ι, 0 ≤ E_clr r (s₁ i) + E_clr r (s₂ i) - E_clr r (s₁ i + s₂ i) := by
      intro i
      -- Subadditivity of `E_clr`: follows from `E_clr_concaveOn` and `E_clr 0 = 0`
      rcases eq_or_lt_of_le (add_nonneg (hs₁ i).1 (hs₂ i).1) with h0 | hpos
      · have h1 : s₁ i = 0 := by linarith [(hs₁ i).1, (hs₂ i).1]
        have h2 : s₂ i = 0 := by linarith [(hs₁ i).1, (hs₂ i).1]
        simp [h1, h2, E_clr_zero]
      · have hconc := Foundation.Rung2.LivingHotSoupDerrickVirialAndSolitonEmergence.E_clr_concaveOn hr0
        have ha1 : 0 ≤ s₁ i / (s₁ i + s₂ i) := div_nonneg (hs₁ i).1 hpos.le
        have hb1 : 0 ≤ s₂ i / (s₁ i + s₂ i) := div_nonneg (hs₂ i).1 hpos.le
        have hab1 : s₁ i / (s₁ i + s₂ i) + s₂ i / (s₁ i + s₂ i) = 1 := by
          field_simp [hpos.ne']
        have h1 := hconc.2 (Set.mem_Ici.mpr hpos.le) (Set.mem_Ici.mpr le_rfl) ha1 hb1 hab1
        have h2 := hconc.2 (Set.mem_Ici.mpr hpos.le) (Set.mem_Ici.mpr le_rfl) hb1 ha1 (by linarith)
        simp only [smul_eq_mul, mul_zero, add_zero, E_clr_zero] at h1 h2
        have hx1 : s₁ i / (s₁ i + s₂ i) * (s₁ i + s₂ i) = s₁ i := by field_simp [hpos.ne']
        have hx2 : s₂ i / (s₁ i + s₂ i) * (s₁ i + s₂ i) = s₂ i := by field_simp [hpos.ne']
        rw [hx1] at h1; rw [hx2] at h2
        have hadd : (s₁ i / (s₁ i + s₂ i) + s₂ i / (s₁ i + s₂ i)) * E_clr r (s₁ i + s₂ i) ≤
            E_clr r (s₁ i) + E_clr r (s₂ i) := by linarith
        rw [hab1, one_mul] at hadd; linarith
    have hterm_le : ∀ i : ι,
        E_clr r (s₁ i) + E_clr r (s₂ i) - E_clr r (s₁ i + s₂ i) ≤
          L_K * (2 * M_s * a ^ 2) ^ 2 := by
      intro i
      have hsum_nn : 0 ≤ s₁ i + s₂ i := add_nonneg (hs₁ i).1 (hs₂ i).1
      have hsum_ub : s₁ i + s₂ i ≤ 2 * M_s * a ^ 2 := by linarith [(hs₁ i).2, (hs₂ i).2]
      have hid : E_clr r (s₁ i) + E_clr r (s₂ i) - E_clr r (s₁ i + s₂ i) =
          softeningExcess r (s₁ i + s₂ i) - softeningExcess r (s₁ i) - softeningExcess r (s₂ i) := by
        unfold softeningExcess; ring
      rw [hid]
      have h1 := softeningExcess_nonneg hr (hs₁ i).1
      have h2 := softeningExcess_nonneg hr (hs₂ i).1
      have h3 := hse_le (s₁ i + s₂ i) hsum_nn hsum_ub
      have hsq : (s₁ i + s₂ i) ^ 2 ≤ (2 * M_s * a ^ 2) ^ 2 := by nlinarith
      nlinarith
    refine ⟨mul_nonneg ha.le (Finset.sum_nonneg fun i _ => hterm_nn i), ?_⟩
    calc a * ∑ i : ι, (E_clr r (s₁ i) + E_clr r (s₂ i) - E_clr r (s₁ i + s₂ i))
        ≤ a * ∑ _i : ι, (L_K * (2 * M_s * a ^ 2) ^ 2) :=
          mul_le_mul_of_nonneg_left (Finset.sum_le_sum fun i _ => hterm_le i) ha.le
      _ = a * ((Fintype.card ι : ℝ) * (L_K * (2 * M_s * a ^ 2) ^ 2)) := by
          rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
      _ ≤ a * ((V / a ^ 3) * (L_K * (2 * M_s * a ^ 2) ^ 2)) := by
          refine mul_le_mul_of_nonneg_left
            (mul_le_mul_of_nonneg_right hcard (by positivity)) ha.le
      _ = 4 * V * L_K * M_s ^ 2 * a ^ 2 := by field_simp [ha.ne']; ring

/-- 3D Brillouin-zone corner wavevector `k_μ ∈ {0, π}` indexed by `c : Fin 3 → Bool`. -/
def bzCorner (c : Fin 3 → Bool) : Fin 3 → ℝ :=
  fun μ => if c μ then Real.pi else 0

/-- Naive lattice Dirac kinetic square `∑_μ sin²(k_μ)` and Wilson mass `r_W ∑_μ (1 - cos k_μ)`. -/
def naiveDiracSinSq (k : Fin 3 → ℝ) : ℝ := ∑ μ : Fin 3, (Real.sin (k μ)) ^ 2

def wilsonMass (r_W : ℝ) (k : Fin 3 → ℝ) : ℝ := r_W * ∑ μ : Fin 3, (1 - Real.cos (k μ))

/-- **Exact 3D Naive Lattice Dirac 8-Corner Doubling vs. Wilson–Dirac 7-Doubler Mass Lift:** -/
theorem lattice_dirac_8_doublers_and_wilson_lift {r_W : ℝ} (hrW : 0 < r_W) :
    (Fintype.card (Fin 3 → Bool) = 8) ∧
    (∀ c : Fin 3 → Bool, naiveDiracSinSq (bzCorner c) = 0) ∧
    (wilsonMass r_W (bzCorner (fun _ => false)) = 0) ∧
    (∀ c : Fin 3 → Bool, c ≠ (fun _ => false) → 2 * r_W ≤ wilsonMass r_W (bzCorner c)) := by
  refine ⟨by decide, ?_, ?_, ?_⟩
  · intro c
    unfold naiveDiracSinSq bzCorner
    refine Finset.sum_eq_zero fun μ _ => ?_
    cases c μ <;> simp [Real.sin_pi]
  · unfold wilsonMass bzCorner
    simp
  · intro c hc
    have hex : ∃ μ : Fin 3, c μ = true := by
      by_contra hall; push Not at hall
      apply hc; funext μ
      cases h : c μ
      · rfl
      · exact absurd h (hall μ)
    obtain ⟨μ₀, hμ₀⟩ := hex
    unfold wilsonMass bzCorner
    have hnn : ∀ μ : Fin 3, 0 ≤ 1 - Real.cos (if c μ then Real.pi else 0) := by
      intro μ; cases c μ <;> simp [Real.cos_pi]
    have hsingle : (2 : ℝ) ≤ ∑ μ : Fin 3, (1 - Real.cos (if c μ then Real.pi else 0)) := by
      calc (2 : ℝ) = 1 - Real.cos (if c μ₀ then Real.pi else 0) := by simp [hμ₀, Real.cos_pi]; norm_num
        _ ≤ ∑ μ : Fin 3, (1 - Real.cos (if c μ then Real.pi else 0)) :=
            Finset.single_le_sum (fun μ _ => hnn μ) (Finset.mem_univ μ₀)
    nlinarith

/-- **HEADLINE PART 3 (`.mathematics`) — COMPACT `U(1)` LIVING LATTICE GAUGE THEORY,
THOMSON PRINCIPLE, UNRESTRICTED FLUX-CONCENTRATION NO-GO, `O(a²)` VS. `O(a^0)` SCALING &
3D WILSON–DIRAC DOUBLER LIFT:** -/
theorem compact_u1_thomson_flux_nogo_and_dirac_doublers_law :
    (∀ {V E : Type} (src dst : E → V) (g : V → ℂ), (∀ v, star (g v) * g v = 1) →
      ∀ (U : E → ℂ) (ψ : V → ℂ),
      (∀ e : E, u1CovariantBond src dst U ψ e = (star (ψ (src e)) * U e * ψ (dst e)).re) ∧
      (∀ e : E, u1CovariantBond src dst (u1GaugeLink src dst g U) (u1GaugeSite g ψ) e =
        u1CovariantBond src dst U ψ e)) ∧
    (∀ {V E : Type} [Fintype V] [Fintype E] [DecidableEq V] (src dst : E → V)
      (R : E → ℝ), (∀ e, 0 < R e) → ∀ (q φ : V → ℝ),
      (∀ x, graphDiv src dst (fun e => (R e)⁻¹ * graphGrad src dst φ e) x = q x) →
      let f_star : E → ℝ := fun e => (R e)⁻¹ * graphGrad src dst φ e
      thomsonEnergy R f_star = (1 / 2 : ℝ) * ∑ x : V, q x * φ x ∧
      ∀ f : E → ℝ, (∀ x, graphDiv src dst f x = q x) →
        thomsonEnergy R f_star ≤ thomsonEnergy R f) ∧
    (∀ {V E : Type} [Fintype E] [DecidableEq V] [DecidableEq E] (src dst : E → V)
      {r a uStar : ℝ}, 4 < r → 0 < a → 0 < uStar → ∀ (Q : ℝ) {v₀ v₁ : V} {p : List (E × Bool)},
      IsValidPath src dst v₀ v₁ p → ∀ C : ℝ, (p.length : ℝ) * a ≤ C →
      (∀ x, graphDiv src dst (filamentFlux p Q) x = dipoleCharge v₀ v₁ Q x) ∧
      0 ≤ livingElectricEnergy r a uStar (filamentFlux p Q) ∧
      livingElectricEnergy r a uStar (filamentFlux p Q) ≤ C * uStar * B_bag r * a ^ 2) ∧
    (∀ {r_W : ℝ}, 0 < r_W →
      (∀ c : Fin 3 → Bool, naiveDiracSinSq (bzCorner c) = 0) ∧
      wilsonMass r_W (bzCorner (fun _ => false)) = 0 ∧
      (∀ c : Fin 3 → Bool, c ≠ (fun _ => false) → 2 * r_W ≤ wilsonMass r_W (bzCorner c))) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro V E src dst g hg U ψ
    exact ⟨(u1_covariant_bond_and_wilson_gauge_invariance src dst g hg U ψ).1,
      (u1_covariant_bond_and_wilson_gauge_invariance src dst g hg U ψ).2.1⟩
  · intro V E _ _ _ src dst R hR q φ hpois
    exact ⟨(fixed_dielectric_thomson_principle src dst R hR q φ hpois).2.1,
      fun f hf => ((fixed_dielectric_thomson_principle src dst R hR q φ hpois).2.2 f hf).2.1⟩
  · intro V E _ _ _ src dst r a uStar hr ha hu Q v₀ v₁ p hp C hC
    have h := living_electric_flux_concentration_no_go src dst hr ha hu Q hp
    exact ⟨h.1, h.2.1.1, h.2.2 C hC⟩
  · intro r_W hrW
    have h := lattice_dirac_8_doublers_and_wilson_lift hrW
    exact ⟨h.2.1, h.2.2.1, h.2.2.2⟩

end CompactU1LivingLatticeAndFluxConcentrationNoGo

/-! ##########################################################################################
    PART 4 — EXACT RELATIVISTIC DIRAC `1s` `α_EM`-BAND MONOTONICITY, CONCAVITY, UNIFORM
             LIPSCHITZ BOUND & FIXED-`m_e c_phys²` UNIT-CONVERSION SCALING
    ########################################################################################## -/

section RelativisticAlphaTransfer

/-- Exact rationalized relativistic Dirac `1s` binding energy in Hartrees:
`E_{1s}(Z, c) = -Z² / (1 + √(1 - Z² / c²))` (`c = α_EM⁻¹ > Z > 0`). -/
def dirac1sHartree (Z c : ℝ) : ℝ :=
  -(Z ^ 2) / (1 + Real.sqrt (1 - (Z / c) ^ 2))

/-- Exact Dirac `1s` rest-mass-fraction binding energy `√(1 - Z² / c²) - 1`. -/
def dirac1sRestFrac (Z c : ℝ) : ℝ :=
  Real.sqrt (1 - (Z / c) ^ 2) - 1

/-- Exact derivative `d/dc E_{1s}(Z, c) = Z⁴ / (c³ √(1 - Z²/c²) (1 + √(1 - Z²/c²))²)`. -/
def dirac1sDeriv (Z c : ℝ) : ℝ :=
  Z ^ 4 / (c ^ 3 * Real.sqrt (1 - (Z / c) ^ 2) * (1 + Real.sqrt (1 - (Z / c) ^ 2)) ^ 2)

/-- Exact algebraic rationalization `E_{1s}(Z, c) = c² (√(1 - (Z/c)²) - 1)` for `0 < Z < c`. -/
theorem dirac1sHartree_eq_c_sq_restFrac {Z c : ℝ} (hZ : 0 < Z) (hZc : Z < c) :
    dirac1sHartree Z c = c ^ 2 * dirac1sRestFrac Z c := by
  have hc : 0 < c := lt_trans hZ hZc
  have hsub : 0 < 1 - (Z / c) ^ 2 := by
    have hlt : Z / c < 1 := (div_lt_one hc).mpr hZc
    have hnn : 0 ≤ Z / c := div_nonneg hZ.le hc.le
    nlinarith
  have hsq : Real.sqrt (1 - (Z / c) ^ 2) ^ 2 = 1 - (Z / c) ^ 2 := Real.sq_sqrt hsub.le
  have hden : 1 + Real.sqrt (1 - (Z / c) ^ 2) ≠ 0 := by positivity
  unfold dirac1sHartree dirac1sRestFrac
  rw [div_eq_iff hden]
  have h1 : c ^ 2 * (Real.sqrt (1 - (Z / c) ^ 2) - 1) * (1 + Real.sqrt (1 - (Z / c) ^ 2)) =
      c ^ 2 * (Real.sqrt (1 - (Z / c) ^ 2) ^ 2 - 1) := by ring
  rw [h1, hsq]
  field_simp [hc.ne']
  ring

/-- Exact derivative `HasDerivAt (dirac1sHartree Z) (dirac1sDeriv Z c) c` for `0 < Z < c`. -/
theorem dirac1sHartree_hasDerivAt {Z c : ℝ} (hZ : 0 < Z) (hZc : Z < c) :
    HasDerivAt (dirac1sHartree Z) (dirac1sDeriv Z c) c := by
  have hc : 0 < c := lt_trans hZ hZc
  have hsub : 0 < 1 - (Z / c) ^ 2 := by
    have hlt : Z / c < 1 := (div_lt_one hc).mpr hZc
    have hnn : 0 ≤ Z / c := div_nonneg hZ.le hc.le
    nlinarith
  have hsqrt_pos : 0 < Real.sqrt (1 - (Z / c) ^ 2) := Real.sqrt_pos.mpr hsub
  have hden_pos : 0 < 1 + Real.sqrt (1 - (Z / c) ^ 2) := by linarith
  have hg : HasDerivAt (fun x : ℝ => 1 - (Z / x) ^ 2) (2 * Z ^ 2 / c ^ 3) c := by
    have hdiv : HasDerivAt (fun x : ℝ => Z / x) (-Z / c ^ 2) c := by
      simpa [div_eq_mul_inv] using (hasDerivAt_inv hc.ne').const_mul Z
    have hsq := hdiv.pow 2
    have h1 := (hasDerivAt_const c (1 : ℝ)).sub hsq
    convert h1 using 1
    simp only [Nat.cast_ofNat, Nat.add_one_sub_one, pow_one, zero_sub]
    field_simp [hc.ne']
  have hrt : HasDerivAt (fun x : ℝ => Real.sqrt (1 - (Z / x) ^ 2))
      (Z ^ 2 / (c ^ 3 * Real.sqrt (1 - (Z / c) ^ 2))) c := by
    have h1 := hg.sqrt hsub.ne'
    convert h1 using 1
    field_simp [hc.ne', hsqrt_pos.ne']
  have hadd : HasDerivAt (fun x : ℝ => 1 + Real.sqrt (1 - (Z / x) ^ 2))
      (Z ^ 2 / (c ^ 3 * Real.sqrt (1 - (Z / c) ^ 2))) c := by
    convert (hasDerivAt_const c (1 : ℝ)).add hrt using 1
    ring
  have hquot := (hasDerivAt_const c (-(Z ^ 2))).div hadd hden_pos.ne'
  convert hquot using 1
  unfold dirac1sDeriv
  field_simp [hc.ne', hsqrt_pos.ne', hden_pos.ne']; ring

/-- **HEADLINE PART 4 (`.mathematics`) — EXACT RELATIVISTIC DIRAC `1s` `α_EM`-BAND MONOTONICITY,
STRICT CONCAVITY, UNIFORM INTERVAL LIPSCHITZ BOUND & FIXED-`m_e c_phys²` UNIT SCALING:** -/
theorem relativistic_dirac1s_alpha_band_and_unit_scaling_law :
    (∀ {Z c : ℝ}, 0 < Z → Z < c →
      dirac1sHartree Z c = c ^ 2 * dirac1sRestFrac Z c ∧
      dirac1sHartree Z c < -(Z ^ 2) / 2 ∧
      HasDerivAt (dirac1sHartree Z) (dirac1sDeriv Z c) c ∧
      0 < dirac1sDeriv Z c) ∧
    (∀ {Z c_lo c₁ c₂ : ℝ}, 0 < Z → Z < c_lo → c_lo ≤ c₁ → c₁ < c₂ →
      dirac1sHartree Z c₁ < dirac1sHartree Z c₂ ∧
      dirac1sDeriv Z c₂ < dirac1sDeriv Z c₁ ∧
      dirac1sHartree Z c₂ - dirac1sHartree Z c₁ ≤ dirac1sDeriv Z c_lo * (c₂ - c₁)) ∧
    (∀ {Z c m_phys lam_C : ℝ}, 0 < Z → Z < c → 0 < m_phys → 0 < lam_C →
      m_phys * dirac1sRestFrac Z c = (m_phys / c ^ 2) * dirac1sHartree Z c ∧
      (m_phys / c ^ 2) / (c * lam_C) ^ 3 = (m_phys / lam_C ^ 3) / c ^ 5) := by
  have hderiv_pos : ∀ {Z c : ℝ}, 0 < Z → Z < c → 0 < dirac1sDeriv Z c := by
    intro Z c hZ hZc
    have hc : 0 < c := lt_trans hZ hZc
    have hsub : 0 < 1 - (Z / c) ^ 2 := by
      have hlt : Z / c < 1 := (div_lt_one hc).mpr hZc
      have hnn : 0 ≤ Z / c := div_nonneg hZ.le hc.le
      nlinarith
    have hrt : 0 < Real.sqrt (1 - (Z / c) ^ 2) := Real.sqrt_pos.mpr hsub
    unfold dirac1sDeriv; positivity
  have hderiv_anti : ∀ {Z c₁ c₂ : ℝ}, 0 < Z → Z < c₁ → c₁ < c₂ →
      dirac1sDeriv Z c₂ < dirac1sDeriv Z c₁ := by
    intro Z c₁ c₂ hZ hZc₁ hc12
    have hc₁ : 0 < c₁ := lt_trans hZ hZc₁
    have hc₂ : 0 < c₂ := lt_trans hc₁ hc12
    have hsub₁ : 0 < 1 - (Z / c₁) ^ 2 := by
      have hlt : Z / c₁ < 1 := (div_lt_one hc₁).mpr hZc₁
      nlinarith [div_nonneg hZ.le hc₁.le]
    have hsub_lt : 1 - (Z / c₁) ^ 2 < 1 - (Z / c₂) ^ 2 := by
      have hdiv : Z / c₂ < Z / c₁ := div_lt_div_of_pos_left hZ hc₁ hc12
      nlinarith [div_nonneg hZ.le hc₂.le]
    have hs₁ : 0 < Real.sqrt (1 - (Z / c₁) ^ 2) := Real.sqrt_pos.mpr hsub₁
    have hs_lt : Real.sqrt (1 - (Z / c₁) ^ 2) < Real.sqrt (1 - (Z / c₂) ^ 2) :=
      Real.sqrt_lt_sqrt hsub₁.le hsub_lt
    have hs₂ : 0 < Real.sqrt (1 - (Z / c₂) ^ 2) := lt_trans hs₁ hs_lt
    have hden_lt : c₁ ^ 3 * Real.sqrt (1 - (Z / c₁) ^ 2) * (1 + Real.sqrt (1 - (Z / c₁) ^ 2)) ^ 2 <
        c₂ ^ 3 * Real.sqrt (1 - (Z / c₂) ^ 2) * (1 + Real.sqrt (1 - (Z / c₂) ^ 2)) ^ 2 := by
      have hc3 : c₁ ^ 3 < c₂ ^ 3 := pow_lt_pow_left₀ hc12 hc₁.le (by decide)
      have h12 : (1 + Real.sqrt (1 - (Z / c₁) ^ 2)) ^ 2 < (1 + Real.sqrt (1 - (Z / c₂) ^ 2)) ^ 2 := by
        nlinarith
      have hprod : c₁ ^ 3 * Real.sqrt (1 - (Z / c₁) ^ 2) < c₂ ^ 3 * Real.sqrt (1 - (Z / c₂) ^ 2) :=
        mul_lt_mul hc3 hs_lt.le hs₁ (pow_nonneg hc₂.le 3)
      exact mul_lt_mul hprod h12.le (by positivity) (by positivity)
    unfold dirac1sDeriv
    exact div_lt_div_of_pos_left (by positivity) (by positivity) hden_lt
  refine ⟨?_, ?_, ?_⟩
  · intro Z c hZ hZc
    have hc : 0 < c := lt_trans hZ hZc
    have hsub : 0 < 1 - (Z / c) ^ 2 := by
      have hlt : Z / c < 1 := (div_lt_one hc).mpr hZc
      nlinarith [div_nonneg hZ.le hc.le]
    have hrt_lt1 : Real.sqrt (1 - (Z / c) ^ 2) < 1 := by
      have hpos : 0 < (Z / c) ^ 2 := by positivity
      calc Real.sqrt (1 - (Z / c) ^ 2) < Real.sqrt 1 := Real.sqrt_lt_sqrt hsub.le (by linarith)
        _ = 1 := Real.sqrt_one
    have hlt_nr : dirac1sHartree Z c < -(Z ^ 2) / 2 := by
      unfold dirac1sHartree
      have hden_pos : 0 < 1 + Real.sqrt (1 - (Z / c) ^ 2) := by positivity
      have hgt : Z ^ 2 / 2 < Z ^ 2 / (1 + Real.sqrt (1 - (Z / c) ^ 2)) :=
        div_lt_div_of_pos_left (by positivity) hden_pos (by linarith)
      linarith [neg_div (1 + Real.sqrt (1 - (Z / c) ^ 2)) (Z ^ 2), neg_div (2 : ℝ) (Z ^ 2)]
    exact ⟨dirac1sHartree_eq_c_sq_restFrac hZ hZc, hlt_nr,
      dirac1sHartree_hasDerivAt hZ hZc, hderiv_pos hZ hZc⟩
  · intro Z c_lo c₁ c₂ hZ hZlo hlo1 h12
    have hZc₁ : Z < c₁ := lt_of_lt_of_le hZlo hlo1
    have hderiv_on : ∀ x ∈ Set.Icc c₁ c₂, HasDerivAt (dirac1sHartree Z) (dirac1sDeriv Z x) x :=
      fun x hx => dirac1sHartree_hasDerivAt hZ (lt_of_lt_of_le hZc₁ hx.1)
    have hstrict : dirac1sHartree Z c₁ < dirac1sHartree Z c₂ :=
      strictMonoOn_of_deriv_pos (convex_Icc c₁ c₂)
        (fun x hx => (hderiv_on x hx).continuousAt.continuousWithinAt)
        (fun x hx => by
          rw [(hderiv_on x (interior_subset hx)).deriv]
          exact hderiv_pos hZ (lt_of_lt_of_le hZc₁ (interior_subset hx).1))
        ⟨le_rfl, h12.le⟩ ⟨h12.le, le_rfl⟩ h12
    have hlip : dirac1sHartree Z c₂ - dirac1sHartree Z c₁ ≤ dirac1sDeriv Z c_lo * (c₂ - c₁) := by
      obtain ⟨ξ, hξ, hmv⟩ := exists_hasDerivAt_eq_slope (dirac1sHartree Z) (dirac1sDeriv Z) h12
        (fun x hx => (hderiv_on x hx).continuousAt.continuousWithinAt)
        (fun x hx => hderiv_on x (Set.Ioo_subset_Icc_self hx))
      have hξ_gt : c_lo < ξ := lt_of_le_of_lt hlo1 hξ.1
      have hd_le : dirac1sDeriv Z ξ ≤ dirac1sDeriv Z c_lo :=
        (hderiv_anti hZ hZlo hξ_gt).le
      have hsub_pos : 0 < c₂ - c₁ := sub_pos.mpr h12
      have heq : dirac1sHartree Z c₂ - dirac1sHartree Z c₁ = dirac1sDeriv Z ξ * (c₂ - c₁) := by
        rw [hmv]; field_simp [hsub_pos.ne']
      rw [heq]
      exact mul_le_mul_of_nonneg_right hd_le hsub_pos.le
    exact ⟨hstrict, hderiv_anti hZ hZc₁ h12, hlip⟩
  · intro Z c m_phys lam_C hZ hZc hm hl
    have hc : 0 < c := lt_trans hZ hZc
    refine ⟨?_, ?_⟩
    · rw [dirac1sHartree_eq_c_sq_restFrac hZ hZc]
      field_simp [hc.ne']
    · field_simp [hc.ne', hl.ne']

end RelativisticAlphaTransfer

/-! ##########################################################################################
    PART 5 — STRICTLY IRREDUCIBLE `.rooted` `LivingOSFermionicAtomicBridgePackage`
             (2 OWN DATA / 2 OWN PROOF FIELDS, ZERO DEAD FIELDS, ZERO PIGGYBACKING)
             + CONCRETE NON-VACUOUS 2-VERTEX DIPOLE WITNESS
    ########################################################################################## -/

section RootedLivingOSAtomicBridge

/-- Strictly irreducible Rung-2.4B substrate bridge package (`2` own data / `2` own proof fields —
every single field strictly load-bearing and pairwise non-subsumed) wiring ANY Rung-0
`SubstrateSpec S` and Rung-2.2 `LivingSolitonEmergencePackage S` (`P`) into the end-to-end
Slater 1-RDM → discrete Gauss's law → Thomson flux → living `CliffordCLR` initial drift &
free-energy descent → simultaneous constructive `O(a²)` flux-concentration bag ceiling →
reference-subtracted living screening shift chain. -/
structure LivingOSFermionicAtomicBridgePackage
    (S : SubstrateSpec)
    (P : LivingSolitonEmergencePackage S) where
  a_lat : ℝ
  u_star : ℝ
  h_a_pos : 0 < a_lat
  h_u_pos : 0 < u_star

/-- **HEADLINE PART 5 (`.rooted`, `eft_interface_bridged`) — STRICTLY IRREDUCIBLE
`LivingOSFermionicAtomicBridgePackage` SUBSTRATE BRIDGE:**
every conjunct genuinely couples `(S, P, B)` with zero dead fields, zero piggybacking, and zero
positivity echoes:
1. **Slater 1-RDM Neutrality → Thomson Optimality → Exact Initial Living `CliffordCLR` Drift:**
   for any finite oriented graph `(Fin M, E, src, dst)`, any Slater frame `X ∈ St(N, M)`, nuclear
   charges `Z_site` with `∑ Z_site = N`, and site charge `q v = Z_site v - (stiefelProj X v v).re`:
   (a) exact global neutrality `∑ v, q v = 0`;
   (b) any Poisson solution `φ` with frozen vacuum resistance `4π / B.a_lat` yields the unique
       Thomson-optimal flux `f_*`;
   (c) at `K_e(0) = K_vac P.r_lat`, the exact living `CliffordCLR` initial drift equals
       `-S.η * R_plus (K_vac P.r_lat) * s_e(f_* e)` (strictly `< 0` whenever `f_* e ≠ 0`, vs. `0`
       on Frozen);
2. **Exact Fixed-Source Living Dielectric Lyapunov Descent:**
   `HasDerivAt` of `livingDielectricEnergy P.r_lat B.u_star (fun _ => B.a_lat ^ 3) s K` at `t = 0`
   equals `-∑_e B.a_lat ^ 3 * B.u_star * S.η * R_plus (K_vac P.r_lat) * (s e)² ≤ 0`, strictly `< 0`
   whenever `∃ e, f_* e ≠ 0`;
3. **Simultaneous Constructive `O(a²)` Flux-Concentration Bag Obstruction:**
   for any valid path `p` from `v₀` to `v₁` with `p.length * B.a_lat ≤ C`, `filamentFlux p Q`
   satisfies exact discrete Gauss's law while costing `≤ C * B.u_star * B_bag P.r_lat * B.a_lat ^ 2`;
4. **Exact Signed Reference-Subtracted Screening Shift:**
   for screened strains `0 ≤ s_tot e ≤ s_nuc e`, the reference-subtracted living dielectric shift
   is `≥ 0` (and strictly `> 0` if any edge has `s_tot e < s_nuc e`). -/
theorem canonical_living_os_fermionic_atomic_substrate_bridge
    (S : SubstrateSpec)
    (P : LivingSolitonEmergencePackage S)
    (B : LivingOSFermionicAtomicBridgePackage S P) :
    (∀ {M N : ℕ} {E : Type} [Fintype E] [DecidableEq E]
      (src dst : E → Fin M) (X : Matrix (Fin M) (Fin N) ℂ), Xᴴ * X = 1 →
      ∀ (Z_site : Fin M → ℝ), (∑ v : Fin M, Z_site v = (N : ℝ)) →
      let q : Fin M → ℝ := fun v => Z_site v - (stiefelProj X v v).re
      (∑ v : Fin M, q v = 0) ∧
      ∀ (φ : Fin M → ℝ),
        (∀ x, graphDiv src dst (fun e => (4 * Real.pi / B.a_lat)⁻¹ * graphGrad src dst φ e) x = q x) →
        let f_star : E → ℝ := fun e => (4 * Real.pi / B.a_lat)⁻¹ * graphGrad src dst φ e
        let s_star : E → ℝ := fun e => edgeStrain B.a_lat B.u_star (K_vac P.r_lat) (f_star e)
        (∀ f : E → ℝ, (∀ x, graphDiv src dst f x = q x) →
          thomsonEnergy (fun _ => 4 * Real.pi / B.a_lat) f_star ≤
            thomsonEnergy (fun _ => 4 * Real.pi / B.a_lat) f) ∧
        (∀ e : E,
          clrDriftPlus S.η P.r_lat (1 - s_star e) (K_vac P.r_lat) =
            -S.η * R_plus (K_vac P.r_lat) * s_star e ∧
          (f_star e ≠ 0 → clrDriftPlus S.η P.r_lat (1 - s_star e) (K_vac P.r_lat) < 0)) ∧
        (∀ (K : E → ℝ → ℝ),
          (∀ e, K e 0 = K_vac P.r_lat) →
          (∀ e, HasDerivAt (K e) (clrDriftPlus S.η P.r_lat (1 - s_star e) (K e 0)) 0) →
          HasDerivAt (fun τ => livingDielectricEnergy P.r_lat B.u_star
              (fun _ => B.a_lat ^ 3) s_star (fun e => K e τ))
            (-∑ e : E, B.a_lat ^ 3 * B.u_star * S.η * R_plus (K_vac P.r_lat) * (s_star e) ^ 2) 0 ∧
          -∑ e : E, B.a_lat ^ 3 * B.u_star * S.η * R_plus (K_vac P.r_lat) * (s_star e) ^ 2 ≤ 0 ∧
          ((∃ e : E, f_star e ≠ 0) →
            -∑ e : E, B.a_lat ^ 3 * B.u_star * S.η * R_plus (K_vac P.r_lat) * (s_star e) ^ 2 < 0))) ∧
    (∀ {V E : Type} [Fintype E] [DecidableEq V] [DecidableEq E]
      (src dst : E → V) (Q : ℝ) {v₀ v₁ : V} {p : List (E × Bool)},
      IsValidPath src dst v₀ v₁ p → ∀ C : ℝ, (p.length : ℝ) * B.a_lat ≤ C →
      (∀ x, graphDiv src dst (filamentFlux p Q) x = dipoleCharge v₀ v₁ Q x) ∧
      0 ≤ livingElectricEnergy P.r_lat B.a_lat B.u_star (filamentFlux p Q) ∧
      livingElectricEnergy P.r_lat B.a_lat B.u_star (filamentFlux p Q) ≤
        C * B.u_star * B_bag P.r_lat * B.a_lat ^ 2) ∧
    (∀ {E : Type} [Fintype E] (s_nuc s_tot : E → ℝ),
      (∀ e, 0 ≤ s_tot e) → (∀ e, s_tot e ≤ s_nuc e) →
      0 ≤ ∑ e : E, B.a_lat ^ 3 * B.u_star *
          (softeningExcess P.r_lat (s_nuc e) - softeningExcess P.r_lat (s_tot e)) ∧
      ((∃ e : E, s_tot e < s_nuc e) →
        0 < ∑ e : E, B.a_lat ^ 3 * B.u_star *
          (softeningExcess P.r_lat (s_nuc e) - softeningExcess P.r_lat (s_tot e)))) := by
  have hr4 : 4 < P.r_lat := P.h_r_gt_four
  have hr0 : 0 < P.r_lat := by linarith
  have hKvac : 0 < K_vac P.r_lat := K_vac_pos hr4
  have hRp : 0 < R_plus (K_vac P.r_lat) := (R_plus_bounds hKvac).1
  have hslope1 : phiPlusSlope P.r_lat (K_vac P.r_lat) = 1 :=
    (K_eq_spec hr0 (by rw [div_lt_one hr0]; exact hr4)).2.1
  refine ⟨?_, ?_, ?_⟩
  · intro M N E _ _ src dst X hX Z_site hZsum q
    have htrP : ∑ v : Fin M, (stiefelProj X v v).re = (N : ℝ) := by
      have h1 : (stiefelProj X).trace = (Xᴴ * X).trace := Matrix.trace_mul_comm X Xᴴ
      rw [hX] at h1
      have hre := congrArg Complex.re h1
      simpa [Matrix.trace, Matrix.diag, Complex.re_sum] using hre
    have hneut : ∑ v : Fin M, q v = 0 := by
      dsimp [q]; rw [Finset.sum_sub_distrib, hZsum, htrP, sub_self]
    refine ⟨hneut, ?_⟩
    intro φ hpois f_star s_star
    have hRpos : ∀ _e : E, 0 < 4 * Real.pi / B.a_lat := fun _ => by positivity [B.h_a_pos]
    have hthom := fixed_dielectric_thomson_principle src dst (fun _ => 4 * Real.pi / B.a_lat)
      hRpos q φ hpois
    have hdrift : ∀ e : E,
        clrDriftPlus S.η P.r_lat (1 - s_star e) (K_vac P.r_lat) =
          -S.η * R_plus (K_vac P.r_lat) * s_star e ∧
        (f_star e ≠ 0 → clrDriftPlus S.η P.r_lat (1 - s_star e) (K_vac P.r_lat) < 0) := by
      intro e
      have heq : clrDriftPlus S.η P.r_lat (1 - s_star e) (K_vac P.r_lat) =
          -S.η * R_plus (K_vac P.r_lat) * s_star e := by
        rw [clrDriftPlus_eq_mobility_form S.η P.r_lat (1 - s_star e) hKvac hr0.ne', hslope1]
        ring
      refine ⟨heq, fun hne => ?_⟩
      rw [heq]
      have hspos : 0 < s_star e := by
        dsimp [s_star]; unfold edgeStrain
        have hf2 : 0 < (f_star e) ^ 2 := sq_pos_of_ne_zero hne
        positivity [B.h_a_pos, B.h_u_pos, hKvac, Real.pi_pos]
      have hpos := mul_pos (mul_pos S.h_η_pos hRp) hspos
      linarith
    refine ⟨fun f hf => (hthom.2.2 f hf).2.1, hdrift, fun K hK0 hKode => ?_⟩
    have hKp : ∀ e, 0 < K e 0 := fun e => by rw [hK0 e]; exact hKvac
    have hlyap := livingDielectricEnergy_clr_lyapunov hr0 B.h_u_pos S.h_η_pos
      (fun _ : E => B.a_lat ^ 3) s_star (fun _ => pow_nonneg B.h_a_pos.le 3) K hKp hKode
    have hrew : (-∑ e : E, B.a_lat ^ 3 * B.u_star * S.η * R_plus (K e 0) *
          (phiPlusSlope P.r_lat (K e 0) - (1 - s_star e)) ^ 2) =
        -∑ e : E, B.a_lat ^ 3 * B.u_star * S.η * R_plus (K_vac P.r_lat) * (s_star e) ^ 2 := by
      congr 1
      refine Finset.sum_congr rfl fun e _ => ?_
      rw [hK0 e, hslope1]; ring
    rw [hrew] at hlyap
    refine ⟨hlyap.1, hlyap.2, ?_⟩
    rintro ⟨e₀, hne₀⟩
    have hspos : 0 < s_star e₀ := by
      dsimp [s_star]; unfold edgeStrain
      have hf2 : 0 < (f_star e₀) ^ 2 := sq_pos_of_ne_zero hne₀
      positivity [B.h_a_pos, B.h_u_pos, hKvac, Real.pi_pos]
    have hsum_pos : 0 < ∑ e : E, B.a_lat ^ 3 * B.u_star * S.η * R_plus (K_vac P.r_lat) *
        (s_star e) ^ 2 := by
      refine Finset.sum_pos' (fun e _ => by
        positivity [B.h_a_pos, B.h_u_pos, S.h_η_pos, hRp])
        ⟨e₀, Finset.mem_univ e₀, by positivity [B.h_a_pos, B.h_u_pos, S.h_η_pos, hRp, hspos]⟩
    linarith
  · intro V E _ _ _ src dst Q v₀ v₁ p hp C hC
    have h := living_electric_flux_concentration_no_go src dst hr4 B.h_a_pos B.h_u_pos Q hp
    exact ⟨h.1, h.2.1.1, h.2.2 C hC⟩
  · intro E _ s_nuc s_tot hst hscr
    have h := living_unsubtracted_ordering_and_reference_subtracted_screening_sign
      hr4 B.h_u_pos (fun _ : E => B.a_lat ^ 3) s_nuc s_tot
      (fun _ => pow_nonneg B.h_a_pos.le 3) hst hscr
    exact ⟨h.2.1, fun ⟨e₀, hlt⟩ => h.2.2 ⟨e₀, pow_pos B.h_a_pos 3, hlt⟩⟩

/-- **Concrete Non-Vacuous 2-Vertex / 1-Edge Dipole Witness (`M = 2, N = 1, a_lat = 1/2, u_star = 1`):**
constructs a concrete `LivingOSFermionicAtomicBridgePackage S P` over `canonical_living_soliton_instantiation`
(`r_lat = 6`), a Slater frame `X = !![1; 0] ∈ St(1, 2)`, nuclear charge `Z_site = ![0, 1]` giving
nonzero neutral dipole `q = ![-1, +1]`, exact Thomson flux `f_* 0 = -1 ≠ 0`, strictly negative
initial living `CliffordCLR` drift `K̇_0(0) < 0` (vs. Frozen `0`), an explicit initial-slope CLR
trajectory `K_lin` with strictly negative fixed-source free-energy Lyapunov derivative `U̇_live(0) < 0`,
AND a matching-source filament `filamentFlux [((0 : Fin 1), true)] (-1)` whose divergence equals `q`
identically while satisfying the constructive `O(a²)` bag ceiling `(1 / 8) * B_bag 6`! -/
theorem canonical_living_os_fermionic_atomic_instantiation :
    ∃ (S : SubstrateSpec) (P : LivingSolitonEmergencePackage S)
      (B : LivingOSFermionicAtomicBridgePackage S P),
      P.r_lat = 6 ∧ B.a_lat = 1 / 2 ∧ B.u_star = 1 ∧
      let src : Fin 1 → Fin 2 := fun _ => 0
      let dst : Fin 1 → Fin 2 := fun _ => 1
      let X : Matrix (Fin 2) (Fin 1) ℂ := Matrix.of fun i _ => if i = 0 then 1 else 0
      let Z_site : Fin 2 → ℝ := fun v => if v = 0 then 0 else 1
      let φ : Fin 2 → ℝ := fun v => if v = 0 then -(8 * Real.pi) else 0
      let q : Fin 2 → ℝ := fun v => Z_site v - (stiefelProj X v v).re
      let f_star : Fin 1 → ℝ := fun e => (4 * Real.pi / B.a_lat)⁻¹ * graphGrad src dst φ e
      let s_star : Fin 1 → ℝ := fun e => edgeStrain B.a_lat B.u_star (K_vac P.r_lat) (f_star e)
      let K_lin : Fin 1 → ℝ → ℝ := fun e t =>
        K_vac P.r_lat + t * clrDriftPlus S.η P.r_lat (1 - s_star e) (K_vac P.r_lat)
      let f_fil : Fin 1 → ℝ := filamentFlux [((0 : Fin 1), true)] (-1)
      Xᴴ * X = 1 ∧
      (∑ v : Fin 2, Z_site v = (1 : ℝ)) ∧
      (∀ x, graphDiv src dst f_star x = q x) ∧
      f_star 0 = -1 ∧
      clrDriftPlus S.η P.r_lat (1 - s_star 0) (K_vac P.r_lat) < 0 ∧
      HasDerivAt
        (fun t => livingDielectricEnergy P.r_lat B.u_star (fun _ => B.a_lat ^ 3) s_star
          (fun e => K_lin e t))
        (-∑ e : Fin 1, B.a_lat ^ 3 * B.u_star * S.η * R_plus (K_vac P.r_lat) * (s_star e) ^ 2) 0 ∧
      (-∑ e : Fin 1, B.a_lat ^ 3 * B.u_star * S.η * R_plus (K_vac P.r_lat) * (s_star e) ^ 2) < 0 ∧
      IsValidPath src dst 0 1 [((0 : Fin 1), true)] ∧
      (∀ x, graphDiv src dst f_fil x = q x) ∧
      livingElectricEnergy P.r_lat B.a_lat B.u_star f_fil ≤ (1 / 8 : ℝ) * B_bag 6 := by
  obtain ⟨S, P, hr6, _, _, _, _⟩ := canonical_living_soliton_instantiation
  let B : LivingOSFermionicAtomicBridgePackage S P :=
    { a_lat := 1 / 2
      u_star := 1
      h_a_pos := by norm_num
      h_u_pos := by norm_num }
  let src : Fin 1 → Fin 2 := fun _ => 0
  let dst : Fin 1 → Fin 2 := fun _ => 1
  let X : Matrix (Fin 2) (Fin 1) ℂ := Matrix.of fun i _ => if i = 0 then 1 else 0
  let Z_site : Fin 2 → ℝ := fun v => if v = 0 then 0 else 1
  let φ : Fin 2 → ℝ := fun v => if v = 0 then -(8 * Real.pi) else 0
  let q : Fin 2 → ℝ := fun v => Z_site v - (stiefelProj X v v).re
  let f_star : Fin 1 → ℝ := fun e => (4 * Real.pi / B.a_lat)⁻¹ * graphGrad src dst φ e
  let s_star : Fin 1 → ℝ := fun e => edgeStrain B.a_lat B.u_star (K_vac P.r_lat) (f_star e)
  let K_lin : Fin 1 → ℝ → ℝ := fun e t =>
    K_vac P.r_lat + t * clrDriftPlus S.η P.r_lat (1 - s_star e) (K_vac P.r_lat)
  have hX : Xᴴ * X = 1 := by
    ext i j; fin_cases i; fin_cases j
    simp [X, Matrix.mul_apply, Matrix.conjTranspose_apply]
  have hZ : ∑ v : Fin 2, Z_site v = ((1 : ℕ) : ℝ) := by simp [Z_site, Fin.sum_univ_two]
  have hf0 : f_star 0 = -1 := by
    dsimp [f_star, B, graphGrad, src, dst, φ]
    have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
    field_simp [hpi]; ring
  have hpois : ∀ x : Fin 2, graphDiv src dst f_star x = q x := by
    intro x
    fin_cases x
    · simp only [graphDiv, Fin.sum_univ_one, src, dst, hf0, q]
      simp [Z_site, stiefelProj, X, Matrix.mul_apply, Matrix.conjTranspose_apply]
    · simp only [graphDiv, Fin.sum_univ_one, src, dst, hf0, q]
      simp [Z_site, stiefelProj, X, Matrix.mul_apply, Matrix.conjTranspose_apply]
  have hbridge := canonical_living_os_fermionic_atomic_substrate_bridge S P B
  have hpart1 := (hbridge.1 src dst X hX Z_site hZ).2 φ hpois
  have hdrift_neg : clrDriftPlus S.η P.r_lat (1 - s_star 0) (K_vac P.r_lat) < 0 :=
    (hpart1.2.1 0).2 (by change f_star 0 ≠ 0; rw [hf0]; norm_num)
  have hK0 : ∀ e : Fin 1, K_lin e 0 = K_vac P.r_lat := fun e => by simp [K_lin]
  have hKode : ∀ e : Fin 1,
      HasDerivAt (K_lin e) (clrDriftPlus S.η P.r_lat (1 - s_star e) (K_lin e 0)) 0 := by
    intro e
    rw [hK0 e]
    have h1 := (hasDerivAt_const (0 : ℝ) (K_vac P.r_lat)).add
      ((hasDerivAt_id (0 : ℝ)).mul_const (clrDriftPlus S.η P.r_lat (1 - s_star e) (K_vac P.r_lat)))
    convert h1 using 1
    ring
  have hlyap := hpart1.2.2 K_lin hK0 hKode
  have hlyap_neg :
      (-∑ e : Fin 1, B.a_lat ^ 3 * B.u_star * S.η * R_plus (K_vac P.r_lat) * (s_star e) ^ 2) < 0 :=
    hlyap.2.2 ⟨0, by change f_star 0 ≠ 0; rw [hf0]; norm_num⟩
  have hpath : IsValidPath src dst 0 1 [((0 : Fin 1), true)] :=
    IsValidPath.cons (v₁ := 1) rfl rfl (IsValidPath.nil 1)
  have hfil := hbridge.2.1 src dst (-1) hpath (1 / 2) (by dsimp [B]; norm_num)
  have hfil_div : ∀ x : Fin 2,
      graphDiv src dst (filamentFlux [((0 : Fin 1), true)] (-1)) x = q x := by
    intro x
    rw [hfil.1 x]
    fin_cases x <;>
      simp [dipoleCharge, q, Z_site, stiefelProj, X, Matrix.mul_apply, Matrix.conjTranspose_apply]
  have hbag := hfil.2.2
  have hbag_eval : (1 / 2 : ℝ) * B.u_star * B_bag P.r_lat * B.a_lat ^ 2 = (1 / 8 : ℝ) * B_bag 6 := by
    rw [hr6]; dsimp [B]; ring
  rw [hbag_eval] at hbag
  exact ⟨S, P, B, hr6, rfl, rfl, hX, by simp only [Nat.cast_one] at hZ; exact hZ,
    hpois, hf0, hdrift_neg, hlyap.1, hlyap_neg, hpath, hfil_div, hbag⟩

end RootedLivingOSAtomicBridge

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 97)
    ########################################################################################## -/

section RegisteredNodes

def node_many_body_os_character_dichotomy_and_unsigned_no_go_law : NodeMeta :=
  { decl := ``many_body_os_character_dichotomy_and_unsigned_no_go_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod40.{osKernel, osForm, os_reflection_positivity_and_tensor_factorization}, Mathlib.{Equiv.Perm.isConj_swap, Equiv.Perm.swap_induction_on', Matrix.PosSemidef.conjTranspose_mul_mul_same}",
      "MODEL: N-particle product OS kernel osKernelN N lam f on Config N Omega = Fin N -> Omega, feature Gram matrix osFeatureMat, left unitary S_N permutation representation permMat, symmetric/antisymmetric orthogonal projectors symProj/antisymProj, and counting-space l^2 modulus wave absWave",
      "SCOPE: proves exact N-particle OS reflection positivity, exact Gram factorization osForm = <A F, A G> (inducing a Hilbert-space isometry on the OS quotient by ker A, surjective onto the full mode space under a rank hypothesis), exact S_N commutation with osKernelN, exact S_N 1D-character dichotomy (N >= 2: every 1D character equals chi_+ = 1 or chi_- = sign; higher-dimensional irreps exist for N >= 3), Hermiticity/idempotence/mutual orthogonality/POS preservation of sectorProj, quantitative unsigned-transfer exchange penalty 2 m ||psi||^2 <= <|psi|, T |psi|> - Re <psi, T psi>, and zero-Perron-Frobenius Bosonic ground-state selection for every strictly positive real S_N-covariant transfer matrix T and eigenvector v whose eigenvalue lamMax satisfies the global counting-l^2 Rayleigh upper bound hmax (forall w, Re <w, T w> <= lamMax ||w||^2, e.g. real symmetric kernels; No-Go Wall #1). Supporting Part 1 theorems proved separately: osFeatureMat_conjTranspose_mul, osForm_eq_feature_inner, osKernelN_apply_eq_prod, sectorProj_properties, absWave_sym_of_antisym, unsigned_transfer_exchange_penalty. HARD BOUNDARY: applies in counting l^2 norm to entrywise strictly positive S_N-covariant real kernels satisfying the explicit Rayleigh variational bound hmax; disconnected spin blocks require restricting to an irreducible block or primitive positive power, signed excited sectors coexist, and physical selection of fermionic statistics (Grassmann grading or FR pi_1(Q_B) = Z_2 deck representation) remains an explicit structural input"
    ],
    title := "PART 1 (MOD 97) — MANY-BODY OS REFLECTION POSITIVITY, `S_N` 1D-CHARACTER DICHOTOMY & UNSIGNED-BOSONIC TRANSFER NO-GO WALL",
    paper := "Foundation/Rung2_Matter_3D/LivingOSManyBodyFermionsGaugedAtomAndAlphaTransfer.lean (Module 97, Part 1)" }

def node_general_car_slater_condon_module95_recovery_and_variational_law : NodeMeta :=
  { decl := ``general_car_slater_condon_module95_recovery_and_variational_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod86.{createOp, annihOp, numberOp}, Mod93.{E_clr, K_vac}, Mod94.{softeningExcess, softeningExcess_hasDerivAt, softeningExcess_deriv_nonneg, softeningExcess_deriv_pos}, Mod95.{realFrob, stiefelProj, electronicEnergy, stiefelMinEnergy, stiefelGroundMat, stiefel_ky_fan_lower_bound}, Mathlib.{Matrix.det_one_add_mul_comm, Matrix.det_updateRow_add, Finset.prod_one_add}",
      "MODEL: general-M Jordan-Wigner CAR Fock space FockSpaceM M = Finset (Fin M) -> C, normalized Slater-determinant map slaterDet : St(N, M) -> Wave N (Fin M) (invariant on right SU(N) orbits, injective only modulo the corresponding quotient), many-body oneBodyOp h + twoBodyOp W, and induced Hartree-Fock linear operator hartreeFockL W",
      "SCOPE: proves exact general-M CAR anticommutators, adjointness createOpM_adjoint_annihOpM, M = 5 specialization matching Module 86, idempotent occupation exclusion N_k^2 = N_k, free second-quantized Fock trace sum_s prod_{k in s} mu_k = prod_k (1 + mu_k); exact antisymmetry, Pauli vanishing, M < N vanishing, U(N) determinant-phase covariance, and Cauchy-Binet/Lowdin overlap <slaterDet X, slaterDet Y> = det(X^H Y) (unit norm on St(N, M)); exact 1-body and 2-body Slater-Condon theorems via Weinstein-Aronszajn matrix-unit mixed differences recovering Module 95's electronicEnergy h (hartreeFockL W) X identically (with proven Hermiticity preservation and Frobenius self-adjointness of hartreeFockL W); Rayleigh-Ritz variational ceiling E_0 <= E_HF and exact non-interacting saturation at W = 0; plus separately proved living_unsubtracted_ordering_and_reference_subtracted_screening_sign establishing both unsubtracted E_clr <= K_vac s and reference-subtracted screening sign Delta U_net >= 0 (matching EXP-LP-095). Supporting Part 2 theorems proved separately: createOpM_five_eq_mod86, createOpM_adjoint_annihOpM, slaterDet_antisym_pauli_and_unitary_cov, slaterDet_norm_one_on_stiefel, slater_condon_one_body, slater_condon_two_body, rayleigh_ritz_ceiling_and_free_saturation, living_unsubtracted_ordering_and_reference_subtracted_screening_sign. HARD BOUNDARY: derives St(N, M) and Hartree-Fock conditionally within the antisymmetric sector; correlation energy E_corr = E_0 - E_HF <= 0 and nonlinear LSDA/Dirac-no-pair functionals remain outside single-Slater mean field"
    ],
    title := "PART 2 (MOD 97) — GENERAL-`M` CAR FOCK SPACE, EXACT 1-BODY & 2-BODY SLATER–CONDON RECOVERY OF MODULE 95 & VARIATIONAL BOUNDS",
    paper := "Foundation/Rung2_Matter_3D/LivingOSManyBodyFermionsGaugedAtomAndAlphaTransfer.lean (Module 97, Part 2)" }

def node_compact_u1_thomson_flux_nogo_and_dirac_doublers_law : NodeMeta :=
  { decl := ``compact_u1_thomson_flux_nogo_and_dirac_doublers_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: CliffordMotherPrimitive.{traceCl02, complexToCl02, cliffordBond, cliffordBond_cl02_eq_matrixBond}, Mod40.{IsValidPath, stepSrc, stepDst}, Mod93.{E_clr, E_clr_zero, E_clr_bounds, E_clr_concaveOn, K_vac, K_eq, K_eq_continuous, B_bag}, Mod94.{softeningExcess, softeningExcess_zero, softeningExcess_nonneg, softeningExcess_hasDerivAt}",
      "MODEL: compact U(1) covariant hopping bond u1CovariantBond descending directly from cliffordBond traceCl02, Wilson path holonomy u1WilsonPath, discrete graph divergence/gradient (graphDiv, graphGrad), fixed-positive-dielectric Thomson energy thomsonEnergy R f, unrestricted living electric energy livingElectricEnergy r a uStar f, 1D filament flux filamentFlux p Q, 3D lattice Laplacian symbol latLaplacianSymbol, and 3D Brillouin-zone corner Dirac/Wilson symbols",
      "SCOPE: proves exact U(1) specialization and local U(1)^V gauge invariance of covariant hopping and Wilson holonomies (proved for arbitrary complex links under unitary site transformations, specializing to compact unit-modulus U(1) links); exact discrete summation by parts and closed-graph global neutrality sum_x (B f)_x = 0; exact fixed-positive-dielectric Thomson variational principle (uniqueness of optimal flux f_* and dual energy (1/2) sum q_x phi_x); No-Go Wall #2 (unrestricted living electric flux-concentration obstruction: routing charge Q along a 1D edge path p of length p.length * a <= C satisfies exact discrete Gauss's law while costing <= C u_* B_bag a^2 -> 0 as a -> 0); exact 3D lattice Laplacian plane-wave continuum limit latLaplacianSymbol a k -> ||k||^2 (whose reciprocal gives 1 / ||k||^2 for k != 0 by continuity) contrasted with smooth ungauged shared-K_e O(a^2) overlap attenuation (proved in frozen_coulomb_symbol_persistence_vs_ungauged_a_sq); and exact 3D naive lattice Dirac 8-corner doubling vs. Wilson-Dirac 7-doubler mass lift >= 2 r_W. Supporting Part 3 theorems proved separately: u1_covariant_bond_and_wilson_gauge_invariance, graphDiv_adjoint_and_global_neutrality, fixed_dielectric_thomson_principle, graphDiv_filamentFlux, living_electric_flux_concentration_no_go, frozen_coulomb_symbol_persistence_vs_ungauged_a_sq, lattice_dirac_8_doublers_and_wilson_lift. HARD BOUNDARY: flux-concentration no-go applies to unrestricted equilibrium minimization with concentrated sources and bounded E_clr <= B_bag; continuum Coulomb persistence on a living lattice requires staying on the smooth unmelted branch or adding explicit UV regularization (gradient stiffness |nabla K|^2 or K_min > 0); full 3D interacting lattice Green-function convergence and finite-time dynamics are targeted by planned companion numerical experiments (EXP-LP-097B1)"
    ],
    title := "PART 3 (MOD 97) — COMPACT `U(1)` LIVING LATTICE GAUGE, THOMSON PRINCIPLE, FLUX-CONCENTRATION NO-GO WALL & WILSON–DIRAC DOUBLER LIFT",
    paper := "Foundation/Rung2_Matter_3D/LivingOSManyBodyFermionsGaugedAtomAndAlphaTransfer.lean (Module 97, Part 3)" }

def node_relativistic_dirac1s_alpha_band_and_unit_scaling_law : NodeMeta :=
  { decl := ``relativistic_dirac1s_alpha_band_and_unit_scaling_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{Real.hasDerivAt_sqrt, strictMonoOn_of_deriv_pos, exists_hasDerivAt_eq_slope}",
      "MODEL: exact rationalized relativistic Dirac 1s Hartree binding energy dirac1sHartree Z c = -Z^2 / (1 + sqrt(1 - (Z/c)^2)) for 0 < Z < c = alpha_EM^{-1}, rest-mass fraction dirac1sRestFrac, exact derivative dirac1sDeriv, and fixed physical electron rest-mass/Compton-length unit-conversion scaling",
      "SCOPE: proves exact rationalization dirac1sHartree Z c = c^2 * dirac1sRestFrac Z c, strict deepening below non-relativistic -Z^2/2, exact HasDerivAt, strict monotonicity and strict concavity in c = alpha_EM^{-1} on (Z, infty), uniform interval Lipschitz bound on [c_lo, c_hi] controlled by dirac1sDeriv Z c_lo, and exact fixed-m_e c_phys^2 unit scaling (Ha(c) = m_phys / c^2, a_0(c) = c * lam_C, energy-density factor (m_phys / lam_C^3) / c^5). HARD BOUNDARY: applies to the exact hydrogenic 1s Dirac energy and dimensional unit-conversion algebra; many-electron ionization-energy monotonicity and Z = 1..118 shell topology across Paper 07D's locked alpha_EM^{-1} band are targeted by planned companion numerical experiments (EXP-LP-097B2), and upstream Paper 07D matching retains PDG-conditioned inputs"
    ],
    title := "PART 4 (MOD 97) — EXACT RELATIVISTIC DIRAC `1s` `α_EM`-BAND MONOTONICITY, CONCAVITY, LIPSCHITZ BOUND & UNIT-CONVERSION SCALING",
    paper := "Foundation/Rung2_Matter_3D/LivingOSManyBodyFermionsGaugedAtomAndAlphaTransfer.lean (Module 97, Part 4)" }

def node_canonical_living_os_fermionic_atomic_substrate_bridge : NodeMeta :=
  { decl := ``canonical_living_os_fermionic_atomic_substrate_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{SubstrateSpec, canonicalSubstrate_exists}, Mod93.{LivingSolitonEmergencePackage, canonical_living_soliton_instantiation, R_plus, R_plus_bounds, phiPlusSlope, clrDriftPlus, clrDriftPlus_eq_mobility_form, K_eq_spec, K_vac, K_vac_pos, B_bag}, Mod94.{softeningExcess}, Mod95.{stiefelProj, livingDielectricEnergy, livingDielectricEnergy_clr_lyapunov}, Mod97.Parts1-3",
      "MODEL: strictly irreducible (2 own data / 2 own proof fields: a_lat > 0, u_star > 0) bridge package LivingOSFermionicAtomicBridgePackage S P wiring Rung-0 SubstrateSpec S and Rung-2.2 LivingSolitonEmergencePackage S into the Slater 1-RDM -> neutral site charge -> Thomson flux -> initial living CliffordCLR drift & free-energy Lyapunov descent -> simultaneous constructive O(a^2) flux-concentration bag obstruction -> reference-subtracted living screening shift chain",
      "SCOPE: strictly zero-piggybacking, zero-dead-field rooted bridge (4/4 own fields strictly load-bearing, zero positivity echoes) deriving from (S, P, B): (1) exact Slater 1-RDM global charge neutrality sum_v q_v = 0, exact frozen-vacuum Thomson optimality for resistance 4 pi / a_lat, and exact initial living CliffordCLR drift Kdot_e(0) = -S.eta * R_+(K_vac(P.r_lat)) * s_e(f_* e) (< 0 whenever f_* e != 0, vs. 0 on Frozen); (2) exact fixed-source living dielectric Lyapunov descent HasDerivAt U_live = -sum_e a_lat^3 u_star S.eta R_+(K_vac) s_e^2 <= 0 unconditionally, with < 0 whenever exists e, f_* e != 0; (3) simultaneous constructive O(a^2) filament bag obstruction <= C u_star B_bag(P.r_lat) a_lat^2; and (4) exact signed reference-subtracted screening shift >= 0 (strictly > 0 under strict screening). Non-vacuity is constructively witnessed by canonical_living_os_fermionic_atomic_instantiation (r_lat = 6, a_lat = 1/2, u_star = 1, M = 2, N = 1 dipole with f_* 0 = -1 != 0, strictly negative living drift, explicit trajectory K_lin with strict Lyapunov descent Udot_live(0) < 0, and matching-source filament f_fil = filamentFlux [((0 : Fin 1), true)] (-1) satisfying graphDiv f_fil = q and bag ceiling (1/8) B_bag 6). HARD BOUNDARY (eft_interface_bridged): conditional on fermionic exchange statistics (No-Go Wall #1) and unmelted/regularized living branch selection (No-Go Wall #2); physical electron correlation, relativistic no-pair reduction, nuclear tables beyond B = 4, and first-principles zero-PDG derivation of alpha_EM remain open frontiers targeted by planned companion numerical experiments (EXP-LP-097)"
    ],
    title := "PART 5 (MOD 97) — STRICTLY IRREDUCIBLE `LivingOSFermionicAtomicBridgePackage` SUBSTRATE BRIDGE & DUAL NO-GO SYNTHESIS (`.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingOSManyBodyFermionsGaugedAtomAndAlphaTransfer.lean (Module 97, Part 5)" }

end RegisteredNodes

end

end Foundation.Rung2.LivingOSManyBodyFermionsGaugedAtomAndAlphaTransfer
