/-
Rung 2 (matter / 3D) — O(3) SKYRME ELECTRIC/MAGNETIC LORENTZ LAWS, EXACT GYROTROPIC RODRIGUES
FLOW, CUBIC–QUINTIC COHERENCE SOLITON ANTI-COLLAPSE, & DISCRETE U(1) ELECTRON CONTINUITY
(Module 33).

Formalizes the exact differential-geometric, algebraic, variational, and finite-graph conservation
laws underlying the 4-law continuous-field matter/electromagnetism/electron dynamics (paired with
the live WebGPU/WebGL2 continuous-field sandbox `experiments/lattice_physics/webgpu_cosmos/`):

1. **O(3) Skyrme–Maxwell Electric/Magnetic Lorentz Laws & Exact Gyrotropic Rodrigues Flow
   (`skyrme_s2_electric_magnetic_lorentz_and_gyrotropic_rodrigues_laws`,
   `rung := 2, root := .mathematics`):**
   For a unit spin vector `n : Fin 3 → ℝ` (`dot3 n n = 1`) and tangent vectors `nx, ny, v : Fin 3 → ℝ`
   (`dot3 n nx = 0`, `dot3 n ny = 0`, `dot3 n v = 0`), with topological charge scalar
   `skyrmeQ n nx ny := dot3 n (cross3 nx ny)` and density
   `skyrmeRhoB n nx ny := -skyrmeQ n nx ny / (4 * π)`:
   - **(1a) Tangency Collapse of `nx × ny` on `S²`:**
     Proves `cross3 nx ny = skyrmeQ n nx ny • n`, so the `TS²` tangent projection of `nx × ny`
     vanishes identically (`cross3 nx ny - dot3 (cross3 nx ny) n • n = 0`). (Informally, in the
     continuum Euler–Lagrange variation of `∫ A₀ ρ_B d²x`, this is why a constant electrostatic
     gauge shift `A₀ ↦ A₀ + c` exerts zero tangent force on `S²`.)
   - **(1b) Electric Lorentz Force (`F_E = (q_p / (4π)) [ (∂_x A₀)(n × n_y) - (∂_y A₀)(n × n_x) ]`):**
     Proves:
     1. Exact `S²` tangency (`dot3 n F_E = 0`, unconditionally);
     2. Exact collective-coordinate translation projections under `(-nx, -ny)` with `E = -∇A₀`:
        `dot3 (-nx) F_E = q_p * (-dAx) * skyrmeRhoB n nx ny` and
        `dot3 (-ny) F_E = q_p * (-dAy) * skyrmeRhoB n nx ny`;
     3. Exact topological-charge antisymmetry under axis swap (`skyrmeRhoB n ny nx = -skyrmeRhoB n nx ny`)
        and exact antipodal charge-conjugation sign reversal under `(n, nx, ny) ↦ (-n, -nx, -ny)`:
        `skyrmeRhoB (-n) (-nx) (-ny) = -skyrmeRhoB n nx ny` and BOTH `x`- and `y`-translation
        projections of `F_E` flip sign identically.
   - **(1c) Gyrotropic Magnetic Lorentz Force (`F_B = (q_B * B_z) • (n × v)`):**
     Proves:
     1. Exact `S²` tangency (`dot3 n F_B = 0`);
     2. Strictly zero mechanical work (`dot3 v F_B = 0`, exact kinetic-energy conservation);
     3. Exact perpendicular `v × B` collective-coordinate force for a translating texture
        `v = -vx • nx - vy • ny`:
        `dot3 (-nx) F_B = (4 * π * q_B) * skyrmeRhoB n nx ny * B_z * vy` and
        `dot3 (-ny) F_B = -(4 * π * q_B) * skyrmeRhoB n nx ny * B_z * vx`;
     4. Exact collective-velocity orthogonality `vx * F_Bx + vy * F_By = 0`;
     5. Exact antipodal charge-conjugation sign reversal under `(n, nx, ny) ↦ (-n, -nx, -ny)` on
        BOTH `x`- and `y`-components of the collective magnetic Lorentz force (opposite cyclotron
        curvature for `Q = +1` vs. `Q = -1`).
   - **(1d) Exact Gyrotropic Rodrigues Flow (`R(θ; n) v = cos θ • v + sin θ • (n × v)`):**
     For `dot3 n n = 1` and `dot3 n v = 0`:
     1. Preserves `S²` tangency identically (`dot3 n (R(θ; n) v) = 0`);
     2. Preserves kinetic speed squared identically (`dot3 (R(θ; n) v) (R(θ; n) v) = dot3 v v`);
     3. Forms an exact 1-parameter rotation group (`R(0; n) v = v` and
        `R(θ₂; n) (R(θ₁; n) v) = R(θ₁ + θ₂; n) v`);
     4. Solves the exact frozen-`n` gyrotropic magnetic ODE for ALL `t : ℝ` and all `qB, Bz : ℝ`:
        `HasDerivAt (fun s => R(s * qB * Bz; n) v i) (skyrmeMagneticForce qB Bz n (R(t * qB * Bz; n) v) i) t`
        (and specifically has derivative `(cross3 n v) i` at `θ = 0`).
   - **(1e) Concrete Proton & Antiproton Non-Vacuity Witnesses:**
     Verified at `n0 = ![0, 0, 1]`, `nx0 = ![1, 0, 0]`, `ny0 = ![0, -1, 0]`, `v0 = -5 • nx0 - 7 • ny0`
     (`dot3 n0 v0 = 0`, proton `rhoB = 1/(4π) > 0`, electric projection `+2`, magnetic projections
     `(+21, -15)`, explicit quarter-turn vector `R(π/2; n0) v0 = ![-7, -5, 0]` with `‖·‖² = 74`),
     and antipodal antiproton `(-n0, -nx0, -ny0)` (`rhoB = -1/(4π) < 0`, electric projection `-2`,
     magnetic projections `(-21, +15)`).

2. **Cubic–Quintic Coherence Soliton Anti-Collapse, Symbolic Probability-Current Vorticity, &
   Discrete U(1) Electron Continuity (`cubic_quintic_soliton_vorticity_and_discrete_u1_continuity`,
   `rung := 2, root := .mathematics`):**
   - **(2a) Cubic–Quintic Coherence Soliton Anti-Collapse, Saturation Density, & Stability Regimes:**
     For `V(ρ) := -(g₂ / 2) ρ² + (g₄ / 3) ρ³`, `V_nl(ρ) := -g₂ ρ + g₄ ρ²`, and
     `e(ρ) := -(g₂ / 2) ρ + (g₄ / 3) ρ²` with `0 < g₂`, `0 < g₄`:
     1. Exact `HasDerivAt` variational link: `∀ ρ, HasDerivAt (cqPotential g₂ g₄) (cqChemPotential g₂ g₄ ρ) ρ`;
     2. Exact compressibility derivative: `∀ ρ, HasDerivAt (cqChemPotential g₂ g₄) (-g₂ + 2 * g₄ * ρ) ρ`;
     3. Exact potential-to-energy-per-particle link: `∀ ρ, cqPotential g₂ g₄ ρ = ρ * cqEnergyPerParticle g₂ g₄ ρ`
        and `∀ ρ ≠ 0, cqEnergyPerParticle g₂ g₄ ρ = cqPotential g₂ g₄ ρ / ρ`;
     4. Exact algebraic factorization & global anti-collapse lower bound on `ρ ≥ 0`:
        `cqPotential g₂ g₄ ρ + g₂³ / (6 g₄²) = (g₄ ρ - g₂)² (2 g₄ ρ + g₂) / (6 g₄²)`,
        `-(g₂³ / (6 g₄²)) ≤ cqPotential g₂ g₄ ρ`, attained uniquely on `ρ ≥ 0` at `ρ = g₂ / g₄`;
     5. Exact completion of squares & unique free-droplet self-binding equilibrium on `e(ρ)`:
        `cqEnergyPerParticle g₂ g₄ ρ + 3 g₂² / (16 g₄) = (g₄ / 3) (ρ - 3 g₂ / (4 g₄))²`,
        `-(3 g₂² / (16 g₄)) ≤ cqEnergyPerParticle g₂ g₄ ρ`, attained uniquely at `ρ_* = 3 g₂ / (4 g₄)`
        with strictly negative binding energy `-(3 g₂² / (16 g₄)) < 0`;
     6. Exact stability-band characterizations:
        - Compressibility sign iff: `g₂ / (2 g₄) < ρ ↔ 0 < -g₂ + 2 g₄ ρ` and
          `ρ < g₂ / (2 g₄) ↔ -g₂ + 2 g₄ ρ < 0`;
        - Exact Bogoliubov sound-speed-squared (`ρ V_nl'(ρ)`) focusing window on `ρ ≥ 0`:
          `ρ * (-g₂ + 2 g₄ ρ) < 0 ↔ 0 < ρ ∧ ρ < g₂ / (2 g₄)`;
        - Positive interior compressibility at equilibrium: `-g₂ + 2 g₄ (3 g₂ / (4 g₄)) = (1 / 2) g₂ > 0`.
   - **(2b) Symbolic Algebraic Complex Probability-Current Vorticity Identity:**
     For 8 real derivative symbols `(u, v, ux, uy, vx, vy, uxy, vxy : ℝ)` representing the unscaled
     current `J_e = Im(ψ* ∇ψ) = u ∇v - v ∇u` with commuting mixed partials (`u_xy = u_yx`,
     `v_xy = v_yx`), proves algebraically that all second-derivative terms cancel:
       `(ux * vy + u * vxy - vx * uy - v * uxy) - (uy * vx + u * vxy - vy * ux - v * uxy)`
         `= 2 * (ux * vy - uy * vx)`.
     (Note: this matches the unscaled `curl_J` source in `webgpu_cosmos`, where the kinetic factor
     `2κ = 1/m_e` is absorbed into `alpha_B`, whereas `(2c)` uses the `2κ`-scaled bond probability
     current `J_{ij} = 2κ W_{ij} (u_i w_j - w_i u_j)` required for `d/dt |ψ_i|² + ∑_j J_{ij} = 0`.)
   - **(2c) Exact Discrete U(1) Schrödinger Local Continuity & Global Norm Conservation (`η_e = 0`, Algebraic + Pointwise Temporal `HasDerivAt`):**
     On any finite symmetric weighted graph `(n : ℕ, W : Fin n → Fin n → ℝ)` (`∀ i j, W i j = W j i`),
     for arbitrary kinetic stiffness `κ : ℝ`, arbitrary real site potential `V : Fin n → ℝ`
     (including arbitrary coupled nonlinear potentials `-q_e A₀ - g₂ |ψ_i|² + g₄ |ψ_i|⁴ - μ_e`), and
     complex wavefield `ψ_i = u_i + i w_i` with `2κ`-scaled bond current
     `discU1BondCurrent W κ u w i j := 2 * κ * W i j * (u i * w j - w i * u j)`:
     1. Exact bond antisymmetry: `∀ i j, discU1BondCurrent W κ u w i j = -discU1BondCurrent W κ u w j i`;
     2. Exact algebraic site-by-site continuity & global zero-sum identity;
     3. Exact pointwise temporal `HasDerivAt` continuity and norm conservation: for ANY
        differentiable curves `u, w : ℝ → Fin n → ℝ` and time-dependent real site potential
        `V_t : ℝ → Fin n → ℝ` solving the conservative Schrödinger ODE at `t₀ : ℝ`
        (`HasDerivAt (fun t => u t i) (discSchrodingerHw W κ (V_t t₀) (w t₀) i) t₀` and
         `HasDerivAt (fun t => w t i) (-discSchrodingerHu W κ (V_t t₀) (u t₀) i) t₀`):
        - `∀ i, HasDerivAt (fun t => (u t i) ^ 2 + (w t i) ^ 2) (-∑ j, discU1BondCurrent W κ (u t₀) (w t₀) i j) t₀`,
        - `HasDerivAt (fun t => ∑ i, ((u t i) ^ 2 + (w t i) ^ 2)) 0 t₀`.
   - **(2d) Concrete Non-Vacuity Witnesses:**
     Verifies cubic–quintic equilibrium at `(g₂, g₄) = (4, 3)` (`cqPotential 4 3 (4/3) = -32/27`,
     `cqEnergyPerParticle 4 3 1 = -1 < 0`, `HasDerivAt (cqChemPotential 4 3) 2 1` with `0 < 2`),
     opposite `m = ±1` vortex Jacobians `complexVorticity 1 0 0 1 = 2` and `complexVorticity 1 0 0 (-1) = -2`,
     and `n = 2` graph U(1) continuity at `W₂ = !![0, 1; 1, 0]`, `κ = 1`, `u₂ = ![1, 0]`, `w₂ = ![0, 1]`,
     `V₂ = ![3, -5]` (`J 0 1 = 2`, `J 1 0 = -2`, site rates `-2` and `+2`, explicit local continuity
     `(-2) + 2 = 0` and `2 + (-2) = 0`, and global sum `= 0`).

