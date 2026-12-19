import Foundation.Rung0_Substrate.GeneralizedDirectedLoheField
/- The living sensor's directed bonds have two site indices. An orthogonal
   change of the ambient chart acts on neither. A site permutation must act
   on both, and on each site's traces. Work in exact reals with measured
   driving traces. No assumption that their future values can be recovered
   from the bond matrix alone. -/
namespace Foundation.Rung0.ChiralSurvival

open scoped RealInnerProductSpace
noncomputable section

abbrev ChiralBonds (n : ℕ) := Fin n → Fin n → ℝ

def tangent {V : Type} [NormedAddCommGroup V] [InnerProductSpace ℝ V] (z v : V) :=
  v - ⟪z,v⟫ • z

variable {n : ℕ}

def SkewBonds (A : ChiralBonds n) := ∀ i j, A i j = -A j i

/-- One chronological sample. In the sensor, rate = γ_A dt, gain = η_A dt,
    u = excitation − fast, v = fast − slow, r is post-CLR site readiness. -/
structure ChiralStep (n : ℕ) where
  rate : ℝ
  gain : ℝ
  u : Fin n → ℝ
  v : Fin n → ℝ
  r : Fin n → ℝ

def ChiralStep.drive (s : ChiralStep n) (i j : Fin n) : ℝ :=
  s.gain * Real.sqrt (s.r i * s.r j) * (s.u i * s.v j - s.v i * s.u j)

def chiralStep (A : ChiralBonds n) (s : ChiralStep n) : ChiralBonds n :=
  fun i j => Real.exp (-s.rate) * A i j + s.drive i j

/-- In exact arithmetic skew projection and diagonal clearing are redundant. -/
theorem chiral_skew (A : ChiralBonds n) (h : SkewBonds A) (xs : List (ChiralStep n)) :
    SkewBonds (xs.foldl chiralStep A) ∧ ∀ i, xs.foldl chiralStep A i i = 0 := by
  induction xs generalizing A with
  | nil =>
    refine ⟨h, fun i => ?_⟩
    change A i i = 0
    linarith [h i i]
  | cons x xs ih =>
    refine ih (chiralStep A x) ?_
    intro i j
    rw [chiralStep, chiralStep, h i j, ChiralStep.drive, ChiralStep.drive,
      mul_comm (x.r j) (x.r i)]
    ring

def retention : List (ChiralStep n) → ℝ
  | [] => 1
  | s :: xs => retention xs * Real.exp (-s.rate)

/-- Each directed area carries the decay of the strictly later samples. -/
def lagSum : List (ChiralStep n) → ChiralBonds n
  | [] => fun _ _ => 0
  | s :: xs => fun i j => retention xs * s.drive i j + lagSum xs i j

theorem chiral_history (xs : List (ChiralStep n)) (A : ChiralBonds n) :
    0 < retention xs ∧ ∀ i j,
      xs.foldl chiralStep A i j = retention xs * A i j + lagSum xs i j := by
  induction xs generalizing A with
  | nil => simp [retention, lagSum]
  | cons x xs ih =>
    obtain ⟨pos,entry⟩ := ih (chiralStep A x)
    refine ⟨mul_pos pos (Real.exp_pos _), fun i j => ?_⟩
    rw [List.foldl_cons, entry, retention, lagSum, chiralStep]
    ring

/-- Different prefixes can cancel an initial distinction exactly. A common
    suffix of *drives and decay factors* cannot erase a remaining difference.
    Common external words alone do not imply common internal drives. -/
theorem chiral_separation (xs ys suffix : List (ChiralStep n)) (A B : ChiralBonds n) :
    (xs ++ suffix).foldl chiralStep A ≠ (ys ++ suffix).foldl chiralStep B ↔
    ∃ i j, retention xs * A i j - retention ys * B i j ≠ lagSum ys i j - lagSum xs i j := by
  rw [List.foldl_append, List.foldl_append]
  have eq : suffix.foldl chiralStep (xs.foldl chiralStep A) =
      suffix.foldl chiralStep (ys.foldl chiralStep B) ↔
      ∀ i j, retention xs * A i j - retention ys * B i j = lagSum ys i j - lagSum xs i j := by
    rw [funext_iff]
    refine forall_congr' fun i => ?_
    rw [funext_iff]
    refine forall_congr' fun j => ?_
    rw [(chiral_history suffix _).2, (chiral_history suffix _).2,
      add_left_inj, mul_right_inj' (chiral_history suffix A).1.ne',
      (chiral_history xs A).2, (chiral_history ys B).2]
    constructor <;> intro e <;> linarith
  exact (not_congr eq).trans (by simp only [not_forall])

/-- The decoder label at source site i is σ i. -/
def reindexA (σ : Equiv.Perm (Fin n)) (A : ChiralBonds n) : ChiralBonds n :=
  fun i j => A (σ.symm i) (σ.symm j)

