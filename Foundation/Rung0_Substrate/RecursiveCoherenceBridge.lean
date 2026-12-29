/-
Rung 0 (substrate) — THE RECURSIVE COHERENCE BRIDGE:
TWO-OSCILLATOR SPECTRAL-FREE DIFFERENTIATION BIFURCATION & LIVING POLARITY,
EXACT RECURSIVE GAUGE-TRANSPORTED DIVERSITY DECOMPOSITION (ARBITRARY FINITE TREES),
GAUGE-AWARE SPECTRAL-FREE COEXISTENCE & DUAL-SECTOR RECURSIVE PARTICIPATION
("THE PRODUCT OF THE PROCESS BECOMES A PARTICIPANT IN THE PROCESS"),
LOCAL-VS-GLOBAL PHYSICAL-FRAME & GAUGE-IRREDUCIBLE HOLONOMY BOUNDARIES,
CONCRETE PASSIVE-VS-GAUGE-COUPLED BOND/AMBIENT-FIELD WITNESS, AND BOUNDED AUTONOMOUS SETTLING BOUNDARY.

Formalizes `docs/RECURSIVE_COHERENCE_BRIDGE.md` (5 Rung-0 nodes: 3 `.rooted` `spine_law_strict` +
2 `.mathematics` `standalone_mathematics`):
  1. `spectral_free_two_oscillator_bifurcation_and_living_polarity` (`.rooted`, `spine_law_strict`)
  2. `recursive_gauge_transported_diversity_decomposition_math` (`.mathematics`, `standalone_mathematics`)
  3. `gauge_spectral_free_coexistence_recursive_participation_and_frame_boundary` (`.rooted`, `spine_law_strict`)
  4. `participative_vs_structural_recursion_living_witness` (`.rooted`, `spine_law_strict`)
  5. `bounded_ascent_settling_conservative_turning_and_work_necessity_math` (`.mathematics`, `standalone_mathematics`)

Strictly Rung 0 (zero Rung-1/Rung-2/Rung-3 imports), zero `sorry`, zero `admit`, zero `native_decide`,
standard Lean axioms `[propext, Classical.choice, Quot.sound]` only.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.MaxwellOrganogenesisAndScaleLaws
import Foundation.Rung0_Substrate.ChiralStrategyAndGaugeComposition
import Foundation.Rung0_Substrate.FrameGaugeNegative
import Foundation.Rung0_Substrate.LivingGaugeTriangle
import Foundation.Rung0_Substrate.UnifiedGaugeMetriplecticAscent

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.RecursiveCoherenceBridge

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.Spine
open Foundation.Rung0.SpineSU2
open Foundation.Rung0.SpineGauge
open Foundation.Rung0.SpineCoherenceAscent
open Foundation.Rung0.JointCoherenceAscent
open Foundation.Rung0.FiniteStepAlternatingCoherenceAscent
open Foundation.Rung0.LivingLLGGyrotropicCoherence
open Foundation.Rung0.ZeroNNFrontier
open Foundation.Rung0.SpectralLoheNystrom
open Foundation.Rung0.CoherenceCapitalLohe
open Foundation.Rung0.MaxwellMetriplecticCore
open Foundation.Rung0.CrystallizedL2WitnessLattice
open Foundation.Rung0.ContinuousThoughtAndOscillatorRoutingLaws
open Foundation.Rung0.HankelRealizationEntanglement
open Foundation.Rung0.SemanticManifoldBridge
open Foundation.Rung0.SpectralFreeCoherenceCapital
open Foundation.Rung0.MaxwellOrganogenesisAndScaleLaws
open Foundation.Rung0.ChiralStrategyAndGaugeComposition
open Foundation.Rung0.FrameGaugeNegative
open Foundation.Bessel
open Filter Topology
open scoped BigOperators Matrix

noncomputable section

/-! ## Section 0 — Core Definitions & Shared Algebraic/Analytic Helpers -/

section CoreDefinitions

/-- Reduced two-oscillator Spectral-Free Coherence Capital as a function of instantaneous
alignment `c ∈ [-1, 1]`, bond strength `k`, spectral pressure `T_spec`, and maintenance cost `M_cost`:
`F(c) = k * c - M_cost + T_spec * log(2 / (1 + c²))`. -/
def twoOscCap (k T_spec M_cost c : ℝ) : ℝ :=
  k * c - M_cost + T_spec * Real.log (2 / (1 + c ^ 2))

/-- Unique interior optimal alignment on `(0, 1)` when `0 < k < T_spec`:
`c*(k, T_spec) = k / (T_spec + √(T_spec² - k²))`. -/
def twoOscOptAlign (k T_spec : ℝ) : ℝ :=
  k / (T_spec + Real.sqrt (T_spec ^ 2 - k ^ 2))

/-- Global optimal alignment across both regimes (`k < T_spec` differentiated-coherent vs.
`T_spec ≤ k` integration-locked). -/
def twoOscRegimeAlign (k T_spec : ℝ) : ℝ :=
  if k < T_spec then twoOscOptAlign k T_spec else 1

/-- Explicit unit-sphere oscillator pair on `S²` realizing exact inner product `c` for `c ∈ [-1, 1]`:
`x₀ = (1, 0, 0)`, `x₁ = (c, √(1 - c²), 0)`. -/
def pairSpin (c : ℝ) : Fin 2 → Fin 3 → ℝ :=
  ![![1, 0, 0], ![c, Real.sqrt (1 - c ^ 2), 0]]

