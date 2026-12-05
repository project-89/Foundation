/-
Rung 2 (matter / 3D) — INDEPENDENT-LINK `SU(2)` LATTICE YANG–MILLS WILSON ACTION & CONTINUOUS-TIME
NON-ABELIAN GAUSS'S LAW, OSTERWALDER–SCHRADER REFLECTION POSITIVITY & PETER–WEYL `ℂ² ⊗ ℂ²`
ENTANGLEMENT BRIDGE TO MODULE 36, FINITE-DIMENSIONAL BUSCH–GLEASON BORN-RULE UNIQUENESS, AND
KÄHLER COMPLEXIFICATION BOUNDARY (Module 40 — Gap 2).

Directly extends:
- `Foundation.Rung0_Substrate.SpineSU2` (independent-link `SU(2)` gauge sector, closing the curved
  non-Abelian connection gap noted in `SpineSU2.lean` and resolving the `LT-36` pure-gauge flatness
  obstruction proved in Module 35);
- `Foundation.Upstream.QuaternionSU2` (`Quaternion.toMatrixℂ`, `unitaryMulEquivSpecialUnitaryGroup`);
- `Foundation.Rung2_Matter_3D.BellChshTsirelsonAndSpinDoubleCover` (Module 36: `bellSinglet`,
  `pauliVec`, `kron2`, `chshOp`, `bellSinglet_chsh_optimal_witness`, `chsh_pointwise_bound`).

WHAT IS PROVEN (3 registered Rung-2 headline theorems with `NodeMeta`; `0 sorry`, standard Lean
axioms `[propext, Classical.choice, Quot.sound]` only; all `root := .mathematics`):

1. **Independent-Link `SU(2)` Lattice Yang–Mills Wilson Action, Local Gauge Invariance, 6-Bond
   Cyclic Plaquette Curvature Witness, & Exact Continuous-Time Gauss's Law (`su2_gauge_engine.py`)
   (`lattice_yang_mills_wilson_action_and_gauss_law`, `rung := 2, root := .mathematics`):**
   - **(1a) Independent-Link `SU(2)` Wilson Loops, Gauge-Invariant Yang–Mills + Matter Energy, & `SpineSU2` Bridge:**
     On ANY finite oriented graph `(V, E, src, dst)` with independent link variables `R : E → SU2`,
     site frames `U : V → SU2`, and arbitrary finite oriented closed loops (`IsValidPath`):
     1. Exact local `SU(2)^V` gauge covariance of path holonomies
        `wilsonPath (gaugeTransformLink src dst g R) p = g v₀ * wilsonPath R p * (g v₁)⁻¹`,
        hence exact local gauge invariance of `wilsonYMAction` and `covariantMatterEnergy` under
        `U_i ↦ g_i U_i, R_e ↦ g_{src e} R_e g_{dst e}⁻¹`;
     2. Exact formal bridge to `Foundation.Rung0.SpineSU2.su2Energy`: on the complete directed graph
        with flat links `R ≡ 1`, `covariantMatterEnergy` reproduces `SpineSU2.su2Energy` identically;
     3. Exact Wilson plaquette energy bounds `0 ≤ 2 - Re Tr(W) ≤ 4` and exact zero-curvature
        characterization `wilsonPlaquetteEnergy W = 0 ↔ W = 1` (hence `0 ≤ wilsonYMAction` for `β_g ≥ 0`);
     4. Pure-gauge flatness (`R_e = g_{src e} g_{dst e}⁻¹ ⇒ wilsonPath = 1 ∧ wilsonYMAction = 0` on
        closed loops) contrasted with an explicit 6-bond cyclic plaquette (chair-hexagon topology)
        non-Abelian curvature witness (`W_h = -I₂ ≠ 1`, `wilsonPlaquetteEnergy W_h = 4 > 0`).
   - **(1b) Exact Continuous-Time Euler–Poincaré Conservation, Gauge Covariance, & Non-Vacuity Witness:**
     For the EXACT undamped, fixed-coupling (`γ_U = γ_R = 0`, `η_K = 0`, `dynamic_gauge = true`)
     unit-quaternion Euler–Poincaré Hamiltonian limit of `su2_gauge_engine.py` on any finite graph
     `(V, E, src, dst)` with arbitrary finite family of oriented closed plaquettes
     (`H = (1/2) I_U ∑|Ω_i|² + (1/2) I_R ∑|E_e|² - 4 ∑ K_e (U_{src e}^* R_e U_{dst e}).re - 4 β_g ∑ (W_p).re`,
     `U'_i = (1/2) U_i Ω_i`, `R'_e = (1/2) R_e E_e`):
     1. Exact potential-scaling bridge to Part 1a (`2 * covariantMatterEnergy + 2 * wilsonYMAction - 4 β_g |P|`)
        and exact local `SU(2)^V` adjoint gauge covariance of `nonAbelianGaussGen` + gauge invariance of `H`;
     2. Exact conservation of unit norms `HasDerivAt (fun u => Quaternion.normSq (U u i)) 0 t` and
        `HasDerivAt (fun u => Quaternion.normSq (R u e)) 0 t`;
     3. Exact total Hamiltonian conservation `HasDerivAt (fun u => su2GaugeEngineHamiltonian ...) 0 t`;
     4. **Exact Non-Abelian Discrete Gauss's Law Conservation (`D_μ E^μ = ρ_color`):**
        At EVERY site `i : V`, `HasDerivAt (fun u => nonAbelianGaussGen ... i) 0 t` identically,
        witnessed by an explicit nontrivial precessing global analytic solution (`K = β_g = I_U = I_R = 1`,
        nonzero `Ω`, `E_f`, `H = -21/2`, `G_0 = -2k ≠ 0`, `G_1 = 3k ≠ 0`).

2. **Two-Site Osterwalder–Schrader Reflection Positivity, Isometric Peter–Weyl `ℂ² ⊗ ℂ²` Singlet
   Bridge to Module 36, Partial Trace, & Product-State CHSH Ceiling (`|S| ≤ 2`)
   (`os_reflection_positivity_tensor_bridge_and_entanglement`, `rung := 2, root := .mathematics`):**
   - **(2a) Osterwalder–Schrader (OS) Reflection Positivity & Two-Site Kronecker Tensor Factorization:**
     For any finite configuration space `Ω` and mode-expanded kernel `Z(x, y) = ∑_α λ_α f̄_α(x) f_α(y)`
     (`λ_α ≥ 0`), proves exact Hermitian symmetry and reflection positivity
     `(osForm Z F F).im = 0 ∧ 0 ≤ (osForm Z F F).re`, plus exact two-site Kronecker tensor-product
     factorization `osForm (Z₁ ⊗ₖ Z₂) (F₁ ⊗ F₂) (G₁ ⊗ G₂) = osForm Z₁ F₁ G₁ * osForm Z₂ F₂ G₂` and
     `(Z₁ ⊗ₖ Z₂).PosSemidef`.
   - **(2b) Explicit Two-Site Isometric Peter–Weyl Spin-½ Bridge (`Q₈ ⊂ SU(2)` 1-Design → `bellSinglet`):**
     On the 8-element quaternion subgroup `Q₈ = {±1, ±i, ±j, ±k} ⊂ unitary ℍ ≅ SU(2)`, proves:
     1. Exact Schur/Peter–Weyl orthogonality `(1/8) ∑_{g : Fin 8} star (U_{ab}(g)) * U_{cd}(g) = (1/2) δ_{ac} δ_{bd}`;
     2. Exact global left-`SU(2)` invariance of `bondSingletSU2 U₁ U₂ = √2 (U_{00}(U₁) U_{10}(U₂) - U_{10}(U₁) U_{00}(U₂))`
        and exact local `SU(2) × SU(2)` gauge invariance of the link-dressed singlet `covariantBondSingletSU2 R₁₂ U₁ U₂ = bondSingletSU2 U₁ (R₁₂ U₂)`;
     3. Exact OS-inner-product isometry `osForm (q8SpinHalfOSKernel ⊗ₖ q8SpinHalfOSKernel) Ψ₁ Ψ₂ = ⟨peterWeylProj2 Ψ₁, peterWeylProj2 Ψ₂⟩_{ℂ⁴}`,
        unit probability `L²(Q₈ × Q₈)` norm `‖bondSingletFn‖² = 1`, and `peterWeylProj2 bondSingletFn = bellSinglet`,
        directly inheriting Module 36's exact `2√2` CHSH value with `2 < 2√2`.
   - **(2c) Bipartite Partial Trace, Product-State CHSH Ceiling (`|S| ≤ 2`), & Strict Non-Separability:**
     For every normalized two-qubit state `ψ : Fin 2 × Fin 2 → ℂ`:
     1. `partialTraceB ψ` is `PosSemidef` with unit trace `= 1`;
     2. Every normalized product state `prodState α β` has pure reduced state `(ρ_A * ρ_A).trace = 1`
        AND obeys the classical CHSH ceiling `|(⟨α ⊗ β, chshOp (σ·a₀ ⊗ 1) ... (α ⊗ β)⟩).re| ≤ 2`
        for ALL unit Bloch vectors `a₀, a₁, b₀, b₁ ∈ S²`;
     3. Module 36's `bellSinglet` has maximally mixed reduced state `partialTraceB bellSinglet = (1/2) • 1`
        (`((ρ_A * ρ_A).trace).re = 1/2 < 1`), certifying strict non-separability `∀ α β, bellSinglet ≠ prodState α β`.

3. **Finite-Dimensional Busch–Gleason Born-Rule Uniqueness (All `d ≥ 1`, Including `d = 2` Qubits)
   & Exact Kähler Complexification Dimension Boundary
   (`busch_gleason_born_rule_and_kaehler_boundary`, `rung := 2, root := .mathematics`):**
   - **(3a) Finite-Dimensional Busch–Gleason Born-Rule Uniqueness (Busch 2003):**
     For EVERY finite dimension `d : ℕ` (non-vacuous for all `d ≥ 1`, including `d = 2` qubits; vacuously
     true at `d = 0` where `0 = 1`) and EVERY normalized (`μ 1 = 1`), nonnegative, finitely additive
     generalized probability measure `μ : Matrix (Fin d) (Fin d) ℂ → ℝ` on POVM effects
     `IsEffect E ↔ E.PosSemidef ∧ (1 - E).PosSemidef`:
     1. There exists a **UNIQUE** density matrix `ρ : Matrix (Fin d) (Fin d) ℂ` (`ρ.PosSemidef`,
        `ρ.trace = 1`) reproducing `μ` via the exact Born rule `∀ E, IsEffect E → μ E = (ρ * E).trace.re`;
     2. Converse & universal `d ≥ 1` non-vacuity: every density matrix `ρ` defines a valid effect
        probability measure `bornProb ρ E := (ρ * E).trace.re`, witnessed for every `d ≥ 1` by the
        maximally mixed state `(1/d) • 1` and on `d = 2` by both `|0⟩⟨0|` and `(1/2) • 1`.
   - **(3b) Exact Kähler Complexification (`ℝ^{2n} ≅ ℂ^n`) & Multi-Particle Dimension Boundary:**
     For any real symmetric operator `H_op : Matrix (Fin n) (Fin n) ℝ` (`H_opᵀ = H_op`) and Kähler
     complexification `ψ(t) = (q(t) + i p(t)) / √2`:
     1. Exact energy/norm dictionary `⟨ψ, ψ⟩ = (1/2)(‖q‖² + ‖p‖²)` and
        `⟨ψ, H_op ψ⟩ = (1/2)(qᵀ H_op q + pᵀ H_op p)`;
     2. Exact ODE equivalence: real Hamilton equations `q' = H_op p, p' = -H_op q` hold iff
        `ψ' = -i H_op ψ` (equivalent to `i ψ' = H_op ψ`, Schrödinger equation), with exact norm
        conservation `d/dt ‖ψ(t)‖² = 0`, witnessed by the 1D harmonic oscillator `q(t) = cos t, p(t) = -sin t`;
     3. Exact multi-particle Hilbert-space dimension separation:
        `Module.finrank ℂ (Fin N → ℂ) = N < 2 ^ N = Module.finrank ℂ ((Fin N → Fin 2) → ℂ)`
        and no surjective `ℂ`-linear map `(Fin N → ℂ) →ₗ[ℂ] ((Fin N → Fin 2) → ℂ)` exists for any `N : ℕ`,
        formalizing why single-body Kähler complexification (`ℂ^N`) cannot supply `(ℂ²)^{⊗N}` (`dim = 2^N`).

HARD BOUNDARY (do not round up):
- **Yang–Mills & Gauss's Law Scope (Part 1):** Certifies exact finite-graph independent-link `SU(2)`
  Wilson loops, local gauge invariance, curvature positivity, and continuous-time Euler–Poincaré
  conservation of total energy and non-Abelian Gauss's law (`D_μ E^μ = ρ_color`) for smooth
  solutions in the undamped, fixed-coupling (`γ_U = γ_R = 0`, `η_K = 0`, `dynamic_gauge = true`)
  Hamiltonian limit of `su2_gauge_engine.py`. Does NOT prove global ODE existence/uniqueness,
  damped/Bessel-CLR dynamics, continuum Yang–Mills mass gap, or 4D Euclidean confinement area-law decay.
- **OS Reflection Positivity & Peter–Weyl Scope (Part 2):** Certifies finite-space mode-decomposed
  OS reflection positivity, two-site Kronecker tensor-product factorization, exact finite `Q₈ ⊂ SU(2)`
  1-design isometric OS/Peter–Weyl projection onto Module 36's `bellSinglet`, partial-trace purity vs.
  maximal mixing, and the `|S| ≤ 2` product-state CHSH ceiling. Does NOT formalize continuous Haar
  measure on `SU(2)`, infinite-volume OS Wightman reconstruction, or physical Wick rotation from
  classical real-time oscillator trajectories to quantum imaginary-time statistical mechanics.
- **Busch–Gleason & Kähler Scope (Part 3):** Certifies exact finite-dimensional Busch–Gleason
  uniqueness on POVM effects (`0 ≤ E ≤ I`, non-vacuous for all `d ≥ 1`, vacuously true at `d = 0`)
  and exact real-to-complex Kähler Schrödinger equivalence + linear-algebraic dimension obstruction.
  Does NOT formalize projective-only Gleason's theorem (`d ≥ 3`), infinite-dimensional `σ`-additive
  Gleason/Busch theorems, or a dynamical derivation of Born-rule measurement collapse from
  deterministic oscillator flows.
- **Rooting classification:** All three master theorems are honestly marked `root := .mathematics`.

