/-
Rung 0 (substrate) — JOINT COHERENCE CONVERGENCE: what the joint ascent law implies as `t → ∞`.

WHAT THIS EXTENDS. `JointCoherenceAscent.lean` proves that along the joint flow (A_φ Kuramoto phases with identical
frequencies + the spine's bulk A_K) the free coherence capital `𝒞 = Σ_e k_e cos Δφ_e − Σ_e U(k_e)` has derivative
`D = ‖∂H/∂φ‖² + Σ_e ηR₀(k_e)(U′(k_e) − cos Δφ_e)² ≥ 0` at every instant with positive couplings. This file turns that
pointwise law into long-time statements on a global forward trajectory.

WHAT IS PROVEN HERE (`r > 0`, `η ≥ 0`, a trajectory differentiable at every `t ≥ 0` with positive couplings).
(1) `clrCost_ge_of_one_le`, `clrCost_ge_of_le_one`, `bond_capital_le`, `freeCapital_le`. The capital is BOUNDED ABOVE
    uniformly over all phases and all positive couplings: `𝒞 ≤ m·capBound r`, with
    `capBound r = r/4 + 1/r + 1 + 2/(r·R₀(1))`. For `k ≥ 1` this uses `U′(k) ≥ 2k/r` (`R₀ < 1`, `R0_lt_one`); for
    `k ∈ (0,1]` it uses `U′(k) ≤ 2/(r·R₀(1))`, from the unconditional antitonicity of `R₀(K)/K`
    (`R0_div_id_strictAntiOn` discharged by the Turán inequality `Bessel.scha_sharp`, `BesselTuran.lean`).
(2) `joint_capital_monotoneOn`, `joint_capital_tendsto`. `𝒞(t)` is monotone on `[0,∞)` and CONVERGES to a finite limit
    `L ≤ m·capBound r`.
(3) `joint_dissipation_integral_eq`, `joint_dissipation_integral_le`. The dissipation is integrable on every `[0,T]`
    (automatic for a nonnegative derivative) and `∫₀^T D = 𝒞(T) − 𝒞(0) ≤ m·capBound r − 𝒞(0)`: the total dissipated
    power over infinite time is finite.
(4) `joint_dissipation_frequently_small` (unconditional). For every `ε > 0` and every `N`, some `t ≥ N` has `D(t) < ε`:
    `liminf D = 0`. The trajectory returns arbitrarily close to the joint equilibrium condition infinitely often.
(5) `barbalat` (proved here; not in mathlib) and `joint_dissipation_tendsto_zero`. IF `D` is uniformly continuous along
    the trajectory on `[0,∞)`, then `D(t) → 0`; hence `‖∂H/∂φ‖² → 0` and each bond's `ηR₀(k_e)(U′(k_e) − cos Δφ_e)² → 0`.
    The trajectory approaches the joint equilibrium set `{∂H/∂φ = 0, R₀(k_e)(U′(k_e) − cos Δφ_e)² = 0 ∀e}`.
(6) `coupling_pos_of_initial`, `joint_coherence_convergence` (the headline). Positivity for all `t ≥ 0` follows from
    positive INITIAL couplings (`joint_coherence_ascent_on_interval`, `JointCoherenceAscentExtensions.lean`, on each
    window `[0,t]`), so (1)-(4) hold with hypotheses only on the initial couplings and the equations of motion.

HONEST SCOPE (do not round up).
- (1)-(5) take positivity of the couplings along the forward trajectory as a hypothesis (so they apply to any positive
  trajectory); (6) discharges it from positive initial couplings via `JointCoherenceAscentExtensions.lean`.
- Existence of a global solution is not proved; the theorems are about any trajectory that exists and is differentiable
  (two-sided) at every `t ≥ 0`.
- (5) keeps uniform continuity of `D` along the trajectory as an explicit hypothesis. It is not discharged: bounded
  couplings would bound the velocities, but `clrCostSlope` is only continuous on `k > 0`, and couplings may decay toward
  0 as `t → ∞`, so uniform continuity is not automatic from the results here. (`JointCoherenceConvergenceUC.lean`
  later discharges it, using the coupling upper bound and the continuous extension of `k/R₀(k)` at 0.)
- NO convergence to a single equilibrium is claimed (that needs a Łojasiewicz-type argument, out of scope), and the
  equilibrium SET is described by the vanishing of the two dissipation terms, not characterized further.
- Scope of the dynamics is that of `JointCoherenceAscent.lean`: phase-only units, identical frequencies, deterministic,
  bulk A_K channel only.
- PRIOR ART (`experiments/lm_core/theory/joint_ascent/PRIOR_ART_EXTENSIONS.md`). The parent-repo canon-21
  (`papers/current/lattice_theory/canon/v4_2026-02-14/21_coherent_learning_rule.md`, Theorem CLR-1 / Corollary CLR-1a)
  proves a structurally parallel convergence to a critical SET for a different system (stochastic, K-only, with a
  postulated two-timescale separation, via Borkar / Kushner–Yin + LaSalle). It is informal and not reused here.
  `LaSalle.lean` + `KuramotoFlowGlobal.lean` prove a stronger statement (ω-limit points are critical) at FIXED
  couplings only. Barbalat's lemma is textbook; it is proved in-file because Mathlib lacks it. The LaSalle line of
  `docs/OPEN_DERIVATIONS.md` predates this file and does not bear on it.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.JointCoherenceAscent
import Foundation.Rung0_Substrate.JointCoherenceAscentExtensions
import Foundation.Rung0_Substrate.BesselTuran

namespace Foundation.Rung0
open Foundation.Meta
open Filter Topology Set

namespace JointCoherenceConvergence

open JointCoherenceAscent

noncomputable section

variable {n m : ℕ}

/-! ### (1) The capital is bounded above over positive couplings -/

theorem R0_pos_of_pos (k : ℝ) (hk : 0 < k) : 0 < Bessel.R0 k :=
  div_pos (Bessel.I1_pos k hk) (Bessel.I0_pos k)

/-- `U′(k) ≥ 2k/r` for `k > 0`, `r > 0` (because `R₀ < 1`). -/
theorem clrCostSlope_ge (r k : ℝ) (hr : 0 < r) (hk : 0 < k) : 2 * k / r ≤ clrCostSlope r k := by
  have hR : 0 < Bessel.R0 k := R0_pos_of_pos k hk
  have hR1 : Bessel.R0 k < 1 := R0_lt_one k
  unfold clrCostSlope
  rw [div_le_div_iff₀ hr (mul_pos hr hR)]
  nlinarith [mul_pos (mul_pos hk hr) (sub_pos.mpr hR1)]

/-- `U′(k) ≤ 2/(r·R₀(1))` on `(0,1]`: `R₀(K)/K` is antitone on `(0,∞)` (Turán, `Bessel.scha_sharp`). -/
theorem clrCostSlope_le_on_unit (r k : ℝ) (hr : 0 < r) (hk : 0 < k) (hk1 : k ≤ 1) :
    clrCostSlope r k ≤ 2 / (r * Bessel.R0 1) := by
  have hanti := (R0_div_id_strictAntiOn Bessel.scha_sharp).antitoneOn
  have h : Bessel.R0 1 / 1 ≤ Bessel.R0 k / k :=
    hanti (Set.mem_Ioi.mpr hk) (Set.mem_Ioi.mpr (one_pos : (0:ℝ) < 1)) hk1
  have hR1 : 0 < Bessel.R0 1 := R0_pos_of_pos 1 one_pos
  have hRk : 0 < Bessel.R0 k := R0_pos_of_pos k hk
  rw [div_one, le_div_iff₀ hk] at h
  unfold clrCostSlope
  rw [div_le_div_iff₀ (mul_pos hr hRk) (mul_pos hr hR1)]
  nlinarith [mul_pos hr hR1]

theorem clrCost_one (r : ℝ) : clrCost r 1 = 0 := by
  simp [clrCost]

/-- For `k ≥ 1`: `U(k) ≥ (k² − 1)/r`. -/
theorem clrCost_ge_of_one_le (r k : ℝ) (hr : 0 < r) (hk : 1 ≤ k) : (k ^ 2 - 1) / r ≤ clrCost r k := by
  have hd : ∀ x, 0 < x → HasDerivAt (fun y => clrCost r y - (y ^ 2 - 1) / r)
      (clrCostSlope r x - 2 * x / r) x := by
    intro x hx
    have := (clrCost_hasDerivAt r x hx).sub (((hasDerivAt_pow 2 x).sub_const 1).div_const r)
    convert this using 1
    simp
  have hmono : MonotoneOn (fun y => clrCost r y - (y ^ 2 - 1) / r) (Set.Ici 1) := by
    apply monotoneOn_of_deriv_nonneg (convex_Ici 1)
    · intro x hx
      exact (hd x (lt_of_lt_of_le one_pos hx)).continuousAt.continuousWithinAt
    · intro x hx
      rw [interior_Ici] at hx
      exact (hd x (lt_trans one_pos hx)).differentiableAt.differentiableWithinAt
    · intro x hx
      rw [interior_Ici] at hx
      have hx0 : 0 < x := lt_trans one_pos hx
      rw [(hd x hx0).deriv]
      linarith [clrCostSlope_ge r x hr hx0]
  have h := hmono (Set.self_mem_Ici) hk hk
  simp only [clrCost_one] at h
  norm_num at h
  linarith

/-- For `k ∈ (0,1]`: `U(k) ≥ −2/(r·R₀(1))`. -/
theorem clrCost_ge_of_le_one (r k : ℝ) (hr : 0 < r) (hk : 0 < k) (hk1 : k ≤ 1) :
    -(2 / (r * Bessel.R0 1)) ≤ clrCost r k := by
  set B := 2 / (r * Bessel.R0 1) with hB
  have hBpos : 0 < B := div_pos two_pos (mul_pos hr (R0_pos_of_pos 1 one_pos))
  have hd : ∀ x, 0 < x → HasDerivAt (fun y => clrCost r y + B * (1 - y)) (clrCostSlope r x - B) x := by
    intro x hx
    have := (clrCost_hasDerivAt r x hx).add (((hasDerivAt_id x).const_sub 1).const_mul B)
    convert this using 1
    simp; ring
  have hanti : AntitoneOn (fun y => clrCost r y + B * (1 - y)) (Set.Ioc 0 1) := by
    apply antitoneOn_of_deriv_nonpos (convex_Ioc 0 1)
    · intro x hx
      exact (hd x hx.1).continuousAt.continuousWithinAt
    · intro x hx
      rw [interior_Ioc] at hx
      exact (hd x hx.1).differentiableAt.differentiableWithinAt
    · intro x hx
      rw [interior_Ioc] at hx
      rw [(hd x hx.1).deriv]
      linarith [clrCostSlope_le_on_unit r x hr hx.1 hx.2.le]
  have h := hanti ⟨hk, hk1⟩ ⟨one_pos, le_rfl⟩ hk1
  simp only [clrCost_one] at h
  nlinarith

/-- The uniform per-bond bound on `k − U(k)` over `k > 0`. -/
def capBound (r : ℝ) : ℝ := r / 4 + 1 / r + 1 + 2 / (r * Bessel.R0 1)

/-- Per bond: `k − U(k) ≤ capBound r` for every `k > 0`. -/
theorem bond_capital_le (r k : ℝ) (hr : 0 < r) (hk : 0 < k) : k - clrCost r k ≤ capBound r := by
  have hB : 0 < 2 / (r * Bessel.R0 1) := div_pos two_pos (mul_pos hr (R0_pos_of_pos 1 one_pos))
  have hq : 0 ≤ r / 4 + 1 / r := by positivity
  unfold capBound
  rcases le_total k 1 with h | h
  · have := clrCost_ge_of_le_one r k hr hk h
    linarith
  · have hU := clrCost_ge_of_one_le r k hr h
    have hsq : k - (k ^ 2 - 1) / r ≤ r / 4 + 1 / r := by
      have : r / 4 + 1 / r - (k - (k ^ 2 - 1) / r) = (k - r / 2) ^ 2 / r := by
        field_simp
        ring
      have : 0 ≤ (k - r / 2) ^ 2 / r := by positivity
      linarith
    linarith

/-- **The free capital is bounded above** uniformly over phases and positive couplings: `𝒞 ≤ m·capBound r`. -/
theorem freeCapital_le (g : BondGraph n m) (r : ℝ) (hr : 0 < r) (φ : Fin n → ℝ) (k : Fin m → ℝ)
    (hk : ∀ e, 0 < k e) : freeCapital g r φ k ≤ m * capBound r := by
  unfold freeCapital
  rw [← Finset.sum_sub_distrib]
  calc ∑ e, (k e * Real.cos (bondDiff g φ e) - clrCost r (k e)) ≤ ∑ _e : Fin m, capBound r := by
        refine Finset.sum_le_sum fun e _ => ?_
        have h1 : k e * Real.cos (bondDiff g φ e) ≤ k e := by
          have := Real.cos_le_one (bondDiff g φ e)
          nlinarith [hk e]
        linarith [bond_capital_le r (k e) hr (hk e)]
    _ = m * capBound r := by simp

/-! ### (2) The capital converges along a global forward trajectory -/

/-- The joint dissipation rate `D = ‖∂H/∂φ‖² + Σ_e ηR₀(k_e)(U′(k_e) − cos Δφ_e)²`. -/
def dissipation (g : BondGraph n m) (η r : ℝ) (φ : Fin n → ℝ) (k : Fin m → ℝ) : ℝ :=
  ∑ i, phaseGrad g φ k i ^ 2 +
    ∑ e, clrMobility η (k e) * (clrCostSlope r (k e) - Real.cos (bondDiff g φ e)) ^ 2

theorem dissipation_nonneg (g : BondGraph n m) (η r : ℝ) (hη : 0 ≤ η) (φ : Fin n → ℝ) (k : Fin m → ℝ)
    (hk : ∀ e, 0 < k e) : 0 ≤ dissipation g η r φ k := by
  unfold dissipation
  have h1 : 0 ≤ ∑ i, phaseGrad g φ k i ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
  have h2 : 0 ≤ ∑ e, clrMobility η (k e) * (clrCostSlope r (k e) - Real.cos (bondDiff g φ e)) ^ 2 :=
    Finset.sum_nonneg fun e _ => mul_nonneg (clrMobility_nonneg η _ hη (hk e)) (sq_nonneg _)
  linarith

/-- The capital's derivative along the trajectory is the dissipation (`joint_coherence_ascent`). -/
theorem capital_hasDerivAt (g : BondGraph n m) (η r : ℝ) (hη : 0 ≤ η) (hr : 0 < r)
    (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ)
    (hpos : ∀ t, 0 ≤ t → ∀ e, 0 < k t e)
    (hφ : ∀ t, 0 ≤ t → ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ t, 0 ≤ t → ∀ e,
      HasDerivAt (fun s => k s e) (clrDrift η r (Real.cos (bondDiff g (φ t) e)) (k t e)) t)
    (t : ℝ) (ht : 0 ≤ t) :
    HasDerivAt (fun s => freeCapital g r (φ s) (k s)) (dissipation g η r (φ t) (k t)) t :=
  (joint_coherence_ascent g η r hη hr.ne' φ k t (hpos t ht) (hφ t ht) (hk t ht)).1

/-- The capital is monotone on `[0,∞)`. -/
theorem joint_capital_monotoneOn (g : BondGraph n m) (η r : ℝ) (hη : 0 ≤ η) (hr : 0 < r)
    (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ)
    (hpos : ∀ t, 0 ≤ t → ∀ e, 0 < k t e)
    (hφ : ∀ t, 0 ≤ t → ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ t, 0 ≤ t → ∀ e,
      HasDerivAt (fun s => k s e) (clrDrift η r (Real.cos (bondDiff g (φ t) e)) (k t e)) t) :
    MonotoneOn (fun t => freeCapital g r (φ t) (k t)) (Set.Ici 0) := by
  have hd := capital_hasDerivAt g η r hη hr φ k hpos hφ hk
  apply monotoneOn_of_deriv_nonneg (convex_Ici 0)
  · intro t ht
    exact (hd t ht).continuousAt.continuousWithinAt
  · intro t ht
    rw [interior_Ici] at ht
    exact (hd t ht.le).differentiableAt.differentiableWithinAt
  · intro t ht
    rw [interior_Ici] at ht
    rw [(hd t ht.le).deriv]
    exact dissipation_nonneg g η r hη _ _ (hpos t ht.le)

/-- A function monotone on `[0,∞)` and bounded above there converges at `+∞` to a limit that bounds it. -/
theorem tendsto_of_monotoneOn_Ici (F : ℝ → ℝ) (M : ℝ) (hF : MonotoneOn F (Set.Ici 0))
    (hM : ∀ t, 0 ≤ t → F t ≤ M) :
    ∃ L, Tendsto F atTop (𝓝 L) ∧ (∀ t, 0 ≤ t → F t ≤ L) ∧ L ≤ M := by
  set G : ℝ → ℝ := fun t => F (max t 0) with hG
  have hGm : Monotone G := fun a b hab =>
    hF (Set.mem_Ici.mpr (le_max_right a 0)) (Set.mem_Ici.mpr (le_max_right b 0)) (max_le_max hab le_rfl)
  have hbdd : BddAbove (Set.range G) := ⟨M, by rintro _ ⟨t, rfl⟩; exact hM _ (le_max_right t 0)⟩
  refine ⟨⨆ t, G t, ?_, ?_, ?_⟩
  · refine (tendsto_atTop_ciSup hGm hbdd).congr' ?_
    filter_upwards [eventually_ge_atTop 0] with t ht
    simp [hG, max_eq_left ht]
  · intro t ht
    have := le_ciSup hbdd t
    simpa [hG, max_eq_left ht] using this
  · exact ciSup_le fun t => hM _ (le_max_right t 0)

/-- **The capital converges.** Along a global forward trajectory of the joint flow with positive couplings, `𝒞(t)`
tends to a finite limit `L`, with `𝒞(t) ≤ L ≤ m·capBound r` for all `t ≥ 0`. -/
theorem joint_capital_tendsto (g : BondGraph n m) (η r : ℝ) (hη : 0 ≤ η) (hr : 0 < r)
    (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ)
    (hpos : ∀ t, 0 ≤ t → ∀ e, 0 < k t e)
    (hφ : ∀ t, 0 ≤ t → ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ t, 0 ≤ t → ∀ e,
      HasDerivAt (fun s => k s e) (clrDrift η r (Real.cos (bondDiff g (φ t) e)) (k t e)) t) :
    ∃ L, Tendsto (fun t => freeCapital g r (φ t) (k t)) atTop (𝓝 L) ∧
      (∀ t, 0 ≤ t → freeCapital g r (φ t) (k t) ≤ L) ∧ L ≤ m * capBound r :=
  tendsto_of_monotoneOn_Ici _ _ (joint_capital_monotoneOn g η r hη hr φ k hpos hφ hk)
    (fun t ht => freeCapital_le g r hr _ _ (hpos t ht))

/-! ### (3) Finite total dissipation -/

/-- The dissipation is integrable on every `[0,T]` (a nonnegative derivative is automatically integrable). -/
theorem dissipation_intervalIntegrable (g : BondGraph n m) (η r : ℝ) (hη : 0 ≤ η) (hr : 0 < r)
    (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ)
    (hpos : ∀ t, 0 ≤ t → ∀ e, 0 < k t e)
    (hφ : ∀ t, 0 ≤ t → ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ t, 0 ≤ t → ∀ e,
      HasDerivAt (fun s => k s e) (clrDrift η r (Real.cos (bondDiff g (φ t) e)) (k t e)) t)
    (T : ℝ) (hT : 0 ≤ T) :
    IntervalIntegrable (fun s => dissipation g η r (φ s) (k s)) MeasureTheory.volume 0 T := by
  have hd := capital_hasDerivAt g η r hη hr φ k hpos hφ hk
  rw [intervalIntegrable_iff_integrableOn_Ioc_of_le hT]
  exact intervalIntegral.integrableOn_deriv_of_nonneg
    (fun t ht => (hd t ht.1).continuousAt.continuousWithinAt) (fun t ht => hd t ht.1.le)
    (fun t ht => dissipation_nonneg g η r hη _ _ (hpos t ht.1.le))

/-- `∫₀^T D = 𝒞(T) − 𝒞(0)`. -/
theorem joint_dissipation_integral_eq (g : BondGraph n m) (η r : ℝ) (hη : 0 ≤ η) (hr : 0 < r)
    (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ)
    (hpos : ∀ t, 0 ≤ t → ∀ e, 0 < k t e)
    (hφ : ∀ t, 0 ≤ t → ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ t, 0 ≤ t → ∀ e,
      HasDerivAt (fun s => k s e) (clrDrift η r (Real.cos (bondDiff g (φ t) e)) (k t e)) t)
    (T : ℝ) (hT : 0 ≤ T) :
    ∫ s in (0:ℝ)..T, dissipation g η r (φ s) (k s) =
      freeCapital g r (φ T) (k T) - freeCapital g r (φ 0) (k 0) := by
  have hd := capital_hasDerivAt g η r hη hr φ k hpos hφ hk
  exact intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le hT
    (fun t ht => (hd t ht.1).continuousAt.continuousWithinAt) (fun t ht => hd t ht.1.le)
    (dissipation_intervalIntegrable g η r hη hr φ k hpos hφ hk T hT)

/-- **Finite total dissipation.** `∫₀^T D ≤ m·capBound r − 𝒞(0)` for every `T ≥ 0`. -/
theorem joint_dissipation_integral_le (g : BondGraph n m) (η r : ℝ) (hη : 0 ≤ η) (hr : 0 < r)
    (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ)
    (hpos : ∀ t, 0 ≤ t → ∀ e, 0 < k t e)
    (hφ : ∀ t, 0 ≤ t → ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ t, 0 ≤ t → ∀ e,
      HasDerivAt (fun s => k s e) (clrDrift η r (Real.cos (bondDiff g (φ t) e)) (k t e)) t)
    (T : ℝ) (hT : 0 ≤ T) :
    ∫ s in (0:ℝ)..T, dissipation g η r (φ s) (k s) ≤ m * capBound r - freeCapital g r (φ 0) (k 0) := by
  rw [joint_dissipation_integral_eq g η r hη hr φ k hpos hφ hk T hT]
  linarith [freeCapital_le g r hr (φ T) (k T) (hpos T hT)]

/-! ### (4) Unconditional: the dissipation is small infinitely often -/

/-- **`liminf D = 0`.** For every `ε > 0` and every `N`, some `t ≥ N` has `D(t) < ε`. -/
theorem joint_dissipation_frequently_small (g : BondGraph n m) (η r : ℝ) (hη : 0 ≤ η) (hr : 0 < r)
    (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ)
    (hpos : ∀ t, 0 ≤ t → ∀ e, 0 < k t e)
    (hφ : ∀ t, 0 ≤ t → ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ t, 0 ≤ t → ∀ e,
      HasDerivAt (fun s => k s e) (clrDrift η r (Real.cos (bondDiff g (φ t) e)) (k t e)) t)
    (ε : ℝ) (hε : 0 < ε) (N : ℝ) :
    ∃ t, N ≤ t ∧ dissipation g η r (φ t) (k t) < ε := by
  by_contra hcon
  push Not at hcon
  set D : ℝ → ℝ := fun s => dissipation g η r (φ s) (k s) with hD
  set N₀ := max N 0 with hN₀
  have hN₀0 : 0 ≤ N₀ := le_max_right _ _
  set C := m * capBound r - freeCapital g r (φ 0) (k 0)
  have hint := dissipation_intervalIntegrable g η r hη hr φ k hpos hφ hk
  -- choose T far enough that ε (T − N₀) exceeds C
  set T := N₀ + (|C| + 1) / ε with hT
  have hTN : N₀ ≤ T := by
    have : 0 ≤ (|C| + 1) / ε := by positivity
    linarith
  have hT0 : 0 ≤ T := le_trans hN₀0 hTN
  have hsplit : ∫ s in (0:ℝ)..T, D s = (∫ s in (0:ℝ)..N₀, D s) + ∫ s in N₀..T, D s :=
    (intervalIntegral.integral_add_adjacent_intervals (hint N₀ hN₀0)
      ((hint N₀ hN₀0).symm.trans (hint T hT0))).symm
  have hfirst : 0 ≤ ∫ s in (0:ℝ)..N₀, D s :=
    intervalIntegral.integral_nonneg hN₀0 fun s hs =>
      dissipation_nonneg g η r hη _ _ (hpos s hs.1)
  have hsecond : (T - N₀) * ε ≤ ∫ s in N₀..T, D s := by
    have hmono := intervalIntegral.integral_mono_on hTN intervalIntegrable_const
      ((hint N₀ hN₀0).symm.trans (hint T hT0))
      (fun s hs => hcon s (le_trans (le_max_left N 0) hs.1))
    rwa [intervalIntegral.integral_const, smul_eq_mul] at hmono
  have hbound := joint_dissipation_integral_le g η r hη hr φ k hpos hφ hk T hT0
  have hTε : (T - N₀) * ε = |C| + 1 := by
    rw [hT]; field_simp; ring
  have hCabs : C ≤ |C| := le_abs_self C
  simp only [← hD] at hbound
  linarith

/-! ### (5) Barbalat's lemma and convergence of the dissipation -/

/-- **Barbalat's lemma** (on `[0,∞)`). A nonnegative, uniformly continuous function with bounded integrals
`∫₀^T f ≤ C` tends to `0`. -/
theorem barbalat (f : ℝ → ℝ) (C : ℝ) (hf0 : ∀ t, 0 ≤ t → 0 ≤ f t)
    (hint : ∀ T, 0 ≤ T → IntervalIntegrable f MeasureTheory.volume 0 T)
    (hbdd : ∀ T, 0 ≤ T → ∫ s in (0:ℝ)..T, f s ≤ C)
    (huc : UniformContinuousOn f (Set.Ici 0)) :
    Tendsto f atTop (𝓝 0) := by
  set G : ℝ → ℝ := fun T => ∫ s in (0:ℝ)..T, f s with hG
  have hGmono : MonotoneOn G (Set.Ici 0) := by
    intro a ha b hb hab
    have hsub := intervalIntegral.integral_interval_sub_left (hint b hb) (hint a ha)
    have hnn : 0 ≤ ∫ s in a..b, f s :=
      intervalIntegral.integral_nonneg hab fun s hs => hf0 s (le_trans ha hs.1)
    simp only [hG]
    linarith
  obtain ⟨L, hL, -, -⟩ := tendsto_of_monotoneOn_Ici G C hGmono hbdd
  rw [Metric.tendsto_atTop]
  intro ε hε
  rw [Metric.uniformContinuousOn_iff] at huc
  obtain ⟨δ, hδ, hδf⟩ := huc (ε / 2) (half_pos hε)
  have hinc : Tendsto (fun t => G (t + δ / 2) - G t) atTop (𝓝 0) := by
    have h1 : Tendsto (fun t => G (t + δ / 2)) atTop (𝓝 L) :=
      hL.comp (tendsto_atTop_add_const_right _ _ tendsto_id)
    simpa using h1.sub hL
  rw [Metric.tendsto_atTop] at hinc
  obtain ⟨N, hN⟩ := hinc (ε * (δ / 2) / 2) (by positivity)
  refine ⟨max N 0, fun t ht => ?_⟩
  have ht0 : 0 ≤ t := le_trans (le_max_right _ _) ht
  have htN : N ≤ t := le_trans (le_max_left _ _) ht
  rw [Real.dist_eq, sub_zero, abs_of_nonneg (hf0 t ht0)]
  by_contra hcon
  push Not at hcon
  have hlow : ∀ s ∈ Set.Icc t (t + δ / 2), ε / 2 ≤ f s := by
    intro s hs
    have hs0 : 0 ≤ s := le_trans ht0 hs.1
    have hd : dist s t < δ := by
      rw [Real.dist_eq, abs_of_nonneg (by linarith [hs.1])]
      linarith [hs.2]
    have := hδf s hs0 t ht0 hd
    rw [Real.dist_eq] at this
    linarith [(abs_lt.mp this).1]
  have hintv : IntervalIntegrable f MeasureTheory.volume t (t + δ / 2) :=
    (hint t ht0).symm.trans (hint (t + δ / 2) (by linarith))
  have hmono := intervalIntegral.integral_mono_on (by linarith : t ≤ t + δ / 2) intervalIntegrable_const
    hintv hlow
  rw [intervalIntegral.integral_const, smul_eq_mul] at hmono
  have hsplit : G (t + δ / 2) - G t = ∫ s in t..(t + δ / 2), f s :=
    intervalIntegral.integral_interval_sub_left (hint _ (by linarith)) (hint t ht0)
  have hNt := hN t htN
  rw [Real.dist_eq, sub_zero, hsplit] at hNt
  have habs := (abs_lt.mp hNt).2
  nlinarith

/-- **The dissipation vanishes asymptotically** (given uniform continuity of `D` along the trajectory). Then
`‖∂H/∂φ‖² → 0` and every bond's `ηR₀(k_e)(U′(k_e) − cos Δφ_e)² → 0`: the trajectory approaches the joint equilibrium
set. No convergence to a single equilibrium is claimed. -/
theorem joint_dissipation_tendsto_zero (g : BondGraph n m) (η r : ℝ) (hη : 0 ≤ η) (hr : 0 < r)
    (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ)
    (hpos : ∀ t, 0 ≤ t → ∀ e, 0 < k t e)
    (hφ : ∀ t, 0 ≤ t → ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ t, 0 ≤ t → ∀ e,
      HasDerivAt (fun s => k s e) (clrDrift η r (Real.cos (bondDiff g (φ t) e)) (k t e)) t)
    (huc : UniformContinuousOn (fun t => dissipation g η r (φ t) (k t)) (Set.Ici 0)) :
    Tendsto (fun t => dissipation g η r (φ t) (k t)) atTop (𝓝 0) ∧
      Tendsto (fun t => ∑ i, phaseGrad g (φ t) (k t) i ^ 2) atTop (𝓝 0) ∧
      ∀ e, Tendsto (fun t => clrMobility η (k t e) *
        (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2) atTop (𝓝 0) := by
  have hD : Tendsto (fun t => dissipation g η r (φ t) (k t)) atTop (𝓝 0) :=
    barbalat _ (m * capBound r - freeCapital g r (φ 0) (k 0))
      (fun t ht => dissipation_nonneg g η r hη _ _ (hpos t ht))
      (dissipation_intervalIntegrable g η r hη hr φ k hpos hφ hk)
      (joint_dissipation_integral_le g η r hη hr φ k hpos hφ hk) huc
  refine ⟨hD, ?_, fun e => ?_⟩
  · refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hD ?_ ?_
    · exact Eventually.of_forall fun t => Finset.sum_nonneg fun i _ => sq_nonneg _
    · filter_upwards [eventually_ge_atTop 0] with t ht
      unfold dissipation
      have : 0 ≤ ∑ e, clrMobility η (k t e) * (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2 :=
        Finset.sum_nonneg fun e _ => mul_nonneg (clrMobility_nonneg η _ hη (hpos t ht e)) (sq_nonneg _)
      linarith
  · refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hD ?_ ?_
    · filter_upwards [eventually_ge_atTop 0] with t ht
      exact mul_nonneg (clrMobility_nonneg η _ hη (hpos t ht e)) (sq_nonneg _)
    · filter_upwards [eventually_ge_atTop 0] with t ht
      unfold dissipation
      have hsingle : clrMobility η (k t e) * (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2 ≤
          ∑ e, clrMobility η (k t e) * (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2 :=
        Finset.single_le_sum (f := fun e => clrMobility η (k t e) *
          (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2)
          (fun e _ => mul_nonneg (clrMobility_nonneg η _ hη (hpos t ht e)) (sq_nonneg _))
          (Finset.mem_univ e)
      have : 0 ≤ ∑ i, phaseGrad g (φ t) (k t) i ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
      linarith

/-! ### (6) Positivity discharged: hypotheses only on the initial couplings -/

/-- From positive initial couplings the joint flow keeps every coupling positive for all `t ≥ 0`
(`joint_coherence_ascent_on_interval`, `JointCoherenceAscentExtensions.lean`, applied on each window `[0,t]`). -/
theorem coupling_pos_of_initial (g : BondGraph n m) (η r : ℝ) (hη : 0 ≤ η) (hr : 0 < r)
    (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ) (h0 : ∀ e, 0 < k 0 e)
    (hφ : ∀ t, 0 ≤ t → ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ t, 0 ≤ t → ∀ e,
      HasDerivAt (fun s => k s e) (clrDrift η r (Real.cos (bondDiff g (φ t) e)) (k t e)) t) :
    ∀ t, 0 ≤ t → ∀ e, 0 < k t e := fun t ht e =>
  (joint_coherence_ascent_on_interval g η r t hη hr.ne' φ k h0 (fun s hs => hφ s hs.1)
    (fun s hs => hk s hs.1)).1 t ⟨ht, le_rfl⟩ e

/-- **Joint coherence convergence from initial data.** Along any global forward trajectory of the joint flow
(A_φ Kuramoto, identical frequencies; bulk A_K) with positive INITIAL couplings, `r > 0`, `η ≥ 0`: the couplings stay
positive, the free capital converges to a finite limit `L ≤ m·capBound r`, and the total dissipation is finite. -/
theorem joint_coherence_convergence (g : BondGraph n m) (η r : ℝ) (hη : 0 ≤ η) (hr : 0 < r)
    (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ) (h0 : ∀ e, 0 < k 0 e)
    (hφ : ∀ t, 0 ≤ t → ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ t, 0 ≤ t → ∀ e,
      HasDerivAt (fun s => k s e) (clrDrift η r (Real.cos (bondDiff g (φ t) e)) (k t e)) t) :
    (∀ t, 0 ≤ t → ∀ e, 0 < k t e) ∧
      (∃ L, Tendsto (fun t => freeCapital g r (φ t) (k t)) atTop (𝓝 L) ∧
        (∀ t, 0 ≤ t → freeCapital g r (φ t) (k t) ≤ L) ∧ L ≤ m * capBound r) ∧
      (∀ T, 0 ≤ T → ∫ s in (0:ℝ)..T, dissipation g η r (φ s) (k s) ≤
        m * capBound r - freeCapital g r (φ 0) (k 0)) ∧
      (∀ ε, 0 < ε → ∀ N, ∃ t, N ≤ t ∧ dissipation g η r (φ t) (k t) < ε) := by
  have hpos := coupling_pos_of_initial g η r hη hr φ k h0 hφ hk
  exact ⟨hpos, joint_capital_tendsto g η r hη hr φ k hpos hφ hk,
    joint_dissipation_integral_le g η r hη hr φ k hpos hφ hk,
    fun ε hε N => joint_dissipation_frequently_small g η r hη hr φ k hpos hφ hk ε hε N⟩

/-- Node records. -/
def node_freeCapital_le : NodeMeta :=
  { decl := ``freeCapital_le, rung := 0, kind := .proven, root := .rooted,
    title := "Free coherence capital Σk cosΔφ − ΣU(k) is bounded above over positive couplings: ≤ m·(r/4 + 1/r + 1 + 2/(rR₀(1))) (R₀<1; Turán ⇒ R₀(K)/K antitone)",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §4 Theorem L (long-time consequences of the joint form)" }

def node_joint_capital_tendsto : NodeMeta :=
  { decl := ``joint_capital_tendsto, rung := 0, kind := .proven, root := .rooted,
    title := "Joint coherence convergence: along a global joint A_φ + bulk A_K trajectory with positive couplings, the free capital converges to a finite limit",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §4 Theorem L (convergence; positivity hypothesis discharged by JointCoherenceAscentExtensions)" }

def node_joint_dissipation_integral_le : NodeMeta :=
  { decl := ``joint_dissipation_integral_le, rung := 0, kind := .proven, root := .rooted,
    title := "Finite total dissipation: ∫₀^T (‖∂H/∂φ‖² + Σ ηR₀(U′−cosΔφ)²) ≤ m·capBound r − 𝒞(0) for all T",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §4 Theorem L" }

def node_joint_dissipation_frequently_small : NodeMeta :=
  { decl := ``joint_dissipation_frequently_small, rung := 0, kind := .proven, root := .rooted,
    title := "liminf of the joint dissipation is 0: the trajectory returns arbitrarily close to the joint equilibrium condition infinitely often (unconditional)",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §4 Theorem L" }

def node_joint_coherence_convergence : NodeMeta :=
  { decl := ``joint_coherence_convergence, rung := 0, kind := .proven, root := .rooted,
    title := "JOINT COHERENCE CONVERGENCE: from positive initial couplings, the joint A_φ + bulk A_K flow keeps couplings positive, the free capital converges to a finite limit, total dissipation is finite, and liminf of the dissipation is 0",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §4 Theorem L (long-time form; global existence assumed, single-equilibrium convergence not claimed)" }

def node_barbalat : NodeMeta :=
  { decl := ``barbalat, rung := 0, kind := .proven, root := .mathematics,
    title := "Barbalat's lemma on [0,∞): nonnegative, uniformly continuous, bounded integrals ⇒ f → 0",
    paper := "Standard (Barbalat 1959); not in mathlib" }

def node_joint_dissipation_tendsto_zero : NodeMeta :=
  { decl := ``joint_dissipation_tendsto_zero, rung := 0, kind := .proven, root := .rooted,
    title := "Joint dissipation → 0 given uniform continuity along the trajectory: ‖∂H/∂φ‖² → 0 and each ηR₀(k)(U′−cosΔφ)² → 0 (approach to the equilibrium set, not to a point)",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §4 Theorem L (uniform continuity carried as hypothesis)" }

end

end JointCoherenceConvergence

end Foundation.Rung0
