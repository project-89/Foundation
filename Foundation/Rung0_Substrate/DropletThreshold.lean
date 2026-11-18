/-
Rung 0 (substrate) — WHEN A HELD TOTAL CAN FORM A DROPLET: the size law of the threshold (DESIGN 11.306, addendum).

DESIGN 11.306: under the Hebbian square budget (`BudgetRule.lean`) a whole lattice above its edge turns into a body
and a sea of weak bonds, and the temperature at which it does so falls with the lattice's side. One explanation the
runs did not exclude is an equilibrium one, known for any conserved quantity: in a finite box an excess over what
the uniform state can hold may be spread out (cost quadratic in the excess per site) or gathered into one droplet
(cost of its boundary), and the droplet pays only above an excess that shrinks with the box (Biskup, Chayes and
Kotecký, Europhys. Lett. 60, 2002; no novelty is claimed). This file is the algebra of that trade in two dimensions.

  `profile_le`           `s(2 − s²) ≤ (4/3)√(2/3)` for `s ≥ 0`, with equality at `s² = 2/3`.
  `no_droplet`           `Φ(λ) = √λ + Δ(1 − λ)²` (droplet share `λ` of the excess; `Δ` the ratio of the spread-out
                         cost to the boundary cost of the whole excess): if `Δ·(4/3)√(2/3) ≤ 1`, then `Φ(0) ≤ Φ(λ)` on
                         `[0, 1]`: the uniform state is the cheapest.
  `droplet_pays`         if `Δ·(4/3)√(2/3) > 1`, a droplet holding two thirds of the excess is strictly cheaper.
  `resting_droplet_needs`   a droplet can rest (the cost is stationary in its share) only from `Δ·(8/3)√(1/3) ≥ 1`.
  `cheaper_in_larger_box`   where a droplet can rest, any `Δ` more than `√2` times larger has the droplet as the
                         cheaper state; `Δ` is proportional to the side at a fixed excess per site.
  `cost`, `uniform_cheapest`, `droplet_cheaper`   the same in a box of side `L` with excess `d²` per site, boundary
                         cost `τ` per unit of √area and stiffness `κ` of the spread-out state: the uniform state is
                         the cheapest exactly when `8κ²d⁶L² ≤ 27τ²`.
  `threshold_scaling`    two boxes at their thresholds have `δ₁³L₁² = δ₂³L₂²` (`δ = d²` the excess per site): the
                         threshold excess per site falls as `L^(−2/3)`.

