/-
Rung 0 (substrate) — GAUGE-SECTOR COMMUTATOR SPHERICAL-GRADIENT ASCENT, PLATONIC SU(2)_L
GAUGE CRYSTAL, & UNIFIED SPACE ⊕ GAUGE SPHERICAL-GRADIENT INTELLIGENCE FLUX LAW (Module 26).

Extends Module 25 (`GaugeCoherenceCapitalAndMetriplecticDynamics`) along spherical log-gradient
ascent flows (`0 ≤ η`): while Module 25 proved spatial spherical log-gradient ascent
(`I_S = dC_p^S/dt ≥ 0`, Theorem 1d), conditional unified product-rule legality
(`0 ≤ dC/dt ↔ CapitalLegalAt`, Theorem 6e-i), and the exact zero-flux skew-transport boundary
(`I = 0`, Theorem 6e-ii), Module 26 proves **exact spherical log-gradient ascent (`I = dC/dt ≥ 0`
for `0 ≤ η`, strictly `> 0` off stationary points for `0 < η`) with exact zero-leakage cancellation
of shared skew-symmetric transport `A ∈ so(D)`** directly in BOTH:
  - the pure non-Abelian Gauge Sector on positive-radius Frobenius spheres in `so(D)^M`
    (`normalizedGaugeCapital`, satisfying `UniversalCoherence.CapitalLegalAt` along this flow for
    all `0 ≤ η`), and
  - the unified coupled Space ⊕ Gauge product manifold `(S^(D-1))^N × (positive-radius Frobenius spheres in so(D)^M)`
    (for `coupledSectorSumCapital`, and directly for `unifiedCoherenceCapital` where it also
    satisfies `UniversalCoherence.CapitalLegalAt` along this flow for all `0 ≤ η`),
with a SINGLE shared skew-symmetric transport generator `A ∈ so(D)` (`Aᵀ = -A`) canceling
identically from all `O(D)`-invariant observables (via skew-adjointness for spatial/Gram terms
and the matrix Jacobi identity for commutator curvature).

Imports: `Capital`, `UniversalCoherenceProduction`, `MotherSpine`, `SpineSU2`,
`ZeroNNFrontierTheorems`, `SpectralLoheNystromDuality`, `CoherenceCapitalPlatonicLohe`, and
`GaugeCoherenceCapitalAndMetriplecticDynamics` (Module 25).

WHAT IS PROVEN (2 registered headline theorems with `NodeMeta` declarations; 0 `sorry`, standard
Lean axioms `[propext, Classical.choice, Quot.sound]` only):

1. **Gauge-Sector Commutator Spherical-Gradient Ascent & Platonic `su(2)_L ⊂ so(4)` Crystal
   (`gaugeSector_metriplectic_ascent_and_selfDual_su2_crystal`, `root := .mathematics`):**
   - **(1a) Lie-Algebra Closure & Frobenius-Sphere Tangency:** Defines the analytical commutator
     curvature gradient `gaugeCurvGrad Ω a := 2 • ∑ b, [Ω b, [Ω a, Ω b]]` (valid on skew-symmetric
     `Ω ∈ so(D)^M`), the gauge-Gram Frobenius gradient `gaugeFrobSqGrad Ω a := 2 • ∑ b, G_{ab} • Ω b`,
     and the per-generator Frobenius-sphere spherical log-gradient `gaugeSphericalGrad p Ω a`. Proves
     that for EVERY skew-symmetric family `∀ a, (Ω a)ᵀ = -(Ω a)` with `∀ a, 0 < frobSq (Ω a)`,
     `gaugeSphericalGrad p Ω a` is **skew-symmetric** (`∈ so(D)`) and **Frobenius-orthogonal**
     to `Ω a` (`frobInner (G a) (Ω a) = 0`).
   - **(1b) Exact Gauge-Sector Gradient+Transport Split, Direct Gauge Intelligence Flux (`I_G ≥ 0`),
     & `CapitalLegalAt` (for `0 ≤ η`):** Along any differentiable curve `Ω : ℝ → Fin M → Mat_D(ℝ)`
     with `0 < M`, `(Ω t a)ᵀ = -(Ω t a)`, `0 < frobSq (Ω t a)`, `0 < gaugeCurvature (Ω t)`,
     `Aᵀ = -A`, and `Ω̇_a(t) = η • gaugeSphericalGrad p (Ω t) a + [A, Ω_a(t)]`:
     proves exact Frobenius norm & trace conservation (`d‖Ω_a‖_F²/dt = d(tr G_G)/dt = 0`), exact
     zero-leakage Gram derivatives (`A` cancels identically), exact log-capital rate
     `d/dt log Ĉ_p^gauge = η * ∑ a, frobSq (G a)`, strict positivity `0 < Ĉ_p^gauge(Ω t)`, exact
     direct **Gauge Intelligence Flux** `dĈ_p^gauge/dt = η * Ĉ_p^gauge(Ω t) * ∑ a, frobSq (G a)`
     (`≥ 0` for `0 ≤ η`; for `0 < η`, strictly `> 0` iff `∃ a, G a ≠ 0`), and
     `UniversalCoherence.CapitalLegalAt` along this flow for all `0 ≤ η` (which packages the same
     nonnegative product-rule production rate).
   - **(1c) Platonic Gauge Crystal Equilibrium (`selfDualSU2_4 ⊂ so(4)`):** Constructs the exact
     integer `su(2)` triple `S₁ = E₀₁ + E₂₃`, `S₂ = E₀₂ - E₁₃`, `S₃ = E₀₃ + E₁₂` (the self-dual
     `su(2)_L` subalgebra by inspection; Hodge duality is not formalized) in `so(4)` and proves:
     skew-symmetry, exact `su(2)` Lie brackets `[S₁, S₂] = 2 S₃`, `[S₂, S₃] = 2 S₁`,
     `[S₃, S₁] = 2 S₂`, `gaugeGram = 2 • 1`, `PR = 3`, `gaugeCurvature = 48`,
     `normalizedGaugeCurv = 4 / 3`, `normalizedGaugeCapital p = (4 / 3) * 3 ^ p`, AND exact
     stationary equilibrium `∀ (p : ℝ) (a : Fin 3), gaugeSphericalGrad p selfDualSU2_4 a = 0`!
   - **(1d) Concrete Non-Abelian Strict-Ascent Witness (`M = 2, D = 4, A ≠ 0`):** On the skewed
     non-Abelian `so(3)` pair `gaugeAscentWitness0 := ![E₀₁, E₀₁ + E₁₂]` with nontrivial skew
     transport `A = skewPlane 4 0 2 ≠ 0` (`[A, Ω₀] ≠ 0`), proves `gaugeSphericalGrad 1 _ 0 ≠ 0`
     (`(2, 1)` entry `= -9 / 7`), exports the direct `HasDerivAt` for `normalizedGaugeCapital 1`,
     strictly positive Gauge Intelligence Flux `0 < dĈ_1^gauge/dt`, and `UniversalCoherence.CapitalLegalAt`
     along the first-order linear tangent curve `gaugeAscentCurve` at `t = 0`.

2. **Unified Space ⊕ Gauge Spherical-Gradient Dynamical Ascent & Intelligence Flux Law
   (`unified_space_gauge_metriplectic_ascent_and_capital_legality`, `root := .rooted` via
   `(2c)`'s re-exported untwisted `lam = 0` unit-quaternion bridge to `MotherSpine.su2TwistedEnergy`
   & `SpineSU2.su2Energy`):**
   - **(2a) Coupled Sector-Sum Dynamical Ascent (`coupledSectorSumCapital p γ`):** Along simultaneous
     Space + Gauge spherical log-gradient flows with shared skew transport `Aᵀ = -A` (`Kᵀ = K`,
     `0 < N`, `0 < M`, unit sphere `z t`, `0 < alignmentObservable K (z t)`, skew positive-norm
     `Ω t`, `0 < gaugeCurvature (Ω t)`), `ż_i = η_S • g_i^space + A z_i`,
     `Ω̇_a = η_G • G_a^gauge + [A, Ω_a]`, proves exact zero leakage of `A` and exact sector-sum
     flux `d(Ĉ_p^S + γ Ĉ_p^G)/dt = η_S * Ĉ_p^S * ∑ ‖g_i^S‖² + γ * η_G * Ĉ_p^G * ∑ ‖G_a^G‖_F² ≥ 0`
     (for `0 ≤ η_S, η_G, γ`; strictly `> 0` for `0 < η_S, η_G, γ` iff either sector is off its
     spherical stationary point).
   - **(2b) Direct Unified Density-Matrix Dynamical Ascent (`unifiedCoherenceCapital p lam`):**
     Defines the unified spherical log-gradients `unifiedSpaceGrad p lam K z Ω i` and
     `unifiedGaugeGrad p lam K z Ω a` on `(S^(D-1))^N × (positive-radius Frobenius spheres in so(D)^M)`,
     and along the single unified equation `ż_i = η • g_i^uni + A z_i`,
     `Ω̇_a = η • G_a^uni + [A, Ω_a]` (under `Kᵀ = K`, `Aᵀ = -A`, `0 < N`, `0 < M`, unit sphere `z t`,
     skew positive-norm `Ω t`, `0 < unifiedInteraction`) proves:
     - skew-symmetry closure of `unifiedGaugeGrad` and exact sphere norm conservation (`d‖z_i‖²/dt = 0`, `d‖Ω_a‖_F²/dt = 0`),
     - exact shared-`A` zero-leakage cancellation,
     - exact log-rate `d/dt log Ĉ_p(lam) = η * (∑ ‖g_i^uni‖² + ∑ ‖G_a^uni‖_F²)`,
     - strict positivity `0 < Ĉ_p(lam)` and direct **Unified Intelligence Flux**
       `dĈ_p(lam)/dt = η * Ĉ_p(lam) * (∑ ‖g_i^uni‖² + ∑ ‖G_a^uni‖_F²) ≥ 0`
       (`0 ≤ η`; for `0 < η`, strictly `> 0` iff `(∃ i, g_i^uni ≠ 0) ∨ (∃ a, G_a^uni ≠ 0)`),
     - and `UniversalCoherence.CapitalLegalAt` along this spherical gradient-ascent flow for all `0 ≤ η`
       (which packages the same nonnegative product-rule production rate).
   - **(2c) Exact `lam = 0` & `lam = 1` Gradient Reductions + `MotherSpine` / `SpineSU2` Rooting:**
     At `lam = 0` (when `Matrix.trace (gramMatrix z) ≠ 0`), `unifiedSpaceGrad` equals
     `capSphericalGrad`, `unifiedGaugeGrad = 0`, and on unit quaternions (`0 < N`),
     `unifiedCoherenceCapital p 0 (Kr K) (quatCoords ∘ q) Ω` equals
     `(1 / N) * su2TwistedCoherenceCapital p K 1 q = (1 / N) * capital (-(1/2) * SpineSU2.su2Energy K ...) (PR^p)`
     (re-exporting Module 25 Theorem 6a's untwisted slice bridge); at `lam = 1` (when
     `Matrix.trace (gaugeGram Ω) ≠ 0`), `unifiedSpaceGrad = 0` and `unifiedGaugeGrad` equals
     `gaugeSphericalGrad`.
   - **(2d) Concrete Coupled `D = 4` Non-Vacuity Strict-Ascent Witness (`A = skewPlane 4 0 2 ≠ 0`):**
     Instantiates BOTH `(2a)` and `(2b)` at `N = 2, M = 2, D = 4, lam = 1/2, p = γ = η = 1` with a
     single shared generator `A = skewPlane 4 0 2` acting nontrivially on BOTH sectors
     (`A *ᵥ z₀ ≠ 0` AND `[A, Ω₀] ≠ 0`), exporting curve ODE `HasDerivAt` premises, direct
     `HasDerivAt` for `coupledSectorSumCapital` and `unifiedCoherenceCapital` along first-order
     linear tangent curves at `t = 0`, strictly positive `I_sum > 0` and `I_uni > 0`, and
     `UniversalCoherence.CapitalLegalAt`!

