/-
Rung 0 (substrate) — THEORY-FIRST N2 CYCLE SKELETON.

This file isolates the part of the proposed anchored C9(w=2) vehicle that can be
proved before running a continuation experiment.  It proves:

* the uniform winding residual closes to the requested total twist;
* equal incoming/outgoing residuals cancel the local cycle gradient;
* a positive uniform effective weight `J * cos rho`, positive graph weights and
  a positive anchor give a positive-definite grounded Hessian form;
* the principal C9(w=2) strict-index inequality has exactly the four integer
  solutions `q = -1, 0, 1, 2`, and every one has `cos rho_q > 0`;
* a quadratic lower bound on a radius-r boundary implies the advertised lower
  isolation barrier.

HONEST SCOPE: these are the analytic constraint-subsystem implications only.
Nothing here proves that any of the four roots persists after the unconstrained
sites, band channels, or full N1 energy are restored.  Nothing here proves a
decoder margin, basin occupancy, or steerability.  In particular, this file
constructs no concrete `Fin 9` phase vector and proves no critical point of a
concrete nine-edge or full-energy instance.  Those require a separately
certified full-torus continuation and must not be inferred from these nodes.

HONEST STATUS: proven (kernel checked; no `sorry`, no new axiom).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.GroundedLaplacian

namespace Foundation.Rung0
open Foundation.Meta

/-! ### Uniform winding roots -/

/-- Uniform residual on an `n`-cycle with winding index `q` and total twist
`Delta`: `rho_q = (2*pi*q - Delta)/n`. -/
noncomputable def windingResidual (n : ℕ) (q : ℤ) (Delta : ℝ) : ℝ :=
  (2 * Real.pi * (q : ℝ) - Delta) / (n : ℝ)

/-- The uniform winding residual obeys the cycle closure equation.  This is an
algebraic statement; it does not assert that the corresponding point survives
any coupling to degrees of freedom outside the cycle. -/
theorem windingResidual_closure (n : ℕ) (q : ℤ) (Delta : ℝ) (hn : n ≠ 0) :
    (n : ℝ) * windingResidual n q Delta + Delta = 2 * Real.pi * (q : ℝ) := by
  rw [windingResidual]
  have hnR : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hn
  field_simp
  ring

/-- Local equal-weight cycle gradient written in incoming/outgoing residual
coordinates.  Around a directed ring every vertex sees one of each. -/
noncomputable def cycleVertexGradient (J rhoIn rhoOut : ℝ) : ℝ :=
  J * (Real.sin rhoOut - Real.sin rhoIn)

/-- A uniform residual is stationary for the equal-weight constraint cycle:
the incoming and outgoing sine forces cancel at each vertex. -/
@[simp] theorem cycleVertexGradient_uniform (J rho : ℝ) :
    cycleVertexGradient J rho rho = 0 := by
  simp [cycleVertexGradient]

/-! ### Anchored positive-definite Hessian criterion -/

/-- A uniform cycle branch with `J > 0` and `cos rho > 0` has a positive
effective stiffness. -/
theorem uniformEffectiveWeight_pos {J rho : ℝ} (hJ : 0 < J)
    (hrho : 0 < Real.cos rho) : 0 < J * Real.cos rho :=
  mul_pos hJ hrho

/-- Grounded-Hessian specialization for a uniform cycle branch.

`a i j` is a nonnegative adjacency weight on the free cycle coordinates and
`anchor i` is the weight from coordinate `i` to the clamped reference.  The
reachability hypothesis says every free coordinate can reach a positively
anchored coordinate through positive adjacency edges.  Under the strict branch
condition `cos rho > 0`, the resulting uniform effective-weight quadratic form
is positive for every nonzero displacement.

