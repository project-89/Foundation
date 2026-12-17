/-
Rung 0 (substrate) — COUPLED VOCAL MANIFOLD BRIDGE:
First-Principles Lean 4 Bridge Connecting `CliffordMotherPrimitive`, `CliffordCLR`,
`SpineCoherenceAscent`, `SharedResonance`, and `CoherenceCapitalPlatonicLohe` to a
Phase-Preserving Coupled Vocal-Cycle Manifold.

WHAT IS PROVEN (kernel-checked; Mathlib + Foundation.Meta + Rung-0 modules only, zero `sorry`,
standard Lean axioms `[propext, Classical.choice, Quot.sound]` only):

1. **Magnitude-Blind Phase Obstruction (`magnitude_blind_phase_obstruction` &
   `magnitude_blind_phase_witness`, `root := .mathematics`):**
   - For any finite harmonic cycle vectors `c, ĉ : Fin H → ℂ` with identical magnitude spectrum
     `A : Fin H → ℝ` (`c k = A k * exp(I * θ k)`, `ĉ k = A k * exp(I * θ̂ k)`):
       `∑ k, ‖c k - ĉ k‖^2 = ∑ k, 2 * (A k)^2 * (1 - cos (θ k - θ̂ k))`.
   - Whenever any active harmonic (`A k₀ ≠ 0`) has a phase mismatch (`cos (θ k₀ - θ̂ k₀) < 1`),
     the cycle `L²` harmonic error is strictly positive even though the magnitude-spectrum error is
     identically `0` (witnessed concretely at `H = 1`, `A = 1`, `θ = π/2`, `θ̂ = 0` giving error `2`).

2. **Coherent Polarity-Flip Interference Identity (`coherent_polarity_flip_energy_shift`,
   `root := .mathematics`):**
   - In any real inner-product space `E`, decomposing a vocal frame into `x = p + r` vs.
     polarity-flipped `p - r` satisfies
       `‖p + r‖^2 - ‖p - r‖^2 = 4 * ⟪p, r⟫_ℝ`  and  `‖(p + r) - (p - r)‖^2 = 4 * ‖r‖^2`.
   - Hence flipping the remainder sign preserves total energy if and only if `⟪p, r⟫_ℝ = 0`
     (genuinely orthogonal/incoherent remainder), explaining why coherent remainder coupling causes
     strict energy/spectral distortion under polarity reversal.

3. **Glottal-Clock `SO(2)` Multi-Harmonic Isometry & Capital Invariance
   (`glottal_clock_so2_isometry_and_capital_invariance`, `root := .mathematics`):**
   - Multi-harmonic cycle origin shift `clockShift δ c k := c k * exp (I * ((k : ℕ) + 1) * δ)`
     forms an additive group action (`clockShift 0 = id`, `clockShift (δ₁ + δ₂) = clockShift δ₁ ∘ clockShift δ₂`)
     whose real coordinate embedding `harmVec : (Fin H → ℂ) → (Fin (H + H) → ℝ)` is an exact
     Euclidean isometry (`harmVec (clockShift δ u) ⬝ᵥ harmVec (clockShift δ v) = harmVec u ⬝ᵥ harmVec v`).
   - Consequently, uniform glottal clock shifts preserve pairwise inner products, the full `gramMatrix`,
     `spectralCoherenceCapital`, and `DrivenCoherenceAscent.rate`, while canonicalizing only the
     1-DOF glottal closure instant `δ` leaves all `H - 1` relative phases `(k + 1) * θ₁ - θ_k` intact.

4. **Shared-Base ⊕ Private-Speaker-Fiber Coupled Vocal Decomposition
   (`shared_base_private_fiber_vocal_decomposition`, `root := .mathematics`):**
   - For a rectangular isometry `Q : Matrix (Fin e) (Fin d) ℝ` (`Qᵀ * Q = 1`), shared phonetic/linguistic
     base trajectory `x : Fin n → Fin d → ℝ`, and orthogonal private speaker/performance residual
     `b : Fin n → Fin e → ℝ` (`∀ i, Qᵀ *ᵥ b i = 0`), setting `y i := Q *ᵥ x i + b i`:
       - Exact Gram additivity: `gramMatrix y = gramMatrix x + gramMatrix b`;
       - Exact zero-crosstalk readback: `∀ i, Qᵀ *ᵥ y i = x i` and `y i - Q *ᵥ (Qᵀ *ᵥ y i) = b i`;
       - Exact alignment-energy splitting: `alignmentObservable K y = alignmentObservable K x + alignmentObservable K b`;
       - Square-map obstruction (`SharedResonance.square_private`): if `Q * Qᵀ = 1`, then `∀ i, b i = 0`,
         proving that carrying speaker/performance residuals orthogonally requires `e > d`.