/-- Linear geometric diversity (linear entropy) of a `D × D` matrix `ρ`:
`D(ρ) = 1 - Tr(ρ²)`. -/
def linearDiversity {D : ℕ} (ρ : Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  1 - Matrix.trace (ρ * ρ)

/-- Arbitrary finite hierarchical tree of `D × D` state matrices with convex weights `w`
and orthogonal child-to-parent transport maps `U`. -/
inductive DiversityTree (D : ℕ) where
  | leaf (ρ : Matrix (Fin D) (Fin D) ℝ)
  | node {K : ℕ} (w : Fin K → ℝ) (U : Fin K → Matrix (Fin D) (Fin D) ℝ)
      (children : Fin K → DiversityTree D)

/-- Recursively transported parent second-moment matrix of a `DiversityTree`. -/
def treeState {D : ℕ} : DiversityTree D → Matrix (Fin D) (Fin D) ℝ
  | .leaf ρ => ρ
  | .node w U ch => ∑ a, w a • (U a * treeState (ch a) * (U a)ᵀ)

/-- Weighted average of leaf linear diversities across a `DiversityTree`. -/
def treeLeafAvgDiv {D : ℕ} : DiversityTree D → ℝ
  | .leaf ρ => linearDiversity ρ
  | .node w _ ch => ∑ a, w a * treeLeafAvgDiv (ch a)

/-- Cumulative multi-level between-child Frobenius differentiation surplus across a `DiversityTree`
(zero double-counting across arbitrary tree depth). -/
def treeBetweenSurplus {D : ℕ} : DiversityTree D → ℝ
  | .leaf _ => 0
  | .node w U ch =>
      (∑ a, w a * treeBetweenSurplus (ch a)) +
      (∑ a, w a * ZeroNNFrontier.frobSq (U a * treeState (ch a) * (U a)ᵀ - treeState (.node w U ch)))

/-- Structural validity of a `DiversityTree`: symmetric leaves, affine weights (`∑ w = 1`),
and orthogonal transports (`Uᵀ U = 1`) at every internal node. -/
def DiversityTree.Valid {D : ℕ} : DiversityTree D → Prop
  | .leaf ρ => ρᵀ = ρ
  | .node w U ch =>
      (∑ a, w a = 1) ∧ (∀ a, (U a)ᵀ * U a = 1) ∧ (∀ a, (ch a).Valid)

/-- Nonnegativity of all internal convex weights in a `DiversityTree`. -/
def DiversityTree.NonnegWeights {D : ℕ} : DiversityTree D → Prop
  | .leaf _ => True
  | .node w _ ch => (∀ a, 0 ≤ w a) ∧ (∀ a, (ch a).NonnegWeights)

/-- Gauge-transported alignment on bond `e` of `g`: `c_e = ⟨z_{src e}, U_e z_{dst e}⟩`. -/
def gaugeAlign {D n m : ℕ} (g : BondGraph n m) (U : Fin m → Matrix (Fin D) (Fin D) ℝ)
    (z : Fin n → Fin D → ℝ) (e : Fin m) : ℝ :=
  dotProduct (z (g.src e)) (U e *ᵥ z (g.dst e))

/-- Site states expressed in an independent shared physical lab frame via orthogonal reference
maps `B : Fin n → O(D)`: `(physFrame B z) i = B_i z_i`. -/
def physFrame {D n : ℕ} (B : Fin n → Matrix (Fin D) (Fin D) ℝ) (z : Fin n → Fin D → ℝ) :
    Fin n → Fin D → ℝ :=
  fun i => B i *ᵥ z i

/-- Gauge-aware Spectral-Free Coherence Capital combining gauge-transported alignment,
zero-anchored Bessel `r0Profile` maintenance, and physical-frame Rényi-2 spectral richness:
`F_gauge(z, k; U, B) = ∑_e (k_e ⟨z_{src e}, U_e z_{dst e}⟩ - U_{r0,0}(r, k_e)) + T_spec log PR(G(B z))`. -/
def gaugeSpectralFreeCap {D n m : ℕ} (g : BondGraph n m) (r T_spec : ℝ)
    (U : Fin m → Matrix (Fin D) (Fin D) ℝ) (B : Fin n → Matrix (Fin D) (Fin D) ℝ)
    (z : Fin n → Fin D → ℝ) (k : Fin m → ℝ) : ℝ :=
  (∑ e : Fin m, (k e * gaugeAlign g U z e - profileCost0 r0Profile r (k e))) +
    T_spec * Real.log (participationRatio (gramMatrix (physFrame B z)))

/-- Gauge-transported bond effective field at site `i` (directed by edge orientation `src → dst`
with reciprocal transpose transport `U_eᵀ` on the reverse direction). -/
def gaugeBondField {D n m : ℕ} (g : BondGraph n m) (U : Fin m → Matrix (Fin D) (Fin D) ℝ)
    (k : Fin m → ℝ) (z : Fin n → Fin D → ℝ) (i : Fin n) : Fin D → ℝ :=
  ∑ e : Fin m,
    ((if g.src e = i then k e • (U e *ᵥ z (g.dst e)) else 0) +
     (if g.dst e = i then k e • ((U e)ᵀ *ᵥ z (g.src e)) else 0))

/-- Explicit orthogonal involution in `O(3)` swapping coordinate axes `0` and `1` and fixing axis `2`. -/
def swap01_3 : Matrix (Fin 3) (Fin 3) ℝ :=
  !![0, 1, 0; 1, 0, 0; 0, 0, 1]

/-- Standard `SO(2)` rotation matrix by angle `θ` in `ℝ²`. -/
def rot2D (θ : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![Real.cos θ, -Real.sin θ; Real.sin θ, Real.cos θ]

/-- Compatible micro-scale gauge transport lift on `completeGraph (K * M)` from local block
frames `V : Fin (K * M) → O(D)` and collective inter-block transports `U_macro` on `completeGraph K`:
- Intra-block edge `(i, j)` (`block i = block j`): `V i * (V j)ᵀ`;
- Inter-block edge `(i, j)` (`block i < block j`): `V i * U_macro eM * (V j)ᵀ`;
- Inter-block edge `(i, j)` (`block j < block i`): `V i * (U_macro eM)ᵀ * (V j)ᵀ`. -/
def liftedBlockU {D K M : ℕ} (hM : 0 < M)
    (V : Fin (K * M) → Matrix (Fin D) (Fin D) ℝ)
    (U_macro : Fin (strictPairs K).card → Matrix (Fin D) (Fin D) ℝ)
    (e : Fin (strictPairs (K * M)).card) : Matrix (Fin D) (Fin D) ℝ :=
  let i := (completeGraph (K * M)).src e
  let j := (completeGraph (K * M)).dst e
  let ci := blockOf hM i
  let cj := blockOf hM j
  if h : ci = cj then
    V i * (V j)ᵀ
  else
    let eM := (strictPairsEquiv K).symm (mkStrictPair ci cj h)
    if ci < cj then V i * U_macro eM * (V j)ᵀ else V i * (U_macro eM)ᵀ * (V j)ᵀ

/-- Closed-triangle holonomy `U₀₁ * U₁₂ * U₂₀` for three `D × D` transport matrices. -/
def triangleHolonomy {D : ℕ} (U01 U12 U20 : Matrix (Fin D) (Fin D) ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  U01 * U12 * U20

/-- Four-oscillator (`K = 2, M = 2`) locked orthogonal block state `(e₀, e₀, e₁, e₁)` in `ℝ³`. -/
def witnessBlockSpin4 : Fin 4 → Fin 3 → ℝ :=
  ![![1, 0, 0], ![1, 0, 0], ![0, 1, 0], ![0, 1, 0]]

/-- Four-oscillator (`K = 2, M = 2`) Block-0 `180°` flipped state `(-e₀, -e₀, e₁, e₁)` in `ℝ³`. -/
def witnessFlippedSpin4 : Fin 4 → Fin 3 → ℝ :=
  ![![-1, 0, 0], ![-1, 0, 0], ![0, 1, 0], ![0, 1, 0]]

/-- Four-oscillator broken-closure split state `(e₀, e₁, e₀, e₁)` in `ℝ³` (same leaf diversity
`PR = 2` as `witnessBlockSpin4`, yet intra-block sites are orthogonal). -/
def witnessBrokenSpin4 : Fin 4 → Fin 3 → ℝ :=
  ![![1, 0, 0], ![0, 1, 0], ![1, 0, 0], ![0, 1, 0]]

/-- Active gauge transport on `completeGraph 4` (`K = 2, M = 2`): `1` on intra-block edges,
`swap01_3` on inter-block edges. -/
def witnessParticipativeU4 (e : Fin (strictPairs 4).card) : Matrix (Fin 3) (Fin 3) ℝ :=
  if blockOf (K := 2) (M := 2) (by decide) ((completeGraph 4).src e) =
     blockOf (K := 2) (M := 2) (by decide) ((completeGraph 4).dst e) then
    1
  else
    swap01_3

/-- Rigid conservative gyrotropic precession curve on `edge2` in `ℝ³`:
`x_i(t) = (cos(γ t), sin(γ t), 0)`. -/
def gyroPrecessSpin (γ t : ℝ) : Fin 2 → Fin 3 → ℝ :=
  fun _ => ![Real.cos (γ * t), Real.sin (γ * t), 0]

end CoreDefinitions

/-! ## Section 1 — Shared Private Algebraic & Analytic Lemmas -/

section PrivateHelpers

private lemma dot_eq_dotProduct_rcb {D : ℕ} (u v : Fin D → ℝ) :
    ZeroNNFrontier.dot u v = dotProduct u v := rfl

private lemma orth_mul_transpose_self {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1) :
    Q * Qᵀ = 1 :=
  mul_eq_one_comm.mp hQ

private lemma orth_dotProduct {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (u v : Fin D → ℝ) :
    dotProduct (Q *ᵥ u) (Q *ᵥ v) = dotProduct u v := by
  rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, Matrix.mulVec_mulVec, hQ,
    Matrix.one_mulVec]

private lemma orth_gramMatrix_rcb {D n : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (z : Fin n → Fin D → ℝ) :
    gramMatrix (fun i => Q *ᵥ z i) = gramMatrix z := by
  ext i j
  simp only [gramMatrix, Matrix.of_apply, dot_eq_dotProduct_rcb]
  exact orth_dotProduct hQ (z i) (z j)

private lemma orth_mul_orth {D : ℕ} {A B : Matrix (Fin D) (Fin D) ℝ}
    (hA : Aᵀ * A = 1) (hB : Bᵀ * B = 1) :
    (A * B)ᵀ * (A * B) = 1 := by
  rw [Matrix.transpose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc Aᵀ A B, hA, Matrix.one_mul, hB]

private lemma orth_transpose {D : ℕ} {A : Matrix (Fin D) (Fin D) ℝ} (hA : Aᵀ * A = 1) :
    (Aᵀ)ᵀ * Aᵀ = 1 := by
  rw [Matrix.transpose_transpose]
  exact orth_mul_transpose_self hA

private lemma frobSq_eq_trace_mul_self {D : ℕ} {M : Matrix (Fin D) (Fin D) ℝ} (hM : Mᵀ = M) :
    ZeroNNFrontier.frobSq M = Matrix.trace (M * M) := by
  unfold ZeroNNFrontier.frobSq Matrix.trace Matrix.diag
  simp only [Matrix.mul_apply]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  have hji : M j i = M i j := by
    have := congrFun (congrFun hM i) j
    simpa [Matrix.transpose_apply] using this
  rw [hji, sq]

private lemma frobSq_sub_expand {D : ℕ} (A B : Matrix (Fin D) (Fin D) ℝ) :
    ZeroNNFrontier.frobSq (A - B) =
      ZeroNNFrontier.frobSq A - 2 * ZeroNNFrontier.frobInner A B + ZeroNNFrontier.frobSq B := by
  unfold ZeroNNFrontier.frobSq ZeroNNFrontier.frobInner
  simp only [Matrix.sub_apply]
  have hterm : ∀ i j : Fin D, (A i j - B i j) ^ 2 = A i j ^ 2 - 2 * (A i j * B i j) + B i j ^ 2 :=
    fun i j => by ring
  simp_rw [hterm, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]

private lemma frobSq_eq_zero_iff_rcb {D : ℕ} (M : Matrix (Fin D) (Fin D) ℝ) :
    ZeroNNFrontier.frobSq M = 0 ↔ M = 0 := by
  constructor
  · intro h
    ext i j
    have hrow : ∀ a ∈ Finset.univ, (0 : ℝ) ≤ ∑ b : Fin D, M a b ^ 2 :=
      fun a _ => Finset.sum_nonneg fun b _ => sq_nonneg (M a b)
    have hi : ∑ b : Fin D, M i b ^ 2 = 0 :=
      (Finset.sum_eq_zero_iff_of_nonneg hrow).mp h i (Finset.mem_univ i)
    have hij : M i j ^ 2 = 0 :=
      (Finset.sum_eq_zero_iff_of_nonneg fun b _ => sq_nonneg (M i b)).mp hi j (Finset.mem_univ j)
    exact sq_eq_zero_iff.mp hij
  · intro h; subst h; simp [ZeroNNFrontier.frobSq]

private lemma frobSq_nonneg_rcb {D : ℕ} (M : Matrix (Fin D) (Fin D) ℝ) :
    0 ≤ ZeroNNFrontier.frobSq M :=
  Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => sq_nonneg _

private lemma swap01_3_transpose : swap01_3ᵀ = swap01_3 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [swap01_3]

private lemma swap01_3_orth : swap01_3ᵀ * swap01_3 = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [swap01_3, Matrix.mul_apply, Fin.sum_univ_three]

private lemma swap01_3_mulVec_e0 : swap01_3 *ᵥ (![1, 0, 0] : Fin 3 → ℝ) = ![0, 1, 0] := by
  ext i; fin_cases i <;> simp [swap01_3, Matrix.mulVec, dotProduct, Fin.sum_univ_three]

private lemma swap01_3_mulVec_e1 : swap01_3 *ᵥ (![0, 1, 0] : Fin 3 → ℝ) = ![1, 0, 0] := by
  ext i; fin_cases i <;> simp [swap01_3, Matrix.mulVec, dotProduct, Fin.sum_univ_three]

private lemma rot2D_orth (θ : ℝ) : (rot2D θ)ᵀ * rot2D θ = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [rot2D, Matrix.mul_apply, Fin.sum_univ_two]
  · simpa [sq] using Real.cos_sq_add_sin_sq θ
  · ring
  · ring
  · simpa [sq, add_comm] using Real.cos_sq_add_sin_sq θ

private lemma rot2D_mulVec_circleZ (θ φ : ℝ) :
    dotProduct (![Real.cos φ, Real.sin φ] : Fin 2 → ℝ)
      (rot2D θ *ᵥ ![Real.cos (φ - θ), Real.sin (φ - θ)]) = 1 := by
  simp only [rot2D, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.of_apply,
    Matrix.cons_val_zero, Matrix.cons_val_one, Real.cos_sub, Real.sin_sub]
  nlinarith [Real.sin_sq_add_cos_sq φ, Real.sin_sq_add_cos_sq θ]

private lemma dot_circleZ_rot2D (φ₁ φ₂ θ : ℝ) :
    dotProduct (![Real.cos φ₁, Real.sin φ₁] : Fin 2 → ℝ)
      (rot2D θ *ᵥ ![Real.cos φ₂, Real.sin φ₂]) = Real.cos (φ₁ - φ₂ - θ) := by
  simp only [rot2D, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.of_apply,
    Matrix.cons_val_zero, Matrix.cons_val_one, Real.cos_sub, Real.sin_sub]
  ring

private lemma pairSpin_unit {c : ℝ} (hc1 : -1 ≤ c) (hc2 : c ≤ 1) (i : Fin 2) :
    vecNormSq (pairSpin c i) = 1 := by
  have h1c : 0 ≤ 1 - c ^ 2 := by nlinarith
  fin_cases i
  · simp [pairSpin, vecNormSq, dotProduct, Fin.sum_univ_three]
  · simp [pairSpin, vecNormSq, dotProduct, Fin.sum_univ_three]
    rw [Real.mul_self_sqrt h1c]
    ring

private lemma pairSpin_dot (c : ℝ) :
    dotProduct (pairSpin c 0) (pairSpin c 1) = c := by
  simp [pairSpin, dotProduct, Fin.sum_univ_three]

private lemma unit_pair_dot_bounds {D : ℕ} {u v : Fin D → ℝ}
    (hu : vecNormSq u = 1) (hv : vecNormSq v = 1) :
    -1 ≤ dotProduct u v ∧ dotProduct u v ≤ 1 := by
  have hcs : (dotProduct u v) ^ 2 ≤ vecNormSq u * vecNormSq v := by
    unfold vecNormSq dotProduct
    simpa only [sq] using Finset.sum_mul_sq_le_sq_mul_sq Finset.univ u v
  rw [hu, hv, mul_one] at hcs
  constructor <;> nlinarith

private lemma pair_gram_PR {D : ℕ} (z : Fin 2 → Fin D → ℝ)
    (hz : ∀ i, vecNormSq (z i) = 1) :
    participationRatio (gramMatrix z) = 2 / (1 + (dotProduct (z 0) (z 1)) ^ 2) := by
  have h0 : dotProduct (z 0) (z 0) = 1 := hz 0
  have h1 : dotProduct (z 1) (z 1) = 1 := hz 1
  have hsym : dotProduct (z 1) (z 0) = dotProduct (z 0) (z 1) := dotProduct_comm _ _
  unfold participationRatio Matrix.trace Matrix.diag ZeroNNFrontier.frobSq gramMatrix
  simp only [Matrix.of_apply, dot_eq_dotProduct_rcb, Fin.sum_univ_two, h0, h1, hsym]
  have hden : 0 < 1 + (dotProduct (z 0) (z 1)) ^ 2 := by positivity
  field_simp [hden.ne']
  ring

private lemma s2NetworkFreeCap_eq_sdNetworkFreeCap_rcb (P : CLRProfile) {n m : ℕ}
    (g : BondGraph n m) (r : ℝ) (h : Fin n → Fin 3 → ℝ)
    (x : Fin n → Fin 3 → ℝ) (hx : ∀ i, vecNormSq (x i) = 1)
    (k : Fin m → ℝ) (hk : ∀ e, 0 ≤ k e) :
    s2NetworkFreeCap P g r h x hx k = sdNetworkFreeCap P g r h x k :=
  s2NetworkFreeCap_eq_sdNetworkFreeCap_p4 P g r h x hx k hk

private lemma r0_costSlopeExt_continuousOn_rcb {r : ℝ} (hr : 0 < r) :
    ContinuousOn (profileCostSlopeExt r0Profile r) (Set.Ici 0) := by
  intro x hx
  rcases eq_or_lt_of_le (show (0 : ℝ) ≤ x from hx) with rfl | hpos
  · rw [ContinuousWithinAt, profileCostSlopeExt, if_pos rfl]
    rw [Metric.tendsto_nhdsWithin_nhds]
    intro ε hε
    refine ⟨min (1 / 2) (Real.sqrt (min (1 / 2) (ε * r / 16))), ?_, ?_⟩
    · have h1 : (0 : ℝ) < ε * r / 16 := by positivity
      have h2 : 0 < Real.sqrt (min (1 / 2) (ε * r / 16)) :=
        Real.sqrt_pos.mpr (lt_min (by norm_num) h1)
      exact lt_min (by norm_num) h2
    · intro s hs hdist
      rcases eq_or_lt_of_le (show (0 : ℝ) ≤ s from hs) with rfl | hs_pos
      · simp [profileCostSlopeExt, hε]
      · have hs_lt_half : s < 1 / 2 := by
          have h1 : |s| < 1 / 2 :=
            lt_of_lt_of_le (by simpa [Real.dist_eq] using hdist) (min_le_left _ _)
          rwa [abs_of_pos hs_pos] at h1
        have hs_lt_rt : s < Real.sqrt (min (1 / 2) (ε * r / 16)) := by
          have h1 : |s| < Real.sqrt (min (1 / 2) (ε * r / 16)) :=
            lt_of_lt_of_le (by simpa [Real.dist_eq] using hdist) (min_le_right _ _)
          rwa [abs_of_pos hs_pos] at h1
        have hs_sq_lt : s ^ 2 < ε * r / 16 := by
          have hsq : s ^ 2 < (Real.sqrt (min (1 / 2) (ε * r / 16))) ^ 2 :=
            pow_lt_pow_left₀ hs_lt_rt hs_pos.le (by decide)
          rw [Real.sq_sqrt (le_min (by norm_num) (by positivity))] at hsq
          exact lt_of_lt_of_le hsq (min_le_right _ _)
        have hR_pos : 0 < R0 s := r0Profile.pos_on_pos hs_pos
        have hR_lt : R0 s < s / 2 := SettledLattice.R0_lt_half hs_pos
        have hR_gt : (s / 2) * (1 - s ^ 2) < R0 s := by
          have hsharp : s * (1 - R0 s ^ 2) < 2 * R0 s := scha_sharp s hs_pos
          have hsq : R0 s ^ 2 < s ^ 2 := by nlinarith
          have hcmp : s * (1 - s ^ 2) < s * (1 - R0 s ^ 2) := by nlinarith
          linarith
        have h1ms : (3 / 4 : ℝ) < 1 - s ^ 2 := by nlinarith
        have hval : profileCostSlopeExt r0Profile r s = 2 * s / (r * R0 s) := by
          unfold profileCostSlopeExt profileCostSlope r0Profile
          simp [hs_pos.ne']
        rw [hval, Real.dist_eq]
        have hge : 4 / r ≤ 2 * s / (r * R0 s) := by
          rw [div_le_div_iff₀ hr (mul_pos hr hR_pos)]
          nlinarith only [hr, hR_lt]
        rw [abs_of_nonneg (sub_nonneg.mpr hge)]
        have hdiff_eq : 2 * s / (r * R0 s) - 4 / r = 2 * (s - 2 * R0 s) / (r * R0 s) := by
          field_simp [hr.ne', hR_pos.ne']; ring
        rw [hdiff_eq]
        have hnum : 2 * (s - 2 * R0 s) < 2 * s ^ 3 := by nlinarith only [hR_gt]
        have hR38 : (3 / 8 : ℝ) * s < R0 s := by nlinarith only [hR_gt, h1ms, hs_pos]
        have hden : (3 / 8 : ℝ) * r * s < r * R0 s := by
          have hm := mul_lt_mul_of_pos_left hR38 hr
          linarith
        rw [div_lt_iff₀ (mul_pos hr hR_pos)]
        have hbound : 2 * s ^ 3 < ε * ((3 / 8 : ℝ) * r * s) := by
          have : 2 * s ^ 2 < (3 / 8 : ℝ) * (ε * r) := by nlinarith only [hs_sq_lt, hε, hr]
          nlinarith only [this, hs_pos]
        nlinarith only [hnum, hden, hbound, hε]
  · have hslope_cont : ContinuousAt (profileCostSlope r0Profile r) x := by
      have hcont : ContinuousOn (profileCostSlope r0Profile r) (Set.Ioi 0) := by
        unfold profileCostSlope
        refine ContinuousOn.div (by fun_prop)
          (continuousOn_const.mul (r0Profile.cont.mono Set.Ioi_subset_Ici_self)) ?_
        intro s hs
        exact mul_ne_zero hr.ne' (r0Profile.pos_on_pos hs).ne'
      exact hcont.continuousAt (isOpen_Ioi.mem_nhds hpos)
    have hev : profileCostSlopeExt r0Profile r =ᶠ[nhds x] profileCostSlope r0Profile r := by
      filter_upwards [isOpen_Ioi.mem_nhds hpos] with s hs
      unfold profileCostSlopeExt
      simp [(show (0 : ℝ) < s from hs).ne']
    exact (hslope_cont.congr hev.symm).continuousWithinAt

private lemma profileCost0_lt_self_of_supercrit {r k_star : ℝ} (hr4 : 4 < r) (hk : 0 < k_star)
    (heq : Spine.clr 1 r⁻¹ 0 k_star = 0) :
    profileCost0 r0Profile r k_star < k_star := by
  have hr : 0 < r := by linarith
  have hcont : ContinuousOn (profileCostSlopeExt r0Profile r) (Set.Icc 0 k_star) :=
    (r0_costSlopeExt_continuousOn_rcb hr).mono fun s hs => hs.1
  have hR_eq : R0 k_star = 2 * k_star / r := by
    unfold Spine.clr at heq
    rw [Real.cos_zero, mul_one] at heq
    have : R0 k_star - 2 * r⁻¹ * k_star = 0 := by simpa using heq
    field_simp [hr.ne'] at this ⊢; linarith
  have hR_pos_star : 0 < R0 k_star := r0Profile.pos_on_pos hk
  have hratio_star : k_star / R0 k_star = r / 2 := by
    rw [hR_eq]; field_simp [hr.ne', hk.ne']
  have hle : ∀ s ∈ Set.Icc 0 k_star, profileCostSlopeExt r0Profile r s ≤ (1 : ℝ) := by
    intro s hs
    rcases eq_or_lt_of_le hs.1 with rfl | hs_pos
    · unfold profileCostSlopeExt; simp only [↓reduceIte]
      rw [div_le_one hr]; linarith
    · unfold profileCostSlopeExt profileCostSlope r0Profile
      simp only [hs_pos.ne', ↓reduceIte]
      have hrat_le : s / R0 s ≤ k_star / R0 k_star := by
        rcases eq_or_lt_of_le hs.2 with rfl | hlt
        · exact le_rfl
        · exact (SettledLattice.ratio_strictMonoOn hs_pos hk hlt).le
      rw [hratio_star] at hrat_le
      have h1 : 2 * s / (r * R0 s) = (2 / r) * (s / R0 s) := by ring
      rw [h1]
      have hmul : (2 / r) * (s / R0 s) ≤ (2 / r) * (r / 2) :=
        mul_le_mul_of_nonneg_left hrat_le (by positivity)
      have hcancel : (2 / r) * (r / 2) = 1 := by field_simp [hr.ne']
      linarith
  have hlt0 : ∃ c ∈ Set.Icc 0 k_star, profileCostSlopeExt r0Profile r c < (1 : ℝ) := by
    refine ⟨0, ⟨le_rfl, hk.le⟩, ?_⟩
    unfold profileCostSlopeExt; simp only [↓reduceIte]
    rw [div_lt_one hr]; exact hr4
  have hint := intervalIntegral.integral_lt_integral_of_continuousOn_of_le_of_exists_lt
    hk hcont continuousOn_const (fun s hs => hle s ⟨hs.1.le, hs.2⟩) hlt0
  unfold profileCost0
  simpa using hint

end PrivateHelpers

/-! ## Section 2 — Node 1: Two-Oscillator Spectral-Free Bifurcation & Living-Coupling Polarity Law -/

section Node1TwoOscBifurcation

private lemma twoOscCap_hasDerivAt (k T_spec M_cost c : ℝ) :
    HasDerivAt (twoOscCap k T_spec M_cost) (k - 2 * T_spec * c / (1 + c ^ 2)) c := by
  unfold twoOscCap
  have hden : 0 < 1 + c ^ 2 := by positivity
  have h1 : HasDerivAt (fun x : ℝ => k * x - M_cost) k c := by
    simpa using ((hasDerivAt_id c).const_mul k).sub_const M_cost
  have hq : HasDerivAt (fun x : ℝ => 2 / (1 + x ^ 2))
      (-(2 * (2 * c)) / (1 + c ^ 2) ^ 2) c := by
    have hpoly : HasDerivAt (fun x : ℝ => 1 + x ^ 2) (2 * c) c := by
      simpa using (hasDerivAt_pow 2 c).const_add 1
    simpa using ((hasDerivAt_const c (2 : ℝ)).fun_div hpoly hden.ne')
  have hlog : HasDerivAt (fun x : ℝ => Real.log (2 / (1 + x ^ 2)))
      ((-(2 * (2 * c)) / (1 + c ^ 2) ^ 2) / (2 / (1 + c ^ 2))) c :=
    hq.log (div_pos (by norm_num) hden).ne'
  have hcomb := h1.add (hlog.const_mul T_spec)
  refine hcomb.congr_deriv ?_
  field_simp [hden.ne']
  ring

private lemma twoOscOptAlign_props {k T_spec : ℝ} (hk : 0 < k) (hT : k < T_spec) :
    let cstar := twoOscOptAlign k T_spec
    0 < cstar ∧ cstar < 1 ∧
    k * cstar ^ 2 - 2 * T_spec * cstar + k = 0 ∧
    cstar + 1 / cstar = 2 * T_spec / k := by
  dsimp only
  set Δ := Real.sqrt (T_spec ^ 2 - k ^ 2)
  have hdiff : 0 < T_spec ^ 2 - k ^ 2 := by nlinarith
  have hΔpos : 0 < Δ := Real.sqrt_pos.mpr hdiff
  have hΔsq : Δ ^ 2 = T_spec ^ 2 - k ^ 2 := Real.sq_sqrt hdiff.le
  have hden : 0 < T_spec + Δ := by linarith
  have hcpos : 0 < twoOscOptAlign k T_spec := div_pos hk hden
  have hclt1 : twoOscOptAlign k T_spec < 1 := by
    unfold twoOscOptAlign
    rw [div_lt_one hden]; linarith
  have hinv : 1 / twoOscOptAlign k T_spec = (T_spec + Δ) / k := by
    unfold twoOscOptAlign
    change 1 / (k / (T_spec + Δ)) = (T_spec + Δ) / k
    field_simp [hk.ne', hden.ne']
  have hrat : twoOscOptAlign k T_spec = (T_spec - Δ) / k := by
    unfold twoOscOptAlign
    change k / (T_spec + Δ) = (T_spec - Δ) / k
    rw [div_eq_div_iff hden.ne' hk.ne']
    nlinarith [hΔsq]
  have hsum : twoOscOptAlign k T_spec + 1 / twoOscOptAlign k T_spec = 2 * T_spec / k := by
    rw [hinv, hrat]; ring
  have hquad : k * (twoOscOptAlign k T_spec) ^ 2 - 2 * T_spec * twoOscOptAlign k T_spec + k = 0 := by
    have h1 := congrArg (fun z => k * twoOscOptAlign k T_spec * z) hsum
    have hne : twoOscOptAlign k T_spec ≠ 0 := hcpos.ne'
    field_simp [hk.ne', hne] at h1
    linarith
  exact ⟨hcpos, hclt1, hquad, hsum⟩

private lemma twoOscCap_locked_unique_max {k T_spec M_cost : ℝ} (hk : 0 < k)
    (hTpos : 0 < T_spec) (hTle : T_spec ≤ k) :
    ∀ c : ℝ, -1 ≤ c → c < 1 → twoOscCap k T_spec M_cost c < twoOscCap k T_spec M_cost 1 := by
  have hmono : StrictMonoOn (twoOscCap k T_spec M_cost) (Set.Icc (-1) 1) := by
    refine strictMonoOn_of_deriv_pos (convex_Icc (-1) 1) ?_ ?_
    · exact fun x _ => (twoOscCap_hasDerivAt k T_spec M_cost x).continuousAt.continuousWithinAt
    · intro x hx
      rw [interior_Icc] at hx
      rw [(twoOscCap_hasDerivAt k T_spec M_cost x).deriv]
      have hden : 0 < 1 + x ^ 2 := by positivity
      have hnum : 0 < k * x ^ 2 - 2 * T_spec * x + k := by
        rcases le_or_gt x 0 with hx0 | hx0
        · have : 0 ≤ -2 * T_spec * x := by nlinarith
          nlinarith [sq_nonneg x]
        · have h1 : 2 * T_spec * x ≤ 2 * k * x := by nlinarith
          have h2 : 0 < k * (1 - x) ^ 2 := mul_pos hk (sq_pos_of_pos (by linarith [hx.2]))
          nlinarith
      have hrew : k - 2 * T_spec * x / (1 + x ^ 2) = (k * x ^ 2 - 2 * T_spec * x + k) / (1 + x ^ 2) := by
        field_simp [hden.ne']; ring
      rw [hrew]; exact div_pos hnum hden
  intro c hc1 hclt1
  exact hmono ⟨hc1, hclt1.le⟩ ⟨by norm_num, le_rfl⟩ hclt1

private lemma twoOscCap_diff_unique_max {k T_spec M_cost : ℝ} (hk : 0 < k) (hT : k < T_spec) :
    let cstar := twoOscOptAlign k T_spec
    ∀ c : ℝ, -1 ≤ c → c ≤ 1 → c ≠ cstar →
      twoOscCap k T_spec M_cost c < twoOscCap k T_spec M_cost cstar := by
  dsimp only
  set cstar := twoOscOptAlign k T_spec
  obtain ⟨hcpos, hclt1, _, hsum⟩ := twoOscOptAlign_props hk hT
  have hinv_gt1 : 1 < 1 / cstar := (one_lt_div hcpos).mpr hclt1
  have hfact : ∀ x : ℝ,
      k * x ^ 2 - 2 * T_spec * x + k = k * (cstar - x) * (1 / cstar - x) := by
    intro x
    have hmul : k * (cstar + 1 / cstar) = 2 * T_spec := by
      rw [hsum]; field_simp [hk.ne']
    have hcne : cstar ≠ 0 := hcpos.ne'
    have hprod : cstar * (1 / cstar) = 1 := mul_one_div_cancel hcne
    calc k * x ^ 2 - 2 * T_spec * x + k
        = k * x ^ 2 - (k * (cstar + 1 / cstar)) * x + k * (cstar * (1 / cstar)) := by
          rw [hmul, hprod, mul_one]
      _ = k * (cstar - x) * (1 / cstar - x) := by ring
  have hinc : StrictMonoOn (twoOscCap k T_spec M_cost) (Set.Icc (-1) cstar) := by
    refine strictMonoOn_of_deriv_pos (convex_Icc (-1) cstar) ?_ ?_
    · exact fun x _ => (twoOscCap_hasDerivAt k T_spec M_cost x).continuousAt.continuousWithinAt
    · intro x hx
      rw [interior_Icc] at hx
      rw [(twoOscCap_hasDerivAt k T_spec M_cost x).deriv]
      have hden : 0 < 1 + x ^ 2 := by positivity
      have hrew : k - 2 * T_spec * x / (1 + x ^ 2) =
          (k * (cstar - x) * (1 / cstar - x)) / (1 + x ^ 2) := by
        rw [← hfact x]; field_simp [hden.ne']; ring
      rw [hrew]
      have h1 : 0 < cstar - x := by linarith [hx.2]
      have h2 : 0 < 1 / cstar - x := by linarith [hx.2, hclt1, hinv_gt1]
      exact div_pos (mul_pos (mul_pos hk h1) h2) hden
  have hdec : StrictAntiOn (twoOscCap k T_spec M_cost) (Set.Icc cstar 1) := by
    refine strictAntiOn_of_deriv_neg (convex_Icc cstar 1) ?_ ?_
    · exact fun x _ => (twoOscCap_hasDerivAt k T_spec M_cost x).continuousAt.continuousWithinAt
    · intro x hx
      rw [interior_Icc] at hx
      rw [(twoOscCap_hasDerivAt k T_spec M_cost x).deriv]
      have hden : 0 < 1 + x ^ 2 := by positivity
      have hrew : k - 2 * T_spec * x / (1 + x ^ 2) =
          (k * (cstar - x) * (1 / cstar - x)) / (1 + x ^ 2) := by
        rw [← hfact x]; field_simp [hden.ne']; ring
      rw [hrew]
      have h1 : cstar - x < 0 := by linarith [hx.1]
      have h2 : 0 < 1 / cstar - x := by linarith [hx.2, hinv_gt1]
      have hnum : k * (cstar - x) * (1 / cstar - x) < 0 :=
        mul_neg_of_neg_of_pos (mul_neg_of_pos_of_neg hk h1) h2
      exact div_neg_of_neg_of_pos hnum hden
  intro c hc1 hc2 hne
  rcases lt_or_gt_of_ne hne with hlt | hgt
  · exact hinc ⟨hc1, hlt.le⟩ ⟨by linarith, le_rfl⟩ hlt
  · exact hdec ⟨le_rfl, hclt1.le⟩ ⟨hgt.le, hc2⟩ hgt

private lemma twoOscRegimeAlign_continuousOn {T_spec : ℝ} (hT : 0 < T_spec) :
    ContinuousOn (fun k => twoOscRegimeAlign k T_spec) (Set.Ioi 0) := by
  have hcont_left : ContinuousOn (fun k => twoOscOptAlign k T_spec) (Set.Icc 0 T_spec) := by
    unfold twoOscOptAlign
    refine ContinuousOn.div continuousOn_id
      (continuousOn_const.add (ContinuousOn.sqrt (continuousOn_const.sub (continuousOn_id.pow 2)))) ?_
    intro k _
    have hnn : 0 ≤ Real.sqrt (T_spec ^ 2 - k ^ 2) := Real.sqrt_nonneg _
    linarith [hT]
  have hmatch : twoOscOptAlign T_spec T_spec = 1 := by
    unfold twoOscOptAlign
    rw [sub_self, Real.sqrt_zero, add_zero, div_self hT.ne']
  intro k _
  rcases lt_trichotomy k T_spec with hlt | hEq | hgt
  · have hev : (fun s => twoOscRegimeAlign s T_spec) =ᶠ[nhds k] (fun s => twoOscOptAlign s T_spec) := by
      filter_upwards [isOpen_Iio.mem_nhds hlt] with s hs
      simp [twoOscRegimeAlign, show s < T_spec from hs]
    have hc : ContinuousAt (fun s => twoOscOptAlign s T_spec) k :=
      hcont_left.continuousAt (Icc_mem_nhds (by assumption) hlt)
    exact (hc.congr hev.symm).continuousWithinAt
  · subst k
    rw [ContinuousWithinAt]
    have h1 : Tendsto (fun s => twoOscRegimeAlign s T_spec) (nhdsWithin T_spec (Set.Iio T_spec)) (nhds 1) := by
      have hev : (fun s => twoOscRegimeAlign s T_spec) =ᶠ[nhdsWithin T_spec (Set.Iio T_spec)]
          (fun s => twoOscOptAlign s T_spec) := by
        filter_upwards [self_mem_nhdsWithin] with s hs
        simp [twoOscRegimeAlign, show s < T_spec from hs]
      have hlt_tend : Tendsto (fun s => twoOscOptAlign s T_spec)
          (nhdsWithin T_spec (Set.Iio T_spec)) (nhds (twoOscOptAlign T_spec T_spec)) := by
        have hle : nhdsWithin T_spec (Set.Iio T_spec) ≤ nhdsWithin T_spec (Set.Icc 0 T_spec) := by
          rw [nhdsWithin_le_iff]
          filter_upwards [nhdsWithin_le_nhds (isOpen_Ioi.mem_nhds hT), self_mem_nhdsWithin] with x hx1 hx2
          exact ⟨(show (0 : ℝ) < x from hx1).le, (show x < T_spec from hx2).le⟩
        exact (hcont_left T_spec ⟨hT.le, le_rfl⟩).mono_left hle
      rw [hmatch] at hlt_tend
      exact hlt_tend.congr' hev.symm
    have h2 : Tendsto (fun s => twoOscRegimeAlign s T_spec) (nhdsWithin T_spec (Set.Ici T_spec)) (nhds 1) := by
      have hev : (fun s => twoOscRegimeAlign s T_spec) =ᶠ[nhdsWithin T_spec (Set.Ici T_spec)] (fun _ => (1 : ℝ)) := by
        filter_upwards [self_mem_nhdsWithin] with s hs
        simp [twoOscRegimeAlign, not_lt.mpr (show T_spec ≤ s from hs)]
      exact tendsto_const_nhds.congr' hev.symm
    have hfull : Tendsto (fun s => twoOscRegimeAlign s T_spec) (nhds T_spec) (nhds 1) := by
      have hunion : nhds T_spec = nhdsWithin T_spec (Set.Iio T_spec) ⊔ nhdsWithin T_spec (Set.Ici T_spec) := by
        rw [← nhdsWithin_union, Set.Iio_union_Ici, nhdsWithin_univ]
      rw [hunion]
      exact h1.sup h2
    have hval : twoOscRegimeAlign T_spec T_spec = 1 := by simp [twoOscRegimeAlign]
    rw [hval]
    exact hfull.mono_left nhdsWithin_le_nhds
  · have hev : (fun s => twoOscRegimeAlign s T_spec) =ᶠ[nhds k] (fun _ => (1 : ℝ)) := by
      filter_upwards [isOpen_Ioi.mem_nhds hgt] with s hs
      simp [twoOscRegimeAlign, not_lt.mpr (show T_spec < s from hs).le]
    exact (continuousAt_const.congr hev.symm).continuousWithinAt

private lemma twoOscOptAlign_strictMonoOn {T_spec : ℝ} (hT : 0 < T_spec) :
    StrictMonoOn (fun k => twoOscOptAlign k T_spec) (Set.Ioo 0 T_spec) := by
  intro a ha b hb hab
  unfold twoOscOptAlign
  have hsq : T_spec ^ 2 - b ^ 2 < T_spec ^ 2 - a ^ 2 := by nlinarith [ha.1, hb.2, hab]
  have hrt : Real.sqrt (T_spec ^ 2 - b ^ 2) < Real.sqrt (T_spec ^ 2 - a ^ 2) :=
    Real.sqrt_lt_sqrt (by nlinarith [hb.1, hb.2]) hsq
  have hden_a : 0 < T_spec + Real.sqrt (T_spec ^ 2 - a ^ 2) := by linarith [Real.sqrt_nonneg (T_spec ^ 2 - a ^ 2)]
  have hden_b : 0 < T_spec + Real.sqrt (T_spec ^ 2 - b ^ 2) := by linarith [Real.sqrt_nonneg (T_spec ^ 2 - b ^ 2)]
  rw [div_lt_div_iff₀ hden_a hden_b]
  nlinarith [ha.1, hb.1, hab, hrt, hden_a, hden_b]

private lemma pairSpin_opt_unit {k T_spec : ℝ} (hk : 0 < k) (hT : k < T_spec) (i : Fin 2) :
    vecNormSq (pairSpin (twoOscOptAlign k T_spec) i) = 1 :=
  pairSpin_unit (by linarith [(twoOscOptAlign_props hk hT).1]) (twoOscOptAlign_props hk hT).2.1.le i

private lemma pairSpin_branch_unit {r k_star k : ℝ} (hr4 : 4 < r) (hk_star : 0 < k_star)
    (hclr : Spine.clr 1 r⁻¹ 0 k_star = 0) (hk : 0 < k) (hklts : k < k_star) (i : Fin 2) :
    vecNormSq (pairSpin (2 * k / (r * R0 k)) i) = 1 := by
  have hrp : 0 < r := by linarith
  have hR_k : 0 < R0 k := r0Profile.pos_on_pos hk
  have hcpos : 0 < 2 * k / (r * R0 k) := by positivity
  have hEq : R0 k_star = 2 * k_star / r := by
    unfold Spine.clr at hclr; rw [Real.cos_zero, mul_one] at hclr
    have h0 : R0 k_star - 2 * r⁻¹ * k_star = 0 := by simpa using hclr
    field_simp [hrp.ne'] at h0 ⊢; linarith
  have hrat : k / R0 k < k_star / R0 k_star :=
    SettledLattice.ratio_strictMonoOn hk hk_star hklts
  have hks : k_star / R0 k_star = r / 2 := by rw [hEq]; field_simp [hrp.ne', hk_star.ne']
  rw [hks] at hrat
  have hcle : 2 * k / (r * R0 k) ≤ 1 := by
    rw [div_le_one (mul_pos hrp hR_k)]
    have h1 : k < (r / 2) * R0 k := (div_lt_iff₀ hR_k).mp hrat
    linarith
  exact pairSpin_unit (by linarith) hcle i

/-- **Node 1 (`spectral_free_two_oscillator_bifurcation_and_living_polarity`, `.rooted`,
`spine_law_strict`):**
Establishes the exact two-oscillator Spectral-Free Differentiation Bifurcation and Living-Coupling
Polarity Law on `edge2`, rooted directly in `phaseSpectralFreeCap`, `s2SpectralFreeCap`, and `Spine.clr`:
1. **Exact `S¹` and `S²` Reductions on `edge2`:**
   `phaseSpectralFreeCap` and `s2SpectralFreeCap` reduce identically to
   `twoOscCap k T_spec M_cost c = k * c - M_cost + T_spec * log(2 / (1 + c²))` with exact derivative
   `k - 2 T_spec c / (1 + c²)`.
2. **Exact Sharp Optimality Bifurcation on `[-1, 1]` (`T_spec ≤ k` vs. `k < T_spec`):**
   Uniqueness holds in the **alignment (inner product) `c = ⟨x 0, x 1⟩`** (any rotated/distinct
   unit pair sharing the same inner product attains the same capital); `pairSpin 1`, `pairSpin c*`,
   and `pairSpin c_br` are explicit unit-sphere representatives achieving those alignments.
   - Integration-locked (`0 < T_spec ≤ k`): alignment `c = 1` (represented by `pairSpin 1`)
     uniquely maximizes `s2SpectralFreeCap` in `c` over all unit pairs `x : Fin 2 → Fin 3 → ℝ`
     (strictly beating every pair with `⟨x 0, x 1⟩ < 1`);
   - Differentiated-coherent (`0 < k < T_spec`): `c = 1` fails first-order optimality (`k - T_spec < 0`)
     and the unique interior optimal alignment `c* = k / (T_spec + √(T_spec² - k²)) ∈ (0, 1)`
     (represented by `pairSpin c*`) uniquely maximizes `s2SpectralFreeCap` in `c` over all unit pairs,
     strictly beating BOTH collapse (`c = 1`) AND orthogonal decoupling (`c = 0`).
3. **Continuous Living-Coupling Transition, Exact Conditional Living Branch & Stationary Ignorance Ceiling:**
   The stationarity statements below certify **conditional fixed-`k` global optimality in alignment `c`
   together with zero `Spine.clr` bond drift** (they do not assert a joint oscillator-velocity `llgRHS = 0`
   or coupled dynamical-stability proof):
   - For fixed `T_spec > 0`, `twoOscRegimeAlign k T_spec` is continuous on `(0, ∞)`, strictly increasing
     on `(0, T_spec)`, equals `1` on `[T_spec, ∞)`, and attains the global `s2SpectralFreeCap` maximum;
   - At supercritical consensus `k_* > 0` (`r > 4, Spine.clr 1 r⁻¹ 0 k_* = 0`), `(c = 1, k_*)`
     (represented by `pairSpin 1`) simultaneously has `Spine.clr η r⁻¹ 0 k_* = 0` and global fixed-`k_*`
     `s2SpectralFreeCap` optimality for `T_spec ≤ k_*`, while being strictly beaten by
     `pairSpin (twoOscOptAlign k_* T_spec)` for `k_* < T_spec`;
   - For EVERY `k ∈ (0, k_*)`, `(c_br := 2 k / (r R₀(k)), k)` with `T_br := k (1 + c_br²) / (2 c_br)`
     simultaneously satisfies `4/r < c_br < 1`, `k < T_br`, `Spine.clr η r⁻¹ (arccos c_br) k = 0`,
     and unique fixed-`k` global `s2SpectralFreeCap` optimality in `c` (represented by `pairSpin c_br`);
   - Honest un-gauged ceiling: whenever `twoOscOptAlign k T_spec ≤ 4 / r` (in particular whenever
     `k * (r² + 16) / (8 * r) ≤ T_spec`), `Spine.clr η r⁻¹ (arccos (twoOscOptAlign k T_spec)) k < 0`
     strictly (high differentiation pressure decays an un-gauged living bond). -/
theorem spectral_free_two_oscillator_bifurcation_and_living_polarity :
    -- (1) Exact S¹ and S² reductions on edge2 & exact derivative
    (∀ (r T_spec k : ℝ) (φ : Fin 2 → ℝ) (x : Fin 2 → Fin 3 → ℝ) (hx : ∀ i, vecNormSq (x i) = 1),
      0 < r → 0 ≤ k →
      (0 < k →
        phaseSpectralFreeCap edge2 r T_spec φ (fun _ => k) =
          twoOscCap k T_spec (clrCost r k) (Real.cos (φ 0 - φ 1))) ∧
      s2SpectralFreeCap r0Profile edge2 r T_spec 0 x hx (fun _ => k) =
        twoOscCap k T_spec (profileCost0 r0Profile r k) (dotProduct (x 0) (x 1)) ∧
      (∀ c : ℝ, HasDerivAt (twoOscCap k T_spec (profileCost0 r0Profile r k))
        (k - 2 * T_spec * c / (1 + c ^ 2)) c)) ∧
    -- (2) Sharp bifurcation at T_spec = k on s2SpectralFreeCap over ALL unit pairs
    (∀ (r T_spec k : ℝ), 0 < r → ∀ (hk : 0 < k), 0 < T_spec →
      (T_spec ≤ k →
        ∀ (x : Fin 2 → Fin 3 → ℝ) (hx : ∀ i, vecNormSq (x i) = 1),
          dotProduct (x 0) (x 1) < 1 →
          s2SpectralFreeCap r0Profile edge2 r T_spec 0 x hx (fun _ => k) <
            s2SpectralFreeCap r0Profile edge2 r T_spec 0 (pairSpin 1)
              (pairSpin_unit (by norm_num) le_rfl) (fun _ => k)) ∧
      (∀ (hTgt : k < T_spec),
        let cstar := twoOscOptAlign k T_spec
        0 < cstar ∧ cstar < 1 ∧
        deriv (twoOscCap k T_spec (profileCost0 r0Profile r k)) 1 = k - T_spec ∧
        deriv (twoOscCap k T_spec (profileCost0 r0Profile r k)) 1 < 0 ∧
        (∀ (x : Fin 2 → Fin 3 → ℝ) (hx : ∀ i, vecNormSq (x i) = 1),
          dotProduct (x 0) (x 1) ≠ cstar →
          s2SpectralFreeCap r0Profile edge2 r T_spec 0 x hx (fun _ => k) <
            s2SpectralFreeCap r0Profile edge2 r T_spec 0 (pairSpin cstar)
              (pairSpin_opt_unit hk hTgt) (fun _ => k)) ∧
        s2SpectralFreeCap r0Profile edge2 r T_spec 0 (pairSpin 1)
            (pairSpin_unit (by norm_num) le_rfl) (fun _ => k) <
          s2SpectralFreeCap r0Profile edge2 r T_spec 0 (pairSpin cstar)
            (pairSpin_opt_unit hk hTgt) (fun _ => k) ∧
        s2SpectralFreeCap r0Profile edge2 r T_spec 0 (pairSpin 0)
            (pairSpin_unit (by norm_num) (by norm_num)) (fun _ => k) <
          s2SpectralFreeCap r0Profile edge2 r T_spec 0 (pairSpin cstar)
            (pairSpin_opt_unit hk hTgt) (fun _ => k))) ∧
    -- (3) Continuous regime transition, exact coupled living Spine.clr branch, & Stationary Ignorance ceiling
    (∀ (r η T_spec k_star : ℝ) (hr4 : 4 < r), 0 < η → 0 < T_spec → ∀ (hk_star : 0 < k_star)
      (hclr_star : Spine.clr 1 r⁻¹ 0 k_star = 0),
      ContinuousOn (fun k => twoOscRegimeAlign k T_spec) (Set.Ioi 0) ∧
      StrictMonoOn (fun k => twoOscOptAlign k T_spec) (Set.Ioo 0 T_spec) ∧
      (T_spec ≤ k_star →
        Spine.clr η r⁻¹ 0 k_star = 0 ∧
        ∀ (x : Fin 2 → Fin 3 → ℝ) (hx : ∀ i, vecNormSq (x i) = 1),
          s2SpectralFreeCap r0Profile edge2 r T_spec 0 x hx (fun _ => k_star) ≤
            s2SpectralFreeCap r0Profile edge2 r T_spec 0 (pairSpin 1)
              (pairSpin_unit (by norm_num) le_rfl) (fun _ => k_star)) ∧
      (∀ (hTgt : k_star < T_spec),
        let cstar := twoOscOptAlign k_star T_spec
        s2SpectralFreeCap r0Profile edge2 r T_spec 0 (pairSpin 1)
            (pairSpin_unit (by norm_num) le_rfl) (fun _ => k_star) <
          s2SpectralFreeCap r0Profile edge2 r T_spec 0 (pairSpin cstar)
            (pairSpin_opt_unit hk_star hTgt) (fun _ => k_star)) ∧
      (∀ (k : ℝ) (hk : 0 < k) (hklts : k < k_star),
        let c_br := 2 * k / (r * R0 k)
        let T_br := k * (1 + c_br ^ 2) / (2 * c_br)
        4 / r < c_br ∧ c_br < 1 ∧ k < T_br ∧
        twoOscOptAlign k T_br = c_br ∧
        Spine.clr η r⁻¹ (Real.arccos c_br) k = 0 ∧
        ∀ (x : Fin 2 → Fin 3 → ℝ) (hx : ∀ i, vecNormSq (x i) = 1),
          dotProduct (x 0) (x 1) ≠ c_br →
          s2SpectralFreeCap r0Profile edge2 r T_br 0 x hx (fun _ => k) <
            s2SpectralFreeCap r0Profile edge2 r T_br 0 (pairSpin c_br)
              (pairSpin_branch_unit hr4 hk_star hclr_star hk hklts) (fun _ => k)) ∧
      (∀ k T : ℝ, 0 < k → k < T → k * (r ^ 2 + 16) / (8 * r) ≤ T →
        twoOscOptAlign k T ≤ 4 / r ∧
        Spine.clr η r⁻¹ (Real.arccos (twoOscOptAlign k T)) k < 0)) := by
  have hred_s2 : ∀ (r T_spec k : ℝ) (x : Fin 2 → Fin 3 → ℝ) (hx : ∀ i, vecNormSq (x i) = 1),
      0 ≤ k →
      s2SpectralFreeCap r0Profile edge2 r T_spec 0 x hx (fun _ => k) =
        twoOscCap k T_spec (profileCost0 r0Profile r k) (dotProduct (x 0) (x 1)) := by
    intro r T_spec k x hx hk
    unfold s2SpectralFreeCap twoOscCap
    rw [s2NetworkFreeCap_eq_sdNetworkFreeCap_rcb r0Profile edge2 r 0 x hx (fun _ => k) (fun _ => hk),
      pair_gram_PR x hx]
    unfold sdNetworkFreeCap
    simp [edge2]
  refine ⟨?_, ?_, ?_⟩
  · -- Part 1: exact reductions + derivative
    intro r T_spec k φ x hx _ hk
    refine ⟨?_, hred_s2 r T_spec k x hx hk, fun c => twoOscCap_hasDerivAt k T_spec (profileCost0 r0Profile r k) c⟩
    intro _
    unfold phaseSpectralFreeCap JointCoherenceAscent.freeCapital twoOscCap
    have hPR : participationRatio (gramMatrix (circleZ φ)) =
        2 / (1 + (Real.cos (φ 0 - φ 1)) ^ 2) := by
      have hunit : ∀ i : Fin 2, vecNormSq (circleZ φ i) = 1 := fun i => by
        unfold vecNormSq dotProduct circleZ
        simpa [Fin.sum_univ_two, sq] using Real.cos_sq_add_sin_sq (φ i)
      have hdot : dotProduct (circleZ φ 0) (circleZ φ 1) = Real.cos (φ 0 - φ 1) := by
        simp [circleZ, dotProduct, Fin.sum_univ_two, Real.cos_sub]
      rw [pair_gram_PR (circleZ φ) hunit, hdot]
    rw [hPR]
    simp only [edge2, bondDiff, Finset.univ_unique, Fin.default_eq_zero, Finset.sum_singleton,
      Real.cos_sub]
  · -- Part 2: sharp bifurcation at T_spec = k
    intro r T_spec k _ hk hTpos
    refine ⟨?_, ?_⟩
    · intro hTle x hx hlt
      rw [hred_s2 r T_spec k x hx hk.le,
        hred_s2 r T_spec k (pairSpin 1) (pairSpin_unit (by norm_num) le_rfl) hk.le,
        pairSpin_dot]
      exact twoOscCap_locked_unique_max hk hTpos hTle _ (unit_pair_dot_bounds (hx 0) (hx 1)).1 hlt
    · intro hTgt
      dsimp only
      set cstar := twoOscOptAlign k T_spec
      obtain ⟨hcpos, hclt1, _, _⟩ := twoOscOptAlign_props hk hTgt
      have hd1 : deriv (twoOscCap k T_spec (profileCost0 r0Profile r k)) 1 = k - T_spec := by
        rw [(twoOscCap_hasDerivAt k T_spec (profileCost0 r0Profile r k) 1).deriv]
        ring
      have hmax : ∀ (x : Fin 2 → Fin 3 → ℝ) (hx : ∀ i, vecNormSq (x i) = 1),
          dotProduct (x 0) (x 1) ≠ cstar →
          s2SpectralFreeCap r0Profile edge2 r T_spec 0 x hx (fun _ => k) <
            s2SpectralFreeCap r0Profile edge2 r T_spec 0 (pairSpin cstar)
              (pairSpin_opt_unit hk hTgt) (fun _ => k) := by
        intro x hx hne
        rw [hred_s2 r T_spec k x hx hk.le,
          hred_s2 r T_spec k (pairSpin cstar) (pairSpin_opt_unit hk hTgt) hk.le,
          pairSpin_dot]
        have hb := unit_pair_dot_bounds (hx 0) (hx 1)
        exact twoOscCap_diff_unique_max hk hTgt _ hb.1 hb.2 hne
      refine ⟨hcpos, hclt1, hd1, by linarith, hmax, ?_, ?_⟩
      · exact hmax (pairSpin 1) (pairSpin_unit (by norm_num) le_rfl) (by rw [pairSpin_dot]; exact hclt1.ne')
      · exact hmax (pairSpin 0) (pairSpin_unit (by norm_num) (by norm_num)) (by rw [pairSpin_dot]; exact hcpos.ne)
  · -- Part 3: continuous transition, coupled living branch, & Stationary Ignorance ceiling
    intro r η T_spec k_star hr4 hη hTpos hk_star hclr_star
    have hr : 0 < r := by linarith
    refine ⟨twoOscRegimeAlign_continuousOn hTpos, twoOscOptAlign_strictMonoOn hTpos, ?_, ?_, ?_, ?_⟩
    · intro hTle
      have hclrη : Spine.clr η r⁻¹ 0 k_star = 0 := by
        unfold Spine.clr at hclr_star ⊢
        have : R0 k_star * Real.cos 0 - 2 * r⁻¹ * k_star = 0 := by simpa using hclr_star
        rw [this, mul_zero]
      refine ⟨hclrη, fun x hx => ?_⟩
      have hb := unit_pair_dot_bounds (hx 0) (hx 1)
      rcases eq_or_lt_of_le hb.2 with heq1 | hlt1
      · rw [hred_s2 r T_spec k_star x hx hk_star.le,
          hred_s2 r T_spec k_star (pairSpin 1) (pairSpin_unit (by norm_num) le_rfl) hk_star.le,
          pairSpin_dot, heq1]
      · rw [hred_s2 r T_spec k_star x hx hk_star.le,
          hred_s2 r T_spec k_star (pairSpin 1) (pairSpin_unit (by norm_num) le_rfl) hk_star.le,
          pairSpin_dot]
        exact (twoOscCap_locked_unique_max hk_star hTpos hTle _ hb.1 hlt1).le
    · intro hTgt
      dsimp only
      obtain ⟨_, hclt1, _, _⟩ := twoOscOptAlign_props hk_star hTgt
      rw [hred_s2 r T_spec k_star (pairSpin 1) (pairSpin_unit (by norm_num) le_rfl) hk_star.le,
        hred_s2 r T_spec k_star (pairSpin (twoOscOptAlign k_star T_spec))
          (pairSpin_opt_unit hk_star hTgt) hk_star.le,
        pairSpin_dot, pairSpin_dot]
      exact twoOscCap_diff_unique_max hk_star hTgt 1 (by norm_num) le_rfl hclt1.ne'
    · intro k hkpos hklts
      dsimp only
      set c_br := 2 * k / (r * R0 k)
      set T_br := k * (1 + c_br ^ 2) / (2 * c_br)
      have hR_k : 0 < R0 k := r0Profile.pos_on_pos hkpos
      have hR_half : R0 k < k / 2 := SettledLattice.R0_lt_half hkpos
      have hc_gt : 4 / r < c_br := by
        unfold c_br
        rw [div_lt_div_iff₀ hr (mul_pos hr hR_k)]
        nlinarith [hr, hR_half]
      have hc_pos : 0 < c_br := lt_trans (by positivity) hc_gt
      have hR_star_eq : R0 k_star = 2 * k_star / r := by
        unfold Spine.clr at hclr_star
        rw [Real.cos_zero, mul_one] at hclr_star
        have h0 : R0 k_star - 2 * r⁻¹ * k_star = 0 := by simpa using hclr_star
        field_simp [hr.ne'] at h0 ⊢; linarith
      have hc_lt1 : c_br < 1 := by
        have hrat : k / R0 k < k_star / R0 k_star :=
          SettledLattice.ratio_strictMonoOn hkpos hk_star hklts
        have hks : k_star / R0 k_star = r / 2 := by
          rw [hR_star_eq]; field_simp [hr.ne', hk_star.ne']
        rw [hks] at hrat
        have h1 : k < (r / 2) * R0 k := (div_lt_iff₀ hR_k).mp hrat
        unfold c_br
        rw [div_lt_one (mul_pos hr hR_k)]
        linarith
      have hT_gt : k < T_br := by
        unfold T_br
        rw [lt_div_iff₀ (by positivity)]
        have hsq : 0 < (1 - c_br) ^ 2 := sq_pos_of_pos (by linarith)
        nlinarith
      have hopt : twoOscOptAlign k T_br = c_br := by
        unfold twoOscOptAlign
        have hsq_id : T_br ^ 2 - k ^ 2 = (k * (1 - c_br ^ 2) / (2 * c_br)) ^ 2 := by
          unfold T_br; field_simp [hc_pos.ne']; ring
        have hnn : 0 ≤ k * (1 - c_br ^ 2) / (2 * c_br) := by
          have : 0 ≤ 1 - c_br ^ 2 := by nlinarith
          positivity
        rw [hsq_id, Real.sqrt_sq hnn]
        have hden : T_br + k * (1 - c_br ^ 2) / (2 * c_br) = k / c_br := by
          unfold T_br; field_simp [hc_pos.ne']; ring
        rw [hden]; field_simp [hkpos.ne', hc_pos.ne']
      have hclr_zero : Spine.clr η r⁻¹ (Real.arccos c_br) k = 0 := by
        unfold Spine.clr
        rw [Real.cos_arccos (by linarith) hc_lt1.le]
        unfold c_br
        field_simp [hr.ne', hR_k.ne']
        ring
      refine ⟨hc_gt, hc_lt1, hT_gt, hopt, hclr_zero, fun x hx hne => ?_⟩
      rw [hred_s2 r T_br k x hx hkpos.le,
        hred_s2 r T_br k (pairSpin c_br) (pairSpin_branch_unit hr4 hk_star hclr_star hkpos hklts) hkpos.le,
        pairSpin_dot, ← hopt]
      have hb := unit_pair_dot_bounds (hx 0) (hx 1)
      exact twoOscCap_diff_unique_max hkpos hT_gt _ hb.1 hb.2 (by rw [hopt]; exact hne)
    · intro k T hkpos hTgt hTbig
      obtain ⟨hcpos, hclt1, _, hsum⟩ := twoOscOptAlign_props hkpos hTgt
      set c := twoOscOptAlign k T
      have hcle : c ≤ 4 / r := by
        by_contra hgt
        push Not at hgt
        have h1 : c + 1 / c < 4 / r + r / 4 := by
          have hsub : (4 / r + r / 4) - (c + 1 / c) = (c - 4 / r) * (r / (4 * c) - 1) := by
            field_simp [hr.ne', hcpos.ne']; ring
          have hfac1 : 0 < c - 4 / r := by linarith
          have hfac2 : 0 < r / (4 * c) - 1 := by
            rw [sub_pos, one_lt_div (by positivity)]
            nlinarith [hr4, hclt1]
          linarith [mul_pos hfac1 hfac2]
        have h2 : 2 * T / k < (r ^ 2 + 16) / (4 * r) := by
          rw [← hsum]
          have heq : 4 / r + r / 4 = (r ^ 2 + 16) / (4 * r) := by field_simp [hr.ne']; ring
          linarith
        have h3 : T < k * (r ^ 2 + 16) / (8 * r) := by
          rw [div_lt_div_iff₀ hkpos (by positivity)] at h2
          rw [lt_div_iff₀ (by positivity)]
          linarith
        linarith
      have hclr_neg : Spine.clr η r⁻¹ (Real.arccos c) k < 0 := by
        unfold Spine.clr
        rw [Real.cos_arccos (by linarith) hclt1.le]
        have hRlt : R0 k < k / 2 := SettledLattice.R0_lt_half hkpos
        have hRpos : 0 < R0 k := r0Profile.pos_on_pos hkpos
        have h1 : R0 k * c ≤ R0 k * (4 / r) := mul_le_mul_of_nonneg_left hcle hRpos.le
        have h2 : R0 k * (4 / r) < (k / 2) * (4 / r) :=
          mul_lt_mul_of_pos_right hRlt (by positivity)
        have h3 : (k / 2) * (4 / r) = 2 * r⁻¹ * k := by field_simp [hr.ne']; ring
        have hbr : R0 k * c - 2 * r⁻¹ * k < 0 := by linarith
        exact mul_neg_of_pos_of_neg hη hbr
      exact ⟨hcle, hclr_neg⟩

end Node1TwoOscBifurcation

/-! ## Section 3 — Node 2: Exact Recursive Gauge-Transported Diversity Decomposition -/

section Node2RecursiveDiversity

private lemma conj_orth_symm {D : ℕ} {ρ U : Matrix (Fin D) (Fin D) ℝ} (hρ : ρᵀ = ρ) :
    (U * ρ * Uᵀ)ᵀ = U * ρ * Uᵀ := by
  rw [Matrix.transpose_mul, Matrix.transpose_mul, Matrix.transpose_transpose, hρ, Matrix.mul_assoc]

private lemma conj_orth_trace {D : ℕ} {ρ U : Matrix (Fin D) (Fin D) ℝ} (hU : Uᵀ * U = 1) :
    Matrix.trace (U * ρ * Uᵀ) = Matrix.trace ρ := by
  rw [Matrix.trace_mul_cycle, hU, Matrix.one_mul]

private lemma conj_orth_trace_sq {D : ℕ} {ρ U : Matrix (Fin D) (Fin D) ℝ} (hU : Uᵀ * U = 1) :
    Matrix.trace ((U * ρ * Uᵀ) * (U * ρ * Uᵀ)) = Matrix.trace (ρ * ρ) := by
  have hsq : (U * ρ * Uᵀ) * (U * ρ * Uᵀ) = U * (ρ * ρ) * Uᵀ := by
    calc (U * ρ * Uᵀ) * (U * ρ * Uᵀ)
        = U * ρ * (Uᵀ * U) * ρ * Uᵀ := by simp only [Matrix.mul_assoc]
      _ = U * ρ * 1 * ρ * Uᵀ := by rw [hU]
      _ = U * (ρ * ρ) * Uᵀ := by simp only [Matrix.mul_one, Matrix.mul_assoc]
  rw [hsq, conj_orth_trace hU]

private lemma conj_orth_linearDiversity {D : ℕ} {ρ U : Matrix (Fin D) (Fin D) ℝ} (hU : Uᵀ * U = 1) :
    linearDiversity (U * ρ * Uᵀ) = linearDiversity ρ := by
  unfold linearDiversity
  rw [conj_orth_trace_sq hU]

private lemma conj_orth_posSemidef {D : ℕ} {ρ U : Matrix (Fin D) (Fin D) ℝ}
    (hρ : ρ.PosSemidef) : (U * ρ * Uᵀ).PosSemidef := by
  have h := hρ.mul_mul_conjTranspose_same U
  simpa using h

private lemma linearDiversity_single_step {K D : ℕ} (w : Fin K → ℝ)
    (ρ U : Fin K → Matrix (Fin D) (Fin D) ℝ)
    (hρ : ∀ a, (ρ a)ᵀ = ρ a) (hU : ∀ a, (U a)ᵀ * U a = 1) (hw : ∑ a, w a = 1) :
    let ρ_tr : Fin K → Matrix (Fin D) (Fin D) ℝ := fun a => U a * ρ a * (U a)ᵀ
    let ρ_P : Matrix (Fin D) (Fin D) ℝ := ∑ a, w a • ρ_tr a
    ρ_Pᵀ = ρ_P ∧
    linearDiversity ρ_P =
      (∑ a, w a * linearDiversity (ρ a)) +
        ∑ a, w a * ZeroNNFrontier.frobSq (ρ_tr a - ρ_P) := by
  dsimp only
  set ρ_tr : Fin K → Matrix (Fin D) (Fin D) ℝ := fun a => U a * ρ a * (U a)ᵀ
  set ρ_P : Matrix (Fin D) (Fin D) ℝ := ∑ a, w a • ρ_tr a
  have hρ_tr_symm : ∀ a, (ρ_tr a)ᵀ = ρ_tr a := fun a => conj_orth_symm (hρ a)
  have hP_symm : ρ_Pᵀ = ρ_P := by
    unfold ρ_P
    rw [Matrix.transpose_sum]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [Matrix.transpose_smul, hρ_tr_symm a]
  have hsurplus : ∑ a, w a * ZeroNNFrontier.frobSq (ρ_tr a - ρ_P) =
      (∑ a, w a * ZeroNNFrontier.frobSq (ρ_tr a)) - ZeroNNFrontier.frobSq ρ_P := by
    simp_rw [frobSq_sub_expand, mul_add, mul_sub, Finset.sum_add_distrib, Finset.sum_sub_distrib]
    have hmid : ∑ a, w a * (2 * ZeroNNFrontier.frobInner (ρ_tr a) ρ_P) =
        2 * ZeroNNFrontier.frobSq ρ_P := by
      have h1 : ∀ a, w a * (2 * ZeroNNFrontier.frobInner (ρ_tr a) ρ_P) =
          2 * (∑ i : Fin D, ∑ j : Fin D, (w a * ρ_tr a i j) * ρ_P i j) := fun a => by
        unfold ZeroNNFrontier.frobInner
        simp_rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
      simp_rw [h1, ← Finset.mul_sum]
      congr 1
      rw [Finset.sum_comm]
      unfold ZeroNNFrontier.frobSq
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [← Finset.sum_mul, sq]
      congr 1
      simp only [ρ_P, Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul]
    have hlast : ∑ a, w a * ZeroNNFrontier.frobSq ρ_P = ZeroNNFrontier.frobSq ρ_P := by
      rw [← Finset.sum_mul, hw, one_mul]
    rw [hmid, hlast]; ring
  have hdecomp : linearDiversity ρ_P =
      (∑ a, w a * linearDiversity (ρ a)) + ∑ a, w a * ZeroNNFrontier.frobSq (ρ_tr a - ρ_P) := by
    rw [hsurplus]
    have htr_P : ZeroNNFrontier.frobSq ρ_P = Matrix.trace (ρ_P * ρ_P) :=
      frobSq_eq_trace_mul_self hP_symm
    have htr_a : ∀ a, ZeroNNFrontier.frobSq (ρ_tr a) = Matrix.trace (ρ a * ρ a) := fun a => by
      rw [frobSq_eq_trace_mul_self (hρ_tr_symm a), conj_orth_trace_sq (hU a)]
    simp_rw [htr_a, htr_P, linearDiversity, mul_sub, mul_one, Finset.sum_sub_distrib, hw]
    ring
  exact ⟨hP_symm, hdecomp⟩

private lemma treeState_symm {D : ℕ} (T : DiversityTree D) (hV : T.Valid) :
    (treeState T)ᵀ = treeState T := by
  induction T with
  | leaf ρ => exact hV
  | node w U ch ih =>
    rcases hV with ⟨_, _, hch⟩
    simp only [treeState, Matrix.transpose_sum]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [Matrix.transpose_smul, conj_orth_symm (ih a (hch a))]

private lemma tree_no_double_counting {D : ℕ} (T : DiversityTree D) (hV : T.Valid) :
    linearDiversity (treeState T) = treeLeafAvgDiv T + treeBetweenSurplus T := by
  induction T with
  | leaf ρ => simp [treeState, treeLeafAvgDiv, treeBetweenSurplus]
  | node w U ch ih =>
    rcases hV with ⟨hw, hU, hch⟩
    have hsym : ∀ a, (treeState (ch a))ᵀ = treeState (ch a) := fun a => treeState_symm (ch a) (hch a)
    have hstep := (linearDiversity_single_step w (fun a => treeState (ch a)) U hsym hU hw).2
    simp only [treeState, treeLeafAvgDiv, treeBetweenSurplus]
    rw [hstep]
    have hrec : ∀ a, w a * linearDiversity (treeState (ch a)) =
        w a * treeLeafAvgDiv (ch a) + w a * treeBetweenSurplus (ch a) := fun a => by
      rw [ih a (hch a)]; ring
    simp_rw [hrec, Finset.sum_add_distrib]
    ring

private lemma treeBetweenSurplus_nonneg {D : ℕ} (T : DiversityTree D) (hnn : T.NonnegWeights) :
    0 ≤ treeBetweenSurplus T := by
  induction T with
  | leaf _ => simp [treeBetweenSurplus]
  | node w U ch ih =>
    rcases hnn with ⟨hw, hch⟩
    simp only [treeBetweenSurplus]
    exact add_nonneg
      (Finset.sum_nonneg fun a _ => mul_nonneg (hw a) (ih a (hch a)))
      (Finset.sum_nonneg fun a _ => mul_nonneg (hw a) (frobSq_nonneg_rcb _))

private lemma symm_unitTrace_trace_sq_ge_inv_dim {D : ℕ} (hD : 0 < D)
    {ρ : Matrix (Fin D) (Fin D) ℝ} (hρ : ρᵀ = ρ) (htr : Matrix.trace ρ = 1) :
    1 / (D : ℝ) ≤ Matrix.trace (ρ * ρ) := by
  rw [← frobSq_eq_trace_mul_self hρ]
  have hcs : (∑ i : Fin D, ρ i i) ^ 2 ≤ (D : ℝ) * ∑ i : Fin D, (ρ i i) ^ 2 := by
    have h := sq_sum_le_card_mul_sum_sq (s := (Finset.univ : Finset (Fin D))) (f := fun i => ρ i i)
    simpa [Fintype.card_fin] using h
  have hdiag : ∑ i : Fin D, (ρ i i) ^ 2 ≤ ZeroNNFrontier.frobSq ρ := by
    unfold ZeroNNFrontier.frobSq
    refine Finset.sum_le_sum fun i _ => ?_
    exact Finset.single_le_sum (fun j _ => sq_nonneg (ρ i j)) (Finset.mem_univ i)
  have htr' : ∑ i : Fin D, ρ i i = 1 := htr
  rw [htr', one_pow] at hcs
  have hDpos : (0 : ℝ) < (D : ℝ) := Nat.cast_pos.mpr hD
  rw [div_le_iff₀ hDpos]
  nlinarith

private lemma psd_unitTrace_trace_sq_le_one {D : ℕ} {ρ : Matrix (Fin D) (Fin D) ℝ}
    (hpsd : ρ.PosSemidef) (htr : Matrix.trace ρ = 1) :
    Matrix.trace (ρ * ρ) ≤ 1 := by
  have hH : ρ.IsHermitian := hpsd.isHermitian
  have hspec := hH.spectral_theorem
  set U : Matrix (Fin D) (Fin D) ℝ := (hH.eigenvectorUnitary : Matrix (Fin D) (Fin D) ℝ)
  set Λ : Matrix (Fin D) (Fin D) ℝ := Matrix.diagonal (RCLike.ofReal ∘ hH.eigenvalues)
  have hU_orth : Uᵀ * U = 1 := by
    have hu := (Matrix.mem_unitaryGroup_iff'.mp hH.eigenvectorUnitary.prop)
    simpa [U, Matrix.star_eq_conjTranspose] using hu
  have hρ_eq : ρ = U * Λ * Uᵀ := by
    simpa [U, Λ, Unitary.conjStarAlgAut_apply, Matrix.star_eq_conjTranspose] using hspec
  have htr_ev : ∑ i : Fin D, hH.eigenvalues i = 1 := by
    have h1 : Matrix.trace ρ = Matrix.trace Λ := by
      rw [hρ_eq, conj_orth_trace hU_orth]
    rw [htr] at h1
    simpa [Λ, Matrix.trace_diagonal] using h1.symm
  have htr_sq : Matrix.trace (ρ * ρ) = ∑ i : Fin D, (hH.eigenvalues i) ^ 2 := by
    calc Matrix.trace (ρ * ρ)
        = Matrix.trace ((U * Λ * Uᵀ) * (U * Λ * Uᵀ)) := by rw [hρ_eq]
      _ = Matrix.trace (Λ * Λ) := conj_orth_trace_sq hU_orth
      _ = ∑ i : Fin D, (hH.eigenvalues i) ^ 2 := by
        simp [Λ, Matrix.diagonal_mul_diagonal, Matrix.trace_diagonal, sq]
  rw [htr_sq]
  have hev_nn : ∀ i : Fin D, 0 ≤ hH.eigenvalues i := fun i => hpsd.eigenvalues_nonneg i
  have hle : ∑ i : Fin D, (hH.eigenvalues i) ^ 2 ≤ (∑ i : Fin D, hH.eigenvalues i) ^ 2 := by
    have h1 : (∑ i : Fin D, hH.eigenvalues i) ^ 2 =
        (∑ i : Fin D, (hH.eigenvalues i) ^ 2) +
        ∑ i : Fin D, ∑ j : Fin D, if i ≠ j then hH.eigenvalues i * hH.eigenvalues j else 0 := by
      rw [sq, Finset.sum_mul]
      simp_rw [Finset.mul_sum]
      have hsplit : ∀ i j : Fin D,
          hH.eigenvalues i * hH.eigenvalues j =
          (if i = j then (hH.eigenvalues i) ^ 2 else 0) +
          (if i ≠ j then hH.eigenvalues i * hH.eigenvalues j else 0) := fun i j => by
        by_cases h : i = j
        · subst h; simp only [↓reduceIte, ne_eq, not_true_eq_false, add_zero, sq]
        · simp only [h, ↓reduceIte, ne_eq, not_false_eq_true, zero_add]
      have hrow : ∀ i : Fin D,
          (∑ j : Fin D, hH.eigenvalues i * hH.eigenvalues j) =
          (hH.eigenvalues i) ^ 2 +
            ∑ j : Fin D, (if i ≠ j then hH.eigenvalues i * hH.eigenvalues j else 0) := fun i => by
        rw [Finset.sum_congr rfl fun j _ => hsplit i j, Finset.sum_add_distrib]
        congr 1
        rw [Finset.sum_ite_eq]
        simp only [Finset.mem_univ, ↓reduceIte]
      simp_rw [hrow, Finset.sum_add_distrib]
    have hcross : 0 ≤ ∑ i : Fin D, ∑ j : Fin D,
        if i ≠ j then hH.eigenvalues i * hH.eigenvalues j else 0 :=
      Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => by
        split_ifs
        · exact mul_nonneg (hev_nn i) (hev_nn j)
        · exact le_rfl
    linarith
  rw [htr_ev, one_pow] at hle
  exact hle

/-- **Node 2 (`recursive_gauge_transported_diversity_decomposition_math`, `.mathematics`,
`standalone_mathematics`):**
Proves the exact recursive no-double-counting diversity decomposition across arbitrary finite
gauge-transported hierarchies and its exact monotone correspondence with Rényi-2 spectral richness:
1. **Orthogonal Invariance & Convex Density Closure:** Conjugation `ρ ↦ U ρ Uᵀ` (`Uᵀ U = 1`)
   preserves symmetry, trace, PSD, and `linearDiversity`; convex combinations of transported PSD
   unit-trace children remain symmetric PSD unit-trace.
2. **Exact Single-Step No-Double-Counting Identity & Surplus Characterization:**
   `linearDiversity ρ_P = ∑_a w_a linearDiversity (ρ_a) + ∑_a w_a ‖U_a ρ_a U_aᵀ - ρ_P‖_F²`,
   with nonnegative between-child surplus for `w_a ≥ 0` that vanishes iff `U_a ρ_a U_aᵀ = ρ_P`
   for every active child `w_a > 0`.
3. **Arbitrary-Depth Finite Tree Telescoping (`DiversityTree D`) & Explicit Two-Tier Identity:**
   For every valid finite tree `T`, `linearDiversity (treeState T) = treeLeafAvgDiv T + treeBetweenSurplus T`
   with `0 ≤ treeBetweenSurplus T` (nonnegative weights), specializing explicitly to a 2-tier hierarchy
   with zero double-counting between leaf, intermediate, and top scales.
4. **Exact Monotone Correspondence with Rényi-2 Spectral Richness (`S₂ = log PR = -log(1 - D)`):**
   For `0 < D` and PSD unit-trace `ρ`, `0 ≤ linearDiversity ρ ≤ 1 - 1 / D < 1`; for any symmetric
   unit-trace `ρ` with `linearDiversity ρ < 1`, `PR(ρ) = 1 / (1 - D(ρ))`,
   `S₂(ρ) = log PR(ρ) = -log(1 - D(ρ))`, and `D(ρ₁) < D(ρ₂) ↔ S₂(ρ₁) < S₂(ρ₂)`. -/
theorem recursive_gauge_transported_diversity_decomposition_math :
    -- (1) Orthogonal invariance & convex density closure
    (∀ {K D : ℕ} (w : Fin K → ℝ) (ρ U : Fin K → Matrix (Fin D) (Fin D) ℝ),
      (∀ a, (ρ a)ᵀ = ρ a) → (∀ a, (U a)ᵀ * U a = 1) →
      (∀ a, (U a * ρ a * (U a)ᵀ)ᵀ = U a * ρ a * (U a)ᵀ ∧
        Matrix.trace (U a * ρ a * (U a)ᵀ) = Matrix.trace (ρ a) ∧
        linearDiversity (U a * ρ a * (U a)ᵀ) = linearDiversity (ρ a) ∧
        ((ρ a).PosSemidef → (U a * ρ a * (U a)ᵀ).PosSemidef)) ∧
      ((∀ a, 0 ≤ w a) → ∑ a, w a = 1 → (∀ a, (ρ a).PosSemidef) → (∀ a, Matrix.trace (ρ a) = 1) →
        let ρ_P := ∑ a, w a • (U a * ρ a * (U a)ᵀ)
        ρ_Pᵀ = ρ_P ∧ ρ_P.PosSemidef ∧ Matrix.trace ρ_P = 1)) ∧
    -- (2) Exact single-step no-double-counting identity & zero-surplus iff
    (∀ {K D : ℕ} (w : Fin K → ℝ) (ρ U : Fin K → Matrix (Fin D) (Fin D) ℝ),
      (∀ a, (ρ a)ᵀ = ρ a) → (∀ a, (U a)ᵀ * U a = 1) → ∑ a, w a = 1 →
      let ρ_tr : Fin K → Matrix (Fin D) (Fin D) ℝ := fun a => U a * ρ a * (U a)ᵀ
      let ρ_P : Matrix (Fin D) (Fin D) ℝ := ∑ a, w a • ρ_tr a
      linearDiversity ρ_P =
        (∑ a, w a * linearDiversity (ρ a)) + ∑ a, w a * ZeroNNFrontier.frobSq (ρ_tr a - ρ_P) ∧
      ((∀ a, 0 ≤ w a) →
        0 ≤ ∑ a, w a * ZeroNNFrontier.frobSq (ρ_tr a - ρ_P) ∧
        ∑ a, w a * linearDiversity (ρ a) ≤ linearDiversity ρ_P ∧
        (∑ a, w a * ZeroNNFrontier.frobSq (ρ_tr a - ρ_P) = 0 ↔
          ∀ a, 0 < w a → ρ_tr a = ρ_P))) ∧
    -- (3) Arbitrary-depth DiversityTree telescoping & explicit 2-tier identity
    ((∀ {D : ℕ} (T : DiversityTree D), T.Valid →
        linearDiversity (treeState T) = treeLeafAvgDiv T + treeBetweenSurplus T ∧
        (T.NonnegWeights → 0 ≤ treeBetweenSurplus T)) ∧
     (∀ {K L D : ℕ} (W : Fin K → ℝ) (w : Fin K → Fin L → ℝ)
        (ρ : Fin K → Fin L → Matrix (Fin D) (Fin D) ℝ)
        (U : Fin K → Fin L → Matrix (Fin D) (Fin D) ℝ)
        (V : Fin K → Matrix (Fin D) (Fin D) ℝ),
        (∀ a b, (ρ a b)ᵀ = ρ a b) →
        (∀ a b, (U a b)ᵀ * U a b = 1) →
        (∀ a, (V a)ᵀ * V a = 1) →
        ∑ a, W a = 1 → (∀ a, ∑ b, w a b = 1) →
        let ρ_mid : Fin K → Matrix (Fin D) (Fin D) ℝ :=
          fun a => ∑ b, w a b • (U a b * ρ a b * (U a b)ᵀ)
        let ρ_top : Matrix (Fin D) (Fin D) ℝ :=
          ∑ a, W a • (V a * ρ_mid a * (V a)ᵀ)
        linearDiversity ρ_top =
          (∑ a, W a * ∑ b, w a b * linearDiversity (ρ a b)) +
          (∑ a, W a * ∑ b, w a b * ZeroNNFrontier.frobSq (U a b * ρ a b * (U a b)ᵀ - ρ_mid a)) +
          (∑ a, W a * ZeroNNFrontier.frobSq (V a * ρ_mid a * (V a)ᵀ - ρ_top)))) ∧
    -- (4) Exact bounds & monotone correspondence with PR and Rényi-2 entropy S₂
    (∀ {D : ℕ} (ρ₁ ρ₂ : Matrix (Fin D) (Fin D) ℝ),
      (0 < D → ρ₁.PosSemidef → Matrix.trace ρ₁ = 1 →
        0 ≤ linearDiversity ρ₁ ∧ linearDiversity ρ₁ ≤ 1 - 1 / (D : ℝ) ∧ linearDiversity ρ₁ < 1) ∧
      (ρ₁ᵀ = ρ₁ → Matrix.trace ρ₁ = 1 → linearDiversity ρ₁ < 1 →
        participationRatio ρ₁ = 1 / (1 - linearDiversity ρ₁) ∧
        renyi2Entropy ρ₁ = Real.log (participationRatio ρ₁) ∧
        renyi2Entropy ρ₁ = -Real.log (1 - linearDiversity ρ₁)) ∧
      (ρ₁ᵀ = ρ₁ → ρ₂ᵀ = ρ₂ → Matrix.trace ρ₁ = 1 → Matrix.trace ρ₂ = 1 →
        linearDiversity ρ₁ < 1 → linearDiversity ρ₂ < 1 →
        (linearDiversity ρ₁ < linearDiversity ρ₂ ↔ renyi2Entropy ρ₁ < renyi2Entropy ρ₂) ∧
        (linearDiversity ρ₁ ≤ linearDiversity ρ₂ ↔ renyi2Entropy ρ₁ ≤ renyi2Entropy ρ₂))) := by
  refine ⟨?_, ?_, ⟨?_, ?_⟩, ?_⟩
  · -- Part 1
    intro K D w ρ U hρ hU
    refine ⟨fun a => ⟨conj_orth_symm (hρ a), conj_orth_trace (hU a),
      conj_orth_linearDiversity (hU a), conj_orth_posSemidef⟩, ?_⟩
    intro hw_nn hw1 hpsd htr
    dsimp only
    refine ⟨?_, ?_, ?_⟩
    · rw [Matrix.transpose_sum]
      refine Finset.sum_congr rfl fun a _ => ?_
      rw [Matrix.transpose_smul, conj_orth_symm (hρ a)]
    · have hsum_psd : ∀ s : Finset (Fin K),
          (∑ a ∈ s, w a • (U a * ρ a * (U a)ᵀ)).PosSemidef := by
        intro s
        induction s using Finset.cons_induction with
        | empty => simpa using Matrix.PosSemidef.zero (n := Fin D) (R := ℝ)
        | cons a s' ha ih =>
          rw [Finset.sum_cons]
          exact ((conj_orth_posSemidef (hpsd a)).smul (hw_nn a)).add ih
      exact hsum_psd Finset.univ
    · rw [Matrix.trace_sum]
      simp_rw [Matrix.trace_smul, smul_eq_mul, conj_orth_trace (hU _), htr, mul_one]
      exact hw1
  · -- Part 2
    intro K D w ρ U hρ hU hw1
    dsimp only
    have hstep := linearDiversity_single_step w ρ U hρ hU hw1
    refine ⟨hstep.2, fun hw_nn => ?_⟩
    have hsur_nn : 0 ≤ ∑ a, w a * ZeroNNFrontier.frobSq (U a * ρ a * (U a)ᵀ - ∑ b, w b • (U b * ρ b * (U b)ᵀ)) :=
      Finset.sum_nonneg fun a _ => mul_nonneg (hw_nn a) (frobSq_nonneg_rcb _)
    refine ⟨hsur_nn, by linarith [hstep.2], ?_⟩
    constructor
    · intro hzero a ha
      have hterm := (Finset.sum_eq_zero_iff_of_nonneg fun b _ =>
        mul_nonneg (hw_nn b) (frobSq_nonneg_rcb _)).mp hzero a (Finset.mem_univ a)
      have hf0 : ZeroNNFrontier.frobSq (U a * ρ a * (U a)ᵀ - ∑ b, w b • (U b * ρ b * (U b)ᵀ)) = 0 :=
        (mul_eq_zero.mp hterm).resolve_left ha.ne'
      exact sub_eq_zero.mp ((frobSq_eq_zero_iff_rcb _).mp hf0)
    · intro hall
      refine Finset.sum_eq_zero fun a _ => ?_
      rcases eq_or_lt_of_le (hw_nn a) with h0 | hpos
      · rw [← h0, zero_mul]
      · rw [hall a hpos, sub_self, (frobSq_eq_zero_iff_rcb _).mpr rfl, mul_zero]
  · -- Part 3a: arbitrary finite DiversityTree
    intro D T hV
    exact ⟨tree_no_double_counting T hV, treeBetweenSurplus_nonneg T⟩
  · -- Part 3b: explicit 2-tier specialization
    intro K L D W w ρ U V hρ hU hV hW1 hw1
    dsimp only
    let T : DiversityTree D :=
      .node W V (fun a => .node (w a) (U a) (fun b => .leaf (ρ a b)))
    have hTvalid : T.Valid := ⟨hW1, hV, fun a => ⟨hw1 a, hU a, fun b => hρ a b⟩⟩
    have h := tree_no_double_counting T hTvalid
    simp only [T, treeState, treeLeafAvgDiv, treeBetweenSurplus, mul_zero, Finset.sum_const_zero,
      zero_add] at h
    linarith
  · -- Part 4: bounds & Rényi-2 correspondence
    intro D ρ₁ ρ₂
    have hcorr : ∀ ρ : Matrix (Fin D) (Fin D) ℝ,
        ρᵀ = ρ → Matrix.trace ρ = 1 → linearDiversity ρ < 1 →
        participationRatio ρ = 1 / (1 - linearDiversity ρ) ∧
        renyi2Entropy ρ = Real.log (participationRatio ρ) ∧
        renyi2Entropy ρ = -Real.log (1 - linearDiversity ρ) := by
      intro ρ hsym htr _
      have h1m : 1 - linearDiversity ρ = Matrix.trace (ρ * ρ) := by unfold linearDiversity; ring
      have hPR : participationRatio ρ = 1 / (1 - linearDiversity ρ) := by
        unfold participationRatio
        rw [htr, one_pow, frobSq_eq_trace_mul_self hsym, ← h1m]
      have hS2 : renyi2Entropy ρ = -Real.log (1 - linearDiversity ρ) := by
        unfold renyi2Entropy; rw [h1m]
      have hS2_PR : renyi2Entropy ρ = Real.log (participationRatio ρ) := by
        rw [hS2, hPR, one_div, Real.log_inv]
      exact ⟨hPR, hS2_PR, hS2⟩
    refine ⟨?_, hcorr ρ₁, ?_⟩
    · intro hD hpsd htr
      have hsym : ρ₁ᵀ = ρ₁ := by
        ext i j
        have h := congrFun (congrFun hpsd.isHermitian i) j
        simpa [Matrix.conjTranspose_apply] using h
      have hge := symm_unitTrace_trace_sq_ge_inv_dim hD hsym htr
      have hle := psd_unitTrace_trace_sq_le_one hpsd htr
      have hinv_pos : 0 < 1 / (D : ℝ) := by positivity
      unfold linearDiversity
      exact ⟨by linarith, by linarith, by linarith⟩
    · intro h1 h2 ht1 ht2 hd1 hd2
      rw [(hcorr ρ₁ h1 ht1 hd1).2.2, (hcorr ρ₂ h2 ht2 hd2).2.2]
      have hp1 : 0 < 1 - linearDiversity ρ₁ := by linarith
      have hp2 : 0 < 1 - linearDiversity ρ₂ := by linarith
      constructor
      · rw [neg_lt_neg_iff, Real.log_lt_log_iff hp2 hp1]
        constructor <;> intro h <;> linarith
      · rw [neg_le_neg_iff, Real.log_le_log_iff hp2 hp1]
        constructor <;> intro h <;> linarith

end Node2RecursiveDiversity

/-! ## Section 4 — Node 3: Gauge-Aware Coexistence, Dual-Sector Recursive Participation & Frame Boundary -/

section Node3GaugeRecursiveBridge

private lemma liftedBlockU_orth {D K M : ℕ} (hM : 0 < M)
    (V : Fin (K * M) → Matrix (Fin D) (Fin D) ℝ)
    (hV : ∀ i, (V i)ᵀ * V i = 1)
    (U_macro : Fin (strictPairs K).card → Matrix (Fin D) (Fin D) ℝ)
    (hUm : ∀ e, (U_macro e)ᵀ * U_macro e = 1)
    (e : Fin (strictPairs (K * M)).card) :
    (liftedBlockU hM V U_macro e)ᵀ * liftedBlockU hM V U_macro e = 1 := by
  unfold liftedBlockU
  dsimp only
  split_ifs with h1 h2
  · exact orth_mul_orth (hV _) (orth_transpose (hV _))
  · exact orth_mul_orth (orth_mul_orth (hV _) (hUm _)) (orth_transpose (hV _))
  · exact orth_mul_orth (orth_mul_orth (hV _) (orth_transpose (hUm _))) (orth_transpose (hV _))

private lemma liftedBlockU_intra_align {D K M : ℕ} (hM : 0 < M)
    (V : Fin (K * M) → Matrix (Fin D) (Fin D) ℝ) (hV : ∀ i, (V i)ᵀ * V i = 1)
    (Z : Fin K → Fin D → ℝ) (hZ : ∀ c, vecNormSq (Z c) = 1)
    (U_macro : Fin (strictPairs K).card → Matrix (Fin D) (Fin D) ℝ)
    (e : Fin (strictPairs (K * M)).card)
    (hsame : blockOf hM ((completeGraph (K * M)).src e) = blockOf hM ((completeGraph (K * M)).dst e)) :
    gaugeAlign (completeGraph (K * M)) (liftedBlockU hM V U_macro)
      (fun i => V i *ᵥ Z (blockOf hM i)) e = 1 := by
  unfold gaugeAlign liftedBlockU
  dsimp only
  rw [dif_pos hsame, Matrix.mulVec_mulVec, Matrix.mul_assoc, hV _, Matrix.mul_one,
    orth_dotProduct (hV _), hsame]
  exact hZ _

private lemma liftedBlockU_inter_align {D K M : ℕ} (hM : 0 < M)
    (V : Fin (K * M) → Matrix (Fin D) (Fin D) ℝ) (hV : ∀ i, (V i)ᵀ * V i = 1)
    (Z : Fin K → Fin D → ℝ)
    (U_macro : Fin (strictPairs K).card → Matrix (Fin D) (Fin D) ℝ)
    (e : Fin (strictPairs (K * M)).card)
    (hne : blockOf hM ((completeGraph (K * M)).src e) ≠ blockOf hM ((completeGraph (K * M)).dst e)) :
    let c₁ := blockOf hM ((completeGraph (K * M)).src e)
    let c₂ := blockOf hM ((completeGraph (K * M)).dst e)
    let eM := (strictPairsEquiv K).symm (mkStrictPair c₁ c₂ hne)
    gaugeAlign (completeGraph (K * M)) (liftedBlockU hM V U_macro)
      (fun i => V i *ᵥ Z (blockOf hM i)) e =
      gaugeAlign (completeGraph K) U_macro Z eM := by
  dsimp only
  set i := (completeGraph (K * M)).src e
  set j := (completeGraph (K * M)).dst e
  set c₁ := blockOf hM i
  set c₂ := blockOf hM j
  set eM := (strictPairsEquiv K).symm (mkStrictPair c₁ c₂ hne)
  unfold gaugeAlign liftedBlockU
  dsimp only
  rw [dif_neg hne]
  rcases lt_or_gt_of_ne hne with hlt | hgt
  · rw [if_pos hlt]
    have hsrc : (completeGraph K).src eM = c₁ := by
      unfold completeGraph eM mkStrictPair; simp [hlt]
    have hdst : (completeGraph K).dst eM = c₂ := by
      unfold completeGraph eM mkStrictPair; simp [hlt]
    rw [hsrc, hdst]
    have hvec : (V i * U_macro eM * (V j)ᵀ) *ᵥ (V j *ᵥ Z c₂) = V i *ᵥ (U_macro eM *ᵥ Z c₂) := by
      rw [Matrix.mulVec_mulVec, Matrix.mul_assoc, Matrix.mul_assoc, hV j, Matrix.mul_one,
        ← Matrix.mulVec_mulVec]
    rw [hvec]
    exact orth_dotProduct (hV i) _ _
  · rw [if_neg (not_lt.mpr hgt.le)]
    have hsrc : (completeGraph K).src eM = c₂ := by
      unfold completeGraph eM mkStrictPair; simp [not_lt.mpr hgt.le]
    have hdst : (completeGraph K).dst eM = c₁ := by
      unfold completeGraph eM mkStrictPair; simp [not_lt.mpr hgt.le]
    rw [hsrc, hdst]
    have hvec : (V i * (U_macro eM)ᵀ * (V j)ᵀ) *ᵥ (V j *ᵥ Z c₂) = V i *ᵥ ((U_macro eM)ᵀ *ᵥ Z c₂) := by
      rw [Matrix.mulVec_mulVec, Matrix.mul_assoc, Matrix.mul_assoc, hV j, Matrix.mul_one,
        ← Matrix.mulVec_mulVec]
    rw [hvec, orth_dotProduct (hV i) _ _, Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose,
      Matrix.transpose_transpose, dotProduct_comm]

private lemma lift_physFrame_eq {D K M : ℕ} (hM : 0 < M)
    (V : Fin (K * M) → Matrix (Fin D) (Fin D) ℝ) (hV : ∀ i, (V i)ᵀ * V i = 1)
    (B_macro : Fin K → Matrix (Fin D) (Fin D) ℝ)
    (Z : Fin K → Fin D → ℝ) (i : Fin (K * M)) :
    physFrame (fun j => B_macro (blockOf hM j) * (V j)ᵀ)
      (fun j => V j *ᵥ Z (blockOf hM j)) i =
    physFrame B_macro Z (blockOf hM i) := by
  unfold physFrame
  rw [Matrix.mulVec_mulVec, Matrix.mul_assoc, hV i, Matrix.mul_one]

private lemma lift_block_gram_invariance {D K M : ℕ} (hK : 0 < K) (hM : 0 < M)
    (u : Fin K → Fin D → ℝ) :
    let x_lift : Fin (K * M) → Fin D → ℝ := fun i => u (blockOf hM i)
    ZeroNNFrontier.frobSq (gramDensity x_lift) = ZeroNNFrontier.frobSq (gramDensity u) ∧
    participationRatio (gramMatrix x_lift) = participationRatio (gramMatrix u) ∧
    renyi2Entropy (gramDensity x_lift) = renyi2Entropy (gramDensity u) := by
  dsimp only
  set x_lift : Fin (K * M) → Fin D → ℝ := fun i => u (blockOf hM i)
  have hKne : (K : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hK.ne'
  have hMne : (M : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hM.ne'
  have hsum_KM : ∀ f : Fin (K * M) → ℝ,
      ∑ i : Fin (K * M), f i = ∑ c : Fin K, ∑ r : Fin M, f (blockEquiv K M (c, r)) := fun f => by
    rw [← Equiv.sum_comp (blockEquiv K M), Fintype.sum_prod_type]
  have htr : Matrix.trace (gramMatrix x_lift) = (M : ℝ) * Matrix.trace (gramMatrix u) := by
    unfold Matrix.trace Matrix.diag gramMatrix
    simp only [Matrix.of_apply]
    rw [hsum_KM]
    simp_rw [x_lift, blockOf_blockEquiv, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
      nsmul_eq_mul, ← Finset.mul_sum]
  have hfrob : ZeroNNFrontier.frobSq (gramMatrix x_lift) =
      (M : ℝ) ^ 2 * ZeroNNFrontier.frobSq (gramMatrix u) := by
    unfold ZeroNNFrontier.frobSq gramMatrix
    simp only [Matrix.of_apply]
    rw [hsum_KM]
    simp_rw [hsum_KM, x_lift, blockOf_blockEquiv, Finset.sum_const, Finset.card_univ,
      Fintype.card_fin, nsmul_eq_mul, ← Finset.mul_sum]
    ring
  have hfrob_dens : ZeroNNFrontier.frobSq (gramDensity x_lift) =
      ZeroNNFrontier.frobSq (gramDensity u) := by
    have hscale : ∀ {n : ℕ} (y : Fin n → Fin D → ℝ),
        ZeroNNFrontier.frobSq (gramDensity y) =
          (1 / (n : ℝ)) ^ 2 * ZeroNNFrontier.frobSq (gramMatrix y) := fun y => by
      unfold ZeroNNFrontier.frobSq gramDensity
      simp only [Matrix.smul_apply, smul_eq_mul, mul_pow, ← Finset.mul_sum]
    rw [hscale x_lift, hscale u, hfrob]
    push_cast; field_simp [hKne, hMne]
  have hPR : participationRatio (gramMatrix x_lift) = participationRatio (gramMatrix u) := by
    unfold participationRatio
    rw [htr, hfrob, mul_pow]
    by_cases h0 : ZeroNNFrontier.frobSq (gramMatrix u) = 0
    · simp [h0]
    · field_simp [hMne, h0]
  have hS2 : renyi2Entropy (gramDensity x_lift) = renyi2Entropy (gramDensity u) := by
    unfold renyi2Entropy
    have hsym_l : (gramDensity x_lift)ᵀ = gramDensity x_lift := by
      ext i j; simp [gramDensity, gramMatrix, ZeroNNFrontier.dot, mul_comm]
    have hsym_u : (gramDensity u)ᵀ = gramDensity u := by
      ext i j; simp [gramDensity, gramMatrix, ZeroNNFrontier.dot, mul_comm]
    rw [← frobSq_eq_trace_mul_self hsym_l, ← frobSq_eq_trace_mul_self hsym_u, hfrob_dens]
  exact ⟨hfrob_dens, hPR, hS2⟩

private lemma two_mul_sum_completeGraph_symm_rcb {N : ℕ} (f : Fin N → Fin N → ℝ)
    (hsym : ∀ i j, f i j = f j i) :
    2 * (∑ e : Fin (strictPairs N).card,
        f ((completeGraph N).src e) ((completeGraph N).dst e)) =
      ∑ i : Fin N, ∑ j : Fin N, if i ≠ j then f i j else 0 := by
  have hsum_strict : ∑ e : Fin (strictPairs N).card,
        f ((completeGraph N).src e) ((completeGraph N).dst e) =
      ∑ i : Fin N, ∑ j : Fin N, if i < j then f i j else 0 := by
    rw [← Equiv.sum_comp (strictPairsEquiv N).symm]
    simp only [completeGraph, Equiv.apply_symm_apply]
    rw [Finset.sum_coe_sort (strictPairs N) (fun p => f p.1 p.2)]
    unfold strictPairs
    rw [Finset.sum_filter, Fintype.sum_prod_type]
  have hsum_gt : ∑ i : Fin N, ∑ j : Fin N, (if j < i then f i j else 0) =
      ∑ i : Fin N, ∑ j : Fin N, if i < j then f i j else 0 := by
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    by_cases h : i < j <;> simp [h, hsym i j]
  have hsplit : ∀ i j : Fin N,
      (if i ≠ j then f i j else 0) =
      (if i < j then f i j else 0) + (if j < i then f i j else 0) := by
    intro i j
    rcases lt_trichotomy i j with h | rfl | h
    · simp [h, h.ne, not_lt.mpr h.le]
    · simp
    · simp [h, h.ne', not_lt.mpr h.le]
  simp_rw [hsplit, Finset.sum_add_distrib, hsum_gt, hsum_strict]
  ring

private lemma gaugeSpectralFreeCap_block_reduction {D K M : ℕ} (hK : 0 < K) (hM : 0 < M)
    (r T_spec k_intra : ℝ)
    (V : Fin (K * M) → Matrix (Fin D) (Fin D) ℝ) (hV : ∀ i, (V i)ᵀ * V i = 1)
    (Z : Fin K → Fin D → ℝ) (hZ : ∀ c, vecNormSq (Z c) = 1)
    (B_macro : Fin K → Matrix (Fin D) (Fin D) ℝ)
    (U_macro : Fin (strictPairs K).card → Matrix (Fin D) (Fin D) ℝ)
    (k_macro : Fin (strictPairs K).card → ℝ) :
    let z_lift : Fin (K * M) → Fin D → ℝ := fun i => V i *ᵥ Z (blockOf hM i)
    let B_lift : Fin (K * M) → Matrix (Fin D) (Fin D) ℝ := fun i => B_macro (blockOf hM i) * (V i)ᵀ
    let U_lift := liftedBlockU hM V U_macro
    let k_lift := liftedBlockK hM k_intra k_macro
    gaugeSpectralFreeCap (completeGraph (K * M)) r T_spec U_lift B_lift z_lift k_lift =
      (∑ e : Fin (strictPairs K).card,
        ((M : ℝ) ^ 2) * (k_macro e * gaugeAlign (completeGraph K) U_macro Z e -
          profileCost0 r0Profile r (k_macro e))) +
      T_spec * Real.log (participationRatio (gramMatrix (physFrame B_macro Z))) +
      ((K * (M * (M - 1) / 2) : ℕ) : ℝ) * (k_intra - profileCost0 r0Profile r k_intra) := by
  dsimp only
  set z_lift : Fin (K * M) → Fin D → ℝ := fun i => V i *ᵥ Z (blockOf hM i)
  set B_lift : Fin (K * M) → Matrix (Fin D) (Fin D) ℝ := fun i => B_macro (blockOf hM i) * (V i)ᵀ
  set U_lift := liftedBlockU hM V U_macro
  set k_lift := liftedBlockK hM k_intra k_macro
  have hphys : physFrame B_lift z_lift = fun i => physFrame B_macro Z (blockOf hM i) :=
    funext fun i => lift_physFrame_eq hM V hV B_macro Z i
  have hPR : participationRatio (gramMatrix (physFrame B_lift z_lift)) =
      participationRatio (gramMatrix (physFrame B_macro Z)) := by
    rw [hphys]
    exact (lift_block_gram_invariance hK hM (physFrame B_macro Z)).2.1
  unfold gaugeSpectralFreeCap
  rw [hPR]
  suffices hbond :
      (∑ e : Fin (strictPairs (K * M)).card,
        (k_lift e * gaugeAlign (completeGraph (K * M)) U_lift z_lift e -
          profileCost0 r0Profile r (k_lift e))) =
      (∑ e : Fin (strictPairs K).card,
        ((M : ℝ) ^ 2) * (k_macro e * gaugeAlign (completeGraph K) U_macro Z e -
          profileCost0 r0Profile r (k_macro e))) +
      ((K * (M * (M - 1) / 2) : ℕ) : ℝ) * (k_intra - profileCost0 r0Profile r k_intra) by
    linarith
  let g_edge : Fin (K * M) → Fin (K * M) → ℝ := fun i j =>
    if hne : i ≠ j then
      let e := (strictPairsEquiv (K * M)).symm (mkStrictPair i j hne)
      k_lift e * gaugeAlign (completeGraph (K * M)) U_lift z_lift e - profileCost0 r0Profile r (k_lift e)
    else 0
  have hg_sym : ∀ i j, g_edge i j = g_edge j i := by
    intro i j
    unfold g_edge
    by_cases hne : i ≠ j
    · rw [dif_pos hne, dif_pos hne.symm]
      have heq : mkStrictPair i j hne = mkStrictPair j i hne.symm := by
        apply Subtype.ext; unfold mkStrictPair
        rcases lt_or_gt_of_ne hne with hlt | hgt
        · simp [hlt, not_lt.mpr hlt.le]
        · simp [hgt, not_lt.mpr hgt.le]
      rw [heq]
    · push Not at hne; subst hne; simp
  let g_mac : Fin K → Fin K → ℝ := fun c c' =>
    if hne : c ≠ c' then
      let eM := (strictPairsEquiv K).symm (mkStrictPair c c' hne)
      k_macro eM * gaugeAlign (completeGraph K) U_macro Z eM - profileCost0 r0Profile r (k_macro eM)
    else 0
  have hg_mac_sym : ∀ c c', g_mac c c' = g_mac c' c := by
    intro c c'; unfold g_mac
    by_cases hne : c ≠ c'
    · rw [dif_pos hne, dif_pos hne.symm]
      have heq : mkStrictPair c c' hne = mkStrictPair c' c hne.symm := by
        apply Subtype.ext; unfold mkStrictPair
        rcases lt_or_gt_of_ne hne with hlt | hgt
        · simp [hlt, not_lt.mpr hlt.le]
        · simp [hgt, not_lt.mpr hgt.le]
      rw [heq]
    · push Not at hne; subst hne; simp
  have hsum_edge : (∑ e : Fin (strictPairs (K * M)).card,
        (k_lift e * gaugeAlign (completeGraph (K * M)) U_lift z_lift e -
          profileCost0 r0Profile r (k_lift e))) =
      ∑ e : Fin (strictPairs (K * M)).card,
        g_edge ((completeGraph (K * M)).src e) ((completeGraph (K * M)).dst e) := by
    refine Finset.sum_congr rfl fun e _ => ?_
    unfold g_edge
    have hlt := completeGraph_src_lt_dst e
    rw [dif_pos hlt.ne]
    have he_eq : (strictPairsEquiv (K * M)).symm
        (mkStrictPair ((completeGraph (K * M)).src e) ((completeGraph (K * M)).dst e) hlt.ne) = e := by
      apply (strictPairsEquiv (K * M)).injective; apply Subtype.ext
      unfold mkStrictPair; simp only [Equiv.apply_symm_apply]; rw [dif_pos hlt]; exact Prod.mk.eta
    rw [he_eq]
  have hsum_mac : (∑ e : Fin (strictPairs K).card,
        (k_macro e * gaugeAlign (completeGraph K) U_macro Z e -
          profileCost0 r0Profile r (k_macro e))) =
      ∑ e : Fin (strictPairs K).card,
        g_mac ((completeGraph K).src e) ((completeGraph K).dst e) := by
    refine Finset.sum_congr rfl fun e _ => ?_
    unfold g_mac
    have hlt := completeGraph_src_lt_dst e
    rw [dif_pos hlt.ne]
    have he_eq : (strictPairsEquiv K).symm
        (mkStrictPair ((completeGraph K).src e) ((completeGraph K).dst e) hlt.ne) = e := by
      apply (strictPairsEquiv K).injective; apply Subtype.ext
      unfold mkStrictPair; simp only [Equiv.apply_symm_apply]; rw [dif_pos hlt]; exact Prod.mk.eta
    rw [he_eq]
  have h2edge := two_mul_sum_completeGraph_symm_rcb g_edge hg_sym
  have h2mac := two_mul_sum_completeGraph_symm_rcb g_mac hg_mac_sym
  have hsum_KM : ∀ f : Fin (K * M) → ℝ,
      ∑ i : Fin (K * M), f i = ∑ c : Fin K, ∑ r : Fin M, f (blockEquiv K M (c, r)) := fun f => by
    rw [← Equiv.sum_comp (blockEquiv K M), Fintype.sum_prod_type]
  have hrhs_eval : (∑ i : Fin (K * M), ∑ j : Fin (K * M), if i ≠ j then g_edge i j else 0) =
      (M : ℝ) ^ 2 * (∑ c : Fin K, ∑ c' : Fin K, if c ≠ c' then g_mac c c' else 0) +
      (K : ℝ) * ((M : ℝ) * ((M : ℝ) - 1)) * (k_intra - profileCost0 r0Profile r k_intra) := by
    rw [hsum_KM]
    simp_rw [hsum_KM]
    have hblock_pair : ∀ c c' : Fin K,
        (∑ r₁ : Fin M, ∑ r₂ : Fin M,
          if blockEquiv K M (c, r₁) ≠ blockEquiv K M (c', r₂) then
            g_edge (blockEquiv K M (c, r₁)) (blockEquiv K M (c', r₂)) else 0) =
        if c ≠ c' then (M : ℝ) ^ 2 * g_mac c c'
        else (M : ℝ) * ((M : ℝ) - 1) * (k_intra - profileCost0 r0Profile r k_intra) := by
      intro c c'
      by_cases hcc : c ≠ c'
      · rw [if_pos hcc]
        have hterm : ∀ r₁ r₂ : Fin M,
            (if blockEquiv K M (c, r₁) ≠ blockEquiv K M (c', r₂) then
              g_edge (blockEquiv K M (c, r₁)) (blockEquiv K M (c', r₂)) else 0) = g_mac c c' := by
          intro r₁ r₂
          have hne : blockEquiv K M (c, r₁) ≠ blockEquiv K M (c', r₂) :=
            fun h => hcc (congrArg Prod.fst ((blockEquiv K M).injective h))
          rw [if_pos hne]
          unfold g_edge g_mac
          rw [dif_pos hne, dif_pos hcc]
          dsimp only
          set e := (strictPairsEquiv (K * M)).symm
            (mkStrictPair (blockEquiv K M (c, r₁)) (blockEquiv K M (c', r₂)) hne)
          have hdiff : blockOf hM ((completeGraph (K * M)).src e) ≠
              blockOf hM ((completeGraph (K * M)).dst e) := by
            unfold e completeGraph mkStrictPair; simp only [Equiv.apply_symm_apply]
            split_ifs <;> simp [blockOf_blockEquiv, hcc, hcc.symm]
          have hpair_eq : mkStrictPair (blockOf hM ((completeGraph (K * M)).src e))
              (blockOf hM ((completeGraph (K * M)).dst e)) hdiff = mkStrictPair c c' hcc := by
            apply Subtype.ext; unfold e completeGraph mkStrictPair
            simp only [Equiv.apply_symm_apply]
            by_cases hlt : blockEquiv K M (c, r₁) < blockEquiv K M (c', r₂)
            · simp [hlt, blockOf_blockEquiv]
            · simp only [hlt, ↓reduceDIte, blockOf_blockEquiv]
              rcases lt_or_gt_of_ne hcc with h1 | h2
              · simp [h1, not_lt.mpr h1.le]
              · simp [h2, not_lt.mpr h2.le]
          have hk_eq : k_lift e = k_macro ((strictPairsEquiv K).symm (mkStrictPair c c' hcc)) := by
            unfold k_lift liftedBlockK
            rw [dif_neg hdiff, hpair_eq]
          have ha_eq : gaugeAlign (completeGraph (K * M)) U_lift z_lift e =
              gaugeAlign (completeGraph K) U_macro Z ((strictPairsEquiv K).symm (mkStrictPair c c' hcc)) := by
            have h1 := liftedBlockU_inter_align hM V hV Z U_macro e hdiff
            dsimp only at h1
            rw [hpair_eq] at h1
            exact h1
          rw [hk_eq, ha_eq]
        simp_rw [hterm, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
        ring
      · push Not at hcc; subst hcc
        rw [if_neg (not_not.mpr rfl)]
        have hterm : ∀ r₁ r₂ : Fin M,
            (if blockEquiv K M (c, r₁) ≠ blockEquiv K M (c, r₂) then
              g_edge (blockEquiv K M (c, r₁)) (blockEquiv K M (c, r₂)) else 0) =
            if r₁ ≠ r₂ then k_intra - profileCost0 r0Profile r k_intra else 0 := by
          intro r₁ r₂
          by_cases hr12 : r₁ = r₂
          · subst hr12; simp
          · have hne : blockEquiv K M (c, r₁) ≠ blockEquiv K M (c, r₂) :=
              fun h => hr12 (congrArg Prod.snd ((blockEquiv K M).injective h))
            rw [if_pos hne, if_pos hr12]
            unfold g_edge
            rw [dif_pos hne]
            dsimp only
            set e := (strictPairsEquiv (K * M)).symm
              (mkStrictPair (blockEquiv K M (c, r₁)) (blockEquiv K M (c, r₂)) hne)
            have hsame : blockOf hM ((completeGraph (K * M)).src e) =
                blockOf hM ((completeGraph (K * M)).dst e) := by
              unfold e completeGraph mkStrictPair; simp only [Equiv.apply_symm_apply]
              split_ifs <;> simp [blockOf_blockEquiv]
            have hk_eq : k_lift e = k_intra := by
              unfold k_lift liftedBlockK; rw [dif_pos hsame]
            have ha_eq : gaugeAlign (completeGraph (K * M)) U_lift z_lift e = 1 :=
              liftedBlockU_intra_align hM V hV Z hZ U_macro e hsame
            rw [hk_eq, ha_eq, mul_one]
        simp_rw [hterm]
        have hsum_r : ∀ r₁ : Fin M, (∑ r₂ : Fin M, if r₁ ≠ r₂ then (1 : ℝ) else 0) = (M : ℝ) - 1 := by
          intro r₁
          have h1 : (∑ r₂ : Fin M, if r₁ ≠ r₂ then (1 : ℝ) else 0) + 1 = (M : ℝ) := by
            have hite : ∀ r₂ : Fin M,
                (1 : ℝ) = (if r₁ ≠ r₂ then 1 else 0) + (if r₁ = r₂ then 1 else 0) :=
              fun r₂ => by by_cases h : r₁ = r₂ <;> simp [h]
            have hs := Finset.sum_congr rfl fun r₂ (_ : r₂ ∈ Finset.univ) => hite r₂
            rw [Finset.sum_add_distrib] at hs
            simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
              mul_one, Finset.sum_ite_eq, Finset.mem_univ, ↓reduceIte] at hs
            linarith
          linarith
        have hpull : (∑ r₁ : Fin M, ∑ r₂ : Fin M,
            if r₁ ≠ r₂ then k_intra - profileCost0 r0Profile r k_intra else 0) =
            (∑ r₁ : Fin M, ∑ r₂ : Fin M, if r₁ ≠ r₂ then (1 : ℝ) else 0) *
              (k_intra - profileCost0 r0Profile r k_intra) := by
          rw [Finset.sum_mul]
          refine Finset.sum_congr rfl fun r₁ _ => ?_
          rw [Finset.sum_mul]
          refine Finset.sum_congr rfl fun r₂ _ => by split_ifs <;> ring
        rw [hpull]
        simp_rw [hsum_r, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    have hswap : ∀ c : Fin K,
        (∑ r₁ : Fin M, ∑ c' : Fin K, ∑ r₂ : Fin M,
          if blockEquiv K M (c, r₁) ≠ blockEquiv K M (c', r₂) then
            g_edge (blockEquiv K M (c, r₁)) (blockEquiv K M (c', r₂)) else 0) =
        ∑ c' : Fin K, ∑ r₁ : Fin M, ∑ r₂ : Fin M,
          if blockEquiv K M (c, r₁) ≠ blockEquiv K M (c', r₂) then
            g_edge (blockEquiv K M (c, r₁)) (blockEquiv K M (c', r₂)) else 0 :=
      fun _ => Finset.sum_comm
    simp_rw [hswap, hblock_pair]
    have hsplit : ∀ c c' : Fin K,
        (if c ≠ c' then (M : ℝ) ^ 2 * g_mac c c'
          else (M : ℝ) * ((M : ℝ) - 1) * (k_intra - profileCost0 r0Profile r k_intra)) =
        (M : ℝ) ^ 2 * (if c ≠ c' then g_mac c c' else 0) +
        (if c = c' then (M : ℝ) * ((M : ℝ) - 1) * (k_intra - profileCost0 r0Profile r k_intra) else 0) := by
      intro c c'; by_cases hcc : c = c' <;> simp [hcc]
    simp_rw [hsplit, Finset.sum_add_distrib, ← Finset.mul_sum]
    simp only [Finset.sum_ite_eq, Finset.mem_univ, ↓reduceIte, Finset.sum_const,
      Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    ring
  have hM_even : ((M * (M - 1) / 2 : ℕ) : ℝ) * 2 = (M : ℝ) * ((M : ℝ) - 1) := by
    have h2d : 2 ∣ M * (M - 1) := by
      rcases Nat.even_or_odd M with ⟨t, rfl⟩ | ⟨t, rfl⟩
      · exact ⟨t * (t + t - 1), by ring⟩
      · exact ⟨(2 * t + 1) * t, by rw [Nat.add_sub_cancel]; ring⟩
    have hnat : (M * (M - 1) / 2) * 2 = M * (M - 1) := Nat.div_mul_cancel h2d
    have hcast : ((M * (M - 1) : ℕ) : ℝ) = (M : ℝ) * ((M : ℝ) - 1) := by
      rw [Nat.cast_mul, Nat.cast_sub (by omega : 1 ≤ M), Nat.cast_one]
    calc ((M * (M - 1) / 2 : ℕ) : ℝ) * 2
        = (((M * (M - 1) / 2) * 2 : ℕ) : ℝ) := by push_cast; ring
      _ = ((M * (M - 1) : ℕ) : ℝ) := by rw [hnat]
      _ = (M : ℝ) * ((M : ℝ) - 1) := hcast
  have hM2_pull : (∑ e : Fin (strictPairs K).card,
      ((M : ℝ) ^ 2) * (k_macro e * gaugeAlign (completeGraph K) U_macro Z e -
        profileCost0 r0Profile r (k_macro e))) =
      ((M : ℝ) ^ 2) * ∑ e : Fin (strictPairs K).card,
        (k_macro e * gaugeAlign (completeGraph K) U_macro Z e -
          profileCost0 r0Profile r (k_macro e)) := by
    rw [Finset.mul_sum]
  rw [hM2_pull, hsum_edge, hsum_mac]
  have hcastKM : ((K * (M * (M - 1) / 2) : ℕ) : ℝ) * 2 =
      (K : ℝ) * ((M : ℝ) * ((M : ℝ) - 1)) := by
    rw [Nat.cast_mul, mul_assoc, hM_even]
  have h2eq : 2 * (∑ e : Fin (strictPairs (K * M)).card,
        g_edge ((completeGraph (K * M)).src e) ((completeGraph (K * M)).dst e)) =
      2 * (((M : ℝ) ^ 2) * (∑ e : Fin (strictPairs K).card,
          g_mac ((completeGraph K).src e) ((completeGraph K).dst e)) +
        ((K * (M * (M - 1) / 2) : ℕ) : ℝ) * (k_intra - profileCost0 r0Profile r k_intra)) := by
    rw [h2edge, hrhs_eval, ← h2mac]
    linear_combination -(k_intra - profileCost0 r0Profile r k_intra) * hcastKM
  linarith

/-- **Node 3 (`gauge_spectral_free_coexistence_recursive_participation_and_frame_boundary`,
`.rooted`, `spine_law_strict`):**
Unifies gauge-aware Spectral-Free Coherence Capital, dual-sector recursive participation
("the product of the process becomes a participant in the process"), and the exact local-vs-global
physical-frame & holonomy boundary, rooted directly in `s2SpectralFreeCap`, `Spine.clr`,
`SpineGauge.twistedEnergy`, and `SpineGauge.holonomy`:
1. **(3a) Spine Reductions & "Agreement Through Relationship" Coexistence:**
   - At `D = 3, U ≡ 1, B ≡ 1, k ≥ 0`, `gaugeSpectralFreeCap` reduces identically to `s2SpectralFreeCap`;
   - In `D = 2` with `rot2D (A i j)` on unit `circleZ φ`, the ordered-pair double sum
     `∑ i, ∑ j, K i j * ⟨circleZ φ i, rot2D (A i j) *ᵥ circleZ φ j⟩` equals `-SpineGauge.twistedEnergy`;
   - On `edge2` (`D = 3`), orthogonal states `z_orth = (e₀, e₁)` with `B ≡ 1` and the orthogonal
     reflection `U₀ = swap01_3 ∈ O(3)` (`det = -1`, without pricing added link/transport complexity)
     simultaneously attain maximal diversity `PR = 2` (`S₂ = log 2`), maximal gauge alignment
     `gaugeAlign = 1`, exact supercritical `Spine.clr = 0` at `k_* > 0` for EVERY `T_spec > 0`, and
     strictly surpass EVERY un-gauged unit pair in `s2SpectralFreeCap` (`∀ k > 0, T_spec > 0`).
2. **(3b) Dual-Sector (Spatial + Transformational) Locked-Slice Coarse-Grained Closure (Static Identity):**
   On `completeGraph (K * M)` under equal-block locking `z_lift i = V_i *ᵥ Z (blockOf i)` (`V_i ∈ O(D)`),
   covariant physical reference maps `B_lift i = B_macro (blockOf i) * V_iᵀ`, uniform intra-block coupling
   `k_intra`, replicated inter-block coupling `k_macro` (`liftedBlockK`), compatible lifted orthogonal
   transports `liftedBlockU`, and associative composite orthogonal transports `U_macro eM = relChain R (path eM)`
   (`ChiralStrategyAndGaugeComposition`, multiplying in operator/left-action order on arbitrary token lists
   `path eM` without endpoint compatibility — use `relChainL` / reversal for chronological transport):
   - Every `U_macro` and lifted micro transport `U_lift` is strictly orthogonal;
   - Physical-frame purity, `PR`, and `S₂` are identically preserved across scale;
   - Every intra-block edge has `gaugeAlign = 1` (`Spine.clr` at `0`), every inter-block edge has
     exact collective alignment `gaugeAlign ... Z eM` and form-invariant intensive `Spine.clr`;
   - **Exact Three-Term Coarse-Grained Capital Identity (static one-step identity on the prescribed locked
     slice; autonomous dynamical slice preservation is NOT proved here):**
     `gaugeSpectralFreeCap (completeGraph (K * M)) r T_spec U_lift B_lift z_lift k_lift =`
     `(∑ e, M² * (k_macro e * gaugeAlign ... Z e - profileCost0 r0Profile r (k_macro e))) +`
     `T_spec * log (PR (G (B_macro Z))) +`
     `((K * (M * (M - 1) / 2) : ℕ) : ℝ) * (k_intra - profileCost0 r0Profile r k_intra)`.
     Both inter-block alignment and inter-block maintenance scale by `M²`, while the nonzero intra-block
     coherence surplus `K * (M * (M - 1) / 2) * (k_intra - profileCost0 r0Profile r k_intra)` is retained
     explicitly (vanishing at `M = 1` or when `k_intra = profileCost0 r0Profile r k_intra`).
3. **(3c) Honest Local-vs-Global Frame Boundary & Gauge-Irreducible Holonomy (`FrameGaugeNegative` + `SpineGauge`):**
   - **Independent local site gauge `Q_i ∈ O(D)` + shared lab rotation `Q₀ ∈ O(D)`:** transforming
     `(z_i ↦ Q_i z_i, U_e ↦ Q_{src e} U_e Q_{dst e}ᵀ, B_i ↦ Q₀ B_i Q_iᵀ)` preserves `gaugeAlign`,
     `Spine.clr`, `gramMatrix (physFrame B z)`, and `gaugeSpectralFreeCap` identically;
   - **Shared global `Q_i ≡ Q₀` specialization with raw frame `B ≡ 1`:** preserves raw `gramMatrix z`
     and raw-frame `gaugeSpectralFreeCap ... (fun _ => 1)` identically (for general fixed `B_i`, covariant
     transformation `B'_i = Q₀ B_i Q₀ᵀ` — or `B_i Q₀ᵀ` with `Q₀ = 1` — is required rather than keeping `B_i` fixed);
   - Explicit raw-`PR` local-gauge non-invariance witness: on `edge2` (`z_orth, U = swap01_3`), local
     `Q₀ = 1, Q₁ = swap01_3` preserves `gaugeAlign = 1` and `Spine.clr` yet collapses raw `PR` from `2`
     to `1` and drops raw-frame capital by `-T_spec log 2 < 0` (`T_spec > 0`), whereas covariant
     `B'_i = B_i Q_iᵀ` keeps `PR = 2` and `gaugeSpectralFreeCap` invariant;
   - Closed-triangle holonomy transforms by conjugation `H' = Q₀ H Q₀ᵀ` (preserving `Tr`, `frobSq`,
     and `H' = 1 ↔ H = 1`), with an explicit `SO(3)` gauge-irreducible holonomy witness (`H' ≠ 1` for
     all local `(Q₀, Q₁, Q₂) ∈ O(3)³`, proved via intermediate trace witness `Tr(H) = 0 ≠ 3`) and the
     `U(1)` bridge contrasting `FrameGaugeNegative.singlePattern_holonomy_zero` (`holonomy = 0` under
     strictly positive off-diagonal weights `∀ i ≠ j, 0 < c i j`) against nontrivial `SpineGauge.holonomy ≠ 0`
     (proved via intermediate `π` twist witness). -/
theorem gauge_spectral_free_coexistence_recursive_participation_and_frame_boundary :
    -- (3a) Spine reductions & strict "Agreement Through Relationship" coexistence
    ((∀ {n m : ℕ} (g : BondGraph n m) (r T_spec : ℝ)
        (x : Fin n → Fin 3 → ℝ) (hx : ∀ i, vecNormSq (x i) = 1) (k : Fin m → ℝ),
        (∀ e, 0 ≤ k e) →
        gaugeSpectralFreeCap g r T_spec (fun _ => 1) (fun _ => 1) x k =
          s2SpectralFreeCap r0Profile g r T_spec 0 x hx k) ∧
     (∀ {n : ℕ} (K : Coupling (Fin n)) (A : Fin n → Fin n → ℝ) (φ : Fin n → ℝ),
        ∑ i : Fin n, ∑ j : Fin n,
          (K i j : ℝ) * dotProduct (circleZ φ i) (rot2D (A i j) *ᵥ circleZ φ j) =
        -SpineGauge.twistedEnergy K (fun i j => (A i j : Real.Angle)) (Spine.unitState φ)) ∧
     (∀ (r T_spec η k k_star : ℝ), 4 < r → 0 < T_spec → 0 < η → 0 < k → 0 < k_star →
        Spine.clr 1 r⁻¹ 0 k_star = 0 →
        let z_orth : Fin 2 → Fin 3 → ℝ := ![(![1, 0, 0] : Fin 3 → ℝ), ![0, 1, 0]]
        let U_swap : Fin 1 → Matrix (Fin 3) (Fin 3) ℝ := fun _ => swap01_3
        (U_swap 0)ᵀ * U_swap 0 = 1 ∧
        participationRatio (gramMatrix (physFrame (fun _ => 1) z_orth)) = 2 ∧
        gaugeAlign edge2 U_swap z_orth 0 = 1 ∧
        Spine.clr η r⁻¹ (Real.arccos (gaugeAlign edge2 U_swap z_orth 0)) k_star = 0 ∧
        ∀ (x : Fin 2 → Fin 3 → ℝ) (hx : ∀ i, vecNormSq (x i) = 1),
          s2SpectralFreeCap r0Profile edge2 r T_spec 0 x hx (fun _ => k) <
            gaugeSpectralFreeCap edge2 r T_spec U_swap (fun _ => 1) z_orth (fun _ => k))) ∧
    -- (3b) Dual-sector (spatial + composite gauge) recursive participation closure
    (∀ {Tok : Type*} {D K M : ℕ} (hK : 0 < K) (hM : 0 < M)
      (r T_spec η k_intra : ℝ)
      (V : Fin (K * M) → Matrix (Fin D) (Fin D) ℝ) (hV : ∀ i, (V i)ᵀ * V i = 1)
      (Z : Fin K → Fin D → ℝ) (hZ : ∀ c, vecNormSq (Z c) = 1)
      (B_macro : Fin K → Matrix (Fin D) (Fin D) ℝ)
      (R : Tok → Matrix (Fin D) (Fin D) ℝ) (hR : ∀ a, (R a)ᵀ * R a = 1)
      (path : Fin (strictPairs K).card → List Tok)
      (k_macro : Fin (strictPairs K).card → ℝ),
      let U_macro : Fin (strictPairs K).card → Matrix (Fin D) (Fin D) ℝ := fun e => relChain R (path e)
      let z_lift : Fin (K * M) → Fin D → ℝ := fun i => V i *ᵥ Z (blockOf hM i)
      let B_lift : Fin (K * M) → Matrix (Fin D) (Fin D) ℝ := fun i => B_macro (blockOf hM i) * (V i)ᵀ
      let U_lift := liftedBlockU hM V U_macro
      let k_lift := liftedBlockK hM k_intra k_macro
      (∀ e, (U_macro e)ᵀ * U_macro e = 1) ∧
      (∀ e, (U_lift e)ᵀ * U_lift e = 1) ∧
      ZeroNNFrontier.frobSq (gramDensity (physFrame B_lift z_lift)) =
        ZeroNNFrontier.frobSq (gramDensity (physFrame B_macro Z)) ∧
      participationRatio (gramMatrix (physFrame B_lift z_lift)) =
        participationRatio (gramMatrix (physFrame B_macro Z)) ∧
      renyi2Entropy (gramDensity (physFrame B_lift z_lift)) =
        renyi2Entropy (gramDensity (physFrame B_macro Z)) ∧
      (∀ e, blockOf hM ((completeGraph (K * M)).src e) = blockOf hM ((completeGraph (K * M)).dst e) →
        gaugeAlign (completeGraph (K * M)) U_lift z_lift e = 1 ∧
        Spine.clr η r⁻¹ (Real.arccos (gaugeAlign (completeGraph (K * M)) U_lift z_lift e)) (k_lift e) =
          Spine.clr η r⁻¹ 0 k_intra) ∧
      (∀ e, ∀ hne : blockOf hM ((completeGraph (K * M)).src e) ≠ blockOf hM ((completeGraph (K * M)).dst e),
        let eM := (strictPairsEquiv K).symm
          (mkStrictPair (blockOf hM ((completeGraph (K * M)).src e))
            (blockOf hM ((completeGraph (K * M)).dst e)) hne)
        gaugeAlign (completeGraph (K * M)) U_lift z_lift e =
          gaugeAlign (completeGraph K) U_macro Z eM ∧
        Spine.clr η r⁻¹ (Real.arccos (gaugeAlign (completeGraph (K * M)) U_lift z_lift e)) (k_lift e) =
          Spine.clr η r⁻¹ (Real.arccos (gaugeAlign (completeGraph K) U_macro Z eM)) (k_macro eM)) ∧
      gaugeSpectralFreeCap (completeGraph (K * M)) r T_spec U_lift B_lift z_lift k_lift =
        (∑ e : Fin (strictPairs K).card,
          ((M : ℝ) ^ 2) * (k_macro e * gaugeAlign (completeGraph K) U_macro Z e -
            profileCost0 r0Profile r (k_macro e))) +
        T_spec * Real.log (participationRatio (gramMatrix (physFrame B_macro Z))) +
        ((K * (M * (M - 1) / 2) : ℕ) : ℝ) * (k_intra - profileCost0 r0Profile r k_intra)) ∧
    -- (3c) Honest local-vs-global pure-gauge invariance, raw-PR trap, & gauge-irreducible holonomy
    ((∀ {D n m : ℕ} (g : BondGraph n m) (r T_spec η : ℝ)
        (U : Fin m → Matrix (Fin D) (Fin D) ℝ) (B : Fin n → Matrix (Fin D) (Fin D) ℝ)
        (z : Fin n → Fin D → ℝ) (k : Fin m → ℝ)
        (Q₀ : Matrix (Fin D) (Fin D) ℝ) (Q : Fin n → Matrix (Fin D) (Fin D) ℝ),
        Q₀ᵀ * Q₀ = 1 → (∀ i, (Q i)ᵀ * Q i = 1) →
        let z' : Fin n → Fin D → ℝ := fun i => Q i *ᵥ z i
        let U' : Fin m → Matrix (Fin D) (Fin D) ℝ := fun e => Q (g.src e) * U e * (Q (g.dst e))ᵀ
        let B' : Fin n → Matrix (Fin D) (Fin D) ℝ := fun i => Q₀ * B i * (Q i)ᵀ
        (∀ e, gaugeAlign g U' z' e = gaugeAlign g U z e) ∧
        (∀ e, Spine.clr η r⁻¹ (Real.arccos (gaugeAlign g U' z' e)) (k e) =
          Spine.clr η r⁻¹ (Real.arccos (gaugeAlign g U z e)) (k e)) ∧
        gramMatrix (physFrame B' z') = gramMatrix (physFrame B z) ∧
        gaugeSpectralFreeCap g r T_spec U' B' z' k = gaugeSpectralFreeCap g r T_spec U B z k ∧
        ((∀ i, Q i = Q₀) →
          gramMatrix z' = gramMatrix z ∧
          gaugeSpectralFreeCap g r T_spec U' (fun _ => 1) z' k =
            gaugeSpectralFreeCap g r T_spec U (fun _ => 1) z k)) ∧
     (∀ (r T_spec η k : ℝ), 0 < T_spec → 0 ≤ k →
        let z_orth : Fin 2 → Fin 3 → ℝ := ![(![1, 0, 0] : Fin 3 → ℝ), ![0, 1, 0]]
        let U_swap : Fin 1 → Matrix (Fin 3) (Fin 3) ℝ := fun _ => swap01_3
        let Q_loc : Fin 2 → Matrix (Fin 3) (Fin 3) ℝ := ![1, swap01_3]
        let z' : Fin 2 → Fin 3 → ℝ := fun i => Q_loc i *ᵥ z_orth i
        let U' : Fin 1 → Matrix (Fin 3) (Fin 3) ℝ := fun e => Q_loc (edge2.src e) * U_swap e * (Q_loc (edge2.dst e))ᵀ
        let B' : Fin 2 → Matrix (Fin 3) (Fin 3) ℝ := fun i => (Q_loc i)ᵀ
        gaugeAlign edge2 U' z' 0 = gaugeAlign edge2 U_swap z_orth 0 ∧
        Spine.clr η r⁻¹ (Real.arccos (gaugeAlign edge2 U' z' 0)) k =
          Spine.clr η r⁻¹ (Real.arccos (gaugeAlign edge2 U_swap z_orth 0)) k ∧
        participationRatio (gramMatrix z_orth) = 2 ∧
        participationRatio (gramMatrix z') = 1 ∧
        gaugeSpectralFreeCap edge2 r T_spec U' (fun _ => 1) z' (fun _ => k) =
          gaugeSpectralFreeCap edge2 r T_spec U_swap (fun _ => 1) z_orth (fun _ => k) - T_spec * Real.log 2 ∧
        gaugeSpectralFreeCap edge2 r T_spec U' (fun _ => 1) z' (fun _ => k) <
          gaugeSpectralFreeCap edge2 r T_spec U_swap (fun _ => 1) z_orth (fun _ => k) ∧
        gaugeSpectralFreeCap edge2 r T_spec U' B' z' (fun _ => k) =
          gaugeSpectralFreeCap edge2 r T_spec U_swap (fun _ => 1) z_orth (fun _ => k)) ∧
     (∀ {D : ℕ} (U01 U12 U20 Q0 Q1 Q2 : Matrix (Fin D) (Fin D) ℝ),
        Q0ᵀ * Q0 = 1 → Q1ᵀ * Q1 = 1 → Q2ᵀ * Q2 = 1 →
        let H := triangleHolonomy U01 U12 U20
        let H' := triangleHolonomy (Q0 * U01 * Q1ᵀ) (Q1 * U12 * Q2ᵀ) (Q2 * U20 * Q0ᵀ)
        H' = Q0 * H * Q0ᵀ ∧
        Matrix.trace H' = Matrix.trace H ∧
        ZeroNNFrontier.frobSq H' = ZeroNNFrontier.frobSq H ∧
        (H' = 1 ↔ H = 1) ∧
        (∀ (Q0_3 Q1_3 Q2_3 : Matrix (Fin 3) (Fin 3) ℝ),
          Q0_3ᵀ * Q0_3 = 1 → Q1_3ᵀ * Q1_3 = 1 → Q2_3ᵀ * Q2_3 = 1 →
          triangleHolonomy (Q0_3 * gaugeRot01 3 * Q1_3ᵀ) (Q1_3 * gaugeRot12 3 * Q2_3ᵀ)
            (Q2_3 * (1 : Matrix (Fin 3) (Fin 3) ℝ) * Q0_3ᵀ) ≠ 1) ∧
        (∀ {n : ℕ} (c : Fin n → Fin n → ℝ), (∀ i j, i ≠ j → 0 < c i j) →
          ∀ (θ : Fin n → ℝ) (v : ℕ → Fin n) (steps : ℕ), v steps = v 0 →
          SpineGauge.holonomy (complexTwist (singlePatternCoupling c θ)) v steps = 0) ∧
        (∃ (A : Twist 3) (v : ℕ → Fin 3), v 3 = v 0 ∧
          ∀ χ : Fin 3 → Real.Angle,
            SpineGauge.holonomy (fun i j => A i j + (χ i - χ j)) v 3 = SpineGauge.holonomy A v 3 ∧
            SpineGauge.holonomy A v 3 ≠ 0))) := by
  refine ⟨⟨?_, ?_, ?_⟩, ?_, ⟨?_, ?_, ?_⟩⟩
  · -- (3a-1) Untwisted S² reduction
    intro n m g r T_spec x hx k hk
    unfold gaugeSpectralFreeCap s2SpectralFreeCap gaugeAlign physFrame
    rw [s2NetworkFreeCap_eq_sdNetworkFreeCap_rcb r0Profile g r 0 x hx k hk]
    unfold sdNetworkFreeCap
    simp only [Matrix.one_mulVec, Pi.zero_apply, zero_dotProduct, Finset.sum_const_zero, add_zero,
      Finset.sum_sub_distrib]
  · -- (3a-2) Abelian U(1) twist bridge
    intro n K A φ
    unfold SpineGauge.twistedEnergy SpineGauge.bondPhase Spine.unitState Spine.Kr circleZ
    simp only [neg_neg, NNReal.coe_one, mul_one]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    congr 1
    rw [dot_circleZ_rot2D]
    have harg : ((φ i : Real.Angle) - (φ j : Real.Angle) - (A i j : Real.Angle)) =
        ((φ i - φ j - A i j : ℝ) : Real.Angle) := by
      rw [← Real.Angle.coe_sub, ← Real.Angle.coe_sub]
    rw [harg, Real.Angle.cos_coe]
  · -- (3a-3) Strict "Agreement Through Relationship" coexistence
    intro r T_spec η k k_star _ hTpos _ hkpos _ hclr_star
    dsimp only
    set z_orth : Fin 2 → Fin 3 → ℝ := ![(![1, 0, 0] : Fin 3 → ℝ), ![0, 1, 0]]
    set U_swap : Fin 1 → Matrix (Fin 3) (Fin 3) ℝ := fun _ => swap01_3
    have hPR : participationRatio (gramMatrix (physFrame (fun _ => 1) z_orth)) = 2 := by
      have hz_unit : ∀ i : Fin 2, vecNormSq (physFrame (fun _ => 1) z_orth i) = 1 := fun i => by
        fin_cases i <;> simp [physFrame, z_orth, vecNormSq, dotProduct, Fin.sum_univ_three]
      rw [pair_gram_PR _ hz_unit]
      have hd0 : dotProduct (physFrame (fun _ => 1) z_orth 0) (physFrame (fun _ => 1) z_orth 1) = 0 := by
        simp [physFrame, z_orth, dotProduct, Fin.sum_univ_three]
      rw [hd0]; norm_num
    have halign : gaugeAlign edge2 U_swap z_orth 0 = 1 := by
      unfold gaugeAlign U_swap
      simp only [edge2, z_orth, Matrix.cons_val_zero, Matrix.cons_val_one,
        swap01_3_mulVec_e1, dotProduct, Fin.sum_univ_three]
      simp [Matrix.cons_val_two]
    have hclr0 : Spine.clr η r⁻¹ (Real.arccos (gaugeAlign edge2 U_swap z_orth 0)) k_star = 0 := by
      rw [halign, Real.arccos_one]
      unfold Spine.clr at hclr_star ⊢
      have : R0 k_star * Real.cos 0 - 2 * r⁻¹ * k_star = 0 := by simpa using hclr_star
      rw [this, mul_zero]
    refine ⟨swap01_3_orth, hPR, halign, hclr0, fun x hx => ?_⟩
    have hF_gauge : gaugeSpectralFreeCap edge2 r T_spec U_swap (fun _ => 1) z_orth (fun _ => k) =
        k - profileCost0 r0Profile r k + T_spec * Real.log 2 := by
      unfold gaugeSpectralFreeCap
      rw [hPR]
      simp [Finset.univ_unique, Fin.default_eq_zero, halign]
    have hF_ung : s2SpectralFreeCap r0Profile edge2 r T_spec 0 x hx (fun _ => k) =
        k * dotProduct (x 0) (x 1) - profileCost0 r0Profile r k +
          T_spec * Real.log (2 / (1 + (dotProduct (x 0) (x 1)) ^ 2)) := by
      unfold s2SpectralFreeCap
      rw [s2NetworkFreeCap_eq_sdNetworkFreeCap_rcb r0Profile edge2 r 0 x hx (fun _ => k) (fun _ => hkpos.le),
        pair_gram_PR x hx]
      unfold sdNetworkFreeCap; simp [edge2]
    rw [hF_gauge, hF_ung]
    set c := dotProduct (x 0) (x 1)
    have hcb : -1 ≤ c ∧ c ≤ 1 := unit_pair_dot_bounds (hx 0) (hx 1)
    have hden : 0 < 1 + c ^ 2 := by positivity
    have hlog_split : Real.log (2 / (1 + c ^ 2)) = Real.log 2 - Real.log (1 + c ^ 2) :=
      Real.log_div (by norm_num) hden.ne'
    rw [hlog_split]
    have hlog_nn : 0 ≤ Real.log (1 + c ^ 2) := Real.log_nonneg (by nlinarith [sq_nonneg c])
    rcases eq_or_lt_of_le hcb.2 with hc1 | hclt1
    · rw [hc1]; norm_num
      have hlog2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
      nlinarith
    · nlinarith [mul_pos hkpos (sub_pos.mpr hclt1), mul_nonneg hTpos.le hlog_nn]
  · -- (3b) Dual-sector recursive participation closure
    intro Tok D K M hK hM r T_spec η k_intra V hV Z hZ B_macro R hR path k_macro
    dsimp only
    set U_macro : Fin (strictPairs K).card → Matrix (Fin D) (Fin D) ℝ := fun e => relChain R (path e)
    have hUm_orth : ∀ e, (U_macro e)ᵀ * U_macro e = 1 := fun e => by
      have hrec : ∀ w : List Tok, (relChain R w)ᵀ * relChain R w = 1 := by
        intro w
        induction w with
        | nil => simp [relChain]
        | cons a rest ih =>
          simp only [relChain]
          exact orth_mul_orth (hR a) ih
      exact hrec (path e)
    have hUl_orth : ∀ e, (liftedBlockU hM V U_macro e)ᵀ * liftedBlockU hM V U_macro e = 1 :=
      fun e => liftedBlockU_orth hM V hV U_macro hUm_orth e
    have hphys : physFrame (fun i => B_macro (blockOf hM i) * (V i)ᵀ)
        (fun i => V i *ᵥ Z (blockOf hM i)) = fun i => physFrame B_macro Z (blockOf hM i) :=
      funext fun i => lift_physFrame_eq hM V hV B_macro Z i
    have hgram := lift_block_gram_invariance hK hM (physFrame B_macro Z)
    refine ⟨hUm_orth, hUl_orth, by rw [hphys]; exact hgram.1, by rw [hphys]; exact hgram.2.1,
      by rw [hphys]; exact hgram.2.2, ?_, ?_, ?_⟩
    · intro e hsame
      have ha := liftedBlockU_intra_align hM V hV Z hZ U_macro e hsame
      refine ⟨ha, ?_⟩
      rw [ha, Real.arccos_one]
      unfold liftedBlockK; rw [dif_pos hsame]
    · intro e hne
      have ha := liftedBlockU_inter_align hM V hV Z U_macro e hne
      refine ⟨ha, ?_⟩
      rw [ha]
      unfold liftedBlockK; rw [dif_neg hne]
    · exact gaugeSpectralFreeCap_block_reduction hK hM r T_spec k_intra V hV Z hZ B_macro U_macro k_macro
  · -- (3c-1) Local Q_i + lab Q_0 invariance & global Q invariance
    intro D n m g r T_spec η U B z k Q₀ Q hQ₀ hQ
    dsimp only
    have halign : ∀ e, gaugeAlign g (fun e' => Q (g.src e') * U e' * (Q (g.dst e'))ᵀ)
        (fun i => Q i *ᵥ z i) e = gaugeAlign g U z e := fun e => by
      unfold gaugeAlign
      have hvec : (Q (g.src e) * U e * (Q (g.dst e))ᵀ) *ᵥ (Q (g.dst e) *ᵥ z (g.dst e)) =
          Q (g.src e) *ᵥ (U e *ᵥ z (g.dst e)) := by
        rw [Matrix.mulVec_mulVec, Matrix.mul_assoc, Matrix.mul_assoc, hQ (g.dst e),
          Matrix.mul_one, ← Matrix.mulVec_mulVec]
      rw [hvec]
      exact orth_dotProduct (hQ (g.src e)) _ _
    have hphys : physFrame (fun i => Q₀ * B i * (Q i)ᵀ) (fun i => Q i *ᵥ z i) =
        fun i => Q₀ *ᵥ physFrame B z i := funext fun i => by
      unfold physFrame
      rw [Matrix.mulVec_mulVec, Matrix.mul_assoc, Matrix.mul_assoc, hQ i,
        Matrix.mul_one, ← Matrix.mulVec_mulVec]
    have hgram_phys : gramMatrix (physFrame (fun i => Q₀ * B i * (Q i)ᵀ) (fun i => Q i *ᵥ z i)) =
        gramMatrix (physFrame B z) := by
      rw [hphys]; exact orth_gramMatrix_rcb hQ₀ _
    refine ⟨halign, fun e => by rw [halign e], hgram_phys, ?_, ?_⟩
    · unfold gaugeSpectralFreeCap; simp_rw [halign]; rw [hgram_phys]
    · intro hglob
      have hgram_raw : gramMatrix (fun i => Q i *ᵥ z i) = gramMatrix z := by
        have hz' : (fun i => Q i *ᵥ z i) = fun i => Q₀ *ᵥ z i := funext fun i => by rw [hglob i]
        rw [hz']; exact orth_gramMatrix_rcb hQ₀ z
      refine ⟨hgram_raw, ?_⟩
      unfold gaugeSpectralFreeCap physFrame
      simp_rw [halign, Matrix.one_mulVec]
      rw [hgram_raw]
  · -- (3c-2) Raw-PR local-gauge non-invariance witness
    intro r T_spec η k hTpos _
    dsimp only
    set z_orth : Fin 2 → Fin 3 → ℝ := ![(![1, 0, 0] : Fin 3 → ℝ), ![0, 1, 0]]
    set U_swap : Fin 1 → Matrix (Fin 3) (Fin 3) ℝ := fun _ => swap01_3
    set Q_loc : Fin 2 → Matrix (Fin 3) (Fin 3) ℝ := ![1, swap01_3]
    set z' : Fin 2 → Fin 3 → ℝ := fun i => Q_loc i *ᵥ z_orth i
    set U' : Fin 1 → Matrix (Fin 3) (Fin 3) ℝ := fun e => Q_loc (edge2.src e) * U_swap e * (Q_loc (edge2.dst e))ᵀ
    set B' : Fin 2 → Matrix (Fin 3) (Fin 3) ℝ := fun i => (Q_loc i)ᵀ
    have hQ : ∀ i : Fin 2, (Q_loc i)ᵀ * Q_loc i = 1 := fun i => by
      fin_cases i
      · simp [Q_loc]
      · exact swap01_3_orth
    have hz'_eq : ∀ i : Fin 2, z' i = ![1, 0, 0] := fun i => by
      fin_cases i
      · simp [z', Q_loc, z_orth]
      · simp [z', Q_loc, z_orth, swap01_3_mulVec_e1]
    have halign : gaugeAlign edge2 U' z' 0 = gaugeAlign edge2 U_swap z_orth 0 := by
      unfold gaugeAlign U' z'
      have hvec : (Q_loc (edge2.src 0) * U_swap 0 * (Q_loc (edge2.dst 0))ᵀ) *ᵥ
            (Q_loc (edge2.dst 0) *ᵥ z_orth (edge2.dst 0)) =
          Q_loc (edge2.src 0) *ᵥ (U_swap 0 *ᵥ z_orth (edge2.dst 0)) := by
        rw [Matrix.mulVec_mulVec, Matrix.mul_assoc, Matrix.mul_assoc, hQ (edge2.dst 0),
          Matrix.mul_one, ← Matrix.mulVec_mulVec]
      rw [hvec]
      exact orth_dotProduct (hQ (edge2.src 0)) _ _
    have hPR_orth : participationRatio (gramMatrix z_orth) = 2 := by
      have hu : ∀ i : Fin 2, vecNormSq (z_orth i) = 1 := fun i => by
        fin_cases i <;> simp [z_orth, vecNormSq, dotProduct, Fin.sum_univ_three]
      rw [pair_gram_PR z_orth hu]
      have hd : dotProduct (z_orth 0) (z_orth 1) = 0 := by
        simp [z_orth, dotProduct, Fin.sum_univ_three]
      rw [hd]; norm_num
    have hPR_z' : participationRatio (gramMatrix z') = 1 := by
      have hu : ∀ i : Fin 2, vecNormSq (z' i) = 1 := fun i => by
        rw [hz'_eq i]; simp [vecNormSq, dotProduct, Fin.sum_univ_three]
      rw [pair_gram_PR z' hu]
      rw [hz'_eq 0, hz'_eq 1]
      have hd : dotProduct (![1, 0, 0] : Fin 3 → ℝ) ![1, 0, 0] = 1 := by
        simp [dotProduct, Fin.sum_univ_three]
      rw [hd]; norm_num
    have hphys_B' : physFrame B' z' = z_orth := funext fun i => by
      unfold physFrame B' z'
      rw [Matrix.mulVec_mulVec, hQ i, Matrix.one_mulVec]
    have hphys_1 : ∀ y : Fin 2 → Fin 3 → ℝ, physFrame (fun _ => 1) y = y := fun y =>
      funext fun i => by simp [physFrame]
    have hdrop : gaugeSpectralFreeCap edge2 r T_spec U' (fun _ => 1) z' (fun _ => k) =
        gaugeSpectralFreeCap edge2 r T_spec U_swap (fun _ => 1) z_orth (fun _ => k) -
          T_spec * Real.log 2 := by
      unfold gaugeSpectralFreeCap
      rw [hphys_1 z', hphys_1 z_orth, hPR_z', hPR_orth, Real.log_one, mul_zero]
      simp only [Finset.univ_unique, Fin.default_eq_zero, Finset.sum_singleton, halign]
      ring
    have hlog2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
    have hcov : gaugeSpectralFreeCap edge2 r T_spec U' B' z' (fun _ => k) =
        gaugeSpectralFreeCap edge2 r T_spec U_swap (fun _ => 1) z_orth (fun _ => k) := by
      unfold gaugeSpectralFreeCap
      rw [hphys_B', hphys_1 z_orth]
      simp only [Finset.univ_unique, Fin.default_eq_zero, Finset.sum_singleton, halign]
    exact ⟨halign, by rw [halign], hPR_orth, hPR_z', hdrop, by linarith [mul_pos hTpos hlog2], hcov⟩
  · -- (3c-3) Closed-triangle holonomy invariance, SO(3) gauge-irreducibility, & U(1) bridge
    intro D U01 U12 U20 Q0 Q1 Q2 hQ0 hQ1 hQ2
    dsimp only
    have hconj : triangleHolonomy (Q0 * U01 * Q1ᵀ) (Q1 * U12 * Q2ᵀ) (Q2 * U20 * Q0ᵀ) =
        Q0 * triangleHolonomy U01 U12 U20 * Q0ᵀ := by
      unfold triangleHolonomy
      calc (Q0 * U01 * Q1ᵀ) * (Q1 * U12 * Q2ᵀ) * (Q2 * U20 * Q0ᵀ)
          = Q0 * U01 * (Q1ᵀ * Q1) * U12 * (Q2ᵀ * Q2) * U20 * Q0ᵀ := by simp only [Matrix.mul_assoc]
        _ = Q0 * (U01 * U12 * U20) * Q0ᵀ := by
            rw [hQ1, hQ2]; simp only [Matrix.mul_one, Matrix.mul_assoc]
    have htr : Matrix.trace (triangleHolonomy (Q0 * U01 * Q1ᵀ) (Q1 * U12 * Q2ᵀ) (Q2 * U20 * Q0ᵀ)) =
        Matrix.trace (triangleHolonomy U01 U12 U20) := by
      rw [hconj, conj_orth_trace hQ0]
    have hfrob : ZeroNNFrontier.frobSq (triangleHolonomy (Q0 * U01 * Q1ᵀ) (Q1 * U12 * Q2ᵀ) (Q2 * U20 * Q0ᵀ)) =
        ZeroNNFrontier.frobSq (triangleHolonomy U01 U12 U20) := by
      have hf_eq : ∀ M : Matrix (Fin D) (Fin D) ℝ,
          ZeroNNFrontier.frobSq M = Matrix.trace (Mᵀ * M) := fun M => by
        unfold ZeroNNFrontier.frobSq Matrix.trace Matrix.diag
        simp only [Matrix.mul_apply, Matrix.transpose_apply, sq]
        rw [Finset.sum_comm]
      rw [hconj, hf_eq, hf_eq]
      have hprod : (Q0 * triangleHolonomy U01 U12 U20 * Q0ᵀ)ᵀ *
          (Q0 * triangleHolonomy U01 U12 U20 * Q0ᵀ) =
          Q0 * ((triangleHolonomy U01 U12 U20)ᵀ * triangleHolonomy U01 U12 U20) * Q0ᵀ := by
        calc (Q0 * triangleHolonomy U01 U12 U20 * Q0ᵀ)ᵀ * (Q0 * triangleHolonomy U01 U12 U20 * Q0ᵀ)
            = Q0 * (triangleHolonomy U01 U12 U20)ᵀ * (Q0ᵀ * Q0) * triangleHolonomy U01 U12 U20 * Q0ᵀ := by
              rw [Matrix.transpose_mul, Matrix.transpose_mul, Matrix.transpose_transpose]
              simp only [Matrix.mul_assoc]
          _ = Q0 * ((triangleHolonomy U01 U12 U20)ᵀ * triangleHolonomy U01 U12 U20) * Q0ᵀ := by
              rw [hQ0]; simp only [Matrix.mul_one, Matrix.mul_assoc]
      rw [hprod, conj_orth_trace hQ0]
    have hiff : triangleHolonomy (Q0 * U01 * Q1ᵀ) (Q1 * U12 * Q2ᵀ) (Q2 * U20 * Q0ᵀ) = 1 ↔
        triangleHolonomy U01 U12 U20 = 1 := by
      rw [hconj]
      constructor
      · intro h
        have h1 := congrArg (fun M => Q0ᵀ * M * Q0) h
        calc triangleHolonomy U01 U12 U20
            = (Q0ᵀ * Q0) * triangleHolonomy U01 U12 U20 * (Q0ᵀ * Q0) := by
              rw [hQ0, Matrix.one_mul, Matrix.mul_one]
          _ = Q0ᵀ * (Q0 * triangleHolonomy U01 U12 U20 * Q0ᵀ) * Q0 := by simp only [Matrix.mul_assoc]
          _ = Q0ᵀ * 1 * Q0 := h1
          _ = 1 := by rw [Matrix.mul_one, hQ0]
      · intro h; rw [h, Matrix.mul_one]; exact orth_mul_transpose_self hQ0
    refine ⟨hconj, htr, hfrob, hiff, ?_, ?_, ?_⟩
    · -- SO(3) gauge-irreducible holonomy witness: Tr(gaugeRot01 3 * gaugeRot12 3) = 0 ≠ 3
      intro Q0_3 Q1_3 Q2_3 h0 h1 h2 htriv
      have hconj3 : triangleHolonomy (Q0_3 * gaugeRot01 3 * Q1_3ᵀ) (Q1_3 * gaugeRot12 3 * Q2_3ᵀ)
          (Q2_3 * (1 : Matrix (Fin 3) (Fin 3) ℝ) * Q0_3ᵀ) =
          Q0_3 * triangleHolonomy (gaugeRot01 3) (gaugeRot12 3) 1 * Q0_3ᵀ := by
        unfold triangleHolonomy
        calc (Q0_3 * gaugeRot01 3 * Q1_3ᵀ) * (Q1_3 * gaugeRot12 3 * Q2_3ᵀ) * (Q2_3 * 1 * Q0_3ᵀ)
            = Q0_3 * gaugeRot01 3 * (Q1_3ᵀ * Q1_3) * gaugeRot12 3 * (Q2_3ᵀ * Q2_3) * 1 * Q0_3ᵀ := by
              simp only [Matrix.mul_assoc]
          _ = Q0_3 * (gaugeRot01 3 * gaugeRot12 3 * 1) * Q0_3ᵀ := by
              rw [h1, h2]; simp only [Matrix.mul_one, Matrix.mul_assoc]
      have htr_eq : Matrix.trace (triangleHolonomy (gaugeRot01 3) (gaugeRot12 3) 1) =
          Matrix.trace (1 : Matrix (Fin 3) (Fin 3) ℝ) := by
        have ht := congrArg Matrix.trace htriv
        rw [hconj3, conj_orth_trace h0] at ht
        exact ht
      have htr_H : Matrix.trace (triangleHolonomy (gaugeRot01 3) (gaugeRot12 3) 1) = 0 := by
        unfold triangleHolonomy Matrix.trace Matrix.diag
        simp [Matrix.mul_apply, gaugeRot01, gaugeRot12, Fin.sum_univ_three]
      have htr_I : Matrix.trace (1 : Matrix (Fin 3) (Fin 3) ℝ) = 3 := by
        simp [Matrix.trace]
      linarith
    · -- U(1) flat single-pattern holonomy = 0 (`FrameGaugeNegative`)
      intro n c hc θ v steps hclosed
      exact singlePattern_holonomy_zero c hc θ v steps hclosed
    · -- U(1) nontrivial gauge-invariant triangle holonomy ≠ 0 (`SpineGauge`)
      let A : Twist 3 := fun i j =>
        if i = 0 ∧ j = 1 then ((Real.pi / 3 : ℝ) : Real.Angle)
        else if i = 1 ∧ j = 2 then ((Real.pi / 3 : ℝ) : Real.Angle)
        else if i = 2 ∧ j = 0 then ((Real.pi / 3 : ℝ) : Real.Angle)
        else 0
      let v : ℕ → Fin 3 := fun k => ![0, 1, 2, 0] (⟨k % 4, Nat.mod_lt k (by decide)⟩ : Fin 4)
      refine ⟨A, v, by decide, fun χ => ?_⟩
      have hA01 : A 0 1 = ((Real.pi / 3 : ℝ) : Real.Angle) := by simp [A]
      have hA12 : A 1 2 = ((Real.pi / 3 : ℝ) : Real.Angle) := by simp [A]
      have hA20 : A 2 0 = ((Real.pi / 3 : ℝ) : Real.Angle) := by simp [A]
      have hhol_A : SpineGauge.holonomy A v 3 = ((Real.pi : ℝ) : Real.Angle) := by
        unfold SpineGauge.holonomy
        simp only [Finset.sum_range_succ, Finset.range_zero, Finset.sum_empty, zero_add]
        have hv0 : v 0 = 0 := by decide
        have hv1 : v 1 = 1 := by decide
        have hv2 : v 2 = 2 := by decide
        have hv3 : v 3 = 0 := by decide
        rw [hv0, hv1, hv2, hv3, hA01, hA12, hA20]
        rw [← Real.Angle.coe_add, ← Real.Angle.coe_add]
        congr 1; ring
      have hhol_sh : SpineGauge.holonomy (fun i j => A i j + (χ i - χ j)) v 3 =
          SpineGauge.holonomy A v 3 := by
        unfold SpineGauge.holonomy
        simp only [Finset.sum_range_succ, Finset.range_zero, Finset.sum_empty, zero_add]
        have hv0 : v 0 = 0 := by decide
        have hv1 : v 1 = 1 := by decide
        have hv2 : v 2 = 2 := by decide
        have hv3 : v 3 = 0 := by decide
        rw [hv0, hv1, hv2, hv3]
        abel
      have hpi_ne : ((Real.pi : ℝ) : Real.Angle) ≠ 0 := by
        intro h0
        have hcos := congrArg Real.Angle.cos h0
        rw [Real.Angle.cos_coe, Real.cos_pi, Real.Angle.cos_zero] at hcos
        norm_num at hcos
      exact ⟨hhol_sh, by rw [hhol_A]; exact hpi_ne⟩

end Node3GaugeRecursiveBridge

/-! ## Section 5 — Node 4: Concrete Witness Separating Structural vs. Participative Recursion & Conservative Precession -/

section Node4ConcreteWitness

private lemma witnessBlockSpin4_unit (i : Fin 4) : vecNormSq (witnessBlockSpin4 i) = 1 := by
  fin_cases i <;> simp [witnessBlockSpin4, vecNormSq, dotProduct, Fin.sum_univ_three]

private lemma witnessFlippedSpin4_unit (i : Fin 4) : vecNormSq (witnessFlippedSpin4 i) = 1 := by
  fin_cases i <;> simp [witnessFlippedSpin4, vecNormSq, dotProduct, Fin.sum_univ_three]

private lemma witnessBrokenSpin4_unit (i : Fin 4) : vecNormSq (witnessBrokenSpin4 i) = 1 := by
  fin_cases i <;> simp [witnessBrokenSpin4, vecNormSq, dotProduct, Fin.sum_univ_three]

private lemma witnessBlockSpin4_eq_blockSpin :
    witnessBlockSpin4 = blockSpin (K := 2) (M := 2) (by decide) (by decide) := by
  funext i a
  fin_cases i <;> fin_cases a <;>
    simp [witnessBlockSpin4, blockSpin, blockOf, orthAxis3]

private lemma witnessFlippedSpin4_eq_flipBlock0Spin :
    witnessFlippedSpin4 = flipBlock0Spin (K := 2) (M := 2) (by decide) (by decide) := by
  funext i a
  fin_cases i <;> fin_cases a <;>
    simp [witnessFlippedSpin4, flipBlock0Spin, blockSpin, blockOf, orthAxis3]

private lemma witness4_PR_S2_div :
    participationRatio (gramMatrix witnessBlockSpin4) = 2 ∧
    renyi2Entropy (gramDensity witnessBlockSpin4) = Real.log 2 ∧
    linearDiversity (gramDensity witnessBlockSpin4) = 1 / 2 ∧
    participationRatio (gramMatrix witnessBrokenSpin4) = 2 ∧
    renyi2Entropy (gramDensity witnessBrokenSpin4) = Real.log 2 ∧
    linearDiversity (gramDensity witnessBrokenSpin4) = 1 / 2 := by
  have h1 : ∀ x : Fin 4 → Fin 3 → ℝ,
      x = witnessBlockSpin4 ∨ x = witnessBrokenSpin4 →
      participationRatio (gramMatrix x) = 2 ∧
      renyi2Entropy (gramDensity x) = Real.log 2 ∧
      linearDiversity (gramDensity x) = 1 / 2 := by
    intro x hx
    have htr : Matrix.trace (gramMatrix x) = 4 := by
      rcases hx with rfl | rfl <;>
        simp [Matrix.trace, Matrix.diag, gramMatrix, ZeroNNFrontier.dot,
          witnessBlockSpin4, witnessBrokenSpin4, Fin.sum_univ_four, Fin.sum_univ_three] <;> norm_num
    have hfrob : ZeroNNFrontier.frobSq (gramMatrix x) = 8 := by
      rcases hx with rfl | rfl <;>
        simp [ZeroNNFrontier.frobSq, gramMatrix, ZeroNNFrontier.dot,
          witnessBlockSpin4, witnessBrokenSpin4, Fin.sum_univ_four, Fin.sum_univ_three] <;> norm_num
    have hPR : participationRatio (gramMatrix x) = 2 := by
      unfold participationRatio; rw [htr, hfrob]; norm_num
    have hsym : (gramDensity x)ᵀ = gramDensity x := by
      ext i j; simp [gramDensity, gramMatrix, ZeroNNFrontier.dot, mul_comm]
    have htr2 : Matrix.trace (gramDensity x * gramDensity x) = 1 / 2 := by
      rw [← frobSq_eq_trace_mul_self hsym]
      have hsc : ZeroNNFrontier.frobSq (gramDensity x) =
          (1 / (4 : ℝ)) ^ 2 * ZeroNNFrontier.frobSq (gramMatrix x) := by
        unfold ZeroNNFrontier.frobSq gramDensity
        simp only [Matrix.smul_apply, smul_eq_mul, mul_pow, ← Finset.mul_sum]
        norm_num
      rw [hsc, hfrob]; norm_num
    have hS2 : renyi2Entropy (gramDensity x) = Real.log 2 := by
      unfold renyi2Entropy; rw [htr2, one_div, Real.log_inv, neg_neg]
    have hD : linearDiversity (gramDensity x) = 1 / 2 := by
      unfold linearDiversity; rw [htr2]; norm_num
    exact ⟨hPR, hS2, hD⟩
  exact ⟨(h1 _ (Or.inl rfl)).1, (h1 _ (Or.inl rfl)).2.1, (h1 _ (Or.inl rfl)).2.2,
    (h1 _ (Or.inr rfl)).1, (h1 _ (Or.inr rfl)).2.1, (h1 _ (Or.inr rfl)).2.2⟩

private lemma witnessParticipativeU4_eq_lifted :
    witnessParticipativeU4 =
      liftedBlockU (K := 2) (M := 2) (by decide) (fun _ => 1) (fun _ => swap01_3) := by
  funext e
  unfold witnessParticipativeU4 liftedBlockU
  dsimp only
  by_cases h : blockOf (K := 2) (M := 2) (by decide) ((completeGraph 4).src e) =
      blockOf (K := 2) (M := 2) (by decide) ((completeGraph 4).dst e)
  · simp [h]
  · simp [h, swap01_3_transpose]

private lemma witness_block1_gaugeField_flip (k_star : ℝ) (j : Fin 4)
    (hj : (blockOf (K := 2) (M := 2) (by decide) j).val ≠ 0) :
    vecNormSq (gaugeBondField (completeGraph 4) witnessParticipativeU4 (fun _ => k_star) witnessFlippedSpin4 j -
      gaugeBondField (completeGraph 4) witnessParticipativeU4 (fun _ => k_star) witnessBlockSpin4 j) =
      16 * k_star ^ 2 := by
  have hj_cases : j = 2 ∨ j = 3 := by
    fin_cases j
    · exfalso; exact hj (by decide)
    · exfalso; exact hj (by decide)
    · exact Or.inl rfl
    · exact Or.inr rfl
  -- Direct exact evaluation of the radial gauge-bond field change = (-4 * k_star) • e₁
  -- (collinear with recipient spin e₁, hence zero immediate tangential gauge torque on aligned Block-1 spins)
  have hdiff_vec :
      gaugeBondField (completeGraph 4) witnessParticipativeU4 (fun _ => k_star) witnessFlippedSpin4 j -
        gaugeBondField (completeGraph 4) witnessParticipativeU4 (fun _ => k_star) witnessBlockSpin4 j =
      ![0, -4 * k_star, 0] := by
    have hdiff_sum : ∀ a : Fin 3,
        (gaugeBondField (completeGraph 4) witnessParticipativeU4 (fun _ => k_star) witnessFlippedSpin4 j -
          gaugeBondField (completeGraph 4) witnessParticipativeU4 (fun _ => k_star) witnessBlockSpin4 j) a =
        ∑ p ∈ strictPairs 4,
          ((if p.1 = j then k_star * ((if blockOf (K := 2) (M := 2) (by decide) p.1 =
              blockOf (K := 2) (M := 2) (by decide) p.2 then 1 else swap01_3) *ᵥ
              (witnessFlippedSpin4 p.2 - witnessBlockSpin4 p.2)) a else 0) +
           (if p.2 = j then k_star * (((if blockOf (K := 2) (M := 2) (by decide) p.1 =
              blockOf (K := 2) (M := 2) (by decide) p.2 then 1 else swap01_3)ᵀ) *ᵥ
              (witnessFlippedSpin4 p.1 - witnessBlockSpin4 p.1)) a else 0)) := by
      intro a
      let term : Fin 4 × Fin 4 → ℝ := fun p =>
        ((if p.1 = j then k_star * ((if blockOf (K := 2) (M := 2) (by decide) p.1 =
            blockOf (K := 2) (M := 2) (by decide) p.2 then 1 else swap01_3) *ᵥ
            (witnessFlippedSpin4 p.2 - witnessBlockSpin4 p.2)) a else 0) +
         (if p.2 = j then k_star * (((if blockOf (K := 2) (M := 2) (by decide) p.1 =
            blockOf (K := 2) (M := 2) (by decide) p.2 then 1 else swap01_3)ᵀ) *ᵥ
            (witnessFlippedSpin4 p.1 - witnessBlockSpin4 p.1)) a else 0))
      change (gaugeBondField (completeGraph 4) witnessParticipativeU4 (fun _ => k_star) witnessFlippedSpin4 j -
          gaugeBondField (completeGraph 4) witnessParticipativeU4 (fun _ => k_star) witnessBlockSpin4 j) a =
        ∑ p ∈ strictPairs 4, term p
      unfold gaugeBondField witnessParticipativeU4
      simp only [Pi.sub_apply, Finset.sum_apply, Pi.add_apply, ← Finset.sum_sub_distrib]
      rw [← Equiv.sum_comp (strictPairsEquiv 4).symm]
      have hterm_eq : ∀ p : {p : Fin 4 × Fin 4 // p ∈ strictPairs 4},
          (((if (completeGraph 4).src ((strictPairsEquiv 4).symm p) = j then
              k_star • ((if blockOf (K := 2) (M := 2) (by decide) ((completeGraph 4).src ((strictPairsEquiv 4).symm p)) =
                  blockOf (K := 2) (M := 2) (by decide) ((completeGraph 4).dst ((strictPairsEquiv 4).symm p))
                  then 1 else swap01_3) *ᵥ witnessFlippedSpin4 ((completeGraph 4).dst ((strictPairsEquiv 4).symm p)))
            else 0) a +
           (if (completeGraph 4).dst ((strictPairsEquiv 4).symm p) = j then
              k_star • (((if blockOf (K := 2) (M := 2) (by decide) ((completeGraph 4).src ((strictPairsEquiv 4).symm p)) =
                  blockOf (K := 2) (M := 2) (by decide) ((completeGraph 4).dst ((strictPairsEquiv 4).symm p))
                  then 1 else swap01_3)ᵀ) *ᵥ witnessFlippedSpin4 ((completeGraph 4).src ((strictPairsEquiv 4).symm p)))
            else 0) a) -
           ((if (completeGraph 4).src ((strictPairsEquiv 4).symm p) = j then
              k_star • ((if blockOf (K := 2) (M := 2) (by decide) ((completeGraph 4).src ((strictPairsEquiv 4).symm p)) =
                  blockOf (K := 2) (M := 2) (by decide) ((completeGraph 4).dst ((strictPairsEquiv 4).symm p))
                  then 1 else swap01_3) *ᵥ witnessBlockSpin4 ((completeGraph 4).dst ((strictPairsEquiv 4).symm p)))
            else 0) a +
           (if (completeGraph 4).dst ((strictPairsEquiv 4).symm p) = j then
              k_star • (((if blockOf (K := 2) (M := 2) (by decide) ((completeGraph 4).src ((strictPairsEquiv 4).symm p)) =
                  blockOf (K := 2) (M := 2) (by decide) ((completeGraph 4).dst ((strictPairsEquiv 4).symm p))
                  then 1 else swap01_3)ᵀ) *ᵥ witnessBlockSpin4 ((completeGraph 4).src ((strictPairsEquiv 4).symm p)))
            else 0) a)) = term p.1 := by
        intro p
        unfold completeGraph term
        simp only [Equiv.apply_symm_apply]
        by_cases h1 : p.1.1 = j <;> by_cases h2 : p.1.2 = j <;>
          simp [h1, h2, Matrix.mulVec_sub] <;> ring
      simp_rw [hterm_eq]
      exact Finset.sum_coe_sort (strictPairs 4) term
    have hsp4 : strictPairs 4 = {(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)} := by decide
    funext a
    rw [hdiff_sum a, hsp4]
    rcases hj_cases with rfl | rfl <;> fin_cases a <;>
      simp [blockOf, witnessFlippedSpin4, witnessBlockSpin4, swap01_3,
        Matrix.mulVec, dotProduct, Fin.sum_univ_three] <;> ring
  rw [hdiff_vec]
  simp [vecNormSq, dotProduct, Fin.sum_univ_three]
  ring

private lemma gyroPrecessSpin_unit (γ t : ℝ) (i : Fin 2) :
    vecNormSq (gyroPrecessSpin γ t i) = 1 := by
  simp [vecNormSq, dotProduct, gyroPrecessSpin, Fin.sum_univ_three]
  have h := Real.cos_sq_add_sin_sq (γ * t)
  nlinarith

/-- **Node 4 (`participative_vs_structural_recursion_living_witness`, `.rooted`,
`spine_law_strict`):**
Provides an explicit finite-dimensional single-transition witness separating a passive structural
partition from a gauge-coupled ambient-field and bond-response configuration AND separating
dissipative settling from conservative gyrotropic precession directly on `s2SpectralFreeCap`,
`llgRHS`, and `Spine.clr`:
1. **Concrete 4-Oscillator (`K = 2, M = 2`, `D = 3`, `r > 4`, `T_spec ≥ 0`, `η > 0`, `k_* > 0`)
   Three-Way Witness at Identical Leaf Diversity (`PR = 2` exported for all 3; `S₂ = log 2, D = 1/2`
   exported for Configs A/B and proved for Config C in private helper `witness4_PR_S2_div`):**
   - **Config A (Passive Structural Partition — `k_intra = k_*, k_inter = 0, U = 1`):** exact
     equilibrium (`Spine.clr = 0` on all 6 edges, `tangentProjVec = 0` on all 4 sites), absorbing
     `k_inter = 0` (`∀ θ, Spine.clr η r⁻¹ θ 0 = 0`), and ZERO inter-group response under Block-0
     `180°` flip (`s2SpectralFreeCap` unchanged and `specFreeField` on Block 1 unchanged);
   - **Config B (Gauge-Coupled Single-Transition Ambient-Field & Bond-Response Witness — SAME physical
     states `z = (e₀, e₀, e₁, e₁)`, `B = 1`, `k_intra = k_inter = k_*`, inter-block `U = swap01_3`):**
     exact SAME leaf diversity (`PR = 2, S₂ = log 2, D = 1/2`), exact supercritical `Spine.clr = 0` on
     ALL 6 edges (both intra- and inter-block), STRICTLY HIGHER capital than Passive A by exact
     collective surplus `4 * (k_* - profileCost0 r0Profile r k_*) > 0`, AND strict nonzero single-transition
     inter-group response under Block-0 `180°` flip: radial ambient gauge-field change
     `ΔH_gauge(j ∈ B₁) = -4 k_* e₁` (`‖ΔH_gauge(j ∈ B₁)‖² = 16 k_*² > 0`) together with negative
     inter-block bond drift (`gaugeAlign: +1 → -1`, `Spine.clr < 0`).
     *Honest scope note:* because `ΔH_gauge = -4 k_* e₁` is collinear with the aligned Block-1 recipient
     spin `e₁`, the immediate tangential gauge torque on aligned Block-1 spins vanishes
     (`tangentProjVec e₁ ΔH_gauge = 0`) at the flip instant; the immediate dynamical channel separating
     Config B from Passive A here is the radial ambient gauge-field shift and the living inter-block
     `Spine.clr < 0` bond response (nonzero tangential recipient torque / multi-transition dynamics requires
     a tilted witness, listed in `docs/RECURSIVE_COHERENCE_BRIDGE.md` §6);
   - **Config C (Broken Internal Closure — `z = (e₀, e₁, e₀, e₁)`):** publicly exports `PR = 2`
     (with `S₂ = log 2, D = 1/2` proved in private helper `witness4_PR_S2_div`) and an intra-block
     edge with orthogonal sites where `Spine.clr η r⁻¹ (π/2) k_* = -(2 η / r) k_* < 0` actively
     erodes internal coherence.
2. **Concrete Conservative Gyrotropic Precession Witness on `s2SpectralFreeCap` (`α = 0, γ ≠ 0`):**
   Along `gyroPrecessSpin γ t` on `edge2` with constant vertical drive `h ≡ (0, 0, 1)` and constant
   `k ≡ k_*`, the trajectory exactly solves `ẋ_i = llgRHS γ 0 x_i (specFreeField ...)` and
   `Spine.clr = 0`, has **exact ZERO `s2SpectralFreeCap` production** (`HasDerivAt ... 0 t`) on a
   constant level set, YET maintains strictly nonzero squared speed `‖ẋ_i‖² = γ² > 0` forever! -/
theorem participative_vs_structural_recursion_living_witness :
    -- (1) Three-way 4-oscillator witness separating Passive A vs. Participative B vs. Broken Closure C
    (∀ (r T_spec η k_star : ℝ), 4 < r → 0 ≤ T_spec → 0 < η → 0 < k_star →
      Spine.clr 1 r⁻¹ 0 k_star = 0 →
      let hM : 0 < (2 : ℕ) := by decide
      let k_pass := blockK (K := 2) hM k_star 0
      let k_part : Fin (strictPairs 4).card → ℝ := fun _ => k_star
      -- Identical physical leaf diversity across A, B, and C
      participationRatio (gramMatrix witnessBlockSpin4) = 2 ∧
      renyi2Entropy (gramDensity witnessBlockSpin4) = Real.log 2 ∧
      linearDiversity (gramDensity witnessBlockSpin4) = 1 / 2 ∧
      participationRatio (gramMatrix witnessBrokenSpin4) = 2 ∧
      -- Config A (Passive structural partition): equilibrium + absorbing k_inter=0 + zero inter-group response
      (∀ e, Spine.clr η r⁻¹ (vecBondAngle (witnessBlockSpin4 ((completeGraph 4).src e))
        (witnessBlockSpin4 ((completeGraph 4).dst e))) (k_pass e) = 0) ∧
      (∀ i, tangentProjVec (witnessBlockSpin4 i)
        (specFreeField (completeGraph 4) T_spec 0 witnessBlockSpin4 k_pass i) = 0) ∧
      (∀ θ, Spine.clr η r⁻¹ θ 0 = 0) ∧
      s2SpectralFreeCap r0Profile (completeGraph 4) r T_spec 0 witnessFlippedSpin4 witnessFlippedSpin4_unit k_pass =
        s2SpectralFreeCap r0Profile (completeGraph 4) r T_spec 0 witnessBlockSpin4 witnessBlockSpin4_unit k_pass ∧
      (∀ j : Fin 4, (blockOf (K := 2) hM j).val ≠ 0 →
        specFreeField (completeGraph 4) T_spec 0 witnessFlippedSpin4 k_pass j =
          specFreeField (completeGraph 4) T_spec 0 witnessBlockSpin4 k_pass j) ∧
      -- Config B (Gauge-coupled single-transition witness): all 6 bonds supercritical + strictly higher capital + radial ambient field shift & negative inter-block Spine.clr response (zero immediate tangential torque on aligned e₁)
      (∀ e, gaugeAlign (completeGraph 4) witnessParticipativeU4 witnessBlockSpin4 e = 1 ∧
        Spine.clr η r⁻¹ (Real.arccos (gaugeAlign (completeGraph 4) witnessParticipativeU4 witnessBlockSpin4 e)) (k_part e) = 0) ∧
      gaugeSpectralFreeCap (completeGraph 4) r T_spec witnessParticipativeU4 (fun _ => 1) witnessBlockSpin4 k_part -
        s2SpectralFreeCap r0Profile (completeGraph 4) r T_spec 0 witnessBlockSpin4 witnessBlockSpin4_unit k_pass =
        4 * (k_star - profileCost0 r0Profile r k_star) ∧
      s2SpectralFreeCap r0Profile (completeGraph 4) r T_spec 0 witnessBlockSpin4 witnessBlockSpin4_unit k_pass <
        gaugeSpectralFreeCap (completeGraph 4) r T_spec witnessParticipativeU4 (fun _ => 1) witnessBlockSpin4 k_part ∧
      (∀ j : Fin 4, (blockOf (K := 2) hM j).val ≠ 0 →
        vecNormSq (gaugeBondField (completeGraph 4) witnessParticipativeU4 k_part witnessFlippedSpin4 j -
          gaugeBondField (completeGraph 4) witnessParticipativeU4 k_part witnessBlockSpin4 j) = 16 * k_star ^ 2 ∧
        0 < 16 * k_star ^ 2) ∧
      (∀ e, blockOf (K := 2) hM ((completeGraph 4).src e) ≠ blockOf (K := 2) hM ((completeGraph 4).dst e) →
        gaugeAlign (completeGraph 4) witnessParticipativeU4 witnessFlippedSpin4 e = -1 ∧
        Spine.clr η r⁻¹ (Real.arccos (gaugeAlign (completeGraph 4) witnessParticipativeU4 witnessFlippedSpin4 e)) (k_part e) < 0) ∧
      -- Config C (Broken internal closure): same PR=2 leaf diversity, yet intra-block Spine.clr < 0
      (∃ e, blockOf (K := 2) hM ((completeGraph 4).src e) = blockOf (K := 2) hM ((completeGraph 4).dst e) ∧
        Spine.clr η r⁻¹ (vecBondAngle (witnessBrokenSpin4 ((completeGraph 4).src e))
          (witnessBrokenSpin4 ((completeGraph 4).dst e))) k_star = -(2 * η / r) * k_star ∧
        Spine.clr η r⁻¹ (vecBondAngle (witnessBrokenSpin4 ((completeGraph 4).src e))
          (witnessBrokenSpin4 ((completeGraph 4).dst e))) k_star < 0)) ∧
    -- (2) Concrete conservative gyrotropic precession on s2SpectralFreeCap (0 production, γ² > 0 speed forever)
    (∀ (r T_spec η γ k_star : ℝ), 4 < r → 0 < η → γ ≠ 0 → 0 < k_star →
      Spine.clr 1 r⁻¹ 0 k_star = 0 →
      let h_z : Fin 2 → Fin 3 → ℝ := fun _ => ![0, 0, 1]
      ∀ t : ℝ,
        (∀ i, vecNormSq (gyroPrecessSpin γ t i) = 1) ∧
        (∀ i, HasDerivAt (fun s => gyroPrecessSpin γ s i)
          (llgRHS γ 0 (gyroPrecessSpin γ t i)
            (specFreeField edge2 T_spec h_z (gyroPrecessSpin γ t) (fun _ => k_star) i)) t) ∧
        Spine.clr η r⁻¹ (vecBondAngle (gyroPrecessSpin γ t 0) (gyroPrecessSpin γ t 1)) k_star = 0 ∧
        HasDerivAt (fun s => s2SpectralFreeCap r0Profile edge2 r T_spec h_z
          (gyroPrecessSpin γ s) (gyroPrecessSpin_unit γ s) (fun _ => k_star)) 0 t ∧
        (∀ i, vecNormSq (llgRHS γ 0 (gyroPrecessSpin γ t i)
          (specFreeField edge2 T_spec h_z (gyroPrecessSpin γ t) (fun _ => k_star) i)) = γ ^ 2 ∧
          0 < γ ^ 2)) := by
  refine ⟨?_, ?_⟩
  · -- Part 1: 4-oscillator three-way witness
    intro r T_spec η k_star hr4 hTnn hη hkpos hclr_star
    dsimp only
    have hr : 0 < r := by linarith
    have hM : 0 < (2 : ℕ) := by decide
    have hnode2 := living_sheet_carved_neighborhoods_shock_quarantine_and_revisability
    have hA1 := hnode2.1 (K := 2) (M := 2) le_rfl (by decide) le_rfl r T_spec 0 η k_star
      hr4 hTnn le_rfl hη hkpos hclr_star
    have hA3 := hnode2.2.2.1 (K := 2) (M := 2) le_rfl (by decide) le_rfl r T_spec k_star 0
      hr4 hTnn hkpos le_rfl
    have hclrη : Spine.clr η r⁻¹ 0 k_star = 0 := by
      unfold Spine.clr at hclr_star ⊢
      have : R0 k_star * Real.cos 0 - 2 * r⁻¹ * k_star = 0 := by simpa using hclr_star
      rw [this, mul_zero]
    have hB_align : ∀ e, gaugeAlign (completeGraph 4) witnessParticipativeU4 witnessBlockSpin4 e = 1 := by
      intro e
      rw [witnessParticipativeU4_eq_lifted]
      have hZ_eq : witnessBlockSpin4 = fun i => (1 : Matrix (Fin 3) (Fin 3) ℝ) *ᵥ
          (![(![1, 0, 0] : Fin 3 → ℝ), ![0, 1, 0]] (blockOf (K := 2) hM i)) := by
        funext i a; fin_cases i <;> fin_cases a <;> simp [witnessBlockSpin4, blockOf]
      rw [hZ_eq]
      by_cases hsame : blockOf (K := 2) hM ((completeGraph 4).src e) =
          blockOf (K := 2) hM ((completeGraph 4).dst e)
      · exact liftedBlockU_intra_align hM (fun _ => 1) (fun _ => by simp)
          ![(![1, 0, 0] : Fin 3 → ℝ), ![0, 1, 0]]
          (fun c => by fin_cases c <;> simp [vecNormSq, dotProduct, Fin.sum_univ_three])
          (fun _ => swap01_3) e hsame
      · have h1 := liftedBlockU_inter_align hM (fun _ => 1) (fun _ => by simp)
          ![(![1, 0, 0] : Fin 3 → ℝ), ![0, 1, 0]] (fun _ => swap01_3) e hsame
        dsimp only at h1; rw [h1]
        set eM := (strictPairsEquiv 2).symm
          (mkStrictPair (blockOf (K := 2) hM ((completeGraph 4).src e))
            (blockOf (K := 2) hM ((completeGraph 4).dst e)) hsame)
        have heM : (completeGraph 2).src eM = 0 ∧ (completeGraph 2).dst eM = 1 := by
          have hlt := completeGraph_src_lt_dst eM
          omega
        unfold gaugeAlign
        rw [heM.1, heM.2]
        simp [swap01_3_mulVec_e1, dotProduct, Fin.sum_univ_three]
    have hcap_diff :
        gaugeSpectralFreeCap (completeGraph 4) r T_spec witnessParticipativeU4 (fun _ => 1)
          witnessBlockSpin4 (fun _ => k_star) -
        s2SpectralFreeCap r0Profile (completeGraph 4) r T_spec 0 witnessBlockSpin4
          witnessBlockSpin4_unit (blockK (K := 2) hM k_star 0) =
        4 * (k_star - profileCost0 r0Profile r k_star) := by
      have hA_eq : s2SpectralFreeCap r0Profile (completeGraph 4) r T_spec 0 witnessBlockSpin4
          witnessBlockSpin4_unit (blockK (K := 2) hM k_star 0) =
          gaugeSpectralFreeCap (completeGraph 4) r T_spec (fun _ => 1) (fun _ => 1)
            witnessBlockSpin4 (blockK (K := 2) hM k_star 0) := by
        symm
        exact gauge_spectral_free_coexistence_recursive_participation_and_frame_boundary.{0}.1.1
          (completeGraph 4) r T_spec witnessBlockSpin4 witnessBlockSpin4_unit _
          (fun e => by unfold blockK; split_ifs; exact hkpos.le; exact le_rfl)
      rw [hA_eq]
      have hZ_eq : witnessBlockSpin4 = fun i => (1 : Matrix (Fin 3) (Fin 3) ℝ) *ᵥ
          (![(![1, 0, 0] : Fin 3 → ℝ), ![0, 1, 0]] (blockOf (K := 2) hM i)) := by
        funext i a; fin_cases i <;> fin_cases a <;> simp [witnessBlockSpin4, blockOf]
      have hU_B : witnessParticipativeU4 =
          liftedBlockU (K := 2) hM (fun _ => 1) (fun _ => swap01_3) := witnessParticipativeU4_eq_lifted
      have hU_A : (fun _ : Fin (strictPairs 4).card => (1 : Matrix (Fin 3) (Fin 3) ℝ)) =
          liftedBlockU (K := 2) hM (fun _ => 1) (fun _ => 1) := by
        funext e; unfold liftedBlockU; dsimp only; split_ifs <;> simp
      have hk_B : (fun _ : Fin (strictPairs 4).card => k_star) =
          liftedBlockK (K := 2) hM k_star (fun _ => k_star) := by
        funext e; unfold liftedBlockK; dsimp only; split_ifs <;> rfl
      have hk_A : blockK (K := 2) hM k_star 0 =
          liftedBlockK (K := 2) hM k_star (fun _ => 0) := by
        funext e; unfold blockK liftedBlockK; dsimp only; split_ifs <;> rfl
      have hred_B := gaugeSpectralFreeCap_block_reduction (K := 2) (M := 2) (by decide) hM
        r T_spec k_star (fun _ => 1) (fun _ => by simp)
        ![(![1, 0, 0] : Fin 3 → ℝ), ![0, 1, 0]]
        (fun c => by fin_cases c <;> simp [vecNormSq, dotProduct, Fin.sum_univ_three])
        (fun _ => 1) (fun _ => swap01_3) (fun _ => k_star)
      have hred_A := gaugeSpectralFreeCap_block_reduction (K := 2) (M := 2) (by decide) hM
        r T_spec k_star (fun _ => 1) (fun _ => by simp)
        ![(![1, 0, 0] : Fin 3 → ℝ), ![0, 1, 0]]
        (fun c => by fin_cases c <;> simp [vecNormSq, dotProduct, Fin.sum_univ_three])
        (fun _ => 1) (fun _ => 1) (fun _ => 0)
      dsimp only at hred_B hred_A
      have hB_eq_red : gaugeSpectralFreeCap (completeGraph 4) r T_spec witnessParticipativeU4 (fun _ => 1)
            witnessBlockSpin4 (fun _ => k_star) =
          (∑ e : Fin (strictPairs 2).card,
            ((2 : ℝ) ^ 2) * (k_star * gaugeAlign (completeGraph 2) (fun _ => swap01_3)
              ![(![1, 0, 0] : Fin 3 → ℝ), ![0, 1, 0]] e - profileCost0 r0Profile r k_star)) +
          T_spec * Real.log (participationRatio (gramMatrix (physFrame (fun _ => 1) ![(![1, 0, 0] : Fin 3 → ℝ), ![0, 1, 0]]))) +
          ((2 * (2 * (2 - 1) / 2) : ℕ) : ℝ) * (k_star - profileCost0 r0Profile r k_star) := by
        simpa [hZ_eq, hU_B, hk_B] using hred_B
      have hA_eq_red : gaugeSpectralFreeCap (completeGraph 4) r T_spec (fun _ => 1) (fun _ => 1)
            witnessBlockSpin4 (blockK (K := 2) hM k_star 0) =
          (∑ e : Fin (strictPairs 2).card,
            ((2 : ℝ) ^ 2) * (0 * gaugeAlign (completeGraph 2) (fun _ => 1)
              ![(![1, 0, 0] : Fin 3 → ℝ), ![0, 1, 0]] e - profileCost0 r0Profile r 0)) +
          T_spec * Real.log (participationRatio (gramMatrix (physFrame (fun _ => 1) ![(![1, 0, 0] : Fin 3 → ℝ), ![0, 1, 0]]))) +
          ((2 * (2 * (2 - 1) / 2) : ℕ) : ℝ) * (k_star - profileCost0 r0Profile r k_star) := by
        simpa [hZ_eq, hU_A, hk_A] using hred_A
      rw [hB_eq_red, hA_eq_red]
      have hpc0 : profileCost0 r0Profile r 0 = 0 :=
        (finite_step_whole_network_alternating_free_capital_ascent.1 r0Profile (Or.inl rfl) r hr).1
      have hcard2 : (strictPairs 2).card = 1 := by decide
      have he0 : ∀ e : Fin (strictPairs 2).card,
          gaugeAlign (completeGraph 2) (fun _ => swap01_3)
            ![(![1, 0, 0] : Fin 3 → ℝ), ![0, 1, 0]] e = 1 := fun e => by
        have hlt := completeGraph_src_lt_dst e
        have hs : (completeGraph 2).src e = 0 := by omega
        have hd : (completeGraph 2).dst e = 1 := by omega
        unfold gaugeAlign; rw [hs, hd]
        simp [swap01_3_mulVec_e1, dotProduct, Fin.sum_univ_three]
      simp_rw [he0, hpc0, zero_mul, sub_zero, mul_zero, Finset.sum_const_zero, mul_one,
        Finset.sum_const, Finset.card_univ, Fintype.card_fin, hcard2, nsmul_eq_mul]
      norm_num
    have hsur_pos : 0 < k_star - profileCost0 r0Profile r k_star :=
      sub_pos.mpr (profileCost0_lt_self_of_supercrit hr4 hkpos hclr_star)
    refine ⟨witness4_PR_S2_div.1, witness4_PR_S2_div.2.1, witness4_PR_S2_div.2.2.1,
      witness4_PR_S2_div.2.2.2.1, ?_, ?_, ?_, ?_, ?_, ?_, hcap_diff, by linarith, ?_, ?_, ?_⟩
    · intro e; rw [witnessBlockSpin4_eq_blockSpin]; exact hA1.1 e
    · intro i
      have h := hA1.2.1 i
      have h0 : (fun j : Fin 4 => (0 : ℝ) • blockSpin (K := 2) (M := 2) (by decide) hM j) = 0 := by
        funext j a; simp
      rw [h0] at h
      rw [witnessBlockSpin4_eq_blockSpin]; exact h
    · intro θ; unfold Spine.clr; rw [Foundation.Rung0.R0_zero]; ring
    · simp_rw [witnessBlockSpin4_eq_blockSpin, witnessFlippedSpin4_eq_flipBlock0Spin]
      exact hA3.1
    · intro j hj
      simp_rw [witnessBlockSpin4_eq_blockSpin, witnessFlippedSpin4_eq_flipBlock0Spin]
      exact (hA3.2.1 j hj).1
    · intro e
      refine ⟨hB_align e, ?_⟩
      rw [hB_align e, Real.arccos_one]; exact hclrη
    · intro j hj
      exact ⟨witness_block1_gaugeField_flip k_star j hj, by positivity⟩
    · intro e hne
      have halign_flip : gaugeAlign (completeGraph 4) witnessParticipativeU4 witnessFlippedSpin4 e = -1 := by
        unfold gaugeAlign witnessParticipativeU4
        rw [if_neg hne]
        have hlt : (completeGraph 4).src e < (completeGraph 4).dst e := completeGraph_src_lt_dst e
        revert hne hlt
        generalize (completeGraph 4).src e = i
        generalize (completeGraph 4).dst e = j
        intro hne hlt
        fin_cases i <;> fin_cases j <;>
          first
          | (exfalso; omega)
          | (exfalso; exact hne (by decide))
          | (simp [witnessFlippedSpin4, swap01_3, Matrix.mulVec, dotProduct, Fin.sum_univ_three])
      refine ⟨halign_flip, ?_⟩
      rw [halign_flip, Real.arccos_neg_one]
      unfold Spine.clr
      rw [Real.cos_pi]
      have hRp : 0 < R0 k_star := r0Profile.pos_on_pos hkpos
      have h2 : 0 < η * (2 * r⁻¹ * k_star) := by positivity
      nlinarith [mul_pos hη hRp, h2]
    · -- Broken closure C: edge (0, 1) is intra-block 0 yet spins are e₀, e₁
      let e01 : Fin (strictPairs 4).card :=
        (strictPairsEquiv 4).symm ⟨(0, 1), by decide⟩
      have hsrc : (completeGraph 4).src e01 = 0 := by
        unfold completeGraph e01; simp
      have hdst : (completeGraph 4).dst e01 = 1 := by
        unfold completeGraph e01; simp
      refine ⟨e01, by rw [hsrc, hdst]; decide, ?_, ?_⟩
      · rw [hsrc, hdst]
        have hdot : dotProduct (witnessBrokenSpin4 0) (witnessBrokenSpin4 1) = 0 := by
          simp [witnessBrokenSpin4, dotProduct, Fin.sum_univ_three]
        unfold vecBondAngle Spine.clr
        rw [hdot, Real.arccos_zero, Real.cos_pi_div_two]
        ring
      · rw [hsrc, hdst]
        have hdot : dotProduct (witnessBrokenSpin4 0) (witnessBrokenSpin4 1) = 0 := by
          simp [witnessBrokenSpin4, dotProduct, Fin.sum_univ_three]
        unfold vecBondAngle Spine.clr
        rw [hdot, Real.arccos_zero, Real.cos_pi_div_two]
        have h1 : η * (R0 k_star * 0 - 2 * r⁻¹ * k_star) = -(2 * η / r) * k_star := by ring
        rw [h1]
        have hpos : 0 < (2 * η / r) * k_star := by positivity
        linarith
  · -- Part 2: conservative gyrotropic precession witness on s2SpectralFreeCap
    intro r T_spec η γ k_star _ _ hγ hkpos hclr_star
    dsimp only
    set h_z : Fin 2 → Fin 3 → ℝ := fun _ => ![0, 0, 1]
    intro t
    have hPR_const : ∀ s, participationRatio (gramMatrix (gyroPrecessSpin γ s)) = 1 := fun s => by
      rw [pair_gram_PR _ (gyroPrecessSpin_unit γ s)]
      have hd : dotProduct (gyroPrecessSpin γ s 0) (gyroPrecessSpin γ s 1) = 1 :=
        gyroPrecessSpin_unit γ s 0
      rw [hd]; norm_num
    have hllg_eval : ∀ i : Fin 2,
        llgRHS γ 0 (gyroPrecessSpin γ t i)
          (specFreeField edge2 T_spec h_z (gyroPrecessSpin γ t) (fun _ => k_star) i) =
        ![-γ * Real.sin (γ * t), γ * Real.cos (γ * t), 0] := by
      intro i
      -- Both sites share the same spin u := gyroPrecessSpin γ t 0
      set u : Fin 3 → ℝ := ![Real.cos (γ * t), Real.sin (γ * t), 0]
      have hx_eq : ∀ j : Fin 2, gyroPrecessSpin γ t j = u := fun _ => rfl
      have hsf : specFreeField edge2 T_spec h_z (gyroPrecessSpin γ t) (fun _ => k_star) i =
          (k_star - 2 * T_spec) • u + ![0, 0, 1] := by
        unfold specFreeField effField siteField spectralRepulsionField
        rw [hPR_const t]
        have hnem : nematicCov (gyroPrecessSpin γ t) *ᵥ gyroPrecessSpin γ t i = u := by
          ext a
          have h1 := nematicCov_mulVec_eq (gyroPrecessSpin γ t) (gyroPrecessSpin γ t i) a
          rw [h1]
          simp only [Fin.sum_univ_two, hx_eq]
          have hu1 : dotProduct u u = 1 := gyroPrecessSpin_unit γ t 0
          rw [hu1]; ring
        rw [hnem]
        ext a
        fin_cases i <;> fin_cases a <;>
          simp [edge2, h_z, hx_eq, u, Finset.univ_unique, Fin.default_eq_zero] <;> ring
      rw [hsf, hx_eq i]
      ext a
      unfold llgRHS cross3
      fin_cases a <;> (dsimp [u]; ring)
    have hd_spin : ∀ i : Fin 2, HasDerivAt (fun s => gyroPrecessSpin γ s i)
        (llgRHS γ 0 (gyroPrecessSpin γ t i)
          (specFreeField edge2 T_spec h_z (gyroPrecessSpin γ t) (fun _ => k_star) i)) t := by
      intro i
      rw [hllg_eval i, hasDerivAt_pi]
      intro a
      fin_cases a
      · simpa [gyroPrecessSpin, mul_comm, mul_neg] using ((hasDerivAt_id t).const_mul γ).cos
      · simpa [gyroPrecessSpin, mul_comm] using ((hasDerivAt_id t).const_mul γ).sin
      · simpa [gyroPrecessSpin] using hasDerivAt_const t (0 : ℝ)
    have hclr0 : Spine.clr η r⁻¹
        (vecBondAngle (gyroPrecessSpin γ t 0) (gyroPrecessSpin γ t 1)) k_star = 0 := by
      unfold vecBondAngle
      have hu1 : dotProduct (gyroPrecessSpin γ t 0) (gyroPrecessSpin γ t 1) = 1 :=
        gyroPrecessSpin_unit γ t 0
      rw [hu1, Real.arccos_one]
      unfold Spine.clr at hclr_star ⊢
      have : R0 k_star * Real.cos 0 - 2 * r⁻¹ * k_star = 0 := by simpa using hclr_star
      rw [this, mul_zero]
    have hcap_const : (fun s => s2SpectralFreeCap r0Profile edge2 r T_spec h_z
        (gyroPrecessSpin γ s) (gyroPrecessSpin_unit γ s) (fun _ => k_star)) =
        fun _ => k_star - profileCost0 r0Profile r k_star := by
      funext s
      unfold s2SpectralFreeCap
      rw [s2NetworkFreeCap_eq_sdNetworkFreeCap_rcb r0Profile edge2 r h_z _ _ _ (fun _ => hkpos.le),
        hPR_const s, Real.log_one, mul_zero, add_zero]
      unfold sdNetworkFreeCap
      have hdot_e : dotProduct (gyroPrecessSpin γ s 0) (gyroPrecessSpin γ s 1) = 1 :=
        gyroPrecessSpin_unit γ s 0
      have hdot_h : ∀ j : Fin 2, dotProduct (h_z j) (gyroPrecessSpin γ s j) = 0 := fun j => by
        simp [h_z, gyroPrecessSpin, dotProduct, Fin.sum_univ_three]
      simp [edge2, hdot_e, hdot_h]
    have hd_cap : HasDerivAt (fun s => s2SpectralFreeCap r0Profile edge2 r T_spec h_z
        (gyroPrecessSpin γ s) (gyroPrecessSpin_unit γ s) (fun _ => k_star)) 0 t := by
      rw [hcap_const]; exact hasDerivAt_const t _
    have hspeed : ∀ i : Fin 2, vecNormSq (llgRHS γ 0 (gyroPrecessSpin γ t i)
        (specFreeField edge2 T_spec h_z (gyroPrecessSpin γ t) (fun _ => k_star) i)) = γ ^ 2 ∧
        0 < γ ^ 2 := fun i => by
      rw [hllg_eval i]
      refine ⟨?_, sq_pos_of_ne_zero hγ⟩
      simp [vecNormSq, dotProduct, Fin.sum_univ_three]
      have h := Real.sin_sq_add_cos_sq (γ * t)
      nlinarith
    exact ⟨gyroPrecessSpin_unit γ t, hd_spin, hclr0, hd_cap, hspeed⟩

end Node4ConcreteWitness

/-! ## Section 6 — Node 5: Bounded Autonomous Settling, Conservative Turning & External Work Necessity -/

section Node5SettlingBoundary

/-- **Node 5 (`bounded_ascent_settling_conservative_turning_and_work_necessity_math`, `.mathematics`,
`standalone_mathematics`):**
Establishes the exact closed-system settling boundary with razor-sharp separation between
dissipative production, reversible conservative turning, and external work/drive exchange:
1. **Discrete Bounded Monotone Ascent & Sufficient-Increase Settling:**
   For `F : ℕ → ℝ` bounded above by `F_max` with `0 ≤ F(t + 1) - F(t)`:
   - Exact telescoping `∑_{t < T} (F(t+1) - F(t)) = F(T) - F(0) ≤ F_max - F(0)`;
   - Long-run mean production `(F(T) - F(0)) / T → 0` and per-step production `F(t+1) - F(t) → 0`;
   - Under sufficient-increase `α * stepSq t ≤ F(t+1) - F(t)` (`α > 0, 0 ≤ stepSq t`):
     `∑_{t < T} stepSq t ≤ (F_max - F(0)) / α`, `Summable stepSq`, and `stepSq t → 0`.
2. **Continuous Bounded Monotone Ascent (Vanishing Long-Run Mean Production):**
   For `F, P : ℝ → ℝ` with `∀ t ≥ 0, HasDerivAt F (P t) t`, `0 ≤ P t`, and `F t ≤ F_max`:
   `∀ T ≥ 0, F 0 ≤ F T ≤ F_max` and `(F T - F 0) / T → 0` as `T → ∞`.
3. **General Reversible Skew-Symmetric Conservative Turning (`Jᵀ = -J` Orthogonal to `∇F`):**
   For every skew-symmetric `J` (`Jᵀ = -J`) and vector `g`, `⟨g, J g⟩ = 0` (zero capital production),
   with explicit unit-circle rotation `x(t) = (cos(ω t), sin(ω t))` (`ω ≠ 0`) keeping zero radial
   production and constant nonzero squared speed `‖ẋ(t)‖² = ω² > 0` forever.
4. **Signed External Work / Drive Necessity for Sustained Positive Net Production (Discrete & Continuous):**
   Under exact work balance `F(T) - F(0) = Prod(T) + W_ext(T)` with bounded `F(T) ≤ F_max` and
   sustained positive internal production `ε * T ≤ Prod(T)` (`ε > 0`), an autonomous closed system
   (`W_ext ≡ 0`) is impossible and signed external work MUST turn strictly negative
   `W_ext(T) ≤ (F_max - F(0)) - ε * T < 0` for all `T > (F_max - F(0)) / ε`. -/
theorem bounded_ascent_settling_conservative_turning_and_work_necessity_math :
    -- (1) Discrete bounded monotone ascent & sufficient-increase dissipative settling
    (∀ (F : ℕ → ℝ) (F_max : ℝ), (∀ t, F t ≤ F_max) → (∀ t, 0 ≤ F (t + 1) - F t) →
      (∀ T : ℕ, ∑ t ∈ Finset.range T, (F (t + 1) - F t) = F T - F 0 ∧ F T - F 0 ≤ F_max - F 0) ∧
      Tendsto (fun T : ℕ => (F T - F 0) / (T : ℝ)) atTop (nhds 0) ∧
      Tendsto (fun t : ℕ => F (t + 1) - F t) atTop (nhds 0) ∧
      (∀ (α : ℝ) (stepSq : ℕ → ℝ), 0 < α → (∀ t, 0 ≤ stepSq t) →
        (∀ t, α * stepSq t ≤ F (t + 1) - F t) →
        (∀ T : ℕ, ∑ t ∈ Finset.range T, stepSq t ≤ (F_max - F 0) / α) ∧
        Summable stepSq ∧
        Tendsto stepSq atTop (nhds 0))) ∧
    -- (2) Continuous bounded monotone ascent (vanishing long-run average production)
    (∀ (F P : ℝ → ℝ) (F_max : ℝ),
      (∀ t : ℝ, 0 ≤ t → HasDerivAt F (P t) t) →
      (∀ t : ℝ, 0 ≤ t → 0 ≤ P t) →
      (∀ t : ℝ, 0 ≤ t → F t ≤ F_max) →
      (∀ T : ℝ, 0 ≤ T → F 0 ≤ F T ∧ F T ≤ F_max) ∧
      Tendsto (fun T : ℝ => (F T - F 0) / T) atTop (nhds 0)) ∧
    -- (3) Reversible skew-symmetric conservative turning (zero production, nonzero speed forever)
    ((∀ {D : ℕ} (J : Matrix (Fin D) (Fin D) ℝ) (g : Fin D → ℝ),
        Jᵀ = -J → dotProduct g (J *ᵥ g) = 0) ∧
     (∀ ω : ℝ, ω ≠ 0 →
        let J2 : Matrix (Fin 2) (Fin 2) ℝ := !![0, -ω; ω, 0]
        let x : ℝ → Fin 2 → ℝ := fun t => ![Real.cos (ω * t), Real.sin (ω * t)]
        J2ᵀ = -J2 ∧
        ∀ t : ℝ,
          vecNormSq (x t) = 1 ∧
          HasDerivAt x (J2 *ᵥ x t) t ∧
          HasDerivAt (fun s => vecNormSq (x s)) 0 t ∧
          vecNormSq (J2 *ᵥ x t) = ω ^ 2 ∧
          0 < ω ^ 2)) ∧
    -- (4) Signed external work / drive necessity for sustained positive net production
    ((∀ (F Prod W_ext : ℕ → ℝ) (F_max ε : ℝ),
        0 < ε → (∀ T, F T ≤ F_max) →
        (∀ T, F T - F 0 = Prod T + W_ext T) →
        (∀ T : ℕ, ε * (T : ℝ) ≤ Prod T) →
        ¬ (∀ T, W_ext T = 0) ∧
        ∀ T : ℕ, (F_max - F 0) / ε < (T : ℝ) →
          W_ext T ≤ (F_max - F 0) - ε * (T : ℝ) ∧ W_ext T < 0) ∧
     (∀ (F Prod W_ext : ℝ → ℝ) (F_max ε : ℝ),
        0 < ε → (∀ T, 0 ≤ T → F T ≤ F_max) →
        (∀ T, 0 ≤ T → F T - F 0 = Prod T + W_ext T) →
        (∀ T, 0 ≤ T → ε * T ≤ Prod T) →
        ¬ (∀ T, 0 ≤ T → W_ext T = 0) ∧
        ∀ T : ℝ, 0 ≤ T → (F_max - F 0) / ε < T →
          W_ext T ≤ (F_max - F 0) - ε * T ∧ W_ext T < 0)) := by
  refine ⟨?_, ?_, ⟨?_, ?_⟩, ⟨?_, ?_⟩⟩
  · -- Part 1: discrete bounded monotone ascent & sufficient-increase settling
    intro F F_max hbdd hinc
    have htele : ∀ T : ℕ, ∑ t ∈ Finset.range T, (F (t + 1) - F t) = F T - F 0 := fun T => by
      induction T with
      | zero => simp
      | succ n ih => rw [Finset.sum_range_succ, ih]; ring
    have hnonneg_F : ∀ T : ℕ, 0 ≤ F T - F 0 := fun T => by
      rw [← htele T]; exact Finset.sum_nonneg fun t _ => hinc t
    have havg : Tendsto (fun T : ℕ => (F T - F 0) / (T : ℝ)) atTop (nhds 0) := by
      have hzero_r : Tendsto (fun T : ℕ => (F_max - F 0) / (T : ℝ)) atTop (nhds 0) := by
        simpa [div_eq_mul_inv] using
          (tendsto_inv_atTop_zero.comp tendsto_natCast_atTop_atTop).const_mul (F_max - F 0)
      refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hzero_r ?_ ?_
      · filter_upwards [eventually_ge_atTop 1] with T _
        exact div_nonneg (hnonneg_F T) (Nat.cast_nonneg T)
      · filter_upwards [eventually_ge_atTop 1] with T _
        exact div_le_div_of_nonneg_right (by linarith [hbdd T]) (Nat.cast_nonneg T)
    have hsumm : Summable (fun t : ℕ => F (t + 1) - F t) :=
      summable_of_sum_range_le (c := F_max - F 0) hinc (fun T => by rw [htele T]; linarith [hbdd T])
    refine ⟨fun T => ⟨htele T, by linarith [hbdd T]⟩, havg, hsumm.tendsto_atTop_zero, ?_⟩
    intro α stepSq hα hstep_nn hsuff
    have hsum_le : ∀ T : ℕ, ∑ t ∈ Finset.range T, stepSq t ≤ (F_max - F 0) / α := by
      intro T
      rw [le_div_iff₀ hα, mul_comm, Finset.mul_sum]
      calc ∑ t ∈ Finset.range T, α * stepSq t
          ≤ ∑ t ∈ Finset.range T, (F (t + 1) - F t) := Finset.sum_le_sum fun t _ => hsuff t
        _ = F T - F 0 := htele T
        _ ≤ F_max - F 0 := by linarith [hbdd T]
    have hsumm_step : Summable stepSq := summable_of_sum_range_le hstep_nn hsum_le
    exact ⟨hsum_le, hsumm_step, hsumm_step.tendsto_atTop_zero⟩
  · -- Part 2: continuous bounded monotone ascent
    intro F P F_max hderiv hPnn hbdd
    have hmono : MonotoneOn F (Set.Ici 0) := by
      refine monotoneOn_of_deriv_nonneg (convex_Ici 0) ?_ ?_ ?_
      · exact fun t ht => (hderiv t ht).continuousAt.continuousWithinAt
      · exact fun t ht => (hderiv t (le_of_lt (by simpa [interior_Ici] using ht))).differentiableAt.differentiableWithinAt
      · intro t ht
        have ht0 : 0 ≤ t := le_of_lt (by simpa [interior_Ici] using ht)
        rw [(hderiv t ht0).deriv]
        exact hPnn t ht0
    have hbounds : ∀ T : ℝ, 0 ≤ T → F 0 ≤ F T ∧ F T ≤ F_max := fun T hT =>
      ⟨hmono Set.self_mem_Ici hT hT, hbdd T hT⟩
    have havg : Tendsto (fun T : ℝ => (F T - F 0) / T) atTop (nhds 0) := by
      have hhi : Tendsto (fun T : ℝ => (F_max - F 0) / T) atTop (nhds 0) := by
        simpa [div_eq_mul_inv] using tendsto_inv_atTop_zero.const_mul (F_max - F 0)
      refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hhi ?_ ?_
      · filter_upwards [eventually_gt_atTop (0 : ℝ)] with T hT
        exact div_nonneg (sub_nonneg.mpr (hbounds T hT.le).1) hT.le
      · filter_upwards [eventually_gt_atTop (0 : ℝ)] with T hT
        exact div_le_div_of_nonneg_right (by linarith [(hbounds T hT.le).2]) hT.le
    exact ⟨hbounds, havg⟩
  · -- Part 3a: general skew-symmetric orthogonality
    intro D J g hJ
    have h1 : dotProduct g (J *ᵥ g) = dotProduct (Jᵀ *ᵥ g) g := by
      rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose]
    rw [hJ, Matrix.neg_mulVec, neg_dotProduct, dotProduct_comm (J *ᵥ g) g] at h1
    linarith
  · -- Part 3b: explicit 2D conservative rotation witness
    intro ω hω
    dsimp only
    have hskew : (!![0, -ω; ω, 0] : Matrix (Fin 2) (Fin 2) ℝ)ᵀ = -!![0, -ω; ω, 0] := by
      ext i j; fin_cases i <;> fin_cases j <;> simp
    refine ⟨hskew, fun t => ?_⟩
    have hunit : ∀ s, vecNormSq (![Real.cos (ω * s), Real.sin (ω * s)] : Fin 2 → ℝ) = 1 := fun s => by
      unfold vecNormSq dotProduct
      simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one]
      have h := Real.cos_sq_add_sin_sq (ω * s); nlinarith
    have hJv : (!![0, -ω; ω, 0] : Matrix (Fin 2) (Fin 2) ℝ) *ᵥ
        ![Real.cos (ω * t), Real.sin (ω * t)] = ![-ω * Real.sin (ω * t), ω * Real.cos (ω * t)] := by
      ext i; fin_cases i <;> simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two]
    have hd : HasDerivAt (fun s => (![Real.cos (ω * s), Real.sin (ω * s)] : Fin 2 → ℝ))
        ((!![0, -ω; ω, 0] : Matrix (Fin 2) (Fin 2) ℝ) *ᵥ ![Real.cos (ω * t), Real.sin (ω * t)]) t := by
      rw [hJv, hasDerivAt_pi]
      intro a; fin_cases a
      · simpa [mul_comm, mul_neg] using ((hasDerivAt_id t).const_mul ω).cos
      · simpa [mul_comm] using ((hasDerivAt_id t).const_mul ω).sin
    have hd_norm : HasDerivAt (fun s => vecNormSq (![Real.cos (ω * s), Real.sin (ω * s)] : Fin 2 → ℝ)) 0 t := by
      simp_rw [hunit]; exact hasDerivAt_const t (1 : ℝ)
    have hspd : vecNormSq ((!![0, -ω; ω, 0] : Matrix (Fin 2) (Fin 2) ℝ) *ᵥ
        ![Real.cos (ω * t), Real.sin (ω * t)]) = ω ^ 2 := by
      rw [hJv]
      unfold vecNormSq dotProduct
      simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one]
      have h := Real.sin_sq_add_cos_sq (ω * t); nlinarith
    exact ⟨hunit t, hd, hd_norm, hspd, sq_pos_of_ne_zero hω⟩
  · -- Part 4a: discrete signed external work necessity
    intro F Prod W_ext F_max ε hε hbdd hbal hprod
    have hneg : ∀ T : ℕ, (F_max - F 0) / ε < (T : ℝ) →
        W_ext T ≤ (F_max - F 0) - ε * (T : ℝ) ∧ W_ext T < 0 := fun T hT => by
      have h1 : W_ext T ≤ (F_max - F 0) - ε * (T : ℝ) := by
        linarith [hbdd T, hbal T, hprod T]
      have h2 : (F_max - F 0) < ε * (T : ℝ) := (div_lt_iff₀ hε).mp hT |>.trans_eq (mul_comm _ _)
      exact ⟨h1, by linarith⟩
    refine ⟨fun hzero => ?_, hneg⟩
    obtain ⟨T, hT⟩ := exists_nat_gt ((F_max - F 0) / ε)
    have hlt := (hneg T hT).2
    rw [hzero T] at hlt
    exact lt_irrefl 0 hlt
  · -- Part 4b: continuous signed external work necessity
    intro F Prod W_ext F_max ε hε hbdd hbal hprod
    have hneg : ∀ T : ℝ, 0 ≤ T → (F_max - F 0) / ε < T →
        W_ext T ≤ (F_max - F 0) - ε * T ∧ W_ext T < 0 := fun T hT0 hT => by
      have h1 : W_ext T ≤ (F_max - F 0) - ε * T := by
        linarith [hbdd T hT0, hbal T hT0, hprod T hT0]
      have h2 : (F_max - F 0) < ε * T := (div_lt_iff₀ hε).mp hT |>.trans_eq (mul_comm _ _)
      exact ⟨h1, by linarith⟩
    refine ⟨fun hzero => ?_, hneg⟩
    set T := max 0 ((F_max - F 0) / ε) + 1
    have hT0 : 0 ≤ T := by positivity
    have hTgt : (F_max - F 0) / ε < T := by
      have : (F_max - F 0) / ε ≤ max 0 ((F_max - F 0) / ε) := le_max_right _ _
      linarith
    have hlt := (hneg T hT0 hTgt).2
    rw [hzero T hT0] at hlt
    exact lt_irrefl 0 hlt

end Node5SettlingBoundary

/-! ## Section 7 — Registered Rung-0 `NodeMeta` Entries (5 Nodes) -/

def node_spectral_free_two_oscillator_bifurcation_and_living_polarity : NodeMeta :=
  { decl := ``spectral_free_two_oscillator_bifurcation_and_living_polarity,
    rung := 0, kind := .proven, root := .rooted,
    title := "TWO-OSCILLATOR SPECTRAL-FREE BIFURCATION & LIVING-COUPLING POLARITY LAW: proves exact edge2 reductions of phaseSpectralFreeCap and s2SpectralFreeCap to k c - U_r(k) + T_spec log(2/(1+c²)); sharp optimality bifurcation at T_spec = k (alignment c = 1 uniquely maximizes in c on [-1,1] for T_spec ≤ k, while for k < T_spec unique interior alignment c* = k/(T_spec + √(T_spec² - k²)) ∈ (0,1) strictly beats both c = 1 and c = 0, with pairSpin representatives); continuous regime transition as k crosses T_spec, exact conditional fixed-k c-optimal living Spine.clr = 0 branch on (0, k_*), and un-gauged Stationary Ignorance decay ceiling (Spine.clr < 0 when c* ≤ 4/r)",
    paper := "docs/RECURSIVE_COHERENCE_BRIDGE.md (§1); SpectralFreeCoherenceCapital.lean; BesselTuran.lean" }

def node_recursive_gauge_transported_diversity_decomposition_math : NodeMeta :=
  { decl := ``recursive_gauge_transported_diversity_decomposition_math,
    rung := 0, kind := .proven, root := .mathematics,
    title := "EXACT RECURSIVE GAUGE-TRANSPORTED DIVERSITY DECOMPOSITION (NO DOUBLE-COUNTING ACROSS ARBITRARY TREES): proves O(D) invariance and convex PSD closure of D(ρ) = 1 - Tr(ρ²), exact single-step identity D(ρ_P) = ∑ w_a D(ρ_a) + ∑ w_a ‖U_a ρ_a U_aᵀ - ρ_P‖_F² with zero-surplus iff active transported equality, arbitrary-depth DiversityTree telescoping recursion plus explicit 2-tier specialization, PSD unit-trace bounds 0 ≤ D ≤ 1 - 1/D, and exact monotone Rényi-2 correspondence S₂(ρ) = log PR(ρ) = -log(1 - D(ρ))",
    paper := "docs/RECURSIVE_COHERENCE_BRIDGE.md (§2); SpectralFreeCoherenceCapital.lean" }

def node_gauge_spectral_free_coexistence_recursive_participation_and_frame_boundary : NodeMeta :=
  { decl := ``gauge_spectral_free_coexistence_recursive_participation_and_frame_boundary,
    rung := 0, kind := .proven, root := .rooted,
    title := "GAUGE-AWARE SPECTRAL-FREE COEXISTENCE, LOCKED-SLICE DUAL-SECTOR CLOSURE & LOCAL-VS-GLOBAL FRAME BOUNDARY: bridges gaugeSpectralFreeCap to s2SpectralFreeCap and -SpineGauge.twistedEnergy; proves unpriced reflection-link (swap01_3) Agreement-Through-Relationship coexistence (orthogonal states with PR = 2, gaugeAlign = 1, exact supercritical Spine.clr = 0, strictly beating every un-gauged pair in s2SpectralFreeCap for all k, T_spec > 0); proves exact static locked-slice N = KM → K three-term closure on completeGraph (K * M) (M²-scaled inter-block alignment and maintenance + T_spec log PR(G(B_macro Z)) + nonzero intra-block surplus K*(M*(M-1)/2)*(k_intra - U_r(k_intra)), associative relChain, form-invariant Spine.clr); and proves independent local Q_i + lab Q₀ invariance via covariant B_i ↦ Q₀ B_i Q_iᵀ vs. shared-global Q with raw B ≡ 1, raw-PR local-gauge collapse (-T_spec log 2) counterexample, SO(3) gauge-irreducible triangle holonomy, and U(1) FrameGaugeNegative vs nontrivial SpineGauge.holonomy separation",
    paper := "docs/RECURSIVE_COHERENCE_BRIDGE.md (§3); MaxwellOrganogenesisAndScaleLaws.lean; ChiralStrategyAndGaugeComposition.lean; FrameGaugeNegative.lean; SpineGauge.lean" }

def node_participative_vs_structural_recursion_living_witness : NodeMeta :=
  { decl := ``participative_vs_structural_recursion_living_witness,
    rung := 0, kind := .proven, root := .rooted,
    title := "CONCRETE 4-OSCILLATOR PASSIVE-VS-GAUGE-COUPLED BOND/AMBIENT-FIELD WITNESS & CONSERVATIVE PRECESSION ON s2SpectralFreeCap: constructs 3 configurations sharing PR = 2 (with S₂ = log 2, D = 1/2 exported for A/B) separating Passive Structural Partition (k_inter = 0 absorbing, zero inter-group flip response), Gauge-Coupled Single-Transition Witness (all 6 bonds supercritical Spine.clr = 0, strictly higher capital by 4(k_* - U_r(k_*)) > 0, exact 16 k_*² radial ambient gauge-field change collinear with e₁ [zero immediate tangential torque on aligned e₁] and negative inter-block Spine.clr < 0 on 180° flip), and Broken Closure (PR = 2 with intra-block Spine.clr < 0); plus explicit α = 0 gyrotropic llgRHS precession witness on edge2 with exact zero s2SpectralFreeCap production and permanent squared speed γ² > 0",
    paper := "docs/RECURSIVE_COHERENCE_BRIDGE.md (§4); MaxwellOrganogenesisAndScaleLaws.lean; SpectralFreeCoherenceCapital.lean" }

def node_bounded_ascent_settling_conservative_turning_and_work_necessity_math : NodeMeta :=
  { decl := ``bounded_ascent_settling_conservative_turning_and_work_necessity_math,
    rung := 0, kind := .proven, root := .mathematics,
    title := "BOUNDED MONOTONE ASCENT SETTLING, REVERSIBLE CONSERVATIVE TURNING & SIGNED EXTERNAL WORK NECESSITY: proves discrete and continuous bounded monotone ascent force vanishing long-run mean production ((F T - F 0)/T → 0) and discrete per-step vanishing (with sufficient-increase α stepSq ≤ ΔF implying ∑ stepSq ≤ (F_max - F 0)/α and stepSq → 0); separates dissipative settling from reversible skew-symmetric turning (Jᵀ = -J ⇒ ⟨g, J g⟩ = 0, explicit unit-circle rotation with zero radial production and squared speed ω² > 0 forever); and proves sustained linear positive production ε T ≤ Prod T on bounded F is impossible for closed W_ext ≡ 0 and strictly requires negative signed external work W_ext T ≤ (F_max - F 0) - ε T < 0 for all T > (F_max - F 0) / ε",
    paper := "docs/RECURSIVE_COHERENCE_BRIDGE.md (§5)" }

end
end Foundation.Rung0.RecursiveCoherenceBridge
