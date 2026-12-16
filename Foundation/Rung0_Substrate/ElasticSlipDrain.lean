import Foundation.Rung0_Substrate.AutonomousElasticSlip

/-!
# Does a returning elastic bond survive indefinitely?

A fixed working strength is a baseline control only. In continuous time
its alignment integral over one full turn is zero. Varying the strength
introduces an explicit correction in the logarithmic speed identity.

For the living simultaneous Euler map, near a free quarter turn per step,
we remove the leading cosine by a bounded trigonometric difference. The
residual and tether can then be bounded without replacing F by a constant
or treating successive phases as independent. All estimates below refer
to the exact circle response and the preceding module's signed pair.
-/

namespace Foundation.Rung0.ElasticSlipDrain

open Foundation.Meta Foundation.Bessel JointCoherenceAscent
open ElasticCoherenceAscent AutonomousElasticSlip Real Filter Set Topology

noncomputable section

/-! ## Continuous flow and the fixed-strength baseline -/

private lemma speed_pos {Δ f : ℝ} (hf : 0 < f) (hd : 2*f < Δ) (z : ℝ) :
    0 < phaseRate Δ z f := by
  unfold phaseRate PacemakerCycle.adlerField
  linarith only [hd, mul_le_mul_of_nonneg_left (sin_le_one z) hf.le]

/-- Alignment integrated with the actual residence time per angle,
for a fixed positive strength and a full slipping turn. -/
theorem frozen_integral {Δ f : ℝ} (hf : 0 < f) (hd : 2*f < Δ) :
    (∫ z in (0:ℝ)..(2*π), cos z / phaseRate Δ z f) = 0 := by
  have d (z : ℝ) (_ : z ∈ uIcc 0 (2*π)) :
      HasDerivAt (fun y => -log (phaseRate Δ y f) / (2*f)) (cos z / phaseRate Δ z f) z := by
    have h := (PacemakerCycle.adlerField_hasDerivAt Δ (2*f) z).log (speed_pos hf hd z).ne'
    refine (h.neg.div_const _).congr_deriv ?_
    unfold phaseRate
    field_simp
  have cont : Continuous (fun z => cos z / phaseRate Δ z f) := by
    refine continuous_cos.div ?_ (fun z => (speed_pos hf hd z).ne')
    unfold phaseRate PacemakerCycle.adlerField
    fun_prop
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt d (cont.intervalIntegrable _ _)]
  simp [phaseRate, PacemakerCycle.adlerField]

/-- Exact correction for a moving bond. Even when sine returns to its
initial value the velocity need not agree at the endpoints. -/
theorem moving_speed {θ F : ℝ → ℝ} {Δ t v : ℝ}
    (hθ : HasDerivAt θ (phaseRate Δ (θ t) (F t)) t)
    (hf : HasDerivAt F v t) (hs : 0 < phaseRate Δ (θ t) (F t)) :
    HasDerivAt (fun u => log (phaseRate Δ (θ u) (F u)))
      (-2*F t*cos (θ t) - 2*v*sin (θ t) / phaseRate Δ (θ t) (F t)) t := by
  have d := (((hf.const_mul 2).mul hθ.sin).const_sub Δ).log hs.ne'
  refine d.congr_deriv ?_
  change -(2*v*sin (θ t) + 2*F t*(cos (θ t)*phaseRate Δ (θ t) (F t))) /
    phaseRate Δ (θ t) (F t) = _
  field_simp
  ring

/-- Normalize by elapsed time. This evaluates the signed bulk drift on
a clamped orbit. It does not evolve the clamped strength. -/
theorem frozen_mean {θ : ℝ → ℝ} {Δ f T η r : ℝ} (hf : 0 < f) (hd : 2*f < Δ)
    (hT : 0 < T) (hη : 0 < η) (hr : 0 < r) (turn : θ T = θ 0 + 2*π)
    (flow : ∀ u ∈ Icc 0 T, HasDerivAt θ (phaseRate Δ (θ u) f) u) :
    (∫ u in (0:ℝ)..T, cos (θ u)) / T = 0 ∧
    (∫ u in (0:ℝ)..T, clrDrift η r (cos (θ u)) f) / T = -(η*(2*f/r)) ∧
    -(η*(2*f/r)) < 0 := by
  have d (u : ℝ) (hu : u ∈ uIcc 0 T) :
      HasDerivAt (fun t => -log (phaseRate Δ (θ t) f) / (2*f)) (cos (θ u)) u := by
    rw [uIcc_of_le hT.le] at hu
    have a := moving_speed (flow u hu) (hasDerivAt_const u f) (speed_pos hf hd _)
    refine (a.neg.div_const _).congr_deriv ?_
    simp only [mul_zero,zero_mul,zero_div,sub_zero]
    field_simp
  have cont : ContinuousOn (fun u => cos (θ u)) (Icc 0 T) :=
    fun u hu => (flow u hu).cos.continuousAt.continuousWithinAt
  have integr := cont.intervalIntegrable_of_Icc (μ := MeasureTheory.volume) hT.le
  have zero : (∫ u in (0:ℝ)..T, cos (θ u)) = 0 := by
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt d integr]
    simp [turn, phaseRate, PacemakerCycle.adlerField]
  refine ⟨by rw [zero,zero_div],?_,neg_neg_of_pos (by positivity)⟩
  unfold clrDrift
  rw [intervalIntegral.integral_const_mul,
    intervalIntegral.integral_sub (integr.mul_const _) intervalIntegrable_const,
    intervalIntegral.integral_mul_const, zero, intervalIntegral.integral_const]
  simp only [sub_zero, smul_eq_mul]
  field_simp
  ring

/-! ## Living Euler dynamics -/

/-- A band of fixed detunings around the previous witness. -/
def Band (Δ : ℝ) : Prop := |dt*Δ - π/2| ≤ 1/128