def ChiralStep.reindex (σ : Equiv.Perm (Fin n)) (s : ChiralStep n) : ChiralStep n :=
  {s with u := s.u ∘ σ.symm, v := s.v ∘ σ.symm, r := s.r ∘ σ.symm}

/-- Exact decoded bonds commute with a continuation if the trace
    increments, clock and readiness are also transported at every step. -/
theorem chiral_wake (σ : Equiv.Perm (Fin n)) (A decoded : ChiralBonds n)
    (exactRead : ∀ i j, decoded (σ i) (σ j) = A i j) (xs : List (ChiralStep n)) :
    (xs.map (ChiralStep.reindex σ)).foldl chiralStep decoded =
      reindexA σ (xs.foldl chiralStep A) := by
  induction xs generalizing A decoded with
  | nil =>
    funext i j
    simpa [reindexA] using exactRead (σ.symm i) (σ.symm j)
  | cons x xs ih =>
    simp only [List.map_cons, List.foldl_cons]
    apply ih
    intro i j
    simp [chiralStep, ChiralStep.drive, ChiralStep.reindex, exactRead]

def BondError (σ : Equiv.Perm (Fin n)) (A decoded : ChiralBonds n) (ε : ℝ) :=
  ∀ i j, |decoded (σ i) (σ j) - A i j| ≤ ε

/-- A signed order witness above the combined error plus safety threshold
    survives two separately quantized wakes and a common continuation. -/
theorem chiral_margin (σ : Equiv.Perm (Fin n)) {A B X Y : ChiralBonds n}
    {ε η τ : ℝ} (a : BondError σ A X ε) (b : BondError σ B Y η)
    (xs : List (ChiralStep n)) (i j : Fin n)
    (gap : τ < retention xs * (A i j - B i j - (ε + η))) :
    τ < xs.foldl chiralStep X (σ i) (σ j) - xs.foldl chiralStep Y (σ i) (σ j) := by
  rw [(chiral_history xs X).2, (chiral_history xs Y).2, add_sub_add_right_eq_sub, ← mul_sub]
  apply gap.trans_le
  apply mul_le_mul_of_nonneg_left _ (chiral_history xs X).1.le
  linarith [(abs_le.mp (a i j)).1, (abs_le.mp (b i j)).2]

/-- Sharp collision boundary in the class of entrywise error-bounded
    skew reconstructions. The midpoint is admissible at equality. A
    particular byte codec need not ever round to this midpoint. -/
theorem chiral_collision (σ : Equiv.Perm (Fin n)) (A B : ChiralBonds n)
    (ha : SkewBonds A) (hb : SkewBonds B) (ε : ℝ) :
    (∃ X, SkewBonds X ∧ BondError σ A X ε ∧ BondError σ B X ε) ↔
      ∀ i j, |A i j - B i j| ≤ 2 * ε := by
  constructor
  · rintro ⟨X, _, a, b⟩ i j
    obtain ⟨a₁,a₂⟩ := abs_le.mp (a i j)
    obtain ⟨b₁,b₂⟩ := abs_le.mp (b i j)
    exact abs_le.mpr ⟨by linarith, by linarith⟩
  · intro close
    refine ⟨reindexA σ (fun i j => (A i j + B i j) / 2), ?_, ?_, ?_⟩
    · intro i j
      simp only [reindexA]
      rw [ha (σ.symm i) (σ.symm j), hb (σ.symm i) (σ.symm j)]
      ring
    all_goals
      intro i j
      simp only [reindexA, Equiv.symm_apply_apply]
      obtain ⟨lo,hi⟩ := abs_le.mp (close i j)
      exact abs_le.mpr ⟨by linarith, by linarith⟩

variable {V : Type} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- Here W is the effective directed matrix after gain and degree scaling.
    A codec bound on raw A alone gives no such bound on the observation. -/
def chiralRow (W : ChiralBonds n) (z : Fin n → V) (i : Fin n) : V :=
  ∑ j, W i j • z j

def chiralField (W : ChiralBonds n) (z : Fin n → V) (i : Fin n) : V :=
  tangent (z i) (chiralRow W z i)

/-- A reflection in the ambient chart transports the field like any
    other linear isometry. There is no ambient determinant sign on A. -/
theorem chiral_covariant (Q : V ≃ₗᵢ[ℝ] V) (σ : Equiv.Perm (Fin n))
    (W : ChiralBonds n) (z : Fin n → V) (i : Fin n) :
    chiralField (reindexA σ W) (Q ∘ z ∘ σ.symm) (σ i) = Q (chiralField W z i) := by
  have row : chiralRow (reindexA σ W) (Q ∘ z ∘ σ.symm) (σ i) = Q (chiralRow W z i) := by
    unfold chiralRow
    rw [map_sum]
    symm
    refine Fintype.sum_equiv σ _ _ fun j => ?_
    simp [reindexA]
  simp only [chiralField, row, Function.comp_apply, Equiv.symm_apply_apply,
    tangent, map_sub, map_smul, Q.inner_map_map]

