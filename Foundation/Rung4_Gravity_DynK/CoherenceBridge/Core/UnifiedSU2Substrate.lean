/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.UnifiedSU2Substrate`
- Milestone: `CB-008` (Pure SU(2)≅S³ living CLR, Skyrmion Tolman & slice)
- Track / Clearinghouse Tier: `Core` (Mode B trunk-intake candidate)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/UnifiedSU2Substrate.lean`, sha256 `45e8a4f6294d0ef6efe40cd9477a1095b5754cf3db768cb7bbacdc9287a46e9d`)
- Declarations: `26` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-008 Formal Companion: Alignment-Coupled 3D Cubic SU(2) Living Substrate,
Hopf/Coadjoint SU(2) -> S² Projection, Universal Conformal-Weight Skyrmion
Active-Mass & Equal-Energy K4 Falsification Identities, and Exact Log-Concavity
of the Smooth-CRN S³ Conditional Slice Density.

Compiled against pinned Foundation (`wt-foundation-rung31`, commit
`cd8487526ee0ac60e77533ac01219138a964fdd0`) with `-DwarningAsError=true`.

Scope disclosure: every theorem below is a formal algebraic, analytic, or
Lie-group identity explicitly stating the hypotheses it consumes. In particular,
the Hopf/coadjoint projection establishes geometric compatibility between SU(2)
and S², not dynamical single-field identification; and the continuum 1/2 active
fraction is explicitly conditional on Derrick equilibrium (E₂ - E₄ + 3 E₀ = 0).
-/
import Mathlib
import Foundation.Rung0_Substrate.CliffordMotherPrimitive
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.Core.UnifiedSU2Substrate

open Real intervalIntegral MeasureTheory Filter Topology
open Foundation.Bessel Foundation.Rung0 Foundation.Rung0.CliffordMotherPrimitive
open scoped Quaternion RealInnerProductSpace

/-! ## 1. Alignment-Coupled 3D Cubic SU(2) Living Substrate (`r = 6`) -/

/-- Alignment-coupled 3D cubic (`r = 6`) `SU(2)` CliffordCLR bond drift:
`su2CubicDrift η c K = η * (c * R_SU2 K - K / 3)`. -/
noncomputable def su2CubicDrift (η c K : ℝ) : ℝ :=
  η * (c * R_SU2 K - K / 3)

/-- Alignment-coupled 3D cubic `SU(2)` free-energy potential whose negative
derivative equals `su2CubicDrift η c K` for `K > 0`. -/
noncomputable def su2CubicPotential (η c K : ℝ) : ℝ :=
  η * (-(c / 2) * Real.log (In 1 (2 * K) / K) + K ^ 2 / 6)

/-- Reduced Weyl angular integral on `SU(2)` (`e^{2K cos θ} sin²θ` normalized
by `2 / π` so that `weylAngularSU2 0 = 1`). -/
noncomputable def weylAngularSU2 (K : ℝ) : ℝ :=
  (2 / π) * ∫ θ in (0 : ℝ)..π, Real.exp (2 * K * Real.cos θ) * Real.sin θ ^ 2

/-- **Reduced Weyl Angular Integral Identity (`K ≠ 0`):**
`(2/π) ∫₀^π e^{2K cos θ} sin²θ dθ = I₁(2K) / K`, directly from `In_one_poisson`. -/
theorem weylAngularSU2_eq_In1_div {K : ℝ} (hK : K ≠ 0) :
    weylAngularSU2 K = In 1 (2 * K) / K := by
  have hp := In_one_poisson (2 * K)
  unfold weylAngularSU2
  rw [hp]
  have hpi : (π : ℝ) ≠ 0 := pi_ne_zero
  field_simp [hK, hpi]

/-- **Continuous `K = 0` Value of the Reduced Weyl Angular Integral:**
`weylAngularSU2 0 = 1`. -/
theorem weylAngularSU2_zero : weylAngularSU2 0 = 1 := by
  unfold weylAngularSU2
  have hsimp : (∫ θ in (0 : ℝ)..π, Real.exp (2 * 0 * Real.cos θ) * Real.sin θ ^ 2)
      = ∫ θ in (0 : ℝ)..π, Real.sin θ ^ 2 := by
    refine intervalIntegral.integral_congr fun θ _ => ?_
    simp
  rw [hsimp]
  have hsin : ∫ θ in (0 : ℝ)..π, Real.sin θ ^ 2 = π / 2 := by
    have hderiv : ∀ θ ∈ Set.uIcc (0 : ℝ) π,
        HasDerivAt (fun y => y / 2 - Real.sin (2 * y) / 4) (Real.sin θ ^ 2) θ := by
      intro θ _
      have h1 : HasDerivAt (fun y : ℝ => y / 2) (1 / 2) θ :=
        (hasDerivAt_id θ).div_const 2
      have h2 : HasDerivAt (fun y : ℝ => Real.sin (2 * y) / 4)
          ((Real.cos (2 * θ) * 2) / 4) θ := by
        have hs : HasDerivAt (fun y : ℝ => Real.sin (2 * y)) (Real.cos (2 * θ) * 2) θ := by
          simpa only [mul_one, id_eq] using (((hasDerivAt_id θ).const_mul (2 : ℝ)).sin)
        exact hs.div_const 4
      have hsub := h1.sub h2
      convert hsub using 1
      rw [Real.cos_two_mul']
      have hcs := Real.sin_sq_add_cos_sq θ
      linarith
    have hint : IntervalIntegrable (fun θ => Real.sin θ ^ 2) volume 0 π :=
      (by fun_prop : Continuous fun θ => Real.sin θ ^ 2).intervalIntegrable _ _
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hint]
    have hs2pi : Real.sin (2 * π) = 0 := by simp
    simp [hs2pi]
  rw [hsin]
  have hpi : (π : ℝ) ≠ 0 := pi_ne_zero
  field_simp [hpi]