def tick (Δ : ℝ) (x : Pair) := advance rates dt Δ x

def correct (z : ℝ) : ℝ := (sin z - cos z)/128

def adjusted (x : Pair) : ℝ := log x.bond.fast - correct x.angle

def budget (x : Pair) : ℝ := adjusted x + 5*x.bond.slow

private lemma corr_bound (z : ℝ) : |correct z| ≤ 1/64 := by
  unfold correct
  rw [abs_le]
  constructor <;> linarith [neg_one_le_cos z,cos_le_one z,neg_one_le_sin z,sin_le_one z]

variable {Δ : ℝ} {x : Pair}

private lemma advance_error (hd : Band Δ) (hf : 0 < x.bond.fast) :
    |(tick Δ x).angle - (x.angle + π/2)| ≤ 1/128 + x.bond.fast/16 := by
  obtain ⟨l,u⟩ := PacemakerCycle.adlerField_bounds Δ (2*x.bond.fast) x.angle (by positivity)
  obtain ⟨lo,hi⟩ := abs_le.mp hd
  simp only [tick, advance, phaseRate, dt] at *
  rw [abs_le]
  constructor <;> linarith

/-- At a free quarter turn the correction difference is exactly cos θ / 64.
The bound charges both the detuning error and the actual feedback. -/
private lemma corr_step (hd : Band Δ) (hf : 0 < x.bond.fast) :
    cos x.angle/64 - (1/256 + x.bond.fast/32)/32 ≤
      correct (tick Δ x).angle - correct x.angle := by
  have e := advance_error hd hf
  have a := (abs_le.mp ((abs_sin_sub_sin_le _ _).trans e)).1
  have b := (abs_le.mp ((abs_cos_sub_cos_le _ _).trans e)).2
  rw [sin_add_pi_div_two] at a
  rw [cos_add_pi_div_two] at b
  unfold correct
  linarith

private lemma susceptibility {f : ℝ} (hf : 0 < f) (hu : f ≤ 26/25) :
    91/250 ≤ R0 f / f ∧ R0 f / f < 1/2 ∧ 1/2 - R0 f / f ≤ 13/100*f := by
  have l := (R0_pos_lt_self _ hf).1
  have u := SettledLattice.R0_lt_half hf
  have sq : R0 f ^ 2 ≤ 26/100*f := by nlinarith
  have low : 1/2-13/100*f ≤ R0 f/f := by
    rw [le_div_iff₀ hf]
    linarith only [scha_sharp f hf, mul_le_mul_of_nonneg_left sq hf.le]
  exact ⟨by linarith, (div_lt_iff₀ hf).mpr (by linarith), by linarith⟩

private lemma slow_step (Δ : ℝ) (x : Pair) :
    (tick Δ x).bond.slow = (639*x.bond.slow + x.bond.fast)/640 := by
  simp only [tick, advance, step, slowRate, dt, rates]
  ring

private lemma fast_ratio (Δ : ℝ) (x : Pair) (hf : 0 < x.bond.fast) :
    (tick Δ x).bond.fast / x.bond.fast =
      1 + (R0 x.bond.fast / x.bond.fast *
        (cos x.angle + (x.bond.slow-x.bond.fast)/2) - 1/4)/32 := by
  simp only [tick, advance, step, fastRate, structuralDrift, clrMobility, clrDrift, dt, rates]
  field_simp
  ring

private lemma fast_bounds (Δ : ℝ) (hf : x.bond.fast ∈ Ioc (0:ℝ) (26/25))
    (hs : x.bond.slow ∈ Ioc (0:ℝ) (26/25)) :
    0 < (tick Δ x).bond.fast ∧
    log (tick Δ x).bond.fast - log x.bond.fast ≤
      (cos x.angle/2 + 13/100*x.bond.fast + x.bond.slow/4 -
        91/500*x.bond.fast - 1/4)/32 := by
  let a := R0 x.bond.fast / x.bond.fast
  obtain ⟨lo,hi,err⟩ := susceptibility hf.1 hf.2
  have ha : 0 < a := lt_of_lt_of_le (by norm_num) lo
  have hc : -2 ≤ cos x.angle + (x.bond.slow-x.bond.fast)/2 := by
    linarith [neg_one_le_cos x.angle,hs.1,hf.2]
  have pos : 0 < (tick Δ x).bond.fast := by
    apply (div_pos_iff_of_pos_right hf.1).mp
    rw [fast_ratio _ _ hf.1]
    linarith only [mul_le_mul_of_nonneg_left hc ha.le,show a < 1/2 from hi]
  refine ⟨pos, ?_⟩
  rw [← log_div pos.ne' hf.1.ne']
  apply (log_le_sub_one_of_pos (div_pos pos hf.1)).trans
  rw [fast_ratio _ _ hf.1]
  have angle := mul_le_mul_of_nonneg_left (neg_one_le_cos x.angle) (sub_nonneg.mpr hi.le)
  linarith only [angle,err,mul_le_mul_of_nonneg_right hi.le hs.1.le,
    mul_le_mul_of_nonneg_right lo hf.1.le]

/-- Fast and stored strengths stay positive. The adjusted log pays for
phase feedback, the curvature of R₀ and the remaining stored surplus. -/
private lemma one_step (hd : Band Δ) (hf : x.bond.fast ∈ Ioc (0:ℝ) (26/25))
    (hs : x.bond.slow ∈ Ioc (0:ℝ) (26/25)) :
    0 < (tick Δ x).bond.fast ∧ (tick Δ x).bond.slow ∈ Ioc (0:ℝ) (26/25) ∧
    adjusted (tick Δ x) ≤ adjusted x +
      ((x.bond.slow-1)/4 - x.bond.fast/50 + 1/256)/32 := by
  obtain ⟨pos,logBound⟩ := fast_bounds Δ hf hs
  refine ⟨pos, ?_, ?_⟩
  · rw [slow_step]
    constructor <;> linarith [hf.1,hf.2,hs.1,hs.2]
  · unfold adjusted
    linarith only [logBound,corr_step hd hf.1,hf.1]

