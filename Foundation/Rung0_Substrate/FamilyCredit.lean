/-
Rung 0 (a substrate design, stated over its own representation) — A REWARD TELLS EVERY HOME OF THE CUE WHETHER ITS OWN
ANSWER WAS RIGHT; FAMILY CREDIT TURNS ONE REWARD INTO A LABEL FOR EVERY ROW.

DESIGN 11.180-11.182. A target's homes (its FAMILY; in the ideal one home per class of context) each hold an answer, and
as built a home's row is written only on the trials it answers itself (at 32 back one in six to nine of its target's,
11.180): the rows do not yet separate the classes. Family credit (organism.py `family_credit` "answer", 11.181):
on each outcome every sure home of the family learns its row by whether its OWN answer would have been right: on a
reward +1 if its answer is the produced action and -1 if not (one action is right); on a failure -1 if its answer is
the produced action, unwritten if not. Family credit alone lifted 32 back from scratch from 0.501 to 0.744 (mean of
seeds 105-107, a quarter of the training; 11.182). THE MODEL: actions `α`, contexts `κ`, the family's homes `H`; one
right action per context, `right : κ → α`; each home's answer `ans : H → α`; a trial in context `c` where the mouth
produces `a` is rewarded iff `a = right c`. A label is EXACT when it is the home's oracle label, `ans h = right c`
(11.181's offline oracle teacher, which family credit matched).

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `label_exact` (NEVER A WRONG LABEL): every label family credit writes is the home's oracle label.
* `reward_label_exact` (A REWARD LABELS EVERY HOME): on a reward `ans h = right c ↔ ans h = a` for every home, so every
  home's label is written and exact.
* `failure_label_same`: on a failure each home holding the produced answer is wrong there; its -1 is exact.
* `failure_label_undetermined` (A FAILURE DOES NOT TELL THE OTHERS): with at least three actions, for a home whose answer
  is not the produced one there is a second world, equal to the first off the trial's context, in which the trial also
  fails and every home's family label is the same, but that home's oracle label is the opposite.
* `failure_determines_of_card_two`: with two actions the failure would determine it: the third action is needed.
* `exact_rule_le_family` (NOTHING MORE CAN BE WRITTEN): with at least three actions, a rule labelling each home from the
  trial alone (context, produced action, reward) that is exact in every world writes only family credit's labels; with
  `label_exact`, family credit (which sees the world only through `a = right c`) is the largest such rule.
* `one_right_per_context`, `reward_labels_family` (ONE +1 PER REWARD): with distinct answers at most one home is right in
  any context, and on a reward the home that answered gets +1 and every other home -1.
* `family_count_eq` (THE SAMPLE COUNT): over a run of the cue's trials a home receives under family credit exactly
  (rewarded trials) + (failed trials whose produced action is its answer) labels, all exact.
* `won_le_family`: at least the winner-only rule's count (one label per trial it answered).
* `plus_count_eq_own`: with distinct answers its +1 labels are exactly its own rewarded trials: family credit adds -1s,
  where its answer is wrong (11.181: mostly such "not here" writes; as built, duplicates of an answer share its +1s).
* `sum_countOwn`, `family_ge_sum_own`, `family_ge_card_mul`: the homes' own rewarded trials add up to the rewarded
  trials, so every home gets at least the whole family's winner-only rewarded labels (`m` times their mean over the `m`
  homes); with equal shares, at least `m` times its own.
* `reach_mul_le`: RowAveraging's averaging reach after `n` readings of ONE direction, `(n / (ρ σ²))^{1/(2a)}`, is at
  least `m^{1/(2a)}` times as far with `m` times the readings.
* `as_built_family`: four actions, read exponent 1, the ideal family of four homes, equal shares: every home gets at
  least four times its own rewarded labels, and the reach function is at least twice as far at the family count (a
  gain only if each label were a reading of one direction: SCOPE).

SCOPE (what is NOT shown): one right action per context (a deterministic world); sure homes (answers held over the run;
crisp, where the organism reads the produced action's share of the answer couplings' power, at least 1/2); the mouth
produces the answering home's answer, whose label is counted like the others' (as built its failure writes are gated;
the bounds by rewarded trials do not use them); one trial at a time (several failures in one context could tell more).
The row's learning rule (the delta rule at step 1/2) is not modeled, only which exact labels reach it. THE REACH IS
CONDITIONAL: RowAveraging counts readings of ONE direction, but family credit adds -1s on the other classes' readings: a
plain signed average over `m` orthonormal class codes (`n` readings each, isotropic noise) has signal power `s²/m` and
noise `σ²/(m n)`, the winner-only SNR `n s²/σ²`. The measured gain (11.182) is plausibly contrast against the readings'
shared part (11.180-11.181), not modeled; the as-built rows' fixed step caps the SNR anyway (RowAveraging.snr_fixed).
No claim about which home wins the race or how the family is formed.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.FamilyCredit

