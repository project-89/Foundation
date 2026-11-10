/-
Rung 0 (mathematics the program uses; DESIGN 11.221) — A STATE CAN KEEP STILL WHILE A CURRENT FLOWS THROUGH IT. THE
TRAFFIC ON EVERY BOND IS A SHARED PART PLUS A CIRCULATION. THE STATE IS KEPT EXACTLY WHEN THE CIRCULATION OUT OF EVERY
STATE SUMS TO ZERO. THE CIRCULATION IS PAID FOR IN ENTROPY, THE FALL TO REST DOES NOT NEED DETAILED BALANCE, AND ONLY
A TIME-ORDERED READING SEES THE CIRCULATION.

WHY. `FiniteMarkovThermodynamics.lean` proves the fall to equilibrium for rates in detailed balance. A state in
detailed balance carries no current on any bond: it is a shape, and nothing moves on it. DESIGN 11.219 and 11.220
studied that shape (the metric of a thermal state). This file is the other half. For any finite set of states and any
strictly positive rates it says what a state at rest is when a current flows in it, what the current costs, what the
current leaves alone, and what kind of reading can see it. DESIGN 11.221 reads the two halves this way: the shared
traffic is what holds the shape, and the circulation is the movement on it.

THE TWO PARTS. For a state `p` and rates `rate`, the traffic from `i` to `j` is `p i * rate i j` (`edgeActivity`). Its
shared part is the mean of the two directions (`sharedActivity`), and its circulation is half their difference
(`circulation`). The canon's `probabilityCurrent` is twice the circulation.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `stationary_iff_circulation_rowSum_zero`, `detailedBalance_iff_circulation_zero`, `reversiblePart_detailedBalance`
  (AT REST, AND IN BALANCE): a state is at rest exactly when the circulation out of every state sums to zero. It is in
  detailed balance exactly when there is no circulation on any bond. The shared traffic alone (`reversiblePart`) is a
  medium in detailed balance with the same state.
* `withCirculation_stationary_iff`, `withCirculation_sharedActivity`, `withCirculation_circulation` (A CIRCULATION
  KEEPS THE STATE): put any antisymmetric table, smaller on every bond than the shared traffic, in the place of the
  circulation (`withCirculation`). The shared traffic is as it was, the circulation is the table, and the state is at
  rest exactly when every row of the table sums to zero.
* `pairEntropyProduction_eq_four_mul_circulation_mul_artanh`,
  `sq_probabilityCurrent_div_sharedActivity_le_pairEntropyProduction`,
  `two_mul_sum_sq_circulation_div_shared_le_entropyProduction`, `entropyProduction_eq_zero_iff_circulation_zero`,
  `withCirculation_entropyProduction_ge`, `withCirculation_entropyProduction_eq_zero_iff` (THE PRICE): a bond with
  circulation `A` and shared traffic `s` produces entropy at the rate `4 * A * artanh (A / s)`. That is at least the
  squared current over the shared traffic, and the whole entropy production is zero only when there is no circulation.
* `relativeEntropyVelocity_eq_neg_sum_logGap`, `relativeEntropyVelocity_nonpositive_of_stationary`,
  `relativeEntropyVelocity_eq_zero_iff_of_stationary`, `relativeEntropyAlong_hasDerivAt_of_stationary`,
  `relativeEntropyAlong_deriv_nonpositive_of_stationary` (THE FALL TO REST WITH A CURRENT FLOWING): the relative
  entropy to any state at rest never grows, and stands still only at that state. Detailed balance is not asked.
* `entropyProduction_eq_excess_add_housekeeping`, `entropyProduction_ge_parts_of_stationary`, `housekeepingRate_self`,
  `housekeepingRate_eq_zero_of_detailedBalance` (THE SPLIT): for any reference, the entropy production is what the
  fall to the reference pays plus what holding the reference's current pays (`housekeepingRate`). When the reference
  is at rest both parts are non-negative. At the reference itself the second part is everything. In detailed balance
  the second part is zero in every state.
* `squaredDistanceAlong_hasDerivAt_of_stationary` (THE SQUARED DISTANCE): along the master equation the squared
  distance to a state at rest falls at the rate `∑ i, ∑ j, s i j * (h i - h j) ^ 2`, where `h` is the ratio to the
  state at rest and `s` is the shared traffic at rest. The circulation does not enter.
* `lagRate_sub_lagRate_swap`, `lagRate_add_lagRate_swap_of_stationary`, `lagRate_self_nonpositive_of_stationary`,
  `lagRate_symm_iff_detailedBalance`, `lagRate_eq_reversiblePart_add_circulation`, `withCirculation_lagRate` (TWO
  READINGS OF ONE TRAFFIC): `lagRate p f g` is the rate, at lag zero, of the correlation between `f` now and `g` a
  moment later. Its difference under the swap of `f` and `g` is the current paired with `f` and `g`, in any state. At
  rest its sum under the swap is fixed by the shared traffic alone, and the whole reading is the reversible medium's
  reading plus the circulation's own form `∑ i, ∑ j, A i j * (f i * g j)`. The reading is the same in both orders for
  every `f` and `g` exactly in detailed balance.
* `detailedBalance_of_stationary_fin_two`, `threeLoopRates_stationary`, `threeLoopRates_not_detailedBalance`,
  `threeLoopRates_entropyProduction` (THE SEED): on two states every state at rest is in detailed balance. On three
  states the loop with rate 2 one way round and 1 the other keeps the uniform state at rest with a current, and
  produces entropy at the rate `log 2`.
* `triLoop_antisymm`, `triLoop_rowSum`, `eq_half_sum_triLoop`, `circulation_eq_half_sum_triLoop` (EVERY KEPT CURRENT
  IS MADE OF TRIANGLES): an antisymmetric table whose rows sum to zero is half the sum, over ordered pairs `a`, `b`,
  of its entry times the unit loop `r → a → b → r`, for any chosen root `r`. So is the circulation of any state at
  rest.