HARD BOUNDARY (do not round up):
- **Pointwise / algebraic / finite-graph scope only:** This module proves exact pointwise vector
  identities and frozen-`n` ODE flow on `ℝ³` / `S²`, exact 1D real calculus (`HasDerivAt`) and
  algebraic bounds for the cubic–quintic potential, symbolic algebraic second-derivative cancellation
  for `(∇ × J_e)_z`, and exact algebraic + pointwise `HasDerivAt` conservation for the conservative
  (`η_e = 0`) finite-graph discrete Schrödinger ODE.
- **Informal physical links & normalization conventions:**
  1. In `(1a)`, the continuum Euler–Lagrange derivation linking `∫ A₀ ρ_B d²x` under `A₀ ↦ A₀ + c`
     to `c (nx × ny)` is informal physical motivation; Lean proves the vector identity
     `nx × ny = skyrmeQ n nx ny • n` and zero `TS²` projection directly.
  2. In `(2b)`, neither the 2D product rule (`fderiv`) nor Schwarz's symmetry of mixed partials is
     formalized in Lean; `(2b)` is a symbolic algebraic identity on 8 real partial-derivative symbols.
  3. `(2b)` (and GPU `curl_J`) uses the unscaled current `J_e = Im(ψ* ∇ψ)` (absorbing `2κ = 1/m_e`
     into `alpha_B`), whereas `(2c)` uses the `2κ`-scaled bond probability current
     `discU1BondCurrent = 2 κ W_{ij} (u_i w_j - w_i u_j)`.
- **What is NOT formalized here:**
  1. Global continuum PDE existence, uniqueness, Sobolev regularity, or time-step CFL stability of
     the explicit GPU RK2 / leapfrog / Sobel-stencil scheme in `webgpu_cosmos/`;
  2. Homotopy quantization `Q = ∫ ρ_B d²x ∈ ℤ` from `π₂(S²) ≅ ℤ` or 2D Derrick/Skyrme soliton
     existence theorems;
  3. Full 3D Maxwell curl-curl equations or radiative Abraham–Lorentz self-force asymptotics;
  4. Interactive GPU sandbox damping, smoothing, and safety-guard terms — specifically nuclear
     inverse-inertia scaling (`0.42`), Kelvin–Voigt velocity smoothing (`0.055 * lap_v`), nuclear force
     clamp (`|F_n| ≤ 2.5`), nuclear relativistic speed cap (`|v_mid| ≤ 0.22`), electron radiative
     relaxation (`η_e > 0`), electron amplitude clamp (`|ψ| ≤ 1.6`), and the neutral recombination
     seed term `vac_amp`. Theorem 2c strictly proves conservation for the conservative `η_e = 0`
     Hamiltonian ODE without external source or clamp terms.
- **Rooting classification:** Both theorems are honestly marked `root := .mathematics` (pure
  Euclidean 3-vector geometry, real analysis, and finite-graph linear algebra, with no claim of
  derivation from Rung-0 Spine constants).
-/

import Mathlib
import Foundation.Meta

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung2.SkyrmeLorentzAndSolitons

open Foundation.Meta BigOperators

noncomputable section

/-! ## Section 1: 3D Euclidean Vector Algebra & O(3) Skyrme Electric / Magnetic Lorentz Laws -/

section SkyrmeLorentzGeometry

/-- Standard Euclidean dot product on `Fin 3 → ℝ`. -/
def dot3 (a b : Fin 3 → ℝ) : ℝ :=
  a 0 * b 0 + a 1 * b 1 + a 2 * b 2

/-- Standard Euclidean cross product on `Fin 3 → ℝ`. -/
def cross3 (a b : Fin 3 → ℝ) : Fin 3 → ℝ
  | ⟨0, _⟩ => a 1 * b 2 - a 2 * b 1
  | ⟨1, _⟩ => a 2 * b 0 - a 0 * b 2
  | ⟨2, _⟩ => a 0 * b 1 - a 1 * b 0

@[simp] lemma cross3_zero (a b : Fin 3 → ℝ) : cross3 a b 0 = a 1 * b 2 - a 2 * b 1 := rfl
@[simp] lemma cross3_one (a b : Fin 3 → ℝ) : cross3 a b 1 = a 2 * b 0 - a 0 * b 2 := rfl
@[simp] lemma cross3_two (a b : Fin 3 → ℝ) : cross3 a b 2 = a 0 * b 1 - a 1 * b 0 := rfl

/-- Pointwise Skyrme topological Jacobian scalar `q = n · (n_x × n_y)`. -/
def skyrmeQ (n nx ny : Fin 3 → ℝ) : ℝ :=
  dot3 n (cross3 nx ny)

/-- Pointwise Skyrme topological charge density `ρ_B = -n · (n_x × n_y) / (4π)`. -/
def skyrmeRhoB (n nx ny : Fin 3 → ℝ) : ℝ :=
  -skyrmeQ n nx ny / (4 * Real.pi)

/-- Gauge-invariant O(3) Skyrme electric Lorentz force density on `TS²`:
    `F_E = (q_p / (4π)) [ (∂_x A₀)(n × n_y) - (∂_y A₀)(n × n_x) ]`. -/
def skyrmeElectricForce (qp dAx dAy : ℝ) (n nx ny : Fin 3 → ℝ) : Fin 3 → ℝ :=
  (qp / (4 * Real.pi)) • (dAx • cross3 n ny - dAy • cross3 n nx)

/-- Work-free gyrotropic magnetic Lorentz force density on `TS²`:
    `F_B = (q_B * B_z) • (n × v)`. -/
def skyrmeMagneticForce (qB Bz : ℝ) (n v : Fin 3 → ℝ) : Fin 3 → ℝ :=
  (qB * Bz) • cross3 n v

/-- Exact norm- and tangency-preserving Rodrigues rotation of `v ∈ T_n S²` around `n ∈ S²`:
    `R(θ; n) v = cos θ • v + sin θ • (n × v)`. -/
def gyrotropicRodrigues (θ : ℝ) (n v : Fin 3 → ℝ) : Fin 3 → ℝ :=
  Real.cos θ • v + Real.sin θ • cross3 n v

/-- Exact `S²` tangency collapse: if `‖n‖² = 1` and `nx, ny ⊥ n`, then `nx × ny` is strictly
    parallel to `n`, namely `nx × ny = (n · (nx × ny)) • n`. -/
lemma cross3_tangent_parallel_to_n {n nx ny : Fin 3 → ℝ}
    (hn : dot3 n n = 1) (hx : dot3 n nx = 0) (hy : dot3 n ny = 0) :
    cross3 nx ny = skyrmeQ n nx ny • n := by
  unfold dot3 at hn hx hy
  ext i
  fin_cases i
  · change cross3 nx ny 0 = skyrmeQ n nx ny * n 0
    simp only [skyrmeQ, dot3, cross3_zero, cross3_one, cross3_two]
    linear_combination -(nx 1 * ny 2 - nx 2 * ny 1) * hn +
      (n 1 * ny 2 - n 2 * ny 1) * hx - (n 1 * nx 2 - n 2 * nx 1) * hy
  · change cross3 nx ny 1 = skyrmeQ n nx ny * n 1
    simp only [skyrmeQ, dot3, cross3_zero, cross3_one, cross3_two]
    linear_combination -(nx 2 * ny 0 - nx 0 * ny 2) * hn +
      (n 2 * ny 0 - n 0 * ny 2) * hx - (n 2 * nx 0 - n 0 * nx 2) * hy
  · change cross3 nx ny 2 = skyrmeQ n nx ny * n 2
    simp only [skyrmeQ, dot3, cross3_zero, cross3_one, cross3_two]
    linear_combination -(nx 0 * ny 1 - nx 1 * ny 0) * hn +
      (n 0 * ny 1 - n 1 * ny 0) * hx - (n 0 * nx 1 - n 1 * nx 0) * hy

/-- Direct corollary: the `TS²` tangent projection of `nx × ny` vanishes identically. -/
lemma cross3_tangent_projection_zero {n nx ny : Fin 3 → ℝ}
    (hn : dot3 n n = 1) (hx : dot3 n nx = 0) (hy : dot3 n ny = 0) :
    cross3 nx ny - dot3 (cross3 nx ny) n • n = 0 := by
  have hpar := cross3_tangent_parallel_to_n hn hx hy
  have hsym : dot3 (cross3 nx ny) n = skyrmeQ n nx ny := by
    simp only [skyrmeQ, dot3]
    ring
  rw [hsym, hpar, sub_self]

lemma skyrmeElectricForce_tangent (qp dAx dAy : ℝ) (n nx ny : Fin 3 → ℝ) :
    dot3 n (skyrmeElectricForce qp dAx dAy n nx ny) = 0 := by
  simp only [skyrmeElectricForce, dot3, Pi.smul_apply, Pi.sub_apply, smul_eq_mul,
    cross3_zero, cross3_one, cross3_two]
  ring

