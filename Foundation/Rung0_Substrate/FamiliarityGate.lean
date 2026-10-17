/-
Rung 0 (substrate correspondence for a controller decision) — THE FAMILIARITY GATE IS A THRESHOLD ON A PHYSICAL
CURRENT, AND THE BODY'S EXCLUSIVE ARBITRATION RETURNS THE ROUTED READ'S ANSWER.

The nursery learner decides "familiar" (a register answers; in learning, the register is engaged) vs "novel" (recruit;
at read, the slow store answers) by the KEY MATCH of the presented cue against each register: the mean over the
register's units of |⟨K_u, u⟩| / (‖K_u‖ ‖u‖), K_u the unit's sensory → register coupling row and u the masked cue
phasors (`key_match__RewardSegEP`). NurseryV015U3 runs with `use_proto = False`, so this coupling-based value is the
learner's own test; no stored prototype enters (checked 2026-10-16 on every captured d158 evaluation state).

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `keyMatch_nonneg`, `keyMatch_le_one`: the key match is a normalized overlap in [0, 1] (Cauchy–Schwarz).
* `rawCurrent_threshold_iff`, `registerCurrent_threshold_iff`: when every coupling row has norm ν > 0 and the cue has
  norm μ > 0, keyMatch ≥ θ iff the RAW current ‖⟨K, u⟩‖ (summed over the register's units) reaches (units) · ν μ θ.
  The key writer (`crm_key`) rescales every sensory → register row to 4 · init_ph = 1.2, and the W1 world masks
  exactly 5 of 16 sites, so ‖u‖ = √11 for every presentation: one fixed current threshold is the learner's
  familiarity test for every register and every presentation. "Familiar" is the current a register's units receive.
* `familiarDecision_eq_of_margin`: a physically measured familiarity within δ of the reference value gives the same
  decision whenever the reference is more than δ from the threshold (a sign-preservation corollary).
* `exclusiveRead_eq_routed`: the body's exclusive arbitration (familiar → the register branch, a free settle in which
  the registers compete, the dense store off; novel → the store branch, registers disconnected, store on) returns the
  routed read's answer whenever the familiarity decision lies outside the δ band and the register competition has the
  winner margin of `physicalSelector_eq_ideal_of_scoreError`. `exclusiveRead_eq_routed_of_exact`: with the coupling
  current itself as the familiarity (δ = 0, the U3 case), only the selection margin is needed.

SCOPE: as in MarginStablePhysicalSelection, the free settle's register competition is modelled as a top-one selector on
a physical score uniformly within `scoreError` of the ideal one, and each branch's answer given its selection is the
same function in both reads. Receipts: d158 (familiarity identical on the captured states), d132 (selection margin
certified on 28-54% of presentations).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.MarginStablePhysicalSelection

namespace Foundation.Rung0.FamiliarityGate

open Foundation.Meta Foundation.Rung0 Foundation.Rung0.PhysicalNursery
open scoped InnerProductSpace

variable {n : ℕ}

/-- The key match of the cue `u` against the coupling row `K`: |⟨K, u⟩| / (‖K‖ ‖u‖). -/
noncomputable def keyMatch (K u : EuclideanSpace ℂ (Fin n)) : ℝ :=
  ‖(⟪K, u⟫_ℂ : ℂ)‖ / (‖K‖ * ‖u‖)

theorem keyMatch_nonneg (K u : EuclideanSpace ℂ (Fin n)) : 0 ≤ keyMatch K u :=
  div_nonneg (norm_nonneg _) (mul_nonneg (norm_nonneg _) (norm_nonneg _))

/-- **A NORMALIZED OVERLAP.** Cauchy–Schwarz bounds the key match by one. -/
theorem keyMatch_le_one (K u : EuclideanSpace ℂ (Fin n)) : keyMatch K u ≤ 1 := by
  unfold keyMatch
  rcases eq_or_lt_of_le (mul_nonneg (norm_nonneg K) (norm_nonneg u)) with h | h
  · rw [← h, div_zero]
    exact zero_le_one
  · rw [div_le_one h]
    exact norm_inner_le_norm K u

