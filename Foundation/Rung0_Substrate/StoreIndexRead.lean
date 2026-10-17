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
* The re-entrant beat (the physical chaining hop, d172): `reentrantRead_eq_indexRead_of_noHop` (without a hop the read
  is the three-branch read, so the beat changes only chained answers), `reentrantRead_of_hop` (a chained cue gets the
  read of its outcome pattern) and `reentrantRead_eq_reference` (margin stability of the whole read).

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

/-! ## The re-entrant beat: the physical form of the chaining hop (d172)

U3 answers a chained cue x (phase A' wrote x → o's pattern on the output layer by observation; phase B' rewarded
o → a) with the controller's hop: x is unfamiliar, so the controller engages the best-matching carved register, reads the
output layer's phase pattern p and, if p is familiar, answers the read of p. The physical read
(`gated_read.reentrant_hop`) replaces both choices by currents: a presentation the three-branch read sends to the novel
branch gets a first beat when some carved register's current reaches θ (`famC`), with the store off and those registers
attached; its output pattern is re-entered on the sensory layer and read again by the three-branch read when it drives a
committed register to θ (`famP`). -/

/-- **THE READ WITH THE RE-ENTRANT BEAT.** The three-branch read of the presentation, except that a novel presentation
(no index claim, `fam < θ`) whose first beat runs (`θ ≤ famC`) and whose output pattern is familiar (`θ ≤ famP`) is
answered by the three-branch read of that pattern (index excess `dExcP`, competition score `scoreP`, store answer
`storeAloneP`). -/
noncomputable def reentrantRead {Candidate Answer : Type*} (θ m fam dExc famC famP dExcP : ℝ)
    (select : (Candidate → ℝ) → Candidate) (score scoreP : Candidate → ℝ) (answerOf : Candidate → Answer)
    (storeAlone storeAloneP novel : Answer) : Answer :=
  if m < dExc ∨ θ ≤ fam then indexRead θ m fam dExc select score answerOf storeAlone novel
  else if θ ≤ famC ∧ θ ≤ famP then indexRead θ m famP dExcP select scoreP answerOf storeAloneP novel
  else novel

/-- **THE BEAT CHANGES ONLY CHAINED ANSWERS.** Without a hop (no carved register reaches θ, or the output pattern is
unfamiliar) the re-entrant read is the three-branch read: every presentation the store or a register answers, and every
novel presentation without a familiar output pattern, keeps its answer (set13, d172: revision, pressure, capacity and
near-copy reads unchanged). -/
theorem reentrantRead_eq_indexRead_of_noHop {Candidate Answer : Type*} {θ m fam dExc famC famP dExcP : ℝ}
    (select : (Candidate → ℝ) → Candidate) (score scoreP : Candidate → ℝ) (answerOf : Candidate → Answer)
    (storeAlone storeAloneP novel : Answer) (hno : ¬(θ ≤ famC ∧ θ ≤ famP)) :
    reentrantRead θ m fam dExc famC famP dExcP select score scoreP answerOf storeAlone storeAloneP novel =
      indexRead θ m fam dExc select score answerOf storeAlone novel := by
  unfold reentrantRead
  by_cases h : m < dExc ∨ θ ≤ fam
  · rw [if_pos h]
  · rw [if_neg h, if_neg hno]
    have h1 : ¬ m < dExc := fun hh => h (Or.inl hh)
    have h2 : ¬ θ ≤ fam := fun hh => h (Or.inr hh)
    unfold indexRead exclusiveRead
    rw [if_neg h1, if_neg h2]

/-- **A CHAINED CUE IS ANSWERED BY THE READ OF ITS OUTCOME PATTERN.** A novel presentation whose first beat runs and
whose output pattern is familiar gets the three-branch read of that pattern. -/
theorem reentrantRead_of_hop {Candidate Answer : Type*} {θ m fam dExc famC famP dExcP : ℝ}
    (select : (Candidate → ℝ) → Candidate) (score scoreP : Candidate → ℝ) (answerOf : Candidate → Answer)
    (storeAlone storeAloneP novel : Answer) (hidx : ¬ m < dExc) (hfam : fam < θ) (hC : θ ≤ famC) (hP : θ ≤ famP) :
    reentrantRead θ m fam dExc famC famP dExcP select score scoreP answerOf storeAlone storeAloneP novel =
      indexRead θ m famP dExcP select scoreP answerOf storeAloneP novel := by
  unfold reentrantRead
  have h : ¬(m < dExc ∨ θ ≤ fam) := fun hh => hh.elim hidx (fun h2 => absurd hfam (not_lt.mpr h2))
  rw [if_neg h, if_pos ⟨hC, hP⟩]

