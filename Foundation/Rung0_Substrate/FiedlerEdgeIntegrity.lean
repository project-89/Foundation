/-
Rung 0 (substrate) -- the narrow Fiedler edge-integrity bridge.

CONVENTIONS FROZEN IN THIS FILE

* The vertex type is finite and an undirected base weight is represented by a symmetric
  function `w i j = w j i`.
* `weightedLaplacianApply w x i = sum_j w i j * (x i - x j)` is an ORDERED row sum.
  Each undirected edge therefore occurs in two rows, but there is no extra factor of two
  in its Rayleigh contribution.
* `edgeLaplacianApply a b` is the rank-one Laplacian of ONE UNORDERED edge `{a,b}`.
  The endpoints are written as an ordered pair only to name them; `a ≠ b` is explicit.
  Increasing that edge weight by `t` means `L(t) = L(w) + t * L_{a,b}`.
* A Fiedler value here is the least POSITIVE eigenvalue.  Its vector is zero-sum and has
  squared Euclidean norm one.  Simplicity means its real eigenspace is exactly the span
  of that vector.  These conditions are all visible in `IsSimpleFiedlerEigenpair`.
* The derivative theorem is LOCAL at `t = 0`.  The branch, its coordinate derivatives,
  and its eigen-equation are hypotheses.  No theorem in this file constructs a simple
  differentiable eigenbranch from a matrix family.
* `finiteStep_positiveIntegrity` is the deliberately scalar remainder lemma.  The
  `simpleFiedlerBranch_finiteStep_positiveIntegrity` corollary links its actual next value
  to the supplied branch and canonical simple-Fiedler derivative.  Finite-step positivity
  still follows only from an explicit remainder/perturbation budget.
* The previously certified centered structural update remains separately available as
  `fiedler_sum_zero`; budget neutrality is not used as spectral integrity.

MATHLIB FRONTIER.  Foundation already records that Mathlib lacks the required Weyl / min-max
machinery (`ModeMap.lean`).  This file therefore proves the strongest honest conditional
Hellmann--Feynman bridge from a supplied differentiable branch.  Repeated eigenvalues,
branch existence, eigenvalue ordering construction, and a computed finite-step remainder
bound remain open.  No controller, empirical result, Living Mind rung, or gate credit follows.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Fiedler

namespace Foundation.Rung0
open Foundation.Meta

section FiniteUndirectedLaplacian

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- The ordered-row-sum action of a finite weighted graph Laplacian.  Undirectedness is
not hidden in the definition: the theorems that need it take `w i j = w j i` explicitly. -/
noncomputable def weightedLaplacianApply (w : ι -> ι -> ℝ) (x : ι -> ℝ) (i : ι) : ℝ :=
  ∑ j, w i j * (x i - x j)

/-- The rank-one Laplacian action of the single unordered edge `{a,b}`.  The theorem
interface always carries `a ≠ b`; reversing `a,b` leaves this action unchanged. -/
def edgeLaplacianApply (a b : ι) (x : ι -> ℝ) (i : ι) : ℝ :=
  if i = a then x a - x b else if i = b then x b - x a else 0

/-- The frozen one-edge perturbation convention: `L(t) = L(w) + t L_{a,b}`. -/
noncomputable def edgePerturbedLaplacianApply
    (w : ι -> ι -> ℝ) (a b : ι) (t : ℝ) (x : ι -> ℝ) (i : ι) : ℝ :=
  weightedLaplacianApply w x i + t * edgeLaplacianApply a b x i

/-- Pointwise real eigenpair predicate for the explicitly defined Laplacian action. -/
def IsLaplacianEigenpair (w : ι -> ι -> ℝ) (lambda : ℝ) (v : ι -> ℝ) : Prop :=
  ∀ i, weightedLaplacianApply w v i = lambda * v i

/-- The complete convention used by the simple-Fiedler specialization.

