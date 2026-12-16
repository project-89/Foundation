import Foundation.Rung0_Substrate.DirectionalCapture

/-!
# Living gauge transport on the oriented triangle

Indices 0,1,2 on edges mean 01,12,20. Angles are real lifts. Only
the loop angle modulo a full turn measures frustration. The continuous
balance uses independent site velocities and one common link mobility.
The capture theorem concerns the simultaneous Euler map in all six
relative coordinates. Fixed directions are a control with living CLR.
-/

namespace Foundation.Rung0.LivingGaugeTriangle

open Foundation.Meta Foundation.Bessel JointCoherenceAscent
open DirectionalCapture Real Filter Set Topology

noncomputable section

abbrev V := Fin 3 → ℝ
def total (x : V) := x 0 + x 1 + x 2
def diff (x : V) : V := ![x 1-x 0, x 2-x 1, x 0-x 2]
def force (q : V) : V := ![q 0-q 2, q 1-q 0, q 2-q 1]
def lag (θ α : V) : V := diff θ - α
def flux (α : V) := total α

structure State where
  x : V
  k : V

def observe (θ α k : V) : State := ⟨lag θ α,k⟩
def current (p : State) : V := fun i => p.k i * sin (p.x i)
def sites (ω : V) (p : State) := ω + force (current p)
def turns (g : ℝ) (p : State) : V := fun i => g * current p i
def growth (η r : ℝ) (p : State) : V := fun i => Spine.clr η r⁻¹ (p.x i) (p.k i)
def drift (ω : V) (g : ℝ) (p : State) := diff (sites ω p) - turns g p

theorem loop_sum (θ α : V) : total (lag θ α) = -flux α := by
  simp [total,lag,diff,flux]
  ring

/-- Arbitrary independent constant frame changes at the three sites.
All velocities factor through this invariant observation. -/
theorem gauge (θ α k φ : V) :
    observe (θ+φ) (α+diff φ) k = observe θ α k ∧ flux (α+diff φ) = flux α := by
  have l : lag (θ+φ) (α+diff φ) = lag θ α := by
    have e : diff (θ+φ) = diff θ + diff φ := by
      funext i
      fin_cases i <;> simp [diff] <;> ring
    rw [lag,e,lag,add_sub_add_right_eq_sub]
  refine ⟨by rw [observe,observe,l],?_⟩
  simp [flux,total,diff]
  ring

/-- The rank-one term is shared by all three edges. -/
theorem reduced (ω : V) (g : ℝ) (p : State) (i : Fin 3) :
    drift ω g p i = diff ω i - (3+g)*current p i + total (current p) := by
  fin_cases i <;> simp [drift,sites,turns,diff,force,total] <;> ring

theorem flux_rate (ω : V) (g : ℝ) (p : State) :
    total (drift ω g p) = -total (turns g p) ∧
    total (turns g p) = g*total (current p) := by
  simp [total,drift,diff,turns]
  constructor <;> ring

/-- With positive common mobility, a stationary relative phase has
zero circulating current sum, even if each individual link winds. -/
theorem kirchhoff {ω : V} {g : ℝ} {p : State} (hg : 0 < g) :
    drift ω g p = 0 ↔ total (turns g p) = 0 ∧ total (current p) = 0 ∧
      ∀ i, diff ω i = (3+g)*current p i := by
  obtain ⟨a,b⟩ := flux_rate ω g p
  constructor
  · intro h
    rw [h] at a
    have z : total (turns g p) = 0 := by
      have u : total 0 = 0 := by simp [total]
      rw [u] at a
      exact neg_eq_zero.mp a.symm
    have t := (mul_eq_zero.mp (b.symm.trans z)).resolve_left hg.ne'
    refine ⟨z,t,fun i => ?_⟩
    have e := reduced ω g p i
    rw [h,t,Pi.zero_apply] at e
    linarith
  · rintro ⟨_,t,m⟩
    funext i
    rw [reduced,m,t,Pi.zero_apply]
    ring

/-! ## Continuous joint capital -/

def capital (r : ℝ) (p : State) :=
  total fun i => p.k i*cos (p.x i) - clrCost r (p.k i)

def production (η r g : ℝ) (p : State) :=
  total (fun i => (force (current p) i)^2) +
  total (fun i => (growth η r p i)^2 / clrMobility η (p.k i)) +
  total (fun i => g*(current p i)^2)

def work (ω : V) (p : State) := -total (fun i => diff ω i * current p i)

def Derives (x : ℝ → V) (v : V) (t : ℝ) := ∀ i, HasDerivAt (fun s => x s i) (v i) t

structure Flow (ω : V) (η r g : ℝ) (θ α K : ℝ → V) (t : ℝ) : Prop where
  site : Derives θ (sites ω (observe (θ t) (α t) (K t))) t
  link : Derives α (turns g (observe (θ t) (α t) (K t))) t
  strength : Derives K (growth η r (observe (θ t) (α t) (K t))) t

variable {θ α K : ℝ → V} {ω : V} {η r g t : ℝ}

theorem relative_flow (h : Flow ω η r g θ α K t) :
    Derives (fun u => lag (θ u) (α u)) (drift ω g (observe (θ t) (α t) (K t))) t ∧
    HasDerivAt (fun u => flux (α u)) (total (turns g (observe (θ t) (α t) (K t)))) t := by
  refine ⟨?_,((h.link 0).add (h.link 1)).add (h.link 2)⟩
  intro i
  fin_cases i
  · exact ((h.site 1).sub (h.site 0)).sub (h.link 0)
  · exact ((h.site 2).sub (h.site 1)).sub (h.link 1)
  · exact ((h.site 0).sub (h.site 2)).sub (h.link 2)