lemma skyrmeElectricForce_proj_x (qp dAx dAy : ℝ) (n nx ny : Fin 3 → ℝ) :
    dot3 (-nx) (skyrmeElectricForce qp dAx dAy n nx ny) = qp * (-dAx) * skyrmeRhoB n nx ny := by
  have hpi : (4 * Real.pi : ℝ) ≠ 0 := by positivity
  simp only [skyrmeElectricForce, skyrmeRhoB, skyrmeQ, dot3,
    Pi.neg_apply, Pi.smul_apply, Pi.sub_apply, smul_eq_mul,
    cross3_zero, cross3_one, cross3_two]
  field_simp [hpi]
  ring

lemma skyrmeElectricForce_proj_y (qp dAx dAy : ℝ) (n nx ny : Fin 3 → ℝ) :
    dot3 (-ny) (skyrmeElectricForce qp dAx dAy n nx ny) = qp * (-dAy) * skyrmeRhoB n nx ny := by
  have hpi : (4 * Real.pi : ℝ) ≠ 0 := by positivity
  simp only [skyrmeElectricForce, skyrmeRhoB, skyrmeQ, dot3,
    Pi.neg_apply, Pi.smul_apply, Pi.sub_apply, smul_eq_mul,
    cross3_zero, cross3_one, cross3_two]
  field_simp [hpi]
  ring

lemma skyrmeRhoB_swap_antisymm (n nx ny : Fin 3 → ℝ) :
    skyrmeRhoB n ny nx = -skyrmeRhoB n nx ny := by
  simp only [skyrmeRhoB, skyrmeQ, dot3, cross3_zero, cross3_one, cross3_two]
  ring

lemma skyrmeRhoB_antipodal_neg (n nx ny : Fin 3 → ℝ) :
    skyrmeRhoB (-n) (-nx) (-ny) = -skyrmeRhoB n nx ny := by
  simp only [skyrmeRhoB, skyrmeQ, dot3, Pi.neg_apply, cross3_zero, cross3_one, cross3_two]
  ring

lemma skyrmeElectricForce_proj_x_antipodal (qp dAx dAy : ℝ) (n nx ny : Fin 3 → ℝ) :
    dot3 (-(-nx)) (skyrmeElectricForce qp dAx dAy (-n) (-nx) (-ny)) =
      -dot3 (-nx) (skyrmeElectricForce qp dAx dAy n nx ny) := by
  rw [skyrmeElectricForce_proj_x, skyrmeElectricForce_proj_x, skyrmeRhoB_antipodal_neg]
  ring

lemma skyrmeElectricForce_proj_y_antipodal (qp dAx dAy : ℝ) (n nx ny : Fin 3 → ℝ) :
    dot3 (-(-ny)) (skyrmeElectricForce qp dAx dAy (-n) (-nx) (-ny)) =
      -dot3 (-ny) (skyrmeElectricForce qp dAx dAy n nx ny) := by
  rw [skyrmeElectricForce_proj_y, skyrmeElectricForce_proj_y, skyrmeRhoB_antipodal_neg]
  ring

lemma skyrmeMagneticForce_tangent (qB Bz : ℝ) (n v : Fin 3 → ℝ) :
    dot3 n (skyrmeMagneticForce qB Bz n v) = 0 := by
  simp only [skyrmeMagneticForce, dot3, Pi.smul_apply, smul_eq_mul,
    cross3_zero, cross3_one, cross3_two]
  ring

lemma skyrmeMagneticForce_zero_work (qB Bz : ℝ) (n v : Fin 3 → ℝ) :
    dot3 v (skyrmeMagneticForce qB Bz n v) = 0 := by
  simp only [skyrmeMagneticForce, dot3, Pi.smul_apply, smul_eq_mul,
    cross3_zero, cross3_one, cross3_two]
  ring

lemma skyrmeMagneticForce_proj_x (qB Bz vx vy : ℝ) (n nx ny : Fin 3 → ℝ) :
    dot3 (-nx) (skyrmeMagneticForce qB Bz n (-vx • nx - vy • ny)) =
      (4 * Real.pi * qB) * skyrmeRhoB n nx ny * Bz * vy := by
  have hpi : (4 * Real.pi : ℝ) ≠ 0 := by positivity
  simp only [skyrmeMagneticForce, skyrmeRhoB, skyrmeQ, dot3,
    Pi.neg_apply, Pi.smul_apply, Pi.sub_apply, smul_eq_mul,
    cross3_zero, cross3_one, cross3_two]
  field_simp [hpi]
  ring

lemma skyrmeMagneticForce_proj_y (qB Bz vx vy : ℝ) (n nx ny : Fin 3 → ℝ) :
    dot3 (-ny) (skyrmeMagneticForce qB Bz n (-vx • nx - vy • ny)) =
      -(4 * Real.pi * qB) * skyrmeRhoB n nx ny * Bz * vx := by
  have hpi : (4 * Real.pi : ℝ) ≠ 0 := by positivity
  simp only [skyrmeMagneticForce, skyrmeRhoB, skyrmeQ, dot3,
    Pi.neg_apply, Pi.smul_apply, Pi.sub_apply, smul_eq_mul,
    cross3_zero, cross3_one, cross3_two]
  field_simp [hpi]
  ring

lemma skyrmeMagneticForce_collective_orth (qB Bz vx vy : ℝ) (n nx ny : Fin 3 → ℝ) :
    vx * dot3 (-nx) (skyrmeMagneticForce qB Bz n (-vx • nx - vy • ny)) +
      vy * dot3 (-ny) (skyrmeMagneticForce qB Bz n (-vx • nx - vy • ny)) = 0 := by
  rw [skyrmeMagneticForce_proj_x, skyrmeMagneticForce_proj_y]
  ring

lemma skyrmeMagneticForce_proj_x_antipodal (qB Bz vx vy : ℝ) (n nx ny : Fin 3 → ℝ) :
    dot3 (-(-nx)) (skyrmeMagneticForce qB Bz (-n) (-vx • (-nx) - vy • (-ny))) =
      -dot3 (-nx) (skyrmeMagneticForce qB Bz n (-vx • nx - vy • ny)) := by
  rw [skyrmeMagneticForce_proj_x, skyrmeMagneticForce_proj_x, skyrmeRhoB_antipodal_neg]
  ring

lemma skyrmeMagneticForce_proj_y_antipodal (qB Bz vx vy : ℝ) (n nx ny : Fin 3 → ℝ) :
    dot3 (-(-ny)) (skyrmeMagneticForce qB Bz (-n) (-vx • (-nx) - vy • (-ny))) =
      -dot3 (-ny) (skyrmeMagneticForce qB Bz n (-vx • nx - vy • ny)) := by
  rw [skyrmeMagneticForce_proj_y, skyrmeMagneticForce_proj_y, skyrmeRhoB_antipodal_neg]
  ring

private lemma cross3_double_tangent {n v : Fin 3 → ℝ}
    (hn : dot3 n n = 1) (hv : dot3 n v = 0) :
    cross3 n (cross3 n v) = -v := by
  unfold dot3 at hn hv
  ext i
  fin_cases i
  · change cross3 n (cross3 n v) 0 = -v 0
    simp only [cross3_zero, cross3_one, cross3_two]
    linear_combination n 0 * hv - v 0 * hn
  · change cross3 n (cross3 n v) 1 = -v 1
    simp only [cross3_zero, cross3_one, cross3_two]
    linear_combination n 1 * hv - v 1 * hn
  · change cross3 n (cross3 n v) 2 = -v 2
    simp only [cross3_zero, cross3_one, cross3_two]
    linear_combination n 2 * hv - v 2 * hn

private lemma cross3_linear_right (n u w : Fin 3 → ℝ) (a b : ℝ) :
    cross3 n (a • u + b • w) = a • cross3 n u + b • cross3 n w := by
  ext i
  fin_cases i
  · change cross3 n (a • u + b • w) 0 = a * cross3 n u 0 + b * cross3 n w 0
    simp only [cross3_zero, Pi.add_apply, Pi.smul_apply, smul_eq_mul]; ring
  · change cross3 n (a • u + b • w) 1 = a * cross3 n u 1 + b * cross3 n w 1
    simp only [cross3_one, Pi.add_apply, Pi.smul_apply, smul_eq_mul]; ring
  · change cross3 n (a • u + b • w) 2 = a * cross3 n u 2 + b * cross3 n w 2
    simp only [cross3_two, Pi.add_apply, Pi.smul_apply, smul_eq_mul]; ring

lemma gyrotropicRodrigues_tangent (θ : ℝ) {n v : Fin 3 → ℝ} (hv : dot3 n v = 0) :
    dot3 n (gyrotropicRodrigues θ n v) = 0 := by
  unfold dot3 at hv
  unfold dot3 gyrotropicRodrigues
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, cross3_zero, cross3_one, cross3_two]
  linear_combination Real.cos θ * hv

lemma gyrotropicRodrigues_norm_sq (θ : ℝ) {n v : Fin 3 → ℝ}
    (hn : dot3 n n = 1) (hv : dot3 n v = 0) :
    dot3 (gyrotropicRodrigues θ n v) (gyrotropicRodrigues θ n v) = dot3 v v := by
  have hcs : Real.cos θ ^ 2 + Real.sin θ ^ 2 = 1 := Real.cos_sq_add_sin_sq θ
  unfold dot3 at hn hv
  unfold dot3 gyrotropicRodrigues
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, cross3_zero, cross3_one, cross3_two]
  have hcross :
      (n 1 * v 2 - n 2 * v 1) ^ 2 + (n 2 * v 0 - n 0 * v 2) ^ 2 + (n 0 * v 1 - n 1 * v 0) ^ 2 =
        v 0 ^ 2 + v 1 ^ 2 + v 2 ^ 2 := by
    have hlag :
        (n 1 * v 2 - n 2 * v 1) ^ 2 + (n 2 * v 0 - n 0 * v 2) ^ 2 + (n 0 * v 1 - n 1 * v 0) ^ 2 =
          (n 0 * n 0 + n 1 * n 1 + n 2 * n 2) * (v 0 ^ 2 + v 1 ^ 2 + v 2 ^ 2) -
            (n 0 * v 0 + n 1 * v 1 + n 2 * v 2) ^ 2 := by ring
    rw [hlag, hn, hv]
    ring
  have horth :
      v 0 * (n 1 * v 2 - n 2 * v 1) + v 1 * (n 2 * v 0 - n 0 * v 2) + v 2 * (n 0 * v 1 - n 1 * v 0) = 0 := by
    ring
  calc
    (Real.cos θ * v 0 + Real.sin θ * (n 1 * v 2 - n 2 * v 1)) *
        (Real.cos θ * v 0 + Real.sin θ * (n 1 * v 2 - n 2 * v 1)) +
      (Real.cos θ * v 1 + Real.sin θ * (n 2 * v 0 - n 0 * v 2)) *
        (Real.cos θ * v 1 + Real.sin θ * (n 2 * v 0 - n 0 * v 2)) +
      (Real.cos θ * v 2 + Real.sin θ * (n 0 * v 1 - n 1 * v 0)) *
        (Real.cos θ * v 2 + Real.sin θ * (n 0 * v 1 - n 1 * v 0))
      = Real.cos θ ^ 2 * (v 0 ^ 2 + v 1 ^ 2 + v 2 ^ 2) +
          Real.sin θ ^ 2 *
            ((n 1 * v 2 - n 2 * v 1) ^ 2 + (n 2 * v 0 - n 0 * v 2) ^ 2 + (n 0 * v 1 - n 1 * v 0) ^ 2) +
          2 * Real.cos θ * Real.sin θ *
            (v 0 * (n 1 * v 2 - n 2 * v 1) + v 1 * (n 2 * v 0 - n 0 * v 2) +
              v 2 * (n 0 * v 1 - n 1 * v 0)) := by ring
    _ = (Real.cos θ ^ 2 + Real.sin θ ^ 2) * (v 0 ^ 2 + v 1 ^ 2 + v 2 ^ 2) := by
          rw [hcross, horth]; ring
    _ = v 0 * v 0 + v 1 * v 1 + v 2 * v 2 := by rw [hcs]; ring

