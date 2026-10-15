/-
Rung 0 -- a size-parametric CLR cascade on the degree-three star chain.

For every positive task count `m`, this file prospectively fixes one two-colour
target table, a `7d` unique-hot selector, and one parity-indexed phase clamp.
The actual trajectory recursively applies the existing three-bond scalar-CLR
operator to the address returned by that selector.  A separately defined
closed schedule is used only as a comparison object; equality of the actual
and scheduled trajectories is a theorem conclusion.

The valid represented recurrence has neighbour factor `1/4`, not `1/3`:
the masks have norm squared six, adjacent overlap two, and represented gain
`1/8`.  The boundary seed is `8d`, untouched tail errors have magnitude `6d`,
and every selected residual magnitude therefore remains exactly `8d`.

This is a finite operator-split witness.  The mask-to-phase clamp is exogenous.
Nothing here constructs a joint adaptive process, physical phase path, or
runtime decoder/selector receipt.
-/
import Foundation.Rung0_Substrate.DegreeThreeStarChain
import Foundation.Rung0_Substrate.ThreeBondStarCLRCouplingFieldDynamics
import Foundation.Rung0_Substrate.BesselTuran

namespace Foundation.Rung0

open Foundation.Meta InnerProductSpace
open Foundation.Bessel
open CLRCouplingFieldDynamics
open ThreeBondStarCLRCouplingFieldDynamics
open DegreeThreeStarChain

namespace SizeParametricStarChainCLRWitness

noncomputable section

abbrev CouplingRepresentation (m : ℕ) :=
  EuclideanSpace ℝ (Site m × Site m)

/-! ## One prospective CLR calibration -/

def a : ℝ := 2
def rho : ℝ := R0 2
def b : ℝ := (rho + Real.sqrt (rho ^ 2 + 16)) / 2
def d : ℝ := b - a
def cycleRadius : ℝ := 2 * b / d
def commonGain : ℝ := 1 / 8

theorem commonGain_positive : 0 < commonGain := by norm_num [commonGain]

theorem commonGain_self_factor : 1 - commonGain * 6 = (1 : ℝ) / 4 := by
  norm_num [commonGain]

theorem commonGain_neighbor_factor : commonGain * 2 = (1 : ℝ) / 4 := by
  norm_num [commonGain]

theorem rho_positive : 0 < rho := by
  unfold rho R0
  exact div_pos (I1_pos 2 (by norm_num)) (I0_pos 2)

theorem discriminant_nonnegative : 0 ≤ rho ^ 2 + 16 := by positivity

theorem sqrt_discriminant_sq :
    Real.sqrt (rho ^ 2 + 16) ^ 2 = rho ^ 2 + 16 := by
  exact Real.sq_sqrt discriminant_nonnegative

theorem b_quadratic : b ^ 2 - rho * b - 4 = 0 := by
  unfold b
  nlinarith [sqrt_discriminant_sq]

theorem b_gt_a : a < b := by
  have hrho_sq : 0 < rho ^ 2 := sq_pos_of_pos rho_positive
  have hsqrt_nonneg : 0 ≤ Real.sqrt (rho ^ 2 + 16) := Real.sqrt_nonneg _
  have hsqrt_gt_four : 4 < Real.sqrt (rho ^ 2 + 16) := by
    nlinarith [sqrt_discriminant_sq]
  unfold a b
  nlinarith [rho_positive]

theorem d_positive : 0 < d := sub_pos.mpr b_gt_a
theorem b_positive : 0 < b := lt_trans (by norm_num [a]) b_gt_a

theorem cycleRadius_positive : 0 < cycleRadius := by
  exact div_pos (mul_pos (by norm_num) b_positive) d_positive

theorem aligned_a_drift_exact : clrDrift 1 cycleRadius 1 a = d := by
  have hb : b ≠ 0 := b_positive.ne'
  have hd : d ≠ 0 := d_positive.ne'
  have hquad : b ^ 2 - R0 2 * b - 4 = 0 := by
    simpa [rho] using b_quadratic
  unfold clrDrift cycleRadius d a
  field_simp [hb, hd]
  nlinarith [hquad]

theorem zero_aligned_b_drift_exact : clrDrift 1 cycleRadius 0 b = -d := by
  have hb : b ≠ 0 := b_positive.ne'
  have hd : d ≠ 0 := d_positive.ne'
  unfold clrDrift cycleRadius
  field_simp [hb, hd]
  ring

theorem aligned_a_euler_exact : a + clrDrift 1 cycleRadius 1 a = b := by
  rw [aligned_a_drift_exact]
  simp [d]

theorem zero_aligned_b_euler_exact : b + clrDrift 1 cycleRadius 0 b = a := by
  rw [zero_aligned_b_drift_exact]
  simp [d]

/-! ## Alternating task colour and exact scalar toggle -/

def taskEven (k : ℕ) : Prop := k % 2 = 0

instance instDecidableTaskEven (k : ℕ) : Decidable (taskEven k) := by
  unfold taskEven
  infer_instance

def taskSignNat (k : ℕ) : ℝ := if taskEven k then 1 else -1
def taskBaseNat (k : ℕ) : ℝ := if taskEven k then a else b
def taskAlignmentNat (k : ℕ) : ℝ := if taskEven k then 1 else 0

@[simp] theorem taskEven_zero : taskEven 0 := by simp [taskEven]

@[simp] theorem taskSignNat_zero : taskSignNat 0 = 1 := by
  simp [taskSignNat]

@[simp] theorem taskBaseNat_zero : taskBaseNat 0 = a := by
  simp [taskBaseNat]

theorem taskEven_succ_iff (k : ℕ) : taskEven (k + 1) ↔ ¬ taskEven k := by
  unfold taskEven
  omega

theorem taskSignNat_succ (k : ℕ) :
    taskSignNat (k + 1) = -taskSignNat k := by
  unfold taskSignNat
  by_cases hk : taskEven k
  · have hs : ¬ taskEven (k + 1) := by
      intro hs
      exact (taskEven_succ_iff k).mp hs hk
    simp [hk, hs]
  · have hs : taskEven (k + 1) := (taskEven_succ_iff k).mpr hk
    simp [hk, hs]

theorem taskSignNat_eq_one_or_neg_one (k : ℕ) :
    taskSignNat k = 1 ∨ taskSignNat k = -1 := by
  unfold taskSignNat
  split_ifs <;> simp

@[simp] theorem taskSignNat_sq (k : ℕ) : taskSignNat k ^ 2 = 1 := by
  rcases taskSignNat_eq_one_or_neg_one k with h | h <;> rw [h] <;> norm_num

theorem taskBaseNat_succ (k : ℕ) :
    taskBaseNat (k + 1) = taskBaseNat k + taskSignNat k * d := by
  unfold taskBaseNat taskSignNat
  by_cases hk : taskEven k
  · have hs : ¬ taskEven (k + 1) := by
      intro hs
      exact (taskEven_succ_iff k).mp hs hk
    simp [hk, hs, d]
  · have hs : taskEven (k + 1) := (taskEven_succ_iff k).mpr hk
    simp [hk, hs, d]

theorem taskBaseNat_euler_exact (k : ℕ) :
    taskBaseNat k +
        clrDrift 1 cycleRadius (taskAlignmentNat k) (taskBaseNat k) =
      taskBaseNat (k + 1) := by
  unfold taskBaseNat taskAlignmentNat
  by_cases hk : taskEven k
  · have hs : ¬ taskEven (k + 1) := by
      intro hs
      exact (taskEven_succ_iff k).mp hs hk
    simp [hk, hs, aligned_a_euler_exact]
  · have hs : taskEven (k + 1) := (taskEven_succ_iff k).mpr hk
    simp [hk, hs, zero_aligned_b_euler_exact]

/-! ## Generic masks and one prospective phase table -/

def maskCue {m : ℕ} (k : Task m) : CouplingRepresentation m :=
  threeBondStarCue (center k) (leftArm k) (spoke k) (rightArm k)

theorem reciprocalBondCue_comm {m : ℕ} (i j : Site m) :
    reciprocalBondCue i j = reciprocalBondCue j i := by
  simp [reciprocalBondCue, add_comm]

theorem maskCue_eq_starCue {m : ℕ} (k : Task m) :
    maskCue k = starCue k := by
  unfold maskCue threeBondStarCue starCue connectorCue privateCue
    IncreasingBond.cue connectorBond privateBond bondCue
  rw [reciprocalBondCue_comm (center k) (leftArm k)]
  rfl

@[simp] theorem maskCue_normSq {m : ℕ} (k : Task m) :
    inner ℝ (maskCue k) (maskCue k) = 6 := by
  rw [maskCue_eq_starCue, starCue_normSq]

theorem maskCue_gram {m : ℕ} (i j : Task m) :
    inner ℝ (maskCue i) (maskCue j) =
      if i = j then 6
      else if i.val + 1 = j.val ∨ j.val + 1 = i.val then 2
      else 0 := by
  rw [maskCue_eq_starCue, maskCue_eq_starCue, starCue_gram]

/-- Exogenous phase clamp used by the actual scalar CLR law.  Even tasks put
the center at phase zero; odd tasks put it at `π/2`; all three arms are zero.
Only the resulting cosine alignment is claimed here. -/
def phaseClamp {m : ℕ} (k : Task m) : EuclideanSpace ℝ (Site m) :=
  EuclideanSpace.single (center k)
    (if taskEven k.val then 0 else Real.pi / 2)

@[simp] theorem phaseClamp_center {m : ℕ} (k : Task m) :
    phaseClamp k (center k) = if taskEven k.val then 0 else Real.pi / 2 := by
  simp [phaseClamp]

theorem phaseClamp_arm {m : ℕ} (k : Task m) (x : Site m)
    (hx : x = leftArm k ∨ x = spoke k ∨ x = rightArm k) :
    phaseClamp k x = 0 := by
  have hne : x ≠ center k := by
    rcases hx with rfl | rfl | rfl
    · exact (leftArm_ne_center k)
    · exact (center_ne_spoke k).symm
    · exact (center_ne_rightArm k).symm
  simp [phaseClamp, hne]

theorem phaseClamp_alignment {m : ℕ} (k : Task m) (x : Site m)
    (hx : x = leftArm k ∨ x = spoke k ∨ x = rightArm k) :
    Real.cos (phaseClamp k (center k) - phaseClamp k x) =
      taskAlignmentNat k.val := by
  rw [phaseClamp_arm k x hx, phaseClamp_center]
  unfold taskAlignmentNat
  by_cases hk : taskEven k.val
  · simp [hk]
  · simp [hk, Real.cos_pi_div_two]

/-! ## Edge-coded coupling fields -/

/-- Partial inverse of the injective physical-edge enumeration. -/
def edgeCodeAt {m : ℕ} (edge : Sym2 (Site m)) : Option (EdgeCode m) := by
  classical
  exact if h : ∃ code, edgeOf code = edge then some (Classical.choose h) else none

theorem edgeCodeAt_eq_some_iff {m : ℕ} (edge : Sym2 (Site m))
    (code : EdgeCode m) :
    edgeCodeAt edge = some code ↔ edgeOf code = edge := by
  classical
  unfold edgeCodeAt
  by_cases h : ∃ candidate, edgeOf candidate = edge
  · rw [dif_pos h]
    constructor
    · intro hsome
      have hcode : Classical.choose h = code := Option.some.inj hsome
      rw [← hcode]
      exact Classical.choose_spec h
    · intro hcode
      apply congrArg some
      apply edgeOf_injective
      exact (Classical.choose_spec h).trans hcode.symm
  · rw [dif_neg h]
    constructor
    · intro hnone
      contradiction
    · intro hcode
      exact (h ⟨code, hcode⟩).elim

@[simp] theorem edgeCodeAt_edgeOf {m : ℕ} (code : EdgeCode m) :
    edgeCodeAt (edgeOf code) = some code := by
  exact (edgeCodeAt_eq_some_iff (edgeOf code) code).mpr rfl

def edgeField {m : ℕ} (values : EdgeCode m → ℝ) : CouplingField (2 * m + 2) :=
  fun i j ↦ (edgeCodeAt s(i, j)).elim 0 values

theorem edgeField_symmetric {m : ℕ} (values : EdgeCode m → ℝ)
    (i j : Site m) : edgeField values i j = edgeField values j i := by
  have hswap : s(i, j) = s(j, i) := Sym2.eq_iff.mpr (Or.inr ⟨rfl, rfl⟩)
  simp only [edgeField, hswap]

@[simp] theorem edgeField_connector {m : ℕ} (values : EdgeCode m → ℝ)
    (j : Connector m) :
    edgeField values (connectorLeft j) (connectorRight j) = values (.inl j) := by
  change (edgeCodeAt (edgeOf (.inl j))).elim 0 values = values (.inl j)
  simp

@[simp] theorem edgeField_connector_reverse {m : ℕ}
    (values : EdgeCode m → ℝ) (j : Connector m) :
    edgeField values (connectorRight j) (connectorLeft j) = values (.inl j) := by
  rw [edgeField_symmetric]
  exact edgeField_connector values j

@[simp] theorem edgeField_private {m : ℕ} (values : EdgeCode m → ℝ)
    (k : Task m) :
    edgeField values (center k) (spoke k) = values (.inr k) := by
  change (edgeCodeAt (edgeOf (.inr k))).elim 0 values = values (.inr k)
  simp

