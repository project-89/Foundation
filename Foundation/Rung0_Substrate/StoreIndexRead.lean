/-
Rung 0 (substrate correspondence for a controller decision) — THE SLOW STORE'S INDEX: THE SIZE-AWARE STORE-VS-REGISTER
DECISION IS A COMPARISON OF TWO BIASED CURRENTS, AND THE THREE-BRANCH EXCLUSIVE READ IS MARGIN-STABLE.

The v0.15 learner (NurseryV015U3, `respond__V014q3` with READ_EXCESS) answers a presentation from the slow store alone
when the best consolidated memory's size-aware excess beats every committed register's by READ_MARGIN: L1Law's
`excessRead`, m_idx − S(n_idx) > m_reg − S(n_reg) + margin, with S the L1 law's expected self-match. It computes both
matches from stored records (centroids of examples). The physical read (`gated_read.drive_index_read`, d163–d168)
computes the same comparison from currents: one index unit per consolidated memory whose coupling row is the memory's
key, read like a register key (FamiliarityGate's `keyMatch`), with the intrinsic bias S(n_idx); and each committed
register's input current with the bias S(n_acc).

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `indexClaim_iff_excessRead`: the index unit wins exactly when L1Law's size-aware read answers from the slow store, with
  both matches the key-match currents and both biases the L1-law values.
* `indexClaim_stable`: a store-vs-register decision computed from physical excesses whose DIFFERENCE is within δ of the
  reference difference agrees with the reference decision whenever the reference difference is more than δ from the
  margin; `excessDiff_err_le`: the difference errs by at most the sum of the two excess errors.
* `biasedCurrent_younger_wins`: in the winner-take-all on biased currents (current − S(n), n the successes since the
  register's last rewrite), the younger memory wins at equal current (L1Law.sLaw_strictMono).
* `indexRead_eq_reference`: the body's three-branch exclusive read (index claim → the dense store alone; else familiar
  → the qualifying registers compete, store off; else the novel branch) returns the reference read's answer under the
  index margin, the familiarity margin (FamiliarityGate) and the register competition's winner margin
  (MarginStablePhysicalSelection).

SCOPE: as in FamiliarityGate, each branch's answer given its decision is the same function in both reads; the register
competition is modelled as a top-one selector on a score uniformly within `scoreError` of the ideal one. The index keys
are written at consolidation (the memory's example centroid; a scaffold write); the read is the currents. Receipts:
d163/d164 (U3 end states: the physical read's excesses against U3's record-based ones).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.FamiliarityGate
import Foundation.Rung0_Substrate.L1Law

namespace Foundation.Rung0.StoreIndexRead

open Foundation.Meta Foundation.Rung0 Foundation.Rung0.PhysicalNursery Foundation.Rung0.FamiliarityGate
open Foundation.Rung0.L1Law

variable {n : ℕ}

/-- The index unit's size-aware excess: its key-match current less the L1-law expected self-match of a key built from
`nIdx` observations. -/
noncomputable def indexExcess (S : ℕ → ℝ) (K u : EuclideanSpace ℂ (Fin n)) (nIdx : ℕ) : ℝ :=
  keyMatch K u - S nIdx

/-- **THE INDEX CLAIM IS THE SIZE-AWARE READ.** The index unit (key `Kidx`, built from `nIdx` observations) beats the
register (key `Kreg`, `nReg` observations) by the margin exactly when L1Law's `excessRead` answers from the slow store,
with both matches the key-match currents. -/
theorem indexClaim_iff_excessRead (S : ℕ → ℝ) (margin : ℝ) (Kidx Kreg u : EuclideanSpace ℂ (Fin n)) (nIdx nReg : ℕ) :
    indexExcess S Kreg u nReg + margin < indexExcess S Kidx u nIdx ↔
      excessRead S margin (keyMatch Kidx u) (keyMatch Kreg u) nIdx nReg := by
  unfold indexExcess excessRead
  constructor <;> intro h <;> linarith

/-- **THE STORE-VS-REGISTER DECISION IS STABLE OUTSIDE THE ERROR BAND.** If the physical excess difference is within
`δ` of the reference difference and the reference difference is more than `δ` from the margin, both decide alike. -/
theorem indexClaim_stable {m dRef dPhys δ : ℝ} (herr : |dPhys - dRef| ≤ δ) (hmargin : δ < |dRef - m|) :
    m < dPhys ↔ m < dRef := by
  have hsign := residualSign_preserved_of_error_lt_abs (p := dRef - m) (p' := dPhys - m) (by
    have hdiff : dPhys - m - (dRef - m) = dPhys - dRef := by ring
    rw [hdiff]
    exact lt_of_le_of_lt herr hmargin)
  have hne : dRef - m ≠ 0 := by
    intro h0
    rw [h0, abs_zero] at hmargin
    have := abs_nonneg (dPhys - dRef)
    linarith
  rcases lt_or_gt_of_ne hne with hneg | hpos
  · have := hsign.2 hneg
    constructor <;> intro h <;> linarith
  · have := hsign.1 hpos
    constructor <;> intro h <;> linarith

/-- The excess difference errs by at most the sum of the index's and the register's excess errors. -/
theorem excessDiff_err_le {eIdxRef eIdxPhys eRegRef eRegPhys a b : ℝ}
    (hIdx : |eIdxPhys - eIdxRef| ≤ a) (hReg : |eRegPhys - eRegRef| ≤ b) :
    |(eIdxPhys - eRegPhys) - (eIdxRef - eRegRef)| ≤ a + b := by
  have h : (eIdxPhys - eRegPhys) - (eIdxRef - eRegRef) = (eIdxPhys - eIdxRef) - (eRegPhys - eRegRef) := by ring
  rw [h]
  calc |(eIdxPhys - eIdxRef) - (eRegPhys - eRegRef)| ≤ |eIdxPhys - eIdxRef| + |eRegPhys - eRegRef| := abs_sub _ _
    _ ≤ a + b := add_le_add hIdx hReg

/-- **A JUST-REWRITTEN REGISTER WINS TIES.** In the winner-take-all on biased currents (a register's current less
S(n), n its successes since its last rewrite), two registers drawing the same current are ordered by their counts: the
one with fewer successes (the younger memory) has the larger biased current, for noisy observations (ρ < 1). After a
revision the rewritten register outranks the old one at equal drive (d165: the CLS arm's seed 101). -/
theorem biasedCurrent_younger_wins (ρ : ℝ) (hρ0 : 0 < ρ) (hρ1 : ρ < 1) {nYoung nOld : ℕ} (hn : 1 ≤ nYoung)
    (hlt : nYoung < nOld) (m : ℝ) : m - sLaw ρ nOld < m - sLaw ρ nYoung := by
  have := sLaw_strictMono ρ hn hlt hρ0 hρ1
  linarith

/-- The body's three-branch exclusive read: the dense store alone when the index's excess over the best register's
(`dExc`) beats the margin; otherwise FamiliarityGate's exclusive read (familiar → the registers compete; novel → the
novel branch). -/
noncomputable def indexRead {Candidate Answer : Type*} (θ m fam dExc : ℝ) (select : (Candidate → ℝ) → Candidate)
    (score : Candidate → ℝ) (answerOf : Candidate → Answer) (storeAlone novel : Answer) : Answer :=
  if m < dExc then storeAlone else exclusiveRead θ fam select score answerOf novel

/-- **THE THREE-BRANCH EXCLUSIVE READ RETURNS THE REFERENCE READ'S ANSWER** under the index margin, the familiarity
margin and the register competition's winner margin. -/
theorem indexRead_eq_reference {Candidate Answer : Type*}
    (select : (Candidate → ℝ) → Candidate) (hselect : ∀ s, IsTopOne s (select s))
    (answerOf : Candidate → Answer) (storeAlone novel : Answer)
    {θ m famRef famPhys δ dRef dPhys δ' : ℝ}
    (herr : |famPhys - famRef| ≤ δ) (hmarginFam : δ < |famRef - θ|)
    (herrIdx : |dPhys - dRef| ≤ δ') (hmarginIdx : δ' < |dRef - m|)
    (idealScore physicalScore : Candidate → ℝ) (winner : Candidate) (scoreError : ℝ)
    (hmargin : HasWinnerMargin idealScore winner scoreError)
    (hscore : UniformScorePerturbation idealScore physicalScore scoreError) :
    indexRead θ m famPhys dPhys select physicalScore answerOf storeAlone novel =
      indexRead θ m famRef dRef select idealScore answerOf storeAlone novel := by
  unfold indexRead
  have hidx := indexClaim_stable herrIdx hmarginIdx
  by_cases h : m < dRef
  · rw [if_pos (hidx.mpr h), if_pos h]
  · rw [if_neg (fun hh => h (hidx.mp hh)), if_neg h]
    exact exclusiveRead_eq_routed select hselect answerOf novel herr hmarginFam idealScore physicalScore winner
      scoreError hmargin hscore

/-! ## Bounded theorem-graph surface -/

def node_indexClaim_iff_excessRead : NodeMeta :=
  { decl := ``indexClaim_iff_excessRead, rung := 0, kind := .proven, root := .controller,
    title := "The slow store's index unit (a consolidated memory's key read as a coupling current, biased by the L1-law self-match S(n)) beats a register exactly when the size-aware read (excessRead) answers from the store",
    paper := "StoreIndexRead.lean; L1Law.lean; v15/DESIGN.md section 7.20" }

def node_indexClaim_stable : NodeMeta :=
  { decl := ``indexClaim_stable, rung := 0, kind := .proven, root := .controller,
    title := "A store-vs-register decision from physical excesses whose difference is within delta of the reference decides as the reference whenever the reference difference is more than delta from the margin",
    paper := "StoreIndexRead.lean" }

def node_biasedCurrent_younger_wins : NodeMeta :=
  { decl := ``biasedCurrent_younger_wins, rung := 0, kind := .proven, root := .mathematics,
    title := "In a winner-take-all on biased currents (current minus the L1-law self-match S(n)), the register with fewer successes since its last rewrite wins at equal current",
    paper := "StoreIndexRead.lean; L1Law.lean" }

def node_indexRead_eq_reference : NodeMeta :=
  { decl := ``indexRead_eq_reference, rung := 0, kind := .proven, root := .controller,
    imports := ["receipt: d163/d164 - on U3's end states the physical index read (gated_read.drive_index_read) scores capacity 0.893 vs U3's routed read 0.875"],
    title := "The body's three-branch exclusive read (index claim: the store alone; familiar: the qualifying registers compete, store off; novel: the novel branch) returns the reference read's answer under the index, familiarity and selection margins",
    paper := "StoreIndexRead.lean; FamiliarityGate.lean; v15/DESIGN.md section 7.20" }

end Foundation.Rung0.StoreIndexRead