HONEST STATUS: `proven` (kernel-certified, no axioms beyond `[propext, Classical.choice, Quot.sound]`,
zero `sorry`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Upstream.QuaternionSU2
import Foundation.Rung0_Substrate.SpineSU2
import Foundation.Rung2_Matter_3D.BellChshTsirelsonAndSpinDoubleCover

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler

open scoped Matrix Quaternion ComplexOrder
open Foundation.Meta
open Foundation.Rung0.SpineSU2 (SU2)
open Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover
  (pauliVec kron2 bellSinglet chshOp chshA0 chshA1 chshB0 chshB1
   chsh_pointwise_bound bellSinglet_chsh_optimal_witness)

noncomputable section

/-! ## Part 1: Independent-Link `SU(2)` Lattice Yang–Mills Wilson Action & Continuous-Time Gauss's Law -/

section LatticeYangMillsAndGaussLaw

/-- Oriented link transport: `R e` along `+` (`true`) and `(R e)⁻¹` along `-` (`false`). -/
def orientedLink {E : Type*} (R : E → SU2) (e : E) (dir : Bool) : SU2 :=
  if dir then R e else (R e)⁻¹

/-- Source vertex of an oriented step `(e, dir)`. -/
def stepSrc {V E : Type*} (src dst : E → V) (step : E × Bool) : V :=
  if step.2 then src step.1 else dst step.1

/-- Target vertex of an oriented step `(e, dir)`. -/
def stepDst {V E : Type*} (src dst : E → V) (step : E × Bool) : V :=
  if step.2 then dst step.1 else src step.1

/-- Inductive validity of an oriented edge path from `v₀` to `v₁`. -/
inductive IsValidPath {V E : Type*} (src dst : E → V) : V → V → List (E × Bool) → Prop
  | nil (v : V) : IsValidPath src dst v v []
  | cons {v₀ v₁ v₂ : V} {s : E × Bool} {rest : List (E × Bool)}
      (hsrc : stepSrc src dst s = v₀) (hdst : stepDst src dst s = v₁)
      (hrest : IsValidPath src dst v₁ v₂ rest) :
      IsValidPath src dst v₀ v₂ (s :: rest)

/-- Ordered `SU(2)` holonomy (Wilson path product) along a list of oriented edges. -/
def wilsonPath {E : Type*} (R : E → SU2) : List (E × Bool) → SU2
  | [] => 1
  | s :: rest => orientedLink R s.1 s.2 * wilsonPath R rest

/-- Local `SU(2)^V` gauge transformation on independent link variables: `R'_e = g_{src e} R_e g_{dst e}⁻¹`. -/
def gaugeTransformLink {V E : Type*} (src dst : E → V) (g : V → SU2) (R : E → SU2) : E → SU2 :=
  fun e => g (src e) * R e * (g (dst e))⁻¹

/-- Local `SU(2)^V` gauge transformation on site matter frames: `U'_i = g_i U_i`. -/
def gaugeTransformSite {V : Type*} (g : V → SU2) (U : V → SU2) : V → SU2 :=
  fun i => g i * U i

/-- Pure-gauge link configuration generated by vertex frames `g : V → SU2`: `R_e = g_{src e} g_{dst e}⁻¹`. -/
def pureGaugeLink {V E : Type*} (src dst : E → V) (g : V → SU2) : E → SU2 :=
  fun e => g (src e) * (g (dst e))⁻¹

/-- Single-plaquette Wilson Yang–Mills energy density `2 - Re Tr(W)`. -/
def wilsonPlaquetteEnergy (W : SU2) : ℝ :=
  2 - (W.1.trace).re

/-- Total lattice Yang–Mills Wilson action `S_YM(R) = β_g ∑_p (2 - Re Tr(W_p))`. -/
def wilsonYMAction {E P : Type*} [Fintype P] (β_g : ℝ) (R : E → SU2)
    (loops : P → List (E × Bool)) : ℝ :=
  β_g * ∑ p : P, wilsonPlaquetteEnergy (wilsonPath R (loops p))

/-- Gauge-covariant `SU(2)` matter-bond energy `S_M(U, R) = -∑_e K_e Re Tr(U_{src e}ᴴ R_e U_{dst e})`. -/
def covariantMatterEnergy {V E : Type*} [Fintype E] (K : E → ℝ) (src dst : E → V)
    (R : E → SU2) (U : V → SU2) : ℝ :=
  - ∑ e : E, K e * (((U (src e)).1)ᴴ * (R e).1 * (U (dst e)).1).trace.re

/-- Exact path covariance under local `SU(2)^V` gauge transformations:
for any valid path from `v₀` to `v₁`, `W(R', path) = g_{v₀} * W(R, path) * g_{v₁}⁻¹`. -/
theorem wilsonPath_gauge_covariant {V E : Type*} (src dst : E → V) (g : V → SU2) (R : E → SU2) :
    ∀ {v₀ v₁ : V} {p : List (E × Bool)}, IsValidPath src dst v₀ v₁ p →
      wilsonPath (gaugeTransformLink src dst g R) p = g v₀ * wilsonPath R p * (g v₁)⁻¹ := by
  intro v₀ v₁ p hp
  induction hp with
  | nil v =>
    simp [wilsonPath]
  | @cons v₀ v₁ v₂ s rest hsrc hdst _ ih =>
    simp only [wilsonPath]
    have hstep : orientedLink (gaugeTransformLink src dst g R) s.1 s.2 =
        g v₀ * orientedLink R s.1 s.2 * (g v₁)⁻¹ := by
      cases hs : s.2
      · simp only [stepSrc, stepDst, hs, Bool.false_eq_true, ↓reduceIte] at hsrc hdst
        simp only [orientedLink, Bool.false_eq_true, ↓reduceIte, gaugeTransformLink,
          mul_inv_rev, inv_inv, hsrc, hdst, mul_assoc]
      · simp only [stepSrc, stepDst, hs, ↓reduceIte] at hsrc hdst
        simp only [orientedLink, ↓reduceIte, gaugeTransformLink, hsrc, hdst]
    rw [hstep, ih]
    group

/-- Pure-gauge path holonomy collapses to endpoints `g_{v₀} * g_{v₁}⁻¹` (hence `= 1` on any closed loop). -/
theorem wilsonPath_pureGauge {V E : Type*} (src dst : E → V) (g : V → SU2) :
    ∀ {v₀ v₁ : V} {p : List (E × Bool)}, IsValidPath src dst v₀ v₁ p →
      wilsonPath (pureGaugeLink src dst g) p = g v₀ * (g v₁)⁻¹ := by
  intro v₀ v₁ p hp
  have h1 : pureGaugeLink src dst g = gaugeTransformLink src dst g (fun _ => 1) := by
    ext e; simp [pureGaugeLink, gaugeTransformLink]
  have hone : ∀ {a b : V} {q : List (E × Bool)}, IsValidPath src dst a b q →
      wilsonPath (fun _ : E => (1 : SU2)) q = 1 := by
    intro a b q hq
    induction hq with
    | nil _ => rfl
    | @cons _ _ _ s _ _ _ _ ih' =>
      simp only [wilsonPath, ih', mul_one]
      cases s.2 <;> simp [orientedLink]
  rw [h1, wilsonPath_gauge_covariant src dst g (fun _ => 1) hp, hone hp, mul_one]

/-- Exact cyclic trace invariance under conjugation in `SU(2)`. -/
lemma su2_trace_conj (g W : SU2) : ((g * W * g⁻¹).1).trace = W.1.trace := by
  have hcoe : (g * W * g⁻¹).1 = g.1 * W.1 * (g⁻¹).1 := rfl
  have hinv : (g⁻¹).1 * g.1 = 1 := congrArg Subtype.val (inv_mul_cancel g)
  rw [hcoe, Matrix.trace_mul_cycle, hinv, Matrix.one_mul]

/-- Exact `SU(2)` Wilson plaquette energy bounds `0 ≤ 2 - Re Tr(W) ≤ 4` and zero-curvature iff `W = 1`. -/
theorem wilsonPlaquetteEnergy_bounds_and_eq_zero_iff (W : SU2) :
    0 ≤ wilsonPlaquetteEnergy W ∧ wilsonPlaquetteEnergy W ≤ 4 ∧
    (wilsonPlaquetteEnergy W = 0 ↔ W = 1) := by
  let q : unitary ℍ := Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm W
  have hW : W = Quaternion.unitaryMulEquivSpecialUnitaryGroup q :=
    (Quaternion.unitaryMulEquivSpecialUnitaryGroup.apply_symm_apply W).symm
  have hnorm : Quaternion.normSq q.1 = 1 := by
    have hmem : star q.1 * q.1 = 1 := q.2.1
    have hre := congrArg QuaternionAlgebra.re hmem
    have h1 : (1 : ℍ).re = 1 := rfl
    simp only [Quaternion.re_mul, Quaternion.re_star, Quaternion.imI_star, Quaternion.imJ_star,
      Quaternion.imK_star, h1, Quaternion.normSq_def'] at hre ⊢
    linarith
  have hsq : q.1.re ^ 2 + q.1.imI ^ 2 + q.1.imJ ^ 2 + q.1.imK ^ 2 = 1 := by
    simpa [Quaternion.normSq_def', sq] using hnorm
  have htr : (W.1.trace).re = 2 * q.1.re := by
    rw [hW]
    change (Matrix.trace (Quaternion.toMatrixℂ q.1)).re = 2 * q.1.re
    rw [Quaternion.toMatrixℂ_trace, Complex.ofReal_re]
  have henergy : wilsonPlaquetteEnergy W = 2 - 2 * q.1.re := by
    unfold wilsonPlaquetteEnergy; rw [htr]
  have hsumsq : wilsonPlaquetteEnergy W =
      (1 - q.1.re) ^ 2 + q.1.imI ^ 2 + q.1.imJ ^ 2 + q.1.imK ^ 2 := by
    rw [henergy]; linarith [hsq]
  have hsumsq4 : 4 - wilsonPlaquetteEnergy W =
      (1 + q.1.re) ^ 2 + q.1.imI ^ 2 + q.1.imJ ^ 2 + q.1.imK ^ 2 := by
    rw [henergy]; linarith [hsq]
  refine ⟨by rw [hsumsq]; positivity,
    by linarith [show 0 ≤ 4 - wilsonPlaquetteEnergy W by rw [hsumsq4]; positivity], ?_⟩
  constructor
  · intro h0
    rw [hsumsq] at h0
    have hre : q.1.re = 1 := by nlinarith
    have hi : q.1.imI = 0 := by nlinarith
    have hj : q.1.imJ = 0 := by nlinarith
    have hk : q.1.imK = 0 := by nlinarith
    have hq1 : q = 1 := by
      apply Subtype.ext
      ext <;> simp [hre, hi, hj, hk]
    rw [hW, hq1, map_one]
  · intro h1
    rw [h1]
    unfold wilsonPlaquetteEnergy
    change 2 - (Matrix.trace (1 : Matrix (Fin 2) (Fin 2) ℂ)).re = 0
    simp

/-- Exact local `SU(2)^V` gauge invariance of `wilsonYMAction` and `covariantMatterEnergy`. -/
theorem lattice_ym_and_matter_local_gauge_invariance {V E P : Type*} [Fintype E] [Fintype P]
    (src dst : E → V) (K : E → ℝ) (β_g : ℝ) (g : V → SU2) (R : E → SU2) (U : V → SU2)
    (loops : P → List (E × Bool)) (v₀ : P → V)
    (hclosed : ∀ p : P, IsValidPath src dst (v₀ p) (v₀ p) (loops p)) :
    wilsonYMAction β_g (gaugeTransformLink src dst g R) loops = wilsonYMAction β_g R loops ∧
    covariantMatterEnergy K src dst (gaugeTransformLink src dst g R) (gaugeTransformSite g U) =
      covariantMatterEnergy K src dst R U := by
  refine ⟨?_, ?_⟩
  · unfold wilsonYMAction wilsonPlaquetteEnergy
    congr 1
    refine Finset.sum_congr rfl fun p _ => ?_
    rw [wilsonPath_gauge_covariant src dst g R (hclosed p), su2_trace_conj]
  · unfold covariantMatterEnergy gaugeTransformLink gaugeTransformSite
    congr 1
    refine Finset.sum_congr rfl fun e _ => ?_
    congr 1
    have hmat : (((g (src e) * U (src e)).1)ᴴ * (g (src e) * R e * (g (dst e))⁻¹).1 *
        (g (dst e) * U (dst e)).1) = ((U (src e)).1)ᴴ * (R e).1 * (U (dst e)).1 := by
      have hg_src : ((g (src e)).1)ᴴ * (g (src e)).1 = 1 :=
        (Matrix.mem_unitaryGroup_iff'.mp (Matrix.mem_specialUnitaryGroup_iff.mp (g (src e)).2).1)
      have hg_dst : ((g (dst e))⁻¹).1 * (g (dst e)).1 = 1 :=
        congrArg Subtype.val (inv_mul_cancel (g (dst e)))
      have h1 : (g (src e) * U (src e)).1 = (g (src e)).1 * (U (src e)).1 := rfl
      have h2 : (g (src e) * R e * (g (dst e))⁻¹).1 =
          (g (src e)).1 * (R e).1 * ((g (dst e))⁻¹).1 := rfl
      have h3 : (g (dst e) * U (dst e)).1 = (g (dst e)).1 * (U (dst e)).1 := rfl
      rw [h1, h2, h3, Matrix.conjTranspose_mul]
      calc (U (src e)).1ᴴ * (g (src e)).1ᴴ * ((g (src e)).1 * (R e).1 * ((g (dst e))⁻¹).1) *
            ((g (dst e)).1 * (U (dst e)).1)
          = (U (src e)).1ᴴ * ((g (src e)).1ᴴ * (g (src e)).1) * (R e).1 *
            ((((g (dst e))⁻¹).1 * (g (dst e)).1) * (U (dst e)).1) := by simp only [Matrix.mul_assoc]
        _ = (U (src e)).1ᴴ * (R e).1 * (U (dst e)).1 := by
            rw [hg_src, hg_dst, Matrix.mul_one, Matrix.one_mul]
    rw [hmat]

/-- **Formal Bridge to `Foundation.Rung0.SpineSU2.su2Energy`:**
On the complete directed graph `Fin n × Fin n` with flat links `R ≡ 1` and amplitude-weighted
couplings `K_e(i, j) = Kr K i j * a_i * a_j`, `covariantMatterEnergy` reproduces `SpineSU2.su2Energy`
identically (showing Module 40's independent-link gauge theory strictly extends `SpineSU2`). -/
theorem covariantMatterEnergy_eq_spine_su2Energy {n : ℕ}
    (K : Foundation.Rung0.Coupling (Fin n)) (s : Foundation.Rung0.SpineSU2.SU2State n) :
    covariantMatterEnergy
      (fun p : Fin n × Fin n => Foundation.Rung0.Spine.Kr K p.1 p.2 * ((s p.1).amp : ℝ) * ((s p.2).amp : ℝ))
      Prod.fst Prod.snd (fun _ => 1) (fun i => (s i).frame) =
    Foundation.Rung0.SpineSU2.su2Energy K s := by
  unfold covariantMatterEnergy Foundation.Rung0.SpineSU2.su2Energy
  congr 1
  rw [Fintype.sum_prod_type]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  have htr : (((s i).frame.1)ᴴ * (1 : SU2).1 * (s j).frame.1).trace.re =
      (Matrix.trace ((s i).U * ((s j).U)ᴴ)).re := by
    change (((s i).frame.1)ᴴ * (1 : Matrix (Fin 2) (Fin 2) ℂ) * (s j).frame.1).trace.re =
      (((s i).frame.1) * ((s j).frame.1)ᴴ).trace.re
    rw [Matrix.mul_one]
    have hconj : ((((s i).frame.1) * ((s j).frame.1)ᴴ)ᴴ).trace =
        (((s i).frame.1)ᴴ * ((s j).frame.1)).trace := by
      rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose, Matrix.trace_mul_comm]
    rw [← hconj, Matrix.trace_conjTranspose, Complex.star_def, Complex.conj_re]
  rw [htr]

/-- Concrete 6-bond cyclic plaquette (chair-hexagon topology) non-Abelian `SU(2)` curvature witness
(`R = ![i, j, k, 1, 1, 1]`): `wilsonPath = -I₂ ≠ 1` and `wilsonPlaquetteEnergy = 4 > 0`, proving
independent edge links break the `LT-36` pure-gauge flatness obstruction. -/
def hexLinkWitness : Fin 6 → SU2 := fun e =>
  let q : ℍ :=
    match e.1 with
    | 0 => ⟨0, 1, 0, 0⟩
    | 1 => ⟨0, 0, 1, 0⟩
    | 2 => ⟨0, 0, 0, 1⟩
    | _ => 1
  ⟨Quaternion.toMatrixℂ q, Quaternion.toMatrixℂ_mem_specialUnitaryGroup (by
    fin_cases e <;> simp [q, Quaternion.normSq_def'])⟩

def hexCycleSteps : List (Fin 6 × Bool) :=
  [(0, true), (1, true), (2, true), (3, true), (4, true), (5, true)]

lemma chair_hexagon_nonabelian_curvature_witness :
    let src : Fin 6 → Fin 6 := id
    let dst : Fin 6 → Fin 6 := fun i => ⟨(i.1 + 1) % 6, Nat.mod_lt _ (by omega)⟩
    IsValidPath src dst 0 0 hexCycleSteps ∧
    (wilsonPath hexLinkWitness hexCycleSteps).1 = -(1 : Matrix (Fin 2) (Fin 2) ℂ) ∧
    wilsonPath hexLinkWitness hexCycleSteps ≠ 1 ∧
    wilsonPlaquetteEnergy (wilsonPath hexLinkWitness hexCycleSteps) = 4 := by
  dsimp only
  have hvalid : IsValidPath (id : Fin 6 → Fin 6)
      (fun i => ⟨(i.1 + 1) % 6, Nat.mod_lt _ (by omega)⟩) 0 0 hexCycleSteps := by
    refine IsValidPath.cons (v₁ := 1) rfl (by decide) ?_
    refine IsValidPath.cons (v₁ := 2) rfl (by decide) ?_
    refine IsValidPath.cons (v₁ := 3) rfl (by decide) ?_
    refine IsValidPath.cons (v₁ := 4) rfl (by decide) ?_
    refine IsValidPath.cons (v₁ := 5) rfl (by decide) ?_
    refine IsValidPath.cons (v₁ := 0) rfl (by decide) (IsValidPath.nil 0)
  have hval : (wilsonPath hexLinkWitness hexCycleSteps).1 = -(1 : Matrix (Fin 2) (Fin 2) ℂ) := by
    let qi : ℍ := ⟨0, 1, 0, 0⟩
    let qj : ℍ := ⟨0, 0, 1, 0⟩
    let qk : ℍ := ⟨0, 0, 0, 1⟩
    have hqprod : qi * (qj * (qk * ((1 : ℍ) * ((1 : ℍ) * (1 : ℍ))))) = -1 := by
      ext <;> simp [qi, qj, qk, Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]
    change Quaternion.toMatrixℂ qi *
      (Quaternion.toMatrixℂ qj *
      (Quaternion.toMatrixℂ qk *
      (Quaternion.toMatrixℂ (1 : ℍ) *
      (Quaternion.toMatrixℂ (1 : ℍ) *
      (Quaternion.toMatrixℂ (1 : ℍ) * 1))))) = -(1 : Matrix (Fin 2) (Fin 2) ℂ)
    rw [Matrix.mul_one, ← map_mul, ← map_mul, ← map_mul, ← map_mul, ← map_mul, hqprod, map_neg, map_one]
  have hne : wilsonPath hexLinkWitness hexCycleSteps ≠ 1 := by
    intro h1
    have h00 := congrFun (congrFun (hval.symm.trans (congrArg Subtype.val h1)) 0) 0
    norm_num at h00
  have henergy : wilsonPlaquetteEnergy (wilsonPath hexLinkWitness hexCycleSteps) = 4 := by
    unfold wilsonPlaquetteEnergy
    rw [hval]
    simp; norm_num
  exact ⟨hvalid, hval, hne, henergy⟩

/-! ### Part 1b: Exact Continuous-Time Euler–Poincaré Energy & Non-Abelian Gauss's Law (`su2_gauge_engine.py`) -/

/-- Pure-imaginary projection of a quaternion `Im(q) = q - q.re • 1` (`𝔰𝔲(2) ≅ Im(ℍ)`). -/
def quatIm (q : ℍ) : ℍ :=
  ⟨0, q.imI, q.imJ, q.imK⟩

@[simp] lemma quatIm_re (q : ℍ) : (quatIm q).re = 0 := rfl

private lemma quat_mul_star_eq_one {u : ℍ} (hu : Quaternion.normSq u = 1) : u * star u = 1 := by
  ext <;> simp [Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]
  · simp [Quaternion.normSq_def'] at hu; linarith
  · ring
  · ring
  · ring

private lemma quat_re_mul_star (q : ℍ) : (q * star q).re = Quaternion.normSq q := by
  simp [Quaternion.re_mul, Quaternion.normSq_def']; ring

lemma quatIm_conj_unit (u q : ℍ) (hu : Quaternion.normSq u = 1) :
    u * quatIm q * star u = quatIm (u * q * star u) := by
  have hre : (u * q * star u).re = q.re := by
    have h1 : (u * q * star u).re = q.re * Quaternion.normSq u := by
      simp [Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul,
        Quaternion.normSq_def']
      ring
    rw [h1, hu, mul_one]
  have hdiff : quatIm q = q - (q.re : ℍ) := by ext <;> simp [quatIm]
  have hdiff2 : quatIm (u * q * star u) = u * q * star u - ((u * q * star u).re : ℍ) := by
    ext <;> simp [quatIm]
  have hustar : u * star u = 1 := quat_mul_star_eq_one hu
  have hcomm : u * (q.re : ℍ) * star u = (q.re : ℍ) := by
    have hc : u * (q.re : ℍ) = (q.re : ℍ) * u := by
      ext <;> simp [Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul] <;> ring
    rw [hc, mul_assoc, hustar, mul_one]
  rw [hdiff, hdiff2, hre, mul_sub, sub_mul, hcomm]

/-- Real Euclidean inner product on quaternions `⟪p, q⟫`. -/
def quatDot (p q : ℍ) : ℝ :=
  p.re * q.re + p.imI * q.imI + p.imJ * q.imJ + p.imK * q.imK

lemma quat_mul_re_pureIm (ω q : ℍ) (hω : ω.re = 0) :
    (ω * q).re = -quatDot ω (quatIm q) ∧ (q * ω).re = -quatDot ω (quatIm q) := by
  constructor <;> (simp [Quaternion.re_mul, quatDot, quatIm, hω]; ring)

lemma quat_cyclic_re (a b c : ℍ) : (a * b * c).re = (c * a * b).re := by
  simp [Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]; ring

/-- Oriented unit-quaternion link transport along a step `(e, dir)`. -/
def qOrientedLink {E : Type*} (R : E → ℍ) (e : E) (dir : Bool) : ℍ :=
  if dir then R e else star (R e)

/-- Ordered unit-quaternion path holonomy product. -/
def qWilsonPath {E : Type*} (R : E → ℍ) : List (E × Bool) → ℍ
  | [] => 1
  | s :: rest => qOrientedLink R s.1 s.2 * qWilsonPath R rest

lemma qWilsonPath_append {E : Type*} (R : E → ℍ) (l₁ l₂ : List (E × Bool)) :
    qWilsonPath R (l₁ ++ l₂) = qWilsonPath R l₁ * qWilsonPath R l₂ := by
  induction l₁ with
  | nil => simp [qWilsonPath]
  | cons s t ih => simp [qWilsonPath, ih, mul_assoc]

/-- Exact cyclic staple product for step `k` of a plaquette `steps`:
`staple_k = (∏_{j > k} link_j) * (∏_{j < k} link_j)`. -/
def qLoopStaple {E : Type*} (R : E → ℍ) (steps : List (E × Bool)) (k : Fin steps.length) : ℍ :=
  qWilsonPath R (steps.drop (k.1 + 1)) * qWilsonPath R (steps.take k.1)

/-- Holonomy rotated to vertex index `m : ℕ` along `steps`:
`qLoopAt R steps m = (∏_{j ≥ m} link_j) * (∏_{j < m} link_j)`. -/
def qLoopAt {E : Type*} (R : E → ℍ) (steps : List (E × Bool)) (m : ℕ) : ℍ :=
  qWilsonPath R (steps.drop m) * qWilsonPath R (steps.take m)

lemma qLoopAt_step_identities {E : Type*} (R : E → ℍ) (steps : List (E × Bool))
    (k : Fin steps.length) :
    qOrientedLink R (steps[k]).1 (steps[k]).2 * qLoopStaple R steps k = qLoopAt R steps k.1 ∧
    qLoopStaple R steps k * qOrientedLink R (steps[k]).1 (steps[k]).2 = qLoopAt R steps (k.1 + 1) := by
  constructor
  · unfold qLoopStaple qLoopAt
    have hdrop : steps.drop k.1 = steps[k] :: steps.drop (k.1 + 1) := List.drop_eq_getElem_cons k.2
    rw [hdrop, qWilsonPath, mul_assoc]
  · unfold qLoopStaple qLoopAt
    have htake : steps.take (k.1 + 1) = steps.take k.1 ++ [steps[k]] := List.take_succ_eq_append_getElem k.2
    rw [htake, qWilsonPath_append, qWilsonPath, qWilsonPath, mul_one, mul_assoc]

/-- Exact body-frame Yang–Mills torque contributed by a single closed plaquette `steps` to bond `e`
(`su2_gauge_engine.py` lines 231–241). -/
def ymPlaquetteTorque {E : Type*} [DecidableEq E] (β_g : ℝ) (R : E → ℍ)
    (steps : List (E × Bool)) (e : E) : ℍ :=
  ∑ k : Fin steps.length,
    if (steps[k]).1 = e then
      if (steps[k]).2 then
        (-2 * β_g) • quatIm (qLoopStaple R steps k * R e)
      else
        (2 * β_g) • quatIm (star (R e) * qLoopStaple R steps k)
    else 0

/-- Exact spatial-frame non-Abelian Gauss's law generator at site `i` (`D_μ E^μ = ρ_color`):
`G_i = I_U (U_i Ω_i U_i^*) + I_R ∑_{src e = i} (R_e E_e R_e^*) - I_R ∑_{dst e = i} E_e`. -/
def nonAbelianGaussGen {V E : Type*} [Fintype E] [DecidableEq V]
    (src dst : E → V) (I_U I_R : ℝ)
    (U Ω : V → ℍ) (R E_f : E → ℍ) (i : V) : ℍ :=
  I_U • (U i * Ω i * star (U i)) +
  I_R • (∑ e : E, if src e = i then R e * E_f e * star (R e) else 0) -
  I_R • (∑ e : E, if dst e = i then E_f e else 0)

/-- Exact Yang–Mills + Matter Hamiltonian of `su2_gauge_engine.py`:
`H = (1/2) I_U ∑ |Ω_i|² + (1/2) I_R ∑ |E_e|² - 4 ∑ K_e (U_{src e}^* R_e U_{dst e}).re - 4 β_g ∑_p (W_p).re`. -/
def su2GaugeEngineHamiltonian {V E P : Type*} [Fintype V] [Fintype E] [Fintype P]
    (src dst : E → V) (I_U I_R β_g : ℝ) (K : E → ℝ) (loops : P → List (E × Bool))
    (U Ω : V → ℍ) (R E_f : E → ℍ) : ℝ :=
  (1 / 2) * I_U * (∑ i : V, quatDot (Ω i) (Ω i)) +
  (1 / 2) * I_R * (∑ e : E, quatDot (E_f e) (E_f e)) -
  4 * (∑ e : E, K e * (star (U (src e)) * R e * U (dst e)).re) -
  4 * β_g * (∑ p : P, (qWilsonPath R (loops p)).re)

/-- Vertex reached after `m` steps along a valid path starting at `v₀`. -/
def pathVertex {V E : Type*} (src dst : E → V) (v₀ : V) : List (E × Bool) → ℕ → V
  | _, 0 => v₀
  | [], _ + 1 => v₀
  | s :: rest, m + 1 => pathVertex src dst (stepDst src dst s) rest m

lemma validPath_vertices {V E : Type*} (src dst : E → V) :
    ∀ {v₀ v₁ : V} {steps : List (E × Bool)}, IsValidPath src dst v₀ v₁ steps →
      pathVertex src dst v₀ steps 0 = v₀ ∧
      pathVertex src dst v₀ steps steps.length = v₁ ∧
      (∀ k : Fin steps.length,
        pathVertex src dst v₀ steps k.1 = stepSrc src dst (steps[k]) ∧
        pathVertex src dst v₀ steps (k.1 + 1) = stepDst src dst (steps[k])) := by
  intro v₀ v₁ steps h
  induction h with
  | nil v =>
    exact ⟨rfl, rfl, fun k => Fin.elim0 k⟩
  | @cons v₀ v₁ v₂ s rest hsrc hdst _ ih =>
    rcases ih with ⟨ih0, ihL, ihk⟩
    refine ⟨rfl, ?_, fun k => ?_⟩
    · simpa [pathVertex, hdst] using ihL
    · cases k using Fin.cases with
      | zero =>
        refine ⟨hsrc.symm, ?_⟩
        simp [pathVertex, hdst, ih0]
      | succ j =>
        simpa [pathVertex, hdst] using ihk j

lemma fin_sum_telescoping {α : Type*} [AddCommGroup α] :
    ∀ (n : ℕ) (f : ℕ → α), (∑ k : Fin n, (f (k.1 + 1) - f k.1)) = f n - f 0
  | 0, f => by simp
  | n + 1, f => by
    rw [Fin.sum_univ_castSucc]
    simp only [Fin.val_castSucc, Fin.val_last]
    rw [fin_sum_telescoping n f]
    abel

/-- Exact Lie-group body-frame differentiation identities for `q'(t) = (1/2) q(t) ω(t)` (`ω.re = 0`):
1. `HasDerivAt (fun u => Quaternion.normSq (q u)) 0 t`;
2. `HasDerivAt (fun u => q u * ω u * star (q u)) (q t * ω' * star (q t)) t`;
3. `HasDerivAt (fun u => quatDot (ω u) (ω u)) (2 * quatDot (ω t) ω') t`. -/
private lemma quat_star_smul (c : ℝ) (q : ℍ) : star (c • q) = c • star q := by
  ext <;> simp

private lemma hasDerivAt_quat_star {q : ℝ → ℍ} {q' : ℍ} {t : ℝ}
    (hq : HasDerivAt q q' t) : HasDerivAt (fun u => star (q u)) (star q') t := by
  let L : ℍ →L[ℝ] ℍ :=
    { toFun := star, map_add' := star_add, map_smul' := fun r x => quat_star_smul r x,
      cont := continuous_star }
  exact L.hasFDerivAt.comp_hasDerivAt t hq

private lemma hasDerivAt_quat_re {q : ℝ → ℍ} {q' : ℍ} {t : ℝ}
    (hq : HasDerivAt q q' t) : HasDerivAt (fun u => (q u).re) q'.re t := by
  let L : ℍ →L[ℝ] ℝ :=
    { toFun := QuaternionAlgebra.re, map_add' := fun _ _ => rfl,
      map_smul' := fun _ _ => rfl, cont := Quaternion.continuous_re }
  exact L.hasFDerivAt.comp_hasDerivAt t hq

private lemma hasDerivAt_quat_mul {f g : ℝ → ℍ} {f' g' : ℍ} {t : ℝ}
    (hf : HasDerivAt f f' t) (hg : HasDerivAt g g' t) :
    HasDerivAt (fun u => f u * g u) (f' * g t + f t * g') t :=
  hf.mul hg

private lemma quatDot_sum {ι : Type*} [Fintype ι] (a : ℍ) (f : ι → ℍ) :
    quatDot a (∑ j : ι, f j) = ∑ j : ι, quatDot a (f j) := by
  let hlin : ℍ →+ ℝ :=
    { toFun := quatDot a
      map_zero' := by simp [quatDot]
      map_add' := fun x y => by simp [quatDot]; ring }
  exact map_sum hlin f Finset.univ

/-- Exact Lie-group body-frame differentiation identities for `q'(t) = (1/2) q(t) ω(t)` (`ω.re = 0`)
and scaled momentum `HasDerivAt (fun u => I_c • ω u) τ t` (handling both `I_c ≠ 0` and `I_c = 0`):
1. `HasDerivAt (fun u => Quaternion.normSq (q u)) 0 t`;
2. `HasDerivAt (fun u => I_c • (q u * ω u * star (q u))) (q t * τ * star (q t)) t`;
3. `HasDerivAt (fun u => (1 / 2 : ℝ) * I_c * quatDot (ω u) (ω u)) (quatDot (ω t) τ) t`. -/
lemma quat_body_scaled_kinematics_derivs (q ω : ℝ → ℍ) (I_c t : ℝ) (τ : ℍ)
    (hq : HasDerivAt q ((1 / 2 : ℝ) • (q t * ω t)) t)
    (hIω : HasDerivAt (fun u => I_c • ω u) τ t) (hpure : (ω t).re = 0) :
    HasDerivAt (fun u => Quaternion.normSq (q u)) 0 t ∧
    HasDerivAt (fun u => I_c • (q u * ω u * star (q u))) (q t * τ * star (q t)) t ∧
    HasDerivAt (fun u => (1 / 2 : ℝ) * I_c * quatDot (ω u) (ω u)) (quatDot (ω t) τ) t := by
  have hstar_q : HasDerivAt (fun u => star (q u)) (star ((1 / 2 : ℝ) • (q t * ω t))) t :=
    hasDerivAt_quat_star hq
  have hω_star : star (ω t) = -(ω t) := by ext <;> simp [hpure]
  have hnorm_deriv : HasDerivAt (fun u => Quaternion.normSq (q u)) 0 t := by
    have hre := hasDerivAt_quat_re (hasDerivAt_quat_mul hq hstar_q)
    have heq : (fun u => Quaternion.normSq (q u)) = fun u => (q u * star (q u)).re := by
      funext u; exact (quat_re_mul_star (q u)).symm
    rw [heq]
    refine hre.congr_deriv ?_
    rw [quat_star_smul, star_mul, hω_star]
    simp [Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]
    ring
  have hspatial_deriv : HasDerivAt (fun u => I_c • (q u * ω u * star (q u))) (q t * τ * star (q t)) t := by
    have h1 := hasDerivAt_quat_mul (hasDerivAt_quat_mul hq hIω) hstar_q
    have heq : (fun u => I_c • (q u * ω u * star (q u))) = fun u => q u * (I_c • ω u) * star (q u) := by
      funext u; simp
    rw [heq]
    refine h1.congr_deriv ?_
    rw [quat_star_smul, star_mul, hω_star]
    simp only [add_mul, smul_mul_assoc, mul_smul_comm, mul_neg, neg_mul, smul_neg]
    have hcancel : (1 / 2 : ℝ) • (I_c • (q t * ω t * ω t * star (q t))) +
        q t * τ * star (q t) +
        -((1 / 2 : ℝ) • (I_c • (q t * ω t * ω t * star (q t)))) = q t * τ * star (q t) := by
      abel
    simpa only [mul_assoc, smul_smul, mul_comm I_c (1 / 2)] using hcancel
  have hkin_deriv : HasDerivAt (fun u => (1 / 2 : ℝ) * I_c * quatDot (ω u) (ω u)) (quatDot (ω t) τ) t := by
    by_cases hI0 : I_c = 0
    · subst hI0
      have hτ0 : τ = 0 := by
        have h0 : HasDerivAt (fun _ : ℝ => (0 : ℍ)) 0 t := hasDerivAt_const t 0
        have hIω' : HasDerivAt (fun _ : ℝ => (0 : ℍ)) τ t := by simpa using hIω
        exact hIω'.unique h0
      subst hτ0
      simpa [quatDot] using hasDerivAt_const t (0 : ℝ)
    · have hω : HasDerivAt ω (I_c⁻¹ • τ) t := by
        have heq_ω : (fun u => I_c⁻¹ • (I_c • ω u)) = ω := by
          funext u; rw [smul_smul, inv_mul_cancel₀ hI0, one_smul]
        rw [← heq_ω]
        exact hIω.const_smul I_c⁻¹
      have hstar_ω := hasDerivAt_quat_star hω
      have hdot : HasDerivAt (fun u => quatDot (ω u) (ω u)) (2 * quatDot (ω t) (I_c⁻¹ • τ)) t := by
        have hre := hasDerivAt_quat_re (hasDerivAt_quat_mul hω hstar_ω)
        have heq : (fun u => quatDot (ω u) (ω u)) = fun u => (ω u * star (ω u)).re := by
          funext u; simp [quatDot, Quaternion.re_mul]
        rw [heq]
        refine hre.congr_deriv ?_
        simp [quatDot, Quaternion.re_mul]; ring
      have hmul := hdot.const_mul ((1 / 2 : ℝ) * I_c)
      refine hmul.congr_deriv ?_
      have hqsmul : quatDot (ω t) (I_c⁻¹ • τ) = I_c⁻¹ * quatDot (ω t) τ := by
        simp [quatDot]; ring
      rw [hqsmul]; field_simp [hI0]
  exact ⟨hnorm_deriv, hspatial_deriv, hkin_deriv⟩

/-- Exact plaquette Gauss-law cancellation: for ANY valid closed oriented loop `steps`
(`IsValidPath src dst v₀ v₀ steps`) on unit-quaternion links `R` (`∀ e, normSq (R e) = 1`),
at EVERY vertex `i : V`, the Yang–Mills plaquette torque contributes identically zero to
`∑_{src e = i} R_e τ_e R_e^* - ∑_{dst e = i} τ_e`! -/
theorem ymPlaquetteTorque_gauss_cancel {V E : Type*} [Fintype E] [DecidableEq V] [DecidableEq E]
    (src dst : E → V) (β_g : ℝ) (R : E → ℍ) (hR : ∀ e, Quaternion.normSq (R e) = 1)
    (steps : List (E × Bool)) (v₀ : V) (hclosed : IsValidPath src dst v₀ v₀ steps) (i : V) :
    (∑ e : E, if src e = i then R e * ymPlaquetteTorque β_g R steps e * star (R e) else 0) -
    (∑ e : E, if dst e = i then ymPlaquetteTorque β_g R steps e else 0) = 0 := by
  have hstep_conj : ∀ (e : E) (k : Fin steps.length),
      (R e * (if (steps[k]).2 then (-2 * β_g) • quatIm (qLoopStaple R steps k * R e)
              else (2 * β_g) • quatIm (star (R e) * qLoopStaple R steps k)) * star (R e)) =
      if (steps[k]).2 then (-2 * β_g) • quatIm (R e * qLoopStaple R steps k)
      else (2 * β_g) • quatIm (qLoopStaple R steps k * star (R e)) := by
    intro e k
    have hustar : R e * star (R e) = 1 := quat_mul_star_eq_one (hR e)
    cases (steps[k]).2
    · simp only [Bool.false_eq_true, ↓reduceIte, mul_smul_comm, smul_mul_assoc]
      rw [quatIm_conj_unit (R e) _ (hR e)]
      congr 2
      calc R e * (star (R e) * qLoopStaple R steps k) * star (R e)
          = (R e * star (R e)) * qLoopStaple R steps k * star (R e) := by simp only [mul_assoc]
        _ = qLoopStaple R steps k * star (R e) := by rw [hustar, one_mul]
    · simp only [↓reduceIte, mul_smul_comm, smul_mul_assoc]
      rw [quatIm_conj_unit (R e) _ (hR e)]
      congr 2
      calc R e * (qLoopStaple R steps k * R e) * star (R e)
          = R e * qLoopStaple R steps k * (R e * star (R e)) := by simp only [mul_assoc]
        _ = R e * qLoopStaple R steps k := by rw [hustar, mul_one]
  -- Swap sums over `e : E` and `k : Fin steps.length` cleanly
  have hL : (∑ e : E, if src e = i then R e * ymPlaquetteTorque β_g R steps e * star (R e) else 0) =
      ∑ k : Fin steps.length,
        if src (steps[k]).1 = i then
          if (steps[k]).2 then (-2 * β_g) • quatIm (R (steps[k]).1 * qLoopStaple R steps k)
          else (2 * β_g) • quatIm (qLoopStaple R steps k * star (R (steps[k]).1))
        else 0 := by
    calc (∑ e : E, if src e = i then R e * ymPlaquetteTorque β_g R steps e * star (R e) else 0)
        = ∑ e : E, ∑ k : Fin steps.length,
            if (steps[k]).1 = e then
              if src e = i then
                if (steps[k]).2 then (-2 * β_g) • quatIm (R e * qLoopStaple R steps k)
                else (2 * β_g) • quatIm (qLoopStaple R steps k * star (R e))
              else 0
            else 0 := by
          refine Finset.sum_congr rfl fun e _ => ?_
          unfold ymPlaquetteTorque
          by_cases hsrc : src e = i
          · simp only [hsrc, ↓reduceIte, Finset.mul_sum, Finset.sum_mul]
            refine Finset.sum_congr rfl fun k _ => ?_
            by_cases he : (steps[k]).1 = e
            · simp only [he, ↓reduceIte]; exact hstep_conj e k
            · rw [if_neg he, if_neg he, mul_zero, zero_mul]
          · simp [hsrc]
      _ = ∑ k : Fin steps.length, ∑ e : E,
            if (steps[k]).1 = e then
              if src e = i then
                if (steps[k]).2 then (-2 * β_g) • quatIm (R e * qLoopStaple R steps k)
                else (2 * β_g) • quatIm (qLoopStaple R steps k * star (R e))
              else 0
            else 0 := Finset.sum_comm
      _ = _ := by
          refine Finset.sum_congr rfl fun k _ => ?_
          simp
  have hR_sum : (∑ e : E, if dst e = i then ymPlaquetteTorque β_g R steps e else 0) =
      ∑ k : Fin steps.length,
        if dst (steps[k]).1 = i then
          if (steps[k]).2 then (-2 * β_g) • quatIm (qLoopStaple R steps k * R (steps[k]).1)
          else (2 * β_g) • quatIm (star (R (steps[k]).1) * qLoopStaple R steps k)
        else 0 := by
    calc (∑ e : E, if dst e = i then ymPlaquetteTorque β_g R steps e else 0)
        = ∑ e : E, ∑ k : Fin steps.length,
            if (steps[k]).1 = e then
              if dst e = i then
                if (steps[k]).2 then (-2 * β_g) • quatIm (qLoopStaple R steps k * R e)
                else (2 * β_g) • quatIm (star (R e) * qLoopStaple R steps k)
              else 0
            else 0 := by
          refine Finset.sum_congr rfl fun e _ => ?_
          unfold ymPlaquetteTorque
          by_cases hdst : dst e = i
          · simp only [hdst, ↓reduceIte]
          · simp [hdst]
      _ = ∑ k : Fin steps.length, ∑ e : E,
            if (steps[k]).1 = e then
              if dst e = i then
                if (steps[k]).2 then (-2 * β_g) • quatIm (qLoopStaple R steps k * R e)
                else (2 * β_g) • quatIm (star (R e) * qLoopStaple R steps k)
              else 0
            else 0 := Finset.sum_comm
      _ = _ := by
          refine Finset.sum_congr rfl fun k _ => ?_
          simp
  rw [hL, hR_sum, ← Finset.sum_sub_distrib]
  let F : ℕ → ℍ := fun m =>
    if pathVertex src dst v₀ steps m = i then (2 * β_g) • quatIm (qLoopAt R steps m) else 0
  rcases validPath_vertices src dst hclosed with ⟨hv0, hvL, hvk⟩
  have hterm : ∀ k : Fin steps.length,
      (if src (steps[k]).1 = i then
        if (steps[k]).2 then (-2 * β_g) • quatIm (R (steps[k]).1 * qLoopStaple R steps k)
        else (2 * β_g) • quatIm (qLoopStaple R steps k * star (R (steps[k]).1))
       else 0) -
      (if dst (steps[k]).1 = i then
        if (steps[k]).2 then (-2 * β_g) • quatIm (qLoopStaple R steps k * R (steps[k]).1)
        else (2 * β_g) • quatIm (star (R (steps[k]).1) * qLoopStaple R steps k)
       else 0) = F (k.1 + 1) - F k.1 := by
    intro k
    rcases qLoopAt_step_identities R steps k with ⟨hW0, hW1⟩
    rcases hvk k with ⟨hv_src, hv_dst⟩
    cases hdir : (steps[k]).2
    · simp only [qOrientedLink, hdir, Bool.false_eq_true, ↓reduceIte] at hW0 hW1
      simp only [stepSrc, stepDst, hdir, Bool.false_eq_true, ↓reduceIte] at hv_src hv_dst
      simp only [F, Bool.false_eq_true, ↓reduceIte, hv_src, hv_dst, ← hW0, ← hW1]
    · simp only [qOrientedLink, hdir, ↓reduceIte] at hW0 hW1
      simp only [stepSrc, stepDst, hdir, ↓reduceIte] at hv_src hv_dst
      simp only [F, ↓reduceIte, hv_src, hv_dst, ← hW0, ← hW1]
      rw [show (-2 * β_g : ℝ) = -(2 * β_g) by ring]
      by_cases hs : src (steps[k]).1 = i <;> by_cases hd : dst (steps[k]).1 = i
      · simp only [if_pos hs, if_pos hd, neg_smul]; abel
      · simp only [if_pos hs, if_neg hd, neg_smul]; abel
      · simp only [if_neg hs, if_pos hd, neg_smul]; abel
      · simp only [if_neg hs, if_neg hd]
  simp_rw [hterm]
  rw [fin_sum_telescoping steps.length F]
  have hF0L : F steps.length = F 0 := by
    simp only [F, hv0, hvL, qLoopAt, List.drop_length, List.take_length, List.drop_zero,
      List.take_zero, qWilsonPath, one_mul, mul_one]
  rw [hF0L, sub_self]

/-- Derivative of a path holonomy `qWilsonPath (R ·) steps` when every link satisfies
`R'_e = (1/2) R_e E_e` (`E_e.re = 0`): equals `(1/2) ∑ k, ± qdot(E_k, quatIm(staple_k * link_k))`
in the real part! -/
lemma qWilsonPath_re_hasDerivAt {E : Type*} [Fintype E] [DecidableEq E]
    (R E_f : ℝ → E → ℍ) (t : ℝ)
    (hR_deriv : ∀ e, HasDerivAt (fun u => R u e) ((1 / 2 : ℝ) • (R t e * E_f t e)) t)
    (hE_pure : ∀ e, (E_f t e).re = 0)
    (steps : List (E × Bool)) :
    HasDerivAt (fun u => (qWilsonPath (R u) steps).re)
      (-(1 / 2 : ℝ) * ∑ e : E,
        (∑ k : Fin steps.length,
          if (steps[k]).1 = e then
            if (steps[k]).2 then quatDot (E_f t e) (quatIm (qLoopStaple (R t) steps k * R t e))
            else -quatDot (E_f t e) (quatIm (star (R t e) * qLoopStaple (R t) steps k))
          else 0)) t := by
  have hlink_deriv : ∀ s : E × Bool,
      HasDerivAt (fun u => qOrientedLink (R u) s.1 s.2)
        (if s.2 then (1 / 2 : ℝ) • (R t s.1 * E_f t s.1)
         else -((1 / 2 : ℝ) • (E_f t s.1 * star (R t s.1)))) t := by
    intro s
    cases hs : s.2
    · simp only [qOrientedLink, Bool.false_eq_true, ↓reduceIte]
      have hd := hasDerivAt_quat_star (hR_deriv s.1)
      refine hd.congr_deriv ?_
      have hEs : star (E_f t s.1) = -(E_f t s.1) := by ext <;> simp [hE_pure s.1]
      rw [quat_star_smul, star_mul, hEs, neg_mul, smul_neg]
    · simp only [qOrientedLink, ↓reduceIte]
      exact hR_deriv s.1
  have hpath_deriv : ∀ l : List (E × Bool),
      HasDerivAt (fun u => qWilsonPath (R u) l)
        (∑ k : Fin l.length,
          qWilsonPath (R t) (l.take k.1) *
          (if (l[k]).2 then (1 / 2 : ℝ) • (R t (l[k]).1 * E_f t (l[k]).1)
           else -((1 / 2 : ℝ) • (E_f t (l[k]).1 * star (R t (l[k]).1)))) *
          qWilsonPath (R t) (l.drop (k.1 + 1))) t := by
    intro l
    induction l with
    | nil =>
      simpa [qWilsonPath] using hasDerivAt_const t (1 : ℍ)
    | cons s rest ih =>
      have hd := hasDerivAt_quat_mul (hlink_deriv s) ih
      refine hd.congr_deriv ?_
      symm
      simp only [List.length_cons]
      rw [Fin.sum_univ_succ]
      simp only [Fin.getElem_fin, Fin.val_zero, Fin.val_succ, List.getElem_cons_zero,
        List.getElem_cons_succ, List.take_zero, List.drop_succ_cons, List.drop_zero,
        qWilsonPath, one_mul, List.take_succ_cons, Finset.mul_sum]
      congr 1
      refine Finset.sum_congr rfl fun j _ => ?_
      simp only [mul_assoc]
  have hre := hasDerivAt_quat_re (hpath_deriv steps)
  refine hre.congr_deriv ?_
  have hre_sum : ∀ (f : Fin steps.length → ℍ), (∑ j : Fin steps.length, f j).re = ∑ j : Fin steps.length, (f j).re := by
    intro f
    exact map_sum (AddMonoidHom.mk' QuaternionAlgebra.re (fun _ _ => rfl)) f Finset.univ
  rw [hre_sum]
  -- Swap `∑ e, ∑ k` on RHS to `∑ k, ∑ e`
  have hrhs_swap : (-(1 / 2 : ℝ) * ∑ e : E, ∑ k : Fin steps.length,
      if (steps[k]).1 = e then
        if (steps[k]).2 then quatDot (E_f t e) (quatIm (qLoopStaple (R t) steps k * R t e))
        else -quatDot (E_f t e) (quatIm (star (R t e) * qLoopStaple (R t) steps k))
      else 0) =
      ∑ k : Fin steps.length,
        (-(1 / 2 : ℝ) *
          if (steps[k]).2 then
            quatDot (E_f t (steps[k]).1) (quatIm (qLoopStaple (R t) steps k * R t (steps[k]).1))
          else
            -quatDot (E_f t (steps[k]).1) (quatIm (star (R t (steps[k]).1) * qLoopStaple (R t) steps k))) := by
    rw [Finset.sum_comm, Finset.mul_sum]
    refine Finset.sum_congr rfl fun k _ => ?_
    simp
  rw [hrhs_swap]
  refine Finset.sum_congr rfl fun k _ => ?_
  have hcyc := quat_cyclic_re (qWilsonPath (R t) (steps.take k.1))
    (if (steps[k]).2 then (1 / 2 : ℝ) • (R t (steps[k]).1 * E_f t (steps[k]).1)
     else -((1 / 2 : ℝ) • (E_f t (steps[k]).1 * star (R t (steps[k]).1))))
    (qWilsonPath (R t) (steps.drop (k.1 + 1)))
  rw [hcyc]
  cases hdir : (steps[k]).2
  · simp only [Bool.false_eq_true, ↓reduceIte, mul_neg, neg_mul, mul_smul_comm,
      Quaternion.re_neg, Quaternion.re_smul, smul_eq_mul]
    have hq : (qWilsonPath (R t) (steps.drop (k.1 + 1)) * qWilsonPath (R t) (steps.take k.1) *
        (E_f t (steps[k]).1 * star (R t (steps[k]).1))).re =
        (E_f t (steps[k]).1 * (star (R t (steps[k]).1) * qLoopStaple (R t) steps k)).re := by
      unfold qLoopStaple
      have h1 := quat_cyclic_re (qWilsonPath (R t) (steps.drop (k.1 + 1)) * qWilsonPath (R t) (steps.take k.1))
        (E_f t (steps[k]).1) (star (R t (steps[k]).1))
      have h3 := (quat_mul_re_pureIm (E_f t (steps[k]).1)
        (star (R t (steps[k]).1) * (qWilsonPath (R t) (steps.drop (k.1 + 1)) * qWilsonPath (R t) (steps.take k.1)))
        (hE_pure (steps[k]).1))
      calc (qWilsonPath (R t) (steps.drop (k.1 + 1)) * qWilsonPath (R t) (steps.take k.1) *
              (E_f t (steps[k]).1 * star (R t (steps[k]).1))).re
          = (qWilsonPath (R t) (steps.drop (k.1 + 1)) * qWilsonPath (R t) (steps.take k.1) *
              E_f t (steps[k]).1 * star (R t (steps[k]).1)).re := by simp only [mul_assoc]
        _ = (star (R t (steps[k]).1) * (qWilsonPath (R t) (steps.drop (k.1 + 1)) *
              qWilsonPath (R t) (steps.take k.1)) * E_f t (steps[k]).1).re := h1
        _ = (E_f t (steps[k]).1 * (star (R t (steps[k]).1) *
              (qWilsonPath (R t) (steps.drop (k.1 + 1)) * qWilsonPath (R t) (steps.take k.1)))).re := by
            rw [h3.1, h3.2]
    rw [hq, (quat_mul_re_pureIm (E_f t (steps[k]).1) _ (hE_pure (steps[k]).1)).1]
    ring
  · simp only [↓reduceIte, mul_smul_comm, Quaternion.re_smul, smul_eq_mul]
    have hq : (qWilsonPath (R t) (steps.drop (k.1 + 1)) * qWilsonPath (R t) (steps.take k.1) *
        (R t (steps[k]).1 * E_f t (steps[k]).1)).re =
        ((qLoopStaple (R t) steps k * R t (steps[k]).1) * E_f t (steps[k]).1).re := by
      unfold qLoopStaple; simp only [mul_assoc]
    rw [hq, (quat_mul_re_pureIm (E_f t (steps[k]).1) _ (hE_pure (steps[k]).1)).2]
    ring

/-- **Exact Continuous-Time Euler–Poincaré Conservation of Unit Norms, Total Hamiltonian, and
Non-Abelian Discrete Gauss's Law (`D_μ E^μ = ρ_color`) in the Undamped, Fixed-Coupling
(`γ_U = γ_R = 0`, `η_K = 0`, `dynamic_gauge = true`) Hamiltonian Limit of `su2_gauge_engine.py`!** -/
theorem su2_gauge_engine_energy_and_gauss_conservation
    {V E P : Type*} [Fintype V] [Fintype E] [Fintype P] [DecidableEq V] [DecidableEq E]
    (src dst : E → V) (I_U I_R β_g : ℝ) (K : E → ℝ)
    (loops : P → List (E × Bool)) (v₀ : P → V)
    (hclosed : ∀ p : P, IsValidPath src dst (v₀ p) (v₀ p) (loops p))
    (U Ω : ℝ → V → ℍ) (R E_f : ℝ → E → ℍ) (t : ℝ)
    (hU_unit : ∀ i, Quaternion.normSq (U t i) = 1)
    (hR_unit : ∀ e, Quaternion.normSq (R t e) = 1)
    (hΩ_pure : ∀ i, (Ω t i).re = 0)
    (hE_pure : ∀ e, (E_f t e).re = 0)
    (hU_ode : ∀ i, HasDerivAt (fun u => U u i) ((1 / 2 : ℝ) • (U t i * Ω t i)) t)
    (hR_ode : ∀ e, HasDerivAt (fun u => R u e) ((1 / 2 : ℝ) • (R t e * E_f t e)) t)
    (hΩ_ode : ∀ i, HasDerivAt (fun u => I_U • Ω u i)
      ((∑ e : E, if src e = i then (2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e)) else 0) -
       (∑ e : E, if dst e = i then (2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e)) else 0)) t)
    (hE_ode : ∀ e, HasDerivAt (fun u => I_R • E_f u e)
      ((-2 * K e) • quatIm (U t (dst e) * star (U t (src e)) * R t e) +
       ∑ p : P, ymPlaquetteTorque β_g (R t) (loops p) e) t) :
    (∀ i : V, HasDerivAt (fun u => Quaternion.normSq (U u i)) 0 t) ∧
    (∀ e : E, HasDerivAt (fun u => Quaternion.normSq (R u e)) 0 t) ∧
    (∀ i : V, HasDerivAt (fun u => nonAbelianGaussGen src dst I_U I_R (U u) (Ω u) (R u) (E_f u) i) 0 t) ∧
    HasDerivAt (fun u => su2GaugeEngineHamiltonian src dst I_U I_R β_g K loops (U u) (Ω u) (R u) (E_f u)) 0 t := by
  have hU_kin := fun i : V =>
    quat_body_scaled_kinematics_derivs (fun u => U u i) (fun u => Ω u i) I_U t _ (hU_ode i) (hΩ_ode i) (hΩ_pure i)
  have hR_kin := fun e : E =>
    quat_body_scaled_kinematics_derivs (fun u => R u e) (fun u => E_f u e) I_R t _ (hR_ode e) (hE_ode e) (hE_pure e)
  have hU_norm : ∀ i : V, HasDerivAt (fun u => Quaternion.normSq (U u i)) 0 t := fun i => (hU_kin i).1
  have hR_norm : ∀ e : E, HasDerivAt (fun u => Quaternion.normSq (R u e)) 0 t := fun e => (hR_kin e).1
  have hgauss : ∀ i : V,
      HasDerivAt (fun u => nonAbelianGaussGen src dst I_U I_R (U u) (Ω u) (R u) (E_f u) i) 0 t := by
    intro i
    have hd_U := (hU_kin i).2.1
    have hd_R_out : HasDerivAt (fun u => I_R • ∑ e : E, if src e = i then R u e * E_f u e * star (R u e) else 0)
        (∑ e : E, if src e = i then R t e *
          ((-2 * K e) • quatIm (U t (dst e) * star (U t (src e)) * R t e) +
           ∑ p : P, ymPlaquetteTorque β_g (R t) (loops p) e) * star (R t e) else 0) t := by
      have heq : (fun u => I_R • ∑ e : E, if src e = i then R u e * E_f u e * star (R u e) else 0) =
          fun u => ∑ e : E, if src e = i then I_R • (R u e * E_f u e * star (R u e)) else 0 := by
        funext u; rw [Finset.smul_sum]; refine Finset.sum_congr rfl fun e _ => by split_ifs <;> simp
      rw [heq]
      refine HasDerivAt.fun_sum fun e _ => ?_
      by_cases hs : src e = i
      · rw [if_pos hs]
        have heq_e : (fun u => if src e = i then I_R • (R u e * E_f u e * star (R u e)) else 0) =
            fun u => I_R • (R u e * E_f u e * star (R u e)) := by funext u; rw [if_pos hs]
        rw [heq_e]
        exact (hR_kin e).2.1
      · rw [if_neg hs]
        have heq_e : (fun u => if src e = i then I_R • (R u e * E_f u e * star (R u e)) else 0) =
            fun _ => 0 := by funext u; rw [if_neg hs]
        rw [heq_e]; exact hasDerivAt_const t (0 : ℍ)
    have hd_R_in : HasDerivAt (fun u => I_R • ∑ e : E, if dst e = i then E_f u e else 0)
        (∑ e : E, if dst e = i then
          ((-2 * K e) • quatIm (U t (dst e) * star (U t (src e)) * R t e) +
           ∑ p : P, ymPlaquetteTorque β_g (R t) (loops p) e) else 0) t := by
      have heq : (fun u => I_R • ∑ e : E, if dst e = i then E_f u e else 0) =
          fun u => ∑ e : E, if dst e = i then I_R • E_f u e else 0 := by
        funext u; rw [Finset.smul_sum]; refine Finset.sum_congr rfl fun e _ => by split_ifs <;> simp
      rw [heq]
      refine HasDerivAt.fun_sum fun e _ => ?_
      by_cases hd : dst e = i
      · rw [if_pos hd]
        have heq_e : (fun u => if dst e = i then I_R • E_f u e else 0) =
            fun u => I_R • E_f u e := by funext u; rw [if_pos hd]
        rw [heq_e]; exact hE_ode e
      · rw [if_neg hd]
        have heq_e : (fun u => if dst e = i then I_R • E_f u e else 0) =
            fun _ => 0 := by funext u; rw [if_neg hd]
        rw [heq_e]; exact hasDerivAt_const t (0 : ℍ)
    unfold nonAbelianGaussGen
    refine ((hd_U.add hd_R_out).sub hd_R_in).congr_deriv ?_
    -- Split the Yang–Mills sum out and cancel it via `ymPlaquetteTorque_gauss_cancel`!
    have hYM_zero :
        (∑ e : E, if src e = i then R t e * (∑ p : P, ymPlaquetteTorque β_g (R t) (loops p) e) * star (R t e) else 0) -
        (∑ e : E, if dst e = i then ∑ p : P, ymPlaquetteTorque β_g (R t) (loops p) e else 0) = 0 := by
      have h1 : (∑ e : E, if src e = i then R t e * (∑ p : P, ymPlaquetteTorque β_g (R t) (loops p) e) * star (R t e) else 0) =
          ∑ p : P, ∑ e : E, if src e = i then R t e * ymPlaquetteTorque β_g (R t) (loops p) e * star (R t e) else 0 := by
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun e _ => ?_
        by_cases hs : src e = i
        · simp [hs, Finset.mul_sum, Finset.sum_mul]
        · simp [hs]
      have h2 : (∑ e : E, if dst e = i then ∑ p : P, ymPlaquetteTorque β_g (R t) (loops p) e else 0) =
          ∑ p : P, ∑ e : E, if dst e = i then ymPlaquetteTorque β_g (R t) (loops p) e else 0 := by
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun e _ => ?_
        by_cases hd : dst e = i <;> simp [hd]
      rw [h1, h2, ← Finset.sum_sub_distrib]
      exact Finset.sum_eq_zero fun p _ =>
        ymPlaquetteTorque_gauss_cancel src dst β_g (R t) hR_unit (loops p) (v₀ p) (hclosed p) i
    -- Now verify exact matter-bond Gauss cancellation at source `src e = i` and target `dst e = i`!
    have hmatter_src : ∀ e : E, src e = i →
        U t i * ((2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e))) * star (U t i) +
        R t e * ((-2 * K e) • quatIm (U t (dst e) * star (U t (src e)) * R t e)) * star (R t e) = 0 := by
      intro e hse
      subst hse
      have huu : U t (src e) * star (U t (src e)) = 1 :=
        quat_mul_star_eq_one (hU_unit (src e))
      have hrr : R t e * star (R t e) = 1 :=
        quat_mul_star_eq_one (hR_unit e)
      simp only [mul_smul_comm, smul_mul_assoc]
      rw [quatIm_conj_unit (U t (src e)) _ (hU_unit (src e)),
        quatIm_conj_unit (R t e) _ (hR_unit e)]
      have h1 : U t (src e) * (star (U t (src e)) * R t e * U t (dst e)) * star (U t (src e)) =
          R t e * U t (dst e) * star (U t (src e)) := by
        calc U t (src e) * (star (U t (src e)) * R t e * U t (dst e)) * star (U t (src e))
            = (U t (src e) * star (U t (src e))) * R t e * U t (dst e) * star (U t (src e)) := by
              simp only [mul_assoc]
          _ = R t e * U t (dst e) * star (U t (src e)) := by rw [huu, one_mul]
      have h2 : R t e * (U t (dst e) * star (U t (src e)) * R t e) * star (R t e) =
          R t e * U t (dst e) * star (U t (src e)) := by
        calc R t e * (U t (dst e) * star (U t (src e)) * R t e) * star (R t e)
            = R t e * U t (dst e) * star (U t (src e)) * (R t e * star (R t e)) := by
              simp only [mul_assoc]
          _ = R t e * U t (dst e) * star (U t (src e)) := by rw [hrr, mul_one]
      rw [h1, h2]
      have hneg : (-2 * K e) = -(2 * K e) := by ring
      rw [hneg, neg_smul, add_neg_cancel]
    have hmatter_dst : ∀ e : E, dst e = i →
        -(U t i * ((2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e))) * star (U t i)) -
        ((-2 * K e) • quatIm (U t (dst e) * star (U t (src e)) * R t e)) = 0 := by
      intro e hde
      subst hde
      have hvv : U t (dst e) * star (U t (dst e)) = 1 :=
        quat_mul_star_eq_one (hU_unit (dst e))
      simp only [mul_smul_comm, smul_mul_assoc]
      rw [quatIm_conj_unit (U t (dst e)) _ (hU_unit (dst e))]
      have h1 : U t (dst e) * (star (U t (src e)) * R t e * U t (dst e)) * star (U t (dst e)) =
          U t (dst e) * star (U t (src e)) * R t e := by
        calc U t (dst e) * (star (U t (src e)) * R t e * U t (dst e)) * star (U t (dst e))
            = U t (dst e) * star (U t (src e)) * R t e * (U t (dst e) * star (U t (dst e))) := by
              simp only [mul_assoc]
          _ = U t (dst e) * star (U t (src e)) * R t e := by rw [hvv, mul_one]
      rw [h1]
      have hneg : (-2 * K e) = -(2 * K e) := by ring
      rw [hneg, neg_smul, sub_neg_eq_add, neg_add_cancel]
    -- Expand `U_i * (∑_src - ∑_dst) * U_i^*` and recombine all three zero sums!
    have hsplit_U : U t i * ((∑ e : E, if src e = i then (2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e)) else 0) -
        (∑ e : E, if dst e = i then (2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e)) else 0)) * star (U t i) =
        (∑ e : E, if src e = i then U t i * ((2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e))) * star (U t i) else 0) -
        (∑ e : E, if dst e = i then U t i * ((2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e))) * star (U t i) else 0) := by
      rw [mul_sub, sub_mul, Finset.mul_sum, Finset.sum_mul, Finset.mul_sum, Finset.sum_mul]
      congr 1 <;> refine Finset.sum_congr rfl fun e _ => by split_ifs <;> simp
    have hsplit_Rout : (∑ e : E, if src e = i then R t e *
          ((-2 * K e) • quatIm (U t (dst e) * star (U t (src e)) * R t e) +
           ∑ p : P, ymPlaquetteTorque β_g (R t) (loops p) e) * star (R t e) else 0) =
        (∑ e : E, if src e = i then R t e * ((-2 * K e) • quatIm (U t (dst e) * star (U t (src e)) * R t e)) * star (R t e) else 0) +
        (∑ e : E, if src e = i then R t e * (∑ p : P, ymPlaquetteTorque β_g (R t) (loops p) e) * star (R t e) else 0) := by
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun e _ => by split_ifs <;> simp [mul_add, add_mul]
    have hsplit_Rin : (∑ e : E, if dst e = i then
          ((-2 * K e) • quatIm (U t (dst e) * star (U t (src e)) * R t e) +
           ∑ p : P, ymPlaquetteTorque β_g (R t) (loops p) e) else 0) =
        (∑ e : E, if dst e = i then (-2 * K e) • quatIm (U t (dst e) * star (U t (src e)) * R t e) else 0) +
        (∑ e : E, if dst e = i then ∑ p : P, ymPlaquetteTorque β_g (R t) (loops p) e else 0) := by
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun e _ => by split_ifs <;> simp
    have hsrc_zero : (∑ e : E, if src e = i then U t i * ((2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e))) * star (U t i) else 0) +
        (∑ e : E, if src e = i then R t e * ((-2 * K e) • quatIm (U t (dst e) * star (U t (src e)) * R t e)) * star (R t e) else 0) = 0 := by
      rw [← Finset.sum_add_distrib]
      exact Finset.sum_eq_zero fun e _ => by
        by_cases hs : src e = i
        · rw [if_pos hs, if_pos hs]; exact hmatter_src e hs
        · rw [if_neg hs, if_neg hs, add_zero]
    have hdst_zero : -(∑ e : E, if dst e = i then U t i * ((2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e))) * star (U t i) else 0) -
        (∑ e : E, if dst e = i then (-2 * K e) • quatIm (U t (dst e) * star (U t (src e)) * R t e) else 0) = 0 := by
      rw [← Finset.sum_neg_distrib, ← Finset.sum_sub_distrib]
      exact Finset.sum_eq_zero fun e _ => by
        by_cases hd : dst e = i
        · rw [if_pos hd, if_pos hd]; exact hmatter_dst e hd
        · rw [if_neg hd, if_neg hd, neg_zero, sub_self]
    rw [hsplit_U, hsplit_Rout, hsplit_Rin]
    -- Combine the three zero sums cleanly via `abel`
    have hall :
        ((∑ e : E, if src e = i then U t i * ((2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e))) * star (U t i) else 0) -
         (∑ e : E, if dst e = i then U t i * ((2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e))) * star (U t i) else 0) +
         ((∑ e : E, if src e = i then R t e * ((-2 * K e) • quatIm (U t (dst e) * star (U t (src e)) * R t e)) * star (R t e) else 0) +
          (∑ e : E, if src e = i then R t e * (∑ p : P, ymPlaquetteTorque β_g (R t) (loops p) e) * star (R t e) else 0))) -
        ((∑ e : E, if dst e = i then (-2 * K e) • quatIm (U t (dst e) * star (U t (src e)) * R t e) else 0) +
         (∑ e : E, if dst e = i then ∑ p : P, ymPlaquetteTorque β_g (R t) (loops p) e else 0)) =
        ((∑ e : E, if src e = i then U t i * ((2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e))) * star (U t i) else 0) +
         (∑ e : E, if src e = i then R t e * ((-2 * K e) • quatIm (U t (dst e) * star (U t (src e)) * R t e)) * star (R t e) else 0)) +
        (-(∑ e : E, if dst e = i then U t i * ((2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e))) * star (U t i) else 0) -
         (∑ e : E, if dst e = i then (-2 * K e) • quatIm (U t (dst e) * star (U t (src e)) * R t e) else 0)) +
        ((∑ e : E, if src e = i then R t e * (∑ p : P, ymPlaquetteTorque β_g (R t) (loops p) e) * star (R t e) else 0) -
         (∑ e : E, if dst e = i then ∑ p : P, ymPlaquetteTorque β_g (R t) (loops p) e else 0)) := by abel
    rw [hall, hsrc_zero, hdst_zero, hYM_zero]; simp
  -- Exact total Hamiltonian conservation `HasDerivAt H_tot 0 t`!
  have hH_deriv :
      HasDerivAt (fun u => su2GaugeEngineHamiltonian src dst I_U I_R β_g K loops (U u) (Ω u) (R u) (E_f u)) 0 t := by
    have hd_kinU : HasDerivAt (fun u => (1 / 2 : ℝ) * I_U * ∑ i : V, quatDot (Ω u i) (Ω u i))
        (∑ i : V, quatDot (Ω t i)
          ((∑ e : E, if src e = i then (2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e)) else 0) -
           (∑ e : E, if dst e = i then (2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e)) else 0))) t := by
      have heq : (fun u => (1 / 2 : ℝ) * I_U * ∑ i : V, quatDot (Ω u i) (Ω u i)) =
          fun u => ∑ i : V, (1 / 2 : ℝ) * I_U * quatDot (Ω u i) (Ω u i) := by
        funext u; rw [Finset.mul_sum]
      rw [heq]
      exact HasDerivAt.fun_sum fun i _ => (hU_kin i).2.2
    have hd_kinR : HasDerivAt (fun u => (1 / 2 : ℝ) * I_R * ∑ e : E, quatDot (E_f u e) (E_f u e))
        (∑ e : E, quatDot (E_f t e)
          ((-2 * K e) • quatIm (U t (dst e) * star (U t (src e)) * R t e) +
           ∑ p : P, ymPlaquetteTorque β_g (R t) (loops p) e)) t := by
      have heq : (fun u => (1 / 2 : ℝ) * I_R * ∑ e : E, quatDot (E_f u e) (E_f u e)) =
          fun u => ∑ e : E, (1 / 2 : ℝ) * I_R * quatDot (E_f u e) (E_f u e) := by
        funext u; rw [Finset.mul_sum]
      rw [heq]
      exact HasDerivAt.fun_sum fun e _ => (hR_kin e).2.2
    -- Derivative of matter bond potential `-4 ∑ K_e (U_{src e}^* R_e U_{dst e}).re`
    have hd_bond : ∀ e : E,
        HasDerivAt (fun u => (star (U u (src e)) * R u e * U u (dst e)).re)
          ((1 / 2 : ℝ) * (quatDot (Ω t (src e)) (quatIm (star (U t (src e)) * R t e * U t (dst e))) -
                          quatDot (Ω t (dst e)) (quatIm (star (U t (src e)) * R t e * U t (dst e))) -
                          quatDot (E_f t e) (quatIm (U t (dst e) * star (U t (src e)) * R t e)))) t := by
      intro e
      have hUs := hasDerivAt_quat_star (hU_ode (src e))
      have hprod := hasDerivAt_quat_mul (hasDerivAt_quat_mul hUs (hR_ode e)) (hU_ode (dst e))
      have hre := hasDerivAt_quat_re hprod
      refine hre.congr_deriv ?_
      have hΩs : star (Ω t (src e)) = -(Ω t (src e)) := by ext <;> simp [hΩ_pure (src e)]
      rw [quat_star_smul, star_mul, hΩs]
      simp only [add_mul, neg_mul, smul_mul_assoc, mul_smul_comm, Quaternion.re_add,
        Quaternion.re_neg, Quaternion.re_smul, smul_eq_mul]
      have ht1 : (Ω t (src e) * (star (U t (src e)) * R t e * U t (dst e))).re =
          -quatDot (Ω t (src e)) (quatIm (star (U t (src e)) * R t e * U t (dst e))) :=
        (quat_mul_re_pureIm _ _ (hΩ_pure (src e))).1
      have ht2 : ((star (U t (src e)) * R t e * U t (dst e)) * Ω t (dst e)).re =
          -quatDot (Ω t (dst e)) (quatIm (star (U t (src e)) * R t e * U t (dst e))) :=
        (quat_mul_re_pureIm _ _ (hΩ_pure (dst e))).2
      have ht3 : (star (U t (src e)) * (R t e * E_f t e) * U t (dst e)).re =
          -quatDot (E_f t e) (quatIm (U t (dst e) * star (U t (src e)) * R t e)) := by
        have hc := quat_cyclic_re (star (U t (src e)) * R t e) (E_f t e) (U t (dst e))
        have h1 : (star (U t (src e)) * (R t e * E_f t e) * U t (dst e)).re =
            (U t (dst e) * star (U t (src e)) * R t e * E_f t e).re := by
          simpa only [mul_assoc] using hc
        rw [h1, (quat_mul_re_pureIm _ _ (hE_pure e)).2]
      have ht1' : (Ω t (src e) * star (U t (src e)) * R t e * U t (dst e)).re =
          -quatDot (Ω t (src e)) (quatIm (star (U t (src e)) * R t e * U t (dst e))) := by
        simpa only [mul_assoc] using ht1
      have ht2' : (star (U t (src e)) * R t e * (U t (dst e) * Ω t (dst e))).re =
          -quatDot (Ω t (dst e)) (quatIm (star (U t (src e)) * R t e * U t (dst e))) := by
        simpa only [mul_assoc] using ht2
      rw [ht1', ht2', ht3]; ring
    have hd_potM : HasDerivAt (fun u => 4 * ∑ e : E, K e * (star (U u (src e)) * R u e * U u (dst e)).re)
        (∑ e : E, (2 * K e) *
          (quatDot (Ω t (src e)) (quatIm (star (U t (src e)) * R t e * U t (dst e))) -
           quatDot (Ω t (dst e)) (quatIm (star (U t (src e)) * R t e * U t (dst e))) -
           quatDot (E_f t e) (quatIm (U t (dst e) * star (U t (src e)) * R t e)))) t := by
      have hd := (HasDerivAt.fun_sum (u := (Finset.univ : Finset E)) fun e _ => (hd_bond e).const_mul (K e)).const_mul 4
      refine hd.congr_deriv ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun e _ => by ring
    have hd_potYM : HasDerivAt (fun u => 4 * β_g * ∑ p : P, (qWilsonPath (R u) (loops p)).re)
        (∑ e : E, quatDot (E_f t e) (∑ p : P, ymPlaquetteTorque β_g (R t) (loops p) e)) t := by
      have hd := (HasDerivAt.fun_sum (u := (Finset.univ : Finset P)) fun p _ =>
        qWilsonPath_re_hasDerivAt R E_f t hR_ode hE_pure (loops p)).const_mul (4 * β_g)
      refine hd.congr_deriv ?_
      simp_rw [quatDot_sum, ymPlaquetteTorque, quatDot_sum]
      rw [Finset.mul_sum, Finset.sum_comm]
      refine Finset.sum_congr rfl fun e _ => ?_
      simp_rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun p _ => ?_
      refine Finset.sum_congr rfl fun k _ => ?_
      split_ifs <;> simp [quatDot] <;> ring
    unfold su2GaugeEngineHamiltonian
    refine (((hd_kinU.add hd_kinR).sub hd_potM).sub hd_potYM).congr_deriv ?_
    have hdot_add : ∀ (a b c : ℍ), quatDot a (b + c) = quatDot a b + quatDot a c := fun a b c => by
      simp [quatDot]; ring
    have hdot_sub : ∀ (a b c : ℍ), quatDot a (b - c) = quatDot a b - quatDot a c := fun a b c => by
      simp [quatDot]; ring
    have hdot_smul : ∀ (c : ℝ) (a b : ℍ), quatDot a (c • b) = c * quatDot a b := fun c a b => by
      simp [quatDot]; ring
    have hU_eq : (∑ i : V, quatDot (Ω t i)
          ((∑ e : E, if src e = i then (2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e)) else 0) -
           (∑ e : E, if dst e = i then (2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e)) else 0))) =
        ∑ e : E, (2 * K e) *
          (quatDot (Ω t (src e)) (quatIm (star (U t (src e)) * R t e * U t (dst e))) -
           quatDot (Ω t (dst e)) (quatIm (star (U t (src e)) * R t e * U t (dst e)))) := by
      simp_rw [hdot_sub, quatDot_sum]
      rw [Finset.sum_sub_distrib, Finset.sum_comm]
      conv_lhs => arg 2; rw [Finset.sum_comm]
      rw [← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun e _ => ?_
      have hs : (∑ i : V, quatDot (Ω t i) (if src e = i then (2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e)) else 0)) =
          (2 * K e) * quatDot (Ω t (src e)) (quatIm (star (U t (src e)) * R t e * U t (dst e))) := by
        have h1 : ∀ i : V, quatDot (Ω t i) (if src e = i then (2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e)) else 0) =
            if src e = i then (2 * K e) * quatDot (Ω t i) (quatIm (star (U t (src e)) * R t e * U t (dst e))) else 0 := by
          intro i; split_ifs
          · simp [quatDot]; ring
          · simp [quatDot]
        simp_rw [h1]; simp
      have hd : (∑ i : V, quatDot (Ω t i) (if dst e = i then (2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e)) else 0)) =
          (2 * K e) * quatDot (Ω t (dst e)) (quatIm (star (U t (src e)) * R t e * U t (dst e))) := by
        have h1 : ∀ i : V, quatDot (Ω t i) (if dst e = i then (2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e)) else 0) =
            if dst e = i then (2 * K e) * quatDot (Ω t i) (quatIm (star (U t (src e)) * R t e * U t (dst e))) else 0 := by
          intro i; split_ifs
          · simp [quatDot]; ring
          · simp [quatDot]
        simp_rw [h1]; simp
      rw [hs, hd]; ring
    have hR_eq : (∑ e : E, quatDot (E_f t e)
          ((-2 * K e) • quatIm (U t (dst e) * star (U t (src e)) * R t e) +
           ∑ p : P, ymPlaquetteTorque β_g (R t) (loops p) e)) =
        (∑ e : E, (-2 * K e) * quatDot (E_f t e) (quatIm (U t (dst e) * star (U t (src e)) * R t e))) +
        (∑ e : E, quatDot (E_f t e) (∑ p : P, ymPlaquetteTorque β_g (R t) (loops p) e)) := by
      simp_rw [hdot_add, hdot_smul, Finset.sum_add_distrib]
    rw [hU_eq, hR_eq]
    have hcomb : (∑ e : E, (2 * K e) *
          (quatDot (Ω t (src e)) (quatIm (star (U t (src e)) * R t e * U t (dst e))) -
           quatDot (Ω t (dst e)) (quatIm (star (U t (src e)) * R t e * U t (dst e))))) +
        (∑ e : E, (-2 * K e) * quatDot (E_f t e) (quatIm (U t (dst e) * star (U t (src e)) * R t e))) =
        ∑ e : E, (2 * K e) *
          (quatDot (Ω t (src e)) (quatIm (star (U t (src e)) * R t e * U t (dst e))) -
           quatDot (Ω t (dst e)) (quatIm (star (U t (src e)) * R t e * U t (dst e))) -
           quatDot (E_f t e) (quatIm (U t (dst e) * star (U t (src e)) * R t e))) := by
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun e _ => by ring
    linarith [hcomb]
  exact ⟨hU_norm, hR_norm, hgauss, hH_deriv⟩

