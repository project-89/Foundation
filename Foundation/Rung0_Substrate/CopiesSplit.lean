/-
Rung 0 (the race among copies; DESIGN 11.217) — COPIES OF ONE ANSWER LIT TOGETHER CAN STAY TOGETHER ONLY IN NUMBERS.
AT A TIE OF n EQUAL LIT COPIES THE LEAD BETWEEN ANY TWO GROWS AT
    μ_n(x) = −1/5 + 3x² − 5x⁴ + κ ((3 − n) x² + (n − 1) θ²),
AND AT THEIR STEADY STATE x μ_n = 34 x³ − 4 x⁵ − h. AT THE ORGANISM'S DRIVES TWO OR THREE COPIES ALWAYS SPLIT (ONE
WINS), FOUR SIT ON THE LINE, AND FIVE OR MORE CAN HOLD TOGETHER.

WHY. Copies of one answer lit beside the winner cost the read certificate its coverage (CoLitCopies), and once an
answer (DESIGN 11.215, L32_106_t1). Per recall (scratch d1215/cert_detail, ten ladder runs), every co-lit recall (66)
lights the homes of a unit with 5 to 8 homes, and each of the seven units with 5 or more homes has some. In the 73
units with 4 homes or fewer, copies lit together once, and then beside the 8 homes of another unit (L32_106_t1's wrong
recall). CoLitCopies
says what copies lit together do to the certificate, but its scope says "which copies light together is not
modelled". FamilyLottery says how families grow. RaceLead's `raceRate_split` says the rest of the body's lit power
slows every lead. This file puts the three together: how many copies it takes for copies lit together to stay
together.

THE MODEL. RaceLead's lit-only law (`unitLawShare` with `litShare`; κ = 4λ = 16, a register's two units moving
together; θ = r_th = 0.5257). Of n equal copies lit at amplitude x, two race and the other n − 2 are the rest of the
body, R = (n − 2)(x² − θ²). The race difference is RaceLead's `race_diff_lit`, and its factor at the tie r₁ = r₂ = x
is the split rate `splitRate κ θ n x`. A positive split rate means the tie is unstable: the lead grows and one copy
wins. A negative split rate means the copies stay lit together. CoLitCopies' symmetric steady state ties x to the drive:
h = phi(8 (n − 1)(2x² − 2θ²), x).

WHAT IS PROVEN (kernel-checked; Mathlib, DrivenLighting, RaceLead and CoLitCopies; no new axiom, no sorry):
* `split_is_race`: the race difference of two lit copies beside n − 2 others is RaceLead's `race_diff_lit` with
  R = (n − 2)(x² − θ²), and its factor at the tie is the split rate.
* `splitRate_eq`: μ_n(x) = −1/5 + 3x² − 5x⁴ + κ ((3 − n) x² + (n − 1) θ²).
* `splitRate_antitone` (EVERY COPY ADDED SLOWS THE SPLIT): for lit copies and κ ≥ 0, μ_m ≤ μ_n when n ≤ m. Each
  further copy slows every pair's lead by κ (x² − θ²).
* `split_at_steady`, `hold_iff_drive` (THE LINE): at the symmetric steady state, x μ_n = 34 x³ − 4 x⁵ − h. Copies lit
  together stay together iff h > 34 x³ − 4 x⁵, and one wins iff h < 34 x³ − 4 x⁵.
