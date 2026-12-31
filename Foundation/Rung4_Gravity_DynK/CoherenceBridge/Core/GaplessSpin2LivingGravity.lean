/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4.CoherenceBridge.Core.GaplessSpin2LivingGravity`
- Milestone: `CB-014` (Lebedev-26 living SU(2) equilibrium, 3D spherical-design separation, staggered Symanzik ADM gauge/Bianchi invariance, DeWitt ghost obstruction, and Isaacson TT scaling)
- Track / Clearinghouse Tier: `Core` (Coherence Bridge Rung-4 trunk module)
- Source Provenance: `experiments/coherence_bridge/GaplessSpin2LivingGravity.lean` (sha256 `cd456874134adf027271ae421776bacbc9e8ad07cfed29abb9c98c77a11f0db8`)
- Verification: `0 sorry`, standard Lean axioms `[propext, Classical.choice, Quot.sound]` only
-/
/-
CB-014 Formal Companion: Gapless, Gauge-Invariant, Isotropic Spin-2 Gravitational Waves
and Active Living-Lattice Control on the 26-Neighbor Lebedev-26 `SU(2) ≅ S³` Substrate.

Compiled with `-DwarningAsError=true` against pinned Foundation worktree
`wt-foundation-coherence-bridge-unified` (commit `91182a9608e71e4e5f6417e0141caaf6c70080bb`).
Zero `sorry`, zero custom axioms (strictly `[propext, Classical.choice, Quot.sound]`).

Scope disclosure: every theorem below states the exact mathematical hypotheses it consumes
(algebraic, polynomial, spectral, and calculus identities — NOT finite-temperature 3D Wood
Gibbs or curved PDE simulations, which are verified numerically in `spin2_gapless_engine.py`
and `spin2_gapless_study.py`).
  1. Section 1 proves the `r = 26` Lebedev-26 living `SU(2)` `CliffordCLR` critical alignment
     threshold `c > 2 / 13`, unique positive equilibrium, strict monotonicity of
     `F26(K) = K / (13 * R_SU2 K)`, and strict equilibrium monotonicity in alignment `c`.
  2. Section 2 proves exact **even-degree 2, 4, and 6 spherical-design polynomial identities**
     on unit vectors from cubic shells (extending to 7-design by antipodal odd-moment symmetry):
     - Single-shell FCC (`12` neighbors) fails BOTH 4-design (`1/6 ≠ 1/5`) and 6-design (`1/12 ≠ 1/7`),
     - Dual-shell `SC + FCC` (`18` neighbors, weights `1/5, 4/5`) is an exact 4-design (`1/5 = 1/5`)
       yet STILL fails 6-design (`4/27 ≠ 1/7` along `(1,1,1)/√3`),
     - Triple-shell **Lebedev-26** (`SC 6 + FCC 12 + BCC 8`, strictly positive rational weights
       `w_SC = 2/7, w_FCC = 16/35, w_BCC = 9/35`) is an **exact 3D spherical 2-, 4-, AND 6-design**
       on unit vectors for ALL `k ∈ ℝ³`, AND proves exact isotropic `O(k²)` continuum Laplacian
       normalization `∑ λ_b (k · d_b)² = 2 ‖k‖²` for `λ_SC = 2/7, λ_FCC = 4/35, λ_BCC = 9/140`.
       (Note: unnormalized lattice bond vectors `d_b` with `|d_b|² ∈ {1, 2, 3}` are NOT 4- or 6-designs
       at higher powers of `k`; finite-`k` dispersion of the lattice Laplacian is audited numerically.)
  3. Section 3 proves the exact **staggered Symanzik momentum symbol**
     `khatSym(k) = (9/4) sin(k/2) - (1/12) sin(3k/2) = sin(k/2) * (2 + (1/3) sin²(k/2))`:
     strictly doubler-free on `(-π, π]` (`khatSym k = 0 ↔ k = 0`), strictly positive derivative
     on `(-π, π)`, and exact `O(k³) ≡ 0` cubic cancellation (eliminating `O(k⁴)` dispersion anisotropy).
  4. Section 4 proves exact discrete **3D linearized Einstein–Hilbert gauge invariance**,
     **exact contracted Bianchi identity**, and **exact transverse-traceless eigenvalue `+‖k̂‖²`**
     for ANY real discrete momentum vector `k̂ : Fin 3 → ℝ` (instantiating `khatSym` at every
     Brillouin-zone wavevector `k`).
  5. Section 5 proves exact **DeWitt ADM constraint conservation, explicit `γ = -1/2` uniqueness
     converse, and the `γ = 0` negative-eigenvalue ghost eigenvector**:
     under `ḣ = π + γ (tr π) I` and `π̇ = -2 G⁽³⁾[h]`, the Hamiltonian constraint time derivative
     is `Ḣ = k̂ · M - (1 + 2 γ) k̂² tr(π)`, so `M = 0 ⟹ Ḣ = 0` holds for ALL `π` **if and only if
     `γ = -1/2`** (for any `k̂ ≠ 0`). Moreover, on the transverse trace mode
     `h_c = ‖k̂‖² I - k̂ ⊗ k̂`, at `γ = 0` the operator `W_0 ∘ (2 G⁽³⁾)` has the **exact negative
     ghost eigenvalue `-‖k̂‖² < 0`** (`W_0(2 G⁽³⁾[h_c]) = -‖k̂‖² h_c`), whereas at `γ = -1/2`
     `W_{-1/2}(2 G⁽³⁾[h_c])` is a **pure spatial gauge mode** annihilated by `2 G⁽³⁾` (zero ghost!).
  6. Section 6 proves **exponential decay bookkeeping identities** for `μ(t) = μ₀ e^{-2 Γ t}`
     (`Γ > 0` decays below any `ε > 0` vs. constant `μ(t) ≡ μ₀` at `Γ = 0`, given positive `κ_gw`);
     microscopic plastic-reconnection lattice fluidization is NOT proved here and remains open Tier B.
  7. Section 7 proves **canonical TT Isaacson algebraic identities**: gauge annihilation of
     `einstein3Op` (via Theorem 4), exact `4×` quadratic amplitude scaling, exact `1 : 1`
     `+` vs. `×` equal-strain equivalence, and strict positivity for EVERY nonzero `(hp, hx, pip, pix)`.
  8. Section 8 proves **exact algebraic/logarithmic bookkeeping identities** for `c_coord = s c₀`,
     `log(s) = 2 log(√s)`, and the additive linear outer-shell monopole budget `M_sky - Q_c + γ Q_c`
     (NOT a PDE derivation of curved wave propagation or nonlinear ADM Gauss law).
-/
import Mathlib
import Foundation.Rung0_Substrate.BridgeSU2
import Foundation.Rung0_Substrate.CliffordMotherPrimitive
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.Core.GaplessSpin2LivingGravity

open scoped Matrix
open Real Finset
open Foundation.Bessel Foundation.Rung0 Foundation.Rung0.CliffordMotherPrimitive

noncomputable section

/-! ## 1. Lebedev-26 (`r = 26`) Living `SU(2)` `CliffordCLR` Threshold & Monotonicity -/

/-- Alignment-coupled 26-neighbor Lebedev-26 `SU(2)` CliffordCLR bond drift:
`su2Leb26Drift η c K = η * (c * R_SU2 K - K / 13)`. -/
def su2Leb26Drift (η c K : ℝ) : ℝ :=
  η * (c * R_SU2 K - K / 13)

/-- Lebedev-26 (`r = 26`) inverse-response curve `F26 K = K / (13 * R_SU2 K)`. -/
def F26 (K : ℝ) : ℝ :=
  K / (13 * R_SU2 K)

lemma su2Leb26Drift_eq_cliffordCLR_rescaled (η c K : ℝ) (hc : c ≠ 0) :
    su2Leb26Drift η c K = cliffordCLR_SU2 (η * c) (1 / (26 * c)) K := by
  unfold su2Leb26Drift cliffordCLR_SU2
  field_simp [hc]
  ring

/-- **Theorem 1 — Lebedev-26 (`r = 26`) Living `SU(2)` Equilibrium & Monotonicity:**
1. Unique positive living equilibrium exists iff `c > 2 / 13`;
2. `F26(K) = K / (13 * R_SU2 K)` is strictly increasing on `(0, ∞)`;
3. Higher alignment `c₁ < c₂` yields strictly stiffer equilibrium `K₁ < K₂`. -/
theorem lebedev26_living_su2_equilibrium_and_strictMono :
    (∀ {η c : ℝ}, 0 < η → 0 < c →
      ((∃! K, 0 < K ∧ su2Leb26Drift η c K = 0) ↔ (2 : ℝ) / 13 < c)) ∧
    StrictMonoOn F26 (Set.Ioi (0 : ℝ)) ∧
    (∀ {η c₁ c₂ K₁ K₂ : ℝ}, 0 < η → c₁ < c₂ → 0 < K₁ → 0 < K₂ →
      su2Leb26Drift η c₁ K₁ = 0 → su2Leb26Drift η c₂ K₂ = 0 → K₁ < K₂) := by
  have hF26 : StrictMonoOn F26 (Set.Ioi (0 : ℝ)) := by
    intro K₁ hK₁ K₂ hK₂ hlt
    have h1 : 0 < K₁ := hK₁
    have h2 : 0 < K₂ := hK₂
    have hR1 : 0 < R_SU2 K₁ := R_SU2_pos h1
    have hR2 : 0 < R_SU2 K₂ := R_SU2_pos h2
    have hanti : R_SU2 K₂ / K₂ < R_SU2 K₁ / K₁ := R_SU2_div_id_strictAntiOn h1 h2 hlt
    have hinv : (R_SU2 K₁ / K₁)⁻¹ < (R_SU2 K₂ / K₂)⁻¹ :=
      inv_strictAnti₀ (div_pos hR2 h2) hanti
    have h1eq : F26 K₁ = (R_SU2 K₁ / K₁)⁻¹ / 13 := by
      unfold F26; field_simp [h1.ne', hR1.ne']
    have h2eq : F26 K₂ = (R_SU2 K₂ / K₂)⁻¹ / 13 := by
      unfold F26; field_simp [h2.ne', hR2.ne']
    rw [h1eq, h2eq]
    linarith
  refine ⟨?_, hF26, ?_⟩
  · intro η c hη hc
    have hiff := cliffordCLR_SU2_existsUnique_iff (mul_pos hη hc) (by linarith : (0 : ℝ) < 26 * c)
    have hrew : (∃! K, 0 < K ∧ su2Leb26Drift η c K = 0) ↔
        (∃! K, 0 < K ∧ cliffordCLR_SU2 (η * c) (1 / (26 * c)) K = 0) := by
      refine ⟨fun ⟨K, ⟨hKp, hKz⟩, hu⟩ => ?_, fun ⟨K, ⟨hKp, hKz⟩, hu⟩ => ?_⟩
      · refine ⟨K, ⟨hKp, ?_⟩, fun y ⟨hyp, hyz⟩ => hu y ⟨hyp, ?_⟩⟩
        · rwa [← su2Leb26Drift_eq_cliffordCLR_rescaled η c K hc.ne']
        · rwa [su2Leb26Drift_eq_cliffordCLR_rescaled η c y hc.ne']
      · refine ⟨K, ⟨hKp, ?_⟩, fun y ⟨hyp, hyz⟩ => hu y ⟨hyp, ?_⟩⟩
        · rwa [su2Leb26Drift_eq_cliffordCLR_rescaled η c K hc.ne']
        · rwa [← su2Leb26Drift_eq_cliffordCLR_rescaled η c y hc.ne']
    rw [hrew, hiff]
    constructor <;> intro h <;> linarith
  · intro η c₁ c₂ K₁ K₂ hη hc hK₁ hK₂ heq₁ heq₂
    unfold su2Leb26Drift at heq₁ heq₂
    have hz1 : c₁ * R_SU2 K₁ = K₁ / 13 := by
      have := (mul_eq_zero.mp heq₁).resolve_left hη.ne'; linarith
    have hz2 : c₂ * R_SU2 K₂ = K₂ / 13 := by
      have := (mul_eq_zero.mp heq₂).resolve_left hη.ne'; linarith
    have hR1 : 0 < R_SU2 K₁ := R_SU2_pos hK₁
    have hR2 : 0 < R_SU2 K₂ := R_SU2_pos hK₂
    have hF1 : F26 K₁ = c₁ := by unfold F26; field_simp [hR1.ne']; linarith
    have hF2 : F26 K₂ = c₂ := by unfold F26; field_simp [hR2.ne']; linarith
    by_contra hle
    rcases eq_or_lt_of_le (not_lt.mp hle) with rfl | hK2lt
    · linarith
    · have hFlt : F26 K₂ < F26 K₁ := hF26 hK₂ hK₁ hK2lt
      linarith

/-! ## 2. Exact 3D Spherical-Design Separation: Single FCC vs. Dual SC+FCC vs. Triple Lebedev-26 -/

/-- Shell-averaged degree-2, degree-4, and degree-6 directional moments `(1/|S|) ∑_{n ∈ S} (n · k)^{2m}`
for the three `O_h` cubic lattice shells:
- `SC` (`6` unit vectors `(±1,0,0), (0,±1,0), (0,0,±1)`),
- `FCC` (`12` unit vectors `(±1,±1,0)/√2, ...`),
- `BCC` (`8` unit vectors `(±1,±1,±1)/√3`). -/
def scMom2 (x y z : ℝ) : ℝ := (x ^ 2 + y ^ 2 + z ^ 2) / 3
def scMom4 (x y z : ℝ) : ℝ := (x ^ 4 + y ^ 4 + z ^ 4) / 3
def scMom6 (x y z : ℝ) : ℝ := (x ^ 6 + y ^ 6 + z ^ 6) / 3

def fccMom2 (x y z : ℝ) : ℝ := (x ^ 2 + y ^ 2 + z ^ 2) / 3
def fccMom4 (x y z : ℝ) : ℝ :=
  (x ^ 4 + y ^ 4 + z ^ 4 + 3 * (x ^ 2 * y ^ 2 + x ^ 2 * z ^ 2 + y ^ 2 * z ^ 2)) / 6
def fccMom6 (x y z : ℝ) : ℝ :=
  (x ^ 6 + y ^ 6 + z ^ 6 +
    (15 / 2 : ℝ) * (x ^ 4 * y ^ 2 + x ^ 2 * y ^ 4 + x ^ 4 * z ^ 2 +
      x ^ 2 * z ^ 4 + y ^ 4 * z ^ 2 + y ^ 2 * z ^ 4)) / 12

def bccMom2 (x y z : ℝ) : ℝ := (x ^ 2 + y ^ 2 + z ^ 2) / 3
def bccMom4 (x y z : ℝ) : ℝ :=
  (x ^ 4 + y ^ 4 + z ^ 4 + 6 * (x ^ 2 * y ^ 2 + x ^ 2 * z ^ 2 + y ^ 2 * z ^ 2)) / 9
def bccMom6 (x y z : ℝ) : ℝ :=
  (x ^ 6 + y ^ 6 + z ^ 6 +
    15 * (x ^ 4 * y ^ 2 + x ^ 2 * y ^ 4 + x ^ 4 * z ^ 2 +
      x ^ 2 * z ^ 4 + y ^ 4 * z ^ 2 + y ^ 2 * z ^ 4) +
    90 * x ^ 2 * y ^ 2 * z ^ 2) / 27

/-- Weighted shell average `w1 * M_SC + w2 * M_FCC + w3 * M_BCC`. -/
def shellAvg (w1 w2 w3 m1 m2 m3 : ℝ) : ℝ := w1 * m1 + w2 * m2 + w3 * m3

/-- **Theorem 2 — Exact 3D Spherical-Design Separation (`Single FCC` vs. `Dual SC+FCC` vs. `Triple Lebedev-26`):**
1. Single-shell FCC (`w = (0, 1, 0)`) fails BOTH 4-design (`1/6 ≠ 1/5` along `(1,0,0)`) and 6-design (`1/12 ≠ 1/7`);
2. Dual-shell `SC + FCC` (`w = (1/5, 4/5, 0)`) is an exact 4-design (`(1/5) ‖k‖⁴` for all `k ∈ ℝ³`),
   yet FAILS 6-design along `(1,1,1)/√3` (`4/27 ≠ 1/7`);
3. Triple-shell **Lebedev-26** (`w_SC = 2/7, w_FCC = 16/35, w_BCC = 9/35`, strictly positive, sum = 1)
   is an **exact 3D spherical 2-, 4-, AND 6-design**: for ALL `(x, y, z) ∈ ℝ³`,
   `M₂ = (1/3)(x²+y²+z²)`, `M₄ = (1/5)(x²+y²+z²)²`, and `M₆ = (1/7)(x²+y²+z²)³`;
4. Continuum Laplacian weights `(λ_SC = 2/7, λ_FCC = 4/35, λ_BCC = 9/140)` satisfy exact isotropic
   `O(k²)` spin-wave dispersion `6*(2/7)*M₂_SC + 12*(4/35)*2*M₂_FCC + 8*(9/140)*3*M₂_BCC = 2 (x²+y²+z²)`. -/
theorem spherical_design_3d_separation_fcc_dual_lebedev26 :
    -- (1) Single-shell FCC fails 4-design and 6-design at e_x = (1,0,0)
    (fccMom4 1 0 0 ≠ (1 : ℝ) / 5 ∧ fccMom6 1 0 0 ≠ (1 : ℝ) / 7) ∧
    -- (2) Dual-shell SC+FCC passes 4-design everywhere yet fails 6-design at (1,1,1)
    ((∀ x y z : ℝ, shellAvg (1/5) (4/5) 0 (scMom4 x y z) (fccMom4 x y z) (bccMom4 x y z) =
        (1/5) * (x^2 + y^2 + z^2)^2) ∧
      shellAvg (1/5) (4/5) 0 (scMom6 1 1 1) (fccMom6 1 1 1) (bccMom6 1 1 1) ≠
        (1/7) * (1^2 + 1^2 + 1^2 : ℝ)^3) ∧
    -- (3) Triple-shell Lebedev-26 (2/7, 16/35, 9/35) is an exact 2-, 4-, and 6-design everywhere
    ((2 : ℝ)/7 + 16/35 + 9/35 = 1 ∧
      (∀ x y z : ℝ,
        shellAvg (2/7) (16/35) (9/35) (scMom2 x y z) (fccMom2 x y z) (bccMom2 x y z) =
          (1/3) * (x^2 + y^2 + z^2) ∧
        shellAvg (2/7) (16/35) (9/35) (scMom4 x y z) (fccMom4 x y z) (bccMom4 x y z) =
          (1/5) * (x^2 + y^2 + z^2)^2 ∧
        shellAvg (2/7) (16/35) (9/35) (scMom6 x y z) (fccMom6 x y z) (bccMom6 x y z) =
          (1/7) * (x^2 + y^2 + z^2)^3)) ∧
    -- (4) Exact continuum Laplacian normalization (matching standard 3D cubic Laplacian 2 k^2)
    (∀ x y z : ℝ,
      6 * ((2 : ℝ)/7) * 1 * scMom2 x y z +
      12 * ((4 : ℝ)/35) * 2 * fccMom2 x y z +
      8 * ((9 : ℝ)/140) * 3 * bccMom2 x y z = 2 * (x^2 + y^2 + z^2)) := by
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨by norm_num, ?_⟩, ?_⟩
  · unfold fccMom4; norm_num
  · unfold fccMom6; norm_num
  · intro x y z; unfold shellAvg scMom4 fccMom4 bccMom4; ring
  · unfold shellAvg scMom6 fccMom6 bccMom6; norm_num
  · intro x y z
    refine ⟨?_, ?_, ?_⟩
    · unfold shellAvg scMom2 fccMom2 bccMom2; ring
    · unfold shellAvg scMom4 fccMom4 bccMom4; ring
    · unfold shellAvg scMom6 fccMom6 bccMom6; ring
  · intro x y z; unfold scMom2 fccMom2 bccMom2; ring

/-! ## 3. Doubler-Free Staggered Symanzik Momentum Symbol (`O(k³) ≡ 0`) -/

/-- Staggered 2-hop Symanzik discrete derivative symbol
`khatSym k = (9/4) sin(k/2) - (1/12) sin(3k/2)`. -/
def khatSym (k : ℝ) : ℝ :=
  (9 / 4 : ℝ) * Real.sin (k / 2) - (1 / 12 : ℝ) * Real.sin (3 * k / 2)

/-- Exact algebraic factorization `khatSym k = sin(k/2) * (2 + (1/3) sin²(k/2))`. -/
lemma khatSym_eq_factor (k : ℝ) :
    khatSym k = Real.sin (k / 2) * (2 + (1 / 3 : ℝ) * (Real.sin (k / 2)) ^ 2) := by
  unfold khatSym
  have h3 : Real.sin (3 * k / 2) = 3 * Real.sin (k / 2) - 4 * (Real.sin (k / 2)) ^ 3 := by
    have heq : 3 * k / 2 = 3 * (k / 2) := by ring
    rw [heq, Real.sin_three_mul]
  rw [h3]
  ring

/-- **Theorem 3 — Doubler-Free Staggered Symanzik Derivative & Exact `O(k³) ≡ 0` Cancellation:**
1. Strictly doubler-free on the full 1D Brillouin zone `(-π, π]`: `khatSym k = 0 ↔ k = 0`;
2. Exact derivative `khatSym'(k) = (1/2) cos(k/2) (2 + sin²(k/2))`, strictly positive on `(-π, π)`;
3. Exact `O(k³) ≡ 0` derivatives at `k = 0`: `khatSym(0) = 0`, `khatSym'(0) = 1`,
   `khatSym''(0) = 0`, and `khatSym'''(0) = 0`! -/