lemma gyrotropicRodrigues_zero (n v : Fin 3 → ℝ) :
    gyrotropicRodrigues 0 n v = v := by
  ext i
  simp [gyrotropicRodrigues]

lemma gyrotropicRodrigues_add (θ₁ θ₂ : ℝ) {n v : Fin 3 → ℝ}
    (hn : dot3 n n = 1) (hv : dot3 n v = 0) :
    gyrotropicRodrigues θ₂ n (gyrotropicRodrigues θ₁ n v) =
      gyrotropicRodrigues (θ₁ + θ₂) n v := by
  have hdouble := cross3_double_tangent hn hv
  ext i
  have hdi : cross3 n (cross3 n v) i = -v i := congrFun hdouble i
  have hli : cross3 n (Real.cos θ₁ • v + Real.sin θ₁ • cross3 n v) i =
      Real.cos θ₁ * cross3 n v i + Real.sin θ₁ * cross3 n (cross3 n v) i :=
    congrFun (cross3_linear_right n v (cross3 n v) (Real.cos θ₁) (Real.sin θ₁)) i
  simp only [gyrotropicRodrigues, Pi.add_apply, Pi.smul_apply, smul_eq_mul,
    Real.cos_add, Real.sin_add]
  rw [hli, hdi]
  ring

lemma gyrotropicRodrigues_hasDerivAt_zero (n v : Fin 3 → ℝ) (i : Fin 3) :
    HasDerivAt (fun θ => gyrotropicRodrigues θ n v i) (cross3 n v i) 0 := by
  have h1 : HasDerivAt (fun θ => Real.cos θ * v i) ((-Real.sin 0) * v i) 0 :=
    (Real.hasDerivAt_cos 0).mul_const (v i)
  have h2 : HasDerivAt (fun θ => Real.sin θ * cross3 n v i) (Real.cos 0 * cross3 n v i) 0 :=
    (Real.hasDerivAt_sin 0).mul_const (cross3 n v i)
  have hsum := h1.add h2
  simp only [Real.sin_zero, neg_zero, zero_mul, Real.cos_zero, one_mul, zero_add] at hsum
  exact hsum

/-- Exact frozen-`n` gyrotropic ODE flow: `t ↦ R(t * qB * Bz; n) v` solves
    `dv/dt = skyrmeMagneticForce qB Bz n v(t)` for ALL `t : ℝ`. -/