`w` is symmetric and nonnegative; `lambda` is the least positive eigenvalue; `v` is
zero-sum and unit-normalized; and every
eigenvector at `lambda` is a scalar multiple of `v`.  The minimum clause quantifies over
all nonzero positive real eigenpairs, rather than assuming an eigenvalue index supplied by
an external enumeration. -/
def IsSimpleFiedlerEigenpair (w : ι -> ι -> ℝ) (lambda : ℝ) (v : ι -> ℝ) : Prop :=
  (∀ i j, w i j = w j i) ∧
  (∀ i j, 0 ≤ w i j) ∧
  IsLaplacianEigenpair w lambda v ∧
  0 < lambda ∧
  (∑ i, v i) = 0 ∧
  (∑ i, (v i) ^ 2) = 1 ∧
  (∀ mu u, IsLaplacianEigenpair w mu u -> u ≠ 0 -> 0 < mu -> lambda ≤ mu) ∧
  (∀ u, IsLaplacianEigenpair w lambda u -> ∃ c : ℝ, u = c • v)

/-- Data of a differentiable eigenbranch at `t = 0`.  It intentionally does NOT assert
that such a branch exists.  `lambdaDot` and `vDot` are certified by `HasDerivAt`, and
`eigen` binds the branch to the one-edge-perturbed operator at every parameter value. -/
structure DifferentiableEdgeEigenbranchAt
    (w : ι -> ι -> ℝ) (a b : ι) where
  lambda : ℝ -> ℝ
  v : ℝ -> ι -> ℝ
  lambdaDot : ℝ
  vDot : ι -> ℝ
  lambda_hasDerivAt : HasDerivAt lambda lambdaDot 0
  v_hasDerivAt : ∀ i, HasDerivAt (fun t => v t i) (vDot i) 0
  eigen : ∀ t i, edgePerturbedLaplacianApply w a b t (v t) i = lambda t * v t i

omit [DecidableEq ι] in
/-- Symmetry of the ordered-row Laplacian pairing.  This is the finite-sum place where
the undirected-weight premise is load-bearing. -/
theorem weightedLaplacian_pairing_comm
    (w : ι -> ι -> ℝ) (hw : ∀ i j, w i j = w j i) (x y : ι -> ℝ) :
    (∑ i, x i * weightedLaplacianApply w y i) =
      ∑ i, weightedLaplacianApply w x i * y i := by
  have hswap : (∑ i, ∑ j, w i j * x i * y j) =
      ∑ i, ∑ j, w i j * x j * y i := by
    calc
      (∑ i, ∑ j, w i j * x i * y j) = ∑ i, ∑ j, w j i * x j * y i := by
        rw [Finset.sum_comm]
      _ = ∑ i, ∑ j, w i j * x j * y i := by
        refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
        rw [hw j i]
  have hleft : (∑ i, ∑ j, x i * (w i j * (y i - y j))) =
      (∑ i, ∑ j, w i j * x i * y i) - (∑ i, ∑ j, w i j * x i * y j) := by
    calc
      _ = ∑ i, ∑ j, (w i j * x i * y i - w i j * x i * y j) := by
        refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
      _ = _ := by simp_rw [Finset.sum_sub_distrib]
  have hright : (∑ i, ∑ j, (w i j * (x i - x j)) * y i) =
      (∑ i, ∑ j, w i j * x i * y i) - (∑ i, ∑ j, w i j * x j * y i) := by
    calc
      _ = ∑ i, ∑ j, (w i j * x i * y i - w i j * x j * y i) := by
        refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
      _ = _ := by simp_rw [Finset.sum_sub_distrib]
  unfold weightedLaplacianApply
  simp_rw [Finset.mul_sum, Finset.sum_mul]
  rw [hleft, hswap, hright]