The theorem is deliberately graph-generic: the C9 edge list is data checked by
the certificate, while the analytic implication is kernel-certified here. -/
theorem anchoredUniformCycleHessian_posDef {ι : Type*} [Fintype ι]
    (a : ι → ι → ℝ) (anchor x : ι → ℝ) (J rho : ℝ)
    (ha : ∀ i j, i ≠ j → 0 ≤ a i j)
    (hanchor : ∀ i, 0 ≤ anchor i)
    (hconn : ∀ i, ∃ b,
      Relation.ReflTransGen (fun u v => 0 < a u v) i b ∧ 0 < anchor b)
    (hJ : 0 < J) (hrho : 0 < Real.cos rho) (hx : x ≠ 0) :
    0 < (∑ i, ∑ j, (J * Real.cos rho * a i j) * (x i - x j) ^ 2) +
      ∑ i, (J * Real.cos rho * anchor i) * x i ^ 2 := by
  have heff : 0 < J * Real.cos rho := uniformEffectiveWeight_pos hJ hrho
  apply grounded_quadform_posDef
  · intro i j hij
    exact mul_nonneg heff.le (ha i j hij)
  · intro i
    exact mul_nonneg heff.le (hanchor i)
  · intro i
    obtain ⟨b, hreach, hb⟩ := hconn i
    refine ⟨b, hreach.mono ?_, mul_pos heff hb⟩
    intro u v huv
    exact mul_pos heff huv
  · exact hx

/-! ### Exact C9(w=2) branch skeleton -/

/-- The pinned total twist for w=2 in the five-phase structural alphabet. -/
noncomputable def c9Twist : ℝ := 4 * Real.pi / 5

/-- Uniform residual of winding branch `q` for the nine-variable cycle. -/
noncomputable def c9Residual (q : ℤ) : ℝ := windingResidual 9 q c9Twist

/-- Closed form used by the exact branch calculation. -/
theorem c9Residual_formula (q : ℤ) :
    c9Residual q = ((10 * (q : ℝ) - 4) / 45) * Real.pi := by
  rw [c9Residual, windingResidual, c9Twist]
  ring

/-- Integer form of `|rho_q| < pi/2` for C9(w=2).  Keeping the
transcendental factor out of this predicate makes the branch count decidable by
the kernel; `c9StrictIndex_cos_pos` reconnects it to the physical curvature. -/
def C9StrictIndex (q : ℤ) : Prop :=
  -45 < 2 * (10 * q - 4) ∧ 2 * (10 * q - 4) < 45

/-- Principal-angle representative condition `-pi < rho_q <= pi`, expressed
over integers before multiplying by the positive transcendental constant. -/
def C9PrincipalIndex (q : ℤ) : Prop :=
  -45 < 10 * q - 4 ∧ 10 * q - 4 ≤ 45

/-- The four candidate winding indices, fixed analytically before continuation. -/
def c9StrictBranches : Finset ℤ := {-1, 0, 1, 2}

/-- Exact integer classification of the C9(w=2) strict-index inequality. -/
theorem c9StrictIndex_iff (q : ℤ) :
    C9StrictIndex q ↔ q = -1 ∨ q = 0 ∨ q = 1 ∨ q = 2 := by
  simp only [C9StrictIndex]
  omega

/-- Membership in the disclosed branch list is exactly the strict-index
predicate; there is no candidate-family sweep hidden in the list. -/
theorem mem_c9StrictBranches_iff (q : ℤ) :
    q ∈ c9StrictBranches ↔ C9StrictIndex q := by
  rw [c9StrictIndex_iff]
  simp [c9StrictBranches]

/-- The analytically disclosed C9 branch list contains exactly four indices. -/
theorem c9StrictBranches_card : c9StrictBranches.card = 4 := by
  rfl

/-- Every exact C9 strict index has positive cosine curvature.  Combined with
`anchoredUniformCycleHessian_posDef`, this supplies the constraint-subsystem
strict-Hessian implication once the concrete graph data satisfy anchoring and
reachability. -/
theorem c9StrictIndex_cos_pos (q : ℤ) (hq : C9StrictIndex q) :
    0 < Real.cos (c9Residual q) := by
  apply Real.cos_pos_of_mem_Ioo
  rw [c9Residual_formula]
  have hp : 0 < Real.pi := Real.pi_pos
  have hlZ := hq.1
  have huZ := hq.2
  have hl : (-45 : ℝ) < 2 * (10 * (q : ℝ) - 4) := by exact_mod_cast hlZ
  have hu : 2 * (10 * (q : ℝ) - 4) < (45 : ℝ) := by exact_mod_cast huZ
  have hcoefLo : (-1 / 2 : ℝ) < (10 * (q : ℝ) - 4) / 45 := by
    norm_num at hl ⊢
    linarith
  have hcoefHi : (10 * (q : ℝ) - 4) / 45 < (1 / 2 : ℝ) := by
    norm_num at hu ⊢
    linarith
  constructor
  · have hmul := mul_lt_mul_of_pos_right hcoefLo hp
    nlinarith
  · have hmul := mul_lt_mul_of_pos_right hcoefHi hp
    nlinarith