lemma gyrotropicRodrigues_solves_magnetic_ode (qB Bz t : ℝ) {n v : Fin 3 → ℝ}
    (hn : dot3 n n = 1) (hv : dot3 n v = 0) (i : Fin 3) :
    HasDerivAt (fun s => gyrotropicRodrigues (s * qB * Bz) n v i)
      (skyrmeMagneticForce qB Bz n (gyrotropicRodrigues (t * qB * Bz) n v) i) t := by
  have hlin : HasDerivAt (fun s : ℝ => s * qB * Bz) (qB * Bz) t := by
    have h1 : HasDerivAt (fun s : ℝ => s * qB) qB t := by
      simpa using (hasDerivAt_id t).mul_const qB
    exact h1.mul_const Bz
  have hcos : HasDerivAt (fun s : ℝ => Real.cos (s * qB * Bz) * v i)
      ((-Real.sin (t * qB * Bz) * (qB * Bz)) * v i) t :=
    (hlin.cos).mul_const (v i)
  have hsin : HasDerivAt (fun s : ℝ => Real.sin (s * qB * Bz) * cross3 n v i)
      ((Real.cos (t * qB * Bz) * (qB * Bz)) * cross3 n v i) t :=
    (hlin.sin).mul_const (cross3 n v i)
  have hsum := hcos.add hsin
  have hdouble : cross3 n (cross3 n v) i = -v i := congrFun (cross3_double_tangent hn hv) i
  have hcross : cross3 n (gyrotropicRodrigues (t * qB * Bz) n v) i =
      Real.cos (t * qB * Bz) * cross3 n v i - Real.sin (t * qB * Bz) * v i := by
    unfold gyrotropicRodrigues
    have hli := congrFun (cross3_linear_right n v (cross3 n v)
      (Real.cos (t * qB * Bz)) (Real.sin (t * qB * Bz))) i
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul] at hli
    rw [hli, hdouble]
    ring
  have hfn : (fun s : ℝ => gyrotropicRodrigues (s * qB * Bz) n v i) =
      (fun s : ℝ => Real.cos (s * qB * Bz) * v i + Real.sin (s * qB * Bz) * cross3 n v i) := by
    ext s
    simp only [gyrotropicRodrigues, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
  rw [hfn]
  convert hsum using 1
  simp only [skyrmeMagneticForce, Pi.smul_apply, smul_eq_mul]
  rw [hcross]
  ring

/-- **Theorem 1 (Module 33, Part 1):** O(3) Skyrme–Maxwell Electric & Magnetic Lorentz Laws
    and Exact Gyrotropic Rodrigues Flow, with concrete proton and antiproton non-vacuity witnesses. -/
theorem skyrme_s2_electric_magnetic_lorentz_and_gyrotropic_rodrigues_laws :
    -- (1a) S^2 tangency collapse of nx × ny
    (∀ (n nx ny : Fin 3 → ℝ),
      dot3 n n = 1 → dot3 n nx = 0 → dot3 n ny = 0 →
      cross3 nx ny = skyrmeQ n nx ny • n ∧
      cross3 nx ny - dot3 (cross3 nx ny) n • n = 0) ∧
    -- (1b) Electric Lorentz force tangency, exact +q_p E ρ_B translation projections,
    --      swap antisymmetry, & antipodal charge-conjugation sign reversal
    (∀ (qp dAx dAy : ℝ) (n nx ny : Fin 3 → ℝ),
      dot3 n (skyrmeElectricForce qp dAx dAy n nx ny) = 0 ∧
      dot3 (-nx) (skyrmeElectricForce qp dAx dAy n nx ny) = qp * (-dAx) * skyrmeRhoB n nx ny ∧
      dot3 (-ny) (skyrmeElectricForce qp dAx dAy n nx ny) = qp * (-dAy) * skyrmeRhoB n nx ny ∧
      skyrmeRhoB n ny nx = -skyrmeRhoB n nx ny ∧
      skyrmeRhoB (-n) (-nx) (-ny) = -skyrmeRhoB n nx ny ∧
      dot3 (-(-nx)) (skyrmeElectricForce qp dAx dAy (-n) (-nx) (-ny)) =
        -dot3 (-nx) (skyrmeElectricForce qp dAx dAy n nx ny) ∧
      dot3 (-(-ny)) (skyrmeElectricForce qp dAx dAy (-n) (-nx) (-ny)) =
        -dot3 (-ny) (skyrmeElectricForce qp dAx dAy n nx ny)) ∧
    -- (1c) Gyrotropic magnetic Lorentz tangency, strictly zero work, exact v × B projections,
    --      collective orthogonality, & antipodal charge-conjugation sign reversal
    (∀ (qB Bz vx vy : ℝ) (n nx ny v : Fin 3 → ℝ),
      dot3 n (skyrmeMagneticForce qB Bz n v) = 0 ∧
      dot3 v (skyrmeMagneticForce qB Bz n v) = 0 ∧
      dot3 (-nx) (skyrmeMagneticForce qB Bz n (-vx • nx - vy • ny)) =
        (4 * Real.pi * qB) * skyrmeRhoB n nx ny * Bz * vy ∧
      dot3 (-ny) (skyrmeMagneticForce qB Bz n (-vx • nx - vy • ny)) =
        -(4 * Real.pi * qB) * skyrmeRhoB n nx ny * Bz * vx ∧
      vx * dot3 (-nx) (skyrmeMagneticForce qB Bz n (-vx • nx - vy • ny)) +
        vy * dot3 (-ny) (skyrmeMagneticForce qB Bz n (-vx • nx - vy • ny)) = 0 ∧
      dot3 (-(-nx)) (skyrmeMagneticForce qB Bz (-n) (-vx • (-nx) - vy • (-ny))) =
        -dot3 (-nx) (skyrmeMagneticForce qB Bz n (-vx • nx - vy • ny)) ∧
      dot3 (-(-ny)) (skyrmeMagneticForce qB Bz (-n) (-vx • (-nx) - vy • (-ny))) =
        -dot3 (-ny) (skyrmeMagneticForce qB Bz n (-vx • nx - vy • ny))) ∧
    -- (1d) Exact Rodrigues magnetic flow invariants, 1-parameter group law, & frozen-n ODE solution
    (∀ (θ θ₁ θ₂ qB Bz t : ℝ) (n v : Fin 3 → ℝ),
      dot3 n n = 1 → dot3 n v = 0 →
      dot3 n (gyrotropicRodrigues θ n v) = 0 ∧
      dot3 (gyrotropicRodrigues θ n v) (gyrotropicRodrigues θ n v) = dot3 v v ∧
      gyrotropicRodrigues 0 n v = v ∧
      gyrotropicRodrigues θ₂ n (gyrotropicRodrigues θ₁ n v) =
        gyrotropicRodrigues (θ₁ + θ₂) n v ∧
      (∀ i : Fin 3, HasDerivAt (fun s => gyrotropicRodrigues s n v i) (cross3 n v i) 0) ∧
      (∀ i : Fin 3, HasDerivAt (fun s => gyrotropicRodrigues (s * qB * Bz) n v i)
        (skyrmeMagneticForce qB Bz n (gyrotropicRodrigues (t * qB * Bz) n v) i) t)) ∧
    -- (1e) Concrete proton & antipodal antiproton non-vacuity witnesses
    (let n0 : Fin 3 → ℝ := ![0, 0, 1]
     let nx0 : Fin 3 → ℝ := ![1, 0, 0]
     let ny0 : Fin 3 → ℝ := ![0, -1, 0]
     let v0 : Fin 3 → ℝ := -(5 : ℝ) • nx0 - (7 : ℝ) • ny0
     let v0_anti : Fin 3 → ℝ := -(5 : ℝ) • (-nx0) - (7 : ℝ) • (-ny0)
     dot3 n0 n0 = 1 ∧
     dot3 n0 nx0 = 0 ∧
     dot3 n0 ny0 = 0 ∧
     dot3 n0 v0 = 0 ∧
     skyrmeRhoB n0 nx0 ny0 = 1 / (4 * Real.pi) ∧
     0 < skyrmeRhoB n0 nx0 ny0 ∧
     dot3 (-nx0) (skyrmeElectricForce (4 * Real.pi) (-2) 0 n0 nx0 ny0) = 2 ∧
     dot3 (-nx0) (skyrmeMagneticForce 1 3 n0 v0) = 21 ∧
     dot3 (-ny0) (skyrmeMagneticForce 1 3 n0 v0) = -15 ∧
     gyrotropicRodrigues (Real.pi / 2) n0 v0 = ![-7, -5, 0] ∧
     dot3 (gyrotropicRodrigues (Real.pi / 2) n0 v0) (gyrotropicRodrigues (Real.pi / 2) n0 v0) = 74 ∧
     skyrmeRhoB (-n0) (-nx0) (-ny0) = -(1 / (4 * Real.pi)) ∧
     skyrmeRhoB (-n0) (-nx0) (-ny0) < 0 ∧
     dot3 (-(-nx0)) (skyrmeElectricForce (4 * Real.pi) (-2) 0 (-n0) (-nx0) (-ny0)) = -2 ∧
     dot3 (-(-nx0)) (skyrmeMagneticForce 1 3 (-n0) v0_anti) = -21 ∧
     dot3 (-(-ny0)) (skyrmeMagneticForce 1 3 (-n0) v0_anti) = 15) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro n nx ny hn hx hy
    exact ⟨cross3_tangent_parallel_to_n hn hx hy, cross3_tangent_projection_zero hn hx hy⟩
  · intro qp dAx dAy n nx ny
    exact ⟨skyrmeElectricForce_tangent qp dAx dAy n nx ny,
      skyrmeElectricForce_proj_x qp dAx dAy n nx ny,
      skyrmeElectricForce_proj_y qp dAx dAy n nx ny,
      skyrmeRhoB_swap_antisymm n nx ny,
      skyrmeRhoB_antipodal_neg n nx ny,
      skyrmeElectricForce_proj_x_antipodal qp dAx dAy n nx ny,
      skyrmeElectricForce_proj_y_antipodal qp dAx dAy n nx ny⟩
  · intro qB Bz vx vy n nx ny v
    exact ⟨skyrmeMagneticForce_tangent qB Bz n v,
      skyrmeMagneticForce_zero_work qB Bz n v,
      skyrmeMagneticForce_proj_x qB Bz vx vy n nx ny,
      skyrmeMagneticForce_proj_y qB Bz vx vy n nx ny,
      skyrmeMagneticForce_collective_orth qB Bz vx vy n nx ny,
      skyrmeMagneticForce_proj_x_antipodal qB Bz vx vy n nx ny,
      skyrmeMagneticForce_proj_y_antipodal qB Bz vx vy n nx ny⟩
  · intro θ θ₁ θ₂ qB Bz t n v hn hv
    exact ⟨gyrotropicRodrigues_tangent θ hv,
      gyrotropicRodrigues_norm_sq θ hn hv,
      gyrotropicRodrigues_zero n v,
      gyrotropicRodrigues_add θ₁ θ₂ hn hv,
      gyrotropicRodrigues_hasDerivAt_zero n v,
      gyrotropicRodrigues_solves_magnetic_ode qB Bz t hn hv⟩
  · dsimp only
    let n0 : Fin 3 → ℝ := ![0, 0, 1]
    let nx0 : Fin 3 → ℝ := ![1, 0, 0]
    let ny0 : Fin 3 → ℝ := ![0, -1, 0]
    let v0 : Fin 3 → ℝ := -(5 : ℝ) • nx0 - (7 : ℝ) • ny0
    let v0_anti : Fin 3 → ℝ := -(5 : ℝ) • (-nx0) - (7 : ℝ) • (-ny0)
    have hpi : (4 * Real.pi : ℝ) ≠ 0 := by positivity
    have hn0 : dot3 n0 n0 = 1 := by simp [dot3, n0]
    have hx0 : dot3 n0 nx0 = 0 := by simp [dot3, n0, nx0]
    have hy0 : dot3 n0 ny0 = 0 := by simp [dot3, n0, ny0]
    have hv0 : dot3 n0 v0 = 0 := by simp [dot3, n0, nx0, ny0, v0]
    have hrho : skyrmeRhoB n0 nx0 ny0 = 1 / (4 * Real.pi) := by
      unfold skyrmeRhoB skyrmeQ dot3 cross3
      simp [n0, nx0, ny0]
    have hrho_pos : 0 < skyrmeRhoB n0 nx0 ny0 := by rw [hrho]; positivity
    have hE : dot3 (-nx0) (skyrmeElectricForce (4 * Real.pi) (-2) 0 n0 nx0 ny0) = 2 := by
      rw [skyrmeElectricForce_proj_x, hrho]
      field_simp [hpi]
    have hBx : dot3 (-nx0) (skyrmeMagneticForce 1 3 n0 v0) = 21 := by
      rw [skyrmeMagneticForce_proj_x, hrho]
      field_simp [hpi]
      ring
    have hBy : dot3 (-ny0) (skyrmeMagneticForce 1 3 n0 v0) = -15 := by
      rw [skyrmeMagneticForce_proj_y, hrho]
      field_simp [hpi]
      ring
    have hrot_vec : gyrotropicRodrigues (Real.pi / 2) n0 v0 = ![-7, -5, 0] := by
      ext i
      fin_cases i
      · change gyrotropicRodrigues (Real.pi / 2) n0 v0 0 = -7
        simp [gyrotropicRodrigues, n0, v0, nx0, ny0]
      · change gyrotropicRodrigues (Real.pi / 2) n0 v0 1 = -5
        simp [gyrotropicRodrigues, n0, v0, nx0, ny0]
      · change gyrotropicRodrigues (Real.pi / 2) n0 v0 2 = 0
        simp [gyrotropicRodrigues, n0, v0, nx0, ny0]
    have hrod : dot3 (gyrotropicRodrigues (Real.pi / 2) n0 v0)
        (gyrotropicRodrigues (Real.pi / 2) n0 v0) = 74 := by
      rw [gyrotropicRodrigues_norm_sq (Real.pi / 2) hn0 hv0]
      simp [dot3, v0, nx0, ny0]
      norm_num
    have hrho_anti : skyrmeRhoB (-n0) (-nx0) (-ny0) = -(1 / (4 * Real.pi)) := by
      rw [skyrmeRhoB_antipodal_neg, hrho]
    have hrho_anti_neg : skyrmeRhoB (-n0) (-nx0) (-ny0) < 0 := by
      rw [hrho_anti]
      have : (0 : ℝ) < 1 / (4 * Real.pi) := by positivity
      linarith
    have hE_anti : dot3 (-(-nx0)) (skyrmeElectricForce (4 * Real.pi) (-2) 0 (-n0) (-nx0) (-ny0)) = -2 := by
      rw [skyrmeElectricForce_proj_x_antipodal, hE]
    have hBx_anti : dot3 (-(-nx0)) (skyrmeMagneticForce 1 3 (-n0) v0_anti) = -21 := by
      rw [skyrmeMagneticForce_proj_x_antipodal, hBx]
    have hBy_anti : dot3 (-(-ny0)) (skyrmeMagneticForce 1 3 (-n0) v0_anti) = 15 := by
      rw [skyrmeMagneticForce_proj_y_antipodal, hBy]
      norm_num
    exact ⟨hn0, hx0, hy0, hv0, hrho, hrho_pos, hE, hBx, hBy, hrot_vec, hrod,
      hrho_anti, hrho_anti_neg, hE_anti, hBx_anti, hBy_anti⟩

end SkyrmeLorentzGeometry

/-! ## Section 2: Cubic–Quintic Coherence Soliton Bounds, Symbolic Vorticity, & Discrete U(1) Continuity -/

section SolitonsAndContinuity

/-- Cubic–quintic self-coherence potential energy density `V(ρ) = -(g₂ / 2) ρ² + (g₄ / 3) ρ³`. -/
def cqPotential (g₂ g₄ ρ : ℝ) : ℝ :=
  -(g₂ / 2) * ρ ^ 2 + (g₄ / 3) * ρ ^ 3

/-- Variational PDE nonlinear potential `V_nl(ρ) = dV/dρ = -g₂ ρ + g₄ ρ²`. -/
def cqChemPotential (g₂ g₄ ρ : ℝ) : ℝ :=
  -g₂ * ρ + g₄ * ρ ^ 2

/-- Energy per particle `e(ρ) = -(g₂ / 2) ρ + (g₄ / 3) ρ²` (satisfying `V(ρ) = ρ · e(ρ)`). -/
def cqEnergyPerParticle (g₂ g₄ ρ : ℝ) : ℝ :=
  -(g₂ / 2) * ρ + (g₄ / 3) * ρ ^ 2

/-- Symbolic complex-fluid vorticity Jacobian `2 (u_x v_y - u_y v_x)` for unscaled `J_e = Im(ψ* ∇ψ)`. -/
def complexVorticity (ux uy vx vy : ℝ) : ℝ :=
  2 * (ux * vy - uy * vx)

/-- Conservative discrete Schrödinger Hamiltonian real component `H_u = -κ Δ_W u + V u`. -/
def discSchrodingerHu {n : ℕ} (W : Fin n → Fin n → ℝ) (κ : ℝ) (V u : Fin n → ℝ) (i : Fin n) : ℝ :=
  -κ * (∑ j : Fin n, W i j * (u j - u i)) + V i * u i

/-- Conservative discrete Schrödinger Hamiltonian imaginary component `H_w = -κ Δ_W w + V w`. -/
def discSchrodingerHw {n : ℕ} (W : Fin n → Fin n → ℝ) (κ : ℝ) (V w : Fin n → ℝ) (i : Fin n) : ℝ :=
  -κ * (∑ j : Fin n, W i j * (w j - w i)) + V i * w i

/-- Directed `2κ`-scaled discrete U(1) probability bond current `J_{ij} = 2 κ W_{ij} (u_i w_j - w_i u_j)`. -/
def discU1BondCurrent {n : ℕ} (W : Fin n → Fin n → ℝ) (κ : ℝ) (u w : Fin n → ℝ) (i j : Fin n) : ℝ :=
  2 * κ * W i j * (u i * w j - w i * u j)

lemma cqPotential_hasDerivAt (g₂ g₄ ρ : ℝ) :
    HasDerivAt (cqPotential g₂ g₄) (cqChemPotential g₂ g₄ ρ) ρ := by
  have h1 : HasDerivAt (fun x : ℝ => -(g₂ / 2) * x ^ 2) (-(g₂ / 2) * (2 * ρ ^ (2 - 1))) ρ :=
    (hasDerivAt_pow 2 ρ).const_mul (-(g₂ / 2))
  have h2 : HasDerivAt (fun x : ℝ => (g₄ / 3) * x ^ 3) ((g₄ / 3) * (3 * ρ ^ (3 - 1))) ρ :=
    (hasDerivAt_pow 3 ρ).const_mul (g₄ / 3)
  have hsum := h1.add h2
  convert hsum using 1
  unfold cqChemPotential
  ring

lemma cqChemPotential_hasDerivAt (g₂ g₄ ρ : ℝ) :
    HasDerivAt (cqChemPotential g₂ g₄) (-g₂ + 2 * g₄ * ρ) ρ := by
  have h1 : HasDerivAt (fun x : ℝ => -g₂ * x) (-g₂ * 1) ρ :=
    (hasDerivAt_id ρ).const_mul (-g₂)
  have h2 : HasDerivAt (fun x : ℝ => g₄ * x ^ 2) (g₄ * (2 * ρ ^ (2 - 1))) ρ :=
    (hasDerivAt_pow 2 ρ).const_mul g₄
  have hsum := h1.add h2
  convert hsum using 1
  ring

lemma cqPotential_eq_mul_energyPerParticle (g₂ g₄ ρ : ℝ) :
    cqPotential g₂ g₄ ρ = ρ * cqEnergyPerParticle g₂ g₄ ρ := by
  unfold cqPotential cqEnergyPerParticle
  ring

lemma cqEnergyPerParticle_eq_div (g₂ g₄ : ℝ) {ρ : ℝ} (hρ : ρ ≠ 0) :
    cqEnergyPerParticle g₂ g₄ ρ = cqPotential g₂ g₄ ρ / ρ := by
  rw [cqPotential_eq_mul_energyPerParticle, mul_div_cancel_left₀ _ hρ]

lemma cqPotential_factorization (g₂ g₄ ρ : ℝ) (hg₄ : g₄ ≠ 0) :
    cqPotential g₂ g₄ ρ + g₂ ^ 3 / (6 * g₄ ^ 2) =
      (g₄ * ρ - g₂) ^ 2 * (2 * g₄ * ρ + g₂) / (6 * g₄ ^ 2) := by
  unfold cqPotential
  field_simp [hg₄]
  ring

lemma cqPotential_lower_bound {g₂ g₄ ρ : ℝ} (hg₂ : 0 < g₂) (hg₄ : 0 < g₄) (hρ : 0 ≤ ρ) :
    -(g₂ ^ 3 / (6 * g₄ ^ 2)) ≤ cqPotential g₂ g₄ ρ := by
  have hfac := cqPotential_factorization g₂ g₄ ρ hg₄.ne'
  have hnum : 0 ≤ (g₄ * ρ - g₂) ^ 2 * (2 * g₄ * ρ + g₂) := by
    have hlin : 0 ≤ 2 * g₄ * ρ + g₂ := by nlinarith
    exact mul_nonneg (sq_nonneg _) hlin
  have hden : 0 < 6 * g₄ ^ 2 := by positivity
  have hnn : 0 ≤ cqPotential g₂ g₄ ρ + g₂ ^ 3 / (6 * g₄ ^ 2) := by
    rw [hfac]
    exact div_nonneg hnum hden.le
  linarith

lemma cqPotential_eq_min_iff {g₂ g₄ ρ : ℝ} (hg₂ : 0 < g₂) (hg₄ : 0 < g₄) (hρ : 0 ≤ ρ) :
    cqPotential g₂ g₄ ρ = -(g₂ ^ 3 / (6 * g₄ ^ 2)) ↔ ρ = g₂ / g₄ := by
  constructor
  · intro heq
    have hfac := cqPotential_factorization g₂ g₄ ρ hg₄.ne'
    have hzero : (g₄ * ρ - g₂) ^ 2 * (2 * g₄ * ρ + g₂) / (6 * g₄ ^ 2) = 0 := by
      rw [← hfac, heq]; ring
    have hden : (6 * g₄ ^ 2 : ℝ) ≠ 0 := by positivity
    have hprod : (g₄ * ρ - g₂) ^ 2 * (2 * g₄ * ρ + g₂) = 0 := (div_eq_zero_iff.mp hzero).resolve_right hden
    have hpos : 0 < 2 * g₄ * ρ + g₂ := by nlinarith
    have hsq : (g₄ * ρ - g₂) ^ 2 = 0 := (mul_eq_zero.mp hprod).resolve_right hpos.ne'
    have hlin : g₄ * ρ - g₂ = 0 := sq_eq_zero_iff.mp hsq
    exact (eq_div_iff hg₄.ne').mpr (by linarith)
  · intro hval
    rw [hval]
    unfold cqPotential
    field_simp [hg₄.ne']
    ring

lemma cqEnergyPerParticle_complete_sq (g₂ g₄ ρ : ℝ) (hg₄ : g₄ ≠ 0) :
    cqEnergyPerParticle g₂ g₄ ρ + 3 * g₂ ^ 2 / (16 * g₄) =
      (g₄ / 3) * (ρ - 3 * g₂ / (4 * g₄)) ^ 2 := by
  unfold cqEnergyPerParticle
  field_simp [hg₄]
  ring

lemma cqEnergyPerParticle_lower_bound {g₂ g₄ : ℝ} (hg₄ : 0 < g₄) (ρ : ℝ) :
    -(3 * g₂ ^ 2 / (16 * g₄)) ≤ cqEnergyPerParticle g₂ g₄ ρ := by
  have hsq := cqEnergyPerParticle_complete_sq g₂ g₄ ρ hg₄.ne'
  have hnn : 0 ≤ (g₄ / 3) * (ρ - 3 * g₂ / (4 * g₄)) ^ 2 :=
    mul_nonneg (by positivity) (sq_nonneg _)
  linarith

lemma cqEnergyPerParticle_eq_min_iff {g₂ g₄ : ℝ} (hg₄ : 0 < g₄) (ρ : ℝ) :
    cqEnergyPerParticle g₂ g₄ ρ = -(3 * g₂ ^ 2 / (16 * g₄)) ↔ ρ = 3 * g₂ / (4 * g₄) := by
  constructor
  · intro heq
    have hsq := cqEnergyPerParticle_complete_sq g₂ g₄ ρ hg₄.ne'
    have hzero : (g₄ / 3) * (ρ - 3 * g₂ / (4 * g₄)) ^ 2 = 0 := by linarith
    have hpos : (g₄ / 3 : ℝ) ≠ 0 := by positivity
    have hsq0 : (ρ - 3 * g₂ / (4 * g₄)) ^ 2 = 0 := (mul_eq_zero.mp hzero).resolve_left hpos
    linarith [sq_eq_zero_iff.mp hsq0]
  · intro hval
    have hsq := cqEnergyPerParticle_complete_sq g₂ g₄ ρ hg₄.ne'
    rw [hval, sub_self] at hsq
    rw [hval]
    linarith

lemma cqCompressibility_pos_iff {g₂ g₄ : ℝ} (hg₄ : 0 < g₄) (ρ : ℝ) :
    g₂ / (2 * g₄) < ρ ↔ 0 < -g₂ + 2 * g₄ * ρ := by
  have h2g₄ : 0 < 2 * g₄ := by positivity
  rw [div_lt_iff₀ h2g₄]
  constructor <;> intro h <;> linarith

lemma cqCompressibility_neg_iff {g₂ g₄ : ℝ} (hg₄ : 0 < g₄) (ρ : ℝ) :
    ρ < g₂ / (2 * g₄) ↔ -g₂ + 2 * g₄ * ρ < 0 := by
  have h2g₄ : 0 < 2 * g₄ := by positivity
  rw [lt_div_iff₀ h2g₄]
  constructor <;> intro h <;> linarith

lemma cqBogoliubov_focusing_window {g₂ g₄ : ℝ} (hg₄ : 0 < g₄) {ρ : ℝ} (hρ : 0 ≤ ρ) :
    ρ * (-g₂ + 2 * g₄ * ρ) < 0 ↔ 0 < ρ ∧ ρ < g₂ / (2 * g₄) := by
  constructor
  · intro hneg
    rcases eq_or_lt_of_le hρ with rfl | hρ_pos
    · norm_num at hneg
    · refine ⟨hρ_pos, (cqCompressibility_neg_iff hg₄ ρ).mpr ?_⟩
      by_contra hnot
      have hge : 0 ≤ -g₂ + 2 * g₄ * ρ := not_lt.mp hnot
      have : 0 ≤ ρ * (-g₂ + 2 * g₄ * ρ) := mul_nonneg hρ_pos.le hge
      linarith
  · rintro ⟨hρ_pos, hlt⟩
    have hcomp_neg : -g₂ + 2 * g₄ * ρ < 0 := (cqCompressibility_neg_iff hg₄ ρ).mp hlt
    exact mul_neg_of_pos_of_neg hρ_pos hcomp_neg

lemma complex_probability_current_curl_identity (u v ux uy vx vy uxy vxy : ℝ) :
    (ux * vy + u * vxy - vx * uy - v * uxy) - (uy * vx + u * vxy - vy * ux - v * uxy) =
      complexVorticity ux uy vx vy := by
  unfold complexVorticity
  ring

lemma discU1BondCurrent_antisymm {n : ℕ} {W : Fin n → Fin n → ℝ}
    (hW : ∀ i j, W i j = W j i) (κ : ℝ) (u w : Fin n → ℝ) (i j : Fin n) :
    discU1BondCurrent W κ u w i j = -discU1BondCurrent W κ u w j i := by
  unfold discU1BondCurrent
  rw [hW j i]
  ring

lemma discU1_local_continuity {n : ℕ} (W : Fin n → Fin n → ℝ) (κ : ℝ) (V u w : Fin n → ℝ)
    (i : Fin n) :
    2 * (u i * discSchrodingerHw W κ V w i + w i * (-discSchrodingerHu W κ V u i)) +
      ∑ j : Fin n, discU1BondCurrent W κ u w i j = 0 := by
  unfold discSchrodingerHu discSchrodingerHw discU1BondCurrent
  have hsum :
      2 * (u i * (-κ * (∑ j : Fin n, W i j * (w j - w i)) + V i * w i) +
           w i * -(-κ * (∑ j : Fin n, W i j * (u j - u i)) + V i * u i))
        = ∑ j : Fin n, (-2 * κ * W i j * (u i * w j - w i * u j)) := by
    have h1 :
        2 * (u i * (-κ * (∑ j : Fin n, W i j * (w j - w i)) + V i * w i) +
             w i * -(-κ * (∑ j : Fin n, W i j * (u j - u i)) + V i * u i))
          = -2 * κ * u i * (∑ j : Fin n, W i j * (w j - w i)) +
             2 * κ * w i * (∑ j : Fin n, W i j * (u j - u i)) := by ring
    rw [h1, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro j _
    ring
  rw [hsum, ← Finset.sum_add_distrib]
  apply Finset.sum_eq_zero
  intro j _
  ring

lemma discU1_global_norm_conservation {n : ℕ} {W : Fin n → Fin n → ℝ}
    (hW : ∀ i j, W i j = W j i) (κ : ℝ) (V u w : Fin n → ℝ) :
    ∑ i : Fin n, 2 * (u i * discSchrodingerHw W κ V w i + w i * (-discSchrodingerHu W κ V u i)) = 0 := by
  have hloc :
      ∑ i : Fin n, 2 * (u i * discSchrodingerHw W κ V w i + w i * (-discSchrodingerHu W κ V u i)) =
        -(∑ i : Fin n, ∑ j : Fin n, discU1BondCurrent W κ u w i j) := by
    rw [← Finset.sum_neg_distrib]
    apply Finset.sum_congr rfl
    intro i _
    linarith [discU1_local_continuity W κ V u w i]
  have hzero_flux : ∑ i : Fin n, ∑ j : Fin n, discU1BondCurrent W κ u w i j = 0 := by
    have hswap :
        ∑ i : Fin n, ∑ j : Fin n, discU1BondCurrent W κ u w i j =
          -(∑ i : Fin n, ∑ j : Fin n, discU1BondCurrent W κ u w i j) := by
      calc
        ∑ i : Fin n, ∑ j : Fin n, discU1BondCurrent W κ u w i j
          = ∑ j : Fin n, ∑ i : Fin n, discU1BondCurrent W κ u w i j := Finset.sum_comm
        _ = ∑ j : Fin n, ∑ i : Fin n, (-discU1BondCurrent W κ u w j i) := by
              apply Finset.sum_congr rfl; intro j _
              apply Finset.sum_congr rfl; intro i _
              exact discU1BondCurrent_antisymm hW κ u w i j
        _ = -(∑ j : Fin n, ∑ i : Fin n, discU1BondCurrent W κ u w j i) := by
              simp only [Finset.sum_neg_distrib]
    linarith
  rw [hloc, hzero_flux, neg_zero]

lemma discU1_local_continuity_hasDerivAt {n : ℕ} (W : Fin n → Fin n → ℝ) (κ : ℝ)
    (V_t : ℝ → Fin n → ℝ) (u w : ℝ → Fin n → ℝ) (t₀ : ℝ)
    (hu : ∀ i, HasDerivAt (fun t => u t i) (discSchrodingerHw W κ (V_t t₀) (w t₀) i) t₀)
    (hw : ∀ i, HasDerivAt (fun t => w t i) (-discSchrodingerHu W κ (V_t t₀) (u t₀) i) t₀)
    (i : Fin n) :
    HasDerivAt (fun t => (u t i) ^ 2 + (w t i) ^ 2)
      (-∑ j : Fin n, discU1BondCurrent W κ (u t₀) (w t₀) i j) t₀ := by
  have hu2 : HasDerivAt (fun t => (u t i) ^ 2)
      (2 * (u t₀ i) ^ (2 - 1) * discSchrodingerHw W κ (V_t t₀) (w t₀) i) t₀ :=
    (hu i).pow 2
  have hw2 : HasDerivAt (fun t => (w t i) ^ 2)
      (2 * (w t₀ i) ^ (2 - 1) * (-discSchrodingerHu W κ (V_t t₀) (u t₀) i)) t₀ :=
    (hw i).pow 2
  have hsum := hu2.add hw2
  convert hsum using 1
  have hloc := discU1_local_continuity W κ (V_t t₀) (u t₀) (w t₀) i
  norm_num
  linarith

lemma discU1_global_norm_conservation_hasDerivAt {n : ℕ} {W : Fin n → Fin n → ℝ}
    (hW : ∀ i j, W i j = W j i) (κ : ℝ) (V_t : ℝ → Fin n → ℝ)
    (u w : ℝ → Fin n → ℝ) (t₀ : ℝ)
    (hu : ∀ i, HasDerivAt (fun t => u t i) (discSchrodingerHw W κ (V_t t₀) (w t₀) i) t₀)
    (hw : ∀ i, HasDerivAt (fun t => w t i) (-discSchrodingerHu W κ (V_t t₀) (u t₀) i) t₀) :
    HasDerivAt (fun t => ∑ i : Fin n, ((u t i) ^ 2 + (w t i) ^ 2)) 0 t₀ := by
  have hfun : (fun t => ∑ i : Fin n, ((u t i) ^ 2 + (w t i) ^ 2)) =
      ∑ i : Fin n, (fun t => (u t i) ^ 2 + (w t i) ^ 2) := by
    ext t; simp
  rw [hfun]
  have hsum := HasDerivAt.sum (u := (Finset.univ : Finset (Fin n))) fun i _ =>
    discU1_local_continuity_hasDerivAt W κ V_t u w t₀ hu hw i
  convert hsum using 1
  have hglob := discU1_global_norm_conservation hW κ (V_t t₀) (u t₀) (w t₀)
  have heq :
      ∑ i : Fin n, -(∑ j : Fin n, discU1BondCurrent W κ (u t₀) (w t₀) i j) =
        ∑ i : Fin n, 2 * (u t₀ i * discSchrodingerHw W κ (V_t t₀) (w t₀) i +
          w t₀ i * (-discSchrodingerHu W κ (V_t t₀) (u t₀) i)) := by
    apply Finset.sum_congr rfl
    intro i _
    linarith [discU1_local_continuity W κ (V_t t₀) (u t₀) (w t₀) i]
  rw [heq, hglob]

/-- **Theorem 2 (Module 33, Part 2):** Cubic–Quintic Coherence Soliton Anti-Collapse & Stability
    Regimes, Symbolic Complex Probability-Current Vorticity Identity, and Exact Discrete U(1)
    Schrödinger Local Continuity & Global Norm Conservation (`η_e = 0`, Algebraic + `HasDerivAt`). -/
theorem cubic_quintic_soliton_vorticity_and_discrete_u1_continuity :
    -- (2a) Cubic-quintic variational derivative, potential/energy-per-particle link, factorization,
    --      global anti-collapse bound, unique self-binding equilibrium ρ_* = 3 g₂ / (4 g₄),
    --      stability/Benjamin-Feir interval iff laws, & interior positive compressibility
    (∀ (g₂ g₄ : ℝ), 0 < g₂ → 0 < g₄ →
      (∀ ρ : ℝ, HasDerivAt (cqPotential g₂ g₄) (cqChemPotential g₂ g₄ ρ) ρ) ∧
      (∀ ρ : ℝ, HasDerivAt (cqChemPotential g₂ g₄) (-g₂ + 2 * g₄ * ρ) ρ) ∧
      (∀ ρ : ℝ, cqPotential g₂ g₄ ρ = ρ * cqEnergyPerParticle g₂ g₄ ρ) ∧
      (∀ ρ : ℝ, ρ ≠ 0 → cqEnergyPerParticle g₂ g₄ ρ = cqPotential g₂ g₄ ρ / ρ) ∧
      (∀ ρ : ℝ, cqPotential g₂ g₄ ρ + g₂ ^ 3 / (6 * g₄ ^ 2) =
        (g₄ * ρ - g₂) ^ 2 * (2 * g₄ * ρ + g₂) / (6 * g₄ ^ 2)) ∧
      (∀ ρ : ℝ, 0 ≤ ρ → -(g₂ ^ 3 / (6 * g₄ ^ 2)) ≤ cqPotential g₂ g₄ ρ ∧
        (cqPotential g₂ g₄ ρ = -(g₂ ^ 3 / (6 * g₄ ^ 2)) ↔ ρ = g₂ / g₄)) ∧
      (∀ ρ : ℝ, cqEnergyPerParticle g₂ g₄ ρ + 3 * g₂ ^ 2 / (16 * g₄) =
        (g₄ / 3) * (ρ - 3 * g₂ / (4 * g₄)) ^ 2) ∧
      (∀ ρ : ℝ, -(3 * g₂ ^ 2 / (16 * g₄)) ≤ cqEnergyPerParticle g₂ g₄ ρ ∧
        (cqEnergyPerParticle g₂ g₄ ρ = -(3 * g₂ ^ 2 / (16 * g₄)) ↔ ρ = 3 * g₂ / (4 * g₄))) ∧
      -(3 * g₂ ^ 2 / (16 * g₄)) < 0 ∧
      (∀ ρ : ℝ, (g₂ / (2 * g₄) < ρ ↔ 0 < -g₂ + 2 * g₄ * ρ) ∧
        (ρ < g₂ / (2 * g₄) ↔ -g₂ + 2 * g₄ * ρ < 0)) ∧
      (∀ ρ : ℝ, 0 ≤ ρ → (ρ * (-g₂ + 2 * g₄ * ρ) < 0 ↔ 0 < ρ ∧ ρ < g₂ / (2 * g₄))) ∧
      -g₂ + 2 * g₄ * (3 * g₂ / (4 * g₄)) = (1 / 2) * g₂ ∧
      0 < (1 / 2) * g₂) ∧
    -- (2b) Symbolic algebraic complex probability-current vorticity identity (second derivatives cancel)
    (∀ (u v ux uy vx vy uxy vxy : ℝ),
      (ux * vy + u * vxy - vx * uy - v * uxy) - (uy * vx + u * vxy - vy * ux - v * uxy) =
        complexVorticity ux uy vx vy) ∧
    -- (2c) Exact finite-graph discrete U(1) local continuity & global norm conservation (η_e = 0),
    --      both algebraically and as pointwise temporal HasDerivAt along any ODE solution
    (∀ (n : ℕ) (W : Fin n → Fin n → ℝ), (∀ i j, W i j = W j i) →
      ∀ (κ : ℝ),
        (∀ (V u w : Fin n → ℝ),
          (∀ i j, discU1BondCurrent W κ u w i j = -discU1BondCurrent W κ u w j i) ∧
          (∀ i, 2 * (u i * discSchrodingerHw W κ V w i + w i * (-discSchrodingerHu W κ V u i)) +
            ∑ j : Fin n, discU1BondCurrent W κ u w i j = 0) ∧
          (∑ i : Fin n, 2 * (u i * discSchrodingerHw W κ V w i +
            w i * (-discSchrodingerHu W κ V u i)) = 0)) ∧
        (∀ (V_t u w : ℝ → Fin n → ℝ) (t₀ : ℝ),
          (∀ i, HasDerivAt (fun t => u t i) (discSchrodingerHw W κ (V_t t₀) (w t₀) i) t₀) →
          (∀ i, HasDerivAt (fun t => w t i) (-discSchrodingerHu W κ (V_t t₀) (u t₀) i) t₀) →
          (∀ i, HasDerivAt (fun t => (u t i) ^ 2 + (w t i) ^ 2)
            (-∑ j : Fin n, discU1BondCurrent W κ (u t₀) (w t₀) i j) t₀) ∧
          HasDerivAt (fun t => ∑ i : Fin n, ((u t i) ^ 2 + (w t i) ^ 2)) 0 t₀)) ∧
    -- (2d) Concrete non-vacuity witnesses (cubic-quintic (4,3), m = ±1 vortices, & n = 2 U(1) graph)
    (cqPotential 4 3 (4 / 3) = -(32 / 27) ∧
     cqEnergyPerParticle 4 3 1 = -1 ∧
     cqEnergyPerParticle 4 3 1 < 0 ∧
     HasDerivAt (cqChemPotential 4 3) 2 1 ∧
     (0 : ℝ) < 2 ∧
     complexVorticity 1 0 0 1 = 2 ∧
     complexVorticity 1 0 0 (-1) = -2 ∧
     (let W₂ : Fin 2 → Fin 2 → ℝ := ![![0, 1], ![1, 0]]
      let V₂ : Fin 2 → ℝ := ![3, -5]
      let u₂ : Fin 2 → ℝ := ![1, 0]
      let w₂ : Fin 2 → ℝ := ![0, 1]
      discU1BondCurrent W₂ 1 u₂ w₂ 0 1 = 2 ∧
      discU1BondCurrent W₂ 1 u₂ w₂ 1 0 = -2 ∧
      2 * (u₂ 0 * discSchrodingerHw W₂ 1 V₂ w₂ 0 + w₂ 0 * (-discSchrodingerHu W₂ 1 V₂ u₂ 0)) = -2 ∧
      2 * (u₂ 1 * discSchrodingerHw W₂ 1 V₂ w₂ 1 + w₂ 1 * (-discSchrodingerHu W₂ 1 V₂ u₂ 1)) = 2 ∧
      2 * (u₂ 0 * discSchrodingerHw W₂ 1 V₂ w₂ 0 + w₂ 0 * (-discSchrodingerHu W₂ 1 V₂ u₂ 0)) +
        ∑ j : Fin 2, discU1BondCurrent W₂ 1 u₂ w₂ 0 j = 0 ∧
      2 * (u₂ 1 * discSchrodingerHw W₂ 1 V₂ w₂ 1 + w₂ 1 * (-discSchrodingerHu W₂ 1 V₂ u₂ 1)) +
        ∑ j : Fin 2, discU1BondCurrent W₂ 1 u₂ w₂ 1 j = 0 ∧
      ∑ i : Fin 2, 2 * (u₂ i * discSchrodingerHw W₂ 1 V₂ w₂ i +
        w₂ i * (-discSchrodingerHu W₂ 1 V₂ u₂ i)) = 0)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro g₂ g₄ hg₂ hg₄
    refine ⟨cqPotential_hasDerivAt g₂ g₄, cqChemPotential_hasDerivAt g₂ g₄,
      cqPotential_eq_mul_energyPerParticle g₂ g₄,
      fun ρ hρ => cqEnergyPerParticle_eq_div g₂ g₄ hρ,
      fun ρ => cqPotential_factorization g₂ g₄ ρ hg₄.ne', ?_,
      fun ρ => cqEnergyPerParticle_complete_sq g₂ g₄ ρ hg₄.ne', ?_, ?_, ?_, ?_, ?_, ?_⟩
    · intro ρ hρ
      exact ⟨cqPotential_lower_bound hg₂ hg₄ hρ, cqPotential_eq_min_iff hg₂ hg₄ hρ⟩
    · intro ρ
      exact ⟨cqEnergyPerParticle_lower_bound hg₄ ρ, cqEnergyPerParticle_eq_min_iff hg₄ ρ⟩
    · have : 0 < 3 * g₂ ^ 2 / (16 * g₄) := by positivity
      linarith
    · intro ρ
      exact ⟨cqCompressibility_pos_iff hg₄ ρ, cqCompressibility_neg_iff hg₄ ρ⟩
    · intro ρ hρ
      exact cqBogoliubov_focusing_window hg₄ hρ
    · field_simp [hg₄.ne']
      ring
    · linarith
  · exact complex_probability_current_curl_identity
  · intro n W hW κ
    refine ⟨?_, ?_⟩
    · intro V u w
      exact ⟨discU1BondCurrent_antisymm hW κ u w,
        discU1_local_continuity W κ V u w,
        discU1_global_norm_conservation hW κ V u w⟩
    · intro V_t u w t₀ hu hw
      exact ⟨discU1_local_continuity_hasDerivAt W κ V_t u w t₀ hu hw,
        discU1_global_norm_conservation_hasDerivAt hW κ V_t u w t₀ hu hw⟩
  · refine ⟨?_, ?_, ?_, ?_, by norm_num, ?_, ?_, ?_⟩
    · unfold cqPotential; norm_num
    · unfold cqEnergyPerParticle; norm_num
    · unfold cqEnergyPerParticle; norm_num
    · have h := cqChemPotential_hasDerivAt 4 3 1
      convert h using 1
      norm_num
    · unfold complexVorticity; norm_num
    · unfold complexVorticity; norm_num
    · dsimp only
      refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
      · simp [discU1BondCurrent]
      · simp [discU1BondCurrent]
      · simp [discSchrodingerHu, discSchrodingerHw, Fin.sum_univ_two]
      · simp [discSchrodingerHu, discSchrodingerHw, Fin.sum_univ_two]
      · simp [discSchrodingerHu, discSchrodingerHw, discU1BondCurrent, Fin.sum_univ_two]
      · simp [discSchrodingerHu, discSchrodingerHw, discU1BondCurrent, Fin.sum_univ_two]
      · simp [discSchrodingerHu, discSchrodingerHw, Fin.sum_univ_two]

end SolitonsAndContinuity

/-! ## Registered Rung-2 NodeMeta Entries -/

section RegisteredNodes

def node_skyrme_s2_electric_magnetic_lorentz_and_gyrotropic_rodrigues_laws : NodeMeta :=
  { decl := ``skyrme_s2_electric_magnetic_lorentz_and_gyrotropic_rodrigues_laws,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: pointwise unit spin vector n ∈ S² (dot3 n n = 1) with tangent derivatives nx, ny, v ∈ T_n S², Skyrme charge density ρ_B = -n·(nx × ny)/(4π), electric Lorentz force F_E = (q_p/(4π))[(∂_x A₀)(n × ny) - (∂_y A₀)(n × nx)], gyrotropic magnetic force F_B = (q_B B_z)(n × v), and Rodrigues flow R(θ; n) v = cos θ v + sin θ (n × v)",
      "SCOPE: pointwise differential-geometric, algebraic, and frozen-n ODE identities on ℝ³/S² only; the continuum Euler-Lagrange link from A₀ ↦ A₀ + c to c(nx × ny) is informal motivation; does NOT formalize homotopy quantization Q = ∫ ρ_B d²x ∈ ℤ, global PDE well-posedness, full 3D Maxwell equations, Sobel/CFL numerical error, or GPU nuclear inertia scaling (0.42), Kelvin-Voigt smoothing (0.055*lap_v), force clamp (2.5), and speed cap (0.22)"
    ],
    title := "O(3) SKYRME ELECTRIC/MAGNETIC LORENTZ LAWS & EXACT GYROTROPIC RODRIGUES FLOW: proves S² tangency collapse nx × ny = skyrmeQ n nx ny • n (zero TS² projection), S² tangency, exact +q_p E ρ_B collective translation projections, swap antisymmetry, and antipodal charge-conjugation sign reversal of F_E under (n, nx, ny) ↦ (-n, -nx, -ny); proves S² tangency, strictly zero mechanical work (v · F_B = 0), exact perpendicular v × B collective force, collective velocity orthogonality vx F_Bx + vy F_By = 0, and antipodal charge-conjugation sign reversal of F_B; proves S² tangency preservation, speed-squared preservation, 1-parameter group law, and exact HasDerivAt frozen-n ODE solution d/dt R(t q_B B_z; n) v = F_B(n, R(t q_B B_z; n) v) for all t ∈ ℝ; verified on concrete proton and antipodal antiproton witnesses",
    paper := "Foundation/Rung2_Matter_3D/SkyrmeLorentzAndSolitons.lean (Module 33, Part 1)" }

def node_cubic_quintic_soliton_vorticity_and_discrete_u1_continuity : NodeMeta :=
  { decl := ``cubic_quintic_soliton_vorticity_and_discrete_u1_continuity,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: cubic-quintic self-coherence potential V(ρ) = -(g₂/2)ρ² + (g₄/3)ρ³ (g₂, g₄ > 0), energy per particle e(ρ) = -(g₂/2)ρ + (g₄/3)ρ² (with V(ρ) = ρ e(ρ)), 8-symbol algebraic unscaled current curl (∇ × J_e)_z (2κ absorbed into alpha_B on GPU), and conservative (η_e = 0) discrete Schrödinger ODE on an arbitrary finite symmetric weighted graph (n, W) with 2κ-scaled bond current J_{ij} = 2κ W_{ij}(u_i w_j - w_i u_j) and arbitrary real site potential V_t",
      "SCOPE: exact 1D real analysis / algebra, purely symbolic 8-variable algebraic cancellation for (∇ × J_e)_z (no 2D fderiv or Schwarz theorem formalized), and exact algebraic + pointwise temporal HasDerivAt continuity for the conservative η_e = 0 finite-graph ODE without sources; does NOT formalize 2D PDE soliton existence/orbital stability, dissipative relaxation (η_e > 0), amplitude clamping (|ψ| ≤ 1.6), recombination seed vac_amp, or explicit RK2 time-discretization error"
    ],
    title := "CUBIC–QUINTIC SOLITON ANTI-COLLAPSE & STABILITY BANDS, SYMBOLIC VORTICITY, & DISCRETE U(1) ELECTRON CONTINUITY: proves exact HasDerivAt links V'(ρ) = V_nl(ρ) = -g₂ρ + g₄ρ² and V_nl'(ρ) = -g₂ + 2 g₄ ρ, exact V(ρ) = ρ e(ρ) identity, algebraic factorization and global anti-collapse bound V(ρ) ≥ -g₂³/(6g₄²) on ρ ≥ 0 attained uniquely at ρ = g₂/g₄, completion of squares and unique free-electron self-binding saturation density ρ_* = 3g₂/(4g₄) with e(ρ_*) = -3g₂²/(16g₄) < 0, exact compressibility sign iff laws and Bogoliubov focusing window ρ V_nl'(ρ) < 0 ↔ 0 < ρ < g₂/(2g₄) with interior stability V_nl'(ρ_*) = (1/2)g₂ > 0, symbolic algebraic second-derivative cancellation for unscaled (∇ × J_e)_z = 2(u_x v_y - u_y v_x), and exact bond antisymmetry plus algebraic and pointwise temporal HasDerivAt site-by-site local continuity and global norm conservation for conservative (η_e = 0) discrete Schrödinger flow on any finite symmetric weighted graph, with concrete witnesses",
    paper := "Foundation/Rung2_Matter_3D/SkyrmeLorentzAndSolitons.lean (Module 33, Part 2)" }

end RegisteredNodes

end

end Foundation.Rung2.SkyrmeLorentzAndSolitons
