/-
Original Phase50: first-owner initialization and a derived actual CLR cascade.
The closed schedule is only a comparison object. Selector order, ready levels,
residual transport and terminal retention are conclusions.
-/
import Foundation.Rung0_Substrate.BoundedDegreeLearningGadgets

namespace Foundation.Rung0
namespace BoundedDegreeLearningGadgets

open InnerProductSpace CLRCouplingFieldDynamics
open SizeParametricStarChainCLRWitness
open Classical

noncomputable section
variable {n m e q D : ℕ}

def owners (g : ChainGeometry n m e q D) (edge : Fin e) : Finset (Fin m) :=
  Finset.univ.filter (fun k => edge ∈ g.mask k)

theorem owners_nonempty (g : ChainGeometry n m e q D) (edge : Fin e) :
    (owners g edge).Nonempty := by
  obtain ⟨k, hk⟩ := g.covers edge
  exact ⟨k, by simpa [owners] using hk⟩

def firstOwner (g : ChainGeometry n m e q D) (edge : Fin e) : Fin m :=
  (owners g edge).min' (owners_nonempty g edge)

theorem firstOwner_mem (g : ChainGeometry n m e q D) (edge : Fin e) :
    edge ∈ g.mask (firstOwner g edge) := by
  have h := Finset.min'_mem (owners g edge) (owners_nonempty g edge)
  simpa [owners, firstOwner] using h

theorem firstOwner_le (g : ChainGeometry n m e q D) (edge : Fin e)
    (k : Fin m) (hk : edge ∈ g.mask k) : firstOwner g edge ≤ k :=
  Finset.min'_le _ _ (by simpa [owners] using hk)

theorem shared_edge_consecutive (g : ChainGeometry n m e q D)
    {i j : Fin m} {edge : Fin e} (hi : edge ∈ g.mask i) (hj : edge ∈ g.mask j)
    (hne : i ≠ j) : i.val + 1 = j.val ∨ j.val + 1 = i.val := by
  have hc : 0 < (g.mask i ∩ g.mask j).card :=
    Finset.card_pos.mpr ⟨edge, Finset.mem_inter.mpr ⟨hi, hj⟩⟩
  rw [g.overlap i j hne] at hc
  split at hc
  · assumption
  · simp at hc

/-- At most the current task and its predecessor can own a selected edge;
this is derived from incidence, not an extra structural field. -/
theorem firstOwner_classify (g : ChainGeometry n m e q D) (edge : Fin e)
    (k : Fin m) (hk : edge ∈ g.mask k) :
    firstOwner g edge = k ∨ (firstOwner g edge).val + 1 = k.val := by
  by_cases heq : firstOwner g edge = k
  · exact Or.inl heq
  · have h := shared_edge_consecutive g (firstOwner_mem g edge) hk heq
    have hle := firstOwner_le g edge k hk
    right
    rcases h with h | h
    · exact h
    · have hle' : (firstOwner g edge).val ≤ k.val := hle
      omega

def fieldVector (g : ChainGeometry n m e q D) (values : Fin e → ℝ) : FieldVector n :=
  ∑ edge, values edge • edgeCue g edge

def edgeField (g : ChainGeometry n m e q D) (values : Fin e → ℝ) : CouplingField n :=
  fun x y => fieldVector g values (x, y)

@[simp] theorem couplingVec_edgeField (g : ChainGeometry n m e q D) (values : Fin e → ℝ) :
    couplingVec (edgeField g values) = fieldVector g values := by
  ext pair
  rfl

theorem edgeCue_forward (g : ChainGeometry n m e q D) (edge other : Fin e) :
    edgeCue g edge (g.left other, g.right other) = if edge = other then 1 else 0 := by
  by_cases heq : edge = other
  · subst other
    simp [edgeCue, reciprocalBondCue, PiLp.single_apply, (g.edge_lt edge).ne]
  · have hn := edge_not_matching g (Ne.symm heq)
    simp only [not_or] at hn
    simp [edgeCue, reciprocalBondCue, PiLp.single_apply, Prod.mk.injEq, heq, hn.1, hn.2]

@[simp] theorem edgeField_forward (g : ChainGeometry n m e q D)
    (values : Fin e → ℝ) (edge : Fin e) :
    edgeField g values (g.left edge) (g.right edge) = values edge := by
  simp [edgeField, fieldVector, Finset.sum_apply, edgeCue_forward]