/-- At fixed unit poses, even a surviving order distinction can be
    invisible if every change of raw drive is radial. -/
theorem chiral_observable (W U : ChiralBonds n) (z : Fin n → V)
    (hz : ∀ i, ‖z i‖ = 1) :
    chiralField W z ≠ chiralField U z ↔
    ∃ i, ∀ c : ℝ, chiralRow W z i - chiralRow U z i ≠ c • z i := by
  rw [Ne, funext_iff, not_forall]
  refine exists_congr fun i => ?_
  unfold chiralField tangent
  constructor
  · intro distinct c radial
    have e : ⟪z i,chiralRow W z i⟫ - ⟪z i,chiralRow U z i⟫ = c := by
      rw [← inner_sub_right, radial, real_inner_smul_right, real_inner_self_eq_norm_sq, hz]
      ring
    apply distinct
    rw [← sub_eq_zero, sub_sub_sub_comm, ← sub_smul, e, radial, sub_self]
  · intro detectable equal
    apply detectable (⟪z i,chiralRow W z i⟫ - ⟪z i,chiralRow U z i⟫)
    rw [sub_smul, ← sub_eq_zero, sub_sub_sub_comm, sub_eq_zero]
    exact equal

/-- In one calibrated chart, charge effective coefficient error and both
    ends of each deformed bond. The receiving site's tangent plane moves. -/
def chiralCost (W X : ChiralBonds n) (z x : Fin n → V) (i : Fin n) : ℝ :=
  ∑ j, (|W i j - X i j| + |W i j| * (‖z j - x j‖ + 2 * ‖z i - x i‖))

/-- Independently decoded histories may have different clouds. For each
    unit cloud, the budget bounds the field error. A strict gap above both
    costs preserves a specified detection threshold at one aligned site. -/
theorem chiral_field_margin (W X U Y : ChiralBonds n) (z x u y : Fin n → V)
    (hz : ∀ j, ‖z j‖ = 1) (hx : ∀ j, ‖x j‖ = 1)
    (hu : ∀ j, ‖u j‖ = 1) (hy : ∀ j, ‖y j‖ = 1) (i : Fin n) (τ : ℝ) :
    ‖chiralField W z i - chiralField X x i‖ ≤ chiralCost W X z x i ∧
    ‖chiralField U u i - chiralField Y y i‖ ≤ chiralCost U Y u y i ∧
    (τ + chiralCost W X z x i + chiralCost U Y u y i <
        ‖chiralField W z i - chiralField U u i‖ →
      τ < ‖chiralField X x i - chiralField Y y i‖) := by
  have contract (p v : V) (hp : ‖p‖ = 1) : ‖tangent p v‖ ≤ ‖v‖ := by
    apply le_of_sq_le_sq _ (norm_nonneg _)
    rw [tangent, norm_sub_sq_real, norm_smul, Real.norm_eq_abs, mul_pow, sq_abs,
      real_inner_smul_right, real_inner_comm v p, hp]
    nlinarith [sq_nonneg ⟪p,v⟫]
  have expand (B : ChiralBonds n) (w : Fin n → V) :
      chiralField B w i = ∑ j, B i j • tangent (w i) (w j) := by
    simp only [chiralField, chiralRow, tangent, inner_sum, real_inner_smul_right,
      Finset.sum_smul, smul_sub, Finset.sum_sub_distrib, mul_smul]
  have estimate (B D : ChiralBonds n) (w v : Fin n → V) (hw : ∀ j, ‖w j‖ = 1)
      (hv : ∀ j, ‖v j‖ = 1) :
      ‖chiralField B w i - chiralField D v i‖ ≤ chiralCost B D w v i := by
    rw [expand, expand, ← Finset.sum_sub_distrib]
    refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun j _ => ?_)
    have plane : ‖tangent (w i) (w j) - tangent (v i) (v j)‖ ≤
        ‖w j - v j‖ + 2 * ‖w i - v i‖ := by
      have decomp : tangent (w i) (w j) - tangent (v i) (v j) =
          tangent (v i) (w j - v j) - ⟪w i - v i, w j⟫ • w i -
            ⟪v i,w j⟫ • (w i - v i) := by
        simp only [tangent, inner_sub_left, inner_sub_right]
        module
      rw [decomp]
      refine (norm_sub_le _ _).trans ((add_le_add (norm_sub_le _ _) le_rfl).trans ?_)
      rw [norm_smul, norm_smul, Real.norm_eq_abs, Real.norm_eq_abs, hw]
      have first := abs_real_inner_le_norm (w i - v i) (w j)
      have second := abs_real_inner_le_norm (v i) (w j)
      rw [hw, mul_one] at first
      rw [hv, hw, one_mul] at second
      linarith [contract (v i) (w j - v j) (hv i),
        mul_le_mul_of_nonneg_right second (norm_nonneg (w i - v i))]
    have splitRow : B i j • tangent (w i) (w j) - D i j • tangent (v i) (v j) =
        (B i j - D i j) • tangent (v i) (v j) +
          B i j • (tangent (w i) (w j) - tangent (v i) (v j)) := by module
    rw [splitRow]
    refine (norm_add_le _ _).trans ?_
    rw [norm_smul, norm_smul, Real.norm_eq_abs, Real.norm_eq_abs]
    have small := contract (v i) (v j) (hv i)
    rw [hv] at small
    exact add_le_add (mul_le_of_le_one_right (abs_nonneg _) small)
      (mul_le_mul_of_nonneg_left plane (abs_nonneg _))
  have left := estimate W X z x hz hx
  have right := estimate U Y u y hu hy
  refine ⟨left, right, fun gap => ?_⟩
  rw [norm_sub_rev] at right
  linarith only [left, right, gap,
    norm_sub_le_norm_sub_add_norm_sub (chiralField W z i) (chiralField X x i) (chiralField U u i),
    norm_sub_le_norm_sub_add_norm_sub (chiralField X x i) (chiralField Y y i) (chiralField U u i)]