/-- Cosine is negative when an angle has absolute value strictly between
`pi/2` and `pi`. -/
theorem cos_neg_of_halfPi_lt_abs_of_abs_lt_pi {x : ℝ}
    (hlower : Real.pi / 2 < |x|) (hupper : |x| < Real.pi) :
    Real.cos x < 0 := by
  rw [← Real.cos_abs]
  exact Real.cos_neg_of_pi_div_two_lt_of_lt hlower
    (lt_trans hupper (by linarith [Real.pi_pos]))

/-- On the principal residual representative, positive cosine is *equivalent*
to the exact integer strict-index predicate.  Thus the four counted indices
are all—and only—the positive-curvature uniform C9(w=2) winding branches of
the constraint subsystem. -/
theorem c9Principal_cos_pos_iff (q : ℤ) (hprincipal : C9PrincipalIndex q) :
    0 < Real.cos (c9Residual q) ↔ C9StrictIndex q := by
  constructor
  · intro hcos
    by_contra hstrict
    have hcases : q = -4 ∨ q = -3 ∨ q = -2 ∨ q = 3 ∨ q = 4 := by
      simp only [C9PrincipalIndex] at hprincipal
      simp only [C9StrictIndex] at hstrict
      omega
    have hneg : Real.cos (c9Residual q) < 0 := by
      apply cos_neg_of_halfPi_lt_abs_of_abs_lt_pi
      · rcases hcases with rfl | rfl | rfl | rfl | rfl <;>
          rw [c9Residual_formula] <;>
          norm_num [abs_mul, abs_of_pos Real.pi_pos] <;>
          nlinarith [Real.pi_pos]
      · rcases hcases with rfl | rfl | rfl | rfl | rfl <;>
          rw [c9Residual_formula] <;>
          norm_num [abs_mul, abs_of_pos Real.pi_pos] <;>
          nlinarith [Real.pi_pos]
    linarith
  · exact c9StrictIndex_cos_pos q

/-- Capstone classification: among principal winding representatives, positive
cosine curvature is exactly membership in the four-element disclosed list. -/
theorem c9Principal_cos_pos_iff_mem (q : ℤ) (hprincipal : C9PrincipalIndex q) :
    0 < Real.cos (c9Residual q) ↔ q ∈ c9StrictBranches := by
  rw [c9Principal_cos_pos_iff q hprincipal]
  exact (mem_c9StrictBranches_iff q).symm

/-- Direct C9 constraint-Hessian capstone.  Each member of the four-element
analytic branch list supplies positive uniform effective curvature, so any
nonnegative concrete cycle adjacency that reaches a positive anchor has a
positive-definite grounded quadratic form at that branch.

The graph hypotheses remain explicit data obligations; the conclusion is still
only about the constraint subsystem, not persistence in the full N1 torus. -/
theorem c9ConstraintBranchHessian_posDef {ι : Type*} [Fintype ι]
    (a : ι → ι → ℝ) (anchor x : ι → ℝ) (J : ℝ) (q : ℤ)
    (ha : ∀ i j, i ≠ j → 0 ≤ a i j)
    (hanchor : ∀ i, 0 ≤ anchor i)
    (hconn : ∀ i, ∃ b,
      Relation.ReflTransGen (fun u v => 0 < a u v) i b ∧ 0 < anchor b)
    (hJ : 0 < J) (hq : q ∈ c9StrictBranches) (hx : x ≠ 0) :
    0 < (∑ i, ∑ j, (J * Real.cos (c9Residual q) * a i j) * (x i - x j) ^ 2) +
      ∑ i, (J * Real.cos (c9Residual q) * anchor i) * x i ^ 2 := by
  apply anchoredUniformCycleHessian_posDef a anchor x J (c9Residual q)
      ha hanchor hconn hJ _ hx
  exact c9StrictIndex_cos_pos q ((mem_c9StrictBranches_iff q).mp hq)

