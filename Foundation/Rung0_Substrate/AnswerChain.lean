/-
Rung 0 (a substrate design, stated over its own representation) — THE ANSWER'S CHAIN: A HOME'S OWN-CLASS ANSWERS AS A
TWO-STATE CHAIN. A RIGHT ANSWER SLIPS TO A WRONG ONE WITH PROBABILITY e, A WRONG ONE STAYS WRONG WITH PROBABILITY w;
THE SHARE OF RIGHT ANSWERS RELAXES AT RATIO w − e TO q* = (1 − w)/(1 − w + e); q* MOVES (1 − w)/e TIMES MORE PER UNIT
OF SLIP THAN PER UNIT OF PERSISTENCE; AND BOUNDS ON THE TWO RATES BOUND THE SHARE FROM BELOW AT EVERY TRIAL, WHICH IS
THE ANSWER QUALITY q THAT THE DEPTH LAW TAKES AS MEASURED.

DESIGN 11.214 (the depth × training ladder, 2026-11-08): the ladder's runs climb, peak and then lose accuracy late in
training. 11.155's cascade statistics, ported to the ladder (scratchpad d1214/cascade_ladder.py, answer_chain.py),
find that the late misses are owners answering wrong in their own class (stolen wins almost vanish after the first
half). Over each owner's consecutive own-class trials the right share in each window equals the stationary share of
the two-state chain fitted in that window within 0.01 late in training; where the share fell (L16 106: 0.965 → 0.872
from P 96-160 to P 208-256; L24 106: 0.926 → 0.802) the slip rose (0.024 → 0.089; 0.060 → 0.148) while the
persistence stayed near 0.36-0.41. DepthLaw takes q, the probability that a right-class winner answers right, as a
measured constant (H4; its SCOPE: `answer_ge_of_writes`, G7, open). This file gives q its dynamics.

THE MODEL. `chain e w q₀ n` is the right share at a home's n-th own-class answer: `q₀` at the start, and
q ↦ (1 − e n) q + (1 − w n)(1 − q) per answer (`chainStep`), the rates allowed to change from answer to answer.

WHAT IS PROVEN (kernel-checked; Mathlib and the canon DepthLaw; no new axiom, no sorry):
* `chainStep_eq`: one step is (1 − w) + (w − e) q, an affine map of slope w − e.
* `qStar_fixed`, `chainStep_sub_qStar`: q* = (1 − w)/(1 − w + e) is its fixed point, and the distance to q* shrinks by
  w − e per answer.
* `chain_const_closed` (THE RELAXATION LAW, exact): at constant rates q n = q* + (q₀ − q*)(w − e)^n.
* `chain_mem`: rates and start in [0, 1] keep every share in [0, 1].
* `chain_const_tendsto`: |w − e| < 1 gives q n → q*.
* `chain_const_antitone`, `chain_const_monotone`: with 0 ≤ w − e ≤ 1 a share above q* falls monotonically to it (a
  peak relaxes) and a share below it rises monotonically.