open Foundation.Meta

variable {α κ H : Type*} [DecidableEq α]

/-- Family credit's label for home `h` on a trial in context `c` where the mouth produced `a`: `some true` (+1),
`some false` (-1) or `none` (unwritten). On a reward +1 iff its answer is `a`, else -1; on a failure -1 iff it is `a`. -/
def familyLabel (right : κ → α) (ans : H → α) (c : κ) (a : α) (h : H) : Option Bool :=
  if a = right c then some (decide (ans h = a)) else if ans h = a then some false else none

/-- **FAMILY CREDIT NEVER WRITES A WRONG LABEL.** Every label it writes is the home's oracle label: whether its own
answer is right in the trial's context. -/
theorem label_exact (right : κ → α) (ans : H → α) (c : κ) (a : α) (h : H) {b : Bool}
    (hb : familyLabel right ans c a h = some b) : b = decide (ans h = right c) := by
  unfold familyLabel at hb
  split_ifs at hb with hr hs
  · cases hb
    rw [hr]
  · cases hb
    rw [hs]
    exact (decide_eq_false hr).symm

/-- **A REWARD LABELS EVERY HOME.** On a reward the produced action is the right one, so each home's answer is right
iff it is the produced action, and every home's label is written and exact. -/
theorem reward_label_exact (right : κ → α) (ans : H → α) {c : κ} {a : α} (hr : a = right c) (h : H) :
    (ans h = right c ↔ ans h = a) ∧ familyLabel right ans c a h = some (decide (ans h = right c)) := by
  subst hr
  exact ⟨Iff.rfl, by simp [familyLabel]⟩

/-- On a failure every home holding the produced answer is wrong in that context: its -1 is exact. -/
theorem failure_label_same (right : κ → α) (ans : H → α) {c : κ} {a : α} (hf : a ≠ right c) {h : H}
    (hs : ans h = a) : ans h ≠ right c ∧ familyLabel right ans c a h = some (decide (ans h = right c)) := by
  refine ⟨hs ▸ hf, ?_⟩
  rw [familyLabel, if_neg hf, if_pos hs, hs, decide_eq_false hf]

