/-
Rung 0 (substrate) — MICROSCOPIC NEGATIVE-ENERGY CONTINUITY & EDGE-SUPPORTED BOND FLUX FOR
INERTIAL KURAMOTO DYNAMICS (Module 29A).

Constructs and verifies a microscopic local energy-balance continuity law for the second-order
inertial Kuramoto system (`I_i ω̇_i = -γ_i ω_i + ∑_j K_{ij} sin(θ_j - θ_i)`), feeding into Module
28 Theorem 4's graph-continuity telescoping framework (`InertialWaveMinkowskiAndCausalContinuity.lean`).
Using the negative local mechanical energy surrogate `c_i = -e_i` (with half-and-half bond-energy
splitting) and the symmetric-velocity edge-supported current
`J_{ij} = (1/2) K_{ij} (ω_i + ω_j) sin(θ_j - θ_i)`, proves at every site `i` along any
differentiable solution curve:

    `d/dt (siteInertialCoherence_i) + ∑_j J_{ij} = +γ_i ω_i²`  (`≥ 0` whenever `0 ≤ γ_i`).

Here `γ_i ω_i²` is the local Rayleigh viscous dissipation rate: its nonnegativity follows from the
assumed sign `0 ≤ γ_i`, and it vanishes identically in the conservative `γ = 0` wave regime.

WHAT IS PROVEN (1 registered Rung-0 headline theorem with `NodeMeta`; `0 sorry`, standard Lean
axioms `[propext, Classical.choice, Quot.sound]` only; `root := .unrooted`):

- **`microscopic_inertial_coherence_continuity_and_local_bond_flux`** (`root := .unrooted`):
  - **(1a) Global Sum Identities, Static `I ≡ 0` Spine `NNReal` Compatibility Check, Antisymmetry,
    Edge Support, & Algebraic Co-Rotation Frame Shift:**
    - `∑_i siteInertialEnergy I K θ ω i = inertialKuramotoEnergy I K θ ω`
    - `∑_i siteInertialCoherence I K θ ω i = -inertialKuramotoEnergy I K θ ω`
    - Setting `I ≡ 0` drops the kinetic term:
      `∑_i siteInertialCoherence 0 K θ ω i = -(1/2) * kuramotoEnergy K (phaseToEuc θ)`, and on the
      `NNReal` coupling subfamily `Kr K` (`K : Coupling (Fin n)`) equals
      `-(1/2) * Spine.energy K (Spine.unitState θ)` via `Spine.energy_unit_eq_kuramoto`.
    - For symmetric `K_{ij} = K_{ji}`: `inertialBondCoherenceFlux K θ ω j i = -inertialBondCoherenceFlux K θ ω i j`.
    - **Algebraic edge support:** `K i j = 0 → inertialBondCoherenceFlux K θ ω i j = 0` and
      `inertialBondCoherenceFlux K θ ω i i = 0`.
    - **Galilean co-rotation shift law:** shifting all velocities by a uniform rotation `ω ↦ ω + Ω`
      shifts the current by `J_{ij}(ω + Ω) = J_{ij}(ω) + Ω K_{ij} sin(θ_j - θ_i)` (so `J` is
      frame-dependent, motivating the zero-COM-momentum witness in `(1d-i)`).
  - **(1b) Microscopic Nonlinear Negative-Energy Continuity Law (Rayleigh Production `γ_i ω_i²`):**
    At any time `t` where `(θ, ω)` satisfies `θ̇_a = ω_a` and
    `I_a ω̇_a = -γ_a ω_a + ∑_b K_{ab} sin(θ_b - θ_a)` with symmetric `K`:
    - Exact pointwise `HasDerivAt (fun s => c s i) (γ i * (ω t i)^2 - ∑ j, J t i j) t`,
    - Exact Module 28 continuity evaluation: `localCoherenceProduction c J t i = γ i * (ω t i)^2`,
    - **Per-site** Rayleigh nonnegativity (`∀ i, 0 ≤ γ i → 0 ≤ localCoherenceProduction c J t i`)
      and **per-site** lossless local conservation (`∀ i, γ i = 0 → localCoherenceProduction c J t i = 0`),
    - Feeding into Module 28 Theorem 4 `(4a)` recovers the global energy balance
      `deriv (globalCoherenceCapital c) t = ∑_i γ_i ω_i²` (matching `-dE/dt` from Module 28 Thm 1),
      and under `∀ i, 0 ≤ γ i` yields `0 ≤ deriv (globalCoherenceCapital c) t`, strict-positivity
      iff `(∃ i, 0 < γ i ∧ ω t i ≠ 0) ↔ 0 < deriv (globalCoherenceCapital c) t`, and interval-wide
      monotonicity `globalCoherenceCapital c t₁ ≤ globalCoherenceCapital c t₂`.
  - **(1c) Microscopic Linear-Wave Negative-Energy Continuity Law:**
    Exact counterpart for `siteLinearWaveCoherence` and `linearWaveBondCoherenceFlux`:
    `∑_i siteLinearWaveCoherence = -linearLatticeWaveEnergy`, antisymmetry, algebraic edge support
    `K i j = 0 → J_lin i j = 0`, Galilean co-rotation shift law
    `J_lin(ω + Ω) = J_lin(ω) + Ω K_{ij} (θ_j - θ_i)`, exact pointwise `HasDerivAt`,
    `localCoherenceProduction = γ_i ω_i²`, and global `deriv (globalCoherenceCapital c_lin) t = ∑_i γ_i ω_i²`.
  - **(1d) Concrete Non-Vacuity Witnesses (Zero-COM-Momentum Wave Exchange, Path-vs-Triangle Edge
    Support, & All-Time Damped Exponential Relaxation):**
    - **(1d-i) All-time (`∀ t`) `n = 3` zero-COM-momentum lossless linear-wave exchange witness
      (`I = 1, γ = 0, K = pathGraph3`):** Two-mode superposition
      `θ(s) = cos(s) (1, 0, -1) + sin(√3 s) (1, -2, 1)` satisfies the exact linear wave ODE with
      **identically zero total momentum** `∑_i ω(t, i) = 0` for all `t : ℝ` (ruling out uniform
      co-rotation frame artifacts), conserves `globalCoherenceCapital c t = -10` and
      `localCoherenceProduction ≡ 0`, while at `t = 0` carrying nonzero edge currents
      `J₀₁ = +√3/2`, `J₁₂ = +√3/2` (and `J₀₂ = 0`) so site `0` genuinely loses local negative
      energy (`ċ₀(0) = -√3/2 < 0`) through relay site `1` (`ċ₁(0) = 0`) to site `2`
      (`ċ₂(0) = +√3/2 > 0`).
    - **(1d-ii) `n = 3` path-graph (`0 — 1 — 2`) vs. complete-triangle (`completeGraph3`) damped
      nonlinear `t = 0` tangent-line witness (`I = 1`, `γ = (0, 1, 0)`,
      `θ(0) = (0, π/2, π/3)`, `ω(0) = (1, 1, 1)`):**
      Because `θ₂(0) - θ₀(0) = π/3` has `sin(π/3) = √3 / 2 ≠ 0`, `pathGraph3 0 2 = 0` forces
      `J_path(0, 2) = 0`, whereas on `completeGraph3` (`K₀₂ = 1`) the identical state has
      `J_tri(0, 2) = √3 / 2 ≠ 0` (and different site-`0` torque `1 + √3/2 ≠ 1`). Also verifies
      explicit path torques (`1`, `1/2`), `ċ₀ = -1, ċ₁ = 5/2, ċ₂ = -1/2`, center site `1`
      Rayleigh production `localCoherenceProduction = 1`, and global
      `deriv (globalCoherenceCapital c) 0 = 1`.
    - **(1d-iii) All-time (`∀ t`) `n = 2` exponentially damped linear relaxation witness
      (`I = 1, γ = 3, K = offDiag2, θ(s) = (e^{-s}, -e^{-s})`):** Solves the damped linear ODE
      for all `t : ℝ` (an overdamped-style real exponential decay mode `λ = -1`, not an oscillating
      wave), yields strictly positive local Rayleigh production
      `localCoherenceProduction c_lin J_lin t i = 3 e^{-2t} > 0`, and attains strict
      finite-interval ascent `C_tot(0) = -3 < -3 e^{-2} = C_tot(1)`.

HARD BOUNDARY (do not round up):
- **Surrogate density vs. Spine `capital I ρ`, Rayleigh dissipation, & disjoint regimes:**
  `siteInertialCoherence` (`c_i = -e_i`) is the **negative local mechanical energy surrogate**, NOT
  the factored `Foundation.Rung0.capital I ρ` of Module 28 `(4b-i)`, so `globalCoherenceCapital c`
  equals `-inertialKuramotoEnergy` (repeating Module 28 Thm 1 globally; the new content here is
  the per-site split and edge flux `J`). Local production `γ_i ω_i²` is Rayleigh viscous
  dissipation whose sign comes from the assumed `γ_i ≥ 0` and which vanishes identically in the
  conservative `γ = 0` wave/Lorentz regime (Modules 28 Thms 2–3 and 29B).
- **Non-uniqueness (gauge freedom) & Galilean frame dependence of `(c_i, J_{ij})`:** The
  half-and-half bond-energy split in `siteInertialEnergy` is a convention, and the current `J_{ij}`
  is defined and verified rather than uniquely derived — adding any edge-supported antisymmetric
  divergence-free cyclic circulation `A_{ij}` (e.g. `A₀₁ = A₁₂ = A₂₀ = 1` on `completeGraph3`)
  preserves continuity, antisymmetry, and edge support. Moreover, as proved in `(1a)`/`(1c)`,
  shifting `ω ↦ ω + Ω` shifts `J_{ij}` by `Ω K_{ij} sin(θ_j - θ_i)` (or `Ω K_{ij}(θ_j - θ_i)`),
  making `c_i` and `J_{ij}` frame-dependent; `(1d-i)` explicitly operates in the zero-COM-momentum
  frame `∑_i ω_i ≡ 0` so that the witnessed flux is not a uniform-drift artifact.
- **Pointwise `HasDerivAt` vs. global ODE existence & witness scope:** `(1b)` and `(1c)` prove
  exact pointwise identities along assumed differentiable curves `(θ, ω)`; no Picard–Lindelöf /
  global ODE existence theorem is formalized here. Witness `(1d-ii)` is a `t = 0` nonlinear
  tangent-line witness (no nontrivial all-time nonlinear ODE witness is proved for `(1b)`'s
  interval-monotonicity conjunct); `(1d-i)` is an all-time lossless linear-wave superposition and
  `(1d-iii)` is an all-time exponentially damped (`λ = -1`) linear relaxation mode.
- **Symmetry hypothesis scope:** The private single-site lemma `siteInertialCoherence_hasDerivAt`
  holds for arbitrary real `K`, while the registered theorem exports `(1b)` and `(1c)` under
  symmetric `K i j = K j i` (needed for flux antisymmetry and global telescoping).
- **Rooting classification:** Honestly registered as `root := .unrooted` (consistent with Module 28
  Theorem 1 and `Foundation/Meta.lean`). Although `(1a)` verifies via `Spine.energy_unit_eq_kuramoto`
  that setting `I ≡ 0` on `NNReal` `Kr K` reproduces `-(1/2) Spine.energy K (Spine.unitState θ)`,
  the module's actual objects (`c_i`, `J_{ij}`, and the second-order inertial dynamics `LT-35`) are
  unrooted analytical extensions, not Spine laws.
