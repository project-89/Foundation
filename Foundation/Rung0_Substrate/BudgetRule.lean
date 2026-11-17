/-
Rung 0 (substrate) — THE PRICE OF COUPLING AS A STATE: the bulk CLR under a conserved total (DESIGN 11.295).

The plain bulk CLR charges every bond the same chosen price: `K̇ = η[R₀(K)·c − 2K/r]`, `1/r` the coupling cost
(`CLR.lean`). `r` was never derived. This file is the exact part of the alternative in which the price is not chosen
but read off the lattice: every bond follows `K̇_e = η[R₀(K_e)·c_e − 2λK_e]` with ONE common `λ`, fixed at each
instant by the demand that a total over the bonds does not change. Two totals are treated.

A. THE SQUARE BUDGET `Σ K_e²` (the rule registered in DESIGN 11.295): `λ = Σ g_e K_e / (2 Σ K_e²)`, `g_e = R₀(K_e)c_e`.
   `sum_mul_sqDrift`, `sqPrice_unique`   the price conserves `Σ K²`, and no other price does.
   `sqDrift_eq_zero_iff`, `sq_rest_iff_plain_rest`   the rule rests exactly where every bond is at rest under the
       plain CLR with one common `r = 1/λ`: the budget rule has the plain rule's rest states and no others.
   `sqPrice_uniform`, `sqDrift_uniform`   at uniform coupling `k`: `λ = R₀(k)·ū/(2k)` (`ū` the mean alignment), and a
       bond's drift is `R₀(k)(c_e − ū)`. A uniform lattice does not drift as a whole.
   `sum_gain_mul_sqDrift`, `sq_budget_conserved`, `sq_budget_ascent`   along a trajectory `Σ K²` has derivative zero,
       and AT FROZEN ALIGNMENTS `Σ c_e log I₀(K_e)` has derivative `η Σ (drift_e)² ≥ 0`.