SCOPE.
* Everything is over a finite set of states, in continuous time, with a strictly positive rate between every two
  different states (the canon's `StrictFiniteMarkovRates`). Rates that are zero on some bonds are not covered:
  `withCirculation` and the price need traffic both ways on every bond.
* This is standard mathematics, written in the canon's objects. The loops of a kept current are Schnakenberg's network
  theory (1976). The split of the entropy production into the fall and the holding of the current is Hatano and Sasa
  (2001) and Esposito and Van den Broeck (2010). The fall of the relative entropy to a state at rest without detailed
  balance is the classical statement for Markov chains. Nothing here is a discovery. It is here so that the program
  can use it, and so that Lean checks the use.
* `withCirculation` puts a chosen table in the place of the circulation at fixed shared traffic. It says which rates
  keep a state. It does not say how a drive on the oscillators becomes such rates. The oscillator statements are in
  `SpineCirculation.lean`.
* NUMBERS, NOT THEOREMS (DESIGN 11.221 and its study folder): that the kept circulations on `m` states form a space of
  dimension `(m - 1) * (m - 2) / 2`; that a circulation never slows the fall in the spectral sense (every nonzero
  eigenvalue of the generator has real part at most minus the gap of the reversible part; the algebra behind it is
  `lagRate_self_of_stationary`).
* No statement here is about the organism. Which of its transitions carry a circulation has not been measured.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.FiniteMarkovThermodynamics

namespace Foundation.Rung0

open Foundation.Meta
open scoped BigOperators

namespace FiniteMarkovThermodynamics

/-! ## Two scalar inequalities -/

/-- The gap of the logarithm below its tangent line at 1. -/
noncomputable def logGap (x : ℝ) : ℝ := x - 1 - Real.log x

theorem logGap_one : logGap 1 = 0 := by simp [logGap]

theorem logGap_nonneg {x : ℝ} (hx : 0 < x) : 0 ≤ logGap x := by
  have h := Real.log_le_sub_one_of_pos hx
  unfold logGap
  linarith

theorem logGap_eq_zero_iff {x : ℝ} (hx : 0 < x) : logGap x = 0 ↔ x = 1 := by
  constructor
  · intro h
    by_contra hne
    have hlt := Real.log_lt_sub_one_of_pos hx hne
    unfold logGap at h
    linarith
  · rintro rfl
    exact logGap_one

/-- Current times force is at least the squared current over the shared activity (scalar form):
for positive `a`, `b`, `(a - b) (log a - log b) ≥ 2 (a - b)² / (a + b)`. -/
theorem two_mul_sq_div_add_le_sub_mul_log_sub {a b : ℝ} (ha : 0 < a) (hb : 0 < b) :
    2 * (a - b) ^ 2 / (a + b) ≤ (a - b) * (Real.log a - Real.log b) := by
  wlog hab : b ≤ a generalizing a b with H
  · have h := H hb ha (le_of_lt (not_le.mp hab))
    have e1 : 2 * (a - b) ^ 2 / (a + b) = 2 * (b - a) ^ 2 / (b + a) := by ring
    have e2 : (a - b) * (Real.log a - Real.log b) = (b - a) * (Real.log b - Real.log a) := by ring
    rw [e1, e2]
    exact h
  have hsum : 0 < a + b := add_pos ha hb
  have hne : a + b ≠ 0 := hsum.ne'
  obtain ⟨x, hx⟩ : ∃ x : ℝ, x = (a - b) / (a + b) := ⟨_, rfl⟩
  have hx0 : 0 ≤ x := by rw [hx]; exact div_nonneg (sub_nonneg.mpr hab) hsum.le
  have hx1 : x < 1 := by rw [hx, div_lt_one hsum]; linarith
  have h1 : 1 + x = 2 * a / (a + b) := by
    rw [hx, eq_div_iff hne, add_mul, div_mul_cancel₀ _ hne]; ring
  have h2 : 1 - x = 2 * b / (a + b) := by
    rw [hx, eq_div_iff hne, sub_mul, div_mul_cancel₀ _ hne]; ring
  have hratio : (1 + x) / (1 - x) = a / b := by
    rw [h1, h2]
    field_simp
  have hser : x ≤ 1 / 2 * Real.log ((1 + x) / (1 - x)) := by
    simpa using Real.sum_range_le_log_div hx0 hx1 1
  rw [hratio, Real.log_div ha.ne' hb.ne'] at hser
  have hlog : 2 * (a - b) / (a + b) ≤ Real.log a - Real.log b := by
    have e : 2 * (a - b) / (a + b) = 2 * x := by rw [hx]; ring
    rw [e]
    linarith
  have e3 : 2 * (a - b) ^ 2 / (a + b) = (a - b) * (2 * (a - b) / (a + b)) := by ring
  rw [e3]
  exact mul_le_mul_of_nonneg_left hlog (sub_nonneg.mpr hab)

variable {ι : Type*} [Fintype ι]

namespace StrictFiniteMarkovRates

variable (rates : StrictFiniteMarkovRates ι)

/-! ## Shared activity and circulation -/

/-- The distribution is at rest under the rates: no state gains or loses probability. -/
def Stationary (p : StrictProbabilityDistribution ι) : Prop :=
  ∀ i, rates.probabilityVelocity p i = 0

/-- The traffic on a bond that its two directions share. -/
noncomputable def sharedActivity (p : StrictProbabilityDistribution ι) (i j : ι) : ℝ :=
  (rates.edgeActivity p i j + rates.edgeActivity p j i) / 2

/-- The circulation on a bond: half the net current. -/
noncomputable def circulation (p : StrictProbabilityDistribution ι) (i j : ι) : ℝ :=
  (rates.edgeActivity p i j - rates.edgeActivity p j i) / 2

theorem sharedActivity_symm (p : StrictProbabilityDistribution ι) (i j : ι) :
    rates.sharedActivity p i j = rates.sharedActivity p j i := by
  unfold sharedActivity
  ring

theorem circulation_antisymm (p : StrictProbabilityDistribution ι) (i j : ι) :
    rates.circulation p i j = -rates.circulation p j i := by
  unfold circulation
  ring

theorem circulation_self (p : StrictProbabilityDistribution ι) (i : ι) :
    rates.circulation p i i = 0 := by
  unfold circulation
  ring

/-- The traffic on a bond is the shared activity plus the circulation. -/
theorem edgeActivity_eq_shared_add_circulation (p : StrictProbabilityDistribution ι) (i j : ι) :
    rates.edgeActivity p i j = rates.sharedActivity p i j + rates.circulation p i j := by
  unfold sharedActivity circulation
  ring

theorem probabilityCurrent_eq_two_mul_circulation (p : StrictProbabilityDistribution ι) (i j : ι) :
    rates.probabilityCurrent p i j = 2 * rates.circulation p i j := by
  unfold probabilityCurrent circulation
  ring

theorem sharedActivity_pos (p : StrictProbabilityDistribution ι) {i j : ι} (hij : i ≠ j) :
    0 < rates.sharedActivity p i j := by
  have h1 := rates.edgeActivity_positive p hij
  have h2 := rates.edgeActivity_positive p (Ne.symm hij)
  unfold sharedActivity
  linarith

theorem sharedActivity_self (p : StrictProbabilityDistribution ι) (i : ι) :
    rates.sharedActivity p i i = 0 := by
  simp [sharedActivity, edgeActivity, rates.diagonal_zero]

/-- A circulation is always smaller than the shared activity of its bond. -/
theorem abs_circulation_lt_sharedActivity (p : StrictProbabilityDistribution ι) {i j : ι}
    (hij : i ≠ j) : |rates.circulation p i j| < rates.sharedActivity p i j := by
  have h1 := rates.edgeActivity_positive p hij
  have h2 := rates.edgeActivity_positive p (Ne.symm hij)
  rw [abs_lt]
  unfold sharedActivity circulation
  constructor <;> linarith

/-- The velocity of a state's probability is minus twice the circulation leaving it. -/
theorem probabilityVelocity_eq_neg_two_mul_sum_circulation
    (p : StrictProbabilityDistribution ι) (i : ι) :
    rates.probabilityVelocity p i = -2 * ∑ j, rates.circulation p i j := by
  unfold probabilityVelocity circulation edgeActivity
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j _
  ring

/-- At rest exactly when the circulation leaving every state sums to zero. -/
theorem stationary_iff_circulation_rowSum_zero (p : StrictProbabilityDistribution ι) :
    rates.Stationary p ↔ ∀ i, ∑ j, rates.circulation p i j = 0 := by
  unfold Stationary
  constructor
  · intro h i
    have hi := h i
    rw [rates.probabilityVelocity_eq_neg_two_mul_sum_circulation p i] at hi
    linarith
  · intro h i
    rw [rates.probabilityVelocity_eq_neg_two_mul_sum_circulation p i, h i]
    ring

/-- Detailed balance exactly when there is no circulation on any bond. -/
theorem detailedBalance_iff_circulation_zero (p : StrictProbabilityDistribution ι) :
    rates.DetailedBalance p ↔ ∀ i j, rates.circulation p i j = 0 := by
  unfold DetailedBalance circulation edgeActivity
  constructor
  · intro h i j
    rw [h i j]
    ring
  · intro h i j
    have hij := h i j
    linarith

/-! ## The reversible part, and rates with a chosen circulation -/

/-- The reversible part of the rates relative to `p`: the shared activity alone. -/
noncomputable def reversiblePart (p : StrictProbabilityDistribution ι) :
    StrictFiniteMarkovRates ι where
  rate i j := rates.sharedActivity p i j / p.probability i
  diagonal_zero i := by rw [rates.sharedActivity_self p i, zero_div]
  offDiagonal_positive i j hij := div_pos (rates.sharedActivity_pos p hij) (p.positive i)

theorem reversiblePart_edgeActivity (p : StrictProbabilityDistribution ι) (i j : ι) :
    (rates.reversiblePart p).edgeActivity p i j = rates.sharedActivity p i j := by
  change p.probability i * (rates.sharedActivity p i j / p.probability i) = _
  exact mul_div_cancel₀ _ (p.positive i).ne'

/-- The reversible part is in detailed balance with `p`, whatever `p` is. -/
theorem reversiblePart_detailedBalance (p : StrictProbabilityDistribution ι) :
    (rates.reversiblePart p).DetailedBalance p := by
  intro i j
  have h1 := rates.reversiblePart_edgeActivity p i j
  have h2 := rates.reversiblePart_edgeActivity p j i
  unfold edgeActivity at h1 h2
  rw [h1, h2, rates.sharedActivity_symm p i j]

/-- Rates with the shared activity of `rates` and a chosen circulation table `C`. -/
noncomputable def withCirculation (p : StrictProbabilityDistribution ι) (C : ι → ι → ℝ)
    (hanti : ∀ i j, C i j = -C j i)
    (hsmall : ∀ i j, i ≠ j → |C i j| < rates.sharedActivity p i j) :
    StrictFiniteMarkovRates ι where
  rate i j := (rates.sharedActivity p i j + C i j) / p.probability i
  diagonal_zero i := by
    have hC : C i i = 0 := by
      have h := hanti i i
      linarith
    rw [rates.sharedActivity_self p i, hC, add_zero, zero_div]
  offDiagonal_positive i j hij := by
    have h := (abs_lt.mp (hsmall i j hij)).1
    exact div_pos (by linarith) (p.positive i)

theorem withCirculation_edgeActivity (p : StrictProbabilityDistribution ι) (C : ι → ι → ℝ)
    (hanti : ∀ i j, C i j = -C j i)
    (hsmall : ∀ i j, i ≠ j → |C i j| < rates.sharedActivity p i j) (i j : ι) :
    (rates.withCirculation p C hanti hsmall).edgeActivity p i j
      = rates.sharedActivity p i j + C i j := by
  change p.probability i * ((rates.sharedActivity p i j + C i j) / p.probability i) = _
  exact mul_div_cancel₀ _ (p.positive i).ne'

/-- The new rates keep the shared activity. -/
theorem withCirculation_sharedActivity (p : StrictProbabilityDistribution ι) (C : ι → ι → ℝ)
    (hanti : ∀ i j, C i j = -C j i)
    (hsmall : ∀ i j, i ≠ j → |C i j| < rates.sharedActivity p i j) (i j : ι) :
    (rates.withCirculation p C hanti hsmall).sharedActivity p i j
      = rates.sharedActivity p i j := by
  rw [sharedActivity, withCirculation_edgeActivity, withCirculation_edgeActivity,
    rates.sharedActivity_symm p j i, hanti j i]
  ring

/-- The new rates carry exactly the chosen circulation. -/
theorem withCirculation_circulation (p : StrictProbabilityDistribution ι) (C : ι → ι → ℝ)
    (hanti : ∀ i j, C i j = -C j i)
    (hsmall : ∀ i j, i ≠ j → |C i j| < rates.sharedActivity p i j) (i j : ι) :
    (rates.withCirculation p C hanti hsmall).circulation p i j = C i j := by
  rw [circulation, withCirculation_edgeActivity, withCirculation_edgeActivity,
    rates.sharedActivity_symm p j i, hanti j i]
  ring

/-- A CIRCULATION KEEPS THE STATE: with the shared activity fixed, `p` is at rest under the new
rates exactly when every row of the chosen circulation sums to zero. -/
theorem withCirculation_stationary_iff (p : StrictProbabilityDistribution ι) (C : ι → ι → ℝ)
    (hanti : ∀ i j, C i j = -C j i)
    (hsmall : ∀ i j, i ≠ j → |C i j| < rates.sharedActivity p i j) :
    (rates.withCirculation p C hanti hsmall).Stationary p ↔ ∀ i, ∑ j, C i j = 0 := by
  rw [stationary_iff_circulation_rowSum_zero]
  simp_rw [rates.withCirculation_circulation p C hanti hsmall]

/-- Any rates are their own reversible part with their own circulation put back. -/
theorem rate_eq_shared_add_circulation_div (p : StrictProbabilityDistribution ι) (i j : ι) :
    rates.rate i j
      = (rates.sharedActivity p i j + rates.circulation p i j) / p.probability i := by
  rw [← rates.edgeActivity_eq_shared_add_circulation p i j, edgeActivity]
  exact (mul_div_cancel_left₀ _ (p.positive i).ne').symm

/-! ## The price of a circulation -/

section Price

variable [DecidableEq ι]

/-- THE PRICE ON ONE BOND: the entropy production of a bond is at least its squared current over
its shared activity. -/
theorem sq_probabilityCurrent_div_sharedActivity_le_pairEntropyProduction
    (p : StrictProbabilityDistribution ι) (i j : ι) :
    rates.probabilityCurrent p i j ^ 2 / rates.sharedActivity p i j
      ≤ rates.pairEntropyProduction p i j := by
  by_cases hij : i = j
  · subst hij
    simp [pairEntropyProduction, probabilityCurrent]
  · rw [pairEntropyProduction, if_neg hij]
    have ha := rates.edgeActivity_positive p hij
    have hb := rates.edgeActivity_positive p (Ne.symm hij)
    have h := two_mul_sq_div_add_le_sub_mul_log_sub ha hb
    have e : rates.probabilityCurrent p i j ^ 2 / rates.sharedActivity p i j
        = 2 * (rates.edgeActivity p i j - rates.edgeActivity p j i) ^ 2
          / (rates.edgeActivity p i j + rates.edgeActivity p j i) := by
      unfold probabilityCurrent sharedActivity
      rw [div_div_eq_mul_div]
      ring
    rw [e]
    exact h

/-- THE PRICE OF A CIRCULATION: the entropy production is at least the sum over bonds of the
squared current over the shared activity (each bond counted once). -/
theorem half_sum_sq_current_div_shared_le_entropyProduction
    (p : StrictProbabilityDistribution ι) :
    (1 / 2 : ℝ) * ∑ i, ∑ j, rates.probabilityCurrent p i j ^ 2 / rates.sharedActivity p i j
      ≤ rates.entropyProduction p := by
  unfold entropyProduction
  apply mul_le_mul_of_nonneg_left _ (by norm_num)
  exact Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ =>
    rates.sq_probabilityCurrent_div_sharedActivity_le_pairEntropyProduction p i j

/-- The same price in the circulation itself. -/
theorem two_mul_sum_sq_circulation_div_shared_le_entropyProduction
    (p : StrictProbabilityDistribution ι) :
    2 * ∑ i, ∑ j, rates.circulation p i j ^ 2 / rates.sharedActivity p i j
      ≤ rates.entropyProduction p := by
  have h := rates.half_sum_sq_current_div_shared_le_entropyProduction p
  have e : (1 / 2 : ℝ) * ∑ i, ∑ j,
        rates.probabilityCurrent p i j ^ 2 / rates.sharedActivity p i j
      = 2 * ∑ i, ∑ j, rates.circulation p i j ^ 2 / rates.sharedActivity p i j := by
    simp_rw [rates.probabilityCurrent_eq_two_mul_circulation p, Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    apply Finset.sum_congr rfl
    intro j _
    ring
  rw [e] at h
  exact h

/-- The exact price on one bond: four times the circulation times the inverse hyperbolic
tangent of the circulation over the shared activity. -/
theorem pairEntropyProduction_eq_four_mul_circulation_mul_artanh
    (p : StrictProbabilityDistribution ι) {i j : ι} (hij : i ≠ j) :
    rates.pairEntropyProduction p i j
      = 4 * rates.circulation p i j
          * Real.artanh (rates.circulation p i j / rates.sharedActivity p i j) := by
  have ha := rates.edgeActivity_positive p hij
  have hb := rates.edgeActivity_positive p (Ne.symm hij)
  have hs := rates.sharedActivity_pos p hij
  have habs := rates.abs_circulation_lt_sharedActivity p hij
  have hx : |rates.circulation p i j / rates.sharedActivity p i j| < 1 := by
    rw [abs_div, abs_of_pos hs, div_lt_one hs]
    exact habs
  have hmem : rates.circulation p i j / rates.sharedActivity p i j ∈ Set.Icc (-1 : ℝ) 1 :=
    ⟨(abs_lt.mp hx).1.le, (abs_lt.mp hx).2.le⟩
  have h1 : 1 + rates.circulation p i j / rates.sharedActivity p i j
      = rates.edgeActivity p i j / rates.sharedActivity p i j := by
    rw [rates.edgeActivity_eq_shared_add_circulation p i j, add_div, div_self hs.ne']
  have h2 : 1 - rates.circulation p i j / rates.sharedActivity p i j
      = rates.edgeActivity p j i / rates.sharedActivity p i j := by
    rw [rates.edgeActivity_eq_shared_add_circulation p j i, rates.sharedActivity_symm p j i,
      rates.circulation_antisymm p j i, ← sub_eq_add_neg, sub_div, div_self hs.ne']
  rw [Real.artanh_eq_half_log hmem, h1, h2, div_div_div_cancel_right₀ hs.ne',
    Real.log_div ha.ne' hb.ne', pairEntropyProduction, if_neg hij,
    rates.probabilityCurrent_eq_two_mul_circulation p i j, thermodynamicForce]
  ring

/-- No entropy is produced exactly when there is no circulation. -/
theorem entropyProduction_eq_zero_iff_circulation_zero (p : StrictProbabilityDistribution ι) :
    rates.entropyProduction p = 0 ↔ ∀ i j, rates.circulation p i j = 0 := by
  rw [rates.entropyProduction_eq_zero_iff_edgeBalance p]
  unfold circulation
  constructor
  · intro h i j
    rw [h i j]
    ring
  · intro h i j
    have hij := h i j
    linarith

end Price

/-! ## The fall to a state at rest that carries a current -/

omit [Fintype ι] in
theorem rate_nonneg (i j : ι) : 0 ≤ rates.rate i j := by
  by_cases hij : i = j
  · subst hij
    rw [rates.diagonal_zero i]
  · exact (rates.offDiagonal_positive i j hij).le

/-- At rest, what flows into a state equals what flows out of it. -/
theorem inflow_eq_outflow_of_stationary (rest : StrictProbabilityDistribution ι)
    (hstat : rates.Stationary rest) (i : ι) :
    ∑ j, rest.probability j * rates.rate j i = ∑ j, rest.probability i * rates.rate i j := by
  have hi := hstat i
  unfold probabilityVelocity at hi
  rw [Finset.sum_sub_distrib] at hi
  linarith

/-- The contrast of two distributions between two states: `(p i / rest i) / (p j / rest j)`. -/
noncomputable def ratioContrast (p rest : StrictProbabilityDistribution ι) (i j : ι) : ℝ :=
  (p.probability i * rest.probability j) / (rest.probability i * p.probability j)

theorem ratioContrast_pos (p rest : StrictProbabilityDistribution ι) (i j : ι) :
    0 < ratioContrast p rest i j :=
  div_pos (mul_pos (p.positive i) (rest.positive j)) (mul_pos (rest.positive i) (p.positive j))

theorem log_ratioContrast (p rest : StrictProbabilityDistribution ι) (i j : ι) :
    Real.log (ratioContrast p rest i j)
      = equilibriumLogDensity p rest i - equilibriumLogDensity p rest j := by
  unfold ratioContrast equilibriumLogDensity
  have hpi := (p.positive i).ne'
  have hpj := (p.positive j).ne'
  have hqi := (rest.positive i).ne'
  have hqj := (rest.positive j).ne'
  rw [Real.log_div (mul_ne_zero hpi hqj) (mul_ne_zero hqi hpj), Real.log_mul hpi hqj,
    Real.log_mul hqi hpj, Real.log_div hpi hqi, Real.log_div hpj hqj]
  ring

/-- The velocity of the relative entropy as a sum over directed bonds (any reference). -/
theorem relativeEntropyVelocity_eq_sum_flow_mul_logDensity_sub
    (p rest : StrictProbabilityDistribution ι) :
    rates.relativeEntropyVelocity p rest
      = ∑ i, ∑ j, p.probability j * rates.rate j i
          * (equilibriumLogDensity p rest i - equilibriumLogDensity p rest j) := by
  unfold relativeEntropyVelocity probabilityVelocity
  simp_rw [Finset.sum_mul, sub_mul, mul_sub, Finset.sum_sub_distrib]
  congr 1
  rw [Finset.sum_comm]

/-- At rest, the contrast-weighted flow balances the plain flow. -/
theorem sum_flow_mul_ratioContrast_sub_one_eq_zero (p rest : StrictProbabilityDistribution ι)
    (hstat : rates.Stationary rest) :
    ∑ i, ∑ j, p.probability j * rates.rate j i * (ratioContrast p rest i j - 1) = 0 := by
  have key : ∀ i j, p.probability j * rates.rate j i * ratioContrast p rest i j
      = p.probability i / rest.probability i * (rest.probability j * rates.rate j i) := by
    intro i j
    unfold ratioContrast
    have hpj := (p.positive j).ne'
    have hqi := (rest.positive i).ne'
    field_simp
  have h1 : ∑ i, ∑ j, p.probability j * rates.rate j i * ratioContrast p rest i j
      = ∑ i, ∑ j, p.probability i * rates.rate i j := by
    apply Finset.sum_congr rfl
    intro i _
    simp_rw [key i]
    rw [← Finset.mul_sum, rates.inflow_eq_outflow_of_stationary rest hstat i, Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro j _
    have hqi := (rest.positive i).ne'
    field_simp
  have h2 : ∑ i, ∑ j, p.probability j * rates.rate j i
      = ∑ i, ∑ j, p.probability i * rates.rate i j := Finset.sum_comm
  simp_rw [mul_sub, mul_one, Finset.sum_sub_distrib]
  rw [h1, h2, sub_self]

/-- THE FALL TO REST WITH A CURRENT (identity): if `rest` is at rest under the rates, with or
without detailed balance, the relative entropy to it moves at minus a sum of non-negative
terms, one per directed bond. -/
theorem relativeEntropyVelocity_eq_neg_sum_logGap (p rest : StrictProbabilityDistribution ι)
    (hstat : rates.Stationary rest) :
    rates.relativeEntropyVelocity p rest
      = -∑ i, ∑ j, p.probability j * rates.rate j i * logGap (ratioContrast p rest i j) := by
  rw [rates.relativeEntropyVelocity_eq_sum_flow_mul_logDensity_sub p rest]
  have hzero := rates.sum_flow_mul_ratioContrast_sub_one_eq_zero p rest hstat
  have hterm : ∀ i j, p.probability j * rates.rate j i * logGap (ratioContrast p rest i j)
      = p.probability j * rates.rate j i * (ratioContrast p rest i j - 1)
        - p.probability j * rates.rate j i
          * (equilibriumLogDensity p rest i - equilibriumLogDensity p rest j) := by
    intro i j
    rw [← log_ratioContrast p rest i j]
    unfold logGap
    ring
  simp_rw [hterm, Finset.sum_sub_distrib]
  rw [hzero]
  ring

theorem flow_mul_logGap_nonneg (p rest : StrictProbabilityDistribution ι) (i j : ι) :
    0 ≤ p.probability j * rates.rate j i * logGap (ratioContrast p rest i j) :=
  mul_nonneg (mul_nonneg (p.positive j).le (rates.rate_nonneg j i))
    (logGap_nonneg (ratioContrast_pos p rest i j))

/-- THE FALL TO REST WITH A CURRENT (sign): the relative entropy to a state at rest never
grows, whether or not a current flows in that state. -/
theorem relativeEntropyVelocity_nonpositive_of_stationary
    (p rest : StrictProbabilityDistribution ι) (hstat : rates.Stationary rest) :
    rates.relativeEntropyVelocity p rest ≤ 0 := by
  rw [rates.relativeEntropyVelocity_eq_neg_sum_logGap p rest hstat, neg_nonpos]
  exact Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ =>
    rates.flow_mul_logGap_nonneg p rest i j

/-- ... and it stands still only at the state at rest itself. -/
theorem relativeEntropyVelocity_eq_zero_iff_of_stationary
    (p rest : StrictProbabilityDistribution ι) (hstat : rates.Stationary rest) :
    rates.relativeEntropyVelocity p rest = 0 ↔ ∀ i, p.probability i = rest.probability i := by
  constructor
  · intro h
    rw [rates.relativeEntropyVelocity_eq_neg_sum_logGap p rest hstat, neg_eq_zero] at h
    have h1 := (Finset.sum_eq_zero_iff_of_nonneg
      (fun i _ => Finset.sum_nonneg fun j _ => rates.flow_mul_logGap_nonneg p rest i j)).mp h
    have hcross : ∀ i j, p.probability i * rest.probability j
        = rest.probability i * p.probability j := by
      intro i j
      by_cases hij : i = j
      · subst hij
        ring
      · have h2 := (Finset.sum_eq_zero_iff_of_nonneg
          (fun j _ => rates.flow_mul_logGap_nonneg p rest i j)).mp
            (h1 i (Finset.mem_univ i)) j (Finset.mem_univ j)
        have hflow : 0 < p.probability j * rates.rate j i :=
          mul_pos (p.positive j) (rates.offDiagonal_positive j i (Ne.symm hij))
        have hgap : logGap (ratioContrast p rest i j) = 0 := by
          rcases mul_eq_zero.mp h2 with h3 | h3
          · exact absurd h3 hflow.ne'
          · exact h3
        have hone := (logGap_eq_zero_iff (ratioContrast_pos p rest i j)).mp hgap
        unfold ratioContrast at hone
        have hden : rest.probability i * p.probability j ≠ 0 :=
          mul_ne_zero (rest.positive i).ne' (p.positive j).ne'
        rw [div_eq_one_iff_eq hden] at hone
        exact hone
    intro i
    have hsum : ∑ j, p.probability i * rest.probability j
        = ∑ j, rest.probability i * p.probability j :=
      Finset.sum_congr rfl (fun j _ => hcross i j)
    rw [← Finset.mul_sum, ← Finset.mul_sum, rest.total, p.total, mul_one, mul_one] at hsum
    exact hsum
  · intro h
    unfold relativeEntropyVelocity equilibriumLogDensity
    apply Finset.sum_eq_zero
    intro i _
    rw [h i, div_self (rest.positive i).ne', Real.log_one, mul_zero]

/-- The same along a trajectory of the master equation: the derivative of the relative entropy
to a state at rest. -/
theorem relativeEntropyAlong_hasDerivAt_of_stationary
    (p rest : StrictProbabilityDistribution ι) (hstat : rates.Stationary rest)
    (trajectory : ℝ → ι → ℝ) (t : ℝ)
    (hvalue : ∀ i, trajectory t i = p.probability i)
    (hfollows : ∀ i, HasDerivAt (fun s => trajectory s i) (rates.probabilityVelocity p i) t) :
    HasDerivAt (fun s => relativeEntropyAlong trajectory rest s)
      (-∑ i, ∑ j, p.probability j * rates.rate j i * logGap (ratioContrast p rest i j)) t := by
  rw [← rates.relativeEntropyVelocity_eq_neg_sum_logGap p rest hstat]
  exact rates.relativeEntropyAlong_hasDerivAt p rest trajectory t hvalue hfollows

theorem relativeEntropyAlong_deriv_nonpositive_of_stationary
    (p rest : StrictProbabilityDistribution ι) (hstat : rates.Stationary rest)
    (trajectory : ℝ → ι → ℝ) (t : ℝ)
    (hvalue : ∀ i, trajectory t i = p.probability i)
    (hfollows : ∀ i, HasDerivAt (fun s => trajectory s i) (rates.probabilityVelocity p i) t) :
    deriv (fun s => relativeEntropyAlong trajectory rest s) t ≤ 0 := by
  rw [(rates.relativeEntropyAlong_hasDerivAt p rest trajectory t hvalue hfollows).deriv]
  exact rates.relativeEntropyVelocity_nonpositive_of_stationary p rest hstat

/-! ## The split: what the fall pays and what the current pays -/

/-- The housekeeping part of the entropy production of `p` relative to a reference `rest`:
what the traffic of `p` pays for the one-way bias the reference sees on each bond. -/
noncomputable def housekeepingRate (p rest : StrictProbabilityDistribution ι) : ℝ :=
  ∑ i, ∑ j, p.probability i * rates.rate i j
    * Real.log ((rest.probability i * rates.rate i j) / (rest.probability j * rates.rate j i))

/-- One directed bond's traffic times its force, split by any reference. -/
theorem activity_mul_force_eq_split (p rest : StrictProbabilityDistribution ι) (i j : ι) :
    rates.edgeActivity p i j
        * (Real.log (rates.edgeActivity p i j) - Real.log (rates.edgeActivity p j i))
      = p.probability i * rates.rate i j
          * (equilibriumLogDensity p rest i - equilibriumLogDensity p rest j)
        + p.probability i * rates.rate i j
          * Real.log ((rest.probability i * rates.rate i j)
              / (rest.probability j * rates.rate j i)) := by
  by_cases hij : i = j
  · subst hij
    simp [edgeActivity, rates.diagonal_zero]
  · have hqij := (rates.offDiagonal_positive i j hij).ne'
    have hqji := (rates.offDiagonal_positive j i (Ne.symm hij)).ne'
    have hpi := (p.positive i).ne'
    have hpj := (p.positive j).ne'
    have hri := (rest.positive i).ne'
    have hrj := (rest.positive j).ne'
    unfold edgeActivity equilibriumLogDensity
    rw [Real.log_mul hpi hqij, Real.log_mul hpj hqji, Real.log_div hpi hri,
      Real.log_div hpj hrj, Real.log_div (mul_ne_zero hri hqij) (mul_ne_zero hrj hqji),
      Real.log_mul hri hqij, Real.log_mul hrj hqji]
    ring

theorem relativeEntropyVelocity_self (p : StrictProbabilityDistribution ι) :
    rates.relativeEntropyVelocity p p = 0 := by
  unfold relativeEntropyVelocity equilibriumLogDensity
  apply Finset.sum_eq_zero
  intro i _
  rw [div_self (p.positive i).ne', Real.log_one, mul_zero]

/-- Under detailed balance with the reference there is no housekeeping part. -/
theorem housekeepingRate_eq_zero_of_detailedBalance (p rest : StrictProbabilityDistribution ι)
    (hbalance : rates.DetailedBalance rest) : rates.housekeepingRate p rest = 0 := by
  unfold housekeepingRate
  apply Finset.sum_eq_zero
  intro i _
  apply Finset.sum_eq_zero
  intro j _
  rw [hbalance i j]
  have hlog : Real.log ((rest.probability j * rates.rate j i)
      / (rest.probability j * rates.rate j i)) = 0 := by
    rcases eq_or_ne (rest.probability j * rates.rate j i) 0 with h | h
    · rw [h, div_zero, Real.log_zero]
    · rw [div_self h, Real.log_one]
  rw [hlog, mul_zero]

/-- With a reference at rest the housekeeping part is never negative. -/
theorem housekeepingRate_nonneg_of_stationary (p rest : StrictProbabilityDistribution ι)
    (hstat : rates.Stationary rest) : 0 ≤ rates.housekeepingRate p rest := by
  have hterm : ∀ i j, p.probability i * rates.rate i j
        - p.probability i / rest.probability i * (rest.probability j * rates.rate j i)
      ≤ p.probability i * rates.rate i j
        * Real.log ((rest.probability i * rates.rate i j)
            / (rest.probability j * rates.rate j i)) := by
    intro i j
    by_cases hij : i = j
    · subst hij
      simp [rates.diagonal_zero]
    · have hqij := rates.offDiagonal_positive i j hij
      have hqji := rates.offDiagonal_positive j i (Ne.symm hij)
      have hy : 0 < (rest.probability i * rates.rate i j)
          / (rest.probability j * rates.rate j i) :=
        div_pos (mul_pos (rest.positive i) hqij) (mul_pos (rest.positive j) hqji)
      have hlog := Real.one_sub_inv_le_log_of_pos hy
      have hw : 0 ≤ p.probability i * rates.rate i j := (mul_pos (p.positive i) hqij).le
      have h := mul_le_mul_of_nonneg_left hlog hw
      have e : p.probability i * rates.rate i j
            * (1 - ((rest.probability i * rates.rate i j)
                / (rest.probability j * rates.rate j i))⁻¹)
          = p.probability i * rates.rate i j
            - p.probability i / rest.probability i
              * (rest.probability j * rates.rate j i) := by
        have hri := (rest.positive i).ne'
        have hq := hqij.ne'
        have hrj := (rest.positive j).ne'
        have hq' := hqji.ne'
        field_simp
      rw [e] at h
      exact h
  have hsum : ∑ i, ∑ j, (p.probability i * rates.rate i j
        - p.probability i / rest.probability i * (rest.probability j * rates.rate j i))
      = 0 := by
    apply Finset.sum_eq_zero
    intro i _
    have hi : ∑ j, p.probability i / rest.probability i
          * (rest.probability j * rates.rate j i)
        = ∑ j, p.probability i * rates.rate i j := by
      rw [← Finset.mul_sum, rates.inflow_eq_outflow_of_stationary rest hstat i,
        Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro j _
      have hri := (rest.positive i).ne'
      field_simp
    rw [Finset.sum_sub_distrib, hi, sub_self]
  unfold housekeepingRate
  calc (0 : ℝ) = ∑ i, ∑ j, (p.probability i * rates.rate i j
        - p.probability i / rest.probability i * (rest.probability j * rates.rate j i)) :=
        hsum.symm
    _ ≤ _ := Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => hterm i j

section Split

variable [DecidableEq ι]

/-- The entropy production as a sum over directed bonds of traffic times force. -/
theorem entropyProduction_eq_sum_activity_mul_force (p : StrictProbabilityDistribution ι) :
    rates.entropyProduction p
      = ∑ i, ∑ j, rates.edgeActivity p i j
          * (Real.log (rates.edgeActivity p i j) - Real.log (rates.edgeActivity p j i)) := by
  have hpair : ∀ i j, rates.pairEntropyProduction p i j
      = rates.edgeActivity p i j
          * (Real.log (rates.edgeActivity p i j) - Real.log (rates.edgeActivity p j i))
        + rates.edgeActivity p j i
          * (Real.log (rates.edgeActivity p j i) - Real.log (rates.edgeActivity p i j)) := by
    intro i j
    by_cases hij : i = j
    · subst hij
      simp [pairEntropyProduction]
    · rw [pairEntropyProduction, if_neg hij]
      unfold probabilityCurrent thermodynamicForce
      ring
  have hswap : ∑ i, ∑ j, rates.edgeActivity p j i
        * (Real.log (rates.edgeActivity p j i) - Real.log (rates.edgeActivity p i j))
      = ∑ i, ∑ j, rates.edgeActivity p i j
        * (Real.log (rates.edgeActivity p i j) - Real.log (rates.edgeActivity p j i)) :=
    Finset.sum_comm
  unfold entropyProduction
  simp_rw [hpair, Finset.sum_add_distrib]
  rw [hswap]
  ring

/-- THE SPLIT (any reference): the entropy production of `p` is minus the velocity of its
relative entropy to the reference, plus the housekeeping part. -/
theorem entropyProduction_eq_excess_add_housekeeping
    (p rest : StrictProbabilityDistribution ι) :
    rates.entropyProduction p
      = -rates.relativeEntropyVelocity p rest + rates.housekeepingRate p rest := by
  have hswap : ∑ i, ∑ j, p.probability j * rates.rate j i
        * (equilibriumLogDensity p rest i - equilibriumLogDensity p rest j)
      = -∑ i, ∑ j, p.probability i * rates.rate i j
        * (equilibriumLogDensity p rest i - equilibriumLogDensity p rest j) := by
    refine Finset.sum_comm.trans ?_
    rw [← Finset.sum_neg_distrib]
    apply Finset.sum_congr rfl
    intro i _
    rw [← Finset.sum_neg_distrib]
    apply Finset.sum_congr rfl
    intro j _
    ring
  rw [rates.entropyProduction_eq_sum_activity_mul_force p,
    rates.relativeEntropyVelocity_eq_sum_flow_mul_logDensity_sub p rest, hswap]
  simp_rw [rates.activity_mul_force_eq_split p rest, Finset.sum_add_distrib]
  unfold housekeepingRate
  ring

/-- At the reference itself the housekeeping part is the whole entropy production. -/
theorem housekeepingRate_self (p : StrictProbabilityDistribution ι) :
    rates.housekeepingRate p p = rates.entropyProduction p := by
  have h := rates.entropyProduction_eq_excess_add_housekeeping p p
  rw [rates.relativeEntropyVelocity_self p] at h
  linarith

/-- THE SPLIT (reference at rest): both parts are non-negative, so the entropy production of
any `p` is at least each of them. -/
theorem entropyProduction_ge_parts_of_stationary (p rest : StrictProbabilityDistribution ι)
    (hstat : rates.Stationary rest) :
    0 ≤ -rates.relativeEntropyVelocity p rest ∧ 0 ≤ rates.housekeepingRate p rest ∧
      -rates.relativeEntropyVelocity p rest ≤ rates.entropyProduction p ∧
      rates.housekeepingRate p rest ≤ rates.entropyProduction p := by
  have h1 := rates.relativeEntropyVelocity_nonpositive_of_stationary p rest hstat
  have h2 := rates.housekeepingRate_nonneg_of_stationary p rest hstat
  have h3 := rates.entropyProduction_eq_excess_add_housekeeping p rest
  refine ⟨by linarith, h2, by linarith, by linarith⟩

end Split

/-! ## Two readings of one traffic: the lagged correlation and its two halves -/

/-- The rate of change, at lag zero, of the correlation between `f` now and `g` a moment
later, in the state `p`: `∑ i, p i * f i * (generator applied to g) i`. -/
def lagRate (p : StrictProbabilityDistribution ι) (f g : ι → ℝ) : ℝ :=
  ∑ i, p.probability i * f i * ∑ j, rates.rate i j * (g j - g i)

theorem lagRate_eq_sum_edgeActivity (p : StrictProbabilityDistribution ι) (f g : ι → ℝ) :
    rates.lagRate p f g = ∑ i, ∑ j, rates.edgeActivity p i j * (f i * (g j - g i)) := by
  unfold lagRate edgeActivity
  apply Finset.sum_congr rfl
  intro i _
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j _
  ring

/-- Against a table that is the same read both ways, only the shared activity counts. -/
theorem sum_sharedActivity_mul_symm (p : StrictProbabilityDistribution ι) (W : ι → ι → ℝ)
    (hW : ∀ i j, W i j = W j i) :
    ∑ i, ∑ j, rates.sharedActivity p i j * W i j
      = ∑ i, ∑ j, rates.edgeActivity p i j * W i j := by
  have hswap : ∑ i, ∑ j, rates.edgeActivity p j i * W i j
      = ∑ i, ∑ j, rates.edgeActivity p i j * W i j := by
    refine Finset.sum_comm.trans ?_
    apply Finset.sum_congr rfl
    intro i _
    apply Finset.sum_congr rfl
    intro j _
    rw [hW j i]
  have e : ∀ i j, rates.sharedActivity p i j * W i j
      = (rates.edgeActivity p i j * W i j + rates.edgeActivity p j i * W i j) / 2 := by
    intro i j
    unfold sharedActivity
    ring
  simp_rw [e, ← Finset.sum_div, Finset.sum_add_distrib]
  rw [hswap]
  ring

/-- At rest, the traffic carries no net change of any observable. -/
theorem sum_edgeActivity_mul_sub_eq_zero_of_stationary (rest : StrictProbabilityDistribution ι)
    (hstat : rates.Stationary rest) (φ : ι → ℝ) :
    ∑ i, ∑ j, rates.edgeActivity rest i j * (φ j - φ i) = 0 := by
  have h1 : ∑ i, ∑ j, rates.edgeActivity rest i j * φ j
      = ∑ i, ∑ j, rates.edgeActivity rest i j * φ i := by
    refine Finset.sum_comm.trans ?_
    apply Finset.sum_congr rfl
    intro i _
    rw [← Finset.sum_mul, ← Finset.sum_mul]
    unfold edgeActivity
    rw [rates.inflow_eq_outflow_of_stationary rest hstat i]
  simp_rw [mul_sub, Finset.sum_sub_distrib]
  rw [h1, sub_self]

/-- THE ANTISYMMETRIC HALF IS THE CURRENT (any state): the lagged correlation read forward
minus the same read backward is the current, paired with the two observables. -/
theorem lagRate_sub_lagRate_swap (p : StrictProbabilityDistribution ι) (f g : ι → ℝ) :
    rates.lagRate p f g - rates.lagRate p g f
      = ∑ i, ∑ j, rates.probabilityCurrent p i j * (f i * g j) := by
  rw [lagRate_eq_sum_edgeActivity, lagRate_eq_sum_edgeActivity]
  have hswap : ∑ i, ∑ j, rates.edgeActivity p i j * (g i * f j)
      = ∑ i, ∑ j, rates.edgeActivity p j i * (f i * g j) := by
    refine Finset.sum_comm.trans ?_
    apply Finset.sum_congr rfl
    intro i _
    apply Finset.sum_congr rfl
    intro j _
    ring
  have e1 : ∑ i, ∑ j, rates.edgeActivity p i j * (f i * (g j - g i))
        - ∑ i, ∑ j, rates.edgeActivity p i j * (g i * (f j - f i))
      = ∑ i, ∑ j, rates.edgeActivity p i j * (f i * g j)
        - ∑ i, ∑ j, rates.edgeActivity p i j * (g i * f j) := by
    simp only [← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro i _
    apply Finset.sum_congr rfl
    intro j _
    ring
  rw [e1, hswap]
  simp only [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  unfold probabilityCurrent
  ring

theorem sharedActivity_nonneg (p : StrictProbabilityDistribution ι) (i j : ι) :
    0 ≤ rates.sharedActivity p i j := by
  by_cases hij : i = j
  · subst hij
    rw [rates.sharedActivity_self p i]
  · exact (rates.sharedActivity_pos p hij).le

/-- THE SYMMETRIC HALF IS THE SHAPE (state at rest): the lagged correlation read forward plus
the same read backward is fixed by the shared activity alone. The circulation does not enter. -/
theorem lagRate_add_lagRate_swap_of_stationary (rest : StrictProbabilityDistribution ι)
    (hstat : rates.Stationary rest) (f g : ι → ℝ) :
    rates.lagRate rest f g + rates.lagRate rest g f
      = -∑ i, ∑ j, rates.sharedActivity rest i j * ((f i - f j) * (g i - g j)) := by
  have hsym : ∑ i, ∑ j, rates.sharedActivity rest i j * ((f i - f j) * (g i - g j))
      = ∑ i, ∑ j, rates.edgeActivity rest i j * ((f i - f j) * (g i - g j)) :=
    rates.sum_sharedActivity_mul_symm rest (fun i j => (f i - f j) * (g i - g j))
      (by
        intro i j
        show (f i - f j) * (g i - g j) = (f j - f i) * (g j - g i)
        ring)
  have hzero : ∑ i, ∑ j, rates.edgeActivity rest i j * (f j * g j - f i * g i) = 0 :=
    rates.sum_edgeActivity_mul_sub_eq_zero_of_stationary rest hstat (fun i => f i * g i)
  have e : ∑ i, ∑ j, rates.edgeActivity rest i j * (f i * (g j - g i))
        + ∑ i, ∑ j, rates.edgeActivity rest i j * (g i * (f j - f i))
      = ∑ i, ∑ j, (rates.edgeActivity rest i j * (f j * g j - f i * g i)
          - rates.edgeActivity rest i j * ((f i - f j) * (g i - g j))) := by
    simp only [← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    apply Finset.sum_congr rfl
    intro j _
    ring
  rw [lagRate_eq_sum_edgeActivity, lagRate_eq_sum_edgeActivity, hsym, e]
  simp_rw [Finset.sum_sub_distrib]
  rw [hzero, zero_sub]

theorem lagRate_self_of_stationary (rest : StrictProbabilityDistribution ι)
    (hstat : rates.Stationary rest) (f : ι → ℝ) :
    rates.lagRate rest f f
      = -(1 / 2) * ∑ i, ∑ j, rates.sharedActivity rest i j * (f i - f j) ^ 2 := by
  have h := rates.lagRate_add_lagRate_swap_of_stationary rest hstat f f
  have e : ∑ i, ∑ j, rates.sharedActivity rest i j * ((f i - f j) * (f i - f j))
      = ∑ i, ∑ j, rates.sharedActivity rest i j * (f i - f j) ^ 2 := by
    apply Finset.sum_congr rfl
    intro i _
    apply Finset.sum_congr rfl
    intro j _
    ring
  rw [e] at h
  linarith

theorem lagRate_self_nonpositive_of_stationary (rest : StrictProbabilityDistribution ι)
    (hstat : rates.Stationary rest) (f : ι → ℝ) : rates.lagRate rest f f ≤ 0 := by
  rw [rates.lagRate_self_of_stationary rest hstat f]
  have hsum : 0 ≤ ∑ i, ∑ j, rates.sharedActivity rest i j * (f i - f j) ^ 2 :=
    Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ =>
      mul_nonneg (rates.sharedActivity_nonneg rest i j) (sq_nonneg _)
  linarith

/-- ONLY A TIME-ORDERED READING SEES THE CURRENT: the lagged correlations read the same
forward and backward, for every pair of observables, exactly under detailed balance. -/
theorem lagRate_symm_iff_detailedBalance [DecidableEq ι] (p : StrictProbabilityDistribution ι) :
    (∀ f g : ι → ℝ, rates.lagRate p f g = rates.lagRate p g f) ↔ rates.DetailedBalance p := by
  constructor
  · intro hsymm a b
    have h := rates.lagRate_sub_lagRate_swap p (fun i => if i = a then (1 : ℝ) else 0)
      (fun j => if j = b then (1 : ℝ) else 0)
    rw [hsymm, sub_self] at h
    have hsum : ∑ i, ∑ j, rates.probabilityCurrent p i j
          * ((if i = a then (1 : ℝ) else 0) * (if j = b then (1 : ℝ) else 0))
        = rates.probabilityCurrent p a b := by
      rw [Finset.sum_eq_single a]
      · rw [Finset.sum_eq_single b]
        · simp
        · intro j _ hj
          simp [hj]
        · intro hb
          exact absurd (Finset.mem_univ b) hb
      · intro i _ hi
        apply Finset.sum_eq_zero
        intro j _
        simp [hi]
      · intro ha
        exact absurd (Finset.mem_univ a) ha
    have hcur : rates.probabilityCurrent p a b = 0 := by
      rw [← hsum]
      exact h.symm
    unfold probabilityCurrent edgeActivity at hcur
    linarith
  · intro hbalance f g
    have h := rates.lagRate_sub_lagRate_swap p f g
    have hzero : ∑ i, ∑ j, rates.probabilityCurrent p i j * (f i * g j) = 0 := by
      apply Finset.sum_eq_zero
      intro i _
      apply Finset.sum_eq_zero
      intro j _
      have hcur : rates.probabilityCurrent p i j = 0 := by
        unfold probabilityCurrent edgeActivity
        rw [hbalance i j, sub_self]
      rw [hcur, zero_mul]
    rw [hzero] at h
    linarith

/-- EVERY TIME-ORDERED READING SPLITS IN TWO. At rest, the lagged reading of `f` then `g` is the
reading of the reversible medium with the same shared traffic, plus the circulation's own form.
The shared traffic does not enter the second part and the circulation does not enter the first. -/
theorem lagRate_eq_reversiblePart_add_circulation (rest : StrictProbabilityDistribution ι)
    (hstat : rates.Stationary rest) (f g : ι → ℝ) :
    rates.lagRate rest f g
      = (rates.reversiblePart rest).lagRate rest f g
        + ∑ i, ∑ j, rates.circulation rest i j * (f i * g j) := by
  have hrow := (rates.stationary_iff_circulation_rowSum_zero rest).mp hstat
  rw [rates.lagRate_eq_sum_edgeActivity rest f g,
    (rates.reversiblePart rest).lagRate_eq_sum_edgeActivity rest f g, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  have hsplit : ∀ j, rates.edgeActivity rest i j * (f i * (g j - g i))
      = (rates.reversiblePart rest).edgeActivity rest i j * (f i * (g j - g i))
        + rates.circulation rest i j * (f i * g j) - f i * g i * rates.circulation rest i j := by
    intro j
    rw [rates.reversiblePart_edgeActivity rest i j,
      rates.edgeActivity_eq_shared_add_circulation rest i j]
    ring
  simp_rw [hsplit]
  rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum, hrow i]
  ring

/-- In detailed balance the time-ordered reading is the reversible medium's own: nothing is added. -/
theorem lagRate_eq_reversiblePart_of_detailedBalance (rest : StrictProbabilityDistribution ι)
    (hbalance : rates.DetailedBalance rest) (f g : ι → ℝ) :
    rates.lagRate rest f g = (rates.reversiblePart rest).lagRate rest f g := by
  have hzero := (rates.detailedBalance_iff_circulation_zero rest).mp hbalance
  rw [rates.lagRate_eq_reversiblePart_add_circulation rest
    (rates.stationary_of_detailedBalance rest hbalance) f g]
  simp [hzero]

/-! ## A circulation laid on a medium: what it changes and what it leaves -/

/-- A circulation with rows summing to zero, laid on any rates, adds its own form to every
time-ordered reading and leaves the reversible medium's reading as it was. -/
theorem withCirculation_lagRate (rest : StrictProbabilityDistribution ι) (C : ι → ι → ℝ)
    (hanti : ∀ i j, C i j = -C j i)
    (hsmall : ∀ i j, i ≠ j → |C i j| < rates.sharedActivity rest i j)
    (hrow : ∀ i, ∑ j, C i j = 0) (f g : ι → ℝ) :
    (rates.withCirculation rest C hanti hsmall).lagRate rest f g
      = (rates.reversiblePart rest).lagRate rest f g + ∑ i, ∑ j, C i j * (f i * g j) := by
  have hstat := (rates.withCirculation_stationary_iff rest C hanti hsmall).mpr hrow
  rw [(rates.withCirculation rest C hanti hsmall).lagRate_eq_reversiblePart_add_circulation
    rest hstat f g]
  congr 1
  · rw [lagRate_eq_sum_edgeActivity, lagRate_eq_sum_edgeActivity]
    refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => ?_))
    rw [reversiblePart_edgeActivity, reversiblePart_edgeActivity,
      rates.withCirculation_sharedActivity rest C hanti hsmall]
  · refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => ?_))
    rw [rates.withCirculation_circulation rest C hanti hsmall]

section Laid

variable [DecidableEq ι]

/-- The price of the laid circulation, in its own entries and the shared traffic it was laid on. -/
theorem withCirculation_entropyProduction_ge (p : StrictProbabilityDistribution ι) (C : ι → ι → ℝ)
    (hanti : ∀ i j, C i j = -C j i)
    (hsmall : ∀ i j, i ≠ j → |C i j| < rates.sharedActivity p i j) :
    2 * ∑ i, ∑ j, C i j ^ 2 / rates.sharedActivity p i j
      ≤ (rates.withCirculation p C hanti hsmall).entropyProduction p := by
  have h := (rates.withCirculation p C hanti
    hsmall).two_mul_sum_sq_circulation_div_shared_le_entropyProduction p
  simp_rw [rates.withCirculation_circulation p C hanti hsmall,
    rates.withCirculation_sharedActivity p C hanti hsmall] at h
  exact h

/-- The laid circulation is free exactly when it is nothing. -/
theorem withCirculation_entropyProduction_eq_zero_iff (p : StrictProbabilityDistribution ι)
    (C : ι → ι → ℝ) (hanti : ∀ i j, C i j = -C j i)
    (hsmall : ∀ i j, i ≠ j → |C i j| < rates.sharedActivity p i j) :
    (rates.withCirculation p C hanti hsmall).entropyProduction p = 0 ↔ ∀ i j, C i j = 0 := by
  rw [entropyProduction_eq_zero_iff_circulation_zero]
  simp_rw [rates.withCirculation_circulation p C hanti hsmall]

end Laid

/-! ## The squared distance to the state at rest falls at a rate the circulation does not enter -/

/-- The squared (chi-square) distance of a trajectory point from the reference. -/
noncomputable def squaredDistanceAlong (trajectory : ℝ → ι → ℝ)
    (rest : StrictProbabilityDistribution ι) (t : ℝ) : ℝ :=
  ∑ i, (trajectory t i - rest.probability i) ^ 2 / rest.probability i

/-- The ratio to the reference, paired with the velocity, is a lagged correlation of the ratio
with itself in the reference state (any reference). -/
theorem sum_ratio_mul_probabilityVelocity_eq_lagRate (p rest : StrictProbabilityDistribution ι) :
    ∑ i, p.probability i / rest.probability i * rates.probabilityVelocity p i
      = rates.lagRate rest (fun i => p.probability i / rest.probability i)
          (fun i => p.probability i / rest.probability i) := by
  rw [lagRate_eq_sum_edgeActivity]
  unfold probabilityVelocity edgeActivity
  have h1 : ∀ i j, rest.probability i * rates.rate i j
        * (p.probability i / rest.probability i
          * (p.probability j / rest.probability j - p.probability i / rest.probability i))
      = p.probability j / rest.probability j * (p.probability i * rates.rate i j)
        - p.probability i / rest.probability i * (p.probability i * rates.rate i j) := by
    intro i j
    have hri := (rest.positive i).ne'
    field_simp
  simp_rw [h1, Finset.sum_sub_distrib, mul_sub, Finset.mul_sum, Finset.sum_sub_distrib]
  congr 1
  exact Finset.sum_comm

theorem sum_ratio_mul_probabilityVelocity_of_stationary
    (p rest : StrictProbabilityDistribution ι) (hstat : rates.Stationary rest) :
    ∑ i, p.probability i / rest.probability i * rates.probabilityVelocity p i
      = -(1 / 2) * ∑ i, ∑ j, rates.sharedActivity rest i j
          * (p.probability i / rest.probability i - p.probability j / rest.probability j) ^ 2 := by
  rw [rates.sum_ratio_mul_probabilityVelocity_eq_lagRate p rest]
  exact rates.lagRate_self_of_stationary rest hstat _

/-- THE SQUARED DISTANCE FALLS BY THE SHAPE ALONE: along the master equation, the squared
distance to a state at rest falls at a rate fixed by the shared activity of that state. Two
sets of rates with the same state at rest and the same shared activity give the same rate,
whatever their circulations. -/
theorem squaredDistanceAlong_hasDerivAt_of_stationary
    (p rest : StrictProbabilityDistribution ι) (hstat : rates.Stationary rest)
    (trajectory : ℝ → ι → ℝ) (t : ℝ)
    (hvalue : ∀ i, trajectory t i = p.probability i)
    (hfollows : ∀ i, HasDerivAt (fun s => trajectory s i) (rates.probabilityVelocity p i) t) :
    HasDerivAt (fun s => squaredDistanceAlong trajectory rest s)
      (-∑ i, ∑ j, rates.sharedActivity rest i j
          * (p.probability i / rest.probability i - p.probability j / rest.probability j) ^ 2)
      t := by
  have hterm : ∀ i, HasDerivAt
      (fun s => (trajectory s i - rest.probability i) ^ 2 / rest.probability i)
      (2 * (p.probability i / rest.probability i - 1) * rates.probabilityVelocity p i) t := by
    intro i
    have hsub := (hfollows i).sub_const (rest.probability i)
    have hpow := (hsub.fun_pow 2).div_const (rest.probability i)
    convert hpow using 1
    rw [hvalue i]
    have hri := (rest.positive i).ne'
    field_simp
    ring
  have hsum := HasDerivAt.fun_sum (u := Finset.univ) (fun i _ => hterm i)
  unfold squaredDistanceAlong
  convert hsum using 1
  have hmain := rates.sum_ratio_mul_probabilityVelocity_of_stationary p rest hstat
  have htotal := rates.probabilityVelocity_total_zero p
  have e : ∑ i, 2 * (p.probability i / rest.probability i - 1) * rates.probabilityVelocity p i
      = 2 * ∑ i, p.probability i / rest.probability i * rates.probabilityVelocity p i
        - 2 * ∑ i, rates.probabilityVelocity p i := by
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro i _
    ring
  rw [e, hmain, htotal]
  ring

/-! ## Counting: two states cannot carry a current at rest; three can -/

/-- TWO STATES CANNOT CARRY A CURRENT AT REST: on two states, a state at rest is in detailed
balance. -/
theorem detailedBalance_of_stationary_fin_two (twoRates : StrictFiniteMarkovRates (Fin 2))
    (p : StrictProbabilityDistribution (Fin 2)) (hstat : twoRates.Stationary p) :
    twoRates.DetailedBalance p := by
  have h0 := hstat 0
  unfold probabilityVelocity at h0
  rw [Fin.sum_univ_two] at h0
  have key : p.probability 0 * twoRates.rate 0 1 = p.probability 1 * twoRates.rate 1 0 := by
    linarith
  unfold DetailedBalance
  simp only [Fin.forall_fin_two]
  exact ⟨⟨trivial, key⟩, ⟨key.symm, trivial⟩⟩

end StrictFiniteMarkovRates

/-- The three-state loop: rate 2 one way round, rate 1 the other way. -/
noncomputable def threeLoopRates : StrictFiniteMarkovRates (Fin 3) where
  rate i j := if i = j then 0 else if j = i + 1 then 2 else 1
  diagonal_zero i := if_pos rfl
  offDiagonal_positive i j hij := by
    rw [if_neg hij]
    split_ifs <;> norm_num

/-- The uniform state on three states. -/
noncomputable def uniformThree : StrictProbabilityDistribution (Fin 3) where
  probability _ := 1 / 3
  positive _ := by norm_num
  total := by
    rw [Fin.sum_univ_three]
    norm_num

theorem fin_three_next_cases : ∀ i j : Fin 3, i ≠ j →
    (j = i + 1 ∧ i ≠ j + 1) ∨ (j ≠ i + 1 ∧ i = j + 1) := by decide

theorem threeLoopRates_edgeActivity (i j : Fin 3) :
    threeLoopRates.edgeActivity uniformThree i j
      = if i = j then 0 else if j = i + 1 then 2 / 3 else 1 / 3 := by
  show (1 / 3 : ℝ) * (if i = j then 0 else if j = i + 1 then 2 else 1) = _
  split_ifs <;> norm_num

/-- The three-state loop is at rest in the uniform state. -/
theorem threeLoopRates_stationary : threeLoopRates.Stationary uniformThree := by
  rw [StrictFiniteMarkovRates.stationary_iff_circulation_rowSum_zero]
  intro i
  unfold StrictFiniteMarkovRates.circulation
  simp_rw [threeLoopRates_edgeActivity]
  rw [Fin.sum_univ_three]
  fin_cases i <;> simp <;> norm_num

theorem threeLoopRates_pairEntropyProduction (i j : Fin 3) :
    threeLoopRates.pairEntropyProduction uniformThree i j
      = if i = j then 0 else 1 / 3 * Real.log 2 := by
  by_cases hij : i = j
  · rw [StrictFiniteMarkovRates.pairEntropyProduction, if_pos hij, if_pos hij]
  · rw [StrictFiniteMarkovRates.pairEntropyProduction, if_neg hij, if_neg hij]
    unfold StrictFiniteMarkovRates.probabilityCurrent StrictFiniteMarkovRates.thermodynamicForce
    rw [threeLoopRates_edgeActivity i j, threeLoopRates_edgeActivity j i, if_neg hij,
      if_neg (Ne.symm hij)]
    rcases fin_three_next_cases i j hij with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · rw [if_pos h1, if_neg h2]
      have hlog : Real.log (2 / 3) - Real.log (1 / 3) = Real.log 2 := by
        rw [← Real.log_div (by norm_num) (by norm_num)]
        norm_num
      rw [hlog]
      ring
    · rw [if_neg h1, if_pos h2]
      have hlog : Real.log (1 / 3) - Real.log (2 / 3) = -Real.log 2 := by
        rw [← Real.log_div (by norm_num) (by norm_num), ← Real.log_inv]
        norm_num
      rw [hlog]
      ring

/-- THE SEED OF A KEPT CURRENT: the three-state loop at rest pays `log 2` per unit time. -/
theorem threeLoopRates_entropyProduction :
    threeLoopRates.entropyProduction uniformThree = Real.log 2 := by
  unfold StrictFiniteMarkovRates.entropyProduction
  simp_rw [threeLoopRates_pairEntropyProduction]
  simp [Fin.sum_univ_three]
  ring

/-- At rest, and not in detailed balance: three states are enough to carry a current. -/
theorem threeLoopRates_not_detailedBalance :
    ¬ threeLoopRates.DetailedBalance uniformThree := by
  intro h
  have hzero := threeLoopRates.entropyProduction_eq_zero_of_detailedBalance uniformThree h
  rw [threeLoopRates_entropyProduction] at hzero
  have hpos : 0 < Real.log 2 := Real.log_pos (by norm_num)
  linarith

/-! ## Every kept current is a sum of triangle loops -/

section Loops

variable [DecidableEq ι]

/-- One if the two states are the same, zero otherwise. -/
def unitAt (x y : ι) : ℝ := if x = y then 1 else 0

theorem sum_unitAt_left (x : ι) : ∑ j, unitAt j x = 1 := by
  simp [unitAt]

theorem sum_mul_unitAt (x : ι) (f : ι → ℝ) : ∑ a, f a * unitAt x a = f x := by
  simp [unitAt]

/-- The unit loop current `r → a → b → r`, as a table over ordered pairs of states. -/
def triLoop (r a b i j : ι) : ℝ :=
  unitAt i r * unitAt j a - unitAt i a * unitAt j r
    + unitAt i a * unitAt j b - unitAt i b * unitAt j a
    + unitAt i b * unitAt j r - unitAt i r * unitAt j b

omit [Fintype ι] in
theorem triLoop_antisymm (r a b i j : ι) : triLoop r a b i j = -triLoop r a b j i := by
  unfold triLoop
  ring

/-- A triangle loop brings as much into every state as it takes out. -/
theorem triLoop_rowSum (r a b i : ι) : ∑ j, triLoop r a b i j = 0 := by
  unfold triLoop
  simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum, sum_unitAt_left]
  ring

/-- EVERY KEPT CURRENT IS A SUM OF TRIANGLE LOOPS: an antisymmetric table whose rows sum to
zero is half the sum, over ordered pairs `(a, b)`, of its entry times the unit loop
`r → a → b → r`, for any chosen root `r`. -/
theorem eq_half_sum_triLoop (C : ι → ι → ℝ) (hanti : ∀ i j, C i j = -C j i)
    (hrow : ∀ i, ∑ j, C i j = 0) (r i j : ι) :
    C i j = (1 / 2) * ∑ a, ∑ b, C a b * triLoop r a b i j := by
  have hcol : ∀ j, ∑ a, C a j = 0 := by
    intro j
    have e : ∑ a, C a j = ∑ a, -C j a := Finset.sum_congr rfl fun a _ => hanti a j
    rw [e, Finset.sum_neg_distrib, hrow j, neg_zero]
  have hinner : ∀ a, ∑ b, C a b * triLoop r a b i j
      = C a j * unitAt i a - C a i * unitAt j a + unitAt j r * C a i - unitAt i r * C a j := by
    intro a
    have e : ∀ b, C a b * triLoop r a b i j
        = (unitAt i r * unitAt j a - unitAt i a * unitAt j r) * C a b
          + unitAt i a * (C a b * unitAt j b) - unitAt j a * (C a b * unitAt i b)
          + unitAt j r * (C a b * unitAt i b) - unitAt i r * (C a b * unitAt j b) := by
      intro b
      unfold triLoop
      ring
    simp_rw [e]
    simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum, hrow a,
      sum_mul_unitAt]
    ring
  have houter : ∑ a, ∑ b, C a b * triLoop r a b i j = 2 * C i j := by
    simp_rw [hinner]
    simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum, hcol,
      sum_mul_unitAt]
    rw [hanti j i]
    ring
  rw [houter]
  ring

/-- The circulation of a state at rest is a sum of triangle loops through any root. -/
theorem StrictFiniteMarkovRates.circulation_eq_half_sum_triLoop
    (rates : StrictFiniteMarkovRates ι) (p : StrictProbabilityDistribution ι)
    (hstat : rates.Stationary p) (r i j : ι) :
    rates.circulation p i j
      = (1 / 2) * ∑ a, ∑ b, rates.circulation p a b * triLoop r a b i j :=
  eq_half_sum_triLoop (rates.circulation p) (rates.circulation_antisymm p)
    ((rates.stationary_iff_circulation_rowSum_zero p).mp hstat) r i j

end Loops

/-! ## Registered proof nodes -/

def node_stationary_iff_circulation_rowSum_zero : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.stationary_iff_circulation_rowSum_zero
    rung := 0
    kind := .proven
    root := .mathematics
    title := "A state is at rest under the rates exactly when the circulation out of every state sums to zero"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_detailedBalance_iff_circulation_zero : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.detailedBalance_iff_circulation_zero
    rung := 0
    kind := .proven
    root := .mathematics
    title := "Detailed balance is the case of no circulation on any bond"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_reversiblePart_detailedBalance : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.reversiblePart_detailedBalance
    rung := 0
    kind := .proven
    root := .mathematics
    title := "The shared traffic alone is a reversible medium: it is in detailed balance with the state it was read in"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_withCirculation_stationary_iff : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.withCirculation_stationary_iff
    rung := 0
    kind := .proven
    root := .mathematics
    title := "A CIRCULATION KEEPS THE STATE: with the shared traffic fixed, a state is at rest under a laid circulation exactly when every row of the circulation sums to zero"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_price_of_circulation : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.two_mul_sum_sq_circulation_div_shared_le_entropyProduction
    rung := 0
    kind := .proven
    root := .mathematics
    title := "THE PRICE OF A CIRCULATION: the entropy production is at least the squared current over the shared traffic, summed over bonds"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_pair_price_artanh : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.pairEntropyProduction_eq_four_mul_circulation_mul_artanh
    rung := 0
    kind := .proven
    root := .mathematics
    title := "The exact price on one bond: four times the circulation times artanh of the circulation over the shared traffic"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_entropyProduction_eq_zero_iff_circulation_zero : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.entropyProduction_eq_zero_iff_circulation_zero
    rung := 0
    kind := .proven
    root := .mathematics
    title := "No entropy is produced exactly when no bond carries a circulation"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_relativeEntropyVelocity_eq_neg_sum_logGap : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.relativeEntropyVelocity_eq_neg_sum_logGap
    rung := 0
    kind := .proven
    root := .mathematics
    title := "THE FALL TO REST WITH A CURRENT FLOWING: the relative entropy to a state at rest moves at minus a sum of non-negative terms, with or without detailed balance"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_relativeEntropyVelocity_nonpositive_of_stationary : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.relativeEntropyVelocity_nonpositive_of_stationary
    rung := 0
    kind := .proven
    root := .mathematics
    title := "The relative entropy to a state at rest never grows, whether or not a current flows in that state"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_relativeEntropyVelocity_eq_zero_iff_of_stationary : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.relativeEntropyVelocity_eq_zero_iff_of_stationary
    rung := 0
    kind := .proven
    root := .mathematics
    title := "The relative entropy to a state at rest stands still only at that state"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_relativeEntropyAlong_deriv_nonpositive_of_stationary : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.relativeEntropyAlong_deriv_nonpositive_of_stationary
    rung := 0
    kind := .proven
    root := .mathematics
    title := "Along a trajectory of the master equation the relative entropy to a state at rest has a derivative that is never positive (no detailed balance asked)"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_entropyProduction_eq_excess_add_housekeeping : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.entropyProduction_eq_excess_add_housekeeping
    rung := 0
    kind := .proven
    root := .mathematics
    title := "THE SPLIT: the entropy production is what the fall to a reference pays plus what holding the current pays, for any reference"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_entropyProduction_ge_parts_of_stationary : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.entropyProduction_ge_parts_of_stationary
    rung := 0
    kind := .proven
    root := .mathematics
    title := "When the reference is at rest both parts of the split are non-negative, so each is a lower bound on the entropy production"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_housekeepingRate_self : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.housekeepingRate_self
    rung := 0
    kind := .proven
    root := .mathematics
    title := "At the reference itself the cost of holding the current is the whole entropy production"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_housekeepingRate_eq_zero_of_detailedBalance : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.housekeepingRate_eq_zero_of_detailedBalance
    rung := 0
    kind := .proven
    root := .mathematics
    title := "In detailed balance holding the state costs nothing, in every state"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_lagRate_sub_lagRate_swap : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.lagRate_sub_lagRate_swap
    rung := 0
    kind := .proven
    root := .mathematics
    title := "THE MOVEMENT HALF OF A READING: reading f then g minus reading g then f is the probability current paired with f and g, in any state"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_lagRate_add_lagRate_swap_of_stationary : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.lagRate_add_lagRate_swap_of_stationary
    rung := 0
    kind := .proven
    root := .mathematics
    title := "THE SHAPE HALF OF A READING: at rest, reading f then g plus reading g then f is fixed by the shared traffic alone"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_lagRate_symm_iff_detailedBalance : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.lagRate_symm_iff_detailedBalance
    rung := 0
    kind := .proven
    root := .mathematics
    title := "Every time-ordered reading is the same in both orders exactly when the state is in detailed balance"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_lagRate_eq_reversiblePart_add_circulation : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.lagRate_eq_reversiblePart_add_circulation
    rung := 0
    kind := .proven
    root := .mathematics
    title := "EVERY TIME-ORDERED READING SPLITS IN TWO: at rest it is the reversible medium's reading plus the circulation's own form"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_withCirculation_lagRate : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.withCirculation_lagRate
    rung := 0
    kind := .proven
    root := .mathematics
    title := "A circulation laid on a medium adds its own form to every time-ordered reading and leaves the reversible medium's reading as it was"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_withCirculation_entropyProduction_ge : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.withCirculation_entropyProduction_ge
    rung := 0
    kind := .proven
    root := .mathematics
    title := "A laid circulation costs at least twice the sum of its squared entries over the shared traffic it was laid on"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_withCirculation_entropyProduction_eq_zero_iff : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.withCirculation_entropyProduction_eq_zero_iff
    rung := 0
    kind := .proven
    root := .mathematics
    title := "A laid circulation is free exactly when it is zero"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_squaredDistanceAlong_hasDerivAt_of_stationary : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.squaredDistanceAlong_hasDerivAt_of_stationary
    rung := 0
    kind := .proven
    root := .mathematics
    title := "The squared distance to a state at rest falls at a rate set by the shared traffic alone: the circulation does not enter"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_detailedBalance_of_stationary_fin_two : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.detailedBalance_of_stationary_fin_two
    rung := 0
    kind := .proven
    root := .mathematics
    title := "TWO STATES CANNOT CARRY A CURRENT AT REST: on two states every state at rest is in detailed balance"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_threeLoopRates_stationary : NodeMeta :=
  { decl := ``threeLoopRates_stationary
    rung := 0
    kind := .proven
    root := .mathematics
    title := "THREE STATES CAN: the uniform state is at rest under the three-state loop with rate 2 one way and 1 the other"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_threeLoopRates_entropyProduction : NodeMeta :=
  { decl := ``threeLoopRates_entropyProduction
    rung := 0
    kind := .proven
    root := .mathematics
    title := "The three-state loop at rest produces entropy at the rate log 2"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_threeLoopRates_not_detailedBalance : NodeMeta :=
  { decl := ``threeLoopRates_not_detailedBalance
    rung := 0
    kind := .proven
    root := .mathematics
    title := "The three-state loop at rest is not in detailed balance: the smallest state that keeps still while a current flows"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_eq_half_sum_triLoop : NodeMeta :=
  { decl := ``eq_half_sum_triLoop
    rung := 0
    kind := .proven
    root := .mathematics
    title := "EVERY CIRCULATION IS MADE OF TRIANGLES: an antisymmetric table with rows summing to zero is half the sum of its entries times unit triangle loops through any chosen root"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

def node_circulation_eq_half_sum_triLoop : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.circulation_eq_half_sum_triLoop
    rung := 0
    kind := .proven
    root := .mathematics
    title := "The circulation of any state at rest is a sum of triangle loops through any chosen root"
    paper := "StationaryCirculation.lean; v15/DESIGN.md 11.221" }

end FiniteMarkovThermodynamics

end Foundation.Rung0

#print axioms Foundation.Rung0.FiniteMarkovThermodynamics.StrictFiniteMarkovRates.stationary_iff_circulation_rowSum_zero
#print axioms Foundation.Rung0.FiniteMarkovThermodynamics.StrictFiniteMarkovRates.detailedBalance_iff_circulation_zero
#print axioms Foundation.Rung0.FiniteMarkovThermodynamics.StrictFiniteMarkovRates.withCirculation_stationary_iff
#print axioms Foundation.Rung0.FiniteMarkovThermodynamics.StrictFiniteMarkovRates.two_mul_sum_sq_circulation_div_shared_le_entropyProduction
#print axioms Foundation.Rung0.FiniteMarkovThermodynamics.StrictFiniteMarkovRates.pairEntropyProduction_eq_four_mul_circulation_mul_artanh
#print axioms Foundation.Rung0.FiniteMarkovThermodynamics.StrictFiniteMarkovRates.entropyProduction_eq_zero_iff_circulation_zero
#print axioms Foundation.Rung0.FiniteMarkovThermodynamics.StrictFiniteMarkovRates.relativeEntropyVelocity_nonpositive_of_stationary
#print axioms Foundation.Rung0.FiniteMarkovThermodynamics.StrictFiniteMarkovRates.relativeEntropyVelocity_eq_zero_iff_of_stationary
#print axioms Foundation.Rung0.FiniteMarkovThermodynamics.StrictFiniteMarkovRates.relativeEntropyAlong_hasDerivAt_of_stationary
#print axioms Foundation.Rung0.FiniteMarkovThermodynamics.StrictFiniteMarkovRates.entropyProduction_eq_excess_add_housekeeping
#print axioms Foundation.Rung0.FiniteMarkovThermodynamics.StrictFiniteMarkovRates.entropyProduction_ge_parts_of_stationary
#print axioms Foundation.Rung0.FiniteMarkovThermodynamics.StrictFiniteMarkovRates.squaredDistanceAlong_hasDerivAt_of_stationary
#print axioms Foundation.Rung0.FiniteMarkovThermodynamics.StrictFiniteMarkovRates.lagRate_symm_iff_detailedBalance
#print axioms Foundation.Rung0.FiniteMarkovThermodynamics.StrictFiniteMarkovRates.lagRate_eq_reversiblePart_add_circulation
#print axioms Foundation.Rung0.FiniteMarkovThermodynamics.StrictFiniteMarkovRates.withCirculation_lagRate
#print axioms Foundation.Rung0.FiniteMarkovThermodynamics.StrictFiniteMarkovRates.withCirculation_entropyProduction_ge
#print axioms Foundation.Rung0.FiniteMarkovThermodynamics.StrictFiniteMarkovRates.detailedBalance_of_stationary_fin_two
#print axioms Foundation.Rung0.FiniteMarkovThermodynamics.StrictFiniteMarkovRates.circulation_eq_half_sum_triLoop
#print axioms Foundation.Rung0.FiniteMarkovThermodynamics.threeLoopRates_stationary
#print axioms Foundation.Rung0.FiniteMarkovThermodynamics.threeLoopRates_entropyProduction
#print axioms Foundation.Rung0.FiniteMarkovThermodynamics.threeLoopRates_not_detailedBalance
#print axioms Foundation.Rung0.FiniteMarkovThermodynamics.eq_half_sum_triLoop
