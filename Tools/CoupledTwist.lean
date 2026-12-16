/-
Finite coupled twist, bend and side-chain phase moves. A sweep supplies
an ordered list of proposals at the current bond strengths. The movement
test concerns the net change of the centered Cα positions across the sweep.
Even after a rejected geometry, live edges advance at the retained geometry.
The frozen setting is a baseline control only.

Coordinates are in Å. Centering removes translations, with no rotational
fit. These exact-real bounds do not certify a numerical proposal generator,
convergence or agreement with a reference structure.
-/
import Tools.ElasticBend
import Mathlib.Analysis.InnerProductSpace.PiL2

set_option autoImplicit false
noncomputable section
namespace CoupledTwist
open ElasticBend (Model Proposal State valid energy bendSq allowance bend_bound
  visit cycleStep one_cycle)

abbrev Point := EuclideanSpace ℝ (Fin 3)
variable {S : Type*} [Fintype S]

/-- Coordinates relative to the centroid, stored in the Euclidean product
so that its distance is the root sum of squared site displacements. -/
def centered (x : S → Point) : PiLp 2 (fun _ : S => Point) :=
  WithLp.toLp 2 fun i => x i - (Fintype.card S : ℝ)⁻¹ • ∑ j, x j

theorem centered_dist (x : S → Point) (i j : S) :
    dist (centered x i) (centered x j) = dist (x i) (x j) :=
  dist_sub_right _ _ _

def meanSq (x y : S → Point) : ℝ :=
  (∑ i, dist (centered x i) (centered y i) ^ 2) / Fintype.card S

def rms (x y : S → Point) : ℝ := Real.sqrt (meanSq x y)