theorem edgeCue_symmetric (g : ChainGeometry n m e q D) (edge : Fin e) (x y : Fin n) :
    edgeCue g edge (x, y) = edgeCue g edge (y, x) := by
  simp only [edgeCue, reciprocalBondCue, PiLp.add_apply, PiLp.single_apply]
  by_cases h1 : x = g.left edge <;> by_cases h2 : y = g.right edge <;>
    by_cases h3 : x = g.right edge <;> by_cases h4 : y = g.left edge <;>
      simp_all [Prod.mk.injEq]

theorem edgeField_symmetric (g : ChainGeometry n m e q D) (values : Fin e → ℝ)
    (x y : Fin n) : edgeField g values x y = edgeField g values y x := by
  simp only [edgeField, fieldVector, WithLp.ofLp_sum, Finset.sum_apply,
    PiLp.smul_apply, smul_eq_mul]
  apply Finset.sum_congr rfl
  intro edge _
  rw [edgeCue_symmetric]

theorem readout_edgeField (g : ChainGeometry n m e q D) (values : Fin e → ℝ)
    (k : Fin m) :
    priorReadout (couplingVec (edgeField g values)) (maskCue g k) =
      2 * ∑ edge ∈ g.mask k, values edge := by
  rw [couplingVec_edgeField]
  simp only [priorReadout, maskCue, inner_sum, fieldVector, sum_inner,
    real_inner_smul_left, edgeCue_inner]
  simp only [mul_ite, mul_zero, Finset.sum_ite_eq]
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro edge _
  simp
  ring

def initialLevel (g : ChainGeometry n m e q D) (edge : Fin e) : ℝ :=
  taskBaseNat (firstOwner g edge).val

def initialCoupling (g : ChainGeometry n m e q D) : CouplingField n :=
  edgeField g (initialLevel g)

def targetReadout (q : ℕ) (k : ℕ) : ℝ :=
  (q : ℝ) * (a + b) + ((q : ℝ) + 2) * taskSignNat k * d

def representedGain (q : ℕ) : ℝ := 1 / (2 * ((q : ℝ) + 1))
def hotThreshold (q : ℕ) : ℝ := (2 * (q : ℝ) + 1) * d

def residual (g : ChainGeometry n m e q D) (field : CouplingField n) (k : Fin m) : ℝ :=
  addressedTargetError (targetReadout q k.val) (couplingVec field) (maskCue g k)

def IsHot (g : ChainGeometry n m e q D) (field : CouplingField n) (k : Fin m) : Prop :=
  hotThreshold q < |residual g field k|

def selectUniqueHot (g : ChainGeometry n m e q D) (field : CouplingField n) : Option (Fin m) :=
  if h : ∃! k, IsHot g field k then some (Classical.choose h.exists) else none

def cascadeField (g : ChainGeometry n m e q D) : ℕ → CouplingField n
  | 0 => initialCoupling g
  | t + 1 => match selectUniqueHot g (cascadeField g t) with
    | none => cascadeField g t
    | some k => alignedMaskCLREuler g k (cascadeField g t)

def scheduledLevel (g : ChainGeometry n m e q D) (t : ℕ) (edge : Fin e) : ℝ :=
  initialLevel g edge +
    ∑ k : Fin m, if k.val < t ∧ edge ∈ g.mask k then taskSignNat k.val * d else 0

def scheduledField (g : ChainGeometry n m e q D) (t : ℕ) : CouplingField n :=
  edgeField g (scheduledLevel g t)

theorem targetReadout_eq_base (q k : ℕ) :
    targetReadout q k =
      2 * (q : ℝ) * taskBaseNat k + 2 * ((q : ℝ) + 1) * taskSignNat k * d := by
  by_cases hk : taskEven k <;>
    simp [targetReadout, taskBaseNat, taskSignNat, hk, d] <;> ring

@[simp] theorem scheduledField_zero (g : ChainGeometry n m e q D) :
    scheduledField g 0 = initialCoupling g := by
  unfold scheduledField initialCoupling
  congr 1
  funext edge
  simp [scheduledLevel]