private structure Region (x : Pair) : Prop where
  pos : 0 < x.bond.fast
  slow : x.bond.slow ∈ Ioc (0:ℝ) (26/25)
  top : adjusted x ≤ 1/64

private lemma Region.fast (hx : Region x) : x.bond.fast ∈ Ioc (0:ℝ) (26/25) := by
  have a := hx.top
  unfold adjusted at a
  have b := (abs_le.mp (corr_bound x.angle)).2
  have lo := one_sub_inv_le_log_of_pos hx.pos
  have mid : 31/32 ≤ 1/x.bond.fast := by rw [one_div]; linarith
  exact ⟨hx.pos, by linarith only [(le_div_iff₀ hx.pos).mp mid]⟩

private lemma invariant (hd : Band Δ) (hx : Region x) :
    Region (tick Δ x) ∧ budget (tick Δ x) ≤ budget x - 1/6400 := by
  obtain ⟨hp,hs,hA⟩ := one_step hd hx.fast hx.slow
  refine ⟨⟨hp,hs,?_⟩,?_⟩
  · by_cases small : x.bond.fast ≤ 3/4
    · have top : adjusted x ≤ -1/4 + 1/64 := by
        unfold adjusted
        linarith [(abs_le.mp (corr_bound x.angle)).1, log_le_sub_one_of_pos hx.pos]
      linarith only [hA,top,hx.pos,hx.slow.2]
    linarith only [hA,hx.top,small,hx.slow.2]
  · unfold budget
    rw [slow_step]
    linarith only [hA,hx.fast.2]

/-- Uniform loss estimate. The potential includes the slow coordinate
so the positive stored contribution cannot supply net gain indefinitely. -/
theorem adjusted_loss (hd : Band Δ) (x : Pair)
    (hf : 0 < x.bond.fast) (hs : x.bond.slow ∈ Ioc (0:ℝ) (26/25))
    (ht : adjusted x ≤ 1/64) (n : ℕ) :
    let y := orbit rates dt Δ x n
    y.bond.fast ∈ Ioc (0:ℝ) (26/25) ∧ y.bond.slow ∈ Ioc (0:ℝ) (26/25) ∧
    adjusted y ≤ 1/64 ∧ budget y ≤ budget x - n/6400 := by
  induction n with
  | zero =>
    have hx : Region x := ⟨hf,hs,ht⟩
    exact ⟨hx.fast,hs,ht,by simp [orbit]⟩
  | succ n ih =>
    obtain ⟨f,s,a,d⟩ := ih
    obtain ⟨hy,dec⟩ := invariant hd ⟨f.1,s,a⟩
    refine ⟨hy.fast,hy.slow,hy.top,?_⟩
    change budget (tick Δ (orbit rates dt Δ x n)) ≤ _
    push_cast
    linarith only [dec,d]

private lemma initial : Region start := by
  refine ⟨zero_lt_one, by change (1:ℝ) ∈ Ioc (0:ℝ) (26/25); constructor <;> norm_num, ?_⟩
  change log 1 - correct start.angle ≤ 1/64
  rw [log_one]
  linarith [(abs_le.mp (corr_bound start.angle)).1]

/-- Uniform exponential envelope for both coordinates. The initial
constant is deliberately loose. The negative slope is per Euler step. -/
def envelope (n : ℕ) : ℝ := exp (6 - (n:ℝ)/6400)

private lemma envelope_next (n : ℕ) :
    (1 - 1/6400) * envelope n ≤ envelope (n+1) := by
  unfold envelope
  rw [show 6-((↑(n+1 : ℕ) : ℝ))/6400 = -1/6400+(6-(n:ℝ)/6400) by push_cast; ring, exp_add]
  exact mul_le_mul_of_nonneg_right (by linarith [add_one_le_exp (-1/6400)]) (exp_pos _).le

theorem drain_bound (hd : Band Δ) (n : ℕ) :
    let y := orbit rates dt Δ start n
    y.bond.fast ∈ Ioc (0:ℝ) (envelope n) ∧ y.bond.slow ∈ Ioc (0:ℝ) (2*envelope n) := by
  have fast (k : ℕ) : (orbit rates dt Δ start k).bond.fast ∈ Ioc (0:ℝ) (envelope k) := by
    obtain ⟨f,s,_,d⟩ := adjusted_loss hd start initial.pos initial.slow initial.top k
    refine ⟨f.1, (log_le_iff_le_exp f.1).mp ?_⟩
    have hi : budget start ≤ 1/64 + 5 :=
      add_le_add initial.top (by change (5:ℝ)*1 ≤ 5; norm_num)
    have cb := (abs_le.mp (corr_bound (orbit rates dt Δ start k).angle)).2
    unfold budget at d hi
    unfold adjusted at d hi
    linarith only [cb,d,hi,s.1]
  refine ⟨fast n,(adjusted_loss hd start initial.pos initial.slow initial.top n).2.1.1,?_⟩
  induction n with
  | zero =>
    change 1 ≤ 2 * envelope 0
    unfold envelope
    norm_num
    linarith [add_one_le_exp 6]
  | succ n ih =>
    change (tick Δ (orbit rates dt Δ start n)).bond.slow ≤ _
    rw [slow_step]
    linarith only [ih,(fast n).2,envelope_next n,(fast n).1]

