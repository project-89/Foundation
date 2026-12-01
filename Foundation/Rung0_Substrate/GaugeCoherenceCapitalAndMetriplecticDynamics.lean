/-
Rung 0 (substrate) — UNIFIED SPACE–TRAJECTORY COHERENCE CAPITAL, NON-ABELIAN GAUGE-SECTOR
COHERENCE CAPITAL, FRUSTRATED SU(2) HOLONOMY CEILING, FILLER-TRANSPARENT SUBSPACE
GAUGE FOLDING, & CONTENT-ADDRESSED ROUTING STATIONARITY / BILINEAR SADDLE LAWS (Module 25).

Unifies static spatial Coherence Capital (`CoherenceCapitalPlatonicLohe`, `Capital`,
`UniversalCoherenceProduction`) with the non-Abelian gauge / trajectory sector (`MotherSpine`,
`SpineSU2`, `NetworkComposition`, `SpectralLoheNystromDuality`, `FoldCoreGaugeCapitalBridge`,
`PlatonicProcrustes`, `ZeroNNFrontierTheorems`).

WHAT IS PROVEN (6 registered headline theorems with `NodeMeta` declarations; 0 `sorry`, standard
Lean axioms `[propext, Classical.choice, Quot.sound]` only):

1. **Space–Trajectory Gauge Invariance, Noether Conservation & Metriplectic Split
   (`coherenceCapital_gauge_invariance_and_metriplectic_split`, `root := .rooted` via
   `MotherSpine.su2TwistedEnergy` and `SpineSU2.su2Energy`):**
   - **(a) Global `O(D)` Invariance:** For every orthogonal matrix `Q : Matrix (Fin D) (Fin D) ℝ`
     (`IsOrthogonal Q`, including both rotations and reflections), mapping `z i ↦ Q *ᵥ z i` leaves
     `gramMatrix`, `alignmentObservable`, `participationRatio`, and `spectralCoherenceCapital`
     identically invariant.
   - **(b) Local `SU(2)` Gauge Invariance on the Mother Spine & `r ≡ 1` Spine/Euclidean Bridge:**
     Defines `su2TwistedAlignment K r hr q hq := -(1 / 2) * MotherSpine.su2TwistedEnergy K ...` and
     `su2TwistedCoherenceCapital p K r hr q hq := capital (su2TwistedAlignment ...) (PR(G(q))^p)`.
     Proves exact invariance of `su2TwistedAlignment` under EVERY local site-dependent `SU(2)`
     gauge transformation `q i ↦ g i * q i`, `r i j ↦ g i * r i j * star (g j)`; exact invariance
     of `gramMatrix (quatCoords ∘ q)` and `su2TwistedCoherenceCapital` under every global `SU(2)`
     rotation `g₀ ∈ S³`; AND the exact untwisted `r ≡ 1` bridge identifying
     `su2TwistedAlignment K 1 = -(1/2) * SpineSU2.su2Energy K = alignmentObservable (Kr K) (quatCoords ∘ q)`
     and `su2TwistedCoherenceCapital p K 1 = spectralCoherenceCapital p (Kr K) (quatCoords ∘ q)`.
   - **(c) Noether Conservation under Skew-Symmetric Gauge Flow:** Along any curve
     `z : ℝ → Fin N → Fin D → ℝ` satisfying `ż_i(t) = Ω *ᵥ z_i(t)` (`Ωᵀ = -Ω`), proves exact
     instantaneous conservation (`HasDerivAt ... 0 t`) of every norm `normSq (z s i)`, every
     Gram entry `dot (z s i) (z s j)`, `alignmentObservable`, and (whenever `0 < frobSq (G (z t))`,
     which automatically implies `0 < PR (G (z t))`) both `participationRatio` and
     `spectralCoherenceCapital p K (z s)` (`dC_p/dt = 0`).
   - **(d) Exact Metriplectic Space + Trajectory Split, Intelligence Flux (`I = dC_p/dt ≥ 0`), & Non-Vacuity Witness (`1e`):**
     Along `ż_i(t) = η • capSphericalGrad p K (z t) i + Ω *ᵥ z_i(t)` (`Ωᵀ = -Ω`, symmetric
     `Kᵀ = K`, `0 < N`, unit sphere `∀ i, normSq (z t i) = 1`, `0 < I_φ`), proves the
     skew-symmetric gauge velocity drops out identically from EVERY Gram derivative
     `d/dt dot(z_i, z_j)`, yields exact sphere tangency (`d/dt ‖z_i‖² = 0`), achieves exact
     log-capital rate `d/dt log C_p = η * ∑ i, normSq (g_i)` AND exact direct **Intelligence Flux**
     `dC_p/dt = η * C_p(z t) * ∑ i, normSq (g_i)` (`≥ 0` for `0 ≤ η`; for `0 < η`, strictly `> 0`
     iff off spherical stationary points `∃ i, g_i ≠ 0`). Part `(1e)` instantiates `(1d)` concretely
     on `N = 2, D = 2, p = 1, η = 1` with nontrivial `Ω = skewPlane 2 0 1` and strict ascent `> 0`.

2. **Frustrated `SU(2)` Plaquette Holonomy Ceiling & Pure-Imaginary Curved-Plaquette Witness
   (`frustrated_su2_holonomy_ceiling_and_pure_imaginary_witness`, `root := .rooted` via
   `MotherSpine.su2TwistedEnergy`):**
   - **(a)/(b) Gauge-Invariant Holonomy Ceiling on Any 3-Site `SU(2)` Plaquette:** For any
     unit-quaternion 3-cycle connection `(r₀₁, r₁₂, r₂₀)` (`normSq = 1`) with Wilson plaquette
     holonomy `W := r₀₁ * r₁₂ * r₂₀`, proves `⟪q₀, r₀₁ q₁⟫ + ⟪q₁, r₁₂ q₂⟫ + ⟪q₂, r₂₀ q₀⟫ ≤ 3 - (1 - W.re) / 3`
     (strictly `< 3` whenever `W ≠ 1`) and full bond saturation iff `W = 1`; and for EVERY
     reciprocal 3-site unit connection `r` (`∀ i j, r j i = star (r i j)`) with holonomy
     `W = r 0 1 * r 1 2 * r 2 0`, roots this directly onto `MotherSpine.su2TwistedEnergy`:
     `su2TwistedAlignment triCoupling r hr q hq = 2 * (⟪q 0, r 0 1 q 1⟫ + ⟪q 1, r 1 2 q 2⟫ + ⟪q 2, r 2 0 q 0⟫) ≤ 6 - (2 / 3) * (1 - W.re)`
     (strictly `< 6` whenever `W ≠ 1`, attaining `6` iff `W = 1`).
   - **(c) Pure-Imaginary Reciprocal Curved Witness (`(i, j, k)`, `W = -1`):** Exports reciprocity
     of `curvedTriConn` (`r_{ji} = star r_{ij}`) and holonomy `W = -1`; in this zero-real-part
     off-diagonal gauge (`r_{ij}.re = 0` for `i ≠ j`), every uniform coordinate state `fun _ => u` (`normSq u = 1`) has
     `PR = 1`, `su2TwistedAlignment = 0`, and `su2TwistedCoherenceCapital = 0`, whereas the
     mutually orthogonal frame `brokenTriState := ![1, -i, -k]` achieves `gramMatrix = 1`,
     `PR = 3`, `su2TwistedAlignment = 2 > 0`, and `su2TwistedCoherenceCapital p = 2 * 3 ^ p > 0`.

3. **Gauge-Sector Coherence Capital on `so(D)` & Non-Abelian Curvature Separation
   (`gaugeSector_coherenceCapital_nonabelian_separation`, `root := .mathematics`):**
   - Defines `gaugeGram`, Yang–Mills commutator `gaugeCurvature`, `gaugeCoherenceCapital`, and
     scale-invariant `normalizedGaugeCapital`.
   - Proves: (a) exact adjoint `O(D)` invariance (`Ω a ↦ Q * Ω a * Qᵀ` for `IsOrthogonal Q`);
     (b) `gaugeGram Ω` is `PosSemidef` and `gaugeCurvature`, `gaugeCoherenceCapital`, and
     `normalizedGaugeCapital` are all `≥ 0`;
     (c) exact vanishing (`= 0`) of curvature, `gaugeCoherenceCapital`, and `normalizedGaugeCapital`
     for EVERY pairwise commuting family (including Cartan tori) and EVERY rank-1 single-axis
     family (`Ω a = θ a • Ω₀`);
     (d) exact `c`-scale invariance (`0 < c`) of `participationRatio (gaugeGram (c • Ω))` and
     `normalizedGaugeCapital p (c • Ω)`;
     (e) concrete norm-matched `D = 4, M = 2` separation between non-Abelian `so(3) ⊂ so(4)`
     (`gaugeGram = 1`, `PR = 2`, `gaugeCurvature = 2`, `gaugeCoherenceCapital p = 2 * 2^p > 0`,
     `normalizedGaugeCapital p = (1/2) * 2^p > 0`) and commuting Cartan `so(2) ⊕ so(2) ⊂ so(4)`
     (`gaugeGram = 1`, `PR = 2`, `gaugeCurvature = 0`, `gaugeCoherenceCapital p = 0`,
     `normalizedGaugeCapital p = 0`).

4. **Filler-Transparency & Subspace-Factored Associative Gauge Folding
   (`filler_transparency_and_subspace_factored_gauge_fold`, `root := .mathematics` via
   `FoldCoreGaugeCapitalBridge` & `PlatonicProcrustes`):**
   - **(a)** For `GaugeFoldState` packets (`R, z`), proves exact trailing filler-transparency of
     the cumulative orthogonal factor `.R`: for orthogonal `s.R`, `(gaugeFoldComp f s).R = s.R ↔ f.R = 1`,
     and folding any finite list of identity-rotation packets via `foldTrailing` leaves `.R`
     identically `s.R`.
   - **(b)/(c)** Defines block-diagonal subspace-factored `blockDiagIdRot D₁ D₂ Q := I_{D₁} ⊕ Q`
     on `Fin (D₁ + D₂)` and proves: `O(D₂)` orthogonality preservation (`IsOrthogonal Q → IsOrthogonal (I ⊕ Q)`),
     exact monoid homomorphism (`1` and `*`), exact invariance of all base/radar coordinates `i < D₁`,
     exact isometric fiber transport (`normSq (Q *ᵥ w₂) = normSq w₂`), additive base-plus-fiber
     inner-product splitting, AND a concrete non-Abelian `SO(3)` fiber witness (`D₁ = 1, D₂ = 3`)
     with `Q₁ * Q₂ ≠ Q₂ * Q₁` and `(I₁ ⊕ Q₁)(I₁ ⊕ Q₂) ≠ (I₁ ⊕ Q₂)(I₁ ⊕ Q₁)` while fixing the base slot.