/-- With the ordered-row convention, one unordered edge contributes exactly
`(x a - x b)^2`, not twice that value. -/
theorem edgeLaplacian_pairing_self (a b : ι) (hab : a ≠ b) (x : ι -> ℝ) :
    (∑ i, x i * edgeLaplacianApply a b x i) = (x a - x b) ^ 2 := by
  classical
  unfold edgeLaplacianApply
  have hsplit : ∀ i : ι,
      x i * (if i = a then x a - x b else if i = b then x b - x a else 0) =
        (if i = a then x i * (x a - x b) else 0) +
          (if i = b then x i * (x b - x a) else 0) := by
    intro i
    by_cases hia : i = a
    · subst i
      simp [hab]
    · by_cases hib : i = b <;> simp [hia, hib, Ne.symm hab]
  simp_rw [hsplit, Finset.sum_add_distrib]
  simp
  ring

/-- Conditional one-edge Hellmann--Feynman formula.

For a symmetric finite Laplacian, a differentiable eigenbranch whose value at zero has
squared norm one satisfies

`lambda'(0) = (v_a(0) - v_b(0))^2`.

This algebraic result does not need simplicity once a differentiable normalized branch is
already supplied.  Simplicity belongs to the separate branch-existence frontier and is
therefore not smuggled in as an unused premise here. -/
theorem differentiableEdgeEigenbranch_derivative
    (w : ι -> ι -> ℝ) (a b : ι) (hab : a ≠ b)
    (hw : ∀ i j, w i j = w j i)
    (branch : DifferentiableEdgeEigenbranchAt w a b)
    (hnorm : (∑ i, (branch.v 0 i) ^ 2) = 1) :
    branch.lambdaDot = (branch.v 0 a - branch.v 0 b) ^ 2 := by
  have hleftDeriv : ∀ i, HasDerivAt
      (fun t => edgePerturbedLaplacianApply w a b t (branch.v t) i)
      (weightedLaplacianApply w branch.vDot i + edgeLaplacianApply a b (branch.v 0) i) 0 := by
    intro i
    have hbase : HasDerivAt
        (fun t => weightedLaplacianApply w (branch.v t) i)
        (weightedLaplacianApply w branch.vDot i) 0 := by
      unfold weightedLaplacianApply
      refine HasDerivAt.fun_sum fun j _ => ?_
      exact ((branch.v_hasDerivAt i).sub (branch.v_hasDerivAt j)).const_mul (w i j)
    have hedge : HasDerivAt
        (fun t => edgeLaplacianApply a b (branch.v t) i)
        (edgeLaplacianApply a b branch.vDot i) 0 := by
      by_cases hia : i = a
      · subst i
        have hfun : (fun t => edgeLaplacianApply a b (branch.v t) a) =
            (fun t => branch.v t a - branch.v t b) := by
          funext t
          simp [edgeLaplacianApply]
        have hval : edgeLaplacianApply a b branch.vDot a = branch.vDot a - branch.vDot b := by
          simp [edgeLaplacianApply]
        rw [hfun, hval]
        convert (branch.v_hasDerivAt a).sub (branch.v_hasDerivAt b) using 1
      · by_cases hib : i = b
        · subst i
          have hba : b ≠ a := Ne.symm hab
          have hfun : (fun t => edgeLaplacianApply a b (branch.v t) b) =
              (fun t => branch.v t b - branch.v t a) := by
            funext t
            simp [edgeLaplacianApply, hba]
          have hval : edgeLaplacianApply a b branch.vDot b = branch.vDot b - branch.vDot a := by
            simp [edgeLaplacianApply, hba]
          rw [hfun, hval]
          convert (branch.v_hasDerivAt b).sub (branch.v_hasDerivAt a) using 1
        · have hfun : (fun t => edgeLaplacianApply a b (branch.v t) i) =
              (fun _ : ℝ => 0) := by
            funext t
            simp [edgeLaplacianApply, hia, hib]
          have hval : edgeLaplacianApply a b branch.vDot i = 0 := by
            simp [edgeLaplacianApply, hia, hib]
          rw [hfun, hval]
          exact hasDerivAt_const (x := (0 : ℝ)) (c := (0 : ℝ))
    have hscaled := (hasDerivAt_id (x := (0 : ℝ))).mul hedge
    have hadd := hbase.add hscaled
    have hfun : (fun t => edgePerturbedLaplacianApply w a b t (branch.v t) i) =
        ((fun t => weightedLaplacianApply w (branch.v t) i) +
          id * (fun t => edgeLaplacianApply a b (branch.v t) i)) := by
      funext t
      rfl
    rw [hfun]
    simpa only [one_mul, id_eq, zero_mul, add_zero] using hadd
  have hcoord : ∀ i,
      weightedLaplacianApply w branch.vDot i + edgeLaplacianApply a b (branch.v 0) i =
        branch.lambdaDot * branch.v 0 i + branch.lambda 0 * branch.vDot i := by
    intro i
    have hleft := hleftDeriv i
    have hfun : (fun t => edgePerturbedLaplacianApply w a b t (branch.v t) i) =
        (fun t => branch.lambda t * branch.v t i) := by
      funext t
      exact branch.eigen t i
    rw [hfun] at hleft
    exact hleft.unique (branch.lambda_hasDerivAt.mul (branch.v_hasDerivAt i))
  have heigen0 : IsLaplacianEigenpair w (branch.lambda 0) (branch.v 0) := by
    intro i
    have h := branch.eigen 0 i
    simpa [edgePerturbedLaplacianApply] using h
  have hsum := Finset.sum_congr rfl fun i (_ : i ∈ (Finset.univ : Finset ι)) =>
    congrArg (fun z : ℝ => branch.v 0 i * z) (hcoord i)
  have hpair := weightedLaplacian_pairing_comm w hw (branch.v 0) branch.vDot
  have hedge := edgeLaplacian_pairing_self a b hab (branch.v 0)
  have hbaseEig : (∑ i, weightedLaplacianApply w (branch.v 0) i * branch.vDot i) =
      branch.lambda 0 * ∑ i, branch.v 0 i * branch.vDot i := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [heigen0 i]
    ring
  simp_rw [mul_add] at hsum
  rw [Finset.sum_add_distrib, hpair, hbaseEig, hedge] at hsum
  have hrhs : (∑ i, (branch.v 0 i * (branch.lambdaDot * branch.v 0 i) +
      branch.v 0 i * (branch.lambda 0 * branch.vDot i))) =
      branch.lambdaDot * (∑ i, (branch.v 0 i) ^ 2) +
        branch.lambda 0 * ∑ i, branch.v 0 i * branch.vDot i := by
    rw [Finset.sum_add_distrib]
    rw [Finset.mul_sum, Finset.mul_sum]
    congr 1 <;> refine Finset.sum_congr rfl fun i _ => by ring
  rw [hrhs, hnorm] at hsum
  linarith