private lemma quat_star_mul_eq_one {u : ℍ} (hu : Quaternion.normSq u = 1) : star u * u = 1 := by
  ext <;> simp [Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]
  · simp [Quaternion.normSq_def'] at hu; linarith
  · ring
  · ring
  · ring

/-- Unit-quaternion `toSU2` embedding from `normSq q = 1` into `SU2`. -/
def toSU2 (q : ℍ) (hq : Quaternion.normSq q = 1) : SU2 :=
  ⟨Quaternion.toMatrixℂ q, Quaternion.toMatrixℂ_mem_specialUnitaryGroup hq⟩

private lemma toMatrixℂ_star_eq_conjTranspose (q : ℍ) :
    Quaternion.toMatrixℂ (star q) = (Quaternion.toMatrixℂ q)ᴴ := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    (simp [Quaternion.toMatrixℂ_apply, Quaternion.toMatrixℂFun, Matrix.conjTranspose_apply];
     apply Complex.ext <;> simp)

private lemma toMatrixℂ_trace_re (q : ℍ) :
    (Quaternion.toMatrixℂ q).trace.re = 2 * q.re := by
  simp [Matrix.trace, Fin.sum_univ_two, Quaternion.toMatrixℂ_apply, Quaternion.toMatrixℂFun]
  ring

/-- **Exact Part 1a ↔ Part 1b Holonomy & Potential-Scaling Bridge:**
1. Under `toSU2`, `wilsonPath` equals `Quaternion.toMatrixℂ ∘ qWilsonPath` identically;
2. The potential terms of `su2GaugeEngineHamiltonian` equal exactly
   `2 * covariantMatterEnergy + 2 * wilsonYMAction - 4 * β_g * |P|`! -/
theorem wilsonPath_and_hamiltonian_part1a_bridge {V E P : Type*} [Fintype V] [Fintype E] [Fintype P]
    (src dst : E → V) (I_U I_R β_g : ℝ) (K : E → ℝ) (loops : P → List (E × Bool))
    (U Ω : V → ℍ) (R E_f : E → ℍ)
    (hU : ∀ i, Quaternion.normSq (U i) = 1) (hR : ∀ e, Quaternion.normSq (R e) = 1) :
    (∀ steps : List (E × Bool),
      (wilsonPath (fun e => toSU2 (R e) (hR e)) steps).1 =
        Quaternion.toMatrixℂ (qWilsonPath R steps)) ∧
    su2GaugeEngineHamiltonian src dst I_U I_R β_g K loops U Ω R E_f =
      (1 / 2) * I_U * (∑ i : V, quatDot (Ω i) (Ω i)) +
      (1 / 2) * I_R * (∑ e : E, quatDot (E_f e) (E_f e)) +
      2 * covariantMatterEnergy K src dst (fun e => toSU2 (R e) (hR e)) (fun i => toSU2 (U i) (hU i)) +
      2 * wilsonYMAction β_g (fun e => toSU2 (R e) (hR e)) loops -
      4 * β_g * (Fintype.card P : ℝ) := by
  have hsu2_inv : ∀ u : SU2, (u⁻¹).1 = u.1ᴴ := by
    intro u
    have hmul : (u⁻¹).1 * u.1 = 1 := congrArg Subtype.val (inv_mul_cancel u)
    have hunit : u.1 * u.1ᴴ = 1 := (Matrix.mem_unitaryGroup_iff.mp u.2.1)
    calc (u⁻¹).1 = (u⁻¹).1 * (u.1 * u.1ᴴ) := by rw [hunit, Matrix.mul_one]
      _ = ((u⁻¹).1 * u.1) * u.1ᴴ := by rw [Matrix.mul_assoc]
      _ = u.1ᴴ := by rw [hmul, Matrix.one_mul]
  have hpath : ∀ steps : List (E × Bool),
      (wilsonPath (fun e => toSU2 (R e) (hR e)) steps).1 =
        Quaternion.toMatrixℂ (qWilsonPath R steps) := by
    intro steps
    induction steps with
    | nil =>
      change (1 : Matrix (Fin 2) (Fin 2) ℂ) = Quaternion.toMatrixℂ 1
      ext i j; fin_cases i <;> fin_cases j <;>
        (simp [Quaternion.toMatrixℂ_apply, Quaternion.toMatrixℂFun]; apply Complex.ext <;> simp)
    | cons s rest ih =>
      change (orientedLink (fun e => toSU2 (R e) (hR e)) s.1 s.2).1 *
        (wilsonPath (fun e => toSU2 (R e) (hR e)) rest).1 =
        Quaternion.toMatrixℂ (qOrientedLink R s.1 s.2 * qWilsonPath R rest)
      rw [map_mul, ih]
      congr 1
      cases s.2
      · simp only [orientedLink, qOrientedLink, Bool.false_eq_true, ↓reduceIte]
        rw [hsu2_inv (toSU2 (R s.1) (hR s.1))]
        exact (toMatrixℂ_star_eq_conjTranspose (R s.1)).symm
      · rfl
  refine ⟨hpath, ?_⟩
  unfold su2GaugeEngineHamiltonian covariantMatterEnergy wilsonYMAction wilsonPlaquetteEnergy
  have hM : ∀ e : E, (((toSU2 (U (src e)) (hU (src e))).1)ᴴ * (toSU2 (R e) (hR e)).1 *
      (toSU2 (U (dst e)) (hU (dst e))).1).trace.re =
      2 * (star (U (src e)) * R e * U (dst e)).re := by
    intro e
    change ((Quaternion.toMatrixℂ (U (src e)))ᴴ * Quaternion.toMatrixℂ (R e) *
      Quaternion.toMatrixℂ (U (dst e))).trace.re = _
    rw [← toMatrixℂ_star_eq_conjTranspose, ← map_mul, ← map_mul, toMatrixℂ_trace_re]
  have hYM : ∀ p : P, (wilsonPath (fun e => toSU2 (R e) (hR e)) (loops p)).1.trace.re =
      2 * (qWilsonPath R (loops p)).re := by
    intro p; rw [hpath (loops p), toMatrixℂ_trace_re]
  simp_rw [hM, hYM]
  have hsumM : ∑ e : E, K e * (2 * (star (U (src e)) * R e * U (dst e)).re) =
      2 * ∑ e : E, K e * (star (U (src e)) * R e * U (dst e)).re := by
    rw [Finset.mul_sum]; refine Finset.sum_congr rfl fun e _ => by ring
  have hsumYM : ∑ p : P, (2 - 2 * (qWilsonPath R (loops p)).re) =
      2 * (Fintype.card P : ℝ) - 2 * ∑ p : P, (qWilsonPath R (loops p)).re := by
    rw [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, nsmul_eq_mul, ← Finset.mul_sum]
    ring
  rw [hsumM, hsumYM]; ring

/-- Local unit-quaternion `SU(2)^V` gauge transformations for Part 1b:
`U'_i = g_i U_i`, `Ω'_i = Ω_i`, `R'_e = g_{src e} R_e g_{dst e}^*`, `E'_e = g_{dst e} E_e g_{dst e}^*`. -/
def qGaugeSite {V : Type*} (g U : V → ℍ) : V → ℍ := fun i => g i * U i
def qGaugeLink {V E : Type*} (src dst : E → V) (g : V → ℍ) (R : E → ℍ) : E → ℍ :=
  fun e => g (src e) * R e * star (g (dst e))
def qGaugeElectric {V E : Type*} (dst : E → V) (g : V → ℍ) (E_f : E → ℍ) : E → ℍ :=
  fun e => g (dst e) * E_f e * star (g (dst e))

/-- **Exact Local `SU(2)^V` Adjoint Gauge Covariance of `nonAbelianGaussGen` & Gauge Invariance of
`su2GaugeEngineHamiltonian`:**
Under any local unit-quaternion gauge transformation `g : V → ℍ` (`normSq (g i) = 1`):
1. `nonAbelianGaussGen ... U' Ω R' E' i = g i * nonAbelianGaussGen ... U Ω R E_f i * star (g i)`
   (so the Gauss constraint `G_i = 0` is strictly locally gauge-invariant!);
2. `su2GaugeEngineHamiltonian ... U' Ω R' E' = su2GaugeEngineHamiltonian ... U Ω R E_f`. -/
theorem nonAbelianGaussGen_gauge_covariant_and_hamiltonian_invariant
    {V E P : Type*} [Fintype V] [Fintype E] [Fintype P] [DecidableEq V]
    (src dst : E → V) (I_U I_R β_g : ℝ) (K : E → ℝ)
    (loops : P → List (E × Bool)) (v₀ : P → V)
    (hclosed : ∀ p : P, IsValidPath src dst (v₀ p) (v₀ p) (loops p))
    (g : V → ℍ) (hg : ∀ i, Quaternion.normSq (g i) = 1)
    (U Ω : V → ℍ) (R E_f : E → ℍ) :
    (∀ i : V, nonAbelianGaussGen src dst I_U I_R (qGaugeSite g U) Ω
        (qGaugeLink src dst g R) (qGaugeElectric dst g E_f) i =
      g i * nonAbelianGaussGen src dst I_U I_R U Ω R E_f i * star (g i)) ∧
    su2GaugeEngineHamiltonian src dst I_U I_R β_g K loops (qGaugeSite g U) Ω
        (qGaugeLink src dst g R) (qGaugeElectric dst g E_f) =
      su2GaugeEngineHamiltonian src dst I_U I_R β_g K loops U Ω R E_f := by
  have hg_mul : ∀ i, g i * star (g i) = 1 := fun i => quat_mul_star_eq_one (hg i)
  have hg_smul : ∀ i, star (g i) * g i = 1 := fun i => quat_star_mul_eq_one (hg i)
  have hgauss_cov : ∀ i : V, nonAbelianGaussGen src dst I_U I_R (qGaugeSite g U) Ω
        (qGaugeLink src dst g R) (qGaugeElectric dst g E_f) i =
      g i * nonAbelianGaussGen src dst I_U I_R U Ω R E_f i * star (g i) := by
    intro i
    unfold nonAbelianGaussGen qGaugeSite qGaugeLink qGaugeElectric
    have hU_term : g i * U i * Ω i * star (g i * U i) = g i * (U i * Ω i * star (U i)) * star (g i) := by
      rw [star_mul]; simp only [mul_assoc]
    have hOut_term : (∑ e : E, if src e = i then
          g (src e) * R e * star (g (dst e)) * (g (dst e) * E_f e * star (g (dst e))) *
            star (g (src e) * R e * star (g (dst e))) else 0) =
        g i * (∑ e : E, if src e = i then R e * E_f e * star (R e) else 0) * star (g i) := by
      rw [Finset.mul_sum, Finset.sum_mul]
      refine Finset.sum_congr rfl fun e _ => ?_
      by_cases hs : src e = i
      · rw [if_pos hs, if_pos hs, hs]
        rw [star_mul, star_mul, star_star]
        calc g i * R e * star (g (dst e)) * (g (dst e) * E_f e * star (g (dst e))) *
              (g (dst e) * (star (R e) * star (g i)))
            = g i * R e * (star (g (dst e)) * g (dst e)) * E_f e *
              (star (g (dst e)) * g (dst e)) * star (R e) * star (g i) := by simp only [mul_assoc]
          _ = g i * (R e * E_f e * star (R e)) * star (g i) := by
              rw [hg_smul (dst e), mul_one, mul_one]; simp only [mul_assoc]
      · rw [if_neg hs, if_neg hs]; simp
    have hIn_term : (∑ e : E, if dst e = i then g (dst e) * E_f e * star (g (dst e)) else 0) =
        g i * (∑ e : E, if dst e = i then E_f e else 0) * star (g i) := by
      rw [Finset.mul_sum, Finset.sum_mul]
      refine Finset.sum_congr rfl fun e _ => ?_
      by_cases hd : dst e = i
      · rw [if_pos hd, if_pos hd, hd]
      · rw [if_neg hd, if_neg hd]; simp
    rw [hU_term, hOut_term, hIn_term]
    simp only [mul_sub, sub_mul, mul_add, add_mul, mul_smul_comm, smul_mul_assoc]
  have hpath_cov : ∀ {v₁ v₂ : V} {steps : List (E × Bool)}, IsValidPath src dst v₁ v₂ steps →
      qWilsonPath (qGaugeLink src dst g R) steps = g v₁ * qWilsonPath R steps * star (g v₂) := by
    intro v₁ v₂ steps hp
    induction hp with
    | nil v => simp [qWilsonPath, hg_mul v]
    | @cons v₁ v₂ v₃ s rest hsrc hdst _ ih =>
      simp only [qWilsonPath]
      have hstep : qOrientedLink (qGaugeLink src dst g R) s.1 s.2 =
          g v₁ * qOrientedLink R s.1 s.2 * star (g v₂) := by
        cases hs : s.2
        · simp only [stepSrc, stepDst, hs, Bool.false_eq_true, ↓reduceIte] at hsrc hdst
          simp only [qOrientedLink, Bool.false_eq_true, ↓reduceIte, qGaugeLink,
            star_mul, star_star, hsrc, hdst, mul_assoc]
        · simp only [stepSrc, stepDst, hs, ↓reduceIte] at hsrc hdst
          simp only [qOrientedLink, ↓reduceIte, qGaugeLink, hsrc, hdst]
      rw [hstep, ih]
      calc g v₁ * qOrientedLink R s.1 s.2 * star (g v₂) * (g v₂ * qWilsonPath R rest * star (g v₃))
          = g v₁ * qOrientedLink R s.1 s.2 * (star (g v₂) * g v₂) * qWilsonPath R rest * star (g v₃) := by
              simp only [mul_assoc]
        _ = g v₁ * (qOrientedLink R s.1 s.2 * qWilsonPath R rest) * star (g v₃) := by
              rw [hg_smul v₂, mul_one]; simp only [mul_assoc]
  have hH_inv : su2GaugeEngineHamiltonian src dst I_U I_R β_g K loops (qGaugeSite g U) Ω
        (qGaugeLink src dst g R) (qGaugeElectric dst g E_f) =
      su2GaugeEngineHamiltonian src dst I_U I_R β_g K loops U Ω R E_f := by
    unfold su2GaugeEngineHamiltonian qGaugeSite qGaugeLink qGaugeElectric
    have hE_dot : ∀ e : E,
        quatDot (g (dst e) * E_f e * star (g (dst e))) (g (dst e) * E_f e * star (g (dst e))) =
          quatDot (E_f e) (E_f e) := by
      intro e
      have hdn : ∀ q : ℍ, quatDot q q = Quaternion.normSq q := fun q => by
        simp [quatDot, Quaternion.normSq_def']; ring
      rw [hdn, hdn, map_mul, map_mul, Quaternion.normSq_star, hg (dst e), one_mul, mul_one]
    have hM_inv : ∀ e : E,
        (star (g (src e) * U (src e)) * (g (src e) * R e * star (g (dst e))) *
          (g (dst e) * U (dst e))).re = (star (U (src e)) * R e * U (dst e)).re := by
      intro e
      rw [star_mul]
      have hsimp : star (U (src e)) * star (g (src e)) * (g (src e) * R e * star (g (dst e))) *
            (g (dst e) * U (dst e)) = star (U (src e)) * R e * U (dst e) := by
        calc star (U (src e)) * star (g (src e)) * (g (src e) * R e * star (g (dst e))) *
              (g (dst e) * U (dst e))
            = star (U (src e)) * (star (g (src e)) * g (src e)) * R e *
              (star (g (dst e)) * g (dst e)) * U (dst e) := by simp only [mul_assoc]
          _ = star (U (src e)) * R e * U (dst e) := by
              rw [hg_smul (src e), hg_smul (dst e), mul_one, mul_one]
      rw [hsimp]
    have hYM_inv : ∀ p : P, (qWilsonPath (qGaugeLink src dst g R) (loops p)).re =
        (qWilsonPath R (loops p)).re := by
      intro p
      rw [hpath_cov (hclosed p), quat_cyclic_re]
      have h1 : star (g (v₀ p)) * g (v₀ p) * qWilsonPath R (loops p) = qWilsonPath R (loops p) := by
        rw [hg_smul (v₀ p), one_mul]
      rw [h1]
    simp_rw [hE_dot, hM_inv]
    have hYM_sum : (∑ p : P, (qWilsonPath (fun e => g (src e) * R e * star (g (dst e))) (loops p)).re) =
        ∑ p : P, (qWilsonPath R (loops p)).re :=
      Finset.sum_congr rfl fun p _ => hYM_inv p
    rw [hYM_sum]
  exact ⟨hgauss_cov, hH_inv⟩

/-- **Concrete Non-Vacuity Global Analytic Solution Witness for Part 1b
(`su2_gauge_engine_energy_and_gauss_conservation`):**
On a 2-site, 2-bond, 1-plaquette closed loop (`K ≡ 1, β_g = 1, I_U = 1, I_R = 1`), the precessing
geodesic `U₀ = 1, U₁(t) = q(t) = cos(t/2) + sin(t/2) k, R₀(t) = q(t)^*, R₁(t) = q(t), Ω₀ = 0, Ω₁ = k,
E₀ = -k, E₁ = k` satisfies ALL 8 hypotheses of `su2_gauge_engine_energy_and_gauss_conservation` for
EVERY `t : ℝ`, with nontrivial nonzero conserved Hamiltonian `H(t) = -21/2` and nonzero conserved
non-Abelian Gauss generators `G₀(t) = -2k ≠ 0` and `G₁(t) = 3k ≠ 0`! -/
theorem su2_gauge_engine_ode_witness :
    let src : Fin 2 → Fin 2 := fun e => if e = 0 then 0 else 1
    let dst : Fin 2 → Fin 2 := fun e => if e = 0 then 1 else 0
    let loops : Fin 1 → List (Fin 2 × Bool) := fun _ => [(0, true), (1, true)]
    let v₀ : Fin 1 → Fin 2 := fun _ => 0
    let K : Fin 2 → ℝ := fun _ => 1
    let q : ℝ → ℍ := fun t => ⟨Real.cos (t / 2), 0, 0, Real.sin (t / 2)⟩
    let k_q : ℍ := ⟨0, 0, 0, 1⟩
    let U : ℝ → Fin 2 → ℍ := fun t i => if i = 0 then 1 else q t
    let Ω : ℝ → Fin 2 → ℍ := fun _ i => if i = 0 then 0 else k_q
    let R : ℝ → Fin 2 → ℍ := fun t e => if e = 0 then star (q t) else q t
    let E_f : ℝ → Fin 2 → ℍ := fun _ e => if e = 0 then -k_q else k_q
    (∀ p : Fin 1, IsValidPath src dst (v₀ p) (v₀ p) (loops p)) ∧
    (∀ t : ℝ,
      (∀ i, Quaternion.normSq (U t i) = 1) ∧
      (∀ e, Quaternion.normSq (R t e) = 1) ∧
      (∀ i, (Ω t i).re = 0) ∧
      (∀ e, (E_f t e).re = 0) ∧
      (∀ i, HasDerivAt (fun u => U u i) ((1 / 2 : ℝ) • (U t i * Ω t i)) t) ∧
      (∀ e, HasDerivAt (fun u => R u e) ((1 / 2 : ℝ) • (R t e * E_f t e)) t) ∧
      (∀ i, HasDerivAt (fun u => (1 : ℝ) • Ω u i)
        ((∑ e : Fin 2, if src e = i then (2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e)) else 0) -
         (∑ e : Fin 2, if dst e = i then (2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e)) else 0)) t) ∧
      (∀ e, HasDerivAt (fun u => (1 : ℝ) • E_f u e)
        ((-2 * K e) • quatIm (U t (dst e) * star (U t (src e)) * R t e) +
         ∑ p : Fin 1, ymPlaquetteTorque 1 (R t) (loops p) e) t) ∧
      su2GaugeEngineHamiltonian src dst 1 1 1 K loops (U t) (Ω t) (R t) (E_f t) = -(21 / 2 : ℝ) ∧
      nonAbelianGaussGen src dst 1 1 (U t) (Ω t) (R t) (E_f t) 0 = (-2 : ℝ) • k_q ∧
      nonAbelianGaussGen src dst 1 1 (U t) (Ω t) (R t) (E_f t) 1 = (3 : ℝ) • k_q ∧
      nonAbelianGaussGen src dst 1 1 (U t) (Ω t) (R t) (E_f t) 0 ≠ 0 ∧
      nonAbelianGaussGen src dst 1 1 (U t) (Ω t) (R t) (E_f t) 1 ≠ 0) := by
  dsimp only
  let q : ℝ → ℍ := fun t => ⟨Real.cos (t / 2), 0, 0, Real.sin (t / 2)⟩
  let k_q : ℍ := ⟨0, 0, 0, 1⟩
  have hq_norm : ∀ t : ℝ, Quaternion.normSq (q t) = 1 := fun t => by
    simp [q, Quaternion.normSq_def', Real.cos_sq_add_sin_sq]
  have hq_mul_star : ∀ t : ℝ, q t * star (q t) = 1 := fun t => quat_mul_star_eq_one (hq_norm t)
  have hq_star_mul : ∀ t : ℝ, star (q t) * q t = 1 := fun t => quat_star_mul_eq_one (hq_norm t)
  have hq_deriv : ∀ t : ℝ, HasDerivAt q ((1 / 2 : ℝ) • (q t * k_q)) t := by
    intro t
    have hq_eq : q = fun u => (Real.cos (u / 2)) • (1 : ℍ) + (Real.sin (u / 2)) • k_q := by
      funext u; ext <;> simp [q, k_q]
    rw [hq_eq]
    have hcos : HasDerivAt (fun u => Real.cos (u / 2)) (-Real.sin (t / 2) * (1 / 2)) t := by
      simpa using ((hasDerivAt_id t).div_const (2 : ℝ)).cos
    have hsin : HasDerivAt (fun u => Real.sin (u / 2)) (Real.cos (t / 2) * (1 / 2)) t := by
      simpa using ((hasDerivAt_id t).div_const (2 : ℝ)).sin
    refine ((hcos.smul_const (1 : ℍ)).add (hsin.smul_const k_q)).congr_deriv ?_
    ext <;> simp [k_q, Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul] <;> ring
  have hq_star_deriv : ∀ t : ℝ, HasDerivAt (fun u => star (q u)) ((1 / 2 : ℝ) • (star (q t) * (-k_q))) t := by
    intro t
    refine (hasDerivAt_quat_star (hq_deriv t)).congr_deriv ?_
    ext <;> simp [q, k_q, Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]
  refine ⟨fun _ => ?_, fun t => ?_⟩
  · refine IsValidPath.cons (v₁ := 1) rfl rfl ?_
    exact IsValidPath.cons (v₁ := 0) (by decide) (by decide) (IsValidPath.nil 0)
  · have hcs := Real.cos_sq_add_sin_sq (t / 2)
    have hG0 : nonAbelianGaussGen (fun e : Fin 2 => if e = 0 then (0 : Fin 2) else 1)
        (fun e : Fin 2 => if e = 0 then (1 : Fin 2) else 0) 1 1
        (fun i => if i = 0 then 1 else q t) (fun i => if i = 0 then 0 else k_q)
        (fun e => if e = 0 then star (q t) else q t) (fun e => if e = 0 then -k_q else k_q) 0 =
        (-2 : ℝ) • k_q := by
      unfold nonAbelianGaussGen
      simp only [Fin.sum_univ_two, Fin.isValue, ↓reduceIte, one_ne_zero,
        mul_zero, zero_mul, smul_zero, zero_add, add_zero, one_smul]
      ext <;> simp [q, k_q, Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul] <;>
        nlinarith [hcs]
    have hG1 : nonAbelianGaussGen (fun e : Fin 2 => if e = 0 then (0 : Fin 2) else 1)
        (fun e : Fin 2 => if e = 0 then (1 : Fin 2) else 0) 1 1
        (fun i => if i = 0 then 1 else q t) (fun i => if i = 0 then 0 else k_q)
        (fun e => if e = 0 then star (q t) else q t) (fun e => if e = 0 then -k_q else k_q) 1 =
        (3 : ℝ) • k_q := by
      unfold nonAbelianGaussGen
      simp only [Fin.sum_univ_two, Fin.isValue, ↓reduceIte, one_ne_zero, zero_ne_one,
        add_zero, zero_add, one_smul]
      ext <;> simp [q, k_q, Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul] <;>
        nlinarith [hcs]
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, hG0, hG1, ?_, ?_⟩
    · intro i; fin_cases i <;> simp [Quaternion.normSq_def', Real.cos_sq_add_sin_sq]
    · intro e; fin_cases e <;> simp [Quaternion.normSq_def', Real.cos_sq_add_sin_sq]
    · intro i; fin_cases i <;> simp
    · intro e; fin_cases e <;> simp
    · intro i; fin_cases i
      · simpa using hasDerivAt_const t (1 : ℍ)
      · simpa using hq_deriv t
    · intro e; fin_cases e
      · simpa using hq_star_deriv t
      · simpa using hq_deriv t
    · intro i
      have hzero_rhs :
          (∑ e : Fin 2, if (if e = 0 then (0 : Fin 2) else 1) = i then
            (2 * (1 : ℝ)) • quatIm (star (if (if e = 0 then (0 : Fin 2) else 1) = 0 then 1 else q t) *
              (if e = 0 then star (q t) else q t) *
              (if (if e = 0 then (1 : Fin 2) else 0) = 0 then 1 else q t)) else 0) -
          (∑ e : Fin 2, if (if e = 0 then (1 : Fin 2) else 0) = i then
            (2 * (1 : ℝ)) • quatIm (star (if (if e = 0 then (0 : Fin 2) else 1) = 0 then 1 else q t) *
              (if e = 0 then star (q t) else q t) *
              (if (if e = 0 then (1 : Fin 2) else 0) = 0 then 1 else q t)) else 0) = 0 := by
        fin_cases i <;> simp [Fin.sum_univ_two, hq_star_mul t, quatIm]
      rw [hzero_rhs]
      exact hasDerivAt_const t _
    · intro e
      have hzero_rhs :
          ((-2 * (1 : ℝ)) • quatIm ((if (if e = 0 then (1 : Fin 2) else 0) = 0 then 1 else q t) *
            star (if (if e = 0 then (0 : Fin 2) else 1) = 0 then 1 else q t) *
            (if e = 0 then star (q t) else q t)) +
           ∑ p : Fin 1, ymPlaquetteTorque 1 (fun e' => if e' = 0 then star (q t) else q t)
            [(0, true), (1, true)] e) = 0 := by
        fin_cases e <;>
          (simp [Fin.sum_univ_two, ymPlaquetteTorque, qLoopStaple,
            qWilsonPath, qOrientedLink, hq_mul_star t, hq_star_mul t, quatIm];
           ext <;> simp <;> ring)
      rw [hzero_rhs]
      exact hasDerivAt_const t _
    · unfold su2GaugeEngineHamiltonian
      simp [Fin.sum_univ_two, qWilsonPath, qOrientedLink, quatDot]
      nlinarith [hcs]
    · intro h0
      rw [hG0] at h0
      have hk := congrArg QuaternionAlgebra.imK h0
      simp [k_q] at hk
    · intro h0
      rw [hG1] at h0
      have hk := congrArg QuaternionAlgebra.imK h0
      simp [k_q] at hk

/-- **Master Packaged Theorem 1 (Module 40 — Independent-Link `SU(2)` Lattice Yang–Mills Wilson
Action, Local Gauge Invariance, `SpineSU2` Bridge, 6-Bond Cyclic Plaquette Curvature Witness, &
Exact Continuous-Time Non-Abelian Gauss's Law in the Undamped Fixed-Coupling Limit):** -/
theorem lattice_yang_mills_wilson_action_and_gauss_law :
    -- (1a) Independent-link SU(2) Wilson loops, local gauge invariance, SpineSU2 bridge & 6-bond witness
    ((∀ (W : SU2), 0 ≤ wilsonPlaquetteEnergy W ∧ wilsonPlaquetteEnergy W ≤ 4 ∧
        (wilsonPlaquetteEnergy W = 0 ↔ W = 1)) ∧
     (∀ (V E P : Type) [Fintype E] [Fintype P] (src dst : E → V) (K : E → ℝ) (β_g : ℝ)
        (g : V → SU2) (R : E → SU2) (U : V → SU2) (loops : P → List (E × Bool)) (v₀ : P → V),
        (∀ p : P, IsValidPath src dst (v₀ p) (v₀ p) (loops p)) →
        wilsonYMAction β_g (gaugeTransformLink src dst g R) loops = wilsonYMAction β_g R loops ∧
        covariantMatterEnergy K src dst (gaugeTransformLink src dst g R) (gaugeTransformSite g U) =
          covariantMatterEnergy K src dst R U ∧
        wilsonYMAction β_g (pureGaugeLink src dst g) loops = 0) ∧
     (∀ (n : ℕ) (K : Foundation.Rung0.Coupling (Fin n)) (s : Foundation.Rung0.SpineSU2.SU2State n),
        covariantMatterEnergy
          (fun p : Fin n × Fin n => Foundation.Rung0.Spine.Kr K p.1 p.2 * ((s p.1).amp : ℝ) * ((s p.2).amp : ℝ))
          Prod.fst Prod.snd (fun _ => 1) (fun i => (s i).frame) =
        Foundation.Rung0.SpineSU2.su2Energy K s) ∧
     (let src : Fin 6 → Fin 6 := id
      let dst : Fin 6 → Fin 6 := fun i => ⟨(i.1 + 1) % 6, Nat.mod_lt _ (by omega)⟩
      IsValidPath src dst 0 0 hexCycleSteps ∧
      (wilsonPath hexLinkWitness hexCycleSteps).1 = -(1 : Matrix (Fin 2) (Fin 2) ℂ) ∧
      wilsonPath hexLinkWitness hexCycleSteps ≠ 1 ∧
      wilsonPlaquetteEnergy (wilsonPath hexLinkWitness hexCycleSteps) = 4)) ∧
    -- (1b) Part 1a↔1b potential bridge, local gauge covariance of Gauss's law, Euler-Poincare conservation & ODE witness
    ((∀ (V E P : Type) [Fintype V] [Fintype E] [Fintype P] [DecidableEq V]
        (src dst : E → V) (I_U I_R β_g : ℝ) (K : E → ℝ)
        (loops : P → List (E × Bool)) (v₀ : P → V),
        (∀ p : P, IsValidPath src dst (v₀ p) (v₀ p) (loops p)) →
        ∀ (g : V → ℍ), (∀ i, Quaternion.normSq (g i) = 1) →
        ∀ (U Ω : V → ℍ) (R E_f : E → ℍ),
        (∀ i : V, nonAbelianGaussGen src dst I_U I_R (qGaugeSite g U) Ω
            (qGaugeLink src dst g R) (qGaugeElectric dst g E_f) i =
          g i * nonAbelianGaussGen src dst I_U I_R U Ω R E_f i * star (g i)) ∧
        su2GaugeEngineHamiltonian src dst I_U I_R β_g K loops (qGaugeSite g U) Ω
            (qGaugeLink src dst g R) (qGaugeElectric dst g E_f) =
          su2GaugeEngineHamiltonian src dst I_U I_R β_g K loops U Ω R E_f) ∧
     (∀ (V E P : Type) [Fintype V] [Fintype E] [Fintype P]
        (src dst : E → V) (I_U I_R β_g : ℝ) (K : E → ℝ) (loops : P → List (E × Bool))
        (U Ω : V → ℍ) (R E_f : E → ℍ)
        (hU : ∀ i, Quaternion.normSq (U i) = 1) (hR : ∀ e, Quaternion.normSq (R e) = 1),
        su2GaugeEngineHamiltonian src dst I_U I_R β_g K loops U Ω R E_f =
          (1 / 2) * I_U * (∑ i : V, quatDot (Ω i) (Ω i)) +
          (1 / 2) * I_R * (∑ e : E, quatDot (E_f e) (E_f e)) +
          2 * covariantMatterEnergy K src dst (fun e => toSU2 (R e) (hR e)) (fun i => toSU2 (U i) (hU i)) +
          2 * wilsonYMAction β_g (fun e => toSU2 (R e) (hR e)) loops -
          4 * β_g * (Fintype.card P : ℝ)) ∧
     (∀ (V E P : Type) [Fintype V] [Fintype E] [Fintype P] [DecidableEq V] [DecidableEq E]
        (src dst : E → V) (I_U I_R β_g : ℝ) (K : E → ℝ)
        (loops : P → List (E × Bool)) (v₀ : P → V),
        (∀ p : P, IsValidPath src dst (v₀ p) (v₀ p) (loops p)) →
        ∀ (U Ω : ℝ → V → ℍ) (R E_f : ℝ → E → ℍ) (t : ℝ),
        (∀ i, Quaternion.normSq (U t i) = 1) →
        (∀ e, Quaternion.normSq (R t e) = 1) →
        (∀ i, (Ω t i).re = 0) →
        (∀ e, (E_f t e).re = 0) →
        (∀ i, HasDerivAt (fun u => U u i) ((1 / 2 : ℝ) • (U t i * Ω t i)) t) →
        (∀ e, HasDerivAt (fun u => R u e) ((1 / 2 : ℝ) • (R t e * E_f t e)) t) →
        (∀ i, HasDerivAt (fun u => I_U • Ω u i)
          ((∑ e : E, if src e = i then (2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e)) else 0) -
           (∑ e : E, if dst e = i then (2 * K e) • quatIm (star (U t (src e)) * R t e * U t (dst e)) else 0)) t) →
        (∀ e, HasDerivAt (fun u => I_R • E_f u e)
          ((-2 * K e) • quatIm (U t (dst e) * star (U t (src e)) * R t e) +
           ∑ p : P, ymPlaquetteTorque β_g (R t) (loops p) e) t) →
        (∀ i : V, HasDerivAt (fun u => Quaternion.normSq (U u i)) 0 t) ∧
        (∀ e : E, HasDerivAt (fun u => Quaternion.normSq (R u e)) 0 t) ∧
        (∀ i : V, HasDerivAt (fun u => nonAbelianGaussGen src dst I_U I_R (U u) (Ω u) (R u) (E_f u) i) 0 t) ∧
        HasDerivAt (fun u => su2GaugeEngineHamiltonian src dst I_U I_R β_g K loops (U u) (Ω u) (R u) (E_f u)) 0 t)) := by
  refine ⟨⟨wilsonPlaquetteEnergy_bounds_and_eq_zero_iff, ?_,
    fun _ K s => covariantMatterEnergy_eq_spine_su2Energy K s,
    chair_hexagon_nonabelian_curvature_witness⟩,
    ⟨fun _ _ _ _ _ _ _ src dst I_U I_R β_g K loops v₀ hclosed g hg U Ω R E_f =>
        nonAbelianGaussGen_gauge_covariant_and_hamiltonian_invariant src dst I_U I_R β_g K loops v₀ hclosed g hg U Ω R E_f,
     fun _ _ _ _ _ _ src dst I_U I_R β_g K loops U Ω R E_f hU hR =>
        (wilsonPath_and_hamiltonian_part1a_bridge src dst I_U I_R β_g K loops U Ω R E_f hU hR).2,
     fun _ _ _ _ _ _ _ _ src dst I_U I_R β_g K loops v₀ hclosed U Ω R E_f t =>
        su2_gauge_engine_energy_and_gauss_conservation src dst I_U I_R β_g K loops v₀ hclosed U Ω R E_f t⟩⟩
  · intro V E P _ _ src dst K β_g g R U loops v₀ hclosed
    have hinv := lattice_ym_and_matter_local_gauge_invariance src dst K β_g g R U loops v₀ hclosed
    have hpure : wilsonYMAction β_g (pureGaugeLink src dst g) loops = 0 := by
      unfold wilsonYMAction
      have hsum : ∑ p : P, wilsonPlaquetteEnergy (wilsonPath (pureGaugeLink src dst g) (loops p)) = 0 := by
        refine Finset.sum_eq_zero fun p _ => ?_
        rw [wilsonPath_pureGauge src dst g (hclosed p), mul_inv_cancel]
        exact (wilsonPlaquetteEnergy_bounds_and_eq_zero_iff 1).2.2.mpr rfl
      rw [hsum, mul_zero]
    exact ⟨hinv.1, hinv.2, hpure⟩

end LatticeYangMillsAndGaussLaw

/-! ## Part 2: Osterwalder–Schrader Reflection Positivity, Peter–Weyl `ℂ² ⊗ ℂ²` Singlet Bridge & Entanglement -/

section OSReflectionPositivityAndEntanglement

/-- Mode-decomposed Osterwalder–Schrader reflection-positive transfer kernel
`Z(x, y) = ∑_α λ_α f̄_α(x) f_α(y)` (`λ_α ≥ 0`). -/
def osKernel {Ω κ : Type*} [Fintype κ] (lam : κ → ℝ) (f : κ → Ω → ℂ) : Matrix Ω Ω ℂ :=
  Matrix.of fun x y => ∑ α : κ, (lam α : ℂ) * star (f α x) * f α y

/-- Osterwalder–Schrader sesquilinear inner form `⟨F, G⟩_OS = ∑_{x,y} F̄(x) Z(x, y) G(y)`. -/
def osForm {Ω : Type*} [Fintype Ω] (Z : Matrix Ω Ω ℂ) (F G : Ω → ℂ) : ℂ :=
  dotProduct (star F) (Z *ᵥ G)

private lemma osKernel_posSemidef_and_reflection_pos {Ω κ : Type*} [Fintype Ω] [Fintype κ]
    (lam : κ → ℝ) (hlam : ∀ α, 0 ≤ lam α) (f : κ → Ω → ℂ) :
    (osKernel lam f).PosSemidef ∧
    ∀ F : Ω → ℂ, (osForm (osKernel lam f) F F).im = 0 ∧ 0 ≤ (osForm (osKernel lam f) F F).re := by
  have hquad : ∀ F : Ω → ℂ, osForm (osKernel lam f) F F =
      ∑ α : κ, (lam α : ℂ) * ((Complex.normSq (∑ y : Ω, f α y * F y) : ℝ) : ℂ) := by
    intro F
    unfold osForm osKernel
    simp only [dotProduct, Matrix.mulVec, Matrix.of_apply, Pi.star_apply, Finset.mul_sum,
      Finset.sum_mul]
    calc ∑ x : Ω, ∑ y : Ω, ∑ α : κ, star (F x) * ((lam α : ℂ) * star (f α x) * f α y * F y)
        = ∑ x : Ω, ∑ α : κ, ∑ y : Ω, (lam α : ℂ) * (star (F x) * star (f α x)) * (f α y * F y) := by
          refine Finset.sum_congr rfl fun x _ => ?_
          rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun α _ => Finset.sum_congr rfl fun y _ => by ring
      _ = ∑ α : κ, ∑ x : Ω, ∑ y : Ω, (lam α : ℂ) * (star (F x) * star (f α x)) * (f α y * F y) :=
          Finset.sum_comm
      _ = ∑ α : κ, (lam α : ℂ) * ((∑ x : Ω, star (F x) * star (f α x)) * (∑ y : Ω, f α y * F y)) := by
          refine Finset.sum_congr rfl fun α _ => ?_
          rw [Finset.sum_mul, Finset.mul_sum]
          refine Finset.sum_congr rfl fun x _ => ?_
          rw [Finset.mul_sum, Finset.mul_sum]
          refine Finset.sum_congr rfl fun y _ => by ring
      _ = ∑ α : κ, (lam α : ℂ) * ((Complex.normSq (∑ y : Ω, f α y * F y) : ℝ) : ℂ) := by
          refine Finset.sum_congr rfl fun α _ => ?_
          congr 1
          have hstar_sum : (∑ x : Ω, star (F x) * star (f α x)) =
              starRingEnd ℂ (∑ y : Ω, f α y * F y) := by
            rw [map_sum]
            refine Finset.sum_congr rfl fun x _ => by simp [mul_comm]
          rw [hstar_sum, mul_comm, Complex.mul_conj]
  have hherm : (osKernel lam f).IsHermitian := by
    ext x y
    simp only [Matrix.conjTranspose_apply, osKernel, Matrix.of_apply, star_sum, star_mul',
      Complex.star_def, Complex.conj_ofReal, starRingEnd_self_apply]
    refine Finset.sum_congr rfl fun α _ => by ring
  have hpos : ∀ F : Ω → ℂ, (osForm (osKernel lam f) F F).im = 0 ∧ 0 ≤ (osForm (osKernel lam f) F F).re := by
    intro F
    rw [hquad F]
    constructor
    · rw [Complex.im_sum]
      exact Finset.sum_eq_zero fun α _ => by simp [← Complex.ofReal_mul]
    · rw [Complex.re_sum]
      refine Finset.sum_nonneg fun α _ => ?_
      rw [← Complex.ofReal_mul, Complex.ofReal_re]
      exact mul_nonneg (hlam α) (Complex.normSq_nonneg _)
  refine ⟨Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hherm fun F => ?_, hpos⟩
  have hp := hpos F
  change 0 ≤ osForm (osKernel lam f) F F
  rw [Complex.le_def]
  exact ⟨hp.2, hp.1.symm⟩

/-- **Osterwalder–Schrader Reflection Positivity & Two-Site Kronecker Tensor Factorization:**
1. Every mode-expanded kernel `Z = osKernel lam f` (`lam ≥ 0`) is Hermitian, `PosSemidef`, and
   yields reflection positivity `(osForm Z F F).im = 0 ∧ 0 ≤ (osForm Z F F).re`;
2. On a two-site product configuration space `Ω₁ × Ω₂`, the product transfer kernel
   `Z₁ ⊗ₖ Z₂` (`Matrix.kroneckerMap (· * ·) Z₁ Z₂`) is `PosSemidef` and factorizes on product
   functionals `F₁ ⊗ F₂` as `osForm (Z₁ ⊗ₖ Z₂) (F₁ ⊗ F₂) (G₁ ⊗ G₂) = osForm Z₁ F₁ G₁ * osForm Z₂ F₂ G₂`. -/
theorem os_reflection_positivity_and_tensor_factorization
    {Ω₁ Ω₂ κ₁ κ₂ : Type*} [Fintype Ω₁] [Fintype Ω₂] [Fintype κ₁] [Fintype κ₂]
    (lam₁ : κ₁ → ℝ) (hlam₁ : ∀ α, 0 ≤ lam₁ α) (f₁ : κ₁ → Ω₁ → ℂ)
    (lam₂ : κ₂ → ℝ) (hlam₂ : ∀ β, 0 ≤ lam₂ β) (f₂ : κ₂ → Ω₂ → ℂ) :
    let Z₁ := osKernel lam₁ f₁
    let Z₂ := osKernel lam₂ f₂
    let Z₁₂ := Matrix.kroneckerMap (· * ·) Z₁ Z₂
    Z₁.PosSemidef ∧
    (∀ F : Ω₁ → ℂ, (osForm Z₁ F F).im = 0 ∧ 0 ≤ (osForm Z₁ F F).re) ∧
    Z₁₂.PosSemidef ∧
    (∀ (F₁ G₁ : Ω₁ → ℂ) (F₂ G₂ : Ω₂ → ℂ),
      osForm Z₁₂ (fun p => F₁ p.1 * F₂ p.2) (fun p => G₁ p.1 * G₂ p.2) =
        osForm Z₁ F₁ G₁ * osForm Z₂ F₂ G₂) := by
  dsimp only
  have h1 := osKernel_posSemidef_and_reflection_pos lam₁ hlam₁ f₁
  have hZ12_eq : Matrix.kroneckerMap (· * ·) (osKernel lam₁ f₁) (osKernel lam₂ f₂) =
      osKernel (fun p : κ₁ × κ₂ => lam₁ p.1 * lam₂ p.2)
        (fun (p : κ₁ × κ₂) (q : Ω₁ × Ω₂) => f₁ p.1 q.1 * f₂ p.2 q.2) := by
    ext ⟨x₁, x₂⟩ ⟨y₁, y₂⟩
    simp only [Matrix.kroneckerMap_apply, osKernel, Matrix.of_apply, Fintype.sum_prod_type,
      Finset.sum_mul, Finset.mul_sum, star_mul', Complex.ofReal_mul]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun α _ => Finset.sum_congr rfl fun β _ => by ring
  have h12 := (osKernel_posSemidef_and_reflection_pos (fun p : κ₁ × κ₂ => lam₁ p.1 * lam₂ p.2)
    (fun p => mul_nonneg (hlam₁ p.1) (hlam₂ p.2))
    (fun (p : κ₁ × κ₂) (q : Ω₁ × Ω₂) => f₁ p.1 q.1 * f₂ p.2 q.2)).1
  rw [← hZ12_eq] at h12
  have hfact : ∀ (F₁ G₁ : Ω₁ → ℂ) (F₂ G₂ : Ω₂ → ℂ),
      osForm (Matrix.kroneckerMap (· * ·) (osKernel lam₁ f₁) (osKernel lam₂ f₂))
        (fun p => F₁ p.1 * F₂ p.2) (fun p => G₁ p.1 * G₂ p.2) =
      osForm (osKernel lam₁ f₁) F₁ G₁ * osForm (osKernel lam₂ f₂) F₂ G₂ := by
    intro F₁ G₁ F₂ G₂
    unfold osForm
    simp only [dotProduct, Matrix.mulVec, Matrix.kroneckerMap_apply, Pi.star_apply,
      Fintype.sum_prod_type, star_mul']
    conv_lhs => simp only [Finset.mul_sum]
    conv_rhs => arg 1; simp only [Finset.mul_sum]
    conv_rhs => arg 2; simp only [Finset.mul_sum]
    calc ∑ x₁ : Ω₁, ∑ x₂ : Ω₂, ∑ y₁ : Ω₁, ∑ y₂ : Ω₂,
            star (F₁ x₁) * star (F₂ x₂) * ((osKernel lam₁ f₁ x₁ y₁ * osKernel lam₂ f₂ x₂ y₂) * (G₁ y₁ * G₂ y₂))
        = ∑ x₁ : Ω₁, ∑ y₁ : Ω₁, ∑ x₂ : Ω₂, ∑ y₂ : Ω₂,
            (star (F₁ x₁) * (osKernel lam₁ f₁ x₁ y₁ * G₁ y₁)) *
            (star (F₂ x₂) * (osKernel lam₂ f₂ x₂ y₂ * G₂ y₂)) := by
          refine Finset.sum_congr rfl fun x₁ _ => ?_
          rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun y₁ _ => Finset.sum_congr rfl fun x₂ _ =>
            Finset.sum_congr rfl fun y₂ _ => by ring
      _ = (∑ x₁ : Ω₁, ∑ y₁ : Ω₁, star (F₁ x₁) * (osKernel lam₁ f₁ x₁ y₁ * G₁ y₁)) *
          (∑ x₂ : Ω₂, ∑ y₂ : Ω₂, star (F₂ x₂) * (osKernel lam₂ f₂ x₂ y₂ * G₂ y₂)) := by
          symm
          rw [Finset.sum_mul]
          refine Finset.sum_congr rfl fun x₁ _ => ?_
          rw [Finset.sum_mul]
          refine Finset.sum_congr rfl fun y₁ _ => ?_
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl fun x₂ _ => ?_
          rw [Finset.mul_sum]
  exact ⟨h1.1, h1.2, h12, hfact⟩

/-! ### Part 2b: Explicit Two-Site Peter–Weyl Spin-½ Bridge (`Q₈ ⊂ SU(2)` 1-Design → Module 36 `bellSinglet`) -/

/-- The 8 elements of the quaternion group `Q₈ = {±1, ±i, ±j, ±k} ⊂ unitary ℍ ≅ SU(2)`. -/
def q8Elem : Fin 8 → ℍ
  | 0 => ⟨1, 0, 0, 0⟩
  | 1 => ⟨-1, 0, 0, 0⟩
  | 2 => ⟨0, 1, 0, 0⟩
  | 3 => ⟨0, -1, 0, 0⟩
  | 4 => ⟨0, 0, 1, 0⟩
  | 5 => ⟨0, 0, -1, 0⟩
  | 6 => ⟨0, 0, 0, 1⟩
  | 7 => ⟨0, 0, 0, -1⟩

/-- Fundamental `SU(2)` representation on `Q₈ ⊂ SU(2)`. -/
def q8SU2 (g : Fin 8) : SU2 :=
  ⟨Quaternion.toMatrixℂ (q8Elem g), Quaternion.toMatrixℂ_mem_specialUnitaryGroup (by
    fin_cases g <;> simp [q8Elem, Quaternion.normSq_def'])⟩

/-- **Exact Finite Peter–Weyl / Schur Orthogonality on `Q₈ ⊂ SU(2)` (Unitary 1-Design):**
`(1 / 8) ∑_{g : Fin 8} star (U(g) a b) * U(g) c d = (1 / 2) δ_{ac} δ_{bd}`. -/
theorem q8_peter_weyl_orthogonality (a b c d : Fin 2) :
    ((1 / 8 : ℝ) : ℂ) * ∑ g : Fin 8, star ((q8SU2 g).1 a b) * (q8SU2 g).1 c d =
      if a = c ∧ b = d then ((1 / 2 : ℝ) : ℂ) else 0 := by
  fin_cases a <;> fin_cases b <;> fin_cases c <;> fin_cases d <;>
    (simp [Fin.sum_univ_eight, q8SU2, q8Elem, Quaternion.toMatrixℂ_apply, Quaternion.toMatrixℂFun];
     apply Complex.ext <;> simp <;> norm_num)

/-- Globally left-`SU(2)`-invariant two-site spin-½ singlet wavefunction on `SU(2) × SU(2)` with
standard Peter–Weyl `L²`-orthonormal scaling `√2` (so its `Q₈ × Q₈` probability norm squared is `1`):
`Ψ_sing(U₁, U₂) = √2 (U₁_{00} U₂_{10} - U₁_{10} U₂_{00}) = (1 / √2) (φ_0(U₁) φ_1(U₂) - φ_1(U₁) φ_0(U₂))`
where `φ_a(U) = √2 U_{a0}`. Note: without a link variable `R₁₂`, this is globally left-`SU(2)`-invariant
under `(U₁, U₂) ↦ (h U₁, h U₂)` (and NOT locally `SU(2) × SU(2)` gauge-invariant). -/
def bondSingletSU2 (U₁ U₂ : SU2) : ℂ :=
  (Real.sqrt 2 : ℂ) * (U₁.1 0 0 * U₂.1 1 0 - U₁.1 1 0 * U₂.1 0 0)

/-- Locally `SU(2) × SU(2)` gauge-invariant link-dressed spin-½ bond singlet wavefunction:
`Ψ_cov(R₁₂, U₁, U₂) = bondSingletSU2 U₁ (R₁₂ * U₂)` (reducing to `bondSingletSU2 U₁ U₂` at `R₁₂ = 1`). -/
def covariantBondSingletSU2 (R₁₂ U₁ U₂ : SU2) : ℂ :=
  bondSingletSU2 U₁ (R₁₂ * U₂)

/-- **Exact Global Left-`SU(2)` Invariance of `bondSingletSU2` & Exact Local `SU(2) × SU(2)` Gauge
Invariance of `covariantBondSingletSU2`:** -/
theorem bondSingletSU2_and_covariant_invariance :
    (∀ h U₁ U₂ : SU2, bondSingletSU2 (h * U₁) (h * U₂) = bondSingletSU2 U₁ U₂) ∧
    (∀ g₁ g₂ R₁₂ U₁ U₂ : SU2,
      covariantBondSingletSU2 (g₁ * R₁₂ * g₂⁻¹) (g₁ * U₁) (g₂ * U₂) =
        covariantBondSingletSU2 R₁₂ U₁ U₂) := by
  have hglob : ∀ h U₁ U₂ : SU2, bondSingletSU2 (h * U₁) (h * U₂) = bondSingletSU2 U₁ U₂ := by
    intro h U₁ U₂
    unfold bondSingletSU2
    have hdet : h.1 0 0 * h.1 1 1 - h.1 0 1 * h.1 1 0 = 1 := by
      have hd := (Matrix.mem_specialUnitaryGroup_iff.mp h.2).2
      simpa [Matrix.det_fin_two] using hd
    congr 1
    simp only [MulMemClass.coe_mul, Matrix.mul_apply, Fin.sum_univ_two]
    linear_combination (U₁.1 0 0 * U₂.1 1 0 - U₁.1 1 0 * U₂.1 0 0) * hdet
  refine ⟨hglob, fun g₁ g₂ R₁₂ U₁ U₂ => ?_⟩
  unfold covariantBondSingletSU2
  have hmul : g₁ * R₁₂ * g₂⁻¹ * (g₂ * U₂) = g₁ * (R₁₂ * U₂) := by group
  rw [hmul, hglob]

/-- Restriction of the unit-norm globally left-`SU(2)`-invariant spin-½ singlet wavefunction to `Q₈ × Q₈`. -/
def bondSingletFn (g₁ g₂ : Fin 8) : ℂ :=
  bondSingletSU2 (q8SU2 g₁) (q8SU2 g₂)

/-- Isometric two-site Peter–Weyl projection from `L²(Q₈ × Q₈)` (uniform probability measure `1/64`)
into `ℂ² ⊗ ℂ²` (`Fin 2 × Fin 2 → ℂ`) in the orthonormal Peter–Weyl basis `φ_a(g) = √2 U_{a0}(g)`:
`(PW Ψ)(a, b) = (1 / 64) ∑_{g₁, g₂} star (φ_a(g₁) φ_b(g₂)) * Ψ(g₁, g₂)
              = (2 / 64) ∑_{g₁, g₂} star (U_{a0}(g₁) U_{b0}(g₂)) * Ψ(g₁, g₂)`. -/
def peterWeylProj2 (Ψ : Fin 8 → Fin 8 → ℂ) : Fin 2 × Fin 2 → ℂ := fun p =>
  ((2 / 64 : ℝ) : ℂ) * ∑ g₁ : Fin 8, ∑ g₂ : Fin 8,
    star ((q8SU2 g₁).1 p.1 0 * (q8SU2 g₂).1 p.2 0) * Ψ g₁ g₂

/-- Single-site spin-½ OS transfer kernel on `Q₈` directly instantiating Part 2a's `osKernel` with
`lam _ = 1 / 64` and modes `f a g = star (√2 * U_{a0}(g))`. -/
def q8SpinHalfOSKernel : Matrix (Fin 8) (Fin 8) ℂ :=
  osKernel (fun _ : Fin 2 => (1 / 64 : ℝ)) (fun a g => star ((Real.sqrt 2 : ℂ) * (q8SU2 g).1 a 0))

/-- **Exact OS-to-Peter–Weyl Hilbert-Space Isometry & `L²(Q₈ × Q₈)` Unit Norm:**
1. The two-site Kronecker OS form `osForm (q8SpinHalfOSKernel ⊗ₖ q8SpinHalfOSKernel)` coincides
   identically with the `ℂ² ⊗ ℂ²` inner product of `peterWeylProj2` for EVERY `Ψ₁, Ψ₂`;
2. `bondSingletFn` has exact probability `L²(Q₈ × Q₈)` norm squared `= 1`, matching `‖bellSinglet‖² = 1`! -/
theorem q8_osForm_eq_peterWeyl_inner_and_unit_norm :
    (∀ Ψ₁ Ψ₂ : Fin 8 → Fin 8 → ℂ,
      osForm (Matrix.kroneckerMap (· * ·) q8SpinHalfOSKernel q8SpinHalfOSKernel)
        (fun p => Ψ₁ p.1 p.2) (fun p => Ψ₂ p.1 p.2) =
      dotProduct (star (peterWeylProj2 Ψ₁)) (peterWeylProj2 Ψ₂)) ∧
    (((1 / 64 : ℝ) : ℂ) * ∑ g₁ : Fin 8, ∑ g₂ : Fin 8,
      star (bondSingletFn g₁ g₂) * bondSingletFn g₁ g₂ = 1) := by
  have hsq2 : ((Real.sqrt 2 : ℝ) : ℂ) * ((Real.sqrt 2 : ℝ) : ℂ) = 2 := by
    rw [← Complex.ofReal_mul]; exact_mod_cast Real.mul_self_sqrt (by norm_num)
  have hZ_raw : ∀ x y : Fin 8, q8SpinHalfOSKernel x y =
      ((2 / 64 : ℝ) : ℂ) * ∑ a : Fin 2, (q8SU2 x).1 a 0 * star ((q8SU2 y).1 a 0) := by
    intro x y
    unfold q8SpinHalfOSKernel osKernel
    simp only [Matrix.of_apply, star_mul', Complex.star_def, Complex.conj_ofReal, starRingEnd_self_apply]
    have hcoeff : ((1 / 64 : ℝ) : ℂ) * ((Real.sqrt 2 : ℝ) : ℂ) * ((Real.sqrt 2 : ℝ) : ℂ) =
        ((2 / 64 : ℝ) : ℂ) := by
      rw [mul_assoc, hsq2]; push_cast; norm_num
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [← hcoeff]; ring
  have hZ12_raw : ∀ x y : Fin 8 × Fin 8,
      Matrix.kroneckerMap (· * ·) q8SpinHalfOSKernel q8SpinHalfOSKernel x y =
      ∑ p : Fin 2 × Fin 2,
        (((2 / 64 : ℝ) : ℂ) * ((q8SU2 x.1).1 p.1 0 * (q8SU2 x.2).1 p.2 0)) *
        (((2 / 64 : ℝ) : ℂ) * star ((q8SU2 y.1).1 p.1 0 * (q8SU2 y.2).1 p.2 0)) := by
    intro x y
    rw [Matrix.kroneckerMap_apply, hZ_raw x.1 y.1, hZ_raw x.2 y.2, Fintype.sum_prod_type]
    rw [Finset.mul_sum, Finset.mul_sum, Finset.sum_mul]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun b _ => ?_
    rw [star_mul']; ring
  have hiso : ∀ Ψ₁ Ψ₂ : Fin 8 → Fin 8 → ℂ,
      osForm (Matrix.kroneckerMap (· * ·) q8SpinHalfOSKernel q8SpinHalfOSKernel)
        (fun p => Ψ₁ p.1 p.2) (fun p => Ψ₂ p.1 p.2) =
      dotProduct (star (peterWeylProj2 Ψ₁)) (peterWeylProj2 Ψ₂) := by
    intro Ψ₁ Ψ₂
    let Φ : Fin 2 × Fin 2 → Fin 8 × Fin 8 → ℂ :=
      fun p x => ((2 / 64 : ℝ) : ℂ) * ((q8SU2 x.1).1 p.1 0 * (q8SU2 x.2).1 p.2 0)
    have hZ12_Φ : ∀ x y : Fin 8 × Fin 8,
        Matrix.kroneckerMap (· * ·) q8SpinHalfOSKernel q8SpinHalfOSKernel x y =
        ∑ p : Fin 2 × Fin 2, Φ p x * star (Φ p y) := by
      intro x y
      rw [hZ12_raw x y]
      refine Finset.sum_congr rfl fun p _ => ?_
      simp only [Φ, star_mul', Complex.star_def, Complex.conj_ofReal]
    have hPW_Φ : ∀ (Ψ : Fin 8 → Fin 8 → ℂ) (p : Fin 2 × Fin 2),
        peterWeylProj2 Ψ p = ∑ x : Fin 8 × Fin 8, star (Φ p x) * Ψ x.1 x.2 := by
      intro Ψ p
      unfold peterWeylProj2
      rw [Fintype.sum_prod_type, Finset.mul_sum]
      refine Finset.sum_congr rfl fun g₁ _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun g₂ _ => ?_
      simp only [Φ, star_mul', Complex.star_def, Complex.conj_ofReal]; ring
    have hstar_PW : ∀ (Ψ : Fin 8 → Fin 8 → ℂ) (p : Fin 2 × Fin 2),
        star (peterWeylProj2 Ψ p) = ∑ x : Fin 8 × Fin 8, star (Ψ x.1 x.2) * Φ p x := by
      intro Ψ p
      rw [hPW_Φ Ψ p, star_sum]
      refine Finset.sum_congr rfl fun x _ => by rw [star_mul', star_star, mul_comm]
    unfold osForm
    simp only [dotProduct, Matrix.mulVec, hZ12_Φ, Pi.star_apply]
    simp_rw [hstar_PW, hPW_Φ]
    calc ∑ x : Fin 8 × Fin 8, star (Ψ₁ x.1 x.2) *
            ∑ y : Fin 8 × Fin 8, (∑ p : Fin 2 × Fin 2, Φ p x * star (Φ p y)) * Ψ₂ y.1 y.2
        = ∑ x : Fin 8 × Fin 8, ∑ y : Fin 8 × Fin 8, ∑ p : Fin 2 × Fin 2,
            (star (Ψ₁ x.1 x.2) * Φ p x) * (star (Φ p y) * Ψ₂ y.1 y.2) := by
          refine Finset.sum_congr rfl fun x _ => ?_
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl fun y _ => ?_
          rw [Finset.sum_mul, Finset.mul_sum]
          refine Finset.sum_congr rfl fun p _ => by ring
      _ = ∑ x : Fin 8 × Fin 8, ∑ p : Fin 2 × Fin 2, ∑ y : Fin 8 × Fin 8,
            (star (Ψ₁ x.1 x.2) * Φ p x) * (star (Φ p y) * Ψ₂ y.1 y.2) :=
          Finset.sum_congr rfl fun x _ => Finset.sum_comm
      _ = ∑ p : Fin 2 × Fin 2, ∑ x : Fin 8 × Fin 8, ∑ y : Fin 8 × Fin 8,
            (star (Ψ₁ x.1 x.2) * Φ p x) * (star (Φ p y) * Ψ₂ y.1 y.2) :=
          Finset.sum_comm
      _ = ∑ p : Fin 2 × Fin 2,
            (∑ x : Fin 8 × Fin 8, star (Ψ₁ x.1 x.2) * Φ p x) *
            (∑ y : Fin 8 × Fin 8, star (Φ p y) * Ψ₂ y.1 y.2) := by
          refine Finset.sum_congr rfl fun p _ => ?_
          rw [Finset.sum_mul]
          refine Finset.sum_congr rfl fun x _ => by rw [Finset.mul_sum]
  have hnorm : ((1 / 64 : ℝ) : ℂ) * ∑ g₁ : Fin 8, ∑ g₂ : Fin 8,
      star (bondSingletFn g₁ g₂) * bondSingletFn g₁ g₂ = 1 := by
    unfold bondSingletFn bondSingletSU2
    have hprod_sum : ∀ (A B : Fin 8 → ℂ),
        (((1 / 8 : ℝ) : ℂ) * ∑ g₁ : Fin 8, A g₁) * (((1 / 8 : ℝ) : ℂ) * ∑ g₂ : Fin 8, B g₂) =
        ((1 / 64 : ℝ) : ℂ) * ∑ g₁ : Fin 8, ∑ g₂ : Fin 8, A g₁ * B g₂ := by
      intro A B
      rw [Finset.mul_sum, Finset.mul_sum, Finset.sum_mul, Finset.mul_sum]
      refine Finset.sum_congr rfl fun g₁ _ => ?_
      rw [Finset.mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun g₂ _ => ?_
      have h64 : ((1 / 8 : ℝ) : ℂ) * ((1 / 8 : ℝ) : ℂ) = ((1 / 64 : ℝ) : ℂ) := by
        push_cast; norm_num
      rw [← h64]; ring
    have hexp : ((1 / 64 : ℝ) : ℂ) * ∑ g₁ : Fin 8, ∑ g₂ : Fin 8,
          star (((Real.sqrt 2 : ℝ) : ℂ) * ((q8SU2 g₁).1 0 0 * (q8SU2 g₂).1 1 0 - (q8SU2 g₁).1 1 0 * (q8SU2 g₂).1 0 0)) *
          (((Real.sqrt 2 : ℝ) : ℂ) * ((q8SU2 g₁).1 0 0 * (q8SU2 g₂).1 1 0 - (q8SU2 g₁).1 1 0 * (q8SU2 g₂).1 0 0)) =
        (2 : ℂ) * (
          (((1 / 8 : ℝ) : ℂ) * ∑ g₁ : Fin 8, star ((q8SU2 g₁).1 0 0) * (q8SU2 g₁).1 0 0) *
          (((1 / 8 : ℝ) : ℂ) * ∑ g₂ : Fin 8, star ((q8SU2 g₂).1 1 0) * (q8SU2 g₂).1 1 0) -
          (((1 / 8 : ℝ) : ℂ) * ∑ g₁ : Fin 8, star ((q8SU2 g₁).1 0 0) * (q8SU2 g₁).1 1 0) *
          (((1 / 8 : ℝ) : ℂ) * ∑ g₂ : Fin 8, star ((q8SU2 g₂).1 1 0) * (q8SU2 g₂).1 0 0) -
          (((1 / 8 : ℝ) : ℂ) * ∑ g₁ : Fin 8, star ((q8SU2 g₁).1 1 0) * (q8SU2 g₁).1 0 0) *
          (((1 / 8 : ℝ) : ℂ) * ∑ g₂ : Fin 8, star ((q8SU2 g₂).1 0 0) * (q8SU2 g₂).1 1 0) +
          (((1 / 8 : ℝ) : ℂ) * ∑ g₁ : Fin 8, star ((q8SU2 g₁).1 1 0) * (q8SU2 g₁).1 1 0) *
          (((1 / 8 : ℝ) : ℂ) * ∑ g₂ : Fin 8, star ((q8SU2 g₂).1 0 0) * (q8SU2 g₂).1 0 0)) := by
      rw [hprod_sum, hprod_sum, hprod_sum, hprod_sum]
      simp only [← mul_sub, ← mul_add, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
      rw [← mul_assoc, mul_comm (2 : ℂ) ((1 / 64 : ℝ) : ℂ), mul_assoc]
      congr 1
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun g₁ _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun g₂ _ => ?_
      simp only [star_mul', star_sub, Complex.star_def, Complex.conj_ofReal]
      calc ((Real.sqrt 2 : ℝ) : ℂ) * ((starRingEnd ℂ) ((q8SU2 g₁).1 0 0) * (starRingEnd ℂ) ((q8SU2 g₂).1 1 0) -
              (starRingEnd ℂ) ((q8SU2 g₁).1 1 0) * (starRingEnd ℂ) ((q8SU2 g₂).1 0 0)) *
            (((Real.sqrt 2 : ℝ) : ℂ) * ((q8SU2 g₁).1 0 0 * (q8SU2 g₂).1 1 0 -
              (q8SU2 g₁).1 1 0 * (q8SU2 g₂).1 0 0))
          = (((Real.sqrt 2 : ℝ) : ℂ) * ((Real.sqrt 2 : ℝ) : ℂ)) *
            (((starRingEnd ℂ) ((q8SU2 g₁).1 0 0) * (q8SU2 g₁).1 0 0) *
              ((starRingEnd ℂ) ((q8SU2 g₂).1 1 0) * (q8SU2 g₂).1 1 0) -
             ((starRingEnd ℂ) ((q8SU2 g₁).1 0 0) * (q8SU2 g₁).1 1 0) *
              ((starRingEnd ℂ) ((q8SU2 g₂).1 1 0) * (q8SU2 g₂).1 0 0) -
             ((starRingEnd ℂ) ((q8SU2 g₁).1 1 0) * (q8SU2 g₁).1 0 0) *
              ((starRingEnd ℂ) ((q8SU2 g₂).1 0 0) * (q8SU2 g₂).1 1 0) +
             ((starRingEnd ℂ) ((q8SU2 g₁).1 1 0) * (q8SU2 g₁).1 1 0) *
              ((starRingEnd ℂ) ((q8SU2 g₂).1 0 0) * (q8SU2 g₂).1 0 0)) := by ring
        _ = _ := by rw [hsq2]
    rw [hexp, q8_peter_weyl_orthogonality 0 0 0 0, q8_peter_weyl_orthogonality 1 0 1 0,
      q8_peter_weyl_orthogonality 0 0 1 0, q8_peter_weyl_orthogonality 1 0 0 0]
    norm_num
  exact ⟨hiso, hnorm⟩

/-- **Exact Isometric Peter–Weyl Bridge to Module 36's `bellSinglet`:**
The isometric two-site Peter–Weyl projection of `bondSingletFn` equals `bellSinglet` identically,
and hence inherits Module 36's exact `2√2` CHSH value with `2 < 2√2`! -/
theorem peterWeylProj2_bondSinglet_eq_bellSinglet :
    peterWeylProj2 bondSingletFn = bellSinglet ∧
    dotProduct (star (peterWeylProj2 bondSingletFn))
      (chshOp (kron2 (pauliVec chshA0) 1) (kron2 (pauliVec chshA1) 1)
              (kron2 1 (pauliVec chshB0)) (kron2 1 (pauliVec chshB1)) *ᵥ
        peterWeylProj2 bondSingletFn) = ((2 * Real.sqrt 2 : ℝ) : ℂ) ∧
    (2 : ℝ) < 2 * Real.sqrt 2 := by
  have hsqrt2_ne : Real.sqrt 2 ≠ 0 := Real.sqrt_ne_zero'.mpr (by norm_num)
  have hhalf_sqrt2 : ((Real.sqrt 2 : ℝ) : ℂ) * (1 / 2 : ℂ) = ((Real.sqrt 2 : ℝ) : ℂ)⁻¹ := by
    have hsq : ((Real.sqrt 2 : ℝ) : ℂ) ^ 2 = 2 := by
      rw [sq, ← Complex.ofReal_mul]; exact_mod_cast Real.mul_self_sqrt (by norm_num)
    have hne : ((Real.sqrt 2 : ℝ) : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr hsqrt2_ne
    field_simp [hne]; exact hsq
  have heq : peterWeylProj2 bondSingletFn = bellSinglet := by
    funext ⟨a, b⟩
    unfold peterWeylProj2 bondSingletFn bondSingletSU2
    have hsplit : ((2 / 64 : ℝ) : ℂ) * ∑ g₁ : Fin 8, ∑ g₂ : Fin 8,
          star ((q8SU2 g₁).1 a 0 * (q8SU2 g₂).1 b 0) *
            (((Real.sqrt 2 : ℝ) : ℂ) *
              ((q8SU2 g₁).1 0 0 * (q8SU2 g₂).1 1 0 - (q8SU2 g₁).1 1 0 * (q8SU2 g₂).1 0 0)) =
        (2 : ℂ) * ((Real.sqrt 2 : ℝ) : ℂ) *
          ((((1 / 8 : ℝ) : ℂ) * ∑ g₁ : Fin 8, star ((q8SU2 g₁).1 a 0) * (q8SU2 g₁).1 0 0) *
           (((1 / 8 : ℝ) : ℂ) * ∑ g₂ : Fin 8, star ((q8SU2 g₂).1 b 0) * (q8SU2 g₂).1 1 0) -
           (((1 / 8 : ℝ) : ℂ) * ∑ g₁ : Fin 8, star ((q8SU2 g₁).1 a 0) * (q8SU2 g₁).1 1 0) *
           (((1 / 8 : ℝ) : ℂ) * ∑ g₂ : Fin 8, star ((q8SU2 g₂).1 b 0) * (q8SU2 g₂).1 0 0)) := by
      have hprod_sum : ∀ (A B : Fin 8 → ℂ),
          (((1 / 8 : ℝ) : ℂ) * ∑ g₁ : Fin 8, A g₁) * (((1 / 8 : ℝ) : ℂ) * ∑ g₂ : Fin 8, B g₂) =
          ∑ g₁ : Fin 8, ∑ g₂ : Fin 8, ((1 / 8 : ℝ) : ℂ) * ((1 / 8 : ℝ) : ℂ) * (A g₁ * B g₂) := by
        intro A B
        rw [Finset.mul_sum, Finset.mul_sum, Finset.sum_mul]
        refine Finset.sum_congr rfl fun g₁ _ => ?_
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun g₂ _ => by ring
      rw [hprod_sum, hprod_sum, ← Finset.sum_sub_distrib, Finset.mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun g₁ _ => ?_
      rw [← Finset.sum_sub_distrib, Finset.mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun g₂ _ => ?_
      have h2 : ((2 / 64 : ℝ) : ℂ) = (2 : ℂ) * ((1 / 8 : ℝ) : ℂ) * ((1 / 8 : ℝ) : ℂ) := by
        push_cast; norm_num
      rw [star_mul', h2]; ring
    rw [hsplit, q8_peter_weyl_orthogonality a 0 0 0, q8_peter_weyl_orthogonality b 0 1 0,
      q8_peter_weyl_orthogonality a 0 1 0, q8_peter_weyl_orthogonality b 0 0 0]
    fin_cases a <;> fin_cases b <;> simp [bellSinglet]
    · linear_combination hhalf_sqrt2
    · linear_combination hhalf_sqrt2
  rcases bellSinglet_chsh_optimal_witness with
    ⟨_, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, hchsh_val, h2lt⟩
  rw [← heq] at hchsh_val
  exact ⟨heq, hchsh_val, h2lt⟩

/-! ### Part 2c: Bipartite Partial Trace, Product-State CHSH Ceiling (`|S| ≤ 2`), & Strict Non-Separability -/

/-- Reduced density matrix `ρ_A = Tr_B(|ψ⟩⟨ψ|)` of a two-qubit state `ψ : Fin 2 × Fin 2 → ℂ`. -/
def partialTraceB (ψ : Fin 2 × Fin 2 → ℂ) : Matrix (Fin 2) (Fin 2) ℂ :=
  Matrix.of fun a a' => ∑ b : Fin 2, ψ (a, b) * star (ψ (a', b))

/-- Pure bipartite product state `|α⟩ ⊗ |β⟩ : Fin 2 × Fin 2 → ℂ`. -/
def prodState (α β : Fin 2 → ℂ) : Fin 2 × Fin 2 → ℂ :=
  fun p => α p.1 * β p.2

/-- For every normalized two-qubit state `ψ`, `partialTraceB ψ` is `PosSemidef` with unit trace `= 1`. -/
theorem partialTraceB_posSemidef_and_trace (ψ : Fin 2 × Fin 2 → ℂ)
    (hnorm : dotProduct (star ψ) ψ = 1) :
    (partialTraceB ψ).PosSemidef ∧ (partialTraceB ψ).trace = 1 := by
  have hherm : (partialTraceB ψ).IsHermitian := by
    ext a a'
    simp only [Matrix.conjTranspose_apply, partialTraceB, Matrix.of_apply, star_sum, star_mul',
      star_star]
    refine Finset.sum_congr rfl fun b _ => mul_comm _ _
  have hpsd : (partialTraceB ψ).PosSemidef := by
    refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hherm fun x => ?_
    have hq : star x ⬝ᵥ (partialTraceB ψ *ᵥ x) =
        ∑ b : Fin 2, ((Complex.normSq (∑ a : Fin 2, star (ψ (a, b)) * x a) : ℝ) : ℂ) := by
      simp only [dotProduct, Matrix.mulVec, partialTraceB, Matrix.of_apply, Pi.star_apply,
        Finset.mul_sum, Finset.sum_mul]
      calc ∑ a : Fin 2, ∑ a' : Fin 2, ∑ b : Fin 2, star (x a) * (ψ (a, b) * star (ψ (a', b)) * x a')
          = ∑ a : Fin 2, ∑ b : Fin 2, ∑ a' : Fin 2, (star (x a) * ψ (a, b)) * (star (ψ (a', b)) * x a') := by
            refine Finset.sum_congr rfl fun a _ => ?_
            rw [Finset.sum_comm]
            refine Finset.sum_congr rfl fun b _ => Finset.sum_congr rfl fun a' _ => by ring
        _ = ∑ b : Fin 2, ∑ a : Fin 2, ∑ a' : Fin 2, (star (x a) * ψ (a, b)) * (star (ψ (a', b)) * x a') :=
            Finset.sum_comm
        _ = ∑ b : Fin 2, (∑ a : Fin 2, star (x a) * ψ (a, b)) * (∑ a' : Fin 2, star (ψ (a', b)) * x a') := by
            refine Finset.sum_congr rfl fun b _ => ?_
            rw [Finset.sum_mul]
            refine Finset.sum_congr rfl fun a _ => (Finset.mul_sum _ _ _).symm
        _ = ∑ b : Fin 2, ((Complex.normSq (∑ a : Fin 2, star (ψ (a, b)) * x a) : ℝ) : ℂ) := by
            refine Finset.sum_congr rfl fun b _ => ?_
            have hs : (∑ a : Fin 2, star (x a) * ψ (a, b)) =
                starRingEnd ℂ (∑ a : Fin 2, star (ψ (a, b)) * x a) := by
              rw [map_sum]
              refine Finset.sum_congr rfl fun a _ => by simp [mul_comm]
            rw [hs, mul_comm, Complex.mul_conj]
    rw [hq, Complex.le_def]
    refine ⟨?_, ?_⟩
    · rw [Complex.re_sum]; exact Finset.sum_nonneg fun b _ => by simp [Complex.normSq_nonneg]
    · rw [Complex.im_sum]; exact (Finset.sum_eq_zero fun b _ => by simp).symm
  have htr : (partialTraceB ψ).trace = 1 := by
    have heq : (partialTraceB ψ).trace = dotProduct (star ψ) ψ := by
      simp only [Matrix.trace, Matrix.diag, partialTraceB, Matrix.of_apply, dotProduct,
        Pi.star_apply, Fintype.sum_prod_type]
      refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => mul_comm _ _
    rw [heq, hnorm]
  exact ⟨hpsd, htr⟩

/-- Single-qubit Pauli expectation `⟨α, (σ·v) α⟩` is real and bounded in `[-1, 1]` for unit `α, v`. -/
lemma single_qubit_pauli_expectation_bound (α : Fin 2 → ℂ) (v : Fin 3 → ℝ)
    (hα : dotProduct (star α) α = 1) (hv : ∑ μ : Fin 3, v μ ^ 2 = 1) :
    (dotProduct (star α) (pauliVec v *ᵥ α)).im = 0 ∧
    |(dotProduct (star α) (pauliVec v *ᵥ α)).re| ≤ 1 := by
  have hH : (pauliVec v)ᴴ = pauliVec v :=
    (Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.pauliVec_properties v).1
  have hsq : pauliVec v * pauliVec v = 1 := by
    have h := (Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.pauliVec_properties v).2.1
    rw [hv] at h; simpa using h
  -- `(1 ∓ σ·v) = (1/2) (1 ∓ σ·v)ᴴ (1 ∓ σ·v)` is PSD!
  have hreal : (dotProduct (star α) (pauliVec v *ᵥ α)).im = 0 := by
    have hconj : star (dotProduct (star α) (pauliVec v *ᵥ α)) = dotProduct (star α) (pauliVec v *ᵥ α) := by
      calc star (dotProduct (star α) (pauliVec v *ᵥ α))
          = dotProduct (star (pauliVec v *ᵥ α)) α := by
            simp [dotProduct, star_mul, mul_comm]
        _ = dotProduct (star α) ((pauliVec v)ᴴ *ᵥ α) := by
            simp [dotProduct, Matrix.mulVec, Matrix.conjTranspose_apply]
            ring
        _ = dotProduct (star α) (pauliVec v *ᵥ α) := by rw [hH]
    have him : (starRingEnd ℂ (dotProduct (star α) (pauliVec v *ᵥ α))).im =
        (dotProduct (star α) (pauliVec v *ᵥ α)).im := congrArg Complex.im hconj
    rw [Complex.conj_im] at him
    linarith
  have hpm : ∀ s : ℝ, s = 1 ∨ s = -1 →
      0 ≤ 1 - s * (dotProduct (star α) (pauliVec v *ᵥ α)).re := by
    intro s hs
    have hs2 : (s : ℂ) * (s : ℂ) = 1 := by rcases hs with rfl | rfl <;> norm_num
    let M : Matrix (Fin 2) (Fin 2) ℂ := 1 - (s : ℂ) • pauliVec v
    have hMH : Mᴴ = M := by
      simp [M, Matrix.conjTranspose_sub, Matrix.conjTranspose_smul, hH]
    have hM2 : Mᴴ * M = (2 : ℂ) • M := by
      rw [hMH]
      simp only [M, sub_mul, mul_sub, Matrix.one_mul, Matrix.mul_one, Matrix.smul_mul,
        Matrix.mul_smul, smul_smul, hs2, hsq, one_smul]
      ext i j; simp; ring
    have hquad_nonneg : 0 ≤ (dotProduct (star α) ((Mᴴ * M) *ᵥ α)).re := by
      have h1 : dotProduct (star α) ((Mᴴ * M) *ᵥ α) = dotProduct (star (M *ᵥ α)) (M *ᵥ α) := by
        simp [dotProduct, Matrix.mulVec, Matrix.mul_apply, Matrix.conjTranspose_apply]
        ring
      rw [h1]
      have h2 : dotProduct (star (M *ᵥ α)) (M *ᵥ α) =
          ∑ k : Fin 2, star ((M *ᵥ α) k) * (M *ᵥ α) k := rfl
      rw [h2, Complex.re_sum]
      refine Finset.sum_nonneg fun k _ => ?_
      have hns : star ((M *ᵥ α) k) * (M *ᵥ α) k = (Complex.normSq ((M *ᵥ α) k) : ℂ) := by
        rw [mul_comm]; exact Complex.mul_conj _
      rw [hns, Complex.ofReal_re]
      exact Complex.normSq_nonneg _
    rw [hM2] at hquad_nonneg
    have hexp : dotProduct (star α) (((2 : ℂ) • M) *ᵥ α) =
        (2 : ℂ) * (1 - (s : ℂ) * dotProduct (star α) (pauliVec v *ᵥ α)) := by
      simp only [M, Matrix.smul_mulVec, Matrix.sub_mulVec, Matrix.one_mulVec, dotProduct_smul,
        dotProduct_sub, smul_eq_mul, hα]
    rw [hexp] at hquad_nonneg
    have hre_val : ((2 : ℂ) * (1 - (s : ℂ) * dotProduct (star α) (pauliVec v *ᵥ α))).re =
        2 * (1 - s * (dotProduct (star α) (pauliVec v *ᵥ α)).re) := by
      simp
    linarith
  refine ⟨hreal, abs_le.mpr ⟨?_, ?_⟩⟩
  · have h := hpm (-1) (Or.inr rfl); linarith
  · have h := hpm 1 (Or.inl rfl); linarith

/-- **Pure Product-State Reduced Purity (`Tr(ρ_A²) = 1`) & Classical CHSH Ceiling (`|S| ≤ 2`):**
Every normalized product state `|α⟩ ⊗ |β⟩` has pure reduced density matrix and CANNOT exceed `2`
in ANY Bloch-vector CHSH test! -/
theorem prodState_pure_and_chsh_le_two (α β : Fin 2 → ℂ)
    (hα : dotProduct (star α) α = 1) (hβ : dotProduct (star β) β = 1) :
    dotProduct (star (prodState α β)) (prodState α β) = 1 ∧
    (partialTraceB (prodState α β) * partialTraceB (prodState α β)).trace = 1 ∧
    (∀ a₀ a₁ b₀ b₁ : Fin 3 → ℝ,
      (∑ μ : Fin 3, a₀ μ ^ 2 = 1) → (∑ μ : Fin 3, a₁ μ ^ 2 = 1) →
      (∑ μ : Fin 3, b₀ μ ^ 2 = 1) → (∑ μ : Fin 3, b₁ μ ^ 2 = 1) →
      let A₀ := kron2 (pauliVec a₀) 1
      let A₁ := kron2 (pauliVec a₁) 1
      let B₀ := kron2 1 (pauliVec b₀)
      let B₁ := kron2 1 (pauliVec b₁)
      |(dotProduct (star (prodState α β)) (chshOp A₀ A₁ B₀ B₁ *ᵥ prodState α β)).re| ≤ 2) := by
  have hnorm : dotProduct (star (prodState α β)) (prodState α β) = 1 := by
    simp only [dotProduct, prodState, Pi.star_apply, Fintype.sum_prod_type, star_mul']
    have hfact : (∑ a : Fin 2, ∑ b : Fin 2, star (α a) * star (β b) * (α a * β b)) =
        (∑ a : Fin 2, star (α a) * α a) * (∑ b : Fin 2, star (β b) * β b) := by
      rw [Finset.sum_mul]
      refine Finset.sum_congr rfl fun a _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun b _ => by ring
    rw [hfact]
    change (dotProduct (star α) α) * (dotProduct (star β) β) = 1
    rw [hα, hβ, mul_one]
  have hρA : partialTraceB (prodState α β) = Matrix.of fun a a' => α a * star (α a') := by
    ext a a'
    simp only [partialTraceB, prodState, Matrix.of_apply, star_mul']
    have h1 : (∑ b : Fin 2, α a * β b * (star (α a') * star (β b))) =
        (α a * star (α a')) * (∑ b : Fin 2, star (β b) * β b) := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun b _ => by ring
    rw [h1]
    change (α a * star (α a')) * dotProduct (star β) β = _
    rw [hβ, mul_one]
  have hpure : (partialTraceB (prodState α β) * partialTraceB (prodState α β)).trace = 1 := by
    rw [hρA]
    simp only [Matrix.trace, Matrix.diag, Matrix.mul_apply, Matrix.of_apply]
    have h1 : (∑ a : Fin 2, ∑ a' : Fin 2, α a * star (α a') * (α a' * star (α a))) =
        (∑ a : Fin 2, star (α a) * α a) * (∑ a' : Fin 2, star (α a') * α a') := by
      rw [Finset.sum_mul]
      refine Finset.sum_congr rfl fun a _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun a' _ => by ring
    rw [h1]
    change dotProduct (star α) α * dotProduct (star α) α = 1
    rw [hα, mul_one]
  have hchsh : ∀ a₀ a₁ b₀ b₁ : Fin 3 → ℝ,
      (∑ μ : Fin 3, a₀ μ ^ 2 = 1) → (∑ μ : Fin 3, a₁ μ ^ 2 = 1) →
      (∑ μ : Fin 3, b₀ μ ^ 2 = 1) → (∑ μ : Fin 3, b₁ μ ^ 2 = 1) →
      |(dotProduct (star (prodState α β))
        (chshOp (kron2 (pauliVec a₀) 1) (kron2 (pauliVec a₁) 1)
                (kron2 1 (pauliVec b₀)) (kron2 1 (pauliVec b₁)) *ᵥ prodState α β)).re| ≤ 2 := by
    intro a₀ a₁ b₀ b₁ ha₀ ha₁ hb₀ hb₁
    have hkron_term : ∀ u v : Fin 3 → ℝ,
        dotProduct (star (prodState α β))
          (((kron2 (pauliVec u) 1) * (kron2 1 (pauliVec v))) *ᵥ prodState α β) =
        dotProduct (star α) (pauliVec u *ᵥ α) * dotProduct (star β) (pauliVec v *ᵥ β) := by
      intro u v
      have hmul : kron2 (pauliVec u) 1 * kron2 1 (pauliVec v) = kron2 (pauliVec u) (pauliVec v) := by
        unfold kron2
        rw [← Matrix.mul_kronecker_mul, Matrix.mul_one, Matrix.one_mul]
      rw [hmul]
      simp only [dotProduct, Matrix.mulVec, kron2, prodState, Matrix.kroneckerMap_apply,
        Pi.star_apply, Fintype.sum_prod_type, star_mul']
      conv_lhs => simp only [Finset.mul_sum]
      conv_rhs => arg 1; simp only [Finset.mul_sum]
      conv_rhs => arg 2; simp only [Finset.mul_sum]
      calc ∑ i : Fin 2, ∑ j : Fin 2, ∑ k : Fin 2, ∑ l : Fin 2,
              star (α i) * star (β j) * (pauliVec u i k * pauliVec v j l * (α k * β l))
          = ∑ i : Fin 2, ∑ k : Fin 2, ∑ j : Fin 2, ∑ l : Fin 2,
              (star (α i) * (pauliVec u i k * α k)) * (star (β j) * (pauliVec v j l * β l)) := by
            refine Finset.sum_congr rfl fun i _ => ?_
            rw [Finset.sum_comm]
            refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun j _ =>
              Finset.sum_congr rfl fun l _ => by ring
        _ = (∑ i : Fin 2, ∑ k : Fin 2, star (α i) * (pauliVec u i k * α k)) *
            (∑ j : Fin 2, ∑ l : Fin 2, star (β j) * (pauliVec v j l * β l)) := by
            symm
            rw [Finset.sum_mul]
            refine Finset.sum_congr rfl fun i _ => ?_
            rw [Finset.sum_mul]
            refine Finset.sum_congr rfl fun k _ => ?_
            rw [Finset.mul_sum]
            refine Finset.sum_congr rfl fun j _ => ?_
            rw [Finset.mul_sum]
    have hS : dotProduct (star (prodState α β))
        (chshOp (kron2 (pauliVec a₀) 1) (kron2 (pauliVec a₁) 1)
                (kron2 1 (pauliVec b₀)) (kron2 1 (pauliVec b₁)) *ᵥ prodState α β) =
        dotProduct (star α) (pauliVec a₀ *ᵥ α) * dotProduct (star β) (pauliVec b₀ *ᵥ β) +
        dotProduct (star α) (pauliVec a₀ *ᵥ α) * dotProduct (star β) (pauliVec b₁ *ᵥ β) +
        dotProduct (star α) (pauliVec a₁ *ᵥ α) * dotProduct (star β) (pauliVec b₀ *ᵥ β) -
        dotProduct (star α) (pauliVec a₁ *ᵥ α) * dotProduct (star β) (pauliVec b₁ *ᵥ β) := by
      unfold chshOp
      simp only [Matrix.sub_mulVec, Matrix.add_mulVec, dotProduct_sub, dotProduct_add, hkron_term]
    rcases single_qubit_pauli_expectation_bound α a₀ hα ha₀ with ⟨ha₀_im, ha₀_le⟩
    rcases single_qubit_pauli_expectation_bound α a₁ hα ha₁ with ⟨ha₁_im, ha₁_le⟩
    rcases single_qubit_pauli_expectation_bound β b₀ hβ hb₀ with ⟨hb₀_im, hb₀_le⟩
    rcases single_qubit_pauli_expectation_bound β b₁ hβ hb₁ with ⟨hb₁_im, hb₁_le⟩
    rw [hS]
    have hre : (dotProduct (star α) (pauliVec a₀ *ᵥ α) * dotProduct (star β) (pauliVec b₀ *ᵥ β) +
        dotProduct (star α) (pauliVec a₀ *ᵥ α) * dotProduct (star β) (pauliVec b₁ *ᵥ β) +
        dotProduct (star α) (pauliVec a₁ *ᵥ α) * dotProduct (star β) (pauliVec b₀ *ᵥ β) -
        dotProduct (star α) (pauliVec a₁ *ᵥ α) * dotProduct (star β) (pauliVec b₁ *ᵥ β)).re =
        Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.chshCombo
          (dotProduct (star α) (pauliVec a₀ *ᵥ α)).re (dotProduct (star α) (pauliVec a₁ *ᵥ α)).re
          (dotProduct (star β) (pauliVec b₀ *ᵥ β)).re (dotProduct (star β) (pauliVec b₁ *ᵥ β)).re := by
      unfold Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.chshCombo
      simp only [Complex.add_re, Complex.sub_re, Complex.mul_re,
        ha₀_im, ha₁_im, hb₀_im, hb₁_im, mul_zero, sub_zero]
    rw [hre]
    exact chsh_pointwise_bound _ _ _ _ ha₀_le ha₁_le hb₀_le hb₁_le
  exact ⟨hnorm, hpure, hchsh⟩

/-- **Maximally Mixed Reduced State & Strict Non-Separability of Module 36's `bellSinglet`:**
`partialTraceB bellSinglet = (1/2) • 1`, `((ρ_A * ρ_A).trace).re = 1/2 < 1`, and
`∀ α β, bellSinglet ≠ prodState α β`! -/
theorem bellSinglet_maximally_mixed_and_nonseparable :
    partialTraceB bellSinglet = ((1 / 2 : ℝ) : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) ∧
    ((partialTraceB bellSinglet * partialTraceB bellSinglet).trace).re = 1 / 2 ∧
    (∀ α β : Fin 2 → ℂ, bellSinglet ≠ prodState α β) := by
  have hsq2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hsqrt2_ne : Real.sqrt 2 ≠ 0 := Real.sqrt_ne_zero'.mpr (by norm_num)
  have hinv2 : ((1 / Real.sqrt 2 : ℝ) : ℂ) * ((1 / Real.sqrt 2 : ℝ) : ℂ) = ((1 / 2 : ℝ) : ℂ) := by
    rw [← Complex.ofReal_mul]; congr 1; field_simp [hsqrt2_ne]; rw [hsq2]
  have hinv2' : ((Real.sqrt 2 : ℝ) : ℂ)⁻¹ * ((Real.sqrt 2 : ℝ) : ℂ)⁻¹ = (2 : ℂ)⁻¹ := by
    simpa [one_div] using hinv2
  have hρ : partialTraceB bellSinglet = ((1 / 2 : ℝ) : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) := by
    ext a a'
    fin_cases a <;> fin_cases a' <;>
      simp [partialTraceB, bellSinglet, Fin.sum_univ_two, hinv2']
  have htr : ((partialTraceB bellSinglet * partialTraceB bellSinglet).trace).re = 1 / 2 := by
    rw [hρ]
    simp [Matrix.trace]
  have hnonsep : ∀ α β : Fin 2 → ℂ, bellSinglet ≠ prodState α β := by
    intro α β heq
    have h00 := congrFun heq (0, 0)
    have h01 := congrFun heq (0, 1)
    have h10 := congrFun heq (1, 0)
    simp only [bellSinglet, prodState] at h00 h01 h10
    have hprod_zero : α 0 * β 0 = 0 := h00.symm
    rcases mul_eq_zero.mp hprod_zero with hα0 | hβ0
    · rw [hα0, zero_mul] at h01
      have hne : ((1 / Real.sqrt 2 : ℝ) : ℂ) ≠ 0 := by
        exact_mod_cast div_ne_zero one_ne_zero hsqrt2_ne
      exact hne h01
    · rw [hβ0, mul_zero] at h10
      have hne : -((1 / Real.sqrt 2 : ℝ) : ℂ) ≠ 0 := by
        rw [neg_ne_zero]
        exact_mod_cast div_ne_zero one_ne_zero hsqrt2_ne
      exact hne h10
  exact ⟨hρ, htr, hnonsep⟩

/-- **Master Packaged Theorem 2 (Module 40 — Osterwalder–Schrader Reflection Positivity,
Peter–Weyl `ℂ² ⊗ ℂ²` Singlet Bridge to Module 36, Partial Trace & Product-State CHSH Ceiling):** -/
theorem os_reflection_positivity_tensor_bridge_and_entanglement :
    -- (2a) OS reflection positivity & two-site Kronecker tensor-product factorization
    (∀ (Ω₁ Ω₂ κ₁ κ₂ : Type) [Fintype Ω₁] [Fintype Ω₂] [Fintype κ₁] [Fintype κ₂]
        (lam₁ : κ₁ → ℝ), (∀ α, 0 ≤ lam₁ α) → ∀ (f₁ : κ₁ → Ω₁ → ℂ)
        (lam₂ : κ₂ → ℝ), (∀ β, 0 ≤ lam₂ β) → ∀ (f₂ : κ₂ → Ω₂ → ℂ),
        let Z₁ := osKernel lam₁ f₁
        let Z₂ := osKernel lam₂ f₂
        let Z₁₂ := Matrix.kroneckerMap (· * ·) Z₁ Z₂
        Z₁.PosSemidef ∧
        (∀ F : Ω₁ → ℂ, (osForm Z₁ F F).im = 0 ∧ 0 ≤ (osForm Z₁ F F).re) ∧
        Z₁₂.PosSemidef ∧
        (∀ (F₁ G₁ : Ω₁ → ℂ) (F₂ G₂ : Ω₂ → ℂ),
          osForm Z₁₂ (fun p => F₁ p.1 * F₂ p.2) (fun p => G₁ p.1 * G₂ p.2) =
            osForm Z₁ F₁ G₁ * osForm Z₂ F₂ G₂)) ∧
    -- (2b) Exact Q₈ ⊂ SU(2) Peter-Weyl orthogonality, global/local singlet invariance, OS isometry & Module 36 bridge
    ((∀ a b c d : Fin 2,
        ((1 / 8 : ℝ) : ℂ) * ∑ g : Fin 8, star ((q8SU2 g).1 a b) * (q8SU2 g).1 c d =
          if a = c ∧ b = d then ((1 / 2 : ℝ) : ℂ) else 0) ∧
     (∀ h U₁ U₂ : SU2, bondSingletSU2 (h * U₁) (h * U₂) = bondSingletSU2 U₁ U₂) ∧
     (∀ g₁ g₂ R₁₂ U₁ U₂ : SU2,
        covariantBondSingletSU2 (g₁ * R₁₂ * g₂⁻¹) (g₁ * U₁) (g₂ * U₂) =
          covariantBondSingletSU2 R₁₂ U₁ U₂) ∧
     (∀ Ψ₁ Ψ₂ : Fin 8 → Fin 8 → ℂ,
        osForm (Matrix.kroneckerMap (· * ·) q8SpinHalfOSKernel q8SpinHalfOSKernel)
          (fun p => Ψ₁ p.1 p.2) (fun p => Ψ₂ p.1 p.2) =
        dotProduct (star (peterWeylProj2 Ψ₁)) (peterWeylProj2 Ψ₂)) ∧
     (((1 / 64 : ℝ) : ℂ) * ∑ g₁ : Fin 8, ∑ g₂ : Fin 8,
        star (bondSingletFn g₁ g₂) * bondSingletFn g₁ g₂ = 1) ∧
     peterWeylProj2 bondSingletFn = bellSinglet ∧
     dotProduct (star (peterWeylProj2 bondSingletFn))
       (chshOp (kron2 (pauliVec chshA0) 1) (kron2 (pauliVec chshA1) 1)
               (kron2 1 (pauliVec chshB0)) (kron2 1 (pauliVec chshB1)) *ᵥ
         peterWeylProj2 bondSingletFn) = ((2 * Real.sqrt 2 : ℝ) : ℂ) ∧
     (2 : ℝ) < 2 * Real.sqrt 2) ∧
    -- (2c) Partial trace positivity, product-state purity & |S| ≤ 2 ceiling, & singlet non-separability
    ((∀ ψ : Fin 2 × Fin 2 → ℂ, dotProduct (star ψ) ψ = 1 →
        (partialTraceB ψ).PosSemidef ∧ (partialTraceB ψ).trace = 1) ∧
     (∀ α β : Fin 2 → ℂ, dotProduct (star α) α = 1 → dotProduct (star β) β = 1 →
        dotProduct (star (prodState α β)) (prodState α β) = 1 ∧
        (partialTraceB (prodState α β) * partialTraceB (prodState α β)).trace = 1 ∧
        (∀ a₀ a₁ b₀ b₁ : Fin 3 → ℝ,
          (∑ μ : Fin 3, a₀ μ ^ 2 = 1) → (∑ μ : Fin 3, a₁ μ ^ 2 = 1) →
          (∑ μ : Fin 3, b₀ μ ^ 2 = 1) → (∑ μ : Fin 3, b₁ μ ^ 2 = 1) →
          |(dotProduct (star (prodState α β))
            (chshOp (kron2 (pauliVec a₀) 1) (kron2 (pauliVec a₁) 1)
                    (kron2 1 (pauliVec b₀)) (kron2 1 (pauliVec b₁)) *ᵥ prodState α β)).re| ≤ 2)) ∧
     (partialTraceB bellSinglet = ((1 / 2 : ℝ) : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) ∧
      ((partialTraceB bellSinglet * partialTraceB bellSinglet).trace).re = 1 / 2 ∧
      (∀ α β : Fin 2 → ℂ, bellSinglet ≠ prodState α β))) :=
  ⟨fun _ _ _ _ _ _ _ _ lam₁ h₁ f₁ lam₂ h₂ f₂ =>
     os_reflection_positivity_and_tensor_factorization lam₁ h₁ f₁ lam₂ h₂ f₂,
   ⟨q8_peter_weyl_orthogonality,
    bondSingletSU2_and_covariant_invariance.1,
    bondSingletSU2_and_covariant_invariance.2,
    q8_osForm_eq_peterWeyl_inner_and_unit_norm.1,
    q8_osForm_eq_peterWeyl_inner_and_unit_norm.2,
    peterWeylProj2_bondSinglet_eq_bellSinglet.1,
    peterWeylProj2_bondSinglet_eq_bellSinglet.2.1,
    peterWeylProj2_bondSinglet_eq_bellSinglet.2.2⟩,
   ⟨partialTraceB_posSemidef_and_trace, prodState_pure_and_chsh_le_two,
    bellSinglet_maximally_mixed_and_nonseparable⟩⟩

end OSReflectionPositivityAndEntanglement

/-! ## Part 3: Finite-Dimensional Busch–Gleason Born-Rule Uniqueness & Kähler Complexification Boundary -/

section BuschGleasonAndKaehler

/-- A POVM effect operator on `ℂ^d`: Hermitian positive semidefinite with `0 ≤ E ≤ I`
(`E.PosSemidef ∧ (1 - E).PosSemidef`). -/
def IsEffect {d : ℕ} (E : Matrix (Fin d) (Fin d) ℂ) : Prop :=
  E.PosSemidef ∧ (1 - E).PosSemidef

/-- Exact Born-rule probability functional `Tr(ρ E).re`. -/
def bornProb {d : ℕ} (ρ E : Matrix (Fin d) (Fin d) ℂ) : ℝ :=
  (ρ * E).trace.re

/-- Explicit `ℓ_1` entry-sum upper bound `c(H) = ∑_{i,j} ‖H i j‖` for Hermitian matrices:
guarantees BOTH `(c • 1 + H).PosSemidef` and `(c • 1 - H).PosSemidef` with ZERO spectral theorem! -/
private def hermBound {d : ℕ} (H : Matrix (Fin d) (Fin d) ℂ) : ℝ :=
  ∑ i : Fin d, ∑ j : Fin d, ‖H i j‖

private lemma hermBound_nonneg {d : ℕ} (H : Matrix (Fin d) (Fin d) ℂ) : 0 ≤ hermBound H :=
  Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => norm_nonneg _

private lemma hermitian_quadratic_real_and_bound {d : ℕ} (H : Matrix (Fin d) (Fin d) ℂ)
    (hH : H.IsHermitian) (x : Fin d → ℂ) :
    (star x ⬝ᵥ (H *ᵥ x)).im = 0 ∧
    |(star x ⬝ᵥ (H *ᵥ x)).re| ≤ hermBound H * (∑ k : Fin d, ‖x k‖ ^ 2) := by
  have hreal : (star x ⬝ᵥ (H *ᵥ x)).im = 0 := by
    have hconj : star (star x ⬝ᵥ (H *ᵥ x)) = star x ⬝ᵥ (H *ᵥ x) := by
      calc star (star x ⬝ᵥ (H *ᵥ x))
          = ∑ i : Fin d, ∑ j : Fin d, star (H i j) * star (x j) * x i := by
            simp only [dotProduct, Matrix.mulVec, Pi.star_apply, Finset.mul_sum, star_sum,
              star_mul', star_star]
            refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
        _ = ∑ i : Fin d, ∑ j : Fin d, H j i * star (x j) * x i := by
            refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
            have hji : star (H i j) = H j i := by
              have h := congrFun (congrFun hH j) i
              simpa [Matrix.conjTranspose_apply] using h
            rw [hji]
        _ = star x ⬝ᵥ (H *ᵥ x) := by
            rw [Finset.sum_comm]
            simp only [dotProduct, Matrix.mulVec, Pi.star_apply, Finset.mul_sum]
            refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => by ring
    have him := congrArg Complex.im hconj
    simp at him; linarith
  have hbd : |(star x ⬝ᵥ (H *ᵥ x)).re| ≤ hermBound H * (∑ k : Fin d, ‖x k‖ ^ 2) := by
    have h1 : |(star x ⬝ᵥ (H *ᵥ x)).re| ≤ ‖star x ⬝ᵥ (H *ᵥ x)‖ := Complex.abs_re_le_norm _
    have h2 : ‖star x ⬝ᵥ (H *ᵥ x)‖ ≤ ∑ i : Fin d, ∑ j : Fin d, ‖H i j‖ * (‖x i‖ * ‖x j‖) := by
      simp only [dotProduct, Matrix.mulVec, Pi.star_apply, Finset.mul_sum]
      calc ‖∑ i : Fin d, ∑ j : Fin d, star (x i) * (H i j * x j)‖
          ≤ ∑ i : Fin d, ‖∑ j : Fin d, star (x i) * (H i j * x j)‖ := norm_sum_le _ _
        _ ≤ ∑ i : Fin d, ∑ j : Fin d, ‖star (x i) * (H i j * x j)‖ :=
            Finset.sum_le_sum fun i _ => norm_sum_le _ _
        _ = ∑ i : Fin d, ∑ j : Fin d, ‖H i j‖ * (‖x i‖ * ‖x j‖) := by
            refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
            simp only [norm_mul, norm_star]; ring
    have hpair : ∀ i j : Fin d, ‖x i‖ * ‖x j‖ ≤ ∑ k : Fin d, ‖x k‖ ^ 2 := by
      intro i j
      have hi : ‖x i‖ ^ 2 ≤ ∑ k : Fin d, ‖x k‖ ^ 2 :=
        Finset.single_le_sum (f := fun k => ‖x k‖ ^ 2) (fun k _ => sq_nonneg _) (Finset.mem_univ i)
      have hj : ‖x j‖ ^ 2 ≤ ∑ k : Fin d, ‖x k‖ ^ 2 :=
        Finset.single_le_sum (f := fun k => ‖x k‖ ^ 2) (fun k _ => sq_nonneg _) (Finset.mem_univ j)
      have hamgm : 2 * (‖x i‖ * ‖x j‖) ≤ ‖x i‖ ^ 2 + ‖x j‖ ^ 2 := by nlinarith [sq_nonneg (‖x i‖ - ‖x j‖)]
      linarith
    have h3 : ∑ i : Fin d, ∑ j : Fin d, ‖H i j‖ * (‖x i‖ * ‖x j‖) ≤
        hermBound H * (∑ k : Fin d, ‖x k‖ ^ 2) := by
      unfold hermBound
      rw [Finset.sum_mul]
      refine Finset.sum_le_sum fun i _ => ?_
      rw [Finset.sum_mul]
      refine Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (hpair i j) (norm_nonneg _)
    exact h1.trans (h2.trans h3)
  exact ⟨hreal, hbd⟩

private lemma hermitian_shift_posSemidef {d : ℕ} (H : Matrix (Fin d) (Fin d) ℂ)
    (hH : H.IsHermitian) {c : ℝ} (hc : hermBound H ≤ c) :
    ((c : ℂ) • (1 : Matrix (Fin d) (Fin d) ℂ) + H).PosSemidef ∧
    ((c : ℂ) • (1 : Matrix (Fin d) (Fin d) ℂ) - H).PosSemidef := by
  have h1 : ∀ (s : ℝ), s = 1 ∨ s = -1 →
      ((c : ℂ) • (1 : Matrix (Fin d) (Fin d) ℂ) + (s : ℂ) • H).PosSemidef := by
    intro s hs
    have hh : ((c : ℂ) • (1 : Matrix (Fin d) (Fin d) ℂ) + (s : ℂ) • H).IsHermitian := by
      simp [Matrix.IsHermitian, Matrix.conjTranspose_add, Matrix.conjTranspose_smul, hH.eq]
    refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hh fun x => ?_
    rcases hermitian_quadratic_real_and_bound H hH x with ⟨him, hbd⟩
    have hsum_norm : star x ⬝ᵥ x = ((∑ k : Fin d, ‖x k‖ ^ 2 : ℝ) : ℂ) := by
      simp only [dotProduct, Pi.star_apply, Complex.ofReal_sum]
      refine Finset.sum_congr rfl fun k _ => ?_
      rw [Complex.star_def, mul_comm, Complex.mul_conj, Complex.sq_norm]
    have hexp : star x ⬝ᵥ (((c : ℂ) • (1 : Matrix (Fin d) (Fin d) ℂ) + (s : ℂ) • H) *ᵥ x) =
        (c : ℂ) * ((∑ k : Fin d, ‖x k‖ ^ 2 : ℝ) : ℂ) + (s : ℂ) * (star x ⬝ᵥ (H *ᵥ x)) := by
      simp only [Matrix.add_mulVec, Matrix.smul_mulVec, Matrix.one_mulVec, dotProduct_add,
        dotProduct_smul, smul_eq_mul, hsum_norm]
    rw [hexp, Complex.le_def]
    refine ⟨?_, ?_⟩
    · simp only [Complex.zero_re, Complex.add_re, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im,
        zero_mul, sub_zero, him]
      have hS : 0 ≤ ∑ k : Fin d, ‖x k‖ ^ 2 := Finset.sum_nonneg fun k _ => sq_nonneg _
      have hcS : hermBound H * ∑ k : Fin d, ‖x k‖ ^ 2 ≤ c * ∑ k : Fin d, ‖x k‖ ^ 2 :=
        mul_le_mul_of_nonneg_right hc hS
      rcases hs with rfl | rfl
      · linarith [(abs_le.mp hbd).1]
      · linarith [(abs_le.mp hbd).2]
    · simp only [Complex.zero_im, Complex.add_im, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im,
        him, mul_zero, zero_mul, add_zero]
  exact ⟨by simpa using h1 1 (Or.inl rfl), by simpa [sub_eq_add_neg] using h1 (-1) (Or.inr rfl)⟩

/-- Real scalar multiplication preserves `PosSemidef` for `0 ≤ r`. -/
private lemma posSemidef_real_smul {d : ℕ} {A : Matrix (Fin d) (Fin d) ℂ}
    (hA : A.PosSemidef) {r : ℝ} (hr : 0 ≤ r) : ((r : ℂ) • A).PosSemidef := by
  have hrC : (0 : ℂ) ≤ (r : ℂ) := by rw [Complex.le_def]; exact ⟨hr, rfl⟩
  exact hA.smul hrC

/-- Elementary rank-1 projector `|u⟩⟨u|` for a unit vector `u : Fin d → ℂ` is a POVM effect! -/
private lemma rankOne_isEffect {d : ℕ} (u : Fin d → ℂ) (hu : dotProduct (star u) u = 1) :
    IsEffect (Matrix.vecMulVec u (star u)) := by
  let P := Matrix.vecMulVec u (star u)
  have hPH : P.IsHermitian := by
    ext i j
    simp [P, Matrix.vecMulVec_apply, Matrix.conjTranspose_apply, mul_comm]
  have hquad : ∀ x : Fin d → ℂ, star x ⬝ᵥ (P *ᵥ x) =
      ((Complex.normSq (dotProduct (star u) x) : ℝ) : ℂ) := by
    intro x
    simp only [P, dotProduct, Matrix.mulVec, Matrix.vecMulVec_apply, Pi.star_apply, Finset.mul_sum]
    calc ∑ i : Fin d, ∑ j : Fin d, star (x i) * (u i * star (u j) * x j)
        = (∑ i : Fin d, star (x i) * u i) * (∑ j : Fin d, star (u j) * x j) := by
          rw [Finset.sum_mul]
          refine Finset.sum_congr rfl fun i _ => ?_
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl fun j _ => by ring
      _ = starRingEnd ℂ (∑ j : Fin d, star (u j) * x j) * (∑ j : Fin d, star (u j) * x j) := by
          congr 1; rw [map_sum]; refine Finset.sum_congr rfl fun i _ => by simp [mul_comm]
      _ = ((Complex.normSq (∑ j : Fin d, star (u j) * x j) : ℝ) : ℂ) := by
          rw [mul_comm, Complex.mul_conj]
  have hP_psd : P.PosSemidef := by
    refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hPH fun x => ?_
    rw [hquad x, Complex.le_def]
    exact ⟨Complex.normSq_nonneg _, rfl⟩
  have h1mP_psd : (1 - P).PosSemidef := by
    refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg (Matrix.isHermitian_one.sub hPH) fun x => ?_
    -- `xᴴ (1 - P) x = ‖x‖² - |⟨u, x⟩|² = ‖x - ⟨u, x⟩ u‖² ≥ 0`!
    let c : ℂ := dotProduct (star u) x
    let w : Fin d → ℂ := fun i => x i - c * u i
    have hident : star x ⬝ᵥ ((1 - P) *ᵥ x) = star w ⬝ᵥ w := by
      have hLHS : star x ⬝ᵥ ((1 - P) *ᵥ x) = star x ⬝ᵥ x - star c * c := by
        simp only [Matrix.sub_mulVec, Matrix.one_mulVec, dotProduct_sub, hquad x, c]
        congr 1; rw [Complex.star_def, mul_comm, Complex.mul_conj]
      have hRHS : star w ⬝ᵥ w = star x ⬝ᵥ x - star c * c := by
        have hdot_xu : dotProduct (star x) u = star c := by
          simp only [c, dotProduct, Pi.star_apply, star_sum, star_mul', star_star]
          refine Finset.sum_congr rfl fun i _ => mul_comm _ _
        calc star w ⬝ᵥ w
            = ∑ i : Fin d, (star (x i) - star c * star (u i)) * (x i - c * u i) := by
              simp only [w, dotProduct, Pi.star_apply, star_sub, star_mul']
          _ = (∑ i : Fin d, star (x i) * x i) - c * (∑ i : Fin d, star (x i) * u i) -
              star c * (∑ i : Fin d, star (u i) * x i) + (star c * c) * (∑ i : Fin d, star (u i) * u i) := by
              simp only [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
              refine Finset.sum_congr rfl fun i _ => by ring
          _ = star x ⬝ᵥ x - c * star c - star c * c + (star c * c) * 1 := by
              change dotProduct (star x) x - c * dotProduct (star x) u - star c * dotProduct (star u) x +
                (star c * c) * dotProduct (star u) u = _
              rw [hdot_xu, hu]
          _ = star x ⬝ᵥ x - star c * c := by ring
      rw [hLHS, hRHS]
    rw [hident]
    have hw : star w ⬝ᵥ w = ((∑ i : Fin d, Complex.normSq (w i) : ℝ) : ℂ) := by
      simp only [dotProduct, Pi.star_apply, Complex.ofReal_sum]
      refine Finset.sum_congr rfl fun i _ => by rw [Complex.star_def, mul_comm, Complex.mul_conj]
    rw [hw, Complex.le_def]
    simp only [Complex.zero_re, Complex.ofReal_re, Complex.zero_im, Complex.ofReal_im]
    exact ⟨Finset.sum_nonneg fun i _ => Complex.normSq_nonneg _, trivial⟩
  exact ⟨hP_psd, h1mP_psd⟩

/-- **Finite-Dimensional Busch–Gleason Born-Rule Uniqueness Theorem (Busch 2003, All `d ≥ 1` Non-Vacuously;
Vacuously True at `d = 0` Where `0 = 1`):**
For EVERY finite dimension `d : ℕ` (non-vacuous for all `d ≥ 1`, including `d = 2` qubits; vacuously
true at `d = 0` since `0 = 1` in `Matrix (Fin 0) (Fin 0) ℂ`) and EVERY normalized (`μ 1 = 1`),
nonnegative, finitely additive probability assignment `μ : Matrix (Fin d) (Fin d) ℂ → ℝ` on POVM
effects (`IsEffect E ↔ E.PosSemidef ∧ (1 - E).PosSemidef`), there exists a **UNIQUE** density matrix
`ρ : Matrix (Fin d) (Fin d) ℂ` (`ρ.PosSemidef ∧ ρ.trace = 1`) reproducing `μ` via the exact Born rule:
`∀ E, IsEffect E → μ E = (ρ * E).trace.re`! -/
theorem busch_gleason_born_rule_uniqueness {d : ℕ}
    (μ : Matrix (Fin d) (Fin d) ℂ → ℝ)
    (hnorm : μ 1 = 1)
    (hnonneg : ∀ E, IsEffect E → 0 ≤ μ E)
    (hadd : ∀ E F, IsEffect E → IsEffect F → IsEffect (E + F) → μ (E + F) = μ E + μ F) :
    ∃! ρ : Matrix (Fin d) (Fin d) ℂ,
      ρ.PosSemidef ∧ ρ.trace = 1 ∧ ∀ E, IsEffect E → μ E = bornProb ρ E := by
  have hzero_eff : IsEffect (0 : Matrix (Fin d) (Fin d) ℂ) :=
    ⟨Matrix.PosSemidef.zero, by simpa using Matrix.PosSemidef.one⟩
  have hμ0 : μ 0 = 0 := by
    have h := hadd 0 0 hzero_eff hzero_eff (by simpa using hzero_eff)
    simp at h; linarith
  have hmono : ∀ E F, IsEffect E → IsEffect F → (F - E).PosSemidef → μ E ≤ μ F := by
    intro E F hE hF hFE
    have hdiff_eff : IsEffect (F - E) := by
      refine ⟨hFE, ?_⟩
      have h1 : 1 - (F - E) = (1 - F) + E := by abel
      rw [h1]; exact hF.2.add hE.1
    have hsum : μ F = μ E + μ (F - E) := by
      have hEF : E + (F - E) = F := by abel
      have h := hadd E (F - E) hE hdiff_eff (by rwa [hEF])
      rwa [hEF] at h
    linarith [hnonneg (F - E) hdiff_eff]
  -- Step 1: Natural-number homogeneity on effects: `IsEffect (n • E) → μ (n • E) = n * μ E`
  have hnat_hom : ∀ (n : ℕ) (E : Matrix (Fin d) (Fin d) ℂ),
      IsEffect E → IsEffect ((n : ℂ) • E) → μ ((n : ℂ) • E) = (n : ℝ) * μ E := by
    intro n
    induction n with
    | zero => intro E _ _; simp [hμ0]
    | succ k ih =>
      intro E hE hk1
      have hk_eff : IsEffect ((k : ℂ) • E) := by
        refine ⟨posSemidef_real_smul hE.1 (Nat.cast_nonneg k), ?_⟩
        have h1 : 1 - (k : ℂ) • E = (1 - ((k + 1 : ℕ) : ℂ) • E) + E := by
          push_cast; rw [add_smul, one_smul]; abel
        rw [h1]; exact hk1.2.add hE.1
      have hsplit : ((k + 1 : ℕ) : ℂ) • E = (k : ℂ) • E + E := by
        push_cast; rw [add_smul, one_smul]
      rw [hsplit, hadd _ _ hk_eff hE (by rwa [← hsplit]), ih E hE hk_eff]
      push_cast; ring
  -- Rational homogeneity on `[0, 1]`
  have hrat_hom : ∀ (m n : ℕ) (E : Matrix (Fin d) (Fin d) ℂ),
      0 < n → m ≤ n → IsEffect E →
      μ ((((m : ℝ) / (n : ℝ) : ℝ) : ℂ) • E) = ((m : ℝ) / (n : ℝ)) * μ E := by
    intro m n E hn hmn hE
    have hn_pos : (0 : ℝ) < (n : ℝ) := Nat.cast_pos.mpr hn
    have hinv_le1 : 0 ≤ (1 : ℝ) / (n : ℝ) ∧ (1 : ℝ) / (n : ℝ) ≤ 1 := by
      refine ⟨by positivity, ?_⟩
      rw [div_le_one hn_pos]; exact_mod_cast hn
    let F : Matrix (Fin d) (Fin d) ℂ := (((1 / (n : ℝ)) : ℝ) : ℂ) • E
    have hF_eff : IsEffect F := by
      refine ⟨posSemidef_real_smul hE.1 hinv_le1.1, ?_⟩
      have h1 : 1 - F = (((1 - 1 / (n : ℝ)) : ℝ) : ℂ) • 1 + (((1 / (n : ℝ)) : ℝ) : ℂ) • (1 - E) := by
        simp only [F, smul_sub, sub_smul, one_smul, Complex.ofReal_sub, Complex.ofReal_one]; abel
      rw [h1]
      exact (posSemidef_real_smul Matrix.PosSemidef.one (by linarith)).add
        (posSemidef_real_smul hE.2 hinv_le1.1)
    have hnF : (n : ℂ) • F = E := by
      simp only [F, smul_smul]
      have h1 : (n : ℂ) * (((1 / (n : ℝ)) : ℝ) : ℂ) = 1 := by
        push_cast; field_simp [ne_of_gt hn_pos]
      rw [h1, one_smul]
    have hμF : (n : ℝ) * μ F = μ E := by
      have h := hnat_hom n F hF_eff (by rwa [hnF])
      rw [hnF] at h
      exact h.symm
    have hmF_eq : (m : ℂ) • F = ((((m : ℝ) / (n : ℝ)) : ℝ) : ℂ) • E := by
      simp only [F, smul_smul]
      congr 1; push_cast; ring
    have hm_le : (m : ℝ) / (n : ℝ) ≤ 1 := by
      rw [div_le_one hn_pos]; exact_mod_cast hmn
    have hmF_eff : IsEffect ((m : ℂ) • F) := by
      rw [hmF_eq]
      refine ⟨posSemidef_real_smul hE.1 (by positivity), ?_⟩
      have h1 : 1 - ((((m : ℝ) / (n : ℝ)) : ℝ) : ℂ) • E =
          (((1 - (m : ℝ) / (n : ℝ)) : ℝ) : ℂ) • 1 + ((((m : ℝ) / (n : ℝ)) : ℝ) : ℂ) • (1 - E) := by
        simp only [smul_sub, sub_smul, one_smul, Complex.ofReal_sub, Complex.ofReal_one]; abel
      rw [h1]
      exact (posSemidef_real_smul Matrix.PosSemidef.one (by linarith)).add
        (posSemidef_real_smul hE.2 (by positivity))
    have hμmF := hnat_hom m F hF_eff hmF_eff
    rw [hmF_eq] at hμmF
    have hF_val : μ F = μ E / (n : ℝ) := by
      field_simp [ne_of_gt hn_pos]; linarith
    rw [hμmF, hF_val]; ring
  -- Real homogeneity on `[0, 1]` by rational sandwiching + monotonicity!
  have hreal_hom : ∀ (r : ℝ) (E : Matrix (Fin d) (Fin d) ℂ),
      0 ≤ r → r ≤ 1 → IsEffect E → μ ((r : ℂ) • E) = r * μ E := by
    intro r E hr0 hr1 hE
    have hrE_eff : IsEffect ((r : ℂ) • E) := by
      refine ⟨posSemidef_real_smul hE.1 hr0, ?_⟩
      have h1 : 1 - (r : ℂ) • E = (((1 - r) : ℝ) : ℂ) • 1 + (r : ℂ) • (1 - E) := by
        simp only [smul_sub, sub_smul, one_smul, Complex.ofReal_sub, Complex.ofReal_one]; abel
      rw [h1]
      exact (posSemidef_real_smul Matrix.PosSemidef.one (by linarith)).add
        (posSemidef_real_smul hE.2 hr0)
    -- Show `|μ (r • E) - r * μ E| ≤ (1 / n) * μ E` for all `n ≥ 1` using `m = ⌊n r⌋`!
    have hbound : ∀ n : ℕ, 0 < n → |μ ((r : ℂ) • E) - r * μ E| ≤ (1 / (n : ℝ)) * μ E := by
      intro n hn
      have hn_pos : (0 : ℝ) < (n : ℝ) := Nat.cast_pos.mpr hn
      let m : ℕ := Nat.floor ((n : ℝ) * r)
      have hm_le_nr : (m : ℝ) ≤ (n : ℝ) * r := Nat.floor_le (by positivity)
      have hnr_lt_m1 : (n : ℝ) * r < (m : ℝ) + 1 := Nat.lt_floor_add_one _
      have hm_le_n : m ≤ n := by
        have : (m : ℝ) ≤ (n : ℝ) := le_trans hm_le_nr (by nlinarith)
        exact_mod_cast this
      have hq1_le : (m : ℝ) / (n : ℝ) ≤ r := (div_le_iff₀ hn_pos).mpr (by linarith)
      have hq1_nn : 0 ≤ (m : ℝ) / (n : ℝ) := div_nonneg (Nat.cast_nonneg m) hn_pos.le
      have hq1_eff : IsEffect ((((m : ℝ) / (n : ℝ) : ℝ) : ℂ) • E) := by
        refine ⟨posSemidef_real_smul hE.1 hq1_nn, ?_⟩
        have h1 : 1 - ((((m : ℝ) / (n : ℝ)) : ℝ) : ℂ) • E =
            (((1 - (m : ℝ) / (n : ℝ)) : ℝ) : ℂ) • 1 + ((((m : ℝ) / (n : ℝ)) : ℝ) : ℂ) • (1 - E) := by
          simp only [smul_sub, sub_smul, one_smul, Complex.ofReal_sub, Complex.ofReal_one]; abel
        rw [h1]
        exact (posSemidef_real_smul Matrix.PosSemidef.one (by linarith)).add
          (posSemidef_real_smul hE.2 hq1_nn)
      have hlo : ((m : ℝ) / (n : ℝ)) * μ E ≤ μ ((r : ℂ) • E) := by
        rw [← hrat_hom m n E hn hm_le_n hE]
        refine hmono _ _ hq1_eff hrE_eff ?_
        have hdiff : (r : ℂ) • E - ((((m : ℝ) / (n : ℝ)) : ℝ) : ℂ) • E =
            (((r - (m : ℝ) / (n : ℝ)) : ℝ) : ℂ) • E := by
          rw [← sub_smul, Complex.ofReal_sub]
        rw [hdiff]; exact posSemidef_real_smul hE.1 (by linarith)
      -- Upper bound using `min (m + 1) n / n`!
      let m2 : ℕ := min (m + 1) n
      have hm2_le_n : m2 ≤ n := min_le_right _ _
      have hr_le_q2 : r ≤ (m2 : ℝ) / (n : ℝ) := by
        rw [le_div_iff₀ hn_pos]
        by_cases hcmp : m + 1 ≤ n
        · simp only [m2, min_eq_left hcmp]; push_cast; linarith
        · simp only [m2, min_eq_right (le_of_not_ge hcmp)]; nlinarith
      have hq2_le : (m2 : ℝ) / (n : ℝ) ≤ (m : ℝ) / (n : ℝ) + 1 / (n : ℝ) := by
        have hm2_le : (m2 : ℝ) ≤ (m : ℝ) + 1 := by exact_mod_cast min_le_left (m + 1) n
        rw [← add_div]; exact div_le_div_of_nonneg_right hm2_le hn_pos.le
      have hq2_nn : 0 ≤ (m2 : ℝ) / (n : ℝ) := div_nonneg (Nat.cast_nonneg m2) hn_pos.le
      have hq2_eff : IsEffect ((((m2 : ℝ) / (n : ℝ) : ℝ) : ℂ) • E) := by
        have hq2_1 : (m2 : ℝ) / (n : ℝ) ≤ 1 := (div_le_one hn_pos).mpr (by exact_mod_cast hm2_le_n)
        refine ⟨posSemidef_real_smul hE.1 hq2_nn, ?_⟩
        have h1 : 1 - ((((m2 : ℝ) / (n : ℝ)) : ℝ) : ℂ) • E =
            (((1 - (m2 : ℝ) / (n : ℝ)) : ℝ) : ℂ) • 1 + ((((m2 : ℝ) / (n : ℝ)) : ℝ) : ℂ) • (1 - E) := by
          simp only [smul_sub, sub_smul, one_smul, Complex.ofReal_sub, Complex.ofReal_one]; abel
        rw [h1]
        exact (posSemidef_real_smul Matrix.PosSemidef.one (by linarith)).add
          (posSemidef_real_smul hE.2 hq2_nn)
      have hhi : μ ((r : ℂ) • E) ≤ ((m2 : ℝ) / (n : ℝ)) * μ E := by
        rw [← hrat_hom m2 n E hn hm2_le_n hE]
        refine hmono _ _ hrE_eff hq2_eff ?_
        have hdiff : ((((m2 : ℝ) / (n : ℝ)) : ℝ) : ℂ) • E - (r : ℂ) • E =
            ((((m2 : ℝ) / (n : ℝ) - r) : ℝ) : ℂ) • E := by
          rw [← sub_smul, Complex.ofReal_sub]
        rw [hdiff]; exact posSemidef_real_smul hE.1 (by linarith)
      have hμE_nn : 0 ≤ μ E := hnonneg E hE
      have hr_lo : ((m : ℝ) / (n : ℝ)) * μ E ≤ r * μ E := mul_le_mul_of_nonneg_right hq1_le hμE_nn
      have hr_hi : r * μ E ≤ ((m2 : ℝ) / (n : ℝ)) * μ E := mul_le_mul_of_nonneg_right hr_le_q2 hμE_nn
      have hgap : ((m2 : ℝ) / (n : ℝ) - (m : ℝ) / (n : ℝ)) * μ E ≤ (1 / (n : ℝ)) * μ E :=
        mul_le_mul_of_nonneg_right (by linarith) hμE_nn
      rw [abs_le]; constructor <;> linarith
    by_contra hne
    have hpos : 0 < |μ ((r : ℂ) • E) - r * μ E| := abs_pos.mpr (sub_ne_zero.mpr hne)
    obtain ⟨n, hn⟩ := exists_nat_gt (μ E / |μ ((r : ℂ) • E) - r * μ E|)
    have hn_pos : 0 < n := by
      by_contra h0; push Not at h0
      have hn0 : n = 0 := Nat.le_zero.mp h0
      subst hn0
      have hnn : 0 ≤ μ E / |μ ((r : ℂ) • E) - r * μ E| := div_nonneg (hnonneg E hE) hpos.le
      rw [Nat.cast_zero] at hn
      linarith
    have hb := hbound n hn_pos
    have hnr : (0 : ℝ) < (n : ℝ) := Nat.cast_pos.mpr hn_pos
    have hlt : μ E < (n : ℝ) * |μ ((r : ℂ) • E) - r * μ E| := (div_lt_iff₀ hpos).mp hn
    have hle : (n : ℝ) * |μ ((r : ℂ) • E) - r * μ E| ≤ μ E := by
      have h := mul_le_mul_of_nonneg_left hb hnr.le
      have h1 : (n : ℝ) * ((1 / (n : ℝ)) * μ E) = μ E := by field_simp [ne_of_gt hnr]
      linarith
    linarith
  -- Step 2: Unique positive-homogeneous extension `μP` to the PSD cone (`c = hermBound A + 1`)
  let μP : Matrix (Fin d) (Fin d) ℂ → ℝ := fun A =>
    let c := hermBound A + 1
    c * μ (((c⁻¹ : ℝ) : ℂ) • A)
  have hscaled_eff : ∀ (A : Matrix (Fin d) (Fin d) ℂ) (c : ℝ),
      A.PosSemidef → hermBound A < c → IsEffect (((c⁻¹ : ℝ) : ℂ) • A) := by
    intro A c hA hc
    have hcpos : 0 < c := lt_of_le_of_lt (hermBound_nonneg A) hc
    refine ⟨posSemidef_real_smul hA (by positivity), ?_⟩
    have hshift := (hermitian_shift_posSemidef A hA.1 hc.le).2
    have h1 : 1 - ((c⁻¹ : ℝ) : ℂ) • A = ((c⁻¹ : ℝ) : ℂ) • ((c : ℂ) • 1 - A) := by
      rw [smul_sub, smul_smul]
      have hcc : ((c⁻¹ : ℝ) : ℂ) * (c : ℂ) = 1 := by
        rw [← Complex.ofReal_mul, inv_mul_cancel₀ (ne_of_gt hcpos), Complex.ofReal_one]
      rw [hcc, one_smul]
    rw [h1]; exact posSemidef_real_smul hshift (by positivity)
  have hμP_scale_indep : ∀ (A : Matrix (Fin d) (Fin d) ℂ) (c₁ c₂ : ℝ),
      A.PosSemidef → hermBound A < c₁ → hermBound A < c₂ →
      c₁ * μ (((c₁⁻¹ : ℝ) : ℂ) • A) = c₂ * μ (((c₂⁻¹ : ℝ) : ℂ) • A) := by
    intro A c₁ c₂ hA hc₁ hc₂
    have hc1p : 0 < c₁ := lt_of_le_of_lt (hermBound_nonneg A) hc₁
    have hc2p : 0 < c₂ := lt_of_le_of_lt (hermBound_nonneg A) hc₂
    have hle_case : ∀ (a b : ℝ), 0 < a → a ≤ b → hermBound A < a →
        a * μ (((a⁻¹ : ℝ) : ℂ) • A) = b * μ (((b⁻¹ : ℝ) : ℂ) • A) := by
      intro a b hap hab ha
      have hbp : 0 < b := lt_of_lt_of_le hap hab
      have heff := hscaled_eff A a hA ha
      have hratio : ((b⁻¹ : ℝ) : ℂ) • A = (((a / b : ℝ) : ℂ) • (((a⁻¹ : ℝ) : ℂ) • A)) := by
        rw [smul_smul]; congr 1
        rw [← Complex.ofReal_mul]; congr 1; field_simp [ne_of_gt hap, ne_of_gt hbp]
      rw [hratio, hreal_hom (a / b) _ (by positivity) ((div_le_one hbp).mpr hab) heff]
      field_simp [ne_of_gt hbp]
    rcases le_total c₁ c₂ with h | h
    · exact hle_case c₁ c₂ hc1p h hc₁
    · exact (hle_case c₂ c₁ hc2p h hc₂).symm
  have hμP_eq_of_eff : ∀ E, IsEffect E → μP E = μ E := by
    intro E hE
    let c := hermBound E + 1
    have hcpos : 0 < c := by linarith [hermBound_nonneg E]
    have hcinv_le : c⁻¹ ≤ 1 := inv_le_one_of_one_le₀ (by linarith [hermBound_nonneg E])
    change c * μ (((c⁻¹ : ℝ) : ℂ) • E) = μ E
    rw [hreal_hom c⁻¹ E (by positivity) hcinv_le hE]
    field_simp [ne_of_gt hcpos]
  have hμP_add : ∀ A B, A.PosSemidef → B.PosSemidef → μP (A + B) = μP A + μP B := by
    intro A B hA hB
    let C := hermBound A + hermBound B + hermBound (A + B) + 1
    have hCA : hermBound A < C := by linarith [hermBound_nonneg B, hermBound_nonneg (A + B)]
    have hCB : hermBound B < C := by linarith [hermBound_nonneg A, hermBound_nonneg (A + B)]
    have hCAB : hermBound (A + B) < C := by linarith [hermBound_nonneg A, hermBound_nonneg B]
    have hC2 : hermBound (A + B) < 2 * C := by linarith [hermBound_nonneg A, hermBound_nonneg B, hermBound_nonneg (A + B)]
    have hCA2 : hermBound A < 2 * C := by linarith [hermBound_nonneg A, hermBound_nonneg B, hermBound_nonneg (A + B)]
    have hCB2 : hermBound B < 2 * C := by linarith [hermBound_nonneg A, hermBound_nonneg B, hermBound_nonneg (A + B)]
    have h1 := hμP_scale_indep (A + B) (hermBound (A + B) + 1) (2 * C) (hA.add hB) (by linarith) hC2
    have h2 := hμP_scale_indep A (hermBound A + 1) (2 * C) hA (by linarith) hCA2
    have h3 := hμP_scale_indep B (hermBound B + 1) (2 * C) hB (by linarith) hCB2
    change (hermBound (A + B) + 1) * μ _ = (hermBound A + 1) * μ _ + (hermBound B + 1) * μ _
    rw [h1, h2, h3, ← mul_add, smul_add]
    congr 1
    have heA := hscaled_eff A (2 * C) hA hCA2
    have heB := hscaled_eff B (2 * C) hB hCB2
    have heAB := hscaled_eff (A + B) (2 * C) (hA.add hB) hC2
    rw [smul_add] at heAB
    exact hadd _ _ heA heB heAB
  have hμP_smul : ∀ (r : ℝ) (A : Matrix (Fin d) (Fin d) ℂ), 0 ≤ r → A.PosSemidef →
      μP ((r : ℂ) • A) = r * μP A := by
    intro r A hr hA
    by_cases hr0 : r = 0
    · subst hr0; simp [μP, hμ0]
    · have hrp : 0 < r := lt_of_le_of_ne hr (Ne.symm hr0)
      let c := hermBound A + 1
      have hcr : hermBound ((r : ℂ) • A) = r * hermBound A := by
        unfold hermBound
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun j _ => by simp [abs_of_pos hrp]
      have hrc_gt : hermBound ((r : ℂ) • A) < r * c := by rw [hcr]; nlinarith
      have h1 := hμP_scale_indep ((r : ℂ) • A) (hermBound ((r : ℂ) • A) + 1) (r * c)
        (posSemidef_real_smul hA hr) (by linarith) hrc_gt
      change (hermBound ((r : ℂ) • A) + 1) * μ _ = r * (c * μ _)
      rw [h1, mul_assoc]
      congr 1
      have hinv : (((r * c)⁻¹ : ℝ) : ℂ) • ((r : ℂ) • A) = ((c⁻¹ : ℝ) : ℂ) • A := by
        rw [smul_smul]; congr 1
        rw [← Complex.ofReal_mul]; congr 1; field_simp [ne_of_gt hrp]
      rw [hinv]
  -- Step 3: Unique ℝ-linear extension `μH` to ALL Hermitian matrices via `H = (c I + H) - c I`!
  let μH : Matrix (Fin d) (Fin d) ℂ → ℝ := fun H =>
    let c := hermBound H
    μP ((c : ℂ) • 1 + H) - c * μP 1
  have hμH_eq_diff : ∀ (H A B : Matrix (Fin d) (Fin d) ℂ),
      H.IsHermitian → A.PosSemidef → B.PosSemidef → H = A - B → μH H = μP A - μP B := by
    intro H A B hH hA hB hAB
    let c := hermBound H
    have hshift := (hermitian_shift_posSemidef H hH le_rfl).1
    have hsum : (c : ℂ) • 1 + H + B = A + (c : ℂ) • 1 := by rw [hAB]; abel
    have hL := hμP_add ((c : ℂ) • 1 + H) B hshift hB
    have hR := hμP_add A ((c : ℂ) • 1) hA (posSemidef_real_smul Matrix.PosSemidef.one (hermBound_nonneg H))
    rw [hsum] at hL
    have hc1 := hμP_smul c 1 (hermBound_nonneg H) Matrix.PosSemidef.one
    dsimp only [μH]
    linarith
  have hμH_on_psd : ∀ A, A.PosSemidef → μH A = μP A := by
    intro A hA
    have h := hμH_eq_diff A A 0 hA.1 hA Matrix.PosSemidef.zero (by abel)
    have h0 : μP 0 = 0 := hμP_eq_of_eff 0 hzero_eff |>.trans hμ0
    linarith
  have hμH_add : ∀ H₁ H₂, H₁.IsHermitian → H₂.IsHermitian → μH (H₁ + H₂) = μH H₁ + μH H₂ := by
    intro H₁ H₂ h1 h2
    have hA1 := (hermitian_shift_posSemidef H₁ h1 le_rfl).1
    have hA2 := (hermitian_shift_posSemidef H₂ h2 le_rfl).1
    have hB1 := posSemidef_real_smul (d := d) Matrix.PosSemidef.one (hermBound_nonneg H₁)
    have hB2 := posSemidef_real_smul (d := d) Matrix.PosSemidef.one (hermBound_nonneg H₂)
    have hsum := hμH_eq_diff (H₁ + H₂) (((hermBound H₁ : ℂ) • 1 + H₁) + ((hermBound H₂ : ℂ) • 1 + H₂))
      ((hermBound H₁ : ℂ) • 1 + (hermBound H₂ : ℂ) • 1) (h1.add h2) (hA1.add hA2) (hB1.add hB2) (by abel)
    have hm1 := hμH_eq_diff H₁ _ _ h1 hA1 hB1 (by abel)
    have hm2 := hμH_eq_diff H₂ _ _ h2 hA2 hB2 (by abel)
    rw [hsum, hμP_add _ _ hA1 hA2, hμP_add _ _ hB1 hB2]
    linarith
  have hμH_smul : ∀ (r : ℝ) (H : Matrix (Fin d) (Fin d) ℂ), H.IsHermitian →
      μH ((r : ℂ) • H) = r * μH H := by
    intro r H hH
    have hA := (hermitian_shift_posSemidef H hH le_rfl).1
    have hB := posSemidef_real_smul (d := d) Matrix.PosSemidef.one (hermBound_nonneg H)
    have hm := hμH_eq_diff H _ _ hH hA hB (by abel)
    have hrH : ((r : ℂ) • H).IsHermitian := by
      simp [Matrix.IsHermitian, Matrix.conjTranspose_smul, hH.eq]
    by_cases hr : 0 ≤ r
    · have h1 := hμH_eq_diff ((r : ℂ) • H) ((r : ℂ) • ((hermBound H : ℂ) • 1 + H))
        ((r : ℂ) • ((hermBound H : ℂ) • 1)) hrH (posSemidef_real_smul hA hr)
        (posSemidef_real_smul hB hr) (by rw [← smul_sub]; congr 1; abel)
      rw [h1, hμP_smul r _ hr hA, hμP_smul r _ hr hB, hm]; ring
    · have hnr : 0 ≤ -r := by linarith
      have h1 := hμH_eq_diff ((r : ℂ) • H) (((-r : ℝ) : ℂ) • ((hermBound H : ℂ) • 1))
        (((-r : ℝ) : ℂ) • ((hermBound H : ℂ) • 1 + H)) hrH (posSemidef_real_smul hB hnr)
        (posSemidef_real_smul hA hnr) (by simp only [Complex.ofReal_neg, neg_smul, smul_add]; abel)
      rw [h1, hμP_smul (-r) _ hnr hB, hμP_smul (-r) _ hnr hA, hm]; ring
  have hμH_sum : ∀ (s : Finset (Fin d)) (f : Fin d → Matrix (Fin d) (Fin d) ℂ),
      (∀ i ∈ s, (f i).IsHermitian) → μH (∑ i ∈ s, f i) = ∑ i ∈ s, μH (f i) := by
    intro s f hf
    classical
    induction s using Finset.induction_on with
    | empty =>
      simp only [Finset.sum_empty]
      have h0 : μH 0 = μP 0 := hμH_on_psd 0 Matrix.PosSemidef.zero
      rw [h0, hμP_eq_of_eff 0 hzero_eff, hμ0]
    | @insert a s ha ih =>
      have hf_a : (f a).IsHermitian := hf a (Finset.mem_insert_self a s)
      have hf_s : (∑ i ∈ s, f i).IsHermitian := by
        simpa [Matrix.IsHermitian, Matrix.conjTranspose_sum] using
          Finset.sum_congr rfl fun i hi => (hf i (Finset.mem_insert_of_mem hi)).eq
      rw [Finset.sum_insert ha, Finset.sum_insert ha, hμH_add _ _ hf_a hf_s,
        ih fun i hi => hf i (Finset.mem_insert_of_mem hi)]
  -- Step 4: Construct the density matrix `ρ` EXPLICITLY via elementary Hermitian basis matrices!
  let hermSym : Fin d → Fin d → Matrix (Fin d) (Fin d) ℂ := fun i j =>
    Matrix.single i j 1 + Matrix.single j i 1
  let hermSkew : Fin d → Fin d → Matrix (Fin d) (Fin d) ℂ := fun i j =>
    Complex.I • Matrix.single i j 1 - Complex.I • Matrix.single j i 1
  have hsingleH : ∀ i j : Fin d, (Matrix.single i j (1 : ℂ))ᴴ = Matrix.single j i 1 := fun i j => by
    ext a b; simp [Matrix.conjTranspose_apply, Matrix.single, and_comm]
  have hSymH : ∀ i j, (hermSym i j).IsHermitian := fun i j => by
    simp [hermSym, Matrix.IsHermitian, Matrix.conjTranspose_add, hsingleH, add_comm]
  have hSkewH : ∀ i j, (hermSkew i j).IsHermitian := fun i j => by
    simp only [hermSkew, Matrix.IsHermitian, Matrix.conjTranspose_sub, Matrix.conjTranspose_smul,
      hsingleH, Complex.star_def, Complex.conj_I, neg_smul, sub_neg_eq_add]
    abel
  let ρ : Matrix (Fin d) (Fin d) ℂ := Matrix.of fun j i =>
    ⟨(1 / 2) * μH (hermSym i j), -(1 / 2) * μH (hermSkew i j)⟩
  have hρH : ρ.IsHermitian := by
    ext i j
    have hsym_comm : hermSym j i = hermSym i j := by unfold hermSym; abel
    have hskew_anti : hermSkew j i = ((-1 : ℝ) : ℂ) • hermSkew i j := by
      unfold hermSkew; ext a b; simp
    have hskew_neg : μH (hermSkew j i) = -μH (hermSkew i j) := by
      rw [hskew_anti, hμH_smul (-1) _ (hSkewH i j)]; ring
    apply Complex.ext
    · simp [ρ, Matrix.conjTranspose_apply, hsym_comm]
    · simp [ρ, Matrix.conjTranspose_apply, hskew_neg]
  -- Exact Riesz representation on EVERY Hermitian matrix `H`: `μH H = (ρ * H).trace.re`!
  have hriesz : ∀ H : Matrix (Fin d) (Fin d) ℂ, H.IsHermitian → μH H = (ρ * H).trace.re := by
    intro H hH
    have hdecomp : H = ((1 / 2 : ℝ) : ℂ) •
        ∑ i : Fin d, ∑ j : Fin d,
          (((H i j).re : ℂ) • hermSym i j + ((H i j).im : ℂ) • hermSkew i j) := by
      ext a b
      simp only [Matrix.smul_apply, Matrix.sum_apply, Matrix.add_apply, smul_eq_mul,
        hermSym, hermSkew, Matrix.sub_apply, Matrix.single, Matrix.of_apply]
      have hba : H b a = star (H a b) := by
        have h := congrFun (congrFun hH b) a
        simpa [Matrix.conjTranspose_apply] using h.symm
      have hsum_eval : (∑ i : Fin d, ∑ j : Fin d,
          ((H i j).re * ((if i = a ∧ j = b then (1 : ℂ) else 0) + (if j = a ∧ i = b then 1 else 0)) +
           (H i j).im * (Complex.I * (if i = a ∧ j = b then 1 else 0) -
                         Complex.I * (if j = a ∧ i = b then 1 else 0)))) =
          2 * H a b := by
        have hsplit : ∀ i j : Fin d,
            ((H i j).re * ((if i = a ∧ j = b then (1 : ℂ) else 0) + (if j = a ∧ i = b then 1 else 0)) +
             (H i j).im * (Complex.I * (if i = a ∧ j = b then 1 else 0) -
                           Complex.I * (if j = a ∧ i = b then 1 else 0))) =
            (if i = a ∧ j = b then ((H i j).re : ℂ) + (H i j).im * Complex.I else 0) +
            (if j = a ∧ i = b then ((H i j).re : ℂ) - (H i j).im * Complex.I else 0) := by
          intro i j; split_ifs <;> ring
        simp_rw [hsplit, Finset.sum_add_distrib]
        have h1 : (∑ i : Fin d, ∑ j : Fin d,
            if i = a ∧ j = b then ((H i j).re : ℂ) + (H i j).im * Complex.I else 0) = H a b := by
          have hs : ∀ i : Fin d, (∑ j : Fin d,
              if i = a ∧ j = b then ((H i j).re : ℂ) + (H i j).im * Complex.I else 0) =
              if i = a then ((H i b).re : ℂ) + (H i b).im * Complex.I else 0 := fun i => by
            by_cases hi : i = a <;> simp [hi]
          simp_rw [hs]; simp [Complex.re_add_im]
        have h2 : (∑ i : Fin d, ∑ j : Fin d,
            if j = a ∧ i = b then ((H i j).re : ℂ) - (H i j).im * Complex.I else 0) = H a b := by
          have hs : ∀ i : Fin d, (∑ j : Fin d,
              if j = a ∧ i = b then ((H i j).re : ℂ) - (H i j).im * Complex.I else 0) =
              if i = b then ((H i a).re : ℂ) - (H i a).im * Complex.I else 0 := fun i => by
            by_cases hi : i = b <;> simp [hi]
          simp_rw [hs]; simp only [Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte, hba]
          apply Complex.ext <;> simp
        rw [h1, h2]; ring
      rw [hsum_eval]; push_cast; ring
    have hterm_reH : ∀ i j : Fin d, (((H i j).re : ℂ) • hermSym i j).IsHermitian := fun i j => by
      simp [Matrix.IsHermitian, Matrix.conjTranspose_smul, (hSymH i j).eq]
    have hterm_imH : ∀ i j : Fin d, (((H i j).im : ℂ) • hermSkew i j).IsHermitian := fun i j => by
      simp [Matrix.IsHermitian, Matrix.conjTranspose_smul, (hSkewH i j).eq]
    have hinnerH : ∀ i : Fin d, (∑ j : Fin d,
        (((H i j).re : ℂ) • hermSym i j + ((H i j).im : ℂ) • hermSkew i j)).IsHermitian := fun i => by
      have htermH : ∀ j : Fin d,
          ((((H i j).re : ℂ) • hermSym i j + ((H i j).im : ℂ) • hermSkew i j)).IsHermitian := fun j =>
        (hterm_reH i j).add (hterm_imH i j)
      simpa [Matrix.IsHermitian, Matrix.conjTranspose_sum] using
        Finset.sum_congr rfl fun j _ => (htermH j).eq
    have houterH : (∑ i : Fin d, ∑ j : Fin d,
        (((H i j).re : ℂ) • hermSym i j + ((H i j).im : ℂ) • hermSkew i j)).IsHermitian := by
      simpa [Matrix.IsHermitian, Matrix.conjTranspose_sum] using
        Finset.sum_congr rfl fun i _ => (hinnerH i).eq
    have hsum_outer := hμH_sum Finset.univ
      (fun i : Fin d => ∑ j : Fin d, (((H i j).re : ℂ) • hermSym i j + ((H i j).im : ℂ) • hermSkew i j))
      (fun i _ => hinnerH i)
    conv_lhs => rw [hdecomp]
    rw [hμH_smul (1 / 2) _ houterH, hsum_outer]
    have hterm_eval : ∀ i : Fin d,
        μH (∑ j : Fin d, (((H i j).re : ℂ) • hermSym i j + ((H i j).im : ℂ) • hermSkew i j)) =
        ∑ j : Fin d, ((H i j).re * μH (hermSym i j) + (H i j).im * μH (hermSkew i j)) := by
      intro i
      have hsum_inner := hμH_sum Finset.univ
        (fun j : Fin d => (((H i j).re : ℂ) • hermSym i j + ((H i j).im : ℂ) • hermSkew i j))
        (fun j _ => (hterm_reH i j).add (hterm_imH i j))
      rw [hsum_inner]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [hμH_add _ _ (hterm_reH i j) (hterm_imH i j),
        hμH_smul _ _ (hSymH i j), hμH_smul _ _ (hSkewH i j)]
    simp_rw [hterm_eval]
    simp only [Matrix.trace, Matrix.diag, Matrix.mul_apply, Complex.re_sum, Finset.mul_sum]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun j _ => ?_
    refine Finset.sum_congr rfl fun i _ => ?_
    simp [ρ]; ring
  -- Step 5: Certify `ρ.PosSemidef`, `ρ.trace = 1`, `∀ E, IsEffect E → μ E = bornProb ρ E`, and uniqueness!
  have hborn : ∀ E, IsEffect E → μ E = bornProb ρ E := by
    intro E hE
    rw [← hμP_eq_of_eff E hE, ← hμH_on_psd E hE.1, hriesz E hE.1.1]
    rfl
  have hρ_psd : ρ.PosSemidef := by
    refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hρH fun x => ?_
    have him := (hermitian_quadratic_real_and_bound ρ hρH x).1
    rw [Complex.le_def]
    refine ⟨?_, him.symm⟩
    by_cases hx : x = 0
    · subst hx; simp
    · have hnx_pos : 0 < ∑ i : Fin d, Complex.normSq (x i) := by
        obtain ⟨k, hk⟩ : ∃ k : Fin d, x k ≠ 0 := by
          by_contra hall; push Not at hall; exact hx (funext hall)
        have hpos_k : 0 < Complex.normSq (x k) := Complex.normSq_pos.mpr hk
        exact lt_of_lt_of_le hpos_k
          (Finset.single_le_sum (f := fun i => Complex.normSq (x i))
            (fun i _ => Complex.normSq_nonneg _) (Finset.mem_univ k))
      let s : ℝ := Real.sqrt (∑ i : Fin d, Complex.normSq (x i))
      have hs_pos : 0 < s := Real.sqrt_pos.mpr hnx_pos
      let u : Fin d → ℂ := fun i => ((s⁻¹ : ℝ) : ℂ) * x i
      have hu_norm : dotProduct (star u) u = 1 := by
        simp only [u, dotProduct, Pi.star_apply, star_mul', Complex.star_def, Complex.conj_ofReal]
        have h1 : (∑ i : Fin d, ((s⁻¹ : ℝ) : ℂ) * (starRingEnd ℂ) (x i) * (((s⁻¹ : ℝ) : ℂ) * x i)) =
            ((s⁻¹ * s⁻¹ : ℝ) : ℂ) * ((∑ i : Fin d, Complex.normSq (x i) : ℝ) : ℂ) := by
          rw [Complex.ofReal_sum, Finset.mul_sum]
          refine Finset.sum_congr rfl fun i _ => ?_
          rw [Complex.ofReal_mul, ← Complex.mul_conj]; ring
        rw [h1, ← Complex.ofReal_mul]
        have hsq : s * s = ∑ i : Fin d, Complex.normSq (x i) := Real.mul_self_sqrt hnx_pos.le
        have hval : s⁻¹ * s⁻¹ * (∑ i : Fin d, Complex.normSq (x i)) = 1 := by
          rw [← hsq]; field_simp [ne_of_gt hs_pos]
        rw [hval, Complex.ofReal_one]
      have hP_eff := rankOne_isEffect u hu_norm
      have hP_nn : 0 ≤ (ρ * Matrix.vecMulVec u (star u)).trace.re := by
        have h1 := hnonneg _ hP_eff
        rwa [hborn _ hP_eff] at h1
      have htr_quad : (ρ * Matrix.vecMulVec u (star u)).trace = star u ⬝ᵥ (ρ *ᵥ u) := by
        simp only [Matrix.trace, Matrix.diag, Matrix.mul_apply, Matrix.vecMulVec_apply,
          dotProduct, Matrix.mulVec, Pi.star_apply, Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
      have hscale : star u ⬝ᵥ (ρ *ᵥ u) = ((s⁻¹ * s⁻¹ : ℝ) : ℂ) * (star x ⬝ᵥ (ρ *ᵥ x)) := by
        simp only [u, dotProduct, Matrix.mulVec, Pi.star_apply, star_mul', Complex.star_def,
          Complex.conj_ofReal, Finset.mul_sum, Complex.ofReal_mul]
        refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
      rw [htr_quad, hscale, Complex.re_ofReal_mul] at hP_nn
      exact nonneg_of_mul_nonneg_right hP_nn (by positivity)
  have hρ_trace : ρ.trace = 1 := by
    have h1_eff : IsEffect (1 : Matrix (Fin d) (Fin d) ℂ) :=
      ⟨Matrix.PosSemidef.one, by simpa using Matrix.PosSemidef.zero⟩
    have hre : ρ.trace.re = 1 := by
      have h := hborn 1 h1_eff
      simp only [bornProb, Matrix.mul_one, hnorm] at h
      exact h.symm
    have him : ρ.trace.im = 0 := by
      simp only [Matrix.trace, Matrix.diag, Complex.im_sum]
      refine Finset.sum_eq_zero fun i _ => ?_
      have hi : star (ρ i i) = ρ i i := by
        have h := congrFun (congrFun hρH i) i
        simpa [Matrix.conjTranspose_apply] using h
      have h2 := congrArg Complex.im hi
      simp at h2; linarith
    exact Complex.ext hre him
  refine ⟨ρ, ⟨hρ_psd, hρ_trace, hborn⟩, ?_⟩
  -- Uniqueness: `((ρ' - ρ) * (ρ' - ρ)).trace.re = ∑_{i,j} ‖(ρ' - ρ) i j‖² = 0 ⇒ ρ' = ρ`!
  rintro ρ' ⟨hρ'_psd, _, hborn'⟩
  have hdiff_H : (ρ' - ρ).IsHermitian := hρ'_psd.1.sub hρH
  let c := hermBound (ρ' - ρ) + 1
  have hcpos : 0 < c := by linarith [hermBound_nonneg (ρ' - ρ)]
  let A : Matrix (Fin d) (Fin d) ℂ := (c : ℂ) • 1 + (ρ' - ρ)
  have hA_psd : A.PosSemidef := (hermitian_shift_posSemidef (ρ' - ρ) hdiff_H (by linarith)).1
  let B : Matrix (Fin d) (Fin d) ℂ := (c : ℂ) • 1
  have hB_psd : B.PosSemidef := posSemidef_real_smul Matrix.PosSemidef.one hcpos.le
  let C : ℝ := hermBound A + hermBound B + 1
  have hCpos : 0 < C := by linarith [hermBound_nonneg A, hermBound_nonneg B]
  have hA_eff : IsEffect (((C⁻¹ : ℝ) : ℂ) • A) :=
    hscaled_eff A C hA_psd (by linarith [hermBound_nonneg B])
  have hB_eff : IsEffect (((C⁻¹ : ℝ) : ℂ) • B) :=
    hscaled_eff B C hB_psd (by linarith [hermBound_nonneg A])
  have heq_A : bornProb ρ' (((C⁻¹ : ℝ) : ℂ) • A) = bornProb ρ (((C⁻¹ : ℝ) : ℂ) • A) := by
    rw [← hborn' _ hA_eff, hborn _ hA_eff]
  have heq_B : bornProb ρ' (((C⁻¹ : ℝ) : ℂ) • B) = bornProb ρ (((C⁻¹ : ℝ) : ℂ) • B) := by
    rw [← hborn' _ hB_eff, hborn _ hB_eff]
  have htr_zero : ((ρ' - ρ) * (ρ' - ρ)).trace.re = 0 := by
    have hAB : ρ' - ρ = A - B := by simp [A, B]
    have hscale_tr : ∀ M : Matrix (Fin d) (Fin d) ℂ,
        bornProb ρ' (((C⁻¹ : ℝ) : ℂ) • M) - bornProb ρ (((C⁻¹ : ℝ) : ℂ) • M) =
        C⁻¹ * (((ρ' - ρ) * M).trace.re) := by
      intro M
      unfold bornProb
      rw [Matrix.mul_smul, Matrix.mul_smul, Matrix.trace_smul, Matrix.trace_smul, smul_eq_mul,
        smul_eq_mul, Complex.re_ofReal_mul, Complex.re_ofReal_mul, sub_mul, Matrix.trace_sub,
        Complex.sub_re]
      ring
    have hA0 : ((ρ' - ρ) * A).trace.re = 0 := by
      have h := hscale_tr A
      rw [heq_A, sub_self] at h
      rcases mul_eq_zero.mp h.symm with hinv0 | h0
      · exfalso; exact inv_ne_zero (ne_of_gt hCpos) hinv0
      · exact h0
    have hB0 : ((ρ' - ρ) * B).trace.re = 0 := by
      have h := hscale_tr B
      rw [heq_B, sub_self] at h
      rcases mul_eq_zero.mp h.symm with hinv0 | h0
      · exfalso; exact inv_ne_zero (ne_of_gt hCpos) hinv0
      · exact h0
    have hmul : (ρ' - ρ) * (ρ' - ρ) = (ρ' - ρ) * A - (ρ' - ρ) * B := by
      rw [← mul_sub, ← hAB]
    rw [hmul, Matrix.trace_sub, Complex.sub_re, hA0, hB0, sub_self]
  have hfrob : ((ρ' - ρ) * (ρ' - ρ)).trace.re = ∑ i : Fin d, ∑ j : Fin d, Complex.normSq ((ρ' - ρ) i j) := by
    simp only [Matrix.trace, Matrix.diag, Matrix.mul_apply, Complex.re_sum]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    have hji : (ρ' - ρ) j i = star ((ρ' - ρ) i j) := by
      have h := congrFun (congrFun hdiff_H j) i
      simpa [Matrix.conjTranspose_apply] using h.symm
    rw [hji, Complex.star_def, Complex.mul_conj, Complex.ofReal_re]
  rw [hfrob] at htr_zero
  have hall_zero : ∀ i j : Fin d, (ρ' - ρ) i j = 0 := by
    intro i j
    have hi : ∑ k : Fin d, Complex.normSq ((ρ' - ρ) i k) = 0 := by
      have hle : ∑ k : Fin d, Complex.normSq ((ρ' - ρ) i k) ≤
          ∑ a : Fin d, ∑ b : Fin d, Complex.normSq ((ρ' - ρ) a b) :=
        Finset.single_le_sum (f := fun a => ∑ b : Fin d, Complex.normSq ((ρ' - ρ) a b))
          (fun a _ => Finset.sum_nonneg fun b _ => Complex.normSq_nonneg _) (Finset.mem_univ i)
      have hnn : 0 ≤ ∑ k : Fin d, Complex.normSq ((ρ' - ρ) i k) :=
        Finset.sum_nonneg fun k _ => Complex.normSq_nonneg _
      linarith
    have hij : Complex.normSq ((ρ' - ρ) i j) = 0 := by
      have hle : Complex.normSq ((ρ' - ρ) i j) ≤ ∑ k : Fin d, Complex.normSq ((ρ' - ρ) i k) :=
        Finset.single_le_sum (f := fun k => Complex.normSq ((ρ' - ρ) i k))
          (fun k _ => Complex.normSq_nonneg _) (Finset.mem_univ j)
      linarith [Complex.normSq_nonneg ((ρ' - ρ) i j)]
    exact Complex.normSq_eq_zero.mp hij
  ext i j
  exact sub_eq_zero.mp (hall_zero i j)

/-- **Converse & Non-Vacuity of Busch–Gleason:** Every density matrix `ρ` (`ρ.PosSemidef ∧ ρ.trace = 1`)
induces a valid normalized, nonnegative, finitely additive effect probability measure `bornProb ρ`,
witnessed concretely on `d = 2` by `|0⟩⟨0|` and `(1/2) • 1`! -/
theorem bornProb_satisfies_busch_axioms {d : ℕ} (ρ : Matrix (Fin d) (Fin d) ℂ)
    (hρ_psd : ρ.PosSemidef) (hρ_tr : ρ.trace = 1) :
    bornProb ρ 1 = 1 ∧
    (∀ E, IsEffect E → 0 ≤ bornProb ρ E) ∧
    (∀ E F, IsEffect E → IsEffect F → IsEffect (E + F) → bornProb ρ (E + F) = bornProb ρ E + bornProb ρ F) := by
  refine ⟨by unfold bornProb; rw [Matrix.mul_one, hρ_tr]; simp, ?_, ?_⟩
  · -- `0 ≤ (ρ * E).trace.re` for ANY two PSD matrices `ρ, E` via `E.PosSemidef` spectral/rank-1?
    -- Use Mathlib's `Matrix.IsHermitian.spectral_theorem` on `E.1`!
    intro E hE
    unfold bornProb
    have hE_herm : E.IsHermitian := hE.1.1
    let U := hE_herm.eigenvectorUnitary
    let ev := hE_herm.eigenvalues
    have hspec : E = (U : Matrix (Fin d) (Fin d) ℂ) * Matrix.diagonal (RCLike.ofReal ∘ ev) *
        (U : Matrix (Fin d) (Fin d) ℂ)ᴴ := by
      simpa [U, ev, Unitary.conjStarAlgAut_apply, Matrix.star_eq_conjTranspose] using hE_herm.spectral_theorem
    have hev_nn : ∀ k : Fin d, 0 ≤ ev k := fun k => hE.1.eigenvalues_nonneg k
    have htr : (ρ * E).trace = ∑ k : Fin d, (ev k : ℂ) *
        (star (fun i => (U : Matrix (Fin d) (Fin d) ℂ) i k) ⬝ᵥ
          (ρ *ᵥ (fun i => (U : Matrix (Fin d) (Fin d) ℂ) i k))) := by
      rw [hspec]
      have hcyc : (ρ * ((U : Matrix (Fin d) (Fin d) ℂ) * Matrix.diagonal (RCLike.ofReal ∘ ev) *
          (U : Matrix (Fin d) (Fin d) ℂ)ᴴ)).trace =
          (((U : Matrix (Fin d) (Fin d) ℂ)ᴴ * ρ * (U : Matrix (Fin d) (Fin d) ℂ)) *
            Matrix.diagonal (RCLike.ofReal ∘ ev)).trace := by
        rw [← Matrix.mul_assoc, ← Matrix.mul_assoc, Matrix.trace_mul_cycle]
        simp only [Matrix.mul_assoc]
      rw [hcyc]
      simp only [Matrix.trace, Matrix.diag, Matrix.mul_apply, Matrix.diagonal_apply, mul_ite,
        mul_zero, Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte, Function.comp_apply,
        RCLike.ofReal_eq_complex_ofReal]
      refine Finset.sum_congr rfl fun k _ => ?_
      rw [mul_comm]
      congr 1
      simp only [Matrix.conjTranspose_apply, dotProduct, Matrix.mulVec,
        Pi.star_apply, Finset.sum_mul, Finset.mul_sum]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
    rw [htr, Complex.re_sum]
    refine Finset.sum_nonneg fun k _ => ?_
    rw [Complex.re_ofReal_mul]
    have hq := hρ_psd.dotProduct_mulVec_nonneg (fun i => (U : Matrix (Fin d) (Fin d) ℂ) i k)
    exact mul_nonneg (hev_nn k) (Complex.le_def.mp hq).1
  · intro E F _ _ _
    unfold bornProb
    rw [mul_add, Matrix.trace_add, Complex.add_re]

/-- Universal `d ≥ 1` non-vacuity witness: for EVERY `d ≥ 1`, the maximally mixed state `(1/d) • 1`
is a valid density matrix (`PosSemidef ∧ trace = 1`), hence `bornProb ((1/d) • 1)` satisfies all
Busch–Gleason axioms non-vacuously in every positive finite dimension! -/
lemma maximally_mixed_witness_all_pos_dim (d : ℕ) (hd : 0 < d) :
    let ρ_d : Matrix (Fin d) (Fin d) ℂ := ((1 / (d : ℝ) : ℝ) : ℂ) • (1 : Matrix (Fin d) (Fin d) ℂ)
    ρ_d.PosSemidef ∧ ρ_d.trace = 1 := by
  dsimp only
  have hd_ne : (d : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hd)
  refine ⟨posSemidef_real_smul Matrix.PosSemidef.one (by positivity), ?_⟩
  simp only [Matrix.trace_smul, Matrix.trace_one, Fintype.card_fin, smul_eq_mul]
  push_cast
  field_simp [hd_ne]

/-- Concrete `d = 2` qubit density-matrix witnesses (`|0⟩⟨0|` pure & `(1/2) • 1` maximally mixed). -/
lemma qubit_density_matrix_witnesses :
    let ρ_pure : Matrix (Fin 2) (Fin 2) ℂ := !![1, 0; 0, 0]
    let ρ_mix : Matrix (Fin 2) (Fin 2) ℂ := ((1 / 2 : ℝ) : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ)
    ρ_pure.PosSemidef ∧ ρ_pure.trace = 1 ∧
    ρ_mix.PosSemidef ∧ ρ_mix.trace = 1 ∧
    bornProb ρ_pure ρ_pure = 1 ∧ bornProb ρ_mix ρ_pure = 1 / 2 := by
  dsimp only
  have hpure_eq : (!![1, 0; 0, 0] : Matrix (Fin 2) (Fin 2) ℂ) = Matrix.vecMulVec ![1, 0] (star ![1, 0]) := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.vecMulVec_apply]
  have hpure_psd : (!![1, 0; 0, 0] : Matrix (Fin 2) (Fin 2) ℂ).PosSemidef := by
    rw [hpure_eq]
    exact (rankOne_isEffect ![1, 0] (by simp [dotProduct, Fin.sum_univ_two])).1
  have hmix_psd : (((1 / 2 : ℝ) : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ)).PosSemidef :=
    posSemidef_real_smul Matrix.PosSemidef.one (by norm_num)
  refine ⟨hpure_psd, ?_, hmix_psd, ?_, ?_, ?_⟩
  · simp [Matrix.trace, Fin.sum_univ_two]
  · simp [Matrix.trace]
  · unfold bornProb; simp [Matrix.trace, Fin.sum_univ_two]
  · unfold bornProb; simp [Matrix.trace, Fin.sum_univ_two]

/-! ### Part 3b: Exact Kähler Complexification (`ℝ^{2n} ≅ ℂ^n`) & Multi-Particle Dimension Boundary -/

/-- Kähler complexification map `ℝ^n × ℝ^n → ℂ^n`: `ψ_i = (q_i + i p_i) / √2`. -/
def kaehlerZip {n : ℕ} (q p : Fin n → ℝ) : Fin n → ℂ :=
  fun i => ((1 / Real.sqrt 2 : ℝ) : ℂ) * ((q i : ℂ) + Complex.I * (p i : ℂ))

/-- Real-to-complex lift of a real matrix `H_op : Matrix (Fin n) (Fin n) ℝ`. -/
def realMatToComplex {n : ℕ} (H_op : Matrix (Fin n) (Fin n) ℝ) : Matrix (Fin n) (Fin n) ℂ :=
  H_op.map (algebraMap ℝ ℂ)

/-- **Exact Kähler Complexification Dictionary & Hamilton ↔ Schrödinger ODE Equivalence:**
For ANY real symmetric operator `H_op : Matrix (Fin n) (Fin n) ℝ` (`H_opᵀ = H_op`):
1. Exact norm & energy dictionary:
   `⟨ψ, ψ⟩ = (1/2)(‖q‖² + ‖p‖²)` and `⟨ψ, H_op ψ⟩ = (1/2)(qᵀ H_op q + pᵀ H_op p)`;
2. Exact ODE equivalence: for curves `q, p : ℝ → Fin n → ℝ` with `ψ(t) := kaehlerZip (q t) (p t)`,
   real Hamilton equations `q'(t) = H_op *ᵥ p(t)` and `p'(t) = -(H_op *ᵥ q(t))` hold **if and only if**
   the Schrödinger equation `ψ'_i(t) = -i (H_op_ℂ *ᵥ ψ(t)) i` (equivalent to `i ψ' = H_op ψ`) holds;
3. Exact probability-norm conservation: along any solution,
   `HasDerivAt (fun u => (dotProduct (star (ψ u)) (ψ u)).re) 0 t`! -/
theorem kaehler_energy_norm_and_schrodinger_equivalence {n : ℕ}
    (H_op : Matrix (Fin n) (Fin n) ℝ) (hH : H_opᵀ = H_op) :
    (∀ q p : Fin n → ℝ,
      dotProduct (star (kaehlerZip q p)) (kaehlerZip q p) =
        (((1 / 2 : ℝ) * (dotProduct q q + dotProduct p p) : ℝ) : ℂ) ∧
      dotProduct (star (kaehlerZip q p)) (realMatToComplex H_op *ᵥ kaehlerZip q p) =
        (((1 / 2 : ℝ) * (dotProduct q (H_op *ᵥ q) + dotProduct p (H_op *ᵥ p)) : ℝ) : ℂ)) ∧
    (∀ (q p : ℝ → Fin n → ℝ) (t : ℝ),
      ((∀ i : Fin n, HasDerivAt (fun u => q u i) ((H_op *ᵥ p t) i) t) ∧
       (∀ i : Fin n, HasDerivAt (fun u => p u i) (-((H_op *ᵥ q t) i)) t)) ↔
      (∀ i : Fin n, HasDerivAt (fun u => kaehlerZip (q u) (p u) i)
        ((-Complex.I) * (realMatToComplex H_op *ᵥ kaehlerZip (q t) (p t)) i) t)) ∧
    (∀ (q p : ℝ → Fin n → ℝ) (t : ℝ),
      (∀ i : Fin n, HasDerivAt (fun u => q u i) ((H_op *ᵥ p t) i) t) →
      (∀ i : Fin n, HasDerivAt (fun u => p u i) (-((H_op *ᵥ q t) i)) t) →
      HasDerivAt (fun u => (dotProduct (star (kaehlerZip (q u) (p u))) (kaehlerZip (q u) (p u))).re) 0 t) := by
  have hsq2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hsqrt2_ne : Real.sqrt 2 ≠ 0 := Real.sqrt_ne_zero'.mpr (by norm_num)
  have hinv2 : ((1 / Real.sqrt 2 : ℝ) : ℂ) * ((1 / Real.sqrt 2 : ℝ) : ℂ) = ((1 / 2 : ℝ) : ℂ) := by
    rw [← Complex.ofReal_mul]; congr 1; field_simp [hsqrt2_ne]; rw [hsq2]
  have hdict : ∀ q p : Fin n → ℝ,
      dotProduct (star (kaehlerZip q p)) (kaehlerZip q p) =
        (((1 / 2 : ℝ) * (dotProduct q q + dotProduct p p) : ℝ) : ℂ) ∧
      dotProduct (star (kaehlerZip q p)) (realMatToComplex H_op *ᵥ kaehlerZip q p) =
        (((1 / 2 : ℝ) * (dotProduct q (H_op *ᵥ q) + dotProduct p (H_op *ᵥ p)) : ℝ) : ℂ) := by
    intro q p
    refine ⟨?_, ?_⟩
    · simp only [dotProduct, kaehlerZip, Pi.star_apply, star_mul', star_add, Complex.star_def,
        Complex.conj_ofReal, Complex.conj_I, Complex.ofReal_mul, Complex.ofReal_add,
        Complex.ofReal_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun i _ => ?_
      have hterm : ((1 / Real.sqrt 2 : ℝ) : ℂ) * ((q i : ℂ) + -Complex.I * (p i : ℂ)) *
          (((1 / Real.sqrt 2 : ℝ) : ℂ) * ((q i : ℂ) + Complex.I * (p i : ℂ))) =
          (((1 / Real.sqrt 2 : ℝ) : ℂ) * ((1 / Real.sqrt 2 : ℝ) : ℂ)) *
          ((q i : ℂ) * (q i : ℂ) + (p i : ℂ) * (p i : ℂ)) := by
        have hI2 : Complex.I * Complex.I = -1 := Complex.I_mul_I
        linear_combination -(p i : ℂ) * (p i : ℂ) * ((1 / Real.sqrt 2 : ℝ) : ℂ) *
          ((1 / Real.sqrt 2 : ℝ) : ℂ) * hI2
      rw [hterm, hinv2]
    · simp only [dotProduct, Matrix.mulVec, kaehlerZip, realMatToComplex, Matrix.map_apply,
        Complex.coe_algebraMap, Pi.star_apply, star_mul', star_add, Complex.star_def,
        Complex.conj_ofReal, Complex.conj_I, Complex.ofReal_mul, Complex.ofReal_add,
        Complex.ofReal_sum, Finset.mul_sum]
      -- Split cross terms `i (q_i H_{ij} p_j - p_i H_{ij} q_j)` which cancel by `H_opᵀ = H_op`!
      have hcross : (∑ i : Fin n, ∑ j : Fin n,
          ((H_op i j : ℂ) * ((q i : ℂ) * (p j : ℂ) - (p i : ℂ) * (q j : ℂ)))) = 0 := by
        have hsymm : ∀ i j : Fin n, H_op j i = H_op i j := fun i j =>
          congrFun (congrFun hH i) j
        have hsub : (∑ i : Fin n, ∑ j : Fin n, (H_op i j : ℂ) * ((q i : ℂ) * (p j : ℂ))) =
            ∑ i : Fin n, ∑ j : Fin n, (H_op i j : ℂ) * ((p i : ℂ) * (q j : ℂ)) := by
          rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
          rw [hsymm j i]; ring
        have hexp : (∑ i : Fin n, ∑ j : Fin n,
            ((H_op i j : ℂ) * ((q i : ℂ) * (p j : ℂ) - (p i : ℂ) * (q j : ℂ)))) =
            (∑ i : Fin n, ∑ j : Fin n, (H_op i j : ℂ) * ((q i : ℂ) * (p j : ℂ))) -
            (∑ i : Fin n, ∑ j : Fin n, (H_op i j : ℂ) * ((p i : ℂ) * (q j : ℂ))) := by
          simp_rw [mul_sub, Finset.sum_sub_distrib]
        rw [hexp, hsub, sub_self]
      have hrecomb : (∑ i : Fin n, ∑ j : Fin n,
          ((1 / Real.sqrt 2 : ℝ) : ℂ) * ((q i : ℂ) + -Complex.I * (p i : ℂ)) *
          ((H_op i j : ℂ) * (((1 / Real.sqrt 2 : ℝ) : ℂ) * ((q j : ℂ) + Complex.I * (p j : ℂ))))) =
          ((1 / 2 : ℝ) : ℂ) * (∑ i : Fin n, ∑ j : Fin n, (H_op i j : ℂ) * ((q i : ℂ) * (q j : ℂ) + (p i : ℂ) * (p j : ℂ))) +
          ((1 / 2 : ℝ) : ℂ) * Complex.I * (∑ i : Fin n, ∑ j : Fin n, (H_op i j : ℂ) * ((q i : ℂ) * (p j : ℂ) - (p i : ℂ) * (q j : ℂ))) := by
        simp only [Finset.mul_sum, ← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
        have hI2 : Complex.I * Complex.I = -1 := Complex.I_mul_I
        calc ((1 / Real.sqrt 2 : ℝ) : ℂ) * ((q i : ℂ) + -Complex.I * (p i : ℂ)) *
              ((H_op i j : ℂ) * (((1 / Real.sqrt 2 : ℝ) : ℂ) * ((q j : ℂ) + Complex.I * (p j : ℂ))))
            = (((1 / Real.sqrt 2 : ℝ) : ℂ) * ((1 / Real.sqrt 2 : ℝ) : ℂ)) * (H_op i j : ℂ) *
              (((q i : ℂ) * (q j : ℂ) + (p i : ℂ) * (p j : ℂ)) +
               Complex.I * ((q i : ℂ) * (p j : ℂ) - (p i : ℂ) * (q j : ℂ))) := by
                linear_combination -(H_op i j : ℂ) * (p i : ℂ) * (p j : ℂ) *
                  ((1 / Real.sqrt 2 : ℝ) : ℂ) * ((1 / Real.sqrt 2 : ℝ) : ℂ) * hI2
          _ = _ := by rw [hinv2]; ring
      rw [hrecomb, hcross, mul_zero, add_zero]
      simp only [Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
  -- Exact ODE equivalence: Hamilton ↔ Schrödinger
  have hode : ∀ (q p : ℝ → Fin n → ℝ) (t : ℝ),
      ((∀ i : Fin n, HasDerivAt (fun u => q u i) ((H_op *ᵥ p t) i) t) ∧
       (∀ i : Fin n, HasDerivAt (fun u => p u i) (-((H_op *ᵥ q t) i)) t)) ↔
      (∀ i : Fin n, HasDerivAt (fun u => kaehlerZip (q u) (p u) i)
        ((-Complex.I) * (realMatToComplex H_op *ᵥ kaehlerZip (q t) (p t)) i) t) := by
    intro q p t
    have hrhs_eq : ∀ i : Fin n,
        (-Complex.I) * (realMatToComplex H_op *ᵥ kaehlerZip (q t) (p t)) i =
        ((1 / Real.sqrt 2 : ℝ) : ℂ) * ((((H_op *ᵥ p t) i : ℝ) : ℂ) +
          Complex.I * ((-((H_op *ᵥ q t) i) : ℝ) : ℂ)) := by
      intro i
      simp only [Matrix.mulVec, dotProduct, realMatToComplex, Matrix.map_apply,
        Complex.coe_algebraMap, kaehlerZip, Complex.ofReal_neg, Complex.ofReal_sum,
        Complex.ofReal_mul, mul_add, mul_neg, Finset.mul_sum, ← Finset.sum_neg_distrib,
        ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun j _ => ?_
      have hI2 : Complex.I * Complex.I = -1 := Complex.I_mul_I
      linear_combination -((1 / Real.sqrt 2 : ℝ) : ℂ) * (H_op i j : ℂ) * (p t j : ℂ) * hI2
    constructor
    · rintro ⟨hq, hp⟩ i
      rw [hrhs_eq i]
      unfold kaehlerZip
      have hqc : HasDerivAt (fun u => (q u i : ℂ)) (((H_op *ᵥ p t) i : ℝ) : ℂ) t :=
        Complex.ofRealCLM.hasFDerivAt.comp_hasDerivAt t (hq i)
      have hpc : HasDerivAt (fun u => (p u i : ℂ)) ((-((H_op *ᵥ q t) i) : ℝ) : ℂ) t :=
        Complex.ofRealCLM.hasFDerivAt.comp_hasDerivAt t (hp i)
      exact (hqc.add (hpc.const_mul Complex.I)).const_mul ((1 / Real.sqrt 2 : ℝ) : ℂ)
    · intro hψ
      have hq_re : ∀ i : Fin n, HasDerivAt (fun u => q u i) ((H_op *ᵥ p t) i) t := by
        intro i
        have h1 := (hψ i).const_mul ((Real.sqrt 2 : ℝ) : ℂ)
        have heq : (fun u => ((Real.sqrt 2 : ℝ) : ℂ) * kaehlerZip (q u) (p u) i) =
            fun u => (q u i : ℂ) + Complex.I * (p u i : ℂ) := by
          funext u; unfold kaehlerZip
          rw [← mul_assoc, ← Complex.ofReal_mul, mul_one_div_cancel hsqrt2_ne, Complex.ofReal_one, one_mul]
        rw [heq, hrhs_eq i] at h1
        have hre := Complex.reCLM.hasFDerivAt.comp_hasDerivAt t h1
        have hfn : (fun u => Complex.reCLM ((q u i : ℂ) + Complex.I * (p u i : ℂ))) = fun u => q u i := by
          funext u; simp
        change HasDerivAt (fun u => Complex.reCLM ((q u i : ℂ) + Complex.I * (p u i : ℂ))) _ t at hre
        rw [hfn] at hre
        refine hre.congr_deriv ?_
        rw [← mul_assoc, ← Complex.ofReal_mul, mul_one_div_cancel hsqrt2_ne, Complex.ofReal_one, one_mul]
        simp
      have hp_im : ∀ i : Fin n, HasDerivAt (fun u => p u i) (-((H_op *ᵥ q t) i)) t := by
        intro i
        have h1 := (hψ i).const_mul ((Real.sqrt 2 : ℝ) : ℂ)
        have heq : (fun u => ((Real.sqrt 2 : ℝ) : ℂ) * kaehlerZip (q u) (p u) i) =
            fun u => (q u i : ℂ) + Complex.I * (p u i : ℂ) := by
          funext u; unfold kaehlerZip
          rw [← mul_assoc, ← Complex.ofReal_mul, mul_one_div_cancel hsqrt2_ne, Complex.ofReal_one, one_mul]
        rw [heq, hrhs_eq i] at h1
        have him := Complex.imCLM.hasFDerivAt.comp_hasDerivAt t h1
        have hfn : (fun u => Complex.imCLM ((q u i : ℂ) + Complex.I * (p u i : ℂ))) = fun u => p u i := by
          funext u; simp
        change HasDerivAt (fun u => Complex.imCLM ((q u i : ℂ) + Complex.I * (p u i : ℂ))) _ t at him
        rw [hfn] at him
        refine him.congr_deriv ?_
        rw [← mul_assoc, ← Complex.ofReal_mul, mul_one_div_cancel hsqrt2_ne, Complex.ofReal_one, one_mul]
        simp
      exact ⟨hq_re, hp_im⟩
  have hcons : ∀ (q p : ℝ → Fin n → ℝ) (t : ℝ),
      (∀ i : Fin n, HasDerivAt (fun u => q u i) ((H_op *ᵥ p t) i) t) →
      (∀ i : Fin n, HasDerivAt (fun u => p u i) (-((H_op *ᵥ q t) i)) t) →
      HasDerivAt (fun u => (dotProduct (star (kaehlerZip (q u) (p u))) (kaehlerZip (q u) (p u))).re) 0 t := by
    intro q p t hq hp
    have heq : (fun u => (dotProduct (star (kaehlerZip (q u) (p u))) (kaehlerZip (q u) (p u))).re) =
        fun u => (1 / 2 : ℝ) * (∑ i : Fin n, (q u i ^ 2 + p u i ^ 2)) := by
      funext u
      rw [(hdict (q u) (p u)).1, Complex.ofReal_re]
      simp only [dotProduct, sq, Finset.sum_add_distrib]
    rw [heq]
    have hsum : HasDerivAt (fun u => ∑ i : Fin n, (q u i ^ 2 + p u i ^ 2))
        (∑ i : Fin n, (2 * q t i * (H_op *ᵥ p t) i + 2 * p t i * (-((H_op *ᵥ q t) i)))) t := by
      refine HasDerivAt.fun_sum fun i _ => ?_
      have h1 := (hq i).pow 2
      have h2 := (hp i).pow 2
      exact (h1.add h2).congr_deriv (by ring)
    refine (hsum.const_mul (1 / 2 : ℝ)).congr_deriv ?_
    have hsymm : ∀ i j : Fin n, H_op j i = H_op i j := fun i j => congrFun (congrFun hH i) j
    have hqHp : (∑ i : Fin n, q t i * (H_op *ᵥ p t) i) = ∑ i : Fin n, p t i * (H_op *ᵥ q t) i := by
      simp only [Matrix.mulVec, dotProduct, Finset.mul_sum]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      rw [hsymm j i]; ring
    have hzero : (∑ i : Fin n, (2 * q t i * (H_op *ᵥ p t) i + 2 * p t i * (-((H_op *ᵥ q t) i)))) = 0 := by
      have h1 : (∑ i : Fin n, (2 * q t i * (H_op *ᵥ p t) i + 2 * p t i * (-((H_op *ᵥ q t) i)))) =
          2 * (∑ i : Fin n, q t i * (H_op *ᵥ p t) i) - 2 * (∑ i : Fin n, p t i * (H_op *ᵥ q t) i) := by
        rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl fun i _ => by ring
      rw [h1, hqHp, sub_self]
    rw [hzero, mul_zero]
  exact ⟨hdict, hode, hcons⟩

/-- Concrete non-vacuity witness for Part 3b: the 1D harmonic oscillator
`H_op = 1 : Matrix (Fin 1) (Fin 1) ℝ`, `q(t) = ![cos t]`, `p(t) = ![-sin t]` satisfies both real
Hamilton equations and complex Schrödinger equation `ψ'(t) = -i H_op ψ(t)` for every `t : ℝ`,
with conserved norm `⟨ψ(t), ψ(t)⟩ = 1/2` and energy `⟨ψ(t), H_op ψ(t)⟩ = 1/2`! -/
theorem kaehler_harmonic_oscillator_witness :
    let H_op : Matrix (Fin 1) (Fin 1) ℝ := 1
    let q : ℝ → Fin 1 → ℝ := fun t _ => Real.cos t
    let p : ℝ → Fin 1 → ℝ := fun t _ => -Real.sin t
    H_opᵀ = H_op ∧
    ∀ t : ℝ,
      (∀ i : Fin 1, HasDerivAt (fun u => q u i) ((H_op *ᵥ p t) i) t) ∧
      (∀ i : Fin 1, HasDerivAt (fun u => p u i) (-((H_op *ᵥ q t) i)) t) ∧
      (∀ i : Fin 1, HasDerivAt (fun u => kaehlerZip (q u) (p u) i)
        ((-Complex.I) * (realMatToComplex H_op *ᵥ kaehlerZip (q t) (p t)) i) t) ∧
      dotProduct (star (kaehlerZip (q t) (p t))) (kaehlerZip (q t) (p t)) = ((1 / 2 : ℝ) : ℂ) ∧
      dotProduct (star (kaehlerZip (q t) (p t))) (realMatToComplex H_op *ᵥ kaehlerZip (q t) (p t)) =
        ((1 / 2 : ℝ) : ℂ) := by
  dsimp only
  have hH : (1 : Matrix (Fin 1) (Fin 1) ℝ)ᵀ = 1 := Matrix.transpose_one
  have hke := kaehler_energy_norm_and_schrodinger_equivalence (1 : Matrix (Fin 1) (Fin 1) ℝ) hH
  refine ⟨hH, fun t => ?_⟩
  have hq : ∀ i : Fin 1, HasDerivAt (fun u => Real.cos u) (((1 : Matrix (Fin 1) (Fin 1) ℝ) *ᵥ fun _ => -Real.sin t) i) t := by
    intro i; fin_cases i; simpa [Matrix.one_mulVec] using Real.hasDerivAt_cos t
  have hp : ∀ i : Fin 1, HasDerivAt (fun u => -Real.sin u) (-(((1 : Matrix (Fin 1) (Fin 1) ℝ) *ᵥ fun _ => Real.cos t) i)) t := by
    intro i; fin_cases i; simpa [Matrix.one_mulVec] using (Real.hasDerivAt_sin t).fun_neg
  have hsch := (hke.2.1 (fun u _ => Real.cos u) (fun u _ => -Real.sin u) t).mp ⟨hq, hp⟩
  have hdict := hke.1 (fun _ => Real.cos t) (fun _ => -Real.sin t)
  have hnorm : dotProduct (star (kaehlerZip (fun _ : Fin 1 => Real.cos t) (fun _ => -Real.sin t)))
      (kaehlerZip (fun _ : Fin 1 => Real.cos t) (fun _ => -Real.sin t)) = ((1 / 2 : ℝ) : ℂ) := by
    rw [hdict.1]; congr 1
    have hcs := Real.cos_sq_add_sin_sq t
    simp only [dotProduct, Fin.sum_univ_one]
    nlinarith
  have hener : dotProduct (star (kaehlerZip (fun _ : Fin 1 => Real.cos t) (fun _ => -Real.sin t)))
      (realMatToComplex (1 : Matrix (Fin 1) (Fin 1) ℝ) *ᵥ
        kaehlerZip (fun _ : Fin 1 => Real.cos t) (fun _ => -Real.sin t)) = ((1 / 2 : ℝ) : ℂ) := by
    rw [hdict.2]; congr 1
    have hcs := Real.cos_sq_add_sin_sq t
    simp only [Matrix.one_mulVec, dotProduct, Fin.sum_univ_one]
    nlinarith
  exact ⟨hq, hp, hsch, hnorm, hener⟩

/-- **Exact Linear-Algebraic Multi-Particle Hilbert-Space Dimension Obstruction:**
For every `N : ℕ`:
1. `Module.finrank ℂ (Fin N → ℂ) = N` and `Module.finrank ℂ ((Fin N → Fin 2) → ℂ) = 2 ^ N`;
2. `Module.finrank ℂ (Fin N → ℂ) < Module.finrank ℂ ((Fin N → Fin 2) → ℂ)`;
3. **No surjective `ℂ`-linear map** `f : (Fin N → ℂ) →ₗ[ℂ] ((Fin N → Fin 2) → ℂ)` exists!
Hence single-body Kähler complexification (`ℂ^N`) cannot linearly parametrize the `2^N`-dimensional
multi-qubit tensor-product Hilbert space `(ℂ²)^{⊗N}` (`4 < 2^4 = 16`). -/
theorem kaehler_vs_multiparticle_dim_gap :
    (∀ N : ℕ, Module.finrank ℂ (Fin N → ℂ) = N) ∧
    (∀ N : ℕ, Module.finrank ℂ ((Fin N → Fin 2) → ℂ) = 2 ^ N) ∧
    (∀ N : ℕ, Module.finrank ℂ (Fin N → ℂ) < Module.finrank ℂ ((Fin N → Fin 2) → ℂ)) ∧
    (∀ N : ℕ, ¬ ∃ f : (Fin N → ℂ) →ₗ[ℂ] ((Fin N → Fin 2) → ℂ), Function.Surjective f) ∧
    (4 < 2 ^ 4 ∧ 2 ^ 4 = 16) := by
  have h1 : ∀ N : ℕ, Module.finrank ℂ (Fin N → ℂ) = N := fun N => by simp
  have h2 : ∀ N : ℕ, Module.finrank ℂ ((Fin N → Fin 2) → ℂ) = 2 ^ N := fun N => by simp
  have h3 : ∀ N : ℕ, Module.finrank ℂ (Fin N → ℂ) < Module.finrank ℂ ((Fin N → Fin 2) → ℂ) := fun N => by
    rw [h1 N, h2 N]; exact Nat.lt_two_pow_self (n := N)
  have h4 : ∀ N : ℕ, ¬ ∃ f : (Fin N → ℂ) →ₗ[ℂ] ((Fin N → Fin 2) → ℂ), Function.Surjective f := by
    rintro N ⟨f, hf⟩
    have hle := LinearMap.finrank_le_finrank_of_surjective hf
    exact Nat.not_le_of_gt (h3 N) hle
  exact ⟨h1, h2, h3, h4, by norm_num, by norm_num⟩

/-- **Master Packaged Theorem 3 (Module 40 — Finite-Dimensional Busch–Gleason Born-Rule Uniqueness
& Exact Kähler Complexification Dimension Boundary):** -/
theorem busch_gleason_born_rule_and_kaehler_boundary :
    -- (3a) Finite-dimensional Busch-Gleason Born-rule uniqueness (all d ≥ 1 non-vacuously; vacuous at d = 0) + witnesses
    ((∀ (d : ℕ) (μ : Matrix (Fin d) (Fin d) ℂ → ℝ),
        μ 1 = 1 → (∀ E, IsEffect E → 0 ≤ μ E) →
        (∀ E F, IsEffect E → IsEffect F → IsEffect (E + F) → μ (E + F) = μ E + μ F) →
        ∃! ρ : Matrix (Fin d) (Fin d) ℂ,
          ρ.PosSemidef ∧ ρ.trace = 1 ∧ ∀ E, IsEffect E → μ E = bornProb ρ E) ∧
     (∀ (d : ℕ) (ρ : Matrix (Fin d) (Fin d) ℂ), ρ.PosSemidef → ρ.trace = 1 →
        bornProb ρ 1 = 1 ∧ (∀ E, IsEffect E → 0 ≤ bornProb ρ E) ∧
        (∀ E F, IsEffect E → IsEffect F → IsEffect (E + F) →
          bornProb ρ (E + F) = bornProb ρ E + bornProb ρ F)) ∧
     (∀ (d : ℕ), 0 < d →
        let ρ_d : Matrix (Fin d) (Fin d) ℂ := ((1 / (d : ℝ) : ℝ) : ℂ) • (1 : Matrix (Fin d) (Fin d) ℂ)
        ρ_d.PosSemidef ∧ ρ_d.trace = 1) ∧
     (let ρ_pure : Matrix (Fin 2) (Fin 2) ℂ := !![1, 0; 0, 0]
      let ρ_mix : Matrix (Fin 2) (Fin 2) ℂ := ((1 / 2 : ℝ) : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ)
      ρ_pure.PosSemidef ∧ ρ_pure.trace = 1 ∧
      ρ_mix.PosSemidef ∧ ρ_mix.trace = 1 ∧
      bornProb ρ_pure ρ_pure = 1 ∧ bornProb ρ_mix ρ_pure = 1 / 2)) ∧
    -- (3b) Exact Kähler complexification Hamilton ↔ Schrödinger equivalence, ODE witness & linear-algebraic 2^N > N obstruction
    ((∀ (n : ℕ) (H_op : Matrix (Fin n) (Fin n) ℝ), H_opᵀ = H_op →
        (∀ q p : Fin n → ℝ,
          dotProduct (star (kaehlerZip q p)) (kaehlerZip q p) =
            (((1 / 2 : ℝ) * (dotProduct q q + dotProduct p p) : ℝ) : ℂ) ∧
          dotProduct (star (kaehlerZip q p)) (realMatToComplex H_op *ᵥ kaehlerZip q p) =
            (((1 / 2 : ℝ) * (dotProduct q (H_op *ᵥ q) + dotProduct p (H_op *ᵥ p)) : ℝ) : ℂ)) ∧
        (∀ (q p : ℝ → Fin n → ℝ) (t : ℝ),
          ((∀ i : Fin n, HasDerivAt (fun u => q u i) ((H_op *ᵥ p t) i) t) ∧
           (∀ i : Fin n, HasDerivAt (fun u => p u i) (-((H_op *ᵥ q t) i)) t)) ↔
          (∀ i : Fin n, HasDerivAt (fun u => kaehlerZip (q u) (p u) i)
            ((-Complex.I) * (realMatToComplex H_op *ᵥ kaehlerZip (q t) (p t)) i) t)) ∧
        (∀ (q p : ℝ → Fin n → ℝ) (t : ℝ),
          (∀ i : Fin n, HasDerivAt (fun u => q u i) ((H_op *ᵥ p t) i) t) →
          (∀ i : Fin n, HasDerivAt (fun u => p u i) (-((H_op *ᵥ q t) i)) t) →
          HasDerivAt (fun u => (dotProduct (star (kaehlerZip (q u) (p u))) (kaehlerZip (q u) (p u))).re) 0 t)) ∧
     (∀ N : ℕ, Module.finrank ℂ (Fin N → ℂ) < Module.finrank ℂ ((Fin N → Fin 2) → ℂ)) ∧
     (∀ N : ℕ, ¬ ∃ f : (Fin N → ℂ) →ₗ[ℂ] ((Fin N → Fin 2) → ℂ), Function.Surjective f) ∧
     (4 < 2 ^ 4 ∧ 2 ^ 4 = 16)) :=
  ⟨⟨fun _ μ h1 h2 h3 => busch_gleason_born_rule_uniqueness μ h1 h2 h3,
    fun _ ρ h1 h2 => bornProb_satisfies_busch_axioms ρ h1 h2,
    maximally_mixed_witness_all_pos_dim,
    qubit_density_matrix_witnesses⟩,
   ⟨fun _ H_op hH => kaehler_energy_norm_and_schrodinger_equivalence H_op hH,
    kaehler_vs_multiparticle_dim_gap.2.2.1,
    kaehler_vs_multiparticle_dim_gap.2.2.2.1,
    kaehler_vs_multiparticle_dim_gap.2.2.2.2⟩⟩

end BuschGleasonAndKaehler

/-! ## Registered Rung-2 NodeMeta Entries -/

section RegisteredNodes

def node_lattice_yang_mills_wilson_action_and_gauss_law : NodeMeta :=
  { decl := ``lattice_yang_mills_wilson_action_and_gauss_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: arbitrary finite oriented graphs (V, E, src, dst) with independent SU(2) gauge links R : E → SU2, site frames U : V → SU2, closed oriented plaquettes IsValidPath, Wilson action wilsonYMAction, covariant matter energy covariantMatterEnergy (bridged to SpineSU2.su2Energy at R ≡ 1), and the undamped, fixed-coupling (γ_U = γ_R = 0, η_K = 0, dynamic_gauge = true) unit-quaternion Euler–Poincaré Hamiltonian limit of su2_gauge_engine.py",
      "SCOPE: exact SU(2)^V local gauge invariance of wilsonYMAction, covariantMatterEnergy, and su2GaugeEngineHamiltonian, exact adjoint gauge covariance of nonAbelianGaussGen, exact Part 1a↔1b potential scaling bridge, Wilson energy bounds 0 ≤ 2 - Re Tr(W) ≤ 4 with zero iff W = 1, pure-gauge flatness vs. 6-bond cyclic plaquette (chair-hexagon topology) curvature witness W_h = -I₂ (energy 4 > 0), exact continuous-time conservation of unit norms, total Hamiltonian H_tot, and non-Abelian Gauss's law generator nonAbelianGaussGen at every site i : V, plus concrete precessing ODE witness; does NOT prove global ODE existence, damped/CLR dynamics, or continuum Yang–Mills mass gap"
    ],
    title := "INDEPENDENT-LINK SU(2) LATTICE YANG–MILLS WILSON ACTION & CONTINUOUS-TIME NON-ABELIAN GAUSS'S LAW: proves exact local SU(2)^V gauge invariance & adjoint Gauss covariance, formal SpineSU2 bridge, Wilson curvature positivity & 6-bond cyclic plaquette witness (resolving LT-36), and exact continuous-time Euler–Poincaré conservation of total energy and non-Abelian Gauss's law D_μ E^μ = ρ_color in the undamped fixed-coupling limit of su2_gauge_engine.py",
    paper := "Foundation/Rung2_Matter_3D/LatticeYangMillsOSTensorBornAndKaehler.lean (Module 40, Part 1)" }

def node_os_reflection_positivity_tensor_bridge_and_entanglement : NodeMeta :=
  { decl := ``os_reflection_positivity_tensor_bridge_and_entanglement,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: finite-space mode-expanded OS transfer kernels osKernel lam f (lam ≥ 0), two-site Kronecker kernels Z₁ ⊗ₖ Z₂, finite unitary 1-design Q₈ ⊂ SU(2), spin-½ OS kernel q8SpinHalfOSKernel, isometric Peter–Weyl projection peterWeylProj2, globally left-SU(2)-invariant bondSingletSU2 & locally gauge-invariant covariantBondSingletSU2, two-qubit partialTraceB & prodState, and Module 36 bellSinglet / pauliVec / chshOp",
      "SCOPE: exact OS reflection positivity (osForm Z F F).im = 0 ∧ 0 ≤ re, two-site Kronecker tensor-product factorization & PosSemidef, exact Q₈ ⊂ SU(2) Schur/Peter–Weyl orthogonality, OS-to-Peter–Weyl Hilbert-space isometry & unit L² norm projecting bondSingletFn onto Module 36 bellSinglet (inheriting 2√2 > 2 CHSH), partial-trace PosSemidef & unit trace, product-state purity & universal |S| ≤ 2 CHSH ceiling, and maximal mixing (ρ_A = (1/2)I₂) / strict non-separability of bellSinglet; does NOT formalize continuous Haar measure or infinite-volume OS reconstruction"
    ],
    title := "TWO-SITE OSTERWALDER–SCHRADER REFLECTION POSITIVITY, ISOMETRIC PETER–WEYL ℂ² ⊗ ℂ² SINGLET BRIDGE TO MODULE 36, PARTIAL TRACE & PRODUCT-STATE CHSH CEILING: proves two-site OS reflection positivity & tensor factorization, exact Q₈ ⊂ SU(2) OS/Peter–Weyl isometry onto Module 36's bellSinglet (2√2 > 2), global/local singlet symmetry, universal |S| ≤ 2 ceiling on all pure product states, and strict non-separability of bellSinglet",
    paper := "Foundation/Rung2_Matter_3D/LatticeYangMillsOSTensorBornAndKaehler.lean (Module 40, Part 2)" }

def node_busch_gleason_born_rule_and_kaehler_boundary : NodeMeta :=
  { decl := ``busch_gleason_born_rule_and_kaehler_boundary,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: finite-dimensional POVM effects IsEffect E ↔ E.PosSemidef ∧ (1 - E).PosSemidef on Matrix (Fin d) (Fin d) ℂ (non-vacuous for all d ≥ 1, including d = 2 qubits; vacuous at d = 0), bornProb ρ E = (ρ * E).trace.re, and real-to-complex Kähler complexification kaehlerZip q p = (q + i p) / √2",
      "SCOPE: exact finite-dimensional Busch–Gleason Born-rule uniqueness (∃! density matrix ρ with μ E = Tr(ρ E).re for every effect-additive normalized probability measure μ), converse & universal d ≥ 1 / d = 2 witnesses, exact Kähler norm/energy dictionary and iff Hamilton ↔ Schrödinger (ψ' = -i H_op ψ) ODE equivalence with norm conservation & 1D harmonic-oscillator witness, and Module.finrank ℂ linear-algebraic N < 2^N non-surjectivity obstruction; does NOT formalize projective-only d ≥ 3 Gleason or infinite-dimensional σ-additive theorems"
    ],
    title := "FINITE-DIMENSIONAL BUSCH–GLEASON BORN-RULE UNIQUENESS & KÄHLER COMPLEXIFICATION DIMENSION BOUNDARY: proves that every finitely additive probability measure on POVM effects (all d ≥ 1 non-vacuously, including d = 2 qubits) arises uniquely from Born's rule Tr(ρ E), plus exact Hamilton ↔ Schrödinger Kähler complexification and the linear-algebraic N < 2^N multi-particle Hilbert-space dimension obstruction",
    paper := "Foundation/Rung2_Matter_3D/LatticeYangMillsOSTensorBornAndKaehler.lean (Module 40, Part 3)" }

end RegisteredNodes

end

end Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler

