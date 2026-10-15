/-
Rung 0 — finite hierarchical branching, contraction depth, bounded traversal, and
top-one stability for NPD-Fold.

This file contains only combinatorial and score-perturbation statements.  In particular,
it does not turn a hierarchy into a latency claim.  Minimum branching gives a lower bound
on the number of full-depth leaves; maximum branching gives the opposite bound.  A depth
upper bound needs the separate contraction premise stated below.  Likewise, winner
preservation needs either twice a pointwise score-error bound or one pairwise-difference
error bound.
-/
import Foundation.Rung0_Substrate.NestedDepth
import Foundation.Rung0_Substrate.TopOneMarginStability
import Foundation.Rung0_Substrate.ApproximateLockedQuotient

namespace Foundation.Rung0

open scoped BigOperators
open Foundation.Meta

/-! ## Full-depth finite rooted hierarchies -/

/-- A finite rooted hierarchy presented by total parent maps between consecutive levels.

Every child is covered because `parent level` is total.  Its fibers are disjoint because a
function assigns each child to exactly one parent.  `root_card` says that level zero has one
root.  Branching hypotheses are deliberately not structure fields: they are supplied only to
the theorems that need them.  The `depth` parameter records the intended last level, while the
carrier family is total on naturals to avoid irrelevant dependent-index casts. -/
structure FiniteRootedHierarchy (depth : ℕ) where
  Node : ℕ → Type*
  fintypeNode : ∀ level, Fintype (Node level)
  decEqNode : ∀ level, DecidableEq (Node level)
  parent : ∀ level, Node (level + 1) → Node level
  root_card : @Fintype.card (Node 0) (fintypeNode 0) = 1

namespace FiniteRootedHierarchy

variable {depth : ℕ} (hierarchy : FiniteRootedHierarchy depth)

/-- Number of nodes at one hierarchy level. -/
def levelCard (level : ℕ) : ℕ :=
  @Fintype.card (hierarchy.Node level) (hierarchy.fintypeNode level)

