import Foundation.Rung0_Substrate.ElasticCoherenceAscent
import Foundation.Rung0_Substrate.SettledLattice

/-!
# An elastic bond with its own phase clock

Take two unit phases with one reciprocal interaction of energy -F cos θ.
Their difference follows the Adler field with detuning Δ and coupling 2F.
Both bond velocities are exactly those of ElasticCoherenceAscent, driven
by the signed cosine of the current difference. There is no input schedule.

The continuous results concern differentiable solutions. The construction
below is a finite simultaneous Euler orbit. Its sign changes are statements
about samples, with no claim of a periodic orbit or Euler energy ascent.
-/

namespace Foundation.Rung0.AutonomousElasticSlip

open Foundation.Meta Foundation.Bessel JointCoherenceAscent
open ElasticCoherenceAscent PacemakerCycle Real Set

noncomputable section

def phaseRate (Δ θ f : ℝ) : ℝ := adlerField Δ (2*f) θ

/-- Opposite forces on the two sites give the factor two. -/
theorem pair_difference (ω₁ ω₂ θ₁ θ₂ f : ℝ) :
    (ω₁ - f*sin (θ₁-θ₂)) - (ω₂ - f*sin (θ₂-θ₁)) =
      phaseRate (ω₁-ω₂) (θ₁-θ₂) f := by
  rw [show θ₂-θ₁ = -(θ₁-θ₂) by ring, sin_neg, phaseRate, adlerField]
  ring

def pairCapital (p : Rates) (θ f s : ℝ) : ℝ :=
  f*cos θ - clrCost p.r f - p.κ/2*(f-s)^2

def ascent (p : Rates) (θ f s : ℝ) : ℝ :=
  2*(f*sin θ)^2 + gain p (cos θ) f s

/-- Contribution of intrinsic frequency difference to the capital rate. -/
def work (Δ θ f : ℝ) : ℝ := -Δ * (f*sin θ)

variable {p : Rates} {Δ t : ℝ} {θ F S : ℝ → ℝ}

/-- Exact continuous balance. The first term consists entirely of
nonnegative squares. The signed work term can overwhelm it. -/
theorem work_balance (hf : 0 < F t)
    (hθ : HasDerivAt θ (phaseRate Δ (θ t) (F t)) t)
    (hF : HasDerivAt F (fastRate p (cos (θ t)) (F t) (S t)) t)
    (hS : HasDerivAt S (slowRate p (F t) (S t)) t) :
    HasDerivAt (fun u => pairCapital p (θ u) (F u) (S u))
      (ascent p (θ t) (F t) (S t) + work Δ (θ t) (F t)) t ∧
    0 ≤ ascent p (θ t) (F t) (S t) := by
  constructor
  · have d := ((hF.mul hθ.cos).sub ((clrCost_hasDerivAt p.r _ hf).comp t hF)).sub
      (((hF.sub hS).pow 2).const_mul (p.κ/2))
    refine d.congr_deriv ?_
    simp only [Pi.sub_apply, fastRate, structuralDrift_eq_mobility_form _ _ _ _ _ _ hf p.coord.ne',
      slowRate, phaseRate, adlerField, ascent, work, gain]
    ring
  exact add_nonneg (by positivity) (add_nonneg
    (mul_nonneg (clrMobility_nonneg _ _ p.drive.le hf) (sq_nonneg _))
    (div_nonneg (sq_nonneg _) p.time.le))

private lemma alignment_rate (h : HasDerivAt θ (phaseRate 0 (θ t) (F t)) t) :
    HasDerivAt (fun u => cos (θ u)) (2*F t * sin (θ t)^2) t := by
  refine h.cos.congr_deriv ?_
  unfold phaseRate adlerField
  ring

/-- In an isolated undetuned pair even a varying nonnegative coupling
cannot turn alignment into opposition. This uses the pair equation,
not just monotonicity of total capital on a general graph. -/
theorem undriven_alignment {T : ℝ} (hf : ∀ u ∈ Icc 0 T, 0 ≤ F u)
    (h : ∀ u ∈ Icc 0 T, HasDerivAt θ (phaseRate 0 (θ u) (F u)) u) :
    MonotoneOn (fun u => cos (θ u)) (Icc 0 T) := by
  apply monotoneOn_of_deriv_nonneg (convex_Icc 0 T) (fun u hu =>
    (alignment_rate (h u hu)).continuousAt.continuousWithinAt)
  · rw [interior_Icc]
    exact fun u hu => (alignment_rate (h u (Ioo_subset_Icc_self hu))).differentiableAt.differentiableWithinAt
  rw [interior_Icc]
  intro u hu
  rw [(alignment_rate (h u (Ioo_subset_Icc_self hu))).deriv]
  exact mul_nonneg (mul_nonneg (by norm_num) (hf u (Ioo_subset_Icc_self hu))) (sq_nonneg _)

