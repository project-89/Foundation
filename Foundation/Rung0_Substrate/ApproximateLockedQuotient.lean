/-
Rung 0 — explicit perturbation bounds for approximately locked directed clusters.

The bounds use only the global one-Lipschitz law for sine, the chord bound for
the complex exponential, and finite triangle inequalities.  Every constant is
visible.  No Fiedler gap or residual-power quantity is inserted: Foundation's
existing gap/current bridges do not imply such a quotient estimate without an
additional model-specific hypothesis.
-/
import Mathlib
import Foundation.Rung0_Substrate.ModeMap
import Foundation.Rung0_Substrate.WeightedDirectedQuotient

namespace Foundation.Rung0
open Foundation.Meta
open scoped BigOperators

variable {child parent : ℕ}

/-- Per-child approximate locking around supplied cluster representatives. -/
def ApproximatelyLocked (parentOf : Fin child → Fin parent)
    (theta : EuclideanSpace ℝ (Fin child))
    (phi : EuclideanSpace ℝ (Fin parent)) (rho : Fin child → ℝ) : Prop :=
  ∀ a, |theta a - phi (parentOf a)| ≤ rho a

/-- Endpoint phase errors add across a directed bond. -/
theorem phaseDifference_error_le
    (parentOf : Fin child → Fin parent)
    (theta : EuclideanSpace ℝ (Fin child))
    (phi : EuclideanSpace ℝ (Fin parent)) (rho : Fin child → ℝ)
    (hlock : ApproximatelyLocked parentOf theta phi rho) (a b : Fin child) :
    |(theta b - theta a) -
        (phi (parentOf b) - phi (parentOf a))| ≤ rho a + rho b := by
  have hrearr :
      (theta b - theta a) - (phi (parentOf b) - phi (parentOf a)) =
        (theta b - phi (parentOf b)) -
          (theta a - phi (parentOf a)) := by ring
  rw [hrearr]
  exact (abs_sub _ _).trans (by
    simpa [add_comm] using add_le_add (hlock b) (hlock a))

/-- The sine interaction error on one directed bond is at most the sum of its
endpoint locking radii. -/
theorem sin_phaseDifference_error_le
    (parentOf : Fin child → Fin parent)
    (theta : EuclideanSpace ℝ (Fin child))
    (phi : EuclideanSpace ℝ (Fin parent)) (rho : Fin child → ℝ)
    (hlock : ApproximatelyLocked parentOf theta phi rho) (a b : Fin child) :
    |Real.sin (theta b - theta a) -
        Real.sin (phi (parentOf b) - phi (parentOf a))| ≤ rho a + rho b := by
  have hsin := (Real.lipschitzWith_sin).dist_le_mul
    (theta b - theta a) (phi (parentOf b) - phi (parentOf a))
  rw [Real.dist_eq, Real.dist_eq, NNReal.coe_one, one_mul] at hsin
  exact hsin.trans (phaseDifference_error_le parentOf theta phi rho hlock a b)

/-- Explicit row-L1 error bound for one actual directed-flow coordinate. -/
theorem directPhaseComponent_approx_locked
    (parentOf : Fin child → Fin parent)
    (K : Fin child → Fin child → ℝ)
    (theta : EuclideanSpace ℝ (Fin child))
    (phi : EuclideanSpace ℝ (Fin parent)) (rho : Fin child → ℝ)
    (hlock : ApproximatelyLocked parentOf theta phi rho) (a : Fin child) :
    |directPhaseComponent K a theta -
        directPhaseComponent K a (prolongPhase parentOf phi)| ≤
      ∑ b, |K a b| * (rho a + rho b) := by
  classical
  unfold directPhaseComponent
  rw [← Finset.sum_sub_distrib]
  calc
    |∑ b, (K a b * Real.sin (theta b - theta a) -
        K a b * Real.sin
          ((prolongPhase parentOf phi) b - (prolongPhase parentOf phi) a))| ≤
        ∑ b, |K a b * Real.sin (theta b - theta a) -
          K a b * Real.sin
            ((prolongPhase parentOf phi) b - (prolongPhase parentOf phi) a)| :=
      Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ b, |K a b| * (rho a + rho b) := by
      refine Finset.sum_le_sum (fun b _ ↦ ?_)
      rw [← mul_sub, abs_mul, prolongPhase_apply, prolongPhase_apply]
      exact mul_le_mul_of_nonneg_left
        (sin_phaseDifference_error_le parentOf theta phi rho hlock a b)
        (abs_nonneg _)

