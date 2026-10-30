/-
Rung 0 (a substrate design, stated over its own representation) — STRIKE DEPRESSION: A SLOT'S RESOURCE SETTLES TO ONE
RESTING VALUE THAT RISES WITH THE GAP BETWEEN STRIKES, SO RARE ITEMS STRIKE LOUDER AND FREQUENT SHARED ITEMS ARE
DEPRESSED.

BankReadingHorizon shows the normalized reading of the bell bank drowns the oldest item under the D - 1 more recent
ones, and (at read exponents `a ≤ 1/2`) crowds it with every older item of the same kind. One way to tilt the reading
toward rare, informative items is to depress frequent strikes. THE MODEL: a slot holds a resource `x ∈ [0, 1]`; each
strike spends the fraction `U` of it (`0 < U < 1`; the strike's loudness is `U x` and the slot keeps `(1 - U) x`), and
between strikes the missing resource recovers with time constant `τ`: after `P` presentations
`y ↦ 1 - (1 - y) e^{-P/τ}`. An item that recurs every `P` presentations sees, from just before one strike to just
before the next, the cycle `x ↦ 1 - (1 - (1 - U) x) E` with recovery factor `E = e^{-P/τ}`.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `cycle_fixedPt`, `fixedPt_unique`: the cycle has exactly one fixed point, the resting resource just before a strike,
  `x* = (1 - E)/(1 - (1 - U) E)`.
* `cycle_sub_fixedPt`, `iterate_sub_fixedPt`: the cycle is an affine contraction with ratio `(1 - U) E < 1`: after `n`
  strikes the distance to `x*` is `((1 - U) E)ⁿ` times the initial distance.
* `iterate_tendsto_fixedPt`: from any start (in particular any `x₀ ∈ [0, 1]`) the resource converges to `x*`;
  `iterate_mem_Icc`: from `x₀ ∈ [0, 1]` it stays in `[0, 1]`.
* `fixedPt_pos`, `fixedPt_lt_one`, `fixedPt_bounds`: `0 < x* < 1` (for `0 < E < 1`), and `1 - E ≤ x* ≤ (1 - E)/U`:
  an item recurring much faster than recovery (`P ≪ τ`, `1 - E ≈ P/τ`) rests near `P/(U τ)`, depressed in proportion
  to its gap. `restingResource_mem_Ioo`: for every positive gap the resting resource lies in `(0, 1)`.
* `fixedPt_strictAnti`, `restingResource_strictMono`, `restingResource_strictMonoOn`: `x*` falls strictly with `E`, so
  it rises strictly with the gap `P` between strikes: rarer items keep more resource, and
  `strike_louder_of_rarer`: they strike louder (`U x*`).
* `depression_ratio`: for gaps `0 < P_frequent < P_rare`, `0 < x*(P_frequent)/x*(P_rare) < 1`: an item shared across
  trials (a filler, short gap) is depressed relative to a rare one (the context, long gap).

SCOPE (what is NOT shown): one slot; strikes at exactly regular gaps (an item recurring at irregular gaps sees a varying
cycle; `x*` is its regular-gap limit); exponential recovery counted in presentations; spending proportional to the
resource. Not shown: that the organism implements this rule, how depression changes the normalized reading's share
(scaling an item's strikes by `x*` scales its reading power by `x*²`; combine with BankReadingHorizon), or any effect
on the rows' learning.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.StrikeDepression

open Foundation.Meta
open Filter
open scoped Topology

/-- One cycle of a slot's resource, from just before a strike to just before the next: the strike spends the fraction
`U` (`x ↦ (1 - U) x`), then the missing resource relaxes by the recovery factor `E` (`y ↦ 1 - (1 - y) E`). -/
noncomputable def cycle (U E x : ℝ) : ℝ := 1 - (1 - (1 - U) * x) * E

/-- The resting resource just before a strike: `x* = (1 - E)/(1 - (1 - U) E)`. -/
noncomputable def fixedPt (U E : ℝ) : ℝ := (1 - E) / (1 - (1 - U) * E)

/-- The recovery factor over a gap of `P` presentations with time constant `τ`: `e^{-P/τ}`. -/
noncomputable def recovery (τ P : ℝ) : ℝ := Real.exp (-(P / τ))

/-- The resting resource of an item that recurs every `P` presentations. -/
noncomputable def restingResource (U τ P : ℝ) : ℝ := fixedPt U (recovery τ P)

/-- The fixed point's denominator is positive: `(1 - U) E ≤ 1 - U < 1`. -/
theorem den_pos {U E : ℝ} (hU0 : 0 < U) (hU1 : U < 1) (hE1 : E ≤ 1) : 0 < 1 - (1 - U) * E := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hU1.le) (sub_nonneg.mpr hE1)]