/-- Both strengths vanish in the slipping regime even with the tether. -/
theorem eventual_drain (hd : Band Δ) :
    Tendsto (fun n => (orbit rates dt Δ start n).bond.fast) atTop (𝓝 0) ∧
    Tendsto (fun n => (orbit rates dt Δ start n).bond.slow) atTop (𝓝 0) := by
  have lim : Tendsto envelope atTop (𝓝 0) := by
    have eq : envelope = fun n : ℕ => exp 6 * exp (-1/6400) ^ n := by
      funext n
      rw [envelope, ← exp_nat_mul, ← exp_add]
      congr 1
      ring
    rw [eq]
    simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one (exp_pos (-1/6400)).le
      (exp_lt_one_iff.mpr (by norm_num))).const_mul (exp 6)
  exact ⟨squeeze_zero (fun n => (drain_bound hd n).1.1.le) (fun n => (drain_bound hd n).1.2) lim,
    squeeze_zero (fun n => (drain_bound hd n).2.1.le) (fun n => (drain_bound hd n).2.2)
      (by simpa using lim.const_mul 2)⟩

/-- Phase continues to wind as the bond weakens. -/
theorem winding (hd : Band Δ) (n : ℕ) :
    let X := orbit rates dt Δ start
    1 < (X (n+1)).angle - (X n).angle ∧ (X (n+1)).angle - (X n).angle < 2 := by
  have f := (adjusted_loss hd start initial.pos initial.slow initial.top n).1
  obtain ⟨lo,hi⟩ := abs_le.mp (advance_error hd f.1)
  intro X
  change 1 < (tick Δ (X n)).angle - (X n).angle ∧ (tick Δ (X n)).angle - (X n).angle < 2
  unfold X
  constructor <;> linarith only [lo,hi,f.2,pi_gt_three,pi_lt_four,pi_lt_d2]

/-! ## The same concrete orbit, through its second recovery -/

def sample := orbit rates dt (16*π) start

private lemma band_center : Band (16*π) := by
  unfold Band dt
  rw [show (1:ℝ)/32*(16*π)-π/2 = 0 by ring, abs_zero]
  norm_num

private lemma region_at (n : ℕ) : Region (sample n) := by
  obtain ⟨hf,hs,top,_⟩ := adjusted_loss band_center start initial.pos initial.slow initial.top n
  exact ⟨hf.1,hs,top⟩

private lemma shift (n : ℕ) :
    (sample (n+1)).angle = (sample n).angle + π/2 -
      (sample n).bond.fast * sin (sample n).angle / 16 := by
  change (advance rates dt (16*π) (sample n)).angle = _
  simp only [advance, dt, phaseRate, PacemakerCycle.adlerField]
  ring

private lemma drift (n : ℕ) :
    |(sample (n+1)).angle - ((sample n).angle + π/2)| ≤ 13/200 := by
  have f := (region_at n).fast
  rw [shift, abs_le]
  have hl := mul_le_mul_of_nonneg_left (neg_one_le_sin (sample n).angle) f.1.le
  have hu := mul_le_mul_of_nonneg_left (sin_le_one (sample n).angle) f.1.le
  constructor <;> linarith only [hl,hu,f.2]

private lemma position (n : ℕ) :
    |(sample n).angle - (π/3 + n*(π/2))| ≤ n*(13/200) := by
  induction n with
  | zero =>
    change |π/3 - (π/3 + ((0:ℕ):ℝ)*(π/2))| ≤ _
    simp
  | succ n ih =>
    obtain ⟨a,b⟩ := abs_le.mp ih
    obtain ⟨l,u⟩ := abs_le.mp (drift n)
    rw [abs_le]
    push_cast
    constructor <;> linarith only [a,b,l,u]

private lemma lower {n : ℕ} (neg : sin (sample n).angle < 0) :
    (sample n).angle + π/2 ≤ (sample (n+1)).angle := by
  rw [shift]
  linarith only [mul_neg_of_pos_of_neg (region_at n).pos neg]

private lemma angle_tests :
    cos (sample 1).angle ≤ -1/2 ∧ cos (sample 4).angle > 0 ∧
    cos (sample 5).angle < 0 ∧ cos (sample 6).angle < 0 ∧
    7/10 < cos (sample 7).angle := by
  have a := abs_le.mp (position 1)
  have b := abs_le.mp (position 2)
  have c := abs_le.mp (position 3)
  have d := abs_le.mp (position 4)
  have e := abs_le.mp (position 5)
  have f := abs_le.mp (position 6)
  have g := abs_le.mp (position 7)
  norm_num only [Nat.cast_ofNat, Nat.cast_one] at a b c d e f g
  refine ⟨?_,?_,?_,?_,?_⟩
  · have cmp := cos_le_cos_of_nonneg_of_le_pi (x := π - π/3) (y := (sample 1).angle)
      (by linarith [pi_pos]) (by linarith [a.2,pi_gt_three]) (by linarith [a.1,pi_gt_three])
    rw [cos_pi_sub,cos_pi_div_three] at cmp
    linarith
  · rw [← cos_sub_two_pi]
    apply cos_pos_of_mem_Ioo
    constructor <;> linarith [d.1,d.2,pi_gt_three]
  · rw [← cos_sub_two_pi]
    apply cos_neg_of_pi_div_two_lt_of_lt <;> linarith [e.1,e.2,pi_gt_three]
  · rw [← cos_sub_two_pi]
    apply cos_neg_of_pi_div_two_lt_of_lt <;> linarith [f.1,f.2,pi_gt_three]
  have b' : sin (sample 2).angle < 0 := by
    rw [← sin_sub_two_pi]
    apply sin_neg_of_neg_of_neg_pi_lt <;> linarith [b.1,b.2,pi_gt_three]
  have c' : sin (sample 3).angle < 0 := by
    rw [← sin_sub_two_pi]
    apply sin_neg_of_neg_of_neg_pi_lt <;> linarith [c.1,c.2,pi_gt_three]
  have f' : sin (sample 6).angle < 0 := by
    rw [← sin_sub_two_pi, ← sin_sub_two_pi]
    apply sin_neg_of_neg_of_neg_pi_lt <;> linarith [f.1,f.2,pi_gt_three]
  have l₃ : (sample 2).angle + π/2 ≤ (sample 3).angle := lower b'
  have l₄ : (sample 3).angle + π/2 ≤ (sample 4).angle := lower c'
  have l₅ : -(13/200:ℝ) ≤ (sample 5).angle - ((sample 4).angle + π/2) := (abs_le.mp (drift 4)).1
  have l₆ : -(13/200:ℝ) ≤ (sample 6).angle - ((sample 5).angle + π/2) := (abs_le.mp (drift 5)).1
  have l₇ : (sample 6).angle + π/2 ≤ (sample 7).angle := lower f'
  have dist : |(sample 7).angle - 2*π - 2*π| ≤ π/4 := by
    rw [abs_le]
    constructor <;> linarith only [b.1,l₃,l₄,l₅,l₆,l₇,g.2,pi_gt_d2]
  have cmp := cos_le_cos_of_nonneg_of_le_pi (abs_nonneg _) (by linarith [pi_pos]) dist
  rw [cos_abs,cos_sub_two_pi,cos_sub_two_pi,cos_pi_div_four] at cmp
  nlinarith [sq_sqrt (by norm_num : (0:ℝ) ≤ 2),sqrt_nonneg 2]

