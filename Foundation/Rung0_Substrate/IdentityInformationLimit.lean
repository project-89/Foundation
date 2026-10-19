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

* `splitBudget_exact`, `allPass_ge`: the split side's own budget from the registration criterion. With per-world
  false-split probabilities at most `b = 1 − (1 − β)^{1/m}`, m independent fresh worlds all pass with probability at
  least `(1 − b)^m = 1 − β` (d211: b = 0.0102 for five worlds at 95 %, against the shared schedule's 0.05).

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

/-! ## The split side's budget from the registration criterion (d211) -/

/-- The per-revision budget that lets `m` independent worlds pass together with probability `1 − β`. -/
noncomputable def splitBudget (β : ℝ) (m : ℕ) : ℝ := 1 - (1 - β) ^ ((1 : ℝ) / m)

/-- **THE BUDGET IS EXACT.** `(1 − b)^m = 1 − β` for `b = 1 − (1 − β)^{1/m}`, `0 ≤ β ≤ 1`, `m ≥ 1`. -/
theorem splitBudget_exact {β : ℝ} (hβ0 : 0 ≤ β) (hβ1 : β ≤ 1) {m : ℕ} (hm : 0 < m) :
    (1 - splitBudget β m) ^ m = 1 - β := by
  unfold splitBudget
  have h0 : 0 ≤ 1 - β := by linarith
  rw [sub_sub_cancel, ← Real.rpow_natCast, ← Real.rpow_mul h0]
  have : (1 : ℝ) / m * m = 1 := by
    have : (m : ℝ) ≠ 0 := by exact_mod_cast hm.ne'
    field_simp
  rw [this, Real.rpow_one]

/-- **EVERY WORLD WITHIN BUDGET ⇒ ALL PASS WITH PROBABILITY ≥ (1 − b)^m.** For independent per-world failure
probabilities `p_i ∈ [0, b]`, the probability that no world fails, `Π (1 − p_i)`, is at least `(1 − b)^m`. -/
theorem allPass_ge {m : ℕ} (p : Fin m → ℝ) {b : ℝ} (hp : ∀ i, 0 ≤ p i ∧ p i ≤ b) (hb : b ≤ 1) :
    (1 - b) ^ m ≤ ∏ i, (1 - p i) := by
  have h : ∏ _i : Fin m, (1 - b) ≤ ∏ i, (1 - p i) :=
    Finset.prod_le_prod (fun i _ => by linarith) (fun i _ => by linarith [(hp i).2])
  simpa using h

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

def node_splitBudget_exact : NodeMeta :=
  { decl := ``splitBudget_exact, rung := 0, kind := .proven, root := .mathematics,
    title := "The split budget b = 1 - (1 - beta)^(1/m) makes m independent worlds pass together with probability exactly 1 - beta at the budget (d211: b = 0.0102 for five fresh worlds at 95%)",
    paper := "IdentityInformationLimit.lean; v15/address_arms.SplitBudgetMixin" }

def node_allPass_ge : NodeMeta :=
  { decl := ``allPass_ge, rung := 0, kind := .proven, root := .mathematics,
    title := "Independent per-world failure probabilities within b give all-pass probability >= (1 - b)^m",
    paper := "IdentityInformationLimit.lean" }

end Foundation.Rung0.IdentityInformationLimit
