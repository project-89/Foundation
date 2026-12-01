/-
Rung 0 (substrate) — CHIRAL PLATONIC GAUGE CRYSTAL SECOND-VARIATION STABILITY, ZERO-VERIFIER
HOLONOMY-DEFECT PRECISION, & QUARTIC FILLER-VS-OPERATOR CURVATURE SEPARATION (Module 27).

Addresses the second-variation clause of Module 26 Theorem 1(c)'s HARD BOUNDARY (for `p > -1/2`)
and proves three deterministic algebraic/analytic laws underlying Modules 25–26, Exp 24C, and Exp 25:
  1. Proves the exact closed-form second variation of `log Ĉ_p^gauge` along the radius-2
     Frobenius-sphere retraction `sphereRetract V t` at the integer `su(2)_L` Gauge Crystal
     `selfDualSU2_4`:
       d²/dt²|_{t=0} log Ĉ_p^gauge(sphereRetract V t) = -(1/3) · chiralEnergy(V) - ((1 + 2p)/3) · shearEnergy(V)
     together with exact Parseval tangent energy splitting, exact `so(4)`/`su(2)_L` adjoint-orbit
     tangent-space kernel characterization, directional strict local maximality along `sphereRetract V t`
     for every skew tangent `V` outside that adjoint-orbit tangent space when `p > -1/2`, sharp
     destabilization for every `p < -1/2` via `shearWitnessV`, the right-handed twin
     `antiSelfDualSU2_4`, and 3× curvature dominance of pure chirality over the Gram-matched
     mixed-chirality triple `achiralMixTriple := (S₀, S₁, R₂)`.
  2. Proves the `O(D)`-gauge-invariant **Zero-Verifier Holonomy Defect Law** (involution,
     inverse-pair, triangular plaquette, and `B_3`/`S_3` braid relation defects): identically `0` iff
     the exact algebraic group relation holds, invariant under arbitrary orthogonal basis changes `U`,
     and strictly positive on relation-violating confident misconceptions even when draw-to-draw
     `selfConsistencyVariance = 0` (exact planar formula `involutionDefect (planarRot2 θ) = 8 sin² θ`
     for `planarRot2 θ ∈ SO(2)`, plus concrete `D = 4` `SO(4)` quarter-turn misconception vs.
     signed-transposition witnesses).
  3. Proves the **Involution-Safe Group-Commutator Quartic Suppression Law**: shows that naive
     skew-part extraction `(1/2)(R - Rᵀ)` vanishes identically on every symmetric matrix (`Rᵀ = R`,
     including the three `SO(4)` symmetric involutions `s3R12, s3R23, s3R13`), while
     `frobSq (matComm s3R12 s3R23) = 6` and `groupCommCurv s3Triple4 = 18`; proves the
     non-asymptotic shift identity `matComm A B = matComm (A - 1) (B - 1)`, `O(D)` conjugation
     invariance, and universal quartic bound
       `frobSq (matComm A B) ≤ 4 * frobSq (A - 1) * frobSq (B - 1)`,
     giving non-asymptotic `4 ε⁴` filler-filler and `4 ε² Δ²` filler-operator upper bounds, plus a
     concrete `D = 4` `SO(4)` witness `s3WithDecoy4 := ![s3R12, s3R23, -1]` where the central decoy
     `-1` has 2× larger squared linear distance (`16 > 8`) than `s3R12, s3R23` yet exact
     `marginalGroupCurv = 0` while both signed transpositions score `6 > 0`.

Imports: `Mathlib`, `Foundation.Meta`, `Foundation.Rung0_Substrate.Capital`,
`Foundation.Rung0_Substrate.ZeroNNFrontierTheorems`,
`Foundation.Rung0_Substrate.SpectralLoheNystromDuality`,
`Foundation.Rung0_Substrate.GaugeCoherenceCapitalAndMetriplecticDynamics`,
`Foundation.Rung0_Substrate.UnifiedGaugeMetriplecticAscent`.

WHAT IS PROVEN (3 registered Rung-0 headline theorems with `NodeMeta` declarations; 0 `sorry`,
standard Lean axioms `[propext, Classical.choice, Quot.sound]` only; all `root := .mathematics`):

1. **Chiral Platonic Gauge Crystal Second-Variation Stability & Sharp `p = -1/2` Phase Transition
   (`selfDualSU2_second_variation_hessian_and_chiral_stability`, `root := .mathematics`):**
   - **(1a) Orthogonal `so(4) = su(2)_L ⊕ su(2)_R` Split, Parseval Energy Splitting, & Adjoint-Orbit
     Tangent-Space Characterization:** Constructs the right-handed chiral twin `antiSelfDualSU2_4`,
     proves `[R_a, S_b] = 0`, `⟨R_a, S_b⟩_F = 0`, Parseval energy splitting
     `∑ ‖V_a‖_F² = orbitEnergy V + shearEnergy V + chiralEnergy V` for every skew tangent triple `V`
     (`V_aᵀ = -V_a`, `⟨V_a, S_a⟩_F = 0`), exact kernel characterization
     `shearEnergy V = 0 ∧ chiralEnergy V = 0 ↔ ∃ c : Fin 3 → ℝ, ∀ a, V a = [∑ c_k S_k, S_a]`, AND
     exact equivalence with the full `so(4)` adjoint-orbit tangent space
     `(∃ c : Fin 3 → ℝ, ∀ a, V a = [∑ c_k S_k, S_a]) ↔ (∃ W, Wᵀ = -W ∧ ∀ a, V a = [W, S_a])`.
   - **(1b) Exact Sphere-Retraction Second Variation:** Along the normalized-linear radius-2
     Frobenius-sphere retraction `sphereRetract V t a = (2 / √(4 + t²‖V_a‖_F²)) • (S_a + t V_a)`,
     proves skew-symmetry and constant radius `frobSq = 4` for ALL `t : ℝ`,
     `sphereRetract V 0 a = selfDualSU2_4 a`, entrywise tangency `HasDerivAt` `V a i j` at `t = 0`,
     vanishing first derivative of `log Ĉ_p^gauge`, AND exact closed-form second derivative at
     `t = 0` for EVERY `p : ℝ` and EVERY skew tangent triple `V`:
       `HasDerivAt (deriv (fun s => Real.log (normalizedGaugeCapital p (sphereRetract V s)))) (-(1/3) * chiralEnergy V - ((1 + 2*p)/3) * shearEnergy V) 0`.
   - **(1c) Sharp `p = -1/2` Phase Boundary & Directional Strict Local Maximality Off the `so(4)`
     Adjoint-Orbit Tangent Space (`p > -1/2`):** For `p ≥ -1/2`, the quadratic expression
     `-(1/3) * chiralEnergy V - ((1 + 2*p)/3) * shearEnergy V` is `≤ 0` for every `V` (and equals
     the second variation at `t = 0` for skew tangent `V`); for `p > -1/2` and skew tangent `V`, it
     equals `0` iff `V` lies in the `su(2)_L`- (equivalently `so(4)`-) adjoint-orbit tangent space,
     and for every skew tangent `V` outside that tangent space there exists `δ > 0` such that
     `∀ t, 0 < |t| → |t| < δ → normalizedGaugeCapital p (sphereRetract V t) < normalizedGaugeCapital p selfDualSU2_4`;
     for `p < -1/2`, the explicit skew tangent witness `shearWitnessV` (`orbitEnergy = 0`,
     `chiralEnergy = 0`, `shearEnergy = 8`) gives strictly positive second variation
     `-((1 + 2*p)/3) * 8 > 0`.
   - **(1d) Chiral Twin Equilibrium & 3× Dominance Over Mixed-Chirality Triple:** Proves
     `antiSelfDualSU2_4` is an identical stationary Platonic Gauge Crystal (`gaugeGram = 2 • 1`,
     `PR = 3`, `F = 48`, `F̂ = 4/3`, `Ĉ_p = (4/3)·3^p`,
     `∀ p a, gaugeSphericalGrad p antiSelfDualSU2_4 a = 0`), whereas the norm- and Gram-matched
     mixed-chirality triple `achiralMixTriple` `(S₀, S₁, R₂)` has identical `gaugeGram = 2 • 1`
     and `PR = 3` yet `3×` lower curvature (`F = 16`, `F̂ = 4/9`,
     `Ĉ_p = (4/9)·3^p < normalizedGaugeCapital p selfDualSU2_4` for all `p : ℝ`).

2. **Zero-Verifier Holonomy Defect Invariance & Relation-Violating Misconception Detection
   (`holonomy_defect_gauge_invariance_and_zero_verifier_misconception_detection`, `root := .mathematics`):**
   - **(2a) Exact `O(D)` Conjugation Invariance & Nonnegativity:** Proves `involutionDefect`,
     `inversePairDefect`, `plaquetteDefect`, and `braidS3Defect` are all `≥ 0` and identically
     invariant under any orthogonal change of basis `Uᵀ U = 1 ∧ U Uᵀ = 1` (`R ↦ U R Uᵀ`).
   - **(2b) Exact Zero-Defect Characterization:** Each defect equals `0` iff its exact algebraic
     group relation holds (`R * R = 1`, `R₁ * R₂ = 1`, `R₀₁ * R₁₂ * R₂₀ = 1`, `R₁ * R₂ * R₁ = R₂ * R₁ * R₂`).
   - **(2c) Relation-Violating Confident Misconceptions vs. Zero-Verifier Detection:** Proves that
     any constant repeated-draw sequence `fun _ => R` has `selfConsistencyVariance = 0` regardless
     of correctness, whereas `R * R ≠ 1 → 0 < involutionDefect R`; proves `planarRot2 θ ∈ SO(2)`
     (`Rᵀ R = 1, det = 1`) and `involutionDefect (planarRot2 θ) = 8 * (Real.sin θ) ^ 2`
     (`= 0 ↔ Real.sin θ = 0`); plus a concrete `D = 4` `SO(4)` witness contrasting a 100%-consistent
     `90°` quarter-turn `brokenFlip90_4` (`Rᵀ R = 1, det = 1, R² ≠ 1, selfConsistencyVariance = 0`,
     `involutionDefect = 8 > 0`) against distinct non-trivial `SO(4)` signed transposition matrices
     `s3R12, s3R23` (`Rᵀ R = 1, det = 1, R ≠ 1, s3R12 ≠ s3R23`) with exact `0` involution and
     braid defect.

3. **Involution-Safe Group-Commutator Quartic Filler Suppression & Abelian Decoy Rejection
   (`group_commutator_quartic_filler_suppression_and_abelian_blindness`, `root := .mathematics`):**
   - **(3a) Exact Involution Trap & `SO(4)` Signed-Transposition Recovery:** Proves `skewPart R = 0`
     for every symmetric matrix `Rᵀ = R`; proves all three matrices `s3R12, s3R23, s3R13` are
     symmetric `SO(4)` involutions (`Rᵀ = R, Rᵀ R = 1, R² = 1, det = 1`) on which `skewPart`
     vanishes identically, while `frobSq (matComm s3R12 s3R23) = 6` and `groupCommCurv s3Triple4 = 18`.
   - **(3b) Shift Identity, `O(D)` Invariance, & Universal Non-Asymptotic Quartic Bound:** Proves
     for ALL `A B : Mat_D(ℝ)`: `matComm A B = matComm (A - 1) (B - 1)`, exact `O(D)` conjugation
     invariance `frobSq (matComm (U * A * Uᵀ) (U * B * Uᵀ)) = frobSq (matComm A B)`, and the
     non-asymptotic quartic bound `frobSq (matComm A B) ≤ 4 * frobSq (A - 1) * frobSq (B - 1)`
     (giving non-asymptotic `4 ε² Δ²` filler-operator and `4 ε⁴` filler-filler upper bounds, plus
     exact `0` `marginalGroupCurv` on any commuting operator).
   - **(3c) Concrete `D = 4` `SO(4)` Central-Decoy Knockout Witness:** With
     `s3WithDecoy4 := ![s3R12, s3R23, -1]` (all three proved `Rᵀ R = 1` and `det = 1`), proves the
     central decoy `-1` has `2×` larger squared linear distance from identity
     (`frobSq (-1 - 1) = 16 > 8 = frobSq (s3R12 - 1)`) yet exact `marginalGroupCurv s3WithDecoy4 2 = 0`,
     whereas both `s3R12` and `s3R23` score `marginalGroupCurv = 6 > 0`.

HARD BOUNDARY (do not round up):
- Theorem 1 proves exact closed-form second variation `-(1/3) chiralEnergy V - ((1 + 2*p)/3) shearEnergy V`
  along the specific normalized-linear retraction `sphereRetract V t`, Parseval energy splitting,
  exact `so(4)`/`su(2)_L` adjoint-orbit tangent-space kernel characterization, and directional 1D
  strict local maximality (`∃ δ > 0, ∀ t, 0 < |t| < δ → Ĉ_p(sphereRetract V t) < Ĉ_p(S)`) along
  `sphereRetract V t` for every skew tangent `V` outside that adjoint-orbit tangent space when
  `p > -1/2`. Curve independence / full Riemannian Hessian equivalence, formal matrix-operator
  eigenspectrum multiplicities `{0^3, (-1/3)^9, (-(1+2p)/3)^3}`, `Module.finrank` subspace
  dimensions (`3, 3, 9, 15`), uniform open-neighborhood local maximality on the quotient manifold
  `(S^5_{r=2})^3 / SO(4)`, finite `SO(4)` conjugation-orbit equivalence, global maximality, and
  global ODE basin-of-attraction convergence are NOT proved here.
- Theorem 2 proves exact algebraic zero-verifier detection ONLY for representations that VIOLATE the
  tested group relations (involutions, inverses, plaquettes, `B_3` braid relation); it does NOT
  construct an injective group homomorphism `S_3 ↪ SO(4)` and does NOT detect representations that
  satisfy the relations identically — including both relation-preserving automorphisms (such as
  inner conjugation or valid generator relabelings) AND non-faithful or collapsed representations
  (e.g., the trivial representation `R ≡ 1` vanishes on all four defects and `selfConsistencyVariance`,
  `R = -1` vanishes on `involutionDefect`, `braidS3Defect R R = 0` holds for every `R`, and the
  braid relation alone is the `B_3` braid relation rather than `S_3`).
- Theorem 3 proves exact deterministic Frobenius-norm commutator bounds (the constant `4` is a valid
  non-asymptotic upper bound; tightness is not claimed) and central-decoy separation for given
  matrices `R_a`; finite-sample Procrustes estimation variance under stochastic observation noise
  is NOT proved here.