private def Keeps (n : ℕ) (q : ℝ) : Prop :=
  q * (sample n).bond.fast ≤ (sample n).bond.slow - (sample n).bond.fast

private lemma propagate {n : ℕ} {q u b : ℝ} (hq : 0 ≤ q) (hu : 0 ≤ u)
    (prior : Keeps n q)
    (support : b*(sample n).bond.fast ≤ (sample n).bond.fast/128 -
      R0 (sample n).bond.fast * cos (sample n).angle / 32)
    (room : u*(33/32) ≤ 49/50*q+b) : Keeps (n+1) u := by
  let y := sample n
  have H : Region y := region_at n
  have pos := H.pos
  have gap : q * y.bond.fast ≤ y.bond.slow - y.bond.fast := prior
  have gn := (mul_nonneg hq pos.le).trans gap
  have hr := (R0_pos_lt_self _ pos).1
  have half := SettledLattice.R0_lt_half pos
  let z := tick (16*π) y
  have eq : z.bond.fast = y.bond.fast - y.bond.fast/128 +
      R0 y.bond.fast * cos y.angle / 32 +
      R0 y.bond.fast * (y.bond.slow-y.bond.fast)/64 := by
    simp only [z,tick,advance,step,fastRate,structuralDrift,clrDrift,clrMobility,rates,dt]
    ring
  have ub : z.bond.fast ≤ 33/32*y.bond.fast := by
    have small : y.bond.slow-y.bond.fast ≤ 2 := by linarith [H.slow.2]
    linarith only [eq,half,mul_le_mul_of_nonneg_left small hr.le,
      mul_le_mul_of_nonneg_left (cos_le_one y.angle) hr.le,pos]
  have lb : (49/50*q+b)*y.bond.fast ≤ z.bond.slow-z.bond.fast := by
    have hs : z.bond.slow = (639*y.bond.slow+y.bond.fast)/640 := slow_step _ _
    have hc : b*y.bond.fast ≤ y.bond.fast/128 - R0 y.bond.fast * cos y.angle / 32 := support
    linarith only [eq,hs,hc,gap,gn,mul_le_mul_of_nonneg_right (R0_lt_one y.bond.fast).le gn]
  change u*z.bond.fast ≤ z.bond.slow-z.bond.fast
  linarith only [lb,mul_le_mul_of_nonneg_left ub hu,mul_le_mul_of_nonneg_right room pos.le]

private lemma default_support (n : ℕ) :
    (-1/128)*(sample n).bond.fast ≤ (sample n).bond.fast/128 -
      R0 (sample n).bond.fast * cos (sample n).angle / 32 := by
  have hf := (region_at n).pos
  linarith only [SettledLattice.R0_lt_half hf,
    mul_le_mul_of_nonneg_left (cos_le_one (sample n).angle) (R0_pos_lt_self _ hf).1.le]

private lemma opposed_support {n : ℕ} (hc : cos (sample n).angle < 0) :
    (1/128)*(sample n).bond.fast ≤ (sample n).bond.fast/128 -
      R0 (sample n).bond.fast * cos (sample n).angle / 32 := by
  linarith only [mul_neg_of_pos_of_neg (R0_pos_lt_self _ (region_at n).pos).1 hc]

private lemma second_gap : Keeps 7 (1/100) := by
  obtain ⟨h1,_,h5,h6,_⟩ := angle_tests
  have slip : Slip (16*π) := slip_example
  obtain ⟨_,_,_,_,h2,_,held,_⟩ := slip
  have k1 : Keeps 1 0 := by
    unfold Keeps
    rw [zero_mul]
    exact sub_nonneg.mpr (held 1 (by constructor <;> norm_num)).2.le
  have k2 : Keeps 2 (1/80) := by
    apply propagate (n := 1) (b := 13/1000) le_rfl (by norm_num) k1 _ (by norm_num)
    have hf := (region_at 1).pos
    have hr := (susceptibility hf (region_at 1).fast.2).1
    linarith only [mul_le_mul_of_nonneg_left h1 (R0_pos_lt_self _ hf).1.le,
      (le_div_iff₀ hf).mp hr,hf]
  have k3 : Keeps 3 (19/1000) := propagate (n := 2) (by norm_num) (by norm_num)
    k2 (opposed_support h2) (by norm_num)
  have k4 : Keeps 4 (1/100) := propagate (n := 3) (by norm_num) (by norm_num)
    k3 (default_support 3) (by norm_num)
  have k5 : Keeps 5 (1/1000) := propagate (n := 4) (by norm_num) (by norm_num)
    k4 (default_support 4) (by norm_num)
  have k6 : Keeps 6 (7/1000) := propagate (n := 5) (by norm_num) (by norm_num)
    k5 (opposed_support h5) (by norm_num)
  exact propagate (n := 6) (by norm_num) (by norm_num) k6 (opposed_support h6) (by norm_num)

