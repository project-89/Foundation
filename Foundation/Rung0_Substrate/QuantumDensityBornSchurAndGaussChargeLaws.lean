/-
Rung 0 (substrate) — QUANTUM DENSITY-MATRIX BORN READOUT VS. VECTOR-EMA CANCELLATION,
TARGET-SIDE SCHUR INTERSECTION RANK LIFT, GAUSS-LAW DELIMITER CHARGE CONSERVATION, AND
BIPARTITE 2-SITE ASSOCIATIVE DENSITY ECHO LAWS (Wave 28):
1. QUANTUM DENSITY-MATRIX BORN READOUT VS. VECTOR-EMA CANCELLATION & RÉNYI-2 EFFECTIVE RANK:
   (a) Busch–Gleason PSD density operator `ρ = ∑ i, w_i |u_i⟩⟨u_i|` (`densityMatW28.PosSemidef`,
       `Matrix.trace (densityMatW28 w u) = 1`), exact quadratic-form & trace-projector Born
       equivalence `bornValW28 w u φ = dotProduct φ.ofLp ((densityMatW28 w u).mulVec φ.ofLp) =
       Matrix.trace (densityMatW28 w u * rankOneMatW28 φ.ofLp) ≥ 0`, extending identically to the
       `p`-copy tensor density operator `tensorDensityMatW28 p w u` on `Fin p → Fin D`
       (`PosSemidef`, unit trace `= 1`, exact linear-trace `O(V·D)` Born reduction
       `tensorBornValW28 p w u φ = ∑ i, w_i ⟨u_i, φ⟩^(2p) ≥ 0`) with exact `O(D)` invariance;
   (b) Exact Rényi-2 purity for arbitrary mixtures
       `Matrix.trace (ρ * ρ) = frobSqW28 ρ = ∑ i, ∑ j, w_i w_j ⟨u_i, u_j⟩²`, specializing on
       pairwise-orthogonal unit states to `frobSqW28 ρ = ∑ i, w_i²` (`= 1 / k` at uniform weights,
       hence effective rank `1 / Tr(ρ²) = k`) and exact Born recovery `bornValW28 w u (u j) = w j`,
       contrasted against antipodal destructive cancellation (`k = 2, u_1 = -u_0, w = (1/2, 1/2)`):
       rank-1 Vector EMA collapses identically (`vecEMAW28 = 0`, `⟨vecEMAW28, u_0⟩ = 0`) while
       Born readout preserves exact unit alignment (`bornValW28 w u u_0 = 1`, `bornValW28 w u u_riv = 0`);
   (c) Upstream Spine `loheRHS` (`twoOscAmpQuat` / `twoOscMotherEnergy`) coupling proving strict
       `O(D)`-invariant Born target win (`re → 1`) vs. antipodal Vector-EMA exact tie freeze
       (`loheRHS = 0`), plus concrete `D = 2` orthogonal and antipodal witnesses;
2. TARGET-SIDE SCHUR / HADAMARD INTERSECTION GATE & ENTANGLED RANK LIFT:
   (a) Exact single-lag distractor annihilation (`s₁ v_d = 0 ∨ s₂ v_d = 0 → schurGateW28 s₁ s₂ v_d = 0`)
       versus strict positive intersection (`0 < s₁ v_t → 0 < s₂ v_t → 0 < schurGateW28 s₁ s₂ v_t`),
       even when the single-lag distractor strictly beats the target under additive scoring
       (`addScoreW28 s₁ s₂ v_t < addScoreW28 s₁ s₂ v_d`);
   (b) Exact `O(D) × O(D)` invariance of nonnegative inner-product fields `max 0 ⟨u_l, w_l v⟩`,
       general PSD closure of Hadamard products of finite outer-product mixtures (Schur Product
       Theorem), and an explicit `Fin 4` Schur rank-lift witness: two rank-2 PSD block matrices
       `A, B` (each with explicit 2D orthogonal kernel) whose additive sum `A + B` remains singular
       (`(A + B) *ᵥ ![1, -1, -1, 1] = 0`, `Matrix.det (A + B) = 0`) while their Schur/Hadamard
       product `A ⊙ B = 1` lifts to full rank 4 (`Matrix.det (A ⊙ B) = 1`, trivial kernel);
   (c) Upstream Spine `loheRHS` coupling contrasting `O(D) × O(D)`-invariant Schur intersection
       target selection (`re → 1`) against additive distractor takeover (`imI → 1`), with a
       concrete `V = 3, D = 2` inner-product witness;
3. GAUSS-LAW `ℤ × ℤ₂` DELIMITER CHARGE CONSERVATION & SCOPE CLOSURE:
   (a) Exact loop-closure conservation (`chargeAfterW28 q₀ s = q₀ ↔ s.sum = 0`,
       `parityAfterW28 p₀ s = p₀ ↔ s.foldl xor false = false`), exact balanced-scope concatenation
       additivity (`chargeAfterW28 q₀ (s₁ ++ s₂) = chargeAfterW28 (chargeAfterW28 q₀ s₁) s₂`,
       `parityAfterW28 p₀ (s₁ ++ s₂) = parityAfterW28 (parityAfterW28 p₀ s₁) s₂`), and exact `ℤ₂`
       quote-parity involution (`parityAfterW28 p₀ (s ++ s) = p₀`);
   (b) Exact Gauss-law forbidden-closure exclusion: at closed scope `q = 0`, close `-1` yields
       forbidden negative charge `q' = -1 < 0` (violating `0 ≤ q'`), whereas on open scope `0 < q`,
       close `-1` preserves nonnegativity `0 ≤ q' = q - 1 < q` (strict debt reduction);
   (c) Upstream Spine `loheRHS` coupling for charge-gated closing energy
       `closeGateEnergyW28 α β q = if 0 < q then α else -β` (`α > 0, β > 0`), proving strict
       closing preference (`re → 1`) on open scope (`0 < q`), strict suppression (`imI → 1`) on
       neutral/closed scope (`q = 0`), and exact trajectory invariance under any balanced nested
       sub-scope (`s.sum = 0`), with explicit balanced, open, and forbidden-closure witnesses; AND
4. BIPARTITE 2-SITE DENSITY ASSOCIATIVE ECHO & EXPONENTIAL CROSSTALK SUPPRESSION:
   (a) Exact non-negativity (`0 ≤ bipartiteBornScoreW28 p w c φ q_ctx φ_cand`), exact `O(D) × O(D)`
       simultaneous invariance under independent context and token orthogonal isometries `Q_c, Q_φ`,
       and exact `p = 1` 2-site bipartite density-matrix equivalence on `Fin D × Fin D`
       (`bipartiteDensityMatW28.PosSemidef`, trace `= ∑ w_i`, and exact quadratic-form & trace
       contraction equality `bipartiteBornScoreW28 1 w c φ q_ctx φ_cand =
       dotProduct (kronVecW28 q_ctx φ_cand) ((bipartiteDensityMatW28 w c φ).mulVec (kronVecW28 q_ctx φ_cand))`);
   (b) Exact phrase-echo isolation & exponential distractor suppression: matching unit episode
       `(c j₀ = q_ctx, φ j₀ = φ_tgt)` guarantees `w j₀ ≤ bipartiteBornScoreW28 p w c φ q_ctx φ_tgt`
       while unit distractors with `|⟨c i, q_ctx⟩| ≤ ρ < 1` and `⟨φ j₀, φ_riv⟩ = 0` satisfy
       `bipartiteBornScoreW28 p w c φ q_ctx φ_riv ≤ (∑_{i ≠ j₀} w_i) * ρ ^ (2 * p)` for all `p ≥ 1`,
       which drops strictly below `w j₀` for all sufficiently large `p ≥ p₀` (arbitrary distractor
       bank clearance);
   (c) Upstream Spine `loheRHS` coupling proving `O(D) × O(D)`-invariant phrase-echo recovery
       (`re → 1`) for all `p ≥ p₀`, plus a concrete rational Pythagorean-triple `D = 2, K = 3`
       witness (`ρ = 3/5`, `w = ![1/5, 2/5, 2/5]`) exhibiting an exact `p = 1 → p = 2` clearance
       transition (rival wins `36/125 > 1/5` at `p = 1`, target wins `1/5 > 324/3125` at `p = 2`).

UPSTREAM SPINE ROOTS VS. SUPPORTING SCAFFOLDS (honest verified inventory):
- **Genuine upstream Spine-rooted objects reached directly by ALL 4 theorem types (`Tools/GenViews.lean`):**
  - All 4 headline theorems directly reference `Foundation.Rung0.loheRHS` (via `twoOscAmpQuat` and
    `twoOscMotherEnergy` with explicit `diagDriveQuat`), and Theorem 1 also directly references
    Wave 26 `FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.twoOsc_tie_freeze`.
- **SCOPE (honest; do not round up):**
  - This module formalizes standalone finite-dimensional Hilbert-space / matrix quantum density
    algebra, Schur/Hadamard matrix positivity and rank lift, discrete `ℤ × ℤ₂` monoid-action charge
    bookkeeping, `EuclideanSpace ℝ (Fin D)` orthogonal isometries, and scalar-drive `loheRHS`
    modelling bridges. No formal equivalence with any external Python runtime, corpus, tokenizer,
    or empirical benchmark is proved here. Each `NodeMeta` record explicitly declares its `loheRHS`
    scalar-drive modelling bridge in `imports`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Rung0_Substrate.TimeAsDepthAndAdaptiveSettling
import Foundation.Rung0_Substrate.RestingRingWinnerTakeAllAndRivalCancellation
import Foundation.Rung0_Substrate.UnifiedOrganIntegrationAndGroundingLaws
import Foundation.Rung0_Substrate.FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.QuantumDensityBornSchurAndGaussChargeLaws

open Foundation.Meta
open Foundation.Rung0
open Filter Finset Matrix
open scoped BigOperators RealInnerProductSpace Quaternion Topology

noncomputable section

/-! ============================================================================
    SECTION 0 — SHARED UPSTREAM ROOTED WRAPPERS, EUCLIDEAN & MATRIX HELPERS
    ============================================================================ -/

section SharedHelpersW28

/-- Alias for Wave 19 `twoOscAmpQuat` (`S¹ ⊂ S³ ⊂ ℍ` `loheRHS` competition trajectory). -/
abbrev twoOscAmpQuatW28 :=
  Foundation.Rung0.RestingRingWinnerTakeAllAndRivalCancellation.twoOscAmpQuat

/-- Alias for Wave 19 `twoOscMotherEnergy`. -/
abbrev twoOscMotherEnergyW28 :=
  Foundation.Rung0.RestingRingWinnerTakeAllAndRivalCancellation.twoOscMotherEnergy

/-- Alias for Wave 15 `diagDriveQuat`. -/
abbrev diagDriveQuatW28 :=
  Foundation.Rung0.TimeAsDepthAndAdaptiveSettling.diagDriveQuat

/-- Named extraction pack for two-oscillator `loheRHS` ODE, dissipation, and limits. -/
private structure TwoOscPackW28 (r₁ r₂ g₁ g₂ : ℝ) : Prop where
  norm_one : ∀ τ : ℝ, ‖twoOscAmpQuatW28 r₁ r₂ g₁ g₂ τ‖ = 1
  ode : ∀ τ : ℝ,
    HasDerivAt (twoOscAmpQuatW28 r₁ r₂ g₁ g₂)
      (loheRHS (twoOscAmpQuatW28 r₁ r₂ g₁ g₂ τ)
        (-diagDriveQuatW28 ![g₁, g₂, 0, 0] (twoOscAmpQuatW28 r₁ r₂ g₁ g₂ τ))) τ
  energy_deriv : ∀ τ : ℝ,
    HasDerivAt (fun t => twoOscMotherEnergyW28 g₁ g₂ (twoOscAmpQuatW28 r₁ r₂ g₁ g₂ t))
      (-(‖loheRHS (twoOscAmpQuatW28 r₁ r₂ g₁ g₂ τ)
        (-diagDriveQuatW28 ![g₁, g₂, 0, 0] (twoOscAmpQuatW28 r₁ r₂ g₁ g₂ τ))‖ ^ 2)) τ
  gt_diss : g₂ < g₁ → ∀ τ : ℝ,
    -(‖loheRHS (twoOscAmpQuatW28 r₁ r₂ g₁ g₂ τ)
      (-diagDriveQuatW28 ![g₁, g₂, 0, 0] (twoOscAmpQuatW28 r₁ r₂ g₁ g₂ τ))‖ ^ 2) < 0
  gt_re_lim : g₂ < g₁ → Tendsto (fun τ : ℝ => (twoOscAmpQuatW28 r₁ r₂ g₁ g₂ τ).re) atTop (nhds 1)
  gt_im_lim : g₂ < g₁ → Tendsto (fun τ : ℝ => (twoOscAmpQuatW28 r₁ r₂ g₁ g₂ τ).imI) atTop (nhds 0)
  lt_diss : g₁ < g₂ → ∀ τ : ℝ,
    -(‖loheRHS (twoOscAmpQuatW28 r₁ r₂ g₁ g₂ τ)
      (-diagDriveQuatW28 ![g₁, g₂, 0, 0] (twoOscAmpQuatW28 r₁ r₂ g₁ g₂ τ))‖ ^ 2) < 0
  lt_re_lim : g₁ < g₂ → Tendsto (fun τ : ℝ => (twoOscAmpQuatW28 r₁ r₂ g₁ g₂ τ).re) atTop (nhds 0)
  lt_im_lim : g₁ < g₂ → Tendsto (fun τ : ℝ => (twoOscAmpQuatW28 r₁ r₂ g₁ g₂ τ).imI) atTop (nhds 1)

private lemma twoOsc_core_w28 {r₁ r₂ : ℝ} (hr₁ : 0 < r₁) (hr₂ : 0 < r₂) (g₁ g₂ : ℝ) :
    TwoOscPackW28 r₁ r₂ g₁ g₂ := by
  obtain ⟨⟨_, _, ⟨h2osc, _⟩⟩, _, _⟩ :=
    UnifiedOrganIntegrationAndGroundingLaws.autonomous_freeroll_thought_threeway_agency_and_detached_world_viability.{0, 0, 0, 0, 0, 0, 0, 0, 0, 0}
  obtain ⟨hnorm, hode, henergy, hgt, hlt⟩ := h2osc r₁ r₂ g₁ g₂ hr₁ hr₂
  exact ⟨hnorm, hode, henergy,
    fun h => (hgt h).1, fun h => (hgt h).2.2.1, fun h => (hgt h).2.2.2,
    fun h => (hlt h).1, fun h => (hlt h).2.2.1, fun h => (hlt h).2.2.2⟩

/-- Explicit constructor for a 2D Euclidean vector in `EuclideanSpace ℝ (Fin 2)`. -/
def mkEuc2W28 (x y : ℝ) : EuclideanSpace ℝ (Fin 2) :=
  (EuclideanSpace.equiv (Fin 2) ℝ).symm ![x, y]

lemma inner_mkEuc2W28 (x₁ y₁ x₂ y₂ : ℝ) :
    inner ℝ (mkEuc2W28 x₁ y₁) (mkEuc2W28 x₂ y₂) = x₁ * x₂ + y₁ * y₂ := by
  rw [PiLp.inner_apply, Fin.sum_univ_two]
  simp [mkEuc2W28, mul_comm]

lemma norm_sq_mkEuc2W28 (x y : ℝ) :
    ‖mkEuc2W28 x y‖ ^ 2 = x ^ 2 + y ^ 2 := by
  rw [← real_inner_self_eq_norm_sq, inner_mkEuc2W28]
  ring

lemma norm_mkEuc2W28_eq_one {x y : ℝ} (h : x ^ 2 + y ^ 2 = 1) :
    ‖mkEuc2W28 x y‖ = 1 := by
  have hsq : ‖mkEuc2W28 x y‖ ^ 2 = 1 ^ 2 := by rw [norm_sq_mkEuc2W28, h]; norm_num
  nlinarith [norm_nonneg (mkEuc2W28 x y)]

lemma dotProduct_ofLp_eq_inner {D : ℕ} (x y : EuclideanSpace ℝ (Fin D)) :
    dotProduct x.ofLp y.ofLp = inner ℝ x y := by
  rw [PiLp.inner_apply]
  unfold dotProduct
  refine Finset.sum_congr rfl (fun a _ => ?_)
  simp [mul_comm]

/-- Matrix Frobenius inner product `⟨A, B⟩_F = ∑_{i,j} A_{ij} B_{ij}`. -/
def frobInnerW28 {α : Type*} [Fintype α] (A B : Matrix α α ℝ) : ℝ :=
  ∑ i : α, ∑ j : α, A i j * B i j

/-- Matrix squared Frobenius norm `‖A‖_F² = ⟨A, A⟩_F`. -/
def frobSqW28 {α : Type*} [Fintype α] (A : Matrix α α ℝ) : ℝ :=
  frobInnerW28 A A

/-- Rank-1 outer-product projector `|v⟩⟨v|` on `α`. -/
def rankOneMatW28 {α : Type*} (v : α → ℝ) : Matrix α α ℝ :=
  Matrix.of fun i j => v i * v j