/-- **THE RE-ENTRANT READ RETURNS THE REFERENCE READ'S ANSWER** under the margins of every decision it takes (the
presentation's index and familiarity decisions, the first beat's carved-register decision, the output pattern's
familiarity and index decisions) and the winner margins of both register competitions. -/
theorem reentrantRead_eq_reference {Candidate Answer : Type*}
    (select : (Candidate → ℝ) → Candidate) (hselect : ∀ s, IsTopOne s (select s))
    (answerOf : Candidate → Answer) (storeAlone storeAloneP novel : Answer)
    {θ m famRef famPhys δ dRef dPhys δ' cRef cPhys δC pRef pPhys δP dPRef dPPhys δP' : ℝ}
    (herr : |famPhys - famRef| ≤ δ) (hmarginFam : δ < |famRef - θ|)
    (herrIdx : |dPhys - dRef| ≤ δ') (hmarginIdx : δ' < |dRef - m|)
    (herrC : |cPhys - cRef| ≤ δC) (hmarginC : δC < |cRef - θ|)
    (herrP : |pPhys - pRef| ≤ δP) (hmarginP : δP < |pRef - θ|)
    (herrIdxP : |dPPhys - dPRef| ≤ δP') (hmarginIdxP : δP' < |dPRef - m|)
    (idealScore physicalScore idealScoreP physicalScoreP : Candidate → ℝ) (winner winnerP : Candidate)
    (scoreError scoreErrorP : ℝ)
    (hmargin : HasWinnerMargin idealScore winner scoreError)
    (hscore : UniformScorePerturbation idealScore physicalScore scoreError)
    (hmarginSP : HasWinnerMargin idealScoreP winnerP scoreErrorP)
    (hscoreP : UniformScorePerturbation idealScoreP physicalScoreP scoreErrorP) :
    reentrantRead θ m famPhys dPhys cPhys pPhys dPPhys select physicalScore physicalScoreP answerOf storeAlone
        storeAloneP novel =
      reentrantRead θ m famRef dRef cRef pRef dPRef select idealScore idealScoreP answerOf storeAlone storeAloneP
        novel := by
  unfold reentrantRead
  have hidx := indexClaim_stable herrIdx hmarginIdx
  have hfam := familiarDecision_eq_of_margin herr hmarginFam
  have hC := familiarDecision_eq_of_margin herrC hmarginC
  have hP := familiarDecision_eq_of_margin herrP hmarginP
  have h0 : (m < dPhys ∨ θ ≤ famPhys) ↔ (m < dRef ∨ θ ≤ famRef) := by rw [hidx, hfam]
  have h1 : (θ ≤ cPhys ∧ θ ≤ pPhys) ↔ (θ ≤ cRef ∧ θ ≤ pRef) := by rw [hC, hP]
  by_cases hd : m < dRef ∨ θ ≤ famRef
  · rw [if_pos (h0.mpr hd), if_pos hd]
    exact indexRead_eq_reference select hselect answerOf storeAlone novel herr hmarginFam herrIdx hmarginIdx
      idealScore physicalScore winner scoreError hmargin hscore
  · rw [if_neg (fun hh => hd (h0.mp hh)), if_neg hd]
    by_cases hh : θ ≤ cRef ∧ θ ≤ pRef
    · rw [if_pos (h1.mpr hh), if_pos hh]
      exact indexRead_eq_reference select hselect answerOf storeAloneP novel herrP hmarginP herrIdxP hmarginIdxP
        idealScoreP physicalScoreP winnerP scoreErrorP hmarginSP hscoreP
    · rw [if_neg (fun h2 => hh (h1.mp h2)), if_neg hh]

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

def node_reentrantRead_eq_indexRead_of_noHop : NodeMeta :=
  { decl := ``reentrantRead_eq_indexRead_of_noHop, rung := 0, kind := .proven, root := .mathematics,
    title := "Without a hop (no carved register reaches threshold, or the first beat's output pattern is unfamiliar) the read with the re-entrant beat is the three-branch read: the beat changes only chained answers",
    paper := "StoreIndexRead.lean; v15/DESIGN.md section 8.6" }

def node_reentrantRead_of_hop : NodeMeta :=
  { decl := ``reentrantRead_of_hop, rung := 0, kind := .proven, root := .mathematics,
    title := "A novel presentation whose first beat runs and whose output pattern is familiar is answered by the three-branch read of that pattern re-entered on the sensory layer",
    paper := "StoreIndexRead.lean; v15/DESIGN.md section 8.6" }

def node_reentrantRead_eq_reference : NodeMeta :=
  { decl := ``reentrantRead_eq_reference, rung := 0, kind := .proven, root := .controller,
    imports := ["receipt: d172 - on the chain suite's CHAIN states the re-entrant read scores chained x -> a 0.958/0.969/0.969/0.958 vs U3's controller hop 0.958/1.000/0.979/0.969 and 0.28/0.19/0.25/0.24 without the beat"],
    title := "The read with the re-entrant beat (the physical form of the controller's chaining hop) returns the reference read's answer under the margins of its index, familiarity, first-beat and output-pattern decisions and both competitions' winner margins",
    paper := "StoreIndexRead.lean; FamiliarityGate.lean; v15/DESIGN.md section 8.6" }

end Foundation.Rung0.StoreIndexRead