/-- The four displayed residuals from the design memo, proved from the formula. -/
theorem c9Residual_neg_one : c9Residual (-1) = (-14 / 45 : ℝ) * Real.pi := by
  rw [c9Residual_formula]
  norm_num

theorem c9Residual_zero : c9Residual 0 = (-4 / 45 : ℝ) * Real.pi := by
  rw [c9Residual_formula]
  norm_num

theorem c9Residual_one : c9Residual 1 = (2 / 15 : ℝ) * Real.pi := by
  rw [c9Residual_formula]
  norm_num

theorem c9Residual_two : c9Residual 2 = (16 / 45 : ℝ) * Real.pi := by
  rw [c9Residual_formula]
  norm_num

/-! ### Exact three-channel replication and the zero-medium coordinate split -/

/-- One scalar C9 strict branch, carrying its proof of membership in the exact
four-element analytic list. -/
abbrev C9ScalarStrictBranch := ↥c9StrictBranches

/-- `B_BAND = 3` copies of the scalar C9 constraint system.  At the
zero-medium endpoint the three constraint channels are independent because the
scaffold adds each constraint once per band coordinate while every torus-medium
edge has zero weight. -/
abbrev C9ReplicatedStrictBranch := Fin 3 → C9ScalarStrictBranch

/-- The complete product of the three scalar strict-branch lists. -/
def c9ReplicatedStrictBranches : Finset C9ReplicatedStrictBranch := Finset.univ

/-- The four synchronized products in which all three replicated channels use
the same winding index. -/
def c9ReplicatedDiagonal : Finset C9ReplicatedStrictBranch :=
  c9ReplicatedStrictBranches.filter (fun qs => ∀ i, qs i = qs 0)

/-- Product branches omitted by an ansatz that forces all three band channels
to carry the same winding index. -/
def c9ReplicatedOffDiagonal : Finset C9ReplicatedStrictBranch :=
  c9ReplicatedStrictBranches \ c9ReplicatedDiagonal

/-- Three independent four-way scalar branch choices give `4^3 = 64` product
branches before any positive-medium continuation is considered. -/
theorem c9ReplicatedStrictBranches_card : c9ReplicatedStrictBranches.card = 64 := by
  decide

/-- Exactly four of the 64 products are diagonal across the three replicated
constraint channels. -/
theorem c9ReplicatedDiagonal_card : c9ReplicatedDiagonal.card = 4 := by
  decide

/-- The synchronized four-branch ansatz omits 60 off-diagonal products at the
zero-medium endpoint.  This is a counting theorem, not a persistence theorem. -/
theorem c9ReplicatedOffDiagonal_card : c9ReplicatedOffDiagonal.card = 60 := by
  decide

/-- Coordinates of the exact `L = 10` torus used by the N2 scaffold. -/
abbrev C9TorusCoordinate := Fin 100

/-- Row of a flattened coordinate under `index = 10 * row + column`. -/
def c9TorusRow (i : C9TorusCoordinate) : ℕ := i.val / 10

/-- Column of a flattened coordinate under `index = 10 * row + column`. -/
def c9TorusColumn (i : C9TorusCoordinate) : ℕ := i.val % 10

/-- The hard-clamped entity band: row zero, columns zero through two. -/
def c9ClampedBandCoordinates : Finset C9TorusCoordinate :=
  Finset.univ.filter (fun i => c9TorusRow i = 0 ∧ c9TorusColumn i < 3)

/-- The nine free C9 variable bands: rows one through nine, columns zero
through two. -/
def c9FreeConstraintBandCoordinates : Finset C9TorusCoordinate :=
  Finset.univ.filter (fun i => 0 < c9TorusRow i ∧ c9TorusColumn i < 3)

/-- Sites outside every width-three variable band.  At zero medium these sites
occur in no nonzero constraint bond. -/
def c9BackgroundCoordinates : Finset C9TorusCoordinate :=
  Finset.univ.filter (fun i => 3 ≤ c9TorusColumn i)