@[simp] theorem edgeField_private_reverse {m : ℕ}
    (values : EdgeCode m → ℝ) (k : Task m) :
    edgeField values (spoke k) (center k) = values (.inr k) := by
  rw [edgeField_symmetric]
  exact edgeField_private values k

/-- Two-colour target table fixed prospectively, before even the source
coupling field is declared. -/
def targetReadout {m : ℕ} (k : Task m) : ℝ :=
  3 * (a + b) + 5 * taskSignNat k.val * d

theorem targetReadout_even {m : ℕ} (k : Task m) (hk : taskEven k.val) :
    targetReadout k = 8 * b - 4 := by
  simp [targetReadout, taskSignNat, hk, d, a]
  ring

theorem targetReadout_odd {m : ℕ} (k : Task m) (hk : ¬ taskEven k.val) :
    targetReadout k = 16 - 2 * b := by
  simp [targetReadout, taskSignNat, hk, d, a]
  ring

def maskResidual {m : ℕ} (field : CouplingField (2 * m + 2))
    (k : Task m) : ℝ :=
  |addressedTargetError (targetReadout k) (couplingVec field) (maskCue k)|

def hotThreshold : ℝ := 7 * d

theorem hotThreshold_positive : 0 < hotThreshold := by
  unfold hotThreshold
  exact mul_pos (by norm_num) d_positive

def isHot {m : ℕ} (field : CouplingField (2 * m + 2)) (k : Task m) : Prop :=
  hotThreshold < maskResidual field k

noncomputable instance instDecidableIsHot {m : ℕ}
    (field : CouplingField (2 * m + 2))
    (k : Task m) : Decidable (isHot field k) := Classical.propDecidable _

/-- Fail-closed selector fixed before the source field: it returns an address
exactly when the supplied field has one and only one hot task. -/
def selectUniqueHot {m : ℕ} (field : CouplingField (2 * m + 2)) :
    Option (Task m) := by
  classical
  exact if h : ∃! k, isHot field k then some (Classical.choose h.exists) else none

/-- Prospective edge levels before any task is selected.  Connector `j>0`
is first used by task `j-1`; private edge `k` is first used by task `k`. -/
def initialEdgeValue {m : ℕ} : EdgeCode m → ℝ
  | .inl j => if j.val = 0 then a else taskBaseNat (j.val - 1)
  | .inr k => taskBaseNat k.val

@[simp] theorem initialEdgeValue_connector_zero {m : ℕ} :
    initialEdgeValue (m := m) (.inl 0) = a := by
  simp [initialEdgeValue]

@[simp] theorem initialEdgeValue_connector_succ {m : ℕ} (k : Task m) :
    initialEdgeValue (.inl k.succ) = taskBaseNat k.val := by
  simp [initialEdgeValue]

@[simp] theorem initialEdgeValue_private {m : ℕ} (k : Task m) :
    initialEdgeValue (.inr k) = taskBaseNat k.val := by
  simp [initialEdgeValue]

def initialCoupling (m : ℕ) : CouplingField (2 * m + 2) :=
  edgeField initialEdgeValue

theorem initialCoupling_symmetric (m : ℕ) (i j : Site m) :
    initialCoupling m i j = initialCoupling m j i :=
  edgeField_symmetric initialEdgeValue i j

theorem taskBaseNat_positive (k : ℕ) : 0 < taskBaseNat k := by
  unfold taskBaseNat
  split_ifs
  · norm_num [a]
  · exact b_positive

theorem initialEdgeValue_positive {m : ℕ} (code : EdgeCode m) :
    0 < initialEdgeValue code := by
  rcases code with q | k
  · change 0 < if q.val = 0 then a else taskBaseNat (q.val - 1)
    split_ifs
    · norm_num [a]
    · exact taskBaseNat_positive _
  · exact taskBaseNat_positive _

theorem initialCoupling_connector_positive {m : ℕ} (q : Connector m) :
    0 < initialCoupling m (connectorLeft q) (connectorRight q) := by
  simpa [initialCoupling] using initialEdgeValue_positive (m := m) (.inl q)

theorem initialCoupling_private_positive {m : ℕ} (k : Task m) :
    0 < initialCoupling m (center k) (spoke k) := by
  simpa [initialCoupling] using initialEdgeValue_positive (m := m) (.inr k)

/-- Anti-padding fence on the actual initial coupling, not merely on an
auxiliary unit graph: every physical site touches a strictly positive bond. -/
theorem initialCoupling_every_site_active {m : ℕ} (x : Site m) :
    ∃ y : Site m, 0 < initialCoupling m x y := by
  rcases site_cases x with rfl | ⟨k, rfl⟩ | ⟨k, rfl⟩ | rfl
  · refine ⟨connectorRight (0 : Connector m), ?_⟩
    simpa using initialCoupling_connector_positive (0 : Connector m)
  · exact ⟨spoke k, initialCoupling_private_positive k⟩
  · exact ⟨center k, by
      rw [initialCoupling_symmetric]
      exact initialCoupling_private_positive k⟩
  · refine ⟨connectorLeft (Fin.last m : Connector m), ?_⟩
    rw [initialCoupling_symmetric]
    simpa using initialCoupling_connector_positive (Fin.last m : Connector m)

/-! ## Closed scheduled edge table -/

abbrev Stage (m : ℕ) := Fin (m + 1)

/-- Level of connector `q` after exactly the first `t` scheduled tasks. -/
def connectorLevelAt {m : ℕ} (t : Stage m) (q : Connector m) : ℝ :=
  if q.val < t.val then taskBaseNat (q.val + 1)
  else if q.val = t.val then taskBaseNat q.val
  else taskBaseNat (q.val - 1)

/-- Level of private spoke `k` after exactly the first `t` tasks. -/
def privateLevelAt {m : ℕ} (t : Stage m) (k : Task m) : ℝ :=
  if k.val < t.val then taskBaseNat (k.val + 1) else taskBaseNat k.val

def scheduledEdgeLevel {m : ℕ} (t : Stage m) : EdgeCode m → ℝ
  | .inl q => connectorLevelAt t q
  | .inr k => privateLevelAt t k

def scheduledField {m : ℕ} (t : Stage m) : CouplingField (2 * m + 2) :=
  edgeField (scheduledEdgeLevel t)

theorem scheduledField_symmetric {m : ℕ} (t : Stage m) (i j : Site m) :
    scheduledField t i j = scheduledField t j i :=
  edgeField_symmetric (scheduledEdgeLevel t) i j

@[simp] theorem scheduledField_connector {m : ℕ} (t : Stage m)
    (q : Connector m) :
    scheduledField t (connectorLeft q) (connectorRight q) =
      connectorLevelAt t q := by
  simp [scheduledField, scheduledEdgeLevel]

@[simp] theorem scheduledField_private {m : ℕ} (t : Stage m)
    (k : Task m) :
    scheduledField t (center k) (spoke k) = privateLevelAt t k := by
  simp [scheduledField, scheduledEdgeLevel]

theorem scheduledEdgeLevel_zero {m : ℕ} :
    scheduledEdgeLevel (0 : Stage m) = initialEdgeValue := by
  funext code
  rcases code with q | k
  · by_cases hq : q.val = 0
    · simp [scheduledEdgeLevel, connectorLevelAt, initialEdgeValue, hq]
    · simp [scheduledEdgeLevel, connectorLevelAt, initialEdgeValue, hq]
  · simp [scheduledEdgeLevel, privateLevelAt, initialEdgeValue]

theorem scheduledField_zero {m : ℕ} :
    scheduledField (0 : Stage m) = initialCoupling m := by
  rw [scheduledField, initialCoupling, scheduledEdgeLevel_zero]

@[simp] theorem scheduled_before_left {m : ℕ} (k : Task m) :
    scheduledEdgeLevel k.castSucc (.inl k.castSucc) = taskBaseNat k.val := by
  simp [scheduledEdgeLevel, connectorLevelAt]

@[simp] theorem scheduled_before_private {m : ℕ} (k : Task m) :
    scheduledEdgeLevel k.castSucc (.inr k) = taskBaseNat k.val := by
  simp [scheduledEdgeLevel, privateLevelAt]

@[simp] theorem scheduled_before_right {m : ℕ} (k : Task m) :
    scheduledEdgeLevel k.castSucc (.inl k.succ) = taskBaseNat k.val := by
  simp [scheduledEdgeLevel, connectorLevelAt]

@[simp] theorem scheduled_after_left {m : ℕ} (k : Task m) :
    scheduledEdgeLevel k.succ (.inl k.castSucc) = taskBaseNat (k.val + 1) := by
  simp [scheduledEdgeLevel, connectorLevelAt]

@[simp] theorem scheduled_after_private {m : ℕ} (k : Task m) :
    scheduledEdgeLevel k.succ (.inr k) = taskBaseNat (k.val + 1) := by
  simp [scheduledEdgeLevel, privateLevelAt]

@[simp] theorem scheduled_after_right {m : ℕ} (k : Task m) :
    scheduledEdgeLevel k.succ (.inl k.succ) = taskBaseNat (k.val + 1) := by
  simp [scheduledEdgeLevel, connectorLevelAt]

/-! ## Generic edge replacement bridge -/

def edgeFirst {m : ℕ} : EdgeCode m → Site m
  | .inl q => connectorLeft q
  | .inr k => center k

def edgeSecond {m : ℕ} : EdgeCode m → Site m
  | .inl q => connectorRight q
  | .inr k => spoke k

@[simp] theorem edgeOf_eq_mk {m : ℕ} (code : EdgeCode m) :
    edgeOf code = s(edgeFirst code, edgeSecond code) := by
  rcases code with q | k <;> rfl