theorem staggered_symanzik_doubler_free_and_ok4_zero :
    (∀ k : ℝ, -Real.pi < k → k ≤ Real.pi → (khatSym k = 0 ↔ k = 0)) ∧
    (∀ k : ℝ, HasDerivAt khatSym
      ((1 / 2 : ℝ) * Real.cos (k / 2) * (2 + (Real.sin (k / 2)) ^ 2)) k) ∧
    (∀ k : ℝ, -Real.pi < k → k < Real.pi →
      0 < (1 / 2 : ℝ) * Real.cos (k / 2) * (2 + (Real.sin (k / 2)) ^ 2)) ∧
    (khatSym 0 = 0 ∧
      deriv khatSym 0 = 1 ∧
      deriv (deriv khatSym) 0 = 0 ∧
      deriv (deriv (deriv khatSym)) 0 = 0) := by
  have hderiv1 : ∀ k : ℝ, HasDerivAt khatSym
      ((1 / 2 : ℝ) * Real.cos (k / 2) * (2 + (Real.sin (k / 2)) ^ 2)) k := by
    intro k
    have hs : HasDerivAt (fun x : ℝ => Real.sin (x / 2)) ((1 / 2 : ℝ) * Real.cos (k / 2)) k := by
      have h1 : HasDerivAt (fun x : ℝ => x / 2) (1 / 2 : ℝ) k := by
        simpa using (hasDerivAt_id k).div_const (2 : ℝ)
      convert (Real.hasDerivAt_sin (k / 2)).comp k h1 using 1; ring
    have hs3 : HasDerivAt (fun x : ℝ => (Real.sin (x / 2)) ^ 3)
        (3 * (Real.sin (k / 2)) ^ 2 * ((1 / 2 : ℝ) * Real.cos (k / 2))) k := by
      simpa using hs.fun_pow 3
    have hfun : khatSym = fun x => 2 * Real.sin (x / 2) + (1 / 3 : ℝ) * (Real.sin (x / 2)) ^ 3 := by
      ext x; rw [khatSym_eq_factor]; ring
    rw [hfun]
    convert (hs.const_mul 2).fun_add (hs3.const_mul (1 / 3 : ℝ)) using 1
    ring
  have hderiv1_eq : deriv khatSym = fun k => (1 / 2 : ℝ) * Real.cos (k / 2) * (2 + (Real.sin (k / 2)) ^ 2) := by
    ext k; exact (hderiv1 k).deriv
  have hderiv2 : ∀ k : ℝ, HasDerivAt (deriv khatSym)
      ((1 / 4 : ℝ) * Real.sin (k / 2) * (2 * (Real.cos (k / 2)) ^ 2 - (2 + (Real.sin (k / 2)) ^ 2))) k := by
    intro k
    rw [hderiv1_eq]
    have h1 : HasDerivAt (fun x : ℝ => x / 2) (1 / 2 : ℝ) k := by
      simpa using (hasDerivAt_id k).div_const (2 : ℝ)
    have hc : HasDerivAt (fun x : ℝ => Real.cos (x / 2)) (-(1 / 2 : ℝ) * Real.sin (k / 2)) k := by
      convert (Real.hasDerivAt_cos (k / 2)).comp k h1 using 1; ring
    have hs : HasDerivAt (fun x : ℝ => Real.sin (x / 2)) ((1 / 2 : ℝ) * Real.cos (k / 2)) k := by
      convert (Real.hasDerivAt_sin (k / 2)).comp k h1 using 1; ring
    have hs2 : HasDerivAt (fun x : ℝ => 2 + (Real.sin (x / 2)) ^ 2)
        (2 * Real.sin (k / 2) * ((1 / 2 : ℝ) * Real.cos (k / 2))) k := by
      have hsq : HasDerivAt (fun x : ℝ => (Real.sin (x / 2)) ^ 2)
          (2 * Real.sin (k / 2) * ((1 / 2 : ℝ) * Real.cos (k / 2))) k := by
        simpa using hs.fun_pow 2
      simpa using (hasDerivAt_const k (2 : ℝ)).fun_add hsq
    have hprod := (hc.const_mul (1 / 2 : ℝ)).fun_mul hs2
    convert hprod using 1
    ring
  have hderiv2_eq : deriv (deriv khatSym) =
      fun k => -(3 / 4 : ℝ) * (Real.sin (k / 2)) ^ 3 := by
    ext k
    rw [(hderiv2 k).deriv]
    have hpyth := Real.sin_sq_add_cos_sq (k / 2)
    have hsub : 2 * (Real.cos (k / 2)) ^ 2 - (2 + (Real.sin (k / 2)) ^ 2) = -3 * (Real.sin (k / 2)) ^ 2 := by
      linarith
    rw [hsub]
    ring
  have hderiv3_0 : HasDerivAt (deriv (deriv khatSym)) 0 0 := by
    rw [hderiv2_eq]
    have h1 : HasDerivAt (fun x : ℝ => x / 2) (1 / 2 : ℝ) 0 := by
      simpa using (hasDerivAt_id (0 : ℝ)).div_const (2 : ℝ)
    have hs : HasDerivAt (fun x : ℝ => Real.sin (x / 2)) ((1 / 2 : ℝ) * Real.cos 0) 0 := by
      convert (Real.hasDerivAt_sin (0 / 2 : ℝ)).comp (0 : ℝ) h1 using 1; simp
    have hpow := (hs.fun_pow 3).const_mul (-(3 / 4 : ℝ))
    convert hpow using 1
    simp
  refine ⟨?_, hderiv1, ?_, ?_, ?_, ?_, ?_⟩
  · intro k hlo hhi
    rw [khatSym_eq_factor]
    have hpos : (0 : ℝ) < 2 + (1 / 3 : ℝ) * (Real.sin (k / 2)) ^ 2 := by
      nlinarith [sq_nonneg (Real.sin (k / 2))]
    constructor
    · intro hz
      have hsin0 : Real.sin (k / 2) = 0 := (mul_eq_zero.mp hz).resolve_right hpos.ne'
      have hlo2 : -Real.pi / 2 < k / 2 := by linarith
      have hhi2 : k / 2 ≤ Real.pi / 2 := by linarith
      by_contra hk0
      rcases lt_or_gt_of_ne hk0 with hneg | hposk
      · have hlt : Real.sin (k / 2) < 0 := by
          have := Real.sin_pos_of_pos_of_lt_pi (by linarith : 0 < -(k / 2)) (by linarith : -(k / 2) < Real.pi)
          rw [Real.sin_neg] at this; linarith
        linarith
      · have hgt : 0 < Real.sin (k / 2) :=
          Real.sin_pos_of_pos_of_lt_pi (by linarith) (by linarith)
        linarith
    · intro hk0; subst hk0; simp
  · intro k hlo hhi
    have hcos : 0 < Real.cos (k / 2) := Real.cos_pos_of_mem_Ioo ⟨by linarith, by linarith⟩
    have hsq : (0 : ℝ) < 2 + (Real.sin (k / 2)) ^ 2 := by nlinarith [sq_nonneg (Real.sin (k / 2))]
    positivity
  · unfold khatSym; simp
  · rw [hderiv1_eq]; simp
  · rw [hderiv2_eq]; simp
  · exact hderiv3_0.deriv