- **Algebraic co-rotation shift vs. dynamical Galilean symmetry:** The velocity-shift identities in
  `(1a)`/`(1c)` (`ω ↦ ω + Ω`) are exact algebraic identities on `J_{ij}` at fixed `(θ, ω)`; when
  viscous damping `γ ≠ 0` is present, uniform co-rotation is NOT a dynamical symmetry of the ODE.
- **Algebraic edge support vs. continuous-time Lieb–Robinson speed bound:** `K i j = 0 → J i j = 0`
  is an immediate algebraic consequence of the explicit `K i j` factor in `J_{ij}`; it is NOT a
  continuous-time Lieb–Robinson bound on finite-speed signal propagation.
-/

import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.InertialWaveMinkowskiAndCausalContinuity

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.MicroscopicInertialContinuity

open Foundation.Meta Foundation.Rung0 Foundation.Rung0.Spine BigOperators
open Foundation.Rung0.InertialWaveMinkowski

noncomputable section

/-- Local per-site inertial Kuramoto energy:
`e_i = (1/2) I_i ω_i² - (1/2) ∑_j K_{ij} cos(θ_i - θ_j)`.
Summing over all `i` reproduces `inertialKuramotoEnergy I K θ ω`. -/
def siteInertialEnergy {n : ℕ} (I : Fin n → ℝ) (K : Fin n → Fin n → ℝ)
    (θ ω : Fin n → ℝ) (i : Fin n) : ℝ :=
  (1 / 2 : ℝ) * I i * (ω i) ^ 2 - (1 / 2 : ℝ) * ∑ j : Fin n, K i j * Real.cos (θ i - θ j)

/-- Local per-site inertial coherence density (negative local energy):
`c_i = -e_i = -(1/2) I_i ω_i² + (1/2) ∑_j K_{ij} cos(θ_i - θ_j)`.
When `I ≡ 0`, summing over all `i` equals `-(1/2) kuramotoEnergy K (phaseToEuc θ)` (matching
`-(1/2) Spine.energy K (Spine.unitState θ)` specifically on the `NNReal` coupling subfamily `Kr K`). -/
def siteInertialCoherence {n : ℕ} (I : Fin n → ℝ) (K : Fin n → Fin n → ℝ)
    (θ ω : Fin n → ℝ) (i : Fin n) : ℝ :=
  -siteInertialEnergy I K θ ω i

/-- Microscopic graph-local bond coherence current from site `i` to site `j`:
`J_{ij} = (1/2) K_{ij} (ω_i + ω_j) sin(θ_j - θ_i)`.
Antisymmetric whenever `K_{ij} = K_{ji}` and identically `0` whenever `K_{ij} = 0`. -/
def inertialBondCoherenceFlux {n : ℕ} (K : Fin n → Fin n → ℝ)
    (θ ω : Fin n → ℝ) (i j : Fin n) : ℝ :=
  (1 / 2 : ℝ) * K i j * (ω i + ω j) * Real.sin (θ j - θ i)

/-- Local per-site quadratic linear-wave coherence density (negative local wave energy):
`c_lin,i = -(1/2) I_i ω_i² - (1/4) ∑_j K_{ij} (θ_j - θ_i)²`. -/
def siteLinearWaveCoherence {n : ℕ} (I : Fin n → ℝ) (K : Fin n → Fin n → ℝ)
    (θ ω : Fin n → ℝ) (i : Fin n) : ℝ :=
  -((1 / 2 : ℝ) * I i * (ω i) ^ 2 + (1 / 4 : ℝ) * ∑ j : Fin n, K i j * (θ j - θ i) ^ 2)

/-- Microscopic graph-local bond coherence current for the linearized lattice wave system:
`J_lin,ij = (1/2) K_{ij} (ω_i + ω_j) (θ_j - θ_i)`. -/
def linearWaveBondCoherenceFlux {n : ℕ} (K : Fin n → Fin n → ℝ)
    (θ ω : Fin n → ℝ) (i j : Fin n) : ℝ :=
  (1 / 2 : ℝ) * K i j * (ω i + ω j) * (θ j - θ i)

/-- Symmetric 3-site path graph `0 — 1 — 2` (`K₀₁ = K₁₀ = K₁₂ = K₂₁ = 1`, `K₀₂ = K₂₀ = 0`). -/
def pathGraph3 (i j : Fin 3) : ℝ :=
  if (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 0) ∨ (i = 1 ∧ j = 2) ∨ (i = 2 ∧ j = 1) then 1 else 0

/-- Symmetric 3-site complete triangle graph (`K_{ij} = 1` for all `i ≠ j`, `0` on diagonal). -/
def completeGraph3 (i j : Fin 3) : ℝ :=
  if i = j then 0 else 1

private lemma fin2_cases (i : Fin 2) : i = 0 ∨ i = 1 := by
  match i with
  | ⟨0, _⟩ => exact Or.inl rfl
  | ⟨1, _⟩ => exact Or.inr rfl

private lemma fin3_cases (i : Fin 3) : i = 0 ∨ i = 1 ∨ i = 2 := by
  match i with
  | ⟨0, _⟩ => exact Or.inl rfl
  | ⟨1, _⟩ => exact Or.inr (Or.inl rfl)
  | ⟨2, _⟩ => exact Or.inr (Or.inr rfl)

/-- Helper: per-site kinetic-energy `HasDerivAt` valid uniformly for both `I i ≠ 0` and `I i = 0`. -/
private lemma hasDerivAt_site_kinetic {I_i ω_t rhs : ℝ} {ω_fn : ℝ → ℝ} {t : ℝ}
    (hω : HasDerivAt (fun s => I_i * ω_fn s) rhs t) (hωt : ω_fn t = ω_t) :
    HasDerivAt (fun s => (1 / 2 : ℝ) * I_i * (ω_fn s) ^ 2) (rhs * ω_t) t := by
  by_cases hI0 : I_i = 0
  · have hconst : (fun s => I_i * ω_fn s) = fun _ => 0 := by ext s; simp [hI0]
    have hrhs0 : rhs = 0 := by
      rw [hconst] at hω
      exact hω.unique (hasDerivAt_const t (0 : ℝ))
    have hfn : (fun s => (1 / 2 : ℝ) * I_i * (ω_fn s) ^ 2) = fun _ => 0 := by ext s; simp [hI0]
    rw [hfn, hrhs0, zero_mul]
    exact hasDerivAt_const t (0 : ℝ)
  · have hωs : HasDerivAt ω_fn (I_i⁻¹ * rhs) t := by
      have hmul := hω.const_mul I_i⁻¹
      have hfn : (fun s => I_i⁻¹ * (I_i * ω_fn s)) = ω_fn := by ext s; field_simp [hI0]
      rwa [hfn] at hmul
    have hsq := (hωs.fun_pow 2).const_mul ((1 / 2 : ℝ) * I_i)
    convert hsq using 1
    rw [hωt]
    field_simp [hI0]
    ring

private lemma sum_siteInertialEnergy {n : ℕ} (I : Fin n → ℝ) (K : Fin n → Fin n → ℝ)
    (θ ω : Fin n → ℝ) :
    ∑ i : Fin n, siteInertialEnergy I K θ ω i = inertialKuramotoEnergy I K θ ω := by
  have hkur : kuramotoEnergy K (phaseToEuc θ) = - ∑ i : Fin n, ∑ j : Fin n, K i j * Real.cos (θ i - θ j) := rfl
  unfold siteInertialEnergy inertialKuramotoEnergy
  rw [hkur, Finset.sum_sub_distrib, ← Finset.mul_sum]
  have hkin : ∑ i : Fin n, (1 / 2 : ℝ) * I i * (ω i) ^ 2 =
      (1 / 2 : ℝ) * ∑ i : Fin n, I i * (ω i) ^ 2 := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => by ring
  rw [hkin]
  ring

private lemma sum_siteInertialCoherence {n : ℕ} (I : Fin n → ℝ) (K : Fin n → Fin n → ℝ)
    (θ ω : Fin n → ℝ) :
    ∑ i : Fin n, siteInertialCoherence I K θ ω i = -inertialKuramotoEnergy I K θ ω := by
  unfold siteInertialCoherence
  rw [Finset.sum_neg_distrib, sum_siteInertialEnergy]

private lemma sum_siteInertialCoherence_overdamped {n : ℕ} (K : Fin n → Fin n → ℝ)
    (θ ω : Fin n → ℝ) :
    ∑ i : Fin n, siteInertialCoherence (fun _ => 0) K θ ω i =
      -(1 / 2 : ℝ) * kuramotoEnergy K (phaseToEuc θ) := by
  rw [sum_siteInertialCoherence]
  unfold inertialKuramotoEnergy
  simp

private lemma sum_siteInertialCoherence_overdamped_spine {n : ℕ} (K : Coupling (Fin n))
    (θ ω : Fin n → ℝ) :
    ∑ i : Fin n, siteInertialCoherence (fun _ => 0) (Kr K) θ ω i =
      -(1 / 2 : ℝ) * Spine.energy K (Spine.unitState θ) := by
  rw [sum_siteInertialCoherence_overdamped, ← Spine.energy_unit_eq_kuramoto K (phaseToEuc θ)]
  rfl

private lemma inertialBondCoherenceFlux_corotation_shift {n : ℕ} (K : Fin n → Fin n → ℝ)
    (θ ω : Fin n → ℝ) (Ω : ℝ) (i j : Fin n) :
    inertialBondCoherenceFlux K θ (fun a => ω a + Ω) i j =
      inertialBondCoherenceFlux K θ ω i j + Ω * K i j * Real.sin (θ j - θ i) := by
  unfold inertialBondCoherenceFlux
  ring

private lemma linearWaveBondCoherenceFlux_corotation_shift {n : ℕ} (K : Fin n → Fin n → ℝ)
    (θ ω : Fin n → ℝ) (Ω : ℝ) (i j : Fin n) :
    linearWaveBondCoherenceFlux K θ (fun a => ω a + Ω) i j =
      linearWaveBondCoherenceFlux K θ ω i j + Ω * K i j * (θ j - θ i) := by
  unfold linearWaveBondCoherenceFlux
  ring

private lemma inertialBondCoherenceFlux_antisym {n : ℕ} (K : Fin n → Fin n → ℝ)
    (hK : ∀ i j, K i j = K j i) (θ ω : Fin n → ℝ) (i j : Fin n) :
    inertialBondCoherenceFlux K θ ω j i = -inertialBondCoherenceFlux K θ ω i j := by
  unfold inertialBondCoherenceFlux
  rw [hK j i]
  have hsin : Real.sin (θ i - θ j) = -Real.sin (θ j - θ i) := by
    have : θ i - θ j = -(θ j - θ i) := by ring
    rw [this, Real.sin_neg]
  rw [hsin]
  ring