theorem c9TorusCoordinates_card : Fintype.card C9TorusCoordinate = 100 := by
  rfl

theorem c9ClampedBandCoordinates_card : c9ClampedBandCoordinates.card = 3 := by
  decide

theorem c9FreeConstraintBandCoordinates_card :
    c9FreeConstraintBandCoordinates.card = 27 := by
  decide

theorem c9BackgroundCoordinates_card : c9BackgroundCoordinates.card = 70 := by
  decide

/-- The three coordinate classes are pairwise disjoint. -/
theorem c9CoordinatePartition_pairwiseDisjoint :
    Disjoint c9ClampedBandCoordinates c9FreeConstraintBandCoordinates ∧
    Disjoint c9ClampedBandCoordinates c9BackgroundCoordinates ∧
    Disjoint c9FreeConstraintBandCoordinates c9BackgroundCoordinates := by
  decide

/-- The clamped band, free constraint bands, and background cover the exact
10-by-10 coordinate set. -/
theorem c9CoordinatePartition_covers :
    c9ClampedBandCoordinates ∪ c9FreeConstraintBandCoordinates ∪
      c9BackgroundCoordinates = Finset.univ := by
  decide

/-- Exact cardinalities plus disjoint coverage, packaged as the coordinate
partition certificate used by the design gate. -/
theorem c9CoordinatePartition_exact :
    Fintype.card C9TorusCoordinate = 100 ∧
    c9ClampedBandCoordinates.card = 3 ∧
    c9FreeConstraintBandCoordinates.card = 27 ∧
    c9BackgroundCoordinates.card = 70 ∧
    (Disjoint c9ClampedBandCoordinates c9FreeConstraintBandCoordinates ∧
      Disjoint c9ClampedBandCoordinates c9BackgroundCoordinates ∧
      Disjoint c9FreeConstraintBandCoordinates c9BackgroundCoordinates) ∧
    c9ClampedBandCoordinates ∪ c9FreeConstraintBandCoordinates ∪
      c9BackgroundCoordinates = Finset.univ := by
  exact ⟨c9TorusCoordinates_card, c9ClampedBandCoordinates_card,
    c9FreeConstraintBandCoordinates_card, c9BackgroundCoordinates_card,
    c9CoordinatePartition_pairwiseDisjoint, c9CoordinatePartition_covers⟩

/-- Coordinate basis vector used to exhibit a zero column as an actual kernel
direction. -/
def coordinateBasis {ι : Type*} [DecidableEq ι] (b : ι) : ι → ℝ :=
  fun j => if j = b then 1 else 0

theorem coordinateBasis_ne_zero {ι : Type*} [DecidableEq ι] (b : ι) :
    coordinateBasis b ≠ (0 : ι → ℝ) := by
  intro h
  have hb := congrFun h b
  simp [coordinateBasis] at hb

/-- A zero matrix column supplies a nonzero coordinate-basis vector in the
kernel, so the represented linear map is not injective.  This is the generic
conditional Hessian-kernel implication needed at the zero-medium endpoint; the
separate physical obligation is to derive the zero-column premise from the
exact full-energy formula. -/
theorem matrixMulVec_not_injective_of_zeroColumn {ι : Type*}
    [Fintype ι] [DecidableEq ι] (A : Matrix ι ι ℝ) (b : ι)
    (hzero : ∀ i, A i b = 0) : ¬ Function.Injective A.mulVec := by
  have hkernel : A.mulVec (coordinateBasis b) = 0 := by
    funext i
    simp [Matrix.mulVec, dotProduct, coordinateBasis, hzero i]
  intro hinjective
  apply coordinateBasis_ne_zero b
  apply hinjective
  simpa using hkernel

/-- Every background basis direction is killed by any Hessian whose background
columns vanish. -/
theorem c9BackgroundBasis_mem_hessianKernel (A : Matrix C9TorusCoordinate
    C9TorusCoordinate ℝ)
    (hflat : ∀ i b, b ∈ c9BackgroundCoordinates → A i b = 0)
    {b : C9TorusCoordinate} (hb : b ∈ c9BackgroundCoordinates) :
    A.mulVec (coordinateBasis b) = 0 := by
  funext i
  simp [Matrix.mulVec, dotProduct, coordinateBasis, hflat i b hb]