private lemma edge_rate {x k : ℝ → ℝ} {v : ℝ} (hη : 0 < η) (hr : 0 < r) (pos : 0 < k t)
    (hx : HasDerivAt x v t) (hk : HasDerivAt k (Spine.clr η r⁻¹ (x t) (k t)) t) :
    HasDerivAt (fun s => k s*cos (x s) - clrCost r (k s))
      ((Spine.clr η r⁻¹ (x t) (k t))^2 / clrMobility η (k t) - k t*sin (x t)*v) t := by
  have m : 0 < clrMobility η (k t) := mul_pos hη (R0_pos_lt_self _ pos).1
  refine ((hk.mul hx.cos).sub ((clrCost_hasDerivAt _ _ pos).comp t hk)).congr_deriv ?_
  rw [Spine.clr_eq_clrDrift,one_div,inv_inv,
    clrDrift_eq_mobility_form _ _ _ _ pos hr.ne']
  field_simp
  ring

private lemma split (ω : V) (g : ℝ) (p : State) :
    -total (fun i => current p i * drift ω g p i) =
    total (fun i => (force (current p) i)^2) +
    total (fun i => g*(current p i)^2) + work ω p := by
  simp [total,drift,diff,sites,force,turns,work]
  ring

/-- Exact rate for all nine evolving coordinates. No work is attributed
to a common change in site frequency. -/
theorem joint_rate (hη : 0 < η) (hr : 0 < r) (pos : ∀ i, 0 < K t i)
    (h : Flow ω η r g θ α K t) :
    let p := observe (θ t) (α t) (K t)
    HasDerivAt (fun u => capital r (observe (θ u) (α u) (K u)))
      (production η r g p + work ω p) t := by
  intro p
  have d (i : Fin 3) := edge_rate (x := fun u => lag (θ u) (α u) i)
    (k := fun u => K u i) hη hr (pos i) ((relative_flow h).1 i) (h.strength i)
  refine (((d 0).add (d 1)).add (d 2)).congr_deriv ?_
  have e := split ω g p
  simp only [production,total,current,growth,p,observe] at e ⊢
  linarith only [e]

theorem nonnegative (hη : 0 < η) (hg : 0 ≤ g) (p : State) (pos : ∀ i, 0 < p.k i) :
    0 ≤ production η r g p := by
  have m (i) : 0 < clrMobility η (p.k i) := mul_pos hη (R0_pos_lt_self _ (pos i)).1
  have w (i) := div_nonneg (sq_nonneg (growth η r p i)) (m i).le
  unfold production total
  exact add_nonneg (add_nonneg (by positivity) (add_nonneg (add_nonneg (w 0) (w 1)) (w 2)))
    (by positivity)

/-! ## Frustration is measured modulo a full turn -/

def alignment (x : V) := total fun i => cos (x i)

theorem frustrated {θ α : V} (hf : cos (flux α) ≠ 1) : alignment (lag θ α) < 3 := by
  let x := lag θ α
  change alignment x < 3
  by_contra! h
  change 3 ≤ cos (x 0) + cos (x 1) + cos (x 2) at h
  have c (i : Fin 3) : cos (x i) = 1 := by
    fin_cases i
    · change cos (x 0) = 1
      linarith [cos_le_one (x 0),cos_le_one (x 1),cos_le_one (x 2)]
    · change cos (x 1) = 1
      linarith [cos_le_one (x 0),cos_le_one (x 1),cos_le_one (x 2)]
    · change cos (x 2) = 1
      linarith [cos_le_one (x 0),cos_le_one (x 1),cos_le_one (x 2)]
  have s (i : Fin 3) : sin (x i) = 0 := by nlinarith [sin_sq_add_cos_sq (x i),c i]
  apply hf
  rw [← cos_neg,← loop_sum θ α]
  change cos (total x) = 1
  simp [total,cos_add,sin_add,c,s]

/-- Sharp half-turn ceiling via an exact sum of two squares. -/
theorem half_turn {θ α : V} (hf : cos (flux α) = -1) : alignment (lag θ α) ≤ 3/2 := by
  let x := lag θ α
  have c : cos (total x) = -1 := by rw [show total x = -flux α from loop_sum θ α,cos_neg,hf]
  have s : sin (total x) = 0 := by nlinarith [sin_sq_add_cos_sq (total x)]
  have e : cos (x 0+x 1) = -cos (x 2) := by
    rw [show x 0+x 1 = total x - x 2 by unfold total; ring,cos_sub,c,s]
    ring
  rw [cos_add] at e
  change cos (x 0) + cos (x 1) + cos (x 2) ≤ 3/2
  linarith only [e,sin_sq_add_cos_sq (x 0),sin_sq_add_cos_sq (x 1),
    sq_nonneg (cos (x 0)+cos (x 1)-1),sq_nonneg (sin (x 0)-sin (x 1))]

/-- The symmetric optimizer of the frozen half-turn control immediately
moves toward smaller flux under positive mobility and positive strengths. -/
theorem half_turn_witness (hg : 0 < g) (k : V) (hk : ∀ i, 0 < k i) :
    let a : V := fun _ => π/3
    flux a = π ∧ alignment (lag 0 a) = 3/2 ∧ total (turns g (observe 0 a k)) < 0 := by
  intro a
  have e : lag 0 a = fun _ => -(π/3) := by
    funext i
    fin_cases i <;> simp [lag,diff,a]
  refine ⟨by unfold flux total a; ring,?_,?_⟩
  · rw [e]
    norm_num [alignment,total,cos_neg,cos_pi_div_three]
  · simp only [turns,observe,current,e,sin_neg,total]
    have pos := sin_pos_of_pos_of_lt_pi (x := π/3) (by positivity) (by linarith [pi_pos])
    have neg (i) := mul_neg_of_pos_of_neg hg (mul_neg_of_pos_of_neg (hk i) (neg_neg_of_pos pos))
    exact add_neg (add_neg (neg 0) (neg 1)) (neg 2)

def Rest (ω : V) (g : ℝ) (p : State) := drift ω g p = 0 ∧ growth 1 8 p = 0

/-- At rest with equal site frequencies every positive bond is aligned.
A vanishing current alone would also allow antipodal edges. -/
theorem undriven_rest {p : State} (hg : 0 < g) (w : ℝ)
    (hp : ∀ i, 0 < p.k i) (hs : Rest (fun _ => w) g p) (i : Fin 3) :
    cos (p.x i) = 1 := by
  have h := ((kirchhoff hg).mp hs.1).2.2 i
  have d : diff (fun _ => w) i = 0 := by fin_cases i <;> simp [diff]
  rw [d,current] at h
  have sin0 := (mul_eq_zero.mp ((mul_eq_zero.mp h.symm).resolve_left
    (show 3+g ≠ 0 by positivity))).resolve_left (hp i).ne'
  have k := congrFun hs.2 i
  simp only [growth,Spine.clr,Pi.zero_apply] at k
  have r := (R0_pos_lt_self _ (hp i)).1
  have c : 0 < cos (p.x i) := by
    apply pos_of_mul_pos_right _ r.le
    norm_num at k
    linarith [hp i]
  nlinarith [sin_sq_add_cos_sq (p.x i)]

/-! ## A rotating solution with genuine nonzero holonomy -/

def Inside (p : State) := ∀ i, |p.x i| ≤ 1/3 ∧ p.k i ∈ Str
private lemma vec2 (a b c : ℝ) : (![a,b,c] : V) 2 = c := rfl
def drive : V := ![0,108,216]
def pattern (a b k l : ℝ) : State := ⟨![a,a,-b],![k,k,l]⟩

private lemma trig_bounds {x : ℝ} (hx : |x| ≤ 1/3) :
    |sin x| ≤ 1/3 ∧ 17/18 ≤ cos x ∧ cos x ≤ 1 := by
  have h := abs_sin_sub_sin_le x 0
  rw [sin_zero,sub_zero,sub_zero] at h
  exact ⟨h.trans hx,by nlinarith [sq_abs x,abs_nonneg x,one_sub_sq_div_two_le_cos (x := x)],
    cos_le_one _⟩

private lemma strong_edge {q : ℝ} (hq : q ∈ Icc (0:ℝ) (9/10)) :
    ∃ x ∈ Ang, ∃ k ∈ Str, k*sin x = q ∧ R0 k*cos x = k/4 := by
  let z := fun k : ℝ => arcsin (q/k)
  have ratio (k : ℝ) (hk : k ∈ Str) : q/k ∈ Icc (0:ℝ) (3/10) := by
    have p : 0 < k := by linarith [hk.1]
    exact ⟨div_nonneg hq.1 p.le,(div_le_iff₀ p).mpr (by linarith [hq.2,hk.1])⟩
  have mem (k : ℝ) (hk : k ∈ Str) : z k ∈ Ang := by
    have e := ratio k hk
    have edge : 3/10 < sin (1/3) := by
      linarith [sin_gt_sub_cube (x := 1/3) (by norm_num) (by norm_num)]
    exact ⟨arcsin_nonneg.mpr e.1,(arcsin_le_iff_le_sin'
      (by constructor <;> linarith [pi_gt_three])).mpr (e.2.trans edge.le)⟩
  have cz : ContinuousOn z Str := continuous_arcsin.comp_continuousOn
    (continuousOn_const.div continuousOn_id (fun k hk => by change k ≠ 0; linarith [hk.1]))
  let f := fun k => R0 k*cos (z k)-k/4
  have cont : ContinuousOn f Str :=
    (continuous_R0.continuousOn.mul (continuous_cos.comp_continuousOn cz)).sub
      (continuousOn_id.div_const 4)
  have u : f 4 ≤ 0 := by
    have r := strong_bounds (k := 4) (by norm_num [Str])
    unfold f
    linarith [mul_le_of_le_one_right (by linarith [r.1] : 0 ≤ R0 4) (cos_le_one (z 4)),r.2.1]
  have l : 0 ≤ f 3 := by
    have r := (strong_bounds (k := 3) (by norm_num [Str])).1
    have m := mem 3 (by norm_num [Str])
    have c := (trig_bounds (show |z 3| ≤ 1/3 by rw [abs_of_nonneg m.1]; exact m.2)).2.1
    unfold f
    nlinarith
  obtain ⟨k,hk,hf⟩ := intermediate_value_Icc' (by norm_num : (3:ℝ) ≤ 4) cont ⟨u,l⟩
  refine ⟨z k,mem k hk,k,hk,?_,sub_eq_zero.mp hf⟩
  obtain ⟨a,b⟩ := ratio k hk
  rw [show sin (z k) = q/k from sin_arcsin (by linarith) (by linarith),
    mul_div_cancel₀ _ (show k ≠ 0 by linarith [hk.1])]

private lemma curved {a b k l : ℝ} (ha : a ∈ Ang) (hb : b ∈ Ang)
    (hk : k ∈ Str) (hl : l ∈ Str) (qa : k*sin a = 9/20) (qb : l*sin b = 9/10)
    (fa : R0 k*cos a = k/4) (fb : R0 l*cos b = l/4) : cos (a+a-b) ≠ 1 := by
  have kp : 0 < k := by linarith [hk.1]
  have lp : 0 < l := by linarith [hl.1]
  have sa : 0 < sin a := pos_of_mul_pos_right (by linarith : 0 < k*sin a) kp.le
  have ap : 0 < a := lt_of_lt_of_le sa (sin_le ha.1)
  intro eq
  have z := (cos_eq_one_iff_of_lt_of_lt (by linarith [hb.2,pi_gt_three])
    (by linarith [ha.2,hb.1,pi_gt_three])).mp eq
  have e : b = 2*a := by linarith
  have ca := cos_lt_cos_of_nonneg_of_le_pi ha.1 (by linarith [hb.2,pi_gt_three] : b ≤ π)
    (by linarith)
  have lk : l ≤ k := by
    by_contra! gt
    have u : k/R0 k < l/R0 l := SettledLattice.ratio_strictMonoOn kp lp gt
    rw [show k/R0 k = 4*cos a from (div_eq_iff (R0_pos_lt_self _ kp).1.ne').mpr (by linarith),
        show l/R0 l = 4*cos b from (div_eq_iff (R0_pos_lt_self _ lp).1.ne').mpr (by linarith)] at u
    linarith
  rw [e,sin_two_mul] at qb
  have lt := cos_lt_cos_of_nonneg_of_le_pi le_rfl (by linarith [ha.2,pi_gt_three] : a ≤ π) ap
  rw [cos_zero] at lt
  linarith only [qb,qa,mul_le_mul_of_nonneg_right lk sa.le,
    mul_lt_mul_of_pos_left lt (mul_pos lp sa)]

theorem rotating_pattern :
    ∃ p, Inside p ∧ Rest drive 237 p ∧ cos (total p.x) ≠ 1 ∧
      current p = ![9/20,9/20,-(9/10)] := by
  obtain ⟨a,ha,k,hk,qa,fa⟩ := strong_edge (q := 9/20) (by norm_num)
  obtain ⟨b,hb,l,hl,qb,fb⟩ := strong_edge (q := 9/10) (by norm_num)
  let p := pattern a b k l
  have q : current p = ![9/20,9/20,-(9/10)] := by
    funext i
    fin_cases i <;> simp [current,p,pattern,qa,qb,sin_neg]
  refine ⟨p,?_,⟨?_,?_⟩,?_,q⟩
  · intro i
    have ma : |a| ≤ 1/3 := by rw [abs_of_nonneg ha.1]; exact ha.2
    have mb : |-b| ≤ 1/3 := by rw [abs_neg,abs_of_nonneg hb.1]; exact hb.2
    fin_cases i
    · exact ⟨ma,hk⟩
    · exact ⟨ma,hk⟩
    · exact ⟨mb,hl⟩
  · funext i
    rw [reduced,q]
    fin_cases i <;> norm_num [diff,drive,total,vec2]
  · funext i
    fin_cases i <;> simp [growth,Spine.clr,p,pattern,fa,fb] <;> ring
  · simpa [p,pattern,total,sub_eq_add_neg] using curved ha hb hk hl qa qb fa fb

def phases (ω : V) (p : State) (t : ℝ) : V := fun i => t*sites ω p i
def links (ω : V) (p : State) (t : ℝ) : V := diff (phases ω p t) - p.x

/-- Lift any reduced lock back to a continuous solution with constant
strengths and constant loop angle. Link velocities need not vanish. -/
theorem realization {p : State} (h : Rest ω g p) (t : ℝ) :
    observe (phases ω p t) (links ω p t) p.k = p ∧ flux (links ω p t) = -total p.x ∧
    Flow ω 1 8 g (phases ω p) (links ω p) (fun _ => p.k) t := by
  have lagEq (u : ℝ) : lag (phases ω p u) (links ω p u) = p.x := sub_sub_cancel _ _
  have obs : observe (phases ω p t) (links ω p t) p.k = p := by rw [observe,lagEq]
  have d : Derives (phases ω p) (sites ω p) t := by
    intro i
    simpa [phases] using (hasDerivAt_id' t).mul_const (sites ω p i)
  have e : diff (sites ω p) = turns g p := sub_eq_zero.mp h.1
  refine ⟨obs,?_,?_,?_,?_⟩
  · rw [← lagEq t,loop_sum,neg_neg]
  · rw [obs]; exact d
  · rw [obs,← e]
    intro i
    fin_cases i
    · exact ((d 1).sub (d 0)).sub_const _
    · exact ((d 2).sub (d 1)).sub_const _
    · exact ((d 0).sub (d 2)).sub_const _
  · rw [obs,h.2]
    exact fun i => hasDerivAt_const t (p.k i)

/-! ## Nonlinear capture, including changes in holonomy -/

def advance (ω : V) (h : ℝ) (p : State) : State :=
  ⟨fun i => p.x i+h*drift ω 237 p i, fun i => p.k i+h*growth 1 8 p i⟩

def run (ω : V) (h : ℝ) (p : State) : ℕ → State
  | 0 => p
  | n+1 => advance ω h (run ω h p n)

def Close (p q : State) (d : ℝ) :=
  ∀ i, 6*|p.x i-q.x i| ≤ d ∧ |p.k i-q.k i| ≤ d

def StepOK (h : ℝ) := 0 < h ∧ h ≤ 1/960
def DriveOK (ω : V) := ∀ i, |diff ω i| ≤ 216

variable {h d x y k : ℝ} {p q : State}

private lemma sec {x y : ℝ} (hx : |x| ≤ 1/3) (hy : |y| ≤ 1/3) :
    ∃ a ∈ Icc (17/18:ℝ) 1, sin x - sin y = a*(x-y) := by
  have go (u v : ℝ) (hu : |u| ≤ 1/3) (hv : |v| ≤ 1/3) (lt : u < v) :
      ∃ a ∈ Icc (17/18:ℝ) 1, sin v - sin u = a*(v-u) := by
    obtain ⟨z,hz,e⟩ := exists_hasDerivAt_eq_slope sin cos lt continuous_sin.continuousOn
      (fun z _ => hasDerivAt_sin z)
    have h : |z| ≤ 1/3 := abs_le.mpr ⟨(abs_le.mp hu).1.trans hz.1.le,hz.2.le.trans (abs_le.mp hv).2⟩
    exact ⟨cos z,(trig_bounds h).2,((eq_div_iff (sub_ne_zero.mpr lt.ne')).mp e).symm⟩
  rcases lt_trichotomy x y with h|h|h
  · obtain ⟨t,ht,e⟩ := go x y hx hy h
    exact ⟨t,ht,by linarith⟩
  · exact ⟨1,by norm_num,by rw [h];ring⟩
  · exact go y x hy hx h

private lemma shrink_phase (hh : StepOK h) (hx : |x| ≤ 1/3) (hy : |y| ≤ 1/3)
    (hk : k ∈ Str) :
    |(x-y)-h*240*k*(sin x-sin y)| ≤ (1-680*h)*|x-y| := by
  obtain ⟨t,ht,e⟩ := sec hx hy
  have kt : k*t ∈ Icc (17/6:ℝ) 4 := by constructor <;> nlinarith [hk.1,hk.2,ht.1,ht.2]
  rw [e, show x-y-h*240*k*(t*(x-y)) = (1-h*240*(k*t))*(x-y) by ring,abs_mul]
  exact mul_le_mul_of_nonneg_right (abs_le.mpr
    ⟨by nlinarith [hh.1,hh.2,kt.2],by nlinarith [hh.1,kt.1]⟩) (abs_nonneg _)

private lemma total_bound {f : V} {c : ℝ} (hc : ∀ i, |f i| ≤ c) : |total f| ≤ 3*c := by
  unfold total
  exact (abs_add_le _ _).trans (by linarith [abs_add_le (f 0) (f 1),hc 0,hc 1,hc 2])

private lemma sum_bound (hp : Inside p) : |total (current p)| ≤ 4 := by
  have e (i : Fin 3) : |current p i| ≤ 4/3 := by
    obtain ⟨hx,hk⟩ := hp i
    rw [current,abs_mul,abs_of_nonneg (show 0 ≤ p.k i by linarith [hk.1])]
    nlinarith [(trig_bounds hx).1,hk.2,abs_nonneg (sin (p.x i))]
  linarith [total_bound e]

private lemma next_k (ω : V) (h : ℝ) (p : State) (i : Fin 3) :
    (advance ω h p).k i = Q h |p.x i| (p.k i) := by
  simp only [advance,growth,Q,bond,Spine.clr,cos_abs]

theorem trapping (hw : DriveOK ω) (hh : StepOK h) (hp : Inside p) :
    Inside (advance ω h p) := by
  intro i
  obtain ⟨hx,hk⟩ := hp i
  have sm : Small h := ⟨hh.1,by linarith [hh.2]⟩
  refine ⟨?_,by rw [next_k]; exact (invariant sm ⟨abs_nonneg _,hx⟩ hk).2⟩
  have a := shrink_phase hh hx (y := 0) (by norm_num) hk
  rw [sin_zero,sub_zero,sub_zero] at a
  have b := (abs_add_le (diff ω i) (total (current p))).trans (add_le_add (hw i) (sum_bound hp))
  have e : (advance ω h p).x i = (p.x i - h*240*p.k i*sin (p.x i)) +
      h*(diff ω i + total (current p)) := by
    simp only [advance,reduced,current]
    ring
  rw [e]
  refine (abs_add_le _ _).trans ?_
  rw [abs_mul h,abs_of_pos hh.1]
  linarith only [hh.1,mul_le_mul_of_nonneg_left hx (by linarith [hh.2] : 0 ≤ 1-680*h),
    mul_le_mul_of_nonneg_left b hh.1.le,a]

private lemma curr_diff (hp : Inside p) (hq : Inside q) (e : Close p q d) (i : Fin 3) :
    |current p i-current q i| ≤ d := by
  have eq : current p i-current q i =
      p.k i*(sin (p.x i)-sin (q.x i))+(p.k i-q.k i)*sin (q.x i) := by
    unfold current
    ring
  rw [eq]
  refine (abs_add_le _ _).trans ?_
  obtain ⟨a,b⟩ := e i
  have k := (hp i).2
  rw [abs_mul,abs_mul,abs_of_nonneg (show 0 ≤ p.k i by linarith [k.1])]
  have u := mul_le_mul k.2 (abs_sin_sub_sin_le (p.x i) (q.x i)) (abs_nonneg _) (by norm_num)
  have v := mul_le_mul b (trig_bounds (hq i).1).1 (abs_nonneg _) ((abs_nonneg _).trans b)
  linarith

/-- All edge phases and strengths may be disturbed independently.
The common torque feedback is included in the contraction estimate. -/
theorem contraction (ω : V) (hh : StepOK h) (hp : Inside p) (hq : Inside q)
    (e : Close p q d) : Close (advance ω h p) (advance ω h q) ((1-h/32)*d) := by
  have sum : |total (current p)-total (current q)| ≤ 3*d := by
    rw [show total (current p)-total (current q) = total (fun i => current p i-current q i)
      by unfold total;ring]
    exact total_bound (curr_diff hp hq e)
  intro i
  obtain ⟨x,k⟩ := hp i
  obtain ⟨y,l⟩ := hq i
  obtain ⟨a,b⟩ := e i
  have dn := (abs_nonneg _).trans b
  constructor
  · let u := p.x i-q.x i-h*240*p.k i*(sin (p.x i)-sin (q.x i))
    let v := (p.k i-q.k i)*sin (q.x i)
    have eq : (advance ω h p).x i - (advance ω h q).x i =
        u - h*240*v + h*(total (current p)-total (current q)) := by
      simp only [advance,reduced,current,u,v]
      ring
    have hu : |u| ≤ (1-680*h)*|p.x i-q.x i| := shrink_phase hh x y k
    have hv : |v| ≤ d*(1/3) := by
      unfold v
      rw [abs_mul]
      exact mul_le_mul b (trig_bounds y).1 (abs_nonneg _) dn
    rw [eq]
    have extra := abs_sub u (h*240*v)
    rw [abs_mul,abs_of_nonneg (by linarith [hh.1] : 0 ≤ h*240)] at extra
    have all := abs_add_le (u-h*240*v) (h*(total (current p)-total (current q)))
    rw [abs_mul h,abs_of_pos hh.1] at all
    linarith only [hu,all,extra,mul_le_mul_of_nonneg_left sum hh.1.le,
      mul_le_mul_of_nonneg_left hv hh.1.le,mul_nonneg hh.1.le dn,
      mul_le_mul_of_nonneg_left a (by linarith [hh.2] : 0 ≤ 1-680*h)]
  · rw [next_k,next_k]
    have c := DirectionalCapture.contraction (h := h) ⟨hh.1,by linarith [hh.2]⟩
      (show |p.x i| ∈ Ang from ⟨abs_nonneg _,x⟩) (show |q.x i| ∈ Ang from ⟨abs_nonneg _,y⟩) k l
    refine ((le_max_right _ _).trans c).trans (mul_le_mul_of_nonneg_left (max_le ?_ b)
      (by linarith [hh.2]))
    linarith [abs_abs_sub_abs_le_abs_sub (p.x i) (q.x i)]

theorem capture (hw : DriveOK ω) (hh : StepOK h) (hp : Inside p) (hq : Inside q)
    (lock : Rest ω 237 q) (n : ℕ) :
    Inside (run ω h p n) ∧ Close (run ω h p n) q (4*(1-h/32)^n) := by
  have eq : advance ω h q = q := by simp [advance,lock.1,lock.2]
  induction n with
  | zero =>
    refine ⟨hp,fun i => ?_⟩
    rw [run,pow_zero,mul_one]
    have x := (abs_sub (p.x i) (q.x i)).trans (add_le_add (hp i).1 (hq i).1)
    exact ⟨by linarith,abs_le.mpr (by constructor <;>
      linarith [(hp i).2.1,(hp i).2.2,(hq i).2.1,(hq i).2.2])⟩
  | succ n ih =>
    have c := contraction ω hh ih.1 hq ih.2
    rw [eq,show (1-h/32)*(4*(1-h/32)^n) = 4*(1-h/32)^(n+1) by ring] at c
    exact ⟨trapping hw hh ih.1,c⟩

/-- The loop angle itself returns. There is no neutral flux direction
inside the certified region, though absolute site frames are arbitrary. -/
theorem flux_capture (hw : DriveOK ω) (hh : StepOK h) (hp : Inside p) (hq : Inside q)
    (lock : Rest ω 237 q) :
    Tendsto (fun n => -total (run ω h p n).x) atTop (𝓝 (-total q.x)) := by
  have lim := (tendsto_pow_atTop_nhds_zero_of_lt_one
    (show 0 ≤ 1-h/32 by linarith [hh.2]) (by linarith [hh.1])).const_mul (2:ℝ)
  rw [mul_zero] at lim
  apply tendsto_iff_dist_tendsto_zero.mpr
  refine squeeze_zero (fun _ => dist_nonneg) (fun n => ?_) lim
  rw [Real.dist_eq,show -total (run ω h p n).x - -total q.x =
    total (fun i => q.x i-(run ω h p n).x i) by unfold total;ring]
  have b (i) : |q.x i-(run ω h p n).x i| ≤ 2*(1-h/32)^n/3 := by
    rw [abs_sub_comm]
    linarith only [((capture hw hh hp hq lock n).2 i).1]
  linarith only [total_bound b]

theorem drive_ok : DriveOK drive := by
  intro i
  fin_cases i <;> norm_num [drive,diff,vec2]

/-- A whole strongly coupled region heals in the undriven case. -/
theorem healing (hh : StepOK h) (hp : Inside p) :
    ∃ l ∈ Str, (∀ n, Close (run 0 h p n) ⟨0,fun _ => l⟩ (4*(1-h/32)^n)) ∧
      Tendsto (fun n => -total (run 0 h p n).x) atTop (𝓝 0) := by
  obtain ⟨a,ha,l,hl,qa,fa⟩ := strong_edge (q := 0) (by norm_num)
  have z := (mul_eq_zero.mp qa).resolve_left (show l ≠ 0 by linarith [hl.1])
  have ca : cos a = 1 := by
    have m := (trig_bounds (show |a| ≤ 1/3 by rw [abs_of_nonneg ha.1];exact ha.2)).2.1
    nlinarith [sin_sq_add_cos_sq a]
  rw [ca,mul_one] at fa
  let q : State := ⟨0,fun _ => l⟩
  have w : DriveOK 0 := by intro i; fin_cases i <;> norm_num [diff]
  have m : Inside q := fun i => ⟨by norm_num [q],hl⟩
  have rest : Rest 0 237 q := by
    constructor
    · funext i
      rw [reduced]
      fin_cases i <;> simp [diff,total,current,q]
    · funext i
      simp [growth,Spine.clr,q,fa]
      ring
  refine ⟨l,hl,fun n => (capture w hh hp m rest n).2,?_⟩
  simpa [q,total] using flux_capture w hh hp m rest

/-- At an exactly antipodal half-turn configuration every torque
vanishes. The strengths remain positive at each finite step and fade.
The phase is trapped, the living strengths are not stationary. -/
theorem antipodal (hh : StepOK h) (k : V) (hk : ∀ i, 0 < k i) (n : ℕ) :
    let a : V := ![π,-π,-π]
    let z := run 0 h ⟨a,k⟩ n
    z.x = a ∧ -total z.x = π ∧ ∀ i, z.k i ∈ Ioc (0:ℝ) ((1-h/4)^n*k i) := by
  intro a
  induction n with
  | zero =>
    refine ⟨rfl,?_,fun i => ⟨hk i,by simp [run]⟩⟩
    simp [run,a,total]
  | succ n ih =>
    let z := run 0 h ⟨a,k⟩ n
    obtain ⟨x,_,m⟩ := ih
    have zero : current z = 0 := by
      funext i
      change z.k i * sin (z.x i) = 0
      rw [show z.x = a from x]
      fin_cases i <;> simp [a]
    have eq : (advance 0 h z).x = a := by
      funext i
      simp only [advance,reduced,zero,show z.x = a from x]
      fin_cases i <;> simp [diff,total]
    refine ⟨eq,?_,fun i => ?_⟩
    · change -total (advance 0 h z).x = π
      rw [eq]
      simp [total,a]
    have c : cos (z.x i) = -1 := by
      rw [show z.x = a from x]
      fin_cases i <;> simp [a]
    have pos : 0 < z.k i := (m i).1
    have f : (advance 0 h z).k i = (1-h/4)*z.k i - h*R0 (z.k i) := by
      simp only [advance,growth,Spine.clr,c]
      ring
    change (advance 0 h z).k i ∈ _
    rw [f,pow_succ',mul_assoc]
    exact ⟨by nlinarith [hh.1,hh.2,SettledLattice.R0_lt_half pos],
      (sub_le_self _ (mul_nonneg hh.1.le (R0_pos_lt_self _ pos).1.le)).trans
        (mul_le_mul_of_nonneg_left (m i).2 (by linarith [hh.2]))⟩

/-! ## Fixed-link control on the same driven triangle -/

private lemma torque_bound (p : State) (hp : ∀ i, p.k i ∈ Ioc (0:ℝ) 4) (i : Fin 3) :
    |current p i| ≤ 4 := by
  rw [current,abs_mul,abs_of_pos (hp i).1]
  exact (mul_le_of_le_one_right (hp i).1.le (abs_sin_le_one _)).trans (hp i).2

def corrector (i : Fin 3) := (7/20) / diff drive i

private lemma correction (i : Fin 3) (p : State) (hp : ∀ i, p.k i ∈ Ioc (0:ℝ) 4) :
    |corrector i| ≤ 1/300 ∧ |corrector i * drift drive 0 p i - 7/20| ≤ 2/25 := by
  have a : |corrector i| ≤ 1/300 := by fin_cases i <;> norm_num [corrector,diff,drive,vec2]
  have b : corrector i * diff drive i = 7/20 := by
    fin_cases i <;> norm_num [corrector,diff,drive,vec2]
  have u : |drift drive 0 p i - diff drive i| ≤ 24 := by
    rw [reduced,show diff drive i - (3+(0:ℝ))*current p i + total (current p) - diff drive i =
      total (current p)-3*current p i by ring]
    refine (abs_sub _ _).trans ?_
    rw [abs_mul,abs_of_pos (by norm_num : (0:ℝ) < 3)]
    linarith [total_bound (torque_bound p hp),torque_bound p hp i]
  refine ⟨a,?_⟩
  rw [← b,← mul_sub,abs_mul]
  exact (mul_le_mul a u (abs_nonneg _) (by norm_num)).trans (by norm_num)

private lemma ratio (hk : k ∈ Ioc (0:ℝ) 4) : |R0 k/k - 7/20| ≤ 3/20 := by
  have e : R0 4/4 ≤ R0 k/k := gS1_strictAnti.antitoneOn hk.1 (by norm_num) hk.2
  have f := (strong_bounds (k := 4) (by norm_num [Str])).1
  have u : R0 k/k ≤ 1/2 := (div_le_iff₀ hk.1).mpr (by linarith [SettledLattice.R0_lt_half hk.1])
  rw [abs_le]
  constructor <;> linarith

private lemma corrected_rate (i : Fin 3) (p : State) (hp : ∀ i, p.k i ∈ Ioc (0:ℝ) 4) :
    growth 1 8 p i / p.k i - corrector i*(cos (p.x i)*drift drive 0 p i) + 1/64 ≤ 0 := by
  have a := ratio (hp i)
  have b := (correction i p hp).2
  have m : |R0 (p.k i)/p.k i - corrector i*drift drive 0 p i| ≤ 3/20 + 2/25 := by
    rw [abs_sub_comm] at b
    exact (abs_sub_le _ (7/20) _).trans (add_le_add a b)
  have v := le_abs_self ((R0 (p.k i)/p.k i - corrector i*drift drive 0 p i)*cos (p.x i))
  rw [abs_mul] at v
  have e : growth 1 8 p i / p.k i = R0 (p.k i)/p.k i*cos (p.x i) - 1/4 := by
    have pos := (hp i).1
    unfold growth Spine.clr
    field_simp
    ring
  rw [e]
  linarith only [v,mul_le_mul m (abs_cos_le_one (p.x i)) (abs_nonneg _) (by norm_num)]

/-- Fixed directions, still living strengths. For any positive forward
solution starting below the ceiling, all three bonds decay. The
oscillator feedback has been bounded, never replaced by uniform motion. -/
theorem fixed_drain (flow : ∀ t ≥ 0, Flow drive 1 8 0 θ α K t)
    (pos : ∀ t ≥ 0, ∀ i, 0 < K t i) (init : ∀ i, K 0 i ≤ 4) (i : Fin 3) :
    Tendsto (fun t => K t i) atTop (𝓝 0) := by
  let p := fun t => observe (θ t) (α t) (K t)
  have cap (T : ℝ) (hT : 0 ≤ T) (j : Fin 3) : (p T).k j ∈ Ioc (0:ℝ) 4 := by
    have d (t) (ht : 0 ≤ t) := (flow t ht).strength j
    have wall := image_le_of_deriv_right_lt_deriv_boundary
      (show ContinuousOn (fun t => K t j) (Icc 0 T) from
        fun t h => (d t h.1).continuousAt.continuousWithinAt)
      (fun t h => (d t h.1).hasDerivWithinAt) (B := fun _ => 4) (init j)
      (fun t => hasDerivAt_const t 4) (fun t _ eq => by
        change Spine.clr 1 (8:ℝ)⁻¹ ((p t).x j) (K t j) < 0
        change K t j = 4 at eq
        rw [eq,Spine.clr]
        have r := strong_bounds (k := 4) (by norm_num [Str])
        norm_num
        linarith [mul_le_of_le_one_right (by linarith [r.1] : 0 ≤ R0 4)
          (cos_le_one ((p t).x j)),r.2.1])
    exact ⟨pos T hT j,wall (right_mem_Icc.mpr hT)⟩
  let f := fun t => log (K t i)-corrector i*sin ((p t).x i)+t/64
  let d := fun t => growth 1 8 (p t) i / K t i -
    corrector i*(cos ((p t).x i)*drift drive 0 (p t) i) + 1/64
  have der (t) (ht : 0 ≤ t) : HasDerivAt f (d t) t := by
    have a := ((flow t ht).strength i).log (pos t ht i).ne'
    have b := ((relative_flow (flow t ht)).1 i).sin.const_mul (corrector i)
    exact (a.sub b).add ((hasDerivAt_id' t).div_const 64)
  have anti : AntitoneOn f (Ici 0) := by
    refine antitoneOn_of_deriv_nonpos (convex_Ici _)
      (fun t ht => (der t ht).continuousAt.continuousWithinAt)
      (fun t ht => (der t (interior_subset ht)).differentiableAt.differentiableWithinAt) ?_
    intro t ht
    have u : 0 ≤ t := interior_subset ht
    rw [(der t u).deriv]
    exact corrected_rate i (p t) (cap t u)
  have lim : Tendsto (fun t => log (K t i)) atTop atBot := by
    apply tendsto_atBot.mpr
    intro z
    filter_upwards [eventually_ge_atTop (0:ℝ),eventually_ge_atTop (64*(f 0+1-z))] with t ht hl
    have a : log (K t i)-corrector i*sin ((p t).x i)+t/64 ≤ f 0 := anti self_mem_Ici (mem_Ici.mpr ht) ht
    have b := le_abs_self (corrector i*sin ((p t).x i))
    rw [abs_mul] at b
    linarith only [a,b,hl,mul_le_mul (correction i (p t) (cap t ht)).1
      (abs_sin_le_one ((p t).x i)) (abs_nonneg _) (by norm_num)]
  exact (Real.tendsto_exp_atBot.comp lim).congr' ((eventually_ge_atTop 0).mono
    fun t ht => exp_log (pos t ht i))

/-- The detuned witness pays for both the site motion relative to its
drive and the winding links. Its circulation sum is zero although none
of its three individual currents vanish. -/
theorem steady_accounting {p : State} (rest : Rest drive 237 p)
    (q : current p = ![9/20,9/20,-(9/10)]) :
    total (turns 237 p) = 0 ∧ (∀ i, turns 237 p i ≠ 0) ∧
    production 1 8 237 p = 1458/5 ∧ work drive p = -(1458/5) := by
  refine ⟨((kirchhoff (by norm_num : (0:ℝ) < 237)).mp rest.1).1,?_,?_,?_⟩
  · intro i
    rw [turns,q]
    fin_cases i <;> norm_num
  · unfold production
    rw [rest.2,q]
    norm_num [total,force,vec2]
  · unfold work
    rw [q]
    norm_num [total,diff,drive,vec2]

def seed : State := ⟨0,fun _ => 3⟩

/-- Start from zero flux and three understrength bonds. The first
strength updates are strictly positive and the limiting flux is
nontrivial. No plaquette energy is included. -/
theorem builds_flux (hh : StepOK h) :
    ∃ q, Inside q ∧ Rest drive 237 q ∧ cos (total q.x) ≠ 1 ∧
      (∀ i, 3 < (run drive h seed 1).k i) ∧
      (∀ n, Inside (run drive h seed n) ∧ Close (run drive h seed n) q (4*(1-h/32)^n)) ∧
      Tendsto (fun n => -total (run drive h seed n).x) atTop (𝓝 (-total q.x)) := by
  obtain ⟨q,m,r,u,_⟩ := rotating_pattern
  have z : Inside seed := fun _ => by norm_num [seed,Str]
  refine ⟨q,m,r,u,?_,capture drive_ok hh z m r,flux_capture drive_ok hh z m r⟩
  intro i
  change 3 < 3+h*Spine.clr 1 (8:ℝ)⁻¹ 0 3
  apply lt_add_of_pos_right _ (mul_pos hh.1 ?_)
  norm_num [Spine.clr]
  linarith [(strong_bounds (k := 3) (by norm_num [Str])).1]

end

def node_loop_sum : NodeMeta :=
  { decl := ``loop_sum, rung := 0, kind := .proven, root := .mathematics,
    title := "Oriented relative angles sum to the negative lifted loop holonomy",
    paper := "LivingGaugeTriangle.lean" }

def node_gauge : NodeMeta :=
  { decl := ``gauge, rung := 0, kind := .proven, root := .mathematics,
    title := "Independent site frame changes preserve the observed living state and flux",
    paper := "LivingGaugeTriangle.lean" }

def node_reduced : NodeMeta :=
  { decl := ``reduced, rung := 0, kind := .proven, root := .mathematics,
    title := "All relative phases share the same sum of edge currents",
    paper := "LivingGaugeTriangle.lean" }

def node_flux_rate : NodeMeta :=
  { decl := ``flux_rate, rung := 0, kind := .proven, root := .mathematics,
    title := "The relative angle sum changes oppositely to flux and flux rate equals mobility times net current",
    paper := "LivingGaugeTriangle.lean" }

def node_kirchhoff : NodeMeta :=
  { decl := ``kirchhoff, rung := 0, kind := .proven, root := .mathematics,
    title := "A constant relative pattern with common positive mobility has balanced currents and zero flux rate",
    paper := "LivingGaugeTriangle.lean" }

def node_relative_flow : NodeMeta :=
  { decl := ``relative_flow, rung := 0, kind := .proven, root := .mathematics,
    title := "The nine continuous velocities induce the reduced phase field and exact flux derivative",
    paper := "LivingGaugeTriangle.lean" }

def node_joint_rate : NodeMeta :=
  { decl := ``joint_rate, rung := 0, kind := .proven, root := .spine,
    title := "Triangle capital rate separates site, CLR and link production from signed detuning work",
    paper := "LivingGaugeTriangle.lean" }

def node_nonnegative : NodeMeta :=
  { decl := ``nonnegative, rung := 0, kind := .proven, root := .spine,
    title := "All internal triangle production terms are nonnegative for positive strengths",
    paper := "LivingGaugeTriangle.lean" }

def node_frustrated : NodeMeta :=
  { decl := ``frustrated, rung := 0, kind := .proven, root := .mathematics,
    title := "Nontrivial holonomy prevents simultaneous perfect alignment",
    paper := "LivingGaugeTriangle.lean" }

def node_half_turn : NodeMeta :=
  { decl := ``half_turn, rung := 0, kind := .proven, root := .mathematics,
    title := "The half-turn frustration ceiling is three halves",
    paper := "LivingGaugeTriangle.lean" }

def node_half_turn_witness : NodeMeta :=
  { decl := ``half_turn_witness, rung := 0, kind := .proven, root := .mathematics,
    title := "Equal sharing attains the sharp frozen ceiling and starts unwinding with living links",
    paper := "LivingGaugeTriangle.lean" }

def node_undriven_rest : NodeMeta :=
  { decl := ``undriven_rest, rung := 0, kind := .proven, root := .mathematics,
    title := "A positive stationary undriven triangle must align on every edge",
    paper := "LivingGaugeTriangle.lean" }

def node_rotating_pattern : NodeMeta :=
  { decl := ``rotating_pattern, rung := 0, kind := .proven, root := .mathematics,
    title := "A detuned living triangle has a strong rotating pattern with nontrivial holonomy",
    paper := "LivingGaugeTriangle.lean" }

def node_realization : NodeMeta :=
  { decl := ``realization, rung := 0, kind := .proven, root := .mathematics,
    title := "A reduced lock lifts to an exact continuous solution with steady loop angle",
    paper := "LivingGaugeTriangle.lean" }

def node_trapping : NodeMeta :=
  { decl := ``trapping, rung := 0, kind := .proven, root := .spine,
    title := "A six-dimensional relative rectangle traps the simultaneous living triangle update",
    paper := "LivingGaugeTriangle.lean" }

def node_contraction : NodeMeta :=
  { decl := ``contraction, rung := 0, kind := .proven, root := .spine,
    title := "The full relative Euler map contracts including the common current feedback",
    paper := "LivingGaugeTriangle.lean" }

def node_capture : NodeMeta :=
  { decl := ``capture, rung := 0, kind := .proven, root := .spine,
    title := "Every perturbed seed in the box stays strong and converges geometrically to the lock",
    paper := "LivingGaugeTriangle.lean" }

def node_flux_capture : NodeMeta :=
  { decl := ``flux_capture, rung := 0, kind := .proven, root := .spine,
    title := "The loop holonomy returns under independent phase and strength disturbances",
    paper := "LivingGaugeTriangle.lean" }

def node_drive_ok : NodeMeta :=
  { decl := ``drive_ok, rung := 0, kind := .proven, root := .mathematics,
    title := "The three distinct site frequencies meet the triangle capture bounds",
    paper := "LivingGaugeTriangle.lean" }

def node_healing : NodeMeta :=
  { decl := ``healing, rung := 0, kind := .proven, root := .spine,
    title := "An undriven strongly coupled region heals to alignment and zero lifted flux",
    paper := "LivingGaugeTriangle.lean" }

def node_antipodal : NodeMeta :=
  { decl := ``antipodal, rung := 0, kind := .proven, root := .spine,
    title := "Antipodal edges can retain a half turn while their positive strengths decay",
    paper := "LivingGaugeTriangle.lean" }

def node_fixed_drain : NodeMeta :=
  { decl := ``fixed_drain, rung := 0, kind := .proven, root := .mathematics,
    title := "All three continuous fixed-direction controls drain under the same detuning for positive bounded seeds",
    paper := "LivingGaugeTriangle.lean" }

def node_steady_accounting : NodeMeta :=
  { decl := ``steady_accounting, rung := 0, kind := .proven, root := .spine,
    title := "The rotating triangle has three moving links and work exactly cancels internal production",
    paper := "LivingGaugeTriangle.lean" }

def node_builds_flux : NodeMeta :=
  { decl := ``builds_flux, rung := 0, kind := .proven, root := .spine,
    title := "From zero flux all three bonds strengthen and the loop acquires nontrivial holonomy",
    paper := "LivingGaugeTriangle.lean" }

end Foundation.Rung0.LivingGaugeTriangle
