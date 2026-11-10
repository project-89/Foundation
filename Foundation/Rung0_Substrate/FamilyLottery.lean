/-
Rung 0 (a substrate design, stated over its own representation) — THE FAMILY-GROWTH LAW: A FAMILY KEEPS MAKING HOMES
UNTIL EVERY CLASS HAS ONE, AND WHERE EACH NEWBORN SETTLES IS A LOTTERY. THE FAMILY'S SIZE IS THEN A COUPON COLLECTOR'S
TIME, EACH CLASS'S COPIES ARE ITS CHANCE TIMES THAT TIME, THE FAMILY WAITS AT LEAST 1/π FOR ITS RAREST CLASS, AND A
CLASS THAT IS HARD TO SERVE CASTS ITS STRAYS ON THE OTHERS.

DESIGN 11.216 (2026-11-09). WHY. Copies of one answer in one (class, target) unit cost the read
certificate when they light together (CoLitCopies). DESIGN 11.215 found units of 6, 7 and 8 homes (L24_105_t1,
L32_105_t1, L32_106_t1), every co-lit recall in them. FamilySpread bounds a family when marks are permanent and a newborn
learns its birth context's answer. The organism's newborn has no answer at birth: it learns one by reward, wherever it is
first rewarded. DESIGN 11.216's birth traces (read-only replays of L24_105_t1 and L16_106_t0 to P84, identical to the
runs) found, over 74 births in four families:
* 64% came while the birth class's homes with the right answer were all marked there (marks spread from other classes,
  or kept after the home's answer changed); 30% while no home held that answer; 7% after a right home's read failed;
* 31% of the newborns never settled (they stopped winning);
* those that settled did so in their birth class 33% of the time (0.14 to 0.69 by family; a fair lottery gives 0.25);
* 69% of the settled homes are strays: 24 born for another class, 11 born at home while its homes were marked.
So marks decide when a family makes a home, and where the newborn settles is close to a lottery. This file is that
lottery's law.

THE MODEL. `α` is the target's classes (finite; 4 in the organism's worlds, one answer each). A family serves the
classes `S` that have a settled home. While some class is unserved, the race keeps failing there and the sibling search
makes newborns. A newborn settles on class `k` with chance `π k` (the lottery), independent of the past. A newborn that
settles on a class already served is a STRAY: a second copy of that class's answer (FamilySpread's extra home). From the
first-step analysis of that chain:
* `BirthEq π E`: `E univ = 0` and, off `univ`, `E S = 1 + ∑ k, π k E (insert k S)`, the expected births still owed from
  the served set `S`;
* `LandEq π j C`: `C univ = 0` and, off `univ`, `C S = π j + ∑ k, π k C (insert k S)`, the expected newborns still to
  settle on class `j`.
