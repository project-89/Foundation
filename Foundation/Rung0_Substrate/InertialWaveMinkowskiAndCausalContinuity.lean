/-
Rung 0 (substrate) — INERTIAL KURAMOTO WAVE DYNAMICS, DISCRETE LATTICE DISPERSION &
SUBLUMINAL SPEED BOUND, FLAT MINKOWSKI METRIC / COLLINEAR LORENTZ BOOST SUBGROUP, &
CONDITIONAL GRAPH CONTINUITY TELESCOPING / DISCRETE CAUSAL CONE (Module 28 / Physics Bridge A+B).

Formalizes four self-contained Rung-0 analytical building blocks motivated by the inertial wave
extension (`LT-35`), Minkowski wave-speed / Lorentz symmetry (`LT-39`), and conditional
local-to-global Coherence Capital continuity (`∂_μ J_C^μ ≥ 0 → I ≥ 0`), referencing
`Foundation.Rung0.kuramotoEnergy`, `Foundation.Rung0.capital`, `UniversalCoherence`,
`MotherSpine`, `SpineSU2`, and Module 25 (`GaugeCoherenceCapitalAndMetriplecticDynamics`).

WHAT IS PROVEN (4 registered Rung-0 headline theorems with `NodeMeta` declarations; 0 `sorry`,
standard Lean axioms `[propext, Classical.choice, Quot.sound]` only):

1. **Inertial Kuramoto Energy Balance, Conservative Wave Boundary & Quadratic Energy Proximity
   (`inertial_kuramoto_energy_balance_and_linear_wave_limit`, `root := .unrooted` — shares the
   potential term `Foundation.Rung0.kuramotoEnergy`, which matches `Spine.energy` on `NNReal`
   `Kr K` at unit amplitude via `Spine.energy_unit_eq_kuramoto`, while signed real `K` and the
   second-order inertial `LT-35` dynamics are unrooted extensions):**
   - **(1a) Exact Pointwise Damped Inertial Energy Balance (`LT-35`):** Defines
     `inertialKuramotoEnergy I K θ ω := (1 / 2) * ∑ i, I i * (ω i) ^ 2 + (1 / 2) * kuramotoEnergy K θ`.
     At any point `t` where `(θ, ω)` satisfies the first-order derivative relations
     `θ̇_i(t) = ω_i(t)`, `I_i ω̇_i(t) = -γ_i ω_i(t) + ∑_j K_{ij} sin(θ_j(t) - θ_i(t))` with
     symmetric `K_{ij} = K_{ji}`, proves exact pointwise `HasDerivAt`:
     `d/dt (inertialKuramotoEnergy) = -∑_i γ_i (ω_i t)^2`; under `∀ i, 0 ≤ γ_i`, proves `≤ 0` and
     vanishing iff `∀ i, γ_i = 0 ∨ ω_i t = 0`; and proves pointwise `HasDerivAt ... 0 t` when `γ ≡ 0`.
   - **(1b) Global Lower Bound & Kinetic Ceiling:** Whenever `∀ i, 0 ≤ I_i`, proves
     `-(1 / 2) * ∑_{i,j} |K_{ij}| ≤ inertialKuramotoEnergy I K θ ω` and
     `(1 / 2) * ∑_i I_i (ω_i)^2 ≤ inertialKuramotoEnergy I K θ ω + (1 / 2) * ∑_{i,j} |K_{ij}|`.
   - **(1c) Quadratic Linear-Wave Energy & Exact O(Δθ⁴) Nonlinear Proximity:** For symmetric `K`,
     proves exact pointwise `d/dt (linearLatticeWaveEnergy I K θ ω) = -∑_i γ_i (ω_i t)^2`, global
     nonnegativity (`0 ≤ I_i`, `0 ≤ K_{ij}`), and exact universal proximity bound for all `K_{ij} ≥ 0`:
     `0 ≤ (1/4) ∑ K_{ij} (θ_j - θ_i)^2 - (1/2) (kuramotoEnergy K θ - kuramotoEnergy K 0) ≤ (1/48) ∑ K_{ij} (θ_j - θ_i)^4`.
   - **(1d) Concrete Non-Vacuity Witnesses (`n = 2`):**
     (i) All-time (`∀ t`) undamped harmonic wave `θ(t) = (cos(√2 t), -cos(√2 t))` conserving
     `linearLatticeWaveEnergy = 2`;
     (ii) Instantaneous `t = 0` first-order tangent-line witness (`γ = 1`,
     `θ(s) = (π/4 + s, -π/4 - s)`, `ω(s) = (1 - 2s, -(1 - 2s))`) exercising nonzero nonlinear
     coupling torque `sin(∓π/2) = ∓1` and attaining strict negative energy derivative `-2 < 0`.

2. **Discrete Lattice Wave Eigenmode (1D), Posited `d`-Dim Phase-Velocity Subluminal Bound, 1D
   Group Velocity, & Exact Two-Sided O(h²) Dispersion Correction
   (`discrete_lattice_dispersion_subluminal_speed_and_O_h2_correction`, `root := .mathematics`):**
   - **(2a) Exact 1D Discrete-Space Wave-Equation Eigenmode Iff Linked to `latticeOmegaSq` at `d = 1`
     (`LT-35`/`LT-39`):** For any `c, h, k, ω : ℝ` with `h ≠ 0`, `u(x, t) = cos(k x - ω t)` has
     `u_t(x, t) = ω sin(k x - ω t)` for all `(x, t)`, and satisfies the exact 1D discrete-space
     second-order wave equation
     `∂_t u_t(x, t) = (c^2 / h^2) (u(x + h, t) + u(x - h, t) - 2 u(x, t))` for all `(x, t)`
     **iff** `ω^2 = (4 c^2 / h^2) sin^2(k h / 2)`, equivalently **iff**
     `ω^2 = latticeOmegaSq c h (fun _ : Fin 1 => k)`.
   - **(2b) Phase-Velocity Subluminal Dispersion Bound (all `d : ℕ`, `c > 0`, `h > 0`, `k : Fin d → ℝ`):**
     For the posited separable cubic-lattice dispersion `latticeOmegaSq c h k`, proves
     `0 ≤ latticeOmegaSq c h k ≤ c^2 * ∑ μ, (k μ)^2` and `latticeOmega c h k ≤ c * √(∑ μ, (k μ)^2)`,
     with strict phase-velocity inequality `latticeOmegaSq c h k < c^2 * ∑ μ, (k μ)^2` whenever
     `∃ μ, k μ ≠ 0`.
   - **(2c) Exact 1D Branch Identification, 1D Group Velocity & Brillouin-Zone Freeze (`LT-39` Thm 5.1):**
     For the smooth signed 1D dispersion branch `latticeOmega1D c h k = (2 c / h) sin(k h / 2)`,
     proves `(latticeOmega1D c h k)^2 = latticeOmegaSq c h (fun _ : Fin 1 => k)`,
     `|latticeOmega1D c h k| = latticeOmega c h (fun _ : Fin 1 => k)`,
     `HasDerivAt (latticeOmega1D c h) (c * cos (k * h / 2)) k`, `|c * cos (k * h / 2)| ≤ c`,
     long-wavelength continuum limit `v_g(0) = c`, and Brillouin-zone boundary freeze `v_g(π / h) = 0`.
   - **(2d) Exact Global Two-Sided O(h²) Lattice Dispersion Law (`LT-39` §2.4 & Thm 9.1):** Proves
     for ALL `d : ℕ`, `c > 0`, `h > 0`, `k : Fin d → ℝ`:
     `c^2 ∑ k_μ^2 - (c^2 h^2 / 12) ∑ k_μ^4 ≤ latticeOmegaSq c h k ≤ c^2 ∑ k_μ^2 - (c^2 h^2 / 12) ∑ k_μ^4 + (c^2 h^4 / 360) ∑ k_μ^6`,
     and `0 ≤ c^2 ∑ k_μ^2 - latticeOmegaSq c h k ≤ (c^2 h^2 / 12) ∑ k_μ^4`.
   - **(2e) Concrete Non-Vacuity Witness:** At `d = 1, c = 1, h = 1, k = π, ω = 2`, explicitly
     verifies `latticeOmegaSq = 4`, `latticeOmega = 2`, strict phase-velocity subluminality
     `4 < π²`, Brillouin-zone freeze `v_g(π) = 0`, and the exact discrete wave PDE for all `(x, t)`.

3. **Flat Minkowski Metric, Indefinite Signature vs. Euclidean Contrast, Collinear Lorentz
   Boost Subgroup, Algebraic d'Alembertian Invariance, & Positive Energy vs. Invariant Action
   (`minkowski_metric_signature_lorentz_boosts_and_dalembertian_invariance`, `root := .mathematics`):**
   - **(3a) Indefinite `(-, +, ..., +)` Signature, Exact Inverse `η η⁻¹ = 1`, Light-Cone Witness vs.
     Euclidean Contrast, & Proper-Time Factor Inequality (`LT-39` Thm 4.2):** On `Fin (d + 2)`
     (`c > 0`), defines `η(c) = diag(-c², 1, ..., 1)` and proves its diagonal `0` entry is `-c^2 < 0`,
     spatial diagonal entries are `+1 > 0`, and `η(c) * η⁻¹(c) = 1`; constructs a nonzero null vector
     `x_null ≠ 0` with `minkowskiInterval c x_null = 0`, contrasting sharply with the Euclidean
     positive-definite form `euclideanInterval c x = 0 ↔ x = 0`; proves the standalone proper-time
     dilation inequality `0 < t * √(1 - (v/c)^2) < t` for `0 < |v| < c, 0 < t`.
   - **(3b) Exact `(1 + d + 1)`-Dim 1-Parameter Collinear Lorentz Boost Subgroup (Axis `1`),
     Subluminal Speed Barrier, Group Law, Identity & Inverse, & Future-Light-Cone Doppler
     Preservation (`LT-39` Thms 3.1, 5.2):** For collinear boosts `Λ(c, v)` along spatial axis `1`
     (`|v| < c`, leaving transverse coordinates `i ≥ 2` invariant): `Λ(c, 0) = 1`,
     `Λ(c, v)ᵀ * η(c) * Λ(c, v) = η(c)`, `Λ(c, v) * η⁻¹(c) * Λ(c, v)ᵀ = η⁻¹(c)`,
     `minkowskiInterval c (Λ(c, v) *ᵥ x) = minkowskiInterval c x`, exact velocity-addition barrier
     `|v₁| < c → |v₂| < c → |(v₁ + v₂) / (1 + v₁ v₂ / c^2)| < c`, exact collinear group law
     `Λ(c, v₁) * Λ(c, v₂) = Λ(c, v₁₂)`, `Λ(c, -v) * Λ(c, v) = 1`, and exact positive Doppler
     preservation of future null rays `(t, ±c t)` with `t > 0 → t' > 0`.
   - **(3c) Algebraic Hessian Congruence & 1+1D Homogeneous d'Alembert Kernel Boost Invariance
     (`LT-39` Thm 3.1):**
     (i) Algebraic `(1 + d + 1)`-dim Hessian matrix-trace congruence: for EVERY matrix `H`,
     `tr(η⁻¹(c) * (Λ(c, v)ᵀ * H * Λ(c, v))) = tr(η⁻¹(c) * H)` under collinear axis-1 boosts;
     (ii) Explicit 1+1D homogeneous d'Alembert kernel traveling-wave invariance: for every
     twice-differentiable `f, g : ℝ → ℝ`, both `u(t, x) = f(x - c t) + g(x + c t)` and its
     Lorentz-boosted image `u'(t, x) = u(γ(t - v x / c²), γ(x - v t))` have exact second partials
     satisfying explicit `-(1/c²) u_tt + u_xx = 0` and `-(1/c²) u'_tt + u'_xx = 0`.
   - **(3d) Energy–Momentum Casimir & Positive Energy vs. Boost-Invariant Lagrangian (`LT-39` Thm 6.1):**
     Proves `(E')² - c² (p')² = E² - c² p²` under the forward `+v` boost; and for any `ρ_I > 0, ν > 0`
     with `c = √(ν / ρ_I)` and any covector `(u_t, u_x)` transforming under the pullback convention
     `(u_t', u_x') = Λ(c, v)ᵀ *ᵥ (u_t, u_x)` of `u ∘ Λ(c, v)`, proves the wave energy density
     `T00 = (ρ_I/2) u_t² + (ν/2) u_x² ≥ 0` is strictly positive-definite (`+` sign) while the wave
     Lagrangian `L = (ρ_I/2) u_t² - (ν/2) u_x²` (`-` sign) is identically invariant under every
     boost `|v| < c`.
   - **(3e) Concrete Non-Vacuity Witnesses:** Explicit 1+1D velocity composition `1/2 ⊕ 1/2 = 4/5 < 1`
     with `Λ(1, 1/2) * Λ(1, 1/2) = Λ(1, 4/5)`, PLUS explicit `ρ_I = ν = c = 1, v = 3/5, (u_t, u_x) = (2, 1)`
     witness showing positive frame-dependent energy density `T00 = 5/2 ≠ 25/16 = T00'` contrasted
     against identically boost-invariant Lagrangian `L = 3/2 = L'`.

4. **Conditional Graph Continuity Telescoping (If `∂_μ J_C^μ ≥ 0` At Every Site, Then Global
   Intelligence Flux `I ≥ 0`), Static 1-Site Spine Slice Bridge, & Independent Discrete Causal Cone
   (`local_causal_coherence_continuity_and_global_intelligence_flux`, `root := .unrooted` — names
   `Foundation.Rung0.capital`, `UniversalCoherence.CapitalLegalAt`, and in `(4b-iii)` verifies a
   static 1-site `Fin 1`, `lam = 0`, untwisted bridge to `MotherSpine.su2TwistedEnergy` /
   `SpineSU2.su2Energy`, while multi-site nonzero-flux densities remain unrooted to the Spine):**
   - **(4a) Conditional Graph Continuity & Antisymmetric Flux Telescoping (`.mathematics`):** For any
     finite site set `Fin N`, differentiable site densities `c : ℝ → Fin N → ℝ`, and arbitrary
     antisymmetric edge currents `J t x y = -J t y x` on the complete graph `Fin N`, proves
     `∑_x ∑_y J t x y = 0` and exact global Intelligence Flux
     `deriv (∑_x c · x) t = ∑_x localCoherenceProduction c J t x`. **Under the hypothesis** that
     every site satisfies `0 ≤ localCoherenceProduction c J t x`, proves global `I(t) = dC_tot/dt ≥ 0`
     and strict `0 < dC_tot/dt ↔ ∃ x, 0 < localCoherenceProduction c J t x`; under `≡ 0`, proves
     `dC_tot/dt = 0`; and under interval-wide nonnegativity on `[t₁, t₂]`, proves slice monotonicity
     `C_tot(t₁) ≤ C_tot(t₂)`.
   - **(4b) Direct Bridge to `Foundation.Rung0.capital`, `UniversalCoherence`, Module 25, &
     `MotherSpine` / `SpineSU2`:**
     (i) Multi-site factored capital `c(s, x) = capital (I_x s) (ρ_x s)` with antisymmetric flux `J`:
     proves pointwise `localCoherenceProduction c J t x = UniversalCoherence.capitalProduction + ∑_y J t x y`,
     global telescoping `dC_tot/dt = ∑_x localCoherenceProduction = ∑_x capitalProduction`, and
     `0 ≤ dC_tot/dt` under the hypothesis of EITHER sitewise `UniversalCoherence.CapitalLegalAt` OR
     sitewise `0 ≤ localCoherenceProduction c J t x`;
     (ii) 1-site (`Fin 1`), zero-flux (`J ≡ 0`) embedding of Module 25's joint Space ⊕ Gauge
     Jacobi–Noether boundary `(ż = A z, Ω̇ = [A, Ω])` giving `localCoherenceProduction = 0` and
     `dC_tot/dt = 0` on Module 25's explicit nondegenerate Gram locus (`0 < tr`, `0 < frobSq` on both
     `gramMatrix (z t)` and `gaugeGram (Ω t)`);
     (iii) Static 1-site (`Fin 1`), `lam = 0`, untwisted (`r ≡ 1`) unit-quaternion bridge from
     `unifiedCoherenceCapital p 0 (Kr K) (quatCoords ∘ q) Ω` through `normalizedSpatialCapital` directly
     to `(1 / N) * su2TwistedCoherenceCapital` and `(1 / N) * capital (-(1/2) * SpineSU2.su2Energy ...) (PR^p)`
     (included as a static consistency check; the node itself is honestly classified `root := .unrooted`).
   - **(4c) Independent Discrete Nearest-Neighbor Causal Cone (`.mathematics`, Domain of Dependence on `ℤ`):**
     For ANY local nearest-neighbor update rule `F : α → α → α → α` (independent of `(c, J)` in
     `(4a)`/`(4b)`), proves by induction on `n : ℕ` that if `u₀` and `v₀` agree on
     `{y : ℤ | |y - x₀| ≤ n}`, then `localEvo F n u₀ x₀ = localEvo F n v₀ x₀` (zero signal leakage
     outside the discrete causal cone `|x₀ - y₀| > n`).
   - **(4d) Concrete Non-Vacuity Witnesses (`.mathematics`):**
     (i) `N = 2` dissipative flux witness with nonzero antisymmetric edge current `J₀₁ = 1, J₁₀ = -1`
     and local productions `(1, 0) ≥ 0` yielding `I = 1 > 0`;
     (ii) `N = 2` conservative wave-exchange witness `c₀(t) = cos² t, c₁(t) = sin² t, J₀₁(t) = sin(2 t)`
     with `localCoherenceProduction ≡ 0` and `C_tot(t) = 1`;
     (iii) Sharp discrete causal-cone witness on `ℤ` (`F a b c = a + b + c`, impulse at `y₀ = 3`):
     exact agreement at `n = 2` (`localEvo F 2 u₀ 0 = localEvo F 2 v₀ 0`) vs. strict separation at
     `n = 3` (`0 ≠ 1`).

HARD BOUNDARY (do not round up):
- **No cross-theorem bridge & disjoint physical regimes (`γ > 0` vs. `γ = 0`):** The four theorems
  are self-contained Rung-0 analytical building blocks. No Lean theorem here derives Theorem 2's
  `(c, h)` from Theorem 1's `(I, K)`, derives Theorem 3's flat metric `η(c)` from Theorem 2's
  discrete dispersion law (`η(c)` is defined directly), or couples Theorem 4's `(c, J)` to Theorem
  3's Minkowski metric or `(4c)`'s `localEvo`. Moreover, strict energy dissipation / positive
  coherence-surrogate production in Theorem 1 requires `γ > 0`, whereas the conservative wave
  dispersion and Lorentz-boost structures in Theorems 2–3 live in the undamped `γ = 0` regime
  (viscous damping is not Lorentz boost-covariant).
- **Posited general-`d` dispersion, phase-velocity-only bound, & no signal-speed / Lieb–Robinson
  bound (Thm 2):** In Theorem 2, `latticeOmegaSq c h k` is posited as the separable-sum dispersion
  definition for general `d : ℕ`; the discrete wave-equation eigenmode iff `(2a)` is proven only in
  1D and linked to `latticeOmegaSq` at `d = 1` (and `(2c)` ties `latticeOmega1D` to `latticeOmegaSq`
  / `latticeOmega` at `d = 1`). The general-`d` inequality `ω²(k) ≤ c² ‖k‖₂²` in `(2b)` is a
  **phase-velocity** bound (`|ω(k)| / ‖k‖₂ ≤ c`), NOT a multi-dimensional group-velocity bound (group
  velocity `|v_g| ≤ c` is proven only for the 1D signed branch `latticeOmega1D`), and NO continuous-time
  signal-speed or Lieb–Robinson bound for coupled oscillator ODEs is proven anywhere in this module.