/-- **Simple-Fiedler specialization (the simplicity clause is load-bearing).**

Suppose `f` is the canonical unit simple-Fiedler vector and a supplied normalized
differentiable branch has the same eigenvalue at `t = 0`.  Eigenspace simplicity first forces
the branch vector to be a scalar multiple of `f`; the two unit-norm hypotheses force the
scalar's square to be one.  The generic branch derivative therefore transfers to the
canonical, sign-independent endpoint gap

`lambda'(0) = (f a - f b)^2`.

This theorem still does not construct the differentiable branch.  Unlike the generic theorem
above, however, deleting the one-dimensional-eigenspace clause from
`IsSimpleFiedlerEigenpair` makes this proof impossible at the exact step that identifies the
two eigenvectors. -/
theorem simpleFiedlerEdgeEigenbranch_derivative
    (w : ι -> ι -> ℝ) (a b : ι) (hab : a ≠ b)
    (lambda : ℝ) (f : ι -> ℝ)
    (hFiedler : IsSimpleFiedlerEigenpair w lambda f)
    (branch : DifferentiableEdgeEigenbranchAt w a b)
    (hlambda0 : branch.lambda 0 = lambda)
    (hbranchNorm : (∑ i, (branch.v 0 i) ^ 2) = 1) :
    branch.lambdaDot = (f a - f b) ^ 2 := by
  rcases hFiedler with
    ⟨hw, _hw_nonneg, _hf_eigen, _hlambda_pos, _hf_zero, hf_norm, _hf_min, hf_simple⟩
  have hbranchEigen0 : IsLaplacianEigenpair w (branch.lambda 0) (branch.v 0) := by
    intro i
    have h := branch.eigen 0 i
    simpa [edgePerturbedLaplacianApply] using h
  have hbranchEigen : IsLaplacianEigenpair w lambda (branch.v 0) := by
    simpa [hlambda0] using hbranchEigen0
  obtain ⟨c, hc⟩ := hf_simple (branch.v 0) hbranchEigen
  have hc_sq : c ^ 2 = 1 := by
    have hscaledNorm : (∑ i, ((c • f) i) ^ 2) = c ^ 2 * ∑ i, (f i) ^ 2 := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      simp only [Pi.smul_apply, smul_eq_mul]
      ring
    rw [hc, hscaledNorm, hf_norm, mul_one] at hbranchNorm
    exact hbranchNorm
  have hgap : (branch.v 0 a - branch.v 0 b) ^ 2 = (f a - f b) ^ 2 := by
    rw [hc]
    simp only [Pi.smul_apply, smul_eq_mul]
    calc
      (c * f a - c * f b) ^ 2 = c ^ 2 * (f a - f b) ^ 2 := by ring
      _ = (f a - f b) ^ 2 := by rw [hc_sq, one_mul]
  rw [differentiableEdgeEigenbranch_derivative w a b hab hw branch hbranchNorm, hgap]