- All 3 headline theorems are finite-dimensional matrix/Lie-algebra/calculus mathematics (`root := .mathematics`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Capital
import Foundation.Rung0_Substrate.ZeroNNFrontierTheorems
import Foundation.Rung0_Substrate.SpectralLoheNystromDuality
import Foundation.Rung0_Substrate.GaugeCoherenceCapitalAndMetriplecticDynamics
import Foundation.Rung0_Substrate.UnifiedGaugeMetriplecticAscent

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.ChiralGaugeCrystalStabilityAndHolonomyPrecision

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.ZeroNNFrontier
open Foundation.Rung0.SpectralLoheNystrom
open Foundation.Rung0.GaugeCoherenceCapitalAndMetriplecticDynamics
open Foundation.Rung0.UnifiedGaugeMetriplecticAscent
open scoped Matrix Topology

noncomputable section

/-! ## Core Definitions -/

section CoreDefinitions

/-- Anti-self-dual right-handed chiral twin `antiSelfDualSU2_4` (`su(2)_R ⊂ so(4)`),
orthogonal to and commuting with `selfDualSU2_4`, with identical `+2` cyclic `su(2)` brackets
`[R₀, R₁] = 2 R₂`, `[R₁, R₂] = 2 R₀`, `[R₂, R₀] = 2 R₁` and `frobSq (R a) = 4`. -/
def antiSelfDualSU2_4 : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ :=
  ![![![0, 1, 0, 0], ![-1, 0, 0, 0], ![0, 0, 0, -1], ![0, 0, 1, 0]],
    ![![0, 0, 1, 0], ![0, 0, 0, 1], ![-1, 0, 0, 0], ![0, -1, 0, 0]],
    ![![0, 0, 0, 1], ![0, 0, -1, 0], ![0, 1, 0, 0], ![-1, 0, 0, 0]]]

/-- Orthogonal projection coordinate of `X ∈ Mat_4(ℝ)` onto `selfDualSU2_4 b` (`‖S_b‖_F² = 4`). -/
def su2LCoord (X : Matrix (Fin 4) (Fin 4) ℝ) (b : Fin 3) : ℝ :=
  frobInner X (selfDualSU2_4 b) / 4

/-- Orthogonal projection coordinate of `X ∈ Mat_4(ℝ)` onto `antiSelfDualSU2_4 k` (`‖R_k‖_F² = 4`). -/
def su2RCoord (X : Matrix (Fin 4) (Fin 4) ℝ) (k : Fin 3) : ℝ :=
  frobInner X (antiSelfDualSU2_4 k) / 4

/-- `su(2)_L` adjoint-orbit tangent energy of a perturbation `V` at `selfDualSU2_4`. -/
def orbitEnergy (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ) : ℝ :=
  2 * ((su2LCoord (V 0) 1 - su2LCoord (V 1) 0) ^ 2 +
       (su2LCoord (V 1) 2 - su2LCoord (V 2) 1) ^ 2 +
       (su2LCoord (V 2) 0 - su2LCoord (V 0) 2) ^ 2)

/-- Symmetric Gram-shearing tangent energy of a perturbation `V` at `selfDualSU2_4`. -/
def shearEnergy (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ) : ℝ :=
  2 * ((su2LCoord (V 0) 1 + su2LCoord (V 1) 0) ^ 2 +
       (su2LCoord (V 1) 2 + su2LCoord (V 2) 1) ^ 2 +
       (su2LCoord (V 2) 0 + su2LCoord (V 0) 2) ^ 2)

/-- Chiral-mixing (`su(2)_R`) tangent energy of a perturbation `V` at `selfDualSU2_4`. -/
def chiralEnergy (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ) : ℝ :=
  4 * ∑ a : Fin 3, ∑ k : Fin 3, (su2RCoord (V a) k) ^ 2

/-- Exact Frobenius-sphere retraction of `selfDualSU2_4` along tangent triple `V`:
stays on `‖γ_a(t)‖_F² = 4` in `so(4)` for EVERY `t : ℝ`. -/
def sphereRetract (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ) (t : ℝ) (a : Fin 3) :
    Matrix (Fin 4) (Fin 4) ℝ :=
  (2 / Real.sqrt (4 + t ^ 2 * ZeroNNFrontier.frobSq (V a))) • (selfDualSU2_4 a + t • V a)

/-- Concrete Gram-shearing witness perturbation `V = ![S₁, S₀, 0]` (`shearEnergy = 8`,
`orbitEnergy = 0`, `chiralEnergy = 0`) realizing the sharp `p = -1/2` phase boundary. -/
def shearWitnessV : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ :=
  ![selfDualSU2_4 1, selfDualSU2_4 0, 0]

/-- Norm- and Gram-matched achiral mixture `(S₀, S₁, R₂)` (`gaugeGram = 2 • 1`, `PR = 3`,
yet `3×` lower curvature `F = 16` vs `48` for pure chirality). -/
def achiralMixTriple : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ
  | 0 => selfDualSU2_4 0
  | 1 => selfDualSU2_4 1
  | 2 => antiSelfDualSU2_4 2

/-- Zero-verifier involution holonomy defect `‖R² - I‖_F²`. -/
def involutionDefect {D : ℕ} (R : Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  ZeroNNFrontier.frobSq (R * R - 1)

/-- Zero-verifier inverse-pair holonomy defect `‖R₁ R₂ - I‖_F²`. -/
def inversePairDefect {D : ℕ} (R₁ R₂ : Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  ZeroNNFrontier.frobSq (R₁ * R₂ - 1)

/-- Zero-verifier triangular plaquette holonomy defect `‖R₀₁ R₁₂ R₂₀ - I‖_F²`. -/
def plaquetteDefect {D : ℕ} (R₀₁ R₁₂ R₂₀ : Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  ZeroNNFrontier.frobSq (R₀₁ * R₁₂ * R₂₀ - 1)

/-- Zero-verifier `B_3` braid relation (one of the `S_3` Coxeter relations) holonomy defect `‖R₁ R₂ R₁ - R₂ R₁ R₂‖_F²`. -/
def braidS3Defect {D : ℕ} (R₁ R₂ : Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  ZeroNNFrontier.frobSq (R₁ * R₂ * R₁ - R₂ * R₁ * R₂)

/-- Draw-to-draw self-consistency variance across `K` repeated operator draws. -/
def selfConsistencyVariance {K D : ℕ} (draws : Fin K → Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  ∑ i : Fin K, ∑ j : Fin K, ZeroNNFrontier.frobSq (draws i - draws j)

/-- Planar 2D rotation matrix `planarRot2 θ` in `SO(2)`. -/
def planarRot2 (θ : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  ![![Real.cos θ, -Real.sin θ], ![Real.sin θ, Real.cos θ]]

/-- Concrete `D = 4` `90°` quarter-turn rotation `brokenFlip90_4` (`Rᵀ R = 1`, `det = 1`, `R² ≠ 1`,
`involutionDefect = 8 > 0`). -/
def brokenFlip90_4 : Matrix (Fin 4) (Fin 4) ℝ :=
  ![![0, -1, 0, 0], ![1, 0, 0, 0], ![0, 0, 1, 0], ![0, 0, 0, 1]]

/-- Explicit `SO(4)` symmetric involution matrix `s3R12` (`Rᵀ = R`, `Rᵀ R = 1`, `R² = 1`, `det = 1`). -/
def s3R12 : Matrix (Fin 4) (Fin 4) ℝ :=
  ![![0, 1, 0, 0], ![1, 0, 0, 0], ![0, 0, 1, 0], ![0, 0, 0, -1]]

/-- Explicit `SO(4)` symmetric involution matrix `s3R23` (`Rᵀ = R`, `Rᵀ R = 1`, `R² = 1`, `det = 1`). -/
def s3R23 : Matrix (Fin 4) (Fin 4) ℝ :=
  ![![1, 0, 0, 0], ![0, 0, 1, 0], ![0, 1, 0, 0], ![0, 0, 0, -1]]

/-- Explicit `SO(4)` symmetric involution matrix `s3R13` (`Rᵀ = R`, `Rᵀ R = 1`, `R² = 1`, `det = 1`). -/
def s3R13 : Matrix (Fin 4) (Fin 4) ℝ :=
  ![![0, 0, 1, 0], ![0, 1, 0, 0], ![1, 0, 0, 0], ![0, 0, 0, -1]]

/-- Triple of explicit `SO(4)` symmetric involution matrices `(s3R12, s3R23, s3R13)`. -/
def s3Triple4 : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ :=
  ![s3R12, s3R23, s3R13]

/-- Concrete `D = 4` witness combining `s3R12, s3R23` with commuting Cartan decoy `-1 ∈ SO(4)`. -/
def s3WithDecoy4 : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ :=
  ![s3R12, s3R23, -(1 : Matrix (Fin 4) (Fin 4) ℝ)]

/-- Skew-symmetric part `(1/2)(R - Rᵀ)` of a matrix `R`. -/
def skewPart {D : ℕ} (R : Matrix (Fin D) (Fin D) ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  (1 / 2 : ℝ) • (R - Rᵀ)

/-- Exact involution-safe group-commutator curvature `(1/2) ∑_{a,b} ‖[R_a, R_b]‖_F²`. -/
def groupCommCurv {M D : ℕ} (R : Fin M → Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  (1 / 2 : ℝ) * ∑ a : Fin M, ∑ b : Fin M, ZeroNNFrontier.frobSq (matComm (R a) (R b))

/-- Per-operator marginal group-commutator curvature `∑_b ‖[R_a, R_b]‖_F²`. -/
def marginalGroupCurv {M D : ℕ} (R : Fin M → Matrix (Fin D) (Fin D) ℝ) (a : Fin M) : ℝ :=
  ∑ b : Fin M, ZeroNNFrontier.frobSq (matComm (R a) (R b))

end CoreDefinitions

/-! ## Shared Matrix / Frobenius Helpers -/

private lemma frobSq_nonneg_m27 {D : ℕ} (X : Matrix (Fin D) (Fin D) ℝ) :
    0 ≤ ZeroNNFrontier.frobSq X :=
  Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => sq_nonneg _

private lemma frobSq_eq_zero_iff_m27 {D : ℕ} (X : Matrix (Fin D) (Fin D) ℝ) :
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
  · intro h
    subst h
    unfold ZeroNNFrontier.frobSq
    simp

private lemma frobSq_smul_m27 {D : ℕ} (c : ℝ) (X : Matrix (Fin D) (Fin D) ℝ) :
    ZeroNNFrontier.frobSq (c • X) = c ^ 2 * ZeroNNFrontier.frobSq X := by
  unfold ZeroNNFrontier.frobSq
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  simp only [Matrix.smul_apply, smul_eq_mul]
  ring

private lemma frobInner_self_m27 {D : ℕ} (X : Matrix (Fin D) (Fin D) ℝ) :
    frobInner X X = ZeroNNFrontier.frobSq X := by
  unfold frobInner ZeroNNFrontier.frobSq
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => (sq _).symm

private lemma frobInner_comm_m27 {D : ℕ} (X Y : Matrix (Fin D) (Fin D) ℝ) :
    frobInner X Y = frobInner Y X := by
  unfold frobInner
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => mul_comm _ _

private lemma frobInner_eq_trace_mul_transpose {D : ℕ} (X Y : Matrix (Fin D) (Fin D) ℝ) :
    frobInner X Y = Matrix.trace (X * Yᵀ) := by
  unfold frobInner
  simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.transpose_apply]

private lemma frobSq_conj_orth {D : ℕ} (U X : Matrix (Fin D) (Fin D) ℝ)
    (hUtU : Uᵀ * U = 1) (_hUUt : U * Uᵀ = 1) :
    ZeroNNFrontier.frobSq (U * X * Uᵀ) = ZeroNNFrontier.frobSq X := by
  rw [← frobInner_self_m27, ← frobInner_self_m27,
    frobInner_eq_trace_mul_transpose, frobInner_eq_trace_mul_transpose]
  have hT : (U * X * Uᵀ)ᵀ = U * Xᵀ * Uᵀ := by
    simp [Matrix.transpose_mul, Matrix.mul_assoc]
  rw [hT]
  have h1 : U * X * Uᵀ * (U * Xᵀ * Uᵀ) = U * (X * Xᵀ) * Uᵀ := by
    calc U * X * Uᵀ * (U * Xᵀ * Uᵀ)
        = U * X * (Uᵀ * U) * Xᵀ * Uᵀ := by simp [Matrix.mul_assoc]
      _ = U * X * 1 * Xᵀ * Uᵀ := by rw [hUtU]
      _ = U * (X * Xᵀ) * Uᵀ := by simp [Matrix.mul_assoc]
  rw [h1, Matrix.trace_mul_cycle, hUtU, Matrix.one_mul]

private lemma frobSq_mul_le {D : ℕ} (X Y : Matrix (Fin D) (Fin D) ℝ) :
    ZeroNNFrontier.frobSq (X * Y) ≤ ZeroNNFrontier.frobSq X * ZeroNNFrontier.frobSq Y := by
  unfold ZeroNNFrontier.frobSq
  have hrow : ∀ i j : Fin D, ((X * Y) i j) ^ 2 ≤
      (∑ k : Fin D, (X i k) ^ 2) * (∑ k : Fin D, (Y k j) ^ 2) := by
    intro i j
    rw [Matrix.mul_apply]
    exact Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun k => X i k) (fun k => Y k j)
  calc ∑ i : Fin D, ∑ j : Fin D, ((X * Y) i j) ^ 2
      ≤ ∑ i : Fin D, ∑ j : Fin D,
          (∑ k : Fin D, (X i k) ^ 2) * (∑ k : Fin D, (Y k j) ^ 2) :=
        Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => hrow i j
    _ = ∑ i : Fin D, (∑ k : Fin D, (X i k) ^ 2) * (∑ j : Fin D, ∑ k : Fin D, (Y k j) ^ 2) := by
        refine Finset.sum_congr rfl fun i _ => (Finset.mul_sum _ _ _).symm
    _ = (∑ i : Fin D, ∑ k : Fin D, (X i k) ^ 2) * (∑ j : Fin D, ∑ k : Fin D, (Y k j) ^ 2) :=
        (Finset.sum_mul _ _ _).symm
    _ = (∑ i : Fin D, ∑ k : Fin D, (X i k) ^ 2) * (∑ k : Fin D, ∑ j : Fin D, (Y k j) ^ 2) := by
        congr 1; exact Finset.sum_comm

private lemma frobSq_sub_le_two_sum {D : ℕ} (X Y : Matrix (Fin D) (Fin D) ℝ) :
    ZeroNNFrontier.frobSq (X - Y) ≤ 2 * (ZeroNNFrontier.frobSq X + ZeroNNFrontier.frobSq Y) := by
  unfold ZeroNNFrontier.frobSq
  rw [← Finset.sum_add_distrib, Finset.mul_sum]
  refine Finset.sum_le_sum fun i _ => ?_
  rw [← Finset.sum_add_distrib, Finset.mul_sum]
  refine Finset.sum_le_sum fun j _ => ?_
  simp only [Matrix.sub_apply]
  have hsq : 0 ≤ (X i j + Y i j) ^ 2 := sq_nonneg _
  linarith

/-! ## Part 1: Chiral Platonic Gauge Crystal Hessian & Sharp `p = -1/2` Phase Transition -/

private lemma antiSelfDualSU2_skew : ∀ a : Fin 3, (antiSelfDualSU2_4 a)ᵀ = -antiSelfDualSU2_4 a := by
  intro a; fin_cases a <;> (ext i j; fin_cases i <;> fin_cases j <;> simp [antiSelfDualSU2_4])

private lemma antiSelfDualSU2_comm_01 :
    matComm (antiSelfDualSU2_4 0) (antiSelfDualSU2_4 1) = (2 : ℝ) • antiSelfDualSU2_4 2 := by
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [matComm, antiSelfDualSU2_4, Matrix.mul_apply, Fin.sum_univ_four] <;> norm_num

private lemma antiSelfDualSU2_comm_12 :
    matComm (antiSelfDualSU2_4 1) (antiSelfDualSU2_4 2) = (2 : ℝ) • antiSelfDualSU2_4 0 := by
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [matComm, antiSelfDualSU2_4, Matrix.mul_apply, Fin.sum_univ_four] <;> norm_num

private lemma antiSelfDualSU2_comm_20 :
    matComm (antiSelfDualSU2_4 2) (antiSelfDualSU2_4 0) = (2 : ℝ) • antiSelfDualSU2_4 1 := by
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [matComm, antiSelfDualSU2_4, Matrix.mul_apply, Fin.sum_univ_four] <;> norm_num

private lemma antiSelfDual_comm_selfDual :
    ∀ a b : Fin 3, matComm (antiSelfDualSU2_4 a) (selfDualSU2_4 b) = 0 := by
  intro a b
  fin_cases a <;> fin_cases b <;>
    (ext i j; fin_cases i <;> fin_cases j <;>
      simp [matComm, antiSelfDualSU2_4, selfDualSU2_4, Matrix.mul_apply, Fin.sum_univ_four])

private lemma selfDual_comm_antiSelfDual :
    ∀ a b : Fin 3, matComm (selfDualSU2_4 a) (antiSelfDualSU2_4 b) = 0 := by
  intro a b
  have h := antiSelfDual_comm_selfDual b a
  unfold matComm at h ⊢
  calc selfDualSU2_4 a * antiSelfDualSU2_4 b - antiSelfDualSU2_4 b * selfDualSU2_4 a
      = -(antiSelfDualSU2_4 b * selfDualSU2_4 a - selfDualSU2_4 a * antiSelfDualSU2_4 b) := by abel
    _ = -0 := by rw [h]
    _ = 0 := neg_zero

private lemma frobInner_antiSelfDual_selfDual :
    ∀ a b : Fin 3, frobInner (antiSelfDualSU2_4 a) (selfDualSU2_4 b) = 0 := by
  intro a b
  fin_cases a <;> fin_cases b <;>
    simp [frobInner, antiSelfDualSU2_4, selfDualSU2_4, Fin.sum_univ_four]

private lemma frobInner_selfDual_selfDual :
    ∀ a b : Fin 3, frobInner (selfDualSU2_4 a) (selfDualSU2_4 b) = if a = b then 4 else 0 := by
  intro a b
  fin_cases a <;> fin_cases b <;>
    (simp [frobInner, selfDualSU2_4, Fin.sum_univ_four] <;> norm_num)

private lemma frobInner_antiSelfDual_antiSelfDual :
    ∀ a b : Fin 3, frobInner (antiSelfDualSU2_4 a) (antiSelfDualSU2_4 b) = if a = b then 4 else 0 := by
  intro a b
  fin_cases a <;> fin_cases b <;>
    (simp [frobInner, antiSelfDualSU2_4, Fin.sum_univ_four] <;> norm_num)

/-- Exact completeness of the 6-matrix chiral basis `{S₀, S₁, S₂, R₀, R₁, R₂}` on `so(4)`. -/
private lemma so4_basis_decomp (X : Matrix (Fin 4) (Fin 4) ℝ) (hskew : Xᵀ = -X) :
    X = su2LCoord X 0 • selfDualSU2_4 0 + su2LCoord X 1 • selfDualSU2_4 1 +
        su2LCoord X 2 • selfDualSU2_4 2 +
        su2RCoord X 0 • antiSelfDualSU2_4 0 + su2RCoord X 1 • antiSelfDualSU2_4 1 +
        su2RCoord X 2 • antiSelfDualSU2_4 2 := by
  have hji : ∀ i j : Fin 4, X j i = -X i j := fun i j => by
    have h := congr_fun (congr_fun hskew i) j
    simpa [Matrix.transpose_apply, Matrix.neg_apply] using h
  have hdiag : ∀ i : Fin 4, X i i = 0 := fun i => by
    have h := hji i i; linarith
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [su2LCoord, su2RCoord, frobInner, selfDualSU2_4, antiSelfDualSU2_4, Fin.sum_univ_four] <;>
    linarith [hji 0 1, hji 0 2, hji 0 3, hji 1 2, hji 1 3, hji 2 3,
              hdiag 0, hdiag 1, hdiag 2, hdiag 3]

private lemma frobInner_add_left_m27 {D : ℕ} (X Y Z : Matrix (Fin D) (Fin D) ℝ) :
    frobInner (X + Y) Z = frobInner X Z + frobInner Y Z := by
  unfold frobInner; simp only [Matrix.add_apply, add_mul, Finset.sum_add_distrib]

private lemma frobInner_add_right_m27 {D : ℕ} (X Y Z : Matrix (Fin D) (Fin D) ℝ) :
    frobInner X (Y + Z) = frobInner X Y + frobInner X Z := by
  unfold frobInner; simp only [Matrix.add_apply, mul_add, Finset.sum_add_distrib]

private lemma frobInner_smul_left_m27 {D : ℕ} (c : ℝ) (X Y : Matrix (Fin D) (Fin D) ℝ) :
    frobInner (c • X) Y = c * frobInner X Y := by
  unfold frobInner; simp only [Matrix.smul_apply, smul_eq_mul, mul_assoc, ← Finset.mul_sum]

private lemma frobInner_smul_right_m27 {D : ℕ} (c : ℝ) (X Y : Matrix (Fin D) (Fin D) ℝ) :
    frobInner X (c • Y) = c * frobInner X Y := by
  rw [frobInner_comm_m27, frobInner_smul_left_m27, frobInner_comm_m27]

private lemma matComm_add_left_m27 {D : ℕ} (X Y Z : Matrix (Fin D) (Fin D) ℝ) :
    matComm (X + Y) Z = matComm X Z + matComm Y Z := by
  unfold matComm; simp [Matrix.add_mul, Matrix.mul_add]; abel

private lemma matComm_add_right_m27 {D : ℕ} (X Y Z : Matrix (Fin D) (Fin D) ℝ) :
    matComm X (Y + Z) = matComm X Y + matComm X Z := by
  unfold matComm; simp [Matrix.add_mul, Matrix.mul_add]; abel

private lemma matComm_smul_left_m27 {D : ℕ} (c : ℝ) (X Y : Matrix (Fin D) (Fin D) ℝ) :
    matComm (c • X) Y = c • matComm X Y := by
  unfold matComm; simp [smul_sub]

private lemma matComm_smul_right_m27 {D : ℕ} (c : ℝ) (X Y : Matrix (Fin D) (Fin D) ℝ) :
    matComm X (c • Y) = c • matComm X Y := by
  unfold matComm; simp [smul_sub]

/-- Exact Frobenius inner product of any two skew-symmetric `4×4` matrices in chiral coordinates. -/
private lemma frobInner_so4_coords (X Y : Matrix (Fin 4) (Fin 4) ℝ)
    (hX : Xᵀ = -X) (_hY : Yᵀ = -Y) :
    frobInner X Y =
      4 * (su2LCoord X 0 * su2LCoord Y 0 + su2LCoord X 1 * su2LCoord Y 1 +
           su2LCoord X 2 * su2LCoord Y 2 +
           su2RCoord X 0 * su2RCoord Y 0 + su2RCoord X 1 * su2RCoord Y 1 +
           su2RCoord X 2 * su2RCoord Y 2) := by
  conv_lhs => rw [so4_basis_decomp X hX]
  simp only [frobInner_add_left_m27, frobInner_smul_left_m27]
  have hL : ∀ b : Fin 3, frobInner (selfDualSU2_4 b) Y = 4 * su2LCoord Y b := fun b => by
    unfold su2LCoord; rw [frobInner_comm_m27]; ring
  have hR : ∀ k : Fin 3, frobInner (antiSelfDualSU2_4 k) Y = 4 * su2RCoord Y k := fun k => by
    unfold su2RCoord; rw [frobInner_comm_m27]; ring
  rw [hL 0, hL 1, hL 2, hR 0, hR 1, hR 2]
  ring

private lemma frobSq_so4_coords (X : Matrix (Fin 4) (Fin 4) ℝ) (hX : Xᵀ = -X) :
    ZeroNNFrontier.frobSq X =
      4 * (su2LCoord X 0 ^ 2 + su2LCoord X 1 ^ 2 + su2LCoord X 2 ^ 2 +
           su2RCoord X 0 ^ 2 + su2RCoord X 1 ^ 2 + su2RCoord X 2 ^ 2) := by
  rw [← frobInner_self_m27, frobInner_so4_coords X X hX hX]
  ring

private lemma matComm_skew_m27 {D : ℕ} (X Y : Matrix (Fin D) (Fin D) ℝ)
    (hX : Xᵀ = -X) (hY : Yᵀ = -Y) : (matComm X Y)ᵀ = -matComm X Y := by
  unfold matComm
  rw [Matrix.transpose_sub, Matrix.transpose_mul, Matrix.transpose_mul, hX, hY]
  simp

/-- Exact chiral coordinates of the commutator `[X, Y]` in `so(4) = su(2)_L ⊕ su(2)_R`:
two decoupled 3D cross products scaled by `2`. -/
private lemma matComm_so4_decomp (X Y : Matrix (Fin 4) (Fin 4) ℝ)
    (hX : Xᵀ = -X) (hY : Yᵀ = -Y) :
    matComm X Y =
      (2 * (su2LCoord X 1 * su2LCoord Y 2 - su2LCoord X 2 * su2LCoord Y 1)) • selfDualSU2_4 0 +
      (2 * (su2LCoord X 2 * su2LCoord Y 0 - su2LCoord X 0 * su2LCoord Y 2)) • selfDualSU2_4 1 +
      (2 * (su2LCoord X 0 * su2LCoord Y 1 - su2LCoord X 1 * su2LCoord Y 0)) • selfDualSU2_4 2 +
      (2 * (su2RCoord X 1 * su2RCoord Y 2 - su2RCoord X 2 * su2RCoord Y 1)) • antiSelfDualSU2_4 0 +
      (2 * (su2RCoord X 2 * su2RCoord Y 0 - su2RCoord X 0 * su2RCoord Y 2)) • antiSelfDualSU2_4 1 +
      (2 * (su2RCoord X 0 * su2RCoord Y 1 - su2RCoord X 1 * su2RCoord Y 0)) • antiSelfDualSU2_4 2 := by
  have hS01 := gaugeSector_metriplectic_ascent_and_selfDual_su2_crystal.2.2.1.2.1
  have hS12 := gaugeSector_metriplectic_ascent_and_selfDual_su2_crystal.2.2.1.2.2.1
  have hS20 := gaugeSector_metriplectic_ascent_and_selfDual_su2_crystal.2.2.1.2.2.2.1
  have hS10 : matComm (selfDualSU2_4 1) (selfDualSU2_4 0) = -((2 : ℝ) • selfDualSU2_4 2) := by
    rw [← hS01]; unfold matComm; abel
  have hS21 : matComm (selfDualSU2_4 2) (selfDualSU2_4 1) = -((2 : ℝ) • selfDualSU2_4 0) := by
    rw [← hS12]; unfold matComm; abel
  have hS02 : matComm (selfDualSU2_4 0) (selfDualSU2_4 2) = -((2 : ℝ) • selfDualSU2_4 1) := by
    rw [← hS20]; unfold matComm; abel
  have hR10 : matComm (antiSelfDualSU2_4 1) (antiSelfDualSU2_4 0) = -((2 : ℝ) • antiSelfDualSU2_4 2) := by
    rw [← antiSelfDualSU2_comm_01]; unfold matComm; abel
  have hR21 : matComm (antiSelfDualSU2_4 2) (antiSelfDualSU2_4 1) = -((2 : ℝ) • antiSelfDualSU2_4 0) := by
    rw [← antiSelfDualSU2_comm_12]; unfold matComm; abel
  have hR02 : matComm (antiSelfDualSU2_4 0) (antiSelfDualSU2_4 2) = -((2 : ℝ) • antiSelfDualSU2_4 1) := by
    rw [← antiSelfDualSU2_comm_20]; unfold matComm; abel
  have hmc_self : ∀ M : Matrix (Fin 4) (Fin 4) ℝ, matComm M M = 0 := fun M => by unfold matComm; simp
  conv_lhs => rw [so4_basis_decomp X hX, so4_basis_decomp Y hY]
  simp only [matComm_add_left_m27, matComm_add_right_m27, matComm_smul_left_m27, matComm_smul_right_m27,
    hmc_self, selfDual_comm_antiSelfDual, antiSelfDual_comm_selfDual,
    hS01, hS12, hS20, hS10, hS21, hS02,
    antiSelfDualSU2_comm_01, antiSelfDualSU2_comm_12, antiSelfDualSU2_comm_20, hR10, hR21, hR02,
    smul_zero, add_zero, zero_add]
  ext i j
  simp only [Matrix.add_apply, Matrix.smul_apply, Matrix.neg_apply, smul_eq_mul]
  ring

private lemma matComm_so4_coords (X Y : Matrix (Fin 4) (Fin 4) ℝ)
    (hX : Xᵀ = -X) (hY : Yᵀ = -Y) :
    su2LCoord (matComm X Y) 0 = 2 * (su2LCoord X 1 * su2LCoord Y 2 - su2LCoord X 2 * su2LCoord Y 1) ∧
    su2LCoord (matComm X Y) 1 = 2 * (su2LCoord X 2 * su2LCoord Y 0 - su2LCoord X 0 * su2LCoord Y 2) ∧
    su2LCoord (matComm X Y) 2 = 2 * (su2LCoord X 0 * su2LCoord Y 1 - su2LCoord X 1 * su2LCoord Y 0) ∧
    su2RCoord (matComm X Y) 0 = 2 * (su2RCoord X 1 * su2RCoord Y 2 - su2RCoord X 2 * su2RCoord Y 1) ∧
    su2RCoord (matComm X Y) 1 = 2 * (su2RCoord X 2 * su2RCoord Y 0 - su2RCoord X 0 * su2RCoord Y 2) ∧
    su2RCoord (matComm X Y) 2 = 2 * (su2RCoord X 0 * su2RCoord Y 1 - su2RCoord X 1 * su2RCoord Y 0) := by
  have hd := matComm_so4_decomp X Y hX hY
  have hfi_SR : ∀ a b : Fin 3, frobInner (selfDualSU2_4 a) (antiSelfDualSU2_4 b) = 0 := fun a b => by
    rw [frobInner_comm_m27, frobInner_antiSelfDual_selfDual]
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;>
    (rw [hd]; unfold su2LCoord su2RCoord;
     simp [frobInner_add_left_m27, frobInner_smul_left_m27,
       frobInner_selfDual_selfDual, frobInner_antiSelfDual_antiSelfDual,
       frobInner_antiSelfDual_selfDual, hfi_SR])

private lemma frobSq_matComm_so4_coords (X Y : Matrix (Fin 4) (Fin 4) ℝ)
    (hX : Xᵀ = -X) (hY : Yᵀ = -Y) :
    ZeroNNFrontier.frobSq (matComm X Y) =
      16 * ((su2LCoord X 1 * su2LCoord Y 2 - su2LCoord X 2 * su2LCoord Y 1) ^ 2 +
            (su2LCoord X 2 * su2LCoord Y 0 - su2LCoord X 0 * su2LCoord Y 2) ^ 2 +
            (su2LCoord X 0 * su2LCoord Y 1 - su2LCoord X 1 * su2LCoord Y 0) ^ 2 +
            (su2RCoord X 1 * su2RCoord Y 2 - su2RCoord X 2 * su2RCoord Y 1) ^ 2 +
            (su2RCoord X 2 * su2RCoord Y 0 - su2RCoord X 0 * su2RCoord Y 2) ^ 2 +
            (su2RCoord X 0 * su2RCoord Y 1 - su2RCoord X 1 * su2RCoord Y 0) ^ 2) := by
  have hc := matComm_so4_coords X Y hX hY
  rw [frobSq_so4_coords (matComm X Y) (matComm_skew_m27 X Y hX hY),
    hc.1, hc.2.1, hc.2.2.1, hc.2.2.2.1, hc.2.2.2.2.1, hc.2.2.2.2.2]
  ring

private lemma su2LCoord_add_smul (X Y : Matrix (Fin 4) (Fin 4) ℝ) (t : ℝ) (b : Fin 3) :
    su2LCoord (X + t • Y) b = su2LCoord X b + t * su2LCoord Y b := by
  unfold su2LCoord frobInner
  simp only [Matrix.add_apply, Matrix.smul_apply, smul_eq_mul, add_mul, mul_assoc,
    Finset.sum_add_distrib, ← Finset.mul_sum]
  ring

private lemma su2RCoord_add_smul (X Y : Matrix (Fin 4) (Fin 4) ℝ) (t : ℝ) (k : Fin 3) :
    su2RCoord (X + t • Y) k = su2RCoord X k + t * su2RCoord Y k := by
  unfold su2RCoord frobInner
  simp only [Matrix.add_apply, Matrix.smul_apply, smul_eq_mul, add_mul, mul_assoc,
    Finset.sum_add_distrib, ← Finset.mul_sum]
  ring

private lemma su2LCoord_selfDual (a b : Fin 3) :
    su2LCoord (selfDualSU2_4 a) b = if a = b then 1 else 0 := by
  unfold su2LCoord
  rw [frobInner_selfDual_selfDual a b]
  split_ifs <;> norm_num

private lemma su2RCoord_selfDual (a k : Fin 3) :
    su2RCoord (selfDualSU2_4 a) k = 0 := by
  unfold su2RCoord
  rw [frobInner_comm_m27, frobInner_antiSelfDual_selfDual k a]
  norm_num

private lemma su2LCoord_antiSelfDual (a b : Fin 3) :
    su2LCoord (antiSelfDualSU2_4 a) b = 0 := by
  unfold su2LCoord
  rw [frobInner_antiSelfDual_selfDual a b]
  norm_num

private lemma su2RCoord_antiSelfDual (a k : Fin 3) :
    su2RCoord (antiSelfDualSU2_4 a) k = if a = k then 1 else 0 := by
  unfold su2RCoord
  rw [frobInner_antiSelfDual_antiSelfDual a k]
  split_ifs <;> norm_num

/-- Exact tangent energy splitting `∑ ‖V_a‖_F² = orbitEnergy V + shearEnergy V + chiralEnergy V`. -/
private lemma tangent_energy_split (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ)
    (hskew : ∀ a, (V a)ᵀ = -V a) (htang : ∀ a, frobInner (V a) (selfDualSU2_4 a) = 0) :
    ∑ a : Fin 3, ZeroNNFrontier.frobSq (V a) =
      orbitEnergy V + shearEnergy V + chiralEnergy V := by
  have hdiag : ∀ a : Fin 3, su2LCoord (V a) a = 0 := fun a => by
    unfold su2LCoord; rw [htang a]; norm_num
  rw [Fin.sum_univ_three]
  rw [frobSq_so4_coords (V 0) (hskew 0), frobSq_so4_coords (V 1) (hskew 1),
      frobSq_so4_coords (V 2) (hskew 2)]
  rw [hdiag 0, hdiag 1, hdiag 2]
  unfold orbitEnergy shearEnergy chiralEnergy
  rw [Fin.sum_univ_three]
  simp only [Fin.sum_univ_three]
  ring

/-- `su(2)_L` adjoint-orbit tangent-space kernel characterization:
`shearEnergy V = 0 ∧ chiralEnergy V = 0 ↔ ∃ c, ∀ a, V a = [∑ c_k S_k, S_a]`. -/
private lemma orbit_characterization (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ)
    (hskew : ∀ a, (V a)ᵀ = -V a) (htang : ∀ a, frobInner (V a) (selfDualSU2_4 a) = 0) :
    (shearEnergy V = 0 ∧ chiralEnergy V = 0) ↔
      ∃ c : Fin 3 → ℝ, ∀ a : Fin 3,
        V a = matComm (c 0 • selfDualSU2_4 0 + c 1 • selfDualSU2_4 1 + c 2 • selfDualSU2_4 2)
                (selfDualSU2_4 a) := by
  have hS_skew : ∀ a : Fin 3, (selfDualSU2_4 a)ᵀ = -selfDualSU2_4 a :=
    gaugeSector_metriplectic_ascent_and_selfDual_su2_crystal.2.2.1.1
  have hdiag : ∀ a : Fin 3, su2LCoord (V a) a = 0 := fun a => by
    unfold su2LCoord; rw [htang a]; norm_num
  have hW_skew : ∀ c : Fin 3 → ℝ,
      (c 0 • selfDualSU2_4 0 + c 1 • selfDualSU2_4 1 + c 2 • selfDualSU2_4 2)ᵀ =
      -(c 0 • selfDualSU2_4 0 + c 1 • selfDualSU2_4 1 + c 2 • selfDualSU2_4 2) := fun c => by
    rw [Matrix.transpose_add, Matrix.transpose_add, Matrix.transpose_smul, Matrix.transpose_smul,
      Matrix.transpose_smul, hS_skew 0, hS_skew 1, hS_skew 2, smul_neg, smul_neg, smul_neg]
    abel
  have hWL : ∀ (c : Fin 3 → ℝ) (b : Fin 3),
      su2LCoord (c 0 • selfDualSU2_4 0 + c 1 • selfDualSU2_4 1 + c 2 • selfDualSU2_4 2) b = c b := by
    intro c b
    unfold su2LCoord
    rw [frobInner_add_left_m27, frobInner_add_left_m27,
      frobInner_smul_left_m27, frobInner_smul_left_m27, frobInner_smul_left_m27,
      frobInner_selfDual_selfDual 0 b, frobInner_selfDual_selfDual 1 b,
      frobInner_selfDual_selfDual 2 b]
    fin_cases b <;> simp
  have hWR : ∀ (c : Fin 3 → ℝ) (k : Fin 3),
      su2RCoord (c 0 • selfDualSU2_4 0 + c 1 • selfDualSU2_4 1 + c 2 • selfDualSU2_4 2) k = 0 := by
    intro c k
    have hlin : ∀ X Y : Matrix (Fin 4) (Fin 4) ℝ,
        frobInner (X + Y) (antiSelfDualSU2_4 k) =
          frobInner X (antiSelfDualSU2_4 k) + frobInner Y (antiSelfDualSU2_4 k) := fun X Y => by
      unfold frobInner; simp only [Matrix.add_apply, add_mul, Finset.sum_add_distrib]
    have hsm : ∀ (r : ℝ) (X : Matrix (Fin 4) (Fin 4) ℝ),
        frobInner (r • X) (antiSelfDualSU2_4 k) = r * frobInner X (antiSelfDualSU2_4 k) := fun r X => by
      unfold frobInner; simp only [Matrix.smul_apply, smul_eq_mul, mul_assoc, ← Finset.mul_sum]
    unfold su2RCoord
    rw [hlin, hlin, hsm, hsm, hsm,
      frobInner_comm_m27 (selfDualSU2_4 0), frobInner_antiSelfDual_selfDual,
      frobInner_comm_m27 (selfDualSU2_4 1), frobInner_antiSelfDual_selfDual,
      frobInner_comm_m27 (selfDualSU2_4 2), frobInner_antiSelfDual_selfDual]
    norm_num
  constructor
  · rintro ⟨hsh, hch⟩
    unfold shearEnergy at hsh
    have hs01 : su2LCoord (V 0) 1 + su2LCoord (V 1) 0 = 0 := by
      have hsq : (su2LCoord (V 0) 1 + su2LCoord (V 1) 0) ^ 2 = 0 := by
        nlinarith [sq_nonneg (su2LCoord (V 0) 1 + su2LCoord (V 1) 0),
                   sq_nonneg (su2LCoord (V 1) 2 + su2LCoord (V 2) 1),
                   sq_nonneg (su2LCoord (V 2) 0 + su2LCoord (V 0) 2)]
      exact sq_eq_zero_iff.mp hsq
    have hs12 : su2LCoord (V 1) 2 + su2LCoord (V 2) 1 = 0 := by
      have hsq : (su2LCoord (V 1) 2 + su2LCoord (V 2) 1) ^ 2 = 0 := by
        nlinarith [sq_nonneg (su2LCoord (V 0) 1 + su2LCoord (V 1) 0),
                   sq_nonneg (su2LCoord (V 1) 2 + su2LCoord (V 2) 1),
                   sq_nonneg (su2LCoord (V 2) 0 + su2LCoord (V 0) 2)]
      exact sq_eq_zero_iff.mp hsq
    have hs20 : su2LCoord (V 2) 0 + su2LCoord (V 0) 2 = 0 := by
      have hsq : (su2LCoord (V 2) 0 + su2LCoord (V 0) 2) ^ 2 = 0 := by
        nlinarith [sq_nonneg (su2LCoord (V 0) 1 + su2LCoord (V 1) 0),
                   sq_nonneg (su2LCoord (V 1) 2 + su2LCoord (V 2) 1),
                   sq_nonneg (su2LCoord (V 2) 0 + su2LCoord (V 0) 2)]
      exact sq_eq_zero_iff.mp hsq
    have hR0 : ∀ a k : Fin 3, su2RCoord (V a) k = 0 := by
      unfold chiralEnergy at hch
      have hsum : ∑ a : Fin 3, ∑ k : Fin 3, (su2RCoord (V a) k) ^ 2 = 0 := by linarith
      have ha := (Finset.sum_eq_zero_iff_of_nonneg fun a _ =>
        Finset.sum_nonneg fun k _ => sq_nonneg _).mp hsum
      intro a k
      have hk := (Finset.sum_eq_zero_iff_of_nonneg fun k' _ => sq_nonneg _).mp
        (ha a (Finset.mem_univ a)) k (Finset.mem_univ k)
      exact sq_eq_zero_iff.mp hk
    -- Choose c = ![(1/2) α₁₂, (1/2) α₂₀, (1/2) α₀₁] so [W, S_a] matches V_a!
    have h10 : su2LCoord (V 1) 0 = -su2LCoord (V 0) 1 := by linarith
    have h21 : su2LCoord (V 2) 1 = -su2LCoord (V 1) 2 := by linarith
    have h02 : su2LCoord (V 0) 2 = -su2LCoord (V 2) 0 := by linarith
    let c : Fin 3 → ℝ := ![su2LCoord (V 1) 2 / 2, su2LCoord (V 2) 0 / 2, su2LCoord (V 0) 1 / 2]
    refine ⟨c, fun a => ?_⟩
    set W := c 0 • selfDualSU2_4 0 + c 1 • selfDualSU2_4 1 + c 2 • selfDualSU2_4 2
    rw [so4_basis_decomp (V a) (hskew a),
      so4_basis_decomp (matComm W (selfDualSU2_4 a)) (matComm_skew_m27 W (selfDualSU2_4 a) (hW_skew c) (hS_skew a))]
    have hmc := matComm_so4_coords W (selfDualSU2_4 a) (hW_skew c) (hS_skew a)
    rw [hmc.1, hmc.2.1, hmc.2.2.1, hmc.2.2.2.1, hmc.2.2.2.2.1, hmc.2.2.2.2.2,
      hWL c 0, hWL c 1, hWL c 2, hWR c 0, hWR c 1, hWR c 2,
      hR0 a 0, hR0 a 1, hR0 a 2]
    fin_cases a
    · ext i j
      simp [su2LCoord_selfDual, su2RCoord_selfDual, c, hdiag 0, h02]
      ring
    · ext i j
      simp [su2LCoord_selfDual, su2RCoord_selfDual, c, hdiag 1, h10]
      ring
    · ext i j
      simp [su2LCoord_selfDual, su2RCoord_selfDual, c, hdiag 2, h21]
      ring
  · rintro ⟨c, hc⟩
    set W := c 0 • selfDualSU2_4 0 + c 1 • selfDualSU2_4 1 + c 2 • selfDualSU2_4 2
    have hcoords : ∀ a : Fin 3,
        su2LCoord (V a) 0 = 2 * (c 1 * su2LCoord (selfDualSU2_4 a) 2 - c 2 * su2LCoord (selfDualSU2_4 a) 1) ∧
        su2LCoord (V a) 1 = 2 * (c 2 * su2LCoord (selfDualSU2_4 a) 0 - c 0 * su2LCoord (selfDualSU2_4 a) 2) ∧
        su2LCoord (V a) 2 = 2 * (c 0 * su2LCoord (selfDualSU2_4 a) 1 - c 1 * su2LCoord (selfDualSU2_4 a) 0) ∧
        su2RCoord (V a) 0 = 0 ∧ su2RCoord (V a) 1 = 0 ∧ su2RCoord (V a) 2 = 0 := by
      intro a
      rw [hc a]
      have hmc := matComm_so4_coords W (selfDualSU2_4 a) (hW_skew c) (hS_skew a)
      rw [hWL c 0, hWL c 1, hWL c 2, hWR c 0, hWR c 1, hWR c 2] at hmc
      exact ⟨hmc.1, hmc.2.1, hmc.2.2.1,
        by rw [hmc.2.2.2.1]; ring, by rw [hmc.2.2.2.2.1]; ring, by rw [hmc.2.2.2.2.2]; ring⟩
    constructor
    · unfold shearEnergy
      rw [(hcoords 0).2.1, (hcoords 1).1, (hcoords 1).2.2.1, (hcoords 2).2.1,
          (hcoords 2).1, (hcoords 0).2.2.1]
      simp [su2LCoord_selfDual]
    · unfold chiralEnergy
      rw [Fin.sum_univ_three]
      simp only [Fin.sum_univ_three, (hcoords 0).2.2.2.1, (hcoords 0).2.2.2.2.1, (hcoords 0).2.2.2.2.2,
        (hcoords 1).2.2.2.1, (hcoords 1).2.2.2.2.1, (hcoords 1).2.2.2.2.2,
        (hcoords 2).2.2.2.1, (hcoords 2).2.2.2.2.1, (hcoords 2).2.2.2.2.2]
      norm_num

/-- Exact equivalence between the `su(2)_L` adjoint-orbit tangent space and the full `so(4)`
adjoint-orbit tangent space at `selfDualSU2_4` (since `su(2)_R` commutes with `selfDualSU2_4`). -/
private lemma so4_orbit_equiv (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ) :
    (∃ c : Fin 3 → ℝ, ∀ a : Fin 3,
      V a = matComm (c 0 • selfDualSU2_4 0 + c 1 • selfDualSU2_4 1 + c 2 • selfDualSU2_4 2)
              (selfDualSU2_4 a)) ↔
    (∃ W : Matrix (Fin 4) (Fin 4) ℝ, Wᵀ = -W ∧ ∀ a : Fin 3, V a = matComm W (selfDualSU2_4 a)) := by
  have hS_skew : ∀ a : Fin 3, (selfDualSU2_4 a)ᵀ = -selfDualSU2_4 a :=
    gaugeSector_metriplectic_ascent_and_selfDual_su2_crystal.2.2.1.1
  constructor
  · rintro ⟨c, hc⟩
    refine ⟨c 0 • selfDualSU2_4 0 + c 1 • selfDualSU2_4 1 + c 2 • selfDualSU2_4 2, ?_, hc⟩
    rw [Matrix.transpose_add, Matrix.transpose_add, Matrix.transpose_smul, Matrix.transpose_smul,
      Matrix.transpose_smul, hS_skew 0, hS_skew 1, hS_skew 2, smul_neg, smul_neg, smul_neg]
    abel
  · rintro ⟨W, hW, hVa⟩
    refine ⟨fun b => su2LCoord W b, fun a => ?_⟩
    rw [hVa a]
    conv_lhs => rw [so4_basis_decomp W hW]
    simp only [matComm_add_left_m27, matComm_smul_left_m27, antiSelfDual_comm_selfDual,
      smul_zero, add_zero]

/-! ### Smooth Second-Variation Calculus Engine (Zero Square Roots!) -/

/-- Rational scaling factor `scaleSq V a t = 4 / (4 + t² ‖V_a‖_F²) = r_a(t)²`,
strictly positive and smooth for ALL `t : ℝ` with ZERO square roots! -/
private def scaleSq (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ) (a : Fin 3) (t : ℝ) : ℝ :=
  4 / (4 + t ^ 2 * ZeroNNFrontier.frobSq (V a))

private lemma denom_pos (c : ℝ) (hc : 0 ≤ c) (t : ℝ) : 0 < 4 + t ^ 2 * c := by
  nlinarith [sq_nonneg t]

private lemma scaleSq_eq_r_sq (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ) (a : Fin 3) (t : ℝ) :
    (2 / Real.sqrt (4 + t ^ 2 * ZeroNNFrontier.frobSq (V a))) ^ 2 = scaleSq V a t := by
  have hd : 0 < 4 + t ^ 2 * ZeroNNFrontier.frobSq (V a) :=
    denom_pos _ (frobSq_nonneg_m27 (V a)) t
  unfold scaleSq
  rw [div_pow, Real.sq_sqrt hd.le]
  norm_num

private lemma sphereRetract_skew (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ)
    (hskew : ∀ a, (V a)ᵀ = -V a) (t : ℝ) (a : Fin 3) :
    (sphereRetract V t a)ᵀ = -sphereRetract V t a := by
  have hS_skew : (selfDualSU2_4 a)ᵀ = -selfDualSU2_4 a :=
    gaugeSector_metriplectic_ascent_and_selfDual_su2_crystal.2.2.1.1 a
  unfold sphereRetract
  ext i j
  have h1 := congr_fun (congr_fun hS_skew i) j
  have h2 := congr_fun (congr_fun (hskew a) i) j
  simp only [Matrix.transpose_apply, Matrix.neg_apply] at h1 h2
  simp only [Matrix.transpose_apply, Matrix.smul_apply, Matrix.add_apply, Matrix.neg_apply,
    smul_eq_mul, h1, h2]
  ring

private lemma sphereRetract_frobSq (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ)
    (htang : ∀ a, frobInner (V a) (selfDualSU2_4 a) = 0) (t : ℝ) (a : Fin 3) :
    ZeroNNFrontier.frobSq (sphereRetract V t a) = 4 := by
  have hS4 : ZeroNNFrontier.frobSq (selfDualSU2_4 a) = 4 := by
    rw [← frobInner_self_m27, frobInner_selfDual_selfDual a a]; simp
  have hlin : ZeroNNFrontier.frobSq (selfDualSU2_4 a + t • V a) =
      4 + t ^ 2 * ZeroNNFrontier.frobSq (V a) := by
    rw [← frobInner_self_m27]
    have hexp : frobInner (selfDualSU2_4 a + t • V a) (selfDualSU2_4 a + t • V a) =
        frobInner (selfDualSU2_4 a) (selfDualSU2_4 a) +
        2 * t * frobInner (V a) (selfDualSU2_4 a) +
        t ^ 2 * frobInner (V a) (V a) := by
      unfold frobInner
      have h1 : ∀ i j : Fin 4,
          (selfDualSU2_4 a i j + t * V a i j) * (selfDualSU2_4 a i j + t * V a i j) =
          selfDualSU2_4 a i j * selfDualSU2_4 a i j +
          2 * t * (V a i j * selfDualSU2_4 a i j) +
          t ^ 2 * (V a i j * V a i j) := fun i j => by ring
      simp only [Matrix.add_apply, Matrix.smul_apply, smul_eq_mul, h1,
        Finset.sum_add_distrib, ← Finset.mul_sum]
    rw [hexp, frobInner_self_m27, frobInner_self_m27, hS4, htang a]
    ring
  unfold sphereRetract
  rw [frobSq_smul_m27, scaleSq_eq_r_sq, hlin]
  unfold scaleSq
  have hd : 4 + t ^ 2 * ZeroNNFrontier.frobSq (V a) ≠ 0 :=
    (denom_pos _ (frobSq_nonneg_m27 (V a)) t).ne'
  field_simp [hd]

private lemma sphereRetract_zero (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ) (a : Fin 3) :
    sphereRetract V 0 a = selfDualSU2_4 a := by
  unfold sphereRetract
  have h4 : Real.sqrt (4 : ℝ) = 2 := by
    rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
  simp [h4]

private lemma sphereRetract_hasDerivAt_zero (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ)
    (a : Fin 3) (i j : Fin 4) :
    HasDerivAt (fun t => sphereRetract V t a i j) (V a i j) 0 := by
  set c := ZeroNNFrontier.frobSq (V a)
  have hr : HasDerivAt (fun t : ℝ => 2 / Real.sqrt (4 + t ^ 2 * c)) 0 0 := by
    have hpoly : HasDerivAt (fun t : ℝ => 4 + t ^ 2 * c) 0 0 := by
      have h1 := ((hasDerivAt_pow 2 (0 : ℝ)).mul_const c).const_add (4 : ℝ)
      simpa using h1
    have hsq : HasDerivAt (fun t : ℝ => Real.sqrt (4 + t ^ 2 * c)) 0 0 := by
      have h1 := hpoly.sqrt (by norm_num)
      simpa using h1
    have hd : HasDerivAt (fun t : ℝ => (2 : ℝ) / Real.sqrt (4 + t ^ 2 * c))
        ((0 * Real.sqrt (4 + 0 ^ 2 * c) - 2 * 0) / Real.sqrt (4 + 0 ^ 2 * c) ^ 2) 0 :=
      (hasDerivAt_const (0 : ℝ) (2 : ℝ)).fun_div hsq (by norm_num)
    simpa using hd
  have hlin : HasDerivAt (fun t : ℝ => selfDualSU2_4 a i j + t * V a i j) (V a i j) 0 := by
    simpa using ((hasDerivAt_id (0 : ℝ)).mul_const (V a i j)).const_add (selfDualSU2_4 a i j)
  have hprod := hr.fun_mul hlin
  have h4 : Real.sqrt (4 : ℝ) = 2 := by
    rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
  have hfn : (fun t => sphereRetract V t a i j) =
      fun t => (2 / Real.sqrt (4 + t ^ 2 * c)) * (selfDualSU2_4 a i j + t * V a i j) := by
    funext t; simp [sphereRetract, Matrix.smul_apply, Matrix.add_apply, smul_eq_mul, c]
  rw [hfn]
  simpa [h4] using hprod

/-- General `C²` Taylor bundle at `t = 0`: `f` has global derivative `f'`, and `f'` has derivative `f''` at `0`. -/
private structure C2AtZero (f : ℝ → ℝ) where
  f' : ℝ → ℝ
  hf : ∀ t, HasDerivAt f (f' t) t
  f'' : ℝ
  hf'' : HasDerivAt f' f'' 0

private def C2AtZero.const (c : ℝ) : C2AtZero (fun _ => c) where
  f' := fun _ => 0
  hf := fun t => hasDerivAt_const t c
  f'' := 0
  hf'' := hasDerivAt_const 0 0

private def C2AtZero.id : C2AtZero (fun t => t) where
  f' := fun _ => 1
  hf := fun t => hasDerivAt_id t
  f'' := 0
  hf'' := hasDerivAt_const 0 1

private def C2AtZero.add {f g : ℝ → ℝ} (F : C2AtZero f) (G : C2AtZero g) :
    C2AtZero (fun t => f t + g t) where
  f' := fun t => F.f' t + G.f' t
  hf := fun t => (F.hf t).add (G.hf t)
  f'' := F.f'' + G.f''
  hf'' := F.hf''.add G.hf''

private def C2AtZero.sub {f g : ℝ → ℝ} (F : C2AtZero f) (G : C2AtZero g) :
    C2AtZero (fun t => f t - g t) where
  f' := fun t => F.f' t - G.f' t
  hf := fun t => (F.hf t).sub (G.hf t)
  f'' := F.f'' - G.f''
  hf'' := F.hf''.sub G.hf''

private def C2AtZero.const_mul (c : ℝ) {f : ℝ → ℝ} (F : C2AtZero f) :
    C2AtZero (fun t => c * f t) where
  f' := fun t => c * F.f' t
  hf := fun t => (F.hf t).const_mul c
  f'' := c * F.f''
  hf'' := F.hf''.const_mul c

private def C2AtZero.mul {f g : ℝ → ℝ} (F : C2AtZero f) (G : C2AtZero g) :
    C2AtZero (fun t => f t * g t) where
  f' := fun t => F.f' t * g t + f t * G.f' t
  hf := fun t => (F.hf t).mul (G.hf t)
  f'' := (F.f'' * g 0 + F.f' 0 * G.f' 0) + (F.f' 0 * G.f' 0 + f 0 * G.f'')
  hf'' := (F.hf''.mul (G.hf 0)).add ((F.hf 0).mul G.hf'')

private def C2AtZero.congr {f g : ℝ → ℝ} (h : f = g) (F : C2AtZero f) : C2AtZero g where
  f' := F.f'
  hf := h ▸ F.hf
  f'' := F.f''
  hf'' := F.hf''

private def C2AtZero.scaleSq_fn (c : ℝ) (hc : 0 ≤ c) :
    C2AtZero (fun t : ℝ => 4 / (4 + t ^ 2 * c)) where
  f' := fun t => -(8 * c * t) / (4 + t ^ 2 * c) ^ 2
  hf := fun t => by
    have hd : 4 + t ^ 2 * c ≠ 0 := (denom_pos c hc t).ne'
    have hden : HasDerivAt (fun s : ℝ => 4 + s ^ 2 * c) (2 * t * c) t := by
      have h1 := ((hasDerivAt_pow 2 t).mul_const c).const_add (4 : ℝ)
      simpa [mul_assoc, mul_comm, mul_left_comm] using h1
    have hq := (hasDerivAt_const t (4 : ℝ)).fun_div hden hd
    convert hq using 1
    ring
  f'' := -(1 / 2 : ℝ) * c
  hf'' := by
    have hnum : HasDerivAt (fun t : ℝ => -(8 * c * t)) (-(8 * c)) 0 := by
      have h1 : HasDerivAt (fun t : ℝ => -(8 * c) * t) (-(8 * c) * 1) 0 :=
        (hasDerivAt_id' (0 : ℝ)).const_mul (-(8 * c))
      have hfn : (fun t : ℝ => -(8 * c * t)) = fun t : ℝ => -(8 * c) * t := by
        funext t; ring
      rw [hfn]
      simpa using h1
    have hden : HasDerivAt (fun t : ℝ => (4 + t ^ 2 * c) ^ 2) 0 0 := by
      have h1 : HasDerivAt (fun t : ℝ => 4 + t ^ 2 * c) 0 0 := by
        simpa using ((hasDerivAt_pow 2 (0 : ℝ)).mul_const c).const_add (4 : ℝ)
      simpa using h1.fun_pow 2
    have hq := hnum.fun_div hden (by norm_num)
    convert hq using 1
    norm_num; ring

/-- Exact `C²` quadratic polynomial `a₀ + a₁ t + a₂ t²`. -/
private def C2AtZero.quad (a₀ a₁ a₂ : ℝ) :
    C2AtZero (fun t : ℝ => a₀ + a₁ * t + a₂ * t ^ 2) where
  f' := fun t => a₁ + 2 * a₂ * t
  hf := fun t => by
    have h1 := (hasDerivAt_const t a₀).fun_add ((hasDerivAt_id t).const_mul a₁)
    have h2 := ((hasDerivAt_pow 2 t).const_mul a₂)
    convert h1.fun_add h2 using 1
    ring
  f'' := 2 * a₂
  hf'' := by
    have h1 := (hasDerivAt_const (0 : ℝ) a₁).fun_add ((hasDerivAt_id (0 : ℝ)).const_mul (2 * a₂))
    have hfn : (fun t : ℝ => a₁ + 2 * a₂ * t) = fun t : ℝ => a₁ + 2 * a₂ * _root_.id t := by
      funext t; rfl
    rw [hfn]
    simpa using h1

/-- Exact `C²` log-derivative lemma at a stationary point: if `g 0 > 0`, `g' 0 = 0`, then
`HasDerivAt (deriv (Real.log ∘ g)) (g'' / g 0) 0`. -/
private lemma C2AtZero.hasDerivAt_deriv_log {g : ℝ → ℝ} (G : C2AtZero g)
    (hg0 : 0 < g 0) (hstat : G.f' 0 = 0) :
    HasDerivAt (fun t => Real.log (g t)) 0 0 ∧
    HasDerivAt (deriv (fun t => Real.log (g t))) (G.f'' / g 0) 0 := by
  have hcont : ContinuousAt g 0 := (G.hf 0).continuousAt
  have hpos_ev : ∀ᶠ t in nhds (0 : ℝ), 0 < g t :=
    hcont.eventually (Ioi_mem_nhds hg0)
  have hderiv_ev : deriv (fun t => Real.log (g t)) =ᶠ[nhds (0 : ℝ)] fun t => G.f' t / g t := by
    filter_upwards [hpos_ev] with t ht
    exact ((G.hf t).log ht.ne').deriv
  have hfirst : HasDerivAt (fun t => Real.log (g t)) 0 0 := by
    have h1 := (G.hf 0).log hg0.ne'
    simpa [hstat] using h1
  have hratio : HasDerivAt (fun t => G.f' t / g t) (G.f'' / g 0) 0 := by
    have h1 := G.hf''.fun_div (G.hf 0) hg0.ne'
    have hsimp : (G.f'' * g 0 - G.f' 0 * G.f' 0) / g 0 ^ 2 = G.f'' / g 0 := by
      rw [hstat]; field_simp [hg0.ne']; ring
    rwa [hsimp] at h1
  exact ⟨hfirst, (Filter.EventuallyEq.hasDerivAt_iff hderiv_ev).mpr hratio⟩

/-- Exact `C²` bundle for `t ↦ gaugeCurvature (sphereRetract V t)` with exact `F(0) = 48`,
`F'(0) = 0`, and `F''(0) = -16 * (chiralEnergy V + shearEnergy V)`. -/
private lemma curvature_retract_c2 (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ)
    (hskew : ∀ a, (V a)ᵀ = -V a) (htang : ∀ a, frobInner (V a) (selfDualSU2_4 a) = 0) :
    ∃ F : C2AtZero (fun t => gaugeCurvature (sphereRetract V t)),
      gaugeCurvature (sphereRetract V 0) = 48 ∧
      F.f' 0 = 0 ∧
      F.f'' = -16 * (chiralEnergy V + shearEnergy V) := by
  have hS_skew : ∀ a : Fin 3, (selfDualSU2_4 a)ᵀ = -selfDualSU2_4 a :=
    gaugeSector_metriplectic_ascent_and_selfDual_su2_crystal.2.2.1.1
  have hdiag : ∀ a : Fin 3, su2LCoord (V a) a = 0 := fun a => by
    unfold su2LCoord; rw [htang a]; norm_num
  -- Shorthand coordinates for V
  set a01 := su2LCoord (V 0) 1; set a02 := su2LCoord (V 0) 2
  set a10 := su2LCoord (V 1) 0; set a12 := su2LCoord (V 1) 2
  set a20 := su2LCoord (V 2) 0; set a21 := su2LCoord (V 2) 1
  set b00 := su2RCoord (V 0) 0; set b01 := su2RCoord (V 0) 1; set b02 := su2RCoord (V 0) 2
  set b10 := su2RCoord (V 1) 0; set b11 := su2RCoord (V 1) 1; set b12 := su2RCoord (V 1) 2
  set b20 := su2RCoord (V 2) 0; set b21 := su2RCoord (V 2) 1; set b22 := su2RCoord (V 2) 2
  set n0 := ZeroNNFrontier.frobSq (V 0)
  set n1 := ZeroNNFrontier.frobSq (V 1)
  set n2 := ZeroNNFrontier.frobSq (V 2)
  have hn0 : n0 = 4 * (a01 ^ 2 + a02 ^ 2 + b00 ^ 2 + b01 ^ 2 + b02 ^ 2) := by
    show ZeroNNFrontier.frobSq (V 0) = _
    rw [frobSq_so4_coords (V 0) (hskew 0), hdiag 0]; ring
  have hn1 : n1 = 4 * (a10 ^ 2 + a12 ^ 2 + b10 ^ 2 + b11 ^ 2 + b12 ^ 2) := by
    show ZeroNNFrontier.frobSq (V 1) = _
    rw [frobSq_so4_coords (V 1) (hskew 1), hdiag 1]; ring
  have hn2 : n2 = 4 * (a20 ^ 2 + a21 ^ 2 + b20 ^ 2 + b21 ^ 2 + b22 ^ 2) := by
    show ZeroNNFrontier.frobSq (V 2) = _
    rw [frobSq_so4_coords (V 2) (hskew 2), hdiag 2]; ring
  -- Helper: each pair term (a, b) with a ≠ b has explicit C2AtZero bundle
  have hpair_eq : ∀ (a b : Fin 3) (t : ℝ),
      ZeroNNFrontier.frobSq (matComm (sphereRetract V t a) (sphereRetract V t b)) =
        scaleSq V a t * scaleSq V b t *
          ZeroNNFrontier.frobSq (matComm (selfDualSU2_4 a + t • V a) (selfDualSU2_4 b + t • V b)) := by
    intro a b t
    unfold sphereRetract
    have hmc : matComm
        ((2 / Real.sqrt (4 + t ^ 2 * ZeroNNFrontier.frobSq (V a))) • (selfDualSU2_4 a + t • V a))
        ((2 / Real.sqrt (4 + t ^ 2 * ZeroNNFrontier.frobSq (V b))) • (selfDualSU2_4 b + t • V b)) =
        ((2 / Real.sqrt (4 + t ^ 2 * ZeroNNFrontier.frobSq (V a))) *
         (2 / Real.sqrt (4 + t ^ 2 * ZeroNNFrontier.frobSq (V b)))) •
          matComm (selfDualSU2_4 a + t • V a) (selfDualSU2_4 b + t • V b) := by
      rw [matComm_smul_left_m27, matComm_smul_right_m27, smul_smul]
    rw [hmc, frobSq_smul_m27, mul_pow, scaleSq_eq_r_sq, scaleSq_eq_r_sq]
  -- Symmetry of commutator Frobenius norm squared
  have hpair_symm : ∀ (a b : Fin 3) (t : ℝ),
      ZeroNNFrontier.frobSq (matComm (sphereRetract V t b) (sphereRetract V t a)) =
      ZeroNNFrontier.frobSq (matComm (sphereRetract V t a) (sphereRetract V t b)) := by
    intro a b t
    have hneg : matComm (sphereRetract V t b) (sphereRetract V t a) =
        -matComm (sphereRetract V t a) (sphereRetract V t b) := by unfold matComm; abel
    rw [hneg]; unfold ZeroNNFrontier.frobSq; simp
  have hpair_self : ∀ (a : Fin 3) (t : ℝ),
      ZeroNNFrontier.frobSq (matComm (sphereRetract V t a) (sphereRetract V t a)) = 0 := by
    intro a t
    have h0 : matComm (sphereRetract V t a) (sphereRetract V t a) = 0 := by unfold matComm; simp
    rw [h0]; unfold ZeroNNFrontier.frobSq; simp
  -- Pair (0, 1): build C2AtZero of frobSq [S_0 + t V_0, S_1 + t V_1]
  have hsk_lin : ∀ (a : Fin 3) (t : ℝ), (selfDualSU2_4 a + t • V a)ᵀ = -(selfDualSU2_4 a + t • V a) :=
    fun a t => by rw [Matrix.transpose_add, Matrix.transpose_smul, hS_skew a, hskew a]; simp; abel
  -- Helper: square of a quadratic C2AtZero
  let mkSq := fun (u₀ u₁ u₂ : ℝ) =>
    let q := C2AtZero.quad u₀ u₁ u₂
    q.mul q
  -- Pair (0, 1) polynomial: 6 squared quadratics * 16
  let p01 :=
    (mkSq 0 (-a02) (a01 * a12 - a02 * 0)).add (
    (mkSq 0 (-a12) (a02 * a10 - 0 * a12)).add (
    (mkSq 1 0 (-a01 * a10)).add (
    (mkSq 0 0 (b01 * b12 - b02 * b11)).add (
    (mkSq 0 0 (b02 * b10 - b00 * b12)).add
    (mkSq 0 0 (b00 * b11 - b01 * b10))))))
  let P01 := (C2AtZero.scaleSq_fn n0 (frobSq_nonneg_m27 (V 0))).mul
    ((C2AtZero.scaleSq_fn n1 (frobSq_nonneg_m27 (V 1))).mul (C2AtZero.const_mul 16 p01))
  -- Pair (1, 2) polynomial
  let p12 :=
    (mkSq 1 0 (-a12 * a21)).add (
    (mkSq 0 (-a10) (a12 * a20 - a10 * 0)).add (
    (mkSq 0 (-a20) (a10 * a21 - 0 * a20)).add (
    (mkSq 0 0 (b11 * b22 - b12 * b21)).add (
    (mkSq 0 0 (b12 * b20 - b10 * b22)).add
    (mkSq 0 0 (b10 * b21 - b11 * b20))))))
  let P12 := (C2AtZero.scaleSq_fn n1 (frobSq_nonneg_m27 (V 1))).mul
    ((C2AtZero.scaleSq_fn n2 (frobSq_nonneg_m27 (V 2))).mul (C2AtZero.const_mul 16 p12))
  -- Pair (2, 0) polynomial
  let p20 :=
    (mkSq 0 (-a01) (a21 * a02 - 0 * a01)).add (
    (mkSq 1 0 (-a20 * a02)).add (
    (mkSq 0 (-a21) (a20 * a01 - a21 * 0)).add (
    (mkSq 0 0 (b21 * b02 - b22 * b01)).add (
    (mkSq 0 0 (b22 * b00 - b20 * b02)).add
    (mkSq 0 0 (b20 * b01 - b21 * b00))))))
  let P20 := (C2AtZero.scaleSq_fn n2 (frobSq_nonneg_m27 (V 2))).mul
    ((C2AtZero.scaleSq_fn n0 (frobSq_nonneg_m27 (V 0))).mul (C2AtZero.const_mul 16 p20))
  let F_tot := P01.add (P12.add P20)
  have hFeq : (fun t => gaugeCurvature (sphereRetract V t)) =
      fun t =>
        (4 / (4 + t ^ 2 * n0)) * ((4 / (4 + t ^ 2 * n1)) * (16 *
          (((0 + -a02 * t + (a01 * a12 - a02 * 0) * t ^ 2) * (0 + -a02 * t + (a01 * a12 - a02 * 0) * t ^ 2)) +
          (((0 + -a12 * t + (a02 * a10 - 0 * a12) * t ^ 2) * (0 + -a12 * t + (a02 * a10 - 0 * a12) * t ^ 2)) +
          (((1 + 0 * t + (-a01 * a10) * t ^ 2) * (1 + 0 * t + (-a01 * a10) * t ^ 2)) +
          (((0 + 0 * t + (b01 * b12 - b02 * b11) * t ^ 2) * (0 + 0 * t + (b01 * b12 - b02 * b11) * t ^ 2)) +
          (((0 + 0 * t + (b02 * b10 - b00 * b12) * t ^ 2) * (0 + 0 * t + (b02 * b10 - b00 * b12) * t ^ 2)) +
           ((0 + 0 * t + (b00 * b11 - b01 * b10) * t ^ 2) * (0 + 0 * t + (b00 * b11 - b01 * b10) * t ^ 2))))))))) +
        ((4 / (4 + t ^ 2 * n1)) * ((4 / (4 + t ^ 2 * n2)) * (16 *
          (((1 + 0 * t + (-a12 * a21) * t ^ 2) * (1 + 0 * t + (-a12 * a21) * t ^ 2)) +
          (((0 + -a10 * t + (a12 * a20 - a10 * 0) * t ^ 2) * (0 + -a10 * t + (a12 * a20 - a10 * 0) * t ^ 2)) +
          (((0 + -a20 * t + (a10 * a21 - 0 * a20) * t ^ 2) * (0 + -a20 * t + (a10 * a21 - 0 * a20) * t ^ 2)) +
          (((0 + 0 * t + (b11 * b22 - b12 * b21) * t ^ 2) * (0 + 0 * t + (b11 * b22 - b12 * b21) * t ^ 2)) +
          (((0 + 0 * t + (b12 * b20 - b10 * b22) * t ^ 2) * (0 + 0 * t + (b12 * b20 - b10 * b22) * t ^ 2)) +
           ((0 + 0 * t + (b10 * b21 - b11 * b20) * t ^ 2) * (0 + 0 * t + (b10 * b21 - b11 * b20) * t ^ 2))))))))) +
        (4 / (4 + t ^ 2 * n2)) * ((4 / (4 + t ^ 2 * n0)) * (16 *
          (((0 + -a01 * t + (a21 * a02 - 0 * a01) * t ^ 2) * (0 + -a01 * t + (a21 * a02 - 0 * a01) * t ^ 2)) +
          (((1 + 0 * t + (-a20 * a02) * t ^ 2) * (1 + 0 * t + (-a20 * a02) * t ^ 2)) +
          (((0 + -a21 * t + (a20 * a01 - a21 * 0) * t ^ 2) * (0 + -a21 * t + (a20 * a01 - a21 * 0) * t ^ 2)) +
          (((0 + 0 * t + (b21 * b02 - b22 * b01) * t ^ 2) * (0 + 0 * t + (b21 * b02 - b22 * b01) * t ^ 2)) +
          (((0 + 0 * t + (b22 * b00 - b20 * b02) * t ^ 2) * (0 + 0 * t + (b22 * b00 - b20 * b02) * t ^ 2)) +
           ((0 + 0 * t + (b20 * b01 - b21 * b00) * t ^ 2) * (0 + 0 * t + (b20 * b01 - b21 * b00) * t ^ 2)))))))))) := by
    funext t
    unfold gaugeCurvature
    change (1 / 2 : ℝ) * ∑ a : Fin 3, ∑ b : Fin 3,
      ZeroNNFrontier.frobSq (matComm (sphereRetract V t a) (sphereRetract V t b)) = _
    rw [Fin.sum_univ_three]
    simp only [Fin.sum_univ_three, hpair_self, hpair_symm 0 1, hpair_symm 1 2, hpair_symm 2 0]
    have hsum : (1 / 2 : ℝ) * ((0 + ZeroNNFrontier.frobSq (matComm (sphereRetract V t 0) (sphereRetract V t 1)) +
        ZeroNNFrontier.frobSq (matComm (sphereRetract V t 2) (sphereRetract V t 0))) +
        (ZeroNNFrontier.frobSq (matComm (sphereRetract V t 0) (sphereRetract V t 1)) + 0 +
          ZeroNNFrontier.frobSq (matComm (sphereRetract V t 1) (sphereRetract V t 2))) +
        (ZeroNNFrontier.frobSq (matComm (sphereRetract V t 2) (sphereRetract V t 0)) +
          ZeroNNFrontier.frobSq (matComm (sphereRetract V t 1) (sphereRetract V t 2)) + 0)) =
        ZeroNNFrontier.frobSq (matComm (sphereRetract V t 0) (sphereRetract V t 1)) +
        (ZeroNNFrontier.frobSq (matComm (sphereRetract V t 1) (sphereRetract V t 2)) +
         ZeroNNFrontier.frobSq (matComm (sphereRetract V t 2) (sphereRetract V t 0))) := by ring
    rw [hsum, hpair_eq 0 1 t, hpair_eq 1 2 t, hpair_eq 2 0 t]
    rw [frobSq_matComm_so4_coords _ _ (hsk_lin 0 t) (hsk_lin 1 t),
        frobSq_matComm_so4_coords _ _ (hsk_lin 1 t) (hsk_lin 2 t),
        frobSq_matComm_so4_coords _ _ (hsk_lin 2 t) (hsk_lin 0 t)]
    have h00 : su2LCoord (selfDualSU2_4 0 + t • V 0) 0 = 1 := by
      rw [su2LCoord_add_smul, su2LCoord_selfDual, hdiag 0]; simp
    have h01 : su2LCoord (selfDualSU2_4 0 + t • V 0) 1 = t * a01 := by
      rw [su2LCoord_add_smul, su2LCoord_selfDual]; simp [a01]
    have h02 : su2LCoord (selfDualSU2_4 0 + t • V 0) 2 = t * a02 := by
      rw [su2LCoord_add_smul, su2LCoord_selfDual]; simp [a02]
    have h10 : su2LCoord (selfDualSU2_4 1 + t • V 1) 0 = t * a10 := by
      rw [su2LCoord_add_smul, su2LCoord_selfDual]; simp [a10]
    have h11 : su2LCoord (selfDualSU2_4 1 + t • V 1) 1 = 1 := by
      rw [su2LCoord_add_smul, su2LCoord_selfDual, hdiag 1]; simp
    have h12 : su2LCoord (selfDualSU2_4 1 + t • V 1) 2 = t * a12 := by
      rw [su2LCoord_add_smul, su2LCoord_selfDual]; simp [a12]
    have h20 : su2LCoord (selfDualSU2_4 2 + t • V 2) 0 = t * a20 := by
      rw [su2LCoord_add_smul, su2LCoord_selfDual]; simp [a20]
    have h21 : su2LCoord (selfDualSU2_4 2 + t • V 2) 1 = t * a21 := by
      rw [su2LCoord_add_smul, su2LCoord_selfDual]; simp [a21]
    have h22 : su2LCoord (selfDualSU2_4 2 + t • V 2) 2 = 1 := by
      rw [su2LCoord_add_smul, su2LCoord_selfDual, hdiag 2]; simp
    have hR : ∀ (a k : Fin 3), su2RCoord (selfDualSU2_4 a + t • V a) k = t * su2RCoord (V a) k := fun a k => by
      rw [su2RCoord_add_smul, su2RCoord_selfDual, zero_add]
    rw [h00, h01, h02, h10, h11, h12, h20, h21, h22,
        hR 0 0, hR 0 1, hR 0 2, hR 1 0, hR 1 1, hR 1 2, hR 2 0, hR 2 1, hR 2 2]
    dsimp only [scaleSq]
    ring
  refine ⟨C2AtZero.congr hFeq.symm F_tot, ?_, ?_, ?_⟩
  · have h0 : sphereRetract V 0 = selfDualSU2_4 := funext (sphereRetract_zero V)
    rw [h0]; exact gaugeSector_metriplectic_ascent_and_selfDual_su2_crystal.2.2.1.2.2.2.2.2.2.1
  · dsimp only [C2AtZero.congr, F_tot, P01, P12, P20, p01, p12, p20, mkSq,
      C2AtZero.add, C2AtZero.mul, C2AtZero.const_mul, C2AtZero.scaleSq_fn, C2AtZero.quad]
    ring
  · dsimp only [C2AtZero.congr, F_tot, P01, P12, P20, p01, p12, p20, mkSq,
      C2AtZero.add, C2AtZero.mul, C2AtZero.const_mul, C2AtZero.scaleSq_fn, C2AtZero.quad]
    rw [hn0, hn1, hn2]
    unfold chiralEnergy shearEnergy
    rw [Fin.sum_univ_three]
    simp only [Fin.sum_univ_three]
    ring

/-- Exact `C²` bundle for `t ↦ frobSq (gaugeGram (sphereRetract V t))` with exact `fG(0) = 12`,
`fG'(0) = 0`, and `fG''(0) = 8 * shearEnergy V`. -/
private lemma gramFrobSq_retract_c2 (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ)
    (hskew : ∀ a, (V a)ᵀ = -V a) (htang : ∀ a, frobInner (V a) (selfDualSU2_4 a) = 0) :
    ∃ G : C2AtZero (fun t => ZeroNNFrontier.frobSq (gaugeGram (sphereRetract V t))),
      ZeroNNFrontier.frobSq (gaugeGram (sphereRetract V 0)) = 12 ∧
      G.f' 0 = 0 ∧
      G.f'' = 8 * shearEnergy V := by
  have hS_skew : ∀ a : Fin 3, (selfDualSU2_4 a)ᵀ = -selfDualSU2_4 a :=
    gaugeSector_metriplectic_ascent_and_selfDual_su2_crystal.2.2.1.1
  have hdiag : ∀ a : Fin 3, su2LCoord (V a) a = 0 := fun a => by
    unfold su2LCoord; rw [htang a]; norm_num
  set a01 := su2LCoord (V 0) 1; set a02 := su2LCoord (V 0) 2
  set a10 := su2LCoord (V 1) 0; set a12 := su2LCoord (V 1) 2
  set a20 := su2LCoord (V 2) 0; set a21 := su2LCoord (V 2) 1
  set b00 := su2RCoord (V 0) 0; set b01 := su2RCoord (V 0) 1; set b02 := su2RCoord (V 0) 2
  set b10 := su2RCoord (V 1) 0; set b11 := su2RCoord (V 1) 1; set b12 := su2RCoord (V 1) 2
  set b20 := su2RCoord (V 2) 0; set b21 := su2RCoord (V 2) 1; set b22 := su2RCoord (V 2) 2
  set n0 := ZeroNNFrontier.frobSq (V 0)
  set n1 := ZeroNNFrontier.frobSq (V 1)
  set n2 := ZeroNNFrontier.frobSq (V 2)
  have hsk_lin : ∀ (a : Fin 3) (t : ℝ), (selfDualSU2_4 a + t • V a)ᵀ = -(selfDualSU2_4 a + t • V a) :=
    fun a t => by rw [Matrix.transpose_add, Matrix.transpose_smul, hS_skew a, hskew a]; simp; abel
  have hdiagG : ∀ (a : Fin 3) (t : ℝ), gaugeGram (sphereRetract V t) a a = 2 := by
    intro a t
    unfold gaugeGram
    simp only [Matrix.of_apply]
    rw [frobInner_self_m27, sphereRetract_frobSq V htang t a]; norm_num
  have hsymmG : ∀ (a b : Fin 3) (t : ℝ),
      gaugeGram (sphereRetract V t) b a = gaugeGram (sphereRetract V t) a b := fun a b t => by
    unfold gaugeGram; simp only [Matrix.of_apply, frobInner_comm_m27]
  have hoff_sq : ∀ (a b : Fin 3) (t : ℝ),
      (gaugeGram (sphereRetract V t) a b) ^ 2 =
        scaleSq V a t * scaleSq V b t *
          ((1 / 2 : ℝ) * frobInner (selfDualSU2_4 a + t • V a) (selfDualSU2_4 b + t • V b)) ^ 2 := by
    intro a b t
    unfold gaugeGram sphereRetract
    simp only [Matrix.of_apply]
    have hsm : frobInner
        ((2 / Real.sqrt (4 + t ^ 2 * ZeroNNFrontier.frobSq (V a))) • (selfDualSU2_4 a + t • V a))
        ((2 / Real.sqrt (4 + t ^ 2 * ZeroNNFrontier.frobSq (V b))) • (selfDualSU2_4 b + t • V b)) =
        (2 / Real.sqrt (4 + t ^ 2 * ZeroNNFrontier.frobSq (V a))) *
        (2 / Real.sqrt (4 + t ^ 2 * ZeroNNFrontier.frobSq (V b))) *
        frobInner (selfDualSU2_4 a + t • V a) (selfDualSU2_4 b + t • V b) := by
      unfold frobInner
      simp only [Matrix.smul_apply, smul_eq_mul, Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
    rw [hsm]
    have hpow : ((1 / 2 : ℝ) * ((2 / Real.sqrt (4 + t ^ 2 * ZeroNNFrontier.frobSq (V a))) *
        (2 / Real.sqrt (4 + t ^ 2 * ZeroNNFrontier.frobSq (V b))) *
        frobInner (selfDualSU2_4 a + t • V a) (selfDualSU2_4 b + t • V b))) ^ 2 =
        (2 / Real.sqrt (4 + t ^ 2 * ZeroNNFrontier.frobSq (V a))) ^ 2 *
        (2 / Real.sqrt (4 + t ^ 2 * ZeroNNFrontier.frobSq (V b))) ^ 2 *
        ((1 / 2 : ℝ) * frobInner (selfDualSU2_4 a + t • V a) (selfDualSU2_4 b + t • V b)) ^ 2 := by ring
    rw [hpow, scaleSq_eq_r_sq, scaleSq_eq_r_sq]
  let mkSq := fun (u₀ u₁ u₂ : ℝ) =>
    let q := C2AtZero.quad u₀ u₁ u₂
    q.mul q
  let c01_2 := 2 * (a02 * a12 + b00 * b10 + b01 * b11 + b02 * b12)
  let c12_2 := 2 * (a10 * a20 + b10 * b20 + b11 * b21 + b12 * b22)
  let c20_2 := 2 * (a21 * a01 + b20 * b00 + b21 * b01 + b22 * b02)
  let Q01 := C2AtZero.const_mul 2 ((C2AtZero.scaleSq_fn n0 (frobSq_nonneg_m27 (V 0))).mul
    ((C2AtZero.scaleSq_fn n1 (frobSq_nonneg_m27 (V 1))).mul (mkSq 0 (2 * (a10 + a01)) c01_2)))
  let Q12 := C2AtZero.const_mul 2 ((C2AtZero.scaleSq_fn n1 (frobSq_nonneg_m27 (V 1))).mul
    ((C2AtZero.scaleSq_fn n2 (frobSq_nonneg_m27 (V 2))).mul (mkSq 0 (2 * (a21 + a12)) c12_2)))
  let Q20 := C2AtZero.const_mul 2 ((C2AtZero.scaleSq_fn n2 (frobSq_nonneg_m27 (V 2))).mul
    ((C2AtZero.scaleSq_fn n0 (frobSq_nonneg_m27 (V 0))).mul (mkSq 0 (2 * (a02 + a20)) c20_2)))
  let G_tot := (C2AtZero.const 12).add (Q01.add (Q12.add Q20))
  have hGeq : (fun t => ZeroNNFrontier.frobSq (gaugeGram (sphereRetract V t))) =
      fun t =>
        12 + (2 * ((4 / (4 + t ^ 2 * n0)) * ((4 / (4 + t ^ 2 * n1)) *
          ((0 + 2 * (a10 + a01) * t + c01_2 * t ^ 2) * (0 + 2 * (a10 + a01) * t + c01_2 * t ^ 2)))) +
        (2 * ((4 / (4 + t ^ 2 * n1)) * ((4 / (4 + t ^ 2 * n2)) *
          ((0 + 2 * (a21 + a12) * t + c12_2 * t ^ 2) * (0 + 2 * (a21 + a12) * t + c12_2 * t ^ 2)))) +
         2 * ((4 / (4 + t ^ 2 * n2)) * ((4 / (4 + t ^ 2 * n0)) *
          ((0 + 2 * (a02 + a20) * t + c20_2 * t ^ 2) * (0 + 2 * (a02 + a20) * t + c20_2 * t ^ 2)))))) := by
    funext t
    unfold ZeroNNFrontier.frobSq
    rw [Fin.sum_univ_three]
    simp only [Fin.sum_univ_three, hdiagG, hsymmG 0 1, hsymmG 1 2, hsymmG 2 0]
    have hsum : (2 ^ 2 + gaugeGram (sphereRetract V t) 0 1 ^ 2 + gaugeGram (sphereRetract V t) 2 0 ^ 2) +
        (gaugeGram (sphereRetract V t) 0 1 ^ 2 + 2 ^ 2 + gaugeGram (sphereRetract V t) 1 2 ^ 2) +
        (gaugeGram (sphereRetract V t) 2 0 ^ 2 + gaugeGram (sphereRetract V t) 1 2 ^ 2 + 2 ^ 2) =
        12 + (2 * gaugeGram (sphereRetract V t) 0 1 ^ 2 +
        (2 * gaugeGram (sphereRetract V t) 1 2 ^ 2 + 2 * gaugeGram (sphereRetract V t) 2 0 ^ 2)) := by ring
    rw [hsum, hoff_sq 0 1 t, hoff_sq 1 2 t, hoff_sq 2 0 t]
    rw [frobInner_so4_coords _ _ (hsk_lin 0 t) (hsk_lin 1 t),
        frobInner_so4_coords _ _ (hsk_lin 1 t) (hsk_lin 2 t),
        frobInner_so4_coords _ _ (hsk_lin 2 t) (hsk_lin 0 t)]
    have h00 : su2LCoord (selfDualSU2_4 0 + t • V 0) 0 = 1 := by
      rw [su2LCoord_add_smul, su2LCoord_selfDual, hdiag 0]; simp
    have h01 : su2LCoord (selfDualSU2_4 0 + t • V 0) 1 = t * a01 := by
      rw [su2LCoord_add_smul, su2LCoord_selfDual]; simp [a01]
    have h02 : su2LCoord (selfDualSU2_4 0 + t • V 0) 2 = t * a02 := by
      rw [su2LCoord_add_smul, su2LCoord_selfDual]; simp [a02]
    have h10 : su2LCoord (selfDualSU2_4 1 + t • V 1) 0 = t * a10 := by
      rw [su2LCoord_add_smul, su2LCoord_selfDual]; simp [a10]
    have h11 : su2LCoord (selfDualSU2_4 1 + t • V 1) 1 = 1 := by
      rw [su2LCoord_add_smul, su2LCoord_selfDual, hdiag 1]; simp
    have h12 : su2LCoord (selfDualSU2_4 1 + t • V 1) 2 = t * a12 := by
      rw [su2LCoord_add_smul, su2LCoord_selfDual]; simp [a12]
    have h20 : su2LCoord (selfDualSU2_4 2 + t • V 2) 0 = t * a20 := by
      rw [su2LCoord_add_smul, su2LCoord_selfDual]; simp [a20]
    have h21 : su2LCoord (selfDualSU2_4 2 + t • V 2) 1 = t * a21 := by
      rw [su2LCoord_add_smul, su2LCoord_selfDual]; simp [a21]
    have h22 : su2LCoord (selfDualSU2_4 2 + t • V 2) 2 = 1 := by
      rw [su2LCoord_add_smul, su2LCoord_selfDual, hdiag 2]; simp
    have hR : ∀ (a k : Fin 3), su2RCoord (selfDualSU2_4 a + t • V a) k = t * su2RCoord (V a) k := fun a k => by
      rw [su2RCoord_add_smul, su2RCoord_selfDual, zero_add]
    rw [h00, h01, h02, h10, h11, h12, h20, h21, h22,
        hR 0 0, hR 0 1, hR 0 2, hR 1 0, hR 1 1, hR 1 2, hR 2 0, hR 2 1, hR 2 2]
    dsimp only [scaleSq, c01_2, c12_2, c20_2]
    ring
  refine ⟨C2AtZero.congr hGeq.symm G_tot, ?_, ?_, ?_⟩
  · have h0 : sphereRetract V 0 = selfDualSU2_4 := funext (sphereRetract_zero V)
    rw [h0, gaugeSector_metriplectic_ascent_and_selfDual_su2_crystal.2.2.1.2.2.2.2.1]
    unfold ZeroNNFrontier.frobSq; simp [Matrix.one_apply]; norm_num
  · dsimp only [C2AtZero.congr, G_tot, Q01, Q12, Q20, mkSq,
      C2AtZero.const, C2AtZero.add, C2AtZero.mul, C2AtZero.const_mul, C2AtZero.scaleSq_fn, C2AtZero.quad]
    ring
  · dsimp only [C2AtZero.congr, G_tot, Q01, Q12, Q20, mkSq,
      C2AtZero.const, C2AtZero.add, C2AtZero.mul, C2AtZero.const_mul, C2AtZero.scaleSq_fn, C2AtZero.quad]
    unfold shearEnergy
    ring

/-- Exact closed-form second variation of `log Ĉ_p^gauge(sphereRetract V t)` at `t = 0`. -/
private lemma thm1_b_hessian (p : ℝ) (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ)
    (hskew : ∀ a, (V a)ᵀ = -V a) (htang : ∀ a, frobInner (V a) (selfDualSU2_4 a) = 0) :
    (∀ t a, (sphereRetract V t a)ᵀ = -sphereRetract V t a) ∧
    (∀ t a, ZeroNNFrontier.frobSq (sphereRetract V t a) = 4) ∧
    (∀ a, sphereRetract V 0 a = selfDualSU2_4 a) ∧
    (∀ a i j, HasDerivAt (fun t => sphereRetract V t a i j) (V a i j) 0) ∧
    HasDerivAt (fun t => Real.log (normalizedGaugeCapital p (sphereRetract V t))) 0 0 ∧
    HasDerivAt (deriv (fun t => Real.log (normalizedGaugeCapital p (sphereRetract V t))))
      (-(1 / 3 : ℝ) * chiralEnergy V - ((1 + 2 * p) / 3 : ℝ) * shearEnergy V) 0 := by
  rcases curvature_retract_c2 V hskew htang with ⟨F, hF0, hF1, hF2⟩
  rcases gramFrobSq_retract_c2 V hskew htang with ⟨G, hG0, hG1, hG2⟩
  have hlogF := F.hasDerivAt_deriv_log (by rw [hF0]; norm_num) hF1
  have hlogG := G.hasDerivAt_deriv_log (by rw [hG0]; norm_num) hG1
  -- On a neighborhood of t = 0 where F(t) > 0 and fG(t) > 0, log Ĉ_p^gauge splits cleanly!
  have hF_pos_ev : ∀ᶠ t in nhds (0 : ℝ), 0 < gaugeCurvature (sphereRetract V t) :=
    (F.hf 0).continuousAt.eventually (Ioi_mem_nhds (by change 0 < gaugeCurvature (sphereRetract V 0); rw [hF0]; norm_num))
  have hG_pos_ev : ∀ᶠ t in nhds (0 : ℝ), 0 < ZeroNNFrontier.frobSq (gaugeGram (sphereRetract V t)) :=
    (G.hf 0).continuousAt.eventually (Ioi_mem_nhds (by change 0 < ZeroNNFrontier.frobSq (gaugeGram (sphereRetract V 0)); rw [hG0]; norm_num))
  have htr_const : ∀ t : ℝ, Matrix.trace (gaugeGram (sphereRetract V t)) = 6 := fun t => by
    simp only [Matrix.trace, Matrix.diag_apply, gaugeGram, Matrix.of_apply, frobInner_self_m27,
      sphereRetract_frobSq V htang t, Fin.sum_univ_three]
    norm_num
  have hlog_ev : (fun t => Real.log (normalizedGaugeCapital p (sphereRetract V t))) =ᶠ[nhds (0 : ℝ)]
      fun t => Real.log (gaugeCurvature (sphereRetract V t)) -
        p * Real.log (ZeroNNFrontier.frobSq (gaugeGram (sphereRetract V t))) +
        (2 * p - 2) * Real.log 6 := by
    filter_upwards [hF_pos_ev, hG_pos_ev] with t hFt hGt
    unfold normalizedGaugeCapital capital SpectralLoheNystrom.participationRatio
    change Real.log (gaugeCurvature (sphereRetract V t) / Matrix.trace (gaugeGram (sphereRetract V t)) ^ 2 *
      (Matrix.trace (gaugeGram (sphereRetract V t)) ^ 2 / ZeroNNFrontier.frobSq (gaugeGram (sphereRetract V t))) ^ p) = _
    rw [htr_const t]
    have h36pos : (0 : ℝ) < 6 ^ 2 := by positivity
    rw [Real.log_mul (div_pos hFt h36pos).ne' (Real.rpow_pos_of_pos (div_pos h36pos hGt) p).ne',
      Real.log_div hFt.ne' h36pos.ne',
      Real.log_rpow (div_pos h36pos hGt),
      Real.log_div h36pos.ne' hGt.ne',
      Real.log_pow]
    push_cast
    ring
  have hfirst : HasDerivAt (fun t => Real.log (normalizedGaugeCapital p (sphereRetract V t))) 0 0 := by
    have hcomb : HasDerivAt (fun t => Real.log (gaugeCurvature (sphereRetract V t)) -
        p * Real.log (ZeroNNFrontier.frobSq (gaugeGram (sphereRetract V t))) +
        (2 * p - 2) * Real.log 6) 0 0 := by
      have h1 := (hlogF.1.fun_sub (hlogG.1.const_mul p)).fun_add
        (hasDerivAt_const (0 : ℝ) ((2 * p - 2) * Real.log 6))
      simpa using h1
    exact (Filter.EventuallyEq.hasDerivAt_iff hlog_ev).mpr hcomb
  have hderiv_ev : deriv (fun t => Real.log (normalizedGaugeCapital p (sphereRetract V t))) =ᶠ[nhds (0 : ℝ)]
      fun t => deriv (fun s => Real.log (gaugeCurvature (sphereRetract V s))) t -
        p * deriv (fun s => Real.log (ZeroNNFrontier.frobSq (gaugeGram (sphereRetract V s)))) t := by
    have h_nhds := hlog_ev.eventuallyEq_nhds
    filter_upwards [h_nhds, hF_pos_ev, hG_pos_ev] with t hteq hFt hGt
    have hdtF : HasDerivAt (fun s => Real.log (gaugeCurvature (sphereRetract V s)))
        (F.f' t / gaugeCurvature (sphereRetract V t)) t := (F.hf t).log hFt.ne'
    have hdtG : HasDerivAt (fun s => Real.log (ZeroNNFrontier.frobSq (gaugeGram (sphereRetract V s))))
        (G.f' t / ZeroNNFrontier.frobSq (gaugeGram (sphereRetract V t))) t := (G.hf t).log hGt.ne'
    have hdtC := (hdtF.fun_sub (hdtG.const_mul p)).fun_add (hasDerivAt_const t ((2 * p - 2) * Real.log 6))
    rw [hteq.deriv_eq, hdtC.deriv, hdtF.deriv, hdtG.deriv]
    ring
  have hsecond : HasDerivAt (deriv (fun t => Real.log (normalizedGaugeCapital p (sphereRetract V t))))
      (-(1 / 3 : ℝ) * chiralEnergy V - ((1 + 2 * p) / 3 : ℝ) * shearEnergy V) 0 := by
    have hcomb := hlogF.2.fun_sub (hlogG.2.const_mul p)
    have hval : F.f'' / gaugeCurvature (sphereRetract V 0) -
        p * (G.f'' / ZeroNNFrontier.frobSq (gaugeGram (sphereRetract V 0))) =
        -(1 / 3 : ℝ) * chiralEnergy V - ((1 + 2 * p) / 3 : ℝ) * shearEnergy V := by
      rw [hF0, hG0, hF2, hG2]; ring
    rw [hval] at hcomb
    exact (Filter.EventuallyEq.hasDerivAt_iff hderiv_ev).mpr hcomb
  exact ⟨sphereRetract_skew V hskew, sphereRetract_frobSq V htang,
    sphereRetract_zero V, sphereRetract_hasDerivAt_zero V, hfirst, hsecond⟩

/-- Sharp `p = -1/2` phase boundary for the second-variation quadratic form (nonpositivity for
`p ≥ -1/2`, adjoint-orbit tangent-space kernel for `p > -1/2`, and destabilization witness
`shearWitnessV` for `p < -1/2`). -/
private lemma thm1_c_phase :
    (∀ (p : ℝ) (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ),
      -(1 / 2 : ℝ) ≤ p →
      -(1 / 3 : ℝ) * chiralEnergy V - ((1 + 2 * p) / 3 : ℝ) * shearEnergy V ≤ 0) ∧
    (∀ (p : ℝ) (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ),
      (∀ a, (V a)ᵀ = -V a) →
      (∀ a, frobInner (V a) (selfDualSU2_4 a) = 0) →
      -(1 / 2 : ℝ) < p →
      ((-(1 / 3 : ℝ) * chiralEnergy V - ((1 + 2 * p) / 3 : ℝ) * shearEnergy V = 0) ↔
        ∃ c : Fin 3 → ℝ, ∀ a : Fin 3,
          V a = matComm (c 0 • selfDualSU2_4 0 + c 1 • selfDualSU2_4 1 + c 2 • selfDualSU2_4 2)
                  (selfDualSU2_4 a))) ∧
    ((∀ a : Fin 3, (shearWitnessV a)ᵀ = -shearWitnessV a) ∧
     (∀ a : Fin 3, frobInner (shearWitnessV a) (selfDualSU2_4 a) = 0) ∧
     orbitEnergy shearWitnessV = 0 ∧
     chiralEnergy shearWitnessV = 0 ∧
     shearEnergy shearWitnessV = 8 ∧
     ∀ p : ℝ, p < -(1 / 2 : ℝ) →
       0 < -(1 / 3 : ℝ) * chiralEnergy shearWitnessV -
         ((1 + 2 * p) / 3 : ℝ) * shearEnergy shearWitnessV) := by
  have hch_nn : ∀ V, 0 ≤ chiralEnergy V := fun V => by
    unfold chiralEnergy
    exact mul_nonneg (by norm_num) (Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => sq_nonneg _)
  have hsh_nn : ∀ V, 0 ≤ shearEnergy V := fun V => by
    unfold shearEnergy
    nlinarith [sq_nonneg (su2LCoord (V 0) 1 + su2LCoord (V 1) 0),
               sq_nonneg (su2LCoord (V 1) 2 + su2LCoord (V 2) 1),
               sq_nonneg (su2LCoord (V 2) 0 + su2LCoord (V 0) 2)]
  refine ⟨?_, ?_, ?_⟩
  · intro p V hp
    have _ : 0 ≤ (1 + 2 * p) / 3 := by linarith
    nlinarith [hch_nn V, hsh_nn V]
  · intro p V hskew htang hp
    rw [← orbit_characterization V hskew htang]
    have _ : 0 < (1 + 2 * p) / 3 := by linarith
    constructor
    · intro h0
      have hc0 : chiralEnergy V = 0 := by nlinarith [hch_nn V, hsh_nn V]
      have hs0 : shearEnergy V = 0 := by nlinarith [hch_nn V, hsh_nn V]
      exact ⟨hs0, hc0⟩
    · rintro ⟨hs0, hc0⟩
      rw [hs0, hc0]; ring
  · have hS_skew := gaugeSector_metriplectic_ascent_and_selfDual_su2_crystal.2.2.1.1
    have hw_skew : ∀ a : Fin 3, (shearWitnessV a)ᵀ = -shearWitnessV a := by
      intro a; fin_cases a
      · exact hS_skew 1
      · exact hS_skew 0
      · simp [shearWitnessV]
    have hw_tang : ∀ a : Fin 3, frobInner (shearWitnessV a) (selfDualSU2_4 a) = 0 := by
      intro a; fin_cases a
      · simp [shearWitnessV, frobInner_selfDual_selfDual]
      · simp [shearWitnessV, frobInner_selfDual_selfDual]
      · simp [shearWitnessV, frobInner]
    have h0L : ∀ b : Fin 3, su2LCoord (0 : Matrix (Fin 4) (Fin 4) ℝ) b = 0 := fun b => by
      unfold su2LCoord frobInner; simp
    have h0R : ∀ k : Fin 3, su2RCoord (0 : Matrix (Fin 4) (Fin 4) ℝ) k = 0 := fun k => by
      unfold su2RCoord frobInner; simp
    have hw_orb : orbitEnergy shearWitnessV = 0 := by
      unfold orbitEnergy
      simp [shearWitnessV, su2LCoord_selfDual, h0L]
    have hw_ch : chiralEnergy shearWitnessV = 0 := by
      unfold chiralEnergy
      rw [Fin.sum_univ_three]
      simp [shearWitnessV, su2RCoord_selfDual, h0R]
    have hw_sh : shearEnergy shearWitnessV = 8 := by
      unfold shearEnergy
      simp [shearWitnessV, su2LCoord_selfDual, h0L]; norm_num
    refine ⟨hw_skew, hw_tang, hw_orb, hw_ch, hw_sh, fun p hp => ?_⟩
    rw [hw_ch, hw_sh]; linarith

/-- Elementary 1D second-derivative test via Mean Value Theorem: if `f` is differentiable near `0`,
`f'(0) = 0`, and `f''(0) = H < 0`, then `f t < f 0` on a punctured neighborhood `0 < |t| < δ`. -/
private lemma strict_local_max_of_second_deriv_neg {f : ℝ → ℝ} {H : ℝ}
    (hf_diff : ∀ᶠ t in nhds (0 : ℝ), DifferentiableAt ℝ f t)
    (hf1 : HasDerivAt f 0 0)
    (hf2 : HasDerivAt (deriv f) H 0)
    (hH : H < 0) :
    ∃ δ > 0, ∀ t : ℝ, 0 < |t| → |t| < δ → f t < f 0 := by
  have hd0 : deriv f 0 = 0 := hf1.deriv
  have hslope : Filter.Tendsto (fun t : ℝ => t⁻¹ * deriv f t) (nhdsWithin 0 {0}ᶜ) (nhds H) := by
    simpa [hasDerivAt_iff_tendsto_slope_zero, slope_def_field, hd0, div_eq_inv_mul] using hf2
  have hneg_ev : ∀ᶠ t in nhdsWithin (0 : ℝ) {0}ᶜ, t⁻¹ * deriv f t < 0 :=
    hslope.eventually (Iio_mem_nhds hH)
  rw [eventually_nhdsWithin_iff] at hneg_ev
  have hboth := hneg_ev.and hf_diff
  rw [Metric.eventually_nhds_iff] at hboth
  rcases hboth with ⟨δ, hδpos, hδ⟩
  refine ⟨δ, hδpos, fun t ht0 htδ => ?_⟩
  rcases lt_or_gt_of_ne (abs_pos.mp ht0) with hlt | hgt
  · have hcont : ContinuousOn f (Set.Icc t 0) := fun x hx =>
      (hδ (by rw [Real.dist_eq, sub_zero, abs_of_nonpos hx.2]; linarith [hx.1, abs_of_nonpos hlt.le])).2.continuousAt.continuousWithinAt
    have hdiff : DifferentiableOn ℝ f (Set.Ioo t 0) := fun x hx =>
      (hδ (by rw [Real.dist_eq, sub_zero, abs_of_neg hx.2]; linarith [hx.1, abs_of_neg hlt])).2.differentiableWithinAt
    rcases exists_deriv_eq_slope f hlt hcont hdiff with ⟨c, hc, hce⟩
    have hdist : dist c 0 < δ := by
      rw [Real.dist_eq, sub_zero, abs_of_neg hc.2]; linarith [hc.1, abs_of_neg hlt]
    have hq := (hδ hdist).1 (ne_of_lt hc.2)
    have hinv : c⁻¹ < 0 := inv_lt_zero.mpr hc.2
    have hpos : 0 < deriv f c := by
      by_contra hle
      have hle' : deriv f c ≤ 0 := not_lt.mp hle
      have : 0 ≤ c⁻¹ * deriv f c := mul_nonneg_of_nonpos_of_nonpos hinv.le hle'
      linarith
    rw [hce, div_pos_iff] at hpos
    rcases hpos with ⟨h1, _⟩ | ⟨_, h2⟩ <;> linarith
  · have hcont : ContinuousOn f (Set.Icc 0 t) := fun x hx =>
      (hδ (by rw [Real.dist_eq, sub_zero, abs_of_nonneg hx.1]; linarith [hx.2, abs_of_nonneg hgt.le])).2.continuousAt.continuousWithinAt
    have hdiff : DifferentiableOn ℝ f (Set.Ioo 0 t) := fun x hx =>
      (hδ (by rw [Real.dist_eq, sub_zero, abs_of_pos hx.1]; linarith [hx.2, abs_of_pos hgt])).2.differentiableWithinAt
    rcases exists_deriv_eq_slope f hgt hcont hdiff with ⟨c, hc, hce⟩
    have hdist : dist c 0 < δ := by
      rw [Real.dist_eq, sub_zero, abs_of_pos hc.1]; linarith [hc.2, abs_of_pos hgt]
    have hq := (hδ hdist).1 (ne_of_gt hc.1)
    have hinv : 0 < c⁻¹ := inv_pos.mpr hc.1
    have hneg : deriv f c < 0 := by
      by_contra hle
      have hle' : 0 ≤ deriv f c := not_lt.mp hle
      have : 0 ≤ c⁻¹ * deriv f c := mul_nonneg hinv.le hle'
      linarith
    rw [hce, div_neg_iff] at hneg
    rcases hneg with ⟨_, h2⟩ | ⟨h1, _⟩ <;> linarith

/-- Directional strict local maximality of `normalizedGaugeCapital p` at `selfDualSU2_4` along
every skew tangent retraction `sphereRetract V` outside the `so(4)` adjoint-orbit tangent space for
`p > -1/2`. -/
private lemma thm1_c_directional_local_max (p : ℝ) (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ)
    (hskew : ∀ a, (V a)ᵀ = -V a) (htang : ∀ a, frobInner (V a) (selfDualSU2_4 a) = 0)
    (hp : -(1 / 2 : ℝ) < p)
    (hnot_orb : ¬ ∃ W : Matrix (Fin 4) (Fin 4) ℝ, Wᵀ = -W ∧
        ∀ a : Fin 3, V a = matComm W (selfDualSU2_4 a)) :
    ∃ δ > 0, ∀ t : ℝ, 0 < |t| → |t| < δ →
      normalizedGaugeCapital p (sphereRetract V t) < normalizedGaugeCapital p selfDualSU2_4 := by
  rcases curvature_retract_c2 V hskew htang with ⟨F, hF0, _, _⟩
  rcases gramFrobSq_retract_c2 V hskew htang with ⟨G, hG0, _, _⟩
  have hF_pos_ev : ∀ᶠ t in nhds (0 : ℝ), 0 < gaugeCurvature (sphereRetract V t) :=
    (F.hf 0).continuousAt.eventually
      (Ioi_mem_nhds (by show 0 < gaugeCurvature (sphereRetract V 0); rw [hF0]; norm_num))
  have hG_pos_ev : ∀ᶠ t in nhds (0 : ℝ), 0 < ZeroNNFrontier.frobSq (gaugeGram (sphereRetract V t)) :=
    (G.hf 0).continuousAt.eventually
      (Ioi_mem_nhds (by show 0 < ZeroNNFrontier.frobSq (gaugeGram (sphereRetract V 0)); rw [hG0]; norm_num))
  have htr_const : ∀ t : ℝ, Matrix.trace (gaugeGram (sphereRetract V t)) = 6 := fun t => by
    simp only [Matrix.trace, Matrix.diag_apply, gaugeGram, Matrix.of_apply, frobInner_self_m27,
      sphereRetract_frobSq V htang t, Fin.sum_univ_three]
    norm_num
  have hcap_pos_ev : ∀ᶠ t in nhds (0 : ℝ), 0 < normalizedGaugeCapital p (sphereRetract V t) := by
    filter_upwards [hF_pos_ev, hG_pos_ev] with t hFt hGt
    unfold normalizedGaugeCapital capital SpectralLoheNystrom.participationRatio
    change 0 < gaugeCurvature (sphereRetract V t) / Matrix.trace (gaugeGram (sphereRetract V t)) ^ 2 *
      (Matrix.trace (gaugeGram (sphereRetract V t)) ^ 2 / ZeroNNFrontier.frobSq (gaugeGram (sphereRetract V t))) ^ p
    rw [htr_const t]
    exact mul_pos (div_pos hFt (by norm_num)) (Real.rpow_pos_of_pos (div_pos (by norm_num) hGt) p)
  have hlog_ev : (fun t => Real.log (normalizedGaugeCapital p (sphereRetract V t))) =ᶠ[nhds (0 : ℝ)]
      fun t => Real.log (gaugeCurvature (sphereRetract V t)) -
        p * Real.log (ZeroNNFrontier.frobSq (gaugeGram (sphereRetract V t))) +
        (2 * p - 2) * Real.log 6 := by
    filter_upwards [hF_pos_ev, hG_pos_ev] with t hFt hGt
    unfold normalizedGaugeCapital capital SpectralLoheNystrom.participationRatio
    change Real.log (gaugeCurvature (sphereRetract V t) / Matrix.trace (gaugeGram (sphereRetract V t)) ^ 2 *
      (Matrix.trace (gaugeGram (sphereRetract V t)) ^ 2 / ZeroNNFrontier.frobSq (gaugeGram (sphereRetract V t))) ^ p) = _
    rw [htr_const t]
    have h36pos : (0 : ℝ) < 6 ^ 2 := by positivity
    rw [Real.log_mul (div_pos hFt h36pos).ne' (Real.rpow_pos_of_pos (div_pos h36pos hGt) p).ne',
      Real.log_div hFt.ne' h36pos.ne',
      Real.log_rpow (div_pos h36pos hGt),
      Real.log_div h36pos.ne' hGt.ne',
      Real.log_pow]
    push_cast
    ring
  have hdiff_ev : ∀ᶠ t in nhds (0 : ℝ),
      DifferentiableAt ℝ (fun s => Real.log (normalizedGaugeCapital p (sphereRetract V s))) t := by
    filter_upwards [hlog_ev.eventuallyEq_nhds, hF_pos_ev, hG_pos_ev] with t hteq hFt hGt
    have hdtF := (F.hf t).log hFt.ne'
    have hdtG := (G.hf t).log hGt.ne'
    have hdtC := (hdtF.fun_sub (hdtG.const_mul p)).fun_add (hasDerivAt_const t ((2 * p - 2) * Real.log 6))
    exact ((Filter.EventuallyEq.hasDerivAt_iff hteq).mpr hdtC).differentiableAt
  have hb := thm1_b_hessian p V hskew htang
  have hHle : -(1 / 3 : ℝ) * chiralEnergy V - ((1 + 2 * p) / 3 : ℝ) * shearEnergy V ≤ 0 :=
    thm1_c_phase.1 p V hp.le
  have hHne : -(1 / 3 : ℝ) * chiralEnergy V - ((1 + 2 * p) / 3 : ℝ) * shearEnergy V ≠ 0 := fun h0 =>
    hnot_orb ((so4_orbit_equiv V).mp ((thm1_c_phase.2.1 p V hskew htang hp).mp h0))
  have hHlt : -(1 / 3 : ℝ) * chiralEnergy V - ((1 + 2 * p) / 3 : ℝ) * shearEnergy V < 0 :=
    lt_of_le_of_ne hHle hHne
  rcases strict_local_max_of_second_deriv_neg hdiff_ev hb.2.2.2.2.1 hb.2.2.2.2.2 hHlt with ⟨δ₁, hδ₁, hlog_lt⟩
  rcases Metric.eventually_nhds_iff.mp hcap_pos_ev with ⟨δ₂, hδ₂, hpos₂⟩
  refine ⟨min δ₁ δ₂, lt_min hδ₁ hδ₂, fun t ht0 htδ => ?_⟩
  have hlt1 : |t| < δ₁ := lt_of_lt_of_le htδ (min_le_left _ _)
  have hlt2 : |t| < δ₂ := lt_of_lt_of_le htδ (min_le_right _ _)
  have hpt : 0 < normalizedGaugeCapital p (sphereRetract V t) := hpos₂ (by simpa [Real.dist_eq] using hlt2)
  have hp0 : 0 < normalizedGaugeCapital p (sphereRetract V 0) := hpos₂ (by simpa [Real.dist_eq] using hδ₂)
  have hcap_lt : normalizedGaugeCapital p (sphereRetract V t) < normalizedGaugeCapital p (sphereRetract V 0) :=
    (Real.log_lt_log_iff hpt hp0).mp (hlog_lt t ht0 hlt1)
  have h0eq : sphereRetract V 0 = selfDualSU2_4 := funext (sphereRetract_zero V)
  rwa [h0eq] at hcap_lt

/-- Chiral twin `antiSelfDualSU2_4` exact stationarity and Platonic gauge crystal invariants. -/
private lemma thm1_d_twin :
    (∀ a : Fin 3, (antiSelfDualSU2_4 a)ᵀ = -antiSelfDualSU2_4 a) ∧
    matComm (antiSelfDualSU2_4 0) (antiSelfDualSU2_4 1) = (2 : ℝ) • antiSelfDualSU2_4 2 ∧
    matComm (antiSelfDualSU2_4 1) (antiSelfDualSU2_4 2) = (2 : ℝ) • antiSelfDualSU2_4 0 ∧
    matComm (antiSelfDualSU2_4 2) (antiSelfDualSU2_4 0) = (2 : ℝ) • antiSelfDualSU2_4 1 ∧
    gaugeGram antiSelfDualSU2_4 = (2 : ℝ) • (1 : Matrix (Fin 3) (Fin 3) ℝ) ∧
    participationRatio (gaugeGram antiSelfDualSU2_4) = 3 ∧
    gaugeCurvature antiSelfDualSU2_4 = 48 ∧
    normalizedGaugeCurv antiSelfDualSU2_4 = 4 / 3 ∧
    (∀ p : ℝ, normalizedGaugeCapital p antiSelfDualSU2_4 = (4 / 3 : ℝ) * (3 : ℝ) ^ p) ∧
    (∀ (p : ℝ) (a : Fin 3), gaugeSphericalGrad p antiSelfDualSU2_4 a = 0) := by
  have hG : gaugeGram antiSelfDualSU2_4 = (2 : ℝ) • (1 : Matrix (Fin 3) (Fin 3) ℝ) := by
    ext a b; unfold gaugeGram; simp only [Matrix.of_apply, frobInner_antiSelfDual_antiSelfDual]
    fin_cases a <;> fin_cases b <;> norm_num
  have hPR : participationRatio (gaugeGram antiSelfDualSU2_4) = 3 := by
    rw [hG]; unfold participationRatio ZeroNNFrontier.frobSq
    simp [Matrix.trace, Matrix.one_apply]; norm_num
  have hfsq_r : ∀ a : Fin 3, ZeroNNFrontier.frobSq (antiSelfDualSU2_4 a) = 4 := fun a => by
    rw [← frobInner_self_m27, frobInner_antiSelfDual_antiSelfDual a a]; simp
  have hcomm_anti : ∀ a b : Fin 3,
      matComm (antiSelfDualSU2_4 b) (antiSelfDualSU2_4 a) = -matComm (antiSelfDualSU2_4 a) (antiSelfDualSU2_4 b) :=
    fun a b => by unfold matComm; abel
  have hcomm_self : ∀ a : Fin 3, matComm (antiSelfDualSU2_4 a) (antiSelfDualSU2_4 a) = 0 :=
    fun a => by unfold matComm; simp
  have hfsq_neg : ∀ X : Matrix (Fin 4) (Fin 4) ℝ, ZeroNNFrontier.frobSq (-X) = ZeroNNFrontier.frobSq X := fun X => by
    unfold ZeroNNFrontier.frobSq; simp
  have hF : gaugeCurvature antiSelfDualSU2_4 = 48 := by
    unfold gaugeCurvature
    change (1 / 2 : ℝ) * ∑ a : Fin 3, ∑ b : Fin 3,
      ZeroNNFrontier.frobSq (matComm (antiSelfDualSU2_4 a) (antiSelfDualSU2_4 b)) = 48
    rw [Fin.sum_univ_three]; simp only [Fin.sum_univ_three, hcomm_self]
    have hf0 : ZeroNNFrontier.frobSq (0 : Matrix (Fin 4) (Fin 4) ℝ) = 0 := by unfold ZeroNNFrontier.frobSq; simp
    rw [hf0, antiSelfDualSU2_comm_01, antiSelfDualSU2_comm_12, antiSelfDualSU2_comm_20,
      hcomm_anti 0 1, antiSelfDualSU2_comm_01, hcomm_anti 1 2, antiSelfDualSU2_comm_12,
      hcomm_anti 2 0, antiSelfDualSU2_comm_20, hfsq_neg, hfsq_neg, hfsq_neg,
      frobSq_smul_m27, frobSq_smul_m27, frobSq_smul_m27, hfsq_r 0, hfsq_r 1, hfsq_r 2]
    norm_num
  have htr : Matrix.trace (gaugeGram antiSelfDualSU2_4) = 6 := by
    rw [hG]; simp [Matrix.trace]; norm_num
  have hFhat : normalizedGaugeCurv antiSelfDualSU2_4 = 4 / 3 := by
    unfold normalizedGaugeCurv; rw [hF, htr]; norm_num
  have hcap : ∀ p : ℝ, normalizedGaugeCapital p antiSelfDualSU2_4 = (4 / 3 : ℝ) * (3 : ℝ) ^ p := fun p => by
    unfold normalizedGaugeCapital capital; rw [hPR]; change normalizedGaugeCurv antiSelfDualSU2_4 * _ = _
    rw [hFhat]
  have hcg : ∀ a : Fin 3, gaugeCurvGrad antiSelfDualSU2_4 a = (16 : ℝ) • antiSelfDualSU2_4 a := by
    intro a; unfold gaugeCurvGrad; rw [Fin.sum_univ_three]
    have hmc_smul : ∀ (c : ℝ) (X Y : Matrix (Fin 4) (Fin 4) ℝ), matComm X (c • Y) = c • matComm X Y :=
      fun c X Y => by unfold matComm; simp [smul_sub]
    have hmc_neg : ∀ (X Y : Matrix (Fin 4) (Fin 4) ℝ), matComm X (-Y) = -matComm X Y :=
      fun X Y => by unfold matComm; simp; abel
    have hmc_zero : ∀ X : Matrix (Fin 4) (Fin 4) ℝ, matComm X 0 = 0 := fun X => by unfold matComm; simp
    match a with
    | 0 =>
      rw [hcomm_self 0, antiSelfDualSU2_comm_01, hcomm_anti 2 0, antiSelfDualSU2_comm_20,
        hmc_neg, hmc_smul, hmc_smul, antiSelfDualSU2_comm_12, hcomm_anti 1 2, antiSelfDualSU2_comm_12,
        hmc_zero, zero_add]
      ext i j; simp only [Matrix.smul_apply, Matrix.add_apply, Matrix.neg_apply, smul_eq_mul]; ring
    | 1 =>
      rw [hcomm_anti 0 1, antiSelfDualSU2_comm_01, hcomm_self 1, antiSelfDualSU2_comm_12,
        hmc_neg, hmc_smul, hmc_smul, hcomm_anti 2 0, antiSelfDualSU2_comm_20, hmc_zero]
      ext i j; simp only [Matrix.smul_apply, Matrix.add_apply, Matrix.neg_apply, Matrix.zero_apply, smul_eq_mul]; ring
    | 2 =>
      rw [antiSelfDualSU2_comm_20, hcomm_anti 1 2, antiSelfDualSU2_comm_12, hcomm_self 2,
        hmc_neg, hmc_smul, hmc_smul, antiSelfDualSU2_comm_01, hcomm_anti 0 1, antiSelfDualSU2_comm_01,
        hmc_zero, add_zero]
      ext i j; simp only [Matrix.smul_apply, Matrix.add_apply, Matrix.neg_apply, smul_eq_mul]; ring
  have hfg : ∀ a : Fin 3, gaugeFrobSqGrad antiSelfDualSU2_4 a = (4 : ℝ) • antiSelfDualSU2_4 a := by
    intro a; unfold gaugeFrobSqGrad; rw [hG, Fin.sum_univ_three]
    fin_cases a <;> (ext i j; simp; ring)
  have hstat : ∀ (p : ℝ) (a : Fin 3), gaugeSphericalGrad p antiSelfDualSU2_4 a = 0 := by
    intro p a; unfold gaugeSphericalGrad matTangProj
    rw [hcg a, hfg a, smul_smul, smul_smul, ← sub_smul]
    set c : ℝ := 1 / gaugeCurvature antiSelfDualSU2_4 * 16 - p / ZeroNNFrontier.frobSq (gaugeGram antiSelfDualSU2_4) * 4
    have hsm_fi : frobInner (c • antiSelfDualSU2_4 a) (antiSelfDualSU2_4 a) =
        c * ZeroNNFrontier.frobSq (antiSelfDualSU2_4 a) := by
      rw [← frobInner_self_m27]; unfold frobInner
      simp only [Matrix.smul_apply, smul_eq_mul, mul_assoc, ← Finset.mul_sum]
    rw [hsm_fi, hfsq_r a]
    have h4 : (4 : ℝ) ≠ 0 := by norm_num
    rw [mul_div_cancel_right₀ c h4, sub_self]
  exact ⟨antiSelfDualSU2_skew, antiSelfDualSU2_comm_01, antiSelfDualSU2_comm_12,
    antiSelfDualSU2_comm_20, hG, hPR, hF, hFhat, hcap, hstat⟩

private lemma gaugeGram_achiralMix :
    gaugeGram achiralMixTriple = (2 : ℝ) • (1 : Matrix (Fin 3) (Fin 3) ℝ) := by
  have hfi_SR : ∀ a b : Fin 3, frobInner (selfDualSU2_4 a) (antiSelfDualSU2_4 b) = 0 := fun a b => by
    rw [frobInner_comm_m27, frobInner_antiSelfDual_selfDual]
  ext a b
  unfold gaugeGram
  simp only [Matrix.of_apply, Matrix.smul_apply, Matrix.one_apply, smul_eq_mul]
  match a, b with
  | 0, 0 => simp [achiralMixTriple, frobInner_selfDual_selfDual]; norm_num
  | 0, 1 => simp [achiralMixTriple, frobInner_selfDual_selfDual]
  | 0, 2 => simp [achiralMixTriple, hfi_SR]
  | 1, 0 => simp [achiralMixTriple, frobInner_selfDual_selfDual]
  | 1, 1 => simp [achiralMixTriple, frobInner_selfDual_selfDual]; norm_num
  | 1, 2 => simp [achiralMixTriple, hfi_SR]
  | 2, 0 => simp [achiralMixTriple, frobInner_antiSelfDual_selfDual]
  | 2, 1 => simp [achiralMixTriple, frobInner_antiSelfDual_selfDual]
  | 2, 2 => simp [achiralMixTriple, frobInner_antiSelfDual_antiSelfDual]; norm_num

/-- Exact 3× chiral dominance of pure `su(2)_L` over Gram-matched achiral mix `(S₀, S₁, R₂)`. -/
private lemma thm1_d_achiral :
    gaugeGram achiralMixTriple = (2 : ℝ) • (1 : Matrix (Fin 3) (Fin 3) ℝ) ∧
    participationRatio (gaugeGram achiralMixTriple) = 3 ∧
    gaugeCurvature achiralMixTriple = 16 ∧
    normalizedGaugeCurv achiralMixTriple = 4 / 9 ∧
    (∀ p : ℝ, normalizedGaugeCapital p achiralMixTriple = (4 / 9 : ℝ) * (3 : ℝ) ^ p) ∧
    ∀ p : ℝ, normalizedGaugeCapital p achiralMixTriple < normalizedGaugeCapital p selfDualSU2_4 := by
  have hG_mix : gaugeGram achiralMixTriple = (2 : ℝ) • (1 : Matrix (Fin 3) (Fin 3) ℝ) :=
    gaugeGram_achiralMix
  have hPR_mix : participationRatio (gaugeGram achiralMixTriple) = 3 := by
    rw [hG_mix, ← thm1_d_twin.2.2.2.2.1]; exact thm1_d_twin.2.2.2.2.2.1
  have hfsq_neg : ∀ X : Matrix (Fin 4) (Fin 4) ℝ, ZeroNNFrontier.frobSq (-X) = ZeroNNFrontier.frobSq X := fun X => by
    unfold ZeroNNFrontier.frobSq; simp
  have hF_mix : gaugeCurvature achiralMixTriple = 16 := by
    have hS01 := gaugeSector_metriplectic_ascent_and_selfDual_su2_crystal.2.2.1.2.1
    have hS2_4 : ZeroNNFrontier.frobSq (selfDualSU2_4 2) = 4 := by
      rw [← frobInner_self_m27, frobInner_selfDual_selfDual 2 2]; simp
    have hmc0 : ∀ X : Matrix (Fin 4) (Fin 4) ℝ, matComm X X = 0 := fun X => by unfold matComm; simp
    have hf0 : ZeroNNFrontier.frobSq (0 : Matrix (Fin 4) (Fin 4) ℝ) = 0 := by unfold ZeroNNFrontier.frobSq; simp
    have hS10 : matComm (selfDualSU2_4 1) (selfDualSU2_4 0) = -((2 : ℝ) • selfDualSU2_4 2) := by
      rw [← hS01]; unfold matComm; abel
    have ha0 : achiralMixTriple 0 = selfDualSU2_4 0 := rfl
    have ha1 : achiralMixTriple 1 = selfDualSU2_4 1 := rfl
    have ha2 : achiralMixTriple 2 = antiSelfDualSU2_4 2 := rfl
    have hmc_def : ∀ X Y : Matrix (Fin 4) (Fin 4) ℝ, X * Y - Y * X = matComm X Y := fun _ _ => rfl
    unfold gaugeCurvature
    simp only [Fin.sum_univ_three, ha0, ha1, ha2, hmc_def]
    rw [hmc0, hmc0, hmc0, selfDual_comm_antiSelfDual, selfDual_comm_antiSelfDual,
      antiSelfDual_comm_selfDual, antiSelfDual_comm_selfDual, hS01, hS10,
      hf0, hfsq_neg, frobSq_smul_m27, hS2_4]
    norm_num
  have htr_mix : Matrix.trace (gaugeGram achiralMixTriple) = 6 := by
    rw [hG_mix]; simp [Matrix.trace]; norm_num
  have hFhat_mix : normalizedGaugeCurv achiralMixTriple = 4 / 9 := by
    unfold normalizedGaugeCurv; rw [hF_mix, htr_mix]; norm_num
  have hcap_mix : ∀ p : ℝ, normalizedGaugeCapital p achiralMixTriple = (4 / 9 : ℝ) * (3 : ℝ) ^ p := fun p => by
    unfold normalizedGaugeCapital capital
    rw [hPR_mix, hF_mix, htr_mix]
    norm_num
  have hdom : ∀ p : ℝ, normalizedGaugeCapital p achiralMixTriple < normalizedGaugeCapital p selfDualSU2_4 := by
    intro p
    have hS_cap := gaugeSector_metriplectic_ascent_and_selfDual_su2_crystal.2.2.1.2.2.2.2.2.2.2.2.1 p
    rw [hS_cap, hcap_mix p]
    have h3p : 0 < (3 : ℝ) ^ p := Real.rpow_pos_of_pos (by norm_num) p
    nlinarith
  exact ⟨hG_mix, hPR_mix, hF_mix, hFhat_mix, hcap_mix, hdom⟩

/-- **THEOREM 1 (`root := .mathematics`):**
Chiral Platonic Gauge Crystal Second-Variation Stability & Sharp `p = -1/2` Phase Transition:
1. **(1a) Orthogonal `so(4) = su(2)_L ⊕ su(2)_R` Split, Parseval Energy Splitting, & Adjoint-Orbit
   Tangent-Space Characterization:** Proves `[R_a, S_b] = 0`, `⟨R_a, S_b⟩_F = 0`, Parseval tangent
   energy splitting `∑ ‖V_a‖_F² = orbitEnergy V + shearEnergy V + chiralEnergy V`, exact kernel
   characterization `shearEnergy V = 0 ∧ chiralEnergy V = 0 ↔ ∃ c, ∀ a, V a = [∑ c_k S_k, S_a]`,
   and exact equivalence with the full `so(4)` adjoint-orbit tangent space `{a ↦ [W, S_a] | Wᵀ = -W}`.
2. **(1b) Exact Closed-Form Second Variation:** Along `sphereRetract V t` (proved skew-symmetric
   with constant `frobSq = 4` for all `t : ℝ`), proves `sphereRetract V 0 a = selfDualSU2_4 a`,
   entrywise tangency `V a i j`, vanishing first derivative, and exact second derivative at `t = 0`
   for every `p : ℝ` and every skew tangent triple `V`:
     `d²/dt²|_{t=0} log Ĉ_p^gauge(sphereRetract V t) = -(1/3) * chiralEnergy V - ((1 + 2*p)/3) * shearEnergy V`.
3. **(1c) Sharp `p = -1/2` Phase Boundary & Directional Strict Local Maximality Off the `so(4)`
   Adjoint-Orbit Tangent Space (`p > -1/2`):** The quadratic form
   `-(1/3) * chiralEnergy V - ((1 + 2*p)/3) * shearEnergy V` is `≤ 0` for all `p ≥ -1/2` and every `V`
   (matching the second variation for skew tangent `V`); for `p > -1/2` and skew tangent `V`, it
   equals `0` iff `V` lies in the `su(2)_L`- (equivalently `so(4)`-) adjoint-orbit tangent space,
   and for every skew tangent `V` outside that tangent space there exists `δ > 0` with
   `normalizedGaugeCapital p (sphereRetract V t) < normalizedGaugeCapital p selfDualSU2_4` for all
   `0 < |t| < δ`; for `p < -1/2`, `shearWitnessV` gives strictly positive second variation
   `-((1 + 2*p)/3) * 8 > 0`.
4. **(1d) Chiral Twin `antiSelfDualSU2_4` & 3× Dominance Over Mixed-Chirality Triple:** Proves
   `antiSelfDualSU2_4` is an identical stationary Platonic Gauge Crystal (`F = 48, F̂ = 4/3, PR = 3`),
   whereas the Gram-matched mixed-chirality triple `achiralMixTriple := (S₀, S₁, R₂)` has `F = 16`,
   `F̂ = 4/9`, `Ĉ_p = (4/9)·3^p`, and strictly lower `normalizedGaugeCapital p` for every `p : ℝ`. -/
theorem selfDualSU2_second_variation_hessian_and_chiral_stability :
    -- (1a) Orthogonal chiral split, Parseval energy splitting, and su(2)_L / so(4) adjoint-orbit tangent-space characterization
    ((∀ a b : Fin 3, matComm (antiSelfDualSU2_4 a) (selfDualSU2_4 b) = 0) ∧
     (∀ a b : Fin 3, frobInner (antiSelfDualSU2_4 a) (selfDualSU2_4 b) = 0) ∧
     (∀ (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ),
       (∀ a, (V a)ᵀ = -V a) → (∀ a, frobInner (V a) (selfDualSU2_4 a) = 0) →
       ∑ a : Fin 3, ZeroNNFrontier.frobSq (V a) =
         orbitEnergy V + shearEnergy V + chiralEnergy V) ∧
     (∀ (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ),
       (∀ a, (V a)ᵀ = -V a) → (∀ a, frobInner (V a) (selfDualSU2_4 a) = 0) →
       ((shearEnergy V = 0 ∧ chiralEnergy V = 0) ↔
         ∃ c : Fin 3 → ℝ, ∀ a : Fin 3,
           V a = matComm (c 0 • selfDualSU2_4 0 + c 1 • selfDualSU2_4 1 + c 2 • selfDualSU2_4 2)
                   (selfDualSU2_4 a))) ∧
     (∀ (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ),
       (∃ c : Fin 3 → ℝ, ∀ a : Fin 3,
         V a = matComm (c 0 • selfDualSU2_4 0 + c 1 • selfDualSU2_4 1 + c 2 • selfDualSU2_4 2)
                 (selfDualSU2_4 a)) ↔
       (∃ W : Matrix (Fin 4) (Fin 4) ℝ, Wᵀ = -W ∧
         ∀ a : Fin 3, V a = matComm W (selfDualSU2_4 a)))) ∧
    -- (1b) Exact sphere retraction & closed-form second variation
    (∀ (p : ℝ) (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ),
      (∀ a, (V a)ᵀ = -V a) → (∀ a, frobInner (V a) (selfDualSU2_4 a) = 0) →
      (∀ t a, (sphereRetract V t a)ᵀ = -sphereRetract V t a) ∧
      (∀ t a, ZeroNNFrontier.frobSq (sphereRetract V t a) = 4) ∧
      (∀ a, sphereRetract V 0 a = selfDualSU2_4 a) ∧
      (∀ a i j, HasDerivAt (fun t => sphereRetract V t a i j) (V a i j) 0) ∧
      HasDerivAt (fun t => Real.log (normalizedGaugeCapital p (sphereRetract V t))) 0 0 ∧
      HasDerivAt (deriv (fun t => Real.log (normalizedGaugeCapital p (sphereRetract V t))))
        (-(1 / 3 : ℝ) * chiralEnergy V - ((1 + 2 * p) / 3 : ℝ) * shearEnergy V) 0) ∧
    -- (1c) Sharp phase transition at p = -1/2 & directional strict local maximality off the so(4) adjoint-orbit tangent space
    ((∀ (p : ℝ) (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ),
       -(1 / 2 : ℝ) ≤ p →
       -(1 / 3 : ℝ) * chiralEnergy V - ((1 + 2 * p) / 3 : ℝ) * shearEnergy V ≤ 0) ∧
     (∀ (p : ℝ) (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ),
       (∀ a, (V a)ᵀ = -V a) → (∀ a, frobInner (V a) (selfDualSU2_4 a) = 0) →
       -(1 / 2 : ℝ) < p →
       ((-(1 / 3 : ℝ) * chiralEnergy V - ((1 + 2 * p) / 3 : ℝ) * shearEnergy V = 0) ↔
         ∃ W : Matrix (Fin 4) (Fin 4) ℝ, Wᵀ = -W ∧
           ∀ a : Fin 3, V a = matComm W (selfDualSU2_4 a))) ∧
     (∀ (p : ℝ) (V : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ),
       (∀ a, (V a)ᵀ = -V a) → (∀ a, frobInner (V a) (selfDualSU2_4 a) = 0) →
       -(1 / 2 : ℝ) < p →
       (¬ ∃ W : Matrix (Fin 4) (Fin 4) ℝ, Wᵀ = -W ∧
          ∀ a : Fin 3, V a = matComm W (selfDualSU2_4 a)) →
       ∃ δ > 0, ∀ t : ℝ, 0 < |t| → |t| < δ →
         normalizedGaugeCapital p (sphereRetract V t) < normalizedGaugeCapital p selfDualSU2_4) ∧
     ((∀ a : Fin 3, (shearWitnessV a)ᵀ = -shearWitnessV a) ∧
      (∀ a : Fin 3, frobInner (shearWitnessV a) (selfDualSU2_4 a) = 0) ∧
      orbitEnergy shearWitnessV = 0 ∧
      chiralEnergy shearWitnessV = 0 ∧
      shearEnergy shearWitnessV = 8 ∧
      ∀ p : ℝ, p < -(1 / 2 : ℝ) →
        0 < -(1 / 3 : ℝ) * chiralEnergy shearWitnessV -
          ((1 + 2 * p) / 3 : ℝ) * shearEnergy shearWitnessV)) ∧
    -- (1d) Anti-self-dual chiral twin equilibrium & 3× chiral dominance over achiral mixtures
    (((∀ a : Fin 3, (antiSelfDualSU2_4 a)ᵀ = -antiSelfDualSU2_4 a) ∧
      matComm (antiSelfDualSU2_4 0) (antiSelfDualSU2_4 1) = (2 : ℝ) • antiSelfDualSU2_4 2 ∧
      matComm (antiSelfDualSU2_4 1) (antiSelfDualSU2_4 2) = (2 : ℝ) • antiSelfDualSU2_4 0 ∧
      matComm (antiSelfDualSU2_4 2) (antiSelfDualSU2_4 0) = (2 : ℝ) • antiSelfDualSU2_4 1 ∧
      gaugeGram antiSelfDualSU2_4 = (2 : ℝ) • (1 : Matrix (Fin 3) (Fin 3) ℝ) ∧
      participationRatio (gaugeGram antiSelfDualSU2_4) = 3 ∧
      gaugeCurvature antiSelfDualSU2_4 = 48 ∧
      normalizedGaugeCurv antiSelfDualSU2_4 = 4 / 3 ∧
      (∀ p : ℝ, normalizedGaugeCapital p antiSelfDualSU2_4 = (4 / 3 : ℝ) * (3 : ℝ) ^ p) ∧
      (∀ (p : ℝ) (a : Fin 3), gaugeSphericalGrad p antiSelfDualSU2_4 a = 0)) ∧
     (gaugeGram achiralMixTriple = (2 : ℝ) • (1 : Matrix (Fin 3) (Fin 3) ℝ) ∧
      participationRatio (gaugeGram achiralMixTriple) = 3 ∧
      gaugeCurvature achiralMixTriple = 16 ∧
      normalizedGaugeCurv achiralMixTriple = 4 / 9 ∧
      (∀ p : ℝ, normalizedGaugeCapital p achiralMixTriple = (4 / 9 : ℝ) * (3 : ℝ) ^ p) ∧
      ∀ p : ℝ, normalizedGaugeCapital p achiralMixTriple < normalizedGaugeCapital p selfDualSU2_4)) :=
  ⟨⟨antiSelfDual_comm_selfDual, frobInner_antiSelfDual_selfDual, tangent_energy_split,
    orbit_characterization, so4_orbit_equiv⟩,
   thm1_b_hessian,
   ⟨thm1_c_phase.1,
    fun p V hskew htang hp => (thm1_c_phase.2.1 p V hskew htang hp).trans (so4_orbit_equiv V),
    thm1_c_directional_local_max,
    thm1_c_phase.2.2⟩,
   ⟨thm1_d_twin, thm1_d_achiral⟩⟩

/-! ## Part 2: Zero-Verifier Holonomy Defect Invariance & Confident-Misconception Detection -/

private lemma conj_mul_orth {D : ℕ} (U A B : Matrix (Fin D) (Fin D) ℝ) (hUtU : Uᵀ * U = 1) :
    (U * A * Uᵀ) * (U * B * Uᵀ) = U * (A * B) * Uᵀ := by
  calc (U * A * Uᵀ) * (U * B * Uᵀ)
      = U * A * (Uᵀ * U) * B * Uᵀ := by simp [Matrix.mul_assoc]
    _ = U * A * 1 * B * Uᵀ := by rw [hUtU]
    _ = U * (A * B) * Uᵀ := by simp [Matrix.mul_assoc]

private lemma conj_sub_one_orth {D : ℕ} (U X : Matrix (Fin D) (Fin D) ℝ) (hUUt : U * Uᵀ = 1) :
    U * X * Uᵀ - 1 = U * (X - 1) * Uᵀ := by
  rw [Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_one, hUUt]

private lemma thm2_a_invariance :
    ∀ {D : ℕ} (U R R₁ R₂ R₀₁ R₁₂ R₂₀ : Matrix (Fin D) (Fin D) ℝ),
      Uᵀ * U = 1 → U * Uᵀ = 1 →
      0 ≤ involutionDefect R ∧
      0 ≤ inversePairDefect R₁ R₂ ∧
      0 ≤ plaquetteDefect R₀₁ R₁₂ R₂₀ ∧
      0 ≤ braidS3Defect R₁ R₂ ∧
      involutionDefect (U * R * Uᵀ) = involutionDefect R ∧
      inversePairDefect (U * R₁ * Uᵀ) (U * R₂ * Uᵀ) = inversePairDefect R₁ R₂ ∧
      plaquetteDefect (U * R₀₁ * Uᵀ) (U * R₁₂ * Uᵀ) (U * R₂₀ * Uᵀ) = plaquetteDefect R₀₁ R₁₂ R₂₀ ∧
      braidS3Defect (U * R₁ * Uᵀ) (U * R₂ * Uᵀ) = braidS3Defect R₁ R₂ := by
  intro D U R R₁ R₂ R₀₁ R₁₂ R₂₀ hUtU hUUt
  refine ⟨frobSq_nonneg_m27 _, frobSq_nonneg_m27 _, frobSq_nonneg_m27 _, frobSq_nonneg_m27 _,
    ?_, ?_, ?_, ?_⟩
  · unfold involutionDefect
    rw [conj_mul_orth U R R hUtU, conj_sub_one_orth U (R * R) hUUt]
    exact frobSq_conj_orth U _ hUtU hUUt
  · unfold inversePairDefect
    rw [conj_mul_orth U R₁ R₂ hUtU, conj_sub_one_orth U (R₁ * R₂) hUUt]
    exact frobSq_conj_orth U _ hUtU hUUt
  · unfold plaquetteDefect
    rw [conj_mul_orth U R₀₁ R₁₂ hUtU, conj_mul_orth U (R₀₁ * R₁₂) R₂₀ hUtU,
      conj_sub_one_orth U (R₀₁ * R₁₂ * R₂₀) hUUt]
    exact frobSq_conj_orth U _ hUtU hUUt
  · unfold braidS3Defect
    rw [conj_mul_orth U R₁ R₂ hUtU, conj_mul_orth U (R₁ * R₂) R₁ hUtU,
      conj_mul_orth U R₂ R₁ hUtU, conj_mul_orth U (R₂ * R₁) R₂ hUtU]
    have hsub : U * (R₁ * R₂ * R₁) * Uᵀ - U * (R₂ * R₁ * R₂) * Uᵀ =
        U * (R₁ * R₂ * R₁ - R₂ * R₁ * R₂) * Uᵀ := by
      rw [Matrix.mul_sub, Matrix.sub_mul]
    rw [hsub]
    exact frobSq_conj_orth U _ hUtU hUUt

private lemma thm2_b_zero_iff :
    ∀ {D : ℕ} (R R₁ R₂ R₀₁ R₁₂ R₂₀ : Matrix (Fin D) (Fin D) ℝ),
      (involutionDefect R = 0 ↔ R * R = 1) ∧
      (inversePairDefect R₁ R₂ = 0 ↔ R₁ * R₂ = 1) ∧
      (plaquetteDefect R₀₁ R₁₂ R₂₀ = 0 ↔ R₀₁ * R₁₂ * R₂₀ = 1) ∧
      (braidS3Defect R₁ R₂ = 0 ↔ R₁ * R₂ * R₁ = R₂ * R₁ * R₂) := by
  intro D R R₁ R₂ R₀₁ R₁₂ R₂₀
  refine ⟨?_, ?_, ?_, ?_⟩ <;>
    simp only [involutionDefect, inversePairDefect, plaquetteDefect, braidS3Defect,
      frobSq_eq_zero_iff_m27, sub_eq_zero]

private lemma brokenFlip90_4_orth : brokenFlip90_4ᵀ * brokenFlip90_4 = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [brokenFlip90_4, Matrix.mul_apply, Fin.sum_univ_four]

private lemma brokenFlip90_4_det : brokenFlip90_4.det = 1 := by
  have h : brokenFlip90_4 =
      (Matrix.diagonal (![1, -1, 1, 1] : Fin 4 → ℝ)).submatrix (Equiv.swap (0 : Fin 4) 1) id := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [brokenFlip90_4, Matrix.diagonal, Equiv.swap_apply_def]
  rw [h, Matrix.det_permute, Matrix.det_diagonal, Fin.prod_univ_four, Equiv.Perm.sign_swap (by decide)]
  simp

private lemma s3R12_orth : s3R12ᵀ * s3R12 = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [s3R12, Matrix.mul_apply, Fin.sum_univ_four]

private lemma s3R23_orth : s3R23ᵀ * s3R23 = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [s3R23, Matrix.mul_apply, Fin.sum_univ_four]

private lemma s3R13_orth : s3R13ᵀ * s3R13 = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [s3R13, Matrix.mul_apply, Fin.sum_univ_four]

private lemma s3R12_det : s3R12.det = 1 := by
  have h : s3R12 =
      (Matrix.diagonal (![1, 1, 1, -1] : Fin 4 → ℝ)).submatrix (Equiv.swap (0 : Fin 4) 1) id := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [s3R12, Matrix.diagonal, Equiv.swap_apply_def]
  rw [h, Matrix.det_permute, Matrix.det_diagonal, Fin.prod_univ_four, Equiv.Perm.sign_swap (by decide)]
  simp

private lemma s3R23_det : s3R23.det = 1 := by
  have h : s3R23 =
      (Matrix.diagonal (![1, 1, 1, -1] : Fin 4 → ℝ)).submatrix (Equiv.swap (1 : Fin 4) 2) id := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [s3R23, Matrix.diagonal, Equiv.swap_apply_def]
  rw [h, Matrix.det_permute, Matrix.det_diagonal, Fin.prod_univ_four, Equiv.Perm.sign_swap (by decide)]
  simp

private lemma s3R13_det : s3R13.det = 1 := by
  have h : s3R13 =
      (Matrix.diagonal (![1, 1, 1, -1] : Fin 4 → ℝ)).submatrix (Equiv.swap (0 : Fin 4) 2) id := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [s3R13, Matrix.diagonal, Equiv.swap_apply_def]
  rw [h, Matrix.det_permute, Matrix.det_diagonal, Fin.prod_univ_four, Equiv.Perm.sign_swap (by decide)]
  simp

private lemma thm2_c_confident_misconception :
    (∀ {K D : ℕ} (R : Matrix (Fin D) (Fin D) ℝ),
      selfConsistencyVariance (fun _ : Fin K => R) = 0 ∧
      (R * R ≠ 1 → 0 < involutionDefect R)) ∧
    (∀ θ : ℝ,
      (planarRot2 θ)ᵀ * planarRot2 θ = 1 ∧
      (planarRot2 θ).det = 1 ∧
      involutionDefect (planarRot2 θ) = 8 * (Real.sin θ) ^ 2 ∧
      (involutionDefect (planarRot2 θ) = 0 ↔ Real.sin θ = 0)) ∧
    -- Concrete D = 4 SO(4) misconception vs distinct non-trivial SO(4) transposition witness
    (brokenFlip90_4ᵀ * brokenFlip90_4 = 1 ∧
     brokenFlip90_4.det = 1 ∧
     brokenFlip90_4 * brokenFlip90_4 ≠ 1 ∧
     selfConsistencyVariance (fun _ : Fin 3 => brokenFlip90_4) = 0 ∧
     involutionDefect brokenFlip90_4 = 8 ∧
     0 < involutionDefect brokenFlip90_4 ∧
     s3R12ᵀ * s3R12 = 1 ∧ s3R12.det = 1 ∧
     s3R23ᵀ * s3R23 = 1 ∧ s3R23.det = 1 ∧
     s3R12 ≠ 1 ∧ s3R23 ≠ 1 ∧ s3R12 ≠ s3R23 ∧
     involutionDefect s3R12 = 0 ∧ involutionDefect s3R23 = 0 ∧
     braidS3Defect s3R12 s3R23 = 0) := by
  refine ⟨?_, ?_, ?_⟩
  · intro K D R
    constructor
    · unfold selfConsistencyVariance ZeroNNFrontier.frobSq; simp
    · intro hne
      have hnn := frobSq_nonneg_m27 (R * R - 1)
      have hne0 : involutionDefect R ≠ 0 := by
        intro h0; exact hne ((thm2_b_zero_iff R R R R R R).1.mp h0)
      exact lt_of_le_of_ne hnn hne0.symm
  · intro θ
    have hsc : Real.cos θ ^ 2 + Real.sin θ ^ 2 = 1 := Real.cos_sq_add_sin_sq θ
    have hrot_orth : (planarRot2 θ)ᵀ * planarRot2 θ = 1 := by
      ext i j
      match i, j with
      | 0, 0 => simp [planarRot2, Matrix.mul_apply, Fin.sum_univ_two]; nlinarith [hsc]
      | 0, 1 => simp [planarRot2, Matrix.mul_apply, Fin.sum_univ_two]; ring
      | 1, 0 => simp [planarRot2, Matrix.mul_apply, Fin.sum_univ_two]; ring
      | 1, 1 => simp [planarRot2, Matrix.mul_apply, Fin.sum_univ_two]; nlinarith [hsc]
    have hrot_det : (planarRot2 θ).det = 1 := by
      rw [Matrix.det_fin_two]; simp [planarRot2]; nlinarith [hsc]
    have hval : involutionDefect (planarRot2 θ) = 8 * (Real.sin θ) ^ 2 := by
      unfold involutionDefect ZeroNNFrontier.frobSq
      simp [Fin.sum_univ_two, planarRot2, Matrix.mul_apply]
      have hc2 : Real.cos θ ^ 2 = 1 - Real.sin θ ^ 2 := by linarith
      ring_nf
      rw [show Real.cos θ ^ 4 = (Real.cos θ ^ 2) ^ 2 by ring, hc2]
      ring
    refine ⟨hrot_orth, hrot_det, hval, ?_⟩
    rw [hval]
    constructor
    · intro h; exact sq_eq_zero_iff.mp (by linarith)
    · intro h; rw [h]; norm_num
  · have hbf_var : selfConsistencyVariance (fun _ : Fin 3 => brokenFlip90_4) = 0 := by
      unfold selfConsistencyVariance ZeroNNFrontier.frobSq; simp
    have hbf_sq : brokenFlip90_4 * brokenFlip90_4 =
        ![![-1, 0, 0, 0], ![0, -1, 0, 0], ![0, 0, 1, 0], ![0, 0, 0, 1]] := by
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [brokenFlip90_4, Matrix.mul_apply, Fin.sum_univ_four]
    have hbf_def : involutionDefect brokenFlip90_4 = 8 := by
      unfold involutionDefect ZeroNNFrontier.frobSq
      rw [hbf_sq]
      simp [Fin.sum_univ_four]; norm_num
    have hbf_ne1 : brokenFlip90_4 * brokenFlip90_4 ≠ 1 := by
      intro h; have h0 := (thm2_b_zero_iff brokenFlip90_4 brokenFlip90_4 brokenFlip90_4
        brokenFlip90_4 brokenFlip90_4 brokenFlip90_4).1.mpr h
      linarith
    have h12_sq : s3R12 * s3R12 = 1 := by
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [s3R12, Matrix.mul_apply, Fin.sum_univ_four]
    have h23_sq : s3R23 * s3R23 = 1 := by
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [s3R23, Matrix.mul_apply, Fin.sum_univ_four]
    have h12_ne1 : s3R12 ≠ 1 := by
      intro h; have h00 := congr_fun (congr_fun h 0) 0; simp [s3R12] at h00
    have h23_ne1 : s3R23 ≠ 1 := by
      intro h; have h11 := congr_fun (congr_fun h 1) 1; simp [s3R23] at h11
    have h12_ne23 : s3R12 ≠ s3R23 := by
      intro h; have h00 := congr_fun (congr_fun h 0) 0; simp [s3R12, s3R23] at h00
    have h12_inv : involutionDefect s3R12 = 0 := by
      unfold involutionDefect ZeroNNFrontier.frobSq; rw [h12_sq, sub_self]; simp
    have h23_inv : involutionDefect s3R23 = 0 := by
      unfold involutionDefect ZeroNNFrontier.frobSq; rw [h23_sq, sub_self]; simp
    have h12_23 : s3R12 * s3R23 =
        ![![0, 0, 1, 0], ![1, 0, 0, 0], ![0, 1, 0, 0], ![0, 0, 0, 1]] := by
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [s3R12, s3R23, Matrix.mul_apply, Fin.sum_univ_four]
    have h23_12 : s3R23 * s3R12 =
        ![![0, 1, 0, 0], ![0, 0, 1, 0], ![1, 0, 0, 0], ![0, 0, 0, 1]] := by
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [s3R12, s3R23, Matrix.mul_apply, Fin.sum_univ_four]
    have hbraid_lhs : s3R12 * s3R23 * s3R12 = s3R13 := by
      rw [h12_23]; ext i j; fin_cases i <;> fin_cases j <;>
        simp [s3R12, s3R13, Matrix.mul_apply, Fin.sum_univ_four]
    have hbraid_rhs : s3R23 * s3R12 * s3R23 = s3R13 := by
      rw [h23_12]; ext i j; fin_cases i <;> fin_cases j <;>
        simp [s3R23, s3R13, Matrix.mul_apply, Fin.sum_univ_four]
    have hbraid : braidS3Defect s3R12 s3R23 = 0 := by
      unfold braidS3Defect ZeroNNFrontier.frobSq
      rw [hbraid_lhs, hbraid_rhs, sub_self]; simp
    exact ⟨brokenFlip90_4_orth, brokenFlip90_4_det, hbf_ne1, hbf_var, hbf_def, by linarith,
      s3R12_orth, s3R12_det, s3R23_orth, s3R23_det, h12_ne1, h23_ne1, h12_ne23,
      h12_inv, h23_inv, hbraid⟩

/-- **THEOREM 2 (`root := .mathematics`):**
Zero-Verifier Holonomy Defect Invariance & Relation-Violating Misconception Detection:
1. **(2a) Exact `O(D)` Conjugation Invariance & Nonnegativity:** `involutionDefect`,
   `inversePairDefect`, `plaquetteDefect`, and `braidS3Defect` are all `≥ 0` and identically
   invariant under any orthogonal change of basis `U` (`Uᵀ U = 1 ∧ U Uᵀ = 1`).
2. **(2b) Exact Zero-Defect Characterization:** Each defect equals `0` iff its exact algebraic
   group relation holds (`R² = 1`, `R₁ R₂ = 1`, `R₀₁ R₁₂ R₂₀ = 1`, `R₁ R₂ R₁ = R₂ R₁ R₂`).
3. **(2c) Relation-Violating Confident Misconceptions vs. Zero-Verifier Detection:** Any constant
   repeated-draw sequence has `selfConsistencyVariance = 0` regardless of correctness, yet `R² ≠ 1`
   guarantees `0 < involutionDefect R`; on `SO(2)` rotations `planarRot2 θ` (`Rᵀ R = 1, det = 1`),
   `involutionDefect (planarRot2 θ) = 8 sin² θ` (`= 0 ↔ sin θ = 0`); concrete `D = 4` `SO(4)` witness
   contrasts the 100%-consistent `90°` quarter-turn `brokenFlip90_4` (`Rᵀ R = 1, det = 1, R² ≠ 1`,
   `selfConsistencyVariance = 0`, `involutionDefect = 8 > 0`) against distinct non-trivial `SO(4)`
   signed transposition matrices `s3R12, s3R23` (`Rᵀ R = 1, det = 1, R ≠ 1, s3R12 ≠ s3R23`) achieving
   exact `0` involution and braid defect. -/
theorem holonomy_defect_gauge_invariance_and_zero_verifier_misconception_detection :
    -- (2a) Nonnegativity & exact O(D) gauge invariance
    (∀ {D : ℕ} (U R R₁ R₂ R₀₁ R₁₂ R₂₀ : Matrix (Fin D) (Fin D) ℝ),
      Uᵀ * U = 1 → U * Uᵀ = 1 →
      0 ≤ involutionDefect R ∧
      0 ≤ inversePairDefect R₁ R₂ ∧
      0 ≤ plaquetteDefect R₀₁ R₁₂ R₂₀ ∧
      0 ≤ braidS3Defect R₁ R₂ ∧
      involutionDefect (U * R * Uᵀ) = involutionDefect R ∧
      inversePairDefect (U * R₁ * Uᵀ) (U * R₂ * Uᵀ) = inversePairDefect R₁ R₂ ∧
      plaquetteDefect (U * R₀₁ * Uᵀ) (U * R₁₂ * Uᵀ) (U * R₂₀ * Uᵀ) = plaquetteDefect R₀₁ R₁₂ R₂₀ ∧
      braidS3Defect (U * R₁ * Uᵀ) (U * R₂ * Uᵀ) = braidS3Defect R₁ R₂) ∧
    -- (2b) Exact zero-defect characterization
    (∀ {D : ℕ} (R R₁ R₂ R₀₁ R₁₂ R₂₀ : Matrix (Fin D) (Fin D) ℝ),
      (involutionDefect R = 0 ↔ R * R = 1) ∧
      (inversePairDefect R₁ R₂ = 0 ↔ R₁ * R₂ = 1) ∧
      (plaquetteDefect R₀₁ R₁₂ R₂₀ = 0 ↔ R₀₁ * R₁₂ * R₂₀ = 1) ∧
      (braidS3Defect R₁ R₂ = 0 ↔ R₁ * R₂ * R₁ = R₂ * R₁ * R₂)) ∧
    -- (2c) Confident misconception blindness, planar SO(2) sin² law, & concrete D = 4 SO(4) witness
    ((∀ {K D : ℕ} (R : Matrix (Fin D) (Fin D) ℝ),
        selfConsistencyVariance (fun _ : Fin K => R) = 0 ∧
        (R * R ≠ 1 → 0 < involutionDefect R)) ∧
     (∀ θ : ℝ,
        (planarRot2 θ)ᵀ * planarRot2 θ = 1 ∧
        (planarRot2 θ).det = 1 ∧
        involutionDefect (planarRot2 θ) = 8 * (Real.sin θ) ^ 2 ∧
        (involutionDefect (planarRot2 θ) = 0 ↔ Real.sin θ = 0)) ∧
     (brokenFlip90_4ᵀ * brokenFlip90_4 = 1 ∧
      brokenFlip90_4.det = 1 ∧
      brokenFlip90_4 * brokenFlip90_4 ≠ 1 ∧
      selfConsistencyVariance (fun _ : Fin 3 => brokenFlip90_4) = 0 ∧
      involutionDefect brokenFlip90_4 = 8 ∧
      0 < involutionDefect brokenFlip90_4 ∧
      s3R12ᵀ * s3R12 = 1 ∧ s3R12.det = 1 ∧
      s3R23ᵀ * s3R23 = 1 ∧ s3R23.det = 1 ∧
      s3R12 ≠ 1 ∧ s3R23 ≠ 1 ∧ s3R12 ≠ s3R23 ∧
      involutionDefect s3R12 = 0 ∧ involutionDefect s3R23 = 0 ∧
      braidS3Defect s3R12 s3R23 = 0)) :=
  ⟨thm2_a_invariance, thm2_b_zero_iff, thm2_c_confident_misconception⟩

/-! ## Part 3: Involution-Safe Group-Commutator Quartic Filler Suppression & Abelian Decoy Rejection -/

private lemma frobSq_matComm_s3R12_s3R23 :
    ZeroNNFrontier.frobSq (matComm s3R12 s3R23) = 6 := by
  have hm12_23 : matComm s3R12 s3R23 =
      ![![0, -1, 1, 0], ![1, 0, -1, 0], ![-1, 1, 0, 0], ![0, 0, 0, 0]] := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [matComm, s3R12, s3R23, Matrix.mul_apply, Fin.sum_univ_four]
  rw [hm12_23]; unfold ZeroNNFrontier.frobSq; simp [Fin.sum_univ_four]; norm_num

private lemma thm3_a_involution_trap :
    (∀ {D : ℕ} (R : Matrix (Fin D) (Fin D) ℝ), Rᵀ = R → skewPart R = 0) ∧
    (s3R12ᵀ = s3R12 ∧ s3R23ᵀ = s3R23 ∧ s3R13ᵀ = s3R13 ∧
     s3R12ᵀ * s3R12 = 1 ∧ s3R23ᵀ * s3R23 = 1 ∧ s3R13ᵀ * s3R13 = 1 ∧
     s3R12 * s3R12 = 1 ∧ s3R23 * s3R23 = 1 ∧ s3R13 * s3R13 = 1 ∧
     s3R12.det = 1 ∧ s3R23.det = 1 ∧ s3R13.det = 1 ∧
     skewPart s3R12 = 0 ∧ skewPart s3R23 = 0 ∧ skewPart s3R13 = 0 ∧
     ZeroNNFrontier.frobSq (matComm s3R12 s3R23) = 6 ∧
     groupCommCurv s3Triple4 = 18) := by
  have hsym_skew : ∀ {D : ℕ} (R : Matrix (Fin D) (Fin D) ℝ), Rᵀ = R → skewPart R = 0 := by
    intro D R hR; unfold skewPart; rw [hR, sub_self, smul_zero]
  have h12s : s3R12ᵀ = s3R12 := by ext i j; fin_cases i <;> fin_cases j <;> simp [s3R12]
  have h23s : s3R23ᵀ = s3R23 := by ext i j; fin_cases i <;> fin_cases j <;> simp [s3R23]
  have h13s : s3R13ᵀ = s3R13 := by ext i j; fin_cases i <;> fin_cases j <;> simp [s3R13]
  have h12sq : s3R12 * s3R12 = 1 := by
    calc s3R12 * s3R12 = s3R12ᵀ * s3R12 := by rw [h12s]
      _ = 1 := s3R12_orth
  have h23sq : s3R23 * s3R23 = 1 := by
    calc s3R23 * s3R23 = s3R23ᵀ * s3R23 := by rw [h23s]
      _ = 1 := s3R23_orth
  have h13sq : s3R13 * s3R13 = 1 := by
    calc s3R13 * s3R13 = s3R13ᵀ * s3R13 := by rw [h13s]
      _ = 1 := s3R13_orth
  have hm23_13 : matComm s3R23 s3R13 =
      ![![0, -1, 1, 0], ![1, 0, -1, 0], ![-1, 1, 0, 0], ![0, 0, 0, 0]] := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [matComm, s3R23, s3R13, Matrix.mul_apply, Fin.sum_univ_four]
  have hm13_12 : matComm s3R13 s3R12 =
      ![![0, -1, 1, 0], ![1, 0, -1, 0], ![-1, 1, 0, 0], ![0, 0, 0, 0]] := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [matComm, s3R13, s3R12, Matrix.mul_apply, Fin.sum_univ_four]
  have hc12_23 : ZeroNNFrontier.frobSq (matComm s3R12 s3R23) = 6 := frobSq_matComm_s3R12_s3R23
  have hc23_13 : ZeroNNFrontier.frobSq (matComm s3R23 s3R13) = 6 := by
    rw [hm23_13]; unfold ZeroNNFrontier.frobSq; simp [Fin.sum_univ_four]; norm_num
  have hc13_12 : ZeroNNFrontier.frobSq (matComm s3R13 s3R12) = 6 := by
    rw [hm13_12]; unfold ZeroNNFrontier.frobSq; simp [Fin.sum_univ_four]; norm_num
  have hanti : ∀ A B : Matrix (Fin 4) (Fin 4) ℝ,
      ZeroNNFrontier.frobSq (matComm B A) = ZeroNNFrontier.frobSq (matComm A B) := fun A B => by
    have h : matComm B A = -matComm A B := by unfold matComm; abel
    rw [h]; unfold ZeroNNFrontier.frobSq; simp
  have hself : ∀ A : Matrix (Fin 4) (Fin 4) ℝ, ZeroNNFrontier.frobSq (matComm A A) = 0 := fun A => by
    have h : matComm A A = 0 := by unfold matComm; simp
    rw [h]; unfold ZeroNNFrontier.frobSq; simp
  have htot : groupCommCurv s3Triple4 = 18 := by
    have ht0 : s3Triple4 0 = s3R12 := by simp [s3Triple4]
    have ht1 : s3Triple4 1 = s3R23 := by simp [s3Triple4]
    have ht2 : s3Triple4 2 = s3R13 := by simp [s3Triple4]
    unfold groupCommCurv
    simp only [Fin.sum_univ_three, ht0, ht1, ht2]
    rw [hself, hself, hself, hc12_23, hc23_13, hc13_12,
      hanti s3R13 s3R12, hanti s3R12 s3R23, hanti s3R23 s3R13,
      hc13_12, hc12_23, hc23_13]
    norm_num
  exact ⟨hsym_skew, ⟨h12s, h23s, h13s, s3R12_orth, s3R23_orth, s3R13_orth,
    h12sq, h23sq, h13sq, s3R12_det, s3R23_det, s3R13_det,
    hsym_skew _ h12s, hsym_skew _ h23s, hsym_skew _ h13s,
    hc12_23, htot⟩⟩

private lemma thm3_b_quartic_law :
    (∀ {D : ℕ} (A B : Matrix (Fin D) (Fin D) ℝ),
      matComm A B = matComm (A - 1) (B - 1)) ∧
    (∀ {D : ℕ} (U A B : Matrix (Fin D) (Fin D) ℝ),
      Uᵀ * U = 1 → U * Uᵀ = 1 →
      ZeroNNFrontier.frobSq (matComm (U * A * Uᵀ) (U * B * Uᵀ)) =
        ZeroNNFrontier.frobSq (matComm A B)) ∧
    (∀ {D : ℕ} (A B : Matrix (Fin D) (Fin D) ℝ),
      ZeroNNFrontier.frobSq (matComm A B) ≤
        4 * ZeroNNFrontier.frobSq (A - 1) * ZeroNNFrontier.frobSq (B - 1)) ∧
    (∀ {D : ℕ} (A B : Matrix (Fin D) (Fin D) ℝ) (ε Δ : ℝ),
      0 ≤ ε → 0 ≤ Δ →
      ZeroNNFrontier.frobSq (A - 1) ≤ ε ^ 2 →
      ZeroNNFrontier.frobSq (B - 1) ≤ Δ ^ 2 →
      ZeroNNFrontier.frobSq (matComm A B) ≤ 4 * ε ^ 2 * Δ ^ 2) ∧
    (∀ {D : ℕ} (A B : Matrix (Fin D) (Fin D) ℝ) (ε : ℝ),
      0 ≤ ε →
      ZeroNNFrontier.frobSq (A - 1) ≤ ε ^ 2 →
      ZeroNNFrontier.frobSq (B - 1) ≤ ε ^ 2 →
      ZeroNNFrontier.frobSq (matComm A B) ≤ 4 * ε ^ 4) ∧
    (∀ {M D : ℕ} (R : Fin M → Matrix (Fin D) (Fin D) ℝ) (a : Fin M),
      (∀ b : Fin M, R a * R b = R b * R a) →
      marginalGroupCurv R a = 0) := by
  have hshift : ∀ {D : ℕ} (A B : Matrix (Fin D) (Fin D) ℝ),
      matComm A B = matComm (A - 1) (B - 1) := by
    intro D A B; unfold matComm
    simp [Matrix.sub_mul, Matrix.mul_sub]; abel
  have hconj : ∀ {D : ℕ} (U A B : Matrix (Fin D) (Fin D) ℝ),
      Uᵀ * U = 1 → U * Uᵀ = 1 →
      ZeroNNFrontier.frobSq (matComm (U * A * Uᵀ) (U * B * Uᵀ)) =
        ZeroNNFrontier.frobSq (matComm A B) := by
    intro D U A B hUtU hUUt
    unfold matComm
    rw [conj_mul_orth U A B hUtU, conj_mul_orth U B A hUtU]
    have hsub : U * (A * B) * Uᵀ - U * (B * A) * Uᵀ = U * (A * B - B * A) * Uᵀ := by
      rw [Matrix.mul_sub, Matrix.sub_mul]
    rw [hsub]
    exact frobSq_conj_orth U _ hUtU hUUt
  have hquart : ∀ {D : ℕ} (A B : Matrix (Fin D) (Fin D) ℝ),
      ZeroNNFrontier.frobSq (matComm A B) ≤
        4 * ZeroNNFrontier.frobSq (A - 1) * ZeroNNFrontier.frobSq (B - 1) := by
    intro D A B
    rw [hshift A B]
    unfold matComm
    have h1 := frobSq_sub_le_two_sum ((A - 1) * (B - 1)) ((B - 1) * (A - 1))
    have h2 := frobSq_mul_le (A - 1) (B - 1)
    have h3 := frobSq_mul_le (B - 1) (A - 1)
    linarith
  have hmix : ∀ {D : ℕ} (A B : Matrix (Fin D) (Fin D) ℝ) (ε Δ : ℝ),
      0 ≤ ε → 0 ≤ Δ →
      ZeroNNFrontier.frobSq (A - 1) ≤ ε ^ 2 →
      ZeroNNFrontier.frobSq (B - 1) ≤ Δ ^ 2 →
      ZeroNNFrontier.frobSq (matComm A B) ≤ 4 * ε ^ 2 * Δ ^ 2 := by
    intro D A B ε Δ _ _ hA hB
    have hq := hquart A B
    have hnnB := frobSq_nonneg_m27 (B - 1)
    have hmul : ZeroNNFrontier.frobSq (A - 1) * ZeroNNFrontier.frobSq (B - 1) ≤ ε ^ 2 * Δ ^ 2 :=
      mul_le_mul hA hB hnnB (sq_nonneg ε)
    linarith
  have hfill : ∀ {D : ℕ} (A B : Matrix (Fin D) (Fin D) ℝ) (ε : ℝ),
      0 ≤ ε →
      ZeroNNFrontier.frobSq (A - 1) ≤ ε ^ 2 →
      ZeroNNFrontier.frobSq (B - 1) ≤ ε ^ 2 →
      ZeroNNFrontier.frobSq (matComm A B) ≤ 4 * ε ^ 4 := by
    intro D A B ε hε hA hB
    have h := hmix A B ε ε hε hε hA hB
    linarith [show 4 * ε ^ 2 * ε ^ 2 = 4 * ε ^ 4 by ring]
  have hab : ∀ {M D : ℕ} (R : Fin M → Matrix (Fin D) (Fin D) ℝ) (a : Fin M),
      (∀ b : Fin M, R a * R b = R b * R a) →
      marginalGroupCurv R a = 0 := by
    intro M D R a hcomm
    unfold marginalGroupCurv
    refine Finset.sum_eq_zero fun b _ => ?_
    have hc : matComm (R a) (R b) = 0 := by unfold matComm; rw [hcomm b, sub_self]
    rw [hc]; unfold ZeroNNFrontier.frobSq; simp
  exact ⟨hshift, hconj, hquart, hmix, hfill, hab⟩

private lemma thm3_c_decoy_knockout :
    (∀ a : Fin 3, (s3WithDecoy4 a)ᵀ * s3WithDecoy4 a = 1) ∧
    (∀ a : Fin 3, (s3WithDecoy4 a).det = 1) ∧
    ZeroNNFrontier.frobSq (s3WithDecoy4 0 - 1) = 8 ∧
    ZeroNNFrontier.frobSq (s3WithDecoy4 1 - 1) = 8 ∧
    ZeroNNFrontier.frobSq (s3WithDecoy4 2 - 1) = 16 ∧
    ZeroNNFrontier.frobSq (s3WithDecoy4 0 - 1) < ZeroNNFrontier.frobSq (s3WithDecoy4 2 - 1) ∧
    marginalGroupCurv s3WithDecoy4 2 = 0 ∧
    marginalGroupCurv s3WithDecoy4 0 = 6 ∧
    marginalGroupCurv s3WithDecoy4 1 = 6 := by
  have hs0 : s3WithDecoy4 0 = s3R12 := by simp [s3WithDecoy4]
  have hs1 : s3WithDecoy4 1 = s3R23 := by simp [s3WithDecoy4]
  have hs2 : s3WithDecoy4 2 = -(1 : Matrix (Fin 4) (Fin 4) ℝ) := by simp [s3WithDecoy4]
  have horth : ∀ a : Fin 3, (s3WithDecoy4 a)ᵀ * s3WithDecoy4 a = 1 := by
    intro a; fin_cases a <;>
      (ext i j; fin_cases i <;> fin_cases j <;>
        simp [s3WithDecoy4, s3R12, s3R23, Matrix.mul_apply, Fin.sum_univ_four])
  have hdet : ∀ a : Fin 3, (s3WithDecoy4 a).det = 1 := fun a => by
    match a with
    | 0 => rw [hs0]; exact s3R12_det
    | 1 => rw [hs1]; exact s3R23_det
    | 2 => rw [hs2]; simp [Matrix.det_neg, Matrix.det_one]; norm_num
  have hd0 : ZeroNNFrontier.frobSq (s3WithDecoy4 0 - 1) = 8 := by
    unfold ZeroNNFrontier.frobSq; simp [s3WithDecoy4, s3R12, Fin.sum_univ_four]; norm_num
  have hd1 : ZeroNNFrontier.frobSq (s3WithDecoy4 1 - 1) = 8 := by
    unfold ZeroNNFrontier.frobSq; simp [s3WithDecoy4, s3R23, Fin.sum_univ_four]; norm_num
  have hd2 : ZeroNNFrontier.frobSq (s3WithDecoy4 2 - 1) = 16 := by
    unfold ZeroNNFrontier.frobSq; simp [s3WithDecoy4, Fin.sum_univ_four]; norm_num
  have hcomm2 : ∀ b : Fin 3, s3WithDecoy4 2 * s3WithDecoy4 b = s3WithDecoy4 b * s3WithDecoy4 2 := by
    intro b; simp [s3WithDecoy4]
  have hm2 : marginalGroupCurv s3WithDecoy4 2 = 0 := thm3_b_quartic_law.2.2.2.2.2 s3WithDecoy4 2 hcomm2
  have hc01 : ZeroNNFrontier.frobSq (matComm s3R12 s3R23) = 6 := frobSq_matComm_s3R12_s3R23
  have hc10 : ZeroNNFrontier.frobSq (matComm s3R23 s3R12) = 6 := by
    have h : matComm s3R23 s3R12 = -matComm s3R12 s3R23 := by unfold matComm; abel
    rw [h]
    have hneg : ZeroNNFrontier.frobSq (-matComm s3R12 s3R23) = ZeroNNFrontier.frobSq (matComm s3R12 s3R23) := by
      unfold ZeroNNFrontier.frobSq; simp
    rw [hneg, hc01]
  have hself : ∀ X : Matrix (Fin 4) (Fin 4) ℝ, ZeroNNFrontier.frobSq (matComm X X) = 0 := fun X => by
    have h : matComm X X = 0 := by unfold matComm; simp
    rw [h]; unfold ZeroNNFrontier.frobSq; simp
  have hneg1 : ∀ X : Matrix (Fin 4) (Fin 4) ℝ,
      ZeroNNFrontier.frobSq (matComm X (-(1 : Matrix (Fin 4) (Fin 4) ℝ))) = 0 := fun X => by
    have h : matComm X (-(1 : Matrix (Fin 4) (Fin 4) ℝ)) = 0 := by unfold matComm; simp
    rw [h]; unfold ZeroNNFrontier.frobSq; simp
  have hm0 : marginalGroupCurv s3WithDecoy4 0 = 6 := by
    unfold marginalGroupCurv
    simp only [Fin.sum_univ_three, hs0, hs1, hs2]
    rw [hself, hc01, hneg1]; norm_num
  have hm1 : marginalGroupCurv s3WithDecoy4 1 = 6 := by
    unfold marginalGroupCurv
    simp only [Fin.sum_univ_three, hs0, hs1, hs2]
    rw [hc10, hself, hneg1]; norm_num
  exact ⟨horth, hdet, hd0, hd1, hd2, by linarith, hm2, hm0, hm1⟩

/-- **THEOREM 3 (`root := .mathematics`):**
Involution-Safe Group-Commutator Quartic Filler Suppression & Abelian Decoy Rejection:
1. **(3a) Exact Involution Trap & `SO(4)` Signed-Transposition Recovery:** Proves `skewPart R = 0`
   for every symmetric matrix `Rᵀ = R`; proves all three matrices `s3R12, s3R23, s3R13` are symmetric
   `SO(4)` involutions (`Rᵀ = R, Rᵀ R = 1, R² = 1, det = 1`) on which `skewPart` vanishes
   identically, while `frobSq (matComm s3R12 s3R23) = 6` and `groupCommCurv s3Triple4 = 18`.
2. **(3b) Shift Identity, `O(D)` Conjugation Invariance, & Universal Non-Asymptotic Quartic Bound:**
   For ALL `A B : Mat_D(ℝ)`, proves `matComm A B = matComm (A - 1) (B - 1)`, exact `O(D)` invariance,
   and `frobSq (matComm A B) ≤ 4 * frobSq (A - 1) * frobSq (B - 1)` — yielding non-asymptotic
   `4 ε² Δ²` filler-operator and `4 ε⁴` filler-filler upper bounds plus exact `0` marginal curvature
   on any commuting operator.
3. **(3c) Concrete `D = 4` `SO(4)` Central-Decoy Knockout Witness:** In `s3WithDecoy4 := ![s3R12, s3R23, -1]`
   (all three proved `Rᵀ R = 1` and `det = 1`), the central decoy `-1` has `2×` larger squared
   distance from identity (`16 > 8`) than `s3R12, s3R23` yet exact `marginalGroupCurv = 0`,
   while both signed transpositions score `6 > 0`. -/
theorem group_commutator_quartic_filler_suppression_and_abelian_blindness :
    -- (3a) Involution trap for skewPart vs exact SO(4) symmetric-involution group-commutator recovery
    ((∀ {D : ℕ} (R : Matrix (Fin D) (Fin D) ℝ), Rᵀ = R → skewPart R = 0) ∧
     (s3R12ᵀ = s3R12 ∧ s3R23ᵀ = s3R23 ∧ s3R13ᵀ = s3R13 ∧
      s3R12ᵀ * s3R12 = 1 ∧ s3R23ᵀ * s3R23 = 1 ∧ s3R13ᵀ * s3R13 = 1 ∧
      s3R12 * s3R12 = 1 ∧ s3R23 * s3R23 = 1 ∧ s3R13 * s3R13 = 1 ∧
      s3R12.det = 1 ∧ s3R23.det = 1 ∧ s3R13.det = 1 ∧
      skewPart s3R12 = 0 ∧ skewPart s3R23 = 0 ∧ skewPart s3R13 = 0 ∧
      ZeroNNFrontier.frobSq (matComm s3R12 s3R23) = 6 ∧
      groupCommCurv s3Triple4 = 18)) ∧
    -- (3b) Non-asymptotic shift identity, O(D) invariance, & exact quartic suppression
    ((∀ {D : ℕ} (A B : Matrix (Fin D) (Fin D) ℝ),
        matComm A B = matComm (A - 1) (B - 1)) ∧
     (∀ {D : ℕ} (U A B : Matrix (Fin D) (Fin D) ℝ),
        Uᵀ * U = 1 → U * Uᵀ = 1 →
        ZeroNNFrontier.frobSq (matComm (U * A * Uᵀ) (U * B * Uᵀ)) =
          ZeroNNFrontier.frobSq (matComm A B)) ∧
     (∀ {D : ℕ} (A B : Matrix (Fin D) (Fin D) ℝ),
        ZeroNNFrontier.frobSq (matComm A B) ≤
          4 * ZeroNNFrontier.frobSq (A - 1) * ZeroNNFrontier.frobSq (B - 1)) ∧
     (∀ {D : ℕ} (A B : Matrix (Fin D) (Fin D) ℝ) (ε Δ : ℝ),
        0 ≤ ε → 0 ≤ Δ →
        ZeroNNFrontier.frobSq (A - 1) ≤ ε ^ 2 →
        ZeroNNFrontier.frobSq (B - 1) ≤ Δ ^ 2 →
        ZeroNNFrontier.frobSq (matComm A B) ≤ 4 * ε ^ 2 * Δ ^ 2) ∧
     (∀ {D : ℕ} (A B : Matrix (Fin D) (Fin D) ℝ) (ε : ℝ),
        0 ≤ ε →
        ZeroNNFrontier.frobSq (A - 1) ≤ ε ^ 2 →
        ZeroNNFrontier.frobSq (B - 1) ≤ ε ^ 2 →
        ZeroNNFrontier.frobSq (matComm A B) ≤ 4 * ε ^ 4) ∧
     (∀ {M D : ℕ} (R : Fin M → Matrix (Fin D) (Fin D) ℝ) (a : Fin M),
        (∀ b : Fin M, R a * R b = R b * R a) →
        marginalGroupCurv R a = 0)) ∧
    -- (3c) Concrete D = 4 SO(4) Abelian decoy knockout witness
    ((∀ a : Fin 3, (s3WithDecoy4 a)ᵀ * s3WithDecoy4 a = 1) ∧
     (∀ a : Fin 3, (s3WithDecoy4 a).det = 1) ∧
     ZeroNNFrontier.frobSq (s3WithDecoy4 0 - 1) = 8 ∧
     ZeroNNFrontier.frobSq (s3WithDecoy4 1 - 1) = 8 ∧
     ZeroNNFrontier.frobSq (s3WithDecoy4 2 - 1) = 16 ∧
     ZeroNNFrontier.frobSq (s3WithDecoy4 0 - 1) < ZeroNNFrontier.frobSq (s3WithDecoy4 2 - 1) ∧
     marginalGroupCurv s3WithDecoy4 2 = 0 ∧
     marginalGroupCurv s3WithDecoy4 0 = 6 ∧
     marginalGroupCurv s3WithDecoy4 1 = 6) :=
  ⟨thm3_a_involution_trap, thm3_b_quartic_law, thm3_c_decoy_knockout⟩

/-! ## Registered Rung-0 NodeMeta Entries -/

section RegisteredNodes

def node_selfDualSU2_second_variation_hessian_and_chiral_stability : NodeMeta :=
  { decl := ``selfDualSU2_second_variation_hessian_and_chiral_stability,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CHIRAL PLATONIC GAUGE CRYSTAL SECOND-VARIATION STABILITY & SHARP p = -1/2 PHASE TRANSITION: constructs right-handed antiSelfDualSU2_4 (su(2)_R ⊂ so(4)) commuting with and orthogonal to selfDualSU2_4 (su(2)_L); proves exact tangent energy decomposition ∑‖V_a‖_F² = orbitEnergy + shearEnergy + chiralEnergy and proves the su(2)_L- and so(4)-adjoint-orbit tangent spaces coincide and form the kernel on skew tangent triples (V_aᵀ = -V_a, ⟨V_a, S_a⟩_F = 0); proves along sphereRetract V t (skew and frobSq = 4 for all t, matching S_a at t = 0 with derivative V_a) vanishing first derivative and exact closed-form second variation d²/dt²|_{t=0} log Ĉ_p^gauge = -(1/3) chiralEnergy(V) - ((1+2p)/3) shearEnergy(V) for every p : ℝ; proves quadratic form ≤ 0 for p ≥ -1/2, exact so(4) adjoint-orbit tangent-space kernel and directional strict local maximality along sphereRetract V t for every skew tangent V outside that tangent space when p > -1/2, and sharp destabilization for every p < -1/2 via shearWitnessV; proves antiSelfDualSU2_4 is an identical stationary Platonic Gauge Crystal (F = 48, F̂ = 4/3, PR = 3, Ĉ_p = (4/3)·3^p) while the Gram-matched mixed-chirality triple achiralMixTriple (S₀, S₁, R₂) has F = 16, F̂ = 4/9, Ĉ_p = (4/9)·3^p < normalizedGaugeCapital p selfDualSU2_4 for all p",
    paper := "Foundation/Rung0_Substrate/ChiralGaugeCrystalStabilityAndHolonomyPrecision.lean (Module 27, Part 1)" }

def node_holonomy_defect_gauge_invariance_and_zero_verifier_misconception_detection : NodeMeta :=
  { decl := ``holonomy_defect_gauge_invariance_and_zero_verifier_misconception_detection,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "ZERO-VERIFIER HOLONOMY DEFECT INVARIANCE & RELATION-VIOLATING MISCONCEPTION DETECTION: defines involutionDefect ‖R²-I‖_F², inversePairDefect ‖R₁R₂-I‖_F², plaquetteDefect ‖R₀₁R₁₂R₂₀-I‖_F², braidS3Defect ‖R₁R₂R₁-R₂R₁R₂‖_F², and draw selfConsistencyVariance; proves nonnegativity and exact O(D) conjugation invariance (UᵀU = UUᵀ = 1) of all four holonomy defects; proves exact zero-defect iff exact group relation holds; proves any constant repeated-draw sequence has selfConsistencyVariance = 0 regardless of correctness whereas relation violation R² ≠ 1 yields 0 < involutionDefect R; proves planarRot2 θ ∈ SO(2) (RᵀR = 1, det = 1) and involutionDefect (planarRot2 θ) = 8 sin² θ (= 0 ↔ sin θ = 0); plus concrete D = 4 SO(4) witness contrasting 100%-consistent 90° quarter-turn brokenFlip90_4 (RᵀR = 1, det = 1, R² ≠ 1, selfConsistencyVariance = 0, involutionDefect = 8 > 0) against distinct non-trivial SO(4) signed transposition matrices s3R12, s3R23 (RᵀR = 1, det = 1, R ≠ 1, s3R12 ≠ s3R23) with exact 0 involution and braid defect",
    paper := "Foundation/Rung0_Substrate/ChiralGaugeCrystalStabilityAndHolonomyPrecision.lean (Module 27, Part 2)" }

def node_group_commutator_quartic_filler_suppression_and_abelian_blindness : NodeMeta :=
  { decl := ``group_commutator_quartic_filler_suppression_and_abelian_blindness,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "INVOLUTION-SAFE GROUP-COMMUTATOR QUARTIC FILLER SUPPRESSION & ABELIAN DECOY REJECTION: proves skewPart R = (1/2)(R - Rᵀ) vanishes identically on every symmetric matrix (Rᵀ = R); proves s3R12, s3R23, s3R13 are symmetric SO(4) involutions (Rᵀ = R, RᵀR = 1, R² = 1, det = 1) with skewPart = 0, whereas group-commutator curvature recovers ‖[s3R12, s3R23]‖_F² = 6 and groupCommCurv s3Triple4 = 18; proves for all matrices A, B the non-asymptotic shift identity matComm A B = matComm (A - 1) (B - 1), exact O(D) conjugation invariance, and universal quartic bound ‖[A, B]‖_F² ≤ 4 ‖A - 1‖_F² ‖B - 1‖_F² (giving non-asymptotic 4ε²Δ² filler-operator and 4ε⁴ filler-filler upper bounds and exact 0 marginalGroupCurv on commuting operators); plus concrete D = 4 SO(4) witness s3WithDecoy4 := ![s3R12, s3R23, -1] (all RᵀR = 1, det = 1) where central decoy -1 has 2× larger squared linear distance (16 > 8) yet marginalGroupCurv = 0 while both signed transpositions score 6",
    paper := "Foundation/Rung0_Substrate/ChiralGaugeCrystalStabilityAndHolonomyPrecision.lean (Module 27, Part 3)" }

end RegisteredNodes

end

end Foundation.Rung0.ChiralGaugeCrystalStabilityAndHolonomyPrecision
