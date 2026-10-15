/-
Rung 0 -- selected reciprocal CLR writes on the actual Kuramoto coupling field.

The scalar law in `CLR.lean` evolves one bond value.  This file lifts that
law, without adding a second update premise, to a reciprocal write on a
finite coupling matrix.  The post-field is definitionally an Euler step of
`clrDrift`; its represented addressed-update form is a theorem.

This is deliberately an operator-split coupling law.  A `Parameters` value
has an immutable coupling matrix, so a physical phase jump belongs to the
pre-update system and the derived field defines a new post-update
`Parameters` value.  Nothing here claims a joint all-time phase/coupling
process or that the target enters the bare CLR law.
-/
import Foundation.Rung0_Substrate.OscillatorProcessLearningBinding
import Foundation.Rung0_Substrate.ProjectedAscent
import Foundation.Rung0_Substrate.RetentionPlasticity

namespace Foundation.Rung0

open Foundation.Meta InnerProductSpace

namespace CLRCouplingFieldDynamics

noncomputable section

/-- A finite real coupling field. -/
abbrev CouplingField (n : ℕ) := Fin n → Fin n → ℝ

/-- The two directed matrix coordinates belonging to one reciprocal bond. -/
noncomputable def reciprocalBondCue {n : ℕ} (i j : Fin n) :
    EuclideanSpace ℝ (Fin n × Fin n) :=
  EuclideanSpace.single (i, j) (1 : ℝ) +
    EuclideanSpace.single (j, i) (1 : ℝ)

/-- Replace exactly the two directions of one off-diagonal reciprocal bond. -/
def setReciprocalBond {n : ℕ} (field : CouplingField n)
    (i j : Fin n) (value : ℝ) : CouplingField n :=
  fun a b ↦
    if (a = i ∧ b = j) ∨ (a = j ∧ b = i) then value else field a b

@[simp]
theorem setReciprocalBond_forward {n : ℕ} (field : CouplingField n)
    {i j : Fin n} (hij : i ≠ j) (value : ℝ) :
    setReciprocalBond field i j value i j = value := by
  simp [setReciprocalBond]

@[simp]
theorem setReciprocalBond_reverse {n : ℕ} (field : CouplingField n)
    {i j : Fin n} (hij : i ≠ j) (value : ℝ) :
    setReciprocalBond field i j value j i = value := by
  simp [setReciprocalBond]

theorem setReciprocalBond_of_other {n : ℕ} (field : CouplingField n)
    {i j a b : Fin n} (value : ℝ)
    (hother : ¬ ((a = i ∧ b = j) ∨ (a = j ∧ b = i))) :
    setReciprocalBond field i j value a b = field a b := by
  simp [setReciprocalBond, hother]

/-- One selected reciprocal Euler write of the existing scalar CLR law.
Both directions receive the same scalar value, and no other entry moves. -/
noncomputable def selectedReciprocalCLREuler {n : ℕ}
    (eta radius step : ℝ) (phase : EuclideanSpace ℝ (Fin n))
    (field : CouplingField n) (i j : Fin n) : CouplingField n :=
  setReciprocalBond field i j
    (field i j + step *
      clrDrift eta radius (Real.cos (phase i - phase j)) (field i j))

theorem selectedReciprocalCLREuler_symmetric {n : ℕ}
    (eta radius step : ℝ) (phase : EuclideanSpace ℝ (Fin n))
    (field : CouplingField n) (i j : Fin n)
    (hsym : ∀ a b, field a b = field b a) :
    ∀ a b, selectedReciprocalCLREuler eta radius step phase field i j a b =
      selectedReciprocalCLREuler eta radius step phase field i j b a := by
  intro a b
  unfold selectedReciprocalCLREuler setReciprocalBond
  by_cases hforward : (a = i ∧ b = j) ∨ (a = j ∧ b = i)
  · have hreverse : (b = i ∧ a = j) ∨ (b = j ∧ a = i) := by
      rcases hforward with h | h
      · exact Or.inr ⟨h.2, h.1⟩
      · exact Or.inl ⟨h.2, h.1⟩
    simp [hforward, hreverse]
  · have hreverse : ¬ ((b = i ∧ a = j) ∨ (b = j ∧ a = i)) := by
      intro h
      apply hforward
      rcases h with h | h
      · exact Or.inr ⟨h.2, h.1⟩
      · exact Or.inl ⟨h.2, h.1⟩
    simp [hforward, hreverse, hsym]

/-- The reciprocal-bond cue reads the sum of the two directed entries. -/
theorem priorReadout_couplingVec_reciprocalBondCue {n : ℕ}
    (field : CouplingField n) {i j : Fin n} (hij : i ≠ j)
    (hreciprocal : field j i = field i j) :
    priorReadout (couplingVec field) (reciprocalBondCue i j) =
      2 * field i j := by
  simp [priorReadout, reciprocalBondCue, inner_add_right,
    EuclideanSpace.inner_single_right, hreciprocal]
  ring

/-- Public field-to-addressed-update theorem.  Once the new reciprocal bond
value has the scalar delta displacement, the equality of the *entire actual
coupling vector* follows; all unselected matrix coordinates are forced to be
unchanged by `setReciprocalBond`.

