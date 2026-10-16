/-
Rung 0 (mathematics, used by the organism) — VALIDITY OF PERMUTATION P-VALUES.

The nursery organism decides two things by permutation tests:
* the pattern-separation split (v0.14 dev, `learners_v014_dev.two_class_p`): are the failing presentations of a memory a
  DIFFERENT stimulus? 199 relabelings of the pooled own + failing presentations, reject "same stimulus" when p <= 0.05;
* R1's decode null (`suites_v013.suite_r1y`): 100 shuffled-cue relabelings.
Both rest on one fact: under exchangeability the Monte Carlo permutation p-value `(1 + #{replicates >= observed}) /
(m + 1)` is SUPER-UNIFORM, `P(p <= alpha) <= alpha`. This file proves it.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `card_nAbove_lt_le`: at most `k` coordinates of any real vector have fewer than `k` other coordinates at least as large
  (ties counted against the coordinate: the conservative rank).
* `nAbove_comp_swap`: relabeling by the transposition `(0 i)` moves the count at `i` to the count at `0`.
* `measurableSet_nAbove_lt`: the events are measurable.
* `perm_pvalue_valid`: for an exchangeable law `mu` on `(m + 1)`-vectors (invariant under every relabeling),
  `mu {fewer than k replicates >= observed} <= k / (m + 1)`.
* `perm_pvalue_le_alpha`: `mu {p <= alpha} <= alpha` for every `alpha >= 0`.
* `alpha_spending_le`: a finite run of looks valid at levels `alpha_i` rejects somewhere with probability <= `sum alpha_i`;
  `organism_split_schedule_le`: the organism's schedule (3 x 0.002 + 0.044) spends exactly 0.05.
* ATTAINABILITY (validity says nothing about whether a look CAN reject):
  `perm_pvalue_ge_floor` (a Monte Carlo p-value is >= 1/(m+1)), `perm_look_dead` (a look at alpha < 1/(m+1) never
  rejects), `organism_early_looks_dead` (with 199 relabelings the three 0.002 looks were dead: the schedule acted as one
  look at failure 6), `organism_schedule_attainable_1999`, `exact_perm_pvalue_ge_floor` (exact tests: p >= 1/#relabelings),
  `consolidated_first_look_dead` (8 examples vs 3 failures: C(11,3) = 165 relabelings, so no test reaches 0.002).

SCOPE (do not round up):
- Exchangeability of the statistic vector is the HYPOTHESIS (it holds under the null when the replicates are computed from
  uniformly random relabelings of exchangeable observations: the standard Monte Carlo argument, not formalized here).
- For the split test the null is "the own and failing presentations are exchangeable" (a genuine rule change leaves the
  presentation distribution unchanged). Selection of the OWN presentations by reward is a modelling caveat, not covered.
- Validity only (type I error). Power (D85: PROTECT 0.91 / 0.98 at k = 4 / 8 failures, rho = 0.8) is empirical.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.PermutationTest

open MeasureTheory Finset

variable {n : ℕ}

/-- The number of OTHER coordinates whose value is at least the value at `i` (ties count against `i`). -/
noncomputable def nAbove (x : Fin n → ℝ) (i : Fin n) : ℕ :=
  (univ.filter (fun j => j ≠ i ∧ x i ≤ x j)).card

/-- At most `k` coordinates have fewer than `k` other coordinates at least as large. -/
theorem card_nAbove_lt_le (x : Fin n → ℝ) (k : ℕ) :
    (univ.filter (fun i => nAbove x i < k)).card ≤ k := by
  by_contra h
  rw [not_le] at h
  set S := univ.filter (fun i => nAbove x i < k) with hS
  have hne : S.Nonempty := by
    rw [← Finset.card_pos]; omega
  obtain ⟨i, hi, hmin⟩ := S.exists_min_image x hne
  have hsub : S.erase i ⊆ univ.filter (fun j => j ≠ i ∧ x i ≤ x j) := by
    intro j hj
    rw [Finset.mem_erase] at hj
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
    exact ⟨hj.1, hmin j hj.2⟩
  have hcard := Finset.card_le_card hsub
  rw [Finset.card_erase_of_mem hi] at hcard
  have hk : nAbove x i < k := (Finset.mem_filter.mp hi).2
  unfold nAbove at hk
  omega

/-- Relabeling by the transposition `(0 i)` moves the count at `i` to the count at `0`. -/
theorem nAbove_comp_swap {m : ℕ} (x : Fin (m + 1) → ℝ) (i : Fin (m + 1)) :
    nAbove (x ∘ Equiv.swap 0 i) 0 = nAbove x i := by
  unfold nAbove
  apply Finset.card_bij (fun j _ => Equiv.swap 0 i j)
  · intro j hj
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Function.comp, Equiv.swap_apply_left] at hj ⊢
    refine ⟨?_, hj.2⟩
    intro h
    apply hj.1
    have := congrArg (Equiv.swap 0 i) h
    simpa using this
  · intro a _ b _ h
    exact (Equiv.swap 0 i).injective h
  · intro j hj
    refine ⟨Equiv.swap 0 i j, ?_, by simp⟩
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Function.comp, Equiv.swap_apply_left,
      Equiv.swap_apply_self] at hj ⊢
    refine ⟨?_, hj.2⟩
    intro h
    apply hj.1
    have := congrArg (Equiv.swap 0 i) h
    simpa using this