/-- **Exact Alignment Reduction (`c > 0`):** `su2CubicDrift η c K` equals
`cliffordCLR_SU2 (η * c) (1 / (6 * c)) K` (effective coordination `r_eff = 6 * c`). -/
theorem su2CubicDrift_eq_cliffordCLR_SU2 {η c K : ℝ} (hc : c ≠ 0) :
    su2CubicDrift η c K = cliffordCLR_SU2 (η * c) (1 / (6 * c)) K := by
  unfold su2CubicDrift cliffordCLR_SU2
  field_simp [hc]
  ring

/-- **Below-Threshold Collapse (`c ≤ 2/3`):** for `η > 0`, `c ≤ 2/3`, and any
`K > 0`, `su2CubicDrift η c K < 0` (covering both `c ≤ 0` and `0 < c ≤ 2/3`). -/
theorem su2CubicDrift_neg_of_le_two_thirds {η c K : ℝ}
    (hη : 0 < η) (hc : c ≤ 2 / 3) (hK : 0 < K) :
    su2CubicDrift η c K < 0 := by
  unfold su2CubicDrift
  have hRpos : 0 < R_SU2 K := R_SU2_pos hK
  have hRhalf : R_SU2 K < K / 2 := R_SU2_lt_half hK
  have hsub : c * R_SU2 K - K / 3 < 0 := by
    by_cases hc0 : c ≤ 0
    · have h1 : c * R_SU2 K ≤ 0 := mul_nonpos_of_nonpos_of_nonneg hc0 hRpos.le
      linarith
    · have hcpos : 0 < c := lt_of_not_ge hc0
      have h1 : c * R_SU2 K < c * (K / 2) := mul_lt_mul_of_pos_left hRhalf hcpos
      have h2 : c * (K / 2) ≤ (2 / 3) * (K / 2) := by nlinarith
      linarith
  exact mul_neg_of_pos_of_neg hη hsub