theorem setReciprocalBond_swap {n : ℕ} (field : CouplingField n)
    (i j : Fin n) (value : ℝ) :
    setReciprocalBond field i j value = setReciprocalBond field j i value := by
  funext x y
  simp only [setReciprocalBond]
  by_cases h : (x = i ∧ y = j) ∨ (x = j ∧ y = i)
  · have h' : (x = j ∧ y = i) ∨ (x = i ∧ y = j) := h.symm
    simp [h, h']
  · have h' : ¬((x = j ∧ y = i) ∨ (x = i ∧ y = j)) := by
      simpa [or_comm] using h
    simp [h, h']

theorem setReciprocalBond_symmetric_of_symmetric {n : ℕ}
    (field : CouplingField n) (i j : Fin n) (value : ℝ)
    (hsym : ∀ x y, field x y = field y x) :
    ∀ x y, setReciprocalBond field i j value x y =
      setReciprocalBond field i j value y x := by
  intro x y
  unfold setReciprocalBond
  by_cases hxy : (x = i ∧ y = j) ∨ (x = j ∧ y = i)
  · have hyx : (y = i ∧ x = j) ∨ (y = j ∧ x = i) := by
      rcases hxy with h | h
      · exact Or.inr ⟨h.2, h.1⟩
      · exact Or.inl ⟨h.2, h.1⟩
    simp [hxy, hyx]
  · have hyx : ¬((y = i ∧ x = j) ∨ (y = j ∧ x = i)) := by
      intro h
      apply hxy
      rcases h with h | h
      · exact Or.inr ⟨h.2, h.1⟩
      · exact Or.inl ⟨h.2, h.1⟩
    simp [hxy, hyx, hsym]

/-- Exact vector displacement of one reciprocal bond replacement.  This is
derived from the public whole-field addressed-update theorem, not assumed as
an after-vector premise. -/
theorem couplingVec_setReciprocalBond_eq_add_smul {n : ℕ}
    (field : CouplingField n) {i j : Fin n} (hij : i ≠ j)
    (hsym : ∀ x y, field x y = field y x) (newValue : ℝ) :
    couplingVec (setReciprocalBond field i j newValue) =
      couplingVec field + (newValue - field i j) • reciprocalBondCue i j := by
  have hwhole := couplingVec_setReciprocalBond_eq_addressedDeltaUpdate
    field hij (hsym j i) newValue 1 (newValue + field i j) (by ring)
  rw [hwhole, addressedDeltaUpdate, addressedTargetError]
  have hreadout := priorReadout_couplingVec_reciprocalBondCue
    field hij (hsym j i)
  rw [hreadout]
  congr 1
  ring_nf

theorem edgeField_update {m : ℕ} (values : EdgeCode m → ℝ)
    (code : EdgeCode m) (newValue : ℝ) :
    edgeField (Function.update values code newValue) =
      setReciprocalBond (edgeField values) (edgeFirst code) (edgeSecond code)
        newValue := by
  classical
  funext i j
  by_cases hmatch :
      (i = edgeFirst code ∧ j = edgeSecond code) ∨
        (i = edgeSecond code ∧ j = edgeFirst code)
  · have hedge : s(i, j) = edgeOf code := by
      rw [edgeOf_eq_mk]
      exact Sym2.eq_iff.mpr hmatch
    have hcode : edgeCodeAt s(i, j) = some code := by
      rw [hedge]
      exact edgeCodeAt_edgeOf code
    simp [edgeField, hcode, setReciprocalBond, hmatch]
  · have hedge : s(i, j) ≠ edgeOf code := by
      intro hedge
      apply hmatch
      rw [edgeOf_eq_mk] at hedge
      exact Sym2.eq_iff.mp hedge
    cases hcode : edgeCodeAt s(i, j) with
    | none =>
        simp [edgeField, hcode, setReciprocalBond, hmatch]
    | some other =>
        have hother : other ≠ code := by
          intro heq
          subst other
          have hspec := (edgeCodeAt_eq_some_iff s(i, j) code).mp hcode
          exact hedge hspec.symm
        simp [edgeField, hcode, Function.update, hother,
          setReciprocalBond, hmatch]

def writeEdgeLevels {m : ℕ} (k : Task m) (values : EdgeCode m → ℝ) :
    EdgeCode m → ℝ :=
  Function.update
    (Function.update
      (Function.update values (.inl k.castSucc) (taskBaseNat (k.val + 1)))
      (.inr k) (taskBaseNat (k.val + 1)))
    (.inl k.succ) (taskBaseNat (k.val + 1))

theorem scheduledEdgeLevel_step {m : ℕ} (k : Task m) :
    scheduledEdgeLevel k.succ =
      writeEdgeLevels k (scheduledEdgeLevel k.castSucc) := by
  classical
  funext code
  rcases code with q | j
  · by_cases hleft : q = k.castSucc
    · subst q
      simp [writeEdgeLevels]
    · by_cases hright : q = k.succ
      · subst q
        simp [writeEdgeLevels]
      · simp [writeEdgeLevels, hleft, hright, scheduledEdgeLevel,
          connectorLevelAt]
        split_ifs <;> simp_all [Fin.ext_iff] <;> omega
  · by_cases hself : j = k
    · subst j
      simp [writeEdgeLevels]
    · simp [writeEdgeLevels, hself, scheduledEdgeLevel, privateLevelAt]
      split_ifs <;> simp_all [Fin.ext_iff] <;> omega

theorem edgeField_writeEdgeLevels {m : ℕ} (k : Task m)
    (values : EdgeCode m → ℝ) :
    edgeField (writeEdgeLevels k values) =
      setReciprocalBond
        (setReciprocalBond
          (setReciprocalBond (edgeField values)
            (center k) (leftArm k) (taskBaseNat (k.val + 1)))
          (center k) (spoke k) (taskBaseNat (k.val + 1)))
        (center k) (rightArm k) (taskBaseNat (k.val + 1)) := by
  unfold writeEdgeLevels
  rw [edgeField_update, edgeField_update, edgeField_update]
  simp only [edgeFirst, edgeSecond, connectorRight_castSucc,
    connectorLeft_succ]
  simp only [leftArm, rightArm]
  rw [setReciprocalBond_swap (edgeField values)
    (connectorLeft k.castSucc) (center k)]

/-! ## One actual three-bond CLR step -/

def selectedTaskCLREuler {m : ℕ} (k : Task m)
    (field : CouplingField (2 * m + 2)) : CouplingField (2 * m + 2) :=
  selectedThreeBondStarCLREuler 1 cycleRadius 1 (phaseClamp k) field
    (center k) (leftArm k) (spoke k) (rightArm k)

theorem selectedReciprocalCLREuler_toggle {m : ℕ} (k : Task m)
    (field : CouplingField (2 * m + 2)) (x : Site m)
    (hvalue : field (center k) x = taskBaseNat k.val)
    (halignment :
      Real.cos (phaseClamp k (center k) - phaseClamp k x) =
        taskAlignmentNat k.val) :
    selectedReciprocalCLREuler 1 cycleRadius 1 (phaseClamp k) field
        (center k) x =
      setReciprocalBond field (center k) x (taskBaseNat (k.val + 1)) := by
  unfold selectedReciprocalCLREuler
  rw [hvalue, halignment, one_mul, taskBaseNat_euler_exact]

@[simp] theorem scheduledField_before_left {m : ℕ} (k : Task m) :
    scheduledField k.castSucc (center k) (leftArm k) = taskBaseNat k.val := by
  rw [scheduledField_symmetric]
  rw [show leftArm k = connectorLeft k.castSucc by rfl,
    ← connectorRight_castSucc]
  rw [scheduledField_connector]
  simpa [scheduledEdgeLevel] using scheduled_before_left k

@[simp] theorem scheduledField_before_private {m : ℕ} (k : Task m) :
    scheduledField k.castSucc (center k) (spoke k) = taskBaseNat k.val := by
  rw [scheduledField_private]
  simpa [scheduledEdgeLevel] using scheduled_before_private k

@[simp] theorem scheduledField_before_right {m : ℕ} (k : Task m) :
    scheduledField k.castSucc (center k) (rightArm k) = taskBaseNat k.val := by
  rw [show center k = connectorLeft k.succ by
      exact (connectorLeft_succ k).symm,
    show rightArm k = connectorRight k.succ by rfl]
  rw [scheduledField_connector]
  simpa [scheduledEdgeLevel] using scheduled_before_right k

theorem selectedTaskCLREuler_scheduled_exact {m : ℕ} (k : Task m) :
    selectedTaskCLREuler k (scheduledField k.castSucc) = scheduledField k.succ := by
  rcases star_arms_pairwise_ne k with ⟨hls, hlr, hsr⟩
  have hcl : center k ≠ leftArm k := (leftArm_ne_center k).symm
  have hcs : center k ≠ spoke k := center_ne_spoke k
  have hcr : center k ≠ rightArm k := center_ne_rightArm k
  have halignLeft := phaseClamp_alignment k (leftArm k) (Or.inl rfl)
  have halignSpoke := phaseClamp_alignment k (spoke k) (Or.inr (Or.inl rfl))
  have halignRight := phaseClamp_alignment k (rightArm k) (Or.inr (Or.inr rfl))
  have hspokeAfterLeft :
      setReciprocalBond (scheduledField k.castSucc)
          (center k) (leftArm k) (taskBaseNat (k.val + 1))
          (center k) (spoke k) = taskBaseNat k.val := by
    simp [setReciprocalBond, hcl, hls.symm, privateLevelAt]
  have hrightAfterLeftPrivate :
      setReciprocalBond
          (setReciprocalBond (scheduledField k.castSucc)
            (center k) (leftArm k) (taskBaseNat (k.val + 1)))
          (center k) (spoke k) (taskBaseNat (k.val + 1))
          (center k) (rightArm k) = taskBaseNat k.val := by
    simp [setReciprocalBond, hcl, hcs, hlr.symm, hsr.symm,
      scheduledField_before_right]
  unfold selectedTaskCLREuler selectedThreeBondStarCLREuler
  rw [selectedReciprocalCLREuler_toggle k _ (leftArm k)
      (scheduledField_before_left k) halignLeft]
  rw [selectedReciprocalCLREuler_toggle k _ (spoke k)
      hspokeAfterLeft halignSpoke]
  rw [selectedReciprocalCLREuler_toggle k _ (rightArm k)
      hrightAfterLeftPrivate halignRight]
  symm
  rw [scheduledField, scheduledEdgeLevel_step]
  exact edgeField_writeEdgeLevels k (scheduledEdgeLevel k.castSucc)

/-- The scheduled three-bond field displacement is exactly one scalar multiple
of the task mask.  All three coefficients come from the same CLR toggle. -/
theorem couplingVec_scheduled_step_eq_add_smul {m : ℕ} (k : Task m) :
    couplingVec (scheduledField k.succ) =
      couplingVec (scheduledField k.castSucc) +
        (taskSignNat k.val * d) • maskCue k := by
  rcases star_arms_pairwise_ne k with ⟨hls, hlr, hsr⟩
  have hcl : center k ≠ leftArm k := (leftArm_ne_center k).symm
  have hcs : center k ≠ spoke k := center_ne_spoke k
  have hcr : center k ≠ rightArm k := center_ne_rightArm k
  let newValue := taskBaseNat (k.val + 1)
  let leftField := setReciprocalBond (scheduledField k.castSucc)
    (center k) (leftArm k) newValue
  let privateField := setReciprocalBond leftField
    (center k) (spoke k) newValue
  have hdelta : newValue - taskBaseNat k.val = taskSignNat k.val * d := by
    dsimp [newValue]
    rw [taskBaseNat_succ]
    ring
  have hleft :
      couplingVec leftField = couplingVec (scheduledField k.castSucc) +
        (taskSignNat k.val * d) •
          reciprocalBondCue (center k) (leftArm k) := by
    have h := couplingVec_setReciprocalBond_eq_add_smul
      (scheduledField k.castSucc) hcl (scheduledField_symmetric k.castSucc)
      newValue
    simpa [leftField, scheduledField_before_left, hdelta] using h
  have hleftSym : ∀ x y, leftField x y = leftField y x := by
    exact setReciprocalBond_symmetric_of_symmetric
      (scheduledField k.castSucc) (center k) (leftArm k) newValue
      (scheduledField_symmetric k.castSucc)
  have hspoke : leftField (center k) (spoke k) = taskBaseNat k.val := by
    simp [leftField, setReciprocalBond, hcl, hls.symm, privateLevelAt]
  have hprivate :
      couplingVec privateField = couplingVec leftField +
        (taskSignNat k.val * d) •
          reciprocalBondCue (center k) (spoke k) := by
    have h := couplingVec_setReciprocalBond_eq_add_smul
      leftField hcs hleftSym newValue
    simpa [privateField, hspoke, hdelta] using h
  have hprivateSym : ∀ x y, privateField x y = privateField y x := by
    exact setReciprocalBond_symmetric_of_symmetric leftField
      (center k) (spoke k) newValue hleftSym
  have hright : privateField (center k) (rightArm k) = taskBaseNat k.val := by
    simp [privateField, leftField, setReciprocalBond, hcl, hcs,
      hlr.symm, hsr.symm, scheduledField_before_right]
  have hrightVec :
      couplingVec (setReciprocalBond privateField (center k) (rightArm k)
          newValue) =
        couplingVec privateField +
          (taskSignNat k.val * d) •
            reciprocalBondCue (center k) (rightArm k) := by
    have h := couplingVec_setReciprocalBond_eq_add_smul
      privateField hcr hprivateSym newValue
    simpa [hright, hdelta] using h
  rw [scheduledField, scheduledEdgeLevel_step, edgeField_writeEdgeLevels]
  change couplingVec (setReciprocalBond privateField (center k) (rightArm k)
      newValue) = _
  rw [hrightVec, hprivate, hleft]
  unfold maskCue threeBondStarCue
  module

theorem selectedTaskCLREuler_symmetric {m : ℕ} (k : Task m)
    (field : CouplingField (2 * m + 2))
    (hsym : ∀ i j, field i j = field j i) :
    ∀ i j, selectedTaskCLREuler k field i j = selectedTaskCLREuler k field j i := by
  exact selectedThreeBondStarCLREuler_symmetric 1 cycleRadius 1 (phaseClamp k)
    field (center k) (leftArm k) (spoke k) (rightArm k) hsym

/-! ## Exact scheduled readout and residual profile -/

theorem taskBaseNat_add_two (k : ℕ) : taskBaseNat (k + 2) = taskBaseNat k := by
  rw [show k + 2 = (k + 1) + 1 by omega, taskBaseNat_succ,
    taskBaseNat_succ, taskSignNat_succ]
  ring

theorem taskBaseNat_pred_eq_succ {k : ℕ} (hk : 0 < k) :
    taskBaseNat (k - 1) = taskBaseNat (k + 1) := by
  obtain ⟨n, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : k ≠ 0)
  simp [taskBaseNat_add_two]

theorem targetReadout_eq_base_error {m : ℕ} (k : Task m) :
    targetReadout k =
      6 * taskBaseNat k.val + 8 * taskSignNat k.val * d := by
  unfold targetReadout taskBaseNat taskSignNat
  by_cases hk : taskEven k.val <;> simp [hk, d] <;> ring

theorem scheduled_readout {m : ℕ} (t : Stage m) (k : Task m) :
    priorReadout (couplingVec (scheduledField t)) (maskCue k) =
      2 * (connectorLevelAt t k.castSucc + privateLevelAt t k +
        connectorLevelAt t k.succ) := by
  have hleftValue :
      scheduledField t (center k) (leftArm k) = connectorLevelAt t k.castSucc := by
    rw [scheduledField_symmetric]
    simpa [leftArm] using scheduledField_connector t k.castSucc
  have hprivateValue :
      scheduledField t (center k) (spoke k) = privateLevelAt t k := by
    exact scheduledField_private t k
  have hrightValue :
      scheduledField t (center k) (rightArm k) = connectorLevelAt t k.succ := by
    simpa [rightArm] using scheduledField_connector t k.succ
  have hleft := priorReadout_couplingVec_reciprocalBondCue
    (scheduledField t) ((leftArm_ne_center k).symm)
      (scheduledField_symmetric t (leftArm k) (center k))
  have hprivate := priorReadout_couplingVec_reciprocalBondCue
    (scheduledField t) (center_ne_spoke k)
      (scheduledField_symmetric t (spoke k) (center k))
  have hright := priorReadout_couplingVec_reciprocalBondCue
    (scheduledField t) (center_ne_rightArm k)
      (scheduledField_symmetric t (rightArm k) (center k))
  unfold maskCue threeBondStarCue
  calc
    priorReadout (couplingVec (scheduledField t))
        (reciprocalBondCue (center k) (leftArm k) +
          reciprocalBondCue (center k) (spoke k) +
          reciprocalBondCue (center k) (rightArm k)) =
      priorReadout (couplingVec (scheduledField t))
          (reciprocalBondCue (center k) (leftArm k)) +
        priorReadout (couplingVec (scheduledField t))
          (reciprocalBondCue (center k) (spoke k)) +
        priorReadout (couplingVec (scheduledField t))
          (reciprocalBondCue (center k) (rightArm k)) := by
            simp [priorReadout, inner_add_right]
    _ = 2 * (connectorLevelAt t k.castSucc + privateLevelAt t k +
        connectorLevelAt t k.succ) := by
      rw [hleft, hprivate, hright, hleftValue, hprivateValue, hrightValue]
      ring

def kappa {m : ℕ} (t : Stage m) (k : Task m) : ℝ :=
  if k.val + 1 < t.val then 4
  else if k.val + 1 = t.val then 2
  else if k.val = t.val then 8
  else 6

def scheduledError {m : ℕ} (t : Stage m) (k : Task m) : ℝ :=
  addressedTargetError (targetReadout k)
    (couplingVec (scheduledField t)) (maskCue k)

theorem scheduledError_closed {m : ℕ} (t : Stage m) (k : Task m) :
    scheduledError t k = taskSignNat k.val * d * kappa t k := by
  rw [scheduledError, addressedTargetError, scheduled_readout,
    targetReadout_eq_base_error]
  unfold kappa connectorLevelAt privateLevelAt
  by_cases hpast : k.val + 1 < t.val
  · have hklt : k.val < t.val := by omega
    simp [hpast, hklt, taskBaseNat_add_two,
      taskBaseNat_succ]
    ring
  · by_cases hlast : k.val + 1 = t.val
    · have hklt : k.val < t.val := by omega
      simp [hlast, hklt]
      rw [← hlast, taskBaseNat_succ]
      ring
    · by_cases hcurrent : k.val = t.val
      · simp [hcurrent]
        ring
      · have hfuture : t.val < k.val := by omega
        have hkpos : 0 < k.val := by omega
        have hknot : ¬ k.val < t.val := by omega
        simp [hpast, hlast, hcurrent, hknot,
          taskBaseNat_pred_eq_succ hkpos, taskBaseNat_succ]
        ring

theorem kappa_nonnegative {m : ℕ} (t : Stage m) (k : Task m) :
    0 ≤ kappa t k := by
  unfold kappa
  split_ifs <;> norm_num

theorem abs_taskSign_mul {k : ℕ} {c : ℝ} (hc : 0 ≤ c) :
    |taskSignNat k * d * c| = d * c := by
  rcases taskSignNat_eq_one_or_neg_one k with h | h
  · rw [h]
    simp [abs_of_nonneg (mul_nonneg d_positive.le hc)]
  · rw [h]
    have hrewrite : (-1 : ℝ) * d * c = -(d * c) := by ring
    rw [hrewrite, abs_neg, abs_of_nonneg (mul_nonneg d_positive.le hc)]

theorem scheduled_isHot_iff_before {m : ℕ} (selected other : Task m) :
    isHot (scheduledField selected.castSucc) other ↔ other = selected := by
  change hotThreshold < |scheduledError selected.castSucc other| ↔ other = selected
  rw [scheduledError_closed, abs_taskSign_mul (kappa_nonnegative _ _)]
  unfold hotThreshold kappa
  by_cases heq : other = selected
  · subst other
    simp only [Fin.val_castSucc]
    have hlt : ¬ (selected.val + 1 < selected.val) := by omega
    have hnext : selected.val + 1 ≠ selected.val := by omega
    rw [if_neg hlt, if_neg hnext]
    simp only [if_true, iff_true]
    linarith [d_positive]
  · have hval : other.val ≠ selected.val := by
      intro h
      exact heq (Fin.ext h)
    have hcurrent : other.val ≠ selected.castSucc.val := by simpa using hval
    split_ifs <;> simp_all [Fin.ext_iff] <;> linarith [d_positive]

theorem scheduled_selection {m : ℕ} (k : Task m) :
    selectUniqueHot (scheduledField k.castSucc) = some k := by
  classical
  have hunique : ∃! other, isHot (scheduledField k.castSucc) other := by
    refine ⟨k, (scheduled_isHot_iff_before k k).mpr rfl, ?_⟩
    intro other hhot
    exact (scheduled_isHot_iff_before k other).mp hhot
  unfold selectUniqueHot
  rw [dif_pos hunique]
  apply congrArg some
  exact (scheduled_isHot_iff_before k
    (Classical.choose hunique.exists)).mp
      (Classical.choose_spec hunique.exists)

theorem scheduled_not_hot_final {m : ℕ} (k : Task m) :
    ¬ isHot (scheduledField (Fin.last m)) k := by
  change ¬ hotThreshold < |scheduledError (Fin.last m) k|
  rw [scheduledError_closed, abs_taskSign_mul (kappa_nonnegative _ _)]
  unfold hotThreshold kappa
  have hklt : k.val < m := k.isLt
  by_cases hlast : k.val + 1 = m
  · simp [Fin.val_last, hlast]
    linarith [d_positive]
  · have hlt : k.val + 1 < m := by omega
    simp [Fin.val_last, hlt]
    linarith [d_positive]

theorem scheduled_selection_final_none {m : ℕ} :
    selectUniqueHot (scheduledField (Fin.last m)) = none := by
  classical
  have hnone : ¬ ∃! k, isHot (scheduledField (Fin.last m)) k := by
    rintro ⟨k, hk, _⟩
    exact scheduled_not_hot_final k hk
  simp [selectUniqueHot, hnone]

/-! ## Selector-driven actual executor and schedule theorem -/

def actualField (m : ℕ) : ℕ → CouplingField (2 * m + 2)
  | 0 => initialCoupling m
  | t + 1 =>
      let before := actualField m t
      match selectUniqueHot before with
      | none => before
      | some selected => selectedTaskCLREuler selected before

theorem actualField_eq_scheduledField_nat {m t : ℕ} (ht : t ≤ m) :
    actualField m t = scheduledField (⟨t, by omega⟩ : Stage m) := by
  induction t with
  | zero =>
      simpa [actualField] using (scheduledField_zero (m := m)).symm
  | succ t ih =>
      have htlt : t < m := by omega
      let k : Task m := ⟨t, htlt⟩
      have hi := ih (by omega)
      have hstage : (⟨t, by omega⟩ : Stage m) = k.castSucc := by
        apply Fin.ext
        rfl
      have hnext : (⟨t + 1, by omega⟩ : Stage m) = k.succ := by
        apply Fin.ext
        rfl
      rw [actualField]
      change (match selectUniqueHot (actualField m t) with
        | none => actualField m t
        | some selected => selectedTaskCLREuler selected (actualField m t)) = _
      rw [hi, hstage, scheduled_selection]
      simpa [hnext] using selectedTaskCLREuler_scheduled_exact k

theorem actualField_eq_scheduledField {m : ℕ} (t : Stage m) :
    actualField m t.val = scheduledField t := by
  have h := actualField_eq_scheduledField_nat (m := m) (t := t.val)
    (Nat.le_of_lt_succ t.isLt)
  simpa using h

@[simp] theorem actualField_before_eq_scheduled {m : ℕ} (k : Task m) :
    actualField m k.val = scheduledField k.castSucc := by
  simpa using actualField_eq_scheduledField k.castSucc

@[simp] theorem actualField_after_eq_scheduled {m : ℕ} (k : Task m) :
    actualField m (k.val + 1) = scheduledField k.succ := by
  simpa using actualField_eq_scheduledField k.succ

@[simp] theorem actualField_zero_eq_scheduled (m : ℕ) :
    actualField m 0 = scheduledField (0 : Stage m) := by
  rw [actualField, scheduledField_zero]

theorem actual_selection {m : ℕ} (k : Task m) :
    selectUniqueHot (actualField m k.val) = some k := by
  rw [actualField_before_eq_scheduled, scheduled_selection]

theorem actual_step_is_selected_CLR {m : ℕ} (k : Task m) :
    actualField m (k.val + 1) = selectedTaskCLREuler k (actualField m k.val) := by
  rw [actualField]
  change (match selectUniqueHot (actualField m k.val) with
    | none => actualField m k.val
    | some selected => selectedTaskCLREuler selected (actualField m k.val)) = _
  rw [actual_selection]

theorem actual_terminal_selector_none {m : ℕ} :
    selectUniqueHot (actualField m m) = none := by
  have hstage : (⟨m, by omega⟩ : Stage m) = Fin.last m := by
    apply Fin.ext
    simp
  rw [actualField_eq_scheduledField (⟨m, by omega⟩ : Stage m), hstage,
    scheduled_selection_final_none]

/-! ## The represented update is a conclusion of the actual CLR executor -/

theorem scheduled_representation_eq_addressedDeltaUpdate {m : ℕ}
    (k : Task m) :
    couplingVec (scheduledField k.succ) =
      addressedDeltaUpdate commonGain (targetReadout k)
        (couplingVec (scheduledField k.castSucc)) (maskCue k) := by
  have herr := scheduledError_closed k.castSucc k
  change addressedTargetError (targetReadout k)
      (couplingVec (scheduledField k.castSucc)) (maskCue k) = _ at herr
  have hkappa : kappa k.castSucc k = 8 := by simp [kappa]
  rw [hkappa] at herr
  rw [couplingVec_scheduled_step_eq_add_smul, addressedDeltaUpdate, herr]
  congr 1
  unfold commonGain
  ring_nf

theorem actual_representation_eq_addressedDeltaUpdate {m : ℕ}
    (k : Task m) :
    couplingVec (actualField m (k.val + 1)) =
      addressedDeltaUpdate commonGain (targetReadout k)
        (couplingVec (actualField m k.val)) (maskCue k) := by
  rw [actualField_after_eq_scheduled, actualField_before_eq_scheduled]
  exact scheduled_representation_eq_addressedDeltaUpdate k

/-- Exact residual transport through the genuinely overlapping mask family. -/
theorem scheduledError_step_recurrence {m : ℕ} (k j : Task m) :
    scheduledError k.succ j = scheduledError k.castSucc j -
      commonGain * scheduledError k.castSucc k *
        inner ℝ (maskCue k) (maskCue j) := by
  unfold scheduledError
  rw [scheduled_representation_eq_addressedDeltaUpdate]
  exact addressedTargetError_after_other_delta commonGain
    (targetReadout k) (targetReadout j)
      (couplingVec (scheduledField k.castSucc)) (maskCue k) (maskCue j)

theorem actualError_step_recurrence {m : ℕ} (k j : Task m) :
    addressedTargetError (targetReadout j)
        (couplingVec (actualField m (k.val + 1))) (maskCue j) =
      addressedTargetError (targetReadout j)
          (couplingVec (actualField m k.val)) (maskCue j) -
        commonGain *
          addressedTargetError (targetReadout k)
            (couplingVec (actualField m k.val)) (maskCue k) *
          inner ℝ (maskCue k) (maskCue j) := by
  rw [actual_representation_eq_addressedDeltaUpdate]
  exact addressedTargetError_after_other_delta commonGain
    (targetReadout k) (targetReadout j)
      (couplingVec (actualField m k.val)) (maskCue k) (maskCue j)

/-! ## Exact contraction, propagation, and terminal retention -/

theorem abs_scheduledError {m : ℕ} (t : Stage m) (k : Task m) :
    |scheduledError t k| = d * kappa t k := by
  rw [scheduledError_closed, abs_taskSign_mul (kappa_nonnegative t k)]

@[simp] theorem scheduledError_selected_before {m : ℕ} (k : Task m) :
    scheduledError k.castSucc k = taskSignNat k.val * d * 8 := by
  rw [scheduledError_closed]
  simp [kappa]

@[simp] theorem scheduledError_selected_after {m : ℕ} (k : Task m) :
    scheduledError k.succ k = taskSignNat k.val * d * 2 := by
  rw [scheduledError_closed]
  simp [kappa]

def nextTask {m : ℕ} (k : Task m) (hnext : k.val + 1 < m) : Task m :=
  ⟨k.val + 1, hnext⟩

@[simp] theorem nextTask_val {m : ℕ} (k : Task m)
    (hnext : k.val + 1 < m) : (nextTask k hnext).val = k.val + 1 := rfl

@[simp] theorem scheduledError_next_before {m : ℕ} (k : Task m)
    (hnext : k.val + 1 < m) :
    scheduledError k.castSucc (nextTask k hnext) =
      taskSignNat (k.val + 1) * d * 6 := by
  rw [scheduledError_closed]
  have hkappa : kappa k.castSucc (nextTask k hnext) = 6 := by
    unfold kappa
    change (if k.val + 1 + 1 < k.val then 4
      else if k.val + 1 + 1 = k.val then 2
      else if k.val + 1 = k.val then 8 else 6) = 6
    have hlt : ¬ (k.val + 1 + 1 < k.val) := by omega
    have heqTwo : k.val + 1 + 1 ≠ k.val := by omega
    have heqOne : k.val + 1 ≠ k.val := by omega
    rw [if_neg hlt, if_neg heqTwo, if_neg heqOne]
  rw [hkappa]
  rfl

@[simp] theorem scheduledError_next_after {m : ℕ} (k : Task m)
    (hnext : k.val + 1 < m) :
    scheduledError k.succ (nextTask k hnext) =
      taskSignNat (k.val + 1) * d * 8 := by
  rw [scheduledError_closed]
  have hkappa : kappa k.succ (nextTask k hnext) = 8 := by
    unfold kappa
    change (if k.val + 1 + 1 < k.val + 1 then 4
      else if k.val + 1 + 1 = k.val + 1 then 2
      else if k.val + 1 = k.val + 1 then 8 else 6) = 8
    simp
  rw [hkappa]
  rfl

theorem scheduled_selected_strictly_contracts {m : ℕ} (k : Task m) :
    |scheduledError k.succ k| < |scheduledError k.castSucc k| := by
  rw [scheduledError_selected_after, scheduledError_selected_before]
  rw [abs_taskSign_mul (by norm_num : (0 : ℝ) ≤ 2),
    abs_taskSign_mul (by norm_num : (0 : ℝ) ≤ 8)]
  linarith [d_positive]

theorem actual_selected_strictly_contracts {m : ℕ} (k : Task m) :
    |addressedTargetError (targetReadout k)
        (couplingVec (actualField m (k.val + 1))) (maskCue k)| <
      |addressedTargetError (targetReadout k)
        (couplingVec (actualField m k.val)) (maskCue k)| := by
  rw [actualField_after_eq_scheduled, actualField_before_eq_scheduled]
  exact scheduled_selected_strictly_contracts k

theorem scheduled_terminal_error {m : ℕ} (k : Task m) :
    scheduledError (Fin.last m) k =
      if k.val + 1 = m then taskSignNat k.val * d * 2
      else taskSignNat k.val * d * 4 := by
  rw [scheduledError_closed]
  unfold kappa
  have hk : k.val < m := k.isLt
  by_cases hlast : k.val + 1 = m
  · simp [Fin.val_last, hlast]
  · have hlt : k.val + 1 < m := by omega
    simp [Fin.val_last, hlast, hlt]

theorem abs_scheduled_initial_error {m : ℕ} (k : Task m) :
    |scheduledError (0 : Stage m) k| =
      if k.val = 0 then 8 * d else 6 * d := by
  rw [abs_scheduledError]
  unfold kappa
  by_cases hk : k.val = 0
  · simp [hk]
    ring
  · simp [hk]
    ring

theorem abs_scheduled_terminal_error {m : ℕ} (k : Task m) :
    |scheduledError (Fin.last m) k| =
      if k.val + 1 = m then 2 * d else 4 * d := by
  rw [scheduled_terminal_error]
  by_cases hlast : k.val + 1 = m
  · simp [hlast, abs_taskSign_mul (by norm_num : (0 : ℝ) ≤ 2)]
    ring
  · simp [hlast, abs_taskSign_mul (by norm_num : (0 : ℝ) ≤ 4)]
    ring

theorem every_task_strictly_retained {m : ℕ} (k : Task m) :
    |scheduledError (Fin.last m) k| < |scheduledError (0 : Stage m) k| := by
  rw [abs_scheduled_terminal_error, abs_scheduled_initial_error]
  split_ifs <;> linarith [d_positive]

theorem every_actual_task_strictly_retained {m : ℕ} (k : Task m) :
    |addressedTargetError (targetReadout k)
        (couplingVec (actualField m m)) (maskCue k)| <
      |addressedTargetError (targetReadout k)
        (couplingVec (actualField m 0)) (maskCue k)| := by
  have hfinal : (⟨m, by omega⟩ : Stage m) = Fin.last m := by ext; simp
  rw [actualField_eq_scheduledField (⟨m, by omega⟩ : Stage m), hfinal,
    actualField_zero_eq_scheduled]
  exact every_task_strictly_retained k

/-! ## Load-bearing actuator ablations -/

/-- A full-mask residual gate driving a separately specified actuator.  This
keeps the selection/readout cue fixed while an actuator bond is removed. -/
def gatedActuatorUpdate {V : Type*} [NormedAddCommGroup V]
    [InnerProductSpace ℝ V] (rate target : ℝ) (state readCue actuator : V) : V :=
  state + (rate * addressedTargetError target state readCue) • actuator

theorem addressedTargetError_after_gatedActuatorUpdate
    {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (rate target queryTarget : ℝ) (state readCue actuator query : V) :
    addressedTargetError queryTarget
        (gatedActuatorUpdate rate target state readCue actuator) query =
      addressedTargetError queryTarget state query -
        rate * addressedTargetError target state readCue *
          inner ℝ actuator query := by
  simp [gatedActuatorUpdate, addressedTargetError, priorReadout,
    inner_add_left, real_inner_smul_left]
  ring

/-- Remove the right connector shared with the next task when one exists,
retaining the left connector and private spoke. -/
def withoutForwardConnectorCue {m : ℕ} (k : Task m) :
    CouplingRepresentation m :=
  reciprocalBondCue (center k) (leftArm k) +
    reciprocalBondCue (center k) (spoke k)

/-- Remove the private spoke, retaining both propagation connectors. -/
def withoutPrivateSpokeCue {m : ℕ} (k : Task m) :
    CouplingRepresentation m :=
  reciprocalBondCue (center k) (leftArm k) +
    reciprocalBondCue (center k) (rightArm k)

theorem withoutForwardConnectorCue_eq_geometry {m : ℕ} (k : Task m) :
    withoutForwardConnectorCue k =
      connectorCue k.castSucc + privateCue k := by
  unfold withoutForwardConnectorCue connectorCue privateCue
    IncreasingBond.cue connectorBond privateBond bondCue leftArm
  rw [reciprocalBondCue_comm]
  simp

theorem withoutPrivateSpokeCue_eq_geometry {m : ℕ} (k : Task m) :
    withoutPrivateSpokeCue k =
      connectorCue k.castSucc + connectorCue k.succ := by
  unfold withoutPrivateSpokeCue connectorCue IncreasingBond.cue connectorBond
    bondCue leftArm rightArm
  rw [reciprocalBondCue_comm (center k) (connectorLeft k.castSucc)]
  simp

theorem withoutForwardConnectorCue_gram {m : ℕ} (k j : Task m) :
    inner ℝ (withoutForwardConnectorCue k) (maskCue j) =
      if j = k then 4 else if j.val + 1 = k.val then 2 else 0 := by
  rw [withoutForwardConnectorCue_eq_geometry, maskCue_eq_starCue]
  unfold starCue
  simp only [inner_add_left, inner_add_right,
    connectorCue_inner_connectorCue, privateCue_inner_privateCue,
    connectorCue_inner_privateCue, privateCue_inner_connectorCue,
    task_castSucc_eq_succ_iff]
  by_cases hjk : j = k
  · subst j
    simp
    norm_num
  · have hval : j.val ≠ k.val := fun h => hjk (Fin.ext h)
    have hkval : k.val ≠ j.val := hval.symm
    by_cases hprev : j.val + 1 = k.val
    · simp [hjk, hkval, hprev, Fin.ext_iff]
    · have hprev' : k.val ≠ j.val + 1 := fun h => hprev h.symm
      simp [hjk, hkval, hprev, hprev', Fin.ext_iff]

theorem withoutPrivateSpokeCue_gram {m : ℕ} (k j : Task m) :
    inner ℝ (withoutPrivateSpokeCue k) (maskCue j) =
      if j = k then 4
      else if j.val + 1 = k.val ∨ k.val + 1 = j.val then 2 else 0 := by
  rw [withoutPrivateSpokeCue_eq_geometry, maskCue_eq_starCue]
  unfold starCue
  simp only [inner_add_left, inner_add_right,
    connectorCue_inner_connectorCue, connectorCue_inner_privateCue,
    task_castSucc_eq_succ_iff, task_succ_eq_castSucc_iff]
  by_cases hjk : j = k
  · subst j
    simp
    norm_num
  · have hval : j.val ≠ k.val := fun h => hjk (Fin.ext h)
    have hkval : k.val ≠ j.val := hval.symm
    by_cases hprev : j.val + 1 = k.val
    · have hnext : k.val + 1 ≠ j.val := by omega
      simp [hjk, hkval, hprev, hnext, Fin.ext_iff]
    · by_cases hnext : k.val + 1 = j.val
      · have hprev' : k.val ≠ j.val + 1 := fun h => hprev h.symm
        simp [hjk, hkval, hprev, hprev', hnext, Fin.ext_iff]
      · have hprev' : k.val ≠ j.val + 1 := fun h => hprev h.symm
        simp [hjk, hkval, hprev, hprev', hnext, Fin.ext_iff]

theorem couplingVec_twoBondWrite_eq_add_smul {n : ℕ}
    (field : CouplingField n) (center x y : Fin n)
    (hcx : center ≠ x) (hcy : center ≠ y) (hxy : x ≠ y)
    (hsym : ∀ i j, field i j = field j i)
    (hsame : field center y = field center x) (newValue : ℝ) :
    couplingVec
        (setReciprocalBond
          (setReciprocalBond field center x newValue) center y newValue) =
      couplingVec field + (newValue - field center x) •
        (reciprocalBondCue center x + reciprocalBondCue center y) := by
  let firstField := setReciprocalBond field center x newValue
  have hfirstSym : ∀ i j, firstField i j = firstField j i :=
    setReciprocalBond_symmetric_of_symmetric field center x newValue hsym
  have hy : firstField center y = field center y := by
    simp [firstField, setReciprocalBond, hcx, hxy.symm]
  have hfirst := couplingVec_setReciprocalBond_eq_add_smul
    field hcx hsym newValue
  have hsecond := couplingVec_setReciprocalBond_eq_add_smul
    firstField hcy hfirstSym newValue
  change couplingVec (setReciprocalBond firstField center y newValue) = _
  rw [hsecond, hfirst, hy, hsame]
  module

theorem couplingVec_threeBondWrite_eq_add_smul {n : ℕ}
    (field : CouplingField n) (center x y z : Fin n)
    (hcx : center ≠ x) (hcy : center ≠ y) (hcz : center ≠ z)
    (hxy : x ≠ y) (hxz : x ≠ z) (hyz : y ≠ z)
    (hsym : ∀ i j, field i j = field j i)
    (hy : field center y = field center x)
    (hz : field center z = field center x) (newValue : ℝ) :
    couplingVec
        (setReciprocalBond
          (setReciprocalBond
            (setReciprocalBond field center x newValue)
            center y newValue)
          center z newValue) =
      couplingVec field + (newValue - field center x) •
        (reciprocalBondCue center x + reciprocalBondCue center y +
          reciprocalBondCue center z) := by
  let firstField := setReciprocalBond field center x newValue
  let secondField := setReciprocalBond firstField center y newValue
  have hfirstSym : ∀ i j, firstField i j = firstField j i :=
    setReciprocalBond_symmetric_of_symmetric field center x newValue hsym
  have hsecondSym : ∀ i j, secondField i j = secondField j i :=
    setReciprocalBond_symmetric_of_symmetric firstField center y newValue
      hfirstSym
  have hzSecond : secondField center z = field center z := by
    simp [secondField, firstField, setReciprocalBond, hcx, hcy,
      hxz.symm, hyz.symm]
  have htwo := couplingVec_twoBondWrite_eq_add_smul field center x y
    hcx hcy hxy hsym hy newValue
  have hthird := couplingVec_setReciprocalBond_eq_add_smul
    secondField hcz hsecondSym newValue
  change couplingVec (setReciprocalBond secondField center z newValue) = _
  rw [hthird, htwo, hzSecond, hz]
  module

theorem selectedTaskCLREuler_ready_exact {m : ℕ} (k : Task m)
    (field : CouplingField (2 * m + 2))
    (hleft : field (center k) (leftArm k) = taskBaseNat k.val)
    (hprivate : field (center k) (spoke k) = taskBaseNat k.val)
    (hright : field (center k) (rightArm k) = taskBaseNat k.val) :
    selectedTaskCLREuler k field =
      setReciprocalBond
        (setReciprocalBond
          (setReciprocalBond field (center k) (leftArm k)
            (taskBaseNat (k.val + 1)))
          (center k) (spoke k) (taskBaseNat (k.val + 1)))
        (center k) (rightArm k) (taskBaseNat (k.val + 1)) := by
  rcases star_arms_pairwise_ne k with ⟨hls, hlr, hsr⟩
  have hcl : center k ≠ leftArm k := (leftArm_ne_center k).symm
  have hcs : center k ≠ spoke k := center_ne_spoke k
  have hcr : center k ≠ rightArm k := center_ne_rightArm k
  have halignLeft := phaseClamp_alignment k (leftArm k) (Or.inl rfl)
  have halignSpoke := phaseClamp_alignment k (spoke k) (Or.inr (Or.inl rfl))
  have halignRight := phaseClamp_alignment k (rightArm k) (Or.inr (Or.inr rfl))
  have hspokeAfterLeft :
      setReciprocalBond field (center k) (leftArm k)
          (taskBaseNat (k.val + 1)) (center k) (spoke k) =
        taskBaseNat k.val := by
    simp [setReciprocalBond, hcl, hls.symm, hprivate]
  have hrightAfterTwo :
      setReciprocalBond
          (setReciprocalBond field (center k) (leftArm k)
            (taskBaseNat (k.val + 1)))
          (center k) (spoke k) (taskBaseNat (k.val + 1))
          (center k) (rightArm k) = taskBaseNat k.val := by
    simp [setReciprocalBond, hcl, hcs, hlr.symm, hsr.symm, hright]
  unfold selectedTaskCLREuler selectedThreeBondStarCLREuler
  rw [selectedReciprocalCLREuler_toggle k _ (leftArm k) hleft halignLeft]
  rw [selectedReciprocalCLREuler_toggle k _ (spoke k)
    hspokeAfterLeft halignSpoke]
  rw [selectedReciprocalCLREuler_toggle k _ (rightArm k)
    hrightAfterTwo halignRight]

theorem selectedTaskCLREuler_ready_representation {m : ℕ} (k : Task m)
    (field : CouplingField (2 * m + 2))
    (hsym : ∀ i j, field i j = field j i)
    (hleft : field (center k) (leftArm k) = taskBaseNat k.val)
    (hprivate : field (center k) (spoke k) = taskBaseNat k.val)
    (hright : field (center k) (rightArm k) = taskBaseNat k.val)
    (herror : addressedTargetError (targetReadout k) (couplingVec field)
        (maskCue k) = taskSignNat k.val * d * 8) :
    couplingVec (selectedTaskCLREuler k field) =
      addressedDeltaUpdate commonGain (targetReadout k)
        (couplingVec field) (maskCue k) := by
  rw [selectedTaskCLREuler_ready_exact k field hleft hprivate hright]
  rcases star_arms_pairwise_ne k with ⟨hls, hlr, hsr⟩
  have hthree := couplingVec_threeBondWrite_eq_add_smul field
    (center k) (leftArm k) (spoke k) (rightArm k)
    (leftArm_ne_center k).symm (center_ne_spoke k) (center_ne_rightArm k)
    hls hlr hsr hsym (hprivate.trans hleft.symm) (hright.trans hleft.symm)
    (taskBaseNat (k.val + 1))
  rw [hthree, addressedDeltaUpdate, herror, hleft, taskBaseNat_succ]
  congr 1
  unfold commonGain maskCue threeBondStarCue
  module

def withoutForwardConnectorCLREuler {m : ℕ} (k : Task m)
    (field : CouplingField (2 * m + 2)) : CouplingField (2 * m + 2) :=
  selectedReciprocalCLREuler 1 cycleRadius 1 (phaseClamp k)
    (selectedReciprocalCLREuler 1 cycleRadius 1 (phaseClamp k) field
      (center k) (leftArm k))
    (center k) (spoke k)

def withoutPrivateSpokeCLREuler {m : ℕ} (k : Task m)
    (field : CouplingField (2 * m + 2)) : CouplingField (2 * m + 2) :=
  selectedReciprocalCLREuler 1 cycleRadius 1 (phaseClamp k)
    (selectedReciprocalCLREuler 1 cycleRadius 1 (phaseClamp k) field
      (center k) (leftArm k))
    (center k) (rightArm k)

theorem withoutForwardConnectorCLREuler_scheduled_exact {m : ℕ}
    (k : Task m) :
    withoutForwardConnectorCLREuler k (scheduledField k.castSucc) =
      setReciprocalBond
        (setReciprocalBond (scheduledField k.castSucc)
          (center k) (leftArm k) (taskBaseNat (k.val + 1)))
        (center k) (spoke k) (taskBaseNat (k.val + 1)) := by
  rcases star_arms_pairwise_ne k with ⟨hls, _, _⟩
  have hcl : center k ≠ leftArm k := (leftArm_ne_center k).symm
  have hcs : center k ≠ spoke k := center_ne_spoke k
  have halignLeft := phaseClamp_alignment k (leftArm k) (Or.inl rfl)
  have halignSpoke := phaseClamp_alignment k (spoke k) (Or.inr (Or.inl rfl))
  have hspoke :
      setReciprocalBond (scheduledField k.castSucc)
          (center k) (leftArm k) (taskBaseNat (k.val + 1))
          (center k) (spoke k) = taskBaseNat k.val := by
    simp [setReciprocalBond, hcl, hls.symm, privateLevelAt]
  unfold withoutForwardConnectorCLREuler
  rw [selectedReciprocalCLREuler_toggle k _ (leftArm k)
      (scheduledField_before_left k) halignLeft]
  rw [selectedReciprocalCLREuler_toggle k _ (spoke k) hspoke halignSpoke]

theorem withoutPrivateSpokeCLREuler_scheduled_exact {m : ℕ}
    (k : Task m) :
    withoutPrivateSpokeCLREuler k (scheduledField k.castSucc) =
      setReciprocalBond
        (setReciprocalBond (scheduledField k.castSucc)
          (center k) (leftArm k) (taskBaseNat (k.val + 1)))
        (center k) (rightArm k) (taskBaseNat (k.val + 1)) := by
  rcases star_arms_pairwise_ne k with ⟨_, hlr, _⟩
  have hcl : center k ≠ leftArm k := (leftArm_ne_center k).symm
  have hcr : center k ≠ rightArm k := center_ne_rightArm k
  have halignLeft := phaseClamp_alignment k (leftArm k) (Or.inl rfl)
  have halignRight := phaseClamp_alignment k (rightArm k) (Or.inr (Or.inr rfl))
  have hright :
      setReciprocalBond (scheduledField k.castSucc)
          (center k) (leftArm k) (taskBaseNat (k.val + 1))
          (center k) (rightArm k) = taskBaseNat k.val := by
    simp [setReciprocalBond, hcl, hlr.symm, scheduledField_before_right]
  unfold withoutPrivateSpokeCLREuler
  rw [selectedReciprocalCLREuler_toggle k _ (leftArm k)
      (scheduledField_before_left k) halignLeft]
  rw [selectedReciprocalCLREuler_toggle k _ (rightArm k) hright halignRight]

def withoutForwardConnectorField {m : ℕ} (k : Task m) :
    CouplingField (2 * m + 2) :=
  withoutForwardConnectorCLREuler k (actualField m k.val)

def withoutPrivateSpokeField {m : ℕ} (k : Task m) :
    CouplingField (2 * m + 2) :=
  withoutPrivateSpokeCLREuler k (actualField m k.val)

theorem withoutForwardConnectorField_eq_gatedUpdate {m : ℕ} (k : Task m) :
    couplingVec (withoutForwardConnectorField k) =
      gatedActuatorUpdate commonGain (targetReadout k)
        (couplingVec (actualField m k.val)) (maskCue k)
        (withoutForwardConnectorCue k) := by
  rw [withoutForwardConnectorField, actualField_before_eq_scheduled,
    withoutForwardConnectorCLREuler_scheduled_exact]
  have htwo := couplingVec_twoBondWrite_eq_add_smul
    (scheduledField k.castSucc) (center k) (leftArm k) (spoke k)
    (leftArm_ne_center k).symm (center_ne_spoke k)
    (star_arms_pairwise_ne k).1 (scheduledField_symmetric k.castSucc)
    (by rw [scheduledField_before_private, scheduledField_before_left])
    (taskBaseNat (k.val + 1))
  rw [htwo]
  unfold gatedActuatorUpdate
  have herr := scheduledError_selected_before k
  change addressedTargetError (targetReadout k)
      (couplingVec (scheduledField k.castSucc)) (maskCue k) = _ at herr
  rw [herr, scheduledField_before_left, taskBaseNat_succ]
  congr 1
  unfold commonGain withoutForwardConnectorCue
  module

theorem withoutPrivateSpokeField_eq_gatedUpdate {m : ℕ} (k : Task m) :
    couplingVec (withoutPrivateSpokeField k) =
      gatedActuatorUpdate commonGain (targetReadout k)
        (couplingVec (actualField m k.val)) (maskCue k)
        (withoutPrivateSpokeCue k) := by
  rw [withoutPrivateSpokeField, actualField_before_eq_scheduled,
    withoutPrivateSpokeCLREuler_scheduled_exact]
  have htwo := couplingVec_twoBondWrite_eq_add_smul
    (scheduledField k.castSucc) (center k) (leftArm k) (rightArm k)
    (leftArm_ne_center k).symm (center_ne_rightArm k)
    (star_arms_pairwise_ne k).2.1 (scheduledField_symmetric k.castSucc)
    (by rw [scheduledField_before_right, scheduledField_before_left])
    (taskBaseNat (k.val + 1))
  rw [htwo]
  unfold gatedActuatorUpdate
  have herr := scheduledError_selected_before k
  change addressedTargetError (targetReadout k)
      (couplingVec (scheduledField k.castSucc)) (maskCue k) = _ at herr
  rw [herr, scheduledField_before_left, taskBaseNat_succ]
  congr 1
  unfold commonGain withoutPrivateSpokeCue
  module

def withoutForwardConnectorError {m : ℕ} (k j : Task m) : ℝ :=
  addressedTargetError (targetReadout j)
    (couplingVec (withoutForwardConnectorField k)) (maskCue j)

def withoutPrivateSpokeError {m : ℕ} (k j : Task m) : ℝ :=
  addressedTargetError (targetReadout j)
    (couplingVec (withoutPrivateSpokeField k)) (maskCue j)

theorem withoutForwardConnectorError_closed {m : ℕ} (k j : Task m) :
    withoutForwardConnectorError k j = taskSignNat j.val * d *
      (if j.val ≤ k.val then 4 else 6) := by
  rw [withoutForwardConnectorError, withoutForwardConnectorField_eq_gatedUpdate,
    addressedTargetError_after_gatedActuatorUpdate]
  rw [actualField_before_eq_scheduled]
  change scheduledError k.castSucc j -
      commonGain * scheduledError k.castSucc k *
        inner ℝ (withoutForwardConnectorCue k) (maskCue j) = _
  rw [scheduledError_closed, scheduledError_selected_before,
    withoutForwardConnectorCue_gram]
  unfold commonGain kappa
  by_cases hjk : j = k
  · subst j
    simp
    ring
  · have hval : j.val ≠ k.val := fun h => hjk (Fin.ext h)
    by_cases hprev : j.val + 1 = k.val
    · have hsign : taskSignNat k.val = -taskSignNat j.val := by
        rw [← hprev]
        exact taskSignNat_succ j.val
      have hjle : j.val ≤ k.val := by omega
      simp [hjk, hprev, hsign, hjle]
      ring
    · by_cases hpast : j.val + 1 < k.val
      · have hjle : j.val ≤ k.val := by omega
        simp [hjk, hprev, hpast, hjle]
      · have hjnle : ¬ j.val ≤ k.val := by omega
        simp [hjk, hval, hprev, hpast, hjnle]

theorem withoutPrivateSpokeError_closed {m : ℕ} (k j : Task m) :
    withoutPrivateSpokeError k j = taskSignNat j.val * d *
      (if j.val ≤ k.val then 4 else if j.val = k.val + 1 then 8 else 6) := by
  rw [withoutPrivateSpokeError, withoutPrivateSpokeField_eq_gatedUpdate,
    addressedTargetError_after_gatedActuatorUpdate]
  rw [actualField_before_eq_scheduled]
  change scheduledError k.castSucc j -
      commonGain * scheduledError k.castSucc k *
        inner ℝ (withoutPrivateSpokeCue k) (maskCue j) = _
  rw [scheduledError_closed, scheduledError_selected_before,
    withoutPrivateSpokeCue_gram]
  unfold commonGain kappa
  by_cases hjk : j = k
  · subst j
    simp
    ring
  · have hval : j.val ≠ k.val := fun h => hjk (Fin.ext h)
    by_cases hprev : j.val + 1 = k.val
    · have hsign : taskSignNat k.val = -taskSignNat j.val := by
        rw [← hprev]
        exact taskSignNat_succ j.val
      have hjle : j.val ≤ k.val := by omega
      simp [hjk, hprev, hsign, hjle]
      ring
    · by_cases hnext : k.val + 1 = j.val
      · have hsign : taskSignNat k.val = -taskSignNat j.val := by
          have hs := taskSignNat_succ k.val
          rw [hnext] at hs
          linarith
        have hjnle : ¬ j.val ≤ k.val := by omega
        have hjnotlt : ¬ j.val + 1 < k.val := by omega
        simp [hjk, hval, hprev, hnext, hsign, hjnle,
          hjnotlt]
        ring
      · by_cases hpast : j.val + 1 < k.val
        · have hjle : j.val ≤ k.val := by omega
          simp [hjk, hprev, hnext, hpast, hjle]
        · have hjnle : ¬ j.val ≤ k.val := by omega
          have hnext' : j.val ≠ k.val + 1 := fun h => hnext h.symm
          simp [hjk, hval, hprev, hnext, hnext', hpast, hjnle]

theorem withoutForwardConnector_no_hot {m : ℕ} (k j : Task m) :
    ¬ isHot (withoutForwardConnectorField k) j := by
  change ¬ hotThreshold < |withoutForwardConnectorError k j|
  rw [withoutForwardConnectorError_closed]
  unfold hotThreshold
  split_ifs
  · rw [abs_taskSign_mul (by norm_num : (0 : ℝ) ≤ 4)]
    linarith [d_positive]
  · rw [abs_taskSign_mul (by norm_num : (0 : ℝ) ≤ 6)]
    linarith [d_positive]

theorem withoutForwardConnector_selector_halts {m : ℕ} (k : Task m) :
    selectUniqueHot (withoutForwardConnectorField k) = none := by
  classical
  have hnone : ¬ ∃! j, isHot (withoutForwardConnectorField k) j := by
    rintro ⟨j, hj, _⟩
    exact withoutForwardConnector_no_hot k j hj
  simp [selectUniqueHot, hnone]

theorem withoutPrivateSpoke_isHot_iff {m : ℕ} (k : Task m)
    (hnext : k.val + 1 < m) (j : Task m) :
    isHot (withoutPrivateSpokeField k) j ↔ j = nextTask k hnext := by
  change hotThreshold < |withoutPrivateSpokeError k j| ↔ _
  rw [withoutPrivateSpokeError_closed]
  unfold hotThreshold
  by_cases hle : j.val ≤ k.val
  · have hne : j ≠ nextTask k hnext := by
      intro h
      have := congrArg Fin.val h
      simp [nextTask] at this
      omega
    simp [hle, hne, abs_taskSign_mul (by norm_num : (0 : ℝ) ≤ 4)]
    linarith [d_positive]
  · by_cases hnextEq : j.val = k.val + 1
    · have heq : j = nextTask k hnext := Fin.ext hnextEq
      simp [heq,
        abs_taskSign_mul (by norm_num : (0 : ℝ) ≤ 8)]
      linarith [d_positive]
    · have hne : j ≠ nextTask k hnext := by
        intro h
        exact hnextEq (congrArg Fin.val h)
      simp [hle, hnextEq, hne,
        abs_taskSign_mul (by norm_num : (0 : ℝ) ≤ 6)]
      linarith [d_positive]

theorem withoutPrivateSpoke_selector_continues {m : ℕ} (k : Task m)
    (hnext : k.val + 1 < m) :
    selectUniqueHot (withoutPrivateSpokeField k) = some (nextTask k hnext) := by
  classical
  have hunique : ∃! j, isHot (withoutPrivateSpokeField k) j := by
    refine ⟨nextTask k hnext,
      (withoutPrivateSpoke_isHot_iff k hnext _).mpr rfl, ?_⟩
    intro j hj
    exact (withoutPrivateSpoke_isHot_iff k hnext j).mp hj
  unfold selectUniqueHot
  rw [dif_pos hunique]
  apply congrArg some
  exact (withoutPrivateSpoke_isHot_iff k hnext
    (Classical.choose hunique.exists)).mp
      (Classical.choose_spec hunique.exists)

theorem actualField_symmetric {m t : ℕ} (ht : t ≤ m) :
    ∀ i j, actualField m t i j = actualField m t j i := by
  simpa [actualField_eq_scheduledField_nat ht] using
    scheduledField_symmetric (⟨t, by omega⟩ : Stage m)

theorem withoutPrivateSpokeField_symmetric {m : ℕ} (k : Task m) :
    ∀ i j, withoutPrivateSpokeField k i j = withoutPrivateSpokeField k j i := by
  unfold withoutPrivateSpokeField withoutPrivateSpokeCLREuler
  apply selectedReciprocalCLREuler_symmetric
  apply selectedReciprocalCLREuler_symmetric
  exact actualField_symmetric (Nat.le_of_lt k.isLt)

theorem center_nextTask_eq_rightArm {m : ℕ} (k : Task m)
    (hnext : k.val + 1 < m) : center (nextTask k hnext) = rightArm k := by
  apply Fin.ext
  simp [center, rightArm, connectorRight, nextTask]

theorem leftArm_nextTask_eq_center {m : ℕ} (k : Task m)
    (hnext : k.val + 1 < m) : leftArm (nextTask k hnext) = center k := by
  apply Fin.ext
  simp [leftArm, connectorLeft, center, nextTask]
  omega

theorem withoutPrivateSpoke_next_left_ready {m : ℕ} (k : Task m)
    (hnext : k.val + 1 < m) :
    withoutPrivateSpokeField k (center (nextTask k hnext))
        (leftArm (nextTask k hnext)) = taskBaseNat (k.val + 1) := by
  rw [withoutPrivateSpokeField, actualField_before_eq_scheduled,
    withoutPrivateSpokeCLREuler_scheduled_exact,
    center_nextTask_eq_rightArm, leftArm_nextTask_eq_center]
  exact setReciprocalBond_reverse _ (center_ne_rightArm k) _

theorem withoutPrivateSpoke_next_private_ready {m : ℕ} (k : Task m)
    (hnext : k.val + 1 < m) :
    withoutPrivateSpokeField k (center (nextTask k hnext))
        (spoke (nextTask k hnext)) = taskBaseNat (k.val + 1) := by
  rw [withoutPrivateSpokeField, actualField_before_eq_scheduled,
    withoutPrivateSpokeCLREuler_scheduled_exact]
  have hotherRight :
      ¬ ((center (nextTask k hnext) = center k ∧
            spoke (nextTask k hnext) = rightArm k) ∨
          (center (nextTask k hnext) = rightArm k ∧
            spoke (nextTask k hnext) = center k)) := by
    simp only [center, spoke, rightArm, connectorRight, nextTask, Fin.mk.injEq]
    omega
  rw [setReciprocalBond_of_other _ _ hotherRight]
  have hotherLeft :
      ¬ ((center (nextTask k hnext) = center k ∧
            spoke (nextTask k hnext) = leftArm k) ∨
          (center (nextTask k hnext) = leftArm k ∧
            spoke (nextTask k hnext) = center k)) := by
    simp only [center, spoke, leftArm, connectorLeft, nextTask, Fin.mk.injEq]
    omega
  rw [setReciprocalBond_of_other _ _ hotherLeft]
  rw [scheduledField_private]
  simp [privateLevelAt, nextTask]

theorem withoutPrivateSpoke_next_right_ready {m : ℕ} (k : Task m)
    (hnext : k.val + 1 < m) :
    withoutPrivateSpokeField k (center (nextTask k hnext))
        (rightArm (nextTask k hnext)) = taskBaseNat (k.val + 1) := by
  rw [withoutPrivateSpokeField, actualField_before_eq_scheduled,
    withoutPrivateSpokeCLREuler_scheduled_exact]
  have hotherRight :
      ¬ ((center (nextTask k hnext) = center k ∧
            rightArm (nextTask k hnext) = rightArm k) ∨
          (center (nextTask k hnext) = rightArm k ∧
            rightArm (nextTask k hnext) = center k)) := by
    rintro (h | h)
    · exact center_ne_rightArm k
        (h.1.symm.trans (center_nextTask_eq_rightArm k hnext))
    · have hv := congrArg Fin.val h.2
      simp [rightArm, connectorRight, nextTask, center] at hv
      omega
  rw [setReciprocalBond_of_other _ _ hotherRight]
  have hotherLeft :
      ¬ ((center (nextTask k hnext) = center k ∧
            rightArm (nextTask k hnext) = leftArm k) ∨
          (center (nextTask k hnext) = leftArm k ∧
            rightArm (nextTask k hnext) = center k)) := by
    rintro (h | h)
    · exact center_ne_rightArm k
        (h.1.symm.trans (center_nextTask_eq_rightArm k hnext))
    · exact (star_arms_pairwise_ne k).2.1
        ((center_nextTask_eq_rightArm k hnext).symm.trans h.1).symm
  rw [setReciprocalBond_of_other _ _ hotherLeft]
  rw [show center (nextTask k hnext) =
      connectorLeft (nextTask k hnext).succ by
        exact (connectorLeft_succ (nextTask k hnext)).symm]
  rw [show rightArm (nextTask k hnext) =
      connectorRight (nextTask k hnext).succ by rfl]
  rw [scheduledField_connector]
  unfold connectorLevelAt
  simp only [Fin.val_succ, Fin.val_castSucc, nextTask_val]
  have hlt : ¬ (k.val + 1 + 1 < k.val) := by omega
  have hne : k.val + 1 + 1 ≠ k.val := by omega
  rw [if_neg hlt, if_neg hne]
  congr 1

def withoutPrivateSpokeFollowupField {m : ℕ} (k : Task m)
    (hnext : k.val + 1 < m) : CouplingField (2 * m + 2) :=
  selectedTaskCLREuler (nextTask k hnext) (withoutPrivateSpokeField k)

theorem withoutPrivateSpokeFollowup_representation {m : ℕ} (k : Task m)
    (hnext : k.val + 1 < m) :
    couplingVec (withoutPrivateSpokeFollowupField k hnext) =
      addressedDeltaUpdate commonGain (targetReadout (nextTask k hnext))
        (couplingVec (withoutPrivateSpokeField k)) (maskCue (nextTask k hnext)) := by
  unfold withoutPrivateSpokeFollowupField
  apply selectedTaskCLREuler_ready_representation
  · exact withoutPrivateSpokeField_symmetric k
  · exact withoutPrivateSpoke_next_left_ready k hnext
  · exact withoutPrivateSpoke_next_private_ready k hnext
  · exact withoutPrivateSpoke_next_right_ready k hnext
  · change withoutPrivateSpokeError k (nextTask k hnext) = _
    rw [withoutPrivateSpokeError_closed]
    have hnle : ¬ (nextTask k hnext).val ≤ k.val := by
      change ¬ k.val + 1 ≤ k.val
      omega
    have heq : (nextTask k hnext).val = k.val + 1 := rfl
    rw [if_neg hnle, if_pos heq]

theorem withoutPrivateSpokeFollowup_previous_error {m : ℕ} (k : Task m)
    (hnext : k.val + 1 < m) :
    addressedTargetError (targetReadout k)
        (couplingVec (withoutPrivateSpokeFollowupField k hnext)) (maskCue k) =
      taskSignNat k.val * d * 6 := by
  rw [withoutPrivateSpokeFollowup_representation,
    addressedTargetError_after_other_delta]
  have hk : withoutPrivateSpokeError k k = taskSignNat k.val * d * 4 := by
    rw [withoutPrivateSpokeError_closed]
    simp
  have hn : withoutPrivateSpokeError k (nextTask k hnext) =
      taskSignNat (k.val + 1) * d * 8 := by
    rw [withoutPrivateSpokeError_closed]
    have hnle : ¬ (nextTask k hnext).val ≤ k.val := by
      change ¬ k.val + 1 ≤ k.val
      omega
    have heq : (nextTask k hnext).val = k.val + 1 := rfl
    rw [if_neg hnle, if_pos heq]
    simp [nextTask]
  change withoutPrivateSpokeError k k -
      commonGain * withoutPrivateSpokeError k (nextTask k hnext) *
        inner ℝ (maskCue (nextTask k hnext)) (maskCue k) = _
  have hover : inner ℝ (maskCue (nextTask k hnext)) (maskCue k) = 2 := by
    rw [maskCue_gram]
    have hne : nextTask k hnext ≠ k := by
      intro h
      have := congrArg Fin.val h
      simp [nextTask] at this
    rw [if_neg hne]
    have hadj : (nextTask k hnext).val + 1 = k.val ∨
        k.val + 1 = (nextTask k hnext).val := Or.inr rfl
    rw [if_pos hadj]
  rw [hk, hn, hover]
  rw [taskSignNat_succ]
  unfold commonGain
  ring

theorem withoutPrivateSpoke_erases_retention {m : ℕ} (k : Task m)
    (hk0 : 0 < k.val) (hnext : k.val + 1 < m) :
    |addressedTargetError (targetReadout k)
        (couplingVec (withoutPrivateSpokeFollowupField k hnext)) (maskCue k)| =
      |scheduledError (0 : Stage m) k| := by
  rw [withoutPrivateSpokeFollowup_previous_error,
    abs_scheduled_initial_error]
  have hkne : k.val ≠ 0 := by omega
  simp [hkne, abs_taskSign_mul (by norm_num : (0 : ℝ) ≤ 6)]
  ring

/-! ## Exact aggregate squared-error ledger -/

/-- Unnormalised sum of squared task residuals.  It is deliberately not named
half-loss or MSE. -/
def aggregateScheduledSquaredError {m : ℕ} (t : Stage m) : ℝ :=
  ∑ k : Task m, scheduledError t k ^ 2

def kappaSquareSum {m : ℕ} (t : Stage m) : ℝ :=
  ∑ k : Task m, kappa t k ^ 2

theorem scheduledError_sq {m : ℕ} (t : Stage m) (k : Task m) :
    scheduledError t k ^ 2 = d ^ 2 * kappa t k ^ 2 := by
  rw [scheduledError_closed]
  calc
    (taskSignNat k.val * d * kappa t k) ^ 2 =
        taskSignNat k.val ^ 2 * d ^ 2 * kappa t k ^ 2 := by ring
    _ = d ^ 2 * kappa t k ^ 2 := by rw [taskSignNat_sq]; ring

theorem aggregateScheduledSquaredError_eq_d_sq_mul {m : ℕ} (t : Stage m) :
    aggregateScheduledSquaredError t = d ^ 2 * kappaSquareSum t := by
  unfold aggregateScheduledSquaredError kappaSquareSum
  simp_rw [scheduledError_sq]
  rw [Finset.mul_sum]

@[simp] theorem kappa_succ_succ {m : ℕ} (t : Stage m) (k : Task m) :
    kappa t.succ k.succ = kappa t k := by
  unfold kappa
  change (if k.val + 1 + 1 < t.val + 1 then 4
    else if k.val + 1 + 1 = t.val + 1 then 2
    else if k.val + 1 = t.val + 1 then 8 else 6) =
      (if k.val + 1 < t.val then 4
      else if k.val + 1 = t.val then 2
      else if k.val = t.val then 8 else 6)
  simp only [Nat.add_lt_add_iff_right, Nat.add_right_cancel_iff]

@[simp] theorem kappa_zero_succ_sq {m : ℕ} (t : Stage m) :
    kappa t.succ (0 : DegreeThreeStarChain.Task (m + 1)) ^ 2 =
      if t.val = 0 then 4 else 16 := by
  unfold kappa
  change (if 0 + 1 < t.val + 1 then 4
    else if 0 + 1 = t.val + 1 then 2
    else if 0 = t.val + 1 then 8 else 6) ^ 2 =
      if t.val = 0 then 4 else 16
  split_ifs <;> norm_num <;> omega

theorem kappaSquareSum_succ {m : ℕ} (t : Stage m) :
    kappaSquareSum t.succ =
      (if t.val = 0 then 4 else 16) + kappaSquareSum t := by
  unfold kappaSquareSum
  rw [Fin.sum_univ_succ, kappa_zero_succ_sq]
  simp only [kappa_succ_succ]

theorem kappaSquareSum_initial {m : ℕ} (hm : 0 < m) :
    kappaSquareSum (0 : Stage m) = (36 : ℝ) * (m : ℝ) + 28 := by
  obtain ⟨n, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : m ≠ 0)
  unfold kappaSquareSum
  rw [Fin.sum_univ_succ]
  simp [kappa, Finset.sum_const, nsmul_eq_mul]
  ring

/-- Removing one head task and shifting the stage preserves every tail
coefficient.  Repeating this gives the complete interior and terminal census. -/
theorem kappaSquareSum_offset (n r : ℕ) :
    kappaSquareSum
        (⟨r + 1, by omega⟩ : Stage (n + r + 1)) =
      16 * (r : ℝ) + 4 + kappaSquareSum (0 : Stage n) := by
  induction r with
  | zero =>
      have h := kappaSquareSum_succ (m := n) (0 : Stage n)
      simpa using h
  | succ r ih =>
      let current : Stage (n + r + 1) := ⟨r + 1, by omega⟩
      have h := kappaSquareSum_succ current
      have hnonzero : current.val ≠ 0 := by
        dsimp [current]
        simp
      rw [if_neg hnonzero] at h
      calc
        kappaSquareSum
            (⟨r + 1 + 1, by omega⟩ : Stage (n + (r + 1) + 1)) =
          kappaSquareSum current.succ := by
            congr 1
        _ = 16 + kappaSquareSum current := h
        _ = 16 * ((r + 1 : ℕ) : ℝ) + 4 +
            kappaSquareSum (0 : Stage n) := by
          dsimp [current]
          rw [ih]
          push_cast
          ring

theorem aggregateScheduledSquaredError_initial {m : ℕ} (hm : 0 < m) :
    aggregateScheduledSquaredError (0 : Stage m) =
      ((36 : ℝ) * (m : ℝ) + 28) * d ^ 2 := by
  rw [aggregateScheduledSquaredError_eq_d_sq_mul,
    kappaSquareSum_initial hm]
  ring

/-- Every strict interior stage, parameterised by `r` completed tasks before
the current one and `n>0` tasks remaining including it. -/
theorem aggregateScheduledSquaredError_interior (n r : ℕ) (hn : 0 < n) :
    aggregateScheduledSquaredError
        (⟨r + 1, by omega⟩ : Stage (n + r + 1)) =
      ((36 : ℝ) * ((n + r + 1 : ℕ) : ℝ) + 16 -
          20 * ((r + 1 : ℕ) : ℝ)) * d ^ 2 := by
  rw [aggregateScheduledSquaredError_eq_d_sq_mul,
    kappaSquareSum_offset, kappaSquareSum_initial hn]
  push_cast
  ring

theorem aggregateScheduledSquaredError_terminal {m : ℕ} (hm : 0 < m) :
    aggregateScheduledSquaredError (Fin.last m) =
      ((16 : ℝ) * (m : ℝ) - 12) * d ^ 2 := by
  obtain ⟨r, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : m ≠ 0)
  rw [aggregateScheduledSquaredError_eq_d_sq_mul]
  have hkappaTerminal :
      kappaSquareSum (Fin.last (r + 1) : Stage (r + 1)) =
        16 * (r : ℝ) + 4 := by
    unfold kappaSquareSum
    rw [Fin.sum_univ_castSucc]
    have htail :
        (∑ k : Fin r,
          kappa (Fin.last (r + 1) : Stage (r + 1)) k.castSucc ^ 2) =
          ∑ _k : Fin r, (16 : ℝ) := by
      apply Finset.sum_congr rfl
      intro k _
      unfold kappa
      have hlt : k.castSucc.val + 1 <
          (Fin.last (r + 1) : Stage (r + 1)).val := by
        simp only [Fin.val_castSucc, Fin.val_last]
        omega
      rw [if_pos hlt]
      norm_num
    rw [htail]
    have hlastKappa :
        kappa (Fin.last (r + 1) : Stage (r + 1)) (Fin.last r) ^ 2 = 4 := by
      unfold kappa
      simp [Fin.val_last]
      norm_num
    rw [hlastKappa]
    simp [Finset.sum_const, nsmul_eq_mul]
    ring
  rw [hkappaTerminal]
  push_cast
  ring

theorem aggregateScheduledSquaredError_total_drop {m : ℕ} (hm : 0 < m) :
    aggregateScheduledSquaredError (0 : Stage m) -
        aggregateScheduledSquaredError (Fin.last m) =
      ((20 : ℝ) * (m : ℝ) + 40) * d ^ 2 := by
  rw [aggregateScheduledSquaredError_initial hm,
    aggregateScheduledSquaredError_terminal hm]
  ring

def aggregateActualSquaredError (m t : ℕ) : ℝ :=
  ∑ k : Task m,
    addressedTargetError (targetReadout k)
      (couplingVec (actualField m t)) (maskCue k) ^ 2

theorem aggregateActualSquaredError_eq_scheduled {m : ℕ} (t : Stage m) :
    aggregateActualSquaredError m t.val = aggregateScheduledSquaredError t := by
  rw [aggregateActualSquaredError, aggregateScheduledSquaredError,
    actualField_eq_scheduledField]
  rfl

theorem aggregateActualSquaredError_eq_scheduled_nat {m t : ℕ}
    (ht : t ≤ m) :
    aggregateActualSquaredError m t =
      aggregateScheduledSquaredError (⟨t, by omega⟩ : Stage m) := by
  simpa using aggregateActualSquaredError_eq_scheduled
    (⟨t, by omega⟩ : Stage m)

theorem aggregateActualSquaredError_initial {m : ℕ} (hm : 0 < m) :
    aggregateActualSquaredError m 0 =
      ((36 : ℝ) * (m : ℝ) + 28) * d ^ 2 := by
  rw [aggregateActualSquaredError_eq_scheduled_nat (m := m) (t := 0) (by omega)]
  exact aggregateScheduledSquaredError_initial hm

theorem aggregateActualSquaredError_terminal {m : ℕ} (hm : 0 < m) :
    aggregateActualSquaredError m m =
      ((16 : ℝ) * (m : ℝ) - 12) * d ^ 2 := by
  have hlast : (⟨m, by omega⟩ : Stage m) = Fin.last m := by ext; simp
  rw [aggregateActualSquaredError_eq_scheduled_nat (m := m) (t := m) le_rfl,
    hlast]
  exact aggregateScheduledSquaredError_terminal hm

theorem aggregateActualSquaredError_total_drop {m : ℕ} (hm : 0 < m) :
    aggregateActualSquaredError m 0 - aggregateActualSquaredError m m =
      ((20 : ℝ) * (m : ℝ) + 40) * d ^ 2 := by
  rw [aggregateActualSquaredError_initial hm,
    aggregateActualSquaredError_terminal hm]
  ring

theorem aggregateActualSquaredError_terminal_lt_initial {m : ℕ}
    (hm : 0 < m) :
    aggregateActualSquaredError m m < aggregateActualSquaredError m 0 := by
  have hmR : (0 : ℝ) < (m : ℝ) := by exact_mod_cast hm
  have hd2 : 0 < d ^ 2 := sq_pos_of_pos d_positive
  have hdrop := aggregateActualSquaredError_total_drop hm
  nlinarith

/-! ## Literal scale regressions: n=4, n=8, and n=100 -/

theorem n4_actual_initial_squared_error :
    aggregateActualSquaredError 1 0 = 64 * d ^ 2 := by
  rw [aggregateActualSquaredError_initial (by norm_num : 0 < 1)]
  norm_num

theorem n4_actual_terminal_squared_error :
    aggregateActualSquaredError 1 1 = 4 * d ^ 2 := by
  rw [aggregateActualSquaredError_terminal (by norm_num : 0 < 1)]
  norm_num

theorem n4_actual_selector_then_halts :
    selectUniqueHot (actualField 1 0) = some (0 : Task 1) ∧
      selectUniqueHot (actualField 1 1) = none := by
  exact ⟨actual_selection (0 : Task 1), actual_terminal_selector_none⟩

theorem n8_error_trace :
    (scheduledError (0 : Stage 3) 0,
        scheduledError (0 : Stage 3) 1,
        scheduledError (0 : Stage 3) 2) =
      (8 * d, -6 * d, 6 * d) ∧
    (scheduledError (1 : Stage 3) 0,
        scheduledError (1 : Stage 3) 1,
        scheduledError (1 : Stage 3) 2) =
      (2 * d, -8 * d, 6 * d) ∧
    (scheduledError (2 : Stage 3) 0,
        scheduledError (2 : Stage 3) 1,
        scheduledError (2 : Stage 3) 2) =
      (4 * d, -2 * d, 8 * d) ∧
    (scheduledError (3 : Stage 3) 0,
        scheduledError (3 : Stage 3) 1,
        scheduledError (3 : Stage 3) 2) =
      (4 * d, -4 * d, 2 * d) := by
  norm_num [scheduledError_closed, kappa, taskSignNat, taskEven, mul_comm]

theorem n8_squared_error_trace :
    aggregateActualSquaredError 3 0 = 136 * d ^ 2 ∧
    aggregateActualSquaredError 3 1 = 104 * d ^ 2 ∧
    aggregateActualSquaredError 3 2 = 84 * d ^ 2 ∧
    aggregateActualSquaredError 3 3 = 36 * d ^ 2 := by
  constructor
  · rw [aggregateActualSquaredError_initial (by norm_num : 0 < 3)]
    norm_num
  constructor
  · rw [aggregateActualSquaredError_eq_scheduled_nat
      (m := 3) (t := 1) (by norm_num)]
    rw [aggregateScheduledSquaredError_interior 2 0 (by norm_num)]
    norm_num
  constructor
  · rw [aggregateActualSquaredError_eq_scheduled_nat
      (m := 3) (t := 2) (by norm_num)]
    rw [aggregateScheduledSquaredError_interior 1 1 (by norm_num)]
    norm_num
  · rw [aggregateActualSquaredError_terminal (by norm_num : 0 < 3)]
    norm_num

theorem n8_selector_cascade :
    selectUniqueHot (actualField 3 0) = some (0 : Task 3) ∧
    selectUniqueHot (actualField 3 1) = some (1 : Task 3) ∧
    selectUniqueHot (actualField 3 2) = some (2 : Task 3) ∧
    selectUniqueHot (actualField 3 3) = none := by
  exact ⟨actual_selection 0, actual_selection 1, actual_selection 2,
    actual_terminal_selector_none⟩

theorem n100_actual_initial_squared_error :
    aggregateActualSquaredError 49 0 = 1792 * d ^ 2 := by
  rw [aggregateActualSquaredError_initial (by norm_num : 0 < 49)]
  norm_num

theorem n100_actual_terminal_squared_error :
    aggregateActualSquaredError 49 49 = 772 * d ^ 2 := by
  rw [aggregateActualSquaredError_terminal (by norm_num : 0 < 49)]
  norm_num

theorem n100_actual_total_drop :
    aggregateActualSquaredError 49 0 - aggregateActualSquaredError 49 49 =
      1020 * d ^ 2 := by
  rw [n100_actual_initial_squared_error, n100_actual_terminal_squared_error]
  ring

theorem n100_initialCoupling_has_no_inert_site (x : Site 49) :
    ∃ y, 0 < initialCoupling 49 x y := initialCoupling_every_site_active x

def node_aggregateActualSquaredError_total_drop : NodeMeta :=
  { decl := ``aggregateActualSquaredError_total_drop, rung := 0, kind := .proven, root := .unrooted,
    title := "SIZE-PARAMETRIC STAR-CHAIN CLR ERROR LEDGER: for every positive task count m on the exact 2m+2-site degree-three tree, the fail-closed unique-hot executor recursively applies actual three-bond scalar CLR writes and decreases aggregate represented squared error by exactly (20m+40)d^2",
    paper := "OSCILLATORY_SYSTEM_REALIZATION Phase 42; generic degree-three star-chain CLR family" }

def sizeParametricStarChainCLRScope : String :=
  "the family is exact for every positive task count m on the 2m+2-site star-chain carrier and includes literal n=4, n=8, and n=100 regressions; every site of the actual initial coupling touches a positive physical bond, so the scale parameter is not inert padding; targetReadout, hotThreshold=7*d, and the parity-indexed phase clamp are fixed prospectively but co-calibrated to the Bessel-derived scalars b and d, not arbitrary targets or a target-derived relaxation law; selectUniqueHot is a fail-closed current-field represented-residual operator, and actualField recursively consumes its selected address in selectedTaskCLREuler; the closed scheduled field is comparison data whose equality to the actual executor is a theorem conclusion; commonGain=1/8 never drives the CLR actuator and is decoded only after the genuine field write; connector omission halts downstream routing, while private-spoke omission preserves the next route but erases prior strict retention after the follow-up; this is a finite operator-split construction, not a joint adaptive phase/coupling process, thermodynamic orientation theorem, arbitrary-topology theorem, arbitrary-target theorem, process limit, or runtime receipt"

end

end SizeParametricStarChainCLRWitness
end Foundation.Rung0
