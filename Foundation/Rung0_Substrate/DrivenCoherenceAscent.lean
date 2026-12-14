import Foundation.Rung0_Substrate.MotherSpine
import Foundation.Rung0_Substrate.SpineCoherenceAscent
import Foundation.Rung0_Substrate.Capital

/-!
# Driven coherence ascent on a finite bond graph

A preferred edge phase is the difference of site potentials. This exact U(1)
connection has zero cycle holonomy. An arbitrary non-Abelian transport or
frustrated twist need not admit this reduction.

The phase velocity has an imposed component b and the preferred sites move
with velocity a. Matched velocities recover the original circle law in the
moving frame. Otherwise signed external power must be included. All results
are conditional on the displayed dynamics, with no numerical accuracy,
trajectory existence, or perceptual assumptions.
-/
namespace Foundation.Rung0.DrivenCoherenceAscent
open Foundation.Rung0 Foundation.Rung0.JointCoherenceAscent
open Foundation.Rung0.SpineCoherenceAscent Foundation.Rung0.SpineGauge
open Foundation.Rung0.MotherSpine
noncomputable section
set_option autoImplicit false

variable {n m : ℕ}
variable (g : BondGraph n m)

def offset (y : (Fin n → ℝ)) : Twist n := pureGauge (fun i => (y i : Real.Angle))

def lag (x y : (Fin n → ℝ)) (e : Fin m) : ℝ :=
  bondDiff g x e - bondDiff g y e

theorem relative (x y : (Fin n → ℝ)) (e : Fin m) :
    lag g x y e = bondDiff g (x-y) e := by
  simp only [lag, bondDiff, Pi.sub_apply]
  ring

theorem common_shift (x y : (Fin n → ℝ)) (a b : ℝ) (e : Fin m) :
    lag g (fun i => x i + a) (fun i => y i + b) e = lag g x y e := by
  unfold lag bondDiff
  ring

theorem no_frustration (y : (Fin n → ℝ)) (i j l : Fin n) :
    offset y i j + offset y j l + offset y l i = 0 := by
  unfold offset pureGauge
  abel

private theorem remove (x y : (Fin n → ℝ)) :
    gaugeRotate (-(fun i => (y i : Real.Angle))) (Spine.unitState x) =
      Spine.unitState (x-y) := by
  funext i
  simp [gaugeRotate, Spine.unitState, sub_eq_add_neg]

/-- The matrix energy with exact U(1) links, using actual Foundation definitions. -/
def matrixEnergy (x y : (Fin n → ℝ)) (k : Fin m → NNReal) : ℝ :=
  motherEnergy (Spine.Kr (bondCoupling g k)) (u1Connection (offset y))
    (fun i => u1Matrix (Spine.unitState x i))

theorem mother (x y : (Fin n → ℝ)) (k : Fin m → NNReal) :
    matrixEnergy g x y k = energy g (x-y) (fun e => k e) := by
  unfold matrixEnergy offset
  rw [motherEnergy_u1_eq_twistedEnergy, twistedEnergy_pureGauge, remove,
      energy_unit_eq_bondEnergy]

theorem force (x y : (Fin n → ℝ)) (k : Fin m → NNReal) (i : Fin n) :
    twistedPhaseDrift (bondCoupling g k) (offset y) (Spine.unitState x) i =
      -phaseGrad g (x-y) (fun e => k e) i := by
  unfold offset
  rw [twistedPhaseDrift_pureGauge, remove, phaseDrift_unit_eq_neg_phaseGrad]

/-- Every positive continuous response pays its own maintenance cost. -/
structure Profile where
  R : ℝ → ℝ
  regular : ContinuousOn R (Set.Ioi 0)
  pos : ∀ k : ℝ, 0 < k → 0 < R k

def circle : Profile where
  R := Foundation.Bessel.R0
  regular := Foundation.Bessel.continuous_R0.continuousOn
  pos k h := div_pos (Foundation.Bessel.I1_pos k h) (Foundation.Bessel.I0_pos k)