/-- Fully explicit error budget for one mass-normalized quotient component. -/
noncomputable def directedAggregateErrorBound
    (parentOf : Fin child → Fin parent) (mass : Fin child → ℝ)
    (K : Fin child → Fin child → ℝ) (rho : Fin child → ℝ)
    (i : Fin parent) : ℝ :=
  |(clusterMass parentOf mass i)⁻¹| *
    ∑ a with parentOf a = i,
      |mass a| * ∑ b, |K a b| * (rho a + rho b)

/-- Approximate aggregation theorem for the actual directed field.  The right
side exposes source mass, directed row L1 weight, both endpoint radii, and the
parent inverse mass. -/
theorem massWeightedAggregateComponent_approx_locked
    (parentOf : Fin child → Fin parent) (mass : Fin child → ℝ)
    (K : Fin child → Fin child → ℝ)
    (theta : EuclideanSpace ℝ (Fin child))
    (phi : EuclideanSpace ℝ (Fin parent)) (rho : Fin child → ℝ)
    (hlock : ApproximatelyLocked parentOf theta phi rho) (i : Fin parent) :
    |massWeightedAggregateComponent parentOf mass K theta i -
        directPhaseComponent (normalizedDirectedCoupling parentOf mass K) i phi| ≤
      directedAggregateErrorBound parentOf mass K rho i := by
  rw [← massWeightedAggregateComponent_locked parentOf mass K phi i]
  unfold massWeightedAggregateComponent directedAggregateErrorBound
  rw [← mul_sub, abs_mul, ← Finset.sum_sub_distrib]
  refine mul_le_mul_of_nonneg_left ?_ (abs_nonneg _)
  calc
    |∑ a with parentOf a = i,
        (mass a * directPhaseComponent K a theta -
          mass a * directPhaseComponent K a (prolongPhase parentOf phi))| ≤
        ∑ a with parentOf a = i,
          |mass a * directPhaseComponent K a theta -
            mass a * directPhaseComponent K a (prolongPhase parentOf phi)| :=
      Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ a with parentOf a = i,
        |mass a| * ∑ b, |K a b| * (rho a + rho b) := by
      refine Finset.sum_le_sum (fun a _ ↦ ?_)
      rw [← mul_sub, abs_mul]
      exact mul_le_mul_of_nonneg_left
        (directPhaseComponent_approx_locked parentOf K theta phi rho hlock a)
        (abs_nonneg _)

/-- A uniform radius gives the simpler visible factor `2 delta`. -/
theorem directedAggregateErrorBound_uniform
    (parentOf : Fin child → Fin parent) (mass : Fin child → ℝ)
    (K : Fin child → Fin child → ℝ) (delta : ℝ) (i : Fin parent) :
    directedAggregateErrorBound parentOf mass K (fun _ ↦ delta) i =
      |(clusterMass parentOf mass i)⁻¹| *
        ∑ a with parentOf a = i,
          |mass a| * ∑ b, |K a b| * (2 * delta) := by
  unfold directedAggregateErrorBound
  congr 1
  refine Finset.sum_congr rfl (fun a _ ↦ ?_)
  congr 1
  refine Finset.sum_congr rfl (fun b _ ↦ ?_)
  ring

/-! ### A concrete finite directed quotient step -/

/-- All data needed for one honest approximate directed quotient.  In
particular, approximate locking is part of the input while the aggregate error
inequality is not: that inequality is derived below from the directed field. -/
structure DirectedAggregateQuotientStep where
  childCount : ℕ
  parentCount : ℕ
  parentOf : Fin childCount → Fin parentCount
  parent_surjective : Function.Surjective parentOf
  mass : Fin childCount → ℝ
  mass_pos : ∀ a, 0 < mass a
  coupling : Fin childCount → Fin childCount → ℝ
  childPhase : EuclideanSpace ℝ (Fin childCount)
  parentPhase : EuclideanSpace ℝ (Fin parentCount)
  radius : Fin childCount → ℝ
  radius_nonneg : ∀ a, 0 ≤ radius a
  approximatelyLocked : ApproximatelyLocked parentOf childPhase parentPhase radius
  cluster : Fin parentCount

