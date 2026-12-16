import Foundation.Rung0_Substrate.LivingDirectionalTransport
import Foundation.Rung0_Substrate.R0Monotone

/-!
# Capture and loss of lock for a living directional bond

Keep the detuning and free mobility of LivingDirectionalTransport.
The unit-strength solution is a saddle of the reduced continuous field.
A stronger solution attracts an entire rectangle for sufficiently small
simultaneous Euler steps. This is the two-coordinate bulk CLR system.
There is no additional slow strength coordinate in this discretization.
The spring obstruction is a continuous statement on the real lift.
-/

namespace Foundation.Rung0.DirectionalCapture

open Foundation.Meta Foundation.Bessel LivingDirectionalTransport
open CliffordMotherPrimitive JointCoherenceAscent AutonomousElasticSlip PacemakerCycle Real Filter Set Topology

noncomputable section

/-! ## An analytic lower bound for the Bessel ratio -/

def susceptibility (k : ℝ) := 1 - R0 k ^ 2 - R0 k / k

def num (x : ℝ) := 192*x + 12*x^3
def den (x : ℝ) := 385 + 72*x^2 + x^4

/-- A rational barrier for the Riccati equation. The slack at zero gives
a strict initial derivative even though both functions vanish there. -/
theorem ratio_barrier {k : ℝ} (hk : 0 ≤ k) : num k ≤ den k * R0 k := by
  let f := fun x => num x - den x * R0 x
  let v := fun x : ℝ => if x = 0 then (1:ℝ)/2 else susceptibility x
  let d := fun x => 192+36*x^2 - ((144*x+4*x^3)*R0 x + den x*v x)
  have der (x : ℝ) : HasDerivAt f (d x) x := by
    have r : HasDerivAt R0 (v x) x := by
      by_cases h : x = 0
      · subst x
        simpa [v] using hasDerivAt_R0_zero
      · simpa [v,h,susceptibility] using hasDerivAt_R0 x h
    have dx := hasDerivAt_id' x
    have n : HasDerivAt num (192+36*x^2) x := by
      refine ((dx.const_mul 192).add ((hasDerivAt_pow 3 x).const_mul 12)).congr_deriv ?_
      norm_num
      ring
    have m : HasDerivAt den (144*x+4*x^3) x := by
      refine ((((hasDerivAt_pow 2 x).const_mul 72).const_add 385).add
        (hasDerivAt_pow 4 x)).congr_deriv ?_
      norm_num
      ring
    exact n.sub (m.mul r)
  have wall (x : ℝ) (hx : x ∈ Ico 0 k) (e : f x = 0) : d x < 0 := by
    rcases hx.1.eq_or_lt with h | h
    · subst x
      norm_num [d,v,den,R0_zero]
    have pos : 0 < den x := by unfold den; positivity
    have eq : R0 x = num x / den x := by
      rw [eq_div_iff pos.ne',mul_comm]
      exact (sub_eq_zero.mp e).symm
    have iden : d x * den x = -(385 + 96*x^2 + 2*x^4 + x^8) := by
      simp only [d,v,if_neg h.ne',susceptibility,eq]
      field_simp
      unfold num den
      ring
    exact neg_of_mul_neg_left (iden.trans_lt (by exact neg_neg_of_pos (by positivity))) pos.le
  have bound := image_le_of_deriv_right_lt_deriv_boundary
    (show ContinuousOn f (Icc 0 k) from fun x _ => (der x).continuousAt.continuousWithinAt)
    (fun x _ => (der x).hasDerivWithinAt) (B := fun _ => 0)
    (by simp [f,num,R0_zero]) (fun x => hasDerivAt_const x 0) wall
  exact sub_nonpos.mp (bound (right_mem_Icc.mpr hk))

abbrev Ang := Icc (0:ℝ) (1/3)
abbrev Str := Icc (3:ℝ) 4

variable {x y k l h : ℝ}

/-- Uniform value and derivative bounds throughout the strong branch box. -/
theorem strong_bounds (hk : k ∈ Str) :
    4/5 < R0 k ∧ R0 k < 1 ∧ 0 < susceptibility k ∧ susceptibility k ≤ 4/25 := by
  have pos : 0 < k := by linarith [hk.1]
  have base := ratio_barrier (k := 3) (by norm_num)
  norm_num [num,den] at base
  have lo : 4/5 < R0 k := by
    have m := R0_strictMonoOn.monotoneOn (show (3:ℝ) ∈ Ici 0 by norm_num)
      (show k ∈ Ici 0 from pos.le) hk.1
    linarith
  refine ⟨lo,R0_lt_one k,R0_deriv_pos k pos,?_⟩
  have d : 1/5 ≤ R0 k / k := (le_div_iff₀ pos).mpr (by linarith [hk.2])
  unfold susceptibility
  nlinarith

private lemma angles (hx : x ∈ Ang) :
    0 ≤ sin x ∧ sin x ≤ 1/3 ∧ 17/18 ≤ cos x ∧ cos x ≤ 1 := by
  obtain ⟨l,u⟩ := hx
  refine ⟨sin_nonneg_of_nonneg_of_le_pi l (by linarith [pi_gt_three]),
    (sin_le l).trans u,?_,cos_le_one _⟩
  nlinarith [one_sub_sq_div_two_le_cos (x := x)]

def gain := 2 + mobility

theorem benchmark :
    7/10 < sin offset ∧ sin offset < 9/10 ∧
    48 < gain ∧ gain < 80 ∧ detuning = gain * sin offset := by
  have eq := witness_lock.2.2.2.2.1
  unfold reduced adlerField at eq
  have drift : detuning = gain * sin offset := by unfold gain; linarith
  have lo : 48 < detuning := by unfold detuning; linarith [pi_gt_three]
  have hi : detuning < 56 := by unfold detuning; linarith [pi_lt_d2]
  have gp : 0 < gain := by unfold gain; linarith [witness_lock.2.2.1]
  have s : 0 < sin offset := pos_of_mul_pos_right (drift.symm.trans_gt (show 0 < detuning by linarith)) gp.le
  have c := witness_lock.2.1
  have c' : cos offset < 2/3 := by
    have low : 3/8 < R0 1 := by nlinarith [scha_sharp 1 zero_lt_one,(R0_pos_lt_self 1 zero_lt_one).1]
    have hz := witness_lock.2.2.2.2.2
    rw [Spine.clr] at hz
    norm_num at hz
    nlinarith
  have a : 7/10 < sin offset := by nlinarith [sin_sq_add_cos_sq offset]
  have b : sin offset < 9/10 := by nlinarith [sin_sq_add_cos_sq offset]
  exact ⟨a,b,by nlinarith,by nlinarith,drift⟩

/-! ## A second lock at the very same drive and mobility -/

def phase (x k : ℝ) := reduced detuning mobility k x
def bond (x k : ℝ) := Spine.clr 1 (8:ℝ)⁻¹ x k

private lemma phase_eq (x k : ℝ) : phase x k = gain * (sin offset - k*sin x) := by
  unfold phase reduced adlerField
  rw [benchmark.2.2.2.2]
  unfold gain
  ring

private lemma bond_eq (x k : ℝ) : bond x k = R0 k*cos x - k/4 := by
  unfold bond Spine.clr
  ring

private lemma left_force (hx : x ∈ Ang) : 0 < bond x 3 := by
  rw [bond_eq]
  have a := (strong_bounds (k := 3) (by norm_num [Str])).1
  have b := (angles hx).2.2.1
  nlinarith

private lemma right_force (_hx : x ∈ Ang) : bond x 4 < 0 := by
  rw [bond_eq]
  have a := strong_bounds (k := 4) (by norm_num [Str])
  linarith [mul_le_of_le_one_right (show 0 ≤ R0 4 by linarith [a.1]) (cos_le_one x),a.2.1]

private lemma edge : 3/10 < sin (1/3) := by
  linarith [sin_gt_sub_cube (x := 1/3) (by norm_num) (by norm_num)]

/-- Existence on the upper branch. The denser bond turns through a
smaller phase lag. Neither detuning nor direction mobility is retuned. -/
theorem upper_exists :
    ∃ x ∈ Ang, ∃ k ∈ Ioo (3:ℝ) 4, Locked 1 8 detuning mobility k x := by
  let z := fun k : ℝ => arcsin (sin offset / k)
  have ratio (k : ℝ) (hk : k ∈ Str) : sin offset / k ∈ Icc (0:ℝ) (3/10) := by
    have p : 0 < k := by linarith [hk.1]
    exact ⟨div_nonneg (by linarith [benchmark.1]) p.le,
      (div_le_iff₀ p).mpr (by linarith [benchmark.2.1,hk.1])⟩
  have mem (k : ℝ) (hk : k ∈ Str) : z k ∈ Ang := by
    have r := ratio k hk
    exact ⟨arcsin_nonneg.mpr r.1,(arcsin_le_iff_le_sin'
      (by constructor <;> linarith [pi_gt_three])).mpr (r.2.trans edge.le)⟩
  have cz : ContinuousOn z Str := continuous_arcsin.comp_continuousOn
    (continuousOn_const.div continuousOn_id (fun k hk => by change k ≠ 0; linarith [hk.1]))
  have cont : ContinuousOn (fun k => bond (z k) k) Str := by
    simp_rw [bond_eq]
    exact (continuous_R0.continuousOn.mul (continuous_cos.comp_continuousOn cz)).sub
      (continuousOn_id.div_const 4)
  have l := left_force (mem 3 (by norm_num [Str]))
  have u := right_force (mem 4 (by norm_num [Str]))
  obtain ⟨k,hk,hf⟩ := intermediate_value_Icc' (by norm_num : (3:ℝ) ≤ 4) cont ⟨u.le,l.le⟩
  change bond (z k) k = 0 at hf
  have kl := hk.1.lt_of_ne (by rintro rfl; linarith)
  have ku := hk.2.lt_of_ne (by rintro rfl; linarith)
  refine ⟨z k,mem k hk,k,⟨kl,ku⟩,?_,hf⟩
  change phase (z k) k = 0
  obtain ⟨a,b⟩ := ratio k hk
  rw [phase_eq,show sin (z k) = sin offset / k from sin_arcsin (by linarith) (by linarith),
    mul_div_cancel₀ _ (show k ≠ 0 by linarith),sub_self,mul_zero]

/-! ## Uniform nonlinear secants on the capture box -/

private lemma secant {f d : ℝ → ℝ} {a b m M : ℝ}
    (der : ∀ z ∈ Icc a b, HasDerivAt f (d z) z)
    (bound : ∀ z ∈ Icc a b, d z ∈ Icc m M) (hx : x ∈ Icc a b) (hy : y ∈ Icc a b) :
    ∃ t ∈ Icc m M, f x - f y = t * (x-y) := by
  have go (u v : ℝ) (hu : u ∈ Icc a b) (hv : v ∈ Icc a b) (lt : u < v) :
      ∃ t ∈ Icc m M, f v - f u = t * (v-u) := by
    have inc := Icc_subset_Icc hu.1 hv.2
    obtain ⟨z,hz,h⟩ := exists_hasDerivAt_eq_slope f d lt
      (fun z h => (der z (inc h)).continuousAt.continuousWithinAt)
      (fun z h => der z (inc (Ioo_subset_Icc_self h)))
    exact ⟨d z,bound z (inc (Ioo_subset_Icc_self hz)),((eq_div_iff (sub_ne_zero.mpr lt.ne')).mp h).symm⟩
  rcases lt_trichotomy x y with h|h|h
  · obtain ⟨t,ht,e⟩ := go x y hx hy h
    exact ⟨t,ht,by linarith⟩
  · exact ⟨d x,bound x hx,by rw [h]; ring⟩
  · exact go y x hy hx h

private lemma sine (hx : x ∈ Ang) (hy : y ∈ Ang) :
    ∃ t ∈ Icc (17/18:ℝ) 1, sin x - sin y = t*(x-y) :=
  secant (fun z _ => hasDerivAt_sin z) (fun _ hz => (angles hz).2.2) hx hy

private lemma response (hk : k ∈ Str) (hl : l ∈ Str) :
    ∃ t ∈ Icc (0:ℝ) (4/25), R0 k - R0 l = t*(k-l) :=
  secant (d := susceptibility) (fun z hz => hasDerivAt_R0 z (by linarith [hz.1]))
    (fun _ hz => ⟨(strong_bounds hz).2.2.1.le,(strong_bounds hz).2.2.2⟩) hk hl

def Small (h : ℝ) := 0 < h ∧ h ≤ 1/320

def P (h x k : ℝ) := x + h*phase x k
def Q (h x k : ℝ) := k + h*bond x k

private lemma p_delta (hh : Small h) (hx : x ∈ Ang) (hy : y ∈ Ang) (hk : k ∈ Str) :
    ∃ a ∈ Icc (0:ℝ) (1-h*gain*(17/6)), P h x k - P h y k = a*(x-y) := by
  obtain ⟨t,ht,e⟩ := sine hx hy
  obtain ⟨_,_,gl,gu,_⟩ := benchmark
  have A := mul_nonneg hh.1.le (show 0 ≤ gain by linarith)
  have B : h*gain ≤ 1/4 := by nlinarith [hh.1,hh.2]
  have kt : k*t ∈ Icc (17/6:ℝ) 4 := by
    constructor <;> nlinarith [hk.1,hk.2,ht.1,ht.2]
  refine ⟨1-h*gain*(k*t),⟨by nlinarith [kt.2],by nlinarith [kt.1]⟩,?_⟩
  simp only [P,phase_eq]
  linear_combination -h*gain*k*e

private lemma q_delta (hh : Small h) (hx : x ∈ Ang) (hk : k ∈ Str) (hl : l ∈ Str) :
    ∃ a ∈ Icc (0:ℝ) (1-h*(9/100)), Q h x k - Q h x l = a*(k-l) := by
  obtain ⟨t,ht,e⟩ := response hk hl
  obtain ⟨_,_,c,d⟩ := angles hx
  have tc : t*cos x ∈ Icc (0:ℝ) (4/25) := by
    constructor <;> nlinarith [ht.1,ht.2]
  refine ⟨1+h*(t*cos x-1/4),⟨by nlinarith [tc.1,hh.1,hh.2],by nlinarith [tc.2,hh.1]⟩,?_⟩
  simp only [Q,bond_eq]
  linear_combination h*cos x*e

/-- An inward-pointing rectangle with no projection or clipping. -/
theorem invariant (hh : Small h) (hx : x ∈ Ang) (hk : k ∈ Str) :
    P h x k ∈ Ang ∧ Q h x k ∈ Str := by
  obtain ⟨_,_,gp,_,_⟩ := benchmark
  have g : 0 < gain := by linarith
  have p0 : 0 < P h 0 k := by
    simp only [P,phase_eq,sin_zero,mul_zero,sub_zero,zero_add]
    exact mul_pos hh.1 (mul_pos g (by linarith [benchmark.1]))
  have p1 : P h (1/3) k < 1/3 := by
    rw [P,phase_eq]
    have n : sin offset - k*sin (1/3) < 0 := by nlinarith [edge,hk.1,benchmark.2.1]
    exact add_lt_of_neg_right _ (mul_neg_of_pos_of_neg hh.1 (mul_neg_of_pos_of_neg g n))
  have q0 : 3 < Q h x 3 := lt_add_of_pos_right _ (mul_pos hh.1 (left_force hx))
  have q1 : Q h x 4 < 4 := add_lt_of_neg_right _ (mul_neg_of_pos_of_neg hh.1 (right_force hx))
  obtain ⟨a,ha,ea⟩ := p_delta hh hx (show (0:ℝ) ∈ Ang by norm_num [Ang]) hk
  obtain ⟨b,hb,eb⟩ := p_delta hh (show (1/3:ℝ) ∈ Ang by norm_num [Ang]) hx hk
  obtain ⟨c,hc,ec⟩ := q_delta hh hx hk (show (3:ℝ) ∈ Str by norm_num [Str])
  obtain ⟨d,hd,ed⟩ := q_delta hh hx (show (4:ℝ) ∈ Str by norm_num [Str]) hk
  exact ⟨⟨p0.le.trans (sub_nonneg.mp (ea.symm ▸ mul_nonneg ha.1 (sub_nonneg.mpr hx.1))),
          (sub_nonneg.mp (eb.symm ▸ mul_nonneg hb.1 (sub_nonneg.mpr hx.2))).trans p1.le⟩,
        ⟨q0.le.trans (sub_nonneg.mp (ec.symm ▸ mul_nonneg hc.1 (sub_nonneg.mpr hk.1))),
          (sub_nonneg.mp (ed.symm ▸ mul_nonneg hd.1 (sub_nonneg.mpr hk.2))).trans q1.le⟩⟩

def gap (x k y l : ℝ) := max (6*|x-y|) |k-l|

/-- Pairwise contraction in a weighted maximum norm. This bound is
uniform across the whole box and uses exact nonlinear secants. -/
theorem contraction (hh : Small h) (hx : x ∈ Ang) (hy : y ∈ Ang)
    (hk : k ∈ Str) (hl : l ∈ Str) :
    gap (P h x k) (Q h x k) (P h y l) (Q h y l) ≤ (1-h/32)*gap x k y l := by
  let D := gap x k y l
  have X : 6*|x-y| ≤ D := le_max_left _ _
  have K : |k-l| ≤ D := le_max_right _ _
  have pos : 0 ≤ D := (abs_nonneg _).trans K
  have gp : 48 < gain := benchmark.2.2.1
  have hg := mul_nonneg hh.1.le (show 0 ≤ gain by linarith)
  refine max_le ?_ ?_
  · obtain ⟨a,ha,e⟩ := p_delta hh hx hy hk
    have cross : P h y k - P h y l = -(h*gain*sin y)*(k-l) := by
      simp only [P,phase_eq]
      ring
    have c := abs_sub_le (P h x k) (P h y k) (P h y l)
    rw [e,cross,abs_mul,abs_mul,abs_neg,abs_of_nonneg ha.1,
      abs_of_nonneg (mul_nonneg hg (angles hy).1)] at c
    have ax := mul_le_mul ha.2 X (by positivity) (ha.1.trans ha.2)
    have ck := mul_le_mul (mul_le_mul_of_nonneg_left (angles hy).2.1 hg) K
      (abs_nonneg _) (by linarith)
    have q : 0 ≤ h*D := mul_nonneg hh.1.le pos
    change _ ≤ (1-h/32)*D
    linarith only [c,ax,ck,mul_le_mul_of_nonneg_right gp.le q,q]
  · obtain ⟨a,ha,e⟩ := q_delta hh hx hk hl
    obtain ⟨t,ht,et⟩ := secant (f := cos) (d := fun u => -sin u) (m := -(1/3)) (M := 0)
      (fun z _ => hasDerivAt_cos z)
      (fun _ hz => ⟨neg_le_neg (angles hz).2.1,neg_nonpos.mpr (angles hz).1⟩) hx hy
    have cross : Q h x l - Q h y l = h*(R0 l*t)*(x-y) := by
      simp only [Q,bond_eq]
      linear_combination h*R0 l*et
    have c := abs_sub_le (Q h x k) (Q h x l) (Q h y l)
    have r := strong_bounds hl
    have rt : |R0 l*t| ≤ 1/3 := by
      rw [abs_mul,abs_of_pos (by linarith [r.1] : 0 < R0 l),abs_of_nonpos ht.2]
      nlinarith [r.2.1,ht.1,ht.2]
    rw [e,cross,abs_mul,abs_mul,abs_of_nonneg ha.1,abs_mul h,abs_of_pos hh.1] at c
    have ak := mul_le_mul ha.2 K (abs_nonneg _) (ha.1.trans ha.2)
    have cx := mul_le_mul (mul_le_mul_of_nonneg_left rt hh.1.le) X
      (by positivity) (mul_nonneg hh.1.le (by norm_num))
    change _ ≤ (1-h/32)*D
    linarith only [c,ak,cx,mul_nonneg hh.1.le pos]

def iterate (h x k : ℝ) : ℕ → ℝ × ℝ
  | 0 => (x,k)
  | n+1 =>
    let p := iterate h x k n
    (P h p.1 p.2, Q h p.1 p.2)

/-- Every seed in the box stays above the strength floor, and its
distance to the upper lock decays at least geometrically. -/
theorem capture (hh : Small h) (hx : x ∈ Ang) (hk : k ∈ Str)
    (hy : y ∈ Ang) (hl : l ∈ Str) (lock : Locked 1 8 detuning mobility l y) (n : ℕ) :
    let p := iterate h x k n
    p.1 ∈ Ang ∧ p.2 ∈ Str ∧ gap p.1 p.2 y l ≤ (1-h/32)^n * gap x k y l := by
  have py : P h y l = y := by simp [P,phase,lock.1]
  have qy : Q h y l = l := by simp [Q,bond,lock.2]
  induction n with
  | zero => simp [iterate,hx,hk]
  | succ n ih =>
    obtain ⟨a,b,c⟩ := ih
    have inv := invariant hh a b
    have d := contraction hh a hy b hl
    rw [py,qy] at d
    refine ⟨inv.1,inv.2,d.trans ?_⟩
    rw [pow_succ',mul_assoc]
    exact mul_le_mul_of_nonneg_left c (by linarith [hh.2])

/-- Convergence in both coordinates for every initial point of the box. -/
theorem converges (hh : Small h) (hx : x ∈ Ang) (hk : k ∈ Str)
    (hy : y ∈ Ang) (hl : l ∈ Str) (lock : Locked 1 8 detuning mobility l y) :
    Tendsto (iterate h x k) atTop (𝓝 (y,l)) := by
  have lim := (tendsto_pow_atTop_nhds_zero_of_lt_one
    (show 0 ≤ 1-h/32 by linarith [hh.2]) (by linarith [hh.1])).mul_const (gap x k y l)
  rw [zero_mul] at lim
  apply tendsto_iff_dist_tendsto_zero.mpr
  refine squeeze_zero (fun _ => dist_nonneg) (fun n => ?_) lim
  rw [Prod.dist_eq,Real.dist_eq,Real.dist_eq]
  apply le_trans _ (capture hh hx hk hy hl lock n).2.2
  apply max_le_max _ le_rfl
  linarith [abs_nonneg ((iterate h x k n).1-y)]

/-- Concrete perturbation of both coordinates. The first strength
update is strictly positive, and the target is the same for all seeds. -/
theorem moving_seed :
    ∃ y ∈ Ang, ∃ l ∈ Str, Locked 1 8 detuning mobility l y ∧
      0 < y ∧ 3 < l ∧ 3 < (iterate (1/320) 0 3 1).2 ∧
      Tendsto (iterate (1/320) 0 3) atTop (𝓝 (y,l)) := by
  obtain ⟨y,hy,l,hl,lock⟩ := upper_exists
  have h := Ioo_subset_Icc_self hl
  have a : (0:ℝ) ∈ Ang := by norm_num [Ang]
  refine ⟨y,hy,l,h,lock,hy.1.lt_of_ne ?_,hl.1,?_,
    converges (by norm_num [Small]) a (by norm_num [Str]) hy h lock⟩
  · rintro rfl
    have bad := lock.1
    simp [reduced,adlerField,detuning,pi_ne_zero] at bad
  · exact lt_add_of_pos_right _ (mul_pos (by norm_num : (0:ℝ) < 1/320) (left_force a))

/-! ## Branch and step-size diagnostics -/

def A (x k : ℝ) := gain*k*cos x
def B (x : ℝ) := gain*sin x
def C (x k : ℝ) := R0 k*sin x
def D (x k : ℝ) := 1/4 - susceptibility k*cos x

/-- Directional derivatives of the actual reduced equations. In order
(phase, strength) the Jacobian has rows (-A,-B) and (-C,-D). -/
theorem linearization (hk : 0 < k) (x u v : ℝ) :
    HasDerivAt (fun t => phase (x+t*u) (k+t*v)) (-(A x k*u+B x*v)) 0 ∧
    HasDerivAt (fun t => bond (x+t*u) (k+t*v)) (-(C x k*u+D x k*v)) 0 := by
  have dx := ((hasDerivAt_id' (0:ℝ)).mul_const u).const_add x
  have dk := ((hasDerivAt_id' (0:ℝ)).mul_const v).const_add k
  have dr : HasDerivAt (fun t => R0 (k+t*v)) (susceptibility k*(1*v)) 0 := by
    have r : HasDerivAt R0 (susceptibility k) (k+0*v) := by
      simpa [susceptibility] using hasDerivAt_R0 k hk.ne'
    exact r.comp 0 dk
  simp_rw [phase_eq,bond_eq]
  constructor
  · refine (((dk.mul dx.sin).const_sub (sin offset)).const_mul gain).congr_deriv ?_
    simp only [A,B,zero_mul,add_zero]
    ring
  · refine ((dr.mul dx.cos).sub (dk.div_const 4)).congr_deriv ?_
    simp only [C,D,zero_mul,add_zero]
    ring

def characteristic (x k z : ℝ) := (z+A x k)*(z+D x k) - B x*C x k

/-- Exact determinant test at any state of this constant-mobility field. -/
theorem saddle_test (x k : ℝ) :
    characteristic x k 0 < 0 ↔
      k*cos x*(1/4-susceptibility k*cos x) < R0 k*(sin x)^2 := by
  have g : 0 < gain := by linarith [benchmark.2.2.1]
  rw [show characteristic x k 0 = gain * (k*cos x*(1/4-susceptibility k*cos x) -
      R0 k*(sin x)^2) by unfold characteristic A B C D; ring,
    ← mul_zero gain, mul_lt_mul_iff_right₀ g, sub_neg]

private lemma roots_across {w : ℝ} (hw : characteristic x k w < 0) :
    ∃ u v : ℝ, u < w ∧ w < v ∧ ∀ z, characteristic x k z = (z-u)*(z-v) := by
  let m := (A x k + D x k)/2
  let q := (w+m)^2 - characteristic x k w
  have pos : 0 < q := sub_pos.mpr (hw.trans_le (sq_nonneg _))
  have sq : (√q)^2 = q := sq_sqrt pos.le
  have e : (w+m)^2 < (√q)^2 := by rw [sq]; unfold q; linarith
  have sp := sqrt_pos.mpr pos
  refine ⟨-m-√q,-m+√q,by nlinarith,by nlinarith,?_⟩
  intro z
  unfold q m characteristic at sq
  unfold q m characteristic
  linear_combination sq

/-- The old unit lock has one strictly growing and one strictly decaying
linear mode. It is a saddle, despite its positive alignment. -/
theorem unit_saddle :
    Locked 1 8 detuning mobility 1 offset ∧
    ∃ u v : ℝ, u < 0 ∧ 0 < v ∧ ∀ z, characteristic offset 1 z = (z-u)*(z-v) := by
  refine ⟨witness_lock.2.2.2.2,roots_across ((saddle_test _ _).mpr ?_)⟩
  have c := witness_lock.2.1
  have r : 3/8 < R0 1 := by nlinarith [scha_sharp 1 zero_lt_one,(R0_pos_lt_self 1 zero_lt_one).1]
  have u : cos offset < 2/3 := by
    have hz := witness_lock.2.2.2.2.2
    rw [Spine.clr] at hz
    norm_num at hz
    nlinarith
  have d : 0 < susceptibility 1 := R0_deriv_pos 1 zero_lt_one
  have s : 49/100 < sin offset ^ 2 := by nlinarith [benchmark.1]
  linarith only [mul_lt_mul_of_pos_right r (by linarith : 0 < sin offset ^ 2),
    mul_nonneg d.le (sq_nonneg (cos offset)),s,u]

/-- Both continuous linear modes decay throughout the upper box.
The fast mode overshoots at the old bulk Euler step of one over 32.
The nonlinear capture proof uses a finer step. -/
theorem upper_modes (hx : x ∈ Ang) (hk : k ∈ Str) :
    ∃ u v : ℝ, u < -64 ∧ -64 < v ∧ v < 0 ∧ 1+u/32 < -1 ∧
      ∀ z, characteristic x k z = (z-u)*(z-v) := by
  obtain ⟨s,t,c,d⟩ := angles hx
  obtain ⟨r,u,a,b⟩ := strong_bounds hk
  have gp := benchmark.2.2.1
  have G : 0 < gain := by linarith
  have ac : gain*(17/6) ≤ A x k := by
    unfold A
    rw [mul_assoc]
    exact mul_le_mul_of_nonneg_left (by nlinarith [hk.1]) G.le
  have dc : D x k ∈ Icc (9/100:ℝ) (1/4) := by unfold D; constructor <;> nlinarith
  have bc : B x*C x k ∈ Icc (0:ℝ) (gain/9) := by
    rw [B,C,show gain*sin x*(R0 k*sin x) = gain*(R0 k*(sin x)^2) by ring]
    have m : R0 k * (sin x)^2 ≤ 1/9 := by nlinarith [mul_le_of_le_one_left (sq_nonneg (sin x)) u.le]
    exact ⟨mul_nonneg G.le (mul_nonneg (by linarith) (sq_nonneg _)),by nlinarith⟩
  have neg : characteristic x k (-64) < 0 := by
    unfold characteristic
    exact sub_neg.mpr ((mul_neg_of_pos_of_neg (by linarith) (by linarith [dc.2])).trans_le bc.1)
  have pos : 0 < characteristic x k 0 := by
    unfold characteristic
    nlinarith [dc.1,bc.2]
  obtain ⟨j,v,hj,hv,eq⟩ := roots_across neg
  rw [eq] at pos
  exact ⟨j,v,hj,hv,by nlinarith,by linarith,eq⟩

/-! ## Every positive spring eventually loses relative lock -/

variable {θ K α : ℝ → ℝ} {b M Δ : ℝ}

/-- A finite real-lift spring can delay slips. Any positive stiffness
forces unbounded relative travel above twice the strength ceiling, even
with exactly the high mobility used for free capture. -/
theorem spring_slip (hb : 0 < b) (hd : 2*M < |Δ|)
    (cap : ∀ t ≥ 0, K t ∈ Icc 0 M)
    (ht : ∀ t ≥ 0, HasDerivAt θ (phaseRate Δ (θ t-α t) (K t)) t)
    (ha : ∀ t ≥ 0, HasDerivAt α
      (turn (fun _ => mobility) (θ t) (K t) (α t) (b*α t)) t) :
    Tendsto (fun t => |(θ t-α t) - (θ 0-α 0)|) atTop atTop := by
  let L := |α 0| + (M+1)/b
  have m := (cap 0 le_rfl).1.trans (cap 0 le_rfl).2
  have p : 0 < (M+1)/b := by positivity
  have lp : 0 < L := add_pos_of_nonneg_of_pos (abs_nonneg _) p
  have lb : M < b*L := by
    rw [show b*L = b*|α 0| + (M+1) by unfold L; field_simp]
    linarith [mul_nonneg hb.le (abs_nonneg (α 0))]
  apply tendsto_atTop.mpr
  intro z
  filter_upwards [eventually_ge_atTop (0:ℝ),eventually_ge_atTop ((z+2*L)/(|Δ|-2*M))] with T hT h
  have bounded := anchor_confines (θ := θ) (K := K) (γ := fun _ => mobility)
    (α := α) (T := T) lp lb (le_add_of_nonneg_right p.le)
    (fun t h => by rw [abs_of_nonneg (cap t h.1).1]; exact (cap t h.1).2)
    (fun _ _ => witness_lock.2.2.1) (fun t h => ha t h.1)
  have slip := travel_bound (Δ := Δ) (θ := θ) (K := K) hT
    (fun t h => cap t h.1) bounded (fun t h => ht t h.1)
  linarith only [slip,(div_le_iff₀ (sub_pos.mpr hd)).mp h]

/-- At the benchmark the living strength equation itself supplies the
upper cap. We assume a nonnegative continuous-time solution on the
forward half-line. This proves slip, with no conclusion of extinction. -/
theorem matched_spring (hb : 0 < b) (init : K 0 ≤ 4)
    (nonneg : ∀ t ≥ 0, 0 ≤ K t)
    (hk : ∀ t ≥ 0, HasDerivAt K (Spine.clr 1 (8:ℝ)⁻¹ (θ t-α t) (K t)) t)
    (ht : ∀ t ≥ 0, HasDerivAt θ (phaseRate detuning (θ t-α t) (K t)) t)
    (ha : ∀ t ≥ 0, HasDerivAt α
      (turn (fun _ => mobility) (θ t) (K t) (α t) (b*α t)) t) :
    Tendsto (fun t => |(θ t-α t) - (θ 0-α 0)|) atTop atTop := by
  apply spring_slip (M := 4) hb _ _ ht ha
  · unfold detuning
    linarith [le_abs_self (16*π),pi_gt_three]
  intro T hT
  have cap := image_le_of_deriv_right_lt_deriv_boundary
    (show ContinuousOn K (Icc 0 T) from fun t h => (hk t h.1).continuousAt.continuousWithinAt)
    (fun t h => (hk t h.1).hasDerivWithinAt) (B := fun _ => 4) init
    (fun t => hasDerivAt_const t 4) (fun t _ eq => by
      change bond (θ t-α t) (K t) < 0
      rw [eq,bond_eq]
      have r := strong_bounds (k := 4) (by norm_num [Str])
      linarith [mul_le_of_le_one_right (by linarith [r.1] : 0 ≤ R0 4)
        (cos_le_one (θ t-α t)),r.2.1])
  exact ⟨nonneg T hT,cap (right_mem_Icc.mpr hT)⟩

/-! ## Continuous capture via a weighted quadratic error -/

def energy (x k y l : ℝ) := (x-y)^2 + gain*(k-l)^2

private lemma quadratic {a b c d u v : ℝ}
    (ha : 17/6 ≤ a) (hb : 0 ≤ b) (hb' : b ≤ 1/3)
    (hc : -(1/3) ≤ c) (hc' : c ≤ 0) (hd : d ≤ 4/25) :
    u*(-a*u-b*v) + v*(c*u+(d-1/4)*v) ≤ -((u^2+v^2)/32) := by
  have cross : (c-b)*(u*v) ≤ 2/3 * |u| * |v| := by
    have cb : |c-b| ≤ 2/3 := abs_le.mpr ⟨by linarith,by linarith⟩
    refine (le_abs_self _).trans ?_
    rw [abs_mul,abs_mul, mul_assoc (2/3)]
    exact mul_le_mul_of_nonneg_right cb (by positivity)
  have sq := sq_nonneg (3 * |u| - |v| / 2)
  have young : 2/3 * |u| * |v| ≤ 2*u^2+v^2/18 := by
    linarith only [sq,sq_abs u,sq_abs v]
  linarith only [cross,young,mul_le_mul_of_nonneg_right ha (sq_nonneg u),
    mul_le_mul_of_nonneg_right hd (sq_nonneg v),sq_nonneg u,sq_nonneg v]

/-- The continuous bulk field dissipates a weighted distance to the
strong lock. This error is distinct from the driven capital. -/
theorem dissipation (hx : x ∈ Ang) (hy : y ∈ Ang) (hk : k ∈ Str) (hl : l ∈ Str)
    (lock : Locked 1 8 detuning mobility l y) :
    2*(x-y)*phase x k + 2*gain*(k-l)*bond x k ≤ -(energy x k y l / 16) := by
  obtain ⟨t,ht,st⟩ := sine hx hy
  obtain ⟨w,hw,rw'⟩ := response hk hl
  obtain ⟨j,hj,cj⟩ := secant (f := cos) (d := fun u => -sin u) (m := -(1/3)) (M := 0)
    (fun z _ => hasDerivAt_cos z)
    (fun _ hz => ⟨neg_le_neg (angles hz).2.1,neg_nonpos.mpr (angles hz).1⟩) hx hy
  have px : phase x k = gain*(-(k*t)*(x-y)-sin y*(k-l)) := by
    have p : phase y l = 0 := lock.1
    rw [phase_eq] at p ⊢
    linear_combination p - gain*k*st
  have qx : bond x k = R0 l*j*(x-y)+(w*cos x-1/4)*(k-l) := by
    have q : bond y l = 0 := lock.2
    rw [bond_eq] at q ⊢
    linear_combination q + R0 l*cj + cos x*rw'
  have r := strong_bounds hl
  have gp : 1 ≤ gain := by linarith [benchmark.2.2.1]
  have a : 17/6 ≤ k*t := by nlinarith [hk.1,ht.1]
  have c : -(1/3) ≤ R0 l*j := by nlinarith [hj.1,hj.2,r.2.1]
  have c' := mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ R0 l by linarith [r.1]) hj.2
  have d := (mul_le_of_le_one_right hw.1 (cos_le_one x)).trans hw.2
  have e := quadratic (u := x-y) (v := k-l) a (angles hy).1 (angles hy).2.1 c c' d
  rw [px,qx,energy]
  linarith only [mul_le_mul_of_nonneg_left e (show 0 ≤ gain by linarith),
    mul_le_mul_of_nonneg_right gp (sq_nonneg (x-y))]

def radius (y l : ℝ) := min (min y (1/3-y)) (min (l-3) (4-l))

theorem interior_lock (hy : y ∈ Ang) (hl : l ∈ Str)
    (lock : Locked 1 8 detuning mobility l y) : 0 < radius y l := by
  have p : phase y l = 0 := lock.1
  have q : bond y l = 0 := lock.2
  rw [phase_eq,mul_eq_zero,or_iff_right (show gain ≠ 0 by linarith [benchmark.2.2.1])] at p
  refine lt_min (lt_min (hy.1.lt_of_ne ?_) (sub_pos.mpr (hy.2.lt_of_ne ?_)))
    (lt_min (sub_pos.mpr (hl.1.lt_of_ne ?_)) (sub_pos.mpr (hl.2.lt_of_ne ?_)))
  · rintro rfl
    rw [sin_zero,mul_zero] at p
    linarith [benchmark.1]
  · rintro rfl
    nlinarith [edge,hl.1,benchmark.2.1]
  · rintro rfl
    linarith [left_force hy]
  · rintro rfl
    linarith [right_force hy]

private lemma sublevel (r : 0 < radius y l) (e : energy x k y l ≤ (radius y l)^2) :
    x ∈ Ang ∧ k ∈ Str := by
  unfold energy at e
  have a := mul_le_mul_of_nonneg_right (show 1 ≤ gain by linarith [benchmark.2.2.1])
    (sq_nonneg (k-l))
  have px : |x-y| ≤ radius y l := by nlinarith [sq_abs (x-y),sq_nonneg (k-l)]
  have pk : |k-l| ≤ radius y l := by nlinarith [sq_abs (k-l),sq_nonneg (x-y)]
  have m : radius y l ≤ min (min y (1/3-y)) (min (l-3) (4-l)) := le_rfl
  rw [le_min_iff,le_min_iff,le_min_iff] at m
  obtain ⟨x1,x2⟩ := abs_le.mp px
  obtain ⟨k1,k2⟩ := abs_le.mp pk
  rcases m with ⟨⟨a1,a2⟩,b1,b2⟩
  exact ⟨⟨by linarith,by linarith⟩,⟨by linarith,by linarith⟩⟩

/-- Conditional on a forward continuous solution, every positive initial
error budget inside the stated ellipsoid shrinks exponentially. The
barrier only needs the vector field on the ellipsoid, with no assumption
that the solution stays in the box. -/
theorem continuous_capture {ψ : ℝ → ℝ} {ε : ℝ}
    (hy : y ∈ Ang) (hl : l ∈ Str) (lock : Locked 1 8 detuning mobility l y)
    (hε : 0 < ε) (small : ε ≤ (radius y l)^2) (init : energy (ψ 0) (K 0) y l ≤ ε)
    (hp : ∀ t ≥ 0, HasDerivAt ψ (phase (ψ t) (K t)) t)
    (hk : ∀ t ≥ 0, HasDerivAt K (bond (ψ t) (K t)) t) (T : ℝ) (hT : 0 ≤ T) :
    ψ T ∈ Ang ∧ K T ∈ Str ∧ energy (ψ T) (K T) y l ≤ ε*exp (-T/32) := by
  let f := fun t => energy (ψ t) (K t) y l
  let v := fun t => 2*(ψ t-y)*phase (ψ t) (K t) + 2*gain*(K t-l)*bond (ψ t) (K t)
  let g := fun t : ℝ => ε*exp (-t/32)
  have der (t) (ht : 0 ≤ t) : HasDerivAt f (v t) t := by
    refine ((((hp t ht).sub_const y).pow 2).add
      ((((hk t ht).sub_const l).pow 2).const_mul gain)).congr_deriv ?_
    simp [v]
    ring
  have bar (t : ℝ) : HasDerivAt g (-(g t/32)) t := by
    refine ((((hasDerivAt_id' t).neg.div_const 32).exp).const_mul ε).congr_deriv ?_
    simp only [g, Pi.neg_apply]
    ring
  have size (t : ℝ) (ht : 0 ≤ t) : g t ≤ (radius y l)^2 :=
    (mul_le_of_le_one_right hε.le (exp_le_one_iff.mpr (by linarith))).trans small
  have r := interior_lock hy hl lock
  have bound := image_le_of_deriv_right_lt_deriv_boundary
    (show ContinuousOn f (Icc 0 T) from fun t h => (der t h.1).continuousAt.continuousWithinAt)
    (fun t h => (der t h.1).hasDerivWithinAt) (B := g) (by simpa [f,g] using init)
    bar (fun t h eq => by
      have z := sublevel r (x := ψ t) (k := K t) (eq.trans_le (size t h.1))
      have d : v t ≤ -(f t/16) := dissipation z.1 hy z.2 hl lock
      have p : 0 < g t := mul_pos hε (exp_pos _)
      linarith)
  have e : f T ≤ g T := bound (right_mem_Icc.mpr hT)
  have z := sublevel r (x := ψ T) (k := K T) (e.trans (size T hT))
  exact ⟨z.1,z.2,e⟩

/-- Uniqueness is local to the strong box. The unit saddle lies outside. -/
theorem unique_in_box (hx : x ∈ Ang) (hy : y ∈ Ang) (hk : k ∈ Str) (hl : l ∈ Str)
    (p : Locked 1 8 detuning mobility k x) (q : Locked 1 8 detuning mobility l y) :
    x = y ∧ k = l := by
  have e := dissipation hx hy hk hl q
  rw [show phase x k = 0 from p.1,show bond x k = 0 from p.2,energy] at e
  have h := mul_le_mul_of_nonneg_right (show 1 ≤ gain by linarith [benchmark.2.2.1])
    (sq_nonneg (k-l))
  constructor <;> nlinarith [sq_nonneg (x-y),sq_nonneg (k-l)]

end

def node_ratio_barrier : NodeMeta :=
  { decl := ``ratio_barrier, rung := 0, kind := .proven, root := .mathematics,
    title := "A rational lower barrier for the circle response follows from the Riccati equation",
    paper := "DirectionalCapture.lean" }

def node_strong_bounds : NodeMeta :=
  { decl := ``strong_bounds, rung := 0, kind := .proven, root := .mathematics,
    title := "Uniform response and susceptibility bounds on the strong interval",
    paper := "DirectionalCapture.lean" }

def node_benchmark : NodeMeta :=
  { decl := ``benchmark, rung := 0, kind := .proven, root := .mathematics,
    title := "The inherited detuning and free mobility fix the torque and bound the phase gain",
    paper := "DirectionalCapture.lean" }

def node_upper_exists : NodeMeta :=
  { decl := ``upper_exists, rung := 0, kind := .proven, root := .mathematics,
    title := "At the original drive and mobility a second positive CLR lock exists at higher strength",
    paper := "DirectionalCapture.lean" }

def node_invariant : NodeMeta :=
  { decl := ``invariant, rung := 0, kind := .proven, root := .spine,
    title := "Simultaneous bulk Euler steps preserve a strong rectangle without clipping",
    paper := "DirectionalCapture.lean" }

def node_contraction : NodeMeta :=
  { decl := ``contraction, rung := 0, kind := .proven, root := .spine,
    title := "The reduced Euler map contracts a weighted maximum norm across the rectangle",
    paper := "DirectionalCapture.lean" }

def node_capture : NodeMeta :=
  { decl := ``capture, rung := 0, kind := .proven, root := .spine,
    title := "Euler iterates remain above the strength floor and obey an explicit geometric error bound",
    paper := "DirectionalCapture.lean" }

def node_converges : NodeMeta :=
  { decl := ``converges, rung := 0, kind := .proven, root := .spine,
    title := "All seeds in the strong box converge to the rotating lock in both relative coordinates",
    paper := "DirectionalCapture.lean" }

def node_moving_seed : NodeMeta :=
  { decl := ``moving_seed, rung := 0, kind := .proven, root := .mathematics,
    title := "A seed perturbed in both coordinates strengthens on its first step and converges",
    paper := "DirectionalCapture.lean" }

def node_linearization : NodeMeta :=
  { decl := ``linearization, rung := 0, kind := .proven, root := .spine,
    title := "Exact line derivatives of the reduced phase and strength equations",
    paper := "DirectionalCapture.lean" }

def node_saddle_test : NodeMeta :=
  { decl := ``saddle_test, rung := 0, kind := .proven, root := .mathematics,
    title := "Phase feedback and susceptibility determine the sign of the Jacobian determinant",
    paper := "DirectionalCapture.lean" }

def node_unit_saddle : NodeMeta :=
  { decl := ``unit_saddle, rung := 0, kind := .proven, root := .mathematics,
    title := "The original unit-strength lock is a saddle of the reduced continuous field",
    paper := "DirectionalCapture.lean" }

def node_upper_modes : NodeMeta :=
  { decl := ``upper_modes, rung := 0, kind := .proven, root := .mathematics,
    title := "The strong box has two negative linear modes and the old bulk Euler step overshoots",
    paper := "DirectionalCapture.lean" }

def node_spring_slip : NodeMeta :=
  { decl := ``spring_slip, rung := 0, kind := .proven, root := .mathematics,
    title := "Every positive spring forces unbounded relative travel above twice the strength ceiling",
    paper := "DirectionalCapture.lean" }

def node_matched_spring : NodeMeta :=
  { decl := ``matched_spring, rung := 0, kind := .proven, root := .mathematics,
    title := "The living CLR supplies its own ceiling for the matched high-mobility spring obstruction",
    paper := "DirectionalCapture.lean" }

def node_dissipation : NodeMeta :=
  { decl := ``dissipation, rung := 0, kind := .proven, root := .spine,
    title := "A weighted quadratic error dissipates under the continuous reduced field",
    paper := "DirectionalCapture.lean" }

def node_interior_lock : NodeMeta :=
  { decl := ``interior_lock, rung := 0, kind := .proven, root := .mathematics,
    title := "A strong lock has a strictly positive margin to all four faces",
    paper := "DirectionalCapture.lean" }

def node_continuous_capture : NodeMeta :=
  { decl := ``continuous_capture, rung := 0, kind := .proven, root := .mathematics,
    title := "Forward continuous solutions in an explicit ellipsoid remain strong and contract exponentially",
    paper := "DirectionalCapture.lean" }

def node_unique_in_box : NodeMeta :=
  { decl := ``unique_in_box, rung := 0, kind := .proven, root := .mathematics,
    title := "The rotating equilibrium is unique in the strong box",
    paper := "DirectionalCapture.lean" }

end Foundation.Rung0.DirectionalCapture
