import experiments.lm_core.substrate_hybrid.rr03_b3_read_margin_v1.ReadMargin

/- B7 finite admission mathematics. Error bounds are explicit premises, not
   measured runtime confidence or whole-Python refinement. -/
namespace Foundation.Rung0.RR03ProtectedAdmission

open RR03ReadMargin
noncomputable section

def protectedTrue (p : ℕ) (damage error : ℝ) : Prop :=
  (1 / 2 : ℝ) + damage + 2 * error < fraction p

def protectedFalse (p : ℕ) (damage error : ℝ) : Prop :=
  fraction p + damage + 2 * error < (62 / 128 : ℝ)

def commitIf {α : Type*} (before candidate : α) (admitted : Bool) : α :=
  if admitted then candidate else before

def retainedHistory {α : Type*} (horizon : ℕ) (admitted : List α) : List α :=
  admitted.drop (admitted.length - horizon)

theorem measured_before_displacement (before after : ℝ) (p : ℕ)
    (damage error : ℝ) (hb : |fraction p - before| ≤ error)
    (hd : |after - before| ≤ damage) : |after - fraction p| ≤ damage + error := by
  have h := abs_sub_le after before (fraction p)
  have hb' : |before - fraction p| ≤ error := by simpa [abs_sub_comm] using hb
  linarith

theorem admitted_true_preserves (before after damage error : ℝ) (p q : ℕ)
    (hb : |fraction p - before| ≤ error)
    (hd : |after - before| ≤ damage)
    (hq : |fraction q - after| ≤ error)
    (ha : protectedTrue p damage error) : classify q = some true := by
  apply true_margin_preserved (fraction p) after (damage + error) error q
  · exact measured_before_displacement before after p damage error hb hd
  · exact hq
  · unfold protectedTrue at ha
    linarith

theorem admitted_false_preserves (before after damage error : ℝ) (p q : ℕ)
    (hb : |fraction p - before| ≤ error)
    (hd : |after - before| ≤ damage)
    (hq : |fraction q - after| ≤ error)
    (ha : protectedFalse p damage error) : classify q = some false := by
  apply false_margin_preserved (fraction p) after (damage + error) error q
  · exact measured_before_displacement before after p damage error hb hd
  · exact hq
  · unfold protectedFalse at ha
    linarith

theorem rejected_exact {α : Type*} (before candidate : α) :
    commitIf before candidate false = before := rfl

theorem admitted_exact {α : Type*} (before candidate : α) :
    commitIf before candidate true = candidate := rfl

theorem positive_slack_admits_true (p : ℕ) (damage error slack : ℝ)
    (hmargin : (1 / 2 : ℝ) + 2 * error + slack ≤ fraction p)
    (hsmall : damage < slack) : protectedTrue p damage error := by
  unfold protectedTrue
  linarith

theorem positive_slack_admits_false (p : ℕ) (damage error slack : ℝ)
    (hmargin : fraction p + 2 * error + slack ≤ (62 / 128 : ℝ))
    (hsmall : damage < slack) : protectedFalse p damage error := by
  unfold protectedFalse
  linarith

theorem finite_damage_composes (a b c d e : ℝ)
    (hab : |b - a| ≤ d) (hbc : |c - b| ≤ e) : |c - a| ≤ d + e := by
  have h := abs_sub_le c b a
  linarith

theorem all_protected_preserved {ι : Type*}
    (before after damage : ι → ℝ) (p q : ι → ℕ) (error : ℝ)
    (hb : ∀ i, |fraction (p i) - before i| ≤ error)
    (hd : ∀ i, |after i - before i| ≤ damage i)
    (hq : ∀ i, |fraction (q i) - after i| ≤ error)
    (ha : ∀ i, protectedTrue (p i) (damage i) error ∨
      protectedFalse (p i) (damage i) error) :
    ∀ i, (protectedTrue (p i) (damage i) error → classify (q i) = some true) ∧
      (protectedFalse (p i) (damage i) error → classify (q i) = some false) := by
  intro i
  exact ⟨fun h => admitted_true_preserves _ _ _ _ _ _ (hb i) (hd i) (hq i) h,
         fun h => admitted_false_preserves _ _ _ _ _ _ (hb i) (hd i) (hq i) h⟩

theorem incompatible_guard_labels (p : ℕ) (damage error : ℝ)
    (hd : 0 ≤ damage) (he : 0 ≤ error) :
    ¬ (protectedTrue p damage error ∧ protectedFalse p damage error) := by
  rintro ⟨ht, hf⟩
  unfold protectedTrue at ht
  unfold protectedFalse at hf
  linarith

theorem guarded_example_nonempty :
    protectedTrue 4608 (1 / 64) (1 / 64) ∧
      protectedFalse 3456 (1 / 64) (1 / 64) := by
  norm_num [protectedTrue, protectedFalse, fraction]

theorem retained_history_length {α : Type*} (horizon : ℕ) (xs : List α) :
    (retainedHistory horizon xs).length ≤ horizon := by
  simp only [retainedHistory, List.length_drop]
  omega

theorem admitted_history_no_eviction {α : Type*} (horizon : ℕ) (xs : List α)
    (hfits : xs.length ≤ horizon) : retainedHistory horizon xs = xs := by
  simp [retainedHistory, Nat.sub_eq_zero_of_le hfits]

theorem zero_horizon_empty {α : Type*} (xs : List α) :
    retainedHistory 0 xs = [] := by simp [retainedHistory]

theorem rejected_history_no_append {α : Type*} (horizon : ℕ) (xs : List α) (x : α) :
    retainedHistory horizon (commitIf xs (xs ++ [x]) false) = retainedHistory horizon xs := rfl

theorem accepted_history_with_room {α : Type*} (horizon : ℕ) (xs : List α) (x : α)
    (hroom : xs.length < horizon) :
    retainedHistory horizon (commitIf xs (xs ++ [x]) true) = xs ++ [x] := by
  change retainedHistory horizon (xs ++ [x]) = xs ++ [x]
  apply admitted_history_no_eviction
  simp only [List.length_append, List.length_singleton]
  omega

#print axioms measured_before_displacement
#print axioms admitted_true_preserves
#print axioms admitted_false_preserves
#print axioms rejected_exact
#print axioms admitted_exact
#print axioms positive_slack_admits_true
#print axioms positive_slack_admits_false
#print axioms finite_damage_composes
#print axioms all_protected_preserved
#print axioms incompatible_guard_labels
#print axioms guarded_example_nonempty
#print axioms retained_history_length
#print axioms admitted_history_no_eviction
#print axioms zero_horizon_empty
#print axioms rejected_history_no_append
#print axioms accepted_history_with_room

end
end Foundation.Rung0.RR03ProtectedAdmission
