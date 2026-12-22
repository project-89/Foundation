/-
Rung 0 (substrate) — FINITE-STEP WHOLE-NETWORK ALTERNATING FREE-CAPITAL ASCENT ON ARBITRARY
FINITE GRAPHS FOR BOTH SMOOTH BESSEL `R₀` AND BISTABLE `R_gww` (`CLRProfile`).

Closes the discrete-time bridge between Foundation's continuous-time whole-network ascent
(`JointCoherenceAscent.lean`, `DrivenCoherenceAscent.lean`) and finite-step 2-oscillator
reciprocal locking (`LivingLatticeArbitrationAndReciprocalFeedback.lean`), directly supporting
closed-loop open-law discrete kernels (`research/u8-closed-loop-physics`):

3 registered Rung-0 headline theorems (all `.rooted`, `spine_law_strict`, zero `sorry`, standard
Lean axioms `[propext, Classical.choice, Quot.sound]` only):

1. **`finite_step_state_half_step_spine_free_capital_ascent`** (Half-Step 1, holding bonds `k`
   fixed on any loopless finite `BondGraph n m`):
   - Proves the exact single-site alignment-difference identity on `networkFreeCap` (directly rooted
     in `Spine.energy`, `bondCoupling`, and `unitState`):
     `F_P(φ[i ↦ θ'], k) - F_P(φ, k) = ⟨u(θ') - u(φ_i), h_i⟩`, where `h_i = sitePull g k φ i` is
     the bond-weighted neighbor pull vector.
   - Exports weak and strict free-capital ascent for optimal single-site alignment
     (`singleSiteAlignStep`, strictly increasing whenever site `i` is misaligned with its nonzero
     pull) and weak free-capital ascent for arbitrary finite sequential (Gauss–Seidel) sweeps
     (`sweepAlignStep g k sites φ`; strict sweep ascent follows by composition).
   - Via the supporting exact quadratic diagonal-dominance identity (`sync_spine_energy_quad_identity`),
     exports non-decreasing whole-network parallel (synchronous) ascent (`syncAlignStep g k d φ`)
     under site self-inertia `d_i ≥ siteDeg g k i`, strict increase whenever any site is misaligned
     with its inertia-stabilized pull, and guaranteed nonzero pull `d_i u_i + h_i ≠ 0` whenever
     `siteDeg g k i < d_i`.

2. **`finite_step_whole_network_alternating_free_capital_ascent`** (Half-Step 2 + full 2-half-step
   whole-network alternating ascent across ANY loopless finite `BondGraph n m`, instantiated for
   BOTH smooth `r0Profile` / `Spine.clr` AND bistable `gwwProfile` / `R_gww`):
   - Constructs the zero-anchored profile cost `profileCost0 P r k = ∫₀^k profileCostSlopeExt P r s ds`
     (continuous integrand on `[0, ∞)` proved for `r0Profile` and `gwwProfile`; an arbitrary
     `CLRProfile` requires that continuity hypothesis separately, as used in
     `single_bond_open_law_ascent`), agreeing identically with `profileCost P r` up to the constant
     `profileCost0 P r 1` on `k > 0` while remaining finite down to `k = 0` (`profileCost0 P r 0 = 0`).
   - Generalizes `CrystallizedL2WitnessLattice.clrStepGww_nonneg_and_mono` to signed alignments
     `c_e = cos(Δφ_e) ∈ [-1, 1]` under the discrete stability bound
     `0 ≤ w_e, 0 ≤ η, 0 < r, 2 * w_e * η ≤ r`:
     - Under supporting alignment (`c_e > 0`), `k_e > 0 → 0 < k'_e`, the discrete update map is
       order-preserving as a function of initial bond strength `k_e` (individual bonds may still
       increase or decrease toward equilibrium) and can never cross any positive equilibrium `k*`
       (no overshoot, even for non-concave bistable `R_gww` with multiple equilibria!), strictly
       increasing bond free capital whenever `k'_e ≠ k_e`;
     - Under opposing or orthogonal alignment (`c_e ≤ 0`), `0 ≤ k'_e ≤ k_e` (weakening cleanly,
       even if clamped to `0`), strictly increasing bond free capital whenever `k'_e < k_e`.
   - Composes Half-Step 1 and Half-Step 2 to prove `F(φ, k) ≤ F(φ', k) ≤ F(φ', k')` and arbitrary
     `T`-step monotonicity (`∀ T : ℕ`) for BOTH sequential Gauss–Seidel sweeps AND inertia-stabilized
     synchronous parallel steps, instantiated explicitly on BOTH `r0Profile` and `gwwProfile`.

3. **`naive_projection_unstabilized_sync_and_overshoot_ascent_failure_witnesses`** (Explicit
   counterexamples showing that dropping these safeguards can invalidate universal monotone ascent,
   without claiming sharpness of each sufficient bound):
   - **Naive equal-additive (unweighted) projection drops `F`:** on a 4-node star graph
     (`k = ![5, 1, 1]`, `φ = ![0, 0, π, π/2]`), updating site `0` along the unweighted neighbor sum
     `u₁ + u₂ + u₃ = (0, 1)` strictly drops `networkFreeCap` by `-3`, whereas the exact weighted
     pull `singleSiteAlignStep` strictly increases `networkFreeCap` by `√17 - 4 > 0` (both `R₀` and
     `R_gww`).
   - **Unstabilized synchronous (`d = 0`) whole-network update drops `F`:** on a 3-node path graph
     (`k = ![1, 1]`, `φ = ![0, π/2, -2π/3]`), simultaneous update without self-inertia (`d = 0`)
     strictly drops `networkFreeCap` by `-√3/2 < 0`, whereas inertia-stabilized synchronous update
     (`d = siteDeg g k`) is guaranteed non-decreasing (both `R₀` and `R_gww`).
   - **Exceeding the discrete bond step-size ceiling (`2 η > r`) drops `F`:** on a single aligned
     bond (`r = 10, k₀ = 1/10, Δφ = 0, w = 1, η = 1000`), a single `openLawBondStep` overshoots
     above `20` and strictly drops `networkFreeCap` by more than `5` (`F(k') - F(k₀) < -5 < 0`) for
     BOTH `r0Profile` and `gwwProfile`, contrasting with guaranteed ascent whenever `2 η ≤ 10`.

HARD BOUNDARY (honest; do not round up):
- Strictly finite-dimensional deterministic unit-amplitude (`U(1)`) discrete-step theorems on
  loopless finite `BondGraph n m` with identical natural frequencies (or co-rotating frame);
  heterogeneous detuning `Δω ≠ 0`, Langevin noise, floating-point rounding, and empirical runtime
  perplexity / organism benchmarks remain outside scope.
- `networkFreeCap` is the structure-level Spine free coherence capital `-Spine.energy - ∑ U_P,0`
  (not the composite `C = I_φ · ρ` with global PAS); convergence of iterates to a specific global
  maximizer is not claimed beyond monotone non-decreasing capital along every finite trajectory.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.SpineCoherenceAscent
import Foundation.Rung0_Substrate.JointCoherenceAscent
import Foundation.Rung0_Substrate.SettledLattice
import Foundation.Rung0_Substrate.CrystallizedL2WitnessLattice
import Foundation.Rung0_Substrate.ContinuousThoughtAndOscillatorRoutingLaws

namespace Foundation.Rung0.FiniteStepAlternatingCoherenceAscent

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.Spine
open Foundation.Rung0.SpineCoherenceAscent
open Foundation.Rung0.JointCoherenceAscent
open Foundation.Rung0.CrystallizedL2WitnessLattice
open Foundation.Rung0.ContinuousThoughtAndOscillatorRoutingLaws
open Foundation.Bessel
open scoped BigOperators

noncomputable section

/-! ## Section 0 — Core Definitions: Zero-Anchored Profile Cost, Network Capital & Half-Steps -/

section CoreDefinitions

/-- Continuous extension of `profileCostSlope P r s = 2 * s / (r * P.R s)` to `s = 0` with limit
value `4 / r` (matching both smooth Bessel `R₀(s) ~ s/2` and bistable rational `R_gww(s) ~ s/2`
at `s → 0⁺`). -/
def profileCostSlopeExt (P : CLRProfile) (r s : ℝ) : ℝ :=
  if s = 0 then 4 / r else profileCostSlope P r s

/-- Zero-anchored profile structure cost `U_{P,0}(r, k) = ∫₀^k profileCostSlopeExt P r s ds`,
satisfying `U_{P,0}(r, 0) = 0` and agreeing with `profileCost P r` up to an additive constant on
`(0, ∞)`. -/
def profileCost0 (P : CLRProfile) (r k : ℝ) : ℝ :=
  ∫ s in (0 : ℝ)..k, profileCostSlopeExt P r s

/-- Whole-network Spine free coherence capital
`F_P(φ, k) = -Spine.energy (bondCoupling g k⁺) (unitState φ) - ∑_e U_{P,0}(r, k_e)`
on any finite `BondGraph n m`, rooted directly in `Spine.energy` and well-defined down to `k_e = 0`. -/
def networkFreeCap (P : CLRProfile) {n m : ℕ} (g : BondGraph n m) (r : ℝ)
    (φ : Fin n → ℝ) (k : Fin m → ℝ) : ℝ :=
  -(Spine.energy (bondCoupling g (fun e => (k e).toNNReal)) (unitState φ)) -
    ∑ e : Fin m, profileCost0 P r (k e)

/-- Unit-circle oscillator direction `u(θ) = (cos θ, sin θ)` in `ℝ²`. -/
def oscVec (θ : ℝ) : Fin 2 → ℝ :=
  ![Real.cos θ, Real.sin θ]

/-- Bond-weighted local neighbor pull `h_i = ∑_{e : src e = i} k_e u(φ_{dst e}) +
∑_{e : dst e = i} k_e u(φ_{src e})` acting on oscillator `i` in `BondGraph n m`. -/
def sitePull {n m : ℕ} (g : BondGraph n m) (k : Fin m → ℝ) (φ : Fin n → ℝ) (i : Fin n) :
    Fin 2 → ℝ :=
  ∑ e : Fin m,
    ((if g.src e = i then k e else 0) • oscVec (φ (g.dst e)) +
     (if g.dst e = i then k e else 0) • oscVec (φ (g.src e)))

/-- Weighted incident bond degree of site `i` in `BondGraph n m`. -/
def siteDeg {n m : ℕ} (g : BondGraph n m) (k : Fin m → ℝ) (i : Fin n) : ℝ :=
  ∑ e : Fin m, ((if g.src e = i then k e else 0) + (if g.dst e = i then k e else 0))

/-- Phase angle maximizing alignment `⟨u(θ), v⟩` along a 2D pull vector `v` (retaining `fallback`
when `v = 0`). -/
def alignPhaseToVec (v : Fin 2 → ℝ) (fallback : ℝ) : ℝ :=
  if v = 0 then fallback else Complex.arg ⟨v 0, v 1⟩

/-- Half-Step 1A (single-site coordinate ascent): updates site `i` to align along its exact
bond-weighted local pull `sitePull g k φ i` while holding all other sites and bonds fixed. -/
def singleSiteAlignStep {n m : ℕ} (g : BondGraph n m) (k : Fin m → ℝ) (φ : Fin n → ℝ)
    (i : Fin n) : Fin n → ℝ :=
  Function.update φ i (alignPhaseToVec (sitePull g k φ i) (φ i))

/-- Half-Step 1A (sequential / Gauss–Seidel sweep): applies `singleSiteAlignStep` sequentially
across any finite schedule of sites `sites : List (Fin n)`. -/
def sweepAlignStep {n m : ℕ} (g : BondGraph n m) (k : Fin m → ℝ) :
    List (Fin n) → (Fin n → ℝ) → (Fin n → ℝ)
  | [], φ => φ
  | i :: rest, φ => sweepAlignStep g k rest (singleSiteAlignStep g k φ i)

/-- Half-Step 1B (inertia-stabilized synchronous / parallel whole-network update): simultaneously
aligns every site `i` along its inertia-stabilized local pull `d i • u(φ i) + sitePull g k φ i`. -/
def syncAlignStep {n m : ℕ} (g : BondGraph n m) (k : Fin m → ℝ) (d : Fin n → ℝ)
    (φ : Fin n → ℝ) : Fin n → ℝ :=
  fun i => alignPhaseToVec (d i • oscVec (φ i) + sitePull g k φ i) (φ i)

/-- Half-Step 2 (open-law discrete bond update holding states `φ` fixed):
`k'_e = max(0, k_e + w_e · η · (P.R(k_e) · cos(Δφ_e) - 2 · k_e / r))`, directly rooted in
`profileClr` (`Spine.clr` for `r0Profile` and `R_gww` for `gwwProfile`). -/
def openLawBondStep (P : CLRProfile) {n m : ℕ} (η r : ℝ) (w : Fin m → ℝ)
    (g : BondGraph n m) (φ : Fin n → ℝ) (k : Fin m → ℝ) : Fin m → ℝ :=
  fun e => max 0 (k e + profileClr P (w e * η) r⁻¹ (bondDiff g φ e) (k e))

/-- Full 2-half-step alternating network update (Gauss–Seidel state sweep followed by open-law
living bond update). -/
def alternatingSweepStep (P : CLRProfile) {n m : ℕ} (η r : ℝ) (w : Fin m → ℝ)
    (g : BondGraph n m) (sites : List (Fin n)) (st : (Fin n → ℝ) × (Fin m → ℝ)) :
    (Fin n → ℝ) × (Fin m → ℝ) :=
  let φ' := sweepAlignStep g st.2 sites st.1
  (φ', openLawBondStep P η r w g φ' st.2)

/-- Iterated `T`-step whole-network alternating Gauss–Seidel trajectory. -/
def alternatingSweepTraj (P : CLRProfile) {n m : ℕ} (η r : ℝ) (w : Fin m → ℝ)
    (g : BondGraph n m) (sites : List (Fin n)) :
    ℕ → (Fin n → ℝ) × (Fin m → ℝ) → (Fin n → ℝ) × (Fin m → ℝ)
  | 0, st => st
  | T + 1, st =>
      alternatingSweepStep P η r w g sites (alternatingSweepTraj P η r w g sites T st)

/-- Full 2-half-step alternating network update (inertia-stabilized parallel state update using
live degrees `d_i = siteDeg g k i + δ_i` with `δ_i ≥ 0`, followed by open-law living bond update). -/
def alternatingSyncStep (P : CLRProfile) {n m : ℕ} (η r : ℝ) (w : Fin m → ℝ) (δ : Fin n → ℝ)
    (g : BondGraph n m) (st : (Fin n → ℝ) × (Fin m → ℝ)) :
    (Fin n → ℝ) × (Fin m → ℝ) :=
  let d : Fin n → ℝ := fun i => siteDeg g st.2 i + δ i
  let φ' := syncAlignStep g st.2 d st.1
  (φ', openLawBondStep P η r w g φ' st.2)

/-- Iterated `T`-step whole-network inertia-stabilized synchronous alternating trajectory. -/
def alternatingSyncTraj (P : CLRProfile) {n m : ℕ} (η r : ℝ) (w : Fin m → ℝ) (δ : Fin n → ℝ)
    (g : BondGraph n m) :
    ℕ → (Fin n → ℝ) × (Fin m → ℝ) → (Fin n → ℝ) × (Fin m → ℝ)
  | 0, st => st
  | T + 1, st =>
      alternatingSyncStep P η r w δ g (alternatingSyncTraj P η r w δ g T st)