def rate (p : Profile) (η r c k : ℝ) := η * (c * p.R k - 2*k/r)
def slope (p : Profile) (r k : ℝ) := 2*k/(r*p.R k)
def cost (p : Profile) (r k : ℝ) := ∫ s in (1 : ℝ)..k, slope p r s
def capital (p : Profile) (r : ℝ) (x y : (Fin n → ℝ)) (k : (Fin m → ℝ)) :=
  (∑ e, k e * Real.cos (lag g x y e)) - ∑ e, cost p r (k e)

theorem circle_clr (η r : ℝ) (x y : (Fin n → ℝ)) (k : (Fin m → ℝ)) (e : Fin m) :
    rate circle η r (Real.cos (lag g x y e)) (k e) =
      Spine.clr η r⁻¹ (bondDiff g (x-y) e) (k e) := by
  rw [relative, Spine.clr_eq_clrDrift, one_div, inv_inv]
  rfl

theorem circle_capital (r : ℝ) (x y : (Fin n → ℝ)) (k : (Fin m → ℝ)) :
    capital g circle r x y k = freeCapital g r (x-y) k := by
  unfold capital freeCapital
  simp_rw [relative]
  rfl

theorem net_mother (p : Profile) (r : ℝ) (x y : (Fin n → ℝ)) (k : Fin m → NNReal) :
    capital g p r x y (fun e => k e) = -matrixEnergy g x y k - ∑ e, cost p r (k e) := by
  rw [mother]
  unfold capital energy
  simp_rw [relative, neg_neg]

theorem drive_gap (p q : Profile) (η r c d k : ℝ) :
    rate p η r c k - rate q η r d k = η * (c * p.R k - d * q.R k) := by
  unfold rate
  ring

theorem rate_mobility (p : Profile) (η r c k : ℝ) (hr : 0 < r) (hk : 0 < k) :
    rate p η r c k = η * p.R k * (c - slope p r k) := by
  have h := p.pos k hk
  unfold rate slope
  field_simp

theorem cost_deriv (p : Profile) (r k : ℝ) (hr : 0 < r) (hk : 0 < k) :
    HasDerivAt (cost p r) (slope p r k) k := by
  have hc : ContinuousOn (slope p r) (Set.Ioi 0) := by
    intro x hx
    exact (continuousWithinAt_const.mul continuousWithinAt_id).div
      (continuousWithinAt_const.mul (p.regular x hx)) (mul_pos hr (p.pos x hx)).ne'
  have hsub : Set.uIcc (1 : ℝ) k ⊆ Set.Ioi 0 := by
    intro x hx
    rcases Set.mem_uIcc.mp hx with h | h
    · exact lt_of_lt_of_le one_pos h.1
    · exact lt_of_lt_of_le hk h.1
  exact intervalIntegral.integral_hasDerivAt_right (hc.mono hsub).intervalIntegrable
    (hc.stronglyMeasurableAtFilter isOpen_Ioi k hk) (hc.continuousAt (isOpen_Ioi.mem_nhds hk))

/-- Structural factor here is total bond mass. -/
theorem product_net (p : Profile) (r : ℝ) (x y : (Fin n → ℝ)) (k : (Fin m → ℝ))
    (h : ∑ e, k e ≠ 0) :
    capital g p r x y k =
      Foundation.Rung0.capital ((∑ e, k e * Real.cos (lag g x y e)) / ∑ e, k e)
        (∑ e, k e) - ∑ e, cost p r (k e) := by
  unfold capital Foundation.Rung0.capital
  rw [div_mul_cancel₀ _ h]

def phaseGain (x y : (Fin n → ℝ)) (k : (Fin m → ℝ)) :=
  ∑ i, phaseGrad g (x-y) k i ^ 2

def bondGain (p : Profile) (η r : ℝ) (x y : (Fin n → ℝ)) (k : (Fin m → ℝ)) :=
  ∑ e, η * p.R (k e) * (Real.cos (lag g x y e) - slope p r (k e)) ^ 2