/-- Since the exact partition has a background coordinate, a Hessian that
ignores all 70 background coordinates is singular as a linear map. -/
theorem c9ZeroMediumHessian_not_injective (A : Matrix C9TorusCoordinate
    C9TorusCoordinate ℝ)
    (hflat : ∀ i b, b ∈ c9BackgroundCoordinates → A i b = 0) :
    ¬ Function.Injective A.mulVec := by
  let b : C9TorusCoordinate := ⟨3, by omega⟩
  apply matrixMulVec_not_injective_of_zeroColumn A b
  intro i
  apply hflat i b
  decide

/-! ### Isolation-bound implication -/

/-- Pointwise algebraic implication.  If a validated energy enclosure supplies
the quadratic lower bound at this particular `x`, and `x` is on the radius-`r`
boundary, then its energy gap is at least `m*r^2/2`.

This theorem alone is not an escape-barrier theorem: it neither establishes the
quadratic hypothesis at every boundary point nor proves that a trajectory
crosses the boundary. -/
theorem isolationBarrier_of_quadraticLower {E : Type*} [PseudoMetricSpace E]
    (H : E → ℝ) (x x0 : E) (m r : ℝ)
    (hquad : H x0 + m * dist x x0 ^ 2 / 2 ≤ H x)
    (hradius : dist x x0 = r) :
    m * r ^ 2 / 2 ≤ H x - H x0 := by
  rw [hradius] at hquad
  linarith

/-- Boundary packaging of the pointwise lemma.  A *global* quadratic lower
bound implies the energy inequality at every point on the radius-`r` sphere.
Path-crossing and existence of a validated global enclosure remain separate
obligations. -/
theorem isolationBoundary_of_globalQuadraticLower {E : Type*} [PseudoMetricSpace E]
    (H : E → ℝ) (x0 : E) (m r : ℝ)
    (hquad : ∀ x, H x0 + m * dist x x0 ^ 2 / 2 ≤ H x) :
    ∀ x, dist x x0 = r → m * r ^ 2 / 2 ≤ H x - H x0 := by
  intro x hradius
  exact isolationBarrier_of_quadraticLower H x x0 m r (hquad x) hradius

/-! ### Registry nodes -/

def node_windingResidual_closure : NodeMeta :=
  { decl := ``windingResidual_closure, rung := 0, kind := .proven, root := .mathematics,
    title := "Uniform cycle winding residual closes exactly: n*rho_q + Delta = 2*pi*q",
    paper := "docs/N2_STRICT_MINIMUM_VEHICLE_DESIGN_2026-07-11.md (constraint-subsystem theory only)" }

def node_anchoredUniformCycleHessian_posDef : NodeMeta :=
  { decl := ``anchoredUniformCycleHessian_posDef, rung := 0, kind := .proven, root := .mathematics,
    title := "Anchored uniform-cycle Hessian form is positive definite from positive effective stiffness and positive-edge reachability to ground",
    paper := "docs/N2_STRICT_MINIMUM_VEHICLE_DESIGN_2026-07-11.md; specializes grounded_quadform_posDef" }

def node_c9StrictBranches_card : NodeMeta :=
  { decl := ``c9StrictBranches_card, rung := 0, kind := .proven, root := .mathematics,
    title := "The disclosed C9(w=2) strict-branch list {-1,0,1,2} has cardinality four",
    paper := "docs/N2_STRICT_MINIMUM_VEHICLE_DESIGN_2026-07-11.md (does not prove full-torus persistence)" }

def node_c9ReplicatedStrictBranches_card : NodeMeta :=
  { decl := ``c9ReplicatedStrictBranches_card, rung := 0, kind := .proven, root := .mathematics,
    title := "At zero medium, three independent B_BAND=3 copies of the four scalar C9 strict branches form 4^3 = 64 product branches",
    paper := "docs/N2_C9_REPLICATION_GATE_2026-07-11.md (endpoint count only; no positive-medium persistence)" }