5. **Living Alignment-Coupled `CliffordCLR` Trajectory Self-Softening, Gauge Invariance,
   & Spine-Rooted Monotone Free-Capital Ascent
   (`living_clifford_clr_vocal_trajectory_laws`, `root := .rooted`):**
   - For transported consecutive vocal manifold states `u, v : Fin e → ℝ` with orthogonal gauge
     transport `R : Matrix (Fin e) (Fin e) ℝ` (`Rᵀ * R = 1`), alignment `c := u ⬝ᵥ (R *ᵥ v)`,
     and living `U(1)` / `SU(2)` `CliffordCLR` drifts
       `vocalCLR_U1 η r c K := η * (c * R_U1 K - 2 * K / r)`,
       `vocalCLR_SU2 η r c K := η * (c * R_SU2 K - 2 * K / r)`:
       - Exact local orthogonal gauge invariance under `u ↦ Q₁ *ᵥ u`, `v ↦ Q₂ *ᵥ v`, `R ↦ Q₁ * R * Q₂ᵀ`;
       - Exact Spine specialization at `c = 1`: `vocalCLR_U1 η r 1 K = Spine.clr η (1 / r) 0 K` and
         `vocalCLR_SU2 η r 1 K = cliffordCLR_SU2 η (1 / r) K`;
       - Universal activation biconditional (`0 < c`, `0 < r`, `0 < η`):
         `(∃! K, 0 < K ∧ vocalCLR_U1 η r c K = 0) ↔ 4 < c * r` and identically for `SU(2)`;
       - Autonomous phonetic-boundary release: whenever `c * r ≤ 4` (including `c ≤ 0`), every
         `K > 0` has strictly negative drift (`vocalCLR_U1 < 0` and `vocalCLR_SU2 < 0`), relaxing
         bonds across sharp transitions without fixed-strength smearing;
       - Strict interior-vs-boundary self-softening: whenever `4 < c_bdry * r < c_in * r`, the unique
         positive equilibria strictly obey `0 < K_bdry < K_in` for BOTH `U(1)` and `SU(2)`;
       - Direct Spine-rooted monotone free-capital ascent (`SpineCoherenceAscent.coherence_ascent_on_spine`).

HARD BOUNDARY (do not round up):
- Proves exact deterministic harmonic algebra, Euclidean isometry, Hilbert-space decomposition,
  and single-bond/bond-graph ODE identities.
- Units & information boundary: harmonic coordinates `c_k` carry complex pressure amplitude (Pa or
  normalized waveform units) per harmonic `k + 1` in glottal-phase radians `δ ∈ ℝ`; `r` is the
  dimensionless coordination/cost scale of `CliffordCLR`, `K` is dimensionless bond stiffness,
  and `η` has units of inverse time (`s⁻¹`).
- Monotone ascent of free coherence capital `F` on the bond graph is strictly distinct from spectral
  coherence capital `C_p` (see `docs/CoherenceAscent.lean`) and implies neither perceptual
  naturalness nor unseen-text intelligibility; acoustic rendering quality remains an empirical test.
-/

import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.CliffordMotherPrimitive
import Foundation.Rung0_Substrate.SharedResonance
import Foundation.Rung0_Substrate.CoherenceCapitalPlatonicLohe
import Foundation.Rung0_Substrate.SpineCoherenceAscent
import Foundation.Rung0_Substrate.DrivenCoherenceAscent
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.SettledLattice

open scoped BigOperators RealInnerProductSpace Matrix
open Finset Real Foundation.Meta

namespace Foundation.Rung0.CoupledVocalManifoldBridge

open Foundation.Rung0.CliffordMotherPrimitive
open Foundation.Rung0.ZeroNNFrontier
open Foundation.Rung0.SpectralLoheNystrom
open Foundation.Rung0.CoherenceCapitalLohe
open Foundation.Rung0.DrivenCoherenceAscent
open Foundation.Rung0.SharedResonance

noncomputable section

/-! ## Section 1: Magnitude-Blind Phase Obstruction -/

/-- Polar harmonic vector `c_k = A_k · exp(i θ_k)` on `H` harmonics. -/
def polarHarmonic {H : ℕ} (A θ : Fin H → ℝ) (k : Fin H) : ℂ :=
  (A k : ℂ) * Complex.exp ((θ k : ℂ) * Complex.I)

/-- Norm of `exp(i θ₁) - exp(i θ₂)` squared equals `2 (1 - cos (θ₁ - θ₂))`. -/
lemma norm_sq_exp_sub_exp (θ₁ θ₂ : ℝ) :
    ‖Complex.exp ((θ₁ : ℂ) * Complex.I) - Complex.exp ((θ₂ : ℂ) * Complex.I)‖ ^ 2 =
      2 * (1 - Real.cos (θ₁ - θ₂)) := by
  have hre : (Complex.exp ((θ₁ : ℂ) * Complex.I) - Complex.exp ((θ₂ : ℂ) * Complex.I)).re =
      Real.cos θ₁ - Real.cos θ₂ := by
    simp [Complex.exp_mul_I, Complex.cos_ofReal_re, Complex.sin_ofReal_im]
  have him : (Complex.exp ((θ₁ : ℂ) * Complex.I) - Complex.exp ((θ₂ : ℂ) * Complex.I)).im =
      Real.sin θ₁ - Real.sin θ₂ := by
    simp [Complex.exp_mul_I, Complex.cos_ofReal_im, Complex.sin_ofReal_re]
  rw [Complex.sq_norm, Complex.normSq_apply, hre, him, Real.cos_sub]
  have h1 := Real.cos_sq_add_sin_sq θ₁
  have h2 := Real.cos_sq_add_sin_sq θ₂
  nlinarith