/-- `x* (1 - (1 - U) E) = 1 - E`. -/
theorem fixedPt_mul_den {U E : ℝ} (hden : 1 - (1 - U) * E ≠ 0) : fixedPt U E * (1 - (1 - U) * E) = 1 - E :=
  div_mul_cancel₀ _ hden

/-- **THE RESTING RESOURCE IS A FIXED POINT** of the strike-and-recover cycle. -/
theorem cycle_fixedPt {U E : ℝ} (hU0 : 0 < U) (hU1 : U < 1) (hE1 : E ≤ 1) :
    cycle U E (fixedPt U E) = fixedPt U E := by
  have h := fixedPt_mul_den (den_pos hU0 hU1 hE1).ne'
  unfold cycle
  linear_combination (-1 : ℝ) * h

/-- **IT IS THE ONLY ONE.** Any fixed point of the cycle is `x*`. -/
theorem fixedPt_unique {U E x : ℝ} (hU0 : 0 < U) (hU1 : U < 1) (hE1 : E ≤ 1)
    (hx : cycle U E x = x) : x = fixedPt U E := by
  have hden := den_pos hU0 hU1 hE1
  unfold fixedPt
  rw [eq_div_iff hden.ne']
  unfold cycle at hx
  linear_combination (-1 : ℝ) * hx

/-- **THE CYCLE CONTRACTS TOWARD x*.** One cycle multiplies the distance to `x*` by `(1 - U) E`. -/
theorem cycle_sub_fixedPt {U E : ℝ} (hU0 : 0 < U) (hU1 : U < 1) (hE1 : E ≤ 1) (x : ℝ) :
    cycle U E x - fixedPt U E = (1 - U) * E * (x - fixedPt U E) := by
  have h := cycle_fixedPt hU0 hU1 hE1
  unfold cycle at h ⊢
  linear_combination h

/-- After `n` strikes the distance to the resting resource is `((1 - U) E)ⁿ` times the initial distance. -/
theorem iterate_sub_fixedPt {U E : ℝ} (hU0 : 0 < U) (hU1 : U < 1) (hE1 : E ≤ 1) (x₀ : ℝ) (n : ℕ) :
    (cycle U E)^[n] x₀ - fixedPt U E = ((1 - U) * E) ^ n * (x₀ - fixedPt U E) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Function.iterate_succ_apply', cycle_sub_fixedPt hU0 hU1 hE1, ih, pow_succ]
    ring

/-- **CONVERGENCE.** From any start the resource just before each strike converges to the resting resource `x*`. -/
theorem iterate_tendsto_fixedPt {U E : ℝ} (hU0 : 0 < U) (hU1 : U < 1) (hE0 : 0 ≤ E) (hE1 : E ≤ 1) (x₀ : ℝ) :
    Tendsto (fun n => (cycle U E)^[n] x₀) atTop (𝓝 (fixedPt U E)) := by
  have hc0 : 0 ≤ (1 - U) * E := mul_nonneg (by linarith) hE0
  have hc1 : (1 - U) * E < 1 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hU1.le) (sub_nonneg.mpr hE1)]
  have h : Tendsto (fun n : ℕ => fixedPt U E + ((1 - U) * E) ^ n * (x₀ - fixedPt U E)) atTop
      (𝓝 (fixedPt U E + 0 * (x₀ - fixedPt U E))) :=
    ((tendsto_pow_atTop_nhds_zero_of_lt_one hc0 hc1).mul_const _).const_add _
  rw [zero_mul, add_zero] at h
  refine h.congr (fun n => ?_)
  have := iterate_sub_fixedPt hU0 hU1 hE1 x₀ n
  linarith

/-- One cycle keeps the resource in `[0, 1]`. -/
theorem cycle_mem_Icc {U E x : ℝ} (hU0 : 0 ≤ U) (hU1 : U ≤ 1) (hE0 : 0 ≤ E) (hE1 : E ≤ 1)
    (hx : x ∈ Set.Icc (0 : ℝ) 1) : cycle U E x ∈ Set.Icc (0 : ℝ) 1 := by
  obtain ⟨hx0, hx1⟩ := hx
  have h1 : 0 ≤ (1 - U) * x := mul_nonneg (by linarith) hx0
  have h2 : (1 - U) * x ≤ 1 := by nlinarith
  have h3 : 0 ≤ (1 - (1 - U) * x) * E := mul_nonneg (by linarith) hE0
  have h4 : (1 - (1 - U) * x) * E ≤ 1 := by nlinarith
  unfold cycle
  constructor <;> linarith