B. THE COST BUDGET `Σ W(K_e)`, `W′(k) = 2k/R₀(k)` (`W = clrCost 1`, the plain rule's own cost with `r = 1`):
   `μ = Σ k_e c_e / (2 Σ k_e²/R₀(k_e))`.
   `joint_dissipation_conserved`   general mobility and cost: with the price that conserves `Σ W`, the Kuramoto energy
       `H = −Σ k_e cos Δφ_e` ITSELF falls along the joint flow, `dH/dt = −Σ(∂H/∂φ)² − Σ m_e(μ w_e − c_e)²`, with the
       alignment moving with the phases (no frozen alignment, no timescale separation).
   `cost_budget_joint_descent`   the instance for the bulk CLR's mobility `η R₀(k)`.
   `costPrice_uniform_eq`   at uniform coupling the two prices are the same number.

C. WRITE, THEN RESCALE TO A FIXED LENGTH (the organism's key rule: keys.py, the Hebbian trace; dynamics.py).
   `write_then_rescale_sq`   a row that takes a write `ε·g` and is rescaled to length `L` holds `Σ K² = L²` exactly.
   `write_then_rescale_hasDerivAt`   to first order in `ε` its entries move by `sqDrift g K`: write-then-rescale IS
       the square-budget rule, with the write in the place of the gain. (For `g = y·x` this is the classical
       derivation of Oja's rule from normalised Hebbian learning, Oja 1982; no novelty is claimed.) Real entries; a
       complex row of `n` entries is a real row of `2n` with the same sum of squares and the same rule.
   `hebbian_sq_budget_joint_descent`   THE MATCHING: with a plain Hebbian gain (`cos Δφ`, constant mobility) the
       square budget is the total under which the energy falls jointly. Which total a price must hold is fixed by
       the gain's mobility: constant ↔ `Σ K²`, the CLR's `η R₀(K)` ↔ `Σ W(K)`.
D. THE COST BUDGET WITH NOISE (ensemble form; rides `ThermalJointCoherenceAscent.thermal_joint_dissipation`).
   `thermal_dissipation_conserved`, `thermal_cost_budget_ascent`   a finite phase alphabet whose law follows rates in
       detailed balance with the Gibbs law of the current couplings at temperature `T`, couplings driven by the
       ensemble alignment under the cost budget: `Σ W` is conserved and `⟨A⟩ + T·S` never falls (rate
       `T·σ + Σ η R₀(k)(μW′(k) − ⟨c⟩)²`). Reading (not a theorem here): a rest state has the Gibbs law and
       `⟨c_e⟩ = μ W′(k_e)` on every bond, which is the stationarity of `T·log Z_T(k)` on the surface of fixed total
       cost; that it is the maximum there is NOT proved.
The priced (fixed `r`) counterparts already in the library: `JointCoherenceAscent.joint_coherence_ascent` (CLR gain,
cost `clrCost r`), `ThermalJointCoherenceAscent.thermal_joint_coherence_ascent` and `thermal_joint_ascent_hebbian`
(Hebbian gain, cost `k²/r`).

HONEST SCOPE (do not round up).
- Part C's energy statement is for the Kuramoto bond model of `JointCoherenceAscent`. That the organism's key write
  is the coupling-gradient of the organism's own energy (complex amplitudes, Hermitian couplings) is NOT proved here.
- Neither rule gives `r` a value. The total (and the temperature) remain as states: the free number has moved from
  the price to the budget. The rest states are the plain rule's, one for each `r`; the budget picks which.
- For the SQUARE budget the joint statement of part B is NOT proved, and it is not true in general: at frozen phases
  the square-budget rule can RAISE `H` (two bonds, `k = (0.05, 1)`, `c = (0.5, 1)`: the coupling part of `dH/dt` is
  `+0.0044`; a numerical check, not Lean, foundation-scratch/budget_lean/two_bond_check.py). What it climbs at frozen
  alignments is `Σ c_e log I₀(K_e)`, which the phase flow does not descend.
- Parts A to C are deterministic. Part D has noise only in the ENSEMBLE form: a finite phase alphabet, and couplings
  driven by the ensemble alignment `⟨c⟩_q`, not by one noisy trajectory's `cos`. The lattice runs of 11.295 and 11.296
  are single trajectories on continuous phases with Langevin noise, a clip at zero and an Euler step; none of that is
  here. Positivity of the couplings and `Σ K² ≠ 0` are hypotheses.
- Nothing here says a uniform lattice is STABLE under either rule (whether the coupling gathers onto a few bonds).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.JointCoherenceAscent
import Foundation.Rung0_Substrate.ThermalJointCoherenceAscent

namespace Foundation.Rung0
open Foundation.Meta

namespace BudgetRule

noncomputable section

open JointCoherenceAscent

/-! ### A. The square budget: the price that holds `Σ K²` -/

variable {ι : Type*} [Fintype ι]

/-- The price of the square budget, `λ = Σ g_e K_e / (2 Σ K_e²)` (`g_e` the bond's gain, `R₀(K_e)·c_e` in the CLR). -/
def sqPrice (g K : ι → ℝ) : ℝ := (∑ e, g e * K e) / (2 * ∑ e, K e ^ 2)

/-- The drift of a bond under the square budget, `g_e − 2λK_e` (per unit learning rate). -/
def sqDrift (g K : ι → ℝ) (e : ι) : ℝ := g e - 2 * sqPrice g K * K e

/-- For any price `lam`: `Σ K_e (g_e − 2·lam·K_e) = Σ g_e K_e − 2·lam·Σ K_e²`. -/
theorem sum_mul_drift_at (g K : ι → ℝ) (lam : ℝ) :
    ∑ e, K e * (g e - 2 * lam * K e) = (∑ e, g e * K e) - 2 * lam * ∑ e, K e ^ 2 := by
  rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl fun e _ => by ring

/-- **The price conserves the square budget**: `Σ K_e · drift_e = 0`. -/
theorem sum_mul_sqDrift (g K : ι → ℝ) (hK : ∑ e, K e ^ 2 ≠ 0) : ∑ e, K e * sqDrift g K e = 0 := by
  unfold sqDrift
  rw [sum_mul_drift_at]
  unfold sqPrice
  field_simp
  ring

/-- **No other price conserves it**: a common price `lam` with `Σ K_e (g_e − 2·lam·K_e) = 0` is `sqPrice`. -/
theorem sqPrice_unique (g K : ι → ℝ) (hK : ∑ e, K e ^ 2 ≠ 0) (lam : ℝ)
    (h : ∑ e, K e * (g e - 2 * lam * K e) = 0) : lam = sqPrice g K := by
  rw [sum_mul_drift_at] at h
  unfold sqPrice
  rw [eq_div_iff (mul_ne_zero two_ne_zero hK)]
  linarith

/-- **Dissipation identity**: `Σ g_e · drift_e = Σ drift_e²`. -/
theorem sum_gain_mul_sqDrift (g K : ι → ℝ) (hK : ∑ e, K e ^ 2 ≠ 0) :
    ∑ e, g e * sqDrift g K e = ∑ e, sqDrift g K e ^ 2 := by
  have h0 := sum_mul_sqDrift g K hK
  have h1 : ∑ e, sqDrift g K e ^ 2 =
      ∑ e, g e * sqDrift g K e - 2 * sqPrice g K * ∑ e, K e * sqDrift g K e := by
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun e _ => ?_
    unfold sqDrift
    ring
  rw [h1, h0]
  ring

/-- **Rest under the square budget = one common price.** Every drift vanishes exactly when some single `lam` has
`g_e = 2·lam·K_e` on every bond. -/
theorem sqDrift_eq_zero_iff (g K : ι → ℝ) (hK : ∑ e, K e ^ 2 ≠ 0) :
    (∀ e, sqDrift g K e = 0) ↔ ∃ lam : ℝ, ∀ e, g e = 2 * lam * K e := by
  constructor
  · intro h
    exact ⟨sqPrice g K, fun e => by have := h e; unfold sqDrift at this; linarith⟩
  · rintro ⟨lam, hl⟩ e
    have hsum : ∑ e, K e * (g e - 2 * lam * K e) = 0 :=
      Finset.sum_eq_zero fun e _ => by rw [hl e]; ring
    have hp := sqPrice_unique g K hK lam hsum
    unfold sqDrift
    rw [← hp, hl e]
    ring

/-- The plain bulk CLR at `r = 1/lam` is the rule with price `lam` (true for every `lam`, in Lean's `1/0 = 0`). -/
theorem clrDrift_one_div (η lam c K : ℝ) :
    clrDrift η (1 / lam) c K = η * (c * Bessel.R0 K - 2 * lam * K) := by
  unfold clrDrift
  rw [one_div, div_inv_eq_mul]
  ring

/-- **The square-budget CLR rests exactly on the plain CLR's rest states.** With gains `c_e R₀(K_e)`: every bond is at
rest under the budget rule iff there is ONE `lam` such that every bond is at rest under the plain bulk CLR with
`r = 1/lam`. -/
theorem sq_rest_iff_plain_rest (c K : ι → ℝ) (hK : ∑ e, K e ^ 2 ≠ 0) :
    (∀ e, sqDrift (fun e => c e * Bessel.R0 (K e)) K e = 0) ↔
      ∃ lam : ℝ, ∀ e, clrDrift 1 (1 / lam) (c e) (K e) = 0 := by
  rw [sqDrift_eq_zero_iff _ K hK]
  refine exists_congr fun lam => forall_congr' fun e => ?_
  rw [clrDrift_one_div]
  constructor
  · intro h; rw [h]; ring
  · intro h; linarith

/-- **The price at uniform coupling**: with every `K_e = k ≠ 0` and gains `ρ·c_e`, `λ = ρ·ū / (2k)`, `ū` the mean of
the `c_e`. (For the CLR `ρ = R₀(k)`, so the `r` read off the state is `1/λ = 2k / (R₀(k)·ū)`.) -/
theorem sqPrice_uniform [Nonempty ι] (c : ι → ℝ) (k ρ : ℝ) (hk : k ≠ 0) :
    sqPrice (fun e => ρ * c e) (fun _ => k) = ρ * ((∑ e, c e) / Fintype.card ι) / (2 * k) := by
  have hN : (Fintype.card ι : ℝ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  have h1 : ∑ e, ρ * c e * k = ρ * k * ∑ e, c e := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun e _ => by ring
  have h2 : ∑ _e : ι, k ^ 2 = Fintype.card ι * k ^ 2 := by
    rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  unfold sqPrice
  rw [h1, h2]
  field_simp

/-- **A uniform lattice does not drift as a whole**: at uniform coupling a bond's drift is `ρ(c_e − ū)`. -/
theorem sqDrift_uniform [Nonempty ι] (c : ι → ℝ) (k ρ : ℝ) (hk : k ≠ 0) (e : ι) :
    sqDrift (fun e => ρ * c e) (fun _ => k) e = ρ * (c e - (∑ e, c e) / Fintype.card ι) := by
  unfold sqDrift
  rw [sqPrice_uniform c k ρ hk]
  field_simp

/-- **`Σ K²` is conserved along the square-budget flow.** If every coupling moves at `η · sqDrift`, the total
`Σ K_e²` has derivative zero. The gains `g` are whatever they are at the instant `t` (alignments may be moving). -/
theorem sq_budget_conserved (K : ℝ → ι → ℝ) (g : ι → ℝ) (η t : ℝ) (hK : ∑ e, K t e ^ 2 ≠ 0)
    (hk : ∀ e, HasDerivAt (fun s => K s e) (η * sqDrift g (K t) e) t) :
    HasDerivAt (fun s => ∑ e, K s e ^ 2) 0 t := by
  have hsq : ∀ e, HasDerivAt (fun s => K s e ^ 2) (2 * K t e * (η * sqDrift g (K t) e)) t := by
    intro e
    have h := (hk e).mul (hk e)
    convert h using 1
    · funext s
      simp [pow_two]
    · ring
  have h2 : HasDerivAt (fun s => ∑ e, K s e ^ 2) (∑ e, 2 * K t e * (η * sqDrift g (K t) e)) t := by
    have := HasDerivAt.sum (u := Finset.univ) (fun e _ => hsq e)
    convert this using 1
    funext s
    simp
  refine h2.congr_deriv ?_
  have h0 := sum_mul_sqDrift g (K t) hK
  have h3 : ∑ e, 2 * K t e * (η * sqDrift g (K t) e) = 2 * η * ∑ e, K t e * sqDrift g (K t) e := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun e _ => by ring
  rw [h3, h0]
  ring

/-- **At frozen alignments the square-budget CLR climbs `Σ c_e log I₀(K_e)`**, at the rate `η Σ drift_e²`. The `c_e`
are constants here: with moving phases this function is not a Lyapunov function of the joint flow (see the header). -/
theorem sq_budget_ascent (K : ℝ → ι → ℝ) (c : ι → ℝ) (η t : ℝ) (hK : ∑ e, K t e ^ 2 ≠ 0)
    (hk : ∀ e, HasDerivAt (fun s => K s e)
      (η * sqDrift (fun e => c e * Bessel.R0 (K t e)) (K t) e) t) :
    HasDerivAt (fun s => ∑ e, c e * Real.log (Bessel.I0 (K s e)))
      (η * ∑ e, sqDrift (fun e => c e * Bessel.R0 (K t e)) (K t) e ^ 2) t := by
  set D : ι → ℝ := sqDrift (fun e => c e * Bessel.R0 (K t e)) (K t) with hD
  have hterm : ∀ e, HasDerivAt (fun s => c e * Real.log (Bessel.I0 (K s e)))
      (c e * (Bessel.R0 (K t e) * (η * D e))) t := by
    intro e
    have h1 := (Bessel.hasDerivAt_log_I0 (K t e)).comp t (hk e)
    exact h1.const_mul (c e)
  have h2 : HasDerivAt (fun s => ∑ e, c e * Real.log (Bessel.I0 (K s e)))
      (∑ e, c e * (Bessel.R0 (K t e) * (η * D e))) t := by
    have := HasDerivAt.sum (u := Finset.univ) (fun e _ => hterm e)
    convert this using 1
    funext s
    simp
  refine h2.congr_deriv ?_
  have h0 := sum_gain_mul_sqDrift (fun e => c e * Bessel.R0 (K t e)) (K t) hK
  rw [← h0, Finset.mul_sum]
  exact Finset.sum_congr rfl fun e _ => by ring

/-! ### B. The cost budget: the price that holds `Σ W(k_e)`, and the joint descent of the energy -/

variable {n m : ℕ}

/-- **Joint dissipation under a conserved total cost (general mobility).** Phases follow the Kuramoto flow; each
coupling follows `k̇_e = −m_e (μ·w(k_e) − cos Δφ_e)` with ONE price `μ`, and `μ` is such that the total `Σ_e W(k_e)`
(`W′ = w`) is not changing (`hμ`). Then `Σ W` has derivative zero and the energy `H = −Σ k_e cos Δφ_e` itself has
derivative `−Σ_i (∂H/∂φ_i)² − Σ_e m_e (μ·w(k_e) − cos Δφ_e)²`. The alignment moves with the phases. -/
theorem joint_dissipation_conserved (g : BondGraph n m) (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ)
    (W w mob : ℝ → ℝ) (μ t : ℝ)
    (hφ : ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e)
      (-(mob (k t e)) * (μ * w (k t e) - Real.cos (bondDiff g (φ t) e))) t)
    (hW : ∀ e, HasDerivAt W (w (k t e)) (k t e))
    (hμ : ∑ e, w (k t e) * (-(mob (k t e)) * (μ * w (k t e) - Real.cos (bondDiff g (φ t) e))) = 0) :
    HasDerivAt (fun s => ∑ e, W (k s e)) 0 t ∧
      HasDerivAt (fun s => energy g (φ s) (k s))
        (-(∑ i, phaseGrad g (φ t) (k t) i ^ 2) -
          ∑ e, mob (k t e) * (μ * w (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2) t := by
  have hW0 : HasDerivAt (fun s => ∑ e, W (k s e)) 0 t := by
    have := HasDerivAt.sum (u := Finset.univ) (fun e _ => (hW e).comp t (hk e))
    rw [hμ] at this
    convert this using 1
    funext s
    simp
  have hG : HasDerivAt (fun s => energy g (φ s) (k s) + ∑ e, μ * W (k s e))
      (-(∑ i, phaseGrad g (φ t) (k t) i ^ 2) -
        ∑ e, mob (k t e) * (μ * w (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2) t :=
    joint_dissipation g φ k (fun x => μ * W x) (fun x => μ * w x) mob t hφ hk
      (fun e => (hW e).const_mul μ)
  refine ⟨hW0, ?_⟩
  have h := hG.sub (hW0.const_mul μ)
  convert h using 1
  · funext s
    simp [Finset.mul_sum]
  · ring

/-- The rule with price `μ`, `η[R₀(k)·c − 2μk]`, in mobility form: `−ηR₀(k)·(μ·W′(k) − c)` with `W′ = clrCostSlope 1`
(`k > 0`). -/
theorem priced_rule_eq_mobility_form (η μ c k : ℝ) (hk : 0 < k) :
    η * (Bessel.R0 k * c - 2 * μ * k) = -(clrMobility η k) * (μ * clrCostSlope 1 k - c) := by
  have hR : Bessel.R0 k ≠ 0 := (div_pos (Bessel.I1_pos k hk) (Bessel.I0_pos k)).ne'
  unfold clrMobility clrCostSlope
  field_simp
  ring

/-- **THE COST-BUDGET CLR LOWERS THE ENERGY, PHASES MOVING.** Phases follow the spine's A_φ (Kuramoto, identical
frequencies); every coupling follows `k̇_e = η[R₀(k_e) cos Δφ_e − 2μ k_e]` with one price `μ` that satisfies the price
equation `Σ k_e cos Δφ_e = 2μ Σ k_e²/R₀(k_e)` at the instant `t`. Then, with positive couplings and `η ≥ 0`:
the total cost `Σ clrCost 1 (k_e)` has derivative zero, and the Kuramoto energy `H = −Σ k_e cos Δφ_e` has derivative
`−Σ_i (∂H/∂φ_i)² − Σ_e η R₀(k_e)(μ·W′(k_e) − cos Δφ_e)² ≤ 0`. -/
theorem cost_budget_joint_descent (g : BondGraph n m) (η μ : ℝ) (hη : 0 ≤ η)
    (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (hpos : ∀ e, 0 < k t e)
    (hφ : ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e)
      (η * (Bessel.R0 (k t e) * Real.cos (bondDiff g (φ t) e) - 2 * μ * k t e)) t)
    (hμ : ∑ e, k t e * Real.cos (bondDiff g (φ t) e) = 2 * μ * ∑ e, k t e ^ 2 / Bessel.R0 (k t e)) :
    HasDerivAt (fun s => ∑ e, clrCost 1 (k s e)) 0 t ∧
      HasDerivAt (fun s => energy g (φ s) (k s))
        (-(∑ i, phaseGrad g (φ t) (k t) i ^ 2) -
          ∑ e, clrMobility η (k t e) *
            (μ * clrCostSlope 1 (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2) t ∧
      deriv (fun s => energy g (φ s) (k s)) t ≤ 0 := by
  have hk' : ∀ e, HasDerivAt (fun s => k s e)
      (-(clrMobility η (k t e)) * (μ * clrCostSlope 1 (k t e) - Real.cos (bondDiff g (φ t) e))) t := by
    intro e
    rw [← priced_rule_eq_mobility_form η μ _ _ (hpos e)]
    exact hk e
  have hterm : ∀ e, clrCostSlope 1 (k t e) *
      (-(clrMobility η (k t e)) * (μ * clrCostSlope 1 (k t e) - Real.cos (bondDiff g (φ t) e))) =
      2 * η * (k t e * Real.cos (bondDiff g (φ t) e)) -
        4 * η * μ * (k t e ^ 2 / Bessel.R0 (k t e)) := by
    intro e
    have hR : Bessel.R0 (k t e) ≠ 0 :=
      (div_pos (Bessel.I1_pos (k t e) (hpos e)) (Bessel.I0_pos (k t e))).ne'
    unfold clrMobility clrCostSlope
    field_simp
    ring
  have hsum : ∑ e, clrCostSlope 1 (k t e) *
      (-(clrMobility η (k t e)) * (μ * clrCostSlope 1 (k t e) - Real.cos (bondDiff g (φ t) e))) = 0 := by
    rw [Finset.sum_congr rfl fun e _ => hterm e, Finset.sum_sub_distrib, ← Finset.mul_sum,
      ← Finset.mul_sum, hμ]
    ring
  obtain ⟨hW0, hE⟩ := joint_dissipation_conserved g φ k (clrCost 1) (clrCostSlope 1) (clrMobility η) μ t
    hφ hk' (fun e => clrCost_hasDerivAt 1 (k t e) (hpos e)) hsum
  refine ⟨hW0, hE, ?_⟩
  rw [hE.deriv]
  have h1 : 0 ≤ ∑ i, phaseGrad g (φ t) (k t) i ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
  have h2 : 0 ≤ ∑ e, clrMobility η (k t e) *
      (μ * clrCostSlope 1 (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2 :=
    Finset.sum_nonneg fun e _ => mul_nonneg (clrMobility_nonneg η _ hη (hpos e)) (sq_nonneg _)
  linarith

/-- **At uniform coupling the two prices are one number**: the square-budget price `R₀(k)·ū/(2k)` solves the cost
budget's price equation `Σ k·c_e = 2μ Σ k²/R₀(k)`. The two rules differ only through the spread of the couplings. -/
theorem costPrice_uniform_eq [Nonempty ι] (c : ι → ℝ) (k : ℝ) (hk : 0 < k) :
    ∑ e, k * c e =
      2 * sqPrice (fun e => Bessel.R0 k * c e) (fun _ => k) * ∑ _e : ι, k ^ 2 / Bessel.R0 k := by
  have hR : Bessel.R0 k ≠ 0 := (div_pos (Bessel.I1_pos k hk) (Bessel.I0_pos k)).ne'
  have hN : (Fintype.card ι : ℝ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  rw [sqPrice_uniform c k (Bessel.R0 k) hk.ne', Finset.sum_const, Finset.card_univ, nsmul_eq_mul,
    ← Finset.mul_sum]
  field_simp

/-! ### C. Write, then rescale to a fixed length (the organism's key rule) is the square budget -/

/-- **A write followed by a rescale to the fixed length `L` holds `Σ K²` exactly**, at every write size `ε`. -/
theorem write_then_rescale_sq (g K : ι → ℝ) (L ε : ℝ) (hS : ∑ i, (K i + ε * g i) ^ 2 ≠ 0) :
    ∑ e, (L * (K e + ε * g e) / Real.sqrt (∑ i, (K i + ε * g i) ^ 2)) ^ 2 = L ^ 2 := by
  have hS0 : 0 ≤ ∑ i, (K i + ε * g i) ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
  have h : ∀ e, (L * (K e + ε * g e) / Real.sqrt (∑ i, (K i + ε * g i) ^ 2)) ^ 2 =
      L ^ 2 / (∑ i, (K i + ε * g i) ^ 2) * (K e + ε * g e) ^ 2 := by
    intro e
    rw [div_pow, Real.sq_sqrt hS0, mul_pow]
    ring
  rw [Finset.sum_congr rfl fun e _ => h e, ← Finset.mul_sum]
  field_simp

/-- **To first order in the write size, write-then-rescale IS the square-budget rule.** A row `K` of length `L`
(`Σ K² = L²`, `L > 0`) receives the write `ε·g` and is rescaled to length `L`: the derivative of entry `e` in `ε` at
`ε = 0` is `sqDrift g K e = g_e − 2λK_e`, `λ = Σ g K / (2 Σ K²)`. So every statement of part A holds for such a row
with the write in the place of the gain: its price is forced, and (`sqDrift_eq_zero_iff`) it is at rest exactly when
what is written is a multiple of the row itself. -/
theorem write_then_rescale_hasDerivAt (g K : ι → ℝ) (L : ℝ) (hL : 0 < L) (hK : ∑ i, K i ^ 2 = L ^ 2) (e : ι) :
    HasDerivAt (fun ε : ℝ => L * (K e + ε * g e) / Real.sqrt (∑ i, (K i + ε * g i) ^ 2))
      (sqDrift g K e) 0 := by
  have hlin : ∀ i, HasDerivAt (fun ε : ℝ => K i + ε * g i) (g i) 0 := by
    intro i
    have h := ((hasDerivAt_id' (0 : ℝ)).mul_const (g i)).const_add (K i)
    exact h.congr_deriv (one_mul _)
  have hsq : ∀ i, HasDerivAt (fun ε : ℝ => (K i + ε * g i) ^ 2) (2 * K i * g i) 0 := by
    intro i
    have h := (hlin i).mul (hlin i)
    convert h using 1
    · funext ε
      simp [pow_two]
    · ring
  have hS : HasDerivAt (fun ε : ℝ => ∑ i, (K i + ε * g i) ^ 2) (∑ i, 2 * K i * g i) 0 := by
    have := HasDerivAt.sum (u := Finset.univ) (fun i _ => hsq i)
    convert this using 1
    funext ε
    simp
  have hsum : ∑ i, 2 * K i * g i = 2 * ∑ i, g i * K i := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by ring
  have hne : ∑ i, (K i + (0 : ℝ) * g i) ^ 2 ≠ 0 := by
    simp only [zero_mul, add_zero]
    rw [hK]
    exact pow_ne_zero 2 hL.ne'
  have hne' : Real.sqrt (∑ i, (K i + (0 : ℝ) * g i) ^ 2) ≠ 0 := by
    simp only [zero_mul, add_zero]
    rw [hK, Real.sqrt_sq hL.le]
    exact hL.ne'
  have hd : HasDerivAt (fun ε : ℝ => Real.sqrt (∑ i, (K i + ε * g i) ^ 2)) ((∑ i, g i * K i) / L) 0 := by
    have h := hS.sqrt hne
    refine h.congr_deriv ?_
    simp only [zero_mul, add_zero]
    rw [hK, Real.sqrt_sq hL.le, hsum]
    exact mul_div_mul_left _ _ two_ne_zero
  have hn : HasDerivAt (fun ε : ℝ => L * (K e + ε * g e)) (L * g e) 0 := (hlin e).const_mul L
  have hq := hn.div hd hne'
  refine hq.congr_deriv ?_
  simp only [zero_mul, add_zero]
  rw [hK, Real.sqrt_sq hL.le]
  unfold sqDrift sqPrice
  rw [hK]
  field_simp

/-- **A plain Hebbian gain is MATCHED by the square budget.** Phases follow the Kuramoto flow; every coupling follows
`k̇_e = η[cos Δφ_e − 2μ k_e]` (the gain is the alignment itself, with no Bessel factor: constant mobility) with one
price `μ` satisfying `Σ k_e cos Δφ_e = 2μ Σ k_e²`. Then `Σ k_e²` has derivative zero and the Kuramoto energy has
derivative `−Σ_i (∂H/∂φ_i)² − Σ_e η(2μ k_e − cos Δφ_e)² ≤ 0` (`η ≥ 0`). The total that a price must hold for the energy
to fall is fixed by the gain's mobility: constant mobility ↔ `Σ K²`; the CLR's `η R₀(K)` ↔ `Σ W(K)` (part B). -/
theorem hebbian_sq_budget_joint_descent (g : BondGraph n m) (η μ : ℝ) (hη : 0 ≤ η)
    (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (hφ : ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e)
      (η * (Real.cos (bondDiff g (φ t) e) - 2 * μ * k t e)) t)
    (hμ : ∑ e, k t e * Real.cos (bondDiff g (φ t) e) = 2 * μ * ∑ e, k t e ^ 2) :
    HasDerivAt (fun s => ∑ e, k s e ^ 2) 0 t ∧
      HasDerivAt (fun s => energy g (φ s) (k s))
        (-(∑ i, phaseGrad g (φ t) (k t) i ^ 2) -
          ∑ e, η * (μ * (2 * k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2) t ∧
      deriv (fun s => energy g (φ s) (k s)) t ≤ 0 := by
  have hk' : ∀ e, HasDerivAt (fun s => k s e)
      (-η * (μ * (2 * k t e) - Real.cos (bondDiff g (φ t) e))) t :=
    fun e => (hk e).congr_deriv (by ring)
  have hW : ∀ e, HasDerivAt (fun x : ℝ => x ^ 2) (2 * k t e) (k t e) := by
    intro e
    simpa using hasDerivAt_pow 2 (k t e)
  have hterm : ∀ e, 2 * k t e * (-η * (μ * (2 * k t e) - Real.cos (bondDiff g (φ t) e))) =
      2 * η * (k t e * Real.cos (bondDiff g (φ t) e)) - 4 * η * μ * k t e ^ 2 := fun e => by ring
  have hsum : ∑ e, 2 * k t e * (-η * (μ * (2 * k t e) - Real.cos (bondDiff g (φ t) e))) = 0 := by
    rw [Finset.sum_congr rfl fun e _ => hterm e, Finset.sum_sub_distrib, ← Finset.mul_sum,
      ← Finset.mul_sum, hμ]
    ring
  obtain ⟨hW0, hE⟩ : HasDerivAt (fun s => ∑ e, k s e ^ 2) 0 t ∧
      HasDerivAt (fun s => energy g (φ s) (k s))
        (-(∑ i, phaseGrad g (φ t) (k t) i ^ 2) -
          ∑ e, η * (μ * (2 * k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2) t :=
    joint_dissipation_conserved g φ k (fun x => x ^ 2) (fun x => 2 * x) (fun _ => η) μ t hφ hk' hW hsum
  refine ⟨hW0, hE, ?_⟩
  rw [hE.deriv]
  have h1 : 0 ≤ ∑ i, phaseGrad g (φ t) (k t) i ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
  have h2 : 0 ≤ ∑ e, η * (μ * (2 * k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2 :=
    Finset.sum_nonneg fun e _ => mul_nonneg hη (sq_nonneg _)
  linarith

/-! ### D. The cost budget with noise (ensemble form) -/

section Thermal

open ThermalJointCoherenceAscent FiniteMarkovThermodynamics

variable {Ω : Type*} [Fintype Ω] [Nonempty Ω] [DecidableEq Ω]

/-- **Thermal joint dissipation under a conserved total cost (general mobility).** Noisy phases: a finite phase
alphabet whose law follows the master equation of rates in detailed balance with the Gibbs law of the CURRENT
couplings, temperature `T`. Couplings: `k̇_e = −m_e (μ·w(k_e) − ⟨c_e⟩_q)` with one price `μ` that keeps `Σ W(k_e)`
(`W′ = w`) from changing. Then `Σ W` has derivative zero and `⟨A_k⟩_q + T·S[q]` (the thermal capital with no cost
term) has derivative `T·σ(q) + Σ_e m_e (μ·w(k_e) − ⟨c_e⟩_q)²`. -/
theorem thermal_dissipation_conserved (T : ℝ) (hT : T ≠ 0) (c : Ω → Fin m → ℝ) (W w mob : ℝ → ℝ) (μ : ℝ)
    (q : ℝ → Ω → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (rates : StrictFiniteMarkovRates Ω) (p : StrictProbabilityDistribution Ω)
    (hbal : rates.DetailedBalance (gibbs T c (k t)))
    (hvalue : ∀ ω, q t ω = p.probability ω)
    (hq : ∀ ω, HasDerivAt (fun s => q s ω) (rates.probabilityVelocity p ω) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e)
      (-(mob (k t e)) * (μ * w (k t e) - meanAlign c p.probability e)) t)
    (hW : ∀ e, HasDerivAt W (w (k t e)) (k t e))
    (hμ : ∑ e, w (k t e) * (-(mob (k t e)) * (μ * w (k t e) - meanAlign c p.probability e)) = 0) :
    HasDerivAt (fun s => ∑ e, W (k s e)) 0 t ∧
      HasDerivAt (fun s => thermalCapital T (fun _ => 0) c (q s) (k s))
        (T * rates.entropyProduction p +
          ∑ e, mob (k t e) * (μ * w (k t e) - meanAlign c p.probability e) ^ 2) t := by
  have hW0 : HasDerivAt (fun s => ∑ e, W (k s e)) 0 t := by
    have := HasDerivAt.sum (u := Finset.univ) (fun e _ => (hW e).comp t (hk e))
    rw [hμ] at this
    convert this using 1
    funext s
    simp
  have hD : HasDerivAt (fun s => thermalCapital T (fun x => μ * W x) c (q s) (k s))
      (T * rates.entropyProduction p +
        ∑ e, mob (k t e) * (μ * w (k t e) - meanAlign c p.probability e) ^ 2) t :=
    thermal_joint_dissipation T hT c (fun x => μ * W x) (fun x => μ * w x) mob q k t rates p hbal hvalue hq hk
      (fun e => (hW e).const_mul μ)
  refine ⟨hW0, ?_⟩
  have h := hD.add (hW0.const_mul μ)
  convert h using 1
  · funext s
    unfold thermalCapital
    simp [Finset.mul_sum]
  · ring

/-- **THE COST-BUDGET CLR WITH NOISE: ALIGNMENT PLUS `T`·ENTROPY NEVER FALLS.** Noisy phases as above, `T > 0`; every
coupling follows `k̇_e = η[R₀(k_e)⟨c_e⟩_q − 2μ k_e]`, driven by the ENSEMBLE alignment, with one price `μ` satisfying
`Σ k_e ⟨c_e⟩_q = 2μ Σ k_e²/R₀(k_e)`. With positive couplings and `η ≥ 0`: `Σ clrCost 1 (k_e)` has derivative zero and
`⟨A_k⟩_q + T·S[q]` has derivative `T·σ(q) + Σ_e η R₀(k_e)(μ·W′(k_e) − ⟨c_e⟩_q)² ≥ 0`. -/
theorem thermal_cost_budget_ascent (η μ T : ℝ) (hη : 0 ≤ η) (hT : 0 < T)
    (c : Ω → Fin m → ℝ) (q : ℝ → Ω → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (rates : StrictFiniteMarkovRates Ω) (p : StrictProbabilityDistribution Ω)
    (hbal : rates.DetailedBalance (gibbs T c (k t)))
    (hvalue : ∀ ω, q t ω = p.probability ω)
    (hq : ∀ ω, HasDerivAt (fun s => q s ω) (rates.probabilityVelocity p ω) t)
    (hpos : ∀ e, 0 < k t e)
    (hk : ∀ e, HasDerivAt (fun s => k s e)
      (η * (Bessel.R0 (k t e) * meanAlign c p.probability e - 2 * μ * k t e)) t)
    (hμ : ∑ e, k t e * meanAlign c p.probability e = 2 * μ * ∑ e, k t e ^ 2 / Bessel.R0 (k t e)) :
    HasDerivAt (fun s => ∑ e, clrCost 1 (k s e)) 0 t ∧
      HasDerivAt (fun s => thermalCapital T (fun _ => 0) c (q s) (k s))
        (T * rates.entropyProduction p +
          ∑ e, clrMobility η (k t e) *
            (μ * clrCostSlope 1 (k t e) - meanAlign c p.probability e) ^ 2) t ∧
      0 ≤ deriv (fun s => thermalCapital T (fun _ => 0) c (q s) (k s)) t := by
  have hk' : ∀ e, HasDerivAt (fun s => k s e)
      (-(clrMobility η (k t e)) * (μ * clrCostSlope 1 (k t e) - meanAlign c p.probability e)) t := by
    intro e
    rw [← priced_rule_eq_mobility_form η μ _ _ (hpos e)]
    exact hk e
  have hterm : ∀ e, clrCostSlope 1 (k t e) *
      (-(clrMobility η (k t e)) * (μ * clrCostSlope 1 (k t e) - meanAlign c p.probability e)) =
      2 * η * (k t e * meanAlign c p.probability e) -
        4 * η * μ * (k t e ^ 2 / Bessel.R0 (k t e)) := by
    intro e
    have hR : Bessel.R0 (k t e) ≠ 0 :=
      (div_pos (Bessel.I1_pos (k t e) (hpos e)) (Bessel.I0_pos (k t e))).ne'
    unfold clrMobility clrCostSlope
    field_simp
    ring
  have hsum : ∑ e, clrCostSlope 1 (k t e) *
      (-(clrMobility η (k t e)) * (μ * clrCostSlope 1 (k t e) - meanAlign c p.probability e)) = 0 := by
    rw [Finset.sum_congr rfl fun e _ => hterm e, Finset.sum_sub_distrib, ← Finset.mul_sum,
      ← Finset.mul_sum, hμ]
    ring
  obtain ⟨hW0, hE⟩ := thermal_dissipation_conserved T hT.ne' c (clrCost 1) (clrCostSlope 1) (clrMobility η) μ
    q k t rates p hbal hvalue hq hk' (fun e => clrCost_hasDerivAt 1 (k t e) (hpos e)) hsum
  refine ⟨hW0, hE, ?_⟩
  rw [hE.deriv]
  have h1 : 0 ≤ T * rates.entropyProduction p := mul_nonneg hT.le (rates.entropyProduction_nonnegative p)
  have h2 : 0 ≤ ∑ e, clrMobility η (k t e) *
      (μ * clrCostSlope 1 (k t e) - meanAlign c p.probability e) ^ 2 :=
    Finset.sum_nonneg fun e _ => mul_nonneg (clrMobility_nonneg η _ hη (hpos e)) (sq_nonneg _)
  linarith

end Thermal

def node_sq_rest_iff_plain_rest : NodeMeta :=
  { decl := ``sq_rest_iff_plain_rest, rung := 0, kind := .proven, root := .rooted,
    title := "SQUARE-BUDGET CLR (price λ = Σ R₀cK / 2ΣK², holds ΣK²): rests exactly where every bond rests under the plain bulk CLR with ONE common r = 1/λ (the budget picks which plain rest state; r is not given a value)",
    paper := "this file (BudgetRule.lean); DESIGN 11.295" }

def node_sq_budget_conserved : NodeMeta :=
  { decl := ``sq_budget_conserved, rung := 0, kind := .proven, root := .rooted,
    title := "Square-budget CLR: ΣK² has derivative zero along the flow (the price is forced: sqPrice_unique); at uniform coupling λ = R₀(k)ū/(2k) and a bond drifts by R₀(k)(c − ū)",
    paper := "this file (BudgetRule.lean); DESIGN 11.295" }

def node_sq_budget_ascent : NodeMeta :=
  { decl := ``sq_budget_ascent, rung := 0, kind := .proven, root := .rooted,
    title := "Square-budget CLR at FROZEN alignments climbs Σ c·log I₀(K) at rate η Σ drift² (not a Lyapunov function of the joint flow: with moving phases the energy can rise under this rule — numerical, not Lean)",
    paper := "this file (BudgetRule.lean); DESIGN 11.295" }

def node_joint_dissipation_conserved : NodeMeta :=
  { decl := ``joint_dissipation_conserved, rung := 0, kind := .proven, root := .rooted,
    title := "Joint dissipation under a conserved total cost: one price μ holding ΣW(k) ⇒ dH/dt = −‖∂H/∂φ‖² − Σ m(μW′ − c)² for the Kuramoto energy itself (living alignment, general mobility)",
    paper := "this file (BudgetRule.lean); rides JointCoherenceAscent.joint_dissipation" }

def node_cost_budget_joint_descent : NodeMeta :=
  { decl := ``cost_budget_joint_descent, rung := 0, kind := .proven, root := .rooted,
    title := "COST-BUDGET CLR: k̇ = η[R₀(k)c − 2μk] with μ = Σkc / 2Σ(k²/R₀) conserves Σ clrCost 1 (k) and lowers H = −Σ k cos Δφ jointly with the phases (deterministic; positive couplings; the budget stays a free number)",
    paper := "this file (BudgetRule.lean); DESIGN 11.295" }

def node_write_then_rescale_hasDerivAt : NodeMeta :=
  { decl := ``write_then_rescale_hasDerivAt, rung := 0, kind := .proven, root := .rooted,
    title := "WRITE-THEN-RESCALE = SQUARE BUDGET: a row of fixed length L that takes a write ε·g and is rescaled moves, to first order in ε, by g − 2λK with λ = Σ gK / 2ΣK² (the organism's key rule, real entries; holds ΣK² exactly at every ε: write_then_rescale_sq)",
    paper := "this file (BudgetRule.lean); organism keys.py (the Hebbian trace) + dynamics.py; DESIGN 11.295" }

def node_hebbian_sq_budget_joint_descent : NodeMeta :=
  { decl := ``hebbian_sq_budget_joint_descent, rung := 0, kind := .proven, root := .rooted,
    title := "MATCHED PAIRS: a plain Hebbian gain (constant mobility) under the square budget ΣK² lowers the Kuramoto energy jointly with the phases; the CLR's Bessel mobility needs the cost budget ΣW instead (the total a price must hold is fixed by the gain's mobility)",
    paper := "this file (BudgetRule.lean); rides joint_dissipation_conserved; DESIGN 11.295, 11.296" }

def node_thermal_cost_budget_ascent : NodeMeta :=
  { decl := ``thermal_cost_budget_ascent, rung := 0, kind := .proven, root := .rooted,
    title := "COST-BUDGET CLR WITH NOISE (ensemble form, finite phase alphabet, detailed balance): Σ clrCost 1 (k) conserved and ⟨A⟩ + T·S non-decreasing, rate T·σ + Σ ηR₀(μW′ − ⟨c⟩)²; rest states are stationary points of T·log Z on the fixed-cost surface (reading; maximum not proved)",
    paper := "this file (BudgetRule.lean); rides ThermalJointCoherenceAscent.thermal_joint_dissipation; DESIGN 11.296" }

end

end BudgetRule

end Foundation.Rung0