theorem scheduledLevel_ready (g : ChainGeometry n m e q D) (k : Fin m)
    (edge : Fin e) (he : edge ∈ g.mask k) :
    scheduledLevel g k.val edge = taskBaseNat k.val := by
  rcases firstOwner_classify g edge k he with howner | hpred
  · have hz : ∑ j : Fin m,
        (if j.val < k.val ∧ edge ∈ g.mask j then taskSignNat j.val * d else 0) = 0 := by
      apply Finset.sum_eq_zero
      intro j _
      split_ifs with hj
      · have hjle := firstOwner_le g edge j hj.2
        rw [howner] at hjle
        have : k.val ≤ j.val := hjle
        omega
      · rfl
    rw [scheduledLevel, hz, add_zero, initialLevel, howner]
  · have hs : (∑ j : Fin m,
        if j.val < k.val ∧ edge ∈ g.mask j then taskSignNat j.val * d else 0) =
        taskSignNat (firstOwner g edge).val * d := by
      rw [Finset.sum_eq_single (firstOwner g edge)]
      · simp [firstOwner_mem, show (firstOwner g edge).val < k.val by omega]
      · intro j _ hj
        split_ifs with htest
        · have hle : (firstOwner g edge).val ≤ j.val := firstOwner_le g edge j htest.2
          have heq : j = firstOwner g edge := Fin.ext (by omega)
          exact (hj heq).elim
        · rfl
      · simp
    rw [scheduledLevel, hs, initialLevel, ← taskBaseNat_succ, hpred]

theorem scheduledLevel_succ (g : ChainGeometry n m e q D) (k : Fin m)
    (edge : Fin e) :
    scheduledLevel g (k.val + 1) edge = scheduledLevel g k.val edge +
      if edge ∈ g.mask k then taskSignNat k.val * d else 0 := by
  have ht (j : Fin m) :
      (if j.val < k.val + 1 ∧ edge ∈ g.mask j then taskSignNat j.val * d else 0) =
      (if j.val < k.val ∧ edge ∈ g.mask j then taskSignNat j.val * d else 0) +
      (if j = k then (if edge ∈ g.mask k then taskSignNat k.val * d else 0) else 0) := by
    by_cases heq : j = k
    · subst j; simp
    · have hval : j.val ≠ k.val := fun h => heq (Fin.ext h)
      have hlt : j.val < k.val + 1 ↔ j.val < k.val := by omega
      simp [heq, hlt]
  simp only [scheduledLevel, ht, Finset.sum_add_distrib]
  simp [add_assoc]

theorem fieldVector_add (g : ChainGeometry n m e q D) (u v : Fin e → ℝ) :
    fieldVector g (fun edge => u edge + v edge) = fieldVector g u + fieldVector g v := by
  simp [fieldVector, add_smul, Finset.sum_add_distrib]

theorem fieldVector_mask (g : ChainGeometry n m e q D) (k : Fin m) (c : ℝ) :
    fieldVector g (fun edge => if edge ∈ g.mask k then c else 0) = c • maskCue g k := by
  simp [fieldVector, ite_smul, Finset.sum_ite_mem, maskCue, Finset.smul_sum]

theorem scheduledField_step (g : ChainGeometry n m e q D) (k : Fin m) :
    couplingVec (scheduledField g (k.val + 1)) =
      couplingVec (scheduledField g k.val) + (taskSignNat k.val * d) • maskCue g k := by
  simp only [scheduledField, couplingVec_edgeField]
  have hfun : scheduledLevel g (k.val + 1) = fun edge => scheduledLevel g k.val edge +
      if edge ∈ g.mask k then taskSignNat k.val * d else 0 :=
    funext (scheduledLevel_succ g k)
  rw [hfun, fieldVector_add, fieldVector_mask]

theorem initialLevel_on_mask_zero (g : ChainGeometry n m e q D) (k : Fin m)
    (hk : k.val = 0) (edge : Fin e) (he : edge ∈ g.mask k) :
    initialLevel g edge = a := by
  rcases firstOwner_classify g edge k he with h | h
  · simp [initialLevel, h, hk]
  · omega