HARD BOUNDARY (do not round up):
- **Chosen spherical log-gradient flow (matching Module 25's boundary):** In `(1b)`, `(2a)`, and `(2b)`,
  the dissipative vector fields (`capSphericalGrad`, `gaugeSphericalGrad`, `unifiedSpaceGrad`,
  `unifiedGaugeGrad`) are **by construction the Riemannian spherical log-gradients of the respective
  coherence capitals**, NOT the spine's autonomous Kuramoto / Stuart–Landau / Lohe dynamics. Thus
  nonnegativity `dĈ/dt ≥ 0` (and its equivalent product-rule packaging `UniversalCoherence.CapitalLegalAt`)
  holds specifically along this chosen gradient-ascent flow for `0 ≤ η`, NOT for arbitrary dynamics.
  The nontrivial proved content is (i) exact closed-form gradient verification + Lie-algebra skew
  closure and sphere tangency, and (ii) exact zero-leakage cancellation of arbitrary skew-symmetric
  transport `A` (`Aᵀ = -A`) via skew-adjointness and the matrix Jacobi identity. ("Metriplectic"
  refers informally to this gradient-plus-skew-transport split; only one of the two classical
  metriplectic degeneracy conditions is formalized.)
- All continuous-time statements are pointwise `HasDerivAt` / `deriv` identities along supplied
  differentiable curves `(z, Ω)` at time `t` (and concrete witnesses `(1d)` and `(2d)` use
  first-order linear tangent curves at `t = 0`); global ODE existence/uniqueness, LaSalle
  invariance, and global convergence from arbitrary initial conditions are NOT proved here.
- `selfDualSU2_4` in `(1c)` is proved to be an exact stationary point (`gaugeSphericalGrad = 0`)
  for all `p : ℝ`, not a global maximizer over all of `so(4)^3` (second-variation / Hessian
  negativity is not proved here, and Hodge self-duality is not formalized in Lean).
- In `(2b)`, `unifiedCoherenceCapital p lam` requires `0 < unifiedInteraction lam K (z t) (Ω t)`
  (informally satisfied when `lam ∈ [0, 1]` with `0 < alignmentObservable` and `0 < gaugeCurvature`,
  not separately proved here), while `directSumDensity` is a unit-trace `PosSemidef` density matrix
  specifically on `lam ∈ [0, 1]` (proved in Module 25 Theorem 6c).
- In `(2c)`'s algebraic gradient reductions at `lam = 0` and `lam = 1`, zero-denominator degenerate
  inputs (such as `alignmentObservable K z = 0`, `gaugeCurvature Ω = 0`, or zero Gram Frobenius
  norm) rely on Lean's `0 / 0 = 0` division convention; on the active nondegenerate locus of `(2b)`
  all denominators are strictly positive.
- Theorem 2's `root := .rooted` enters strictly through `(2c)`'s re-exported untwisted `lam = 0`
  unit-quaternion bridge to `MotherSpine.su2TwistedEnergy` and `SpineSU2.su2Energy` (where `Ω`
  drops out), whereas `Capital`, `UniversalCoherence`, and `(2a)`/`(2b)`/`(2d)` are
  finite-dimensional matrix mathematics.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Capital
import Foundation.Rung0_Substrate.UniversalCoherenceProduction
import Foundation.Rung0_Substrate.MotherSpine
import Foundation.Rung0_Substrate.SpineSU2
import Foundation.Rung0_Substrate.ZeroNNFrontierTheorems
import Foundation.Rung0_Substrate.SpectralLoheNystromDuality
import Foundation.Rung0_Substrate.CoherenceCapitalPlatonicLohe
import Foundation.Rung0_Substrate.GaugeCoherenceCapitalAndMetriplecticDynamics

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.UnifiedGaugeMetriplecticAscent

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.Spine
open Foundation.Rung0.SpineSU2
open Foundation.Rung0.MotherSpine
open Foundation.Rung0.ZeroNNFrontier
open Foundation.Rung0.SpectralLoheNystrom
open Foundation.Rung0.CoherenceCapitalLohe
open Foundation.Rung0.GaugeCoherenceCapitalAndMetriplecticDynamics
open Finset Matrix
open scoped BigOperators Quaternion

noncomputable section

/-! ## Core Definitions -/

section CoreDefinitions

/-- Matrix commutator `[A, B] := A * B - B * A`. -/
def matComm {D : ℕ} (A B : Matrix (Fin D) (Fin D) ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  A * B - B * A

/-- Analytical commutator curvature gradient at generator `a` for skew-symmetric families
  `Ω ∈ so(D)^M` (`(Ω b)ᵀ = -(Ω b)`): `∇_{Ω_a} F(Ω) = 2 • ∑ b, [Ω_b, [Ω_a, Ω_b]]`.
  (For general non-skew matrices, the Euclidean gradient has `Ω_bᵀ` in the outer commutator.) -/
def gaugeCurvGrad {M D : ℕ} (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ) (a : Fin M) :
    Matrix (Fin D) (Fin D) ℝ :=
  (2 : ℝ) • ∑ b : Fin M, matComm (Ω b) (matComm (Ω a) (Ω b))

/-- Analytical Gauge-Gram Frobenius-squared gradient at generator `a`:
  `∇_{Ω_a} ‖G_gauge(Ω)‖_F² = 2 • ∑ b, G_gauge(Ω)_{ab} • Ω_b`. -/
def gaugeFrobSqGrad {M D : ℕ} (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ) (a : Fin M) :
    Matrix (Fin D) (Fin D) ℝ :=
  (2 : ℝ) • ∑ b : Fin M, gaugeGram Ω a b • Ω b

/-- Frobenius-sphere tangent projection of matrix `V` onto `X^⊥`:
  `V - (⟨V, X⟩_F / ‖X‖_F²) • X`. -/
def matTangProj {D : ℕ} (X V : Matrix (Fin D) (Fin D) ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  V - (frobInner V X / ZeroNNFrontier.frobSq X) • X

/-- Spherical Gauge-Sector Coherence Capital log-gradient at generator `a` on `(S_{so(D)})^M`:
  `G_a^gauge := matTangProj (Ω a) ((1 / F(Ω)) • gaugeCurvGrad Ω a - (p / ‖G_G‖_F²) • gaugeFrobSqGrad Ω a)`. -/
def gaugeSphericalGrad {M D : ℕ} (p : ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ) (a : Fin M) :
    Matrix (Fin D) (Fin D) ℝ :=
  matTangProj (Ω a)
    ((1 / gaugeCurvature Ω) • gaugeCurvGrad Ω a -
     (p / ZeroNNFrontier.frobSq (gaugeGram Ω)) • gaugeFrobSqGrad Ω a)

/-- Unified Space ⊕ Gauge spherical log-gradient in the Spatial sector at site `i`:
  `g_i^uni := tangProj (z i) ((2(1-lam) / (tr G_S · Î_tot)) • (∑_j K_{ij} z_j)
                             - (4p(1-lam)² / ((tr G_S)² · D_tot)) • (∑_j (G_S)_{ij} z_j))`. -/
def unifiedSpaceGrad {N M D : ℕ} (p lam : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
    (z : Fin N → Fin D → ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ) (i : Fin N) : Fin D → ℝ :=
  let G_S := gramMatrix z
  let trS := Matrix.trace G_S
  let I_tot := unifiedInteraction lam K z Ω
  let D_tot := ZeroNNFrontier.frobSq (directSumDensity lam G_S (gaugeGram Ω))
  tangProj (z i) (fun k =>
    (2 * (1 - lam) / (trS * I_tot)) * (∑ j : Fin N, K i j * z j k) -
    (4 * p * (1 - lam) ^ 2 / (trS ^ 2 * D_tot)) * (∑ j : Fin N, G_S i j * z j k))

/-- Unified Space ⊕ Gauge spherical log-gradient in the Gauge sector at generator `a`:
  `G_a^uni := matTangProj (Ω a) ((lam / ((tr G_G)² · Î_tot)) • gaugeCurvGrad Ω a
                                - (p · lam² / ((tr G_G)² · D_tot)) • gaugeFrobSqGrad Ω a)`. -/
def unifiedGaugeGrad {N M D : ℕ} (p lam : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
    (z : Fin N → Fin D → ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ) (a : Fin M) :
    Matrix (Fin D) (Fin D) ℝ :=
  let G_G := gaugeGram Ω
  let trG := Matrix.trace G_G
  let I_tot := unifiedInteraction lam K z Ω
  let D_tot := ZeroNNFrontier.frobSq (directSumDensity lam (gramMatrix z) G_G)
  matTangProj (Ω a)
    ((lam / (trG ^ 2 * I_tot)) • gaugeCurvGrad Ω a -
     (p * lam ^ 2 / (trG ^ 2 * D_tot)) • gaugeFrobSqGrad Ω a)

/-- Exact integer self-dual `su(2)_L ⊂ so(4)` Platonic Gauge Crystal:
  `S₁ = E₀₁ + E₂₃`, `S₂ = E₀₂ - E₁₃`, `S₃ = E₀₃ + E₁₂`. -/
def selfDualSU2_4 : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ :=
  ![![![0, -1, 0, 0], ![1, 0, 0, 0], ![0, 0, 0, -1], ![0, 0, 1, 0]],
    ![![0, 0, -1, 0], ![0, 0, 0, 1], ![1, 0, 0, 0], ![0, -1, 0, 0]],
    ![![0, 0, 0, -1], ![0, 0, -1, 0], ![0, 1, 0, 0], ![1, 0, 0, 0]]]

/-- Skewed non-Abelian `so(3) ⊂ so(4)` witness pair `![E₀₁, E₀₁ + E₁₂]` with `F = 2 > 0`
and nonzero off-diagonal `gaugeGram 0 1 = 1` giving strict Gauge-Sector ascent. -/
def gaugeAscentWitness0 : Fin 2 → Matrix (Fin 4) (Fin 4) ℝ :=
  ![![![0, -1, 0, 0], ![1, 0, 0, 0], ![0, 0, 0, 0], ![0, 0, 0, 0]],
    ![![0, -1, 0, 0], ![1, 0, -1, 0], ![0, 1, 0, 0], ![0, 0, 0, 0]]]

/-- Concrete 4D unit-sphere spatial initial state embedding `thm1WitnessZ0` into `ℝ⁴`. -/
def unifiedWitnessZ0 : Fin 2 → Fin 4 → ℝ :=
  ![![1, 0, 0, 0], ![3 / 5, 4 / 5, 0, 0]]

/-- Concrete 2-site symmetric coupling `![![0, 1], ![1, 0]]` (`I_φ = 6/5 > 0` on `unifiedWitnessZ0`). -/
def unifiedWitnessK : Matrix (Fin 2) (Fin 2) ℝ :=
  ![![0, 1], ![1, 0]]

/-- Concrete linear tangent curve for Theorem 1(d) Gauge-Sector strict ascent with `A = skewPlane 4 0 2`. -/
def gaugeAscentCurve (s : ℝ) (a : Fin 2) : Matrix (Fin 4) (Fin 4) ℝ :=
  gaugeAscentWitness0 a +
    s • (gaugeSphericalGrad 1 gaugeAscentWitness0 a +
      matComm (skewPlane 4 0 2) (gaugeAscentWitness0 a))

/-- Concrete linear tangent spatial curve for Theorem 2(d) Coupled Sector-Sum strict ascent with `A = skewPlane 4 0 2`. -/
def sumWitnessZCurve (s : ℝ) (i : Fin 2) (k : Fin 4) : ℝ :=
  unifiedWitnessZ0 i k +
    s * (capSphericalGrad 1 unifiedWitnessK unifiedWitnessZ0 i k +
      (skewPlane 4 0 2 *ᵥ unifiedWitnessZ0 i) k)

/-- Concrete linear tangent spatial curve for Theorem 2(d) Unified Density-Matrix strict ascent (`lam = 1/2`, `A = skewPlane 4 0 2`). -/
def uniWitnessZCurve (s : ℝ) (i : Fin 2) (k : Fin 4) : ℝ :=
  unifiedWitnessZ0 i k +
    s * (unifiedSpaceGrad 1 (1 / 2 : ℝ) unifiedWitnessK unifiedWitnessZ0 gaugeAscentWitness0 i k +
      (skewPlane 4 0 2 *ᵥ unifiedWitnessZ0 i) k)

/-- Concrete linear tangent gauge curve for Theorem 2(d) Unified Density-Matrix strict ascent (`lam = 1/2`, `A = skewPlane 4 0 2`). -/
def uniWitnessΩCurve (s : ℝ) (a : Fin 2) : Matrix (Fin 4) (Fin 4) ℝ :=
  gaugeAscentWitness0 a +
    s • (unifiedGaugeGrad 1 (1 / 2 : ℝ) unifiedWitnessK unifiedWitnessZ0 gaugeAscentWitness0 a +
      matComm (skewPlane 4 0 2) (gaugeAscentWitness0 a))

end CoreDefinitions

/-! ## Algebraic & Calculus Helpers -/

private lemma frobInner_self_eq_frobSq {D : ℕ} (X : Matrix (Fin D) (Fin D) ℝ) :
    frobInner X X = ZeroNNFrontier.frobSq X := by
  unfold frobInner ZeroNNFrontier.frobSq
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => (sq _).symm

private lemma frobInner_symm {D : ℕ} (X Y : Matrix (Fin D) (Fin D) ℝ) :
    frobInner X Y = frobInner Y X := by
  unfold frobInner
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => mul_comm _ _

private lemma frobInner_add_left {D : ℕ} (X Y Z : Matrix (Fin D) (Fin D) ℝ) :
    frobInner (X + Y) Z = frobInner X Z + frobInner Y Z := by
  unfold frobInner
  simp only [Matrix.add_apply, add_mul, Finset.sum_add_distrib]

private lemma frobInner_sub_left {D : ℕ} (X Y Z : Matrix (Fin D) (Fin D) ℝ) :
    frobInner (X - Y) Z = frobInner X Z - frobInner Y Z := by
  unfold frobInner
  simp only [Matrix.sub_apply, sub_mul, Finset.sum_sub_distrib]

private lemma frobInner_smul_left {D : ℕ} (c : ℝ) (X Y : Matrix (Fin D) (Fin D) ℝ) :
    frobInner (c • X) Y = c * frobInner X Y := by
  unfold frobInner
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => by simp only [Matrix.smul_apply, smul_eq_mul]; ring

private lemma frobInner_sum_left {ι : Type*} {D : ℕ} (s : Finset ι)
    (f : ι → Matrix (Fin D) (Fin D) ℝ) (Y : Matrix (Fin D) (Fin D) ℝ) :
    frobInner (∑ x ∈ s, f x) Y = ∑ x ∈ s, frobInner (f x) Y := by
  unfold frobInner
  simp only [Matrix.sum_apply, Finset.sum_mul]
  calc
    ∑ i : Fin D, ∑ j : Fin D, ∑ x ∈ s, f x i j * Y i j
        = ∑ i : Fin D, ∑ x ∈ s, ∑ j : Fin D, f x i j * Y i j :=
            Finset.sum_congr rfl fun i _ => Finset.sum_comm
    _ = ∑ x ∈ s, ∑ i : Fin D, ∑ j : Fin D, f x i j * Y i j := Finset.sum_comm

private lemma frobInner_sum_right {ι : Type*} {D : ℕ} (s : Finset ι)
    (X : Matrix (Fin D) (Fin D) ℝ) (f : ι → Matrix (Fin D) (Fin D) ℝ) :
    frobInner X (∑ x ∈ s, f x) = ∑ x ∈ s, frobInner X (f x) := by
  rw [frobInner_symm, frobInner_sum_left]
  refine Finset.sum_congr rfl fun x _ => frobInner_symm _ _

private lemma frobSq_nonneg' {D : ℕ} (X : Matrix (Fin D) (Fin D) ℝ) :
    0 ≤ ZeroNNFrontier.frobSq X := by
  unfold ZeroNNFrontier.frobSq
  exact Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => sq_nonneg _

private lemma frobSq_pos_iff {D : ℕ} (X : Matrix (Fin D) (Fin D) ℝ) :
    0 < ZeroNNFrontier.frobSq X ↔ X ≠ 0 := by
  constructor
  · intro hpos h0
    subst h0
    unfold ZeroNNFrontier.frobSq at hpos
    simp at hpos
  · intro hne
    have hij : ∃ i j : Fin D, X i j ≠ 0 := by
      by_contra hall
      push Not at hall
      exact hne (Matrix.ext fun i j => hall i j)
    rcases hij with ⟨i₀, j₀, h0⟩
    unfold ZeroNNFrontier.frobSq
    have h1 : (X i₀ j₀) ^ 2 ≤ ∑ j : Fin D, (X i₀ j) ^ 2 :=
      Finset.single_le_sum (f := fun j => (X i₀ j) ^ 2) (fun j _ => sq_nonneg _) (Finset.mem_univ j₀)
    have h2 : ∑ j : Fin D, (X i₀ j) ^ 2 ≤ ∑ i : Fin D, ∑ j : Fin D, (X i j) ^ 2 :=
      Finset.single_le_sum (f := fun i => ∑ j : Fin D, (X i j) ^ 2)
        (fun i _ => Finset.sum_nonneg fun j _ => sq_nonneg _) (Finset.mem_univ i₀)
    have hsq : 0 < (X i₀ j₀) ^ 2 := sq_pos_of_ne_zero h0
    linarith

private lemma matComm_skew {D : ℕ} {A B : Matrix (Fin D) (Fin D) ℝ}
    (hA : Aᵀ = -A) (hB : Bᵀ = -B) :
    (matComm A B)ᵀ = -matComm A B := by
  unfold matComm
  rw [Matrix.transpose_sub, Matrix.transpose_mul, Matrix.transpose_mul, hA, hB]
  simp only [neg_mul, mul_neg, neg_neg]
  abel

/-- Adjoint identity for skew-symmetric `Bᵀ = -B`: `⟨X, [Y, B]⟩_F = ⟨[B, X], Y⟩_F`. -/
private lemma frobInner_comm_right_skew {D : ℕ} {B : Matrix (Fin D) (Fin D) ℝ} (hB : Bᵀ = -B)
    (X Y : Matrix (Fin D) (Fin D) ℝ) :
    frobInner X (matComm Y B) = frobInner (matComm B X) Y := by
  have hBij : ∀ i j : Fin D, B j i = -B i j := fun i j => by
    have h := congr_fun (congr_fun hB i) j
    simpa [Matrix.transpose_apply] using h
  unfold frobInner matComm
  simp only [Matrix.sub_apply, Matrix.mul_apply, mul_sub, sub_mul, Finset.sum_sub_distrib]
  have h1 :
      ∑ i : Fin D, ∑ j : Fin D, X i j * ∑ k : Fin D, Y i k * B k j =
      -(∑ i : Fin D, ∑ j : Fin D, (∑ k : Fin D, X i k * B k j) * Y i j) := by
    have hL :
        ∑ i : Fin D, ∑ j : Fin D, X i j * ∑ k : Fin D, Y i k * B k j =
        ∑ i : Fin D, ∑ j : Fin D, ∑ k : Fin D, X i j * Y i k * B k j := by
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      rw [Finset.mul_sum]; refine Finset.sum_congr rfl fun k _ => by ring
    have hR :
        ∑ i : Fin D, ∑ j : Fin D, (∑ k : Fin D, X i k * B k j) * Y i j =
        ∑ i : Fin D, ∑ j : Fin D, ∑ k : Fin D, X i k * B k j * Y i j := by
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      rw [Finset.sum_mul]
    rw [hL, hR, ← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.sum_comm, ← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [hBij k j]; ring
  have h2 :
      ∑ i : Fin D, ∑ j : Fin D, X i j * ∑ k : Fin D, B i k * Y k j =
      -(∑ i : Fin D, ∑ j : Fin D, (∑ k : Fin D, B i k * X k j) * Y i j) := by
    have hL :
        ∑ i : Fin D, ∑ j : Fin D, X i j * ∑ k : Fin D, B i k * Y k j =
        ∑ j : Fin D, ∑ i : Fin D, ∑ k : Fin D, X i j * B i k * Y k j := by
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum]; refine Finset.sum_congr rfl fun k _ => by ring
    have hR :
        ∑ i : Fin D, ∑ j : Fin D, (∑ k : Fin D, B i k * X k j) * Y i j =
        ∑ j : Fin D, ∑ i : Fin D, ∑ k : Fin D, B i k * X k j * Y i j := by
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.sum_mul]
    rw [hL, hR, ← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Finset.sum_comm, ← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [hBij k i]; ring
  linarith

/-- Skew-symmetric invariance of Frobenius inner product under adjoint `[A, ·]` action. -/
private lemma frobInner_ad_skew {D : ℕ} {A : Matrix (Fin D) (Fin D) ℝ} (hA : Aᵀ = -A)
    (X Y : Matrix (Fin D) (Fin D) ℝ) :
    frobInner (matComm A X) Y + frobInner X (matComm A Y) = 0 := by
  have h1 := frobInner_comm_right_skew hA X Y
  have hanti : matComm Y A = -matComm A Y := by unfold matComm; abel
  have hneg : frobInner X (-matComm A Y) = -frobInner X (matComm A Y) := by
    unfold frobInner
    simp only [Matrix.neg_apply, mul_neg, Finset.sum_neg_distrib]
  rw [hanti, hneg] at h1
  linarith

private lemma frobInner_self_ad_skew {D : ℕ} {A : Matrix (Fin D) (Fin D) ℝ} (hA : Aᵀ = -A)
    (X : Matrix (Fin D) (Fin D) ℝ) :
    frobInner X (matComm A X) = 0 := by
  have h := frobInner_ad_skew hA X X
  rw [frobInner_symm (matComm A X) X] at h
  linarith

private lemma gaugeCurvGrad_skew {M D : ℕ} {Ω : Fin M → Matrix (Fin D) (Fin D) ℝ}
    (hΩ : ∀ a, (Ω a)ᵀ = -(Ω a)) (a : Fin M) :
    (gaugeCurvGrad Ω a)ᵀ = -gaugeCurvGrad Ω a := by
  unfold gaugeCurvGrad
  rw [Matrix.transpose_smul, Matrix.transpose_sum, ← smul_neg, ← Finset.sum_neg_distrib]
  congr 1
  refine Finset.sum_congr rfl fun b _ =>
    matComm_skew (hΩ b) (matComm_skew (hΩ a) (hΩ b))

private lemma gaugeFrobSqGrad_skew {M D : ℕ} {Ω : Fin M → Matrix (Fin D) (Fin D) ℝ}
    (hΩ : ∀ a, (Ω a)ᵀ = -(Ω a)) (a : Fin M) :
    (gaugeFrobSqGrad Ω a)ᵀ = -gaugeFrobSqGrad Ω a := by
  unfold gaugeFrobSqGrad
  rw [Matrix.transpose_smul, Matrix.transpose_sum, ← smul_neg, ← Finset.sum_neg_distrib]
  congr 1
  refine Finset.sum_congr rfl fun b _ => by
    rw [Matrix.transpose_smul, hΩ b, smul_neg]

private lemma matTangProj_skew {D : ℕ} {X V : Matrix (Fin D) (Fin D) ℝ}
    (hX : Xᵀ = -X) (hV : Vᵀ = -V) :
    (matTangProj X V)ᵀ = -matTangProj X V := by
  unfold matTangProj
  rw [Matrix.transpose_sub, Matrix.transpose_smul, hX, hV]
  simp only [smul_neg, sub_neg_eq_add]
  abel

private lemma matTangProj_orth {D : ℕ} {X : Matrix (Fin D) (Fin D) ℝ}
    (hX : ZeroNNFrontier.frobSq X ≠ 0) (V : Matrix (Fin D) (Fin D) ℝ) :
    frobInner (matTangProj X V) X = 0 := by
  unfold matTangProj
  rw [frobInner_sub_left, frobInner_smul_left, frobInner_self_eq_frobSq, div_mul_cancel₀ _ hX, sub_self]

private lemma frobInner_matTangProj_eq_frobSq {D : ℕ} {X : Matrix (Fin D) (Fin D) ℝ}
    (hX : ZeroNNFrontier.frobSq X ≠ 0) (V : Matrix (Fin D) (Fin D) ℝ) :
    frobInner (matTangProj X V) V = ZeroNNFrontier.frobSq (matTangProj X V) := by
  have h1 : V = matTangProj X V + (frobInner V X / ZeroNNFrontier.frobSq X) • X := by
    unfold matTangProj; abel
  conv_lhs => arg 2; rw [h1]
  rw [frobInner_symm, frobInner_add_left, frobInner_smul_left, frobInner_symm X (matTangProj X V),
    matTangProj_orth hX V, mul_zero, add_zero, frobInner_self_eq_frobSq]

private lemma frobInner_curve_hasDerivAt {D : ℕ}
    (X Y : ℝ → Matrix (Fin D) (Fin D) ℝ) (X' Y' : Matrix (Fin D) (Fin D) ℝ) (t : ℝ)
    (hX : ∀ i j, HasDerivAt (fun s => X s i j) (X' i j) t)
    (hY : ∀ i j, HasDerivAt (fun s => Y s i j) (Y' i j) t) :
    HasDerivAt (fun s => frobInner (X s) (Y s)) (frobInner X' (Y t) + frobInner (X t) Y') t := by
  unfold frobInner
  have hrow : ∀ i : Fin D,
      HasDerivAt (fun s => ∑ j : Fin D, X s i j * Y s i j)
        (∑ j : Fin D, (X' i j * Y t i j + X t i j * Y' i j)) t := fun i =>
    HasDerivAt.fun_sum (u := Finset.univ)
      (A := fun j s => X s i j * Y s i j)
      (A' := fun j => X' i j * Y t i j + X t i j * Y' i j)
      (fun j _ => (hX i j).fun_mul (hY i j))
  have hall := HasDerivAt.fun_sum (u := Finset.univ)
    (A := fun i s => ∑ j : Fin D, X s i j * Y s i j)
    (A' := fun i => ∑ j : Fin D, (X' i j * Y t i j + X t i j * Y' i j))
    (fun i _ => hrow i)
  convert hall using 1
  simp only [Finset.sum_add_distrib]

private lemma matComm_curve_hasDerivAt {D : ℕ}
    (X Y : ℝ → Matrix (Fin D) (Fin D) ℝ) (X' Y' : Matrix (Fin D) (Fin D) ℝ) (t : ℝ)
    (hX : ∀ i j, HasDerivAt (fun s => X s i j) (X' i j) t)
    (hY : ∀ i j, HasDerivAt (fun s => Y s i j) (Y' i j) t) (i j : Fin D) :
    HasDerivAt (fun s => matComm (X s) (Y s) i j)
      ((matComm X' (Y t) + matComm (X t) Y') i j) t := by
  have hXY : HasDerivAt (fun s => (X s * Y s) i j) ((X' * Y t + X t * Y') i j) t := by
    simp only [Matrix.mul_apply, Matrix.add_apply]
    have hs := HasDerivAt.fun_sum (u := Finset.univ)
      (A := fun k s => X s i k * Y s k j)
      (A' := fun k => X' i k * Y t k j + X t i k * Y' k j)
      (fun k _ => (hX i k).fun_mul (hY k j))
    simpa [Finset.sum_add_distrib] using hs
  have hYX : HasDerivAt (fun s => (Y s * X s) i j) ((Y' * X t + Y t * X') i j) t := by
    simp only [Matrix.mul_apply, Matrix.add_apply]
    have hs := HasDerivAt.fun_sum (u := Finset.univ)
      (A := fun k s => Y s i k * X s k j)
      (A' := fun k => Y' i k * X t k j + Y t i k * X' k j)
      (fun k _ => (hY i k).fun_mul (hX k j))
    simpa [Finset.sum_add_distrib] using hs
  have hsub := hXY.fun_sub hYX
  have heq : (X' * Y t + X t * Y') i j - (Y' * X t + Y t * X') i j =
      (matComm X' (Y t) + matComm (X t) Y') i j := by
    unfold matComm
    simp only [Matrix.add_apply, Matrix.sub_apply]
    ring
  simpa only [matComm, Matrix.sub_apply, heq] using hsub

/-- Exact derivative of `gaugeCurvature` along any differentiable skew curve `Ω̇_a(t) = V_a`. -/
private lemma gaugeCurvature_hasDerivAt {M D : ℕ}
    (Ω : ℝ → Fin M → Matrix (Fin D) (Fin D) ℝ)
    (V : Fin M → Matrix (Fin D) (Fin D) ℝ) (t : ℝ)
    (hΩskew : ∀ a, (Ω t a)ᵀ = -(Ω t a))
    (hΩ : ∀ a i j, HasDerivAt (fun s => Ω s a i j) (V a i j) t) :
    HasDerivAt (fun s => gaugeCurvature (Ω s))
      (∑ a : Fin M, frobInner (V a) (gaugeCurvGrad (Ω t) a)) t := by
  have hpair : ∀ a b : Fin M,
      HasDerivAt (fun s => ZeroNNFrontier.frobSq (matComm (Ω s a) (Ω s b)))
        (2 * frobInner (matComm (Ω t a) (Ω t b))
          (matComm (V a) (Ω t b) + matComm (Ω t a) (V b))) t := by
    intro a b
    have hfun : (fun s => ZeroNNFrontier.frobSq (matComm (Ω s a) (Ω s b))) =
        fun s => frobInner (matComm (Ω s a) (Ω s b)) (matComm (Ω s a) (Ω s b)) :=
      funext fun s => (frobInner_self_eq_frobSq _).symm
    rw [hfun]
    have hd := frobInner_curve_hasDerivAt
      (fun s => matComm (Ω s a) (Ω s b)) (fun s => matComm (Ω s a) (Ω s b))
      (matComm (V a) (Ω t b) + matComm (Ω t a) (V b))
      (matComm (V a) (Ω t b) + matComm (Ω t a) (V b)) t
      (matComm_curve_hasDerivAt (fun s => Ω s a) (fun s => Ω s b) (V a) (V b) t (hΩ a) (hΩ b))
      (matComm_curve_hasDerivAt (fun s => Ω s a) (fun s => Ω s b) (V a) (V b) t (hΩ a) (hΩ b))
    convert hd using 1
    rw [frobInner_symm (matComm (V a) (Ω t b) + matComm (Ω t a) (V b)) (matComm (Ω t a) (Ω t b))]
    ring
  have hsum := HasDerivAt.fun_sum (u := Finset.univ)
    (A := fun a s => ∑ b : Fin M, ZeroNNFrontier.frobSq (matComm (Ω s a) (Ω s b)))
    (A' := fun a => ∑ b : Fin M, 2 * frobInner (matComm (Ω t a) (Ω t b))
      (matComm (V a) (Ω t b) + matComm (Ω t a) (V b)))
    (fun a _ => HasDerivAt.fun_sum (u := Finset.univ)
      (A := fun b s => ZeroNNFrontier.frobSq (matComm (Ω s a) (Ω s b)))
      (A' := fun b => 2 * frobInner (matComm (Ω t a) (Ω t b))
        (matComm (V a) (Ω t b) + matComm (Ω t a) (V b)))
      (fun b _ => hpair a b))
  have hmul := hsum.const_mul (1 / 2 : ℝ)
  have halg :
      (1 / 2 : ℝ) * ∑ a : Fin M, ∑ b : Fin M,
        2 * frobInner (matComm (Ω t a) (Ω t b))
          (matComm (V a) (Ω t b) + matComm (Ω t a) (V b)) =
      ∑ a : Fin M, frobInner (V a) (gaugeCurvGrad (Ω t) a) := by
    have hsplit :
        ∀ a b : Fin M,
          frobInner (matComm (Ω t a) (Ω t b)) (matComm (V a) (Ω t b) + matComm (Ω t a) (V b)) =
          frobInner (V a) (matComm (Ω t b) (matComm (Ω t a) (Ω t b))) +
          frobInner (V b) (matComm (Ω t a) (matComm (Ω t b) (Ω t a))) := by
      intro a b
      rw [frobInner_symm, frobInner_add_left, frobInner_symm _ (matComm (Ω t a) (Ω t b)),
        frobInner_symm _ (matComm (Ω t a) (Ω t b))]
      have h1 : frobInner (matComm (Ω t a) (Ω t b)) (matComm (V a) (Ω t b)) =
          frobInner (V a) (matComm (Ω t b) (matComm (Ω t a) (Ω t b))) := by
        rw [frobInner_comm_right_skew (hΩskew b), frobInner_symm]
      have h2 : frobInner (matComm (Ω t a) (Ω t b)) (matComm (Ω t a) (V b)) =
          frobInner (V b) (matComm (Ω t a) (matComm (Ω t b) (Ω t a))) := by
        have hc1 : matComm (Ω t a) (Ω t b) = -matComm (Ω t b) (Ω t a) := by unfold matComm; abel
        have hc2 : matComm (Ω t a) (V b) = -matComm (V b) (Ω t a) := by unfold matComm; abel
        have hnn : frobInner (-matComm (Ω t b) (Ω t a)) (-matComm (V b) (Ω t a)) =
            frobInner (matComm (Ω t b) (Ω t a)) (matComm (V b) (Ω t a)) := by
          unfold frobInner
          refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by
            simp only [Matrix.neg_apply]; ring
        rw [hc1, hc2, hnn, frobInner_comm_right_skew (hΩskew a), frobInner_symm]
      rw [h1, h2]
    have hsum1 :
        ∑ a : Fin M, ∑ b : Fin M,
          2 * frobInner (matComm (Ω t a) (Ω t b))
            (matComm (V a) (Ω t b) + matComm (Ω t a) (V b)) =
        2 * (∑ a : Fin M, ∑ b : Fin M, frobInner (V a) (matComm (Ω t b) (matComm (Ω t a) (Ω t b))) +
             ∑ a : Fin M, ∑ b : Fin M, frobInner (V b) (matComm (Ω t a) (matComm (Ω t b) (Ω t a)))) := by
      simp_rw [hsplit, ← Finset.mul_sum, Finset.sum_add_distrib]
    have hswap :
        ∑ a : Fin M, ∑ b : Fin M, frobInner (V b) (matComm (Ω t a) (matComm (Ω t b) (Ω t a))) =
        ∑ a : Fin M, ∑ b : Fin M, frobInner (V a) (matComm (Ω t b) (matComm (Ω t a) (Ω t b))) :=
      Finset.sum_comm
    rw [hsum1, hswap]
    have hRHS :
        ∑ a : Fin M, frobInner (V a) (gaugeCurvGrad (Ω t) a) =
        2 * ∑ a : Fin M, ∑ b : Fin M, frobInner (V a) (matComm (Ω t b) (matComm (Ω t a) (Ω t b))) := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun a _ => ?_
      unfold gaugeCurvGrad
      rw [frobInner_symm, frobInner_smul_left, frobInner_symm, frobInner_sum_right]
    rw [hRHS]; ring
  convert hmul using 1
  exact halg.symm

/-- Exact derivative of `frobSq (gaugeGram (Ω s))` along `Ω̇_a(t) = V_a`. -/
private lemma frobSq_gaugeGram_hasDerivAt {M D : ℕ}
    (Ω : ℝ → Fin M → Matrix (Fin D) (Fin D) ℝ)
    (V : Fin M → Matrix (Fin D) (Fin D) ℝ) (t : ℝ)
    (hΩ : ∀ a i j, HasDerivAt (fun s => Ω s a i j) (V a i j) t) :
    HasDerivAt (fun s => ZeroNNFrontier.frobSq (gaugeGram (Ω s)))
      (∑ a : Fin M, frobInner (V a) (gaugeFrobSqGrad (Ω t) a)) t := by
  have hGG : ∀ a b : Fin M,
      HasDerivAt (fun s => gaugeGram (Ω s) a b)
        ((1 / 2 : ℝ) * (frobInner (V a) (Ω t b) + frobInner (Ω t a) (V b))) t := fun a b => by
    unfold gaugeGram; simp only [Matrix.of_apply]
    exact (frobInner_curve_hasDerivAt (fun s => Ω s a) (fun s => Ω s b) (V a) (V b) t
      (hΩ a) (hΩ b)).const_mul (1 / 2 : ℝ)
  unfold ZeroNNFrontier.frobSq
  have hall := HasDerivAt.fun_sum (u := Finset.univ)
    (A := fun a s => ∑ b : Fin M, (gaugeGram (Ω s) a b) ^ 2)
    (A' := fun a => ∑ b : Fin M,
      gaugeGram (Ω t) a b * (frobInner (V a) (Ω t b) + frobInner (Ω t a) (V b)))
    (fun a _ => HasDerivAt.fun_sum (u := Finset.univ)
      (A := fun b s => (gaugeGram (Ω s) a b) ^ 2)
      (A' := fun b => gaugeGram (Ω t) a b * (frobInner (V a) (Ω t b) + frobInner (Ω t a) (V b)))
      (fun b _ => by
        have hp := (hGG a b).fun_pow 2
        convert hp using 1; ring))
  convert hall using 1
  have hsymG : ∀ a b : Fin M, gaugeGram (Ω t) b a = gaugeGram (Ω t) a b := fun a b => by
    unfold gaugeGram; simp only [Matrix.of_apply]; rw [frobInner_symm]
  have hL :
      ∑ a : Fin M, ∑ b : Fin M,
        gaugeGram (Ω t) a b * (frobInner (V a) (Ω t b) + frobInner (Ω t a) (V b)) =
      ∑ a : Fin M, ∑ b : Fin M, gaugeGram (Ω t) a b * frobInner (V a) (Ω t b) +
      ∑ a : Fin M, ∑ b : Fin M, gaugeGram (Ω t) a b * frobInner (Ω t a) (V b) := by
    simp_rw [mul_add, Finset.sum_add_distrib]
  have hswap :
      ∑ a : Fin M, ∑ b : Fin M, gaugeGram (Ω t) a b * frobInner (Ω t a) (V b) =
      ∑ a : Fin M, ∑ b : Fin M, gaugeGram (Ω t) a b * frobInner (V a) (Ω t b) := by
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
    rw [hsymG b a, frobInner_symm (Ω t b) (V a)]
  have hR :
      ∑ a : Fin M, frobInner (V a) (gaugeFrobSqGrad (Ω t) a) =
      2 * ∑ a : Fin M, ∑ b : Fin M, gaugeGram (Ω t) a b * frobInner (V a) (Ω t b) := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun a _ => ?_
    unfold gaugeFrobSqGrad
    rw [frobInner_symm, frobInner_smul_left, frobInner_symm, frobInner_sum_right]
    congr 1
    refine Finset.sum_congr rfl fun b _ => by
      rw [frobInner_symm, frobInner_smul_left, frobInner_symm]
  rw [hL, hswap, hR]; ring

/-- Matrix Jacobi identity cancels `[A, Ω_a]` identically from `∑_a ⟨[A, Ω_a], gaugeCurvGrad Ω a⟩_F`. -/
private lemma sum_frobInner_ad_gaugeCurvGrad {M D : ℕ}
    {A : Matrix (Fin D) (Fin D) ℝ} (hA : Aᵀ = -A)
    {Ω : Fin M → Matrix (Fin D) (Fin D) ℝ} (hΩ : ∀ a, (Ω a)ᵀ = -(Ω a)) :
    ∑ a : Fin M, frobInner (matComm A (Ω a)) (gaugeCurvGrad Ω a) = 0 := by
  have h1 : ∀ a b : Fin M,
      frobInner (matComm A (Ω a)) (matComm (Ω b) (matComm (Ω a) (Ω b))) =
      frobInner (matComm (Ω a) (Ω b)) (matComm (matComm A (Ω a)) (Ω b)) := fun a b => by
    rw [frobInner_symm, ← frobInner_comm_right_skew (hΩ b)]
  have hjac : ∀ a b : Fin M,
      matComm (matComm A (Ω a)) (Ω b) + matComm (Ω a) (matComm A (Ω b)) =
        matComm A (matComm (Ω a) (Ω b)) := fun a b => by
    unfold matComm
    simp only [sub_mul, mul_sub, mul_assoc]
    abel
  have hRHS :
      ∑ a : Fin M, frobInner (matComm A (Ω a)) (gaugeCurvGrad Ω a) =
      2 * ∑ a : Fin M, ∑ b : Fin M,
        frobInner (matComm A (Ω a)) (matComm (Ω b) (matComm (Ω a) (Ω b))) := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun a _ => ?_
    unfold gaugeCurvGrad
    rw [frobInner_symm, frobInner_smul_left, frobInner_symm, frobInner_sum_right]
  have hdouble :
      2 * ∑ a : Fin M, ∑ b : Fin M,
        frobInner (matComm (Ω a) (Ω b)) (matComm (matComm A (Ω a)) (Ω b)) =
      ∑ a : Fin M, ∑ b : Fin M,
        frobInner (matComm (Ω a) (Ω b)) (matComm A (matComm (Ω a) (Ω b))) := by
    have hswap :
        ∑ a : Fin M, ∑ b : Fin M,
          frobInner (matComm (Ω a) (Ω b)) (matComm (Ω a) (matComm A (Ω b))) =
        ∑ a : Fin M, ∑ b : Fin M,
          frobInner (matComm (Ω a) (Ω b)) (matComm (matComm A (Ω a)) (Ω b)) := by
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
      have hc1 : matComm (Ω b) (Ω a) = -matComm (Ω a) (Ω b) := by unfold matComm; abel
      have hc2 : matComm (Ω b) (matComm A (Ω a)) = -matComm (matComm A (Ω a)) (Ω b) := by
        unfold matComm; abel
      rw [hc1, hc2]
      unfold frobInner
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by
        simp only [Matrix.neg_apply]; ring
    have hadd :
        ∑ a : Fin M, ∑ b : Fin M,
          frobInner (matComm (Ω a) (Ω b)) (matComm A (matComm (Ω a) (Ω b))) =
        ∑ a : Fin M, ∑ b : Fin M,
          frobInner (matComm (Ω a) (Ω b)) (matComm (matComm A (Ω a)) (Ω b)) +
        ∑ a : Fin M, ∑ b : Fin M,
          frobInner (matComm (Ω a) (Ω b)) (matComm (Ω a) (matComm A (Ω b))) := by
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun a _ => ?_
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun b _ => ?_
      rw [← hjac a b, frobInner_symm, frobInner_add_left,
        frobInner_symm _ (matComm (Ω a) (Ω b)), frobInner_symm _ (matComm (Ω a) (Ω b))]
    rw [hadd, hswap]; ring
  have hzero :
      ∑ a : Fin M, ∑ b : Fin M,
        frobInner (matComm (Ω a) (Ω b)) (matComm A (matComm (Ω a) (Ω b))) = 0 :=
    Finset.sum_eq_zero fun a _ => Finset.sum_eq_zero fun b _ =>
      frobInner_self_ad_skew hA (matComm (Ω a) (Ω b))
  rw [hRHS]
  simp_rw [h1]
  rw [hdouble, hzero]

/-- Skew `[A, Ω_a]` cancels identically from `∑_a ⟨[A, Ω_a], gaugeFrobSqGrad Ω a⟩_F`. -/
private lemma sum_frobInner_ad_gaugeFrobSqGrad {M D : ℕ}
    {A : Matrix (Fin D) (Fin D) ℝ} (hA : Aᵀ = -A)
    (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ) :
    ∑ a : Fin M, frobInner (matComm A (Ω a)) (gaugeFrobSqGrad Ω a) = 0 := by
  have hRHS :
      ∑ a : Fin M, frobInner (matComm A (Ω a)) (gaugeFrobSqGrad Ω a) =
      2 * ∑ a : Fin M, ∑ b : Fin M, gaugeGram Ω a b * frobInner (matComm A (Ω a)) (Ω b) := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun a _ => ?_
    unfold gaugeFrobSqGrad
    rw [frobInner_symm, frobInner_smul_left, frobInner_symm, frobInner_sum_right]
    congr 1
    refine Finset.sum_congr rfl fun b _ => by
      rw [frobInner_symm, frobInner_smul_left, frobInner_symm]
  rw [hRHS]
  have hsymG : ∀ a b : Fin M, gaugeGram Ω b a = gaugeGram Ω a b := fun a b => by
    unfold gaugeGram; simp only [Matrix.of_apply]; rw [frobInner_symm]
  have hswap :
      ∑ a : Fin M, ∑ b : Fin M, gaugeGram Ω a b * frobInner (matComm A (Ω a)) (Ω b) =
      ∑ a : Fin M, ∑ b : Fin M, gaugeGram Ω a b * frobInner (Ω a) (matComm A (Ω b)) := by
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
    rw [hsymG b a, frobInner_symm (matComm A (Ω b)) (Ω a)]
  have hsum0 :
      ∑ a : Fin M, ∑ b : Fin M, gaugeGram Ω a b * frobInner (matComm A (Ω a)) (Ω b) +
      ∑ a : Fin M, ∑ b : Fin M, gaugeGram Ω a b * frobInner (Ω a) (matComm A (Ω b)) = 0 := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_eq_zero fun a _ => ?_
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_eq_zero fun b _ => ?_
    rw [← mul_add, frobInner_ad_skew hA (Ω a) (Ω b), mul_zero]
  linarith

/-! ## Theorem 1: Gauge-Sector Yang–Mills Metriplectic Ascent & Self-Dual `su(2)_L` Crystal -/

private lemma thm1_a :
    ∀ {M D : ℕ} (p : ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ),
      (∀ a, (Ω a)ᵀ = -(Ω a)) →
      (∀ a, 0 < ZeroNNFrontier.frobSq (Ω a)) →
      ∀ a : Fin M,
        (gaugeSphericalGrad p Ω a)ᵀ = -gaugeSphericalGrad p Ω a ∧
        frobInner (gaugeSphericalGrad p Ω a) (Ω a) = 0 := by
  intro M D p Ω hskew hpos a
  refine ⟨?_, ?_⟩
  · unfold gaugeSphericalGrad
    refine matTangProj_skew (hskew a) ?_
    rw [Matrix.transpose_sub, Matrix.transpose_smul, Matrix.transpose_smul,
      gaugeCurvGrad_skew hskew a, gaugeFrobSqGrad_skew hskew a]
    simp only [smul_neg, sub_neg_eq_add]
    abel
  · exact matTangProj_orth (hpos a).ne' _

private lemma thm1_b :
    ∀ {M D : ℕ} (p η : ℝ) (A : Matrix (Fin D) (Fin D) ℝ), Aᵀ = -A →
      ∀ (Ω : ℝ → Fin M → Matrix (Fin D) (Fin D) ℝ) (t : ℝ),
        (0 < M) →
        (∀ a, (Ω t a)ᵀ = -(Ω t a)) →
        (∀ a, 0 < ZeroNNFrontier.frobSq (Ω t a)) →
        (0 < gaugeCurvature (Ω t)) →
        (∀ a i j, HasDerivAt (fun s => Ω s a i j)
          ((η • gaugeSphericalGrad p (Ω t) a + matComm A (Ω t a)) i j) t) →
        (∀ a, HasDerivAt (fun s => ZeroNNFrontier.frobSq (Ω s a)) 0 t) ∧
        HasDerivAt (fun s => Matrix.trace (gaugeGram (Ω s))) 0 t ∧
        (∀ a b, HasDerivAt (fun s => gaugeGram (Ω s) a b)
          ((η / 2 : ℝ) * (frobInner (gaugeSphericalGrad p (Ω t) a) (Ω t b) +
            frobInner (Ω t a) (gaugeSphericalGrad p (Ω t) b))) t) ∧
        HasDerivAt (fun s => Real.log (normalizedGaugeCapital p (Ω s)))
          (η * ∑ a : Fin M, ZeroNNFrontier.frobSq (gaugeSphericalGrad p (Ω t) a)) t ∧
        0 < normalizedGaugeCapital p (Ω t) ∧
        HasDerivAt (fun s => normalizedGaugeCapital p (Ω s))
          (η * normalizedGaugeCapital p (Ω t) *
            ∑ a : Fin M, ZeroNNFrontier.frobSq (gaugeSphericalGrad p (Ω t) a)) t ∧
        (0 ≤ η → 0 ≤ η * normalizedGaugeCapital p (Ω t) *
            ∑ a : Fin M, ZeroNNFrontier.frobSq (gaugeSphericalGrad p (Ω t) a)) ∧
        (0 < η → (0 < η * normalizedGaugeCapital p (Ω t) *
            ∑ a : Fin M, ZeroNNFrontier.frobSq (gaugeSphericalGrad p (Ω t) a) ↔
          ∃ a : Fin M, gaugeSphericalGrad p (Ω t) a ≠ 0)) ∧
        (0 ≤ η → UniversalCoherence.CapitalLegalAt
          (fun s => normalizedGaugeCurv (Ω s))
          (fun s => (participationRatio (gaugeGram (Ω s))) ^ p) t) := by
  intro M D p η A hA Ω t hM hskew hpos hFpos hΩ
  let G := gaugeSphericalGrad p (Ω t)
  let V : Fin M → Matrix (Fin D) (Fin D) ℝ := fun a => η • G a + matComm A (Ω t a)
  have hGorth : ∀ a, frobInner (G a) (Ω t a) = 0 := fun a => (thm1_a p (Ω t) hskew hpos a).2
  -- Positivity of tr(G_G), frobSq(G_G), PR(G_G), and normalizedGaugeCapital
  have htr_pos : 0 < Matrix.trace (gaugeGram (Ω t)) := by
    have hdiag : ∀ a : Fin M, 0 < gaugeGram (Ω t) a a := fun a => by
      unfold gaugeGram; simp only [Matrix.of_apply, frobInner_self_eq_frobSq]
      linarith [hpos a]
    have ha0 : Fin M := ⟨0, hM⟩
    simp only [Matrix.trace, Matrix.diag_apply]
    have hle : gaugeGram (Ω t) ha0 ha0 ≤ ∑ a : Fin M, gaugeGram (Ω t) a a :=
      Finset.single_le_sum (f := fun a => gaugeGram (Ω t) a a)
        (fun a _ => (hdiag a).le) (Finset.mem_univ ha0)
    linarith [hdiag ha0]
  have hfG_pos : 0 < ZeroNNFrontier.frobSq (gaugeGram (Ω t)) := by
    have ha0 : Fin M := ⟨0, hM⟩
    have hd0 : 0 < gaugeGram (Ω t) ha0 ha0 := by
      unfold gaugeGram; simp only [Matrix.of_apply, frobInner_self_eq_frobSq]; linarith [hpos ha0]
    unfold ZeroNNFrontier.frobSq
    have h1 : (gaugeGram (Ω t) ha0 ha0) ^ 2 ≤ ∑ b : Fin M, (gaugeGram (Ω t) ha0 b) ^ 2 :=
      Finset.single_le_sum (f := fun b => (gaugeGram (Ω t) ha0 b) ^ 2)
        (fun b _ => sq_nonneg _) (Finset.mem_univ ha0)
    have h2 : ∑ b : Fin M, (gaugeGram (Ω t) ha0 b) ^ 2 ≤
        ∑ a : Fin M, ∑ b : Fin M, (gaugeGram (Ω t) a b) ^ 2 :=
      Finset.single_le_sum (f := fun a => ∑ b : Fin M, (gaugeGram (Ω t) a b) ^ 2)
        (fun a _ => Finset.sum_nonneg fun b _ => sq_nonneg _) (Finset.mem_univ ha0)
    have hsq : 0 < (gaugeGram (Ω t) ha0 ha0) ^ 2 := sq_pos_of_pos hd0
    linarith
  have hPR_pos : 0 < participationRatio (gaugeGram (Ω t)) := div_pos (sq_pos_of_pos htr_pos) hfG_pos
  have hFhat_pos : 0 < normalizedGaugeCurv (Ω t) := div_pos hFpos (sq_pos_of_pos htr_pos)
  have hC_pos : 0 < normalizedGaugeCapital p (Ω t) := by
    unfold normalizedGaugeCapital capital
    exact mul_pos hFhat_pos (Real.rpow_pos_of_pos hPR_pos p)
  -- (1) Gauge Gram derivatives (A cancels identically!)
  have hGG : ∀ a b : Fin M,
      HasDerivAt (fun s => gaugeGram (Ω s) a b)
        ((η / 2 : ℝ) * (frobInner (G a) (Ω t b) + frobInner (Ω t a) (G b))) t := by
    intro a b
    unfold gaugeGram; simp only [Matrix.of_apply]
    have hd := (frobInner_curve_hasDerivAt (fun s => Ω s a) (fun s => Ω s b)
      (V a) (V b) t (hΩ a) (hΩ b)).const_mul (1 / 2 : ℝ)
    convert hd using 1
    have hV1 : frobInner (V a) (Ω t b) =
        η * frobInner (G a) (Ω t b) + frobInner (matComm A (Ω t a)) (Ω t b) := by
      simp only [V, frobInner_add_left, frobInner_smul_left]
    have hV2 : frobInner (Ω t a) (V b) =
        η * frobInner (Ω t a) (G b) + frobInner (Ω t a) (matComm A (Ω t b)) := by
      rw [frobInner_symm (Ω t a) (V b)]
      simp only [V, frobInner_add_left, frobInner_smul_left]
      rw [frobInner_symm (G b) (Ω t a), frobInner_symm (matComm A (Ω t b)) (Ω t a)]
    have hcan := frobInner_ad_skew hA (Ω t a) (Ω t b)
    rw [hV1, hV2]
    linarith
  -- (2) Exact Frobenius norm conservation on each generator & trace conservation
  have hnorm : ∀ a : Fin M, HasDerivAt (fun s => ZeroNNFrontier.frobSq (Ω s a)) 0 t := by
    intro a
    have hfun : (fun s => ZeroNNFrontier.frobSq (Ω s a)) = fun s => 2 * gaugeGram (Ω s) a a :=
      funext fun s => by unfold gaugeGram; simp only [Matrix.of_apply, frobInner_self_eq_frobSq]; ring
    rw [hfun]
    have h1 := (hGG a a).const_mul (2 : ℝ)
    have h0 : 2 * ((η / 2 : ℝ) * (frobInner (G a) (Ω t a) + frobInner (Ω t a) (G a))) = 0 := by
      rw [frobInner_symm (Ω t a) (G a), hGorth a]; ring
    rwa [h0] at h1
  have htr_d : HasDerivAt (fun s => Matrix.trace (gaugeGram (Ω s))) 0 t := by
    simp only [Matrix.trace, Matrix.diag_apply]
    have h1 := HasDerivAt.fun_sum (u := Finset.univ)
      (A := fun a s => gaugeGram (Ω s) a a) (A' := fun _ => (0 : ℝ))
      (fun a _ => by
        have h := hGG a a
        have h0 : (η / 2 : ℝ) * (frobInner (G a) (Ω t a) + frobInner (Ω t a) (G a)) = 0 := by
          rw [frobInner_symm (Ω t a) (G a), hGorth a]; ring
        rwa [h0] at h)
    simpa using h1
  -- (3) Curvature & Frobenius-squared derivatives with zero A leakage
  have hF_d : HasDerivAt (fun s => gaugeCurvature (Ω s))
      (η * ∑ a : Fin M, frobInner (G a) (gaugeCurvGrad (Ω t) a)) t := by
    have hd := gaugeCurvature_hasDerivAt Ω V t hskew hΩ
    convert hd using 1
    have hsp : ∑ a : Fin M, frobInner (V a) (gaugeCurvGrad (Ω t) a) =
        η * ∑ a : Fin M, frobInner (G a) (gaugeCurvGrad (Ω t) a) +
        ∑ a : Fin M, frobInner (matComm A (Ω t a)) (gaugeCurvGrad (Ω t) a) := by
      rw [Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun a _ => by simp only [V, frobInner_add_left, frobInner_smul_left]
    rw [hsp, sum_frobInner_ad_gaugeCurvGrad hA hskew, add_zero]
  have hfG_d : HasDerivAt (fun s => ZeroNNFrontier.frobSq (gaugeGram (Ω s)))
      (η * ∑ a : Fin M, frobInner (G a) (gaugeFrobSqGrad (Ω t) a)) t := by
    have hd := frobSq_gaugeGram_hasDerivAt Ω V t hΩ
    convert hd using 1
    have hsp : ∑ a : Fin M, frobInner (V a) (gaugeFrobSqGrad (Ω t) a) =
        η * ∑ a : Fin M, frobInner (G a) (gaugeFrobSqGrad (Ω t) a) +
        ∑ a : Fin M, frobInner (matComm A (Ω t a)) (gaugeFrobSqGrad (Ω t) a) := by
      rw [Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun a _ => by simp only [V, frobInner_add_left, frobInner_smul_left]
    rw [hsp, sum_frobInner_ad_gaugeFrobSqGrad hA (Ω t), add_zero]
  have hFhat_d : HasDerivAt (fun s => normalizedGaugeCurv (Ω s))
      ((η * ∑ a : Fin M, frobInner (G a) (gaugeCurvGrad (Ω t) a)) /
        (Matrix.trace (gaugeGram (Ω t))) ^ 2) t := by
    unfold normalizedGaugeCurv
    have htr2 : HasDerivAt (fun s => (Matrix.trace (gaugeGram (Ω s))) ^ 2) 0 t := by
      simpa using htr_d.fun_pow 2
    have hq := hF_d.fun_div htr2 (pow_ne_zero 2 htr_pos.ne')
    convert hq using 1
    field_simp [htr_pos.ne']
    ring
  have hPR_d : HasDerivAt (fun s => participationRatio (gaugeGram (Ω s)))
      (-(Matrix.trace (gaugeGram (Ω t)) ^ 2 *
        (η * ∑ a : Fin M, frobInner (G a) (gaugeFrobSqGrad (Ω t) a))) /
        (ZeroNNFrontier.frobSq (gaugeGram (Ω t))) ^ 2) t := by
    unfold participationRatio
    have htr2 : HasDerivAt (fun s => (Matrix.trace (gaugeGram (Ω s))) ^ 2) 0 t := by
      simpa using htr_d.fun_pow 2
    have hq := htr2.fun_div hfG_d hfG_pos.ne'
    convert hq using 1
    ring
  -- (4) Assemble exact sum of squared gradient norms
  have hsum_eq :
      ∑ a : Fin M, ZeroNNFrontier.frobSq (G a) =
        (1 / gaugeCurvature (Ω t)) * ∑ a : Fin M, frobInner (G a) (gaugeCurvGrad (Ω t) a) -
        (p / ZeroNNFrontier.frobSq (gaugeGram (Ω t))) *
          ∑ a : Fin M, frobInner (G a) (gaugeFrobSqGrad (Ω t) a) := by
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun a _ => ?_
    have htp := frobInner_matTangProj_eq_frobSq (hpos a).ne'
      ((1 / gaugeCurvature (Ω t)) • gaugeCurvGrad (Ω t) a -
       (p / ZeroNNFrontier.frobSq (gaugeGram (Ω t))) • gaugeFrobSqGrad (Ω t) a)
    change ZeroNNFrontier.frobSq (matTangProj (Ω t a)
      ((1 / gaugeCurvature (Ω t)) • gaugeCurvGrad (Ω t) a -
       (p / ZeroNNFrontier.frobSq (gaugeGram (Ω t))) • gaugeFrobSqGrad (Ω t) a)) = _
    rw [← htp]
    change frobInner (G a)
      ((1 / gaugeCurvature (Ω t)) • gaugeCurvGrad (Ω t) a -
       (p / ZeroNNFrontier.frobSq (gaugeGram (Ω t))) • gaugeFrobSqGrad (Ω t) a) = _
    rw [frobInner_symm, frobInner_sub_left, frobInner_smul_left, frobInner_smul_left,
      frobInner_symm _ (G a), frobInner_symm _ (G a)]
  -- (5) Direct capital derivative & log-capital derivative
  have hC_d : HasDerivAt (fun s => normalizedGaugeCapital p (Ω s))
      (η * normalizedGaugeCapital p (Ω t) * ∑ a : Fin M, ZeroNNFrontier.frobSq (G a)) t := by
    have hraw : HasDerivAt (fun s => normalizedGaugeCapital p (Ω s))
        (((η * ∑ a : Fin M, frobInner (G a) (gaugeCurvGrad (Ω t) a)) /
            (Matrix.trace (gaugeGram (Ω t))) ^ 2) * (participationRatio (gaugeGram (Ω t))) ^ p +
          normalizedGaugeCurv (Ω t) *
            (p * (participationRatio (gaugeGram (Ω t))) ^ (p - 1) *
              (-(Matrix.trace (gaugeGram (Ω t)) ^ 2 *
                (η * ∑ a : Fin M, frobInner (G a) (gaugeFrobSqGrad (Ω t) a))) /
                (ZeroNNFrontier.frobSq (gaugeGram (Ω t))) ^ 2))) t := by
      have hfun : (fun s => normalizedGaugeCapital p (Ω s)) =
          fun s => normalizedGaugeCurv (Ω s) * (participationRatio (gaugeGram (Ω s))) ^ p :=
        funext fun s => rfl
      rw [hfun]
      convert hFhat_d.fun_mul (hPR_d.rpow_const (p := p) (Or.inl hPR_pos.ne')) using 1
      ring
    convert hraw using 1
    have hrp_sub : (participationRatio (gaugeGram (Ω t))) ^ (p - 1) =
        (participationRatio (gaugeGram (Ω t))) ^ p / participationRatio (gaugeGram (Ω t)) := by
      rw [Real.rpow_sub hPR_pos, Real.rpow_one]
    rw [hrp_sub, hsum_eq]
    unfold normalizedGaugeCapital normalizedGaugeCurv participationRatio capital
    field_simp [hFpos.ne', htr_pos.ne', hfG_pos.ne']
    ring
  have hlog_d : HasDerivAt (fun s => Real.log (normalizedGaugeCapital p (Ω s)))
      (η * ∑ a : Fin M, ZeroNNFrontier.frobSq (G a)) t := by
    have hl := hC_d.log hC_pos.ne'
    convert hl using 1
    field_simp [hC_pos.ne']
  have hsum_nn : 0 ≤ ∑ a : Fin M, ZeroNNFrontier.frobSq (G a) :=
    Finset.sum_nonneg fun a _ => frobSq_nonneg' (G a)
  have hiff : 0 < η → (0 < η * normalizedGaugeCapital p (Ω t) *
      ∑ a : Fin M, ZeroNNFrontier.frobSq (G a) ↔ ∃ a : Fin M, G a ≠ 0) := by
    intro hηpos
    have hcoeff : 0 < η * normalizedGaugeCapital p (Ω t) := mul_pos hηpos hC_pos
    rw [mul_pos_iff_of_pos_left hcoeff]
    constructor
    · intro hpos_s
      by_contra hnone
      push Not at hnone
      have h0 : ∑ a : Fin M, ZeroNNFrontier.frobSq (G a) = 0 :=
        Finset.sum_eq_zero fun a _ => by rw [hnone a]; unfold ZeroNNFrontier.frobSq; simp
      linarith
    · rintro ⟨a₀, ha₀⟩
      have ha_pos : 0 < ZeroNNFrontier.frobSq (G a₀) := (frobSq_pos_iff (G a₀)).mpr ha₀
      have hle : ZeroNNFrontier.frobSq (G a₀) ≤ ∑ a : Fin M, ZeroNNFrontier.frobSq (G a) :=
        Finset.single_le_sum (f := fun a => ZeroNNFrontier.frobSq (G a))
          (fun a _ => frobSq_nonneg' (G a)) (Finset.mem_univ a₀)
      linarith
  have hlegal : 0 ≤ η → UniversalCoherence.CapitalLegalAt
      (fun s => normalizedGaugeCurv (Ω s))
      (fun s => (participationRatio (gaugeGram (Ω s))) ^ p) t := by
    intro hη
    have hI_diff : DifferentiableAt ℝ (fun s => normalizedGaugeCurv (Ω s)) t := hFhat_d.differentiableAt
    have hρ_diff : DifferentiableAt ℝ (fun s => (participationRatio (gaugeGram (Ω s))) ^ p) t :=
      (hPR_d.rpow_const (p := p) (Or.inl hPR_pos.ne')).differentiableAt
    rw [← UniversalCoherence.capital_deriv_nonneg_iff_legal _ _ t hI_diff hρ_diff]
    change 0 ≤ deriv (fun s => normalizedGaugeCapital p (Ω s)) t
    rw [hC_d.deriv]
    exact mul_nonneg (mul_nonneg hη hC_pos.le) hsum_nn
  exact ⟨hnorm, htr_d, hGG, hlog_d, hC_pos, hC_d,
    fun hη => mul_nonneg (mul_nonneg hη hC_pos.le) hsum_nn, hiff, hlegal⟩

private lemma thm1_c :
    (∀ a : Fin 3, (selfDualSU2_4 a)ᵀ = -selfDualSU2_4 a) ∧
    matComm (selfDualSU2_4 0) (selfDualSU2_4 1) = (2 : ℝ) • selfDualSU2_4 2 ∧
    matComm (selfDualSU2_4 1) (selfDualSU2_4 2) = (2 : ℝ) • selfDualSU2_4 0 ∧
    matComm (selfDualSU2_4 2) (selfDualSU2_4 0) = (2 : ℝ) • selfDualSU2_4 1 ∧
    gaugeGram selfDualSU2_4 = (2 : ℝ) • (1 : Matrix (Fin 3) (Fin 3) ℝ) ∧
    participationRatio (gaugeGram selfDualSU2_4) = 3 ∧
    gaugeCurvature selfDualSU2_4 = 48 ∧
    normalizedGaugeCurv selfDualSU2_4 = 4 / 3 ∧
    (∀ p : ℝ, normalizedGaugeCapital p selfDualSU2_4 = (4 / 3 : ℝ) * (3 : ℝ) ^ p) ∧
    (∀ (p : ℝ) (a : Fin 3), gaugeSphericalGrad p selfDualSU2_4 a = 0) := by
  have hskew : ∀ a : Fin 3, (selfDualSU2_4 a)ᵀ = -selfDualSU2_4 a := by
    intro a; fin_cases a <;> (ext i j; fin_cases i <;> fin_cases j <;> simp [selfDualSU2_4])
  have hc01 : matComm (selfDualSU2_4 0) (selfDualSU2_4 1) = (2 : ℝ) • selfDualSU2_4 2 := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [matComm, selfDualSU2_4, Matrix.mul_apply, Fin.sum_univ_four] <;> norm_num
  have hc12 : matComm (selfDualSU2_4 1) (selfDualSU2_4 2) = (2 : ℝ) • selfDualSU2_4 0 := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [matComm, selfDualSU2_4, Matrix.mul_apply, Fin.sum_univ_four] <;> norm_num
  have hc20 : matComm (selfDualSU2_4 2) (selfDualSU2_4 0) = (2 : ℝ) • selfDualSU2_4 1 := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [matComm, selfDualSU2_4, Matrix.mul_apply, Fin.sum_univ_four] <;> norm_num
  have hG : gaugeGram selfDualSU2_4 = (2 : ℝ) • (1 : Matrix (Fin 3) (Fin 3) ℝ) := by
    ext a b
    fin_cases a <;> fin_cases b <;>
      simp [gaugeGram, frobInner, selfDualSU2_4, Fin.sum_univ_four] <;> norm_num
  have hPR : participationRatio (gaugeGram selfDualSU2_4) = 3 := by
    rw [hG]; unfold participationRatio ZeroNNFrontier.frobSq
    simp [Matrix.trace, Matrix.one_apply]; norm_num
  have hfsq_s : ∀ a : Fin 3, ZeroNNFrontier.frobSq (selfDualSU2_4 a) = 4 := by
    intro a; fin_cases a <;>
      (unfold ZeroNNFrontier.frobSq; simp [selfDualSU2_4, Fin.sum_univ_four]; norm_num)
  have hcomm_anti : ∀ a b : Fin 3, matComm (selfDualSU2_4 b) (selfDualSU2_4 a) = -matComm (selfDualSU2_4 a) (selfDualSU2_4 b) := by
    intro a b; unfold matComm; abel
  have hcomm_self : ∀ a : Fin 3, matComm (selfDualSU2_4 a) (selfDualSU2_4 a) = 0 := by
    intro a; unfold matComm; simp
  have hfsq_smul2 : ∀ a : Fin 3, ZeroNNFrontier.frobSq ((2 : ℝ) • selfDualSU2_4 a) = 16 := by
    intro a
    have h1 : ZeroNNFrontier.frobSq ((2 : ℝ) • selfDualSU2_4 a) = 4 * ZeroNNFrontier.frobSq (selfDualSU2_4 a) := by
      unfold ZeroNNFrontier.frobSq; rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => by simp only [Matrix.smul_apply, smul_eq_mul]; ring
    rw [h1, hfsq_s a]; norm_num
  have hfsq_neg : ∀ X : Matrix (Fin 4) (Fin 4) ℝ, ZeroNNFrontier.frobSq (-X) = ZeroNNFrontier.frobSq X := fun X => by
    unfold ZeroNNFrontier.frobSq
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by simp
  have hF : gaugeCurvature selfDualSU2_4 = 48 := by
    unfold gaugeCurvature
    change (1 / 2 : ℝ) * ∑ a : Fin 3, ∑ b : Fin 3,
      ZeroNNFrontier.frobSq (matComm (selfDualSU2_4 a) (selfDualSU2_4 b)) = 48
    rw [Fin.sum_univ_three]
    simp only [Fin.sum_univ_three, hcomm_self]
    have hf0 : ZeroNNFrontier.frobSq (0 : Matrix (Fin 4) (Fin 4) ℝ) = 0 := by
      unfold ZeroNNFrontier.frobSq; simp
    rw [hf0, hc01, hc12, hc20, hcomm_anti 0 1, hc01, hcomm_anti 1 2, hc12, hcomm_anti 2 0, hc20,
      hfsq_neg, hfsq_neg, hfsq_neg, hfsq_smul2 0, hfsq_smul2 1, hfsq_smul2 2]
    norm_num
  have htr : Matrix.trace (gaugeGram selfDualSU2_4) = 6 := by
    rw [hG]; simp [Matrix.trace]; norm_num
  have hFhat : normalizedGaugeCurv selfDualSU2_4 = 4 / 3 := by
    unfold normalizedGaugeCurv; rw [hF, htr]; norm_num
  have hcap : ∀ p : ℝ, normalizedGaugeCapital p selfDualSU2_4 = (4 / 3 : ℝ) * (3 : ℝ) ^ p := by
    intro p; unfold normalizedGaugeCapital capital; rw [hPR]; change normalizedGaugeCurv selfDualSU2_4 * _ = _
    rw [hFhat]
  have hcg : ∀ a : Fin 3, gaugeCurvGrad selfDualSU2_4 a = (16 : ℝ) • selfDualSU2_4 a := by
    intro a
    unfold gaugeCurvGrad
    rw [Fin.sum_univ_three]
    have hmc_smul : ∀ (c : ℝ) (X Y : Matrix (Fin 4) (Fin 4) ℝ), matComm X (c • Y) = c • matComm X Y := by
      intro c X Y; unfold matComm; simp [smul_sub]
    have hmc_neg : ∀ (X Y : Matrix (Fin 4) (Fin 4) ℝ), matComm X (-Y) = -matComm X Y := by
      intro X Y; unfold matComm; simp; abel
    match a with
    | 0 =>
      rw [hcomm_self 0, hc01, hcomm_anti 2 0, hc20, hmc_neg, hmc_smul, hmc_smul, hc12,
        hcomm_anti 1 2, hc12]
      have h00 : matComm (selfDualSU2_4 0) 0 = 0 := by unfold matComm; simp
      rw [h00, zero_add]
      ext i j; simp only [Matrix.smul_apply, Matrix.add_apply, Matrix.neg_apply, smul_eq_mul]; ring
    | 1 =>
      rw [hcomm_anti 0 1, hc01, hcomm_self 1, hc12, hmc_neg, hmc_smul, hmc_smul,
        hcomm_anti 2 0, hc20]
      have h11 : matComm (selfDualSU2_4 1) 0 = 0 := by unfold matComm; simp
      rw [h11]
      ext i j; simp only [Matrix.smul_apply, Matrix.add_apply, Matrix.neg_apply, Matrix.zero_apply, smul_eq_mul]; ring
    | 2 =>
      rw [hc20, hcomm_anti 1 2, hc12, hcomm_self 2, hmc_neg, hmc_smul, hmc_smul,
        hc01, hcomm_anti 0 1, hc01]
      have h22 : matComm (selfDualSU2_4 2) 0 = 0 := by unfold matComm; simp
      rw [h22, add_zero]
      ext i j; simp only [Matrix.smul_apply, Matrix.add_apply, Matrix.neg_apply, smul_eq_mul]; ring
  have hfg : ∀ a : Fin 3, gaugeFrobSqGrad selfDualSU2_4 a = (4 : ℝ) • selfDualSU2_4 a := by
    intro a
    unfold gaugeFrobSqGrad
    rw [hG, Fin.sum_univ_three]
    fin_cases a <;> (ext i j; simp; ring)
  have hstat : ∀ (p : ℝ) (a : Fin 3), gaugeSphericalGrad p selfDualSU2_4 a = 0 := by
    intro p a
    unfold gaugeSphericalGrad matTangProj
    rw [hcg a, hfg a, smul_smul, smul_smul, ← sub_smul]
    set c : ℝ := (1 / gaugeCurvature selfDualSU2_4 * 16 - p / ZeroNNFrontier.frobSq (gaugeGram selfDualSU2_4) * 4)
    rw [frobInner_smul_left, frobInner_self_eq_frobSq, hfsq_s a]
    have h4 : (4 : ℝ) ≠ 0 := by norm_num
    rw [mul_div_cancel_right₀ c h4, sub_self]
  exact ⟨hskew, hc01, hc12, hc20, hG, hPR, hF, hFhat, hcap, hstat⟩

private lemma thm1_d :
    (∀ a : Fin 2, (gaugeAscentWitness0 a)ᵀ = -gaugeAscentWitness0 a) ∧
    (∀ a : Fin 2, 0 < ZeroNNFrontier.frobSq (gaugeAscentWitness0 a)) ∧
    gaugeCurvature gaugeAscentWitness0 = 2 ∧
    (skewPlane 4 0 2)ᵀ = -skewPlane 4 0 2 ∧
    skewPlane 4 0 2 ≠ 0 ∧
    matComm (skewPlane 4 0 2) (gaugeAscentWitness0 0) ≠ 0 ∧
    (∀ a i j, HasDerivAt (fun s => gaugeAscentCurve s a i j)
      (((1 : ℝ) • gaugeSphericalGrad 1 (gaugeAscentCurve 0) a +
        matComm (skewPlane 4 0 2) (gaugeAscentCurve 0 a)) i j) 0) ∧
    gaugeSphericalGrad 1 (gaugeAscentCurve 0) 0 2 1 = -(9 / 7 : ℝ) ∧
    gaugeSphericalGrad 1 (gaugeAscentCurve 0) 0 ≠ 0 ∧
    HasDerivAt (fun s => normalizedGaugeCapital 1 (gaugeAscentCurve s))
      (1 * normalizedGaugeCapital 1 (gaugeAscentCurve 0) *
        ∑ a : Fin 2, ZeroNNFrontier.frobSq (gaugeSphericalGrad 1 (gaugeAscentCurve 0) a)) 0 ∧
    0 < 1 * normalizedGaugeCapital 1 (gaugeAscentCurve 0) *
      ∑ a : Fin 2, ZeroNNFrontier.frobSq (gaugeSphericalGrad 1 (gaugeAscentCurve 0) a) ∧
    UniversalCoherence.CapitalLegalAt
      (fun s => normalizedGaugeCurv (gaugeAscentCurve s))
      (fun s => (participationRatio (gaugeGram (gaugeAscentCurve s))) ^ (1 : ℝ)) 0 := by
  have h0 : gaugeAscentCurve 0 = gaugeAscentWitness0 := by
    funext a; ext i j; simp [gaugeAscentCurve]
  have hskew : ∀ a : Fin 2, (gaugeAscentWitness0 a)ᵀ = -gaugeAscentWitness0 a := by
    intro a; fin_cases a <;> (ext i j; fin_cases i <;> fin_cases j <;> simp [gaugeAscentWitness0])
  have hf0 : ZeroNNFrontier.frobSq (gaugeAscentWitness0 0) = 2 := by
    unfold ZeroNNFrontier.frobSq; simp [gaugeAscentWitness0, Fin.sum_univ_four]; norm_num
  have hf1 : ZeroNNFrontier.frobSq (gaugeAscentWitness0 1) = 4 := by
    unfold ZeroNNFrontier.frobSq; simp [gaugeAscentWitness0, Fin.sum_univ_four]; norm_num
  have hpos : ∀ a : Fin 2, 0 < ZeroNNFrontier.frobSq (gaugeAscentWitness0 a) := by
    intro a; match a with | 0 => linarith [hf0] | 1 => linarith [hf1]
  have hc01 : matComm (gaugeAscentWitness0 0) (gaugeAscentWitness0 1) = -skewPlane 4 0 2 := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [matComm, gaugeAscentWitness0, skewPlane, Matrix.mul_apply, Fin.sum_univ_four]
  have hF : gaugeCurvature gaugeAscentWitness0 = 2 := by
    unfold gaugeCurvature
    change (1 / 2 : ℝ) * ∑ a : Fin 2, ∑ b : Fin 2,
      ZeroNNFrontier.frobSq (matComm (gaugeAscentWitness0 a) (gaugeAscentWitness0 b)) = 2
    rw [Fin.sum_univ_two]; simp only [Fin.sum_univ_two]
    have h00 : matComm (gaugeAscentWitness0 0) (gaugeAscentWitness0 0) = 0 := by unfold matComm; simp
    have h11 : matComm (gaugeAscentWitness0 1) (gaugeAscentWitness0 1) = 0 := by unfold matComm; simp
    have h10 : matComm (gaugeAscentWitness0 1) (gaugeAscentWitness0 0) = skewPlane 4 0 2 := by
      have ha : matComm (gaugeAscentWitness0 1) (gaugeAscentWitness0 0) =
          -matComm (gaugeAscentWitness0 0) (gaugeAscentWitness0 1) := by unfold matComm; abel
      rw [ha, hc01, neg_neg]
    have hf0m : ZeroNNFrontier.frobSq (0 : Matrix (Fin 4) (Fin 4) ℝ) = 0 := by
      unfold ZeroNNFrontier.frobSq; simp
    have hfe : ZeroNNFrontier.frobSq (skewPlane 4 0 2) = 2 := by
      unfold ZeroNNFrontier.frobSq; simp [skewPlane, Fin.sum_univ_four]; norm_num
    have hfne : ZeroNNFrontier.frobSq (-skewPlane 4 0 2) = 2 := by
      unfold ZeroNNFrontier.frobSq; simp [skewPlane, Fin.sum_univ_four]; norm_num
    rw [h00, h11, hc01, h10, hf0m, hfe, hfne]; norm_num
  have hA : (skewPlane 4 0 2)ᵀ = -skewPlane 4 0 2 := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [skewPlane]
  have hAne : skewPlane 4 0 2 ≠ 0 := by
    intro h; have h20 := congr_fun (congr_fun h 2) 0; simp [skewPlane] at h20
  have hcomm_ne : matComm (skewPlane 4 0 2) (gaugeAscentWitness0 0) ≠ 0 := by
    intro h
    have h12 := congr_fun (congr_fun h 1) 2
    simp [matComm, skewPlane, gaugeAscentWitness0, Matrix.mul_apply] at h12
  have hderiv : ∀ a i j, HasDerivAt (fun s => gaugeAscentCurve s a i j)
      (((1 : ℝ) • gaugeSphericalGrad 1 (gaugeAscentCurve 0) a +
        matComm (skewPlane 4 0 2) (gaugeAscentCurve 0 a)) i j) 0 := by
    intro a i j
    rw [h0]
    have h1 : HasDerivAt
        (fun s : ℝ => gaugeAscentWitness0 a i j +
          s * (gaugeSphericalGrad 1 gaugeAscentWitness0 a i j +
            matComm (skewPlane 4 0 2) (gaugeAscentWitness0 a) i j))
        (gaugeSphericalGrad 1 gaugeAscentWitness0 a i j +
          matComm (skewPlane 4 0 2) (gaugeAscentWitness0 a) i j) 0 := by
      simpa using ((hasDerivAt_id (0 : ℝ)).mul_const _).const_add (gaugeAscentWitness0 a i j)
    simpa [gaugeAscentCurve, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul, mul_add] using h1
  -- Compute exact entry (2, 1) of gaugeSphericalGrad 1 gaugeAscentWitness0 0 = -9/7
  have hGG : gaugeGram gaugeAscentWitness0 = ![![1, 1], ![1, 2]] := by
    ext a b; fin_cases a <;> fin_cases b <;>
      simp [gaugeGram, frobInner, gaugeAscentWitness0, Fin.sum_univ_four] <;> norm_num
  have hfGG : ZeroNNFrontier.frobSq (gaugeGram gaugeAscentWitness0) = 7 := by
    rw [hGG]; unfold ZeroNNFrontier.frobSq; simp [Fin.sum_univ_two]; norm_num
  have hcg0 : gaugeCurvGrad gaugeAscentWitness0 0 =
      (2 : ℝ) • (skewPlane 4 0 1 - skewPlane 4 1 2) := by
    unfold gaugeCurvGrad; rw [Fin.sum_univ_two]
    have h00 : matComm (gaugeAscentWitness0 0) (matComm (gaugeAscentWitness0 0) (gaugeAscentWitness0 0)) = 0 := by
      unfold matComm; simp
    rw [h00, zero_add, hc01]
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [matComm, gaugeAscentWitness0, skewPlane, Matrix.mul_apply, Fin.sum_univ_four]
  have hfg0 : gaugeFrobSqGrad gaugeAscentWitness0 0 =
      (4 : ℝ) • skewPlane 4 0 1 + (2 : ℝ) • skewPlane 4 1 2 := by
    unfold gaugeFrobSqGrad; rw [hGG, Fin.sum_univ_two]
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [gaugeAscentWitness0, skewPlane] <;> norm_num
  have hentry : gaugeSphericalGrad 1 (gaugeAscentCurve 0) 0 2 1 = -(9 / 7 : ℝ) := by
    rw [h0]
    unfold gaugeSphericalGrad matTangProj
    rw [hF, hfGG, hcg0, hfg0, hf0]
    have h0_21 : gaugeAscentWitness0 0 2 1 = 0 := by simp [gaugeAscentWitness0]
    simp [Matrix.sub_apply, Matrix.smul_apply, skewPlane, h0_21]
    norm_num
  have hgne : gaugeSphericalGrad 1 (gaugeAscentCurve 0) 0 ≠ 0 := by
    intro h
    have h21 := congr_fun (congr_fun h 2) 1
    rw [hentry] at h21
    norm_num at h21
  have hskew0 : ∀ a : Fin 2, (gaugeAscentCurve 0 a)ᵀ = -gaugeAscentCurve 0 a := by
    rw [h0]; exact hskew
  have hpos0 : ∀ a : Fin 2, 0 < ZeroNNFrontier.frobSq (gaugeAscentCurve 0 a) := by
    rw [h0]; exact hpos
  have hFpos0 : 0 < gaugeCurvature (gaugeAscentCurve 0) := by
    rw [h0, hF]; norm_num
  have h1b := thm1_b 1 1 (skewPlane 4 0 2) hA gaugeAscentCurve 0 (by decide) hskew0 hpos0 hFpos0 hderiv
  have hC_deriv := h1b.2.2.2.2.2.1
  have hflux_pos : 0 < 1 * normalizedGaugeCapital 1 (gaugeAscentCurve 0) *
      ∑ a : Fin 2, ZeroNNFrontier.frobSq (gaugeSphericalGrad 1 (gaugeAscentCurve 0) a) :=
    (h1b.2.2.2.2.2.2.2.1 (by norm_num)).mpr ⟨0, hgne⟩
  have hlegal := h1b.2.2.2.2.2.2.2.2 (by norm_num)
  exact ⟨hskew, hpos, hF, hA, hAne, hcomm_ne, hderiv, hentry, hgne, hC_deriv, hflux_pos, hlegal⟩

/-- **THEOREM 1 (`root := .mathematics`):**
Gauge-Sector Yang–Mills Metriplectic Ascent & Platonic Self-Dual `su(2)_L ⊂ so(4)` Crystal:
1. **(1a) Lie-Algebra Closure & Sphere Tangency:** `gaugeSphericalGrad p Ω a` is skew-symmetric
   (`∈ so(D)`) and Frobenius-orthogonal to `Ω a` whenever every `Ω a` is skew-symmetric with
   `0 < frobSq (Ω a)`.
2. **(1b) Exact Gauge-Sector Gradient+Transport Split & Direct Gauge Intelligence Flux:** Along
   the spherical log-gradient flow `Ω̇_a(t) = η • gaugeSphericalGrad p (Ω t) a + [A, Ω_a(t)]`
   (`Aᵀ = -A`, `0 < M`, skew positive-norm `Ω t`, `0 < gaugeCurvature (Ω t)`), proves exact
   Frobenius norm & trace conservation, zero leakage of `A` into gauge Gram derivatives,
   `d/dt log Ĉ_p^gauge = η ∑ ‖G_a‖_F²`, strict positivity `0 < Ĉ_p^gauge`, direct Gauge
   Intelligence Flux `dĈ_p^gauge/dt = η Ĉ_p^gauge ∑ ‖G_a‖_F² ≥ 0` (`0 ≤ η`; for `0 < η`, strictly
   `> 0` iff `∃ a, G_a ≠ 0`), and `UniversalCoherence.CapitalLegalAt` along this flow for `0 ≤ η`.
3. **(1c) Platonic Gauge Crystal (`selfDualSU2_4 ⊂ so(4)`):** Proves skew-symmetry, exact `su(2)`
   commutation relations, `gaugeGram = 2 • 1`, `PR = 3`, `F = 48`, `F̂ = 4/3`,
   `Ĉ_p^gauge = (4/3) · 3^p`, and exact stationary equilibrium `∀ p a, gaugeSphericalGrad p _ a = 0`.
4. **(1d) Concrete Strict-Ascent Witness (`M = 2, D = 4, A = skewPlane 4 0 2 ≠ 0`):** Proves
   `[A, Ω₀] ≠ 0`, `G₀(2,1) = -9/7 ≠ 0`, direct `HasDerivAt` for `normalizedGaugeCapital 1`,
   `0 < dĈ_1^gauge/dt`, and `UniversalCoherence.CapitalLegalAt` along linear tangent curve
   `gaugeAscentCurve` at `t = 0`. -/
theorem gaugeSector_metriplectic_ascent_and_selfDual_su2_crystal :
    -- (1a) Lie-algebra closure & Frobenius-sphere tangency
    (∀ {M D : ℕ} (p : ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ),
        (∀ a, (Ω a)ᵀ = -(Ω a)) →
        (∀ a, 0 < ZeroNNFrontier.frobSq (Ω a)) →
        ∀ a : Fin M,
          (gaugeSphericalGrad p Ω a)ᵀ = -gaugeSphericalGrad p Ω a ∧
          frobInner (gaugeSphericalGrad p Ω a) (Ω a) = 0) ∧
    -- (1b) Exact Gauge-Sector Metriplectic Split, Direct Intelligence Flux, & CapitalLegalAt
    (∀ {M D : ℕ} (p η : ℝ) (A : Matrix (Fin D) (Fin D) ℝ), Aᵀ = -A →
        ∀ (Ω : ℝ → Fin M → Matrix (Fin D) (Fin D) ℝ) (t : ℝ),
          (0 < M) →
          (∀ a, (Ω t a)ᵀ = -(Ω t a)) →
          (∀ a, 0 < ZeroNNFrontier.frobSq (Ω t a)) →
          (0 < gaugeCurvature (Ω t)) →
          (∀ a i j, HasDerivAt (fun s => Ω s a i j)
            ((η • gaugeSphericalGrad p (Ω t) a + matComm A (Ω t a)) i j) t) →
          (∀ a, HasDerivAt (fun s => ZeroNNFrontier.frobSq (Ω s a)) 0 t) ∧
          HasDerivAt (fun s => Matrix.trace (gaugeGram (Ω s))) 0 t ∧
          (∀ a b, HasDerivAt (fun s => gaugeGram (Ω s) a b)
            ((η / 2 : ℝ) * (frobInner (gaugeSphericalGrad p (Ω t) a) (Ω t b) +
              frobInner (Ω t a) (gaugeSphericalGrad p (Ω t) b))) t) ∧
          HasDerivAt (fun s => Real.log (normalizedGaugeCapital p (Ω s)))
            (η * ∑ a : Fin M, ZeroNNFrontier.frobSq (gaugeSphericalGrad p (Ω t) a)) t ∧
          0 < normalizedGaugeCapital p (Ω t) ∧
          HasDerivAt (fun s => normalizedGaugeCapital p (Ω s))
            (η * normalizedGaugeCapital p (Ω t) *
              ∑ a : Fin M, ZeroNNFrontier.frobSq (gaugeSphericalGrad p (Ω t) a)) t ∧
          (0 ≤ η → 0 ≤ η * normalizedGaugeCapital p (Ω t) *
              ∑ a : Fin M, ZeroNNFrontier.frobSq (gaugeSphericalGrad p (Ω t) a)) ∧
          (0 < η → (0 < η * normalizedGaugeCapital p (Ω t) *
              ∑ a : Fin M, ZeroNNFrontier.frobSq (gaugeSphericalGrad p (Ω t) a) ↔
            ∃ a : Fin M, gaugeSphericalGrad p (Ω t) a ≠ 0)) ∧
          (0 ≤ η → UniversalCoherence.CapitalLegalAt
            (fun s => normalizedGaugeCurv (Ω s))
            (fun s => (participationRatio (gaugeGram (Ω s))) ^ p) t)) ∧
    -- (1c) Platonic Self-Dual su(2)_L ⊂ so(4) Gauge Crystal Equilibrium
    ((∀ a : Fin 3, (selfDualSU2_4 a)ᵀ = -selfDualSU2_4 a) ∧
      matComm (selfDualSU2_4 0) (selfDualSU2_4 1) = (2 : ℝ) • selfDualSU2_4 2 ∧
      matComm (selfDualSU2_4 1) (selfDualSU2_4 2) = (2 : ℝ) • selfDualSU2_4 0 ∧
      matComm (selfDualSU2_4 2) (selfDualSU2_4 0) = (2 : ℝ) • selfDualSU2_4 1 ∧
      gaugeGram selfDualSU2_4 = (2 : ℝ) • (1 : Matrix (Fin 3) (Fin 3) ℝ) ∧
      participationRatio (gaugeGram selfDualSU2_4) = 3 ∧
      gaugeCurvature selfDualSU2_4 = 48 ∧
      normalizedGaugeCurv selfDualSU2_4 = 4 / 3 ∧
      (∀ p : ℝ, normalizedGaugeCapital p selfDualSU2_4 = (4 / 3 : ℝ) * (3 : ℝ) ^ p) ∧
      (∀ (p : ℝ) (a : Fin 3), gaugeSphericalGrad p selfDualSU2_4 a = 0)) ∧
    -- (1d) Concrete Non-Abelian Strict-Ascent Witness (M = 2, D = 4, A = skewPlane 4 0 2 ≠ 0)
    ((∀ a : Fin 2, (gaugeAscentWitness0 a)ᵀ = -gaugeAscentWitness0 a) ∧
      (∀ a : Fin 2, 0 < ZeroNNFrontier.frobSq (gaugeAscentWitness0 a)) ∧
      gaugeCurvature gaugeAscentWitness0 = 2 ∧
      (skewPlane 4 0 2)ᵀ = -skewPlane 4 0 2 ∧
      skewPlane 4 0 2 ≠ 0 ∧
      matComm (skewPlane 4 0 2) (gaugeAscentWitness0 0) ≠ 0 ∧
      (∀ a i j, HasDerivAt (fun s => gaugeAscentCurve s a i j)
        (((1 : ℝ) • gaugeSphericalGrad 1 (gaugeAscentCurve 0) a +
          matComm (skewPlane 4 0 2) (gaugeAscentCurve 0 a)) i j) 0) ∧
      gaugeSphericalGrad 1 (gaugeAscentCurve 0) 0 2 1 = -(9 / 7 : ℝ) ∧
      gaugeSphericalGrad 1 (gaugeAscentCurve 0) 0 ≠ 0 ∧
      HasDerivAt (fun s => normalizedGaugeCapital 1 (gaugeAscentCurve s))
        (1 * normalizedGaugeCapital 1 (gaugeAscentCurve 0) *
          ∑ a : Fin 2, ZeroNNFrontier.frobSq (gaugeSphericalGrad 1 (gaugeAscentCurve 0) a)) 0 ∧
      0 < 1 * normalizedGaugeCapital 1 (gaugeAscentCurve 0) *
        ∑ a : Fin 2, ZeroNNFrontier.frobSq (gaugeSphericalGrad 1 (gaugeAscentCurve 0) a) ∧
      UniversalCoherence.CapitalLegalAt
        (fun s => normalizedGaugeCurv (gaugeAscentCurve s))
        (fun s => (participationRatio (gaugeGram (gaugeAscentCurve s))) ^ (1 : ℝ)) 0) :=
  ⟨thm1_a, thm1_b, thm1_c, thm1_d⟩

/-! ## Theorem 2: Unified Space ⊕ Gauge Metriplectic Dynamical Ascent Law -/

private lemma dot_curve_hasDerivAt {D : ℕ}
    (u v : ℝ → Fin D → ℝ) (u' v' : Fin D → ℝ) (t : ℝ)
    (hu : ∀ k, HasDerivAt (fun s => u s k) (u' k) t)
    (hv : ∀ k, HasDerivAt (fun s => v s k) (v' k) t) :
    HasDerivAt (fun s => dot (u s) (v s)) (dot u' (v t) + dot (u t) v') t := by
  unfold dot
  have hs := HasDerivAt.fun_sum (u := Finset.univ)
    (A := fun k s => u s k * v s k) (A' := fun k => u' k * v t k + u t k * v' k)
    (fun k _ => (hu k).fun_mul (hv k))
  convert hs using 1
  rw [Finset.sum_add_distrib]

private lemma dot_skew_cancel {D : ℕ} {A : Matrix (Fin D) (Fin D) ℝ} (hA : Aᵀ = -A)
    (u v : Fin D → ℝ) :
    dot (A *ᵥ u) v + dot u (A *ᵥ v) = 0 := by
  have hAij : ∀ i j : Fin D, A j i = -A i j := fun i j => by
    have h := congr_fun (congr_fun hA i) j
    simpa [Matrix.transpose_apply] using h
  unfold dot
  simp only [Matrix.mulVec, dotProduct]
  have h1 : ∑ i : Fin D, (∑ j : Fin D, A i j * u j) * v i =
      ∑ i : Fin D, ∑ j : Fin D, A i j * u j * v i :=
    Finset.sum_congr rfl fun i _ => Finset.sum_mul _ _ _
  have h2 : ∑ i : Fin D, u i * ∑ j : Fin D, A i j * v j =
      -(∑ i : Fin D, ∑ j : Fin D, A i j * u j * v i) := by
    have hL : ∑ i : Fin D, u i * ∑ j : Fin D, A i j * v j =
        ∑ i : Fin D, ∑ j : Fin D, u i * (A i j * v j) :=
      Finset.sum_congr rfl fun i _ => Finset.mul_sum _ _ _
    rw [hL, Finset.sum_comm, ← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [hAij i j]; ring
  rw [h1, h2, add_neg_cancel]

private lemma dot_self_tangProj {D : ℕ} {u : Fin D → ℝ} (hu : normSq u = 1) (v : Fin D → ℝ) :
    dot u (tangProj u v) = 0 := by
  have hcomm : dot v u = dot u v := by
    unfold dot; exact Finset.sum_congr rfl fun k _ => mul_comm _ _
  unfold tangProj dot
  have hsp : ∑ k : Fin D, u k * (v k - dot v u * u k) =
      ∑ k : Fin D, u k * v k - dot v u * ∑ k : Fin D, u k * u k := by
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun k _ => by ring
  change ∑ k : Fin D, u k * (v k - dot v u * u k) = 0
  rw [hsp]
  change dot u v - dot v u * normSq u = 0
  rw [hcomm, hu, mul_one, sub_self]

private lemma dot_tangProj_eq_normSq {D : ℕ} {u : Fin D → ℝ} (hu : normSq u = 1) (v : Fin D → ℝ) :
    dot (tangProj u v) v = normSq (tangProj u v) := by
  have hde : ∀ k : Fin D, v k = tangProj u v k + dot v u * u k := fun k => by
    unfold tangProj; ring
  have horth : dot (tangProj u v) u = 0 := by
    have h1 : dot (tangProj u v) u = dot u (tangProj u v) := by
      unfold dot; exact Finset.sum_congr rfl fun k _ => mul_comm _ _
    rw [h1]; exact dot_self_tangProj hu v
  unfold normSq dot
  have hsub : ∑ k : Fin D, tangProj u v k * v k =
      ∑ k : Fin D, tangProj u v k * tangProj u v k + dot v u * ∑ k : Fin D, tangProj u v k * u k := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun k _ => by rw [hde k]; ring
  rw [hsub]
  change ∑ k : Fin D, tangProj u v k * tangProj u v k + dot v u * dot (tangProj u v) u = _
  rw [horth, mul_zero, add_zero]

private lemma trace_directSumDensity' {N M : ℕ} (lam : ℝ)
    (G_S : Matrix (Fin N) (Fin N) ℝ) (G_G : Matrix (Fin M) (Fin M) ℝ) :
    Matrix.trace (directSumDensity lam G_S G_G) =
      (1 - lam) * ((1 / Matrix.trace G_S) * Matrix.trace G_S) +
      lam * ((1 / Matrix.trace G_G) * Matrix.trace G_G) := by
  have hL : Matrix.trace (directSumDensity lam G_S G_G) =
      ∑ x : Fin N, directSumDensity lam G_S G_G (Fin.castAdd M x) (Fin.castAdd M x) +
      ∑ y : Fin M, directSumDensity lam G_S G_G (Fin.natAdd N y) (Fin.natAdd N y) := by
    rw [Matrix.trace, Fin.sum_univ_add]; rfl
  rw [hL]
  congr 1
  · have h1 : ∑ x : Fin N, directSumDensity lam G_S G_G (Fin.castAdd M x) (Fin.castAdd M x) =
        ∑ x : Fin N, (1 - lam) * ((1 / Matrix.trace G_S) * G_S x x) := by
      refine Finset.sum_congr rfl fun x _ => by simp [directSumDensity, normalizedGram]
    rw [h1, ← Finset.mul_sum, ← Finset.mul_sum]; rfl
  · have h2 : ∑ y : Fin M, directSumDensity lam G_S G_G (Fin.natAdd N y) (Fin.natAdd N y) =
        ∑ y : Fin M, lam * ((1 / Matrix.trace G_G) * G_G y y) := by
      refine Finset.sum_congr rfl fun y _ => by
        have hy : ¬ (N + y.val < N) := by omega
        simp [directSumDensity, normalizedGram, hy]
    rw [h2, ← Finset.mul_sum, ← Finset.mul_sum]; rfl

private lemma frobSq_directSumDensity' {N M : ℕ} (lam : ℝ)
    (G_S : Matrix (Fin N) (Fin N) ℝ) (G_G : Matrix (Fin M) (Fin M) ℝ) :
    ZeroNNFrontier.frobSq (directSumDensity lam G_S G_G) =
      (1 - lam) ^ 2 * ((1 / Matrix.trace G_S) ^ 2 * ZeroNNFrontier.frobSq G_S) +
      lam ^ 2 * ((1 / Matrix.trace G_G) ^ 2 * ZeroNNFrontier.frobSq G_G) := by
  unfold ZeroNNFrontier.frobSq
  rw [Fin.sum_univ_add]
  congr 1
  · rw [Finset.mul_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun x _ => ?_
    rw [Fin.sum_univ_add]
    have hright : ∑ y : Fin M, (directSumDensity lam G_S G_G (Fin.castAdd M x) (Fin.natAdd N y)) ^ 2 = 0 :=
      Finset.sum_eq_zero fun y _ => by simp [directSumDensity]
    rw [hright, add_zero, Finset.mul_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun x' _ => by
      simp [directSumDensity, normalizedGram]; ring
  · rw [Finset.mul_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun y _ => ?_
    rw [Fin.sum_univ_add]
    have hy : ¬ (N + y.val < N) := by omega
    have hleft : ∑ x : Fin N, (directSumDensity lam G_S G_G (Fin.natAdd N y) (Fin.castAdd M x)) ^ 2 = 0 :=
      Finset.sum_eq_zero fun x _ => by simp [directSumDensity, hy]
    rw [hleft, zero_add, Finset.mul_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun y' _ => by
      have hy' : ¬ (N + y'.val < N) := by omega
      simp [directSumDensity, normalizedGram, hy, hy']; ring

private lemma thm2_a :
    ∀ {N M D : ℕ} (p γ η_S η_G : ℝ) (K : Matrix (Fin N) (Fin N) ℝ), Kᵀ = K →
      ∀ (A : Matrix (Fin D) (Fin D) ℝ), Aᵀ = -A →
      ∀ (z : ℝ → Fin N → Fin D → ℝ) (Ω : ℝ → Fin M → Matrix (Fin D) (Fin D) ℝ) (t : ℝ),
        (0 < N) → (0 < M) →
        (∀ i, normSq (z t i) = 1) →
        (0 < alignmentObservable K (z t)) →
        (∀ a, (Ω t a)ᵀ = -(Ω t a)) →
        (∀ a, 0 < ZeroNNFrontier.frobSq (Ω t a)) →
        (0 < gaugeCurvature (Ω t)) →
        (∀ i k, HasDerivAt (fun s => z s i k)
          (η_S * capSphericalGrad p K (z t) i k + (A *ᵥ z t i) k) t) →
        (∀ a i j, HasDerivAt (fun s => Ω s a i j)
          ((η_G • gaugeSphericalGrad p (Ω t) a + matComm A (Ω t a)) i j) t) →
        HasDerivAt (fun s => coupledSectorSumCapital p γ K (z s) (Ω s))
          (η_S * normalizedSpatialCapital p K (z t) *
              ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i) +
            γ * (η_G * normalizedGaugeCapital p (Ω t) *
              ∑ a : Fin M, ZeroNNFrontier.frobSq (gaugeSphericalGrad p (Ω t) a))) t ∧
        (0 ≤ η_S → 0 ≤ η_G → 0 ≤ γ →
          0 ≤ η_S * normalizedSpatialCapital p K (z t) *
                ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i) +
              γ * (η_G * normalizedGaugeCapital p (Ω t) *
                ∑ a : Fin M, ZeroNNFrontier.frobSq (gaugeSphericalGrad p (Ω t) a))) ∧
        (0 < η_S → 0 < η_G → 0 < γ →
          (0 < η_S * normalizedSpatialCapital p K (z t) *
                ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i) +
              γ * (η_G * normalizedGaugeCapital p (Ω t) *
                ∑ a : Fin M, ZeroNNFrontier.frobSq (gaugeSphericalGrad p (Ω t) a)) ↔
            (∃ i : Fin N, capSphericalGrad p K (z t) i ≠ 0) ∨
            (∃ a : Fin M, gaugeSphericalGrad p (Ω t) a ≠ 0))) := by
  intro N M D p γ η_S η_G K hKsym A hA z Ω t hN hM hunit hIpos hskew hpos hFpos hz hΩ
  have h1d := coherenceCapital_gauge_invariance_and_metriplectic_split.2.2.2.1
    p η_S K hKsym A hA z t hN hunit hIpos hz
  have hG1b := thm1_b p η_G A hA Ω t hM hskew hpos hFpos hΩ
  -- Spatial normalized capital derivative = (1 / N) * d(spectralCoherenceCapital)/dt since d(tr G_S)/dt = 0!
  have htrS : Matrix.trace (gramMatrix (z t)) = (N : ℝ) := by
    simp only [Matrix.trace, Matrix.diag_apply, gramMatrix, Matrix.of_apply]
    change ∑ i : Fin N, normSq (z t i) = (N : ℝ)
    simp [hunit]
  have hNpos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
  have htrS_d : HasDerivAt (fun s => Matrix.trace (gramMatrix (z s))) 0 t := by
    simp only [Matrix.trace, Matrix.diag_apply, gramMatrix, Matrix.of_apply]
    have hs := HasDerivAt.fun_sum (u := Finset.univ)
      (A := fun i s => dot (z s i) (z s i)) (A' := fun _ => (0 : ℝ))
      (fun i _ => h1d.1 i)
    simpa using hs
  have hCS_eq : ∀ s, normalizedSpatialCapital p K (z s) =
      spectralCoherenceCapital p K (z s) / Matrix.trace (gramMatrix (z s)) := fun s => by
    unfold normalizedSpatialCapital normalizedSpatialAlignment spectralCoherenceCapital capital
    ring
  have hCS_d : HasDerivAt (fun s => normalizedSpatialCapital p K (z s))
      (η_S * normalizedSpatialCapital p K (z t) *
        ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i)) t := by
    have hfun : (fun s => normalizedSpatialCapital p K (z s)) =
        fun s => spectralCoherenceCapital p K (z s) / Matrix.trace (gramMatrix (z s)) :=
      funext hCS_eq
    rw [hfun]
    have hq := h1d.2.2.2.2.1.fun_div htrS_d (by rw [htrS]; exact hNpos.ne')
    convert hq using 1
    rw [hCS_eq t, htrS]
    field_simp [hNpos.ne']
    ring
  have hCG_d := hG1b.2.2.2.2.2.1
  have hsum_d : HasDerivAt (fun s => coupledSectorSumCapital p γ K (z s) (Ω s))
      (η_S * normalizedSpatialCapital p K (z t) *
          ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i) +
        γ * (η_G * normalizedGaugeCapital p (Ω t) *
          ∑ a : Fin M, ZeroNNFrontier.frobSq (gaugeSphericalGrad p (Ω t) a))) t := by
    unfold coupledSectorSumCapital
    exact hCS_d.fun_add (hCG_d.const_mul γ)
  have hCS_pos : 0 < normalizedSpatialCapital p K (z t) := by
    rw [hCS_eq t, htrS]; exact div_pos h1d.2.2.2.1 hNpos
  have hCG_pos : 0 < normalizedGaugeCapital p (Ω t) := hG1b.2.2.2.2.1
  have hS_nn : 0 ≤ ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i) :=
    Finset.sum_nonneg fun i _ => by unfold normSq dot; exact Finset.sum_nonneg fun k _ => mul_self_nonneg _
  have hG_nn : 0 ≤ ∑ a : Fin M, ZeroNNFrontier.frobSq (gaugeSphericalGrad p (Ω t) a) :=
    Finset.sum_nonneg fun a _ => frobSq_nonneg' _
  refine ⟨hsum_d, ?_, ?_⟩
  · intro hηS hηG hγ
    exact add_nonneg (mul_nonneg (mul_nonneg hηS hCS_pos.le) hS_nn)
      (mul_nonneg hγ (mul_nonneg (mul_nonneg hηG hCG_pos.le) hG_nn))
  · intro hηS hηG hγ
    have hS_term_nn : 0 ≤ η_S * normalizedSpatialCapital p K (z t) *
        ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i) :=
      mul_nonneg (mul_nonneg hηS.le hCS_pos.le) hS_nn
    have hG_term_nn : 0 ≤ γ * (η_G * normalizedGaugeCapital p (Ω t) *
        ∑ a : Fin M, ZeroNNFrontier.frobSq (gaugeSphericalGrad p (Ω t) a)) :=
      mul_nonneg hγ.le (mul_nonneg (mul_nonneg hηG.le hCG_pos.le) hG_nn)
    have hS_iff : 0 < η_S * normalizedSpatialCapital p K (z t) *
        ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i) ↔
        ∃ i : Fin N, capSphericalGrad p K (z t) i ≠ 0 := by
      have h1 := h1d.2.2.2.2.2.2.1 hηS
      have hheq : η_S * normalizedSpatialCapital p K (z t) *
          ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i) =
        (η_S * spectralCoherenceCapital p K (z t) *
          ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i)) / (N : ℝ) := by
        rw [hCS_eq t, htrS]; ring
      rw [hheq, div_pos_iff_of_pos_right hNpos]
      exact h1
    have hG_iff : 0 < γ * (η_G * normalizedGaugeCapital p (Ω t) *
        ∑ a : Fin M, ZeroNNFrontier.frobSq (gaugeSphericalGrad p (Ω t) a)) ↔
        ∃ a : Fin M, gaugeSphericalGrad p (Ω t) a ≠ 0 := by
      rw [mul_pos_iff_of_pos_left hγ]
      exact hG1b.2.2.2.2.2.2.2.1 hηG
    constructor
    · intro hpos_tot
      by_cases hSp : 0 < η_S * normalizedSpatialCapital p K (z t) *
          ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i)
      · exact Or.inl (hS_iff.mp hSp)
      · exact Or.inr (hG_iff.mp (by linarith))
    · rintro (hS | hG)
      · linarith [hS_iff.mpr hS]
      · linarith [hG_iff.mpr hG]

private lemma thm2_b :
    ∀ {N M D : ℕ} (p lam η : ℝ) (K : Matrix (Fin N) (Fin N) ℝ), Kᵀ = K →
      ∀ (A : Matrix (Fin D) (Fin D) ℝ), Aᵀ = -A →
      ∀ (z : ℝ → Fin N → Fin D → ℝ) (Ω : ℝ → Fin M → Matrix (Fin D) (Fin D) ℝ) (t : ℝ),
        (0 < N) → (0 < M) →
        (∀ i, normSq (z t i) = 1) →
        (∀ a, (Ω t a)ᵀ = -(Ω t a)) →
        (∀ a, 0 < ZeroNNFrontier.frobSq (Ω t a)) →
        (0 < unifiedInteraction lam K (z t) (Ω t)) →
        (∀ i k, HasDerivAt (fun s => z s i k)
          (η * unifiedSpaceGrad p lam K (z t) (Ω t) i k + (A *ᵥ z t i) k) t) →
        (∀ a i j, HasDerivAt (fun s => Ω s a i j)
          ((η • unifiedGaugeGrad p lam K (z t) (Ω t) a + matComm A (Ω t a)) i j) t) →
        (∀ a, (unifiedGaugeGrad p lam K (z t) (Ω t) a)ᵀ =
          -unifiedGaugeGrad p lam K (z t) (Ω t) a) ∧
        (∀ i, HasDerivAt (fun s => normSq (z s i)) 0 t) ∧
        (∀ a, HasDerivAt (fun s => ZeroNNFrontier.frobSq (Ω s a)) 0 t) ∧
        HasDerivAt (fun s => Real.log (unifiedCoherenceCapital p lam K (z s) (Ω s)))
          (η * (∑ i : Fin N, normSq (unifiedSpaceGrad p lam K (z t) (Ω t) i) +
            ∑ a : Fin M, ZeroNNFrontier.frobSq (unifiedGaugeGrad p lam K (z t) (Ω t) a))) t ∧
        0 < unifiedCoherenceCapital p lam K (z t) (Ω t) ∧
        HasDerivAt (fun s => unifiedCoherenceCapital p lam K (z s) (Ω s))
          (η * unifiedCoherenceCapital p lam K (z t) (Ω t) *
            (∑ i : Fin N, normSq (unifiedSpaceGrad p lam K (z t) (Ω t) i) +
              ∑ a : Fin M, ZeroNNFrontier.frobSq (unifiedGaugeGrad p lam K (z t) (Ω t) a))) t ∧
        (0 ≤ η → 0 ≤ η * unifiedCoherenceCapital p lam K (z t) (Ω t) *
            (∑ i : Fin N, normSq (unifiedSpaceGrad p lam K (z t) (Ω t) i) +
              ∑ a : Fin M, ZeroNNFrontier.frobSq (unifiedGaugeGrad p lam K (z t) (Ω t) a))) ∧
        (0 < η → (0 < η * unifiedCoherenceCapital p lam K (z t) (Ω t) *
            (∑ i : Fin N, normSq (unifiedSpaceGrad p lam K (z t) (Ω t) i) +
              ∑ a : Fin M, ZeroNNFrontier.frobSq (unifiedGaugeGrad p lam K (z t) (Ω t) a)) ↔
          (∃ i : Fin N, unifiedSpaceGrad p lam K (z t) (Ω t) i ≠ 0) ∨
          (∃ a : Fin M, unifiedGaugeGrad p lam K (z t) (Ω t) a ≠ 0))) ∧
        (0 ≤ η → UniversalCoherence.CapitalLegalAt
          (fun s => unifiedInteraction lam K (z s) (Ω s))
          (fun s => (participationRatio (directSumDensity lam (gramMatrix (z s)) (gaugeGram (Ω s)))) ^ p) t) := by
  intro N M D p lam η K hKsym A hA z Ω t hN hM hunit hskew hpos hItot_pos hz hΩ
  let gS := unifiedSpaceGrad p lam K (z t) (Ω t)
  let gG := unifiedGaugeGrad p lam K (z t) (Ω t)
  let V : Fin M → Matrix (Fin D) (Fin D) ℝ := fun a => η • gG a + matComm A (Ω t a)
  -- Skew-symmetry & tangency of gG and gS
  have hgG_skew : ∀ a, (gG a)ᵀ = -gG a := fun a => by
    unfold gG unifiedGaugeGrad
    refine matTangProj_skew (hskew a) ?_
    rw [Matrix.transpose_sub, Matrix.transpose_smul, Matrix.transpose_smul,
      gaugeCurvGrad_skew hskew a, gaugeFrobSqGrad_skew hskew a]
    simp only [smul_neg, sub_neg_eq_add]; abel
  have hgG_orth : ∀ a, frobInner (gG a) (Ω t a) = 0 := fun a => matTangProj_orth (hpos a).ne' _
  have hgS_orth : ∀ i, dot (z t i) (gS i) = 0 := fun i => dot_self_tangProj (hunit i) _
  -- Positivity of traces, frobSqs, D_tot, PR, and unifiedCoherenceCapital
  have hNpos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
  have htrS : Matrix.trace (gramMatrix (z t)) = (N : ℝ) := by
    simp only [Matrix.trace, Matrix.diag_apply, gramMatrix, Matrix.of_apply]
    change ∑ i : Fin N, normSq (z t i) = (N : ℝ); simp [hunit]
  have htrS_pos : 0 < Matrix.trace (gramMatrix (z t)) := by rw [htrS]; exact hNpos
  have hfS_pos : 0 < ZeroNNFrontier.frobSq (gramMatrix (z t)) := by
    have hi0 : Fin N := ⟨0, hN⟩
    unfold ZeroNNFrontier.frobSq
    have h1 : (gramMatrix (z t) hi0 hi0) ^ 2 ≤ ∑ j : Fin N, (gramMatrix (z t) hi0 j) ^ 2 :=
      Finset.single_le_sum (f := fun j => (gramMatrix (z t) hi0 j) ^ 2)
        (fun j _ => sq_nonneg _) (Finset.mem_univ hi0)
    have h2 : ∑ j : Fin N, (gramMatrix (z t) hi0 j) ^ 2 ≤
        ∑ i : Fin N, ∑ j : Fin N, (gramMatrix (z t) i j) ^ 2 :=
      Finset.single_le_sum (f := fun i => ∑ j : Fin N, (gramMatrix (z t) i j) ^ 2)
        (fun i _ => Finset.sum_nonneg fun j _ => sq_nonneg _) (Finset.mem_univ hi0)
    have hd1 : gramMatrix (z t) hi0 hi0 = 1 := by
      unfold gramMatrix; simp only [Matrix.of_apply]; exact hunit hi0
    rw [hd1, one_pow] at h1; linarith
  have htrG_pos : 0 < Matrix.trace (gaugeGram (Ω t)) := by
    have ha0 : Fin M := ⟨0, hM⟩
    have hd : ∀ a : Fin M, 0 < gaugeGram (Ω t) a a := fun a => by
      unfold gaugeGram; simp only [Matrix.of_apply, frobInner_self_eq_frobSq]; linarith [hpos a]
    simp only [Matrix.trace, Matrix.diag_apply]
    have hle : gaugeGram (Ω t) ha0 ha0 ≤ ∑ a : Fin M, gaugeGram (Ω t) a a :=
      Finset.single_le_sum (f := fun a => gaugeGram (Ω t) a a)
        (fun a _ => (hd a).le) (Finset.mem_univ ha0)
    linarith [hd ha0]
  have hfG_pos : 0 < ZeroNNFrontier.frobSq (gaugeGram (Ω t)) := by
    have ha0 : Fin M := ⟨0, hM⟩
    have hd0 : 0 < gaugeGram (Ω t) ha0 ha0 := by
      unfold gaugeGram; simp only [Matrix.of_apply, frobInner_self_eq_frobSq]; linarith [hpos ha0]
    unfold ZeroNNFrontier.frobSq
    have h1 : (gaugeGram (Ω t) ha0 ha0) ^ 2 ≤ ∑ b : Fin M, (gaugeGram (Ω t) ha0 b) ^ 2 :=
      Finset.single_le_sum (f := fun b => (gaugeGram (Ω t) ha0 b) ^ 2)
        (fun b _ => sq_nonneg _) (Finset.mem_univ ha0)
    have h2 : ∑ b : Fin M, (gaugeGram (Ω t) ha0 b) ^ 2 ≤
        ∑ a : Fin M, ∑ b : Fin M, (gaugeGram (Ω t) a b) ^ 2 :=
      Finset.single_le_sum (f := fun a => ∑ b : Fin M, (gaugeGram (Ω t) a b) ^ 2)
        (fun a _ => Finset.sum_nonneg fun b _ => sq_nonneg _) (Finset.mem_univ ha0)
    have hsq : 0 < (gaugeGram (Ω t) ha0 ha0) ^ 2 := sq_pos_of_pos hd0
    linarith
  have htrD1 : Matrix.trace (directSumDensity lam (gramMatrix (z t)) (gaugeGram (Ω t))) = 1 := by
    rw [trace_directSumDensity']; field_simp [htrS_pos.ne', htrG_pos.ne']; ring
  have hDtot_pos : 0 < ZeroNNFrontier.frobSq (directSumDensity lam (gramMatrix (z t)) (gaugeGram (Ω t))) := by
    rw [frobSq_directSumDensity']
    by_cases hl0 : lam = 0
    · subst hl0; simp only [sub_zero, one_pow, zero_pow (by decide : 2 ≠ 0), zero_mul, add_zero, one_mul]
      positivity
    · have h1 : 0 ≤ (1 - lam) ^ 2 * ((1 / Matrix.trace (gramMatrix (z t))) ^ 2 *
          ZeroNNFrontier.frobSq (gramMatrix (z t))) := by positivity
      have h2 : 0 < lam ^ 2 * ((1 / Matrix.trace (gaugeGram (Ω t))) ^ 2 *
          ZeroNNFrontier.frobSq (gaugeGram (Ω t))) :=
        mul_pos (sq_pos_of_ne_zero hl0) (mul_pos (sq_pos_of_pos (div_pos zero_lt_one htrG_pos)) hfG_pos)
      linarith
  have hPRD_pos : 0 < participationRatio (directSumDensity lam (gramMatrix (z t)) (gaugeGram (Ω t))) := by
    unfold participationRatio; rw [htrD1, one_pow]; exact div_pos zero_lt_one hDtot_pos
  have hCuni_pos : 0 < unifiedCoherenceCapital p lam K (z t) (Ω t) := by
    unfold unifiedCoherenceCapital capital
    exact mul_pos hItot_pos (Real.rpow_pos_of_pos hPRD_pos p)
  -- Spatial Gram, alignment, frobSq, and norm derivatives (A cancels identically!)
  have hdotS : ∀ i j : Fin N,
      HasDerivAt (fun s => dot (z s i) (z s j))
        (η * dot (gS i) (z t j) + η * dot (z t i) (gS j)) t := by
    intro i j
    have hd := dot_curve_hasDerivAt (fun s => z s i) (fun s => z s j)
      (fun k => η * gS i k + (A *ᵥ z t i) k) (fun k => η * gS j k + (A *ᵥ z t j) k) t (hz i) (hz j)
    convert hd using 1
    have hcan := dot_skew_cancel hA (z t i) (z t j)
    have hsp1 : dot (fun k => η * gS i k + (A *ᵥ z t i) k) (z t j) =
        η * dot (gS i) (z t j) + dot (A *ᵥ z t i) (z t j) := by
      unfold dot; rw [Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun k _ => by ring
    have hsp2 : dot (z t i) (fun k => η * gS j k + (A *ᵥ z t j) k) =
        η * dot (z t i) (gS j) + dot (z t i) (A *ᵥ z t j) := by
      unfold dot; rw [Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun k _ => by ring
    rw [hsp1, hsp2]; linarith
  have hnormS : ∀ i : Fin N, HasDerivAt (fun s => normSq (z s i)) 0 t := fun i => by
    have h := hdotS i i
    have hcomm : dot (gS i) (z t i) = dot (z t i) (gS i) := by
      unfold dot; exact Finset.sum_congr rfl fun k _ => mul_comm _ _
    have h0 : η * dot (gS i) (z t i) + η * dot (z t i) (gS i) = 0 := by
      rw [hcomm, hgS_orth i]; ring
    rwa [h0] at h
  have htrS_d : HasDerivAt (fun s => Matrix.trace (gramMatrix (z s))) 0 t := by
    simp only [Matrix.trace, Matrix.diag_apply, gramMatrix, Matrix.of_apply]
    simpa using HasDerivAt.fun_sum (u := Finset.univ)
      (A := fun i s => dot (z s i) (z s i)) (A' := fun _ => (0 : ℝ)) (fun i _ => hnormS i)
  have hIφ_d : HasDerivAt (fun s => alignmentObservable K (z s))
      (2 * η * ∑ i : Fin N, dot (gS i) (fun k => ∑ j : Fin N, K i j * z t j k)) t := by
    unfold alignmentObservable frobInner gramMatrix; simp only [Matrix.of_apply]
    have hall := HasDerivAt.fun_sum (u := Finset.univ)
      (A := fun i s => ∑ j : Fin N, K i j * dot (z s i) (z s j))
      (A' := fun i => ∑ j : Fin N, K i j * (η * dot (gS i) (z t j) + η * dot (z t i) (gS j)))
      (fun i _ => HasDerivAt.fun_sum (u := Finset.univ)
        (A := fun j s => K i j * dot (z s i) (z s j))
        (A' := fun j => K i j * (η * dot (gS i) (z t j) + η * dot (z t i) (gS j)))
        (fun j _ => (hdotS i j).const_mul (K i j)))
    convert hall using 1
    have hKij : ∀ i j : Fin N, K j i = K i j := fun i j => by
      have h := congr_fun (congr_fun hKsym i) j; simpa [Matrix.transpose_apply] using h
    have hL : ∑ i : Fin N, ∑ j : Fin N, K i j * (η * dot (gS i) (z t j) + η * dot (z t i) (gS j)) =
        η * ∑ i : Fin N, ∑ j : Fin N, K i j * dot (gS i) (z t j) +
        η * ∑ i : Fin N, ∑ j : Fin N, K i j * dot (z t i) (gS j) := by
      rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun j _ => by ring
    have hswap : ∑ i : Fin N, ∑ j : Fin N, K i j * dot (z t i) (gS j) =
        ∑ i : Fin N, ∑ j : Fin N, K i j * dot (gS i) (z t j) := by
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      rw [hKij j i]; unfold dot; congr 1
      exact Finset.sum_congr rfl fun k _ => mul_comm _ _
    have hcomb : ∑ i : Fin N, dot (gS i) (fun k => ∑ j : Fin N, K i j * z t j k) =
        ∑ i : Fin N, ∑ j : Fin N, K i j * dot (gS i) (z t j) := by
      refine Finset.sum_congr rfl fun i _ => ?_
      unfold dot
      calc ∑ k : Fin D, gS i k * ∑ j : Fin N, K i j * z t j k
          = ∑ k : Fin D, ∑ j : Fin N, K i j * (gS i k * z t j k) :=
              Finset.sum_congr rfl fun k _ => by rw [Finset.mul_sum]; refine Finset.sum_congr rfl fun j _ => by ring
        _ = ∑ j : Fin N, ∑ k : Fin D, K i j * (gS i k * z t j k) := Finset.sum_comm
        _ = ∑ j : Fin N, K i j * ∑ k : Fin D, gS i k * z t j k :=
              Finset.sum_congr rfl fun j _ => (Finset.mul_sum _ _ _).symm
    rw [hL, hswap, hcomb]; ring
  have hfS_d : HasDerivAt (fun s => ZeroNNFrontier.frobSq (gramMatrix (z s)))
      (4 * η * ∑ i : Fin N, dot (gS i) (fun k => ∑ j : Fin N, gramMatrix (z t) i j * z t j k)) t := by
    unfold ZeroNNFrontier.frobSq gramMatrix; simp only [Matrix.of_apply]
    have hall := HasDerivAt.fun_sum (u := Finset.univ)
      (A := fun i s => ∑ j : Fin N, (dot (z s i) (z s j)) ^ 2)
      (A' := fun i => ∑ j : Fin N, 2 * dot (z t i) (z t j) *
        (η * dot (gS i) (z t j) + η * dot (z t i) (gS j)))
      (fun i _ => HasDerivAt.fun_sum (u := Finset.univ)
        (A := fun j s => (dot (z s i) (z s j)) ^ 2)
        (A' := fun j => 2 * dot (z t i) (z t j) *
          (η * dot (gS i) (z t j) + η * dot (z t i) (gS j)))
        (fun j _ => by have hp := (hdotS i j).fun_pow 2; convert hp using 1; ring))
    convert hall using 1
    have hL : ∑ i : Fin N, ∑ j : Fin N, 2 * dot (z t i) (z t j) *
        (η * dot (gS i) (z t j) + η * dot (z t i) (gS j)) =
        2 * η * ∑ i : Fin N, ∑ j : Fin N, dot (z t i) (z t j) * dot (gS i) (z t j) +
        2 * η * ∑ i : Fin N, ∑ j : Fin N, dot (z t i) (z t j) * dot (z t i) (gS j) := by
      rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun j _ => by ring
    have hswap : ∑ i : Fin N, ∑ j : Fin N, dot (z t i) (z t j) * dot (z t i) (gS j) =
        ∑ i : Fin N, ∑ j : Fin N, dot (z t i) (z t j) * dot (gS i) (z t j) := by
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by
        unfold dot; congr 1
        · exact Finset.sum_congr rfl fun k _ => mul_comm _ _
        · exact Finset.sum_congr rfl fun k _ => mul_comm _ _
    have hcomb : ∑ i : Fin N, dot (gS i) (fun k => ∑ j : Fin N, dot (z t i) (z t j) * z t j k) =
        ∑ i : Fin N, ∑ j : Fin N, dot (z t i) (z t j) * dot (gS i) (z t j) := by
      refine Finset.sum_congr rfl fun i _ => ?_
      unfold dot
      calc ∑ k : Fin D, gS i k * ∑ j : Fin N, (∑ l : Fin D, z t i l * z t j l) * z t j k
          = ∑ k : Fin D, ∑ j : Fin N, (∑ l : Fin D, z t i l * z t j l) * (gS i k * z t j k) :=
              Finset.sum_congr rfl fun k _ => by rw [Finset.mul_sum]; refine Finset.sum_congr rfl fun j _ => by ring
        _ = ∑ j : Fin N, ∑ k : Fin D, (∑ l : Fin D, z t i l * z t j l) * (gS i k * z t j k) := Finset.sum_comm
        _ = ∑ j : Fin N, (∑ l : Fin D, z t i l * z t j l) * ∑ k : Fin D, gS i k * z t j k :=
              Finset.sum_congr rfl fun j _ => (Finset.mul_sum _ _ _).symm
    rw [hL, hswap, hcomb]; ring
  -- Gauge Gram, curvature, frobSq, and norm derivatives (A cancels identically!)
  have hGG : ∀ a b : Fin M,
      HasDerivAt (fun s => gaugeGram (Ω s) a b)
        ((η / 2 : ℝ) * (frobInner (gG a) (Ω t b) + frobInner (Ω t a) (gG b))) t := by
    intro a b; unfold gaugeGram; simp only [Matrix.of_apply]
    have hd := (frobInner_curve_hasDerivAt (fun s => Ω s a) (fun s => Ω s b)
      (V a) (V b) t (hΩ a) (hΩ b)).const_mul (1 / 2 : ℝ)
    convert hd using 1
    have hV1 : frobInner (V a) (Ω t b) =
        η * frobInner (gG a) (Ω t b) + frobInner (matComm A (Ω t a)) (Ω t b) := by
      simp only [V, frobInner_add_left, frobInner_smul_left]
    have hV2 : frobInner (Ω t a) (V b) =
        η * frobInner (Ω t a) (gG b) + frobInner (Ω t a) (matComm A (Ω t b)) := by
      rw [frobInner_symm (Ω t a) (V b)]; simp only [V, frobInner_add_left, frobInner_smul_left]
      rw [frobInner_symm (gG b) (Ω t a), frobInner_symm (matComm A (Ω t b)) (Ω t a)]
    have hcan := frobInner_ad_skew hA (Ω t a) (Ω t b)
    rw [hV1, hV2]; linarith
  have hnormG : ∀ a : Fin M, HasDerivAt (fun s => ZeroNNFrontier.frobSq (Ω s a)) 0 t := fun a => by
    have hfun : (fun s => ZeroNNFrontier.frobSq (Ω s a)) = fun s => 2 * gaugeGram (Ω s) a a :=
      funext fun s => by unfold gaugeGram; simp only [Matrix.of_apply, frobInner_self_eq_frobSq]; ring
    rw [hfun]
    have h1 := (hGG a a).const_mul (2 : ℝ)
    have h0 : 2 * ((η / 2 : ℝ) * (frobInner (gG a) (Ω t a) + frobInner (Ω t a) (gG a))) = 0 := by
      rw [frobInner_symm (Ω t a) (gG a), hgG_orth a]; ring
    rwa [h0] at h1
  have htrG_d : HasDerivAt (fun s => Matrix.trace (gaugeGram (Ω s))) 0 t := by
    simp only [Matrix.trace, Matrix.diag_apply]
    simpa using HasDerivAt.fun_sum (u := Finset.univ)
      (A := fun a s => gaugeGram (Ω s) a a) (A' := fun _ => (0 : ℝ))
      (fun a _ => by
        have h := hGG a a
        have h0 : (η / 2 : ℝ) * (frobInner (gG a) (Ω t a) + frobInner (Ω t a) (gG a)) = 0 := by
          rw [frobInner_symm (Ω t a) (gG a), hgG_orth a]; ring
        rwa [h0] at h)
  have hF_d : HasDerivAt (fun s => gaugeCurvature (Ω s))
      (η * ∑ a : Fin M, frobInner (gG a) (gaugeCurvGrad (Ω t) a)) t := by
    have hd := gaugeCurvature_hasDerivAt Ω V t hskew hΩ
    convert hd using 1
    have hsp : ∑ a : Fin M, frobInner (V a) (gaugeCurvGrad (Ω t) a) =
        η * ∑ a : Fin M, frobInner (gG a) (gaugeCurvGrad (Ω t) a) +
        ∑ a : Fin M, frobInner (matComm A (Ω t a)) (gaugeCurvGrad (Ω t) a) := by
      rw [Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun a _ => by simp only [V, frobInner_add_left, frobInner_smul_left]
    rw [hsp, sum_frobInner_ad_gaugeCurvGrad hA hskew, add_zero]
  have hfG_d : HasDerivAt (fun s => ZeroNNFrontier.frobSq (gaugeGram (Ω s)))
      (η * ∑ a : Fin M, frobInner (gG a) (gaugeFrobSqGrad (Ω t) a)) t := by
    have hd := frobSq_gaugeGram_hasDerivAt Ω V t hΩ
    convert hd using 1
    have hsp : ∑ a : Fin M, frobInner (V a) (gaugeFrobSqGrad (Ω t) a) =
        η * ∑ a : Fin M, frobInner (gG a) (gaugeFrobSqGrad (Ω t) a) +
        ∑ a : Fin M, frobInner (matComm A (Ω t a)) (gaugeFrobSqGrad (Ω t) a) := by
      rw [Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun a _ => by simp only [V, frobInner_add_left, frobInner_smul_left]
    rw [hsp, sum_frobInner_ad_gaugeFrobSqGrad hA (Ω t), add_zero]
  -- Unified interaction & directSumDensity derivatives
  have hnS_d : HasDerivAt (fun s => normalizedSpatialAlignment K (z s))
      ((2 * η * ∑ i : Fin N, dot (gS i) (fun k => ∑ j : Fin N, K i j * z t j k)) /
        Matrix.trace (gramMatrix (z t))) t := by
    unfold normalizedSpatialAlignment
    have hq := hIφ_d.fun_div htrS_d htrS_pos.ne'
    convert hq using 1; field_simp [htrS_pos.ne']; ring
  have hnG_d : HasDerivAt (fun s => normalizedGaugeCurv (Ω s))
      ((η * ∑ a : Fin M, frobInner (gG a) (gaugeCurvGrad (Ω t) a)) /
        (Matrix.trace (gaugeGram (Ω t))) ^ 2) t := by
    unfold normalizedGaugeCurv
    have htr2 : HasDerivAt (fun s => (Matrix.trace (gaugeGram (Ω s))) ^ 2) 0 t := by
      simpa using htrG_d.fun_pow 2
    have hq := hF_d.fun_div htr2 (pow_ne_zero 2 htrG_pos.ne')
    convert hq using 1; field_simp [htrG_pos.ne']; ring
  set dItot : ℝ :=
    (1 - lam) * ((2 * η * ∑ i : Fin N, dot (gS i) (fun k => ∑ j : Fin N, K i j * z t j k)) /
      Matrix.trace (gramMatrix (z t))) +
    lam * ((η * ∑ a : Fin M, frobInner (gG a) (gaugeCurvGrad (Ω t) a)) /
      (Matrix.trace (gaugeGram (Ω t))) ^ 2)
  have hItot_d : HasDerivAt (fun s => unifiedInteraction lam K (z s) (Ω s)) dItot t := by
    unfold unifiedInteraction
    exact (hnS_d.const_mul (1 - lam)).fun_add (hnG_d.const_mul lam)
  have htrD_d : HasDerivAt
      (fun s => Matrix.trace (directSumDensity lam (gramMatrix (z s)) (gaugeGram (Ω s)))) 0 t := by
    have hfun : (fun s => Matrix.trace (directSumDensity lam (gramMatrix (z s)) (gaugeGram (Ω s)))) =
        fun s => (1 - lam) * ((1 / Matrix.trace (gramMatrix (z s))) * Matrix.trace (gramMatrix (z s))) +
          lam * ((1 / Matrix.trace (gaugeGram (Ω s))) * Matrix.trace (gaugeGram (Ω s))) :=
      funext fun s => trace_directSumDensity' lam (gramMatrix (z s)) (gaugeGram (Ω s))
    rw [hfun]
    have h1 : HasDerivAt (fun s => (1 - lam) * ((1 / Matrix.trace (gramMatrix (z s))) *
        Matrix.trace (gramMatrix (z s)))) 0 t := by
      simpa using (((hasDerivAt_const t (1 : ℝ)).fun_div htrS_d htrS_pos.ne').fun_mul htrS_d).const_mul (1 - lam)
    have h2 : HasDerivAt (fun s => lam * ((1 / Matrix.trace (gaugeGram (Ω s))) *
        Matrix.trace (gaugeGram (Ω s)))) 0 t := by
      simpa using (((hasDerivAt_const t (1 : ℝ)).fun_div htrG_d htrG_pos.ne').fun_mul htrG_d).const_mul lam
    simpa using h1.fun_add h2
  set dDtot : ℝ :=
    (1 - lam) ^ 2 * ((1 / Matrix.trace (gramMatrix (z t))) ^ 2 *
      (4 * η * ∑ i : Fin N, dot (gS i) (fun k => ∑ j : Fin N, gramMatrix (z t) i j * z t j k))) +
    lam ^ 2 * ((1 / Matrix.trace (gaugeGram (Ω t))) ^ 2 *
      (η * ∑ a : Fin M, frobInner (gG a) (gaugeFrobSqGrad (Ω t) a)))
  have hDtot_d : HasDerivAt
      (fun s => ZeroNNFrontier.frobSq (directSumDensity lam (gramMatrix (z s)) (gaugeGram (Ω s))))
      dDtot t := by
    have hfun : (fun s => ZeroNNFrontier.frobSq (directSumDensity lam (gramMatrix (z s)) (gaugeGram (Ω s)))) =
        fun s => (1 - lam) ^ 2 * ((1 / Matrix.trace (gramMatrix (z s))) ^ 2 * ZeroNNFrontier.frobSq (gramMatrix (z s))) +
          lam ^ 2 * ((1 / Matrix.trace (gaugeGram (Ω s))) ^ 2 * ZeroNNFrontier.frobSq (gaugeGram (Ω s))) :=
      funext fun s => frobSq_directSumDensity' lam (gramMatrix (z s)) (gaugeGram (Ω s))
    rw [hfun]
    have hinvS2 : HasDerivAt (fun s => (1 / Matrix.trace (gramMatrix (z s))) ^ 2) 0 t := by
      simpa using ((hasDerivAt_const t (1 : ℝ)).fun_div htrS_d htrS_pos.ne').fun_pow 2
    have hinvG2 : HasDerivAt (fun s => (1 / Matrix.trace (gaugeGram (Ω s))) ^ 2) 0 t := by
      simpa using ((hasDerivAt_const t (1 : ℝ)).fun_div htrG_d htrG_pos.ne').fun_pow 2
    have h1 : HasDerivAt (fun s => (1 - lam) ^ 2 * ((1 / Matrix.trace (gramMatrix (z s))) ^ 2 *
        ZeroNNFrontier.frobSq (gramMatrix (z s))))
        ((1 - lam) ^ 2 * ((1 / Matrix.trace (gramMatrix (z t))) ^ 2 *
          (4 * η * ∑ i : Fin N, dot (gS i) (fun k => ∑ j : Fin N, gramMatrix (z t) i j * z t j k)))) t := by
      have hm := (hinvS2.fun_mul hfS_d).const_mul ((1 - lam) ^ 2)
      convert hm using 1; ring
    have h2 : HasDerivAt (fun s => lam ^ 2 * ((1 / Matrix.trace (gaugeGram (Ω s))) ^ 2 *
        ZeroNNFrontier.frobSq (gaugeGram (Ω s))))
        (lam ^ 2 * ((1 / Matrix.trace (gaugeGram (Ω t))) ^ 2 *
          (η * ∑ a : Fin M, frobInner (gG a) (gaugeFrobSqGrad (Ω t) a)))) t := by
      have hm := (hinvG2.fun_mul hfG_d).const_mul (lam ^ 2)
      convert hm using 1; ring
    exact h1.fun_add h2
  have hPRD_d : HasDerivAt
      (fun s => participationRatio (directSumDensity lam (gramMatrix (z s)) (gaugeGram (Ω s))))
      (-dDtot / (ZeroNNFrontier.frobSq (directSumDensity lam (gramMatrix (z t)) (gaugeGram (Ω t)))) ^ 2) t := by
    unfold participationRatio
    have hnum : HasDerivAt (fun s => (Matrix.trace (directSumDensity lam (gramMatrix (z s)) (gaugeGram (Ω s)))) ^ 2) 0 t := by
      simpa using htrD_d.fun_pow 2
    have hq := hnum.fun_div hDtot_d hDtot_pos.ne'
    convert hq using 1
    rw [htrD1]; ring
  -- Assemble exact gradient-norm sum identity
  have hsumS_eq :
      ∑ i : Fin N, normSq (gS i) =
        (2 * (1 - lam) / (Matrix.trace (gramMatrix (z t)) * unifiedInteraction lam K (z t) (Ω t))) *
          (∑ i : Fin N, dot (gS i) (fun k => ∑ j : Fin N, K i j * z t j k)) -
        (4 * p * (1 - lam) ^ 2 / (Matrix.trace (gramMatrix (z t)) ^ 2 *
          ZeroNNFrontier.frobSq (directSumDensity lam (gramMatrix (z t)) (gaugeGram (Ω t))))) *
          (∑ i : Fin N, dot (gS i) (fun k => ∑ j : Fin N, gramMatrix (z t) i j * z t j k)) := by
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    have htp := dot_tangProj_eq_normSq (hunit i)
      (fun k =>
        (2 * (1 - lam) / (Matrix.trace (gramMatrix (z t)) * unifiedInteraction lam K (z t) (Ω t))) *
          (∑ j : Fin N, K i j * z t j k) -
        (4 * p * (1 - lam) ^ 2 / (Matrix.trace (gramMatrix (z t)) ^ 2 *
          ZeroNNFrontier.frobSq (directSumDensity lam (gramMatrix (z t)) (gaugeGram (Ω t))))) *
          (∑ j : Fin N, gramMatrix (z t) i j * z t j k))
    change normSq (tangProj (z t i) _) = _
    rw [← htp]
    change dot (gS i) _ = _
    unfold dot
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun k _ => by ring
  have hsumG_eq :
      ∑ a : Fin M, ZeroNNFrontier.frobSq (gG a) =
        (lam / (Matrix.trace (gaugeGram (Ω t)) ^ 2 * unifiedInteraction lam K (z t) (Ω t))) *
          (∑ a : Fin M, frobInner (gG a) (gaugeCurvGrad (Ω t) a)) -
        (p * lam ^ 2 / (Matrix.trace (gaugeGram (Ω t)) ^ 2 *
          ZeroNNFrontier.frobSq (directSumDensity lam (gramMatrix (z t)) (gaugeGram (Ω t))))) *
          (∑ a : Fin M, frobInner (gG a) (gaugeFrobSqGrad (Ω t) a)) := by
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun a _ => ?_
    have htp := frobInner_matTangProj_eq_frobSq (hpos a).ne'
      ((lam / (Matrix.trace (gaugeGram (Ω t)) ^ 2 * unifiedInteraction lam K (z t) (Ω t))) •
          gaugeCurvGrad (Ω t) a -
       (p * lam ^ 2 / (Matrix.trace (gaugeGram (Ω t)) ^ 2 *
          ZeroNNFrontier.frobSq (directSumDensity lam (gramMatrix (z t)) (gaugeGram (Ω t))))) •
          gaugeFrobSqGrad (Ω t) a)
    change ZeroNNFrontier.frobSq (matTangProj (Ω t a) _) = _
    rw [← htp]
    change frobInner (gG a) _ = _
    rw [frobInner_symm, frobInner_sub_left, frobInner_smul_left, frobInner_smul_left,
      frobInner_symm _ (gG a), frobInner_symm _ (gG a)]
  have hCuni_d : HasDerivAt (fun s => unifiedCoherenceCapital p lam K (z s) (Ω s))
      (η * unifiedCoherenceCapital p lam K (z t) (Ω t) *
        (∑ i : Fin N, normSq (gS i) + ∑ a : Fin M, ZeroNNFrontier.frobSq (gG a))) t := by
    have hraw : HasDerivAt (fun s => unifiedCoherenceCapital p lam K (z s) (Ω s))
        (dItot * (participationRatio (directSumDensity lam (gramMatrix (z t)) (gaugeGram (Ω t)))) ^ p +
          unifiedInteraction lam K (z t) (Ω t) *
            (p * (participationRatio (directSumDensity lam (gramMatrix (z t)) (gaugeGram (Ω t)))) ^ (p - 1) *
              (-dDtot / (ZeroNNFrontier.frobSq (directSumDensity lam (gramMatrix (z t)) (gaugeGram (Ω t)))) ^ 2))) t := by
      unfold unifiedCoherenceCapital capital
      convert hItot_d.fun_mul (hPRD_d.rpow_const (p := p) (Or.inl hPRD_pos.ne')) using 1
      ring
    convert hraw using 1
    have hrp_sub :
        (participationRatio (directSumDensity lam (gramMatrix (z t)) (gaugeGram (Ω t)))) ^ (p - 1) =
          (participationRatio (directSumDensity lam (gramMatrix (z t)) (gaugeGram (Ω t)))) ^ p /
            participationRatio (directSumDensity lam (gramMatrix (z t)) (gaugeGram (Ω t))) := by
      rw [Real.rpow_sub hPRD_pos, Real.rpow_one]
    have hPR_eq : participationRatio (directSumDensity lam (gramMatrix (z t)) (gaugeGram (Ω t))) =
        1 / ZeroNNFrontier.frobSq (directSumDensity lam (gramMatrix (z t)) (gaugeGram (Ω t))) := by
      unfold participationRatio; rw [htrD1, one_pow]
    rw [hrp_sub, hsumS_eq, hsumG_eq]
    simp only [dItot, dDtot]
    unfold unifiedCoherenceCapital capital
    rw [hPR_eq]
    field_simp [htrS_pos.ne', htrG_pos.ne', hItot_pos.ne', hDtot_pos.ne']
    ring
  have hlog_d : HasDerivAt (fun s => Real.log (unifiedCoherenceCapital p lam K (z s) (Ω s)))
      (η * (∑ i : Fin N, normSq (gS i) + ∑ a : Fin M, ZeroNNFrontier.frobSq (gG a))) t := by
    have hl := hCuni_d.log hCuni_pos.ne'
    convert hl using 1
    field_simp [hCuni_pos.ne']
  have hS_nn : 0 ≤ ∑ i : Fin N, normSq (gS i) :=
    Finset.sum_nonneg fun i _ => by unfold normSq dot; exact Finset.sum_nonneg fun k _ => mul_self_nonneg _
  have hG_nn : 0 ≤ ∑ a : Fin M, ZeroNNFrontier.frobSq (gG a) :=
    Finset.sum_nonneg fun a _ => frobSq_nonneg' _
  have hiff : 0 < η → (0 < η * unifiedCoherenceCapital p lam K (z t) (Ω t) *
      (∑ i : Fin N, normSq (gS i) + ∑ a : Fin M, ZeroNNFrontier.frobSq (gG a)) ↔
      (∃ i : Fin N, gS i ≠ 0) ∨ (∃ a : Fin M, gG a ≠ 0)) := by
    intro hηpos
    have hcoeff : 0 < η * unifiedCoherenceCapital p lam K (z t) (Ω t) := mul_pos hηpos hCuni_pos
    rw [mul_pos_iff_of_pos_left hcoeff]
    constructor
    · intro hpos_s
      by_contra hnone
      push Not at hnone
      have h0S : ∑ i : Fin N, normSq (gS i) = 0 :=
        Finset.sum_eq_zero fun i _ => by rw [hnone.1 i]; unfold normSq dot; simp
      have h0G : ∑ a : Fin M, ZeroNNFrontier.frobSq (gG a) = 0 :=
        Finset.sum_eq_zero fun a _ => by rw [hnone.2 a]; unfold ZeroNNFrontier.frobSq; simp
      linarith
    · rintro (⟨i₀, hi₀⟩ | ⟨a₀, ha₀⟩)
      · have hpos_i : 0 < normSq (gS i₀) := by
          have hk : ∃ k : Fin D, gS i₀ k ≠ 0 := by
            by_contra hall; push Not at hall; exact hi₀ (funext hall)
          rcases hk with ⟨k₀, hk₀⟩
          unfold normSq dot
          have hle : gS i₀ k₀ * gS i₀ k₀ ≤ ∑ k : Fin D, gS i₀ k * gS i₀ k :=
            Finset.single_le_sum (f := fun k => gS i₀ k * gS i₀ k)
              (fun k _ => mul_self_nonneg _) (Finset.mem_univ k₀)
          have hsq : 0 < gS i₀ k₀ * gS i₀ k₀ := mul_self_pos.mpr hk₀
          linarith
        have hle : normSq (gS i₀) ≤ ∑ i : Fin N, normSq (gS i) :=
          Finset.single_le_sum (f := fun i => normSq (gS i))
            (fun i _ => by unfold normSq dot; exact Finset.sum_nonneg fun k _ => mul_self_nonneg _)
            (Finset.mem_univ i₀)
        linarith
      · have hpos_a : 0 < ZeroNNFrontier.frobSq (gG a₀) := (frobSq_pos_iff (gG a₀)).mpr ha₀
        have hle : ZeroNNFrontier.frobSq (gG a₀) ≤ ∑ a : Fin M, ZeroNNFrontier.frobSq (gG a) :=
          Finset.single_le_sum (f := fun a => ZeroNNFrontier.frobSq (gG a))
            (fun a _ => frobSq_nonneg' _) (Finset.mem_univ a₀)
        linarith
  have hlegal : 0 ≤ η → UniversalCoherence.CapitalLegalAt
      (fun s => unifiedInteraction lam K (z s) (Ω s))
      (fun s => (participationRatio (directSumDensity lam (gramMatrix (z s)) (gaugeGram (Ω s)))) ^ p) t := by
    intro hη
    have hI_diff : DifferentiableAt ℝ (fun s => unifiedInteraction lam K (z s) (Ω s)) t :=
      hItot_d.differentiableAt
    have hρ_diff : DifferentiableAt ℝ
        (fun s => (participationRatio (directSumDensity lam (gramMatrix (z s)) (gaugeGram (Ω s)))) ^ p) t :=
      (hPRD_d.rpow_const (p := p) (Or.inl hPRD_pos.ne')).differentiableAt
    rw [← UniversalCoherence.capital_deriv_nonneg_iff_legal _ _ t hI_diff hρ_diff]
    change 0 ≤ deriv (fun s => unifiedCoherenceCapital p lam K (z s) (Ω s)) t
    rw [hCuni_d.deriv]
    exact mul_nonneg (mul_nonneg hη hCuni_pos.le) (add_nonneg hS_nn hG_nn)
  exact ⟨hgG_skew, hnormS, hnormG, hlog_d, hCuni_pos, hCuni_d,
    fun hη => mul_nonneg (mul_nonneg hη hCuni_pos.le) (add_nonneg hS_nn hG_nn),
    hiff, hlegal⟩

private lemma thm2_c :
    -- (2c-i) Exact lam = 0 reduction to Spatial gradient + zero gauge gradient
    (∀ {N M D : ℕ} (p : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
        (z : Fin N → Fin D → ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ),
        Matrix.trace (gramMatrix z) ≠ 0 →
        (∀ i : Fin N, unifiedSpaceGrad p 0 K z Ω i = capSphericalGrad p K z i) ∧
        (∀ a : Fin M, unifiedGaugeGrad p 0 K z Ω a = 0)) ∧
    -- (2c-ii) Exact lam = 1 reduction to Gauge gradient + zero spatial gradient
    (∀ {N M D : ℕ} (p : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
        (z : Fin N → Fin D → ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ),
        Matrix.trace (gaugeGram Ω) ≠ 0 →
        (∀ i : Fin N, unifiedSpaceGrad p 1 K z Ω i = 0) ∧
        (∀ a : Fin M, unifiedGaugeGrad p 1 K z Ω a = gaugeSphericalGrad p Ω a)) ∧
    -- (2c-iii) Exact lam = 0 unit-quaternion rooting onto MotherSpine.su2TwistedEnergy & SpineSU2.su2Energy
    (∀ {N M : ℕ} (p : ℝ) (K : Coupling (Fin N)) (q : Fin N → ℍ)
        (hq : ∀ i, Quaternion.normSq (q i) = 1)
        (hr₁ : ∀ _ _ : Fin N, Quaternion.normSq (1 : ℍ) = 1)
        (Ω : Fin M → Matrix (Fin 4) (Fin 4) ℝ),
        0 < N →
        unifiedCoherenceCapital p 0 (Matrix.of fun i j => Kr K i j) (fun i => quatCoords (q i)) Ω =
          (1 / (N : ℝ)) * su2TwistedCoherenceCapital p K (fun _ _ => 1) hr₁ q hq ∧
        unifiedCoherenceCapital p 0 (Matrix.of fun i j => Kr K i j) (fun i => quatCoords (q i)) Ω =
          (1 / (N : ℝ)) * capital (-(1 / 2 : ℝ) * SpineSU2.su2Energy K (su2UnitStateOfQuat q hq))
            ((participationRatio (gramMatrix (fun i => quatCoords (q i)))) ^ p)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro N M D p K z Ω htr
    have hIu : unifiedInteraction 0 K z Ω = normalizedSpatialAlignment K z := by
      unfold unifiedInteraction; simp
    have hDu : ZeroNNFrontier.frobSq (directSumDensity 0 (gramMatrix z) (gaugeGram Ω)) =
        (1 / Matrix.trace (gramMatrix z)) ^ 2 * ZeroNNFrontier.frobSq (gramMatrix z) := by
      rw [frobSq_directSumDensity']
      simp only [sub_zero, one_pow, zero_pow (by decide : 2 ≠ 0), zero_mul, add_zero, one_mul]
    refine ⟨fun i => ?_, fun a => ?_⟩
    · unfold unifiedSpaceGrad capSphericalGrad
      dsimp only
      rw [hIu, hDu]
      unfold normalizedSpatialAlignment
      congr 1; funext k
      have h1 : 2 * (1 - 0) / (Matrix.trace (gramMatrix z) * (alignmentObservable K z / Matrix.trace (gramMatrix z))) =
          2 / alignmentObservable K z := by
        rw [mul_div_cancel₀ _ htr]; ring
      have h2 : 4 * p * (1 - 0) ^ 2 /
          (Matrix.trace (gramMatrix z) ^ 2 * ((1 / Matrix.trace (gramMatrix z)) ^ 2 * ZeroNNFrontier.frobSq (gramMatrix z))) =
          4 * p / ZeroNNFrontier.frobSq (gramMatrix z) := by
        have hsq : Matrix.trace (gramMatrix z) ^ 2 * (1 / Matrix.trace (gramMatrix z)) ^ 2 = 1 := by
          field_simp [htr]
        rw [← mul_assoc, hsq, one_mul]; ring
      rw [h1, h2]
    · unfold unifiedGaugeGrad matTangProj
      dsimp only
      have h0 : (0 / (Matrix.trace (gaugeGram Ω) ^ 2 * unifiedInteraction 0 K z Ω)) • gaugeCurvGrad Ω a -
          (p * (0 : ℝ) ^ 2 / (Matrix.trace (gaugeGram Ω) ^ 2 *
            ZeroNNFrontier.frobSq (directSumDensity 0 (gramMatrix z) (gaugeGram Ω)))) • gaugeFrobSqGrad Ω a = 0 := by
        simp
      rw [h0]
      have hf0 : frobInner (0 : Matrix (Fin D) (Fin D) ℝ) (Ω a) = 0 := by unfold frobInner; simp
      rw [hf0]; simp
  · intro N M D p K z Ω htr
    have hIu : unifiedInteraction 1 K z Ω = normalizedGaugeCurv Ω := by
      unfold unifiedInteraction; simp
    have hDu : ZeroNNFrontier.frobSq (directSumDensity 1 (gramMatrix z) (gaugeGram Ω)) =
        (1 / Matrix.trace (gaugeGram Ω)) ^ 2 * ZeroNNFrontier.frobSq (gaugeGram Ω) := by
      rw [frobSq_directSumDensity']
      simp only [sub_self, one_pow, zero_pow (by decide : 2 ≠ 0), zero_mul, zero_add, one_mul]
    refine ⟨fun i => ?_, fun a => ?_⟩
    · unfold unifiedSpaceGrad tangProj
      dsimp only
      funext k
      have h0 : (fun k' =>
          (2 * (1 - 1) / (Matrix.trace (gramMatrix z) * unifiedInteraction 1 K z Ω)) *
            (∑ j : Fin N, K i j * z j k') -
          (4 * p * (1 - 1) ^ 2 / (Matrix.trace (gramMatrix z) ^ 2 *
            ZeroNNFrontier.frobSq (directSumDensity 1 (gramMatrix z) (gaugeGram Ω)))) *
            (∑ j : Fin N, gramMatrix z i j * z j k')) = 0 := by
        funext k'; simp
      rw [h0]
      have hd0 : dot (0 : Fin D → ℝ) (z i) = 0 := by unfold dot; simp
      rw [hd0]; simp
    · unfold unifiedGaugeGrad gaugeSphericalGrad
      dsimp only
      rw [hIu, hDu]
      unfold normalizedGaugeCurv
      congr 1
      have h1 : 1 / (Matrix.trace (gaugeGram Ω) ^ 2 * (gaugeCurvature Ω / Matrix.trace (gaugeGram Ω) ^ 2)) =
          1 / gaugeCurvature Ω := by
        rw [mul_div_cancel₀ _ (pow_ne_zero 2 htr)]
      have h2 : p * (1 : ℝ) ^ 2 /
          (Matrix.trace (gaugeGram Ω) ^ 2 * ((1 / Matrix.trace (gaugeGram Ω)) ^ 2 * ZeroNNFrontier.frobSq (gaugeGram Ω))) =
          p / ZeroNNFrontier.frobSq (gaugeGram Ω) := by
        have hsq : Matrix.trace (gaugeGram Ω) ^ 2 * (1 / Matrix.trace (gaugeGram Ω)) ^ 2 = 1 := by
          field_simp [htr]
        rw [← mul_assoc, hsq, one_mul, one_pow, mul_one]
      rw [h1, h2]
  · intro N M p K q hq hr₁ Ω hN
    have h6a := unified_space_gauge_density_coherence_capital_and_intelligence_flux.1
    have hNpos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
    have hunit : ∀ i : Fin N, dot (quatCoords (q i)) (quatCoords (q i)) = 1 := fun i => by
      have hinner : dot (quatCoords (q i)) (quatCoords (q i)) = inner ℝ (q i) (q i) := by
        have h1 := Quaternion.linearIsometryEquivTuple.inner_map_map (q i) (q i)
        rw [← h1, PiLp.inner_apply]
        unfold dot quatCoords
        refine Finset.sum_congr rfl fun k _ => by simp; ring
      rw [hinner, Quaternion.inner_self, hq i]
    have htr : Matrix.trace (gramMatrix (fun i => quatCoords (q i))) = (N : ℝ) := by
      simp only [Matrix.trace, Matrix.diag_apply, gramMatrix, Matrix.of_apply, hunit]
      simp
    have hf_ne : ZeroNNFrontier.frobSq (gramMatrix (fun i => quatCoords (q i))) ≠ 0 := by
      have hi0 : Fin N := ⟨0, hN⟩
      have hd1 : gramMatrix (fun i => quatCoords (q i)) hi0 hi0 = 1 := hunit hi0
      have hpos_f : 0 < ZeroNNFrontier.frobSq (gramMatrix (fun i => quatCoords (q i))) := by
        unfold ZeroNNFrontier.frobSq
        have h1 : (gramMatrix (fun i => quatCoords (q i)) hi0 hi0) ^ 2 ≤
            ∑ j : Fin N, (gramMatrix (fun i => quatCoords (q i)) hi0 j) ^ 2 :=
          Finset.single_le_sum (f := fun j => (gramMatrix (fun i => quatCoords (q i)) hi0 j) ^ 2)
            (fun j _ => sq_nonneg _) (Finset.mem_univ hi0)
        have h2 : ∑ j : Fin N, (gramMatrix (fun i => quatCoords (q i)) hi0 j) ^ 2 ≤
            ∑ i : Fin N, ∑ j : Fin N, (gramMatrix (fun i => quatCoords (q i)) i j) ^ 2 :=
          Finset.single_le_sum (f := fun i => ∑ j : Fin N, (gramMatrix (fun i => quatCoords (q i)) i j) ^ 2)
            (fun i _ => Finset.sum_nonneg fun j _ => sq_nonneg _) (Finset.mem_univ hi0)
        rw [hd1, one_pow] at h1; linarith
      exact hpos_f.ne'
    have hred := (h6a.1 p (Matrix.of fun i j => Kr K i j) (fun i => quatCoords (q i)) Ω
      (by rw [htr]; exact hNpos.ne') hf_ne).2
    have hbr := h6a.2.2 p K q hq hr₁ hN
    exact ⟨hred.trans hbr.1, hred.trans hbr.2⟩

private lemma thm2_d :
    -- Concrete D = 4, N = 2, M = 2, A = skewPlane 4 0 2 ≠ 0 witness exercising BOTH (2a) and (2b)
    unifiedWitnessKᵀ = unifiedWitnessK ∧
    (skewPlane 4 0 2)ᵀ = -skewPlane 4 0 2 ∧
    skewPlane 4 0 2 ≠ 0 ∧
    skewPlane 4 0 2 *ᵥ unifiedWitnessZ0 0 ≠ 0 ∧
    matComm (skewPlane 4 0 2) (gaugeAscentWitness0 0) ≠ 0 ∧
    (∀ i k, HasDerivAt (fun s => sumWitnessZCurve s i k)
      (1 * capSphericalGrad 1 unifiedWitnessK (sumWitnessZCurve 0) i k +
        (skewPlane 4 0 2 *ᵥ sumWitnessZCurve 0 i) k) 0) ∧
    (∀ a i j, HasDerivAt (fun s => gaugeAscentCurve s a i j)
      (((1 : ℝ) • gaugeSphericalGrad 1 (gaugeAscentCurve 0) a +
        matComm (skewPlane 4 0 2) (gaugeAscentCurve 0 a)) i j) 0) ∧
    HasDerivAt (fun s => coupledSectorSumCapital 1 1 unifiedWitnessK (sumWitnessZCurve s) (gaugeAscentCurve s))
      (1 * normalizedSpatialCapital 1 unifiedWitnessK (sumWitnessZCurve 0) *
          ∑ i : Fin 2, normSq (capSphericalGrad 1 unifiedWitnessK (sumWitnessZCurve 0) i) +
        1 * (1 * normalizedGaugeCapital 1 (gaugeAscentCurve 0) *
          ∑ a : Fin 2, ZeroNNFrontier.frobSq (gaugeSphericalGrad 1 (gaugeAscentCurve 0) a))) 0 ∧
    (0 < 1 * normalizedSpatialCapital 1 unifiedWitnessK (sumWitnessZCurve 0) *
        ∑ i : Fin 2, normSq (capSphericalGrad 1 unifiedWitnessK (sumWitnessZCurve 0) i) +
      1 * (1 * normalizedGaugeCapital 1 (gaugeAscentCurve 0) *
        ∑ a : Fin 2, ZeroNNFrontier.frobSq (gaugeSphericalGrad 1 (gaugeAscentCurve 0) a))) ∧
    (∀ i k, HasDerivAt (fun s => uniWitnessZCurve s i k)
      (1 * unifiedSpaceGrad 1 (1 / 2 : ℝ) unifiedWitnessK (uniWitnessZCurve 0) (uniWitnessΩCurve 0) i k +
        (skewPlane 4 0 2 *ᵥ uniWitnessZCurve 0 i) k) 0) ∧
    (∀ a i j, HasDerivAt (fun s => uniWitnessΩCurve s a i j)
      (((1 : ℝ) • unifiedGaugeGrad 1 (1 / 2 : ℝ) unifiedWitnessK (uniWitnessZCurve 0) (uniWitnessΩCurve 0) a +
        matComm (skewPlane 4 0 2) (uniWitnessΩCurve 0 a)) i j) 0) ∧
    HasDerivAt (fun s => unifiedCoherenceCapital 1 (1 / 2 : ℝ) unifiedWitnessK (uniWitnessZCurve s) (uniWitnessΩCurve s))
      (1 * unifiedCoherenceCapital 1 (1 / 2 : ℝ) unifiedWitnessK (uniWitnessZCurve 0) (uniWitnessΩCurve 0) *
        (∑ i : Fin 2, normSq (unifiedSpaceGrad 1 (1 / 2 : ℝ) unifiedWitnessK (uniWitnessZCurve 0) (uniWitnessΩCurve 0) i) +
          ∑ a : Fin 2, ZeroNNFrontier.frobSq (unifiedGaugeGrad 1 (1 / 2 : ℝ) unifiedWitnessK (uniWitnessZCurve 0) (uniWitnessΩCurve 0) a))) 0 ∧
    0 < 1 * unifiedCoherenceCapital 1 (1 / 2 : ℝ) unifiedWitnessK (uniWitnessZCurve 0) (uniWitnessΩCurve 0) *
      (∑ i : Fin 2, normSq (unifiedSpaceGrad 1 (1 / 2 : ℝ) unifiedWitnessK (uniWitnessZCurve 0) (uniWitnessΩCurve 0) i) +
        ∑ a : Fin 2, ZeroNNFrontier.frobSq (unifiedGaugeGrad 1 (1 / 2 : ℝ) unifiedWitnessK (uniWitnessZCurve 0) (uniWitnessΩCurve 0) a)) ∧
    UniversalCoherence.CapitalLegalAt
      (fun s => unifiedInteraction (1 / 2 : ℝ) unifiedWitnessK (uniWitnessZCurve s) (uniWitnessΩCurve s))
      (fun s => (participationRatio (directSumDensity (1 / 2 : ℝ) (gramMatrix (uniWitnessZCurve s))
        (gaugeGram (uniWitnessΩCurve s)))) ^ (1 : ℝ)) 0 := by
  have hK : unifiedWitnessKᵀ = unifiedWitnessK := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [unifiedWitnessK]
  rcases thm1_d with ⟨hskew, hposΩ, hF, hA, hAne, hΩ_tr_ne, hΩ_deriv, _, hgne, _, _, _⟩
  have hz_tr_ne : skewPlane 4 0 2 *ᵥ unifiedWitnessZ0 0 ≠ 0 := by
    intro h
    have h2 := congr_fun h 2
    simp [Matrix.mulVec, dotProduct, skewPlane, unifiedWitnessZ0] at h2
  have hsz0 : sumWitnessZCurve 0 = unifiedWitnessZ0 := by funext i k; simp [sumWitnessZCurve]
  have huz0 : uniWitnessZCurve 0 = unifiedWitnessZ0 := by funext i k; simp [uniWitnessZCurve]
  have huΩ0 : uniWitnessΩCurve 0 = gaugeAscentWitness0 := by funext a; ext i j; simp [uniWitnessΩCurve]
  have hunit : ∀ i : Fin 2, normSq (unifiedWitnessZ0 i) = 1 := by
    intro i; fin_cases i <;> (unfold normSq dot; simp [unifiedWitnessZ0, Fin.sum_univ_four]; try norm_num)
  have hIφ : alignmentObservable unifiedWitnessK unifiedWitnessZ0 = 6 / 5 := by
    unfold alignmentObservable frobInner gramMatrix dot
    simp [unifiedWitnessK, unifiedWitnessZ0, Fin.sum_univ_two, Fin.sum_univ_four]; norm_num
  have hIφ_pos : 0 < alignmentObservable unifiedWitnessK unifiedWitnessZ0 := by rw [hIφ]; norm_num
  have hFpos : 0 < gaugeCurvature gaugeAscentWitness0 := by rw [hF]; norm_num
  -- Part (2a) coupled sum strict ascent
  have hsz_d : ∀ i k, HasDerivAt (fun s => sumWitnessZCurve s i k)
      (1 * capSphericalGrad 1 unifiedWitnessK (sumWitnessZCurve 0) i k +
        (skewPlane 4 0 2 *ᵥ sumWitnessZCurve 0 i) k) 0 := by
    intro i k; rw [hsz0]
    have h1 := ((hasDerivAt_id (0 : ℝ)).mul_const
      (capSphericalGrad 1 unifiedWitnessK unifiedWitnessZ0 i k +
        (skewPlane 4 0 2 *ᵥ unifiedWitnessZ0 i) k)).const_add (unifiedWitnessZ0 i k)
    simpa [sumWitnessZCurve] using h1
  have h2a := thm2_a 1 1 1 1 unifiedWitnessK hK (skewPlane 4 0 2) hA sumWitnessZCurve gaugeAscentCurve 0
    (by decide) (by decide) (by rw [hsz0]; exact hunit) (by rw [hsz0]; exact hIφ_pos)
    (by have h0 : gaugeAscentCurve 0 = gaugeAscentWitness0 := by funext a; ext i j; simp [gaugeAscentCurve]
        rw [h0]; exact hskew)
    (by have h0 : gaugeAscentCurve 0 = gaugeAscentWitness0 := by funext a; ext i j; simp [gaugeAscentCurve]
        rw [h0]; exact hposΩ)
    (by have h0 : gaugeAscentCurve 0 = gaugeAscentWitness0 := by funext a; ext i j; simp [gaugeAscentCurve]
        rw [h0]; exact hFpos)
    hsz_d hΩ_deriv
  have hsum_d := h2a.1
  have hsum_pos := (h2a.2.2 (by norm_num) (by norm_num) (by norm_num)).mpr (Or.inr ⟨0, hgne⟩)
  -- Part (2b) unified density-matrix strict ascent at lam = 1/2
  have htrS : Matrix.trace (gramMatrix unifiedWitnessZ0) = 2 := by
    simp only [Matrix.trace, Matrix.diag_apply, gramMatrix, Matrix.of_apply]
    change ∑ i : Fin 2, normSq (unifiedWitnessZ0 i) = 2
    simp [hunit]
  have hGG : gaugeGram gaugeAscentWitness0 = ![![1, 1], ![1, 2]] := by
    ext a b; fin_cases a <;> fin_cases b <;>
      simp [gaugeGram, frobInner, gaugeAscentWitness0, Fin.sum_univ_four] <;> norm_num
  have htrG : Matrix.trace (gaugeGram gaugeAscentWitness0) = 3 := by
    rw [hGG]; simp [Matrix.trace, Fin.sum_univ_two]; norm_num
  have hfS : ZeroNNFrontier.frobSq (gramMatrix unifiedWitnessZ0) = 68 / 25 := by
    unfold ZeroNNFrontier.frobSq gramMatrix dot
    simp [unifiedWitnessZ0, Fin.sum_univ_two, Fin.sum_univ_four]; norm_num
  have hfG : ZeroNNFrontier.frobSq (gaugeGram gaugeAscentWitness0) = 7 := by
    rw [hGG]; unfold ZeroNNFrontier.frobSq; simp [Fin.sum_univ_two]; norm_num
  have hItot : unifiedInteraction (1 / 2 : ℝ) unifiedWitnessK unifiedWitnessZ0 gaugeAscentWitness0 = 37 / 90 := by
    unfold unifiedInteraction normalizedSpatialAlignment normalizedGaugeCurv
    rw [hIφ, htrS, hF, htrG]; norm_num
  have hItot_pos : 0 < unifiedInteraction (1 / 2 : ℝ) unifiedWitnessK unifiedWitnessZ0 gaugeAscentWitness0 := by
    rw [hItot]; norm_num
  have hDtot : ZeroNNFrontier.frobSq (directSumDensity (1 / 2 : ℝ) (gramMatrix unifiedWitnessZ0)
      (gaugeGram gaugeAscentWitness0)) = 328 / 900 := by
    rw [frobSq_directSumDensity', htrS, hfS, htrG, hfG]; norm_num
  have hcg0 : gaugeCurvGrad gaugeAscentWitness0 0 =
      (2 : ℝ) • (skewPlane 4 0 1 - skewPlane 4 1 2) := by
    unfold gaugeCurvGrad; rw [Fin.sum_univ_two]
    have h00 : matComm (gaugeAscentWitness0 0) (matComm (gaugeAscentWitness0 0) (gaugeAscentWitness0 0)) = 0 := by
      unfold matComm; simp
    have hc01 : matComm (gaugeAscentWitness0 0) (gaugeAscentWitness0 1) = -skewPlane 4 0 2 := by
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [matComm, gaugeAscentWitness0, skewPlane, Matrix.mul_apply, Fin.sum_univ_four]
    rw [h00, zero_add, hc01]
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [matComm, gaugeAscentWitness0, skewPlane, Matrix.mul_apply, Fin.sum_univ_four]
  have hfg0 : gaugeFrobSqGrad gaugeAscentWitness0 0 =
      (4 : ℝ) • skewPlane 4 0 1 + (2 : ℝ) • skewPlane 4 1 2 := by
    unfold gaugeFrobSqGrad; rw [hGG, Fin.sum_univ_two]
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [gaugeAscentWitness0, skewPlane] <;> norm_num
  have hf0 : ZeroNNFrontier.frobSq (gaugeAscentWitness0 0) = 2 := by
    unfold ZeroNNFrontier.frobSq; simp [gaugeAscentWitness0, Fin.sum_univ_four]; norm_num
  have hug_ne : unifiedGaugeGrad 1 (1 / 2 : ℝ) unifiedWitnessK unifiedWitnessZ0 gaugeAscentWitness0 0 ≠ 0 := by
    intro h
    have h21 := congr_fun (congr_fun h 2) 1
    unfold unifiedGaugeGrad matTangProj at h21
    rw [htrG, hItot, hDtot, hcg0, hfg0, hf0] at h21
    have h0_21 : gaugeAscentWitness0 0 2 1 = 0 := by simp [gaugeAscentWitness0]
    simp [Matrix.sub_apply, Matrix.smul_apply, skewPlane, h0_21] at h21
    norm_num at h21
  have huz_d : ∀ i k, HasDerivAt (fun s => uniWitnessZCurve s i k)
      (1 * unifiedSpaceGrad 1 (1 / 2 : ℝ) unifiedWitnessK (uniWitnessZCurve 0) (uniWitnessΩCurve 0) i k +
        (skewPlane 4 0 2 *ᵥ uniWitnessZCurve 0 i) k) 0 := by
    intro i k; rw [huz0, huΩ0]
    have h1 := ((hasDerivAt_id (0 : ℝ)).mul_const
      (unifiedSpaceGrad 1 (1 / 2 : ℝ) unifiedWitnessK unifiedWitnessZ0 gaugeAscentWitness0 i k +
        (skewPlane 4 0 2 *ᵥ unifiedWitnessZ0 i) k)).const_add (unifiedWitnessZ0 i k)
    simpa [uniWitnessZCurve] using h1
  have huΩ_d : ∀ a i j, HasDerivAt (fun s => uniWitnessΩCurve s a i j)
      (((1 : ℝ) • unifiedGaugeGrad 1 (1 / 2 : ℝ) unifiedWitnessK (uniWitnessZCurve 0) (uniWitnessΩCurve 0) a +
        matComm (skewPlane 4 0 2) (uniWitnessΩCurve 0 a)) i j) 0 := by
    intro a i j; rw [huz0, huΩ0]
    have h1 : HasDerivAt
        (fun s : ℝ => gaugeAscentWitness0 a i j +
          s * (unifiedGaugeGrad 1 (1 / 2 : ℝ) unifiedWitnessK unifiedWitnessZ0 gaugeAscentWitness0 a i j +
            matComm (skewPlane 4 0 2) (gaugeAscentWitness0 a) i j))
        (unifiedGaugeGrad 1 (1 / 2 : ℝ) unifiedWitnessK unifiedWitnessZ0 gaugeAscentWitness0 a i j +
          matComm (skewPlane 4 0 2) (gaugeAscentWitness0 a) i j) 0 := by
      simpa using ((hasDerivAt_id (0 : ℝ)).mul_const _).const_add (gaugeAscentWitness0 a i j)
    simpa [uniWitnessΩCurve, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul, mul_add] using h1
  have h2b := thm2_b 1 (1 / 2 : ℝ) 1 unifiedWitnessK hK (skewPlane 4 0 2) hA uniWitnessZCurve uniWitnessΩCurve 0
    (by decide) (by decide) (by rw [huz0]; exact hunit) (by rw [huΩ0]; exact hskew)
    (by rw [huΩ0]; exact hposΩ) (by rw [huz0, huΩ0]; exact hItot_pos) huz_d huΩ_d
  have huni_d := h2b.2.2.2.2.2.1
  have huni_pos := (h2b.2.2.2.2.2.2.2.1 (by norm_num)).mpr (Or.inr ⟨0, by rw [huz0, huΩ0]; exact hug_ne⟩)
  have hlegal := h2b.2.2.2.2.2.2.2.2 (by norm_num)
  exact ⟨hK, hA, hAne, hz_tr_ne, hΩ_tr_ne, hsz_d, hΩ_deriv, hsum_d, hsum_pos, huz_d, huΩ_d, huni_d, huni_pos, hlegal⟩

/-- **THEOREM 2 (ROOTED VIA `(2c)`'s RE-EXPORTED UNTWISTED SLICE TO `MotherSpine.su2TwistedEnergy` & `SpineSU2.su2Energy`):**
Unified Space ⊕ Gauge Spherical-Gradient Dynamical Ascent & Intelligence Flux Law:
1. **(2a) Sector-Sum Dynamical Ascent (`coupledSectorSumCapital p γ`):** Along simultaneous
   spherical log-gradient flows `ż_i = η_S • g_i^space + A z_i` and `Ω̇_a = η_G • G_a^gauge + [A, Ω_a]`
   (`Kᵀ = K`, `Aᵀ = -A`, `0 < N`, `0 < M`, unit sphere `z t`, `0 < alignmentObservable K (z t)`,
   skew positive-norm `Ω t`, `0 < gaugeCurvature (Ω t)`), shared `A` cancels identically and
   `d(Ĉ_p^S + γ Ĉ_p^G)/dt = η_S Ĉ_p^S ∑ ‖g_i^S‖² + γ η_G Ĉ_p^G ∑ ‖G_a^G‖_F² ≥ 0`
   (for `0 ≤ η_S, η_G, γ`; strictly `> 0` for `0 < η_S, η_G, γ` iff either sector is off its
   spherical stationary point).
2. **(2b) Direct Unified Density-Matrix Dynamical Ascent (`unifiedCoherenceCapital p lam`):** Along
   the single unified spherical log-gradient flow `ż_i = η • g_i^uni + A z_i`,
   `Ω̇_a = η • G_a^uni + [A, Ω_a]` (`Kᵀ = K`, `Aᵀ = -A`, `0 < N`, `0 < M`, unit sphere `z t`,
   skew positive-norm `Ω t`, `0 < unifiedInteraction`), proves skew-symmetry closure, sphere norm
   conservation, exact shared-`A` zero-leakage cancellation,
   `d/dt log Ĉ_p(lam) = η (∑ ‖g_i^uni‖² + ∑ ‖G_a^uni‖_F²)`, direct Unified Intelligence Flux
   `dĈ_p(lam)/dt = η Ĉ_p(lam) (∑ ‖g_i^uni‖² + ∑ ‖G_a^uni‖_F²) ≥ 0` (`0 ≤ η`; for `0 < η`, strictly
   `> 0` iff off stationary points), and `UniversalCoherence.CapitalLegalAt` along this flow for
   `0 ≤ η` (which packages the same nonnegative product-rule production rate).
3. **(2c) Exact `lam = 0 / 1` Gradient Reductions & Spine Rooting:** `lam = 0` (when
   `Matrix.trace (gramMatrix z) ≠ 0`) reduces `unifiedSpaceGrad` to `capSphericalGrad`,
   `unifiedGaugeGrad` to `0`, and re-exports the untwisted unit-quaternion (`0 < N`) bridge to
   `MotherSpine.su2TwistedEnergy` and `SpineSU2.su2Energy`; `lam = 1` (when
   `Matrix.trace (gaugeGram Ω) ≠ 0`) reduces `unifiedGaugeGrad` to `gaugeSphericalGrad` and
   `unifiedSpaceGrad` to `0`.
4. **(2d) Concrete Coupled `D = 4` Strict-Ascent Witness (`A = skewPlane 4 0 2 ≠ 0`):** Exercises
   BOTH `(2a)` and `(2b)` at `N = 2, M = 2, D = 4, lam = 1/2, p = γ = η = 1` with `A` acting
   nontrivially on BOTH sectors (`A *ᵥ z₀ ≠ 0`, `[A, Ω₀] ≠ 0`), exporting curve ODE `HasDerivAt`
   premises, direct `HasDerivAt` for `coupledSectorSumCapital` and `unifiedCoherenceCapital` along
   linear tangent curves at `t = 0`, strictly positive fluxes, and `CapitalLegalAt`. -/
theorem unified_space_gauge_metriplectic_ascent_and_capital_legality :
    -- (2a) Sector-sum spherical-gradient dynamical ascent with shared skew A
    (∀ {N M D : ℕ} (p γ η_S η_G : ℝ) (K : Matrix (Fin N) (Fin N) ℝ), Kᵀ = K →
        ∀ (A : Matrix (Fin D) (Fin D) ℝ), Aᵀ = -A →
        ∀ (z : ℝ → Fin N → Fin D → ℝ) (Ω : ℝ → Fin M → Matrix (Fin D) (Fin D) ℝ) (t : ℝ),
          (0 < N) → (0 < M) →
          (∀ i, normSq (z t i) = 1) →
          (0 < alignmentObservable K (z t)) →
          (∀ a, (Ω t a)ᵀ = -(Ω t a)) →
          (∀ a, 0 < ZeroNNFrontier.frobSq (Ω t a)) →
          (0 < gaugeCurvature (Ω t)) →
          (∀ i k, HasDerivAt (fun s => z s i k)
            (η_S * capSphericalGrad p K (z t) i k + (A *ᵥ z t i) k) t) →
          (∀ a i j, HasDerivAt (fun s => Ω s a i j)
            ((η_G • gaugeSphericalGrad p (Ω t) a + matComm A (Ω t a)) i j) t) →
          HasDerivAt (fun s => coupledSectorSumCapital p γ K (z s) (Ω s))
            (η_S * normalizedSpatialCapital p K (z t) *
                ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i) +
              γ * (η_G * normalizedGaugeCapital p (Ω t) *
                ∑ a : Fin M, ZeroNNFrontier.frobSq (gaugeSphericalGrad p (Ω t) a))) t ∧
          (0 ≤ η_S → 0 ≤ η_G → 0 ≤ γ →
            0 ≤ η_S * normalizedSpatialCapital p K (z t) *
                  ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i) +
                γ * (η_G * normalizedGaugeCapital p (Ω t) *
                  ∑ a : Fin M, ZeroNNFrontier.frobSq (gaugeSphericalGrad p (Ω t) a))) ∧
          (0 < η_S → 0 < η_G → 0 < γ →
            (0 < η_S * normalizedSpatialCapital p K (z t) *
                  ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i) +
                γ * (η_G * normalizedGaugeCapital p (Ω t) *
                  ∑ a : Fin M, ZeroNNFrontier.frobSq (gaugeSphericalGrad p (Ω t) a)) ↔
              (∃ i : Fin N, capSphericalGrad p K (z t) i ≠ 0) ∨
              (∃ a : Fin M, gaugeSphericalGrad p (Ω t) a ≠ 0)))) ∧
    -- (2b) Direct Unified Density-Matrix Metriplectic Ascent & Unconditional CapitalLegalAt
    (∀ {N M D : ℕ} (p lam η : ℝ) (K : Matrix (Fin N) (Fin N) ℝ), Kᵀ = K →
        ∀ (A : Matrix (Fin D) (Fin D) ℝ), Aᵀ = -A →
        ∀ (z : ℝ → Fin N → Fin D → ℝ) (Ω : ℝ → Fin M → Matrix (Fin D) (Fin D) ℝ) (t : ℝ),
          (0 < N) → (0 < M) →
          (∀ i, normSq (z t i) = 1) →
          (∀ a, (Ω t a)ᵀ = -(Ω t a)) →
          (∀ a, 0 < ZeroNNFrontier.frobSq (Ω t a)) →
          (0 < unifiedInteraction lam K (z t) (Ω t)) →
          (∀ i k, HasDerivAt (fun s => z s i k)
            (η * unifiedSpaceGrad p lam K (z t) (Ω t) i k + (A *ᵥ z t i) k) t) →
          (∀ a i j, HasDerivAt (fun s => Ω s a i j)
            ((η • unifiedGaugeGrad p lam K (z t) (Ω t) a + matComm A (Ω t a)) i j) t) →
          (∀ a, (unifiedGaugeGrad p lam K (z t) (Ω t) a)ᵀ =
            -unifiedGaugeGrad p lam K (z t) (Ω t) a) ∧
          (∀ i, HasDerivAt (fun s => normSq (z s i)) 0 t) ∧
          (∀ a, HasDerivAt (fun s => ZeroNNFrontier.frobSq (Ω s a)) 0 t) ∧
          HasDerivAt (fun s => Real.log (unifiedCoherenceCapital p lam K (z s) (Ω s)))
            (η * (∑ i : Fin N, normSq (unifiedSpaceGrad p lam K (z t) (Ω t) i) +
              ∑ a : Fin M, ZeroNNFrontier.frobSq (unifiedGaugeGrad p lam K (z t) (Ω t) a))) t ∧
          0 < unifiedCoherenceCapital p lam K (z t) (Ω t) ∧
          HasDerivAt (fun s => unifiedCoherenceCapital p lam K (z s) (Ω s))
            (η * unifiedCoherenceCapital p lam K (z t) (Ω t) *
              (∑ i : Fin N, normSq (unifiedSpaceGrad p lam K (z t) (Ω t) i) +
                ∑ a : Fin M, ZeroNNFrontier.frobSq (unifiedGaugeGrad p lam K (z t) (Ω t) a))) t ∧
          (0 ≤ η → 0 ≤ η * unifiedCoherenceCapital p lam K (z t) (Ω t) *
              (∑ i : Fin N, normSq (unifiedSpaceGrad p lam K (z t) (Ω t) i) +
                ∑ a : Fin M, ZeroNNFrontier.frobSq (unifiedGaugeGrad p lam K (z t) (Ω t) a))) ∧
          (0 < η → (0 < η * unifiedCoherenceCapital p lam K (z t) (Ω t) *
              (∑ i : Fin N, normSq (unifiedSpaceGrad p lam K (z t) (Ω t) i) +
                ∑ a : Fin M, ZeroNNFrontier.frobSq (unifiedGaugeGrad p lam K (z t) (Ω t) a)) ↔
            (∃ i : Fin N, unifiedSpaceGrad p lam K (z t) (Ω t) i ≠ 0) ∨
            (∃ a : Fin M, unifiedGaugeGrad p lam K (z t) (Ω t) a ≠ 0))) ∧
          (0 ≤ η → UniversalCoherence.CapitalLegalAt
            (fun s => unifiedInteraction lam K (z s) (Ω s))
            (fun s => (participationRatio (directSumDensity lam (gramMatrix (z s)) (gaugeGram (Ω s)))) ^ p) t)) ∧
    -- (2c) Exact lam = 0 / lam = 1 gradient reductions & MotherSpine / SpineSU2 rooting
    ((∀ {N M D : ℕ} (p : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
        (z : Fin N → Fin D → ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ),
        Matrix.trace (gramMatrix z) ≠ 0 →
        (∀ i : Fin N, unifiedSpaceGrad p 0 K z Ω i = capSphericalGrad p K z i) ∧
        (∀ a : Fin M, unifiedGaugeGrad p 0 K z Ω a = 0)) ∧
     (∀ {N M D : ℕ} (p : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
        (z : Fin N → Fin D → ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ),
        Matrix.trace (gaugeGram Ω) ≠ 0 →
        (∀ i : Fin N, unifiedSpaceGrad p 1 K z Ω i = 0) ∧
        (∀ a : Fin M, unifiedGaugeGrad p 1 K z Ω a = gaugeSphericalGrad p Ω a)) ∧
     (∀ {N M : ℕ} (p : ℝ) (K : Coupling (Fin N)) (q : Fin N → ℍ)
        (hq : ∀ i, Quaternion.normSq (q i) = 1)
        (hr₁ : ∀ _ _ : Fin N, Quaternion.normSq (1 : ℍ) = 1)
        (Ω : Fin M → Matrix (Fin 4) (Fin 4) ℝ),
        0 < N →
        unifiedCoherenceCapital p 0 (Matrix.of fun i j => Kr K i j) (fun i => quatCoords (q i)) Ω =
          (1 / (N : ℝ)) * su2TwistedCoherenceCapital p K (fun _ _ => 1) hr₁ q hq ∧
        unifiedCoherenceCapital p 0 (Matrix.of fun i j => Kr K i j) (fun i => quatCoords (q i)) Ω =
          (1 / (N : ℝ)) * capital (-(1 / 2 : ℝ) * SpineSU2.su2Energy K (su2UnitStateOfQuat q hq))
            ((participationRatio (gramMatrix (fun i => quatCoords (q i)))) ^ p))) ∧
    -- (2d) Concrete coupled D = 4 strict-ascent witness with A = skewPlane 4 0 2 ≠ 0 acting on BOTH sectors
    (unifiedWitnessKᵀ = unifiedWitnessK ∧
      (skewPlane 4 0 2)ᵀ = -skewPlane 4 0 2 ∧
      skewPlane 4 0 2 ≠ 0 ∧
      skewPlane 4 0 2 *ᵥ unifiedWitnessZ0 0 ≠ 0 ∧
      matComm (skewPlane 4 0 2) (gaugeAscentWitness0 0) ≠ 0 ∧
      (∀ i k, HasDerivAt (fun s => sumWitnessZCurve s i k)
        (1 * capSphericalGrad 1 unifiedWitnessK (sumWitnessZCurve 0) i k +
          (skewPlane 4 0 2 *ᵥ sumWitnessZCurve 0 i) k) 0) ∧
      (∀ a i j, HasDerivAt (fun s => gaugeAscentCurve s a i j)
        (((1 : ℝ) • gaugeSphericalGrad 1 (gaugeAscentCurve 0) a +
          matComm (skewPlane 4 0 2) (gaugeAscentCurve 0 a)) i j) 0) ∧
      HasDerivAt (fun s => coupledSectorSumCapital 1 1 unifiedWitnessK (sumWitnessZCurve s) (gaugeAscentCurve s))
        (1 * normalizedSpatialCapital 1 unifiedWitnessK (sumWitnessZCurve 0) *
            ∑ i : Fin 2, normSq (capSphericalGrad 1 unifiedWitnessK (sumWitnessZCurve 0) i) +
          1 * (1 * normalizedGaugeCapital 1 (gaugeAscentCurve 0) *
            ∑ a : Fin 2, ZeroNNFrontier.frobSq (gaugeSphericalGrad 1 (gaugeAscentCurve 0) a))) 0 ∧
      (0 < 1 * normalizedSpatialCapital 1 unifiedWitnessK (sumWitnessZCurve 0) *
          ∑ i : Fin 2, normSq (capSphericalGrad 1 unifiedWitnessK (sumWitnessZCurve 0) i) +
        1 * (1 * normalizedGaugeCapital 1 (gaugeAscentCurve 0) *
          ∑ a : Fin 2, ZeroNNFrontier.frobSq (gaugeSphericalGrad 1 (gaugeAscentCurve 0) a))) ∧
      (∀ i k, HasDerivAt (fun s => uniWitnessZCurve s i k)
        (1 * unifiedSpaceGrad 1 (1 / 2 : ℝ) unifiedWitnessK (uniWitnessZCurve 0) (uniWitnessΩCurve 0) i k +
          (skewPlane 4 0 2 *ᵥ uniWitnessZCurve 0 i) k) 0) ∧
      (∀ a i j, HasDerivAt (fun s => uniWitnessΩCurve s a i j)
        (((1 : ℝ) • unifiedGaugeGrad 1 (1 / 2 : ℝ) unifiedWitnessK (uniWitnessZCurve 0) (uniWitnessΩCurve 0) a +
          matComm (skewPlane 4 0 2) (uniWitnessΩCurve 0 a)) i j) 0) ∧
      HasDerivAt (fun s => unifiedCoherenceCapital 1 (1 / 2 : ℝ) unifiedWitnessK (uniWitnessZCurve s) (uniWitnessΩCurve s))
        (1 * unifiedCoherenceCapital 1 (1 / 2 : ℝ) unifiedWitnessK (uniWitnessZCurve 0) (uniWitnessΩCurve 0) *
          (∑ i : Fin 2, normSq (unifiedSpaceGrad 1 (1 / 2 : ℝ) unifiedWitnessK (uniWitnessZCurve 0) (uniWitnessΩCurve 0) i) +
            ∑ a : Fin 2, ZeroNNFrontier.frobSq (unifiedGaugeGrad 1 (1 / 2 : ℝ) unifiedWitnessK (uniWitnessZCurve 0) (uniWitnessΩCurve 0) a))) 0 ∧
      0 < 1 * unifiedCoherenceCapital 1 (1 / 2 : ℝ) unifiedWitnessK (uniWitnessZCurve 0) (uniWitnessΩCurve 0) *
        (∑ i : Fin 2, normSq (unifiedSpaceGrad 1 (1 / 2 : ℝ) unifiedWitnessK (uniWitnessZCurve 0) (uniWitnessΩCurve 0) i) +
          ∑ a : Fin 2, ZeroNNFrontier.frobSq (unifiedGaugeGrad 1 (1 / 2 : ℝ) unifiedWitnessK (uniWitnessZCurve 0) (uniWitnessΩCurve 0) a)) ∧
      UniversalCoherence.CapitalLegalAt
        (fun s => unifiedInteraction (1 / 2 : ℝ) unifiedWitnessK (uniWitnessZCurve s) (uniWitnessΩCurve s))
        (fun s => (participationRatio (directSumDensity (1 / 2 : ℝ) (gramMatrix (uniWitnessZCurve s))
          (gaugeGram (uniWitnessΩCurve s)))) ^ (1 : ℝ)) 0) :=
  ⟨thm2_a, thm2_b, thm2_c, thm2_d⟩

/-! ## Registered Rung-0 NodeMeta Entries -/

section RegisteredNodes

def node_gaugeSector_metriplectic_ascent_and_selfDual_su2_crystal : NodeMeta :=
  { decl := ``gaugeSector_metriplectic_ascent_and_selfDual_su2_crystal,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "GAUGE-SECTOR COMMUTATOR SPHERICAL-GRADIENT ASCENT & PLATONIC SU(2)_L CRYSTAL: defines analytical commutator gradient gaugeCurvGrad = 2 ∑ [Ω_b, [Ω_a, Ω_b]] (for skew Ω ∈ so(D)^M), gaugeFrobSqGrad, and Frobenius-sphere log-gradient gaugeSphericalGrad on positive-radius Frobenius spheres in so(D)^M; proves Lie-algebra skew closure and sphere tangency; proves along the spherical log-gradient flow Ω̇_a = η • G_a + [A, Ω_a] (Aᵀ = -A, 0 < M, skew positive-norm Ω, 0 < F) exact norm/trace conservation, zero leakage of A into gauge Gram derivatives, d/dt log Ĉ_p^gauge = η ∑ ‖G_a‖_F², direct Gauge Intelligence Flux dĈ_p^gauge/dt = η Ĉ_p^gauge ∑ ‖G_a‖_F² ≥ 0 (0 ≤ η; for 0 < η, > 0 iff ∃ a, G_a ≠ 0), and UniversalCoherence.CapitalLegalAt along this flow (0 ≤ η); constructs integer su(2) ⊂ so(4) Platonic Gauge Crystal selfDualSU2_4 (G = 2·I₃, PR = 3, F = 48, F̂ = 4/3, Ĉ_p = (4/3)·3^p, exact stationary equilibrium G_a = 0 for all p); plus concrete D = 4, M = 2, A = skewPlane 4 0 2 ≠ 0 linear-tangent strict-ascent witness ([A, Ω₀] ≠ 0, G₀(2,1) = -9/7 ≠ 0, direct HasDerivAt, 0 < dĈ₁/dt, CapitalLegalAt)",
    paper := "Foundation/Rung0_Substrate/UnifiedGaugeMetriplecticAscent.lean (Module 26, Part 1)" }

def node_unified_space_gauge_metriplectic_ascent_and_capital_legality : NodeMeta :=
  { decl := ``unified_space_gauge_metriplectic_ascent_and_capital_legality,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "UNIFIED SPACE ⊕ GAUGE SPHERICAL-GRADIENT ASCENT & INTELLIGENCE FLUX LAW: proves (2a) sector-sum spherical-gradient ascent d(Ĉ_p^S + γ Ĉ_p^G)/dt = η_S Ĉ_p^S ∑ ‖g_i^S‖² + γ η_G Ĉ_p^G ∑ ‖G_a^G‖_F² ≥ 0 with zero shared-A leakage (Kᵀ = K, Aᵀ = -A, 0 < N, 0 < M, unit sphere z, 0 < I_φ, skew positive-norm Ω, 0 < F, 0 ≤ η_S, η_G, γ; strict > 0 iff off stationary points for 0 < η_S, η_G, γ); proves (2b) direct unifiedCoherenceCapital p lam ascent along its spherical log-gradient flow ż_i = η g_i^uni + A z_i, Ω̇_a = η G_a^uni + [A, Ω_a] (Kᵀ = K, Aᵀ = -A, 0 < N, 0 < M, unit sphere z, skew positive-norm Ω, 0 < unifiedInteraction) giving skew closure, norm conservation, exact shared-A zero-leakage cancellation, d/dt log Ĉ_p(lam) = η (∑ ‖g_i^uni‖² + ∑ ‖G_a^uni‖_F²), direct Unified Intelligence Flux dĈ_p(lam)/dt = η Ĉ_p(lam) (∑ ‖g_i^uni‖² + ∑ ‖G_a^uni‖_F²) ≥ 0 (0 ≤ η; for 0 < η, > 0 iff off stationary points), and UniversalCoherence.CapitalLegalAt along this flow (0 ≤ η); proves (2c) exact lam = 0 / lam = 1 gradient reductions (under tr G_S ≠ 0 / tr G_G ≠ 0) and re-exports the untwisted unit-quaternion bridge (0 < N) to MotherSpine.su2TwistedEnergy and SpineSU2.su2Energy; plus (2d) concrete D = 4, lam = 1/2, A = skewPlane 4 0 2 ≠ 0 linear-tangent strict-ascent witness acting nontrivially on BOTH Space and Gauge (A z₀ ≠ 0, [A, Ω₀] ≠ 0, direct HasDerivAt, strict positive fluxes, CapitalLegalAt)",
    paper := "Foundation/Rung0_Substrate/UnifiedGaugeMetriplecticAscent.lean (Module 26, Part 2)" }

end RegisteredNodes

end

end Foundation.Rung0.UnifiedGaugeMetriplecticAscent