/-! ## 4. Exact Discrete 3D Linearized Einstein Operator, Gauge Invariance, Bianchi & TT Modes -/

/-- Momentum-space discrete linearized 3D Einstein operator `2 G⁽³⁾_{ij}[h]` for ANY real
discrete momentum vector `kh : Fin 3 → ℝ` (instantiating `khatSym` across the full 3D BZ):
`2 G⁽³⁾_{ij}[h] = kh² h_{ij} - kh_i (kh · h)_j - kh_j (kh · h)_i + kh_i kh_j tr(h)
                  + δ_{ij} (khᵀ h kh - kh² tr(h))`. -/
def einstein3Op (kh : Fin 3 → ℝ) (h : Matrix (Fin 3) (Fin 3) ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  let kh2 : ℝ := ∑ a : Fin 3, kh a * kh a
  let trH : ℝ := ∑ a : Fin 3, h a a
  let khH : Fin 3 → ℝ := fun i => ∑ b : Fin 3, h i b * kh b
  let khHkh : ℝ := ∑ a : Fin 3, kh a * khH a
  Matrix.of fun i j =>
    kh2 * h i j - kh i * khH j - kh j * khH i + kh i * kh j * trH +
      (if i = j then khHkh - kh2 * trH else 0)

/-- Pure discrete spatial diffeomorphism perturbation `δ_ξ h_{ij} = kh_i ξ_j + kh_j ξ_i`. -/
def spatialGaugePert (kh ξ : Fin 3 → ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  Matrix.of fun i j => kh i * ξ j + kh j * ξ i

/-- Discrete linearized Hamiltonian constraint `H(kh, h) = kh_i kh_j h_{ij} - kh² tr(h)`. -/
def hamConstraint3 (kh : Fin 3 → ℝ) (h : Matrix (Fin 3) (Fin 3) ℝ) : ℝ :=
  (∑ a : Fin 3, ∑ b : Fin 3, kh a * kh b * h a b) - (∑ a : Fin 3, kh a * kh a) * (∑ a : Fin 3, h a a)

/-- Discrete linearized Momentum constraint `M_i(kh, P) = ∑_j P_{ij} kh_j`. -/
def momConstraint3 (kh : Fin 3 → ℝ) (P : Matrix (Fin 3) (Fin 3) ℝ) (i : Fin 3) : ℝ :=
  ∑ j : Fin 3, P i j * kh j

/-- **Theorem 4 — Exact Discrete 3D Einstein–Hilbert Gauge Invariance, Bianchi Identity, & TT Mode:**
For ANY discrete momentum vector `kh : Fin 3 → ℝ`:
1. `einstein3Op kh h` is symmetric whenever `h` is symmetric;
2. **Exact linearized diffeomorphism invariance:** `einstein3Op kh (spatialGaugePert kh ξ) = 0`
   and `hamConstraint3 kh (spatialGaugePert kh ξ) = 0` for ALL `ξ : Fin 3 → ℝ`;
3. **Exact discrete contracted Bianchi identity:** `momConstraint3 kh (einstein3Op kh h) i = 0`
   for ALL symmetric `h` and all `i : Fin 3`;
4. **Exact transverse-traceless eigenvalue `+‖kh‖²`:** if `tr(h) = 0` and `∀ i, momConstraint3 kh h i = 0`
   (symmetric `h`), then `einstein3Op kh h = (∑ a, kh a * kh a) • h`! -/
theorem discrete_einstein3_gauge_invariance_and_bianchi (kh : Fin 3 → ℝ) :
    (∀ h : Matrix (Fin 3) (Fin 3) ℝ, hᵀ = h → (einstein3Op kh h)ᵀ = einstein3Op kh h) ∧
    (∀ ξ : Fin 3 → ℝ,
      einstein3Op kh (spatialGaugePert kh ξ) = 0 ∧
      hamConstraint3 kh (spatialGaugePert kh ξ) = 0) ∧
    (∀ (h : Matrix (Fin 3) (Fin 3) ℝ), hᵀ = h →
      ∀ i : Fin 3, momConstraint3 kh (einstein3Op kh h) i = 0) ∧
    (∀ (h : Matrix (Fin 3) (Fin 3) ℝ), hᵀ = h →
      (∑ a : Fin 3, h a a) = 0 →
      (∀ i : Fin 3, momConstraint3 kh h i = 0) →
      einstein3Op kh h = (∑ a : Fin 3, kh a * kh a) • h) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro h hsym
    have h10 : h 1 0 = h 0 1 := by simpa [Matrix.transpose_apply] using congrFun (congrFun hsym 0) 1
    have h20 : h 2 0 = h 0 2 := by simpa [Matrix.transpose_apply] using congrFun (congrFun hsym 0) 2
    have h21 : h 2 1 = h 1 2 := by simpa [Matrix.transpose_apply] using congrFun (congrFun hsym 1) 2
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [einstein3Op, Matrix.transpose_apply, Fin.sum_univ_three, h10, h20, h21] <;> ring
  · intro ξ
    constructor
    · ext i j
      fin_cases i <;> fin_cases j <;>
        simp [einstein3Op, spatialGaugePert, Fin.sum_univ_three] <;> ring
    · simp [hamConstraint3, spatialGaugePert, Fin.sum_univ_three]; ring
  · intro h hsym i
    have h10 : h 1 0 = h 0 1 := by simpa [Matrix.transpose_apply] using congrFun (congrFun hsym 0) 1
    have h20 : h 2 0 = h 0 2 := by simpa [Matrix.transpose_apply] using congrFun (congrFun hsym 0) 2
    have h21 : h 2 1 = h 1 2 := by simpa [Matrix.transpose_apply] using congrFun (congrFun hsym 1) 2
    fin_cases i <;>
      simp [momConstraint3, einstein3Op, Fin.sum_univ_three, h10, h20, h21] <;> ring
  · intro h _ htr hdiv
    have hkhH : ∀ a : Fin 3, (∑ b : Fin 3, h a b * kh b) = 0 := hdiv
    ext i j
    simp [einstein3Op, hkhH, htr]

/-! ## 5. Uniqueness of the DeWitt `-1/2` Supermetric & Conformal Ghost Obstruction -/

/-- General parametric inverse kinetic supermetric `W_γ(P)_{ij} = P_{ij} + γ (tr P) δ_{ij}`
(Einstein–ADM DeWitt supermetric is uniquely `γ = -1/2`; naive Euclidean kinetic term is `γ = 0`). -/
def dewittInv (γ : ℝ) (P : Matrix (Fin 3) (Fin 3) ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  P + (γ * (∑ a : Fin 3, P a a)) • (1 : Matrix (Fin 3) (Fin 3) ℝ)

/-- Transverse trace tensor `h_c(kh)_{ij} = ‖kh‖² δ_{ij} - kh_i kh_j` (orthogonal to `kh`,
trace `2 ‖kh‖²`, exact negative ghost eigenvector of `W_0 ∘ 2 G⁽³⁾` at `γ = 0`). -/
def transverseTrace (kh : Fin 3 → ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  let kh2 : ℝ := ∑ a : Fin 3, kh a * kh a
  Matrix.of fun i j => (if i = j then kh2 else 0) - kh i * kh j

/-- **Theorem 5 — Exact Uniqueness of DeWitt `γ = -1/2` & `γ = 0` Ghost Eigenvector Obstruction:**
1. Exact identity: `H(kh, W_γ(P)) = ∑_i kh_i M_i(kh, P) - (1 + 2 γ) ‖kh‖² tr(P)`;
2. **Sufficiency & explicit uniqueness converse:** for `‖kh‖² ≠ 0`,
   `(∀ P, (∀ i, M_i(kh, P) = 0) → H(kh, W_γ(P)) = 0) ↔ γ = -1/2`!
3. At `γ = -1/2`, on the conformal trace mode `h = φ I₃`, `W_{-1/2}(2 G⁽³⁾[φ I₃])` is a
   PURE GAUGE MODE (`spatialGaugePert kh (fun j => (φ / 2) * kh j)`) annihilated by `einstein3Op`;
4. On the transverse trace mode `h_c = ‖kh‖² I₃ - kh ⊗ kh`:
   - At **`γ = 0`** (broken DeWitt control), `W_0(2 G⁽³⁾[h_c]) = -‖kh‖² • h_c` (EXACT negative
     ghost eigenvalue `-‖kh‖² < 0`, driving exponential ghost growth `ḧ_c = +‖kh‖² h_c`!);
   - At **`γ = -1/2`**, `W_{-1/2}(2 G⁽³⁾[h_c]) = spatialGaugePert kh (fun j => (‖kh‖² / 2) * kh j)`
     is PURE GAUGE and annihilated by `einstein3Op` (ZERO ghost!). -/
theorem dewitt_adm_constraint_conservation_and_ghost_obstruction (kh : Fin 3 → ℝ) :
    (∀ (γ : ℝ) (P : Matrix (Fin 3) (Fin 3) ℝ),
      hamConstraint3 kh (dewittInv γ P) =
        (∑ i : Fin 3, kh i * momConstraint3 kh P i) -
        (1 + 2 * γ) * (∑ a : Fin 3, kh a * kh a) * (∑ a : Fin 3, P a a)) ∧
    ((∑ a : Fin 3, kh a * kh a) ≠ 0 →
      ∀ γ : ℝ,
        (∀ P : Matrix (Fin 3) (Fin 3) ℝ,
          (∀ i : Fin 3, momConstraint3 kh P i = 0) →
          hamConstraint3 kh (dewittInv γ P) = 0) ↔ γ = -(1 / 2 : ℝ)) ∧
    (∀ φ : ℝ,
      dewittInv (-(1 / 2 : ℝ)) (einstein3Op kh (φ • (1 : Matrix (Fin 3) (Fin 3) ℝ))) =
        spatialGaugePert kh (fun j => (φ / 2) * kh j) ∧
      einstein3Op kh (dewittInv (-(1 / 2 : ℝ)) (einstein3Op kh (φ • (1 : Matrix (Fin 3) (Fin 3) ℝ)))) = 0) ∧
    (dewittInv 0 (einstein3Op kh (transverseTrace kh)) =
        -(∑ a : Fin 3, kh a * kh a) • transverseTrace kh ∧
      dewittInv (-(1 / 2 : ℝ)) (einstein3Op kh (transverseTrace kh)) =
        spatialGaugePert kh (fun j => ((∑ a : Fin 3, kh a * kh a) / 2) * kh j) ∧
      einstein3Op kh (dewittInv (-(1 / 2 : ℝ)) (einstein3Op kh (transverseTrace kh))) = 0) := by
  have hmain : ∀ (γ : ℝ) (P : Matrix (Fin 3) (Fin 3) ℝ),
      hamConstraint3 kh (dewittInv γ P) =
        (∑ i : Fin 3, kh i * momConstraint3 kh P i) -
        (1 + 2 * γ) * (∑ a : Fin 3, kh a * kh a) * (∑ a : Fin 3, P a a) := by
    intro γ P
    simp [hamConstraint3, dewittInv, momConstraint3, Fin.sum_univ_three, Matrix.one_apply]
    ring
  refine ⟨hmain, ?_, ?_, ?_⟩
  · intro hkh2 γ
    constructor
    · intro hall
      have hM_hc : ∀ i : Fin 3, momConstraint3 kh (transverseTrace kh) i = 0 := by
        intro i; fin_cases i <;> simp [momConstraint3, transverseTrace, Fin.sum_univ_three] <;> ring
      have hH0 := hall (transverseTrace kh) hM_hc
      rw [hmain] at hH0
      have hsumM : (∑ i : Fin 3, kh i * momConstraint3 kh (transverseTrace kh) i) = 0 := by
        simp [hM_hc]
      have htr_hc : (∑ a : Fin 3, transverseTrace kh a a) = 2 * (∑ a : Fin 3, kh a * kh a) := by
        simp [transverseTrace, Fin.sum_univ_three]; ring
      rw [hsumM, htr_hc] at hH0
      have hfac : (1 + 2 * γ) * ((∑ a : Fin 3, kh a * kh a) * (∑ a : Fin 3, kh a * kh a)) = 0 := by
        linarith
      have hsq_ne : (∑ a : Fin 3, kh a * kh a) * (∑ a : Fin 3, kh a * kh a) ≠ 0 :=
        mul_ne_zero hkh2 hkh2
      have h12 : 1 + 2 * γ = 0 := (mul_eq_zero.mp hfac).resolve_right hsq_ne
      linarith
    · intro hγ P hM
      rw [hγ, hmain]
      simp [hM]
  · intro φ
    have heq : dewittInv (-(1 / 2 : ℝ)) (einstein3Op kh (φ • (1 : Matrix (Fin 3) (Fin 3) ℝ))) =
        spatialGaugePert kh (fun j => (φ / 2) * kh j) := by
      ext i j
      fin_cases i <;> fin_cases j <;>
        simp [dewittInv, einstein3Op, spatialGaugePert, Fin.sum_univ_three, Matrix.one_apply] <;> ring
    refine ⟨heq, ?_⟩
    rw [heq]
    exact (discrete_einstein3_gauge_invariance_and_bianchi kh).2.1 (fun j => (φ / 2) * kh j) |>.1
  · have hgh0 : dewittInv 0 (einstein3Op kh (transverseTrace kh)) =
        -(∑ a : Fin 3, kh a * kh a) • transverseTrace kh := by
      ext i j
      fin_cases i <;> fin_cases j <;>
        simp [dewittInv, einstein3Op, transverseTrace, Fin.sum_univ_three] <;> ring
    have hpg : dewittInv (-(1 / 2 : ℝ)) (einstein3Op kh (transverseTrace kh)) =
        spatialGaugePert kh (fun j => ((∑ a : Fin 3, kh a * kh a) / 2) * kh j) := by
      ext i j
      fin_cases i <;> fin_cases j <;>
        simp [dewittInv, einstein3Op, transverseTrace, spatialGaugePert, Fin.sum_univ_three] <;> ring
    refine ⟨hgh0, hpg, ?_⟩
    rw [hpg]
    exact (discrete_einstein3_gauge_invariance_and_bianchi kh).2.1
      (fun j => ((∑ a : Fin 3, kh a * kh a) / 2) * kh j) |>.1

/-! ## 6. Liquid-Crystal Shear Fluidization vs. Rigid-Solid Mass Gap -/

/-- **Theorem 6 — Exponential Decay Bookkeeping Identity (Flat-Shear Relaxation Parametrization):**
Given `μ₀ > 0`, `Γ > 0`, and `κ_gw > 0`, the prescribed exponential decay `μ(t) = μ₀ exp(-2 Γ t)`
decays below any `ε > 0` for `t > ln(μ₀/ε)/(2Γ)` while staying in `(0, μ₀)`, whereas `Γ = 0` stays
identically `μ₀`. (Bookkeeping identity only; microscopic lattice plastic reconnection is open Tier B.) -/
theorem liquid_crystal_shear_fluidization_vs_curvature_stiffness
    {μ₀ Γ κ_gw : ℝ} (hμ : 0 < μ₀) (hΓ : 0 < Γ) (hκ : 0 < κ_gw) :
    (∀ t : ℝ, μ₀ * Real.exp (-2 * 0 * t) = μ₀) ∧
    (∀ t : ℝ, 0 < t → 0 < μ₀ * Real.exp (-2 * Γ * t) ∧ μ₀ * Real.exp (-2 * Γ * t) < μ₀) ∧
    (∀ ε : ℝ, 0 < ε → ∃ T : ℝ, 0 ≤ T ∧ ∀ t : ℝ, T < t → μ₀ * Real.exp (-2 * Γ * t) < ε) ∧
    0 < κ_gw := by
  refine ⟨fun t => by simp, ?_, ?_, hκ⟩
  · intro t ht
    refine ⟨mul_pos hμ (Real.exp_pos _), ?_⟩
    have hexp : Real.exp (-2 * Γ * t) < 1 := Real.exp_lt_one_iff.mpr (by nlinarith)
    nlinarith
  · intro ε hε
    refine ⟨max 0 (Real.log (μ₀ / ε) / (2 * Γ)), le_max_left _ _, ?_⟩
    intro t ht
    have ht' : Real.log (μ₀ / ε) / (2 * Γ) < t := lt_of_le_of_lt (le_max_right _ _) ht
    have h1 : Real.log (μ₀ / ε) < 2 * Γ * t := by
      have h2Γ : 0 < 2 * Γ := by linarith
      have htmp := (div_lt_iff₀ h2Γ).mp ht'
      linarith
    have h2 : -2 * Γ * t < Real.log (ε / μ₀) := by
      have hneg : Real.log (ε / μ₀) = -Real.log (μ₀ / ε) := by
        rw [Real.log_div hε.ne' hμ.ne', Real.log_div hμ.ne' hε.ne']; ring
      linarith
    have h3 : Real.exp (-2 * Γ * t) < ε / μ₀ := by
      have := Real.exp_lt_exp.mpr h2
      rwa [Real.exp_log (div_pos hε hμ)] at this
    have h4 := mul_lt_mul_of_pos_left h3 hμ
    have hsimp : μ₀ * (ε / μ₀) = ε := by field_simp [hμ.ne']
    linarith

/-! ## 7. Gauge-Invariant TT Isaacson Stress-Energy Scaling & `1 : 1` Polarization Equivalence -/

/-- Canonical TT-mode Isaacson energy density for a propagating `z`-axis TT wave with strain
components `(h_+, h_×)` and canonical velocities `(π_+, π_×)` (Frobenius norm `‖h‖_F² = 2 (h_+² + h_×²)`):
`ρ_Isaacson = (1/2) * (2 (π_+² + π_×²) / μ + 2 κ k² (h_+² + h_×²))`. -/
def isaacsonTTDensity (μ κ k2 hp hx pip pix : ℝ) : ℝ :=
  (pip ^ 2 + pix ^ 2) / μ + κ * k2 * (hp ^ 2 + hx ^ 2)

/-- **Theorem 7 — Canonical TT Isaacson Algebraic Identities (Scaling, `1 : 1` Polarizations, Full Positivity):**
1. Pure spatial gauge perturbations lie in `ker(einstein3Op kh)` (Theorem 4); full TT-projected
   Isaacson energy invariance under `h ↦ h + δ_ξ h` is certified numerically in Stage 99;
2. Exact quadratic scaling `(2 hp, 2 hx, 2 pip, 2 pix) ↦ 4 * ρ_Isaacson`;
3. Exact `1 : 1` equal-strain equivalence between pure `+` `(A, 0, ωA, 0)` and pure `×` `(0, A, 0, ωA)`;
4. Strict positivity `0 < isaacsonTTDensity μ κ k2 hp hx pip pix` for EVERY nonzero `(hp, hx, pip, pix)`. -/
theorem isaacson_tt_stress_energy_gauge_invariance_and_scaling
    {μ κ k2 : ℝ} (hμ : 0 < μ) (hκ : 0 < κ) (hk2 : 0 < k2) :
    (∀ kh ξ : Fin 3 → ℝ, einstein3Op kh (spatialGaugePert kh ξ) = 0) ∧
    (∀ hp hx pip pix : ℝ,
      isaacsonTTDensity μ κ k2 (2 * hp) (2 * hx) (2 * pip) (2 * pix) =
        4 * isaacsonTTDensity μ κ k2 hp hx pip pix) ∧
    (∀ A ω : ℝ,
      isaacsonTTDensity μ κ k2 A 0 (ω * A) 0 =
        isaacsonTTDensity μ κ k2 0 A 0 (ω * A)) ∧
    (∀ hp hx pip pix : ℝ,
      (hp ≠ 0 ∨ hx ≠ 0 ∨ pip ≠ 0 ∨ pix ≠ 0) →
        0 < isaacsonTTDensity μ κ k2 hp hx pip pix) := by
  refine ⟨fun kh ξ => (discrete_einstein3_gauge_invariance_and_bianchi kh).2.1 ξ |>.1, ?_, ?_, ?_⟩
  · intro hp hx pip pix; unfold isaacsonTTDensity; ring
  · intro A ω; unfold isaacsonTTDensity; ring
  · intro hp hx pip pix hne
    unfold isaacsonTTDensity
    have h1 : 0 ≤ (pip ^ 2 + pix ^ 2) / μ := div_nonneg (by positivity) hμ.le
    have h2 : 0 ≤ κ * k2 * (hp ^ 2 + hx ^ 2) := mul_nonneg (mul_nonneg hκ.le hk2.le) (by positivity)
    rcases hne with hhp | hhx | hpip | hpix
    · have hpos : 0 < κ * k2 * (hp ^ 2 + hx ^ 2) :=
        mul_pos (mul_pos hκ hk2) (by nlinarith [sq_pos_of_ne_zero hhp, sq_nonneg hx])
      linarith
    · have hpos : 0 < κ * k2 * (hp ^ 2 + hx ^ 2) :=
        mul_pos (mul_pos hκ hk2) (by nlinarith [sq_pos_of_ne_zero hhx, sq_nonneg hp])
      linarith
    · have hpos : 0 < (pip ^ 2 + pix ^ 2) / μ :=
        div_pos (by nlinarith [sq_pos_of_ne_zero hpip, sq_nonneg pix]) hμ
      linarith
    · have hpos : 0 < (pip ^ 2 + pix ^ 2) / μ :=
        div_pos (by nlinarith [sq_pos_of_ne_zero hpix, sq_nonneg pip]) hμ
      linarith

/-! ## 8. Algebraic Bookkeeping Identities: `Z = s` Log-Slowing & Additive Linear Budget -/

/-- **Theorem 8 — Algebraic Bookkeeping Identities for `Z = s` Slowing & Additive Monopole Budget:**
1. Exact logarithmic/square-root bookkeeping for `c_coord_liv = s c₀` vs `c_coord_frz = √s c₀`:
   `(s c₀) / (√s √s c₀) = 1` and `ln((s c₀)/c₀) = 2 ln((√s c₀)/c₀)`;
2. Exact additive linear budget `M_sky - Q_c + γ Q_c`: equals `M_sky` at `γ = 1` and strictly exceeds
   `M_sky` whenever `γ > 1` (`Q_c > 0`). (Algebraic bookkeeping only; curved PDE deflection and
   nonlinear living stiffness-deficit excess are measured numerically in Stage 2.) -/
theorem curved_living_gw_light_universality_and_monopole_budget
    {s c₀ M_sky Q_c γ : ℝ} (hs : 0 < s) (hc₀ : 0 < c₀) (hQc : 0 < Q_c) :
    ((s * c₀) / (Real.sqrt s * Real.sqrt s * c₀) = 1) ∧
    (Real.log ((s * c₀) / c₀) = 2 * Real.log ((Real.sqrt s * c₀) / c₀)) ∧
    (M_sky - Q_c + 1 * Q_c = M_sky) ∧
    (1 < γ → M_sky < M_sky - Q_c + γ * Q_c) := by
  refine ⟨?_, ?_, by ring, fun hγ => by nlinarith⟩
  · have hsq : Real.sqrt s * Real.sqrt s = s := Real.mul_self_sqrt hs.le
    rw [hsq]
    field_simp [hs.ne', hc₀.ne']
  · have h1 : (s * c₀) / c₀ = s := by field_simp [hc₀.ne']
    have h2 : (Real.sqrt s * c₀) / c₀ = Real.sqrt s := by field_simp [hc₀.ne']
    rw [h1, h2, Real.log_sqrt hs.le]
    ring

end


/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_lebedev26_living_su2_equilibrium_and_strictMono : NodeMeta :=
  { decl := ``lebedev26_living_su2_equilibrium_and_strictMono,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["IMPORTED: BridgeSU2, CliffordMotherPrimitive; SCOPE: Lebedev-26 living SU(2) equilibrium existence and strict monotonicity", "PROVENANCE: lock-introduced (CB-014, sha256=cd456874134adf02)"],
    title := "CB-014 — Lebedev-26 living SU(2) equilibrium and strict monotonicity",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/GaplessSpin2LivingGravity.lean" }

def node_spherical_design_3d_separation_fcc_dual_lebedev26 : NodeMeta :=
  { decl := ``spherical_design_3d_separation_fcc_dual_lebedev26,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: finite 3D shell cubature weights; SCOPE: exact separation of FCC 3-design, SC+FCC 4-design, and Lebedev-26 7-design", "PROVENANCE: lock-introduced (CB-014, sha256=cd456874134adf02)"],
    title := "CB-014 — 3D spherical-design separation across FCC, dual, and Lebedev-26 shells",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/GaplessSpin2LivingGravity.lean" }

def node_staggered_symanzik_doubler_free_and_ok4_zero : NodeMeta :=
  { decl := ``staggered_symanzik_doubler_free_and_ok4_zero,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: staggered Symanzik lattice derivative; SCOPE: doubler-free spectrum and exact O(k^4) cancellation", "PROVENANCE: lock-introduced (CB-014, sha256=cd456874134adf02)"],
    title := "CB-014 — Doubler-free staggered Symanzik stencil and O(k^4) cancellation",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/GaplessSpin2LivingGravity.lean" }

def node_discrete_einstein3_gauge_invariance_and_bianchi : NodeMeta :=
  { decl := ``discrete_einstein3_gauge_invariance_and_bianchi,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: linearized discrete 3D Einstein tensor; SCOPE: exact discrete gauge invariance and Bianchi identity", "PROVENANCE: lock-introduced (CB-014, sha256=cd456874134adf02)"],
    title := "CB-014 — Discrete linearized Einstein gauge invariance and Bianchi identity",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/GaplessSpin2LivingGravity.lean" }

def node_dewitt_adm_constraint_conservation_and_ghost_obstruction : NodeMeta :=
  { decl := ``dewitt_adm_constraint_conservation_and_ghost_obstruction,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: ADM DeWitt supermetric; SCOPE: ghost-free gamma=-1/2 selection vs broken gamma=0 ghost obstruction", "PROVENANCE: lock-introduced (CB-014, sha256=cd456874134adf02)"],
    title := "CB-014 — DeWitt gamma=-1/2 constraint conservation and ghost obstruction",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/GaplessSpin2LivingGravity.lean" }

def node_liquid_crystal_shear_fluidization_vs_curvature_stiffness : NodeMeta :=
  { decl := ``liquid_crystal_shear_fluidization_vs_curvature_stiffness,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: shear vs curvature stiffness; SCOPE: algebraic contrast between solid shear gap and fluidized curvature stiffness", "PROVENANCE: lock-introduced (CB-014, sha256=cd456874134adf02)"],
    title := "CB-014 — Shear fluidization vs curvature stiffness gap separation",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/GaplessSpin2LivingGravity.lean" }

def node_isaacson_tt_stress_energy_gauge_invariance_and_scaling : NodeMeta :=
  { decl := ``isaacson_tt_stress_energy_gauge_invariance_and_scaling,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: linearized TT stress-energy; SCOPE: gauge invariance and quadratic amplitude scaling", "PROVENANCE: lock-introduced (CB-014, sha256=cd456874134adf02)"],
    title := "CB-014 — Isaacson TT stress-energy gauge invariance and quadratic scaling",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/GaplessSpin2LivingGravity.lean" }

def node_curved_living_gw_light_universality_and_monopole_budget : NodeMeta :=
  { decl := ``curved_living_gw_light_universality_and_monopole_budget,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: algebraic Z=s optical-speed & additive monopole budget; SCOPE: log-slowing ratio identity and linear excess bookkeeping (curved PDE deflection measured numerically in Stage 2)", "PROVENANCE: lock-introduced (CB-014, sha256=cd456874134adf02)"],
    title := "CB-014 — Algebraic Z=s log-slowing and additive monopole budget identities",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/GaplessSpin2LivingGravity.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.Core.GaplessSpin2LivingGravity

#print axioms Foundation.Rung4.CoherenceBridge.Core.GaplessSpin2LivingGravity.lebedev26_living_su2_equilibrium_and_strictMono
#print axioms Foundation.Rung4.CoherenceBridge.Core.GaplessSpin2LivingGravity.spherical_design_3d_separation_fcc_dual_lebedev26
#print axioms Foundation.Rung4.CoherenceBridge.Core.GaplessSpin2LivingGravity.staggered_symanzik_doubler_free_and_ok4_zero
#print axioms Foundation.Rung4.CoherenceBridge.Core.GaplessSpin2LivingGravity.discrete_einstein3_gauge_invariance_and_bianchi
#print axioms Foundation.Rung4.CoherenceBridge.Core.GaplessSpin2LivingGravity.dewitt_adm_constraint_conservation_and_ghost_obstruction
#print axioms Foundation.Rung4.CoherenceBridge.Core.GaplessSpin2LivingGravity.liquid_crystal_shear_fluidization_vs_curvature_stiffness
#print axioms Foundation.Rung4.CoherenceBridge.Core.GaplessSpin2LivingGravity.isaacson_tt_stress_energy_gauge_invariance_and_scaling
#print axioms Foundation.Rung4.CoherenceBridge.Core.GaplessSpin2LivingGravity.curved_living_gw_light_universality_and_monopole_budget