/-- The field is exactly the Mother tangent projection with identity transport. -/
theorem chiral_eq_lohe (W : ChiralBonds n) (z : Fin n → V) (i : Fin n) :
    chiralField W z i = generalizedDirectedLoheField (fun _ => W)
      (fun _ _ => ContinuousLinearMap.id ℝ V) z i := by
  simp only [chiralField, chiralRow, tangent, generalizedDirectedLoheField,
    directedMatrixCoupling, ContinuousLinearMap.id_apply, tangentProj]
  rw [real_inner_comm]

end

open Foundation.Meta

def node_chiral_skew : NodeMeta :=
  { decl := ``chiral_skew, rung := 0, kind := .proven, root := .mathematics,
    title := "Chronological directed writes preserve skew symmetry and zero diagonal",
    paper := "ChiralSurvival.lean" }

def node_chiral_history : NodeMeta :=
  { decl := ``chiral_history, rung := 0, kind := .proven, root := .mathematics,
    title := "Each innovation carries precisely the decay of the later samples",
    paper := "ChiralSurvival.lean" }

def node_chiral_separation : NodeMeta :=
  { decl := ``chiral_separation, rung := 0, kind := .proven, root := .mathematics,
    title := "Separation after a common continuation is decided by the two prefix sums and seeds",
    paper := "ChiralSurvival.lean" }

def node_chiral_wake : NodeMeta :=
  { decl := ``chiral_wake, rung := 0, kind := .proven, root := .mathematics,
    title := "A common site permutation commutes with continuation of the transported traces",
    paper := "ChiralSurvival.lean" }

def node_chiral_margin : NodeMeta :=
  { decl := ``chiral_margin, rung := 0, kind := .proven, root := .mathematics,
    title := "A directed difference survives a shared continuation above the combined reconstruction cost",
    paper := "ChiralSurvival.lean" }

def node_chiral_collision : NodeMeta :=
  { decl := ``chiral_collision, rung := 0, kind := .proven, root := .mathematics,
    title := "Skew reconstructions can coincide exactly at the entrywise double error boundary",
    paper := "ChiralSurvival.lean" }

def node_chiral_covariant : NodeMeta :=
  { decl := ``chiral_covariant, rung := 0, kind := .proven, root := .mathematics,
    title := "Reindexing sites and changing the orthogonal frame transports the directed field",
    paper := "ChiralSurvival.lean" }

def node_chiral_observable : NodeMeta :=
  { decl := ``chiral_observable, rung := 0, kind := .proven, root := .mathematics,
    title := "A changed drive is invisible at a unit site exactly for radial differences",
    paper := "ChiralSurvival.lean" }

def node_chiral_field_margin : NodeMeta :=
  { decl := ``chiral_field_margin, rung := 0, kind := .proven, root := .mathematics,
    title := "A field margin survives errors in the bond and both endpoint poses",
    paper := "ChiralSurvival.lean" }

def node_chiral_eq_lohe : NodeMeta :=
  { decl := ``chiral_eq_lohe, rung := 0, kind := .proven, root := .mathematics,
    title := "The projected skew field is the directed Lohe field with identity transport",
    paper := "ChiralSurvival.lean" }

end Foundation.Rung0.ChiralSurvival
