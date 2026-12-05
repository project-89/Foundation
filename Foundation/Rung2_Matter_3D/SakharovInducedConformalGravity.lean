/-
Rung 2 (matter / 3D) — SAKHAROV CONFORMAL-AMPLITUDE GRAPH IDENTITY, POSITED INDUCED `cosh`
ACTION, SCALE-INVARIANT 3D DIAMOND BLOCH DISPERSION, & BIPARTITE CHECKERBOARD MODE LIFTING
(Module 32).

Formalizes finite-graph conformal-amplitude identities, algebraic/analytic properties of the posited
induced `cosh` action, scale invariance of Module 29B's 3D diamond Bloch dispersion under a common
positive scaling `(I₀, K) ↦ (S₀ I₀, S₀ K)`, and bipartite checkerboard static-degeneracy lifting
(related to the Gravity Bridge `LT-38`, alongside external numerical lattice experiments `EXP-LP-014`
outside this repository):

1. **Conformal-Amplitude Graph Identity, Discrete IBP, Posited Induced `cosh` Action,
   & Pointwise Temporal Identity (`sakharov_conformal_amplitude_graph_identity_and_cosh_action`,
   `rung := 2, root := .mathematics`, `LT-38`):**
   - **(1a) Exact All-Orders Spatial Conformal Substitution Identity (Finite Symmetric Weighted Graph):**
     On any finite symmetric weighted graph `(n : ℕ, K : Fin n → Fin n → ℝ)` (`∀ i j, K i j = K j i`),
     for any strictly positive amplitude field `a : Fin n → ℝ` (`∀ i, 0 < a i`) and phase field
     `θ : Fin n → ℝ`, letting `ψ i := a i * θ i` be the canonically normalized field and
     `V_conf(K, a)_i := (∑ j, K i j * (a j - a i)) / a i` be the discrete conformal potential:
       `(1 / 2) ∑_{i,j} K i j * a i * a j * (θ i - θ j)^2`
         `= (1 / 2) ∑_{i,j} K i j * (ψ i - ψ j)^2 + ∑_i V_conf(K, a)_i * (ψ i)^2`.
   - **(1b) Discrete IBP, Exponential-to-`cosh` Identity, Posited Induced `cosh` Action, Shift Symmetry
     (`m_grav^2 ≡ 0`), Quadratic Lower Envelope, & Exact 1st/2nd `HasDerivAt`:**
     - Exact discrete integration by parts for symmetric `K` and `∀ i, 0 < a i`:
       `∑_i V_conf(K, a)_i = (1 / 2) ∑_{i,j} K i j * ((a i - a j)^2 / (a i * a j))`.
     - Exact exponential-to-`cosh` identity:
       `(exp x - exp y)^2 / (exp x * exp y) = 2 * (cosh (x - y) - 1)`.
     - Defining the posited single-prefactor induced spatial `cosh` action on log-amplitude
       `σ : Fin n → ℝ` (`a i = exp (σ i)`) with real scalar parameter `S₀ : ℝ`:
       `E_ind(S₀, K, σ) := (1 / 2) * S₀ * ∑_{i,j} K i j * (cosh (σ i - σ j) - 1)`,
       proves:
       1. Direct trace bridge (for symmetric `K`, `∀ i j, K i j = K j i`):
          `E_ind(S₀, K, σ) = (1 / 2) * S₀ * ∑_i V_conf(K, exp ∘ σ)_i`;
       2. Global nonnegativity (`0 ≤ S₀`, `∀ i j, 0 ≤ K i j`): `0 ≤ E_ind(S₀, K, σ)`;
       3. Global quadratic lower envelope, sharp to second order at `σ = 0` (`0 ≤ S₀`, `∀ i j, 0 ≤ K i j`):
          `(1 / 4) * S₀ * ∑_{i,j} K i j * (σ i - σ j)^2 ≤ E_ind(S₀, K, σ)`;
       4. Exact zero-action characterization (`0 < S₀`, `∀ i j, 0 ≤ K i j`):
          `E_ind(S₀, K, σ) = 0 ↔ ∀ i j, 0 < K i j → σ i = σ j`;
       5. Exact all-orders global shift invariance (`m_grav^2 ≡ 0`):
          `E_ind(S₀, K, fun i => σ i + c) = E_ind(S₀, K, σ)`;
       6. Exact 1st and 2nd `HasDerivAt` along `ε ↦ E_ind(S₀, K, fun i => ε * σ i)`:
          first derivative `f'(ε) = (1 / 2) * S₀ * ∑_{i,j} K i j * (sinh (ε * (σ i - σ j)) * (σ i - σ j))`
          for all `ε : ℝ`, vanishing at `ε = 0` (`f'(0) = 0`), with exact second derivative at `ε = 0`:
          `HasDerivAt f' ((1 / 2) * S₀ * ∑_{i,j} K i j * (σ i - σ j)^2) 0` and
          `deriv (deriv f) 0 = (1 / 2) * S₀ * ∑_{i,j} K i j * (σ i - σ j)^2`.
   - **(1c) Pointwise Temporal Conformal Substitution Identity (`HasDerivAt`):**
     For functions `a, a_dot, θ : ℝ → ℝ` having pointwise derivatives at `t` (`0 < a t`,
     `HasDerivAt a (a_dot t) t`, `HasDerivAt a_dot a'' t`, `HasDerivAt θ θ' t`) and `ψ s := a s * θ s`:
     proves `HasDerivAt ψ ψ' t`, `HasDerivAt (fun s => (a_dot s / a s) * (ψ s)^2) D_tot t`, and
       `(a t)^2 * θ'^2 = ψ'^2 + (a'' / a t) * (ψ t)^2 - D_tot`.
     Companion exponential lemma for `a s = exp (σ s)` (`a_dot s = exp (σ s) * σ_dot s`, supplying
     `(1c-i)`'s hypotheses on `a, a_dot`): proves `HasDerivAt a (a_dot t) t`,
     `HasDerivAt a_dot (exp (σ t) * (σ'' + (σ_dot t)^2)) t`, `HasDerivAt (fun s => a_dot s / a s) σ'' t`,
     and `(exp (σ t) * (σ'' + (σ_dot t)^2)) / a t - σ'' = (σ_dot t)^2 ≥ 0`.
   - **(1d) Concrete `n = 2` Non-Vacuity Witness:**
     At `K = !![0, 1; 1, 0]`, `σ = ![0, log 2]` (`a = ![1, 2]`), `θ = ![1, 3]`, `S₀ = 4`:
     verifies exact spatial substitution value (`8 = 8`), `V_conf = ![1, -1/2]`, `∑ V_conf = 1/2`,
     `cosh (log 2) - 1 = 1/4`, `E_ind = 1 > 0`, and shift invariance at `c = 5`.

2. **Scale-Invariance of Module 29B's 3D Diamond Bloch Dispersion & Bipartite Checkerboard
   Static-Degeneracy Lifting (`diamond_sakharov_induced_speed_identity_and_bipartite_checkerboard_gauge`,
   `rung := 2, root := .mathematics`, `LT-38`):**
   - **(2a) Exact Common-Scale Invariance of Module 29B's 3D Diamond Bloch Dynamics:**
     - **Unconditional algebraic & full-BZ spectral scaling invariance (only guard: `0 < S₀`):**
       Under the posited common scaling `(I₀, K₀) ↦ (S₀ I₀, S₀ K₀)` and `(I₀, K) ↦ (S₀ I₀, S₀ K)`
       for any `0 < S₀`, any `I₀, K₀, a_lat : ℝ`, any `K : Fin 4 → ℝ`, and every `k : Fin 3 → ℝ`:
       - `diamondAcousticPhaseSpeed (S₀ * I₀) (S₀ * K₀) a_lat = diamondAcousticPhaseSpeed I₀ K₀ a_lat`;
       - `diamondBlochMatrix (S₀ * I₀) (S₀ * K₀) a_lat k = diamondBlochMatrix I₀ K₀ a_lat k`;
       - `diamondAcousticOmegaSq (S₀ * I₀) (S₀ * K₀) a_lat k = diamondAcousticOmegaSq I₀ K₀ a_lat k`;
       - `diamondOpticalOmegaSq (S₀ * I₀) (S₀ * K₀) a_lat k = diamondOpticalOmegaSq I₀ K₀ a_lat k`;
       - `diamondWeightedBlochMatrix (S₀ * I₀) (fun a => S₀ * K a) a_lat k = diamondWeightedBlochMatrix I₀ K a_lat k`;
       - `diamondWeightedAcousticOmegaSq (S₀ * I₀) (fun a => S₀ * K a) a_lat k = diamondWeightedAcousticOmegaSq I₀ K a_lat k`;
       - `diamondWeightedOpticalOmegaSq (S₀ * I₀) (fun a => S₀ * K a) a_lat k = diamondWeightedOpticalOmegaSq I₀ K a_lat k`;
       - immediate corollaries of `c_ind = c_bare` for Module 28's `minkowskiMetric c 2` and
         `lorentzBoost c v 2`.
     - **Guarded continuum squeeze-limit preservation (`0 < S₀`, `0 < I₀`, `∀ a, 0 ≤ K a`,
       `0 < diamondScalarMode K`):**
       preserves Module 29B's per-ray continuum squeeze limit along every `v : Fin 3 → ℝ`:
       `ω_{◇,-}²(S₀ I₀, S₀ K, a_lat, t v) / t² → (a_lat² / (2 I₀)) vᵀ G_◇^relax(K) v`.
   - **(2b) Bipartite Checkerboard Static-Degeneracy vs. Dynamical Inertia & `E_ind` Lifting:**
     On any finite bipartite graph `(n, K, sub : Fin n → Bool)` (`∀ i j, K i j ≠ 0 → sub i ≠ sub j`),
     under the checkerboard shift `σ_cb i := σ i + if sub i then c else -c`:
     1. Every static bond coupling is identically invariant (a static-bond gauge degeneracy):
        `K i j * exp (σ_cb i + σ_cb j) = K i j * exp (σ i + σ j)`;
     2. Every site inertia is strictly shifted (`I₀ ≠ 0`, `c ≠ 0`):
        `I₀ * exp (2 * σ_cb i) ≠ I₀ * exp (2 * σ i)`;
     3. Unlike the uniform shift `σ + const c` (zero `E_ind`), the checkerboard shift on flat
        vacuum `σ ≡ 0` strictly raises `E_ind` whenever `0 < S₀`, `c ≠ 0`, `∀ i j, 0 ≤ K i j`,
        and some active edge `0 < K i₀ j₀` exists:
        `0 < sakharovInducedCoshAction S₀ K (checkerboardShift sub c (fun _ => 0))`.
   - **(2c) Concrete 3D Diamond & Bipartite Non-Vacuity Witnesses:**
     Verifies `I₀ = 2, K₀ = 1, a_lat = 1, S₀ = 3` (`c_ind = c_bare = 1`), non-uniform `K_E = (2,2,1,1)`
     anisotropic continuum squeeze limits (`4/3 ≠ 3/2`) under `S₀ = 3` scaling, and `n = 2` bipartite
     checkerboard witness (`I₀ = 1, S₀ = 1, c = log 2, σ₀ ≡ 0`, bond coupling `= 1`, site inertias
     `1 * exp(2 σ_cb 0) = 1/4 ≠ 1` and `1 * exp(2 σ_cb 1) = 4 ≠ 1`, `E_ind = 9 / 8 > 0`).

HARD BOUNDARY (do not round up):
- **Posited `Tr(G·V)` truncation & scalar prefactor `S₀` (Thms 1 & 2):** The 1-loop functional-integral
  trace, regularized lattice-determinant evaluation, and Watson-integral value of `S₀` (explored in
  external numerical lattice experiments `EXP-LP-014` outside this repository) are NOT formalized in
  Lean. `E_ind(S₀, K, σ) = (1/2) S₀ ∑ V_conf(K, exp ∘ σ)` represents the first-order `Tr(G·V)` trace
  truncation with a posited uniform scalar `S₀ : ℝ`; all claims of "exact" in Theorem 1 refer strictly
  to the finite-graph algebraic and analytic identities in `σ` for that posited functional, NOT to
  full nonlinear 1-loop functional-determinant equality.
- **No Lean derivation linking Thm 1 to Thm 2a's shared `S₀` scaling (Thm 2a):** Theorem 2a does NOT
  reference `sakharovInducedCoshAction` and does NOT prove from a 1-loop integral that induced temporal
  inertia carries the same prefactor `S₀` as spatial bond stiffness. Instead, **positing** that both
  site inertia `I₀` and bond weights `K` inherit a common scalar factor `S₀ > 0`, Theorem 2a proves
  exact algebraic and full-BZ spectral invariance of Module 29B's 3D diamond Bloch dispersion (and
  immediate equality of Module 28's Minkowski metric and collinear boosts at `c_ind = c_bare`). Note
  also that Theorem 2a's unconditional `0 < S₀` scaling clauses quantify over all `I₀, K₀, a_lat, v : ℝ`
  (covering `I₀ = 0` via Lean's `x / 0 = 0` convention and arbitrary `v` by congruence from `c_ind = c_bare`),
  whereas the continuum squeeze-limit clause explicitly requires `0 < S₀, 0 < I₀, K ≥ 0, 0 < S(K)`.
- **Pointwise temporal identity only (Thm 1c):** `(1c)` proves a pointwise `HasDerivAt` identity at
  `t : ℝ` (no smoothness beyond pointwise differentiability at `t`, no temporal `∫ dt` boundary-term
  vanishing, no functional-integral Jacobian, and no Euler–Lagrange ODE derivation).
- **Informal physics labels & scalar conformal mode vs. 4D GR (Thms 1 & 2):**
  The field `σ` (`a_i = exp(σ_i)`) is a single scalar (1 DoF/site) conformal amplitude mode.
  Physics shorthand such as `m_grav^2 ≡ 0` (for global shift invariance `E_ind(σ + c) = E_ind(σ)`)
  and the legacy identifier substring `induced_speed_identity_and_bipartite_checkerboard_gauge` in
  Theorem 2's declaration name are informal descriptive labels only (Theorem 2b explicitly proves the
  checkerboard mode is static-bond degenerate yet lifted by site inertia and by `E_ind` at `σ ≡ 0`).
  NO 4D linearized Einstein/Fierz–Pauli spin-2 dynamics, NO 4D Weyl-tensor light-bending, and NO
  pure spatial bond-perturbation channel `δK_e` at fixed `I₀` are formalized here. No canonical
  quantum CLFT normal-mode quantization is formalized in this file.
- **Rooting classification:** Both theorems are honestly marked `root := .mathematics` (building on
  finite-graph algebra, real hyperbolic analysis, Module 29B's `.mathematics` diamond Bloch
  dispersion, and Module 28's `.mathematics` Minkowski metric/boost definitions, none of which are
  Rung-0 Spine constants).
-/

import Mathlib
import Foundation.Meta
import Foundation.Rung2_Matter_3D.DiamondEmergentMetricAndSpin2

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung2.SakharovInducedConformalGravity

open Foundation.Meta Foundation.Rung2 Matrix BigOperators Filter Topology
open Foundation.Rung0.InertialWaveMinkowski
open Foundation.Rung2.DiamondEmergentMetric

noncomputable section

/-! ## Section 0: Elementary Hyperbolic (`cosh` / `sinh`) Identities & Global Quadratic Lower Envelope -/

section HyperbolicIdentities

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

private lemma exp_diff_sq_div_mul (x y : ℝ) :
    (Real.exp x - Real.exp y) ^ 2 / (Real.exp x * Real.exp y) =
      2 * (Real.cosh (x - y) - 1) := by
  have hx : Real.exp x ≠ 0 := Real.exp_ne_zero x
  have hy : Real.exp y ≠ 0 := Real.exp_ne_zero y
  rw [Real.cosh_eq, Real.exp_sub, show -(x - y) = y - x by ring, Real.exp_sub]
  field_simp [hx, hy]
  ring

private lemma cosh_sub_one_nonneg (x : ℝ) : 0 ≤ Real.cosh x - 1 := by
  have h := exp_diff_sq_div_mul x 0
  simp only [Real.exp_zero, mul_one, sub_zero] at h
  have hnn : 0 ≤ (Real.exp x - 1) ^ 2 / Real.exp x :=
    div_nonneg (sq_nonneg _) (Real.exp_pos x).le
  linarith

private lemma cosh_sub_one_eq_zero_iff (x : ℝ) : Real.cosh x - 1 = 0 ↔ x = 0 := by
  constructor
  · intro h0
    have h := exp_diff_sq_div_mul x 0
    simp only [Real.exp_zero, mul_one, sub_zero, h0, mul_zero] at h
    have hexp_pos : 0 < Real.exp x := Real.exp_pos x
    have hsq : (Real.exp x - 1) ^ 2 = 0 := by
      have hdiv := h
      rw [div_eq_zero_iff] at hdiv
      exact hdiv.resolve_right hexp_pos.ne'
    have hexp1 : Real.exp x = 1 := sub_eq_zero.mp (sq_eq_zero_iff.mp hsq)
    exact Real.exp_injective (by simpa using hexp1)
  · intro hx
    subst hx
    simp

private lemma sinh_ge_id_nonneg {x : ℝ} (hx : 0 ≤ x) : x ≤ Real.sinh x := by
  have h : 0 ≤ (fun t => Real.sinh t - t) x :=
    nonneg_of_hasDerivAt_nonneg
      (f := fun t => Real.sinh t - t)
      (f' := fun t => Real.cosh t - 1)
      (fun t => (Real.hasDerivAt_sinh t).fun_sub (hasDerivAt_id t))
      (by simp)
      (fun t _ => cosh_sub_one_nonneg t)
      hx
  linarith

private lemma sq_div_two_le_cosh_sub_one_nonneg {x : ℝ} (hx : 0 ≤ x) :
    x ^ 2 / 2 ≤ Real.cosh x - 1 := by
  have h : 0 ≤ (fun t => Real.cosh t - 1 - t ^ 2 / 2) x :=
    nonneg_of_hasDerivAt_nonneg
      (f := fun t => Real.cosh t - 1 - t ^ 2 / 2)
      (f' := fun t => Real.sinh t - t)
      (fun t => by
        have hp : HasDerivAt (fun s : ℝ => s ^ 2 / 2) t t := by
          convert ((hasDerivAt_pow 2 t).div_const 2) using 1
          ring
        convert ((Real.hasDerivAt_cosh t).fun_sub (hasDerivAt_const t (1 : ℝ))).fun_sub hp using 1
        ring)
      (by simp)
      (fun t ht => by linarith [sinh_ge_id_nonneg ht])
      hx
  linarith

private lemma sq_div_two_le_cosh_sub_one (x : ℝ) : x ^ 2 / 2 ≤ Real.cosh x - 1 := by
  rcases le_total 0 x with hx | hx
  · exact sq_div_two_le_cosh_sub_one_nonneg hx
  · have h := sq_div_two_le_cosh_sub_one_nonneg (neg_nonneg.mpr hx)
    rw [Real.cosh_neg, neg_sq] at h
    exact h

end HyperbolicIdentities

/-! ## Section 1: Theorem 1 — All-Orders Conformal-Amplitude Graph Identity, Posited Induced `cosh` Action, & Pointwise Temporal Identity -/

section ConformalGraphIdentity

/-- Discrete conformal effective potential `V_conf(K, a)_i = (∑_j K_{ij} (a_j - a_i)) / a_i`
induced at vertex `i` by a positive amplitude field `a : Fin n → ℝ` on a weighted graph `K`. -/
def conformalEffectivePotential {n : ℕ} (K : Fin n → Fin n → ℝ) (a : Fin n → ℝ) (i : Fin n) : ℝ :=
  (∑ j : Fin n, K i j * (a j - a i)) / a i

/-- Posited single-prefactor induced spatial `cosh` functional (representing the first-order
`Tr(G·V)` trace truncation with uniform real parameter `S₀`) on a weighted graph `K` for
log-amplitude field `σ : Fin n → ℝ` (`a_i = exp(σ_i)`):
`E_ind(S₀, K, σ) = (1 / 2) * S₀ * ∑_{i,j} K_{ij} (cosh(σ_i - σ_j) - 1)`.
Note: for an undirected graph where each unordered edge `{u, v}` appears twice in `(i, j)`,
`E_ind` equals `S₀ * ∑_{e={u,v}} K_e (cosh(σ_u - σ_v) - 1)`, whose quadratic expansion is
`(1 / 2) * S₀ * ∑_{e={u,v}} K_e (σ_u - σ_v)^2`. -/
def sakharovInducedCoshAction {n : ℕ} (S₀ : ℝ) (K : Fin n → Fin n → ℝ) (σ : Fin n → ℝ) : ℝ :=
  (1 / 2 : ℝ) * S₀ * ∑ i : Fin n, ∑ j : Fin n, K i j * (Real.cosh (σ i - σ j) - 1)

private lemma spatial_conformal_substitution {n : ℕ} (K : Fin n → Fin n → ℝ)
    (hKsym : ∀ i j, K i j = K j i) (a : Fin n → ℝ) (ha : ∀ i, 0 < a i) (θ : Fin n → ℝ) :
    (1 / 2 : ℝ) * ∑ i : Fin n, ∑ j : Fin n, K i j * a i * a j * (θ i - θ j) ^ 2 =
      (1 / 2 : ℝ) * ∑ i : Fin n, ∑ j : Fin n, K i j * (a i * θ i - a j * θ j) ^ 2 +
        ∑ i : Fin n, conformalEffectivePotential K a i * (a i * θ i) ^ 2 := by
  have hpot :
      ∑ i : Fin n, conformalEffectivePotential K a i * (a i * θ i) ^ 2 =
        ∑ i : Fin n, ∑ j : Fin n, K i j * (a i * a j - a i ^ 2) * θ i ^ 2 := by
    refine Finset.sum_congr rfl fun i _ => ?_
    unfold conformalEffectivePotential
    have hai : a i ≠ 0 := (ha i).ne'
    rw [div_mul_eq_mul_div, Finset.sum_mul, Finset.sum_div]
    refine Finset.sum_congr rfl fun j _ => ?_
    field_simp [hai]
  have hsym_quad : ∀ (f : Fin n → ℝ) (g : Fin n → Fin n → ℝ),
      (∀ i j, g i j = g j i) →
      ∑ i : Fin n, ∑ j : Fin n, g i j * f j = ∑ i : Fin n, ∑ j : Fin n, g i j * f i := by
    intro f g hg
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    rw [hg j i]
  have hpsi_sq :
      ∑ i : Fin n, ∑ j : Fin n, K i j * (a i * θ i - a j * θ j) ^ 2 =
        2 * ∑ i : Fin n, ∑ j : Fin n, K i j * (a i ^ 2 * θ i ^ 2 - a i * a j * θ i * θ j) := by
    have hexp :
        ∑ i : Fin n, ∑ j : Fin n, K i j * (a i * θ i - a j * θ j) ^ 2 =
          (∑ i : Fin n, ∑ j : Fin n, K i j * (a i ^ 2 * θ i ^ 2)) +
          (∑ i : Fin n, ∑ j : Fin n, K i j * (a j ^ 2 * θ j ^ 2)) -
          2 * ∑ i : Fin n, ∑ j : Fin n, K i j * (a i * a j * θ i * θ j) := by
      have h1 : ∀ i j : Fin n,
          K i j * (a i * θ i - a j * θ j) ^ 2 =
            K i j * (a i ^ 2 * θ i ^ 2) + K i j * (a j ^ 2 * θ j ^ 2) -
              2 * (K i j * (a i * a j * θ i * θ j)) := fun i j => by ring
      simp_rw [h1, Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum]
    rw [hexp, hsym_quad (fun i => a i ^ 2 * θ i ^ 2) K hKsym]
    have hcomb :
        ∑ i : Fin n, ∑ j : Fin n, K i j * (a i ^ 2 * θ i ^ 2 - a i * a j * θ i * θ j) =
          (∑ i : Fin n, ∑ j : Fin n, K i j * (a i ^ 2 * θ i ^ 2)) -
          (∑ i : Fin n, ∑ j : Fin n, K i j * (a i * a j * θ i * θ j)) := by
      have h2 : ∀ i j : Fin n,
          K i j * (a i ^ 2 * θ i ^ 2 - a i * a j * θ i * θ j) =
            K i j * (a i ^ 2 * θ i ^ 2) - K i j * (a i * a j * θ i * θ j) := fun i j => by ring
      simp_rw [h2, Finset.sum_sub_distrib]
    rw [hcomb]
    ring
  have htheta_sq :
      ∑ i : Fin n, ∑ j : Fin n, K i j * a i * a j * (θ i - θ j) ^ 2 =
        2 * ∑ i : Fin n, ∑ j : Fin n, K i j * a i * a j * (θ i ^ 2 - θ i * θ j) := by
    have hKaa_sym : ∀ i j : Fin n, K i j * a i * a j = K j i * a j * a i := by
      intro i j; rw [hKsym i j]; ring
    have hexp :
        ∑ i : Fin n, ∑ j : Fin n, K i j * a i * a j * (θ i - θ j) ^ 2 =
          (∑ i : Fin n, ∑ j : Fin n, (K i j * a i * a j) * (θ i ^ 2)) +
          (∑ i : Fin n, ∑ j : Fin n, (K i j * a i * a j) * (θ j ^ 2)) -
          2 * ∑ i : Fin n, ∑ j : Fin n, (K i j * a i * a j) * (θ i * θ j) := by
      have h1 : ∀ i j : Fin n,
          K i j * a i * a j * (θ i - θ j) ^ 2 =
            (K i j * a i * a j) * (θ i ^ 2) + (K i j * a i * a j) * (θ j ^ 2) -
              2 * ((K i j * a i * a j) * (θ i * θ j)) := fun i j => by ring
      simp_rw [h1, Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum]
    rw [hexp, hsym_quad (fun i => θ i ^ 2) (fun i j => K i j * a i * a j) hKaa_sym]
    have hcomb :
        ∑ i : Fin n, ∑ j : Fin n, K i j * a i * a j * (θ i ^ 2 - θ i * θ j) =
          (∑ i : Fin n, ∑ j : Fin n, (K i j * a i * a j) * (θ i ^ 2)) -
          (∑ i : Fin n, ∑ j : Fin n, (K i j * a i * a j) * (θ i * θ j)) := by
      have h2 : ∀ i j : Fin n,
          K i j * a i * a j * (θ i ^ 2 - θ i * θ j) =
            (K i j * a i * a j) * (θ i ^ 2) - (K i j * a i * a j) * (θ i * θ j) := fun i j => by ring
      simp_rw [h2, Finset.sum_sub_distrib]
    rw [hcomb]
    ring
  rw [hpot, hpsi_sq, htheta_sq]
  have hmerge :
      (1 / 2 : ℝ) * (2 * ∑ i : Fin n, ∑ j : Fin n, K i j * (a i ^ 2 * θ i ^ 2 - a i * a j * θ i * θ j)) +
          ∑ i : Fin n, ∑ j : Fin n, K i j * (a i * a j - a i ^ 2) * θ i ^ 2 =
        ∑ i : Fin n, ∑ j : Fin n,
          (K i j * (a i ^ 2 * θ i ^ 2 - a i * a j * θ i * θ j) + K i j * (a i * a j - a i ^ 2) * θ i ^ 2) := by
    rw [show (1 / 2 : ℝ) * (2 * ∑ i : Fin n, ∑ j : Fin n,
        K i j * (a i ^ 2 * θ i ^ 2 - a i * a j * θ i * θ j)) =
      ∑ i : Fin n, ∑ j : Fin n, K i j * (a i ^ 2 * θ i ^ 2 - a i * a j * θ i * θ j) by ring]
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← Finset.sum_add_distrib]
  rw [hmerge, show (1 / 2 : ℝ) * (2 * ∑ i : Fin n, ∑ j : Fin n,
      K i j * a i * a j * (θ i ^ 2 - θ i * θ j)) =
    ∑ i : Fin n, ∑ j : Fin n, K i j * a i * a j * (θ i ^ 2 - θ i * θ j) by ring]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring

private lemma conformalEffectivePotential_sum_ibp {n : ℕ} (K : Fin n → Fin n → ℝ)
    (hKsym : ∀ i j, K i j = K j i) (a : Fin n → ℝ) (ha : ∀ i, 0 < a i) :
    ∑ i : Fin n, conformalEffectivePotential K a i =
      (1 / 2 : ℝ) * ∑ i : Fin n, ∑ j : Fin n, K i j * ((a i - a j) ^ 2 / (a i * a j)) := by
  have h1 :
      ∑ i : Fin n, conformalEffectivePotential K a i =
        ∑ i : Fin n, ∑ j : Fin n, K i j * (a j / a i - 1) := by
    refine Finset.sum_congr rfl fun i _ => ?_
    unfold conformalEffectivePotential
    rw [Finset.sum_div]
    refine Finset.sum_congr rfl fun j _ => ?_
    have hai : a i ≠ 0 := (ha i).ne'
    field_simp [hai]
  have hswap :
      ∑ i : Fin n, ∑ j : Fin n, K i j * (a j / a i - 1) =
        ∑ i : Fin n, ∑ j : Fin n, K i j * (a i / a j - 1) := by
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    rw [hKsym j i]
  have h2 :
      2 * (∑ i : Fin n, ∑ j : Fin n, K i j * (a j / a i - 1)) =
        ∑ i : Fin n, ∑ j : Fin n, K i j * ((a i - a j) ^ 2 / (a i * a j)) := by
    calc 2 * (∑ i : Fin n, ∑ j : Fin n, K i j * (a j / a i - 1))
        = (∑ i : Fin n, ∑ j : Fin n, K i j * (a j / a i - 1)) +
          (∑ i : Fin n, ∑ j : Fin n, K i j * (a j / a i - 1)) := by ring
      _ = (∑ i : Fin n, ∑ j : Fin n, K i j * (a j / a i - 1)) +
          (∑ i : Fin n, ∑ j : Fin n, K i j * (a i / a j - 1)) := by nth_rw 2 [hswap]
      _ = ∑ i : Fin n, ∑ j : Fin n, (K i j * (a j / a i - 1) + K i j * (a i / a j - 1)) := by
            rw [← Finset.sum_add_distrib]
            refine Finset.sum_congr rfl fun i _ => ?_
            rw [← Finset.sum_add_distrib]
      _ = ∑ i : Fin n, ∑ j : Fin n, K i j * ((a i - a j) ^ 2 / (a i * a j)) := by
            refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
            have hai : a i ≠ 0 := (ha i).ne'
            have haj : a j ≠ 0 := (ha j).ne'
            field_simp [hai, haj]
            ring
  rw [h1]
  linarith

private lemma sakharovInducedCoshAction_eq_half_trace {n : ℕ} (S₀ : ℝ)
    (K : Fin n → Fin n → ℝ) (hKsym : ∀ i j, K i j = K j i) (σ : Fin n → ℝ) :
    sakharovInducedCoshAction S₀ K σ =
      (1 / 2 : ℝ) * S₀ * ∑ i : Fin n, conformalEffectivePotential K (fun j => Real.exp (σ j)) i := by
  rw [conformalEffectivePotential_sum_ibp K hKsym (fun j => Real.exp (σ j)) (fun j => Real.exp_pos _)]
  unfold sakharovInducedCoshAction
  have hsum :
      ∑ i : Fin n, ∑ j : Fin n,
          K i j * ((Real.exp (σ i) - Real.exp (σ j)) ^ 2 / (Real.exp (σ i) * Real.exp (σ j))) =
        2 * ∑ i : Fin n, ∑ j : Fin n, K i j * (Real.cosh (σ i - σ j) - 1) := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [exp_diff_sq_div_mul]
    ring
  rw [hsum]
  ring

private lemma sakharovInducedCoshAction_hasDerivAt_first {n : ℕ} (S₀ : ℝ)
    (K : Fin n → Fin n → ℝ) (σ : Fin n → ℝ) (ε : ℝ) :
    HasDerivAt
      (fun t : ℝ => sakharovInducedCoshAction S₀ K (fun i => t * σ i))
      ((1 / 2 : ℝ) * S₀ * ∑ i : Fin n, ∑ j : Fin n,
        K i j * (Real.sinh (ε * (σ i - σ j)) * (σ i - σ j)))
      ε := by
  have hfun : (fun t : ℝ => sakharovInducedCoshAction S₀ K (fun i => t * σ i)) =
      (fun t : ℝ => (1 / 2 : ℝ) * S₀ * ∑ i : Fin n, ∑ j : Fin n,
        K i j * (Real.cosh (t * (σ i - σ j)) - 1)) := by
    ext t
    unfold sakharovInducedCoshAction
    congr 1
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    ring_nf
  rw [hfun]
  have hinner : ∀ i j : Fin n,
      HasDerivAt (fun t : ℝ => K i j * (Real.cosh (t * (σ i - σ j)) - 1))
        (K i j * (Real.sinh (ε * (σ i - σ j)) * (σ i - σ j))) ε := by
    intro i j
    have hlin : HasDerivAt (fun t : ℝ => t * (σ i - σ j)) (σ i - σ j) ε := by
      simpa using (hasDerivAt_id ε).mul_const (σ i - σ j)
    have hcosh : HasDerivAt (fun t : ℝ => Real.cosh (t * (σ i - σ j)))
        (Real.sinh (ε * (σ i - σ j)) * (σ i - σ j)) ε := by
      simpa [Function.comp_def] using (Real.hasDerivAt_cosh (ε * (σ i - σ j))).comp ε hlin
    have hsub : HasDerivAt (fun t : ℝ => Real.cosh (t * (σ i - σ j)) - 1)
        (Real.sinh (ε * (σ i - σ j)) * (σ i - σ j)) ε := by
      simpa using hcosh.sub_const (1 : ℝ)
    exact hsub.const_mul (K i j)
  have hsum :
      HasDerivAt
        (fun t : ℝ => ∑ i : Fin n, ∑ j : Fin n, K i j * (Real.cosh (t * (σ i - σ j)) - 1))
        (∑ i : Fin n, ∑ j : Fin n, K i j * (Real.sinh (ε * (σ i - σ j)) * (σ i - σ j))) ε := by
    refine HasDerivAt.fun_sum fun i _ => ?_
    refine HasDerivAt.fun_sum fun j _ => hinner i j
  exact hsum.const_mul ((1 / 2 : ℝ) * S₀)

private lemma sakharovInducedCoshAction_hasDerivAt_second_zero {n : ℕ} (S₀ : ℝ)
    (K : Fin n → Fin n → ℝ) (σ : Fin n → ℝ) :
    HasDerivAt
      (fun ε : ℝ => (1 / 2 : ℝ) * S₀ * ∑ i : Fin n, ∑ j : Fin n,
        K i j * (Real.sinh (ε * (σ i - σ j)) * (σ i - σ j)))
      ((1 / 2 : ℝ) * S₀ * ∑ i : Fin n, ∑ j : Fin n, K i j * (σ i - σ j) ^ 2)
      0 := by
  have hinner : ∀ i j : Fin n,
      HasDerivAt (fun ε : ℝ => K i j * (Real.sinh (ε * (σ i - σ j)) * (σ i - σ j)))
        (K i j * (σ i - σ j) ^ 2) 0 := by
    intro i j
    have hlin : HasDerivAt (fun ε : ℝ => ε * (σ i - σ j)) (σ i - σ j) 0 := by
      simpa using (hasDerivAt_id (0 : ℝ)).mul_const (σ i - σ j)
    have hsinh : HasDerivAt (fun ε : ℝ => Real.sinh (ε * (σ i - σ j)))
        (Real.cosh ((0 : ℝ) * (σ i - σ j)) * (σ i - σ j)) 0 := by
      simpa [Function.comp_def] using (Real.hasDerivAt_sinh ((0 : ℝ) * (σ i - σ j))).comp 0 hlin
    have hmul : HasDerivAt (fun ε : ℝ => Real.sinh (ε * (σ i - σ j)) * (σ i - σ j))
        (Real.cosh ((0 : ℝ) * (σ i - σ j)) * (σ i - σ j) * (σ i - σ j)) 0 :=
      hsinh.mul_const (σ i - σ j)
    convert hmul.const_mul (K i j) using 1
    simp only [zero_mul, Real.cosh_zero, one_mul]
    ring
  have hsum :
      HasDerivAt
        (fun ε : ℝ => ∑ i : Fin n, ∑ j : Fin n, K i j * (Real.sinh (ε * (σ i - σ j)) * (σ i - σ j)))
        (∑ i : Fin n, ∑ j : Fin n, K i j * (σ i - σ j) ^ 2) 0 := by
    refine HasDerivAt.fun_sum fun i _ => ?_
    refine HasDerivAt.fun_sum fun j _ => hinner i j
  exact hsum.const_mul ((1 / 2 : ℝ) * S₀)

/-- **Theorem 1 (Module 32, Part 1 — `LT-38`, `root := .mathematics`):**
All-Orders Conformal-Amplitude Graph Identity, Discrete IBP, Posited Induced `cosh` Action
(`m_grav^2 ≡ 0`, Quadratic Lower Envelope Sharp to Second Order, Exact 1st/2nd `HasDerivAt`),
Pointwise Temporal Conformal Identity, and Concrete `n = 2` Non-Vacuity Witness. -/
theorem sakharov_conformal_amplitude_graph_identity_and_cosh_action :
    -- (1a) Exact all-orders spatial conformal substitution identity on any symmetric weighted graph
    (∀ (n : ℕ) (K : Fin n → Fin n → ℝ) (a θ : Fin n → ℝ),
      (∀ i j, K i j = K j i) → (∀ i, 0 < a i) →
      let ψ : Fin n → ℝ := fun i => a i * θ i
      (1 / 2 : ℝ) * ∑ i : Fin n, ∑ j : Fin n, K i j * a i * a j * (θ i - θ j) ^ 2 =
        (1 / 2 : ℝ) * ∑ i : Fin n, ∑ j : Fin n, K i j * (ψ i - ψ j) ^ 2 +
          ∑ i : Fin n, conformalEffectivePotential K a i * (ψ i) ^ 2) ∧
    -- (1b) Exact discrete IBP, exp-to-cosh, induced cosh action properties, shift invariance (m_grav^2 = 0),
    --      global quadratic lower envelope, and exact 1st & 2nd HasDerivAt at ε = 0
    ((∀ (n : ℕ) (K : Fin n → Fin n → ℝ) (a : Fin n → ℝ),
        (∀ i j, K i j = K j i) → (∀ i, 0 < a i) →
        ∑ i : Fin n, conformalEffectivePotential K a i =
          (1 / 2 : ℝ) * ∑ i : Fin n, ∑ j : Fin n, K i j * ((a i - a j) ^ 2 / (a i * a j))) ∧
     (∀ x y : ℝ,
        (Real.exp x - Real.exp y) ^ 2 / (Real.exp x * Real.exp y) =
          2 * (Real.cosh (x - y) - 1)) ∧
     (∀ (n : ℕ) (S₀ : ℝ) (K : Fin n → Fin n → ℝ) (σ : Fin n → ℝ),
        (∀ i j, K i j = K j i) →
        sakharovInducedCoshAction S₀ K σ =
          (1 / 2 : ℝ) * S₀ * ∑ i : Fin n, conformalEffectivePotential K (fun j => Real.exp (σ j)) i) ∧
     (∀ (n : ℕ) (S₀ : ℝ) (K : Fin n → Fin n → ℝ) (σ : Fin n → ℝ),
        0 ≤ S₀ → (∀ i j, 0 ≤ K i j) →
        0 ≤ sakharovInducedCoshAction S₀ K σ ∧
        (1 / 4 : ℝ) * S₀ * ∑ i : Fin n, ∑ j : Fin n, K i j * (σ i - σ j) ^ 2 ≤
          sakharovInducedCoshAction S₀ K σ) ∧
     (∀ (n : ℕ) (S₀ : ℝ) (K : Fin n → Fin n → ℝ) (σ : Fin n → ℝ),
        0 < S₀ → (∀ i j, 0 ≤ K i j) →
        (sakharovInducedCoshAction S₀ K σ = 0 ↔ ∀ i j, 0 < K i j → σ i = σ j)) ∧
     (∀ (n : ℕ) (S₀ : ℝ) (K : Fin n → Fin n → ℝ) (σ : Fin n → ℝ) (c : ℝ),
        sakharovInducedCoshAction S₀ K (fun i => σ i + c) = sakharovInducedCoshAction S₀ K σ) ∧
     (∀ (n : ℕ) (S₀ : ℝ) (K : Fin n → Fin n → ℝ) (σ : Fin n → ℝ),
        let f : ℝ → ℝ := fun ε => sakharovInducedCoshAction S₀ K (fun i => ε * σ i)
        let f' : ℝ → ℝ := fun ε => (1 / 2 : ℝ) * S₀ * ∑ i : Fin n, ∑ j : Fin n,
          K i j * (Real.sinh (ε * (σ i - σ j)) * (σ i - σ j))
        (∀ ε : ℝ, HasDerivAt f (f' ε) ε) ∧
        HasDerivAt f 0 0 ∧
        HasDerivAt f' ((1 / 2 : ℝ) * S₀ * ∑ i : Fin n, ∑ j : Fin n, K i j * (σ i - σ j) ^ 2) 0 ∧
        deriv (deriv f) 0 = (1 / 2 : ℝ) * S₀ * ∑ i : Fin n, ∑ j : Fin n, K i j * (σ i - σ j) ^ 2)) ∧
    -- (1c) Exact pointwise temporal conformal substitution identity (HasDerivAt) & exponential corollary
    ((∀ (a a_dot θ : ℝ → ℝ) (t a'' θ' : ℝ),
        0 < a t → HasDerivAt a (a_dot t) t → HasDerivAt a_dot a'' t → HasDerivAt θ θ' t →
        let ψ : ℝ → ℝ := fun s => a s * θ s
        let ψ' : ℝ := a_dot t * θ t + a t * θ'
        let D_tot : ℝ :=
          ((a'' * a t - (a_dot t) ^ 2) / (a t) ^ 2) * (ψ t) ^ 2 +
            (a_dot t / a t) * (2 * ψ t * ψ')
        HasDerivAt ψ ψ' t ∧
        HasDerivAt (fun s => (a_dot s / a s) * (ψ s) ^ 2) D_tot t ∧
        (a t) ^ 2 * θ' ^ 2 = ψ' ^ 2 + (a'' / a t) * (ψ t) ^ 2 - D_tot) ∧
     (∀ (σ σ_dot : ℝ → ℝ) (t σ'' : ℝ),
        HasDerivAt σ (σ_dot t) t → HasDerivAt σ_dot σ'' t →
        let a : ℝ → ℝ := fun s => Real.exp (σ s)
        let a_dot : ℝ → ℝ := fun s => Real.exp (σ s) * σ_dot s
        HasDerivAt a (a_dot t) t ∧
        HasDerivAt a_dot (Real.exp (σ t) * (σ'' + (σ_dot t) ^ 2)) t ∧
        HasDerivAt (fun s => a_dot s / a s) σ'' t ∧
        (Real.exp (σ t) * (σ'' + (σ_dot t) ^ 2)) / a t - σ'' = (σ_dot t) ^ 2 ∧
        0 ≤ (σ_dot t) ^ 2)) ∧
    -- (1d) Concrete n = 2 non-vacuity witness at σ = (0, ln 2), a = (1, 2), θ = (1, 3), S₀ = 4
    (let K : Fin 2 → Fin 2 → ℝ := ![![0, 1], ![1, 0]]
     let σ : Fin 2 → ℝ := ![0, Real.log 2]
     let a : Fin 2 → ℝ := fun i => Real.exp (σ i)
     let θ : Fin 2 → ℝ := ![1, 3]
     a 0 = 1 ∧ a 1 = 2 ∧
     conformalEffectivePotential K a 0 = 1 ∧
     conformalEffectivePotential K a 1 = -(1 / 2 : ℝ) ∧
     ∑ i : Fin 2, conformalEffectivePotential K a i = 1 / 2 ∧
     Real.cosh (Real.log 2) - 1 = 1 / 4 ∧
     sakharovInducedCoshAction 4 K σ = 1 ∧
     0 < sakharovInducedCoshAction 4 K σ ∧
     sakharovInducedCoshAction 4 K (fun i => σ i + 5) = 1 ∧
     (1 / 2 : ℝ) * ∑ i : Fin 2, ∑ j : Fin 2, K i j * a i * a j * (θ i - θ j) ^ 2 = 8 ∧
     (1 / 2 : ℝ) * ∑ i : Fin 2, ∑ j : Fin 2, K i j * (a i * θ i - a j * θ j) ^ 2 +
       ∑ i : Fin 2, conformalEffectivePotential K a i * (a i * θ i) ^ 2 = 8) := by
  refine ⟨?_, ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩, ⟨?_, ?_⟩, ?_⟩
  · -- (1a)
    intro n K a θ hKsym ha
    exact spatial_conformal_substitution K hKsym a ha θ
  · -- (1b-i) Discrete IBP
    intro n K a hKsym ha
    exact conformalEffectivePotential_sum_ibp K hKsym a ha
  · -- (1b-ii) exp-to-cosh
    exact exp_diff_sq_div_mul
  · -- (1b-iii) trace bridge
    intro n S₀ K σ hKsym
    exact sakharovInducedCoshAction_eq_half_trace S₀ K hKsym σ
  · -- (1b-iv) Nonnegativity & global quadratic lower envelope
    intro n S₀ K σ hS0 hKnn
    constructor
    · unfold sakharovInducedCoshAction
      have hsum : 0 ≤ ∑ i : Fin n, ∑ j : Fin n, K i j * (Real.cosh (σ i - σ j) - 1) :=
        Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ =>
          mul_nonneg (hKnn i j) (cosh_sub_one_nonneg _)
      exact mul_nonneg (mul_nonneg (by norm_num) hS0) hsum
    · unfold sakharovInducedCoshAction
      have hsum_le :
          ∑ i : Fin n, ∑ j : Fin n, K i j * ((σ i - σ j) ^ 2 / 2) ≤
            ∑ i : Fin n, ∑ j : Fin n, K i j * (Real.cosh (σ i - σ j) - 1) :=
        Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ =>
          mul_le_mul_of_nonneg_left (sq_div_two_le_cosh_sub_one _) (hKnn i j)
      have hpull :
          (1 / 4 : ℝ) * S₀ * ∑ i : Fin n, ∑ j : Fin n, K i j * (σ i - σ j) ^ 2 =
            (1 / 2 : ℝ) * S₀ * ∑ i : Fin n, ∑ j : Fin n, K i j * ((σ i - σ j) ^ 2 / 2) := by
        have h2 : ∑ i : Fin n, ∑ j : Fin n, K i j * ((σ i - σ j) ^ 2 / 2) =
            (1 / 2 : ℝ) * ∑ i : Fin n, ∑ j : Fin n, K i j * (σ i - σ j) ^ 2 := by
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl fun i _ => ?_
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl fun j _ => by ring
        rw [h2]
        ring
      rw [hpull]
      exact mul_le_mul_of_nonneg_left hsum_le (mul_nonneg (by norm_num) hS0)
  · -- (1b-v) Exact zero-action characterization
    intro n S₀ K σ hS0 hKnn
    unfold sakharovInducedCoshAction
    have hcoeff_ne : (1 / 2 : ℝ) * S₀ ≠ 0 := by positivity
    constructor
    · intro hzero i j hKpos
      have hsum0 : ∑ i' : Fin n, ∑ j' : Fin n, K i' j' * (Real.cosh (σ i' - σ j') - 1) = 0 :=
        (mul_eq_zero.mp hzero).resolve_left hcoeff_ne
      have hi0 : ∑ j' : Fin n, K i j' * (Real.cosh (σ i - σ j') - 1) = 0 :=
        (Finset.sum_eq_zero_iff_of_nonneg fun i' _ =>
          Finset.sum_nonneg fun j' _ => mul_nonneg (hKnn i' j') (cosh_sub_one_nonneg _)).mp hsum0 i (Finset.mem_univ i)
      have hij0 : K i j * (Real.cosh (σ i - σ j) - 1) = 0 :=
        (Finset.sum_eq_zero_iff_of_nonneg fun j' _ =>
          mul_nonneg (hKnn i j') (cosh_sub_one_nonneg _)).mp hi0 j (Finset.mem_univ j)
      have hcosh0 : Real.cosh (σ i - σ j) - 1 = 0 := (mul_eq_zero.mp hij0).resolve_left hKpos.ne'
      exact sub_eq_zero.mp ((cosh_sub_one_eq_zero_iff _).mp hcosh0)
    · intro hconst
      have hsum0 : ∑ i : Fin n, ∑ j : Fin n, K i j * (Real.cosh (σ i - σ j) - 1) = 0 := by
        refine Finset.sum_eq_zero fun i _ => Finset.sum_eq_zero fun j _ => ?_
        rcases eq_or_lt_of_le (hKnn i j) with hK0 | hKpos
        · rw [← hK0, zero_mul]
        · rw [hconst i j hKpos, sub_self, Real.cosh_zero, sub_self, mul_zero]
      rw [hsum0, mul_zero]
  · -- (1b-vi) Exact all-orders global shift invariance (m_grav^2 = 0)
    intro n S₀ K σ c
    unfold sakharovInducedCoshAction
    congr 1
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    rw [show (σ i + c) - (σ j + c) = σ i - σ j by ring]
  · -- (1b-vii) Exact 1st and 2nd HasDerivAt at ε = 0
    intro n S₀ K σ
    dsimp only
    have hf1 := fun ε => sakharovInducedCoshAction_hasDerivAt_first S₀ K σ ε
    have hf1_zero :
        HasDerivAt (fun ε : ℝ => sakharovInducedCoshAction S₀ K (fun i => ε * σ i)) 0 0 := by
      have h0 := hf1 0
      convert h0 using 1
      simp only [zero_mul, Real.sinh_zero, mul_zero, Finset.sum_const_zero]
    have hf2_zero := sakharovInducedCoshAction_hasDerivAt_second_zero S₀ K σ
    have hderiv_eq :
        deriv (fun ε : ℝ => sakharovInducedCoshAction S₀ K (fun i => ε * σ i)) =
          fun ε : ℝ => (1 / 2 : ℝ) * S₀ * ∑ i : Fin n, ∑ j : Fin n,
            K i j * (Real.sinh (ε * (σ i - σ j)) * (σ i - σ j)) := by
      ext ε
      exact (hf1 ε).deriv
    have hd2 :
        deriv (deriv (fun ε : ℝ => sakharovInducedCoshAction S₀ K (fun i => ε * σ i))) 0 =
          (1 / 2 : ℝ) * S₀ * ∑ i : Fin n, ∑ j : Fin n, K i j * (σ i - σ j) ^ 2 := by
      rw [hderiv_eq]
      exact hf2_zero.deriv
    exact ⟨hf1, hf1_zero, hf2_zero, hd2⟩
  · -- (1c-i) Pointwise temporal conformal substitution identity (HasDerivAt)
    intro a a_dot θ t a'' θ' ha_pos ha ha' hθ
    dsimp only
    have hψ : HasDerivAt (fun s => a s * θ s) (a_dot t * θ t + a t * θ') t := ha.mul hθ
    have hdiv : HasDerivAt (fun s => a_dot s / a s)
        ((a'' * a t - a_dot t * a_dot t) / (a t) ^ 2) t :=
      ha'.div ha ha_pos.ne'
    have hψsq : HasDerivAt (fun s => (a s * θ s) ^ 2)
        (2 * (a t * θ t) ^ (2 - 1) * (a_dot t * θ t + a t * θ')) t :=
      hψ.pow 2
    have hprod :
        HasDerivAt (fun s => (a_dot s / a s) * (a s * θ s) ^ 2)
          (((a'' * a t - (a_dot t) ^ 2) / (a t) ^ 2) * (a t * θ t) ^ 2 +
            (a_dot t / a t) * (2 * (a t * θ t) * (a_dot t * θ t + a t * θ'))) t := by
      convert hdiv.mul hψsq using 1
      ring
    have halg :
        (a t) ^ 2 * θ' ^ 2 =
          (a_dot t * θ t + a t * θ') ^ 2 + (a'' / a t) * (a t * θ t) ^ 2 -
            (((a'' * a t - (a_dot t) ^ 2) / (a t) ^ 2) * (a t * θ t) ^ 2 +
              (a_dot t / a t) * (2 * (a t * θ t) * (a_dot t * θ t + a t * θ'))) := by
      have hat : a t ≠ 0 := ha_pos.ne'
      field_simp [hat]
      ring
    exact ⟨hψ, hprod, halg⟩
  · -- (1c-ii) Exponential temporal corollary (a = exp ∘ σ)
    intro σ σ_dot t σ'' hσ hσ'
    dsimp only
    have ha : HasDerivAt (fun s => Real.exp (σ s)) (Real.exp (σ t) * σ_dot t) t :=
      (Real.hasDerivAt_exp (σ t)).comp t hσ
    have ha' :
        HasDerivAt (fun s => Real.exp (σ s) * σ_dot s)
          (Real.exp (σ t) * (σ'' + (σ_dot t) ^ 2)) t := by
      convert ha.mul hσ' using 1
      ring
    have hratio : HasDerivAt (fun s => Real.exp (σ s) * σ_dot s / Real.exp (σ s)) σ'' t := by
      have hfun : (fun s => Real.exp (σ s) * σ_dot s / Real.exp (σ s)) = σ_dot := by
        ext s
        exact mul_div_cancel_left₀ (σ_dot s) (Real.exp_ne_zero (σ s))
      rw [hfun]
      exact hσ'
    have hdiff :
        (Real.exp (σ t) * (σ'' + (σ_dot t) ^ 2)) / Real.exp (σ t) - σ'' = (σ_dot t) ^ 2 := by
      rw [mul_div_cancel_left₀ _ (Real.exp_ne_zero (σ t))]
      ring
    exact ⟨ha, ha', hratio, hdiff, sq_nonneg _⟩
  · -- (1d) Concrete n = 2 witness
    dsimp only
    let K : Fin 2 → Fin 2 → ℝ := ![![0, 1], ![1, 0]]
    let σ : Fin 2 → ℝ := ![0, Real.log 2]
    let a : Fin 2 → ℝ := fun i => Real.exp (σ i)
    let θ : Fin 2 → ℝ := ![1, 3]
    have ha0 : a 0 = 1 := by simp [a, σ]
    have ha1 : a 1 = 2 := by
      simp only [a, σ, Matrix.cons_val_one]
      exact Real.exp_log (by norm_num : (0 : ℝ) < 2)
    have hv0 : conformalEffectivePotential K a 0 = 1 := by
      unfold conformalEffectivePotential
      simp only [Fin.sum_univ_two, K, Matrix.cons_val_zero, Matrix.cons_val_one, ha0, ha1]
      norm_num
    have hv1 : conformalEffectivePotential K a 1 = -(1 / 2 : ℝ) := by
      unfold conformalEffectivePotential
      simp only [Fin.sum_univ_two, K, Matrix.cons_val_zero, Matrix.cons_val_one, ha0, ha1]
      norm_num
    have hvsum : ∑ i : Fin 2, conformalEffectivePotential K a i = 1 / 2 := by
      simp only [Fin.sum_univ_two, hv0, hv1]
      norm_num
    have hcosh : Real.cosh (Real.log 2) - 1 = 1 / 4 := by
      have h := exp_diff_sq_div_mul (Real.log 2) 0
      simp only [Real.exp_zero, mul_one, sub_zero, Real.exp_log (by norm_num : (0 : ℝ) < 2)] at h
      linarith
    have hKsym : ∀ i j : Fin 2, K i j = K j i := by
      intro i j
      fin_cases i <;> fin_cases j <;> simp [K]
    have hE : sakharovInducedCoshAction 4 K σ = 1 := by
      rw [sakharovInducedCoshAction_eq_half_trace 4 K hKsym σ]
      change (1 / 2 : ℝ) * 4 * ∑ i : Fin 2, conformalEffectivePotential K a i = 1
      rw [hvsum]
      norm_num
    have hEpos : 0 < sakharovInducedCoshAction 4 K σ := by rw [hE]; norm_num
    have hEshift : sakharovInducedCoshAction 4 K (fun i => σ i + 5) = 1 := by
      have hs : sakharovInducedCoshAction 4 K (fun i => σ i + 5) = sakharovInducedCoshAction 4 K σ := by
        unfold sakharovInducedCoshAction
        congr 1
        refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
        rw [show (σ i + 5) - (σ j + 5) = σ i - σ j by ring]
      rw [hs, hE]
    have hLHS :
        (1 / 2 : ℝ) * ∑ i : Fin 2, ∑ j : Fin 2, K i j * a i * a j * (θ i - θ j) ^ 2 = 8 := by
      simp only [Fin.sum_univ_two, K, θ, Matrix.cons_val_zero, Matrix.cons_val_one, ha0, ha1]
      norm_num
    have hRHS :
        (1 / 2 : ℝ) * ∑ i : Fin 2, ∑ j : Fin 2, K i j * (a i * θ i - a j * θ j) ^ 2 +
          ∑ i : Fin 2, conformalEffectivePotential K a i * (a i * θ i) ^ 2 = 8 := by
      simp only [Fin.sum_univ_two, K, θ, Matrix.cons_val_zero, Matrix.cons_val_one, ha0, ha1, hv0, hv1]
      norm_num
    exact ⟨ha0, ha1, hv0, hv1, hvsum, hcosh, hE, hEpos, hEshift, hLHS, hRHS⟩

end ConformalGraphIdentity

/-! ## Section 2: Theorem 2 — Common-Scale Invariance of Module 29B's 3D Diamond Bloch Dispersion & Bipartite Checkerboard Static-Degeneracy Lifting -/

section DiamondSpeedAndCheckerboardGauge

/-- Bipartite checkerboard shift of a log-amplitude field `σ` with sublattice assignment
`sub : Fin n → Bool`: adds `+c` on `sub i = true` and `-c` on `sub i = false`. -/
def checkerboardShift {n : ℕ} (sub : Fin n → Bool) (c : ℝ) (σ : Fin n → ℝ) (i : Fin n) : ℝ :=
  σ i + if sub i then c else -c

private lemma diamondWeightedStructFactor_scale {S₀ : ℝ} (hS0 : 0 < S₀) (K : Fin 4 → ℝ)
    (a_lat : ℝ) (k : Fin 3 → ℝ) :
    diamondWeightedStructFactor (fun a => S₀ * K a) a_lat k =
      (S₀ : ℂ) * diamondWeightedStructFactor K a_lat k ∧
    diamondWeightedStructFactorAbs (fun a => S₀ * K a) a_lat k =
      S₀ * diamondWeightedStructFactorAbs K a_lat k ∧
    diamondScalarMode (fun a => S₀ * K a) = S₀ * diamondScalarMode K := by
  have hre : diamondWeightedStructFactorRe (fun a => S₀ * K a) a_lat k =
      S₀ * diamondWeightedStructFactorRe K a_lat k := by
    unfold diamondWeightedStructFactorRe
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun a _ => by ring
  have him : diamondWeightedStructFactorIm (fun a => S₀ * K a) a_lat k =
      S₀ * diamondWeightedStructFactorIm K a_lat k := by
    unfold diamondWeightedStructFactorIm
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun a _ => by ring
  have hf : diamondWeightedStructFactor (fun a => S₀ * K a) a_lat k =
      (S₀ : ℂ) * diamondWeightedStructFactor K a_lat k := by
    apply Complex.ext
    · simp [diamondWeightedStructFactor, hre]
    · simp [diamondWeightedStructFactor, him]
  have habs : diamondWeightedStructFactorAbs (fun a => S₀ * K a) a_lat k =
      S₀ * diamondWeightedStructFactorAbs K a_lat k := by
    unfold diamondWeightedStructFactorAbs diamondWeightedStructFactorNormSq
    rw [hre, him,
      show (S₀ * diamondWeightedStructFactorRe K a_lat k) ^ 2 +
          (S₀ * diamondWeightedStructFactorIm K a_lat k) ^ 2 =
        S₀ ^ 2 * ((diamondWeightedStructFactorRe K a_lat k) ^ 2 +
          (diamondWeightedStructFactorIm K a_lat k) ^ 2) by ring]
    rw [Real.sqrt_mul (sq_nonneg S₀), Real.sqrt_sq hS0.le]
  have hS : diamondScalarMode (fun a => S₀ * K a) = S₀ * diamondScalarMode K := by
    unfold diamondScalarMode
    ring
  exact ⟨hf, habs, hS⟩

private lemma diamondWeightedBloch_scale_inv {S₀ I₀ : ℝ} (hS0 : 0 < S₀) (K : Fin 4 → ℝ)
    (a_lat : ℝ) (k : Fin 3 → ℝ) :
    diamondWeightedBlochMatrix (S₀ * I₀) (fun a => S₀ * K a) a_lat k =
      diamondWeightedBlochMatrix I₀ K a_lat k ∧
    diamondWeightedAcousticOmegaSq (S₀ * I₀) (fun a => S₀ * K a) a_lat k =
      diamondWeightedAcousticOmegaSq I₀ K a_lat k ∧
    diamondWeightedOpticalOmegaSq (S₀ * I₀) (fun a => S₀ * K a) a_lat k =
      diamondWeightedOpticalOmegaSq I₀ K a_lat k := by
  have hsc := diamondWeightedStructFactor_scale hS0 K a_lat k
  have hS0ne : S₀ ≠ 0 := hS0.ne'
  have hS0c : (S₀ : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr hS0ne
  have hmat :
      diamondWeightedBlochMatrix (S₀ * I₀) (fun a => S₀ * K a) a_lat k =
        diamondWeightedBlochMatrix I₀ K a_lat k := by
    have hdiag : diamondScalarMode (fun a => S₀ * K a) / (S₀ * I₀) = diamondScalarMode K / I₀ := by
      rw [hsc.2.2, mul_div_mul_left _ _ hS0ne]
    have hoff :
        -((1 / (S₀ * I₀) : ℝ) : ℂ) * diamondWeightedStructFactor (fun a => S₀ * K a) a_lat k =
          -((1 / I₀ : ℝ) : ℂ) * diamondWeightedStructFactor K a_lat k := by
      rw [hsc.1]
      simp only [Complex.ofReal_div, Complex.ofReal_one, Complex.ofReal_mul]
      field_simp [hS0c]
    have hoff_conj :
        -((1 / (S₀ * I₀) : ℝ) : ℂ) * star (diamondWeightedStructFactor (fun a => S₀ * K a) a_lat k) =
          -((1 / I₀ : ℝ) : ℂ) * star (diamondWeightedStructFactor K a_lat k) := by
      rw [hsc.1, star_mul, Complex.star_def, Complex.conj_ofReal]
      simp only [Complex.ofReal_div, Complex.ofReal_one, Complex.ofReal_mul]
      field_simp [hS0c]
    unfold diamondWeightedBlochMatrix
    rw [hdiag, hoff, hoff_conj]
  have hac :
      diamondWeightedAcousticOmegaSq (S₀ * I₀) (fun a => S₀ * K a) a_lat k =
        diamondWeightedAcousticOmegaSq I₀ K a_lat k := by
    unfold diamondWeightedAcousticOmegaSq
    rw [hsc.2.2, hsc.2.1, ← mul_sub, mul_div_mul_left _ _ hS0ne]
  have hop :
      diamondWeightedOpticalOmegaSq (S₀ * I₀) (fun a => S₀ * K a) a_lat k =
        diamondWeightedOpticalOmegaSq I₀ K a_lat k := by
    unfold diamondWeightedOpticalOmegaSq
    rw [hsc.2.2, hsc.2.1, ← mul_add, mul_div_mul_left _ _ hS0ne]
  exact ⟨hmat, hac, hop⟩

/-- **Theorem 2 (Module 32, Part 2 — `LT-38`, `root := .mathematics`):**
Exact Common-Scale Invariance of Module 29B's 3D Diamond Bloch Dispersion (under posited shared
scaling `(I₀, K) ↦ (S₀ I₀, S₀ K)` for `0 < S₀`), Bipartite Checkerboard Static-Degeneracy vs.
Dynamical Inertia & `E_ind` Lifting, and Concrete 3D Diamond & Bipartite Non-Vacuity Witnesses. -/
theorem diamond_sakharov_induced_speed_identity_and_bipartite_checkerboard_gauge :
    -- (2a) Unconditional common-scale (0 < S₀) invariance of uniform & non-uniform 3D diamond Bloch
    --      dispersion & phase speed (with immediate Minkowski metric/boost corollaries), plus
    --      guarded continuum G_◇^relax(K) squeeze-limit preservation
    ((∀ (S₀ I₀ K₀ a_lat : ℝ), 0 < S₀ →
        let c_ind := diamondAcousticPhaseSpeed (S₀ * I₀) (S₀ * K₀) a_lat
        let c_bare := diamondAcousticPhaseSpeed I₀ K₀ a_lat
        c_ind = c_bare ∧
        (∀ k : Fin 3 → ℝ,
          diamondBlochMatrix (S₀ * I₀) (S₀ * K₀) a_lat k = diamondBlochMatrix I₀ K₀ a_lat k ∧
          diamondAcousticOmegaSq (S₀ * I₀) (S₀ * K₀) a_lat k = diamondAcousticOmegaSq I₀ K₀ a_lat k ∧
          diamondOpticalOmegaSq (S₀ * I₀) (S₀ * K₀) a_lat k = diamondOpticalOmegaSq I₀ K₀ a_lat k) ∧
        minkowskiMetric c_ind 2 = minkowskiMetric c_bare 2 ∧
        (∀ v : ℝ, lorentzBoost c_ind v 2 = lorentzBoost c_bare v 2)) ∧
     (∀ (S₀ I₀ : ℝ) (K : Fin 4 → ℝ) (a_lat : ℝ) (k : Fin 3 → ℝ), 0 < S₀ →
        diamondWeightedBlochMatrix (S₀ * I₀) (fun a => S₀ * K a) a_lat k =
          diamondWeightedBlochMatrix I₀ K a_lat k ∧
        diamondWeightedAcousticOmegaSq (S₀ * I₀) (fun a => S₀ * K a) a_lat k =
          diamondWeightedAcousticOmegaSq I₀ K a_lat k ∧
        diamondWeightedOpticalOmegaSq (S₀ * I₀) (fun a => S₀ * K a) a_lat k =
          diamondWeightedOpticalOmegaSq I₀ K a_lat k) ∧
     (∀ (S₀ I₀ : ℝ) (K : Fin 4 → ℝ) (a_lat : ℝ),
        0 < S₀ → 0 < I₀ → (∀ a, 0 ≤ K a) → 0 < diamondScalarMode K →
        ∀ v : Fin 3 → ℝ,
          Tendsto
            (fun t : ℝ => diamondWeightedAcousticOmegaSq (S₀ * I₀) (fun a => S₀ * K a) a_lat (fun μ => t * v μ) / t ^ 2)
            (𝓝[≠] (0 : ℝ))
            (𝓝 ((a_lat ^ 2 / (2 * I₀)) * dotProduct v (diamondRelaxedAcousticMetric K *ᵥ v))))) ∧
    -- (2b) Bipartite checkerboard static-degeneracy theorem: static bond-coupling invariance vs.
    --      dynamical site-inertia lifting and strict positivity of E_ind on active bipartite vacuum
    (∀ (n : ℕ) (K : Fin n → Fin n → ℝ) (sub : Fin n → Bool) (σ : Fin n → ℝ) (c : ℝ),
      (∀ i j, K i j ≠ 0 → sub i ≠ sub j) →
      (∀ i j : Fin n,
        K i j * Real.exp (checkerboardShift sub c σ i + checkerboardShift sub c σ j) =
          K i j * Real.exp (σ i + σ j)) ∧
      (∀ (I₀ : ℝ), I₀ ≠ 0 → c ≠ 0 → ∀ i : Fin n,
        I₀ * Real.exp (2 * checkerboardShift sub c σ i) ≠ I₀ * Real.exp (2 * σ i)) ∧
      (∀ (S₀ : ℝ), 0 < S₀ → c ≠ 0 → (∀ i j, 0 ≤ K i j) → (∃ i₀ j₀, 0 < K i₀ j₀) →
        0 < sakharovInducedCoshAction S₀ K (checkerboardShift sub c (fun _ => 0)))) ∧
    -- (2c) Concrete 3D diamond (I₀ = 2, K₀ = 1, a_lat = 1, S₀ = 3, K_E = (2,2,1,1)) & n = 2 bipartite witnesses
    ((let K_E : Fin 4 → ℝ := ![2, 2, 1, 1]
      let e₀ : Fin 3 → ℝ := ![1, 0, 0]
      let e₁ : Fin 3 → ℝ := ![0, 1, 0]
      diamondAcousticPhaseSpeed (3 * 2) (3 * 1) 1 = 1 ∧
      diamondAcousticPhaseSpeed (3 * 2) (3 * 1) 1 = diamondAcousticPhaseSpeed 2 1 1 ∧
      Tendsto
        (fun t : ℝ => diamondWeightedAcousticOmegaSq (3 * 2) (fun a => 3 * K_E a) 1 (fun μ => t * e₀ μ) / t ^ 2)
        (𝓝[≠] (0 : ℝ)) (𝓝 (4 / 3 : ℝ)) ∧
      Tendsto
        (fun t : ℝ => diamondWeightedAcousticOmegaSq (3 * 2) (fun a => 3 * K_E a) 1 (fun μ => t * e₁ μ) / t ^ 2)
        (𝓝[≠] (0 : ℝ)) (𝓝 (3 / 2 : ℝ)) ∧
      (4 / 3 : ℝ) ≠ 3 / 2) ∧
     (let K₂ : Fin 2 → Fin 2 → ℝ := ![![0, 1], ![1, 0]]
      let sub₂ : Fin 2 → Bool := ![false, true]
      let σ₀ : Fin 2 → ℝ := fun _ => 0
      let σ_cb : Fin 2 → ℝ := checkerboardShift sub₂ (Real.log 2) σ₀
      K₂ 0 1 * Real.exp (σ_cb 0 + σ_cb 1) = 1 ∧
      (1 : ℝ) * Real.exp (2 * σ_cb 0) = 1 / 4 ∧
      (1 : ℝ) * Real.exp (2 * σ_cb 0) ≠ 1 ∧
      (1 : ℝ) * Real.exp (2 * σ_cb 1) = 4 ∧
      (1 : ℝ) * Real.exp (2 * σ_cb 1) ≠ 1 ∧
      sakharovInducedCoshAction 1 K₂ σ_cb = 9 / 8 ∧
      0 < sakharovInducedCoshAction 1 K₂ σ_cb)) := by
  have h2a_unif :
      ∀ (S₀ I₀ K₀ a_lat : ℝ), 0 < S₀ →
        let c_ind := diamondAcousticPhaseSpeed (S₀ * I₀) (S₀ * K₀) a_lat
        let c_bare := diamondAcousticPhaseSpeed I₀ K₀ a_lat
        c_ind = c_bare ∧
        (∀ k : Fin 3 → ℝ,
          diamondBlochMatrix (S₀ * I₀) (S₀ * K₀) a_lat k = diamondBlochMatrix I₀ K₀ a_lat k ∧
          diamondAcousticOmegaSq (S₀ * I₀) (S₀ * K₀) a_lat k = diamondAcousticOmegaSq I₀ K₀ a_lat k ∧
          diamondOpticalOmegaSq (S₀ * I₀) (S₀ * K₀) a_lat k = diamondOpticalOmegaSq I₀ K₀ a_lat k) ∧
        minkowskiMetric c_ind 2 = minkowskiMetric c_bare 2 ∧
        (∀ v : ℝ, lorentzBoost c_ind v 2 = lorentzBoost c_bare v 2) := by
    intro S₀ I₀ K₀ a_lat hS0
    dsimp only
    have hS0ne : S₀ ≠ 0 := hS0.ne'
    have hc : diamondAcousticPhaseSpeed (S₀ * I₀) (S₀ * K₀) a_lat =
        diamondAcousticPhaseSpeed I₀ K₀ a_lat := by
      unfold diamondAcousticPhaseSpeed
      rw [show 2 * (S₀ * K₀) = S₀ * (2 * K₀) by ring, mul_div_mul_left _ _ hS0ne]
    refine ⟨hc, ?_, by rw [hc], fun v => by rw [hc]⟩
    intro k
    have hrat : (S₀ * K₀) / (S₀ * I₀) = K₀ / I₀ := mul_div_mul_left K₀ I₀ hS0ne
    have h4rat : 4 * (S₀ * K₀) / (S₀ * I₀) = 4 * K₀ / I₀ := by
      rw [show 4 * (S₀ * K₀) = S₀ * (4 * K₀) by ring, mul_div_mul_left _ _ hS0ne]
    refine ⟨?_, ?_, ?_⟩
    · unfold diamondBlochMatrix
      rw [h4rat, hrat]
    · unfold diamondAcousticOmegaSq
      rw [hrat]
    · unfold diamondOpticalOmegaSq
      rw [hrat]
  have h2a_lim :
      ∀ (S₀ I₀ : ℝ) (K : Fin 4 → ℝ) (a_lat : ℝ),
        0 < S₀ → 0 < I₀ → (∀ a, 0 ≤ K a) → 0 < diamondScalarMode K →
        ∀ v : Fin 3 → ℝ,
          Tendsto
            (fun t : ℝ => diamondWeightedAcousticOmegaSq (S₀ * I₀) (fun a => S₀ * K a) a_lat (fun μ => t * v μ) / t ^ 2)
            (𝓝[≠] (0 : ℝ))
            (𝓝 ((a_lat ^ 2 / (2 * I₀)) * dotProduct v (diamondRelaxedAcousticMetric K *ᵥ v))) := by
    intro S₀ I₀ K a_lat hS0 hI hK hS v
    have hlim :=
      (diamond_bipartite_bloch_dispersion_relaxed_metric_limit_and_minkowski_instantiation.2.1.1
        I₀ K a_lat hI hK hS).2 v
    have hfun :
        (fun t : ℝ => diamondWeightedAcousticOmegaSq (S₀ * I₀) (fun a => S₀ * K a) a_lat (fun μ => t * v μ) / t ^ 2) =
          (fun t : ℝ => diamondWeightedAcousticOmegaSq I₀ K a_lat (fun μ => t * v μ) / t ^ 2) := by
      ext t
      rw [(diamondWeightedBloch_scale_inv hS0 K a_lat (fun μ => t * v μ)).2.1]
    rw [hfun]
    exact hlim
  refine ⟨⟨h2a_unif, fun _ _ K a_lat k hS0 => diamondWeightedBloch_scale_inv hS0 K a_lat k, h2a_lim⟩,
    ?_, ⟨?_, ?_⟩⟩
  · -- (2b) Bipartite checkerboard static-degeneracy theorem
    intro n K sub σ c hbip
    refine ⟨?_, ?_, ?_⟩
    · -- Static bond coupling invariance
      intro i j
      by_cases hK0 : K i j = 0
      · simp [hK0]
      · have hne : sub i ≠ sub j := hbip i j hK0
        unfold checkerboardShift
        cases hsi : sub i <;> cases hsj : sub j
        · exfalso; exact hne (hsi.trans hsj.symm)
        · simp only [Bool.false_eq_true, ↓reduceIte, show σ i + -c + (σ j + c) = σ i + σ j by ring]
        · simp only [Bool.false_eq_true, ↓reduceIte, show σ i + c + (σ j + -c) = σ i + σ j by ring]
        · exfalso; exact hne (hsi.trans hsj.symm)
    · -- Dynamical site-inertia lifting
      intro I₀ hI₀ hc i hEq
      have hexp_eq : Real.exp (2 * checkerboardShift sub c σ i) = Real.exp (2 * σ i) :=
        mul_left_cancel₀ hI₀ hEq
      have harg_eq : 2 * checkerboardShift sub c σ i = 2 * σ i := Real.exp_injective hexp_eq
      unfold checkerboardShift at harg_eq
      cases hsi : sub i <;> simp only [hsi, Bool.false_eq_true, ↓reduceIte] at harg_eq <;>
        exact hc (by linarith)
    · -- Strict positivity of induced cosh action on bipartite active edge
      intro S₀ hS0 hc hKnn ⟨i₀, j₀, hKpos⟩
      have hne : sub i₀ ≠ sub j₀ := hbip i₀ j₀ hKpos.ne'
      have hdiff_ne :
          checkerboardShift sub c (fun _ => 0) i₀ - checkerboardShift sub c (fun _ => 0) j₀ ≠ 0 := by
        unfold checkerboardShift
        cases hsi : sub i₀ <;> cases hsj : sub j₀
        · exfalso; exact hne (hsi.trans hsj.symm)
        · simp only [Bool.false_eq_true, ↓reduceIte]; intro h; exact hc (by linarith)
        · simp only [Bool.false_eq_true, ↓reduceIte]; intro h; exact hc (by linarith)
        · exfalso; exact hne (hsi.trans hsj.symm)
      have hcosh_pos :
          0 < Real.cosh (checkerboardShift sub c (fun _ => 0) i₀ -
            checkerboardShift sub c (fun _ => 0) j₀) - 1 := by
        rcases eq_or_lt_of_le (cosh_sub_one_nonneg _) with h0 | hpos
        · exfalso; exact hdiff_ne ((cosh_sub_one_eq_zero_iff _).mp h0.symm)
        · exact hpos
      have hterm_pos :
          0 < K i₀ j₀ * (Real.cosh (checkerboardShift sub c (fun _ => 0) i₀ -
            checkerboardShift sub c (fun _ => 0) j₀) - 1) := mul_pos hKpos hcosh_pos
      have hinner_pos :
          0 < ∑ j : Fin n, K i₀ j * (Real.cosh (checkerboardShift sub c (fun _ => 0) i₀ -
            checkerboardShift sub c (fun _ => 0) j) - 1) :=
        Finset.sum_pos' (fun j _ => mul_nonneg (hKnn i₀ j) (cosh_sub_one_nonneg _))
          ⟨j₀, Finset.mem_univ j₀, hterm_pos⟩
      have hsum_pos :
          0 < ∑ i : Fin n, ∑ j : Fin n, K i j * (Real.cosh (checkerboardShift sub c (fun _ => 0) i -
            checkerboardShift sub c (fun _ => 0) j) - 1) :=
        Finset.sum_pos'
          (fun i _ => Finset.sum_nonneg fun j _ => mul_nonneg (hKnn i j) (cosh_sub_one_nonneg _))
          ⟨i₀, Finset.mem_univ i₀, hinner_pos⟩
      unfold sakharovInducedCoshAction
      exact mul_pos (mul_pos (by norm_num) hS0) hsum_pos
  · -- (2c-i) Concrete 3D diamond witness (I₀ = 2, K₀ = 1, a_lat = 1, S₀ = 3, K_E = (2,2,1,1))
    dsimp only
    let K_E : Fin 4 → ℝ := ![2, 2, 1, 1]
    let e₀ : Fin 3 → ℝ := ![1, 0, 0]
    let e₁ : Fin 3 → ℝ := ![0, 1, 0]
    have hc_eq := (h2a_unif 3 2 1 1 (by norm_num)).1
    have hc_bare : diamondAcousticPhaseSpeed 2 1 1 = 1 :=
      diamond_bipartite_bloch_dispersion_relaxed_metric_limit_and_minkowski_instantiation.2.2.2.1
    have hc_ind : diamondAcousticPhaseSpeed (3 * 2) (3 * 1) 1 = 1 := by rw [hc_eq, hc_bare]
    have hM29B_KE :=
      diamond_bipartite_bloch_dispersion_relaxed_metric_limit_and_minkowski_instantiation.2.2.2.2.2.2
    have hfun0 :
        (fun t : ℝ => diamondWeightedAcousticOmegaSq (3 * 2) (fun a => 3 * K_E a) 1 (fun μ => t * e₀ μ) / t ^ 2) =
          (fun t : ℝ => diamondWeightedAcousticOmegaSq 2 K_E 1 (fun μ => t * e₀ μ) / t ^ 2) := by
      ext t
      rw [(diamondWeightedBloch_scale_inv (by norm_num : (0 : ℝ) < 3) K_E 1 (fun μ => t * e₀ μ)).2.1]
    have hfun1 :
        (fun t : ℝ => diamondWeightedAcousticOmegaSq (3 * 2) (fun a => 3 * K_E a) 1 (fun μ => t * e₁ μ) / t ^ 2) =
          (fun t : ℝ => diamondWeightedAcousticOmegaSq 2 K_E 1 (fun μ => t * e₁ μ) / t ^ 2) := by
      ext t
      rw [(diamondWeightedBloch_scale_inv (by norm_num : (0 : ℝ) < 3) K_E 1 (fun μ => t * e₁ μ)).2.1]
    have hlim0 :
        Tendsto (fun t : ℝ => diamondWeightedAcousticOmegaSq (3 * 2) (fun a => 3 * K_E a) 1 (fun μ => t * e₀ μ) / t ^ 2)
          (𝓝[≠] (0 : ℝ)) (𝓝 (4 / 3 : ℝ)) := by
      rw [hfun0]; exact hM29B_KE.2.2.2.1
    have hlim1 :
        Tendsto (fun t : ℝ => diamondWeightedAcousticOmegaSq (3 * 2) (fun a => 3 * K_E a) 1 (fun μ => t * e₁ μ) / t ^ 2)
          (𝓝[≠] (0 : ℝ)) (𝓝 (3 / 2 : ℝ)) := by
      rw [hfun1]; exact hM29B_KE.2.2.2.2
    exact ⟨hc_ind, hc_eq, hlim0, hlim1, by norm_num⟩
  · -- (2c-ii) Concrete n = 2 bipartite checkerboard witness
    dsimp only
    let K₂ : Fin 2 → Fin 2 → ℝ := ![![0, 1], ![1, 0]]
    let sub₂ : Fin 2 → Bool := ![false, true]
    let σ₀ : Fin 2 → ℝ := fun _ => 0
    let σ_cb : Fin 2 → ℝ := checkerboardShift sub₂ (Real.log 2) σ₀
    have hσ0 : σ_cb 0 = -Real.log 2 := by
      simp [σ_cb, checkerboardShift, sub₂, σ₀]
    have hσ1 : σ_cb 1 = Real.log 2 := by
      simp [σ_cb, checkerboardShift, sub₂, σ₀]
    have hbond : K₂ 0 1 * Real.exp (σ_cb 0 + σ_cb 1) = 1 := by
      rw [hσ0, hσ1]
      simp [K₂]
    have hI0 : (1 : ℝ) * Real.exp (2 * σ_cb 0) = 1 / 4 := by
      rw [one_mul, hσ0, show 2 * -Real.log 2 = -(Real.log 2 + Real.log 2) by ring,
        Real.exp_neg, Real.exp_add, Real.exp_log (by norm_num : (0 : ℝ) < 2)]
      norm_num
    have hI1 : (1 : ℝ) * Real.exp (2 * σ_cb 1) = 4 := by
      rw [one_mul, hσ1, show 2 * Real.log 2 = Real.log 2 + Real.log 2 by ring,
        Real.exp_add, Real.exp_log (by norm_num : (0 : ℝ) < 2)]
      norm_num
    have hcosh2 : Real.cosh (2 * Real.log 2) - 1 = 9 / 8 := by
      have h := exp_diff_sq_div_mul (2 * Real.log 2) 0
      simp only [Real.exp_zero, mul_one, sub_zero] at h
      have hexp2 : Real.exp (2 * Real.log 2) = 4 := by
        rw [show 2 * Real.log 2 = Real.log 2 + Real.log 2 by ring,
          Real.exp_add, Real.exp_log (by norm_num : (0 : ℝ) < 2)]
        norm_num
      rw [hexp2] at h
      linarith
    have hEcb : sakharovInducedCoshAction 1 K₂ σ_cb = 9 / 8 := by
      unfold sakharovInducedCoshAction
      simp only [Fin.sum_univ_two, K₂, Matrix.cons_val_zero, Matrix.cons_val_one,
        zero_mul, one_mul, zero_add, add_zero, hσ0, hσ1]
      rw [show -Real.log 2 - Real.log 2 = -(2 * Real.log 2) by ring,
        show Real.log 2 - -Real.log 2 = 2 * Real.log 2 by ring, Real.cosh_neg, hcosh2]
      norm_num
    exact ⟨hbond, hI0, by rw [hI0]; norm_num, hI1, by rw [hI1]; norm_num, hEcb, by rw [hEcb]; norm_num⟩

end DiamondSpeedAndCheckerboardGauge

/-! ## Registered Rung-2 NodeMeta Entries -/

section RegisteredNodes

def node_sakharov_conformal_amplitude_graph_identity_and_cosh_action : NodeMeta :=
  { decl := ``sakharov_conformal_amplitude_graph_identity_and_cosh_action,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: finite symmetric weighted graph (n, K : Fin n → Fin n → ℝ) with strictly positive conformal amplitude a_i = exp(σ_i), canonical phase substitution ψ_i = a_i θ_i, discrete conformal potential V_conf(K, a)_i = (∑_j K_{ij} (a_j - a_i)) / a_i, and posited single-prefactor induced spatial cosh functional E_ind(S₀, K, σ) = (1/2) S₀ ∑_{i,j} K_{ij} (cosh(σ_i - σ_j) - 1) representing the first-order Tr(G·V) trace truncation with uniform scalar parameter S₀",
      "SCOPE: 1-loop functional-integral trace, full nonlinear determinant beyond first-order Tr(G·V), and Watson-integral evaluation of S₀ are NOT formalized in Lean (S₀ is a posited real scalar); (1c) is a pointwise HasDerivAt identity at t (no ∫ dt boundary-term vanishing or path-integral measure Jacobian formalized); m_grav^2 ≡ 0 is informal shorthand for global shift invariance E_ind(σ + c) = E_ind(σ); σ is a 1-DoF scalar conformal mode (no 4D spin-2 GR, Weyl light-bending, or canonical quantum CLFT formalized)"
    ],
    title := "CONFORMAL-AMPLITUDE GRAPH IDENTITY, DISCRETE IBP, POSITED INDUCED COSH ACTION (SHIFT-INVARIANT), & POINTWISE TEMPORAL IDENTITY (LT-38): proves all-orders spatial conformal substitution (1/2) ∑ K_{ij} a_i a_j (θ_i - θ_j)^2 = (1/2) ∑ K_{ij} (ψ_i - ψ_j)^2 + ∑ V_conf(K, a)_i ψ_i^2 on any finite symmetric weighted graph; proves discrete IBP ∑ V_conf = (1/2) ∑ K_{ij} (a_i - a_j)^2/(a_i a_j), exp-to-cosh identity (e^x - e^y)^2/(e^x e^y) = 2(cosh(x - y) - 1), and trace bridge E_ind = (1/2) S₀ ∑ V_conf(K, exp ∘ σ) for symmetric K; proves nonnegativity, quadratic lower envelope (1/4) S₀ ∑ K_{ij}(σ_i - σ_j)^2 ≤ E_ind (sharp to second order at σ = 0), exact zero-action characterization (for 0 < S₀ and K ≥ 0: E_ind = 0 ↔ ∀ i j, 0 < K_{ij} → σ_i = σ_j), all-orders global shift invariance E_ind(σ + c) = E_ind(σ), exact 1st & 2nd HasDerivAt at ε = 0 (deriv (deriv f) 0 = (1/2) S₀ ∑ K_{ij}(σ_i - σ_j)^2), pointwise HasDerivAt temporal conformal substitution identity & exponential companion lemma (σ̇^2 ≥ 0), and concrete n = 2 witness at σ = (0, ln 2), S₀ = 4",
    paper := "Foundation/Rung2_Matter_3D/SakharovInducedConformalGravity.lean (Module 32, Part 1 — LT-38)" }

def node_diamond_sakharov_induced_speed_identity_and_bipartite_checkerboard_gauge : NodeMeta :=
  { decl := ``diamond_sakharov_induced_speed_identity_and_bipartite_checkerboard_gauge,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: posited common positive scalar prefactor S₀ > 0 scaling both site inertia I₀ ↦ S₀ I₀ and tetrahedral bond weights K ↦ S₀ K in Module 29B's posited 2-sublattice 3D diamond Bloch dynamical matrix (built on Foundation.Rung2.δ), plus bipartite checkerboard shift σ_cb(i) = σ(i) ± c on any finite bipartite graph (K_{ij} ≠ 0 → sub i ≠ sub j)",
      "SCOPE: Theorem 2a does NOT reference sakharovInducedCoshAction and does NOT derive shared-S₀ inertia from a 1-loop integral — common scaling (I₀, K) ↦ (S₀ I₀, S₀ K) is posited, from which algebraic/full-BZ Bloch invariance holds unconditionally for 0 < S₀ (including I₀ = 0 via Lean's x/0 = 0 and arbitrary v by congruence from c_ind = c_bare; continuum G_◇^relax(K) squeeze-limit preservation holds under 0 < S₀, 0 < I₀, K ≥ 0, 0 < S(K)); Minkowski metric/boost equalities are immediate corollaries of c_ind = c_bare; declaration name substring checkerboard_gauge is legacy descriptive phrasing (2b proves the mode is static-bond degenerate yet lifted by site inertia and by E_ind at flat vacuum σ ≡ 0); does NOT formalize pure spatial bond perturbations δK_e at fixed I₀, 4D GR spin-2 dynamics, or canonical quantum CLFT; inherits Module 29B's conservative γ = 0 harmonic phase-velocity-only Bloch scope"
    ],
    title := "COMMON-SCALE INVARIANCE OF 3D DIAMOND BLOCH DISPERSION & BIPARTITE CHECKERBOARD STATIC-DEGENERACY LIFTING (LT-38): proves unconditionally for any posited common positive scaling 0 < S₀ of (I₀, K) ↦ (S₀ I₀, S₀ K) that Module 29B's 3D diamond acoustic phase speed c_◇ = a_lat √(2 K₀/I₀) and full-BZ uniform and non-uniform 2×2 Bloch matrices & acoustic/optical eigenbranches are identically invariant (with immediate corollaries for Module 28's minkowskiMetric and lorentzBoost), and preserves Module 29B's per-ray continuum G_◇^relax(K) squeeze limit under 0 < S₀, 0 < I₀, K ≥ 0, 0 < S(K); proves the bipartite checkerboard static-degeneracy theorem separating static bond-coupling invariance (K_{ij} e^{σ_i + σ_j} invariant under σ_A + c, σ_B - c for arbitrary σ) from dynamical site-inertia lifting (I₀ e^{2 σ_i} strictly shifted for I₀ ≠ 0, c ≠ 0) and strict positivity of E_ind at flat vacuum σ ≡ 0 with an active bipartite edge (0 < S₀, c ≠ 0, K ≥ 0); witnesses 3D diamond S₀ = 3 scaling (c_ind = c_bare = 1, K_E = (2,2,1,1) limits 4/3 ≠ 3/2) and n = 2 bipartite checkerboard lifting (I₀ = 1, S₀ = 1, c = log 2, σ₀ ≡ 0: inertias 1/4 ≠ 1 and 4 ≠ 1, E_ind = 9/8 > 0)",
    paper := "Foundation/Rung2_Matter_3D/SakharovInducedConformalGravity.lean (Module 32, Part 2 — LT-38)" }

end RegisteredNodes

end

end Foundation.Rung2.SakharovInducedConformalGravity