/-- The event "fewer than `k` other coordinates are at least the one at `i`" is measurable. -/
theorem measurableSet_nAbove_lt {m : ℕ} (i : Fin (m + 1)) (k : ℕ) :
    MeasurableSet {x : Fin (m + 1) → ℝ | nAbove x i < k} := by
  classical
  set g : (Fin (m + 1) → ℝ) → ℝ := fun x => ∑ j, (if j ≠ i ∧ x i ≤ x j then (1 : ℝ) else 0) with hg
  have h : ∀ x, (nAbove x i : ℝ) = g x := by
    intro x
    simp only [nAbove, hg, Finset.card_filter, Nat.cast_sum, Nat.cast_ite, Nat.cast_one, Nat.cast_zero]
  have hm : Measurable g := by
    apply Finset.measurable_sum
    intro j _
    by_cases hj : j = i
    · simp [hj]
    · have hs : MeasurableSet {x : Fin (m + 1) → ℝ | j ≠ i ∧ x i ≤ x j} := by
        simp only [hj, ne_eq, not_false_eq_true, true_and]
        exact measurableSet_le (measurable_pi_apply i) (measurable_pi_apply j)
      exact Measurable.ite hs measurable_const measurable_const
  have hset : {x : Fin (m + 1) → ℝ | nAbove x i < k} = g ⁻¹' Set.Iio (k : ℝ) := by
    ext x
    simp only [Set.mem_setOf_eq, Set.mem_preimage, Set.mem_Iio, ← h x]
    exact_mod_cast Iff.rfl
  rw [hset]
  exact hm measurableSet_Iio