/-- The original orbit recovers twice. After the second interruption
both the plain and the stored bond rise at matched phase and strength.
This is a local comparison at the two returns, not a race from time zero. -/
theorem second_recovery :
    Slip (16*π) ∧ 0 < cos (sample 4).angle ∧ cos (sample 5).angle < 0 ∧
    cos (sample 6).angle < 0 ∧ 7/10 < cos (sample 7).angle ∧
    0 < (sample 7).bond.fast ∧
    (sample 7).bond.fast/100 ≤ (sample 7).bond.slow - (sample 7).bond.fast ∧
    (sample 7).bond.fast < plain rates dt (sample 7) ∧
    plain rates dt (sample 7) < (sample 8).bond.fast := by
  obtain ⟨_,h4,h5,h6,h7⟩ := angle_tests
  have hf := (region_at 7).pos
  have gap : (sample 7).bond.fast/100 ≤ (sample 7).bond.slow - (sample 7).bond.fast := by
    have k := second_gap
    unfold Keeps at k
    linarith
  refine ⟨slip_example,h4,h5,h6,h7,hf,gap,?_,
    (return_advantage rates (h := dt) (by norm_num [dt]) (16*π) (sample 7) hf
      (sub_pos.mp (lt_of_lt_of_le (by positivity) gap))).2⟩
  have hr := (susceptibility hf (region_at 7).fast.2).1
  simp only [plain,clrDrift,rates,dt]
  linarith only [(le_div_iff₀ hf).mp hr, hf,
    mul_lt_mul_of_pos_right h7 (R0_pos_lt_self _ hf).1]

/-! ## The missing support, measured in cumulative alignment -/

/-- Any imposed or generated phase history with the same bond law must
supply this much cumulative alignment to retain strength ε at time N.
Only the strengths through N are bounded. The phase law is unrestricted. -/
theorem support_required (X : ℕ → Pair) (N : ℕ) {ε : ℝ} (he : 0 < ε)
    (survive : ε ≤ (X N).bond.fast)
    (box : ∀ i ≤ N, (X i).bond.fast ∈ Ioc (0:ℝ) (26/25) ∧
      (X i).bond.slow ∈ Ioc (0:ℝ) (26/25))
    (law : ∀ i < N, (X (i+1)).bond = (tick 0 (X i)).bond) :
    2/25*(N:ℝ) + 64*(log ε - (log (X 0).bond.fast + 5*(X 0).bond.slow)) ≤
      ∑ i ∈ Finset.range N, cos (X i).angle := by
  let L := fun i => log (X i).bond.fast + 5*(X i).bond.slow
  have stepBound (i : ℕ) (hi : i ∈ Finset.range N) :
      2/25 + 64*(L (i+1)-L i) ≤ cos (X i).angle := by
    have lt := Finset.mem_range.mp hi
    obtain ⟨hf,hs⟩ := box i lt.le
    have h := (fast_bounds 0 hf hs).2
    unfold L
    rw [law i lt, slow_step]
    linarith only [h,hf.2]
  have bound := Finset.sum_le_sum stepBound
  rw [Finset.sum_add_distrib,Finset.sum_const,Finset.card_range,nsmul_eq_mul,
    ← Finset.mul_sum,Finset.sum_range_sub] at bound
  have endpt := box N le_rfl
  unfold L at bound
  linarith only [bound, Real.log_le_log he survive, endpt.2.1]

/-- Feedback may bias the samples, but this detuning band cannot supply
the necessary sustained mean. Compare 73/1000 with 2/25. -/
theorem support_available (hd : Band Δ) (N : ℕ) :
    (∑ i ∈ Finset.range N, cos (orbit rates dt Δ start i).angle) ≤
      2 + 73/1000*(N:ℝ) := by
  let A := fun i => correct (orbit rates dt Δ start i).angle
  have upper (i : ℕ) (_ : i ∈ Finset.range N) :
      cos (orbit rates dt Δ start i).angle ≤ 73/1000 + 64*(A (i+1)-A i) := by
    have hf := (adjusted_loss hd start initial.pos initial.slow initial.top i).1
    change _ ≤ 73/1000 + 64*(correct (tick Δ (orbit rates dt Δ start i)).angle -
      correct (orbit rates dt Δ start i).angle)
    linarith only [corr_step hd hf.1, hf.2]
  have bound := Finset.sum_le_sum upper
  rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul,
    ← Finset.mul_sum, Finset.sum_range_sub] at bound
  unfold A at bound
  linarith only [bound, (abs_le.mp (corr_bound (orbit rates dt Δ start N).angle)).2,
    (abs_le.mp (corr_bound (orbit rates dt Δ start 0).angle)).1]

/-- Even at samples with a strict advantage the absolute size of the
extra step vanishes. The comparison always matches the current F and phase. -/
theorem fading_advantage (hd : Band Δ) :
    let X := orbit rates dt Δ start
    Tendsto (fun n => (X (n+1)).bond.fast - plain rates dt (X n)) atTop (𝓝 0) := by
  intro X
  have eq (n : ℕ) : (X (n+1)).bond.fast - plain rates dt (X n) =
      R0 (X n).bond.fast * ((X n).bond.slow - (X n).bond.fast) / 64 := by
    change (tick Δ (X n)).bond.fast - plain rates dt (X n) = _
    simp only [tick,advance,step,plain,fastRate,structuralDrift,clrMobility,rates,dt]
    ring
  simp_rw [eq]
  obtain ⟨hf,hs⟩ := eventual_drain hd
  have lim := (((continuous_R0.tendsto 0).comp hf).mul (hs.sub hf)).div_const 64
  rw [sub_self,mul_zero,zero_div] at lim
  exact lim