/-- **THE FAMILIARITY TEST IS A CURRENT THRESHOLD (one unit).** With the row norm `ν > 0` and the cue norm `μ > 0`,
`keyMatch K u ≥ θ` iff the raw current `‖⟨K, u⟩‖` reaches `ν μ θ`. -/
theorem rawCurrent_threshold_iff (K u : EuclideanSpace ℂ (Fin n)) {ν μ θ : ℝ} (hK : ‖K‖ = ν) (hu : ‖u‖ = μ)
    (hν : 0 < ν) (hμ : 0 < μ) :
    θ ≤ keyMatch K u ↔ ν * μ * θ ≤ ‖(⟪K, u⟫_ℂ : ℂ)‖ := by
  unfold keyMatch
  rw [hK, hu, le_div_iff₀ (mul_pos hν hμ)]
  constructor <;> intro h <;> linarith

/-- **THE FAMILIARITY TEST IS A CURRENT THRESHOLD (a register).** A register's familiarity is the mean key match over
its units; when every row has norm `ν > 0` and the cue norm is `μ > 0`, it reaches `θ` iff the current summed over the
register's units reaches `|units| ν μ θ`. -/
theorem registerCurrent_threshold_iff {ι : Type*} (s : Finset ι) (hs : s.Nonempty)
    (K : ι → EuclideanSpace ℂ (Fin n)) (u : EuclideanSpace ℂ (Fin n)) {ν μ θ : ℝ}
    (hK : ∀ i ∈ s, ‖K i‖ = ν) (hu : ‖u‖ = μ) (hν : 0 < ν) (hμ : 0 < μ) :
    θ ≤ (∑ i ∈ s, keyMatch (K i) u) / s.card ↔
      (s.card : ℝ) * ν * μ * θ ≤ ∑ i ∈ s, ‖(⟪K i, u⟫_ℂ : ℂ)‖ := by
  have hsum : ∑ i ∈ s, keyMatch (K i) u = (∑ i ∈ s, ‖(⟪K i, u⟫_ℂ : ℂ)‖) / (ν * μ) := by
    rw [Finset.sum_div]
    refine Finset.sum_congr rfl fun i hi => ?_
    unfold keyMatch
    rw [hK i hi, hu]
  have hc : (0 : ℝ) < s.card := by exact_mod_cast hs.card_pos
  rw [hsum, le_div_iff₀ hc, le_div_iff₀ (mul_pos hν hμ)]
  constructor <;> intro h <;> linarith

/-- **THE DECISION IS STABLE OUTSIDE THE ERROR BAND.** A familiarity measured within `δ` of the reference value gives
the reference decision whenever the reference lies more than `δ` from the threshold. -/
theorem familiarDecision_eq_of_margin {θ famRef famPhys δ : ℝ}
    (herr : |famPhys - famRef| ≤ δ) (hmargin : δ < |famRef - θ|) :
    θ ≤ famPhys ↔ θ ≤ famRef := by
  have hsign := residualSign_preserved_of_error_lt_abs (p := famRef - θ) (p' := famPhys - θ) (by
    have hdiff : famPhys - θ - (famRef - θ) = famPhys - famRef := by ring
    rw [hdiff]
    exact lt_of_le_of_lt herr hmargin)
  have hne : famRef - θ ≠ 0 := by
    intro h0
    rw [h0, abs_zero] at hmargin
    have := abs_nonneg (famPhys - famRef)
    linarith
  rcases lt_or_gt_of_ne hne with hneg | hpos
  · have := hsign.2 hneg
    constructor <;> intro h <;> linarith
  · have := hsign.1 hpos
    constructor <;> intro h <;> linarith

/-- The body's exclusive two-branch read: a familiar presentation is answered by the register branch (the registers
compete; `select` is the competition's winner on `score`), a novel one by the store branch. -/
noncomputable def exclusiveRead {Candidate Answer : Type*} (θ fam : ℝ) (select : (Candidate → ℝ) → Candidate)
    (score : Candidate → ℝ) (answerOf : Candidate → Answer) (storeAnswer : Answer) : Answer :=
  if θ ≤ fam then answerOf (select score) else storeAnswer