/-- The actual mass-weighted child-field observable at the selected fiber. -/
noncomputable def DirectedAggregateQuotientStep.childAggregate
    (step : DirectedAggregateQuotientStep) : ℝ :=
  massWeightedAggregateComponent step.parentOf step.mass step.coupling
    step.childPhase step.cluster

/-- The induced normalized parent-field observable at the same fiber. -/
noncomputable def DirectedAggregateQuotientStep.coarseAggregate
    (step : DirectedAggregateQuotientStep) : ℝ :=
  directPhaseComponent
    (normalizedDirectedCoupling step.parentOf step.mass step.coupling)
    step.cluster step.parentPhase

/-- The explicit local error expression computed from this step's masses,
directed rows, locking radii, and selected fiber. -/
noncomputable def DirectedAggregateQuotientStep.localErrorBound
    (step : DirectedAggregateQuotientStep) : ℝ :=
  directedAggregateErrorBound step.parentOf step.mass step.coupling
    step.radius step.cluster

/-- The local aggregate bound is a theorem about the populated quotient step,
not a stored transition premise. -/
theorem DirectedAggregateQuotientStep.local_aggregate_error
    (step : DirectedAggregateQuotientStep) :
    |step.childAggregate - step.coarseAggregate| ≤ step.localErrorBound := by
  exact massWeightedAggregateComponent_approx_locked
    step.parentOf step.mass step.coupling step.childPhase step.parentPhase
      step.radius step.approximatelyLocked step.cluster

/-- Nonnegative radii make the explicit local directed bound nonnegative. -/
theorem DirectedAggregateQuotientStep.localErrorBound_nonneg
    (step : DirectedAggregateQuotientStep) : 0 ≤ step.localErrorBound := by
  unfold DirectedAggregateQuotientStep.localErrorBound directedAggregateErrorBound
  apply mul_nonneg (abs_nonneg _)
  exact Finset.sum_nonneg fun a _ ↦
    mul_nonneg (abs_nonneg _) (Finset.sum_nonneg fun b _ ↦
      mul_nonneg (abs_nonneg _)
        (add_nonneg (step.radius_nonneg a) (step.radius_nonneg b)))

/-! ### Approximate mass-weighted harmonic observable -/

/-- The unnormalized harmonic phasor moves by at most the weighted sum of
`k * rho_a`.  This is the approximate counterpart of the exact merge theorem
in `MassWeightedModeMap`. -/
theorem massWeightedPhasor_approx_cluster_merge
    (k : ℕ) (parentOf : Fin child → Fin parent)
    (mass : Fin child → ℝ) (theta : Fin child → ℝ)
    (phi : Fin parent → ℝ) (rho : Fin child → ℝ)
    (hlock : ∀ a, |theta a - phi (parentOf a)| ≤ rho a) :
    ‖massWeightedPhasor k mass theta -
        massWeightedPhasor k (clusterMass parentOf mass) phi‖ ≤
      ∑ a, |mass a| * (k * rho a) := by
  rw [← massWeightedPhasor_cluster_merge k parentOf mass phi]
  unfold massWeightedPhasor
  rw [← Finset.sum_sub_distrib]
  calc
    ‖∑ a, ((mass a : ℂ) * Complex.exp (Complex.I * (k * theta a)) -
        (mass a : ℂ) *
          Complex.exp (Complex.I * (k * phi (parentOf a))))‖ ≤
      ∑ a, ‖(mass a : ℂ) * Complex.exp (Complex.I * (k * theta a)) -
        (mass a : ℂ) *
          Complex.exp (Complex.I * (k * phi (parentOf a)))‖ :=
        norm_sum_le _ _
    _ ≤ ∑ a, |mass a| * (k * rho a) := by
      refine Finset.sum_le_sum (fun a _ ↦ ?_)
      rw [← mul_sub, norm_mul, Complex.norm_real]
      exact mul_le_mul_of_nonneg_left
        ((expI_dist_le k (theta a) (phi (parentOf a))).trans
          (mul_le_mul_of_nonneg_left (hlock a) (Nat.cast_nonneg k)))
        (abs_nonneg _)

/-! ### Multilevel error recurrence -/

/-- Error envelope for levels with Lipschitz amplification `L_l` and fresh
local quotient error `eps_l`. -/
def foldErrorEnvelope (L eps : ℕ → ℝ) (initial : ℝ) : ℕ → ℝ
  | 0 => initial
  | n + 1 => L n * foldErrorEnvelope L eps initial n + eps n