/-- From `x₀ ∈ [0, 1]` the resource stays in `[0, 1]` at every strike. -/
theorem iterate_mem_Icc {U E x₀ : ℝ} (hU0 : 0 ≤ U) (hU1 : U ≤ 1) (hE0 : 0 ≤ E) (hE1 : E ≤ 1)
    (hx : x₀ ∈ Set.Icc (0 : ℝ) 1) (n : ℕ) : (cycle U E)^[n] x₀ ∈ Set.Icc (0 : ℝ) 1 := by
  induction n with
  | zero => exact hx
  | succ n ih =>
    rw [Function.iterate_succ_apply']
    exact cycle_mem_Icc hU0 hU1 hE0 hE1 ih

/-- The resting resource is positive when the slot recovers at all between strikes (`E < 1`). -/
theorem fixedPt_pos {U E : ℝ} (hU0 : 0 < U) (hU1 : U < 1) (hE1 : E < 1) : 0 < fixedPt U E :=
  div_pos (by linarith) (den_pos hU0 hU1 hE1.le)

/-- The resting resource stays below full when some resource is still missing at the next strike (`E > 0`). -/
theorem fixedPt_lt_one {U E : ℝ} (hU0 : 0 < U) (hU1 : U < 1) (hE0 : 0 < E) (hE1 : E ≤ 1) : fixedPt U E < 1 := by
  unfold fixedPt
  rw [div_lt_one (den_pos hU0 hU1 hE1)]
  nlinarith [mul_pos hU0 hE0]

/-- **THE DEPRESSION BRACKET.** `1 - E ≤ x* ≤ (1 - E)/U`. -/
theorem fixedPt_bounds {U E : ℝ} (hU0 : 0 < U) (hU1 : U < 1) (hE0 : 0 ≤ E) (hE1 : E ≤ 1) :
    1 - E ≤ fixedPt U E ∧ fixedPt U E ≤ (1 - E) / U := by
  have hden := den_pos hU0 hU1 hE1
  constructor
  · unfold fixedPt
    rw [le_div_iff₀ hden]
    nlinarith [mul_nonneg (sub_nonneg.mpr hE1) (mul_nonneg (sub_nonneg.mpr hU1.le) hE0)]
  · unfold fixedPt
    exact div_le_div_of_nonneg_left (by linarith) hU0
      (by nlinarith [mul_nonneg (sub_nonneg.mpr hU1.le) (sub_nonneg.mpr hE1)])

/-- **x* FALLS WITH THE RECOVERY FACTOR.** For `E₁ < E₂ ≤ 1`, `x*(E₂) < x*(E₁)`. -/
theorem fixedPt_strictAnti {U E₁ E₂ : ℝ} (hU0 : 0 < U) (hU1 : U < 1) (h12 : E₁ < E₂) (hE₂ : E₂ ≤ 1) :
    fixedPt U E₂ < fixedPt U E₁ := by
  have hd1 := den_pos hU0 hU1 (by linarith : E₁ ≤ 1)
  have hd2 := den_pos hU0 hU1 hE₂
  unfold fixedPt
  rw [div_lt_div_iff₀ hd2 hd1]
  nlinarith [mul_pos hU0 (sub_pos.mpr h12)]

theorem recovery_pos (τ P : ℝ) : 0 < recovery τ P := Real.exp_pos _

theorem recovery_le_one {τ P : ℝ} (hτ : 0 < τ) (hP : 0 ≤ P) : recovery τ P ≤ 1 := by
  unfold recovery
  rw [Real.exp_le_one_iff]
  have : 0 ≤ P / τ := div_nonneg hP hτ.le
  linarith

theorem recovery_lt_one {τ P : ℝ} (hτ : 0 < τ) (hP : 0 < P) : recovery τ P < 1 := by
  unfold recovery
  rw [Real.exp_lt_one_iff]
  have : 0 < P / τ := div_pos hP hτ
  linarith

/-- A longer gap leaves a smaller recovery factor (more of the missing resource recovered). -/
theorem recovery_strictAnti {τ P₁ P₂ : ℝ} (hτ : 0 < τ) (h12 : P₁ < P₂) : recovery τ P₂ < recovery τ P₁ := by
  unfold recovery
  apply Real.exp_lt_exp.mpr
  have : P₁ / τ < P₂ / τ := div_lt_div_of_pos_right h12 hτ
  linarith

/-- For every positive gap the resting resource lies strictly between `0` and `1`. -/
theorem restingResource_mem_Ioo {U τ P : ℝ} (hU0 : 0 < U) (hU1 : U < 1) (hτ : 0 < τ) (hP : 0 < P) :
    restingResource U τ P ∈ Set.Ioo (0 : ℝ) 1 :=
  ⟨fixedPt_pos hU0 hU1 (recovery_lt_one hτ hP),
    fixedPt_lt_one hU0 hU1 (recovery_pos τ P) (recovery_le_one hτ hP.le)⟩

/-- **RARER ITEMS KEEP MORE RESOURCE.** The resting resource rises strictly with the gap between strikes. -/
theorem restingResource_strictMono {U τ P₁ P₂ : ℝ} (hU0 : 0 < U) (hU1 : U < 1) (hτ : 0 < τ) (hP₁ : 0 ≤ P₁)
    (h12 : P₁ < P₂) : restingResource U τ P₁ < restingResource U τ P₂ :=
  fixedPt_strictAnti hU0 hU1 (recovery_strictAnti hτ h12) (recovery_le_one hτ hP₁)

/-- The same, as strict monotonicity on gaps `P ≥ 0`. -/
theorem restingResource_strictMonoOn {U τ : ℝ} (hU0 : 0 < U) (hU1 : U < 1) (hτ : 0 < τ) :
    StrictMonoOn (restingResource U τ) (Set.Ici 0) :=
  fun _ hP₁ _ _ h12 => restingResource_strictMono hU0 hU1 hτ hP₁ h12

/-- **RARER ITEMS STRIKE LOUDER.** A strike's loudness `U x*` rises strictly with the gap. -/
theorem strike_louder_of_rarer {U τ P₁ P₂ : ℝ} (hU0 : 0 < U) (hU1 : U < 1) (hτ : 0 < τ) (hP₁ : 0 ≤ P₁)
    (h12 : P₁ < P₂) : U * restingResource U τ P₁ < U * restingResource U τ P₂ :=
  mul_lt_mul_of_pos_left (restingResource_strictMono hU0 hU1 hτ hP₁ h12) hU0

/-- **THE DEPRESSION RATIO.** For gaps `0 < P_f < P_r`, the frequent item's resting resource is a fraction strictly
between `0` and `1` of the rare item's: `0 < x*(P_f)/x*(P_r) < 1`. -/
theorem depression_ratio {U τ P_f P_r : ℝ} (hU0 : 0 < U) (hU1 : U < 1) (hτ : 0 < τ) (hPf : 0 < P_f)
    (hfr : P_f < P_r) :
    0 < restingResource U τ P_f / restingResource U τ P_r ∧
      restingResource U τ P_f / restingResource U τ P_r < 1 := by
  have hf := (restingResource_mem_Ioo hU0 hU1 hτ hPf).1
  have hr := (restingResource_mem_Ioo hU0 hU1 hτ (hPf.trans hfr)).1
  refine ⟨div_pos hf hr, ?_⟩
  rw [div_lt_one hr]
  exact restingResource_strictMono hU0 hU1 hτ hPf.le hfr

/-! ## Bounded theorem-graph surface -/

def node_fixedPt_unique : NodeMeta :=
  { decl := ``fixedPt_unique, rung := 0, kind := .proven, root := .mathematics,
    title := "A slot whose strikes spend a fraction U of its resource and whose gaps recover it by e^(-P/tau) has exactly one resting resource, x* = (1 - E)/(1 - (1 - U) E)",
    paper := "StrikeDepression.lean; DESIGN 11.140-11.141 (d369-d372)" }

def node_iterate_tendsto_fixedPt : NodeMeta :=
  { decl := ``iterate_tendsto_fixedPt, rung := 0, kind := .proven, root := .mathematics,
    title := "From any start the resource just before each strike converges to x*, geometrically with ratio (1 - U) e^(-P/tau)",
    paper := "StrikeDepression.lean; DESIGN 11.140-11.141 (d369-d372)" }

def node_restingResource_strictMono : NodeMeta :=
  { decl := ``restingResource_strictMono, rung := 0, kind := .proven, root := .mathematics,
    title := "RARER ITEMS KEEP MORE RESOURCE: the resting resource rises strictly with the gap P between an item's strikes, so rare items strike louder",
    paper := "StrikeDepression.lean; DESIGN 11.140-11.141 (d369-d372)" }

def node_depression_ratio : NodeMeta :=
  { decl := ``depression_ratio, rung := 0, kind := .proven, root := .mathematics,
    title := "THE DEPRESSION RATIO: an item recurring every P_f presentations rests at a fraction strictly between 0 and 1 of one recurring every P_r > P_f (frequent shared items are depressed)",
    paper := "StrikeDepression.lean; DESIGN 11.140-11.141 (d369-d372)" }

end Foundation.Rung0.StrikeDepression