def work (x y : (Fin n → ℝ)) (k : (Fin m → ℝ)) (a b : (Fin n → ℝ)) :=
  ∑ i, (a i - b i) * phaseGrad g (x-y) k i

theorem matched_work (x y : (Fin n → ℝ)) (k : (Fin m → ℝ)) (a : (Fin n → ℝ)) :
    work g x y k a a = 0 := by simp [work]

theorem static_gain (p : Profile) (r : ℝ) (x y : (Fin n → ℝ)) (k : (Fin m → ℝ)) :
    bondGain g p 0 r x y k = 0 := by simp [bondGain]

theorem living_gain (p : Profile) (η r : ℝ) (x y : (Fin n → ℝ)) (k : (Fin m → ℝ))
    (hη : 0 ≤ η) (hk : ∀ e, 0 < k e) :
    0 ≤ bondGain g p η r x y k :=
  Finset.sum_nonneg fun e _ => mul_nonneg (mul_nonneg hη (p.pos _ (hk e)).le) (sq_nonneg _)

/-- At the same state and drive, moving even one bond adds strictly positive
    internal power. This is a pointwise comparison, not trajectory dominance. -/
theorem strict_gain (p : Profile) (η r : ℝ) (x y : (Fin n → ℝ)) (k : (Fin m → ℝ))
    (hη : 0 < η) (hr : 0 < r) (hk : ∀ e, 0 < k e)
    (live : ∃ e, rate p η r (Real.cos (lag g x y e)) (k e) ≠ 0) :
    0 < bondGain g p η r x y k := by
  obtain ⟨e,he⟩ := live
  refine Finset.sum_pos' (fun j _ =>
    mul_nonneg (mul_nonneg hη.le (p.pos _ (hk j)).le) (sq_nonneg _)) ?_
  refine ⟨e, Finset.mem_univ _, mul_pos (mul_pos hη (p.pos _ (hk e))) (sq_pos_of_ne_zero ?_)⟩
  intro h
  rw [rate_mobility p η r _ _ hr (hk e), h, mul_zero] at he
  exact he rfl

/-- Physical velocities in a frame with moving preferred phases. -/
structure AtTime (p : Profile) (η r : ℝ) (x y : ℝ → (Fin n → ℝ)) (k : ℝ → (Fin m → ℝ))
    (t : ℝ) (a b : (Fin n → ℝ)) : Prop where
  positive : ∀ e, 0 < k t e
  target : ∀ i, HasDerivAt (fun s => y s i) (a i) t
  phase : ∀ i, HasDerivAt (fun s => x s i)
    (b i - phaseGrad g (x t - y t) (k t) i) t
  bond : ∀ e, HasDerivAt (fun s => k s e)
    (rate p η r (Real.cos (lag g (x t) (y t) e)) (k t e)) t

variable {p : Profile} {η r t : ℝ} {x y : ℝ → (Fin n → ℝ)} {k : ℝ → (Fin m → ℝ)} {a b : (Fin n → ℝ)}

/-- With target velocity supplied, Foundation's actual joint ascent theorem
    applies in relative coordinates, even when the target moves. -/
theorem spine_ascent (h : AtTime g circle η r x y k t a a) (hη : 0 ≤ η) (hr : 0 < r) :
    0 ≤ deriv (fun s => capital g circle r (x s) (y s) (k s)) t := by
  simp_rw [circle_capital]
  refine (joint_coherence_ascent g η r hη hr.ne' (fun s => x s - y s) k t
    h.positive ?_ ?_).2
  · intro i
    exact ((h.phase i).sub (h.target i)).congr_deriv (by ring)
  · intro e
    have he := h.bond e
    rw [relative] at he
    exact he

/-- The actual derivative, including the signed work of the external target
    and drive. No time scale separation or constant alignment is assumed. -/