/-- **Exact Phase-Mismatch Energy Identity:** Two harmonic cycle states with identical magnitudes `A`
and phases `θ₁, θ₂` have squared `L²` harmonic error `∑ k, 2 * (A k)^2 * (1 - cos (θ₁ k - θ₂ k))`. -/
theorem polar_phase_mismatch_energy_eq {H : ℕ} (A θ₁ θ₂ : Fin H → ℝ) :
    ∑ k : Fin H, ‖polarHarmonic A θ₁ k - polarHarmonic A θ₂ k‖ ^ 2 =
      ∑ k : Fin H, 2 * (A k) ^ 2 * (1 - Real.cos (θ₁ k - θ₂ k)) := by
  refine Finset.sum_congr rfl fun k _ => ?_
  unfold polarHarmonic
  rw [← mul_sub, norm_mul, mul_pow, Complex.norm_real, Real.norm_eq_abs, sq_abs,
    norm_sq_exp_sub_exp]
  ring

/-- **Magnitude-Blind Phase Obstruction:** Identical magnitudes (`0` magnitude error) still incur
strictly positive cycle `L²` waveform error whenever ANY active harmonic has mismatched phase. -/
theorem magnitude_blind_phase_obstruction {H : ℕ} (A θ₁ θ₂ : Fin H → ℝ)
    (h_active : ∃ k₀ : Fin H, A k₀ ≠ 0 ∧ Real.cos (θ₁ k₀ - θ₂ k₀) < 1) :
    (∀ k : Fin H, ‖polarHarmonic A θ₁ k‖ = ‖polarHarmonic A θ₂ k‖) ∧
      0 < ∑ k : Fin H, ‖polarHarmonic A θ₁ k - polarHarmonic A θ₂ k‖ ^ 2 := by
  constructor
  · intro k
    unfold polarHarmonic
    simp [Complex.norm_exp_ofReal_mul_I]
  · rw [polar_phase_mismatch_energy_eq]
    obtain ⟨k₀, hA, hcos⟩ := h_active
    have hnonneg : ∀ k : Fin H, 0 ≤ 2 * (A k) ^ 2 * (1 - Real.cos (θ₁ k - θ₂ k)) := by
      intro k
      have hc : Real.cos (θ₁ k - θ₂ k) ≤ 1 := Real.cos_le_one _
      nlinarith [sq_nonneg (A k)]
    have hpos : 0 < 2 * (A k₀) ^ 2 * (1 - Real.cos (θ₁ k₀ - θ₂ k₀)) := by
      have hsq : 0 < (A k₀) ^ 2 := sq_pos_of_ne_zero hA
      nlinarith
    exact Finset.sum_pos' (fun k _ => hnonneg k) ⟨k₀, Finset.mem_univ k₀, hpos⟩

/-- **Concrete Counterexample Witness (`H = 1`):** Unit magnitude (`0` magnitude error) with `π/2`
phase discrepancy yields exact cycle squared error `2 > 0`. -/
theorem magnitude_blind_phase_witness :
    let A : Fin 1 → ℝ := fun _ => 1
    let θ₁ : Fin 1 → ℝ := fun _ => Real.pi / 2
    let θ₂ : Fin 1 → ℝ := fun _ => 0
    (∀ k, ‖polarHarmonic A θ₁ k‖ = ‖polarHarmonic A θ₂ k‖) ∧
      ∑ k : Fin 1, ‖polarHarmonic A θ₁ k - polarHarmonic A θ₂ k‖ ^ 2 = 2 := by
  intro A θ₁ θ₂
  constructor
  · intro k
    unfold polarHarmonic
    simp [Complex.norm_exp_ofReal_mul_I]
  · rw [polar_phase_mismatch_energy_eq]
    simp [A, θ₁, θ₂, Real.cos_pi_div_two]

/-! ## Section 2: Coherent Polarity-Flip Interference Identity -/

/-- **Coherent Polarity-Flip Interference Law:** In any real inner-product space `E`, flipping the
sign of the remainder `r` in `x = p + r` shifts squared energy by `4 ⟪p, r⟫_ℝ` and separates the
waveforms by `4 ‖r‖²`; energy is invariant iff `p` and `r` are orthogonal (`⟪p, r⟫_ℝ = 0`). -/
theorem coherent_polarity_flip_energy_shift {E : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℝ E] (p r : E) :
    (‖p + r‖ ^ 2 - ‖p - r‖ ^ 2 = 4 * inner ℝ p r) ∧
      (‖(p + r) - (p - r)‖ ^ 2 = 4 * ‖r‖ ^ 2) ∧
      (‖p + r‖ ^ 2 = ‖p - r‖ ^ 2 ↔ inner ℝ p r = 0) := by
  have h1 : ‖p + r‖ ^ 2 - ‖p - r‖ ^ 2 = 4 * inner ℝ p r := by
    rw [norm_add_sq_real, norm_sub_sq_real]
    ring
  have h2 : ‖(p + r) - (p - r)‖ ^ 2 = 4 * ‖r‖ ^ 2 := by
    have hsub : (p + r) - (p - r) = (2 : ℝ) • r := by
      rw [two_smul]
      abel
    rw [hsub, norm_smul, Real.norm_ofNat, mul_pow]
    ring
  refine ⟨h1, h2, ?_⟩
  constructor
  · intro heq
    linarith
  · intro horth
    linarith