/-- **A FAILURE DOES NOT TELL THE OTHER HOMES.** With at least three actions, on a failed trial (context `c`, produced
`a`), for a home whose answer is not `a` there is a second world, equal to the first off `c`, in which the trial also
fails and every home's family label is the same, but in which that home's oracle label is the opposite. -/
theorem failure_label_undetermined [Fintype α] (h3 : 3 ≤ Fintype.card α) {right : κ → α} {c : κ} {a : α}
    (hf : a ≠ right c) (ans : H → α) {h : H} (hha : ans h ≠ a) :
    ∃ right' : κ → α, (∀ c' ≠ c, right' c' = right c') ∧ a ≠ right' c ∧
      (∀ h', familyLabel right' ans c a h' = familyLabel right ans c a h') ∧
      (ans h = right' c ↔ ¬ ans h = right c) := by
  classical
  obtain ⟨b, hba, hb⟩ : ∃ b : α, b ≠ a ∧ (ans h = b ↔ ¬ ans h = right c) := by
    by_cases hright : ans h = right c
    · have hlt : ({a, ans h} : Finset α).card < (Finset.univ : Finset α).card := by
        rw [Finset.card_univ]
        exact lt_of_le_of_lt Finset.card_le_two (by omega)
      obtain ⟨b, -, hb⟩ := Finset.exists_mem_notMem_of_card_lt_card hlt
      simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hb
      exact ⟨b, hb.1, fun e => absurd e.symm hb.2, fun e => absurd hright e⟩
    · exact ⟨ans h, hha, fun _ => hright, fun _ => rfl⟩
  have hf' : ¬ a = Function.update right c b c := by
    rw [Function.update_self]
    exact Ne.symm hba
  refine ⟨Function.update right c b, fun c' hc' => Function.update_of_ne hc' _ _, hf', fun h' => ?_, ?_⟩
  · simp only [familyLabel, if_neg hf, if_neg hf']
  · rw [Function.update_self]
    exact hb

/-- With exactly two actions a failure WOULD determine a home with the other answer (it is right): the three actions
of `failure_label_undetermined` are needed. -/
theorem failure_determines_of_card_two [Fintype α] (h2 : Fintype.card α = 2) {right : κ → α} {c : κ} {a : α}
    (hf : a ≠ right c) (ans : H → α) {h : H} (hha : ans h ≠ a) : ans h = right c := by
  by_contra hne
  have : 2 < Fintype.card α := Fintype.two_lt_card_iff.mpr ⟨a, ans h, right c, Ne.symm hha, hf, hne⟩
  omega

/-- **NOTHING MORE CAN BE WRITTEN.** A rule `L` that labels a home from the trial alone (its context, the produced action
and whether it was rewarded) and never writes a wrong label in any world writes, with at least three actions, only
labels family credit writes, with the same value (on a failure, by `failure_label_undetermined`). -/
theorem exact_rule_le_family [Fintype α] (h3 : 3 ≤ Fintype.card α) (ans : H → α) (L : κ → α → Bool → H → Option Bool)
    (hL : ∀ (right : κ → α) (c : κ) (a : α) (h : H) (b : Bool),
      L c a (decide (a = right c)) h = some b → b = decide (ans h = right c))
    (right : κ → α) (c : κ) (a : α) (h : H) {b : Bool} (hw : L c a (decide (a = right c)) h = some b) :
    familyLabel right ans c a h = some b := by
  have hb := hL right c a h b hw
  by_cases hr : a = right c
  · rw [familyLabel, if_pos hr, hb, hr]
  · by_cases hs : ans h = a
    · rw [familyLabel, if_neg hr, if_pos hs, hb, hs, decide_eq_false hr]
    · obtain ⟨right', -, hf', -, hflip⟩ := failure_label_undetermined h3 hr ans hs
      rw [decide_eq_false hr] at hw
      have e := decide_eq_decide.mp (hb.symm.trans (hL right' c a h b (by rwa [decide_eq_false hf'])))
      exact (iff_not_self (e.trans hflip)).elim

/-- **ONE HOME IS RIGHT PER CONTEXT.** In a family whose answers are pairwise distinct, at most one home is right in any
context. -/
theorem one_right_per_context [Fintype H] (right : κ → α) {ans : H → α} (hinj : Function.Injective ans) (c : κ) :
    (Finset.univ.filter fun h => ans h = right c).card ≤ 1 := by
  rw [Finset.card_le_one]
  intro h₁ hh₁ h₂ hh₂
  simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hh₁ hh₂
  exact hinj (hh₁.trans hh₂.symm)

/-- **ON A REWARD, ONE +1 AND A -1 FOR EVERY OTHER HOME.** In a family with distinct answers, when home `w` answers
right in `c`, family credit gives `w` +1 and every other home -1. -/
theorem reward_labels_family [DecidableEq H] (right : κ → α) {ans : H → α} (hinj : Function.Injective ans) {c : κ}
    {w : H} (hw : ans w = right c) (h : H) : familyLabel right ans c (ans w) h = some (decide (h = w)) := by
  rw [familyLabel, if_pos hw]
  simp only [hinj.eq_iff]

section Run

/-! ## A run of the cue's trials

Each trial is its context and the home that answered it (won the race); the mouth produces that home's answer, and the
trial is rewarded iff that answer is right there. -/

variable [DecidableEq H] (right : κ → α) (ans : H → α)

/-- The labels home `h` receives under family credit over the run (each exact, `label_exact`). -/
def countFamily (run : List (κ × H)) (h : H) : ℕ :=
  run.countP fun t => (familyLabel right ans t.1 (ans t.2) h).isSome

/-- Its +1 labels. -/
def countPlus (run : List (κ × H)) (h : H) : ℕ :=
  run.countP fun t => decide (familyLabel right ans t.1 (ans t.2) h = some true)

/-- The rewarded trials. -/
def countRewarded (run : List (κ × H)) : ℕ := run.countP fun t => decide (ans t.2 = right t.1)

/-- The failed trials whose produced action is `h`'s answer. -/
def countFailSame (run : List (κ × H)) (h : H) : ℕ :=
  run.countP fun t => decide (¬ ans t.2 = right t.1 ∧ ans t.2 = ans h)

