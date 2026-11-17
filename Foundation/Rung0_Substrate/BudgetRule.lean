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

HONEST SCOPE (do not round up).
- Neither rule gives `r` a value. The total (and the temperature) remain as states: the free number has moved from
  the price to the budget. The rest states are the plain rule's, one for each `r`; the budget picks which.
- For the SQUARE budget the joint statement of part B is NOT proved, and it is not true in general: at frozen phases
  the square-budget rule can RAISE `H` (two bonds, `k = (0.05, 1)`, `c = (0.5, 1)`: the coupling part of `dH/dt` is
  `+0.0044`; a numerical check, not Lean, foundation-scratch/budget_lean/two_bond_check.py). What it climbs at frozen
  alignments is `Σ c_e log I₀(K_e)`, which the phase flow does not descend.
- Deterministic flow only (no noise); positivity of the couplings and `Σ K² ≠ 0` are hypotheses; the lattice run of
  11.295 adds noise, a clip at zero and an Euler step, none of which is here.
- Nothing here says a uniform lattice is STABLE under either rule (whether the coupling gathers onto a few bonds).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.JointCoherenceAscent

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

end

end BudgetRule

end Foundation.Rung0