lemma trace_mul_rankOneMatW28 {α : Type*} [Fintype α] [DecidableEq α]
    (M : Matrix α α ℝ) (v : α → ℝ) :
    Matrix.trace (M * rankOneMatW28 v) = dotProduct v (M.mulVec v) := by
  simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, rankOneMatW28, Matrix.of_apply,
    dotProduct, Matrix.mulVec, Finset.mul_sum]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  refine Finset.sum_congr rfl (fun j _ => ?_)
  ring

end SharedHelpersW28

/-! ============================================================================
    SECTION 1 — QUANTUM DENSITY-MATRIX BORN READOUT VS. VECTOR-EMA CANCELLATION
    ============================================================================ -/

section QuantumDensityBornVsVectorEMA

/-- Rank-1 Vector EMA mixture `v_ema = ∑ i, w_i • u_i`. -/
def vecEMAW28 {D k : ℕ} (w : Fin k → ℝ) (u : Fin k → EuclideanSpace ℝ (Fin D)) :
    EuclideanSpace ℝ (Fin D) :=
  ∑ i : Fin k, w i • u i

/-- Busch–Gleason density matrix `ρ = ∑ i, w_i |u_i⟩⟨u_i|` on `Fin D`. -/
def densityMatW28 {D k : ℕ} (w : Fin k → ℝ) (u : Fin k → EuclideanSpace ℝ (Fin D)) :
    Matrix (Fin D) (Fin D) ℝ :=
  Matrix.of fun a b => ∑ i : Fin k, w i * (u i).ofLp a * (u i).ofLp b

/-- Bilinear Born probability / alignment form `∑ i, w_i ⟨u_i, φ⟩²`. -/
def bornValW28 {D k : ℕ} (w : Fin k → ℝ) (u : Fin k → EuclideanSpace ℝ (Fin D))
    (φ : EuclideanSpace ℝ (Fin D)) : ℝ :=
  ∑ i : Fin k, w i * (inner ℝ (u i) φ) ^ 2

/-- `p`-copy symmetric tensor power vector `x^{⊗p} : (Fin p → Fin D) → ℝ`. -/
def tensorPowVecW28 {D : ℕ} (p : ℕ) (x : EuclideanSpace ℝ (Fin D)) : (Fin p → Fin D) → ℝ :=
  fun idx => ∏ r : Fin p, x.ofLp (idx r)

/-- `p`-copy tensor density operator `ρ^{(p)} = ∑ i, w_i |u_i^{⊗p}⟩⟨u_i^{⊗p}|` on `Fin p → Fin D`. -/
def tensorDensityMatW28 {D k : ℕ} (p : ℕ) (w : Fin k → ℝ)
    (u : Fin k → EuclideanSpace ℝ (Fin D)) :
    Matrix (Fin p → Fin D) (Fin p → Fin D) ℝ :=
  Matrix.of fun α β => ∑ i : Fin k, w i * tensorPowVecW28 p (u i) α * tensorPowVecW28 p (u i) β

/-- `p`-copy linear-trace tensor Born form `∑ i, w_i ⟨u_i, φ⟩^(2p)` (evaluates in `O(k·D)`). -/
def tensorBornValW28 {D k : ℕ} (p : ℕ) (w : Fin k → ℝ)
    (u : Fin k → EuclideanSpace ℝ (Fin D)) (φ : EuclideanSpace ℝ (Fin D)) : ℝ :=
  ∑ i : Fin k, w i * (inner ℝ (u i) φ) ^ (2 * p)

lemma tensorBornValW28_one {D k : ℕ} (w : Fin k → ℝ) (u : Fin k → EuclideanSpace ℝ (Fin D))
    (φ : EuclideanSpace ℝ (Fin D)) :
    tensorBornValW28 1 w u φ = bornValW28 w u φ := by
  simp [tensorBornValW28, bornValW28]

lemma densityMatW28_isHermitian {D k : ℕ} (w : Fin k → ℝ)
    (u : Fin k → EuclideanSpace ℝ (Fin D)) :
    (densityMatW28 w u).IsHermitian := by
  ext a b
  simp only [Matrix.conjTranspose_apply, star_trivial, densityMatW28, Matrix.of_apply]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  ring

lemma densityMatW28_quadForm_eq_sum {D k : ℕ} (w : Fin k → ℝ)
    (u : Fin k → EuclideanSpace ℝ (Fin D)) (x : Fin D → ℝ) :
    dotProduct x ((densityMatW28 w u).mulVec x) =
      ∑ i : Fin k, w i * (dotProduct (u i).ofLp x) ^ 2 := by
  simp only [dotProduct, Matrix.mulVec, densityMatW28, Matrix.of_apply]
  have h1 :
      ∑ a : Fin D, x a * ∑ b : Fin D, (∑ i : Fin k, w i * (u i).ofLp a * (u i).ofLp b) * x b =
        ∑ a : Fin D, ∑ b : Fin D, ∑ i : Fin k,
          w i * ((u i).ofLp a * x a) * ((u i).ofLp b * x b) := by
    refine Finset.sum_congr rfl (fun a _ => ?_)
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl (fun b _ => ?_)
    rw [Finset.sum_mul, Finset.mul_sum]
    refine Finset.sum_congr rfl (fun i _ => by ring)
  rw [h1]
  calc
    ∑ a : Fin D, ∑ b : Fin D, ∑ i : Fin k, w i * ((u i).ofLp a * x a) * ((u i).ofLp b * x b)
        = ∑ a : Fin D, ∑ i : Fin k, ∑ b : Fin D,
            w i * ((u i).ofLp a * x a) * ((u i).ofLp b * x b) := by
          refine Finset.sum_congr rfl (fun a _ => Finset.sum_comm)
    _ = ∑ i : Fin k, ∑ a : Fin D, ∑ b : Fin D,
            w i * ((u i).ofLp a * x a) * ((u i).ofLp b * x b) := Finset.sum_comm
    _ = ∑ i : Fin k, w i * (∑ a : Fin D, (u i).ofLp a * x a) ^ 2 := by
          refine Finset.sum_congr rfl (fun i _ => ?_)
          rw [sq, Finset.sum_mul, Finset.mul_sum]
          refine Finset.sum_congr rfl (fun a _ => ?_)
          rw [Finset.mul_sum, Finset.mul_sum]
          refine Finset.sum_congr rfl (fun b _ => by ring)

lemma bornValW28_eq_quadForm {D k : ℕ} (w : Fin k → ℝ)
    (u : Fin k → EuclideanSpace ℝ (Fin D)) (φ : EuclideanSpace ℝ (Fin D)) :
    bornValW28 w u φ = dotProduct φ.ofLp ((densityMatW28 w u).mulVec φ.ofLp) := by
  rw [densityMatW28_quadForm_eq_sum]
  unfold bornValW28
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [dotProduct_ofLp_eq_inner]

lemma bornValW28_eq_trace_rankOne {D k : ℕ} (w : Fin k → ℝ)
    (u : Fin k → EuclideanSpace ℝ (Fin D)) (φ : EuclideanSpace ℝ (Fin D)) :
    bornValW28 w u φ = Matrix.trace (densityMatW28 w u * rankOneMatW28 φ.ofLp) := by
  rw [trace_mul_rankOneMatW28, ← bornValW28_eq_quadForm]

lemma densityMatW28_posSemidef {D k : ℕ} {w : Fin k → ℝ} (hw : ∀ i, 0 ≤ w i)
    (u : Fin k → EuclideanSpace ℝ (Fin D)) :
    (densityMatW28 w u).PosSemidef := by
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg (densityMatW28_isHermitian w u) fun x => ?_
  simp only [star_trivial]
  rw [densityMatW28_quadForm_eq_sum]
  exact Finset.sum_nonneg (fun i _ => mul_nonneg (hw i) (sq_nonneg _))

lemma densityMatW28_trace {D k : ℕ} (w : Fin k → ℝ) (u : Fin k → EuclideanSpace ℝ (Fin D))
    (hu : ∀ i, ‖u i‖ = 1) :
    Matrix.trace (densityMatW28 w u) = ∑ i : Fin k, w i := by
  simp only [Matrix.trace, Matrix.diag_apply, densityMatW28, Matrix.of_apply]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  have hnorm : ∑ a : Fin D, (u i).ofLp a * (u i).ofLp a = 1 := by
    have h1 : dotProduct (u i).ofLp (u i).ofLp = inner ℝ (u i) (u i) :=
      dotProduct_ofLp_eq_inner (u i) (u i)
    rw [real_inner_self_eq_norm_sq, hu i] at h1
    simpa [dotProduct] using h1
  calc
    ∑ a : Fin D, w i * (u i).ofLp a * (u i).ofLp a
        = w i * ∑ a : Fin D, (u i).ofLp a * (u i).ofLp a := by
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl (fun a _ => by ring)
    _ = w i := by rw [hnorm, mul_one]

lemma dotProduct_tensorPowVecW28 {D : ℕ} (p : ℕ) (x y : EuclideanSpace ℝ (Fin D)) :
    dotProduct (tensorPowVecW28 p x) (tensorPowVecW28 p y) = (inner ℝ x y) ^ p := by
  unfold dotProduct tensorPowVecW28
  have hmul :
      ∑ idx : Fin p → Fin D, (∏ r : Fin p, x.ofLp (idx r)) * (∏ r : Fin p, y.ofLp (idx r)) =
        ∑ idx : Fin p → Fin D, ∏ r : Fin p, (x.ofLp (idx r) * y.ofLp (idx r)) := by
    refine Finset.sum_congr rfl (fun idx _ => (Finset.prod_mul_distrib).symm)
  rw [hmul, ← Fintype.prod_sum (fun (_ : Fin p) (a : Fin D) => x.ofLp a * y.ofLp a)]
  have hinner : ∑ a : Fin D, x.ofLp a * y.ofLp a = inner ℝ x y := by
    simpa [dotProduct] using dotProduct_ofLp_eq_inner x y
  simp [hinner]

lemma tensorDensityMatW28_isHermitian {D k : ℕ} (p : ℕ) (w : Fin k → ℝ)
    (u : Fin k → EuclideanSpace ℝ (Fin D)) :
    (tensorDensityMatW28 p w u).IsHermitian := by
  ext α β
  simp only [Matrix.conjTranspose_apply, star_trivial, tensorDensityMatW28, Matrix.of_apply]
  refine Finset.sum_congr rfl (fun i _ => by ring)

lemma tensorDensityMatW28_quadForm_eq_sum {D k : ℕ} (p : ℕ) (w : Fin k → ℝ)
    (u : Fin k → EuclideanSpace ℝ (Fin D)) (x : (Fin p → Fin D) → ℝ) :
    dotProduct x ((tensorDensityMatW28 p w u).mulVec x) =
      ∑ i : Fin k, w i * (dotProduct (tensorPowVecW28 p (u i)) x) ^ 2 := by
  simp only [dotProduct, Matrix.mulVec, tensorDensityMatW28, Matrix.of_apply]
  have h1 :
      ∑ α : Fin p → Fin D, x α *
          ∑ β : Fin p → Fin D,
            (∑ i : Fin k, w i * tensorPowVecW28 p (u i) α * tensorPowVecW28 p (u i) β) * x β =
        ∑ α : Fin p → Fin D, ∑ β : Fin p → Fin D, ∑ i : Fin k,
          w i * (tensorPowVecW28 p (u i) α * x α) * (tensorPowVecW28 p (u i) β * x β) := by
    refine Finset.sum_congr rfl (fun α _ => ?_)
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl (fun β _ => ?_)
    rw [Finset.sum_mul, Finset.mul_sum]
    refine Finset.sum_congr rfl (fun i _ => by ring)
  rw [h1]
  calc
    ∑ α, ∑ β, ∑ i, w i * (tensorPowVecW28 p (u i) α * x α) * (tensorPowVecW28 p (u i) β * x β)
        = ∑ α, ∑ i, ∑ β,
            w i * (tensorPowVecW28 p (u i) α * x α) * (tensorPowVecW28 p (u i) β * x β) := by
          refine Finset.sum_congr rfl (fun α _ => Finset.sum_comm)
    _ = ∑ i, ∑ α, ∑ β,
            w i * (tensorPowVecW28 p (u i) α * x α) * (tensorPowVecW28 p (u i) β * x β) :=
          Finset.sum_comm
    _ = ∑ i, w i * (∑ α, tensorPowVecW28 p (u i) α * x α) ^ 2 := by
          refine Finset.sum_congr rfl (fun i _ => ?_)
          rw [sq, Finset.sum_mul, Finset.mul_sum]
          refine Finset.sum_congr rfl (fun α _ => ?_)
          rw [Finset.mul_sum, Finset.mul_sum]
          refine Finset.sum_congr rfl (fun β _ => by ring)

lemma tensorBornValW28_eq_quadForm {D k : ℕ} (p : ℕ) (w : Fin k → ℝ)
    (u : Fin k → EuclideanSpace ℝ (Fin D)) (φ : EuclideanSpace ℝ (Fin D)) :
    tensorBornValW28 p w u φ =
      dotProduct (tensorPowVecW28 p φ) ((tensorDensityMatW28 p w u).mulVec (tensorPowVecW28 p φ)) := by
  rw [tensorDensityMatW28_quadForm_eq_sum]
  unfold tensorBornValW28
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [dotProduct_tensorPowVecW28, ← pow_mul, mul_comm p 2]

lemma tensorBornValW28_eq_trace_rankOne {D k : ℕ} (p : ℕ) (w : Fin k → ℝ)
    (u : Fin k → EuclideanSpace ℝ (Fin D)) (φ : EuclideanSpace ℝ (Fin D)) :
    tensorBornValW28 p w u φ =
      Matrix.trace (tensorDensityMatW28 p w u * rankOneMatW28 (tensorPowVecW28 p φ)) := by
  rw [trace_mul_rankOneMatW28, ← tensorBornValW28_eq_quadForm]

lemma tensorDensityMatW28_posSemidef {D k : ℕ} (p : ℕ) {w : Fin k → ℝ} (hw : ∀ i, 0 ≤ w i)
    (u : Fin k → EuclideanSpace ℝ (Fin D)) :
    (tensorDensityMatW28 p w u).PosSemidef := by
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg
    (tensorDensityMatW28_isHermitian p w u) fun x => ?_
  simp only [star_trivial]
  rw [tensorDensityMatW28_quadForm_eq_sum]
  exact Finset.sum_nonneg (fun i _ => mul_nonneg (hw i) (sq_nonneg _))

lemma tensorDensityMatW28_trace {D k : ℕ} (p : ℕ) (w : Fin k → ℝ)
    (u : Fin k → EuclideanSpace ℝ (Fin D)) (hu : ∀ i, ‖u i‖ = 1) :
    Matrix.trace (tensorDensityMatW28 p w u) = ∑ i : Fin k, w i := by
  simp only [Matrix.trace, Matrix.diag_apply, tensorDensityMatW28, Matrix.of_apply]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  have hdot : dotProduct (tensorPowVecW28 p (u i)) (tensorPowVecW28 p (u i)) = 1 := by
    rw [dotProduct_tensorPowVecW28, real_inner_self_eq_norm_sq, hu i]
    norm_num
  calc
    ∑ α : Fin p → Fin D, w i * tensorPowVecW28 p (u i) α * tensorPowVecW28 p (u i) α
        = w i * dotProduct (tensorPowVecW28 p (u i)) (tensorPowVecW28 p (u i)) := by
          unfold dotProduct
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl (fun α _ => by ring)
    _ = w i := by rw [hdot, mul_one]

lemma tensorBornValW28_nonneg {D k : ℕ} (p : ℕ) {w : Fin k → ℝ} (hw : ∀ i, 0 ≤ w i)
    (u : Fin k → EuclideanSpace ℝ (Fin D)) (φ : EuclideanSpace ℝ (Fin D)) :
    0 ≤ tensorBornValW28 p w u φ := by
  unfold tensorBornValW28
  refine Finset.sum_nonneg (fun i _ => ?_)
  exact mul_nonneg (hw i) ((even_two_mul p).pow_nonneg _)

lemma tensorBornValW28_isometry {D k : ℕ}
    (Q : EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D))
    (p : ℕ) (w : Fin k → ℝ) (u : Fin k → EuclideanSpace ℝ (Fin D))
    (φ : EuclideanSpace ℝ (Fin D)) :
    tensorBornValW28 p w (fun i => Q (u i)) (Q φ) = tensorBornValW28 p w u φ := by
  unfold tensorBornValW28
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [Q.inner_map_map]

lemma bornValW28_isometry {D k : ℕ}
    (Q : EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D))
    (w : Fin k → ℝ) (u : Fin k → EuclideanSpace ℝ (Fin D))
    (φ : EuclideanSpace ℝ (Fin D)) :
    bornValW28 w (fun i => Q (u i)) (Q φ) = bornValW28 w u φ := by
  simpa [tensorBornValW28_one] using tensorBornValW28_isometry Q 1 w u φ