/-- Number of children in the fiber of one parent. -/
def branchCount (level : ℕ) (p : hierarchy.Node level) : ℕ := by
  letI := hierarchy.fintypeNode (level + 1)
  letI := hierarchy.decEqNode level
  exact Fintype.card { child : hierarchy.Node (level + 1) // hierarchy.parent level child = p }

/-- Sum of all parent-fiber cardinalities at one level. -/
def branchSum (level : ℕ) : ℕ := by
  letI := hierarchy.fintypeNode level
  exact ∑ p, hierarchy.branchCount level p

/-- Coverage is explicit: every child inhabits the fiber of its parent. -/
theorem child_covered (level : ℕ) (child : hierarchy.Node (level + 1)) :
    ∃ p, hierarchy.parent level child = p :=
  ⟨hierarchy.parent level child, rfl⟩

/-- Parent fibers are disjoint: membership of one child in two fibers identifies the parents. -/
theorem child_fibers_disjoint (level : ℕ) {p q : hierarchy.Node level}
    {child : hierarchy.Node (level + 1)}
    (hp : hierarchy.parent level child = p) (hq : hierarchy.parent level child = q) :
    p = q := by
  rw [← hp, ← hq]

/-- Consecutive-level cardinality is the sum of the parent-fiber cardinalities.  This is the
finite coverage/disjointness identity on which both branching directions rest. -/
theorem levelCard_succ_eq_sum_branchCount (level : ℕ) :
    hierarchy.levelCard (level + 1) = hierarchy.branchSum level := by
  classical
  letI := hierarchy.fintypeNode level
  letI := hierarchy.fintypeNode (level + 1)
  letI := hierarchy.decEqNode level
  let fiberCarrier :=
    Σ p : hierarchy.Node level,
      { child : hierarchy.Node (level + 1) // hierarchy.parent level child = p }
  let fibersEquiv : fiberCarrier ≃ hierarchy.Node (level + 1) :=
    { toFun := fun z ↦ z.2.1
      invFun := fun child ↦ ⟨hierarchy.parent level child, ⟨child, rfl⟩⟩
      left_inv := by
        rintro ⟨p, child, hchild⟩
        simp only
        subst p
        rfl
      right_inv := fun child ↦ rfl }
  unfold branchSum
  change Fintype.card (hierarchy.Node (level + 1)) =
    ∑ p, Fintype.card { child : hierarchy.Node (level + 1) // hierarchy.parent level child = p }
  rw [← Fintype.card_sigma]
  exact (Fintype.card_congr fibersEquiv).symm

/-- Minimum branching points in the lower-bound direction: at a full level, at least
`cMin` children per parent implies at least `cMin * parent-count` children. -/
theorem minBranching_level_step (level cMin : ℕ)
    (hmin : ∀ p : hierarchy.Node level, cMin ≤ hierarchy.branchCount level p) :
    cMin * hierarchy.levelCard level ≤ hierarchy.levelCard (level + 1) := by
  classical
  letI := hierarchy.fintypeNode level
  rw [hierarchy.levelCard_succ_eq_sum_branchCount level]
  unfold branchSum
  calc
    cMin * hierarchy.levelCard level = ∑ _p : hierarchy.Node level, cMin := by
      simp [levelCard, Nat.mul_comm]
    _ ≤ ∑ p : hierarchy.Node level, hierarchy.branchCount level p := by
      exact Finset.sum_le_sum fun p _ ↦ hmin p

/-- Maximum branching points in the upper-bound direction: at most `cMax` children per
parent implies at most `cMax * parent-count` children. -/
theorem maxBranching_level_step (level cMax : ℕ)
    (hmax : ∀ p : hierarchy.Node level, hierarchy.branchCount level p ≤ cMax) :
    hierarchy.levelCard (level + 1) ≤ cMax * hierarchy.levelCard level := by
  classical
  letI := hierarchy.fintypeNode level
  rw [hierarchy.levelCard_succ_eq_sum_branchCount level]
  unfold branchSum
  calc
    (∑ p : hierarchy.Node level, hierarchy.branchCount level p) ≤
        ∑ _p : hierarchy.Node level, cMax := by
      exact Finset.sum_le_sum fun p _ ↦ hmax p
    _ = cMax * hierarchy.levelCard level := by
      simp [levelCard, Nat.mul_comm]

end FiniteRootedHierarchy

/-! ## Correct branching directions and the power/logarithmic depth characterization -/

/-- Iterating a lower multiplicative level bound gives the corresponding power lower bound. -/
theorem pow_mul_le_of_min_level_growth (size : ℕ → ℕ) (c depth : ℕ)
    (hstep : ∀ level < depth, c * size level ≤ size (level + 1)) :
    c ^ depth * size 0 ≤ size depth := by
  induction depth generalizing size with
  | zero => simp
  | succ d ih =>
      have hprefix : ∀ level < d, c * size level ≤ size (level + 1) :=
        fun level hlevel ↦ hstep level (lt_trans hlevel (Nat.lt_succ_self d))
      have hind := ih size hprefix
      calc
        c ^ (d + 1) * size 0 = c * (c ^ d * size 0) := by
          simp [pow_succ, Nat.mul_assoc, Nat.mul_comm]
        _ ≤ c * size d := Nat.mul_le_mul_left c hind
        _ ≤ size (d + 1) := hstep d (Nat.lt_succ_self d)

/-- Iterating an upper multiplicative level bound gives the corresponding power upper bound. -/
theorem level_size_le_pow_mul_of_max_growth (size : ℕ → ℕ) (c depth : ℕ)
    (hstep : ∀ level < depth, size (level + 1) ≤ c * size level) :
    size depth ≤ c ^ depth * size 0 := by
  induction depth generalizing size with
  | zero => simp
  | succ d ih =>
      have hprefix : ∀ level < d, size (level + 1) ≤ c * size level :=
        fun level hlevel ↦ hstep level (lt_trans hlevel (Nat.lt_succ_self d))
      have hind := ih size hprefix
      calc
        size (d + 1) ≤ c * size d := hstep d (Nat.lt_succ_self d)
        _ ≤ c * (c ^ d * size 0) := Nat.mul_le_mul_left c hind
        _ = c ^ (d + 1) * size 0 := by
          simp [pow_succ, Nat.mul_assoc, Nat.mul_comm]

/-- Full-depth minimum branching gives a lower leaf bound.  The full-depth hypothesis is
essential: an early leaf would not contribute `cMin` descendants at every later level. -/
theorem minBranching_pow_le_leafCount {depth : ℕ}
    (hierarchy : FiniteRootedHierarchy depth) (cMin : ℕ)
    (hmin : ∀ level < depth, ∀ p : hierarchy.Node level,
      cMin ≤ hierarchy.branchCount level p) :
    cMin ^ depth ≤ hierarchy.levelCard depth := by
  have hstep : ∀ level < depth,
      cMin * hierarchy.levelCard level ≤ hierarchy.levelCard (level + 1) :=
    fun level hlevel ↦ hierarchy.minBranching_level_step level cMin (hmin level hlevel)
  have hpow := pow_mul_le_of_min_level_growth hierarchy.levelCard cMin depth hstep
  simpa [FiniteRootedHierarchy.levelCard, hierarchy.root_card] using hpow

/-- Full-depth maximum branching gives an upper leaf bound. -/
theorem leafCount_le_maxBranching_pow {depth : ℕ}
    (hierarchy : FiniteRootedHierarchy depth) (cMax : ℕ)
    (hmax : ∀ level < depth, ∀ p : hierarchy.Node level,
      hierarchy.branchCount level p ≤ cMax) :
    hierarchy.levelCard depth ≤ cMax ^ depth := by
  have hstep : ∀ level < depth,
      hierarchy.levelCard (level + 1) ≤ cMax * hierarchy.levelCard level :=
    fun level hlevel ↦ hierarchy.maxBranching_level_step level cMax (hmax level hlevel)
  have hpow := level_size_le_pow_mul_of_max_growth hierarchy.levelCard cMax depth hstep
  simpa [FiniteRootedHierarchy.levelCard, hierarchy.root_card] using hpow

/-- With both full-depth branching bounds, leaf count lies between the two exponential
envelopes.  This is the precise finite sandwich behind the informal `Theta(log leaves)`
depth statement; it does not claim balancedness for an arbitrary NPD hierarchy. -/
theorem balanced_leafCount_sandwich {depth : ℕ}
    (hierarchy : FiniteRootedHierarchy depth) (cMin cMax : ℕ)
    (hmin : ∀ level < depth, ∀ p : hierarchy.Node level,
      cMin ≤ hierarchy.branchCount level p)
    (hmax : ∀ level < depth, ∀ p : hierarchy.Node level,
      hierarchy.branchCount level p ≤ cMax) :
    cMin ^ depth ≤ hierarchy.levelCard depth ∧
      hierarchy.levelCard depth ≤ cMax ^ depth :=
  ⟨minBranching_pow_le_leafCount hierarchy cMin hmin,
    leafCount_le_maxBranching_pow hierarchy cMax hmax⟩

/-- The balanced power sandwich rewritten as the corrected logarithmic depth sandwich.
Maximum branching supplies the *lower* depth bound via ceiling-log; minimum full-depth
branching supplies the *upper* depth bound via floor-log. -/
theorem balanced_depth_log_sandwich {depth : ℕ}
    (hierarchy : FiniteRootedHierarchy depth) (cMin cMax : ℕ)
    (hcMin : 1 < cMin) (hcMax : 1 < cMax)
    (hmin : ∀ level < depth, ∀ p : hierarchy.Node level,
      cMin ≤ hierarchy.branchCount level p)
    (hmax : ∀ level < depth, ∀ p : hierarchy.Node level,
      hierarchy.branchCount level p ≤ cMax) :
    Nat.clog cMax (hierarchy.levelCard depth) ≤ depth ∧
      depth ≤ Nat.log cMin (hierarchy.levelCard depth) := by
  constructor
  · exact (Nat.clog_le_iff_le_pow hcMax).2
      (leafCount_le_maxBranching_pow hierarchy cMax hmax)
  · exact Nat.le_log_of_pow_le hcMin
      (minBranching_pow_le_leafCount hierarchy cMin hmin)

/-- A genuine geometric contraction of active layer sizes.  This deliberately uses the strong,
rounding-free condition `c * next ≤ current`; a weaker `next ≤ ceil(current / c)` needs its own
integer-rounding recurrence and is not silently substituted here. -/
def GeometricContraction (size : ℕ → ℕ) (c depth : ℕ) : Prop :=
  ∀ level < depth, c * size (level + 1) ≤ size level

/-- Repeated contraction gives the exact power inequality `c^depth * terminal ≤ initial`. -/
theorem contraction_power_bound (size : ℕ → ℕ) (c depth : ℕ)
    (hcontract : GeometricContraction size c depth) :
    c ^ depth * size depth ≤ size 0 := by
  induction depth generalizing size with
  | zero => simp
  | succ d ih =>
      let tail : ℕ → ℕ := fun level ↦ size (level + 1)
      have htail : GeometricContraction tail c d := by
        intro level hlevel
        exact hcontract (level + 1) (by omega)
      have hind := ih tail htail
      have hfirst := hcontract 0 (Nat.zero_lt_succ d)
      calc
        c ^ (d + 1) * size (d + 1) = c * (c ^ d * tail d) := by
          simp [tail, pow_succ, Nat.mul_assoc, Nat.mul_comm]
        _ ≤ c * tail 0 := Nat.mul_le_mul_left c hind
        _ = c * size 1 := rfl
        _ ≤ size 0 := hfirst

/-- If the terminal layer is nonempty, contraction bounds depth logarithmically in the explicit
power sense `c^depth ≤ initial-size`.  The premise `1 < c` records that this power envelope is
actually logarithmic; it is not needed by the elementary inequality itself. -/
theorem contraction_depth_logarithmic (size : ℕ → ℕ) (c depth : ℕ)
    (_hc : 1 < c) (hterminal : 0 < size depth)
    (hcontract : GeometricContraction size c depth) :
    c ^ depth ≤ size 0 := by
  have hpower := contraction_power_bound size c depth hcontract
  calc
    c ^ depth = c ^ depth * 1 := by simp
    _ ≤ c ^ depth * size depth := Nat.mul_le_mul_left _ hterminal
    _ ≤ size 0 := hpower

/-- The standard natural-log form of `contraction_depth_logarithmic`: under base `c > 1`,
the number of nonempty contraction levels is at most `Nat.log c (initial-size)`. -/
theorem contraction_depth_le_log (size : ℕ → ℕ) (c depth : ℕ)
    (hc : 1 < c) (hterminal : 0 < size depth)
    (hcontract : GeometricContraction size c depth) :
    depth ≤ Nat.log c (size 0) :=
  Nat.le_log_of_pow_le hc
    (contraction_depth_logarithmic size c depth hc hterminal hcontract)

/-! ## Bounded top-down traversal work -/

/-- Total number of candidates scored across `depth` hierarchy levels. -/
def traversalScoreWork (candidatesScored : ℕ → ℕ) (depth : ℕ) : ℕ :=
  ∑ level ∈ Finset.range depth, candidatesScored level

/-- Scoring at most `branching` candidates at each of `depth` levels costs at most
`branching * depth`.  Root/leaf work is not hidden in this count. -/
theorem traversalScoreWork_le (candidatesScored : ℕ → ℕ) (branching depth : ℕ)
    (hbounded : ∀ level < depth, candidatesScored level ≤ branching) :
    traversalScoreWork candidatesScored depth ≤ branching * depth := by
  unfold traversalScoreWork
  calc
    (∑ level ∈ Finset.range depth, candidatesScored level) ≤
        ∑ _level ∈ Finset.range depth, branching := by
      exact Finset.sum_le_sum fun level hlevel ↦ hbounded level (Finset.mem_range.mp hlevel)
    _ = branching * depth := by simp [Nat.mul_comm]

/-- The same bound with explicit, separately accounted root/leaf work. -/
theorem traversalWork_with_endpoints_le (candidatesScored : ℕ → ℕ)
    (branching depth endpointWork : ℕ)
    (hbounded : ∀ level < depth, candidatesScored level ≤ branching) :
    endpointWork + traversalScoreWork candidatesScored depth ≤
      endpointWork + branching * depth :=
  Nat.add_le_add_left (traversalScoreWork_le candidatesScored branching depth hbounded) _

/-- Combined combinatorial query certificate: bounded branching controls traversal work, while
genuine contraction and a nonempty terminal layer separately certify the logarithmic power bound
on depth.  No hardware latency or model-weight cost is represented. -/
theorem boundedTraversal_with_contraction (size candidatesScored : ℕ → ℕ)
    (contraction branching depth endpointWork : ℕ)
    (hcontraction : 1 < contraction)
    (hterminal : 0 < size depth)
    (hcontract : GeometricContraction size contraction depth)
    (hbounded : ∀ level < depth, candidatesScored level ≤ branching) :
    endpointWork + traversalScoreWork candidatesScored depth ≤
        endpointWork + branching * depth ∧
      contraction ^ depth ≤ size 0 :=
  ⟨traversalWork_with_endpoints_le candidatesScored branching depth endpointWork hbounded,
    contraction_depth_logarithmic size contraction depth hcontraction hterminal hcontract⟩

/-- The combined query certificate with the logarithm made syntactic: score work remains
`branching * depth`, and contraction proves `depth ≤ log_contraction(initial-size)`. -/
theorem boundedTraversal_with_logDepth (size candidatesScored : ℕ → ℕ)
    (contraction branching depth endpointWork : ℕ)
    (hcontraction : 1 < contraction)
    (hterminal : 0 < size depth)
    (hcontract : GeometricContraction size contraction depth)
    (hbounded : ∀ level < depth, candidatesScored level ≤ branching) :
    endpointWork + traversalScoreWork candidatesScored depth ≤
        endpointWork + branching * Nat.log contraction (size 0) := by
  have hwork :=
    traversalWork_with_endpoints_le candidatesScored branching depth endpointWork hbounded
  have hdepth :=
    contraction_depth_le_log size contraction depth hcontraction hterminal hcontract
  exact hwork.trans (Nat.add_le_add_left (Nat.mul_le_mul_left branching hdepth) endpointWork)

/-! ## Query-winner stability -/

variable {candidate : Type*}

/-! ### A derived multilevel directed-quotient score process -/

/-- A real-valued score map with its genuine global Lipschitz witness. -/
structure RealLipschitzScore where
  toFun : ℝ → ℝ
  constant : ℝ
  constant_nonneg : 0 ≤ constant
  lipschitz : ∀ x y, |toFun x - toFun y| ≤ constant * |x - y|

/-- Applying a Lipschitz score to a concrete quotient step preserves its
derived aggregate error, with the score constant visible. -/
theorem RealLipschitzScore.local_score_error
    (score : RealLipschitzScore) (step : DirectedAggregateQuotientStep) :
    |score.toFun step.coarseAggregate - score.toFun step.childAggregate| ≤
      score.constant * step.localErrorBound := by
  have haggregate : |step.coarseAggregate - step.childAggregate| ≤
      step.localErrorBound := by
    simpa [abs_sub_comm] using step.local_aggregate_error
  exact (score.lipschitz step.coarseAggregate step.childAggregate).trans
    (mul_le_mul_of_nonneg_left haggregate score.constant_nonneg)

/-- A scalar observable chain built from populated finite quotient steps.
`output_matches` and `input_matches` are an explicit supplied compatibility
boundary making one scalar output the next scalar input; they are not claimed
to construct the full next mass/coupling/phase state.  That stronger state
compatibility lives separately in `NPDDirectedGeometricProcess`.  No local
score-error conclusion is stored. -/
structure DirectedAggregateFoldChain (depth : ℕ) where
  step : ℕ → DirectedAggregateQuotientStep
  score : RealLipschitzScore
  observable : ℕ → ℝ
  input_matches : ∀ level < depth,
    observable level = (step level).childAggregate
  output_matches : ∀ level < depth,
    observable (level + 1) = (step level).coarseAggregate

/-- Explicit cross-level state compatibility: a produced coarse observable is
the next populated quotient step's child observable. -/
theorem DirectedAggregateFoldChain.output_eq_next_input
    {depth : ℕ} (chain : DirectedAggregateFoldChain depth)
    (level : ℕ) (hnext : level + 1 < depth) :
    (chain.step level).coarseAggregate =
      (chain.step (level + 1)).childAggregate := by
  rw [← chain.output_matches level (by omega),
    chain.input_matches (level + 1) hnext]

/-- Signed score change contributed by one populated quotient step. -/
noncomputable def DirectedAggregateFoldChain.scoreDelta
    {depth : ℕ} (chain : DirectedAggregateFoldChain depth) (level : ℕ) : ℝ :=
  chain.score.toFun (chain.observable (level + 1)) -
    chain.score.toFun (chain.observable level)

/-- The computed score-error allowance at one step. -/
noncomputable def DirectedAggregateFoldChain.localScoreBound
    {depth : ℕ} (chain : DirectedAggregateFoldChain depth) (level : ℕ) : ℝ :=
  chain.score.constant * (chain.step level).localErrorBound

theorem DirectedAggregateFoldChain.localScoreBound_nonneg
    {depth : ℕ} (chain : DirectedAggregateFoldChain depth) (level : ℕ) :
    0 ≤ chain.localScoreBound level :=
  mul_nonneg chain.score.constant_nonneg
    (chain.step level).localErrorBound_nonneg

/-- Each chain transition is bounded by the actual quotient theorem followed
by the genuine Lipschitz score bridge. -/
theorem DirectedAggregateFoldChain.abs_scoreDelta_le
    {depth : ℕ} (chain : DirectedAggregateFoldChain depth)
    (level : ℕ) (hlevel : level < depth) :
    |chain.scoreDelta level| ≤ chain.localScoreBound level := by
  unfold scoreDelta localScoreBound
  rw [chain.output_matches level hlevel, chain.input_matches level hlevel]
  exact chain.score.local_score_error (chain.step level)

/-- Candidate-indexed quotient chains.  Exact and folded scores below are not
free labels: they are the common Lipschitz score applied to the first and last
observable of each chain. -/
structure CandidateDirectedFoldProcess (candidate : Type*) (depth : ℕ) where
  chain : candidate → DirectedAggregateFoldChain depth

noncomputable def CandidateDirectedFoldProcess.exactScore
    {depth : ℕ} (process : CandidateDirectedFoldProcess candidate depth)
    (c : candidate) : ℝ :=
  (process.chain c).score.toFun ((process.chain c).observable 0)

noncomputable def CandidateDirectedFoldProcess.foldedScore
    {depth : ℕ} (process : CandidateDirectedFoldProcess candidate depth)
    (c : candidate) : ℝ :=
  (process.chain c).score.toFun ((process.chain c).observable depth)

/-- Score after the first `level` populated quotient transitions. -/
noncomputable def CandidateDirectedFoldProcess.scoreAt
    {depth : ℕ} (process : CandidateDirectedFoldProcess candidate depth)
    (level : ℕ) (c : candidate) : ℝ :=
  process.exactScore c +
    ∑ l ∈ Finset.range (min level depth), (process.chain c).scoreDelta l

/-- Because one score map is used throughout a chain, the signed local changes
telescope to the actual score at the selected observable. -/
theorem CandidateDirectedFoldProcess.scoreAt_eq_observableScore
    {depth : ℕ} (process : CandidateDirectedFoldProcess candidate depth)
    (level : ℕ) (c : candidate) :
    process.scoreAt level c =
      (process.chain c).score.toFun
        ((process.chain c).observable (min level depth)) := by
  unfold scoreAt exactScore DirectedAggregateFoldChain.scoreDelta
  let f : ℕ → ℝ := fun l ↦
    (process.chain c).score.toFun ((process.chain c).observable l)
  have htel := Finset.sum_range_sub f (min level depth)
  change f 0 + (∑ l ∈ Finset.range (min level depth), (f (l + 1) - f l)) =
    f (min level depth)
  rw [htel]
  ring

theorem CandidateDirectedFoldProcess.scoreAt_depth_eq_foldedScore
    {depth : ℕ} (process : CandidateDirectedFoldProcess candidate depth) :
    process.scoreAt depth = process.foldedScore := by
  funext c
  rw [process.scoreAt_eq_observableScore depth c]
  simp [foldedScore]

/-- A uniform local allowance obtained mechanically by summing all candidate
bounds at a level. -/
noncomputable def CandidateDirectedFoldProcess.uniformLocalError
    [Fintype candidate] {depth : ℕ}
    (process : CandidateDirectedFoldProcess candidate depth) (level : ℕ) : ℝ :=
  ∑ c, (process.chain c).localScoreBound level

theorem CandidateDirectedFoldProcess.uniformLocalError_nonneg
    [Fintype candidate] {depth : ℕ}
    (process : CandidateDirectedFoldProcess candidate depth) (level : ℕ) :
    0 ≤ process.uniformLocalError level := by
  classical
  exact Finset.sum_nonneg fun c _ ↦ (process.chain c).localScoreBound_nonneg level

/-- The actual quotient/Lipschitz theorem yields the one-step score recurrence;
the recurrence is not a structure field. -/
theorem CandidateDirectedFoldProcess.scoreAt_step_error
    [Fintype candidate] {depth : ℕ}
    (process : CandidateDirectedFoldProcess candidate depth)
    (level : ℕ) (hlevel : level < depth) (c : candidate) :
    |process.scoreAt (level + 1) c - process.exactScore c| ≤
      |process.scoreAt level c - process.exactScore c| +
        process.uniformLocalError level := by
  classical
  have hlocal : |(process.chain c).scoreDelta level| ≤
      process.uniformLocalError level :=
    ((process.chain c).abs_scoreDelta_le level hlevel).trans
      (Finset.single_le_sum
        (fun d _ ↦ (process.chain d).localScoreBound_nonneg level)
        (Finset.mem_univ c))
  have hle : level ≤ depth := Nat.le_of_lt hlevel
  have hsucc : level + 1 ≤ depth := hlevel
  simp only [scoreAt, Nat.min_eq_left hle, Nat.min_eq_left hsucc,
    Finset.sum_range_succ]
  calc
    |process.exactScore c +
          ((∑ l ∈ Finset.range level, (process.chain c).scoreDelta l) +
            (process.chain c).scoreDelta level) - process.exactScore c| =
        |(process.exactScore c +
            ∑ l ∈ Finset.range level, (process.chain c).scoreDelta l -
            process.exactScore c) + (process.chain c).scoreDelta level| := by
          (congr 1; ring)
    _ ≤ |process.exactScore c +
            ∑ l ∈ Finset.range level, (process.chain c).scoreDelta l -
            process.exactScore c| +
          |(process.chain c).scoreDelta level| := abs_add_le _ _
    _ ≤ |process.exactScore c +
            ∑ l ∈ Finset.range level, (process.chain c).scoreDelta l -
            process.exactScore c| + process.uniformLocalError level :=
      add_le_add (le_refl _) hlocal

/-- The accumulated envelope is derived from the populated step recurrence. -/
theorem CandidateDirectedFoldProcess.pointwise_error_le_envelope
    [Fintype candidate] {depth : ℕ}
    (process : CandidateDirectedFoldProcess candidate depth) (c : candidate) :
    |process.scoreAt depth c - process.exactScore c| ≤
      foldErrorEnvelope (fun _ ↦ 1) process.uniformLocalError 0 depth := by
  apply foldError_le_envelope
    (fun level ↦ |process.scoreAt level c - process.exactScore c|)
    (fun _ ↦ 1) process.uniformLocalError 0
  · intro; positivity
  · simp [scoreAt]
  · intro level
    by_cases hlevel : level < depth
    · simpa using process.scoreAt_step_error level hlevel c
    · have hdepth : depth ≤ level := Nat.le_of_not_gt hlevel
      have hdepth_succ : depth ≤ level + 1 := hdepth.trans (Nat.le_succ level)
      have hnonneg := process.uniformLocalError_nonneg level
      simp only [scoreAt, Nat.min_eq_right hdepth,
        Nat.min_eq_right hdepth_succ, one_mul]
      exact le_add_of_nonneg_right hnonneg

/-- The final score perturbation consumed by winner stability is a theorem
derived from the concrete quotient steps and score maps. -/
theorem CandidateDirectedFoldProcess.uniformScorePerturbation
    [Fintype candidate] {depth : ℕ}
    (process : CandidateDirectedFoldProcess candidate depth) :
    UniformScorePerturbation process.exactScore process.foldedScore
      (foldErrorEnvelope (fun _ ↦ 1) process.uniformLocalError 0 depth) := by
  intro c
  rw [← process.scoreAt_depth_eq_foldedScore]
  simpa [abs_sub_comm] using process.pointwise_error_le_envelope c

theorem topOne_stable_of_candidateDirectedFoldProcess [Fintype candidate]
    {depth : ℕ} (process : CandidateDirectedFoldProcess candidate depth)
    (winner : candidate)
    (hmargin : HasWinnerMargin process.exactScore winner
      (foldErrorEnvelope (fun _ ↦ 1) process.uniformLocalError 0 depth)) :
    IsStrictTopOne process.foldedScore winner :=
  topOne_stable_of_winnerMargin process.exactScore process.foldedScore
    winner (foldErrorEnvelope (fun _ ↦ 1) process.uniformLocalError 0 depth)
    hmargin process.uniformScorePerturbation

/-- Uniform error on pairwise score differences.  Unlike a pointwise error bound, this error is
paid once in the winner margin rather than twice. -/
def PairwiseScorePerturbation (score foldedScore : candidate → ℝ) (error : ℝ) : Prop :=
  ∀ i j, |(foldedScore i - foldedScore j) - (score i - score j)| ≤ error

/-- Exact winner margin calibrated to a pairwise-difference error bound. -/
def HasPairwiseWinnerMargin (score : candidate → ℝ) (winner : candidate) (error : ℝ) : Prop :=
  0 ≤ error ∧ ∀ j, j ≠ winner → score j + error < score winner

/-- A nonnegative pairwise-error margin in particular certifies the exact strict winner. -/
theorem hasPairwiseWinnerMargin_strict
    (score : candidate → ℝ) (winner : candidate) (error : ℝ)
    (hmargin : HasPairwiseWinnerMargin score winner error) :
    IsStrictTopOne score winner := by
  intro j hj
  have hgap := hmargin.2 j hj
  linarith [hmargin.1]

/-- A pairwise score-difference error bound `error` preserves a winner whose exact gap is
strictly greater than `error`. -/
theorem topOne_stable_of_pairwise_error
    (score foldedScore : candidate → ℝ) (winner : candidate) (error : ℝ)
    (hmargin : HasPairwiseWinnerMargin score winner error)
    (herror : PairwiseScorePerturbation score foldedScore error) :
    IsStrictTopOne foldedScore winner := by
  intro j hj
  have hlower := (abs_le.mp (herror winner j)).1
  have hgap := hmargin.2 j hj
  linarith

/-- Any deterministic top-one selector—hence any finite argmax implementation satisfying the
repository's `IsTopOne` contract—returns the same candidate before and after a certified
pairwise perturbation. -/
theorem topOneSelector_invariant_of_pairwise_error
    (select : (candidate → ℝ) → candidate)
    (hselect : ∀ s, IsTopOne s (select s))
    (score foldedScore : candidate → ℝ) (winner : candidate) (error : ℝ)
    (hmargin : HasPairwiseWinnerMargin score winner error)
    (herror : PairwiseScorePerturbation score foldedScore error) :
    select score = select foldedScore := by
  have hbase : select score = winner :=
    strictTopOne_eq_of_topOne score
      (hasPairwiseWinnerMargin_strict score winner error hmargin) (hselect score)
  have hfolded : select foldedScore = winner :=
    strictTopOne_eq_of_topOne foldedScore
      (topOne_stable_of_pairwise_error score foldedScore winner error hmargin herror)
      (hselect foldedScore)
  exact hbase.trans hfolded.symm

/-- A pointwise `error` bound induces a pairwise-difference bound `2 * error`.  This lemma makes
the factor of two visible instead of burying it in a winner theorem. -/
theorem pairwiseScorePerturbation_of_pointwise
    (score foldedScore : candidate → ℝ) (error : ℝ)
    (hpointwise : UniformScorePerturbation score foldedScore error) :
    PairwiseScorePerturbation score foldedScore (2 * error) := by
  intro i j
  have hi := hpointwise i
  have hj := hpointwise j
  calc
    |(foldedScore i - foldedScore j) - (score i - score j)| =
        |(foldedScore i - score i) - (foldedScore j - score j)| := by ring_nf
    _ ≤ |foldedScore i - score i| + |foldedScore j - score j| := by
      simpa only [sub_eq_add_neg, abs_neg] using
        (abs_add_le (foldedScore i - score i) (-(foldedScore j - score j)))
    _ ≤ error + error := add_le_add hi hj
    _ = 2 * error := by ring

/-- A finite nonempty candidate type can reuse the repository's pointwise `2E` theorem directly.
The supplied winner witnesses nonemptiness; finiteness is stated for compatibility with finite
hierarchy selection APIs. -/
theorem finiteTopOne_stable_of_pointwise_error [Fintype candidate]
    (score foldedScore : candidate → ℝ) (winner : candidate) (error : ℝ)
    (hmargin : HasWinnerMargin score winner error)
    (herror : UniformScorePerturbation score foldedScore error) :
    IsStrictTopOne foldedScore winner :=
  topOne_stable_of_winnerMargin score foldedScore winner error hmargin herror

/-- Multilevel folded-score corollary.  Any quotient analysis that proves the displayed
pointwise bound at the explicit amplified recurrence may feed it into the existing `2E` winner
theorem.  This file does not invent an NPD-specific error constant. -/
theorem topOne_stable_of_foldErrorEnvelope [Fintype candidate]
    (score foldedScore : candidate → ℝ) (winner : candidate)
    (lipschitz localError : ℕ → ℝ) (initialError : ℝ) (depth : ℕ)
    (hmargin : HasWinnerMargin score winner
      (foldErrorEnvelope lipschitz localError initialError depth))
    (herror : UniformScorePerturbation score foldedScore
      (foldErrorEnvelope lipschitz localError initialError depth)) :
    IsStrictTopOne foldedScore winner :=
  topOne_stable_of_winnerMargin score foldedScore winner
    (foldErrorEnvelope lipschitz localError initialError depth) hmargin herror

/-- Under nonexpansive folds, the core recurrence's additive bound may be used as the single
pointwise winner-error budget.  The margin therefore remains strictly larger than twice this
displayed additive budget through `HasWinnerMargin`. -/
theorem topOne_stable_of_additive_fold_error [Fintype candidate]
    (score foldedScore : candidate → ℝ) (winner : candidate)
    (lipschitz localError : ℕ → ℝ) (initialError : ℝ) (depth : ℕ)
    (hinit : 0 ≤ initialError)
    (hL : ∀ level, 0 ≤ lipschitz level ∧ lipschitz level ≤ 1)
    (hlocal : ∀ level, 0 ≤ localError level)
    (hmargin : HasWinnerMargin score winner
      (initialError + ∑ level ∈ Finset.range depth, localError level))
    (herror : UniformScorePerturbation score foldedScore
      (foldErrorEnvelope lipschitz localError initialError depth)) :
    IsStrictTopOne foldedScore winner := by
  apply topOne_stable_of_winnerMargin score foldedScore winner
    (initialError + ∑ level ∈ Finset.range depth, localError level) hmargin
  intro i
  exact (herror i).trans
    (foldErrorEnvelope_le_additive lipschitz localError initialError hinit hL hlocal depth)

/-! ## Registered theorem nodes -/

def node_balanced_leafCount_sandwich : NodeMeta :=
  { decl := ``balanced_leafCount_sandwich, rung := 0, kind := .proven, root := .unrooted,
    title := "Full-depth finite parent fibers with minimum and maximum branching place leaf count between c_min^D and c_max^D; inequality directions are explicit",
    paper := "NPD-Fold geometric coarsening intake RSCH-2f74eb67bf4fd7bd9b42, layers G-H" }

def node_balanced_depth_log_sandwich : NodeMeta :=
  { decl := ``balanced_depth_log_sandwich, rung := 0, kind := .proven, root := .unrooted,
    title := "Balanced full-depth branching gives clog_(c_max)(leaves)<=D<=log_(c_min)(leaves), exposing the corrected opposite roles of maximum and minimum branching",
    paper := "NPD-Fold geometric coarsening intake RSCH-2f74eb67bf4fd7bd9b42, layer G" }

def node_contraction_depth_le_log : NodeMeta :=
  { decl := ``contraction_depth_le_log, rung := 0, kind := .proven, root := .unrooted,
    title := "A nonempty terminal layer under genuine c-fold contraction c*next<=current has depth at most Nat.log c of the initial size, for c>1",
    paper := "NPD-Fold geometric coarsening intake RSCH-2f74eb67bf4fd7bd9b42, layer G" }

def node_boundedTraversal_with_logDepth : NodeMeta :=
  { decl := ``boundedTraversal_with_logDepth, rung := 0, kind := .proven, root := .unrooted,
    title := "At most b scored candidates per level plus explicit endpoint work is bounded by endpoint+b*log_c(initial-size) under genuine contraction; no latency claim",
    paper := "NPD-Fold geometric coarsening intake RSCH-2f74eb67bf4fd7bd9b42, layer G" }

def node_topOne_stable_of_pairwise_error : NodeMeta :=
  { decl := ``topOne_stable_of_pairwise_error, rung := 0, kind := .proven, root := .unrooted,
    title := "A unique exact winner margin strictly above a supplied pairwise score-difference error preserves the folded top-one winner",
    paper := "NPD-Fold geometric coarsening intake RSCH-2f74eb67bf4fd7bd9b42, layer H" }

def node_topOneSelector_invariant_of_pairwise_error : NodeMeta :=
  { decl := ``topOneSelector_invariant_of_pairwise_error, rung := 0, kind := .proven, root := .unrooted,
    title := "Every deterministic selector satisfying the repository top-one contract is invariant under an explicit pairwise score-error margin",
    paper := "NPD-Fold geometric coarsening intake RSCH-2f74eb67bf4fd7bd9b42, layer H" }

def node_topOne_stable_of_foldErrorEnvelope : NodeMeta :=
  { decl := ``topOne_stable_of_foldErrorEnvelope, rung := 0, kind := .proven, root := .unrooted,
    title := "The core Lipschitz-amplified multilevel fold-error envelope preserves top-one selection under the existing strict 2E pointwise margin contract",
    paper := "NPD-Fold geometric coarsening intake RSCH-2f74eb67bf4fd7bd9b42, layer H" }

def node_topOne_stable_of_additive_fold_error : NodeMeta :=
  { decl := ``topOne_stable_of_additive_fold_error, rung := 0, kind := .proven, root := .unrooted,
    title := "Nonexpansive multilevel folds have the core additive error envelope, whose doubled pointwise margin preserves the unique top-one winner",
    paper := "NPD-Fold geometric coarsening intake RSCH-2f74eb67bf4fd7bd9b42, layer H" }

def node_topOne_stable_of_candidateDirectedFoldProcess : NodeMeta :=
  { decl := ``topOne_stable_of_candidateDirectedFoldProcess, rung := 0, kind := .proven, root := .unrooted,
    title := "A populated multilevel directed quotient process derives every local score error from the actual aggregate theorem and a Lipschitz score map, accumulates the envelope, and preserves the strict top-one winner",
    paper := "NPD-Fold geometric coarsening intake RSCH-2f74eb67bf4fd7bd9b42, layers E and H" }

end Foundation.Rung0