/-- A finite rescue step preserves positive integrity only under an explicit remainder
budget.  If the actual next value differs from the first-order edge prediction
`lambda0 + step * endpointGap^2` by at most `remainderBound`, with a nonnegative step and
`remainderBound < lambda0`, then the next value is positive.

This theorem does NOT derive the remainder bound from the derivative and does not use
centered-budget neutrality. -/
theorem finiteStep_positiveIntegrity
    (lambda0 lambdaNext step endpointGap remainderBound : ℝ)
    (hstep : 0 ≤ step)
    (hbudget : remainderBound < lambda0)
    (hperturb : |lambdaNext - (lambda0 + step * endpointGap ^ 2)| ≤ remainderBound) :
    0 < lambdaNext := by
  have hlower := (abs_le.mp hperturb).1
  have hslope : 0 ≤ step * endpointGap ^ 2 := mul_nonneg hstep (sq_nonneg endpointGap)
  linarith

/-- Branch-linked finite-step integrity for the same canonical simple-Fiedler direction.

The explicit remainder premise compares the actual branch value `branch.lambda step` with
its first-order prediction `lambda + step * branch.lambdaDot`.  The specialization above
identifies the derivative with the canonical squared endpoint gap, so a nonnegative step and
a remainder budget strictly below the initial Fiedler value keep the actual branch positive.
No perturbation remainder is derived here. -/
theorem simpleFiedlerBranch_finiteStep_positiveIntegrity
    (w : ι -> ι -> ℝ) (a b : ι) (hab : a ≠ b)
    (lambda : ℝ) (f : ι -> ℝ)
    (hFiedler : IsSimpleFiedlerEigenpair w lambda f)
    (branch : DifferentiableEdgeEigenbranchAt w a b)
    (hlambda0 : branch.lambda 0 = lambda)
    (hbranchNorm : (∑ i, (branch.v 0 i) ^ 2) = 1)
    (step remainderBound : ℝ)
    (hstep : 0 ≤ step)
    (hbudget : remainderBound < lambda)
    (hperturb :
      |branch.lambda step - (lambda + step * branch.lambdaDot)| ≤ remainderBound) :
    0 < branch.lambda step := by
  have hderiv := simpleFiedlerEdgeEigenbranch_derivative
    w a b hab lambda f hFiedler branch hlambda0 hbranchNorm
  rw [hderiv] at hperturb
  exact finiteStep_positiveIntegrity
    lambda (branch.lambda step) step (f a - f b) remainderBound hstep hbudget hperturb

