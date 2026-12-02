/-
Rung 0 (substrate) — RAW-TOKEN CENTERED AFFINE HANKEL REALIZATION, `GL(D)` SIMILARITY INVARIANCE
OF ALGEBRAIC DEFECT ZERO LOCI, & `GL(D)`-EQUIVARIANT NEWTON ALGEBRAIC SNAPPING (Module 29).

Formalizes three deterministic finite-dimensional algebraic laws underlying Experiment 27D
(Wall #1: raw discrete-token centered affine Hankel realization and `GL(D)`-gauge operator snapping):

  1. **Centered Affine Hankel Realization, Background-Mixing Cancellation, & Exact Bit-Flip
     Attenuation Inversion:**
     - **(1a) Homogeneous Affine Operator Monoid:** Defines `homAffine M c : Mat_{r+1}(ℝ)`
       (row `0` = `[1, 0, ..., 0]`, col `0` rows `1..r` = `c`, lower-right `r × r` block = `M`)
       and `homVec z : Fin (r + 1) → ℝ` (`0 ↦ 1`, `succ i ↦ z i`). Proves the identity law
       `homAffine 1 0 = 1`, exact composition
       `homAffine M₂ c₂ * homAffine M₁ c₁ = homAffine (M₂ * M₁) (c₂ + M₂.mulVec c₁)`, and exact
       homogeneous state action `(homAffine M c).mulVec (homVec z) = homVec (M.mulVec z + c)`.
     - **(1b) Factorized Hankel Similarity Recovery & Discrete Bit-Flip Attenuation Cancellation:**
       Defines `factorizedHankelBg Z L R Θ = (Z * Lᵀ) * (Rᵀ * Θᵀ)` and
       `factorizedHankelOp Z L R A Θ = (Z * Lᵀ) * Aᵀ * (Rᵀ * Θᵀ)`. Whenever left/right extraction
       matrices `U_L, V_R` and square matrices `G, G_inv` satisfy `U_L * (Z * Lᵀ) = G`,
       `(Rᵀ * Θᵀ) * V_R = G_inv`, and `G * G_inv = 1`, proves automatically `G_inv * G = 1`,
       `U_L * factorizedHankelBg Z L R Θ * V_R = 1` (identity on fillers), and
       `U_L * factorizedHankelOp Z L R A Θ * V_R = G * Aᵀ * G_inv` (exact `GL(D)` similarity
       conjugation of `Aᵀ`, absorbing invertible background-mixing factors `L, R` into the
       `GL(D)` gauge `(G, G_inv)`). Defines `flipAtten p = 1 - 2 * p` and
       `sameProbeAgree p = (1 - p)^2 + p^2`, proving:
       - `p ≠ 1 / 2 → flipAtten p ≠ 0`,
       - scaling `Z` and `Θ` by `flipAtten p` scales both `factorizedHankelBg` and
         `factorizedHankelOp` by `(flipAtten p)^2`, and cancels identically under
         `((flipAtten p)^2)⁻¹ • ...` for every `p ≠ 1 / 2`, recovering exact `G * Aᵀ * G_inv`,
       - exact agreement identities `sameProbeAgree p = 1 - 2 * p + 2 * p^2`,
         `2 * sameProbeAgree p - 1 = (1 - 2 * p)^2`, and exact algebraic flip-rate inversion
         `(1 - Real.sqrt (2 * sameProbeAgree p - 1)) / 2 = p` for all `p ≤ 1 / 2` (in particular,
         every `p ∈ [0, 1 / 2]`).
     - **(1c) Concrete `D = 5` Discrete 3-Register + Commuting Decoy Affine Witness:**
       Defines `sw01_5, sw12_5, sw02_5, copy01_5, reset0_5, decoyFlip_5` acting on homogeneous
       state `[1, s₀, s₁, s₂, s_d]` (with `reset0_5 = homAffine resetLin4 resetShift4`, encoding
       the genuinely affine reset `s₀ ↦ +1`). Proves all three swaps are involutions (`M * M = 1`),
       `copy01_5` is singular (`det = 0`), idempotent (`M * M = M`), and non-normal
       (`Mᵀ * M ≠ M * Mᵀ`), `reset0_5` is singular (`det = 0`) and idempotent, `decoyFlip_5` is an
       involution with `frobSq (decoyFlip_5 - 1) = 4` that commutes identically (`matComm = 0`)
       with all 5 active operators, while `[sw01_5, sw12_5] ≠ 0`, `[copy01_5, sw01_5] ≠ 0`,
       `[reset0_5, sw01_5] ≠ 0`, and `[copy01_5, reset0_5] ≠ 0`.

  2. **`GL(D)` Similarity Invariance of Involution, Idempotent, and Commutator Defect Zero Loci
     & Non-Orthogonal Shear Gauge Obstruction:**
     - **(2a) Exact `GL(D)` Similarity Invariance of Defect Zero Loci & Determinant:** For any `D : ℕ`,
       any `G, G_inv, A, B : Mat_D(ℝ)` with `G * G_inv = 1` (hence `G_inv * G = 1`), and any
       non-empty family `F : Fin (M + 1) → Mat_D(ℝ)`:
       - `(G * A * G_inv) * (G * A * G_inv) - 1 = G * (A * A - 1) * G_inv` and
         `involutionDefect (G * A * G_inv) = 0 ↔ involutionDefect A = 0`;
       - `(G * A * G_inv) * (G * A * G_inv) - (G * A * G_inv) = G * (A * A - A) * G_inv` and
         `idempDefect (G * A * G_inv) = 0 ↔ idempDefect A = 0`;
       - `matComm (G * A * G_inv) (G * B * G_inv) = G * matComm A B * G_inv` and
         `maxPairCommCurv (fun k => G * F k * G_inv) a = 0 ↔ maxPairCommCurv F a = 0`;
       - `(G * A * G_inv).det = A.det`.
     - **(2b) Concrete `D = 2` Non-Orthogonal Shear Gauge Obstruction:**
       On concrete shear gauge `shearGauge2 = ![![1, 1], ![0, 1]]` (`shearGauge2Inv = ![![1, -1], ![0, 1]]`),
       orthogonal swap `swap2 = ![![0, 1], ![1, 0]]`, and projection `proj2 = ![![1, 0], ![0, 0]]`,
       proves `shearGauge2 * shearGauge2Inv = 1 ∧ shearGauge2Inv * shearGauge2 = 1`,
       `orthDefect shearGauge2 = 3 ≠ 0`, `orthDefect swap2 = 0`, yet
       `orthDefect (shearGauge2 * swap2 * shearGauge2Inv) = 3 > 0`, whereas
       `involutionDefect (shearGauge2 * swap2 * shearGauge2Inv) = 0` and
       `idempDefect (shearGauge2 * proj2 * shearGauge2Inv) = 0`.

  3. **`GL(D)`-Equivariant Newton Algebraic Snapping & One-Step Quadratic Residual Bounds:**
     Defines `newtonInvStep A A_inv = (1 / 2) • (A + A_inv)` and
     `newtonIdempStep A = 3 • (A * A) - 2 • (A * A * A)`.
     - **(3a) Exact `GL(D)` Equivariance & Fixed-Point Preservation:**
       Proves `newtonInvStep` and `newtonIdempStep` commute identically with similarity conjugation
       `X ↦ G * X * G_inv`, and proves exact fixed-point preservation:
       `A * A = 1 → A * A_inv = 1 → A_inv = A ∧ newtonInvStep A A_inv = A` and
       `A * A = A → newtonIdempStep A = A`.
     - **(3b) Exact Matrix Quadratic Residual Identities & One-Step Frobenius Defect Bounds (Arbitrary `D`):**
       - Involution Newton Law: for any `A, A_inv` with `A * A_inv = 1`, setting `E := A * A - 1`,
         proves `(newtonInvStep A A_inv) * (newtonInvStep A A_inv) - 1 = (1 / 4) • ((A_inv * A_inv) * (E * E))`
         and `involutionDefect (newtonInvStep A A_inv) ≤ (1 / 16) * frobSq (A_inv * A_inv) * (involutionDefect A)^2`.
       - Idempotent Newton Law (NO invertibility required): for ANY `A : Mat_D(ℝ)`, setting
         `E := A * A - A`, proves the universal matrix polynomial identity
         `(newtonIdempStep A) * (newtonIdempStep A) - newtonIdempStep A = (4 • E - 3 • 1) * (E * E)`
         and `idempDefect (newtonIdempStep A) ≤ frobSq (4 • E - 3 • 1) * (idempDefect A)^2`.
     - **(3c) Exact Scalar One-Step Basin Contraction Witnesses & `1/2`-Ball Escape Sharpness:**
       For `scalarNewtonInv x = (x + x⁻¹) / 2` and `scalarNewtonIdemp x = 3 x² - 2 x³`:
       - If `x ≠ 0`, `(scalarNewtonInv x)^2 - 1 = (x^2 - 1)^2 / (4 * x^2)`.
       - `scalarNewtonIdemp x = x^2 * (3 - 2 * x)`, `scalarNewtonIdemp x - 1 = -((1 - x)^2) * (1 + 2 * x)`,
         and `scalarNewtonIdemp (1 - x) = 1 - scalarNewtonIdemp x`.
       - Quadratic envelopes on the full `1 / 2`-balls:
         `|x| < 1 / 2 → |scalarNewtonIdemp x| ≤ 4 * |x|^2` and
         `|x - 1| < 1 / 2 → |scalarNewtonIdemp x - 1| ≤ 4 * |x - 1|^2`.
       - Strict one-step contraction on the two-sided `1 / 4`-balls and on the full interior halves:
         `|x| ≤ 1 / 4 → x ≠ 0 → |scalarNewtonIdemp x| < |x|`,
         `0 < x → x < 1 / 2 → 0 < scalarNewtonIdemp x ∧ scalarNewtonIdemp x < x`,
         `|x - 1| ≤ 1 / 4 → x ≠ 1 → |scalarNewtonIdemp x - 1| < |x - 1|`,
         `1 / 2 < x → x < 1 → x < scalarNewtonIdemp x ∧ scalarNewtonIdemp x < 1`.
       - Exact one-step trapping into `[0, 1/2)` and `(1/2, 1]`:
         `(1 - √3) / 2 < x → x < 1 / 2 → 0 ≤ scalarNewtonIdemp x ∧ scalarNewtonIdemp x < 1 / 2` and
         `1 / 2 < x → x < (1 + √3) / 2 → 1 / 2 < scalarNewtonIdemp x ∧ scalarNewtonIdemp x ≤ 1`.
       - Exact `1/2`-ball escape witnesses: `x = -2/5` satisfies `|-2/5| < 1/2` yet
         `1 / 2 < scalarNewtonIdemp (-2/5)` (evaluates to `76/125`) and `|-2/5| < |scalarNewtonIdemp (-2/5)|`
         (crossing `1/2` in one step), and symmetrically `x = 7/5` satisfies `|(7/5) - 1| < 1/2` yet
         `scalarNewtonIdemp (7/5) < 1 / 2` (evaluates to `49/125`) and
         `|(7/5) - 1| < |scalarNewtonIdemp (7/5) - 1|` (crossing `1/2` in one step).

Imports: `Mathlib`, `Foundation.Meta`, `Foundation.Rung0_Substrate.ZeroNNFrontierTheorems`,
`Foundation.Rung0_Substrate.UnifiedGaugeMetriplecticAscent`,
`Foundation.Rung0_Substrate.ChiralGaugeCrystalStabilityAndHolonomyPrecision`,
`Foundation.Rung0_Substrate.ContextLiftSemigroupCurvatureAndFiberRecovery`.

WHAT IS PROVEN (3 registered Rung-0 headline theorems with `NodeMeta` declarations; 0 `sorry`,
standard Lean axioms `[propext, Classical.choice, Quot.sound]` only; all `root := .mathematics`):

1. **`centered_affine_hankel_cancellation_and_discrete_noise_recovery` (`root := .mathematics`)**
2. **`gl_similarity_invariance_of_algebraic_defects_and_nonorthogonal_obstruction` (`root := .mathematics`)**
3. **`gl_equivariant_newton_algebraic_snapping_quadratic_contraction` (`root := .mathematics`)**

HARD BOUNDARY (do not round up):
- Theorem 1 proves deterministic finite-dimensional matrix algebra and scalar algebraic identities:
  - In `(1b)`, `U_L * (Z * Lᵀ) = G`, `(Rᵀ * Θᵀ) * V_R = G_inv`, and `G * G_inv = 1` are exact
    algebraic factorization hypotheses (representing population-level exact truncated-SVD
    pseudoinverse extraction when `Z * Lᵀ` and `Rᵀ * Θᵀ` have full rank `D`; in particular, `L` and
    `R` must be invertible for `G * G_inv = 1` to hold, and the resulting similarity gauge `G` depends
    on `L, R` while the similarity class of `Aᵀ` does not). Notice the recovered operator is
    `G * Aᵀ * G_inv` (conjugate of `Aᵀ`, matching right-action on row features; transposing yields
    `G_invᵀ * A * Gᵀ`). No SVD existence theorem, empirical marginal centering (`H_tilde`),
    finite-sample concentration bound, or empirical Hankel perturbation bound is proved here.
  - `flipAtten p • Z`, `flipAtten p • Θ`, and `sameProbeAgree p = (1 - p)^2 + p^2` are exact
    deterministic scalar expressions (modeling population expectation under symmetric i.i.d. binary
    bit-flips on zero-mean `{-1, +1}` probes); no probability space, random variables, or finite-sample
    agreement variance is formalized here.
  - `(1c)` verifies exact algebraic identities on 6 concrete `5 × 5` matrices (`sw01_5`, `sw12_5`,
    `sw02_5`, `copy01_5`, `reset0_5`, `decoyFlip_5`); it does not formalize raw-token tokenization,
    probe bank selection, or empirical Exp 27D rollout accuracy.
- Theorem 2 proves exact `GL(D)` similarity invariance of the **zero loci** (`= 0`) of
  `involutionDefect`, `idempDefect`, and `maxPairCommCurv`, plus exact numerical invariance of `det`,
  alongside the concrete `D = 2` non-orthogonal shear obstruction where `orthDefect` rises from `0`
  to `3` (note that `orthDefect` itself is not `GL(D)`-invariant even on its zero locus, and the
  `D = 2` witness is pure matrix algebra without Hankel factorization). For non-zero defects,
  `involutionDefect (G * A * G_inv)`, `idempDefect (G * A * G_inv)`, and
  `maxPairCommCurv (fun k => G * F k * G_inv) a` are NOT numerically invariant under general
  non-orthogonal `G ∈ GL(D)` (only their vanishing `= 0` is invariant; informal remark, no non-zero
  non-invariance witness is formalized in Lean). Empirical classification thresholds under gauge
  distortion are NOT proved here.
- Theorem 3 proves exact **one-step** matrix residual identities and Frobenius-squared upper bounds
  in `(3b)`, and exact **one-step** scalar contraction / trapping / escape-sharpness laws in `(3c)`:
  - Neither `(3b)` nor `(3c)` proves a multi-step iterative convergence theorem (for matrices or
    scalars), nor controls `frobSq (A_k⁻¹ * A_k⁻¹)` across iterates. In `(3b)`, `frobSq (4 • E - 3 • 1)`
    evaluates to `9 * D` at `E = 0`, so the Frobenius product bound gives a contraction only when
    `constant * defect < 1` (a conservatism of the Frobenius submultiplicativity bound; informally,
    for diagonalizable operators with real spectrum, the scalar eigenvalue analysis in `(3c)` does
    not depend on `D`, though diagonalizable or non-normal multi-step spectral convergence is NOT
    proved in Lean).
  - `(3c)` explicitly documents that while `|scalarNewtonIdemp x| ≤ 4 * |x|^2` holds on all of
    `|x| < 1 / 2`, strict one-step contraction `|scalarNewtonIdemp x| < |x|` fails on the full
    two-sided `1 / 2`-ball (witnessed by `x = -2/5`, where `1/2 < scalarNewtonIdemp (-2/5)` and
    `|-2/5| < |scalarNewtonIdemp (-2/5)|`, and symmetrically `x = 7/5`, where
    `scalarNewtonIdemp (7/5) < 1/2` and `|(7/5) - 1| < |scalarNewtonIdemp (7/5) - 1|`). Strict
    one-step contraction holds on `|x| ≤ 1 / 4` and `(0, 1 / 2)` (symmetrically `|x - 1| ≤ 1 / 4`
    and `(1 / 2, 1)`), and exact one-step trapping into `[0, 1/2)` / `(1/2, 1]` holds on
    `((1 - √3) / 2, 1 / 2)` / `(1 / 2, (1 + √3) / 2)` (sharpness of the `1/4` radius or maximality
    of the trapping intervals is NOT claimed or proved).
  - Numerical floating-point stability, iterative stopping rules, and empirical Exp 27D snapping
    benchmarks are NOT proved here.
- All 3 headline theorems are finite-dimensional matrix/real-algebra mathematics (`root := .mathematics`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.ZeroNNFrontierTheorems
import Foundation.Rung0_Substrate.UnifiedGaugeMetriplecticAscent
import Foundation.Rung0_Substrate.ChiralGaugeCrystalStabilityAndHolonomyPrecision
import Foundation.Rung0_Substrate.ContextLiftSemigroupCurvatureAndFiberRecovery

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.RawTokenHankelRealizationAndNewtonSnapping

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.ZeroNNFrontier
open Foundation.Rung0.UnifiedGaugeMetriplecticAscent
open Foundation.Rung0.ChiralGaugeCrystalStabilityAndHolonomyPrecision
open Foundation.Rung0.ContextLiftSemigroupCurvatureAndFiberRecovery
open scoped Matrix

noncomputable section

/-! ## Core Definitions -/

section CoreDefinitions

/-- Homogeneous `(r + 1) × (r + 1)` affine operator encoding `z ↦ M z + c`:
row `0` is `[1, 0, ..., 0]`, col `0` rows `1..r` is `c`, and lower-right `r × r` block is `M`. -/
def homAffine {r : ℕ} (M : Matrix (Fin r) (Fin r) ℝ) (c : Fin r → ℝ) :
    Matrix (Fin (r + 1)) (Fin (r + 1)) ℝ :=
  fun i j =>
    Fin.cases
      (Fin.cases 1 (fun _ => 0) j)
      (fun i' => Fin.cases (c i') (fun j' => M i' j') j)
      i

/-- Homogeneous lifted state vector `[1, z₀, ..., z_{r-1}] : Fin (r + 1) → ℝ`. -/
def homVec {r : ℕ} (z : Fin r → ℝ) : Fin (r + 1) → ℝ :=
  Fin.cases 1 z

/-- Factorized background Hankel matrix `H_bg = (Z * Lᵀ) * (Rᵀ * Θᵀ)`. -/
def factorizedHankelBg {P Q D : ℕ} (Z : Matrix (Fin P) (Fin D) ℝ)
    (L R : Matrix (Fin D) (Fin D) ℝ) (Θ : Matrix (Fin Q) (Fin D) ℝ) :
    Matrix (Fin P) (Fin Q) ℝ :=
  (Z * Lᵀ) * (Rᵀ * Θᵀ)

/-- Factorized operator-shifted Hankel matrix `H_w = (Z * Lᵀ) * Aᵀ * (Rᵀ * Θᵀ)`. -/
def factorizedHankelOp {P Q D : ℕ} (Z : Matrix (Fin P) (Fin D) ℝ)
    (L R A : Matrix (Fin D) (Fin D) ℝ) (Θ : Matrix (Fin Q) (Fin D) ℝ) :
    Matrix (Fin P) (Fin Q) ℝ :=
  (Z * Lᵀ) * Aᵀ * (Rᵀ * Θᵀ)

/-- Multiplicative amplitude attenuation factor `1 - 2 p` for symmetric binary bit-flip rate `p`. -/
def flipAtten (p : ℝ) : ℝ :=
  1 - 2 * p

/-- Two-draw symmetric binary probe agreement expression `(1 - p)² + p²`. -/
def sameProbeAgree (p : ℝ) : ℝ :=
  (1 - p) ^ 2 + p ^ 2

/-- Linear part `diag(0, 1, 1, 1)` of the affine register-0 reset on `[s₀, s₁, s₂, s_d]`. -/
def resetLin4 : Matrix (Fin 4) (Fin 4) ℝ
  | 1, 1 => 1 | 2, 2 => 1 | 3, 3 => 1
  | _, _ => 0

/-- Affine translation vector `[1, 0, 0, 0]` setting register `s₀ ↦ +1`. -/
def resetShift4 : Fin 4 → ℝ
  | 0 => 1
  | _ => 0

/-- Concrete `D = 5` homogeneous swap of registers `s₀ ↔ s₁` on `[1, s₀, s₁, s₂, s_d]`. -/
def sw01_5 : Matrix (Fin 5) (Fin 5) ℝ
  | 0, 0 => 1 | 1, 2 => 1 | 2, 1 => 1 | 3, 3 => 1 | 4, 4 => 1
  | _, _ => 0

/-- Concrete `D = 5` homogeneous swap of registers `s₁ ↔ s₂` on `[1, s₀, s₁, s₂, s_d]`. -/
def sw12_5 : Matrix (Fin 5) (Fin 5) ℝ
  | 0, 0 => 1 | 1, 1 => 1 | 2, 3 => 1 | 3, 2 => 1 | 4, 4 => 1
  | _, _ => 0

/-- Concrete `D = 5` homogeneous swap of registers `s₀ ↔ s₂` on `[1, s₀, s₁, s₂, s_d]`. -/
def sw02_5 : Matrix (Fin 5) (Fin 5) ℝ
  | 0, 0 => 1 | 1, 3 => 1 | 2, 2 => 1 | 3, 1 => 1 | 4, 4 => 1
  | _, _ => 0

/-- Concrete `D = 5` homogeneous non-normal singular idempotent copy `s₁ ← s₀` on `[1, s₀, s₁, s₂, s_d]`. -/
def copy01_5 : Matrix (Fin 5) (Fin 5) ℝ
  | 0, 0 => 1 | 1, 1 => 1 | 2, 1 => 1 | 3, 3 => 1 | 4, 4 => 1
  | _, _ => 0

/-- Concrete `D = 5` homogeneous affine singular idempotent reset `s₀ ← +1` on `[1, s₀, s₁, s₂, s_d]`. -/
def reset0_5 : Matrix (Fin 5) (Fin 5) ℝ
  | 0, 0 => 1 | 1, 0 => 1 | 2, 2 => 1 | 3, 3 => 1 | 4, 4 => 1
  | _, _ => 0

/-- Concrete `D = 5` homogeneous commuting decoy involution `s_d ↦ -s_d` on `[1, s₀, s₁, s₂, s_d]`. -/
def decoyFlip_5 : Matrix (Fin 5) (Fin 5) ℝ
  | 0, 0 => 1 | 1, 1 => 1 | 2, 2 => 1 | 3, 3 => 1 | 4, 4 => -1
  | _, _ => 0

/-- Concrete `D = 2` non-orthogonal unit-determinant shear gauge `[[1, 1], [0, 1]]`. -/
def shearGauge2 : Matrix (Fin 2) (Fin 2) ℝ :=
  ![![1, 1], ![0, 1]]

/-- Exact inverse `[[1, -1], [0, 1]]` of `shearGauge2`. -/
def shearGauge2Inv : Matrix (Fin 2) (Fin 2) ℝ :=
  ![![1, -1], ![0, 1]]

/-- Concrete `D = 2` orthogonal swap involution `[[0, 1], [1, 0]]`. -/
def swap2 : Matrix (Fin 2) (Fin 2) ℝ :=
  ![![0, 1], ![1, 0]]

/-- Concrete `D = 2` singular idempotent projection `[[1, 0], [0, 0]]`. -/
def proj2 : Matrix (Fin 2) (Fin 2) ℝ :=
  ![![1, 0], ![0, 0]]

/-- `GL(D)`-equivariant Newton involution snapping step `A ↦ (1 / 2) • (A + A_inv)`. -/
def newtonInvStep {D : ℕ} (A A_inv : Matrix (Fin D) (Fin D) ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  (1 / 2 : ℝ) • (A + A_inv)

/-- Inverse-free `GL(D)`-equivariant Newton cubic idempotent snapping step
`A ↦ 3 A² - 2 A³`. -/
def newtonIdempStep {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  (3 : ℝ) • (A * A) - (2 : ℝ) • (A * A * A)

/-- Scalar Newton involution step `x ↦ (x + x⁻¹) / 2`. -/
def scalarNewtonInv (x : ℝ) : ℝ :=
  (x + x⁻¹) / 2

/-- Scalar Newton cubic idempotent step `x ↦ 3 x² - 2 x³`. -/
def scalarNewtonIdemp (x : ℝ) : ℝ :=
  3 * x ^ 2 - 2 * x ^ 3

end CoreDefinitions

/-! ## Shared Matrix / Frobenius Helpers -/

private lemma frobSq_nonneg_m29 {D : ℕ} (X : Matrix (Fin D) (Fin D) ℝ) :
    0 ≤ ZeroNNFrontier.frobSq X :=
  Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => sq_nonneg _

private lemma frobSq_eq_zero_iff_m29 {D : ℕ} (X : Matrix (Fin D) (Fin D) ℝ) :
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

private lemma frobSq_smul_m29 {D : ℕ} (c : ℝ) (X : Matrix (Fin D) (Fin D) ℝ) :
    ZeroNNFrontier.frobSq (c • X) = c ^ 2 * ZeroNNFrontier.frobSq X := by
  unfold ZeroNNFrontier.frobSq
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  simp only [Matrix.smul_apply, smul_eq_mul]
  ring

private lemma frobSq_mul_le_m29 {D : ℕ} (X Y : Matrix (Fin D) (Fin D) ℝ) :
    ZeroNNFrontier.frobSq (X * Y) ≤ ZeroNNFrontier.frobSq X * ZeroNNFrontier.frobSq Y := by
  unfold ZeroNNFrontier.frobSq
  have hEntry : ∀ i j : Fin D,
      ((X * Y) i j) ^ 2 ≤ (∑ k : Fin D, (X i k) ^ 2) * (∑ k : Fin D, (Y k j) ^ 2) := by
    intro i j
    rw [Matrix.mul_apply]
    exact Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun k => X i k) (fun k => Y k j)
  calc ∑ i : Fin D, ∑ j : Fin D, ((X * Y) i j) ^ 2
      ≤ ∑ i : Fin D, ∑ j : Fin D, (∑ k : Fin D, (X i k) ^ 2) * (∑ k : Fin D, (Y k j) ^ 2) :=
        Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => hEntry i j
    _ = ∑ i : Fin D, (∑ k : Fin D, (X i k) ^ 2) * (∑ j : Fin D, ∑ k : Fin D, (Y k j) ^ 2) :=
        Finset.sum_congr rfl fun i _ => (Finset.mul_sum ..).symm
    _ = (∑ i : Fin D, ∑ k : Fin D, (X i k) ^ 2) * (∑ j : Fin D, ∑ k : Fin D, (Y k j) ^ 2) :=
        (Finset.sum_mul ..).symm
    _ = (∑ i : Fin D, ∑ k : Fin D, (X i k) ^ 2) * (∑ k : Fin D, ∑ j : Fin D, (Y k j) ^ 2) := by
        rw [Finset.sum_comm (f := fun j k => (Y k j) ^ 2)]

private lemma conj_gl_mul_m29 {D : ℕ} (G G_inv A B : Matrix (Fin D) (Fin D) ℝ)
    (hGinvG : G_inv * G = 1) :
    (G * A * G_inv) * (G * B * G_inv) = G * (A * B) * G_inv := by
  calc (G * A * G_inv) * (G * B * G_inv)
      = G * A * (G_inv * G) * B * G_inv := by simp [Matrix.mul_assoc]
    _ = G * A * 1 * B * G_inv := by rw [hGinvG]
    _ = G * (A * B) * G_inv := by simp [Matrix.mul_assoc]

private lemma conj_gl_eq_zero_iff_m29 {D : ℕ} (G G_inv X : Matrix (Fin D) (Fin D) ℝ)
    (hGinvG : G_inv * G = 1) :
    G * X * G_inv = 0 ↔ X = 0 := by
  constructor
  · intro h
    calc X = 1 * X * 1 := by simp
      _ = (G_inv * G) * X * (G_inv * G) := by rw [hGinvG]
      _ = G_inv * (G * X * G_inv) * G := by simp [Matrix.mul_assoc]
      _ = G_inv * 0 * G := by rw [h]
      _ = 0 := by simp
  · intro h; subst h; simp

/-! ## Part 1: Centered Affine Hankel Realization, Cancellation, & Discrete Noise Recovery -/

private lemma thm1_a_hom_affine_monoid :
    (∀ {r : ℕ}, homAffine (1 : Matrix (Fin r) (Fin r) ℝ) (0 : Fin r → ℝ) = 1) ∧
    (∀ {r : ℕ} (M₁ M₂ : Matrix (Fin r) (Fin r) ℝ) (c₁ c₂ : Fin r → ℝ),
      homAffine M₂ c₂ * homAffine M₁ c₁ = homAffine (M₂ * M₁) (c₂ + M₂.mulVec c₁)) ∧
    (∀ {r : ℕ} (M : Matrix (Fin r) (Fin r) ℝ) (c z : Fin r → ℝ),
      (homAffine M c).mulVec (homVec z) = homVec (M.mulVec z + c)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro r
    ext i j
    refine Fin.cases ?_ (fun i' => ?_) i
    · refine Fin.cases ?_ (fun j' => ?_) j
      · simp [homAffine]
      · simp [homAffine, Matrix.one_apply, (Fin.succ_ne_zero j').symm]
    · refine Fin.cases ?_ (fun j' => ?_) j
      · simp [homAffine, Matrix.one_apply]
      · simp [homAffine, Matrix.one_apply]
  · intro r M₁ M₂ c₁ c₂
    ext i j
    rw [Matrix.mul_apply, Fin.sum_univ_succ]
    refine Fin.cases ?_ (fun i' => ?_) i
    · refine Fin.cases ?_ (fun j' => ?_) j
      · simp [homAffine]
      · simp [homAffine]
    · refine Fin.cases ?_ (fun j' => ?_) j
      · simp [homAffine, Matrix.mulVec, dotProduct]
      · simp [homAffine, Matrix.mul_apply]
  · intro r M c z
    ext i
    rw [Matrix.mulVec, dotProduct, Fin.sum_univ_succ]
    refine Fin.cases ?_ (fun i' => ?_) i
    · simp [homAffine, homVec]
    · simp only [homAffine, homVec, Fin.cases_zero, Fin.cases_succ, mul_one, Pi.add_apply,
        Matrix.mulVec, dotProduct]
      rw [add_comm]

private lemma thm1_b_hankel_cancellation_and_noise :
    -- Exact factorized Hankel similarity recovery & background-mixing cancellation
    (∀ {P Q D : ℕ} (Z : Matrix (Fin P) (Fin D) ℝ) (L R A : Matrix (Fin D) (Fin D) ℝ)
        (Θ : Matrix (Fin Q) (Fin D) ℝ) (U_L : Matrix (Fin D) (Fin P) ℝ)
        (V_R : Matrix (Fin Q) (Fin D) ℝ) (G G_inv : Matrix (Fin D) (Fin D) ℝ),
      U_L * (Z * Lᵀ) = G →
      (Rᵀ * Θᵀ) * V_R = G_inv →
      G * G_inv = 1 →
      G_inv * G = 1 ∧
      U_L * factorizedHankelBg Z L R Θ * V_R = 1 ∧
      U_L * factorizedHankelOp Z L R A Θ * V_R = G * Aᵀ * G_inv) ∧
    -- Exact discrete bit-flip attenuation scaling & cancellation
    (∀ (p : ℝ), p ≠ 1 / 2 → flipAtten p ≠ 0) ∧
    (∀ {P Q D : ℕ} (p : ℝ) (Z : Matrix (Fin P) (Fin D) ℝ) (L R A : Matrix (Fin D) (Fin D) ℝ)
        (Θ : Matrix (Fin Q) (Fin D) ℝ),
      factorizedHankelBg (flipAtten p • Z) L R (flipAtten p • Θ) =
        (flipAtten p ^ 2) • factorizedHankelBg Z L R Θ ∧
      factorizedHankelOp (flipAtten p • Z) L R A (flipAtten p • Θ) =
        (flipAtten p ^ 2) • factorizedHankelOp Z L R A Θ) ∧
    (∀ {P Q D : ℕ} (p : ℝ) (Z : Matrix (Fin P) (Fin D) ℝ) (L R A : Matrix (Fin D) (Fin D) ℝ)
        (Θ : Matrix (Fin Q) (Fin D) ℝ) (U_L : Matrix (Fin D) (Fin P) ℝ)
        (V_R : Matrix (Fin Q) (Fin D) ℝ) (G G_inv : Matrix (Fin D) (Fin D) ℝ),
      p ≠ 1 / 2 →
      U_L * (Z * Lᵀ) = G →
      (Rᵀ * Θᵀ) * V_R = G_inv →
      (flipAtten p ^ 2)⁻¹ •
        (U_L * factorizedHankelOp (flipAtten p • Z) L R A (flipAtten p • Θ) * V_R) =
        G * Aᵀ * G_inv) ∧
    -- Exact unsupervised bit-flip agreement algebra & rate inversion on p ≤ 1/2 (hence [0, 1/2])
    (∀ p : ℝ,
      sameProbeAgree p = 1 - 2 * p + 2 * p ^ 2 ∧
      2 * sameProbeAgree p - 1 = (1 - 2 * p) ^ 2) ∧
    (∀ p : ℝ, p ≤ 1 / 2 → (1 - Real.sqrt (2 * sameProbeAgree p - 1)) / 2 = p) := by
  have hscale : ∀ {P Q D : ℕ} (p : ℝ) (Z : Matrix (Fin P) (Fin D) ℝ)
      (L R A : Matrix (Fin D) (Fin D) ℝ) (Θ : Matrix (Fin Q) (Fin D) ℝ),
      factorizedHankelBg (flipAtten p • Z) L R (flipAtten p • Θ) =
        (flipAtten p ^ 2) • factorizedHankelBg Z L R Θ ∧
      factorizedHankelOp (flipAtten p • Z) L R A (flipAtten p • Θ) =
        (flipAtten p ^ 2) • factorizedHankelOp Z L R A Θ := by
    intro P Q D p Z L R A Θ
    constructor
    · unfold factorizedHankelBg
      rw [Matrix.smul_mul, Matrix.transpose_smul, Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_smul,
        smul_smul, sq]
    · unfold factorizedHankelOp
      rw [Matrix.smul_mul, Matrix.transpose_smul, Matrix.mul_smul, Matrix.smul_mul, Matrix.smul_mul,
        Matrix.mul_smul, smul_smul, sq]
  have hne : ∀ p : ℝ, p ≠ 1 / 2 → flipAtten p ≠ 0 := by
    intro p hp h0
    unfold flipAtten at h0
    apply hp
    linarith
  refine ⟨?_, hne, hscale, ?_, ?_, ?_⟩
  · intro P Q D Z L R A Θ U_L V_R G G_inv hUL hVR hGGinv
    have hGinvG : G_inv * G = 1 := mul_eq_one_comm.mp hGGinv
    have hbg : U_L * factorizedHankelBg Z L R Θ * V_R = 1 := by
      unfold factorizedHankelBg
      calc U_L * (Z * Lᵀ * (Rᵀ * Θᵀ)) * V_R
          = (U_L * (Z * Lᵀ)) * ((Rᵀ * Θᵀ) * V_R) := by simp [Matrix.mul_assoc]
        _ = G * G_inv := by rw [hUL, hVR]
        _ = 1 := hGGinv
    have hop : U_L * factorizedHankelOp Z L R A Θ * V_R = G * Aᵀ * G_inv := by
      unfold factorizedHankelOp
      calc U_L * (Z * Lᵀ * Aᵀ * (Rᵀ * Θᵀ)) * V_R
          = (U_L * (Z * Lᵀ)) * Aᵀ * ((Rᵀ * Θᵀ) * V_R) := by simp [Matrix.mul_assoc]
        _ = G * Aᵀ * G_inv := by rw [hUL, hVR]
    exact ⟨hGinvG, hbg, hop⟩
  · intro P Q D p Z L R A Θ U_L V_R G G_inv hp hUL hVR
    have hsq_ne : flipAtten p ^ 2 ≠ 0 := pow_ne_zero 2 (hne p hp)
    rw [(hscale p Z L R A Θ).2, Matrix.mul_smul, Matrix.smul_mul, smul_smul,
      inv_mul_cancel₀ hsq_ne, one_smul]
    unfold factorizedHankelOp
    calc U_L * (Z * Lᵀ * Aᵀ * (Rᵀ * Θᵀ)) * V_R
        = (U_L * (Z * Lᵀ)) * Aᵀ * ((Rᵀ * Θᵀ) * V_R) := by simp [Matrix.mul_assoc]
      _ = G * Aᵀ * G_inv := by rw [hUL, hVR]
  · intro p
    unfold sameProbeAgree
    constructor <;> ring
  · intro p hp
    have hsq : 2 * sameProbeAgree p - 1 = (1 - 2 * p) ^ 2 := by
      unfold sameProbeAgree; ring
    rw [hsq, Real.sqrt_sq (by linarith)]
    ring

private lemma d5_reset_hom : reset0_5 = homAffine resetLin4 resetShift4 := by
  ext i j
  refine Fin.cases ?_ (fun i' => ?_) i <;> refine Fin.cases ?_ (fun j' => ?_) j
  · simp [reset0_5, homAffine]
  · simp only [homAffine, Fin.cases_zero, Fin.cases_succ]
    fin_cases j' <;> simp [reset0_5]
  · simp only [homAffine, Fin.cases_zero, Fin.cases_succ]
    fin_cases i' <;> simp [reset0_5, resetShift4]
  · simp only [homAffine, Fin.cases_succ]
    fin_cases i' <;> fin_cases j' <;> simp [reset0_5, resetLin4]

private lemma d5_sw01_sq : sw01_5 * sw01_5 = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [sw01_5, Matrix.mul_apply, Fin.sum_univ_five]

private lemma d5_sw12_sq : sw12_5 * sw12_5 = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [sw12_5, Matrix.mul_apply, Fin.sum_univ_five]

private lemma d5_sw02_sq : sw02_5 * sw02_5 = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [sw02_5, Matrix.mul_apply, Fin.sum_univ_five]

private lemma d5_copy_props :
    copy01_5 * copy01_5 = copy01_5 ∧
    copy01_5.det = 0 ∧
    copy01_5ᵀ * copy01_5 ≠ copy01_5 * copy01_5ᵀ := by
  have hsq : copy01_5 * copy01_5 = copy01_5 := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [copy01_5, Matrix.mul_apply, Fin.sum_univ_five]
  have hdet : copy01_5.det = 0 := by
    apply Matrix.det_eq_zero_of_column_eq_zero (2 : Fin 5)
    intro i; fin_cases i <;> simp [copy01_5]
  have hnn : copy01_5ᵀ * copy01_5 ≠ copy01_5 * copy01_5ᵀ := by
    intro h
    have h12 := congr_fun (congr_fun h 1) 2
    simp [copy01_5, Matrix.mul_apply, Fin.sum_univ_five] at h12
  exact ⟨hsq, hdet, hnn⟩

private lemma d5_reset_and_decoy_props :
    reset0_5 * reset0_5 = reset0_5 ∧
    reset0_5.det = 0 ∧
    decoyFlip_5 * decoyFlip_5 = 1 ∧
    ZeroNNFrontier.frobSq (decoyFlip_5 - 1) = 4 := by
  have hreset_sq : reset0_5 * reset0_5 = reset0_5 := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [reset0_5, Matrix.mul_apply, Fin.sum_univ_five]
  have hreset_det : reset0_5.det = 0 := by
    apply Matrix.det_eq_zero_of_column_eq_zero (1 : Fin 5)
    intro i; fin_cases i <;> simp [reset0_5]
  have hdecoy_sq : decoyFlip_5 * decoyFlip_5 = 1 := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [decoyFlip_5, Matrix.mul_apply, Fin.sum_univ_five]
  have hdecoy_frob : ZeroNNFrontier.frobSq (decoyFlip_5 - 1) = 4 := by
    unfold ZeroNNFrontier.frobSq
    simp [decoyFlip_5, Fin.sum_univ_five]
    norm_num
  exact ⟨hreset_sq, hreset_det, hdecoy_sq, hdecoy_frob⟩

private lemma decoyFlip_5_comm_of_block (M : Matrix (Fin 5) (Fin 5) ℝ)
    (hcol : ∀ i : Fin 5, i ≠ 4 → M i 4 = 0)
    (hrow : ∀ j : Fin 5, j ≠ 4 → M 4 j = 0) :
    matComm decoyFlip_5 M = 0 := by
  unfold matComm
  rw [sub_eq_zero]
  ext i j
  rw [Matrix.mul_apply, Matrix.mul_apply, Fin.sum_univ_five, Fin.sum_univ_five]
  fin_cases i <;> fin_cases j <;> simp [decoyFlip_5, hcol, hrow]

private lemma d5_decoy_comm_swaps :
    matComm decoyFlip_5 sw01_5 = 0 ∧
    matComm decoyFlip_5 sw12_5 = 0 ∧
    matComm decoyFlip_5 sw02_5 = 0 := by
  refine ⟨?_, ?_, ?_⟩
  · exact decoyFlip_5_comm_of_block sw01_5
      (fun i hi => by fin_cases i <;> simp_all [sw01_5])
      (fun j hj => by fin_cases j <;> simp_all [sw01_5])
  · exact decoyFlip_5_comm_of_block sw12_5
      (fun i hi => by fin_cases i <;> simp_all [sw12_5])
      (fun j hj => by fin_cases j <;> simp_all [sw12_5])
  · exact decoyFlip_5_comm_of_block sw02_5
      (fun i hi => by fin_cases i <;> simp_all [sw02_5])
      (fun j hj => by fin_cases j <;> simp_all [sw02_5])

private lemma d5_decoy_comm_idemp :
    matComm decoyFlip_5 copy01_5 = 0 ∧
    matComm decoyFlip_5 reset0_5 = 0 := by
  refine ⟨?_, ?_⟩
  · exact decoyFlip_5_comm_of_block copy01_5
      (fun i hi => by fin_cases i <;> simp_all [copy01_5])
      (fun j hj => by fin_cases j <;> simp_all [copy01_5])
  · exact decoyFlip_5_comm_of_block reset0_5
      (fun i hi => by fin_cases i <;> simp_all [reset0_5])
      (fun j hj => by fin_cases j <;> simp_all [reset0_5])

private lemma d5_active_noncomm :
    matComm sw01_5 sw12_5 ≠ 0 ∧
    matComm copy01_5 sw01_5 ≠ 0 ∧
    matComm reset0_5 sw01_5 ≠ 0 ∧
    matComm copy01_5 reset0_5 ≠ 0 := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro h
    have h13 := congr_fun (congr_fun h 1) 3
    simp [matComm, sw01_5, sw12_5, Matrix.mul_apply, Fin.sum_univ_five] at h13
  · intro h
    have h11 := congr_fun (congr_fun h 1) 1
    simp [matComm, copy01_5, sw01_5, Matrix.mul_apply, Fin.sum_univ_five] at h11
  · intro h
    have h10 := congr_fun (congr_fun h 1) 0
    simp [matComm, reset0_5, sw01_5, Matrix.mul_apply, Fin.sum_univ_five] at h10
  · intro h
    have h20 := congr_fun (congr_fun h 2) 0
    simp [matComm, copy01_5, reset0_5, Matrix.mul_apply, Fin.sum_univ_five] at h20

private lemma thm1_c_concrete_d5_witness :
    reset0_5 = homAffine resetLin4 resetShift4 ∧
    sw01_5 * sw01_5 = 1 ∧
    sw12_5 * sw12_5 = 1 ∧
    sw02_5 * sw02_5 = 1 ∧
    copy01_5 * copy01_5 = copy01_5 ∧
    copy01_5.det = 0 ∧
    copy01_5ᵀ * copy01_5 ≠ copy01_5 * copy01_5ᵀ ∧
    reset0_5 * reset0_5 = reset0_5 ∧
    reset0_5.det = 0 ∧
    decoyFlip_5 * decoyFlip_5 = 1 ∧
    ZeroNNFrontier.frobSq (decoyFlip_5 - 1) = 4 ∧
    matComm decoyFlip_5 sw01_5 = 0 ∧
    matComm decoyFlip_5 sw12_5 = 0 ∧
    matComm decoyFlip_5 sw02_5 = 0 ∧
    matComm decoyFlip_5 copy01_5 = 0 ∧
    matComm decoyFlip_5 reset0_5 = 0 ∧
    matComm sw01_5 sw12_5 ≠ 0 ∧
    matComm copy01_5 sw01_5 ≠ 0 ∧
    matComm reset0_5 sw01_5 ≠ 0 ∧
    matComm copy01_5 reset0_5 ≠ 0 :=
  ⟨d5_reset_hom, d5_sw01_sq, d5_sw12_sq, d5_sw02_sq,
   d5_copy_props.1, d5_copy_props.2.1, d5_copy_props.2.2,
   d5_reset_and_decoy_props.1, d5_reset_and_decoy_props.2.1,
   d5_reset_and_decoy_props.2.2.1, d5_reset_and_decoy_props.2.2.2,
   d5_decoy_comm_swaps.1, d5_decoy_comm_swaps.2.1, d5_decoy_comm_swaps.2.2,
   d5_decoy_comm_idemp.1, d5_decoy_comm_idemp.2,
   d5_active_noncomm.1, d5_active_noncomm.2.1, d5_active_noncomm.2.2.1, d5_active_noncomm.2.2.2⟩

/-- **THEOREM 1 (`root := .mathematics`):**
Centered Affine Hankel Realization, Background-Mixing Cancellation, & Exact Discrete Bit-Flip
Attenuation Inversion:
1. **(1a) Homogeneous Affine Operator Monoid:** `homAffine 1 0 = 1`, exact composition
   `homAffine M₂ c₂ * homAffine M₁ c₁ = homAffine (M₂ * M₁) (c₂ + M₂.mulVec c₁)`, and exact state
   action `(homAffine M c).mulVec (homVec z) = homVec (M.mulVec z + c)`.
2. **(1b) Factorized Hankel Similarity Recovery & Bit-Flip Attenuation Cancellation:**
   Whenever `U_L * (Z * Lᵀ) = G`, `(Rᵀ * Θᵀ) * V_R = G_inv`, and `G * G_inv = 1`, proves
   `G_inv * G = 1`, `U_L * factorizedHankelBg Z L R Θ * V_R = 1`, and
   `U_L * factorizedHankelOp Z L R A Θ * V_R = G * Aᵀ * G_inv` (exact `GL(D)` similarity of `Aᵀ`,
   absorbing invertible background-mixing factors `L, R` into the `GL(D)` gauge `(G, G_inv)`). Proves `flipAtten p = 1 - 2 * p ≠ 0` for `p ≠ 1 / 2`, scaling
   `Z` and `Θ` by `flipAtten p` scales both Hankel matrices by `(flipAtten p)^2` and cancels
   identically under `((flipAtten p)^2)⁻¹ • ...`, recovering exact `G * Aᵀ * G_inv`, alongside the
   exact agreement identities `sameProbeAgree p = 1 - 2 * p + 2 * p^2`,
   `2 * sameProbeAgree p - 1 = (1 - 2 * p)^2`, and exact inversion
   `(1 - Real.sqrt (2 * sameProbeAgree p - 1)) / 2 = p` for every `p ≤ 1 / 2` (hence every
   `p ∈ [0, 1 / 2]`).
3. **(1c) Concrete `D = 5` Discrete 3-Register + Commuting Decoy Affine Witness:**
   Verifies `reset0_5 = homAffine resetLin4 resetShift4`, involution laws for `sw01_5, sw12_5,
   sw02_5, decoyFlip_5`, singular idempotence for `copy01_5, reset0_5`, non-normality of
   `copy01_5`, `frobSq (decoyFlip_5 - 1) = 4`, exact vanishing of all 5 decoy commutators, and
   non-vanishing of `[sw01_5, sw12_5]`, `[copy01_5, sw01_5]`, `[reset0_5, sw01_5]`, and
   `[copy01_5, reset0_5]`. -/
theorem centered_affine_hankel_cancellation_and_discrete_noise_recovery :
    -- (1a) Homogeneous affine operator monoid
    ((∀ {r : ℕ}, homAffine (1 : Matrix (Fin r) (Fin r) ℝ) (0 : Fin r → ℝ) = 1) ∧
     (∀ {r : ℕ} (M₁ M₂ : Matrix (Fin r) (Fin r) ℝ) (c₁ c₂ : Fin r → ℝ),
       homAffine M₂ c₂ * homAffine M₁ c₁ = homAffine (M₂ * M₁) (c₂ + M₂.mulVec c₁)) ∧
     (∀ {r : ℕ} (M : Matrix (Fin r) (Fin r) ℝ) (c z : Fin r → ℝ),
       (homAffine M c).mulVec (homVec z) = homVec (M.mulVec z + c))) ∧
    -- (1b) Factorized Hankel similarity recovery & discrete bit-flip attenuation inversion
    ((∀ {P Q D : ℕ} (Z : Matrix (Fin P) (Fin D) ℝ) (L R A : Matrix (Fin D) (Fin D) ℝ)
        (Θ : Matrix (Fin Q) (Fin D) ℝ) (U_L : Matrix (Fin D) (Fin P) ℝ)
        (V_R : Matrix (Fin Q) (Fin D) ℝ) (G G_inv : Matrix (Fin D) (Fin D) ℝ),
      U_L * (Z * Lᵀ) = G →
      (Rᵀ * Θᵀ) * V_R = G_inv →
      G * G_inv = 1 →
      G_inv * G = 1 ∧
      U_L * factorizedHankelBg Z L R Θ * V_R = 1 ∧
      U_L * factorizedHankelOp Z L R A Θ * V_R = G * Aᵀ * G_inv) ∧
     (∀ (p : ℝ), p ≠ 1 / 2 → flipAtten p ≠ 0) ∧
     (∀ {P Q D : ℕ} (p : ℝ) (Z : Matrix (Fin P) (Fin D) ℝ) (L R A : Matrix (Fin D) (Fin D) ℝ)
        (Θ : Matrix (Fin Q) (Fin D) ℝ),
      factorizedHankelBg (flipAtten p • Z) L R (flipAtten p • Θ) =
        (flipAtten p ^ 2) • factorizedHankelBg Z L R Θ ∧
      factorizedHankelOp (flipAtten p • Z) L R A (flipAtten p • Θ) =
        (flipAtten p ^ 2) • factorizedHankelOp Z L R A Θ) ∧
     (∀ {P Q D : ℕ} (p : ℝ) (Z : Matrix (Fin P) (Fin D) ℝ) (L R A : Matrix (Fin D) (Fin D) ℝ)
        (Θ : Matrix (Fin Q) (Fin D) ℝ) (U_L : Matrix (Fin D) (Fin P) ℝ)
        (V_R : Matrix (Fin Q) (Fin D) ℝ) (G G_inv : Matrix (Fin D) (Fin D) ℝ),
      p ≠ 1 / 2 →
      U_L * (Z * Lᵀ) = G →
      (Rᵀ * Θᵀ) * V_R = G_inv →
      (flipAtten p ^ 2)⁻¹ •
        (U_L * factorizedHankelOp (flipAtten p • Z) L R A (flipAtten p • Θ) * V_R) =
        G * Aᵀ * G_inv) ∧
     (∀ p : ℝ,
      sameProbeAgree p = 1 - 2 * p + 2 * p ^ 2 ∧
      2 * sameProbeAgree p - 1 = (1 - 2 * p) ^ 2) ∧
     (∀ p : ℝ, p ≤ 1 / 2 → (1 - Real.sqrt (2 * sameProbeAgree p - 1)) / 2 = p)) ∧
    -- (1c) Concrete D = 5 discrete 3-register + commuting decoy affine witness
    (reset0_5 = homAffine resetLin4 resetShift4 ∧
     sw01_5 * sw01_5 = 1 ∧
     sw12_5 * sw12_5 = 1 ∧
     sw02_5 * sw02_5 = 1 ∧
     copy01_5 * copy01_5 = copy01_5 ∧
     copy01_5.det = 0 ∧
     copy01_5ᵀ * copy01_5 ≠ copy01_5 * copy01_5ᵀ ∧
     reset0_5 * reset0_5 = reset0_5 ∧
     reset0_5.det = 0 ∧
     decoyFlip_5 * decoyFlip_5 = 1 ∧
     ZeroNNFrontier.frobSq (decoyFlip_5 - 1) = 4 ∧
     matComm decoyFlip_5 sw01_5 = 0 ∧
     matComm decoyFlip_5 sw12_5 = 0 ∧
     matComm decoyFlip_5 sw02_5 = 0 ∧
     matComm decoyFlip_5 copy01_5 = 0 ∧
     matComm decoyFlip_5 reset0_5 = 0 ∧
     matComm sw01_5 sw12_5 ≠ 0 ∧
     matComm copy01_5 sw01_5 ≠ 0 ∧
     matComm reset0_5 sw01_5 ≠ 0 ∧
     matComm copy01_5 reset0_5 ≠ 0) :=
  ⟨thm1_a_hom_affine_monoid, thm1_b_hankel_cancellation_and_noise, thm1_c_concrete_d5_witness⟩

/-! ## Part 2: `GL(D)` Similarity Invariance of Algebraic Defect Zero Loci & Non-Orthogonal Shear Gauge Obstruction -/

private lemma thm2_a_gl_similarity_invariance :
    ∀ {D : ℕ} (G G_inv A B : Matrix (Fin D) (Fin D) ℝ),
      G * G_inv = 1 →
      G_inv * G = 1 ∧
      (G * A * G_inv) * (G * A * G_inv) - 1 = G * (A * A - 1) * G_inv ∧
      (involutionDefect (G * A * G_inv) = 0 ↔ involutionDefect A = 0) ∧
      (G * A * G_inv) * (G * A * G_inv) - (G * A * G_inv) = G * (A * A - A) * G_inv ∧
      (idempDefect (G * A * G_inv) = 0 ↔ idempDefect A = 0) ∧
      matComm (G * A * G_inv) (G * B * G_inv) = G * matComm A B * G_inv ∧
      (∀ {M : ℕ} (F : Fin (M + 1) → Matrix (Fin D) (Fin D) ℝ) (a : Fin (M + 1)),
        maxPairCommCurv (fun k => G * F k * G_inv) a = 0 ↔ maxPairCommCurv F a = 0) ∧
      (G * A * G_inv).det = A.det := by
  intro D G G_inv A B hGGinv
  have hGinvG : G_inv * G = 1 := mul_eq_one_comm.mp hGGinv
  have hinv_mat : (G * A * G_inv) * (G * A * G_inv) - 1 = G * (A * A - 1) * G_inv := by
    rw [conj_gl_mul_m29 G G_inv A A hGinvG, Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_one, hGGinv]
  have hinv_iff : involutionDefect (G * A * G_inv) = 0 ↔ involutionDefect A = 0 := by
    unfold involutionDefect
    rw [hinv_mat, frobSq_eq_zero_iff_m29, frobSq_eq_zero_iff_m29]
    exact conj_gl_eq_zero_iff_m29 G G_inv (A * A - 1) hGinvG
  have hidemp_mat : (G * A * G_inv) * (G * A * G_inv) - (G * A * G_inv) =
      G * (A * A - A) * G_inv := by
    rw [conj_gl_mul_m29 G G_inv A A hGinvG, Matrix.mul_sub, Matrix.sub_mul]
  have hidemp_iff : idempDefect (G * A * G_inv) = 0 ↔ idempDefect A = 0 := by
    unfold idempDefect
    rw [hidemp_mat, frobSq_eq_zero_iff_m29, frobSq_eq_zero_iff_m29]
    exact conj_gl_eq_zero_iff_m29 G G_inv (A * A - A) hGinvG
  have hcomm_mat : ∀ X Y : Matrix (Fin D) (Fin D) ℝ,
      matComm (G * X * G_inv) (G * Y * G_inv) = G * matComm X Y * G_inv := by
    intro X Y
    unfold matComm
    rw [conj_gl_mul_m29 G G_inv X Y hGinvG, conj_gl_mul_m29 G G_inv Y X hGinvG,
      Matrix.mul_sub, Matrix.sub_mul]
  have hmax_iff : ∀ {M : ℕ} (F : Fin (M + 1) → Matrix (Fin D) (Fin D) ℝ) (a : Fin (M + 1)),
      maxPairCommCurv (fun k => G * F k * G_inv) a = 0 ↔ maxPairCommCurv F a = 0 := by
    intro M F a
    have hzero_iff : ∀ (H : Fin (M + 1) → Matrix (Fin D) (Fin D) ℝ) (i : Fin (M + 1)),
        0 ≤ maxPairCommCurv H i ∧
        (maxPairCommCurv H i = 0 ↔ ∀ b : Fin (M + 1), H i * H b = H b * H i) :=
      fun H i => max_pairwise_commutator_vocab_invariance_and_sum_inflation_obstruction.1.1 H i
    rw [(hzero_iff (fun k => G * F k * G_inv) a).2, (hzero_iff F a).2]
    refine forall_congr' fun b => ?_
    have h1 : (G * F a * G_inv) * (G * F b * G_inv) = (G * F b * G_inv) * (G * F a * G_inv) ↔
        matComm (G * F a * G_inv) (G * F b * G_inv) = 0 := by
      unfold matComm; exact sub_eq_zero.symm
    have h2 : F a * F b = F b * F a ↔ matComm (F a) (F b) = 0 := by
      unfold matComm; exact sub_eq_zero.symm
    rw [h1, h2, hcomm_mat (F a) (F b)]
    exact conj_gl_eq_zero_iff_m29 G G_inv (matComm (F a) (F b)) hGinvG
  have hdet : (G * A * G_inv).det = A.det := by
    have hGdet : G.det * G_inv.det = 1 := by
      rw [← Matrix.det_mul, hGGinv, Matrix.det_one]
    calc (G * A * G_inv).det
        = G.det * A.det * G_inv.det := by rw [Matrix.det_mul, Matrix.det_mul]
      _ = (G.det * G_inv.det) * A.det := by ring
      _ = 1 * A.det := by rw [hGdet]
      _ = A.det := one_mul _
  exact ⟨hGinvG, hinv_mat, hinv_iff, hidemp_mat, hidemp_iff, hcomm_mat A B, hmax_iff, hdet⟩

private lemma thm2_b_nonorthogonal_obstruction :
    shearGauge2 * shearGauge2Inv = 1 ∧
    shearGauge2Inv * shearGauge2 = 1 ∧
    orthDefect shearGauge2 = 3 ∧
    orthDefect shearGauge2 ≠ 0 ∧
    orthDefect swap2 = 0 ∧
    orthDefect (shearGauge2 * swap2 * shearGauge2Inv) = 3 ∧
    0 < orthDefect (shearGauge2 * swap2 * shearGauge2Inv) ∧
    involutionDefect (shearGauge2 * swap2 * shearGauge2Inv) = 0 ∧
    idempDefect (shearGauge2 * proj2 * shearGauge2Inv) = 0 := by
  have hgg : shearGauge2 * shearGauge2Inv = 1 := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [shearGauge2, shearGauge2Inv, Matrix.mul_apply, Fin.sum_univ_two]
  have hgg' : shearGauge2Inv * shearGauge2 = 1 := mul_eq_one_comm.mp hgg
  have hg_gtg : shearGauge2ᵀ * shearGauge2 = ![![1, 1], ![1, 2]] := by
    ext i j; fin_cases i <;> fin_cases j <;>
      (simp [shearGauge2, Matrix.mul_apply, Fin.sum_univ_two]; try norm_num)
  have hg_orth : orthDefect shearGauge2 = 3 := by
    unfold orthDefect ZeroNNFrontier.frobSq
    rw [hg_gtg]
    simp [Fin.sum_univ_two]
    norm_num
  have hsw_orth : orthDefect swap2 = 0 := by
    have h1 : swap2ᵀ * swap2 = 1 := by
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [swap2, Matrix.mul_apply, Fin.sum_univ_two]
    unfold orthDefect
    rw [h1, sub_self, (frobSq_eq_zero_iff_m29 0).mpr rfl]
  have hconj_sw : shearGauge2 * swap2 * shearGauge2Inv = ![![1, 0], ![1, -1]] := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [shearGauge2, swap2, shearGauge2Inv, Matrix.mul_apply, Fin.sum_univ_two]
  have hconj_sw_sts :
      (shearGauge2 * swap2 * shearGauge2Inv)ᵀ * (shearGauge2 * swap2 * shearGauge2Inv) =
        ![![2, -1], ![-1, 1]] := by
    rw [hconj_sw]
    ext i j; fin_cases i <;> fin_cases j <;>
      (simp [Matrix.mul_apply, Fin.sum_univ_two]; try norm_num)
  have hconj_sw_orth : orthDefect (shearGauge2 * swap2 * shearGauge2Inv) = 3 := by
    unfold orthDefect ZeroNNFrontier.frobSq
    rw [hconj_sw_sts]
    simp [Fin.sum_univ_two]
    norm_num
  have hsw_inv0 : involutionDefect swap2 = 0 := by
    have hsq : swap2 * swap2 = 1 := by
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [swap2, Matrix.mul_apply, Fin.sum_univ_two]
    unfold involutionDefect
    rw [hsq, sub_self, (frobSq_eq_zero_iff_m29 0).mpr rfl]
  have hconj_sw_inv : involutionDefect (shearGauge2 * swap2 * shearGauge2Inv) = 0 :=
    (thm2_a_gl_similarity_invariance shearGauge2 shearGauge2Inv swap2 swap2 hgg).2.2.1.mpr hsw_inv0
  have hp_idemp0 : idempDefect proj2 = 0 := by
    have hsq : proj2 * proj2 = proj2 := by
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [proj2, Matrix.mul_apply, Fin.sum_univ_two]
    unfold idempDefect
    rw [hsq, sub_self, (frobSq_eq_zero_iff_m29 0).mpr rfl]
  have hconj_p_idemp : idempDefect (shearGauge2 * proj2 * shearGauge2Inv) = 0 :=
    (thm2_a_gl_similarity_invariance shearGauge2 shearGauge2Inv proj2 proj2 hgg).2.2.2.2.1.mpr hp_idemp0
  exact ⟨hgg, hgg', hg_orth, by rw [hg_orth]; norm_num, hsw_orth, hconj_sw_orth,
    by rw [hconj_sw_orth]; norm_num, hconj_sw_inv, hconj_p_idemp⟩

/-- **THEOREM 2 (`root := .mathematics`):**
`GL(D)` Similarity Invariance of Involution, Idempotent, and Commutator Defect Zero Loci & Non-Orthogonal Shear Gauge Obstruction:
1. **(2a) Exact `GL(D)` Similarity Invariance of Defect Zero Loci & Determinant:** For any `D : ℕ`, any `G, G_inv, A, B : Mat_D(ℝ)`
   with `G * G_inv = 1` (automatically implying `G_inv * G = 1`), and any non-empty family
   `F : Fin (M + 1) → Mat_D(ℝ)`:
   - `(G * A * G_inv) * (G * A * G_inv) - 1 = G * (A * A - 1) * G_inv` and
     `involutionDefect (G * A * G_inv) = 0 ↔ involutionDefect A = 0`;
   - `(G * A * G_inv) * (G * A * G_inv) - (G * A * G_inv) = G * (A * A - A) * G_inv` and
     `idempDefect (G * A * G_inv) = 0 ↔ idempDefect A = 0`;
   - `matComm (G * A * G_inv) (G * B * G_inv) = G * matComm A B * G_inv` and
     `maxPairCommCurv (fun k => G * F k * G_inv) a = 0 ↔ maxPairCommCurv F a = 0`;
   - `(G * A * G_inv).det = A.det`.
2. **(2b) Concrete `D = 2` Non-Orthogonal Shear Gauge Obstruction:**
   With `shearGauge2 = ![![1, 1], ![0, 1]]` (`shearGauge2Inv = ![![1, -1], ![0, 1]]`),
   `swap2 = ![![0, 1], ![1, 0]]`, and `proj2 = ![![1, 0], ![0, 0]]`, proves `shearGauge2` is
   invertible and non-orthogonal (`orthDefect = 3 ≠ 0`), `orthDefect swap2 = 0`, yet
   `orthDefect (shearGauge2 * swap2 * shearGauge2Inv) = 3 > 0` (breaking `O(D)` orthogonality!),
   whereas `involutionDefect (shearGauge2 * swap2 * shearGauge2Inv) = 0` and
   `idempDefect (shearGauge2 * proj2 * shearGauge2Inv) = 0`. -/
theorem gl_similarity_invariance_of_algebraic_defects_and_nonorthogonal_obstruction :
    -- (2a) Exact GL(D) similarity invariance of defect zero loci & determinant
    (∀ {D : ℕ} (G G_inv A B : Matrix (Fin D) (Fin D) ℝ),
      G * G_inv = 1 →
      G_inv * G = 1 ∧
      (G * A * G_inv) * (G * A * G_inv) - 1 = G * (A * A - 1) * G_inv ∧
      (involutionDefect (G * A * G_inv) = 0 ↔ involutionDefect A = 0) ∧
      (G * A * G_inv) * (G * A * G_inv) - (G * A * G_inv) = G * (A * A - A) * G_inv ∧
      (idempDefect (G * A * G_inv) = 0 ↔ idempDefect A = 0) ∧
      matComm (G * A * G_inv) (G * B * G_inv) = G * matComm A B * G_inv ∧
      (∀ {M : ℕ} (F : Fin (M + 1) → Matrix (Fin D) (Fin D) ℝ) (a : Fin (M + 1)),
        maxPairCommCurv (fun k => G * F k * G_inv) a = 0 ↔ maxPairCommCurv F a = 0) ∧
      (G * A * G_inv).det = A.det) ∧
    -- (2b) Concrete D = 2 non-orthogonal shear obstruction
    (shearGauge2 * shearGauge2Inv = 1 ∧
     shearGauge2Inv * shearGauge2 = 1 ∧
     orthDefect shearGauge2 = 3 ∧
     orthDefect shearGauge2 ≠ 0 ∧
     orthDefect swap2 = 0 ∧
     orthDefect (shearGauge2 * swap2 * shearGauge2Inv) = 3 ∧
     0 < orthDefect (shearGauge2 * swap2 * shearGauge2Inv) ∧
     involutionDefect (shearGauge2 * swap2 * shearGauge2Inv) = 0 ∧
     idempDefect (shearGauge2 * proj2 * shearGauge2Inv) = 0) :=
  ⟨thm2_a_gl_similarity_invariance, thm2_b_nonorthogonal_obstruction⟩

/-! ## Part 3: `GL(D)`-Equivariant Newton Algebraic Snapping & Quadratic Contraction Laws -/

private lemma thm3_a_equivariance_and_fixed_points :
    (∀ {D : ℕ} (G G_inv A A_inv : Matrix (Fin D) (Fin D) ℝ),
      newtonInvStep (G * A * G_inv) (G * A_inv * G_inv) =
        G * newtonInvStep A A_inv * G_inv) ∧
    (∀ {D : ℕ} (G G_inv A : Matrix (Fin D) (Fin D) ℝ),
      G * G_inv = 1 →
      newtonIdempStep (G * A * G_inv) = G * newtonIdempStep A * G_inv) ∧
    (∀ {D : ℕ} (A A_inv : Matrix (Fin D) (Fin D) ℝ),
      A * A = 1 → A * A_inv = 1 → A_inv = A ∧ newtonInvStep A A_inv = A) ∧
    (∀ {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ),
      A * A = A → newtonIdempStep A = A) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro D G G_inv A A_inv
    unfold newtonInvStep
    rw [Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_add, Matrix.add_mul]
  · intro D G G_inv A hGGinv
    have hGinvG : G_inv * G = 1 := mul_eq_one_comm.mp hGGinv
    have h2 : (G * A * G_inv) * (G * A * G_inv) = G * (A * A) * G_inv :=
      conj_gl_mul_m29 G G_inv A A hGinvG
    have h3 : (G * A * G_inv) * (G * A * G_inv) * (G * A * G_inv) = G * (A * A * A) * G_inv := by
      rw [h2, conj_gl_mul_m29 G G_inv (A * A) A hGinvG]
    unfold newtonIdempStep
    rw [h3, h2, Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_smul, Matrix.smul_mul,
      Matrix.mul_smul, Matrix.smul_mul]
  · intro D A A_inv hAA hAAinv
    have hEq : A_inv = A := by
      calc A_inv = 1 * A_inv := (Matrix.one_mul _).symm
        _ = (A * A) * A_inv := by rw [hAA]
        _ = A * (A * A_inv) := Matrix.mul_assoc _ _ _
        _ = A * 1 := by rw [hAAinv]
        _ = A := Matrix.mul_one _
    refine ⟨hEq, ?_⟩
    rw [hEq]
    unfold newtonInvStep
    ext i j
    simp only [Matrix.smul_apply, Matrix.add_apply, smul_eq_mul]
    ring
  · intro D A hAA
    have hAAA : A * A * A = A := by rw [hAA, hAA]
    unfold newtonIdempStep
    rw [hAAA, hAA]
    ext i j
    simp only [Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul]
    ring

private lemma newton_idemp_poly_identity {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ) :
    let E := A * A - A
    (newtonIdempStep A) * (newtonIdempStep A) - newtonIdempStep A =
      ((4 : ℝ) • E - (3 : ℝ) • (1 : Matrix (Fin D) (Fin D) ℝ)) * (E * E) := by
  intro E
  have hpoly :
      (((3 : Polynomial ℝ) * Polynomial.X ^ 2 - (2 : Polynomial ℝ) * Polynomial.X ^ 3) *
        ((3 : Polynomial ℝ) * Polynomial.X ^ 2 - (2 : Polynomial ℝ) * Polynomial.X ^ 3) -
        ((3 : Polynomial ℝ) * Polynomial.X ^ 2 - (2 : Polynomial ℝ) * Polynomial.X ^ 3)) =
      ((4 : Polynomial ℝ) * (Polynomial.X ^ 2 - Polynomial.X) - (3 : Polynomial ℝ)) *
        ((Polynomial.X ^ 2 - Polynomial.X) * (Polynomial.X ^ 2 - Polynomial.X)) := by
    ring
  have heval := congr_arg (Polynomial.aeval A) hpoly
  have hA2 : Polynomial.aeval A (Polynomial.X ^ 2 : Polynomial ℝ) = A * A := by
    simp [sq]
  have hA3 : Polynomial.aeval A (Polynomial.X ^ 3 : Polynomial ℝ) = A * A * A := by
    simp [pow_succ, Matrix.mul_assoc]
  have h2 : (2 : Matrix (Fin D) (Fin D) ℝ) = (2 : ℝ) • (1 : Matrix (Fin D) (Fin D) ℝ) := by
    rw [← Algebra.algebraMap_eq_smul_one (R := ℝ) (A := Matrix (Fin D) (Fin D) ℝ)]
    exact (map_ofNat (algebraMap ℝ (Matrix (Fin D) (Fin D) ℝ)) 2).symm
  have h3 : (3 : Matrix (Fin D) (Fin D) ℝ) = (3 : ℝ) • (1 : Matrix (Fin D) (Fin D) ℝ) := by
    rw [← Algebra.algebraMap_eq_smul_one (R := ℝ) (A := Matrix (Fin D) (Fin D) ℝ)]
    exact (map_ofNat (algebraMap ℝ (Matrix (Fin D) (Fin D) ℝ)) 3).symm
  have h4 : (4 : Matrix (Fin D) (Fin D) ℝ) = (4 : ℝ) • (1 : Matrix (Fin D) (Fin D) ℝ) := by
    rw [← Algebra.algebraMap_eq_smul_one (R := ℝ) (A := Matrix (Fin D) (Fin D) ℝ)]
    exact (map_ofNat (algebraMap ℝ (Matrix (Fin D) (Fin D) ℝ)) 4).symm
  have hN : Polynomial.aeval A
      ((3 : Polynomial ℝ) * Polynomial.X ^ 2 - (2 : Polynomial ℝ) * Polynomial.X ^ 3) =
      newtonIdempStep A := by
    rw [map_sub, map_mul, map_mul, map_ofNat, map_ofNat, hA2, hA3, h3, h2,
      Matrix.smul_mul, Matrix.one_mul, Matrix.smul_mul, Matrix.one_mul]
    rfl
  have hE : Polynomial.aeval A (Polynomial.X ^ 2 - Polynomial.X : Polynomial ℝ) = E := by
    simp [E, sq]
  have hL : Polynomial.aeval A
      ((4 : Polynomial ℝ) * (Polynomial.X ^ 2 - Polynomial.X) - (3 : Polynomial ℝ)) =
      (4 : ℝ) • E - (3 : ℝ) • (1 : Matrix (Fin D) (Fin D) ℝ) := by
    rw [map_sub, map_mul, map_ofNat, map_ofNat, hE, h4, h3, Matrix.smul_mul, Matrix.one_mul]
  simpa only [map_sub, map_mul, hN, hE, hL] using heval

private lemma thm3_b_matrix_quadratic_contraction :
    -- Involution Newton exact matrix identity & Frobenius defect quadratic bound
    (∀ {D : ℕ} (A A_inv : Matrix (Fin D) (Fin D) ℝ),
      A * A_inv = 1 →
      let E := A * A - 1
      (newtonInvStep A A_inv) * (newtonInvStep A A_inv) - 1 =
        (1 / 4 : ℝ) • ((A_inv * A_inv) * (E * E)) ∧
      involutionDefect (newtonInvStep A A_inv) ≤
        (1 / 16 : ℝ) * ZeroNNFrontier.frobSq (A_inv * A_inv) * (involutionDefect A) ^ 2) ∧
    -- Idempotent Newton exact universal matrix identity & Frobenius defect quadratic bound (NO invertibility)
    (∀ {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ),
      let E := A * A - A
      (newtonIdempStep A) * (newtonIdempStep A) - newtonIdempStep A =
        ((4 : ℝ) • E - (3 : ℝ) • (1 : Matrix (Fin D) (Fin D) ℝ)) * (E * E) ∧
      idempDefect (newtonIdempStep A) ≤
        ZeroNNFrontier.frobSq ((4 : ℝ) • E - (3 : ℝ) • (1 : Matrix (Fin D) (Fin D) ℝ)) *
          (idempDefect A) ^ 2) := by
  constructor
  · intro D A A_inv hR E
    have hL : A_inv * A = 1 := mul_eq_one_comm.mp hR
    have hAE : A_inv * E = A - A_inv := by
      dsimp only [E]
      rw [Matrix.mul_sub, Matrix.mul_one, ← Matrix.mul_assoc, hL, Matrix.one_mul]
    have hEA : E * A_inv = A - A_inv := by
      dsimp only [E]
      rw [Matrix.sub_mul, Matrix.one_mul, Matrix.mul_assoc, hR, Matrix.mul_one]
    have hComm : A_inv * E = E * A_inv := hAE.trans hEA.symm
    have hRHS : (A_inv * A_inv) * (E * E) = A * A - 1 - 1 + A_inv * A_inv := by
      calc (A_inv * A_inv) * (E * E)
          = A_inv * (A_inv * E) * E := by simp [Matrix.mul_assoc]
        _ = A_inv * (E * A_inv) * E := by rw [hComm]
        _ = (A_inv * E) * (A_inv * E) := by simp [Matrix.mul_assoc]
        _ = (A - A_inv) * (A - A_inv) := by rw [hAE]
        _ = A * A - A * A_inv - A_inv * A + A_inv * A_inv := by
            rw [Matrix.sub_mul, Matrix.mul_sub, Matrix.mul_sub]; abel
        _ = A * A - 1 - 1 + A_inv * A_inv := by rw [hR, hL]
    have hLHS : (newtonInvStep A A_inv) * (newtonInvStep A A_inv) - 1 =
        (1 / 4 : ℝ) • ((A_inv * A_inv) * (E * E)) := by
      rw [hRHS]
      unfold newtonInvStep
      rw [Matrix.smul_mul, Matrix.mul_smul, smul_smul,
        Matrix.add_mul, Matrix.mul_add, Matrix.mul_add, hR, hL]
      ext i j
      simp only [Matrix.sub_apply, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
      ring
    refine ⟨hLHS, ?_⟩
    unfold involutionDefect
    rw [hLHS, frobSq_smul_m29]
    have hmul1 : ZeroNNFrontier.frobSq ((A_inv * A_inv) * (E * E)) ≤
        ZeroNNFrontier.frobSq (A_inv * A_inv) * ZeroNNFrontier.frobSq (E * E) :=
      frobSq_mul_le_m29 (A_inv * A_inv) (E * E)
    have hmul2 : ZeroNNFrontier.frobSq (E * E) ≤
        ZeroNNFrontier.frobSq E * ZeroNNFrontier.frobSq E :=
      frobSq_mul_le_m29 E E
    have hcomb : ZeroNNFrontier.frobSq ((A_inv * A_inv) * (E * E)) ≤
        ZeroNNFrontier.frobSq (A_inv * A_inv) * (ZeroNNFrontier.frobSq E) ^ 2 := by
      rw [sq]
      exact le_trans hmul1 (mul_le_mul_of_nonneg_left hmul2 (frobSq_nonneg_m29 _))
    have hc : ((1 / 4 : ℝ) ^ 2) = (1 / 16 : ℝ) := by norm_num
    rw [hc, mul_assoc (1 / 16 : ℝ)]
    exact mul_le_mul_of_nonneg_left hcomb (by norm_num : (0 : ℝ) ≤ 1 / 16)
  · intro D A E
    have hid := newton_idemp_poly_identity A
    refine ⟨hid, ?_⟩
    unfold idempDefect
    rw [hid]
    have hmul1 := frobSq_mul_le_m29
      ((4 : ℝ) • E - (3 : ℝ) • (1 : Matrix (Fin D) (Fin D) ℝ)) (E * E)
    have hmul2 := frobSq_mul_le_m29 E E
    rw [sq]
    exact le_trans hmul1 (mul_le_mul_of_nonneg_left hmul2 (frobSq_nonneg_m29 _))

private lemma thm3_c_scalar_basin_witnesses :
    -- Scalar involution quadratic residual identity
    (∀ x : ℝ, x ≠ 0 → (scalarNewtonInv x) ^ 2 - 1 = (x ^ 2 - 1) ^ 2 / (4 * x ^ 2)) ∧
    -- Scalar idempotent factorizations & exact symmetry around 1/2
    (∀ x : ℝ,
      scalarNewtonIdemp x = x ^ 2 * (3 - 2 * x) ∧
      scalarNewtonIdemp x - 1 = -((1 - x) ^ 2) * (1 + 2 * x) ∧
      scalarNewtonIdemp (1 - x) = 1 - scalarNewtonIdemp x) ∧
    -- Quadratic upper bounds on the full 1/2-balls around 0 and 1
    (∀ x : ℝ, |x| < 1 / 2 → |scalarNewtonIdemp x| ≤ 4 * |x| ^ 2) ∧
    (∀ x : ℝ, |x - 1| < 1 / 2 → |scalarNewtonIdemp x - 1| ≤ 4 * |x - 1| ^ 2) ∧
    -- Strict one-step contraction on the two-sided 1/4-balls and full interior halves
    (∀ x : ℝ, |x| ≤ 1 / 4 → x ≠ 0 → |scalarNewtonIdemp x| < |x|) ∧
    (∀ x : ℝ, 0 < x → x < 1 / 2 → 0 < scalarNewtonIdemp x ∧ scalarNewtonIdemp x < x) ∧
    (∀ x : ℝ, |x - 1| ≤ 1 / 4 → x ≠ 1 → |scalarNewtonIdemp x - 1| < |x - 1|) ∧
    (∀ x : ℝ, 1 / 2 < x → x < 1 → x < scalarNewtonIdemp x ∧ scalarNewtonIdemp x < 1) ∧
    -- Exact one-step basin trapping into [0, 1/2) and (1/2, 1]
    (∀ x : ℝ, (1 - Real.sqrt 3) / 2 < x → x < 1 / 2 →
      0 ≤ scalarNewtonIdemp x ∧ scalarNewtonIdemp x < 1 / 2) ∧
    (∀ x : ℝ, 1 / 2 < x → x < (1 + Real.sqrt 3) / 2 →
      1 / 2 < scalarNewtonIdemp x ∧ scalarNewtonIdemp x ≤ 1) ∧
    -- Sharpness witnesses: |x| < 1/2 alone permits escape past 1/2 (and symmetrically for |x - 1| < 1/2)
    (|(-2 / 5 : ℝ)| < 1 / 2 ∧
     1 / 2 < scalarNewtonIdemp (-2 / 5) ∧
     |(-2 / 5 : ℝ)| < |scalarNewtonIdemp (-2 / 5)|) ∧
    (|(7 / 5 : ℝ) - 1| < 1 / 2 ∧
     scalarNewtonIdemp (7 / 5) < 1 / 2 ∧
     |(7 / 5 : ℝ) - 1| < |scalarNewtonIdemp (7 / 5) - 1|) := by
  have hfac : ∀ x : ℝ,
      scalarNewtonIdemp x = x ^ 2 * (3 - 2 * x) ∧
      scalarNewtonIdemp x - 1 = -((1 - x) ^ 2) * (1 + 2 * x) ∧
      scalarNewtonIdemp (1 - x) = 1 - scalarNewtonIdemp x := fun x => by
    unfold scalarNewtonIdemp; refine ⟨by ring, by ring, by ring⟩
  have hquad0 : ∀ x : ℝ, |x| < 1 / 2 → |scalarNewtonIdemp x| ≤ 4 * |x| ^ 2 := by
    intro x hx
    have hxb := abs_lt.mp hx
    have hpos : 0 ≤ 3 - 2 * x := by linarith
    have hle4 : 3 - 2 * x ≤ 4 := by linarith
    rw [(hfac x).1, abs_mul, abs_pow, abs_of_nonneg hpos]
    have hsq : 0 ≤ |x| ^ 2 := sq_nonneg _
    nlinarith [hle4, hsq]
  have hquad1 : ∀ x : ℝ, |x - 1| < 1 / 2 → |scalarNewtonIdemp x - 1| ≤ 4 * |x - 1| ^ 2 := by
    intro x hx
    have h1x : |1 - x| < 1 / 2 := by rwa [abs_sub_comm]
    have h := hquad0 (1 - x) h1x
    have hsym : scalarNewtonIdemp x - 1 = -(scalarNewtonIdemp (1 - x)) := by
      have hs := (hfac x).2.2; linarith
    rw [hsym, abs_neg, abs_sub_comm x 1]
    exact h
  have hcontr0_ball : ∀ x : ℝ, |x| ≤ 1 / 4 → x ≠ 0 → |scalarNewtonIdemp x| < |x| := by
    intro x hx hne
    have hxb := abs_le.mp hx
    have hpos : 0 ≤ 3 - 2 * x := by linarith
    have hlt4 : 3 - 2 * x < 4 := by linarith
    have habs_pos : 0 < |x| := abs_pos.mpr hne
    rw [(hfac x).1, abs_mul, abs_pow, abs_of_nonneg hpos]
    have h1 : |x| ^ 2 * (3 - 2 * x) < |x| ^ 2 * 4 :=
      mul_lt_mul_of_pos_left hlt4 (sq_pos_of_pos habs_pos)
    have h2 : |x| ^ 2 * 4 ≤ |x| := by
      rw [sq]
      nlinarith
    exact lt_of_lt_of_le h1 h2
  have hcontr0_half : ∀ x : ℝ, 0 < x → x < 1 / 2 →
      0 < scalarNewtonIdemp x ∧ scalarNewtonIdemp x < x := by
    intro x hx0 hx1
    rw [(hfac x).1]
    constructor
    · have h3 : 0 < 3 - 2 * x := by linarith
      exact mul_pos (sq_pos_of_pos hx0) h3
    · have hdiff : x - x ^ 2 * (3 - 2 * x) = x * (1 - x) * (1 - 2 * x) := by ring
      have hpos : 0 < x * (1 - x) * (1 - 2 * x) :=
        mul_pos (mul_pos hx0 (by linarith)) (by linarith)
      linarith [hdiff, hpos]
  have hcontr1_ball : ∀ x : ℝ, |x - 1| ≤ 1 / 4 → x ≠ 1 → |scalarNewtonIdemp x - 1| < |x - 1| := by
    intro x hx hne
    have h1x_le : |1 - x| ≤ 1 / 4 := by rwa [abs_sub_comm]
    have h1x_ne : 1 - x ≠ 0 := sub_ne_zero.mpr hne.symm
    have h := hcontr0_ball (1 - x) h1x_le h1x_ne
    have hsym : scalarNewtonIdemp x - 1 = -(scalarNewtonIdemp (1 - x)) := by
      have hs := (hfac x).2.2; linarith
    rw [hsym, abs_neg, abs_sub_comm x 1]
    exact h
  have hcontr1_half : ∀ x : ℝ, 1 / 2 < x → x < 1 →
      x < scalarNewtonIdemp x ∧ scalarNewtonIdemp x < 1 := by
    intro x hx0 hx1
    have h := hcontr0_half (1 - x) (by linarith) (by linarith)
    have hsym := (hfac x).2.2
    constructor <;> linarith
  have htrap0 : ∀ x : ℝ, (1 - Real.sqrt 3) / 2 < x → x < 1 / 2 →
      0 ≤ scalarNewtonIdemp x ∧ scalarNewtonIdemp x < 1 / 2 := by
    intro x hlo hhi
    constructor
    · rw [(hfac x).1]
      exact mul_nonneg (sq_nonneg x) (by linarith)
    · have hdiff : 1 / 2 - scalarNewtonIdemp x =
          (1 - 2 * x) * (3 / 4 - (1 / 2 - x) ^ 2) := by
        unfold scalarNewtonIdemp; ring
      have hsqrt_pos : 0 ≤ Real.sqrt 3 := Real.sqrt_nonneg 3
      have h0 : 0 < 1 / 2 - x := by linarith
      have h1 : 1 / 2 - x < Real.sqrt 3 / 2 := by linarith
      have hsq : (1 / 2 - x) ^ 2 < (Real.sqrt 3 / 2) ^ 2 := by nlinarith [hsqrt_pos, h0, h1]
      have hsq3 : (Real.sqrt 3 / 2) ^ 2 = 3 / 4 := by
        rw [div_pow, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 3)]; norm_num
      have hf2 : 0 < 3 / 4 - (1 / 2 - x) ^ 2 := by linarith
      have hf1 : 0 < 1 - 2 * x := by linarith
      have hpos : 0 < 1 / 2 - scalarNewtonIdemp x := by
        rw [hdiff]; exact mul_pos hf1 hf2
      linarith
  have htrap1 : ∀ x : ℝ, 1 / 2 < x → x < (1 + Real.sqrt 3) / 2 →
      1 / 2 < scalarNewtonIdemp x ∧ scalarNewtonIdemp x ≤ 1 := by
    intro x hlo hhi
    have h := htrap0 (1 - x) (by linarith) (by linarith)
    have hsym := (hfac x).2.2
    constructor <;> linarith
  refine ⟨?_, hfac, hquad0, hquad1, hcontr0_ball, hcontr0_half, hcontr1_ball, hcontr1_half,
    htrap0, htrap1, ?_, ?_⟩
  · intro x hx
    unfold scalarNewtonInv
    field_simp
    ring
  · unfold scalarNewtonIdemp; norm_num
  · unfold scalarNewtonIdemp; norm_num

/-- **THEOREM 3 (`root := .mathematics`):**
`GL(D)`-Equivariant Newton Algebraic Snapping & Quadratic Contraction Laws:
1. **(3a) Exact `GL(D)` Equivariance & Fixed-Point Preservation:**
   `newtonInvStep` and `newtonIdempStep` commute identically with similarity conjugation
   `X ↦ G * X * G_inv`, and preserve exact algebraic fixed points:
   `A * A = 1 → A * A_inv = 1 → A_inv = A ∧ newtonInvStep A A_inv = A`, and
   `A * A = A → newtonIdempStep A = A`.
2. **(3b) Exact Matrix Quadratic Residual Identities & Frobenius Defect Contraction (Arbitrary `D`):**
   - Involution Newton Law: whenever `A * A_inv = 1`, setting `E := A * A - 1`, proves
     `(newtonInvStep A A_inv) * (newtonInvStep A A_inv) - 1 = (1 / 4) • ((A_inv * A_inv) * (E * E))`
     and `involutionDefect (newtonInvStep A A_inv) ≤ (1 / 16) * frobSq (A_inv * A_inv) * (involutionDefect A)^2`.
   - Idempotent Newton Law (NO invertibility required): for ANY `A : Mat_D(ℝ)`, setting
     `E := A * A - A`, proves `(newtonIdempStep A)^2 - newtonIdempStep A = (4 • E - 3 • 1) * (E * E)`
     and `idempDefect (newtonIdempStep A) ≤ frobSq (4 • E - 3 • 1) * (idempDefect A)^2`.
3. **(3c) Exact Scalar Basin Contraction Witnesses & Sharp Boundary Analysis:**
   Proves the exact scalar involution residual identity
   `(scalarNewtonInv x)^2 - 1 = (x^2 - 1)^2 / (4 * x^2)` (`x ≠ 0`), exact idempotent factorizations
   and symmetry around `1 / 2`, quadratic upper envelopes `≤ 4 * |x|^2` / `≤ 4 * |x - 1|^2` on the
   full `1 / 2`-balls, strict one-step contraction on the two-sided `1 / 4`-balls and full interior
   halves `(0, 1 / 2)` / `(1 / 2, 1)`, exact one-step basin trapping on `((1 - √3) / 2, 1 / 2)` /
   `(1 / 2, (1 + √3) / 2)`, and exact sharpness counterexamples at `x = -2 / 5` and `x = 7 / 5`
   showing that `|x| < 1 / 2` alone permits escape across `1 / 2` into the opposite basin. -/
theorem gl_equivariant_newton_algebraic_snapping_quadratic_contraction :
    -- (3a) Exact GL(D) equivariance & fixed-point preservation
    ((∀ {D : ℕ} (G G_inv A A_inv : Matrix (Fin D) (Fin D) ℝ),
        newtonInvStep (G * A * G_inv) (G * A_inv * G_inv) =
          G * newtonInvStep A A_inv * G_inv) ∧
     (∀ {D : ℕ} (G G_inv A : Matrix (Fin D) (Fin D) ℝ),
        G * G_inv = 1 →
        newtonIdempStep (G * A * G_inv) = G * newtonIdempStep A * G_inv) ∧
     (∀ {D : ℕ} (A A_inv : Matrix (Fin D) (Fin D) ℝ),
        A * A = 1 → A * A_inv = 1 → A_inv = A ∧ newtonInvStep A A_inv = A) ∧
     (∀ {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ),
        A * A = A → newtonIdempStep A = A)) ∧
    -- (3b) Exact matrix quadratic residual identities & Frobenius defect contraction
    ((∀ {D : ℕ} (A A_inv : Matrix (Fin D) (Fin D) ℝ),
        A * A_inv = 1 →
        let E := A * A - 1
        (newtonInvStep A A_inv) * (newtonInvStep A A_inv) - 1 =
          (1 / 4 : ℝ) • ((A_inv * A_inv) * (E * E)) ∧
        involutionDefect (newtonInvStep A A_inv) ≤
          (1 / 16 : ℝ) * ZeroNNFrontier.frobSq (A_inv * A_inv) * (involutionDefect A) ^ 2) ∧
     (∀ {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ),
        let E := A * A - A
        (newtonIdempStep A) * (newtonIdempStep A) - newtonIdempStep A =
          ((4 : ℝ) • E - (3 : ℝ) • (1 : Matrix (Fin D) (Fin D) ℝ)) * (E * E) ∧
        idempDefect (newtonIdempStep A) ≤
          ZeroNNFrontier.frobSq ((4 : ℝ) • E - (3 : ℝ) • (1 : Matrix (Fin D) (Fin D) ℝ)) *
            (idempDefect A) ^ 2)) ∧
    -- (3c) Exact scalar basin contraction & sharpness witnesses
    ((∀ x : ℝ, x ≠ 0 → (scalarNewtonInv x) ^ 2 - 1 = (x ^ 2 - 1) ^ 2 / (4 * x ^ 2)) ∧
     (∀ x : ℝ,
        scalarNewtonIdemp x = x ^ 2 * (3 - 2 * x) ∧
        scalarNewtonIdemp x - 1 = -((1 - x) ^ 2) * (1 + 2 * x) ∧
        scalarNewtonIdemp (1 - x) = 1 - scalarNewtonIdemp x) ∧
     (∀ x : ℝ, |x| < 1 / 2 → |scalarNewtonIdemp x| ≤ 4 * |x| ^ 2) ∧
     (∀ x : ℝ, |x - 1| < 1 / 2 → |scalarNewtonIdemp x - 1| ≤ 4 * |x - 1| ^ 2) ∧
     (∀ x : ℝ, |x| ≤ 1 / 4 → x ≠ 0 → |scalarNewtonIdemp x| < |x|) ∧
     (∀ x : ℝ, 0 < x → x < 1 / 2 → 0 < scalarNewtonIdemp x ∧ scalarNewtonIdemp x < x) ∧
     (∀ x : ℝ, |x - 1| ≤ 1 / 4 → x ≠ 1 → |scalarNewtonIdemp x - 1| < |x - 1|) ∧
     (∀ x : ℝ, 1 / 2 < x → x < 1 → x < scalarNewtonIdemp x ∧ scalarNewtonIdemp x < 1) ∧
     (∀ x : ℝ, (1 - Real.sqrt 3) / 2 < x → x < 1 / 2 →
        0 ≤ scalarNewtonIdemp x ∧ scalarNewtonIdemp x < 1 / 2) ∧
     (∀ x : ℝ, 1 / 2 < x → x < (1 + Real.sqrt 3) / 2 →
        1 / 2 < scalarNewtonIdemp x ∧ scalarNewtonIdemp x ≤ 1) ∧
     (|(-2 / 5 : ℝ)| < 1 / 2 ∧
      1 / 2 < scalarNewtonIdemp (-2 / 5) ∧
      |(-2 / 5 : ℝ)| < |scalarNewtonIdemp (-2 / 5)|) ∧
     (|(7 / 5 : ℝ) - 1| < 1 / 2 ∧
      scalarNewtonIdemp (7 / 5) < 1 / 2 ∧
      |(7 / 5 : ℝ) - 1| < |scalarNewtonIdemp (7 / 5) - 1|)) :=
  ⟨thm3_a_equivariance_and_fixed_points, thm3_b_matrix_quadratic_contraction,
   thm3_c_scalar_basin_witnesses⟩

/-! ## Registered Rung-0 NodeMeta Entries -/

section RegisteredNodes

def node_centered_affine_hankel_cancellation_and_discrete_noise_recovery : NodeMeta :=
  { decl := ``centered_affine_hankel_cancellation_and_discrete_noise_recovery,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CENTERED AFFINE HANKEL REALIZATION & DISCRETE BIT-FLIP NOISE CANCELLATION: proves homogeneous affine operator monoid laws homAffine 1 0 = 1, homAffine M₂ c₂ * homAffine M₁ c₁ = homAffine (M₂ * M₁) (c₂ + M₂ *ᵥ c₁), and (homAffine M c) *ᵥ (homVec z) = homVec (M *ᵥ z + c); proves exact factorized Hankel similarity recovery U_L * H_bg * V_R = 1 and U_L * H_w * V_R = G * Aᵀ * G_inv (absorbing invertible background mixing L, R into the GL(D) gauge (G, G_inv) whenever U_L (Z Lᵀ) = G, (Rᵀ Θᵀ) V_R = G_inv, G G_inv = 1, implying G_inv G = 1); proves symmetric bit-flip scaling flipAtten p = 1 - 2p scales H_bg and H_w by (1 - 2p)² and cancels identically for p ≠ 1/2 under ((1 - 2p)²)⁻¹ • ..., with exact algebraic agreement inversion (1 - √(2 sameProbeAgree p - 1)) / 2 = p for all p ≤ 1/2; constructs concrete D = 5 homogeneous 3-register + commuting decoy witness (sw01_5, sw12_5, sw02_5, copy01_5, reset0_5 = homAffine resetLin4 resetShift4, decoyFlip_5) verifying involutions, singular idempotents, non-normal copy01_5, frobSq (decoyFlip_5 - 1) = 4, exact decoy commutativity with all 5 active operators, and 4 non-zero active commutators",
    paper := "Foundation/Rung0_Substrate/RawTokenHankelRealizationAndNewtonSnapping.lean (Module 29, Part 1)" }

def node_gl_similarity_invariance_of_algebraic_defects_and_nonorthogonal_obstruction : NodeMeta :=
  { decl := ``gl_similarity_invariance_of_algebraic_defects_and_nonorthogonal_obstruction,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "GL(D) SIMILARITY INVARIANCE OF ALGEBRAIC DEFECT ZERO LOCI & NON-ORTHOGONAL OBSTRUCTION: proves for any D : ℕ and invertible G, G_inv (G * G_inv = 1, hence G_inv * G = 1) exact similarity conjugation of A² - 1, A² - A, and matComm A B, exact GL(D) invariance of the zero loci involutionDefect = 0, idempDefect = 0, and maxPairCommCurv = 0, and exact determinant invariance (G * A * G_inv).det = A.det; proves concrete D = 2 non-orthogonal shear gauge obstruction (shearGauge2 = ![![1, 1], ![0, 1]], orthDefect = 3 ≠ 0) where orthogonal swap2 (orthDefect = 0) breaks orthogonality under conjugation (orthDefect (shearGauge2 * swap2 * shearGauge2Inv) = 3 > 0) while preserving involutionDefect = 0 and idempDefect (shearGauge2 * proj2 * shearGauge2Inv) = 0",
    paper := "Foundation/Rung0_Substrate/RawTokenHankelRealizationAndNewtonSnapping.lean (Module 29, Part 2)" }

def node_gl_equivariant_newton_algebraic_snapping_quadratic_contraction : NodeMeta :=
  { decl := ``gl_equivariant_newton_algebraic_snapping_quadratic_contraction,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "GL(D)-EQUIVARIANT NEWTON ALGEBRAIC SNAPPING & ONE-STEP QUADRATIC RESIDUAL BOUNDS: defines newtonInvStep A A_inv = (1/2) • (A + A_inv) and inverse-free newtonIdempStep A = 3 A² - 2 A³; proves exact GL(D) similarity equivariance and exact fixed-point preservation (A² = 1 ∧ A A_inv = 1 → A_inv = A ∧ newtonInvStep A A_inv = A; A² = A → newtonIdempStep A = A); proves exact arbitrary-dimension matrix quadratic residual identities (newtonInvStep A A_inv)² - 1 = (1/4) • (A_inv² * E²) (when A * A_inv = 1) and (newtonIdempStep A)² - newtonIdempStep A = (4 E - 3 I) * E² (no invertibility required) with one-step Frobenius-squared quadratic defect bounds ≤ (1/16) ‖A_inv²‖_F² (involutionDefect A)² and ≤ ‖4 E - 3 I‖_F² (idempDefect A)²; proves exact scalar involution residual identity, scalar idempotent factorizations and symmetry around 1/2, quadratic envelopes ≤ 4 |x|² and ≤ 4 |x - 1|² on |x| < 1/2 and |x - 1| < 1/2, strict one-step contraction on |x| ≤ 1/4, (0, 1/2), |x - 1| ≤ 1/4, (1/2, 1), exact one-step trapping on ((1 - √3)/2, 1/2) and (1/2, (1 + √3)/2), and 1/2-ball escape witnesses at x = -2/5 and x = 7/5",
    paper := "Foundation/Rung0_Substrate/RawTokenHankelRealizationAndNewtonSnapping.lean (Module 29, Part 3)" }

end RegisteredNodes

end

end Foundation.Rung0.RawTokenHankelRealizationAndNewtonSnapping