theorem initialLevel_on_mask_succ (g : ChainGeometry n m e q D) (p k : Fin m)
    (hpk : p.val + 1 = k.val) (edge : Fin e) (he : edge ∈ g.mask k) :
    initialLevel g edge = taskBaseNat k.val +
      if edge ∈ g.mask p then taskSignNat k.val * d else 0 := by
  by_cases hp : edge ∈ g.mask p
  · have hle : (firstOwner g edge).val ≤ p.val := firstOwner_le g edge p hp
    have ho : firstOwner g edge = p := by
      rcases firstOwner_classify g edge k he with h | h
      · have := congrArg Fin.val h
        omega
      · apply Fin.ext; omega
    simp only [initialLevel, ho, hp, ite_true]
    rw [← hpk, taskBaseNat_succ, taskSignNat_succ]
    ring

  · have ho : firstOwner g edge = k := by
      rcases firstOwner_classify g edge k he with h | h
      · exact h
      · have ho : firstOwner g edge = p := Fin.ext (by omega)
        exact (hp (ho ▸ firstOwner_mem g edge)).elim
    simp [initialLevel, ho, hp]

theorem initial_residual (g : ChainGeometry n m e q D) (k : Fin m) :
    residual g (initialCoupling g) k =
      (if k.val = 0 then 2 * ((q : ℝ) + 1) else 2 * (q : ℝ)) *
        taskSignNat k.val * d := by
  unfold residual addressedTargetError
  rw [initialCoupling, readout_edgeField, targetReadout_eq_base]
  by_cases hk : k.val = 0
  · have hs : (∑ edge ∈ g.mask k, initialLevel g edge) = (q : ℝ) * a := by
      rw [Finset.sum_congr rfl (fun edge he => initialLevel_on_mask_zero g k hk edge he)]
      simp [g.mask_card]
    rw [hs]
    simp [hk]
    ring
  · let p : Fin m := ⟨k.val - 1, by omega⟩
    have hpk : p.val + 1 = k.val := by dsimp [p]; omega
    have hne : k ≠ p := by intro heq; have := congrArg Fin.val heq; omega
    have hcard : (g.mask k ∩ g.mask p).card = 1 := by
      rw [g.overlap k p hne]
      simp [hpk]
    have hs : (∑ edge ∈ g.mask k, initialLevel g edge) =
        (q : ℝ) * taskBaseNat k.val + taskSignNat k.val * d := by
      rw [Finset.sum_congr rfl (fun edge he => initialLevel_on_mask_succ g p k hpk edge he),
        Finset.sum_add_distrib]
      simp only [Finset.sum_const, g.mask_card, nsmul_eq_mul]
      rw [← Finset.sum_filter]
      simp [Finset.filter_mem_eq_inter, hcard]
    rw [hs]
    simp only [hk, ite_false]
    ring

def residualCoefficient (q t j : ℕ) : ℝ :=
  if j + 1 < t then 4 else if j < t then 2
  else if j = t then 2 * ((q : ℝ) + 1) else 2 * (q : ℝ)

theorem residualCoefficient_step (q t j : ℕ) :
    residualCoefficient q (t + 1) j * taskSignNat j * d =
      residualCoefficient q t j * taskSignNat j * d - taskSignNat t * d *
        (if t = j then 2 * (q : ℝ) else if t + 1 = j ∨ j + 1 = t then 2 else 0) := by
  by_cases hcur : j = t
  · subst j
    simp [residualCoefficient]
    ring
  by_cases hnext : j = t + 1
  · subst j
    simp [residualCoefficient, taskSignNat_succ, show ¬ t + 1 < t by omega,
      show ¬ t + 1 + 1 < t by omega]
    ring
  by_cases hprev : j + 1 = t
  · subst t
    simp [residualCoefficient, taskSignNat_succ, show ¬ j + 1 + 1 = j by omega]
    ring
  have hlt : j < t + 1 ↔ j < t := by omega
  have hlt' : j + 1 < t + 1 ↔ j + 1 < t := by omega
  simp [residualCoefficient, hlt, hlt', hcur, hnext, hprev, Ne.symm hcur,
    Ne.symm hnext]

theorem scheduledResidual_step (g : ChainGeometry n m e q D) (k j : Fin m) :
    residual g (scheduledField g (k.val + 1)) j =
      residual g (scheduledField g k.val) j - taskSignNat k.val * d *
        inner ℝ (maskCue g k) (maskCue g j) := by
  unfold residual addressedTargetError
  rw [scheduledField_step]
  simp only [priorReadout, inner_add_left, real_inner_smul_left]
  ring