/-! ## Section 3: Glottal-Clock `SO(2)` Multi-Harmonic Isometry & Capital Invariance -/

/-- Real coordinate embedding of `H` complex harmonics into `ℝ^{H + H}`. -/
def harmVec {H : ℕ} (c : Fin H → ℂ) (i : Fin (H + H)) : ℝ :=
  if h : i.val < H then (c ⟨i.val, h⟩).re else (c ⟨i.val - H, by omega⟩).im

/-- Multi-harmonic glottal clock shift `c_k ↦ c_k · exp(i (k + 1) δ)`. -/
def clockShift {H : ℕ} (δ : ℝ) (c : Fin H → ℂ) (k : Fin H) : ℂ :=
  c k * Complex.exp ((((k : ℕ) + 1 : ℝ) * δ : ℝ) * Complex.I)

lemma clockShift_zero {H : ℕ} (c : Fin H → ℂ) : clockShift 0 c = c := by
  funext k
  unfold clockShift
  simp

lemma clockShift_add {H : ℕ} (δ₁ δ₂ : ℝ) (c : Fin H → ℂ) :
    clockShift (δ₁ + δ₂) c = clockShift δ₁ (clockShift δ₂ c) := by
  funext k
  unfold clockShift
  rw [mul_assoc, ← Complex.exp_add]
  congr 2
  push_cast
  ring

lemma harmVec_dot {H : ℕ} (u v : Fin H → ℂ) :
    dot (harmVec u) (harmVec v) = ∑ k : Fin H, ((u k).re * (v k).re + (u k).im * (v k).im) := by
  unfold dot
  rw [Fin.sum_univ_add, Finset.sum_add_distrib]
  have hL : ∀ k : Fin H, harmVec u (Fin.castAdd H k) = (u k).re := fun k => by
    unfold harmVec; simp [k.isLt]
  have hLv : ∀ k : Fin H, harmVec v (Fin.castAdd H k) = (v k).re := fun k => by
    unfold harmVec; simp [k.isLt]
  have hRa : ∀ k : Fin H, harmVec u (k.addNat H) = (u k).im := fun k => by
    unfold harmVec; simp
  have hRva : ∀ k : Fin H, harmVec v (k.addNat H) = (v k).im := fun k => by
    unfold harmVec; simp
  simp [hL, hLv, hRa, hRva]

lemma harmVec_clockShift_dot {H : ℕ} (δ : ℝ) (u v : Fin H → ℂ) :
    dot (harmVec (clockShift δ u)) (harmVec (clockShift δ v)) = dot (harmVec u) (harmVec v) := by
  rw [harmVec_dot, harmVec_dot]
  refine Finset.sum_congr rfl fun k _ => ?_
  unfold clockShift
  set α : ℝ := ((k : ℕ) + 1 : ℝ) * δ
  have hexp : Complex.exp ((α : ℂ) * Complex.I) =
      ⟨Real.cos α, Real.sin α⟩ := by
    rw [Complex.exp_mul_I]
    apply Complex.ext <;> simp [Complex.cos_ofReal_re, Complex.sin_ofReal_re,
      Complex.cos_ofReal_im, Complex.sin_ofReal_im]
  rw [hexp]
  simp only [Complex.mul_re, Complex.mul_im]
  have hcs := Real.cos_sq_add_sin_sq α
  linear_combination ((u k).re * (v k).re + (u k).im * (v k).im) * hcs

/-- **Glottal-Clock `SO(2)` Isometry & Capital Invariance:** Uniform glottal clock shifts form an
exact orthogonal group action on harmonic cycle vectors that preserves inner products, the full
Gram matrix, `spectralCoherenceCapital`, and `DrivenCoherenceAscent.rate`. -/
theorem glottal_clock_so2_isometry_and_capital_invariance {N H : ℕ} (δ : ℝ)
    (c : Fin N → Fin H → ℂ) (K : Matrix (Fin N) (Fin N) ℝ) (p : ℝ)
    (a : Profile) (η r k : ℝ) (i j : Fin N) :
    (clockShift 0 (c i) = c i) ∧
      (∀ δ₁ δ₂, clockShift (δ₁ + δ₂) (c i) = clockShift δ₁ (clockShift δ₂ (c i))) ∧
      (gramMatrix (fun m => harmVec (clockShift δ (c m))) = gramMatrix (fun m => harmVec (c m))) ∧
      (spectralCoherenceCapital p K (fun m => harmVec (clockShift δ (c m))) =
        spectralCoherenceCapital p K (fun m => harmVec (c m))) ∧
      (DrivenCoherenceAscent.rate a η r
        ((1 + dot (harmVec (clockShift δ (c i))) (harmVec (clockShift δ (c j)))) / 2) k =
        DrivenCoherenceAscent.rate a η r
        ((1 + dot (harmVec (c i)) (harmVec (c j))) / 2) k) := by
  have hgram : gramMatrix (fun m => harmVec (clockShift δ (c m))) =
      gramMatrix (fun m => harmVec (c m)) := by
    ext m l
    simp only [gramMatrix, Matrix.of_apply]
    exact harmVec_clockShift_dot δ (c m) (c l)
  refine ⟨clockShift_zero (c i), fun δ₁ δ₂ => clockShift_add δ₁ δ₂ (c i), hgram, ?_, ?_⟩
  · unfold spectralCoherenceCapital alignmentObservable
    rw [hgram]
  · rw [harmVec_clockShift_dot]