/-- **Exact Existence, Bracket, and Uniqueness for `c > 2/3` on 3D Cubic `SU(2)`:**
for `η > 0` and `2/3 < c`, there exists a unique `K > 0` solving `su2CubicDrift η c K = 0`,
and it satisfies `1 - 2 / (3 * c) < K < 3 * c`. -/
theorem su2CubicDrift_existsUnique_bracket {η c : ℝ} (hη : 0 < η) (hc : 2 / 3 < c) :
    ∃! K, 0 < K ∧ su2CubicDrift η c K = 0 ∧ (1 - 2 / (3 * c) < K ∧ K < 3 * c) := by
  have hcpos : 0 < c := by linarith
  have hηc : 0 < η * c := mul_pos hη hcpos
  have hr4 : 4 < 6 * c := by linarith
  obtain ⟨K₀, ⟨hK₀pos, hK₀clr, hlo, hhi⟩, huniq⟩ :=
    cliffordCLR_SU2_existsUnique_bracket (η := η * c) (r := 6 * c) hηc hr4
  have hlo' : 1 - 2 / (3 * c) < K₀ := by
    have heq : 1 - 4 / (6 * c) = 1 - 2 / (3 * c) := by field_simp [hcpos.ne']; ring
    linarith
  have hhi' : K₀ < 3 * c := by
    have heq : 6 * c / 2 = 3 * c := by ring
    linarith
  have hK₀drift : su2CubicDrift η c K₀ = 0 := by
    rw [su2CubicDrift_eq_cliffordCLR_SU2 hcpos.ne']
    exact hK₀clr
  refine ⟨K₀, ⟨hK₀pos, hK₀drift, hlo', hhi'⟩, ?_⟩
  rintro K₁ ⟨hK₁pos, hK₁drift, hlo₁, hhi₁⟩
  have hK₁clr : cliffordCLR_SU2 (η * c) (1 / (6 * c)) K₁ = 0 := by
    rw [← su2CubicDrift_eq_cliffordCLR_SU2 hcpos.ne']
    exact hK₁drift
  have hlo₁' : 1 - 4 / (6 * c) < K₁ := by
    have heq : 1 - 4 / (6 * c) = 1 - 2 / (3 * c) := by field_simp [hcpos.ne']; ring
    linarith
  have hhi₁' : K₁ < 6 * c / 2 := by linarith
  exact huniq K₁ ⟨hK₁pos, hK₁clr, hlo₁', hhi₁'⟩

/-- **Complete 3D Cubic `SU(2)` Alignment Equilibrium Equivalence:**
for `η > 0` and ANY `c : ℝ`, `(∃! K, 0 < K ∧ su2CubicDrift η c K = 0) ↔ 2 / 3 < c`. -/
theorem su2CubicDrift_existsUnique_iff {η c : ℝ} (hη : 0 < η) :
    (∃! K, 0 < K ∧ su2CubicDrift η c K = 0) ↔ 2 / 3 < c := by
  constructor
  · rintro ⟨K, ⟨hKpos, hKzero⟩, _⟩
    by_contra hle
    have hneg := su2CubicDrift_neg_of_le_two_thirds hη (not_lt.mp hle) hKpos
    linarith
  · intro hc
    have hcpos : 0 < c := by linarith
    have hηc : 0 < η * c := mul_pos hη hcpos
    have hrpos : 0 < 6 * c := by linarith
    have hiff := (cliffordCLR_SU2_existsUnique_iff (η := η * c) (r := 6 * c) hηc hrpos).mpr
      (by linarith : 4 < 6 * c)
    obtain ⟨K₀, ⟨hK₀pos, hK₀clr⟩, huniq⟩ := hiff
    refine ⟨K₀, ⟨hK₀pos, by rw [su2CubicDrift_eq_cliffordCLR_SU2 hcpos.ne']; exact hK₀clr⟩, ?_⟩
    rintro K₁ ⟨hK₁pos, hK₁drift⟩
    rw [su2CubicDrift_eq_cliffordCLR_SU2 hcpos.ne'] at hK₁drift
    exact huniq K₁ ⟨hK₁pos, hK₁drift⟩

/-- **Exact Alignment-Coupled Gradient Flow (`K > 0`):**
`su2CubicPotential η c` has derivative `-(su2CubicDrift η c K)` at every `K > 0`. -/
theorem su2CubicPotential_hasDerivAt (η c : ℝ) {K : ℝ} (hK : 0 < K) :
    HasDerivAt (su2CubicPotential η c) (-(su2CubicDrift η c K)) K := by
  have hg := cliffordCLR_SU2_is_gradient (η := 1) (r := 6) hK
  have hquad6 : HasDerivAt (fun k : ℝ => k ^ 2 / 6) (K / 3) K := by
    have hp : HasDerivAt (fun k : ℝ => k ^ 2) (2 * K) K := by simpa using hasDerivAt_pow 2 K
    convert hp.div_const 6 using 1
    ring
  have hlog : HasDerivAt (fun k : ℝ => -(1 / 2 : ℝ) * Real.log (In 1 (2 * k) / k))
      (-R_SU2 K) K := by
    have hsub := hg.sub hquad6
    have hfun : (su2CharacterPotential 1 6 - fun k : ℝ => k ^ 2 / 6)
        = (fun k : ℝ => -(1 / 2 : ℝ) * Real.log (In 1 (2 * k) / k)) := by
      funext k
      change su2CharacterPotential 1 6 k - k ^ 2 / 6 = _
      unfold su2CharacterPotential
      ring
    rw [hfun] at hsub
    convert hsub using 1
    unfold cliffordCLR_SU2
    ring
  have hlogc : HasDerivAt (fun k : ℝ => -(c / 2 : ℝ) * Real.log (In 1 (2 * k) / k))
      (-(c * R_SU2 K)) K := by
    have hm := hlog.const_mul c
    have hfun : (fun k : ℝ => c * (-(1 / 2 : ℝ) * Real.log (In 1 (2 * k) / k)))
        = (fun k : ℝ => -(c / 2 : ℝ) * Real.log (In 1 (2 * k) / k)) := by
      funext k; ring
    rw [hfun] at hm
    convert hm using 1
    ring
  have htot := (hlogc.add hquad6).const_mul η
  convert htot using 1
  unfold su2CubicDrift
  ring

/-! ## 2. Exact Hopf / Coadjoint `SU(2) -> S²` Projection (Geometric Compatibility) -/

/-- Imaginary unit quaternion `i ∈ ℍ`. -/
def quatI : ℍ := ⟨0, 1, 0, 0⟩

/-- Right `U(1)` fiber phase `e^{i α} = cos α + i sin α ∈ ℍ`. -/
noncomputable def u1Phase (α : ℝ) : ℍ := ⟨Real.cos α, Real.sin α, 0, 0⟩

/-- Hopf / coadjoint projection `q ↦ q · i · q̄` from quaternions into pure-imaginary
quaternions (mapping `S³ ≅ SU(2)` onto `S² = SU(2)/U(1)`). -/
noncomputable def hopfCoadjoint (q : ℍ) : ℍ := q * quatI * star q

/-- The image of `hopfCoadjoint` is always pure imaginary (`re = 0`). -/
theorem hopfCoadjoint_re_zero (q : ℍ) : (hopfCoadjoint q).re = 0 := by
  unfold hopfCoadjoint quatI
  simp [Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]
  ring

/-- `normSq (hopfCoadjoint q) = (normSq q)²` identically on `ℍ`. -/
theorem hopfCoadjoint_normSq (q : ℍ) :
    Quaternion.normSq (hopfCoadjoint q) = Quaternion.normSq q ^ 2 := by
  unfold hopfCoadjoint quatI
  rw [map_mul, map_mul, Quaternion.normSq_star]
  have hi : Quaternion.normSq (⟨0, 1, 0, 0⟩ : ℍ) = 1 := by
    simp [Quaternion.normSq]
  rw [hi, mul_one, sq]

/-- A unit quaternion (`normSq q = 1`, hence in `SU(2)`) maps to a unit pure-imaginary
quaternion (`normSq = 1`, `re = 0`), i.e., a point on `S²`. -/
theorem hopfCoadjoint_unit {q : ℍ} (hq : Quaternion.normSq q = 1) :
    Quaternion.normSq (hopfCoadjoint q) = 1 ∧ (hopfCoadjoint q).re = 0 :=
  ⟨by rw [hopfCoadjoint_normSq, hq, one_pow], hopfCoadjoint_re_zero q⟩

/-- **Exact Right-`U(1)` Fiber Invariance:** `hopfCoadjoint (q · e^{iα}) = hopfCoadjoint q`. -/
theorem hopfCoadjoint_u1_invariant (q : ℍ) (α : ℝ) :
    hopfCoadjoint (q * u1Phase α) = hopfCoadjoint q := by
  have hmid : u1Phase α * quatI * star (u1Phase α) = quatI := by
    unfold u1Phase quatI
    have hcs : Real.cos α ^ 2 + Real.sin α ^ 2 = 1 := Real.cos_sq_add_sin_sq α
    ext <;>
      simp [Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul] <;>
      nlinarith [hcs]
  unfold hopfCoadjoint
  rw [star_mul]
  calc
    q * u1Phase α * quatI * (star (u1Phase α) * star q)
        = q * (u1Phase α * quatI * star (u1Phase α)) * star q := by simp only [mul_assoc]
    _ = q * quatI * star q := by rw [hmid]

/-- **Left-`SU(2)` Equivariance:** `hopfCoadjoint (u · q) = u · hopfCoadjoint q · ū`. -/
theorem hopfCoadjoint_left_conj (u q : ℍ) :
    hopfCoadjoint (u * q) = u * hopfCoadjoint q * star u := by
  unfold hopfCoadjoint
  rw [star_mul]
  simp only [mul_assoc]

/-- Left multiplication by a unit quaternion acts as an `SO(3)` isometry on the
Hopf / coadjoint `S²` image (`⟪hopf(u·p), hopf(u·q)⟫ = ⟪hopf(p), hopf(q)⟫`). -/
theorem hopfCoadjoint_inner_left_invariant {u : ℍ} (hu : Quaternion.normSq u = 1) (p q : ℍ) :
    ⟪hopfCoadjoint (u * p), hopfCoadjoint (u * q)⟫ = ⟪hopfCoadjoint p, hopfCoadjoint q⟫ := by
  rw [hopfCoadjoint_left_conj, hopfCoadjoint_left_conj]
  have hnorm : u.re ^ 2 + u.imI ^ 2 + u.imJ ^ 2 + u.imK ^ 2 = 1 := by
    simpa [Quaternion.normSq, sq] using hu
  rw [Quaternion.inner_def, Quaternion.inner_def]
  set a := hopfCoadjoint p
  set b := hopfCoadjoint q
  have hre : ((u * a * star u) * star (u * b * star u)).re = (a * star b).re := by
    have hmul : (u * a * star u) * star (u * b * star u)
        = u * (a * ((star u * u) * star b)) * star u := by
      simp only [star_mul, star_star, mul_assoc]
    have hsu : star u * u = 1 := by
      ext
      · simp [Quaternion.re_mul]; linarith [hnorm]
      · simp [Quaternion.imI_mul]; ring
      · simp [Quaternion.imJ_mul]; ring
      · simp [Quaternion.imK_mul]; ring
    rw [hmul, hsu, one_mul]
    have hcyc : ∀ w : ℍ, (u * w * star u).re = w.re * (u.re ^ 2 + u.imI ^ 2 + u.imJ ^ 2 + u.imK ^ 2) := by
      intro w
      simp [Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]
      ring
    rw [hcyc, hnorm, mul_one]
  simpa [Quaternion.re_mul, Quaternion.re_star, Quaternion.imI_star, Quaternion.imJ_star,
    Quaternion.imK_star] using hre

/-! ## 3. Universal Conformal-Weight Skyrmion Active-Mass & Equal-Energy `H_K4` Control -/

/-- General conformal-weight Skyrmion energy under uniform bond scaling `s > 0`:
`H_α(s) = s^{1-α} E₂ + s^α E₄ + s^{2-3α} E₀`. -/
noncomputable def skyrmionConfEnergy (α E2 E4 E0 s : ℝ) : ℝ :=
  s ^ (1 - α) * E2 + s ^ α * E4 + s ^ (2 - 3 * α) * E0

/-- Exact active-gravitational logarithmic derivative `s ∂H_α/∂s |_{s=1}`. -/
def skyrmionActive (α E2 E4 E0 : ℝ) : ℝ :=
  (1 - α) * E2 + α * E4 + (2 - 3 * α) * E0

/-- Exact derivative of `skyrmionConfEnergy α E2 E4 E0` at `s = 1`. -/
theorem hasDerivAt_skyrmionConfEnergy_one (α E2 E4 E0 : ℝ) :
    HasDerivAt (skyrmionConfEnergy α E2 E4 E0) (skyrmionActive α E2 E4 E0) 1 := by
  have h1 : HasDerivAt (fun s : ℝ => s ^ (1 - α) * E2) ((1 - α) * E2) 1 := by
    have hr := (Real.hasDerivAt_rpow_const (p := 1 - α) (x := (1 : ℝ)) (Or.inl one_ne_zero)).mul_const E2
    simpa using hr
  have h2 : HasDerivAt (fun s : ℝ => s ^ α * E4) (α * E4) 1 := by
    have hr := (Real.hasDerivAt_rpow_const (p := α) (x := (1 : ℝ)) (Or.inl one_ne_zero)).mul_const E4
    simpa using hr
  have h3 : HasDerivAt (fun s : ℝ => s ^ (2 - 3 * α) * E0) ((2 - 3 * α) * E0) 1 := by
    have hr := (Real.hasDerivAt_rpow_const (p := 2 - 3 * α) (x := (1 : ℝ)) (Or.inl one_ne_zero)).mul_const E0
    simpa using hr
  unfold skyrmionConfEnergy skyrmionActive
  exact (h1.add h2).add h3

/-- **Master Decomposition Identity:** for EVERY `α, E₂, E₄, E₀ : ℝ`,
`skyrmionActive α E₂ E₄ E₀ = (1/2) (E₂ + E₄ + E₀) + (1/2 - α) (E₂ - E₄ + 3 E₀)`. -/
theorem skyrmionActive_master_decomp (α E2 E4 E0 : ℝ) :
    skyrmionActive α E2 E4 E0 =
      (1 / 2 : ℝ) * (E2 + E4 + E0) + (1 / 2 - α) * (E2 - E4 + 3 * E0) := by
  unfold skyrmionActive
  ring

/-- **Universal Conformal-Weight Skyrmion Active-Mass Theorem:**
conditional on Derrick equilibrium `E₂ - E₄ + 3 E₀ = 0` and nonzero total energy
`E₂ + E₄ + E₀ ≠ 0`, the active-to-total gravitational ratio equals exact `1/2`
identically for ALL conformal weights `α : ℝ` and ALL pion-mass energies `E₀ : ℝ`. -/
theorem skyrmionActive_half_at_derrick {α E2 E4 E0 : ℝ}
    (hvir : E2 - E4 + 3 * E0 = 0) (htot : E2 + E4 + E0 ≠ 0) :
    skyrmionActive α E2 E4 E0 / (E2 + E4 + E0) = 1 / 2 := by
  rw [skyrmionActive_master_decomp, hvir, mul_zero, add_zero]
  field_simp [htot]

/-- **Exact `2 : 1` Tolman-Whittaker Radiation-vs-Skyrmion Split:**
at Derrick equilibrium (`E₂ - E₄ + 3 E₀ = 0`, `E_tot > 0`), the normalized active
mass of pure radiation (`α = 0, E₄ = 0, E₀ = 0, E_rad > 0`) divided by that of the
Skyrmion equals exact `2` for ALL `α : ℝ` and ALL `E₀ : ℝ`. -/
theorem tolman_radiation_over_skyrmion_eq_two {α E_rad E2 E4 E0 : ℝ}
    (hrad : E_rad ≠ 0) (hvir : E2 - E4 + 3 * E0 = 0) (htot : E2 + E4 + E0 ≠ 0) :
    (skyrmionActive 0 E_rad 0 0 / E_rad) /
      (skyrmionActive α E2 E4 E0 / (E2 + E4 + E0)) = 2 := by
  rw [skyrmionActive_half_at_derrick hvir htot]
  unfold skyrmionActive
  field_simp [hrad]
  ring

/-- **Exact Finite-Lattice Sum Rule (`act₀ + act₁ = 1`):** for `E_tot = E₂ + E₄ + E₀ ≠ 0`,
the canonical (`α = 0`) and dual (`α = 1`) active fractions always sum to `1`. -/
theorem finite_lattice_act_sum {E2 E4 E0 : ℝ} (htot : E2 + E4 + E0 ≠ 0) :
    skyrmionActive 0 E2 E4 E0 / (E2 + E4 + E0) +
      skyrmionActive 1 E2 E4 E0 / (E2 + E4 + E0) = 1 := by
  unfold skyrmionActive
  field_simp [htot]
  ring

/-- **Exact Finite-Lattice Virial Offset (`act₀ - act₁ = vir_res`):** for `E_tot ≠ 0`,
the difference `act₀ - act₁` equals the normalized Derrick virial residual. -/
theorem finite_lattice_act_diff {E2 E4 E0 : ℝ} (htot : E2 + E4 + E0 ≠ 0) :
    skyrmionActive 0 E2 E4 E0 / (E2 + E4 + E0) -
      skyrmionActive 1 E2 E4 E0 / (E2 + E4 + E0) = (E2 - E4 + 3 * E0) / (E2 + E4 + E0) := by
  unfold skyrmionActive
  field_simp [htot]
  ring

/-- Equal-energy `K`-coupled Skyrme-4 falsification control:
`H_K4(s) = H₀(s) + (s - 1) E₄ = s E₂ + s E₄ + s² E₀`. -/
noncomputable def skyrmionK4Energy (E2 E4 E0 s : ℝ) : ℝ :=
  skyrmionConfEnergy 0 E2 E4 E0 s + (s - 1) * E4

/-- `H_K4(1) = H₀(1) = E₂ + E₄ + E₀` (exact equal total energy at the reference point). -/
theorem skyrmionK4_equal_energy_at_one (E2 E4 E0 : ℝ) :
    skyrmionK4Energy E2 E4 E0 1 = skyrmionConfEnergy 0 E2 E4 E0 1 ∧
      skyrmionK4Energy E2 E4 E0 1 = E2 + E4 + E0 := by
  unfold skyrmionK4Energy skyrmionConfEnergy
  simp

/-- Exact active derivative of `H_K4` at `s = 1`: `E₂ + E₄ + 2 E₀`. -/
theorem hasDerivAt_skyrmionK4Energy_one (E2 E4 E0 : ℝ) :
    HasDerivAt (skyrmionK4Energy E2 E4 E0) (E2 + E4 + 2 * E0) 1 := by
  have h0 := hasDerivAt_skyrmionConfEnergy_one 0 E2 E4 E0
  have h4 : HasDerivAt (fun s : ℝ => (s - 1) * E4) E4 1 := by
    simpa using ((hasDerivAt_id (1 : ℝ)).sub_const 1).mul_const E4
  unfold skyrmionK4Energy
  convert h0.add h4 using 1
  unfold skyrmionActive
  ring

/-- **Equal-Energy `H_K4` Falsification Bound:** for `E₀ ≥ 0` and `E_tot = E₂ + E₄ + E₀ > 0`,
the `H_K4` control has active-to-total fraction `1 + E₀ / E_tot ≥ 1` (breaking the
`1/2` Skyrmion split and forcing `rad / K4 ≤ 1`). -/
theorem skyrmionK4_active_ratio_ge_one {E2 E4 E0 : ℝ}
    (hE0 : 0 ≤ E0) (htot : 0 < E2 + E4 + E0) :
    (E2 + E4 + 2 * E0) / (E2 + E4 + E0) = 1 + E0 / (E2 + E4 + E0) ∧
      1 ≤ (E2 + E4 + 2 * E0) / (E2 + E4 + E0) := by
  have hne : E2 + E4 + E0 ≠ 0 := htot.ne'
  have heq : (E2 + E4 + 2 * E0) / (E2 + E4 + E0) = 1 + E0 / (E2 + E4 + E0) := by
    field_simp [hne]
    ring
  refine ⟨heq, ?_⟩
  rw [heq]
  have hnn : 0 ≤ E0 / (E2 + E4 + E0) := div_nonneg hE0 htot.le
  linarith

/-! ## 4. Exact Log-Concavity & Stable Mode of the Smooth-CRN `S³` Slice Density -/

/-- Log-density `f(w) = a w + (1/2) log(1 - w²)` of the exact `S³` conditional
polar marginal `p(w) ∝ e^{a w} √(1 - w²)` on `(-1, 1)`. -/
noncomputable def sliceLogDensity (a w : ℝ) : ℝ :=
  a * w + (1 / 2 : ℝ) * Real.log (1 - w ^ 2)

/-- Cancellation-free unique mode `w_* = 2a / (1 + √(1 + 4a²))` of `sliceLogDensity a`. -/
noncomputable def sliceMode (a : ℝ) : ℝ :=
  2 * a / (1 + Real.sqrt (1 + 4 * a ^ 2))

/-- The mode `sliceMode a` lies strictly inside `(-1, 1)` for every `a : ℝ`. -/
theorem sliceMode_mem_Ioo (a : ℝ) : -1 < sliceMode a ∧ sliceMode a < 1 := by
  unfold sliceMode
  have hrad : 0 ≤ 1 + 4 * a ^ 2 := by positivity
  have hsq : (2 * |a|) ^ 2 < (1 + Real.sqrt (1 + 4 * a ^ 2)) ^ 2 := by
    have hsqrt_nonneg : 0 ≤ Real.sqrt (1 + 4 * a ^ 2) := Real.sqrt_nonneg _
    have hsq_eq : Real.sqrt (1 + 4 * a ^ 2) ^ 2 = 1 + 4 * a ^ 2 := Real.sq_sqrt hrad
    nlinarith [sq_abs a]
  have hden : 0 < 1 + Real.sqrt (1 + 4 * a ^ 2) := by
    linarith [Real.sqrt_nonneg (1 + 4 * a ^ 2)]
  have habs : 2 * |a| < 1 + Real.sqrt (1 + 4 * a ^ 2) := by
    nlinarith [abs_nonneg a]
  have hle1 : 2 * a < 1 + Real.sqrt (1 + 4 * a ^ 2) := by
    linarith [le_abs_self a]
  have hge1 : -(1 + Real.sqrt (1 + 4 * a ^ 2)) < 2 * a := by
    linarith [neg_abs_le a]
  constructor
  · rw [lt_div_iff₀ hden]; linarith
  · rw [div_lt_iff₀ hden]; linarith

/-- First derivative of `sliceLogDensity a` on `(-1, 1)`: `f'(w) = a - w / (1 - w²)`. -/
theorem hasDerivAt_sliceLogDensity (a : ℝ) {w : ℝ} (hw1 : -1 < w) (hw2 : w < 1) :
    HasDerivAt (sliceLogDensity a) (a - w / (1 - w ^ 2)) w := by
  have hdpos : 0 < 1 - w ^ 2 := by nlinarith
  have h1 : HasDerivAt (fun x : ℝ => a * x) a w := by
    simpa using (hasDerivAt_id w).const_mul a
  have h2 : HasDerivAt (fun x : ℝ => 1 - x ^ 2) (-2 * w) w := by
    have hp : HasDerivAt (fun x : ℝ => x ^ 2) (2 * w) w := by simpa using hasDerivAt_pow 2 w
    convert (hasDerivAt_const w (1 : ℝ)).sub hp using 1
    ring
  have h3 : HasDerivAt (fun x : ℝ => (1 / 2 : ℝ) * Real.log (1 - x ^ 2))
      (-(w / (1 - w ^ 2))) w := by
    have hl := (h2.log hdpos.ne').const_mul (1 / 2 : ℝ)
    convert hl using 1
    field_simp [hdpos.ne']
  unfold sliceLogDensity
  convert h1.add h3 using 1

/-- **Strict Log-Concavity of the `S³` Slice Density:** on `(-1, 1)`,
`f''(w) = -(1 + w²) / (1 - w²)² < 0`. -/
theorem hasDerivAt_sliceLogDensity_deriv_neg (a : ℝ) {w : ℝ} (hw1 : -1 < w) (hw2 : w < 1) :
    HasDerivAt (fun x : ℝ => a - x / (1 - x ^ 2)) (-(1 + w ^ 2) / (1 - w ^ 2) ^ 2) w ∧
      -(1 + w ^ 2) / (1 - w ^ 2) ^ 2 < 0 := by
  have hdpos : 0 < 1 - w ^ 2 := by nlinarith
  have hnum : HasDerivAt (fun x : ℝ => x) 1 w := hasDerivAt_id w
  have hden : HasDerivAt (fun x : ℝ => 1 - x ^ 2) (-2 * w) w := by
    have hp : HasDerivAt (fun x : ℝ => x ^ 2) (2 * w) w := by simpa using hasDerivAt_pow 2 w
    convert (hasDerivAt_const w (1 : ℝ)).sub hp using 1
    ring
  have hq := (hasDerivAt_const w a).sub (hnum.div hden hdpos.ne')
  constructor
  · convert hq using 1
    field_simp [hdpos.ne']
    ring
  · exact div_neg_of_neg_of_pos (by nlinarith) (pow_pos hdpos 2)

/-- **Exact Stationarity of the Cancellation-Free Mode:**
`f'(sliceMode a) = 0` identically for every `a : ℝ`. -/
theorem sliceMode_is_stationary (a : ℝ) :
    a - sliceMode a / (1 - (sliceMode a) ^ 2) = 0 := by
  have hm := sliceMode_mem_Ioo a
  have hdpos : 0 < 1 - (sliceMode a) ^ 2 := by nlinarith
  set s := Real.sqrt (1 + 4 * a ^ 2) with hs_def
  have hrad : 0 ≤ 1 + 4 * a ^ 2 := by positivity
  have hs_sq : s ^ 2 = 1 + 4 * a ^ 2 := Real.sq_sqrt hrad
  have hden : 1 + s ≠ 0 := by linarith [Real.sqrt_nonneg (1 + 4 * a ^ 2)]
  have hmode : sliceMode a = 2 * a / (1 + s) := rfl
  rw [hmode] at hdpos ⊢
  have h1m : 1 - (2 * a / (1 + s)) ^ 2 = 2 / (1 + s) := by
    field_simp [hden]
    nlinarith [hs_sq]
  rw [h1m]
  field_simp [hden]
  ring

/-! ## 5. Axiom Audit Printout -/

#print axioms weylAngularSU2_eq_In1_div
#print axioms weylAngularSU2_zero
#print axioms su2CubicDrift_eq_cliffordCLR_SU2
#print axioms su2CubicDrift_neg_of_le_two_thirds
#print axioms su2CubicDrift_existsUnique_bracket
#print axioms su2CubicDrift_existsUnique_iff
#print axioms su2CubicPotential_hasDerivAt
#print axioms hopfCoadjoint_re_zero
#print axioms hopfCoadjoint_normSq
#print axioms hopfCoadjoint_unit
#print axioms hopfCoadjoint_u1_invariant
#print axioms hopfCoadjoint_left_conj
#print axioms hopfCoadjoint_inner_left_invariant
#print axioms hasDerivAt_skyrmionConfEnergy_one
#print axioms skyrmionActive_master_decomp
#print axioms skyrmionActive_half_at_derrick
#print axioms tolman_radiation_over_skyrmion_eq_two
#print axioms finite_lattice_act_sum
#print axioms finite_lattice_act_diff
#print axioms skyrmionK4_equal_energy_at_one
#print axioms hasDerivAt_skyrmionK4Energy_one
#print axioms skyrmionK4_active_ratio_ge_one
#print axioms sliceMode_mem_Ioo
#print axioms hasDerivAt_sliceLogDensity
#print axioms hasDerivAt_sliceLogDensity_deriv_neg
#print axioms sliceMode_is_stationary


/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_weylAngularSU2_eq_In1_div : NodeMeta :=
  { decl := ``weylAngularSU2_eq_In1_div,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["IMPORTED: Foundation.Rung0_Substrate.CliffordMotherPrimitive; SCOPE: exact 3D SU(2) Weyl angular integral I_1(2K)/K (distinct from order parameter R_SU2 = I_2(2K)/I_1(2K))", "PROVENANCE: lock-introduced (CB-008, sha256=45e8a4f6294d0ef6)"],
    title := "CB-008 [lock-introduced] — SU(2)≅S^3 Weyl angular integral equals I_1(2K)/K for K ≠ 0",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/UnifiedSU2Substrate.lean" }

def node_su2CubicDrift_eq_cliffordCLR_SU2 : NodeMeta :=
  { decl := ``su2CubicDrift_eq_cliffordCLR_SU2,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["IMPORTED: CliffordMotherPrimitive; SCOPE: bridges CB-008 cubic SU(2) drift to CliffordMotherPrimitive", "PROVENANCE: lock-introduced (CB-008, sha256=45e8a4f6294d0ef6)"],
    title := "CB-008 [lock-introduced] — 3D cubic SU(2) living drift equals CliffordCLR_SU2",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/UnifiedSU2Substrate.lean" }

def node_su2CubicDrift_existsUnique_iff : NodeMeta :=
  { decl := ``su2CubicDrift_existsUnique_iff,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["IMPORTED: CliffordMotherPrimitive; SCOPE: exact supercriticality threshold c > 2/3", "PROVENANCE: lock-introduced (CB-008, sha256=45e8a4f6294d0ef6)"],
    title := "CB-008 [lock-introduced] — Existence & uniqueness threshold for 3D cubic SU(2) CLR equilibrium",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/UnifiedSU2Substrate.lean" }

def node_hopfCoadjoint_u1_invariant : NodeMeta :=
  { decl := ``hopfCoadjoint_u1_invariant,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: unit quaternion Hopf map; SCOPE: exact Lie-group geometry", "PROVENANCE: lock-introduced (CB-008, sha256=45e8a4f6294d0ef6)"],
    title := "CB-008 [lock-introduced] — Hopf coadjoint projection S^3 -> S^2 is U(1)-gauge invariant",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/UnifiedSU2Substrate.lean" }

def node_tolman_radiation_over_skyrmion_eq_two : NodeMeta :=
  { decl := ``tolman_radiation_over_skyrmion_eq_two,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: 3D Skyrmion Derrick balance E_2 - E_4 + 3 E_0 = 0; SCOPE: CB-008 active Tolman identity", "PROVENANCE: lock-introduced (CB-008, sha256=45e8a4f6294d0ef6)"],
    title := "CB-008 [lock-introduced] — Derrick balance E_2 - E_4 + 3 E_0 = 0 gives exact 2:1 radiation-over-Skyrmion active ratio",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/UnifiedSU2Substrate.lean" }

def node_skyrmionK4_active_ratio_ge_one : NodeMeta :=
  { decl := ``skyrmionK4_active_ratio_ge_one,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: CB-008 equal-energy falsification control; SCOPE: discriminates genuine Derrick scaling", "PROVENANCE: lock-introduced (CB-008, sha256=45e8a4f6294d0ef6)"],
    title := "CB-008 [lock-introduced] — Stiffness-coupled H_K4 control satisfies active ratio >= 1",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/UnifiedSU2Substrate.lean" }

def node_hasDerivAt_sliceLogDensity_deriv_neg : NodeMeta :=
  { decl := ``hasDerivAt_sliceLogDensity_deriv_neg,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: exact S^3 slice-sampler target density; SCOPE: unimodality & bracket validity", "PROVENANCE: lock-introduced (CB-008, sha256=45e8a4f6294d0ef6)"],
    title := "CB-008 [lock-introduced] — Strict log-concavity of smooth-CRN S^3 slice density",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/UnifiedSU2Substrate.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.Core.UnifiedSU2Substrate