/-- Instantaneous absence of a phase rest point at a given strength.
A phase rest point alone need not be an equilibrium of the moving bond. -/
theorem phase_nullcline {f : ℝ} (hf : 0 < f) (Δ : ℝ) :
    (∃ z, phaseRate Δ z f = 0) ↔ |Δ| ≤ 2*f :=
  adler_locks_iff (by positivity)

/-- Exact joint rest condition at positive working strength. The slow
coordinate must match, and the sine and cosine demanded by the two
remaining equations must be coordinates of the same point on the circle. -/
theorem joint_rest (p : Rates) (Δ f s : ℝ) (hf : 0 < f) :
    (∃ z, phaseRate Δ z f = 0 ∧ fastRate p (cos z) f s = 0 ∧ slowRate p f s = 0) ↔
      s = f ∧ (Δ/(2*f))^2 + (clrCostSlope p.r f)^2 = 1 := by
  have hm : 0 < clrMobility p.η f := mul_pos p.drive (R0_pos_lt_self _ hf).1
  have fast (z : ℝ) : fastRate p (cos z) f f = 0 ↔ clrCostSlope p.r f = cos z := by
    rw [fastRate, structuralDrift_eq_mobility_form _ _ _ _ _ _ hf p.coord.ne']
    simp [hm.ne', sub_eq_zero]
  have phase (z : ℝ) : phaseRate Δ z f = 0 ↔ Δ/(2*f) = sin z := by
    rw [phaseRate, adlerField, sub_eq_zero, div_eq_iff (by positivity), mul_comm (sin z)]
  constructor
  · rintro ⟨z,hz,hF,hS⟩
    have eq := sub_eq_zero.mp ((mul_eq_zero.mp hS).resolve_left (div_pos p.spring p.time).ne')
    subst s
    exact ⟨rfl, by rw [(phase z).mp hz, (fast z).mp hF, sin_sq_add_cos_sq]⟩
  rintro ⟨rfl,eq⟩
  have slope : 0 < clrCostSlope p.r s :=
    div_pos (by positivity) (mul_pos p.coord (R0_pos_lt_self _ hf).1)
  have hb : (Δ/(2*s))^2 ≤ 1 := by linarith [sq_nonneg (clrCostSlope p.r s)]
  refine ⟨arcsin (Δ/(2*s)), (phase _).mpr (sin_arcsin (by nlinarith) (by nlinarith)).symm,
    (fast _).mpr ?_, by simp [slowRate]⟩
  rw [cos_arcsin, show 1-(Δ/(2*s))^2 = (clrCostSlope p.r s)^2 by linarith,
    Real.sqrt_sq slope.le]

/-- With moving feedback bounded by B, sufficiently strong detuning
forces a continuous passage through exact opposition and full return.
The bound on F and existence of the solution on the interval are premises. -/
theorem continuous_passage {T B : ℝ} (ht : 0 ≤ T) (hz : θ 0 = 0)
    (hb : ∀ u ∈ Icc 0 T, F u ∈ Icc 0 B) (hd : 2*B < Δ)
    (duration : 2*π ≤ (Δ-2*B)*T)
    (h : ∀ u ∈ Icc 0 T, HasDerivAt θ (phaseRate Δ (θ u) (F u)) u) :
    StrictMonoOn θ (Icc 0 T) ∧
    ∃ a b, 0 < a ∧ a < b ∧ b ≤ T ∧ θ a = π ∧ θ b = 2*π := by
  have cont : ContinuousOn θ (Icc 0 T) := fun u hu => (h u hu).continuousAt.continuousWithinAt
  have lower (u) (hu : u ∈ interior (Icc 0 T)) : Δ-2*B ≤ deriv θ u := by
    have mem := interior_subset hu
    rw [(h u mem).deriv]
    exact le_trans (by linarith [(hb u mem).2]) (adlerField_bounds Δ (2*F u) _
      (by linarith [(hb u mem).1])).1
  have mono := strictMonoOn_of_deriv_pos (convex_Icc 0 T) cont
    (fun u hu => (sub_pos.mpr hd).trans_le (lower u hu))
  have endpt := (convex_Icc 0 T).mul_sub_le_image_sub_of_le_deriv cont
    (fun u hu => (h u (interior_subset hu)).differentiableAt.differentiableWithinAt)
    lower 0 (left_mem_Icc.mpr ht) T (right_mem_Icc.mpr ht) ht
  obtain ⟨a,ha,ea⟩ := intermediate_value_Icc ht cont
    (show π ∈ Icc (θ 0) (θ T) by constructor <;> linarith [pi_pos])
  obtain ⟨b,hb',eb⟩ := intermediate_value_Icc ht cont
    (show 2*π ∈ Icc (θ 0) (θ T) by constructor <;> linarith [pi_pos])
  exact ⟨mono,a,b,(mono.lt_iff_lt (left_mem_Icc.mpr ht) ha).mp (by linarith [pi_pos]),
    (mono.lt_iff_lt ha hb').mp (by linarith [pi_pos]),hb'.2,ea,eb⟩

/-! ## Autonomous Euler orbit -/

structure Pair where
  angle : ℝ
  bond : Bond

def advance (p : Rates) (h Δ : ℝ) (x : Pair) : Pair :=
  ⟨x.angle + h * phaseRate Δ x.angle x.bond.fast, step p h (cos x.angle) x.bond⟩

def orbit (p : Rates) (h Δ : ℝ) (x : Pair) : ℕ → Pair
  | 0 => x
  | i+1 => advance p h Δ (orbit p h Δ x i)

/-- The phase update coincides with the earlier autonomous signed pair
after scaling detuning and feedback by the step size. Only the phase
channel is identified. The bond here uses the exact circle response. -/
theorem phase_bridge (p : Rates) (h Δ : ℝ) (x : Pair) :
    (advance p h Δ x).angle =
      (AutonomousReinforcement.update cos ⟨h*Δ,2*h,p.r⟩ ⟨x.angle,x.bond.fast⟩).phase := by
  simp only [advance, phaseRate, AutonomousReinforcement.update, adlerField]
  ring

/-- The input seen by the bond is produced by the same joint orbit. -/
theorem generated_input (p : Rates) (h Δ : ℝ) (x : Pair) (i : ℕ) :
    (orbit p h Δ x i).bond =
      run p h (fun n => cos (orbit p h Δ x n).angle) x.bond i := by
  induction i with
  | zero => rfl
  | succ i ih => simp only [orbit, advance, run, ih]

/-- Untethered signed CLR control at exactly the observed phase and F.
This shares the response, leakage, step and current phase dynamics. -/
def plain (p : Rates) (h : ℝ) (x : Pair) : ℝ :=
  x.bond.fast + h * clrDrift p.η p.r (cos x.angle) x.bond.fast

theorem return_advantage (p : Rates) {h : ℝ} (hh : 0 < h) (Δ : ℝ) (x : Pair)
    (hf : 0 < x.bond.fast) (gap : x.bond.fast < x.bond.slow) :
    (advance p h Δ x).bond.fast - plain p h x =
      pull p h x.bond.fast * (x.bond.slow-x.bond.fast) ∧
    plain p h x < (advance p h Δ x).bond.fast := by
  have eq : (step p h (cos x.angle) ⟨x.bond.fast,x.bond.fast⟩).fast = plain p h x := by
    simp [step, fastRate, structuralDrift, plain]
  rw [← eq]
  exact matched_return p hh _ hf rfl gap

/-! ## A finite slip starting with equal strengths -/

/-- A simultaneous step of size 1/32. The initial phase is inside the
aligned sector. No initial excess is stored. -/
def rates : Rates := ⟨1,8,1/2,10,by norm_num,by norm_num,by norm_num,by norm_num⟩
def dt : ℝ := 1/32
def start : Pair := ⟨π/3,⟨1,1⟩⟩

private lemma stable : Stable rates dt := by
  constructor <;> norm_num [leak,mix,dt,rates]

private lemma response {f : ℝ} (hf : 0 < f) (hu : f ≤ 1) :
    3/8*f < R0 f ∧ R0 f < f/2 := by
  have hr := SettledLattice.R0_lt_half hf
  have hs : (R0 f)^2 ≤ 1/4 := by
    nlinarith [(R0_pos_lt_self _ hf).1]
  exact ⟨by linarith only [scha_sharp f hf, mul_le_mul_of_nonneg_left hs hf.le], hr⟩

private def Buffer (x : Pair) : Prop :=
  0 < x.bond.fast ∧ x.bond.fast < x.bond.slow ∧ x.bond.slow ≤ 1

private lemma first_gap (Δ : ℝ) : Buffer (advance rates dt Δ start) := by
  obtain ⟨l,u⟩ := response zero_lt_one le_rfl
  simp only [Buffer, advance, step, start, fastRate, slowRate, structuralDrift,
    clrDrift, clrMobility, rates, dt, cos_pi_div_three]
  constructor
  · linarith
  constructor <;> linarith

private lemma deepen {x : Pair} (b : Buffer x) (hc : cos x.angle < 0) (Δ : ℝ) :
    Buffer (advance rates dt Δ x) ∧ (advance rates dt Δ x).bond.fast < x.bond.fast := by
  obtain ⟨hf,gap,cap⟩ := b
  obtain ⟨st,_,le,lo⟩ := opposed_step stable (x := x.bond) ⟨hf,gap.le⟩
    (show cos x.angle ∈ Icc (-1:ℝ) 0 from ⟨neg_one_le_cos _,hc.le⟩)
  have hl : 0 < leak rates dt := by norm_num [leak, rates, dt]
  refine ⟨⟨st.seed, sub_pos.mp ((mul_pos hl (hf.trans gap)).trans_le lo), le.trans cap⟩, ?_⟩
  have hr := (R0_pos_lt_self _ hf).1
  have half := SettledLattice.R0_lt_half hf
  simp only [advance, step, fastRate, structuralDrift, clrDrift, clrMobility, rates, dt]
  linarith only [mul_neg_of_neg_of_pos hc hr, half, mul_le_mul_of_nonneg_left cap hr.le,
    mul_pos hr hf]

private lemma progress {x : Pair} (hf : x.bond.fast ∈ Icc (0:ℝ) 1)
    (hd : dt * Δ ∈ Icc (π/2) (5*π/9)) :
    x.angle + π/2 - 1/16 ≤ (advance rates dt Δ x).angle ∧
    (advance rates dt Δ x).angle ≤ x.angle + 5*π/9 + 1/16 := by
  obtain ⟨l,u⟩ := adlerField_bounds Δ (2*x.bond.fast) x.angle (by linarith [hf.1])
  change x.angle + π/2 - 1/16 ≤ x.angle + dt * adlerField Δ (2*x.bond.fast) x.angle ∧
    x.angle + dt * adlerField Δ (2*x.bond.fast) x.angle ≤ _
  unfold dt at *
  constructor <;> linarith [hd.1,hd.2,hf.2]

private lemma strong_return {z : ℝ} (hl : 2*π-π/4 ≤ z) (hu : z ≤ 2*π+π/4) :
    2/3 < cos z := by
  have d : |z - 2*π| ≤ π/4 := abs_le.mpr ⟨by linarith,by linarith⟩
  have h := cos_le_cos_of_nonneg_of_le_pi (abs_nonneg _) (by linarith [pi_pos]) d
  rw [cos_abs, cos_sub_two_pi, cos_pi_div_four] at h
  nlinarith [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2), Real.sqrt_nonneg 2]

private lemma rising {x : Pair} (b : Buffer x) (hc : 2/3 < cos x.angle) :
    x.bond.fast < plain rates dt x := by
  obtain ⟨hf,gap,cap⟩ := b
  have hr := (R0_pos_lt_self _ hf).1
  have lower := (response hf (gap.le.trans cap)).1
  simp only [plain, clrDrift, dt, rates]
  linarith only [lower, mul_lt_mul_of_pos_right hc hr]

/-- All observations concern one autonomous orbit. The comparison is made
at the same instantaneous angle and fast strength on return. -/
def Slip (Δ : ℝ) : Prop :=
  let X := orbit rates dt Δ start
  0 < cos (X 0).angle ∧ (X 0).bond.fast = (X 0).bond.slow ∧
  (X 1).angle < (X 0).angle + dt*Δ ∧
  cos (X 1).angle < 0 ∧ cos (X 2).angle < 0 ∧ 2/3 < cos (X 3).angle ∧
  (∀ i ∈ Icc (1:ℕ) 3, 0 < (X i).bond.fast ∧ (X i).bond.fast < (X i).bond.slow) ∧
  (X 2).bond.fast < (X 1).bond.fast ∧ (X 3).bond.fast < (X 2).bond.fast ∧
  (X 3).bond.fast < plain rates dt (X 3) ∧ plain rates dt (X 3) < (X 4).bond.fast

/-- A band of constant detunings produces the slip. The first advance
is strictly slower than free rotation, certifying active feedback. -/
theorem slip_band (hd : dt * Δ ∈ Icc (π/2) (5*π/9)) : Slip Δ := by
  let X := orbit rates dt Δ start
  have moves (i : ℕ) (hi : (X i).bond.fast ∈ Icc (0:ℝ) 1) :
      (X i).angle + π/2 - 1/16 ≤ (X (i+1)).angle ∧
      (X (i+1)).angle ≤ (X i).angle + 5*π/9 + 1/16 := progress hi hd
  have init : (X 0).angle = π/3 := rfl
  obtain ⟨l₁,u₁⟩ := moves 0 ⟨zero_le_one,le_rfl⟩
  have b₁ : Buffer (X 1) := first_gap Δ
  have neg₁ : cos (X 1).angle < 0 := by
    apply cos_neg_of_pi_div_two_lt_of_lt <;> linarith only [l₁,u₁,init,pi_gt_three]
  obtain ⟨l₂,u₂⟩ := moves 1 ⟨b₁.1.le,b₁.2.1.le.trans b₁.2.2⟩
  have neg₂ : cos (X 2).angle < 0 := by
    apply cos_neg_of_pi_div_two_lt_of_lt <;> linarith only [l₁,u₁,l₂,u₂,init,pi_gt_three]
  have b₂ : Buffer (X 2) := (deepen b₁ neg₁ Δ).1
  have b₃ : Buffer (X 3) := (deepen b₂ neg₂ Δ).1
  obtain ⟨l₃,u₃⟩ := moves 2 ⟨b₂.1.le,b₂.2.1.le.trans b₂.2.2⟩
  have pos : 2/3 < cos (X 3).angle := by
    apply strong_return <;> linarith only [l₁,u₁,l₂,u₂,l₃,u₃,init,pi_gt_three]
  have drag : (X 1).angle < (X 0).angle + dt*Δ := by
    change π/3 + dt * phaseRate Δ (π/3) 1 < π/3 + dt*Δ
    have hs := sin_pos_of_pos_of_lt_pi (show 0 < π/3 by positivity) (by linarith [pi_pos])
    unfold phaseRate adlerField dt
    linarith
  refine ⟨by change 0 < cos (π/3); rw [cos_pi_div_three]; norm_num, rfl, drag, neg₁, neg₂, pos,
    ?_, (deepen b₁ neg₁ Δ).2, (deepen b₂ neg₂ Δ).2, rising b₃ pos,
    (return_advantage rates stable.dt Δ (X 3) b₃.1 b₃.2.1).2⟩
  rintro i ⟨lo,hi⟩
  interval_cases i
  · exact ⟨b₁.1,b₁.2.1⟩
  · exact ⟨b₂.1,b₂.2.1⟩
  · exact ⟨b₃.1,b₃.2.1⟩

/-- Concrete witness with fixed detuning and no externally timed events. -/
theorem slip_example : Slip (16*π) := by
  apply slip_band
  unfold dt
  constructor <;> linarith [pi_pos]

/-- Even at the start of the witness the continuous vector field can
lower capital. The drive is indispensable in the rate accounting. -/
theorem initial_work_loss :
    ascent rates start.angle start.bond.fast start.bond.slow +
      work (16*π) start.angle start.bond.fast < 0 := by
  have hs : 1/2 < sin (π/3) := by
    nlinarith [sq_sin_pi_div_three,
      sin_pos_of_pos_of_lt_pi (show 0 < π/3 by positivity) (by linarith [pi_pos])]
  have hR := (R0_pos_lt_self 1 zero_lt_one).1
  have hL : 0 < clrCostSlope rates.r 1 := by
    unfold clrCostSlope
    exact div_pos (by norm_num) (mul_pos rates.coord hR)
  have hU : clrCostSlope rates.r 1 < 1 := by
    rw [clrCostSlope, div_lt_one (mul_pos rates.coord hR)]
    change 2*1 < 8 * R0 1
    linarith [(response zero_lt_one le_rfl).1]
  have bound : (clrCostSlope rates.r 1 - 1/2)^2 ≤ 1/4 := by nlinarith
  have gainBound : gain rates (cos start.angle) 1 1 ≤ 1/4 := by
    simp only [gain, start, cos_pi_div_three, sub_self, mul_zero, add_zero,
      show (0:ℝ)^2 = 0 by norm_num, zero_div, clrMobility]
    change 1 * R0 1 * (clrCostSlope rates.r 1 - 1/2)^2 ≤ 1/4
    rw [one_mul]
    exact (mul_le_of_le_one_left (sq_nonneg _) (R0_lt_one _).le).trans bound
  change 2*(1*sin (π/3))^2 + gain rates (cos start.angle) 1 1 +
    -(16*π)*(1*sin (π/3)) < 0
  rw [one_mul, sq_sin_pi_div_three]
  linarith only [gainBound, mul_lt_mul_of_pos_left hs pi_pos, pi_gt_three]

end

def node_pair_difference : NodeMeta :=
  { decl := ``pair_difference, rung := 0, kind := .proven, root := .mathematics,
    title := "The difference of two reciprocal unit phase velocities follows the Adler field with feedback twice the working strength",
    paper := "AutonomousElasticSlip.lean" }

def node_work_balance : NodeMeta :=
  { decl := ``work_balance, rung := 0, kind := .proven, root := .mathematics,
    title := "The detuned elastic pair separates nonnegative internal ascent from signed frequency work exactly",
    paper := "AutonomousElasticSlip.lean" }

def node_undriven_alignment : NodeMeta :=
  { decl := ``undriven_alignment, rung := 0, kind := .proven, root := .mathematics,
    title := "Alignment of an undetuned isolated pair is monotone for every nonnegative evolving coupling",
    paper := "AutonomousElasticSlip.lean" }

def node_phase_nullcline : NodeMeta :=
  { decl := ``phase_nullcline, rung := 0, kind := .proven, root := .mathematics,
    title := "The instantaneous phase rest condition is absolute detuning at most twice the working strength",
    paper := "AutonomousElasticSlip.lean" }

def node_joint_rest : NodeMeta :=
  { decl := ``joint_rest, rung := 0, kind := .proven, root := .mathematics,
    title := "Joint elastic rest requires equal strengths and exactly compatible phase and bond forces",
    paper := "AutonomousElasticSlip.lean" }

def node_continuous_passage : NodeMeta :=
  { decl := ``continuous_passage, rung := 0, kind := .proven, root := .mathematics,
    title := "Detuning above a moving coupling bound forces continuous passage through opposition and full return",
    paper := "AutonomousElasticSlip.lean" }

def node_phase_bridge : NodeMeta :=
  { decl := ``phase_bridge, rung := 0, kind := .proven, root := .mathematics,
    title := "The elastic phase step agrees with the existing autonomous phase law at scaled rates",
    paper := "AutonomousElasticSlip.lean" }

def node_generated_input : NodeMeta :=
  { decl := ``generated_input, rung := 0, kind := .proven, root := .mathematics,
    title := "The simultaneous elastic orbit generates its own entire signed alignment sequence",
    paper := "AutonomousElasticSlip.lean" }

def node_return_advantage : NodeMeta :=
  { decl := ``return_advantage, rung := 0, kind := .proven, root := .mathematics,
    title := "The post-slip gain over untethered signed CLR equals the elastic pull times the stored surplus",
    paper := "AutonomousElasticSlip.lean" }

def node_slip_band : NodeMeta :=
  { decl := ``slip_band, rung := 0, kind := .proven, root := .mathematics,
    title := "A band of constant detunings yields autonomous opposition and stronger first recovery from equal strengths",
    paper := "AutonomousElasticSlip.lean" }

def node_slip_example : NodeMeta :=
  { decl := ``slip_example, rung := 0, kind := .proven, root := .mathematics,
    title := "A concrete detuned Euler orbit exhibits an elastic slip and return without scheduled input",
    paper := "AutonomousElasticSlip.lean" }

def node_initial_work_loss : NodeMeta :=
  { decl := ``initial_work_loss, rung := 0, kind := .proven, root := .mathematics,
    title := "At the witness initial state the continuous signed work defeats internal ascent",
    paper := "AutonomousElasticSlip.lean" }

end Foundation.Rung0.AutonomousElasticSlip