* `rth_sq_bounds`: r_th² lies in [0.2763, 0.2764].
* `few_copies_split`, `few_split_at_drive` (TWO OR THREE ALWAYS SPLIT): μ₂ > 0 for x² ≤ 4 and μ₃ > 0 for x² ≤ 8/5.
  At any drive up to 27.5 (CoLitCopies' organism bound: one copy of power 8.35 lit alone), two or three copies lit
  together split.
* `four_copies`, `four_at_drive` (FOUR SIT ON THE LINE): four copies split below x² = 0.77 and hold above 0.78; they
  split at drives up to 20 and hold at drives of 22 or more. The organism's single copies are driven at about 20 to
  27.5 (DESIGN 11.215: single-winner powers).
* `many_copies_hold`, `many_hold_at_drive` (FIVE OR MORE CAN HOLD): n ≥ 5 copies hold at x² ≥ 0.56, and at every drive
  of 14.5 or more.

NUMBERS (arithmetic from these laws, not theorems; experiments/lm_core/organism/studies/d1216_famlaw/split_numbers.py).
The drive on the line is about 144 for 2 copies, 58 for 3, 21.1 for 4, 13.0 for 5, 10.1 for 6, 8.7 for 7 and 7.9 for
8. At drives 20 to 27.5 the split rate is +6 to +22 for 2 and 3 copies, +0.4 to −2.3 for 4, and −4 to −17 for 5 to 8.
Each copy's power in the held state is then 1.32-1.53 (5 copies), 1.20-1.38 (6) and 1.05-1.19 (8). Measured: the
winner's power at its weakest in co-lit recalls is 1.2-1.6 in most runs (0.27-1.63 in all).

SCOPE (what is NOT shown).
* Equal drives and a tie. The split rate is the linear rate at the tie. The theorems say when a tie of lit copies is
  stable, not whether the race reaches it.
* The single-winner state is stable too. A winner of power about 8 holds out every copy driven below
  r_th × 8 × (8 − LIT), about 31 (DrivenLighting's `held_out_below`), above every measured drive. So for 5 or more
  copies both states are stable, and which one a recall reaches is decided while the copies light (RaceLead's unlit
  race; RaceNoise), not here. Unit (2, 9) of L32_105_t2 shows both: its owner alone in 9 recalls, all six homes lit
  together in 4.
* Unequal drives. A drive gap between copies moves the tie, and a large enough gap removes the held state. In
  L32_105_t1 and L32_105_t2 the copies were lit together only at the window's start and split before its end, the
  owner ending alone at 9.9-11.0. The gap needed is not computed here.
* The drive h is an input (as in CoLitCopies), measured through a single copy's power.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.DrivenLighting
import Foundation.Rung0_Substrate.RaceLead
import Foundation.Rung0_Substrate.CoLitCopies

namespace Foundation.Rung0.CopiesSplit

open Foundation.Meta
open Foundation.Rung0.RaceLead (ownRate unitLawShare litShare race_diff_lit)

/-- The split rate of `n` equal lit copies at amplitude `x`: RaceLead's race rate at a tie of two of them, with the
other `n - 2` copies' lit excess as the rest of the body (lit-only inhibition `κ`, switching amplitude `θ`). -/
noncomputable def splitRate (κ θ n x : ℝ) : ℝ := ownRate (-(1 / 5)) x x + κ * (x * x + θ ^ 2 - (n - 2) * (x ^ 2 - θ ^ 2))

/-- **THE SPLIT IS THE RACE.** Two lit copies racing beside `n - 2` others at amplitude `x`: the race difference is
`(r₁ - r₂)(ownRate + κ (r₁ r₂ + θ² - (n - 2)(x² - θ²)))` (RaceLead's `race_diff_lit`), and at the tie `r₁ = r₂ = x`
its factor is `splitRate κ θ n x`. -/
theorem split_is_race {κ θ n x r₁ r₂ : ℝ} (h₁ : θ ^ 2 ≤ r₁ ^ 2) (h₂ : θ ^ 2 ≤ r₂ ^ 2) :
    unitLawShare (-(1 / 5)) κ (litShare θ) r₁ ((r₁ ^ 2 - θ ^ 2) + (r₂ ^ 2 - θ ^ 2) + (n - 2) * (x ^ 2 - θ ^ 2))
      - unitLawShare (-(1 / 5)) κ (litShare θ) r₂ ((r₁ ^ 2 - θ ^ 2) + (r₂ ^ 2 - θ ^ 2) + (n - 2) * (x ^ 2 - θ ^ 2))
      = (r₁ - r₂) * (ownRate (-(1 / 5)) r₁ r₂ + κ * (r₁ * r₂ + θ ^ 2 - (n - 2) * (x ^ 2 - θ ^ 2))) ∧
    ownRate (-(1 / 5)) x x + κ * (x * x + θ ^ 2 - (n - 2) * (x ^ 2 - θ ^ 2)) = splitRate κ θ n x :=
  ⟨race_diff_lit h₁ h₂, rfl⟩

/-- The split rate expanded: `-1/5 + 3x² - 5x⁴ + κ ((3 - n) x² + (n - 1) θ²)`. -/
theorem splitRate_eq (κ θ n x : ℝ) :
    splitRate κ θ n x = -(1 / 5) + 3 * x ^ 2 - 5 * x ^ 4 + κ * ((3 - n) * x ^ 2 + (n - 1) * θ ^ 2) := by
  unfold splitRate ownRate
  ring

/-- **EVERY COPY ADDED SLOWS THE SPLIT.** For lit copies (`θ² ≤ x²`) and `κ ≥ 0`, the split rate falls as `n` grows:
each further copy's lit excess slows every lead by `κ (x² - θ²)` (RaceLead's `raceRate_split`). -/
theorem splitRate_antitone {κ θ x n m : ℝ} (hκ : 0 ≤ κ) (hx : θ ^ 2 ≤ x ^ 2) (hnm : n ≤ m) :
    splitRate κ θ m x ≤ splitRate κ θ n x := by
  rw [splitRate_eq, splitRate_eq]
  have : 0 ≤ κ * ((m - n) * (x ^ 2 - θ ^ 2)) := mul_nonneg hκ (mul_nonneg (by linarith) (by linarith))
  nlinarith

/-- **THE SPLIT AT THE COPIES' STEADY STATE.** At CoLitCopies' symmetric steady state of `n` copies (registers of 2
units at amplitude `x`, drive `h`, lit-only inhibition `8 (n - 1)(2x² - 2θ²)`, i.e. `κ = 16`),
`x · splitRate = 34 x³ - 4 x⁵ - h`. -/
theorem split_at_steady {n x h θ : ℝ}
    (hss : h = DrivenLighting.phi (CoLitCopies.colitInhibition n (2 * x ^ 2) (2 * θ ^ 2)) x) :
    x * splitRate 16 θ n x = 34 * x ^ 3 - 4 * x ^ 5 - h := by
  rw [hss]
  unfold splitRate ownRate DrivenLighting.phi CoLitCopies.colitInhibition
  ring

/-- **THE COPIES HOLD TOGETHER EXACTLY WHEN THE DRIVE BEATS 34 x³ - 4 x⁵.** At the steady state with `x > 0`, the
split rate is negative (the copies stay lit together) iff `34 x³ - 4 x⁵ < h`, and positive (one copy wins) iff
`h < 34 x³ - 4 x⁵`. -/
theorem hold_iff_drive {n x h θ : ℝ} (hx : 0 < x)
    (hss : h = DrivenLighting.phi (CoLitCopies.colitInhibition n (2 * x ^ 2) (2 * θ ^ 2)) x) :
    (splitRate 16 θ n x < 0 ↔ 34 * x ^ 3 - 4 * x ^ 5 < h) ∧
    (0 < splitRate 16 θ n x ↔ h < 34 * x ^ 3 - 4 * x ^ 5) := by
  have e := split_at_steady hss
  constructor
  · constructor
    · intro hs
      have : x * splitRate 16 θ n x < 0 := mul_neg_of_pos_of_neg hx hs
      linarith
    · intro hd
      by_contra hc
      push Not at hc
      have : 0 ≤ x * splitRate 16 θ n x := mul_nonneg hx.le hc
      linarith
  · constructor
    · intro hs
      have : 0 < x * splitRate 16 θ n x := mul_pos hx hs
      linarith
    · intro hd
      by_contra hc
      push Not at hc
      have : x * splitRate 16 θ n x ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hx.le hc
      linarith

/-- The switching amplitude's square: `r_th⁴ - r_th² + 1/5 = 0` with `r_th² ≤ 1/2` puts `r_th²` in
`[0.2763, 0.2764]`. -/
theorem rth_sq_bounds {rt : ℝ} (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hrt2 : rt ^ 2 ≤ 1 / 2) :
    (2763 / 10000 : ℝ) ≤ rt ^ 2 ∧ rt ^ 2 ≤ 2764 / 10000 := by
  have h4 : rt ^ 4 = (rt ^ 2) ^ 2 := by ring
  rw [h4] at hrt
  set y := rt ^ 2 with hy
  have hy0 : 0 ≤ y := sq_nonneg rt
  constructor
  · nlinarith
  · nlinarith

/-- **TWO OR THREE COPIES ALWAYS SPLIT.** At the organism's lit-only inhibition (`κ = 16`, `θ = r_th`), two lit copies
with `x² ≤ 4` and three with `x² ≤ 8/5` have a positive split rate: their tie is unstable and one copy wins. -/
theorem few_copies_split {rt x : ℝ} (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hrt2 : rt ^ 2 ≤ 1 / 2) :
    (x ^ 2 ≤ 4 → 0 < splitRate 16 rt 2 x) ∧ (x ^ 2 ≤ 8 / 5 → 0 < splitRate 16 rt 3 x) := by
  obtain ⟨hl, hu⟩ := rth_sq_bounds hrt hrt2
  have h4 : x ^ 4 = (x ^ 2) ^ 2 := by ring
  constructor
  · intro hx
    rw [splitRate_eq, h4]
    nlinarith
  · intro hx
    rw [splitRate_eq, h4]
    nlinarith

/-- **FOUR COPIES SIT ON THE LINE.** At the organism, four lit copies split below `x² = 0.77` and hold above `0.78`. -/
theorem four_copies {rt x : ℝ} (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hrt2 : rt ^ 2 ≤ 1 / 2) :
    (x ^ 2 ≤ 77 / 100 → 0 < splitRate 16 rt 4 x) ∧ (78 / 100 ≤ x ^ 2 → splitRate 16 rt 4 x < 0) := by
  obtain ⟨hl, hu⟩ := rth_sq_bounds hrt hrt2
  have h4 : x ^ 4 = (x ^ 2) ^ 2 := by ring
  constructor
  · intro hx
    rw [splitRate_eq, h4]
    nlinarith
  · intro hx
    rw [splitRate_eq, h4]
    nlinarith

/-- **FIVE OR MORE COPIES HOLD.** At the organism, `n ≥ 5` lit copies at `x² ≥ 0.56` have a negative split rate:
their tie is stable and they stay lit together. -/
theorem many_copies_hold {rt x n : ℝ} (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hrt2 : rt ^ 2 ≤ 1 / 2) (hn : 5 ≤ n)
    (hx : 56 / 100 ≤ x ^ 2) : splitRate 16 rt n x < 0 := by
  obtain ⟨hl, hu⟩ := rth_sq_bounds hrt hrt2
  have hlit : rt ^ 2 ≤ x ^ 2 := by linarith
  have h5 : splitRate 16 rt 5 x < 0 := by
    have h4 : x ^ 4 = (x ^ 2) ^ 2 := by ring
    rw [splitRate_eq, h4]
    nlinarith
  exact lt_of_le_of_lt (splitRate_antitone (by norm_num) hlit hn) h5

/-- The steady state written out: `h = x (1/5 - 16 (n - 1) θ² + (16 (n - 1) - 1) x² + x⁴)`. -/
theorem steady_eq {n x h θ : ℝ}
    (hss : h = DrivenLighting.phi (CoLitCopies.colitInhibition n (2 * x ^ 2) (2 * θ ^ 2)) x) :
    h = x * (1 / 5 - 16 * (n - 1) * θ ^ 2 + (16 * (n - 1) - 1) * x ^ 2 + (x ^ 2) ^ 2) := by
  rw [hss]
  unfold DrivenLighting.phi CoLitCopies.colitInhibition
  ring

/-- **AT THE ORGANISM'S DRIVES, TWO OR THREE COPIES NEVER HOLD TOGETHER.** At any drive up to `27.5` (CoLitCopies'
organism bound: one copy of power 8.35 lit alone), the symmetric co-lit state of two or of three copies has a positive
split rate: one copy wins. -/
theorem few_split_at_drive {rt x h n : ℝ} (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hrt2 : rt ^ 2 ≤ 1 / 2) (hx : 0 ≤ x)
    (hn : n = 2 ∨ n = 3) (hh : h ≤ 55 / 2)
    (hss : h = DrivenLighting.phi (CoLitCopies.colitInhibition n (2 * x ^ 2) (2 * rt ^ 2)) x) :
    0 < splitRate 16 rt n x := by
  obtain ⟨hl, hu⟩ := rth_sq_bounds hrt hrt2
  have e := steady_eq hss
  obtain ⟨h2, h3⟩ := few_copies_split hrt hrt2 (x := x)
  rcases hn with rfl | rfl
  · apply h2
    by_contra hc
    push Not at hc
    have hx1 : 1 ≤ x := by nlinarith
    have hB : 50 ≤ 1 / 5 - 16 * (2 - 1) * rt ^ 2 + (16 * (2 - 1) - 1) * x ^ 2 + (x ^ 2) ^ 2 := by nlinarith
    nlinarith
  · apply h3
    by_contra hc
    push Not at hc
    have hx1 : 1 ≤ x := by nlinarith
    have hB : 40 ≤ 1 / 5 - 16 * (3 - 1) * rt ^ 2 + (16 * (3 - 1) - 1) * x ^ 2 + (x ^ 2) ^ 2 := by nlinarith
    nlinarith

/-- **FOUR COPIES AT THE ORGANISM'S DRIVES.** Four copies split at drives up to 20 and hold at drives of 22 or more:
the line runs through the organism's range (single copies are driven at about 20 to 27.5). -/
theorem four_at_drive {rt x h : ℝ} (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hrt2 : rt ^ 2 ≤ 1 / 2) (hx : 0 ≤ x)
    (hss : h = DrivenLighting.phi (CoLitCopies.colitInhibition 4 (2 * x ^ 2) (2 * rt ^ 2)) x) :
    (h ≤ 20 → 0 < splitRate 16 rt 4 x) ∧ (22 ≤ h → splitRate 16 rt 4 x < 0) := by
  obtain ⟨hl, hu⟩ := rth_sq_bounds hrt hrt2
  have e := steady_eq hss
  obtain ⟨hs, hh⟩ := four_copies hrt hrt2 (x := x)
  constructor
  · intro hd
    apply hs
    by_contra hc
    push Not at hc
    have hx1 : 877 / 1000 ≤ x := by nlinarith
    have hB : 237 / 10 ≤ 1 / 5 - 16 * (4 - 1) * rt ^ 2 + (16 * (4 - 1) - 1) * x ^ 2 + (x ^ 2) ^ 2 := by nlinarith
    nlinarith
  · intro hd
    apply hh
    by_contra hc
    push Not at hc
    have hx1 : x ≤ 8832 / 10000 := by nlinarith
    have hB : 1 / 5 - 16 * (4 - 1) * rt ^ 2 + (16 * (4 - 1) - 1) * x ^ 2 + (x ^ 2) ^ 2 ≤ 243 / 10 := by nlinarith
    nlinarith

/-- **AT THE ORGANISM'S DRIVES, FIVE OR MORE COPIES HOLD TOGETHER.** For `n ≥ 5` copies lit together at a drive of
`14.5` or more, the split rate is negative: the tie is stable. -/
theorem many_hold_at_drive {rt x h n : ℝ} (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hrt2 : rt ^ 2 ≤ 1 / 2) (hx : 0 < x)
    (hn : 5 ≤ n) (hh : 29 / 2 ≤ h)
    (hss : h = DrivenLighting.phi (CoLitCopies.colitInhibition n (2 * x ^ 2) (2 * rt ^ 2)) x) :
    splitRate 16 rt n x < 0 := by
  rcases le_or_gt (56 / 100) (x ^ 2) with hx2 | hx2
  · exact many_copies_hold hrt hrt2 hn hx2
  · apply (hold_iff_drive hx hss).1.2
    have hx1 : x ≤ 7484 / 10000 := by nlinarith
    have hx3 : x ^ 3 ≤ 4192 / 10000 := by nlinarith
    have : 0 ≤ x ^ 5 := by positivity
    nlinarith

/-! ## Bounded theorem-graph surface -/

def node_split_is_race : NodeMeta :=
  { decl := ``split_is_race, rung := 0, kind := .proven, root := .mathematics,
    title := "Two of n equal copies racing under lit-only inhibition, the other n - 2 lit at amplitude x: the race difference is RaceLead's race_diff_lit with the rest R = (n - 2)(x^2 - theta^2), and its factor at the tie is the split rate",
    paper := "CopiesSplit.lean; RaceLead.lean" }

def node_splitRate_antitone : NodeMeta :=
  { decl := ``splitRate_antitone, rung := 0, kind := .proven, root := .mathematics,
    title := "Every lit copy added slows the split of every pair by kappa (x^2 - theta^2): the split rate falls as the family grows",
    paper := "CopiesSplit.lean" }

def node_hold_iff_drive : NodeMeta :=
  { decl := ``hold_iff_drive, rung := 0, kind := .proven, root := .mathematics,
    title := "At the symmetric co-lit steady state x * splitRate = 34 x^3 - 4 x^5 - h: n copies lit together stay together iff their drive exceeds 34 x^3 - 4 x^5, and one wins iff it is below",
    paper := "CopiesSplit.lean; CoLitCopies.lean; DrivenLighting.lean" }

def node_few_split_at_drive : NodeMeta :=
  { decl := ``few_split_at_drive, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.215 (2026-11-09): single-copy drives up to 27.5 (CoLitCopies' organism bound)",
                "constants: LIT = 2 r_th^2, lateral strength 4 (organism/substrate.py), so kappa = 16"],
    title := "As built, at any drive up to 27.5, two or three copies lit together split: their tie is unstable and one copy wins",
    paper := "CopiesSplit.lean; v15/DESIGN.md 11.217" }

def node_four_at_drive : NodeMeta :=
  { decl := ``four_at_drive, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.215 (2026-11-09): single-copy drives about 20 to 27.5",
                "constants: LIT = 2 r_th^2, lateral strength 4 (organism/substrate.py), so kappa = 16"],
    title := "As built, four copies lit together split at drives up to 20 and hold together at drives of 22 or more: the line runs through the organism's range",
    paper := "CopiesSplit.lean; v15/DESIGN.md 11.217" }

def node_many_hold_at_drive : NodeMeta :=
  { decl := ``many_hold_at_drive, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.215 (2026-11-09): single-copy drives about 20 to 27.5",
                "constants: LIT = 2 r_th^2, lateral strength 4 (organism/substrate.py), so kappa = 16"],
    title := "As built, five or more copies lit together at a drive of 14.5 or more hold together: their tie is stable",
    paper := "CopiesSplit.lean; v15/DESIGN.md 11.217" }

end Foundation.Rung0.CopiesSplit

#print axioms Foundation.Rung0.CopiesSplit.split_is_race
#print axioms Foundation.Rung0.CopiesSplit.splitRate_antitone
#print axioms Foundation.Rung0.CopiesSplit.hold_iff_drive
#print axioms Foundation.Rung0.CopiesSplit.few_split_at_drive
#print axioms Foundation.Rung0.CopiesSplit.four_at_drive
#print axioms Foundation.Rung0.CopiesSplit.many_hold_at_drive