WHAT IS NOT HERE. That the learning lattice is such a system. That would need a function the rule climbs whose
maximum is the lasting state (`BudgetRule` part G has `T·log Z` on the sphere in ensemble form, slow learning), a
boundary cost that is the same in every direction (the bands of 11.306 move in whole rows, so it is not at those
sides), and the two numbers `τ` and `κ`, which nothing here supplies. The trade is leading order: one droplet, no
fluctuation of its shape, no band (in a torus a band beats a droplet once the droplet's share of the box is large).
All flagged mathematics.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0
open Foundation.Meta

namespace DropletThreshold

/-- The profile of the trade: `s(2 − s²)` is at most `(4/3)√(2/3)` on `s ≥ 0` (its value at `s = √(2/3)`); the gap is
`(c − s)²(2c + s)` with `c = √(2/3)`. -/
theorem profile_le {s : ℝ} (hs : 0 ≤ s) : s * (2 - s ^ 2) ≤ 4 / 3 * Real.sqrt (2 / 3) := by
  have hc0 : 0 ≤ Real.sqrt (2 / 3) := Real.sqrt_nonneg _
  have hc2 : Real.sqrt (2 / 3) ^ 2 = 2 / 3 := Real.sq_sqrt (by norm_num)
  have h3 : Real.sqrt (2 / 3) ^ 3 = 2 / 3 * Real.sqrt (2 / 3) := by rw [pow_succ, hc2]
  have h4 : Real.sqrt (2 / 3) ^ 2 * s = 2 / 3 * s := by rw [hc2]
  have h := mul_nonneg (sq_nonneg (Real.sqrt (2 / 3) - s)) (by positivity : (0 : ℝ) ≤ 2 * Real.sqrt (2 / 3) + s)
  have e : (Real.sqrt (2 / 3) - s) ^ 2 * (2 * Real.sqrt (2 / 3) + s)
      = 2 * Real.sqrt (2 / 3) ^ 3 - 3 * (Real.sqrt (2 / 3) ^ 2 * s) + s ^ 3 := by ring
  rw [e, h3, h4] at h
  nlinarith [h]

/-- **NO DROPLET BELOW THE THRESHOLD.** `√λ + Δ(1 − λ)²` is the cost of putting the share `λ` of an excess into one
droplet (its boundary, `√λ`) and leaving the rest spread out (`Δ(1 − λ)²`), in units of the boundary cost of the
whole excess. If `Δ·(4/3)√(2/3) ≤ 1` the spread-out state is the cheapest: its cost `Δ` is at most the cost at
every `λ` in `[0, 1]`. -/
theorem no_droplet {Δ lam : ℝ} (hΔ : 0 ≤ Δ) (h : Δ * (4 / 3 * Real.sqrt (2 / 3)) ≤ 1) (h0 : 0 ≤ lam) :
    Δ ≤ Real.sqrt lam + Δ * (1 - lam) ^ 2 := by
  have hs0 : 0 ≤ Real.sqrt lam := Real.sqrt_nonneg _
  have hs2 : Real.sqrt lam ^ 2 = lam := Real.sq_sqrt h0
  have h2 : Δ * (Real.sqrt lam * (2 - Real.sqrt lam ^ 2)) ≤ 1 :=
    le_trans (mul_le_mul_of_nonneg_left (profile_le hs0) hΔ) h
  have h3 : Real.sqrt lam * (Δ * (Real.sqrt lam * (2 - Real.sqrt lam ^ 2))) ≤ Real.sqrt lam * 1 :=
    mul_le_mul_of_nonneg_left h2 hs0
  rw [hs2] at h3
  have e : Real.sqrt lam * (Δ * (Real.sqrt lam * (2 - lam))) = Δ * (Real.sqrt lam ^ 2 * (2 - lam)) := by ring
  rw [e, hs2] at h3
  nlinarith [h3]

/-- **ABOVE THE THRESHOLD A DROPLET PAYS, AND IT HOLDS TWO THIRDS OF THE EXCESS.** If `Δ·(4/3)√(2/3) > 1`, the state
with two thirds of the excess in one droplet is strictly cheaper than the spread-out state. -/
theorem droplet_pays {Δ : ℝ} (h : 1 < Δ * (4 / 3 * Real.sqrt (2 / 3))) :
    Real.sqrt (2 / 3) + Δ * (1 - 2 / 3) ^ 2 < Δ := by
  have hc0 : 0 < Real.sqrt (2 / 3) := Real.sqrt_pos.mpr (by norm_num)
  have hc2 : Real.sqrt (2 / 3) ^ 2 = 2 / 3 := Real.sq_sqrt (by norm_num)
  have h1 := mul_lt_mul_of_pos_left h hc0
  have e : Real.sqrt (2 / 3) * (Δ * (4 / 3 * Real.sqrt (2 / 3))) = 8 / 9 * Δ := by
    calc Real.sqrt (2 / 3) * (Δ * (4 / 3 * Real.sqrt (2 / 3))) = 4 / 3 * Δ * Real.sqrt (2 / 3) ^ 2 := by ring
      _ = 8 / 9 * Δ := by rw [hc2]; ring
  rw [e, mul_one] at h1
  nlinarith [h1]

/-- The second profile: `s(1 − s²) ≤ (2/3)√(1/3)` on `s ≥ 0` (its value at `s = √(1/3)`). -/
theorem rest_profile_le {s : ℝ} (hs : 0 ≤ s) : s * (1 - s ^ 2) ≤ 2 / 3 * Real.sqrt (1 / 3) := by
  have hc0 : 0 ≤ Real.sqrt (1 / 3) := Real.sqrt_nonneg _
  have hc2 : Real.sqrt (1 / 3) ^ 2 = 1 / 3 := Real.sq_sqrt (by norm_num)
  have h3 : Real.sqrt (1 / 3) ^ 3 = 1 / 3 * Real.sqrt (1 / 3) := by rw [pow_succ, hc2]
  have h4 : Real.sqrt (1 / 3) ^ 2 * s = 1 / 3 * s := by rw [hc2]
  have h := mul_nonneg (sq_nonneg (Real.sqrt (1 / 3) - s)) (by positivity : (0 : ℝ) ≤ 2 * Real.sqrt (1 / 3) + s)
  have e : (Real.sqrt (1 / 3) - s) ^ 2 * (2 * Real.sqrt (1 / 3) + s)
      = 2 * Real.sqrt (1 / 3) ^ 3 - 3 * (Real.sqrt (1 / 3) ^ 2 * s) + s ^ 3 := by ring
  rw [e, h3, h4] at h
  nlinarith [h]

/-- **A DROPLET CAN REST ONLY FROM `Δ·(8/3)√(1/3) ≥ 1`.** A share `λ` at which the cost `√λ + Δ(1 − λ)²` is
stationary has `1/(2√λ) = 2Δ(1 − λ)`, that is `4Δ·√λ(1 − λ) = 1`. Since `√λ(1 − λ) ≤ (2/3)√(1/3)`, such a share
exists only when `Δ·(8/3)√(1/3) ≥ 1` (`Δ ≥ 0.65`; the cheaper state needs `Δ ≥ 0.92`, `droplet_pays`). -/
theorem resting_droplet_needs {Δ lam : ℝ} (hΔ : 0 ≤ Δ) (h0 : 0 ≤ lam)
    (hst : 4 * Δ * (Real.sqrt lam * (1 - lam)) = 1) : 1 ≤ Δ * (8 / 3 * Real.sqrt (1 / 3)) := by
  have hs0 : 0 ≤ Real.sqrt lam := Real.sqrt_nonneg _
  have hs2 : Real.sqrt lam ^ 2 = lam := Real.sq_sqrt h0
  have hp := rest_profile_le hs0
  rw [hs2] at hp
  have h2 : 4 * Δ * (Real.sqrt lam * (1 - lam)) ≤ 4 * Δ * (2 / 3 * Real.sqrt (1 / 3)) :=
    mul_le_mul_of_nonneg_left hp (by positivity)
  rw [hst] at h2
  nlinarith [h2]

/-- **WHERE A DROPLET RESTS, A BOX `√2` TIMES LARGER HAS IT AS THE CHEAPER STATE.** `Δ` is proportional to the side
at a fixed excess per site (`cost`: `Δ = κd³L/(2τ)`). If a droplet can rest at `Δ₁` and `Δ₂ > √2·Δ₁`, then at `Δ₂`
the droplet with two thirds of the excess is strictly cheaper than the uniform state. -/
theorem cheaper_in_larger_box {Δ₁ Δ₂ : ℝ} (h1 : 1 ≤ Δ₁ * (8 / 3 * Real.sqrt (1 / 3)))
    (h2 : Real.sqrt 2 * Δ₁ < Δ₂) : 1 < Δ₂ * (4 / 3 * Real.sqrt (2 / 3)) := by
  have e : Real.sqrt (2 / 3) = Real.sqrt 2 * Real.sqrt (1 / 3) := by
    rw [← Real.sqrt_mul (by norm_num : (0 : ℝ) ≤ 2)]
    norm_num
  have hc : 0 < Real.sqrt (1 / 3) := Real.sqrt_pos.mpr (by norm_num)
  have h22 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hpos : 0 < 4 / 3 * Real.sqrt 2 * Real.sqrt (1 / 3) := by positivity
  have h3 := mul_lt_mul_of_pos_right h2 hpos
  have e2 : Real.sqrt 2 * Δ₁ * (4 / 3 * Real.sqrt 2 * Real.sqrt (1 / 3)) = Δ₁ * (8 / 3 * Real.sqrt (1 / 3)) := by
    calc Real.sqrt 2 * Δ₁ * (4 / 3 * Real.sqrt 2 * Real.sqrt (1 / 3))
        = Real.sqrt 2 ^ 2 * (Δ₁ * (4 / 3 * Real.sqrt (1 / 3))) := by ring
      _ = Δ₁ * (8 / 3 * Real.sqrt (1 / 3)) := by rw [h22]; ring
  rw [e2] at h3
  rw [e]
  have e3 : Δ₂ * (4 / 3 * (Real.sqrt 2 * Real.sqrt (1 / 3))) = Δ₂ * (4 / 3 * Real.sqrt 2 * Real.sqrt (1 / 3)) := by ring
  rw [e3]
  linarith

/-- The cost of a state in a box of side `L` that holds an excess `d²` per site: the share `lam` of the excess sits
in one droplet, whose boundary costs `τ` per unit of the square root of its area, and the rest is spread out at a
cost `κ/2` times its square per site. -/
noncomputable def cost (τ κ d L lam : ℝ) : ℝ :=
  τ * Real.sqrt lam * d * L + κ / 2 * (1 - lam) ^ 2 * d ^ 4 * L ^ 2

/-- `(4/3)√(2/3)` squared is `32/27`. -/
theorem profile_max_sq : (4 / 3 * Real.sqrt (2 / 3)) ^ 2 = 32 / 27 := by
  rw [mul_pow, Real.sq_sqrt (by norm_num)]
  norm_num

/-- **THE UNIFORM STATE IS THE CHEAPEST IN A SMALL BOX.** If `8κ²d⁶L² ≤ 27τ²`, no droplet of any share lowers the
cost. -/
theorem uniform_cheapest {τ κ d L lam : ℝ} (hτ : 0 < τ) (hκ : 0 ≤ κ) (hd : 0 ≤ d) (hL : 0 ≤ L)
    (h : 8 * κ ^ 2 * d ^ 6 * L ^ 2 ≤ 27 * τ ^ 2) (h0 : 0 ≤ lam) : cost τ κ d L 0 ≤ cost τ κ d L lam := by
  have hΔ : 0 ≤ κ * d ^ 3 * L / (2 * τ) := by positivity
  have hm : 0 ≤ 4 / 3 * Real.sqrt (2 / 3) := by positivity
  have hsq : (κ * d ^ 3 * L / (2 * τ) * (4 / 3 * Real.sqrt (2 / 3))) ^ 2 ≤ 1 := by
    rw [mul_pow, profile_max_sq, div_pow]
    rw [div_mul_eq_mul_div, div_le_one (by positivity)]
    nlinarith [h]
  have hle : κ * d ^ 3 * L / (2 * τ) * (4 / 3 * Real.sqrt (2 / 3)) ≤ 1 := by
    by_contra hc
    have hc' := not_le.mp hc
    nlinarith [hsq, hc']
  have key := no_droplet hΔ hle h0
  have hpos : 0 ≤ τ * d * L := by positivity
  have h5 := mul_le_mul_of_nonneg_left key hpos
  have e0 : τ * d * L * (κ * d ^ 3 * L / (2 * τ)) = κ / 2 * d ^ 4 * L ^ 2 := by
    field_simp
  have e1 : τ * d * L * (Real.sqrt lam + κ * d ^ 3 * L / (2 * τ) * (1 - lam) ^ 2)
      = τ * Real.sqrt lam * d * L + κ / 2 * (1 - lam) ^ 2 * d ^ 4 * L ^ 2 := by
    field_simp
  rw [e0, e1] at h5
  unfold cost
  rw [Real.sqrt_zero]
  nlinarith [h5]

/-- **IN A LARGER BOX A DROPLET IS CHEAPER.** If `27τ² < 8κ²d⁶L²`, the state with two thirds of the excess in one
droplet costs strictly less than the uniform state. -/
theorem droplet_cheaper {τ κ d L : ℝ} (hτ : 0 < τ) (hκ : 0 < κ) (hd : 0 < d) (hL : 0 < L)
    (h : 27 * τ ^ 2 < 8 * κ ^ 2 * d ^ 6 * L ^ 2) : cost τ κ d L (2 / 3) < cost τ κ d L 0 := by
  have hΔ : 0 < κ * d ^ 3 * L / (2 * τ) := by positivity
  have hm : 0 < 4 / 3 * Real.sqrt (2 / 3) := by positivity
  have hsq : 1 < (κ * d ^ 3 * L / (2 * τ) * (4 / 3 * Real.sqrt (2 / 3))) ^ 2 := by
    rw [mul_pow, profile_max_sq, div_pow]
    rw [div_mul_eq_mul_div, one_lt_div (by positivity)]
    nlinarith [h]
  have hgt : 1 < κ * d ^ 3 * L / (2 * τ) * (4 / 3 * Real.sqrt (2 / 3)) := by
    by_contra hc
    have hc' := not_lt.mp hc
    have : (κ * d ^ 3 * L / (2 * τ) * (4 / 3 * Real.sqrt (2 / 3))) ^ 2 ≤ 1 := by
      have hnn : 0 ≤ κ * d ^ 3 * L / (2 * τ) * (4 / 3 * Real.sqrt (2 / 3)) := by positivity
      nlinarith [hc', hnn]
    linarith
  have key := droplet_pays hgt
  have hpos : 0 < τ * d * L := by positivity
  have h5 := mul_lt_mul_of_pos_left key hpos
  have e0 : τ * d * L * (κ * d ^ 3 * L / (2 * τ)) = κ / 2 * d ^ 4 * L ^ 2 := by
    field_simp
  have e1 : τ * d * L * (Real.sqrt (2 / 3) + κ * d ^ 3 * L / (2 * τ) * (1 - 2 / 3) ^ 2)
      = τ * Real.sqrt (2 / 3) * d * L + κ / 2 * (1 - 2 / 3) ^ 2 * d ^ 4 * L ^ 2 := by
    field_simp
  rw [e0, e1] at h5
  unfold cost
  rw [Real.sqrt_zero]
  nlinarith [h5]

/-- **THE SIZE LAW.** Two boxes each exactly at its threshold, with the same `τ` and `κ`, have `δ₁³L₁² = δ₂³L₂²` for
the excess per site `δ = d²`: the excess a box can hold before a droplet pays falls as its side to the power
`−2/3`. -/
theorem threshold_scaling {τ κ d₁ L₁ d₂ L₂ : ℝ} (hκ : κ ≠ 0)
    (h₁ : 8 * κ ^ 2 * d₁ ^ 6 * L₁ ^ 2 = 27 * τ ^ 2) (h₂ : 8 * κ ^ 2 * d₂ ^ 6 * L₂ ^ 2 = 27 * τ ^ 2) :
    (d₁ ^ 2) ^ 3 * L₁ ^ 2 = (d₂ ^ 2) ^ 3 * L₂ ^ 2 := by
  have hk : (8 * κ ^ 2) ≠ 0 := by positivity
  have e : 8 * κ ^ 2 * ((d₁ ^ 2) ^ 3 * L₁ ^ 2) = 8 * κ ^ 2 * ((d₂ ^ 2) ^ 3 * L₂ ^ 2) := by
    calc 8 * κ ^ 2 * ((d₁ ^ 2) ^ 3 * L₁ ^ 2) = 8 * κ ^ 2 * d₁ ^ 6 * L₁ ^ 2 := by ring
      _ = 27 * τ ^ 2 := h₁
      _ = 8 * κ ^ 2 * d₂ ^ 6 * L₂ ^ 2 := h₂.symm
      _ = 8 * κ ^ 2 * ((d₂ ^ 2) ^ 3 * L₂ ^ 2) := by ring
  exact mul_left_cancel₀ hk e

/-! ### Node records -/

def node_no_droplet : NodeMeta :=
  { decl := ``no_droplet, rung := 0, kind := .proven, root := .mathematics,
    title := "CONSERVED EXCESS, TWO DIMENSIONS: below the threshold Δ·(4/3)√(2/3) ≤ 1 no droplet of any share is cheaper than the spread-out state (leading-order trade of boundary against bulk; Biskup-Chayes-Kotecký 2002)",
    paper := "this file (DropletThreshold.lean); profile_le; DESIGN 11.306 addendum (an explanation the runs did not exclude)" }

def node_droplet_pays : NodeMeta :=
  { decl := ``droplet_pays, rung := 0, kind := .proven, root := .mathematics,
    title := "CONSERVED EXCESS: above the threshold a droplet holding two thirds of the excess is strictly cheaper than spreading it",
    paper := "this file (DropletThreshold.lean); DESIGN 11.306 addendum" }

def node_cheaper_in_larger_box : NodeMeta :=
  { decl := ``cheaper_in_larger_box, rung := 0, kind := .proven, root := .mathematics,
    title := "CONSERVED EXCESS: where a droplet can rest (Δ·(8/3)√(1/3) ≥ 1, resting_droplet_needs), a box more than √2 times larger at the same excess per site has the droplet as the cheaper state",
    paper := "this file (DropletThreshold.lean); resting_droplet_needs; DESIGN 11.306 addendum (side 24's holes at 1.00 and sides above 34)" }

def node_uniform_cheapest : NodeMeta :=
  { decl := ``uniform_cheapest, rung := 0, kind := .proven, root := .mathematics,
    title := "A SMALL BOX STAYS UNIFORM: with excess d² per site, boundary cost τ and stiffness κ, the uniform state is cheapest when 8κ²d⁶L² ≤ 27τ² (droplet_cheaper: and not beyond); threshold excess per site falls as L^(−2/3) (threshold_scaling)",
    paper := "this file (DropletThreshold.lean); droplet_cheaper, threshold_scaling; DESIGN 11.306 addendum" }

end DropletThreshold

end Foundation.Rung0
