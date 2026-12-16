/-
Harmonic bend deviations and a living rotor lattice. The geometry may
contain both bends and discrete side-chain phases. A proposal is accepted
only at nonincreasing total energy with current strengths. All live edges
then advance at the accepted geometry. The frozen schedule is a control.

The remaining geometric energy has a supplied lower bound. This is a
finite real-arithmetic guarantee, with no assumption of convergence,
no kinetic calibration and no claim about experimental angle recovery.
-/
import Tools.RotorBondStep

set_option autoImplicit false
noncomputable section
namespace ElasticBend
open Foundation.Rung3.LivingPeptideCliffordRotorsAndKineticAnnealing
  (edgeClrPotential log_I0_nonneg log_I0_le_sq_div_four)
open RotorBondStep (step step_mem weighted_descent)

structure Model (X I J : Type*) where
  delta : X → I → ℝ
  stiffness : I → ℝ
  κ : ℝ
  hk : 0 < κ
  hs : ∀ i, κ ≤ stiffness i
  other : X → ℝ
  lower : ℝ
  ho : ∀ x, lower ≤ other x
  weight : J → ℝ
  align : X → J → ℝ
  hw : ∀ j, 0 ≤ weight j
  hc : ∀ x j, align x j ∈ Set.Icc (0 : ℝ) 1

abbrev State (X J : Type*) := X × (J → ℝ)
abbrev Proposal (X J : Type*) := State X J → X

variable {X I J : Type*} [Fintype I] [Fintype J]

def bendSq (M : Model X I J) (x : X) : ℝ := ∑ i, M.delta x i ^ 2

def spring (M : Model X I J) (x : X) : ℝ :=
  ∑ i, M.stiffness i / 2 * M.delta x i ^ 2

def energy (M : Model X I J) (s : State X J) : ℝ :=
  spring M s.1 + M.other s.1 +
    ∑ j, M.weight j * edgeClrPotential 6 (M.align s.1 j) (s.2 j)

def valid (s : State X J) : Prop := ∀ j, s.2 j ∈ Set.Ioc (0 : ℝ) 3

/-- Uniform edge floor on the invariant interval, including full alignment. -/
theorem edge_floor {c K : ℝ} (hc : c ∈ Set.Icc (0 : ℝ) 1)
    (hK : K ∈ Set.Ioc (0 : ℝ) 3) : -(3 / 4 : ℝ) ≤ edgeClrPotential 6 c K := by
  have h := mul_le_of_le_one_left (log_I0_nonneg hK.1.le) hc.2
  have hsq : K ^ 2 ≤ (3 : ℝ) ^ 2 := pow_le_pow_left₀ hK.1.le hK.2 2
  unfold edgeClrPotential
  linarith only [h, log_I0_le_sq_div_four hK.1.le, hsq]

omit [Fintype J] in
theorem spring_floor (M : Model X I J) (x : X) :
    M.κ / 2 * bendSq M x ≤ spring M x := by
  unfold bendSq spring
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum fun i _ =>
    mul_le_mul_of_nonneg_right (div_le_div_of_nonneg_right (M.hs i) (by norm_num))
      (sq_nonneg _)

/-- Even simultaneously favorable contacts have finite total reward. -/
theorem energy_floor (M : Model X I J) (s : State X J) (hs : valid s) :
    M.κ / 2 * bendSq M s.1 + M.lower - 3 / 4 * ∑ j, M.weight j ≤ energy M s := by
  have h : -(3 / 4 : ℝ) * ∑ j, M.weight j ≤
      ∑ j, M.weight j * edgeClrPotential 6 (M.align s.1 j) (s.2 j) := by
    rw [Finset.mul_sum]
    refine Finset.sum_le_sum fun j _ => ?_
    rw [mul_comm]
    exact mul_le_mul_of_nonneg_left (edge_floor (M.hc s.1 j) (hs j)) (M.hw j)
  unfold energy
  linarith only [h, spring_floor M s.1, M.ho s.1]

def allowance (M : Model X I J) (E : ℝ) : ℝ :=
  2 * (E - M.lower + 3 / 4 * ∑ j, M.weight j) / M.κ

theorem bend_bound (M : Model X I J) (s : State X J) (hs : valid s)
    {E : ℝ} (he : energy M s ≤ E) : bendSq M s.1 ≤ allowance M E := by
  apply (le_div_iff₀ M.hk).2
  linarith only [energy_floor M s hs, he]