theorem scheduledResidual_closed (g : ChainGeometry n m e q D)
    (t : ℕ) (ht : t ≤ m) (j : Fin m) :
    residual g (scheduledField g t) j =
      residualCoefficient q t j.val * taskSignNat j.val * d := by
  induction t with
  | zero =>
      rw [scheduledField_zero, initial_residual]
      simp [residualCoefficient]
  | succ t ih =>
      let k : Fin m := ⟨t, by omega⟩
      have hstep := scheduledResidual_step g k j
      change residual g (scheduledField g (t + 1)) j = _ at hstep
      rw [hstep, ih (by omega), maskCue_gram_of_chainGeometry]
      have heq : k = j ↔ t = j.val := by simp [k, Fin.ext_iff]
      simpa only [heq, show k.val = t from rfl] using (residualCoefficient_step q t j.val).symm

theorem residualCoefficient_nonnegative (q t j : ℕ) :
    0 ≤ residualCoefficient q t j := by
  unfold residualCoefficient
  split_ifs <;> positivity

theorem scheduledResidual_abs (g : ChainGeometry n m e q D)
    (t : ℕ) (ht : t ≤ m) (j : Fin m) :
    |residual g (scheduledField g t) j| = residualCoefficient q t j.val * d := by
  rw [scheduledResidual_closed g t ht]
  rcases taskSignNat_eq_one_or_neg_one j.val with hs | hs <;>
    rw [hs] <;> simp [abs_mul, abs_of_nonneg (residualCoefficient_nonnegative q t j.val),
      abs_of_pos d_positive]

theorem scheduled_hot_iff (g : ChainGeometry n m e q D) (hq : 3 ≤ q)
    (t : ℕ) (ht : t ≤ m) (j : Fin m) : IsHot g (scheduledField g t) j ↔ j.val = t := by
  rw [IsHot, scheduledResidual_abs g t ht]
  have hq' : (3 : ℝ) ≤ q := by exact_mod_cast hq
  unfold hotThreshold residualCoefficient
  by_cases hj : j.val = t
  · subst t
    simp only [show ¬ j.val + 1 < j.val by omega, show ¬ j.val < j.val by omega,
      if_false, if_true, iff_true]
    have hd := d_positive
    nlinarith
  · have hd := d_positive
    simp only [hj, ite_false, iff_false]
    split_ifs <;> nlinarith

theorem selectUniqueHot_eq_some (g : ChainGeometry n m e q D) (field : CouplingField n)
    (k : Fin m) (hk : IsHot g field k) (hunique : ∀ j, IsHot g field j → j = k) :
    selectUniqueHot g field = some k := by
  have h : ∃! j, IsHot g field j := ⟨k, hk, hunique⟩
  unfold selectUniqueHot
  rw [dif_pos h]
  congr 1
  exact hunique _ (Classical.choose_spec h.exists)

theorem selectUniqueHot_eq_none (g : ChainGeometry n m e q D) (field : CouplingField n)
    (h : ∀ j, ¬ IsHot g field j) : selectUniqueHot g field = none := by
  unfold selectUniqueHot
  rw [dif_neg]
  rintro ⟨j, hj, _⟩
  exact h j hj

theorem scheduledSelector_current (g : ChainGeometry n m e q D) (hq : 3 ≤ q)
    (k : Fin m) : selectUniqueHot g (scheduledField g k.val) = some k := by
  apply selectUniqueHot_eq_some
  · exact (scheduled_hot_iff g hq k.val k.isLt.le k).mpr rfl
  · intro j hj
    exact Fin.ext ((scheduled_hot_iff g hq k.val k.isLt.le j).mp hj)

theorem scheduledSelector_terminal (g : ChainGeometry n m e q D) (hq : 3 ≤ q) :
    selectUniqueHot g (scheduledField g m) = none := by
  apply selectUniqueHot_eq_none
  intro j hj
  have := (scheduled_hot_iff g hq m le_rfl j).mp hj
  omega

theorem couplingVec_injective : Function.Injective (@couplingVec n) := by
  intro field other h
  funext x y
  exact congrArg (fun v => v (x, y)) h