theorem rms_eq (x y : S → Point) :
    rms x y = dist (centered x) (centered y) / Real.sqrt (Fintype.card S) := by
  unfold rms meanSq
  rw [PiLp.dist_eq_of_L2, Real.sqrt_div' _ (by positivity)]

theorem rms_triangle (x y z : S → Point) : rms x z ≤ rms x y + rms y z := by
  rw [rms_eq, rms_eq, rms_eq, ← add_div]
  exact div_le_div_of_nonneg_right (dist_triangle _ _ _) (Real.sqrt_nonneg _)

/-- Per-site and root-mean-square displacement budgets over n sweeps. -/
def within (x y : S → Point) (n : ℕ) : Prop :=
  (∀ i, dist (centered x i) (centered y i) ≤ (n : ℝ) / 8) ∧ rms x y ≤ (n : ℝ) / 16

/-- Remove the mean change, as in a Cartesian trial displacement test. -/
def increment (x y : S → Point) (i : S) : Point :=
  y i - x i - (Fintype.card S : ℝ)⁻¹ • ∑ j, (y j - x j)

theorem increment_norm (x y : S → Point) (i : S) :
    ‖increment x y i‖ = dist (centered x i) (centered y i) := by
  simp only [increment, centered, PiLp.toLp_apply, Finset.sum_sub_distrib, smul_sub]
  rw [dist_comm, dist_eq_norm]
  congr 1
  abel

/-- For a nonempty chain the per-sweep guard is equivalent to testing
squared distances and their sum without taking any square roots. -/
theorem squared_test_iff [Nonempty S] (x y : S → Point) :
    ((∀ i, ‖increment x y i‖ ^ 2 ≤ 1 / 64) ∧
      (∑ i, ‖increment x y i‖ ^ 2) ≤ (Fintype.card S : ℝ) / 256) ↔ within x y 1 := by
  simp only [increment_norm, within, Nat.cast_one, rms, meanSq]
  refine and_congr (forall_congr' fun i => ?_) ?_
  · rw [show (1 : ℝ) / 64 = (1 / 8 : ℝ) ^ 2 by norm_num]
    exact sq_le_sq₀ dist_nonneg (by norm_num)
  · rw [Real.sqrt_le_iff, and_iff_right (by norm_num), div_le_iff₀ (by positivity),
      show (1 / 16 : ℝ) ^ 2 * Fintype.card S = (Fintype.card S : ℝ) / 256 by ring]

theorem within_refl (x : S → Point) (n : ℕ) : within x x n := by
  constructor
  · intro i
    rw [dist_self]
    positivity
  · rw [rms_eq, dist_self, zero_div]
    positivity

theorem within_add {x y z : S → Point} {m n : ℕ}
    (h : within x y m) (k : within y z n) : within x z (m + n) := by
  unfold within
  rw [Nat.cast_add, add_div, add_div]
  exact ⟨fun i => (dist_triangle _ _ _).trans (add_le_add (h.1 i) (k.1 i)),
    (rms_triangle x y z).trans (add_le_add h.2 k.2)⟩

theorem meanSq_bound {x y : S → Point} {n : ℕ} (h : within x y n) :
    meanSq x y ≤ (n : ℝ) ^ 2 * (1 / 16 : ℝ) ^ 2 := by
  convert (Real.sqrt_le_iff.mp h.2).2 using 1
  ring

/-- The pair distances here are measured directly on uncentered positions. -/
theorem pair_bound {x y : S → Point} {n : ℕ} (h : within x y n) (i j : S) :
    |dist (x i) (x j) - dist (y i) (y j)| ≤ (n : ℝ) / 4 := by
  rw [← centered_dist x i j, ← centered_dist y i j]
  refine abs_sub_le_iff.mpr ⟨?_, ?_⟩
  · linarith only [h.1 i, h.1 j, dist_triangle4_right (centered x i)
      (centered x j) (centered y i) (centered y j)]
  · linarith only [h.1 i, h.1 j, dist_triangle4_left (centered x i)
      (centered x j) (centered y i) (centered y j)]

variable {X I J : Type*} [Fintype I] [Fintype J]
variable (M : Model X I J) (ca : X → S → Point)

/-- Each proposed change must first pass the energy test in 'visit'.
Then a single budget applies to all changes together, even if several
would separately pass. Phase-only changes leave Cα positions fixed. -/
def guarded (s : State X J) (ps : List (Proposal X J)) : List (Proposal X J) := by
  classical
  exact if within (ca s.1) (ca (ps.foldl (visit M s.2) s.1)) 1 then ps else []

/-- In live mode 'cycleStep' applies the actual alignment-dependent
CliffordCLR update to every edge at the accepted geometry. -/
def sweep (live : Bool) (s : State X J) (ps : List (Proposal X J)) : State X J :=
  cycleStep M live s (guarded M ca s ps)

theorem one_sweep (live : Bool) (s : State X J) (hs : valid s)
    (ps : List (Proposal X J)) :
    let t := sweep M ca live s ps
    valid t ∧ energy M t ≤ energy M s ∧ within (ca s.1) (ca t.1) 1 := by
  obtain ⟨hv, hd⟩ := one_cycle M live s hs (guarded M ca s ps)
  refine ⟨hv, hd, ?_⟩
  have geom (qs : List (Proposal X J)) :
      (cycleStep M live s qs).1 = qs.foldl (visit M s.2) s.1 := by cases live <;> rfl
  dsimp only [sweep]
  rw [geom]
  unfold guarded
  split
  · assumption
  · exact within_refl _ _

/-- Applies also to each prefix of the schedule, with its own length. -/
theorem finite_schedule (live : Bool) (s : State X J) (hs : valid s)
    (schedule : List (List (Proposal X J))) :
    let t := schedule.foldl (sweep M ca live) s
    valid t ∧ energy M t ≤ energy M s ∧ bendSq M t.1 ≤ allowance M (energy M s) ∧
      within (ca s.1) (ca t.1) schedule.length := by
  induction schedule generalizing s with
  | nil => exact ⟨hs, le_rfl, bend_bound M s hs le_rfl, within_refl _ _⟩
  | cons ps rest ih =>
    obtain ⟨hv, hd, hb⟩ := one_sweep M ca live s hs ps
    obtain ⟨ht, hl, _, hr⟩ := ih _ hv
    refine ⟨ht, hl.trans hd, bend_bound M _ ht (hl.trans hd), ?_⟩
    simpa only [List.foldl_cons, List.length_cons, Nat.add_comm 1] using within_add hb hr

/-- In the 32-sweep live run, each centered site moves at most 4 Å,
RMS displacement is at most 2 Å, and each pair distance changes by at most 8 Å. -/
theorem live_32 (s : State X J) (hs : valid s)
    (schedule : List (List (Proposal X J))) (hlen : schedule.length = 32) :
    let t := schedule.foldl (sweep M ca true) s
    let x := ca s.1
    let y := ca t.1
    valid t ∧ energy M t ≤ energy M s ∧
      (∀ i, dist (centered x i) (centered y i) ≤ 4) ∧ rms x y ≤ 2 ∧
      ∀ i j, |dist (x i) (x j) - dist (y i) (y j)| ≤ 8 := by
  obtain ⟨hv, hd, _, hb⟩ := finite_schedule M ca true s hs schedule
  rw [hlen] at hb
  refine ⟨hv, hd, ?_, ?_, ?_⟩
  · intro i
    exact (hb.1 i).trans (by norm_num)
  · exact hb.2.trans (by norm_num)
  · intro i j
    exact (pair_bound hb i j).trans (by norm_num)

#print axioms centered_dist
#print axioms rms_eq
#print axioms rms_triangle
#print axioms increment_norm
#print axioms squared_test_iff
#print axioms within_refl
#print axioms within_add
#print axioms meanSq_bound
#print axioms pair_bound
#print axioms one_sweep
#print axioms finite_schedule
#print axioms live_32
end CoupledTwist