The chain itself (a measure on landing sequences) is not built here; these are its first-step equations, and Part C
shows they have exactly one solution, `births π`.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
Part A — the accounting (exact, for any landing sequence).
* `family_eq`: from no homes, the number of newborns is the number of classes served plus the strays.
* `strays_eq_zero_iff`, `fold_of_fresh` (THE FOLD AS THE LOTTERY'S LIMIT): no strays iff every newborn settles on a
  class not yet served; then the family is at most one home per class (SiblingSearch's `fold_bound`).
Part B — the attempts of one class (geometric).
* `geometric_mean`: if each attempt succeeds with chance `q`, the mean number of attempts is `1/q`.
* `geometric_strays`: the mean number of failed attempts is `(1 - q)/q`.
* `shadow_copies` (THE SHADOW OF A HARD CLASS): if each failed attempt lands on class `j` with chance `r` overall
  (`r/(1 - q)` given that it fails), class `j` collects `r/q` copies on average from that class's attempts.
Part C — the lottery.
* `births_solves`, `births_unique`, `births_nonneg`: the first-step equation has one solution, `births π`, and it is
  nonnegative.
* `land_eq_mul` (WALD, CLASS BY CLASS): every solution of `LandEq π j` is `π j` times the births: a class's expected
  copies are its chance times the family's expected size.
* `wait_for_class` (THE FAMILY WAITS FOR ITS RAREST CLASS): for every unserved class `j`, `π j E S ≥ 1`, so the family
  expects at least `1/π j` births; `popular_copies`: then any class `i` expects at least `π i/π j` copies.
* `uniform_births` (THE COUPON COLLECTOR): with every chance `1/n`, the births owed from `S` are `n H_m`, `m` the classes
  not yet served.
Part C′ — chances that depend on the served set (`BirthEqS`, `LandEqS`: the organism's newborns settle where the
family is failing, so the chances move as classes are served).
* `wait_for_class_sup` (THE WAIT, WHATEVER THE CHANCES DO): if no birth settles on class `j` with chance above `p`, the
  family expects at least `1/p` births while `j` is unserved.
* `copies_ge_sup` (WALD AS AN INEQUALITY): if class `i`'s chance is always at least `c`, its copies are at least `c`
  times the births.
* `popular_copies_sup`: so class `i` expects at least `c/p` copies while `j` waits.
Part D — the organism.
* `organism_uniform`: four classes, a fair lottery: `25/3` homes per family and `25/12` copies per class expected.
* Against the ladder (DESIGN 11.216, development): a fair lottery's tail of big units (a unit of 6 or more homes in 13%
  of families) matches the 22 measured families' 14%. The measured families are larger and more even (11.55 homes, sd
  1.92, against the fair lottery's 8.33, sd 3.78): homes are also made in classes already served, while their homes are
  marked at home (the mark strays), which this law does not price.

SCOPE.
* The chances are fixed (one `π` for every birth, whatever the served set and the birth's context). The organism's
  newborns are born where the family fails, and their answers wander while unsure (DESIGN 11.144's d374 traces).
* Births happen only while a class is unserved. Births after every class is served (a home marked at its own class by
  the spread of its "not here" writes, FamilySpread's harmful marks, or a read that fails at a context its row has not
  yet proven) are outside this law; FamilySpread's `extra_le_harmful` accounts for those.
* No deaths: a home is never freed or merged (merge off, the substrate never fills: 11.215 PG-CAP).
* Newborns that never settle (they stop winning) are not homes here.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.FamilyLottery

open Foundation.Meta
open Finset

/-! ## Part A — the accounting -/

section Accounting

variable {α : Type*} [DecidableEq α]

/-- The classes served once newborns settling on the classes `ls`, in order, have joined a family serving `S`. -/
def servedAfter (S : Finset α) (ls : List α) : Finset α := ls.foldl (fun T j => insert j T) S

/-- The newborns of `ls` that settle on a class already served when they settle (the strays: second copies). -/
def strays : Finset α → List α → ℕ
  | _, [] => 0
  | S, j :: ls => (if j ∈ S then 1 else 0) + strays (insert j S) ls

/-- Every newborn of `ls` settles on a class not yet served when it settles. -/
def Fresh : Finset α → List α → Prop
  | _, [] => True
  | S, j :: ls => j ∉ S ∧ Fresh (insert j S) ls

theorem card_add_length (S : Finset α) (ls : List α) :
    S.card + ls.length = (servedAfter S ls).card + strays S ls := by
  induction ls generalizing S with
  | nil => simp [servedAfter, strays]
  | cons j ls ih =>
    have h := ih (insert j S)
    simp only [servedAfter, List.foldl_cons, strays, List.length_cons] at h ⊢
    by_cases hj : j ∈ S
    · rw [Finset.insert_eq_of_mem hj] at h ⊢
      simp only [hj, if_true]
      omega
    · rw [Finset.card_insert_of_notMem hj] at h
      simp only [hj, if_false]
      omega

/-- **THE ACCOUNTING.** From no homes, the number of newborns is the number of classes served plus the strays. -/
theorem family_eq (ls : List α) : ls.length = (servedAfter ∅ ls).card + strays ∅ ls := by
  simpa using card_add_length (∅ : Finset α) ls

theorem strays_eq_zero_iff : ∀ (S : Finset α) (ls : List α), strays S ls = 0 ↔ Fresh S ls
  | _, [] => by simp [strays, Fresh]
  | S, j :: ls => by
    simp only [strays, Fresh]
    by_cases hj : j ∈ S
    · simp [hj]
    · simp [hj, strays_eq_zero_iff (insert j S) ls]

/-- **THE FOLD AS THE LOTTERY'S LIMIT.** If every newborn settles on a class not yet served, there are no strays and at
most one home per class (SiblingSearch's `fold_bound`). -/
theorem fold_of_fresh [Fintype α] (ls : List α) (h : Fresh ∅ ls) : ls.length ≤ Fintype.card α := by
  have hc := card_add_length (∅ : Finset α) ls
  rw [(strays_eq_zero_iff _ _).2 h] at hc
  simp at hc
  rw [hc]
  exact Finset.card_le_univ _

end Accounting

/-! ## Part B — the attempts of one class -/

/-- The mean number of attempts a class takes until one succeeds, each with chance `q`:
`∑_{m ≥ 0} (m + 1) q (1 - q)^m = 1/q`. -/
theorem geometric_mean {q : ℝ} (hq0 : 0 < q) (hq1 : q ≤ 1) :
    ∑' m : ℕ, ((m : ℝ) + 1) * (q * (1 - q) ^ m) = 1 / q := by
  set r := 1 - q with hr
  have hr0 : 0 ≤ r := by linarith
  have hr1 : r < 1 := by linarith
  have hnorm : ‖r‖ < 1 := by rw [Real.norm_eq_abs, abs_of_nonneg hr0]; exact hr1
  have s1 : Summable (fun m : ℕ => (m : ℝ) * r ^ m) := by
    simpa using summable_pow_mul_geometric_of_norm_lt_one 1 hnorm
  have s2 : Summable (fun m : ℕ => r ^ m) := summable_geometric_of_lt_one hr0 hr1
  have e1 : ∑' m : ℕ, (m : ℝ) * r ^ m = r / (1 - r) ^ 2 := tsum_coe_mul_geometric_of_norm_lt_one hnorm
  have e2 : ∑' m : ℕ, r ^ m = (1 - r)⁻¹ := tsum_geometric_of_lt_one hr0 hr1
  have split : (fun m : ℕ => ((m : ℝ) + 1) * (q * r ^ m)) = fun m : ℕ => q * ((m : ℝ) * r ^ m) + q * r ^ m := by
    funext m; ring
  rw [split, Summable.tsum_add (s1.mul_left q) (s2.mul_left q), tsum_mul_left, tsum_mul_left, e1, e2]
  have h1r : 1 - r = q := by rw [hr]; ring
  rw [h1r]
  field_simp
  ring

/-- The mean number of failed attempts: `∑_{m ≥ 0} m q (1 - q)^m = (1 - q)/q`. -/
theorem geometric_strays {q : ℝ} (hq0 : 0 < q) (hq1 : q ≤ 1) :
    ∑' m : ℕ, (m : ℝ) * (q * (1 - q) ^ m) = (1 - q) / q := by
  set r := 1 - q with hr
  have hr0 : 0 ≤ r := by linarith
  have hr1 : r < 1 := by linarith
  have hnorm : ‖r‖ < 1 := by rw [Real.norm_eq_abs, abs_of_nonneg hr0]; exact hr1
  have e1 : ∑' m : ℕ, (m : ℝ) * r ^ m = r / (1 - r) ^ 2 := tsum_coe_mul_geometric_of_norm_lt_one hnorm
  have split : (fun m : ℕ => (m : ℝ) * (q * r ^ m)) = fun m : ℕ => q * ((m : ℝ) * r ^ m) := by funext m; ring
  rw [split, tsum_mul_left, e1]
  have h1r : 1 - r = q := by rw [hr]; ring
  rw [h1r]
  field_simp

/-- **THE SHADOW OF A HARD CLASS.** A class's attempts go on until one succeeds (chance `q` each); a failed attempt
lands on class `j` with chance `r` overall (`r/(1 - q)` given that it fails). Class `j` then collects `r/q` copies on
average from that class's attempts. -/
theorem shadow_copies {q r : ℝ} (hq0 : 0 < q) (hq1 : q < 1) :
    ∑' m : ℕ, (m : ℝ) * (q * (1 - q) ^ m) * (r / (1 - q)) = r / q := by
  rw [tsum_mul_right, geometric_strays hq0 hq1.le]
  have : (1 - q) ≠ 0 := by linarith
  field_simp

/-! ## Part C — the lottery -/

section Lottery

variable {α : Type*} [Fintype α] [DecidableEq α]

/-- The first-step equation of the births: from the served classes `S` (not all), one more birth, settling on class `k`
with chance `π k`, then the births still owed from `insert k S`. -/
def BirthEq (π : α → ℝ) (E : Finset α → ℝ) : Prop :=
  E univ = 0 ∧ ∀ S, S ≠ univ → E S = 1 + ∑ k, π k * E (insert k S)

/-- The first-step equation of the newborns settling on class `j` before every class is served. -/
def LandEq (π : α → ℝ) (j : α) (C : Finset α → ℝ) : Prop :=
  C univ = 0 ∧ ∀ S, S ≠ univ → C S = π j + ∑ k, π k * C (insert k S)

theorem card_sdiff_insert_lt {S : Finset α} {k : α} (hk : k ∉ S) :
    (univ \ insert k S).card < (univ \ S).card := by
  apply Finset.card_lt_card
  refine ⟨Finset.sdiff_subset_sdiff (subset_refl _) (Finset.subset_insert _ _), ?_⟩
  intro hsub
  have : k ∈ univ \ insert k S := hsub (by simp [hk])
  simp at this

theorem exists_not_mem {S : Finset α} (hS : S ≠ univ) : ∃ x, x ∉ S := by
  by_contra hcon
  push Not at hcon
  exact hS (Finset.eq_univ_iff_forall.2 hcon)

theorem out_pos (π : α → ℝ) (hπ : ∀ k, 0 < π k) {S : Finset α} (hS : S ≠ univ) : 0 < ∑ k ∈ univ \ S, π k := by
  obtain ⟨x, hx⟩ := exists_not_mem hS
  exact Finset.sum_pos (fun k _ => hπ k) ⟨x, by simp [hx]⟩

/-- **THE REDUCED STEP.** With chances summing to 1, `F S = a + ∑ π k F (insert k S)` is
`(∑_{k ∉ S} π k) F S = a + ∑_{k ∉ S} π k F (insert k S)`: a newborn settling on a served class leaves `S` as it was. -/
theorem reduce (π : α → ℝ) (hsum : ∑ k, π k = 1) (F : Finset α → ℝ) (a : ℝ) (S : Finset α)
    (h : F S = a + ∑ k, π k * F (insert k S)) :
    (∑ k ∈ univ \ S, π k) * F S = a + ∑ k ∈ univ \ S, π k * F (insert k S) := by
  have hsplit : ∑ k, π k * F (insert k S) =
      ∑ k ∈ S, π k * F (insert k S) + ∑ k ∈ univ \ S, π k * F (insert k S) := by
    rw [← Finset.sum_union Finset.disjoint_sdiff, Finset.union_sdiff_of_subset (Finset.subset_univ S)]
  have hin : ∑ k ∈ S, π k * F (insert k S) = (∑ k ∈ S, π k) * F S := by
    rw [Finset.sum_mul]; exact Finset.sum_congr rfl (fun k hk => by rw [Finset.insert_eq_of_mem hk])
  have htot : ∑ k ∈ S, π k + ∑ k ∈ univ \ S, π k = 1 := by
    rw [← Finset.sum_union Finset.disjoint_sdiff, Finset.union_sdiff_of_subset (Finset.subset_univ S), hsum]
  rw [hsplit, hin] at h
  have h2 : ∑ k ∈ univ \ S, π k = 1 - ∑ k ∈ S, π k := by linarith
  rw [h2]
  linear_combination h

/-- A homogeneous solution vanishes: `D univ = 0` and `D S = ∑ π k D (insert k S)` off `univ` give `D = 0`. -/
theorem homog_zero (π : α → ℝ) (hπ : ∀ k, 0 < π k) (hsum : ∑ k, π k = 1) {D : Finset α → ℝ}
    (h0 : D univ = 0) (hD : ∀ S, S ≠ univ → D S = 0 + ∑ k, π k * D (insert k S)) : ∀ S, D S = 0 := by
  intro S
  induction h : (univ \ S).card using Nat.strong_induction_on generalizing S with
  | _ m ih =>
    by_cases hS : S = univ
    · subst hS; exact h0
    · have r := reduce π hsum D 0 S (hD S hS)
      have hz : ∑ k ∈ univ \ S, π k * D (insert k S) = 0 :=
        Finset.sum_eq_zero (fun k hk => by
          rw [ih _ (h ▸ card_sdiff_insert_lt (Finset.mem_sdiff.1 hk).2) (insert k S) rfl, mul_zero])
      rw [hz, zero_add] at r
      rcases mul_eq_zero.1 r with h1 | h1
      · exact absurd h1 (out_pos π hπ hS).ne'
      · exact h1

/-- The first-step equation has at most one solution: the chances determine the expected births. -/
theorem births_unique (π : α → ℝ) (hπ : ∀ k, 0 < π k) (hsum : ∑ k, π k = 1) {E E' : Finset α → ℝ}
    (hE : BirthEq π E) (hE' : BirthEq π E') : ∀ S, E S = E' S := by
  have := homog_zero π hπ hsum (D := fun S => E S - E' S) (by simp [hE.1, hE'.1]) (fun S hS => by
    rw [hE.2 S hS, hE'.2 S hS, zero_add]
    simp only [mul_sub, Finset.sum_sub_distrib]
    ring)
  intro S; linarith [this S]

/-- **WALD, CLASS BY CLASS.** Every solution of the newborns' equation for class `j` is `π j` times the births: a
class's expected copies are its chance times the family's expected size. -/
theorem land_eq_mul (π : α → ℝ) (hπ : ∀ k, 0 < π k) (hsum : ∑ k, π k = 1) (j : α) {E C : Finset α → ℝ}
    (hE : BirthEq π E) (hC : LandEq π j C) : ∀ S, C S = π j * E S := by
  have := homog_zero π hπ hsum (D := fun S => C S - π j * E S) (by simp [hE.1, hC.1]) (fun S hS => by
    rw [hC.2 S hS, hE.2 S hS, zero_add]
    have e : ∑ k, π k * (C (insert k S) - π j * E (insert k S))
        = ∑ k, π k * C (insert k S) - π j * ∑ k, π k * E (insert k S) := by
      rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl (fun k _ => by ring)
    rw [e]
    ring)
  intro S; linarith [this S]

/-- The expected births are nonnegative. -/
theorem births_nonneg (π : α → ℝ) (hπ : ∀ k, 0 < π k) (hsum : ∑ k, π k = 1) {E : Finset α → ℝ}
    (hE : BirthEq π E) : ∀ S, 0 ≤ E S := by
  intro S
  induction h : (univ \ S).card using Nat.strong_induction_on generalizing S with
  | _ m ih =>
    by_cases hS : S = univ
    · subst hS; rw [hE.1]
    · have r := reduce π hsum E 1 S (hE.2 S hS)
      have hnn : 0 ≤ ∑ k ∈ univ \ S, π k * E (insert k S) :=
        Finset.sum_nonneg (fun k hk => mul_nonneg (hπ k).le
          (ih _ (h ▸ card_sdiff_insert_lt (Finset.mem_sdiff.1 hk).2) (insert k S) rfl))
      have hp := out_pos π hπ hS
      by_contra hneg
      push Not at hneg
      nlinarith

/-- **THE FAMILY WAITS FOR ITS RAREST CLASS.** For every class `j` not yet served, `π j E S ≥ 1`: the family expects at
least `1/π j` more births. -/
theorem wait_for_class (π : α → ℝ) (hπ : ∀ k, 0 < π k) (hsum : ∑ k, π k = 1) {E : Finset α → ℝ}
    (hE : BirthEq π E) (j : α) : ∀ S, j ∉ S → 1 ≤ π j * E S := by
  intro S
  induction h : (univ \ S).card using Nat.strong_induction_on generalizing S with
  | _ m ih =>
    intro hj
    have hS : S ≠ univ := fun h' => hj (h' ▸ Finset.mem_univ j)
    have hF : π j * E S = π j + ∑ k, π k * (π j * E (insert k S)) := by
      rw [hE.2 S hS, mul_add, mul_one, Finset.mul_sum]
      congr 1
      exact Finset.sum_congr rfl (fun k _ => by ring)
    have r := reduce π hsum (fun T => π j * E T) (π j) S hF
    have hjS : j ∈ univ \ S := by simp [hj]
    have hrest : ∀ k ∈ univ \ S, π k ≤ π k * (π j * E (insert k S)) + (if k = j then π j else 0) := by
      intro k hk
      by_cases hkj : k = j
      · subst hkj
        have := births_nonneg π hπ hsum hE (insert k S)
        simp only [if_true]
        have := mul_nonneg (hπ k).le (mul_nonneg (hπ k).le this)
        linarith
      · have hj' : j ∉ insert k S := by simp [hj, Ne.symm hkj]
        have := ih _ (h ▸ card_sdiff_insert_lt (Finset.mem_sdiff.1 hk).2) (insert k S) rfl hj'
        simp only [hkj, if_false, add_zero]
        nlinarith [hπ k]
    have hsum_le : ∑ k ∈ univ \ S, π k ≤ ∑ k ∈ univ \ S, π k * (π j * E (insert k S)) + π j := by
      have := Finset.sum_le_sum hrest
      rw [Finset.sum_add_distrib, Finset.sum_ite_eq' (univ \ S) j (fun _ => π j)] at this
      simpa [hjS] using this
    have hp := out_pos π hπ hS
    have : (∑ k ∈ univ \ S, π k) * 1 ≤ (∑ k ∈ univ \ S, π k) * (π j * E S) := by
      rw [r]; linarith
    exact le_of_mul_le_mul_left this hp

/-- **A POPULAR CLASS UNDER A RARE ONE.** While class `j` is unserved, every class `i` expects at least `π i/π j` copies
(by Wald, `π i E S`, and the family waits at least `1/π j`). -/
theorem popular_copies (π : α → ℝ) (hπ : ∀ k, 0 < π k) (hsum : ∑ k, π k = 1) {E : Finset α → ℝ}
    (hE : BirthEq π E) {i j : α} {S : Finset α} (hj : j ∉ S) : π i / π j ≤ π i * E S := by
  have h1 := wait_for_class π hπ hsum hE j S hj
  have hpj := hπ j
  have hpi := hπ i
  rw [div_le_iff₀ hpj]
  nlinarith

/-- **THE COUPON COLLECTOR.** With every chance `1/n` (`n` classes), the births owed from the served set `S` are `n H_m`,
`m` the number of classes not yet served (`H` the harmonic numbers). -/
theorem uniform_births {E : Finset α → ℝ} (hn : 0 < Fintype.card α)
    (hE : BirthEq (fun _ => 1 / (Fintype.card α : ℝ)) E) :
    ∀ S, E S = (Fintype.card α : ℝ) * (harmonic (univ \ S).card : ℝ) := by
  set n : ℝ := (Fintype.card α : ℝ) with hn_def
  have hn0 : (0 : ℝ) < n := by rw [hn_def]; exact_mod_cast hn
  have hsum : ∑ _k : α, (1 / n : ℝ) = 1 := by
    rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, ← hn_def]; field_simp
  intro S
  induction h : (univ \ S).card using Nat.strong_induction_on generalizing S with
  | _ m ih =>
    by_cases hS : S = univ
    · subst hS; rw [hE.1]; simp at h; subst h; simp
    · have r := reduce (fun _ => 1 / n) hsum E 1 S (hE.2 S hS)
      obtain ⟨m', hm'⟩ : ∃ m', m = m' + 1 := by
        obtain ⟨x, hx⟩ := exists_not_mem hS
        have : 0 < m := by rw [← h]; exact Finset.card_pos.2 ⟨x, by simp [hx]⟩
        exact ⟨m - 1, by omega⟩
      have hin : ∀ k ∈ univ \ S, E (insert k S) = n * (harmonic m' : ℝ) := by
        intro k hk
        have hlt := card_sdiff_insert_lt (Finset.mem_sdiff.1 hk).2 (S := S)
        have hcard : (univ \ insert k S).card = m' := by
          have hk' : (univ \ insert k S) = (univ \ S).erase k := by
            ext x
            simp only [Finset.mem_sdiff, Finset.mem_univ, true_and, Finset.mem_insert, Finset.mem_erase]
            tauto
          rw [hk', Finset.card_erase_of_mem hk, h, hm']
          omega
        exact ih m' (by omega) (insert k S) hcard
      have hout : ∑ k ∈ univ \ S, (1 / n) * E (insert k S) = (m : ℝ) * (harmonic m' : ℝ) := by
        rw [Finset.sum_congr rfl (fun k hk => by rw [hin k hk]), Finset.sum_const, h, nsmul_eq_mul]
        field_simp
      have hmass : ∑ k ∈ univ \ S, (1 / n : ℝ) = (m : ℝ) / n := by
        rw [Finset.sum_const, h, nsmul_eq_mul]; field_simp
      rw [hout, hmass] at r
      have hm0 : (0 : ℝ) < m := by rw [hm']; positivity
      rw [hm', harmonic_succ]
      push_cast
      rw [hm'] at r hm0
      push_cast at r hm0
      field_simp
      field_simp at r
      nlinarith [r]

/-- The expected births, by the first-step recursion on the classes not yet served. -/
noncomputable def births (π : α → ℝ) (S : Finset α) : ℝ :=
  if hS : S = univ then 0
  else (1 + ∑ k ∈ (univ \ S).attach, π k.1 * births π (insert k.1 S)) / ∑ k ∈ univ \ S, π k
termination_by (univ \ S).card
decreasing_by exact card_sdiff_insert_lt (Finset.mem_sdiff.1 k.2).2

/-- **THE EXPECTED BIRTHS EXIST.** `births π` solves the first-step equation (so, by `births_unique`, it is its only
solution). -/
theorem births_solves (π : α → ℝ) (hπ : ∀ k, 0 < π k) (hsum : ∑ k, π k = 1) : BirthEq π (births π) := by
  refine ⟨by rw [births]; simp, fun S hS => ?_⟩
  have hp := out_pos π hπ hS
  have hdef : births π S = (1 + ∑ k ∈ univ \ S, π k * births π (insert k S)) / ∑ k ∈ univ \ S, π k := by
    rw [births, dif_neg hS, Finset.sum_attach (univ \ S) (fun k => π k * births π (insert k S))]
  have hsplit : ∑ k, π k * births π (insert k S)
      = ∑ k ∈ S, π k * births π (insert k S) + ∑ k ∈ univ \ S, π k * births π (insert k S) := by
    rw [← Finset.sum_union Finset.disjoint_sdiff, Finset.union_sdiff_of_subset (Finset.subset_univ S)]
  have hin : ∑ k ∈ S, π k * births π (insert k S) = (∑ k ∈ S, π k) * births π S := by
    rw [Finset.sum_mul]; exact Finset.sum_congr rfl (fun k hk => by rw [Finset.insert_eq_of_mem hk])
  have htot : ∑ k ∈ S, π k + ∑ k ∈ univ \ S, π k = 1 := by
    rw [← Finset.sum_union Finset.disjoint_sdiff, Finset.union_sdiff_of_subset (Finset.subset_univ S), hsum]
  rw [hsplit, hin]
  have hmul : births π S * ∑ k ∈ univ \ S, π k = 1 + ∑ k ∈ univ \ S, π k * births π (insert k S) := by
    rw [hdef]; field_simp
  linear_combination hmul - births π S * htot

/-! ## Part C′ — chances that depend on the served set -/

/-- The births' first-step equation with chances that depend on the served set: `π S k`. -/
def BirthEqS (π : Finset α → α → ℝ) (E : Finset α → ℝ) : Prop :=
  E univ = 0 ∧ ∀ S, S ≠ univ → E S = 1 + ∑ k, π S k * E (insert k S)

/-- **THE WAIT, WHATEVER THE CHANCES DO.** If the chances are nonnegative and sum to 1 at every served set, and no birth
settles on class `j` with chance above `p > 0`, then from any served set without `j` the family expects at least `1/p`
births (for a nonnegative solution `E`). -/
theorem wait_for_class_sup (π : Finset α → α → ℝ) (hπ : ∀ S k, 0 ≤ π S k) (hsum : ∀ S, ∑ k, π S k = 1)
    {E : Finset α → ℝ} (hE : BirthEqS π E) (hE0 : ∀ S, 0 ≤ E S) (j : α) {p : ℝ} (hp : 0 < p)
    (hpj : ∀ S, π S j ≤ p) : ∀ S, j ∉ S → 1 ≤ p * E S := by
  intro S
  induction h : (univ \ S).card using Nat.strong_induction_on generalizing S with
  | _ m ih =>
    intro hj
    have hS : S ≠ univ := fun h' => hj (h' ▸ Finset.mem_univ j)
    have hEq := hE.2 S hS
    -- split the sum: k ∈ S (stays at S), k = j (moves to insert j S, E ≥ 0), other k ∉ S (IH: p E ≥ 1)
    have hsplit : ∑ k, π S k * E (insert k S) =
        ∑ k ∈ S, π S k * E (insert k S) + ∑ k ∈ univ \ S, π S k * E (insert k S) := by
      rw [← Finset.sum_union Finset.disjoint_sdiff, Finset.union_sdiff_of_subset (Finset.subset_univ S)]
    have hin : ∑ k ∈ S, π S k * E (insert k S) = (∑ k ∈ S, π S k) * E S := by
      rw [Finset.sum_mul]; exact Finset.sum_congr rfl (fun k hk => by rw [Finset.insert_eq_of_mem hk])
    have htot : ∑ k ∈ S, π S k + ∑ k ∈ univ \ S, π S k = 1 := by
      rw [← Finset.sum_union Finset.disjoint_sdiff, Finset.union_sdiff_of_subset (Finset.subset_univ S), hsum]
    have hout : ∀ k ∈ univ \ S, π S k - (if k = j then π S j else 0) ≤ p * (π S k * E (insert k S)) := by
      intro k hk
      by_cases hkj : k = j
      · subst hkj
        simp only [if_true, sub_self]
        exact mul_nonneg hp.le (mul_nonneg (hπ S k) (hE0 _))
      · have hj' : j ∉ insert k S := by simp [hj, Ne.symm hkj]
        have := ih _ (h ▸ card_sdiff_insert_lt (Finset.mem_sdiff.1 hk).2) (insert k S) rfl hj'
        simp only [hkj, if_false, sub_zero]
        nlinarith [hπ S k]
    have hjS : j ∈ univ \ S := by simp [hj]
    have hsum_le : ∑ k ∈ univ \ S, π S k - π S j ≤ p * ∑ k ∈ univ \ S, π S k * E (insert k S) := by
      have := Finset.sum_le_sum hout
      rw [Finset.sum_sub_distrib, Finset.sum_ite_eq' (univ \ S) j (fun _ => π S j), if_pos hjS,
        ← Finset.mul_sum] at this
      exact this
    rw [hsplit, hin] at hEq
    -- p E S (1 - π S S) = p + p ∑_out ≥ p + π_out - π S j ≥ π_out (as π S j ≤ p)
    have hb : 0 ≤ ∑ k ∈ univ \ S, π S k := Finset.sum_nonneg (fun k _ => hπ S k)
    have hbpos : π S j ≤ ∑ k ∈ univ \ S, π S k := Finset.single_le_sum (fun k _ => hπ S k) hjS
    have key : (∑ k ∈ univ \ S, π S k) * (p * E S) ≥ (∑ k ∈ univ \ S, π S k) * 1 := by
      have e1 : (∑ k ∈ univ \ S, π S k) * E S = 1 + ∑ k ∈ univ \ S, π S k * E (insert k S) := by
        linear_combination hEq + E S * htot
      have e2 : (∑ k ∈ univ \ S, π S k) * (p * E S) = p + p * ∑ k ∈ univ \ S, π S k * E (insert k S) := by
        linear_combination p * e1
      have := hpj S
      linarith
    by_cases hb0 : (∑ k ∈ univ \ S, π S k) = 0
    · -- then π S j = 0 and the equation reads E S (1 - 1) = 1: impossible; derive from hEq
      exfalso
      have hS1 : ∑ k ∈ S, π S k = 1 := by linarith
      have hout0 : ∑ k ∈ univ \ S, π S k * E (insert k S) = 0 := by
        apply Finset.sum_eq_zero
        intro k hk
        have : π S k = 0 := by
          have := Finset.sum_eq_zero_iff_of_nonneg (fun k _ => hπ S k) |>.1 hb0 k hk
          exact this
        rw [this, zero_mul]
      rw [hS1, hout0] at hEq
      linarith
    · have hbp : 0 < ∑ k ∈ univ \ S, π S k := lt_of_le_of_ne hb (Ne.symm hb0)
      exact le_of_mul_le_mul_left (by linarith) hbp


/-- The newborns settling on class `i`, with chances that depend on the served set. -/
def LandEqS (π : Finset α → α → ℝ) (i : α) (C : Finset α → ℝ) : Prop :=
  C univ = 0 ∧ ∀ S, S ≠ univ → C S = π S i + ∑ k, π S k * C (insert k S)

/-- Off `univ`, a solution of the births' equation has some chance of leaving `S`. -/
theorem out_pos_of_eq (π : Finset α → α → ℝ) (hπ : ∀ S k, 0 ≤ π S k) (hsum : ∀ S, ∑ k, π S k = 1)
    {E : Finset α → ℝ} (hE : BirthEqS π E) {S : Finset α} (hS : S ≠ univ) : 0 < ∑ k ∈ univ \ S, π S k := by
  have hb : 0 ≤ ∑ k ∈ univ \ S, π S k := Finset.sum_nonneg (fun k _ => hπ S k)
  rcases hb.lt_or_eq with h | h
  · exact h
  · exfalso
    have hEq := hE.2 S hS
    have hsplit : ∑ k, π S k * E (insert k S) =
        ∑ k ∈ S, π S k * E (insert k S) + ∑ k ∈ univ \ S, π S k * E (insert k S) := by
      rw [← Finset.sum_union Finset.disjoint_sdiff, Finset.union_sdiff_of_subset (Finset.subset_univ S)]
    have hin : ∑ k ∈ S, π S k * E (insert k S) = (∑ k ∈ S, π S k) * E S := by
      rw [Finset.sum_mul]; exact Finset.sum_congr rfl (fun k hk => by rw [Finset.insert_eq_of_mem hk])
    have htot : ∑ k ∈ S, π S k + ∑ k ∈ univ \ S, π S k = 1 := by
      rw [← Finset.sum_union Finset.disjoint_sdiff, Finset.union_sdiff_of_subset (Finset.subset_univ S), hsum]
    have hout0 : ∑ k ∈ univ \ S, π S k * E (insert k S) = 0 := by
      apply Finset.sum_eq_zero
      intro k hk
      rw [(Finset.sum_eq_zero_iff_of_nonneg (fun k _ => hπ S k)).1 h.symm k hk, zero_mul]
    rw [hsplit, hin, hout0] at hEq
    have : ∑ k ∈ S, π S k = 1 := by linarith
    rw [this] at hEq
    linarith

/-- **WALD AS AN INEQUALITY.** If class `i`'s chance is at least `c` at every served set, its expected copies are at
least `c` times the expected births. -/
theorem copies_ge_sup (π : Finset α → α → ℝ) (hπ : ∀ S k, 0 ≤ π S k) (hsum : ∀ S, ∑ k, π S k = 1)
    {E C : Finset α → ℝ} (hE : BirthEqS π E) (i : α) (hC : LandEqS π i C) {c : ℝ} (hc : ∀ S, c ≤ π S i) :
    ∀ S, c * E S ≤ C S := by
  intro S
  induction h : (univ \ S).card using Nat.strong_induction_on generalizing S with
  | _ m ih =>
    by_cases hS : S = univ
    · subst hS; rw [hE.1, hC.1]; simp
    · have hEq := hE.2 S hS
      have hCq := hC.2 S hS
      have split : ∀ F : Finset α → ℝ, ∑ k, π S k * F (insert k S) =
          (∑ k ∈ S, π S k) * F S + ∑ k ∈ univ \ S, π S k * F (insert k S) := by
        intro F
        have h1 : ∑ k, π S k * F (insert k S) =
            ∑ k ∈ S, π S k * F (insert k S) + ∑ k ∈ univ \ S, π S k * F (insert k S) := by
          rw [← Finset.sum_union Finset.disjoint_sdiff, Finset.union_sdiff_of_subset (Finset.subset_univ S)]
        rw [h1]
        congr 1
        rw [Finset.sum_mul]; exact Finset.sum_congr rfl (fun k hk => by rw [Finset.insert_eq_of_mem hk])
      have htot : ∑ k ∈ S, π S k + ∑ k ∈ univ \ S, π S k = 1 := by
        rw [← Finset.sum_union Finset.disjoint_sdiff, Finset.union_sdiff_of_subset (Finset.subset_univ S), hsum]
      rw [split] at hEq hCq
      have hstep : ∑ k ∈ univ \ S, π S k * (c * E (insert k S)) ≤ ∑ k ∈ univ \ S, π S k * C (insert k S) :=
        Finset.sum_le_sum (fun k hk => mul_le_mul_of_nonneg_left
          (ih _ (h ▸ card_sdiff_insert_lt (Finset.mem_sdiff.1 hk).2) (insert k S) rfl) (hπ S k))
      have hcE : ∑ k ∈ univ \ S, π S k * (c * E (insert k S)) = c * ∑ k ∈ univ \ S, π S k * E (insert k S) := by
        rw [Finset.mul_sum]; exact Finset.sum_congr rfl (fun k _ => by ring)
      rw [hcE] at hstep
      have hbp := out_pos_of_eq π hπ hsum hE hS
      have hci := hc S
      -- b (C S - c E S) = π S i - c + (∑_out π C') - c (∑_out π E') ≥ 0
      have key : (∑ k ∈ univ \ S, π S k) * (C S - c * E S) ≥ 0 := by
        have e1 : (∑ k ∈ univ \ S, π S k) * C S = π S i + ∑ k ∈ univ \ S, π S k * C (insert k S) := by
          linear_combination hCq + C S * htot
        have e2 : (∑ k ∈ univ \ S, π S k) * E S = 1 + ∑ k ∈ univ \ S, π S k * E (insert k S) := by
          linear_combination hEq + E S * htot
        have : (∑ k ∈ univ \ S, π S k) * (C S - c * E S) =
            (π S i - c) + (∑ k ∈ univ \ S, π S k * C (insert k S) - c * ∑ k ∈ univ \ S, π S k * E (insert k S)) := by
          linear_combination e1 - c * e2
        rw [this]; linarith
      have := nonneg_of_mul_nonneg_right (by linarith [key] : 0 ≤ (∑ k ∈ univ \ S, π S k) * (C S - c * E S)) hbp
      linarith

/-- **A POPULAR CLASS UNDER A RARE ONE, WHATEVER THE CHANCES DO.** If class `i`'s chance is always at least `c` and
class `j`'s always at most `p > 0`, then while `j` is unserved class `i` expects at least `c/p` copies. -/
theorem popular_copies_sup (π : Finset α → α → ℝ) (hπ : ∀ S k, 0 ≤ π S k) (hsum : ∀ S, ∑ k, π S k = 1)
    {E C : Finset α → ℝ} (hE : BirthEqS π E) (hE0 : ∀ S, 0 ≤ E S) {i j : α} (hC : LandEqS π i C) {c p : ℝ}
    (hc0 : 0 ≤ c) (hc : ∀ S, c ≤ π S i) (hp : 0 < p) (hpj : ∀ S, π S j ≤ p) {S : Finset α} (hj : j ∉ S) :
    c / p ≤ C S := by
  have h1 := wait_for_class_sup π hπ hsum hE hE0 j hp hpj S hj
  have h2 := copies_ge_sup π hπ hsum hE i hC hc S
  rw [div_le_iff₀ hp]
  nlinarith

end Lottery

/-! ## Part D — the organism -/

/-- `H_4 = 25/12`. -/
theorem harmonic_four : (harmonic 4 : ℝ) = 25 / 12 := by
  norm_num [harmonic, Finset.sum_range_succ]

/-- **THE ORGANISM'S FAIR LOTTERY.** Four classes (one answer each), every newborn settling on each with chance `1/4`:
a family expects `25/3` homes (about 8.33) from no homes, and each class expects `25/12` copies (about 2.08). -/
theorem organism_uniform {α : Type*} [Fintype α] [DecidableEq α] (h4 : Fintype.card α = 4)
    {E : Finset α → ℝ} (hE : BirthEq (fun _ => 1 / 4) E) (j : α) {C : Finset α → ℝ}
    (hC : LandEq (fun _ => 1 / 4) j C) : E ∅ = 25 / 3 ∧ C ∅ = 25 / 12 := by
  have hc : (Fintype.card α : ℝ) = 4 := by exact_mod_cast h4
  have hE' : BirthEq (fun _ => 1 / (Fintype.card α : ℝ)) E := by rw [hc]; exact hE
  have hb := uniform_births (by omega) hE' ∅
  rw [hc, Finset.sdiff_empty, Finset.card_univ, h4, harmonic_four] at hb
  have hπ : ∀ _k : α, (0 : ℝ) < 1 / 4 := fun _ => by norm_num
  have hsum : ∑ _k : α, (1 / 4 : ℝ) = 1 := by
    rw [Finset.sum_const, Finset.card_univ, h4]; norm_num
  have hw := land_eq_mul (fun _ => 1 / 4) hπ hsum j hE hC ∅
  refine ⟨by rw [hb]; norm_num, by rw [hw, hb]; norm_num⟩

/-! ## Bounded theorem-graph surface -/

def node_family_eq : NodeMeta :=
  { decl := ``family_eq, rung := 0, kind := .proven, root := .mathematics,
    title := "From no homes, the number of newborns is the number of classes served plus the strays (newborns settling on a class already served)",
    paper := "FamilyLottery.lean" }

def node_fold_of_fresh : NodeMeta :=
  { decl := ``fold_of_fresh, rung := 0, kind := .proven, root := .mathematics,
    title := "If every newborn settles on a class not yet served, a family has at most one home per class (the sibling search's fold as the lottery's limit)",
    paper := "FamilyLottery.lean; SiblingSearch.lean" }

def node_shadow_copies : NodeMeta :=
  { decl := ``shadow_copies, rung := 0, kind := .proven, root := .mathematics,
    title := "A class whose attempts succeed with chance q and stray onto class j with chance r gives j r/q copies on average",
    paper := "FamilyLottery.lean" }

def node_land_eq_mul : NodeMeta :=
  { decl := ``land_eq_mul, rung := 0, kind := .proven, root := .mathematics,
    title := "Wald, class by class: under a lottery with chances pi, a class's expected copies are pi_j times the family's expected births",
    paper := "FamilyLottery.lean" }

def node_wait_for_class : NodeMeta :=
  { decl := ``wait_for_class, rung := 0, kind := .proven, root := .mathematics,
    title := "Under a lottery with chances pi, a family with class j unserved expects at least 1/pi_j more births",
    paper := "FamilyLottery.lean" }

def node_uniform_births : NodeMeta :=
  { decl := ``uniform_births, rung := 0, kind := .proven, root := .mathematics,
    title := "Under a fair lottery over n classes, the births owed with m classes unserved are n H_m (the coupon collector)",
    paper := "FamilyLottery.lean" }

def node_births_solves : NodeMeta :=
  { decl := ``births_solves, rung := 0, kind := .proven, root := .mathematics,
    title := "The first-step equation of the family's births has a solution (and by births_unique exactly one)",
    paper := "FamilyLottery.lean" }

def node_wait_for_class_sup : NodeMeta :=
  { decl := ``wait_for_class_sup, rung := 0, kind := .proven, root := .mathematics,
    title := "Whatever the chances do, if no birth settles on class j with chance above p, a family with j unserved expects at least 1/p births",
    paper := "FamilyLottery.lean" }

def node_popular_copies_sup : NodeMeta :=
  { decl := ``popular_copies_sup, rung := 0, kind := .proven, root := .mathematics,
    title := "If class i's chance is always at least c and class j's at most p, class i expects at least c/p copies while j is unserved",
    paper := "FamilyLottery.lean" }

def node_organism_uniform : NodeMeta :=
  { decl := ``organism_uniform, rung := 0, kind := .proven, root := .unrooted,
    imports := ["model: four classes per target cue, one answer each (worlds.py make_context_world_k: perm_t[k mod 4]); a newborn settles on each with chance 1/4",
                "receipt: DESIGN 11.215 (2026-11-09), scratch famlaw: birth trace of L24_105_t1"],
    title := "Four classes and a fair lottery: a family expects 25/3 homes and each class 25/12 copies",
    paper := "FamilyLottery.lean; v15/DESIGN.md 11.215" }

end Foundation.Rung0.FamilyLottery

#print axioms Foundation.Rung0.FamilyLottery.family_eq
#print axioms Foundation.Rung0.FamilyLottery.fold_of_fresh
#print axioms Foundation.Rung0.FamilyLottery.shadow_copies
#print axioms Foundation.Rung0.FamilyLottery.land_eq_mul
#print axioms Foundation.Rung0.FamilyLottery.wait_for_class
#print axioms Foundation.Rung0.FamilyLottery.popular_copies
#print axioms Foundation.Rung0.FamilyLottery.uniform_births
#print axioms Foundation.Rung0.FamilyLottery.births_solves
#print axioms Foundation.Rung0.FamilyLottery.organism_uniform
#print axioms Foundation.Rung0.FamilyLottery.wait_for_class_sup
#print axioms Foundation.Rung0.FamilyLottery.popular_copies_sup