theorem alignedMaskCLREuler_scheduled (g : ChainGeometry n m e q D) (k : Fin m) :
    alignedMaskCLREuler g k (scheduledField g k.val) = scheduledField g (k.val + 1) := by
  obtain ⟨phase, hphase⟩ := localAligned_nonempty g k
  have hsym : ∀ x y, scheduledField g k.val x y = scheduledField g k.val y x :=
    edgeField_symmetric g (scheduledLevel g k.val)
  have hready : ∀ edge ∈ g.mask k,
      scheduledField g k.val (g.left edge) (g.right edge) = taskBaseNat k.val := by
    intro edge he
    simpa [scheduledField] using scheduledLevel_ready g k edge he
  apply couplingVec_injective
  rw [← maskCLREuler_localAligned_eq g k phase _ hphase,
    maskCLREuler_selected_displacement g k phase (scheduledField g k.val)
      hsym hready hphase, scheduledField_step]

/-- The unique-hot executor is derived equal to the independent comparison
schedule, for every finite task length. -/
theorem cascadeField_eq_scheduledField (g : ChainGeometry n m e q D) (hq : 3 ≤ q)
    (t : ℕ) (ht : t ≤ m) : cascadeField g t = scheduledField g t := by
  induction t with
  | zero => simp [cascadeField]
  | succ t ih =>
      have hlt : t < m := by omega
      let k : Fin m := ⟨t, hlt⟩
      rw [cascadeField, ih (by omega), scheduledSelector_current g hq k]
      exact alignedMaskCLREuler_scheduled g k

theorem cascadeSelector_eq_current (g : ChainGeometry n m e q D) (hq : 3 ≤ q)
    (k : Fin m) : selectUniqueHot g (cascadeField g k.val) = some k := by
  rw [cascadeField_eq_scheduledField g hq k.val k.isLt.le, scheduledSelector_current g hq]

theorem cascadeField_selected_delta (g : ChainGeometry n m e q D) (hq : 3 ≤ q)
    (k : Fin m) (phase : GadgetPhase n) (haligned : LocalAligned g k phase) :
    maskCLREuler g k phase (cascadeField g k.val) = cascadeField g (k.val + 1) ∧
    couplingVec (cascadeField g (k.val + 1)) = couplingVec (cascadeField g k.val) +
      (representedGain q * residual g (cascadeField g k.val) k) • maskCue g k := by
  have hs := cascadeField_eq_scheduledField g hq k.val k.isLt.le
  have hs' := cascadeField_eq_scheduledField g hq (k.val + 1) k.isLt
  constructor
  · rw [hs, hs', maskCLREuler_localAligned_eq g k phase _ haligned,
      alignedMaskCLREuler_scheduled]
  · rw [hs, hs', scheduledField_step, scheduledResidual_closed g k.val k.isLt.le]
    have hq' : (0 : ℝ) < (q : ℝ) + 1 := by positivity
    congr 2
    simp [representedGain, residualCoefficient]
    field_simp

theorem cascadeResidual_closed (g : ChainGeometry n m e q D) (hq : 3 ≤ q)
    (t : ℕ) (ht : t ≤ m) (j : Fin m) :
    residual g (cascadeField g t) j = residualCoefficient q t j.val * taskSignNat j.val * d := by
  rw [cascadeField_eq_scheduledField g hq t ht, scheduledResidual_closed g t ht]

theorem cascade_terminal_retention (g : ChainGeometry n m e q D) (hq : 3 ≤ q) :
    selectUniqueHot g (cascadeField g m) = none ∧
    ∀ j : Fin m, |residual g (cascadeField g m) j| < hotThreshold q ∧
      |residual g (cascadeField g m) j| < |residual g (initialCoupling g) j| := by
  rw [cascadeField_eq_scheduledField g hq m le_rfl]
  constructor
  · exact scheduledSelector_terminal g hq
  · intro j
    rw [scheduledResidual_abs g m le_rfl, ← scheduledField_zero g,
      scheduledResidual_abs g 0 (Nat.zero_le m)]
    have hq' : (3 : ℝ) ≤ q := by exact_mod_cast hq
    have hj := j.isLt
    have hd := d_positive
    unfold residualCoefficient hotThreshold
    split_ifs <;> constructor <;> nlinarith

end
end BoundedDegreeLearningGadgets
end Foundation.Rung0
