/-
Rung 0 (substrate) — STATE-CONDITIONED NONLINEAR BRANCHING, UNIVERSAL LINEAR-AVERAGE
SHADOW ILLUSION, HYPERPLANE GAUGE COLLINEARITY & OBLIQUE PROJECTION, TWO-STEP
BIAS-MATCHED SHRINKAGE, & BILINEAR DUAL XOR EQUIVALENCE (Module 30).

Formalizes three deterministic finite-dimensional algebraic laws motivated by Experiments 28B–28D
(Wall #2: state-conditioned nonlinear `IF/ELSE` branching, shadow illusion breaking, hyperplane
gauge collinearity elimination, two-step bias-matched shrinkage, and bilinear dual XOR equivalence):

  1. **Universal Linear-Average Shadow Illusion & Frobenius Operator-Space Pythagorean Branch-Splitting Law:**
     - **(1a) Universal Linear-Average Shadow Illusion (Arbitrary `D : ℕ`):**
       Defines `branchAvg w A_pos A_neg = w • A_pos + (1 - w) • A_neg` and
       `balancedShadow U = branchAvg (1 / 2) U 1`. Proves for ALL `U : Mat_D(ℝ)` that
       `frobSq (balancedShadow U - 1) = (1 / 4) * frobSq (U - 1)`. Whenever `U * U = 1`
       (arbitrary involution), `P := balancedShadow U` is an exact idempotent (`P * P = P` and
       `idempDefect P = 0`) satisfying `P * (U - 1) = 0`. Whenever `U * U = 1` and `U ≠ 1`, `P` is
       singular (`P.det = 0`) and non-identity
       (`0 < frobSq (P - 1) = (1 / 4) * frobSq (U - 1)` and `P ≠ 1` — Universal Non-Identity
       Shadow: no non-identity involution `IF/ELSE` branch can hide as identity in its balanced
       linear average).
     - **(1b) Exact Frobenius Operator-Space Pythagorean Branch-Splitting Law (Arbitrary `D`, Arbitrary `w : ℝ`):**
       Defines `branchSplitEnergy w A_pos A_neg = w ‖A_pos - Ā‖_F² + (1 - w) ‖A_neg - Ā‖_F²`
       with `Ā = branchAvg w A_pos A_neg`. Proves the exact closed form
       `branchSplitEnergy w A_pos A_neg = w * (1 - w) * frobSq (A_pos - A_neg)` and the exact
       Frobenius operator-space Pythagorean variance decomposition for EVERY linear operator `B : Mat_D(ℝ)`:
         `w * frobSq (A_pos - B) + (1 - w) * frobSq (A_neg - B)
            = branchSplitEnergy w A_pos A_neg + frobSq (branchAvg w A_pos A_neg - B)`.
       For every `w ∈ (0, 1)`, proves `0 ≤ branchSplitEnergy w A_pos A_neg`, exact zero
       characterization `branchSplitEnergy w A_pos A_neg = 0 ↔ A_pos = A_neg`, and strict
       positivity whenever `A_pos ≠ A_neg`. In particular, for `balancedShadow U`,
       `branchSplitEnergy (1 / 2) U 1 = (1 / 4) * frobSq (U - 1) > 0` whenever `U ≠ 1`, cleanly
       separating a branched involution pair `(U, 1)` from a single-branch operator `(A, A)` in
       Frobenius operator space.
     - **(1c) Concrete `D = 4` Witness (`CNOT_01` Shadow vs. Linear Idempotent `COPY01`):**
       On homogeneous 4D state `[1, s₀, s₁, s₂]`, defines `flip1_4` (`s₁ ↦ -s₁`),
       `cnotShadow_4 := balancedShadow flip1_4` (`diag(1, 1, 0, 1)`), and `copy01_4` (`s₁ ↦ s₀`,
       copying index `1` into index `2` on homogeneous coordinates, distinct from Module 28's
       non-homogeneous `copy01_4`). Proves BOTH `cnotShadow_4` and `copy01_4` satisfy
       `idempDefect = 0`, `det = 0`, and `frobSq (M - 1) > 0` (`1` and `2`, respectively), YET
       `branchSplitEnergy (1 / 2) flip1_4 1 = 1 > 0` whereas
       `branchSplitEnergy (1 / 2) copy01_4 copy01_4 = 0`.

  2. **Hyperplane Gauge Collinearity Obstruction & `GL(D)` Oblique Projection Algebra:**
     - **(2a) Exact Hyperplane Gauge Equivalence (Arbitrary `D`):**
       Defines `onBranchHyperplane q_c e0 σ z := (dotProduct q_c z = σ * dotProduct e0 z)` and
       the at-most-rank-1 outer-product hyperplane gauge shift
       `hyperplaneGaugeShift A v q_c e0 σ = A + Matrix.of (fun i j => v i * (q_c j - σ * e0 j))`.
       Proves that for EVERY `z` satisfying `onBranchHyperplane q_c e0 σ z`,
       `(hyperplaneGaugeShift A v q_c e0 σ).mulVec z = A.mulVec z` identically.
     - **(2b) Concrete `D = 2` Collinearity-Distortion Obstruction:**
       On `Fin 2` (`e0_2 = ![1, 0]`, `qc_2 = ![0, 1]`, slice `σ = -1`), defines
       `naiveRidgeIdNeg = ![![1, 0], ![-1 / 2, 1 / 2]]`. Proves
       `naiveRidgeIdNeg = hyperplaneGaugeShift 1 ![0, -1 / 2] qc_2 e0_2 (-1)` and
       `naiveRidgeIdNeg.mulVec z = z` on every `z` with `z 1 = -z 0` (exact identity on the
       branch slice), YET `frobSq (naiveRidgeIdNeg - 1) = 1 / 2`, `naiveRidgeIdNeg.det = 1 / 2`,
       `involutionDefect naiveRidgeIdNeg = 9 / 8`, and
       `idempDefect naiveRidgeIdNeg = 1 / 8 < 9 / 8 = involutionDefect naiveRidgeIdNeg`
       (`9×` smaller squared idempotent defect than squared involution defect).
     - **(2c) `GL(D)` Oblique Hyperplane Projection Algebra (Arbitrary `D`):**
       For any dual pair `u_c, q_c : Fin D → ℝ` with `dotProduct q_c u_c = 1`, defines
       `ctrlProj u_c q_c = u_c q_cᵀ` and `perpProj u_c q_c = 1 - ctrlProj u_c q_c`. Proves exact
       complementary oblique projection identities (`P_c * P_c = P_c`, `P_⊥ * P_⊥ = P_⊥`,
       `P_c * P_⊥ = 0`, `P_⊥ * P_c = 0`, `P_c ≠ 0`), exact collinearity elimination
       (`dotProduct q_c (P_⊥.mulVec z) = 0` for every `z`), exact **Block-Decoupled Algebraic
       Lifting** for every `A_perp` satisfying `P_c * A_perp = 0 ∧ A_perp * P_c = 0` and every
       `α : ℝ` with `A_canon := A_perp + α • P_c`:
         `A_canon * A_canon = A_perp * A_perp + (α * α) • P_c`,
         `A_canon * A_canon = 1 ↔ A_perp * A_perp = P_⊥ ∧ α * α = 1`,
         `A_canon * A_canon = A_canon ↔ A_perp * A_perp = A_perp ∧ α * α = α`,
       and exact `GL(D)` similarity equivariance: for any `G * G_inv = 1`, `u' = G.mulVec u_c` and
       `q' = G_invᵀ.mulVec q_c` satisfy `dotProduct q' u' = 1`,
       `ctrlProj u' q' = G * ctrlProj u_c q_c * G_inv`, and
       `perpProj u' q' = G * perpProj u_c q_c * G_inv`.

  3. **Two-Step Bias-Matched Shrinkage Law & Bilinear Dual XOR (`CNOT_01`) Equivalence:**
     - **(3a) Two-Step Bias-Matched Shrinkage Law:**
       Defines `shrinkRatio n κ = κ / (n + κ)`, `twoStepWeight n κ₁ κ₂ = shrinkRatio n κ₂ * shrinkRatio n κ₁`,
       and `ridgeEst n κ μ p₀ = (n * μ + κ * p₀) / (n + κ)`. For all `n, κ₁, κ₂, w > 0`, proves:
       - Unmatched bias drop: `0 < twoStepWeight n κ₁ κ₂ < shrinkRatio n κ₁`.
       - Exact imbalance-invariant matching: `shrinkRatio (w * n) (w * κ₂) = shrinkRatio n κ₂` and
         `shrinkRatio (w * n) (w * κ₂) * shrinkRatio n κ₁ = twoStepWeight n κ₁ κ₂`.
       - Exact 1-step ridge bias identity: `ridgeEst n κ μ p₀ - μ = shrinkRatio n κ * (p₀ - μ)`.
       - Exact 2-step residual identity: with `μ₁ := ridgeEst n κ₁ μ p₀`,
         `ridgeEst (w * n) (w * κ₂) μ μ₁ - μ = twoStepWeight n κ₁ κ₂ * (p₀ - μ)` and
         `ridgeEst (w * n) (w * κ₂) μ μ₁ = ridgeEst n κ₂ μ μ₁`.
     - **(3b) Exact Bilinear Dual XOR (`CNOT_01`) Equivalence on All 8 Spin States `{-1, +1}³`:**
       Under the Ising spin encoding `b ∈ {0, 1} ↦ s = 2b - 1 ∈ {-1, +1}` (so `0 ↔ -1, 1 ↔ +1`,
       and `CNOT_01` maps `(s₀, s₁, s₂) ↦ (s₀, -(s₀ s₁), s₂)`), defines `isSpin x := (x = 1 ∨ x = -1)`,
       `homSpin s = ![1, s 0, s 1, s 2]`, `cnotSpin s = ![s 0, -(s 0 * s 1), s 2]`,
       `copyPos01_4 := copy01_4`, `copyNeg01_4` (`s₁ ↦ -s₀`), Representation A `cnotRepA`
       (branching on `s₀ = 1` between reversible involution `flip1_4` and `1`), and
       Representation B `cnotRepB` (branching on `s₁ = 1` between singular idempotents
       `copyNeg01_4` and `copyPos01_4`). Proves `flip1_4` is an exact involution
       (`flip1_4 * flip1_4 = 1`, `flip1_4.det = -1`, `involutionDefect = 0`), BOTH `copyPos01_4`
       and `copyNeg01_4` are exact singular idempotents (`M * M = M`, `M.det = 0`,
       `idempDefect = 0`), and for EVERY `s : Fin 3 → ℝ` with
       `isSpin (s 0) ∧ isSpin (s 1) ∧ isSpin (s 2)`,
       `cnotRepA s = homSpin (cnotSpin s)`, `cnotRepB s = homSpin (cnotSpin s)`,
       `cnotRepA s = cnotRepB s`, and `cnotSpin s` remains in `{-1, +1}³`.
     - **(3c) Linear `S_3` Spin-Sum Conservation, Coordinate-Permutation `S_3` Non-Membership, &
       Single-Matrix Non-Linearity of `CNOT_01`:**
       Defines `spinSum s = s 0 + s 1 + s 2` and `cnotWitnessSpin = ![1, 1, -1]`. Proves that for
       EVERY `s : Fin 3 → ℝ` and EVERY `σ : Equiv.Perm (Fin 3)`, `spinSum (s ∘ σ) = spinSum s`,
       yet `cnotWitnessSpin` satisfies `isSpin` on all 3 coordinates with
       `spinSum cnotWitnessSpin = 1 ≠ -1 = spinSum (cnotSpin cnotWitnessSpin)`, so NO coordinate
       permutation `σ ∈ Equiv.Perm (Fin 3)` maps `cnotWitnessSpin` to `cnotSpin cnotWitnessSpin`.
       Further proves via the 4-point parallelogram identity on `{-1, +1}³` that NO single
       homogeneous linear matrix `L : Matrix (Fin 4) (Fin 4) ℝ` satisfies
       `L.mulVec (homSpin s) = homSpin (cnotSpin s)` across all 8 spin states.

Imports: `Mathlib`, `Foundation.Meta`, `Foundation.Rung0_Substrate.ZeroNNFrontierTheorems`,
`Foundation.Rung0_Substrate.ChiralGaugeCrystalStabilityAndHolonomyPrecision`,
`Foundation.Rung0_Substrate.ContextLiftSemigroupCurvatureAndFiberRecovery`.

WHAT IS PROVEN (3 registered Rung-0 headline theorems with `NodeMeta` declarations; 0 `sorry`,
standard Lean axioms `[propext, Classical.choice, Quot.sound]` only; all `root := .mathematics`,
`reachesSpine = false`):

1. **Universal Linear-Average Shadow Illusion & Frobenius Operator-Space Pythagorean Branch Splitting
   (`linear_average_shadow_illusion_and_pythagorean_state_branch_splitting`, `root := .mathematics`)**