/-- **PERMUTATION P-VALUE VALIDITY (Monte Carlo form).** Let `x 0` be the observed statistic and `x 1, …, x m` its
permutation replicates, with an EXCHANGEABLE joint law `μ` (invariant under every relabeling of the `m + 1` indices; this
holds under the null when the replicates come from uniformly random relabelings of exchangeable data). Then the event
"fewer than `k` replicates are at least the observed value", i.e. the permutation p-value `(1 + #{j ≥ 1 : x j ≥ x 0}) /
(m + 1)` is at most `k / (m + 1)`, has probability at most `k / (m + 1)`. -/
theorem perm_pvalue_valid {m : ℕ} (μ : Measure (Fin (m + 1) → ℝ)) [IsProbabilityMeasure μ]
    (hexch : ∀ σ : Equiv.Perm (Fin (m + 1)), μ.map (fun x => x ∘ σ) = μ) (k : ℕ) :
    μ {x | nAbove x 0 < k} ≤ (k : ENNReal) / (m + 1) := by
  classical
  set A : Fin (m + 1) → Set (Fin (m + 1) → ℝ) := fun i => {x | nAbove x i < k} with hAdef
  have hA : ∀ i, MeasurableSet (A i) := fun i => measurableSet_nAbove_lt i k
  have heq : ∀ i, μ (A i) = μ (A 0) := by
    intro i
    have hmeas : Measurable (fun x : Fin (m + 1) → ℝ => x ∘ Equiv.swap 0 i) :=
      measurable_pi_lambda _ (fun j => measurable_pi_apply _)
    have hpre : (fun x : Fin (m + 1) → ℝ => x ∘ Equiv.swap 0 i) ⁻¹' (A 0) = A i := by
      ext x
      simp only [hAdef, Set.mem_preimage, Set.mem_setOf_eq, nAbove_comp_swap]
    rw [← hpre, ← Measure.map_apply hmeas (hA 0), hexch]
  have hpt : ∀ x, ∑ i, (A i).indicator (fun _ => (1 : ENNReal)) x ≤ k := by
    intro x
    have : ∑ i, (A i).indicator (fun _ => (1 : ENNReal)) x = ((univ.filter (fun i => nAbove x i < k)).card : ENNReal) := by
      simp only [Set.indicator_apply, hAdef, Set.mem_setOf_eq]
      rw [Finset.sum_boole]
    rw [this]
    exact_mod_cast card_nAbove_lt_le x k
  have hsum : ∑ i, μ (A i) ≤ k := by
    calc ∑ i, μ (A i) = ∑ i, ∫⁻ x, (A i).indicator (fun _ => (1 : ENNReal)) x ∂μ := by
          refine Finset.sum_congr rfl (fun i _ => ?_)
          rw [lintegral_indicator_const (hA i), one_mul]
      _ = ∫⁻ x, ∑ i, (A i).indicator (fun _ => (1 : ENNReal)) x ∂μ := by
          rw [lintegral_finsetSum]
          intro i _
          exact measurable_const.indicator (hA i)
      _ ≤ ∫⁻ _x, (k : ENNReal) ∂μ := lintegral_mono hpt
      _ = k := by simp
  have hmul : ((m : ENNReal) + 1) * μ (A 0) ≤ k := by
    calc ((m : ENNReal) + 1) * μ (A 0) = ∑ _i : Fin (m + 1), μ (A 0) := by
          rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]; push_cast; ring
      _ = ∑ i, μ (A i) := Finset.sum_congr rfl (fun i _ => (heq i).symm)
      _ ≤ k := hsum
  rw [ENNReal.le_div_iff_mul_le (Or.inl (by positivity)) (Or.inl (by simp))]
  rw [mul_comm]; exact hmul