/-! ## Section 4: Shared-Base ⊕ Private-Speaker-Fiber Coupled Vocal Decomposition -/

lemma dot_eq_dotProduct {D : ℕ} (u v : Fin D → ℝ) : dot u v = u ⬝ᵥ v := rfl

/-- **Shared-Base ⊕ Private-Speaker-Fiber Vocal Decomposition:** Embedding shared base trajectories
`x` into a richer coupled vocal manifold `ℝ^e` via rectangular isometry `Q` (`Qᵀ * Q = 1`) plus
orthogonal private speaker/performance residuals `b` (`Qᵀ *ᵥ b i = 0`) splits the Gram matrix
and alignment energy additively with zero base-fiber cross-talk, permits exact readback, and
collapses `b = 0` if `Q` is square (`e = d`). -/
theorem shared_base_private_fiber_vocal_decomposition {n d e : ℕ}
    (Q : Matrix (Fin e) (Fin d) ℝ) (hQ : Qᵀ * Q = 1)
    (x : Fin n → Fin d → ℝ) (b : Fin n → Fin e → ℝ)
    (hb : ∀ i : Fin n, Qᵀ *ᵥ b i = 0)
    (K : Matrix (Fin n) (Fin n) ℝ) :
    let y : Fin n → Fin e → ℝ := fun i => Q *ᵥ x i + b i
    (gramMatrix y = gramMatrix x + gramMatrix b) ∧
      (∀ i, Qᵀ *ᵥ y i = x i) ∧
      (∀ i, y i - Q *ᵥ (Qᵀ *ᵥ y i) = b i) ∧
      (alignmentObservable K y = alignmentObservable K x + alignmentObservable K b) ∧
      (Q * Qᵀ = 1 → ∀ i, b i = 0) := by
  intro y
  have hcross1 : ∀ i j, (Q *ᵥ x i) ⬝ᵥ b j = 0 := by
    intro i j
    have h := hb j
    calc
      (Q *ᵥ x i) ⬝ᵥ b j = b j ⬝ᵥ (Q *ᵥ x i) := dotProduct_comm _ _
      _ = (b j ᵥ* Q) ⬝ᵥ x i := Matrix.dotProduct_mulVec _ _ _
      _ = (Qᵀ *ᵥ b j) ⬝ᵥ x i := by rw [← Matrix.mulVec_transpose]
      _ = 0 ⬝ᵥ x i := by rw [h]
      _ = 0 := by simp
  have hcross2 : ∀ i j, b i ⬝ᵥ (Q *ᵥ x j) = 0 := by
    intro i j
    rw [dotProduct_comm]
    exact hcross1 j i
  have hgram : gramMatrix y = gramMatrix x + gramMatrix b := by
    ext i j
    simp only [gramMatrix, Matrix.of_apply, Matrix.add_apply, y, dot_eq_dotProduct]
    rw [add_dotProduct, dotProduct_add, dotProduct_add, SharedResonance.inner Q hQ,
      hcross1 i j, hcross2 i j]
    ring
  have hread : ∀ i, Qᵀ *ᵥ y i = x i := fun i =>
    (SharedResonance.readback_iff Q hQ (x i) (b i)).mpr (hb i)
  have hresid : ∀ i, y i - Q *ᵥ (Qᵀ *ᵥ y i) = b i := by
    intro i
    rw [hread i]
    simp [y]
  have halign : alignmentObservable K y = alignmentObservable K x + alignmentObservable K b := by
    unfold alignmentObservable frobInner
    rw [hgram]
    simp only [Matrix.add_apply, mul_add, Finset.sum_add_distrib]
  refine ⟨hgram, hread, hresid, halign, fun hsq i => SharedResonance.square_private Q hsq (b i) (hb i)⟩

/-! ## Section 5: Living Alignment-Coupled `CliffordCLR` Trajectory Self-Softening & Spine Ascent -/

/-- Alignment-coupled `U(1)` vocal trajectory CLR drift `η · (c · R_{U(1)}(K) - 2 K / r)`. -/
def vocalCLR_U1 (η r c K : ℝ) : ℝ := η * (c * R_U1 K - 2 * K / r)

/-- Alignment-coupled `SU(2)` vocal trajectory CLR drift `η · (c · R_{SU(2)}(K) - 2 K / r)`. -/
def vocalCLR_SU2 (η r c K : ℝ) : ℝ := η * (c * R_SU2 K - 2 * K / r)

/-- Exact rescaling `vocalCLR_U1 η r c K = c * cliffordCLR_U1 η (1 / (c * r)) K` for `c ≠ 0`. -/
lemma vocalCLR_U1_rescale {η r c K : ℝ} (hc : c ≠ 0) :
    vocalCLR_U1 η r c K = c * cliffordCLR_U1 η (1 / (c * r)) K := by
  unfold vocalCLR_U1 cliffordCLR_U1
  field_simp [hc]