/-! ## Continuous comparison on a bounded working-strength interval -/

/-- A separate continuous estimate. Unlike the discrete invariant region,
the upper bound on F is supplied along the solution. No upper bound on
the slow strength or assumption of uniformly sampled angles is needed. -/
private lemma continuous_loss {f s z : ℝ} (hd : 32 ≤ Δ)
    (hf : f ∈ Ioc (0:ℝ) (26/25)) (hs : 0 ≤ s) :
    fastRate rates (cos z) f s / f - cos z * phaseRate Δ z f / (2*Δ) +
      5*slowRate rates f s ≤ -1/100 := by
  have hp : 0 < Δ := by linarith
  obtain ⟨lo,hi,err⟩ := susceptibility hf.1 hf.2
  have gainBound : fastRate rates (cos z) f s / f + 5*slowRate rates f s ≤
      cos z/2 + 99/500*f - 1/4 := by
    have eq : fastRate rates (cos z) f s / f + 5*slowRate rates f s =
        R0 f/f*(cos z+(s-f)/2) - 1/4 + (f-s)/4 := by
      simp only [fastRate,structuralDrift,clrMobility,clrDrift,slowRate,rates]
      have pos := hf.1
      field_simp
      ring
    rw [eq]
    linarith only [err,mul_le_mul_of_nonneg_left (neg_one_le_cos z) (sub_nonneg.mpr hi.le),
      mul_le_mul_of_nonneg_right hi.le hs, mul_le_mul_of_nonneg_right lo hf.1.le]
  have phase : cos z/2 - cos z * phaseRate Δ z f / (2*Δ) ≤ f/32 := by
    have trig : cos z * sin z ≤ 1 := by nlinarith [sin_sq_add_cos_sq z, sq_nonneg (cos z - sin z)]
    rw [show cos z/2 - cos z * phaseRate Δ z f / (2*Δ) = f*(cos z*sin z)/Δ by
      unfold phaseRate PacemakerCycle.adlerField
      field_simp
      ring]
    rw [div_le_iff₀ hp]
    linarith only [mul_le_mul_of_nonneg_left trig hf.1.le,mul_le_mul_of_nonneg_left hd hf.1.le]
  linarith only [gainBound,phase,hf.2]