/-- The trials `h` answered: the winner-only rule's labels for it (at most: as built its failure writes are gated). -/
def countWon (run : List (κ × H)) (h : H) : ℕ := run.countP fun t => decide (t.2 = h)

/-- The rewarded trials `h` answered: the winner-only rule's rewarded labels for it. -/
def countOwn (run : List (κ × H)) (h : H) : ℕ := run.countP fun t => decide (ans t.2 = right t.1 ∧ t.2 = h)

omit [DecidableEq H] in
/-- **THE SAMPLE COUNT.** Under family credit a home receives one exact label per rewarded trial and one per failed
trial whose produced action is its answer. -/
theorem family_count_eq (run : List (κ × H)) (h : H) :
    countFamily right ans run h = countRewarded right ans run + countFailSame right ans run h := by
  induction run with
  | nil => rfl
  | cons t run ih =>
    simp only [countFamily, countRewarded, countFailSame] at ih ⊢
    rw [List.countP_cons, List.countP_cons, List.countP_cons, ih]
    by_cases hr : ans t.2 = right t.1
    · simp [familyLabel, hr]
      omega
    · by_cases hs : ans h = ans t.2
      · simp [familyLabel, hr, hs]
        omega
      · have hs' : ¬ ans t.2 = ans h := fun e => hs e.symm
        simp [familyLabel, hr, hs, hs']

/-- Family credit labels `h` on every trial `h` answered, so `h` gets at least the winner-only rule's count. -/
theorem won_le_family (run : List (κ × H)) (h : H) : countWon run h ≤ countFamily right ans run h := by
  apply List.countP_mono_left
  intro t _ ht
  have ht' : t.2 = h := of_decide_eq_true ht
  simp only [familyLabel, ht']
  split_ifs <;> simp_all

/-- **WITH DISTINCT ANSWERS THE +1 LABELS ARE THE HOME'S OWN.** A home's +1 labels under family credit are exactly the
rewarded trials it answered: what family credit adds are -1 labels, where its answer is wrong. -/
theorem plus_count_eq_own (hinj : Function.Injective ans) (run : List (κ × H)) (h : H) :
    countPlus right ans run h = countOwn right ans run h := by
  apply List.countP_congr
  intro t _
  simp only [decide_eq_true_eq, familyLabel]
  by_cases hr : ans t.2 = right t.1
  · rw [if_pos hr, Option.some.injEq, decide_eq_true_eq, hinj.eq_iff]
    exact ⟨fun e => ⟨hr, e.symm⟩, fun e => e.2.symm⟩
  · rw [if_neg hr]
    split_ifs <;> simp [hr]

/-- The homes' own rewarded trials add up to the run's rewarded trials (each has one answering home). -/
theorem sum_countOwn [Fintype H] (run : List (κ × H)) :
    ∑ h, countOwn right ans run h = countRewarded right ans run := by
  induction run with
  | nil => simp [countOwn, countRewarded]
  | cons t run ih =>
    simp only [countOwn, countRewarded] at ih ⊢
    simp only [List.countP_cons, Finset.sum_add_distrib, ih]
    by_cases hr : ans t.2 = right t.1 <;> simp [hr]

/-- **EVERY HOME RECEIVES THE WHOLE FAMILY'S REWARDED LABELS.** Under family credit each home receives at least as many
exact labels as the winner-only rule gives the whole family on the rewarded trials: `m` times their mean. -/
theorem family_ge_sum_own [Fintype H] (run : List (κ × H)) (h : H) :
    ∑ h', countOwn right ans run h' ≤ countFamily right ans run h := by
  rw [sum_countOwn, family_count_eq]
  exact Nat.le_add_right _ _

/-- With equal shares (each of the `m` homes answered as many rewarded trials), family credit gives every home at least
`m` times its own rewarded labels. -/
theorem family_ge_card_mul [Fintype H] (run : List (κ × H))
    (hshare : ∀ h h', countOwn right ans run h = countOwn right ans run h') (h : H) :
    Fintype.card H * countOwn right ans run h ≤ countFamily right ans run h := by
  have hsum : ∑ h', countOwn right ans run h' = Fintype.card H * countOwn right ans run h := by
    rw [Finset.sum_congr rfl fun h' _ => hshare h' h, Finset.sum_const, Finset.card_univ, smul_eq_mul]
  exact hsum ▸ family_ge_sum_own right ans run h

end Run

/-! ## The reach law -/

/-- An averaging row's reach in depth after `n` readings of ONE direction, `(n / (ρ σ²))^{1/(2a)}` (RowAveraging.lean's
`reach_avg_iff`; `ρσ2` is the SNR bar times the noise power, `a` the read exponent). -/
noncomputable def reach (ρσ2 a n : ℝ) : ℝ := (n / ρσ2) ^ (1 / (2 * a))

/-- **THE REACH MULTIPLIES.** A row given at least `m` times the readings of its direction reaches at least
`m^{1/(2a)}` times as far. (Family credit's added labels are not shown to be such readings: SCOPE.) -/
theorem reach_mul_le {ρσ2 a m n₀ n : ℝ} (hρ : 0 < ρσ2) (ha : 0 < a) (hm : 0 ≤ m) (hn₀ : 0 ≤ n₀)
    (h : m * n₀ ≤ n) : m ^ (1 / (2 * a)) * reach ρσ2 a n₀ ≤ reach ρσ2 a n := by
  unfold reach
  have hq : 0 ≤ n₀ / ρσ2 := div_nonneg hn₀ hρ.le
  rw [← Real.mul_rpow hm hq]
  apply Real.rpow_le_rpow (mul_nonneg hm hq) _ (by positivity)
  rw [← mul_div_assoc]
  exact div_le_div_of_nonneg_right h hρ.le

/-- **AS BUILT.** Four actions, read exponent `1`, the ideal family of four homes (one per class), equal shares: family
credit gives every home at least four times its own rewarded labels, and the reach function is at least twice as far at
the family count: a reach gain only if each label were a reading of one direction, not shown for the added -1s. -/
theorem as_built_family (right : κ → Fin 4) (ans : Fin 4 → Fin 4) (run : List (κ × Fin 4))
    (hshare : ∀ h h', countOwn right ans run h = countOwn right ans run h') (h : Fin 4) {ρσ2 : ℝ} (hρ : 0 < ρσ2) :
    4 * countOwn right ans run h ≤ countFamily right ans run h ∧
      2 * reach ρσ2 1 (countOwn right ans run h) ≤ reach ρσ2 1 (countFamily right ans run h) := by
  have hc := family_ge_card_mul right ans run hshare h
  rw [Fintype.card_fin] at hc
  refine ⟨hc, ?_⟩
  have h2 : (4 : ℝ) ^ (1 / (2 * (1 : ℝ))) = 2 := by
    rw [show (4 : ℝ) = 2 ^ (2 : ℝ) by rw [Real.rpow_two]; norm_num, ← Real.rpow_mul (by norm_num)]
    norm_num
  have hc' : (4 : ℝ) * (countOwn right ans run h : ℝ) ≤ (countFamily right ans run h : ℝ) := by exact_mod_cast hc
  have := reach_mul_le hρ one_pos (by norm_num : (0 : ℝ) ≤ 4) (Nat.cast_nonneg _) hc'
  rwa [h2] at this

/-! ## Bounded theorem-graph surface -/

def node_reward_label_exact : NodeMeta :=
  { decl := ``reward_label_exact, rung := 0, kind := .proven, root := .mathematics,
    title := "On a reward every home of the cue's family receives an exact label of whether its own answer was right (its answer is right iff it is the produced action): one reward labels every row",
    paper := "FamilyCredit.lean; DESIGN 11.181-11.182" }

def node_exact_rule_le_family : NodeMeta :=
  { decl := ``exact_rule_le_family, rung := 0, kind := .proven, root := .mathematics,
    title := "With three or more actions, a rule that labels each home from one trial (context, produced action, reward) and never writes a wrong label writes only labels family credit writes, with the same value",
    paper := "FamilyCredit.lean; DESIGN 11.181-11.182" }

def node_family_ge_sum_own : NodeMeta :=
  { decl := ``family_ge_sum_own, rung := 0, kind := .proven, root := .mathematics,
    title := "Under family credit every home receives at least the whole family's winner-only rewarded labels, all exact: m times their mean over the m homes (with distinct answers the added ones are -1s)",
    paper := "FamilyCredit.lean; DESIGN 11.181-11.182" }

def node_as_built_family : NodeMeta :=
  { decl := ``as_built_family, rung := 0, kind := .proven, root := .mathematics,
    title := "With the organism's four actions, the ideal family of four homes and equal shares, family credit gives each home at least four times its own rewarded labels, all exact (not shown to extend a row's reach)",
    paper := "FamilyCredit.lean; RowAveraging.lean; DESIGN 11.181-11.182" }

end Foundation.Rung0.FamilyCredit