/-- **THE BODY'S EXCLUSIVE ARBITRATION RETURNS THE ROUTED READ'S ANSWER** when the familiarity decision is outside the
`δ` band and the register competition has the winner margin. -/
theorem exclusiveRead_eq_routed {Candidate Answer : Type*}
    (select : (Candidate → ℝ) → Candidate) (hselect : ∀ s, IsTopOne s (select s))
    (answerOf : Candidate → Answer) (storeAnswer : Answer)
    {θ famRef famPhys δ : ℝ} (herr : |famPhys - famRef| ≤ δ) (hmarginFam : δ < |famRef - θ|)
    (idealScore physicalScore : Candidate → ℝ) (winner : Candidate) (scoreError : ℝ)
    (hmargin : HasWinnerMargin idealScore winner scoreError)
    (hscore : UniformScorePerturbation idealScore physicalScore scoreError) :
    exclusiveRead θ famPhys select physicalScore answerOf storeAnswer =
      exclusiveRead θ famRef select idealScore answerOf storeAnswer := by
  unfold exclusiveRead
  have hdec := familiarDecision_eq_of_margin herr hmarginFam
  by_cases h : θ ≤ famRef
  · rw [if_pos (hdec.mpr h), if_pos h,
      physicalSelector_eq_ideal_of_scoreError select hselect idealScore physicalScore winner scoreError
        hmargin hscore]
  · rw [if_neg (fun hh => h (hdec.mp hh)), if_neg h]

/-- **THE U3 CASE (δ = 0).** When the familiarity is the coupling current itself, the body's exclusive arbitration
returns the routed read's answer under the selection margin alone. -/
theorem exclusiveRead_eq_routed_of_exact {Candidate Answer : Type*}
    (select : (Candidate → ℝ) → Candidate) (hselect : ∀ s, IsTopOne s (select s))
    (answerOf : Candidate → Answer) (storeAnswer : Answer) (θ fam : ℝ)
    (idealScore physicalScore : Candidate → ℝ) (winner : Candidate) (scoreError : ℝ)
    (hmargin : HasWinnerMargin idealScore winner scoreError)
    (hscore : UniformScorePerturbation idealScore physicalScore scoreError) :
    exclusiveRead θ fam select physicalScore answerOf storeAnswer =
      exclusiveRead θ fam select idealScore answerOf storeAnswer := by
  unfold exclusiveRead
  by_cases h : θ ≤ fam
  · rw [if_pos h, if_pos h,
      physicalSelector_eq_ideal_of_scoreError select hselect idealScore physicalScore winner scoreError
        hmargin hscore]
  · rw [if_neg h, if_neg h]

/-! ## Bounded theorem-graph surface -/

def node_keyMatch_le_one : NodeMeta :=
  { decl := ``keyMatch_le_one, rung := 0, kind := .proven, root := .mathematics,
    title := "The key match |<K, u>| / (|K| |u|) is a normalized overlap: at most one (Cauchy-Schwarz)",
    paper := "FamiliarityGate.lean" }

def node_registerCurrent_threshold_iff : NodeMeta :=
  { decl := ``registerCurrent_threshold_iff, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: crm_key rescales every sensory-to-register coupling row to 4 * init_ph = 1.2",
                "receipt: the W1 world masks exactly 5 of 16 sites per presentation, so |u| = sqrt 11",
                "receipt: NurseryV015U3 runs with use_proto = False (key match from the couplings), d158 2026-10-16"],
    title := "With every coupling row at one norm and a fixed cue norm, a register's familiarity (mean key match) reaches theta iff the current its units receive from the sensory layer reaches one fixed threshold",
    paper := "FamiliarityGate.lean; v15/DESIGN.md section 7.17" }

def node_familiarDecision_eq_of_margin : NodeMeta :=
  { decl := ``familiarDecision_eq_of_margin, rung := 0, kind := .proven, root := .controller,
    title := "A familiarity measured within delta of the reference gives the reference decision whenever the reference is more than delta from the threshold",
    paper := "FamiliarityGate.lean" }

def node_exclusiveRead_eq_routed : NodeMeta :=
  { decl := ``exclusiveRead_eq_routed, rung := 0, kind := .proven, root := .controller,
    title := "The body's exclusive arbitration (familiar: registers compete, store off; novel: registers off, store on) returns the routed read's answer when the familiarity decision is outside the error band and the register competition has the winner margin",
    paper := "FamiliarityGate.lean; MarginStablePhysicalSelection.lean; v15/DESIGN.md section 7.17" }

def node_exclusiveRead_eq_routed_of_exact : NodeMeta :=
  { decl := ``exclusiveRead_eq_routed_of_exact, rung := 0, kind := .proven, root := .controller,
    imports := ["receipt: NurseryV015U3 runs with use_proto = False (key match from the couplings), d158 2026-10-16"],
    title := "With the coupling current itself as the familiarity (the U3 case), the body's exclusive arbitration returns the routed read's answer under the selection margin alone",
    paper := "FamiliarityGate.lean; v15/DESIGN.md section 7.17" }

end Foundation.Rung0.FamiliarityGate
