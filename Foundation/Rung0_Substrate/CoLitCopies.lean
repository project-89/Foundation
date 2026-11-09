/-
Rung 0 (the recall's read) — COPIES OF ONE ANSWER THAT LIGHT TOGETHER SHARE THEIR DRIVE. THE INHIBITION THEY PUT ON
THE FILLERS IS CAPPED BY THE DRIVE OVER 8 r, SO AT THE ORGANISM'S DRIVE ANY TWO OR MORE OF THEM GIVE LESS THAN ONE COPY
ALONE.

DESIGN 11.215 (2026-11-09 09:57). WHY. On FCXP0KS the read certificate's coverage (H-READ) fell from 0.990 and 0.988 at
16 back to 0.946 and 0.887 at 24 back. Per recall (scratch d1215/cert_detail), every recall lost is one in which other
memories of the target that answer the same class (copies: FamilySpread's extra homes) are lit beside the winner: 8 of
185 and 18 of 177 recalls, none certified, all right, no filler lit. Without co-lighting the coverage is 0.989 and
0.987. In those recalls the total lit power the fillers see is 4.3-5.1, against 6.7-7.8 when one copy is lit.

The substrate's lit-only inhibition on a unit is 8 times the lit power `P - LIT` of every other lit register
(organism/substrate.py `lateral_inhibition`: `2 L` with `L = 4`). MouthCapture's certificate (`column_capped_held_out`)
takes any inhibition `I`, so an unlit filler unit can be certified at `I = 8 T`, `T` the total lit power. This file says
what copies lit together do to `T`.

THE MODEL. `n` registers of 2 units, every unit at amplitude `r ≥ 0` with drive `h`, in a steady state of
DrivenLighting's law `h = phi I r` under the lit-only inhibition of the other `n - 1` registers:
`I = 8 (n - 1)(2 r² - LIT)` (`colitInhibition`). The total lit power is `T = n (2 r² - LIT)`.

WHAT IS PROVEN (kernel-checked; Mathlib and DrivenLighting):
* `drive_bound`: in every steady state with `r ≥ 0`, `r I ≤ h + 1/20`. The bracket `1/5 - r² + r⁴` is
  `(r² - 1/2)² - 1/20`, at least `-1/20` and nonnegative from `r = 1`.
* `colit_share_le` (THE SHARED DRIVE): `8 (n - 1) r T ≤ n (h + 1/20)`. Copies lit together hold their total lit power to
  about `(n/(n - 1)) h / (8 r)`.
* `one_copy_inhibition`: one copy alone is not inhibited by itself (`colitInhibition 1 P LIT = 0`), so the fillers see
  its whole lit power `P - LIT`.
* `colit_total_lt` (THE CAP, for every `n ≥ 2`): if `τ ≥ 6 LIT`, `ρ² ≤ LIT/2` and `h + 1/20 < 8 τ ρ`, then `T < τ`.
  A total of `τ` or more would force `(r (n - 1))² ≥ (LIT/2) n²`, because
  `(LIT n + τ)(n - 1)² - LIT n³ = (τ - 6 LIT)(n - 1)² + LIT (n - 2)(4 n - 3) ≥ 0` for `n ≥ 2`; the shared drive would then
  give `8 τ ρ ≤ h + 1/20`.
* `rt_lt_526`: the switching amplitude (the lower root of `r⁴ - r² + 1/5`) is below `0.526`.
* `organism_colit_cut` (THE ORGANISM): as built (`LIT = 2 · 0.526²`), at any drive up to `27.5`, every symmetric co-lit
  state of `n ≥ 2` copies has `T < 6.6`. A drive of `27.5` is one copy of power `8.35` lit alone, the largest
  single-copy median measured at 24 back (DESIGN 11.215, unit (class 0, target 8) on seed 105).
* `organism_colit_budget`: there the certificate's budget `r_th 8 T` is below `27.78`.
* `organism_one_copy`: one copy alone at power at least `8` leaves `T` at least `7.44`.
* So the certificate cannot cover a recall whose copies light together at the measured inputs: its left side
  `H_k + κ M` was at least `27.87` at the co-lit recalls on 105 (`25.4` on 106, whose drives are lower). It covers the
  single-copy recalls (0.987-0.989 measured).

SCOPE:
* symmetric steady states: equal drives, both units of a register alike. Real copies are not symmetric; this law
  underestimates the measured total by 10-35% on 106 (DESIGN 11.215);
* the drive `h` is an input, measured through the single copy's power, not derived from the keys and the reading;
* no noise and no transient race; which copies light together is not modelled (FamilySpread says why copies exist:
  every extra home is paid for by a harmful mark).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.DrivenLighting

namespace Foundation.Rung0.CoLitCopies

open Foundation.Meta

/-- The lit-only inhibition on a unit of one of `n` co-lit registers of power `P` each: 8 times the lit power of the
other `n - 1` registers (organism/substrate.py `lateral_inhibition`, `2 L` with `L = 4`). -/
noncomputable def colitInhibition (n P lit : ℝ) : ℝ := 8 * (n - 1) * (P - lit)

/-- One copy alone receives no inhibition from itself. -/
theorem one_copy_inhibition (P lit : ℝ) : colitInhibition 1 P lit = 0 := by
  unfold colitInhibition
  ring

/-- **THE RESPONSE BOUND WITH ITS CONSTANT.** In every steady state `h = phi I r` with `r ≥ 0`, `r I ≤ h + 1/20`. -/
theorem drive_bound {I r h : ℝ} (hr : 0 ≤ r) (hss : h = DrivenLighting.phi I r) : r * I ≤ h + 1 / 20 := by
  rw [hss]
  unfold DrivenLighting.phi
  rcases le_or_gt 1 r with h1 | h1
  · have h2 : 1 ≤ r ^ 2 := by nlinarith
    have h3 : 0 ≤ r ^ 4 - r ^ 2 := by nlinarith [mul_nonneg (by linarith : (0 : ℝ) ≤ r ^ 2 - 1) (sq_nonneg r)]
    nlinarith [mul_nonneg hr h3]
  · nlinarith [mul_nonneg hr (sq_nonneg (r ^ 2 - 1 / 2))]

/-- **THE SHARED DRIVE.** `n` co-lit registers of 2 units at amplitude `r`, each unit in a steady state `h = phi I r`
under the lit-only inhibition of the other `n - 1`, have total lit power `T = n (2 r² - LIT)` with
`8 (n - 1) r T ≤ n (h + 1/20)`. -/
theorem colit_share_le {n r h lit T : ℝ} (hn : 0 ≤ n) (hr : 0 ≤ r)
    (hss : h = DrivenLighting.phi (colitInhibition n (2 * r ^ 2) lit) r) (hT : T = n * (2 * r ^ 2 - lit)) :
    8 * (n - 1) * r * T ≤ n * (h + 1 / 20) := by
  have h1 := drive_bound hr hss
  unfold colitInhibition at h1
  have h2 := mul_le_mul_of_nonneg_left h1 hn
  calc 8 * (n - 1) * r * T = n * (r * (8 * (n - 1) * (2 * r ^ 2 - lit))) := by rw [hT]; ring
    _ ≤ n * (h + 1 / 20) := h2

/-- **THE CAP, FOR EVERY `n ≥ 2`.** If `τ ≥ 6 LIT`, `ρ² ≤ LIT/2` and `h + 1/20 < 8 τ ρ`, the total lit power of
`n ≥ 2` copies lit together at drive `h` is below `τ`. -/
theorem colit_total_lt {n r h lit T τ ρ : ℝ} (hn : 2 ≤ n) (hr : 0 ≤ r) (hlit : 0 < lit)
    (hss : h = DrivenLighting.phi (colitInhibition n (2 * r ^ 2) lit) r) (hT : T = n * (2 * r ^ 2 - lit))
    (hτ : 6 * lit ≤ τ) (hρ2 : ρ ^ 2 ≤ lit / 2) (hcut : h + 1 / 20 < 8 * τ * ρ) : T < τ := by
  by_contra hge
  push Not at hge
  have hn0 : 0 < n := by linarith
  have hshare := colit_share_le hn0.le hr hss hT
  -- a total of `τ` or more: the copies' power, `2 r² n ≥ LIT n + τ`
  have hP : lit * n + τ ≤ 2 * r ^ 2 * n := by
    have : τ ≤ n * (2 * r ^ 2 - lit) := hT ▸ hge
    nlinarith
  -- so `(r (n - 1))² ≥ (LIT/2) n²`
  have hA : (lit * n + τ) * (n - 1) ^ 2 ≤ 2 * r ^ 2 * n * (n - 1) ^ 2 :=
    mul_le_mul_of_nonneg_right hP (sq_nonneg _)
  have hB : 0 ≤ (τ - 6 * lit) * (n - 1) ^ 2 := mul_nonneg (by linarith) (sq_nonneg _)
  have hC : 0 ≤ lit * ((n - 2) * (4 * n - 3)) :=
    mul_nonneg hlit.le (mul_nonneg (by linarith) (by linarith))
  have hsq : lit * n ^ 3 ≤ 2 * n * (r * (n - 1)) ^ 2 := by nlinarith [hA, hB, hC]
  have hhalf : lit / 2 * n ^ 2 ≤ (r * (n - 1)) ^ 2 := by
    by_contra hc
    push Not at hc
    have h2n : 0 < 2 * n := by linarith
    have := mul_lt_mul_of_pos_left hc h2n
    nlinarith [this, hsq]
  have hρsq : (ρ * n) ^ 2 ≤ (r * (n - 1)) ^ 2 := by
    have := mul_le_mul_of_nonneg_right hρ2 (sq_nonneg n)
    nlinarith [this, hhalf]
  have h0 : 0 ≤ r * (n - 1) := mul_nonneg hr (by linarith)
  have hρn : ρ * n ≤ r * (n - 1) := by
    by_contra hc
    push Not at hc
    have hpos : 0 < ρ * n + r * (n - 1) := by linarith
    nlinarith [mul_pos (sub_pos.2 hc) hpos, hρsq]
  have hτ0 : 0 ≤ τ := by linarith
  have h8 : 8 * τ * ρ * n ≤ n * (h + 1 / 20) := by
    have e1 : 8 * τ * (ρ * n) ≤ 8 * τ * (r * (n - 1)) :=
      mul_le_mul_of_nonneg_left hρn (by linarith)
    have e2 : 8 * τ * (r * (n - 1)) ≤ 8 * T * (r * (n - 1)) :=
      mul_le_mul_of_nonneg_right (by linarith) h0
    have e3 : 8 * T * (r * (n - 1)) = 8 * (n - 1) * r * T := by ring
    calc 8 * τ * ρ * n = 8 * τ * (ρ * n) := by ring
      _ ≤ n * (h + 1 / 20) := by linarith [e1, e2, e3, hshare]
  have h9 : 8 * τ * ρ ≤ h + 1 / 20 := by
    by_contra hc
    push Not at hc
    have := mul_lt_mul_of_pos_right hc hn0
    linarith
  linarith

/-- The switching amplitude, the lower root of `r⁴ - r² + 1/5` (`r² ≤ 1/2`), is below `0.526`
(`0.526² = 0.276676` is above the lower root `0.27639`). -/
theorem rt_lt_526 {rt : ℝ} (hrt0 : 0 ≤ rt) (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hlow : rt ^ 2 ≤ 1 / 2) :
    rt < 526 / 1000 := by
  by_contra hge
  push Not at hge
  have hs : (526 / 1000 : ℝ) ^ 2 ≤ rt ^ 2 := by nlinarith
  nlinarith [mul_nonneg (by linarith : (0 : ℝ) ≤ rt ^ 2 - (526 / 1000) ^ 2) (by linarith : (0 : ℝ) ≤ 1 / 2 - rt ^ 2)]

/-- **THE ORGANISM: COPIES LIT TOGETHER CAP THE FILLERS' INHIBITION.** As built (`LIT = 2 · 0.526²`), at any drive up to
`27.5` (one copy of power `8.35` lit alone, the largest single-copy median measured at 24 back), every symmetric co-lit
state of `n ≥ 2` copies has total lit power below `6.6`. -/
theorem organism_colit_cut {n r h T : ℝ} (hn : 2 ≤ n) (hr : 0 ≤ r)
    (hss : h = DrivenLighting.phi (colitInhibition n (2 * r ^ 2) (2 * (526 / 1000) ^ 2)) r)
    (hT : T = n * (2 * r ^ 2 - 2 * (526 / 1000) ^ 2)) (hh : h ≤ 275 / 10) : T < 66 / 10 := by
  refine colit_total_lt (ρ := 526 / 1000) hn hr (by norm_num) hss hT (by norm_num) (by norm_num) ?_
  norm_num
  linarith

/-- **THE CERTIFICATE'S BUDGET UNDER CO-LIT COPIES.** In the same states, the certificate's budget at the whole lit-only
inhibition, `r_th · 8 T`, is below `27.78`, under the left side `H_k + κ M ≥ 27.87` measured at the co-lit recalls on
seed 105 (DESIGN 11.215). -/
theorem organism_colit_budget {n r h T rt : ℝ} (hn : 2 ≤ n) (hr : 0 ≤ r)
    (hss : h = DrivenLighting.phi (colitInhibition n (2 * r ^ 2) (2 * (526 / 1000) ^ 2)) r)
    (hT : T = n * (2 * r ^ 2 - 2 * (526 / 1000) ^ 2)) (hh : h ≤ 275 / 10)
    (hrt0 : 0 ≤ rt) (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hlow : rt ^ 2 ≤ 1 / 2) :
    rt * (8 * T) < 2778 / 100 := by
  have hT66 := organism_colit_cut hn hr hss hT hh
  have hrt5 := rt_lt_526 hrt0 hrt hlow
  rcases le_or_gt 0 T with h0 | h0
  · nlinarith [mul_nonneg (sub_nonneg.2 hrt5.le) h0, mul_nonneg hrt0 (sub_nonneg.2 hT66.le)]
  · nlinarith [mul_nonneg hrt0 (neg_nonneg.2 h0.le)]

/-- One copy lit alone at power at least `8` leaves the fillers a total lit power of at least `7.44`. -/
theorem organism_one_copy {P : ℝ} (hP : 8 ≤ P) : 744 / 100 ≤ P - 2 * (526 / 1000) ^ 2 := by
  norm_num
  linarith

/-! ## Bounded theorem-graph surface -/

def node_drive_bound : NodeMeta :=
  { decl := ``drive_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "A driven bistable unit in steady state h = phi_I(r), r >= 0, has r I <= h + 1/20",
    paper := "CoLitCopies.lean; DrivenLighting.lean" }

def node_colit_share_le : NodeMeta :=
  { decl := ``colit_share_le, rung := 0, kind := .proven, root := .mathematics,
    title := "n copies lit together at drive h, each under the lit-only inhibition of the others, have total lit power T with 8 (n - 1) r T <= n (h + 1/20)",
    paper := "CoLitCopies.lean" }

def node_colit_total_lt : NodeMeta :=
  { decl := ``colit_total_lt, rung := 0, kind := .proven, root := .mathematics,
    title := "For every n >= 2 copies lit together, tau >= 6 LIT, rho^2 <= LIT/2 and h + 1/20 < 8 tau rho give total lit power below tau",
    paper := "CoLitCopies.lean" }

def node_organism_colit_cut : NodeMeta :=
  { decl := ``organism_colit_cut, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.215 (2026-11-09), scratch d1215/cert_detail: single-copy median powers at 24 back, the largest 8.35 (unit (0, 8), seed 105), drive 27.5; co-lit recalls' total lit power 4.3-5.1 measured",
                "constants: LIT = 2 * 0.526^2, lateral strength 4 (organism/substrate.py)"],
    title := "As built, at drive at most 27.5, any n >= 2 copies of one answer lit together (symmetric steady state) leave the fillers a total lit power below 6.6, against at least 7.44 for one copy of power 8 or more",
    paper := "CoLitCopies.lean; v15/DESIGN.md 11.215" }

def node_organism_colit_budget : NodeMeta :=
  { decl := ``organism_colit_budget, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.215 (2026-11-09), scratch d1215/cert_detail: the read certificate's left side at the co-lit recalls on seed 105 is at least 27.87"],
    title := "As built, with copies lit together the read certificate's budget at the whole lit-only inhibition is below 27.78, under the measured left side 27.87: the certificate cannot cover those recalls",
    paper := "CoLitCopies.lean; MouthCapture.lean; v15/DESIGN.md 11.215" }

end Foundation.Rung0.CoLitCopies

#print axioms Foundation.Rung0.CoLitCopies.colit_total_lt
#print axioms Foundation.Rung0.CoLitCopies.organism_colit_cut
#print axioms Foundation.Rung0.CoLitCopies.organism_colit_budget