5. **Content-Addressed Softmax Routing: Stationarity, Bilinear Saddle & Collision Dilution
   (`balanced_routing_stationarity_bilinear_saddle_and_collision_dilution`, `root := .mathematics`):**
   - **(a) Exact Uniform-Routing Logit Derivative (`0 < M`):** at `s = fun _ => c`,
     `HasDerivAt (fun t => routingLoss (Function.update (fun _ => c) k t) v y) ((1 / M) * dot (meanVec v - y) (v k - meanVec v)) c`.
   - **(b) Query-Independent Balanced-Batch Stationarity & Exact Global Minimum (`0 < M`):**
     Under balanced target-mean invariance `∑ q, y q = (Q : ℝ) • meanVec v`, proves vanishing
     batch residual `∑ q, (meanVec v - y q) = 0`, vanishing uniform-routing logit gradient, AND
     the exact bias-variance identity `∑ q, routingLoss s v (y q) = (Q / 2) * normSq (routedOut s v - meanVec v) + (1 / 2) * ∑ q, normSq (meanVec v - y q)`,
     certifying uniform routing `s ≡ c` as a **global minimum** of the query-independent batch loss.
   - **(b') Concrete Query-Dependent Bilinear Routing Saddle (`bilinearSaddleLoss`):** On 2-block,
     2-query query-dependent bilinear routing `s_q(u, w)_b = u * w * (feat q * feat b)`, proves
     exact zero first partials at `(0, 0)` (`HasDerivAt ... 0 0` in both `u` and `w`) AND strict
     opposite curvature along diagonal vs. anti-diagonal for EVERY `t ≠ 0`:
     `bilinearSaddleLoss t t < bilinearSaddleLoss 0 0 < bilinearSaddleLoss t (-t)`.
   - **(c)/(d) Collision Dilution vs. Unique-Identity Separation & Concrete Witnesses:** For
     `v b = basisVecC C (lbl b)` and `y = basisVecC C cStar` (`0 < M`), EVERY block `b` sharing
     `lbl b = cStar` receives the exact same nonpositive gradient `-(1 / M) * normSq (y - meanVec v) ≤ 0`,
     strictly `< 0` whenever `∃ b', lbl b' ≠ cStar`; conversely, when `lbl` is injective (`2 ≤ M`,
     requiring `M ≤ C`), the unique true block `bStar` receives `-(M - 1) / M^2 < 0` while EVERY
     wrong block `b ≠ bStar` receives strictly positive `+1 / M^2 > 0`. Part `(5d)` instantiates
     both regimes concretely (`M = 4, C = 2` colliding twins `-1/8 < 0`; `M = 3, C = 3` injective
     `-2/9 < 0` vs `+1/9 > 0`).

6. **Unified Space ⊕ Gauge Density-Matrix Coherence Capital, Conditional Intelligence Flux Bridge
   & Joint Jacobi-Noether Boundary
   (`unified_space_gauge_density_coherence_capital_and_intelligence_flux`, `root := .rooted` via
   `(6a)`'s untwisted unit-quaternion bridge to `MotherSpine.su2TwistedEnergy` and `SpineSU2.su2Energy`):**
   Unifies the Spatial and Gauge sectors inside ONE block-diagonal matrix
   `directSumDensity lam G_S G_G := ((1 - lam) • ρ_S) ⊕ (lam • ρ_G)` (proved `PosSemidef` for
   `(gramMatrix z, gaugeGram Ω)` on `lam ∈ [0, 1]`, and unit-trace under `0 < tr, 0 < frobSq` on both blocks)
   and ONE scale-free interaction `unifiedInteraction lam K z Ω := (1 - lam) * (I_φ / tr G_S) + lam * (F / (tr G_G)²)`
   defining `unifiedCoherenceCapital p lam K z Ω := capital (unifiedInteraction ...) (PR(ρ_total)^p)`:
   - **(a) Exact Sector Reductions & `MotherSpine` / `SpineSU2` Rooting:** Whenever `tr ≠ 0, frobSq ≠ 0`
     on the active block, `lam = 0` recovers exact `normalizedSpatialCapital p K z` and `lam = 1`
     recovers exact `normalizedGaugeCapital p Ω`; on unit quaternions (`0 < N`),
     `normalizedSpatialCapital p (Kr K) (quatCoords ∘ q)` equals
     `(1 / N) * su2TwistedCoherenceCapital p K 1 q = (1 / N) * capital (-(1/2) * SpineSU2.su2Energy K ...) (PR^p)`.
   - **(b) Joint `O(D)` Invariance & Independent `(c₁, c₂)` Scale Invariance:** Simultaneous
     `(z i ↦ Q *ᵥ z i, Ω a ↦ Q * Ω a * Qᵀ)` (`IsOrthogonal Q`) AND independent positive rescaling
     `(z i ↦ c₁ • z i, Ω a ↦ c₂ • Ω a)` leave `directSumDensity`, `unifiedInteraction`,
     `unifiedCoherenceCapital`, and `coupledSectorSumCapital` identically invariant.
   - **(c) PSD Density Matrix (`lam ∈ [0, 1]`), Additive Dimensionality Ceiling & Unique Optimal Balance:**
     For every `lam ∈ [0, 1]`, both `gramMatrix z` and `directSumDensity lam (gramMatrix z) (gaugeGram Ω)`
     are `PosSemidef`; and for arbitrary blocks with `0 < tr G_S, frobSq G_S, tr G_G, frobSq G_G` and
     every `lam : ℝ`, `tr(ρ_total) = 1`, `PR(ρ_total) = 1 / ((1 - lam)² / P_S + lam² / P_G) ≤ P_S + P_G`,
     with equality iff `lam = P_G / (P_S + P_G) ∈ (0, 1)` (strictly exceeding `max P_S P_G`).
   - **(d) Concrete Non-Abelian Dominance & Zero-Free-Riding Sister Law (`K = 1`):** Pairing `brokenTriState`
     (`N = 3, D = 4, P_S = 3`, identity coupling `K = 1`) with `so3Pair4` (`P_G = 2`) vs `cartanPair4`
     (`P_G = 2`): at `lam* = 2 / 5`, `PR(ρ_total) = 5 > max(3, 2)`; for EVERY `lam ∈ (0, 1)` and `p : ℝ`,
     `unifiedCoherenceCapital` strictly separates `so(3)` over commuting Cartan; and for EVERY
     `γ > 0`, `coupledSectorSumCapital p γ` has exact zero free-riding (commuting Cartan adds `0`,
     while `so(3)` adds strictly `> 0`).
   - **(e) Conditional Intelligence Flux Bridge (`I := dC/dt`, `0 ≤ I ↔ CapitalLegalAt`), Joint
     Jacobi-Noether Conservation (`I = 0`), & Concrete Tangent-Line Witness:** Bridges
     `deriv (unifiedCoherenceCapital ...)` directly to `Capital.capital_deriv` and
     `UniversalCoherence.CapitalLegalAt` (`0 ≤ deriv (unifiedCoherenceCapital ...) t ↔ CapitalLegalAt`,
     conditional product-rule algebra), proves via the matrix Jacobi identity that on the
     nondegenerate locus (`0 < tr` and `0 < frobSq` for both `gramMatrix (z t)` and `gaugeGram (Ω t)`
     at `t`), simultaneous skew-symmetric motion of BOTH space (`ż_i = A *ᵥ z_i`) and gauge generators
     (`Ω̇_a = A * Ω_a - Ω_a * A`, `Aᵀ = -A`) sits on the exact zero-flux Noether boundary
     (`HasDerivAt ... 0 t`, `I = 0`), and instantiates `(6e-ii)` concretely via first-order tangent
     lines at `t = 0, D = 4` with `A = skewPlane 4 0 1 ≠ 0` on `(brokenTriState, so3Pair4)`.

HARD BOUNDARY (do not round up):
- **Theorem 1:** All continuous-time statements are pointwise `HasDerivAt` identities along supplied
  differentiable curves `z : ℝ → Fin N → Fin D → ℝ` (and `(1e)` uses a first-order tangent line at
  `t = 0`, not a full global ODE trajectory); global ODE existence/uniqueness and long-time
  convergence to global optima are NOT proved here. In `(1d)`, `capSphericalGrad` is by construction
  the Riemannian spherical log-gradient of `C_p` (not the spine's autonomous dynamics); the nontrivial
  content is exact zero-leakage cancellation of `Ω` from every Gram derivative and the closed-form
  flux identity. `IsOrthogonal Q` spans all of `O(D)` (both proper rotations and reflections). Parts
  `(1a)/(1c)/(1d)` are bridged to `MotherSpine` and `SpineSU2.su2Energy` at the untwisted slice `r ≡ 1`
  inside `(1b)`.
- **Theorem 2:** The holonomy ceiling `3 - (1 - W.re) / 3` (and `6 - (2/3)(1 - W.re)` on
  `su2TwistedAlignment triCoupling`) is a gauge-invariant universal Cauchy–Schwarz bound for all
  `W ∈ S³` (not the tighter geodesic `3 cos(θ/3)` curve); curved connections (`W ≠ 1`) root via
  `MotherSpine.su2TwistedEnergy` (outside `SpineSU2.su2Energy`'s untwisted slice). Crucially,
  `(2c)`'s vanishing of uniform states `(u, u, u)` (`su2TwistedAlignment = 0, C_p = 0`) is a
  property of the **pure-imaginary off-diagonal zero-real-part gauge** (`r_{ij}.re = 0` for `i ≠ j`;
  diagonal `r_{ii} = 1` does not enter `triCoupling`), NOT forced solely by `W ≠ 1`: the flat
  connection `(i, j, -k)` (`W = +1`) also vanishes on `(u, u, u)`, while the locally gauge-equivalent
  curved connection `(e^{iπ/3}, e^{iπ/3}, e^{iπ/3})` (`W = -1`) gives `su2TwistedAlignment = 3` on
  `(u, u, u)`. `gramMatrix (quatCoords ∘ q)` is globally `SU(2)`-invariant, not locally site-dependent
  gauge-invariant.
- **Theorem 3:** Formalizes finite-dimensional matrix invariants on `Matrix (Fin D) (Fin D) ℝ`.
  At the degenerate zero family `Ω = 0` (or `M = 0`, `D = 0`), `participationRatio` and
  `normalizedGaugeCapital` identities in `(3c)`/`(3d)` hold via Lean's `0 / 0 = 0` convention;
  all denominators are strictly positive whenever `Ω ≠ 0`. No empirical training or LM claim is proved.
- **Theorem 4:** `(4a)` certifies invariance of the cumulative orthogonal component `.R` only
  (the translation component `.z` shifts by `f.z` whenever `f.z ≠ 0`); `IsOrthogonal Q` covers all
  of `O(D₂)` (with concrete `det = 1` non-Abelian `SO(3)` witness in `(4c)`). No neural-network
  runtime equivalence is formalized.
- **Theorem 5:** Analyzes quadratic loss under softmax routing (not cross-entropy or AdamW).
  In `(5b)`, query-independent balanced-batch uniform routing is a **global minimum** (never a
  saddle); genuine saddle geometry requires query-dependent bilinear parameterization as proved in
  `(5b')`. In `(5c-ii)`, `Function.Injective lbl` is satisfiable only when `M ≤ C` (witnessed at
  `M = C = 3` in `(5d)`).
- **Theorem 6:** `directSumDensity lam (gramMatrix z) (gaugeGram Ω)` is a unit-trace `PosSemidef`
  density matrix on `lam ∈ [0, 1]` whenever `0 < tr` and `0 < frobSq` on both Gram blocks; the
  trace-1 and `PR` algebraic identities in `(6c)` hold for all `lam : ℝ` on arbitrary positive-trace /
  positive-`frobSq` matrices, though outside `[0, 1]` the block matrix is indefinite (not PSD). In
  `(6b)`, independent `(c₁, c₂)` rescaling holds at degenerate `z = 0` or `Ω = 0` via Lean's
  `0 / 0 = 0` convention (all denominators are strictly positive whenever `z ≠ 0` and `Ω ≠ 0`).
  In `(6e-ii)`, zero-flux conservation requires the nondegenerate locus (`0 < tr` and `0 < frobSq`
  for both `gramMatrix (z t)` and `gaugeGram (Ω t)` at `t`) — without those guards, a curve passing
  through `z(t) = 0` or `Ω(t) = 0` can suffer a `0 / 0 = 0` jump discontinuity; `(6e-iii)` witnesses
  `(6e-ii)` on first-order tangent lines at `t = 0`. Theorem 6's `root := .rooted` enters strictly
  through `(6a)`'s untwisted `lam = 0` unit-quaternion bridge to `MotherSpine.su2TwistedEnergy` and
  `SpineSU2.su2Energy`, whereas `Capital` and `UniversalCoherence` are `.unrooted` algebraic
  definitions and `(6b)–(6e)` live in finite-dimensional matrix mathematics. `unifiedCoherenceCapital`
  compares norm-matched non-Abelian vs. commuting gauge families cleanly at any fixed `lam ∈ (0, 1)`,
  whereas comparing `lam ∈ (0, 1)` with a commuting gauge block against pure space `lam = 0` can
  still lift `PR(ρ_total)` via the commuting block's axes even when `normalizedGaugeCurv = 0` — for
  strict zero free-riding over pure space, use `coupledSectorSumCapital` proved in `(6d)` (using
  `K = 1`). Finally, `(6e-i)`'s `CapitalLegalAt ↔ 0 ≤ deriv` bridge is conditional product-rule
  algebra (not a dynamical ascent law for `unifiedCoherenceCapital`; dynamical spatial ascent
  `dC_p/dt ≥ 0` is proved in Theorem 1d, while `(6e-ii)` certifies the exact zero-flux `I = 0`
  Jacobi–Noether boundary on the nondegenerate locus).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Capital
import Foundation.Rung0_Substrate.UniversalCoherenceProduction
import Foundation.Rung0_Substrate.MotherSpine
import Foundation.Rung0_Substrate.SpineSU2
import Foundation.Rung0_Substrate.NetworkComposition
import Foundation.Rung0_Substrate.ZeroNNFrontierTheorems
import Foundation.Rung0_Substrate.SpectralLoheNystromDuality
import Foundation.Rung0_Substrate.CoherenceCapitalPlatonicLohe
import Foundation.Rung0_Substrate.PlatonicProcrustes
import Foundation.Rung0_Substrate.FoldCoreGaugeCapitalBridge

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.GaugeCoherenceCapitalAndMetriplecticDynamics

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.Spine
open Foundation.Rung0.SpineSU2
open Foundation.Rung0.MotherSpine
open Foundation.Rung0.ZeroNNFrontier
open Foundation.Rung0.SpectralLoheNystrom
open Foundation.Rung0.CoherenceCapitalLohe
open Foundation.Rung0.PlatonicProcrustes (IsOrthogonal)
open Foundation.Rung0.FoldCoreGaugeCapitalBridge
open Finset Matrix
open scoped BigOperators Quaternion RealInnerProductSpace

noncomputable section

/-! ## Core Definitions -/

section CoreDefinitions

/-- Unit-quaternion `SU(2)` bond connection packaged as `MotherSpine.SU2Connection N`. -/
def su2ConnOfQuat {N : ℕ} (r : Fin N → Fin N → ℍ)
    (hr : ∀ i j, Quaternion.normSq (r i j) = 1) : SU2Connection N :=
  fun i j => ⟨Quaternion.toMatrixℂ (r i j), Quaternion.toMatrixℂ_mem_specialUnitaryGroup (hr i j)⟩

/-- Unit-amplitude `SU(2)` oscillator state packaged from unit quaternions `q : Fin N → ℍ`. -/
def su2UnitStateOfQuat {N : ℕ} (q : Fin N → ℍ)
    (hq : ∀ i, Quaternion.normSq (q i) = 1) : SU2State N :=
  fun i => ⟨⟨Quaternion.toMatrixℂ (q i), Quaternion.toMatrixℂ_mem_specialUnitaryGroup (hq i)⟩, 1⟩

/-- Mother-Spine gauge-covariant `SU(2)` twisted alignment observable:
  `I_φ^gauge(K, r, q) := -(1/2) * MotherSpine.su2TwistedEnergy K (su2ConnOfQuat r hr) (su2UnitStateOfQuat q hq)`. -/
def su2TwistedAlignment {N : ℕ} (K : Coupling (Fin N))
    (r : Fin N → Fin N → ℍ) (hr : ∀ i j, Quaternion.normSq (r i j) = 1)
    (q : Fin N → ℍ) (hq : ∀ i, Quaternion.normSq (q i) = 1) : ℝ :=
  -(1 / 2 : ℝ) * su2TwistedEnergy K (su2ConnOfQuat r hr) (su2UnitStateOfQuat q hq)

/-- Gauge-covariant `SU(2)` Coherence Capital coupling `MotherSpine` twisted alignment with
spatial participation ratio `PR(G(q))^p` via `Foundation.Rung0.capital`. -/
def su2TwistedCoherenceCapital {N : ℕ} (p : ℝ) (K : Coupling (Fin N))
    (r : Fin N → Fin N → ℍ) (hr : ∀ i j, Quaternion.normSq (r i j) = 1)
    (q : Fin N → ℍ) (hq : ∀ i, Quaternion.normSq (q i) = 1) : ℝ :=
  capital (su2TwistedAlignment K r hr q hq)
    ((participationRatio (gramMatrix (fun i => quatCoords (q i)))) ^ p)

/-- Spherical Coherence Capital log-gradient vector at site `i`:
  `g_i := tangProj (z i) ((2 / I_φ) • (∑_j K_{ij} z_j) - (4 p / ‖G‖_F²) • (∑_j G_{ij} z_j))`. -/
def capSphericalGrad {N D : ℕ} (p : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
    (z : Fin N → Fin D → ℝ) (i : Fin N) : Fin D → ℝ :=
  let Iφ := alignmentObservable K z
  let G := gramMatrix z
  let fG := ZeroNNFrontier.frobSq G
  tangProj (z i) (fun k =>
    (2 / Iφ) * (∑ j : Fin N, K i j * z j k) -
    (4 * p / fG) * (∑ j : Fin N, G i j * z j k))

/-- Gauge-sector Gram matrix on a finite family of Lie-algebra matrices `Ω : Fin M → Mat_D(ℝ)`:
  `G_gauge(Ω)_{ab} := (1 / 2) * frobInner (Ω a) (Ω b)`. -/
def gaugeGram {M D : ℕ} (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ) : Matrix (Fin M) (Fin M) ℝ :=
  Matrix.of fun a b => (1 / 2 : ℝ) * frobInner (Ω a) (Ω b)

/-- Non-Abelian gauge curvature (Yang–Mills commutator energy) of an operator family `Ω`:
  `F(Ω) := (1 / 2) * ∑_{a,b} ‖[Ω_a, Ω_b]‖_F²`. -/
def gaugeCurvature {M D : ℕ} (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  (1 / 2 : ℝ) * ∑ a : Fin M, ∑ b : Fin M,
    ZeroNNFrontier.frobSq (Ω a * Ω b - Ω b * Ω a)

/-- Gauge-Sector Coherence Capital: curvature strength times operator-space richness `PR(G_gauge)^p`. -/
def gaugeCoherenceCapital {M D : ℕ} (p : ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  capital (gaugeCurvature Ω) ((participationRatio (gaugeGram Ω)) ^ p)

/-- Scale-invariant Normalized Gauge Coherence Capital:
  `(F(Ω) / (tr G_gauge(Ω))²) · PR(G_gauge(Ω))^p`. -/
def normalizedGaugeCapital {M D : ℕ} (p : ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  capital (gaugeCurvature Ω / (Matrix.trace (gaugeGram Ω)) ^ 2)
    ((participationRatio (gaugeGram Ω)) ^ p)

/-- Standard skew-symmetric plane generator `L_{ab} = e_b e_aᵀ - e_a e_bᵀ` in `so(D)`. -/
def skewPlane (D a b : ℕ) : Matrix (Fin D) (Fin D) ℝ :=
  Matrix.of fun i j =>
    (if i.val = b ∧ j.val = a then (1 : ℝ) else 0) -
    (if i.val = a ∧ j.val = b then (1 : ℝ) else 0)

/-- Non-Abelian `so(3) ⊂ so(4)` orthogonal pair `(L_{01}, L_{12})` with `[L_{01}, L_{12}] = -L_{02} ≠ 0`. -/
def so3Pair4 : Fin 2 → Matrix (Fin 4) (Fin 4) ℝ :=
  ![skewPlane 4 0 1, skewPlane 4 1 2]

/-- Norm-matched commuting Cartan-torus pair `(L_{01}, L_{23})` in `so(2) ⊕ so(2) ⊂ so(4)`. -/
def cartanPair4 : Fin 2 → Matrix (Fin 4) (Fin 4) ℝ :=
  ![skewPlane 4 0 1, skewPlane 4 2 3]

/-- Concrete 90-degree `SO(3)` rotation in the `(0, 1)` plane for Theorem 4's non-Abelian fiber witness. -/
def rot01_3 : Matrix (Fin 3) (Fin 3) ℝ :=
  ![![0, -1, 0], ![1, 0, 0], ![0, 0, 1]]

/-- Concrete 90-degree `SO(3)` rotation in the `(1, 2)` plane for Theorem 4's non-Abelian fiber witness. -/
def rot12_3 : Matrix (Fin 3) (Fin 3) ℝ :=
  ![![1, 0, 0], ![0, 0, -1], ![0, 1, 0]]

/-- Concrete 2-site symmetric coupling for Theorem 1's non-vacuity witness. -/
def thm1WitnessK : Matrix (Fin 2) (Fin 2) ℝ :=
  ![![0, 1], ![1, 0]]

/-- Concrete unit-sphere 2-site initial state `![![1, 0], ![3/5, 4/5]]` for Theorem 1's witness. -/
def thm1WitnessZ0 : Fin 2 → Fin 2 → ℝ :=
  ![![1, 0], ![3 / 5, 4 / 5]]

/-- Concrete linear tangent metriplectic curve through `thm1WitnessZ0` at `t = 0` with `p = η = 1`
and nontrivial skew generator `skewPlane 2 0 1`. -/
def thm1WitnessCurve (s : ℝ) (i : Fin 2) (k : Fin 2) : ℝ :=
  thm1WitnessZ0 i k + s * (capSphericalGrad 1 thm1WitnessK thm1WitnessZ0 i k +
    (skewPlane 2 0 1 *ᵥ thm1WitnessZ0 i) k)

/-- Reciprocal symmetric coupling on the 3-cycle (`1` on off-diagonal edges, `0` on diagonal). -/
def triCoupling : Coupling (Fin 3) :=
  fun i j => if i = j then 0 else 1

/-- Curved reciprocal `SU(2)` 3-cycle connection: `(r₀₁, r₁₂, r₂₀) = (i, j, k)` with `r_{ji} = star r_{ij}`
and diagonal `1`, giving Wilson plaquette holonomy `W = i · j · k = -1 ≠ 1`. -/
def curvedTriConn : Fin 3 → Fin 3 → ℍ := fun i j =>
  match i.val, j.val with
  | 0, 1 => ⟨0, 1, 0, 0⟩
  | 1, 0 => ⟨0, -1, 0, 0⟩
  | 1, 2 => ⟨0, 0, 1, 0⟩
  | 2, 1 => ⟨0, 0, -1, 0⟩
  | 2, 0 => ⟨0, 0, 0, 1⟩
  | 0, 2 => ⟨0, 0, 0, -1⟩
  | _, _ => 1

/-- Orthogonal symmetry-broken unit-quaternion triple `![1, -i, -k]` on the curved triangle. -/
def brokenTriState : Fin 3 → ℍ :=
  ![1, ⟨0, -1, 0, 0⟩, ⟨0, 0, 0, -1⟩]

/-- Concatenate a base/radar vector `u : Fin D₁ → ℝ` and fiber vector `w : Fin D₂ → ℝ` on `Fin (D₁ + D₂)`. -/
def joinVec {D₁ D₂ : ℕ} (u : Fin D₁ → ℝ) (w : Fin D₂ → ℝ) : Fin (D₁ + D₂) → ℝ :=
  Fin.addCases u w

/-- Block-diagonal subspace-factored rotation `I_{D₁} ⊕ Q` on `Fin (D₁ + D₂)`. -/
def blockDiagIdRot (D₁ D₂ : ℕ) (Q : Matrix (Fin D₂) (Fin D₂) ℝ) :
    Matrix (Fin (D₁ + D₂)) (Fin (D₁ + D₂)) ℝ :=
  Matrix.of fun i j =>
    if hi : i.val < D₁ then
      if i = j then 1 else 0
    else if hj : j.val < D₁ then
      0
    else
      Q ⟨i.val - D₁, by omega⟩ ⟨j.val - D₁, by omega⟩

/-- Sequentially left-compose a list of packets onto `s₀` from head to tail (`f :: fs ↦ foldTrailing (gaugeFoldComp f s₀) fs`). -/
def foldTrailing {D : ℕ} (s₀ : GaugeFoldState D) : List (GaugeFoldState D) → GaugeFoldState D
  | [] => s₀
  | f :: fs => foldTrailing (gaugeFoldComp f s₀) fs

/-- Softmax weight over `Fin M` cold blocks from logit vector `s : Fin M → ℝ`. -/
def softmaxWeight {M : ℕ} (s : Fin M → ℝ) (b : Fin M) : ℝ :=
  Real.exp (s b) / ∑ j : Fin M, Real.exp (s j)

/-- Content-addressed softmax routed output `∑_b softmax(s)_b • v_b`. -/
def routedOut {M C : ℕ} (s : Fin M → ℝ) (v : Fin M → Fin C → ℝ) : Fin C → ℝ :=
  fun c => ∑ b : Fin M, softmaxWeight s b * v b c

/-- Quadratic routing loss `(1 / 2) * ‖routedOut s v - y‖²`. -/
def routingLoss {M C : ℕ} (s : Fin M → ℝ) (v : Fin M → Fin C → ℝ) (y : Fin C → ℝ) : ℝ :=
  (1 / 2 : ℝ) * normSq (fun c => routedOut s v c - y c)

/-- Standard unit basis vector `e_idx` on `Fin C → ℝ`. -/
def basisVecC (C : ℕ) (idx : Fin C) : Fin C → ℝ :=
  fun c => if c = idx then 1 else 0

/-- Concrete 2-block, 2-query query-dependent bilinear softmax routing loss
`L_bilin(u, w) := ∑ q : Fin 2, routingLoss (fun b => u * w * (feat q * feat b)) vals (vals q)`
with bipolar query/key features `feat = ![1, -1]` and orthonormal values/targets `![e_0, e_1]`. -/
def bilinearSaddleLoss (u w : ℝ) : ℝ :=
  let feat : Fin 2 → ℝ := ![1, -1]
  let vals : Fin 2 → Fin 2 → ℝ := ![basisVecC 2 0, basisVecC 2 1]
  ∑ q : Fin 2, routingLoss (fun b => u * w * (feat q * feat b)) vals (vals q)

/-- Trace-normalized Gram matrix `ρ(G) := (1 / tr G) • G` (unit-trace when `tr G ≠ 0`;
PSD when `G` is PSD with `0 ≤ tr G`). -/
def normalizedGram {m : ℕ} (G : Matrix (Fin m) (Fin m) ℝ) : Matrix (Fin m) (Fin m) ℝ :=
  (1 / Matrix.trace G) • G

/-- Scale-free normalized spatial alignment `I_φ(K, z) / tr(G_space(z))`. -/
def normalizedSpatialAlignment {N D : ℕ} (K : Matrix (Fin N) (Fin N) ℝ)
    (z : Fin N → Fin D → ℝ) : ℝ :=
  alignmentObservable K z / Matrix.trace (gramMatrix z)

/-- Scale-free normalized spatial Coherence Capital `(I_φ / tr G_S) · PR(G_S)^p`. -/
def normalizedSpatialCapital {N D : ℕ} (p : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
    (z : Fin N → Fin D → ℝ) : ℝ :=
  capital (normalizedSpatialAlignment K z) ((participationRatio (gramMatrix z)) ^ p)

/-- Scale-free normalized gauge curvature `F(Ω) / (tr G_gauge(Ω))²`. -/
def normalizedGaugeCurv {M D : ℕ} (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  gaugeCurvature Ω / (Matrix.trace (gaugeGram Ω)) ^ 2

/-- Block-diagonal Space ⊕ Gauge matrix `((1 - lam) • ρ_S) ⊕ (lam • ρ_G)` on `Fin (N + M)`
(a unit-trace `PosSemidef` density matrix on `lam ∈ [0, 1]` for positive-trace PSD blocks;
indefinite outside `[0, 1]`). -/
def directSumDensity {N M : ℕ} (lam : ℝ)
    (G_S : Matrix (Fin N) (Fin N) ℝ) (G_G : Matrix (Fin M) (Fin M) ℝ) :
    Matrix (Fin (N + M)) (Fin (N + M)) ℝ :=
  Matrix.of fun i j =>
    if hi : i.val < N then
      if hj : j.val < N then
        (1 - lam) * normalizedGram G_S ⟨i.val, hi⟩ ⟨j.val, hj⟩
      else 0
    else if hj : j.val < N then
      0
    else
      lam * normalizedGram G_G ⟨i.val - N, by omega⟩ ⟨j.val - N, by omega⟩

/-- Unified dimensionless Space ⊕ Gauge interaction `(1 - lam) * Î_S + lam * F̂_G`. -/
def unifiedInteraction {N M D : ℕ} (lam : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
    (z : Fin N → Fin D → ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  (1 - lam) * normalizedSpatialAlignment K z + lam * normalizedGaugeCurv Ω

/-- Unified Space ⊕ Gauge Density-Matrix Coherence Capital `Î_total(lam) · PR(ρ_total(lam))^p`. -/
def unifiedCoherenceCapital {N M D : ℕ} (p lam : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
    (z : Fin N → Fin D → ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  capital (unifiedInteraction lam K z Ω)
    ((participationRatio (directSumDensity lam (gramMatrix z) (gaugeGram Ω))) ^ p)

/-- Zero-free-riding coupled sector-sum Coherence Capital `Ĉ_p^space + γ · Ĉ_p^gauge`. -/
def coupledSectorSumCapital {N M D : ℕ} (p γ : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
    (z : Fin N → Fin D → ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  normalizedSpatialCapital p K z + γ * normalizedGaugeCapital p Ω

end CoreDefinitions

/-! ## Private Algebraic & Calculus Helpers -/

section PrivateHelpers

private lemma dot_comm' {D : ℕ} (u v : Fin D → ℝ) : dot u v = dot v u := by
  unfold dot
  refine Finset.sum_congr rfl fun k _ => mul_comm _ _

private lemma dot_add_left' {D : ℕ} (u₁ u₂ v : Fin D → ℝ) :
    dot (fun k => u₁ k + u₂ k) v = dot u₁ v + dot u₂ v := by
  unfold dot
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun k _ => by ring

private lemma dot_add_right' {D : ℕ} (u v₁ v₂ : Fin D → ℝ) :
    dot u (fun k => v₁ k + v₂ k) = dot u v₁ + dot u v₂ := by
  rw [dot_comm', dot_add_left', dot_comm' v₁ u, dot_comm' v₂ u]

private lemma dot_smul_left' {D : ℕ} (a : ℝ) (u v : Fin D → ℝ) :
    dot (fun k => a * u k) v = a * dot u v := by
  unfold dot
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun k _ => by ring

private lemma dot_ortho' {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : IsOrthogonal Q)
    (u v : Fin D → ℝ) :
    dot (Q *ᵥ u) (Q *ᵥ v) = dot u v := by
  unfold dot
  simp only [Matrix.mulVec, dotProduct]
  have h1 :
      ∑ k : Fin D, (∑ a : Fin D, Q k a * u a) * (∑ b : Fin D, Q k b * v b) =
        ∑ a : Fin D, ∑ b : Fin D, (∑ k : Fin D, Qᵀ a k * Q k b) * (u a * v b) := by
    calc
      ∑ k : Fin D, (∑ a : Fin D, Q k a * u a) * (∑ b : Fin D, Q k b * v b)
          = ∑ k : Fin D, ∑ a : Fin D, ∑ b : Fin D, (Q k a * Q k b) * (u a * v b) := by
              refine Finset.sum_congr rfl fun k _ => ?_
              rw [Finset.sum_mul]
              refine Finset.sum_congr rfl fun a _ => ?_
              rw [Finset.mul_sum]
              refine Finset.sum_congr rfl fun b _ => by ring
      _ = ∑ a : Fin D, ∑ k : Fin D, ∑ b : Fin D, (Q k a * Q k b) * (u a * v b) :=
            Finset.sum_comm
      _ = ∑ a : Fin D, ∑ b : Fin D, ∑ k : Fin D, (Qᵀ a k * Q k b) * (u a * v b) := by
            refine Finset.sum_congr rfl fun a _ => ?_
            rw [Finset.sum_comm]
            refine Finset.sum_congr rfl fun b _ => Finset.sum_congr rfl fun k _ => by
              simp [Matrix.transpose_apply]
      _ = ∑ a : Fin D, ∑ b : Fin D, (∑ k : Fin D, Qᵀ a k * Q k b) * (u a * v b) := by
            refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
            rw [Finset.sum_mul]
  rw [h1]
  refine Finset.sum_congr rfl fun a _ => ?_
  have hmul : ∀ b : Fin D, (∑ k : Fin D, Qᵀ a k * Q k b) = (if a = b then (1 : ℝ) else 0) := by
    intro b
    have hq := congr_fun (congr_fun hQ.1 a) b
    simpa [Matrix.mul_apply, Matrix.one_apply] using hq
  simp only [hmul, ite_mul, one_mul, zero_mul, Finset.sum_ite_eq, Finset.mem_univ, ↓reduceIte]

private lemma dot_skew_cancel' {D : ℕ} {Ω : Matrix (Fin D) (Fin D) ℝ} (hΩ : Ωᵀ = -Ω)
    (u v : Fin D → ℝ) :
    dot (Ω *ᵥ u) v + dot u (Ω *ᵥ v) = 0 := by
  have hswap : dot (Ω *ᵥ u) v = -dot u (Ω *ᵥ v) := by
    unfold dot
    simp only [Matrix.mulVec, dotProduct]
    calc
      ∑ i : Fin D, (∑ j : Fin D, Ω i j * u j) * v i
          = ∑ i : Fin D, ∑ j : Fin D, u j * (Ωᵀ j i * v i) := by
              refine Finset.sum_congr rfl fun i _ => ?_
              rw [Finset.sum_mul]
              refine Finset.sum_congr rfl fun j _ => by
                simp only [Matrix.transpose_apply]; ring
      _ = ∑ j : Fin D, ∑ i : Fin D, u j * (Ωᵀ j i * v i) := Finset.sum_comm
      _ = ∑ j : Fin D, ∑ i : Fin D, -(u j * (Ω j i * v i)) := by
            refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => ?_
            have hij := congr_fun (congr_fun hΩ j) i
            simp only [Matrix.neg_apply] at hij
            rw [hij]; ring
      _ = -(∑ j : Fin D, u j * ∑ i : Fin D, Ω j i * v i) := by
            simp only [Finset.sum_neg_distrib, ← Finset.mul_sum]
  linarith

private lemma quat_inner_eq_re_star_mul (a b : ℍ) : inner ℝ a b = (star a * b).re := by
  rw [Quaternion.inner_def]
  simp only [Quaternion.re_mul, Quaternion.re_star, Quaternion.imI_star,
    Quaternion.imJ_star, Quaternion.imK_star]
  ring

private lemma quat_normSq_eq_inner_self (a : ℍ) : Quaternion.normSq a = inner ℝ a a := by
  rw [Quaternion.inner_self]

private lemma quat_star_mul_self_of_unit {g : ℍ} (hg : Quaternion.normSq g = 1) :
    star g * g = 1 := by
  rw [Quaternion.star_mul_self, hg]
  simp

private lemma quat_inner_left_mul_unit {g : ℍ} (hg : Quaternion.normSq g = 1) (a b : ℍ) :
    inner ℝ (g * a) (g * b) = inner ℝ a b := by
  rw [quat_inner_eq_re_star_mul, quat_inner_eq_re_star_mul, star_mul,
    mul_assoc (star a), ← mul_assoc (star g) g b, quat_star_mul_self_of_unit hg, one_mul]

private lemma quatCoords_dot_eq_inner (p q : ℍ) :
    dot (quatCoords p) (quatCoords q) = inner ℝ p q := by
  have h1 := Quaternion.linearIsometryEquivTuple.inner_map_map p q
  rw [← h1, PiLp.inner_apply]
  unfold dot quatCoords
  refine Finset.sum_congr rfl fun k _ => by
    simp [RCLike.inner_apply, mul_comm]

private lemma su2TwistedAlignment_eq_sum {N : ℕ} (K : Coupling (Fin N))
    (r : Fin N → Fin N → ℍ) (hr : ∀ i j, Quaternion.normSq (r i j) = 1)
    (q : Fin N → ℍ) (hq : ∀ i, Quaternion.normSq (q i) = 1) :
    su2TwistedAlignment K r hr q hq =
      ∑ i : Fin N, ∑ j : Fin N, Kr K i j * inner ℝ (q i) (r i j * q j) := by
  unfold su2TwistedAlignment su2ConnOfQuat su2UnitStateOfQuat
  have h2 := MotherSpine.su2TwistedEnergy_ofQuat_eq_twice_quatEnergy K (fun _ => 1) r hr q hq
  rw [h2]
  unfold quatEnergy
  simp only [NNReal.coe_one, one_smul]
  ring

private lemma quat_normSq_sub (a b : ℍ) :
    Quaternion.normSq (a - b) =
      Quaternion.normSq a + Quaternion.normSq b - 2 * inner ℝ a b := by
  cases a; cases b
  simp only [Quaternion.normSq_def', Quaternion.inner_def, Quaternion.re_mul, Quaternion.re_star,
    Quaternion.imI_star, Quaternion.imJ_star, Quaternion.imK_star]
  change (_ - _) ^ 2 + (_ - _) ^ 2 + (_ - _) ^ 2 + (_ - _) ^ 2 = _
  ring

private lemma quat_normSq_sum3_le (a b c : ℍ) :
    Quaternion.normSq (a + b + c) ≤
      3 * (Quaternion.normSq a + Quaternion.normSq b + Quaternion.normSq c) := by
  have hdiff :
      3 * (Quaternion.normSq a + Quaternion.normSq b + Quaternion.normSq c) -
        Quaternion.normSq (a + b + c) =
      Quaternion.normSq (a - b) + Quaternion.normSq (b - c) + Quaternion.normSq (c - a) := by
    cases a; cases b; cases c
    simp [Quaternion.normSq_def']
    ring
  have h1 : 0 ≤ Quaternion.normSq (a - b) := Quaternion.normSq_nonneg
  have h2 : 0 ≤ Quaternion.normSq (b - c) := Quaternion.normSq_nonneg
  have h3 : 0 ≤ Quaternion.normSq (c - a) := Quaternion.normSq_nonneg
  linarith

private lemma quat_eq_one_iff_re_eq_one {w : ℍ} (hw : Quaternion.normSq w = 1) :
    w = 1 ↔ w.re = 1 := by
  constructor
  · intro h; rw [h]; rfl
  · intro hre
    have hns : w.re ^ 2 + w.imI ^ 2 + w.imJ ^ 2 + w.imK ^ 2 = 1 := by
      simpa [Quaternion.normSq_def'] using hw
    rw [hre] at hns
    have hi : w.imI = 0 := by nlinarith
    have hj : w.imJ = 0 := by nlinarith
    have hk : w.imK = 0 := by nlinarith
    ext <;> simp [hre, hi, hj, hk]

private lemma quat_re_le_one_of_unit {w : ℍ} (hw : Quaternion.normSq w = 1) :
    w.re ≤ 1 := by
  have hns : w.re ^ 2 + w.imI ^ 2 + w.imJ ^ 2 + w.imK ^ 2 = 1 := by
    simpa [Quaternion.normSq_def'] using hw
  nlinarith

private lemma frobInner_eq_trace_transpose_mul {m n : ℕ}
    (A B : Matrix (Fin m) (Fin n) ℝ) :
    frobInner A B = Matrix.trace (Aᵀ * B) := by
  unfold frobInner
  simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.transpose_apply]
  rw [Finset.sum_comm]

private lemma frobSq_eq_frobInner_self {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) :
    ZeroNNFrontier.frobSq A = frobInner A A := by
  unfold ZeroNNFrontier.frobSq frobInner
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => sq (A i j)

private lemma frobInner_conj_ortho {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : IsOrthogonal Q)
    (A B : Matrix (Fin D) (Fin D) ℝ) :
    frobInner (Q * A * Qᵀ) (Q * B * Qᵀ) = frobInner A B := by
  rw [frobInner_eq_trace_transpose_mul, frobInner_eq_trace_transpose_mul]
  have hT : (Q * A * Qᵀ)ᵀ = Q * Aᵀ * Qᵀ := by
    rw [Matrix.transpose_mul, Matrix.transpose_mul, Matrix.transpose_transpose, Matrix.mul_assoc]
  rw [hT]
  have h1 : Q * Aᵀ * Qᵀ * (Q * B * Qᵀ) = Q * (Aᵀ * B) * Qᵀ := by
    calc
      Q * Aᵀ * Qᵀ * (Q * B * Qᵀ)
          = Q * Aᵀ * (Qᵀ * Q) * B * Qᵀ := by simp only [Matrix.mul_assoc]
      _ = Q * Aᵀ * 1 * B * Qᵀ := by rw [hQ.1]
      _ = Q * (Aᵀ * B) * Qᵀ := by simp only [Matrix.mul_one, Matrix.mul_assoc]
  rw [h1, Matrix.trace_mul_cycle, ← Matrix.mul_assoc, hQ.1, Matrix.one_mul]

private lemma frobSq_conj_ortho {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : IsOrthogonal Q)
    (A : Matrix (Fin D) (Fin D) ℝ) :
    ZeroNNFrontier.frobSq (Q * A * Qᵀ) = ZeroNNFrontier.frobSq A := by
  rw [frobSq_eq_frobInner_self, frobSq_eq_frobInner_self, frobInner_conj_ortho hQ]

private lemma commutator_conj_ortho {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : IsOrthogonal Q)
    (A B : Matrix (Fin D) (Fin D) ℝ) :
    (Q * A * Qᵀ) * (Q * B * Qᵀ) - (Q * B * Qᵀ) * (Q * A * Qᵀ) =
      Q * (A * B - B * A) * Qᵀ := by
  have hmul : ∀ X Y : Matrix (Fin D) (Fin D) ℝ, (Q * X * Qᵀ) * (Q * Y * Qᵀ) = Q * (X * Y) * Qᵀ := by
    intro X Y
    calc
      (Q * X * Qᵀ) * (Q * Y * Qᵀ)
          = Q * X * (Qᵀ * Q) * Y * Qᵀ := by simp only [Matrix.mul_assoc]
      _ = Q * (X * Y) * Qᵀ := by rw [hQ.1]; simp only [Matrix.mul_one, Matrix.mul_assoc]
  rw [hmul A B, hmul B A, Matrix.mul_sub, Matrix.sub_mul]

private lemma gaugeGram_posSemidef {M D : ℕ} (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ) :
    (gaugeGram Ω).PosSemidef := by
  have hherm : (gaugeGram Ω).IsHermitian := by
    ext a b
    simp only [Matrix.conjTranspose_apply, star_trivial, gaugeGram, Matrix.of_apply, frobInner]
    congr 1
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => mul_comm _ _
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hherm ?_
  intro x
  simp only [star_trivial]
  have hq :
      dotProduct x ((gaugeGram Ω) *ᵥ x) =
        (1 / 2 : ℝ) * ZeroNNFrontier.frobSq (∑ a : Fin M, x a • Ω a) := by
    have hL :
        dotProduct x ((gaugeGram Ω) *ᵥ x) =
          (1 / 2 : ℝ) * ∑ a : Fin M, ∑ b : Fin M, ∑ i : Fin D, ∑ j : Fin D,
            (x a * Ω a i j) * (x b * Ω b i j) := by
      simp only [dotProduct, Matrix.mulVec, gaugeGram, Matrix.of_apply, frobInner]
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun a _ => ?_
      rw [Finset.mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun b _ => ?_
      have hterm :
          x a * ((1 / 2 : ℝ) * (∑ i : Fin D, ∑ j : Fin D, Ω a i j * Ω b i j) * x b) =
            (1 / 2 : ℝ) * ((x a * x b) * ∑ i : Fin D, ∑ j : Fin D, Ω a i j * Ω b i j) := by ring
      rw [hterm]
      congr 1
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => by ring
    have hR :
        (1 / 2 : ℝ) * ZeroNNFrontier.frobSq (∑ a : Fin M, x a • Ω a) =
          (1 / 2 : ℝ) * ∑ a : Fin M, ∑ b : Fin M, ∑ i : Fin D, ∑ j : Fin D,
            (x a * Ω a i j) * (x b * Ω b i j) := by
      unfold ZeroNNFrontier.frobSq
      congr 1
      simp only [Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul, sq]
      calc
        ∑ i : Fin D, ∑ j : Fin D, (∑ a : Fin M, x a * Ω a i j) * (∑ b : Fin M, x b * Ω b i j)
            = ∑ i : Fin D, ∑ j : Fin D, ∑ a : Fin M, ∑ b : Fin M,
                (x a * Ω a i j) * (x b * Ω b i j) := by
                refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
                rw [Finset.sum_mul]
                refine Finset.sum_congr rfl fun a _ => Finset.mul_sum _ _ _
        _ = ∑ i : Fin D, ∑ a : Fin M, ∑ j : Fin D, ∑ b : Fin M,
              (x a * Ω a i j) * (x b * Ω b i j) := by
              refine Finset.sum_congr rfl fun i _ => Finset.sum_comm
        _ = ∑ a : Fin M, ∑ i : Fin D, ∑ j : Fin D, ∑ b : Fin M,
              (x a * Ω a i j) * (x b * Ω b i j) := Finset.sum_comm
        _ = ∑ a : Fin M, ∑ i : Fin D, ∑ b : Fin M, ∑ j : Fin D,
              (x a * Ω a i j) * (x b * Ω b i j) := by
              refine Finset.sum_congr rfl fun a _ =>
                Finset.sum_congr rfl fun i _ => Finset.sum_comm
        _ = ∑ a : Fin M, ∑ b : Fin M, ∑ i : Fin D, ∑ j : Fin D,
              (x a * Ω a i j) * (x b * Ω b i j) := by
              refine Finset.sum_congr rfl fun a _ => Finset.sum_comm
    rw [hL, ← hR]
  rw [hq]
  unfold ZeroNNFrontier.frobSq
  positivity

private lemma frobSq_nonneg' {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) :
    0 ≤ ZeroNNFrontier.frobSq A := by
  unfold ZeroNNFrontier.frobSq
  exact Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => sq_nonneg _

private lemma gaugeCurvature_nonneg {M D : ℕ} (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ) :
    0 ≤ gaugeCurvature Ω := by
  unfold gaugeCurvature
  have hsum : 0 ≤ ∑ a : Fin M, ∑ b : Fin M, ZeroNNFrontier.frobSq (Ω a * Ω b - Ω b * Ω a) :=
    Finset.sum_nonneg fun a _ => Finset.sum_nonneg fun b _ => frobSq_nonneg' _
  linarith

private lemma participationRatio_nonneg' {m : ℕ} (G : Matrix (Fin m) (Fin m) ℝ) :
    0 ≤ participationRatio G := by
  unfold participationRatio
  exact div_nonneg (sq_nonneg _) (frobSq_nonneg' G)

private lemma hasDerivAt_dot_curve {D : ℕ}
    (u v : ℝ → Fin D → ℝ) (du dv : Fin D → ℝ) (t : ℝ)
    (hu : ∀ k : Fin D, HasDerivAt (fun s => u s k) (du k) t)
    (hv : ∀ k : Fin D, HasDerivAt (fun s => v s k) (dv k) t) :
    HasDerivAt (fun s => dot (u s) (v s)) (dot du (v t) + dot (u t) dv) t := by
  unfold dot
  have hterm : ∀ k : Fin D,
      HasDerivAt (fun s => u s k * v s k) (du k * v t k + u t k * dv k) t :=
    fun k => (hu k).mul (hv k)
  have hsum := HasDerivAt.fun_sum (u := Finset.univ)
    (A := fun k s => u s k * v s k) (A' := fun k => du k * v t k + u t k * dv k)
    (fun k _ => hterm k)
  simpa [Finset.sum_add_distrib] using hsum

private lemma dot_tangProj_of_orth {D : ℕ} {z v g : Fin D → ℝ} (horth : dot z v = 0) :
    dot v (tangProj z g) = dot v g := by
  unfold tangProj dot
  dsimp only
  have hsub :
      ∑ k : Fin D, v k * (g k - (∑ j : Fin D, g j * z j) * z k) =
        (∑ k : Fin D, v k * g k) - (∑ j : Fin D, g j * z j) * (∑ k : Fin D, v k * z k) := by
    simp only [mul_sub, Finset.sum_sub_distrib]
    congr 1
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun k _ => by ring
  rw [hsub]
  have hzv : (∑ k : Fin D, v k * z k) = 0 := by
    rw [dot_comm'] at horth
    exact horth
  rw [hzv, mul_zero, sub_zero]

private lemma tangProj_orth_self {D : ℕ} {z g : Fin D → ℝ} (hz : normSq z = 1) :
    dot z (tangProj z g) = 0 := by
  unfold tangProj dot
  dsimp only
  have h1 :
      ∑ k : Fin D, z k * (g k - (∑ j : Fin D, g j * z j) * z k) =
        (∑ j : Fin D, g j * z j) - (∑ j : Fin D, g j * z j) * normSq z := by
    simp only [mul_sub, Finset.sum_sub_distrib]
    congr 1
    · refine Finset.sum_congr rfl fun k _ => mul_comm _ _
    · unfold normSq dot
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun k _ => by ring
  rw [h1, hz, mul_one, sub_self]

private lemma hasDerivAt_softmax_at_uniform {M : ℕ} (hM : 0 < M) (c : ℝ) (k b : Fin M) :
    HasDerivAt (fun t => softmaxWeight (Function.update (fun _ : Fin M => c) k t) b)
      (if b = k then ((M : ℝ) - 1) / (M : ℝ) ^ 2 else -(1 : ℝ) / (M : ℝ) ^ 2) c := by
  have hMpos : (0 : ℝ) < (M : ℝ) := Nat.cast_pos.mpr hM
  have hexp_pos : (0 : ℝ) < Real.exp c := Real.exp_pos c
  have hdenom_val : ∑ j : Fin M, Real.exp (Function.update (fun _ : Fin M => c) k c j) = (M : ℝ) * Real.exp c := by
    simp [Function.update_eq_self]
  have hdenom_deriv :
      HasDerivAt (fun t => ∑ j : Fin M, Real.exp (Function.update (fun _ : Fin M => c) k t j))
        (Real.exp c) c := by
    have hterm : ∀ j : Fin M,
        HasDerivAt (fun t => Real.exp (Function.update (fun _ : Fin M => c) k t j))
          (if j = k then Real.exp c else 0) c := by
      intro j
      by_cases hjk : j = k
      · subst hjk
        simpa [Function.update_self] using Real.hasDerivAt_exp c
      · simp only [Function.update_of_ne hjk, if_neg hjk]
        exact hasDerivAt_const c (Real.exp c)
    have hs := HasDerivAt.fun_sum (u := Finset.univ)
      (A := fun j t => Real.exp (Function.update (fun _ : Fin M => c) k t j))
      (A' := fun j => if j = k then Real.exp c else 0)
      (fun j _ => hterm j)
    simpa [Finset.sum_ite_eq', Finset.mem_univ] using hs
  have hnum_deriv :
      HasDerivAt (fun t => Real.exp (Function.update (fun _ : Fin M => c) k t b))
        (if b = k then Real.exp c else 0) c := by
    by_cases hbk : b = k
    · subst hbk
      simpa [Function.update_self] using Real.hasDerivAt_exp c
    · simp only [Function.update_of_ne hbk, if_neg hbk]
      exact hasDerivAt_const c (Real.exp c)
  have hne : (∑ j : Fin M, Real.exp (Function.update (fun _ : Fin M => c) k c j)) ≠ 0 := by
    rw [hdenom_val]; positivity
  have hq := hnum_deriv.div hdenom_deriv hne
  unfold softmaxWeight
  convert hq using 1
  rw [hdenom_val]
  by_cases hbk : b = k
  · subst hbk
    simp only [Function.update_self, ↓reduceIte]
    field_simp [hMpos.ne', hexp_pos.ne']
  · simp only [Function.update_of_ne hbk, if_neg hbk]
    field_simp [hMpos.ne', hexp_pos.ne']
    ring

end PrivateHelpers

/-! ## Theorem 1: Space–Trajectory Gauge Invariance, Noether Conservation & Metriplectic Split -/

private lemma thm1_a :
    ∀ {N D : ℕ} (p : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
      (Q : Matrix (Fin D) (Fin D) ℝ), IsOrthogonal Q →
      ∀ (z : Fin N → Fin D → ℝ),
        gramMatrix (fun i => Q *ᵥ z i) = gramMatrix z ∧
        alignmentObservable K (fun i => Q *ᵥ z i) = alignmentObservable K z ∧
        participationRatio (gramMatrix (fun i => Q *ᵥ z i)) = participationRatio (gramMatrix z) ∧
        spectralCoherenceCapital p K (fun i => Q *ᵥ z i) = spectralCoherenceCapital p K z := by
  intro N D p K Q hQ z
  have hG : gramMatrix (fun i => Q *ᵥ z i) = gramMatrix z := by
    ext i j
    simp only [gramMatrix, Matrix.of_apply]
    exact dot_ortho' hQ (z i) (z j)
  refine ⟨hG, ?_, ?_, ?_⟩
  · unfold alignmentObservable; rw [hG]
  · rw [hG]
  · unfold spectralCoherenceCapital alignmentObservable; rw [hG]

private lemma thm1_b :
    ∀ {N : ℕ} (p : ℝ) (K : Coupling (Fin N))
      (r : Fin N → Fin N → ℍ) (hr : ∀ i j, Quaternion.normSq (r i j) = 1)
      (q : Fin N → ℍ) (hq : ∀ i, Quaternion.normSq (q i) = 1),
        (∀ (g : Fin N → ℍ), (∀ i, Quaternion.normSq (g i) = 1) → ∀ hr' hq',
          su2TwistedAlignment K (fun i j => g i * r i j * star (g j)) hr'
            (fun i => g i * q i) hq' =
          su2TwistedAlignment K r hr q hq) ∧
        (∀ (g₀ : ℍ), Quaternion.normSq g₀ = 1 → ∀ hr' hq',
          gramMatrix (fun i => quatCoords (g₀ * q i)) = gramMatrix (fun i => quatCoords (q i)) ∧
          su2TwistedCoherenceCapital p K (fun i j => g₀ * r i j * star g₀) hr'
            (fun i => g₀ * q i) hq' =
          su2TwistedCoherenceCapital p K r hr q hq) ∧
        (∀ (hr₁ : ∀ _ _ : Fin N, Quaternion.normSq (1 : ℍ) = 1),
          su2TwistedAlignment K (fun _ _ => 1) hr₁ q hq =
            -(1 / 2 : ℝ) * SpineSU2.su2Energy K (su2UnitStateOfQuat q hq) ∧
          su2TwistedAlignment K (fun _ _ => 1) hr₁ q hq =
            alignmentObservable (Matrix.of fun i j => Kr K i j) (fun i => quatCoords (q i)) ∧
          su2TwistedCoherenceCapital p K (fun _ _ => 1) hr₁ q hq =
            spectralCoherenceCapital p (Matrix.of fun i j => Kr K i j) (fun i => quatCoords (q i))) := by
  intro N p K r hr q hq
  refine ⟨?_, ?_, ?_⟩
  · intro g hg hr' hq'
    rw [su2TwistedAlignment_eq_sum, su2TwistedAlignment_eq_sum]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    congr 1
    have hmul : (g i * r i j * star (g j)) * (g j * q j) = g i * (r i j * q j) := by
      calc
        (g i * r i j * star (g j)) * (g j * q j)
            = g i * r i j * (star (g j) * g j) * q j := by simp only [mul_assoc]
        _ = g i * (r i j * q j) := by
              rw [quat_star_mul_self_of_unit (hg j), mul_one, mul_assoc]
    rw [hmul, quat_inner_left_mul_unit (hg i)]
  · intro g₀ hg₀ hr' hq'
    have hG : gramMatrix (fun i => quatCoords (g₀ * q i)) = gramMatrix (fun i => quatCoords (q i)) := by
      ext i j
      simp only [gramMatrix, Matrix.of_apply, quatCoords_dot_eq_inner]
      exact quat_inner_left_mul_unit hg₀ (q i) (q j)
    have hA :
        su2TwistedAlignment K (fun i j => g₀ * r i j * star g₀) hr' (fun i => g₀ * q i) hq' =
          su2TwistedAlignment K r hr q hq := by
      rw [su2TwistedAlignment_eq_sum, su2TwistedAlignment_eq_sum]
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      congr 1
      have hmul : (g₀ * r i j * star g₀) * (g₀ * q j) = g₀ * (r i j * q j) := by
        calc
          (g₀ * r i j * star g₀) * (g₀ * q j)
              = g₀ * r i j * (star g₀ * g₀) * q j := by simp only [mul_assoc]
          _ = g₀ * (r i j * q j) := by
                rw [quat_star_mul_self_of_unit hg₀, mul_one, mul_assoc]
      rw [hmul, quat_inner_left_mul_unit hg₀]
    refine ⟨hG, ?_⟩
    unfold su2TwistedCoherenceCapital
    rw [hG, hA]
  · intro hr₁
    have hconn1 : su2ConnOfQuat (fun _ _ : Fin N => (1 : ℍ)) hr₁ = fun _ _ => 1 := by
      funext i j
      apply Subtype.ext
      ext a b
      fin_cases a <;> fin_cases b <;>
        simp [su2ConnOfQuat, Quaternion.toMatrixℂ, Complex.ext_iff]
    have hspine :
        su2TwistedAlignment K (fun _ _ => 1) hr₁ q hq =
          -(1 / 2 : ℝ) * SpineSU2.su2Energy K (su2UnitStateOfQuat q hq) := by
      unfold su2TwistedAlignment
      rw [hconn1, su2TwistedEnergy_one_eq_su2Energy]
    have heucl :
        su2TwistedAlignment K (fun _ _ => 1) hr₁ q hq =
          alignmentObservable (Matrix.of fun i j => Kr K i j) (fun i => quatCoords (q i)) := by
      rw [su2TwistedAlignment_eq_sum]
      unfold alignmentObservable frobInner gramMatrix
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      simp only [Matrix.of_apply, one_mul, quatCoords_dot_eq_inner]
    refine ⟨hspine, heucl, ?_⟩
    unfold su2TwistedCoherenceCapital spectralCoherenceCapital
    rw [heucl]

private lemma thm1_c :
    ∀ {N D : ℕ} (p : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
      (Ω : Matrix (Fin D) (Fin D) ℝ), Ωᵀ = -Ω →
      ∀ (z : ℝ → Fin N → Fin D → ℝ) (t : ℝ),
        (∀ i k, HasDerivAt (fun s => z s i k) ((Ω *ᵥ z t i) k) t) →
        (∀ i, HasDerivAt (fun s => normSq (z s i)) 0 t) ∧
        (∀ i j, HasDerivAt (fun s => dot (z s i) (z s j)) 0 t) ∧
        HasDerivAt (fun s => alignmentObservable K (z s)) 0 t ∧
        (0 < ZeroNNFrontier.frobSq (gramMatrix (z t)) →
          HasDerivAt (fun s => participationRatio (gramMatrix (z s))) 0 t ∧
          HasDerivAt (fun s => spectralCoherenceCapital p K (z s)) 0 t) := by
  intro N D p K Ω hΩ z t hz
  have hdot : ∀ i j, HasDerivAt (fun s => dot (z s i) (z s j)) 0 t := by
    intro i j
    have hd := hasDerivAt_dot_curve (fun s => z s i) (fun s => z s j)
      (Ω *ᵥ z t i) (Ω *ᵥ z t j) t (hz i) (hz j)
    simpa [dot_skew_cancel' hΩ (z t i) (z t j)] using hd
  have hnorm : ∀ i, HasDerivAt (fun s => normSq (z s i)) 0 t :=
    fun i => hdot i i
  have halign : HasDerivAt (fun s => alignmentObservable K (z s)) 0 t := by
    unfold alignmentObservable frobInner gramMatrix
    simp only [Matrix.of_apply]
    have h1 : ∀ i : Fin N,
        HasDerivAt (fun s => ∑ j : Fin N, K i j * dot (z s i) (z s j)) 0 t := by
      intro i
      have h2 := HasDerivAt.fun_sum (u := Finset.univ)
        (A := fun j s => K i j * dot (z s i) (z s j))
        (A' := fun _ => (0 : ℝ))
        (fun j _ => by simpa using (hdot i j).const_mul (K i j))
      simpa using h2
    have h3 := HasDerivAt.fun_sum (u := Finset.univ)
      (A := fun i s => ∑ j : Fin N, K i j * dot (z s i) (z s j))
      (A' := fun _ => (0 : ℝ))
      (fun i _ => h1 i)
    simpa using h3
  have htr : HasDerivAt (fun s => Matrix.trace (gramMatrix (z s))) 0 t := by
    simp only [Matrix.trace, Matrix.diag_apply, gramMatrix, Matrix.of_apply]
    have h1 := HasDerivAt.fun_sum (u := Finset.univ)
      (A := fun i s => dot (z s i) (z s i)) (A' := fun _ => (0 : ℝ))
      (fun i _ => hdot i i)
    simpa using h1
  have hfrob : HasDerivAt (fun s => ZeroNNFrontier.frobSq (gramMatrix (z s))) 0 t := by
    unfold ZeroNNFrontier.frobSq gramMatrix
    simp only [Matrix.of_apply]
    have h1 : ∀ i : Fin N,
        HasDerivAt (fun s => ∑ j : Fin N, (dot (z s i) (z s j)) ^ 2) 0 t := by
      intro i
      have h2 := HasDerivAt.fun_sum (u := Finset.univ)
        (A := fun j s => (dot (z s i) (z s j)) ^ 2) (A' := fun _ => (0 : ℝ))
        (fun j _ => by simpa using (hdot i j).fun_pow 2)
      simpa using h2
    have h3 := HasDerivAt.fun_sum (u := Finset.univ)
      (A := fun i s => ∑ j : Fin N, (dot (z s i) (z s j)) ^ 2) (A' := fun _ => (0 : ℝ))
      (fun i _ => h1 i)
    simpa using h3
  refine ⟨hnorm, hdot, halign, ?_⟩
  intro hfpos
  have hpr : HasDerivAt (fun s => participationRatio (gramMatrix (z s))) 0 t := by
    unfold participationRatio
    have hnum : HasDerivAt (fun s => (Matrix.trace (gramMatrix (z s))) ^ 2) 0 t := by
      simpa using htr.fun_pow 2
    have hq := hnum.fun_div hfrob hfpos.ne'
    simpa using hq
  have htr_pos : 0 < Matrix.trace (gramMatrix (z t)) := by
    have hnn : 0 ≤ Matrix.trace (gramMatrix (z t)) := by
      simp only [Matrix.trace, Matrix.diag_apply, gramMatrix, Matrix.of_apply]
      exact Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun k _ => mul_self_nonneg _
    by_contra hnot
    have htr0 : Matrix.trace (gramMatrix (z t)) = 0 := le_antisymm (not_lt.mp hnot) hnn
    have hzero_vec : ∀ i : Fin N, ∀ k : Fin D, z t i k = 0 := by
      have hdiag : ∀ i : Fin N, dot (z t i) (z t i) = 0 := by
        have hsum0 : ∑ i : Fin N, dot (z t i) (z t i) = 0 := by
          simpa [Matrix.trace, Matrix.diag_apply, gramMatrix] using htr0
        have hall := (Finset.sum_eq_zero_iff_of_nonneg (f := fun i => dot (z t i) (z t i))
          (fun i _ => by unfold dot; exact Finset.sum_nonneg fun k _ => mul_self_nonneg _)).mp hsum0
        exact fun i => hall i (Finset.mem_univ i)
      intro i k
      have hk := (Finset.sum_eq_zero_iff_of_nonneg (f := fun j => z t i j * z t i j)
        (fun j _ => mul_self_nonneg (z t i j))).mp (hdiag i) k (Finset.mem_univ k)
      exact mul_self_eq_zero.mp hk
    have hf0 : ZeroNNFrontier.frobSq (gramMatrix (z t)) = 0 := by
      unfold ZeroNNFrontier.frobSq gramMatrix dot
      simp [hzero_vec]
    linarith
  have hpr_pos : 0 < participationRatio (gramMatrix (z t)) := by
    unfold participationRatio
    exact div_pos (sq_pos_of_pos htr_pos) hfpos
  refine ⟨hpr, ?_⟩
  unfold spectralCoherenceCapital capital
  have hrp : HasDerivAt (fun s => (participationRatio (gramMatrix (z s))) ^ p) 0 t := by
    have h1 := hpr.rpow_const (p := p) (Or.inl hpr_pos.ne')
    simpa using h1
  have hprod := halign.fun_mul hrp
  simpa using hprod

private lemma thm1_d :
    ∀ {N D : ℕ} (p η : ℝ) (K : Matrix (Fin N) (Fin N) ℝ),
      Kᵀ = K →
      ∀ (Ω : Matrix (Fin D) (Fin D) ℝ), Ωᵀ = -Ω →
      ∀ (z : ℝ → Fin N → Fin D → ℝ) (t : ℝ),
        (0 < N) →
        (∀ i, normSq (z t i) = 1) →
        (0 < alignmentObservable K (z t)) →
        (∀ i k, HasDerivAt (fun s => z s i k)
          (η * capSphericalGrad p K (z t) i k + (Ω *ᵥ z t i) k) t) →
        (∀ i, HasDerivAt (fun s => normSq (z s i)) 0 t) ∧
        (∀ i j, HasDerivAt (fun s => dot (z s i) (z s j))
          (η * dot (capSphericalGrad p K (z t) i) (z t j) +
            η * dot (z t i) (capSphericalGrad p K (z t) j)) t) ∧
        HasDerivAt (fun s => Real.log (spectralCoherenceCapital p K (z s)))
          (η * ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i)) t ∧
        0 < spectralCoherenceCapital p K (z t) ∧
        HasDerivAt (fun s => spectralCoherenceCapital p K (z s))
          (η * spectralCoherenceCapital p K (z t) *
            ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i)) t ∧
        (0 ≤ η → 0 ≤ η * spectralCoherenceCapital p K (z t) *
            ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i)) ∧
        (0 < η → (0 < η * spectralCoherenceCapital p K (z t) *
            ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i) ↔
          ∃ i : Fin N, capSphericalGrad p K (z t) i ≠ 0)) ∧
        (0 ≤ η → 0 ≤ η * ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i)) ∧
        (0 < η → (0 < η * ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i) ↔
          ∃ i : Fin N, capSphericalGrad p K (z t) i ≠ 0)) := by
  intro N D p η K hKsym Ω hΩ z t hN hunit hIpos hz
  let g := capSphericalGrad p K (z t)
  have hg_orth : ∀ i : Fin N, dot (z t i) (g i) = 0 := by
    intro i
    exact tangProj_orth_self (hunit i)
  -- Every Gram entry's derivative cancels Ω identically
  have hdot : ∀ i j,
      HasDerivAt (fun s => dot (z s i) (z s j))
        (η * dot (g i) (z t j) + η * dot (z t i) (g j)) t := by
    intro i j
    have hd := hasDerivAt_dot_curve (fun s => z s i) (fun s => z s j)
      (fun k => η * g i k + (Ω *ᵥ z t i) k) (fun k => η * g j k + (Ω *ᵥ z t j) k)
      t (hz i) (hz j)
    convert hd using 1
    rw [dot_add_left', dot_add_right', dot_smul_left',
      dot_comm' (z t i) (fun k => η * g j k), dot_smul_left', dot_comm' (g j) (z t i)]
    have hcan := dot_skew_cancel' hΩ (z t i) (z t j)
    linarith
  have hnorm : ∀ i, HasDerivAt (fun s => normSq (z s i)) 0 t := by
    intro i
    have hd := hdot i i
    have h0 : η * dot (g i) (z t i) + η * dot (z t i) (g i) = 0 := by
      rw [dot_comm' (g i) (z t i), hg_orth i]; ring
    simpa [normSq, h0] using hd
  -- Derivative of I_φ = 2 * η * ∑_i dot(g_i, ∑_j K_{ij} z_j)
  have hI_deriv :
      HasDerivAt (fun s => alignmentObservable K (z s))
        (2 * η * ∑ i : Fin N, dot (g i) (fun k => ∑ j : Fin N, K i j * z t j k)) t := by
    unfold alignmentObservable frobInner gramMatrix
    simp only [Matrix.of_apply]
    have hsum := HasDerivAt.fun_sum (u := Finset.univ)
      (A := fun i s => ∑ j : Fin N, K i j * dot (z s i) (z s j))
      (A' := fun i => ∑ j : Fin N, K i j * (η * dot (g i) (z t j) + η * dot (z t i) (g j)))
      (fun i _ => HasDerivAt.fun_sum (u := Finset.univ)
        (A := fun j s => K i j * dot (z s i) (z s j))
        (A' := fun j => K i j * (η * dot (g i) (z t j) + η * dot (z t i) (g j)))
        (fun j _ => (hdot i j).const_mul (K i j)))
    convert hsum using 1
    have hsplit :
        ∑ i : Fin N, ∑ j : Fin N, K i j * (η * dot (g i) (z t j) + η * dot (z t i) (g j)) =
          (∑ i : Fin N, ∑ j : Fin N, η * K i j * dot (g i) (z t j)) +
          (∑ i : Fin N, ∑ j : Fin N, η * K i j * dot (z t i) (g j)) := by
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun j _ => by ring
    have hsym_eq :
        ∑ i : Fin N, ∑ j : Fin N, η * K i j * dot (z t i) (g j) =
          ∑ i : Fin N, ∑ j : Fin N, η * K i j * dot (g i) (z t j) := by
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      have hkji : K j i = K i j := by
        have h := congr_fun (congr_fun hKsym i) j
        simpa [Matrix.transpose_apply] using h
      rw [hkji, dot_comm' (z t j) (g i)]
    rw [hsplit, hsym_eq]
    have hrhs :
        ∑ i : Fin N, ∑ j : Fin N, η * K i j * dot (g i) (z t j) =
          η * ∑ i : Fin N, dot (g i) (fun k => ∑ j : Fin N, K i j * z t j k) := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      unfold dot
      rw [Finset.mul_sum]
      calc
        ∑ j : Fin N, η * K i j * ∑ k : Fin D, g i k * z t j k
            = ∑ j : Fin N, ∑ k : Fin D, η * (g i k * (K i j * z t j k)) := by
                refine Finset.sum_congr rfl fun j _ => ?_
                rw [Finset.mul_sum]
                refine Finset.sum_congr rfl fun k _ => by ring
        _ = ∑ k : Fin D, ∑ j : Fin N, η * (g i k * (K i j * z t j k)) := Finset.sum_comm
        _ = ∑ k : Fin D, η * (g i k * ∑ j : Fin N, K i j * z t j k) := by
              refine Finset.sum_congr rfl fun k _ => by
                rw [← Finset.mul_sum, ← Finset.mul_sum]
    rw [hrhs]; ring
  -- Derivative of trace(G) = 0
  have htr_deriv : HasDerivAt (fun s => Matrix.trace (gramMatrix (z s))) 0 t := by
    simp only [Matrix.trace, Matrix.diag_apply, gramMatrix, Matrix.of_apply]
    have h1 := HasDerivAt.fun_sum (u := Finset.univ)
      (A := fun i s => dot (z s i) (z s i)) (A' := fun _ => (0 : ℝ))
      (fun i _ => by simpa [normSq] using hnorm i)
    simpa using h1
  -- Derivative of frobSq(G) = 4 * η * ∑_i dot(g_i, ∑_j G_{ij} z_j)
  have hfrob_deriv :
      HasDerivAt (fun s => ZeroNNFrontier.frobSq (gramMatrix (z s)))
        (4 * η * ∑ i : Fin N, dot (g i) (fun k => ∑ j : Fin N, gramMatrix (z t) i j * z t j k)) t := by
    unfold ZeroNNFrontier.frobSq gramMatrix
    simp only [Matrix.of_apply]
    have hsum := HasDerivAt.fun_sum (u := Finset.univ)
      (A := fun i s => ∑ j : Fin N, (dot (z s i) (z s j)) ^ 2)
      (A' := fun i => ∑ j : Fin N,
        2 * dot (z t i) (z t j) * (η * dot (g i) (z t j) + η * dot (z t i) (g j)))
      (fun i _ => HasDerivAt.fun_sum (u := Finset.univ)
        (A := fun j s => (dot (z s i) (z s j)) ^ 2)
        (A' := fun j => 2 * dot (z t i) (z t j) * (η * dot (g i) (z t j) + η * dot (z t i) (g j)))
        (fun j _ => by
          have hp := (hdot i j).pow 2
          convert hp using 1
          ring))
    convert hsum using 1
    have hsplit :
        ∑ i : Fin N, ∑ j : Fin N,
            2 * dot (z t i) (z t j) * (η * dot (g i) (z t j) + η * dot (z t i) (g j)) =
          (∑ i : Fin N, ∑ j : Fin N, 2 * η * dot (z t i) (z t j) * dot (g i) (z t j)) +
          (∑ i : Fin N, ∑ j : Fin N, 2 * η * dot (z t i) (z t j) * dot (z t i) (g j)) := by
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun j _ => by ring
    have hsym_eq :
        ∑ i : Fin N, ∑ j : Fin N, 2 * η * dot (z t i) (z t j) * dot (z t i) (g j) =
          ∑ i : Fin N, ∑ j : Fin N, 2 * η * dot (z t i) (z t j) * dot (g i) (z t j) := by
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      rw [dot_comm' (z t j) (z t i), dot_comm' (z t j) (g i)]
    rw [hsplit, hsym_eq]
    have hrhs :
        ∑ i : Fin N, ∑ j : Fin N, 2 * η * dot (z t i) (z t j) * dot (g i) (z t j) =
          2 * η * ∑ i : Fin N, dot (g i) (fun k => ∑ j : Fin N, dot (z t i) (z t j) * z t j k) := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      unfold dot
      rw [Finset.mul_sum]
      calc
        ∑ j : Fin N, 2 * η * (∑ m : Fin D, z t i m * z t j m) * (∑ k : Fin D, g i k * z t j k)
            = ∑ j : Fin N, ∑ k : Fin D,
                2 * η * (g i k * ((∑ m : Fin D, z t i m * z t j m) * z t j k)) := by
                refine Finset.sum_congr rfl fun j _ => ?_
                rw [Finset.mul_sum]
                refine Finset.sum_congr rfl fun k _ => by ring
        _ = ∑ k : Fin D, ∑ j : Fin N,
              2 * η * (g i k * ((∑ m : Fin D, z t i m * z t j m) * z t j k)) := Finset.sum_comm
        _ = ∑ k : Fin D, 2 * η * (g i k * ∑ j : Fin N,
              (∑ m : Fin D, z t i m * z t j m) * z t j k) := by
              refine Finset.sum_congr rfl fun k _ => by
                rw [← Finset.mul_sum, ← Finset.mul_sum]
    rw [hrhs]; ring
  -- Positivity of trace(G) = N and frobSq(G) ≥ N > 0
  have htr_val : Matrix.trace (gramMatrix (z t)) = (N : ℝ) := by
    simp only [Matrix.trace, Matrix.diag_apply, gramMatrix, Matrix.of_apply]
    have : ∀ i : Fin N, dot (z t i) (z t i) = 1 := fun i => hunit i
    simp [this]
  have hNpos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
  have hfrob_pos : 0 < ZeroNNFrontier.frobSq (gramMatrix (z t)) := by
    have hge : (N : ℝ) ≤ ZeroNNFrontier.frobSq (gramMatrix (z t)) := by
      unfold ZeroNNFrontier.frobSq gramMatrix
      simp only [Matrix.of_apply]
      calc
        (N : ℝ) = ∑ i : Fin N, (dot (z t i) (z t i)) ^ 2 := by
          have : ∀ i : Fin N, (dot (z t i) (z t i)) ^ 2 = 1 := fun i => by
            change (normSq (z t i)) ^ 2 = 1; rw [hunit i]; norm_num
          simp [this]
        _ ≤ ∑ i : Fin N, ∑ j : Fin N, (dot (z t i) (z t j)) ^ 2 := by
          refine Finset.sum_le_sum fun i _ => ?_
          exact Finset.single_le_sum (f := fun j => (dot (z t i) (z t j)) ^ 2)
            (fun j _ => sq_nonneg _) (Finset.mem_univ i)
    linarith
  have hpr_pos : 0 < participationRatio (gramMatrix (z t)) := by
    unfold participationRatio
    rw [htr_val]
    exact div_pos (sq_pos_of_pos hNpos) hfrob_pos
  -- Combine into HasDerivAt of log C_p(K, z s)
  have hpr_deriv :
      HasDerivAt (fun s => participationRatio (gramMatrix (z s)))
        (-(Matrix.trace (gramMatrix (z t)) ^ 2 *
          (4 * η * ∑ i : Fin N, dot (g i) (fun k => ∑ j : Fin N, gramMatrix (z t) i j * z t j k))) /
          (ZeroNNFrontier.frobSq (gramMatrix (z t))) ^ 2) t := by
    unfold participationRatio
    have hnum : HasDerivAt (fun s => (Matrix.trace (gramMatrix (z s))) ^ 2) 0 t := by
      simpa using htr_deriv.fun_pow 2
    have hq := hnum.fun_div hfrob_deriv hfrob_pos.ne'
    convert hq using 1
    ring
  have hC_pos : 0 < spectralCoherenceCapital p K (z t) := by
    unfold spectralCoherenceCapital capital
    exact mul_pos hIpos (Real.rpow_pos_of_pos hpr_pos p)
  have hC_deriv :
      HasDerivAt (fun s => spectralCoherenceCapital p K (z s))
        ((2 * η * ∑ i : Fin N, dot (g i) (fun k => ∑ j : Fin N, K i j * z t j k)) *
            (participationRatio (gramMatrix (z t))) ^ p +
          alignmentObservable K (z t) *
            (p * (participationRatio (gramMatrix (z t))) ^ (p - 1) *
              (-(Matrix.trace (gramMatrix (z t)) ^ 2 *
                (4 * η * ∑ i : Fin N, dot (g i) (fun k => ∑ j : Fin N, gramMatrix (z t) i j * z t j k))) /
                (ZeroNNFrontier.frobSq (gramMatrix (z t))) ^ 2))) t := by
    unfold spectralCoherenceCapital capital
    convert hI_deriv.fun_mul (hpr_deriv.rpow_const (p := p) (Or.inl hpr_pos.ne')) using 1
    ring
  have hC_flux :
      HasDerivAt (fun s => spectralCoherenceCapital p K (z s))
        (η * spectralCoherenceCapital p K (z t) * ∑ i : Fin N, normSq (g i)) t := by
    convert hC_deriv using 1
    have hpr_ne : participationRatio (gramMatrix (z t)) ≠ 0 := hpr_pos.ne'
    have hrp_ne : (participationRatio (gramMatrix (z t))) ^ p ≠ 0 :=
      (Real.rpow_pos_of_pos hpr_pos p).ne'
    have hrp_sub :
        (participationRatio (gramMatrix (z t))) ^ (p - 1) =
          (participationRatio (gramMatrix (z t))) ^ p / participationRatio (gramMatrix (z t)) := by
      rw [Real.rpow_sub hpr_pos, Real.rpow_one]
    have hsum_eq :
        ∑ i : Fin N, normSq (g i) =
          (2 / alignmentObservable K (z t)) *
            (∑ i : Fin N, dot (g i) (fun k => ∑ j : Fin N, K i j * z t j k)) -
          (4 * p / ZeroNNFrontier.frobSq (gramMatrix (z t))) *
            (∑ i : Fin N, dot (g i) (fun k => ∑ j : Fin N, gramMatrix (z t) i j * z t j k)) := by
      rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun i _ => ?_
      have hdot_g :
          normSq (g i) =
            dot (g i) (fun k =>
              (2 / alignmentObservable K (z t)) * (∑ j : Fin N, K i j * z t j k) -
              (4 * p / ZeroNNFrontier.frobSq (gramMatrix (z t))) *
                (∑ j : Fin N, gramMatrix (z t) i j * z t j k)) := by
        unfold normSq
        exact dot_tangProj_of_orth (hg_orth i)
      rw [hdot_g]
      unfold dot
      simp only [mul_sub, Finset.sum_sub_distrib]
      congr 1 <;> (rw [Finset.mul_sum]; refine Finset.sum_congr rfl fun k _ => by ring)
    rw [hsum_eq]
    unfold spectralCoherenceCapital capital
    rw [hrp_sub]
    unfold participationRatio at hpr_ne ⊢
    have htr_ne : Matrix.trace (gramMatrix (z t)) ≠ 0 := by rw [htr_val]; exact hNpos.ne'
    field_simp [hIpos.ne', hfrob_pos.ne', hrp_ne, htr_ne]
    ring
  have hlog_deriv :
      HasDerivAt (fun s => Real.log (spectralCoherenceCapital p K (z s)))
        (η * ∑ i : Fin N, normSq (g i)) t := by
    have hl := hC_flux.log hC_pos.ne'
    convert hl using 1
    field_simp [hC_pos.ne']
  have hsum_nn : 0 ≤ ∑ i : Fin N, normSq (g i) :=
    Finset.sum_nonneg fun i _ => by
      unfold normSq dot
      exact Finset.sum_nonneg fun k _ => mul_self_nonneg _
  have hlog_iff : 0 < η → (0 < η * ∑ i : Fin N, normSq (g i) ↔ ∃ i : Fin N, g i ≠ 0) := by
    intro hηpos
    constructor
    · intro hpos
      by_contra hnone
      push Not at hnone
      have hzero : ∑ i : Fin N, normSq (g i) = 0 := by
        refine Finset.sum_eq_zero fun i _ => ?_
        have hgi : g i = 0 := hnone i
        rw [hgi]; unfold normSq dot; simp
      rw [hzero, mul_zero] at hpos
      exact lt_irrefl 0 hpos
    · rintro ⟨i₀, hi₀⟩
      have hgi0_pos : 0 < normSq (g i₀) := by
        have hk : ∃ k : Fin D, g i₀ k ≠ 0 := by
          by_contra hall
          push Not at hall
          exact hi₀ (funext hall)
        rcases hk with ⟨k₀, hk₀⟩
        unfold normSq dot
        have hle : g i₀ k₀ * g i₀ k₀ ≤ ∑ k : Fin D, g i₀ k * g i₀ k :=
          Finset.single_le_sum (f := fun k => g i₀ k * g i₀ k)
            (fun k _ => mul_self_nonneg _) (Finset.mem_univ k₀)
        have hpos : 0 < g i₀ k₀ * g i₀ k₀ := mul_self_pos.mpr hk₀
        linarith
      have hsum_pos : 0 < ∑ i : Fin N, normSq (g i) := by
        have hle : normSq (g i₀) ≤ ∑ i : Fin N, normSq (g i) :=
          Finset.single_le_sum (f := fun i => normSq (g i)) (fun i _ => by
            unfold normSq dot; exact Finset.sum_nonneg fun k _ => mul_self_nonneg _)
            (Finset.mem_univ i₀)
        linarith
      exact mul_pos hηpos hsum_pos
  have hC_iff :
      0 < η → (0 < η * spectralCoherenceCapital p K (z t) * ∑ i : Fin N, normSq (g i) ↔
        ∃ i : Fin N, g i ≠ 0) := by
    intro hηpos
    have heq : η * spectralCoherenceCapital p K (z t) * ∑ i : Fin N, normSq (g i) =
        spectralCoherenceCapital p K (z t) * (η * ∑ i : Fin N, normSq (g i)) := by ring
    rw [heq, mul_pos_iff_of_pos_left hC_pos]
    exact hlog_iff hηpos
  exact ⟨hnorm, hdot, hlog_deriv, hC_pos, hC_flux,
    fun hη => mul_nonneg (mul_nonneg hη hC_pos.le) hsum_nn,
    hC_iff,
    fun hη => mul_nonneg hη hsum_nn,
    hlog_iff⟩

private lemma thm1_e :
    thm1WitnessKᵀ = thm1WitnessK ∧
    (skewPlane 2 0 1)ᵀ = -skewPlane 2 0 1 ∧
    skewPlane 2 0 1 ≠ 0 ∧
    (∀ i : Fin 2, normSq (thm1WitnessCurve 0 i) = 1) ∧
    alignmentObservable thm1WitnessK (thm1WitnessCurve 0) = 6 / 5 ∧
    (∀ i k : Fin 2,
      HasDerivAt (fun s => thm1WitnessCurve s i k)
        (1 * capSphericalGrad 1 thm1WitnessK (thm1WitnessCurve 0) i k +
          (skewPlane 2 0 1 *ᵥ thm1WitnessCurve 0 i) k) 0) ∧
    capSphericalGrad 1 thm1WitnessK (thm1WitnessCurve 0) 0 ≠ 0 ∧
    0 < 1 * ∑ i : Fin 2, normSq (capSphericalGrad 1 thm1WitnessK (thm1WitnessCurve 0) i) ∧
    0 < 1 * spectralCoherenceCapital 1 thm1WitnessK (thm1WitnessCurve 0) *
      ∑ i : Fin 2, normSq (capSphericalGrad 1 thm1WitnessK (thm1WitnessCurve 0) i) := by
  have hz0 : thm1WitnessCurve 0 = thm1WitnessZ0 := by
    funext i k
    simp [thm1WitnessCurve]
  have hK : thm1WitnessKᵀ = thm1WitnessK := by
    ext i j
    fin_cases i <;> fin_cases j <;> simp [thm1WitnessK]
  have hΩ : (skewPlane 2 0 1)ᵀ = -skewPlane 2 0 1 := by
    ext i j
    fin_cases i <;> fin_cases j <;> simp [skewPlane, Matrix.transpose_apply]
  have hΩ_ne : skewPlane 2 0 1 ≠ 0 := by
    intro h
    have h10 := congr_fun (congr_fun h 1) 0
    simp [skewPlane] at h10
  have hunit : ∀ i : Fin 2, normSq (thm1WitnessCurve 0 i) = 1 := by
    rw [hz0]
    intro i
    fin_cases i <;> (simp [normSq, dot, thm1WitnessZ0, Fin.sum_univ_two]; try norm_num)
  have hI : alignmentObservable thm1WitnessK (thm1WitnessCurve 0) = 6 / 5 := by
    rw [hz0]
    unfold alignmentObservable frobInner gramMatrix dot
    simp [thm1WitnessK, thm1WitnessZ0, Fin.sum_univ_two]
    norm_num
  have hderiv : ∀ i k : Fin 2,
      HasDerivAt (fun s => thm1WitnessCurve s i k)
        (1 * capSphericalGrad 1 thm1WitnessK (thm1WitnessCurve 0) i k +
          (skewPlane 2 0 1 *ᵥ thm1WitnessCurve 0 i) k) 0 := by
    intro i k
    rw [hz0]
    unfold thm1WitnessCurve
    have h1 := ((hasDerivAt_id (0 : ℝ)).mul_const
      (capSphericalGrad 1 thm1WitnessK thm1WitnessZ0 i k +
        (skewPlane 2 0 1 *ᵥ thm1WitnessZ0 i) k)).const_add (thm1WitnessZ0 i k)
    simpa [one_mul] using h1
  have hg01 : capSphericalGrad 1 thm1WitnessK (thm1WitnessCurve 0) 0 1 = 32 / 51 := by
    rw [hz0]
    unfold capSphericalGrad tangProj alignmentObservable frobInner ZeroNNFrontier.frobSq gramMatrix dot
    simp [thm1WitnessK, thm1WitnessZ0, Fin.sum_univ_two]
    norm_num
  have hg_ne : capSphericalGrad 1 thm1WitnessK (thm1WitnessCurve 0) 0 ≠ 0 := by
    intro h
    have h1 := congr_fun h 1
    rw [hg01] at h1
    norm_num at h1
  have hIpos : 0 < alignmentObservable thm1WitnessK (thm1WitnessCurve 0) := by rw [hI]; norm_num
  have hmet := thm1_d 1 1 thm1WitnessK hK (skewPlane 2 0 1) hΩ thm1WitnessCurve 0
    (by decide) hunit hIpos hderiv
  have hpos_C :
      0 < 1 * spectralCoherenceCapital 1 thm1WitnessK (thm1WitnessCurve 0) *
        ∑ i : Fin 2, normSq (capSphericalGrad 1 thm1WitnessK (thm1WitnessCurve 0) i) :=
    (hmet.2.2.2.2.2.2.1 (by norm_num)).mpr ⟨0, hg_ne⟩
  have hpos : 0 < 1 * ∑ i : Fin 2, normSq (capSphericalGrad 1 thm1WitnessK (thm1WitnessCurve 0) i) :=
    (hmet.2.2.2.2.2.2.2.2 (by norm_num)).mpr ⟨0, hg_ne⟩
  exact ⟨hK, hΩ, hΩ_ne, hunit, hI, hderiv, hg_ne, hpos, hpos_C⟩

/-- **THEOREM 1 (ROOTED TO `MotherSpine.su2TwistedEnergy` + `SpineSU2.su2Energy`):**
Unified Space–Trajectory Coherence Capital & Metriplectic Conservation/Ascent Law:
1. Global `O(D)` invariance of `gramMatrix`, `alignmentObservable`, `participationRatio`, and
   `spectralCoherenceCapital` (under arbitrary `IsOrthogonal Q`).
2. Local site-dependent `SU(2)` gauge invariance of `su2TwistedAlignment` on `MotherSpine`,
   global `SU(2)` invariance of `su2TwistedCoherenceCapital`, and exact untwisted `r ≡ 1` bridge
   to `SpineSU2.su2Energy` and Euclidean `spectralCoherenceCapital`.
3. Exact Noether conservation (`d‖z_i‖²/dt = d⟨z_i,z_j⟩/dt = dI_φ/dt = 0`, and whenever
   `0 < frobSq G`, `dPR/dt = dC_p/dt = 0`) along pure skew-symmetric gauge transport `ż_i = Ω *ᵥ z_i`.
4. Exact Metriplectic Space–Trajectory Split & Direct Intelligence Flux (`I = dC_p/dt ≥ 0`) along
   `ż_i = η • capSphericalGrad p K (z t) i + Ω *ᵥ z_i` (`Ωᵀ = -Ω`, symmetric `Kᵀ = K`, `0 < N`,
   unit sphere `z t`, `0 < I_φ`): gauge velocity drops out from EVERY Gram derivative `d⟨z_i,z_j⟩/dt`,
   sphere tangency holds (`d‖z_i‖²/dt = 0`), `d/dt log C_p = η * ∑ i, normSq (g_i)`, and
   `dC_p/dt = η * C_p * ∑ i, normSq (g_i) ≥ 0` (`0 ≤ η`; for `0 < η`, strictly `> 0` iff off
   spherical stationary points `∃ i, g_i ≠ 0`).
5. Concrete non-vacuity witness (`N = D = 2, p = η = 1`, nontrivial `Ω = skewPlane 2 0 1`) achieving
   strict positive ascent `0 < d/dt log C_p` and `0 < dC_p/dt`. -/
theorem coherenceCapital_gauge_invariance_and_metriplectic_split :
    -- (1a) Exact global O(D) invariance of spatial Coherence Capital
    (∀ {N D : ℕ} (p : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
        (Q : Matrix (Fin D) (Fin D) ℝ), IsOrthogonal Q →
        ∀ (z : Fin N → Fin D → ℝ),
          gramMatrix (fun i => Q *ᵥ z i) = gramMatrix z ∧
          alignmentObservable K (fun i => Q *ᵥ z i) = alignmentObservable K z ∧
          participationRatio (gramMatrix (fun i => Q *ᵥ z i)) = participationRatio (gramMatrix z) ∧
          spectralCoherenceCapital p K (fun i => Q *ᵥ z i) = spectralCoherenceCapital p K z) ∧
    -- (1b) Local SU(2) gauge invariance, global SU(2) invariance, & exact r ≡ 1 SpineSU2 / Euclidean bridge
    (∀ {N : ℕ} (p : ℝ) (K : Coupling (Fin N))
        (r : Fin N → Fin N → ℍ) (hr : ∀ i j, Quaternion.normSq (r i j) = 1)
        (q : Fin N → ℍ) (hq : ∀ i, Quaternion.normSq (q i) = 1),
          (∀ (g : Fin N → ℍ), (∀ i, Quaternion.normSq (g i) = 1) → ∀ hr' hq',
            su2TwistedAlignment K (fun i j => g i * r i j * star (g j)) hr'
              (fun i => g i * q i) hq' =
            su2TwistedAlignment K r hr q hq) ∧
          (∀ (g₀ : ℍ), Quaternion.normSq g₀ = 1 → ∀ hr' hq',
            gramMatrix (fun i => quatCoords (g₀ * q i)) = gramMatrix (fun i => quatCoords (q i)) ∧
            su2TwistedCoherenceCapital p K (fun i j => g₀ * r i j * star g₀) hr'
              (fun i => g₀ * q i) hq' =
            su2TwistedCoherenceCapital p K r hr q hq) ∧
          (∀ (hr₁ : ∀ _ _ : Fin N, Quaternion.normSq (1 : ℍ) = 1),
            su2TwistedAlignment K (fun _ _ => 1) hr₁ q hq =
              -(1 / 2 : ℝ) * SpineSU2.su2Energy K (su2UnitStateOfQuat q hq) ∧
            su2TwistedAlignment K (fun _ _ => 1) hr₁ q hq =
              alignmentObservable (Matrix.of fun i j => Kr K i j) (fun i => quatCoords (q i)) ∧
            su2TwistedCoherenceCapital p K (fun _ _ => 1) hr₁ q hq =
              spectralCoherenceCapital p (Matrix.of fun i j => Kr K i j) (fun i => quatCoords (q i)))) ∧
    -- (1c) Exact Noether conservation under pure skew-symmetric gauge flow ż_i = Ω z_i (Ωᵀ = -Ω)
    (∀ {N D : ℕ} (p : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
        (Ω : Matrix (Fin D) (Fin D) ℝ), Ωᵀ = -Ω →
        ∀ (z : ℝ → Fin N → Fin D → ℝ) (t : ℝ),
          (∀ i k, HasDerivAt (fun s => z s i k) ((Ω *ᵥ z t i) k) t) →
          (∀ i, HasDerivAt (fun s => normSq (z s i)) 0 t) ∧
          (∀ i j, HasDerivAt (fun s => dot (z s i) (z s j)) 0 t) ∧
          HasDerivAt (fun s => alignmentObservable K (z s)) 0 t ∧
          (0 < ZeroNNFrontier.frobSq (gramMatrix (z t)) →
            HasDerivAt (fun s => participationRatio (gramMatrix (z s))) 0 t ∧
            HasDerivAt (fun s => spectralCoherenceCapital p K (z s)) 0 t)) ∧
    -- (1d) Exact Metriplectic Space + Trajectory Split & Direct Intelligence Flux dC_p/dt ≥ 0
    (∀ {N D : ℕ} (p η : ℝ) (K : Matrix (Fin N) (Fin N) ℝ),
        Kᵀ = K →
        ∀ (Ω : Matrix (Fin D) (Fin D) ℝ), Ωᵀ = -Ω →
        ∀ (z : ℝ → Fin N → Fin D → ℝ) (t : ℝ),
          (0 < N) →
          (∀ i, normSq (z t i) = 1) →
          (0 < alignmentObservable K (z t)) →
          (∀ i k, HasDerivAt (fun s => z s i k)
            (η * capSphericalGrad p K (z t) i k + (Ω *ᵥ z t i) k) t) →
          (∀ i, HasDerivAt (fun s => normSq (z s i)) 0 t) ∧
          (∀ i j, HasDerivAt (fun s => dot (z s i) (z s j))
            (η * dot (capSphericalGrad p K (z t) i) (z t j) +
              η * dot (z t i) (capSphericalGrad p K (z t) j)) t) ∧
          HasDerivAt (fun s => Real.log (spectralCoherenceCapital p K (z s)))
            (η * ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i)) t ∧
          0 < spectralCoherenceCapital p K (z t) ∧
          HasDerivAt (fun s => spectralCoherenceCapital p K (z s))
            (η * spectralCoherenceCapital p K (z t) *
              ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i)) t ∧
          (0 ≤ η → 0 ≤ η * spectralCoherenceCapital p K (z t) *
              ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i)) ∧
          (0 < η → (0 < η * spectralCoherenceCapital p K (z t) *
              ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i) ↔
            ∃ i : Fin N, capSphericalGrad p K (z t) i ≠ 0)) ∧
          (0 ≤ η → 0 ≤ η * ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i)) ∧
          (0 < η → (0 < η * ∑ i : Fin N, normSq (capSphericalGrad p K (z t) i) ↔
            ∃ i : Fin N, capSphericalGrad p K (z t) i ≠ 0))) ∧
    -- (1e) Concrete non-vacuity witness for coupled metriplectic strict ascent (N = D = 2, Ω ≠ 0)
    (thm1WitnessKᵀ = thm1WitnessK ∧
      (skewPlane 2 0 1)ᵀ = -skewPlane 2 0 1 ∧
      skewPlane 2 0 1 ≠ 0 ∧
      (∀ i : Fin 2, normSq (thm1WitnessCurve 0 i) = 1) ∧
      alignmentObservable thm1WitnessK (thm1WitnessCurve 0) = 6 / 5 ∧
      (∀ i k : Fin 2,
        HasDerivAt (fun s => thm1WitnessCurve s i k)
          (1 * capSphericalGrad 1 thm1WitnessK (thm1WitnessCurve 0) i k +
            (skewPlane 2 0 1 *ᵥ thm1WitnessCurve 0 i) k) 0) ∧
      capSphericalGrad 1 thm1WitnessK (thm1WitnessCurve 0) 0 ≠ 0 ∧
      0 < 1 * ∑ i : Fin 2, normSq (capSphericalGrad 1 thm1WitnessK (thm1WitnessCurve 0) i) ∧
      0 < 1 * spectralCoherenceCapital 1 thm1WitnessK (thm1WitnessCurve 0) *
        ∑ i : Fin 2, normSq (capSphericalGrad 1 thm1WitnessK (thm1WitnessCurve 0) i)) :=
  ⟨thm1_a, thm1_b, thm1_c, thm1_d, thm1_e⟩

/-! ## Theorem 2: Frustrated SU(2) Plaquette Holonomy Ceiling & Pure-Imaginary Curved Witness -/

private lemma quat_inner_recip (a b r : ℍ) :
    inner ℝ b (star r * a) = inner ℝ a (r * b) := by
  rw [quat_inner_eq_re_star_mul, quat_inner_eq_re_star_mul]
  simp only [Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul,
    Quaternion.re_star, Quaternion.imI_star, Quaternion.imJ_star, Quaternion.imK_star]
  ring

private lemma quat_inner_le_one_of_unit {a b : ℍ}
    (ha : Quaternion.normSq a = 1) (hb : Quaternion.normSq b = 1) :
    inner ℝ a b ≤ 1 := by
  have hnn : 0 ≤ Quaternion.normSq (a - b) := Quaternion.normSq_nonneg
  rw [quat_normSq_sub, ha, hb] at hnn
  linarith

/-- **THEOREM 2 (ROOTED TO `MotherSpine.su2TwistedEnergy`):**
Frustrated `SU(2)` Plaquette Holonomy Ceiling & Pure-Imaginary Curved-Plaquette Witness:
1. **(Gauge-invariant 3-site holonomy ceiling):** On any 3-site `SU(2)` plaquette `(r₀₁, r₁₂, r₂₀)`
   with Wilson holonomy `W := r₀₁ * r₁₂ * r₂₀`, every unit triple `(q₀, q₁, q₂)` obeys
   `⟪q₀, r₀₁ q₁⟫ + ⟪q₁, r₁₂ q₂⟫ + ⟪q₂, r₂₀ q₀⟫ ≤ 3 - (1 - W.re) / 3` (`< 3` whenever `W ≠ 1`),
   and full bond saturation `= (1, 1, 1)` is achievable iff `W = 1`.
2. **(`MotherSpine`-rooted reciprocal 3-cycle ceiling):** For EVERY reciprocal unit 3-site
   connection `r` (`∀ i j, r j i = star (r i j)`) with holonomy `W = r 0 1 * r 1 2 * r 2 0`,
   `su2TwistedAlignment triCoupling r hr q hq = 2 * (⟪q 0, r 0 1 q 1⟫ + ⟪q 1, r 1 2 q 2⟫ + ⟪q 2, r 2 0 q 0⟫) ≤ 6 - (2 / 3) * (1 - W.re)`
   (`< 6` whenever `W ≠ 1`), and attaining `6` is achievable iff `W = 1`.
3. **(Pure-imaginary reciprocal curved witness):** On `curvedTriConn` (`(i, j, k)`, reciprocal,
   `W = -1`, off-diagonal zero real part `r_{ij}.re = 0` for `i ≠ j`), every uniform coordinate state `(u, u, u)` collapses
   to `PR = 1`, `su2TwistedAlignment = 0`, and `su2TwistedCoherenceCapital = 0` (a property of the
   off-diagonal `r_{ij}.re = 0` gauge, see `HARD BOUNDARY`), whereas the orthogonal frame `brokenTriState = ![1, -i, -k]`
   achieves `gramMatrix = 1`, `PR = 3`, `su2TwistedAlignment = 2 > 0`, and
   `su2TwistedCoherenceCapital p = 2 * 3 ^ p > 0`. -/
theorem frustrated_su2_holonomy_ceiling_and_pure_imaginary_witness :
    -- (2a) Universal Wilson holonomy ceiling & exact flat-iff-unfrustrated characterization
    (∀ (r01 r12 r20 : ℍ),
        Quaternion.normSq r01 = 1 → Quaternion.normSq r12 = 1 → Quaternion.normSq r20 = 1 →
        let W := r01 * r12 * r20
        (∀ (q0 q1 q2 : ℍ),
          Quaternion.normSq q0 = 1 → Quaternion.normSq q1 = 1 → Quaternion.normSq q2 = 1 →
          inner ℝ q0 (r01 * q1) + inner ℝ q1 (r12 * q2) + inner ℝ q2 (r20 * q0) ≤
            3 - (1 - W.re) / 3) ∧
        (W ≠ 1 → ∀ (q0 q1 q2 : ℍ),
          Quaternion.normSq q0 = 1 → Quaternion.normSq q1 = 1 → Quaternion.normSq q2 = 1 →
          inner ℝ q0 (r01 * q1) + inner ℝ q1 (r12 * q2) + inner ℝ q2 (r20 * q0) < 3) ∧
        ((∃ (q0 q1 q2 : ℍ),
          Quaternion.normSq q0 = 1 ∧ Quaternion.normSq q1 = 1 ∧ Quaternion.normSq q2 = 1 ∧
          inner ℝ q0 (r01 * q1) = 1 ∧ inner ℝ q1 (r12 * q2) = 1 ∧ inner ℝ q2 (r20 * q0) = 1) ↔
          W = 1)) ∧
    -- (2b) MotherSpine-rooted holonomy ceiling on su2TwistedAlignment for any reciprocal 3-site connection
    (∀ (r : Fin 3 → Fin 3 → ℍ) (hr : ∀ i j, Quaternion.normSq (r i j) = 1),
        (∀ i j, r j i = star (r i j)) →
        let W := r 0 1 * r 1 2 * r 2 0
        (∀ (q : Fin 3 → ℍ) (hq : ∀ i, Quaternion.normSq (q i) = 1),
          su2TwistedAlignment triCoupling r hr q hq =
            2 * (inner ℝ (q 0) (r 0 1 * q 1) + inner ℝ (q 1) (r 1 2 * q 2) +
              inner ℝ (q 2) (r 2 0 * q 0)) ∧
          su2TwistedAlignment triCoupling r hr q hq ≤ 6 - (2 / 3 : ℝ) * (1 - W.re)) ∧
        (W ≠ 1 → ∀ (q : Fin 3 → ℍ) (hq : ∀ i, Quaternion.normSq (q i) = 1),
          su2TwistedAlignment triCoupling r hr q hq < 6) ∧
        ((∃ (q : Fin 3 → ℍ) (hq : ∀ i, Quaternion.normSq (q i) = 1),
          su2TwistedAlignment triCoupling r hr q hq = 6) ↔ W = 1)) ∧
    -- (2c) Pure-imaginary reciprocal curved witness (i, j, k), W = -1
    (∃ (hr : ∀ i j, Quaternion.normSq (curvedTriConn i j) = 1)
       (hqb : ∀ i, Quaternion.normSq (brokenTriState i) = 1),
        (∀ i j, curvedTriConn j i = star (curvedTriConn i j)) ∧
        curvedTriConn 0 1 * curvedTriConn 1 2 * curvedTriConn 2 0 = -1 ∧
        (∀ (p : ℝ) (u : ℍ) (hu : Quaternion.normSq u = 1),
          participationRatio (gramMatrix (fun _ : Fin 3 => quatCoords u)) = 1 ∧
          su2TwistedAlignment triCoupling curvedTriConn hr (fun _ => u) (fun _ => hu) = 0 ∧
          su2TwistedCoherenceCapital p triCoupling curvedTriConn hr (fun _ => u) (fun _ => hu) = 0) ∧
        (gramMatrix (fun i => quatCoords (brokenTriState i)) = 1 ∧
          participationRatio (gramMatrix (fun i => quatCoords (brokenTriState i))) = 3 ∧
          su2TwistedAlignment triCoupling curvedTriConn hr brokenTriState hqb = 2 ∧
          ∀ p : ℝ,
            su2TwistedCoherenceCapital p triCoupling curvedTriConn hr brokenTriState hqb = 2 * (3 : ℝ) ^ p ∧
            0 < su2TwistedCoherenceCapital p triCoupling curvedTriConn hr brokenTriState hqb)) := by
  have h2a :
      ∀ (r01 r12 r20 : ℍ),
        Quaternion.normSq r01 = 1 → Quaternion.normSq r12 = 1 → Quaternion.normSq r20 = 1 →
        let W := r01 * r12 * r20
        (∀ (q0 q1 q2 : ℍ),
          Quaternion.normSq q0 = 1 → Quaternion.normSq q1 = 1 → Quaternion.normSq q2 = 1 →
          inner ℝ q0 (r01 * q1) + inner ℝ q1 (r12 * q2) + inner ℝ q2 (r20 * q0) ≤
            3 - (1 - W.re) / 3) ∧
        (W ≠ 1 → ∀ (q0 q1 q2 : ℍ),
          Quaternion.normSq q0 = 1 → Quaternion.normSq q1 = 1 → Quaternion.normSq q2 = 1 →
          inner ℝ q0 (r01 * q1) + inner ℝ q1 (r12 * q2) + inner ℝ q2 (r20 * q0) < 3) ∧
        ((∃ (q0 q1 q2 : ℍ),
          Quaternion.normSq q0 = 1 ∧ Quaternion.normSq q1 = 1 ∧ Quaternion.normSq q2 = 1 ∧
          inner ℝ q0 (r01 * q1) = 1 ∧ inner ℝ q1 (r12 * q2) = 1 ∧ inner ℝ q2 (r20 * q0) = 1) ↔
          W = 1) := by
    intro r01 r12 r20 hr01 hr12 hr20
    dsimp only
    set W := r01 * r12 * r20
    have hW : Quaternion.normSq W = 1 := by
      simp [W, map_mul, hr01, hr12, hr20]
    have hbound :
        ∀ (q0 q1 q2 : ℍ),
          Quaternion.normSq q0 = 1 → Quaternion.normSq q1 = 1 → Quaternion.normSq q2 = 1 →
          inner ℝ q0 (r01 * q1) + inner ℝ q1 (r12 * q2) + inner ℝ q2 (r20 * q0) ≤
            3 - (1 - W.re) / 3 := by
      intro q0 q1 q2 hq0 hq1 hq2
      let a := q0 - r01 * q1
      let b := r01 * (q1 - r12 * q2)
      let c := (r01 * r12) * (q2 - r20 * q0)
      have hsum : a + b + c = (1 - W) * q0 := by
        simp only [a, b, c, W, mul_sub, sub_mul, one_mul, mul_assoc]
        abel
      have hna : Quaternion.normSq a = 2 * (1 - inner ℝ q0 (r01 * q1)) := by
        dsimp only [a]
        rw [quat_normSq_sub, hq0, map_mul, hr01, hq1]; ring
      have hnb : Quaternion.normSq b = 2 * (1 - inner ℝ q1 (r12 * q2)) := by
        dsimp only [b]
        rw [map_mul, hr01, one_mul, quat_normSq_sub, hq1, map_mul, hr12, hq2]; ring
      have hnc : Quaternion.normSq c = 2 * (1 - inner ℝ q2 (r20 * q0)) := by
        dsimp only [c]
        rw [map_mul, map_mul, hr01, hr12, one_mul, one_mul, quat_normSq_sub, hq2, map_mul, hr20, hq0]
        ring
      have hnabc : Quaternion.normSq (a + b + c) = 2 * (1 - W.re) := by
        rw [hsum, map_mul, hq0, mul_one, quat_normSq_sub]
        have h1 : Quaternion.normSq (1 : ℍ) = 1 := by simp [Quaternion.normSq_def']
        have hinner : inner ℝ (1 : ℍ) W = W.re := by
          simp [Quaternion.inner_def]
        rw [h1, hW, hinner]; ring
      have hineq := quat_normSq_sum3_le a b c
      rw [hnabc, hna, hnb, hnc] at hineq
      linarith
    refine ⟨hbound, ?_, ?_⟩
    · intro hWne q0 q1 q2 hq0 hq1 hq2
      have hre_le := quat_re_le_one_of_unit hW
      have hre_ne : W.re ≠ 1 := fun h => hWne ((quat_eq_one_iff_re_eq_one hW).mpr h)
      have hre_lt : W.re < 1 := lt_of_le_of_ne hre_le hre_ne
      have hb := hbound q0 q1 q2 hq0 hq1 hq2
      linarith
    · constructor
      · rintro ⟨q0, q1, q2, hq0, hq1, hq2, h01, h12, h20⟩
        have hb := hbound q0 q1 q2 hq0 hq1 hq2
        rw [h01, h12, h20] at hb
        have hre_le := quat_re_le_one_of_unit hW
        have hre_eq : W.re = 1 := by linarith
        exact (quat_eq_one_iff_re_eq_one hW).mpr hre_eq
      · intro hW1
        refine ⟨1, star r01, r20, ?_, ?_, hr20, ?_, ?_, ?_⟩
        · simp [Quaternion.normSq_def']
        · rw [Quaternion.normSq_star, hr01]
        · have h1 : r01 * star r01 = 1 := by
            have hst : Quaternion.normSq (star r01) = 1 := by rw [Quaternion.normSq_star, hr01]
            have h := quat_star_mul_self_of_unit hst
            rwa [star_star] at h
          rw [h1, ← quat_normSq_eq_inner_self]; simp [Quaternion.normSq_def']
        · have h2 : r12 * r20 = star r01 := by
            calc
              r12 * r20 = (star r01 * r01) * (r12 * r20) := by
                rw [quat_star_mul_self_of_unit hr01, one_mul]
              _ = star r01 * W := by simp only [W, mul_assoc]
              _ = star r01 := by rw [hW1, mul_one]
          rw [h2, ← quat_normSq_eq_inner_self, Quaternion.normSq_star, hr01]
        · rw [mul_one, ← quat_normSq_eq_inner_self, hr20]
  refine ⟨h2a, ?_, ?_⟩
  · -- (2b) MotherSpine-rooted holonomy ceiling on reciprocal 3-site connections
    intro r hr hrecip
    dsimp only
    have hcore := h2a (r 0 1) (r 1 2) (r 2 0) (hr 0 1) (hr 1 2) (hr 2 0)
    have halign_eq : ∀ (q : Fin 3 → ℍ) (hq : ∀ i, Quaternion.normSq (q i) = 1),
        su2TwistedAlignment triCoupling r hr q hq =
          2 * (inner ℝ (q 0) (r 0 1 * q 1) + inner ℝ (q 1) (r 1 2 * q 2) +
            inner ℝ (q 2) (r 2 0 * q 0)) := by
      intro q hq
      rw [su2TwistedAlignment_eq_sum]
      simp only [Fin.sum_univ_three, triCoupling, Kr]
      have h10 : inner ℝ (q 1) (r 1 0 * q 0) = inner ℝ (q 0) (r 0 1 * q 1) := by
        rw [hrecip 0 1, quat_inner_recip]
      have h21 : inner ℝ (q 2) (r 2 1 * q 1) = inner ℝ (q 1) (r 1 2 * q 2) := by
        rw [hrecip 1 2, quat_inner_recip]
      have h02 : inner ℝ (q 0) (r 0 2 * q 2) = inner ℝ (q 2) (r 2 0 * q 0) := by
        rw [hrecip 2 0, quat_inner_recip]
      simp [h10, h21, h02]
      ring
    refine ⟨?_, ?_, ?_⟩
    · intro q hq
      have heq := halign_eq q hq
      have hb := hcore.1 (q 0) (q 1) (q 2) (hq 0) (hq 1) (hq 2)
      refine ⟨heq, ?_⟩
      linarith
    · intro hWne q hq
      have heq := halign_eq q hq
      have hlt := hcore.2.1 hWne (q 0) (q 1) (q 2) (hq 0) (hq 1) (hq 2)
      linarith
    · constructor
      · rintro ⟨q, hq, h6⟩
        have heq := halign_eq q hq
        have h01_le : inner ℝ (q 0) (r 0 1 * q 1) ≤ 1 :=
          quat_inner_le_one_of_unit (hq 0) (by rw [map_mul, hr 0 1, hq 1, one_mul])
        have h12_le : inner ℝ (q 1) (r 1 2 * q 2) ≤ 1 :=
          quat_inner_le_one_of_unit (hq 1) (by rw [map_mul, hr 1 2, hq 2, one_mul])
        have h20_le : inner ℝ (q 2) (r 2 0 * q 0) ≤ 1 :=
          quat_inner_le_one_of_unit (hq 2) (by rw [map_mul, hr 2 0, hq 0, one_mul])
        exact hcore.2.2.mp ⟨q 0, q 1, q 2, hq 0, hq 1, hq 2, by linarith, by linarith, by linarith⟩
      · intro hW1
        rcases hcore.2.2.mpr hW1 with ⟨q0, q1, q2, hq0, hq1, hq2, h01, h12, h20⟩
        let q : Fin 3 → ℍ := ![q0, q1, q2]
        have hq : ∀ i : Fin 3, Quaternion.normSq (q i) = 1 := by
          intro i; fin_cases i <;> assumption
        refine ⟨q, hq, ?_⟩
        rw [halign_eq q hq]
        have hq0' : q 0 = q0 := rfl
        have hq1' : q 1 = q1 := rfl
        have hq2' : q 2 = q2 := rfl
        rw [hq0', hq1', hq2', h01, h12, h20]
        norm_num
  · -- (2c) Pure-imaginary reciprocal curved SU(2) triangle witness
    have hr : ∀ i j : Fin 3, Quaternion.normSq (curvedTriConn i j) = 1 := by
      intro i j
      fin_cases i <;> fin_cases j <;> simp [curvedTriConn, Quaternion.normSq_def']
    have hqb : ∀ i : Fin 3, Quaternion.normSq (brokenTriState i) = 1 := by
      intro i
      fin_cases i <;> simp [brokenTriState, Quaternion.normSq_def']
    have hrecip_c : ∀ i j : Fin 3, curvedTriConn j i = star (curvedTriConn i j) := by
      intro i j
      fin_cases i <;> fin_cases j <;> ext <;> simp [curvedTriConn]
    refine ⟨hr, hqb, hrecip_c, ?_, ?_, ?_⟩
    · ext <;> simp [curvedTriConn, Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]
    · intro p u hu
      have hpr_const : participationRatio (gramMatrix (fun _ : Fin 3 => quatCoords u)) = 1 := by
        have hG : gramMatrix (fun _ : Fin 3 => quatCoords u) = Matrix.of (fun _ _ => (1 : ℝ)) := by
          ext i j
          simp only [gramMatrix, Matrix.of_apply, quatCoords_dot_eq_inner, ← quat_normSq_eq_inner_self, hu]
        rw [hG]
        unfold participationRatio ZeroNNFrontier.frobSq
        simp [Matrix.trace]
        norm_num
      have halign_const :
          su2TwistedAlignment triCoupling curvedTriConn hr (fun _ => u) (fun _ => hu) = 0 := by
        rw [su2TwistedAlignment_eq_sum]
        have h_pure : ∀ (q : ℍ), q.re = 0 → inner ℝ u (q * u) = 0 := by
          intro q hqre
          rw [quat_inner_eq_re_star_mul]
          simp only [Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul,
            Quaternion.re_star, Quaternion.imI_star, Quaternion.imJ_star, Quaternion.imK_star, hqre]
          ring
        simp only [Fin.sum_univ_three, triCoupling, Kr]
        have hi : inner ℝ u (curvedTriConn 0 1 * u) = 0 := h_pure _ (by simp [curvedTriConn])
        have him : inner ℝ u (curvedTriConn 1 0 * u) = 0 := h_pure _ (by simp [curvedTriConn])
        have hj : inner ℝ u (curvedTriConn 1 2 * u) = 0 := h_pure _ (by simp [curvedTriConn])
        have hjm : inner ℝ u (curvedTriConn 2 1 * u) = 0 := h_pure _ (by simp [curvedTriConn])
        have hk : inner ℝ u (curvedTriConn 2 0 * u) = 0 := h_pure _ (by simp [curvedTriConn])
        have hkm : inner ℝ u (curvedTriConn 0 2 * u) = 0 := h_pure _ (by simp [curvedTriConn])
        simp [hi, him, hj, hjm, hk, hkm]
      refine ⟨hpr_const, halign_const, ?_⟩
      unfold su2TwistedCoherenceCapital capital
      rw [halign_const, zero_mul]
    · have hGb : gramMatrix (fun i => quatCoords (brokenTriState i)) = 1 := by
        ext i j
        simp only [gramMatrix, Matrix.of_apply, quatCoords_dot_eq_inner, Matrix.one_apply]
        by_cases hij : i = j
        · subst hij
          rw [← quat_normSq_eq_inner_self, hqb i]
          simp
        · simp only [if_neg hij]
          fin_cases i <;> fin_cases j <;>
            first | exact absurd rfl hij | simp [brokenTriState, Quaternion.inner_def]
      have hpr_b : participationRatio (gramMatrix (fun i => quatCoords (brokenTriState i))) = 3 := by
        rw [hGb]
        unfold participationRatio ZeroNNFrontier.frobSq
        simp [Matrix.trace, Matrix.one_apply]
        norm_num
      have halign_b :
          su2TwistedAlignment triCoupling curvedTriConn hr brokenTriState hqb = 2 := by
        rw [su2TwistedAlignment_eq_sum]
        simp [Fin.sum_univ_three, triCoupling, Kr, brokenTriState, curvedTriConn,
          Quaternion.inner_def]
        norm_num
      refine ⟨hGb, hpr_b, halign_b, ?_⟩
      intro p
      have hcap :
          su2TwistedCoherenceCapital p triCoupling curvedTriConn hr brokenTriState hqb =
            2 * (3 : ℝ) ^ p := by
        unfold su2TwistedCoherenceCapital capital
        rw [halign_b, hpr_b]
      refine ⟨hcap, ?_⟩
      rw [hcap]
      exact mul_pos (by norm_num) (Real.rpow_pos_of_pos (by norm_num) p)

/-! ## Theorem 3: Gauge-Sector Coherence Capital on `so(D)` & Non-Abelian Separation -/

/-- **THEOREM 3 (`root := .mathematics`):**
Gauge-Sector Coherence Capital `C_p^op(Ω) := capital (gaugeCurvature Ω) (PR(gaugeGram Ω)^p)`
and its scale-invariant normalized form `normalizedGaugeCapital`:
1. Exact adjoint `O(D)` invariance under `Ω a ↦ Q * Ω a * Qᵀ` (`IsOrthogonal Q`).
2. Positive semidefiniteness of `gaugeGram Ω` and nonnegativity of `gaugeCurvature Ω`,
   `gaugeCoherenceCapital`, and `normalizedGaugeCapital`.
3. Exact vanishing (`= 0`) of curvature, `gaugeCoherenceCapital`, and `normalizedGaugeCapital`
   for EVERY pairwise commuting family (including Cartan tori) and EVERY rank-1 single-axis
   collapse `Ω a = θ a • Ω₀`.
4. Exact scale invariance (`0 < c`) of `PR(gaugeGram (c • Ω))` and `normalizedGaugeCapital p (c • Ω)`.
5. Concrete norm-matched `D = 4, M = 2` separation: non-Abelian `so(3) ⊂ so(4)` achieves
   `gaugeGram = 1`, `PR = 2`, `gaugeCurvature = 2`, `C_p^op = 2 * 2^p > 0`, and
   `normalizedGaugeCapital p = (1/2) * 2^p > 0`, whereas the commuting Cartan torus
   `so(2) ⊕ so(2) ⊂ so(4)` has identical `gaugeGram = 1`, `PR = 2`, yet `gaugeCurvature = 0`,
   `C_p^op = 0`, and `normalizedGaugeCapital p = 0`. -/
theorem gaugeSector_coherenceCapital_nonabelian_separation :
    -- (3a) Exact adjoint O(D) invariance
    (∀ {M D : ℕ} (p : ℝ) (Q : Matrix (Fin D) (Fin D) ℝ), IsOrthogonal Q →
        ∀ (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ),
          let Ω' : Fin M → Matrix (Fin D) (Fin D) ℝ := fun a => Q * Ω a * Qᵀ
          gaugeGram Ω' = gaugeGram Ω ∧
          gaugeCurvature Ω' = gaugeCurvature Ω ∧
          gaugeCoherenceCapital p Ω' = gaugeCoherenceCapital p Ω ∧
          normalizedGaugeCapital p Ω' = normalizedGaugeCapital p Ω) ∧
    -- (3b) PSD & nonnegativity
    (∀ {M D : ℕ} (p : ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ),
        (gaugeGram Ω).PosSemidef ∧
        0 ≤ gaugeCurvature Ω ∧
        0 ≤ gaugeCoherenceCapital p Ω ∧
        0 ≤ normalizedGaugeCapital p Ω) ∧
    -- (3c) Abelian / commuting & rank-1 single-axis vanishing
    (∀ {M D : ℕ} (p : ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ),
        (∀ a b, Ω a * Ω b = Ω b * Ω a) →
        gaugeCurvature Ω = 0 ∧
        gaugeCoherenceCapital p Ω = 0 ∧
        normalizedGaugeCapital p Ω = 0) ∧
    (∀ {M D : ℕ} (p : ℝ) (Ω₀ : Matrix (Fin D) (Fin D) ℝ) (θ : Fin M → ℝ),
        let Ω : Fin M → Matrix (Fin D) (Fin D) ℝ := fun a => θ a • Ω₀
        gaugeCurvature Ω = 0 ∧
        gaugeCoherenceCapital p Ω = 0 ∧
        normalizedGaugeCapital p Ω = 0) ∧
    -- (3d) Exact positive scale invariance of PR and normalizedGaugeCapital
    (∀ {M D : ℕ} (p c : ℝ), 0 < c →
        ∀ (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ),
          let Ωc : Fin M → Matrix (Fin D) (Fin D) ℝ := fun a => c • Ω a
          gaugeGram Ωc = (c ^ 2) • gaugeGram Ω ∧
          gaugeCurvature Ωc = c ^ 4 * gaugeCurvature Ω ∧
          participationRatio (gaugeGram Ωc) = participationRatio (gaugeGram Ω) ∧
          normalizedGaugeCapital p Ωc = normalizedGaugeCapital p Ω) ∧
    -- (3e) Norm-matched D = 4, M = 2 separation: non-Abelian so(3) vs commuting Cartan torus
    ((∀ a : Fin 2, (so3Pair4 a)ᵀ = -so3Pair4 a ∧ (cartanPair4 a)ᵀ = -cartanPair4 a) ∧
      gaugeGram so3Pair4 = 1 ∧ gaugeGram cartanPair4 = 1 ∧
      participationRatio (gaugeGram so3Pair4) = 2 ∧
      participationRatio (gaugeGram cartanPair4) = 2 ∧
      gaugeCurvature so3Pair4 = 2 ∧
      gaugeCurvature cartanPair4 = 0 ∧
      (∀ p : ℝ,
        gaugeCoherenceCapital p so3Pair4 = 2 * (2 : ℝ) ^ p ∧
        0 < gaugeCoherenceCapital p so3Pair4 ∧
        normalizedGaugeCapital p so3Pair4 = (1 / 2 : ℝ) * (2 : ℝ) ^ p ∧
        0 < normalizedGaugeCapital p so3Pair4 ∧
        gaugeCoherenceCapital p cartanPair4 = 0 ∧
        normalizedGaugeCapital p cartanPair4 = 0)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · -- (3a) Adjoint O(D) invariance
    intro M D p Q hQ Ω
    dsimp only
    have hG : gaugeGram (fun a => Q * Ω a * Qᵀ) = gaugeGram Ω := by
      ext a b
      simp only [gaugeGram, Matrix.of_apply, frobInner_conj_ortho hQ]
    have hF : gaugeCurvature (fun a => Q * Ω a * Qᵀ) = gaugeCurvature Ω := by
      unfold gaugeCurvature
      congr 1
      refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
      rw [commutator_conj_ortho hQ, frobSq_conj_ortho hQ]
    refine ⟨hG, hF, ?_, ?_⟩
    · unfold gaugeCoherenceCapital; rw [hG, hF]
    · unfold normalizedGaugeCapital; rw [hG, hF]
  · -- (3b) PSD & nonnegativity
    intro M D p Ω
    refine ⟨gaugeGram_posSemidef Ω, gaugeCurvature_nonneg Ω, ?_, ?_⟩
    · unfold gaugeCoherenceCapital capital
      exact mul_nonneg (gaugeCurvature_nonneg Ω)
        (Real.rpow_nonneg (participationRatio_nonneg' (gaugeGram Ω)) p)
    · unfold normalizedGaugeCapital capital
      exact mul_nonneg (div_nonneg (gaugeCurvature_nonneg Ω) (sq_nonneg _))
        (Real.rpow_nonneg (participationRatio_nonneg' (gaugeGram Ω)) p)
  · -- (3c-i) Commuting vanishing
    intro M D p Ω hcomm
    have hF : gaugeCurvature Ω = 0 := by
      unfold gaugeCurvature
      have h0 : ∀ a b : Fin M, ZeroNNFrontier.frobSq (Ω a * Ω b - Ω b * Ω a) = 0 := by
        intro a b
        rw [hcomm a b, sub_self]
        unfold ZeroNNFrontier.frobSq
        simp
      simp [h0]
    refine ⟨hF, ?_, ?_⟩
    · unfold gaugeCoherenceCapital capital; rw [hF, zero_mul]
    · unfold normalizedGaugeCapital capital; rw [hF, zero_div, zero_mul]
  · -- (3c-ii) Rank-1 single-axis vanishing
    intro M D p Ω₀ θ
    dsimp only
    have hcomm : ∀ a b : Fin M, (θ a • Ω₀) * (θ b • Ω₀) = (θ b • Ω₀) * (θ a • Ω₀) := by
      intro a b
      simp only [Matrix.smul_mul, Matrix.mul_smul, smul_smul, mul_comm (θ a) (θ b)]
    have hF : gaugeCurvature (fun a => θ a • Ω₀) = 0 := by
      unfold gaugeCurvature
      have hsum0 :
          ∑ a : Fin M, ∑ b : Fin M,
            ZeroNNFrontier.frobSq ((θ a • Ω₀) * (θ b • Ω₀) - (θ b • Ω₀) * (θ a • Ω₀)) = 0 := by
        refine Finset.sum_eq_zero fun a _ => Finset.sum_eq_zero fun b _ => ?_
        rw [hcomm a b, sub_self]
        unfold ZeroNNFrontier.frobSq
        simp
      rw [hsum0, mul_zero]
    refine ⟨hF, ?_, ?_⟩
    · unfold gaugeCoherenceCapital capital; rw [hF, zero_mul]
    · unfold normalizedGaugeCapital capital; rw [hF, zero_div, zero_mul]
  · -- (3d) Exact positive scale invariance
    intro M D p c hc Ω
    dsimp only
    have hc_ne : c ≠ 0 := hc.ne'
    have hG : gaugeGram (fun a => c • Ω a) = (c ^ 2) • gaugeGram Ω := by
      ext a b
      simp only [gaugeGram, Matrix.of_apply, Matrix.smul_apply, smul_eq_mul, frobInner]
      rw [← mul_assoc, mul_comm (c ^ 2) (1 / 2 : ℝ), mul_assoc]
      congr 1
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => by ring
    have hF : gaugeCurvature (fun a => c • Ω a) = c ^ 4 * gaugeCurvature Ω := by
      unfold gaugeCurvature
      rw [← mul_assoc, mul_comm (c ^ 4) (1 / 2 : ℝ), mul_assoc]
      congr 1
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun a _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun b _ => ?_
      have hcom : (c • Ω a) * (c • Ω b) - (c • Ω b) * (c • Ω a) =
          (c ^ 2) • (Ω a * Ω b - Ω b * Ω a) := by
        simp only [Matrix.smul_mul, Matrix.mul_smul, smul_smul, ← sq, smul_sub]
      rw [hcom]
      unfold ZeroNNFrontier.frobSq
      simp only [Matrix.smul_apply, smul_eq_mul, mul_pow]
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => by ring
    have htr : Matrix.trace (gaugeGram (fun a => c • Ω a)) = c ^ 2 * Matrix.trace (gaugeGram Ω) := by
      rw [hG, Matrix.trace_smul, smul_eq_mul]
    have hfrob :
        ZeroNNFrontier.frobSq (gaugeGram (fun a => c • Ω a)) =
          c ^ 4 * ZeroNNFrontier.frobSq (gaugeGram Ω) := by
      rw [hG]
      unfold ZeroNNFrontier.frobSq
      simp only [Matrix.smul_apply, smul_eq_mul, mul_pow]
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => by ring
    have hPR : participationRatio (gaugeGram (fun a => c • Ω a)) = participationRatio (gaugeGram Ω) := by
      unfold participationRatio
      rw [htr, hfrob, mul_pow]
      have hc4 : (c ^ 2) ^ 2 = c ^ 4 := by ring
      rw [hc4, mul_div_mul_left _ _ (pow_ne_zero 4 hc_ne)]
    refine ⟨hG, hF, hPR, ?_⟩
    unfold normalizedGaugeCapital capital
    rw [hF, htr, hPR, mul_pow]
    have hc4 : (c ^ 2) ^ 2 = c ^ 4 := by ring
    rw [hc4, mul_div_mul_left _ _ (pow_ne_zero 4 hc_ne)]
  · -- (3e) Concrete norm-matched D = 4, M = 2 witness
    have hskew : ∀ a : Fin 2, (so3Pair4 a)ᵀ = -so3Pair4 a ∧ (cartanPair4 a)ᵀ = -cartanPair4 a := by
      intro a
      fin_cases a <;> constructor <;> (
        ext i j
        fin_cases i <;> fin_cases j <;>
          simp [so3Pair4, cartanPair4, skewPlane, Matrix.transpose_apply])
    have hGs : gaugeGram so3Pair4 = 1 := by
      ext a b
      fin_cases a <;> fin_cases b <;> (
        simp [gaugeGram, so3Pair4, skewPlane, frobInner, Fin.sum_univ_four]
        try norm_num)
    have hGc : gaugeGram cartanPair4 = 1 := by
      ext a b
      fin_cases a <;> fin_cases b <;> (
        simp [gaugeGram, cartanPair4, skewPlane, frobInner, Fin.sum_univ_four]
        try norm_num)
    have hPRs : participationRatio (gaugeGram so3Pair4) = 2 := by
      rw [hGs]; unfold participationRatio ZeroNNFrontier.frobSq
      simp [Matrix.trace, Fin.sum_univ_two]; norm_num
    have hPRc : participationRatio (gaugeGram cartanPair4) = 2 := by
      rw [hGc]; unfold participationRatio ZeroNNFrontier.frobSq
      simp [Matrix.trace, Fin.sum_univ_two]; norm_num
    have hFs : gaugeCurvature so3Pair4 = 2 := by
      unfold gaugeCurvature ZeroNNFrontier.frobSq
      simp only [Fin.sum_univ_two, Fin.sum_univ_four, so3Pair4, skewPlane,
        Matrix.cons_val_zero, Matrix.cons_val_one,
        Matrix.sub_apply, Matrix.mul_apply, Matrix.of_apply]
      norm_num
    have hFc : gaugeCurvature cartanPair4 = 0 := by
      unfold gaugeCurvature ZeroNNFrontier.frobSq
      simp only [Fin.sum_univ_two, Fin.sum_univ_four, cartanPair4, skewPlane,
        Matrix.cons_val_zero, Matrix.cons_val_one,
        Matrix.sub_apply, Matrix.mul_apply, Matrix.of_apply]
      norm_num
    have htrs : Matrix.trace (gaugeGram so3Pair4) = 2 := by
      rw [hGs]; simp [Matrix.trace]
    refine ⟨hskew, hGs, hGc, hPRs, hPRc, hFs, hFc, ?_⟩
    intro p
    have h2pos : 0 < (2 : ℝ) ^ p := Real.rpow_pos_of_pos (by norm_num) p
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
    · unfold gaugeCoherenceCapital capital; rw [hFs, hPRs]
    · unfold gaugeCoherenceCapital capital; rw [hFs, hPRs]; linarith
    · unfold normalizedGaugeCapital capital; rw [hFs, htrs, hPRs]; norm_num
    · unfold normalizedGaugeCapital capital; rw [hFs, htrs, hPRs]; norm_num; linarith
    · unfold gaugeCoherenceCapital capital; rw [hFc, zero_mul]
    · unfold normalizedGaugeCapital capital; rw [hFc, zero_div, zero_mul]

/-! ## Theorem 4: Filler-Transparency & Subspace-Factored Associative Gauge Folding -/

private lemma blockDiagIdRot_mulVec {D₁ D₂ : ℕ} (Q : Matrix (Fin D₂) (Fin D₂) ℝ)
    (u : Fin D₁ → ℝ) (w : Fin D₂ → ℝ) :
    blockDiagIdRot D₁ D₂ Q *ᵥ joinVec u w = joinVec u (Q *ᵥ w) := by
  ext i
  simp only [Matrix.mulVec, dotProduct, blockDiagIdRot, Matrix.of_apply, joinVec]
  by_cases hi : i.val < D₁
  · let i₁ : Fin D₁ := ⟨i.val, hi⟩
    have hi_eq : i = Fin.castAdd D₂ i₁ := by ext; rfl
    rw [hi_eq]
    have hlt : (Fin.castAdd D₂ i₁).val < D₁ := i₁.isLt
    simp only [Fin.addCases_left, hlt, ↓reduceDIte]
    simp only [ite_mul, one_mul, zero_mul, Finset.sum_ite_eq, Finset.mem_univ, ↓reduceIte,
      Fin.addCases_left]
  · let i₂ : Fin D₂ := ⟨i.val - D₁, by omega⟩
    have hi_eq : i = Fin.natAdd D₁ i₂ := by ext; simp [i₂]; omega
    rw [hi_eq]
    have hnot : ¬ (Fin.natAdd D₁ i₂).val < D₁ := by simp
    simp only [Fin.addCases_right, hnot, ↓reduceDIte]
    rw [Fin.sum_univ_add]
    have hleft :
        ∑ x : Fin D₁,
          (if hj : (Fin.castAdd D₂ x).val < D₁ then (0 : ℝ)
            else Q ⟨(Fin.natAdd D₁ i₂).val - D₁, by omega⟩ ⟨(Fin.castAdd D₂ x).val - D₁, by omega⟩) *
            Fin.addCases u w (Fin.castAdd D₂ x) = 0 := by
      refine Finset.sum_eq_zero fun x _ => by simp
    rw [hleft, zero_add]
    refine Finset.sum_congr rfl fun y _ => ?_
    have hy' : ¬ (D₁ + y.val < D₁) := by omega
    simp [hy']

private lemma blockDiagIdRot_transpose {D₁ D₂ : ℕ} (Q : Matrix (Fin D₂) (Fin D₂) ℝ) :
    (blockDiagIdRot D₁ D₂ Q)ᵀ = blockDiagIdRot D₁ D₂ Qᵀ := by
  ext i j
  simp only [Matrix.transpose_apply, blockDiagIdRot, Matrix.of_apply]
  by_cases hi : i.val < D₁ <;> by_cases hj : j.val < D₁
  · simp [hi, hj, eq_comm]
  · simp [hi, hj]
    intro h
    exact absurd (h ▸ hi) hj
  · simp [hi, hj]
    intro h
    exact absurd (h.symm ▸ hj) hi
  · simp [hi, hj]

private lemma blockDiagIdRot_mul {D₁ D₂ : ℕ} (Q₂ Q₁ : Matrix (Fin D₂) (Fin D₂) ℝ) :
    blockDiagIdRot D₁ D₂ Q₂ * blockDiagIdRot D₁ D₂ Q₁ = blockDiagIdRot D₁ D₂ (Q₂ * Q₁) := by
  ext i j
  rw [Matrix.mul_apply, Fin.sum_univ_add]
  by_cases hi : i.val < D₁ <;> by_cases hj : j.val < D₁
  · have hright : ∑ y : Fin D₂,
        blockDiagIdRot D₁ D₂ Q₂ i (Fin.natAdd D₁ y) *
          blockDiagIdRot D₁ D₂ Q₁ (Fin.natAdd D₁ y) j = 0 := by
      refine Finset.sum_eq_zero fun y _ => ?_
      have hne : i ≠ Fin.natAdd D₁ y := fun h => by
        have := congr_arg Fin.val h; simp at this; omega
      simp [blockDiagIdRot, hi, hne]
    rw [hright, add_zero]
    let i₁ : Fin D₁ := ⟨i.val, hi⟩
    have hi_eq : i = Fin.castAdd D₂ i₁ := by ext; rfl
    rw [hi_eq]
    have h1 : ∀ x : Fin D₁,
        blockDiagIdRot D₁ D₂ Q₂ (Fin.castAdd D₂ i₁) (Fin.castAdd D₂ x) *
          blockDiagIdRot D₁ D₂ Q₁ (Fin.castAdd D₂ x) j =
        if i₁ = x then (if Fin.castAdd D₂ x = j then (1 : ℝ) else 0) else 0 := by
      intro x
      by_cases hix : i₁ = x
      · subst hix; simp [blockDiagIdRot]
      · have hne : Fin.castAdd D₂ i₁ ≠ Fin.castAdd D₂ x := fun h => hix (Fin.castAdd_injective D₁ D₂ h)
        simp [blockDiagIdRot, hix, hne]
    simp only [h1, Finset.sum_ite_eq, Finset.mem_univ, ↓reduceIte]
    simp [blockDiagIdRot]
  · have hne : i ≠ j := fun h => hj (h ▸ hi)
    have h1 : ∑ x : Fin D₁,
        blockDiagIdRot D₁ D₂ Q₂ i (Fin.castAdd D₂ x) *
          blockDiagIdRot D₁ D₂ Q₁ (Fin.castAdd D₂ x) j = 0 := by
      refine Finset.sum_eq_zero fun x _ => ?_
      have hxj : Fin.castAdd D₂ x ≠ j := fun h => hj (h ▸ x.isLt)
      simp [blockDiagIdRot, hxj]
    have h2 : ∑ y : Fin D₂,
        blockDiagIdRot D₁ D₂ Q₂ i (Fin.natAdd D₁ y) *
          blockDiagIdRot D₁ D₂ Q₁ (Fin.natAdd D₁ y) j = 0 := by
      refine Finset.sum_eq_zero fun y _ => ?_
      have hiy : i ≠ Fin.natAdd D₁ y := fun h => by
        have := congr_arg Fin.val h; simp at this; omega
      simp [blockDiagIdRot, hi, hiy]
    rw [h1, h2, add_zero]
    simp [blockDiagIdRot, hi, hne]
  · have h1 : ∑ x : Fin D₁,
        blockDiagIdRot D₁ D₂ Q₂ i (Fin.castAdd D₂ x) *
          blockDiagIdRot D₁ D₂ Q₁ (Fin.castAdd D₂ x) j = 0 := by
      refine Finset.sum_eq_zero fun x _ => by simp [blockDiagIdRot, hi]
    have h2 : ∑ y : Fin D₂,
        blockDiagIdRot D₁ D₂ Q₂ i (Fin.natAdd D₁ y) *
          blockDiagIdRot D₁ D₂ Q₁ (Fin.natAdd D₁ y) j = 0 := by
      refine Finset.sum_eq_zero fun y _ => by simp [blockDiagIdRot, hj]
    rw [h1, h2, add_zero]
    simp [blockDiagIdRot, hi, hj]
  · have h1 : ∑ x : Fin D₁,
        blockDiagIdRot D₁ D₂ Q₂ i (Fin.castAdd D₂ x) *
          blockDiagIdRot D₁ D₂ Q₁ (Fin.castAdd D₂ x) j = 0 := by
      refine Finset.sum_eq_zero fun x _ => by simp [blockDiagIdRot, hi]
    rw [h1, zero_add]
    simp only [blockDiagIdRot, Matrix.of_apply, hi, hj, ↓reduceDIte, Matrix.mul_apply]
    refine Finset.sum_congr rfl fun y _ => ?_
    have hy' : ¬ (D₁ + y.val < D₁) := by omega
    simp [hy']

private lemma blockDiagIdRot_one (D₁ D₂ : ℕ) :
    blockDiagIdRot D₁ D₂ 1 = 1 := by
  ext i j
  simp only [blockDiagIdRot, Matrix.of_apply, Matrix.one_apply]
  by_cases hi : i.val < D₁ <;> by_cases hj : j.val < D₁
  · simp [hi]
  · have hne : i ≠ j := fun h => hj (h ▸ hi)
    simp [hi, hne]
  · have hne : i ≠ j := fun h => hi (h.symm ▸ hj)
    simp [hi, hj, hne]
  · simp only [hi, hj, ↓reduceDIte]
    by_cases hij : i = j
    · subst hij; simp
    · have hne : (⟨i.val - D₁, by omega⟩ : Fin D₂) ≠ ⟨j.val - D₁, by omega⟩ := by
        intro h
        have hv := congr_arg Fin.val h
        simp at hv
        exact hij (Fin.ext (by omega))
      simp [hij, hne]

private lemma dot_joinVec {D₁ D₂ : ℕ} (u₁ u₂ : Fin D₁ → ℝ) (w₁ w₂ : Fin D₂ → ℝ) :
    dot (joinVec u₁ w₁) (joinVec u₂ w₂) = dot u₁ u₂ + dot w₁ w₂ := by
  unfold dot joinVec
  rw [Fin.sum_univ_add]
  simp only [Fin.addCases_left, Fin.addCases_right]

/-- **THEOREM 4 (`root := .mathematics`):**
Filler-Transparency & Subspace-Factored Associative Gauge Folding:
1. Exact trailing filler-transparency of `.R` on `GaugeFoldState`: for orthogonal `s.R`,
   `(gaugeFoldComp f s).R = s.R ↔ f.R = 1`, and sequentially left-folding any finite list of
   identity-rotation packets (`∀ f ∈ fs, f.R = 1`) via `foldTrailing` leaves `.R` identically `s.R`.
2. Subspace-factored block orthogonal operator `blockDiagIdRot D₁ D₂ Q := I_{D₁} ⊕ Q`:
   - Preserves orthogonality (`IsOrthogonal Q → IsOrthogonal (blockDiagIdRot D₁ D₂ Q)`),
   - Forms an exact monoid homomorphism (`1` and `*`),
   - Leaves every base/radar coordinate strictly invariant while acting isometrically on the
     fiber subspace (`normSq (Q *ᵥ w₂) = normSq w₂`), and
   - Splits inner products additively: `dot (u₁ ⊕ w₁) ((I ⊕ Q)(u₂ ⊕ w₂)) = dot u₁ u₂ + dot w₁ (Q *ᵥ w₂)`.
3. Concrete non-Abelian `SO(3)` fiber witness (`D₁ = 1, D₂ = 3`): `rot01_3` and `rot12_3` are
   orthogonal with `det = 1`, fail to commute (`rot01_3 * rot12_3 ≠ rot12_3 * rot01_3`), induce
   non-commuting block operators `I₁ ⊕ rot01_3` and `I₁ ⊕ rot12_3`, and rotate fiber
   `![1, 0, 0] ↦ ![0, 1, 0]` while fixing base coordinate `![7]`. -/
theorem filler_transparency_and_subspace_factored_gauge_fold :
    -- (4a) Exact trailing filler-transparency of the orthogonal component `.R`
    (∀ {D : ℕ} (s f : GaugeFoldState D), IsOrthogonal s.R →
        ((gaugeFoldComp f s).R = s.R ↔ f.R = 1)) ∧
    (∀ {D : ℕ} (s : GaugeFoldState D) (fs : List (GaugeFoldState D)),
        (∀ f ∈ fs, f.R = 1) → (foldTrailing s fs).R = s.R) ∧
    -- (4b) Subspace-factored I_{D₁} ⊕ Q gauge fold
    (∀ (D₁ D₂ : ℕ) (Q Q₁ Q₂ : Matrix (Fin D₂) (Fin D₂) ℝ),
        (IsOrthogonal Q → IsOrthogonal (blockDiagIdRot D₁ D₂ Q)) ∧
        blockDiagIdRot D₁ D₂ 1 = 1 ∧
        blockDiagIdRot D₁ D₂ Q₂ * blockDiagIdRot D₁ D₂ Q₁ = blockDiagIdRot D₁ D₂ (Q₂ * Q₁) ∧
        (∀ (u₁ u₂ : Fin D₁ → ℝ) (w₁ w₂ : Fin D₂ → ℝ),
          blockDiagIdRot D₁ D₂ Q *ᵥ joinVec u₂ w₂ = joinVec u₂ (Q *ᵥ w₂) ∧
          (IsOrthogonal Q → normSq (Q *ᵥ w₂) = normSq w₂) ∧
          dot (joinVec u₁ w₁) (blockDiagIdRot D₁ D₂ Q *ᵥ joinVec u₂ w₂) =
            dot u₁ u₂ + dot w₁ (Q *ᵥ w₂))) ∧
    -- (4c) Concrete non-Abelian SO(3) fiber witness (D₁ = 1, D₂ = 3; orthogonal with det = 1)
    (IsOrthogonal rot01_3 ∧ IsOrthogonal rot12_3 ∧
      Matrix.det rot01_3 = 1 ∧ Matrix.det rot12_3 = 1 ∧
      rot01_3 * rot12_3 ≠ rot12_3 * rot01_3 ∧
      blockDiagIdRot 1 3 rot01_3 * blockDiagIdRot 1 3 rot12_3 ≠
        blockDiagIdRot 1 3 rot12_3 * blockDiagIdRot 1 3 rot01_3 ∧
      blockDiagIdRot 1 3 rot01_3 *ᵥ joinVec ![7] ![1, 0, 0] = joinVec ![7] ![0, 1, 0]) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro D s f hs
    unfold gaugeFoldComp
    dsimp only
    constructor
    · intro heq
      calc
        f.R = f.R * 1 := (Matrix.mul_one _).symm
        _ = f.R * (s.R * s.Rᵀ) := by rw [hs.2]
        _ = (f.R * s.R) * s.Rᵀ := (Matrix.mul_assoc _ _ _).symm
        _ = s.R * s.Rᵀ := by rw [heq]
        _ = 1 := hs.2
    · intro hf
      rw [hf, Matrix.one_mul]
  · intro D s fs
    induction fs generalizing s with
    | nil =>
      intro _
      rfl
    | cons f fs ih =>
      intro hall
      have hf : f.R = 1 := hall f (by simp)
      have hrest : ∀ g ∈ fs, g.R = 1 := fun g hg => hall g (by simp [hg])
      simp only [foldTrailing]
      rw [ih (gaugeFoldComp f s) hrest]
      simp [gaugeFoldComp, hf]
  · intro D₁ D₂ Q Q₁ Q₂
    refine ⟨?_, blockDiagIdRot_one D₁ D₂, blockDiagIdRot_mul Q₂ Q₁, ?_⟩
    · intro hQ
      constructor
      · rw [blockDiagIdRot_transpose, blockDiagIdRot_mul, hQ.1, blockDiagIdRot_one]
      · rw [blockDiagIdRot_transpose, blockDiagIdRot_mul, hQ.2, blockDiagIdRot_one]
    · intro u₁ u₂ w₁ w₂
      refine ⟨blockDiagIdRot_mulVec Q u₂ w₂, ?_, ?_⟩
      · intro hQ
        exact dot_ortho' hQ w₂ w₂
      · rw [blockDiagIdRot_mulVec, dot_joinVec]
  · -- (4c) Concrete non-Abelian SO(3) fiber witness
    have ho1 : IsOrthogonal rot01_3 := by
      constructor <;> (
        ext i j
        fin_cases i <;> fin_cases j <;>
          simp [rot01_3, Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_three])
    have ho2 : IsOrthogonal rot12_3 := by
      constructor <;> (
        ext i j
        fin_cases i <;> fin_cases j <;>
          simp [rot12_3, Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_three])
    have hd1 : Matrix.det rot01_3 = 1 := by
      rw [Matrix.det_fin_three]; simp [rot01_3]
    have hd2 : Matrix.det rot12_3 = 1 := by
      rw [Matrix.det_fin_three]; simp [rot12_3]
    have hnc : rot01_3 * rot12_3 ≠ rot12_3 * rot01_3 := by
      intro h
      have h02 := congr_fun (congr_fun h 0) 2
      simp [rot01_3, rot12_3, Matrix.mul_apply, Fin.sum_univ_three] at h02
    have hnc_blk : blockDiagIdRot 1 3 rot01_3 * blockDiagIdRot 1 3 rot12_3 ≠
        blockDiagIdRot 1 3 rot12_3 * blockDiagIdRot 1 3 rot01_3 := by
      rw [blockDiagIdRot_mul, blockDiagIdRot_mul]
      intro h
      have h13 := congr_fun (congr_fun h 1) 3
      simp [blockDiagIdRot, rot01_3, rot12_3, Matrix.mul_apply, Fin.sum_univ_three] at h13
    have hact : blockDiagIdRot 1 3 rot01_3 *ᵥ joinVec ![7] ![1, 0, 0] = joinVec ![7] ![0, 1, 0] := by
      rw [blockDiagIdRot_mulVec]
      congr 1
      ext i
      fin_cases i <;> simp [rot01_3, Matrix.mulVec, dotProduct, Fin.sum_univ_three]
    exact ⟨ho1, ho2, hd1, hd2, hnc, hnc_blk, hact⟩

/-! ## Theorem 5: Content-Addressed Routing Stationarity, Bilinear Saddle & Collision Dilution -/

private lemma thm5_a :
    ∀ {M C : ℕ} (_hM : 0 < M) (c : ℝ) (k : Fin M)
      (v : Fin M → Fin C → ℝ) (y : Fin C → ℝ),
      HasDerivAt (fun t => routingLoss (Function.update (fun _ : Fin M => c) k t) v y)
        ((1 / (M : ℝ)) * dot (fun idx => meanVec v idx - y idx)
          (fun idx => v k idx - meanVec v idx)) c := by
  intro M C hM c k v y
  have hMne : (M : ℝ) ≠ 0 := (Nat.cast_pos.mpr hM).ne'
  have hexp_ne : Real.exp c ≠ 0 := (Real.exp_pos c).ne'
  have hval : ∀ idx : Fin C,
      routedOut (Function.update (fun _ : Fin M => c) k c) v idx = meanVec v idx := by
    intro idx
    unfold routedOut softmaxWeight meanVec
    simp only [Function.update_eq_self, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
      nsmul_eq_mul]
    rw [← Finset.mul_sum]
    field_simp [hMne, hexp_ne]
  have hcoord : ∀ idx : Fin C,
      HasDerivAt (fun t => routedOut (Function.update (fun _ : Fin M => c) k t) v idx - y idx)
        ((1 / (M : ℝ)) * (v k idx - meanVec v idx)) c := by
    intro idx
    unfold routedOut
    have hterm : ∀ b : Fin M,
        HasDerivAt (fun t => softmaxWeight (Function.update (fun _ : Fin M => c) k t) b * v b idx)
          ((if b = k then ((M : ℝ) - 1) / (M : ℝ) ^ 2 else -(1 : ℝ) / (M : ℝ) ^ 2) * v b idx) c :=
      fun b => (hasDerivAt_softmax_at_uniform hM c k b).mul_const (v b idx)
    have hs := (HasDerivAt.fun_sum (u := Finset.univ)
      (A := fun b t => softmaxWeight (Function.update (fun _ : Fin M => c) k t) b * v b idx)
      (A' := fun b => (if b = k then ((M : ℝ) - 1) / (M : ℝ) ^ 2 else -(1 : ℝ) / (M : ℝ) ^ 2) * v b idx)
      (fun b _ => hterm b)).sub_const (y idx)
    convert hs using 1
    have hsplit :
        ∀ b : Fin M,
          (if b = k then ((M : ℝ) - 1) / (M : ℝ) ^ 2 else -(1 : ℝ) / (M : ℝ) ^ 2) * v b idx =
            (if b = k then (1 / (M : ℝ)) * v b idx else 0) - (1 / (M : ℝ) ^ 2) * v b idx := by
      intro b
      by_cases hbk : b = k
      · subst hbk; simp only [↓reduceIte]; field_simp [hMne]
      · simp only [if_neg hbk]; ring
    simp only [hsplit, Finset.sum_sub_distrib, Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte,
      ← Finset.mul_sum]
    unfold meanVec
    field_simp [hMne]
  unfold routingLoss normSq dot
  have hsum := (HasDerivAt.fun_sum (u := Finset.univ)
    (A := fun idx t => (routedOut (Function.update (fun _ : Fin M => c) k t) v idx - y idx) *
      (routedOut (Function.update (fun _ : Fin M => c) k t) v idx - y idx))
    (A' := fun idx =>
      ((1 / (M : ℝ)) * (v k idx - meanVec v idx)) * (meanVec v idx - y idx) +
      (meanVec v idx - y idx) * ((1 / (M : ℝ)) * (v k idx - meanVec v idx)))
    (x := c)
    (fun idx _ => by
      have hmul := (hcoord idx).fun_mul (hcoord idx)
      rwa [hval idx] at hmul)).const_mul (1 / 2 : ℝ)
  convert hsum using 1
  rw [Finset.mul_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun idx _ => by ring

private lemma thm5_b :
    ∀ {M C Q : ℕ}, 0 < M →
      ∀ (v : Fin M → Fin C → ℝ) (y : Fin Q → Fin C → ℝ),
        (∀ idx : Fin C, ∑ q : Fin Q, y q idx = (Q : ℝ) * meanVec v idx) →
        (∀ idx : Fin C, ∑ q : Fin Q, (meanVec v idx - y q idx) = 0) ∧
        (∀ k : Fin M,
          ∑ q : Fin Q, (1 / (M : ℝ)) *
            dot (fun idx => meanVec v idx - y q idx) (fun idx => v k idx - meanVec v idx) = 0) ∧
        (∀ s : Fin M → ℝ,
          ∑ q : Fin Q, routingLoss s v (y q) =
            ((Q : ℝ) / 2) * normSq (fun idx => routedOut s v idx - meanVec v idx) +
            (1 / 2 : ℝ) * ∑ q : Fin Q, normSq (fun idx => meanVec v idx - y q idx)) ∧
        (∀ (c : ℝ) (s : Fin M → ℝ),
          ∑ q : Fin Q, routingLoss (fun _ => c) v (y q) ≤ ∑ q : Fin Q, routingLoss s v (y q)) := by
  intro M C Q hM v y hbal
  have hMne : (M : ℝ) ≠ 0 := (Nat.cast_pos.mpr hM).ne'
  have hres : ∀ idx : Fin C, ∑ q : Fin Q, (meanVec v idx - y q idx) = 0 := by
    intro idx
    rw [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
      nsmul_eq_mul, hbal idx, sub_self]
  have hgrad0 : ∀ k : Fin M,
      ∑ q : Fin Q, (1 / (M : ℝ)) *
        dot (fun idx => meanVec v idx - y q idx) (fun idx => v k idx - meanVec v idx) = 0 := by
    intro k
    unfold dot
    calc
      ∑ q : Fin Q, (1 / (M : ℝ)) * ∑ idx : Fin C, (meanVec v idx - y q idx) * (v k idx - meanVec v idx)
          = (1 / (M : ℝ)) * ∑ q : Fin Q, ∑ idx : Fin C, (meanVec v idx - y q idx) * (v k idx - meanVec v idx) := by
              rw [← Finset.mul_sum]
      _ = (1 / (M : ℝ)) * ∑ idx : Fin C, ∑ q : Fin Q, (meanVec v idx - y q idx) * (v k idx - meanVec v idx) := by
            rw [Finset.sum_comm]
      _ = (1 / (M : ℝ)) * ∑ idx : Fin C, (∑ q : Fin Q, (meanVec v idx - y q idx)) * (v k idx - meanVec v idx) := by
            congr 1; refine Finset.sum_congr rfl fun idx _ => (Finset.sum_mul _ _ _).symm
      _ = 0 := by simp [hres]
  have hdecomp : ∀ s : Fin M → ℝ,
      ∑ q : Fin Q, routingLoss s v (y q) =
        ((Q : ℝ) / 2) * normSq (fun idx => routedOut s v idx - meanVec v idx) +
        (1 / 2 : ℝ) * ∑ q : Fin Q, normSq (fun idx => meanVec v idx - y q idx) := by
    intro s
    unfold routingLoss normSq dot
    rw [← Finset.mul_sum]
    have hsum_eq :
        ∑ q : Fin Q, ∑ idx : Fin C, (routedOut s v idx - y q idx) * (routedOut s v idx - y q idx) =
          (Q : ℝ) * ∑ idx : Fin C, (routedOut s v idx - meanVec v idx) * (routedOut s v idx - meanVec v idx) +
          ∑ q : Fin Q, ∑ idx : Fin C, (meanVec v idx - y q idx) * (meanVec v idx - y q idx) := by
      have hexp :
          ∑ q : Fin Q, ∑ idx : Fin C, (routedOut s v idx - y q idx) * (routedOut s v idx - y q idx) =
            (∑ _q : Fin Q, ∑ idx : Fin C, (routedOut s v idx - meanVec v idx) * (routedOut s v idx - meanVec v idx)) +
            (∑ q : Fin Q, ∑ idx : Fin C, 2 * (routedOut s v idx - meanVec v idx) * (meanVec v idx - y q idx)) +
            (∑ q : Fin Q, ∑ idx : Fin C, (meanVec v idx - y q idx) * (meanVec v idx - y q idx)) := by
        simp only [← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => by ring
      rw [hexp]
      have hfirst :
          ∑ _q : Fin Q, ∑ idx : Fin C, (routedOut s v idx - meanVec v idx) * (routedOut s v idx - meanVec v idx) =
            (Q : ℝ) * ∑ idx : Fin C, (routedOut s v idx - meanVec v idx) * (routedOut s v idx - meanVec v idx) := by
        simp [Finset.sum_const, nsmul_eq_mul]
      have hcross :
          ∑ q : Fin Q, ∑ idx : Fin C, 2 * (routedOut s v idx - meanVec v idx) * (meanVec v idx - y q idx) = 0 := by
        rw [Finset.sum_comm]
        refine Finset.sum_eq_zero fun idx _ => ?_
        rw [← Finset.mul_sum, hres idx, mul_zero]
      rw [hfirst, hcross, add_zero]
    rw [hsum_eq]
    ring
  refine ⟨hres, hgrad0, hdecomp, ?_⟩
  intro c s
  rw [hdecomp (fun _ => c), hdecomp s]
  have hunif : ∀ idx : Fin C, routedOut (fun _ => c) v idx = meanVec v idx := by
    intro idx
    unfold routedOut softmaxWeight meanVec
    have hexp_ne : Real.exp c ≠ 0 := (Real.exp_pos c).ne'
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    rw [← Finset.mul_sum]
    field_simp [hMne, hexp_ne]
  have hzero : normSq (fun idx => routedOut (fun _ => c) v idx - meanVec v idx) = 0 := by
    unfold normSq dot
    simp [hunif]
  have hnn : 0 ≤ ((Q : ℝ) / 2) * normSq (fun idx => routedOut s v idx - meanVec v idx) := by
    refine mul_nonneg (by positivity) ?_
    unfold normSq dot
    exact Finset.sum_nonneg fun idx _ => mul_self_nonneg _
  rw [hzero, mul_zero, zero_add]
  linarith

private lemma bilinearSaddleLoss_eq (u w : ℝ) :
    bilinearSaddleLoss u w =
      2 * (Real.exp (-(u * w)) / (Real.exp (u * w) + Real.exp (-(u * w)))) ^ 2 := by
  unfold bilinearSaddleLoss routingLoss normSq dot routedOut softmaxWeight basisVecC
  simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one]
  have h1 : (1 : ℝ) * 1 = 1 := by norm_num
  have h2 : (1 : ℝ) * -1 = -1 := by norm_num
  have h3 : (-1 : ℝ) * 1 = -1 := by norm_num
  have h4 : (-1 : ℝ) * -1 = 1 := by norm_num
  have hne : Real.exp (u * w) + Real.exp (-(u * w)) ≠ 0 := by positivity
  have hne' : Real.exp (-(u * w)) + Real.exp (u * w) ≠ 0 := by positivity
  simp only [h1, h2, h3, h4, mul_one, mul_neg, ↓reduceIte, Fin.isValue, Fin.reduceEq,
    mul_zero, add_zero, zero_add, sub_zero]
  field_simp [hne, hne']
  ring

private lemma thm5_bilinear_saddle :
    bilinearSaddleLoss 0 0 = 1 / 2 ∧
    (∀ u : ℝ, bilinearSaddleLoss u 0 = 1 / 2) ∧
    (∀ w : ℝ, bilinearSaddleLoss 0 w = 1 / 2) ∧
    HasDerivAt (fun u => bilinearSaddleLoss u 0) 0 0 ∧
    HasDerivAt (fun w => bilinearSaddleLoss 0 w) 0 0 ∧
    (∀ t : ℝ, t ≠ 0 →
      bilinearSaddleLoss t t < bilinearSaddleLoss 0 0 ∧
      bilinearSaddleLoss 0 0 < bilinearSaddleLoss t (-t)) := by
  have hu0 : ∀ u : ℝ, bilinearSaddleLoss u 0 = 1 / 2 := by
    intro u; rw [bilinearSaddleLoss_eq]; norm_num
  have h0w : ∀ w : ℝ, bilinearSaddleLoss 0 w = 1 / 2 := by
    intro w; rw [bilinearSaddleLoss_eq]; norm_num
  have h00 : bilinearSaddleLoss 0 0 = 1 / 2 := hu0 0
  refine ⟨h00, hu0, h0w, ?_, ?_, ?_⟩
  · have hfn : (fun u => bilinearSaddleLoss u 0) = fun _ => (1 / 2 : ℝ) := funext hu0
    rw [hfn]; exact hasDerivAt_const 0 (1 / 2 : ℝ)
  · have hfn : (fun w => bilinearSaddleLoss 0 w) = fun _ => (1 / 2 : ℝ) := funext h0w
    rw [hfn]; exact hasDerivAt_const 0 (1 / 2 : ℝ)
  · intro t ht
    have ht2 : 0 < t * t := mul_self_pos.mpr ht
    have hexp_lt : Real.exp (-(t * t)) < Real.exp (t * t) := Real.exp_lt_exp.mpr (by linarith)
    have hden_pos : 0 < Real.exp (t * t) + Real.exp (-(t * t)) := by positivity
    constructor
    · rw [h00, bilinearSaddleLoss_eq]
      set r := Real.exp (-(t * t)) / (Real.exp (t * t) + Real.exp (-(t * t)))
      have hr_pos : 0 < r := div_pos (Real.exp_pos _) hden_pos
      have hr_lt : r < 1 / 2 := by
        rw [div_lt_div_iff₀ hden_pos (by norm_num)]
        linarith
      nlinarith
    · rw [h00, bilinearSaddleLoss_eq]
      have hneg_mul : t * -t = -(t * t) := by ring
      rw [hneg_mul, neg_neg]
      set r' := Real.exp (t * t) / (Real.exp (-(t * t)) + Real.exp (t * t))
      have hden'_pos : 0 < Real.exp (-(t * t)) + Real.exp (t * t) := by positivity
      have hr'_gt : 1 / 2 < r' := by
        rw [div_lt_div_iff₀ (by norm_num) hden'_pos]
        linarith
      nlinarith

private lemma thm5_c :
    ∀ {M C : ℕ} (_hM : 0 < M) (lbl : Fin M → Fin C) (cStar : Fin C),
      let v : Fin M → Fin C → ℝ := fun b => basisVecC C (lbl b)
      let y : Fin C → ℝ := basisVecC C cStar
      (∀ b : Fin M, lbl b = cStar →
        (1 / (M : ℝ)) * dot (fun idx => meanVec v idx - y idx) (fun idx => v b idx - meanVec v idx) =
          -(1 / (M : ℝ)) * normSq (fun idx => y idx - meanVec v idx) ∧
        (1 / (M : ℝ)) * dot (fun idx => meanVec v idx - y idx) (fun idx => v b idx - meanVec v idx) ≤ 0 ∧
        ((∃ b' : Fin M, lbl b' ≠ cStar) →
          (1 / (M : ℝ)) * dot (fun idx => meanVec v idx - y idx) (fun idx => v b idx - meanVec v idx) < 0)) ∧
      (Function.Injective lbl → 2 ≤ M → ∀ bStar : Fin M, lbl bStar = cStar →
        (1 / (M : ℝ)) * dot (fun idx => meanVec v idx - y idx) (fun idx => v bStar idx - meanVec v idx) =
          -((M : ℝ) - 1) / (M : ℝ) ^ 2 ∧
        (1 / (M : ℝ)) * dot (fun idx => meanVec v idx - y idx) (fun idx => v bStar idx - meanVec v idx) < 0 ∧
        (∀ b : Fin M, b ≠ bStar →
          (1 / (M : ℝ)) * dot (fun idx => meanVec v idx - y idx) (fun idx => v b idx - meanVec v idx) =
            1 / (M : ℝ) ^ 2 ∧
          0 < (1 / (M : ℝ)) * dot (fun idx => meanVec v idx - y idx) (fun idx => v b idx - meanVec v idx))) := by
  intro M C hM lbl cStar
  dsimp only
  set v : Fin M → Fin C → ℝ := fun b => basisVecC C (lbl b)
  set y : Fin C → ℝ := basisVecC C cStar
  have hMpos : (0 : ℝ) < (M : ℝ) := Nat.cast_pos.mpr hM
  have hMne : (M : ℝ) ≠ 0 := hMpos.ne'
  constructor
  · intro b hb
    have heq :
        (1 / (M : ℝ)) * dot (fun idx => meanVec v idx - y idx) (fun idx => v b idx - meanVec v idx) =
          -(1 / (M : ℝ)) * normSq (fun idx => y idx - meanVec v idx) := by
      have hvb : v b = y := by simp [v, y, hb]
      rw [hvb]
      unfold normSq dot
      have hneg :
          ∑ idx : Fin C, (meanVec v idx - y idx) * (y idx - meanVec v idx) =
            -(∑ idx : Fin C, (y idx - meanVec v idx) * (y idx - meanVec v idx)) := by
        rw [← Finset.sum_neg_distrib]
        refine Finset.sum_congr rfl fun idx _ => by ring
      rw [hneg]; ring
    have hnn : 0 ≤ normSq (fun idx => y idx - meanVec v idx) := by
      unfold normSq dot
      exact Finset.sum_nonneg fun idx _ => mul_self_nonneg _
    refine ⟨heq, ?_, ?_⟩
    · rw [heq]
      have h1 : 0 ≤ (1 / (M : ℝ)) * normSq (fun idx => y idx - meanVec v idx) :=
        mul_nonneg (div_nonneg zero_le_one hMpos.le) hnn
      linarith
    · rintro ⟨b', hb'⟩
      rw [heq]
      have hmv_pos : 0 < meanVec v (lbl b') := by
        unfold meanVec
        refine div_pos ?_ hMpos
        have hle : v b' (lbl b') ≤ ∑ b₀ : Fin M, v b₀ (lbl b') :=
          Finset.single_le_sum (f := fun b₀ => v b₀ (lbl b')) (fun b₀ _ => by
            unfold v basisVecC; split_ifs <;> norm_num) (Finset.mem_univ b')
        have h1 : v b' (lbl b') = 1 := by simp [v, basisVecC]
        linarith
      have hy0 : y (lbl b') = 0 := by simp [y, basisVecC, hb']
      have hns_pos : 0 < normSq (fun idx => y idx - meanVec v idx) := by
        unfold normSq dot
        have hle :
            (y (lbl b') - meanVec v (lbl b')) * (y (lbl b') - meanVec v (lbl b')) ≤
              ∑ idx : Fin C, (y idx - meanVec v idx) * (y idx - meanVec v idx) :=
          Finset.single_le_sum (f := fun idx => (y idx - meanVec v idx) * (y idx - meanVec v idx))
            (fun idx _ => mul_self_nonneg _) (Finset.mem_univ (lbl b'))
        have hsq : 0 < (y (lbl b') - meanVec v (lbl b')) * (y (lbl b') - meanVec v (lbl b')) := by
          rw [hy0, zero_sub]; nlinarith
        linarith
      have h1 : 0 < (1 / (M : ℝ)) * normSq (fun idx => y idx - meanVec v idx) :=
        mul_pos (div_pos zero_lt_one hMpos) hns_pos
      linarith
  · intro hinj hM2 bStar hbStar
    have hmv : ∀ idx : Fin C,
        meanVec v idx = if (∃ b : Fin M, lbl b = idx) then 1 / (M : ℝ) else 0 := by
      intro idx
      unfold meanVec
      by_cases hex : ∃ b : Fin M, lbl b = idx
      · rcases hex with ⟨b₀, hb₀⟩
        have hex' : ∃ b : Fin M, lbl b = idx := ⟨b₀, hb₀⟩
        simp only [hex', ↓reduceIte]
        have hsum : ∑ b : Fin M, v b idx = 1 := by
          have hpt : ∀ b : Fin M, v b idx = if b = b₀ then (1 : ℝ) else 0 := by
            intro b
            by_cases hbb : b = b₀
            · subst hbb; simp [v, basisVecC, hb₀]
            · have hne : idx ≠ lbl b := fun h => hbb (hinj (h.symm.trans hb₀.symm))
              simp [v, basisVecC, hbb, hne]
          simp [hpt]
        rw [hsum]
      · simp only [hex, ↓reduceIte]
        have hsum : ∑ b : Fin M, v b idx = 0 := by
          refine Finset.sum_eq_zero fun b _ => ?_
          have hne : idx ≠ lbl b := fun h => hex ⟨b, h.symm⟩
          simp [v, basisVecC, hne]
        rw [hsum, zero_div]
    have hmv_sq : ∑ idx : Fin C, meanVec v idx * meanVec v idx = 1 / (M : ℝ) := by
      have himg :
          ∑ idx : Fin C, meanVec v idx * meanVec v idx =
            ∑ b : Fin M, (1 / (M : ℝ)) * (1 / (M : ℝ)) := by
        have h1 : ∀ idx : Fin C,
            meanVec v idx * meanVec v idx =
              if idx ∈ Finset.univ.image lbl then (1 / (M : ℝ)) * (1 / (M : ℝ)) else 0 := by
          intro idx
          rw [hmv idx]
          by_cases hex : ∃ b : Fin M, lbl b = idx
          · have hmem : idx ∈ Finset.univ.image lbl := by
              rcases hex with ⟨b, hb⟩; exact Finset.mem_image.mpr ⟨b, Finset.mem_univ b, hb⟩
            simp [hex, hmem]
          · have hmem : idx ∉ Finset.univ.image lbl := by
              intro hm; rcases Finset.mem_image.mp hm with ⟨b, _, hb⟩; exact hex ⟨b, hb⟩
            simp [hex, hmem]
        simp only [h1, Finset.sum_ite_mem, Finset.univ_inter]
        rw [Finset.sum_image (fun a _ b _ h => hinj h)]
      rw [himg, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
      field_simp [hMne]
    have hmv_at : ∀ b : Fin M, meanVec v (lbl b) = 1 / (M : ℝ) := by
      intro b
      rw [hmv (lbl b)]
      have hex : ∃ b' : Fin M, lbl b' = lbl b := ⟨b, rfl⟩
      simp [hex]
    have hdot_eval : ∀ b : Fin M,
        dot (fun idx => meanVec v idx - y idx) (fun idx => v b idx - meanVec v idx) =
          (if b = bStar then -(1 - 1 / (M : ℝ)) else 1 / (M : ℝ)) := by
      intro b
      unfold dot
      have hexp :
          ∑ idx : Fin C, (meanVec v idx - y idx) * (v b idx - meanVec v idx) =
            (∑ idx : Fin C, meanVec v idx * v b idx) -
            (∑ idx : Fin C, meanVec v idx * meanVec v idx) -
            (∑ idx : Fin C, y idx * v b idx) +
            (∑ idx : Fin C, y idx * meanVec v idx) := by
        simp only [← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl fun idx _ => by ring
      rw [hexp, hmv_sq]
      have ht1 : ∑ idx : Fin C, meanVec v idx * v b idx = 1 / (M : ℝ) := by
        have : ∀ idx : Fin C, meanVec v idx * v b idx = if idx = lbl b then meanVec v idx else 0 := by
          intro idx; simp [v, basisVecC]
        simp [this, hmv_at b]
      have ht4 : ∑ idx : Fin C, y idx * meanVec v idx = 1 / (M : ℝ) := by
        have : ∀ idx : Fin C, y idx * meanVec v idx = if idx = cStar then meanVec v idx else 0 := by
          intro idx; simp [y, basisVecC]
        simp [this, ← hbStar, hmv_at bStar]
      have ht3 : ∑ idx : Fin C, y idx * v b idx = if b = bStar then 1 else 0 := by
        have hpt : ∀ idx : Fin C, y idx * v b idx = if idx = cStar then v b idx else 0 := by
          intro idx; simp [y, basisVecC]
        rw [Finset.sum_congr rfl fun idx _ => hpt idx, Finset.sum_ite_eq', if_pos (Finset.mem_univ cStar)]
        by_cases hbb : b = bStar
        · subst hbb; simp [v, basisVecC, hbStar]
        · have hne : cStar ≠ lbl b := fun h => hbb (hinj (h.symm.trans hbStar.symm))
          simp [v, basisVecC, hbb, hne]
      rw [ht1, ht4, ht3]
      by_cases hbb : b = bStar
      · simp [hbb]; ring
      · simp [hbb]
    have hMgt1 : (1 : ℝ) < (M : ℝ) := by exact_mod_cast (show 1 < M by omega)
    refine ⟨?_, ?_, ?_⟩
    · rw [hdot_eval bStar]; simp; field_simp [hMne]
    · rw [hdot_eval bStar]; simp
      have h1 : 0 < 1 - 1 / (M : ℝ) := by
        have : 1 / (M : ℝ) < 1 := (div_lt_one hMpos).mpr hMgt1
        linarith
      have h2 : 0 < 1 / (M : ℝ) := div_pos zero_lt_one hMpos
      simp only [one_div] at h1 h2
      nlinarith
    · intro b hne
      rw [hdot_eval b]; simp [hne]
      refine ⟨by ring, by positivity⟩

private lemma thm5_d :
    (let lbl : Fin 4 → Fin 2 := fun b => if b.val < 2 then 0 else 1
     let v : Fin 4 → Fin 2 → ℝ := fun b => basisVecC 2 (lbl b)
     let y : Fin 2 → ℝ := basisVecC 2 0
     (1 / (4 : ℝ)) * dot (fun idx => meanVec v idx - y idx) (fun idx => v 0 idx - meanVec v idx) = -(1 / 8 : ℝ) ∧
     (1 / (4 : ℝ)) * dot (fun idx => meanVec v idx - y idx) (fun idx => v 1 idx - meanVec v idx) = -(1 / 8 : ℝ)) ∧
    (let v : Fin 3 → Fin 3 → ℝ := fun b => basisVecC 3 b
     let y : Fin 3 → ℝ := basisVecC 3 0
     (1 / (3 : ℝ)) * dot (fun idx => meanVec v idx - y idx) (fun idx => v 0 idx - meanVec v idx) = -(2 / 9 : ℝ) ∧
     (1 / (3 : ℝ)) * dot (fun idx => meanVec v idx - y idx) (fun idx => v 1 idx - meanVec v idx) = 1 / 9 ∧
     (1 / (3 : ℝ)) * dot (fun idx => meanVec v idx - y idx) (fun idx => v 2 idx - meanVec v idx) = 1 / 9) := by
  constructor
  · dsimp only
    set lbl : Fin 4 → Fin 2 := fun b => if b.val < 2 then 0 else 1
    set v : Fin 4 → Fin 2 → ℝ := fun b => basisVecC 2 (lbl b)
    have hmv0 : meanVec v 0 = 1 / 2 := by
      unfold meanVec
      rw [Fin.sum_univ_four]
      simp [v, lbl, basisVecC]
      norm_num
    have hmv1 : meanVec v 1 = 1 / 2 := by
      unfold meanVec
      rw [Fin.sum_univ_four]
      simp [v, lbl, basisVecC]
      norm_num
    constructor <;> (
      unfold dot
      rw [Fin.sum_univ_two]
      dsimp only
      rw [hmv0, hmv1]
      simp [basisVecC]
      norm_num)
  · dsimp only
    have hc := (thm5_c (show 0 < 3 by decide) (id : Fin 3 → Fin 3) 0).2
      Function.injective_id (by decide) 0 rfl
    refine ⟨?_, ?_, ?_⟩
    · exact hc.1.trans (by norm_num)
    · exact (hc.2.2 1 (by decide)).1.trans (by norm_num)
    · exact (hc.2.2 2 (by decide)).1.trans (by norm_num)

/-- **THEOREM 5 (`root := .mathematics`):**
Content-Addressed Softmax Routing: Stationarity, Bilinear Saddle & Collision-Dilution Law:
1. **(5a) Exact uniform-routing logit derivative (`0 < M`):** at `s ≡ c`,
   `HasDerivAt (fun t => routingLoss (update (fun _ => c) k t) v y) ((1/M) * dot (meanVec v - y) (v k - meanVec v)) c`.
2. **(5b) Query-independent balanced-batch stationarity & global minimum (`0 < M`):** whenever
   `∑ q, y q = (Q : ℝ) • meanVec v`, the batch residual and uniform logit gradient vanish identically,
   the batch loss satisfies the exact bias-variance split
   `∑ q, routingLoss s v (y q) = (Q / 2) * normSq (routedOut s v - meanVec v) + (1 / 2) * ∑ q, normSq (meanVec v - y q)`,
   and uniform routing `s ≡ c` is a **global minimum** of the query-independent batch loss.
3. **(5b') Concrete query-dependent bilinear routing saddle (`bilinearSaddleLoss`):** on 2-block,
   2-query bilinear routing `s_q(u, w)_b = u * w * (feat q * feat b)`, both first partials vanish
   identically at `(0, 0)` while every `t ≠ 0` satisfies strict opposite curvature
   `bilinearSaddleLoss t t < bilinearSaddleLoss 0 0 < bilinearSaddleLoss t (-t)`.
4. **(5c)/(5d) Collision dilution vs. unique-identity separation & concrete witnesses:** for
   `v b = basisVecC C (lbl b)`, `y = basisVecC C cStar` (`0 < M`), every colliding block `lbl b = cStar`
   receives the identical nonpositive gradient `-(1 / M) * normSq (y - meanVec v) ≤ 0` (strictly `< 0`
   whenever `∃ b', lbl b' ≠ cStar`), whereas injective `lbl` (`2 ≤ M`, requiring `M ≤ C`) gives
   `-(M - 1) / M^2 < 0` on `bStar` and `+1 / M^2 > 0` on every wrong block `b ≠ bStar`; concretely
   witnessed at `(M = 4, C = 2)` (`-1/8 < 0`) and `(M = 3, C = 3)` (`-2/9 < 0` vs `+1/9 > 0`). -/
theorem balanced_routing_stationarity_bilinear_saddle_and_collision_dilution :
    -- (5a) Exact uniform-routing logit derivative
    (∀ {M C : ℕ} (_hM : 0 < M) (c : ℝ) (k : Fin M)
        (v : Fin M → Fin C → ℝ) (y : Fin C → ℝ),
        HasDerivAt (fun t => routingLoss (Function.update (fun _ : Fin M => c) k t) v y)
          ((1 / (M : ℝ)) * dot (fun idx => meanVec v idx - y idx)
            (fun idx => v k idx - meanVec v idx)) c) ∧
    -- (5b) Query-independent balanced-batch stationarity & exact global minimum
    (∀ {M C Q : ℕ}, 0 < M →
        ∀ (v : Fin M → Fin C → ℝ) (y : Fin Q → Fin C → ℝ),
          (∀ idx : Fin C, ∑ q : Fin Q, y q idx = (Q : ℝ) * meanVec v idx) →
          (∀ idx : Fin C, ∑ q : Fin Q, (meanVec v idx - y q idx) = 0) ∧
          (∀ k : Fin M,
            ∑ q : Fin Q, (1 / (M : ℝ)) *
              dot (fun idx => meanVec v idx - y q idx) (fun idx => v k idx - meanVec v idx) = 0) ∧
          (∀ s : Fin M → ℝ,
            ∑ q : Fin Q, routingLoss s v (y q) =
              ((Q : ℝ) / 2) * normSq (fun idx => routedOut s v idx - meanVec v idx) +
              (1 / 2 : ℝ) * ∑ q : Fin Q, normSq (fun idx => meanVec v idx - y q idx)) ∧
          (∀ (c : ℝ) (s : Fin M → ℝ),
            ∑ q : Fin Q, routingLoss (fun _ => c) v (y q) ≤ ∑ q : Fin Q, routingLoss s v (y q))) ∧
    -- (5b') Concrete query-dependent bilinear routing strict saddle
    (bilinearSaddleLoss 0 0 = 1 / 2 ∧
      (∀ u : ℝ, bilinearSaddleLoss u 0 = 1 / 2) ∧
      (∀ w : ℝ, bilinearSaddleLoss 0 w = 1 / 2) ∧
      HasDerivAt (fun u => bilinearSaddleLoss u 0) 0 0 ∧
      HasDerivAt (fun w => bilinearSaddleLoss 0 w) 0 0 ∧
      (∀ t : ℝ, t ≠ 0 →
        bilinearSaddleLoss t t < bilinearSaddleLoss 0 0 ∧
        bilinearSaddleLoss 0 0 < bilinearSaddleLoss t (-t))) ∧
    -- (5c) Collision twin indistinguishability & unique-identity strict sign separation
    (∀ {M C : ℕ} (_hM : 0 < M) (lbl : Fin M → Fin C) (cStar : Fin C),
        let v : Fin M → Fin C → ℝ := fun b => basisVecC C (lbl b)
        let y : Fin C → ℝ := basisVecC C cStar
        (∀ b : Fin M, lbl b = cStar →
          (1 / (M : ℝ)) * dot (fun idx => meanVec v idx - y idx) (fun idx => v b idx - meanVec v idx) =
            -(1 / (M : ℝ)) * normSq (fun idx => y idx - meanVec v idx) ∧
          (1 / (M : ℝ)) * dot (fun idx => meanVec v idx - y idx) (fun idx => v b idx - meanVec v idx) ≤ 0 ∧
          ((∃ b' : Fin M, lbl b' ≠ cStar) →
            (1 / (M : ℝ)) * dot (fun idx => meanVec v idx - y idx) (fun idx => v b idx - meanVec v idx) < 0)) ∧
        (Function.Injective lbl → 2 ≤ M → ∀ bStar : Fin M, lbl bStar = cStar →
          (1 / (M : ℝ)) * dot (fun idx => meanVec v idx - y idx) (fun idx => v bStar idx - meanVec v idx) =
            -((M : ℝ) - 1) / (M : ℝ) ^ 2 ∧
          (1 / (M : ℝ)) * dot (fun idx => meanVec v idx - y idx) (fun idx => v bStar idx - meanVec v idx) < 0 ∧
          (∀ b : Fin M, b ≠ bStar →
            (1 / (M : ℝ)) * dot (fun idx => meanVec v idx - y idx) (fun idx => v b idx - meanVec v idx) =
              1 / (M : ℝ) ^ 2 ∧
            0 < (1 / (M : ℝ)) * dot (fun idx => meanVec v idx - y idx) (fun idx => v b idx - meanVec v idx)))) ∧
    -- (5d) Concrete non-vacuity witnesses (colliding twins M=4,C=2 and injective M=3,C=3)
    ((let lbl : Fin 4 → Fin 2 := fun b => if b.val < 2 then 0 else 1
      let v : Fin 4 → Fin 2 → ℝ := fun b => basisVecC 2 (lbl b)
      let y : Fin 2 → ℝ := basisVecC 2 0
      (1 / (4 : ℝ)) * dot (fun idx => meanVec v idx - y idx) (fun idx => v 0 idx - meanVec v idx) = -(1 / 8 : ℝ) ∧
      (1 / (4 : ℝ)) * dot (fun idx => meanVec v idx - y idx) (fun idx => v 1 idx - meanVec v idx) = -(1 / 8 : ℝ)) ∧
     (let v : Fin 3 → Fin 3 → ℝ := fun b => basisVecC 3 b
      let y : Fin 3 → ℝ := basisVecC 3 0
      (1 / (3 : ℝ)) * dot (fun idx => meanVec v idx - y idx) (fun idx => v 0 idx - meanVec v idx) = -(2 / 9 : ℝ) ∧
      (1 / (3 : ℝ)) * dot (fun idx => meanVec v idx - y idx) (fun idx => v 1 idx - meanVec v idx) = 1 / 9 ∧
      (1 / (3 : ℝ)) * dot (fun idx => meanVec v idx - y idx) (fun idx => v 2 idx - meanVec v idx) = 1 / 9)) :=
  ⟨thm5_a, thm5_b, thm5_bilinear_saddle, thm5_c, thm5_d⟩

/-! ## Theorem 6: Unified Space ⊕ Gauge Density-Matrix Coherence Capital, Conditional Intelligence Flux Bridge & Joint Jacobi-Noether Boundary -/

private lemma trace_directSumDensity {N M : ℕ} (lam : ℝ)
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
      refine Finset.sum_congr rfl fun x _ => ?_
      simp [directSumDensity, normalizedGram]
    rw [h1, ← Finset.mul_sum, ← Finset.mul_sum]; rfl
  · have h2 : ∑ y : Fin M, directSumDensity lam G_S G_G (Fin.natAdd N y) (Fin.natAdd N y) =
        ∑ y : Fin M, lam * ((1 / Matrix.trace G_G) * G_G y y) := by
      refine Finset.sum_congr rfl fun y _ => ?_
      have hy : ¬ (N + y.val < N) := by omega
      simp [directSumDensity, normalizedGram, hy]
    rw [h2, ← Finset.mul_sum, ← Finset.mul_sum]; rfl

private lemma frobSq_directSumDensity {N M : ℕ} (lam : ℝ)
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
    have hright : ∑ y : Fin M, (directSumDensity lam G_S G_G (Fin.castAdd M x) (Fin.natAdd N y)) ^ 2 = 0 := by
      refine Finset.sum_eq_zero fun y _ => by simp [directSumDensity]
    rw [hright, add_zero, Finset.mul_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun x' _ => ?_
    simp [directSumDensity, normalizedGram]
    ring
  · rw [Finset.mul_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun y _ => ?_
    rw [Fin.sum_univ_add]
    have hleft : ∑ x : Fin N, (directSumDensity lam G_S G_G (Fin.natAdd N y) (Fin.castAdd M x)) ^ 2 = 0 := by
      refine Finset.sum_eq_zero fun x _ => by simp [directSumDensity]
    rw [hleft, zero_add, Finset.mul_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun y' _ => ?_
    have hy : ¬ (N + y.val < N) := by omega
    have hy' : ¬ (N + y'.val < N) := by omega
    simp [directSumDensity, normalizedGram, hy, hy']
    ring

private lemma frobInner_commutator_skew {D : ℕ} {A : Matrix (Fin D) (Fin D) ℝ} (hA : Aᵀ = -A)
    (X Y : Matrix (Fin D) (Fin D) ℝ) :
    frobInner (A * X - X * A) Y + frobInner X (A * Y - Y * A) = 0 := by
  have hAij : ∀ i j : Fin D, A j i = -A i j := fun i j => by
    have h := congr_fun (congr_fun hA i) j
    simpa [Matrix.transpose_apply] using h
  have hL : frobInner (A * X) Y = -frobInner X (A * Y) := by
    unfold frobInner
    simp only [Matrix.mul_apply]
    calc
      ∑ i : Fin D, ∑ j : Fin D, (∑ k : Fin D, A i k * X k j) * Y i j
          = ∑ i : Fin D, ∑ j : Fin D, ∑ k : Fin D, A i k * X k j * Y i j := by
              refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
              rw [Finset.sum_mul]
      _ = ∑ i : Fin D, ∑ k : Fin D, ∑ j : Fin D, A i k * X k j * Y i j := by
            refine Finset.sum_congr rfl fun i _ => Finset.sum_comm
      _ = ∑ k : Fin D, ∑ i : Fin D, ∑ j : Fin D, A i k * X k j * Y i j := Finset.sum_comm
      _ = ∑ k : Fin D, ∑ j : Fin D, ∑ i : Fin D, -(X k j * (A k i * Y i j)) := by
            refine Finset.sum_congr rfl fun k _ => ?_
            rw [Finset.sum_comm]
            refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => ?_
            rw [hAij k i]; ring
      _ = -(∑ k : Fin D, ∑ j : Fin D, X k j * ∑ i : Fin D, A k i * Y i j) := by
            simp only [Finset.sum_neg_distrib, ← Finset.mul_sum]
  have hR : frobInner (X * A) Y = -frobInner X (Y * A) := by
    unfold frobInner
    simp only [Matrix.mul_apply]
    calc
      ∑ i : Fin D, ∑ j : Fin D, (∑ k : Fin D, X i k * A k j) * Y i j
          = ∑ i : Fin D, ∑ j : Fin D, ∑ k : Fin D, X i k * A k j * Y i j := by
              refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
              rw [Finset.sum_mul]
      _ = ∑ i : Fin D, ∑ k : Fin D, ∑ j : Fin D, -(X i k * (Y i j * A j k)) := by
            refine Finset.sum_congr rfl fun i _ => ?_
            rw [Finset.sum_comm]
            refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun j _ => ?_
            rw [hAij j k]; ring
      _ = -(∑ i : Fin D, ∑ k : Fin D, X i k * ∑ j : Fin D, Y i j * A j k) := by
            simp only [Finset.sum_neg_distrib, ← Finset.mul_sum]
  have hsub1 : frobInner (A * X - X * A) Y = frobInner (A * X) Y - frobInner (X * A) Y := by
    unfold frobInner
    simp only [Matrix.sub_apply, sub_mul, Finset.sum_sub_distrib]
  have hsub2 : frobInner X (A * Y - Y * A) = frobInner X (A * Y) - frobInner X (Y * A) := by
    unfold frobInner
    simp only [Matrix.sub_apply, mul_sub, Finset.sum_sub_distrib]
  rw [hsub1, hsub2, hL, hR]
  ring

private lemma thm6_a :
    (∀ {N M D : ℕ} (p : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
        (z : Fin N → Fin D → ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ),
        Matrix.trace (gramMatrix z) ≠ 0 →
        ZeroNNFrontier.frobSq (gramMatrix z) ≠ 0 →
        participationRatio (directSumDensity 0 (gramMatrix z) (gaugeGram Ω)) =
          participationRatio (gramMatrix z) ∧
        unifiedCoherenceCapital p 0 K z Ω = normalizedSpatialCapital p K z) ∧
    (∀ {N M D : ℕ} (p : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
        (z : Fin N → Fin D → ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ),
        Matrix.trace (gaugeGram Ω) ≠ 0 →
        ZeroNNFrontier.frobSq (gaugeGram Ω) ≠ 0 →
        participationRatio (directSumDensity 1 (gramMatrix z) (gaugeGram Ω)) =
          participationRatio (gaugeGram Ω) ∧
        unifiedCoherenceCapital p 1 K z Ω = normalizedGaugeCapital p Ω) ∧
    (∀ {N : ℕ} (p : ℝ) (K : Coupling (Fin N)) (q : Fin N → ℍ)
        (hq : ∀ i, Quaternion.normSq (q i) = 1)
        (hr₁ : ∀ _ _ : Fin N, Quaternion.normSq (1 : ℍ) = 1),
        0 < N →
        normalizedSpatialCapital p (Matrix.of fun i j => Kr K i j) (fun i => quatCoords (q i)) =
          (1 / (N : ℝ)) * su2TwistedCoherenceCapital p K (fun _ _ => 1) hr₁ q hq ∧
        normalizedSpatialCapital p (Matrix.of fun i j => Kr K i j) (fun i => quatCoords (q i)) =
          (1 / (N : ℝ)) * capital (-(1 / 2 : ℝ) * SpineSU2.su2Energy K (su2UnitStateOfQuat q hq))
            ((participationRatio (gramMatrix (fun i => quatCoords (q i)))) ^ p)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro N M D p K z Ω htr hf
    have hpr : participationRatio (directSumDensity 0 (gramMatrix z) (gaugeGram Ω)) =
        participationRatio (gramMatrix z) := by
      unfold participationRatio
      rw [trace_directSumDensity, frobSq_directSumDensity]
      simp only [sub_zero, zero_mul, add_zero, one_mul, one_pow, zero_pow (by decide : 2 ≠ 0)]
      field_simp [htr, hf]
    refine ⟨hpr, ?_⟩
    unfold unifiedCoherenceCapital normalizedSpatialCapital unifiedInteraction
    rw [hpr]
    simp
  · intro N M D p K z Ω htr hf
    have hpr : participationRatio (directSumDensity 1 (gramMatrix z) (gaugeGram Ω)) =
        participationRatio (gaugeGram Ω) := by
      unfold participationRatio
      rw [trace_directSumDensity, frobSq_directSumDensity]
      simp only [sub_self, zero_mul, zero_add, one_mul, one_pow, zero_pow (by decide : 2 ≠ 0)]
      field_simp [htr, hf]
    refine ⟨hpr, ?_⟩
    unfold unifiedCoherenceCapital normalizedGaugeCapital unifiedInteraction
    rw [hpr]
    simp [normalizedGaugeCurv]
  · intro N p K q hq hr₁ _hN
    have htr : Matrix.trace (gramMatrix (fun i => quatCoords (q i))) = (N : ℝ) := by
      simp only [Matrix.trace, Matrix.diag_apply, gramMatrix, Matrix.of_apply,
        quatCoords_dot_eq_inner, ← quat_normSq_eq_inner_self, hq]
      simp
    have hbr := (thm1_b p K (fun _ _ => 1) hr₁ q hq).2.2 hr₁
    refine ⟨?_, ?_⟩
    · unfold normalizedSpatialCapital normalizedSpatialAlignment su2TwistedCoherenceCapital capital
      rw [htr, ← hbr.2.1]
      ring
    · unfold normalizedSpatialCapital normalizedSpatialAlignment capital
      rw [htr, ← hbr.2.1, hbr.1]
      ring

private lemma thm6_b :
    (∀ {N M D : ℕ} (p lam γ : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
        (Q : Matrix (Fin D) (Fin D) ℝ), IsOrthogonal Q →
        ∀ (z : Fin N → Fin D → ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ),
          let z' : Fin N → Fin D → ℝ := fun i => Q *ᵥ z i
          let Ω' : Fin M → Matrix (Fin D) (Fin D) ℝ := fun a => Q * Ω a * Qᵀ
          directSumDensity lam (gramMatrix z') (gaugeGram Ω') =
            directSumDensity lam (gramMatrix z) (gaugeGram Ω) ∧
          unifiedInteraction lam K z' Ω' = unifiedInteraction lam K z Ω ∧
          unifiedCoherenceCapital p lam K z' Ω' = unifiedCoherenceCapital p lam K z Ω ∧
          coupledSectorSumCapital p γ K z' Ω' = coupledSectorSumCapital p γ K z Ω) ∧
    (∀ {N M D : ℕ} (p lam γ c₁ c₂ : ℝ), 0 < c₁ → 0 < c₂ →
        ∀ (K : Matrix (Fin N) (Fin N) ℝ)
          (z : Fin N → Fin D → ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ),
          let z' : Fin N → Fin D → ℝ := fun i k => c₁ * z i k
          let Ω' : Fin M → Matrix (Fin D) (Fin D) ℝ := fun a => c₂ • Ω a
          directSumDensity lam (gramMatrix z') (gaugeGram Ω') =
            directSumDensity lam (gramMatrix z) (gaugeGram Ω) ∧
          unifiedInteraction lam K z' Ω' = unifiedInteraction lam K z Ω ∧
          unifiedCoherenceCapital p lam K z' Ω' = unifiedCoherenceCapital p lam K z Ω ∧
          coupledSectorSumCapital p γ K z' Ω' = coupledSectorSumCapital p γ K z Ω) := by
  constructor
  · intro N M D p lam γ K Q hQ z Ω
    dsimp only
    have hGz : gramMatrix (fun i => Q *ᵥ z i) = gramMatrix z := (thm1_a p K Q hQ z).1
    have hGΩ : gaugeGram (fun a => Q * Ω a * Qᵀ) = gaugeGram Ω := by
      ext a b; simp only [gaugeGram, Matrix.of_apply, frobInner_conj_ortho hQ]
    have hFΩ : gaugeCurvature (fun a => Q * Ω a * Qᵀ) = gaugeCurvature Ω := by
      unfold gaugeCurvature; congr 1
      refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
      rw [commutator_conj_ortho hQ, frobSq_conj_ortho hQ]
    have hD : directSumDensity lam (gramMatrix (fun i => Q *ᵥ z i)) (gaugeGram (fun a => Q * Ω a * Qᵀ)) =
        directSumDensity lam (gramMatrix z) (gaugeGram Ω) := by rw [hGz, hGΩ]
    have hI : unifiedInteraction lam K (fun i => Q *ᵥ z i) (fun a => Q * Ω a * Qᵀ) =
        unifiedInteraction lam K z Ω := by
      unfold unifiedInteraction normalizedSpatialAlignment normalizedGaugeCurv alignmentObservable
      rw [hGz, hGΩ, hFΩ]
    refine ⟨hD, hI, ?_, ?_⟩
    · unfold unifiedCoherenceCapital; rw [hD, hI]
    · unfold coupledSectorSumCapital normalizedSpatialCapital normalizedSpatialAlignment
        normalizedGaugeCapital alignmentObservable
      rw [hGz, hGΩ, hFΩ]
  · intro N M D p lam γ c₁ c₂ hc₁ hc₂ K z Ω
    dsimp only
    have hc1ne : c₁ ≠ 0 := hc₁.ne'
    have hc2ne : c₂ ≠ 0 := hc₂.ne'
    have hGz : gramMatrix (fun i k => c₁ * z i k) = (c₁ ^ 2) • gramMatrix z := by
      ext i j
      simp only [gramMatrix, Matrix.of_apply, Matrix.smul_apply, smul_eq_mul, dot]
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun k _ => by ring
    have htrS : Matrix.trace (gramMatrix (fun i k => c₁ * z i k)) =
        c₁ ^ 2 * Matrix.trace (gramMatrix z) := by
      rw [hGz, Matrix.trace_smul, smul_eq_mul]
    have hnormS : normalizedGram (gramMatrix (fun i k => c₁ * z i k)) = normalizedGram (gramMatrix z) := by
      unfold normalizedGram
      rw [hGz, Matrix.trace_smul, smul_eq_mul, smul_smul]
      congr 1
      have hc1sq : c₁ ^ 2 ≠ 0 := pow_ne_zero 2 hc1ne
      by_cases ht : Matrix.trace (gramMatrix z) = 0
      · simp [ht]
      · field_simp [hc1sq, ht]
    have h3d := gaugeSector_coherenceCapital_nonabelian_separation.2.2.2.2.1 p c₂ hc₂ Ω
    dsimp only at h3d
    have hGΩ : gaugeGram (fun a => c₂ • Ω a) = (c₂ ^ 2) • gaugeGram Ω := h3d.1
    have hFΩ : gaugeCurvature (fun a => c₂ • Ω a) = c₂ ^ 4 * gaugeCurvature Ω := h3d.2.1
    have hnormG : normalizedGram (gaugeGram (fun a => c₂ • Ω a)) = normalizedGram (gaugeGram Ω) := by
      unfold normalizedGram
      rw [hGΩ, Matrix.trace_smul, smul_eq_mul, smul_smul]
      congr 1
      have hc2sq : c₂ ^ 2 ≠ 0 := pow_ne_zero 2 hc2ne
      by_cases ht : Matrix.trace (gaugeGram Ω) = 0
      · simp [ht]
      · field_simp [hc2sq, ht]
    have hD : directSumDensity lam (gramMatrix (fun i k => c₁ * z i k)) (gaugeGram (fun a => c₂ • Ω a)) =
        directSumDensity lam (gramMatrix z) (gaugeGram Ω) := by
      ext i j
      simp only [directSumDensity, Matrix.of_apply, hnormS, hnormG]
    have hAlignS : alignmentObservable K (fun i k => c₁ * z i k) = c₁ ^ 2 * alignmentObservable K z := by
      unfold alignmentObservable frobInner
      rw [hGz, Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => by simp only [Matrix.smul_apply, smul_eq_mul]; ring
    have hnS : normalizedSpatialAlignment K (fun i k => c₁ * z i k) = normalizedSpatialAlignment K z := by
      unfold normalizedSpatialAlignment
      rw [hAlignS, htrS, mul_div_mul_left _ _ (pow_ne_zero 2 hc1ne)]
    have hnG : normalizedGaugeCurv (fun a => c₂ • Ω a) = normalizedGaugeCurv Ω := by
      unfold normalizedGaugeCurv
      rw [hFΩ, hGΩ, Matrix.trace_smul, smul_eq_mul, mul_pow]
      have hc4 : (c₂ ^ 2) ^ 2 = c₂ ^ 4 := by ring
      rw [hc4, mul_div_mul_left _ _ (pow_ne_zero 4 hc2ne)]
    have hPR_S : participationRatio (gramMatrix (fun i k => c₁ * z i k)) = participationRatio (gramMatrix z) := by
      unfold participationRatio
      rw [htrS, hGz, mul_pow]
      have hfS : ZeroNNFrontier.frobSq ((c₁ ^ 2) • gramMatrix z) =
          c₁ ^ 4 * ZeroNNFrontier.frobSq (gramMatrix z) := by
        unfold ZeroNNFrontier.frobSq
        simp only [Matrix.smul_apply, smul_eq_mul, mul_pow]
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun j _ => by ring
      rw [hfS]
      have hc4 : (c₁ ^ 2) ^ 2 = c₁ ^ 4 := by ring
      rw [hc4, mul_div_mul_left _ _ (pow_ne_zero 4 hc1ne)]
    have hI : unifiedInteraction lam K (fun i k => c₁ * z i k) (fun a => c₂ • Ω a) =
        unifiedInteraction lam K z Ω := by
      unfold unifiedInteraction; rw [hnS, hnG]
    refine ⟨hD, hI, ?_, ?_⟩
    · unfold unifiedCoherenceCapital; rw [hD, hI]
    · unfold coupledSectorSumCapital normalizedSpatialCapital
      rw [hnS, hPR_S, h3d.2.2.2]

private lemma gramMatrix_posSemidef {N D : ℕ} (z : Fin N → Fin D → ℝ) :
    (gramMatrix z).PosSemidef := by
  have hherm : (gramMatrix z).IsHermitian := by
    ext i j
    simp only [Matrix.conjTranspose_apply, star_trivial, gramMatrix, Matrix.of_apply, dot]
    refine Finset.sum_congr rfl fun k _ => mul_comm _ _
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hherm fun x => ?_
  simp only [star_trivial]
  have hq : dotProduct x (gramMatrix z *ᵥ x) = ∑ k : Fin D, (∑ i : Fin N, x i * z i k) ^ 2 := by
    have hL : dotProduct x (gramMatrix z *ᵥ x) =
        ∑ i : Fin N, ∑ j : Fin N, ∑ k : Fin D, (x i * z i k) * (x j * z j k) := by
      simp only [dotProduct, Matrix.mulVec, gramMatrix, Matrix.of_apply, dot]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      have hterm : x i * ((∑ k : Fin D, z i k * z j k) * x j) =
          (x i * x j) * ∑ k : Fin D, z i k * z j k := by ring
      rw [hterm, Finset.mul_sum]
      refine Finset.sum_congr rfl fun k _ => by ring
    rw [hL]
    calc
      ∑ i : Fin N, ∑ j : Fin N, ∑ k : Fin D, (x i * z i k) * (x j * z j k)
          = ∑ i : Fin N, ∑ k : Fin D, ∑ j : Fin N, (x i * z i k) * (x j * z j k) := by
              refine Finset.sum_congr rfl fun i _ => Finset.sum_comm
      _ = ∑ k : Fin D, ∑ i : Fin N, ∑ j : Fin N, (x i * z i k) * (x j * z j k) := Finset.sum_comm
      _ = ∑ k : Fin D, (∑ i : Fin N, x i * z i k) ^ 2 := by
            refine Finset.sum_congr rfl fun k _ => ?_
            rw [sq, Finset.sum_mul]
            refine Finset.sum_congr rfl fun i _ => (Finset.mul_sum _ _ _).symm
  rw [hq]
  exact Finset.sum_nonneg fun k _ => sq_nonneg _

private lemma directSumDensity_posSemidef {N M : ℕ} {lam : ℝ} (h0 : 0 ≤ lam) (h1 : lam ≤ 1)
    {G_S : Matrix (Fin N) (Fin N) ℝ} {G_G : Matrix (Fin M) (Fin M) ℝ}
    (hS : G_S.PosSemidef) (hG : G_G.PosSemidef)
    (htrS : 0 ≤ Matrix.trace G_S) (htrG : 0 ≤ Matrix.trace G_G) :
    (directSumDensity lam G_S G_G).PosSemidef := by
  have hherm : (directSumDensity lam G_S G_G).IsHermitian := by
    ext i j
    simp only [Matrix.conjTranspose_apply, star_trivial, directSumDensity, Matrix.of_apply]
    by_cases hi : i.val < N <;> by_cases hj : j.val < N
    · simp only [hi, hj, ↓reduceDIte, normalizedGram, Matrix.smul_apply, smul_eq_mul]
      have hs := congr_fun (congr_fun hS.1 ⟨i.val, hi⟩) ⟨j.val, hj⟩
      simp only [Matrix.conjTranspose_apply, star_trivial] at hs
      rw [hs]
    · simp [hi, hj]
    · simp [hi, hj]
    · simp only [hi, hj, ↓reduceDIte, normalizedGram, Matrix.smul_apply, smul_eq_mul]
      have hg := congr_fun (congr_fun hG.1 ⟨i.val - N, by omega⟩) ⟨j.val - N, by omega⟩
      simp only [Matrix.conjTranspose_apply, star_trivial] at hg
      rw [hg]
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hherm fun x => ?_
  simp only [star_trivial]
  let u : Fin N → ℝ := fun i => x (Fin.castAdd M i)
  let v : Fin M → ℝ := fun j => x (Fin.natAdd N j)
  have hq : dotProduct x (directSumDensity lam G_S G_G *ᵥ x) =
      (1 - lam) * (1 / Matrix.trace G_S) * dotProduct u (G_S *ᵥ u) +
      lam * (1 / Matrix.trace G_G) * dotProduct v (G_G *ᵥ v) := by
    simp only [dotProduct, Matrix.mulVec]
    rw [Fin.sum_univ_add]
    congr 1
    · rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Fin.sum_univ_add]
      have hright : ∑ j : Fin M,
          directSumDensity lam G_S G_G (Fin.castAdd M i) (Fin.natAdd N j) * x (Fin.natAdd N j) = 0 :=
        Finset.sum_eq_zero fun j _ => by simp [directSumDensity]
      rw [hright, add_zero, Finset.mul_sum, Finset.mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      simp only [directSumDensity, normalizedGram, Matrix.of_apply, Fin.val_castAdd, Fin.is_lt,
        ↓reduceDIte, Matrix.smul_apply, smul_eq_mul, u]
      ring
    · rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Fin.sum_univ_add]
      have hleft : ∑ j : Fin N,
          directSumDensity lam G_S G_G (Fin.natAdd N i) (Fin.castAdd M j) * x (Fin.castAdd M j) = 0 :=
        Finset.sum_eq_zero fun j _ => by
          have hi : ¬ (N + i.val < N) := by omega
          simp [directSumDensity, hi]
      rw [hleft, zero_add, Finset.mul_sum, Finset.mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      have hi : ¬ (N + i.val < N) := by omega
      have hj : ¬ (N + j.val < N) := by omega
      simp only [directSumDensity, normalizedGram, Matrix.of_apply, Fin.val_natAdd, hi, hj,
        ↓reduceDIte, Matrix.smul_apply, smul_eq_mul, Nat.add_sub_cancel_left, v]
      ring
  rw [hq]
  have hu : 0 ≤ dotProduct u (G_S *ᵥ u) := by simpa using hS.dotProduct_mulVec_nonneg u
  have hv : 0 ≤ dotProduct v (G_G *ᵥ v) := by simpa using hG.dotProduct_mulVec_nonneg v
  have h1lam : 0 ≤ 1 - lam := by linarith
  have hinvS : 0 ≤ 1 / Matrix.trace G_S := div_nonneg zero_le_one htrS
  have hinvG : 0 ≤ 1 / Matrix.trace G_G := div_nonneg zero_le_one htrG
  exact add_nonneg (mul_nonneg (mul_nonneg h1lam hinvS) hu) (mul_nonneg (mul_nonneg h0 hinvG) hv)

private lemma thm6_c :
    (∀ {N M D : ℕ} (lam : ℝ) (z : Fin N → Fin D → ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ),
        0 ≤ lam → lam ≤ 1 →
        (gramMatrix z).PosSemidef ∧
        (directSumDensity lam (gramMatrix z) (gaugeGram Ω)).PosSemidef) ∧
    (∀ {N M : ℕ} (G_S : Matrix (Fin N) (Fin N) ℝ) (G_G : Matrix (Fin M) (Fin M) ℝ),
      0 < Matrix.trace G_S → 0 < ZeroNNFrontier.frobSq G_S →
      0 < Matrix.trace G_G → 0 < ZeroNNFrontier.frobSq G_G →
      let P_S := participationRatio G_S
      let P_G := participationRatio G_G
      (∀ lam : ℝ,
        Matrix.trace (directSumDensity lam G_S G_G) = 1 ∧
        participationRatio (directSumDensity lam G_S G_G) =
          1 / ((1 - lam) ^ 2 / P_S + lam ^ 2 / P_G) ∧
        participationRatio (directSumDensity lam G_S G_G) ≤ P_S + P_G ∧
        (participationRatio (directSumDensity lam G_S G_G) = P_S + P_G ↔
          lam = P_G / (P_S + P_G))) ∧
      (let lamStar := P_G / (P_S + P_G)
       0 < lamStar ∧ lamStar < 1 ∧
       participationRatio (directSumDensity lamStar G_S G_G) = P_S + P_G ∧
       P_S < participationRatio (directSumDensity lamStar G_S G_G) ∧
       P_G < participationRatio (directSumDensity lamStar G_S G_G))) := by
  constructor
  · intro N M D lam z Ω h0 h1
    have htrS : 0 ≤ Matrix.trace (gramMatrix z) := by
      simp only [Matrix.trace, Matrix.diag_apply, gramMatrix, Matrix.of_apply, dot]
      exact Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun k _ => mul_self_nonneg _
    have htrG : 0 ≤ Matrix.trace (gaugeGram Ω) := by
      simp only [Matrix.trace, Matrix.diag_apply, gaugeGram, Matrix.of_apply, frobInner]
      exact Finset.sum_nonneg fun a _ =>
        mul_nonneg (by norm_num) (Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => mul_self_nonneg _)
    exact ⟨gramMatrix_posSemidef z,
      directSumDensity_posSemidef h0 h1 (gramMatrix_posSemidef z) (gaugeGram_posSemidef Ω) htrS htrG⟩
  · intro N M G_S G_G htrS hfS htrG hfG
    dsimp only
    set P_S := participationRatio G_S
    set P_G := participationRatio G_G
    have hPS : 0 < P_S := div_pos (sq_pos_of_pos htrS) hfS
    have hPG : 0 < P_G := div_pos (sq_pos_of_pos htrG) hfG
    have hPSG : 0 < P_S + P_G := by linarith
    have hlam : ∀ lam : ℝ,
        Matrix.trace (directSumDensity lam G_S G_G) = 1 ∧
        participationRatio (directSumDensity lam G_S G_G) =
          1 / ((1 - lam) ^ 2 / P_S + lam ^ 2 / P_G) ∧
        participationRatio (directSumDensity lam G_S G_G) ≤ P_S + P_G ∧
        (participationRatio (directSumDensity lam G_S G_G) = P_S + P_G ↔
          lam = P_G / (P_S + P_G)) := by
      intro lam
      have htr1 : Matrix.trace (directSumDensity lam G_S G_G) = 1 := by
        rw [trace_directSumDensity]
        field_simp [htrS.ne', htrG.ne']
        ring
      have hD_eq : ZeroNNFrontier.frobSq (directSumDensity lam G_S G_G) =
          (1 - lam) ^ 2 / P_S + lam ^ 2 / P_G := by
        rw [frobSq_directSumDensity]
        simp only [P_S, P_G, participationRatio]
        field_simp [htrS.ne', hfS.ne', htrG.ne', hfG.ne']
      have hPR_eq : participationRatio (directSumDensity lam G_S G_G) =
          1 / ((1 - lam) ^ 2 / P_S + lam ^ 2 / P_G) := by
        unfold participationRatio
        rw [htr1, hD_eq, one_pow]
      set Dval := (1 - lam) ^ 2 / P_S + lam ^ 2 / P_G
      have hDpos : 0 < Dval := by
        by_cases hl0 : lam = 0
        · subst hl0; simp only [Dval, sub_zero, one_pow, zero_pow (by decide : 2 ≠ 0), zero_div, add_zero]
          exact div_pos zero_lt_one hPS
        · have h1 : 0 ≤ (1 - lam) ^ 2 / P_S := div_nonneg (sq_nonneg _) hPS.le
          have h2 : 0 < lam ^ 2 / P_G := div_pos (sq_pos_of_ne_zero hl0) hPG
          linarith
      have hident : Dval * (P_S + P_G) - 1 = ((1 - lam) * P_G - lam * P_S) ^ 2 / (P_S * P_G) := by
        simp only [Dval]
        field_simp [hPS.ne', hPG.ne']
        ring
      have hge1 : 1 ≤ Dval * (P_S + P_G) := by
        have hnn : 0 ≤ ((1 - lam) * P_G - lam * P_S) ^ 2 / (P_S * P_G) :=
          div_nonneg (sq_nonneg _) (mul_pos hPS hPG).le
        linarith
      have hle : 1 / Dval ≤ P_S + P_G := by
        rw [div_le_iff₀ hDpos]
        linarith
      have heq_iff : 1 / Dval = P_S + P_G ↔ lam = P_G / (P_S + P_G) := by
        rw [div_eq_iff hDpos.ne']
        constructor
        · intro h
          have h0 : ((1 - lam) * P_G - lam * P_S) ^ 2 / (P_S * P_G) = 0 := by linarith
          have hsq0 : ((1 - lam) * P_G - lam * P_S) ^ 2 = 0 :=
            (div_eq_zero_iff.mp h0).resolve_right (mul_pos hPS hPG).ne'
          have hlin : (1 - lam) * P_G - lam * P_S = 0 := sq_eq_zero_iff.mp hsq0
          rw [eq_div_iff hPSG.ne']
          linarith
        · intro h
          have hlin : (1 - lam) * P_G - lam * P_S = 0 := by
            rw [h]; field_simp [hPSG.ne']; ring
          have h0 : Dval * (P_S + P_G) - 1 = 0 := by rw [hident, hlin]; simp
          linarith
      refine ⟨htr1, hPR_eq, ?_, ?_⟩
      · rw [hPR_eq]; exact hle
      · rw [hPR_eq]; exact heq_iff
    refine ⟨hlam, ?_⟩
    set lamStar := P_G / (P_S + P_G)
    have h1 : 0 < lamStar := div_pos hPG hPSG
    have h2 : lamStar < 1 := (div_lt_one hPSG).mpr (by linarith)
    have h3 : participationRatio (directSumDensity lamStar G_S G_G) = P_S + P_G :=
      (hlam lamStar).2.2.2.mpr rfl
    exact ⟨h1, h2, h3, by linarith, by linarith⟩

private lemma thm6_d :
    let z_w : Fin 3 → Fin 4 → ℝ := fun i => quatCoords (brokenTriState i)
    participationRatio (directSumDensity (2 / 5 : ℝ) (gramMatrix z_w) (gaugeGram so3Pair4)) = 5 ∧
    (∀ (p lam : ℝ), 0 < lam → lam < 1 →
      unifiedCoherenceCapital p lam 1 z_w cartanPair4 <
        unifiedCoherenceCapital p lam 1 z_w so3Pair4) ∧
    (∀ (p γ : ℝ), 0 < γ →
      coupledSectorSumCapital p γ 1 z_w cartanPair4 = normalizedSpatialCapital p 1 z_w ∧
      normalizedSpatialCapital p 1 z_w < coupledSectorSumCapital p γ 1 z_w so3Pair4) := by
  dsimp only
  set z_w : Fin 3 → Fin 4 → ℝ := fun i => quatCoords (brokenTriState i)
  have h2c := frustrated_su2_holonomy_ceiling_and_pure_imaginary_witness.2.2
  rcases h2c with ⟨_, _, _, _, _, hGb, hPRz, _, _⟩
  have h3e := gaugeSector_coherenceCapital_nonabelian_separation.2.2.2.2.2
  have hGs : gaugeGram so3Pair4 = 1 := h3e.2.1
  have hGc : gaugeGram cartanPair4 = 1 := h3e.2.2.1
  have hPRs : participationRatio (gaugeGram so3Pair4) = 2 := h3e.2.2.2.1
  have htrZ : Matrix.trace (gramMatrix z_w) = 3 := by
    rw [hGb]; simp [Matrix.trace]
  have hfZ : ZeroNNFrontier.frobSq (gramMatrix z_w) = 3 := by
    rw [hGb]; unfold ZeroNNFrontier.frobSq; simp [Matrix.one_apply]
  have htrS : Matrix.trace (gaugeGram so3Pair4) = 2 := by
    rw [hGs]; simp [Matrix.trace]
  have hfS : ZeroNNFrontier.frobSq (gaugeGram so3Pair4) = 2 := by
    rw [hGs]; unfold ZeroNNFrontier.frobSq; simp [Matrix.one_apply]
  have h6c := thm6_c.2 (gramMatrix z_w) (gaugeGram so3Pair4)
    (by linarith) (by linarith) (by linarith) (by linarith)
  have hPR5 : participationRatio (directSumDensity (2 / 5 : ℝ) (gramMatrix z_w) (gaugeGram so3Pair4)) = 5 := by
    have hlam_eq : (2 / 5 : ℝ) = participationRatio (gaugeGram so3Pair4) /
        (participationRatio (gramMatrix z_w) + participationRatio (gaugeGram so3Pair4)) := by
      rw [hPRz, hPRs]; norm_num
    have h := (h6c.1 (2 / 5 : ℝ)).2.2.2.mpr hlam_eq
    rw [hPRz, hPRs] at h
    linarith
  refine ⟨hPR5, ?_, ?_⟩
  · intro p lam hlam0 _hlam1
    have hG_eq : gaugeGram cartanPair4 = gaugeGram so3Pair4 := by rw [hGc, hGs]
    have hPR_pos : 0 < participationRatio (directSumDensity lam (gramMatrix z_w) (gaugeGram so3Pair4)) := by
      rw [(h6c.1 lam).2.1, hPRz, hPRs]
      have hden_pos : 0 < (1 - lam) ^ 2 / 3 + lam ^ 2 / 2 := by
        have h1 : 0 ≤ (1 - lam) ^ 2 / 3 := by positivity
        have h2 : 0 < lam ^ 2 / 2 := by positivity
        linarith
      exact div_pos zero_lt_one hden_pos
    have hrp_pos : 0 < (participationRatio (directSumDensity lam (gramMatrix z_w) (gaugeGram so3Pair4))) ^ p :=
      Real.rpow_pos_of_pos hPR_pos p
    have hFs : normalizedGaugeCurv so3Pair4 = 1 / 2 := by
      unfold normalizedGaugeCurv
      rw [h3e.2.2.2.2.2.1, htrS]; norm_num
    have hFc : normalizedGaugeCurv cartanPair4 = 0 := by
      unfold normalizedGaugeCurv
      rw [h3e.2.2.2.2.2.2.1]; simp
    unfold unifiedCoherenceCapital unifiedInteraction capital
    rw [hG_eq, hFs, hFc]
    have hlt : (1 - lam) * normalizedSpatialAlignment 1 z_w + lam * 0 <
        (1 - lam) * normalizedSpatialAlignment 1 z_w + lam * (1 / 2) := by linarith
    exact mul_lt_mul_of_pos_right hlt hrp_pos
  · intro p γ hγ
    have hcap := h3e.2.2.2.2.2.2.2 p
    refine ⟨?_, ?_⟩
    · unfold coupledSectorSumCapital
      rw [hcap.2.2.2.2.2, mul_zero, add_zero]
    · unfold coupledSectorSumCapital
      have hpos : 0 < γ * normalizedGaugeCapital p so3Pair4 := mul_pos hγ hcap.2.2.2.1
      linarith

private lemma thm6_e :
    -- (6e-i) Conditional Capital.capital_deriv & UniversalCoherence.CapitalLegalAt bridge (product-rule algebra)
    (∀ {N M D : ℕ} (p lam : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
        (z : ℝ → Fin N → Fin D → ℝ) (Ω : ℝ → Fin M → Matrix (Fin D) (Fin D) ℝ) (t : ℝ),
        let Iu : ℝ → ℝ := fun s => unifiedInteraction lam K (z s) (Ω s)
        let ρu : ℝ → ℝ := fun s => (participationRatio (directSumDensity lam (gramMatrix (z s)) (gaugeGram (Ω s)))) ^ p
        DifferentiableAt ℝ Iu t → DifferentiableAt ℝ ρu t →
        deriv (fun s => unifiedCoherenceCapital p lam K (z s) (Ω s)) t =
          UniversalCoherence.capitalProduction Iu ρu t ∧
        (0 ≤ deriv (fun s => unifiedCoherenceCapital p lam K (z s) (Ω s)) t ↔
          UniversalCoherence.CapitalLegalAt Iu ρu t)) ∧
    -- (6e-ii) Joint Space ⊕ Gauge Jacobi-Noether zero-flux conservation (I = 0 boundary)
    (∀ {N M D : ℕ} (p lam γ : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
        (A : Matrix (Fin D) (Fin D) ℝ), Aᵀ = -A →
        ∀ (z : ℝ → Fin N → Fin D → ℝ) (Ω : ℝ → Fin M → Matrix (Fin D) (Fin D) ℝ) (t : ℝ),
          (∀ i k, HasDerivAt (fun s => z s i k) ((A *ᵥ z t i) k) t) →
          (∀ a i j, HasDerivAt (fun s => Ω s a i j) ((A * Ω t a - Ω t a * A) i j) t) →
          0 < Matrix.trace (gramMatrix (z t)) →
          0 < ZeroNNFrontier.frobSq (gramMatrix (z t)) →
          0 < Matrix.trace (gaugeGram (Ω t)) →
          0 < ZeroNNFrontier.frobSq (gaugeGram (Ω t)) →
          HasDerivAt (fun s => unifiedCoherenceCapital p lam K (z s) (Ω s)) 0 t ∧
          HasDerivAt (fun s => coupledSectorSumCapital p γ K (z s) (Ω s)) 0 t) ∧
    -- (6e-iii) Concrete D = 4 non-vacuity flow witness for (6e-ii) (A = skewPlane 4 0 1 ≠ 0)
    (let z_w : Fin 3 → Fin 4 → ℝ := fun i => quatCoords (brokenTriState i)
     let A : Matrix (Fin 4) (Fin 4) ℝ := skewPlane 4 0 1
     let z_flow : ℝ → Fin 3 → Fin 4 → ℝ := fun s i k => z_w i k + s * (A *ᵥ z_w i) k
     let Ω_flow : ℝ → Fin 2 → Matrix (Fin 4) (Fin 4) ℝ :=
       fun s a => so3Pair4 a + s • (A * so3Pair4 a - so3Pair4 a * A)
     Aᵀ = -A ∧ A ≠ 0 ∧
     (∀ (p lam γ : ℝ),
       HasDerivAt (fun s => unifiedCoherenceCapital p lam 1 (z_flow s) (Ω_flow s)) 0 0 ∧
       HasDerivAt (fun s => coupledSectorSumCapital p γ 1 (z_flow s) (Ω_flow s)) 0 0)) := by
  have h6e_ii :
      ∀ {N M D : ℕ} (p lam γ : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
        (A : Matrix (Fin D) (Fin D) ℝ), Aᵀ = -A →
        ∀ (z : ℝ → Fin N → Fin D → ℝ) (Ω : ℝ → Fin M → Matrix (Fin D) (Fin D) ℝ) (t : ℝ),
          (∀ i k, HasDerivAt (fun s => z s i k) ((A *ᵥ z t i) k) t) →
          (∀ a i j, HasDerivAt (fun s => Ω s a i j) ((A * Ω t a - Ω t a * A) i j) t) →
          0 < Matrix.trace (gramMatrix (z t)) →
          0 < ZeroNNFrontier.frobSq (gramMatrix (z t)) →
          0 < Matrix.trace (gaugeGram (Ω t)) →
          0 < ZeroNNFrontier.frobSq (gaugeGram (Ω t)) →
          HasDerivAt (fun s => unifiedCoherenceCapital p lam K (z s) (Ω s)) 0 t ∧
          HasDerivAt (fun s => coupledSectorSumCapital p γ K (z s) (Ω s)) 0 t := by
    intro N M D p lam γ K A hA z Ω t hz hΩ htrS hfS htrG hfG
    have h1c := thm1_c p K A hA z t hz
    have hdotZ := h1c.2.1
    have halignZ := h1c.2.2.1
    have htrZ : HasDerivAt (fun s => Matrix.trace (gramMatrix (z s))) 0 t := by
      simp only [Matrix.trace, Matrix.diag_apply, gramMatrix, Matrix.of_apply]
      have h1 := HasDerivAt.fun_sum (u := Finset.univ)
        (A := fun i s => dot (z s i) (z s i)) (A' := fun _ => (0 : ℝ))
        (fun i _ => hdotZ i i)
      simpa using h1
    have hfrobZ : HasDerivAt (fun s => ZeroNNFrontier.frobSq (gramMatrix (z s))) 0 t := by
      unfold ZeroNNFrontier.frobSq gramMatrix
      simp only [Matrix.of_apply]
      have h1 : ∀ i : Fin N, HasDerivAt (fun s => ∑ j : Fin N, (dot (z s i) (z s j)) ^ 2) 0 t := fun i => by
        simpa using HasDerivAt.fun_sum (u := Finset.univ)
          (A := fun j s => (dot (z s i) (z s j)) ^ 2) (A' := fun _ => (0 : ℝ))
          (fun j _ => by simpa using (hdotZ i j).fun_pow 2)
      simpa using HasDerivAt.fun_sum (u := Finset.univ)
        (A := fun i s => ∑ j : Fin N, (dot (z s i) (z s j)) ^ 2) (A' := fun _ => (0 : ℝ))
        (fun i _ => h1 i)
    -- Derivative of frobInner (Ω s a) (Ω s b) = 0 via frobInner_commutator_skew
    have hfrob_pair : ∀ a b : Fin M, HasDerivAt (fun s => frobInner (Ω s a) (Ω s b)) 0 t := by
      intro a b
      unfold frobInner
      have h1 : ∀ i : Fin D,
          HasDerivAt (fun s => ∑ j : Fin D, Ω s a i j * Ω s b i j)
            (∑ j : Fin D, ((A * Ω t a - Ω t a * A) i j * Ω t b i j +
              Ω t a i j * (A * Ω t b - Ω t b * A) i j)) t := fun i =>
        HasDerivAt.fun_sum (u := Finset.univ)
          (A := fun j s => Ω s a i j * Ω s b i j)
          (A' := fun j => (A * Ω t a - Ω t a * A) i j * Ω t b i j +
            Ω t a i j * (A * Ω t b - Ω t b * A) i j)
          (fun j _ => (hΩ a i j).fun_mul (hΩ b i j))
      have h2 := HasDerivAt.fun_sum (u := Finset.univ)
        (A := fun i s => ∑ j : Fin D, Ω s a i j * Ω s b i j)
        (A' := fun i => ∑ j : Fin D, ((A * Ω t a - Ω t a * A) i j * Ω t b i j +
          Ω t a i j * (A * Ω t b - Ω t b * A) i j))
        (fun i _ => h1 i)
      have hzero :
          ∑ i : Fin D, ∑ j : Fin D, ((A * Ω t a - Ω t a * A) i j * Ω t b i j +
            Ω t a i j * (A * Ω t b - Ω t b * A) i j) = 0 := by
        have hsplit :
            ∑ i : Fin D, ∑ j : Fin D, ((A * Ω t a - Ω t a * A) i j * Ω t b i j +
              Ω t a i j * (A * Ω t b - Ω t b * A) i j) =
              frobInner (A * Ω t a - Ω t a * A) (Ω t b) +
              frobInner (Ω t a) (A * Ω t b - Ω t b * A) := by
          unfold frobInner
          simp only [← Finset.sum_add_distrib]
        rw [hsplit, frobInner_commutator_skew hA]
      rwa [hzero] at h2
    have hGG : ∀ a b : Fin M, HasDerivAt (fun s => gaugeGram (Ω s) a b) 0 t := fun a b => by
      unfold gaugeGram; simp only [Matrix.of_apply]
      simpa using (hfrob_pair a b).const_mul (1 / 2 : ℝ)
    have htrΩ : HasDerivAt (fun s => Matrix.trace (gaugeGram (Ω s))) 0 t := by
      simp only [Matrix.trace, Matrix.diag_apply]
      simpa using HasDerivAt.fun_sum (u := Finset.univ)
        (A := fun a s => gaugeGram (Ω s) a a) (A' := fun _ => (0 : ℝ))
        (fun a _ => hGG a a)
    have hfrobΩ : HasDerivAt (fun s => ZeroNNFrontier.frobSq (gaugeGram (Ω s))) 0 t := by
      unfold ZeroNNFrontier.frobSq
      have h1 : ∀ a : Fin M, HasDerivAt (fun s => ∑ b : Fin M, (gaugeGram (Ω s) a b) ^ 2) 0 t := fun a => by
        simpa using HasDerivAt.fun_sum (u := Finset.univ)
          (A := fun b s => (gaugeGram (Ω s) a b) ^ 2) (A' := fun _ => (0 : ℝ))
          (fun b _ => by simpa using (hGG a b).fun_pow 2)
      simpa using HasDerivAt.fun_sum (u := Finset.univ)
        (A := fun a s => ∑ b : Fin M, (gaugeGram (Ω s) a b) ^ 2) (A' := fun _ => (0 : ℝ))
        (fun a _ => h1 a)
    -- Derivative of commutator [Ω s a, Ω s b] equals [A, [Ω t a, Ω t b]] via Jacobi identity
    have hcomm_deriv : ∀ (a b : Fin M) (i j : Fin D),
        HasDerivAt (fun s => (Ω s a * Ω s b - Ω s b * Ω s a) i j)
          ((A * (Ω t a * Ω t b - Ω t b * Ω t a) - (Ω t a * Ω t b - Ω t b * Ω t a) * A) i j) t := by
      intro a b i j
      have hmul_ab : HasDerivAt (fun s => (Ω s a * Ω s b) i j)
          (((A * Ω t a - Ω t a * A) * Ω t b + Ω t a * (A * Ω t b - Ω t b * A)) i j) t := by
        simp only [Matrix.mul_apply, Matrix.add_apply]
        have hs := HasDerivAt.fun_sum (u := Finset.univ)
          (A := fun k s => Ω s a i k * Ω s b k j)
          (A' := fun k => (A * Ω t a - Ω t a * A) i k * Ω t b k j +
            Ω t a i k * (A * Ω t b - Ω t b * A) k j)
          (fun k _ => (hΩ a i k).fun_mul (hΩ b k j))
        simpa [Finset.sum_add_distrib] using hs
      have hmul_ba : HasDerivAt (fun s => (Ω s b * Ω s a) i j)
          (((A * Ω t b - Ω t b * A) * Ω t a + Ω t b * (A * Ω t a - Ω t a * A)) i j) t := by
        simp only [Matrix.mul_apply, Matrix.add_apply]
        have hs := HasDerivAt.fun_sum (u := Finset.univ)
          (A := fun k s => Ω s b i k * Ω s a k j)
          (A' := fun k => (A * Ω t b - Ω t b * A) i k * Ω t a k j +
            Ω t b i k * (A * Ω t a - Ω t a * A) k j)
          (fun k _ => (hΩ b i k).fun_mul (hΩ a k j))
        simpa [Finset.sum_add_distrib] using hs
      have hjac :
          ((A * Ω t a - Ω t a * A) * Ω t b + Ω t a * (A * Ω t b - Ω t b * A)) -
          ((A * Ω t b - Ω t b * A) * Ω t a + Ω t b * (A * Ω t a - Ω t a * A)) =
            A * (Ω t a * Ω t b - Ω t b * Ω t a) - (Ω t a * Ω t b - Ω t b * Ω t a) * A := by
        simp only [sub_mul, mul_sub, mul_assoc]
        abel
      have hsub := hmul_ab.fun_sub hmul_ba
      have hentry :
          ((A * Ω t a - Ω t a * A) * Ω t b + Ω t a * (A * Ω t b - Ω t b * A)) i j -
          ((A * Ω t b - Ω t b * A) * Ω t a + Ω t b * (A * Ω t a - Ω t a * A)) i j =
            (A * (Ω t a * Ω t b - Ω t b * Ω t a) - (Ω t a * Ω t b - Ω t b * Ω t a) * A) i j := by
        simpa [Matrix.sub_apply] using congr_fun (congr_fun hjac i) j
      have hsub' : HasDerivAt (fun s => (Ω s a * Ω s b - Ω s b * Ω s a) i j)
          (((A * Ω t a - Ω t a * A) * Ω t b + Ω t a * (A * Ω t b - Ω t b * A)) i j -
           ((A * Ω t b - Ω t b * A) * Ω t a + Ω t b * (A * Ω t a - Ω t a * A)) i j) t := by
        simpa only [Matrix.sub_apply] using hsub
      rwa [hentry] at hsub'
    have hcurv : HasDerivAt (fun s => gaugeCurvature (Ω s)) 0 t := by
      unfold gaugeCurvature
      have hpair : ∀ a b : Fin M,
          HasDerivAt (fun s => ZeroNNFrontier.frobSq (Ω s a * Ω s b - Ω s b * Ω s a)) 0 t := by
        intro a b
        set C := Ω t a * Ω t b - Ω t b * Ω t a
        unfold ZeroNNFrontier.frobSq
        have h1 : ∀ i : Fin D,
            HasDerivAt (fun s => ∑ j : Fin D, ((Ω s a * Ω s b - Ω s b * Ω s a) i j) ^ 2)
              (∑ j : Fin D, 2 * C i j * (A * C - C * A) i j) t := fun i =>
          HasDerivAt.fun_sum (u := Finset.univ)
            (A := fun j s => ((Ω s a * Ω s b - Ω s b * Ω s a) i j) ^ 2)
            (A' := fun j => 2 * C i j * (A * C - C * A) i j)
            (fun j _ => by
              have hp := (hcomm_deriv a b i j).fun_pow 2
              convert hp using 1; simp only [C]; ring)
        have h2 := HasDerivAt.fun_sum (u := Finset.univ)
          (A := fun i s => ∑ j : Fin D, ((Ω s a * Ω s b - Ω s b * Ω s a) i j) ^ 2)
          (A' := fun i => ∑ j : Fin D, 2 * C i j * (A * C - C * A) i j)
          (fun i _ => h1 i)
        have h0 : ∑ i : Fin D, ∑ j : Fin D, 2 * C i j * (A * C - C * A) i j = 0 := by
          have hsym := frobInner_commutator_skew hA C C
          have hcomm_f : frobInner (A * C - C * A) C = frobInner C (A * C - C * A) := by
            unfold frobInner
            refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => mul_comm _ _
          have hfc : frobInner C (A * C - C * A) = 0 := by linarith
          calc
            ∑ i : Fin D, ∑ j : Fin D, 2 * C i j * (A * C - C * A) i j
                = 2 * frobInner C (A * C - C * A) := by
                    unfold frobInner; rw [Finset.mul_sum]
                    refine Finset.sum_congr rfl fun i _ => ?_
                    rw [Finset.mul_sum]
                    refine Finset.sum_congr rfl fun j _ => by ring
            _ = 0 := by rw [hfc, mul_zero]
        rwa [h0] at h2
      have hall := HasDerivAt.fun_sum (u := Finset.univ)
        (A := fun a s => ∑ b : Fin M, ZeroNNFrontier.frobSq (Ω s a * Ω s b - Ω s b * Ω s a))
        (A' := fun _ => (0 : ℝ))
        (fun a _ => by
          simpa using HasDerivAt.fun_sum (u := Finset.univ)
            (A := fun b s => ZeroNNFrontier.frobSq (Ω s a * Ω s b - Ω s b * Ω s a))
            (A' := fun _ => (0 : ℝ)) (fun b _ => hpair a b))
      simpa using hall.const_mul (1 / 2 : ℝ)
    -- Combine into normalized spatial/gauge observables and directSumDensity PR
    have hnS_d : HasDerivAt (fun s => normalizedSpatialAlignment K (z s)) 0 t := by
      unfold normalizedSpatialAlignment
      simpa using halignZ.fun_div htrZ htrS.ne'
    have hnG_d : HasDerivAt (fun s => normalizedGaugeCurv (Ω s)) 0 t := by
      unfold normalizedGaugeCurv
      have htr2 : HasDerivAt (fun s => (Matrix.trace (gaugeGram (Ω s))) ^ 2) 0 t := by
        simpa using htrΩ.fun_pow 2
      simpa using hcurv.fun_div htr2 (pow_ne_zero 2 htrG.ne')
    have hIu_d : HasDerivAt (fun s => unifiedInteraction lam K (z s) (Ω s)) 0 t := by
      unfold unifiedInteraction
      have h1 : HasDerivAt (fun s => (1 - lam) * normalizedSpatialAlignment K (z s)) 0 t := by
        simpa using hnS_d.const_mul (1 - lam)
      have h2 : HasDerivAt (fun s => lam * normalizedGaugeCurv (Ω s)) 0 t := by
        simpa using hnG_d.const_mul lam
      simpa using h1.fun_add h2
    have htrD_d : HasDerivAt (fun s => Matrix.trace (directSumDensity lam (gramMatrix (z s)) (gaugeGram (Ω s)))) 0 t := by
      have hfun : (fun s => Matrix.trace (directSumDensity lam (gramMatrix (z s)) (gaugeGram (Ω s)))) =
          fun s => (1 - lam) * ((1 / Matrix.trace (gramMatrix (z s))) * Matrix.trace (gramMatrix (z s))) +
            lam * ((1 / Matrix.trace (gaugeGram (Ω s))) * Matrix.trace (gaugeGram (Ω s))) :=
        funext fun s => trace_directSumDensity lam (gramMatrix (z s)) (gaugeGram (Ω s))
      rw [hfun]
      have hinvS : HasDerivAt (fun s => 1 / Matrix.trace (gramMatrix (z s))) 0 t := by
        simpa using (hasDerivAt_const t (1 : ℝ)).fun_div htrZ htrS.ne'
      have hinvG : HasDerivAt (fun s => 1 / Matrix.trace (gaugeGram (Ω s))) 0 t := by
        simpa using (hasDerivAt_const t (1 : ℝ)).fun_div htrΩ htrG.ne'
      have h1 : HasDerivAt (fun s => (1 - lam) * ((1 / Matrix.trace (gramMatrix (z s))) * Matrix.trace (gramMatrix (z s)))) 0 t := by
        simpa using (hinvS.fun_mul htrZ).const_mul (1 - lam)
      have h2 : HasDerivAt (fun s => lam * ((1 / Matrix.trace (gaugeGram (Ω s))) * Matrix.trace (gaugeGram (Ω s)))) 0 t := by
        simpa using (hinvG.fun_mul htrΩ).const_mul lam
      simpa using h1.fun_add h2
    have hfD_d : HasDerivAt (fun s => ZeroNNFrontier.frobSq (directSumDensity lam (gramMatrix (z s)) (gaugeGram (Ω s)))) 0 t := by
      have hfun : (fun s => ZeroNNFrontier.frobSq (directSumDensity lam (gramMatrix (z s)) (gaugeGram (Ω s)))) =
          fun s => (1 - lam) ^ 2 * ((1 / Matrix.trace (gramMatrix (z s))) ^ 2 * ZeroNNFrontier.frobSq (gramMatrix (z s))) +
            lam ^ 2 * ((1 / Matrix.trace (gaugeGram (Ω s))) ^ 2 * ZeroNNFrontier.frobSq (gaugeGram (Ω s))) :=
        funext fun s => frobSq_directSumDensity lam (gramMatrix (z s)) (gaugeGram (Ω s))
      rw [hfun]
      have hinvS2 : HasDerivAt (fun s => (1 / Matrix.trace (gramMatrix (z s))) ^ 2) 0 t := by
        simpa using ((hasDerivAt_const t (1 : ℝ)).fun_div htrZ htrS.ne').fun_pow 2
      have hinvG2 : HasDerivAt (fun s => (1 / Matrix.trace (gaugeGram (Ω s))) ^ 2) 0 t := by
        simpa using ((hasDerivAt_const t (1 : ℝ)).fun_div htrΩ htrG.ne').fun_pow 2
      have h1 : HasDerivAt (fun s => (1 - lam) ^ 2 * ((1 / Matrix.trace (gramMatrix (z s))) ^ 2 * ZeroNNFrontier.frobSq (gramMatrix (z s)))) 0 t := by
        simpa using (hinvS2.fun_mul hfrobZ).const_mul ((1 - lam) ^ 2)
      have h2 : HasDerivAt (fun s => lam ^ 2 * ((1 / Matrix.trace (gaugeGram (Ω s))) ^ 2 * ZeroNNFrontier.frobSq (gaugeGram (Ω s)))) 0 t := by
        simpa using (hinvG2.fun_mul hfrobΩ).const_mul (lam ^ 2)
      simpa using h1.fun_add h2
    have h6c_t := (thm6_c.2 (gramMatrix (z t)) (gaugeGram (Ω t)) htrS hfS htrG hfG).1 lam
    have hfD_pos : 0 < ZeroNNFrontier.frobSq (directSumDensity lam (gramMatrix (z t)) (gaugeGram (Ω t))) := by
      rw [frobSq_directSumDensity]
      by_cases hl0 : lam = 0
      · subst hl0; simp only [sub_zero, one_pow, zero_pow (by decide : 2 ≠ 0), zero_mul, add_zero, one_mul]
        positivity
      · have h1 : 0 ≤ (1 - lam) ^ 2 * ((1 / Matrix.trace (gramMatrix (z t))) ^ 2 * ZeroNNFrontier.frobSq (gramMatrix (z t))) := by positivity
        have h2 : 0 < lam ^ 2 * ((1 / Matrix.trace (gaugeGram (Ω t))) ^ 2 * ZeroNNFrontier.frobSq (gaugeGram (Ω t))) :=
          mul_pos (sq_pos_of_ne_zero hl0) (mul_pos (sq_pos_of_pos (div_pos zero_lt_one htrG)) hfG)
        linarith
    have hPRD_pos : 0 < participationRatio (directSumDensity lam (gramMatrix (z t)) (gaugeGram (Ω t))) := by
      unfold participationRatio; rw [h6c_t.1, one_pow]; exact div_pos zero_lt_one hfD_pos
    have hPRD_d : HasDerivAt (fun s => participationRatio (directSumDensity lam (gramMatrix (z s)) (gaugeGram (Ω s)))) 0 t := by
      unfold participationRatio
      have hnum : HasDerivAt (fun s => (Matrix.trace (directSumDensity lam (gramMatrix (z s)) (gaugeGram (Ω s)))) ^ 2) 0 t := by
        simpa using htrD_d.fun_pow 2
      simpa using hnum.fun_div hfD_d hfD_pos.ne'
    have hUni_d : HasDerivAt (fun s => unifiedCoherenceCapital p lam K (z s) (Ω s)) 0 t := by
      unfold unifiedCoherenceCapital capital
      have hrp : HasDerivAt (fun s => (participationRatio (directSumDensity lam (gramMatrix (z s)) (gaugeGram (Ω s)))) ^ p) 0 t := by
        simpa using hPRD_d.rpow_const (p := p) (Or.inl hPRD_pos.ne')
      simpa using hIu_d.fun_mul hrp
    -- Coupled sector sum derivative = 0
    have hPRS_d : HasDerivAt (fun s => participationRatio (gramMatrix (z s))) 0 t := (h1c.2.2.2 hfS).1
    have hPRS_pos : 0 < participationRatio (gramMatrix (z t)) := div_pos (sq_pos_of_pos htrS) hfS
    have hPRG_d : HasDerivAt (fun s => participationRatio (gaugeGram (Ω s))) 0 t := by
      unfold participationRatio
      have hnum : HasDerivAt (fun s => (Matrix.trace (gaugeGram (Ω s))) ^ 2) 0 t := by
        simpa using htrΩ.fun_pow 2
      simpa using hnum.fun_div hfrobΩ hfG.ne'
    have hPRG_pos : 0 < participationRatio (gaugeGram (Ω t)) := div_pos (sq_pos_of_pos htrG) hfG
    have hSum_d : HasDerivAt (fun s => coupledSectorSumCapital p γ K (z s) (Ω s)) 0 t := by
      unfold coupledSectorSumCapital normalizedSpatialCapital normalizedGaugeCapital capital
      have h1 : HasDerivAt (fun s => normalizedSpatialAlignment K (z s) * (participationRatio (gramMatrix (z s))) ^ p) 0 t := by
        have hrp : HasDerivAt (fun s => (participationRatio (gramMatrix (z s))) ^ p) 0 t := by
          simpa using hPRS_d.rpow_const (p := p) (Or.inl hPRS_pos.ne')
        simpa using hnS_d.fun_mul hrp
      have h2 : HasDerivAt (fun s => γ * (normalizedGaugeCurv (Ω s) * (participationRatio (gaugeGram (Ω s))) ^ p)) 0 t := by
        have hrp : HasDerivAt (fun s => (participationRatio (gaugeGram (Ω s))) ^ p) 0 t := by
          simpa using hPRG_d.rpow_const (p := p) (Or.inl hPRG_pos.ne')
        simpa using (hnG_d.fun_mul hrp).const_mul γ
      simpa [normalizedGaugeCurv] using h1.fun_add h2
    exact ⟨hUni_d, hSum_d⟩
  refine ⟨?_, h6e_ii, ?_⟩
  · intro N M D p lam K z Ω t
    dsimp only
    intro hI hρ
    unfold unifiedCoherenceCapital
    exact ⟨UniversalCoherence.capital_deriv_eq_production _ _ t hI hρ,
      UniversalCoherence.capital_deriv_nonneg_iff_legal _ _ t hI hρ⟩
  · dsimp only
    set z_w : Fin 3 → Fin 4 → ℝ := fun i => quatCoords (brokenTriState i)
    set A : Matrix (Fin 4) (Fin 4) ℝ := skewPlane 4 0 1
    set z_flow : ℝ → Fin 3 → Fin 4 → ℝ := fun s i k => z_w i k + s * (A *ᵥ z_w i) k
    set Ω_flow : ℝ → Fin 2 → Matrix (Fin 4) (Fin 4) ℝ :=
      fun s a => so3Pair4 a + s • (A * so3Pair4 a - so3Pair4 a * A)
    have hA : Aᵀ = -A := by
      ext i j; fin_cases i <;> fin_cases j <;> simp [A, skewPlane]
    have hAne : A ≠ 0 := by
      intro h
      have h01 := congr_fun (congr_fun h 0) 1
      simp [A, skewPlane] at h01
    have hz0 : z_flow 0 = z_w := by funext i k; simp [z_flow]
    have hΩ0 : Ω_flow 0 = so3Pair4 := by funext a; simp [Ω_flow]
    have hz_d : ∀ i k, HasDerivAt (fun s => z_flow s i k) ((A *ᵥ z_flow 0 i) k) 0 := by
      intro i k
      rw [hz0]
      have h1 : HasDerivAt (fun s : ℝ => z_w i k + s * (A *ᵥ z_w i) k) ((A *ᵥ z_w i) k) 0 := by
        simpa using ((hasDerivAt_id (0 : ℝ)).mul_const ((A *ᵥ z_w i) k)).const_add (z_w i k)
      exact h1
    have hΩ_d : ∀ a i j, HasDerivAt (fun s => Ω_flow s a i j)
        ((A * Ω_flow 0 a - Ω_flow 0 a * A) i j) 0 := by
      intro a i j
      rw [hΩ0]
      have h1 : HasDerivAt (fun s : ℝ => so3Pair4 a i j + s * (A * so3Pair4 a - so3Pair4 a * A) i j)
          ((A * so3Pair4 a - so3Pair4 a * A) i j) 0 := by
        simpa using ((hasDerivAt_id (0 : ℝ)).mul_const ((A * so3Pair4 a - so3Pair4 a * A) i j)).const_add
          (so3Pair4 a i j)
      simpa [Ω_flow, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul] using h1
    have h2c := frustrated_su2_holonomy_ceiling_and_pure_imaginary_witness.2.2
    rcases h2c with ⟨_, _, _, _, _, hGb, _, _, _⟩
    have h3e := gaugeSector_coherenceCapital_nonabelian_separation.2.2.2.2.2
    have hGs : gaugeGram so3Pair4 = 1 := h3e.2.1
    have htrZ : 0 < Matrix.trace (gramMatrix (z_flow 0)) := by
      rw [hz0, hGb]; simp [Matrix.trace]
    have hfZ : 0 < ZeroNNFrontier.frobSq (gramMatrix (z_flow 0)) := by
      rw [hz0, hGb]; unfold ZeroNNFrontier.frobSq; simp [Matrix.one_apply]
    have htrG : 0 < Matrix.trace (gaugeGram (Ω_flow 0)) := by
      rw [hΩ0, hGs]; simp [Matrix.trace]
    have hfG : 0 < ZeroNNFrontier.frobSq (gaugeGram (Ω_flow 0)) := by
      rw [hΩ0, hGs]; unfold ZeroNNFrontier.frobSq; simp [Matrix.one_apply]
    refine ⟨hA, hAne, fun p lam γ => h6e_ii p lam γ 1 A hA z_flow Ω_flow 0 hz_d hΩ_d htrZ hfZ htrG hfG⟩

/-- **THEOREM 6 (ROOTED VIA `(6a)`'s UNTWISTED SLICE TO `MotherSpine.su2TwistedEnergy` & `SpineSU2.su2Energy`):**
Unified Space ⊕ Gauge Density-Matrix Coherence Capital, Conditional Intelligence Flux Bridge
& Joint Jacobi-Noether Boundary:
1. **(6a) Exact Reductions & Spine Rooting:** Whenever `tr ≠ 0, frobSq ≠ 0` on the active block,
   `lam = 0` recovers `normalizedSpatialCapital` and `lam = 1` recovers `normalizedGaugeCapital`;
   on unit quaternions (`0 < N`), `normalizedSpatialCapital` bridges directly to
   `MotherSpine.su2TwistedEnergy` and `SpineSU2.su2Energy`.
2. **(6b) Joint `O(D)` & Dual `(c₁, c₂)` Scale Invariance:** Simultaneous `(z ↦ Q z, Ω ↦ Q Ω Qᵀ)`
   and independent positive rescaling `(z ↦ c₁ z, Ω ↦ c₂ Ω)` leave `directSumDensity`,
   `unifiedInteraction`, `unifiedCoherenceCapital`, and `coupledSectorSumCapital` invariant.
3. **(6c) PSD Density Matrix (`lam ∈ [0, 1]`) & Exact Additive Dimensionality Law:** Both
   `gramMatrix z` and `directSumDensity lam (gramMatrix z) (gaugeGram Ω)` are `PosSemidef` for all
   `lam ∈ [0, 1]` (hence unit-trace PSD density matrices under `0 < tr, 0 < frobSq` on both blocks);
   and for arbitrary positive-trace/positive-`frobSq` blocks and all `lam : ℝ`, `tr(ρ_total) = 1`,
   `PR(ρ_total) = 1 / ((1 - lam)² / P_S + lam² / P_G) ≤ P_S + P_G`, with equality iff
   `lam = P_G / (P_S + P_G) ∈ (0, 1)` (strictly beating both `P_S` and `P_G`).
4. **(6d) Concrete Non-Abelian Dominance & Zero-Free-Riding Witness (`K = 1`):** Pairing `brokenTriState`
   (`P_S = 3`, `K = 1`) with `so3Pair4` (`P_G = 2`) vs `cartanPair4` (`P_G = 2`): `PR(ρ_total(2/5)) = 5`,
   `unifiedCoherenceCapital` strictly separates `so(3)` over Cartan for all `lam ∈ (0, 1)`, and
   `coupledSectorSumCapital` has exact zero free-riding (Cartan adds `0`, `so(3)` adds `> 0`).
5. **(6e) Conditional Intelligence Flux Bridge (`I := dC/dt`, `0 ≤ I ↔ CapitalLegalAt`), Joint
   Jacobi-Noether Boundary (`I = 0`), & Concrete Tangent-Line Witness:** Connects `deriv (unifiedCoherenceCapital ...)`
   to `Capital.capital_deriv` and `UniversalCoherence.CapitalLegalAt` (conditional product-rule
   algebra; no unified dynamical ascent law proved here), proves via the matrix Jacobi identity that
   on the nondegenerate locus (`0 < tr` and `0 < frobSq` for both Gram blocks at `t`), simultaneous
   skew-symmetric motion `(ż = A z, Ω̇ = [A, Ω])` (`Aᵀ = -A`) preserves both unified capitals
   identically (`I = 0`), and instantiates `(6e-ii)` concretely via tangent lines at `t = 0, D = 4`
   (`A = skewPlane 4 0 1 ≠ 0`). -/
theorem unified_space_gauge_density_coherence_capital_and_intelligence_flux :
    -- (6a) Exact sector reductions (lam = 0 -> Space, lam = 1 -> Gauge) & MotherSpine / SpineSU2 bridge
    ((∀ {N M D : ℕ} (p : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
        (z : Fin N → Fin D → ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ),
        Matrix.trace (gramMatrix z) ≠ 0 →
        ZeroNNFrontier.frobSq (gramMatrix z) ≠ 0 →
        participationRatio (directSumDensity 0 (gramMatrix z) (gaugeGram Ω)) =
          participationRatio (gramMatrix z) ∧
        unifiedCoherenceCapital p 0 K z Ω = normalizedSpatialCapital p K z) ∧
     (∀ {N M D : ℕ} (p : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
        (z : Fin N → Fin D → ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ),
        Matrix.trace (gaugeGram Ω) ≠ 0 →
        ZeroNNFrontier.frobSq (gaugeGram Ω) ≠ 0 →
        participationRatio (directSumDensity 1 (gramMatrix z) (gaugeGram Ω)) =
          participationRatio (gaugeGram Ω) ∧
        unifiedCoherenceCapital p 1 K z Ω = normalizedGaugeCapital p Ω) ∧
     (∀ {N : ℕ} (p : ℝ) (K : Coupling (Fin N)) (q : Fin N → ℍ)
        (hq : ∀ i, Quaternion.normSq (q i) = 1)
        (hr₁ : ∀ _ _ : Fin N, Quaternion.normSq (1 : ℍ) = 1),
        0 < N →
        normalizedSpatialCapital p (Matrix.of fun i j => Kr K i j) (fun i => quatCoords (q i)) =
          (1 / (N : ℝ)) * su2TwistedCoherenceCapital p K (fun _ _ => 1) hr₁ q hq ∧
        normalizedSpatialCapital p (Matrix.of fun i j => Kr K i j) (fun i => quatCoords (q i)) =
          (1 / (N : ℝ)) * capital (-(1 / 2 : ℝ) * SpineSU2.su2Energy K (su2UnitStateOfQuat q hq))
            ((participationRatio (gramMatrix (fun i => quatCoords (q i)))) ^ p))) ∧
    -- (6b) Joint O(D) gauge invariance & independent positive (c₁, c₂) scale invariance
    ((∀ {N M D : ℕ} (p lam γ : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
        (Q : Matrix (Fin D) (Fin D) ℝ), IsOrthogonal Q →
        ∀ (z : Fin N → Fin D → ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ),
          let z' : Fin N → Fin D → ℝ := fun i => Q *ᵥ z i
          let Ω' : Fin M → Matrix (Fin D) (Fin D) ℝ := fun a => Q * Ω a * Qᵀ
          directSumDensity lam (gramMatrix z') (gaugeGram Ω') =
            directSumDensity lam (gramMatrix z) (gaugeGram Ω) ∧
          unifiedInteraction lam K z' Ω' = unifiedInteraction lam K z Ω ∧
          unifiedCoherenceCapital p lam K z' Ω' = unifiedCoherenceCapital p lam K z Ω ∧
          coupledSectorSumCapital p γ K z' Ω' = coupledSectorSumCapital p γ K z Ω) ∧
     (∀ {N M D : ℕ} (p lam γ c₁ c₂ : ℝ), 0 < c₁ → 0 < c₂ →
        ∀ (K : Matrix (Fin N) (Fin N) ℝ)
          (z : Fin N → Fin D → ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ),
          let z' : Fin N → Fin D → ℝ := fun i k => c₁ * z i k
          let Ω' : Fin M → Matrix (Fin D) (Fin D) ℝ := fun a => c₂ • Ω a
          directSumDensity lam (gramMatrix z') (gaugeGram Ω') =
            directSumDensity lam (gramMatrix z) (gaugeGram Ω) ∧
          unifiedInteraction lam K z' Ω' = unifiedInteraction lam K z Ω ∧
          unifiedCoherenceCapital p lam K z' Ω' = unifiedCoherenceCapital p lam K z Ω ∧
          coupledSectorSumCapital p γ K z' Ω' = coupledSectorSumCapital p γ K z Ω)) ∧
    -- (6c) PSD density matrix (lam ∈ [0, 1]) & additive dimensionality ceiling (all lam : ℝ)
    ((∀ {N M D : ℕ} (lam : ℝ) (z : Fin N → Fin D → ℝ) (Ω : Fin M → Matrix (Fin D) (Fin D) ℝ),
        0 ≤ lam → lam ≤ 1 →
        (gramMatrix z).PosSemidef ∧
        (directSumDensity lam (gramMatrix z) (gaugeGram Ω)).PosSemidef) ∧
     (∀ {N M : ℕ} (G_S : Matrix (Fin N) (Fin N) ℝ) (G_G : Matrix (Fin M) (Fin M) ℝ),
        0 < Matrix.trace G_S → 0 < ZeroNNFrontier.frobSq G_S →
        0 < Matrix.trace G_G → 0 < ZeroNNFrontier.frobSq G_G →
        let P_S := participationRatio G_S
        let P_G := participationRatio G_G
        (∀ lam : ℝ,
          Matrix.trace (directSumDensity lam G_S G_G) = 1 ∧
          participationRatio (directSumDensity lam G_S G_G) =
            1 / ((1 - lam) ^ 2 / P_S + lam ^ 2 / P_G) ∧
          participationRatio (directSumDensity lam G_S G_G) ≤ P_S + P_G ∧
          (participationRatio (directSumDensity lam G_S G_G) = P_S + P_G ↔
            lam = P_G / (P_S + P_G))) ∧
        (let lamStar := P_G / (P_S + P_G)
         0 < lamStar ∧ lamStar < 1 ∧
         participationRatio (directSumDensity lamStar G_S G_G) = P_S + P_G ∧
         P_S < participationRatio (directSumDensity lamStar G_S G_G) ∧
         P_G < participationRatio (directSumDensity lamStar G_S G_G)))) ∧
    -- (6d) Concrete D=4 non-Abelian dominance & zero-free-riding witness
    (let z_w : Fin 3 → Fin 4 → ℝ := fun i => quatCoords (brokenTriState i)
     participationRatio (directSumDensity (2 / 5 : ℝ) (gramMatrix z_w) (gaugeGram so3Pair4)) = 5 ∧
     (∀ (p lam : ℝ), 0 < lam → lam < 1 →
       unifiedCoherenceCapital p lam 1 z_w cartanPair4 <
         unifiedCoherenceCapital p lam 1 z_w so3Pair4) ∧
     (∀ (p γ : ℝ), 0 < γ →
       coupledSectorSumCapital p γ 1 z_w cartanPair4 = normalizedSpatialCapital p 1 z_w ∧
       normalizedSpatialCapital p 1 z_w < coupledSectorSumCapital p γ 1 z_w so3Pair4)) ∧
    -- (6e) Conditional Intelligence Flux bridge, Joint Jacobi-Noether boundary (I = 0), & D = 4 witness
    ((∀ {N M D : ℕ} (p lam : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
        (z : ℝ → Fin N → Fin D → ℝ) (Ω : ℝ → Fin M → Matrix (Fin D) (Fin D) ℝ) (t : ℝ),
        let Iu : ℝ → ℝ := fun s => unifiedInteraction lam K (z s) (Ω s)
        let ρu : ℝ → ℝ := fun s => (participationRatio (directSumDensity lam (gramMatrix (z s)) (gaugeGram (Ω s)))) ^ p
        DifferentiableAt ℝ Iu t → DifferentiableAt ℝ ρu t →
        deriv (fun s => unifiedCoherenceCapital p lam K (z s) (Ω s)) t =
          UniversalCoherence.capitalProduction Iu ρu t ∧
        (0 ≤ deriv (fun s => unifiedCoherenceCapital p lam K (z s) (Ω s)) t ↔
          UniversalCoherence.CapitalLegalAt Iu ρu t)) ∧
     (∀ {N M D : ℕ} (p lam γ : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
        (A : Matrix (Fin D) (Fin D) ℝ), Aᵀ = -A →
        ∀ (z : ℝ → Fin N → Fin D → ℝ) (Ω : ℝ → Fin M → Matrix (Fin D) (Fin D) ℝ) (t : ℝ),
          (∀ i k, HasDerivAt (fun s => z s i k) ((A *ᵥ z t i) k) t) →
          (∀ a i j, HasDerivAt (fun s => Ω s a i j) ((A * Ω t a - Ω t a * A) i j) t) →
          0 < Matrix.trace (gramMatrix (z t)) →
          0 < ZeroNNFrontier.frobSq (gramMatrix (z t)) →
          0 < Matrix.trace (gaugeGram (Ω t)) →
          0 < ZeroNNFrontier.frobSq (gaugeGram (Ω t)) →
          HasDerivAt (fun s => unifiedCoherenceCapital p lam K (z s) (Ω s)) 0 t ∧
          HasDerivAt (fun s => coupledSectorSumCapital p γ K (z s) (Ω s)) 0 t) ∧
     (let z_w : Fin 3 → Fin 4 → ℝ := fun i => quatCoords (brokenTriState i)
      let A : Matrix (Fin 4) (Fin 4) ℝ := skewPlane 4 0 1
      let z_flow : ℝ → Fin 3 → Fin 4 → ℝ := fun s i k => z_w i k + s * (A *ᵥ z_w i) k
      let Ω_flow : ℝ → Fin 2 → Matrix (Fin 4) (Fin 4) ℝ :=
        fun s a => so3Pair4 a + s • (A * so3Pair4 a - so3Pair4 a * A)
      Aᵀ = -A ∧ A ≠ 0 ∧
      (∀ (p lam γ : ℝ),
        HasDerivAt (fun s => unifiedCoherenceCapital p lam 1 (z_flow s) (Ω_flow s)) 0 0 ∧
        HasDerivAt (fun s => coupledSectorSumCapital p γ 1 (z_flow s) (Ω_flow s)) 0 0))) :=
  ⟨thm6_a, thm6_b, thm6_c, thm6_d, thm6_e⟩

/-! ## Registered Rung-0 NodeMeta Entries -/

section RegisteredNodes

def node_coherenceCapital_gauge_invariance_and_metriplectic_split : NodeMeta :=
  { decl := ``coherenceCapital_gauge_invariance_and_metriplectic_split,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "UNIFIED SPACE-TRAJECTORY GAUGE INVARIANCE, NOETHER CONSERVATION, METRIPLECTIC SPLIT & INTELLIGENCE FLUX: proves global O(D) invariance of spectralCoherenceCapital; local SU(2) gauge invariance of MotherSpine-rooted su2TwistedAlignment, global SU(2) invariance of su2TwistedCoherenceCapital, and exact untwisted r ≡ 1 bridge to SpineSU2.su2Energy and Euclidean spectralCoherenceCapital; exact Noether conservation (d‖z_i‖²/dt = d⟨z_i,z_j⟩/dt = dI_φ/dt = 0, and whenever 0 < frobSq G, dPR/dt = dC_p/dt = 0) along skew-symmetric gauge transport ż_i = Ω z_i (Ωᵀ = -Ω); exact Metriplectic Split along ż_i = η • capSphericalGrad + Ω z_i (Kᵀ = K, Ωᵀ = -Ω, 0 < N, unit sphere, 0 < I_φ) giving zero gauge leakage in every Gram derivative, exact sphere tangency, d/dt log C_p = η ∑ ‖g_i‖², 0 < C_p, and direct Intelligence Flux dC_p/dt = η C_p ∑ ‖g_i‖² ≥ 0 (0 ≤ η; for 0 < η, > 0 iff off spherical stationary points ∃ i, g_i ≠ 0), plus concrete N = D = 2 strict-ascent witness",
    paper := "Foundation/Rung0_Substrate/GaugeCoherenceCapitalAndMetriplecticDynamics.lean (Module 25, Part 1)" }

def node_frustrated_su2_holonomy_ceiling_and_pure_imaginary_witness : NodeMeta :=
  { decl := ``frustrated_su2_holonomy_ceiling_and_pure_imaginary_witness,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "FRUSTRATED SU(2) PLAQUETTE HOLONOMY CEILING & PURE-IMAGINARY CURVED WITNESS: proves gauge-invariantly on any 3-site SU(2) plaquette (r₀₁, r₁₂, r₂₀) with Wilson holonomy W = r₀₁ r₁₂ r₂₀ that ⟪q₀,r₀₁q₁⟫ + ⟪q₁,r₁₂q₂⟫ + ⟪q₂,r₂₀q₀⟫ ≤ 3 - (1 - W.re)/3 (< 3 whenever W ≠ 1) and full saturation holds iff W = 1; roots this via su2TwistedAlignment triCoupling (MotherSpine.su2TwistedEnergy) for every reciprocal unit 3-site connection (≤ 6 - (2/3)(1 - W.re), attaining 6 iff W = 1); and on the reciprocal pure-imaginary curved witness (i, j, k) (W = -1, off-diagonal r_{ij}.re = 0) proves uniform coordinate states (u, u, u) have PR = 1, alignment = 0, and C_p = 0 (an off-diagonal zero-real-part gauge property), while ![1, -i, -k] attains G = 1, PR = 3, alignment = 2 > 0, and C_p = 2·3^p > 0",
    paper := "Foundation/Rung0_Substrate/GaugeCoherenceCapitalAndMetriplecticDynamics.lean (Module 25, Part 2)" }

def node_gaugeSector_coherenceCapital_nonabelian_separation : NodeMeta :=
  { decl := ``gaugeSector_coherenceCapital_nonabelian_separation,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "GAUGE-SECTOR COHERENCE CAPITAL ON so(D) & NON-ABELIAN CURVATURE SEPARATION: defines gaugeGram, Yang-Mills commutator curvature gaugeCurvature, gaugeCoherenceCapital, and scale-invariant normalizedGaugeCapital; proves exact adjoint O(D) invariance, PSD & nonnegativity of curvature, gaugeCoherenceCapital, and normalizedGaugeCapital, exact vanishing of all three on every commuting (Cartan torus) or rank-1 single-axis family, exact positive c-scale invariance of PR and normalizedGaugeCapital, and norm-matched D = 4, M = 2 separation between non-Abelian so(3) ⊂ so(4) (gaugeGram = I₂, PR = 2, F = 2, C_p = 2·2^p > 0, Ĉ_p = (1/2)·2^p > 0) and commuting Cartan torus so(2) ⊕ so(2) ⊂ so(4) (identical gaugeGram = I₂, PR = 2, yet F = C_p = Ĉ_p = 0)",
    paper := "Foundation/Rung0_Substrate/GaugeCoherenceCapitalAndMetriplecticDynamics.lean (Module 25, Part 3)" }

def node_filler_transparency_and_subspace_factored_gauge_fold : NodeMeta :=
  { decl := ``filler_transparency_and_subspace_factored_gauge_fold,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "FILLER-TRANSPARENCY & SUBSPACE-FACTORED ASSOCIATIVE GAUGE FOLDING: proves exact trailing filler-transparency of the orthogonal factor .R on GaugeFoldState ((gaugeFoldComp f s).R = s.R ↔ f.R = 1 for orthogonal s.R, plus finite list .R invariance under foldTrailing); constructs blockDiagIdRot D₁ D₂ Q := I_{D₁} ⊕ Q and proves O(D₂) orthogonality preservation, monoid homomorphism, strict base/radar invariance, isometric fiber transport, additive base-plus-fiber inner-product splitting, and a concrete det = 1 non-Abelian SO(3) fiber witness (D₁ = 1, D₂ = 3) with non-commuting I₁ ⊕ rot01_3 and I₁ ⊕ rot12_3 fixing the base slot",
    paper := "Foundation/Rung0_Substrate/GaugeCoherenceCapitalAndMetriplecticDynamics.lean (Module 25, Part 4)" }

def node_balanced_routing_stationarity_bilinear_saddle_and_collision_dilution : NodeMeta :=
  { decl := ``balanced_routing_stationarity_bilinear_saddle_and_collision_dilution,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CONTENT-ADDRESSED SOFTMAX ROUTING STATIONARITY, BILINEAR SADDLE & COLLISION-DILUTION LAW: proves exact uniform-routing logit derivative (1/M)⟨v̄ - y, v_k - v̄⟩ (0 < M); proves query-independent balanced-batch stationarity and exact bias-variance global minimality of uniform routing under ∑ y_q = Q·v̄; proves a concrete 2×2 query-dependent bilinear routing strict saddle (zero first partials at (0,0) with bilinearSaddleLoss t t < 1/2 < bilinearSaddleLoss t (-t) for all t ≠ 0); proves colliding blocks sharing cStar receive identical nonpositive gradients -(1/M)‖y - v̄‖² ≤ 0 (strictly < 0 whenever ∃ b', lbl b' ≠ cStar), whereas injective labels (2 ≤ M, M ≤ C) give -(M-1)/M² < 0 on bStar and +1/M² > 0 on every wrong block, with concrete (M=4,C=2) and (M=3,C=3) witnesses",
    paper := "Foundation/Rung0_Substrate/GaugeCoherenceCapitalAndMetriplecticDynamics.lean (Module 25, Part 5)" }

def node_unified_space_gauge_density_coherence_capital_and_intelligence_flux : NodeMeta :=
  { decl := ``unified_space_gauge_density_coherence_capital_and_intelligence_flux,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "UNIFIED SPACE ⊕ GAUGE DENSITY-MATRIX COHERENCE CAPITAL, CONDITIONAL INTELLIGENCE FLUX BRIDGE & JACOBI-NOETHER BOUNDARY: constructs directSumDensity lam G_S G_G = ((1-lam)ρ_S) ⊕ (lam·ρ_G), unifiedInteraction, unifiedCoherenceCapital, and zero-free-riding coupledSectorSumCapital; proves (6a) exact reductions lam=0 -> Space and lam=1 -> Gauge (under tr ≠ 0, frobSq ≠ 0) plus untwisted unit-quaternion bridge to MotherSpine.su2TwistedEnergy and SpineSU2.su2Energy; (6b) joint O(D) and independent positive (c₁, c₂) scale invariance; (6c) PosSemidef of gramMatrix and directSumDensity on lam ∈ [0,1] (unit-trace PSD density matrix under 0 < tr, 0 < frobSq on both blocks) and additive dimensionality ceiling PR(ρ_total) = 1/((1-lam)²/P_S + lam²/P_G) ≤ P_S + P_G (all lam : ℝ) with unique strict optimum lam* = P_G/(P_S+P_G) ∈ (0,1); (6d) D=4, K=1 non-Abelian dominance witness (PR=5 at lam*=2/5, so(3) > Cartan for all lam ∈ (0,1), exact zero free-riding for coupledSectorSumCapital); (6e) conditional product-rule equivalence 0 ≤ deriv (unifiedCoherenceCapital ...) t ↔ UniversalCoherence.CapitalLegalAt (conditional algebra; no unified dynamical ascent law inferred), plus on the nondegenerate locus (0 < tr, 0 < frobSq for both Gram blocks at t) matrix Jacobi-Noether zero-flux conservation (I = 0) under simultaneous skew-symmetric transport (ż = Az, Ω̇ = [A, Ω]) with concrete D=4 tangent-line witness (A = skewPlane 4 0 1 ≠ 0)",
    paper := "Foundation/Rung0_Substrate/GaugeCoherenceCapitalAndMetriplecticDynamics.lean (Module 25, Part 6)" }

end RegisteredNodes

end

end Foundation.Rung0.GaugeCoherenceCapitalAndMetriplecticDynamics