end CoreDefinitions

/-! ## Section 1 — Private Algebraic, Analytical & Integral Helpers -/

section PrivateHelpers

private lemma oscVec_dot (a b : ℝ) :
    dotProduct (oscVec a) (oscVec b) = Real.cos (a - b) := by
  unfold oscVec dotProduct
  rw [Fin.sum_univ_two, Real.cos_sub]
  simp only [Matrix.cons_val_zero, Matrix.cons_val_one]

private lemma oscVec_normSq (θ : ℝ) :
    vecNormSq (oscVec θ) = 1 := by
  unfold vecNormSq
  rw [oscVec_dot, sub_self, Real.cos_zero]

private lemma vecNormSq_sub_eq {D : ℕ} (u v : Fin D → ℝ) :
    vecNormSq (u - v) = vecNormSq u - 2 * dotProduct u v + vecNormSq v := by
  unfold vecNormSq dotProduct
  simp only [Pi.sub_apply]
  have h : ∀ i : Fin D, (u i - v i) * (u i - v i) = u i * u i - 2 * (u i * v i) + v i * v i :=
    fun i => by ring
  simp_rw [h, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]

private lemma vecNormSq_add_eq {D : ℕ} (u v : Fin D → ℝ) :
    vecNormSq (u + v) = vecNormSq u + 2 * dotProduct u v + vecNormSq v := by
  unfold vecNormSq dotProduct
  simp only [Pi.add_apply]
  have h : ∀ i : Fin D, (u i + v i) * (u i + v i) = u i * u i + 2 * (u i * v i) + v i * v i :=
    fun i => by ring
  simp_rw [h, Finset.sum_add_distrib, ← Finset.mul_sum]

private lemma dotProduct_oscVec_le_norm (θ : ℝ) (v : Fin 2 → ℝ) :
    dotProduct (oscVec θ) v ≤ Real.sqrt (vecNormSq v) := by
  have hcs : (dotProduct (oscVec θ) v) ^ 2 ≤ vecNormSq (oscVec θ) * vecNormSq v := by
    unfold vecNormSq dotProduct
    simpa [pow_two] using Finset.sum_mul_sq_le_sq_mul_sq (Finset.univ : Finset (Fin 2)) (oscVec θ) v
  rw [oscVec_normSq, one_mul] at hcs
  have h1 : Real.sqrt ((dotProduct (oscVec θ) v) ^ 2) ≤ Real.sqrt (vecNormSq v) :=
    Real.sqrt_le_sqrt hcs
  rw [Real.sqrt_sq_eq_abs] at h1
  exact le_trans (le_abs_self _) h1