* `qStar_sub_slip`, `qStar_sub_persist` (exact): q*(e', w) − q*(e, w) = −(1 − w)(e' − e)/((1 − w + e)(1 − w + e')) and
  q*(e, w') − q*(e, w) = −e (w' − w)/((1 − w + e)(1 − w' + e)); `slip_dominates`: per unit change, the slip moves q*
  (1 − w)/e times as much as the persistence does at matched denominators (at the ladder's late rates, 4-8).
* `qStar_le_of_bounds`: e ≤ ē and w ≤ w̄ < 1 give q*(ē, w̄) ≤ q*(e, w).
* `chain_ge_const` (THE TRACKING BOUND): if every slip is at most ē and every persistence at most w̄, with ē ≤ w̄ ≤ 1
  and the start in [0, 1], the share at every answer is at least the constant chain's at (ē, w̄) from the same start;
  `chain_ge_closed`: so q n ≥ q*(ē, w̄) + (q₀ − q*(ē, w̄))(w̄ − ē)^n; `chain_eventually_ge`: for every ε > 0 the share
  is eventually above q*(ē, w̄) − ε.
* `certificate_of_share` (THE COMPOSITION): DepthLaw's `depth_certificate_asymptote` with its constant q replaced by
  a per-depth answer quality q(D) bounded below by q̄ > 0 (e.g. q̄ = q*(ē, w̄) − ε from the chain).
* `late_rates_qStar`: at the ladder's late rates ē = 3/20, w̄ = 41/100, q* = 59/74 (about 0.797), against the 0.9
  that DepthLaw's `as_built_certificate` assumed.

SCOPE (what is NOT shown). The chain is a model of an owner's own-class answers: the third state of 11.155's statistics
(a win stolen in another class) is dropped, the rates are given, not derived, and the trials are those the owner won
(the race's choice enters DepthLaw separately, through pWin). Markov order one is an assumption: late in training the
measured P(wrong | two wrong) exceeds P(wrong | right, wrong) by about 0.10. Which mechanism sets the slip (writes from
co-lit slots, the shared failure cut, the avoidance coupling, readout noise) is not modelled; the spill diagnostic and
the continuations of DESIGN 11.214 measure it. The share is a probability over the organism's noise, or a long-run
frequency; their identity, and the link from the chain's share to the evaluation's q(D), are hypotheses.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.DepthLaw

namespace Foundation.Rung0.AnswerChain

open Foundation.Meta
open Filter
open scoped Topology

/-! ## The chain -/

/-- One own-class answer: a right answer stays right with probability `1 − e`, a wrong one turns right with `1 − w`. -/
def chainStep (e w q : ℝ) : ℝ := (1 - e) * q + (1 - w) * (1 - q)

/-- The right share at a home's `n`-th own-class answer, the rates allowed to change from answer to answer. -/
def chain (e w : ℕ → ℝ) (q₀ : ℝ) : ℕ → ℝ
  | 0 => q₀
  | n + 1 => chainStep (e n) (w n) (chain e w q₀ n)

/-- The stationary right share `(1 − w)/(1 − w + e)`. -/
noncomputable def qStar (e w : ℝ) : ℝ := (1 - w) / (1 - w + e)

theorem chainStep_eq (e w q : ℝ) : chainStep e w q = (1 - w) + (w - e) * q := by
  unfold chainStep; ring

theorem qStar_fixed {e w : ℝ} (h : 1 - w + e ≠ 0) : chainStep e w (qStar e w) = qStar e w := by
  unfold chainStep qStar
  field_simp
  ring

theorem chainStep_sub_qStar {e w : ℝ} (h : 1 - w + e ≠ 0) (q : ℝ) :
    chainStep e w q - qStar e w = (w - e) * (q - qStar e w) := by
  have hf := qStar_fixed h
  rw [chainStep_eq] at hf ⊢
  linear_combination hf

/-- **THE RELAXATION LAW.** At constant rates the share approaches `q*` geometrically, at ratio `w − e` per answer. -/
theorem chain_const_closed {e w : ℝ} (h : 1 - w + e ≠ 0) (q₀ : ℝ) (n : ℕ) :
    chain (fun _ => e) (fun _ => w) q₀ n = qStar e w + (q₀ - qStar e w) * (w - e) ^ n := by
  induction n with
  | zero => simp [chain]
  | succ n ih =>
    have hs := chainStep_sub_qStar h (chain (fun _ => e) (fun _ => w) q₀ n)
    show chainStep e w (chain (fun _ => e) (fun _ => w) q₀ n) = _
    rw [ih] at hs ⊢
    rw [pow_succ]
    linear_combination hs

theorem chainStep_mem {e w q : ℝ} (he0 : 0 ≤ e) (he1 : e ≤ 1) (hw0 : 0 ≤ w) (hw1 : w ≤ 1) (hq0 : 0 ≤ q)
    (hq1 : q ≤ 1) : 0 ≤ chainStep e w q ∧ chainStep e w q ≤ 1 := by
  unfold chainStep
  constructor
  · nlinarith [mul_nonneg (sub_nonneg.2 he1) hq0, mul_nonneg (sub_nonneg.2 hw1) (sub_nonneg.2 hq1)]
  · nlinarith [mul_nonneg he0 hq0, mul_nonneg hw0 (sub_nonneg.2 hq1)]

/-- Rates and start in `[0, 1]` keep every share in `[0, 1]`. -/
theorem chain_mem {e w : ℕ → ℝ} {q₀ : ℝ} (he : ∀ n, 0 ≤ e n ∧ e n ≤ 1) (hw : ∀ n, 0 ≤ w n ∧ w n ≤ 1)
    (hq : 0 ≤ q₀ ∧ q₀ ≤ 1) : ∀ n, 0 ≤ chain e w q₀ n ∧ chain e w q₀ n ≤ 1 := by
  intro n
  induction n with
  | zero => exact hq
  | succ n ih => exact chainStep_mem (he n).1 (he n).2 (hw n).1 (hw n).2 ih.1 ih.2

theorem chain_const_tendsto {e w : ℝ} (h : 1 - w + e ≠ 0) (hr : |w - e| < 1) (q₀ : ℝ) :
    Tendsto (chain (fun _ => e) (fun _ => w) q₀) atTop (𝓝 (qStar e w)) := by
  have hfun : chain (fun _ => e) (fun _ => w) q₀ = fun n => qStar e w + (q₀ - qStar e w) * (w - e) ^ n :=
    funext fun n => chain_const_closed h q₀ n
  rw [hfun]
  have hp : Tendsto (fun n : ℕ => (w - e) ^ n) atTop (𝓝 0) := tendsto_pow_atTop_nhds_zero_of_abs_lt_one hr
  have h2 : Tendsto (fun n : ℕ => qStar e w + (q₀ - qStar e w) * (w - e) ^ n) atTop
      (𝓝 (qStar e w + (q₀ - qStar e w) * 0)) :=
    tendsto_const_nhds.add (tendsto_const_nhds.mul hp)
  simpa using h2

/-- A share above `q*` falls monotonically to it (a peak relaxes). -/
theorem chain_const_antitone {e w : ℝ} (h : 1 - w + e ≠ 0) (h0 : 0 ≤ w - e) (h1 : w - e ≤ 1) {q₀ : ℝ}
    (hq : qStar e w ≤ q₀) : Antitone (chain (fun _ => e) (fun _ => w) q₀) := by
  apply antitone_nat_of_succ_le
  intro n
  rw [chain_const_closed h, chain_const_closed h, pow_succ]
  have hd : 0 ≤ q₀ - qStar e w := sub_nonneg.2 hq
  have hp : 0 ≤ (w - e) ^ n := pow_nonneg h0 n
  have hm : 0 ≤ (q₀ - qStar e w) * (w - e) ^ n := mul_nonneg hd hp
  nlinarith [mul_nonneg hm (sub_nonneg.2 h1)]

/-- A share below `q*` rises monotonically to it. -/
theorem chain_const_monotone {e w : ℝ} (h : 1 - w + e ≠ 0) (h0 : 0 ≤ w - e) (h1 : w - e ≤ 1) {q₀ : ℝ}
    (hq : q₀ ≤ qStar e w) : Monotone (chain (fun _ => e) (fun _ => w) q₀) := by
  apply monotone_nat_of_le_succ
  intro n
  rw [chain_const_closed h, chain_const_closed h, pow_succ]
  have hd : 0 ≤ qStar e w - q₀ := sub_nonneg.2 hq
  have hp : 0 ≤ (w - e) ^ n := pow_nonneg h0 n
  have hm : 0 ≤ (qStar e w - q₀) * (w - e) ^ n := mul_nonneg hd hp
  nlinarith [mul_nonneg hm (sub_nonneg.2 h1)]

/-! ## How the stationary share moves -/

/-- **The slip's effect, exact.** -/
theorem qStar_sub_slip {e e' w : ℝ} (h : 1 - w + e ≠ 0) (h' : 1 - w + e' ≠ 0) :
    qStar e' w - qStar e w = -((1 - w) * (e' - e)) / ((1 - w + e) * (1 - w + e')) := by
  unfold qStar
  field_simp
  ring

/-- **The persistence's effect, exact.** -/
theorem qStar_sub_persist {e w w' : ℝ} (h : 1 - w + e ≠ 0) (h' : 1 - w' + e ≠ 0) :
    qStar e w' - qStar e w = -(e * (w' - w)) / ((1 - w + e) * (1 - w' + e)) := by
  unfold qStar
  field_simp
  ring

/-- **THE SLIP DOMINATES.** Over the same denominators, a change `δ` of the slip moves `q*` by `(1 − w) δ` and the same
change of the persistence by `e δ`: the slip counts `(1 − w)/e` times as much. -/
theorem slip_dominates {e w δ : ℝ} (h : 1 - w + e ≠ 0) (h' : 1 - w + (e + δ) ≠ 0) (h'' : 1 - (w + δ) + e ≠ 0) :
    (qStar (e + δ) w - qStar e w) * ((1 - w + e) * (1 - w + (e + δ))) = -((1 - w) * δ) ∧
    (qStar e (w + δ) - qStar e w) * ((1 - w + e) * (1 - (w + δ) + e)) = -(e * δ) := by
  constructor
  · rw [qStar_sub_slip h h', div_mul_cancel₀ _ (mul_ne_zero h h')]
    ring
  · rw [qStar_sub_persist h h'', div_mul_cancel₀ _ (mul_ne_zero h h'')]
    ring

/-- Bounds on the rates bound the stationary share from below. -/
theorem qStar_le_of_bounds {e w eb wb : ℝ} (he0 : 0 ≤ e) (heb : e ≤ eb) (hw : w ≤ wb) (hwb1 : wb < 1) :
    qStar eb wb ≤ qStar e w := by
  unfold qStar
  have h1 : 0 < 1 - wb + eb := by linarith
  have h2 : 0 < 1 - w + e := by linarith
  rw [div_le_div_iff₀ h1 h2]
  nlinarith [mul_le_mul_of_nonneg_right (show 1 - wb ≤ 1 - w by linarith) he0,
             mul_le_mul_of_nonneg_left heb (show (0 : ℝ) ≤ 1 - w by linarith)]

/-! ## Varying rates: the tracking bound -/

/-- **THE TRACKING BOUND.** If every slip is at most `ē` and every persistence at most `w̄` (with `ē ≤ w̄ ≤ 1`), the
share at every answer is at least the constant chain's at `(ē, w̄)` from the same start. -/
theorem chain_ge_const {e w : ℕ → ℝ} {eb wb q₀ : ℝ} (he : ∀ n, 0 ≤ e n ∧ e n ≤ eb) (hw : ∀ n, 0 ≤ w n ∧ w n ≤ wb)
    (heb1 : eb ≤ 1) (hwb1 : wb ≤ 1) (hord : eb ≤ wb) (hq : 0 ≤ q₀ ∧ q₀ ≤ 1) :
    ∀ n, chain (fun _ => eb) (fun _ => wb) q₀ n ≤ chain e w q₀ n := by
  have hmem := chain_mem (fun n => ⟨(he n).1, (he n).2.trans heb1⟩) (fun n => ⟨(hw n).1, (hw n).2.trans hwb1⟩) hq
  intro n
  induction n with
  | zero => exact le_rfl
  | succ n ih =>
    show chainStep eb wb (chain (fun _ => eb) (fun _ => wb) q₀ n) ≤ chainStep (e n) (w n) (chain e w q₀ n)
    rw [chainStep_eq, chainStep_eq]
    obtain ⟨h0, h1⟩ := hmem n
    nlinarith [mul_le_mul_of_nonneg_right (hw n).2 (sub_nonneg.2 h1), mul_le_mul_of_nonneg_right (he n).2 h0,
               mul_le_mul_of_nonneg_left ih (sub_nonneg.2 hord)]

theorem chain_ge_closed {e w : ℕ → ℝ} {eb wb q₀ : ℝ} (he : ∀ n, 0 ≤ e n ∧ e n ≤ eb) (hw : ∀ n, 0 ≤ w n ∧ w n ≤ wb)
    (heb1 : eb ≤ 1) (hwb1 : wb < 1) (hord : eb ≤ wb) (hq : 0 ≤ q₀ ∧ q₀ ≤ 1) (n : ℕ) :
    qStar eb wb + (q₀ - qStar eb wb) * (wb - eb) ^ n ≤ chain e w q₀ n := by
  have hne : 1 - wb + eb ≠ 0 := by
    have heb0 : 0 ≤ eb := (he 0).1.trans (he 0).2
    exact (by linarith : (0 : ℝ) < 1 - wb + eb).ne'
  rw [← chain_const_closed hne]
  exact chain_ge_const he hw heb1 hwb1.le hord hq n

/-- For every `ε > 0` the share is eventually above `q*(ē, w̄) − ε`. -/
theorem chain_eventually_ge {e w : ℕ → ℝ} {eb wb q₀ ε : ℝ} (he : ∀ n, 0 ≤ e n ∧ e n ≤ eb)
    (hw : ∀ n, 0 ≤ w n ∧ w n ≤ wb) (heb1 : eb ≤ 1) (hwb1 : wb < 1) (hord : eb ≤ wb) (hq : 0 ≤ q₀ ∧ q₀ ≤ 1)
    (hε : 0 < ε) : ∀ᶠ n in atTop, qStar eb wb - ε ≤ chain e w q₀ n := by
  have heb0 : 0 ≤ eb := (he 0).1.trans (he 0).2
  have hr : |wb - eb| < 1 := by
    rw [abs_of_nonneg (by linarith)]
    linarith
  have hp : Tendsto (fun n : ℕ => (q₀ - qStar eb wb) * (wb - eb) ^ n) atTop (𝓝 ((q₀ - qStar eb wb) * 0)) :=
    tendsto_const_nhds.mul (tendsto_pow_atTop_nhds_zero_of_abs_lt_one hr)
  rw [mul_zero] at hp
  have hev : ∀ᶠ n in atTop, -ε < (q₀ - qStar eb wb) * (wb - eb) ^ n :=
    hp.eventually_const_lt (by linarith)
  filter_upwards [hev] with n hn
  have := chain_ge_closed he hw heb1 hwb1 hord hq n
  linarith

/-! ## The composition with the depth law -/

/-- **THE COMPOSITION.** DepthLaw's `depth_certificate_asymptote` with its constant answer quality replaced by a
per-depth one, `q(D)`, bounded below by `q̄ > 0` (for instance `q̄ = q*(ē, w̄) − ε` from `chain_eventually_ge`): the
accuracy is at least `A*` at every depth. -/
theorem certificate_of_share {Astar qbar σ εR εW εrace δmin μr σr : ℝ} {nW : ℕ}
    (x aR : ℕ → ℝ) (P : ℕ → ℕ) (acc pWin pOrder pR pW pF mR qD : ℕ → ℝ) (mW : ℕ → Fin nW → ℝ)
    (hq : 0 < qbar) (hshare : ∀ D, qbar ≤ qD D) (hpWin : ∀ D, 0 ≤ pWin D)
    (hσ : 0 < σ) (hεR0 : 0 < εR) (hεR1 : εR ≤ 1)
    (hx : ∀ D, 0 < x D ∧ x D < 1) (hhead : ∀ D, DepthLaw.liftLine σ εR < aR D)
    (hP : ∀ D, ReadingBudget.writesNeeded (aR D + 1 / 2) (DepthLaw.liftLine σ εR + 1 / 2) (x D) ≤ 8 * P D)
    (hW : nW * DepthLaw.neutralTail σ (-1 / 2) ≤ εW)
    (hrace : nW * RaceNoise.Phi (-RaceNoise.fairRatio δmin μr σr) ≤ εrace)
    (hsplit : εR + εW + εrace ≤ 1 - Astar / qbar)
    (hmR : ∀ D, -1 / 2 + (aR D + 1 / 2) * DepthLaw.learned (x D) (8 * P D) ≤ mR D)
    (hmW : ∀ D w, mW D w ≤ -1 / 2)
    (htR : ∀ D, 3 / 10 ≤ mR D → pR D ≤ DepthLaw.liftTail σ (mR D))
    (htW : ∀ D, (∀ w, mW D w ≤ 3 / 20) → pW D ≤ ∑ w, DepthLaw.neutralTail σ (mW D w))
    (htF : ∀ D, pF D ≤ nW * RaceNoise.Phi (-RaceNoise.fairRatio δmin μr σr))
    (hprob : ∀ D, 0 ≤ pR D ∧ 0 ≤ pW D ∧ 0 ≤ pF D ∧ pF D ≤ 1)
    (horder : ∀ D, 1 - pR D - pW D ≤ pOrder D) (hwin : ∀ D, pOrder D * (1 - pF D) ≤ pWin D)
    (hacc : ∀ D, qD D * pWin D ≤ acc D) :
    ∀ D : ℕ, Astar ≤ acc D :=
  DepthLaw.depth_certificate_asymptote x aR P acc pWin pOrder pR pW pF mR mW hq hσ hεR0 hεR1 hx hhead hP hW hrace
    hsplit hmR hmW htR htW htF hprob horder hwin
    (fun D => (mul_le_mul_of_nonneg_right (hshare D) (hpWin D)).trans (hacc D))

/-! ## The ladder's late rates -/

/-- At the ladder's late rates (slip at most 3/20, persistence at most 41/100: L24 106 at P 208-256, the worst window
measured so far) the stationary share is 59/74, about 0.797, against the q = 0.9 of DepthLaw's `as_built_certificate`. -/
theorem late_rates_qStar : qStar (3 / 20) (41 / 100) = 59 / 74 := by
  unfold qStar; norm_num

/-! ## Bounded theorem-graph surface -/

def node_chain_const_closed : NodeMeta :=
  { decl := ``chain_const_closed, rung := 0, kind := .proven, root := .mathematics,
    title := "THE ANSWER'S RELAXATION LAW: an owner's own-class right share under slip e and persistence w approaches q* = (1 - w)/(1 - w + e) geometrically, at ratio w - e per answer, exactly",
    paper := "AnswerChain.lean; DESIGN 11.214 (the cascade statistics on the ladder)" }

def node_chain_const_antitone : NodeMeta :=
  { decl := ``chain_const_antitone, rung := 0, kind := .proven, root := .mathematics,
    title := "A peak relaxes: with 0 <= w - e <= 1 a right share above q* falls monotonically to it",
    paper := "AnswerChain.lean; DESIGN 11.214" }

def node_slip_dominates : NodeMeta :=
  { decl := ``slip_dominates, rung := 0, kind := .proven, root := .mathematics,
    title := "THE SLIP DOMINATES: over the same denominators a change of the slip moves q* by (1 - w) times it and the same change of the persistence by e times it",
    paper := "AnswerChain.lean; DESIGN 11.214" }

def node_chain_ge_const : NodeMeta :=
  { decl := ``chain_ge_const, rung := 0, kind := .proven, root := .mathematics,
    title := "THE TRACKING BOUND: slips at most e_bar and persistences at most w_bar (e_bar <= w_bar <= 1) keep the right share at every answer above the constant chain's at (e_bar, w_bar) from the same start",
    paper := "AnswerChain.lean; DESIGN 11.214" }

def node_chain_eventually_ge : NodeMeta :=
  { decl := ``chain_eventually_ge, rung := 0, kind := .proven, root := .mathematics,
    title := "Bounded slips and persistences put the right share eventually above q*(e_bar, w_bar) - epsilon for every epsilon > 0",
    paper := "AnswerChain.lean; DESIGN 11.214" }

def node_certificate_of_share : NodeMeta :=
  { decl := ``certificate_of_share, rung := 0, kind := .proven, root := .mathematics,
    title := "THE DEPTH CERTIFICATE WITH A PER-DEPTH ANSWER QUALITY: DepthLaw's certificate at the measured asymptote holds with q(D) bounded below by q_bar > 0 in place of a constant q",
    paper := "AnswerChain.lean; DepthLaw.lean; DESIGN 11.213-11.214",
    imports := ["the link from the chain's share to the evaluation's answer quality q(D) (hypothesis)",
                "DepthLaw's per-depth links (hypotheses, as there)"] }

def node_late_rates_qStar : NodeMeta :=
  { decl := ``late_rates_qStar, rung := 0, kind := .proven, root := .unrooted,
    title := "At the ladder's late rates (slip 3/20, persistence 41/100) the stationary right share is 59/74, about 0.797, against the q = 0.9 the as-built certificate assumed",
    paper := "AnswerChain.lean; DESIGN 11.214",
    imports := ["receipt: slip and persistence of L24 106 tag 0 at P 208-256 (scratchpad d1214/answer_chain.py)"] }

end Foundation.Rung0.AnswerChain