/-- Conditional on a differentiable solution in the stated range,
the working strength has an exponentially decaying upper bound.
The bound includes a finite initial contribution from the backbone. -/
theorem continuous_envelope {θ F S : ℝ → ℝ} {T : ℝ}
    (hd : 32 ≤ Δ) (ht : 0 ≤ T)
    (hf : ∀ u ∈ Icc 0 T, F u ∈ Ioc (0:ℝ) (26/25))
    (hs : ∀ u ∈ Icc 0 T, 0 ≤ S u)
    (hθ : ∀ u ∈ Icc 0 T, HasDerivAt θ (phaseRate Δ (θ u) (F u)) u)
    (hF : ∀ u ∈ Icc 0 T, HasDerivAt F (fastRate rates (cos (θ u)) (F u) (S u)) u)
    (hS : ∀ u ∈ Icc 0 T, HasDerivAt S (slowRate rates (F u) (S u)) u) :
    F T ≤ exp (log (F 0) + 5*S 0 + 1/32 - T/100) := by
  let A := fun u => log (F u) - sin (θ u)/(2*Δ) + 5*S u
  have d (u : ℝ) (hu : u ∈ Icc 0 T) : HasDerivAt A
      (fastRate rates (cos (θ u)) (F u) (S u) / F u -
        cos (θ u) * phaseRate Δ (θ u) (F u) / (2*Δ) + 5*slowRate rates (F u) (S u)) u :=
    (((hF u hu).log (hf u hu).1.ne').sub ((hθ u hu).sin.div_const _)).add
      ((hS u hu).const_mul _)
  have loss (u : ℝ) (hu : u ∈ interior (Icc 0 T)) : deriv A u ≤ -1/100 := by
    have mem := interior_subset hu
    rw [(d u mem).deriv]
    exact continuous_loss hd (hf u mem) (hs u mem)
  have bound := (convex_Icc 0 T).image_sub_le_mul_sub_of_deriv_le
    (show ContinuousOn A (Icc 0 T) from fun u hu => (d u hu).continuousAt.continuousWithinAt)
    (fun u hu => (d u (interior_subset hu)).differentiableAt.differentiableWithinAt)
    loss 0 (left_mem_Icc.mpr ht) T (right_mem_Icc.mpr ht) ht
  have osc : sin (θ T)/(2*Δ) - sin (θ 0)/(2*Δ) ≤ 1/32 := by
    rw [← sub_div, div_le_iff₀ (by linarith : 0 < 2*Δ)]
    linarith [sin_le_one (θ T),neg_one_le_sin (θ 0)]
  apply (log_le_iff_le_exp (hf T (right_mem_Icc.mpr ht)).1).mp
  unfold A at bound
  linarith only [osc,bound,hs T (right_mem_Icc.mpr ht)]

/-- The stored strength also drains under the same continuous hypotheses.
The linear prefactor allows for all positive transfers from F. -/
theorem slow_envelope {θ F S : ℝ → ℝ} {T : ℝ} (hd : 32 ≤ Δ) (ht : 0 ≤ T)
    (hf : ∀ u ∈ Icc 0 T, F u ∈ Ioc (0:ℝ) (26/25))
    (hs : ∀ u ∈ Icc 0 T, 0 ≤ S u)
    (hθ : ∀ u ∈ Icc 0 T, HasDerivAt θ (phaseRate Δ (θ u) (F u)) u)
    (hF : ∀ u ∈ Icc 0 T, HasDerivAt F (fastRate rates (cos (θ u)) (F u) (S u)) u)
    (hS : ∀ u ∈ Icc 0 T, HasDerivAt S (slowRate rates (F u) (S u)) u) :
    S T ≤ (S 0 + exp (log (F 0) + 5*S 0 + 1/32)/20*T) / exp (T/100) := by
  let C := log (F 0) + 5*S 0 + 1/32
  let L := fun u => exp (u/100) * S u
  have d (u : ℝ) (hu : u ∈ Icc 0 T) :
      HasDerivAt L (exp (u/100) * (1/100) * S u + exp (u/100) * slowRate rates (F u) (S u)) u :=
    ((hasDerivAt_id' u).div_const 100).exp.mul (hS u hu)
  have upper (u : ℝ) (hu : u ∈ interior (Icc 0 T)) : deriv L u ≤ exp C / 20 := by
    have mem := interior_subset hu
    have inc : Icc 0 u ⊆ Icc 0 T := Icc_subset_Icc le_rfl mem.2
    have bound : F u ≤ exp (C-u/100) := continuous_envelope hd mem.1
      (fun v hv => hf v (inc hv)) (fun v hv => hs v (inc hv)) (fun v hv => hθ v (inc hv))
      (fun v hv => hF v (inc hv)) (fun v hv => hS v (inc hv))
    rw [exp_sub,le_div_iff₀ (exp_pos _)] at bound
    rw [(d u mem).deriv]
    simp only [slowRate,rates]
    linarith only [bound,mul_nonneg (exp_pos (u/100)).le (hs u mem)]
  have bound := (convex_Icc 0 T).image_sub_le_mul_sub_of_deriv_le
    (show ContinuousOn L (Icc 0 T) from fun u hu => (d u hu).continuousAt.continuousWithinAt)
    (fun u hu => (d u (interior_subset hu)).differentiableAt.differentiableWithinAt)
    upper 0 (left_mem_Icc.mpr ht) T (right_mem_Icc.mpr ht) ht
  rw [le_div_iff₀ (exp_pos _)]
  simp only [C,L,zero_div,exp_zero,one_mul,sub_zero] at bound
  linarith only [bound]

end

def node_frozen_integral : NodeMeta :=
  { decl := ``frozen_integral, rung := 0, kind := .proven, root := .mathematics,
    title := "The frozen-strength Adler alignment integral vanishes exactly over a slipping turn",
    paper := "ElasticSlipDrain.lean" }

def node_moving_speed : NodeMeta :=
  { decl := ``moving_speed, rung := 0, kind := .proven, root := .mathematics,
    title := "Working-strength motion corrects the logarithmic phase-speed identity",
    paper := "ElasticSlipDrain.lean" }

def node_frozen_mean : NodeMeta :=
  { decl := ``frozen_mean, rung := 0, kind := .proven, root := .mathematics,
    title := "The frozen continuous control has zero time-mean alignment and strictly negative mean bulk drift",
    paper := "ElasticSlipDrain.lean" }

def node_adjusted_loss : NodeMeta :=
  { decl := ``adjusted_loss, rung := 0, kind := .proven, root := .mathematics,
    title := "The corrected log strength plus the stored term loses at least one over 6400 per step in the specified region",
    paper := "ElasticSlipDrain.lean" }

def node_drain_bound : NodeMeta :=
  { decl := ``drain_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "Both elastic coordinates have an explicit exponential envelope near a free quarter turn",
    paper := "ElasticSlipDrain.lean" }

def node_eventual_drain : NodeMeta :=
  { decl := ``eventual_drain, rung := 0, kind := .proven, root := .mathematics,
    title := "The moving strengths of the slip witness tend to zero across a band of detunings",
    paper := "ElasticSlipDrain.lean" }

def node_winding : NodeMeta :=
  { decl := ``winding, rung := 0, kind := .proven, root := .mathematics,
    title := "Phase keeps advancing by between one and two radians as both strengths decay",
    paper := "ElasticSlipDrain.lean" }

def node_second_recovery : NodeMeta :=
  { decl := ``second_recovery, rung := 0, kind := .proven, root := .mathematics,
    title := "The second autonomous return still beats the untethered bond at equal phase and working strength",
    paper := "ElasticSlipDrain.lean" }

def node_support_required : NodeMeta :=
  { decl := ``support_required, rung := 0, kind := .proven, root := .mathematics,
    title := "Bounded living strength requires cumulative alignment with a positive linear term",
    paper := "ElasticSlipDrain.lean" }

def node_support_available : NodeMeta :=
  { decl := ``support_available, rung := 0, kind := .proven, root := .mathematics,
    title := "Phase feedback in the slipping band cannot supply the cumulative support required for survival",
    paper := "ElasticSlipDrain.lean" }

def node_fading_advantage : NodeMeta :=
  { decl := ``fading_advantage, rung := 0, kind := .proven, root := .mathematics,
    title := "The absolute one-step advantage over the matched untethered bond tends to zero",
    paper := "ElasticSlipDrain.lean" }

def node_continuous_envelope : NodeMeta :=
  { decl := ``continuous_envelope, rung := 0, kind := .proven, root := .mathematics,
    title := "Continuous fast strength decays under strong detuning conditional on the working-strength bound",
    paper := "ElasticSlipDrain.lean" }

def node_slow_envelope : NodeMeta :=
  { decl := ``slow_envelope, rung := 0, kind := .proven, root := .mathematics,
    title := "Continuous stored strength has a decaying envelope under the same conditional hypotheses",
    paper := "ElasticSlipDrain.lean" }

end Foundation.Rung0.ElasticSlipDrain