private lemma dotProduct_alignPhaseToVec_eq_norm (v : Fin 2 → ℝ) (fallback : ℝ) :
    dotProduct (oscVec (alignPhaseToVec v fallback)) v = Real.sqrt (vecNormSq v) := by
  unfold alignPhaseToVec
  by_cases hv : v = 0
  · subst hv
    simp [vecNormSq, dotProduct]
  · simp only [hv, ↓reduceIte]
    set z : ℂ := ⟨v 0, v 1⟩
    have hz_ne : z ≠ 0 := by
      intro hz
      apply hv
      funext i
      fin_cases i
      · exact congrArg Complex.re hz
      · exact congrArg Complex.im hz
    have hnorm_sq : ‖z‖ ^ 2 = v 0 ^ 2 + v 1 ^ 2 := by
      rw [Complex.sq_norm, Complex.normSq_apply]
      dsimp [z]; ring
    have hvec_eq : vecNormSq v = ‖z‖ ^ 2 := by
      unfold vecNormSq dotProduct
      rw [Fin.sum_univ_two, hnorm_sq]; ring
    have hnorm_pos : 0 < ‖z‖ := norm_pos_iff.mpr hz_ne
    have hcos : Real.cos (Complex.arg z) = v 0 / ‖z‖ := Complex.cos_arg hz_ne
    have hsin : Real.sin (Complex.arg z) = v 1 / ‖z‖ := Complex.sin_arg z
    unfold oscVec dotProduct
    rw [Fin.sum_univ_two, hvec_eq, Real.sqrt_sq hnorm_pos.le]
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, hcos, hsin]
    have hsum : v 0 / ‖z‖ * v 0 + v 1 / ‖z‖ * v 1 = (v 0 ^ 2 + v 1 ^ 2) / ‖z‖ := by ring
    rw [hsum, ← hnorm_sq]
    field_simp [hnorm_pos.ne']

private lemma dotProduct_alignPhaseToVec_ge (θ : ℝ) (v : Fin 2 → ℝ) :
    dotProduct (oscVec θ) v ≤ dotProduct (oscVec (alignPhaseToVec v θ)) v := by
  rw [dotProduct_alignPhaseToVec_eq_norm]
  exact dotProduct_oscVec_le_norm θ v

private lemma networkFreeCap_eq (P : CLRProfile) {n m : ℕ} (g : BondGraph n m) (r : ℝ)
    (φ : Fin n → ℝ) (k : Fin m → ℝ) (hk : ∀ e, 0 ≤ k e) :
    networkFreeCap P g r φ k =
      ∑ e : Fin m, (k e * Real.cos (bondDiff g φ e) - profileCost0 P r (k e)) := by
  unfold networkFreeCap
  rw [energy_unit_eq_bondEnergy]
  unfold JointCoherenceAscent.energy
  rw [neg_neg, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun e _ => ?_
  dsimp only
  rw [Real.coe_toNNReal (k e) (hk e)]

private lemma single_site_spine_energy_diff {n m : ℕ} (g : BondGraph n m)
    (hloop : ∀ e : Fin m, g.src e ≠ g.dst e)
    (k : Fin m → ℝ) (hk : ∀ e, 0 ≤ k e) (φ : Fin n → ℝ) (i : Fin n) (θ' : ℝ) :
    (-(Spine.energy (bondCoupling g (fun e => (k e).toNNReal)) (unitState (Function.update φ i θ')))) -
    (-(Spine.energy (bondCoupling g (fun e => (k e).toNNReal)) (unitState φ))) =
      dotProduct (oscVec θ' - oscVec (φ i)) (sitePull g k φ i) := by
  rw [energy_unit_eq_bondEnergy, energy_unit_eq_bondEnergy]
  unfold JointCoherenceAscent.energy sitePull
  simp only [neg_neg, Real.coe_toNNReal _ (hk _)]
  rw [← Finset.sum_sub_distrib, dotProduct_sum]
  refine Finset.sum_congr rfl fun e _ => ?_
  rw [dotProduct_add, dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul]
  unfold bondDiff
  by_cases hsrc : g.src e = i
  · have hdst : g.dst e ≠ i := fun h => hloop e (hsrc.trans h.symm)
    simp only [hsrc, hdst, ↓reduceIte, Function.update_self, Function.update_of_ne hdst, zero_mul, add_zero]
    rw [sub_dotProduct, oscVec_dot, oscVec_dot]
    ring
  · by_cases hdst : g.dst e = i
    · simp only [hsrc, hdst, ↓reduceIte, Function.update_self, Function.update_of_ne hsrc, zero_mul, zero_add]
      rw [sub_dotProduct, oscVec_dot, oscVec_dot]
      rw [show φ (g.src e) - θ' = -(θ' - φ (g.src e)) by ring, Real.cos_neg,
        show φ (g.src e) - φ i = -(φ i - φ (g.src e)) by ring, Real.cos_neg]
      ring
    · simp [hsrc, hdst, Function.update_of_ne]

private lemma sync_spine_energy_quad_identity {n m : ℕ} (g : BondGraph n m)
    (hloop : ∀ e : Fin m, g.src e ≠ g.dst e)
    (k : Fin m → ℝ) (hk : ∀ e, 0 ≤ k e) (d : Fin n → ℝ) (φ φ' : Fin n → ℝ) :
    (-(Spine.energy (bondCoupling g (fun e => (k e).toNNReal)) (unitState φ'))) -
    (-(Spine.energy (bondCoupling g (fun e => (k e).toNNReal)) (unitState φ))) =
      (∑ i : Fin n, dotProduct (oscVec (φ' i) - oscVec (φ i))
        (d i • oscVec (φ i) + sitePull g k φ i)) +
      (1 / 2 : ℝ) * (∑ i : Fin n, (d i - siteDeg g k i) * vecNormSq (oscVec (φ' i) - oscVec (φ i))) +
      (1 / 2 : ℝ) * (∑ e : Fin m, k e *
        vecNormSq ((oscVec (φ' (g.src e)) - oscVec (φ (g.src e))) +
          (oscVec (φ' (g.dst e)) - oscVec (φ (g.dst e))))) := by
  let u : Fin n → Fin 2 → ℝ := fun i => oscVec (φ i)
  let u' : Fin n → Fin 2 → ℝ := fun i => oscVec (φ' i)
  let δ : Fin n → Fin 2 → ℝ := fun i => u' i - u i
  have hδu : ∀ i : Fin n, dotProduct (δ i) (u i) = -(1 / 2 : ℝ) * vecNormSq (δ i) := by
    intro i
    have h := vecNormSq_sub_eq (u' i) (u i)
    have h1 : vecNormSq (u' i) = 1 := oscVec_normSq (φ' i)
    have h2 : vecNormSq (u i) = 1 := oscVec_normSq (φ i)
    have h3 : dotProduct (δ i) (u i) = dotProduct (u' i) (u i) - vecNormSq (u i) := by
      unfold δ vecNormSq; rw [sub_dotProduct]
    linarith
  have hsum_d :
      (∑ i : Fin n, dotProduct (δ i) (d i • u i)) +
        (1 / 2 : ℝ) * (∑ i : Fin n, d i * vecNormSq (δ i)) = 0 := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_eq_zero fun i _ => ?_
    rw [dotProduct_smul, smul_eq_mul, hδu i]
    ring
  have hsum_pull :
      ∑ i : Fin n, dotProduct (δ i) (sitePull g k φ i) =
        ∑ e : Fin m, k e * (dotProduct (δ (g.src e)) (u (g.dst e)) +
          dotProduct (δ (g.dst e)) (u (g.src e))) := by
    have hrew : ∀ i : Fin n, dotProduct (δ i) (sitePull g k φ i) =
        ∑ e : Fin m,
          ((if g.src e = i then k e * dotProduct (δ i) (u (g.dst e)) else 0) +
           (if g.dst e = i then k e * dotProduct (δ i) (u (g.src e)) else 0)) := by
      intro i
      unfold sitePull
      rw [dotProduct_sum]
      refine Finset.sum_congr rfl fun e _ => ?_
      rw [dotProduct_add, dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul]
      split_ifs <;> ring
    simp_rw [hrew]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun e _ => ?_
    rw [Finset.sum_add_distrib]
    have h1 : ∑ i : Fin n, (if g.src e = i then k e * dotProduct (δ i) (u (g.dst e)) else 0) =
        k e * dotProduct (δ (g.src e)) (u (g.dst e)) := by
      simp
    have h2 : ∑ i : Fin n, (if g.dst e = i then k e * dotProduct (δ i) (u (g.src e)) else 0) =
        k e * dotProduct (δ (g.dst e)) (u (g.src e)) := by
      simp
    rw [h1, h2]; ring
  have hsum_deg :
      ∑ i : Fin n, siteDeg g k i * vecNormSq (δ i) =
        ∑ e : Fin m, k e * (vecNormSq (δ (g.src e)) + vecNormSq (δ (g.dst e))) := by
    have hrew : ∀ i : Fin n, siteDeg g k i * vecNormSq (δ i) =
        ∑ e : Fin m,
          ((if g.src e = i then k e * vecNormSq (δ i) else 0) +
           (if g.dst e = i then k e * vecNormSq (δ i) else 0)) := by
      intro i
      unfold siteDeg
      rw [Finset.sum_mul]
      refine Finset.sum_congr rfl fun e _ => ?_
      split_ifs <;> ring
    simp_rw [hrew]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun e _ => ?_
    rw [Finset.sum_add_distrib]
    have h1 : ∑ i : Fin n, (if g.src e = i then k e * vecNormSq (δ i) else 0) =
        k e * vecNormSq (δ (g.src e)) := by simp
    have h2 : ∑ i : Fin n, (if g.dst e = i then k e * vecNormSq (δ i) else 0) =
        k e * vecNormSq (δ (g.dst e)) := by simp
    rw [h1, h2]; ring
  have hlhs :
      (-(Spine.energy (bondCoupling g (fun e => (k e).toNNReal)) (unitState φ'))) -
      (-(Spine.energy (bondCoupling g (fun e => (k e).toNNReal)) (unitState φ))) =
        ∑ e : Fin m, k e * (dotProduct (δ (g.src e)) (u (g.dst e)) +
          dotProduct (δ (g.dst e)) (u (g.src e)) + dotProduct (δ (g.src e)) (δ (g.dst e))) := by
    rw [energy_unit_eq_bondEnergy, energy_unit_eq_bondEnergy]
    unfold JointCoherenceAscent.energy bondDiff
    simp only [neg_neg, Real.coe_toNNReal _ (hk _)]
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun e _ => ?_
    have hcos' : Real.cos (φ' (g.src e) - φ' (g.dst e)) = dotProduct (u' (g.src e)) (u' (g.dst e)) :=
      (oscVec_dot _ _).symm
    have hcos : Real.cos (φ (g.src e) - φ (g.dst e)) = dotProduct (u (g.src e)) (u (g.dst e)) :=
      (oscVec_dot _ _).symm
    have hexp : dotProduct (u' (g.src e)) (u' (g.dst e)) - dotProduct (u (g.src e)) (u (g.dst e)) =
        dotProduct (δ (g.src e)) (u (g.dst e)) + dotProduct (δ (g.dst e)) (u (g.src e)) +
          dotProduct (δ (g.src e)) (δ (g.dst e)) := by
      have ha : u' (g.src e) = u (g.src e) + δ (g.src e) := by simp [δ]
      have hb : u' (g.dst e) = u (g.dst e) + δ (g.dst e) := by simp [δ]
      rw [ha, hb, add_dotProduct, dotProduct_add, dotProduct_add, dotProduct_comm (u (g.src e)) (δ (g.dst e))]
      ring
    rw [hcos', hcos, ← mul_sub, hexp]
  have _ := hloop
  have hrhs1 :
      ∑ i : Fin n, dotProduct (δ i) (d i • u i + sitePull g k φ i) =
        (∑ i : Fin n, dotProduct (δ i) (d i • u i)) + ∑ i : Fin n, dotProduct (δ i) (sitePull g k φ i) := by
    simp_rw [dotProduct_add, Finset.sum_add_distrib]
  have hrhs2 :
      ∑ i : Fin n, (d i - siteDeg g k i) * vecNormSq (δ i) =
        (∑ i : Fin n, d i * vecNormSq (δ i)) - ∑ i : Fin n, siteDeg g k i * vecNormSq (δ i) := by
    simp_rw [sub_mul, Finset.sum_sub_distrib]
  have hrhs3 :
      (1 / 2 : ℝ) * (∑ e : Fin m, k e * vecNormSq (δ (g.src e) + δ (g.dst e))) -
        (1 / 2 : ℝ) * (∑ e : Fin m, k e * (vecNormSq (δ (g.src e)) + vecNormSq (δ (g.dst e)))) =
      ∑ e : Fin m, k e * dotProduct (δ (g.src e)) (δ (g.dst e)) := by
    rw [← mul_sub, ← Finset.sum_sub_distrib, Finset.mul_sum]
    refine Finset.sum_congr rfl fun e _ => ?_
    rw [vecNormSq_add_eq]
    ring
  change (-(Spine.energy (bondCoupling g (fun e => (k e).toNNReal)) (unitState φ'))) -
      (-(Spine.energy (bondCoupling g (fun e => (k e).toNNReal)) (unitState φ))) =
      (∑ i : Fin n, dotProduct (δ i) (d i • u i + sitePull g k φ i)) +
      (1 / 2 : ℝ) * (∑ i : Fin n, (d i - siteDeg g k i) * vecNormSq (δ i)) +
      (1 / 2 : ℝ) * (∑ e : Fin m, k e * vecNormSq (δ (g.src e) + δ (g.dst e)))
  rw [hlhs, hrhs1, hrhs2, hsum_pull, hsum_deg]
  have hcomb :
      ∑ e : Fin m, k e * (dotProduct (δ (g.src e)) (u (g.dst e)) +
          dotProduct (δ (g.dst e)) (u (g.src e)) + dotProduct (δ (g.src e)) (δ (g.dst e))) =
      (∑ e : Fin m, k e * (dotProduct (δ (g.src e)) (u (g.dst e)) +
          dotProduct (δ (g.dst e)) (u (g.src e)))) +
      ∑ e : Fin m, k e * dotProduct (δ (g.src e)) (δ (g.dst e)) := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun e _ => by ring
  rw [hcomb, ← hrhs3]
  linarith [hsum_d]

private lemma sitePull_norm_le_siteDeg {n m : ℕ} (g : BondGraph n m)
    (k : Fin m → ℝ) (hk : ∀ e, 0 ≤ k e) (φ : Fin n → ℝ) (i : Fin n) :
    Real.sqrt (vecNormSq (sitePull g k φ i)) ≤ siteDeg g k i := by
  have hnorm_smul : ∀ (a : ℝ) (θ : ℝ), 0 ≤ a → Real.sqrt (vecNormSq (a • oscVec θ)) = a := by
    intro a θ ha
    have hv : vecNormSq (a • oscVec θ) = a ^ 2 * vecNormSq (oscVec θ) := by
      unfold vecNormSq dotProduct
      simp only [Pi.smul_apply, smul_eq_mul]
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun _ _ => by ring
    rw [hv, oscVec_normSq, mul_one, Real.sqrt_sq ha]
  have htri_add : ∀ u v : Fin 2 → ℝ,
      Real.sqrt (vecNormSq (u + v)) ≤ Real.sqrt (vecNormSq u) + Real.sqrt (vecNormSq v) := by
    intro u v
    have hnn_u : 0 ≤ vecNormSq u := by
      unfold vecNormSq dotProduct; exact Finset.sum_nonneg fun _ _ => mul_self_nonneg _
    have hnn_v : 0 ≤ vecNormSq v := by
      unfold vecNormSq dotProduct; exact Finset.sum_nonneg fun _ _ => mul_self_nonneg _
    have hcs : (dotProduct u v) ^ 2 ≤ vecNormSq u * vecNormSq v := by
      unfold vecNormSq dotProduct
      simpa [pow_two] using Finset.sum_mul_sq_le_sq_mul_sq (Finset.univ : Finset (Fin 2)) u v
    have hdot : dotProduct u v ≤ Real.sqrt (vecNormSq u) * Real.sqrt (vecNormSq v) := by
      have h1 : Real.sqrt ((dotProduct u v) ^ 2) ≤ Real.sqrt (vecNormSq u * vecNormSq v) :=
        Real.sqrt_le_sqrt hcs
      rw [Real.sqrt_sq_eq_abs, Real.sqrt_mul hnn_u] at h1
      exact le_trans (le_abs_self _) h1
    have hsq : vecNormSq (u + v) ≤ (Real.sqrt (vecNormSq u) + Real.sqrt (vecNormSq v)) ^ 2 := by
      rw [vecNormSq_add_eq]
      have hsu : Real.sqrt (vecNormSq u) ^ 2 = vecNormSq u := Real.sq_sqrt hnn_u
      have hsv : Real.sqrt (vecNormSq v) ^ 2 = vecNormSq v := Real.sq_sqrt hnn_v
      nlinarith
    exact Real.sqrt_le_iff.mpr ⟨add_nonneg (Real.sqrt_nonneg _) (Real.sqrt_nonneg _), hsq⟩
  have htri_sum : ∀ (s : Finset (Fin m)) (f : Fin m → Fin 2 → ℝ),
      Real.sqrt (vecNormSq (∑ e ∈ s, f e)) ≤ ∑ e ∈ s, Real.sqrt (vecNormSq (f e)) := by
    intro s f
    classical
    induction s using Finset.induction_on with
    | empty => simp [vecNormSq]
    | insert a s ha ih =>
        rw [Finset.sum_insert ha, Finset.sum_insert ha]
        exact le_trans (htri_add _ _) (add_le_add le_rfl ih)
  unfold sitePull siteDeg
  refine le_trans (htri_sum Finset.univ _) (Finset.sum_le_sum fun e _ => ?_)
  refine le_trans (htri_add _ _) ?_
  have h1 : 0 ≤ (if g.src e = i then k e else 0) := by split_ifs <;> [exact hk e; exact le_rfl]
  have h2 : 0 ≤ (if g.dst e = i then k e else 0) := by split_ifs <;> [exact hk e; exact le_rfl]
  rw [hnorm_smul _ _ h1, hnorm_smul _ _ h2]

private lemma r0_costSlopeExt_continuousOn {r : ℝ} (hr : 0 < r) :
    ContinuousOn (profileCostSlopeExt r0Profile r) (Set.Ici 0) := by
  intro x hx
  rcases eq_or_lt_of_le (show (0 : ℝ) ≤ x from hx) with rfl | hpos
  · rw [ContinuousWithinAt, profileCostSlopeExt, if_pos rfl]
    rw [Metric.tendsto_nhdsWithin_nhds]
    intro ε hε
    refine ⟨min (1 / 2) (Real.sqrt (min (1 / 2) (ε * r / 16))), ?_, ?_⟩
    · have h1 : (0 : ℝ) < ε * r / 16 := by positivity
      have h2 : 0 < Real.sqrt (min (1 / 2) (ε * r / 16)) := Real.sqrt_pos.mpr (lt_min (by norm_num) h1)
      exact lt_min (by norm_num) h2
    · intro s hs hdist
      rcases eq_or_lt_of_le (show (0 : ℝ) ≤ s from hs) with rfl | hs_pos
      · simp [profileCostSlopeExt, hε]
      · have hs_lt_half : s < 1 / 2 := by
          have h1 : |s| < 1 / 2 := lt_of_lt_of_le (by simpa [Real.dist_eq] using hdist) (min_le_left _ _)
          rwa [abs_of_pos hs_pos] at h1
        have hs_lt_rt : s < Real.sqrt (min (1 / 2) (ε * r / 16)) := by
          have h1 : |s| < Real.sqrt (min (1 / 2) (ε * r / 16)) :=
            lt_of_lt_of_le (by simpa [Real.dist_eq] using hdist) (min_le_right _ _)
          rwa [abs_of_pos hs_pos] at h1
        have hs_sq_lt : s ^ 2 < ε * r / 16 := by
          have hsq : s ^ 2 < (Real.sqrt (min (1 / 2) (ε * r / 16))) ^ 2 :=
            pow_lt_pow_left₀ hs_lt_rt hs_pos.le (by decide)
          rw [Real.sq_sqrt (le_min (by norm_num) (by positivity))] at hsq
          exact lt_of_lt_of_le hsq (min_le_right _ _)
        have hR_pos : 0 < R0 s := r0Profile.pos_on_pos hs_pos
        have hR_lt : R0 s < s / 2 := SettledLattice.R0_lt_half hs_pos
        have hR_gt : (s / 2) * (1 - s ^ 2) < R0 s := by
          have hsharp : s * (1 - R0 s ^ 2) < 2 * R0 s := scha_sharp s hs_pos
          have hsq : R0 s ^ 2 < s ^ 2 := by nlinarith
          have hcmp : s * (1 - s ^ 2) < s * (1 - R0 s ^ 2) := by nlinarith
          linarith
        have h1ms : (3 / 4 : ℝ) < 1 - s ^ 2 := by nlinarith
        have hval : profileCostSlopeExt r0Profile r s = 2 * s / (r * R0 s) := by
          unfold profileCostSlopeExt profileCostSlope r0Profile
          simp [hs_pos.ne']
        rw [hval, Real.dist_eq]
        have hge : 4 / r ≤ 2 * s / (r * R0 s) := by
          rw [div_le_div_iff₀ hr (mul_pos hr hR_pos)]
          nlinarith only [hr, hR_lt]
        rw [abs_of_nonneg (sub_nonneg.mpr hge)]
        have hdiff_eq : 2 * s / (r * R0 s) - 4 / r = 2 * (s - 2 * R0 s) / (r * R0 s) := by
          field_simp [hr.ne', hR_pos.ne']; ring
        rw [hdiff_eq]
        have hnum : 2 * (s - 2 * R0 s) < 2 * s ^ 3 := by nlinarith only [hR_gt]
        have hR38 : (3 / 8 : ℝ) * s < R0 s := by nlinarith only [hR_gt, h1ms, hs_pos]
        have hden : (3 / 8 : ℝ) * r * s < r * R0 s := by
          have hm := mul_lt_mul_of_pos_left hR38 hr
          linarith
        rw [div_lt_iff₀ (mul_pos hr hR_pos)]
        have hbound : 2 * s ^ 3 < ε * ((3 / 8 : ℝ) * r * s) := by
          have : 2 * s ^ 2 < (3 / 8 : ℝ) * (ε * r) := by nlinarith only [hs_sq_lt, hε, hr]
          nlinarith only [this, hs_pos]
        nlinarith only [hnum, hden, hbound, hε]
  · have hopen : Set.Ioi (0 : ℝ) ∈ nhdsWithin x (Set.Ici 0) :=
      mem_nhdsWithin_of_mem_nhds (isOpen_Ioi.mem_nhds hpos)
    have hcont_at : ContinuousAt (profileCostSlope r0Profile r) x := by
      have hRne : R0 x ≠ 0 := (r0Profile.pos_on_pos hpos).ne'
      unfold profileCostSlope r0Profile
      exact (continuous_const.mul continuous_id).continuousAt.div
        (continuous_const.mul continuous_R0).continuousAt (mul_ne_zero hr.ne' hRne)
    refine (hcont_at.continuousWithinAt).congr_of_eventuallyEq ?_ ?_
    · filter_upwards [hopen] with s hs
      have hs0 : (0 : ℝ) < s := hs
      unfold profileCostSlopeExt
      simp [hs0.ne']
    · unfold profileCostSlopeExt; simp [hpos.ne']

private lemma gww_costSlopeExt_continuousOn {r : ℝ} (hr : 0 < r) :
    ContinuousOn (profileCostSlopeExt gwwProfile r) (Set.Ici 0) := by
  have heq : ∀ s ∈ Set.Ici (0 : ℝ),
      profileCostSlopeExt gwwProfile r s =
        2 * (20 + 7 * s ^ 2 + 17 * s ^ 3) / (r * (10 + 17 * s ^ 2)) := by
    intro s hs
    rcases eq_or_lt_of_le (show (0 : ℝ) ≤ s from hs) with rfl | hpos
    · unfold profileCostSlopeExt; simp; ring
    · unfold profileCostSlopeExt profileCostSlope gwwProfile R_gww
      simp only [hpos.ne', ↓reduceIte]
      have hden1 : (0 : ℝ) < 20 + 7 * s ^ 2 + 17 * s ^ 3 := R_gww_den_pos hs
      have hden2 : (0 : ℝ) < 10 + 17 * s ^ 2 := by positivity
      field_simp [hr.ne', hden1.ne', hden2.ne', hpos.ne']
  have hcont : ContinuousOn
      (fun s : ℝ => 2 * (20 + 7 * s ^ 2 + 17 * s ^ 3) / (r * (10 + 17 * s ^ 2))) (Set.Ici 0) := by
    refine ContinuousOn.div (by fun_prop) (by fun_prop) fun s _ => ?_
    exact mul_ne_zero hr.ne' (by positivity)
  exact hcont.congr heq

private lemma profileCost0_sub (P : CLRProfile) {r : ℝ}
    (hcont : ContinuousOn (profileCostSlopeExt P r) (Set.Ici 0)) {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) :
    profileCost0 P r b - profileCost0 P r a = ∫ s in a..b, profileCostSlopeExt P r s := by
  have hint_a : IntervalIntegrable (profileCostSlopeExt P r) MeasureTheory.volume 0 a :=
    (hcont.mono fun x hx => by
      show 0 ≤ x; rcases Set.mem_uIcc.mp hx with h | h <;> linarith).intervalIntegrable
  have hint_ab : IntervalIntegrable (profileCostSlopeExt P r) MeasureTheory.volume a b :=
    (hcont.mono fun x hx => by
      show 0 ≤ x; rcases Set.mem_uIcc.mp hx with h | h <;> linarith).intervalIntegrable
  unfold profileCost0
  have hadd := intervalIntegral.integral_add_adjacent_intervals hint_a hint_ab
  linarith

private lemma profileCost0_sub_eq_profileCost_sub (P : CLRProfile) {r : ℝ}
    (hcont : ContinuousOn (profileCostSlopeExt P r) (Set.Ici 0)) {a b : ℝ} (ha : 0 < a) (hb : 0 < b) :
    profileCost0 P r b - profileCost0 P r a = profileCost P r b - profileCost P r a := by
  rw [profileCost0_sub P hcont ha.le hb.le]
  have hcont_pos : ContinuousOn (profileCostSlope P r) (Set.Ioi 0) := by
    intro x hx
    have hx_pos : (0 : ℝ) < x := hx
    have hca : ContinuousAt (profileCostSlopeExt P r) x :=
      (hcont.continuousWithinAt (show (0 : ℝ) ≤ x from hx_pos.le)).continuousAt (Ici_mem_nhds hx_pos)
    refine (hca.continuousWithinAt).congr_of_eventuallyEq ?_ ?_
    · filter_upwards [self_mem_nhdsWithin] with s hs
      have hs_pos : (0 : ℝ) < s := hs
      unfold profileCostSlopeExt; simp [hs_pos.ne']
    · unfold profileCostSlopeExt; simp [hx_pos.ne']
  have hint_1a : IntervalIntegrable (profileCostSlope P r) MeasureTheory.volume 1 a :=
    (hcont_pos.mono fun x hx => by
      show 0 < x; rcases Set.mem_uIcc.mp hx with h | h <;> linarith).intervalIntegrable
  have hint_ab : IntervalIntegrable (profileCostSlope P r) MeasureTheory.volume a b :=
    (hcont_pos.mono fun x hx => by
      show 0 < x; rcases Set.mem_uIcc.mp hx with h | h <;> linarith).intervalIntegrable
  have hpc : profileCost P r b - profileCost P r a = ∫ s in a..b, profileCostSlope P r s := by
    unfold profileCost
    have hadd := intervalIntegral.integral_add_adjacent_intervals hint_1a hint_ab
    linarith
  rw [hpc]
  refine intervalIntegral.integral_congr fun x hx => ?_
  have hx_pos : 0 < x := by rcases Set.mem_uIcc.mp hx with h | h <;> linarith
  unfold profileCostSlopeExt
  simp [hx_pos.ne']

private lemma integral_pos_of_nonneg_of_pos_at_left {f : ℝ → ℝ} {a b : ℝ}
    (hab : a < b) (hcont : ContinuousOn f (Set.Icc a b))
    (hnn : ∀ x ∈ Set.Icc a b, 0 ≤ f x) (hpos : 0 < f a) :
    0 < ∫ x in a..b, f x := by
  have hcw : ContinuousWithinAt f (Set.Icc a b) a := hcont a ⟨le_rfl, hab.le⟩
  rw [Metric.continuousWithinAt_iff] at hcw
  obtain ⟨δ, hδ, hclose⟩ := hcw (f a / 2) (by linarith)
  set c : ℝ := min b (a + δ / 2)
  have hac : a < c := lt_min hab (by linarith)
  have hcb : c ≤ b := min_le_left _ _
  have hint_ac : IntervalIntegrable f MeasureTheory.volume a c :=
    (hcont.mono fun x hx => by
      rw [Set.uIcc_of_le hac.le] at hx; exact ⟨hx.1, le_trans hx.2 hcb⟩).intervalIntegrable
  have hint_cb : IntervalIntegrable f MeasureTheory.volume c b :=
    (hcont.mono fun x hx => by
      rw [Set.uIcc_of_le hcb] at hx; exact ⟨le_trans hac.le hx.1, hx.2⟩).intervalIntegrable
  have hsplit := intervalIntegral.integral_add_adjacent_intervals hint_ac hint_cb
  have hpart1 : (f a / 2) * (c - a) ≤ ∫ x in a..c, f x := by
    have hm : ∫ _x in a..c, (f a / 2) ≤ ∫ x in a..c, f x := by
      refine intervalIntegral.integral_mono_on hac.le intervalIntegrable_const hint_ac fun x hx => ?_
      have hx_mem : x ∈ Set.Icc a b := ⟨hx.1, le_trans hx.2 hcb⟩
      have hdist : dist x a < δ := by
        rw [Real.dist_eq, abs_of_nonneg (sub_nonneg.mpr hx.1)]
        have hc2 : c ≤ a + δ / 2 := min_le_right _ _
        linarith [hx.2, hc2, hδ]
      have hfd := hclose hx_mem hdist
      rw [Real.dist_eq] at hfd
      linarith [(abs_lt.mp hfd).1]
    simp only [intervalIntegral.integral_const, smul_eq_mul] at hm
    linarith
  have hpart2 : 0 ≤ ∫ x in c..b, f x :=
    intervalIntegral.integral_nonneg hcb fun x hx => hnn x ⟨le_trans hac.le hx.1, hx.2⟩
  have hpos1 : 0 < (f a / 2) * (c - a) := mul_pos (by linarith) (sub_pos.mpr hac)
  linarith

private lemma integral_pos_of_nonneg_of_pos_at_right {f : ℝ → ℝ} {a b : ℝ}
    (hab : a < b) (hcont : ContinuousOn f (Set.Icc a b))
    (hnn : ∀ x ∈ Set.Icc a b, 0 ≤ f x) (hpos : 0 < f b) :
    0 < ∫ x in a..b, f x := by
  have hcw : ContinuousWithinAt f (Set.Icc a b) b := hcont b ⟨hab.le, le_rfl⟩
  rw [Metric.continuousWithinAt_iff] at hcw
  obtain ⟨δ, hδ, hclose⟩ := hcw (f b / 2) (by linarith)
  set c : ℝ := max a (b - δ / 2)
  have hcb : c < b := max_lt hab (by linarith)
  have hac : a ≤ c := le_max_left _ _
  have hint_ac : IntervalIntegrable f MeasureTheory.volume a c :=
    (hcont.mono fun x hx => by
      rw [Set.uIcc_of_le hac] at hx; exact ⟨hx.1, le_trans hx.2 hcb.le⟩).intervalIntegrable
  have hint_cb : IntervalIntegrable f MeasureTheory.volume c b :=
    (hcont.mono fun x hx => by
      rw [Set.uIcc_of_le hcb.le] at hx; exact ⟨le_trans hac hx.1, hx.2⟩).intervalIntegrable
  have hsplit := intervalIntegral.integral_add_adjacent_intervals hint_ac hint_cb
  have hpart1 : 0 ≤ ∫ x in a..c, f x :=
    intervalIntegral.integral_nonneg hac fun x hx => hnn x ⟨hx.1, le_trans hx.2 hcb.le⟩
  have hpart2 : (f b / 2) * (b - c) ≤ ∫ x in c..b, f x := by
    have hm : ∫ _x in c..b, (f b / 2) ≤ ∫ x in c..b, f x := by
      refine intervalIntegral.integral_mono_on hcb.le intervalIntegrable_const hint_cb fun x hx => ?_
      have hx_mem : x ∈ Set.Icc a b := ⟨le_trans hac hx.1, hx.2⟩
      have hdist : dist x b < δ := by
        rw [Real.dist_eq, abs_of_nonpos (sub_nonpos.mpr hx.2)]
        have hc2 : b - δ / 2 ≤ c := le_max_right _ _
        linarith [hx.1, hc2, hδ]
      have hfd := hclose hx_mem hdist
      rw [Real.dist_eq] at hfd
      linarith [(abs_lt.mp hfd).1]
    simp only [intervalIntegral.integral_const, smul_eq_mul] at hm
    linarith
  have hpos2 : 0 < (f b / 2) * (b - c) := mul_pos (by linarith) (sub_pos.mpr hcb)
  linarith

/-- Core single-bond discrete open-law step ascent lemma for ANY `CLRProfile` with continuous
zero-anchored cost slope `profileCostSlopeExt P r` on `[0, ∞)` under the discrete stability
condition `2 * η_e ≤ r` and signed alignment `c = Real.cos Δφ ∈ [-1, 1]`. Works identically for
smooth concave `R₀` AND non-concave bistable `R_gww` without requiring concavity! -/
private lemma single_bond_open_law_ascent (P : CLRProfile) {η_e r Δφ k : ℝ}
    (hη : 0 ≤ η_e) (hr : 0 < r) (hcfl : 2 * η_e ≤ r) (hk : 0 ≤ k)
    (hcont : ContinuousOn (profileCostSlopeExt P r) (Set.Ici 0)) :
    let k' := max 0 (k + profileClr P η_e r⁻¹ Δφ k)
    0 ≤ k' ∧
    (0 < Real.cos Δφ → 0 < η_e → 0 < k → 0 < k') ∧
    (0 < Real.cos Δφ →
      ∀ kStar : ℝ, 0 < kStar → profileClr P η_e r⁻¹ Δφ kStar = 0 →
        (k ≤ kStar → k' ≤ kStar) ∧ (kStar ≤ k → kStar ≤ k')) ∧
    (Real.cos Δφ ≤ 0 → k' ≤ k ∧ (0 < η_e → 0 < k → k' < k)) ∧
    (k * Real.cos Δφ - profileCost0 P r k ≤ k' * Real.cos Δφ - profileCost0 P r k') ∧
    (k' ≠ k → k * Real.cos Δφ - profileCost0 P r k < k' * Real.cos Δφ - profileCost0 P r k') := by
  dsimp only
  set c : ℝ := Real.cos Δφ
  set u : ℝ → ℝ := profileCostSlopeExt P r
  set T : ℝ → ℝ := fun s => s + profileClr P η_e r⁻¹ Δφ s
  set k' : ℝ := max 0 (T k)
  have hk'_nn : 0 ≤ k' := le_max_left 0 (T k)
  have hT_rew : ∀ s : ℝ, T s = (1 - 2 * η_e / r) * s + η_e * c * P.R s := by
    intro s; unfold T profileClr; ring
  have h1m_nn : 0 ≤ 1 - 2 * η_e / r := by
    rw [sub_nonneg, div_le_one hr]; exact hcfl
  have hT_mono : 0 ≤ c → ∀ a b : ℝ, 0 ≤ a → a ≤ b → T a ≤ T b := by
    intro hc a b ha hab
    rw [hT_rew a, hT_rew b]
    have h1 : (1 - 2 * η_e / r) * a ≤ (1 - 2 * η_e / r) * b :=
      mul_le_mul_of_nonneg_left hab h1m_nn
    have h2 : η_e * c * P.R a ≤ η_e * c * P.R b :=
      mul_le_mul_of_nonneg_left (P.mono ha hab) (mul_nonneg hη hc)
    linarith
  have hT_pos : 0 < c → 0 < η_e → 0 < k → 0 < T k := by
    intro hc hηp hkp
    rw [hT_rew k]
    have h1 : 0 ≤ (1 - 2 * η_e / r) * k := mul_nonneg h1m_nn hkp.le
    have h2 : 0 < η_e * c * P.R k := mul_pos (mul_pos hηp hc) (P.pos_on_pos hkp)
    linarith
  have hpos_branch : 0 < c → 0 < η_e → 0 < k → 0 < k' := fun hc hηp hkp =>
    lt_of_lt_of_le (hT_pos hc hηp hkp) (le_max_right 0 (T k))
  have hno_cross : 0 < c →
      ∀ kStar : ℝ, 0 < kStar → profileClr P η_e r⁻¹ Δφ kStar = 0 →
        (k ≤ kStar → k' ≤ kStar) ∧ (kStar ≤ k → kStar ≤ k') := by
    intro hc kStar hkStar hclrStar
    have hTStar : T kStar = kStar := by unfold T; linarith
    refine ⟨fun hle => ?_, fun hge => ?_⟩
    · have hTk_le : T k ≤ kStar := by rw [← hTStar]; exact hT_mono hc.le k kStar hk hle
      exact max_le hkStar.le hTk_le
    · have hTk_ge : kStar ≤ T k := by rw [← hTStar]; exact hT_mono hc.le kStar k hkStar.le hge
      exact le_trans hTk_ge (le_max_right 0 (T k))
  have hneg_branch : c ≤ 0 → k' ≤ k ∧ (0 < η_e → 0 < k → k' < k) := by
    intro hc
    have hRnn : 0 ≤ P.R k := by
      rcases eq_or_lt_of_le hk with rfl | hp
      · rw [P.zero_eq]
      · exact (P.pos_on_pos hp).le
    have hdrift_le : profileClr P η_e r⁻¹ Δφ k ≤ 0 := by
      unfold profileClr
      have h1 : P.R k * c ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hRnn hc
      have h2 : 0 ≤ 2 * r⁻¹ * k := by positivity
      exact mul_nonpos_of_nonneg_of_nonpos hη (by linarith)
    refine ⟨max_le hk (by unfold T; linarith), fun hηp hkp => ?_⟩
    have hdrift_lt : profileClr P η_e r⁻¹ Δφ k < 0 := by
      unfold profileClr
      have h1 : P.R k * c ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hRnn hc
      have h2 : 0 < 2 * r⁻¹ * k := by positivity
      exact mul_neg_of_pos_of_neg hηp (by linarith)
    exact max_lt hkp (by unfold T; linarith)
  have hu_pos : ∀ s : ℝ, 0 ≤ s → 0 < u s := by
    intro s hs
    rcases eq_or_lt_of_le hs with rfl | hp
    · unfold u profileCostSlopeExt; simp; positivity
    · unfold u profileCostSlopeExt profileCostSlope
      simp only [hp.ne', ↓reduceIte]
      exact div_pos (by linarith) (mul_pos hr (P.pos_on_pos hp))
  have hT_sign : ∀ {s : ℝ}, 0 < s → 0 < η_e →
      T s - s = η_e * P.R s * (c - u s) := by
    intro s hs _
    have hRne : P.R s ≠ 0 := (P.pos_on_pos hs).ne'
    unfold T profileClr u profileCostSlopeExt profileCostSlope
    simp only [hs.ne', ↓reduceIte]
    field_simp [hr.ne', hRne]; ring
  have hdiff_eq : ∀ {a b : ℝ}, 0 ≤ a → 0 ≤ b →
      (b * c - profileCost0 P r b) - (a * c - profileCost0 P r a) =
        ∫ s in a..b, (c - u s) := by
    intro a b ha hb
    have hcost := profileCost0_sub P hcont ha hb
    have hint_u : IntervalIntegrable u MeasureTheory.volume a b :=
      (hcont.mono fun x hx => by
        show 0 ≤ x; rcases Set.mem_uIcc.mp hx with h | h <;> linarith).intervalIntegrable
    rw [intervalIntegral.integral_sub intervalIntegrable_const hint_u]
    simp only [intervalIntegral.integral_const, smul_eq_mul]
    linarith
  have hstrict : k' ≠ k → k * c - profileCost0 P r k < k' * c - profileCost0 P r k' := by
    intro hne
    have hkp : 0 < k := by
      rcases eq_or_lt_of_le hk with rfl | hp
      · exfalso; apply hne
        simp [k', T, profileClr, P.zero_eq]
      · exact hp
    have hηp : 0 < η_e := by
      rcases eq_or_lt_of_le hη with rfl | hp
      · exfalso; apply hne
        simp [k', T, profileClr, max_eq_right hk]
      · exact hp
    by_cases hc : c ≤ 0
    · have hk'_lt : k' < k := (hneg_branch hc).2 hηp hkp
      have hsub : (k' * c - profileCost0 P r k') - (k * c - profileCost0 P r k) =
          ∫ s in k'..k, (u s - c) := by
        have h1 := hdiff_eq hk hk'_nn
        rw [intervalIntegral.integral_symm k' k] at h1
        have h2 : -(∫ s in k'..k, (c - u s)) = ∫ s in k'..k, (u s - c) := by
          rw [← intervalIntegral.integral_neg]
          refine intervalIntegral.integral_congr fun x _ => by ring
        linarith
      have hcont_f : ContinuousOn (fun s => u s - c) (Set.Icc k' k) :=
        (hcont.mono fun s hs => le_trans hk'_nn hs.1).sub continuousOn_const
      have hnn : ∀ s ∈ Set.Icc k' k, 0 ≤ u s - c := fun s hs => by
        have hp := hu_pos s (le_trans hk'_nn hs.1); linarith
      have hpos_r : 0 < u k - c := by have hp := hu_pos k hkp.le; linarith
      have hint_pos := integral_pos_of_nonneg_of_pos_at_right hk'_lt hcont_f hnn hpos_r
      linarith
    · push Not at hc
      have hTk_pos : 0 < T k := hT_pos hc hηp hkp
      have hk'_eq : k' = T k := max_eq_right hTk_pos.le
      rcases lt_or_gt_of_ne hne with hk'_lt | hk_lt
      · -- Downward move `0 < k' < k` under `c > 0`
        have hk'_pos : 0 < k' := by rw [hk'_eq]; exact hTk_pos
        have hTk_lt : T k < k := by rwa [← hk'_eq]
        have huk_gt : 0 < u k - c := by
          have hs := hT_sign hkp hηp
          have hm : 0 < η_e * P.R k := mul_pos hηp (P.pos_on_pos hkp)
          nlinarith only [hs, hm, hTk_lt]
        have hcont_f : ContinuousOn (fun s => u s - c) (Set.Icc k' k) :=
          (hcont.mono fun s hs => le_trans hk'_nn hs.1).sub continuousOn_const
        have hnn : ∀ s ∈ Set.Icc k' k, 0 ≤ u s - c := by
          intro s hs
          by_contra hneg
          push Not at hneg
          have hs_pos : 0 < s := lt_of_lt_of_le hk'_pos hs.1
          have hs_lt_k : s < k := lt_of_le_of_ne hs.2 fun h => by subst h; linarith
          have hmem : (0 : ℝ) ∈ Set.Icc (u s - c) (u k - c) := ⟨hneg.le, huk_gt.le⟩
          have hcont_sk : ContinuousOn (fun x => u x - c) (Set.Icc s k) :=
            hcont_f.mono fun x hx => ⟨le_trans hs.1 hx.1, hx.2⟩
          obtain ⟨kStar, hkStar_mem, hkStar_eq⟩ := intermediate_value_Icc hs_lt_k.le hcont_sk hmem
          have hkStar_pos : 0 < kStar := lt_of_lt_of_le hs_pos hkStar_mem.1
          have hs_lt_kStar : s < kStar := lt_of_le_of_ne hkStar_mem.1 fun h => by subst h; linarith
          have hTStar : T kStar = kStar := by
            have hsign := hT_sign hkStar_pos hηp
            dsimp only at hkStar_eq
            have h0 : c - u kStar = 0 := by linarith
            rw [h0, mul_zero] at hsign
            linarith
          have hmono := hT_mono hc.le kStar k hkStar_pos.le hkStar_mem.2
          linarith [hs.1, hs_lt_kStar, hTStar, hmono, hk'_eq]
        have hsub : (k' * c - profileCost0 P r k') - (k * c - profileCost0 P r k) =
            ∫ s in k'..k, (u s - c) := by
          have h1 := hdiff_eq hk hk'_nn
          rw [intervalIntegral.integral_symm k' k] at h1
          have h2 : -(∫ s in k'..k, (c - u s)) = ∫ s in k'..k, (u s - c) := by
            rw [← intervalIntegral.integral_neg]
            refine intervalIntegral.integral_congr fun x _ => by ring
          linarith
        have hint_pos := integral_pos_of_nonneg_of_pos_at_right hk'_lt hcont_f hnn huk_gt
        linarith
      · -- Upward move `0 < k < k'` under `c > 0`
        have hk_lt_Tk : k < T k := by rwa [← hk'_eq]
        have hck_gt : 0 < c - u k := by
          have hs := hT_sign hkp hηp
          have hm : 0 < η_e * P.R k := mul_pos hηp (P.pos_on_pos hkp)
          nlinarith only [hs, hm, hk_lt_Tk]
        have hcont_f : ContinuousOn (fun s => c - u s) (Set.Icc k k') :=
          continuousOn_const.sub (hcont.mono fun s hs => le_trans hk hs.1)
        have hnn : ∀ s ∈ Set.Icc k k', 0 ≤ c - u s := by
          intro s hs
          by_contra hneg
          push Not at hneg
          have hk_lt_s : k < s := lt_of_le_of_ne hs.1 fun h => by subst h; linarith
          have hmem : (0 : ℝ) ∈ Set.Icc (c - u s) (c - u k) := ⟨hneg.le, hck_gt.le⟩
          have hcont_ks : ContinuousOn (fun x => c - u x) (Set.Icc k s) :=
            hcont_f.mono fun x hx => ⟨hx.1, le_trans hx.2 hs.2⟩
          obtain ⟨kStar, hkStar_mem, hkStar_eq⟩ := intermediate_value_Icc' hk_lt_s.le hcont_ks hmem
          have hkStar_pos : 0 < kStar := lt_of_lt_of_le hkp hkStar_mem.1
          have hkStar_lt_s : kStar < s := lt_of_le_of_ne hkStar_mem.2 fun h => by subst h; linarith
          have hTStar : T kStar = kStar := by
            have hsign := hT_sign hkStar_pos hηp
            dsimp only at hkStar_eq
            rw [hkStar_eq, mul_zero] at hsign
            linarith
          have hmono := hT_mono hc.le k kStar hkp.le hkStar_mem.1
          linarith [hs.2, hkStar_lt_s, hTStar, hmono, hk'_eq]
        have hsub := hdiff_eq hk hk'_nn
        have hint_pos := integral_pos_of_nonneg_of_pos_at_left hk_lt hcont_f hnn hck_gt
        linarith
  refine ⟨hk'_nn, hpos_branch, hno_cross, hneg_branch, ?_, hstrict⟩
  by_cases hne : k' = k
  · rw [hne]
  · exact (hstrict hne).le

private lemma bond_half_step_network_ascent (P : CLRProfile) {n m : ℕ}
    (g : BondGraph n m) (η r : ℝ) (w : Fin m → ℝ) (φ : Fin n → ℝ) (k : Fin m → ℝ)
    (hη : 0 ≤ η) (hr : 0 < r) (hw : ∀ e, 0 ≤ w e) (hcfl : ∀ e, 2 * (w e * η) ≤ r)
    (hk : ∀ e, 0 ≤ k e)
    (hcont : ContinuousOn (profileCostSlopeExt P r) (Set.Ici 0)) :
    let k' := openLawBondStep P η r w g φ k
    (∀ e : Fin m, 0 ≤ k' e) ∧
    networkFreeCap P g r φ k ≤ networkFreeCap P g r φ k' ∧
    ((∃ e : Fin m, k' e ≠ k e) → networkFreeCap P g r φ k < networkFreeCap P g r φ k') := by
  dsimp only
  set k' := openLawBondStep P η r w g φ k
  have hk'_nn : ∀ e : Fin m, 0 ≤ k' e := fun e => le_max_left _ _
  have hper : ∀ e : Fin m,
      k e * Real.cos (bondDiff g φ e) - profileCost0 P r (k e) ≤
        k' e * Real.cos (bondDiff g φ e) - profileCost0 P r (k' e) := fun e =>
    (single_bond_open_law_ascent P (mul_nonneg (hw e) hη) hr (hcfl e) (hk e) hcont).2.2.2.2.1
  have hstrict_e : ∀ e : Fin m, k' e ≠ k e →
      k e * Real.cos (bondDiff g φ e) - profileCost0 P r (k e) <
        k' e * Real.cos (bondDiff g φ e) - profileCost0 P r (k' e) := fun e hne =>
    (single_bond_open_law_ascent P (mul_nonneg (hw e) hη) hr (hcfl e) (hk e) hcont).2.2.2.2.2 hne
  refine ⟨hk'_nn, ?_, ?_⟩
  · rw [networkFreeCap_eq P g r φ k hk, networkFreeCap_eq P g r φ k' hk'_nn]
    exact Finset.sum_le_sum fun e _ => hper e
  · rintro ⟨e0, he0⟩
    rw [networkFreeCap_eq P g r φ k hk, networkFreeCap_eq P g r φ k' hk'_nn]
    exact Finset.sum_lt_sum (fun e _ => hper e) ⟨e0, Finset.mem_univ e0, hstrict_e e0 he0⟩

private lemma sweepAlignStep_ascent (P : CLRProfile) {n m : ℕ}
    (g : BondGraph n m) (hloop : ∀ e : Fin m, g.src e ≠ g.dst e)
    (r : ℝ) (k : Fin m → ℝ) (hk : ∀ e, 0 ≤ k e)
    (sites : List (Fin n)) (φ : Fin n → ℝ) :
    networkFreeCap P g r φ k ≤ networkFreeCap P g r (sweepAlignStep g k sites φ) k := by
  induction sites generalizing φ with
  | nil => exact le_rfl
  | cons i rest ih =>
      have h1 : networkFreeCap P g r φ k ≤ networkFreeCap P g r (singleSiteAlignStep g k φ i) k := by
        have hdiff : networkFreeCap P g r (singleSiteAlignStep g k φ i) k - networkFreeCap P g r φ k =
            dotProduct (oscVec (alignPhaseToVec (sitePull g k φ i) (φ i)) - oscVec (φ i))
              (sitePull g k φ i) := by
          unfold networkFreeCap singleSiteAlignStep
          have he := single_site_spine_energy_diff g hloop k hk φ i
            (alignPhaseToVec (sitePull g k φ i) (φ i))
          linarith
        rw [sub_dotProduct] at hdiff
        have hge := dotProduct_alignPhaseToVec_ge (φ i) (sitePull g k φ i)
        linarith
      exact le_trans h1 (ih (singleSiteAlignStep g k φ i))

private lemma syncAlignStep_ascent (P : CLRProfile) {n m : ℕ}
    (g : BondGraph n m) (hloop : ∀ e : Fin m, g.src e ≠ g.dst e)
    (r : ℝ) (k : Fin m → ℝ) (hk : ∀ e, 0 ≤ k e)
    (d : Fin n → ℝ) (hd : ∀ i, siteDeg g k i ≤ d i) (φ : Fin n → ℝ) :
    networkFreeCap P g r φ k ≤ networkFreeCap P g r (syncAlignStep g k d φ) k ∧
    ((∃ i : Fin n, dotProduct (oscVec (φ i)) (d i • oscVec (φ i) + sitePull g k φ i) <
        Real.sqrt (vecNormSq (d i • oscVec (φ i) + sitePull g k φ i))) →
      networkFreeCap P g r φ k < networkFreeCap P g r (syncAlignStep g k d φ) k) := by
  set φ' := syncAlignStep g k d φ
  have hdiff :
      networkFreeCap P g r φ' k - networkFreeCap P g r φ k =
        (∑ i : Fin n, dotProduct (oscVec (φ' i) - oscVec (φ i))
          (d i • oscVec (φ i) + sitePull g k φ i)) +
        (1 / 2 : ℝ) * (∑ i : Fin n, (d i - siteDeg g k i) * vecNormSq (oscVec (φ' i) - oscVec (φ i))) +
        (1 / 2 : ℝ) * (∑ e : Fin m, k e *
          vecNormSq ((oscVec (φ' (g.src e)) - oscVec (φ (g.src e))) +
            (oscVec (φ' (g.dst e)) - oscVec (φ (g.dst e))))) := by
    unfold networkFreeCap
    have hq := sync_spine_energy_quad_identity g hloop k hk d φ φ'
    linarith
  have hterm1 : ∀ i : Fin n,
      0 ≤ dotProduct (oscVec (φ' i) - oscVec (φ i)) (d i • oscVec (φ i) + sitePull g k φ i) := by
    intro i
    rw [sub_dotProduct]
    have hge := dotProduct_alignPhaseToVec_ge (φ i) (d i • oscVec (φ i) + sitePull g k φ i)
    dsimp only [φ', syncAlignStep]
    linarith
  have hvec_nn : ∀ v : Fin 2 → ℝ, 0 ≤ vecNormSq v := fun v => by
    unfold vecNormSq dotProduct; exact Finset.sum_nonneg fun _ _ => mul_self_nonneg _
  have hterm2 : 0 ≤ (1 / 2 : ℝ) *
      ∑ i : Fin n, (d i - siteDeg g k i) * vecNormSq (oscVec (φ' i) - oscVec (φ i)) := by
    refine mul_nonneg (by norm_num) (Finset.sum_nonneg fun i _ => ?_)
    exact mul_nonneg (sub_nonneg.mpr (hd i)) (hvec_nn _)
  have hterm3 : 0 ≤ (1 / 2 : ℝ) *
      ∑ e : Fin m, k e * vecNormSq ((oscVec (φ' (g.src e)) - oscVec (φ (g.src e))) +
        (oscVec (φ' (g.dst e)) - oscVec (φ (g.dst e)))) := by
    refine mul_nonneg (by norm_num) (Finset.sum_nonneg fun e _ => ?_)
    exact mul_nonneg (hk e) (hvec_nn _)
  refine ⟨?_, ?_⟩
  · have hsum1 : 0 ≤ ∑ i : Fin n,
        dotProduct (oscVec (φ' i) - oscVec (φ i)) (d i • oscVec (φ i) + sitePull g k φ i) :=
      Finset.sum_nonneg fun i _ => hterm1 i
    linarith
  · rintro ⟨i0, hi0⟩
    have hpos_i0 : 0 < dotProduct (oscVec (φ' i0) - oscVec (φ i0))
        (d i0 • oscVec (φ i0) + sitePull g k φ i0) := by
      rw [sub_dotProduct]
      have heq : dotProduct (oscVec (φ' i0)) (d i0 • oscVec (φ i0) + sitePull g k φ i0) =
          Real.sqrt (vecNormSq (d i0 • oscVec (φ i0) + sitePull g k φ i0)) :=
        dotProduct_alignPhaseToVec_eq_norm _ _
      linarith
    have hsum1 : 0 < ∑ i : Fin n,
        dotProduct (oscVec (φ' i) - oscVec (φ i)) (d i • oscVec (φ i) + sitePull g k φ i) :=
      Finset.sum_pos' (fun i _ => hterm1 i) ⟨i0, Finset.mem_univ i0, hpos_i0⟩
    linarith

private lemma r0_and_gww_costSlopeExt_continuousOn (P : CLRProfile)
    (hP : P = r0Profile ∨ P = gwwProfile) {r : ℝ} (hr : 0 < r) :
    ContinuousOn (profileCostSlopeExt P r) (Set.Ici 0) := by
  rcases hP with rfl | rfl
  · exact r0_costSlopeExt_continuousOn hr
  · exact gww_costSlopeExt_continuousOn hr

end PrivateHelpers

/-! ## Section 2 — Headline Rung-0 Theorems (All `.rooted`, `spine_law_strict`) -/

section HeadlineTheorems

/-- **Theorem 11 (`finite_step_state_half_step_spine_free_capital_ascent`,
`root := .rooted`, `spine_law_strict`):**
Establishes Half-Step 1 (discrete whole-network state updates holding nonnegative bonds `k` fixed)
on ANY loopless finite `BondGraph n m` and ANY `CLRProfile`:
1. **Exact Single-Site Alignment-Difference Identity:**
   `networkFreeCap P g r (Function.update φ i θ') k - networkFreeCap P g r φ k =
   ⟨oscVec θ' - oscVec (φ i), sitePull g k φ i⟩`.
2. **Sequential (Gauss–Seidel) Coordinate Ascent (No Self-Inertia Needed):**
   `singleSiteAlignStep` (weak and strict when `⟨oscVec (φ i), sitePull g k φ i⟩ < ‖sitePull g k φ i‖`)
   and arbitrary-schedule `sweepAlignStep g k sites φ` (weak ascent; strict sweep ascent follows by
   composition) never decrease `networkFreeCap`.
3. **Inertia-Stabilized Synchronous (Parallel) Whole-Network Ascent:**
   Under site self-inertia `∀ i, siteDeg g k i ≤ d i`, `syncAlignStep g k d φ` never decreases
   `networkFreeCap` in a single parallel step across all `n` sites simultaneously (proved via
   supporting quadratic identity `sync_spine_energy_quad_identity`), strictly increases
   `networkFreeCap` whenever any site is misaligned with its inertia-stabilized pull, and guarantees
   nonzero pull `d i • oscVec (φ i) + sitePull g k φ i ≠ 0` whenever `siteDeg g k i < d i`. -/
theorem finite_step_state_half_step_spine_free_capital_ascent :
    (∀ (P : CLRProfile) {n m : ℕ} (g : BondGraph n m) (r : ℝ)
      (k : Fin m → ℝ) (φ : Fin n → ℝ) (i : Fin n) (θ' : ℝ),
      (∀ e, g.src e ≠ g.dst e) → (∀ e, 0 ≤ k e) →
      networkFreeCap P g r (Function.update φ i θ') k - networkFreeCap P g r φ k =
        dotProduct (oscVec θ' - oscVec (φ i)) (sitePull g k φ i) ∧
      networkFreeCap P g r φ k ≤ networkFreeCap P g r (singleSiteAlignStep g k φ i) k ∧
      (dotProduct (oscVec (φ i)) (sitePull g k φ i) < Real.sqrt (vecNormSq (sitePull g k φ i)) →
        networkFreeCap P g r φ k < networkFreeCap P g r (singleSiteAlignStep g k φ i) k)) ∧
    (∀ (P : CLRProfile) {n m : ℕ} (g : BondGraph n m) (r : ℝ)
      (k : Fin m → ℝ) (sites : List (Fin n)) (φ : Fin n → ℝ),
      (∀ e, g.src e ≠ g.dst e) → (∀ e, 0 ≤ k e) →
      networkFreeCap P g r φ k ≤ networkFreeCap P g r (sweepAlignStep g k sites φ) k) ∧
    (∀ (P : CLRProfile) {n m : ℕ} (g : BondGraph n m) (r : ℝ)
      (k : Fin m → ℝ) (d φ : Fin n → ℝ),
      (∀ e, g.src e ≠ g.dst e) → (∀ e, 0 ≤ k e) → (∀ i, siteDeg g k i ≤ d i) →
      networkFreeCap P g r φ k ≤ networkFreeCap P g r (syncAlignStep g k d φ) k ∧
      ((∃ i : Fin n, dotProduct (oscVec (φ i)) (d i • oscVec (φ i) + sitePull g k φ i) <
          Real.sqrt (vecNormSq (d i • oscVec (φ i) + sitePull g k φ i))) →
        networkFreeCap P g r φ k < networkFreeCap P g r (syncAlignStep g k d φ) k) ∧
      (∀ i : Fin n, siteDeg g k i < d i →
        d i • oscVec (φ i) + sitePull g k φ i ≠ 0)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro P n m g r k φ i θ' hloop hk
    have hdiff : networkFreeCap P g r (Function.update φ i θ') k - networkFreeCap P g r φ k =
        dotProduct (oscVec θ' - oscVec (φ i)) (sitePull g k φ i) := by
      unfold networkFreeCap
      have h := single_site_spine_energy_diff g hloop k hk φ i θ'
      linarith
    have hstep_diff : networkFreeCap P g r (singleSiteAlignStep g k φ i) k - networkFreeCap P g r φ k =
        Real.sqrt (vecNormSq (sitePull g k φ i)) - dotProduct (oscVec (φ i)) (sitePull g k φ i) := by
      unfold networkFreeCap singleSiteAlignStep
      have h := single_site_spine_energy_diff g hloop k hk φ i (alignPhaseToVec (sitePull g k φ i) (φ i))
      rw [sub_dotProduct, dotProduct_alignPhaseToVec_eq_norm] at h
      linarith
    have hle := dotProduct_oscVec_le_norm (φ i) (sitePull g k φ i)
    exact ⟨hdiff, by linarith, fun hlt => by linarith⟩
  · intro P n m g r k sites φ hloop hk
    exact sweepAlignStep_ascent P g hloop r k hk sites φ
  · intro P n m g r k d φ hloop hk hd
    have hsync := syncAlignStep_ascent P g hloop r k hk d hd φ
    refine ⟨hsync.1, hsync.2, fun i hdi hzero => ?_⟩
    have hdot_zero : dotProduct (oscVec (φ i)) (d i • oscVec (φ i) + sitePull g k φ i) = 0 := by
      rw [hzero]; simp [dotProduct]
    rw [dotProduct_add, dotProduct_smul, smul_eq_mul, oscVec_dot, sub_self, Real.cos_zero, mul_one] at hdot_zero
    have hbound : -Real.sqrt (vecNormSq (sitePull g k φ i)) ≤ dotProduct (oscVec (φ i)) (sitePull g k φ i) := by
      have h1 : dotProduct (oscVec (φ i + Real.pi)) (sitePull g k φ i) ≤
          Real.sqrt (vecNormSq (sitePull g k φ i)) := dotProduct_oscVec_le_norm _ _
      have hneg : oscVec (φ i + Real.pi) = -(oscVec (φ i)) := by
        funext j; fin_cases j <;> simp [oscVec, Real.cos_add_pi, Real.sin_add_pi]
      rw [hneg, neg_dotProduct] at h1
      linarith
    have hdeg := sitePull_norm_le_siteDeg g k hk φ i
    linarith

/-- **Theorem 12 (`finite_step_whole_network_alternating_free_capital_ascent`,
`root := .rooted`, `spine_law_strict`):**
Establishes Half-Step 2 (signed-alignment discrete open-law living bond step under `2 w_e η ≤ r`)
and full multi-step (`∀ T : ℕ`) whole-network 2-half-step alternating free-capital ascent across
ANY loopless finite `BondGraph n m`, instantiated explicitly for BOTH smooth Bessel `r0Profile`
(`Spine.clr`) AND bistable rational `gwwProfile` (`R_gww`):
1. **Zero-Anchored Cost Consistency:** `profileCost0 P r 0 = 0`, and for all `a, b > 0`,
   `profileCost0 P r b - profileCost0 P r a = profileCost P r b - profileCost P r a`.
2. **Signed-Alignment Open-Law Bond Step Monotonicity & Half-Step 2 Ascent:**
   Under `0 ≤ w_e, 0 ≤ η, 0 < r, 2 * w_e * η ≤ r`:
   - `0 ≤ k'_e` everywhere; for supporting alignment (`cos Δφ_e > 0`), `k_e > 0 → 0 < k'_e` and
     `k'_e` never crosses any positive equilibrium `k*`; for opposing/zero alignment (`cos Δφ_e ≤ 0`),
     `0 ≤ k'_e ≤ k_e` (strictly `< k_e` when `w_e η > 0, k_e > 0`);
   - `networkFreeCap P g r φ k ≤ networkFreeCap P g r φ (openLawBondStep P η r w g φ k)`, strictly
     increasing whenever any bond moves (`∃ e, k'_e ≠ k_e`).
3. **Whole-Network 2-Half-Step Alternating Ascent (`∀ T : ℕ`, Both Sequential Sweep &
   Inertia-Stabilized Parallel):**
   - Single-step sandwich `F(φ, k) ≤ F(φ', k) ≤ F(φ', k')` for BOTH `alternatingSweepStep` and
     `alternatingSyncStep` (with `∀ i, 0 ≤ δ i`);
   - All-time nonnegativity `0 ≤ (traj T).2 e` and monotone whole-network free-capital ascent
     `F(φ₀, k₀) ≤ F(traj T) ≤ F(traj (T + 1))` for all `T : ℕ` on BOTH `r0Profile` and `gwwProfile`! -/
theorem finite_step_whole_network_alternating_free_capital_ascent :
    (∀ (P : CLRProfile), (P = r0Profile ∨ P = gwwProfile) →
      ∀ (r : ℝ), 0 < r →
        profileCost0 P r 0 = 0 ∧
        (∀ a b : ℝ, 0 < a → 0 < b →
          profileCost0 P r b - profileCost0 P r a = profileCost P r b - profileCost P r a) ∧
        (∀ {n m : ℕ} (g : BondGraph n m) (η : ℝ) (w : Fin m → ℝ) (φ : Fin n → ℝ) (k : Fin m → ℝ),
          0 ≤ η → (∀ e, 0 ≤ w e) → (∀ e, 2 * (w e * η) ≤ r) → (∀ e, 0 ≤ k e) →
          let k' := openLawBondStep P η r w g φ k
          (∀ e : Fin m, 0 ≤ k' e ∧
            (0 < Real.cos (bondDiff g φ e) → 0 < w e * η → 0 < k e → 0 < k' e) ∧
            (0 < Real.cos (bondDiff g φ e) →
              ∀ kStar : ℝ, 0 < kStar → profileClr P (w e * η) r⁻¹ (bondDiff g φ e) kStar = 0 →
                (k e ≤ kStar → k' e ≤ kStar) ∧ (kStar ≤ k e → kStar ≤ k' e)) ∧
            (Real.cos (bondDiff g φ e) ≤ 0 →
              k' e ≤ k e ∧ (0 < w e * η → 0 < k e → k' e < k e))) ∧
          networkFreeCap P g r φ k ≤ networkFreeCap P g r φ k' ∧
          ((∃ e : Fin m, k' e ≠ k e) → networkFreeCap P g r φ k < networkFreeCap P g r φ k'))) ∧
    (∀ (P : CLRProfile), (P = r0Profile ∨ P = gwwProfile) →
      ∀ {n m : ℕ} (g : BondGraph n m) (η r : ℝ) (w : Fin m → ℝ)
        (sites : List (Fin n)) (δ : Fin n → ℝ) (φ₀ : Fin n → ℝ) (k₀ : Fin m → ℝ),
        (∀ e, g.src e ≠ g.dst e) → 0 ≤ η → 0 < r →
        (∀ e, 0 ≤ w e) → (∀ e, 2 * (w e * η) ≤ r) → (∀ i, 0 ≤ δ i) → (∀ e, 0 ≤ k₀ e) →
        let trSweep := fun T => alternatingSweepTraj P η r w g sites T (φ₀, k₀)
        let trSync := fun T => alternatingSyncTraj P η r w δ g T (φ₀, k₀)
        (let φ1 := sweepAlignStep g k₀ sites φ₀
         let k1 := openLawBondStep P η r w g φ1 k₀
         networkFreeCap P g r φ₀ k₀ ≤ networkFreeCap P g r φ1 k₀ ∧
         networkFreeCap P g r φ1 k₀ ≤ networkFreeCap P g r φ1 k1) ∧
        (let φ1 := syncAlignStep g k₀ (fun i => siteDeg g k₀ i + δ i) φ₀
         let k1 := openLawBondStep P η r w g φ1 k₀
         networkFreeCap P g r φ₀ k₀ ≤ networkFreeCap P g r φ1 k₀ ∧
         networkFreeCap P g r φ1 k₀ ≤ networkFreeCap P g r φ1 k1) ∧
        (∀ T : ℕ,
          (∀ e : Fin m, 0 ≤ (trSweep T).2 e) ∧
          networkFreeCap P g r φ₀ k₀ ≤ networkFreeCap P g r (trSweep T).1 (trSweep T).2 ∧
          networkFreeCap P g r (trSweep T).1 (trSweep T).2 ≤
            networkFreeCap P g r (trSweep (T + 1)).1 (trSweep (T + 1)).2) ∧
        (∀ T : ℕ,
          (∀ e : Fin m, 0 ≤ (trSync T).2 e) ∧
          networkFreeCap P g r φ₀ k₀ ≤ networkFreeCap P g r (trSync T).1 (trSync T).2 ∧
          networkFreeCap P g r (trSync T).1 (trSync T).2 ≤
            networkFreeCap P g r (trSync (T + 1)).1 (trSync (T + 1)).2)) := by
  refine ⟨?_, ?_⟩
  · intro P hP r hr
    have hcont := r0_and_gww_costSlopeExt_continuousOn P hP hr
    refine ⟨by unfold profileCost0; simp,
      fun a b ha hb => profileCost0_sub_eq_profileCost_sub P hcont ha hb, ?_⟩
    intro n m g η w φ k hη hw hcfl hk
    have hnet := bond_half_step_network_ascent P g η r w φ k hη hr hw hcfl hk hcont
    refine ⟨fun e => ?_, hnet.2.1, hnet.2.2⟩
    have hs := single_bond_open_law_ascent P (Δφ := bondDiff g φ e)
      (mul_nonneg (hw e) hη) hr (hcfl e) (hk e) hcont
    exact ⟨hs.1, hs.2.1, hs.2.2.1, hs.2.2.2.1⟩
  · intro P hP n m g η r w sites δ φ₀ k₀ hloop hη hr hw hcfl hδ hk₀
    have hcont := r0_and_gww_costSlopeExt_continuousOn P hP hr
    have hsweep_step : ∀ st : (Fin n → ℝ) × (Fin m → ℝ), (∀ e, 0 ≤ st.2 e) →
        (∀ e, 0 ≤ (alternatingSweepStep P η r w g sites st).2 e) ∧
        networkFreeCap P g r st.1 st.2 ≤ networkFreeCap P g r (sweepAlignStep g st.2 sites st.1) st.2 ∧
        networkFreeCap P g r (sweepAlignStep g st.2 sites st.1) st.2 ≤
          networkFreeCap P g r (alternatingSweepStep P η r w g sites st).1
            (alternatingSweepStep P η r w g sites st).2 := by
      intro st hst
      have h1 := sweepAlignStep_ascent P g hloop r st.2 hst sites st.1
      have h2 := bond_half_step_network_ascent P g η r w (sweepAlignStep g st.2 sites st.1)
        st.2 hη hr hw hcfl hst hcont
      exact ⟨h2.1, h1, h2.2.1⟩
    have hsync_step : ∀ st : (Fin n → ℝ) × (Fin m → ℝ), (∀ e, 0 ≤ st.2 e) →
        (∀ e, 0 ≤ (alternatingSyncStep P η r w δ g st).2 e) ∧
        networkFreeCap P g r st.1 st.2 ≤
          networkFreeCap P g r (syncAlignStep g st.2 (fun i => siteDeg g st.2 i + δ i) st.1) st.2 ∧
        networkFreeCap P g r (syncAlignStep g st.2 (fun i => siteDeg g st.2 i + δ i) st.1) st.2 ≤
          networkFreeCap P g r (alternatingSyncStep P η r w δ g st).1
            (alternatingSyncStep P η r w δ g st).2 := by
      intro st hst
      have hd : ∀ i, siteDeg g st.2 i ≤ siteDeg g st.2 i + δ i := fun i => by linarith [hδ i]
      have h1 := (syncAlignStep_ascent P g hloop r st.2 hst _ hd st.1).1
      have h2 := bond_half_step_network_ascent P g η r w
        (syncAlignStep g st.2 (fun i => siteDeg g st.2 i + δ i) st.1) st.2 hη hr hw hcfl hst hcont
      exact ⟨h2.1, h1, h2.2.1⟩
    have htrSweep : ∀ T : ℕ,
        (∀ e : Fin m, 0 ≤ (alternatingSweepTraj P η r w g sites T (φ₀, k₀)).2 e) ∧
        networkFreeCap P g r φ₀ k₀ ≤
          networkFreeCap P g r (alternatingSweepTraj P η r w g sites T (φ₀, k₀)).1
            (alternatingSweepTraj P η r w g sites T (φ₀, k₀)).2 := by
      intro T
      induction T with
      | zero => exact ⟨hk₀, le_rfl⟩
      | succ t ih =>
          have hs := hsweep_step (alternatingSweepTraj P η r w g sites t (φ₀, k₀)) ih.1
          exact ⟨hs.1, le_trans ih.2 (le_trans hs.2.1 hs.2.2)⟩
    have htrSync : ∀ T : ℕ,
        (∀ e : Fin m, 0 ≤ (alternatingSyncTraj P η r w δ g T (φ₀, k₀)).2 e) ∧
        networkFreeCap P g r φ₀ k₀ ≤
          networkFreeCap P g r (alternatingSyncTraj P η r w δ g T (φ₀, k₀)).1
            (alternatingSyncTraj P η r w δ g T (φ₀, k₀)).2 := by
      intro T
      induction T with
      | zero => exact ⟨hk₀, le_rfl⟩
      | succ t ih =>
          have hs := hsync_step (alternatingSyncTraj P η r w δ g t (φ₀, k₀)) ih.1
          exact ⟨hs.1, le_trans ih.2 (le_trans hs.2.1 hs.2.2)⟩
    refine ⟨⟨(hsweep_step (φ₀, k₀) hk₀).2.1, (hsweep_step (φ₀, k₀) hk₀).2.2⟩,
      ⟨(hsync_step (φ₀, k₀) hk₀).2.1, (hsync_step (φ₀, k₀) hk₀).2.2⟩,
      fun T => ?_, fun T => ?_⟩
    · have hs := hsweep_step (alternatingSweepTraj P η r w g sites T (φ₀, k₀)) (htrSweep T).1
      exact ⟨(htrSweep T).1, (htrSweep T).2, le_trans hs.2.1 hs.2.2⟩
    · have hs := hsync_step (alternatingSyncTraj P η r w δ g T (φ₀, k₀)) (htrSync T).1
      exact ⟨(htrSync T).1, (htrSync T).2, le_trans hs.2.1 hs.2.2⟩

/-- **Theorem 13 (`naive_projection_unstabilized_sync_and_overshoot_ascent_failure_witnesses`,
`root := .rooted`, `spine_law_strict`):**
Explicit separation / counterexample witnesses showing that dropping the safeguards in Theorems 11
and 12 can invalidate universal monotone ascent (without claiming sharpness of each sufficient
bound), evaluated directly on Foundation's `networkFreeCap` for BOTH smooth Bessel `r0Profile`
(`Spine.clr`) AND bistable rational `gwwProfile` (`R_gww`):
1. **Naive Equal-Additive (Unweighted) Projection Strictly Decreases `F` (`-3` Drop):**
   On a 4-node star graph (`gStar`, bonds `(0,1), (0,2), (0,3)`, weights `k = ![5, 1, 1]`, phases
   `φ = ![0, 0, π, π/2]`), updating site `0` to the unweighted equal-additive neighbor sum
   `oscVec 0 + oscVec π + oscVec (π/2) = ![0, 1]` (phase `π/2`) strictly drops `networkFreeCap` by
   `-3`, whereas the bond-weighted pull `singleSiteAlignStep gStar k φ 0` strictly increases
   `networkFreeCap` by `√17 - 4 > 0`.
2. **Unstabilized Synchronous (`d = 0`) Whole-Network Update Strictly Decreases `F` (`-√3/2` Drop):**
   On a 3-node path graph (`gPath`, bonds `(0,1), (1,2)`, weights `k = ![1, 1]`, phases
   `φ = ![0, π/2, -2π/3]`), simultaneous alignment with zero self-inertia (`syncAlignStep gPath k 0 φ`)
   strictly drops `networkFreeCap` by `-√3/2 < 0`, whereas inertia-stabilized synchronous alignment
   (`syncAlignStep gPath k (siteDeg gPath k) φ`) is guaranteed non-decreasing.
3. **Step-Size Overshoot (`2 η > r`) Strictly Decreases `F` (`< -5` Drop):**
   On `singleBondGraph` at `r = 10, Δφ = 0, k₀ = ![1/10], w = ![1]`, taking `η = 1000` (violating
   `2 η ≤ 10`) pushes `k' > 20` and strictly decreases `networkFreeCap` by more than `5`
   (`F(k') - F(k₀) < -5 < 0`) for BOTH `r0Profile` and `gwwProfile`, contrasting with guaranteed
   ascent whenever `η = 5` (`2 η = 10 ≤ r`). -/
theorem naive_projection_unstabilized_sync_and_overshoot_ascent_failure_witnesses :
    (∀ (P : CLRProfile), (P = r0Profile ∨ P = gwwProfile) →
      ∀ (r : ℝ), 0 < r →
        let gStar : BondGraph 4 3 := ⟨![0, 0, 0], ![1, 2, 3]⟩
        let kStar : Fin 3 → ℝ := ![5, 1, 1]
        let φStar : Fin 4 → ℝ := ![0, 0, Real.pi, Real.pi / 2]
        let naiveVec : Fin 2 → ℝ := oscVec (φStar 1) + oscVec (φStar 2) + oscVec (φStar 3)
        let φNaive : Fin 4 → ℝ := Function.update φStar 0 (alignPhaseToVec naiveVec (φStar 0))
        let φWeighted : Fin 4 → ℝ := singleSiteAlignStep gStar kStar φStar 0
        naiveVec = ![0, 1] ∧
        networkFreeCap P gStar r φNaive kStar = networkFreeCap P gStar r φStar kStar - 3 ∧
        networkFreeCap P gStar r φNaive kStar < networkFreeCap P gStar r φStar kStar ∧
        networkFreeCap P gStar r φWeighted kStar =
          networkFreeCap P gStar r φStar kStar + (Real.sqrt 17 - 4) ∧
        networkFreeCap P gStar r φStar kStar < networkFreeCap P gStar r φWeighted kStar) ∧
    (∀ (P : CLRProfile), (P = r0Profile ∨ P = gwwProfile) →
      ∀ (r : ℝ), 0 < r →
        let gPath : BondGraph 3 2 := ⟨![0, 1], ![1, 2]⟩
        let kPath : Fin 2 → ℝ := ![1, 1]
        let φPath : Fin 3 → ℝ := ![0, Real.pi / 2, -(2 * Real.pi / 3)]
        let φSync0 : Fin 3 → ℝ := syncAlignStep gPath kPath 0 φPath
        let φSyncStab : Fin 3 → ℝ := syncAlignStep gPath kPath (siteDeg gPath kPath) φPath
        networkFreeCap P gPath r φSync0 kPath =
          networkFreeCap P gPath r φPath kPath - Real.sqrt 3 / 2 ∧
        networkFreeCap P gPath r φSync0 kPath < networkFreeCap P gPath r φPath kPath ∧
        networkFreeCap P gPath r φPath kPath ≤ networkFreeCap P gPath r φSyncStab kPath) ∧
    (∀ (P : CLRProfile), (P = r0Profile ∨ P = gwwProfile) →
      let φ0 : Fin 2 → ℝ := ![0, 0]
      let k0 : Fin 1 → ℝ := fun _ => (1 / 10 : ℝ)
      let w1 : Fin 1 → ℝ := fun _ => 1
      let kOver := openLawBondStep P 1000 10 w1 singleBondGraph φ0 k0
      let kSafe := openLawBondStep P 5 10 w1 singleBondGraph φ0 k0
      (20 : ℝ) < kOver 0 ∧
      networkFreeCap P singleBondGraph 10 φ0 kOver <
        networkFreeCap P singleBondGraph 10 φ0 k0 - 5 ∧
      networkFreeCap P singleBondGraph 10 φ0 kOver < networkFreeCap P singleBondGraph 10 φ0 k0 ∧
      networkFreeCap P singleBondGraph 10 φ0 k0 ≤ networkFreeCap P singleBondGraph 10 φ0 kSafe) := by
  refine ⟨?_, ?_, ?_⟩
  · intro P _ r _
    set gStar : BondGraph 4 3 := ⟨![0, 0, 0], ![1, 2, 3]⟩
    set kStar : Fin 3 → ℝ := ![5, 1, 1]
    set φStar : Fin 4 → ℝ := ![0, 0, Real.pi, Real.pi / 2]
    set naiveVec : Fin 2 → ℝ := oscVec (φStar 1) + oscVec (φStar 2) + oscVec (φStar 3)
    have hloop : ∀ e : Fin 3, gStar.src e ≠ gStar.dst e := by decide
    have hk_nn : ∀ e : Fin 3, 0 ≤ kStar e := fun e => by fin_cases e <;> norm_num [kStar]
    have hnaive_eq : naiveVec = ![(0 : ℝ), 1] := by
      funext i; fin_cases i <;>
        simp [naiveVec, oscVec, φStar, Real.cos_pi, Real.sin_pi,
          Real.cos_pi_div_two, Real.sin_pi_div_two]
    have hnaive_arg : alignPhaseToVec naiveVec (φStar 0) = Real.pi / 2 := by
      rw [hnaive_eq]
      have hne : ![(0 : ℝ), 1] ≠ 0 := by
        intro h; have := congrFun h 1; norm_num at this
      unfold alignPhaseToVec
      simp only [hne, ↓reduceIte, Matrix.cons_val_zero, Matrix.cons_val_one]
      have hI : (⟨(0 : ℝ), 1⟩ : ℂ) = Complex.I := by apply Complex.ext <;> simp
      rw [hI, Complex.arg_I]
    have hpull0 : sitePull gStar kStar φStar 0 = ![(4 : ℝ), 1] := by
      funext i; fin_cases i <;>
        (simp [sitePull, gStar, kStar, φStar, oscVec, Fin.sum_univ_three,
          Real.cos_pi, Real.sin_pi, Real.cos_pi_div_two, Real.sin_pi_div_two]; try norm_num)
    have hdrop : networkFreeCap P gStar r
        (Function.update φStar 0 (alignPhaseToVec naiveVec (φStar 0))) kStar =
        networkFreeCap P gStar r φStar kStar - 3 := by
      have hd : networkFreeCap P gStar r
          (Function.update φStar 0 (alignPhaseToVec naiveVec (φStar 0))) kStar -
          networkFreeCap P gStar r φStar kStar =
          dotProduct (oscVec (alignPhaseToVec naiveVec (φStar 0)) - oscVec (φStar 0))
            (sitePull gStar kStar φStar 0) := by
        unfold networkFreeCap
        have h := single_site_spine_energy_diff gStar hloop kStar hk_nn φStar 0
          (alignPhaseToVec naiveVec (φStar 0))
        linarith
      rw [hnaive_arg, hpull0] at hd
      have hval : dotProduct (oscVec (Real.pi / 2) - oscVec (φStar 0)) ![(4 : ℝ), 1] = -3 := by
        simp [oscVec, φStar, dotProduct, Fin.sum_univ_two, Real.cos_pi_div_two, Real.sin_pi_div_two]
        norm_num
      rw [hnaive_arg]
      linarith
    have hgain : networkFreeCap P gStar r (singleSiteAlignStep gStar kStar φStar 0) kStar =
        networkFreeCap P gStar r φStar kStar + (Real.sqrt 17 - 4) := by
      have hd : networkFreeCap P gStar r (singleSiteAlignStep gStar kStar φStar 0) kStar -
          networkFreeCap P gStar r φStar kStar =
          dotProduct (oscVec (alignPhaseToVec (sitePull gStar kStar φStar 0) (φStar 0)) -
            oscVec (φStar 0)) (sitePull gStar kStar φStar 0) := by
        unfold networkFreeCap singleSiteAlignStep
        have h := single_site_spine_energy_diff gStar hloop kStar hk_nn φStar 0
          (alignPhaseToVec (sitePull gStar kStar φStar 0) (φStar 0))
        linarith
      rw [sub_dotProduct, dotProduct_alignPhaseToVec_eq_norm, hpull0] at hd
      have hnorm17 : vecNormSq ![(4 : ℝ), 1] = 17 := by
        simp [vecNormSq, dotProduct, Fin.sum_univ_two]; norm_num
      have hdot4 : dotProduct (oscVec (φStar 0)) ![(4 : ℝ), 1] = 4 := by
        simp [oscVec, φStar, dotProduct, Fin.sum_univ_two]
      rw [hnorm17, hdot4] at hd
      linarith
    have hrt17 : (4 : ℝ) < Real.sqrt 17 := by
      have hsq : (4 : ℝ) ^ 2 < (Real.sqrt 17) ^ 2 := by
        rw [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 17)]; norm_num
      nlinarith [Real.sqrt_nonneg 17]
    exact ⟨hnaive_eq, hdrop, by linarith, hgain, by linarith⟩
  · intro P _ r _
    set gPath : BondGraph 3 2 := ⟨![0, 1], ![1, 2]⟩
    set kPath : Fin 2 → ℝ := ![1, 1]
    set φPath : Fin 3 → ℝ := ![0, Real.pi / 2, -(2 * Real.pi / 3)]
    have hloop : ∀ e : Fin 2, gPath.src e ≠ gPath.dst e := by decide
    have hk_nn : ∀ e : Fin 2, 0 ≤ kPath e := fun e => by fin_cases e <;> norm_num [kPath]
    have hcos_2pi3 : Real.cos (-(2 * Real.pi / 3)) = -(1 / 2 : ℝ) := by
      rw [Real.cos_neg, show 2 * Real.pi / 3 = Real.pi - Real.pi / 3 by ring,
        Real.cos_pi_sub, Real.cos_pi_div_three]
    have hsin_2pi3 : Real.sin (-(2 * Real.pi / 3)) = -(Real.sqrt 3 / 2) := by
      rw [Real.sin_neg, show 2 * Real.pi / 3 = Real.pi - Real.pi / 3 by ring,
        Real.sin_pi_sub, Real.sin_pi_div_three]
    have hpull0 : sitePull gPath kPath φPath 0 = ![(0 : ℝ), 1] := by
      funext j; fin_cases j <;>
        simp [sitePull, gPath, kPath, φPath, oscVec, Fin.sum_univ_two,
          Real.cos_pi_div_two, Real.sin_pi_div_two]
    have hpull2 : sitePull gPath kPath φPath 2 = ![(0 : ℝ), 1] := by
      funext j; fin_cases j <;>
        simp [sitePull, gPath, kPath, φPath, oscVec, Fin.sum_univ_two,
          Real.cos_pi_div_two, Real.sin_pi_div_two]
    have hpull1 : sitePull gPath kPath φPath 1 = ![(1 / 2 : ℝ), -(Real.sqrt 3 / 2)] := by
      funext j; fin_cases j <;>
        (simp [sitePull, gPath, kPath, φPath, oscVec, Fin.sum_univ_two, hcos_2pi3, hsin_2pi3]; try ring)
    have hsync0_0 : syncAlignStep gPath kPath 0 φPath 0 = Real.pi / 2 := by
      unfold syncAlignStep
      simp only [Pi.zero_apply, zero_smul, zero_add, hpull0]
      have hne : ![(0 : ℝ), 1] ≠ 0 := by intro h; have := congrFun h 1; norm_num at this
      unfold alignPhaseToVec
      simp only [hne, ↓reduceIte, Matrix.cons_val_zero, Matrix.cons_val_one]
      have hI : (⟨(0 : ℝ), 1⟩ : ℂ) = Complex.I := by apply Complex.ext <;> simp
      rw [hI, Complex.arg_I]
    have hsync0_2 : syncAlignStep gPath kPath 0 φPath 2 = Real.pi / 2 := by
      unfold syncAlignStep
      simp only [Pi.zero_apply, zero_smul, zero_add, hpull2]
      have hne : ![(0 : ℝ), 1] ≠ 0 := by intro h; have := congrFun h 1; norm_num at this
      unfold alignPhaseToVec
      simp only [hne, ↓reduceIte, Matrix.cons_val_zero, Matrix.cons_val_one]
      have hI : (⟨(0 : ℝ), 1⟩ : ℂ) = Complex.I := by apply Complex.ext <;> simp
      rw [hI, Complex.arg_I]
    have hsync0_1 : syncAlignStep gPath kPath 0 φPath 1 = -(Real.pi / 3) := by
      unfold syncAlignStep
      simp only [Pi.zero_apply, zero_smul, zero_add, hpull1]
      have hne : ![(1 / 2 : ℝ), -(Real.sqrt 3 / 2)] ≠ 0 := by
        intro h; have := congrFun h 0; norm_num at this
      unfold alignPhaseToVec
      simp only [hne, ↓reduceIte, Matrix.cons_val_zero, Matrix.cons_val_one]
      have hexp : (⟨(1 / 2 : ℝ), -(Real.sqrt 3 / 2)⟩ : ℂ) =
          (Real.cos (-(Real.pi / 3)) : ℂ) + (Real.sin (-(Real.pi / 3)) : ℂ) * Complex.I := by
        apply Complex.ext
        · simp [Real.cos_neg, Real.cos_pi_div_three]
        · simp [Real.sin_neg, Real.sin_pi_div_three]
      rw [hexp, Complex.ofReal_cos, Complex.ofReal_sin, Complex.arg_cos_add_sin_mul_I]
      exact ⟨by linarith [Real.pi_pos], by linarith [Real.pi_pos]⟩
    have hcos_5pi6 : Real.cos (Real.pi / 2 - -(Real.pi / 3)) = -(Real.sqrt 3 / 2) := by
      rw [show Real.pi / 2 - -(Real.pi / 3) = Real.pi - Real.pi / 6 by ring,
        Real.cos_pi_sub, Real.cos_pi_div_six]
    have hcos_m5pi6 : Real.cos (-(Real.pi / 3) - Real.pi / 2) = -(Real.sqrt 3 / 2) := by
      rw [show -(Real.pi / 3) - Real.pi / 2 = -(Real.pi / 2 - -(Real.pi / 3)) by ring,
        Real.cos_neg, hcos_5pi6]
    have hcos_7pi6 : Real.cos (Real.pi / 2 - -(2 * Real.pi / 3)) = -(Real.sqrt 3 / 2) := by
      rw [show Real.pi / 2 - -(2 * Real.pi / 3) = Real.pi / 6 + Real.pi by ring,
        Real.cos_add_pi, Real.cos_pi_div_six]
    have hφ2 : φPath 2 = -(2 * Real.pi / 3) := rfl
    have hdrop : networkFreeCap P gPath r (syncAlignStep gPath kPath 0 φPath) kPath =
        networkFreeCap P gPath r φPath kPath - Real.sqrt 3 / 2 := by
      rw [networkFreeCap_eq P gPath r _ kPath hk_nn, networkFreeCap_eq P gPath r _ kPath hk_nn]
      rw [Fin.sum_univ_two, Fin.sum_univ_two]
      unfold bondDiff
      simp only [gPath, kPath, Matrix.cons_val_zero, Matrix.cons_val_one, hsync0_0, hsync0_1,
        hsync0_2, hφ2, show φPath 0 = 0 from rfl, show φPath 1 = Real.pi / 2 from rfl,
        zero_sub, Real.cos_neg, Real.cos_pi_div_two, hcos_5pi6, hcos_m5pi6, hcos_7pi6]
      ring
    have hrt3_pos : 0 < Real.sqrt 3 := Real.sqrt_pos.mpr (by norm_num)
    have hstab := (syncAlignStep_ascent P gPath hloop r kPath hk_nn (siteDeg gPath kPath)
      (fun _ => le_rfl) φPath).1
    exact ⟨hdrop, by linarith, hstab⟩
  · intro P hP
    have hcont := r0_and_gww_costSlopeExt_continuousOn P hP (by norm_num : (0 : ℝ) < 10)
    set φ0 : Fin 2 → ℝ := ![0, 0]
    set k0 : Fin 1 → ℝ := fun _ => (1 / 10 : ℝ)
    set w1 : Fin 1 → ℝ := fun _ => 1
    set kOver := openLawBondStep P 1000 10 w1 singleBondGraph φ0 k0
    set kSafe := openLawBondStep P 5 10 w1 singleBondGraph φ0 k0
    have hR_gt : (2 / 5 : ℝ) * (1 / 10) < P.R (1 / 10) := by
      rcases hP with rfl | rfl
      · have hsharp : (1 / 10 : ℝ) * (1 - R0 (1 / 10) ^ 2) < 2 * R0 (1 / 10) :=
          scha_sharp (1 / 10) (by norm_num)
        have hpos : 0 < R0 (1 / 10) := r0Profile.pos_on_pos (by norm_num)
        have hlt : R0 (1 / 10) < (1 / 10 : ℝ) / 2 := SettledLattice.R0_lt_half (by norm_num)
        show (2 / 5 : ℝ) * (1 / 10) < R0 (1 / 10)
        nlinarith
      · show (2 / 5 : ℝ) * (1 / 10) < R_gww (1 / 10); unfold R_gww; norm_num
    have hdiff0 : bondDiff singleBondGraph φ0 0 = 0 := by
      simp [bondDiff, singleBondGraph, φ0]
    have hkOver_gt : (20 : ℝ) < kOver 0 := by
      have hraw : (20 : ℝ) < 1 / 10 + profileClr P (1 * 1000) (10 : ℝ)⁻¹ 0 (1 / 10) := by
        unfold profileClr; rw [Real.cos_zero, mul_one]; linarith
      have : kOver 0 = max 0 (1 / 10 + profileClr P (1 * 1000) (10 : ℝ)⁻¹ 0 (1 / 10)) := by
        simp [kOver, openLawBondStep, w1, k0, hdiff0]
      rw [this]
      exact lt_of_lt_of_le hraw (le_max_right _ _)
    have hkOver_nn : ∀ e : Fin 1, 0 ≤ kOver e := fun _ => le_max_left _ _
    have hk0_nn : ∀ e : Fin 1, 0 ≤ k0 e := fun _ => by norm_num [k0]
    have hF_drop : networkFreeCap P singleBondGraph 10 φ0 kOver <
        networkFreeCap P singleBondGraph 10 φ0 k0 - 5 := by
      rw [networkFreeCap_eq P singleBondGraph 10 φ0 kOver hkOver_nn,
        networkFreeCap_eq P singleBondGraph 10 φ0 k0 hk0_nn, Fin.sum_univ_one, Fin.sum_univ_one,
        hdiff0, Real.cos_zero, mul_one, mul_one]
      have hsub := profileCost0_sub P hcont (by norm_num : (0 : ℝ) ≤ 1 / 10) (by linarith : (0 : ℝ) ≤ kOver 0)
      have hint_1 : IntervalIntegrable (profileCostSlopeExt P 10) MeasureTheory.volume (1 / 10) 5 :=
        (hcont.mono fun x hx => by
          show 0 ≤ x; rcases Set.mem_uIcc.mp hx with h | h <;> linarith).intervalIntegrable
      have hint_2 : IntervalIntegrable (profileCostSlopeExt P 10) MeasureTheory.volume 5 10 :=
        (hcont.mono fun x hx => by
          show 0 ≤ x; rcases Set.mem_uIcc.mp hx with h | h <;> linarith).intervalIntegrable
      have hint_3 : IntervalIntegrable (profileCostSlopeExt P 10) MeasureTheory.volume 10 (kOver 0) :=
        (hcont.mono fun x hx => by
          show 0 ≤ x; rcases Set.mem_uIcc.mp hx with h | h <;> linarith).intervalIntegrable
      have hint_12 := hint_1.trans hint_2
      have hsplit1 := intervalIntegral.integral_add_adjacent_intervals hint_1 hint_2
      have hsplit2 := intervalIntegral.integral_add_adjacent_intervals hint_12 hint_3
      have hpart1 : 0 ≤ ∫ s in (1 / 10 : ℝ)..5, profileCostSlopeExt P 10 s := by
        refine intervalIntegral.integral_nonneg (by norm_num) fun s hs => ?_
        have hs_pos : 0 < s := by linarith [hs.1]
        unfold profileCostSlopeExt profileCostSlope
        simp only [hs_pos.ne', ↓reduceIte]
        exact div_nonneg (by linarith) (mul_nonneg (by norm_num) (P.pos_on_pos hs_pos).le)
      have hpart2 : (5 : ℝ) ≤ ∫ s in (5 : ℝ)..10, profileCostSlopeExt P 10 s := by
        have hm : ∫ _s in (5 : ℝ)..10, (1 : ℝ) ≤ ∫ s in (5 : ℝ)..10, profileCostSlopeExt P 10 s := by
          refine intervalIntegral.integral_mono_on (by norm_num) intervalIntegrable_const hint_2 fun s hs => ?_
          have hs_pos : 0 < s := by linarith [hs.1]
          have hR_lt1 : P.R s < 1 := P.lt_one hs_pos.le
          have hR_pos : 0 < P.R s := P.pos_on_pos hs_pos
          unfold profileCostSlopeExt profileCostSlope
          simp only [hs_pos.ne', ↓reduceIte]
          rw [le_div_iff₀ (mul_pos (by norm_num : (0 : ℝ) < 10) hR_pos)]
          nlinarith [hs.1]
        simp only [intervalIntegral.integral_const, smul_eq_mul] at hm
        linarith
      have hpart3 : 2 * (kOver 0 - 10) ≤ ∫ s in (10 : ℝ)..(kOver 0), profileCostSlopeExt P 10 s := by
        have hm : ∫ _s in (10 : ℝ)..(kOver 0), (2 : ℝ) ≤
            ∫ s in (10 : ℝ)..(kOver 0), profileCostSlopeExt P 10 s := by
          refine intervalIntegral.integral_mono_on (by linarith) intervalIntegrable_const hint_3 fun s hs => ?_
          have hs_pos : 0 < s := by linarith [hs.1]
          have hR_lt1 : P.R s < 1 := P.lt_one hs_pos.le
          have hR_pos : 0 < P.R s := P.pos_on_pos hs_pos
          unfold profileCostSlopeExt profileCostSlope
          simp only [hs_pos.ne', ↓reduceIte]
          rw [le_div_iff₀ (mul_pos (by norm_num : (0 : ℝ) < 10) hR_pos)]
          nlinarith [hs.1]
        simpa [intervalIntegral.integral_const, smul_eq_mul, mul_comm] using hm
      have hk0_eq : k0 0 = 1 / 10 := rfl
      rw [hk0_eq]
      linarith
    have hsafe := (bond_half_step_network_ascent P singleBondGraph 5 10 w1 φ0 k0
      (by norm_num) (by norm_num) (fun _ => by norm_num [w1]) (fun _ => by norm_num [w1])
      hk0_nn hcont).2.1
    exact ⟨hkOver_gt, hF_drop, by linarith, hsafe⟩

end HeadlineTheorems

/-! ## Section 3 — Registered `NodeMeta` Entries (1-to-1 with All 3 Public Theorems) -/

def node_finite_step_state_half_step_spine_free_capital_ascent : NodeMeta :=
  { decl := ``finite_step_state_half_step_spine_free_capital_ascent,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: loopless finite BondGraph n m with unit-amplitude U(1) oscillators and nonnegative bonds k_e >= 0; exports single-site weak/strict ascent, arbitrary Gauss-Seidel sweep weak ascent, and inertia-stabilized parallel ascent under d_i >= siteDeg g k i"],
    title := "FINITE-STEP STATE HALF-STEP SPINE FREE-CAPITAL ASCENT: proves exact single-site alignment-difference identity on networkFreeCap (rooted in Spine.energy), weak/strict singleSiteAlignStep ascent (strict when misaligned with nonzero pull), weak arbitrary-schedule Gauss-Seidel sweepAlignStep ascent, and inertia-stabilized parallel syncAlignStep ascent under d_i >= siteDeg g k i (strict when misaligned; nonzero pull when d_i > siteDeg g k i)",
    paper := "FiniteStepAlternatingCoherenceAscent.lean; ContinuousThoughtAndOscillatorRoutingLaws.lean; JointCoherenceAscent.lean" }

def node_finite_step_whole_network_alternating_free_capital_ascent : NodeMeta :=
  { decl := ``finite_step_whole_network_alternating_free_capital_ascent,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: loopless finite BondGraph n m with identical natural frequencies (or co-rotating frame), deterministic discrete open-law steps under 0 <= w_e, 0 <= eta, 0 < r, 2 * w_e * eta <= r, instantiated for BOTH smooth Bessel r0Profile (Spine.clr) and bistable rational gwwProfile (R_gww); heterogeneous detuning and noise remain outside scope"],
    title := "FINITE-STEP WHOLE-NETWORK ALTERNATING FREE-CAPITAL ASCENT (BOTH R₀ AND BISTABLE R_gww): constructs zero-anchored profileCost0 matching profileCost up to a constant on k > 0 (proved for r0Profile and gwwProfile), proves signed-alignment openLawBondStep nonnegativity, non-crossing order-preservation across equilibria (c > 0), clean weakening (c <= 0), and strict bond-step ascent whenever any bond moves, and proves arbitrary-horizon (∀ T) whole-network alternating ascent for both Gauss-Seidel sweeps and inertia-stabilized synchronous steps on BOTH r0Profile and gwwProfile",
    paper := "FiniteStepAlternatingCoherenceAscent.lean; CrystallizedL2WitnessLattice.lean; ContinuousThoughtAndOscillatorRoutingLaws.lean" }

def node_naive_projection_unstabilized_sync_and_overshoot_ascent_failure_witnesses : NodeMeta :=
  { decl := ``naive_projection_unstabilized_sync_and_overshoot_ascent_failure_witnesses,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: explicit finite-graph counterexamples on networkFreeCap instantiated for both r0Profile (Spine.clr) and gwwProfile (R_gww) showing that dropping weighted pull, synchronous inertia, or the 2 * eta <= r bound can invalidate monotone ascent (without claiming sharpness of each sufficient bound)"],
    title := "NAIVE EQUAL-ADDITIVE PROJECTION, UNSTABILIZED SYNCHRONOUS & STEP-SIZE OVERSHOOT FAILURE WITNESSES: proves on networkFreeCap for BOTH r0Profile and gwwProfile that (1) naive unweighted neighbor projection drops F by -3 on a 4-node star while weighted pull gains sqrt(17) - 4 > 0, (2) unstabilized d = 0 synchronous update drops F by -sqrt(3)/2 on a 3-node path while d = siteDeg stabilizes it, and (3) violating 2 * eta <= r (r = 10, eta = 1000) overshoots past 20 and drops F by > 5 while eta = 5 ascends",
    paper := "FiniteStepAlternatingCoherenceAscent.lean; ContinuousThoughtAndOscillatorRoutingLaws.lean" }

end

end Foundation.Rung0.FiniteStepAlternatingCoherenceAscent