/-! ### Node records

These nodes are intentionally not imported into `Foundation.lean` in this worker lane.
Registry integration, claim mapping, and any credit decision belong to a distinct convergence
step. -/

def node_weightedLaplacian_pairing_comm : NodeMeta :=
  { decl := ``weightedLaplacian_pairing_comm, rung := 0, kind := .proven, root := .mathematics,
    title := "finite symmetric weighted Laplacian is self-adjoint under the ordered-row convention",
    paper := "LMFORMAL-0002 conditional Fiedler edge-integrity bridge" }

def node_edgeLaplacian_pairing_self : NodeMeta :=
  { decl := ``edgeLaplacian_pairing_self, rung := 0, kind := .proven, root := .mathematics,
    title := "one unordered edge contributes exactly (v_a-v_b)^2, with no hidden factor two",
    paper := "LMFORMAL-0002 conditional Fiedler edge-integrity bridge" }

def node_differentiableEdgeEigenbranch_derivative : NodeMeta :=
  { decl := ``differentiableEdgeEigenbranch_derivative, rung := 0, kind := .proven, root := .mathematics,
    title := "conditional one-edge eigenbranch derivative: lambda'(0) = (v_a-v_b)^2",
    paper := "LMFORMAL-0002; branch existence and multiplicity remain an explicit frontier" }

def node_simpleFiedlerEdgeEigenbranch_derivative : NodeMeta :=
  { decl := ``simpleFiedlerEdgeEigenbranch_derivative, rung := 0, kind := .proven, root := .mathematics,
    title := "simple-Fiedler edge derivative: eigenspace simplicity identifies the normalized branch with the canonical Fiedler vector up to sign, giving lambda'(0)=(f_a-f_b)^2",
    paper := "LMFORMAL-0002; differentiable branch existence remains an explicit frontier" }

def node_finiteStep_positiveIntegrity : NodeMeta :=
  { decl := ``finiteStep_positiveIntegrity, rung := 0, kind := .proven, root := .mathematics,
    title := "scalar finite-step positivity lemma under an explicit remainder budget smaller than lambda_0",
    paper := "LMFORMAL-0002; perturbation bound is a premise, not inferred from first order" }

def node_simpleFiedlerBranch_finiteStep_positiveIntegrity : NodeMeta :=
  { decl := ``simpleFiedlerBranch_finiteStep_positiveIntegrity, rung := 0, kind := .proven, root := .mathematics,
    title := "simple-Fiedler branch remains positive at a finite edge step under an explicit branch-value remainder budget",
    paper := "LMFORMAL-0002; branch and remainder bound are premises, not inferred from first order" }

end FiniteUndirectedLaplacian

end Foundation.Rung0


/-! ### LMFORMAL-0011: repeated-Fiedler edge-gap nonuniqueness

This append-only finite witness closes only the narrow multiplicity limitation named above.
It constructs no differentiable repeated-eigenvalue branch and grants no controller, runtime,
scientific, Living Mind rung, or capability credit.
-/

namespace Foundation.Rung0

noncomputable def equalWeightK3 : Fin 3 → Fin 3 → ℝ :=
  fun i j => if i = j then 0 else 1

noncomputable def repeatedFiedlerV : Fin 3 → ℝ :=
  ![Real.sqrt 2 / 2, -(Real.sqrt 2 / 2), 0]

noncomputable def repeatedFiedlerU : Fin 3 → ℝ :=
  ![Real.sqrt 6 / 6, Real.sqrt 6 / 6, -(Real.sqrt 6 / 3)]