/-- Any error process obeying the one-step Lipschitz recurrence stays below the
explicit recursively accumulated envelope. -/
theorem foldError_le_envelope
    (E L eps : ℕ → ℝ) (initial : ℝ)
    (hL : ∀ n, 0 ≤ L n)
    (hzero : E 0 ≤ initial)
    (hstep : ∀ n, E (n + 1) ≤ L n * E n + eps n) :
    ∀ n, E n ≤ foldErrorEnvelope L eps initial n := by
  intro n
  induction n with
  | zero => exact hzero
  | succ n ih =>
      rw [foldErrorEnvelope]
      exact (hstep n).trans (add_le_add
        (mul_le_mul_of_nonneg_left ih (hL n)) le_rfl)

theorem foldErrorEnvelope_nonneg
    (L eps : ℕ → ℝ) (initial : ℝ)
    (hinit : 0 ≤ initial) (hL : ∀ n, 0 ≤ L n)
    (heps : ∀ n, 0 ≤ eps n) :
    ∀ n, 0 ≤ foldErrorEnvelope L eps initial n := by
  intro n
  induction n with
  | zero => simpa [foldErrorEnvelope] using hinit
  | succ n ih =>
      rw [foldErrorEnvelope]
      exact add_nonneg (mul_nonneg (hL n) ih) (heps n)

/-- Under nonexpansive later folds (`0 ≤ L_l ≤ 1`) and nonnegative errors, the
strong recurrence has the familiar additive corollary. -/
theorem foldErrorEnvelope_le_additive
    (L eps : ℕ → ℝ) (initial : ℝ)
    (hinit : 0 ≤ initial) (hL : ∀ n, 0 ≤ L n ∧ L n ≤ 1)
    (heps : ∀ n, 0 ≤ eps n) :
    ∀ n, foldErrorEnvelope L eps initial n ≤
      initial + ∑ l ∈ Finset.range n, eps l := by
  intro n
  induction n with
  | zero => simp [foldErrorEnvelope]
  | succ n ih =>
      rw [foldErrorEnvelope, Finset.sum_range_succ]
      have henv : 0 ≤ foldErrorEnvelope L eps initial n :=
        foldErrorEnvelope_nonneg L eps initial hinit (fun l ↦ (hL l).1) heps n
      have hcontract :
          L n * foldErrorEnvelope L eps initial n ≤
            foldErrorEnvelope L eps initial n := by
        nlinarith [hL n]
      linarith

/-- Combined accumulated-error theorem used by hierarchical Fold. -/
theorem foldError_le_additive
    (E L eps : ℕ → ℝ) (initial : ℝ)
    (hinit : 0 ≤ initial) (hL : ∀ n, 0 ≤ L n ∧ L n ≤ 1)
    (heps : ∀ n, 0 ≤ eps n)
    (hzero : E 0 ≤ initial)
    (hstep : ∀ n, E (n + 1) ≤ L n * E n + eps n) (n : ℕ) :
    E n ≤ initial + ∑ l ∈ Finset.range n, eps l :=
  (foldError_le_envelope E L eps initial (fun n ↦ (hL n).1) hzero hstep n).trans
    (foldErrorEnvelope_le_additive L eps initial hinit hL heps n)

/-! ### Formal registry nodes -/

def node_massWeightedAggregateComponent_approx_locked : NodeMeta :=
  { decl := ``massWeightedAggregateComponent_approx_locked, rung := 0, kind := .proven, root := .unrooted,
    title := "NPD-Fold approximate directed aggregation: error is bounded explicitly by inverse cluster mass times the source-mass-weighted directed row-L1 sum of both endpoint locking radii",
    paper := "RSCH-2f74eb67bf4fd7bd9b42; NPD-Fold geometric coarsening layer C" }

def node_foldError_le_additive : NodeMeta :=
  { decl := ``foldError_le_additive, rung := 0, kind := .proven, root := .mathematics,
    title := "Multilevel Fold error obeys the Lipschitz-amplified recurrence and reduces to a simple sum only when every later fold is nonexpansive",
    paper := "RSCH-2f74eb67bf4fd7bd9b42; NPD-Fold geometric coarsening layer E" }

end Foundation.Rung0