/-- **THE ORGANISM'S RULE "p ≤ α".** With `m` permutation replicates, the permutation p-value
`p = (1 + #{j ≥ 1 : x j ≥ x 0}) / (m + 1)` of an exchangeable statistic vector satisfies `P(p ≤ α) ≤ α` for every `α ≥ 0`
(the organism's split test uses `m = 199`, `α = 0.05`; R1's decode null uses `m = 100`). -/
theorem perm_pvalue_le_alpha {m : ℕ} (μ : Measure (Fin (m + 1) → ℝ)) [IsProbabilityMeasure μ]
    (hexch : ∀ σ : Equiv.Perm (Fin (m + 1)), μ.map (fun x => x ∘ σ) = μ) {α : ℝ} (hα : 0 ≤ α) :
    μ {x | (1 + (nAbove x 0 : ℝ)) / (m + 1) ≤ α} ≤ ENNReal.ofReal α := by
  set k : ℕ := ⌊α * (m + 1)⌋₊ with hk
  have hpos : (0 : ℝ) < m + 1 := by positivity
  have hset : {x : Fin (m + 1) → ℝ | (1 + (nAbove x 0 : ℝ)) / (m + 1) ≤ α} = {x | nAbove x 0 < k} := by
    ext x
    simp only [Set.mem_setOf_eq]
    rw [div_le_iff₀ hpos, hk]
    constructor
    · intro h
      have h1 : ((nAbove x 0 + 1 : ℕ) : ℝ) ≤ α * (m + 1) := by push_cast; linarith
      have h2 := Nat.le_floor h1
      omega
    · intro h
      have h1 : nAbove x 0 + 1 ≤ ⌊α * (m + 1)⌋₊ := h
      have h2 : ((nAbove x 0 + 1 : ℕ) : ℝ) ≤ α * (m + 1) :=
        le_trans (by exact_mod_cast h1) (Nat.floor_le (by positivity))
      push_cast at h2; linarith
  rw [hset]
  refine le_trans (perm_pvalue_valid μ hexch k) ?_
  have hkle : (k : ℝ) / (m + 1) ≤ α := by
    rw [div_le_iff₀ hpos]; exact Nat.floor_le (by positivity)
  have e1 : ENNReal.ofReal ((m : ℝ) + 1) = (m : ENNReal) + 1 := by
    rw [ENNReal.ofReal_add (by positivity) zero_le_one, ENNReal.ofReal_natCast, ENNReal.ofReal_one]
  have : (k : ENNReal) / (m + 1) = ENNReal.ofReal ((k : ℝ) / (m + 1)) := by
    rw [ENNReal.ofReal_div_of_pos hpos, e1, ENNReal.ofReal_natCast]
  rw [this]
  exact ENNReal.ofReal_le_ofReal hkle