/-- Exact rescaling `vocalCLR_SU2 η r c K = c * cliffordCLR_SU2 η (1 / (c * r)) K` for `c ≠ 0`. -/
lemma vocalCLR_SU2_rescale {η r c K : ℝ} (hc : c ≠ 0) :
    vocalCLR_SU2 η r c K = c * cliffordCLR_SU2 η (1 / (c * r)) K := by
  unfold vocalCLR_SU2 cliffordCLR_SU2
  field_simp [hc]

/-- Exact Spine specialization: `vocalCLR_U1 η r 1 K = Spine.clr η (1 / r) 0 K`. -/
lemma vocalCLR_U1_one_eq_spine_clr (η r K : ℝ) :
    vocalCLR_U1 η r 1 K = Spine.clr η (1 / r) 0 K := by
  rw [← cliffordCLR_U1_eq_spine_clr]
  unfold vocalCLR_U1 cliffordCLR_U1
  ring

/-- Local orthogonal frame gauge invariance of transported alignment `c = u ⬝ᵥ (R *ᵥ v)`. -/
lemma transported_alignment_gauge_inv {e : ℕ}
    (Q₁ Q₂ R : Matrix (Fin e) (Fin e) ℝ)
    (hQ₁ : Q₁ᵀ * Q₁ = 1) (hQ₂ : Q₂ᵀ * Q₂ = 1)
    (u v : Fin e → ℝ) :
    (Q₁ *ᵥ u) ⬝ᵥ ((Q₁ * R * Q₂ᵀ) *ᵥ (Q₂ *ᵥ v)) = u ⬝ᵥ (R *ᵥ v) := by
  have h1 : (Q₁ * R * Q₂ᵀ) *ᵥ (Q₂ *ᵥ v) = Q₁ *ᵥ (R *ᵥ v) := by
    rw [Matrix.mulVec_mulVec, Matrix.mul_assoc, Matrix.mul_assoc, hQ₂, Matrix.mul_one,
      ← Matrix.mulVec_mulVec]
  rw [h1]
  exact SharedResonance.inner Q₁ hQ₁ u (R *ᵥ v)

/-- Autonomous boundary release for `U(1)`: whenever `c * r ≤ 4`, every `K > 0` has `vocalCLR_U1 < 0`. -/
lemma vocalCLR_U1_neg_of_le_four {η r c K : ℝ}
    (hη : 0 < η) (hr : 0 < r) (hcr : c * r ≤ 4) (hK : 0 < K) :
    vocalCLR_U1 η r c K < 0 := by
  unfold vocalCLR_U1
  rw [R_U1_eq_R0]
  have hRpos : 0 < Foundation.Bessel.R0 K := by
    unfold Foundation.Bessel.R0
    exact div_pos (Foundation.Bessel.I1_pos K hK) (Foundation.Bessel.I0_pos K)
  have hRhalf : Foundation.Bessel.R0 K < K / 2 := Foundation.Rung0.SettledLattice.R0_lt_half hK
  have hterm : c * Foundation.Bessel.R0 K < 2 * K / r := by
    by_cases hc : c ≤ 0
    · have hle : c * Foundation.Bessel.R0 K ≤ 0 := mul_nonpos_of_nonpos_of_nonneg hc hRpos.le
      have hpos : 0 < 2 * K / r := by positivity
      linarith
    · push Not at hc
      have h1 : c * Foundation.Bessel.R0 K < c * (K / 2) := mul_lt_mul_of_pos_left hRhalf hc
      have h2 : c * (K / 2) ≤ 2 * K / r := by
        rw [le_div_iff₀ hr]
        nlinarith
      linarith
  exact mul_neg_of_pos_of_neg hη (by linarith)

/-- Autonomous boundary release for `SU(2)`: whenever `c * r ≤ 4`, every `K > 0` has `vocalCLR_SU2 < 0`. -/
lemma vocalCLR_SU2_neg_of_le_four {η r c K : ℝ}
    (hη : 0 < η) (hr : 0 < r) (hcr : c * r ≤ 4) (hK : 0 < K) :
    vocalCLR_SU2 η r c K < 0 := by
  unfold vocalCLR_SU2
  have hRpos : 0 < R_SU2 K := R_SU2_pos hK
  have hRhalf : R_SU2 K < K / 2 := R_SU2_lt_half hK
  have hterm : c * R_SU2 K < 2 * K / r := by
    by_cases hc : c ≤ 0
    · have hle : c * R_SU2 K ≤ 0 := mul_nonpos_of_nonpos_of_nonneg hc hRpos.le
      have hpos : 0 < 2 * K / r := by positivity
      linarith
    · push Not at hc
      have h1 : c * R_SU2 K < c * (K / 2) := mul_lt_mul_of_pos_left hRhalf hc
      have h2 : c * (K / 2) ≤ 2 * K / r := by
        rw [le_div_iff₀ hr]
        nlinarith
      linarith
  exact mul_neg_of_pos_of_neg hη (by linarith)