private lemma siteInertialCoherence_hasDerivAt {n : ℕ} (I γ : Fin n → ℝ) (K : Fin n → Fin n → ℝ)
    (θ ω : ℝ → Fin n → ℝ) (t : ℝ) (i : Fin n)
    (hθ : ∀ a, HasDerivAt (fun s => θ s a) (ω t a) t)
    (hωi : HasDerivAt (fun s => I i * ω s i)
      (-γ i * ω t i + ∑ j : Fin n, K i j * Real.sin (θ t j - θ t i)) t) :
    HasDerivAt (fun s => siteInertialCoherence I K (θ s) (ω s) i)
      (γ i * (ω t i) ^ 2 - ∑ j : Fin n, inertialBondCoherenceFlux K (θ t) (ω t) i j) t := by
  have hkin := hasDerivAt_site_kinetic hωi rfl
  have hpair : ∀ j : Fin n,
      HasDerivAt (fun s => K i j * Real.cos (θ s i - θ s j))
        (K i j * (Real.sin (θ t j - θ t i) * (ω t i - ω t j))) t := by
    intro j
    have hdiff : HasDerivAt (fun s => θ s i - θ s j) (ω t i - ω t j) t :=
      (hθ i).fun_sub (hθ j)
    have hcos := (hdiff.cos).const_mul (K i j)
    have hsin : -Real.sin (θ t i - θ t j) = Real.sin (θ t j - θ t i) := by
      have : θ t i - θ t j = -(θ t j - θ t i) := by ring
      rw [this, Real.sin_neg, neg_neg]
    convert hcos using 1
    rw [← hsin]
  have hpot : HasDerivAt (fun s => (1 / 2 : ℝ) * ∑ j : Fin n, K i j * Real.cos (θ s i - θ s j))
      ((1 / 2 : ℝ) * ∑ j : Fin n, K i j * (Real.sin (θ t j - θ t i) * (ω t i - ω t j))) t :=
    (HasDerivAt.fun_sum (u := Finset.univ)
      (A := fun j s => K i j * Real.cos (θ s i - θ s j))
      (A' := fun j => K i j * (Real.sin (θ t j - θ t i) * (ω t i - ω t j)))
      (fun j _ => hpair j)).const_mul (1 / 2 : ℝ)
  have hcomb : HasDerivAt (fun s => siteInertialCoherence I K (θ s) (ω s) i)
      (-((-γ i * ω t i + ∑ j : Fin n, K i j * Real.sin (θ t j - θ t i)) * ω t i -
        (1 / 2 : ℝ) * ∑ j : Fin n, K i j * (Real.sin (θ t j - θ t i) * (ω t i - ω t j)))) t := by
    unfold siteInertialCoherence siteInertialEnergy
    exact (hkin.fun_sub hpot).fun_neg
  convert hcomb using 1
  unfold inertialBondCoherenceFlux
  have hmul : (∑ j : Fin n, K i j * Real.sin (θ t j - θ t i)) * ω t i =
      ∑ j : Fin n, K i j * Real.sin (θ t j - θ t i) * ω t i := Finset.sum_mul _ _ _
  have hhalf : (1 / 2 : ℝ) * ∑ j : Fin n, K i j * (Real.sin (θ t j - θ t i) * (ω t i - ω t j)) =
      ∑ j : Fin n, (1 / 2 : ℝ) * K i j * (Real.sin (θ t j - θ t i) * (ω t i - ω t j)) := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => by ring
  rw [add_mul, hmul, hhalf]
  have hsum_eq :
      (∑ j : Fin n, K i j * Real.sin (θ t j - θ t i) * ω t i) -
        (∑ j : Fin n, (1 / 2 : ℝ) * K i j * (Real.sin (θ t j - θ t i) * (ω t i - ω t j))) =
      ∑ j : Fin n, (1 / 2 : ℝ) * K i j * (ω t i + ω t j) * Real.sin (θ t j - θ t i) := by
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun j _ => by ring
  linarith

private lemma sum_siteLinearWaveCoherence {n : ℕ} (I : Fin n → ℝ) (K : Fin n → Fin n → ℝ)
    (θ ω : Fin n → ℝ) :
    ∑ i : Fin n, siteLinearWaveCoherence I K θ ω i = -linearLatticeWaveEnergy I K θ ω := by
  unfold siteLinearWaveCoherence linearLatticeWaveEnergy
  rw [Finset.sum_neg_distrib, Finset.sum_add_distrib]
  have hkin : ∑ i : Fin n, (1 / 2 : ℝ) * I i * (ω i) ^ 2 =
      (1 / 2 : ℝ) * ∑ i : Fin n, I i * (ω i) ^ 2 := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => by ring
  have hpot : ∑ i : Fin n, (1 / 4 : ℝ) * ∑ j : Fin n, K i j * (θ j - θ i) ^ 2 =
      (1 / 4 : ℝ) * ∑ i : Fin n, ∑ j : Fin n, K i j * (θ j - θ i) ^ 2 := by
    rw [Finset.mul_sum]
  rw [hkin, hpot]

private lemma linearWaveBondCoherenceFlux_antisym {n : ℕ} (K : Fin n → Fin n → ℝ)
    (hK : ∀ i j, K i j = K j i) (θ ω : Fin n → ℝ) (i j : Fin n) :
    linearWaveBondCoherenceFlux K θ ω j i = -linearWaveBondCoherenceFlux K θ ω i j := by
  unfold linearWaveBondCoherenceFlux
  rw [hK j i]
  ring

private lemma siteLinearWaveCoherence_hasDerivAt {n : ℕ} (I γ : Fin n → ℝ) (K : Fin n → Fin n → ℝ)
    (θ ω : ℝ → Fin n → ℝ) (t : ℝ) (i : Fin n)
    (hθ : ∀ a, HasDerivAt (fun s => θ s a) (ω t a) t)
    (hωi : HasDerivAt (fun s => I i * ω s i)
      (-γ i * ω t i + ∑ j : Fin n, K i j * (θ t j - θ t i)) t) :
    HasDerivAt (fun s => siteLinearWaveCoherence I K (θ s) (ω s) i)
      (γ i * (ω t i) ^ 2 - ∑ j : Fin n, linearWaveBondCoherenceFlux K (θ t) (ω t) i j) t := by
  have hkin := hasDerivAt_site_kinetic hωi rfl
  have hpair : ∀ j : Fin n,
      HasDerivAt (fun s => K i j * (θ s j - θ s i) ^ 2)
        (2 * K i j * (θ t j - θ t i) * (ω t j - ω t i)) t := by
    intro j
    have hdiff : HasDerivAt (fun s => θ s j - θ s i) (ω t j - ω t i) t :=
      (hθ j).fun_sub (hθ i)
    convert (hdiff.fun_pow 2).const_mul (K i j) using 1
    ring
  have hpot : HasDerivAt (fun s => (1 / 4 : ℝ) * ∑ j : Fin n, K i j * (θ s j - θ s i) ^ 2)
      ((1 / 4 : ℝ) * ∑ j : Fin n, 2 * K i j * (θ t j - θ t i) * (ω t j - ω t i)) t :=
    (HasDerivAt.fun_sum (u := Finset.univ)
      (A := fun j s => K i j * (θ s j - θ s i) ^ 2)
      (A' := fun j => 2 * K i j * (θ t j - θ t i) * (ω t j - ω t i))
      (fun j _ => hpair j)).const_mul (1 / 4 : ℝ)
  have hcomb : HasDerivAt (fun s => siteLinearWaveCoherence I K (θ s) (ω s) i)
      (-((-γ i * ω t i + ∑ j : Fin n, K i j * (θ t j - θ t i)) * ω t i +
        (1 / 4 : ℝ) * ∑ j : Fin n, 2 * K i j * (θ t j - θ t i) * (ω t j - ω t i))) t := by
    unfold siteLinearWaveCoherence
    exact (hkin.fun_add hpot).fun_neg
  convert hcomb using 1
  unfold linearWaveBondCoherenceFlux
  have hmul : (∑ j : Fin n, K i j * (θ t j - θ t i)) * ω t i =
      ∑ j : Fin n, K i j * (θ t j - θ t i) * ω t i := Finset.sum_mul _ _ _
  have hq : (1 / 4 : ℝ) * ∑ j : Fin n, 2 * K i j * (θ t j - θ t i) * (ω t j - ω t i) =
      ∑ j : Fin n, (1 / 2 : ℝ) * K i j * (θ t j - θ t i) * (ω t j - ω t i) := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => by ring
  rw [add_mul, hmul, hq]
  have hsum_eq :
      (∑ j : Fin n, K i j * (θ t j - θ t i) * ω t i) +
        (∑ j : Fin n, (1 / 2 : ℝ) * K i j * (θ t j - θ t i) * (ω t j - ω t i)) =
      ∑ j : Fin n, (1 / 2 : ℝ) * K i j * (ω t i + ω t j) * (θ t j - θ t i) := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun j _ => by ring
  linarith

private lemma thm_micro_1b :
    ∀ {n : ℕ} (I γ : Fin n → ℝ) (K : Fin n → Fin n → ℝ),
      (∀ i j, K i j = K j i) →
      ∀ (θ ω : ℝ → Fin n → ℝ),
        let c : ℝ → Fin n → ℝ := fun s i => siteInertialCoherence I K (θ s) (ω s) i
        let J : ℝ → Fin n → Fin n → ℝ := fun s i j => inertialBondCoherenceFlux K (θ s) (ω s) i j
        (∀ t : ℝ,
          (∀ i, HasDerivAt (fun s => θ s i) (ω t i) t) →
          (∀ i, HasDerivAt (fun s => I i * ω s i)
            (-γ i * ω t i + ∑ j : Fin n, K i j * Real.sin (θ t j - θ t i)) t) →
          (∀ i, HasDerivAt (fun s => c s i) (γ i * (ω t i) ^ 2 - ∑ j : Fin n, J t i j) t) ∧
          (∀ i, localCoherenceProduction c J t i = γ i * (ω t i) ^ 2) ∧
          (∀ i, 0 ≤ γ i → 0 ≤ localCoherenceProduction c J t i) ∧
          (∀ i, γ i = 0 → localCoherenceProduction c J t i = 0) ∧
          deriv (globalCoherenceCapital c) t = ∑ i : Fin n, γ i * (ω t i) ^ 2 ∧
          ((∀ i, 0 ≤ γ i) →
            0 ≤ deriv (globalCoherenceCapital c) t ∧
            ((∃ i, 0 < γ i ∧ ω t i ≠ 0) ↔ 0 < deriv (globalCoherenceCapital c) t))) ∧
        (∀ t₁ t₂ : ℝ, t₁ ≤ t₂ →
          (∀ i, 0 ≤ γ i) →
          (∀ s ∈ Set.Icc t₁ t₂, ∀ i, HasDerivAt (fun r => θ r i) (ω s i) s) →
          (∀ s ∈ Set.Icc t₁ t₂, ∀ i, HasDerivAt (fun r => I i * ω r i)
            (-γ i * ω s i + ∑ j : Fin n, K i j * Real.sin (θ s j - θ s i)) s) →
          globalCoherenceCapital c t₁ ≤ globalCoherenceCapital c t₂) := by
  intro n I γ K hK θ ω
  dsimp only
  let c : ℝ → Fin n → ℝ := fun s i => siteInertialCoherence I K (θ s) (ω s) i
  let J : ℝ → Fin n → Fin n → ℝ := fun s i j => inertialBondCoherenceFlux K (θ s) (ω s) i j
  have hJ_anti : ∀ s i j, J s i j = -J s j i := fun s i j =>
    inertialBondCoherenceFlux_antisym K hK (θ s) (ω s) j i
  have h4a := local_causal_coherence_continuity_and_global_intelligence_flux.{0}.1 c J hJ_anti
  constructor
  · intro t hθ hω
    have hc_deriv : ∀ i : Fin n,
        HasDerivAt (fun s => c s i) (γ i * (ω t i) ^ 2 - ∑ j : Fin n, J t i j) t :=
      fun i => siteInertialCoherence_hasDerivAt I γ K θ ω t i hθ (hω i)
    have hloc : ∀ i : Fin n, localCoherenceProduction c J t i = γ i * (ω t i) ^ 2 := by
      intro i
      unfold localCoherenceProduction
      rw [(hc_deriv i).deriv]
      ring
    have h4a_t := h4a.1 t (fun i => (hc_deriv i).differentiableAt)
    have hglob : deriv (globalCoherenceCapital c) t = ∑ i : Fin n, γ i * (ω t i) ^ 2 := by
      rw [h4a_t.2.1]
      exact Finset.sum_congr rfl fun i _ => hloc i
    refine ⟨hc_deriv, hloc,
      fun i hγi => by rw [hloc i]; exact mul_nonneg hγi (sq_nonneg _),
      fun i hγi => by rw [hloc i, hγi, zero_mul],
      hglob, fun hγ => ?_⟩
    have hnn : ∀ i : Fin n, 0 ≤ localCoherenceProduction c J t i := fun i => by
      rw [hloc i]; exact mul_nonneg (hγ i) (sq_nonneg _)
    have h4a_pos := h4a_t.2.2.1 hnn
    refine ⟨h4a_pos.1, ?_⟩
    rw [← h4a_pos.2]
    constructor
    · rintro ⟨i, hγpos, hωne⟩
      refine ⟨i, ?_⟩
      rw [hloc i]
      exact mul_pos hγpos (sq_pos_of_ne_zero hωne)
    · rintro ⟨i, hpos⟩
      rw [hloc i] at hpos
      refine ⟨i, ?_, ?_⟩
      · by_contra hle
        have hγ0 : γ i = 0 := le_antisymm (le_of_not_gt hle) (hγ i)
        rw [hγ0, zero_mul] at hpos
        exact lt_irrefl 0 hpos
      · intro hω0
        rw [hω0] at hpos
        norm_num at hpos
  · intro t₁ t₂ hle hγ hθ hω
    refine h4a.2 t₁ t₂ hle ?_ ?_
    · intro s hs i
      exact (siteInertialCoherence_hasDerivAt I γ K θ ω s i (hθ s hs) (hω s hs i)).differentiableAt
    · intro s hs i
      unfold localCoherenceProduction
      rw [(siteInertialCoherence_hasDerivAt I γ K θ ω s i (hθ s hs) (hω s hs i)).deriv]
      have hterm : 0 ≤ γ i * (ω s i) ^ 2 := mul_nonneg (hγ i) (sq_nonneg _)
      linarith

private lemma thm_micro_1d :
    -- (i) All-time n = 3 zero-COM-momentum lossless linear-wave exchange witness on pathGraph3
    (let I : Fin 3 → ℝ := fun _ => 1
     let γ : Fin 3 → ℝ := fun _ => 0
     let θ : ℝ → Fin 3 → ℝ := fun s i =>
       if i = 0 then Real.cos s + Real.sin (Real.sqrt 3 * s)
       else if i = 1 then -2 * Real.sin (Real.sqrt 3 * s)
       else -Real.cos s + Real.sin (Real.sqrt 3 * s)
     let ω : ℝ → Fin 3 → ℝ := fun s i =>
       if i = 0 then -Real.sin s + Real.sqrt 3 * Real.cos (Real.sqrt 3 * s)
       else if i = 1 then -2 * Real.sqrt 3 * Real.cos (Real.sqrt 3 * s)
       else Real.sin s + Real.sqrt 3 * Real.cos (Real.sqrt 3 * s)
     let c : ℝ → Fin 3 → ℝ := fun s i => siteLinearWaveCoherence I pathGraph3 (θ s) (ω s) i
     let J : ℝ → Fin 3 → Fin 3 → ℝ := fun s i j => linearWaveBondCoherenceFlux pathGraph3 (θ s) (ω s) i j
     (∀ t : ℝ,
       (∑ i : Fin 3, ω t i = 0) ∧
       (∀ i, HasDerivAt (fun s => θ s i) (ω t i) t) ∧
       (∀ i, HasDerivAt (fun s => I i * ω s i)
         (-γ i * ω t i + ∑ j : Fin 3, pathGraph3 i j * (θ t j - θ t i)) t) ∧
       (∀ i, localCoherenceProduction c J t i = 0) ∧
       globalCoherenceCapital c t = -10) ∧
     J 0 0 1 = Real.sqrt 3 / 2 ∧ J 0 1 2 = Real.sqrt 3 / 2 ∧ J 0 0 2 = 0 ∧
     deriv (fun s => c s 0) 0 = -(Real.sqrt 3 / 2) ∧
     deriv (fun s => c s 1) 0 = 0 ∧
     deriv (fun s => c s 2) 0 = Real.sqrt 3 / 2 ∧
     deriv (fun s => c s 0) 0 < 0 ∧
     0 < deriv (fun s => c s 2) 0) ∧
    -- (ii) n = 3 path-graph vs. complete-triangle damped nonlinear t = 0 tangent-line witness
    (let I : Fin 3 → ℝ := fun _ => 1
     let γ : Fin 3 → ℝ := fun i => if i = 1 then 1 else 0
     let θ : ℝ → Fin 3 → ℝ := fun s i =>
       if i = 0 then s else if i = 1 then Real.pi / 2 + s else Real.pi / 3 + s
     let ω : ℝ → Fin 3 → ℝ := fun s i =>
       if i = 0 then 1 + s else if i = 1 then 1 - (5 / 2 : ℝ) * s else 1 + (1 / 2 : ℝ) * s
     let c : ℝ → Fin 3 → ℝ := fun s i => siteInertialCoherence I pathGraph3 (θ s) (ω s) i
     let J : ℝ → Fin 3 → Fin 3 → ℝ := fun s i j => inertialBondCoherenceFlux pathGraph3 (θ s) (ω s) i j
     (∀ i, HasDerivAt (fun s => θ s i) (ω 0 i) 0) ∧
     (∀ i, HasDerivAt (fun s => I i * ω s i)
       (-γ i * ω 0 i + ∑ j : Fin 3, pathGraph3 i j * Real.sin (θ 0 j - θ 0 i)) 0) ∧
     (∑ j : Fin 3, pathGraph3 0 j * Real.sin (θ 0 j - θ 0 0) = 1) ∧
     (∑ j : Fin 3, pathGraph3 2 j * Real.sin (θ 0 j - θ 0 2) = 1 / 2) ∧
     pathGraph3 0 2 = 0 ∧ J 0 0 2 = 0 ∧ J 0 2 0 = 0 ∧
     completeGraph3 0 2 = 1 ∧
     inertialBondCoherenceFlux completeGraph3 (θ 0) (ω 0) 0 2 = Real.sqrt 3 / 2 ∧
     J 0 0 2 ≠ inertialBondCoherenceFlux completeGraph3 (θ 0) (ω 0) 0 2 ∧
     (∑ j : Fin 3, completeGraph3 0 j * Real.sin (θ 0 j - θ 0 0) = 1 + Real.sqrt 3 / 2) ∧
     J 0 0 1 = 1 ∧ J 0 1 0 = -1 ∧ J 0 1 2 = -(1 / 2 : ℝ) ∧ J 0 2 1 = 1 / 2 ∧
     deriv (fun s => c s 0) 0 = -1 ∧
     deriv (fun s => c s 1) 0 = 5 / 2 ∧
     deriv (fun s => c s 2) 0 = -(1 / 2 : ℝ) ∧
     localCoherenceProduction c J 0 0 = 0 ∧
     localCoherenceProduction c J 0 1 = 1 ∧
     localCoherenceProduction c J 0 2 = 0 ∧
     deriv (globalCoherenceCapital c) 0 = 1) ∧
    -- (iii) All-time n = 2 exponentially damped linear relaxation strict interval-monotonicity witness
    (let I : Fin 2 → ℝ := fun _ => 1
     let γ : Fin 2 → ℝ := fun _ => 3
     let θ : ℝ → Fin 2 → ℝ := fun s i => if i = 0 then Real.exp (-s) else -Real.exp (-s)
     let ω : ℝ → Fin 2 → ℝ := fun s i => if i = 0 then -Real.exp (-s) else Real.exp (-s)
     let c : ℝ → Fin 2 → ℝ := fun s i => siteLinearWaveCoherence I offDiag2 (θ s) (ω s) i
     let J : ℝ → Fin 2 → Fin 2 → ℝ := fun s i j => linearWaveBondCoherenceFlux offDiag2 (θ s) (ω s) i j
     (∀ t : ℝ,
       (∀ i, HasDerivAt (fun s => θ s i) (ω t i) t) ∧
       (∀ i, HasDerivAt (fun s => I i * ω s i)
         (-γ i * ω t i + ∑ j : Fin 2, offDiag2 i j * (θ t j - θ t i)) t) ∧
       (∀ i, localCoherenceProduction c J t i = 3 * Real.exp (-2 * t) ∧
         0 < localCoherenceProduction c J t i) ∧
       globalCoherenceCapital c t = -3 * Real.exp (-2 * t)) ∧
     globalCoherenceCapital c 0 = -3 ∧
     globalCoherenceCapital c 0 < globalCoherenceCapital c 1) := by
  refine ⟨?_, ?_, ?_⟩
  · -- (1d-i) All-time n = 3 zero-COM-momentum lossless linear-wave exchange on pathGraph3
    dsimp only
    let I : Fin 3 → ℝ := fun _ => 1
    let γ : Fin 3 → ℝ := fun _ => 0
    let θ : ℝ → Fin 3 → ℝ := fun s i =>
      if i = 0 then Real.cos s + Real.sin (Real.sqrt 3 * s)
      else if i = 1 then -2 * Real.sin (Real.sqrt 3 * s)
      else -Real.cos s + Real.sin (Real.sqrt 3 * s)
    let ω : ℝ → Fin 3 → ℝ := fun s i =>
      if i = 0 then -Real.sin s + Real.sqrt 3 * Real.cos (Real.sqrt 3 * s)
      else if i = 1 then -2 * Real.sqrt 3 * Real.cos (Real.sqrt 3 * s)
      else Real.sin s + Real.sqrt 3 * Real.cos (Real.sqrt 3 * s)
    let c : ℝ → Fin 3 → ℝ := fun s i => siteLinearWaveCoherence I pathGraph3 (θ s) (ω s) i
    let J : ℝ → Fin 3 → Fin 3 → ℝ := fun s i j => linearWaveBondCoherenceFlux pathGraph3 (θ s) (ω s) i j
    have hsq3 : Real.sqrt 3 * Real.sqrt 3 = 3 := Real.mul_self_sqrt (by norm_num)
    have hsq3' : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
    have hall : ∀ t : ℝ,
        (∑ i : Fin 3, ω t i = 0) ∧
        (∀ i, HasDerivAt (fun s => θ s i) (ω t i) t) ∧
        (∀ i, HasDerivAt (fun s => I i * ω s i)
          (-γ i * ω t i + ∑ j : Fin 3, pathGraph3 i j * (θ t j - θ t i)) t) ∧
        (∀ i, localCoherenceProduction c J t i = 0) ∧
        globalCoherenceCapital c t = -10 := by
      intro t
      have harg : HasDerivAt (fun s : ℝ => Real.sqrt 3 * s) (Real.sqrt 3) t := by
        simpa using (hasDerivAt_id t).const_mul (Real.sqrt 3)
      have hcom : ∑ i : Fin 3, ω t i = 0 := by
        simp only [Fin.sum_univ_three, ω, ↓reduceIte, Fin.reduceEq]
        ring
      have hθ : ∀ i : Fin 3, HasDerivAt (fun s => θ s i) (ω t i) t := by
        intro i
        rcases fin3_cases i with rfl | rfl | rfl
        · change HasDerivAt (fun s => Real.cos s + Real.sin (Real.sqrt 3 * s))
              (-Real.sin t + Real.sqrt 3 * Real.cos (Real.sqrt 3 * t)) t
          convert (Real.hasDerivAt_cos t).fun_add harg.sin using 1; ring
        · change HasDerivAt (fun s => -2 * Real.sin (Real.sqrt 3 * s))
              (-2 * Real.sqrt 3 * Real.cos (Real.sqrt 3 * t)) t
          convert (harg.sin).const_mul (-2 : ℝ) using 1; ring
        · change HasDerivAt (fun s => -Real.cos s + Real.sin (Real.sqrt 3 * s))
              (Real.sin t + Real.sqrt 3 * Real.cos (Real.sqrt 3 * t)) t
          convert (Real.hasDerivAt_cos t).fun_neg.fun_add harg.sin using 1; ring
      have hω : ∀ i : Fin 3,
          HasDerivAt (fun s => I i * ω s i)
            (-γ i * ω t i + ∑ j : Fin 3, pathGraph3 i j * (θ t j - θ t i)) t := by
        intro i
        rcases fin3_cases i with rfl | rfl | rfl
        · have hfn : (fun s => I 0 * ω s 0) =
              fun s => -Real.sin s + Real.sqrt 3 * Real.cos (Real.sqrt 3 * s) := by
            ext s; simp [I, ω]
          have hrhs : -γ 0 * ω t 0 + ∑ j : Fin 3, pathGraph3 0 j * (θ t j - θ t 0) =
              -Real.cos t - (Real.sqrt 3 * Real.sqrt 3) * Real.sin (Real.sqrt 3 * t) := by
            simp only [Fin.sum_univ_three, γ, pathGraph3, θ, ↓reduceIte, Fin.reduceEq,
              or_false, false_and, true_and, hsq3]
            ring
          rw [hfn, hrhs]
          convert (Real.hasDerivAt_sin t).fun_neg.fun_add ((harg.cos).const_mul (Real.sqrt 3)) using 1
          ring
        · have hfn : (fun s => I 1 * ω s 1) =
              fun s => -2 * Real.sqrt 3 * Real.cos (Real.sqrt 3 * s) := by
            ext s; simp [I, ω]
          have hrhs : -γ 1 * ω t 1 + ∑ j : Fin 3, pathGraph3 1 j * (θ t j - θ t 1) =
              2 * (Real.sqrt 3 * Real.sqrt 3) * Real.sin (Real.sqrt 3 * t) := by
            simp only [Fin.sum_univ_three, γ, pathGraph3, θ, ↓reduceIte, Fin.reduceEq,
              or_false, false_or, false_and, true_and, hsq3]
            ring
          rw [hfn, hrhs]
          convert (harg.cos).const_mul (-2 * Real.sqrt 3) using 1
          ring
        · have hfn : (fun s => I 2 * ω s 2) =
              fun s => Real.sin s + Real.sqrt 3 * Real.cos (Real.sqrt 3 * s) := by
            ext s; simp [I, ω]
          have hrhs : -γ 2 * ω t 2 + ∑ j : Fin 3, pathGraph3 2 j * (θ t j - θ t 2) =
              Real.cos t - (Real.sqrt 3 * Real.sqrt 3) * Real.sin (Real.sqrt 3 * t) := by
            simp only [Fin.sum_univ_three, γ, pathGraph3, θ, ↓reduceIte, Fin.reduceEq,
              false_or, false_and, true_and, hsq3]
            ring
          rw [hfn, hrhs]
          convert (Real.hasDerivAt_sin t).fun_add ((harg.cos).const_mul (Real.sqrt 3)) using 1
          ring
      have hloc : ∀ i : Fin 3, localCoherenceProduction c J t i = 0 := by
        intro i
        have hd := siteLinearWaveCoherence_hasDerivAt I γ pathGraph3 θ ω t i hθ (hω i)
        unfold localCoherenceProduction
        rw [hd.deriv]
        dsimp only [γ, J]
        ring
      have hC : globalCoherenceCapital c t = -10 := by
        unfold globalCoherenceCapital
        rw [sum_siteLinearWaveCoherence]
        unfold linearLatticeWaveEnergy
        simp only [Fin.sum_univ_three, I, pathGraph3, θ, ω, ↓reduceIte, Fin.reduceEq,
          or_false, false_or, false_and, true_and]
        have hsc1 := Real.sin_sq_add_cos_sq t
        have hsc3 := Real.sin_sq_add_cos_sq (Real.sqrt 3 * t)
        calc -((1 / 2 : ℝ) *
                (1 * (-Real.sin t + Real.sqrt 3 * Real.cos (Real.sqrt 3 * t)) ^ 2 +
                 1 * (-2 * Real.sqrt 3 * Real.cos (Real.sqrt 3 * t)) ^ 2 +
                 1 * (Real.sin t + Real.sqrt 3 * Real.cos (Real.sqrt 3 * t)) ^ 2) +
              (1 / 4 : ℝ) *
                ((0 * (Real.cos t + Real.sin (Real.sqrt 3 * t) - (Real.cos t + Real.sin (Real.sqrt 3 * t))) ^ 2 +
                  1 * (-2 * Real.sin (Real.sqrt 3 * t) - (Real.cos t + Real.sin (Real.sqrt 3 * t))) ^ 2 +
                  0 * (-Real.cos t + Real.sin (Real.sqrt 3 * t) - (Real.cos t + Real.sin (Real.sqrt 3 * t))) ^ 2) +
                 (1 * (Real.cos t + Real.sin (Real.sqrt 3 * t) - -2 * Real.sin (Real.sqrt 3 * t)) ^ 2 +
                  0 * (-2 * Real.sin (Real.sqrt 3 * t) - -2 * Real.sin (Real.sqrt 3 * t)) ^ 2 +
                  1 * (-Real.cos t + Real.sin (Real.sqrt 3 * t) - -2 * Real.sin (Real.sqrt 3 * t)) ^ 2) +
                 (0 * (Real.cos t + Real.sin (Real.sqrt 3 * t) - (-Real.cos t + Real.sin (Real.sqrt 3 * t))) ^ 2 +
                  1 * (-2 * Real.sin (Real.sqrt 3 * t) - (-Real.cos t + Real.sin (Real.sqrt 3 * t))) ^ 2 +
                  0 * (-Real.cos t + Real.sin (Real.sqrt 3 * t) - (-Real.cos t + Real.sin (Real.sqrt 3 * t))) ^ 2)))
            = -((Real.sin t ^ 2 + Real.cos t ^ 2) +
                3 * Real.sqrt 3 ^ 2 * Real.cos (Real.sqrt 3 * t) ^ 2 +
                9 * Real.sin (Real.sqrt 3 * t) ^ 2) := by ring
          _ = -((Real.sin t ^ 2 + Real.cos t ^ 2) +
                9 * (Real.sin (Real.sqrt 3 * t) ^ 2 + Real.cos (Real.sqrt 3 * t) ^ 2)) := by
                rw [hsq3']; ring
          _ = -10 := by rw [hsc1, hsc3]; ring
      exact ⟨hcom, hθ, hω, hloc, hC⟩
    have hJ00 : J 0 0 0 = 0 := by simp [J, linearWaveBondCoherenceFlux, pathGraph3]
    have hJ11 : J 0 1 1 = 0 := by simp [J, linearWaveBondCoherenceFlux, pathGraph3]
    have hJ22 : J 0 2 2 = 0 := by simp [J, linearWaveBondCoherenceFlux, pathGraph3]
    have hJ02 : J 0 0 2 = 0 := by simp [J, linearWaveBondCoherenceFlux, pathGraph3]
    have hJ20 : J 0 2 0 = 0 := by simp [J, linearWaveBondCoherenceFlux, pathGraph3]
    have hJ01 : J 0 0 1 = Real.sqrt 3 / 2 := by
      simp only [J, linearWaveBondCoherenceFlux, pathGraph3, θ, ω, ↓reduceIte, Fin.reduceEq,
        or_false, false_and, true_and, mul_zero, Real.cos_zero, Real.sin_zero]
      ring
    have hJ10 : J 0 1 0 = -(Real.sqrt 3 / 2) := by
      simp only [J, linearWaveBondCoherenceFlux, pathGraph3, θ, ω, ↓reduceIte, Fin.reduceEq,
        or_false, false_or, false_and, true_and, mul_zero, Real.cos_zero, Real.sin_zero]
      ring
    have hJ12 : J 0 1 2 = Real.sqrt 3 / 2 := by
      simp only [J, linearWaveBondCoherenceFlux, pathGraph3, θ, ω, ↓reduceIte, Fin.reduceEq,
        or_false, false_or, false_and, true_and, mul_zero, Real.cos_zero, Real.sin_zero]
      ring
    have hJ21 : J 0 2 1 = -(Real.sqrt 3 / 2) := by
      simp only [J, linearWaveBondCoherenceFlux, pathGraph3, θ, ω, ↓reduceIte, Fin.reduceEq,
        false_or, false_and, true_and, mul_zero, Real.cos_zero, Real.sin_zero]
      ring
    have hdc0 : deriv (fun s => c s 0) 0 = -(Real.sqrt 3 / 2) := by
      have h0 := (hall 0).2.2.2.1 0
      unfold localCoherenceProduction at h0
      rw [Fin.sum_univ_three, hJ00, hJ01, hJ02] at h0
      linarith
    have hdc1 : deriv (fun s => c s 1) 0 = 0 := by
      have h1 := (hall 0).2.2.2.1 1
      unfold localCoherenceProduction at h1
      rw [Fin.sum_univ_three, hJ10, hJ11, hJ12] at h1
      linarith
    have hdc2 : deriv (fun s => c s 2) 0 = Real.sqrt 3 / 2 := by
      have h2 := (hall 0).2.2.2.1 2
      unfold localCoherenceProduction at h2
      rw [Fin.sum_univ_three, hJ20, hJ21, hJ22] at h2
      linarith
    have hsqrt3_pos : 0 < Real.sqrt 3 / 2 := by positivity
    exact ⟨hall, hJ01, hJ12, hJ02, hdc0, hdc1, hdc2, by linarith, by linarith⟩
  · -- (1d-ii) n = 3 path-graph vs. complete-triangle damped nonlinear t = 0 witness
    dsimp only
    let I : Fin 3 → ℝ := fun _ => 1
    let γ : Fin 3 → ℝ := fun i => if i = 1 then 1 else 0
    let θ : ℝ → Fin 3 → ℝ := fun s i =>
      if i = 0 then s else if i = 1 then Real.pi / 2 + s else Real.pi / 3 + s
    let ω : ℝ → Fin 3 → ℝ := fun s i =>
      if i = 0 then 1 + s else if i = 1 then 1 - (5 / 2 : ℝ) * s else 1 + (1 / 2 : ℝ) * s
    let c : ℝ → Fin 3 → ℝ := fun s i => siteInertialCoherence I pathGraph3 (θ s) (ω s) i
    let J : ℝ → Fin 3 → Fin 3 → ℝ := fun s i j => inertialBondCoherenceFlux pathGraph3 (θ s) (ω s) i j
    have hKsym : ∀ i j : Fin 3, pathGraph3 i j = pathGraph3 j i := by
      intro i j
      rcases fin3_cases i with rfl | rfl | rfl <;> rcases fin3_cases j with rfl | rfl | rfl <;>
        simp [pathGraph3]
    have hθ : ∀ i : Fin 3, HasDerivAt (fun s => θ s i) (ω 0 i) 0 := by
      intro i
      rcases fin3_cases i with rfl | rfl | rfl
      · change HasDerivAt (fun s : ℝ => s) ((1 : ℝ) + 0) 0
        convert hasDerivAt_id (0 : ℝ) using 1; ring
      · change HasDerivAt (fun s : ℝ => Real.pi / 2 + s) ((1 : ℝ) - (5 / 2 : ℝ) * 0) 0
        convert (hasDerivAt_const (0 : ℝ) (Real.pi / 2)).fun_add (hasDerivAt_id 0) using 1; ring
      · change HasDerivAt (fun s : ℝ => Real.pi / 3 + s) ((1 : ℝ) + (1 / 2 : ℝ) * 0) 0
        convert (hasDerivAt_const (0 : ℝ) (Real.pi / 3)).fun_add (hasDerivAt_id 0) using 1; ring
    have htorque0 : ∑ j : Fin 3, pathGraph3 0 j * Real.sin (θ 0 j - θ 0 0) = 1 := by
      simp only [Fin.sum_univ_three, pathGraph3, θ, ↓reduceIte, Fin.reduceEq,
        or_false, false_and, true_and]
      have harg : Real.pi / 2 + 0 - (0 : ℝ) = Real.pi / 2 := by ring
      rw [harg, Real.sin_pi_div_two]
      ring
    have htorque2 : ∑ j : Fin 3, pathGraph3 2 j * Real.sin (θ 0 j - θ 0 2) = 1 / 2 := by
      simp only [Fin.sum_univ_three, pathGraph3, θ, ↓reduceIte, Fin.reduceEq,
        false_or, false_and, true_and]
      have harg : Real.pi / 2 + 0 - (Real.pi / 3 + 0) = Real.pi / 6 := by ring
      rw [harg, Real.sin_pi_div_six]
      ring
    have hω : ∀ i : Fin 3,
        HasDerivAt (fun s => I i * ω s i)
          (-γ i * ω 0 i + ∑ j : Fin 3, pathGraph3 i j * Real.sin (θ 0 j - θ 0 i)) 0 := by
      intro i
      rcases fin3_cases i with rfl | rfl | rfl
      · have hfn : (fun s => I 0 * ω s 0) = fun s => (1 : ℝ) + s := by ext s; simp [I, ω]
        have hrhs : -γ 0 * ω 0 0 + ∑ j : Fin 3, pathGraph3 0 j * Real.sin (θ 0 j - θ 0 0) = 1 := by
          rw [htorque0]; simp [γ]
        rw [hfn, hrhs]
        convert (hasDerivAt_const (0 : ℝ) (1 : ℝ)).fun_add (hasDerivAt_id 0) using 1; ring
      · have hfn : (fun s => I 1 * ω s 1) = fun s => (1 : ℝ) - (5 / 2 : ℝ) * s := by
          ext s; simp [I, ω]
        have hrhs : -γ 1 * ω 0 1 + ∑ j : Fin 3, pathGraph3 1 j * Real.sin (θ 0 j - θ 0 1) = -(5 / 2 : ℝ) := by
          simp only [Fin.sum_univ_three, γ, ω, pathGraph3, θ, ↓reduceIte, Fin.reduceEq,
            or_false, false_or, false_and, true_and, or_true]
          have harg1 : (0 : ℝ) - (Real.pi / 2 + 0) = -(Real.pi / 2) := by ring
          have harg2 : Real.pi / 3 + 0 - (Real.pi / 2 + 0) = -(Real.pi / 6) := by ring
          rw [harg1, harg2, Real.sin_neg, Real.sin_neg, Real.sin_pi_div_two, Real.sin_pi_div_six]
          ring
        rw [hfn, hrhs]
        have hmul : HasDerivAt (fun s : ℝ => (5 / 2 : ℝ) * s) (5 / 2) 0 := by
          simpa using (hasDerivAt_id (0 : ℝ)).const_mul (5 / 2 : ℝ)
        convert (hasDerivAt_const (0 : ℝ) (1 : ℝ)).fun_sub hmul using 1; ring
      · have hfn : (fun s => I 2 * ω s 2) = fun s => (1 : ℝ) + (1 / 2 : ℝ) * s := by
          ext s; simp [I, ω]
        have hrhs : -γ 2 * ω 0 2 + ∑ j : Fin 3, pathGraph3 2 j * Real.sin (θ 0 j - θ 0 2) = 1 / 2 := by
          rw [htorque2]; simp [γ]
        rw [hfn, hrhs]
        have hmul : HasDerivAt (fun s : ℝ => (1 / 2 : ℝ) * s) (1 / 2) 0 := by
          simpa using (hasDerivAt_id (0 : ℝ)).const_mul (1 / 2 : ℝ)
        convert (hasDerivAt_const (0 : ℝ) (1 : ℝ)).fun_add hmul using 1; ring
    have h1b := (thm_micro_1b I γ pathGraph3 hKsym θ ω).1 0 hθ hω
    have hK02 : pathGraph3 0 2 = 0 := by simp [pathGraph3]
    have hJ02 : J 0 0 2 = 0 := by simp [J, inertialBondCoherenceFlux, hK02]
    have hJ20 : J 0 2 0 = 0 := by simp [J, inertialBondCoherenceFlux, pathGraph3]
    have hJ00 : J 0 0 0 = 0 := by simp [J, inertialBondCoherenceFlux, pathGraph3]
    have hJ11 : J 0 1 1 = 0 := by simp [J, inertialBondCoherenceFlux, pathGraph3]
    have hJ22 : J 0 2 2 = 0 := by simp [J, inertialBondCoherenceFlux, pathGraph3]
    have htri02 : completeGraph3 0 2 = 1 := by simp [completeGraph3]
    have hJtri02 : inertialBondCoherenceFlux completeGraph3 (θ 0) (ω 0) 0 2 = Real.sqrt 3 / 2 := by
      dsimp only [inertialBondCoherenceFlux, completeGraph3, θ, ω]
      have harg : Real.pi / 3 + 0 - (0 : ℝ) = Real.pi / 3 := by ring
      simp only [Fin.reduceEq, ↓reduceIte, harg, Real.sin_pi_div_three]
      ring
    have hJne : J 0 0 2 ≠ inertialBondCoherenceFlux completeGraph3 (θ 0) (ω 0) 0 2 := by
      rw [hJ02, hJtri02]
      have hpos : (0 : ℝ) < Real.sqrt 3 / 2 := by positivity
      exact hpos.ne
    have htorque_tri0 : ∑ j : Fin 3, completeGraph3 0 j * Real.sin (θ 0 j - θ 0 0) =
        1 + Real.sqrt 3 / 2 := by
      simp only [Fin.sum_univ_three, completeGraph3, θ, ↓reduceIte, Fin.reduceEq]
      have harg1 : Real.pi / 2 + 0 - (0 : ℝ) = Real.pi / 2 := by ring
      have harg2 : Real.pi / 3 + 0 - (0 : ℝ) = Real.pi / 3 := by ring
      rw [harg1, harg2, Real.sin_pi_div_two, Real.sin_pi_div_three]
      ring
    have hJ01 : J 0 0 1 = 1 := by
      dsimp only [J, inertialBondCoherenceFlux, pathGraph3, θ, ω]
      have harg : Real.pi / 2 + 0 - (0 : ℝ) = Real.pi / 2 := by ring
      simp only [Fin.reduceEq, ↓reduceIte, true_and, true_or, harg, Real.sin_pi_div_two]
      norm_num
    have hJ10 : J 0 1 0 = -1 := by
      rw [show J 0 1 0 = -J 0 0 1 from inertialBondCoherenceFlux_antisym pathGraph3 hKsym (θ 0) (ω 0) 0 1, hJ01]
    have hJ12 : J 0 1 2 = -(1 / 2 : ℝ) := by
      dsimp only [J, inertialBondCoherenceFlux, pathGraph3, θ, ω]
      have harg : Real.pi / 3 + 0 - (Real.pi / 2 + 0) = -(Real.pi / 6) := by ring
      simp only [Fin.reduceEq, ↓reduceIte, true_and, and_false, or_false, false_or,
        harg, Real.sin_neg, Real.sin_pi_div_six]
      norm_num
    have hJ21 : J 0 2 1 = 1 / 2 := by
      rw [show J 0 2 1 = -J 0 1 2 from inertialBondCoherenceFlux_antisym pathGraph3 hKsym (θ 0) (ω 0) 1 2, hJ12]
      norm_num
    have hlp0 : localCoherenceProduction c J 0 0 = 0 := by
      rw [h1b.2.1 0]; simp [γ]
    have hlp1 : localCoherenceProduction c J 0 1 = 1 := by
      rw [h1b.2.1 1]; simp [γ, ω]
    have hlp2 : localCoherenceProduction c J 0 2 = 0 := by
      rw [h1b.2.1 2]; simp [γ]
    have hdc0 : deriv (fun s => c s 0) 0 = -1 := by
      have h := hlp0
      unfold localCoherenceProduction at h
      rw [Fin.sum_univ_three, hJ00, hJ01, hJ02] at h
      linarith
    have hdc1 : deriv (fun s => c s 1) 0 = 5 / 2 := by
      have h := hlp1
      unfold localCoherenceProduction at h
      rw [Fin.sum_univ_three, hJ10, hJ11, hJ12] at h
      linarith
    have hdc2 : deriv (fun s => c s 2) 0 = -(1 / 2 : ℝ) := by
      have h := hlp2
      unfold localCoherenceProduction at h
      rw [Fin.sum_univ_three, hJ20, hJ21, hJ22] at h
      linarith
    have hglob : deriv (globalCoherenceCapital c) 0 = 1 := by
      rw [h1b.2.2.2.2.1]
      simp [γ, ω]
    exact ⟨hθ, hω, htorque0, htorque2, hK02, hJ02, hJ20, htri02, hJtri02, hJne, htorque_tri0,
      hJ01, hJ10, hJ12, hJ21, hdc0, hdc1, hdc2, hlp0, hlp1, hlp2, hglob⟩
  · -- (1d-iii) All-time n = 2 damped linear-wave strict interval-monotonicity witness
    dsimp only
    let I : Fin 2 → ℝ := fun _ => 1
    let γ : Fin 2 → ℝ := fun _ => 3
    let θ : ℝ → Fin 2 → ℝ := fun s i => if i = 0 then Real.exp (-s) else -Real.exp (-s)
    let ω : ℝ → Fin 2 → ℝ := fun s i => if i = 0 then -Real.exp (-s) else Real.exp (-s)
    let c : ℝ → Fin 2 → ℝ := fun s i => siteLinearWaveCoherence I offDiag2 (θ s) (ω s) i
    let J : ℝ → Fin 2 → Fin 2 → ℝ := fun s i j => linearWaveBondCoherenceFlux offDiag2 (θ s) (ω s) i j
    have hall : ∀ t : ℝ,
        (∀ i, HasDerivAt (fun s => θ s i) (ω t i) t) ∧
        (∀ i, HasDerivAt (fun s => I i * ω s i)
          (-γ i * ω t i + ∑ j : Fin 2, offDiag2 i j * (θ t j - θ t i)) t) ∧
        (∀ i, localCoherenceProduction c J t i = 3 * Real.exp (-2 * t) ∧
          0 < localCoherenceProduction c J t i) ∧
        globalCoherenceCapital c t = -3 * Real.exp (-2 * t) := by
      intro t
      have hexp : HasDerivAt (fun s : ℝ => Real.exp (-s)) (-Real.exp (-t)) t := by
        convert (hasDerivAt_neg t).exp using 1; ring
      have hθ : ∀ i : Fin 2, HasDerivAt (fun s => θ s i) (ω t i) t := by
        intro i
        rcases fin2_cases i with rfl | rfl
        · have hfn : (fun s => θ s 0) = fun s => Real.exp (-s) := by ext s; simp [θ]
          have hv : ω t 0 = -Real.exp (-t) := by simp [ω]
          rw [hfn, hv]; exact hexp
        · have hfn : (fun s => θ s 1) = fun s => -Real.exp (-s) := by ext s; simp [θ]
          have hv : ω t 1 = Real.exp (-t) := by simp [ω]
          rw [hfn, hv]; convert hexp.fun_neg using 1; ring
      have hω : ∀ i : Fin 2,
          HasDerivAt (fun s => I i * ω s i)
            (-γ i * ω t i + ∑ j : Fin 2, offDiag2 i j * (θ t j - θ t i)) t := by
        intro i
        rcases fin2_cases i with rfl | rfl
        · have hfn : (fun s => I 0 * ω s 0) = fun s => -Real.exp (-s) := by ext s; simp [I, ω]
          have hrhs : -γ 0 * ω t 0 + ∑ j : Fin 2, offDiag2 0 j * (θ t j - θ t 0) = Real.exp (-t) := by
            simp only [Fin.sum_univ_two, γ, ω, offDiag2, θ, ↓reduceIte, Fin.reduceEq]
            ring
          rw [hfn, hrhs]
          convert hexp.fun_neg using 1; ring
        · have hfn : (fun s => I 1 * ω s 1) = fun s => Real.exp (-s) := by ext s; simp [I, ω]
          have hrhs : -γ 1 * ω t 1 + ∑ j : Fin 2, offDiag2 1 j * (θ t j - θ t 1) = -Real.exp (-t) := by
            simp only [Fin.sum_univ_two, γ, ω, offDiag2, θ, ↓reduceIte, Fin.reduceEq]
            ring
          rw [hfn, hrhs]
          exact hexp
      have hexp_sq : Real.exp (-t) ^ 2 = Real.exp (-2 * t) := by
        rw [sq, ← Real.exp_add]
        congr 1; ring
      have hloc : ∀ i : Fin 2, localCoherenceProduction c J t i = 3 * Real.exp (-2 * t) ∧
          0 < localCoherenceProduction c J t i := by
        intro i
        have hd := siteLinearWaveCoherence_hasDerivAt I γ offDiag2 θ ω t i hθ (hω i)
        have heq : localCoherenceProduction c J t i = 3 * Real.exp (-2 * t) := by
          unfold localCoherenceProduction
          rw [hd.deriv]
          rcases fin2_cases i with rfl | rfl
          · simp only [γ, ω, J, ↓reduceIte]
            rw [show (-Real.exp (-t)) ^ 2 = Real.exp (-2 * t) by rw [neg_sq, hexp_sq]]
            ring
          · simp only [γ, ω, J, Fin.reduceEq, ↓reduceIte]
            rw [hexp_sq]
            ring
        exact ⟨heq, by rw [heq]; positivity⟩
      have hC : globalCoherenceCapital c t = -3 * Real.exp (-2 * t) := by
        unfold globalCoherenceCapital
        rw [sum_siteLinearWaveCoherence]
        unfold linearLatticeWaveEnergy
        simp only [Fin.sum_univ_two, I, offDiag2, θ, ω, ↓reduceIte, Fin.reduceEq]
        calc -((1 / 2 : ℝ) * (1 * (-Real.exp (-t)) ^ 2 + 1 * Real.exp (-t) ^ 2) +
              (1 / 4 : ℝ) * ((0 * (Real.exp (-t) - Real.exp (-t)) ^ 2 +
                  1 * (-Real.exp (-t) - Real.exp (-t)) ^ 2) +
                (1 * (Real.exp (-t) - -Real.exp (-t)) ^ 2 +
                  0 * (-Real.exp (-t) - -Real.exp (-t)) ^ 2)))
            = -3 * Real.exp (-t) ^ 2 := by ring
          _ = -3 * Real.exp (-2 * t) := by rw [hexp_sq]
      exact ⟨hθ, hω, hloc, hC⟩
    have hC0 : globalCoherenceCapital c 0 = -3 := by
      rw [(hall 0).2.2.2]; norm_num
    have hC01 : globalCoherenceCapital c 0 < globalCoherenceCapital c 1 := by
      rw [(hall 0).2.2.2, (hall 1).2.2.2]
      have hlt : Real.exp (-2 * (1 : ℝ)) < Real.exp (-2 * (0 : ℝ)) :=
        Real.exp_lt_exp.mpr (by norm_num)
      linarith
    exact ⟨hall, hC0, hC01⟩

/-- **THEOREM (`.unrooted`):**
Microscopic Local Negative-Energy Continuity (`∂_t c_i + ∑_j J_{ij} = +γ_i ω_i²`, Rayleigh
dissipation production for `0 ≤ γ_i`), Edge-Supported Antisymmetric Bond Flux
(`K_{ij} = 0 → J_{ij} = 0`) & Galilean Co-Rotation Shift Law, Global Energy-Balance Telescoping
& Interval Monotonicity (under `∀ i, 0 ≤ γ i`), Linear-Wave Counterpart, and Zero-COM-Momentum
Wave Exchange / Path-vs-Triangle Edge Support / All-Time Damped Relaxation Witnesses. -/
theorem microscopic_inertial_coherence_continuity_and_local_bond_flux :
    -- (1a) Global sum identities, Spine NNReal overdamped check, antisymmetry, edge support, & co-rotation shift
    ((∀ {n : ℕ} (I : Fin n → ℝ) (K : Fin n → Fin n → ℝ) (θ ω : Fin n → ℝ),
        ∑ i : Fin n, siteInertialEnergy I K θ ω i = inertialKuramotoEnergy I K θ ω ∧
        ∑ i : Fin n, siteInertialCoherence I K θ ω i = -inertialKuramotoEnergy I K θ ω ∧
        ∑ i : Fin n, siteInertialCoherence (fun _ => 0) K θ ω i =
          -(1 / 2 : ℝ) * kuramotoEnergy K (phaseToEuc θ)) ∧
     (∀ {n : ℕ} (K : Coupling (Fin n)) (θ ω : Fin n → ℝ),
        ∑ i : Fin n, siteInertialCoherence (fun _ => 0) (Kr K) θ ω i =
          -(1 / 2 : ℝ) * Spine.energy K (Spine.unitState θ)) ∧
     (∀ {n : ℕ} (K : Fin n → Fin n → ℝ) (θ ω : Fin n → ℝ) (i j : Fin n),
        ((∀ a b, K a b = K b a) →
          inertialBondCoherenceFlux K θ ω j i = -inertialBondCoherenceFlux K θ ω i j) ∧
        (K i j = 0 → inertialBondCoherenceFlux K θ ω i j = 0) ∧
        inertialBondCoherenceFlux K θ ω i i = 0 ∧
        (∀ Ω : ℝ,
          inertialBondCoherenceFlux K θ (fun a => ω a + Ω) i j =
            inertialBondCoherenceFlux K θ ω i j + Ω * K i j * Real.sin (θ j - θ i)))) ∧
    -- (1b) Microscopic nonlinear negative-energy continuity (Rayleigh production γ_i ω_i²; global balance & slice monotonicity under ∀ i, 0 ≤ γ i)
    (∀ {n : ℕ} (I γ : Fin n → ℝ) (K : Fin n → Fin n → ℝ),
      (∀ i j, K i j = K j i) →
      ∀ (θ ω : ℝ → Fin n → ℝ),
        let c : ℝ → Fin n → ℝ := fun s i => siteInertialCoherence I K (θ s) (ω s) i
        let J : ℝ → Fin n → Fin n → ℝ := fun s i j => inertialBondCoherenceFlux K (θ s) (ω s) i j
        (∀ t : ℝ,
          (∀ i, HasDerivAt (fun s => θ s i) (ω t i) t) →
          (∀ i, HasDerivAt (fun s => I i * ω s i)
            (-γ i * ω t i + ∑ j : Fin n, K i j * Real.sin (θ t j - θ t i)) t) →
          (∀ i, HasDerivAt (fun s => c s i) (γ i * (ω t i) ^ 2 - ∑ j : Fin n, J t i j) t) ∧
          (∀ i, localCoherenceProduction c J t i = γ i * (ω t i) ^ 2) ∧
          (∀ i, 0 ≤ γ i → 0 ≤ localCoherenceProduction c J t i) ∧
          (∀ i, γ i = 0 → localCoherenceProduction c J t i = 0) ∧
          deriv (globalCoherenceCapital c) t = ∑ i : Fin n, γ i * (ω t i) ^ 2 ∧
          ((∀ i, 0 ≤ γ i) →
            0 ≤ deriv (globalCoherenceCapital c) t ∧
            ((∃ i, 0 < γ i ∧ ω t i ≠ 0) ↔ 0 < deriv (globalCoherenceCapital c) t))) ∧
        (∀ t₁ t₂ : ℝ, t₁ ≤ t₂ →
          (∀ i, 0 ≤ γ i) →
          (∀ s ∈ Set.Icc t₁ t₂, ∀ i, HasDerivAt (fun r => θ r i) (ω s i) s) →
          (∀ s ∈ Set.Icc t₁ t₂, ∀ i, HasDerivAt (fun r => I i * ω r i)
            (-γ i * ω s i + ∑ j : Fin n, K i j * Real.sin (θ s j - θ s i)) s) →
          globalCoherenceCapital c t₁ ≤ globalCoherenceCapital c t₂)) ∧
    -- (1c) Microscopic linear-wave negative-energy continuity, antisymmetry, edge support, & co-rotation shift
    ((∀ {n : ℕ} (I : Fin n → ℝ) (K : Fin n → Fin n → ℝ) (θ ω : Fin n → ℝ),
        ∑ i : Fin n, siteLinearWaveCoherence I K θ ω i = -linearLatticeWaveEnergy I K θ ω) ∧
     (∀ {n : ℕ} (K : Fin n → Fin n → ℝ) (θ ω : Fin n → ℝ) (i j : Fin n),
        ((∀ a b, K a b = K b a) →
          linearWaveBondCoherenceFlux K θ ω j i = -linearWaveBondCoherenceFlux K θ ω i j) ∧
        (K i j = 0 → linearWaveBondCoherenceFlux K θ ω i j = 0) ∧
        linearWaveBondCoherenceFlux K θ ω i i = 0 ∧
        (∀ Ω : ℝ,
          linearWaveBondCoherenceFlux K θ (fun a => ω a + Ω) i j =
            linearWaveBondCoherenceFlux K θ ω i j + Ω * K i j * (θ j - θ i))) ∧
     (∀ {n : ℕ} (I γ : Fin n → ℝ) (K : Fin n → Fin n → ℝ),
        (∀ i j, K i j = K j i) →
        ∀ (θ ω : ℝ → Fin n → ℝ) (t : ℝ),
          (∀ i, HasDerivAt (fun s => θ s i) (ω t i) t) →
          (∀ i, HasDerivAt (fun s => I i * ω s i)
            (-γ i * ω t i + ∑ j : Fin n, K i j * (θ t j - θ t i)) t) →
          let c : ℝ → Fin n → ℝ := fun s i => siteLinearWaveCoherence I K (θ s) (ω s) i
          let J : ℝ → Fin n → Fin n → ℝ := fun s i j => linearWaveBondCoherenceFlux K (θ s) (ω s) i j
          (∀ i, HasDerivAt (fun s => c s i) (γ i * (ω t i) ^ 2 - ∑ j : Fin n, J t i j) t) ∧
          (∀ i, localCoherenceProduction c J t i = γ i * (ω t i) ^ 2) ∧
          deriv (globalCoherenceCapital c) t = ∑ i : Fin n, γ i * (ω t i) ^ 2)) ∧
    -- (1d) Concrete witnesses: (i) zero-COM-momentum 3-site wave exchange, (ii) path-vs-triangle nonlinear edge support, (iii) all-time damped relaxation
    ((let I : Fin 3 → ℝ := fun _ => 1
      let γ : Fin 3 → ℝ := fun _ => 0
      let θ : ℝ → Fin 3 → ℝ := fun s i =>
        if i = 0 then Real.cos s + Real.sin (Real.sqrt 3 * s)
        else if i = 1 then -2 * Real.sin (Real.sqrt 3 * s)
        else -Real.cos s + Real.sin (Real.sqrt 3 * s)
      let ω : ℝ → Fin 3 → ℝ := fun s i =>
        if i = 0 then -Real.sin s + Real.sqrt 3 * Real.cos (Real.sqrt 3 * s)
        else if i = 1 then -2 * Real.sqrt 3 * Real.cos (Real.sqrt 3 * s)
        else Real.sin s + Real.sqrt 3 * Real.cos (Real.sqrt 3 * s)
      let c : ℝ → Fin 3 → ℝ := fun s i => siteLinearWaveCoherence I pathGraph3 (θ s) (ω s) i
      let J : ℝ → Fin 3 → Fin 3 → ℝ := fun s i j => linearWaveBondCoherenceFlux pathGraph3 (θ s) (ω s) i j
      (∀ t : ℝ,
        (∑ i : Fin 3, ω t i = 0) ∧
        (∀ i, HasDerivAt (fun s => θ s i) (ω t i) t) ∧
        (∀ i, HasDerivAt (fun s => I i * ω s i)
          (-γ i * ω t i + ∑ j : Fin 3, pathGraph3 i j * (θ t j - θ t i)) t) ∧
        (∀ i, localCoherenceProduction c J t i = 0) ∧
        globalCoherenceCapital c t = -10) ∧
      J 0 0 1 = Real.sqrt 3 / 2 ∧ J 0 1 2 = Real.sqrt 3 / 2 ∧ J 0 0 2 = 0 ∧
      deriv (fun s => c s 0) 0 = -(Real.sqrt 3 / 2) ∧
      deriv (fun s => c s 1) 0 = 0 ∧
      deriv (fun s => c s 2) 0 = Real.sqrt 3 / 2 ∧
      deriv (fun s => c s 0) 0 < 0 ∧
      0 < deriv (fun s => c s 2) 0) ∧
     (let I : Fin 3 → ℝ := fun _ => 1
      let γ : Fin 3 → ℝ := fun i => if i = 1 then 1 else 0
      let θ : ℝ → Fin 3 → ℝ := fun s i =>
        if i = 0 then s else if i = 1 then Real.pi / 2 + s else Real.pi / 3 + s
      let ω : ℝ → Fin 3 → ℝ := fun s i =>
        if i = 0 then 1 + s else if i = 1 then 1 - (5 / 2 : ℝ) * s else 1 + (1 / 2 : ℝ) * s
      let c : ℝ → Fin 3 → ℝ := fun s i => siteInertialCoherence I pathGraph3 (θ s) (ω s) i
      let J : ℝ → Fin 3 → Fin 3 → ℝ := fun s i j => inertialBondCoherenceFlux pathGraph3 (θ s) (ω s) i j
      (∀ i, HasDerivAt (fun s => θ s i) (ω 0 i) 0) ∧
      (∀ i, HasDerivAt (fun s => I i * ω s i)
        (-γ i * ω 0 i + ∑ j : Fin 3, pathGraph3 i j * Real.sin (θ 0 j - θ 0 i)) 0) ∧
      (∑ j : Fin 3, pathGraph3 0 j * Real.sin (θ 0 j - θ 0 0) = 1) ∧
      (∑ j : Fin 3, pathGraph3 2 j * Real.sin (θ 0 j - θ 0 2) = 1 / 2) ∧
      pathGraph3 0 2 = 0 ∧ J 0 0 2 = 0 ∧ J 0 2 0 = 0 ∧
      completeGraph3 0 2 = 1 ∧
      inertialBondCoherenceFlux completeGraph3 (θ 0) (ω 0) 0 2 = Real.sqrt 3 / 2 ∧
      J 0 0 2 ≠ inertialBondCoherenceFlux completeGraph3 (θ 0) (ω 0) 0 2 ∧
      (∑ j : Fin 3, completeGraph3 0 j * Real.sin (θ 0 j - θ 0 0) = 1 + Real.sqrt 3 / 2) ∧
      J 0 0 1 = 1 ∧ J 0 1 0 = -1 ∧ J 0 1 2 = -(1 / 2 : ℝ) ∧ J 0 2 1 = 1 / 2 ∧
      deriv (fun s => c s 0) 0 = -1 ∧
      deriv (fun s => c s 1) 0 = 5 / 2 ∧
      deriv (fun s => c s 2) 0 = -(1 / 2 : ℝ) ∧
      localCoherenceProduction c J 0 0 = 0 ∧
      localCoherenceProduction c J 0 1 = 1 ∧
      localCoherenceProduction c J 0 2 = 0 ∧
      deriv (globalCoherenceCapital c) 0 = 1) ∧
     (let I : Fin 2 → ℝ := fun _ => 1
      let γ : Fin 2 → ℝ := fun _ => 3
      let θ : ℝ → Fin 2 → ℝ := fun s i => if i = 0 then Real.exp (-s) else -Real.exp (-s)
      let ω : ℝ → Fin 2 → ℝ := fun s i => if i = 0 then -Real.exp (-s) else Real.exp (-s)
      let c : ℝ → Fin 2 → ℝ := fun s i => siteLinearWaveCoherence I offDiag2 (θ s) (ω s) i
      let J : ℝ → Fin 2 → Fin 2 → ℝ := fun s i j => linearWaveBondCoherenceFlux offDiag2 (θ s) (ω s) i j
      (∀ t : ℝ,
        (∀ i, HasDerivAt (fun s => θ s i) (ω t i) t) ∧
        (∀ i, HasDerivAt (fun s => I i * ω s i)
          (-γ i * ω t i + ∑ j : Fin 2, offDiag2 i j * (θ t j - θ t i)) t) ∧
        (∀ i, localCoherenceProduction c J t i = 3 * Real.exp (-2 * t) ∧
          0 < localCoherenceProduction c J t i) ∧
        globalCoherenceCapital c t = -3 * Real.exp (-2 * t)) ∧
      globalCoherenceCapital c 0 = -3 ∧
      globalCoherenceCapital c 0 < globalCoherenceCapital c 1)) := by
  refine ⟨⟨?_, ?_, ?_⟩, thm_micro_1b, ⟨?_, ?_, ?_⟩, thm_micro_1d⟩
  · intro n I K θ ω
    exact ⟨sum_siteInertialEnergy I K θ ω, sum_siteInertialCoherence I K θ ω,
      sum_siteInertialCoherence_overdamped K θ ω⟩
  · intro n K θ ω
    exact sum_siteInertialCoherence_overdamped_spine K θ ω
  · intro n K θ ω i j
    refine ⟨fun hK => inertialBondCoherenceFlux_antisym K hK θ ω i j,
      fun h0 => by simp [inertialBondCoherenceFlux, h0],
      by simp [inertialBondCoherenceFlux],
      fun Ω => inertialBondCoherenceFlux_corotation_shift K θ ω Ω i j⟩
  · intro n I K θ ω
    exact sum_siteLinearWaveCoherence I K θ ω
  · intro n K θ ω i j
    refine ⟨fun hK => linearWaveBondCoherenceFlux_antisym K hK θ ω i j,
      fun h0 => by simp [linearWaveBondCoherenceFlux, h0],
      by simp [linearWaveBondCoherenceFlux],
      fun Ω => linearWaveBondCoherenceFlux_corotation_shift K θ ω Ω i j⟩
  · intro n I γ K hK θ ω t hθ hω
    dsimp only
    let c : ℝ → Fin n → ℝ := fun s i => siteLinearWaveCoherence I K (θ s) (ω s) i
    let J : ℝ → Fin n → Fin n → ℝ := fun s i j => linearWaveBondCoherenceFlux K (θ s) (ω s) i j
    have hJ_anti : ∀ s i j, J s i j = -J s j i := fun s i j =>
      linearWaveBondCoherenceFlux_antisym K hK (θ s) (ω s) j i
    have hc_deriv : ∀ i : Fin n,
        HasDerivAt (fun s => c s i) (γ i * (ω t i) ^ 2 - ∑ j : Fin n, J t i j) t :=
      fun i => siteLinearWaveCoherence_hasDerivAt I γ K θ ω t i hθ (hω i)
    have hloc : ∀ i : Fin n, localCoherenceProduction c J t i = γ i * (ω t i) ^ 2 := by
      intro i
      unfold localCoherenceProduction
      rw [(hc_deriv i).deriv]
      ring
    have h4a := (local_causal_coherence_continuity_and_global_intelligence_flux.{0}.1 c J hJ_anti).1
      t (fun i => (hc_deriv i).differentiableAt)
    have hglob : deriv (globalCoherenceCapital c) t = ∑ i : Fin n, γ i * (ω t i) ^ 2 := by
      rw [h4a.2.1]
      exact Finset.sum_congr rfl fun i _ => hloc i
    exact ⟨hc_deriv, hloc, hglob⟩

/-! ## Registered Rung-0 NodeMeta Entry -/

section RegisteredNodes

def node_microscopic_inertial_coherence_continuity_and_local_bond_flux : NodeMeta :=
  { decl := ``microscopic_inertial_coherence_continuity_and_local_bond_flux,
    rung := 0, kind := .proven, root := .unrooted,
    imports := [
      "MODEL: siteInertialCoherence c_i = -e_i is the negative local mechanical energy surrogate (half-and-half bond split), not Foundation.Rung0.capital I ρ; J_ij = (1/2) K_ij (ω_i + ω_j) sin(θ_j - θ_i) is a verified symmetric-velocity current unique only up to edge-supported divergence-free cyclic circulations and dependent on co-rotation frame Ω (algebraic shift law, not a dynamical symmetry for γ ≠ 0)",
      "SCOPE: local production γ_i ω_i² is Rayleigh viscous dissipation (nonnegative from assumed 0 ≤ γ_i, identically 0 in the conservative γ = 0 wave/Lorentz regime); edge support K_ij = 0 → J_ij = 0 is algebraic, not a Lieb-Robinson signal-speed bound; honestly classified .unrooted (static I ≡ 0 NNReal Spine.energy check in (1a) via Spine.energy_unit_eq_kuramoto does not root c_i, J_ij, or the second-order LT-35 dynamics)"
    ],
    title := "MICROSCOPIC NEGATIVE-ENERGY CONTINUITY & EDGE-SUPPORTED BOND FLUX FOR INERTIAL KURAMOTO DYNAMICS: defines negative local energy surrogate siteInertialCoherence (summing to -inertialKuramotoEnergy, and to -(1/2) Spine.energy at I ≡ 0 on NNReal Kr K) and antisymmetric edge-supported flux J_ij = (1/2) K_ij (ω_i + ω_j) sin(θ_j - θ_i) with explicit Galilean co-rotation shift law; along any differentiable inertial ODE curve (symmetric K), proves localCoherenceProduction c J t i = γ_i ω_i² (Rayleigh dissipation: ≥ 0 for 0 ≤ γ_i, = 0 for γ_i = 0) and feeds Module 28 continuity to recover global balance ∑ γ_i ω_i² and interval monotonicity; proves linear-wave counterpart plus all-time n = 3 zero-COM-momentum (∑ ω_i ≡ 0) wave exchange on pathGraph3, n = 3 path-vs-triangle nonlinear edge-support contrast, and all-time exponentially damped (λ = -1) linear relaxation witnesses",
    paper := "Foundation/Rung0_Substrate/MicroscopicInertialContinuity.lean (Module 29A)" }

end RegisteredNodes

end

end Foundation.Rung0.MicroscopicInertialContinuity