theorem equalWeightK3_laplacian_apply (x : Fin 3 → ℝ) (i : Fin 3) :
    weightedLaplacianApply equalWeightK3 x i = 3 * x i - ∑ j, x j := by
  fin_cases i <;>
    simp [weightedLaplacianApply, equalWeightK3, Fin.sum_univ_three] <;>
    ring

theorem repeatedFiedlerV_eigen :
    IsLaplacianEigenpair equalWeightK3 3 repeatedFiedlerV := by
  intro i
  fin_cases i <;>
    simp [weightedLaplacianApply, equalWeightK3, repeatedFiedlerV, Fin.sum_univ_three] <;>
    ring

theorem repeatedFiedlerU_eigen :
    IsLaplacianEigenpair equalWeightK3 3 repeatedFiedlerU := by
  intro i
  fin_cases i <;>
    simp [weightedLaplacianApply, equalWeightK3, repeatedFiedlerU, Fin.sum_univ_three] <;>
    ring

theorem repeatedFiedlerV_unit :
    (∑ i, (repeatedFiedlerV i) ^ 2) = 1 := by
  have hs : (Real.sqrt 2) ^ 2 = (2 : ℝ) := Real.sq_sqrt (by norm_num)
  simp [repeatedFiedlerV, Fin.sum_univ_three]
  nlinarith

theorem repeatedFiedlerU_unit :
    (∑ i, (repeatedFiedlerU i) ^ 2) = 1 := by
  have hs : (Real.sqrt 6) ^ 2 = (6 : ℝ) := Real.sq_sqrt (by norm_num)
  simp [repeatedFiedlerU, Fin.sum_univ_three]
  nlinarith

theorem repeatedFiedlerV_gap :
    (repeatedFiedlerV 0 - repeatedFiedlerV 1) ^ 2 = 2 := by
  have hs : (Real.sqrt 2) ^ 2 = (2 : ℝ) := Real.sq_sqrt (by norm_num)
  simp [repeatedFiedlerV]

theorem repeatedFiedlerU_gap :
    (repeatedFiedlerU 0 - repeatedFiedlerU 1) ^ 2 = 0 := by
  simp [repeatedFiedlerU]

theorem repeatedFiedlerV_zeroSum : ∑ i, repeatedFiedlerV i = 0 := by
  simp [repeatedFiedlerV, Fin.sum_univ_three]

theorem repeatedFiedlerU_zeroSum : ∑ i, repeatedFiedlerU i = 0 := by
  simp [repeatedFiedlerU, Fin.sum_univ_three]
  ring

theorem equalWeightK3_positive_eigenvalue_eq_three
    {mu : ℝ} {x : Fin 3 → ℝ}
    (heigen : IsLaplacianEigenpair equalWeightK3 mu x)
    (hx : x ≠ 0) (hmu : 0 < mu) : mu = 3 := by
  have hsum : (∑ i, weightedLaplacianApply equalWeightK3 x i) = ∑ i, mu * x i := by
    exact Finset.sum_congr rfl (fun i _ => heigen i)
  have hlhs : (∑ i, weightedLaplacianApply equalWeightK3 x i) = 0 := by
    simp_rw [equalWeightK3_laplacian_apply]
    simp only [Fin.sum_univ_three]
    ring
  have hrhs : (∑ i, mu * x i) = mu * ∑ i, x i := by
    rw [Finset.mul_sum]
  rw [hlhs, hrhs] at hsum
  have hxsum : ∑ i, x i = 0 := by
    exact (mul_eq_zero.mp hsum.symm).resolve_left (ne_of_gt hmu)
  have hex : ∃ i, x i ≠ 0 := by
    by_contra h
    simp only [not_exists, not_not] at h
    apply hx
    funext i
    exact h i
  obtain ⟨i, hi⟩ := hex
  have hiEig := heigen i
  rw [equalWeightK3_laplacian_apply, hxsum] at hiEig
  have hfactor : (3 - mu) * x i = 0 := by linarith
  have : 3 - mu = 0 := (mul_eq_zero.mp hfactor).resolve_right hi
  linarith