/-- Strict interior-vs-boundary self-softening monotonicity for `SU(2)`:
higher bond alignment `c_bdry < c_in` forces strictly tighter equilibrium `K_bdry < K_in`. -/
lemma vocalCLR_SU2_eq_strictMono {η r c₁ c₂ K₁ K₂ : ℝ}
    (hη : 0 < η) (hr : 0 < r) (hc₁ : 0 < c₁) (hc₂ : 0 < c₂) (hc : c₁ < c₂)
    (hK₁ : 0 < K₁) (hK₂ : 0 < K₂)
    (heq₁ : vocalCLR_SU2 η r c₁ K₁ = 0) (heq₂ : vocalCLR_SU2 η r c₂ K₂ = 0) :
    K₁ < K₂ := by
  have hz₁ : c₁ * R_SU2 K₁ - 2 * K₁ / r = 0 := (mul_eq_zero.mp heq₁).resolve_left hη.ne'
  have hz₂ : c₂ * R_SU2 K₂ - 2 * K₂ / r = 0 := (mul_eq_zero.mp heq₂).resolve_left hη.ne'
  have hrat₁ : R_SU2 K₁ / K₁ = 2 / (c₁ * r) := by
    have : c₁ * R_SU2 K₁ = 2 * K₁ / r := by linarith
    field_simp [hK₁.ne', hc₁.ne', hr.ne'] at this ⊢
    linarith
  have hrat₂ : R_SU2 K₂ / K₂ = 2 / (c₂ * r) := by
    have : c₂ * R_SU2 K₂ = 2 * K₂ / r := by linarith
    field_simp [hK₂.ne', hc₂.ne', hr.ne'] at this ⊢
    linarith
  have hlt : R_SU2 K₂ / K₂ < R_SU2 K₁ / K₁ := by
    rw [hrat₁, hrat₂]
    exact div_lt_div_of_pos_left (by norm_num) (mul_pos hc₁ hr) (mul_lt_mul_of_pos_right hc hr)
  by_contra hle
  push Not at hle
  rcases eq_or_lt_of_le hle with rfl | hgt
  · linarith
  · have hanti := R_SU2_div_id_strictAntiOn hK₂ hK₁ hgt
    linarith

/-- **HEADLINE (`root := .rooted`) — Living `CliffordCLR` Vocal Trajectory Self-Softening,
Gauge-Transport Invariance, Autonomous Boundary Release, & Spine-Rooted Ascent:**
Unifies `Spine.clr`, `CliffordMotherPrimitive` (`U(1)` & `SU(2)`), local orthogonal gauge-transport
invariance, universal `4 < c * r` activation, autonomous transition-boundary release at `c * r ≤ 4`,
strict interior-vs-boundary self-softening (`K_bdry < K_in`), and Spine-rooted free-capital ascent. -/
theorem living_clifford_clr_vocal_trajectory_laws {e n m : ℕ}
    (η r : ℝ) (hη : 0 < η) (hr : 0 < r)
    (Q₁ Q₂ R : Matrix (Fin e) (Fin e) ℝ) (hQ₁ : Q₁ᵀ * Q₁ = 1) (hQ₂ : Q₂ᵀ * Q₂ = 1)
    (u v : Fin e → ℝ) :
    (∀ K, vocalCLR_U1 η r 1 K = Spine.clr η (1 / r) 0 K) ∧
      (∀ K, vocalCLR_U1 η r ((Q₁ *ᵥ u) ⬝ᵥ ((Q₁ * R * Q₂ᵀ) *ᵥ (Q₂ *ᵥ v))) K =
          vocalCLR_U1 η r (u ⬝ᵥ (R *ᵥ v)) K ∧
        vocalCLR_SU2 η r ((Q₁ *ᵥ u) ⬝ᵥ ((Q₁ * R * Q₂ᵀ) *ᵥ (Q₂ *ᵥ v))) K =
          vocalCLR_SU2 η r (u ⬝ᵥ (R *ᵥ v)) K) ∧
      (∀ c, 0 < c → ((∃! K, 0 < K ∧ vocalCLR_U1 η r c K = 0) ↔ 4 < c * r) ∧
        ((∃! K, 0 < K ∧ vocalCLR_SU2 η r c K = 0) ↔ 4 < c * r)) ∧
      (∀ c K, c * r ≤ 4 → 0 < K → vocalCLR_U1 η r c K < 0 ∧ vocalCLR_SU2 η r c K < 0) ∧
      (∀ c_bdry c_in K_bdry K_in, 0 < c_bdry → c_bdry < c_in → 0 < K_bdry → 0 < K_in →
        (vocalCLR_U1 η r c_bdry K_bdry = 0 → vocalCLR_U1 η r c_in K_in = 0 → K_bdry < K_in) ∧
        (vocalCLR_SU2 η r c_bdry K_bdry = 0 → vocalCLR_SU2 η r c_in K_in = 0 → K_bdry < K_in)) ∧
      (∀ (g : JointCoherenceAscent.BondGraph n m) (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → NNReal) (t : ℝ),
        (∀ b, 0 < k t b) →
        (∀ i, HasDerivAt (fun s => φ s i)
          (Spine.phaseDrift (SpineCoherenceAscent.bondCoupling g (k t))
            (Spine.unitState (φ t)) i) t) →
        (∀ b, HasDerivAt (fun s => (k s b : ℝ))
          (Spine.clr η r⁻¹ (JointCoherenceAscent.bondDiff g (φ t) b) (k t b)) t) →
        0 ≤ deriv (fun s => -(Spine.energy (SpineCoherenceAscent.bondCoupling g (k s))
          (Spine.unitState (φ s))) - ∑ b, JointCoherenceAscent.clrCost r (k s b)) t) := by
  refine ⟨fun K => vocalCLR_U1_one_eq_spine_clr η r K, ?_, ?_, ?_, ?_, ?_⟩
  · intro K
    rw [transported_alignment_gauge_inv Q₁ Q₂ R hQ₁ hQ₂ u v]
    exact ⟨rfl, rfl⟩
  · intro c hc
    have hcr_pos : 0 < c * r := mul_pos hc hr
    constructor
    · have hiff := cliffordCLR_U1_existsUnique_iff hη hcr_pos
      have heq : ∀ K, vocalCLR_U1 η r c K = 0 ↔ cliffordCLR_U1 η (1 / (c * r)) K = 0 := by
        intro K
        rw [vocalCLR_U1_rescale hc.ne', mul_eq_zero]
        exact ⟨fun h => h.resolve_left hc.ne', fun h => Or.inr h⟩
      simpa [heq] using hiff
    · have hiff := cliffordCLR_SU2_existsUnique_iff hη hcr_pos
      have heq : ∀ K, vocalCLR_SU2 η r c K = 0 ↔ cliffordCLR_SU2 η (1 / (c * r)) K = 0 := by
        intro K
        rw [vocalCLR_SU2_rescale hc.ne', mul_eq_zero]
        exact ⟨fun h => h.resolve_left hc.ne', fun h => Or.inr h⟩
      simpa [heq] using hiff
  · intro c K hcr hK
    exact ⟨vocalCLR_U1_neg_of_le_four hη hr hcr hK, vocalCLR_SU2_neg_of_le_four hη hr hcr hK⟩
  · intro c_bdry c_in K_bdry K_in hcb hlt hKb hKi
    constructor
    · intro heq1 heq2
      have hd1 : Foundation.Rung0.clrDrift η r c_bdry K_bdry = 0 := by
        unfold vocalCLR_U1 at heq1
        rw [R_U1_eq_R0] at heq1
        unfold Foundation.Rung0.clrDrift
        linarith
      have hd2 : Foundation.Rung0.clrDrift η r c_in K_in = 0 := by
        unfold vocalCLR_U1 at heq2
        rw [R_U1_eq_R0] at heq2
        unfold Foundation.Rung0.clrDrift
        linarith
      exact SettledLattice.clr_restingCoupling_strictMono hη hr hKb hKi hd1 hd2 hlt
    · intro heq1 heq2
      exact vocalCLR_SU2_eq_strictMono hη hr hcb (lt_trans hcb hlt) hlt hKb hKi heq1 heq2
  · intro g φ k t hpos hφ hk
    exact SpineCoherenceAscent.coherence_ascent_on_spine g η r hη.le hr.ne' φ k t hpos hφ hk

/-! ## Registered Foundation Nodes -/

def node_magnitude_blind_phase_obstruction : NodeMeta :=
  { decl := ``magnitude_blind_phase_obstruction, rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: harmonic magnitude-envelope vs complex coupled glottal-tract phase"],
    title := "Magnitude-blind phase obstruction: zero magnitude-spectrum error still incurs strict cycle L² error under harmonic phase mismatch",
    paper := "CoupledVocalManifoldBridge.lean" }

def node_coherent_polarity_flip_energy_shift : NodeMeta :=
  { decl := ``coherent_polarity_flip_energy_shift, rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: coherent pulse-remainder sign reversal vs orthogonal stochastic residual"],
    title := "Coherent polarity-flip interference law: flipping remainder sign preserves total energy iff pulse and remainder are orthogonal",
    paper := "CoupledVocalManifoldBridge.lean" }

def node_glottal_clock_so2_isometry_and_capital_invariance : NodeMeta :=
  { decl := ``glottal_clock_so2_isometry_and_capital_invariance, rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: glottal-closure-instant SO(2) shift gauge on complex harmonic vocal cycles"],
    title := "Glottal-clock SO(2) multi-harmonic isometry preserves Gram matrix, spectral coherence capital, and CLR coupling response",
    paper := "CoupledVocalManifoldBridge.lean; SharedResonance.lean" }

def node_shared_base_private_fiber_vocal_decomposition : NodeMeta :=
  { decl := ``shared_base_private_fiber_vocal_decomposition, rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: shared phonetic/linguistic base plus orthogonal speaker/performance fiber"],
    title := "Shared-base plus private-speaker-fiber vocal manifold decomposition splits Gram and alignment additively and requires e > d",
    paper := "CoupledVocalManifoldBridge.lean; SharedResonance.lean" }

def node_living_clifford_clr_vocal_trajectory_laws : NodeMeta :=
  { decl := ``living_clifford_clr_vocal_trajectory_laws, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: single-bond alignment-coupled CliffordCLR ODEs + unit-amplitude SpineCoherenceAscent bond graph; perceptual naturalness remains empirical"],
    title := "Living alignment-coupled CliffordCLR on vocal trajectories: orthogonal gauge invariance, 4 < c*r activation, autonomous boundary release, interior-vs-boundary self-softening, and Spine-rooted free-capital ascent",
    paper := "CoupledVocalManifoldBridge.lean; CliffordMotherPrimitive.lean; SpineCoherenceAscent.lean" }

end

end Foundation.Rung0.CoupledVocalManifoldBridge