theorem single_bend_bound (M : Model X I J) (s : State X J) (hs : valid s)
    {E : ℝ} (he : energy M s ≤ E) (i : I) : M.delta s.1 i ^ 2 ≤ allowance M E := by
  refine le_trans ?_ (bend_bound M s hs he)
  exact Finset.single_le_sum (f := fun j => M.delta s.1 j ^ 2)
    (fun j _ => sq_nonneg _) (Finset.mem_univ i)

def visit (M : Model X I J) (K : J → ℝ) (x : X) (p : Proposal X J) : X :=
  let y := p (x, K)
  if energy M (y, K) ≤ energy M (x, K) then y else x

theorem geometry_descent (M : Model X I J) (K : J → ℝ) (x : X)
    (ps : List (Proposal X J)) :
    energy M (ps.foldl (visit M K) x, K) ≤ energy M (x, K) := by
  induction ps generalizing x with
  | nil => exact le_rfl
  | cons p ps ih =>
    refine le_trans (ih (visit M K x p)) ?_
    unfold visit
    dsimp only
    split
    · assumption
    · exact le_rfl

def advance (M : Model X I J) (s : State X J) : State X J :=
  (s.1, fun j => step (M.align s.1 j) (s.2 j))

/-- At the accepted geometry the actual living update spends at least
five sixths of its weighted squared step in potential energy. -/
theorem bond_descent (M : Model X I J) (s : State X J) (hs : valid s) :
    valid (advance M s) ∧ energy M (advance M s) +
      5 / 6 * (∑ j, M.weight j * ((advance M s).2 j - s.2 j) ^ 2) ≤ energy M s := by
  refine ⟨fun j => step_mem (M.hc s.1 j) (hs j), ?_⟩
  unfold energy
  rw [add_assoc]
  exact add_le_add_right (weighted_descent M.weight (M.align s.1) s.2 M.hw (M.hc s.1) hs)
    (spring M s.1 + M.other s.1)

def cycleStep (M : Model X I J) (live : Bool) (s : State X J)
    (ps : List (Proposal X J)) : State X J :=
  let y : State X J := (ps.foldl (visit M s.2) s.1, s.2)
  if live then advance M y else y

theorem one_cycle (M : Model X I J) (live : Bool) (s : State X J)
    (hs : valid s) (ps : List (Proposal X J)) :
    valid (cycleStep M live s ps) ∧ energy M (cycleStep M live s ps) ≤ energy M s := by
  have hg := geometry_descent M s.2 s.1 ps
  cases live with
  | false => exact ⟨hs, hg⟩
  | true =>
    let y : State X J := (ps.foldl (visit M s.2) s.1, s.2)
    obtain ⟨hv, hd⟩ := bond_descent M y hs
    have h0 : 0 ≤ 5 / 6 * ∑ j, M.weight j * ((advance M y).2 j - y.2 j) ^ 2 :=
      mul_nonneg (by norm_num) (Finset.sum_nonneg fun j _ =>
        mul_nonneg (M.hw j) (sq_nonneg _))
    exact ⟨hv, ((le_add_of_nonneg_right h0).trans hd).trans hg⟩

/-- Every finite schedule (in particular every prefix) has a unique
deterministic output with bounded total squared bend deviation. -/
theorem finite_schedule (M : Model X I J) (live : Bool) (s : State X J)
    (hs : valid s) (schedule : List (List (Proposal X J))) :
    ∃! t : State X J, t = schedule.foldl (cycleStep M live) s ∧ valid t ∧
      energy M t ≤ energy M s ∧ bendSq M t.1 ≤ allowance M (energy M s) := by
  refine ⟨schedule.foldl (cycleStep M live) s, ⟨rfl, ?_⟩, fun _ h => h.1⟩
  induction schedule generalizing s with
  | nil => exact ⟨hs, le_rfl, bend_bound M s hs le_rfl⟩
  | cons ps rest ih =>
    obtain ⟨hv, hd⟩ := one_cycle M live s hs ps
    obtain ⟨ht, hl, _⟩ := ih _ hv
    exact ⟨ht, hl.trans hd, bend_bound M _ ht (hl.trans hd)⟩

#print axioms edge_floor
#print axioms spring_floor
#print axioms energy_floor
#print axioms bend_bound
#print axioms single_bend_bound
#print axioms geometry_descent
#print axioms bond_descent
#print axioms one_cycle
#print axioms finite_schedule
end ElasticBend
