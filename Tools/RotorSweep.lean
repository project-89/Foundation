/-
Finite, ordered coordinate relaxation plus the actual living bond step.
The nonnegative weights, bounded alignment table and geometry costs are
inputs. No continuous-time well-posedness or global optimality is presumed.
-/
import Tools.RotorBondStep

set_option autoImplicit false
noncomputable section
namespace RotorSweep
open Foundation.Rung3.LivingPeptideCliffordRotorsAndKineticAnnealing (edgeClrPotential)

abbrev Angle := Fin 12
def grid : List Angle := List.finRange 12

/-- First minimizer in grid order. The fallback is unreachable. -/
def best (f : Angle → ℝ) : Angle := (grid.argmin f).getD 0

theorem best_spec (f : Angle → ℝ) :
    (∀ i, f (best f) ≤ f i) ∧
    ∀ i, f i ≤ f (best f) → grid.idxOf (best f) ≤ grid.idxOf i := by
  have mem (i : Angle) : i ∈ grid := by simp [grid]
  have ok : best f ∈ grid.argmin f := by
    unfold best
    cases h : grid.argmin f with
    | none =>
      have m := mem 0
      rw [List.argmin_eq_none.mp h] at m
      simp at m
    | some k => simp
  exact ⟨fun i => List.le_of_mem_argmin (mem i) ok,
    fun i hi => List.index_of_argmin ok (mem i) hi⟩

variable {I J : Type*} [DecidableEq I] [Fintype J]
abbrev Config (I : Type*) := I → Angle
abbrev State (I J : Type*) := Config I × (J → ℝ)

/-- A site stays put when the improvement does not exceed the tolerance. -/
def visit (E : Config I → ℝ) (ε : ℝ) (x : Config I) (i : I) : Config I :=
  let y := Function.update x i (best fun a => E (Function.update x i a))
  if E y < E x - ε then y else x

theorem visit_le (E : Config I → ℝ) {ε : ℝ} (he : 0 ≤ ε) (x : Config I) (i : I) :
    E (visit E ε x i) ≤ E x := by
  unfold visit
  dsimp only
  split
  · linarith
  · exact le_rfl

theorem sweep_le (E : Config I → ℝ) {ε : ℝ} (he : 0 ≤ ε) (order : List I) (x : Config I) :
    E (order.foldl (visit E ε) x) ≤ E x := by
  induction order generalizing x with
  | nil => exact le_rfl
  | cons i rest ih => exact le_trans (ih _) (visit_le E he x i)

structure Model (I J : Type*) where
  geom : Config I → ℝ
  weight : J → ℝ
  align : Config I → J → ℝ
  hw : ∀ j, 0 ≤ weight j
  hc : ∀ x j, align x j ∈ Set.Icc (0 : ℝ) 1

def energy (M : Model I J) (s : State I J) :=
  M.geom s.1 + ∑ j, M.weight j * edgeClrPotential 6 (M.align s.1 j) (s.2 j)

def valid (s : State I J) := ∀ j, s.2 j ∈ Set.Ioc (0 : ℝ) 3

def turn (M : Model I J) (ε : ℝ) (s : State I J) (order : List I) :=
  order.foldl (visit (fun x => energy M (x,s.2)) ε) s.1

def sweep (M : Model I J) (ε : ℝ) (s : State I J) (order : List I) : State I J :=
  let y := turn M ε s order
  (y, fun j => RotorBondStep.step (M.align y j) (s.2 j))

theorem one_round (M : Model I J) {ε : ℝ} (he : 0 ≤ ε)
    (s : State I J) (hs : valid s) (order : List I) :
    valid (sweep M ε s order) ∧ energy M (sweep M ε s order) ≤ energy M s := by
  let y := turn M ε s order
  refine ⟨fun j => RotorBondStep.step_mem (M.hc y j) (hs j), ?_⟩
  have h := RotorBondStep.weighted_descent M.weight (M.align y) s.2 M.hw (M.hc y) hs
  have hz : 0 ≤ (5 / 6 : ℝ) * ∑ j, M.weight j *
      (RotorBondStep.step (M.align y j) (s.2 j) - s.2 j)^2 :=
    mul_nonneg (by norm_num) (Finset.sum_nonneg fun j _ => mul_nonneg (M.hw j) (sq_nonneg _))
  have hle : energy M (sweep M ε s order) ≤ energy M (y,s.2) :=
    add_le_add_right (le_trans (le_add_of_nonneg_right hz) h) (M.geom y)
  exact hle.trans (sweep_le (fun x => energy M (x,s.2)) he order s.1)

/-- A prescribed finite schedule admits a unique deterministic output, with
valid couplings and nonincreasing total energy including steric terms. -/
theorem finite_schedule (M : Model I J) {ε : ℝ} (he : 0 ≤ ε)
    (orders : List (List I)) (s : State I J) (hs : valid s) :
    ∃! t : State I J, t = orders.foldl (sweep M ε) s ∧ valid t ∧ energy M t ≤ energy M s := by
  refine ⟨orders.foldl (sweep M ε) s, ⟨rfl, ?_⟩, fun _ h => h.1⟩
  induction orders generalizing s with
  | nil => exact ⟨hs, le_rfl⟩
  | cons order rest ih =>
    obtain ⟨hv, hd⟩ := one_round M he s hs order
    obtain ⟨ht, hl⟩ := ih _ hv
    exact ⟨ht, hl.trans hd⟩

/-- Rigid transformations preserving the scalar tables preserve the entire
discrete history in local coordinates, including the tie policy. -/
theorem same_run (M N : Model I J) (hg : M.geom = N.geom)
    (hw : M.weight = N.weight) (hc : M.align = N.align)
    (ε : ℝ) (orders : List (List I)) (s : State I J) :
    orders.foldl (sweep M ε) s = orders.foldl (sweep N ε) s := by
  have eq : M = N := by cases M; cases N; simp_all
  rw [eq]

#print axioms best_spec
#print axioms visit_le
#print axioms sweep_le
#print axioms one_round
#print axioms finite_schedule
#print axioms same_run
end RotorSweep