2. **Hyperplane Gauge Collinearity Obstruction & `GL(D)` Oblique Projection Algebra
   (`hyperplane_gauge_collinearity_and_canonical_branch_projection`, `root := .mathematics`)**
3. **Two-Step Bias-Matched Shrinkage & Bilinear Dual XOR (`CNOT_01`) Equivalence
   (`two_step_bias_matched_shrinkage_and_bilinear_dual_xor_equivalence`, `root := .mathematics`)**

HARD BOUNDARY (do not round up):
- Theorem 1 proves exact deterministic **Frobenius operator-space** identities (`branchSplitEnergy`
  and the Frobenius Pythagorean decomposition across branch matrices `A_pos, A_neg`). Crucially,
  Frobenius operator-space variance equals expected state-space squared prediction risk ONLY when
  each branch's **conditional** second moment satisfies `E[z zᵀ | branch] = I` — a condition that
  state-conditioned branching generally violates (for example, in homogeneous coordinates `z = [1, s]`,
  `E[z zᵀ] = I` does NOT imply `E[z zᵀ | s = ±1] = I`, and a nonzero `branchSplitEnergy` does not by
  itself forbid a single linear map from matching a branched map on a restricted state support;
  informal remark). No state-space risk identity is formalized in Theorem 1; true state-space
  non-linearity of `CNOT_01` on `{-1, +1}³` is proved separately in Theorem 3(3c). In `(1a)`,
  strict non-identity `frobSq (P - 1) = (1/4) frobSq (U - 1) > 0` holds for every `U ≠ 1`, while
  idempotence and singularity (`det = 0`) are proved specifically for balanced averages
  `(1/2) • U + (1/2) • 1` of involutions (`U * U = 1`, with `U ≠ 1` for singularity; informally,
  general linear averages need not be idempotent or singular, not proved in Lean). In `(1b)`,
  strict positivity of `branchSplitEnergy` requires `0 < w ∧ w < 1` and `A_pos ≠ A_neg`.
  Finite-sample branch estimation and empirical detection thresholds (`Exp 28B–28D`) are NOT proved here.
- Theorem 2 proves in `(2a)` the sufficiency of the outer-product hyperplane gauge shift
  `v (q_c - σ e0)ᵀ` for preserving linear action on `⟨q_c, z⟩ = σ ⟨e0, z⟩` (necessity/uniqueness
  of all hyperplane-equivalent matrices is not stated). `(2b)` is a concrete deterministic `D = 2`
  algebraic witness (`naiveRidgeIdNeg` with exact `involutionDefect = 9/8`, `idempDefect = 1/8`,
  `frobSq (M - 1) = 1/2`, `det = 1/2`); the motivating observation that `naiveRidgeIdNeg` is the
  minimum-norm ridge fit with pinned homogeneous row is informal (not proved in Lean), and
  finite-sample ridge regression variance is NOT proved here. `(2c)` assumes exact duality
  `dotProduct q_c u_c = 1` (informally non-vacuous for every `D ≥ 1`, e.g. via unit basis vectors,
  and vacuous at `D = 0`) and exact block decoupling `P_c * A_perp = 0 ∧ A_perp * P_c = 0`;
  canonicity/uniqueness of `(u_c, q_c)`, finite-sample estimation error, and perturbation stability
  under approximate duality `⟨q_c, u_c⟩ ≈ 1` are NOT proved here.
- Theorem 3 proves in `(3a)` deterministic scalar shrinkage-ratio bias identities under exact
  population mean `μ` and prior `p₀` for `n, κ₁, κ₂, w > 0`; finite-sample estimation variance,
  matrix-valued anisotropic covariance shrinkage, and empirical false-positive rates are NOT proved
  here. `(3b)` uses the Ising spin encoding `b ↦ 2b - 1` (`0 ↔ -1, 1 ↔ +1`) and proves exact
  functional equivalence of `cnotRepA`, `cnotRepB`, and `homSpin ∘ cnotSpin` ONLY on the 8 discrete
  spin states `{-1, +1}³` (`isSpin` on all 3 coordinates; informally, they disagree on continuous
  real inputs outside `{-1, +1}³`, not proved in Lean). `(3c)` proves `CNOT_01` violates `S_3`
  coordinate-permutation spin-sum conservation and cannot be represented by any single homogeneous
  `4×4` linear matrix on `{-1, +1}³`; it does NOT rule out higher-degree polynomial/tensor feature
  lifts or multi-branch piecewise linear representations (indeed `(3b)` constructs two distinct
  2-branch representations).
- All 3 headline theorems are pure deterministic finite-dimensional linear-algebra and arithmetic
  mathematics (`root := .mathematics`); no empirical Exp 28/28B/28C/28D convergence, finite-sample
  concentration, or physical substrate convergence is asserted.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.ZeroNNFrontierTheorems
import Foundation.Rung0_Substrate.ChiralGaugeCrystalStabilityAndHolonomyPrecision
import Foundation.Rung0_Substrate.ContextLiftSemigroupCurvatureAndFiberRecovery

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.StateConditionedBranchingAndShadowIllusion

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.ChiralGaugeCrystalStabilityAndHolonomyPrecision (involutionDefect)
open Foundation.Rung0.ContextLiftSemigroupCurvatureAndFiberRecovery (idempDefect)
open scoped Matrix

noncomputable section

/-! ## Core Definitions -/

section CoreDefinitions