/-- **ALPHA SPENDING (the organism's split/revise decision sequence, v0.14 D102).** A run of looks `i ∈ s`, each a valid
test of the same null (`μ (E i) ≤ α_i`, e.g. `perm_pvalue_le_alpha` at level `α_i`), rejects SOMEWHERE with probability at
most `Σ α_i`. Looking at every failure at level 0.05 has no such bound: on W1 presentations it split 9.6-16.9 % of genuine
rule changes (D102), which then ran out of the Gate's 10-episode revision budget. -/
theorem alpha_spending_le {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) {ι : Type*} (s : Finset ι)
    (E : ι → Set Ω) (α : ι → ℝ) (hα : ∀ i ∈ s, 0 ≤ α i) (hE : ∀ i ∈ s, μ (E i) ≤ ENNReal.ofReal (α i)) :
    μ (⋃ i ∈ s, E i) ≤ ENNReal.ofReal (∑ i ∈ s, α i) := by
  calc μ (⋃ i ∈ s, E i) ≤ ∑ i ∈ s, μ (E i) := measure_biUnion_finset_le s E
    _ ≤ ∑ i ∈ s, ENNReal.ofReal (α i) := Finset.sum_le_sum hE
    _ = ENNReal.ofReal (∑ i ∈ s, α i) := (ENNReal.ofReal_sum_of_nonneg hα).symm

/-- **THE ORGANISM'S SCHEDULE.** Three early looks (failures k = 3, 4, 5) at level 0.002 and one look at k = 6 at level
0.044 (`learners_v014_dev.V014h`): the probability that a genuine rule change is split falsely in an evidence run is at
most 0.05. -/
theorem organism_split_schedule_le {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) (E : Fin 4 → Set Ω)
    (hE : ∀ i, μ (E i) ≤ ENNReal.ofReal (if i = 3 then 0.044 else 0.002)) :
    μ (⋃ i, E i) ≤ ENNReal.ofReal 0.05 := by
  have h := alpha_spending_le μ Finset.univ E (fun i => if i = 3 then (0.044 : ℝ) else 0.002)
    (fun i _ => by split_ifs <;> norm_num) (fun i _ => hE i)
  have hU : (⋃ i ∈ (Finset.univ : Finset (Fin 4)), E i) = ⋃ i, E i := by simp
  have hS : (∑ i : Fin 4, (if i = 3 then (0.044 : ℝ) else 0.002)) = 0.05 := by
    simp [Fin.sum_univ_four]; norm_num
  rw [hU, hS] at h
  exact h

/-- **THE CONSOLIDATED-MEMORY SCHEDULE (v0.15 `IDENTITY2`, `CONS_LOOKS`).** The slow-store identity decision looks at
failures 3, 4, 5 (level 0.002 each) and 6, 9, 12, 16 (0.011 each), on EACH side. It spends exactly 0.05 per side:
- the split side ('near': a near-copy, keep the memory) falsely fires on a genuine change with probability ≤ 0.05;
- the destructive side ('changed': revoke the memory) fires on a near-copy of overlap ≤ 0.9 with probability ≤ 0.05.
(Each look's level is a premise. It is supplied by `perm_pvalue_le_alpha` on the split side, and by the L1 near-copy
tables on the destructive side; the latter is a model-based premise.) -/
theorem consolidated_schedule_le {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) (E : Fin 7 → Set Ω)
    (hE : ∀ i, μ (E i) ≤ ENNReal.ofReal (if (i : ℕ) < 3 then 0.002 else 0.011)) :
    μ (⋃ i, E i) ≤ ENNReal.ofReal 0.05 := by
  have h := alpha_spending_le μ Finset.univ E (fun i => if (i : ℕ) < 3 then (0.002 : ℝ) else 0.011)
    (fun i _ => by split_ifs <;> norm_num) (fun i _ => hE i)
  have hU : (⋃ i ∈ (Finset.univ : Finset (Fin 7)), E i) = ⋃ i, E i := by simp
  have hS : (∑ i : Fin 7, (if (i : ℕ) < 3 then (0.002 : ℝ) else 0.011)) = 0.05 := by
    simp [Fin.sum_univ_seven]; norm_num
  rw [hU, hS] at h
  exact h

/-! ## Attainability: a look below the p-value floor never rejects

Validity bounds the false-rejection rate from above; it says nothing about whether a look CAN reject. A Monte Carlo
p-value with `m` replicates is at least `1 / (m + 1)`, and an exact permutation p-value over a finite set of relabelings
is at least `1 / #relabelings`. A look whose level is below that floor spends its alpha and never rejects. -/

/-- **THE MONTE CARLO P-VALUE FLOOR.** With `m` replicates, `(1 + #{replicates ≥ observed}) / (m + 1) ≥ 1 / (m + 1)`. -/
theorem perm_pvalue_ge_floor {m : ℕ} (x : Fin (m + 1) → ℝ) :
    1 / ((m : ℝ) + 1) ≤ (1 + (nAbove x 0 : ℝ)) / (m + 1) := by
  have h0 : (0 : ℝ) ≤ nAbove x 0 := Nat.cast_nonneg _
  have hpos : (0 : ℝ) < (m : ℝ) + 1 := by positivity
  rw [div_le_div_iff_of_pos_right hpos]
  linarith

/-- **A LOOK BELOW THE FLOOR IS DEAD.** If `α < 1 / (m + 1)`, the rule "p ≤ α" never fires, whatever the data. -/
theorem perm_look_dead {m : ℕ} {α : ℝ} (hα : α < 1 / ((m : ℝ) + 1)) (x : Fin (m + 1) → ℝ) :
    ¬ ((1 + (nAbove x 0 : ℝ)) / (m + 1) ≤ α) := by
  intro h
  have := perm_pvalue_ge_floor x
  linarith

/-- **THE ORGANISM'S EARLY LOOKS WERE DEAD (v0.14/v0.15 `two_class_p`, 199 relabelings).** The smallest attainable p is
`1/200 = 0.005 > 0.002`, so the three early looks of `organism_split_schedule_le` can never split: the schedule acts as
ONE look at failure 6 with level 0.044 (similar14 seed 102, d116: a near-copy reached the floor p = 0.005 at failures 4
and 5 and was still not split). -/
theorem organism_early_looks_dead (x : Fin (199 + 1) → ℝ) :
    ¬ ((1 + (nAbove x 0 : ℝ)) / ((199 : ℕ) + 1) ≤ (0.002 : ℝ)) := by
  apply perm_look_dead (m := 199)
  norm_num

/-- With 1999 replicates the floor is `1/2000 = 0.0005`, below every level of the organism's schedule. -/
theorem organism_schedule_attainable_1999 :
    ∀ i : Fin 4, 1 / (((1999 : ℕ) : ℝ) + 1) ≤ (if i = 3 then (0.044 : ℝ) else 0.002) := by
  intro i
  split_ifs <;> norm_num

/-- **THE EXACT PERMUTATION P-VALUE FLOOR.** Over any finite set `S` of relabelings that contains the observed one `o`,
`#{s ∈ S : stat s ≥ stat o} / #S ≥ 1 / #S`. -/
theorem exact_perm_pvalue_ge_floor {L : Type*} (S : Finset L) (stat : L → ℝ) (o : L) (ho : o ∈ S) :
    1 / (S.card : ℝ) ≤ ((S.filter (fun s => stat o ≤ stat s)).card : ℝ) / S.card := by
  have hpos : (0 : ℝ) < S.card := by exact_mod_cast Finset.card_pos.mpr ⟨o, ho⟩
  rw [div_le_div_iff_of_pos_right hpos]
  have hmem : o ∈ S.filter (fun s => stat o ≤ stat s) := Finset.mem_filter.mpr ⟨ho, le_refl _⟩
  exact_mod_cast Finset.card_pos.mpr ⟨o, hmem⟩

/-- **THE CONSOLIDATED-MEMORY DECISION AT ITS FIRST LOOK IS DEAD EVEN WHEN EXACT.** It tests the 8 consolidated examples
against the failures; at 3 failures there are only `C(11, 3) = 165` relabelings, so no permutation test, exact or not,
reaches 0.002. -/
theorem consolidated_first_look_dead : (0.002 : ℝ) < 1 / ((Nat.choose 11 3 : ℕ) : ℝ) := by
  rw [show Nat.choose 11 3 = 165 by decide]
  norm_num

/-! ## Registered nodes -/

open Foundation.Meta in
def node_perm_pvalue_valid : NodeMeta :=
  { decl := ``perm_pvalue_valid, rung := 0, kind := .proven, root := .mathematics,
    imports := ["SCOPE: exchangeability of the statistic vector is a hypothesis (the Monte Carlo relabeling argument is not formalized)"],
    title := "PERMUTATION P-VALUE VALIDITY: for an exchangeable statistic vector, P(fewer than k of m replicates >= observed) <= k/(m+1)",
    paper := "PermutationTest.lean; organism split test (learners_v014_dev.two_class_p) and R1 decode null (suites_v013.suite_r1y)" }

open Foundation.Meta in
def node_perm_pvalue_le_alpha : NodeMeta :=
  { decl := ``perm_pvalue_le_alpha, rung := 0, kind := .proven, root := .mathematics,
    imports := ["SCOPE: exchangeability of the statistic vector is a hypothesis (the Monte Carlo relabeling argument is not formalized)"],
    title := "THE ORGANISM'S RULE p <= alpha: the Monte Carlo permutation p-value (1 + #{replicates >= observed})/(m+1) satisfies P(p <= alpha) <= alpha",
    paper := "PermutationTest.lean; v0.14 split rule alpha = 0.05 with 199 relabelings; R1 null with 100" }

open Foundation.Meta in
def node_card_nAbove_lt_le : NodeMeta :=
  { decl := ``card_nAbove_lt_le, rung := 0, kind := .proven, root := .mathematics,
    title := "At most k coordinates of a real vector have fewer than k other coordinates at least as large (conservative rank count)",
    paper := "PermutationTest.lean" }

open Foundation.Meta in
def node_alpha_spending_le : NodeMeta :=
  { decl := ``alpha_spending_le, rung := 0, kind := .proven, root := .mathematics,
    title := "ALPHA SPENDING: a finite run of looks, each valid at level alpha_i, rejects somewhere with probability <= sum alpha_i (union bound); the organism's split decisions share one 0.05 budget",
    paper := "PermutationTest.lean; v14/DESIGN.md D102; learners_v014_dev.V014h" }

open Foundation.Meta in
def node_organism_split_schedule_le : NodeMeta :=
  { decl := ``organism_split_schedule_le, rung := 0, kind := .proven, root := .mathematics,
    imports := ["SCOPE: each look's validity (mu E_i <= alpha_i) is a premise, supplied per look by perm_pvalue_le_alpha under exchangeability"],
    title := "THE ORGANISM'S SPLIT SCHEDULE: three looks at 0.002 (failures 3-5) and one at 0.044 (failure 6) split a genuine rule change falsely with probability <= 0.05",
    paper := "PermutationTest.lean; v14/DESIGN.md D102 (genuine revision by episode 8: 0.896 -> 0.974 on W1 presentations)" }

open Foundation.Meta in
def node_consolidated_schedule_le : NodeMeta :=
  { decl := ``consolidated_schedule_le, rung := 0, kind := .proven, root := .controller,
    imports := ["SCOPE: each look's level is a premise; on the destructive side it comes from the L1 near-copy tables (model-based: W1 noise, near-copy overlap <= 0.9)"],
    title := "THE CONSOLIDATED-MEMORY SCHEDULE: looks at failures 3-5 (0.002) and 6, 9, 12, 16 (0.011) spend exactly 0.05 on each side of the two-sided identity decision",
    paper := "PermutationTest.lean; v15 learner IDENTITY2 CONS_LOOKS; v15/DESIGN.md section 5" }

open Foundation.Meta in
def node_perm_pvalue_ge_floor : NodeMeta :=
  { decl := ``perm_pvalue_ge_floor, rung := 0, kind := .proven, root := .mathematics,
    title := "THE MONTE CARLO P-VALUE FLOOR: with m replicates the permutation p-value is at least 1/(m+1)",
    paper := "PermutationTest.lean; v15/DESIGN.md section 5" }

open Foundation.Meta in
def node_perm_look_dead : NodeMeta :=
  { decl := ``perm_look_dead, rung := 0, kind := .proven, root := .mathematics,
    title := "A LOOK BELOW THE FLOOR IS DEAD: a permutation look at level alpha < 1/(m+1) never rejects",
    paper := "PermutationTest.lean; v15/DESIGN.md section 5" }

open Foundation.Meta in
def node_organism_early_looks_dead : NodeMeta :=
  { decl := ``organism_early_looks_dead, rung := 0, kind := .proven, root := .controller,
    title := "THE ORGANISM'S EARLY LOOKS WERE DEAD: with 199 relabelings the smallest p is 0.005 > 0.002, so the 3 early looks of the split schedule never split",
    paper := "PermutationTest.lean; learners_v014_dev.two_class_p (n_perm = 199); v15/DESIGN.md section 5 (similar14 seed 102 d116)" }

open Foundation.Meta in
def node_organism_schedule_attainable_1999 : NodeMeta :=
  { decl := ``organism_schedule_attainable_1999, rung := 0, kind := .proven, root := .controller,
    title := "With 1999 relabelings every level of the organism's split schedule (0.002 x 3, 0.044) is above the p-value floor 0.0005",
    paper := "PermutationTest.lean; v15/DESIGN.md section 5" }

open Foundation.Meta in
def node_exact_perm_pvalue_ge_floor : NodeMeta :=
  { decl := ``exact_perm_pvalue_ge_floor, rung := 0, kind := .proven, root := .mathematics,
    title := "THE EXACT PERMUTATION P-VALUE FLOOR: over a finite relabeling set containing the observed labeling, p >= 1/#relabelings",
    paper := "PermutationTest.lean" }

open Foundation.Meta in
def node_consolidated_first_look_dead : NodeMeta :=
  { decl := ``consolidated_first_look_dead, rung := 0, kind := .proven, root := .controller,
    title := "The consolidated-memory decision (8 examples vs 3 failures) has only C(11,3) = 165 relabelings: no permutation test reaches 0.002 at its first look",
    paper := "PermutationTest.lean; learners_v014_dev.V014q2._cons_decide; v15/DESIGN.md section 5" }

end Foundation.Rung0.PermutationTest
