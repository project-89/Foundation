/-
Rung 0 (substrate) — UNIFICATION OF SPECTRAL COHERENCE CAPITAL AND OPEN/FREE COHERENCE CAPITAL:
THREE-TERM SPECTRAL-FREE CAPITAL, GRAM RÉNYI-2 ENTROPY & O(D)-EQUIVARIANT NEMATIC REPULSION,
COUPLED LIVING-LATTICE JOINT ASCENT, BATH-AUGMENTED GENERIC LIFTS & DRIVEN WORK BALANCE,
CONNECTED LIVING 4-RING NON-COLLAPSING COEXISTENCE, AND HONEST TRADE-OFF / DIVERGENCE LAWS.

Unifies Foundation's two previously separate coherence-capital formalisms:
  - **Spectral Coherence Capital** (`CoherenceCapitalPlatonicLohe.lean`,
    `HankelRealizationEntanglement.lean`): `C_p(K, z) = I_φ(K, z) · PR(G(z))^p`,
    where `log PR(G(z)) = S₂(ρ_gram(z)) = -log Tr(ρ_gram(z)²)`;
  - **Open / Free Coherence Capital** (`JointCoherenceAscent.lean`, `SpineCoherenceAscent.lean`,
    `ThermalJointCoherenceAscent.lean`, `LivingLLGGyrotropicCoherence.lean`,
    `MaxwellMetriplecticCore.lean`): `F(z, k) = I_φ(z, k) - ∑_e U_r(k_e)` under living
    `Spine.clr` / `vecProfileClr` dynamical bond adaptation (bonds evolve dynamically rather than
    being frozen to zero drift by fiat, while naturally vanishing at living fixed points; note
    `S¹` uses `clrCost` anchored at `k = 1` whereas `S²` uses `profileCost0` anchored at `k = 0`,
    which differ by the finite constant `profileCost0 r0Profile r 1` per bond).

WHAT IS PROVEN (7 registered Rung-0 headline theorems with 1-to-1 `NodeMeta` declarations:
2 `.mathematics` (`standalone_mathematics`) + 5 `.rooted` (`spine_law_strict`); zero `sorry`,
zero `admit`, zero `native_decide`, standard Lean axioms `[propext, Classical.choice, Quot.sound]`):

1. **`gram_density_renyi2_hankel_bridge_and_od_equivariance`** (`.mathematics`):
   - Proves for `0 < n` and unit-sphere oscillators `z : Fin n → Fin D → ℝ` that
     `gramDensity z = (1/n) • G(z)` and `nematicCov z` are PSD with trace `1`, share exact purity
     `Tr(ρ_gram²) = Tr(C_z²) = ‖C_z‖_F² = PR(G(z))⁻¹ > 0` and exact Rényi-2 entropy
     `S₂(ρ_gram) = S₂(C_z) = log PR(G(z)) ∈ [0, min(log n, log D)]`, with
     `S₂ = 0 ↔ ∀ i j, z i = z j ∨ z i = -z j`.
   - Connects `gramDensity (condAmp P)` and `nematicCov (condAmp P)` identically to
     `HankelRealizationEntanglement.rhoPast` / `rhoFut` at uniform prior `1/n` (algebraically for
     all nonnegative `P`; normalized density-matrix interpretation applies when rows are stochastic
     `∑_v P u v = 1`).
   - Proves exact sitewise ambient `HasDerivAt` of `T_spec * log PR(G(z))`, exact radial
     cancellation on tangent directions yielding the repulsive nematic Lohe tangent force
     `tangentProjVec (z i₀) (specFreeField g T_spec 0 z k i₀) =
      -2 • tangentProjVec (z i₀) (nematicAmbientGrad (symBondWeightMat g k) (sfNematicGamma T_spec z) z i₀)`
     (matching `SpectralLoheNystromDuality.nematicLohe_sitewise_directional_deriv` on the
     symmetric matrix `symBondWeightMat g k`), and exact coincidence with
     `CoherenceCapitalPlatonicLohe.selfTuningGamma` at `T_spec = p · I_φ`.
   - Proves global `O(D)` equivariance (`Qᵀ Q = 1`) of `gramDensity`, `renyi2Entropy`,
     `spectralRepulsionField`, and `tangentProjVec`, with an explicit `det = -1` reflection witness.

2. **`spectral_free_capital_limits_spine_rooting_and_thermal_separation`** (`.rooted`,
   `spine_law_strict`):
   - Exact `T_spec = 0` reductions of `phaseSpectralFreeCap` to `JointCoherenceAscent.freeCapital`
     and `-Spine.energy - ∑ clrCost`, and of `s2SpectralFreeCap` to `s2NetworkFreeCap`
     (`SpineSU2.su2Energy`), together with the alignment-term embedding
     `alignmentObservable (bondWeightMat g k) z = -MotherPrimitive.motherEnergy` via rank-1 matrix
     embedding (maintenance `- clrMaintenance` remains in the full capital).
   - Exact algebraic and log-scale bridges linking `spectralCoherenceCapital`,
     `phaseSpectralFreeCap`, `JointCoherenceAscent.freeCapital`, and `S₂(ρ_gram)`.
   - Exact `ThermalJointCoherenceAscent.thermalCapital` algebraic average decomposition for any
     weights summing to `1` (interpretable as expected `freeCapital` plus Shannon configuration
     entropy `T · S_Sh[q]` when `q` is a probability distribution), together with a two-way
     strict separation proving neither entropy subsumes the other: a deterministic orthogonal
     2-oscillator state has `S_Sh = 0 < log 2 = S₂(ρ_gram)`, while a uniform mixture of two
     distinct uniform consensus states has `S₂(ρ_gram(ω)) = 0 < log 2 = S_Sh[q]`.

3. **`coupled_living_spectral_free_coherence_ascent`** (`.rooted`, `spine_law_strict`):
   - Exact `HasDerivAt` monotone ascent of `phaseSpectralFreeCap` along any differentiable
     trajectory `(φ(s), k(s))` with `0 ≤ η`, `0 < r`, `∀ e, 0 < k t e`, matching the coupled `S¹`
     phase flow (`Spine.phaseDrift + specPhaseRepulsion`) and living `Spine.clr` bond law at `t`:
     `d/dt phaseSpectralFreeCap = ∑_i φ̇_i² + ∑_e η R₀(k_e) (U'_r(k_e) - cos Δφ_e)² ≥ 0`.
   - Exact `HasDerivAt` monotone ascent of `s2SpectralFreeCap` along any differentiable unit-sphere
     trajectory `(x(s), k(s))` with `0 < r`, `0 ≤ α`, `∀ e, 0 ≤ η e`, `∀ e, 0 < k t e`, matching
     coupled 3D gyrotropic Living LLG (`llgRHS` around `specFreeField`) and living `vecProfileClr`
     (`r0Profile` or `gwwProfile`) at `t`, showing exact zero gyrotropic precession cost and
     recovering the pure gradient rate `∑_i ‖ẋ_i‖² + ∑_e η_e P.R(k_e) (U'_{P,r}(k_e) - c_e)² ≥ 0`
     whenever `γ = 0` and `α = 1` (for any constant `h`).