def node_c9ReplicatedDiagonal_card : NodeMeta :=
  { decl := ``c9ReplicatedDiagonal_card, rung := 0, kind := .proven, root := .mathematics,
    title := "Only four of the 64 zero-medium replicated C9 products are diagonal across all three band channels",
    paper := "docs/N2_C9_REPLICATION_GATE_2026-07-11.md (diagonal ansatz count only)" }

def node_c9ReplicatedOffDiagonal_card : NodeMeta :=
  { decl := ``c9ReplicatedOffDiagonal_card, rung := 0, kind := .proven, root := .mathematics,
    title := "The zero-medium replicated C9 branch product contains 60 off-diagonal channel assignments omitted by the synchronized ansatz",
    paper := "docs/N2_C9_REPLICATION_GATE_2026-07-11.md (counting obstruction; no survival claim)" }

def node_c9CoordinatePartition_exact : NodeMeta :=
  { decl := ``c9CoordinatePartition_exact, rung := 0, kind := .proven, root := .mathematics,
    title := "The exact L=10 scaffold partitions 100 sites into 3 clamped-band, 27 free constraint-band, and 70 background coordinates with disjoint full coverage",
    paper := "docs/N2_C9_REPLICATION_GATE_2026-07-11.md (source-faithful site-map partition)" }

def node_c9ZeroMediumHessian_not_injective : NodeMeta :=
  { decl := ``c9ZeroMediumHessian_not_injective, rung := 0, kind := .proven, root := .mathematics,
    title := "A Hessian whose columns vanish on the 70 C9 background coordinates is non-injective; deriving those zero columns from a production energy remains a separate obligation",
    paper := "docs/N2_C9_REPLICATION_GATE_2026-07-11.md (conditional zero-medium no-go only)" }

def node_c9BackgroundBasis_mem_hessianKernel : NodeMeta :=
  { decl := ``c9BackgroundBasis_mem_hessianKernel, rung := 0, kind := .proven, root := .mathematics,
    title := "Each C9 background coordinate basis vector lies in the kernel under the explicit premise that all background Hessian columns vanish",
    paper := "docs/N2_C9_REPLICATION_GATE_2026-07-11.md (conditional kernel witness; concrete energy premise remains open)" }

def node_c9Principal_cos_pos_iff_mem : NodeMeta :=
  { decl := ``c9Principal_cos_pos_iff_mem, rung := 0, kind := .proven, root := .mathematics,
    title := "On the principal representative, C9(w=2) has positive cosine curvature iff q is in the disclosed list {-1,0,1,2}",
    paper := "docs/N2_STRICT_MINIMUM_VEHICLE_DESIGN_2026-07-11.md (analytic constraint subsystem only)" }

def node_c9ConstraintBranchHessian_posDef : NodeMeta :=
  { decl := ``c9ConstraintBranchHessian_posDef, rung := 0, kind := .proven, root := .mathematics,
    title := "Every disclosed C9(w=2) analytic residual has a positive-definite generic grounded form under explicit graph hypotheses; no concrete Fin 9 critical point is constructed",
    paper := "docs/N2_STRICT_MINIMUM_VEHICLE_DESIGN_2026-07-11.md (constraint skeleton only; no concrete C9/full-N1 root)" }

def node_c9StrictIndex_cos_pos : NodeMeta :=
  { decl := ``c9StrictIndex_cos_pos, rung := 0, kind := .proven, root := .mathematics,
    title := "Each of the four C9(w=2) strict indices has positive cosine curvature in the constraint subsystem",
    paper := "docs/N2_STRICT_MINIMUM_VEHICLE_DESIGN_2026-07-11.md (analytic constraint branch only)" }

def node_isolationBarrier_of_quadraticLower : NodeMeta :=
  { decl := ``isolationBoundary_of_globalQuadraticLower, rung := 0, kind := .proven, root := .mathematics,
    title := "A global quadratic energy lower bound implies gap at least m*r^2/2 at every radius-r boundary point (no path-crossing theorem)",
    paper := "docs/N2_STRICT_MINIMUM_VEHICLE_DESIGN_2026-07-11.md (global enclosure and path crossing remain separate obligations)" }

end Foundation.Rung0
