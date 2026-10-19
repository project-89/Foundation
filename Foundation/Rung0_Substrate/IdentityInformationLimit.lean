/-
Rung 0 (substrate) — THE IDENTITY DECISION'S INFORMATION LIMIT (Le Cam's two-point bound; near-copy R4 vs R5).

THE ORGANISM PIECE (v15/DESIGN.md 9.5, 9.10; research_night/separation identity_limit.py): when a committed memory
fails, the identity test decides from the failing presentations whether the memory's OWN stimulus changed its rule
('changed': revise, R5) or a NEAR COPY arrived ('split': keep the memory, learn the copy elsewhere, R4). For a copy at
code overlap ρ_c near 1 the two hypotheses predict nearly the same failure samples, and no statistic separates them:
the separation report's exact Bayes test, with 32 own observations, splits a 0.95-overlap copy only 0.74 of the time.

WHAT IS PROVEN (kernel-checked; Mathlib), for any finite sample space and any decision rule:
* `tv_nonneg`, `posPart_sum_eq_tv`: the total-variation distance `TV(p, q) = ½ Σ |p − q|` equals `Σ (p − q)₊` when
  `p` and `q` have equal mass.
* `decision_gap_le_tv`: `P_p(D) − P_q(D) ≤ TV(p, q)` for every decision set `D`.
* `identity_tradeoff`: if the test calls 'changed' with power `≥ 1 − β` when the own stimulus changed (law `p`) and
  `TV(p, q) ≤ δ` for a copy's law `q`, then it calls 'changed' on that copy with probability `≥ 1 − β − δ`: a false
  overwrite of the original, whatever the statistic.

CONSEQUENCE: a per-cue near-copy criterion ("no A cue drops ≥ 0.25") cannot hold for copies whose failure laws are
within TV δ < 0.75 − β of the own-change law, for ANY reader; the defensible R4 forms (DESIGN 9.10) average over the
world's A cues or measure each pair against its own information limit.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.IdentityInformationLimit

open Foundation.Meta

variable {Ω : Type*} [Fintype Ω] [DecidableEq Ω]

/-- Total-variation distance of two mass functions on a finite space. -/
noncomputable def tv (p q : Ω → ℝ) : ℝ := (∑ x, |p x - q x|) / 2

/-- The mass a decision set receives. -/
noncomputable def mass (p : Ω → ℝ) (D : Finset Ω) : ℝ := ∑ x ∈ D, p x

theorem tv_nonneg (p q : Ω → ℝ) : 0 ≤ tv p q := by
  unfold tv; positivity

/-- With equal total mass, `Σ (p − q)₊ = TV(p, q)`. -/
theorem posPart_sum_eq_tv (p q : Ω → ℝ) (h : ∑ x, p x = ∑ x, q x) :
    ∑ x, max (p x - q x) 0 = tv p q := by
  unfold tv
  have hpos : ∀ x, |p x - q x| = 2 * max (p x - q x) 0 - (p x - q x) := by
    intro x
    rcases le_total 0 (p x - q x) with hx | hx
    · rw [abs_of_nonneg hx, max_eq_left hx]; ring
    · rw [abs_of_nonpos hx, max_eq_right hx]; ring
  have hsum : ∑ x, (p x - q x) = 0 := by rw [Finset.sum_sub_distrib, h, sub_self]
  rw [Finset.sum_congr rfl (fun x _ => hpos x), Finset.sum_sub_distrib, hsum, ← Finset.mul_sum]
  ring

/-- **LE CAM'S TWO-POINT BOUND.** For equal-mass `p, q` and every decision set `D`, `P_p(D) − P_q(D) ≤ TV(p, q)`. -/
theorem decision_gap_le_tv (p q : Ω → ℝ) (h : ∑ x, p x = ∑ x, q x) (D : Finset Ω) :
    mass p D - mass q D ≤ tv p q := by
  rw [← posPart_sum_eq_tv p q h]
  unfold mass
  rw [← Finset.sum_sub_distrib]
  calc ∑ x ∈ D, (p x - q x) ≤ ∑ x ∈ D, max (p x - q x) 0 :=
        Finset.sum_le_sum (fun x _ => le_max_left _ _)
    _ ≤ ∑ x, max (p x - q x) 0 :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ D) (fun x _ _ => le_max_right _ _)

/-- **THE IDENTITY TRADE-OFF.** If the decision `D` ('changed') has power `≥ 1 − β` under the own-change law `p` and
the copy's law `q` is within TV `δ` of `p`, then `D` fires on the copy with probability `≥ 1 − β − δ`. -/
theorem identity_tradeoff (p q : Ω → ℝ) (h : ∑ x, p x = ∑ x, q x) (D : Finset Ω) {β δ : ℝ}
    (hpow : 1 - β ≤ mass p D) (htv : tv p q ≤ δ) : 1 - β - δ ≤ mass q D := by
  have := decision_gap_le_tv p q h D
  linarith

/-! ## Registered nodes -/

def node_posPart_sum_eq_tv : NodeMeta :=
  { decl := ``posPart_sum_eq_tv, rung := 0, kind := .proven, root := .mathematics,
    title := "For equal-mass p, q on a finite space, sum (p - q)_+ = TV(p, q) = (1/2) sum |p - q|",
    paper := "IdentityInformationLimit.lean" }

def node_decision_gap_le_tv : NodeMeta :=
  { decl := ``decision_gap_le_tv, rung := 0, kind := .proven, root := .mathematics,
    title := "Le Cam's two-point bound: for every decision set D, P_p(D) - P_q(D) <= TV(p, q)",
    paper := "IdentityInformationLimit.lean" }

def node_identity_tradeoff : NodeMeta :=
  { decl := ``identity_tradeoff, rung := 0, kind := .proven, root := .mathematics,
    title := "THE IDENTITY TRADE-OFF: a 'changed' call with power >= 1 - beta fires on a copy whose failure law is within TV delta with probability >= 1 - beta - delta (R5 power costs near-copy R4 at the information limit, for any statistic)",
    paper := "IdentityInformationLimit.lean; v15/DESIGN.md 9.10; research_night/separation identity_limit.py" }

end Foundation.Rung0.IdentityInformationLimit