lemma densityMatW28_trace_sq_eq_frobSq {D k : ℕ} (w : Fin k → ℝ)
    (u : Fin k → EuclideanSpace ℝ (Fin D)) :
    Matrix.trace (densityMatW28 w u * densityMatW28 w u) = frobSqW28 (densityMatW28 w u) := by
  unfold frobSqW28 frobInnerW28
  simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply]
  refine Finset.sum_congr rfl (fun a _ => Finset.sum_congr rfl (fun b _ => ?_))
  have hsym : densityMatW28 w u b a = densityMatW28 w u a b := by
    simp only [densityMatW28, Matrix.of_apply]
    refine Finset.sum_congr rfl (fun i _ => by ring)
  rw [hsym]

lemma frobSq_densityMatW28 {D k : ℕ} (w : Fin k → ℝ) (u : Fin k → EuclideanSpace ℝ (Fin D)) :
    frobSqW28 (densityMatW28 w u) =
      ∑ i : Fin k, ∑ j : Fin k, w i * w j * (inner ℝ (u i) (u j)) ^ 2 := by
  unfold frobSqW28 frobInnerW28
  simp only [densityMatW28, Matrix.of_apply]
  have hexp :
      ∑ a : Fin D, ∑ b : Fin D,
          (∑ i : Fin k, w i * (u i).ofLp a * (u i).ofLp b) *
          (∑ j : Fin k, w j * (u j).ofLp a * (u j).ofLp b) =
        ∑ a : Fin D, ∑ b : Fin D, ∑ i : Fin k, ∑ j : Fin k,
          w i * w j * ((u i).ofLp a * (u j).ofLp a) * ((u i).ofLp b * (u j).ofLp b) := by
    refine Finset.sum_congr rfl (fun a _ => Finset.sum_congr rfl (fun b _ => ?_))
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl (fun j _ => by ring)
  rw [hexp]
  calc
    ∑ a : Fin D, ∑ b : Fin D, ∑ i : Fin k, ∑ j : Fin k,
        w i * w j * ((u i).ofLp a * (u j).ofLp a) * ((u i).ofLp b * (u j).ofLp b)
        = ∑ a : Fin D, ∑ i : Fin k, ∑ b : Fin D, ∑ j : Fin k,
            w i * w j * ((u i).ofLp a * (u j).ofLp a) * ((u i).ofLp b * (u j).ofLp b) := by
          refine Finset.sum_congr rfl (fun a _ => Finset.sum_comm)
    _ = ∑ i : Fin k, ∑ a : Fin D, ∑ b : Fin D, ∑ j : Fin k,
            w i * w j * ((u i).ofLp a * (u j).ofLp a) * ((u i).ofLp b * (u j).ofLp b) :=
          Finset.sum_comm
    _ = ∑ i : Fin k, ∑ a : Fin D, ∑ j : Fin k, ∑ b : Fin D,
            w i * w j * ((u i).ofLp a * (u j).ofLp a) * ((u i).ofLp b * (u j).ofLp b) := by
          refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun a _ => Finset.sum_comm))
    _ = ∑ i : Fin k, ∑ j : Fin k, ∑ a : Fin D, ∑ b : Fin D,
            w i * w j * ((u i).ofLp a * (u j).ofLp a) * ((u i).ofLp b * (u j).ofLp b) := by
          refine Finset.sum_congr rfl (fun i _ => Finset.sum_comm)
    _ = ∑ i : Fin k, ∑ j : Fin k, w i * w j * (inner ℝ (u i) (u j)) ^ 2 := by
          refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => ?_))
          rw [← dotProduct_ofLp_eq_inner (u i) (u j)]
          unfold dotProduct
          rw [sq, Finset.sum_mul, Finset.mul_sum]
          refine Finset.sum_congr rfl (fun a _ => ?_)
          rw [Finset.mul_sum, Finset.mul_sum]
          refine Finset.sum_congr rfl (fun b _ => by ring)

lemma frobSq_densityMatW28_orth {D k : ℕ} (w : Fin k → ℝ)
    (u : Fin k → EuclideanSpace ℝ (Fin D))
    (hu : ∀ i, ‖u i‖ = 1) (horth : ∀ i j, i ≠ j → inner ℝ (u i) (u j) = 0) :
    frobSqW28 (densityMatW28 w u) = ∑ i : Fin k, (w i) ^ 2 := by
  rw [frobSq_densityMatW28]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [Finset.sum_eq_single i]
  · rw [real_inner_self_eq_norm_sq, hu i]; ring
  · intro j _ hji
    rw [horth i j hji.symm]; ring
  · intro hi; exact False.elim (hi (Finset.mem_univ i))

lemma bornValW28_orth_recovery {D k : ℕ} (w : Fin k → ℝ)
    (u : Fin k → EuclideanSpace ℝ (Fin D))
    (hu : ∀ i, ‖u i‖ = 1) (horth : ∀ i j, i ≠ j → inner ℝ (u i) (u j) = 0) (j : Fin k) :
    bornValW28 w u (u j) = w j := by
  unfold bornValW28
  rw [Finset.sum_eq_single j]
  · rw [real_inner_self_eq_norm_sq, hu j]; ring
  · intro i _ hij
    rw [horth i j hij]; ring
  · intro hj; exact False.elim (hj (Finset.mem_univ j))

lemma antipodal_collapse_vs_born {D : ℕ} (u₀ u_riv : EuclideanSpace ℝ (Fin D))
    (hu₀ : ‖u₀‖ = 1) (horth : inner ℝ u₀ u_riv = 0) :
    let w : Fin 2 → ℝ := fun _ => (1 / 2 : ℝ)
    let u : Fin 2 → EuclideanSpace ℝ (Fin D) := ![u₀, -u₀]
    vecEMAW28 w u = 0 ∧
    inner ℝ (vecEMAW28 w u) u₀ = 0 ∧
    inner ℝ (vecEMAW28 w u) u_riv = 0 ∧
    bornValW28 w u u₀ = 1 ∧
    bornValW28 w u u_riv = 0 := by
  dsimp only
  have hv : vecEMAW28 (fun _ : Fin 2 => (1 / 2 : ℝ)) ![u₀, -u₀] = 0 := by
    unfold vecEMAW28
    rw [Fin.sum_univ_two]
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, smul_neg, add_neg_cancel]
  have h1 : inner ℝ u₀ u₀ = 1 := by rw [real_inner_self_eq_norm_sq, hu₀]; norm_num
  have hbt : bornValW28 (fun _ : Fin 2 => (1 / 2 : ℝ)) ![u₀, -u₀] u₀ = 1 := by
    unfold bornValW28
    rw [Fin.sum_univ_two]
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, inner_neg_left, h1]
    norm_num
  have hbr : bornValW28 (fun _ : Fin 2 => (1 / 2 : ℝ)) ![u₀, -u₀] u_riv = 0 := by
    unfold bornValW28
    rw [Fin.sum_univ_two]
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, inner_neg_left, horth]
    norm_num
  exact ⟨hv, by rw [hv, inner_zero_left], by rw [hv, inner_zero_left], hbt, hbr⟩

/-- Concrete `D = 2` witnesses for Theorem 1(c): orthonormal basis & antipodal pair with uniform weights. -/
def wHalfWitW28 : Fin 2 → ℝ := fun _ => (1 / 2 : ℝ)
def uOrthWitW28 : Fin 2 → EuclideanSpace ℝ (Fin 2) := ![mkEuc2W28 1 0, mkEuc2W28 0 1]
def uAntiWitW28 : Fin 2 → EuclideanSpace ℝ (Fin 2) := ![mkEuc2W28 1 0, -mkEuc2W28 1 0]

/-- **Headline Theorem 1 (Wave 28 — Quantum Density-Matrix Born Readout vs. Vector-EMA Cancellation & Rényi-2 Rank, `.rooted`).** -/
theorem density_matrix_born_vs_vector_ema_cancellation_and_renyi_rank :
    -- (a) Exact PosSemidef, unit trace, quadratic/trace Born equivalence & linear-trace p-copy tensor
    --     Born extension with exact O(D) invariance
    (∀ (D k p : ℕ) (Q : EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D))
      (w : Fin k → ℝ) (u : Fin k → EuclideanSpace ℝ (Fin D)) (φ : EuclideanSpace ℝ (Fin D)),
      (∀ i, 0 < w i) → (∑ i : Fin k, w i = 1) → (∀ i, ‖u i‖ = 1) →
      (densityMatW28 w u).PosSemidef ∧
      Matrix.trace (densityMatW28 w u) = 1 ∧
      0 ≤ bornValW28 w u φ ∧
      bornValW28 w u φ = dotProduct φ.ofLp ((densityMatW28 w u).mulVec φ.ofLp) ∧
      bornValW28 w u φ = Matrix.trace (densityMatW28 w u * rankOneMatW28 φ.ofLp) ∧
      (tensorDensityMatW28 p w u).PosSemidef ∧
      Matrix.trace (tensorDensityMatW28 p w u) = 1 ∧
      0 ≤ tensorBornValW28 p w u φ ∧
      tensorBornValW28 p w u φ =
        dotProduct (tensorPowVecW28 p φ) ((tensorDensityMatW28 p w u).mulVec (tensorPowVecW28 p φ)) ∧
      tensorBornValW28 p w u φ =
        Matrix.trace (tensorDensityMatW28 p w u * rankOneMatW28 (tensorPowVecW28 p φ)) ∧
      bornValW28 w (fun i => Q (u i)) (Q φ) = bornValW28 w u φ ∧
      tensorBornValW28 p w (fun i => Q (u i)) (Q φ) = tensorBornValW28 p w u φ) ∧
    -- (b) Pairwise-orthogonal exact Renyi-2 purity, uniform effective rank k, Born recovery
    --     vs. antipodal Vector-EMA destructive cancellation
    (∀ (D k : ℕ) (w : Fin k → ℝ) (u : Fin k → EuclideanSpace ℝ (Fin D)),
      (∀ i, ‖u i‖ = 1) → (∀ i j, i ≠ j → inner ℝ (u i) (u j) = 0) →
      Matrix.trace (densityMatW28 w u * densityMatW28 w u) = ∑ i : Fin k, (w i) ^ 2 ∧
      frobSqW28 (densityMatW28 w u) = ∑ i : Fin k, (w i) ^ 2 ∧
      (∀ j : Fin k, bornValW28 w u (u j) = w j) ∧
      (0 < k →
        let ρ_unif := densityMatW28 (fun _ : Fin k => (1 / (k : ℝ))) u
        frobSqW28 ρ_unif = 1 / (k : ℝ) ∧
        1 / Matrix.trace (ρ_unif * ρ_unif) = (k : ℝ))) ∧
    (∀ (D : ℕ) (u₀ u_riv : EuclideanSpace ℝ (Fin D)),
      ‖u₀‖ = 1 → inner ℝ u₀ u_riv = 0 →
      let w : Fin 2 → ℝ := fun _ => (1 / 2 : ℝ)
      let u : Fin 2 → EuclideanSpace ℝ (Fin D) := ![u₀, -u₀]
      vecEMAW28 w u = 0 ∧
      inner ℝ (vecEMAW28 w u) u₀ = 0 ∧
      bornValW28 w u u₀ = 1 ∧
      bornValW28 w u u_riv = 0) ∧
    -- (c) Upstream Spine loheRHS coupling (O(D)-invariant Born win re -> 1 vs. antipodal EMA freeze)
    --     + concrete D = 2 orthogonal & antipodal witnesses
    (∀ (D : ℕ) (Q : EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D))
      (u₀ u_riv : EuclideanSpace ℝ (Fin D)) (r₁ r₂ : ℝ),
      ‖u₀‖ = 1 → inner ℝ u₀ u_riv = 0 → 0 < r₁ → 0 < r₂ →
      let w : Fin 2 → ℝ := fun _ => (1 / 2 : ℝ)
      let u : Fin 2 → EuclideanSpace ℝ (Fin D) := ![u₀, -u₀]
      let g_b1 := bornValW28 w u u₀
      let g_b2 := bornValW28 w u u_riv
      let g_e1 := inner ℝ (vecEMAW28 w u) u₀
      let g_e2 := inner ℝ (vecEMAW28 w u) u_riv
      -- Exact O(D) invariance of Born loheRHS trajectory
      (∀ τ : ℝ, twoOscAmpQuatW28 r₁ r₂
          (bornValW28 w (fun i => Q (u i)) (Q u₀))
          (bornValW28 w (fun i => Q (u i)) (Q u_riv)) τ =
        twoOscAmpQuatW28 r₁ r₂ g_b1 g_b2 τ) ∧
      -- Born strictly wins target (re -> 1)
      (∀ τ : ℝ, HasDerivAt (twoOscAmpQuatW28 r₁ r₂ g_b1 g_b2)
        (loheRHS (twoOscAmpQuatW28 r₁ r₂ g_b1 g_b2 τ)
          (-diagDriveQuatW28 ![g_b1, g_b2, 0, 0] (twoOscAmpQuatW28 r₁ r₂ g_b1 g_b2 τ))) τ) ∧
      (∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergyW28 g_b1 g_b2 (twoOscAmpQuatW28 r₁ r₂ g_b1 g_b2 t))
        (-(‖loheRHS (twoOscAmpQuatW28 r₁ r₂ g_b1 g_b2 τ)
          (-diagDriveQuatW28 ![g_b1, g_b2, 0, 0] (twoOscAmpQuatW28 r₁ r₂ g_b1 g_b2 τ))‖ ^ 2)) τ) ∧
      (∀ τ : ℝ, -(‖loheRHS (twoOscAmpQuatW28 r₁ r₂ g_b1 g_b2 τ)
        (-diagDriveQuatW28 ![g_b1, g_b2, 0, 0] (twoOscAmpQuatW28 r₁ r₂ g_b1 g_b2 τ))‖ ^ 2) < 0) ∧
      Tendsto (fun τ : ℝ => (twoOscAmpQuatW28 r₁ r₂ g_b1 g_b2 τ).re) atTop (nhds 1) ∧
      -- Antipodal Vector EMA freezes loheRHS = 0 identically
      (∀ τ : ℝ, loheRHS (twoOscAmpQuatW28 r₁ r₂ g_e1 g_e2 τ)
        (-diagDriveQuatW28 ![g_e1, g_e2, 0, 0] (twoOscAmpQuatW28 r₁ r₂ g_e1 g_e2 τ)) = 0)) ∧
    -- Concrete D = 2 witnesses
    (Matrix.trace (densityMatW28 wHalfWitW28 uOrthWitW28) = 1 ∧
      frobSqW28 (densityMatW28 wHalfWitW28 uOrthWitW28) = (1 / 2 : ℝ) ∧
      1 / Matrix.trace (densityMatW28 wHalfWitW28 uOrthWitW28 * densityMatW28 wHalfWitW28 uOrthWitW28) = 2 ∧
      vecEMAW28 wHalfWitW28 uAntiWitW28 = 0 ∧
      bornValW28 wHalfWitW28 uAntiWitW28 (mkEuc2W28 1 0) = 1 ∧
      bornValW28 wHalfWitW28 uAntiWitW28 (mkEuc2W28 0 1) = 0) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro D k p Q w u φ hw hsum hu
    have hw_nn : ∀ i, 0 ≤ w i := fun i => (hw i).le
    refine ⟨densityMatW28_posSemidef hw_nn u, ?_, ?_,
      bornValW28_eq_quadForm w u φ, bornValW28_eq_trace_rankOne w u φ,
      tensorDensityMatW28_posSemidef p hw_nn u, ?_,
      tensorBornValW28_nonneg p hw_nn u φ,
      tensorBornValW28_eq_quadForm p w u φ, tensorBornValW28_eq_trace_rankOne p w u φ,
      bornValW28_isometry Q w u φ, tensorBornValW28_isometry Q p w u φ⟩
    · rw [densityMatW28_trace w u hu, hsum]
    · simpa [tensorBornValW28_one] using tensorBornValW28_nonneg 1 hw_nn u φ
    · rw [tensorDensityMatW28_trace p w u hu, hsum]
  · intro D k w u hu horth
    have hfrob := frobSq_densityMatW28_orth w u hu horth
    have htrsq : Matrix.trace (densityMatW28 w u * densityMatW28 w u) = ∑ i : Fin k, (w i) ^ 2 := by
      rw [densityMatW28_trace_sq_eq_frobSq, hfrob]
    refine ⟨htrsq, hfrob, bornValW28_orth_recovery w u hu horth, ?_⟩
    intro hk
    dsimp only
    have hk_ne : (k : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hk)
    have hunif_frob : frobSqW28 (densityMatW28 (fun _ : Fin k => (1 / (k : ℝ))) u) = 1 / (k : ℝ) := by
      rw [frobSq_densityMatW28_orth _ u hu horth, Finset.sum_const, Finset.card_univ,
        Fintype.card_fin, nsmul_eq_mul]
      field_simp [hk_ne]
    refine ⟨hunif_frob, ?_⟩
    rw [densityMatW28_trace_sq_eq_frobSq, hunif_frob, one_div_one_div]
  · intro D u₀ u_riv hu₀ horth
    obtain ⟨h1, h2, _, h4, h5⟩ := antipodal_collapse_vs_born u₀ u_riv hu₀ horth
    exact ⟨h1, h2, h4, h5⟩
  · intro D Q u₀ u_riv r₁ r₂ hu₀ horth hr₁ hr₂
    dsimp only
    obtain ⟨_, he1, he2, hb1, hb2⟩ := antipodal_collapse_vs_born u₀ u_riv hu₀ horth
    have hgt : bornValW28 (fun _ : Fin 2 => (1 / 2 : ℝ)) ![u₀, -u₀] u_riv <
        bornValW28 (fun _ : Fin 2 => (1 / 2 : ℝ)) ![u₀, -u₀] u₀ := by
      rw [hb1, hb2]; norm_num
    have hpack := twoOsc_core_w28 hr₁ hr₂
      (bornValW28 (fun _ : Fin 2 => (1 / 2 : ℝ)) ![u₀, -u₀] u₀)
      (bornValW28 (fun _ : Fin 2 => (1 / 2 : ℝ)) ![u₀, -u₀] u_riv)
    have hfreeze := FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.twoOsc_tie_freeze
      hr₁ hr₂ (0 : ℝ)
    refine ⟨fun τ => ?_, hpack.ode, hpack.energy_deriv, hpack.gt_diss hgt,
      hpack.gt_re_lim hgt, fun τ => ?_⟩
    · rw [bornValW28_isometry Q _ _ u₀, bornValW28_isometry Q _ _ u_riv]
    · rw [he1, he2]
      exact hfreeze.2.1 τ
  · have hu_orth : ∀ i : Fin 2, ‖uOrthWitW28 i‖ = 1 := by
      intro i; fin_cases i
      · exact norm_mkEuc2W28_eq_one (by norm_num)
      · exact norm_mkEuc2W28_eq_one (by norm_num)
    have horth_basis : ∀ i j : Fin 2, i ≠ j → inner ℝ (uOrthWitW28 i) (uOrthWitW28 j) = 0 := by
      intro i j hij
      fin_cases i <;> fin_cases j
      · exact False.elim (hij rfl)
      · change inner ℝ (mkEuc2W28 1 0) (mkEuc2W28 0 1) = 0; rw [inner_mkEuc2W28]; norm_num
      · change inner ℝ (mkEuc2W28 0 1) (mkEuc2W28 1 0) = 0; rw [inner_mkEuc2W28]; norm_num
      · exact False.elim (hij rfl)
    have htr1 : Matrix.trace (densityMatW28 wHalfWitW28 uOrthWitW28) = 1 := by
      rw [densityMatW28_trace wHalfWitW28 uOrthWitW28 hu_orth, Fin.sum_univ_two]
      norm_num [wHalfWitW28]
    have hfrob_half : frobSqW28 (densityMatW28 wHalfWitW28 uOrthWitW28) = (1 / 2 : ℝ) := by
      rw [frobSq_densityMatW28_orth wHalfWitW28 uOrthWitW28 hu_orth horth_basis, Fin.sum_univ_two]
      norm_num [wHalfWitW28]
    have hrank2 :
        1 / Matrix.trace (densityMatW28 wHalfWitW28 uOrthWitW28 *
          densityMatW28 wHalfWitW28 uOrthWitW28) = 2 := by
      rw [densityMatW28_trace_sq_eq_frobSq, hfrob_half]; norm_num
    obtain ⟨hv0, _, _, hb1, hb0⟩ := antipodal_collapse_vs_born (mkEuc2W28 1 0) (mkEuc2W28 0 1)
      (norm_mkEuc2W28_eq_one (by norm_num)) (by rw [inner_mkEuc2W28]; norm_num)
    exact ⟨htr1, hfrob_half, hrank2, hv0, hb1, hb0⟩