theorem driven (h : AtTime g p η r x y k t a b) (hr : 0 < r) :
    HasDerivAt (fun s => capital g p r (x s) (y s) (k s))
      (phaseGain g (x t) (y t) (k t) + bondGain g p η r (x t) (y t) (k t)
       + work g (x t) (y t) (k t) a b) t := by
  let z := x t - y t
  let v : (Fin n → ℝ) := fun i => b i - phaseGrad g z (k t) i - a i
  have hv (i : Fin n) : HasDerivAt (fun s => (x s - y s) i) (v i) t :=
    (h.phase i).sub (h.target i)
  have he (e : Fin m) : HasDerivAt (fun s =>
      k s e * Real.cos (lag g (x s) (y s) e) - cost p r (k s e))
      (η * p.R (k t e) * (Real.cos (lag g (x t) (y t) e) - slope p r (k t e))^2 -
        k t e * Real.sin (bondDiff g z e) * bondDiff g v e) t := by
    have hd : HasDerivAt (fun s => lag g (x s) (y s) e) (bondDiff g v e) t := by
      simp_rw [relative]
      exact (hv (g.src e)).sub (hv (g.dst e))
    have hc := (Real.hasDerivAt_cos _).comp t hd
    have hu := (cost_deriv p r _ hr (h.positive e)).comp t (h.bond e)
    refine (((h.bond e).mul hc).sub hu).congr_deriv ?_
    dsimp only [Function.comp_apply, z]
    rw [rate_mobility p η r _ _ hr (h.positive e), relative]
    ring
  have hsum := HasDerivAt.fun_sum (u := Finset.univ) (fun e _ => he e)
  have hswap := sum_mul_phaseGrad g z v (k t)
  have hsplit : -(∑ i, v i * phaseGrad g z (k t) i) =
      phaseGain g (x t) (y t) (k t) + work g (x t) (y t) (k t) a b := by
    unfold phaseGain work
    rw [← Finset.sum_neg_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    dsimp [v, z]
    ring
  unfold capital
  simp_rw [← Finset.sum_sub_distrib]
  refine hsum.congr_deriv ?_
  rw [Finset.sum_sub_distrib, sub_eq_add_neg]
  change bondGain g p η r (x t) (y t) (k t) +
    -(∑ e, k t e * Real.sin (bondDiff g z e) * (v (g.src e) - v (g.dst e))) = _
  rw [← hswap, hsplit]
  ring

theorem ascent_iff (h : AtTime g p η r x y k t a b) (hr : 0 < r) :
    0 ≤ deriv (fun s => capital g p r (x s) (y s) (k s)) t ↔
    -(phaseGain g (x t) (y t) (k t) + bondGain g p η r (x t) (y t) (k t)) ≤
      work g (x t) (y t) (k t) a b := by
  rw [(driven g h hr).deriv]
  constructor <;> intro hle <;> linarith

theorem internal_ascent (h : AtTime g p η r x y k t a b) (hr : 0 < r) (hη : 0 ≤ η) :
    work g (x t) (y t) (k t) a b ≤ deriv (fun s => capital g p r (x s) (y s) (k s)) t := by
  rw [(driven g h hr).deriv]
  exact le_add_of_nonneg_left (add_nonneg
    (Finset.sum_nonneg fun _ _ => sq_nonneg _) (living_gain g p η r _ _ _ hη h.positive))

/-- A change of preferred phase at a discrete boundary has a separate ledger. -/
theorem switch (p : Profile) (r : ℝ) (x y y' : (Fin n → ℝ)) (k : (Fin m → ℝ)) :
    capital g p r x y' k - capital g p r x y k =
      ∑ e, k e * (Real.cos (lag g x y' e) - Real.cos (lag g x y e)) := by
  unfold capital
  simp_rw [mul_sub, Finset.sum_sub_distrib]
  ring

/-- Equivalence in both directions. Transforming back requires the measured
    target velocity, even if the residual is stationary. -/
theorem relative_iff (hy : ∀ i, HasDerivAt (fun s => y s i) (a i) t) :
    AtTime g circle η r x y k t a a ↔
      (∀ e, 0 < k t e) ∧
      (∀ i, HasDerivAt (fun s => (x s - y s) i)
        (-phaseGrad g (x t - y t) (k t) i) t) ∧
      (∀ e, HasDerivAt (fun s => k s e) (Foundation.Rung0.Spine.clr η r⁻¹
        (bondDiff g (x t - y t) e) (k t e)) t) := by
  constructor
  · intro h
    refine ⟨h.positive, fun i => ((h.phase i).sub (hy i)).congr_deriv (by ring), ?_⟩
    intro e
    rw [← circle_clr]
    exact h.bond e
  · rintro ⟨hp,hx,hk⟩
    refine ⟨hp, hy, ?_, ?_⟩
    · intro i
      have hd := (hx i).add (hy i)
      change HasDerivAt (fun s => x s i - y s i + y s i) _ t at hd
      simp only [sub_add_cancel] at hd
      exact hd.congr_deriv (by ring)
    · intro e
      rw [circle_clr]
      exact hk e

/-- Over an uninterrupted interval subtract a primitive of signed external
    power. The remaining capital is monotone, even if raw capital falls. -/
theorem compensated {l u : ℝ} (J : ℝ → ℝ) (A B : ℝ → Fin n → ℝ)
    (ht : ∀ s ∈ Set.Icc l u, AtTime g p η r x y k s (A s) (B s))
    (hj : ∀ s ∈ Set.Icc l u, HasDerivAt J (work g (x s) (y s) (k s) (A s) (B s)) s)
    (hr : 0 < r) (hη : 0 ≤ η) :
    MonotoneOn (fun s => capital g p r (x s) (y s) (k s) - J s) (Set.Icc l u) := by
  have hd (s) (hs : s ∈ Set.Icc l u) := (driven g (ht s hs) hr).sub (hj s hs)
  refine monotoneOn_of_deriv_nonneg (convex_Icc l u)
    (fun s hs => (hd s hs).continuousAt.continuousWithinAt)
    (fun s hs => (hd s (interior_subset hs)).differentiableAt.differentiableWithinAt) ?_
  intro s hs
  have h := interior_subset hs
  change 0 ≤ deriv ((fun s => capital g p r (x s) (y s) (k s)) - J) s
  rw [(hd s h).deriv, add_sub_cancel_right]
  exact add_nonneg (Finset.sum_nonneg fun _ _ => sq_nonneg _)
    (living_gain g p η r _ _ _ hη (ht s h).positive)

/-! ## Initial response from the aligned equilibrium -/

def restingR (p : Profile) (k : ℝ) := 2*k / p.R k

theorem rest_law (p : Profile) {k : ℝ} (hk : 0 < k) (h d : ℝ) :
    rate p h (restingR p k) (Real.cos d) k = -(h * p.R k) * (1 - Real.cos d) := by
  have hp := p.pos k hk
  unfold rate restingR
  field_simp
  ring

theorem sign_blind (p : Profile) (h r k d : ℝ) :
    rate p h r (Real.cos (-d)) k = rate p h r (Real.cos d) k := by
  rw [Real.cos_neg]

theorem initial_size (p : Profile) {k h : ℝ} (hk : 0 < k) (hh : 0 ≤ h) (d : ℝ) :
    rate p h (restingR p k) (Real.cos d) k ≤ 0 ∧
    |rate p h (restingR p k) (Real.cos d) k| ≤ h * p.R k * (d^2/2) := by
  rw [rest_law p hk]
  have hw := mul_nonneg hh (p.pos k hk).le
  have ha := sub_nonneg.mpr (Real.cos_le_one d)
  constructor
  · exact mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr hw) ha
  · rw [abs_mul, abs_neg, abs_of_nonneg hw, abs_of_nonneg ha]
    apply mul_le_mul_of_nonneg_left _ hw
    have ht : 1 - d^2/2 ≤ Real.cos d := Real.one_sub_sq_div_two_le_cos
    linarith

/-- Effect of the first K update on the next single edge force. If d and
    d' are both at most ε in magnitude the bound is cubic in ε. -/
theorem next_force (p : Profile) {k h : ℝ} (hk : 0 < k) (hh : 0 ≤ h) (d d' : ℝ) :
    |(k + rate p h (restingR p k) (Real.cos d) k) * Real.sin d' - k * Real.sin d'|
      ≤ h * p.R k * (d^2/2) * |d'| := by
  rw [← sub_mul, add_sub_cancel_left, abs_mul]
  exact mul_le_mul (initial_size p hk hh d).2 Real.abs_sin_le_abs (abs_nonneg _)
    (mul_nonneg (mul_nonneg hh (p.pos k hk).le) (by positivity))

open Foundation.Meta

def node_mother : NodeMeta :=
  { decl := ``mother, rung := 0, kind := .proven, root := .rooted,
    title := "Pure gauge matrix energy equals bond energy in relative coordinates",
    paper := "DrivenCoherenceAscent.lean" }

def node_force : NodeMeta :=
  { decl := ``force, rung := 0, kind := .proven, root := .rooted,
    title := "Pure gauge phase drift equals the negative relative phase gradient",
    paper := "DrivenCoherenceAscent.lean" }

def node_circle_clr : NodeMeta :=
  { decl := ``circle_clr, rung := 0, kind := .proven, root := .rooted,
    title := "Circle response gives the spine CLR at the relative phase lag",
    paper := "DrivenCoherenceAscent.lean" }

def node_circle_capital : NodeMeta :=
  { decl := ``circle_capital, rung := 0, kind := .proven, root := .rooted,
    title := "Circle net capital equals free coherence capital in the moving frame",
    paper := "DrivenCoherenceAscent.lean" }

def node_net_mother : NodeMeta :=
  { decl := ``net_mother, rung := 0, kind := .proven, root := .rooted,
    title := "Net capital subtracts response maintenance from negative matrix energy",
    paper := "DrivenCoherenceAscent.lean" }

def node_product_net : NodeMeta :=
  { decl := ``product_net, rung := 0, kind := .proven, root := .mathematics,
    title := "Nonzero total bond mass factors gross coherence capital",
    paper := "DrivenCoherenceAscent.lean" }

def node_strict_gain : NodeMeta :=
  { decl := ``strict_gain, rung := 0, kind := .proven, root := .mathematics,
    title := "At a common state a nonzero bond rate contributes strictly positive internal power",
    paper := "DrivenCoherenceAscent.lean" }

def node_spine_ascent : NodeMeta :=
  { decl := ``spine_ascent, rung := 0, kind := .proven, root := .rooted,
    title := "Matched transport recovers joint coherence ascent",
    paper := "DrivenCoherenceAscent.lean" }

def node_driven : NodeMeta :=
  { decl := ``driven, rung := 0, kind := .proven, root := .rooted,
    title := "Driven net capital derivative equals phase gain plus plastic gain plus signed work",
    paper := "DrivenCoherenceAscent.lean" }

def node_ascent_iff : NodeMeta :=
  { decl := ``ascent_iff, rung := 0, kind := .proven, root := .rooted,
    title := "Raw ascent holds precisely when external work covers any deficit",
    paper := "DrivenCoherenceAscent.lean" }

def node_relative_iff : NodeMeta :=
  { decl := ``relative_iff, rung := 0, kind := .proven, root := .rooted,
    title := "Matched circle dynamics are equivalent to relative phase descent and spine CLR",
    paper := "DrivenCoherenceAscent.lean" }

def node_compensated : NodeMeta :=
  { decl := ``compensated, rung := 0, kind := .proven, root := .rooted,
    title := "Work-compensated capital is monotone along a driven interval",
    paper := "DrivenCoherenceAscent.lean" }

def node_initial_size : NodeMeta :=
  { decl := ``initial_size, rung := 0, kind := .proven, root := .mathematics,
    title := "Bond response from aligned equilibrium is nonpositive and at most quadratic in lag",
    paper := "DrivenCoherenceAscent.lean" }

def node_next_force : NodeMeta :=
  { decl := ``next_force, rung := 0, kind := .proven, root := .mathematics,
    title := "The first bond update perturbs the next edge force by at most a cubic bound",
    paper := "DrivenCoherenceAscent.lean" }

end
end Foundation.Rung0.DrivenCoherenceAscent