This is an implication about a scalar arithmetic identity, not an after-field
premise.  Concrete witnesses below obtain that identity by unfolding
`clrDrift` in the definition of `selectedReciprocalCLREuler`. -/
theorem couplingVec_setReciprocalBond_eq_addressedDeltaUpdate {n : ℕ}
    (field : CouplingField n) {i j : Fin n} (hij : i ≠ j)
    (hreciprocal : field j i = field i j)
    (newValue rate target : ℝ)
    (hdelta : newValue - field i j = rate * (target - 2 * field i j)) :
    couplingVec (setReciprocalBond field i j newValue) =
      addressedDeltaUpdate rate target (couplingVec field)
        (reciprocalBondCue i j) := by
  have hreadout := priorReadout_couplingVec_reciprocalBondCue
    field hij hreciprocal
  rw [addressedDeltaUpdate, addressedTargetError, hreadout]
  ext p
  rcases p with ⟨a, b⟩
  by_cases hforward : a = i ∧ b = j
  · rcases hforward with ⟨rfl, rfl⟩
    simp [setReciprocalBond, reciprocalBondCue, hij]
    linarith
  · by_cases hreverse : a = j ∧ b = i
    · rcases hreverse with ⟨rfl, rfl⟩
      simp [setReciprocalBond, reciprocalBondCue, hij, hreciprocal]
      linarith
    · have hother :
          ¬ ((a = i ∧ b = j) ∨ (a = j ∧ b = i)) := by
          simp [hforward, hreverse]
      simp [setReciprocalBond, hother, reciprocalBondCue, hforward, hreverse]

/-- Scalar squared-error task on one nominated coupling target. -/
noncomputable def addressedCouplingLoss (target coupling : ℝ) : ℝ :=
  (coupling - target) ^ 2 / 2

theorem addressedCouplingLoss_hasDerivAt (target coupling : ℝ) :
    HasDerivAt (addressedCouplingLoss target) (coupling - target) coupling := by
  change HasDerivAt (fun K : ℝ ↦ (K - target) ^ 2 / 2)
    (coupling - target) coupling
  convert (((hasDerivAt_id coupling).sub_const target).pow 2).div_const 2 using 1 <;>
    simp only [id_eq] <;> ring

/-- Exact derivative of the addressed loss along an arbitrary coupling line. -/
theorem addressedCouplingLoss_alongLine_hasDerivAt
    (target coupling drift : ℝ) :
    HasDerivAt (fun t ↦ addressedCouplingLoss target (coupling + t * drift))
      ((coupling - target) * drift) 0 := by
  have hline : HasDerivAt (fun t : ℝ ↦ coupling + t * drift) drift 0 := by
    convert ((hasDerivAt_const (x := (0 : ℝ)) (c := coupling)).add
      ((hasDerivAt_id (x := (0 : ℝ))).mul_const drift)) using 1 <;> ring
  unfold addressedCouplingLoss
  convert ((hline.sub_const target).pow 2).div_const 2 using 1 <;>
    ring

/-- A target-independent direction cannot be a nonzero delta direction toward
two distinct targets.  This is the precise target-causality fence for bare
CLR: a target/nudge-to-alignment law is additional structure. -/
theorem one_drift_forbids_two_distinct_targets
    (drift rate coupling target₁ target₂ : ℝ) (hrate : rate ≠ 0)
    (htarget : target₁ ≠ target₂) :
    ¬ (drift = rate * (target₁ - coupling) ∧
      drift = rate * (target₂ - coupling)) := by
  rintro ⟨h₁, h₂⟩
  apply htarget
  apply sub_eq_zero.mp
  apply mul_left_cancel₀ hrate
  linarith

/-- A frozen represented field cannot equal a genuinely nonzero addressed
write.  This is the non-vacuous frozen-field ablation. -/
theorem frozen_field_forbids_nontrivial_addressedUpdate
    {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (state cue : V) (rate target : ℝ)
    (hrate : rate ≠ 0) (herror : addressedTargetError target state cue ≠ 0)
    (hcue : cue ≠ 0) :
    state ≠ addressedDeltaUpdate rate target state cue := by
  intro heq
  have hzero : (rate * addressedTargetError target state cue) • cue = 0 := by
    have := congrArg (fun v ↦ v - state) heq
    rw [addressedDeltaUpdate] at this
    have hreverse : 0 = (rate * addressedTargetError target state cue) • cue := by
      simpa only [sub_self, add_sub_cancel_left] using this
    exact hreverse.symm
  rcases smul_eq_zero.mp hzero with hscalar | hvector
  · exact (mul_ne_zero hrate herror) hscalar
  · exact hcue hvector

/-- Coupling-rooted form of the frozen-field impossibility. -/
theorem frozen_couplingVec_forbids_nontrivial_addressedUpdate {n : ℕ}
    (field : CouplingField n) (cue : EuclideanSpace ℝ (Fin n × Fin n))
    (rate target : ℝ) (hrate : rate ≠ 0)
    (herror : addressedTargetError target (couplingVec field) cue ≠ 0)
    (hcue : cue ≠ 0) :
    couplingVec field ≠
      addressedDeltaUpdate rate target (couplingVec field) cue :=
  frozen_field_forbids_nontrivial_addressedUpdate
    (couplingVec field) cue rate target hrate herror hcue

def node_selectedReciprocalCLREuler : NodeMeta :=
  { decl := ``selectedReciprocalCLREuler_symmetric, rung := 0, kind := .proven, root := .unrooted,
    title := "SELECTED RECIPROCAL CLR FIELD WRITE: the post-coupling matrix is definitionally one Euler step of the existing scalar CLR drift on the nominated bond, and reciprocal input remains reciprocal; no supplied after-field equality",
    paper := "two-timescale oscillator/coupling learning seam; immutable-Parameters boundary explicit" }

end

end CLRCouplingFieldDynamics
end Foundation.Rung0