end QuantumDensityBornVsVectorEMA

/-! ============================================================================
    SECTION 2 — TARGET-SIDE SCHUR INTERSECTION GATE & ENTANGLED RANK LIFT
    ============================================================================ -/

section TargetSchurIntersectionAndRankLift

/-- Additive two-lag score `s₁ v + s₂ v`. -/
def addScoreW28 {V : ℕ} (s₁ s₂ : Fin V → ℝ) (v : Fin V) : ℝ :=
  s₁ v + s₂ v

/-- Target-side Schur / Hadamard intersection gate `s₁ v * s₂ v`. -/
def schurGateW28 {V : ℕ} (s₁ s₂ : Fin V → ℝ) (v : Fin V) : ℝ :=
  s₁ v * s₂ v

/-- Nonnegative inner-product score field `max 0 ⟨u, w v⟩`. -/
def nonnegInnerFieldW28 {D V : ℕ} (u : EuclideanSpace ℝ (Fin D))
    (w : Fin V → EuclideanSpace ℝ (Fin D)) (v : Fin V) : ℝ :=
  max 0 (inner ℝ u (w v))

/-- Entrywise Hadamard / Schur product `A ⊙ B` of square matrices. -/
def hadamardProdW28 {n : ℕ} (A B : Matrix (Fin n) (Fin n) ℝ) : Matrix (Fin n) (Fin n) ℝ :=
  Matrix.of fun i j => A i j * B i j

lemma nonnegInnerFieldW28_nonneg {D V : ℕ} (u : EuclideanSpace ℝ (Fin D))
    (w : Fin V → EuclideanSpace ℝ (Fin D)) (v : Fin V) :
    0 ≤ nonnegInnerFieldW28 u w v :=
  le_max_left 0 _

lemma nonnegInnerFieldW28_isometry {D V : ℕ}
    (Q : EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D))
    (u : EuclideanSpace ℝ (Fin D)) (w : Fin V → EuclideanSpace ℝ (Fin D)) (v : Fin V) :
    nonnegInnerFieldW28 (Q u) (fun j => Q (w j)) v = nonnegInnerFieldW28 u w v := by
  simp [nonnegInnerFieldW28, Q.inner_map_map]

lemma schurGateW28_annihilates {V : ℕ} (s₁ s₂ : Fin V → ℝ) {v_d : Fin V}
    (h0 : s₁ v_d = 0 ∨ s₂ v_d = 0) :
    schurGateW28 s₁ s₂ v_d = 0 := by
  unfold schurGateW28
  rcases h0 with h | h <;> simp [h]

lemma schurGateW28_pos {V : ℕ} (s₁ s₂ : Fin V → ℝ) {v_t : Fin V}
    (h₁ : 0 < s₁ v_t) (h₂ : 0 < s₂ v_t) :
    0 < schurGateW28 s₁ s₂ v_t :=
  mul_pos h₁ h₂

/-- Schur Product Theorem for finite nonnegative outer-product sums: the Hadamard product
`densityMatW28 w₁ u₁ ⊙ densityMatW28 w₂ u₂` is `PosSemidef`. -/
lemma hadamardProd_densityMat_posSemidef {D k₁ k₂ : ℕ}
    {w₁ : Fin k₁ → ℝ} {w₂ : Fin k₂ → ℝ} (hw₁ : ∀ i, 0 ≤ w₁ i) (hw₂ : ∀ j, 0 ≤ w₂ j)
    (u₁ : Fin k₁ → EuclideanSpace ℝ (Fin D)) (u₂ : Fin k₂ → EuclideanSpace ℝ (Fin D)) :
    (hadamardProdW28 (densityMatW28 w₁ u₁) (densityMatW28 w₂ u₂)).PosSemidef := by
  have hherm : (hadamardProdW28 (densityMatW28 w₁ u₁) (densityMatW28 w₂ u₂)).IsHermitian := by
    ext a b
    simp only [Matrix.conjTranspose_apply, star_trivial, hadamardProdW28, densityMatW28,
      Matrix.of_apply]
    have h1 : ∑ i : Fin k₁, w₁ i * (u₁ i).ofLp b * (u₁ i).ofLp a =
        ∑ i : Fin k₁, w₁ i * (u₁ i).ofLp a * (u₁ i).ofLp b :=
      Finset.sum_congr rfl (fun i _ => by ring)
    have h2 : ∑ j : Fin k₂, w₂ j * (u₂ j).ofLp b * (u₂ j).ofLp a =
        ∑ j : Fin k₂, w₂ j * (u₂ j).ofLp a * (u₂ j).ofLp b :=
      Finset.sum_congr rfl (fun j _ => by ring)
    rw [h1, h2]
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hherm fun x => ?_
  simp only [star_trivial]
  have hquad :
      dotProduct x ((hadamardProdW28 (densityMatW28 w₁ u₁) (densityMatW28 w₂ u₂)).mulVec x) =
        ∑ i : Fin k₁, ∑ j : Fin k₂,
          w₁ i * w₂ j * (∑ a : Fin D, x a * (u₁ i).ofLp a * (u₂ j).ofLp a) ^ 2 := by
    simp only [dotProduct, Matrix.mulVec, hadamardProdW28, densityMatW28, Matrix.of_apply]
    have hstep :
        ∑ a : Fin D, x a *
            ∑ b : Fin D,
              ((∑ i : Fin k₁, w₁ i * (u₁ i).ofLp a * (u₁ i).ofLp b) *
               (∑ j : Fin k₂, w₂ j * (u₂ j).ofLp a * (u₂ j).ofLp b)) * x b =
          ∑ a : Fin D, ∑ b : Fin D, ∑ i : Fin k₁, ∑ j : Fin k₂,
            w₁ i * w₂ j * (x a * (u₁ i).ofLp a * (u₂ j).ofLp a) *
              (x b * (u₁ i).ofLp b * (u₂ j).ofLp b) := by
      refine Finset.sum_congr rfl (fun a _ => ?_)
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl (fun b _ => ?_)
      rw [Finset.sum_mul, Finset.sum_mul, Finset.mul_sum]
      refine Finset.sum_congr rfl (fun i _ => ?_)
      rw [Finset.mul_sum, Finset.sum_mul, Finset.mul_sum]
      refine Finset.sum_congr rfl (fun j _ => by ring)
    rw [hstep]
    calc
      ∑ a, ∑ b, ∑ i, ∑ j,
          w₁ i * w₂ j * (x a * (u₁ i).ofLp a * (u₂ j).ofLp a) *
            (x b * (u₁ i).ofLp b * (u₂ j).ofLp b)
          = ∑ a, ∑ i, ∑ b, ∑ j,
              w₁ i * w₂ j * (x a * (u₁ i).ofLp a * (u₂ j).ofLp a) *
                (x b * (u₁ i).ofLp b * (u₂ j).ofLp b) :=
            Finset.sum_congr rfl (fun a _ => Finset.sum_comm)
      _ = ∑ i, ∑ a, ∑ b, ∑ j,
              w₁ i * w₂ j * (x a * (u₁ i).ofLp a * (u₂ j).ofLp a) *
                (x b * (u₁ i).ofLp b * (u₂ j).ofLp b) := Finset.sum_comm
      _ = ∑ i, ∑ a, ∑ j, ∑ b,
              w₁ i * w₂ j * (x a * (u₁ i).ofLp a * (u₂ j).ofLp a) *
                (x b * (u₁ i).ofLp b * (u₂ j).ofLp b) :=
            Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun a _ => Finset.sum_comm))
      _ = ∑ i, ∑ j, ∑ a, ∑ b,
              w₁ i * w₂ j * (x a * (u₁ i).ofLp a * (u₂ j).ofLp a) *
                (x b * (u₁ i).ofLp b * (u₂ j).ofLp b) :=
            Finset.sum_congr rfl (fun i _ => Finset.sum_comm)
      _ = ∑ i, ∑ j, w₁ i * w₂ j * (∑ a, x a * (u₁ i).ofLp a * (u₂ j).ofLp a) ^ 2 := by
            refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => ?_))
            rw [sq, Finset.sum_mul, Finset.mul_sum]
            refine Finset.sum_congr rfl (fun a _ => ?_)
            rw [Finset.mul_sum, Finset.mul_sum]
            refine Finset.sum_congr rfl (fun b _ => by ring)
  rw [hquad]
  exact Finset.sum_nonneg (fun i _ => Finset.sum_nonneg (fun j _ =>
    mul_nonneg (mul_nonneg (hw₁ i) (hw₂ j)) (sq_nonneg _)))

/-- Concrete `Fin 4` rank-2 PSD block-equivalence matrices (`A` groups by lag-1 bit, `B` groups by
lag-2 bit). Each has a 2D kernel, `A + B` is singular (`det = 0`, kernel `![1, -1, -1, 1]`),
while `A ⊙ B = I₄` lifts to full rank 4 (`det = 1`). -/
def schurMatA4W28 : Matrix (Fin 4) (Fin 4) ℝ :=
  !![1, 1, 0, 0;
     1, 1, 0, 0;
     0, 0, 1, 1;
     0, 0, 1, 1]

def schurMatB4W28 : Matrix (Fin 4) (Fin 4) ℝ :=
  !![1, 0, 1, 0;
     0, 1, 0, 1;
     1, 0, 1, 0;
     0, 1, 0, 1]

lemma schurMatA4W28_posSemidef : schurMatA4W28.PosSemidef := by
  have hherm : schurMatA4W28.IsHermitian := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [schurMatA4W28]
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hherm fun x => ?_
  have h : dotProduct (star x) (schurMatA4W28.mulVec x) =
      (x 0 + x 1) ^ 2 + (x 2 + x 3) ^ 2 := by
    simp [dotProduct, Matrix.mulVec, schurMatA4W28, Fin.sum_univ_four]
    ring
  rw [h]; positivity

lemma schurMatB4W28_posSemidef : schurMatB4W28.PosSemidef := by
  have hherm : schurMatB4W28.IsHermitian := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [schurMatB4W28]
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hherm fun x => ?_
  have h : dotProduct (star x) (schurMatB4W28.mulVec x) =
      (x 0 + x 2) ^ 2 + (x 1 + x 3) ^ 2 := by
    simp [dotProduct, Matrix.mulVec, schurMatB4W28, Fin.sum_univ_four]
    ring
  rw [h]; positivity

lemma schurMat_hadamard_eq_one :
    hadamardProdW28 schurMatA4W28 schurMatB4W28 = (1 : Matrix (Fin 4) (Fin 4) ℝ) := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [hadamardProdW28, schurMatA4W28, schurMatB4W28]

/-- Concrete `V = 3, D = 2` inner-product witness for Theorem 2(c):
target `0` has `s₁ = 1/2, s₂ = 1/2` (`add = 1, schur = 1/4`), while single-lag distractors `1, 2`
have `(2, 0)` and `(0, 2)` (`add = 2 > 1`, `schur = 0 < 1/4`). -/
def uSchur1WitW28 : EuclideanSpace ℝ (Fin 2) := mkEuc2W28 1 0
def uSchur2WitW28 : EuclideanSpace ℝ (Fin 2) := mkEuc2W28 0 1
def wSchur1WitW28 : Fin 3 → EuclideanSpace ℝ (Fin 2) :=
  ![mkEuc2W28 (1 / 2) 0, mkEuc2W28 2 0, mkEuc2W28 (-1) 0]
def wSchur2WitW28 : Fin 3 → EuclideanSpace ℝ (Fin 2) :=
  ![mkEuc2W28 0 (1 / 2), mkEuc2W28 0 (-1), mkEuc2W28 0 2]