theorem repeatedFiedlerU_not_in_span_V :
    ¬ ∃ c : ℝ, repeatedFiedlerU = c • repeatedFiedlerV := by
  rintro ⟨c, hc⟩
  have h2 := congrFun hc (2 : Fin 3)
  simp [repeatedFiedlerU, repeatedFiedlerV] at h2

/-- The one-dimensional eigenspace clause used by
`simpleFiedlerEdgeEigenbranch_derivative` is false for equal-weight K3 at its
repeated Fiedler value. -/
theorem equalWeightK3_not_simple_at_three :
    ¬ (∀ u, IsLaplacianEigenpair equalWeightK3 3 u →
      ∃ c : ℝ, u = c • repeatedFiedlerV) := by
  intro hsimple
  exact repeatedFiedlerU_not_in_span_V (hsimple repeatedFiedlerU repeatedFiedlerU_eigen)

/-- Equal-weight K3 has repeated least-positive eigenvalue 3.  Two explicit
zero-sum unit eigenvectors in that eigenspace assign different squared gaps to
the same edge {0,1}: 2 versus 0.  Hence neither the eigenspace nor the edge
derivative scalar is canonical without a one-dimensional eigenspace/branch
selection premise. -/
theorem equalWeightK3_repeatedFiedler_edgeGap_not_unique :
    IsLaplacianEigenpair equalWeightK3 3 repeatedFiedlerV ∧
    IsLaplacianEigenpair equalWeightK3 3 repeatedFiedlerU ∧
    0 < (3 : ℝ) ∧
    (∀ mu x, IsLaplacianEigenpair equalWeightK3 mu x →
      x ≠ 0 → 0 < mu → (3 : ℝ) ≤ mu) ∧
    (∑ i, repeatedFiedlerV i) = 0 ∧
    (∑ i, (repeatedFiedlerV i) ^ 2) = 1 ∧
    (∑ i, repeatedFiedlerU i) = 0 ∧
    (∑ i, (repeatedFiedlerU i) ^ 2) = 1 ∧
    (repeatedFiedlerV 0 - repeatedFiedlerV 1) ^ 2 = 2 ∧
    (repeatedFiedlerU 0 - repeatedFiedlerU 1) ^ 2 = 0 ∧
    ¬ ∃ d : ℝ,
      (repeatedFiedlerV 0 - repeatedFiedlerV 1) ^ 2 = d ∧
      (repeatedFiedlerU 0 - repeatedFiedlerU 1) ^ 2 = d := by
  refine ⟨repeatedFiedlerV_eigen, repeatedFiedlerU_eigen, by norm_num, ?_,
    repeatedFiedlerV_zeroSum, repeatedFiedlerV_unit,
    repeatedFiedlerU_zeroSum, repeatedFiedlerU_unit,
    repeatedFiedlerV_gap, repeatedFiedlerU_gap, ?_⟩
  · intro mu x he hx hp
    rw [equalWeightK3_positive_eigenvalue_eq_three he hx hp]
  · rintro ⟨d, hdv, hdu⟩
    rw [repeatedFiedlerV_gap] at hdv
    rw [repeatedFiedlerU_gap] at hdu
    linarith

def node_equalWeightK3_repeatedFiedler_edgeGap_not_unique : Foundation.Meta.NodeMeta :=
  { decl := ``equalWeightK3_repeatedFiedler_edgeGap_not_unique,
    rung := 0, kind := .proven, root := .mathematics,
    title := "REPEATED-FIEDLER EDGE-GAP NONUNIQUENESS: equal-weight K3 has least positive eigenvalue 3 with two zero-sum unit eigenvectors whose squared gap on edge {0,1} is respectively 2 and 0; a scalar edge derivative is not canonical without eigendirection selection",
    paper := "LMFORMAL-0011; finite repeated-eigenspace witness only; no branch-existence or controller claim" }

end Foundation.Rung0