- **Pointwise `HasDerivAt`, static quadratic comparison, ODE existence, & Thm 1 rooting scope:**
  `(1a)` and `(1c)` prove exact pointwise derivative identities along assumed differentiable curves
  `(θ, ω)`; no Picard–Lindelöf / global ODE existence or uniqueness theorem is formalized here, and
  `(1c)`'s `O(Δθ⁴)` bound is a static energy-proximity inequality rather than a dynamical
  small-amplitude convergence limit. Witness `(1d-ii)` is a `t = 0` first-order tangent-line witness
  (firing nonzero `sin(∓π/2) = ∓1`), not a global nonlinear ODE solution. Setting `I_i = 0` in `(1a)`
  algebraically recovers the overdamped balance `0 = -γ_i ω_i + ∑_j K_{ij} sin(θ_j - θ_i)` with
  `dE/dt = -∑_i γ_i ω_i²`, without proving a singular-perturbation `I → 0⁺` convergence limit.
  Theorem 1 is honestly classified `root := .unrooted`: although its potential term
  `Foundation.Rung0.kuramotoEnergy` matches `Spine.energy` on the `NNReal` `Kr K` subfamily at unit
  amplitude (`Spine.energy_unit_eq_kuramoto`), the theorem quantifies over arbitrary symmetric real
  `K` and the second-order inertial kinetic term is an analytical extension (`LT-35`), not a Spine
  law (consistent with Module 29A's `.unrooted` classification).
- **Collinear boost subgroup, algebraic Hessian congruence, & covector conventions (Thm 3):**
  `(3a)`'s proper-time inequality `0 < t √(1 - (v/c)²) < t` is a standalone real inequality not tied
  to `minkowskiInterval`. `(3b)` formalizes the 1-parameter abelian subgroup of collinear boosts along
  spatial axis `1` (leaving `i ≥ 2` fixed); non-collinear boosts in `≥ 2+1D` do not close without
  Thomas–Wigner spatial rotations. `(3c-i)` is an algebraic matrix-trace congruence
  `tr(η⁻¹ Λᵀ H Λ) = tr(η⁻¹ H)`, NOT a multivariate `C²` Fréchet chain-rule proof that
  `Hess(u ∘ Λ) = Λᵀ Hess(u) Λ`; `(3c-ii)` verifies the 1+1D homogeneous d'Alembert kernel
  `u(t, x) = f(x - ct) + g(x + ct)` with second partials stated as `HasDerivAt` of the explicit
  first-derivative formulas (valid because those formulas hold for all `t, x`), from which the
  explicit `-(1/c²) u_tt + u_xx = 0` conjuncts follow algebraically. `(3d-ii)` acts on an abstract
  covector `(u_t, u_x)` transforming under the pullback convention `Λ(c, v)ᵀ *ᵥ (u_t, u_x)` of
  `u ∘ Λ(c, v)` rather than `fderiv` of a specific field (whereas `(3d-i)` uses the forward `+v`
  boost on `(E, p)`; both preserve their quadratic forms for all `|v| < c`).
- **Conditional local inequality, unconstrained graph flux `J`, `.unrooted` root, & independent
  causal cone (Thm 4):** In `(4a)` and `(4b-i)`, sitewise nonnegativity
  `0 ≤ localCoherenceProduction c J t x` (the discrete analog of `∂_μ J_C^μ ≥ 0`) is an **assumed
  hypothesis**, not a derived law; `J` is an arbitrary antisymmetric flux on the complete graph
  `Fin N × Fin N` with **no spatial locality or metric-cone constraint**; and `(4c)`'s discrete
  nearest-neighbor causal cone (`localEvo` on `ℤ`) is mathematically **independent of `(c, J)`**.
  `Foundation.Rung0.capital`, `UniversalCoherence.capitalProduction`, and
  `UniversalCoherence.CapitalLegalAt` are `.unrooted` algebraic definitions, and `(4a)`, `(4c)`,
  `(4d)` are pure `.mathematics`. `(4b-ii)` is a 1-site (`Fin 1`), zero-flux (`J ≡ 0`) embedding of
  Module 25 `(6e-ii)` requiring strict positivity of `tr` and `frobSq` on both Gram blocks.
  Although `(4b-iii)` verifies a static 1-site (`Fin 1`), `lam = 0`, untwisted (`r ≡ 1`)
  unit-quaternion bridge to `MotherSpine.su2TwistedEnergy` and `SpineSU2.su2Energy`, Theorem 4 is
  registered honestly as `root := .unrooted` (it names substrate objects including `Coupling`,
  `Foundation.Rung0.capital`, `MotherSpine.su2TwistedEnergy`, and `SpineSU2.su2Energy`, while no
  multi-site nonzero-flux density is rooted to the Spine). `(4c)` proves a sharp discrete-time light
  cone for synchronous nearest-neighbor cellular updates `localEvo` on `ℤ`, NOT a continuous-time
  coupled-ODE Lieb–Robinson bound (which has exponentially small tails outside the cone).
- **Out of scope here:** Continuum Sobolev PDE convergence (`‖φ^h - φ‖_{H^s} = O(h²)`, `LT-16`/`LT-35`
  Thm 5.1), curved-spacetime nonlinear General Relativity (`LT-38`), and 3D diamond Kibble–Zurek
  topological defect nucleation (future formalization / empirical frontier).
-/

import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Kuramoto
import Foundation.Rung0_Substrate.Capital
import Foundation.Rung0_Substrate.UniversalCoherenceProduction
import Foundation.Rung0_Substrate.GaugeCoherenceCapitalAndMetriplecticDynamics

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.InertialWaveMinkowski

open Foundation.Meta Foundation.Rung0 Matrix BigOperators
open Foundation.Rung0.Spine
open Foundation.Rung0.MotherSpine
open Foundation.Rung0.SpineSU2
open Foundation.Rung0.ZeroNNFrontier
open Foundation.Rung0.SpectralLoheNystrom
open Foundation.Rung0.CoherenceCapitalLohe
open Foundation.Rung0.GaugeCoherenceCapitalAndMetriplecticDynamics

noncomputable section

private lemma fin2_eq_zero_or_one (i : Fin 2) : i = 0 ∨ i = 1 := by
  match i with
  | ⟨0, _⟩ => exact Or.inl rfl
  | ⟨1, _⟩ => exact Or.inr rfl

/-! ## Section 0: Elementary Analytic Trig & Finset Helpers -/

section TrigHelpers

/-- Helper: if `f 0 = 0` and `f' ≥ 0` on `[0, ∞)`, then `0 ≤ f x` for all `0 ≤ x`. -/
private lemma nonneg_of_hasDerivAt_nonneg {f f' : ℝ → ℝ}
    (hf : ∀ t, HasDerivAt f (f' t) t) (h0 : f 0 = 0)
    (hpos : ∀ t, 0 ≤ t → 0 ≤ f' t) {x : ℝ} (hx : 0 ≤ x) : 0 ≤ f x := by
  have hmono : MonotoneOn f (Set.Ici 0) :=
    monotoneOn_of_deriv_nonneg (convex_Ici 0)
      (fun t _ => (hf t).continuousAt.continuousWithinAt)
      (fun t _ => (hf t).differentiableAt.differentiableWithinAt)
      (fun t ht => by
        rw [(hf t).deriv]
        exact hpos t (le_of_lt (by simpa [interior_Ici] using ht)))
  have := hmono Set.self_mem_Ici hx hx
  linarith

private lemma sin_le_self_nonneg {x : ℝ} (hx : 0 ≤ x) : Real.sin x ≤ x := by
  have h : 0 ≤ (fun t => t - Real.sin t) x :=
    nonneg_of_hasDerivAt_nonneg
      (f := fun t => t - Real.sin t)
      (f' := fun t => 1 - Real.cos t)
      (fun t => (hasDerivAt_id t).fun_sub (Real.hasDerivAt_sin t))
      (by simp)
      (fun t _ => by linarith [Real.cos_le_one t])
      hx
  linarith

private lemma cos_ge_one_sub_sq_div_two_nonneg {x : ℝ} (hx : 0 ≤ x) :
    1 - x ^ 2 / 2 ≤ Real.cos x := by
  have h : 0 ≤ (fun t => Real.cos t - (1 - t ^ 2 / 2)) x :=
    nonneg_of_hasDerivAt_nonneg
      (f := fun t => Real.cos t - (1 - t ^ 2 / 2))
      (f' := fun t => t - Real.sin t)
      (fun t => by
        have h1 := Real.hasDerivAt_cos t
        have h2 : HasDerivAt (fun s => 1 - s ^ 2 / 2) (-t) t := by
          have hp : HasDerivAt (fun s : ℝ => s ^ 2 / 2) t t := by
            convert ((hasDerivAt_pow 2 t).div_const 2) using 1
            ring
          convert (hasDerivAt_const t (1 : ℝ)).fun_sub hp using 1
          ring
        convert h1.fun_sub h2 using 1
        ring)
      (by simp)
      (fun t ht => by linarith [sin_le_self_nonneg ht])
      hx
  linarith

private lemma cos_ge_one_sub_sq_div_two (x : ℝ) : 1 - x ^ 2 / 2 ≤ Real.cos x := by
  rcases le_total 0 x with hx | hx
  · exact cos_ge_one_sub_sq_div_two_nonneg hx
  · have h := cos_ge_one_sub_sq_div_two_nonneg (neg_nonneg.mpr hx)
    rw [Real.cos_neg] at h
    linarith [show (-x) ^ 2 = x ^ 2 by ring]

private lemma sin_ge_sub_cube_div_six_nonneg {x : ℝ} (hx : 0 ≤ x) :
    x - x ^ 3 / 6 ≤ Real.sin x := by
  have h : 0 ≤ (fun t => Real.sin t - (t - t ^ 3 / 6)) x :=
    nonneg_of_hasDerivAt_nonneg
      (f := fun t => Real.sin t - (t - t ^ 3 / 6))
      (f' := fun t => Real.cos t - (1 - t ^ 2 / 2))
      (fun t => by
        have h1 := Real.hasDerivAt_sin t
        have h2 : HasDerivAt (fun s => s - s ^ 3 / 6) (1 - t ^ 2 / 2) t := by
          have hp : HasDerivAt (fun s : ℝ => s ^ 3 / 6) (t ^ 2 / 2) t := by
            convert ((hasDerivAt_pow 3 t).div_const 6) using 1
            ring
          exact (hasDerivAt_id t).fun_sub hp
        exact h1.fun_sub h2)
      (by simp)
      (fun t _ => by linarith [cos_ge_one_sub_sq_div_two t])
      hx
  linarith

private lemma cos_le_one_sub_sq_add_fourth_nonneg {x : ℝ} (hx : 0 ≤ x) :
    Real.cos x ≤ 1 - x ^ 2 / 2 + x ^ 4 / 24 := by
  have h : 0 ≤ (fun t => (1 - t ^ 2 / 2 + t ^ 4 / 24) - Real.cos t) x :=
    nonneg_of_hasDerivAt_nonneg
      (f := fun t => (1 - t ^ 2 / 2 + t ^ 4 / 24) - Real.cos t)
      (f' := fun t => Real.sin t - (t - t ^ 3 / 6))
      (fun t => by
        have h1 : HasDerivAt (fun s => 1 - s ^ 2 / 2 + s ^ 4 / 24) (-t + t ^ 3 / 6) t := by
          have hp2 : HasDerivAt (fun s : ℝ => s ^ 2 / 2) t t := by
            convert ((hasDerivAt_pow 2 t).div_const 2) using 1; ring
          have hp4 : HasDerivAt (fun s : ℝ => s ^ 4 / 24) (t ^ 3 / 6) t := by
            convert ((hasDerivAt_pow 4 t).div_const 24) using 1; ring
          convert ((hasDerivAt_const t (1 : ℝ)).fun_sub hp2).fun_add hp4 using 1
          ring
        convert h1.fun_sub (Real.hasDerivAt_cos t) using 1
        ring)
      (by simp)
      (fun t ht => by linarith [sin_ge_sub_cube_div_six_nonneg ht])
      hx
  linarith

private lemma cos_le_one_sub_sq_add_fourth (x : ℝ) :
    Real.cos x ≤ 1 - x ^ 2 / 2 + x ^ 4 / 24 := by
  rcases le_total 0 x with hx | hx
  · exact cos_le_one_sub_sq_add_fourth_nonneg hx
  · have h := cos_le_one_sub_sq_add_fourth_nonneg (neg_nonneg.mpr hx)
    rw [Real.cos_neg] at h
    linarith [show (-x) ^ 2 = x ^ 2 by ring, show (-x) ^ 4 = x ^ 4 by ring]

private lemma sin_le_fifth_nonneg {x : ℝ} (hx : 0 ≤ x) :
    Real.sin x ≤ x - x ^ 3 / 6 + x ^ 5 / 120 := by
  have h : 0 ≤ (fun t => (t - t ^ 3 / 6 + t ^ 5 / 120) - Real.sin t) x :=
    nonneg_of_hasDerivAt_nonneg
      (f := fun t => (t - t ^ 3 / 6 + t ^ 5 / 120) - Real.sin t)
      (f' := fun t => (1 - t ^ 2 / 2 + t ^ 4 / 24) - Real.cos t)
      (fun t => by
        have hp3 : HasDerivAt (fun s : ℝ => s ^ 3 / 6) (t ^ 2 / 2) t := by
          convert ((hasDerivAt_pow 3 t).div_const 6) using 1; ring
        have hp5 : HasDerivAt (fun s : ℝ => s ^ 5 / 120) (t ^ 4 / 24) t := by
          convert ((hasDerivAt_pow 5 t).div_const 120) using 1; ring
        exact (((hasDerivAt_id t).fun_sub hp3).fun_add hp5).fun_sub (Real.hasDerivAt_sin t))
      (by simp)
      (fun t _ => by linarith [cos_le_one_sub_sq_add_fourth t])
      hx
  linarith

private lemma cos_ge_sixth_nonneg {x : ℝ} (hx : 0 ≤ x) :
    1 - x ^ 2 / 2 + x ^ 4 / 24 - x ^ 6 / 720 ≤ Real.cos x := by
  have h : 0 ≤ (fun t => Real.cos t - (1 - t ^ 2 / 2 + t ^ 4 / 24 - t ^ 6 / 720)) x :=
    nonneg_of_hasDerivAt_nonneg
      (f := fun t => Real.cos t - (1 - t ^ 2 / 2 + t ^ 4 / 24 - t ^ 6 / 720))
      (f' := fun t => (t - t ^ 3 / 6 + t ^ 5 / 120) - Real.sin t)
      (fun t => by
        have hp2 : HasDerivAt (fun s : ℝ => s ^ 2 / 2) t t := by
          convert ((hasDerivAt_pow 2 t).div_const 2) using 1; ring
        have hp4 : HasDerivAt (fun s : ℝ => s ^ 4 / 24) (t ^ 3 / 6) t := by
          convert ((hasDerivAt_pow 4 t).div_const 24) using 1; ring
        have hp6 : HasDerivAt (fun s : ℝ => s ^ 6 / 720) (t ^ 5 / 120) t := by
          convert ((hasDerivAt_pow 6 t).div_const 720) using 1; ring
        have hpoly : HasDerivAt (fun s => 1 - s ^ 2 / 2 + s ^ 4 / 24 - s ^ 6 / 720)
            (-t + t ^ 3 / 6 - t ^ 5 / 120) t := by
          convert (((hasDerivAt_const t (1 : ℝ)).fun_sub hp2).fun_add hp4).fun_sub hp6 using 1
          ring
        convert (Real.hasDerivAt_cos t).fun_sub hpoly using 1
        ring)
      (by simp)
      (fun t ht => by linarith [sin_le_fifth_nonneg ht])
      hx
  linarith

private lemma cos_ge_sixth (x : ℝ) :
    1 - x ^ 2 / 2 + x ^ 4 / 24 - x ^ 6 / 720 ≤ Real.cos x := by
  rcases le_total 0 x with hx | hx
  · exact cos_ge_sixth_nonneg hx
  · have h := cos_ge_sixth_nonneg (neg_nonneg.mpr hx)
    rw [Real.cos_neg] at h
    linarith [show (-x) ^ 2 = x ^ 2 by ring, show (-x) ^ 4 = x ^ 4 by ring,
      show (-x) ^ 6 = x ^ 6 by ring]

private lemma sin_sq_le_sq (u : ℝ) : Real.sin u ^ 2 ≤ u ^ 2 := by
  have htrig : Real.sin u ^ 2 = (1 - Real.cos (2 * u)) / 2 := by
    have hcos := Real.cos_two_mul u
    have hpyth := Real.sin_sq_add_cos_sq u
    linarith
  rw [htrig]
  have h := cos_ge_one_sub_sq_div_two (2 * u)
  linarith

private lemma sin_sq_lt_sq_of_ne_zero {u : ℝ} (hu : u ≠ 0) : Real.sin u ^ 2 < u ^ 2 := by
  by_cases h1 : |u| ≤ 1
  · have htrig : Real.sin u ^ 2 = (1 - Real.cos (2 * u)) / 2 := by
      have hcos := Real.cos_two_mul u
      have hpyth := Real.sin_sq_add_cos_sq u
      linarith
    rw [htrig]
    have h6 := cos_ge_sixth (2 * u)
    have hu2le : u ^ 2 ≤ 1 := by
      have := sq_abs u
      nlinarith [abs_nonneg u]
    have hgap : 0 < u ^ 4 * (1 / 3 - (2 / 45) * u ^ 2) := by
      have hpos1 : 0 < u ^ 4 := by positivity
      have hpos2 : 0 < 1 / 3 - (2 / 45) * u ^ 2 := by linarith
      exact mul_pos hpos1 hpos2
    linarith
  · have hsq : 1 < u ^ 2 := by
      have := sq_abs u
      nlinarith [abs_nonneg u, lt_of_not_ge h1]
    have hle : Real.sin u ^ 2 ≤ 1 := by
      nlinarith [Real.sin_sq_add_cos_sq u, sq_nonneg (Real.cos u)]
    linarith

private lemma sin_sq_two_sided (u : ℝ) :
    u ^ 2 - u ^ 4 / 3 ≤ Real.sin u ^ 2 ∧
      Real.sin u ^ 2 ≤ u ^ 2 - u ^ 4 / 3 + 2 * u ^ 6 / 45 := by
  have htrig : Real.sin u ^ 2 = (1 - Real.cos (2 * u)) / 2 := by
    have hcos := Real.cos_two_mul u
    have hpyth := Real.sin_sq_add_cos_sq u
    linarith
  rw [htrig]
  have hhi := cos_le_one_sub_sq_add_fourth (2 * u)
  have hlo := cos_ge_sixth (2 * u)
  constructor <;> linarith

end TrigHelpers

/-! ## Section 1: Theorem 1 — Inertial Kuramoto Energy Balance & Quadratic Wave Limit (LT-35) -/

section InertialKuramoto

/-- Convert a coordinate phase vector `θ : Fin n → ℝ` into `EuclideanSpace ℝ (Fin n)`. -/
def phaseToEuc {n : ℕ} (θ : Fin n → ℝ) : EuclideanSpace ℝ (Fin n) :=
  (EuclideanSpace.equiv (Fin n) ℝ).symm θ

/-- Total mechanical energy of the inertial Kuramoto oscillator network (`LT-35`), built over
`Foundation.Rung0.kuramotoEnergy`:
`E_tot(I, K, θ, ω) = (1/2) ∑_i I_i ω_i² + (1/2) kuramotoEnergy K (phaseToEuc θ)`. -/
def inertialKuramotoEnergy {n : ℕ} (I : Fin n → ℝ) (K : Fin n → Fin n → ℝ)
    (θ ω : Fin n → ℝ) : ℝ :=
  (1 / 2 : ℝ) * (∑ i : Fin n, I i * (ω i) ^ 2) +
    (1 / 2 : ℝ) * kuramotoEnergy K (phaseToEuc θ)

/-- Quadratic (small-angle linear-wave) lattice energy:
`E_lin(I, K, θ, ω) = (1/2) ∑_i I_i ω_i² + (1/4) ∑_{i,j} K_{ij} (θ_j - θ_i)²`. -/
def linearLatticeWaveEnergy {n : ℕ} (I : Fin n → ℝ) (K : Fin n → Fin n → ℝ)
    (θ ω : Fin n → ℝ) : ℝ :=
  (1 / 2 : ℝ) * (∑ i : Fin n, I i * (ω i) ^ 2) +
    (1 / 4 : ℝ) * (∑ i : Fin n, ∑ j : Fin n, K i j * (θ j - θ i) ^ 2)

private lemma kuramotoEnergy_phaseToEuc {n : ℕ} (K : Fin n → Fin n → ℝ) (θ : Fin n → ℝ) :
    kuramotoEnergy K (phaseToEuc θ) = - ∑ i : Fin n, ∑ j : Fin n, K i j * Real.cos (θ i - θ j) := rfl

private lemma thm1_a :
    ∀ {n : ℕ} (I γ : Fin n → ℝ) (K : Fin n → Fin n → ℝ),
      (∀ i j, K i j = K j i) →
      ∀ (θ ω : ℝ → Fin n → ℝ) (t : ℝ),
        (∀ i, HasDerivAt (fun s => θ s i) (ω t i) t) →
        (∀ i, HasDerivAt (fun s => I i * ω s i)
          (-γ i * ω t i + ∑ j : Fin n, K i j * Real.sin (θ t j - θ t i)) t) →
        HasDerivAt (fun s => inertialKuramotoEnergy I K (θ s) (ω s))
          (- ∑ i : Fin n, γ i * (ω t i) ^ 2) t ∧
        ((∀ i, 0 ≤ γ i) →
          - ∑ i : Fin n, γ i * (ω t i) ^ 2 ≤ 0 ∧
          (- ∑ i : Fin n, γ i * (ω t i) ^ 2 = 0 ↔ ∀ i, γ i = 0 ∨ ω t i = 0)) ∧
        ((∀ i, γ i = 0) →
          HasDerivAt (fun s => inertialKuramotoEnergy I K (θ s) (ω s)) 0 t) := by
  intro n I γ K hKsym θ ω t hθ hω
  -- Kinetic energy derivative: d/dt ((1/2) ∑ I_i ω_i²) = ∑ (I_i ω̇_i) ω_i
  have hkin : HasDerivAt (fun s => (1 / 2 : ℝ) * ∑ i : Fin n, I i * (ω s i) ^ 2)
      (∑ i : Fin n, (-γ i * ω t i + ∑ j : Fin n, K i j * Real.sin (θ t j - θ t i)) * ω t i) t := by
    have hterm : ∀ i : Fin n, HasDerivAt (fun s => (1 / 2 : ℝ) * (I i * (ω s i) ^ 2))
        ((-γ i * ω t i + ∑ j : Fin n, K i j * Real.sin (θ t j - θ t i)) * ω t i) t := by
      intro i
      by_cases hI0 : I i = 0
      · have hconst : (fun s => I i * ω s i) = fun _ => 0 := by ext s; simp [hI0]
        have hzero_rhs : (-γ i * ω t i + ∑ j : Fin n, K i j * Real.sin (θ t j - θ t i)) = 0 := by
          have h0 := hω i
          rw [hconst] at h0
          exact h0.unique (hasDerivAt_const t (0 : ℝ))
        have hfn : (fun s => (1 / 2 : ℝ) * (I i * (ω s i) ^ 2)) = fun _ => 0 := by ext s; simp [hI0]
        rw [hfn, hzero_rhs, zero_mul]
        exact hasDerivAt_const t (0 : ℝ)
      · have hωs : HasDerivAt (fun s => ω s i)
            ((I i)⁻¹ * (-γ i * ω t i + ∑ j : Fin n, K i j * Real.sin (θ t j - θ t i))) t := by
          have hmul := (hω i).const_mul (I i)⁻¹
          have hfn : (fun s => (I i)⁻¹ * (I i * ω s i)) = fun s => ω s i := by
            ext s; field_simp [hI0]
          rwa [hfn] at hmul
        have hsq := (hωs.fun_pow 2).const_mul ((1 / 2 : ℝ) * I i)
        have hfn : (fun s => (1 / 2 : ℝ) * I i * (ω s i) ^ 2) =
            fun s => (1 / 2 : ℝ) * (I i * (ω s i) ^ 2) := by ext s; ring
        rw [hfn] at hsq
        convert hsq using 1
        field_simp [hI0]
        ring
    have hsum := HasDerivAt.fun_sum (u := Finset.univ)
      (A := fun i s => (1 / 2 : ℝ) * (I i * (ω s i) ^ 2))
      (A' := fun i => (-γ i * ω t i + ∑ j : Fin n, K i j * Real.sin (θ t j - θ t i)) * ω t i)
      (fun i _ => hterm i)
    have hfn : (fun s => ∑ i : Fin n, (1 / 2 : ℝ) * (I i * (ω s i) ^ 2)) =
        fun s => (1 / 2 : ℝ) * ∑ i : Fin n, I i * (ω s i) ^ 2 := by
      ext s; rw [← Finset.mul_sum]
    rwa [hfn] at hsum
  -- Potential energy derivative: d/dt ((1/2) kuramotoEnergy K θ) = - ∑_i ω_i ∑_j K_{ij} sin(θ_j - θ_i)
  have hpot : HasDerivAt (fun s => (1 / 2 : ℝ) * kuramotoEnergy K (phaseToEuc (θ s)))
      (- ∑ i : Fin n, (∑ j : Fin n, K i j * Real.sin (θ t j - θ t i)) * ω t i) t := by
    have hpair : ∀ i j : Fin n,
        HasDerivAt (fun s => K i j * Real.cos (θ s i - θ s j))
          (K i j * (-Real.sin (θ t i - θ t j) * (ω t i - ω t j))) t := by
      intro i j
      have hd := ((hθ i).fun_sub (hθ j)).cos.const_mul (K i j)
      convert hd using 1
    have hsum := HasDerivAt.fun_sum (u := Finset.univ)
      (A := fun i s => ∑ j : Fin n, K i j * Real.cos (θ s i - θ s j))
      (A' := fun i => ∑ j : Fin n, K i j * (-Real.sin (θ t i - θ t j) * (ω t i - ω t j)))
      (fun i _ => HasDerivAt.fun_sum (u := Finset.univ)
        (A := fun j s => K i j * Real.cos (θ s i - θ s j))
        (A' := fun j => K i j * (-Real.sin (θ t i - θ t j) * (ω t i - ω t j)))
        (fun j _ => hpair i j))
    have hneg := (hsum.fun_neg).const_mul (1 / 2 : ℝ)
    have halg :
        (1 / 2 : ℝ) * - ∑ i : Fin n, ∑ j : Fin n,
            K i j * (-Real.sin (θ t i - θ t j) * (ω t i - ω t j)) =
          - ∑ i : Fin n, (∑ j : Fin n, K i j * Real.sin (θ t j - θ t i)) * ω t i := by
      have hsplit :
          ∑ i : Fin n, ∑ j : Fin n, K i j * Real.sin (θ t i - θ t j) * (ω t i - ω t j) =
            (∑ i : Fin n, ∑ j : Fin n, K i j * Real.sin (θ t i - θ t j) * ω t i) -
            (∑ i : Fin n, ∑ j : Fin n, K i j * Real.sin (θ t i - θ t j) * ω t j) := by
        simp only [mul_sub, Finset.sum_sub_distrib]
      have hswap :
          ∑ i : Fin n, ∑ j : Fin n, K i j * Real.sin (θ t i - θ t j) * ω t j =
            -(∑ i : Fin n, ∑ j : Fin n, K i j * Real.sin (θ t i - θ t j) * ω t i) := by
        rw [Finset.sum_comm]
        rw [← Finset.sum_neg_distrib]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [← Finset.sum_neg_distrib]
        refine Finset.sum_congr rfl fun j _ => ?_
        have hsub : θ t j - θ t i = -(θ t i - θ t j) := by ring
        rw [hKsym j i, hsub, Real.sin_neg]; ring
      have hcomb :
          ∑ i : Fin n, ∑ j : Fin n, K i j * (-Real.sin (θ t i - θ t j) * (ω t i - ω t j)) =
            -(∑ i : Fin n, ∑ j : Fin n, K i j * Real.sin (θ t i - θ t j) * (ω t i - ω t j)) := by
        rw [← Finset.sum_neg_distrib]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [← Finset.sum_neg_distrib]
        refine Finset.sum_congr rfl fun j _ => by ring
      have hflip :
          ∑ i : Fin n, (∑ j : Fin n, K i j * Real.sin (θ t j - θ t i)) * ω t i =
            -(∑ i : Fin n, ∑ j : Fin n, K i j * Real.sin (θ t i - θ t j) * ω t i) := by
        rw [← Finset.sum_neg_distrib]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [Finset.sum_mul, ← Finset.sum_neg_distrib]
        refine Finset.sum_congr rfl fun j _ => ?_
        have hsub : θ t j - θ t i = -(θ t i - θ t j) := by ring
        rw [hsub, Real.sin_neg]; ring
      rw [hcomb, hsplit, hswap, hflip]
      ring
    rw [halg] at hneg
    exact hneg
  have htot : HasDerivAt (fun s => inertialKuramotoEnergy I K (θ s) (ω s))
      (- ∑ i : Fin n, γ i * (ω t i) ^ 2) t := by
    have hadd := hkin.add hpot
    have hval :
        (∑ i : Fin n, (-γ i * ω t i + ∑ j : Fin n, K i j * Real.sin (θ t j - θ t i)) * ω t i) +
          - ∑ i : Fin n, (∑ j : Fin n, K i j * Real.sin (θ t j - θ t i)) * ω t i =
          - ∑ i : Fin n, γ i * (ω t i) ^ 2 := by
      have h1 :
          ∑ i : Fin n, (-γ i * ω t i + ∑ j : Fin n, K i j * Real.sin (θ t j - θ t i)) * ω t i =
            (∑ i : Fin n, -(γ i * (ω t i) ^ 2)) +
            (∑ i : Fin n, (∑ j : Fin n, K i j * Real.sin (θ t j - θ t i)) * ω t i) := by
        rw [← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun i _ => by ring
      rw [h1, Finset.sum_neg_distrib]
      ring
    rw [hval] at hadd
    exact hadd
  refine ⟨htot, ?_, ?_⟩
  · intro hγ
    have hsum_nn : 0 ≤ ∑ i : Fin n, γ i * (ω t i) ^ 2 :=
      Finset.sum_nonneg fun i _ => mul_nonneg (hγ i) (sq_nonneg _)
    refine ⟨by linarith, ?_⟩
    constructor
    · intro h0 i
      have hs0 : ∑ j : Fin n, γ j * (ω t j) ^ 2 = 0 := by linarith
      have hi := (Finset.sum_eq_zero_iff_of_nonneg
        (fun j _ => mul_nonneg (hγ j) (sq_nonneg _))).mp hs0 i (Finset.mem_univ i)
      rcases mul_eq_zero.mp hi with hgi | hwi
      · exact Or.inl hgi
      · exact Or.inr (sq_eq_zero_iff.mp hwi)
    · intro hall
      have hs0 : ∑ i : Fin n, γ i * (ω t i) ^ 2 = 0 :=
        Finset.sum_eq_zero fun i _ => by
          rcases hall i with hgi | hwi
          · simp [hgi]
          · simp [hwi]
      linarith
  · intro hγ0
    have hs0 : - ∑ i : Fin n, γ i * (ω t i) ^ 2 = 0 := by
      simp [hγ0]
    rwa [hs0] at htot

private lemma thm1_b :
    ∀ {n : ℕ} (I : Fin n → ℝ) (K : Fin n → Fin n → ℝ) (θ ω : Fin n → ℝ),
      (∀ i, 0 ≤ I i) →
      -(1 / 2 : ℝ) * (∑ i : Fin n, ∑ j : Fin n, |K i j|) ≤ inertialKuramotoEnergy I K θ ω ∧
      (1 / 2 : ℝ) * (∑ i : Fin n, I i * (ω i) ^ 2) ≤
        inertialKuramotoEnergy I K θ ω + (1 / 2 : ℝ) * (∑ i : Fin n, ∑ j : Fin n, |K i j|) := by
  intro n I K θ ω hI
  have hpot_lb : -(∑ i : Fin n, ∑ j : Fin n, |K i j|) ≤ kuramotoEnergy K (phaseToEuc θ) := by
    rw [kuramotoEnergy_phaseToEuc, neg_le_neg_iff]
    refine Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => ?_
    calc K i j * Real.cos (θ i - θ j)
        ≤ |K i j * Real.cos (θ i - θ j)| := le_abs_self _
      _ = |K i j| * |Real.cos (θ i - θ j)| := abs_mul _ _
      _ ≤ |K i j| * 1 := mul_le_mul_of_nonneg_left (Real.abs_cos_le_one _) (abs_nonneg _)
      _ = |K i j| := mul_one _
  have hkin_nn : 0 ≤ (1 / 2 : ℝ) * ∑ i : Fin n, I i * (ω i) ^ 2 :=
    mul_nonneg (by norm_num) (Finset.sum_nonneg fun i _ => mul_nonneg (hI i) (sq_nonneg _))
  unfold inertialKuramotoEnergy
  constructor <;> linarith

private lemma thm1_c :
    (∀ {n : ℕ} (I γ : Fin n → ℝ) (K : Fin n → Fin n → ℝ),
        (∀ i j, K i j = K j i) →
        ∀ (θ ω : ℝ → Fin n → ℝ) (t : ℝ),
          (∀ i, HasDerivAt (fun s => θ s i) (ω t i) t) →
          (∀ i, HasDerivAt (fun s => I i * ω s i)
            (-γ i * ω t i + ∑ j : Fin n, K i j * (θ t j - θ t i)) t) →
          HasDerivAt (fun s => linearLatticeWaveEnergy I K (θ s) (ω s))
            (- ∑ i : Fin n, γ i * (ω t i) ^ 2) t) ∧
    (∀ {n : ℕ} (I : Fin n → ℝ) (K : Fin n → Fin n → ℝ) (θ ω : Fin n → ℝ),
        (∀ i, 0 ≤ I i) → (∀ i j, 0 ≤ K i j) →
        0 ≤ linearLatticeWaveEnergy I K θ ω) ∧
    (∀ {n : ℕ} (K : Fin n → Fin n → ℝ) (θ : Fin n → ℝ),
        (∀ i j, 0 ≤ K i j) →
        0 ≤ (1 / 4 : ℝ) * (∑ i : Fin n, ∑ j : Fin n, K i j * (θ j - θ i) ^ 2) -
            (1 / 2 : ℝ) * (kuramotoEnergy K (phaseToEuc θ) - kuramotoEnergy K (phaseToEuc 0)) ∧
        (1 / 4 : ℝ) * (∑ i : Fin n, ∑ j : Fin n, K i j * (θ j - θ i) ^ 2) -
            (1 / 2 : ℝ) * (kuramotoEnergy K (phaseToEuc θ) - kuramotoEnergy K (phaseToEuc 0)) ≤
          (1 / 48 : ℝ) * (∑ i : Fin n, ∑ j : Fin n, K i j * (θ j - θ i) ^ 4)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro n I γ K hKsym θ ω t hθ hω
    have hkin : HasDerivAt (fun s => (1 / 2 : ℝ) * ∑ i : Fin n, I i * (ω s i) ^ 2)
        (∑ i : Fin n, (-γ i * ω t i + ∑ j : Fin n, K i j * (θ t j - θ t i)) * ω t i) t := by
      have hterm : ∀ i : Fin n, HasDerivAt (fun s => (1 / 2 : ℝ) * (I i * (ω s i) ^ 2))
          ((-γ i * ω t i + ∑ j : Fin n, K i j * (θ t j - θ t i)) * ω t i) t := by
        intro i
        by_cases hI0 : I i = 0
        · have hconst : (fun s => I i * ω s i) = fun _ => 0 := by ext s; simp [hI0]
          have hzero_rhs : (-γ i * ω t i + ∑ j : Fin n, K i j * (θ t j - θ t i)) = 0 := by
            have h0 := hω i
            rw [hconst] at h0
            exact h0.unique (hasDerivAt_const t (0 : ℝ))
          have hfn : (fun s => (1 / 2 : ℝ) * (I i * (ω s i) ^ 2)) = fun _ => 0 := by ext s; simp [hI0]
          rw [hfn, hzero_rhs, zero_mul]
          exact hasDerivAt_const t (0 : ℝ)
        · have hωs : HasDerivAt (fun s => ω s i)
              ((I i)⁻¹ * (-γ i * ω t i + ∑ j : Fin n, K i j * (θ t j - θ t i))) t := by
            have hmul := (hω i).const_mul (I i)⁻¹
            have hfn : (fun s => (I i)⁻¹ * (I i * ω s i)) = fun s => ω s i := by
              ext s; field_simp [hI0]
            rwa [hfn] at hmul
          have hsq := (hωs.fun_pow 2).const_mul ((1 / 2 : ℝ) * I i)
          have hfn : (fun s => (1 / 2 : ℝ) * I i * (ω s i) ^ 2) =
              fun s => (1 / 2 : ℝ) * (I i * (ω s i) ^ 2) := by ext s; ring
          rw [hfn] at hsq
          convert hsq using 1
          field_simp [hI0]; ring
      have hsum := HasDerivAt.fun_sum (u := Finset.univ)
        (A := fun i s => (1 / 2 : ℝ) * (I i * (ω s i) ^ 2))
        (A' := fun i => (-γ i * ω t i + ∑ j : Fin n, K i j * (θ t j - θ t i)) * ω t i)
        (fun i _ => hterm i)
      have hfn : (fun s => ∑ i : Fin n, (1 / 2 : ℝ) * (I i * (ω s i) ^ 2)) =
          fun s => (1 / 2 : ℝ) * ∑ i : Fin n, I i * (ω s i) ^ 2 := by
        ext s; rw [← Finset.mul_sum]
      rwa [hfn] at hsum
    have hpot : HasDerivAt
        (fun s => (1 / 4 : ℝ) * ∑ i : Fin n, ∑ j : Fin n, K i j * (θ s j - θ s i) ^ 2)
        (- ∑ i : Fin n, (∑ j : Fin n, K i j * (θ t j - θ t i)) * ω t i) t := by
      have hpair : ∀ i j : Fin n,
          HasDerivAt (fun s => K i j * (θ s j - θ s i) ^ 2)
            (K i j * (2 * (θ t j - θ t i) * (ω t j - ω t i))) t := by
        intro i j
        have hd := (((hθ j).fun_sub (hθ i)).fun_pow 2).const_mul (K i j)
        convert hd using 1
        ring
      have hsum := (HasDerivAt.fun_sum (u := Finset.univ)
        (A := fun i s => ∑ j : Fin n, K i j * (θ s j - θ s i) ^ 2)
        (A' := fun i => ∑ j : Fin n, K i j * (2 * (θ t j - θ t i) * (ω t j - ω t i)))
        (fun i _ => HasDerivAt.fun_sum (u := Finset.univ)
          (A := fun j s => K i j * (θ s j - θ s i) ^ 2)
          (A' := fun j => K i j * (2 * (θ t j - θ t i) * (ω t j - ω t i)))
          (fun j _ => hpair i j))).const_mul (1 / 4 : ℝ)
      have halg :
          (1 / 4 : ℝ) * ∑ i : Fin n, ∑ j : Fin n, K i j * (2 * (θ t j - θ t i) * (ω t j - ω t i)) =
            - ∑ i : Fin n, (∑ j : Fin n, K i j * (θ t j - θ t i)) * ω t i := by
        have hsplit :
            ∑ i : Fin n, ∑ j : Fin n, K i j * (θ t j - θ t i) * (ω t j - ω t i) =
              (∑ i : Fin n, ∑ j : Fin n, K i j * (θ t j - θ t i) * ω t j) -
              (∑ i : Fin n, ∑ j : Fin n, K i j * (θ t j - θ t i) * ω t i) := by
          simp only [mul_sub, Finset.sum_sub_distrib]
        have hswap :
            ∑ i : Fin n, ∑ j : Fin n, K i j * (θ t j - θ t i) * ω t j =
              -(∑ i : Fin n, ∑ j : Fin n, K i j * (θ t j - θ t i) * ω t i) := by
          rw [Finset.sum_comm, ← Finset.sum_neg_distrib]
          refine Finset.sum_congr rfl fun i _ => ?_
          rw [← Finset.sum_neg_distrib]
          refine Finset.sum_congr rfl fun j _ => ?_
          rw [hKsym j i]; ring
        have h2 :
            ∑ i : Fin n, ∑ j : Fin n, K i j * (2 * (θ t j - θ t i) * (ω t j - ω t i)) =
              2 * ∑ i : Fin n, ∑ j : Fin n, K i j * (θ t j - θ t i) * (ω t j - ω t i) := by
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl fun i _ => ?_
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl fun j _ => by ring
        have hrhs :
            ∑ i : Fin n, (∑ j : Fin n, K i j * (θ t j - θ t i)) * ω t i =
              ∑ i : Fin n, ∑ j : Fin n, K i j * (θ t j - θ t i) * ω t i := by
          refine Finset.sum_congr rfl fun i _ => Finset.sum_mul _ _ _
        rw [h2, hsplit, hswap, hrhs]; ring
      rw [halg] at hsum
      exact hsum
    have hadd := hkin.add hpot
    have hval :
        (∑ i : Fin n, (-γ i * ω t i + ∑ j : Fin n, K i j * (θ t j - θ t i)) * ω t i) +
          - ∑ i : Fin n, (∑ j : Fin n, K i j * (θ t j - θ t i)) * ω t i =
          - ∑ i : Fin n, γ i * (ω t i) ^ 2 := by
      have h1 :
          ∑ i : Fin n, (-γ i * ω t i + ∑ j : Fin n, K i j * (θ t j - θ t i)) * ω t i =
            (∑ i : Fin n, -(γ i * (ω t i) ^ 2)) +
            (∑ i : Fin n, (∑ j : Fin n, K i j * (θ t j - θ t i)) * ω t i) := by
        rw [← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun i _ => by ring
      rw [h1, Finset.sum_neg_distrib]; ring
    rw [hval] at hadd
    exact hadd
  · intro n I K θ ω hI hK
    unfold linearLatticeWaveEnergy
    have h1 : 0 ≤ (1 / 2 : ℝ) * ∑ i : Fin n, I i * (ω i) ^ 2 :=
      mul_nonneg (by norm_num) (Finset.sum_nonneg fun i _ => mul_nonneg (hI i) (sq_nonneg _))
    have h2 : 0 ≤ (1 / 4 : ℝ) * ∑ i : Fin n, ∑ j : Fin n, K i j * (θ j - θ i) ^ 2 :=
      mul_nonneg (by norm_num) (Finset.sum_nonneg fun i _ =>
        Finset.sum_nonneg fun j _ => mul_nonneg (hK i j) (sq_nonneg _))
    linarith
  · intro n K θ hK
    have hdiff :
        (1 / 4 : ℝ) * (∑ i : Fin n, ∑ j : Fin n, K i j * (θ j - θ i) ^ 2) -
          (1 / 2 : ℝ) * (kuramotoEnergy K (phaseToEuc θ) - kuramotoEnergy K (phaseToEuc 0)) =
        (1 / 2 : ℝ) * ∑ i : Fin n, ∑ j : Fin n,
          K i j * ((θ j - θ i) ^ 2 / 2 - (1 - Real.cos (θ j - θ i))) := by
      rw [kuramotoEnergy_phaseToEuc, kuramotoEnergy_phaseToEuc]
      have h0 : ∀ i j : Fin n, Real.cos ((0 : Fin n → ℝ) i - (0 : Fin n → ℝ) j) = 1 := by
        intro i j; simp
      have hcos_sum :
          ∑ i : Fin n, ∑ j : Fin n, K i j * Real.cos (θ i - θ j) =
            ∑ i : Fin n, ∑ j : Fin n, K i j * Real.cos (θ j - θ i) := by
        refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
        have hs : θ i - θ j = -(θ j - θ i) := by ring
        rw [hs, Real.cos_neg]
      simp_rw [h0, mul_one]
      rw [hcos_sum]
      have hcomb :
          (1 / 2 : ℝ) * ∑ i : Fin n, ∑ j : Fin n,
              K i j * ((θ j - θ i) ^ 2 / 2 - (1 - Real.cos (θ j - θ i))) =
          (1 / 4 : ℝ) * (∑ i : Fin n, ∑ j : Fin n, K i j * (θ j - θ i) ^ 2) -
          (1 / 2 : ℝ) * (∑ i : Fin n, ∑ j : Fin n, K i j) +
          (1 / 2 : ℝ) * (∑ i : Fin n, ∑ j : Fin n, K i j * Real.cos (θ j - θ i)) := by
        have hstep : ∀ i : Fin n,
            ∑ j : Fin n, K i j * ((θ j - θ i) ^ 2 / 2 - (1 - Real.cos (θ j - θ i))) =
              (1 / 2 : ℝ) * (∑ j : Fin n, K i j * (θ j - θ i) ^ 2) -
              (∑ j : Fin n, K i j) +
              (∑ j : Fin n, K i j * Real.cos (θ j - θ i)) := by
          intro i
          rw [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
          refine Finset.sum_congr rfl fun j _ => by ring
        simp_rw [hstep, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]
        ring
      rw [hcomb]; ring
    rw [hdiff]
    constructor
    · refine mul_nonneg (by norm_num) (Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => ?_)
      have hlo := cos_ge_one_sub_sq_div_two (θ j - θ i)
      exact mul_nonneg (hK i j) (by linarith)
    · have hle :
          (1 / 2 : ℝ) * ∑ i : Fin n, ∑ j : Fin n,
              K i j * ((θ j - θ i) ^ 2 / 2 - (1 - Real.cos (θ j - θ i))) ≤
            (1 / 2 : ℝ) * ∑ i : Fin n, ∑ j : Fin n,
              K i j * ((θ j - θ i) ^ 4 / 24) := by
        refine mul_le_mul_of_nonneg_left (Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => ?_) (by norm_num)
        have hhi := cos_le_one_sub_sq_add_fourth (θ j - θ i)
        exact mul_le_mul_of_nonneg_left (by linarith) (hK i j)
      have hrhs :
          (1 / 2 : ℝ) * ∑ i : Fin n, ∑ j : Fin n, K i j * ((θ j - θ i) ^ 4 / 24) =
            (1 / 48 : ℝ) * ∑ i : Fin n, ∑ j : Fin n, K i j * (θ j - θ i) ^ 4 := by
        rw [Finset.mul_sum, Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [Finset.mul_sum, Finset.mul_sum]
        refine Finset.sum_congr rfl fun j _ => by ring
      linarith

/-- Symmetric 2-site off-diagonal coupling matrix `K = !![0, 1; 1, 0]`. -/
def offDiag2 (i j : Fin 2) : ℝ := if i = j then 0 else 1

private lemma thm1_d :
    (let I : Fin 2 → ℝ := fun _ => 1
     let γ : Fin 2 → ℝ := fun _ => 0
     let θ : ℝ → Fin 2 → ℝ := fun s i => if i = 0 then Real.cos (Real.sqrt 2 * s) else -Real.cos (Real.sqrt 2 * s)
     let ω : ℝ → Fin 2 → ℝ := fun s i => if i = 0 then -Real.sqrt 2 * Real.sin (Real.sqrt 2 * s) else Real.sqrt 2 * Real.sin (Real.sqrt 2 * s)
     ∀ t : ℝ,
       (∀ i, HasDerivAt (fun s => θ s i) (ω t i) t) ∧
       (∀ i, HasDerivAt (fun s => I i * ω s i)
         (-γ i * ω t i + ∑ j : Fin 2, offDiag2 i j * (θ t j - θ t i)) t) ∧
       HasDerivAt (fun s => linearLatticeWaveEnergy I offDiag2 (θ s) (ω s)) 0 t ∧
       linearLatticeWaveEnergy I offDiag2 (θ t) (ω t) = 2) ∧
    (let I : Fin 2 → ℝ := fun _ => 1
     let γ : Fin 2 → ℝ := fun _ => 1
     let θ : ℝ → Fin 2 → ℝ := fun s i => if i = 0 then Real.pi / 4 + s else -(Real.pi / 4) - s
     let ω : ℝ → Fin 2 → ℝ := fun s i => if i = 0 then 1 - 2 * s else -(1 - 2 * s)
     (∀ i, HasDerivAt (fun s => θ s i) (ω 0 i) 0) ∧
     (∀ i, HasDerivAt (fun s => I i * ω s i)
       (-γ i * ω 0 i + ∑ j : Fin 2, offDiag2 i j * Real.sin (θ 0 j - θ 0 i)) 0) ∧
     (∑ j : Fin 2, offDiag2 0 j * Real.sin (θ 0 j - θ 0 0) = -1) ∧
     (∑ j : Fin 2, offDiag2 1 j * Real.sin (θ 0 j - θ 0 1) = 1) ∧
     HasDerivAt (fun s => inertialKuramotoEnergy I offDiag2 (θ s) (ω s)) (-2) 0) := by
  have hsym : ∀ i j : Fin 2, offDiag2 i j = offDiag2 j i := by
    intro i j; unfold offDiag2; by_cases h : i = j <;> simp [h, eq_comm]
  constructor
  · intro I γ θ ω t
    have hsq2 : Real.sqrt 2 * Real.sqrt 2 = 2 := Real.mul_self_sqrt (by norm_num)
    have harg : HasDerivAt (fun s : ℝ => Real.sqrt 2 * s) (Real.sqrt 2) t := by
      simpa using (hasDerivAt_id t).const_mul (Real.sqrt 2)
    have hθ : ∀ i : Fin 2, HasDerivAt (fun s => θ s i) (ω t i) t := by
      intro i
      rcases fin2_eq_zero_or_one i with rfl | rfl
      · change HasDerivAt (fun s => Real.cos (Real.sqrt 2 * s)) (-Real.sqrt 2 * Real.sin (Real.sqrt 2 * t)) t
        convert harg.cos using 1; ring
      · change HasDerivAt (fun s => -Real.cos (Real.sqrt 2 * s)) (Real.sqrt 2 * Real.sin (Real.sqrt 2 * t)) t
        convert harg.cos.fun_neg using 1; ring
    have hω : ∀ i : Fin 2,
        HasDerivAt (fun s => I i * ω s i)
          (-γ i * ω t i + ∑ j : Fin 2, offDiag2 i j * (θ t j - θ t i)) t := by
      intro i
      rcases fin2_eq_zero_or_one i with rfl | rfl
      · change HasDerivAt (fun s => (1 : ℝ) * (-Real.sqrt 2 * Real.sin (Real.sqrt 2 * s)))
            (-0 * (-Real.sqrt 2 * Real.sin (Real.sqrt 2 * t)) +
              ∑ j : Fin 2, offDiag2 0 j * (θ t j - Real.cos (Real.sqrt 2 * t))) t
        have hfn : (fun s => (1 : ℝ) * (-Real.sqrt 2 * Real.sin (Real.sqrt 2 * s))) =
            fun s => -Real.sqrt 2 * Real.sin (Real.sqrt 2 * s) := by ext s; ring
        rw [hfn]
        have hrhs : -0 * (-Real.sqrt 2 * Real.sin (Real.sqrt 2 * t)) +
            ∑ j : Fin 2, offDiag2 0 j * (θ t j - Real.cos (Real.sqrt 2 * t)) =
            -(Real.sqrt 2 * Real.sqrt 2) * Real.cos (Real.sqrt 2 * t) := by
          simp only [Fin.sum_univ_two, offDiag2, θ, ↓reduceIte, Fin.reduceEq, hsq2]
          ring
        rw [hrhs]
        convert (harg.sin).const_mul (-Real.sqrt 2) using 1; ring
      · change HasDerivAt (fun s => (1 : ℝ) * (Real.sqrt 2 * Real.sin (Real.sqrt 2 * s)))
            (-0 * (Real.sqrt 2 * Real.sin (Real.sqrt 2 * t)) +
              ∑ j : Fin 2, offDiag2 1 j * (θ t j - (-Real.cos (Real.sqrt 2 * t)))) t
        have hfn : (fun s => (1 : ℝ) * (Real.sqrt 2 * Real.sin (Real.sqrt 2 * s))) =
            fun s => Real.sqrt 2 * Real.sin (Real.sqrt 2 * s) := by ext s; ring
        rw [hfn]
        have hrhs : -0 * (Real.sqrt 2 * Real.sin (Real.sqrt 2 * t)) +
            ∑ j : Fin 2, offDiag2 1 j * (θ t j - (-Real.cos (Real.sqrt 2 * t))) =
            (Real.sqrt 2 * Real.sqrt 2) * Real.cos (Real.sqrt 2 * t) := by
          simp only [Fin.sum_univ_two, offDiag2, θ, ↓reduceIte, Fin.reduceEq, hsq2]
          ring
        rw [hrhs]
        convert (harg.sin).const_mul (Real.sqrt 2) using 1; ring
    have hd := thm1_c.1 I γ offDiag2 hsym θ ω t hθ hω
    have hzero : (- ∑ i : Fin 2, γ i * (ω t i) ^ 2) = 0 := by simp [γ]
    rw [hzero] at hd
    have hE2 : linearLatticeWaveEnergy I offDiag2 (θ t) (ω t) = 2 := by
      unfold linearLatticeWaveEnergy
      simp only [Fin.sum_univ_two, I, offDiag2, θ, ω, ↓reduceIte, Fin.reduceEq]
      have hsc := Real.sin_sq_add_cos_sq (Real.sqrt 2 * t)
      have hsq2' : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
      calc (1 / 2 : ℝ) * (1 * (-Real.sqrt 2 * Real.sin (Real.sqrt 2 * t)) ^ 2 +
              1 * (Real.sqrt 2 * Real.sin (Real.sqrt 2 * t)) ^ 2) +
            (1 / 4 : ℝ) * ((0 * (Real.cos (Real.sqrt 2 * t) - Real.cos (Real.sqrt 2 * t)) ^ 2 +
                1 * (-Real.cos (Real.sqrt 2 * t) - Real.cos (Real.sqrt 2 * t)) ^ 2) +
              (1 * (Real.cos (Real.sqrt 2 * t) - -Real.cos (Real.sqrt 2 * t)) ^ 2 +
                0 * (-Real.cos (Real.sqrt 2 * t) - -Real.cos (Real.sqrt 2 * t)) ^ 2))
          = Real.sqrt 2 ^ 2 * Real.sin (Real.sqrt 2 * t) ^ 2 + 2 * Real.cos (Real.sqrt 2 * t) ^ 2 := by ring
        _ = 2 * (Real.sin (Real.sqrt 2 * t) ^ 2 + Real.cos (Real.sqrt 2 * t) ^ 2) := by rw [hsq2']; ring
        _ = 2 := by rw [hsc]; ring
    exact ⟨hθ, hω, hd, hE2⟩
  · intro I γ θ ω
    have hθ : ∀ i : Fin 2, HasDerivAt (fun s => θ s i) (ω 0 i) 0 := by
      intro i
      rcases fin2_eq_zero_or_one i with rfl | rfl
      · change HasDerivAt (fun s : ℝ => Real.pi / 4 + s) ((1 : ℝ) - 2 * 0) 0
        convert (hasDerivAt_const (0 : ℝ) (Real.pi / 4)).fun_add (hasDerivAt_id 0) using 1; ring
      · change HasDerivAt (fun s : ℝ => -(Real.pi / 4) - s) (-((1 : ℝ) - 2 * 0)) 0
        convert (hasDerivAt_const (0 : ℝ) (-(Real.pi / 4))).fun_sub (hasDerivAt_id 0) using 1; ring
    have htorque0 : ∑ j : Fin 2, offDiag2 0 j * Real.sin (θ 0 j - θ 0 0) = -1 := by
      simp only [Fin.sum_univ_two, offDiag2, θ, ↓reduceIte, Fin.reduceEq]
      have harg : -(Real.pi / 4) - 0 - (Real.pi / 4 + 0) = -(Real.pi / 2) := by ring
      rw [harg, Real.sin_neg, Real.sin_pi_div_two]
      ring
    have htorque1 : ∑ j : Fin 2, offDiag2 1 j * Real.sin (θ 0 j - θ 0 1) = 1 := by
      simp only [Fin.sum_univ_two, offDiag2, θ, ↓reduceIte, Fin.reduceEq]
      have harg : Real.pi / 4 + 0 - (-(Real.pi / 4) - 0) = Real.pi / 2 := by ring
      rw [harg, Real.sin_pi_div_two]
      ring
    have hω : ∀ i : Fin 2,
        HasDerivAt (fun s => I i * ω s i)
          (-γ i * ω 0 i + ∑ j : Fin 2, offDiag2 i j * Real.sin (θ 0 j - θ 0 i)) 0 := by
      intro i
      rcases fin2_eq_zero_or_one i with rfl | rfl
      · have hfn : (fun s => I 0 * ω s 0) = fun s => (1 : ℝ) - 2 * s := by
          ext s; simp [I, ω]
        have hrhs : -γ 0 * ω 0 0 + ∑ j : Fin 2, offDiag2 0 j * Real.sin (θ 0 j - θ 0 0) = -2 := by
          rw [htorque0]; simp [γ, ω]; ring
        rw [hfn, hrhs]
        have h2s : HasDerivAt (fun s : ℝ => 2 * s) 2 0 := by
          simpa using (hasDerivAt_id (0 : ℝ)).const_mul 2
        convert (hasDerivAt_const (0 : ℝ) (1 : ℝ)).fun_sub h2s using 1; norm_num
      · have hfn : (fun s => I 1 * ω s 1) = fun s => -((1 : ℝ) - 2 * s) := by
          ext s; simp [I, ω]
        have hrhs : -γ 1 * ω 0 1 + ∑ j : Fin 2, offDiag2 1 j * Real.sin (θ 0 j - θ 0 1) = 2 := by
          rw [htorque1]; simp [γ, ω]; ring
        rw [hfn, hrhs]
        have h2s : HasDerivAt (fun s : ℝ => 2 * s) 2 0 := by
          simpa using (hasDerivAt_id (0 : ℝ)).const_mul 2
        convert ((hasDerivAt_const (0 : ℝ) (1 : ℝ)).fun_sub h2s).fun_neg using 1; norm_num
    have hd := (thm1_a I γ offDiag2 hsym θ ω 0 hθ hω).1
    have hval : (- ∑ i : Fin 2, γ i * (ω 0 i) ^ 2) = -2 := by
      simp [γ, ω]
    rw [hval] at hd
    exact ⟨hθ, hω, htorque0, htorque1, hd⟩

/-- **THEOREM 1 (`.unrooted`; built over `Foundation.Rung0.kuramotoEnergy`):**
Inertial Kuramoto Pointwise Energy Balance, Conservative Wave Boundary, Global Lower Bound,
Quadratic Linear-Wave Proximity, & Concrete `n = 2` Witnesses (`LT-35`). -/
theorem inertial_kuramoto_energy_balance_and_linear_wave_limit :
    -- (1a) Exact damped inertial Kuramoto energy balance & conservative γ ≡ 0 wave boundary
    (∀ {n : ℕ} (I γ : Fin n → ℝ) (K : Fin n → Fin n → ℝ),
      (∀ i j, K i j = K j i) →
      ∀ (θ ω : ℝ → Fin n → ℝ) (t : ℝ),
        (∀ i, HasDerivAt (fun s => θ s i) (ω t i) t) →
        (∀ i, HasDerivAt (fun s => I i * ω s i)
          (-γ i * ω t i + ∑ j : Fin n, K i j * Real.sin (θ t j - θ t i)) t) →
        HasDerivAt (fun s => inertialKuramotoEnergy I K (θ s) (ω s))
          (- ∑ i : Fin n, γ i * (ω t i) ^ 2) t ∧
        ((∀ i, 0 ≤ γ i) →
          - ∑ i : Fin n, γ i * (ω t i) ^ 2 ≤ 0 ∧
          (- ∑ i : Fin n, γ i * (ω t i) ^ 2 = 0 ↔ ∀ i, γ i = 0 ∨ ω t i = 0)) ∧
        ((∀ i, γ i = 0) →
          HasDerivAt (fun s => inertialKuramotoEnergy I K (θ s) (ω s)) 0 t)) ∧
    -- (1b) Global energy lower bound & kinetic energy ceiling
    (∀ {n : ℕ} (I : Fin n → ℝ) (K : Fin n → Fin n → ℝ) (θ ω : Fin n → ℝ),
      (∀ i, 0 ≤ I i) →
      -(1 / 2 : ℝ) * (∑ i : Fin n, ∑ j : Fin n, |K i j|) ≤ inertialKuramotoEnergy I K θ ω ∧
      (1 / 2 : ℝ) * (∑ i : Fin n, I i * (ω i) ^ 2) ≤
        inertialKuramotoEnergy I K θ ω + (1 / 2 : ℝ) * (∑ i : Fin n, ∑ j : Fin n, |K i j|)) ∧
    -- (1c) Quadratic linear-wave energy balance, nonnegativity, & exact O(Δθ⁴) nonlinear proximity
    ((∀ {n : ℕ} (I γ : Fin n → ℝ) (K : Fin n → Fin n → ℝ),
        (∀ i j, K i j = K j i) →
        ∀ (θ ω : ℝ → Fin n → ℝ) (t : ℝ),
          (∀ i, HasDerivAt (fun s => θ s i) (ω t i) t) →
          (∀ i, HasDerivAt (fun s => I i * ω s i)
            (-γ i * ω t i + ∑ j : Fin n, K i j * (θ t j - θ t i)) t) →
          HasDerivAt (fun s => linearLatticeWaveEnergy I K (θ s) (ω s))
            (- ∑ i : Fin n, γ i * (ω t i) ^ 2) t) ∧
     (∀ {n : ℕ} (I : Fin n → ℝ) (K : Fin n → Fin n → ℝ) (θ ω : Fin n → ℝ),
        (∀ i, 0 ≤ I i) → (∀ i j, 0 ≤ K i j) →
        0 ≤ linearLatticeWaveEnergy I K θ ω) ∧
     (∀ {n : ℕ} (K : Fin n → Fin n → ℝ) (θ : Fin n → ℝ),
        (∀ i j, 0 ≤ K i j) →
        0 ≤ (1 / 4 : ℝ) * (∑ i : Fin n, ∑ j : Fin n, K i j * (θ j - θ i) ^ 2) -
            (1 / 2 : ℝ) * (kuramotoEnergy K (phaseToEuc θ) - kuramotoEnergy K (phaseToEuc 0)) ∧
        (1 / 4 : ℝ) * (∑ i : Fin n, ∑ j : Fin n, K i j * (θ j - θ i) ^ 2) -
            (1 / 2 : ℝ) * (kuramotoEnergy K (phaseToEuc θ) - kuramotoEnergy K (phaseToEuc 0)) ≤
          (1 / 48 : ℝ) * (∑ i : Fin n, ∑ j : Fin n, K i j * (θ j - θ i) ^ 4))) ∧
    -- (1d) Concrete n = 2 witnesses: (i) all-time harmonic wave & (ii) t = 0 tangent-line witness with nonzero sin(∓π/2) torque
    ((let I : Fin 2 → ℝ := fun _ => 1
      let γ : Fin 2 → ℝ := fun _ => 0
      let θ : ℝ → Fin 2 → ℝ := fun s i => if i = 0 then Real.cos (Real.sqrt 2 * s) else -Real.cos (Real.sqrt 2 * s)
      let ω : ℝ → Fin 2 → ℝ := fun s i => if i = 0 then -Real.sqrt 2 * Real.sin (Real.sqrt 2 * s) else Real.sqrt 2 * Real.sin (Real.sqrt 2 * s)
      ∀ t : ℝ,
        (∀ i, HasDerivAt (fun s => θ s i) (ω t i) t) ∧
        (∀ i, HasDerivAt (fun s => I i * ω s i)
          (-γ i * ω t i + ∑ j : Fin 2, offDiag2 i j * (θ t j - θ t i)) t) ∧
        HasDerivAt (fun s => linearLatticeWaveEnergy I offDiag2 (θ s) (ω s)) 0 t ∧
        linearLatticeWaveEnergy I offDiag2 (θ t) (ω t) = 2) ∧
     (let I : Fin 2 → ℝ := fun _ => 1
      let γ : Fin 2 → ℝ := fun _ => 1
      let θ : ℝ → Fin 2 → ℝ := fun s i => if i = 0 then Real.pi / 4 + s else -(Real.pi / 4) - s
      let ω : ℝ → Fin 2 → ℝ := fun s i => if i = 0 then 1 - 2 * s else -(1 - 2 * s)
      (∀ i, HasDerivAt (fun s => θ s i) (ω 0 i) 0) ∧
      (∀ i, HasDerivAt (fun s => I i * ω s i)
        (-γ i * ω 0 i + ∑ j : Fin 2, offDiag2 i j * Real.sin (θ 0 j - θ 0 i)) 0) ∧
      (∑ j : Fin 2, offDiag2 0 j * Real.sin (θ 0 j - θ 0 0) = -1) ∧
      (∑ j : Fin 2, offDiag2 1 j * Real.sin (θ 0 j - θ 0 1) = 1) ∧
      HasDerivAt (fun s => inertialKuramotoEnergy I offDiag2 (θ s) (ω s)) (-2) 0)) :=
  ⟨thm1_a, thm1_b, thm1_c, thm1_d⟩

end InertialKuramoto

/-! ## Section 2: Theorem 2 — Discrete Lattice Wave Dispersion, Subluminal Speed, & O(h²) Law (LT-39) -/

section LatticeDispersion

/-- Squared dispersion frequency `ω²(k) = (4 c² / h²) ∑_μ sin²(k_μ h / 2)` on a `d`-dimensional
cubic lattice with spacing `h` and continuum wave speed `c`. -/
def latticeOmegaSq {d : ℕ} (c h : ℝ) (k : Fin d → ℝ) : ℝ :=
  (4 * c ^ 2 / h ^ 2) * ∑ μ : Fin d, Real.sin (k μ * h / 2) ^ 2

/-- Dispersion frequency `ω(k) = √(latticeOmegaSq c h k)`. -/
def latticeOmega {d : ℕ} (c h : ℝ) (k : Fin d → ℝ) : ℝ :=
  Real.sqrt (latticeOmegaSq c h k)

/-- 1D signed positive-branch dispersion `ω₁(k) = (2 c / h) sin(k h / 2)`. -/
def latticeOmega1D (c h k : ℝ) : ℝ :=
  (2 * c / h) * Real.sin (k * h / 2)

/-- 1D lattice group velocity `v_g(k) = c cos(k h / 2)`. -/
def latticeGroupVelocity1D (c h k : ℝ) : ℝ :=
  c * Real.cos (k * h / 2)

/-- **THEOREM 2 (`.mathematics`):**
1D Discrete Lattice Wave-Equation Eigenmode Iff (Directly Linked to `latticeOmegaSq` at `d = 1`),
Posited `d`-Dim Phase-Velocity Subluminal Bound, Exact 1D Branch Identification & Group Velocity /
Brillouin-Zone Freeze, Exact Global Two-Sided `O(h²)` Lattice Dispersion Law, & Concrete
Non-Vacuity Witness (`LT-39`). -/
theorem discrete_lattice_dispersion_subluminal_speed_and_O_h2_correction :
    -- (2a) Exact 1D discrete-space wave-equation eigenmode iff (h ≠ 0), linked to latticeOmegaSq at d = 1
    (∀ (c h k ω : ℝ), h ≠ 0 →
      let u : ℝ → ℝ → ℝ := fun x' s => Real.cos (k * x' - ω * s)
      let u_t : ℝ → ℝ → ℝ := fun x' s => ω * Real.sin (k * x' - ω * s)
      (∀ x t : ℝ, HasDerivAt (fun s => u x s) (u_t x t) t) ∧
      ((∀ x t : ℝ, HasDerivAt (fun s => u_t x s)
          ((c ^ 2 / h ^ 2) * (u (x + h) t + u (x - h) t - 2 * u x t)) t) ↔
        ω ^ 2 = (4 * c ^ 2 / h ^ 2) * Real.sin (k * h / 2) ^ 2) ∧
      ((∀ x t : ℝ, HasDerivAt (fun s => u_t x s)
          ((c ^ 2 / h ^ 2) * (u (x + h) t + u (x - h) t - 2 * u x t)) t) ↔
        ω ^ 2 = latticeOmegaSq c h (fun _ : Fin 1 => k))) ∧
    -- (2b) Posited d-dim phase-velocity subluminal bound & strict phase-velocity inequality for k ≠ 0
    (∀ {d : ℕ} (c h : ℝ) (k : Fin d → ℝ), 0 < c → 0 < h →
      0 ≤ latticeOmegaSq c h k ∧
      latticeOmegaSq c h k ≤ c ^ 2 * ∑ μ : Fin d, (k μ) ^ 2 ∧
      latticeOmega c h k ≤ c * Real.sqrt (∑ μ : Fin d, (k μ) ^ 2) ∧
      ((∃ μ : Fin d, k μ ≠ 0) → latticeOmegaSq c h k < c ^ 2 * ∑ μ : Fin d, (k μ) ^ 2)) ∧
    -- (2c) Exact 1D branch identification with latticeOmegaSq/latticeOmega at d = 1, 1D group velocity, |v_g| ≤ c, v_g(0) = c, & zone-boundary freeze
    (∀ (c h k : ℝ), 0 < c → 0 < h →
      (latticeOmega1D c h k) ^ 2 = latticeOmegaSq c h (fun _ : Fin 1 => k) ∧
      |latticeOmega1D c h k| = latticeOmega c h (fun _ : Fin 1 => k) ∧
      HasDerivAt (latticeOmega1D c h) (latticeGroupVelocity1D c h k) k ∧
      |latticeGroupVelocity1D c h k| ≤ c ∧
      latticeGroupVelocity1D c h 0 = c ∧
      latticeGroupVelocity1D c h (Real.pi / h) = 0) ∧
    -- (2d) Exact global two-sided O(h²) lattice Lorentz-violation dispersion bounds
    (∀ {d : ℕ} (c h : ℝ) (k : Fin d → ℝ), 0 < c → 0 < h →
      c ^ 2 * (∑ μ : Fin d, (k μ) ^ 2) - (c ^ 2 * h ^ 2 / 12) * (∑ μ : Fin d, (k μ) ^ 4) ≤
        latticeOmegaSq c h k ∧
      latticeOmegaSq c h k ≤
        c ^ 2 * (∑ μ : Fin d, (k μ) ^ 2) - (c ^ 2 * h ^ 2 / 12) * (∑ μ : Fin d, (k μ) ^ 4) +
          (c ^ 2 * h ^ 4 / 360) * (∑ μ : Fin d, (k μ) ^ 6) ∧
      0 ≤ c ^ 2 * (∑ μ : Fin d, (k μ) ^ 2) - latticeOmegaSq c h k ∧
      c ^ 2 * (∑ μ : Fin d, (k μ) ^ 2) - latticeOmegaSq c h k ≤
        (c ^ 2 * h ^ 2 / 12) * (∑ μ : Fin d, (k μ) ^ 4)) ∧
    -- (2e) Concrete non-vacuity witness (d = 1, c = 1, h = 1, k = π, ω = 2)
    (let k : Fin 1 → ℝ := fun _ => Real.pi
     latticeOmegaSq 1 1 k = 4 ∧
     latticeOmega 1 1 k = 2 ∧
     latticeOmegaSq 1 1 k < (1 : ℝ) ^ 2 * ∑ μ : Fin 1, (k μ) ^ 2 ∧
     latticeGroupVelocity1D 1 1 Real.pi = 0 ∧
     (∀ x t : ℝ,
       HasDerivAt (fun s => (2 : ℝ) * Real.sin (Real.pi * x - 2 * s))
         ((1 : ℝ) ^ 2 / 1 ^ 2 *
           (Real.cos (Real.pi * (x + 1) - 2 * t) + Real.cos (Real.pi * (x - 1) - 2 * t) -
             2 * Real.cos (Real.pi * x - 2 * t))) t)) := by
  have h2a : ∀ (c h k ω : ℝ), h ≠ 0 →
      let u : ℝ → ℝ → ℝ := fun x' s => Real.cos (k * x' - ω * s)
      let u_t : ℝ → ℝ → ℝ := fun x' s => ω * Real.sin (k * x' - ω * s)
      (∀ x t : ℝ, HasDerivAt (fun s => u x s) (u_t x t) t) ∧
      ((∀ x t : ℝ, HasDerivAt (fun s => u_t x s)
          ((c ^ 2 / h ^ 2) * (u (x + h) t + u (x - h) t - 2 * u x t)) t) ↔
        ω ^ 2 = (4 * c ^ 2 / h ^ 2) * Real.sin (k * h / 2) ^ 2) ∧
      ((∀ x t : ℝ, HasDerivAt (fun s => u_t x s)
          ((c ^ 2 / h ^ 2) * (u (x + h) t + u (x - h) t - 2 * u x t)) t) ↔
        ω ^ 2 = latticeOmegaSq c h (fun _ : Fin 1 => k)) := by
    intro c h k ω hh
    dsimp only
    have hd1 : ∀ x t : ℝ, HasDerivAt (fun s => Real.cos (k * x - ω * s))
        (ω * Real.sin (k * x - ω * t)) t := by
      intro x t
      have harg : HasDerivAt (fun s => k * x - ω * s) (-ω) t := by
        have hmul : HasDerivAt (fun s : ℝ => ω * s) ω t := by
          simpa using (hasDerivAt_id t).const_mul ω
        convert (hasDerivAt_const t (k * x)).fun_sub hmul using 1; ring
      convert harg.cos using 1; ring
    have hd2 : ∀ x t : ℝ, HasDerivAt (fun s => ω * Real.sin (k * x - ω * s))
        (-(ω ^ 2) * Real.cos (k * x - ω * t)) t := by
      intro x t
      have harg : HasDerivAt (fun s => k * x - ω * s) (-ω) t := by
        have hmul : HasDerivAt (fun s : ℝ => ω * s) ω t := by
          simpa using (hasDerivAt_id t).const_mul ω
        convert (hasDerivAt_const t (k * x)).fun_sub hmul using 1; ring
      convert (harg.sin).const_mul ω using 1; ring
    have hlap : ∀ x t : ℝ,
        (c ^ 2 / h ^ 2) *
          (Real.cos (k * (x + h) - ω * t) + Real.cos (k * (x - h) - ω * t) -
            2 * Real.cos (k * x - ω * t)) =
        -((4 * c ^ 2 / h ^ 2) * Real.sin (k * h / 2) ^ 2) * Real.cos (k * x - ω * t) := by
      intro x t
      set α := k * x - ω * t
      have hp : k * (x + h) - ω * t = α + k * h := by simp only [α]; ring
      have hm : k * (x - h) - ω * t = α - k * h := by simp only [α]; ring
      rw [hp, hm, Real.cos_add α (k * h), Real.cos_sub α (k * h)]
      have hcos2 : Real.cos (k * h) = 1 - 2 * Real.sin (k * h / 2) ^ 2 := by
        have h2 := Real.cos_two_mul (k * h / 2)
        have hpyth := Real.sin_sq_add_cos_sq (k * h / 2)
        have hmul : 2 * (k * h / 2) = k * h := by ring
        rw [hmul] at h2
        linarith
      rw [hcos2]
      have h1 : Real.cos α * (1 - 2 * Real.sin (k * h / 2) ^ 2) - Real.sin α * Real.sin (k * h) +
          (Real.cos α * (1 - 2 * Real.sin (k * h / 2) ^ 2) + Real.sin α * Real.sin (k * h)) -
          2 * Real.cos α = -(4 * Real.sin (k * h / 2) ^ 2) * Real.cos α := by ring
      rw [h1]
      field_simp [hh]
    have hiff :
        (∀ x t : ℝ, HasDerivAt (fun s => ω * Real.sin (k * x - ω * s))
            ((c ^ 2 / h ^ 2) * (Real.cos (k * (x + h) - ω * t) + Real.cos (k * (x - h) - ω * t) -
              2 * Real.cos (k * x - ω * t))) t) ↔
          ω ^ 2 = (4 * c ^ 2 / h ^ 2) * Real.sin (k * h / 2) ^ 2 := by
      constructor
      · intro hpde
        have heq := (hpde 0 0).unique (hd2 0 0)
        rw [hlap 0 0] at heq
        simp only [mul_zero, sub_zero, Real.cos_zero, mul_one] at heq
        linarith
      · intro hdisp x t
        rw [hlap x t, ← hdisp]
        exact hd2 x t
    have h1d_eq : latticeOmegaSq c h (fun _ : Fin 1 => k) =
        (4 * c ^ 2 / h ^ 2) * Real.sin (k * h / 2) ^ 2 := by
      unfold latticeOmegaSq
      simp only [Fin.sum_univ_one]
    exact ⟨hd1, hiff, by rw [h1d_eq]; exact hiff⟩
  have h2b : ∀ {d : ℕ} (c h : ℝ) (k : Fin d → ℝ), 0 < c → 0 < h →
      0 ≤ latticeOmegaSq c h k ∧
      latticeOmegaSq c h k ≤ c ^ 2 * ∑ μ : Fin d, (k μ) ^ 2 ∧
      latticeOmega c h k ≤ c * Real.sqrt (∑ μ : Fin d, (k μ) ^ 2) ∧
      ((∃ μ : Fin d, k μ ≠ 0) → latticeOmegaSq c h k < c ^ 2 * ∑ μ : Fin d, (k μ) ^ 2) := by
    intro d c h k hc hh
    have hcoeff_nn : 0 ≤ 4 * c ^ 2 / h ^ 2 := by positivity
    have hnn : 0 ≤ latticeOmegaSq c h k :=
      mul_nonneg hcoeff_nn (Finset.sum_nonneg fun μ _ => sq_nonneg _)
    have hle : latticeOmegaSq c h k ≤ c ^ 2 * ∑ μ : Fin d, (k μ) ^ 2 := by
      unfold latticeOmegaSq
      have hsum : ∑ μ : Fin d, Real.sin (k μ * h / 2) ^ 2 ≤
          ∑ μ : Fin d, (k μ * h / 2) ^ 2 :=
        Finset.sum_le_sum fun μ _ => sin_sq_le_sq (k μ * h / 2)
      have h1 := mul_le_mul_of_nonneg_left hsum hcoeff_nn
      have hrhs : (4 * c ^ 2 / h ^ 2) * ∑ μ : Fin d, (k μ * h / 2) ^ 2 =
          c ^ 2 * ∑ μ : Fin d, (k μ) ^ 2 := by
        rw [Finset.mul_sum, Finset.mul_sum]
        refine Finset.sum_congr rfl fun μ _ => ?_
        field_simp [hh.ne']; ring
      linarith
    have hsqrt : latticeOmega c h k ≤ c * Real.sqrt (∑ μ : Fin d, (k μ) ^ 2) := by
      unfold latticeOmega
      have hrhs : c * Real.sqrt (∑ μ : Fin d, (k μ) ^ 2) =
          Real.sqrt (c ^ 2 * ∑ μ : Fin d, (k μ) ^ 2) := by
        rw [Real.sqrt_mul (sq_nonneg c), Real.sqrt_sq hc.le]
      rw [hrhs]
      exact Real.sqrt_le_sqrt hle
    refine ⟨hnn, hle, hsqrt, ?_⟩
    rintro ⟨μ₀, hμ₀⟩
    unfold latticeOmegaSq
    have hcoeff_pos : 0 < 4 * c ^ 2 / h ^ 2 := by positivity
    have harg_ne : k μ₀ * h / 2 ≠ 0 := by
      have : k μ₀ * h ≠ 0 := mul_ne_zero hμ₀ hh.ne'
      exact div_ne_zero this (by norm_num)
    have hsum_lt : ∑ μ : Fin d, Real.sin (k μ * h / 2) ^ 2 <
        ∑ μ : Fin d, (k μ * h / 2) ^ 2 :=
      Finset.sum_lt_sum (fun μ _ => sin_sq_le_sq (k μ * h / 2))
        ⟨μ₀, Finset.mem_univ μ₀, sin_sq_lt_sq_of_ne_zero harg_ne⟩
    have hlt := mul_lt_mul_of_pos_left hsum_lt hcoeff_pos
    have hrhs : (4 * c ^ 2 / h ^ 2) * ∑ μ : Fin d, (k μ * h / 2) ^ 2 =
        c ^ 2 * ∑ μ : Fin d, (k μ) ^ 2 := by
      rw [Finset.mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun μ _ => ?_
      field_simp [hh.ne']; ring
    linarith
  refine ⟨h2a, h2b, ?_, ?_, ?_⟩
  · intro c h k hc hh
    have hsq1d : (latticeOmega1D c h k) ^ 2 = latticeOmegaSq c h (fun _ : Fin 1 => k) := by
      unfold latticeOmega1D latticeOmegaSq
      simp only [Fin.sum_univ_one]
      field_simp [hh.ne']
      ring
    have habs1d : |latticeOmega1D c h k| = latticeOmega c h (fun _ : Fin 1 => k) := by
      unfold latticeOmega
      rw [← hsq1d, Real.sqrt_sq_eq_abs]
    refine ⟨hsq1d, habs1d, ?_, ?_, ?_, ?_⟩
    · unfold latticeOmega1D latticeGroupVelocity1D
      have harg : HasDerivAt (fun k' : ℝ => k' * h / 2) (h / 2) k := by
        simpa using ((hasDerivAt_id k).mul_const h).div_const 2
      have hd := (harg.sin).const_mul (2 * c / h)
      convert hd using 1
      field_simp [hh.ne']
    · unfold latticeGroupVelocity1D
      rw [abs_mul, abs_of_pos hc]
      calc c * |Real.cos (k * h / 2)| ≤ c * 1 :=
            mul_le_mul_of_nonneg_left (Real.abs_cos_le_one _) hc.le
        _ = c := mul_one c
    · unfold latticeGroupVelocity1D; simp
    · unfold latticeGroupVelocity1D
      have harg : Real.pi / h * h / 2 = Real.pi / 2 := by field_simp [hh.ne']
      rw [harg, Real.cos_pi_div_two, mul_zero]
  · intro d c h k hc hh
    have hcoeff_nn : 0 ≤ 4 * c ^ 2 / h ^ 2 := by positivity
    have hlo_sum :
        ∑ μ : Fin d, ((k μ * h / 2) ^ 2 - (k μ * h / 2) ^ 4 / 3) ≤
          ∑ μ : Fin d, Real.sin (k μ * h / 2) ^ 2 :=
      Finset.sum_le_sum fun μ _ => (sin_sq_two_sided (k μ * h / 2)).1
    have hhi_sum :
        ∑ μ : Fin d, Real.sin (k μ * h / 2) ^ 2 ≤
          ∑ μ : Fin d, ((k μ * h / 2) ^ 2 - (k μ * h / 2) ^ 4 / 3 + 2 * (k μ * h / 2) ^ 6 / 45) :=
      Finset.sum_le_sum fun μ _ => (sin_sq_two_sided (k μ * h / 2)).2
    have hlo_eq :
        (4 * c ^ 2 / h ^ 2) * ∑ μ : Fin d, ((k μ * h / 2) ^ 2 - (k μ * h / 2) ^ 4 / 3) =
          c ^ 2 * (∑ μ : Fin d, (k μ) ^ 2) - (c ^ 2 * h ^ 2 / 12) * (∑ μ : Fin d, (k μ) ^ 4) := by
      rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun μ _ => ?_
      field_simp [hh.ne']; ring
    have hhi_eq :
        (4 * c ^ 2 / h ^ 2) *
            ∑ μ : Fin d, ((k μ * h / 2) ^ 2 - (k μ * h / 2) ^ 4 / 3 + 2 * (k μ * h / 2) ^ 6 / 45) =
          c ^ 2 * (∑ μ : Fin d, (k μ) ^ 2) - (c ^ 2 * h ^ 2 / 12) * (∑ μ : Fin d, (k μ) ^ 4) +
            (c ^ 2 * h ^ 4 / 360) * (∑ μ : Fin d, (k μ) ^ 6) := by
      rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum, Finset.mul_sum,
          ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun μ _ => ?_
      field_simp [hh.ne']; ring
    have hlo := mul_le_mul_of_nonneg_left hlo_sum hcoeff_nn
    have hhi := mul_le_mul_of_nonneg_left hhi_sum hcoeff_nn
    have hsub_nn : 0 ≤ c ^ 2 * (∑ μ : Fin d, (k μ) ^ 2) - latticeOmegaSq c h k :=
      sub_nonneg.mpr (h2b c h k hc hh).2.1
    unfold latticeOmegaSq
    rw [hlo_eq] at hlo
    rw [hhi_eq] at hhi
    exact ⟨hlo, hhi, hsub_nn, by linarith⟩
  · -- (2e) Concrete non-vacuity witness
    dsimp only
    have hsq : latticeOmegaSq 1 1 (fun _ : Fin 1 => Real.pi) = 4 := by
      unfold latticeOmegaSq
      simp [Real.sin_pi_div_two]
    have hom : latticeOmega 1 1 (fun _ : Fin 1 => Real.pi) = 2 := by
      unfold latticeOmega
      rw [hsq]
      norm_num
    have hstrict :
        latticeOmegaSq 1 1 (fun _ : Fin 1 => Real.pi) <
          (1 : ℝ) ^ 2 * ∑ μ : Fin 1, (Real.pi) ^ 2 :=
      (h2b 1 1 (fun _ : Fin 1 => Real.pi) zero_lt_one zero_lt_one).2.2.2 ⟨0, Real.pi_ne_zero⟩
    have hvg : latticeGroupVelocity1D 1 1 Real.pi = 0 := by
      unfold latticeGroupVelocity1D
      simp [Real.cos_pi_div_two]
    have hpde := ((h2a 1 1 Real.pi 2 one_ne_zero).2.1).mpr (by simp [Real.sin_pi_div_two]; norm_num)
    exact ⟨hsq, hom, hstrict, hvg, hpde⟩

end LatticeDispersion

/-! ## Section 3: Theorem 3 — Flat Minkowski Metric, Collinear Lorentz Boosts, & Algebraic d'Alembertian Invariance (LT-39) -/

section MinkowskiLorentz

/-- Flat `(1 + (d + 1))`-dimensional Minkowski metric `η(c) = diag(-c², 1, ..., 1)` on `Fin (d + 2)`. -/
def minkowskiMetric (c : ℝ) (d : ℕ) : Matrix (Fin (d + 2)) (Fin (d + 2)) ℝ :=
  Matrix.diagonal fun i => if i = 0 then -(c ^ 2) else 1

/-- Inverse Minkowski metric `η⁻¹(c) = diag(-1/c², 1, ..., 1)` on `Fin (d + 2)`. -/
def minkowskiInvMetric (c : ℝ) (d : ℕ) : Matrix (Fin (d + 2)) (Fin (d + 2)) ℝ :=
  Matrix.diagonal fun i => if i = 0 then -(1 / c ^ 2) else 1

/-- Minkowski spacetime quadratic interval `xᵀ η(c) x = -c² x₀² + ∑_{i ≥ 1} xᵢ²`. -/
def minkowskiInterval {d : ℕ} (c : ℝ) (x : Fin (d + 2) → ℝ) : ℝ :=
  ∑ i : Fin (d + 2), (if i = 0 then -(c ^ 2) else 1) * (x i) ^ 2

/-- Euclidean positive-definite comparison quadratic form `+c² x₀² + ∑_{i ≥ 1} xᵢ²`. -/
def euclideanInterval {d : ℕ} (c : ℝ) (x : Fin (d + 2) → ℝ) : ℝ :=
  ∑ i : Fin (d + 2), (if i = 0 then c ^ 2 else 1) * (x i) ^ 2

/-- Relativistic Lorentz factor `γ(c, v) = (√(1 - (v/c)²))⁻¹`. -/
def lorentzGamma (c v : ℝ) : ℝ :=
  (Real.sqrt (1 - (v / c) ^ 2))⁻¹

/-- Relativistic velocity addition `v₁ ⊕ v₂ = (v₁ + v₂) / (1 + v₁ v₂ / c²)`. -/
def relativisticVelAdd (c v₁ v₂ : ℝ) : ℝ :=
  (v₁ + v₂) / (1 + v₁ * v₂ / c ^ 2)

/-- Lorentz boost matrix `Λ(c, v)` along spatial axis `1` in `(1 + (d + 1))` dimensions:
`t' = γ (t - v x₁ / c²)`, `x₁' = γ (x₁ - v t)`, `x_⊥' = x_⊥`. -/
def lorentzBoost (c v : ℝ) (d : ℕ) : Matrix (Fin (d + 2)) (Fin (d + 2)) ℝ :=
  Matrix.of fun i j =>
    if i = 0 ∧ j = 0 then lorentzGamma c v
    else if i = 0 ∧ j = 1 then -(lorentzGamma c v * v / c ^ 2)
    else if i = 1 ∧ j = 0 then -(lorentzGamma c v * v)
    else if i = 1 ∧ j = 1 then lorentzGamma c v
    else if i = j then 1
    else 0

/-- Wave energy density `T⁰⁰ = (ρ_I/2) u_t² + (ν/2) u_x²` (`+` sign, positive-definite). -/
def waveEnergyDensity (ρ_I ν u_t u_x : ℝ) : ℝ :=
  (ρ_I / 2) * u_t ^ 2 + (ν / 2) * u_x ^ 2

/-- Wave Lagrangian density `L = (ρ_I/2) u_t² - (ν/2) u_x²` (`-` sign, Lorentz-invariant). -/
def waveLagrangianDensity (ρ_I ν u_t u_x : ℝ) : ℝ :=
  (ρ_I / 2) * u_t ^ 2 - (ν / 2) * u_x ^ 2

private lemma fin_zero_ne_one (d : ℕ) : (0 : Fin (d + 2)) ≠ (1 : Fin (d + 2)) := by
  intro h
  have := congr_arg Fin.val h
  simp at this

private lemma fin_one_ne_zero (d : ℕ) : (1 : Fin (d + 2)) ≠ (0 : Fin (d + 2)) :=
  (fin_zero_ne_one d).symm

/-- Split a sum over `Fin (d + 2)` into `k = 0`, `k = 1`, and the transverse remainder `k ∉ {0, 1}`. -/
private lemma sum_fin_add_two {d : ℕ} (f : Fin (d + 2) → ℝ) :
    ∑ k : Fin (d + 2), f k =
      f 0 + f 1 + ∑ k ∈ ((Finset.univ : Finset (Fin (d + 2))).erase 0).erase 1, f k := by
  have h1 : (1 : Fin (d + 2)) ∈ (Finset.univ : Finset (Fin (d + 2))).erase 0 :=
    Finset.mem_erase.mpr ⟨fin_one_ne_zero d, Finset.mem_univ 1⟩
  have h0 : (0 : Fin (d + 2)) ∈ (Finset.univ : Finset (Fin (d + 2))) := Finset.mem_univ 0
  have s0 := Finset.add_sum_erase (Finset.univ : Finset (Fin (d + 2))) f h0
  have s1 := Finset.add_sum_erase ((Finset.univ : Finset (Fin (d + 2))).erase 0) f h1
  linarith

private lemma one_sub_beta_sq_pos {c v : ℝ} (hc : 0 < c) (hv : |v| < c) :
    0 < 1 - (v / c) ^ 2 := by
  have h1 : |v / c| < 1 := by
    rw [abs_div, abs_of_pos hc]
    exact (div_lt_one hc).mpr hv
  have h2 : (v / c) ^ 2 < 1 := by
    have := sq_abs (v / c)
    nlinarith [abs_nonneg (v / c)]
  linarith

private lemma lorentzGamma_pos {c v : ℝ} (hc : 0 < c) (hv : |v| < c) :
    0 < lorentzGamma c v := by
  unfold lorentzGamma
  exact inv_pos.mpr (Real.sqrt_pos.mpr (one_sub_beta_sq_pos hc hv))

private lemma lorentzGamma_sq_mul {c v : ℝ} (hc : 0 < c) (hv : |v| < c) :
    lorentzGamma c v ^ 2 * (1 - (v / c) ^ 2) = 1 := by
  have hpos := one_sub_beta_sq_pos hc hv
  unfold lorentzGamma
  rw [inv_pow, Real.sq_sqrt hpos.le]
  exact inv_mul_cancel₀ hpos.ne'

private lemma minkowski_metric_mul_inv (c : ℝ) (d : ℕ) (hc : c ≠ 0) :
    minkowskiMetric c d * minkowskiInvMetric c d = 1 := by
  unfold minkowskiMetric minkowskiInvMetric
  rw [Matrix.diagonal_mul_diagonal]
  ext i j
  by_cases hij : i = j
  · subst hij
    by_cases hi : i = 0
    · simp [hi]; field_simp [hc]
    · simp [hi]
  · simp [hij]

private lemma lorentzBoost_isometry_eta {c v : ℝ} (d : ℕ) (hc : 0 < c) (hv : |v| < c) :
    (lorentzBoost c v d)ᵀ * minkowskiMetric c d * lorentzBoost c v d = minkowskiMetric c d := by
  have hγ := lorentzGamma_sq_mul hc hv
  have h01 := fin_zero_ne_one d
  have h10 := fin_one_ne_zero d
  have hc0 : c ≠ 0 := hc.ne'
  ext i j
  rw [Matrix.mul_apply]
  simp only [minkowskiMetric, Matrix.mul_diagonal, Matrix.transpose_apply, Matrix.diagonal_apply]
  rw [sum_fin_add_two]
  have hrem_trans : ∀ k ∈ ((Finset.univ : Finset (Fin (d + 2))).erase 0).erase 1,
      lorentzBoost c v d k i * (if k = 0 then -(c ^ 2) else 1) * lorentzBoost c v d k j =
        if k = i ∧ k = j then 1 else 0 := by
    intro k hk
    have hk1 : k ≠ 1 := (Finset.mem_erase.mp hk).1
    have hk0 : k ≠ 0 := (Finset.mem_erase.mp (Finset.mem_erase.mp hk).2).1
    simp only [lorentzBoost, Matrix.of_apply, hk0, hk1, false_and, ↓reduceIte]
    by_cases hki : k = i <;> by_cases hkj : k = j <;> simp [hki, hkj]
  rw [Finset.sum_congr rfl hrem_trans]
  by_cases hi0 : i = 0
  · subst hi0
    have hsum0 : ∑ k ∈ ((Finset.univ : Finset (Fin (d + 2))).erase 0).erase 1,
        (if k = 0 ∧ k = j then (1 : ℝ) else 0) = 0 :=
      Finset.sum_eq_zero fun k hk => by
        have hk0 : k ≠ 0 := (Finset.mem_erase.mp (Finset.mem_erase.mp hk).2).1
        simp [hk0]
    rw [hsum0, add_zero]
    by_cases hj0 : j = 0
    · subst hj0
      simp only [lorentzBoost, Matrix.of_apply, ↓reduceIte, h10, false_and, and_false, h01, true_and]
      have hγ' : lorentzGamma c v ^ 2 * (c ^ 2 - v ^ 2) = c ^ 2 := by
        have : 1 - (v / c) ^ 2 = (c ^ 2 - v ^ 2) / c ^ 2 := by field_simp [hc0]
        rw [this] at hγ
        field_simp [hc0] at hγ ⊢
        linarith
      nlinarith
    · by_cases hj1 : j = 1
      · subst hj1
        simp only [lorentzBoost, Matrix.of_apply, ↓reduceIte, h01, h10, false_and, and_false, true_and]
        field_simp [hc0]; ring
      · simp only [lorentzBoost, Matrix.of_apply, ↓reduceIte, hj0, hj1, h01, h10,
          false_and, and_false, true_and, Ne.symm hj0, Ne.symm hj1]
        ring
  · by_cases hi1 : i = 1
    · subst hi1
      have hsum0 : ∑ k ∈ ((Finset.univ : Finset (Fin (d + 2))).erase 0).erase 1,
          (if k = 1 ∧ k = j then (1 : ℝ) else 0) = 0 :=
        Finset.sum_eq_zero fun k hk => by
          have hk1 : k ≠ 1 := (Finset.mem_erase.mp hk).1
          simp [hk1]
      rw [hsum0, add_zero]
      by_cases hj0 : j = 0
      · subst hj0
        simp only [lorentzBoost, Matrix.of_apply, ↓reduceIte, h01, h10, false_and, and_false, true_and]
        field_simp [hc0]; ring
      · by_cases hj1 : j = 1
        · subst hj1
          simp only [lorentzBoost, Matrix.of_apply, ↓reduceIte, h10, false_and, and_false, true_and]
          have hγ' : lorentzGamma c v ^ 2 * (c ^ 2 - v ^ 2) = c ^ 2 := by
            have : 1 - (v / c) ^ 2 = (c ^ 2 - v ^ 2) / c ^ 2 := by field_simp [hc0]
            rw [this] at hγ
            field_simp [hc0] at hγ ⊢
            linarith
          field_simp [hc0]; nlinarith
        · simp only [lorentzBoost, Matrix.of_apply, ↓reduceIte, hj0, hj1, h01, h10,
            false_and, and_false, true_and, Ne.symm hj0, Ne.symm hj1]
          ring
    · have h0term : lorentzBoost c v d 0 i * (if (0 : Fin (d + 2)) = 0 then -(c ^ 2) else 1) * lorentzBoost c v d 0 j = 0 := by
        simp [lorentzBoost, hi0, hi1, Ne.symm hi0]
      have h1term : lorentzBoost c v d 1 i * (if (1 : Fin (d + 2)) = 0 then -(c ^ 2) else 1) * lorentzBoost c v d 1 j = 0 := by
        simp [lorentzBoost, hi0, hi1, h10, Ne.symm hi1]
      rw [h0term, h1term, zero_add, zero_add]
      have hi_mem : i ∈ ((Finset.univ : Finset (Fin (d + 2))).erase 0).erase 1 :=
        Finset.mem_erase.mpr ⟨hi1, Finset.mem_erase.mpr ⟨hi0, Finset.mem_univ i⟩⟩
      by_cases hij : i = j
      · subst hij
        simp only [and_self, ↓reduceIte, hi0]
        rw [Finset.sum_ite_eq' _ i (fun _ => (1 : ℝ))]
        simp [hi_mem]
      · simp only [hij, ↓reduceIte]
        exact Finset.sum_eq_zero fun k _ => by
          by_cases hki : k = i
          · subst hki; simp [hij]
          · simp [hki]

private lemma lorentzBoost_isometry_invEta {c v : ℝ} (d : ℕ) (hc : 0 < c) (hv : |v| < c) :
    lorentzBoost c v d * minkowskiInvMetric c d * (lorentzBoost c v d)ᵀ = minkowskiInvMetric c d := by
  have hγ := lorentzGamma_sq_mul hc hv
  have h01 := fin_zero_ne_one d
  have h10 := fin_one_ne_zero d
  have hc0 : c ≠ 0 := hc.ne'
  ext i j
  rw [Matrix.mul_apply]
  simp only [minkowskiInvMetric, Matrix.mul_diagonal, Matrix.transpose_apply, Matrix.diagonal_apply]
  rw [sum_fin_add_two]
  have hrem_trans : ∀ k ∈ ((Finset.univ : Finset (Fin (d + 2))).erase 0).erase 1,
      lorentzBoost c v d i k * (if k = 0 then -(1 / c ^ 2) else 1) * lorentzBoost c v d j k =
        if i = k ∧ j = k then 1 else 0 := by
    intro k hk
    have hk1 : k ≠ 1 := (Finset.mem_erase.mp hk).1
    have hk0 : k ≠ 0 := (Finset.mem_erase.mp (Finset.mem_erase.mp hk).2).1
    simp only [lorentzBoost, Matrix.of_apply, hk0, hk1, and_false, ↓reduceIte]
    by_cases hik : i = k <;> by_cases hjk : j = k <;> simp [hik, hjk]
  rw [Finset.sum_congr rfl hrem_trans]
  by_cases hi0 : i = 0
  · subst hi0
    have hsum0 : ∑ k ∈ ((Finset.univ : Finset (Fin (d + 2))).erase 0).erase 1,
        (if 0 = k ∧ j = k then (1 : ℝ) else 0) = 0 :=
      Finset.sum_eq_zero fun k hk => by
        have hk0 : k ≠ 0 := (Finset.mem_erase.mp (Finset.mem_erase.mp hk).2).1
        simp [Ne.symm hk0]
    rw [hsum0, add_zero]
    by_cases hj0 : j = 0
    · subst hj0
      simp only [lorentzBoost, Matrix.of_apply, ↓reduceIte, h10, and_false, true_and]
      have hγ' : lorentzGamma c v ^ 2 * (c ^ 2 - v ^ 2) = c ^ 2 := by
        have : 1 - (v / c) ^ 2 = (c ^ 2 - v ^ 2) / c ^ 2 := by field_simp [hc0]
        rw [this] at hγ
        field_simp [hc0] at hγ ⊢
        linarith
      field_simp [hc0]; nlinarith
    · by_cases hj1 : j = 1
      · subst hj1
        simp only [lorentzBoost, Matrix.of_apply, ↓reduceIte, h01, h10, false_and, and_false, true_and]
        field_simp [hc0]; ring
      · simp only [lorentzBoost, Matrix.of_apply, ↓reduceIte, hj0, hj1, h01, h10,
          false_and, and_false, true_and, Ne.symm hj0]
        ring
  · by_cases hi1 : i = 1
    · subst hi1
      have hsum0 : ∑ k ∈ ((Finset.univ : Finset (Fin (d + 2))).erase 0).erase 1,
          (if 1 = k ∧ j = k then (1 : ℝ) else 0) = 0 :=
        Finset.sum_eq_zero fun k hk => by
          have hk1 : k ≠ 1 := (Finset.mem_erase.mp hk).1
          simp [Ne.symm hk1]
      rw [hsum0, add_zero]
      by_cases hj0 : j = 0
      · subst hj0
        simp only [lorentzBoost, Matrix.of_apply, ↓reduceIte, h01, h10, false_and, and_false, true_and]
        field_simp [hc0]; ring
      · by_cases hj1 : j = 1
        · subst hj1
          simp only [lorentzBoost, Matrix.of_apply, ↓reduceIte, h10, false_and, and_false, true_and]
          have hγ' : lorentzGamma c v ^ 2 * (c ^ 2 - v ^ 2) = c ^ 2 := by
            have : 1 - (v / c) ^ 2 = (c ^ 2 - v ^ 2) / c ^ 2 := by field_simp [hc0]
            rw [this] at hγ
            field_simp [hc0] at hγ ⊢
            linarith
          field_simp [hc0]; nlinarith
        · simp only [lorentzBoost, Matrix.of_apply, ↓reduceIte, hj0, hj1, h01, h10,
            false_and, and_false, true_and, Ne.symm hj1]
          ring
    · have h0term : lorentzBoost c v d i 0 * (if (0 : Fin (d + 2)) = 0 then -(1 / c ^ 2) else 1) * lorentzBoost c v d j 0 = 0 := by
        simp [lorentzBoost, hi0, hi1]
      have h1term : lorentzBoost c v d i 1 * (if (1 : Fin (d + 2)) = 0 then -(1 / c ^ 2) else 1) * lorentzBoost c v d j 1 = 0 := by
        simp [lorentzBoost, hi0, hi1, h10]
      rw [h0term, h1term, zero_add, zero_add]
      have hi_mem : i ∈ ((Finset.univ : Finset (Fin (d + 2))).erase 0).erase 1 :=
        Finset.mem_erase.mpr ⟨hi1, Finset.mem_erase.mpr ⟨hi0, Finset.mem_univ i⟩⟩
      by_cases hij : i = j
      · subst hij
        simp only [and_self, ↓reduceIte, hi0]
        have hEq : (fun k : Fin (d + 2) => if i = k then (1 : ℝ) else 0) =
            fun k => if k = i then 1 else 0 := by ext k; by_cases h : i = k <;> simp [h, eq_comm]
        rw [hEq, Finset.sum_ite_eq' _ i (fun _ => (1 : ℝ))]
        simp [hi_mem]
      · simp only [hij, ↓reduceIte]
        exact Finset.sum_eq_zero fun k _ => by
          by_cases hik : i = k
          · subst hik; simp [Ne.symm hij]
          · simp [hik]

private lemma relativisticVelAdd_subluminal {c v₁ v₂ : ℝ} (hc : 0 < c)
    (hv₁ : |v₁| < c) (hv₂ : |v₂| < c) :
    0 < 1 + v₁ * v₂ / c ^ 2 ∧ |relativisticVelAdd c v₁ v₂| < c := by
  have hc0 : c ≠ 0 := hc.ne'
  have h1 := abs_lt.mp hv₁
  have h2 := abs_lt.mp hv₂
  have hprod_lt : |v₁ * v₂| < c ^ 2 := by
    rw [abs_mul]
    nlinarith [abs_nonneg v₁, abs_nonneg v₂]
  have hden_pos : 0 < 1 + v₁ * v₂ / c ^ 2 := by
    have hlt : -(c ^ 2) < v₁ * v₂ := (abs_lt.mp hprod_lt).1
    have hdiv : -1 < v₁ * v₂ / c ^ 2 := by
      rw [lt_div_iff₀ (sq_pos_of_pos hc)]
      linarith
    linarith
  refine ⟨hden_pos, ?_⟩
  unfold relativisticVelAdd
  rw [abs_div, abs_of_pos hden_pos, div_lt_iff₀ hden_pos, abs_lt]
  have hp1 : 0 < (c - v₁) * (c - v₂) := mul_pos (by linarith) (by linarith)
  have hp2 : 0 < (c + v₁) * (c + v₂) := mul_pos (by linarith) (by linarith)
  have hmul : c * (1 + v₁ * v₂ / c ^ 2) = c + v₁ * v₂ / c := by field_simp [hc0]
  rw [hmul]
  constructor
  · have : -(c ^ 2 + v₁ * v₂) < c * (v₁ + v₂) := by nlinarith
    have hdiv : -(c ^ 2 + v₁ * v₂) / c < v₁ + v₂ := by
      rw [div_lt_iff₀ hc]; linarith
    have heq : -(c ^ 2 + v₁ * v₂) / c = -(c + v₁ * v₂ / c) := by field_simp [hc0]
    linarith
  · have : c * (v₁ + v₂) < c ^ 2 + v₁ * v₂ := by nlinarith
    have hdiv : v₁ + v₂ < (c ^ 2 + v₁ * v₂) / c := by
      rw [lt_div_iff₀ hc]; linarith
    have heq : (c ^ 2 + v₁ * v₂) / c = c + v₁ * v₂ / c := by field_simp [hc0]
    linarith

private lemma lorentzGamma_velAdd {c v₁ v₂ : ℝ} (hc : 0 < c) (hv₁ : |v₁| < c) (hv₂ : |v₂| < c) :
    lorentzGamma c (relativisticVelAdd c v₁ v₂) =
      lorentzGamma c v₁ * lorentzGamma c v₂ * (1 + v₁ * v₂ / c ^ 2) := by
  have hc0 : c ≠ 0 := hc.ne'
  have ⟨hden_pos, _⟩ := relativisticVelAdd_subluminal hc hv₁ hv₂
  have hb1 := one_sub_beta_sq_pos hc hv₁
  have hb2 := one_sub_beta_sq_pos hc hv₂
  have hden2 : c ^ 2 + v₁ * v₂ ≠ 0 := by
    have hmul : c ^ 2 * (1 + v₁ * v₂ / c ^ 2) = c ^ 2 + v₁ * v₂ := by field_simp [hc0]
    rw [← hmul]
    exact mul_ne_zero (pow_ne_zero 2 hc0) hden_pos.ne'
  have hident :
      1 - (relativisticVelAdd c v₁ v₂ / c) ^ 2 =
        (1 - (v₁ / c) ^ 2) * (1 - (v₂ / c) ^ 2) / (1 + v₁ * v₂ / c ^ 2) ^ 2 := by
    unfold relativisticVelAdd
    have hrewrite : (v₁ + v₂) / (1 + v₁ * v₂ / c ^ 2) / c = c * (v₁ + v₂) / (c ^ 2 + v₁ * v₂) := by
      field_simp [hc0, hden_pos.ne', hden2]
    have hrewrite2 : (1 + v₁ * v₂ / c ^ 2) = (c ^ 2 + v₁ * v₂) / c ^ 2 := by field_simp [hc0]
    rw [hrewrite, hrewrite2]
    field_simp [hc0, hden2]
    ring
  unfold lorentzGamma
  rw [hident, Real.sqrt_div (mul_nonneg hb1.le hb2.le), Real.sqrt_mul hb1.le,
    Real.sqrt_sq hden_pos.le]
  have hs1 : Real.sqrt (1 - (v₁ / c) ^ 2) ≠ 0 := (Real.sqrt_pos.mpr hb1).ne'
  have hs2 : Real.sqrt (1 - (v₂ / c) ^ 2) ≠ 0 := (Real.sqrt_pos.mpr hb2).ne'
  field_simp [hs1, hs2, hden_pos.ne']

private lemma lorentzBoost_mul {c v₁ v₂ : ℝ} (d : ℕ) (hc : 0 < c)
    (hv₁ : |v₁| < c) (hv₂ : |v₂| < c) :
    lorentzBoost c v₁ d * lorentzBoost c v₂ d = lorentzBoost c (relativisticVelAdd c v₁ v₂) d := by
  have hc0 : c ≠ 0 := hc.ne'
  have h01 := fin_zero_ne_one d
  have h10 := fin_one_ne_zero d
  have ⟨hden_pos, _⟩ := relativisticVelAdd_subluminal hc hv₁ hv₂
  have hγ12 := lorentzGamma_velAdd hc hv₁ hv₂
  ext i j
  rw [Matrix.mul_apply, sum_fin_add_two]
  have hrem_trans : ∀ k ∈ ((Finset.univ : Finset (Fin (d + 2))).erase 0).erase 1,
      lorentzBoost c v₁ d i k * lorentzBoost c v₂ d k j = if i = k ∧ k = j then 1 else 0 := by
    intro k hk
    have hk1 : k ≠ 1 := (Finset.mem_erase.mp hk).1
    have hk0 : k ≠ 0 := (Finset.mem_erase.mp (Finset.mem_erase.mp hk).2).1
    simp only [lorentzBoost, Matrix.of_apply, hk0, hk1, false_and, and_false, ↓reduceIte]
    by_cases hik : i = k <;> by_cases hkj : k = j <;> simp [hik, hkj]
  rw [Finset.sum_congr rfl hrem_trans]
  by_cases hi0 : i = 0
  · subst hi0
    have hsum0 : ∑ k ∈ ((Finset.univ : Finset (Fin (d + 2))).erase 0).erase 1,
        (if 0 = k ∧ k = j then (1 : ℝ) else 0) = 0 :=
      Finset.sum_eq_zero fun k hk => by
        have hk0 : k ≠ 0 := (Finset.mem_erase.mp (Finset.mem_erase.mp hk).2).1
        simp [Ne.symm hk0]
    rw [hsum0, add_zero]
    by_cases hj0 : j = 0
    · subst hj0
      simp only [lorentzBoost, Matrix.of_apply, and_true, ↓reduceIte, h01, h10, and_false, hγ12]
      field_simp [hc0]
    · by_cases hj1 : j = 1
      · subst hj1
        simp only [lorentzBoost, Matrix.of_apply, and_true, ↓reduceIte, h10, and_false, hγ12]
        unfold relativisticVelAdd
        have hrel : (1 + v₁ * v₂ / c ^ 2) * ((v₁ + v₂) / (1 + v₁ * v₂ / c ^ 2)) = v₁ + v₂ :=
          mul_div_cancel₀ _ hden_pos.ne'
        have hcomb :
            lorentzGamma c v₁ * lorentzGamma c v₂ * (1 + v₁ * v₂ / c ^ 2) *
                ((v₁ + v₂) / (1 + v₁ * v₂ / c ^ 2)) / c ^ 2 =
              lorentzGamma c v₁ * lorentzGamma c v₂ * (v₁ + v₂) / c ^ 2 := by
          rw [mul_assoc (lorentzGamma c v₁ * lorentzGamma c v₂), hrel]
        rw [hcomb]; ring
      · simp [lorentzBoost, hj0, hj1, h01, h10, Ne.symm hj0, Ne.symm hj1]
  · by_cases hi1 : i = 1
    · subst hi1
      have hsum0 : ∑ k ∈ ((Finset.univ : Finset (Fin (d + 2))).erase 0).erase 1,
          (if 1 = k ∧ k = j then (1 : ℝ) else 0) = 0 :=
        Finset.sum_eq_zero fun k hk => by
          have hk1 : k ≠ 1 := (Finset.mem_erase.mp hk).1
          simp [Ne.symm hk1]
      rw [hsum0, add_zero]
      by_cases hj0 : j = 0
      · subst hj0
        simp only [lorentzBoost, Matrix.of_apply, and_true, ↓reduceIte, h01, h10, and_false, hγ12]
        unfold relativisticVelAdd
        have hrel : (1 + v₁ * v₂ / c ^ 2) * ((v₁ + v₂) / (1 + v₁ * v₂ / c ^ 2)) = v₁ + v₂ :=
          mul_div_cancel₀ _ hden_pos.ne'
        have hcomb :
            lorentzGamma c v₁ * lorentzGamma c v₂ * (1 + v₁ * v₂ / c ^ 2) *
                ((v₁ + v₂) / (1 + v₁ * v₂ / c ^ 2)) =
              lorentzGamma c v₁ * lorentzGamma c v₂ * (v₁ + v₂) := by
          rw [mul_assoc (lorentzGamma c v₁ * lorentzGamma c v₂), hrel]
        rw [hcomb]; ring
      · by_cases hj1 : j = 1
        · subst hj1
          simp only [lorentzBoost, Matrix.of_apply, and_true, ↓reduceIte, h01, h10, and_false, hγ12]
          field_simp [hc0]; ring
        · simp [lorentzBoost, hj0, hj1, h01, h10, Ne.symm hj0, Ne.symm hj1]
    · have h0term : lorentzBoost c v₁ d i 0 * lorentzBoost c v₂ d 0 j = 0 := by
        simp [lorentzBoost, hi0, hi1]
      have h1term : lorentzBoost c v₁ d i 1 * lorentzBoost c v₂ d 1 j = 0 := by
        simp [lorentzBoost, hi0, hi1, h10]
      rw [h0term, h1term, zero_add, zero_add]
      have hi_mem : i ∈ ((Finset.univ : Finset (Fin (d + 2))).erase 0).erase 1 :=
        Finset.mem_erase.mpr ⟨hi1, Finset.mem_erase.mpr ⟨hi0, Finset.mem_univ i⟩⟩
      by_cases hij : i = j
      · subst hij
        simp only [lorentzBoost, Matrix.of_apply, hi0, hi1, false_and, ↓reduceIte]
        have hEq : (fun k : Fin (d + 2) => if i = k ∧ k = i then (1 : ℝ) else 0) =
            fun k => if k = i then 1 else 0 := by ext k; by_cases h : k = i <;> simp [h]
        rw [hEq, Finset.sum_ite_eq' _ i (fun _ => (1 : ℝ))]
        simp [hi_mem]
      · simp only [lorentzBoost, Matrix.of_apply, hi0, hi1, hij, false_and, ↓reduceIte]
        exact Finset.sum_eq_zero fun k _ => by
          by_cases hik : i = k
          · subst hik; simp [hij]
          · simp [hik]

private lemma lorentzBoost_zero (c : ℝ) (d : ℕ) : lorentzBoost c 0 d = 1 := by
  have hγ0 : lorentzGamma c 0 = 1 := by unfold lorentzGamma; simp
  have h01 := fin_zero_ne_one d
  have h10 := fin_one_ne_zero d
  ext i j
  by_cases hi0 : i = 0
  · subst hi0
    by_cases hj0 : j = 0
    · subst hj0; simp [lorentzBoost, hγ0]
    · by_cases hj1 : j = 1
      · subst hj1; simp [lorentzBoost, hγ0, h01]
      · simp [lorentzBoost, hj0, hj1, Ne.symm hj0]
  · by_cases hi1 : i = 1
    · subst hi1
      by_cases hj0 : j = 0
      · subst hj0; simp [lorentzBoost, hγ0, h10]
      · by_cases hj1 : j = 1
        · subst hj1; simp [lorentzBoost, hγ0, h10]
        · simp [lorentzBoost, hj0, hj1, Ne.symm hj1]
    · simp [lorentzBoost, hi0, hi1, Matrix.one_apply]

private lemma minkowskiInterval_eq_quad {d : ℕ} (c : ℝ) (x : Fin (d + 2) → ℝ) :
    minkowskiInterval c x = dotProduct x (minkowskiMetric c d *ᵥ x) := by
  unfold minkowskiInterval minkowskiMetric dotProduct
  refine Finset.sum_congr rfl fun i _ => ?_
  simp only [Matrix.mulVec_diagonal]
  ring

private lemma minkowskiInterval_boost {d : ℕ} {c v : ℝ} (hc : 0 < c) (hv : |v| < c)
    (x : Fin (d + 2) → ℝ) :
    minkowskiInterval c (lorentzBoost c v d *ᵥ x) = minkowskiInterval c x := by
  rw [minkowskiInterval_eq_quad, minkowskiInterval_eq_quad]
  have h1 : dotProduct (lorentzBoost c v d *ᵥ x) (minkowskiMetric c d *ᵥ (lorentzBoost c v d *ᵥ x)) =
      dotProduct x (((lorentzBoost c v d)ᵀ * minkowskiMetric c d * lorentzBoost c v d) *ᵥ x) := by
    calc dotProduct (lorentzBoost c v d *ᵥ x) (minkowskiMetric c d *ᵥ (lorentzBoost c v d *ᵥ x))
        = dotProduct (x ᵥ* (lorentzBoost c v d)ᵀ) (minkowskiMetric c d *ᵥ (lorentzBoost c v d *ᵥ x)) := by
            rw [Matrix.vecMul_transpose]
      _ = dotProduct x ((lorentzBoost c v d)ᵀ *ᵥ (minkowskiMetric c d *ᵥ (lorentzBoost c v d *ᵥ x))) := by
            rw [← Matrix.dotProduct_mulVec]
      _ = dotProduct x (((lorentzBoost c v d)ᵀ * minkowskiMetric c d * lorentzBoost c v d) *ᵥ x) := by
            simp only [Matrix.mulVec_mulVec, Matrix.mul_assoc]
  rw [h1, lorentzBoost_isometry_eta d hc hv]

private lemma dalembertian_hessian_invariance {d : ℕ} {c v : ℝ} (hc : 0 < c) (hv : |v| < c)
    (H : Matrix (Fin (d + 2)) (Fin (d + 2)) ℝ) :
    Matrix.trace (minkowskiInvMetric c d * ((lorentzBoost c v d)ᵀ * H * lorentzBoost c v d)) =
      Matrix.trace (minkowskiInvMetric c d * H) := by
  calc
    Matrix.trace (minkowskiInvMetric c d * ((lorentzBoost c v d)ᵀ * H * lorentzBoost c v d))
        = Matrix.trace ((minkowskiInvMetric c d * (lorentzBoost c v d)ᵀ * H) * lorentzBoost c v d) := by
            simp only [Matrix.mul_assoc]
    _ = Matrix.trace (lorentzBoost c v d * (minkowskiInvMetric c d * (lorentzBoost c v d)ᵀ * H)) :=
          Matrix.trace_mul_comm _ _
    _ = Matrix.trace ((lorentzBoost c v d * minkowskiInvMetric c d * (lorentzBoost c v d)ᵀ) * H) := by
          simp only [Matrix.mul_assoc]
    _ = Matrix.trace (minkowskiInvMetric c d * H) := by
          rw [lorentzBoost_isometry_invEta d hc hv]

/-- **THEOREM 3 (`.mathematics`):**
Flat Minkowski Metric, Indefinite Signature vs. Euclidean Contrast, 1-Parameter Collinear
Lorentz Boost Subgroup (Axis `1`), Algebraic Hessian Congruence & 1+1D Homogeneous d'Alembert
Kernel Invariance, Positive Energy Density vs. Boost-Invariant Lagrangian, & Concrete Witnesses (`LT-39`). -/
theorem minkowski_metric_signature_lorentz_boosts_and_dalembertian_invariance :
    -- (3a) Indefinite (-, +, ..., +) signature, η η⁻¹ = 1, null witness vs. Euclidean contrast, & time dilation
    (∀ (c : ℝ) (d : ℕ), 0 < c →
      minkowskiMetric c d 0 0 = -(c ^ 2) ∧ minkowskiMetric c d 0 0 < 0 ∧
      (∀ i : Fin (d + 2), i ≠ 0 → minkowskiMetric c d i i = 1) ∧
      minkowskiMetric c d * minkowskiInvMetric c d = 1 ∧
      (∃ x : Fin (d + 2) → ℝ, x ≠ 0 ∧ minkowskiInterval c x = 0) ∧
      (∀ x : Fin (d + 2) → ℝ, 0 ≤ euclideanInterval c x ∧ (euclideanInterval c x = 0 ↔ x = 0)) ∧
      (∀ v t : ℝ, 0 < |v| → |v| < c → 0 < t →
        0 < t * Real.sqrt (1 - (v / c) ^ 2) ∧ t * Real.sqrt (1 - (v / c) ^ 2) < t)) ∧
    -- (3b) Exact (1 + (d + 1))-dim collinear axis-1 Lorentz boost subgroup, velocity barrier, identity, & Doppler
    ((∀ (c : ℝ) (d : ℕ), lorentzBoost c 0 d = 1) ∧
     (∀ (c v : ℝ) (d : ℕ), 0 < c → |v| < c →
        (lorentzBoost c v d)ᵀ * minkowskiMetric c d * lorentzBoost c v d = minkowskiMetric c d ∧
        lorentzBoost c v d * minkowskiInvMetric c d * (lorentzBoost c v d)ᵀ = minkowskiInvMetric c d ∧
        (∀ x : Fin (d + 2) → ℝ, minkowskiInterval c (lorentzBoost c v d *ᵥ x) = minkowskiInterval c x) ∧
        lorentzBoost c (-v) d * lorentzBoost c v d = 1 ∧
        (∀ t : ℝ, 0 < t →
          let γ := lorentzGamma c v
          0 < γ * (t - v * (c * t) / c ^ 2) ∧
          γ * (c * t - v * t) = c * (γ * (t - v * (c * t) / c ^ 2)) ∧
          0 < γ * (t - v * (-(c * t)) / c ^ 2) ∧
          γ * (-(c * t) - v * t) = -(c * (γ * (t - v * (-(c * t)) / c ^ 2))))) ∧
     (∀ (c v₁ v₂ : ℝ) (d : ℕ), 0 < c → |v₁| < c → |v₂| < c →
        |relativisticVelAdd c v₁ v₂| < c ∧
        lorentzBoost c v₁ d * lorentzBoost c v₂ d = lorentzBoost c (relativisticVelAdd c v₁ v₂) d)) ∧
    -- (3c) Algebraic Hessian trace congruence & 1+1D homogeneous d'Alembert kernel traveling-wave invariance
    ((∀ (c v : ℝ) (d : ℕ) (H : Matrix (Fin (d + 2)) (Fin (d + 2)) ℝ), 0 < c → |v| < c →
        Matrix.trace (minkowskiInvMetric c d * ((lorentzBoost c v d)ᵀ * H * lorentzBoost c v d)) =
          Matrix.trace (minkowskiInvMetric c d * H)) ∧
     (∀ (c v : ℝ) (f f' f'' g g' g'' : ℝ → ℝ) (t x : ℝ), 0 < c → |v| < c →
        (∀ y, HasDerivAt f (f' y) y) → (∀ y, HasDerivAt f' (f'' y) y) →
        (∀ y, HasDerivAt g (g' y) y) → (∀ y, HasDerivAt g' (g'' y) y) →
        let γ := lorentzGamma c v
        let u : ℝ → ℝ → ℝ := fun τ ξ => f (ξ - c * τ) + g (ξ + c * τ)
        let u' : ℝ → ℝ → ℝ := fun τ ξ => u (γ * (τ - v * ξ / c ^ 2)) (γ * (ξ - v * τ))
        let a_m := γ * (1 + v / c)
        let a_p := γ * (1 - v / c)
        let u_tt := c ^ 2 * (f'' (x - c * t) + g'' (x + c * t))
        let u_xx := f'' (x - c * t) + g'' (x + c * t)
        let u'_tt := c ^ 2 * (a_m ^ 2 * f'' (a_m * (x - c * t)) + a_p ^ 2 * g'' (a_p * (x + c * t)))
        let u'_xx := a_m ^ 2 * f'' (a_m * (x - c * t)) + a_p ^ 2 * g'' (a_p * (x + c * t))
        (0 < a_m ∧ 0 < a_p ∧ a_m * a_p = 1) ∧
        (∀ τ ξ, u' τ ξ = f (a_m * (ξ - c * τ)) + g (a_p * (ξ + c * τ))) ∧
        (HasDerivAt (fun τ => u τ x) (-c * f' (x - c * t) + c * g' (x + c * t)) t ∧
         HasDerivAt (fun ξ => u t ξ) (f' (x - c * t) + g' (x + c * t)) x ∧
         HasDerivAt (fun τ => -c * f' (x - c * τ) + c * g' (x + c * τ)) u_tt t ∧
         HasDerivAt (fun ξ => f' (ξ - c * t) + g' (ξ + c * t)) u_xx x ∧
         -(1 / c ^ 2) * u_tt + u_xx = 0) ∧
        (HasDerivAt (fun τ => u' τ x) (-(a_m * c) * f' (a_m * (x - c * t)) + (a_p * c) * g' (a_p * (x + c * t))) t ∧
         HasDerivAt (fun ξ => u' t ξ) (a_m * f' (a_m * (x - c * t)) + a_p * g' (a_p * (x + c * t))) x ∧
         HasDerivAt (fun τ => -(a_m * c) * f' (a_m * (x - c * τ)) + (a_p * c) * g' (a_p * (x + c * τ))) u'_tt t ∧
         HasDerivAt (fun ξ => a_m * f' (a_m * (ξ - c * t)) + a_p * g' (a_p * (ξ + c * t))) u'_xx x ∧
         -(1 / c ^ 2) * u'_tt + u'_xx = 0))) ∧
    -- (3d) Energy-momentum Casimir & positive energy density (+ sign) vs. boost-invariant Lagrangian (- sign)
    ((∀ (c v E p : ℝ), 0 < c → |v| < c →
        let γ := lorentzGamma c v
        let E' := γ * (E - v * p)
        let p' := γ * (p - v * E / c ^ 2)
        E' ^ 2 - c ^ 2 * p' ^ 2 = E ^ 2 - c ^ 2 * p ^ 2) ∧
     (∀ (ρ_I ν v u_t u_x : ℝ), 0 < ρ_I → 0 < ν →
        let c := Real.sqrt (ν / ρ_I)
        |v| < c →
        let γ := lorentzGamma c v
        let u_t' := γ * (u_t - v * u_x)
        let u_x' := γ * (u_x - v * u_t / c ^ 2)
        0 ≤ waveEnergyDensity ρ_I ν u_t u_x ∧
        (waveEnergyDensity ρ_I ν u_t u_x = 0 ↔ u_t = 0 ∧ u_x = 0) ∧
        waveLagrangianDensity ρ_I ν u_t' u_x' = waveLagrangianDensity ρ_I ν u_t u_x)) ∧
    -- (3e) Concrete non-vacuity witnesses (1+1D boost composition & positive frame-dependent T00 vs invariant L)
    ((relativisticVelAdd 1 (1 / 2) (1 / 2) = 4 / 5 ∧
      |relativisticVelAdd 1 (1 / 2) (1 / 2)| < 1 ∧
      lorentzBoost 1 (1 / 2) 0 * lorentzBoost 1 (1 / 2) 0 = lorentzBoost 1 (4 / 5) 0) ∧
     (let γ := lorentzGamma 1 (3 / 5)
      let u_t' := γ * (2 - (3 / 5) * 1)
      let u_x' := γ * (1 - (3 / 5) * 2 / 1 ^ 2)
      waveEnergyDensity 1 1 2 1 = 5 / 2 ∧
      waveEnergyDensity 1 1 u_t' u_x' = 25 / 16 ∧
      waveLagrangianDensity 1 1 2 1 = 3 / 2 ∧
      waveLagrangianDensity 1 1 u_t' u_x' = 3 / 2)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · -- (3a)
    intro c d hc
    have h10 := fin_one_ne_zero d
    refine ⟨by simp [minkowskiMetric], by simp [minkowskiMetric]; positivity,
      fun i hi => by simp [minkowskiMetric, hi], minkowski_metric_mul_inv c d hc.ne', ?_, ?_, ?_⟩
    · refine ⟨fun i => if i = 0 then 1 else if i = 1 then c else 0, ?_, ?_⟩
      · intro h0
        have := congr_fun h0 0
        simp at this
      · unfold minkowskiInterval
        rw [sum_fin_add_two]
        have hrem : ∑ k ∈ ((Finset.univ : Finset (Fin (d + 2))).erase 0).erase 1,
            (if k = 0 then -(c ^ 2) else 1) * (if k = 0 then 1 else if k = 1 then c else 0) ^ 2 = 0 :=
          Finset.sum_eq_zero fun k hk => by
            have hk1 : k ≠ 1 := (Finset.mem_erase.mp hk).1
            have hk0 : k ≠ 0 := (Finset.mem_erase.mp (Finset.mem_erase.mp hk).2).1
            simp [hk0, hk1]
        rw [hrem]
        simp [h10]
    · intro x
      have hterm_nn : ∀ i : Fin (d + 2), 0 ≤ (if i = 0 then c ^ 2 else 1) * (x i) ^ 2 := by
        intro i; by_cases hi : i = 0 <;> simp [hi] <;> positivity
      refine ⟨Finset.sum_nonneg fun i _ => hterm_nn i, ?_⟩
      constructor
      · intro h0
        ext i
        have hi := (Finset.sum_eq_zero_iff_of_nonneg (fun j _ => hterm_nn j)).mp h0 i (Finset.mem_univ i)
        by_cases hiz : i = 0
        · simp only [hiz, ↓reduceIte] at hi
          rcases mul_eq_zero.mp hi with hc2 | hx2
          · exact absurd hc2 (pow_ne_zero 2 hc.ne')
          · simpa [hiz] using sq_eq_zero_iff.mp hx2
        · simp only [hiz, ↓reduceIte, one_mul] at hi
          exact sq_eq_zero_iff.mp hi
      · intro hx0; subst hx0; simp [euclideanInterval]
    · intro v t hvpos hvc ht
      have hpos := one_sub_beta_sq_pos hc hvc
      have hlt1 : 1 - (v / c) ^ 2 < 1 := by
        have hv0 : v ≠ 0 := by intro h; simp [h] at hvpos
        have : 0 < (v / c) ^ 2 := sq_pos_of_ne_zero (div_ne_zero hv0 hc.ne')
        linarith
      have hsqrt_pos : 0 < Real.sqrt (1 - (v / c) ^ 2) := Real.sqrt_pos.mpr hpos
      have hsqrt_lt : Real.sqrt (1 - (v / c) ^ 2) < 1 := by
        rw [Real.sqrt_lt' zero_lt_one]; simpa using hlt1
      exact ⟨mul_pos ht hsqrt_pos, by nlinarith⟩
  · -- (3b)
    refine ⟨lorentzBoost_zero, ?_, ?_⟩
    · intro c v d hc hv
      have hc0 : c ≠ 0 := hc.ne'
      have hinv : lorentzBoost c (-v) d * lorentzBoost c v d = 1 := by
        have hnv : |-v| < c := by simpa [abs_neg] using hv
        rw [lorentzBoost_mul d hc hnv hv]
        have hvel0 : relativisticVelAdd c (-v) v = 0 := by
          unfold relativisticVelAdd; simp
        rw [hvel0, lorentzBoost_zero]
      refine ⟨lorentzBoost_isometry_eta d hc hv, lorentzBoost_isometry_invEta d hc hv,
        minkowskiInterval_boost hc hv, hinv, ?_⟩
      intro t ht
      dsimp only
      have hγpos := lorentzGamma_pos hc hv
      have hvc := abs_lt.mp hv
      have h1 : t - v * (c * t) / c ^ 2 = t * (1 - v / c) := by field_simp [hc0]
      have h2 : t - v * -(c * t) / c ^ 2 = t * (1 + v / c) := by field_simp [hc0]; ring
      have hpos_m : 0 < 1 - v / c := by
        rw [sub_pos, div_lt_one hc]; exact hvc.2
      have hpos_p : 0 < 1 + v / c := by
        have : -1 < v / c := by rw [lt_div_iff₀ hc]; linarith [hvc.1]
        linarith
      refine ⟨?_, ?_, ?_, ?_⟩
      · rw [h1]; exact mul_pos hγpos (mul_pos ht hpos_m)
      · field_simp [hc0]
      · rw [h2]; exact mul_pos hγpos (mul_pos ht hpos_p)
      · field_simp [hc0]; ring
    · intro c v₁ v₂ d hc hv₁ hv₂
      exact ⟨(relativisticVelAdd_subluminal hc hv₁ hv₂).2, lorentzBoost_mul d hc hv₁ hv₂⟩
  · -- (3c)
    refine ⟨fun c v d H hc hv => dalembertian_hessian_invariance hc hv H, ?_⟩
    intro c v f f' f'' g g' g'' t x hc hv hf hf' hg hg'
    dsimp only
    have hc0 : c ≠ 0 := hc.ne'
    have hγpos := lorentzGamma_pos hc hv
    have hγsq := lorentzGamma_sq_mul hc hv
    have hvc := abs_lt.mp hv
    have hpos_m : 0 < 1 - v / c := by rw [sub_pos, div_lt_one hc]; exact hvc.2
    have hpos_p : 0 < 1 + v / c := by
      have : -1 < v / c := by rw [lt_div_iff₀ hc]; linarith [hvc.1]
      linarith
    have ha_m : 0 < lorentzGamma c v * (1 + v / c) := mul_pos hγpos hpos_p
    have ha_p : 0 < lorentzGamma c v * (1 - v / c) := mul_pos hγpos hpos_m
    have hprod : lorentzGamma c v * (1 + v / c) * (lorentzGamma c v * (1 - v / c)) = 1 := by
      have : (1 + v / c) * (1 - v / c) = 1 - (v / c) ^ 2 := by ring
      linarith [hγsq, show lorentzGamma c v * (1 + v / c) * (lorentzGamma c v * (1 - v / c)) =
        lorentzGamma c v ^ 2 * (1 - (v / c) ^ 2) by ring]
    have hboost_eq : ∀ τ ξ,
        f (lorentzGamma c v * (ξ - v * τ) - c * (lorentzGamma c v * (τ - v * ξ / c ^ 2))) +
          g (lorentzGamma c v * (ξ - v * τ) + c * (lorentzGamma c v * (τ - v * ξ / c ^ 2))) =
        f (lorentzGamma c v * (1 + v / c) * (ξ - c * τ)) +
          g (lorentzGamma c v * (1 - v / c) * (ξ + c * τ)) := by
      intro τ ξ
      have h1 : lorentzGamma c v * (ξ - v * τ) - c * (lorentzGamma c v * (τ - v * ξ / c ^ 2)) =
          lorentzGamma c v * (1 + v / c) * (ξ - c * τ) := by field_simp [hc0]; ring
      have h2 : lorentzGamma c v * (ξ - v * τ) + c * (lorentzGamma c v * (τ - v * ξ / c ^ 2)) =
          lorentzGamma c v * (1 - v / c) * (ξ + c * τ) := by field_simp [hc0]; ring
      rw [h1, h2]
    have harg_tm : HasDerivAt (fun τ : ℝ => x - c * τ) (-c) t := by
      have hmul : HasDerivAt (fun τ : ℝ => c * τ) c t := by simpa using (hasDerivAt_id t).const_mul c
      convert (hasDerivAt_const t x).fun_sub hmul using 1; ring
    have harg_tp : HasDerivAt (fun τ : ℝ => x + c * τ) c t := by
      have hmul : HasDerivAt (fun τ : ℝ => c * τ) c t := by simpa using (hasDerivAt_id t).const_mul c
      convert (hasDerivAt_const t x).fun_add hmul using 1; ring
    have harg_xm : HasDerivAt (fun ξ : ℝ => ξ - c * t) 1 x := by
      convert (hasDerivAt_id x).fun_sub (hasDerivAt_const x (c * t)) using 1; ring
    have harg_xp : HasDerivAt (fun ξ : ℝ => ξ + c * t) 1 x := by
      convert (hasDerivAt_id x).fun_add (hasDerivAt_const x (c * t)) using 1; ring
    set a_m := lorentzGamma c v * (1 + v / c)
    set a_p := lorentzGamma c v * (1 - v / c)
    have harg_tm' : HasDerivAt (fun τ : ℝ => a_m * (x - c * τ)) (-(a_m * c)) t := by
      convert harg_tm.const_mul a_m using 1; ring
    have harg_tp' : HasDerivAt (fun τ : ℝ => a_p * (x + c * τ)) (a_p * c) t :=
      harg_tp.const_mul a_p
    have harg_xm' : HasDerivAt (fun ξ : ℝ => a_m * (ξ - c * t)) a_m x := by
      convert harg_xm.const_mul a_m using 1; ring
    have harg_xp' : HasDerivAt (fun ξ : ℝ => a_p * (ξ + c * t)) a_p x := by
      convert harg_xp.const_mul a_p using 1; ring
    refine ⟨⟨ha_m, ha_p, hprod⟩, hboost_eq, ⟨?_, ?_, ?_, ?_, ?_⟩, ⟨?_, ?_, ?_, ?_, ?_⟩⟩
    · have h1 : HasDerivAt (fun τ => f (x - c * τ)) (-c * f' (x - c * t)) t := by
        convert (hf (x - c * t)).comp t harg_tm using 1; ring
      have h2 : HasDerivAt (fun τ => g (x + c * τ)) (c * g' (x + c * t)) t := by
        convert (hg (x + c * t)).comp t harg_tp using 1; ring
      exact h1.fun_add h2
    · have h1 : HasDerivAt (fun ξ => f (ξ - c * t)) (f' (x - c * t)) x := by
        convert (hf (x - c * t)).comp x harg_xm using 1; ring
      have h2 : HasDerivAt (fun ξ => g (ξ + c * t)) (g' (x + c * t)) x := by
        convert (hg (x + c * t)).comp x harg_xp using 1; ring
      exact h1.fun_add h2
    · have h1 : HasDerivAt (fun τ => -c * f' (x - c * τ)) (c ^ 2 * f'' (x - c * t)) t := by
        convert ((hf' (x - c * t)).comp t harg_tm).const_mul (-c) using 1; ring
      have h2 : HasDerivAt (fun τ => c * g' (x + c * τ)) (c ^ 2 * g'' (x + c * t)) t := by
        convert ((hg' (x + c * t)).comp t harg_tp).const_mul c using 1; ring
      convert h1.fun_add h2 using 1; ring
    · have h1 : HasDerivAt (fun ξ => f' (ξ - c * t)) (f'' (x - c * t)) x := by
        convert (hf' (x - c * t)).comp x harg_xm using 1; ring
      have h2 : HasDerivAt (fun ξ => g' (ξ + c * t)) (g'' (x + c * t)) x := by
        convert (hg' (x + c * t)).comp x harg_xp using 1; ring
      exact h1.fun_add h2
    · field_simp [hc0]; ring
    · have hfn : (fun τ => f (lorentzGamma c v * (x - v * τ) - c * (lorentzGamma c v * (τ - v * x / c ^ 2))) +
          g (lorentzGamma c v * (x - v * τ) + c * (lorentzGamma c v * (τ - v * x / c ^ 2)))) =
          fun τ => f (a_m * (x - c * τ)) + g (a_p * (x + c * τ)) := funext fun τ => hboost_eq τ x
      rw [hfn]
      have h1 : HasDerivAt (fun τ => f (a_m * (x - c * τ))) (-(a_m * c) * f' (a_m * (x - c * t))) t := by
        convert (hf (a_m * (x - c * t))).comp t harg_tm' using 1; ring
      have h2 : HasDerivAt (fun τ => g (a_p * (x + c * τ))) ((a_p * c) * g' (a_p * (x + c * t))) t := by
        convert (hg (a_p * (x + c * t))).comp t harg_tp' using 1; ring
      exact h1.fun_add h2
    · have hfn : (fun ξ => f (lorentzGamma c v * (ξ - v * t) - c * (lorentzGamma c v * (t - v * ξ / c ^ 2))) +
          g (lorentzGamma c v * (ξ - v * t) + c * (lorentzGamma c v * (t - v * ξ / c ^ 2)))) =
          fun ξ => f (a_m * (ξ - c * t)) + g (a_p * (ξ + c * t)) := funext fun ξ => hboost_eq t ξ
      rw [hfn]
      have h1 : HasDerivAt (fun ξ => f (a_m * (ξ - c * t))) (a_m * f' (a_m * (x - c * t))) x := by
        convert (hf (a_m * (x - c * t))).comp x harg_xm' using 1; ring
      have h2 : HasDerivAt (fun ξ => g (a_p * (ξ + c * t))) (a_p * g' (a_p * (x + c * t))) x := by
        convert (hg (a_p * (x + c * t))).comp x harg_xp' using 1; ring
      exact h1.fun_add h2
    · have h1 : HasDerivAt (fun τ => -(a_m * c) * f' (a_m * (x - c * τ)))
          (c ^ 2 * a_m ^ 2 * f'' (a_m * (x - c * t))) t := by
        convert ((hf' (a_m * (x - c * t))).comp t harg_tm').const_mul (-(a_m * c)) using 1; ring
      have h2 : HasDerivAt (fun τ => (a_p * c) * g' (a_p * (x + c * τ)))
          (c ^ 2 * a_p ^ 2 * g'' (a_p * (x + c * t))) t := by
        convert ((hg' (a_p * (x + c * t))).comp t harg_tp').const_mul (a_p * c) using 1; ring
      convert h1.fun_add h2 using 1; ring
    · have h1 : HasDerivAt (fun ξ => a_m * f' (a_m * (ξ - c * t)))
          (a_m ^ 2 * f'' (a_m * (x - c * t))) x := by
        convert ((hf' (a_m * (x - c * t))).comp x harg_xm').const_mul a_m using 1; ring
      have h2 : HasDerivAt (fun ξ => a_p * g' (a_p * (ξ + c * t)))
          (a_p ^ 2 * g'' (a_p * (x + c * t))) x := by
        convert ((hg' (a_p * (x + c * t))).comp x harg_xp').const_mul a_p using 1; ring
      exact h1.fun_add h2
    · field_simp [hc0]; ring
  · -- (3d)
    refine ⟨?_, ?_⟩
    · intro c v E p hc hv
      dsimp only
      have hc0 : c ≠ 0 := hc.ne'
      have hγsq := lorentzGamma_sq_mul hc hv
      have hγ' : lorentzGamma c v ^ 2 * (c ^ 2 - v ^ 2) = c ^ 2 := by
        have : 1 - (v / c) ^ 2 = (c ^ 2 - v ^ 2) / c ^ 2 := by field_simp [hc0]
        rw [this] at hγsq
        field_simp [hc0] at hγsq ⊢
        linarith
      have hfac :
          (lorentzGamma c v * (E - v * p)) ^ 2 - c ^ 2 * (lorentzGamma c v * (p - v * E / c ^ 2)) ^ 2 =
            (lorentzGamma c v ^ 2 * (c ^ 2 - v ^ 2)) / c ^ 2 * (E ^ 2 - c ^ 2 * p ^ 2) := by
        field_simp [hc0]; ring
      rw [hfac, hγ']
      field_simp [hc0]
    · intro ρ_I ν v u_t u_x hρ hν
      dsimp only
      intro hv
      set c := Real.sqrt (ν / ρ_I)
      have hc : 0 < c := Real.sqrt_pos.mpr (div_pos hν hρ)
      have hc0 : c ≠ 0 := hc.ne'
      have hcsq : c ^ 2 = ν / ρ_I := Real.sq_sqrt (div_pos hν hρ).le
      have hγsq := lorentzGamma_sq_mul hc hv
      refine ⟨?_, ?_, ?_⟩
      · unfold waveEnergyDensity; positivity
      · unfold waveEnergyDensity
        constructor
        · intro h0
          have ht : 0 ≤ (ρ_I / 2) * u_t ^ 2 := by positivity
          have hx : 0 ≤ (ν / 2) * u_x ^ 2 := by positivity
          have ht0 : (ρ_I / 2) * u_t ^ 2 = 0 := by linarith
          have hx0 : (ν / 2) * u_x ^ 2 = 0 := by linarith
          have hut : u_t = 0 := sq_eq_zero_iff.mp ((mul_eq_zero.mp ht0).resolve_left (by positivity))
          have hux : u_x = 0 := sq_eq_zero_iff.mp ((mul_eq_zero.mp hx0).resolve_left (by positivity))
          exact ⟨hut, hux⟩
        · rintro ⟨rfl, rfl⟩; simp
      · unfold waveLagrangianDensity
        have hνeq : ν = ρ_I * c ^ 2 := by rw [hcsq]; field_simp [hρ.ne']
        rw [hνeq]
        have hγ' : lorentzGamma c v ^ 2 * (c ^ 2 - v ^ 2) = c ^ 2 := by
          have : 1 - (v / c) ^ 2 = (c ^ 2 - v ^ 2) / c ^ 2 := by field_simp [hc0]
          rw [this] at hγsq
          field_simp [hc0] at hγsq ⊢
          linarith
        have hfac :
            ρ_I / 2 * (lorentzGamma c v * (u_t - v * u_x)) ^ 2 -
              ρ_I * c ^ 2 / 2 * (lorentzGamma c v * (u_x - v * u_t / c ^ 2)) ^ 2 =
            (lorentzGamma c v ^ 2 * (c ^ 2 - v ^ 2)) / c ^ 2 *
              (ρ_I / 2 * u_t ^ 2 - ρ_I * c ^ 2 / 2 * u_x ^ 2) := by
          field_simp [hc0]; ring
        rw [hfac, hγ']
        field_simp [hc0]
  · -- (3e) Concrete non-vacuity witnesses
    constructor
    · have hvel : relativisticVelAdd 1 (1 / 2) (1 / 2) = 4 / 5 := by
        unfold relativisticVelAdd; norm_num
      have hmul := lorentzBoost_mul 0 zero_lt_one
        (by norm_num : |(1 / 2 : ℝ)| < 1) (by norm_num : |(1 / 2 : ℝ)| < 1)
      rw [hvel] at hmul
      exact ⟨hvel, by rw [hvel]; norm_num, hmul⟩
    · dsimp only
      have hγ : lorentzGamma 1 (3 / 5) = 5 / 4 := by
        unfold lorentzGamma
        have hsub : (1 : ℝ) - ((3 / 5 : ℝ) / 1) ^ 2 = (4 / 5 : ℝ) ^ 2 := by norm_num
        rw [hsub, Real.sqrt_sq (by norm_num : (0 : ℝ) ≤ 4 / 5)]
        norm_num
      rw [hγ]
      refine ⟨by unfold waveEnergyDensity; norm_num, by unfold waveEnergyDensity; norm_num,
        by unfold waveLagrangianDensity; norm_num, by unfold waveLagrangianDensity; norm_num⟩

end MinkowskiLorentz

/-! ## Section 4: Theorem 4 — Local Causal Coherence Continuity & Discrete Causal Cone -/

section CausalContinuity

/-- Discrete local coherence production (`∂_μ J_C^μ` at site `x`, time `t`):
site time-derivative plus net outgoing edge current `∑_y J(t, x, y)`. -/
def localCoherenceProduction {N : ℕ} (c : ℝ → Fin N → ℝ) (J : ℝ → Fin N → Fin N → ℝ)
    (t : ℝ) (x : Fin N) : ℝ :=
  deriv (fun s => c s x) t + ∑ y : Fin N, J t x y

/-- Global Coherence Capital summed across all sites on a time slice. -/
def globalCoherenceCapital {N : ℕ} (c : ℝ → Fin N → ℝ) (t : ℝ) : ℝ :=
  ∑ x : Fin N, c t x

/-- Exact discrete `n`-tick evolution of a 1D nearest-neighbor local update rule `F` on `ℤ`. -/
def localEvo {α : Type*} (F : α → α → α → α) : ℕ → (ℤ → α) → (ℤ → α)
  | 0, u => u
  | n + 1, u => fun x =>
      let prev := localEvo F n u
      F (prev (x - 1)) (prev x) (prev (x + 1))

private lemma antisym_double_sum_zero {N : ℕ} (J : Fin N → Fin N → ℝ)
    (hJ : ∀ x y, J x y = -J y x) :
    ∑ x : Fin N, ∑ y : Fin N, J x y = 0 := by
  have hswap : ∑ x : Fin N, ∑ y : Fin N, J x y = -(∑ x : Fin N, ∑ y : Fin N, J x y) := by
    calc ∑ x : Fin N, ∑ y : Fin N, J x y
        = ∑ y : Fin N, ∑ x : Fin N, J x y := Finset.sum_comm
      _ = ∑ y : Fin N, ∑ x : Fin N, -J y x :=
            Finset.sum_congr rfl fun y _ => Finset.sum_congr rfl fun x _ => hJ x y
      _ = -(∑ y : Fin N, ∑ x : Fin N, J y x) := by
            simp only [Finset.sum_neg_distrib]
  linarith

private lemma localEvo_causal_cone {α : Type*} (F : α → α → α → α) :
    ∀ (n : ℕ) (u v : ℤ → α) (x₀ : ℤ),
      (∀ y : ℤ, |y - x₀| ≤ (n : ℤ) → u y = v y) →
      localEvo F n u x₀ = localEvo F n v x₀ := by
  intro n
  induction n with
  | zero =>
    intro u v x₀ h
    exact h x₀ (by simp)
  | succ n ih =>
    intro u v x₀ h
    simp only [localEvo]
    have hL : localEvo F n u (x₀ - 1) = localEvo F n v (x₀ - 1) :=
      ih u v (x₀ - 1) fun y hy => h y (by
        have htri : |y - x₀| ≤ |y - (x₀ - 1)| + 1 := by
          have : y - x₀ = (y - (x₀ - 1)) + (-1) := by ring
          rw [this]
          calc |(y - (x₀ - 1)) + (-1)| ≤ |y - (x₀ - 1)| + |-1| := abs_add_le _ _
            _ = |y - (x₀ - 1)| + 1 := by norm_num
        omega)
    have hC : localEvo F n u x₀ = localEvo F n v x₀ :=
      ih u v x₀ fun y hy => h y (by omega)
    have hR : localEvo F n u (x₀ + 1) = localEvo F n v (x₀ + 1) :=
      ih u v (x₀ + 1) fun y hy => h y (by
        have htri : |y - x₀| ≤ |y - (x₀ + 1)| + 1 := by
          have : y - x₀ = (y - (x₀ + 1)) + 1 := by ring
          rw [this]
          calc |(y - (x₀ + 1)) + 1| ≤ |y - (x₀ + 1)| + |1| := abs_add_le _ _
            _ = |y - (x₀ + 1)| + 1 := by norm_num
        omega)
    rw [hL, hC, hR]

private lemma quatCoords_dot_self (q : Quaternion ℝ) :
    ZeroNNFrontier.dot (quatCoords q) (quatCoords q) = Quaternion.normSq q := by
  have h1 := Quaternion.linearIsometryEquivTuple.inner_map_map q q
  rw [Quaternion.inner_self] at h1
  rw [← h1, PiLp.inner_apply]
  unfold ZeroNNFrontier.dot quatCoords
  refine Finset.sum_congr rfl fun k _ => ?_
  simp [sq]

private lemma thm4_a :
    ∀ {N : ℕ} (c : ℝ → Fin N → ℝ) (J : ℝ → Fin N → Fin N → ℝ),
      (∀ s x y, J s x y = -J s y x) →
      (∀ t : ℝ, (∀ x, DifferentiableAt ℝ (fun s => c s x) t) →
        ∑ x : Fin N, ∑ y : Fin N, J t x y = 0 ∧
        deriv (globalCoherenceCapital c) t = ∑ x : Fin N, localCoherenceProduction c J t x ∧
        ((∀ x, 0 ≤ localCoherenceProduction c J t x) →
          0 ≤ deriv (globalCoherenceCapital c) t ∧
          ((∃ x, 0 < localCoherenceProduction c J t x) ↔ 0 < deriv (globalCoherenceCapital c) t)) ∧
        ((∀ x, localCoherenceProduction c J t x = 0) →
          deriv (globalCoherenceCapital c) t = 0)) ∧
      (∀ t₁ t₂ : ℝ, t₁ ≤ t₂ →
        (∀ s ∈ Set.Icc t₁ t₂, ∀ x, DifferentiableAt ℝ (fun r => c r x) s) →
        (∀ s ∈ Set.Icc t₁ t₂, ∀ x, 0 ≤ localCoherenceProduction c J s x) →
        globalCoherenceCapital c t₁ ≤ globalCoherenceCapital c t₂) := by
  intro N c J hJ
  have htele : ∀ t : ℝ, ∑ x : Fin N, ∑ y : Fin N, J t x y = 0 :=
    fun t => antisym_double_sum_zero (J t) (hJ t)
  have hderiv_eq : ∀ t : ℝ, (∀ x, DifferentiableAt ℝ (fun s => c s x) t) →
      deriv (globalCoherenceCapital c) t = ∑ x : Fin N, localCoherenceProduction c J t x := by
    intro t hd
    have hsum_d : HasDerivAt (globalCoherenceCapital c) (∑ x : Fin N, deriv (fun s => c s x) t) t := by
      unfold globalCoherenceCapital
      exact HasDerivAt.fun_sum (u := Finset.univ)
        (A := fun x s => c s x) (A' := fun x => deriv (fun s => c s x) t)
        (fun x _ => (hd x).hasDerivAt)
    rw [hsum_d.deriv]
    unfold localCoherenceProduction
    rw [Finset.sum_add_distrib, htele t, add_zero]
  constructor
  · intro t hd
    have hdeq := hderiv_eq t hd
    refine ⟨htele t, hdeq, ?_, ?_⟩
    · intro hnn
      rw [hdeq]
      refine ⟨Finset.sum_nonneg fun x _ => hnn x, ?_⟩
      constructor
      · rintro ⟨x₀, hx₀⟩
        exact Finset.sum_pos' (fun x _ => hnn x) ⟨x₀, Finset.mem_univ x₀, hx₀⟩
      · intro hpos
        by_contra hno
        have hle : ∀ x : Fin N, localCoherenceProduction c J t x ≤ 0 := fun x =>
          le_of_not_gt fun hx => hno ⟨x, hx⟩
        have hzero : ∑ x : Fin N, localCoherenceProduction c J t x = 0 :=
          Finset.sum_eq_zero fun x _ => le_antisymm (hle x) (hnn x)
        linarith
    · intro h0
      rw [hdeq]
      exact Finset.sum_eq_zero fun x _ => h0 x
  · intro t₁ t₂ hle hdiff hprod
    have hmono : MonotoneOn (globalCoherenceCapital c) (Set.Icc t₁ t₂) :=
      monotoneOn_of_deriv_nonneg (convex_Icc t₁ t₂)
        (fun s hs => by
          unfold globalCoherenceCapital
          exact (HasDerivAt.fun_sum (u := Finset.univ)
            (A := fun x r => c r x) (A' := fun x => deriv (fun r => c r x) s)
            (fun x _ => (hdiff s hs x).hasDerivAt)).continuousAt.continuousWithinAt)
        (fun s hs => by
          have hs' : s ∈ Set.Icc t₁ t₂ := interior_subset hs
          unfold globalCoherenceCapital
          exact (HasDerivAt.fun_sum (u := Finset.univ)
            (A := fun x r => c r x) (A' := fun x => deriv (fun r => c r x) s)
            (fun x _ => (hdiff s hs' x).hasDerivAt)).differentiableAt.differentiableWithinAt)
        (fun s hs => by
          have hs' : s ∈ Set.Icc t₁ t₂ := interior_subset hs
          rw [hderiv_eq s (hdiff s hs')]
          exact Finset.sum_nonneg fun x _ => hprod s hs' x)
    exact hmono (Set.left_mem_Icc.mpr hle) (Set.right_mem_Icc.mpr hle) hle

private lemma thm4_b :
    -- (i) Multi-site factored capital c(s, x) = capital (I_x s) (ρ_x s) with antisymmetric flux J
    (∀ {N : ℕ} (I ρ : ℝ → Fin N → ℝ) (J : ℝ → Fin N → Fin N → ℝ) (t : ℝ),
      (∀ s x y, J s x y = -J s y x) →
      (∀ x, DifferentiableAt ℝ (fun s => I s x) t) →
      (∀ x, DifferentiableAt ℝ (fun s => ρ s x) t) →
      let c : ℝ → Fin N → ℝ := fun s x => capital (I s x) (ρ s x)
      (∀ x, localCoherenceProduction c J t x =
        UniversalCoherence.capitalProduction (fun s => I s x) (fun s => ρ s x) t +
          ∑ y : Fin N, J t x y) ∧
      deriv (globalCoherenceCapital c) t = ∑ x : Fin N, localCoherenceProduction c J t x ∧
      deriv (globalCoherenceCapital c) t =
        ∑ x : Fin N, UniversalCoherence.capitalProduction (fun s => I s x) (fun s => ρ s x) t ∧
      ((∀ x, UniversalCoherence.CapitalLegalAt (fun s => I s x) (fun s => ρ s x) t) →
        0 ≤ deriv (globalCoherenceCapital c) t) ∧
      ((∀ x, 0 ≤ localCoherenceProduction c J t x) →
        0 ≤ deriv (globalCoherenceCapital c) t)) ∧
    -- (ii) 1-site zero-flux embedding of Module 25 Space ⊕ Gauge Jacobi-Noether boundary (nondegenerate Gram locus)
    (∀ {N M D : ℕ} (p lam : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
      (A : Matrix (Fin D) (Fin D) ℝ), Aᵀ = -A →
      ∀ (z : ℝ → Fin N → Fin D → ℝ) (Ω : ℝ → Fin M → Matrix (Fin D) (Fin D) ℝ) (t : ℝ),
        (∀ i k, HasDerivAt (fun s => z s i k) ((A *ᵥ z t i) k) t) →
        (∀ a i j, HasDerivAt (fun s => Ω s a i j) ((A * Ω t a - Ω t a * A) i j) t) →
        0 < Matrix.trace (gramMatrix (z t)) →
        0 < ZeroNNFrontier.frobSq (gramMatrix (z t)) →
        0 < Matrix.trace (gaugeGram (Ω t)) →
        0 < ZeroNNFrontier.frobSq (gaugeGram (Ω t)) →
        let c : ℝ → Fin 1 → ℝ := fun s _ => unifiedCoherenceCapital p lam K (z s) (Ω s)
        let J : ℝ → Fin 1 → Fin 1 → ℝ := fun _ _ _ => 0
        localCoherenceProduction c J t 0 = 0 ∧
        deriv (globalCoherenceCapital c) t = 0) ∧
    -- (iii) Static 1-site lam = 0 untwisted (r ≡ 1) unit-quaternion bridge to MotherSpine & SpineSU2
    (∀ {N M : ℕ} (p : ℝ) (K : Coupling (Fin N)) (q : Fin N → Quaternion ℝ)
      (hq : ∀ i, Quaternion.normSq (q i) = 1)
      (Ω : Fin M → Matrix (Fin 4) (Fin 4) ℝ),
      0 < N →
      let c : ℝ → Fin 1 → ℝ := fun _ _ =>
        unifiedCoherenceCapital p 0 (Matrix.of fun i j => Kr K i j) (fun i => quatCoords (q i)) Ω
      globalCoherenceCapital c 0 =
        normalizedSpatialCapital p (Matrix.of fun i j => Kr K i j) (fun i => quatCoords (q i)) ∧
      globalCoherenceCapital c 0 =
        (1 / (N : ℝ)) * su2TwistedCoherenceCapital p K (fun _ _ => 1)
          (fun _ _ => map_one Quaternion.normSq) q hq ∧
      globalCoherenceCapital c 0 =
        (1 / (N : ℝ)) * capital (-(1 / 2 : ℝ) * SpineSU2.su2Energy K (su2UnitStateOfQuat q hq))
          ((participationRatio (gramMatrix (fun i => quatCoords (q i)))) ^ p)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro N I ρ J t hJ hI hρ
    dsimp only
    have hc_diff : ∀ x : Fin N, DifferentiableAt ℝ (fun s => capital (I s x) (ρ s x)) t := fun x =>
      (hI x).mul (hρ x)
    have h4a := (thm4_a (fun s x => capital (I s x) (ρ s x)) J hJ).1 t hc_diff
    have hprod_eq : ∀ x : Fin N,
        deriv (fun s => capital (I s x) (ρ s x)) t =
          UniversalCoherence.capitalProduction (fun s => I s x) (fun s => ρ s x) t := fun x =>
      UniversalCoherence.capital_deriv_eq_production (fun s => I s x) (fun s => ρ s x) t (hI x) (hρ x)
    have hloc_eq : ∀ x : Fin N,
        localCoherenceProduction (fun s x => capital (I s x) (ρ s x)) J t x =
          UniversalCoherence.capitalProduction (fun s => I s x) (fun s => ρ s x) t +
            ∑ y : Fin N, J t x y := fun x => by
      unfold localCoherenceProduction
      rw [hprod_eq x]
    have htot :
        deriv (globalCoherenceCapital (fun s x => capital (I s x) (ρ s x))) t =
          ∑ x : Fin N, UniversalCoherence.capitalProduction (fun s => I s x) (fun s => ρ s x) t := by
      rw [h4a.2.1]
      unfold localCoherenceProduction
      rw [Finset.sum_add_distrib, h4a.1, add_zero]
      exact Finset.sum_congr rfl fun x _ => hprod_eq x
    refine ⟨hloc_eq, h4a.2.1, htot, fun hleg => ?_, fun hloc_nn => (h4a.2.2.1 hloc_nn).1⟩
    rw [htot]
    refine Finset.sum_nonneg fun x _ => ?_
    rw [← hprod_eq x]
    exact (UniversalCoherence.capital_deriv_nonneg_iff_legal
      (fun s => I s x) (fun s => ρ s x) t (hI x) (hρ x)).mpr (hleg x)
  · intro N M D p lam K A hA z Ω t hz hΩ htrS hfS htrG hfG
    dsimp only
    have h6e := (unified_space_gauge_density_coherence_capital_and_intelligence_flux.2.2.2.2.2.1
      p lam 1 K A hA z Ω t hz hΩ htrS hfS htrG hfG).1
    have hloc : localCoherenceProduction
        (fun s (_ : Fin 1) => unifiedCoherenceCapital p lam K (z s) (Ω s))
        (fun _ _ _ => 0) t 0 = 0 := by
      unfold localCoherenceProduction
      simp [h6e.deriv]
    have hglob : deriv (globalCoherenceCapital
        (fun s (_ : Fin 1) => unifiedCoherenceCapital p lam K (z s) (Ω s))) t = 0 := by
      unfold globalCoherenceCapital
      simp [h6e.deriv]
    exact ⟨hloc, hglob⟩
  · intro N M p K q hq Ω hN
    dsimp only
    have hdiag : ∀ i : Fin N, gramMatrix (fun j => quatCoords (q j)) i i = 1 := fun i => by
      simp [gramMatrix, quatCoords_dot_self, hq i]
    have htr_ne : Matrix.trace (gramMatrix (fun j => quatCoords (q j))) ≠ 0 := by
      have htr : Matrix.trace (gramMatrix (fun j => quatCoords (q j))) = (N : ℝ) := by
        simp [Matrix.trace, hdiag]
      rw [htr]
      exact Nat.cast_ne_zero.mpr hN.ne'
    have hfrob_ne : ZeroNNFrontier.frobSq (gramMatrix (fun j => quatCoords (q j))) ≠ 0 := by
      let i₀ : Fin N := ⟨0, hN⟩
      have hpos : 0 < ZeroNNFrontier.frobSq (gramMatrix (fun j => quatCoords (q j))) := by
        unfold ZeroNNFrontier.frobSq
        calc (0 : ℝ) < (1 : ℝ) ^ 2 := by norm_num
          _ = (gramMatrix (fun j => quatCoords (q j)) i₀ i₀) ^ 2 := by rw [hdiag i₀]
          _ ≤ ∑ j : Fin N, (gramMatrix (fun k => quatCoords (q k)) i₀ j) ^ 2 :=
                Finset.single_le_sum (fun j _ => sq_nonneg _) (Finset.mem_univ i₀)
          _ ≤ ∑ i : Fin N, ∑ j : Fin N, (gramMatrix (fun k => quatCoords (q k)) i j) ^ 2 :=
                Finset.single_le_sum (fun i _ => Finset.sum_nonneg fun j _ => sq_nonneg _)
                  (Finset.mem_univ i₀)
      exact hpos.ne'
    have h6a1 := (unified_space_gauge_density_coherence_capital_and_intelligence_flux.1.1
      p (Matrix.of fun i j => Kr K i j) (fun i => quatCoords (q i)) Ω htr_ne hfrob_ne).2
    have h6a3 := unified_space_gauge_density_coherence_capital_and_intelligence_flux.1.2.2
      p K q hq (fun _ _ => map_one Quaternion.normSq) hN
    unfold globalCoherenceCapital
    simp only [Finset.univ_unique, Fin.default_eq_zero, Finset.sum_singleton]
    exact ⟨h6a1, h6a1.trans h6a3.1, h6a1.trans h6a3.2⟩

private lemma thm4_d :
    -- Witness 1: N = 2 nonzero antisymmetric flux with strict global Intelligence Flux I = 1 > 0
    (let c : ℝ → Fin 2 → ℝ := fun s x => if x = 0 then 0 else s
     let J : ℝ → Fin 2 → Fin 2 → ℝ := fun _ x y =>
       if x = 0 ∧ y = 1 then 1 else if x = 1 ∧ y = 0 then -1 else 0
     (∀ s x y, J s x y = -J s y x) ∧
     localCoherenceProduction c J 0 0 = 1 ∧
     localCoherenceProduction c J 0 1 = 0 ∧
     deriv (globalCoherenceCapital c) 0 = 1) ∧
    -- Witness 2: N = 2 conservative wave-exchange continuity (localCoherenceProduction ≡ 0, C_tot ≡ 1)
    (let c : ℝ → Fin 2 → ℝ := fun s x => if x = 0 then Real.cos s ^ 2 else Real.sin s ^ 2
     let J : ℝ → Fin 2 → Fin 2 → ℝ := fun s x y =>
       if x = 0 ∧ y = 1 then Real.sin (2 * s) else if x = 1 ∧ y = 0 then -Real.sin (2 * s) else 0
     (∀ s x y, J s x y = -J s y x) ∧
     (∀ t x, localCoherenceProduction c J t x = 0) ∧
     (∀ t, globalCoherenceCapital c t = 1 ∧ deriv (globalCoherenceCapital c) t = 0)) ∧
    -- Witness 3: Sharp discrete causal cone on ℤ (impulse at y₀ = 3: agrees at n = 2, separates at n = 3)
    (let F : ℤ → ℤ → ℤ → ℤ := fun a b c => a + b + c
     let u₀ : ℤ → ℤ := fun _ => 0
     let v₀ : ℤ → ℤ := fun y => if y = 3 then 1 else 0
     localEvo F 2 u₀ 0 = localEvo F 2 v₀ 0 ∧
     localEvo F 3 u₀ 0 = 0 ∧
     localEvo F 3 v₀ 0 = 1 ∧
     localEvo F 3 u₀ 0 ≠ localEvo F 3 v₀ 0) := by
  refine ⟨?_, ?_, ?_⟩
  · dsimp only
    have hJ : ∀ (_ : ℝ) (x y : Fin 2),
        (if x = 0 ∧ y = 1 then (1 : ℝ) else if x = 1 ∧ y = 0 then -1 else 0) =
          -(if y = 0 ∧ x = 1 then (1 : ℝ) else if y = 1 ∧ x = 0 then -1 else 0) := by
      intro _ x y
      rcases fin2_eq_zero_or_one x with rfl | rfl <;> rcases fin2_eq_zero_or_one y with rfl | rfl <;> simp
    have hd0 : deriv (fun _ : ℝ => (0 : ℝ)) 0 = 0 := (hasDerivAt_const (0 : ℝ) (0 : ℝ)).deriv
    have hd1 : deriv (fun s : ℝ => s) 0 = 1 := (hasDerivAt_id (0 : ℝ)).deriv
    have hlp0 : localCoherenceProduction (fun s (x : Fin 2) => if x = 0 then (0 : ℝ) else s)
        (fun _ (x y : Fin 2) => if x = 0 ∧ y = 1 then (1 : ℝ) else if x = 1 ∧ y = 0 then -1 else 0) 0 0 = 1 := by
      unfold localCoherenceProduction
      simp [hd0]
    have hlp1 : localCoherenceProduction (fun s (x : Fin 2) => if x = 0 then (0 : ℝ) else s)
        (fun _ (x y : Fin 2) => if x = 0 ∧ y = 1 then (1 : ℝ) else if x = 1 ∧ y = 0 then -1 else 0) 0 1 = 0 := by
      unfold localCoherenceProduction
      simp [hd1]
    have hglob : deriv (globalCoherenceCapital (fun s (x : Fin 2) => if x = 0 then (0 : ℝ) else s)) 0 = 1 := by
      unfold globalCoherenceCapital
      simp [Fin.sum_univ_two, hd1]
    exact ⟨hJ, hlp0, hlp1, hglob⟩
  · dsimp only
    have hJ : ∀ (s : ℝ) (x y : Fin 2),
        (if x = 0 ∧ y = 1 then Real.sin (2 * s) else if x = 1 ∧ y = 0 then -Real.sin (2 * s) else 0) =
          -(if y = 0 ∧ x = 1 then Real.sin (2 * s) else if y = 1 ∧ x = 0 then -Real.sin (2 * s) else 0) := by
      intro s x y
      rcases fin2_eq_zero_or_one x with rfl | rfl <;> rcases fin2_eq_zero_or_one y with rfl | rfl <;> simp
    have hloc : ∀ (t : ℝ) (x : Fin 2),
        localCoherenceProduction (fun s (x : Fin 2) => if x = 0 then Real.cos s ^ 2 else Real.sin s ^ 2)
          (fun s (x y : Fin 2) => if x = 0 ∧ y = 1 then Real.sin (2 * s) else if x = 1 ∧ y = 0 then -Real.sin (2 * s) else 0)
          t x = 0 := by
      intro t x
      rcases fin2_eq_zero_or_one x with rfl | rfl
      · unfold localCoherenceProduction
        simp only [↓reduceIte, Fin.sum_univ_two, Fin.reduceEq, and_true, true_and, zero_add]
        have hdc : HasDerivAt (fun s => Real.cos s ^ 2) (-Real.sin (2 * t)) t := by
          have h := (Real.hasDerivAt_cos t).fun_pow 2
          convert h using 1
          rw [Real.sin_two_mul]; ring
        rw [hdc.deriv]; ring
      · unfold localCoherenceProduction
        simp only [Fin.reduceEq, ↓reduceIte, Fin.sum_univ_two, and_false, and_true, true_and, add_zero]
        have hds : HasDerivAt (fun s => Real.sin s ^ 2) (Real.sin (2 * t)) t := by
          have h := (Real.hasDerivAt_sin t).fun_pow 2
          convert h using 1
          rw [Real.sin_two_mul]; ring
        rw [hds.deriv]; ring
    have hglob : ∀ t : ℝ,
        globalCoherenceCapital (fun s (x : Fin 2) => if x = 0 then Real.cos s ^ 2 else Real.sin s ^ 2) t = 1 ∧
        deriv (globalCoherenceCapital (fun s (x : Fin 2) => if x = 0 then Real.cos s ^ 2 else Real.sin s ^ 2)) t = 0 := by
      intro t
      have hfn : globalCoherenceCapital (fun s (x : Fin 2) => if x = 0 then Real.cos s ^ 2 else Real.sin s ^ 2) =
          fun _ => 1 := by
        ext s
        unfold globalCoherenceCapital
        simp only [Fin.sum_univ_two, ↓reduceIte, Fin.reduceEq]
        linarith [Real.sin_sq_add_cos_sq s]
      rw [hfn]
      exact ⟨rfl, (hasDerivAt_const t (1 : ℝ)).deriv⟩
    exact ⟨hJ, hloc, hglob⟩
  · dsimp only
    have h2 : localEvo (fun a b c : ℤ => a + b + c) 2 (fun _ => 0) 0 =
        localEvo (fun a b c : ℤ => a + b + c) 2 (fun y => if y = 3 then 1 else 0) 0 := by
      simp [localEvo]
    have h3u : localEvo (fun a b c : ℤ => a + b + c) 3 (fun _ => 0) 0 = 0 := by
      simp [localEvo]
    have h3v : localEvo (fun a b c : ℤ => a + b + c) 3 (fun y => if y = 3 then 1 else 0) 0 = 1 := by
      simp [localEvo]
    exact ⟨h2, h3u, h3v, by rw [h3u, h3v]; norm_num⟩

/-- **THEOREM 4 (`.unrooted`; names `Foundation.Rung0.capital`, `Coupling`, and in `(4b-iii)`
includes a static 1-site untwisted `lam = 0` sanity bridge to `MotherSpine.su2TwistedEnergy` /
`SpineSU2.su2Energy`, while multi-site nonzero-flux densities remain unrooted):**
Conditional Graph Continuity Telescoping (If `0 ≤ localCoherenceProduction` At Every Site, Then
Global Intelligence Flux `I ≥ 0`), Static 1-Site Spine Slice Bridge, Independent Discrete
Nearest-Neighbor Causal Light-Cone on `ℤ`, & Concrete Witnesses. -/
theorem local_causal_coherence_continuity_and_global_intelligence_flux :
    -- (4a) Conditional graph continuity, flux telescoping, strict-positivity iff, & slice monotonicity (.mathematics)
    (∀ {N : ℕ} (c : ℝ → Fin N → ℝ) (J : ℝ → Fin N → Fin N → ℝ),
      (∀ s x y, J s x y = -J s y x) →
      (∀ t : ℝ, (∀ x, DifferentiableAt ℝ (fun s => c s x) t) →
        ∑ x : Fin N, ∑ y : Fin N, J t x y = 0 ∧
        deriv (globalCoherenceCapital c) t = ∑ x : Fin N, localCoherenceProduction c J t x ∧
        ((∀ x, 0 ≤ localCoherenceProduction c J t x) →
          0 ≤ deriv (globalCoherenceCapital c) t ∧
          ((∃ x, 0 < localCoherenceProduction c J t x) ↔ 0 < deriv (globalCoherenceCapital c) t)) ∧
        ((∀ x, localCoherenceProduction c J t x = 0) →
          deriv (globalCoherenceCapital c) t = 0)) ∧
      (∀ t₁ t₂ : ℝ, t₁ ≤ t₂ →
        (∀ s ∈ Set.Icc t₁ t₂, ∀ x, DifferentiableAt ℝ (fun r => c r x) s) →
        (∀ s ∈ Set.Icc t₁ t₂, ∀ x, 0 ≤ localCoherenceProduction c J s x) →
        globalCoherenceCapital c t₁ ≤ globalCoherenceCapital c t₂)) ∧
    -- (4b) Direct bridge to UniversalCoherence (with flux J), Module 25 1-site Jacobi-Noether boundary, & static lam = 0 SpineSU2 slice
    ((∀ {N : ℕ} (I ρ : ℝ → Fin N → ℝ) (J : ℝ → Fin N → Fin N → ℝ) (t : ℝ),
        (∀ s x y, J s x y = -J s y x) →
        (∀ x, DifferentiableAt ℝ (fun s => I s x) t) →
        (∀ x, DifferentiableAt ℝ (fun s => ρ s x) t) →
        let c : ℝ → Fin N → ℝ := fun s x => capital (I s x) (ρ s x)
        (∀ x, localCoherenceProduction c J t x =
          UniversalCoherence.capitalProduction (fun s => I s x) (fun s => ρ s x) t +
            ∑ y : Fin N, J t x y) ∧
        deriv (globalCoherenceCapital c) t = ∑ x : Fin N, localCoherenceProduction c J t x ∧
        deriv (globalCoherenceCapital c) t =
          ∑ x : Fin N, UniversalCoherence.capitalProduction (fun s => I s x) (fun s => ρ s x) t ∧
        ((∀ x, UniversalCoherence.CapitalLegalAt (fun s => I s x) (fun s => ρ s x) t) →
          0 ≤ deriv (globalCoherenceCapital c) t) ∧
        ((∀ x, 0 ≤ localCoherenceProduction c J t x) →
          0 ≤ deriv (globalCoherenceCapital c) t)) ∧
     (∀ {N M D : ℕ} (p lam : ℝ) (K : Matrix (Fin N) (Fin N) ℝ)
        (A : Matrix (Fin D) (Fin D) ℝ), Aᵀ = -A →
        ∀ (z : ℝ → Fin N → Fin D → ℝ) (Ω : ℝ → Fin M → Matrix (Fin D) (Fin D) ℝ) (t : ℝ),
          (∀ i k, HasDerivAt (fun s => z s i k) ((A *ᵥ z t i) k) t) →
          (∀ a i j, HasDerivAt (fun s => Ω s a i j) ((A * Ω t a - Ω t a * A) i j) t) →
          0 < Matrix.trace (gramMatrix (z t)) →
          0 < ZeroNNFrontier.frobSq (gramMatrix (z t)) →
          0 < Matrix.trace (gaugeGram (Ω t)) →
          0 < ZeroNNFrontier.frobSq (gaugeGram (Ω t)) →
          let c : ℝ → Fin 1 → ℝ := fun s _ => unifiedCoherenceCapital p lam K (z s) (Ω s)
          let J : ℝ → Fin 1 → Fin 1 → ℝ := fun _ _ _ => 0
          localCoherenceProduction c J t 0 = 0 ∧
          deriv (globalCoherenceCapital c) t = 0) ∧
     (∀ {N M : ℕ} (p : ℝ) (K : Coupling (Fin N)) (q : Fin N → Quaternion ℝ)
        (hq : ∀ i, Quaternion.normSq (q i) = 1)
        (Ω : Fin M → Matrix (Fin 4) (Fin 4) ℝ),
        0 < N →
        let c : ℝ → Fin 1 → ℝ := fun _ _ =>
          unifiedCoherenceCapital p 0 (Matrix.of fun i j => Kr K i j) (fun i => quatCoords (q i)) Ω
        globalCoherenceCapital c 0 =
          normalizedSpatialCapital p (Matrix.of fun i j => Kr K i j) (fun i => quatCoords (q i)) ∧
        globalCoherenceCapital c 0 =
          (1 / (N : ℝ)) * su2TwistedCoherenceCapital p K (fun _ _ => 1)
            (fun _ _ => map_one Quaternion.normSq) q hq ∧
        globalCoherenceCapital c 0 =
          (1 / (N : ℝ)) * capital (-(1 / 2 : ℝ) * SpineSU2.su2Energy K (su2UnitStateOfQuat q hq))
            ((participationRatio (gramMatrix (fun i => quatCoords (q i)))) ^ p))) ∧
    -- (4c) Independent discrete nearest-neighbor causal cone (domain of dependence & horizon on ℤ, .mathematics)
    (∀ {α : Type*} (F : α → α → α → α) (n : ℕ) (u v : ℤ → α) (x₀ : ℤ),
      ((∀ y : ℤ, |y - x₀| ≤ (n : ℤ) → u y = v y) → localEvo F n u x₀ = localEvo F n v x₀) ∧
      (∀ y₀ : ℤ, (∀ y : ℤ, y ≠ y₀ → u y = v y) → (n : ℤ) < |y₀ - x₀| →
        localEvo F n u x₀ = localEvo F n v x₀)) ∧
    -- (4d) Concrete witnesses: N = 2 dissipative flux, N = 2 wave exchange, & sharp discrete causal cone on ℤ
    ((let c : ℝ → Fin 2 → ℝ := fun s x => if x = 0 then 0 else s
      let J : ℝ → Fin 2 → Fin 2 → ℝ := fun _ x y =>
        if x = 0 ∧ y = 1 then 1 else if x = 1 ∧ y = 0 then -1 else 0
      (∀ s x y, J s x y = -J s y x) ∧
      localCoherenceProduction c J 0 0 = 1 ∧
      localCoherenceProduction c J 0 1 = 0 ∧
      deriv (globalCoherenceCapital c) 0 = 1) ∧
     (let c : ℝ → Fin 2 → ℝ := fun s x => if x = 0 then Real.cos s ^ 2 else Real.sin s ^ 2
      let J : ℝ → Fin 2 → Fin 2 → ℝ := fun s x y =>
        if x = 0 ∧ y = 1 then Real.sin (2 * s) else if x = 1 ∧ y = 0 then -Real.sin (2 * s) else 0
      (∀ s x y, J s x y = -J s y x) ∧
      (∀ t x, localCoherenceProduction c J t x = 0) ∧
      (∀ t, globalCoherenceCapital c t = 1 ∧ deriv (globalCoherenceCapital c) t = 0)) ∧
     (let F : ℤ → ℤ → ℤ → ℤ := fun a b c => a + b + c
      let u₀ : ℤ → ℤ := fun _ => 0
      let v₀ : ℤ → ℤ := fun y => if y = 3 then 1 else 0
      localEvo F 2 u₀ 0 = localEvo F 2 v₀ 0 ∧
      localEvo F 3 u₀ 0 = 0 ∧
      localEvo F 3 v₀ 0 = 1 ∧
      localEvo F 3 u₀ 0 ≠ localEvo F 3 v₀ 0)) := by
  refine ⟨thm4_a, thm4_b, ?_, thm4_d⟩
  intro α F n u v x₀
  refine ⟨localEvo_causal_cone F n u v x₀, ?_⟩
  intro y₀ hpoint hfar
  refine localEvo_causal_cone F n u v x₀ fun y hy => hpoint y ?_
  intro hy0
  subst hy0
  omega

end CausalContinuity

/-! ## Registered Rung-0 NodeMeta Entries -/

section RegisteredNodes

def node_inertial_kuramoto_energy_balance_and_linear_wave_limit : NodeMeta :=
  { decl := ``inertial_kuramoto_energy_balance_and_linear_wave_limit,
    rung := 0, kind := .proven, root := .unrooted,
    imports := [
      "MODEL: posits second-order inertial Kuramoto dynamics (LT-35) with arbitrary real inertia I_i, damping γ_i, and symmetric real couplings K_ij over Foundation.Rung0.kuramotoEnergy (which matches Spine.energy on NNReal Kr K at unit amplitude via Spine.energy_unit_eq_kuramoto, while signed real K and the inertial kinetic term are unrooted extensions)",
      "SCOPE: pointwise HasDerivAt identities along assumed differentiable curves (no ODE existence theorem); (1c) is a static O(Δθ⁴) quadratic-vs-cosine energy proximity inequality, not a dynamical small-amplitude convergence limit; strict dissipation requires γ > 0 (disjoint from the conservative γ = 0 wave/Lorentz regime)"
    ],
    title := "INERTIAL KURAMOTO ENERGY BALANCE, CONSERVATIVE WAVE BOUNDARY & STATIC QUADRATIC PROXIMITY (LT-35): defines inertialKuramotoEnergy on Foundation.Rung0.kuramotoEnergy; for symmetric K_ij = K_ji proves exact pointwise HasDerivAt dE/dt = -∑ γ_i ω_i² (≤ 0 when 0 ≤ γ_i, vanishing iff ∀ i, γ_i = 0 ∨ ω_i = 0; pointwise HasDerivAt ... 0 t when γ ≡ 0); proves global lower bound and kinetic ceiling for 0 ≤ I_i; proves quadratic linear-wave energy balance (K symmetric), nonnegativity (0 ≤ I_i, 0 ≤ K_ij), and static O(Δθ⁴) nonlinear energy proximity 0 ≤ E_quad - ΔE_kur ≤ (1/48) ∑ K_ij (θ_j - θ_i)⁴ (0 ≤ K_ij); plus n = 2 all-time harmonic wave and t = 0 damped tangent-line (nonzero sin(∓π/2) torque) witnesses",
    paper := "Foundation/Rung0_Substrate/InertialWaveMinkowskiAndCausalContinuity.lean (Module 28, Part 1 — LT-35)" }

def node_discrete_lattice_dispersion_subluminal_speed_and_O_h2_correction : NodeMeta :=
  { decl := ``discrete_lattice_dispersion_subluminal_speed_and_O_h2_correction,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: latticeOmegaSq c h k is posited as the separable cubic-lattice dispersion definition in general dimension d (1D discrete wave-equation eigenmode iff proven and linked to latticeOmegaSq at d = 1; latticeOmega1D linked to latticeOmegaSq/latticeOmega at d = 1)",
      "SCOPE: general-d bound ω(k) ≤ c‖k‖₂ is a phase-velocity bound only; group velocity |v_g| ≤ c is proven only for the 1D signed branch latticeOmega1D; no continuous-time signal-speed or Lieb-Robinson bound is proven; conservative γ = 0 wave regime"
    ],
    title := "1D DISCRETE WAVE EIGENMODE, POSITED d-DIM PHASE-VELOCITY SUBLUMINAL BOUND, 1D GROUP VELOCITY & EXACT O(h²) DISPERSION LAW (LT-39): for h ≠ 0 proves 1D plane wave cos(kx - ωt) solves the exact discrete-space second-order wave equation for all (x, t) iff ω² = (4c²/h²) sin²(kh/2) = latticeOmegaSq c h (const k); proves phase-velocity bound ω(k) ≤ c‖k‖₂ with strict inequality ω²(k) < c²∑k_μ² for every nonzero k; ties latticeOmega1D² = latticeOmegaSq and |latticeOmega1D| = latticeOmega at d = 1 and proves exact 1D group velocity v_g(k) = c cos(kh/2) with |v_g| ≤ c, v_g(0) = c, and Brillouin-zone freeze v_g(π/h) = 0; proves exact global two-sided O(h²) dispersion bounds c²∑k_μ² - (c²h²/12)∑k_μ⁴ ≤ ω²(k) ≤ c²∑k_μ² - (c²h²/12)∑k_μ⁴ + (c²h⁴/360)∑k_μ⁶; plus concrete d = 1, c = 1, h = 1, k = π, ω = 2 witness",
    paper := "Foundation/Rung0_Substrate/InertialWaveMinkowskiAndCausalContinuity.lean (Module 28, Part 2 — LT-39)" }

def node_minkowski_metric_signature_lorentz_boosts_and_dalembertian_invariance : NodeMeta :=
  { decl := ``minkowski_metric_signature_lorentz_boosts_and_dalembertian_invariance,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: flat Minkowski metric η(c) = diag(-c², 1, ..., 1) is defined directly for arbitrary c > 0 (not derived from discrete lattice dispersion in this module)",
      "SCOPE: 1-parameter collinear boost subgroup along axis 1 only (no Thomas-Wigner rotations); (3c-i) is an algebraic matrix-trace congruence tr(η⁻¹ Λᵀ H Λ) = tr(η⁻¹ H) (no multivariate C² chain rule); (3c-ii) verifies 1+1D homogeneous traveling-wave solutions f(x-ct)+g(x+ct); conservative γ = 0 regime (viscous damping is not boost-covariant)"
    ],
    title := "FLAT MINKOWSKI METRIC, COLLINEAR LORENTZ BOOST SUBGROUP, ALGEBRAIC HESSIAN TRACE CONGRUENCE & POSITIVE ENERGY VS INVARIANT LAGRANGIAN (LT-39): defines η(c) = diag(-c², 1, ..., 1) and proves signature (-, +, ..., +), exact inverse η η⁻¹ = 1, nonzero null light-cone witness contrasting Euclidean x = 0 uniqueness, and standalone proper-time factor inequality; proves 1-parameter collinear axis-1 boost subgroup identities Λ(c, 0) = 1, Λᵀ η Λ = η, Λ η⁻¹ Λᵀ = η⁻¹, subluminal velocity-addition barrier |v₁ ⊕ v₂| < c, collinear group law Λ(v₁)Λ(v₂) = Λ(v₁ ⊕ v₂), and future-light-cone Doppler preservation; proves algebraic Hessian matrix-trace congruence tr(η⁻¹ Λᵀ H Λ) = tr(η⁻¹ H) and 1+1D homogeneous d'Alembert kernel traveling-wave boost invariance with explicit -(1/c²)u_tt + u_xx = 0; proves E² - c²p² Casimir alongside positive-definite energy density T⁰⁰ ≥ 0 (+ sign) vs pullback-invariant Lagrangian L (- sign); plus concrete 1+1D boost composition and T⁰⁰ ≠ T⁰⁰' vs L = L' witnesses",
    paper := "Foundation/Rung0_Substrate/InertialWaveMinkowskiAndCausalContinuity.lean (Module 28, Part 3 — LT-39)" }

def node_local_causal_coherence_continuity_and_global_intelligence_flux : NodeMeta :=
  { decl := ``local_causal_coherence_continuity_and_global_intelligence_flux,
    rung := 0, kind := .proven, root := .unrooted,
    imports := [
      "MODEL: conditional continuity telescoping for arbitrary differentiable site densities c and complete-graph antisymmetric edge flux J (no spatial locality or metric-cone constraint on J), bridged to Foundation.Rung0.capital, UniversalCoherence.CapitalLegalAt, and a static 1-site lam = 0 untwisted Spine slice",
      "SCOPE: conditional under assumed sitewise 0 ≤ localCoherenceProduction; (4c) is a synchronous discrete-time nearest-neighbor cellular-automaton cone on ℤ mathematically independent of (c, J) (not a continuous-time Lieb-Robinson signal-speed bound); (4b-iii) is a static 1-site Fin 1 lam = 0 untwisted Spine consistency slice and does not root multi-site nonzero-flux densities"
    ],
    title := "CONDITIONAL GRAPH CONTINUITY TELESCOPING (IF ∂_μ J_C^μ ≥ 0 AT EVERY SITE, THEN GLOBAL I ≥ 0), STATIC 1-SITE SPINE SLICE BRIDGE & INDEPENDENT DISCRETE CAUSAL CONE: for arbitrary antisymmetric flux J on complete graph Fin N, proves ∑_x ∑_y J(t,x,y) = 0, exact global Intelligence Flux dC_tot/dt = ∑_x localCoherenceProduction, conditional local-to-global I ≥ 0 with strict-positivity iff under assumed sitewise nonnegativity, and slice monotonicity C_tot(t₁) ≤ C_tot(t₂); bridges multi-site factored capital with flux J to Foundation.Rung0.capital and UniversalCoherence.CapitalLegalAt; embeds Module 25 1-site zero-flux Jacobi-Noether boundary on its nondegenerate Gram locus; includes static 1-site lam = 0 untwisted (r ≡ 1) unit-quaternion slice bridge from unifiedCoherenceCapital to MotherSpine.su2TwistedEnergy and SpineSU2.su2Energy; independently proves exact discrete synchronous nearest-neighbor causal cone on ℤ; plus concrete N = 2 dissipative flux, conservative wave-exchange, and sharp causal-cone witnesses",
    paper := "Foundation/Rung0_Substrate/InertialWaveMinkowskiAndCausalContinuity.lean (Module 28, Part 4)" }

end RegisteredNodes

end

end Foundation.Rung0.InertialWaveMinkowski