/-- Weighted linear average `w • A_pos + (1 - w) • A_neg` of two branch operators. -/
def branchAvg {D : ℕ} (w : ℝ) (A_pos A_neg : Matrix (Fin D) (Fin D) ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  w • A_pos + (1 - w) • A_neg

/-- Balanced (`w = 1/2`) linear-average shadow `(1/2) • U + (1/2) • 1` of an operator `U`
paired with identity `1`. -/
def balancedShadow {D : ℕ} (U : Matrix (Fin D) (Fin D) ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  branchAvg (1 / 2) U 1

/-- Frobenius operator-space branch-splitting energy
`w ‖A_pos - Ā‖_F² + (1 - w) ‖A_neg - Ā‖_F²` where `Ā = branchAvg w A_pos A_neg`. -/
def branchSplitEnergy {D : ℕ} (w : ℝ) (A_pos A_neg : Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  w * ZeroNNFrontier.frobSq (A_pos - branchAvg w A_pos A_neg) +
    (1 - w) * ZeroNNFrontier.frobSq (A_neg - branchAvg w A_pos A_neg)

/-- Homogeneous `D = 4` target-register sign flip on `[1, s₀, s₁, s₂]`: `s₁ ↦ -s₁`. -/
def flip1_4 : Matrix (Fin 4) (Fin 4) ℝ :=
  ![![1, 0, 0, 0], ![0, 1, 0, 0], ![0, 0, -1, 0], ![0, 0, 0, 1]]

/-- Balanced linear-average shadow of `CNOT_01` (`flip1_4` when `s₀ = +1`, `1` when `s₀ = -1`):
equals `diag(1, 1, 0, 1)`. -/
def cnotShadow_4 : Matrix (Fin 4) (Fin 4) ℝ :=
  balancedShadow flip1_4

/-- Homogeneous `D = 4` linear idempotent `COPY01` on `[1, s₀, s₁, s₂]`: `s₁ ↦ +s₀`
(copies coordinate `1` into coordinate `2`, distinct from Module 28's non-homogeneous `copy01_4`). -/
def copy01_4 : Matrix (Fin 4) (Fin 4) ℝ :=
  ![![1, 0, 0, 0], ![0, 1, 0, 0], ![0, 1, 0, 0], ![0, 0, 0, 1]]

/-- State `z` lies on the branch hyperplane `⟨q_c, z⟩ = σ ⟨e0, z⟩`. -/
def onBranchHyperplane {D : ℕ} (q_c e0 : Fin D → ℝ) (σ : ℝ) (z : Fin D → ℝ) : Prop :=
  dotProduct q_c z = σ * dotProduct e0 z

/-- Outer-product (at-most-rank-1) hyperplane gauge shift `A + v (q_c - σ e0)ᵀ` preserving linear
action on the hyperplane `⟨q_c, z⟩ = σ ⟨e0, z⟩`. -/
def hyperplaneGaugeShift {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ)
    (v q_c e0 : Fin D → ℝ) (σ : ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  A + Matrix.of (fun i j => v i * (q_c j - σ * e0 j))

/-- Concrete `D = 2` homogeneous bias direction `e0_2 = ![1, 0]`. -/
def e0_2 : Fin 2 → ℝ := ![1, 0]

/-- Concrete `D = 2` control coordinate covector `qc_2 = ![0, 1]`. -/
def qc_2 : Fin 2 → ℝ := ![0, 1]

/-- Concrete `D = 2` collinearity-distorted identity on the slice `z 1 = -z 0`:
equals `![![1, 0], ![-1/2, 1/2]]`. -/
def naiveRidgeIdNeg : Matrix (Fin 2) (Fin 2) ℝ :=
  ![![1, 0], ![-1 / 2, 1 / 2]]

/-- Outer-product oblique control projector `P_c = u_c q_cᵀ` (rank 1 whenever `⟨q_c, u_c⟩ = 1`). -/
def ctrlProj {D : ℕ} (u_c q_c : Fin D → ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  Matrix.of (fun i j => u_c i * q_c j)

/-- Complementary oblique hyperplane projector `P_⊥ = I - u_c q_cᵀ`. -/
def perpProj {D : ℕ} (u_c q_c : Fin D → ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  1 - ctrlProj u_c q_c

/-- One-step ridge shrinkage ratio `κ / (n + κ)`. -/
def shrinkRatio (n κ : ℝ) : ℝ :=
  κ / (n + κ)

/-- Two-step effective shrinkage weight `shrinkRatio n κ₂ * shrinkRatio n κ₁`. -/
def twoStepWeight (n κ₁ κ₂ : ℝ) : ℝ :=
  shrinkRatio n κ₂ * shrinkRatio n κ₁

/-- Scalar ridge-shrunk estimator `(n * μ + κ * p₀) / (n + κ)` pulling `μ` toward prior `p₀`. -/
def ridgeEst (n κ μ p₀ : ℝ) : ℝ :=
  (n * μ + κ * p₀) / (n + κ)

/-- Discrete spin predicate `x ∈ {-1, +1}`. -/
def isSpin (x : ℝ) : Prop :=
  x = 1 ∨ x = -1

/-- Homogeneous 4D lift `[1, s₀, s₁, s₂]` of a 3-spin vector `s : Fin 3 → ℝ`. -/
def homSpin (s : Fin 3 → ℝ) : Fin 4 → ℝ :=
  ![1, s 0, s 1, s 2]

/-- Bilinear 3-spin `CNOT_01` (XOR) map `(s₀, s₁, s₂) ↦ (s₀, -(s₀ s₁), s₂)`. -/
def cnotSpin (s : Fin 3 → ℝ) : Fin 3 → ℝ :=
  ![s 0, -(s 0 * s 1), s 2]

/-- Homogeneous `D = 4` positive copy `s₁ ↦ +s₀` on `[1, s₀, s₁, s₂]` (identical to `copy01_4`). -/
def copyPos01_4 : Matrix (Fin 4) (Fin 4) ℝ :=
  copy01_4

/-- Homogeneous `D = 4` negated copy `s₁ ↦ -s₀` on `[1, s₀, s₁, s₂]`. -/
def copyNeg01_4 : Matrix (Fin 4) (Fin 4) ℝ :=
  ![![1, 0, 0, 0], ![0, 1, 0, 0], ![0, -1, 0, 0], ![0, 0, 0, 1]]

/-- Representation A of `CNOT_01` (control on `s₀`): reversible involution `flip1_4` if `s₀ = 1`,
identity `1` otherwise. -/
def cnotRepA (s : Fin 3 → ℝ) : Fin 4 → ℝ :=
  if s 0 = 1 then flip1_4.mulVec (homSpin s)
  else (1 : Matrix (Fin 4) (Fin 4) ℝ).mulVec (homSpin s)

/-- Representation B of `CNOT_01` (control on `s₁`): singular idempotent `copyNeg01_4` if `s₁ = 1`,
singular idempotent `copyPos01_4` otherwise. -/
def cnotRepB (s : Fin 3 → ℝ) : Fin 4 → ℝ :=
  if s 1 = 1 then copyNeg01_4.mulVec (homSpin s)
  else copyPos01_4.mulVec (homSpin s)

/-- Total 3-spin sum `s₀ + s₁ + s₂` (linear Hamming-weight invariant of `S_3`). -/
def spinSum (s : Fin 3 → ℝ) : ℝ :=
  s 0 + s 1 + s 2

/-- Concrete 3-spin witness `s* = ![1, 1, -1]` showing `CNOT_01` breaks `S_3` spin-sum conservation. -/
def cnotWitnessSpin : Fin 3 → ℝ :=
  ![1, 1, -1]

end CoreDefinitions

/-! ## Shared Matrix / Frobenius Helpers -/

section SharedHelpers

private lemma frobSq_nonneg_m30 {D : ℕ} (X : Matrix (Fin D) (Fin D) ℝ) :
    0 ≤ ZeroNNFrontier.frobSq X :=
  Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => sq_nonneg _

private lemma frobSq_eq_zero_iff_m30 {D : ℕ} (X : Matrix (Fin D) (Fin D) ℝ) :
    ZeroNNFrontier.frobSq X = 0 ↔ X = 0 := by
  constructor
  · intro h
    unfold ZeroNNFrontier.frobSq at h
    have hi : ∀ i ∈ (Finset.univ : Finset (Fin D)),
        ∑ j : Fin D, (X i j) ^ 2 = 0 :=
      (Finset.sum_eq_zero_iff_of_nonneg fun i _ =>
        Finset.sum_nonneg fun j _ => sq_nonneg _).mp h
    ext i j
    have hj : ∀ j' ∈ (Finset.univ : Finset (Fin D)), (X i j') ^ 2 = 0 :=
      (Finset.sum_eq_zero_iff_of_nonneg fun j' _ => sq_nonneg _).mp (hi i (Finset.mem_univ i))
    exact sq_eq_zero_iff.mp (hj j (Finset.mem_univ j))
  · intro h; subst h; unfold ZeroNNFrontier.frobSq; simp

private lemma frobSq_pos_iff_m30 {D : ℕ} (X : Matrix (Fin D) (Fin D) ℝ) :
    0 < ZeroNNFrontier.frobSq X ↔ X ≠ 0 := by
  constructor
  · intro hpos hzero
    rw [hzero, (frobSq_eq_zero_iff_m30 (0 : Matrix (Fin D) (Fin D) ℝ)).mpr rfl] at hpos
    exact lt_irrefl 0 hpos
  · intro hne
    have hnn := frobSq_nonneg_m30 X
    have hne0 : ZeroNNFrontier.frobSq X ≠ 0 := fun h => hne ((frobSq_eq_zero_iff_m30 X).mp h)
    exact lt_of_le_of_ne hnn (Ne.symm hne0)

private lemma frobSq_smul_m30 {D : ℕ} (c : ℝ) (X : Matrix (Fin D) (Fin D) ℝ) :
    ZeroNNFrontier.frobSq (c • X) = c ^ 2 * ZeroNNFrontier.frobSq X := by
  unfold ZeroNNFrontier.frobSq
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  simp only [Matrix.smul_apply, smul_eq_mul]
  ring

end SharedHelpers

/-! ## Part 1: Universal Linear-Average Shadow Illusion & Pythagorean Branch-Splitting -/

section Part1

private lemma balancedShadow_sub_one {D : ℕ} (U : Matrix (Fin D) (Fin D) ℝ) :
    balancedShadow U - 1 = (1 / 2 : ℝ) • (U - 1) := by
  ext i j
  simp only [balancedShadow, branchAvg, Matrix.sub_apply, Matrix.add_apply,
    Matrix.smul_apply, smul_eq_mul]
  ring

private lemma thm1_a_shadow_illusion :
    (∀ {D : ℕ} (U : Matrix (Fin D) (Fin D) ℝ),
      ZeroNNFrontier.frobSq (balancedShadow U - 1) =
        (1 / 4 : ℝ) * ZeroNNFrontier.frobSq (U - 1)) ∧
    (∀ {D : ℕ} (U : Matrix (Fin D) (Fin D) ℝ),
      U * U = 1 →
      balancedShadow U * balancedShadow U = balancedShadow U ∧
      idempDefect (balancedShadow U) = 0 ∧
      balancedShadow U * (U - 1) = 0) ∧
    (∀ {D : ℕ} (U : Matrix (Fin D) (Fin D) ℝ),
      U * U = 1 → U ≠ 1 →
      (balancedShadow U).det = 0 ∧
      ZeroNNFrontier.frobSq (balancedShadow U - 1) =
        (1 / 4 : ℝ) * ZeroNNFrontier.frobSq (U - 1) ∧
      0 < ZeroNNFrontier.frobSq (balancedShadow U - 1) ∧
      balancedShadow U ≠ 1) := by
  have hnorm : ∀ {D : ℕ} (U : Matrix (Fin D) (Fin D) ℝ),
      ZeroNNFrontier.frobSq (balancedShadow U - 1) =
        (1 / 4 : ℝ) * ZeroNNFrontier.frobSq (U - 1) := by
    intro D U
    rw [balancedShadow_sub_one, frobSq_smul_m30]
    norm_num
  have hidemp : ∀ {D : ℕ} (U : Matrix (Fin D) (Fin D) ℝ),
      U * U = 1 →
      balancedShadow U * balancedShadow U = balancedShadow U ∧
      idempDefect (balancedShadow U) = 0 ∧
      balancedShadow U * (U - 1) = 0 := by
    intro D U hU
    have hhalf : (1 : ℝ) - 1 / 2 = 1 / 2 := by norm_num
    have hPdef : balancedShadow U = (1 / 2 : ℝ) • U + (1 / 2 : ℝ) • (1 : Matrix (Fin D) (Fin D) ℝ) := by
      unfold balancedShadow branchAvg
      rw [hhalf]
    have hPP : balancedShadow U * balancedShadow U = balancedShadow U := by
      rw [hPdef]
      calc ((1 / 2 : ℝ) • U + (1 / 2 : ℝ) • 1) * ((1 / 2 : ℝ) • U + (1 / 2 : ℝ) • 1)
          = (1 / 4 : ℝ) • (U * U) + (1 / 4 : ℝ) • U + (1 / 4 : ℝ) • U + (1 / 4 : ℝ) • 1 := by
              simp only [Matrix.add_mul, Matrix.mul_add, Matrix.smul_mul, Matrix.mul_smul,
                smul_add, smul_smul, Matrix.one_mul, Matrix.mul_one]
              norm_num
              abel
        _ = (1 / 4 : ℝ) • 1 + (1 / 4 : ℝ) • U + (1 / 4 : ℝ) • U + (1 / 4 : ℝ) • 1 := by rw [hU]
        _ = (1 / 2 : ℝ) • U + (1 / 2 : ℝ) • 1 := by
              ext i j
              simp only [Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
              ring
    have hdef : idempDefect (balancedShadow U) = 0 := by
      unfold idempDefect
      rw [hPP, sub_self, (frobSq_eq_zero_iff_m30 _).mpr rfl]
    have hann : balancedShadow U * (U - 1) = 0 := by
      rw [hPdef]
      calc ((1 / 2 : ℝ) • U + (1 / 2 : ℝ) • 1) * (U - 1)
          = (1 / 2 : ℝ) • (U * U) - (1 / 2 : ℝ) • U + (1 / 2 : ℝ) • U - (1 / 2 : ℝ) • 1 := by
              simp only [Matrix.add_mul, Matrix.mul_sub, Matrix.smul_mul, Matrix.mul_one,
                Matrix.one_mul]
              abel
        _ = (1 / 2 : ℝ) • 1 - (1 / 2 : ℝ) • U + (1 / 2 : ℝ) • U - (1 / 2 : ℝ) • 1 := by rw [hU]
        _ = 0 := by abel
    exact ⟨hPP, hdef, hann⟩
  refine ⟨hnorm, hidemp, ?_⟩
  intro D U hU hne
  have hann : balancedShadow U * (U - 1) = 0 := (hidemp U hU).2.2
  have hdet : (balancedShadow U).det = 0 := by
    by_contra hdet_ne
    have hunit : IsUnit (balancedShadow U).det := isUnit_iff_ne_zero.mpr hdet_ne
    have hmul : (balancedShadow U)⁻¹ * balancedShadow U = 1 :=
      Matrix.nonsing_inv_mul (balancedShadow U) hunit
    have hsub0 : U - 1 = 0 := by
      calc U - 1 = 1 * (U - 1) := (Matrix.one_mul _).symm
        _ = ((balancedShadow U)⁻¹ * balancedShadow U) * (U - 1) := by rw [hmul]
        _ = (balancedShadow U)⁻¹ * (balancedShadow U * (U - 1)) := Matrix.mul_assoc _ _ _
        _ = (balancedShadow U)⁻¹ * 0 := by rw [hann]
        _ = 0 := Matrix.mul_zero _
    exact hne (sub_eq_zero.mp hsub0)
  have hposU : 0 < ZeroNNFrontier.frobSq (U - 1) :=
    (frobSq_pos_iff_m30 (U - 1)).mpr (sub_ne_zero.mpr hne)
  have hposP : 0 < ZeroNNFrontier.frobSq (balancedShadow U - 1) := by
    rw [hnorm U]
    linarith
  have hneP : balancedShadow U ≠ 1 := by
    intro hP1
    rw [hP1, sub_self, (frobSq_eq_zero_iff_m30 _).mpr rfl] at hposP
    exact lt_irrefl 0 hposP
  exact ⟨hdet, hnorm U, hposP, hneP⟩

private lemma thm1_b_pythagorean_branch_split :
    (∀ {D : ℕ} (w : ℝ) (A_pos A_neg : Matrix (Fin D) (Fin D) ℝ),
      branchSplitEnergy w A_pos A_neg =
        w * (1 - w) * ZeroNNFrontier.frobSq (A_pos - A_neg)) ∧
    (∀ {D : ℕ} (w : ℝ) (A_pos A_neg B : Matrix (Fin D) (Fin D) ℝ),
      w * ZeroNNFrontier.frobSq (A_pos - B) + (1 - w) * ZeroNNFrontier.frobSq (A_neg - B) =
        branchSplitEnergy w A_pos A_neg +
          ZeroNNFrontier.frobSq (branchAvg w A_pos A_neg - B)) ∧
    (∀ {D : ℕ} (w : ℝ) (A_pos A_neg : Matrix (Fin D) (Fin D) ℝ),
      0 < w → w < 1 →
      0 ≤ branchSplitEnergy w A_pos A_neg ∧
      (branchSplitEnergy w A_pos A_neg = 0 ↔ A_pos = A_neg) ∧
      (A_pos ≠ A_neg → 0 < branchSplitEnergy w A_pos A_neg)) ∧
    (∀ {D : ℕ} (U : Matrix (Fin D) (Fin D) ℝ),
      branchSplitEnergy (1 / 2) U 1 = (1 / 4 : ℝ) * ZeroNNFrontier.frobSq (U - 1) ∧
      (U ≠ 1 → 0 < branchSplitEnergy (1 / 2) U 1)) := by
  have hclosed : ∀ {D : ℕ} (w : ℝ) (A_pos A_neg : Matrix (Fin D) (Fin D) ℝ),
      branchSplitEnergy w A_pos A_neg =
        w * (1 - w) * ZeroNNFrontier.frobSq (A_pos - A_neg) := by
    intro D w A_pos A_neg
    have h1 : A_pos - branchAvg w A_pos A_neg = (1 - w) • (A_pos - A_neg) := by
      ext i j
      simp only [branchAvg, Matrix.sub_apply, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
      ring
    have h2 : A_neg - branchAvg w A_pos A_neg = (-w) • (A_pos - A_neg) := by
      ext i j
      simp only [branchAvg, Matrix.sub_apply, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
      ring
    unfold branchSplitEnergy
    rw [h1, h2, frobSq_smul_m30, frobSq_smul_m30]
    ring
  have hpyth : ∀ {D : ℕ} (w : ℝ) (A_pos A_neg B : Matrix (Fin D) (Fin D) ℝ),
      w * ZeroNNFrontier.frobSq (A_pos - B) + (1 - w) * ZeroNNFrontier.frobSq (A_neg - B) =
        branchSplitEnergy w A_pos A_neg +
          ZeroNNFrontier.frobSq (branchAvg w A_pos A_neg - B) := by
    intro D w A_pos A_neg B
    rw [hclosed]
    unfold ZeroNNFrontier.frobSq
    simp only [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    simp only [branchAvg, Matrix.sub_apply, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
    ring
  have hsep : ∀ {D : ℕ} (w : ℝ) (A_pos A_neg : Matrix (Fin D) (Fin D) ℝ),
      0 < w → w < 1 →
      0 ≤ branchSplitEnergy w A_pos A_neg ∧
      (branchSplitEnergy w A_pos A_neg = 0 ↔ A_pos = A_neg) ∧
      (A_pos ≠ A_neg → 0 < branchSplitEnergy w A_pos A_neg) := by
    intro D w A_pos A_neg hw0 hw1
    have hprod_pos : 0 < w * (1 - w) := mul_pos hw0 (sub_pos.mpr hw1)
    rw [hclosed]
    refine ⟨mul_nonneg (le_of_lt hprod_pos) (frobSq_nonneg_m30 _), ?_, ?_⟩
    · constructor
      · intro h0
        rcases mul_eq_zero.mp h0 with hp | hf
        · exact absurd hp (ne_of_gt hprod_pos)
        · exact sub_eq_zero.mp ((frobSq_eq_zero_iff_m30 _).mp hf)
      · intro heq
        rw [heq, sub_self, (frobSq_eq_zero_iff_m30 _).mpr rfl, mul_zero]
    · intro hne
      exact mul_pos hprod_pos ((frobSq_pos_iff_m30 _).mpr (sub_ne_zero.mpr hne))
  have hbal : ∀ {D : ℕ} (U : Matrix (Fin D) (Fin D) ℝ),
      branchSplitEnergy (1 / 2) U 1 = (1 / 4 : ℝ) * ZeroNNFrontier.frobSq (U - 1) ∧
      (U ≠ 1 → 0 < branchSplitEnergy (1 / 2) U 1) := by
    intro D U
    have h1 : branchSplitEnergy (1 / 2) U 1 = (1 / 4 : ℝ) * ZeroNNFrontier.frobSq (U - 1) := by
      rw [hclosed]
      norm_num
    refine ⟨h1, fun hne => ?_⟩
    rw [h1]
    have hpos := (frobSq_pos_iff_m30 (U - 1)).mpr (sub_ne_zero.mpr hne)
    linarith
  exact ⟨hclosed, hpyth, hsep, hbal⟩

private lemma thm1_c_cnot_vs_copy_witness :
    flip1_4 * flip1_4 = 1 ∧
    flip1_4 ≠ 1 ∧
    cnotShadow_4 = ![![1, 0, 0, 0], ![0, 1, 0, 0], ![0, 0, 0, 0], ![0, 0, 0, 1]] ∧
    idempDefect cnotShadow_4 = 0 ∧
    cnotShadow_4.det = 0 ∧
    ZeroNNFrontier.frobSq (cnotShadow_4 - 1) = 1 ∧
    0 < ZeroNNFrontier.frobSq (cnotShadow_4 - 1) ∧
    idempDefect copy01_4 = 0 ∧
    copy01_4.det = 0 ∧
    ZeroNNFrontier.frobSq (copy01_4 - 1) = 2 ∧
    0 < ZeroNNFrontier.frobSq (copy01_4 - 1) ∧
    branchSplitEnergy (1 / 2) flip1_4 1 = 1 ∧
    0 < branchSplitEnergy (1 / 2) flip1_4 1 ∧
    branchSplitEnergy (1 / 2) copy01_4 copy01_4 = 0 := by
  have hflip_sq : flip1_4 * flip1_4 = 1 := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [flip1_4, Matrix.mul_apply, Fin.sum_univ_four]
  have hflip_ne1 : flip1_4 ≠ 1 := by
    intro h
    have h22 := congr_fun (congr_fun h 2) 2
    simp [flip1_4] at h22
    norm_num at h22
  have hshadow_eq :
      cnotShadow_4 = ![![1, 0, 0, 0], ![0, 1, 0, 0], ![0, 0, 0, 0], ![0, 0, 0, 1]] := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [cnotShadow_4, balancedShadow, branchAvg, flip1_4]
    all_goals norm_num
  have hshadow_idemp : idempDefect cnotShadow_4 = 0 :=
    (thm1_a_shadow_illusion.2.1 flip1_4 hflip_sq).2.1
  have hshadow_det : cnotShadow_4.det = 0 :=
    (thm1_a_shadow_illusion.2.2 flip1_4 hflip_sq hflip_ne1).1
  have hflip_frob : ZeroNNFrontier.frobSq (flip1_4 - 1) = 4 := by
    unfold ZeroNNFrontier.frobSq
    simp [flip1_4, Fin.sum_univ_four]
    norm_num
  have hshadow_frob : ZeroNNFrontier.frobSq (cnotShadow_4 - 1) = 1 := by
    unfold cnotShadow_4
    rw [thm1_a_shadow_illusion.1 flip1_4, hflip_frob]
    norm_num
  have hcopy_sq : copy01_4 * copy01_4 = copy01_4 := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [copy01_4, Matrix.mul_apply, Fin.sum_univ_four]
  have hcopy_idemp : idempDefect copy01_4 = 0 := by
    unfold idempDefect
    rw [hcopy_sq, sub_self, (frobSq_eq_zero_iff_m30 _).mpr rfl]
  have hcopy_det : copy01_4.det = 0 := by
    apply Matrix.det_eq_zero_of_column_eq_zero (2 : Fin 4)
    intro i; fin_cases i <;> simp [copy01_4]
  have hcopy_frob : ZeroNNFrontier.frobSq (copy01_4 - 1) = 2 := by
    unfold ZeroNNFrontier.frobSq
    simp [copy01_4, Fin.sum_univ_four]
    norm_num
  have hsplit_cnot : branchSplitEnergy (1 / 2) flip1_4 1 = 1 := by
    rw [(thm1_b_pythagorean_branch_split.2.2.2 flip1_4).1, hflip_frob]
    norm_num
  have hsplit_copy : branchSplitEnergy (1 / 2) copy01_4 copy01_4 = 0 := by
    rw [thm1_b_pythagorean_branch_split.1, sub_self, (frobSq_eq_zero_iff_m30 _).mpr rfl, mul_zero]
  refine ⟨hflip_sq, hflip_ne1, hshadow_eq, hshadow_idemp, hshadow_det, hshadow_frob, ?_,
    hcopy_idemp, hcopy_det, hcopy_frob, ?_, hsplit_cnot, ?_, hsplit_copy⟩ <;> linarith

/-- **THEOREM 1 (`root := .mathematics`):**
Universal Linear-Average Shadow Illusion & Frobenius Operator-Space Pythagorean Branch-Splitting Law:
1. **(1a) Universal Linear-Average Shadow Illusion (Arbitrary `D : ℕ`):**
   Proves `frobSq (balancedShadow U - 1) = (1 / 4) * frobSq (U - 1)` for all `U`; proves every
   involution `U * U = 1` has an idempotent balanced shadow `P := balancedShadow U` (`P * P = P`,
   `idempDefect P = 0`, `P * (U - 1) = 0`); and proves every non-identity involution
   (`U * U = 1 ∧ U ≠ 1`) has a singular, non-identity shadow (`P.det = 0`,
   `0 < frobSq (P - 1)`, `P ≠ 1`).
2. **(1b) Exact Frobenius Operator-Space Pythagorean Branch-Splitting Law (Arbitrary `D : ℕ`, `w : ℝ`):**
   Proves `branchSplitEnergy w A_pos A_neg = w * (1 - w) * frobSq (A_pos - A_neg)`, the exact
   Frobenius operator-space Pythagorean variance decomposition against any linear operator `B`,
   exact zero/positivity separation for `w ∈ (0, 1)`, and
   `branchSplitEnergy (1 / 2) U 1 = (1 / 4) * frobSq (U - 1) > 0` for every `U ≠ 1`.
3. **(1c) Concrete `D = 4` Witness (`CNOT_01` Shadow vs. Linear Idempotent `COPY01`):**
   Both `cnotShadow_4` (`diag(1, 1, 0, 1)`) and `copy01_4` satisfy `idempDefect = 0`, `det = 0`,
   and `frobSq (M - 1) > 0` (`1` and `2`), YET `branchSplitEnergy (1 / 2) flip1_4 1 = 1 > 0`
   while `branchSplitEnergy (1 / 2) copy01_4 copy01_4 = 0`. -/
theorem linear_average_shadow_illusion_and_pythagorean_state_branch_splitting :
    -- (1a) Universal Linear-Average Shadow Illusion (arbitrary D : ℕ)
    ((∀ {D : ℕ} (U : Matrix (Fin D) (Fin D) ℝ),
        ZeroNNFrontier.frobSq (balancedShadow U - 1) =
          (1 / 4 : ℝ) * ZeroNNFrontier.frobSq (U - 1)) ∧
     (∀ {D : ℕ} (U : Matrix (Fin D) (Fin D) ℝ),
        U * U = 1 →
        balancedShadow U * balancedShadow U = balancedShadow U ∧
        idempDefect (balancedShadow U) = 0 ∧
        balancedShadow U * (U - 1) = 0) ∧
     (∀ {D : ℕ} (U : Matrix (Fin D) (Fin D) ℝ),
        U * U = 1 → U ≠ 1 →
        (balancedShadow U).det = 0 ∧
        ZeroNNFrontier.frobSq (balancedShadow U - 1) =
          (1 / 4 : ℝ) * ZeroNNFrontier.frobSq (U - 1) ∧
        0 < ZeroNNFrontier.frobSq (balancedShadow U - 1) ∧
        balancedShadow U ≠ 1)) ∧
    -- (1b) Exact State-Space Pythagorean Branch-Splitting Law (arbitrary D : ℕ, w : ℝ)
    ((∀ {D : ℕ} (w : ℝ) (A_pos A_neg : Matrix (Fin D) (Fin D) ℝ),
        branchSplitEnergy w A_pos A_neg =
          w * (1 - w) * ZeroNNFrontier.frobSq (A_pos - A_neg)) ∧
     (∀ {D : ℕ} (w : ℝ) (A_pos A_neg B : Matrix (Fin D) (Fin D) ℝ),
        w * ZeroNNFrontier.frobSq (A_pos - B) + (1 - w) * ZeroNNFrontier.frobSq (A_neg - B) =
          branchSplitEnergy w A_pos A_neg +
            ZeroNNFrontier.frobSq (branchAvg w A_pos A_neg - B)) ∧
     (∀ {D : ℕ} (w : ℝ) (A_pos A_neg : Matrix (Fin D) (Fin D) ℝ),
        0 < w → w < 1 →
        0 ≤ branchSplitEnergy w A_pos A_neg ∧
        (branchSplitEnergy w A_pos A_neg = 0 ↔ A_pos = A_neg) ∧
        (A_pos ≠ A_neg → 0 < branchSplitEnergy w A_pos A_neg)) ∧
     (∀ {D : ℕ} (U : Matrix (Fin D) (Fin D) ℝ),
        branchSplitEnergy (1 / 2) U 1 = (1 / 4 : ℝ) * ZeroNNFrontier.frobSq (U - 1) ∧
        (U ≠ 1 → 0 < branchSplitEnergy (1 / 2) U 1))) ∧
    -- (1c) Concrete D = 4 witness: CNOT_01 shadow vs linear idempotent COPY01
    (flip1_4 * flip1_4 = 1 ∧
     flip1_4 ≠ 1 ∧
     cnotShadow_4 = ![![1, 0, 0, 0], ![0, 1, 0, 0], ![0, 0, 0, 0], ![0, 0, 0, 1]] ∧
     idempDefect cnotShadow_4 = 0 ∧
     cnotShadow_4.det = 0 ∧
     ZeroNNFrontier.frobSq (cnotShadow_4 - 1) = 1 ∧
     0 < ZeroNNFrontier.frobSq (cnotShadow_4 - 1) ∧
     idempDefect copy01_4 = 0 ∧
     copy01_4.det = 0 ∧
     ZeroNNFrontier.frobSq (copy01_4 - 1) = 2 ∧
     0 < ZeroNNFrontier.frobSq (copy01_4 - 1) ∧
     branchSplitEnergy (1 / 2) flip1_4 1 = 1 ∧
     0 < branchSplitEnergy (1 / 2) flip1_4 1 ∧
     branchSplitEnergy (1 / 2) copy01_4 copy01_4 = 0) :=
  ⟨thm1_a_shadow_illusion, thm1_b_pythagorean_branch_split, thm1_c_cnot_vs_copy_witness⟩

end Part1

/-! ## Part 2: Hyperplane Gauge Collinearity & Canonical `GL(D)` Projection Algebra -/

section Part2

private lemma thm2_a_hyperplane_gauge_equiv :
    ∀ {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ) (v q_c e0 z : Fin D → ℝ) (σ : ℝ),
      onBranchHyperplane q_c e0 σ z →
      (hyperplaneGaugeShift A v q_c e0 σ).mulVec z = A.mulVec z := by
  intro D A v q_c e0 z σ hz
  unfold hyperplaneGaugeShift
  rw [Matrix.add_mulVec]
  ext i
  simp only [Pi.add_apply, Matrix.mulVec, dotProduct, Matrix.of_apply]
  have hzero : ∑ j : Fin D, v i * (q_c j - σ * e0 j) * z j = 0 := by
    calc ∑ j : Fin D, v i * (q_c j - σ * e0 j) * z j
        = v i * ∑ j : Fin D, (q_c j * z j - σ * (e0 j * z j)) := by
            rw [Finset.mul_sum]
            refine Finset.sum_congr rfl fun j _ => ?_
            ring
      _ = v i * ((∑ j : Fin D, q_c j * z j) - σ * (∑ j : Fin D, e0 j * z j)) := by
            rw [Finset.sum_sub_distrib, ← Finset.mul_sum]
      _ = v i * (dotProduct q_c z - σ * dotProduct e0 z) := rfl
      _ = v i * 0 := by rw [hz, sub_self]
      _ = 0 := mul_zero _
  rw [hzero, add_zero]

private lemma thm2_b_naive_ridge_obstruction :
    naiveRidgeIdNeg =
      hyperplaneGaugeShift (1 : Matrix (Fin 2) (Fin 2) ℝ) ![0, -1 / 2] qc_2 e0_2 (-1) ∧
    (∀ z : Fin 2 → ℝ, onBranchHyperplane qc_2 e0_2 (-1) z ↔ z 1 = -z 0) ∧
    (∀ z : Fin 2 → ℝ, z 1 = -z 0 → naiveRidgeIdNeg.mulVec z = z) ∧
    ZeroNNFrontier.frobSq (naiveRidgeIdNeg - 1) = 1 / 2 ∧
    naiveRidgeIdNeg.det = 1 / 2 ∧
    involutionDefect naiveRidgeIdNeg = 9 / 8 ∧
    idempDefect naiveRidgeIdNeg = 1 / 8 ∧
    idempDefect naiveRidgeIdNeg < involutionDefect naiveRidgeIdNeg := by
  have hshift :
      naiveRidgeIdNeg =
        hyperplaneGaugeShift (1 : Matrix (Fin 2) (Fin 2) ℝ) ![0, -1 / 2] qc_2 e0_2 (-1) := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [naiveRidgeIdNeg, hyperplaneGaugeShift, qc_2, e0_2]
    all_goals norm_num
  have hhyp : ∀ z : Fin 2 → ℝ, onBranchHyperplane qc_2 e0_2 (-1) z ↔ z 1 = -z 0 := by
    intro z
    unfold onBranchHyperplane
    simp [qc_2, e0_2, dotProduct, Fin.sum_univ_two]
  have hact : ∀ z : Fin 2 → ℝ, z 1 = -z 0 → naiveRidgeIdNeg.mulVec z = z := by
    intro z hz
    rw [hshift, thm2_a_hyperplane_gauge_equiv _ _ _ _ _ _ ((hhyp z).mpr hz), Matrix.one_mulVec]
  have hfrob : ZeroNNFrontier.frobSq (naiveRidgeIdNeg - 1) = 1 / 2 := by
    unfold ZeroNNFrontier.frobSq
    simp [naiveRidgeIdNeg, Fin.sum_univ_two]
    norm_num
  have hdet : naiveRidgeIdNeg.det = 1 / 2 := by
    rw [Matrix.det_fin_two]
    simp [naiveRidgeIdNeg]
  have hsq : naiveRidgeIdNeg * naiveRidgeIdNeg = ![![1, 0], ![-3 / 4, 1 / 4]] := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [naiveRidgeIdNeg, Matrix.mul_apply, Fin.sum_univ_two] <;> norm_num
  have hinv : involutionDefect naiveRidgeIdNeg = 9 / 8 := by
    unfold involutionDefect ZeroNNFrontier.frobSq
    rw [hsq]
    simp [Fin.sum_univ_two]
    norm_num
  have hidemp : idempDefect naiveRidgeIdNeg = 1 / 8 := by
    unfold idempDefect ZeroNNFrontier.frobSq
    rw [hsq]
    simp [naiveRidgeIdNeg, Fin.sum_univ_two]
    norm_num
  have hlt : idempDefect naiveRidgeIdNeg < involutionDefect naiveRidgeIdNeg := by
    rw [hidemp, hinv]
    norm_num
  exact ⟨hshift, hhyp, hact, hfrob, hdet, hinv, hidemp, hlt⟩

private lemma thm2_c_canonical_projection_algebra :
    (∀ {D : ℕ} (u_c q_c : Fin D → ℝ),
      dotProduct q_c u_c = 1 →
      let P_c := ctrlProj u_c q_c
      let P_perp := perpProj u_c q_c
      P_c * P_c = P_c ∧
      P_perp * P_perp = P_perp ∧
      P_c * P_perp = 0 ∧
      P_perp * P_c = 0 ∧
      P_c ≠ 0 ∧
      (∀ z : Fin D → ℝ, dotProduct q_c (P_perp.mulVec z) = 0)) ∧
    (∀ {D : ℕ} (u_c q_c : Fin D → ℝ) (A_perp : Matrix (Fin D) (Fin D) ℝ) (α : ℝ),
      dotProduct q_c u_c = 1 →
      ctrlProj u_c q_c * A_perp = 0 →
      A_perp * ctrlProj u_c q_c = 0 →
      let P_c := ctrlProj u_c q_c
      let P_perp := perpProj u_c q_c
      let A_canon := A_perp + α • P_c
      A_canon * A_canon = A_perp * A_perp + (α * α) • P_c ∧
      (A_canon * A_canon = 1 ↔ A_perp * A_perp = P_perp ∧ α * α = 1) ∧
      (A_canon * A_canon = A_canon ↔ A_perp * A_perp = A_perp ∧ α * α = α)) ∧
    (∀ {D : ℕ} (u_c q_c : Fin D → ℝ) (G G_inv : Matrix (Fin D) (Fin D) ℝ),
      dotProduct q_c u_c = 1 →
      G * G_inv = 1 →
      let u' := G.mulVec u_c
      let q' := G_invᵀ.mulVec q_c
      dotProduct q' u' = 1 ∧
      ctrlProj u' q' = G * ctrlProj u_c q_c * G_inv ∧
      perpProj u' q' = G * perpProj u_c q_c * G_inv) := by
  have htrace_Pc : ∀ {D : ℕ} (u_c q_c : Fin D → ℝ),
      dotProduct q_c u_c = 1 → Matrix.trace (ctrlProj u_c q_c) = 1 := by
    intro D u_c q_c hdual
    calc Matrix.trace (ctrlProj u_c q_c)
        = ∑ i : Fin D, u_c i * q_c i := rfl
      _ = ∑ i : Fin D, q_c i * u_c i := Finset.sum_congr rfl fun i _ => mul_comm _ _
      _ = dotProduct q_c u_c := rfl
      _ = 1 := hdual
  have hPc_sq : ∀ {D : ℕ} (u_c q_c : Fin D → ℝ),
      dotProduct q_c u_c = 1 → ctrlProj u_c q_c * ctrlProj u_c q_c = ctrlProj u_c q_c := by
    intro D u_c q_c hdual
    ext i j
    simp only [ctrlProj, Matrix.mul_apply, Matrix.of_apply]
    calc ∑ k : Fin D, (u_c i * q_c k) * (u_c k * q_c j)
        = u_c i * (∑ k : Fin D, q_c k * u_c k) * q_c j := by
            rw [Finset.mul_sum, Finset.sum_mul]
            refine Finset.sum_congr rfl fun k _ => ?_
            ring
      _ = u_c i * dotProduct q_c u_c * q_c j := rfl
      _ = u_c i * q_c j := by rw [hdual, mul_one]
  have hproj : ∀ {D : ℕ} (u_c q_c : Fin D → ℝ),
      dotProduct q_c u_c = 1 →
      let P_c := ctrlProj u_c q_c
      let P_perp := perpProj u_c q_c
      P_c * P_c = P_c ∧
      P_perp * P_perp = P_perp ∧
      P_c * P_perp = 0 ∧
      P_perp * P_c = 0 ∧
      P_c ≠ 0 ∧
      (∀ z : Fin D → ℝ, dotProduct q_c (P_perp.mulVec z) = 0) := by
    intro D u_c q_c hdual
    dsimp only
    have h1 : ctrlProj u_c q_c * ctrlProj u_c q_c = ctrlProj u_c q_c := hPc_sq u_c q_c hdual
    have h2 : perpProj u_c q_c * perpProj u_c q_c = perpProj u_c q_c := by
      unfold perpProj
      simp only [Matrix.sub_mul, Matrix.mul_sub, Matrix.one_mul, Matrix.mul_one, h1]
      abel
    have h3 : ctrlProj u_c q_c * perpProj u_c q_c = 0 := by
      unfold perpProj
      rw [Matrix.mul_sub, Matrix.mul_one, h1, sub_self]
    have h4 : perpProj u_c q_c * ctrlProj u_c q_c = 0 := by
      unfold perpProj
      rw [Matrix.sub_mul, Matrix.one_mul, h1, sub_self]
    have h5 : ctrlProj u_c q_c ≠ 0 := by
      intro h0
      have ht := htrace_Pc u_c q_c hdual
      rw [h0, Matrix.trace_zero] at ht
      exact zero_ne_one ht
    have h6 : ∀ z : Fin D → ℝ, dotProduct q_c ((perpProj u_c q_c).mulVec z) = 0 := by
      intro z
      have hPc_z : dotProduct q_c ((ctrlProj u_c q_c).mulVec z) = dotProduct q_c z := by
        calc dotProduct q_c ((ctrlProj u_c q_c).mulVec z)
            = ∑ i : Fin D, q_c i * ∑ j : Fin D, u_c i * q_c j * z j := rfl
          _ = ∑ i : Fin D, (q_c i * u_c i) * ∑ j : Fin D, q_c j * z j := by
                refine Finset.sum_congr rfl fun i _ => ?_
                rw [Finset.mul_sum, Finset.mul_sum]
                refine Finset.sum_congr rfl fun j _ => ?_
                ring
          _ = (∑ i : Fin D, q_c i * u_c i) * ∑ j : Fin D, q_c j * z j :=
                (Finset.sum_mul _ _ _).symm
          _ = dotProduct q_c u_c * dotProduct q_c z := rfl
          _ = dotProduct q_c z := by rw [hdual, one_mul]
      unfold perpProj
      rw [Matrix.sub_mulVec, Matrix.one_mulVec, dotProduct_sub, hPc_z, sub_self]
    exact ⟨h1, h2, h3, h4, h5, h6⟩
  have hlift : ∀ {D : ℕ} (u_c q_c : Fin D → ℝ) (A_perp : Matrix (Fin D) (Fin D) ℝ) (α : ℝ),
      dotProduct q_c u_c = 1 →
      ctrlProj u_c q_c * A_perp = 0 →
      A_perp * ctrlProj u_c q_c = 0 →
      let P_c := ctrlProj u_c q_c
      let P_perp := perpProj u_c q_c
      let A_canon := A_perp + α • P_c
      A_canon * A_canon = A_perp * A_perp + (α * α) • P_c ∧
      (A_canon * A_canon = 1 ↔ A_perp * A_perp = P_perp ∧ α * α = 1) ∧
      (A_canon * A_canon = A_canon ↔ A_perp * A_perp = A_perp ∧ α * α = α) := by
    intro D u_c q_c A_perp α hdual hPA hAP
    dsimp only
    set P_c := ctrlProj u_c q_c
    set P_perp := perpProj u_c q_c
    set A_canon := A_perp + α • P_c
    have hPc2 : P_c * P_c = P_c := hPc_sq u_c q_c hdual
    have htr1 : Matrix.trace P_c = 1 := htrace_Pc u_c q_c hdual
    have hsq : A_canon * A_canon = A_perp * A_perp + (α * α) • P_c := by
      dsimp only [A_canon]
      calc (A_perp + α • P_c) * (A_perp + α • P_c)
          = A_perp * A_perp + α • (A_perp * P_c) + α • (P_c * A_perp) +
              (α * α) • (P_c * P_c) := by
              simp only [Matrix.add_mul, Matrix.mul_add, Matrix.smul_mul, Matrix.mul_smul,
                smul_add, smul_smul]
              abel
        _ = A_perp * A_perp + (α * α) • P_c := by
              rw [hAP, hPA, hPc2, smul_zero, add_zero, add_zero]
    have hscalar_extract : ∀ c : ℝ, c • P_c = 0 → c = 0 := by
      intro c hc
      have ht := congr_arg Matrix.trace hc
      rw [Matrix.trace_smul, Matrix.trace_zero, htr1, smul_eq_mul, mul_one] at ht
      exact ht
    have hinv_iff : A_canon * A_canon = 1 ↔ A_perp * A_perp = P_perp ∧ α * α = 1 := by
      rw [hsq]
      constructor
      · intro h1
        have hleft := congr_arg (fun X => P_c * X) h1
        rw [Matrix.mul_add, ← Matrix.mul_assoc, hPA, Matrix.zero_mul, zero_add,
          Matrix.mul_smul, hPc2, Matrix.mul_one] at hleft
        have hsub0 : (α * α - 1) • P_c = 0 := by
          rw [sub_smul, one_smul, hleft, sub_self]
        have hα : α * α = 1 := sub_eq_zero.mp (hscalar_extract _ hsub0)
        rw [hα, one_smul] at h1
        have hAp : A_perp * A_perp = P_perp := by
          unfold P_perp perpProj
          exact eq_sub_of_add_eq h1
        exact ⟨hAp, hα⟩
      · rintro ⟨hAp, hα⟩
        rw [hAp, hα, one_smul]
        unfold P_perp perpProj
        exact sub_add_cancel 1 P_c
    have hidemp_iff : A_canon * A_canon = A_canon ↔ A_perp * A_perp = A_perp ∧ α * α = α := by
      rw [hsq]
      dsimp only [A_canon]
      constructor
      · intro h1
        have hleft := congr_arg (fun X => P_c * X) h1
        rw [Matrix.mul_add, Matrix.mul_add, ← Matrix.mul_assoc, hPA, Matrix.zero_mul,
          zero_add, zero_add, Matrix.mul_smul, Matrix.mul_smul, hPc2] at hleft
        have hsub0 : (α * α - α) • P_c = 0 := by
          rw [sub_smul, hleft, sub_self]
        have hα : α * α = α := sub_eq_zero.mp (hscalar_extract _ hsub0)
        rw [hα] at h1
        exact ⟨add_right_cancel h1, hα⟩
      · rintro ⟨hAp, hα⟩
        rw [hAp, hα]
    exact ⟨hsq, hinv_iff, hidemp_iff⟩
  have hequiv : ∀ {D : ℕ} (u_c q_c : Fin D → ℝ) (G G_inv : Matrix (Fin D) (Fin D) ℝ),
      dotProduct q_c u_c = 1 →
      G * G_inv = 1 →
      let u' := G.mulVec u_c
      let q' := G_invᵀ.mulVec q_c
      dotProduct q' u' = 1 ∧
      ctrlProj u' q' = G * ctrlProj u_c q_c * G_inv ∧
      perpProj u' q' = G * perpProj u_c q_c * G_inv := by
    intro D u_c q_c G G_inv hdual hG
    dsimp only
    have hG_inv : G_inv * G = 1 := mul_eq_one_comm.mp hG
    have hdot' : dotProduct (G_invᵀ.mulVec q_c) (G.mulVec u_c) = 1 := by
      rw [Matrix.dotProduct_mulVec, Matrix.mulVec_transpose, Matrix.vecMul_vecMul, hG_inv,
        Matrix.vecMul_one, hdual]
    have hctrl' : ctrlProj (G.mulVec u_c) (G_invᵀ.mulVec q_c) = G * ctrlProj u_c q_c * G_inv := by
      ext i j
      simp only [ctrlProj, Matrix.of_apply, Matrix.mulVec, dotProduct, Matrix.mul_apply,
        Matrix.transpose_apply]
      calc (∑ k : Fin D, G i k * u_c k) * (∑ l : Fin D, G_inv l j * q_c l)
          = ∑ l : Fin D, (∑ k : Fin D, G i k * u_c k) * (G_inv l j * q_c l) :=
              Finset.mul_sum _ _ _
        _ = ∑ l : Fin D, (∑ k : Fin D, G i k * (u_c k * q_c l)) * G_inv l j := by
              refine Finset.sum_congr rfl fun l _ => ?_
              rw [Finset.sum_mul, Finset.sum_mul]
              refine Finset.sum_congr rfl fun k _ => ?_
              ring
    have hperp' : perpProj (G.mulVec u_c) (G_invᵀ.mulVec q_c) = G * perpProj u_c q_c * G_inv := by
      unfold perpProj
      rw [hctrl', Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_one, hG]
    exact ⟨hdot', hctrl', hperp'⟩
  exact ⟨hproj, hlift, hequiv⟩

/-- **THEOREM 2 (`root := .mathematics`):**
Hyperplane Gauge Collinearity Obstruction & `GL(D)` Oblique Projection Algebra:
1. **(2a) Exact Hyperplane Gauge Equivalence (Arbitrary `D : ℕ`):**
   Every outer-product hyperplane gauge shift `A + v (q_c - σ e0)ᵀ` agrees identically with `A` on
   every vector `z` satisfying `onBranchHyperplane q_c e0 σ z` (`⟨q_c, z⟩ = σ ⟨e0, z⟩`).
2. **(2b) Concrete `D = 2` Collinearity-Distortion Obstruction:**
   `naiveRidgeIdNeg = ![![1, 0], ![-1/2, 1/2]]` is an exact hyperplane gauge shift of `1` on the
   slice `z 1 = -z 0` (`naiveRidgeIdNeg.mulVec z = z`), YET has `frobSq (M - 1) = 1/2`,
   `det = 1/2`, `involutionDefect = 9/8`, and `idempDefect = 1/8 < 9/8 = involutionDefect`
   (`9×` smaller squared idempotent defect than squared involution defect).
3. **(2c) `GL(D)` Oblique Projection Algebra & Block-Decoupled Lifting (Arbitrary `D`):**
   For any dual pair `dotProduct q_c u_c = 1`, `P_c := ctrlProj u_c q_c` and
   `P_⊥ := perpProj u_c q_c` are complementary oblique projectors (`P_c² = P_c`, `P_⊥² = P_⊥`,
   `P_c P_⊥ = P_⊥ P_c = 0`, `P_c ≠ 0`) eliminating `q_c`-collinearity (`⟨q_c, P_⊥ z⟩ = 0`);
   block-decoupled lifting `A_canon = A_perp + α • P_c` decouples squaring, involutions, and
   idempotents cleanly (`A_canon² = 1 ↔ A_perp² = P_⊥ ∧ α² = 1`,
   `A_canon² = A_canon ↔ A_perp² = A_perp ∧ α² = α`); and both projectors are
   `GL(D)`-equivariant under `(u_c, q_c) ↦ (G u_c, G_invᵀ q_c)`. -/
theorem hyperplane_gauge_collinearity_and_canonical_branch_projection :
    -- (2a) Exact Hyperplane Gauge Equivalence (arbitrary D : ℕ)
    (∀ {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ) (v q_c e0 z : Fin D → ℝ) (σ : ℝ),
        onBranchHyperplane q_c e0 σ z →
        (hyperplaneGaugeShift A v q_c e0 σ).mulVec z = A.mulVec z) ∧
    -- (2b) Concrete D = 2 collinearity-distortion obstruction (naive ridge on z 1 = -z 0)
    (naiveRidgeIdNeg =
        hyperplaneGaugeShift (1 : Matrix (Fin 2) (Fin 2) ℝ) ![0, -1 / 2] qc_2 e0_2 (-1) ∧
     (∀ z : Fin 2 → ℝ, onBranchHyperplane qc_2 e0_2 (-1) z ↔ z 1 = -z 0) ∧
     (∀ z : Fin 2 → ℝ, z 1 = -z 0 → naiveRidgeIdNeg.mulVec z = z) ∧
     ZeroNNFrontier.frobSq (naiveRidgeIdNeg - 1) = 1 / 2 ∧
     naiveRidgeIdNeg.det = 1 / 2 ∧
     involutionDefect naiveRidgeIdNeg = 9 / 8 ∧
     idempDefect naiveRidgeIdNeg = 1 / 8 ∧
     idempDefect naiveRidgeIdNeg < involutionDefect naiveRidgeIdNeg) ∧
    -- (2c) Canonical GL(D) Oblique Hyperplane Projection Algebra & Block-Decoupled Lifting
    ((∀ {D : ℕ} (u_c q_c : Fin D → ℝ),
        dotProduct q_c u_c = 1 →
        let P_c := ctrlProj u_c q_c
        let P_perp := perpProj u_c q_c
        P_c * P_c = P_c ∧
        P_perp * P_perp = P_perp ∧
        P_c * P_perp = 0 ∧
        P_perp * P_c = 0 ∧
        P_c ≠ 0 ∧
        (∀ z : Fin D → ℝ, dotProduct q_c (P_perp.mulVec z) = 0)) ∧
     (∀ {D : ℕ} (u_c q_c : Fin D → ℝ) (A_perp : Matrix (Fin D) (Fin D) ℝ) (α : ℝ),
        dotProduct q_c u_c = 1 →
        ctrlProj u_c q_c * A_perp = 0 →
        A_perp * ctrlProj u_c q_c = 0 →
        let P_c := ctrlProj u_c q_c
        let P_perp := perpProj u_c q_c
        let A_canon := A_perp + α • P_c
        A_canon * A_canon = A_perp * A_perp + (α * α) • P_c ∧
        (A_canon * A_canon = 1 ↔ A_perp * A_perp = P_perp ∧ α * α = 1) ∧
        (A_canon * A_canon = A_canon ↔ A_perp * A_perp = A_perp ∧ α * α = α)) ∧
     (∀ {D : ℕ} (u_c q_c : Fin D → ℝ) (G G_inv : Matrix (Fin D) (Fin D) ℝ),
        dotProduct q_c u_c = 1 →
        G * G_inv = 1 →
        let u' := G.mulVec u_c
        let q' := G_invᵀ.mulVec q_c
        dotProduct q' u' = 1 ∧
        ctrlProj u' q' = G * ctrlProj u_c q_c * G_inv ∧
        perpProj u' q' = G * perpProj u_c q_c * G_inv)) :=
  ⟨thm2_a_hyperplane_gauge_equiv, thm2_b_naive_ridge_obstruction, thm2_c_canonical_projection_algebra⟩

end Part2

/-! ## Part 3: Two-Step Bias-Matched Shrinkage & Bilinear Dual XOR (`CNOT_01`) Equivalence -/

section Part3

private lemma thm3_a_two_step_shrinkage :
    (∀ n κ₁ κ₂ : ℝ, 0 < n → 0 < κ₁ → 0 < κ₂ →
      0 < twoStepWeight n κ₁ κ₂ ∧
      twoStepWeight n κ₁ κ₂ < shrinkRatio n κ₁) ∧
    (∀ n κ₁ κ₂ w : ℝ, 0 < n → 0 < κ₁ → 0 < κ₂ → 0 < w →
      shrinkRatio (w * n) (w * κ₂) = shrinkRatio n κ₂ ∧
      shrinkRatio (w * n) (w * κ₂) * shrinkRatio n κ₁ = twoStepWeight n κ₁ κ₂) ∧
    (∀ n κ μ p₀ : ℝ, 0 < n → 0 < κ →
      ridgeEst n κ μ p₀ - μ = shrinkRatio n κ * (p₀ - μ)) ∧
    (∀ n κ₁ κ₂ w μ p₀ : ℝ, 0 < n → 0 < κ₁ → 0 < κ₂ → 0 < w →
      let μ₁ := ridgeEst n κ₁ μ p₀
      ridgeEst (w * n) (w * κ₂) μ μ₁ - μ = twoStepWeight n κ₁ κ₂ * (p₀ - μ) ∧
      ridgeEst (w * n) (w * κ₂) μ μ₁ = ridgeEst n κ₂ μ μ₁) := by
  have hdrop : ∀ n κ₁ κ₂ : ℝ, 0 < n → 0 < κ₁ → 0 < κ₂ →
      0 < twoStepWeight n κ₁ κ₂ ∧
      twoStepWeight n κ₁ κ₂ < shrinkRatio n κ₁ := by
    intro n κ₁ κ₂ hn hκ₁ hκ₂
    have h1_pos : 0 < shrinkRatio n κ₁ := div_pos hκ₁ (add_pos hn hκ₁)
    have h2_pos : 0 < shrinkRatio n κ₂ := div_pos hκ₂ (add_pos hn hκ₂)
    have h2_lt1 : shrinkRatio n κ₂ < 1 := by
      unfold shrinkRatio
      rw [div_lt_one (add_pos hn hκ₂)]
      linarith
    unfold twoStepWeight
    refine ⟨mul_pos h2_pos h1_pos, ?_⟩
    calc shrinkRatio n κ₂ * shrinkRatio n κ₁
        < 1 * shrinkRatio n κ₁ := mul_lt_mul_of_pos_right h2_lt1 h1_pos
      _ = shrinkRatio n κ₁ := one_mul _
  have hmatch : ∀ n κ₁ κ₂ w : ℝ, 0 < n → 0 < κ₁ → 0 < κ₂ → 0 < w →
      shrinkRatio (w * n) (w * κ₂) = shrinkRatio n κ₂ ∧
      shrinkRatio (w * n) (w * κ₂) * shrinkRatio n κ₁ = twoStepWeight n κ₁ κ₂ := by
    intro n κ₁ κ₂ w _hn _hκ₁ _hκ₂ hw
    have hw_ne : w ≠ 0 := ne_of_gt hw
    have hscale : shrinkRatio (w * n) (w * κ₂) = shrinkRatio n κ₂ := by
      unfold shrinkRatio
      have hfac : w * n + w * κ₂ = w * (n + κ₂) := (mul_add w n κ₂).symm
      rw [hfac, mul_div_mul_left _ _ hw_ne]
    exact ⟨hscale, by unfold twoStepWeight; rw [hscale]⟩
  have h1step : ∀ n κ μ p₀ : ℝ, 0 < n → 0 < κ →
      ridgeEst n κ μ p₀ - μ = shrinkRatio n κ * (p₀ - μ) := by
    intro n κ μ p₀ hn hκ
    have hden : n + κ ≠ 0 := ne_of_gt (add_pos hn hκ)
    unfold ridgeEst shrinkRatio
    field_simp [hden]
    ring
  have h2step : ∀ n κ₁ κ₂ w μ p₀ : ℝ, 0 < n → 0 < κ₁ → 0 < κ₂ → 0 < w →
      let μ₁ := ridgeEst n κ₁ μ p₀
      ridgeEst (w * n) (w * κ₂) μ μ₁ - μ = twoStepWeight n κ₁ κ₂ * (p₀ - μ) ∧
      ridgeEst (w * n) (w * κ₂) μ μ₁ = ridgeEst n κ₂ μ μ₁ := by
    intro n κ₁ κ₂ w μ p₀ hn hκ₁ hκ₂ hw
    dsimp only
    set μ₁ := ridgeEst n κ₁ μ p₀
    have hwn : 0 < w * n := mul_pos hw hn
    have hwκ : 0 < w * κ₂ := mul_pos hw hκ₂
    have hbias_child : ridgeEst (w * n) (w * κ₂) μ μ₁ - μ =
        twoStepWeight n κ₁ κ₂ * (p₀ - μ) := by
      rw [h1step (w * n) (w * κ₂) μ μ₁ hwn hwκ,
        (hmatch n κ₁ κ₂ w hn hκ₁ hκ₂ hw).1,
        h1step n κ₁ μ p₀ hn hκ₁, ← mul_assoc]
      rfl
    have hbias_parent : ridgeEst n κ₂ μ μ₁ - μ = twoStepWeight n κ₁ κ₂ * (p₀ - μ) := by
      rw [h1step n κ₂ μ μ₁ hn hκ₂, h1step n κ₁ μ p₀ hn hκ₁, ← mul_assoc]
      rfl
    have heq : ridgeEst (w * n) (w * κ₂) μ μ₁ = ridgeEst n κ₂ μ μ₁ := by
      linarith
    exact ⟨hbias_child, heq⟩
  exact ⟨hdrop, hmatch, h1step, h2step⟩

private lemma thm3_b_bilinear_dual_xor :
    (flip1_4 * flip1_4 = 1 ∧
     flip1_4.det = -1 ∧
     involutionDefect flip1_4 = 0 ∧
     copyPos01_4 * copyPos01_4 = copyPos01_4 ∧
     copyPos01_4.det = 0 ∧
     idempDefect copyPos01_4 = 0 ∧
     copyNeg01_4 * copyNeg01_4 = copyNeg01_4 ∧
     copyNeg01_4.det = 0 ∧
     idempDefect copyNeg01_4 = 0) ∧
    (∀ s : Fin 3 → ℝ, isSpin (s 0) → isSpin (s 1) → isSpin (s 2) →
      cnotRepA s = homSpin (cnotSpin s) ∧
      cnotRepB s = homSpin (cnotSpin s) ∧
      cnotRepA s = cnotRepB s ∧
      isSpin (cnotSpin s 0) ∧ isSpin (cnotSpin s 1) ∧ isSpin (cnotSpin s 2)) := by
  have hflip_sq : flip1_4 * flip1_4 = 1 := thm1_c_cnot_vs_copy_witness.1
  have hflip_diag : flip1_4 = Matrix.diagonal ![1, 1, -1, 1] := by
    ext i j
    fin_cases i <;> fin_cases j <;> simp [flip1_4, Matrix.diagonal]
  have hflip_det : flip1_4.det = -1 := by
    rw [hflip_diag, Matrix.det_diagonal]
    simp [Fin.prod_univ_four]
  have hflip_invdef : involutionDefect flip1_4 = 0 := by
    unfold involutionDefect
    rw [hflip_sq, sub_self, (frobSq_eq_zero_iff_m30 _).mpr rfl]
  have hpos_sq : copyPos01_4 * copyPos01_4 = copyPos01_4 := by
    unfold copyPos01_4
    ext i j
    fin_cases i <;> fin_cases j <;> simp [copy01_4, Matrix.mul_apply, Fin.sum_univ_four]
  have hpos_det : copyPos01_4.det = 0 := thm1_c_cnot_vs_copy_witness.2.2.2.2.2.2.2.2.1
  have hpos_idemp : idempDefect copyPos01_4 = 0 := by
    unfold idempDefect
    rw [hpos_sq, sub_self, (frobSq_eq_zero_iff_m30 _).mpr rfl]
  have hneg_sq : copyNeg01_4 * copyNeg01_4 = copyNeg01_4 := by
    ext i j
    fin_cases i <;> fin_cases j <;> simp [copyNeg01_4, Matrix.mul_apply, Fin.sum_univ_four]
  have hneg_det : copyNeg01_4.det = 0 := by
    apply Matrix.det_eq_zero_of_column_eq_zero (2 : Fin 4)
    intro i; fin_cases i <;> simp [copyNeg01_4]
  have hneg_idemp : idempDefect copyNeg01_4 = 0 := by
    unfold idempDefect
    rw [hneg_sq, sub_self, (frobSq_eq_zero_iff_m30 _).mpr rfl]
  have hdual : ∀ s : Fin 3 → ℝ, isSpin (s 0) → isSpin (s 1) → isSpin (s 2) →
      cnotRepA s = homSpin (cnotSpin s) ∧
      cnotRepB s = homSpin (cnotSpin s) ∧
      cnotRepA s = cnotRepB s ∧
      isSpin (cnotSpin s 0) ∧ isSpin (cnotSpin s 1) ∧ isSpin (cnotSpin s 2) := by
    intro s hs0 hs1 hs2
    have hA : cnotRepA s = homSpin (cnotSpin s) := by
      rcases hs0 with h0 | h0
      · unfold cnotRepA
        rw [if_pos h0]
        ext i
        fin_cases i <;>
          simp [h0, flip1_4, homSpin, cnotSpin, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
      · have hne : s 0 ≠ 1 := by linarith
        unfold cnotRepA
        rw [if_neg hne]
        ext i
        fin_cases i <;>
          simp [h0, homSpin, cnotSpin]
    have hB : cnotRepB s = homSpin (cnotSpin s) := by
      rcases hs1 with h1 | h1
      · unfold cnotRepB
        rw [if_pos h1]
        ext i
        fin_cases i <;>
          simp [h1, copyNeg01_4, homSpin, cnotSpin, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
      · have hne : s 1 ≠ 1 := by linarith
        unfold cnotRepB
        rw [if_neg hne]
        ext i
        fin_cases i <;>
          simp [h1, copyPos01_4, copy01_4, homSpin, cnotSpin, Matrix.mulVec, dotProduct,
            Fin.sum_univ_four]
    have hclosed_spin : isSpin (cnotSpin s 0) ∧ isSpin (cnotSpin s 1) ∧ isSpin (cnotSpin s 2) := by
      refine ⟨by simpa [cnotSpin] using hs0, ?_, by simpa [cnotSpin] using hs2⟩
      rcases hs0 with h0 | h0 <;> rcases hs1 with h1 | h1 <;>
        simp [isSpin, cnotSpin, h0, h1]
    exact ⟨hA, hB, hA.trans hB.symm, hclosed_spin⟩
  exact ⟨⟨hflip_sq, hflip_det, hflip_invdef, hpos_sq, hpos_det, hpos_idemp,
    hneg_sq, hneg_det, hneg_idemp⟩, hdual⟩

private lemma thm3_c_s3_spin_sum_and_nonlinearity :
    (∀ (s : Fin 3 → ℝ) (σ : Equiv.Perm (Fin 3)), spinSum (s ∘ σ) = spinSum s) ∧
    (isSpin (cnotWitnessSpin 0) ∧
     isSpin (cnotWitnessSpin 1) ∧
     isSpin (cnotWitnessSpin 2) ∧
     spinSum cnotWitnessSpin = 1 ∧
     spinSum (cnotSpin cnotWitnessSpin) = -1 ∧
     spinSum (cnotSpin cnotWitnessSpin) ≠ spinSum cnotWitnessSpin ∧
     (¬ ∃ σ : Equiv.Perm (Fin 3), cnotWitnessSpin ∘ σ = cnotSpin cnotWitnessSpin)) ∧
    (¬ ∃ L : Matrix (Fin 4) (Fin 4) ℝ,
      ∀ s : Fin 3 → ℝ, isSpin (s 0) → isSpin (s 1) → isSpin (s 2) →
        L.mulVec (homSpin s) = homSpin (cnotSpin s)) := by
  have hs3 : ∀ (s : Fin 3 → ℝ) (σ : Equiv.Perm (Fin 3)), spinSum (s ∘ σ) = spinSum s := by
    intro s σ
    have hsum : ∀ x : Fin 3 → ℝ, spinSum x = ∑ i : Fin 3, x i := by
      intro x
      simp [spinSum, Fin.sum_univ_three]
    rw [hsum, hsum]
    exact Equiv.sum_comp σ s
  have hw0 : isSpin (cnotWitnessSpin 0) := Or.inl (by simp [cnotWitnessSpin])
  have hw1 : isSpin (cnotWitnessSpin 1) := Or.inl (by simp [cnotWitnessSpin])
  have hw2 : isSpin (cnotWitnessSpin 2) := Or.inr (by simp [cnotWitnessSpin])
  have hsum_in : spinSum cnotWitnessSpin = 1 := by
    simp [spinSum, cnotWitnessSpin]
  have hsum_out : spinSum (cnotSpin cnotWitnessSpin) = -1 := by
    simp [spinSum, cnotSpin, cnotWitnessSpin]
  have hsum_ne : spinSum (cnotSpin cnotWitnessSpin) ≠ spinSum cnotWitnessSpin := by
    rw [hsum_out, hsum_in]
    norm_num
  have hno_perm : ¬ ∃ σ : Equiv.Perm (Fin 3), cnotWitnessSpin ∘ σ = cnotSpin cnotWitnessSpin := by
    rintro ⟨σ, hσ⟩
    have h1 := congr_arg spinSum hσ
    rw [hs3] at h1
    exact hsum_ne h1.symm
  have hno_lin : ¬ ∃ L : Matrix (Fin 4) (Fin 4) ℝ,
      ∀ s : Fin 3 → ℝ, isSpin (s 0) → isSpin (s 1) → isSpin (s 2) →
        L.mulVec (homSpin s) = homSpin (cnotSpin s) := by
    rintro ⟨L, hL⟩
    let sPP : Fin 3 → ℝ := ![1, 1, 1]
    let sNN : Fin 3 → ℝ := ![-1, -1, 1]
    let sPN : Fin 3 → ℝ := ![1, -1, 1]
    let sNP : Fin 3 → ℝ := ![-1, 1, 1]
    have hPP : L.mulVec (homSpin sPP) = homSpin (cnotSpin sPP) :=
      hL sPP (Or.inl rfl) (Or.inl rfl) (Or.inl rfl)
    have hNN : L.mulVec (homSpin sNN) = homSpin (cnotSpin sNN) :=
      hL sNN (Or.inr rfl) (Or.inr rfl) (Or.inl rfl)
    have hPN : L.mulVec (homSpin sPN) = homSpin (cnotSpin sPN) :=
      hL sPN (Or.inl rfl) (Or.inr rfl) (Or.inl rfl)
    have hNP : L.mulVec (homSpin sNP) = homSpin (cnotSpin sNP) :=
      hL sNP (Or.inr rfl) (Or.inl rfl) (Or.inl rfl)
    have hpara : homSpin sPP + homSpin sNN = homSpin sPN + homSpin sNP := by
      ext i
      fin_cases i <;> simp [homSpin, sPP, sNN, sPN, sNP]
    have hlin : L.mulVec (homSpin sPP) + L.mulVec (homSpin sNN) =
        L.mulVec (homSpin sPN) + L.mulVec (homSpin sNP) := by
      rw [← Matrix.mulVec_add, ← Matrix.mulVec_add, hpara]
    rw [hPP, hNN, hPN, hNP] at hlin
    have h2 := congr_fun hlin (2 : Fin 4)
    simp [homSpin, cnotSpin, sPP, sNN, sPN, sNP] at h2
    norm_num at h2
  exact ⟨hs3, ⟨hw0, hw1, hw2, hsum_in, hsum_out, hsum_ne, hno_perm⟩, hno_lin⟩

/-- **THEOREM 3 (`root := .mathematics`):**
Two-Step Bias-Matched Shrinkage Law & Bilinear Dual XOR (`CNOT_01`) Equivalence:
1. **(3a) Two-Step Bias-Matched Shrinkage Law:**
   For all `n, κ₁, κ₂, w > 0`, proves the unmatched bias drop
   `0 < twoStepWeight n κ₁ κ₂ < shrinkRatio n κ₁`, exact imbalance-invariant child shrinkage
   matching `shrinkRatio (w * n) (w * κ₂) = shrinkRatio n κ₂` and
   `shrinkRatio (w * n) (w * κ₂) * shrinkRatio n κ₁ = twoStepWeight n κ₁ κ₂`, exact 1-step ridge
   bias identity `ridgeEst n κ μ p₀ - μ = shrinkRatio n κ * (p₀ - μ)`, and exact 2-step residual
   identities `ridgeEst (w * n) (w * κ₂) μ μ₁ - μ = twoStepWeight n κ₁ κ₂ * (p₀ - μ)` and
   `ridgeEst (w * n) (w * κ₂) μ μ₁ = ridgeEst n κ₂ μ μ₁` across every `w > 0`.
2. **(3b) Exact Bilinear Dual XOR (`CNOT_01`) Equivalence on All 8 Spin States `{-1, +1}³`:**
   Under Ising spin encoding `b ↦ 2b - 1` (`0 ↔ -1, 1 ↔ +1`), proves `flip1_4` is an exact
   involution (`flip1_4² = 1`, `det = -1`, `involutionDefect = 0`), BOTH `copyPos01_4` and
   `copyNeg01_4` are exact singular idempotents (`M² = M`, `det = 0`, `idempDefect = 0`), and for
   EVERY `s ∈ {-1, +1}³`, `cnotRepA s = homSpin (cnotSpin s)`, `cnotRepB s = homSpin (cnotSpin s)`,
   `cnotRepA s = cnotRepB s`, and `cnotSpin s ∈ {-1, +1}³`.
3. **(3c) Linear `S_3` Spin-Sum Conservation, Coordinate-Permutation `S_3` Non-Membership, & Non-Linearity of `CNOT_01`:**
   Proves `spinSum (s ∘ σ) = spinSum s` for every `σ ∈ Equiv.Perm (Fin 3)`, exhibits the concrete
   spin state `cnotWitnessSpin = ![1, 1, -1]` whose spin sum jumps from `1` to `-1` under
   `cnotSpin` (ruling out any `S_3` coordinate permutation), and proves via the 4-point
   parallelogram identity that NO single homogeneous linear matrix `L : Matrix (Fin 4) (Fin 4) ℝ`
   realizes `cnotSpin` across all 8 spin states `{-1, +1}³`. -/
theorem two_step_bias_matched_shrinkage_and_bilinear_dual_xor_equivalence :
    -- (3a) Two-Step Bias-Matched Shrinkage Law (arbitrary n, κ₁, κ₂, w > 0)
    ((∀ n κ₁ κ₂ : ℝ, 0 < n → 0 < κ₁ → 0 < κ₂ →
        0 < twoStepWeight n κ₁ κ₂ ∧
        twoStepWeight n κ₁ κ₂ < shrinkRatio n κ₁) ∧
     (∀ n κ₁ κ₂ w : ℝ, 0 < n → 0 < κ₁ → 0 < κ₂ → 0 < w →
        shrinkRatio (w * n) (w * κ₂) = shrinkRatio n κ₂ ∧
        shrinkRatio (w * n) (w * κ₂) * shrinkRatio n κ₁ = twoStepWeight n κ₁ κ₂) ∧
     (∀ n κ μ p₀ : ℝ, 0 < n → 0 < κ →
        ridgeEst n κ μ p₀ - μ = shrinkRatio n κ * (p₀ - μ)) ∧
     (∀ n κ₁ κ₂ w μ p₀ : ℝ, 0 < n → 0 < κ₁ → 0 < κ₂ → 0 < w →
        let μ₁ := ridgeEst n κ₁ μ p₀
        ridgeEst (w * n) (w * κ₂) μ μ₁ - μ = twoStepWeight n κ₁ κ₂ * (p₀ - μ) ∧
        ridgeEst (w * n) (w * κ₂) μ μ₁ = ridgeEst n κ₂ μ μ₁)) ∧
    -- (3b) Exact Bilinear Dual XOR (CNOT_01) Equivalence on all 8 spin states {-1, +1}³
    ((flip1_4 * flip1_4 = 1 ∧
      flip1_4.det = -1 ∧
      involutionDefect flip1_4 = 0 ∧
      copyPos01_4 * copyPos01_4 = copyPos01_4 ∧
      copyPos01_4.det = 0 ∧
      idempDefect copyPos01_4 = 0 ∧
      copyNeg01_4 * copyNeg01_4 = copyNeg01_4 ∧
      copyNeg01_4.det = 0 ∧
      idempDefect copyNeg01_4 = 0) ∧
     (∀ s : Fin 3 → ℝ, isSpin (s 0) → isSpin (s 1) → isSpin (s 2) →
        cnotRepA s = homSpin (cnotSpin s) ∧
        cnotRepB s = homSpin (cnotSpin s) ∧
        cnotRepA s = cnotRepB s ∧
        isSpin (cnotSpin s 0) ∧ isSpin (cnotSpin s 1) ∧ isSpin (cnotSpin s 2))) ∧
    -- (3c) Linear S_3 Spin-Sum Conservation, S_3 Non-Membership, & Single-Matrix Non-Linearity
    ((∀ (s : Fin 3 → ℝ) (σ : Equiv.Perm (Fin 3)), spinSum (s ∘ σ) = spinSum s) ∧
     (isSpin (cnotWitnessSpin 0) ∧
      isSpin (cnotWitnessSpin 1) ∧
      isSpin (cnotWitnessSpin 2) ∧
      spinSum cnotWitnessSpin = 1 ∧
      spinSum (cnotSpin cnotWitnessSpin) = -1 ∧
      spinSum (cnotSpin cnotWitnessSpin) ≠ spinSum cnotWitnessSpin ∧
      (¬ ∃ σ : Equiv.Perm (Fin 3), cnotWitnessSpin ∘ σ = cnotSpin cnotWitnessSpin)) ∧
     (¬ ∃ L : Matrix (Fin 4) (Fin 4) ℝ,
        ∀ s : Fin 3 → ℝ, isSpin (s 0) → isSpin (s 1) → isSpin (s 2) →
          L.mulVec (homSpin s) = homSpin (cnotSpin s))) :=
  ⟨thm3_a_two_step_shrinkage, thm3_b_bilinear_dual_xor, thm3_c_s3_spin_sum_and_nonlinearity⟩

end Part3

/-! ## Registered Rung-0 NodeMeta Entries -/

section RegisteredNodes

def node_linear_average_shadow_illusion_and_pythagorean_state_branch_splitting : NodeMeta :=
  { decl := ``linear_average_shadow_illusion_and_pythagorean_state_branch_splitting,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "UNIVERSAL LINEAR-AVERAGE SHADOW ILLUSION & FROBENIUS OPERATOR-SPACE PYTHAGOREAN BRANCH SPLITTING: proves frobSq (balancedShadow U - 1) = (1/4) frobSq (U - 1) for all U, that every involution U² = 1 yields an exact idempotent balanced shadow P = (1/2)(U + 1) (P² = P, idempDefect P = 0, P(U - 1) = 0), and that every non-identity involution (U² = 1, U ≠ 1) has a singular, non-identity shadow (det P = 0, 0 < frobSq (P - 1), P ≠ 1); proves exact Frobenius operator-space branch-splitting identity branchSplitEnergy w A_pos A_neg = w(1 - w) frobSq (A_pos - A_neg) and Pythagorean variance decomposition w ‖A_pos - B‖_F² + (1 - w) ‖A_neg - B‖_F² = branchSplitEnergy w A_pos A_neg + ‖branchAvg w A_pos A_neg - B‖_F² for any w : ℝ and linear B, with exact zero/positivity separation for w ∈ (0, 1); witnesses on D = 4 homogeneous state [1, s₀, s₁, s₂] that cnotShadow_4 = diag(1, 1, 0, 1) and copy01_4 (index 1 → index 2) both have idempDefect = 0, det = 0, and frobSq (M - 1) > 0 (1 and 2), yet branchSplitEnergy (1/2) flip1_4 1 = 1 > 0 while branchSplitEnergy (1/2) copy01_4 copy01_4 = 0",
    paper := "Foundation/Rung0_Substrate/StateConditionedBranchingAndShadowIllusion.lean (Module 30, Part 1)" }

def node_hyperplane_gauge_collinearity_and_canonical_branch_projection : NodeMeta :=
  { decl := ``hyperplane_gauge_collinearity_and_canonical_branch_projection,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "HYPERPLANE GAUGE COLLINEARITY OBSTRUCTION & GL(D) OBLIQUE PROJECTION ALGEBRA: proves for arbitrary D that every outer-product hyperplane gauge shift A + v (q_c - σ e0)ᵀ acts identically to A on the branch hyperplane ⟨q_c, z⟩ = σ ⟨e0, z⟩; proves concrete D = 2 obstruction naiveRidgeIdNeg = ![![1, 0], ![-1/2, 1/2]] is a hyperplane gauge shift of 1 acting as identity on z 1 = -z 0 yet having frobSq (M - 1) = 1/2, det = 1/2, involutionDefect = 9/8, and idempDefect = 1/8 < 9/8 = involutionDefect (9× smaller squared idempotent defect than squared involution defect); proves for arbitrary dual pair ⟨q_c, u_c⟩ = 1 that ctrlProj u_c q_c = u_c q_cᵀ and perpProj u_c q_c = 1 - u_c q_cᵀ form complementary oblique projectors (P_c² = P_c, P_⊥² = P_⊥, P_c P_⊥ = P_⊥ P_c = 0, P_c ≠ 0) eliminating q_c-collinearity (⟨q_c, P_⊥ z⟩ = 0), with block-decoupled algebraic lifting (A_canon² = 1 ↔ A_perp² = P_⊥ ∧ α² = 1; A_canon² = A_canon ↔ A_perp² = A_perp ∧ α² = α) and exact GL(D) similarity equivariance under (u_c, q_c) ↦ (G u_c, G_invᵀ q_c)",
    paper := "Foundation/Rung0_Substrate/StateConditionedBranchingAndShadowIllusion.lean (Module 30, Part 2)" }

def node_two_step_bias_matched_shrinkage_and_bilinear_dual_xor_equivalence : NodeMeta :=
  { decl := ``two_step_bias_matched_shrinkage_and_bilinear_dual_xor_equivalence,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "TWO-STEP BIAS-MATCHED SHRINKAGE & BILINEAR DUAL XOR (CNOT_01) EQUIVALENCE: proves for all n, κ₁, κ₂, w > 0 the unmatched two-step shrinkage bias drop 0 < twoStepWeight n κ₁ κ₂ < shrinkRatio n κ₁, exact imbalance-invariant matching shrinkRatio (w n) (w κ₂) = shrinkRatio n κ₂ and shrinkRatio (w n) (w κ₂) * shrinkRatio n κ₁ = twoStepWeight n κ₁ κ₂, exact 1-step scalar ridge bias ridgeEst n κ μ p₀ - μ = shrinkRatio n κ * (p₀ - μ), and exact 2-step identities ridgeEst (w n) (w κ₂) μ μ₁ - μ = twoStepWeight n κ₁ κ₂ * (p₀ - μ) and ridgeEst (w n) (w κ₂) μ μ₁ = ridgeEst n κ₂ μ μ₁ across every w > 0; under Ising encoding b ↦ 2b - 1, proves flip1_4 is an exact involution (flip1_4² = 1, det = -1, involutionDefect = 0) while copyPos01_4 and copyNeg01_4 are exact singular idempotents (M² = M, det = 0, idempDefect = 0), and that Representation A (control on s₀, involution/identity) and Representation B (control on s₁, singular idempotents copyNeg01_4/copyPos01_4) coincide identically with homSpin ∘ cnotSpin across all 8 discrete spin states {-1, +1}³; proves S_3 coordinate-permutation spin-sum conservation spinSum (s ∘ σ) = spinSum s, concrete witness cnotWitnessSpin = ![1, 1, -1] (spinSum 1 → -1, ruling out any S_3 coordinate permutation), and 4-point parallelogram non-linearity proving no single 4×4 homogeneous linear matrix realizes cnotSpin on {-1, +1}³",
    paper := "Foundation/Rung0_Substrate/StateConditionedBranchingAndShadowIllusion.lean (Module 30, Part 3)" }

end RegisteredNodes

end

end Foundation.Rung0.StateConditionedBranchingAndShadowIllusion