/-- **Headline Theorem 2 (Wave 28 — Target-Side Schur Intersection Gate & Entangled Rank Lift, `.rooted`).** -/
theorem target_schur_intersection_gate_and_entangled_rank_lift :
    -- (a) Exact single-lag distractor annihilation & additive-scoring reversal
    (∀ (V : ℕ) (s₁ s₂ : Fin V → ℝ) (v_t v_d : Fin V),
      (∀ v, 0 ≤ s₁ v) → (∀ v, 0 ≤ s₂ v) →
      (s₁ v_d = 0 ∨ s₂ v_d = 0) → 0 < s₁ v_t → 0 < s₂ v_t →
      schurGateW28 s₁ s₂ v_d = 0 ∧
      0 < schurGateW28 s₁ s₂ v_t ∧
      schurGateW28 s₁ s₂ v_d < schurGateW28 s₁ s₂ v_t) ∧
    -- (b) Exact O(D) x O(D) invariance of inner-product Schur/add fields, general Schur-product PSD
    --     closure, AND Fin 4 entangled Schur rank-lift witness (rank-2 A, B with singular A + B
    --     lifting to A ⊙ B = I_4 of full rank 4)
    (∀ (D V : ℕ) (Q₁ Q₂ : EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D))
      (u₁ u₂ : EuclideanSpace ℝ (Fin D)) (w₁ w₂ : Fin V → EuclideanSpace ℝ (Fin D)) (v : Fin V),
      let s₁ := nonnegInnerFieldW28 u₁ w₁
      let s₂ := nonnegInnerFieldW28 u₂ w₂
      let s₁' := nonnegInnerFieldW28 (Q₁ u₁) (fun j => Q₁ (w₁ j))
      let s₂' := nonnegInnerFieldW28 (Q₂ u₂) (fun j => Q₂ (w₂ j))
      addScoreW28 s₁' s₂' v = addScoreW28 s₁ s₂ v ∧
      schurGateW28 s₁' s₂' v = schurGateW28 s₁ s₂ v) ∧
    (∀ (D k₁ k₂ : ℕ) (w₁ : Fin k₁ → ℝ) (w₂ : Fin k₂ → ℝ)
      (u₁ : Fin k₁ → EuclideanSpace ℝ (Fin D)) (u₂ : Fin k₂ → EuclideanSpace ℝ (Fin D)),
      (∀ i, 0 ≤ w₁ i) → (∀ j, 0 ≤ w₂ j) →
      (hadamardProdW28 (densityMatW28 w₁ u₁) (densityMatW28 w₂ u₂)).PosSemidef) ∧
    (schurMatA4W28.PosSemidef ∧ schurMatB4W28.PosSemidef ∧
      -- A has a 2D orthogonal kernel
      schurMatA4W28.mulVec ![1, -1, 0, 0] = 0 ∧
      schurMatA4W28.mulVec ![0, 0, 1, -1] = 0 ∧
      dotProduct (![1, -1, 0, 0] : Fin 4 → ℝ) ![0, 0, 1, -1] = 0 ∧
      -- B has a 2D orthogonal kernel
      schurMatB4W28.mulVec ![1, 0, -1, 0] = 0 ∧
      schurMatB4W28.mulVec ![0, 1, 0, -1] = 0 ∧
      dotProduct (![1, 0, -1, 0] : Fin 4 → ℝ) ![0, 1, 0, -1] = 0 ∧
      -- Additive A + B remains singular (nontrivial kernel & det = 0)
      (schurMatA4W28 + schurMatB4W28).mulVec ![1, -1, -1, 1] = 0 ∧
      Matrix.det (schurMatA4W28 + schurMatB4W28) = 0 ∧
      -- Schur / Hadamard product A ⊙ B = I_4 lifts to full rank 4 (det = 1, trivial kernel)
      hadamardProdW28 schurMatA4W28 schurMatB4W28 = (1 : Matrix (Fin 4) (Fin 4) ℝ) ∧
      Matrix.det (hadamardProdW28 schurMatA4W28 schurMatB4W28) = 1 ∧
      ∀ x : Fin 4 → ℝ, (hadamardProdW28 schurMatA4W28 schurMatB4W28).mulVec x = 0 → x = 0) ∧
    -- (c) Upstream Spine loheRHS coupling (O(D) x O(D)-invariant Schur win re -> 1 vs. additive
    --     distractor takeover imI -> 1) + concrete V = 3, D = 2 witness
    (∀ (D V : ℕ) (Q₁ Q₂ : EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D))
      (u₁ u₂ : EuclideanSpace ℝ (Fin D)) (w₁ w₂ : Fin V → EuclideanSpace ℝ (Fin D))
      (v_t v_d : Fin V) (r₁ r₂ : ℝ),
      let s₁ := nonnegInnerFieldW28 u₁ w₁
      let s₂ := nonnegInnerFieldW28 u₂ w₂
      let s₁' := nonnegInnerFieldW28 (Q₁ u₁) (fun j => Q₁ (w₁ j))
      let s₂' := nonnegInnerFieldW28 (Q₂ u₂) (fun j => Q₂ (w₂ j))
      0 < r₁ → 0 < r₂ →
      0 < s₁ v_t → 0 < s₂ v_t → (s₁ v_d = 0 ∨ s₂ v_d = 0) →
      addScoreW28 s₁ s₂ v_t < addScoreW28 s₁ s₂ v_d →
      -- Exact O(D) x O(D) trajectory invariance under Schur gate
      (∀ τ : ℝ, twoOscAmpQuatW28 r₁ r₂ (schurGateW28 s₁' s₂' v_t) (schurGateW28 s₁' s₂' v_d) τ =
        twoOscAmpQuatW28 r₁ r₂ (schurGateW28 s₁ s₂ v_t) (schurGateW28 s₁ s₂ v_d) τ) ∧
      -- Schur gate selects target (re -> 1)
      (∀ τ : ℝ, HasDerivAt
        (twoOscAmpQuatW28 r₁ r₂ (schurGateW28 s₁ s₂ v_t) (schurGateW28 s₁ s₂ v_d))
        (loheRHS (twoOscAmpQuatW28 r₁ r₂ (schurGateW28 s₁ s₂ v_t) (schurGateW28 s₁ s₂ v_d) τ)
          (-diagDriveQuatW28 ![schurGateW28 s₁ s₂ v_t, schurGateW28 s₁ s₂ v_d, 0, 0]
            (twoOscAmpQuatW28 r₁ r₂ (schurGateW28 s₁ s₂ v_t) (schurGateW28 s₁ s₂ v_d) τ))) τ) ∧
      (∀ τ : ℝ, HasDerivAt
        (fun t => twoOscMotherEnergyW28 (schurGateW28 s₁ s₂ v_t) (schurGateW28 s₁ s₂ v_d)
          (twoOscAmpQuatW28 r₁ r₂ (schurGateW28 s₁ s₂ v_t) (schurGateW28 s₁ s₂ v_d) t))
        (-(‖loheRHS (twoOscAmpQuatW28 r₁ r₂ (schurGateW28 s₁ s₂ v_t) (schurGateW28 s₁ s₂ v_d) τ)
          (-diagDriveQuatW28 ![schurGateW28 s₁ s₂ v_t, schurGateW28 s₁ s₂ v_d, 0, 0]
            (twoOscAmpQuatW28 r₁ r₂ (schurGateW28 s₁ s₂ v_t) (schurGateW28 s₁ s₂ v_d) τ))‖ ^ 2)) τ) ∧
      (∀ τ : ℝ, -(‖loheRHS (twoOscAmpQuatW28 r₁ r₂ (schurGateW28 s₁ s₂ v_t) (schurGateW28 s₁ s₂ v_d) τ)
        (-diagDriveQuatW28 ![schurGateW28 s₁ s₂ v_t, schurGateW28 s₁ s₂ v_d, 0, 0]
          (twoOscAmpQuatW28 r₁ r₂ (schurGateW28 s₁ s₂ v_t) (schurGateW28 s₁ s₂ v_d) τ))‖ ^ 2) < 0) ∧
      Tendsto (fun τ : ℝ =>
        (twoOscAmpQuatW28 r₁ r₂ (schurGateW28 s₁ s₂ v_t) (schurGateW28 s₁ s₂ v_d) τ).re)
        atTop (nhds 1) ∧
      -- Additive gate suffers distractor takeover (imI -> 1)
      (∀ τ : ℝ, -(‖loheRHS (twoOscAmpQuatW28 r₁ r₂ (addScoreW28 s₁ s₂ v_t) (addScoreW28 s₁ s₂ v_d) τ)
        (-diagDriveQuatW28 ![addScoreW28 s₁ s₂ v_t, addScoreW28 s₁ s₂ v_d, 0, 0]
          (twoOscAmpQuatW28 r₁ r₂ (addScoreW28 s₁ s₂ v_t) (addScoreW28 s₁ s₂ v_d) τ))‖ ^ 2) < 0) ∧
      Tendsto (fun τ : ℝ =>
        (twoOscAmpQuatW28 r₁ r₂ (addScoreW28 s₁ s₂ v_t) (addScoreW28 s₁ s₂ v_d) τ).imI)
        atTop (nhds 1)) ∧
    -- Concrete V = 3, D = 2 witness
    (let s₁ := nonnegInnerFieldW28 uSchur1WitW28 wSchur1WitW28
     let s₂ := nonnegInnerFieldW28 uSchur2WitW28 wSchur2WitW28
     addScoreW28 s₁ s₂ 0 = 1 ∧
     addScoreW28 s₁ s₂ 1 = 2 ∧
     addScoreW28 s₁ s₂ 2 = 2 ∧
     schurGateW28 s₁ s₂ 0 = (1 / 4 : ℝ) ∧
     schurGateW28 s₁ s₂ 1 = 0 ∧
     schurGateW28 s₁ s₂ 2 = 0) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro V s₁ s₂ v_t v_d _ _ hd h1 h2
    have hz := schurGateW28_annihilates s₁ s₂ hd
    have hp := schurGateW28_pos s₁ s₂ h1 h2
    exact ⟨hz, hp, by linarith⟩
  · intro D V Q₁ Q₂ u₁ u₂ w₁ w₂ v
    dsimp only
    unfold addScoreW28 schurGateW28
    rw [nonnegInnerFieldW28_isometry Q₁, nonnegInnerFieldW28_isometry Q₂]
    exact ⟨rfl, rfl⟩
  · intro D k₁ k₂ w₁ w₂ u₁ u₂ hw₁ hw₂
    exact hadamardProd_densityMat_posSemidef hw₁ hw₂ u₁ u₂
  · refine ⟨schurMatA4W28_posSemidef, schurMatB4W28_posSemidef, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_,
      schurMat_hadamard_eq_one, ?_, ?_⟩
    · ext i; fin_cases i <;> simp [schurMatA4W28, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
    · ext i; fin_cases i <;> simp [schurMatA4W28, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
    · simp [dotProduct, Fin.sum_univ_four]
    · ext i; fin_cases i <;> simp [schurMatB4W28, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
    · ext i; fin_cases i <;> simp [schurMatB4W28, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
    · simp [dotProduct, Fin.sum_univ_four]
    · ext i; fin_cases i <;>
        simp [schurMatA4W28, schurMatB4W28, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
    · have hker : (schurMatA4W28 + schurMatB4W28).mulVec ![1, -1, -1, 1] = 0 := by
        ext i; fin_cases i <;>
          simp [schurMatA4W28, schurMatB4W28, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
      have hne : (![1, -1, -1, 1] : Fin 4 → ℝ) ≠ 0 := by
        intro h
        have h0 : (![1, -1, -1, 1] : Fin 4 → ℝ) 0 = 0 := congr_fun h 0
        norm_num at h0
      by_contra hdet
      have hunit : IsUnit (schurMatA4W28 + schurMatB4W28) :=
        (Matrix.isUnit_iff_isUnit_det _).mpr (isUnit_iff_ne_zero.mpr hdet)
      rcases hunit with ⟨u, hu⟩
      have h0 : (![1, -1, -1, 1] : Fin 4 → ℝ) = 0 := by
        calc (![1, -1, -1, 1] : Fin 4 → ℝ)
            = (u⁻¹.val * u.val).mulVec ![1, -1, -1, 1] := by rw [Units.inv_mul]; simp
          _ = u⁻¹.val.mulVec ((schurMatA4W28 + schurMatB4W28).mulVec ![1, -1, -1, 1]) := by
              rw [← Matrix.mulVec_mulVec, hu]
          _ = 0 := by rw [hker, Matrix.mulVec_zero]
      exact hne h0
    · rw [schurMat_hadamard_eq_one, Matrix.det_one]
    · intro x hx
      rw [schurMat_hadamard_eq_one, Matrix.one_mulVec] at hx
      exact hx
  · intro D V Q₁ Q₂ u₁ u₂ w₁ w₂ v_t v_d r₁ r₂
    dsimp only
    intro hr₁ hr₂ ht1 ht2 hd hadd_lt
    have hsg_d : schurGateW28 (nonnegInnerFieldW28 u₁ w₁) (nonnegInnerFieldW28 u₂ w₂) v_d = 0 :=
      schurGateW28_annihilates _ _ hd
    have hsg_t : 0 < schurGateW28 (nonnegInnerFieldW28 u₁ w₁) (nonnegInnerFieldW28 u₂ w₂) v_t :=
      schurGateW28_pos _ _ ht1 ht2
    have hsg_gt : schurGateW28 (nonnegInnerFieldW28 u₁ w₁) (nonnegInnerFieldW28 u₂ w₂) v_d <
        schurGateW28 (nonnegInnerFieldW28 u₁ w₁) (nonnegInnerFieldW28 u₂ w₂) v_t := by
      linarith
    have hpack_s := twoOsc_core_w28 hr₁ hr₂
      (schurGateW28 (nonnegInnerFieldW28 u₁ w₁) (nonnegInnerFieldW28 u₂ w₂) v_t)
      (schurGateW28 (nonnegInnerFieldW28 u₁ w₁) (nonnegInnerFieldW28 u₂ w₂) v_d)
    have hpack_a := twoOsc_core_w28 hr₁ hr₂
      (addScoreW28 (nonnegInnerFieldW28 u₁ w₁) (nonnegInnerFieldW28 u₂ w₂) v_t)
      (addScoreW28 (nonnegInnerFieldW28 u₁ w₁) (nonnegInnerFieldW28 u₂ w₂) v_d)
    refine ⟨fun τ => ?_, hpack_s.ode, hpack_s.energy_deriv, hpack_s.gt_diss hsg_gt,
      hpack_s.gt_re_lim hsg_gt, hpack_a.lt_diss hadd_lt, hpack_a.lt_im_lim hadd_lt⟩
    unfold schurGateW28
    rw [nonnegInnerFieldW28_isometry Q₁, nonnegInnerFieldW28_isometry Q₂,
      nonnegInnerFieldW28_isometry Q₁, nonnegInnerFieldW28_isometry Q₂]
  · dsimp only
    have hs1_0 : nonnegInnerFieldW28 uSchur1WitW28 wSchur1WitW28 0 = (1 / 2 : ℝ) := by
      unfold nonnegInnerFieldW28 uSchur1WitW28 wSchur1WitW28
      change max 0 (inner ℝ (mkEuc2W28 1 0) (mkEuc2W28 (1 / 2) 0)) = 1 / 2
      rw [inner_mkEuc2W28]; norm_num
    have hs1_1 : nonnegInnerFieldW28 uSchur1WitW28 wSchur1WitW28 1 = 2 := by
      unfold nonnegInnerFieldW28 uSchur1WitW28 wSchur1WitW28
      change max 0 (inner ℝ (mkEuc2W28 1 0) (mkEuc2W28 2 0)) = 2
      rw [inner_mkEuc2W28]; norm_num
    have hs1_2 : nonnegInnerFieldW28 uSchur1WitW28 wSchur1WitW28 2 = 0 := by
      unfold nonnegInnerFieldW28 uSchur1WitW28 wSchur1WitW28
      change max 0 (inner ℝ (mkEuc2W28 1 0) (mkEuc2W28 (-1) 0)) = 0
      rw [inner_mkEuc2W28]; norm_num
    have hs2_0 : nonnegInnerFieldW28 uSchur2WitW28 wSchur2WitW28 0 = (1 / 2 : ℝ) := by
      unfold nonnegInnerFieldW28 uSchur2WitW28 wSchur2WitW28
      change max 0 (inner ℝ (mkEuc2W28 0 1) (mkEuc2W28 0 (1 / 2))) = 1 / 2
      rw [inner_mkEuc2W28]; norm_num
    have hs2_1 : nonnegInnerFieldW28 uSchur2WitW28 wSchur2WitW28 1 = 0 := by
      unfold nonnegInnerFieldW28 uSchur2WitW28 wSchur2WitW28
      change max 0 (inner ℝ (mkEuc2W28 0 1) (mkEuc2W28 0 (-1))) = 0
      rw [inner_mkEuc2W28]; norm_num
    have hs2_2 : nonnegInnerFieldW28 uSchur2WitW28 wSchur2WitW28 2 = 2 := by
      unfold nonnegInnerFieldW28 uSchur2WitW28 wSchur2WitW28
      change max 0 (inner ℝ (mkEuc2W28 0 1) (mkEuc2W28 0 2)) = 2
      rw [inner_mkEuc2W28]; norm_num
    unfold addScoreW28 schurGateW28
    rw [hs1_0, hs1_1, hs1_2, hs2_0, hs2_1, hs2_2]
    norm_num

end TargetSchurIntersectionAndRankLift

/-! ============================================================================
    SECTION 3 — GAUSS-LAW `ℤ × ℤ₂` DELIMITER CHARGE CONSERVATION & SCOPE CLOSURE
    ============================================================================ -/

section GaussLawDelimiterChargeConservation

/-- Discrete delimiter charge steps: open `+1`, close `-1`, neutral `0`. -/
def openStepW28 : ℤ := 1
def closeStepW28 : ℤ := -1
def neutralStepW28 : ℤ := 0

/-- Discrete integer delimiter charge accumulation `q_t = q₀ + s.sum`. -/
def chargeAfterW28 (q₀ : ℤ) (s : List ℤ) : ℤ :=
  q₀ + s.sum

/-- Discrete `ℤ₂` quote-parity accumulation `p_t = s.foldl xor p₀`. -/
def parityAfterW28 (p₀ : Bool) (s : List Bool) : Bool :=
  s.foldl xor p₀

/-- Charge-gated closing-token energy: `+α` on open scope (`0 < q`), `-β` on closed/neutral scope. -/
def closeGateEnergyW28 (α β : ℝ) (q : ℤ) : ℝ :=
  if 0 < q then α else -β

lemma chargeAfterW28_eq_self_iff (q₀ : ℤ) (s : List ℤ) :
    chargeAfterW28 q₀ s = q₀ ↔ s.sum = 0 := by
  unfold chargeAfterW28
  omega

lemma chargeAfterW28_append (q₀ : ℤ) (s₁ s₂ : List ℤ) :
    chargeAfterW28 q₀ (s₁ ++ s₂) = chargeAfterW28 (chargeAfterW28 q₀ s₁) s₂ := by
  unfold chargeAfterW28
  rw [List.sum_append]
  omega

lemma foldl_xor_eq_xor_false (p₀ : Bool) (s : List Bool) :
    s.foldl xor p₀ = xor p₀ (s.foldl xor false) := by
  induction s generalizing p₀ with
  | nil => simp
  | cons b t ih =>
    simp only [List.foldl_cons, Bool.false_xor]
    rw [ih (xor p₀ b), ih b, Bool.xor_assoc]

lemma parityAfterW28_append (p₀ : Bool) (s₁ s₂ : List Bool) :
    parityAfterW28 p₀ (s₁ ++ s₂) = parityAfterW28 (parityAfterW28 p₀ s₁) s₂ := by
  simp [parityAfterW28, List.foldl_append]

lemma parityAfterW28_double (p₀ : Bool) (s : List Bool) :
    parityAfterW28 p₀ (s ++ s) = p₀ := by
  rw [parityAfterW28_append]
  unfold parityAfterW28
  rw [foldl_xor_eq_xor_false (s.foldl xor p₀) s, foldl_xor_eq_xor_false p₀ s,
    Bool.xor_assoc, Bool.xor_self, Bool.xor_false]

lemma parityAfterW28_eq_self_iff (p₀ : Bool) (s : List Bool) :
    parityAfterW28 p₀ s = p₀ ↔ s.foldl xor false = false := by
  unfold parityAfterW28
  rw [foldl_xor_eq_xor_false p₀ s]
  cases p₀ <;> cases (s.foldl xor false) <;> decide

lemma gauss_forbidden_closure_of_zero :
    chargeAfterW28 0 [closeStepW28] = -1 ∧ chargeAfterW28 0 [closeStepW28] < 0 := by
  unfold chargeAfterW28 closeStepW28
  norm_num

lemma gauss_valid_closure_of_pos {q : ℤ} (hq : 0 < q) :
    0 ≤ chargeAfterW28 q [closeStepW28] ∧
    chargeAfterW28 q [closeStepW28] = q - 1 ∧
    chargeAfterW28 q [closeStepW28] < q := by
  unfold chargeAfterW28 closeStepW28
  simp only [List.sum_cons, List.sum_nil, add_zero]
  omega

/-- Concrete balanced, open, forbidden-closure, and quote-parity list witnesses for Theorem 3(c). -/
def balScopeWitW28 : List ℤ :=
  [openStepW28, openStepW28, closeStepW28, neutralStepW28, closeStepW28]
def openScopeWitW28 : List ℤ :=
  [openStepW28, openStepW28, closeStepW28]
def forbCloseWitW28 : List ℤ :=
  [closeStepW28]
def quotePairWitW28 : List Bool :=
  [true, false, true]

/-- **Headline Theorem 3 (Wave 28 — Gauss-Law `ℤ × ℤ₂` Delimiter Charge Conservation & Scope Closure, `.rooted`).** -/
theorem gauss_law_delimiter_charge_conservation_and_scope_closure :
    -- (a) Exact loop-closure conservation, balanced-scope concatenation additivity, & Z_2 involution
    (∀ (q₀ : ℤ) (s s₁ s₂ : List ℤ) (p₀ : Bool) (b b₁ b₂ : List Bool),
      (chargeAfterW28 q₀ s = q₀ ↔ s.sum = 0) ∧
      chargeAfterW28 q₀ (s₁ ++ s₂) = chargeAfterW28 (chargeAfterW28 q₀ s₁) s₂ ∧
      (parityAfterW28 p₀ b = p₀ ↔ b.foldl xor false = false) ∧
      parityAfterW28 p₀ (b₁ ++ b₂) = parityAfterW28 (parityAfterW28 p₀ b₁) b₂ ∧
      parityAfterW28 p₀ (b ++ b) = p₀) ∧
    -- (b) Exact Gauss-law forbidden-closure exclusion on q = 0 vs. valid debt reduction on 0 < q
    (∀ (q : ℤ),
      (q = 0 → chargeAfterW28 q [closeStepW28] = -1 ∧ chargeAfterW28 q [closeStepW28] < 0) ∧
      (0 < q → 0 ≤ chargeAfterW28 q [closeStepW28] ∧
        chargeAfterW28 q [closeStepW28] = q - 1 ∧
        chargeAfterW28 q [closeStepW28] < q) ∧
      (0 ≤ q → 0 < chargeAfterW28 q [openStepW28] ∧
        chargeAfterW28 q [openStepW28] = q + 1)) ∧
    -- (c) Upstream Spine loheRHS coupling for charge-gated closing energy (+α on q > 0 vs. -β on q = 0),
    --     balanced sub-scope invariance, and explicit balanced/unbalanced witnesses
    (∀ (α β r₁ r₂ : ℝ) (q : ℤ) (s_bal : List ℤ),
      0 < α → 0 < β → 0 < r₁ → 0 < r₂ → s_bal.sum = 0 →
      -- Balanced nested sub-scope leaves charge-gated loheRHS trajectory invariant
      (∀ τ : ℝ, twoOscAmpQuatW28 r₁ r₂ (closeGateEnergyW28 α β (chargeAfterW28 q s_bal)) 0 τ =
        twoOscAmpQuatW28 r₁ r₂ (closeGateEnergyW28 α β q) 0 τ) ∧
      -- Open scope (0 < q): strict closing preference (re -> 1)
      (0 < q →
        let g_cl := closeGateEnergyW28 α β q
        (∀ τ : ℝ, HasDerivAt (twoOscAmpQuatW28 r₁ r₂ g_cl 0)
          (loheRHS (twoOscAmpQuatW28 r₁ r₂ g_cl 0 τ)
            (-diagDriveQuatW28 ![g_cl, 0, 0, 0] (twoOscAmpQuatW28 r₁ r₂ g_cl 0 τ))) τ) ∧
        (∀ τ : ℝ, HasDerivAt
          (fun t => twoOscMotherEnergyW28 g_cl 0 (twoOscAmpQuatW28 r₁ r₂ g_cl 0 t))
          (-(‖loheRHS (twoOscAmpQuatW28 r₁ r₂ g_cl 0 τ)
            (-diagDriveQuatW28 ![g_cl, 0, 0, 0] (twoOscAmpQuatW28 r₁ r₂ g_cl 0 τ))‖ ^ 2)) τ) ∧
        (∀ τ : ℝ, -(‖loheRHS (twoOscAmpQuatW28 r₁ r₂ g_cl 0 τ)
          (-diagDriveQuatW28 ![g_cl, 0, 0, 0] (twoOscAmpQuatW28 r₁ r₂ g_cl 0 τ))‖ ^ 2) < 0) ∧
        Tendsto (fun τ : ℝ => (twoOscAmpQuatW28 r₁ r₂ g_cl 0 τ).re) atTop (nhds 1)) ∧
      -- Neutral / closed scope (q = 0): strict closing suppression (imI -> 1)
      (q = 0 →
        let g_cl := closeGateEnergyW28 α β q
        (∀ τ : ℝ, HasDerivAt (twoOscAmpQuatW28 r₁ r₂ g_cl 0)
          (loheRHS (twoOscAmpQuatW28 r₁ r₂ g_cl 0 τ)
            (-diagDriveQuatW28 ![g_cl, 0, 0, 0] (twoOscAmpQuatW28 r₁ r₂ g_cl 0 τ))) τ) ∧
        (∀ τ : ℝ, -(‖loheRHS (twoOscAmpQuatW28 r₁ r₂ g_cl 0 τ)
          (-diagDriveQuatW28 ![g_cl, 0, 0, 0] (twoOscAmpQuatW28 r₁ r₂ g_cl 0 τ))‖ ^ 2) < 0) ∧
        Tendsto (fun τ : ℝ => (twoOscAmpQuatW28 r₁ r₂ g_cl 0 τ).imI) atTop (nhds 1))) ∧
    -- Concrete balanced / open / forbidden-closure / Z_2 parity witnesses
    (chargeAfterW28 0 balScopeWitW28 = 0 ∧
      chargeAfterW28 0 openScopeWitW28 = 1 ∧
      chargeAfterW28 (chargeAfterW28 0 openScopeWitW28) [closeStepW28] = 0 ∧
      chargeAfterW28 0 forbCloseWitW28 = -1 ∧
      closeGateEnergyW28 1 1 (chargeAfterW28 0 openScopeWitW28) = 1 ∧
      closeGateEnergyW28 1 1 (chargeAfterW28 0 balScopeWitW28) = -1 ∧
      parityAfterW28 false quotePairWitW28 = false) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro q₀ s s₁ s₂ p₀ b b₁ b₂
    exact ⟨chargeAfterW28_eq_self_iff q₀ s, chargeAfterW28_append q₀ s₁ s₂,
      parityAfterW28_eq_self_iff p₀ b, parityAfterW28_append p₀ b₁ b₂,
      parityAfterW28_double p₀ b⟩
  · intro q
    refine ⟨?_, gauss_valid_closure_of_pos, ?_⟩
    · intro hq0; subst hq0; exact gauss_forbidden_closure_of_zero
    · intro hq0
      unfold chargeAfterW28 openStepW28
      simp only [List.sum_cons, List.sum_nil, add_zero]
      exact ⟨by omega, trivial⟩
  · intro α β r₁ r₂ q s_bal hα hβ hr₁ hr₂ hbal
    have hq_inv : chargeAfterW28 q s_bal = q := (chargeAfterW28_eq_self_iff q s_bal).mpr hbal
    refine ⟨fun τ => by rw [hq_inv], ?_, ?_⟩
    · intro hqpos
      dsimp only
      have hgt : (0 : ℝ) < closeGateEnergyW28 α β q := by
        unfold closeGateEnergyW28; rw [if_pos hqpos]; exact hα
      have hpack := twoOsc_core_w28 hr₁ hr₂ (closeGateEnergyW28 α β q) 0
      exact ⟨hpack.ode, hpack.energy_deriv, hpack.gt_diss hgt, hpack.gt_re_lim hgt⟩
    · intro hq0
      dsimp only
      have hlt : closeGateEnergyW28 α β q < (0 : ℝ) := by
        unfold closeGateEnergyW28; rw [hq0, if_neg (lt_irrefl 0)]; linarith
      have hpack := twoOsc_core_w28 hr₁ hr₂ (closeGateEnergyW28 α β q) 0
      exact ⟨hpack.ode, hpack.lt_diss hlt, hpack.lt_im_lim hlt⟩
  · refine ⟨by decide, by decide, by decide, by decide, ?_, ?_, by decide⟩
    · have h : chargeAfterW28 0 openScopeWitW28 = 1 := by decide
      rw [h]; unfold closeGateEnergyW28; norm_num
    · have h : chargeAfterW28 0 balScopeWitW28 = 0 := by decide
      rw [h]; unfold closeGateEnergyW28; norm_num

end GaussLawDelimiterChargeConservation

/-! ============================================================================
    SECTION 4 — BIPARTITE 2-SITE DENSITY ASSOCIATIVE ECHO & CROSSTALK BOUND
    ============================================================================ -/

section BipartiteTwoSiteDensityAssociativeEcho

/-- Bipartite 2-site `p`-th-order Born associative score over `K` stored pairs `(c_i, φ_i)`. -/
def bipartiteBornScoreW28 {D K : ℕ} (p : ℕ) (w : Fin K → ℝ)
    (c φ : Fin K → EuclideanSpace ℝ (Fin D))
    (q_ctx φ_cand : EuclideanSpace ℝ (Fin D)) : ℝ :=
  ∑ i : Fin K, w i * (inner ℝ (c i) q_ctx) ^ (2 * p) * (inner ℝ (φ i) φ_cand) ^ (2 * p)

/-- Product / Kronecker vector `x ⊗ y : (Fin D × Fin D) → ℝ`. -/
def kronVecW28 {D : ℕ} (x y : EuclideanSpace ℝ (Fin D)) : Fin D × Fin D → ℝ :=
  fun idx => x.ofLp idx.1 * y.ofLp idx.2

/-- Full 2-site bipartite density matrix `ρ_{CΦ} = ∑ i, w_i |c_i ⊗ φ_i⟩⟨c_i ⊗ φ_i|` on
`Fin D × Fin D`. -/
def bipartiteDensityMatW28 {D K : ℕ} (w : Fin K → ℝ)
    (c φ : Fin K → EuclideanSpace ℝ (Fin D)) :
    Matrix (Fin D × Fin D) (Fin D × Fin D) ℝ :=
  Matrix.of fun α β => ∑ i : Fin K, w i * kronVecW28 (c i) (φ i) α * kronVecW28 (c i) (φ i) β

lemma dotProduct_kronVecW28 {D : ℕ} (x₁ y₁ x₂ y₂ : EuclideanSpace ℝ (Fin D)) :
    dotProduct (kronVecW28 x₁ y₁) (kronVecW28 x₂ y₂) = inner ℝ x₁ x₂ * inner ℝ y₁ y₂ := by
  unfold dotProduct kronVecW28
  rw [Fintype.sum_prod_type]
  rw [← dotProduct_ofLp_eq_inner x₁ x₂, ← dotProduct_ofLp_eq_inner y₁ y₂]
  unfold dotProduct
  rw [Finset.sum_mul]
  refine Finset.sum_congr rfl (fun a _ => ?_)
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl (fun b _ => by ring)

lemma bipartiteDensityMatW28_isHermitian {D K : ℕ} (w : Fin K → ℝ)
    (c φ : Fin K → EuclideanSpace ℝ (Fin D)) :
    (bipartiteDensityMatW28 w c φ).IsHermitian := by
  ext α β
  simp only [Matrix.conjTranspose_apply, star_trivial, bipartiteDensityMatW28, Matrix.of_apply]
  refine Finset.sum_congr rfl (fun i _ => by ring)

lemma bipartiteDensityMatW28_quadForm_eq_sum {D K : ℕ} (w : Fin K → ℝ)
    (c φ : Fin K → EuclideanSpace ℝ (Fin D)) (x : Fin D × Fin D → ℝ) :
    dotProduct x ((bipartiteDensityMatW28 w c φ).mulVec x) =
      ∑ i : Fin K, w i * (dotProduct (kronVecW28 (c i) (φ i)) x) ^ 2 := by
  simp only [dotProduct, Matrix.mulVec, bipartiteDensityMatW28, Matrix.of_apply]
  have h1 :
      ∑ α : Fin D × Fin D, x α *
          ∑ β : Fin D × Fin D,
            (∑ i : Fin K, w i * kronVecW28 (c i) (φ i) α * kronVecW28 (c i) (φ i) β) * x β =
        ∑ α : Fin D × Fin D, ∑ β : Fin D × Fin D, ∑ i : Fin K,
          w i * (kronVecW28 (c i) (φ i) α * x α) * (kronVecW28 (c i) (φ i) β * x β) := by
    refine Finset.sum_congr rfl (fun α _ => ?_)
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl (fun β _ => ?_)
    rw [Finset.sum_mul, Finset.mul_sum]
    refine Finset.sum_congr rfl (fun i _ => by ring)
  rw [h1]
  calc
    ∑ α, ∑ β, ∑ i, w i * (kronVecW28 (c i) (φ i) α * x α) * (kronVecW28 (c i) (φ i) β * x β)
        = ∑ α, ∑ i, ∑ β,
            w i * (kronVecW28 (c i) (φ i) α * x α) * (kronVecW28 (c i) (φ i) β * x β) :=
          Finset.sum_congr rfl (fun α _ => Finset.sum_comm)
    _ = ∑ i, ∑ α, ∑ β,
            w i * (kronVecW28 (c i) (φ i) α * x α) * (kronVecW28 (c i) (φ i) β * x β) :=
          Finset.sum_comm
    _ = ∑ i, w i * (∑ α, kronVecW28 (c i) (φ i) α * x α) ^ 2 := by
          refine Finset.sum_congr rfl (fun i _ => ?_)
          rw [sq, Finset.sum_mul, Finset.mul_sum]
          refine Finset.sum_congr rfl (fun α _ => ?_)
          rw [Finset.mul_sum, Finset.mul_sum]
          refine Finset.sum_congr rfl (fun β _ => by ring)

lemma bipartiteDensityMatW28_posSemidef {D K : ℕ} {w : Fin K → ℝ} (hw : ∀ i, 0 ≤ w i)
    (c φ : Fin K → EuclideanSpace ℝ (Fin D)) :
    (bipartiteDensityMatW28 w c φ).PosSemidef := by
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg
    (bipartiteDensityMatW28_isHermitian w c φ) fun x => ?_
  simp only [star_trivial]
  rw [bipartiteDensityMatW28_quadForm_eq_sum]
  exact Finset.sum_nonneg (fun i _ => mul_nonneg (hw i) (sq_nonneg _))

lemma bipartiteDensityMatW28_trace {D K : ℕ} (w : Fin K → ℝ)
    (c φ : Fin K → EuclideanSpace ℝ (Fin D))
    (hc : ∀ i, ‖c i‖ = 1) (hφ : ∀ i, ‖φ i‖ = 1) :
    Matrix.trace (bipartiteDensityMatW28 w c φ) = ∑ i : Fin K, w i := by
  simp only [Matrix.trace, Matrix.diag_apply, bipartiteDensityMatW28, Matrix.of_apply]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  have hdot : dotProduct (kronVecW28 (c i) (φ i)) (kronVecW28 (c i) (φ i)) = 1 := by
    rw [dotProduct_kronVecW28, real_inner_self_eq_norm_sq, real_inner_self_eq_norm_sq,
      hc i, hφ i]
    norm_num
  calc
    ∑ α : Fin D × Fin D, w i * kronVecW28 (c i) (φ i) α * kronVecW28 (c i) (φ i) α
        = w i * dotProduct (kronVecW28 (c i) (φ i)) (kronVecW28 (c i) (φ i)) := by
          unfold dotProduct
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl (fun α _ => by ring)
    _ = w i := by rw [hdot, mul_one]

lemma bipartiteBornScoreW28_one_eq_quadForm {D K : ℕ} (w : Fin K → ℝ)
    (c φ : Fin K → EuclideanSpace ℝ (Fin D))
    (q_ctx φ_cand : EuclideanSpace ℝ (Fin D)) :
    bipartiteBornScoreW28 1 w c φ q_ctx φ_cand =
      dotProduct (kronVecW28 q_ctx φ_cand)
        ((bipartiteDensityMatW28 w c φ).mulVec (kronVecW28 q_ctx φ_cand)) := by
  rw [bipartiteDensityMatW28_quadForm_eq_sum]
  unfold bipartiteBornScoreW28
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [dotProduct_kronVecW28]
  ring

lemma bipartiteBornScoreW28_one_eq_trace_rankOne {D K : ℕ} (w : Fin K → ℝ)
    (c φ : Fin K → EuclideanSpace ℝ (Fin D))
    (q_ctx φ_cand : EuclideanSpace ℝ (Fin D)) :
    bipartiteBornScoreW28 1 w c φ q_ctx φ_cand =
      Matrix.trace (bipartiteDensityMatW28 w c φ * rankOneMatW28 (kronVecW28 q_ctx φ_cand)) := by
  rw [trace_mul_rankOneMatW28, ← bipartiteBornScoreW28_one_eq_quadForm]

lemma bipartiteBornScoreW28_nonneg {D K : ℕ} (p : ℕ) {w : Fin K → ℝ} (hw : ∀ i, 0 ≤ w i)
    (c φ : Fin K → EuclideanSpace ℝ (Fin D))
    (q_ctx φ_cand : EuclideanSpace ℝ (Fin D)) :
    0 ≤ bipartiteBornScoreW28 p w c φ q_ctx φ_cand := by
  unfold bipartiteBornScoreW28
  refine Finset.sum_nonneg (fun i _ => ?_)
  exact mul_nonneg (mul_nonneg (hw i) ((even_two_mul p).pow_nonneg _))
    ((even_two_mul p).pow_nonneg _)

lemma bipartiteBornScoreW28_isometry {D K : ℕ}
    (Q_c Q_φ : EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D))
    (p : ℕ) (w : Fin K → ℝ) (c φ : Fin K → EuclideanSpace ℝ (Fin D))
    (q_ctx φ_cand : EuclideanSpace ℝ (Fin D)) :
    bipartiteBornScoreW28 p w (fun i => Q_c (c i)) (fun i => Q_φ (φ i)) (Q_c q_ctx) (Q_φ φ_cand) =
      bipartiteBornScoreW28 p w c φ q_ctx φ_cand := by
  unfold bipartiteBornScoreW28
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [Q_c.inner_map_map, Q_φ.inner_map_map]

lemma bipartiteBornScoreW28_target_ge {D K : ℕ} (p : ℕ) {w : Fin K → ℝ} (hw : ∀ i, 0 ≤ w i)
    (c φ : Fin K → EuclideanSpace ℝ (Fin D))
    {q_ctx φ_tgt : EuclideanSpace ℝ (Fin D)} {j₀ : Fin K}
    (hcj : c j₀ = q_ctx) (hφj : φ j₀ = φ_tgt)
    (hq : ‖q_ctx‖ = 1) (htgt : ‖φ_tgt‖ = 1) :
    w j₀ ≤ bipartiteBornScoreW28 p w c φ q_ctx φ_tgt := by
  unfold bipartiteBornScoreW28
  have hsingle := Finset.single_le_sum
    (f := fun i : Fin K => w i * (inner ℝ (c i) q_ctx) ^ (2 * p) * (inner ℝ (φ i) φ_tgt) ^ (2 * p))
    (fun i _ => mul_nonneg (mul_nonneg (hw i) ((even_two_mul p).pow_nonneg _))
      ((even_two_mul p).pow_nonneg _))
    (Finset.mem_univ j₀)
  have hterm :
      w j₀ * (inner ℝ (c j₀) q_ctx) ^ (2 * p) * (inner ℝ (φ j₀) φ_tgt) ^ (2 * p) = w j₀ := by
    rw [hcj, hφj, real_inner_self_eq_norm_sq, real_inner_self_eq_norm_sq, hq, htgt]
    simp
  linarith

lemma bipartiteBornScoreW28_rival_le {D K : ℕ} {p : ℕ} (hp : 1 ≤ p)
    {w : Fin K → ℝ} (hw : ∀ i, 0 ≤ w i)
    (c φ : Fin K → EuclideanSpace ℝ (Fin D))
    {q_ctx φ_riv : EuclideanSpace ℝ (Fin D)} {j₀ : Fin K} {ρ : ℝ}
    (hφ_unit : ∀ i, ‖φ i‖ = 1) (hriv_unit : ‖φ_riv‖ = 1)
    (horth : inner ℝ (φ j₀) φ_riv = 0)
    (hdist : ∀ i, i ≠ j₀ → |inner ℝ (c i) q_ctx| ≤ ρ) :
    bipartiteBornScoreW28 p w c φ q_ctx φ_riv ≤
      (∑ i ∈ Finset.univ.erase j₀, w i) * ρ ^ (2 * p) := by
  unfold bipartiteBornScoreW28
  rw [← Finset.add_sum_erase Finset.univ
    (fun i : Fin K => w i * (inner ℝ (c i) q_ctx) ^ (2 * p) * (inner ℝ (φ i) φ_riv) ^ (2 * p))
    (Finset.mem_univ j₀)]
  have h2p_ne : 2 * p ≠ 0 := by omega
  have hj₀_zero :
      w j₀ * (inner ℝ (c j₀) q_ctx) ^ (2 * p) * (inner ℝ (φ j₀) φ_riv) ^ (2 * p) = 0 := by
    rw [horth, zero_pow h2p_ne, mul_zero]
  rw [hj₀_zero, zero_add, Finset.sum_mul]
  refine Finset.sum_le_sum (fun i hi => ?_)
  have hne : i ≠ j₀ := Finset.ne_of_mem_erase hi
  have hc_pow : (inner ℝ (c i) q_ctx) ^ (2 * p) ≤ ρ ^ (2 * p) := by
    have habs : (inner ℝ (c i) q_ctx) ^ (2 * p) = |inner ℝ (c i) q_ctx| ^ (2 * p) :=
      ((even_two_mul p).pow_abs (inner ℝ (c i) q_ctx)).symm
    rw [habs]
    exact pow_le_pow_left₀ (abs_nonneg _) (hdist i hne) (2 * p)
  have hφ_le1 : (inner ℝ (φ i) φ_riv) ^ (2 * p) ≤ 1 := by
    have habs_le : |inner ℝ (φ i) φ_riv| ≤ 1 := by
      have hcs := abs_real_inner_le_norm (φ i) φ_riv
      rw [hφ_unit i, hriv_unit, mul_one] at hcs
      exact hcs
    have habs : (inner ℝ (φ i) φ_riv) ^ (2 * p) = |inner ℝ (φ i) φ_riv| ^ (2 * p) :=
      ((even_two_mul p).pow_abs (inner ℝ (φ i) φ_riv)).symm
    rw [habs]
    exact pow_le_one₀ (abs_nonneg _) habs_le
  have h1 : w i * (inner ℝ (c i) q_ctx) ^ (2 * p) * (inner ℝ (φ i) φ_riv) ^ (2 * p) ≤
      w i * (inner ℝ (c i) q_ctx) ^ (2 * p) * 1 :=
    mul_le_mul_of_nonneg_left hφ_le1 (mul_nonneg (hw i) ((even_two_mul p).pow_nonneg _))
  have h2 : w i * (inner ℝ (c i) q_ctx) ^ (2 * p) ≤ w i * ρ ^ (2 * p) :=
    mul_le_mul_of_nonneg_left hc_pow (hw i)
  linarith

lemma bipartiteBornScoreW28_exists_clearance {K : ℕ} {w : Fin K → ℝ} {j₀ : Fin K} {ρ : ℝ}
    (hwj : 0 < w j₀) (hρ_nn : 0 ≤ ρ) (hρ_lt : ρ < 1) :
    ∃ p₀ : ℕ, 1 ≤ p₀ ∧ ∀ p : ℕ, p₀ ≤ p →
      (∑ i ∈ Finset.univ.erase j₀, w i) * ρ ^ (2 * p) < w j₀ := by
  have hρ2_nn : 0 ≤ ρ ^ 2 := sq_nonneg ρ
  have hρ2_lt : ρ ^ 2 < 1 := by nlinarith
  have htend0 : Tendsto (fun p : ℕ => (ρ ^ 2) ^ p) atTop (nhds 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one hρ2_nn hρ2_lt
  have htend : Tendsto (fun p : ℕ => (∑ i ∈ Finset.univ.erase j₀, w i) * (ρ ^ 2) ^ p)
      atTop (nhds 0) := by
    simpa using htend0.const_mul (∑ i ∈ Finset.univ.erase j₀, w i)
  have hev : ∀ᶠ p : ℕ in atTop,
      (∑ i ∈ Finset.univ.erase j₀, w i) * (ρ ^ 2) ^ p < w j₀ :=
    htend.eventually (gt_mem_nhds hwj)
  rcases Filter.eventually_atTop.mp hev with ⟨N, hN⟩
  refine ⟨max N 1, le_max_right N 1, fun p hp => ?_⟩
  have hpow : ρ ^ (2 * p) = (ρ ^ 2) ^ p := pow_mul ρ 2 p
  rw [hpow]
  exact hN p (le_trans (le_max_left N 1) hp)

/-- Concrete rational Pythagorean-triple `D = 2, K = 3` witness for Theorem 4(c):
`w = ![1/5, 2/5, 2/5]` (4:1 distractor weight!), `c_0 = (1, 0)`, `c_1 = c_2 = (3/5, 4/5)`
(`ρ = 3/5`), `φ_0 = (1, 0)`, `φ_1 = φ_2 = (0, 1)`.
At `p = 1`, rival `36/125 > 1/5` overwhelms target; at `p = 2`, target `1/5 > 324/3125` clears! -/
def wBipWitW28 : Fin 3 → ℝ := ![(1 / 5 : ℝ), (2 / 5 : ℝ), (2 / 5 : ℝ)]
def cBipWitW28 : Fin 3 → EuclideanSpace ℝ (Fin 2) :=
  ![mkEuc2W28 1 0, mkEuc2W28 (3 / 5) (4 / 5), mkEuc2W28 (3 / 5) (4 / 5)]
def φBipWitW28 : Fin 3 → EuclideanSpace ℝ (Fin 2) :=
  ![mkEuc2W28 1 0, mkEuc2W28 0 1, mkEuc2W28 0 1]

/-- **Headline Theorem 4 (Wave 28 — Bipartite 2-Site Density Associative Echo & Crosstalk Bound, `.rooted`).** -/
theorem bipartite_two_site_density_associative_echo_and_crosstalk_bound :
    -- (a) Exact non-negativity, O(D) x O(D) invariance, & p = 1 2-site bipartite density-matrix
    --     PSD, trace, and bilinear quadratic/trace Born equivalence on Fin D x Fin D
    (∀ (D K p : ℕ) (Q_c Q_φ : EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D))
      (w : Fin K → ℝ) (c φ : Fin K → EuclideanSpace ℝ (Fin D))
      (q_ctx φ_cand : EuclideanSpace ℝ (Fin D)),
      (∀ i, 0 < w i) →
      0 ≤ bipartiteBornScoreW28 p w c φ q_ctx φ_cand ∧
      bipartiteBornScoreW28 p w (fun i => Q_c (c i)) (fun i => Q_φ (φ i))
          (Q_c q_ctx) (Q_φ φ_cand) =
        bipartiteBornScoreW28 p w c φ q_ctx φ_cand ∧
      (bipartiteDensityMatW28 w c φ).PosSemidef ∧
      ((∀ i, ‖c i‖ = 1) → (∀ i, ‖φ i‖ = 1) →
        Matrix.trace (bipartiteDensityMatW28 w c φ) = ∑ i : Fin K, w i) ∧
      bipartiteBornScoreW28 1 w c φ q_ctx φ_cand =
        dotProduct (kronVecW28 q_ctx φ_cand)
          ((bipartiteDensityMatW28 w c φ).mulVec (kronVecW28 q_ctx φ_cand)) ∧
      bipartiteBornScoreW28 1 w c φ q_ctx φ_cand =
        Matrix.trace (bipartiteDensityMatW28 w c φ * rankOneMatW28 (kronVecW28 q_ctx φ_cand))) ∧
    -- (b) Exact phrase-echo isolation, exponential distractor suppression, & arbitrary bank clearance
    (∀ (D K : ℕ) (w : Fin K → ℝ) (c φ : Fin K → EuclideanSpace ℝ (Fin D))
      (q_ctx φ_tgt φ_riv : EuclideanSpace ℝ (Fin D)) (j₀ : Fin K) (ρ : ℝ),
      (∀ i, 0 < w i) → 0 ≤ ρ → ρ < 1 →
      c j₀ = q_ctx → φ j₀ = φ_tgt →
      ‖q_ctx‖ = 1 → ‖φ_tgt‖ = 1 → ‖φ_riv‖ = 1 → (∀ i, ‖φ i‖ = 1) →
      inner ℝ (φ j₀) φ_riv = 0 →
      (∀ i, i ≠ j₀ → |inner ℝ (c i) q_ctx| ≤ ρ) →
      (∀ p : ℕ, w j₀ ≤ bipartiteBornScoreW28 p w c φ q_ctx φ_tgt) ∧
      (∀ p : ℕ, 1 ≤ p →
        bipartiteBornScoreW28 p w c φ q_ctx φ_riv ≤
          (∑ i ∈ Finset.univ.erase j₀, w i) * ρ ^ (2 * p)) ∧
      (∃ p₀ : ℕ, 1 ≤ p₀ ∧ ∀ p : ℕ, p₀ ≤ p →
        bipartiteBornScoreW28 p w c φ q_ctx φ_riv <
          bipartiteBornScoreW28 p w c φ q_ctx φ_tgt)) ∧
    -- (c) Upstream Spine loheRHS coupling (O(D) x O(D)-invariant phrase-echo recovery re -> 1
    --     above clearance order p₀) + concrete rational D = 2, K = 3 witness (p = 1 -> p = 2)
    (∀ (D K : ℕ) (Q_c Q_φ : EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D))
      (w : Fin K → ℝ) (c φ : Fin K → EuclideanSpace ℝ (Fin D))
      (q_ctx φ_tgt φ_riv : EuclideanSpace ℝ (Fin D)) (j₀ : Fin K) (ρ r₁ r₂ : ℝ),
      (∀ i, 0 < w i) → 0 ≤ ρ → ρ < 1 → 0 < r₁ → 0 < r₂ →
      c j₀ = q_ctx → φ j₀ = φ_tgt →
      ‖q_ctx‖ = 1 → ‖φ_tgt‖ = 1 → ‖φ_riv‖ = 1 → (∀ i, ‖φ i‖ = 1) →
      inner ℝ (φ j₀) φ_riv = 0 →
      (∀ i, i ≠ j₀ → |inner ℝ (c i) q_ctx| ≤ ρ) →
      ∃ p₀ : ℕ, 1 ≤ p₀ ∧ ∀ p : ℕ, p₀ ≤ p →
        let g_t := bipartiteBornScoreW28 p w c φ q_ctx φ_tgt
        let g_r := bipartiteBornScoreW28 p w c φ q_ctx φ_riv
        -- Exact O(D) x O(D) trajectory invariance
        (∀ τ : ℝ, twoOscAmpQuatW28 r₁ r₂
            (bipartiteBornScoreW28 p w (fun i => Q_c (c i)) (fun i => Q_φ (φ i)) (Q_c q_ctx) (Q_φ φ_tgt))
            (bipartiteBornScoreW28 p w (fun i => Q_c (c i)) (fun i => Q_φ (φ i)) (Q_c q_ctx) (Q_φ φ_riv)) τ =
          twoOscAmpQuatW28 r₁ r₂ g_t g_r τ) ∧
        (∀ τ : ℝ, HasDerivAt (twoOscAmpQuatW28 r₁ r₂ g_t g_r)
          (loheRHS (twoOscAmpQuatW28 r₁ r₂ g_t g_r τ)
            (-diagDriveQuatW28 ![g_t, g_r, 0, 0] (twoOscAmpQuatW28 r₁ r₂ g_t g_r τ))) τ) ∧
        (∀ τ : ℝ, HasDerivAt
          (fun t => twoOscMotherEnergyW28 g_t g_r (twoOscAmpQuatW28 r₁ r₂ g_t g_r t))
          (-(‖loheRHS (twoOscAmpQuatW28 r₁ r₂ g_t g_r τ)
            (-diagDriveQuatW28 ![g_t, g_r, 0, 0] (twoOscAmpQuatW28 r₁ r₂ g_t g_r τ))‖ ^ 2)) τ) ∧
        (∀ τ : ℝ, -(‖loheRHS (twoOscAmpQuatW28 r₁ r₂ g_t g_r τ)
          (-diagDriveQuatW28 ![g_t, g_r, 0, 0] (twoOscAmpQuatW28 r₁ r₂ g_t g_r τ))‖ ^ 2) < 0) ∧
        Tendsto (fun τ : ℝ => (twoOscAmpQuatW28 r₁ r₂ g_t g_r τ).re) atTop (nhds 1)) ∧
    -- Concrete rational D = 2, K = 3 witness (ρ = 3/5, p = 1 fails vs. p = 2 clears!)
    (Matrix.trace (bipartiteDensityMatW28 wBipWitW28 cBipWitW28 φBipWitW28) = 1 ∧
      bipartiteBornScoreW28 1 wBipWitW28 cBipWitW28 φBipWitW28 (mkEuc2W28 1 0) (mkEuc2W28 1 0) = (1 / 5 : ℝ) ∧
      bipartiteBornScoreW28 1 wBipWitW28 cBipWitW28 φBipWitW28 (mkEuc2W28 1 0) (mkEuc2W28 0 1) = (36 / 125 : ℝ) ∧
      bipartiteBornScoreW28 2 wBipWitW28 cBipWitW28 φBipWitW28 (mkEuc2W28 1 0) (mkEuc2W28 1 0) = (1 / 5 : ℝ) ∧
      bipartiteBornScoreW28 2 wBipWitW28 cBipWitW28 φBipWitW28 (mkEuc2W28 1 0) (mkEuc2W28 0 1) = (324 / 3125 : ℝ) ∧
      bipartiteBornScoreW28 2 wBipWitW28 cBipWitW28 φBipWitW28 (mkEuc2W28 1 0) (mkEuc2W28 0 1) <
        bipartiteBornScoreW28 2 wBipWitW28 cBipWitW28 φBipWitW28 (mkEuc2W28 1 0) (mkEuc2W28 1 0)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro D K p Q_c Q_φ w c φ q_ctx φ_cand hw
    have hw_nn : ∀ i, 0 ≤ w i := fun i => (hw i).le
    exact ⟨bipartiteBornScoreW28_nonneg p hw_nn c φ q_ctx φ_cand,
      bipartiteBornScoreW28_isometry Q_c Q_φ p w c φ q_ctx φ_cand,
      bipartiteDensityMatW28_posSemidef hw_nn c φ,
      fun hc hφ => bipartiteDensityMatW28_trace w c φ hc hφ,
      bipartiteBornScoreW28_one_eq_quadForm w c φ q_ctx φ_cand,
      bipartiteBornScoreW28_one_eq_trace_rankOne w c φ q_ctx φ_cand⟩
  · intro D K w c φ q_ctx φ_tgt φ_riv j₀ ρ hw hρ_nn hρ_lt hcj hφj hq htgt hriv hφ_u horth hdist
    have hw_nn : ∀ i, 0 ≤ w i := fun i => (hw i).le
    have ht_ge : ∀ p : ℕ, w j₀ ≤ bipartiteBornScoreW28 p w c φ q_ctx φ_tgt := fun p =>
      bipartiteBornScoreW28_target_ge p hw_nn c φ hcj hφj hq htgt
    have hr_le : ∀ p : ℕ, 1 ≤ p →
        bipartiteBornScoreW28 p w c φ q_ctx φ_riv ≤
          (∑ i ∈ Finset.univ.erase j₀, w i) * ρ ^ (2 * p) := fun p hp =>
      bipartiteBornScoreW28_rival_le hp hw_nn c φ hφ_u hriv horth hdist
    refine ⟨ht_ge, hr_le, ?_⟩
    rcases bipartiteBornScoreW28_exists_clearance (hw j₀) hρ_nn hρ_lt with ⟨p₀, hp₀, hclr⟩
    exact ⟨p₀, hp₀, fun p hp =>
      lt_of_le_of_lt (hr_le p (le_trans hp₀ hp)) (lt_of_lt_of_le (hclr p hp) (ht_ge p))⟩
  · intro D K Q_c Q_φ w c φ q_ctx φ_tgt φ_riv j₀ ρ r₁ r₂ hw hρ_nn hρ_lt hr₁ hr₂
      hcj hφj hq htgt hriv hφ_u horth hdist
    have hw_nn : ∀ i, 0 ≤ w i := fun i => (hw i).le
    rcases bipartiteBornScoreW28_exists_clearance (hw j₀) hρ_nn hρ_lt with ⟨p₀, hp₀, hclr⟩
    refine ⟨p₀, hp₀, fun p hp => ?_⟩
    dsimp only
    have hgt : bipartiteBornScoreW28 p w c φ q_ctx φ_riv <
        bipartiteBornScoreW28 p w c φ q_ctx φ_tgt := by
      have h1 := bipartiteBornScoreW28_rival_le (le_trans hp₀ hp) hw_nn c φ hφ_u hriv horth hdist
      have h2 := hclr p hp
      have h3 := bipartiteBornScoreW28_target_ge p hw_nn c φ hcj hφj hq htgt
      linarith
    have hpack := twoOsc_core_w28 hr₁ hr₂
      (bipartiteBornScoreW28 p w c φ q_ctx φ_tgt)
      (bipartiteBornScoreW28 p w c φ q_ctx φ_riv)
    refine ⟨fun τ => ?_, hpack.ode, hpack.energy_deriv, hpack.gt_diss hgt, hpack.gt_re_lim hgt⟩
    rw [bipartiteBornScoreW28_isometry Q_c Q_φ p w c φ q_ctx φ_tgt,
      bipartiteBornScoreW28_isometry Q_c Q_φ p w c φ q_ctx φ_riv]
  · have hc_u : ∀ i : Fin 3, ‖cBipWitW28 i‖ = 1 := by
      intro i; fin_cases i
      · exact norm_mkEuc2W28_eq_one (by norm_num)
      · exact norm_mkEuc2W28_eq_one (by norm_num)
      · exact norm_mkEuc2W28_eq_one (by norm_num)
    have hφ_u : ∀ i : Fin 3, ‖φBipWitW28 i‖ = 1 := by
      intro i; fin_cases i
      · exact norm_mkEuc2W28_eq_one (by norm_num)
      · exact norm_mkEuc2W28_eq_one (by norm_num)
      · exact norm_mkEuc2W28_eq_one (by norm_num)
    have htr : Matrix.trace (bipartiteDensityMatW28 wBipWitW28 cBipWitW28 φBipWitW28) = 1 := by
      rw [bipartiteDensityMatW28_trace wBipWitW28 cBipWitW28 φBipWitW28 hc_u hφ_u,
        Fin.sum_univ_three]
      simp [wBipWitW28]; norm_num
    have hp1_t : bipartiteBornScoreW28 1 wBipWitW28 cBipWitW28 φBipWitW28
        (mkEuc2W28 1 0) (mkEuc2W28 1 0) = (1 / 5 : ℝ) := by
      unfold bipartiteBornScoreW28
      rw [Fin.sum_univ_three]
      simp [wBipWitW28, cBipWitW28, φBipWitW28, inner_mkEuc2W28, norm_sq_mkEuc2W28]
    have hp1_r : bipartiteBornScoreW28 1 wBipWitW28 cBipWitW28 φBipWitW28
        (mkEuc2W28 1 0) (mkEuc2W28 0 1) = (36 / 125 : ℝ) := by
      unfold bipartiteBornScoreW28
      rw [Fin.sum_univ_three]
      simp [wBipWitW28, cBipWitW28, φBipWitW28, inner_mkEuc2W28, norm_sq_mkEuc2W28]
      norm_num
    have hp2_t : bipartiteBornScoreW28 2 wBipWitW28 cBipWitW28 φBipWitW28
        (mkEuc2W28 1 0) (mkEuc2W28 1 0) = (1 / 5 : ℝ) := by
      unfold bipartiteBornScoreW28
      rw [Fin.sum_univ_three]
      simp [wBipWitW28, cBipWitW28, φBipWitW28, inner_mkEuc2W28, norm_sq_mkEuc2W28]
    have hp2_r : bipartiteBornScoreW28 2 wBipWitW28 cBipWitW28 φBipWitW28
        (mkEuc2W28 1 0) (mkEuc2W28 0 1) = (324 / 3125 : ℝ) := by
      unfold bipartiteBornScoreW28
      rw [Fin.sum_univ_three]
      simp [wBipWitW28, cBipWitW28, φBipWitW28, inner_mkEuc2W28, norm_sq_mkEuc2W28]
      norm_num
    exact ⟨htr, hp1_t, hp1_r, hp2_t, hp2_r, by rw [hp2_t, hp2_r]; norm_num⟩

end BipartiteTwoSiteDensityAssociativeEcho

end

/-! ============================================================================
    REGISTERED RUNG-0 NODES (4 KERNEL-CHECKED `NodeMeta` THEOREMS — ALL `.rooted`)
    ============================================================================ -/

def node_density_matrix_born_vs_vector_ema_cancellation_and_renyi_rank : NodeMeta :=
  { decl := ``density_matrix_born_vs_vector_ema_cancellation_and_renyi_rank,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-bridge: born_vs_ema_to_lohe_drive (scalar drive injection of Born alignment vs. antipodal Vector-EMA alignment into twoOscAmpQuat / loheRHS)"],
    title := "QUANTUM DENSITY-MATRIX BORN READOUT VS. VECTOR-EMA CANCELLATION & RENYI-2 EFFECTIVE RANK (COUPLED VIA SCALAR DRIVE INJECTION INTO loheRHS / twoOscAmpQuat) - proves: (a) Busch-Gleason density operator rho = sum w_i |u_i><u_i| is PosSemidef with unit trace, satisfies exact quadratic-form and trace-projector Born equivalence extending identically to the p-copy tensor density operator rho^(p) on Fin p -> Fin D with O(V*D) linear-trace reduction sum w_i <u_i, phi>^(2p) >= 0 and exact O(D) invariance; (b) pairwise-orthogonal unit states satisfy exact Renyi-2 purity Tr(rho^2) = ||rho||_F^2 = sum w_i^2 (uniform effective rank 1 / Tr(rho^2) = k) and exact Born recovery bornVal(u_j) = w_j, contrasted against antipodal cancellation where Vector EMA collapses to 0 while Born readout preserves unit alignment 1; and (c) O(D)-invariant upstream loheRHS Born target win (re -> 1) vs. antipodal Vector-EMA tie freeze (loheRHS = 0) with concrete D = 2 witnesses",
    paper := "QuantumDensityBornSchurAndGaussChargeLaws.lean; FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; TimeAsDepthAndAdaptiveSettling.lean; BridgeLohe.lean; UnifiedOrganIntegrationAndGroundingLaws.lean" }

def node_target_schur_intersection_gate_and_entangled_rank_lift : NodeMeta :=
  { decl := ``target_schur_intersection_gate_and_entangled_rank_lift,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-bridge: schur_vs_add_to_lohe_drive (scalar drive injection of Schur intersection gate s_1 * s_2 vs. additive score s_1 + s_2 into twoOscAmpQuat / loheRHS)"],
    title := "TARGET-SIDE SCHUR / HADAMARD INTERSECTION GATE & ENTANGLED RANK LIFT (COUPLED VIA SCALAR DRIVE INJECTION INTO loheRHS / twoOscAmpQuat) - proves: (a) exact single-lag distractor annihilation (s_1 v_d = 0 or s_2 v_d = 0 => s_1 * s_2 = 0) vs. positive intersection target selection even when additive scoring s_1 + s_2 strictly prefers the single-lag distractor; (b) exact O(D) x O(D) invariance of nonnegative inner-product fields, Schur Product Theorem PSD closure for Hadamard products of finite outer-product mixtures, and a concrete Fin 4 rank-lift witness where rank-2 PSD block matrices A, B have singular additive sum A + B (det = 0, kernel [1, -1, -1, 1]) while A o B = I_4 lifts to full rank 4 (det = 1); and (c) O(D) x O(D)-invariant upstream loheRHS Schur target win (re -> 1) vs. additive distractor takeover (imI -> 1) with a concrete V = 3, D = 2 witness",
    paper := "QuantumDensityBornSchurAndGaussChargeLaws.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; TimeAsDepthAndAdaptiveSettling.lean; BridgeLohe.lean; UnifiedOrganIntegrationAndGroundingLaws.lean" }

def node_gauss_law_delimiter_charge_conservation_and_scope_closure : NodeMeta :=
  { decl := ``gauss_law_delimiter_charge_conservation_and_scope_closure,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-bridge: charge_gate_to_lohe_drive (scalar drive injection of Gauss-law charge-gated closing energy closeGateEnergy alpha beta q vs. 0 into twoOscAmpQuat / loheRHS)"],
    title := "GAUSS-LAW Z x Z_2 DELIMITER CHARGE CONSERVATION & SCOPE CLOSURE LAW (COUPLED VIA SCALAR DRIVE INJECTION INTO loheRHS / twoOscAmpQuat) - proves: (a) exact loop-closure conservation (chargeAfter q_0 s = q_0 <-> s.sum = 0, parityAfter p_0 b = p_0 <-> b.foldl xor false = false), exact concatenation additivity, and exact Z_2 quote-parity involution parityAfter p_0 (b ++ b) = p_0; (b) exact Gauss-law forbidden-closure exclusion at neutral scope q = 0 (close step yields -1 < 0) vs. valid debt reduction on open scope 0 < q (0 <= q - 1 < q); and (c) upstream loheRHS coupling for charge-gated closing energy (+alpha on q > 0, -beta on q = 0) proving strict closing preference (re -> 1) on open scope, strict suppression (imI -> 1) on neutral scope, exact trajectory invariance under any balanced nested sub-scope, and explicit balanced/open/forbidden-closure witnesses",
    paper := "QuantumDensityBornSchurAndGaussChargeLaws.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; TimeAsDepthAndAdaptiveSettling.lean; BridgeLohe.lean; UnifiedOrganIntegrationAndGroundingLaws.lean" }

def node_bipartite_two_site_density_associative_echo_and_crosstalk_bound : NodeMeta :=
  { decl := ``bipartite_two_site_density_associative_echo_and_crosstalk_bound,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-bridge: bipartite_born_echo_to_lohe_drive (scalar drive injection of Bipartite 2-site Born phrase-echo target vs. rival score into twoOscAmpQuat / loheRHS)"],
    title := "BIPARTITE 2-SITE DENSITY ASSOCIATIVE ECHO & EXPONENTIAL CROSSTALK SUPPRESSION (COUPLED VIA SCALAR DRIVE INJECTION INTO loheRHS / twoOscAmpQuat) - proves: (a) exact non-negativity, O(D) x O(D) invariance under independent context and token orthogonal isometries, and exact p = 1 2-site bipartite density-matrix PosSemidef, trace, and bilinear quadratic/trace Born equivalence on Fin D x Fin D; (b) exact phrase-echo lower bound w j_0 <= score(tgt) and exponential distractor upper bound score(riv) <= (sum_{i != j_0} w_i) * rho^(2p) for all p >= 1 under |<c_i, q_ctx>| <= rho < 1, yielding arbitrary distractor bank clearance for all p >= p_0; and (c) O(D) x O(D)-invariant upstream loheRHS phrase-echo recovery (re -> 1) above p_0 plus a concrete rational D = 2, K = 3 witness (rho = 3/5) showing exact p = 1 (rival 36/125 > 1/5) to p = 2 (target 1/5 > 324/3125) clearance transition",
    paper := "QuantumDensityBornSchurAndGaussChargeLaws.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; TimeAsDepthAndAdaptiveSettling.lean; BridgeLohe.lean; UnifiedOrganIntegrationAndGroundingLaws.lean" }

end Foundation.Rung0.QuantumDensityBornSchurAndGaussChargeLaws