4. **`spectral_free_bath_generic_lift_and_driven_work_balance`** (`.rooted`, `spine_law_strict`):
   - Split-entropy dissipative bath-augmented GENERIC instantiation (`L = 0`,
     `H_sys = -s2NetworkFreeCap`, `S_int = S₂(ρ_gram)`, `T = T_spec > 0`, `0 < r`, `0 ≤ α`,
     `∀ e, 0 ≤ η e`, `∀ e, 0 < k t e`) inside `MaxwellMetriplecticCore`'s `(bathL, bathM,
     bathGradE, bathGradS)`: exact skew/symm/PSD, `M̂ ∇E = 0`, `L̂ ∇S = 0`, projected bath velocity
     `u̇_B = d(s2NetworkFreeCap)/dt`, First Law `d(-s2NetworkFreeCap + u_B)/dt = 0`, Second Law
     `d(S₂ + u_B / T_spec)/dt = T_spec⁻¹ rate ≥ 0`, and `d(s2SpectralFreeCap)/dt = rate ≥ 0`.
   - Gyrotropic precessing bath-augmented GENERIC instantiation (`L = llgClrSysL γ x`,
     `H_eff = -s2SpectralFreeCap`, `S_int = 0`, `T_spec > 0`, `0 < r`, `0 ≤ α`, `∀ e, 0 ≤ η e`,
     `∀ e, 0 < k t e`) with exact degeneracy, projected velocity `(llgRHS, vecProfileClr, +rate)`,
     First and Second Laws.
   - Full driven external-work balance on `s2SpectralFreeCap` (for arbitrary `T_spec : ℝ`, `0 < r`,
     `0 ≤ α`, `∀ e, 0 ≤ η e`, and interval-wide positive bonds `∀ τ ∈ Set.Icc a b, ∀ e, 0 < k τ e`)
     under time-varying external field `h(t)` and external velocity `v_ext(t)`, yielding
     smooth-interval compensated monotonicity `MonotoneOn (s2SpectralFreeCap - W) (Set.Icc a b)`.

5. **`gyrotropic_spectral_entropy_degeneracy_obstruction`** (`.mathematics`):
   - Explicit unit-sphere witness `x_obs = (![1, 0, 0], ![3/5, 4/5, 0])` proving
     `llgClrSysL (fun _ => 1) x_obs *ᵥ specEntropyGrad x_obs ≠ 0`,
     `bathL (llgClrSysL (fun _ => 1) x_obs) *ᵥ bathGradS (specEntropyGrad x_obs) T_spec ≠ 0`
     for all `T_spec > 0`, AND for all `T_spec ≠ 0` the naive split-entropy precessing velocity
     differs from the true gyrotropic `specFreeGradF` velocity by the exact nonzero defect
     `T_spec • (llgClrSysL (fun _ => 1) x_obs *ᵥ specEntropyGrad x_obs) ≠ 0`. This refutes
     universal validity of the split-entropy lift `(H_sys = -F_net, S_int = S₂)` for the
     gyrotropic operator `L = llgClrSysL` (though `L ∇S₂ = 0` can still hold at special symmetric
     states such as consensus); Node 4's effective-energy lift (`H_eff = -s2SpectralFreeCap`,
     `S_int = 0`) is a demonstrated working realization (no uniqueness of lifts is claimed).

6. **`non_collapsing_living_coexistence_theorem`** (`.rooted`, `spine_law_strict`):
   - Proves that at `T_spec = 0`, `h = 0`, and `r > 4`, there is a unique positive slope-one
     supercritical living consensus bond `k_cons* > 0` (`clrCostSlope r k_cons* = 1`, hence
     `Spine.clr η r⁻¹ 0 k_cons* = 0` for all `η`), and every uniform consensus state
     (`x_cons ≡ u₀`, `PR = 1`, `S₂ = 0`) with `k ≡ k_cons*` attains the global maximum of
     `s2SpectralFreeCap r0Profile g r 0 0` over all unit configurations and all positive bond
     vectors `k ∈ (0, ∞)^m`.
   - On the connected 4-oscillator living ring `c4Graph : BondGraph 4 4` at `h = 0`, proves for
     EVERY `r > 12` and EVERY `T_spec > 2 * k_cons*` (a sufficient local-cone threshold, not the
     global transition point where uniform consensus first ceases to be optimal):
     (i) `s2SpectralFreeCap r0Profile c4Graph r T_spec 0 (c4Cone u) _ (fun _ => k)` equals the
     explicit reduced objective `4 k u - 4 profileCost0 r0Profile r k + T_spec log(2/(1-2u+3u²))`
     for all `u ∈ [0, 1]` and `k > 0`, and at `k = k_cons*`, `u = 1` its derivative is strictly
     negative (`4 k_cons* - 2 T_spec < 0`), so uniform consensus is not a local maximum along the
     cone (cone openings sufficiently close to consensus strictly increase `s2SpectralFreeCap`);
     (ii) maximizing over the symmetric cone with uniform bonds yields an exact coupled living
     non-collapsed full-3D stationary point `(x*, k*)` on `(S²)⁴ × (0, ∞)⁴` where ALL 4 living
     `Spine.clr` bonds are strictly supercritical, positive, and zero-drift (`k* > 0`), ALL 4 full
     3D spatial tangent forces vanish identically, spectral diversity is strictly non-collapsed
     (`1 < PR(G(x*)) < 3`, `0 < S₂(ρ_gram(x*)) < log 3`), and `s2SpectralFreeCap` strictly exceeds
     EVERY uniform consensus state (`x_cons ≡ u₀`) for ALL positive bond vectors `k ∈ (0, ∞)⁴`.
     No local dynamical stability, attraction, or global optimality over `(S²)⁴ × (0, ∞)⁴` is
     claimed for `(x*, k*)` (see HARD BOUNDARY below).

7. **`spectral_free_honest_tradeoff_and_divergence_theorem`** (`.rooted`, `spine_law_strict`):
   - Exact finite-difference `transfer_iff`, exact instantaneous rate relations linking
     `phaseSpectralFreeCap`, `JointCoherenceAscent.freeCapital`, and `spectralCoherenceCapital`,
     and the exact sufficient joint-rise condition (`0 < I_φ`, `T_spec = p · I_φ`,
     `0 ≤ dF_{spec-free}/dt`, and non-shrinking maintenance `0 ≤ dM/dt`).
   - Divergence Witness A (instantaneous `t = 0` tangent witness lifting `docs/CoherenceAscent.lean`'s
     `opposite_rates`/`live_witness`): explicit positive curve `k(s) = exp(a s)` at `φ ≡ 0` on
     `edge2` (`r = 1, η = 1`; where `S₂ = 0` so `phaseSpectralFreeCap = freeCapital` identically)
     satisfying the coupled `S¹` + living `Spine.clr` tangent equations at `t = 0` (no claim that
     `exp(a s)` solves the nonlinear ODE away from `t = 0`) with `0 < deriv phaseSpectralFreeCap 0`,
     `0 < deriv freeCapital 0`, and `deriv (spectralCoherenceCapital p) 0 < 0` for all `T_spec, p`.
   - Divergence Witness B (instantaneous `t = 0` coupled living ODE divergence with strictly growing
     living bond `k̇(0) > 0`): on `edge2` with `r_w = 4 / R₀(1) > 0`, `η = 1`, `T_spec = 2`,
     `φ₀ = (-π/8, π/8)`, `k₀ = 1`, proves BOTH (i) universally for EVERY differentiable `(φ, k)`
     matching `(φ₀, 1)` and the coupled `S¹` + living `Spine.clr` ODE at `t = 0` that
     `0 < deriv k 0`, `0 < deriv phaseSpectralFreeCap 0`, `0 < deriv S₂ 0`, AND
     `deriv freeCapital 0 < 0`, AND (ii) an explicit smooth positive `t = 0` tangent witness
     `(φ(s) = φ₀ + s·v, k(s) = exp(b·s))` realizing all hypotheses at `t = 0` (no claim that the
     explicit curve solves the nonlinear ODE away from `t = 0`).

HARD BOUNDARY (honest; do not round up):
- Strictly finite-dimensional deterministic algebra, calculus (`HasDerivAt`), and compact
  variational analysis on finite bond graphs and unit spheres (`Rung 0` only; zero `Rung 2`
  imports).
- Instantaneous trajectory ascent and divergence witnesses assume differentiable trajectories
  solving the stated local ODE tangent equations at time `t` (or `t = 0`): no global Cauchy–
  Lipschitz flow construction, no claim that explicit exponential/affine witness curves solve
  the nonlinear ODE away from `t = 0`, and no global convergence from arbitrary initial states
  are claimed.
- In Theorem 6 (`non_collapsing_living_coexistence_theorem`), `(x*, k*)` is proved to be an exact
  coupled full-3D stationary point (found by maximizing over the symmetric cone with uniform bonds
  at `h = 0`) that strictly beats every uniform consensus state `z_i ≡ u₀` for all `k ∈ (0, ∞)⁴`.
  No local dynamical stability, basin of attraction, or global optimality over `(S²)⁴ × (0, ∞)⁴`
  is proved; numerical linearization of the Node 3 gradient flow shows `(x*, k*)` is an unstable
  saddle in parts of the `r > 12, T_spec > 2 k_cons*` regime (where asymmetric single-live-bond
  configurations can attain higher capital).
- Spatial Rényi-2 entropy `S₂(ρ_gram(z))` measures single-state representational rank diversity of
  the unit-sphere ensemble; it is distinct from stochastic Shannon configuration entropy `S_Sh[q]`
  (explicitly separated in Theorem 2). No empirical benchmark claim is made here.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.SpineSU2
import Foundation.Rung0_Substrate.JointCoherenceAscent
import Foundation.Rung0_Substrate.SpineCoherenceAscent
import Foundation.Rung0_Substrate.ThermalJointCoherenceAscent
import Foundation.Rung0_Substrate.BesselTuran
import Foundation.Rung0_Substrate.R0Monotone
import Foundation.Rung0_Substrate.ZeroNNFrontierTheorems
import Foundation.Rung0_Substrate.SpectralLoheNystromDuality
import Foundation.Rung0_Substrate.CoherenceCapitalPlatonicLohe
import Foundation.Rung0_Substrate.HankelRealizationEntanglement
import Foundation.Rung0_Substrate.FiniteStepAlternatingCoherenceAscent
import Foundation.Rung0_Substrate.LivingLLGGyrotropicCoherence
import Foundation.Rung0_Substrate.MaxwellMetriplecticCore

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.SpectralFreeCoherenceCapital

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.Spine
open Foundation.Rung0.SpineSU2
open Foundation.Rung0.SpineCoherenceAscent
open Foundation.Rung0.JointCoherenceAscent
open Foundation.Rung0.ThermalJointCoherenceAscent
open Foundation.Rung0.ZeroNNFrontier
open Foundation.Rung0.SpectralLoheNystrom
open Foundation.Rung0.CoherenceCapitalLohe
open Foundation.Rung0.HankelRealizationEntanglement
open Foundation.Rung0.CrystallizedL2WitnessLattice
open Foundation.Rung0.ContinuousThoughtAndOscillatorRoutingLaws
open Foundation.Rung0.FiniteStepAlternatingCoherenceAscent
open Foundation.Rung0.LivingLLGGyrotropicCoherence
open Foundation.Rung0.MaxwellMetriplecticCore
open Foundation.Bessel
open scoped BigOperators Matrix Quaternion RealInnerProductSpace

noncomputable section

/-! ## Section 0 — Core Definitions -/

section CoreDefinitions

/-- Normalized spatial Gram density matrix `ρ_gram(z) = (1 / n) • G(z)` on `Fin n × Fin n`. -/
def gramDensity {n D : ℕ} (z : Fin n → Fin D → ℝ) : Matrix (Fin n) (Fin n) ℝ :=
  ((1 : ℝ) / (n : ℝ)) • gramMatrix z

/-- Directed bond-graph coupling matrix `W_{ij} = ∑_{e : src e = i, dst e = j} k_e` matching
`Matrix.of (Spine.Kr (bondCoupling g k))` on nonnegative weights (each bond counted once). -/
def bondWeightMat {n m : ℕ} (g : BondGraph n m) (k : Fin m → ℝ) : Matrix (Fin n) (Fin n) ℝ :=
  Matrix.of fun i j => ∑ e : Fin m, if g.src e = i ∧ g.dst e = j then k e else 0

/-- Symmetrized half-weight bond-graph coupling matrix `K_sym = (1/2) (W + Wᵀ)`: symmetric and
identical in alignment observable `⟨K_sym, G(z)⟩_F = ∑_e k_e ⟨z_{src e}, z_{dst e}⟩`. -/
def symBondWeightMat {n m : ℕ} (g : BondGraph n m) (k : Fin m → ℝ) : Matrix (Fin n) (Fin n) ℝ :=
  (1 / 2 : ℝ) • (bondWeightMat g k + (bondWeightMat g k)ᵀ)

/-- Unit-circle embedding `φ ↦ (cos φ_i, sin φ_i)` in `ℝ²`. -/
def circleZ {n : ℕ} (φ : Fin n → ℝ) (i : Fin n) : Fin 2 → ℝ :=
  ![Real.cos (φ i), Real.sin (φ i)]

/-- Unit-circle tangent vector `d/dθ (cos θ, sin θ) = (-sin θ, cos θ)` in `ℝ²`. -/
def circleTan (θ : ℝ) : Fin 2 → ℝ :=
  ![-Real.sin θ, Real.cos θ]

/-- Total CLR maintenance cost `M(r, k) = ∑_e clrCost r (k e)`. -/
def clrMaintenance {m : ℕ} (r : ℝ) (k : Fin m → ℝ) : ℝ :=
  ∑ e : Fin m, clrCost r (k e)

/-- Unified three-term Spectral-Free Coherence Capital on general `S^{D-1}` oscillators and
living bond weights (using `JointCoherenceAscent.clrCost`, anchored at `k = 1`):
`F_{spec-free}(z, k) = I_φ(z, k) - ∑_e clrCost r (k e) + T_spec · log PR(G(z))`. -/
def spectralFreeCapital {D n m : ℕ} (g : BondGraph n m) (r T_spec : ℝ)
    (z : Fin n → Fin D → ℝ) (k : Fin m → ℝ) : ℝ :=
  alignmentObservable (bondWeightMat g k) z - clrMaintenance r k +
    T_spec * Real.log (participationRatio (gramMatrix z))

/-- Rooted `S¹` phase Spectral-Free Coherence Capital built directly on
`JointCoherenceAscent.freeCapital` (cost `clrCost` anchored at `k = 1`):
`F_{spec-free}^{S¹}(φ, k) = freeCapital g r φ k + T_spec · log PR(G(circleZ φ))`. -/
def phaseSpectralFreeCap {n m : ℕ} (g : BondGraph n m) (r T_spec : ℝ)
    (φ : Fin n → ℝ) (k : Fin m → ℝ) : ℝ :=
  JointCoherenceAscent.freeCapital g r φ k +
    T_spec * Real.log (participationRatio (gramMatrix (circleZ φ)))

/-- Rooted `S²` (`SpineSU2.su2Energy`) + `CLRProfile` Spectral-Free Coherence Capital built
directly on `s2NetworkFreeCap` (cost `profileCost0` anchored at `k = 0`, differing from `clrCost`
by `profileCost0 r0Profile r 1` per bond for `r0Profile`):
`F_{spec-free, P}^{S²}(x, k) = s2NetworkFreeCap P g r h x hx k + T_spec · log PR(G(x))`. -/
def s2SpectralFreeCap (P : CLRProfile) {n m : ℕ} (g : BondGraph n m) (r T_spec : ℝ)
    (h : Fin n → Fin 3 → ℝ) (x : Fin n → Fin 3 → ℝ) (hx : ∀ i, vecNormSq (x i) = 1)
    (k : Fin m → ℝ) : ℝ :=
  s2NetworkFreeCap P g r h x hx k +
    T_spec * Real.log (participationRatio (gramMatrix x))

/-- Effective self-tuning nematic repulsion coefficient of the additive spectral-free functional:
`γ_sf(T_spec, z) = 2 T_spec PR(G(z)) / n`. -/
def sfNematicGamma (T_spec : ℝ) {D n : ℕ} (z : Fin n → Fin D → ℝ) : ℝ :=
  2 * T_spec * participationRatio (gramMatrix z) / (n : ℝ)

/-- Repulsive spectral-entropy spatial field on unit-sphere oscillators:
`g_{spec, i} = -(4 T_spec PR(G(z)) / n) (nematicCov z *ᵥ z_i)`. -/
def spectralRepulsionField (T_spec : ℝ) {D n : ℕ} (z : Fin n → Fin D → ℝ) (i : Fin n) :
    Fin D → ℝ :=
  (-(4 * T_spec * participationRatio (gramMatrix z) / (n : ℝ))) •
    (nematicCov z *ᵥ z i)

/-- Nematic Lohe ambient energy gradient expression at site `i`:
`-(∑_j K_{ij} z_j) + γ (nematicCov z *ᵥ z_i)`.
Matches the sitewise ambient gradient of `nematicLoheEnergy` when `K` is symmetric (`Kᵀ = K`, or
row-symmetric at site `i`, per `SpectralLoheNystromDuality.nematicLohe_sitewise_directional_deriv`);
for general directed `K`, pass the symmetrized matrix `symBondWeightMat g k` (as in Node 1). -/
def nematicAmbientGrad {D n : ℕ} (K : Matrix (Fin n) (Fin n) ℝ) (γ : ℝ)
    (z : Fin n → Fin D → ℝ) (i : Fin n) : Fin D → ℝ :=
  -(∑ j : Fin n, K i j • z j) + γ • (nematicCov z *ᵥ z i)

/-- Total effective spatial field for `F_{spec-free}`:
`H^{tot}_i = effField g k h z i + spectralRepulsionField T_spec z i`. -/
def specFreeField {D n m : ℕ} (g : BondGraph n m) (T_spec : ℝ) (h : Fin n → Fin D → ℝ)
    (z : Fin n → Fin D → ℝ) (k : Fin m → ℝ) (i : Fin n) : Fin D → ℝ :=
  effField g k h z i + spectralRepulsionField T_spec z i

/-- `S¹` angular spectral-repulsion force `⟨g_{spec, i}, (-sin φ_i, cos φ_i)⟩`. -/
def specPhaseRepulsion {n : ℕ} (T_spec : ℝ) (φ : Fin n → ℝ) (i : Fin n) : ℝ :=
  dotProduct (spectralRepulsionField T_spec (circleZ φ) i) (circleTan (φ i))

/-- Whole-network spatial-entropy gradient `(spectralRepulsionField 1 x, 0)` on
`(Fin n × Fin 3) ⊕ Fin m` (for `T_spec = 1`, i.e. `∇ S₂(ρ_gram)`). -/
def specEntropyGrad {n m : ℕ} (x : Fin n → Fin 3 → ℝ) :
    (Fin n × Fin 3) ⊕ Fin m → ℝ :=
  Sum.elim (fun p => spectralRepulsionField 1 x p.1 p.2) (fun _ => 0)

/-- Whole-network unified spectral-free gradient
`(specFreeField g T_spec h x k, c_e - profileCostSlope P r (k e))` on
`(Fin n × Fin 3) ⊕ Fin m`. -/
def specFreeGradF (P : CLRProfile) {n m : ℕ} (g : BondGraph n m) (r T_spec : ℝ)
    (h : Fin n → Fin 3 → ℝ) (x : Fin n → Fin 3 → ℝ) (k : Fin m → ℝ) :
    (Fin n × Fin 3) ⊕ Fin m → ℝ :=
  Sum.elim (fun p => specFreeField g T_spec h x k p.1 p.2)
    (fun e => dotProduct (x (g.src e)) (x (g.dst e)) - profileCostSlope P r (k e))

/-- 2D reflection matrix `diag(1, -1)` with `det = -1` for explicit `O(2) \ SO(2)` witness. -/
def reflect2 : Matrix (Fin 2) (Fin 2) ℝ := !![1, 0; 0, -1]

/-- 2-oscillator, 1-bond living graph `0 — 1`. -/
def edge2 : BondGraph 2 1 := ⟨fun _ => 0, fun _ => 1⟩

/-- Connected 4-oscillator living ring `C₄`: `0—1—2—3—0`. -/
def c4Graph : BondGraph 4 4 :=
  ⟨fun e => e, fun e => ![(1 : Fin 4), 2, 3, 0] e⟩

/-- Symmetric `S²` cone configuration on 4 oscillators parameterized by squared height `u ∈ [0, 1]`:
`x_0 = (a, 0, s), x_1 = (0, a, s), x_2 = (-a, 0, s), x_3 = (0, -a, s)` with `a = √(1-u), s = √u`. -/
def c4Cone (u : ℝ) : Fin 4 → Fin 3 → ℝ :=
  ![![Real.sqrt (1 - u), 0, Real.sqrt u],
    ![0, Real.sqrt (1 - u), Real.sqrt u],
    ![-Real.sqrt (1 - u), 0, Real.sqrt u],
    ![0, -Real.sqrt (1 - u), Real.sqrt u]]

/-- Constant unit north-pole consensus configuration on `Fin n → Fin 3 → ℝ`. -/
def northConsensus (n : ℕ) : Fin n → Fin 3 → ℝ :=
  fun _ => ![0, 0, 1]

end CoreDefinitions

/-! ## Section 1 — Private Helper Infrastructure: Gram Density, Calculus, O(D) & Bessel Slope -/

section PrivateHelpers

private lemma dot_eq_dotProduct {D : ℕ} (u v : Fin D → ℝ) :
    dot u v = dotProduct u v := rfl

private lemma normSq_eq_vecNormSq {D : ℕ} (u : Fin D → ℝ) :
    normSq u = vecNormSq u := rfl

private lemma circleZ_unit {n : ℕ} (φ : Fin n → ℝ) (i : Fin n) :
    normSq (circleZ φ i) = 1 := by
  simpa [normSq, dot, circleZ, Fin.sum_univ_two, pow_two] using Real.cos_sq_add_sin_sq (φ i)

private lemma circleZ_dot {n : ℕ} (φ : Fin n → ℝ) (i j : Fin n) :
    dot (circleZ φ i) (circleZ φ j) = Real.cos (φ i - φ j) := by
  simp [dot, circleZ, Fin.sum_univ_two, Real.cos_sub]

private lemma trace_sq_eq_frobSq {m : ℕ} {M : Matrix (Fin m) (Fin m) ℝ} (hM : Mᵀ = M) :
    Matrix.trace (M * M) = frobSq M := by
  unfold Matrix.trace Matrix.diag frobSq
  simp only [Matrix.mul_apply]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  have hji : M j i = M i j := by
    have := congrFun (congrFun hM i) j
    simpa [Matrix.transpose_apply] using this
  rw [hji, sq]

private lemma gramMatrix_transpose {n D : ℕ} (z : Fin n → Fin D → ℝ) :
    (gramMatrix z)ᵀ = gramMatrix z := by
  ext i j
  simp [Matrix.transpose_apply, gramMatrix, dot, mul_comm]

private lemma vec3_val_zero {α : Type*} (a b c : α) : (![a, b, c] : Fin 3 → α) 0 = a := rfl
private lemma vec3_val_one {α : Type*} (a b c : α) : (![a, b, c] : Fin 3 → α) 1 = b := rfl
private lemma vec3_val_two {α : Type*} (a b c : α) : (![a, b, c] : Fin 3 → α) 2 = c := rfl

private lemma c4Cone_0 (u : ℝ) : c4Cone u 0 = ![Real.sqrt (1 - u), 0, Real.sqrt u] := rfl
private lemma c4Cone_1 (u : ℝ) : c4Cone u 1 = ![0, Real.sqrt (1 - u), Real.sqrt u] := rfl
private lemma c4Cone_2 (u : ℝ) : c4Cone u 2 = ![-Real.sqrt (1 - u), 0, Real.sqrt u] := rfl
private lemma c4Cone_3 (u : ℝ) : c4Cone u 3 = ![0, -Real.sqrt (1 - u), Real.sqrt u] := rfl

private lemma c4Graph_src (e : Fin 4) : c4Graph.src e = e := rfl
private lemma c4Graph_dst_0 : c4Graph.dst 0 = 1 := rfl
private lemma c4Graph_dst_1 : c4Graph.dst 1 = 2 := rfl
private lemma c4Graph_dst_2 : c4Graph.dst 2 = 3 := rfl
private lemma c4Graph_dst_3 : c4Graph.dst 3 = 0 := rfl

private lemma llgRHS_zero_eq_smul_tangentProjVec (α : ℝ) {m H : Fin 3 → ℝ} (hm : vecNormSq m = 1) :
    llgRHS 0 α m H = α • tangentProjVec m H := by
  have hm' : m 0 * m 0 + m 1 * m 1 + m 2 * m 2 = 1 := by
    unfold vecNormSq dotProduct at hm; rwa [Fin.sum_univ_three] at hm
  funext a
  fin_cases a
  · change llgRHS 0 α m H 0 = (α • tangentProjVec m H) 0
    simp only [llgRHS, tangentProjVec, cross3, dotProduct, Fin.sum_univ_three,
      neg_zero, zero_smul, Pi.sub_apply, Pi.zero_apply, zero_sub, Pi.smul_apply, smul_eq_mul,
      vec3_val_zero, vec3_val_one, vec3_val_two]
    linear_combination α * H 0 * hm'
  · change llgRHS 0 α m H 1 = (α • tangentProjVec m H) 1
    simp only [llgRHS, tangentProjVec, cross3, dotProduct, Fin.sum_univ_three,
      neg_zero, zero_smul, Pi.sub_apply, Pi.zero_apply, zero_sub, Pi.smul_apply, smul_eq_mul,
      vec3_val_zero, vec3_val_one, vec3_val_two]
    linear_combination α * H 1 * hm'
  · change llgRHS 0 α m H 2 = (α • tangentProjVec m H) 2
    simp only [llgRHS, tangentProjVec, cross3, dotProduct, Fin.sum_univ_three,
      neg_zero, zero_smul, Pi.sub_apply, Pi.zero_apply, zero_sub, Pi.smul_apply, smul_eq_mul,
      vec3_val_zero, vec3_val_one, vec3_val_two]
    linear_combination α * H 2 * hm'

private lemma exists_gt_right_of_hasDerivAt_pos {f : ℝ → ℝ} {a d b : ℝ}
    (hf : HasDerivAt f d a) (hd : 0 < d) (hab : a < b) :
    ∃ x, a < x ∧ x ≤ b ∧ f a < f x := by
  have hlim := hf.tendsto_slope_zero_right
  have hev := hlim.eventually (Ioi_mem_nhds hd)
  obtain ⟨δ, hδpos, hδ⟩ := Metric.mem_nhdsWithin_iff.mp hev
  let t := min (δ / 2) (b - a)
  have htpos : 0 < t := lt_min (half_pos hδpos) (sub_pos.mpr hab)
  have htdist : dist t 0 < δ := by
    rw [Real.dist_eq, sub_zero, abs_of_pos htpos]
    linarith [min_le_left (δ / 2) (b - a)]
  have hslope : 0 < t⁻¹ * (f (a + t) - f a) := by
    have hmem : t ∈ Metric.ball (0 : ℝ) δ ∩ Set.Ioi (0 : ℝ) := ⟨htdist, htpos⟩
    simpa [smul_eq_mul] using hδ hmem
  have hsub : 0 < f (a + t) - f a := by
    have hmul := mul_pos htpos hslope
    rwa [← mul_assoc, mul_inv_cancel₀ htpos.ne', one_mul] at hmul
  exact ⟨a + t, by linarith, by dsimp only [t]; linarith [min_le_right (δ / 2) (b - a)], by linarith⟩

private lemma exists_gt_left_of_hasDerivAt_neg {f : ℝ → ℝ} {a d b : ℝ}
    (hf : HasDerivAt f d b) (hd : d < 0) (hab : a < b) :
    ∃ x, a ≤ x ∧ x < b ∧ f b < f x := by
  have hg : HasDerivAt (fun s : ℝ => f (b - s)) (-d) 0 := by
    have hsub : HasDerivAt (fun s : ℝ => b - s) (-1) 0 :=
      (hasDerivAt_id (0 : ℝ)).const_sub b
    have hcomp := (show HasDerivAt f d (b - 0) by simpa using hf).comp (0 : ℝ) hsub
    refine hcomp.congr_deriv ?_; ring
  obtain ⟨t, htpos, htle, hgt⟩ := exists_gt_right_of_hasDerivAt_pos hg (neg_pos.mpr hd)
    (sub_pos.mpr hab)
  refine ⟨b - t, by linarith, by linarith, ?_⟩
  simpa [sub_zero] using hgt

private lemma nematicCov_transpose {n D : ℕ} (z : Fin n → Fin D → ℝ) :
    (nematicCov z)ᵀ = nematicCov z := by
  ext a b
  simp only [Matrix.transpose_apply, nematicCov]
  congr 1
  exact Finset.sum_congr rfl fun i _ => mul_comm _ _

private lemma gramDensity_props {n D : ℕ} (hn : 0 < n) (z : Fin n → Fin D → ℝ)
    (hz : ∀ i, normSq (z i) = 1) :
    (gramDensity z).PosSemidef ∧
    (nematicCov z).PosSemidef ∧
    Matrix.trace (gramDensity z) = 1 ∧
    Matrix.trace (nematicCov z) = 1 ∧
    0 < Matrix.trace (gramDensity z * gramDensity z) ∧
    Matrix.trace (gramDensity z * gramDensity z) = Matrix.trace (nematicCov z * nematicCov z) ∧
    Matrix.trace (gramDensity z * gramDensity z) = frobSq (nematicCov z) ∧
    Matrix.trace (gramDensity z * gramDensity z) = (participationRatio (gramMatrix z))⁻¹ ∧
    renyi2Entropy (gramDensity z) = renyi2Entropy (nematicCov z) ∧
    renyi2Entropy (gramDensity z) = Real.log (participationRatio (gramMatrix z)) ∧
    0 ≤ renyi2Entropy (gramDensity z) ∧
    renyi2Entropy (gramDensity z) ≤ Real.log (n : ℝ) ∧
    renyi2Entropy (gramDensity z) ≤ Real.log (D : ℝ) ∧
    (renyi2Entropy (gramDensity z) = 0 ↔ ∀ i j : Fin n, z i = z j ∨ z i = -z j) := by
  have hnR : (0 : ℝ) < (n : ℝ) := Nat.cast_pos.mpr hn
  have hB := unit_sphere_participationRatio_bounds hn z hz
  have hCpos : 0 < frobSq (nematicCov z) := hB.2.1
  have hPR_C : participationRatio (gramMatrix z) = 1 / frobSq (nematicCov z) := hB.2.2.2.1
  have hPR_ge1 : 1 ≤ participationRatio (gramMatrix z) := hB.2.2.2.2.2.1
  have hPR_leD : participationRatio (gramMatrix z) ≤ (D : ℝ) := hB.2.2.2.2.2.2.1
  have hPR_leN : participationRatio (gramMatrix z) ≤ (n : ℝ) := hB.2.2.2.2.2.2.2.1
  have hPR_eq1 := hB.2.2.2.2.2.2.2.2.1
  have hPR_pos : 0 < participationRatio (gramMatrix z) := lt_of_lt_of_le zero_lt_one hPR_ge1
  have hGpsd : (gramMatrix z).PosSemidef := (gramMatrix_posSemidef z).2.1
  have htrG : Matrix.trace (gramMatrix z) = (n : ℝ) := by
    rw [(gramMatrix_posSemidef z).2.2]
    simp [hz]
  have hρ_psd : (gramDensity z).PosSemidef := by
    unfold gramDensity
    exact hGpsd.smul (by positivity)
  have hC_psd : (nematicCov z).PosSemidef := by
    have hsum : (∑ i : Fin n, Matrix.vecMulVec (z i) (z i)).PosSemidef := by
      induction (Finset.univ : Finset (Fin n)) using Finset.induction_on with
      | empty => simpa using Matrix.PosSemidef.zero
      | @insert a s ha ih =>
        rw [Finset.sum_insert ha]
        have hvv : (Matrix.vecMulVec (z a) (z a)).PosSemidef := by
          have hH : (Matrix.vecMulVec (z a) (z a)).IsHermitian := by
            ext p q; simp [Matrix.conjTranspose_apply, Matrix.vecMulVec_apply, mul_comm]
          refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hH fun x => ?_
          have hq : star x ⬝ᵥ (Matrix.vecMulVec (z a) (z a) *ᵥ x) = (dotProduct (z a) x) ^ 2 := by
            simp only [star_trivial, dotProduct, Matrix.mulVec, Matrix.vecMulVec_apply]
            have hpt : ∀ p : Fin D, x p * ∑ q : Fin D, z a p * z a q * x q =
                (z a p * x p) * ∑ q : Fin D, z a q * x q := fun p => by
              rw [Finset.mul_sum, Finset.mul_sum]
              exact Finset.sum_congr rfl fun q _ => by ring
            simp_rw [hpt, ← Finset.sum_mul, sq]
          rw [hq]; exact sq_nonneg _
        exact hvv.add ih
    have hCeq : nematicCov z = ((1 : ℝ) / (n : ℝ)) • ∑ i : Fin n, Matrix.vecMulVec (z i) (z i) := by
      ext a b
      simp only [nematicCov, Matrix.smul_apply, Matrix.sum_apply, Matrix.vecMulVec_apply,
        smul_eq_mul, div_eq_inv_mul]
      ring
    rw [hCeq]
    exact hsum.smul (by positivity)
  have htrρ : Matrix.trace (gramDensity z) = 1 := by
    unfold gramDensity
    rw [Matrix.trace_smul, htrG, smul_eq_mul, one_div_mul_cancel hnR.ne']
  have htrC : Matrix.trace (nematicCov z) = 1 :=
    (unit_sphere_nematic_isotropy_bound hn z hz).2.1
  have hρT : (gramDensity z)ᵀ = gramDensity z := by
    unfold gramDensity; rw [Matrix.transpose_smul, gramMatrix_transpose]
  have hpur_C : Matrix.trace (nematicCov z * nematicCov z) = frobSq (nematicCov z) :=
    trace_sq_eq_frobSq (nematicCov_transpose z)
  have hpur_ρ : Matrix.trace (gramDensity z * gramDensity z) = frobSq (nematicCov z) := by
    rw [trace_sq_eq_frobSq hρT]
    unfold gramDensity frobSq
    simp only [Matrix.smul_apply, smul_eq_mul, mul_pow, ← Finset.mul_sum]
    have hrel := (gram_frobSq_eq_sq_card_mul_nematicCov_frobSq hn z).2
    change ((1 : ℝ) / (n : ℝ)) ^ 2 * frobSq (gramMatrix z) = frobSq (nematicCov z)
    rw [hrel]
    field_simp [hnR.ne']
  have hpur_inv : Matrix.trace (gramDensity z * gramDensity z) =
      (participationRatio (gramMatrix z))⁻¹ := by
    rw [hpur_ρ, hPR_C, one_div, inv_inv]
  have hS2_eq : renyi2Entropy (gramDensity z) = renyi2Entropy (nematicCov z) := by
    unfold renyi2Entropy; rw [hpur_ρ, hpur_C]
  have hS2_log : renyi2Entropy (gramDensity z) = Real.log (participationRatio (gramMatrix z)) := by
    unfold renyi2Entropy
    rw [hpur_inv, Real.log_inv, neg_neg]
  have hS2_nn : 0 ≤ renyi2Entropy (gramDensity z) := by
    rw [hS2_log]; exact Real.log_nonneg hPR_ge1
  have hS2_leN : renyi2Entropy (gramDensity z) ≤ Real.log (n : ℝ) := by
    rw [hS2_log]; exact Real.log_le_log hPR_pos hPR_leN
  have hS2_leD : renyi2Entropy (gramDensity z) ≤ Real.log (D : ℝ) := by
    rw [hS2_log]; exact Real.log_le_log hPR_pos hPR_leD
  have hS2_zero : renyi2Entropy (gramDensity z) = 0 ↔ ∀ i j : Fin n, z i = z j ∨ z i = -z j := by
    rw [hS2_log, ← hPR_eq1]
    constructor
    · intro h0
      have := congrArg Real.exp h0
      rw [Real.exp_log hPR_pos, Real.exp_zero] at this
      exact this
    · intro h1; rw [h1, Real.log_one]
  exact ⟨hρ_psd, hC_psd, htrρ, htrC, by rw [hpur_ρ]; exact hCpos,
    by rw [hpur_ρ, hpur_C], hpur_ρ, hpur_inv, hS2_eq, hS2_log,
    hS2_nn, hS2_leN, hS2_leD, hS2_zero⟩

private lemma gramDensity_condAmp_eq_rhoPast {n D : ℕ} (hn : 0 < n)
    (P : Fin n → Fin D → ℝ) :
    gramDensity (condAmp P) = rhoPast (fun _ => (1 : ℝ) / (n : ℝ)) P ∧
    nematicCov (condAmp P) = rhoFut (fun _ => (1 : ℝ) / (n : ℝ)) P := by
  have hnR : (0 : ℝ) ≤ (1 : ℝ) / (n : ℝ) := by positivity
  constructor
  · ext u₁ u₂
    simp only [gramDensity, gramMatrix, dot, condAmp, rhoPast, ampHankel, Matrix.smul_apply,
      Matrix.of_apply, Matrix.mul_apply, Matrix.transpose_apply, smul_eq_mul, Finset.mul_sum]
    refine Finset.sum_congr rfl fun v _ => ?_
    rw [Real.sqrt_mul hnR, Real.sqrt_mul hnR]
    have hsq : Real.sqrt ((1 : ℝ) / (n : ℝ)) * Real.sqrt ((1 : ℝ) / (n : ℝ)) = (1 : ℝ) / (n : ℝ) :=
      Real.mul_self_sqrt hnR
    calc
      (1 : ℝ) / (n : ℝ) * (Real.sqrt (P u₁ v) * Real.sqrt (P u₂ v))
          = (Real.sqrt ((1 : ℝ) / (n : ℝ)) * Real.sqrt ((1 : ℝ) / (n : ℝ))) *
              (Real.sqrt (P u₁ v) * Real.sqrt (P u₂ v)) := by rw [hsq]
      _ = Real.sqrt ((1 : ℝ) / (n : ℝ)) * Real.sqrt (P u₁ v) *
            (Real.sqrt ((1 : ℝ) / (n : ℝ)) * Real.sqrt (P u₂ v)) := by ring
  · ext v₁ v₂
    have hnInv : (0 : ℝ) ≤ (n : ℝ)⁻¹ := by positivity
    simp only [nematicCov, condAmp, rhoFut, ampHankel, Matrix.mul_apply, Matrix.transpose_apply,
      Matrix.of_apply, div_eq_inv_mul, Finset.mul_sum, mul_one]
    refine Finset.sum_congr rfl fun u _ => ?_
    rw [Real.sqrt_mul hnInv, Real.sqrt_mul hnInv]
    have hsq : Real.sqrt (n : ℝ)⁻¹ * Real.sqrt (n : ℝ)⁻¹ = (n : ℝ)⁻¹ := Real.mul_self_sqrt hnInv
    calc
      (n : ℝ)⁻¹ * (Real.sqrt (P u v₁) * Real.sqrt (P u v₂))
          = (Real.sqrt (n : ℝ)⁻¹ * Real.sqrt (n : ℝ)⁻¹) *
              (Real.sqrt (P u v₁) * Real.sqrt (P u v₂)) := by rw [hsq]
      _ = Real.sqrt (n : ℝ)⁻¹ * Real.sqrt (P u v₁) *
            (Real.sqrt (n : ℝ)⁻¹ * Real.sqrt (P u v₂)) := by ring

private lemma alignment_bondWeightMat {D n m : ℕ} (g : BondGraph n m) (k : Fin m → ℝ)
    (z : Fin n → Fin D → ℝ) :
    alignmentObservable (bondWeightMat g k) z =
      ∑ e : Fin m, k e * dotProduct (z (g.src e)) (z (g.dst e)) := by
  unfold alignmentObservable ZeroNNFrontier.frobInner bondWeightMat gramMatrix
  simp only [Matrix.of_apply, dot_eq_dotProduct]
  have hterm : ∀ (i j : Fin n),
      (∑ e : Fin m, if g.src e = i ∧ g.dst e = j then k e else 0) * dotProduct (z i) (z j) =
        ∑ e : Fin m, if g.dst e = j then
          (if g.src e = i then k e * dotProduct (z i) (z j) else 0) else 0 := by
    intro i j
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun e _ => ?_
    by_cases h1 : g.src e = i <;> by_cases h2 : g.dst e = j <;> simp [h1, h2]
  simp_rw [hterm]
  calc
    ∑ i : Fin n, ∑ j : Fin n, ∑ e : Fin m,
        (if g.dst e = j then (if g.src e = i then k e * dotProduct (z i) (z j) else 0) else 0)
        = ∑ i : Fin n, ∑ e : Fin m, ∑ j : Fin n,
            (if g.dst e = j then (if g.src e = i then k e * dotProduct (z i) (z j) else 0) else 0) :=
          Finset.sum_congr rfl fun _ _ => Finset.sum_comm
    _ = ∑ e : Fin m, ∑ i : Fin n, ∑ j : Fin n,
          (if g.dst e = j then (if g.src e = i then k e * dotProduct (z i) (z j) else 0) else 0) :=
        Finset.sum_comm
    _ = ∑ e : Fin m, k e * dotProduct (z (g.src e)) (z (g.dst e)) := by
        refine Finset.sum_congr rfl fun e _ => ?_
        simp [Finset.sum_ite_eq]

private lemma symBondWeightMat_transpose {n m : ℕ} (g : BondGraph n m) (k : Fin m → ℝ) :
    (symBondWeightMat g k)ᵀ = symBondWeightMat g k := by
  unfold symBondWeightMat
  rw [Matrix.transpose_smul, Matrix.transpose_add, Matrix.transpose_transpose, add_comm]

private lemma alignment_symBondWeightMat {D n m : ℕ} (g : BondGraph n m) (k : Fin m → ℝ)
    (z : Fin n → Fin D → ℝ) :
    alignmentObservable (symBondWeightMat g k) z =
      alignmentObservable (bondWeightMat g k) z := by
  unfold alignmentObservable ZeroNNFrontier.frobInner symBondWeightMat
  have hswap : ∑ i : Fin n, ∑ j : Fin n, (bondWeightMat g k)ᵀ i j * gramMatrix z i j =
      ∑ i : Fin n, ∑ j : Fin n, bondWeightMat g k i j * gramMatrix z i j := by
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    have hgt : gramMatrix z j i = gramMatrix z i j := by
      have := congrFun (congrFun (gramMatrix_transpose z) i) j
      simpa [Matrix.transpose_apply] using this
    simp [Matrix.transpose_apply, hgt]
  simp only [Matrix.smul_apply, Matrix.add_apply, smul_eq_mul]
  have hlin :
      ∑ i : Fin n, ∑ j : Fin n,
        (1 / 2 : ℝ) * (bondWeightMat g k i j + (bondWeightMat g k)ᵀ i j) * gramMatrix z i j =
      (1 / 2 : ℝ) * (∑ i : Fin n, ∑ j : Fin n, bondWeightMat g k i j * gramMatrix z i j) +
      (1 / 2 : ℝ) * (∑ i : Fin n, ∑ j : Fin n, (bondWeightMat g k)ᵀ i j * gramMatrix z i j) := by
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun j _ => by ring
  rw [hlin, hswap]
  ring

private lemma two_smul_symBondWeightMat_row {D n m : ℕ} (g : BondGraph n m) (k : Fin m → ℝ)
    (z : Fin n → Fin D → ℝ) (i : Fin n) :
    (2 : ℝ) • (∑ j : Fin n, symBondWeightMat g k i j • z j) = siteField g k z i := by
  funext a
  simp only [Pi.smul_apply, Finset.sum_apply, smul_eq_mul, symBondWeightMat, bondWeightMat,
    Matrix.smul_apply, Matrix.add_apply, Matrix.transpose_apply, Matrix.of_apply, siteField,
    Pi.add_apply]
  rw [Finset.mul_sum]
  have h1 : ∀ j : Fin n,
      2 * ((1 / 2 : ℝ) * ((∑ e : Fin m, if g.src e = i ∧ g.dst e = j then k e else 0) +
        (∑ e : Fin m, if g.src e = j ∧ g.dst e = i then k e else 0)) * z j a) =
      ∑ e : Fin m,
        ((if g.dst e = j then (if g.src e = i then k e * z j a else 0) else 0) +
         (if g.src e = j then (if g.dst e = i then k e * z j a else 0) else 0)) := by
    intro j
    rw [← Finset.sum_add_distrib]
    have hcancel : ∀ S : ℝ, 2 * ((1 / 2 : ℝ) * S * z j a) = S * z j a := fun S => by ring
    rw [hcancel, Finset.sum_mul]
    refine Finset.sum_congr rfl fun e _ => ?_
    rw [add_mul]
    congr 1
    · by_cases h1 : g.src e = i <;> by_cases h2 : g.dst e = j <;> simp [h1, h2]
    · by_cases h1 : g.src e = j <;> by_cases h2 : g.dst e = i <;> simp [h1, h2]
  simp_rw [h1]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun e _ => ?_
  rw [Finset.sum_add_distrib]
  simp [Finset.sum_ite_eq]

private lemma orth_preserves_dot {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (u v : Fin D → ℝ) :
    dotProduct (Q *ᵥ u) (Q *ᵥ v) = dotProduct u v := by
  rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, Matrix.mulVec_mulVec, hQ,
    Matrix.one_mulVec]

private lemma orth_gramMatrix {D n : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (z : Fin n → Fin D → ℝ) :
    gramMatrix (fun i => Q *ᵥ z i) = gramMatrix z := by
  ext i j
  simp only [gramMatrix, Matrix.of_apply, dot_eq_dotProduct]
  exact orth_preserves_dot hQ (z i) (z j)

private lemma orth_nematicCov_mulVec {D n : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (z : Fin n → Fin D → ℝ) (i : Fin n) :
    nematicCov (fun j => Q *ᵥ z j) *ᵥ (Q *ᵥ z i) = Q *ᵥ (nematicCov z *ᵥ z i) := by
  have hmat : nematicCov (fun j => Q *ᵥ z j) = Q * nematicCov z * Qᵀ := by
    ext a b
    have hlhs : nematicCov (fun j => Q *ᵥ z j) a b =
        ∑ j : Fin n, (n : ℝ)⁻¹ * ((∑ c : Fin D, Q a c * z j c) * (∑ d : Fin D, Q b d * z j d)) := by
      unfold nematicCov Matrix.mulVec dotProduct
      rw [div_eq_inv_mul, Finset.mul_sum]
    have hrhs : (Q * nematicCov z * Qᵀ) a b =
        ∑ d : Fin D, (∑ c : Fin D, Q a c * ∑ j : Fin n, (n : ℝ)⁻¹ * (z j c * z j d)) * Q b d := by
      simp only [Matrix.mul_apply, Matrix.transpose_apply, nematicCov, div_eq_inv_mul,
        Finset.mul_sum]
    rw [hlhs, hrhs]
    have h1 : ∀ j : Fin n,
        (n : ℝ)⁻¹ * ((∑ c : Fin D, Q a c * z j c) * (∑ d : Fin D, Q b d * z j d)) =
        ∑ d : Fin D, ∑ c : Fin D, Q a c * ((n : ℝ)⁻¹ * (z j c * z j d)) * Q b d := by
      intro j
      rw [Finset.sum_mul, Finset.mul_sum, Finset.sum_comm]
      refine Finset.sum_congr rfl fun d _ => ?_
      rw [Finset.mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun c _ => by ring
    calc
      ∑ j : Fin n, (n : ℝ)⁻¹ * ((∑ c : Fin D, Q a c * z j c) * (∑ d : Fin D, Q b d * z j d))
          = ∑ j : Fin n, ∑ d : Fin D, ∑ c : Fin D,
              Q a c * ((n : ℝ)⁻¹ * (z j c * z j d)) * Q b d :=
            Finset.sum_congr rfl fun j _ => h1 j
      _ = ∑ d : Fin D, ∑ j : Fin n, ∑ c : Fin D,
              Q a c * ((n : ℝ)⁻¹ * (z j c * z j d)) * Q b d := Finset.sum_comm
      _ = ∑ d : Fin D, ∑ c : Fin D, ∑ j : Fin n,
              Q a c * ((n : ℝ)⁻¹ * (z j c * z j d)) * Q b d :=
            Finset.sum_congr rfl fun _ _ => Finset.sum_comm
      _ = ∑ d : Fin D, (∑ c : Fin D, Q a c * ∑ j : Fin n, (n : ℝ)⁻¹ * (z j c * z j d)) * Q b d := by
            refine Finset.sum_congr rfl fun d _ => ?_
            rw [Finset.sum_mul]
            refine Finset.sum_congr rfl fun c _ => ?_
            rw [Finset.mul_sum, Finset.sum_mul]
  rw [hmat, Matrix.mulVec_mulVec, Matrix.mul_assoc, Matrix.mul_assoc, hQ, Matrix.mul_one,
    ← Matrix.mulVec_mulVec]

private lemma orth_spectralRepulsionField {D n : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ}
    (hQ : Qᵀ * Q = 1) (T_spec : ℝ) (z : Fin n → Fin D → ℝ) (i : Fin n) :
    spectralRepulsionField T_spec (fun j => Q *ᵥ z j) i =
      Q *ᵥ spectralRepulsionField T_spec z i := by
  unfold spectralRepulsionField
  rw [orth_gramMatrix hQ, orth_nematicCov_mulVec hQ, Matrix.mulVec_smul]

private lemma orth_tangentProjVec {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (m H : Fin D → ℝ) :
    tangentProjVec (Q *ᵥ m) (Q *ᵥ H) = Q *ᵥ tangentProjVec m H := by
  unfold tangentProjVec
  rw [orth_preserves_dot hQ, Matrix.mulVec_sub, Matrix.mulVec_smul]

private lemma hasDerivAt_log_PR_update {n D : ℕ} (hn : 0 < n) (z : Fin n → Fin D → ℝ)
    (hz : ∀ i, normSq (z i) = 1) (i₀ : Fin n) (δ : Fin D → ℝ) :
    HasDerivAt
      (fun ε : ℝ => Real.log (participationRatio (gramMatrix (Function.update z i₀ (z i₀ + ε • δ)))))
      ((4 / (n : ℝ)) * dot (z i₀) δ -
        (4 * participationRatio (gramMatrix z) / (n : ℝ)) * dot (nematicCov z *ᵥ z i₀) δ) 0 := by
  have hnR : (0 : ℝ) < (n : ℝ) := Nat.cast_pos.mpr hn
  have hB := unit_sphere_participationRatio_bounds hn z hz
  have hGpos : 0 < frobSq (gramMatrix z) := hB.2.2.1
  have hPR_G : participationRatio (gramMatrix z) = ((n : ℝ) ^ 2) / frobSq (gramMatrix z) :=
    hB.2.2.2.2.1
  have htr_val : Matrix.trace (gramMatrix (Function.update z i₀ (z i₀ + (0 : ℝ) • δ))) = (n : ℝ) := by
    simp only [zero_smul, add_zero, Function.update_eq_self]
    rw [(gramMatrix_posSemidef z).2.2]
    simp [hz]
  have htr_deriv :
      HasDerivAt
        (fun ε : ℝ => Matrix.trace (gramMatrix (Function.update z i₀ (z i₀ + ε • δ))))
        (2 * dot (z i₀) δ) 0 := by
    have hfn :
        (fun ε : ℝ => Matrix.trace (gramMatrix (Function.update z i₀ (z i₀ + ε • δ)))) =
          fun ε : ℝ => (n : ℝ) + (2 * dot (z i₀) δ) * ε + normSq δ * ε ^ 2 := by
      funext ε
      rw [(gramMatrix_posSemidef _).2.2]
      have hpt : ∀ i : Fin n,
          normSq (Function.update z i₀ (z i₀ + ε • δ) i) =
            (1 : ℝ) + if i = i₀ then (2 * dot (z i₀) δ) * ε + normSq δ * ε ^ 2 else 0 := by
        intro i
        by_cases hi : i = i₀
        · subst hi; simp only [Function.update_self, ↓reduceIte]
          rw [normSq_add, hz i, normSq_smul, dot_smul_right]; ring
        · simp only [Function.update_of_ne hi, hi, ↓reduceIte, add_zero, hz i]
      simp_rw [hpt, Finset.sum_add_distrib]
      simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one,
        Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte]
      ring
    rw [hfn]
    convert ((hasDerivAt_const (0 : ℝ) (n : ℝ)).add
      ((hasDerivAt_id (0 : ℝ)).const_mul (2 * dot (z i₀) δ))).add
      ((hasDerivAt_pow 2 (0 : ℝ)).const_mul (normSq δ)) using 1
    norm_num
  have hfrob_deriv :
      HasDerivAt
        (fun ε : ℝ => frobSq (gramMatrix (Function.update z i₀ (z i₀ + ε • δ))))
        (4 * (n : ℝ) * dot (nematicCov z *ᵥ z i₀) δ) 0 := by
    have hK0 : ∀ j : Fin n, (0 : Matrix (Fin n) (Fin n) ℝ) i₀ j = 0 := fun _ => rfl
    have hd := (nematicLohe_sitewise_directional_deriv (0 : Matrix (Fin n) (Fin n) ℝ) 1 z i₀
      (fun j => by simp [hK0]) δ).const_mul (4 * (n : ℝ))
    have hfn :
        (fun ε : ℝ => (4 * (n : ℝ)) *
            nematicLoheEnergy (0 : Matrix (Fin n) (Fin n) ℝ) 1
              (Function.update z i₀ (z i₀ + ε • δ))) =
          fun ε : ℝ => frobSq (gramMatrix (Function.update z i₀ (z i₀ + ε • δ))) := by
      funext ε
      unfold nematicLoheEnergy matrixNematicLoheEnergy ZeroNNFrontier.frobInner
      simp only [Matrix.zero_apply, zero_mul, Finset.sum_const_zero, mul_zero, zero_add]
      field_simp [hnR.ne']
    rw [hfn] at hd
    convert hd using 1
    simp only [Matrix.zero_apply, zero_smul, Finset.sum_const_zero, neg_zero, zero_add, one_smul]
  have hfrob_val : frobSq (gramMatrix (Function.update z i₀ (z i₀ + (0 : ℝ) • δ))) =
      frobSq (gramMatrix z) := by
    simp
  have htr2_deriv := htr_deriv.pow 2
  have hPR_deriv := htr2_deriv.div hfrob_deriv (by rw [hfrob_val]; exact hGpos.ne')
  have hlog_deriv := hPR_deriv.log (by
    change (Matrix.trace (gramMatrix (Function.update z i₀ (z i₀ + (0 : ℝ) • δ)))) ^ 2 /
      frobSq (gramMatrix (Function.update z i₀ (z i₀ + (0 : ℝ) • δ))) ≠ 0
    rw [htr_val, hfrob_val]
    exact div_ne_zero (pow_ne_zero 2 hnR.ne') hGpos.ne')
  have hlog_deriv' :
      HasDerivAt
        (fun ε : ℝ => Real.log (participationRatio (gramMatrix (Function.update z i₀ (z i₀ + ε • δ)))))
        (((2 * (Matrix.trace (gramMatrix (Function.update z i₀ (z i₀ + (0 : ℝ) • δ)))) ^ (2 - 1) *
            (2 * dot (z i₀) δ) * frobSq (gramMatrix (Function.update z i₀ (z i₀ + (0 : ℝ) • δ))) -
          (Matrix.trace (gramMatrix (Function.update z i₀ (z i₀ + (0 : ℝ) • δ)))) ^ 2 *
            (4 * (n : ℝ) * dot (nematicCov z *ᵥ z i₀) δ)) /
          frobSq (gramMatrix (Function.update z i₀ (z i₀ + (0 : ℝ) • δ))) ^ 2) /
         ((Matrix.trace (gramMatrix (Function.update z i₀ (z i₀ + (0 : ℝ) • δ)))) ^ 2 /
          frobSq (gramMatrix (Function.update z i₀ (z i₀ + (0 : ℝ) • δ))))) 0 := hlog_deriv
  refine hlog_deriv'.congr_deriv ?_
  rw [htr_val, hfrob_val, hPR_G]
  field_simp [hnR.ne', hGpos.ne']
  ring

private lemma hasDerivAt_log_PR_curve {n D : ℕ} (hn : 0 < n) (x : ℝ → Fin n → Fin D → ℝ)
    (hx : ∀ s i, vecNormSq (x s i) = 1) (vx : Fin n → Fin D → ℝ) (t : ℝ)
    (dx : ∀ i, HasDerivAt (fun s => x s i) (vx i) t) :
    HasDerivAt (fun s => Real.log (participationRatio (gramMatrix (x s))))
      (∑ i : Fin n, dotProduct (spectralRepulsionField 1 (x t) i) (vx i)) t := by
  have hnR : (0 : ℝ) < (n : ℝ) := Nat.cast_pos.mpr hn
  have hB := unit_sphere_participationRatio_bounds hn (x t) (hx t)
  have hGpos : 0 < frobSq (gramMatrix (x t)) := hB.2.2.1
  have hPR_G : participationRatio (gramMatrix (x t)) = ((n : ℝ) ^ 2) / frobSq (gramMatrix (x t)) :=
    hB.2.2.2.2.1
  have hd_coord : ∀ i a, HasDerivAt (fun s => x s i a) (vx i a) t := fun i a =>
    (hasDerivAt_pi.mp (dx i)) a
  have hd_dot : ∀ i j : Fin n,
      HasDerivAt (fun s => dot (x s i) (x s j))
        (dotProduct (vx i) (x t j) + dotProduct (x t i) (vx j)) t := by
    intro i j
    have hsum : HasDerivAt (fun s => ∑ a : Fin D, x s i a * x s j a)
        (∑ a : Fin D, (vx i a * x t j a + x t i a * vx j a)) t := by
      have h := HasDerivAt.sum (u := (Finset.univ : Finset (Fin D))) fun a _ =>
        (hd_coord i a).mul (hd_coord j a)
      convert h using 1
      funext s; simp
    refine hsum.congr_deriv ?_
    unfold dotProduct
    rw [Finset.sum_add_distrib]
  have hd_frob :
      HasDerivAt (fun s => frobSq (gramMatrix (x s)))
        (4 * (n : ℝ) * ∑ i : Fin n, dotProduct (nematicCov (x t) *ᵥ x t i) (vx i)) t := by
    have h1 : HasDerivAt (fun s => ∑ i : Fin n, ∑ j : Fin n, (dot (x s i) (x s j)) ^ 2)
        (∑ i : Fin n, ∑ j : Fin n,
          2 * dot (x t i) (x t j) * (dotProduct (vx i) (x t j) + dotProduct (x t i) (vx j))) t := by
      have h := HasDerivAt.sum (u := (Finset.univ : Finset (Fin n))) fun i _ =>
        HasDerivAt.sum (u := (Finset.univ : Finset (Fin n))) fun j _ =>
          ((hd_dot i j).pow 2)
      convert h using 1
      · funext s; simp
      · refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
    change HasDerivAt (fun s => ∑ i : Fin n, ∑ j : Fin n, (dot (x s i) (x s j)) ^ 2) _ t
    refine h1.congr_deriv ?_
    have hsplit :
        ∑ i : Fin n, ∑ j : Fin n,
          2 * dot (x t i) (x t j) * (dotProduct (vx i) (x t j) + dotProduct (x t i) (vx j)) =
        4 * ∑ i : Fin n, ∑ j : Fin n, dotProduct (x t i) (x t j) * dotProduct (x t j) (vx i) := by
      have hadd : ∀ i j : Fin n,
          2 * dot (x t i) (x t j) * (dotProduct (vx i) (x t j) + dotProduct (x t i) (vx j)) =
          2 * (dotProduct (x t i) (x t j) * dotProduct (x t j) (vx i)) +
          2 * (dotProduct (x t j) (x t i) * dotProduct (x t i) (vx j)) := fun i j => by
        rw [dot_eq_dotProduct, dotProduct_comm (vx i) (x t j), dotProduct_comm (x t i) (x t j)]
        ring
      simp_rw [hadd, Finset.sum_add_distrib]
      rw [Finset.sum_comm (f := fun i j => 2 * (dotProduct (x t j) (x t i) * dotProduct (x t i) (vx j)))]
      have h2 : ∑ i : Fin n, ∑ j : Fin n, 2 * (dotProduct (x t i) (x t j) * dotProduct (x t j) (vx i)) =
          2 * ∑ i : Fin n, ∑ j : Fin n, dotProduct (x t i) (x t j) * dotProduct (x t j) (vx i) := by
        rw [Finset.mul_sum]; refine Finset.sum_congr rfl fun i _ => by rw [Finset.mul_sum]
      linarith
    rw [hsplit]
    have hcov : ∀ i : Fin n,
        (n : ℝ) * dotProduct (nematicCov (x t) *ᵥ x t i) (vx i) =
          ∑ j : Fin n, dotProduct (x t i) (x t j) * dotProduct (x t j) (vx i) := by
      intro i
      simp only [nematicCov, Matrix.mulVec, dotProduct, div_eq_inv_mul]
      rw [Finset.mul_sum]
      have hpull : ∀ a : Fin D,
          (n : ℝ) * ((∑ b : Fin D, (n : ℝ)⁻¹ * (∑ j : Fin n, x t j a * x t j b) * x t i b) * vx i a) =
            ∑ j : Fin n, ∑ b : Fin D, (x t i b * x t j b) * (x t j a * vx i a) := by
        intro a
        rw [Finset.sum_mul, Finset.mul_sum]
        have hinner : ∀ b : Fin D,
            (n : ℝ) * ((n : ℝ)⁻¹ * (∑ j : Fin n, x t j a * x t j b) * x t i b * vx i a) =
              ∑ j : Fin n, (x t i b * x t j b) * (x t j a * vx i a) := fun b => by
          rw [← mul_assoc, ← mul_assoc, ← mul_assoc, mul_inv_cancel₀ hnR.ne', one_mul,
            Finset.sum_mul, Finset.sum_mul]
          exact Finset.sum_congr rfl fun j _ => by ring
        simp_rw [hinner]
        exact Finset.sum_comm
      simp_rw [hpull]
      calc
        ∑ a : Fin D, ∑ j : Fin n, ∑ b : Fin D, (x t i b * x t j b) * (x t j a * vx i a)
            = ∑ j : Fin n, ∑ a : Fin D, ∑ b : Fin D, (x t i b * x t j b) * (x t j a * vx i a) :=
              Finset.sum_comm
        _ = ∑ j : Fin n, (∑ b : Fin D, x t i b * x t j b) * (∑ a : Fin D, x t j a * vx i a) := by
              refine Finset.sum_congr rfl fun j _ => ?_
              rw [Finset.sum_comm, Finset.sum_mul]
              refine Finset.sum_congr rfl fun b _ => by rw [Finset.mul_sum]
    rw [mul_assoc]
    congr 1
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => (hcov i).symm
  have hfn_eq : (fun s => Real.log (participationRatio (gramMatrix (x s)))) =
      fun s => Real.log ((n : ℝ) ^ 2) - Real.log (frobSq (gramMatrix (x s))) := by
    funext s
    have hBs := unit_sphere_participationRatio_bounds hn (x s) (hx s)
    rw [hBs.2.2.2.2.1, Real.log_div (pow_ne_zero 2 hnR.ne') hBs.2.2.1.ne']
  rw [hfn_eq]
  have hd_final := (hasDerivAt_const t (Real.log ((n : ℝ) ^ 2))).sub (hd_frob.log hGpos.ne')
  refine hd_final.congr_deriv ?_
  simp only [spectralRepulsionField, smul_dotProduct, smul_eq_mul, mul_one, ← Finset.mul_sum]
  rw [hPR_G]
  field_simp [hnR.ne', hGpos.ne']
  ring

private lemma hasDerivAt_sd_alignment {D n m : ℕ} (g : BondGraph n m)
    (x : ℝ → Fin n → Fin D → ℝ) (k : ℝ → Fin m → ℝ)
    (vx : Fin n → Fin D → ℝ) (vk : Fin m → ℝ) (t : ℝ)
    (dx : ∀ i, HasDerivAt (fun s => x s i) (vx i) t)
    (dk : ∀ e, HasDerivAt (fun s => k s e) (vk e) t) :
    HasDerivAt (fun s => ∑ e : Fin m, k s e * dotProduct (x s (g.src e)) (x s (g.dst e)))
      (∑ i : Fin n, dotProduct (siteField g (k t) (x t) i) (vx i) +
       ∑ e : Fin m, vk e * dotProduct (x t (g.src e)) (x t (g.dst e))) t := by
  have hd_coord : ∀ i a, HasDerivAt (fun s => x s i a) (vx i a) t := fun i a =>
    (hasDerivAt_pi.mp (dx i)) a
  have hd_dot : ∀ e : Fin m,
      HasDerivAt (fun s => dotProduct (x s (g.src e)) (x s (g.dst e)))
        (dotProduct (vx (g.src e)) (x t (g.dst e)) + dotProduct (x t (g.src e)) (vx (g.dst e))) t := by
    intro e
    have h := HasDerivAt.sum (u := (Finset.univ : Finset (Fin D))) fun a _ =>
      (hd_coord (g.src e) a).mul (hd_coord (g.dst e) a)
    have h' : HasDerivAt (fun s => dotProduct (x s (g.src e)) (x s (g.dst e)))
        (∑ a : Fin D, (vx (g.src e) a * x t (g.dst e) a + x t (g.src e) a * vx (g.dst e) a)) t := by
      convert h using 1; funext s; simp [dotProduct]
    refine h'.congr_deriv ?_
    unfold dotProduct; rw [Finset.sum_add_distrib]
  have hsum : HasDerivAt
      (fun s => ∑ e : Fin m, k s e * dotProduct (x s (g.src e)) (x s (g.dst e)))
      (∑ e : Fin m,
        (vk e * dotProduct (x t (g.src e)) (x t (g.dst e)) +
         k t e * (dotProduct (vx (g.src e)) (x t (g.dst e)) +
                  dotProduct (x t (g.src e)) (vx (g.dst e))))) t := by
    have h := HasDerivAt.sum (u := (Finset.univ : Finset (Fin m))) fun e _ =>
      (dk e).mul (hd_dot e)
    convert h using 1; funext s; simp
  refine hsum.congr_deriv ?_
  rw [Finset.sum_add_distrib, add_comm]
  congr 1
  have hrew : ∀ i : Fin n,
      dotProduct (siteField g (k t) (x t) i) (vx i) =
        ∑ e : Fin m,
          ((if g.src e = i then k t e * dotProduct (x t (g.dst e)) (vx i) else 0) +
           (if g.dst e = i then k t e * dotProduct (x t (g.src e)) (vx i) else 0)) := by
    intro i
    unfold siteField
    rw [sum_dotProduct]
    refine Finset.sum_congr rfl fun e _ => ?_
    rw [add_dotProduct, smul_dotProduct, smul_dotProduct, smul_eq_mul, smul_eq_mul]
    split_ifs <;> ring
  simp_rw [hrew]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun e _ => ?_
  rw [Finset.sum_add_distrib]
  have h1 : ∑ i : Fin n, (if g.src e = i then k t e * dotProduct (x t (g.dst e)) (vx i) else 0) =
      k t e * dotProduct (x t (g.dst e)) (vx (g.src e)) := by simp
  have h2 : ∑ i : Fin n, (if g.dst e = i then k t e * dotProduct (x t (g.src e)) (vx i) else 0) =
      k t e * dotProduct (x t (g.src e)) (vx (g.dst e)) := by simp
  rw [h1, h2, dotProduct_comm (x t (g.dst e)) (vx (g.src e))]
  ring

private lemma profileCost0_hasDerivAt_r0_gww (P : CLRProfile)
    (hP : P = r0Profile ∨ P = gwwProfile) {r k : ℝ} (hr : 0 < r) (hk : 0 < k) :
    HasDerivAt (profileCost0 P r) (profileCostSlope P r k) k := by
  have hcons := (finite_step_whole_network_alternating_free_capital_ascent.1 P hP r hr).2.1
  have h1 : HasDerivAt (profileCost P r) (profileCostSlope P r k) k := by
    have hcont : ContinuousOn (profileCostSlope P r) (Set.Ioi (0 : ℝ)) := by
      unfold profileCostSlope
      refine ContinuousOn.div (by fun_prop)
        (continuousOn_const.mul (P.cont.mono Set.Ioi_subset_Ici_self)) ?_
      intro s hs
      exact mul_ne_zero hr.ne' (P.pos_on_pos hs).ne'
    have hmeas : StronglyMeasurableAtFilter (profileCostSlope P r) (nhds k) MeasureTheory.volume :=
      hcont.stronglyMeasurableAtFilter isOpen_Ioi k hk
    have hint : IntervalIntegrable (profileCostSlope P r) MeasureTheory.volume 1 k :=
      (hcont.mono fun s hs => by
        show 0 < s; rcases Set.mem_uIcc.mp hs with h | h <;> linarith).intervalIntegrable
    exact intervalIntegral.integral_hasDerivAt_right hint hmeas
      (hcont.continuousAt (isOpen_Ioi.mem_nhds hk))
  have heq : (fun s => profileCost0 P r s) =ᶠ[nhds k]
      (fun s => profileCost P r s + profileCost0 P r 1) := by
    filter_upwards [Ioi_mem_nhds hk] with s hs
    have hc := hcons 1 s (by norm_num) hs
    unfold profileCost at hc ⊢
    simp only [intervalIntegral.integral_same, sub_zero] at hc
    linarith
  exact (h1.add_const (profileCost0 P r 1)).congr_of_eventuallyEq heq

private lemma vecProfileClr_eq_mobility_form (P : CLRProfile) {D : ℕ} {η r k : ℝ}
    {u v : Fin D → ℝ} (hr : 0 < r) (hk : 0 < k) (hu : vecNormSq u = 1) (hv : vecNormSq v = 1) :
    vecProfileClr P η r u v k =
      η * P.R k * (dotProduct u v - profileCostSlope P r k) := by
  have hdot_le : |dotProduct u v| ≤ 1 := by
    have hcs : (dotProduct u v) ^ 2 ≤ vecNormSq u * vecNormSq v := by
      unfold vecNormSq dotProduct
      simpa only [sq] using Finset.sum_mul_sq_le_sq_mul_sq Finset.univ u v
    rw [hu, hv, mul_one] at hcs
    have hsq := Real.sqrt_le_sqrt hcs
    rwa [Real.sqrt_sq_eq_abs, Real.sqrt_one] at hsq
  have hcos : Real.cos (vecBondAngle u v) = dotProduct u v :=
    Real.cos_arccos (abs_le.mp hdot_le).1 (abs_le.mp hdot_le).2
  have hRne : P.R k ≠ 0 := (P.pos_on_pos hk).ne'
  unfold vecProfileClr profileClr profileCostSlope
  rw [hcos]
  field_simp [hr.ne', hRne]

private lemma dot_tangentProjVec_self {D : ℕ} {m H : Fin D → ℝ} (hm : vecNormSq m = 1) :
    dotProduct H (tangentProjVec m H) = vecNormSq (tangentProjVec m H) := by
  have hm' : dotProduct m m = 1 := hm
  simp only [vecNormSq, tangentProjVec, dotProduct_sub, sub_dotProduct, dotProduct_smul,
    smul_dotProduct, smul_eq_mul, dotProduct_comm H m, hm']
  ring

private lemma dot_llgRHS_field {γ α : ℝ} {m H : Fin 3 → ℝ} (hm : vecNormSq m = 1) :
    dotProduct H (llgRHS γ α m H) = α * vecNormSq (tangentProjVec m H) := by
  have hsplit : llgRHS γ α m H = (-γ) • cross3 m H + llgRHS 0 α m H := by
    funext a; simp [llgRHS]; ring
  rw [hsplit, dotProduct_add, llgRHS_zero_eq_smul_tangentProjVec α hm, dotProduct_smul,
    dotProduct_smul, smul_eq_mul, smul_eq_mul, dot_tangentProjVec_self hm]
  have horth : dotProduct H (cross3 m H) = 0 := by
    unfold cross3 dotProduct
    simp only [Fin.sum_univ_three, vec3_val_zero, vec3_val_one, vec3_val_two]
    ring
  rw [horth, mul_zero, zero_add]

private lemma hasDerivAt_s2SpectralFreeCap_general (P : CLRProfile)
    (hP : P = r0Profile ∨ P = gwwProfile) {n m : ℕ} (hn : 0 < n) (g : BondGraph n m)
    (r T_spec : ℝ) (h : ℝ → Fin n → Fin 3 → ℝ) (vh : Fin n → Fin 3 → ℝ)
    (x : ℝ → Fin n → Fin 3 → ℝ) (hx : ∀ s i, vecNormSq (x s i) = 1)
    (vx : Fin n → Fin 3 → ℝ) (k : ℝ → Fin m → ℝ) (vk : Fin m → ℝ) (t : ℝ)
    (hr : 0 < r) (hk_pos : ∀ e, 0 < k t e)
    (dh : ∀ i, HasDerivAt (fun s => h s i) (vh i) t)
    (dx : ∀ i, HasDerivAt (fun s => x s i) (vx i) t)
    (dk : ∀ e, HasDerivAt (fun s => k s e) (vk e) t) :
    HasDerivAt (fun s => s2SpectralFreeCap P g r T_spec (h s) (x s) (hx s) (k s))
      (∑ i : Fin n, dotProduct (specFreeField g T_spec (h t) (x t) (k t) i) (vx i) +
       ∑ e : Fin m, vk e * (dotProduct (x t (g.src e)) (x t (g.dst e)) - profileCostSlope P r (k t e)) +
       ∑ i : Fin n, dotProduct (vh i) (x t i)) t := by
  have hk_ev : ∀ᶠ s in nhds t, ∀ e : Fin m, 0 ≤ k s e := by
    have hall : ∀ e : Fin m, ∀ᶠ s in nhds t, 0 < k s e := fun e =>
      (dk e).continuousAt.eventually (isOpen_Ioi.mem_nhds (hk_pos e))
    filter_upwards [Filter.eventually_all.mpr hall] with s hs e
    exact (hs e).le
  have heq : (fun s => s2SpectralFreeCap P g r T_spec (h s) (x s) (hx s) (k s)) =ᶠ[nhds t]
      fun s =>
        (∑ e : Fin m, k s e * dotProduct (x s (g.src e)) (x s (g.dst e))) +
        (∑ i : Fin n, dotProduct (h s i) (x s i)) -
        (∑ e : Fin m, profileCost0 P r (k s e)) +
        T_spec * Real.log (participationRatio (gramMatrix (x s))) := by
    filter_upwards [hk_ev] with s hks
    unfold s2SpectralFreeCap
    rw [s2NetworkFreeCap_eq_sdNetworkFreeCap_all P g r (h s) (x s) (hx s) (k s) hks]
    rfl
  have hd_align := hasDerivAt_sd_alignment g x k vx vk t dx dk
  have hd_h : HasDerivAt (fun s => ∑ i : Fin n, dotProduct (h s i) (x s i))
      (∑ i : Fin n, (dotProduct (vh i) (x t i) + dotProduct (h t i) (vx i))) t := by
    have hd_hc : ∀ i a, HasDerivAt (fun s => h s i a) (vh i a) t := fun i a =>
      (hasDerivAt_pi.mp (dh i)) a
    have hd_xc : ∀ i a, HasDerivAt (fun s => x s i a) (vx i a) t := fun i a =>
      (hasDerivAt_pi.mp (dx i)) a
    have hd_i : ∀ i : Fin n, HasDerivAt (fun s => dotProduct (h s i) (x s i))
        (dotProduct (vh i) (x t i) + dotProduct (h t i) (vx i)) t := by
      intro i
      have h1 : HasDerivAt (fun s => ∑ a : Fin 3, h s i a * x s i a)
          (∑ a : Fin 3, (vh i a * x t i a + h t i a * vx i a)) t :=
        HasDerivAt.fun_sum (u := (Finset.univ : Finset (Fin 3))) fun a _ =>
          (hd_hc i a).fun_mul (hd_xc i a)
      refine h1.congr_deriv ?_
      unfold dotProduct; rw [Finset.sum_add_distrib]
    have hsum := HasDerivAt.sum (u := (Finset.univ : Finset (Fin n))) fun i _ => hd_i i
    convert hsum using 1; funext s; simp
  have hd_cost : HasDerivAt (fun s => ∑ e : Fin m, profileCost0 P r (k s e))
      (∑ e : Fin m, profileCostSlope P r (k t e) * vk e) t := by
    have hsum := HasDerivAt.sum (u := (Finset.univ : Finset (Fin m))) fun e _ =>
      (profileCost0_hasDerivAt_r0_gww P hP hr (hk_pos e)).comp t (dk e)
    convert hsum using 1; funext s; simp
  have hd_spec := (hasDerivAt_log_PR_curve hn x hx vx t dx).const_mul T_spec
  have hcomb := ((hd_align.add hd_h).sub hd_cost).add hd_spec
  refine (hcomb.congr_of_eventuallyEq heq).congr_deriv ?_
  have hspec_rew : T_spec * ∑ i : Fin n, dotProduct (spectralRepulsionField 1 (x t) i) (vx i) =
      ∑ i : Fin n, dotProduct (spectralRepulsionField T_spec (x t) i) (vx i) := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    unfold spectralRepulsionField
    simp only [smul_dotProduct, smul_eq_mul]
    ring
  rw [hspec_rew, Finset.sum_add_distrib]
  have hfield : ∑ i : Fin n, dotProduct (specFreeField g T_spec (h t) (x t) (k t) i) (vx i) =
      (∑ i : Fin n, dotProduct (siteField g (k t) (x t) i) (vx i)) +
      (∑ i : Fin n, dotProduct (h t i) (vx i)) +
      (∑ i : Fin n, dotProduct (spectralRepulsionField T_spec (x t) i) (vx i)) := by
    unfold specFreeField effField
    simp_rw [add_dotProduct, Finset.sum_add_distrib]
  have hbond : ∑ e : Fin m,
      vk e * (dotProduct (x t (g.src e)) (x t (g.dst e)) - profileCostSlope P r (k t e)) =
      (∑ e : Fin m, vk e * dotProduct (x t (g.src e)) (x t (g.dst e))) -
      (∑ e : Fin m, profileCostSlope P r (k t e) * vk e) := by
    rw [← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun e _ => by ring
  rw [hfield, hbond]
  ring

/-- `clrCostSlope r k = 2k / (r R₀(k))` has strictly positive derivative on `k > 0`
(directly from `BesselTuran.scha_sharp` and `R0Monotone.hasDerivAt_I1_second_moment`). -/
private lemma clrCostSlope_hasDerivAt_pos {r k : ℝ} (hr : 0 < r) (hk : 0 < k) :
    ∃ d : ℝ, 0 < d ∧ HasDerivAt (clrCostSlope r) d k := by
  have hRpos : 0 < R0 k := div_pos (I1_pos k hk) (I0_pos k)
  have hI0pos : 0 < I0 k := I0_pos k
  have hI1d : HasDerivAt I1 (I2c k) k := hasDerivAt_I1_second_moment k
  have hI0d : HasDerivAt I0 (I1 k) k := Foundation.Bessel.hasDerivAt_I0 k
  have hI2c_eq : I2c k = I0 k - I1 k / k := by
    have hrec := In_recurrence 0 k
    simp only [Nat.cast_zero, zero_add, In_zero, In_one, one_mul] at hrec
    have h2 := I2c_eq k
    have hkne : k ≠ 0 := hk.ne'
    field_simp [hkne] at hrec ⊢
    nlinarith [hrec, h2]
  have hR0d : HasDerivAt R0 (1 - R0 k ^ 2 - R0 k / k) k := by
    have hq : HasDerivAt R0 ((I2c k * I0 k - I1 k * I1 k) / I0 k ^ 2) k :=
      hI1d.div hI0d hI0pos.ne'
    refine hq.congr_deriv ?_
    rw [hI2c_eq]
    unfold R0
    field_simp [hI0pos.ne', hk.ne']
    ring
  have hd : HasDerivAt (clrCostSlope r)
      (2 * (2 * R0 k - k * (1 - R0 k ^ 2)) / (r * R0 k ^ 2)) k := by
    have hnum : HasDerivAt (fun x : ℝ => 2 * x) 2 k := by
      simpa using (hasDerivAt_id k).const_mul (2 : ℝ)
    have hden : HasDerivAt (fun x : ℝ => r * R0 x) (r * (1 - R0 k ^ 2 - R0 k / k)) k :=
      hR0d.const_mul r
    have hq := hnum.div hden (mul_ne_zero hr.ne' hRpos.ne')
    refine hq.congr_deriv ?_
    field_simp [hr.ne', hRpos.ne', hk.ne']
    ring
  have hsharp := scha_sharp k hk
  refine ⟨2 * (2 * R0 k - k * (1 - R0 k ^ 2)) / (r * R0 k ^ 2), ?_, hd⟩
  have hpos_num : 0 < 2 * (2 * R0 k - k * (1 - R0 k ^ 2)) := by linarith
  have hpos_den : 0 < r * R0 k ^ 2 := mul_pos hr (sq_pos_of_pos hRpos)
  exact div_pos hpos_num hpos_den

private lemma clrCostSlope_strictMonoOn {r : ℝ} (hr : 0 < r) :
    StrictMonoOn (clrCostSlope r) (Set.Ioi 0) := by
  refine strictMonoOn_of_deriv_pos (convex_Ioi (0 : ℝ)) ?_ ?_
  · intro x hx
    obtain ⟨_, _, hd⟩ := clrCostSlope_hasDerivAt_pos hr hx
    exact hd.continuousAt.continuousWithinAt
  · intro x hx
    have hx' : 0 < x := by rwa [interior_Ioi] at hx
    obtain ⟨d, hdpos, hd⟩ := clrCostSlope_hasDerivAt_pos hr hx'
    rw [hd.deriv]; exact hdpos

/-- Single-bond free capital `c * k - clrCost r k` attains its maximum over `k > 0` at `k*`
solving `clrCostSlope r k* = c`. -/
private lemma single_bond_le_at_fixedPoint {r c kstar k : ℝ} (hr : 0 < r) (hkstar : 0 < kstar)
    (hk : 0 < k) (hfp : clrCostSlope r kstar = c) :
    c * k - clrCost r k ≤ c * kstar - clrCost r kstar := by
  have hmono := clrCostSlope_strictMonoOn hr
  let f : ℝ → ℝ := fun x => c * x - clrCost r x
  have hdiff : ∀ x ∈ Set.Ioi (0 : ℝ), HasDerivAt f (c - clrCostSlope r x) x := fun x hx =>
    ((hasDerivAt_id x).const_mul c |>.congr_deriv (by ring)).sub (clrCost_hasDerivAt r x hx)
  rcases lt_trichotomy k kstar with hlt | rfl | hgt
  · have hinc : MonotoneOn f (Set.Icc k kstar) := by
      refine monotoneOn_of_deriv_nonneg (convex_Icc k kstar)
        (fun x hx => (hdiff x (lt_of_lt_of_le hk hx.1)).continuousAt.continuousWithinAt)
        (fun x hx => (hdiff x (lt_of_lt_of_le hk (interior_subset hx).1)).differentiableAt.differentiableWithinAt)
        fun x hx => ?_
      have hx' : x ∈ Set.Ioo k kstar := by rwa [interior_Icc] at hx
      rw [(hdiff x (lt_trans hk hx'.1)).deriv, ← hfp]
      exact sub_nonneg.mpr (hmono (lt_trans hk hx'.1) hkstar hx'.2).le
    exact hinc ⟨le_rfl, hlt.le⟩ ⟨hlt.le, le_rfl⟩ hlt.le
  · exact le_rfl
  · have hdec : AntitoneOn f (Set.Icc kstar k) := by
      refine antitoneOn_of_deriv_nonpos (convex_Icc kstar k)
        (fun x hx => (hdiff x (lt_of_lt_of_le hkstar hx.1)).continuousAt.continuousWithinAt)
        (fun x hx => (hdiff x (lt_of_lt_of_le hkstar (interior_subset hx).1)).differentiableAt.differentiableWithinAt)
        fun x hx => ?_
      have hx' : x ∈ Set.Ioo kstar k := by rwa [interior_Icc] at hx
      rw [(hdiff x (lt_trans hkstar hx'.1)).deriv, ← hfp]
      exact sub_nonpos.mpr (hmono hkstar (lt_trans hkstar hx'.1) hx'.1).le
    exact hdec ⟨le_rfl, hgt.le⟩ ⟨hgt.le, le_rfl⟩ hgt.le

private lemma profileCost0_r0_eq_clrCost_add_const {r k : ℝ} (hr : 0 < r) (hk : 0 < k) :
    profileCost0 r0Profile r k = clrCost r k + profileCost0 r0Profile r 1 := by
  have hcons := (finite_step_whole_network_alternating_free_capital_ascent.1 r0Profile (Or.inl rfl) r hr).2.1
  have hc := hcons 1 k (by norm_num) hk
  have hprof : profileCost r0Profile r k = clrCost r k := by
    unfold profileCost clrCost profileCostSlope clrCostSlope r0Profile
    rfl
  have hprof1 : profileCost r0Profile r 1 = 0 := by
    unfold profileCost; exact intervalIntegral.integral_same
  linarith

private lemma scha_clr_fixedPoint_existsUnique {r c : ℝ} (hr : 0 < r) (hcr : 4 < c * r) :
    ∃! kstar : ℝ, 0 < kstar ∧ clrCostSlope r kstar = c := by
  have hc2 : 2 < c * r / 2 := by linarith
  obtain ⟨kstar, ⟨hkpos, hkeq⟩, huniq⟩ := scha_fixed_point_existsUnique_uncond hc2
  have hiff : ∀ k : ℝ, (0 < k ∧ clrCostSlope r k = c) ↔ (0 < k ∧ k = (c * r / 2) * R0 k) := by
    intro k
    constructor
    · rintro ⟨hk, hsl⟩
      refine ⟨hk, ?_⟩
      have hRpos : 0 < R0 k := div_pos (I1_pos k hk) (I0_pos k)
      unfold clrCostSlope at hsl
      have h1 : 2 * k = c * (r * R0 k) := (div_eq_iff (mul_ne_zero hr.ne' hRpos.ne')).mp hsl
      linarith
    · rintro ⟨hk, hke⟩
      refine ⟨hk, ?_⟩
      have hRpos : 0 < R0 k := div_pos (I1_pos k hk) (I0_pos k)
      unfold clrCostSlope
      rw [div_eq_iff (mul_ne_zero hr.ne' hRpos.ne')]
      linarith
  refine ⟨kstar, (hiff kstar).mpr ⟨hkpos, hkeq⟩, fun k hk => huniq k ((hiff k).mp hk)⟩

/-- Every vector of `c4Cone u` has unit squared norm for `u ∈ [0, 1]`. -/
lemma c4Cone_unit {u : ℝ} (hu0 : 0 ≤ u) (hu1 : u ≤ 1) (i : Fin 4) :
    vecNormSq (c4Cone u i) = 1 := by
  have h1 : 0 ≤ 1 - u := sub_nonneg.mpr hu1
  fin_cases i
  · change vecNormSq (c4Cone u 0) = 1
    simp only [c4Cone_0, vecNormSq, dotProduct, Fin.sum_univ_three,
      vec3_val_zero, vec3_val_one, vec3_val_two, mul_zero, Real.mul_self_sqrt h1,
      Real.mul_self_sqrt hu0]; ring
  · change vecNormSq (c4Cone u 1) = 1
    simp only [c4Cone_1, vecNormSq, dotProduct, Fin.sum_univ_three,
      vec3_val_zero, vec3_val_one, vec3_val_two, mul_zero, Real.mul_self_sqrt h1,
      Real.mul_self_sqrt hu0]; ring
  · change vecNormSq (c4Cone u 2) = 1
    simp only [c4Cone_2, vecNormSq, dotProduct, Fin.sum_univ_three,
      vec3_val_zero, vec3_val_one, vec3_val_two, mul_zero, neg_mul, mul_neg, neg_neg,
      Real.mul_self_sqrt h1, Real.mul_self_sqrt hu0]; ring
  · change vecNormSq (c4Cone u 3) = 1
    simp only [c4Cone_3, vecNormSq, dotProduct, Fin.sum_univ_three,
      vec3_val_zero, vec3_val_one, vec3_val_two, mul_zero, neg_mul, mul_neg, neg_neg,
      Real.mul_self_sqrt h1, Real.mul_self_sqrt hu0]; ring

private lemma c4Cone_edge_dot {u : ℝ} (hu0 : 0 ≤ u) (e : Fin 4) :
    dotProduct (c4Cone u (c4Graph.src e)) (c4Cone u (c4Graph.dst e)) = u := by
  fin_cases e
  · change dotProduct (c4Cone u 0) (c4Cone u 1) = u
    simp only [c4Cone_0, c4Cone_1, dotProduct, Fin.sum_univ_three,
      vec3_val_zero, vec3_val_one, vec3_val_two, mul_zero, zero_mul, add_zero, zero_add,
      Real.mul_self_sqrt hu0]
  · change dotProduct (c4Cone u 1) (c4Cone u 2) = u
    simp only [c4Cone_1, c4Cone_2, dotProduct, Fin.sum_univ_three,
      vec3_val_zero, vec3_val_one, vec3_val_two, mul_zero, zero_mul, add_zero, zero_add,
      Real.mul_self_sqrt hu0]
  · change dotProduct (c4Cone u 2) (c4Cone u 3) = u
    simp only [c4Cone_2, c4Cone_3, dotProduct, Fin.sum_univ_three,
      vec3_val_zero, vec3_val_one, vec3_val_two, mul_zero, zero_mul, add_zero, zero_add,
      Real.mul_self_sqrt hu0]
  · change dotProduct (c4Cone u 3) (c4Cone u 0) = u
    simp only [c4Cone_3, c4Cone_0, dotProduct, Fin.sum_univ_three,
      vec3_val_zero, vec3_val_one, vec3_val_two, mul_zero, zero_mul, add_zero, zero_add,
      Real.mul_self_sqrt hu0]

private lemma c4Cone_nematicCov {u : ℝ} (hu0 : 0 ≤ u) (hu1 : u ≤ 1) :
    nematicCov (c4Cone u) = Matrix.diagonal ![(1 - u) / 2, (1 - u) / 2, u] := by
  have h1 : 0 ≤ 1 - u := sub_nonneg.mpr hu1
  have hsq1 : Real.sqrt (1 - u) * Real.sqrt (1 - u) = 1 - u := Real.mul_self_sqrt h1
  have hsq2 : Real.sqrt u * Real.sqrt u = u := Real.mul_self_sqrt hu0
  ext a b
  fin_cases a <;> fin_cases b <;>
    (first
      | (change (∑ i : Fin 4, c4Cone u i 0 * c4Cone u i 0) / (4 : ℝ) = (1 - u) / 2)
      | (change (∑ i : Fin 4, c4Cone u i 0 * c4Cone u i 1) / (4 : ℝ) = 0)
      | (change (∑ i : Fin 4, c4Cone u i 0 * c4Cone u i 2) / (4 : ℝ) = 0)
      | (change (∑ i : Fin 4, c4Cone u i 1 * c4Cone u i 0) / (4 : ℝ) = 0)
      | (change (∑ i : Fin 4, c4Cone u i 1 * c4Cone u i 1) / (4 : ℝ) = (1 - u) / 2)
      | (change (∑ i : Fin 4, c4Cone u i 1 * c4Cone u i 2) / (4 : ℝ) = 0)
      | (change (∑ i : Fin 4, c4Cone u i 2 * c4Cone u i 0) / (4 : ℝ) = 0)
      | (change (∑ i : Fin 4, c4Cone u i 2 * c4Cone u i 1) / (4 : ℝ) = 0)
      | (change (∑ i : Fin 4, c4Cone u i 2 * c4Cone u i 2) / (4 : ℝ) = u)) <;>
    simp only [Fin.sum_univ_four, c4Cone_0, c4Cone_1, c4Cone_2, c4Cone_3,
      vec3_val_zero, vec3_val_one, vec3_val_two, mul_zero, zero_mul, neg_mul, mul_neg, neg_neg,
      hsq1, hsq2] <;>
    ring

private lemma c4Cone_PR {u : ℝ} (hu0 : 0 ≤ u) (hu1 : u ≤ 1) :
    participationRatio (gramMatrix (c4Cone u)) = 2 / (1 - 2 * u + 3 * u ^ 2) := by
  have hB := unit_sphere_participationRatio_bounds (by decide : 0 < 4) (c4Cone u)
    (c4Cone_unit hu0 hu1)
  rw [hB.2.2.2.1, c4Cone_nematicCov hu0 hu1]
  have hfrob : frobSq (Matrix.diagonal ![(1 - u) / 2, (1 - u) / 2, u]) =
      (1 - 2 * u + 3 * u ^ 2) / 2 := by
    unfold frobSq
    simp only [Fin.sum_univ_three, Matrix.diagonal_apply,
      vec3_val_zero, vec3_val_one, vec3_val_two, ↓reduceIte,
      show (0 : Fin 3) ≠ 1 by decide, show (0 : Fin 3) ≠ 2 by decide,
      show (1 : Fin 3) ≠ 0 by decide, show (1 : Fin 3) ≠ 2 by decide,
      show (2 : Fin 3) ≠ 0 by decide, show (2 : Fin 3) ≠ 1 by decide]
    ring
  rw [hfrob]
  have hden : 0 < 1 - 2 * u + 3 * u ^ 2 := by nlinarith [sq_nonneg (3 * u - 1)]
  field_simp [hden.ne']

private lemma c4Cone_siteField (u k : ℝ) (i : Fin 4) :
    siteField c4Graph (fun _ => k) (c4Cone u) i = ![0, 0, 2 * k * Real.sqrt u] := by
  have hsf : ∀ j : Fin 4, ∀ a : Fin 3,
      siteField c4Graph (fun _ => k) (c4Cone u) j a =
      ((if (0 : Fin 4) = j then k else 0) * c4Cone u 1 a +
       (if (1 : Fin 4) = j then k else 0) * c4Cone u 0 a) +
      ((if (1 : Fin 4) = j then k else 0) * c4Cone u 2 a +
       (if (2 : Fin 4) = j then k else 0) * c4Cone u 1 a) +
      ((if (2 : Fin 4) = j then k else 0) * c4Cone u 3 a +
       (if (3 : Fin 4) = j then k else 0) * c4Cone u 2 a) +
      ((if (3 : Fin 4) = j then k else 0) * c4Cone u 0 a +
       (if (0 : Fin 4) = j then k else 0) * c4Cone u 3 a) := by
    intro j a
    unfold siteField
    simp only [Finset.sum_apply, Fin.sum_univ_four, Pi.add_apply, Pi.smul_apply, smul_eq_mul,
      c4Graph_src, c4Graph_dst_0, c4Graph_dst_1, c4Graph_dst_2, c4Graph_dst_3]
    rfl
  funext a
  rw [hsf i a]
  fin_cases i <;> fin_cases a <;>
    (first
      | (change ((if (0 : Fin 4) = 0 then k else 0) * c4Cone u 1 0 + (if (1 : Fin 4) = 0 then k else 0) * c4Cone u 0 0) +
                ((if (1 : Fin 4) = 0 then k else 0) * c4Cone u 2 0 + (if (2 : Fin 4) = 0 then k else 0) * c4Cone u 1 0) +
                ((if (2 : Fin 4) = 0 then k else 0) * c4Cone u 3 0 + (if (3 : Fin 4) = 0 then k else 0) * c4Cone u 2 0) +
                ((if (3 : Fin 4) = 0 then k else 0) * c4Cone u 0 0 + (if (0 : Fin 4) = 0 then k else 0) * c4Cone u 3 0) = 0)
      | (change ((if (0 : Fin 4) = 0 then k else 0) * c4Cone u 1 1 + (if (1 : Fin 4) = 0 then k else 0) * c4Cone u 0 1) +
                ((if (1 : Fin 4) = 0 then k else 0) * c4Cone u 2 1 + (if (2 : Fin 4) = 0 then k else 0) * c4Cone u 1 1) +
                ((if (2 : Fin 4) = 0 then k else 0) * c4Cone u 3 1 + (if (3 : Fin 4) = 0 then k else 0) * c4Cone u 2 1) +
                ((if (3 : Fin 4) = 0 then k else 0) * c4Cone u 0 1 + (if (0 : Fin 4) = 0 then k else 0) * c4Cone u 3 1) = 0)
      | (change ((if (0 : Fin 4) = 0 then k else 0) * c4Cone u 1 2 + (if (1 : Fin 4) = 0 then k else 0) * c4Cone u 0 2) +
                ((if (1 : Fin 4) = 0 then k else 0) * c4Cone u 2 2 + (if (2 : Fin 4) = 0 then k else 0) * c4Cone u 1 2) +
                ((if (2 : Fin 4) = 0 then k else 0) * c4Cone u 3 2 + (if (3 : Fin 4) = 0 then k else 0) * c4Cone u 2 2) +
                ((if (3 : Fin 4) = 0 then k else 0) * c4Cone u 0 2 + (if (0 : Fin 4) = 0 then k else 0) * c4Cone u 3 2) = 2 * k * Real.sqrt u)
      | (change ((if (0 : Fin 4) = 1 then k else 0) * c4Cone u 1 0 + (if (1 : Fin 4) = 1 then k else 0) * c4Cone u 0 0) +
                ((if (1 : Fin 4) = 1 then k else 0) * c4Cone u 2 0 + (if (2 : Fin 4) = 1 then k else 0) * c4Cone u 1 0) +
                ((if (2 : Fin 4) = 1 then k else 0) * c4Cone u 3 0 + (if (3 : Fin 4) = 1 then k else 0) * c4Cone u 2 0) +
                ((if (3 : Fin 4) = 1 then k else 0) * c4Cone u 0 0 + (if (0 : Fin 4) = 1 then k else 0) * c4Cone u 3 0) = 0)
      | (change ((if (0 : Fin 4) = 1 then k else 0) * c4Cone u 1 1 + (if (1 : Fin 4) = 1 then k else 0) * c4Cone u 0 1) +
                ((if (1 : Fin 4) = 1 then k else 0) * c4Cone u 2 1 + (if (2 : Fin 4) = 1 then k else 0) * c4Cone u 1 1) +
                ((if (2 : Fin 4) = 1 then k else 0) * c4Cone u 3 1 + (if (3 : Fin 4) = 1 then k else 0) * c4Cone u 2 1) +
                ((if (3 : Fin 4) = 1 then k else 0) * c4Cone u 0 1 + (if (0 : Fin 4) = 1 then k else 0) * c4Cone u 3 1) = 0)
      | (change ((if (0 : Fin 4) = 1 then k else 0) * c4Cone u 1 2 + (if (1 : Fin 4) = 1 then k else 0) * c4Cone u 0 2) +
                ((if (1 : Fin 4) = 1 then k else 0) * c4Cone u 2 2 + (if (2 : Fin 4) = 1 then k else 0) * c4Cone u 1 2) +
                ((if (2 : Fin 4) = 1 then k else 0) * c4Cone u 3 2 + (if (3 : Fin 4) = 1 then k else 0) * c4Cone u 2 2) +
                ((if (3 : Fin 4) = 1 then k else 0) * c4Cone u 0 2 + (if (0 : Fin 4) = 1 then k else 0) * c4Cone u 3 2) = 2 * k * Real.sqrt u)
      | (change ((if (0 : Fin 4) = 2 then k else 0) * c4Cone u 1 0 + (if (1 : Fin 4) = 2 then k else 0) * c4Cone u 0 0) +
                ((if (1 : Fin 4) = 2 then k else 0) * c4Cone u 2 0 + (if (2 : Fin 4) = 2 then k else 0) * c4Cone u 1 0) +
                ((if (2 : Fin 4) = 2 then k else 0) * c4Cone u 3 0 + (if (3 : Fin 4) = 2 then k else 0) * c4Cone u 2 0) +
                ((if (3 : Fin 4) = 2 then k else 0) * c4Cone u 0 0 + (if (0 : Fin 4) = 2 then k else 0) * c4Cone u 3 0) = 0)
      | (change ((if (0 : Fin 4) = 2 then k else 0) * c4Cone u 1 1 + (if (1 : Fin 4) = 2 then k else 0) * c4Cone u 0 1) +
                ((if (1 : Fin 4) = 2 then k else 0) * c4Cone u 2 1 + (if (2 : Fin 4) = 2 then k else 0) * c4Cone u 1 1) +
                ((if (2 : Fin 4) = 2 then k else 0) * c4Cone u 3 1 + (if (3 : Fin 4) = 2 then k else 0) * c4Cone u 2 1) +
                ((if (3 : Fin 4) = 2 then k else 0) * c4Cone u 0 1 + (if (0 : Fin 4) = 2 then k else 0) * c4Cone u 3 1) = 0)
      | (change ((if (0 : Fin 4) = 2 then k else 0) * c4Cone u 1 2 + (if (1 : Fin 4) = 2 then k else 0) * c4Cone u 0 2) +
                ((if (1 : Fin 4) = 2 then k else 0) * c4Cone u 2 2 + (if (2 : Fin 4) = 2 then k else 0) * c4Cone u 1 2) +
                ((if (2 : Fin 4) = 2 then k else 0) * c4Cone u 3 2 + (if (3 : Fin 4) = 2 then k else 0) * c4Cone u 2 2) +
                ((if (3 : Fin 4) = 2 then k else 0) * c4Cone u 0 2 + (if (0 : Fin 4) = 2 then k else 0) * c4Cone u 3 2) = 2 * k * Real.sqrt u)
      | (change ((if (0 : Fin 4) = 3 then k else 0) * c4Cone u 1 0 + (if (1 : Fin 4) = 3 then k else 0) * c4Cone u 0 0) +
                ((if (1 : Fin 4) = 3 then k else 0) * c4Cone u 2 0 + (if (2 : Fin 4) = 3 then k else 0) * c4Cone u 1 0) +
                ((if (2 : Fin 4) = 3 then k else 0) * c4Cone u 3 0 + (if (3 : Fin 4) = 3 then k else 0) * c4Cone u 2 0) +
                ((if (3 : Fin 4) = 3 then k else 0) * c4Cone u 0 0 + (if (0 : Fin 4) = 3 then k else 0) * c4Cone u 3 0) = 0)
      | (change ((if (0 : Fin 4) = 3 then k else 0) * c4Cone u 1 1 + (if (1 : Fin 4) = 3 then k else 0) * c4Cone u 0 1) +
                ((if (1 : Fin 4) = 3 then k else 0) * c4Cone u 2 1 + (if (2 : Fin 4) = 3 then k else 0) * c4Cone u 1 1) +
                ((if (2 : Fin 4) = 3 then k else 0) * c4Cone u 3 1 + (if (3 : Fin 4) = 3 then k else 0) * c4Cone u 2 1) +
                ((if (3 : Fin 4) = 3 then k else 0) * c4Cone u 0 1 + (if (0 : Fin 4) = 3 then k else 0) * c4Cone u 3 1) = 0)
      | (change ((if (0 : Fin 4) = 3 then k else 0) * c4Cone u 1 2 + (if (1 : Fin 4) = 3 then k else 0) * c4Cone u 0 2) +
                ((if (1 : Fin 4) = 3 then k else 0) * c4Cone u 2 2 + (if (2 : Fin 4) = 3 then k else 0) * c4Cone u 1 2) +
                ((if (2 : Fin 4) = 3 then k else 0) * c4Cone u 3 2 + (if (3 : Fin 4) = 3 then k else 0) * c4Cone u 2 2) +
                ((if (3 : Fin 4) = 3 then k else 0) * c4Cone u 0 2 + (if (0 : Fin 4) = 3 then k else 0) * c4Cone u 3 2) = 2 * k * Real.sqrt u)) <;>
    simp only [c4Cone_0, c4Cone_1, c4Cone_2, c4Cone_3, vec3_val_zero, vec3_val_one, vec3_val_two,
      ↓reduceIte,
      show (0 : Fin 4) ≠ 1 by decide, show (0 : Fin 4) ≠ 2 by decide, show (0 : Fin 4) ≠ 3 by decide,
      show (1 : Fin 4) ≠ 0 by decide, show (1 : Fin 4) ≠ 2 by decide, show (1 : Fin 4) ≠ 3 by decide,
      show (2 : Fin 4) ≠ 0 by decide, show (2 : Fin 4) ≠ 1 by decide, show (2 : Fin 4) ≠ 3 by decide,
      show (3 : Fin 4) ≠ 0 by decide, show (3 : Fin 4) ≠ 1 by decide, show (3 : Fin 4) ≠ 2 by decide] <;>
    ring

private lemma c4Cone_tangentForce_zero {u k T_spec : ℝ} (hu0 : 0 ≤ u) (hu1 : u ≤ 1)
    (hstat : 4 * k - 2 * T_spec * (3 * u - 1) / (1 - 2 * u + 3 * u ^ 2) = 0)
    (i : Fin 4) :
    tangentProjVec (c4Cone u i) (specFreeField c4Graph T_spec 0 (c4Cone u) (fun _ => k) i) = 0 := by
  have hden : 0 < 1 - 2 * u + 3 * u ^ 2 := by nlinarith [sq_nonneg (3 * u - 1)]
  have hPR := c4Cone_PR hu0 hu1
  have hcov := c4Cone_nematicCov hu0 hu1
  have hbal : 2 * k * (1 - 2 * u + 3 * u ^ 2) = T_spec * (3 * u - 1) := by
    have hdiv : 2 * T_spec * (3 * u - 1) / (1 - 2 * u + 3 * u ^ 2) = 4 * k := by linarith
    have hmul := (div_eq_iff hden.ne').mp hdiv
    linarith
  set c0 : ℝ := -(T_spec * (1 - u) / (1 - 2 * u + 3 * u ^ 2))
  set c2 : ℝ := 2 * k - 2 * T_spec * u / (1 - 2 * u + 3 * u ^ 2)
  have hc_eq : c2 = c0 := by
    dsimp only [c0, c2]
    have hmul : (2 * k - 2 * T_spec * u / (1 - 2 * u + 3 * u ^ 2)) * (1 - 2 * u + 3 * u ^ 2) =
        -(T_spec * (1 - u) / (1 - 2 * u + 3 * u ^ 2)) * (1 - 2 * u + 3 * u ^ 2) := by
      rw [sub_mul, div_mul_cancel₀ _ hden.ne', neg_mul, div_mul_cancel₀ _ hden.ne']
      linarith [hbal]
    exact mul_right_cancel₀ hden.ne' hmul
  have hspec_eq : specFreeField c4Graph T_spec 0 (c4Cone u) (fun _ => k) i = c0 • c4Cone u i := by
    have hmulv : ∀ v : Fin 3 → ℝ,
        Matrix.diagonal ![(1 - u) / 2, (1 - u) / 2, u] *ᵥ v =
          ![((1 - u) / 2) * v 0, ((1 - u) / 2) * v 1, u * v 2] := by
      intro v; funext a
      fin_cases a <;>
        (first
          | (change (Matrix.diagonal ![(1 - u) / 2, (1 - u) / 2, u] *ᵥ v) 0 = ((1 - u) / 2) * v 0)
          | (change (Matrix.diagonal ![(1 - u) / 2, (1 - u) / 2, u] *ᵥ v) 1 = ((1 - u) / 2) * v 1)
          | (change (Matrix.diagonal ![(1 - u) / 2, (1 - u) / 2, u] *ᵥ v) 2 = u * v 2)) <;>
        simp [Matrix.mulVec, dotProduct, Matrix.diagonal_apply, vec3_val_two]
    have hthird : c4Cone u i 2 = Real.sqrt u := by
      fin_cases i <;> simp [c4Cone_0, c4Cone_1, c4Cone_2, c4Cone_3, vec3_val_two]
    funext a
    unfold specFreeField effField spectralRepulsionField
    rw [c4Cone_siteField, hPR, hcov, hmulv]
    fin_cases a
    · change (0 : ℝ) + 0 +
          (-(4 * T_spec * (2 / (1 - 2 * u + 3 * u ^ 2)) / (4 : ℝ))) * (((1 - u) / 2) * c4Cone u i 0) =
        c0 * c4Cone u i 0
      dsimp only [c0]; field_simp [hden.ne']; ring
    · change (0 : ℝ) + 0 +
          (-(4 * T_spec * (2 / (1 - 2 * u + 3 * u ^ 2)) / (4 : ℝ))) * (((1 - u) / 2) * c4Cone u i 1) =
        c0 * c4Cone u i 1
      dsimp only [c0]; field_simp [hden.ne']; ring
    · change 2 * k * Real.sqrt u + 0 +
          (-(4 * T_spec * (2 / (1 - 2 * u + 3 * u ^ 2)) / (4 : ℝ))) * (u * c4Cone u i 2) =
        c0 * c4Cone u i 2
      rw [← hc_eq, hthird]; dsimp only [c2]; field_simp [hden.ne']; ring
  rw [hspec_eq]
  funext a
  unfold tangentProjVec
  have hnorm : dotProduct (c4Cone u i) (c4Cone u i) = 1 := c4Cone_unit hu0 hu1 i
  rw [dotProduct_smul, smul_eq_mul, hnorm]
  simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply]
  ring

end PrivateHelpers

/-! ## Section 2 — Pillar 1: Gram Rényi-2 Bridge, Nematic Force, Limits & Thermal Separation -/

section Pillar1

/-- **Node 1 (`gram_density_renyi2_hankel_bridge_and_od_equivariance`, `.mathematics`):**
1. For `0 < n` and unit-sphere oscillators `z : Fin n → Fin D → ℝ`, `gramDensity z` and
   `nematicCov z` are PSD with trace `1`, share exact purity `Tr(ρ_gram²) = Tr(C_z²) = ‖C_z‖_F²
   = PR(G(z))⁻¹ > 0` and Rényi-2 entropy `S₂(ρ_gram) = S₂(C_z) = log PR(G(z)) ∈ [0, min(log n, log D)]`,
   with `S₂ = 0 ↔ ∀ i j, z i = z j ∨ z i = -z j`.
2. Direct `HankelRealizationEntanglement` identity at uniform prior `1/n` (algebraically for any
   nonnegative matrix `P`, interpreting as normalized past/future density matrices when rows are
   stochastic `∑_v P u v = 1`):
   `gramDensity (condAmp P) = rhoPast (1/n) P`, `nematicCov (condAmp P) = rhoFut (1/n) P`,
   `renyi2Entropy (gramDensity (condAmp P)) = renyi2Entropy (rhoPast (1/n) P)`, and
   `renyi2Entropy (gramDensity (condAmp P)) = renyi2Entropy (rhoFut (1/n) P)`.
3. Exact sitewise ambient `HasDerivAt` of `T_spec · log PR(G(z))`, radial cancellation on tangent
   directions (`dot (z i₀) δ = 0`), exact nematic Lohe tangent force equivalence on the symmetric
   coupling matrix `symBondWeightMat g k` (matching
   `SpectralLoheNystromDuality.nematicLohe_sitewise_directional_deriv`):
   `tangentProjVec (z i₀) (specFreeField g T_spec 0 z k i₀) =
    (-2) • tangentProjVec (z i₀) (nematicAmbientGrad (symBondWeightMat g k) (sfNematicGamma T_spec z) z i₀)`,
   and exact self-tuning coincidence `sfNematicGamma (p · I_φ) z = selfTuningGamma p (symBondWeightMat g k) z`.
4. Exact global `O(D)` equivariance (`Qᵀ Q = 1`) of `gramDensity`, `renyi2Entropy`,
   `spectralRepulsionField`, and `tangentProjVec`, with explicit `det reflect2 = -1` witness. -/
theorem gram_density_renyi2_hankel_bridge_and_od_equivariance :
    (∀ {n D : ℕ}, 0 < n → ∀ (z : Fin n → Fin D → ℝ), (∀ i, normSq (z i) = 1) →
      (gramDensity z).PosSemidef ∧ (nematicCov z).PosSemidef ∧
      Matrix.trace (gramDensity z) = 1 ∧ Matrix.trace (nematicCov z) = 1 ∧
      0 < Matrix.trace (gramDensity z * gramDensity z) ∧
      Matrix.trace (gramDensity z * gramDensity z) = Matrix.trace (nematicCov z * nematicCov z) ∧
      Matrix.trace (gramDensity z * gramDensity z) = frobSq (nematicCov z) ∧
      Matrix.trace (gramDensity z * gramDensity z) = (participationRatio (gramMatrix z))⁻¹ ∧
      renyi2Entropy (gramDensity z) = renyi2Entropy (nematicCov z) ∧
      renyi2Entropy (gramDensity z) = Real.log (participationRatio (gramMatrix z)) ∧
      0 ≤ renyi2Entropy (gramDensity z) ∧
      renyi2Entropy (gramDensity z) ≤ Real.log (n : ℝ) ∧
      renyi2Entropy (gramDensity z) ≤ Real.log (D : ℝ) ∧
      (renyi2Entropy (gramDensity z) = 0 ↔ ∀ i j : Fin n, z i = z j ∨ z i = -z j)) ∧
    (∀ {n D : ℕ}, 0 < n → ∀ (P : Fin n → Fin D → ℝ), (∀ u v, 0 ≤ P u v) →
      gramDensity (condAmp P) = rhoPast (fun _ => (1 : ℝ) / (n : ℝ)) P ∧
      nematicCov (condAmp P) = rhoFut (fun _ => (1 : ℝ) / (n : ℝ)) P ∧
      renyi2Entropy (gramDensity (condAmp P)) = renyi2Entropy (rhoPast (fun _ => (1 : ℝ) / (n : ℝ)) P) ∧
      renyi2Entropy (gramDensity (condAmp P)) = renyi2Entropy (rhoFut (fun _ => (1 : ℝ) / (n : ℝ)) P)) ∧
    (∀ {n m D : ℕ}, 0 < n → ∀ (g : BondGraph n m) (T_spec p : ℝ)
      (z : Fin n → Fin D → ℝ) (k : Fin m → ℝ) (i₀ : Fin n) (δ : Fin D → ℝ),
      (∀ i, normSq (z i) = 1) →
      HasDerivAt
        (fun ε : ℝ => T_spec * Real.log (participationRatio (gramMatrix (Function.update z i₀ (z i₀ + ε • δ)))))
        (T_spec * ((4 / (n : ℝ)) * dot (z i₀) δ -
          (4 * participationRatio (gramMatrix z) / (n : ℝ)) * dot (nematicCov z *ᵥ z i₀) δ)) 0 ∧
      (dot (z i₀) δ = 0 →
        HasDerivAt
          (fun ε : ℝ => T_spec * Real.log (participationRatio (gramMatrix (Function.update z i₀ (z i₀ + ε • δ)))))
          (dot (spectralRepulsionField T_spec z i₀) δ) 0) ∧
      tangentProjVec (z i₀) (specFreeField g T_spec 0 z k i₀) =
        (-2 : ℝ) • tangentProjVec (z i₀)
          (nematicAmbientGrad (symBondWeightMat g k) (sfNematicGamma T_spec z) z i₀) ∧
      sfNematicGamma (p * alignmentObservable (symBondWeightMat g k) z) z =
        selfTuningGamma p (symBondWeightMat g k) z) ∧
    ((∀ {n D : ℕ} (Q : Matrix (Fin D) (Fin D) ℝ) (T_spec : ℝ) (z : Fin n → Fin D → ℝ) (i : Fin n),
      Qᵀ * Q = 1 →
      gramDensity (fun j => Q *ᵥ z j) = gramDensity z ∧
      renyi2Entropy (gramDensity (fun j => Q *ᵥ z j)) = renyi2Entropy (gramDensity z) ∧
      spectralRepulsionField T_spec (fun j => Q *ᵥ z j) i =
        Q *ᵥ spectralRepulsionField T_spec z i ∧
      tangentProjVec (Q *ᵥ z i) (spectralRepulsionField T_spec (fun j => Q *ᵥ z j) i) =
        Q *ᵥ tangentProjVec (z i) (spectralRepulsionField T_spec z i)) ∧
     (reflect2ᵀ * reflect2 = 1 ∧ Matrix.det reflect2 = -1)) := by
  refine ⟨fun hn z hz => gramDensity_props hn z hz, ?_, ?_, ?_⟩
  · intro n D hn P _
    obtain ⟨h1, h2⟩ := gramDensity_condAmp_eq_rhoPast hn P
    have htr_eq : Matrix.trace (gramDensity (condAmp P) * gramDensity (condAmp P)) =
        Matrix.trace (nematicCov (condAmp P) * nematicCov (condAmp P)) := by
      have hnR : (0 : ℝ) < (n : ℝ) := Nat.cast_pos.mpr hn
      have hρT : (gramDensity (condAmp P))ᵀ = gramDensity (condAmp P) := by
        unfold gramDensity; rw [Matrix.transpose_smul, gramMatrix_transpose]
      rw [trace_sq_eq_frobSq hρT, trace_sq_eq_frobSq (nematicCov_transpose _)]
      unfold gramDensity frobSq
      simp only [Matrix.smul_apply, smul_eq_mul, mul_pow, ← Finset.mul_sum]
      change ((1 : ℝ) / (n : ℝ)) ^ 2 * frobSq (gramMatrix (condAmp P)) = frobSq (nematicCov (condAmp P))
      rw [(gram_frobSq_eq_sq_card_mul_nematicCov_frobSq hn (condAmp P)).2]
      field_simp [hnR.ne']
    have hS2_eq : renyi2Entropy (gramDensity (condAmp P)) = renyi2Entropy (nematicCov (condAmp P)) := by
      unfold renyi2Entropy; rw [htr_eq]
    exact ⟨h1, h2, by rw [h1], by rw [hS2_eq, h2]⟩
  · intro n m D hn g T_spec p z k i₀ δ hz
    have hd := (hasDerivAt_log_PR_update hn z hz i₀ δ).const_mul T_spec
    refine ⟨hd, ?_, ?_, ?_⟩
    · intro horth
      refine hd.congr_deriv ?_
      rw [horth, mul_zero, zero_sub]
      unfold spectralRepulsionField
      rw [dot_eq_dotProduct, dot_eq_dotProduct, smul_dotProduct, smul_eq_mul]
      ring
    · have hsf : specFreeField g T_spec 0 z k i₀ =
          (-2 : ℝ) • nematicAmbientGrad (symBondWeightMat g k) (sfNematicGamma T_spec z) z i₀ := by
        unfold specFreeField effField nematicAmbientGrad spectralRepulsionField sfNematicGamma
        rw [Pi.zero_apply, add_zero, smul_add, smul_neg, ← two_smul_symBondWeightMat_row g k z i₀]
        funext a
        simp only [Pi.add_apply, Pi.smul_apply, Pi.neg_apply, smul_eq_mul]
        ring
      rw [hsf]
      funext a
      unfold tangentProjVec
      simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul, dotProduct_smul]
      ring
    · have hB := unit_sphere_participationRatio_bounds hn z hz
      unfold sfNematicGamma selfTuningGamma
      rw [hB.2.2.2.1]
      have hnR : (0 : ℝ) < (n : ℝ) := Nat.cast_pos.mpr hn
      have hCpos : 0 < frobSq (nematicCov z) := hB.2.1
      field_simp [hnR.ne', hCpos.ne']
  · refine ⟨?_, ?_, ?_⟩
    · intro n D Q T_spec z i hQ
      have hg : gramDensity (fun j => Q *ᵥ z j) = gramDensity z := by
        unfold gramDensity; rw [orth_gramMatrix hQ]
      have hf := orth_spectralRepulsionField hQ T_spec z i
      refine ⟨hg, by rw [hg], hf, ?_⟩
      rw [hf, orth_tangentProjVec hQ]
    · ext i j; fin_cases i <;> fin_cases j <;> simp [reflect2, Matrix.mul_apply]
    · simp [reflect2, Matrix.det_fin_two]

/-- **Node 2 (`spectral_free_capital_limits_spine_rooting_and_thermal_separation`, `.rooted`,
`spine_law_strict`):**
1. Exact `T_spec = 0` limits: `phaseSpectralFreeCap` reduces to `JointCoherenceAscent.freeCapital`
   and `-Spine.energy - ∑ clrCost`; `s2SpectralFreeCap` reduces to `s2NetworkFreeCap`
   (`SpineSU2.su2Energy`); and `alignmentObservable (bondWeightMat g k) z` equals
   `-MotherPrimitive.motherEnergy` via rank-1 matrix embedding in every dimension `D`.
2. Exact algebraic and log-scale bridges linking `spectralCoherenceCapital`,
   `phaseSpectralFreeCap`, `JointCoherenceAscent.freeCapital`, and `S₂(ρ_gram)`.
3. Exact `ThermalJointCoherenceAscent.thermalCapital` algebraic average decomposition for any
   weights `q` summing to `1` (interpretable as expected `JointCoherenceAscent.freeCapital` plus
   Shannon entropy `T · S_Sh[q]` when `q` is a probability distribution), plus two-way strict
   separation between `thermalCapital` (Shannon configuration entropy) and `phaseSpectralFreeCap`
   (spatial Gram Rényi-2 entropy). -/
theorem spectral_free_capital_limits_spine_rooting_and_thermal_separation :
    (∀ {n m D : ℕ} (g : BondGraph n m) (r : ℝ) (φ : Fin n → ℝ) (k : Fin m → NNReal)
      (P : CLRProfile) (h : Fin n → Fin 3 → ℝ) (x : Fin n → Fin 3 → ℝ) (hx : ∀ i, vecNormSq (x i) = 1)
      (z : Fin n → Fin D → ℝ) (e₀ : Fin D → ℝ),
      vecNormSq e₀ = 1 →
      phaseSpectralFreeCap g r 0 φ (fun e => (k e : ℝ)) =
        JointCoherenceAscent.freeCapital g r φ (fun e => (k e : ℝ)) ∧
      phaseSpectralFreeCap g r 0 φ (fun e => (k e : ℝ)) =
        -(Spine.energy (bondCoupling g k) (Spine.unitState φ)) - clrMaintenance r (fun e => (k e : ℝ)) ∧
      s2SpectralFreeCap P g r 0 h x hx (fun e => (k e : ℝ)) =
        s2NetworkFreeCap P g r h x hx (fun e => (k e : ℝ)) ∧
      phaseSpectralFreeCap g r 0 φ (fun e => (k e : ℝ)) =
        spectralFreeCapital g r 0 (circleZ φ) (fun e => (k e : ℝ)) ∧
      motherEnergy (fun i j => symBondWeightMat g (fun e => (k e : ℝ)) i j)
        (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℂ)) (fun i => rankOneMat (z i) e₀) =
        -alignmentObservable (bondWeightMat g (fun e => (k e : ℝ))) z) ∧
    (∀ {n m : ℕ}, 0 < n → ∀ (g : BondGraph n m) (r T_spec p : ℝ)
      (φ : Fin n → ℝ) (k : Fin m → ℝ),
      phaseSpectralFreeCap g r T_spec φ k =
        JointCoherenceAscent.freeCapital g r φ k + T_spec * renyi2Entropy (gramDensity (circleZ φ)) ∧
      spectralCoherenceCapital p (bondWeightMat g k) (circleZ φ) =
        (JointCoherenceAscent.freeCapital g r φ k + clrMaintenance r k) *
          (participationRatio (gramMatrix (circleZ φ))) ^ p ∧
      spectralCoherenceCapital p (bondWeightMat g k) (circleZ φ) /
          (participationRatio (gramMatrix (circleZ φ))) ^ p - clrMaintenance r k =
        JointCoherenceAscent.freeCapital g r φ k ∧
      (0 < alignmentObservable (bondWeightMat g k) (circleZ φ) →
        Real.log (spectralCoherenceCapital p (bondWeightMat g k) (circleZ φ)) =
          Real.log (JointCoherenceAscent.freeCapital g r φ k + clrMaintenance r k) +
            p * renyi2Entropy (gramDensity (circleZ φ)))) ∧
    ((∀ {Ω : Type} [Fintype Ω] {n m : ℕ} (g : BondGraph n m) (r T : ℝ)
        (φ : Ω → Fin n → ℝ) (k : Fin m → ℝ) (q : Ω → ℝ),
        ∑ ω : Ω, q ω = 1 →
        ThermalJointCoherenceAscent.thermalCapital T (clrCost r)
          (fun ω e => Real.cos (bondDiff g (φ ω) e)) q k =
        (∑ ω : Ω, q ω * JointCoherenceAscent.freeCapital g r (φ ω) k) -
          T * ∑ ω : Ω, q ω * Real.log (q ω)) ∧
     (∀ (r T : ℝ) (k : Fin 1 → ℝ), 0 < T →
        let φ_orth : Fin 2 → ℝ := ![0, Real.pi / 2]
        ThermalJointCoherenceAscent.thermalCapital T (clrCost r)
          (fun (_ : Fin 1) e => Real.cos (bondDiff edge2 φ_orth e)) (fun _ => 1) k =
          JointCoherenceAscent.freeCapital edge2 r φ_orth k ∧
        phaseSpectralFreeCap edge2 r T φ_orth k =
          JointCoherenceAscent.freeCapital edge2 r φ_orth k + T * Real.log 2 ∧
        ThermalJointCoherenceAscent.thermalCapital T (clrCost r)
          (fun (_ : Fin 1) e => Real.cos (bondDiff edge2 φ_orth e)) (fun _ => 1) k <
          phaseSpectralFreeCap edge2 r T φ_orth k) ∧
     (∀ (r T : ℝ) (k : Fin 1 → ℝ), 0 < T →
        let φ_mix : Fin 2 → Fin 2 → ℝ := fun ω => if ω = 0 then (fun _ => 0) else (fun _ => Real.pi)
        let q_unif : Fin 2 → ℝ := fun _ => (1 / 2 : ℝ)
        (∀ ω : Fin 2, phaseSpectralFreeCap edge2 r T (φ_mix ω) k =
          JointCoherenceAscent.freeCapital edge2 r (φ_mix ω) k) ∧
        ThermalJointCoherenceAscent.thermalCapital T (clrCost r)
          (fun ω e => Real.cos (bondDiff edge2 (φ_mix ω) e)) q_unif k =
          (∑ ω : Fin 2, q_unif ω * phaseSpectralFreeCap edge2 r T (φ_mix ω) k) + T * Real.log 2 ∧
        (∑ ω : Fin 2, q_unif ω * phaseSpectralFreeCap edge2 r T (φ_mix ω) k) <
          ThermalJointCoherenceAscent.thermalCapital T (clrCost r)
            (fun ω e => Real.cos (bondDiff edge2 (φ_mix ω) e)) q_unif k)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro n m D g r φ k P h x hx z e₀ he₀
    have halign_circle :
        alignmentObservable (bondWeightMat g (fun e => (k e : ℝ))) (circleZ φ) =
          ∑ e : Fin m, (k e : ℝ) * Real.cos (bondDiff g φ e) := by
      rw [alignment_bondWeightMat]
      refine Finset.sum_congr rfl fun e _ => ?_
      rw [← dot_eq_dotProduct, circleZ_dot]; rfl
    have hmother :
        motherEnergy (fun i j => symBondWeightMat g (fun e => (k e : ℝ)) i j)
          (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℂ)) (fun i => rankOneMat (z i) e₀) =
        -alignmentObservable (bondWeightMat g (fun e => (k e : ℝ))) z := by
      have hM := bath_generic_lift_degeneracy_and_energy_entropy_balance.2.2.2
        g (fun e => (k e : ℝ)) (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ)) z e₀
        (fun _ _ => by simp) he₀
      have hKeq : (fun i j => symBondWeightMat g (fun e => (k e : ℝ)) i j) =
          fun i j => (1 / 2 : ℝ) * ∑ e : Fin m,
            ((if g.src e = i ∧ g.dst e = j then (k e : ℝ) else 0) +
             (if g.dst e = i ∧ g.src e = j then (k e : ℝ) else 0)) := by
        funext i j
        unfold symBondWeightMat bondWeightMat
        simp only [Matrix.smul_apply, Matrix.add_apply, Matrix.transpose_apply, Matrix.of_apply,
          smul_eq_mul, Finset.sum_add_distrib]
        congr 1; congr 1
        refine Finset.sum_congr rfl fun e _ => by
          by_cases h1 : g.src e = j <;> by_cases h2 : g.dst e = i <;> simp [h1, h2]
      have h1eq : (fun (_ _ : Fin n) => realToComplexMat (1 : Matrix (Fin D) (Fin D) ℝ)) =
          fun _ _ => (1 : Matrix (Fin D) (Fin D) ℂ) := by
        funext _ _
        ext a b
        simp [realToComplexMat, Matrix.one_apply]
        split_ifs <;> simp
      rw [hKeq, ← h1eq, hM, alignment_bondWeightMat]
      simp
    refine ⟨?_, ?_, ?_, ?_, hmother⟩
    · simp [phaseSpectralFreeCap]
    · simp only [phaseSpectralFreeCap, zero_mul, add_zero]
      rw [freeCapital_eq_spine]; rfl
    · simp [s2SpectralFreeCap]
    · simp only [phaseSpectralFreeCap, spectralFreeCapital, zero_mul, add_zero, halign_circle]
      rfl
  · intro n m hn g r T_spec p φ k
    have hS2 := (gramDensity_props hn (circleZ φ) (circleZ_unit φ)).2.2.2.2.2.2.2.2.2.1
    have hPR_ge1 := (unit_sphere_participationRatio_bounds hn (circleZ φ) (circleZ_unit φ)).2.2.2.2.2.1
    have hPR_pos : 0 < participationRatio (gramMatrix (circleZ φ)) := lt_of_lt_of_le zero_lt_one hPR_ge1
    have hpow_pos : 0 < (participationRatio (gramMatrix (circleZ φ))) ^ p :=
      Real.rpow_pos_of_pos hPR_pos p
    have halign : alignmentObservable (bondWeightMat g k) (circleZ φ) =
        JointCoherenceAscent.freeCapital g r φ k + clrMaintenance r k := by
      rw [alignment_bondWeightMat]
      unfold JointCoherenceAscent.freeCapital clrMaintenance bondDiff
      have : ∑ e : Fin m, k e * dotProduct (circleZ φ (g.src e)) (circleZ φ (g.dst e)) =
          ∑ e : Fin m, k e * Real.cos (φ (g.src e) - φ (g.dst e)) :=
        Finset.sum_congr rfl fun e _ => by rw [← dot_eq_dotProduct, circleZ_dot]
      rw [this]; ring
    have hspec : spectralCoherenceCapital p (bondWeightMat g k) (circleZ φ) =
        (JointCoherenceAscent.freeCapital g r φ k + clrMaintenance r k) *
          (participationRatio (gramMatrix (circleZ φ))) ^ p := by
      unfold spectralCoherenceCapital capital
      rw [halign]
    refine ⟨by unfold phaseSpectralFreeCap; rw [hS2], hspec, ?_, ?_⟩
    · rw [hspec, mul_div_cancel_right₀ _ hpow_pos.ne', add_sub_cancel_right]
    · intro hpos
      have hpos_ne : JointCoherenceAscent.freeCapital g r φ k + clrMaintenance r k ≠ 0 := by
        rw [← halign]; exact hpos.ne'
      rw [hspec, Real.log_mul hpos_ne hpow_pos.ne', Real.log_rpow hPR_pos, hS2]
  · refine ⟨?_, ?_, ?_⟩
    · intro Ω _ n m g r T φ k q hq
      unfold ThermalJointCoherenceAscent.thermalCapital ThermalJointCoherenceAscent.alignment
        JointCoherenceAscent.freeCapital
      simp_rw [mul_sub, Finset.sum_sub_distrib]
      rw [← Finset.sum_mul, hq, one_mul]
      ring
    · intro r T k hT φ_orth
      have hPR2 : participationRatio (gramMatrix (circleZ φ_orth)) = 2 := by
        have hB := unit_sphere_participationRatio_bounds (by decide : 0 < 2) (circleZ φ_orth)
          (circleZ_unit φ_orth)
        rw [hB.2.2.2.2.1]
        have hfrob : frobSq (gramMatrix (circleZ φ_orth)) = 2 := by
          unfold frobSq gramMatrix
          simp only [Fin.sum_univ_two, Matrix.of_apply, circleZ_dot, φ_orth,
            Matrix.cons_val_zero, Matrix.cons_val_one,
            sub_self, zero_sub, sub_zero, Real.cos_zero, Real.cos_neg, Real.cos_pi_div_two]
          norm_num
        rw [hfrob]; norm_num
      have hth : ThermalJointCoherenceAscent.thermalCapital T (clrCost r)
          (fun (_ : Fin 1) e => Real.cos (bondDiff edge2 φ_orth e)) (fun _ => 1) k =
          JointCoherenceAscent.freeCapital edge2 r φ_orth k := by
        unfold ThermalJointCoherenceAscent.thermalCapital ThermalJointCoherenceAscent.alignment
          JointCoherenceAscent.freeCapital
        simp [Real.log_one]
      have hsf : phaseSpectralFreeCap edge2 r T φ_orth k =
          JointCoherenceAscent.freeCapital edge2 r φ_orth k + T * Real.log 2 := by
        unfold phaseSpectralFreeCap; rw [hPR2]
      have hlog2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
      exact ⟨hth, hsf, by rw [hth, hsf]; nlinarith⟩
    · intro r T k hT φ_mix q_unif
      have hPR1 : ∀ ω : Fin 2, participationRatio (gramMatrix (circleZ (φ_mix ω))) = 1 := by
        intro ω
        have hB := unit_sphere_participationRatio_bounds (by decide : 0 < 2) (circleZ (φ_mix ω))
          (circleZ_unit (φ_mix ω))
        refine hB.2.2.2.2.2.2.2.2.1.mpr fun i j => Or.inl ?_
        fin_cases ω <;> simp [φ_mix, circleZ]
      have hsf : ∀ ω : Fin 2, phaseSpectralFreeCap edge2 r T (φ_mix ω) k =
          JointCoherenceAscent.freeCapital edge2 r (φ_mix ω) k := fun ω => by
        unfold phaseSpectralFreeCap; rw [hPR1 ω, Real.log_one, mul_zero, add_zero]
      have hth : ThermalJointCoherenceAscent.thermalCapital T (clrCost r)
          (fun ω e => Real.cos (bondDiff edge2 (φ_mix ω) e)) q_unif k =
          (∑ ω : Fin 2, q_unif ω * phaseSpectralFreeCap edge2 r T (φ_mix ω) k) + T * Real.log 2 := by
        have hsum1 : ∑ ω : Fin 2, q_unif ω = 1 := by simp [q_unif]
        have havg : ThermalJointCoherenceAscent.thermalCapital T (clrCost r)
            (fun ω e => Real.cos (bondDiff edge2 (φ_mix ω) e)) q_unif k =
            (∑ ω : Fin 2, q_unif ω * JointCoherenceAscent.freeCapital edge2 r (φ_mix ω) k) -
              T * ∑ ω : Fin 2, q_unif ω * Real.log (q_unif ω) := by
          unfold ThermalJointCoherenceAscent.thermalCapital ThermalJointCoherenceAscent.alignment
            JointCoherenceAscent.freeCapital
          simp_rw [mul_sub, Finset.sum_sub_distrib]
          rw [← Finset.sum_mul, hsum1, one_mul]; ring
        rw [havg]
        simp_rw [hsf]
        have hent : ∑ ω : Fin 2, q_unif ω * Real.log (q_unif ω) = -Real.log 2 := by
          simp only [q_unif, Fin.sum_univ_two, one_div, Real.log_inv]
          ring
        rw [hent]; ring
      have hlog2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
      exact ⟨hsf, hth, by rw [hth]; nlinarith⟩

end Pillar1

/-! ## Section 3 — Pillar 2: Coupled Living-Lattice Joint Ascent & Bath-Augmented GENERIC Lift -/

section Pillar2

/-- **Node 3 (`coupled_living_spectral_free_coherence_ascent`, `.rooted`, `spine_law_strict`):**
1. **Coupled `S¹` + Living `Spine.clr` Ascent:** Along any differentiable trajectory
   `(φ(s), k(s))` with positive instantaneous couplings `∀ e, 0 < k t e`, scalar rate `0 ≤ η`,
   and `0 < r`, matching `φ̇_i = Spine.phaseDrift + specPhaseRepulsion` and
   `k̇_e = Spine.clr η r⁻¹ Δφ_e k_e` at time `t`, `phaseSpectralFreeCap` has exact derivative
   `∑_i φ̇_i² + ∑_e η R₀(k_e) (U'_r(k_e) - cos Δφ_e)² ≥ 0`.
2. **Coupled `S²` Gyrotropic Living LLG + `vecProfileClr` (`r0Profile` / `gwwProfile`) Ascent:**
   Along any differentiable unit-sphere trajectory `(x(s), k(s))` with `0 < r`, `0 ≤ α`,
   `∀ e, 0 ≤ η e`, and positive instantaneous couplings `∀ e, 0 < k t e`, matching
   `ẋ_i = llgRHS (γ i) α (x_i) (specFreeField g T_spec h x k i)` and
   `k̇_e = vecProfileClr P (η e) r (x_{src e}) (x_{dst e}) (k_e)` at time `t`,
   `s2SpectralFreeCap` has exact derivative
   `α ∑_i ‖P_{x_i}(H^{tot}_i)‖² + ∑_e η_e P.R(k_e) (U'_{P,r}(k_e) - c_e)² ≥ 0`
   (zero gyrotropic precession cost!), specializing whenever `γ = 0` and `α = 1` (for any constant
   external field `h`) to `∑_i ‖ẋ_i‖² + ∑_e η_e P.R(k_e) (U'_{P,r}(k_e) - c_e)² ≥ 0`. -/
theorem coupled_living_spectral_free_coherence_ascent :
    (∀ {n m : ℕ}, 0 < n → ∀ (g : BondGraph n m) (η r T_spec : ℝ)
      (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → NNReal) (t : ℝ),
      0 ≤ η → 0 < r → (∀ e, 0 < k t e) →
      (∀ i, HasDerivAt (fun s => φ s i)
        (Spine.phaseDrift (bondCoupling g (k t)) (Spine.unitState (φ t)) i +
          specPhaseRepulsion T_spec (φ t) i) t) →
      (∀ e, HasDerivAt (fun s => (k s e : ℝ))
        (Spine.clr η r⁻¹ (bondDiff g (φ t) e) (k t e)) t) →
      HasDerivAt (fun s => phaseSpectralFreeCap g r T_spec (φ s) (fun e => (k s e : ℝ)))
        (∑ i : Fin n,
            (Spine.phaseDrift (bondCoupling g (k t)) (Spine.unitState (φ t)) i +
              specPhaseRepulsion T_spec (φ t) i) ^ 2 +
          ∑ e : Fin m, clrMobility η (k t e) *
            (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2) t ∧
      0 ≤ deriv (fun s => phaseSpectralFreeCap g r T_spec (φ s) (fun e => (k s e : ℝ))) t) ∧
    (∀ (P : CLRProfile), (P = r0Profile ∨ P = gwwProfile) →
      ∀ {n m : ℕ}, 0 < n → ∀ (g : BondGraph n m) (r T_spec α : ℝ)
        (h : Fin n → Fin 3 → ℝ) (γ : Fin n → ℝ) (η : Fin m → ℝ)
        (x : ℝ → Fin n → Fin 3 → ℝ) (hx : ∀ s i, vecNormSq (x s i) = 1)
        (k : ℝ → Fin m → ℝ) (t : ℝ),
        0 < r → 0 ≤ α → (∀ e, 0 ≤ η e) → (∀ e, 0 < k t e) →
        (∀ i, HasDerivAt (fun s => x s i)
          (llgRHS (γ i) α (x t i) (specFreeField g T_spec h (x t) (k t) i)) t) →
        (∀ e, HasDerivAt (fun s => k s e)
          (vecProfileClr P (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e)) t) →
        let rate :=
          α * ∑ i : Fin n,
            vecNormSq (tangentProjVec (x t i) (specFreeField g T_spec h (x t) (k t) i)) +
          ∑ e : Fin m, η e * P.R (k t e) *
            (profileCostSlope P r (k t e) - dotProduct (x t (g.src e)) (x t (g.dst e))) ^ 2
        HasDerivAt (fun s => s2SpectralFreeCap P g r T_spec h (x s) (hx s) (k s)) rate t ∧
        0 ≤ deriv (fun s => s2SpectralFreeCap P g r T_spec h (x s) (hx s) (k s)) t ∧
        ((∀ i, γ i = 0) → α = 1 →
          rate =
            ∑ i : Fin n, vecNormSq (llgRHS (γ i) α (x t i) (specFreeField g T_spec h (x t) (k t) i)) +
            ∑ e : Fin m, η e * P.R (k t e) *
              (profileCostSlope P r (k t e) - dotProduct (x t (g.src e)) (x t (g.dst e))) ^ 2)) := by
  refine ⟨?_, ?_⟩
  · intro n m hn g η r T_spec φ k t hη hr hpos hφ hk
    set vφ : Fin n → ℝ := fun i =>
      Spine.phaseDrift (bondCoupling g (k t)) (Spine.unitState (φ t)) i +
        specPhaseRepulsion T_spec (φ t) i
    have hcirc : ∀ i : Fin n,
        HasDerivAt (fun s => circleZ (φ s) i) (vφ i • circleTan (φ t i)) t := by
      intro i
      rw [hasDerivAt_pi]
      intro a
      fin_cases a
      · simpa [circleZ, circleTan, Pi.smul_apply, smul_eq_mul, mul_comm, mul_neg] using
          (hφ i).cos
      · simpa [circleZ, circleTan, Pi.smul_apply, smul_eq_mul, mul_comm] using
          (hφ i).sin
    have hspec := (hasDerivAt_log_PR_curve hn (fun s => circleZ (φ s))
      (fun s i => circleZ_unit (φ s) i) (fun i => vφ i • circleTan (φ t i)) t hcirc).const_mul T_spec
    have hk_real : ∀ e, HasDerivAt (fun s => (k s e : ℝ))
        (-(clrMobility η (k t e)) * (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e))) t := by
      intro e
      have h1 := hk e
      rw [clr_eq_clrDrift, one_div, inv_inv,
        clrDrift_eq_mobility_form η r _ _ (NNReal.coe_pos.mpr (hpos e)) hr.ne'] at h1
      exact h1
    have hd_energy : HasDerivAt (fun s => JointCoherenceAscent.freeCapital g r (φ s) (fun e => (k s e : ℝ)))
        (∑ i : Fin n, (-phaseGrad g (φ t) (fun e => (k t e : ℝ)) i) * vφ i +
          ∑ e : Fin m, clrMobility η (k t e) *
            (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2) t := by
      have hd_e := hasDerivAt_sd_alignment g (fun s => circleZ (φ s)) (fun s e => (k s e : ℝ))
        (fun i => vφ i • circleTan (φ t i))
        (fun e => -(clrMobility η (k t e)) * (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e)))
        t hcirc hk_real
      have hd_c : HasDerivAt (fun s => ∑ e : Fin m, clrCost r (k s e : ℝ))
          (∑ e : Fin m, clrCostSlope r (k t e) *
            (-(clrMobility η (k t e)) * (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e)))) t := by
        have h := HasDerivAt.sum (u := (Finset.univ : Finset (Fin m))) fun e _ =>
          (clrCost_hasDerivAt r (k t e) (NNReal.coe_pos.mpr (hpos e))).comp t (hk_real e)
        convert h using 1; funext s; simp
      have hfn : (fun s => JointCoherenceAscent.freeCapital g r (φ s) (fun e => (k s e : ℝ))) =
          fun s =>
            (∑ e : Fin m, (k s e : ℝ) * dotProduct (circleZ (φ s) (g.src e)) (circleZ (φ s) (g.dst e))) -
            (∑ e : Fin m, clrCost r (k s e : ℝ)) := by
        funext s; unfold JointCoherenceAscent.freeCapital bondDiff
        congr 1; refine Finset.sum_congr rfl fun e _ => ?_
        rw [← dot_eq_dotProduct, circleZ_dot]
      rw [hfn]
      refine (hd_e.sub hd_c).congr_deriv ?_
      have hsite : ∀ i : Fin n,
          dotProduct (siteField g (fun e => (k t e : ℝ)) (circleZ (φ t)) i)
            (vφ i • circleTan (φ t i)) =
          (-phaseGrad g (φ t) (fun e => (k t e : ℝ)) i) * vφ i := by
        intro i
        rw [dotProduct_smul, smul_eq_mul, mul_comm]
        congr 1
        unfold siteField phaseGrad bondDiff
        rw [sum_dotProduct, ← Finset.sum_neg_distrib]
        refine Finset.sum_congr rfl fun e _ => ?_
        rw [add_dotProduct, smul_dotProduct, smul_dotProduct, smul_eq_mul, smul_eq_mul]
        have hdot_tan : ∀ a b : ℝ, dotProduct (circleZ (fun _ : Fin 1 => a) 0) (circleTan b) =
            Real.sin (a - b) := fun a b => by
          simp only [circleZ, circleTan, dotProduct, Fin.sum_univ_two,
            Matrix.cons_val_zero, Matrix.cons_val_one, Real.sin_sub]
          ring
        have hd1 : dotProduct (circleZ (φ t) (g.dst e)) (circleTan (φ t i)) =
            Real.sin (φ t (g.dst e) - φ t i) := hdot_tan (φ t (g.dst e)) (φ t i)
        have hd2 : dotProduct (circleZ (φ t) (g.src e)) (circleTan (φ t i)) =
            Real.sin (φ t (g.src e) - φ t i) := hdot_tan (φ t (g.src e)) (φ t i)
        rw [hd1, hd2]
        by_cases h1 : g.src e = i <;> by_cases h2 : g.dst e = i
        · subst h1; simp [← h2]
        · subst h1
          have hsn : Real.sin (φ t (g.dst e) - φ t (g.src e)) =
              -Real.sin (φ t (g.src e) - φ t (g.dst e)) := by
            rw [show φ t (g.dst e) - φ t (g.src e) = -(φ t (g.src e) - φ t (g.dst e)) by ring,
              Real.sin_neg]
          simp [h2, Ne.symm h2, hsn]
        · subst h2; simp [h1, Ne.symm h1]
        · simp [h1, h2, Ne.symm h1, Ne.symm h2]
      simp_rw [hsite]
      have hbond :
          (∑ e : Fin m,
            -(clrMobility η (k t e)) * (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e)) *
              dotProduct (circleZ (φ t) (g.src e)) (circleZ (φ t) (g.dst e))) -
          (∑ e : Fin m,
            clrCostSlope r (k t e) *
              (-(clrMobility η (k t e)) * (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e)))) =
          ∑ e : Fin m, clrMobility η (k t e) *
            (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2 := by
        rw [← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl fun e _ => ?_
        rw [← dot_eq_dotProduct, circleZ_dot]
        unfold bondDiff; ring
      linarith
    have htotal : HasDerivAt (fun s => phaseSpectralFreeCap g r T_spec (φ s) (fun e => (k s e : ℝ)))
        (∑ i : Fin n, vφ i ^ 2 +
          ∑ e : Fin m, clrMobility η (k t e) *
            (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2) t := by
      refine (hd_energy.add hspec).congr_deriv ?_
      have hsp_rew :
          T_spec * ∑ i : Fin n,
            dotProduct (spectralRepulsionField 1 (circleZ (φ t)) i) (vφ i • circleTan (φ t i)) =
          ∑ i : Fin n, specPhaseRepulsion T_spec (φ t) i * vφ i := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => ?_
        unfold specPhaseRepulsion spectralRepulsionField
        simp only [dotProduct_smul, smul_dotProduct, smul_eq_mul]
        ring
      rw [hsp_rew]
      have hsum_v :
          (∑ i : Fin n, (-phaseGrad g (φ t) (fun e => (k t e : ℝ)) i) * vφ i) +
          (∑ i : Fin n, specPhaseRepulsion T_spec (φ t) i * vφ i) =
          ∑ i : Fin n, vφ i ^ 2 := by
        rw [← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [← phaseDrift_unit_eq_neg_phaseGrad]
        dsimp only [vφ]; ring
      linarith
    refine ⟨htotal, ?_⟩
    rw [htotal.deriv]
    exact add_nonneg
      (Finset.sum_nonneg fun i _ => sq_nonneg _)
      (Finset.sum_nonneg fun e _ => mul_nonneg
        (clrMobility_nonneg η _ hη (NNReal.coe_pos.mpr (hpos e))) (sq_nonneg _))
  · intro P hP n m hn g r T_spec α h γ η x hx k t hr hα hη hk dx dk rate
    have hgen := hasDerivAt_s2SpectralFreeCap_general P hP hn g r T_spec
      (fun _ => h) (fun _ => 0) x hx
      (fun i => llgRHS (γ i) α (x t i) (specFreeField g T_spec h (x t) (k t) i))
      k (fun e => vecProfileClr P (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e))
      t hr hk (fun i => hasDerivAt_const t (h i)) dx dk
    have hd : HasDerivAt (fun s => s2SpectralFreeCap P g r T_spec h (x s) (hx s) (k s)) rate t := by
      refine hgen.congr_deriv ?_
      simp only [zero_dotProduct, Finset.sum_const_zero, add_zero]
      have hs : ∑ i : Fin n,
          dotProduct (specFreeField g T_spec h (x t) (k t) i)
            (llgRHS (γ i) α (x t i) (specFreeField g T_spec h (x t) (k t) i)) =
          α * ∑ i : Fin n,
            vecNormSq (tangentProjVec (x t i) (specFreeField g T_spec h (x t) (k t) i)) := by
        rw [Finset.mul_sum]
        exact Finset.sum_congr rfl fun i _ => dot_llgRHS_field (hx t i)
      have hb : ∑ e : Fin m,
          vecProfileClr P (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e) *
            (dotProduct (x t (g.src e)) (x t (g.dst e)) - profileCostSlope P r (k t e)) =
          ∑ e : Fin m, η e * P.R (k t e) *
            (profileCostSlope P r (k t e) - dotProduct (x t (g.src e)) (x t (g.dst e))) ^ 2 := by
        refine Finset.sum_congr rfl fun e _ => ?_
        rw [vecProfileClr_eq_mobility_form P hr (hk e) (hx t (g.src e)) (hx t (g.dst e))]
        ring
      rw [hs, hb]
    have hnn : 0 ≤ rate := add_nonneg
      (mul_nonneg hα (Finset.sum_nonneg fun i _ => by
        unfold vecNormSq dotProduct; exact Finset.sum_nonneg fun a _ => mul_self_nonneg _))
      (Finset.sum_nonneg fun e _ => mul_nonneg (mul_nonneg (hη e) (P.pos_on_pos (hk e)).le) (sq_nonneg _))
    refine ⟨hd, by rw [hd.deriv]; exact hnn, ?_⟩
    intro hγ0 hα1
    dsimp only [rate]
    rw [hα1, one_mul]
    congr 1
    refine Finset.sum_congr rfl fun i _ => ?_
    have hllg_eq : llgRHS (γ i) 1 (x t i) (specFreeField g T_spec h (x t) (k t) i) =
        tangentProjVec (x t i) (specFreeField g T_spec h (x t) (k t) i) := by
      rw [hγ0 i, llgRHS_zero_eq_smul_tangentProjVec 1 (hx t i), one_smul]
    rw [hllg_eq]

private lemma llgClrSysM_mulVec_specFreeGrad (P : CLRProfile) {n m : ℕ} (g : BondGraph n m)
    (r T_spec α : ℝ) (h : Fin n → Fin 3 → ℝ) (η : Fin m → ℝ)
    (x : Fin n → Fin 3 → ℝ) (k : Fin m → ℝ)
    (hr : 0 < r) (hx : ∀ i, vecNormSq (x i) = 1) (hk : ∀ e, 0 < k e) :
    let M := llgClrSysM P α η x k
    let gradF := specFreeGradF P g r T_spec h x k
    let rate :=
      α * ∑ i : Fin n, vecNormSq (tangentProjVec (x i) (specFreeField g T_spec h x k i)) +
      ∑ e : Fin m, η e * P.R (k e) *
        (profileCostSlope P r (k e) - dotProduct (x (g.src e)) (x (g.dst e))) ^ 2
    M *ᵥ gradF =
      Sum.elim
        (fun p => α * tangentProjVec (x p.1) (specFreeField g T_spec h x k p.1) p.2)
        (fun e => vecProfileClr P (η e) r (x (g.src e)) (x (g.dst e)) (k e)) ∧
    dotProduct gradF (M *ᵥ gradF) = rate := by
  intro M gradF rate
  have hMvec : M *ᵥ gradF =
      Sum.elim
        (fun p => α * tangentProjVec (x p.1) (specFreeField g T_spec h x k p.1) p.2)
        (fun e => vecProfileClr P (η e) r (x (g.src e)) (x (g.dst e)) (k e)) := by
    funext q
    cases q with
    | inl p =>
      rcases p with ⟨i, a⟩
      simp only [M, llgClrSysM, gradF, specFreeGradF, Matrix.mulVec, dotProduct,
        Fintype.sum_sum_type, Fintype.sum_prod_type, Matrix.of_apply, zero_mul,
        Finset.sum_const_zero, add_zero, Sum.elim_inl]
      rw [Finset.sum_eq_single i]
      · simp only [if_true, Matrix.sub_apply, Matrix.one_apply, Matrix.vecMulVec, Matrix.of_apply,
          tangentProjVec, Pi.sub_apply, Pi.smul_apply, smul_eq_mul, dotProduct]
        rw [Fin.sum_univ_three, Fin.sum_univ_three]
        fin_cases a <;> simp <;> ring
      · intro j _ hji; exact Finset.sum_eq_zero fun b _ => by simp [Ne.symm hji]
      · intro hi; exact absurd (Finset.mem_univ i) hi
    | inr e =>
      simp only [M, llgClrSysM, gradF, specFreeGradF, Matrix.mulVec, dotProduct,
        Fintype.sum_sum_type, Matrix.of_apply, zero_mul, Finset.sum_const_zero, zero_add,
        Sum.elim_inr]
      rw [Finset.sum_eq_single e]
      · simp only [if_true]
        rw [vecProfileClr_eq_mobility_form P hr (hk e) (hx (g.src e)) (hx (g.dst e))]
        unfold dotProduct; ring
      · intro e' _ hne; simp [Ne.symm hne]
      · intro he; exact absurd (Finset.mem_univ e) he
  refine ⟨hMvec, ?_⟩
  rw [hMvec]
  simp only [gradF, specFreeGradF, dotProduct, Fintype.sum_sum_type, Fintype.sum_prod_type,
    Sum.elim_inl, Sum.elim_inr]
  congr 1
  · rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    have hdot := dot_tangentProjVec_self (H := specFreeField g T_spec h x k i) (hx i)
    unfold dotProduct at hdot
    rw [← hdot, Finset.mul_sum]
    exact Finset.sum_congr rfl fun a _ => by ring
  · refine Finset.sum_congr rfl fun e _ => ?_
    rw [vecProfileClr_eq_mobility_form P hr (hk e) (hx (g.src e)) (hx (g.dst e))]
    unfold dotProduct; ring

private lemma llgClrSysM_symm_psd_pub (P : CLRProfile) {n m : ℕ} {α : ℝ} {η : Fin m → ℝ}
    {x : Fin n → Fin 3 → ℝ} {k : Fin m → ℝ}
    (hα : 0 ≤ α) (hη : ∀ e, 0 ≤ η e) (hx : ∀ i, vecNormSq (x i) = 1) (hk : ∀ e, 0 < k e) :
    (llgClrSysM P α η x k)ᵀ = llgClrSysM P α η x k ∧
    (∀ w, 0 ≤ dotProduct w (llgClrSysM P α η x k *ᵥ w)) := by
  -- Extract directly from MaxwellMetriplecticCore's Node 2 at T = 1? Even shorter: prove directly!
  constructor
  · ext r c
    cases r with
    | inl p =>
      rcases p with ⟨i, a⟩
      cases c with
      | inl q =>
        rcases q with ⟨j, b⟩
        simp only [Matrix.transpose_apply, llgClrSysM, Matrix.of_apply]
        by_cases h : j = i
        · subst h
          have hsym : (1 - Matrix.vecMulVec (x j) (x j)) b a =
              (1 - Matrix.vecMulVec (x j) (x j)) a b := by
            simp only [Matrix.sub_apply, Matrix.one_apply, Matrix.vecMulVec, Matrix.of_apply,
              eq_comm, mul_comm]
          simp [hsym]
        · simp [h, Ne.symm h]
      | inr e => simp [llgClrSysM]
    | inr e =>
      cases c with
      | inl p => simp [llgClrSysM]
      | inr e' =>
        simp only [Matrix.transpose_apply, llgClrSysM, Matrix.of_apply]
        by_cases h : e' = e
        · subst h; simp
        · simp [h, Ne.symm h]
  · intro w
    have hsplit : dotProduct w (llgClrSysM P α η x k *ᵥ w) =
        α * ∑ i : Fin n, vecNormSq (tangentProjVec (x i) (fun a => w (Sum.inl (i, a)))) +
        ∑ e : Fin m, η e * P.R (k e) * (w (Sum.inr e)) ^ 2 := by
      unfold dotProduct
      rw [Fintype.sum_sum_type]
      congr 1
      · rw [Fintype.sum_prod_type, Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => ?_
        set wi : Fin 3 → ℝ := fun a => w (Sum.inl (i, a))
        have hrow : ∀ a : Fin 3,
            (llgClrSysM P α η x k *ᵥ w) (Sum.inl (i, a)) = α * tangentProjVec (x i) wi a := by
          intro a
          unfold Matrix.mulVec dotProduct
          rw [Fintype.sum_sum_type, Fintype.sum_prod_type]
          simp only [llgClrSysM, Matrix.of_apply, zero_mul, Finset.sum_const_zero, add_zero]
          rw [Finset.sum_eq_single i]
          · simp only [if_true, Matrix.sub_apply, Matrix.one_apply, Matrix.vecMulVec,
              Matrix.of_apply, tangentProjVec, Pi.sub_apply, Pi.smul_apply, smul_eq_mul,
              dotProduct, wi]
            rw [Fin.sum_univ_three, Fin.sum_univ_three]
            fin_cases a <;> simp <;> ring
          · intro j _ hji; exact Finset.sum_eq_zero fun b _ => by simp [Ne.symm hji]
          · intro hi; exact absurd (Finset.mem_univ i) hi
        simp_rw [hrow]
        have hdot := dot_tangentProjVec_self (H := wi) (hx i)
        unfold dotProduct at hdot
        rw [← hdot, Finset.mul_sum]
        exact Finset.sum_congr rfl fun a _ => by ring
      · refine Finset.sum_congr rfl fun e _ => ?_
        have hrow_e : (llgClrSysM P α η x k *ᵥ w) (Sum.inr e) =
            η e * P.R (k e) * w (Sum.inr e) := by
          unfold Matrix.mulVec dotProduct
          rw [Fintype.sum_sum_type]
          simp only [llgClrSysM, Matrix.of_apply, zero_mul, Finset.sum_const_zero, zero_add]
          rw [Finset.sum_eq_single e]
          · simp
          · intro e' _ hne; simp [Ne.symm hne]
          · intro he; exact absurd (Finset.mem_univ e) he
        rw [hrow_e]; ring
    rw [hsplit]
    exact add_nonneg
      (mul_nonneg hα (Finset.sum_nonneg fun i _ => by
        unfold vecNormSq dotProduct; exact Finset.sum_nonneg fun a _ => mul_self_nonneg _))
      (Finset.sum_nonneg fun e _ => mul_nonneg (mul_nonneg (hη e) (P.pos_on_pos (hk e)).le) (sq_nonneg _))

private lemma llgClrSysL_skew_pub {n m : ℕ} (γ : Fin n → ℝ) (x : Fin n → Fin 3 → ℝ) :
    (llgClrSysL (m := m) γ x)ᵀ = -llgClrSysL (m := m) γ x := by
  ext r c
  cases r with
  | inl p =>
    rcases p with ⟨i, a⟩
    cases c with
    | inl q =>
      rcases q with ⟨j, b⟩
      simp only [Matrix.transpose_apply, Matrix.neg_apply, llgClrSysL, Matrix.of_apply]
      by_cases h : j = i
      · subst h
        have hsk : crossMat3 (x j) b a = -crossMat3 (x j) a b := by
          fin_cases a <;> fin_cases b <;> simp [crossMat3]
        simp [hsk]
      · simp [h, Ne.symm h]
    | inr e => simp [llgClrSysL]
  | inr e =>
    cases c with
    | inl p => simp [llgClrSysL]
    | inr e' => simp [llgClrSysL]

/-- **Node 4 (`spectral_free_bath_generic_lift_and_driven_work_balance`, `.rooted`,
`spine_law_strict`):**
1. **Split-Entropy Dissipative Bath-Augmented GENERIC Lift (`L = 0`, `H_sys = -s2NetworkFreeCap`,
   `S_int = S₂(ρ_gram)`, `T = T_spec > 0`):** under `0 < r`, `0 < T_spec`, `0 ≤ α`,
   `∀ e, 0 ≤ η e`, `∀ e, 0 < k t e`, proves exact `(bathL 0, bathM T_spec M (-gradF_net))`
   skew/symm/PSD, `M̂ ∇E = 0`, `L̂ ∇S = 0`, exact projected velocity `(α P_x H^{tot}, vecProfileClr,
   d(s2NetworkFreeCap)/dt)` (since `u̇_B = -Ḣ_sys = +d(s2NetworkFreeCap)/dt`), First Law
   `d(-s2NetworkFreeCap + u_B)/dt = 0`, Second Law
   `d(S₂(ρ_gram) + u_B / T_spec)/dt = T_spec⁻¹ rate ≥ 0`, and
   `d(s2SpectralFreeCap)/dt = rate ≥ 0`.
2. **Gyrotropic Precessing Bath-Augmented GENERIC Lift (`L = llgClrSysL γ x`,
   `H_eff = -s2SpectralFreeCap`, `S_int = 0`):** under `0 < r`, `0 < T_spec`, `0 ≤ α`,
   `∀ e, 0 ≤ η e`, `∀ e, 0 < k t e`, proves exact degeneracy, projected GENERIC velocity
   `(llgRHS, vecProfileClr, +rate)`, First and Second Laws, and nonnegative ascent.
3. **Driven External-Work Balance & Compensated Monotonicity on `s2SpectralFreeCap`:** under
   `0 < r`, `0 ≤ α`, `∀ e, 0 ≤ η e`, interval-wide positive bonds
   `∀ τ ∈ Set.Icc a b, ∀ e, 0 < k τ e` (for arbitrary `T_spec : ℝ`), time-varying external field
   `h(t)`, and external velocity `v_ext(t)`, proves exact pointwise balance
   `d/dt s2SpectralFreeCap = rate + w_ext` and smooth-interval monotonicity
   `MonotoneOn (fun τ => s2SpectralFreeCap ... τ - W τ) (Set.Icc a b)`. -/
theorem spectral_free_bath_generic_lift_and_driven_work_balance :
    (∀ (P : CLRProfile), (P = r0Profile ∨ P = gwwProfile) →
      ∀ {n m : ℕ}, 0 < n → ∀ (g : BondGraph n m) (r T_spec α : ℝ)
        (h : Fin n → Fin 3 → ℝ) (η : Fin m → ℝ)
        (x : ℝ → Fin n → Fin 3 → ℝ) (hx : ∀ s i, vecNormSq (x s i) = 1)
        (k : ℝ → Fin m → ℝ) (uB : ℝ → ℝ) (t : ℝ),
        0 < r → 0 < T_spec → 0 ≤ α → (∀ e, 0 ≤ η e) → (∀ e, 0 < k t e) →
        (∀ i, HasDerivAt (fun s => x s i)
          (α • tangentProjVec (x t i) (specFreeField g T_spec h (x t) (k t) i)) t) →
        (∀ e, HasDerivAt (fun s => k s e)
          (vecProfileClr P (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e)) t) →
        let M := llgClrSysM P α η (x t) (k t)
        let h_sys := -llgClrGradF P g r h (x t) (k t)
        let s_int := specEntropyGrad (m := m) (x t)
        let qdot := M *ᵥ (T_spec • s_int - h_sys)
        let rate :=
          α * ∑ i : Fin n,
            vecNormSq (tangentProjVec (x t i) (specFreeField g T_spec h (x t) (k t) i)) +
          ∑ e : Fin m, η e * P.R (k t e) *
            (profileCostSlope P r (k t e) - dotProduct (x t (g.src e)) (x t (g.dst e))) ^ 2
        HasDerivAt uB (-dotProduct h_sys qdot) t →
        (bathL (0 : Matrix ((Fin n × Fin 3) ⊕ Fin m) ((Fin n × Fin 3) ⊕ Fin m) ℝ))ᵀ =
          -bathL 0 ∧
        (bathM T_spec M h_sys)ᵀ = bathM T_spec M h_sys ∧
        (∀ v, 0 ≤ dotProduct v (bathM T_spec M h_sys *ᵥ v)) ∧
        bathM T_spec M h_sys *ᵥ bathGradE h_sys = 0 ∧
        bathL (0 : Matrix ((Fin n × Fin 3) ⊕ Fin m) ((Fin n × Fin 3) ⊕ Fin m) ℝ) *ᵥ
          bathGradS s_int T_spec = 0 ∧
        bathL 0 *ᵥ bathGradE h_sys + bathM T_spec M h_sys *ᵥ bathGradS s_int T_spec =
          Sum.elim
            (Sum.elim
              (fun p => α * tangentProjVec (x t p.1) (specFreeField g T_spec h (x t) (k t) p.1) p.2)
              (fun e => vecProfileClr P (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e)))
            (fun _ => -dotProduct h_sys qdot) ∧
        HasDerivAt (fun s => -s2NetworkFreeCap P g r h (x s) (hx s) (k s) + uB s) 0 t ∧
        HasDerivAt (fun s => renyi2Entropy (gramDensity (x s)) + uB s / T_spec)
          (T_spec⁻¹ * rate) t ∧
        HasDerivAt (fun s => s2SpectralFreeCap P g r T_spec h (x s) (hx s) (k s)) rate t ∧
        0 ≤ deriv (fun s => s2SpectralFreeCap P g r T_spec h (x s) (hx s) (k s)) t) ∧
    (∀ (P : CLRProfile), (P = r0Profile ∨ P = gwwProfile) →
      ∀ {n m : ℕ}, 0 < n → ∀ (g : BondGraph n m) (r T_spec α : ℝ)
        (h : Fin n → Fin 3 → ℝ) (γ : Fin n → ℝ) (η : Fin m → ℝ)
        (x : ℝ → Fin n → Fin 3 → ℝ) (hx : ∀ s i, vecNormSq (x s i) = 1)
        (k : ℝ → Fin m → ℝ) (uB : ℝ → ℝ) (t : ℝ),
        0 < r → 0 < T_spec → 0 ≤ α → (∀ e, 0 ≤ η e) → (∀ e, 0 < k t e) →
        (∀ i, HasDerivAt (fun s => x s i)
          (llgRHS (γ i) α (x t i) (specFreeField g T_spec h (x t) (k t) i)) t) →
        (∀ e, HasDerivAt (fun s => k s e)
          (vecProfileClr P (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e)) t) →
        let L := llgClrSysL (m := m) γ (x t)
        let M := llgClrSysM P α η (x t) (k t)
        let gradF := specFreeGradF P g r T_spec h (x t) (k t)
        let rate :=
          α * ∑ i : Fin n,
            vecNormSq (tangentProjVec (x t i) (specFreeField g T_spec h (x t) (k t) i)) +
          ∑ e : Fin m, η e * P.R (k t e) *
            (profileCostSlope P r (k t e) - dotProduct (x t (g.src e)) (x t (g.dst e))) ^ 2
        HasDerivAt uB rate t →
        (bathL L)ᵀ = -bathL L ∧
        (bathM T_spec M (-gradF))ᵀ = bathM T_spec M (-gradF) ∧
        (∀ v, 0 ≤ dotProduct v (bathM T_spec M (-gradF) *ᵥ v)) ∧
        bathM T_spec M (-gradF) *ᵥ bathGradE (-gradF) = 0 ∧
        bathL L *ᵥ bathGradS 0 T_spec = 0 ∧
        bathL L *ᵥ bathGradE (-gradF) + bathM T_spec M (-gradF) *ᵥ bathGradS 0 T_spec =
          Sum.elim
            (Sum.elim
              (fun p => llgRHS (γ p.1) α (x t p.1) (specFreeField g T_spec h (x t) (k t) p.1) p.2)
              (fun e => vecProfileClr P (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e)))
            (fun _ => rate) ∧
        HasDerivAt (fun s => -s2SpectralFreeCap P g r T_spec h (x s) (hx s) (k s) + uB s) 0 t ∧
        HasDerivAt (fun s => uB s / T_spec) (T_spec⁻¹ * rate) t ∧
        HasDerivAt (fun s => s2SpectralFreeCap P g r T_spec h (x s) (hx s) (k s)) rate t ∧
        0 ≤ deriv (fun s => s2SpectralFreeCap P g r T_spec h (x s) (hx s) (k s)) t) ∧
    (∀ (P : CLRProfile), (P = r0Profile ∨ P = gwwProfile) →
      ∀ {n m : ℕ}, 0 < n → ∀ (g : BondGraph n m) (r T_spec α a b : ℝ)
        (γ : Fin n → ℝ) (η : Fin m → ℝ)
        (h vh v_ext : ℝ → Fin n → Fin 3 → ℝ)
        (x : ℝ → Fin n → Fin 3 → ℝ) (hx : ∀ s i, vecNormSq (x s i) = 1)
        (k : ℝ → Fin m → ℝ) (W : ℝ → ℝ),
        0 < r → 0 ≤ α → (∀ e, 0 ≤ η e) →
        (∀ τ ∈ Set.Icc a b,
          (∀ e, 0 < k τ e) ∧
          (∀ i, HasDerivAt (fun s => h s i) (vh τ i) τ) ∧
          (∀ i, HasDerivAt (fun s => x s i)
            (llgRHS (γ i) α (x τ i) (specFreeField g T_spec (h τ) (x τ) (k τ) i) + v_ext τ i) τ) ∧
          (∀ e, HasDerivAt (fun s => k s e)
            (vecProfileClr P (η e) r (x τ (g.src e)) (x τ (g.dst e)) (k τ e)) τ) ∧
          HasDerivAt W
            (∑ i : Fin n, dotProduct (vh τ i) (x τ i) +
             ∑ i : Fin n, dotProduct (specFreeField g T_spec (h τ) (x τ) (k τ) i) (v_ext τ i)) τ) →
        (∀ τ ∈ Set.Icc a b,
          HasDerivAt (fun s => s2SpectralFreeCap P g r T_spec (h s) (x s) (hx s) (k s))
            (α * ∑ i : Fin n,
                vecNormSq (tangentProjVec (x τ i) (specFreeField g T_spec (h τ) (x τ) (k τ) i)) +
              ∑ e : Fin m, η e * P.R (k τ e) *
                (profileCostSlope P r (k τ e) - dotProduct (x τ (g.src e)) (x τ (g.dst e))) ^ 2 +
              (∑ i : Fin n, dotProduct (vh τ i) (x τ i) +
               ∑ i : Fin n, dotProduct (specFreeField g T_spec (h τ) (x τ) (k τ) i) (v_ext τ i))) τ) ∧
        MonotoneOn
          (fun s => s2SpectralFreeCap P g r T_spec (h s) (x s) (hx s) (k s) - W s)
          (Set.Icc a b)) := by
  refine ⟨?_, ?_, ?_⟩
  · -- Conjunct 1: Split-entropy purely dissipative bath GENERIC lift (L = 0, S_int = S_2)
    intro P hP n m hn g r T_spec α h η x hx k uB t hr hT hα hη hk dx dk M h_sys s_int qdot rate duB
    have hM := llgClrSysM_symm_psd_pub P hα hη (hx t) hk
    have hgen := bath_generic_lift_degeneracy_and_energy_entropy_balance.1
      T_spec (0 : Matrix ((Fin n × Fin 3) ⊕ Fin m) ((Fin n × Fin 3) ⊕ Fin m) ℝ)
      M h_sys s_int hT (by simp) hM.1 hM.2
    have hL0 : bathL (0 : Matrix ((Fin n × Fin 3) ⊕ Fin m) ((Fin n × Fin 3) ⊕ Fin m) ℝ) *ᵥ
        bathGradS s_int T_spec = 0 := hgen.2.2.2.2.1.mpr (Matrix.zero_mulVec s_int)
    have hgrad_eq : T_spec • s_int - h_sys = specFreeGradF P g r T_spec h (x t) (k t) := by
      funext q
      cases q with
      | inl p =>
        simp only [s_int, specEntropyGrad, h_sys, llgClrGradF, specFreeGradF, specFreeField,
          spectralRepulsionField, Pi.smul_apply, Pi.sub_apply, Pi.neg_apply, Pi.add_apply,
          Sum.elim_inl, smul_eq_mul]
        ring
      | inr e =>
        simp [s_int, specEntropyGrad, h_sys, llgClrGradF, specFreeGradF]
    have hMvec := llgClrSysM_mulVec_specFreeGrad P g r T_spec α h η (x t) (k t) hr (hx t) hk
    have hqdot_eq : qdot =
        Sum.elim
          (fun p => α * tangentProjVec (x t p.1) (specFreeField g T_spec h (x t) (k t) p.1) p.2)
          (fun e => vecProfileClr P (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e)) := by
      dsimp only [qdot]
      rw [hgrad_eq]
      exact hMvec.1
    have hvel :
        bathL 0 *ᵥ bathGradE h_sys + bathM T_spec M h_sys *ᵥ bathGradS s_int T_spec =
        Sum.elim
          (Sum.elim
            (fun p => α * tangentProjVec (x t p.1) (specFreeField g T_spec h (x t) (k t) p.1) p.2)
            (fun e => vecProfileClr P (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e)))
          (fun _ => -dotProduct h_sys qdot) := by
      rw [hgen.2.2.2.2.2, Matrix.zero_mulVec, zero_add]
      change Sum.elim qdot (fun _ => -dotProduct h_sys qdot) = _
      rw [hqdot_eq]
    have hdx_llg : ∀ i, HasDerivAt (fun s => x s i)
        (llgRHS 0 α (x t i) (specFreeField g T_spec h (x t) (k t) i)) t := fun i => by
      rw [llgRHS_zero_eq_smul_tangentProjVec α (hx t i)]; exact dx i
    have hsf_asc := coupled_living_spectral_free_coherence_ascent.2 P hP hn g r T_spec α h
      (fun _ => 0) η x hx k t hr hα hη hk hdx_llg dk
    have hdF_net : HasDerivAt (fun s => s2NetworkFreeCap P g r h (x s) (hx s) (k s))
        (-dotProduct h_sys qdot) t := by
      have h0 := hasDerivAt_s2SpectralFreeCap_general P hP hn g r 0
        (fun _ => h) (fun _ => 0) x hx
        (fun i => α • tangentProjVec (x t i) (specFreeField g T_spec h (x t) (k t) i))
        k (fun e => vecProfileClr P (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e))
        t hr hk (fun i => hasDerivAt_const t (h i)) dx dk
      have hfn : (fun s => s2SpectralFreeCap P g r 0 h (x s) (hx s) (k s)) =
          fun s => s2NetworkFreeCap P g r h (x s) (hx s) (k s) := by
        funext s; simp [s2SpectralFreeCap]
      rw [hfn] at h0
      refine h0.congr_deriv ?_
      rw [hqdot_eq]
      have h0sum : ∑ i : Fin n, dotProduct (0 : Fin 3 → ℝ) (x t i) = 0 := by
        simp [zero_dotProduct]
      rw [h0sum, add_zero]
      dsimp only [h_sys]
      rw [neg_dotProduct, neg_neg]
      unfold dotProduct llgClrGradF
      rw [Fintype.sum_sum_type, Fintype.sum_prod_type]
      simp only [Sum.elim_inl, Sum.elim_inr]
      congr 1
      · refine Finset.sum_congr rfl fun i _ => ?_
        unfold specFreeField spectralRepulsionField
        simp only [zero_mul, mul_zero, zero_div, neg_zero, zero_smul, add_zero,
          Pi.smul_apply, smul_eq_mul]
      · refine Finset.sum_congr rfl fun e _ => ?_
        unfold dotProduct; ring
    have hE : HasDerivAt (fun s => -s2NetworkFreeCap P g r h (x s) (hx s) (k s) + uB s) 0 t := by
      refine (hdF_net.neg.add duB).congr_deriv ?_; ring
    have hdS2 : HasDerivAt (fun s => renyi2Entropy (gramDensity (x s)))
        (dotProduct s_int qdot) t := by
      have hfn : (fun s => renyi2Entropy (gramDensity (x s))) =
          fun s => Real.log (participationRatio (gramMatrix (x s))) := by
        funext s
        exact (gramDensity_props hn (x s) (hx s)).2.2.2.2.2.2.2.2.2.1
      rw [hfn]
      have hlog := hasDerivAt_log_PR_curve hn x hx
        (fun i => α • tangentProjVec (x t i) (specFreeField g T_spec h (x t) (k t) i)) t dx
      refine hlog.congr_deriv ?_
      rw [hqdot_eq]
      simp only [s_int, specEntropyGrad, dotProduct, Fintype.sum_sum_type, Fintype.sum_prod_type,
        Sum.elim_inl, Sum.elim_inr, zero_mul, Finset.sum_const_zero, add_zero,
        Pi.smul_apply, smul_eq_mul]
    have hS : HasDerivAt (fun s => renyi2Entropy (gramDensity (x s)) + uB s / T_spec)
        (T_spec⁻¹ * rate) t := by
      refine (hdS2.add (duB.div_const T_spec)).congr_deriv ?_
      have hrate_eq : rate = dotProduct (T_spec • s_int - h_sys) qdot := by
        dsimp only [qdot]
        rw [hgrad_eq]
        exact hMvec.2.symm
      rw [hrate_eq, sub_dotProduct, smul_dotProduct, smul_eq_mul]
      field_simp [hT.ne']
      ring
    exact ⟨hgen.1, hgen.2.1, hgen.2.2.1, hgen.2.2.2.1, hL0, hvel, hE, hS,
      hsf_asc.1, hsf_asc.2.1⟩
  · -- Conjunct 2a: Gyrotropic precessing bath GENERIC lift (L = llgClrSysL, S_int = 0)
    intro P hP n m hn g r T_spec α h γ η x hx k uB t hr hT hα hη hk dx dk L M gradF rate duB
    have hM := llgClrSysM_symm_psd_pub P hα hη (hx t) hk
    have hLsk := llgClrSysL_skew_pub (m := m) γ (x t)
    have hgen := bath_generic_lift_degeneracy_and_energy_entropy_balance.1
      T_spec L M (-gradF) 0 hT hLsk hM.1 hM.2
    have hL0 : bathL L *ᵥ bathGradS 0 T_spec = 0 := hgen.2.2.2.2.1.mpr (Matrix.mulVec_zero L)
    have hMvec := llgClrSysM_mulVec_specFreeGrad P g r T_spec α h η (x t) (k t) hr (hx t) hk
    have hvel :
        bathL L *ᵥ bathGradE (-gradF) + bathM T_spec M (-gradF) *ᵥ bathGradS 0 T_spec =
        Sum.elim
          (Sum.elim
            (fun p => llgRHS (γ p.1) α (x t p.1) (specFreeField g T_spec h (x t) (k t) p.1) p.2)
            (fun e => vecProfileClr P (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e)))
          (fun _ => rate) := by
      rw [hgen.2.2.2.2.2]
      simp only [smul_zero, zero_sub, neg_neg, neg_dotProduct]
      rw [hMvec.2]
      congr 1
      funext q
      cases q with
      | inl p =>
        rcases p with ⟨i, a⟩
        have hL_row : (L *ᵥ (-gradF)) (Sum.inl (i, a)) =
            -(γ i • cross3 (x t i) (specFreeField g T_spec h (x t) (k t) i)) a := by
          simp only [L, llgClrSysL, gradF, specFreeGradF, Matrix.mulVec, dotProduct,
            Fintype.sum_sum_type, Fintype.sum_prod_type, Matrix.of_apply, zero_mul,
            Finset.sum_const_zero, add_zero, Pi.neg_apply, Sum.elim_inl]
          rw [Finset.sum_eq_single i]
          · simp only [if_true, Fin.sum_univ_three, crossMat3, cross3, Matrix.of_apply,
              Pi.smul_apply, smul_eq_mul]
            fin_cases a <;> simp <;> ring
          · intro j _ hji; exact Finset.sum_eq_zero fun b _ => by simp [Ne.symm hji]
          · intro hi; exact absurd (Finset.mem_univ i) hi
        have hM_row : (M *ᵥ gradF) (Sum.inl (i, a)) =
            -(α • cross3 (x t i) (cross3 (x t i) (specFreeField g T_spec h (x t) (k t) i))) a := by
          rw [hMvec.1]
          have hllg0 := congrFun (llgRHS_zero_eq_smul_tangentProjVec α
            (H := specFreeField g T_spec h (x t) (k t) i) (hx t i)) a
          simp only [llgRHS, neg_zero, zero_smul, Pi.sub_apply, Pi.zero_apply, zero_sub,
            Pi.smul_apply, smul_eq_mul] at hllg0
          simpa [Sum.elim_inl, Pi.smul_apply, smul_eq_mul] using hllg0.symm
        simp only [Pi.add_apply, Sum.elim_inl, hL_row, hM_row, llgRHS, Pi.sub_apply, Pi.smul_apply,
          smul_eq_mul]
        ring
      | inr e =>
        have hL_row : (L *ᵥ (-gradF)) (Sum.inr e) = 0 := by
          simp [L, llgClrSysL, Matrix.mulVec, dotProduct]
        rw [Pi.add_apply, hL_row, zero_add, hMvec.1]
        simp
    have hsf_asc := coupled_living_spectral_free_coherence_ascent.2 P hP hn g r T_spec α h γ η
      x hx k t hr hα hη hk dx dk
    have hE : HasDerivAt (fun s => -s2SpectralFreeCap P g r T_spec h (x s) (hx s) (k s) + uB s) 0 t := by
      refine (hsf_asc.1.neg.add duB).congr_deriv ?_; ring
    have hS : HasDerivAt (fun s => uB s / T_spec) (T_spec⁻¹ * rate) t := by
      refine (duB.div_const T_spec).congr_deriv ?_; field_simp [hT.ne']
    exact ⟨hgen.1, hgen.2.1, hgen.2.2.1, hgen.2.2.2.1, hL0, hvel, hE, hS, hsf_asc.1, hsf_asc.2.1⟩
  · -- Conjunct 3: Driven external-work balance & smooth-interval compensated monotonicity
    intro P hP n m hn g r T_spec α a b γ η h vh v_ext x hx k W hr hα hη hall
    have hpt : ∀ τ ∈ Set.Icc a b,
        HasDerivAt (fun s => s2SpectralFreeCap P g r T_spec (h s) (x s) (hx s) (k s))
          (α * ∑ i : Fin n,
              vecNormSq (tangentProjVec (x τ i) (specFreeField g T_spec (h τ) (x τ) (k τ) i)) +
            ∑ e : Fin m, η e * P.R (k τ e) *
              (profileCostSlope P r (k τ e) - dotProduct (x τ (g.src e)) (x τ (g.dst e))) ^ 2 +
            (∑ i : Fin n, dotProduct (vh τ i) (x τ i) +
             ∑ i : Fin n, dotProduct (specFreeField g T_spec (h τ) (x τ) (k τ) i) (v_ext τ i))) τ := by
      intro τ hτ
      obtain ⟨hk, dh, dx, dk, _⟩ := hall τ hτ
      have hgen := hasDerivAt_s2SpectralFreeCap_general P hP hn g r T_spec
        h (vh τ) x hx
        (fun i => llgRHS (γ i) α (x τ i) (specFreeField g T_spec (h τ) (x τ) (k τ) i) + v_ext τ i)
        k (fun e => vecProfileClr P (η e) r (x τ (g.src e)) (x τ (g.dst e)) (k τ e))
        τ hr hk dh dx dk
      refine hgen.congr_deriv ?_
      have hsp : ∑ i : Fin n,
          dotProduct (specFreeField g T_spec (h τ) (x τ) (k τ) i)
            (llgRHS (γ i) α (x τ i) (specFreeField g T_spec (h τ) (x τ) (k τ) i) + v_ext τ i) =
          α * ∑ i : Fin n,
            vecNormSq (tangentProjVec (x τ i) (specFreeField g T_spec (h τ) (x τ) (k τ) i)) +
          ∑ i : Fin n, dotProduct (specFreeField g T_spec (h τ) (x τ) (k τ) i) (v_ext τ i) := by
        simp_rw [dotProduct_add, Finset.sum_add_distrib]
        congr 1
        rw [Finset.mul_sum]
        exact Finset.sum_congr rfl fun i _ => dot_llgRHS_field (hx τ i)
      have hbd : ∑ e : Fin m,
          vecProfileClr P (η e) r (x τ (g.src e)) (x τ (g.dst e)) (k τ e) *
            (dotProduct (x τ (g.src e)) (x τ (g.dst e)) - profileCostSlope P r (k τ e)) =
          ∑ e : Fin m, η e * P.R (k τ e) *
            (profileCostSlope P r (k τ e) - dotProduct (x τ (g.src e)) (x τ (g.dst e))) ^ 2 := by
        refine Finset.sum_congr rfl fun e _ => ?_
        rw [vecProfileClr_eq_mobility_form P hr (hk e) (hx τ (g.src e)) (hx τ (g.dst e))]
        ring
      rw [hsp, hbd]; ring
    refine ⟨hpt, ?_⟩
    have hsub : ∀ τ ∈ Set.Icc a b,
        HasDerivAt (fun s => s2SpectralFreeCap P g r T_spec (h s) (x s) (hx s) (k s) - W s)
          (α * ∑ i : Fin n,
              vecNormSq (tangentProjVec (x τ i) (specFreeField g T_spec (h τ) (x τ) (k τ) i)) +
            ∑ e : Fin m, η e * P.R (k τ e) *
              (profileCostSlope P r (k τ e) - dotProduct (x τ (g.src e)) (x τ (g.dst e))) ^ 2) τ := by
      intro τ hτ
      have dW := (hall τ hτ).2.2.2.2
      refine ((hpt τ hτ).sub dW).congr_deriv ?_; ring
    refine monotoneOn_of_deriv_nonneg (convex_Icc a b)
      (fun τ hτ => (hsub τ hτ).continuousAt.continuousWithinAt)
      (fun τ hτ => (hsub τ (interior_subset hτ)).differentiableAt.differentiableWithinAt)
      fun τ hτ => ?_
    have hmem := interior_subset hτ
    rw [(hsub τ hmem).deriv]
    exact add_nonneg
      (mul_nonneg hα (Finset.sum_nonneg fun i _ => by
        unfold vecNormSq dotProduct; exact Finset.sum_nonneg fun c _ => mul_self_nonneg _))
      (Finset.sum_nonneg fun e _ => mul_nonneg
        (mul_nonneg (hη e) (P.pos_on_pos ((hall τ hmem).1 e)).le) (sq_nonneg _))

end Pillar2

/-! ## Section 3b — Gyrotropic `S₂`-Degeneracy Obstruction (`.mathematics`) -/

section GyrotropicObstruction

/-- **Node 5 (`gyrotropic_spectral_entropy_degeneracy_obstruction`, `.mathematics`):**
Explicit unit-sphere witness `x_obs = (![1, 0, 0], ![3/5, 4/5, 0])` proving that non-trivial
gyrotropic LLG precession `L = llgClrSysL (fun _ => 1) x_obs` fails the GENERIC entropy-degeneracy
identity `L *ᵥ ∇S₂(ρ_gram) = 0`:
1. `llgClrSysL (fun _ => 1) x_obs *ᵥ specEntropyGrad x_obs ≠ 0`;
2. `bathL (llgClrSysL (fun _ => 1) x_obs) *ᵥ bathGradS (specEntropyGrad x_obs) T_spec ≠ 0` for
   every `T_spec > 0`;
3. For every `P : CLRProfile`, `r T_spec α : ℝ`, `h`, `η`, `k` with `T_spec ≠ 0`, the naive
   split-entropy precessing velocity `L *ᵥ (-∇F_net) + M *ᵥ (T_spec ∇S₂ + ∇F_net)` differs from
   the true gyrotropic `specFreeGradF` velocity `L *ᵥ (-∇F_spec) + M *ᵥ ∇F_spec` by the exact
   nonzero defect `T_spec • (L *ᵥ ∇S₂) ≠ 0`. -/
theorem gyrotropic_spectral_entropy_degeneracy_obstruction :
    let x_obs : Fin 2 → Fin 3 → ℝ := fun i => if i = 0 then ![1, 0, 0] else ![3 / 5, 4 / 5, 0]
    let L := llgClrSysL (m := 1) (fun _ => 1) x_obs
    let s_int := specEntropyGrad (m := 1) x_obs
    (∀ i, vecNormSq (x_obs i) = 1) ∧
    L *ᵥ s_int ≠ 0 ∧
    (∀ T_spec : ℝ, 0 < T_spec → bathL L *ᵥ bathGradS s_int T_spec ≠ 0) ∧
    (∀ (P : CLRProfile) (r T_spec α : ℝ) (h : Fin 2 → Fin 3 → ℝ) (η : Fin 1 → ℝ) (k : Fin 1 → ℝ),
      T_spec ≠ 0 →
      let M := llgClrSysM P α η x_obs k
      let h_sys := -llgClrGradF P edge2 r h x_obs k
      let gradF := specFreeGradF P edge2 r T_spec h x_obs k
      (L *ᵥ h_sys + M *ᵥ (T_spec • s_int - h_sys)) - (L *ᵥ (-gradF) + M *ᵥ gradF) =
        T_spec • (L *ᵥ s_int) ∧
      L *ᵥ h_sys + M *ᵥ (T_spec • s_int - h_sys) ≠ L *ᵥ (-gradF) + M *ᵥ gradF) := by
  intro x_obs L s_int
  have hx_unit : ∀ i, vecNormSq (x_obs i) = 1 := by
    intro i; fin_cases i
    · change vecNormSq ![1, 0, 0] = 1
      simp [vecNormSq, dotProduct, Fin.sum_univ_three, vec3_val_two]
    · change vecNormSq ![3 / 5, 4 / 5, 0] = 1
      simp [vecNormSq, dotProduct, Fin.sum_univ_three, vec3_val_two]
      norm_num
  have hPR : participationRatio (gramMatrix x_obs) = 25 / 17 := by
    have hB := unit_sphere_participationRatio_bounds (by decide : 0 < 2) x_obs hx_unit
    rw [hB.2.2.2.2.1]
    have hfrob : frobSq (gramMatrix x_obs) = 68 / 25 := by
      unfold frobSq gramMatrix dot
      simp only [Fin.sum_univ_two, Fin.sum_univ_three, Matrix.of_apply, x_obs, ↓reduceIte,
        show (1 : Fin 2) ≠ 0 by decide, vec3_val_zero, vec3_val_one, vec3_val_two]
      norm_num
    rw [hfrob]; norm_num
  have hx0 : x_obs 0 = ![1, 0, 0] := rfl
  have hx1 : x_obs 1 = ![3 / 5, 4 / 5, 0] := rfl
  have hcov0 : (nematicCov x_obs *ᵥ x_obs 0) 1 = 6 / 25 := by
    simp only [Matrix.mulVec, dotProduct, nematicCov, Fin.sum_univ_three, Fin.sum_univ_two,
      hx0, hx1, vec3_val_zero, vec3_val_one, vec3_val_two, Nat.cast_ofNat]
    norm_num
  have hcomp' : (L *ᵥ s_int) (Sum.inl ((0 : Fin 2), (2 : Fin 3))) =
      -(4 * 1 * (25 / 17) / 2) * (6 / 25) := by
    simp only [L, s_int, llgClrSysL, Matrix.mulVec, dotProduct, Fintype.sum_sum_type,
      Fintype.sum_prod_type, Matrix.of_apply, zero_mul, Finset.sum_const_zero, add_zero,
      Fin.sum_univ_two, Fin.sum_univ_three, ↓reduceIte, show (0 : Fin 2) ≠ 1 by decide,
      specEntropyGrad, Sum.elim_inl, crossMat3, hx0, vec3_val_zero, vec3_val_one, vec3_val_two,
      one_mul, neg_zero]
    simp only [spectralRepulsionField, Pi.smul_apply, smul_eq_mul, hPR, hcov0, Nat.cast_ofNat]
    ring
  have hLne : L *ᵥ s_int ≠ 0 := by
    intro hzero
    have hcomp := congrFun hzero (Sum.inl ((0 : Fin 2), (2 : Fin 3)))
    rw [hcomp'] at hcomp
    simp only [Pi.zero_apply] at hcomp
    norm_num at hcomp
  refine ⟨hx_unit, hLne, ?_, ?_⟩
  · intro T_spec hT hbath0
    have hLsk := llgClrSysL_skew_pub (m := 1) (fun _ => 1) x_obs
    have hM0 : (0 : Matrix ((Fin 2 × Fin 3) ⊕ Fin 1) ((Fin 2 × Fin 3) ⊕ Fin 1) ℝ)ᵀ = 0 ∧
        ∀ v, 0 ≤ dotProduct v ((0 : Matrix ((Fin 2 × Fin 3) ⊕ Fin 1) ((Fin 2 × Fin 3) ⊕ Fin 1) ℝ) *ᵥ v) :=
      ⟨by simp, fun v => by simp⟩
    have hgen := bath_generic_lift_degeneracy_and_energy_entropy_balance.1
      T_spec L 0 0 s_int hT hLsk hM0.1 hM0.2
    exact hLne (hgen.2.2.2.2.1.mp hbath0)
  · intro P r T_spec α h η k hTne M h_sys gradF
    have hgrad_eq : T_spec • s_int - h_sys = gradF := by
      funext q
      cases q with
      | inl p =>
        simp only [s_int, specEntropyGrad, h_sys, llgClrGradF, gradF, specFreeGradF, specFreeField,
          spectralRepulsionField, Pi.smul_apply, Pi.sub_apply, Pi.neg_apply, Pi.add_apply,
          Sum.elim_inl, smul_eq_mul]
        ring
      | inr e =>
        simp [s_int, specEntropyGrad, h_sys, llgClrGradF, gradF, specFreeGradF]
    have hdiff : (L *ᵥ h_sys + M *ᵥ (T_spec • s_int - h_sys)) - (L *ᵥ (-gradF) + M *ᵥ gradF) =
        T_spec • (L *ᵥ s_int) := by
      rw [hgrad_eq]
      have hlin : h_sys - (-gradF) = T_spec • s_int := by
        rw [← hgrad_eq]; abel
      calc
        (L *ᵥ h_sys + M *ᵥ gradF) - (L *ᵥ (-gradF) + M *ᵥ gradF)
            = L *ᵥ h_sys - L *ᵥ (-gradF) := by abel
        _ = L *ᵥ (h_sys - (-gradF)) := (Matrix.mulVec_sub L h_sys (-gradF)).symm
        _ = L *ᵥ (T_spec • s_int) := by rw [hlin]
        _ = T_spec • (L *ᵥ s_int) := Matrix.mulVec_smul L T_spec s_int
    refine ⟨hdiff, ?_⟩
    intro heq
    rw [heq, sub_self] at hdiff
    exact hLne ((smul_eq_zero.mp hdiff.symm).resolve_left hTne)

end GyrotropicObstruction

/-! ## Section 4 — Pillar 3: Non-Collapsing Living Coexistence Theorem (Crown Jewel) -/

section Pillar3

/-- **Node 6 (`non_collapsing_living_coexistence_theorem`, `.rooted`, `spine_law_strict`):**
1. **Exact `T_spec = 0`, `h = 0` Global Uniform-Consensus Optimality:** For every `BondGraph n m`
   (`0 < n`) and supercritical `r > 4`, there is a unique positive slope-one bond weight
   `k_cons* > 0` (`clrCostSlope r k_cons* = 1`, hence `Spine.clr η r⁻¹ 0 k_cons* = 0` for every
   `η : ℝ`), and at `T_spec = 0, h = 0` every uniform consensus state `x_cons ≡ u₀` (`PR = 1`,
   `S₂ = 0`) with `k ≡ k_cons*` attains the global maximum of `s2SpectralFreeCap r0Profile g r 0 0`
   over ALL unit configurations `x ∈ (S²)ⁿ` and ALL positive bond vectors `k ∈ (0, ∞)^m`.
2. **Connected Living 4-Ring Non-Collapsing Stationary Equilibrium (`h = 0`, `r > 12`,
   `T_spec > 2 k_cons*`):** On the connected 4-oscillator ring `c4Graph : BondGraph 4 4` at `h = 0`,
   for EVERY `r > 12` and EVERY `T_spec > 2 * k_cons*` (a sufficient local-cone threshold, not the
   global point where uniform consensus first loses optimality):
   - (Exact cone formula & energetic local-maximum failure of uniform consensus) For all `u ∈ [0, 1]`
     and `k > 0`, `s2SpectralFreeCap r0Profile c4Graph r T_spec 0 (c4Cone u) _ (fun _ => k)` equals
     `4 k u - 4 profileCost0 r0Profile r k + T_spec log(2/(1 - 2u + 3u²))`, whose derivative at
     consensus `u = 1`, `k = k_cons*` is strictly negative (`4 k_cons* - 2 T_spec < 0`, so cone
     openings sufficiently close to consensus strictly increase `s2SpectralFreeCap`);
   - (Living non-collapsed full-3D stationary point) Maximizing over the symmetric cone with
     uniform bonds yields `u* ∈ (1/3, 1)` and `k* > 0` such that `x* := c4Cone u*` satisfies:
     (a) **All 4 living `Spine.clr` bonds are strictly supercritical, positive, and zero-drift:**
         `∀ e : Fin 4, ∀ η : ℝ, vecProfileClr r0Profile η r (x* (c4Graph.src e)) (x* (c4Graph.dst e)) k* = 0`
         and `Spine.clr η r⁻¹ (vecBondAngle (x* (c4Graph.src e)) (x* (c4Graph.dst e))) k* = 0`;
     (b) **All 4 full 3D spatial tangent forces vanish identically:**
         `∀ i : Fin 4, tangentProjVec (x* i) (specFreeField c4Graph T_spec 0 x* (fun _ => k*) i) = 0`;
     (c) **Spectral / Rényi-2 diversity is strictly non-collapsed:**
         `1 < participationRatio (gramMatrix x*) ∧ participationRatio (gramMatrix x*) < 3` and
         `0 < renyi2Entropy (gramDensity x*) ∧ renyi2Entropy (gramDensity x*) < Real.log 3`;
     (d) **Strictly beats EVERY uniform consensus state (`x_cons ≡ u₀`) for ALL positive bond
         vectors `k ∈ (0, ∞)⁴`:** for any unit vector `u₀`, `x_cons := fun _ => u₀`, and ANY
         `k : Fin 4 → ℝ` with `∀ e, 0 < k e`,
         `s2SpectralFreeCap r0Profile c4Graph r T_spec 0 x_cons hx_cons k <
          s2SpectralFreeCap r0Profile c4Graph r T_spec 0 x* hx* (fun _ => k*)`.
   - **Honest scope caveat:** `(x*, k*)` is proved to be an exact full-3D stationary point beating
     all uniform consensus states; no local dynamical stability, attraction, or global optimality
     over `(S²)⁴ × (0, ∞)⁴` is proved (numerically it is a saddle for some `r > 12, T_spec > 2 k_cons*`). -/
theorem non_collapsing_living_coexistence_theorem :
    (∀ {n m : ℕ}, 0 < n → ∀ (g : BondGraph n m) (r : ℝ), 4 < r →
      (∃! k_cons : ℝ, 0 < k_cons ∧ clrCostSlope r k_cons = 1) ∧
      (∀ k_cons : ℝ, 0 < k_cons → clrCostSlope r k_cons = 1 →
        (∀ η : ℝ, Spine.clr η r⁻¹ 0 k_cons = 0) ∧
        (∀ (u₀ : Fin 3 → ℝ) (hu₀ : vecNormSq u₀ = 1),
          participationRatio (gramMatrix (fun _ : Fin n => u₀)) = 1 ∧
          renyi2Entropy (gramDensity (fun _ : Fin n => u₀)) = 0 ∧
          ∀ (x : Fin n → Fin 3 → ℝ) (hx : ∀ i, vecNormSq (x i) = 1)
            (k : Fin m → ℝ), (∀ e, 0 < k e) →
            s2SpectralFreeCap r0Profile g r 0 0 x hx k ≤
              s2SpectralFreeCap r0Profile g r 0 0 (fun _ => u₀) (fun _ => hu₀) (fun _ => k_cons)))) ∧
    (∀ (r T_spec : ℝ), 12 < r →
      ∀ (k_cons : ℝ), 0 < k_cons → clrCostSlope r k_cons = 1 →
      2 * k_cons < T_spec →
      (∀ (u : ℝ) (hu0 : 0 ≤ u) (hu1 : u ≤ 1) (k : ℝ), 0 < k →
        s2SpectralFreeCap r0Profile c4Graph r T_spec 0 (c4Cone u) (c4Cone_unit hu0 hu1) (fun _ => k) =
          4 * k * u - 4 * profileCost0 r0Profile r k +
            T_spec * Real.log (2 / (1 - 2 * u + 3 * u ^ 2))) ∧
      HasDerivAt
        (fun u : ℝ => 4 * k_cons * u - 4 * profileCost0 r0Profile r k_cons +
          T_spec * Real.log (2 / (1 - 2 * u + 3 * u ^ 2)))
        (4 * k_cons - 2 * T_spec) 1 ∧
      4 * k_cons - 2 * T_spec < 0 ∧
      ∃ (ustar kstar : ℝ) (hu0 : 0 ≤ ustar) (hu1 : ustar ≤ 1),
        (1 / 3 : ℝ) < ustar ∧ ustar < 1 ∧ 0 < kstar ∧
        let xstar := c4Cone ustar
        let hxstar := c4Cone_unit hu0 hu1
        (∀ (e : Fin 4) (η : ℝ),
          vecProfileClr r0Profile η r (xstar (c4Graph.src e)) (xstar (c4Graph.dst e)) kstar = 0 ∧
          Spine.clr η r⁻¹ (vecBondAngle (xstar (c4Graph.src e)) (xstar (c4Graph.dst e))) kstar = 0) ∧
        (∀ i : Fin 4,
          tangentProjVec (xstar i) (specFreeField c4Graph T_spec 0 xstar (fun _ => kstar) i) = 0) ∧
        (1 < participationRatio (gramMatrix xstar) ∧
          participationRatio (gramMatrix xstar) < 3 ∧
          0 < renyi2Entropy (gramDensity xstar) ∧
          renyi2Entropy (gramDensity xstar) < Real.log 3) ∧
        (∀ (u₀ : Fin 3 → ℝ) (hu₀ : vecNormSq u₀ = 1) (k : Fin 4 → ℝ), (∀ e, 0 < k e) →
          s2SpectralFreeCap r0Profile c4Graph r T_spec 0 (fun _ => u₀) (fun _ => hu₀) k <
            s2SpectralFreeCap r0Profile c4Graph r T_spec 0 xstar hxstar (fun _ => kstar))) := by
  refine ⟨?_, ?_⟩
  · -- Conjunct 1: T_spec = 0 global uniform-consensus optimality
    intro n m hn g r hr4
    have hr : 0 < r := by linarith
    refine ⟨scha_clr_fixedPoint_existsUnique hr (by linarith : 4 < 1 * r), ?_⟩
    intro k_cons hkpos hslope
    refine ⟨?_, ?_⟩
    · intro η
      rw [clr_eq_clrDrift, one_div, inv_inv, Real.cos_zero,
        clrDrift_eq_mobility_form η r 1 k_cons hkpos hr.ne', hslope, sub_self, mul_zero]
    · intro u₀ hu₀
      have hPR1 : participationRatio (gramMatrix (fun _ : Fin n => u₀)) = 1 :=
        (unit_sphere_participationRatio_bounds hn (fun _ : Fin n => u₀) (fun _ => hu₀)).2.2.2.2.2.2.2.2.1.mpr
          (fun _ _ => Or.inl rfl)
      have hS20 : renyi2Entropy (gramDensity (fun _ : Fin n => u₀)) = 0 := by
        rw [(gramDensity_props hn (fun _ : Fin n => u₀) (fun _ => hu₀)).2.2.2.2.2.2.2.2.2.1, hPR1,
          Real.log_one]
      refine ⟨hPR1, hS20, ?_⟩
      intro x hx k hk
      unfold s2SpectralFreeCap
      simp only [zero_mul, add_zero]
      rw [s2NetworkFreeCap_eq_sdNetworkFreeCap_all r0Profile g r 0 x hx k (fun e => (hk e).le),
        s2NetworkFreeCap_eq_sdNetworkFreeCap_all r0Profile g r 0 (fun _ => u₀) (fun _ => hu₀)
          (fun _ => k_cons) (fun _ => hkpos.le)]
      unfold sdNetworkFreeCap
      simp only [Pi.zero_apply, zero_dotProduct, Finset.sum_const_zero, add_zero]
      rw [← Finset.sum_sub_distrib, ← Finset.sum_sub_distrib]
      refine Finset.sum_le_sum fun e _ => ?_
      have hdot_le1 : dotProduct (x (g.src e)) (x (g.dst e)) ≤ 1 := by
        have hcs : (dotProduct (x (g.src e)) (x (g.dst e))) ^ 2 ≤
            vecNormSq (x (g.src e)) * vecNormSq (x (g.dst e)) := by
          unfold vecNormSq dotProduct
          simpa only [sq] using Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (x (g.src e)) (x (g.dst e))
        rw [hx (g.src e), hx (g.dst e), mul_one] at hcs
        nlinarith [sq_nonneg (dotProduct (x (g.src e)) (x (g.dst e)) - 1)]
      have h1 : k e * dotProduct (x (g.src e)) (x (g.dst e)) ≤ k e * 1 :=
        mul_le_mul_of_nonneg_left hdot_le1 (hk e).le
      have h2 := single_bond_le_at_fixedPoint hr hkpos (hk e) hslope
      rw [profileCost0_r0_eq_clrCost_add_const hr (hk e),
        profileCost0_r0_eq_clrCost_add_const hr hkpos]
      have huu : dotProduct u₀ u₀ = 1 := hu₀
      rw [huu]
      linarith
  · -- Conjunct 2: Connected 4-ring C₄ living non-collapsing interior stationary point
    intro r T_spec hr12 k_cons hk_cons_pos hk_cons_sl hT_gt
    have hr : 0 < r := by linarith
    have hcone_eval : ∀ (u : ℝ) (hu0 : 0 ≤ u) (hu1 : u ≤ 1) (k : ℝ), 0 < k →
        s2SpectralFreeCap r0Profile c4Graph r T_spec 0 (c4Cone u) (c4Cone_unit hu0 hu1) (fun _ => k) =
          4 * k * u - 4 * profileCost0 r0Profile r k +
            T_spec * Real.log (2 / (1 - 2 * u + 3 * u ^ 2)) := by
      intro u hu0 hu1 k hk
      unfold s2SpectralFreeCap
      rw [s2NetworkFreeCap_eq_sdNetworkFreeCap_all r0Profile c4Graph r 0 (c4Cone u)
        (c4Cone_unit hu0 hu1) (fun _ => k) (fun _ => hk.le), c4Cone_PR hu0 hu1]
      unfold sdNetworkFreeCap
      simp only [Pi.zero_apply, zero_dotProduct, Finset.sum_const_zero, add_zero,
        c4Cone_edge_dot hu0, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
        nsmul_eq_mul, Nat.cast_ofNat]
      ring
    -- Exact derivative of cone energy in u (smooth for all u : ℝ since 1 - 2u + 3u^2 ≥ 2/3 > 0)
    have hpoly_pos : ∀ u : ℝ, 0 < 1 - 2 * u + 3 * u ^ 2 := fun u => by
      nlinarith [sq_nonneg (3 * u - 1)]
    have hd_u : ∀ (k u : ℝ),
        HasDerivAt
          (fun w : ℝ => 4 * k * w - 4 * profileCost0 r0Profile r k +
            T_spec * Real.log (2 / (1 - 2 * w + 3 * w ^ 2)))
          (4 * k - 2 * T_spec * (3 * u - 1) / (1 - 2 * u + 3 * u ^ 2)) u := by
      intro k u
      have hp : HasDerivAt (fun w : ℝ => 1 - 2 * w + 3 * w ^ 2) (6 * u - 2) u := by
        have h1 := hasDerivAt_const u (1 : ℝ)
        have h2 := (hasDerivAt_id u).const_mul (2 : ℝ)
        have h3 := (hasDerivAt_pow 2 u).const_mul (3 : ℝ)
        refine ((h1.sub h2).add h3).congr_deriv ?_; simp; ring
      have hq : HasDerivAt (fun w : ℝ => 2 / (1 - 2 * w + 3 * w ^ 2))
          (-(2 * (6 * u - 2)) / (1 - 2 * u + 3 * u ^ 2) ^ 2) u := by
        have h1 := (hasDerivAt_const u (2 : ℝ)).fun_div hp (hpoly_pos u).ne'
        refine h1.congr_deriv ?_; ring
      have hlog := hq.log (div_ne_zero (by norm_num) (hpoly_pos u).ne')
      have hlin : HasDerivAt (fun w : ℝ => 4 * k * w - 4 * profileCost0 r0Profile r k) (4 * k) u := by
        simpa using ((hasDerivAt_id u).const_mul (4 * k)).sub_const (4 * profileCost0 r0Profile r k)
      refine (hlin.add (hlog.const_mul T_spec)).congr_deriv ?_
      have hden := (hpoly_pos u).ne'
      field_simp [hden]
      ring
    have hd_at_1 :
        HasDerivAt
          (fun u : ℝ => 4 * k_cons * u - 4 * profileCost0 r0Profile r k_cons +
            T_spec * Real.log (2 / (1 - 2 * u + 3 * u ^ 2)))
          (4 * k_cons - 2 * T_spec) 1 := by
      refine (hd_u k_cons 1).congr_deriv ?_; ring
    refine ⟨hcone_eval, hd_at_1, by linarith, ?_⟩
    -- Compact 2D rectangle optimization on [1/3, 1] × [k_lo / 2, 2 * k_cons]
    obtain ⟨k_lo, ⟨hk_lo_pos, hk_lo_sl⟩, _⟩ :=
      scha_clr_fixedPoint_existsUnique hr (by linarith : 4 < (1 / 3 : ℝ) * r)
    have hmono := clrCostSlope_strictMonoOn hr
    have hk_lo_lt_hi : k_lo < k_cons := by
      by_contra hge
      push Not at hge
      rcases lt_or_eq_of_le hge with hlt | heq
      · have := hmono hk_cons_pos hk_lo_pos hlt
        linarith
      · subst heq; linarith
    let ψ : ℝ × ℝ → ℝ := fun p =>
      4 * p.2 * p.1 - 4 * profileCost0 r0Profile r p.2 +
        T_spec * Real.log (2 / (1 - 2 * p.1 + 3 * p.1 ^ 2))
    let rect : Set (ℝ × ℝ) := Set.Icc (1 / 3 : ℝ) 1 ×ˢ Set.Icc (k_lo / 2) (2 * k_cons)
    have hcomp : IsCompact rect := isCompact_Icc.prod isCompact_Icc
    have hne : rect.Nonempty := ⟨(1, k_cons), ⟨⟨by norm_num, le_rfl⟩, ⟨by linarith, by linarith⟩⟩⟩
    have hcont : ContinuousOn ψ rect := by
      have h1 : ContinuousOn (fun p : ℝ × ℝ => 4 * p.2 * p.1) rect := by fun_prop
      have h2 : ContinuousOn (fun p : ℝ × ℝ => 4 * profileCost0 r0Profile r p.2) rect := by
        refine continuousOn_const.mul ?_
        have hcost_cont : ContinuousOn (profileCost0 r0Profile r) (Set.Ioi (0 : ℝ)) := fun x hx =>
          (profileCost0_hasDerivAt_r0_gww r0Profile (Or.inl rfl) hr hx).continuousAt.continuousWithinAt
        exact hcost_cont.comp continuous_snd.continuousOn fun p hp => by
          show 0 < p.2; linarith [hp.2.1]
      have h3 : ContinuousOn
          (fun p : ℝ × ℝ => T_spec * Real.log (2 / (1 - 2 * p.1 + 3 * p.1 ^ 2))) rect := by
        refine continuousOn_const.mul (ContinuousOn.log ?_ fun p _ =>
          div_ne_zero (by norm_num) (hpoly_pos p.1).ne')
        refine continuousOn_const.div (by fun_prop) fun p _ => (hpoly_pos p.1).ne'
      exact (h1.sub h2).add h3
    obtain ⟨⟨ustar, kstar⟩, hmem, hmax⟩ := hcomp.exists_isMaxOn hne hcont
    have hu_ge : (1 / 3 : ℝ) ≤ ustar := hmem.1.1
    have hu_le : ustar ≤ 1 := hmem.1.2
    have hk_ge : k_lo / 2 ≤ kstar := hmem.2.1
    have hk_le : kstar ≤ 2 * k_cons := hmem.2.2
    have hkstar_pos : 0 < kstar := by linarith
    have hd_k : ∀ (u k : ℝ), 0 < k →
        HasDerivAt (fun x : ℝ => ψ (u, x)) (4 * (u - clrCostSlope r k)) k := by
      intro u k hk
      have h1 : HasDerivAt (fun x : ℝ => 4 * x * u) (4 * u) k := by
        convert (hasDerivAt_id k).const_mul (4 * u) using 1
        · funext x; simp [id]; ring
        · ring
      have h2 : HasDerivAt (fun x : ℝ => 4 * profileCost0 r0Profile r x)
          (4 * clrCostSlope r k) k := by
        have := (profileCost0_hasDerivAt_r0_gww r0Profile (Or.inl rfl) hr hk).const_mul 4
        convert this using 1
      have h3 := hasDerivAt_const k (T_spec * Real.log (2 / (1 - 2 * u + 3 * u ^ 2)))
      refine ((h1.sub h2).add h3).congr_deriv ?_; ring
    -- Step 1: kstar is strictly interior in (k_lo / 2, 2 * k_cons)
    have hk_gt_lo : k_lo / 2 < kstar := by
      by_contra hle
      have heq : kstar = k_lo / 2 := le_antisymm (not_lt.mp hle) hk_ge
      have hder_pos : 0 < 4 * (ustar - clrCostSlope r kstar) := by
        have hsl : clrCostSlope r kstar < 1 / 3 := by
          rw [heq, ← hk_lo_sl]
          exact hmono (show (0 : ℝ) < k_lo / 2 by linarith) hk_lo_pos (by linarith)
        linarith
      obtain ⟨k', hk'_gt, hk'_le, hgt_val⟩ := exists_gt_right_of_hasDerivAt_pos
        (hd_k ustar kstar hkstar_pos) hder_pos (by linarith : kstar < 2 * k_cons)
      have hle_val : ψ (ustar, k') ≤ ψ (ustar, kstar) := hmax ⟨hmem.1, ⟨by linarith, hk'_le⟩⟩
      linarith
    have hk_lt_hi : kstar < 2 * k_cons := by
      by_contra hge
      have heq : kstar = 2 * k_cons := le_antisymm hk_le (not_lt.mp hge)
      have hder_neg : 4 * (ustar - clrCostSlope r kstar) < 0 := by
        have hsl : 1 < clrCostSlope r kstar := by
          rw [heq, ← hk_cons_sl]
          exact hmono hk_cons_pos (show (0 : ℝ) < 2 * k_cons by linarith) (by linarith)
        linarith
      obtain ⟨k', hk'_ge, hk'_lt, hgt_val⟩ := exists_gt_left_of_hasDerivAt_neg
        (hd_k ustar kstar hkstar_pos) hder_neg (by linarith : k_lo / 2 < kstar)
      have hle_val : ψ (ustar, k') ≤ ψ (ustar, kstar) := hmax ⟨hmem.1, ⟨hk'_ge, by linarith⟩⟩
      linarith
    -- Fermat's theorem on kstar -> exact living Spine.clr equilibrium!
    have hk_stat : clrCostSlope r kstar = ustar := by
      have hloc : IsLocalMax (fun x : ℝ => ψ (ustar, x)) kstar :=
        Filter.eventually_of_mem (Ioo_mem_nhds hk_gt_lo hk_lt_hi) fun x hx =>
          hmax ⟨hmem.1, ⟨hx.1.le, hx.2.le⟩⟩
      have h0 := hloc.hasDerivAt_eq_zero (hd_k ustar kstar hkstar_pos)
      linarith
    -- Step 2: ustar is strictly interior in (1/3, 1)
    have hu_gt : (1 / 3 : ℝ) < ustar := by
      by_contra hle
      have heq : ustar = 1 / 3 := le_antisymm (not_lt.mp hle) hu_ge
      have hder_pos : 0 < 4 * kstar - 2 * T_spec * (3 * ustar - 1) / (1 - 2 * ustar + 3 * ustar ^ 2) := by
        rw [heq]; norm_num; linarith
      obtain ⟨u', hu'_gt, hu'_le, hgt_val⟩ := exists_gt_right_of_hasDerivAt_pos
        (hd_u kstar ustar) hder_pos (by linarith : ustar < 1)
      have hle_val : ψ (u', kstar) ≤ ψ (ustar, kstar) := hmax ⟨⟨by linarith, hu'_le⟩, hmem.2⟩
      linarith
    have hbeat_cons : ψ (1, k_cons) < ψ (ustar, kstar) := by
      obtain ⟨u', hu'_ge, hu'_lt, hgt_val⟩ := exists_gt_left_of_hasDerivAt_neg
        hd_at_1 (by linarith : 4 * k_cons - 2 * T_spec < 0) (by norm_num : (1 / 3 : ℝ) < 1)
      have hle_val : ψ (u', k_cons) ≤ ψ (ustar, kstar) :=
        hmax ⟨⟨hu'_ge, hu'_lt.le⟩, ⟨by linarith, by linarith⟩⟩
      change ψ (1, k_cons) < ψ (u', k_cons) at hgt_val
      linarith
    have hu_lt : ustar < 1 := by
      by_contra hge
      have heq : ustar = 1 := le_antisymm hu_le (not_lt.mp hge)
      have hk_eq_cons : kstar = k_cons := by
        rw [heq] at hk_stat
        exact (scha_clr_fixedPoint_existsUnique hr (by linarith : 4 < 1 * r)).unique
          ⟨hkstar_pos, hk_stat⟩ ⟨hk_cons_pos, hk_cons_sl⟩
      rw [heq, hk_eq_cons] at hbeat_cons
      exact lt_irrefl _ hbeat_cons
    -- Fermat's theorem on ustar -> exact full 3D spatial tangent equilibrium!
    have hu_stat : 4 * kstar - 2 * T_spec * (3 * ustar - 1) / (1 - 2 * ustar + 3 * ustar ^ 2) = 0 := by
      have hloc : IsLocalMax (fun w : ℝ => ψ (w, kstar)) ustar :=
        Filter.eventually_of_mem (Ioo_mem_nhds hu_gt hu_lt) fun w hw =>
          hmax ⟨⟨hw.1.le, hw.2.le⟩, hmem.2⟩
      exact hloc.hasDerivAt_eq_zero (hd_u kstar ustar)
    have hu0 : 0 ≤ ustar := by linarith
    have hu1 : ustar ≤ 1 := hu_le
    refine ⟨ustar, kstar, hu0, hu1, hu_gt, hu_lt, hkstar_pos, ?_, ?_, ?_, ?_⟩
    · -- (a) All 4 living Spine.clr bonds are zero-drift
      intro e η
      have hdot := c4Cone_edge_dot hu0 e
      have hvec : vecProfileClr r0Profile η r (c4Cone ustar (c4Graph.src e))
          (c4Cone ustar (c4Graph.dst e)) kstar = 0 := by
        rw [vecProfileClr_eq_mobility_form r0Profile hr hkstar_pos
          (c4Cone_unit hu0 hu1 _) (c4Cone_unit hu0 hu1 _), hdot]
        change η * R0 kstar * (ustar - clrCostSlope r kstar) = 0
        rw [hk_stat, sub_self, mul_zero]
      have hsp : Spine.clr η r⁻¹ (vecBondAngle (c4Cone ustar (c4Graph.src e))
          (c4Cone ustar (c4Graph.dst e))) kstar = 0 := by
        rw [clr_eq_clrDrift, one_div, inv_inv]
        have hcos : Real.cos (vecBondAngle (c4Cone ustar (c4Graph.src e))
            (c4Cone ustar (c4Graph.dst e))) = ustar := by
          unfold vecBondAngle
          rw [hdot, Real.cos_arccos (by linarith) (by linarith)]
        rw [hcos, clrDrift_eq_mobility_form η r ustar kstar hkstar_pos hr.ne', hk_stat, sub_self,
          mul_zero]
      exact ⟨hvec, hsp⟩
    · -- (b) All 4 full 3D spatial tangent forces vanish identically
      exact c4Cone_tangentForce_zero hu0 hu1 hu_stat
    · -- (c) Strict non-collapsed spectral diversity: 1 < PR < 3 and 0 < S_2 < log 3
      have hPR := c4Cone_PR hu0 hu1
      have hden_pos : 0 < 1 - 2 * ustar + 3 * ustar ^ 2 := hpoly_pos ustar
      have hden_lt2 : 1 - 2 * ustar + 3 * ustar ^ 2 < 2 := by
        nlinarith
      have hden_gt23 : (2 / 3 : ℝ) < 1 - 2 * ustar + 3 * ustar ^ 2 := by
        nlinarith [sq_pos_of_ne_zero (show 3 * ustar - 1 ≠ 0 by linarith)]
      have hPR_gt1 : 1 < participationRatio (gramMatrix (c4Cone ustar)) := by
        rw [hPR, one_lt_div hden_pos]; exact hden_lt2
      have hPR_lt3 : participationRatio (gramMatrix (c4Cone ustar)) < 3 := by
        rw [hPR, div_lt_iff₀ hden_pos]; linarith
      have hS2_eq := (gramDensity_props (by decide : 0 < 4) (c4Cone ustar)
        (c4Cone_unit hu0 hu1)).2.2.2.2.2.2.2.2.2.1
      refine ⟨hPR_gt1, hPR_lt3, ?_, ?_⟩
      · rw [hS2_eq]; exact Real.log_pos hPR_gt1
      · rw [hS2_eq]; exact Real.log_lt_log (by linarith) hPR_lt3
    · -- (d) Strictly beats EVERY uniform consensus state for ALL positive k
      intro u₀ hu₀ k hk
      have hcons_le : s2SpectralFreeCap r0Profile c4Graph r T_spec 0 (fun _ => u₀) (fun _ => hu₀) k ≤
          ψ (1, k_cons) := by
        have hPR1 : participationRatio (gramMatrix (fun _ : Fin 4 => u₀)) = 1 :=
          (unit_sphere_participationRatio_bounds (by decide : 0 < 4) (fun _ : Fin 4 => u₀)
            (fun _ => hu₀)).2.2.2.2.2.2.2.2.1.mpr (fun _ _ => Or.inl rfl)
        unfold s2SpectralFreeCap
        rw [hPR1, Real.log_one, mul_zero, add_zero,
          s2NetworkFreeCap_eq_sdNetworkFreeCap_all r0Profile c4Graph r 0
            (fun _ => u₀) (fun _ => hu₀) k (fun e => (hk e).le)]
        unfold sdNetworkFreeCap
        simp only [Pi.zero_apply, zero_dotProduct, Finset.sum_const_zero, add_zero]
        have hψ1 : ψ (1, k_cons) = ∑ _e : Fin 4, (k_cons * 1 - profileCost0 r0Profile r k_cons) := by
          dsimp only [ψ]
          have hlog1 : Real.log (2 / (1 - 2 * 1 + 3 * (1 : ℝ) ^ 2)) = 0 := by
            norm_num
          rw [hlog1, mul_zero, add_zero]
          simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
            Nat.cast_ofNat]
          ring
        rw [hψ1, ← Finset.sum_sub_distrib]
        refine Finset.sum_le_sum fun e _ => ?_
        have huu : dotProduct u₀ u₀ = 1 := hu₀
        rw [huu]
        have hsb := single_bond_le_at_fixedPoint hr hk_cons_pos (hk e) hk_cons_sl
        rw [profileCost0_r0_eq_clrCost_add_const hr (hk e),
          profileCost0_r0_eq_clrCost_add_const hr hk_cons_pos]
        linarith
      have hstar_eq : s2SpectralFreeCap r0Profile c4Graph r T_spec 0 (c4Cone ustar)
          (c4Cone_unit hu0 hu1) (fun _ => kstar) = ψ (ustar, kstar) := by
        unfold s2SpectralFreeCap
        rw [s2NetworkFreeCap_eq_sdNetworkFreeCap_all r0Profile c4Graph r 0 (c4Cone ustar)
          (c4Cone_unit hu0 hu1) (fun _ => kstar) (fun _ => hkstar_pos.le), c4Cone_PR hu0 hu1]
        unfold sdNetworkFreeCap
        simp only [Pi.zero_apply, zero_dotProduct, Finset.sum_const_zero, add_zero,
          c4Cone_edge_dot hu0, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
          nsmul_eq_mul, Nat.cast_ofNat]
        dsimp only [ψ]; ring
      rw [hstar_eq]
      exact lt_of_le_of_lt hcons_le hbeat_cons

end Pillar3

/-! ## Section 5 — Pillar 4: Honest Trade-Off & Divergence Theorem -/

section Pillar4

private lemma witness_B_repulsion_vals :
    let φ0 : Fin 2 → ℝ := ![-Real.pi / 8, Real.pi / 8]
    specPhaseRepulsion 2 φ0 0 = -(4 / 3 : ℝ) ∧
    specPhaseRepulsion 2 φ0 1 = (4 / 3 : ℝ) := by
  intro φ0
  have hdiff0 : bondDiff edge2 φ0 0 = -(Real.pi / 4) := by
    simp [bondDiff, edge2, φ0]; ring
  have hcos0 : Real.cos (bondDiff edge2 φ0 0) = Real.sqrt 2 / 2 := by
    rw [hdiff0, Real.cos_neg, Real.cos_pi_div_four]
  have hPR0 : participationRatio (gramMatrix (circleZ φ0)) = 4 / 3 := by
    have hB := unit_sphere_participationRatio_bounds (by decide : 0 < 2) (circleZ φ0)
      (circleZ_unit φ0)
    rw [hB.2.2.2.2.1]
    have hfrob : frobSq (gramMatrix (circleZ φ0)) = 3 := by
      unfold frobSq gramMatrix
      simp only [Fin.sum_univ_two, Matrix.of_apply, circleZ_dot, sub_self, Real.cos_zero]
      have hc01 : Real.cos (φ0 0 - φ0 1) = Real.sqrt 2 / 2 := hcos0
      have hc10 : Real.cos (φ0 1 - φ0 0) = Real.sqrt 2 / 2 := by
        rw [show φ0 1 - φ0 0 = -(φ0 0 - φ0 1) by ring, Real.cos_neg]; exact hc01
      rw [hc01, hc10]
      have hsq : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
      nlinarith only [hsq]
    rw [hfrob]; norm_num
  have hcos_sq : Real.cos (Real.pi / 8) ^ 2 + Real.sin (Real.pi / 8) ^ 2 = 1 :=
    Real.cos_sq_add_sin_sq (Real.pi / 8)
  have h2cos : Real.cos (Real.pi / 4) = Real.cos (Real.pi / 8) ^ 2 - Real.sin (Real.pi / 8) ^ 2 := by
    have := Real.cos_two_mul (Real.pi / 8)
    rw [show 2 * (Real.pi / 8) = Real.pi / 4 by ring] at this
    linarith only [this, hcos_sq]
  have h2sin : Real.sin (Real.pi / 4) = 2 * Real.sin (Real.pi / 8) * Real.cos (Real.pi / 8) := by
    have := Real.sin_two_mul (Real.pi / 8)
    rw [show 2 * (Real.pi / 8) = Real.pi / 4 by ring] at this
    linarith only [this]
  have hval_c : Real.cos (Real.pi / 4) = Real.sqrt 2 / 2 := Real.cos_pi_div_four
  have hval_s : Real.sin (Real.pi / 4) = Real.sqrt 2 / 2 := Real.sin_pi_div_four
  have hsq : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hcov0 : dotProduct (nematicCov (circleZ φ0) *ᵥ circleZ φ0 0) (circleTan (φ0 0)) =
      (1 / 4 : ℝ) := by
    unfold nematicCov circleZ circleTan
    simp only [φ0, dotProduct, Matrix.mulVec, Fin.sum_univ_two, Nat.cast_ofNat,
      Matrix.cons_val_zero, Matrix.cons_val_one,
      neg_div, Real.cos_neg, Real.sin_neg]
    have hfact :
        ((Real.cos (Real.pi / 8) * Real.cos (Real.pi / 8) +
          Real.cos (Real.pi / 8) * Real.cos (Real.pi / 8)) / 2 * Real.cos (Real.pi / 8) +
         (Real.cos (Real.pi / 8) * -Real.sin (Real.pi / 8) +
          Real.cos (Real.pi / 8) * Real.sin (Real.pi / 8)) / 2 * -Real.sin (Real.pi / 8)) *
          Real.sin (Real.pi / 8) +
        ((-Real.sin (Real.pi / 8) * Real.cos (Real.pi / 8) +
          Real.sin (Real.pi / 8) * Real.cos (Real.pi / 8)) / 2 * Real.cos (Real.pi / 8) +
         (-Real.sin (Real.pi / 8) * -Real.sin (Real.pi / 8) +
          Real.sin (Real.pi / 8) * Real.sin (Real.pi / 8)) / 2 * -Real.sin (Real.pi / 8)) *
          Real.cos (Real.pi / 8) =
        (1 / 2 : ℝ) * (2 * Real.sin (Real.pi / 8) * Real.cos (Real.pi / 8)) *
          (Real.cos (Real.pi / 8) ^ 2 - Real.sin (Real.pi / 8) ^ 2) := by ring
    calc
      _ = (1 / 2 : ℝ) * (2 * Real.sin (Real.pi / 8) * Real.cos (Real.pi / 8)) *
            (Real.cos (Real.pi / 8) ^ 2 - Real.sin (Real.pi / 8) ^ 2) := by
              linarith only [hfact]
      _ = (1 / 2 : ℝ) * Real.sin (Real.pi / 4) * Real.cos (Real.pi / 4) := by
              rw [← h2sin, ← h2cos]
      _ = 1 / 4 := by rw [hval_s, hval_c]; nlinarith only [hsq]
  have hcov1 : dotProduct (nematicCov (circleZ φ0) *ᵥ circleZ φ0 1) (circleTan (φ0 1)) =
      -(1 / 4 : ℝ) := by
    unfold nematicCov circleZ circleTan
    simp only [φ0, dotProduct, Matrix.mulVec, Fin.sum_univ_two, Nat.cast_ofNat,
      Matrix.cons_val_zero, Matrix.cons_val_one,
      neg_div, Real.cos_neg, Real.sin_neg]
    have hfact :
        ((Real.cos (Real.pi / 8) * Real.cos (Real.pi / 8) +
          Real.cos (Real.pi / 8) * Real.cos (Real.pi / 8)) / 2 * Real.cos (Real.pi / 8) +
         (Real.cos (Real.pi / 8) * -Real.sin (Real.pi / 8) +
          Real.cos (Real.pi / 8) * Real.sin (Real.pi / 8)) / 2 * Real.sin (Real.pi / 8)) *
          -Real.sin (Real.pi / 8) +
        ((-Real.sin (Real.pi / 8) * Real.cos (Real.pi / 8) +
          Real.sin (Real.pi / 8) * Real.cos (Real.pi / 8)) / 2 * Real.cos (Real.pi / 8) +
         (-Real.sin (Real.pi / 8) * -Real.sin (Real.pi / 8) +
          Real.sin (Real.pi / 8) * Real.sin (Real.pi / 8)) / 2 * Real.sin (Real.pi / 8)) *
          Real.cos (Real.pi / 8) =
        -(1 / 2 : ℝ) * (2 * Real.sin (Real.pi / 8) * Real.cos (Real.pi / 8)) *
          (Real.cos (Real.pi / 8) ^ 2 - Real.sin (Real.pi / 8) ^ 2) := by ring
    calc
      _ = -(1 / 2 : ℝ) * (2 * Real.sin (Real.pi / 8) * Real.cos (Real.pi / 8)) *
            (Real.cos (Real.pi / 8) ^ 2 - Real.sin (Real.pi / 8) ^ 2) := by
              linarith only [hfact]
      _ = -(1 / 2 : ℝ) * Real.sin (Real.pi / 4) * Real.cos (Real.pi / 4) := by
              rw [← h2sin, ← h2cos]
      _ = -(1 / 4 : ℝ) := by rw [hval_s, hval_c]; nlinarith only [hsq]
  constructor
  · unfold specPhaseRepulsion spectralRepulsionField
    rw [smul_dotProduct, smul_eq_mul, hPR0, hcov0]; norm_num
  · unfold specPhaseRepulsion spectralRepulsionField
    rw [smul_dotProduct, smul_eq_mul, hPR0, hcov1]; norm_num

private lemma witness_B_living_divergence :
    let r_w : ℝ := 4 / R0 1
    let φ0 : Fin 2 → ℝ := ![-Real.pi / 8, Real.pi / 8]
    0 < r_w ∧
    (∀ (φ : ℝ → Fin 2 → ℝ) (k : ℝ → Fin 1 → NNReal),
      φ 0 = φ0 →
      k 0 = (fun _ => (1 : NNReal)) →
      (∀ i : Fin 2, HasDerivAt (fun s => φ s i)
        (Spine.phaseDrift (bondCoupling edge2 (k 0)) (Spine.unitState (φ 0)) i +
          specPhaseRepulsion 2 (φ 0) i) 0) →
      (∀ e : Fin 1, HasDerivAt (fun s => (k s e : ℝ))
        (Spine.clr 1 r_w⁻¹ (bondDiff edge2 (φ 0) e) (k 0 e)) 0) →
      0 < deriv (fun s => (k s 0 : ℝ)) 0 ∧
      0 < deriv (fun s => phaseSpectralFreeCap edge2 r_w 2 (φ s) (fun e => (k s e : ℝ))) 0 ∧
      0 < deriv (fun s => renyi2Entropy (gramDensity (circleZ (φ s)))) 0 ∧
      deriv (fun s => JointCoherenceAscent.freeCapital edge2 r_w (φ s) (fun e => (k s e : ℝ))) 0 < 0) ∧
    (∃ (φ : ℝ → Fin 2 → ℝ) (k : ℝ → Fin 1 → NNReal),
      φ 0 = φ0 ∧
      k 0 = (fun _ => (1 : NNReal)) ∧
      (∀ i : Fin 2, HasDerivAt (fun s => φ s i)
        (Spine.phaseDrift (bondCoupling edge2 (k 0)) (Spine.unitState (φ 0)) i +
          specPhaseRepulsion 2 (φ 0) i) 0) ∧
      (∀ e : Fin 1, HasDerivAt (fun s => (k s e : ℝ))
        (Spine.clr 1 r_w⁻¹ (bondDiff edge2 (φ 0) e) (k 0 e)) 0)) := by
  intro r_w φ0
  have hR1_bounds := R0_pos_lt_self 1 one_pos
  have hR1 : 0 < R0 1 := hR1_bounds.1
  have hR1_lt : R0 1 < 1 := hR1_bounds.2
  have hsq2_gt1 : 1 < Real.sqrt 2 := by
    rw [Real.lt_sqrt (by norm_num)]; norm_num
  have hsq2_lt : Real.sqrt 2 < 2 := by
    rw [Real.sqrt_lt' (by norm_num)]; norm_num
  have hrw_pos : 0 < r_w := div_pos (by norm_num) hR1
  have hdiff0 : bondDiff edge2 φ0 0 = -(Real.pi / 4) := by
    simp [bondDiff, edge2, φ0]; ring
  have hcos0 : Real.cos (bondDiff edge2 φ0 0) = Real.sqrt 2 / 2 := by
    rw [hdiff0, Real.cos_neg, Real.cos_pi_div_four]
  have hsin0 : Real.sin (bondDiff edge2 φ0 0) = -(Real.sqrt 2 / 2) := by
    rw [hdiff0, Real.sin_neg, Real.sin_pi_div_four]
  set v : Fin 2 → ℝ := fun i =>
    Spine.phaseDrift (bondCoupling edge2 (fun _ => (1 : NNReal))) (Spine.unitState φ0) i +
      specPhaseRepulsion 2 φ0 i
  set b : ℝ := R0 1 * (Real.sqrt 2 / 2 - 1 / 2)
  have hb_pos : 0 < b := mul_pos hR1 (by linarith only [hsq2_gt1])
  have hclr0 : Spine.clr 1 r_w⁻¹ (bondDiff edge2 φ0 0) 1 = b := by
    rw [clr_eq_clrDrift, one_div, inv_inv, hcos0]
    unfold clrDrift
    dsimp only [r_w, b]
    field_simp [hR1.ne']
    ring
  have hslope0 : clrCostSlope r_w 1 = 1 / 2 := by
    unfold clrCostSlope
    dsimp only [r_w]
    field_simp [hR1.ne']
    ring
  have hspec_rep_vals :
      specPhaseRepulsion 2 φ0 0 = -(4 / 3 : ℝ) ∧
      specPhaseRepulsion 2 φ0 1 = (4 / 3 : ℝ) := witness_B_repulsion_vals
  have hdrift_vals :
      Spine.phaseDrift (bondCoupling edge2 (fun _ => (1 : NNReal))) (Spine.unitState φ0) 0 =
        Real.sqrt 2 / 2 ∧
      Spine.phaseDrift (bondCoupling edge2 (fun _ => (1 : NNReal))) (Spine.unitState φ0) 1 =
        -(Real.sqrt 2 / 2) := by
    constructor
    · rw [phaseDrift_unit_eq_neg_phaseGrad]
      unfold phaseGrad
      rw [Fin.sum_univ_one, hsin0]
      simp [edge2]
    · rw [phaseDrift_unit_eq_neg_phaseGrad]
      unfold phaseGrad
      rw [Fin.sum_univ_one, hsin0]
      simp [edge2]
  have hv0 : v 0 = Real.sqrt 2 / 2 - 4 / 3 := by dsimp only [v]; linarith [hdrift_vals.1, hspec_rep_vals.1]
  have hv1 : v 1 = 4 / 3 - Real.sqrt 2 / 2 := by dsimp only [v]; linarith [hdrift_vals.2, hspec_rep_vals.2]
  refine ⟨hrw_pos, ?_, ?_⟩
  · -- (i) Universal instantaneous t = 0 divergence for EVERY differentiable ODE curve through (φ0, 1)
    intro φ k hφ_init hk_init hφ_ode hk_ode
    have hk0_val : k 0 0 = 1 := congrFun hk_init 0
    have hφ_d : ∀ i : Fin 2, HasDerivAt (fun s => φ s i) (v i) 0 := fun i => by
      have hi := hφ_ode i
      rwa [hφ_init, hk_init] at hi
    have hk_d0 : HasDerivAt (fun s => (k s 0 : ℝ)) b 0 := by
      have h0 := hk_ode 0
      rw [hφ_init, hk0_val, NNReal.coe_one, hclr0] at h0
      exact h0
    have hk_pos_deriv : 0 < deriv (fun s => (k s 0 : ℝ)) 0 := by
      rw [hk_d0.deriv]; exact hb_pos
    have hasc := coupled_living_spectral_free_coherence_ascent.1 (by decide : 0 < 2)
      edge2 1 r_w 2 φ k 0 zero_le_one hrw_pos
      (fun e => by rw [hk_init]; exact zero_lt_one)
      hφ_ode hk_ode
    have hsf_pos : 0 < deriv (fun s => phaseSpectralFreeCap edge2 r_w 2 (φ s)
        (fun e => (k s e : ℝ))) 0 := by
      rw [hasc.1.deriv, hφ_init, hk_init]
      have h1 : 0 < ∑ i : Fin 2,
          (Spine.phaseDrift (bondCoupling edge2 (fun _ => (1 : NNReal))) (Spine.unitState φ0) i +
            specPhaseRepulsion 2 φ0 i) ^ 2 := by
        rw [Fin.sum_univ_two, hdrift_vals.1, hdrift_vals.2, hspec_rep_vals.1, hspec_rep_vals.2]
        have hpos1 : (0 : ℝ) < -(Real.sqrt 2 / 2) + 4 / 3 := by linarith only [hsq2_lt]
        exact add_pos_of_nonneg_of_pos (sq_nonneg _) (sq_pos_of_pos hpos1)
      have h2 : 0 ≤ ∑ e : Fin 1, clrMobility 1 ((1 : NNReal) : ℝ) *
          (clrCostSlope r_w ((1 : NNReal) : ℝ) - Real.cos (bondDiff edge2 φ0 e)) ^ 2 :=
        Finset.sum_nonneg fun _ _ =>
          mul_nonneg (clrMobility_nonneg 1 1 zero_le_one one_pos) (sq_nonneg _)
      exact lt_of_lt_of_le h1 (le_add_of_nonneg_right h2)
    have hdS2 : HasDerivAt (fun s => renyi2Entropy (gramDensity (circleZ (φ s))))
        ((2 / 3 : ℝ) * v 1 - (2 / 3 : ℝ) * v 0) 0 := by
      have hfn : (fun s => renyi2Entropy (gramDensity (circleZ (φ s)))) =
          fun s => Real.log (participationRatio (gramMatrix (circleZ (φ s)))) := by
        funext s
        exact (gramDensity_props (by decide : 0 < 2) (circleZ (φ s)) (circleZ_unit _)).2.2.2.2.2.2.2.2.2.1
      rw [hfn]
      have hcirc : ∀ i : Fin 2, HasDerivAt (fun s => circleZ (φ s) i) (v i • circleTan (φ0 i)) 0 := by
        intro i; rw [hasDerivAt_pi]; intro a
        fin_cases a
        · simpa [circleZ, circleTan, hφ_init, Pi.smul_apply, smul_eq_mul, mul_comm, mul_neg] using
            (hφ_d i).cos
        · simpa [circleZ, circleTan, hφ_init, Pi.smul_apply, smul_eq_mul, mul_comm] using
            (hφ_d i).sin
      have hlog := hasDerivAt_log_PR_curve (by decide : 0 < 2) (fun s => circleZ (φ s))
        (fun s i => circleZ_unit (φ s) i) (fun i => v i • circleTan (φ0 i)) 0 hcirc
      refine hlog.congr_deriv ?_
      rw [hφ_init, Fin.sum_univ_two]
      have hterm : ∀ i : Fin 2,
          dotProduct (spectralRepulsionField 1 (circleZ φ0) i) (v i • circleTan (φ0 i)) =
            (1 / 2 : ℝ) * specPhaseRepulsion 2 φ0 i * v i := fun i => by
        unfold specPhaseRepulsion spectralRepulsionField
        simp only [dotProduct_smul, smul_dotProduct, smul_eq_mul]
        ring
      rw [hterm 0, hterm 1, hspec_rep_vals.1, hspec_rep_vals.2]
      ring
    have hS2_pos : 0 < deriv (fun s => renyi2Entropy (gramDensity (circleZ (φ s)))) 0 := by
      rw [hdS2.deriv, hv0, hv1]; linarith only [hsq2_lt]
    have hdfree : HasDerivAt
        (fun s => JointCoherenceAscent.freeCapital edge2 r_w (φ s) (fun e => (k s e : ℝ)))
        (b * (Real.sqrt 2 / 2 - 1 / 2) - Real.sqrt 2 * v 1) 0 := by
      have hfn : (fun s => JointCoherenceAscent.freeCapital edge2 r_w (φ s) (fun e => (k s e : ℝ))) =
          fun s => (k s 0 : ℝ) * Real.cos (φ s 0 - φ s 1) - clrCost r_w (k s 0 : ℝ) := by
        funext s; simp only [JointCoherenceAscent.freeCapital, Fin.sum_univ_one, bondDiff, edge2]
      rw [hfn]
      have hcos_d : HasDerivAt (fun s => Real.cos (φ s 0 - φ s 1))
          (-Real.sin (φ 0 0 - φ 0 1) * (v 0 - v 1)) 0 := ((hφ_d 0).fun_sub (hφ_d 1)).cos
      have hcost_d : HasDerivAt (fun s => clrCost r_w (k s 0 : ℝ))
          (clrCostSlope r_w (k 0 0 : ℝ) * b) 0 := by
        have h1 : HasDerivAt (clrCost r_w) (clrCostSlope r_w (k 0 0 : ℝ)) (k 0 0 : ℝ) :=
          clrCost_hasDerivAt r_w (k 0 0 : ℝ) (by rw [hk0_val, NNReal.coe_one]; exact one_pos)
        exact h1.comp 0 hk_d0
      refine ((hk_d0.fun_mul hcos_d).fun_sub hcost_d).congr_deriv ?_
      have hinit_diff : φ 0 0 - φ 0 1 = bondDiff edge2 φ0 0 := by simp [hφ_init, bondDiff, edge2]
      rw [hinit_diff, hcos0, hsin0, hk0_val, NNReal.coe_one, hslope0, hv0, hv1]
      ring
    have hfree_neg : deriv
        (fun s => JointCoherenceAscent.freeCapital edge2 r_w (φ s) (fun e => (k s e : ℝ))) 0 < 0 := by
      rw [hdfree.deriv]
      have hsq : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
      have hsq_pos : 0 < (Real.sqrt 2 / 2 - 1 / 2) ^ 2 :=
        sq_pos_of_pos (by linarith only [hsq2_gt1])
      have hterm_lt : b * (Real.sqrt 2 / 2 - 1 / 2) < (Real.sqrt 2 / 2 - 1 / 2) ^ 2 := by
        dsimp only [b]
        have h1 : R0 1 * (Real.sqrt 2 / 2 - 1 / 2) * (Real.sqrt 2 / 2 - 1 / 2) =
            R0 1 * (Real.sqrt 2 / 2 - 1 / 2) ^ 2 := by ring
        rw [h1]
        nlinarith only [hR1_lt, hsq_pos]
      rw [hv1]
      nlinarith only [hterm_lt, hsq, hsq2_gt1]
    exact ⟨hk_pos_deriv, hsf_pos, hS2_pos, hfree_neg⟩
  · -- (ii) Explicit smooth positive t = 0 tangent witness realizing all hypotheses
    let φ : ℝ → Fin 2 → ℝ := fun s i => φ0 i + s * v i
    let k : ℝ → Fin 1 → NNReal := fun s _ => ⟨Real.exp (b * s), (Real.exp_pos _).le⟩
    have hφ_init : φ 0 = φ0 := by funext i; simp [φ]
    have hk_init : k 0 = (fun _ => (1 : NNReal)) := by
      funext e; apply NNReal.eq; change Real.exp (b * 0) = 1; rw [mul_zero, Real.exp_zero]
    refine ⟨φ, k, hφ_init, hk_init, ?_, ?_⟩
    · intro i
      rw [hφ_init, hk_init]
      have h : HasDerivAt (fun s => φ0 i + s * v i) (v i) 0 := by
        have h1 := (hasDerivAt_const (0 : ℝ) (φ0 i)).fun_add ((hasDerivAt_id (0 : ℝ)).mul_const (v i))
        refine h1.congr_deriv ?_; ring
      exact h
    · intro e
      have he : e = 0 := Subsingleton.elim e 0
      subst he
      rw [hφ_init, hk_init]
      change HasDerivAt (fun s => Real.exp (b * s)) (Spine.clr 1 r_w⁻¹ (bondDiff edge2 φ0 0) 1) 0
      rw [hclr0]
      have h1 := ((hasDerivAt_id' (0 : ℝ)).const_mul b).exp
      refine h1.congr_deriv ?_; simp [Real.exp_zero]

/-- **Node 7 (`spectral_free_honest_tradeoff_and_divergence_theorem`, `.rooted`,
`spine_law_strict`):**
1. **Exact Finite-Difference & Instantaneous Transfer Laws + Joint-Rise Condition:**
   - Exact finite-difference test `transfer_iff` linking `spectralCoherenceCapital` to
     `JointCoherenceAscent.freeCapital` and `clrMaintenance`.
   - Along any differentiable trajectory `(φ(s), k(s))` with positive couplings and `0 < I_φ`,
     exact instantaneous rate identities:
     (a) `d/dt freeCapital = d/dt phaseSpectralFreeCap - T_spec · d/dt S₂(ρ_gram)`,
     (b) `d/dt log C_p = (d/dt phaseSpectralFreeCap + dM/dt + (p · I_φ - T_spec) · d/dt S₂) / I_φ`,
     (c) **Sufficient Joint-Rise Law:** when `0 < I_φ`, `T_spec = p · I_φ`, `0 ≤ dM/dt`, and
         `0 ≤ d/dt phaseSpectralFreeCap`, BOTH `phaseSpectralFreeCap` AND `spectralCoherenceCapital p`
         have nonnegative derivative simultaneously.
2. **Divergence Witness A (instantaneous `t = 0` tangent witness lifting
   `docs/CoherenceAscent.lean`):** explicit positive curve `k(s) = exp(a s)` at `φ ≡ 0` on `edge2`
   (`r = 1, η = 1`; where `S₂ = 0`, so `phaseSpectralFreeCap = freeCapital` identically) satisfying
   the coupled `S¹` + living `Spine.clr` tangent equations at `t = 0` (no claim that `exp(a s)`
   solves the nonlinear ODE away from `t = 0`), giving `0 < deriv phaseSpectralFreeCap 0`,
   `0 < deriv freeCapital 0`, AND `deriv C_p 0 < 0` for EVERY `T_spec, p : ℝ`.
3. **Divergence Witness B (instantaneous `t = 0` coupled living ODE divergence with strictly
   growing living bond `k̇(0) > 0`):** On `edge2` with `r_w = 4 / R₀(1) > 0`, `η = 1`, `T_spec = 2`,
   `φ₀ = (-π/8, π/8)`, `k₀ = 1`, proves BOTH:
   - universally for EVERY differentiable `(φ, k)` matching `(φ₀, 1)` and the coupled `S¹` phase
     (`Spine.phaseDrift + specPhaseRepulsion`) and living `Spine.clr` bond ODE at `t = 0` that
     `0 < deriv k 0` (genuinely moving living bond!), `0 < deriv phaseSpectralFreeCap 0`,
     `0 < deriv S₂(ρ_gram) 0`, AND `deriv freeCapital 0 < 0`;
   - an explicit smooth positive `t = 0` tangent witness `(φ(s) = φ₀ + s·v, k(s) = exp(b·s))`
     realizing all hypotheses at `t = 0` (no claim that this explicit curve solves the nonlinear
     ODE away from `t = 0`). -/
theorem spectral_free_honest_tradeoff_and_divergence_theorem :
    ((∀ {n m : ℕ} (g : BondGraph n m) (r p : ℝ) (φ ψ : Fin n → ℝ) (k l : Fin m → ℝ),
        spectralCoherenceCapital p (bondWeightMat g k) (circleZ φ) ≤
          spectralCoherenceCapital p (bondWeightMat g l) (circleZ ψ) ↔
        (JointCoherenceAscent.freeCapital g r φ k + clrMaintenance r k) *
          ((participationRatio (gramMatrix (circleZ φ))) ^ p -
            (participationRatio (gramMatrix (circleZ ψ))) ^ p) ≤
        ((JointCoherenceAscent.freeCapital g r ψ l - JointCoherenceAscent.freeCapital g r φ k) +
          (clrMaintenance r l - clrMaintenance r k)) *
            (participationRatio (gramMatrix (circleZ ψ))) ^ p) ∧
     (∀ {n m : ℕ}, 0 < n → ∀ (g : BondGraph n m) (r T_spec p t : ℝ)
        (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ) (dF dS dM : ℝ),
        (∀ e, 0 < k t e) →
        0 < alignmentObservable (bondWeightMat g (k t)) (circleZ (φ t)) →
        HasDerivAt (fun s => phaseSpectralFreeCap g r T_spec (φ s) (k s)) dF t →
        HasDerivAt (fun s => renyi2Entropy (gramDensity (circleZ (φ s)))) dS t →
        HasDerivAt (fun s => clrMaintenance r (k s)) dM t →
        HasDerivAt (fun s => JointCoherenceAscent.freeCapital g r (φ s) (k s))
          (dF - T_spec * dS) t ∧
        HasDerivAt (fun s => Real.log (spectralCoherenceCapital p (bondWeightMat g (k s)) (circleZ (φ s))))
          ((dF + dM + (p * alignmentObservable (bondWeightMat g (k t)) (circleZ (φ t)) - T_spec) * dS) /
            alignmentObservable (bondWeightMat g (k t)) (circleZ (φ t))) t ∧
        (T_spec = p * alignmentObservable (bondWeightMat g (k t)) (circleZ (φ t)) →
          0 ≤ dF → 0 ≤ dM →
          0 ≤ deriv (fun s => phaseSpectralFreeCap g r T_spec (φ s) (k s)) t ∧
          0 ≤ deriv (fun s => spectralCoherenceCapital p (bondWeightMat g (k s)) (circleZ (φ s))) t))) ∧
    (∀ (T_spec p : ℝ),
      ∃ k : ℝ → NNReal, k 0 = 1 ∧
        (∀ i : Fin 2, HasDerivAt (fun _ : ℝ => (0 : ℝ))
          (Spine.phaseDrift (bondCoupling edge2 (fun _ => k 0)) (Spine.unitState (0 : Fin 2 → ℝ)) i +
            specPhaseRepulsion T_spec (0 : Fin 2 → ℝ) i) 0) ∧
        HasDerivAt (fun s => (k s : ℝ)) (Spine.clr 1 (1 : ℝ)⁻¹ (bondDiff edge2 0 0) (k 0)) 0 ∧
        0 < deriv (fun s => phaseSpectralFreeCap edge2 1 T_spec 0 (fun _ => (k s : ℝ))) 0 ∧
        0 < deriv (fun s => JointCoherenceAscent.freeCapital edge2 1 0 (fun _ => (k s : ℝ))) 0 ∧
        deriv (fun s => spectralCoherenceCapital p (bondWeightMat edge2 (fun _ => (k s : ℝ)))
          (circleZ (0 : Fin 2 → ℝ))) 0 < 0) ∧
    (let r_w : ℝ := 4 / R0 1
     let φ0 : Fin 2 → ℝ := ![-Real.pi / 8, Real.pi / 8]
     0 < r_w ∧
     (∀ (φ : ℝ → Fin 2 → ℝ) (k : ℝ → Fin 1 → NNReal),
       φ 0 = φ0 →
       k 0 = (fun _ => (1 : NNReal)) →
       (∀ i : Fin 2, HasDerivAt (fun s => φ s i)
         (Spine.phaseDrift (bondCoupling edge2 (k 0)) (Spine.unitState (φ 0)) i +
           specPhaseRepulsion 2 (φ 0) i) 0) →
       (∀ e : Fin 1, HasDerivAt (fun s => (k s e : ℝ))
         (Spine.clr 1 r_w⁻¹ (bondDiff edge2 (φ 0) e) (k 0 e)) 0) →
       0 < deriv (fun s => (k s 0 : ℝ)) 0 ∧
       0 < deriv (fun s => phaseSpectralFreeCap edge2 r_w 2 (φ s) (fun e => (k s e : ℝ))) 0 ∧
       0 < deriv (fun s => renyi2Entropy (gramDensity (circleZ (φ s)))) 0 ∧
       deriv (fun s => JointCoherenceAscent.freeCapital edge2 r_w (φ s) (fun e => (k s e : ℝ))) 0 < 0) ∧
     (∃ (φ : ℝ → Fin 2 → ℝ) (k : ℝ → Fin 1 → NNReal),
       φ 0 = φ0 ∧
       k 0 = (fun _ => (1 : NNReal)) ∧
       (∀ i : Fin 2, HasDerivAt (fun s => φ s i)
         (Spine.phaseDrift (bondCoupling edge2 (k 0)) (Spine.unitState (φ 0)) i +
           specPhaseRepulsion 2 (φ 0) i) 0) ∧
       (∀ e : Fin 1, HasDerivAt (fun s => (k s e : ℝ))
         (Spine.clr 1 r_w⁻¹ (bondDiff edge2 (φ 0) e) (k 0 e)) 0))) := by
  refine ⟨⟨?_, ?_⟩, ?_, ?_⟩
  · -- Conjunct 1a: exact finite-difference transfer_iff
    intro n m g r p φ ψ k l
    have hal : ∀ (θ : Fin n → ℝ) (w : Fin m → ℝ),
        spectralCoherenceCapital p (bondWeightMat g w) (circleZ θ) =
          (JointCoherenceAscent.freeCapital g r θ w + clrMaintenance r w) *
            (participationRatio (gramMatrix (circleZ θ))) ^ p := by
      intro θ w
      unfold spectralCoherenceCapital capital JointCoherenceAscent.freeCapital clrMaintenance bondDiff
      rw [alignment_bondWeightMat]
      have : ∑ e : Fin m, w e * dotProduct (circleZ θ (g.src e)) (circleZ θ (g.dst e)) =
          ∑ e : Fin m, w e * Real.cos (θ (g.src e) - θ (g.dst e)) :=
        Finset.sum_congr rfl fun e _ => by rw [← dot_eq_dotProduct, circleZ_dot]
      rw [this]; ring
    rw [hal φ k, hal ψ l]
    constructor <;> intro h <;> linarith only [h]
  · -- Conjunct 1b: instantaneous rate identities + sufficient joint-rise law
    intro n m hn g r T_spec p t φ k dF dS dM _ hIpos hdF hdS hdM
    have hfree_eq : (fun s => JointCoherenceAscent.freeCapital g r (φ s) (k s)) =
        fun s => phaseSpectralFreeCap g r T_spec (φ s) (k s) -
          T_spec * renyi2Entropy (gramDensity (circleZ (φ s))) := by
      funext s
      unfold phaseSpectralFreeCap
      rw [(gramDensity_props hn (circleZ (φ s)) (circleZ_unit (φ s))).2.2.2.2.2.2.2.2.2.1]
      ring
    have hdfree : HasDerivAt (fun s => JointCoherenceAscent.freeCapital g r (φ s) (k s))
        (dF - T_spec * dS) t := by
      rw [hfree_eq]; exact hdF.sub (hdS.const_mul T_spec)
    have hI_eq : (fun s => alignmentObservable (bondWeightMat g (k s)) (circleZ (φ s))) =
        fun s => JointCoherenceAscent.freeCapital g r (φ s) (k s) + clrMaintenance r (k s) := by
      funext s
      rw [alignment_bondWeightMat]
      unfold JointCoherenceAscent.freeCapital clrMaintenance bondDiff
      have : ∑ e : Fin m, k s e * dotProduct (circleZ (φ s) (g.src e)) (circleZ (φ s) (g.dst e)) =
          ∑ e : Fin m, k s e * Real.cos (φ s (g.src e) - φ s (g.dst e)) :=
        Finset.sum_congr rfl fun e _ => by rw [← dot_eq_dotProduct, circleZ_dot]
      rw [this]; ring
    have hdI : HasDerivAt (fun s => alignmentObservable (bondWeightMat g (k s)) (circleZ (φ s)))
        (dF - T_spec * dS + dM) t := by
      rw [hI_eq]; exact hdfree.add hdM
    have hI_ev : ∀ᶠ s in nhds t, 0 < alignmentObservable (bondWeightMat g (k s)) (circleZ (φ s)) :=
      hdI.continuousAt.eventually (isOpen_Ioi.mem_nhds hIpos)
    have hlogC_ev :
        (fun s => Real.log (spectralCoherenceCapital p (bondWeightMat g (k s)) (circleZ (φ s)))) =ᶠ[nhds t]
        fun s => Real.log (alignmentObservable (bondWeightMat g (k s)) (circleZ (φ s))) +
          p * renyi2Entropy (gramDensity (circleZ (φ s))) := by
      filter_upwards [hI_ev] with s hs
      have hB := unit_sphere_participationRatio_bounds hn (circleZ (φ s)) (circleZ_unit (φ s))
      have hPR_pos : 0 < participationRatio (gramMatrix (circleZ (φ s))) :=
        lt_of_lt_of_le zero_lt_one hB.2.2.2.2.2.1
      unfold spectralCoherenceCapital capital
      rw [Real.log_mul hs.ne' (Real.rpow_pos_of_pos hPR_pos p).ne', Real.log_rpow hPR_pos,
        (gramDensity_props hn (circleZ (φ s)) (circleZ_unit (φ s))).2.2.2.2.2.2.2.2.2.1]
    have hdlogC : HasDerivAt
        (fun s => Real.log (spectralCoherenceCapital p (bondWeightMat g (k s)) (circleZ (φ s))))
        ((dF + dM + (p * alignmentObservable (bondWeightMat g (k t)) (circleZ (φ t)) - T_spec) * dS) /
          alignmentObservable (bondWeightMat g (k t)) (circleZ (φ t))) t := by
      have h1 := (hdI.log hIpos.ne').add (hdS.const_mul p)
      refine (h1.congr_of_eventuallyEq hlogC_ev).congr_deriv ?_
      field_simp [hIpos.ne']; ring
    refine ⟨hdfree, hdlogC, ?_⟩
    intro hTmatch hdFnn hdMnn
    refine ⟨by rw [hdF.deriv]; exact hdFnn, ?_⟩
    have hCpos : 0 < spectralCoherenceCapital p (bondWeightMat g (k t)) (circleZ (φ t)) := by
      have hB := unit_sphere_participationRatio_bounds hn (circleZ (φ t)) (circleZ_unit (φ t))
      unfold spectralCoherenceCapital capital
      exact mul_pos hIpos (Real.rpow_pos_of_pos (lt_of_lt_of_le zero_lt_one hB.2.2.2.2.2.1) p)
    have hC_ev : (fun s => spectralCoherenceCapital p (bondWeightMat g (k s)) (circleZ (φ s))) =ᶠ[nhds t]
        fun s => Real.exp (Real.log (spectralCoherenceCapital p (bondWeightMat g (k s)) (circleZ (φ s)))) := by
      filter_upwards [hI_ev] with s hs
      have hB := unit_sphere_participationRatio_bounds hn (circleZ (φ s)) (circleZ_unit (φ s))
      have hCp : 0 < spectralCoherenceCapital p (bondWeightMat g (k s)) (circleZ (φ s)) :=
        mul_pos hs (Real.rpow_pos_of_pos (lt_of_lt_of_le zero_lt_one hB.2.2.2.2.2.1) p)
      exact (Real.exp_log hCp).symm
    have hdC := (hdlogC.exp.congr_of_eventuallyEq hC_ev)
    rw [hdC.deriv, Real.exp_log hCpos, hTmatch, sub_self, zero_mul, add_zero]
    exact mul_nonneg hCpos.le (div_nonneg (add_nonneg hdFnn hdMnn) hIpos.le)
  · -- Conjunct 2: Divergence Witness A (lifting docs/CoherenceAscent.lean)
    intro T_spec p
    let a : ℝ := clrDrift 1 1 1 1
    let k : ℝ → NNReal := fun s => ⟨Real.exp (a * s), (Real.exp_pos _).le⟩
    have hk0 : k 0 = 1 := by
      apply NNReal.eq; change Real.exp (a * 0) = 1; rw [mul_zero, Real.exp_zero]
    have hkd : HasDerivAt (fun s => (k s : ℝ))
        (Spine.clr 1 (1 : ℝ)⁻¹ (bondDiff edge2 0 0) (k 0)) 0 := by
      rw [hk0, NNReal.coe_one, clr_eq_clrDrift, one_div, inv_inv,
        show bondDiff edge2 0 0 = 0 by simp [bondDiff], Real.cos_zero]
      change HasDerivAt (fun s => Real.exp (a * s)) a 0
      simpa using ((hasDerivAt_id' (0 : ℝ)).const_mul a).exp
    have hPR1 : participationRatio (gramMatrix (circleZ (0 : Fin 2 → ℝ))) = 1 :=
      (unit_sphere_participationRatio_bounds (by decide : 0 < 2) (circleZ (0 : Fin 2 → ℝ))
        (circleZ_unit _)).2.2.2.2.2.2.2.2.1.mpr (fun _ _ => Or.inl rfl)
    have hphase0 : ∀ i : Fin 2,
        Spine.phaseDrift (bondCoupling edge2 (fun _ => k 0)) (Spine.unitState (0 : Fin 2 → ℝ)) i +
          specPhaseRepulsion T_spec (0 : Fin 2 → ℝ) i = 0 := by
      intro i
      have h1 : Spine.phaseDrift (bondCoupling edge2 (fun _ => k 0)) (Spine.unitState (0 : Fin 2 → ℝ)) i = 0 := by
        rw [phaseDrift_unit_eq_neg_phaseGrad]; simp [phaseGrad, bondDiff]
      have h2 : specPhaseRepulsion T_spec (0 : Fin 2 → ℝ) i = 0 := by
        unfold specPhaseRepulsion spectralRepulsionField nematicCov circleZ circleTan
        simp only [Pi.zero_apply, Real.cos_zero, Real.sin_zero, neg_zero, dotProduct, Matrix.mulVec,
          Pi.smul_apply, smul_eq_mul, Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one]
        ring
      rw [h1, h2, add_zero]
    have hR0 := R0_pos_lt_self 1 one_pos
    have ha_neg : a < 0 := by dsimp only [a]; unfold clrDrift; linarith [hR0.1, hR0.2]
    have hgap_ne : clrCostSlope 1 1 - 1 ≠ 0 := by
      intro heq
      have h0 : a = 0 := by
        dsimp only [a]
        rw [clrDrift_eq_mobility_form 1 1 1 1 one_pos one_ne_zero, heq, mul_zero]
      linarith
    have hasc := coupled_living_spectral_free_coherence_ascent.1 (by decide : 0 < 2)
      edge2 1 1 T_spec (fun _ => 0) (fun s _ => k s) 0 zero_le_one one_pos
      (fun _ => by rw [hk0]; exact zero_lt_one)
      (fun i => by rw [hphase0 i]; exact hasDerivAt_const 0 0)
      (fun e => by fin_cases e; exact hkd)
    have hsf_pos : 0 < deriv (fun s => phaseSpectralFreeCap edge2 1 T_spec 0 (fun _ => (k s : ℝ))) 0 := by
      rw [hasc.1.deriv]
      have h1 : 0 ≤ ∑ i : Fin 2,
          (Spine.phaseDrift (bondCoupling edge2 (fun _ => k 0)) (Spine.unitState (0 : Fin 2 → ℝ)) i +
            specPhaseRepulsion T_spec (0 : Fin 2 → ℝ) i) ^ 2 :=
        Finset.sum_nonneg fun _ _ => sq_nonneg _
      have h2 : 0 < ∑ e : Fin 1, clrMobility 1 (k 0 : ℝ) *
          (clrCostSlope 1 (k 0 : ℝ) - Real.cos (bondDiff edge2 0 e)) ^ 2 := by
        simp only [Fin.sum_univ_one, hk0, NNReal.coe_one, bondDiff, Pi.zero_apply, sub_self,
          Real.cos_zero, clrMobility, one_mul]
        exact mul_pos hR0.1 (sq_pos_of_ne_zero hgap_ne)
      linarith
    have hfree_eq : (fun s => phaseSpectralFreeCap edge2 1 T_spec 0 (fun _ => (k s : ℝ))) =
        fun s => JointCoherenceAscent.freeCapital edge2 1 0 (fun _ => (k s : ℝ)) := by
      funext s; unfold phaseSpectralFreeCap; rw [hPR1, Real.log_one, mul_zero, add_zero]
    have hfree_pos : 0 < deriv (fun s => JointCoherenceAscent.freeCapital edge2 1 0 (fun _ => (k s : ℝ))) 0 := by
      rwa [← hfree_eq]
    have hspec_eq : (fun s => spectralCoherenceCapital p (bondWeightMat edge2 (fun _ => (k s : ℝ)))
        (circleZ (0 : Fin 2 → ℝ))) = fun s => (k s : ℝ) := by
      funext s
      unfold spectralCoherenceCapital capital
      rw [alignment_bondWeightMat, hPR1, Real.one_rpow, mul_one]
      simp [circleZ, dotProduct, Fin.sum_univ_two]
    have hspec_neg : deriv (fun s => spectralCoherenceCapital p
        (bondWeightMat edge2 (fun _ => (k s : ℝ))) (circleZ (0 : Fin 2 → ℝ))) 0 < 0 := by
      rw [hspec_eq]
      have hd0 : HasDerivAt (fun s => (k s : ℝ)) a 0 := by
        change HasDerivAt (fun s => Real.exp (a * s)) a 0
        simpa using ((hasDerivAt_id' (0 : ℝ)).const_mul a).exp
      rw [hd0.deriv]; exact ha_neg
    exact ⟨k, hk0, fun i => by rw [hphase0 i]; exact hasDerivAt_const 0 0, hkd,
      hsf_pos, hfree_pos, hspec_neg⟩
  · exact witness_B_living_divergence

end Pillar4

/-! ## Section 6 — Registered Rung-0 `NodeMeta` Entries (7 Nodes: 2 `.mathematics`, 5 `.rooted`) -/

def node_gram_density_renyi2_hankel_bridge_and_od_equivariance : NodeMeta :=
  { decl := ``gram_density_renyi2_hankel_bridge_and_od_equivariance,
    rung := 0, kind := .proven, root := .mathematics,
    title := "GRAM DENSITY RÉNYI-2 ENTROPY, HANKEL BRIDGE, NEMATIC LOHE FORCE & O(D) EQUIVARIANCE: proves ρ_gram = (1/n)G(z) and nematicCov are PSD unit-trace matrices sharing purity PR⁻¹ and Rényi-2 entropy S₂ = log PR ∈ [0, min(log n, log D)], matches HankelRealizationEntanglement rhoPast/rhoFut at uniform prior, proves sitewise ambient HasDerivAt of T_spec log PR with radial tangent cancellation matching -2·tangProj(nematicAmbientGrad (symBondWeightMat g k) ...) and selfTuningGamma at T_spec = p·I_φ, and proves full O(D) equivariance with det = -1 reflection witness",
    paper := "docs/CoherenceAscent.lean; CoherenceCapitalPlatonicLohe.lean; HankelRealizationEntanglement.lean; SpectralFreeCoherenceCapital.lean" }

def node_spectral_free_capital_limits_spine_rooting_and_thermal_separation : NodeMeta :=
  { decl := ``spectral_free_capital_limits_spine_rooting_and_thermal_separation,
    rung := 0, kind := .proven, root := .rooted,
    title := "THREE-TERM SPECTRAL-FREE CAPITAL LIMITS, SPINE/SU(2)/MOTHER ROOTING & SHANNON-VS-RÉNYI-2 THERMAL SEPARATION: proves exact T_spec = 0 reductions of the capital to JointCoherenceAscent.freeCapital, -Spine.energy - ∑ clrCost, and s2NetworkFreeCap (SpineSU2.su2Energy), plus the alignment-term embedding alignmentObservable = -MotherPrimitive.motherEnergy, exact algebraic/log bridges to spectralCoherenceCapital, ThermalJointCoherenceAscent.thermalCapital average decomposition, and two-way strict separation between Shannon configuration entropy S_Sh[q] and spatial Gram Rényi-2 entropy S₂(ρ_gram)",
    paper := "docs/CoherenceAscent.lean; ThermalJointCoherenceAscent.lean; SpineCoherenceAscent.lean; SpectralFreeCoherenceCapital.lean" }

def node_coupled_living_spectral_free_coherence_ascent : NodeMeta :=
  { decl := ``coupled_living_spectral_free_coherence_ascent,
    rung := 0, kind := .proven, root := .rooted,
    title := "COUPLED LIVING-LATTICE SPECTRAL-FREE COHERENCE ASCENT: proves genuine HasDerivAt monotone ascent of phaseSpectralFreeCap under coupled S¹ phase flow (Spine.phaseDrift + specPhaseRepulsion) and living Spine.clr bonds (0 ≤ η, 0 < r, k > 0; rate ∑ φ̇_i² + ∑ η R₀(U'-c)² ≥ 0), and of s2SpectralFreeCap under coupled 3D gyrotropic Living LLG and vecProfileClr (r0Profile / gwwProfile; 0 < r, 0 ≤ α, 0 ≤ η_e, k > 0) with exact zero gyrotropic precession cost",
    paper := "JointCoherenceAscent.lean; LivingLLGGyrotropicCoherence.lean; SpectralFreeCoherenceCapital.lean" }

def node_spectral_free_bath_generic_lift_and_driven_work_balance : NodeMeta :=
  { decl := ``spectral_free_bath_generic_lift_and_driven_work_balance,
    rung := 0, kind := .proven, root := .rooted,
    title := "SPECTRAL-FREE BATH-AUGMENTED GENERIC LIFTS & DRIVEN EXTERNAL-WORK BALANCE: instantiates MaxwellMetriplecticCore (bathL, bathM) under 0 < r, 0 < T_spec, 0 ≤ α, 0 ≤ η_e, k > 0 in both the split-entropy dissipative lift (L = 0, H_sys = -s2NetworkFreeCap, S_int = S₂(ρ_gram), u̇_B = +dF_net/dt) and gyrotropic precessing lift (L = llgClrSysL, H_eff = -s2SpectralFreeCap, S_int = 0), plus driven external-work balance and smooth-interval compensated monotonicity MonotoneOn (s2SpectralFreeCap - W) for arbitrary T_spec : ℝ with 0 < r, 0 ≤ α, 0 ≤ η_e, and positive bonds ∀ τ ∈ Set.Icc a b, ∀ e, 0 < k τ e",
    paper := "MaxwellMetriplecticCore.lean; LivingLLGGyrotropicCoherence.lean; SpectralFreeCoherenceCapital.lean" }

def node_gyrotropic_spectral_entropy_degeneracy_obstruction : NodeMeta :=
  { decl := ``gyrotropic_spectral_entropy_degeneracy_obstruction,
    rung := 0, kind := .proven, root := .mathematics,
    title := "GYROTROPIC S₂-DEGENERACY OBSTRUCTION: explicit unit-sphere witness x_obs = (![1,0,0], ![3/5,4/5,0]) proving llgClrSysL *ᵥ ∇S₂ ≠ 0, bathL(llgClrSysL) *ᵥ bathGradS(∇S₂, T_spec) ≠ 0 for all T_spec > 0, and exact nonzero split-vs-effective precessing velocity defect T_spec • (llgClrSysL *ᵥ ∇S₂) ≠ 0 for all T_spec ≠ 0",
    paper := "MaxwellMetriplecticCore.lean; LivingLLGGyrotropicCoherence.lean; SpectralFreeCoherenceCapital.lean" }

def node_non_collapsing_living_coexistence_theorem : NodeMeta :=
  { decl := ``non_collapsing_living_coexistence_theorem,
    rung := 0, kind := .proven, root := .rooted,
    title := "NON-COLLAPSING LIVING COEXISTENCE THEOREM: proves T_spec = 0, h = 0 global uniform-consensus optimality of s2SpectralFreeCap at the unique positive slope-one bond k_cons* (r > 4, PR = 1, S₂ = 0), and on the connected living 4-ring C₄ at h = 0 proves for all r > 12 and all T_spec > 2 k_cons* that uniform consensus is not a local maximum along the S² cone (improving openings sufficiently close to consensus) while maximizing over the symmetric uniform-bond cone yields a full-3D stationary point (x*, k*) with all 4 Spine.clr bonds strictly positive and zero-drift, all 4 3D spatial tangent forces zero, 1 < PR < 3, 0 < S₂ < log 3, strictly beating every uniform consensus state for all positive bond vectors (no dynamical stability or global optimality claimed)",
    paper := "BesselTuran.lean; LivingLLGGyrotropicCoherence.lean; SpectralFreeCoherenceCapital.lean" }

def node_spectral_free_honest_tradeoff_and_divergence_theorem : NodeMeta :=
  { decl := ``spectral_free_honest_tradeoff_and_divergence_theorem,
    rung := 0, kind := .proven, root := .rooted,
    title := "SPECTRAL-FREE HONEST TRADE-OFF & DIVERGENCE THEOREM: proves exact finite-difference transfer_iff, exact instantaneous rate relations linking phaseSpectralFreeCap, freeCapital, and spectralCoherenceCapital with the sufficient joint-rise condition (0 < I_φ, T_spec = p·I_φ, 0 ≤ dF_{spec-free}/dt, 0 ≤ dM/dt), lifts docs/CoherenceAscent.lean's instantaneous t = 0 opposite-rates witness (F_{spec-free} = freeCapital ascends while C_p drops for all T_spec, p), and proves universal instantaneous t = 0 coupled living ODE divergence plus explicit tangent witness where living bond k, F_{spec-free}, and S₂ all strictly rise while bare freeCapital strictly drops",
    paper := "docs/CoherenceAscent.lean; JointCoherenceAscent.lean; SpectralFreeCoherenceCapital.lean" }

end
end Foundation.Rung0.SpectralFreeCoherenceCapital
