import Foundation.Rung0_Substrate.ContextReversal
import Foundation.Rung0_Substrate.NonreciprocalFlow
import Foundation.Rung0_Substrate.SpineCoherenceAscent
import Foundation.Rung0_Substrate.CliffordMotherPrimitive
import Foundation.Rung0_Substrate.AnalyticalBasinMLPAndTriadEP

/-!
# Learning while a directed pair keeps turning

In the population model a context is supplied by the sign of a triad. Each context has a distinct local state.
One visit supplies the **population** contrast t = P(forward) - P(backward), |t| ≤ 1/4.
The Observation namespace below derives forecasts from individual outcomes.
The two choices can be the two outgoing edges at a site of an oriented triangle.

The working contrast x and a lag coordinate y follow a simultaneous Euler step on
(x-t,y). The symmetric part is negative radial feedback. The antisymmetric part
rotates this error at the current live bond rate w. The same w is the drift of two
detuned phase oscillators in quadrature. Their common phase advances even at
zero error. The reciprocal component is one, and the two explicit frequency
offsets pay for the quadrature lock. The signed component is updated by a
ChiralStep with supplied innovations. This is a constructed plastic law, with
no assertion that a generic alignment-only CLR derives those innovations.

We prove attraction in the local error coordinates, modulo common phase, with
a separate clock for each context. We do not infer a smooth potential for the
directed system, equilibrium propagation across basin changes, attractor discovery,
unforced locking from arbitrary phases, Gibbs mixing or a global energy law.

In the observation model the learner sees finite cue identities and individual
signed outcomes. It estimates the contrast, then groups cues with equal predictions
by a triad about the learned midrange. It requires two distinct population levels,
recurrence and consistent sample means. No class labels or gap are supplied.
The probability theorem uses pairwise independence and identical distributions
within each cue. The readout has an exact Clifford Mother energy representation
with quadratic maintenance. The signed observation work and difference from
the bulk CLR cost are retained explicitly. This is conditional driven learning.

Formation removes the cue list in a different model. It recovers histories
from a raw binary stream under exact deterministic consistency, proves a
sharp distinction between the next answer and the whole future, and feeds
completed matches into the same living learner. It does not infer a finite
order from noise, or derive the history search itself from oscillator flow.
-/
namespace Foundation.Rung0.DirectedMultiAttractorLearning
open Filter Topology ContextReversal ChiralSurvival
noncomputable section

structure State where
  x : ℝ
  y : ℝ
  angle : ℝ

def prob (x : ℝ) (forward : Bool) := if forward then (1+x)/2 else (1-x)/2

def risk (t : ℝ) (s : State) := (s.x-t)^2 + s.y^2

def basin (t : ℝ) (s : State) := |t| ≤ 1/4 ∧ risk t s ≤ 9/16

def rate (s : State) := (2+s.x)/16

/-- A familiarity weight of three quarters is attenuated by the squared opposition. -/
def gain (t : ℝ) (s : State) := 1 - 3/4 * (1 - conflict (1/64) t s.x ^ 2)

def update (t g w : ℝ) (s : State) : State :=
  ⟨s.x - g*(s.x-t) - w*s.y, s.y - g*s.y + w*(s.x-t), s.angle+w⟩

def step (t : ℝ) (s : State) := update t (gain t s) (rate s) s

theorem gain_bounds (t : ℝ) (s : State) :
    1/4 ≤ gain t s ∧ gain t s < 1 := by
  obtain ⟨lo,hi⟩ := conflict_bounds (1/64) (by norm_num) t s.x
  unfold gain
  constructor <;> nlinarith [sq_nonneg (conflict (1/64) t s.x)]

theorem live_bounds {t : ℝ} {s : State} (h : basin t s) :
    |s.x| ≤ 1 ∧ 1/16 ≤ rate s ∧ rate s ≤ 3/16 := by
  obtain ⟨ht,hr⟩ := h
  rw [abs_le] at ht
  unfold risk at hr
  have b : |s.x-t| ≤ 3/4 := by
    apply le_of_sq_le_sq _ (by norm_num)
    rw [sq_abs]; nlinarith [sq_nonneg s.y]
  rw [abs_le] at b
  rw [abs_le, rate]
  constructor <;> constructor <;> linarith

theorem stochastic {t : ℝ} {s : State} (h : basin t s) :
    (∀ b, 0 ≤ prob s.x b) ∧ prob s.x true + prob s.x false = 1 ∧
    (∀ b, 4 * (prob s.x b - prob t b)^2 + s.y^2 = risk t s) := by
  have hx := abs_le.mp (live_bounds h).1
  refine ⟨fun b => ?_, ?_, fun b => ?_⟩
  · cases b <;> simp only [prob, Bool.false_eq_true, ↓reduceIte] <;> linarith
  · simp [prob]; ring
  · cases b <;> simp [prob,risk] <;> ring

/-- Exact discrete stability boundary. A skew Euler term costs w². -/
theorem risk_balance (t g w : ℝ) (s : State) :
    risk t (update t g w s) = ((1-g)^2+w^2)*risk t s := by
  simp only [risk, update]
  ring

theorem sharp_boundary {t : ℝ} {s : State} (h : 0 < risk t s) (g w : ℝ) :
    risk t (update t g w s) < risk t s ↔ w^2 < g*(2-g) := by
  rw [risk_balance, mul_lt_iff_lt_one_left h]
  constructor <;> intro e <;> linarith

theorem contraction {t : ℝ} {s : State} (h : basin t s) :
    basin t (step t s) ∧ risk t (step t s) ≤ 5/8 * risk t s := by
  obtain ⟨_,a,b⟩ := live_bounds h
  obtain ⟨c,d⟩ := gain_bounds t s
  have factor : (1-gain t s)^2 + rate s^2 ≤ 5/8 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr c) (sub_nonneg.mpr d.le),
      mul_nonneg (sub_nonneg.mpr b) (show 0 ≤ rate s by linarith)]
  have drop : risk t (step t s) ≤ 5/8 * risk t s := by
    rw [step,risk_balance]
    exact mul_le_mul_of_nonneg_right factor (by unfold risk; positivity)
  exact ⟨⟨h.1,by linarith [h.2]⟩,drop⟩

def pair (s : State) : Fin 2 → Fin 2 → ℝ :=
  ![![0,1+rate s],![1-rate s,0]]

def pose (θ : ℝ) : EuclideanSpace ℝ (Fin 2) :=
  WithLp.toLp 2 ![θ,θ+Real.pi/2]

/-- The lift advances by the antisymmetric speed. The offsets -1,+1 cancel
the reciprocal torques, whose difference would otherwise change the phase gap. -/
theorem simultaneous_flow (s : State) (t : ℝ) :
    pose (step t s).angle 0 = pose s.angle 0 - 1 +
      directPhaseComponent (pair s) 0 (pose s.angle) ∧
    pose (step t s).angle 1 = pose s.angle 1 + 1 +
      directPhaseComponent (pair s) 1 (pose s.angle) := by
  have e : s.angle - (s.angle + Real.pi/2) = -(Real.pi/2) := by ring
  constructor
  all_goals simp [directPhaseComponent,Fin.sum_univ_two,pose,pair,step,update,e]
  all_goals ring

/-- The same live skew coefficient has the decayed-area representation.
Its sign is carried by the innovation, with nonnegative gain and unit readiness. -/
def sample (t : ℝ) (s : State) : ChiralStep 2 where
  rate := -Real.log (1-gain t s)
  gain := 1
  u := ![1,0]
  v := ![0,(gain t s * (2+t) - rate s * s.y)/16]
  r := fun _ => 1

def skew (s : State) : ChiralBonds 2 := ![![0,rate s],![-rate s,0]]

theorem plastic_transport (s : State) (t : ℝ) :
    chiralStep (skew s) (sample t s) = skew (step t s) := by
  have p := sub_pos.mpr (gain_bounds t s).2
  funext i j
  fin_cases i <;> fin_cases j <;>
    simp [chiralStep,skew,sample,ChiralStep.drive,Real.exp_log p,step,update] <;>
    unfold rate <;> ring

/-- Each instantaneous coupling matrix rules out a global smooth potential
for its phase field. The mixed-partial obstruction is at equal phases,
whereas the driven orbit has a quadrature gap. -/
theorem no_potential {s : State} {t : ℝ} (h : basin t s) :
    ¬ ∃ (Φ : EuclideanSpace ℝ (Fin 2) → ℝ)
        (D : EuclideanSpace ℝ (Fin 2) → EuclideanSpace ℝ (Fin 2) →L[ℝ] ℝ)
        (DD : EuclideanSpace ℝ (Fin 2) →L[ℝ] EuclideanSpace ℝ (Fin 2) →L[ℝ] ℝ),
      (∀ φ, HasFDerivAt Φ (D φ) φ) ∧ HasFDerivAt D DD 0 ∧
      (∀ φ k, D φ (EuclideanSpace.single k (1 : ℝ)) = -directPhaseComponent (pair s) k φ) := by
  apply directNonreciprocalFlow_no_scalarPotential (pair s) 0 1 (by decide)
  change 1 + rate s ≠ 1 - rate s
  linarith [(live_bounds h).2.1]

/-- Product of the two incident coordinates at a unit reference. Zero is
assigned to the negative cell by convention. The witnesses avoid this tie. -/
def select (p : ℝ × ℝ) : Bool :=
  decide (SpineTriad.triEnergy (fun _ : Unit => (1 : ℂ))
    (fun _ => ((0 : Fin 3),1,2)) ![1,(p.1 : ℂ),(p.2 : ℂ)] < 0)

theorem partition (a b : ℝ) : select (a,b) = true ↔ 0 < a*b := by
  simp [select,SpineTriad.triEnergy,SpineTriad.triTerm]

open AnalyticalBasinMLP in
theorem obstructions {s : State} {t : ℝ} (h : basin t s) :
    (pair s 0 1 ≠ pair s 1 0) ∧
    (¬ ∃ (A : E3 →ₗ[ℝ] E3) (b : E3),
      A (xorCornersUnit 0) + b = e3 2 ∧ A (xorCornersUnit 1) + b = e3 2 ∧
      A (xorCornersUnit 2) + b = -(e3 2) ∧ A (xorCornersUnit 3) + b = -(e3 2)) ∧
    0 < blend 1 1 (3/4) := by
  refine ⟨?_,affine_xor_impossibility_and_triadic_basin_exact.1,reversal_witness.1⟩
  change 1 + rate s ≠ 1 - rate s
  linarith [(live_bounds h).2.1]

abbrev Cues := ℕ → ℝ × ℝ
abbrev Bank := Bool → State
abbrev Law := Bool → ℝ

/-- Unselected cells skip innovation but their oscillators keep turning. -/
def tick (active : Bool) (t : ℝ) (s : State) :=
  if active then step t s else {s with angle := s.angle + rate s}

def run (q : Cues) (t : Law) (initial : Bank) : ℕ → Bank
  | 0 => initial
  | n+1 => fun i => tick (select (q n) == i) (t i) (run q t initial n i)

def visits (q : Cues) (i : Bool) : ℕ → ℕ
  | 0 => 0
  | n+1 => if select (q n) = i then visits q i n + 1 else visits q i n

/-- Every tick realizes the physical pair drift even when this cell receives no cue. -/
theorem tick_flow (active : Bool) (t : ℝ) (s : State) :
    pose (tick active t s).angle 0 = pose s.angle 0 - 1 +
      directPhaseComponent (pair s) 0 (pose s.angle) ∧
    pose (tick active t s).angle 1 = pose s.angle 1 + 1 +
      directPhaseComponent (pair s) 1 (pose s.angle) := by
  cases active <;> exact simultaneous_flow s t

/-- The local attractor is a rotating family. Errors off that family
strictly decrease, while the directed pair always advances. -/
theorem rotating_attractor (t θ : ℝ) :
    step t ⟨t,0,θ⟩ = ⟨t,0,θ+(2+t)/16⟩ ∧
    ∀ s, basin t s → 0 < risk t s → risk t (step t s) < risk t s := by
  constructor
  · simp [step,update,rate]
  · intro s h e
    linarith [(contraction h).2]

theorem clock_bound (q : Cues) (t : Law) (s : Bank) (i : Bool)
    (init : basin (t i) (s i)) (n : ℕ) :
    basin (t i) (run q t s n i) ∧
    risk (t i) (run q t s n i) ≤ (5/8 : ℝ)^(visits q i n) * risk (t i) (s i) ∧
    (s i).angle + n/16 ≤ (run q t s n i).angle := by
  induction n with
  | zero => simp [run,visits,init]
  | succ n ih =>
    obtain ⟨b,e,a⟩ := ih
    have wh := (live_bounds b).2.1
    rw [run,visits]
    by_cases hit : select (q n) = i
    · simp only [tick,beq_iff_eq,hit,↓reduceIte,pow_succ]
      obtain ⟨ok,drop⟩ := contraction b
      refine ⟨ok,drop.trans ?_,?_⟩
      · rw [mul_comm _ (5/8 : ℝ),mul_assoc]
        exact mul_le_mul_of_nonneg_left e (by norm_num)
      · simp only [step,update,Nat.cast_succ]; linarith
    · simp only [tick,beq_iff_eq,hit,↓reduceIte,Nat.cast_succ]
      exact ⟨b,e,by linarith⟩

/-- Both rows converge in their own visit clocks. Only recurrence is
needed, with no lower bound on the asymptotic fraction of visits. -/
theorem directed_convergence (q : Cues) (t : Law) (s : Bank)
    (init : ∀ i, basin (t i) (s i))
    (fair : ∀ i, Tendsto (visits q i) atTop atTop) (i : Bool) :
    Tendsto (fun n => risk (t i) (run q t s n i)) atTop (𝓝 0) ∧
    (∀ b, Tendsto (fun n => prob (run q t s n i).x b) atTop (𝓝 (prob (t i) b))) ∧
    (∀ n, (run q t s n i).angle + 1/16 ≤ (run q t s (n+1) i).angle) := by
  have hb := clock_bound q t s i (init i)
  have lim : Tendsto (fun n => risk (t i) (run q t s n i)) atTop (𝓝 0) := by
    have decay := (tendsto_pow_atTop_nhds_zero_of_lt_one
      (show (0:ℝ) ≤ 5/8 by norm_num) (by norm_num)).comp (fair i)
    refine squeeze_zero (fun n => by unfold risk; positivity) (fun n => (hb n).2.1) ?_
    simpa only [Function.comp_def,zero_mul] using decay.mul_const (risk (t i) (s i))
  refine ⟨lim,fun b => ?_,fun n => ?_⟩
  · apply tendsto_iff_dist_tendsto_zero.mpr
    refine squeeze_zero (g := fun n => Real.sqrt (risk (t i) (run q t s n i))) (fun n => dist_nonneg) (fun n => ?_) ?_
    · rw [Real.dist_eq]
      apply Real.le_sqrt_of_sq_le
      rw [sq_abs]
      have law := (stochastic (hb n).1).2.2 b
      nlinarith [sq_nonneg ((run q t s n i).y)]
    · simpa using lim.sqrt
  · have lower := (live_bounds (hb n).1).2.1
    rw [run]
    simp only [tick]
    split <;> exact add_le_add_right lower _

/-- If old risk is at most 1/16, then switching to any other allowed
population row keeps the current state inside the new invariant disk. -/
theorem switch_basin {old new : ℝ} {s : State} (ho : |old| ≤ 1/4)
    (hn : |new| ≤ 1/4) (near : risk old s ≤ 1/16) : basin new s := by
  refine ⟨hn,?_⟩
  unfold risk at *
  have e : |s.x-old| ≤ 1/4 := by
    apply le_of_sq_le_sq _ (by norm_num)
    rw [sq_abs]; nlinarith [sq_nonneg s.y]
  have d : |old-new| ≤ 1/2 := by
    rw [abs_le] at *
    constructor <;> linarith
  have p := mul_le_mul e d (abs_nonneg _) (by norm_num)
  rw [← abs_mul] at p
  have z := abs_le.mp p
  have w := pow_le_pow_left₀ (abs_nonneg _) d 2
  rw [sq_abs] at w
  nlinarith

/-- A cold start meets the switch condition at every prefix. The second
stream may differ completely, and inherits the full state without a reset. -/
theorem relearn (before after : Cues) (old new : Law) (s : Bank)
    (ho : ∀ i, |old i| ≤ 1/4) (hn : ∀ i, |new i| ≤ 1/4)
    (near : ∀ i, risk (old i) (s i) ≤ 1/16)
    (fair : ∀ i, Tendsto (visits after i) atTop atTop) (cut : ℕ) (i b : Bool) :
    Tendsto (fun n => prob (run after new (run before old s cut) n i).x b)
      atTop (𝓝 (prob (new i) b)) := by
  apply (directed_convergence after new (run before old s cut) _ fair i).2.1 b
  intro j
  apply switch_basin (ho j) (hn j)
  have first := (clock_bound before old s j ⟨ho j,by linarith [near j]⟩ cut).2.1
  exact first.trans ((mul_le_of_le_one_left (by unfold risk; positivity)
    (pow_le_one₀ (by norm_num) (by norm_num))).trans (near j))

/-- The skew and damping terms are applied together, even at the switch.
Freezing the old weight at three quarters loses the first sign test.
This does not say the slower rule could never learn by repeated updates. -/
theorem immediate_reversal :
    let s : State := ⟨1/4,0,0⟩
    let t : ℝ := -1/4
    0 < (update t (1/4) (rate s) s).x ∧ (step t s).x < 0 ∧
    (step t s).y ≠ 0 ∧ rate (step t s) ≠ rate s ∧
    (step t s).angle > s.angle := by
  norm_num [step,update,rate,gain,conflict,Real.inner_apply]

/-- Off the stable side of the Euler boundary the rotation can instead
increase risk, even with damping and an initially admissible state. -/
theorem overshoot :
    let s : State := ⟨0,0,0⟩
    basin (1/4) s ∧ risk (1/4) s < risk (1/4) (update (1/4) (1/4) 1 s) := by
  norm_num [basin,risk,update]

def alternating (n : ℕ) : ℝ × ℝ := (1,if n%2 = 0 then 1 else -1)

theorem both_clocks (i : Bool) : Tendsto (visits alternating i) atTop atTop := by
  have mono : Monotone (visits alternating i) := by
    apply monotone_nat_of_le_succ
    intro n
    rw [visits]; split <;> omega
  have even : ∀ n, visits alternating i (2*n) = n := by
    intro n
    induction n with
    | zero => rfl
    | succ n ih =>
      have fst : select (alternating (2*n)) = true := by
        rw [alternating,partition]; norm_num
      have snd : select (alternating (2*n+1)) = false := by
        apply Bool.eq_false_iff.mpr
        rw [ne_eq,alternating,partition,if_neg (by omega)]; norm_num
      rw [Nat.mul_succ,visits,visits,fst,snd,ih]
      cases i <;> simp
  exact tendsto_atTop.2 fun n => Filter.eventually_atTop.2 ⟨2*n,fun m hm => (even n).symm.le.trans (mono hm)⟩

def cold : Bank := fun _ => ⟨0,0,0⟩
def target : Law := fun i => if i then 1/4 else -1/4

/-- Two distinct conditional laws coexist. At any finite switch the same
states learn the opposite rows, with no phase reset and no inactive time slot. -/
theorem alternating_witness (cut : ℕ) :
    ∀ i, Tendsto (fun n => prob (run alternating target cold n i).x true)
      atTop (𝓝 (if i then (5/8 : ℝ) else 3/8)) ∧
    Tendsto (fun n => prob (run alternating (fun j => -target j)
      (run alternating target cold cut) n i).x true)
      atTop (𝓝 (if i then (3/8 : ℝ) else 5/8)) ∧
    (∀ n, (run alternating target cold n i).angle + 1/16 ≤
      (run alternating target cold (n+1) i).angle) := by
  intro i
  have ht : ∀ j, |target j| ≤ 1/4 := by intro j; cases j <;> norm_num [target]
  have init : ∀ j, risk (target j) (cold j) ≤ 1/16 := by
    intro j; cases j <;> norm_num [target,risk,cold]
  have h := directed_convergence alternating target cold
    (fun j => ⟨ht j, by linarith [init j]⟩) both_clocks i
  have r := relearn alternating alternating target (fun j => -target j) cold ht
    (fun j => by simpa using ht j) init both_clocks cut i true
  refine ⟨?_,?_,h.2.2⟩
  · convert h.2.1 true using 2
    cases i <;> norm_num [target,prob]
  · convert r using 2
    cases i <;> norm_num [target,prob]

/-- Missing a context leaves its prediction unchanged, even while time advances. -/
theorem absent_context (q : Cues) (t : Law) (s : Bank) (i : Bool)
    (miss : ∀ n, select (q n) ≠ i) (n : ℕ) :
    (run q t s n i).x = (s i).x := by
  induction n with
  | zero => rfl
  | succ n ih => simpa only [run,tick,beq_iff_eq,miss,↓reduceIte] using ih

end

open Foundation.Meta

def node_gain_bounds : NodeMeta :=
  { decl := ``gain_bounds, rung := 0, kind := .proven, root := .mathematics,
    title := "Contradiction increases plastic gain within the stable interval",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_live_bounds : NodeMeta :=
  { decl := ``live_bounds, rung := 0, kind := .proven, root := .mathematics,
    title := "The basin bounds both the learned contrast and the strictly positive transport speed",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_stochastic : NodeMeta :=
  { decl := ``stochastic, rung := 0, kind := .proven, root := .mathematics,
    title := "Each predicted binary row is stochastic and its error is controlled by joint risk",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_risk_balance : NodeMeta :=
  { decl := ``risk_balance, rung := 0, kind := .proven, root := .mathematics,
    title := "Simultaneous damping and skew transport give an exact squared error multiplier",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_sharp_boundary : NodeMeta :=
  { decl := ``sharp_boundary, rung := 0, kind := .proven, root := .mathematics,
    title := "The discrete skew step has a sharp strict descent boundary",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_contraction : NodeMeta :=
  { decl := ``contraction, rung := 0, kind := .proven, root := .mathematics,
    title := "An invariant error disk contracts by at least three eighths per visit",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_simultaneous_flow : NodeMeta :=
  { decl := ``simultaneous_flow, rung := 0, kind := .proven, root := .spine,
    title := "The detuned quadrature pair realizes the simultaneous directed drift",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_plastic_transport : NodeMeta :=
  { decl := ``plastic_transport, rung := 0, kind := .proven, root := .mathematics,
    title := "The changing skew bond is a chronological decayed area update",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_no_potential : NodeMeta :=
  { decl := ``no_potential, rung := 0, kind := .proven, root := .rooted,
    title := "The live directed field admits no global smooth scalar potential",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_partition : NodeMeta :=
  { decl := ``partition, rung := 0, kind := .proven, root := .spine,
    title := "A single triadic energy selects the product sign",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_obstructions : NodeMeta :=
  { decl := ``obstructions, rung := 0, kind := .proven, root := .mathematics,
    title := "Directed asymmetry coexists with affine context failure and familiarity lock",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_tick_flow : NodeMeta :=
  { decl := ``tick_flow, rung := 0, kind := .proven, root := .spine,
    title := "Selected and unselected contexts both execute the direct phase law",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_rotating_attractor : NodeMeta :=
  { decl := ``rotating_attractor, rung := 0, kind := .proven, root := .mathematics,
    title := "The center rotates and every noncentral admissible state loses risk",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_clock_bound : NodeMeta :=
  { decl := ``clock_bound, rung := 0, kind := .proven, root := .rooted,
    title := "Local risk contracts in the visit clock while absolute phase advances every tick",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_directed_convergence : NodeMeta :=
  { decl := ``directed_convergence, rung := 0, kind := .proven, root := .rooted,
    title := "Recurrent triadic selection learns both conditional rows with persistent drift",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_switch_basin : NodeMeta :=
  { decl := ``switch_basin, rung := 0, kind := .proven, root := .mathematics,
    title := "The inner disk survives an abrupt change between bounded target laws",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_relearn : NodeMeta :=
  { decl := ``relearn, rung := 0, kind := .proven, root := .rooted,
    title := "Every finite prefix from the inner disk admits renewed conditional convergence",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_immediate_reversal : NodeMeta :=
  { decl := ``immediate_reversal, rung := 0, kind := .proven, root := .mathematics,
    title := "Conflict attenuation corrects a reversed sign before the unattenuated blend",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_overshoot : NodeMeta :=
  { decl := ``overshoot, rung := 0, kind := .proven, root := .mathematics,
    title := "Excessive discrete skew can defeat damping",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_both_clocks : NodeMeta :=
  { decl := ``both_clocks, rung := 0, kind := .proven, root := .rooted,
    title := "Alternating product signs visit both contexts unboundedly often",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_alternating_witness : NodeMeta :=
  { decl := ``alternating_witness, rung := 0, kind := .proven, root := .rooted,
    title := "Two distinct rotating predictions exchange limits after any finite switch",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_absent_context : NodeMeta :=
  { decl := ``absent_context, rung := 0, kind := .proven, root := .rooted,
    title := "An unseen context keeps its initial contrast",
    paper := "DirectedMultiAttractorLearning.lean" }

end Foundation.Rung0.DirectedMultiAttractorLearning

namespace Foundation.Rung0.DirectedMultiAttractorLearning.Observation
open Filter Topology MeasureTheory ProbabilityTheory
noncomputable section

/-- Visit time is local to a visible cue. The observation is signed (+1 or −1
for binary data). The projection enforces the same admissible target interval
as the population model. No hidden class or conditional mean is an input. -/
def mean (z : ℕ → ℝ) (n : ℕ) : ℝ := (∑ i ∈ Finset.range n, z i) / n
def clip (v : ℝ) : ℝ := max (-1/4) (min (1/4) v)
def learn (z : ℕ → ℝ) : ℕ → State
  | 0 => ⟨0,0,0⟩
  | n+1 => step (clip (mean z (n+1))) (learn z n)

def safe (s : State) : Prop := |s.x| ≤ 3/4 ∧ |s.y| ≤ 11/16

private theorem clipped (v : ℝ) : |clip v| ≤ 1/4 := by
  rw [abs_le]; unfold clip
  constructor
  · exact le_max_of_le_left (by norm_num)
  · exact max_le (by norm_num) (min_le_left _ _)

theorem safe_step {s : State} {a : ℝ} (h : safe s) (ha : |a| ≤ 1/4) :
    safe (step a s) := by
  obtain ⟨hx,hy⟩ := h
  obtain ⟨hl,hu⟩ := gain_bounds a s
  have hp : 0 ≤ gain a s := by linarith
  have hm : 0 ≤ 1-gain a s := by linarith
  have hw : |rate s| ≤ 11/64 := by
    rw [abs_le]; unfold rate
    constructor <;> linarith [abs_le.mp hx]
  have h1 := mul_le_mul_of_nonneg_left hx hm
  have h2 := mul_le_mul_of_nonneg_left ha hp
  have h3 := mul_le_mul hw hy (abs_nonneg _) (by norm_num)
  have h4 := mul_le_mul_of_nonneg_left hy hm
  have h5 := mul_le_mul hw ((abs_sub s.x a).trans (add_le_add hx ha)) (abs_nonneg _) (by norm_num)
  rw [← abs_of_nonneg hm, ← abs_mul, abs_of_nonneg hm] at h1 h4
  rw [← abs_of_nonneg hp, ← abs_mul, abs_of_nonneg hp] at h2
  rw [← abs_mul] at h3 h5
  simp only [safe,step,update]
  constructor
  · rw [show s.x - gain a s * (s.x-a) = (1-gain a s)*s.x + gain a s*a by ring]
    exact (abs_sub _ _).trans ((add_le_add ((abs_add_le _ _).trans
      (add_le_add h1 h2)) h3).trans (by linarith))
  · rw [show s.y - gain a s*s.y = (1-gain a s)*s.y by ring]
    exact (abs_add_le _ _).trans ((add_le_add h4 h5).trans (by linarith))

theorem stream_bounds (z : ℕ → ℝ) (n : ℕ) :
    safe (learn z n) ∧ (learn z n).angle + 1/16 ≤ (learn z (n+1)).angle := by
  have hs : safe (learn z n) := by
    induction n with
    | zero => norm_num [learn,safe]
    | succ n ih => exact safe_step ih (clipped _)
  refine ⟨hs,?_⟩
  rw [learn]
  simp only [step,update,rate]
  linarith [(abs_le.mp hs.1).1]

private theorem factor {s : State} (h : safe s) (a : ℝ) :
    (1-gain a s)^2 + rate s ^ 2 ≤ 5/8 := by
  obtain ⟨l,u⟩ := gain_bounds a s
  have hw : |rate s| ≤ 11/64 := by
    rw [abs_le]; unfold rate
    constructor <;> linarith [abs_le.mp h.1]
  have sq := pow_le_pow_left₀ (abs_nonneg _) hw 2
  rw [sq_abs] at sq
  nlinarith [mul_nonneg (sub_nonneg.mpr l) (sub_nonneg.mpr u.le)]

/-- A new observation can increase true risk. Its price is controlled by
the squared estimation error, even while the skew channel stays active. -/
theorem tracking {s : State} (h : safe s) (a t : ℝ) :
    risk t (step a s) ≤ 4/5 * risk t s + 10*(a-t)^2 := by
  let u := update t (gain a s) (rate s) s
  have eq : risk t (step a s) =
      ((u.x-t) + gain a s*(a-t))^2 + (u.y - rate s*(a-t))^2 := by
    simp only [step,u,update,risk]; ring
  have b : risk t u ≤ 5/8*risk t s := by
    unfold u; rw [risk_balance]
    exact mul_le_mul_of_nonneg_right (factor h a) (by unfold risk; positivity)
  have g := gain_bounds a s
  have f := factor h a
  have bound : gain a s ^ 2 + rate s ^ 2 ≤ 2 := by nlinarith [sq_nonneg (1-gain a s)]
  rw [eq]
  have e := mul_le_mul_of_nonneg_right bound (sq_nonneg (a-t))
  have r : 0 ≤ risk t s := by unfold risk; positivity
  unfold risk at b r ⊢
  linarith only [b,r,e,sq_nonneg ((u.x-t)-4*gain a s*(a-t)),
    sq_nonneg (u.y+4*rate s*(a-t))]

/-- A deterministic input-to-error estimate in the clock of a single cue. -/
theorem tail_bound (z : ℕ → ℝ) (t δ : ℝ) (N : ℕ)
    (h : ∀ n ≥ N, 10*(clip (mean z (n+1))-t)^2 ≤ δ/5) (k : ℕ) :
    risk t (learn z (N+k)) ≤ (4/5:ℝ)^k*risk t (learn z N) + δ := by
  induction k with
  | zero =>
    have := h N le_rfl
    simp only [Nat.add_zero,pow_zero,one_mul]
    nlinarith [sq_nonneg (clip (mean z (N+1))-t)]
  | succ k ih =>
    rw [Nat.add_succ,learn,pow_succ]
    refine (tracking (stream_bounds z (N+k)).1 _ _).trans ?_
    linarith [h (N+k) (Nat.le_add_right _ _)]

theorem consistent {z : ℕ → ℝ} {t : ℝ} (ht : |t| ≤ 1/4)
    (hz : Tendsto (mean z) atTop (𝓝 t)) :
    Tendsto (fun n => risk t (learn z n)) atTop (𝓝 0) ∧
    Tendsto (fun n => (learn z n).x) atTop (𝓝 t) := by
  have hc : Tendsto (fun n => clip (mean z (n+1))) atTop (𝓝 t) := by
    have hc : Continuous clip := by unfold clip; fun_prop
    have eq : clip t = t := by
      unfold clip
      rw [min_eq_right (abs_le.mp ht).2,max_eq_right (by linarith [(abs_le.mp ht).1])]
    simpa only [Function.comp_def,eq] using
      (hc.tendsto t).comp (hz.comp (tendsto_add_atTop_nat 1))
  have he : Tendsto (fun n => 10*(clip (mean z (n+1))-t)^2) atTop (𝓝 0) := by
    simpa using ((hc.sub_const t).pow 2).const_mul 10
  have lim : Tendsto (fun n => risk t (learn z n)) atTop (𝓝 0) := by
    refine Metric.tendsto_nhds.mpr fun ε pos => ?_
    obtain ⟨N,b⟩ := eventually_atTop.1 (he.eventually (gt_mem_nhds
      (show (0:ℝ) < (ε/2)/5 by positivity)))
    have decay := (tendsto_pow_atTop_nhds_zero_of_lt_one
      (show (0:ℝ) ≤ 4/5 by norm_num) (by norm_num)).mul_const (risk t (learn z N))
    rw [zero_mul] at decay
    obtain ⟨M,d⟩ := eventually_atTop.1 (decay.eventually
      (gt_mem_nhds (show (0:ℝ) < ε/2 by positivity)))
    refine eventually_atTop.2 ⟨N+M,fun n hn => ?_⟩
    obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le (show N ≤ n by omega)
    rw [Real.dist_eq, sub_zero, abs_of_nonneg (by unfold risk; positivity)]
    have small : (4/5:ℝ)^k*risk t (learn z N) < ε/2 := d k (by omega)
    linarith [tail_bound z t (ε/2) N (fun i hi => (b i hi).le) k]
  refine ⟨lim,tendsto_iff_dist_tendsto_zero.mpr ?_⟩
  refine squeeze_zero (g := fun n => Real.sqrt (risk t (learn z n)))
    (fun _ => dist_nonneg) (fun n => ?_) (by simpa using lim.sqrt)
  rw [Real.dist_eq]
  apply Real.le_sqrt_of_sq_le
  rw [sq_abs]
  exact le_add_of_nonneg_right (sq_nonneg _)

/-- Every finite prefix is forgotten in the limit. Neither the empirical
accumulator nor the oscillator is reset at a change of law. -/
theorem after_switch {z : ℕ → ℝ} {t : ℝ} (ht : |t| ≤ 1/4) (k : ℕ)
    (hz : Tendsto (mean (fun n => z (k+n))) atTop (𝓝 t)) :
    Tendsto (fun n => (learn z n).x) atTop (𝓝 t) := by
  refine (consistent (z := z) ht ?_).2
  rw [← tendsto_add_atTop_iff_nat k]
  have hk : Tendsto (fun n : ℕ => (k : ℝ) / n) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop tendsto_natCast_atTop_atTop
  have head : Tendsto (fun n : ℕ => (∑ i ∈ Finset.range k, z i) / n) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop tendsto_natCast_atTop_atTop
  have h := (head.add hz).div (hk.add_const 1) (by norm_num)
  simp only [zero_add,div_one] at h
  refine h.congr' ?_
  filter_upwards [eventually_gt_atTop 0] with n hn
  have pos : (0:ℝ) < n := by exact_mod_cast hn
  simp only [Pi.div_apply,mean, Nat.add_comm n k,Finset.sum_range_add,Nat.cast_add]
  field_simp

section Discovery

variable {I : Type} [Fintype I] [Nonempty I]

/-- The learner sees cue identities, but no class labels, centers or gap.
Both reference points come from the current predictions. -/
def midpoint (x : I → ℝ) : ℝ :=
  (Finset.univ.inf' Finset.univ_nonempty x + Finset.univ.sup' Finset.univ_nonempty x)/2

def together (x : I → ℝ) (i j : I) : Bool :=
  select (x i - midpoint x, x j - midpoint x)

/-- A strict quarter-gap margin suffices for exact recovery. Both levels
must occur. The latent row t appears only on the specification side. -/
theorem recover {x t : I → ℝ} {l u : ℝ}
    (lo : ∃ i, t i = l) (hi : ∃ i, t i = u)
    (two : ∀ i, t i = l ∨ t i = u)
    (close : ∀ i, |x i - t i| < (u-l)/4) (i j : I) :
    together x i j = true ↔ t i = t j := by
  obtain ⟨a,ha⟩ := lo
  obtain ⟨b,hb⟩ := hi
  have lt : l < u := by linarith [close a,abs_nonneg (x a - t a)]
  have bounds : ∀ k, l-(u-l)/4 ≤ x k ∧ x k ≤ u+(u-l)/4 := by
    intro k
    rcases two k with h|h <;> constructor <;> linarith [abs_lt.mp (close k)]
  have mn : l-(u-l)/4 ≤ Finset.univ.inf' Finset.univ_nonempty x :=
    Finset.le_inf' _ _ (fun k _ => (bounds k).1)
  have mx : Finset.univ.sup' Finset.univ_nonempty x ≤ u+(u-l)/4 :=
    Finset.sup'_le _ _ (fun k _ => (bounds k).2)
  have low : ∀ k, t k = l → x k - midpoint x < 0 := by
    intro k hk
    unfold midpoint
    linarith [abs_lt.mp (close k),abs_lt.mp (close b),
      Finset.le_sup' x (Finset.mem_univ b)]
  have high : ∀ k, t k = u → 0 < x k - midpoint x := by
    intro k hk
    unfold midpoint
    linarith [abs_lt.mp (close k),abs_lt.mp (close a),
      Finset.inf'_le x (Finset.mem_univ a)]
  rw [together,partition]
  rcases two i with h|h <;> rcases two j with k|k
  · exact iff_of_true (mul_pos_of_neg_of_neg (low i h) (low j k)) (h.trans k.symm)
  · exact iff_of_false (not_lt_of_ge (mul_nonpos_of_nonpos_of_nonneg
      (low i h).le (high j k).le)) (by linarith)
  · exact iff_of_false (not_lt_of_ge (mul_nonpos_of_nonneg_of_nonpos
      (high i h).le (low j k).le)) (by linarith)
  · exact iff_of_true (mul_pos (high i h) (high j k)) (h.trans k.symm)

def scores (z : I → ℕ → ℝ) (clock : I → ℕ → ℕ) (n : ℕ) (i : I) :=
  (learn (z i) (clock i n)).x

/-- Copy a prediction only from a cue currently assigned to the same class. -/
def share (x : I → ℝ) (i j : I) := if together x i j then x j else x i

theorem discover {z : I → ℕ → ℝ} {t : I → ℝ} {l u : ℝ}
    (lt : l < u) (lo : ∃ i, t i = l) (hi : ∃ i, t i = u)
    (two : ∀ i, t i = l ∨ t i = u) (ht : ∀ i, |t i| ≤ 1/4)
    (clock : I → ℕ → ℕ) (fair : ∀ i, Tendsto (clock i) atTop atTop)
    (hz : ∀ i, Tendsto (mean (z i)) atTop (𝓝 (t i))) :
    (∀ᶠ n in atTop, ∀ i j, together (scores z clock n) i j = true ↔ t i = t j) ∧
    ∀ i j b, Tendsto (fun n => prob (share (scores z clock n) i j) b)
      atTop (𝓝 (prob (t i) b)) := by
  have lim : ∀ i, Tendsto (fun n => scores z clock n i) atTop (𝓝 (t i)) :=
    fun i => (consistent (ht i) (hz i)).2.comp (fair i)
  have close : ∀ᶠ n in atTop, ∀ i, |scores z clock n i - t i| < (u-l)/4 := by
    rw [eventually_all]
    intro i
    simpa only [Real.dist_eq] using
      Metric.tendsto_nhds.mp (lim i) ((u-l)/4) (by linarith)
  have h := close.mono fun n hn => recover lo hi two hn
  refine ⟨h,fun i j b => ?_⟩
  have s : Tendsto (fun n => share (scores z clock n) i j) atTop (𝓝 (t i)) := by
    by_cases he : t i = t j
    · refine (show Tendsto (fun n => scores z clock n j) atTop (𝓝 (t i)) by
        rw [he]; exact lim j).congr' ?_
      filter_upwards [h] with n hn
      simp [share,(hn i j).mpr he]
    · refine (lim i).congr' ?_
      filter_upwards [h] with n hn
      simp [share,mt (hn i j).mp he]
  have cp : Continuous (fun v => prob v b) := by cases b <;> simp [prob] <;> fun_prop
  exact (cp.tendsto _).comp s

/-- Within each cue the successive observations need only pairwise
independence, identical law and integrability. No cross-cue independence. -/
theorem almost_sure_discovery {Ω : Type} [MeasurableSpace Ω] {μ : Measure Ω}
    [IsProbabilityMeasure μ] (X : I → ℕ → Ω → ℝ) (t : I → ℝ) {l u : ℝ}
    (lt : l < u) (lo : ∃ i, t i = l) (hi : ∃ i, t i = u)
    (two : ∀ i, t i = l ∨ t i = u) (ht : ∀ i, |t i| ≤ 1/4)
    (clock : I → ℕ → ℕ) (fair : ∀ i, Tendsto (clock i) atTop atTop)
    (int : ∀ i, Integrable (X i 0) μ)
    (ind : ∀ i, Pairwise fun n m => IndepFun (X i n) (X i m) μ)
    (same : ∀ i n, IdentDistrib (X i n) (X i 0) μ μ)
    (truth : ∀ i, (∫ ω, X i 0 ω ∂μ) = t i) :
    ∀ᵐ ω ∂μ, let z := fun i n => X i n ω
             (∀ᶠ n in atTop, ∀ i j, together (scores z clock n) i j = true ↔ t i = t j) ∧
             ∀ i j b, Tendsto (fun n => prob (share (scores z clock n) i j) b)
                atTop (𝓝 (prob (t i) b)) := by
  have h : ∀ᵐ ω ∂μ, ∀ i, Tendsto (mean (fun n => X i n ω)) atTop (𝓝 (t i)) := by
    rw [ae_all_iff]
    intro i
    rw [← truth i]
    exact strong_law_ae_real (X i) (int i) (ind i) (same i)
  exact h.mono fun _ hw => discover lt lo hi two ht clock fair hw

end Discovery

/-! ## Capital of the driven readout

Two positive readout bonds carry the working contrast and lag as deviations
from unit strength. The first reference gap is set by the empirical field,
the second is in quadrature. The common rotation is that of the directed
pair. This is an energy realization with prescribed gaps. The free motion
of these extra references is not assumed to generate the observations. -/
open CliffordMotherPrimitive JointCoherenceAscent SpineCoherenceAscent

def graph : BondGraph 3 2 := ⟨![1,2], ![0,0]⟩
def weights (s : State) : Fin 2 → NNReal :=
  ![Real.toNNReal (1+s.x),Real.toNNReal (1+s.y)]
def phases (a : ℝ) (s : State) : EuclideanSpace ℝ (Fin 3) :=
  WithLp.toLp 2 ![s.angle,s.angle+Real.arccos a,s.angle+Real.pi/2]

def field (a : ℝ) (s : State) : ℝ :=
  cliffordMotherEnergy traceCl02 (Spine.Kr (bondCoupling graph (weights s))) (fun _ _ => 1)
    (fun i => complexToCl02 (Complex.exp (((phases a s i : ℝ) : ℂ) * Complex.I)))

theorem field_on_spine (a : ℝ) (s : State) :
    field a s = Spine.energy (bondCoupling graph (weights s))
      (Spine.unitState (fun i => phases a s i)) := by
  rw [field,cliffordMotherEnergy_cl02_eq_kuramoto,Spine.energy_unit_eq_kuramoto]

theorem field_value {s : State} (hx : 0 ≤ 1+s.x) {a : ℝ} (ha : |a| ≤ 1/4) :
    field a s = -(1+s.x)*a := by
  have ca := Real.cos_arccos (x := a) (by linarith [abs_le.mp ha]) (by linarith [abs_le.mp ha])
  rw [field_on_spine,energy_unit_eq_bondEnergy]
  simp [JointCoherenceAscent.energy,Fin.sum_univ_two,bondDiff,graph,phases,weights,
    Real.coe_toNNReal _ hx,ca]
  ring

/-- The prediction objective uses unit-centered quadratic maintenance.
Keep the difference to the actual bulk Bessel maintenance explicit. -/
def maintenance (s : State) := ∑ e, ((weights s e : ℝ) - 1)^2 / 2
def capital (a : ℝ) (s : State) :=
  -Spine.energy (bondCoupling graph (weights s)) (Spine.unitState (fun i => phases a s i)) -
    maintenance s
def premium (r : ℝ) (s : State) := (∑ e, clrCost r (weights s e)) - maintenance s
def bulk (r a : ℝ) (s : State) :=
  freeCapital graph r (fun i => phases a s i) (fun e => weights s e)

theorem bulk_identity (r a : ℝ) (s : State) :
    bulk r a s = capital a s - premium r s := by
  unfold bulk capital premium
  rw [freeCapital_eq_spine]
  ring

private theorem score_positive {s : State} (hx : 0 ≤ 1+s.x) (hy : 0 ≤ 1+s.y) {a : ℝ} (ha : |a| ≤ 1/4) :
    capital a s = a + a^2/2 - risk a s/2 := by
  rw [capital,← field_on_spine,field_value hx ha]
  simp [maintenance,Fin.sum_univ_two,weights,Real.coe_toNNReal _ hx,Real.coe_toNNReal _ hy,risk]
  ring

theorem score_identity {s : State} (h : safe s) {a : ℝ} (ha : |a| ≤ 1/4) :
    capital a s = a + a^2/2 - risk a s/2 := by
  exact score_positive (by linarith [abs_le.mp h.1]) (by linarith [abs_le.mp h.2]) ha

def internalGain (a : ℝ) (s : State) :=
  (1-((1-gain a s)^2+rate s^2))*risk a s/2

theorem ascent {s : State} (h : safe s) {a : ℝ} (ha : |a| ≤ 1/4) :
    capital a (step a s) - capital a s = internalGain a s ∧
    3/16*risk a s ≤ internalGain a s := by
  constructor
  · rw [score_identity (safe_step h ha) ha,score_identity h ha,step,risk_balance]
    unfold internalGain; ring
  · have p : 0 ≤ risk a s := by unfold risk; positivity
    unfold internalGain
    linarith [mul_le_mul_of_nonneg_right (factor h a) p]

/-- An observation changes the reference before the learning step.
This signed term can outweigh internal ascent. Bulk maintenance can also
change. Both contributions are charged even far from stationarity. -/
theorem work_balance (r : ℝ) {s : State} (h : safe s)
    {a b : ℝ} (ha : |a| ≤ 1/4) (hb : |b| ≤ 1/4) :
    bulk r b (step b s) - bulk r a s =
      (1+s.x)*(b-a) + internalGain b s - (premium r (step b s)-premium r s) := by
  rw [bulk_identity,bulk_identity]
  have work : capital b s - capital a s = (1+s.x)*(b-a) := by
    have hx : 0 ≤ 1+s.x := by linarith [abs_le.mp h.1]
    rw [capital,capital,← field_on_spine,← field_on_spine,field_value hx ha,field_value hx hb]; ring
  linarith [(ascent h hb).1,work]

theorem stream_ascent_iff (z : ℕ → ℝ) (n : ℕ) (r : ℝ) :
    let s := learn z n
    let a := clip (mean z n)
    let b := clip (mean z (n+1))
    bulk r a s ≤ bulk r b (learn z (n+1)) ↔
      premium r (step b s) - premium r s ≤ (1+s.x)*(b-a) + internalGain b s := by
  dsimp only
  rw [learn,← sub_nonneg,work_balance r (stream_bounds z n).1 (clipped _) (clipped _),sub_nonneg]

/-- A single running sum and count suffice for a new observation. -/
theorem online (z : ℕ → ℝ) (n : ℕ) :
    mean z (n+1) = (n * mean z n + z n) / ((n:ℝ)+1) := by
  cases n with
  | zero => simp [mean]
  | succ n =>
    unfold mean
    rw [Finset.sum_range_succ z (n+1),mul_div_cancel₀ _ (by positivity),Nat.cast_succ]

/-- An opposite next observation can outweigh the update's internal gain. -/
theorem observation_dip (z : ℕ → ℝ) (first : z 0 = 1) (second : z 1 = -1) :
    capital (clip (mean z 2)) (learn z 2) < capital (clip (mean z 1)) (learn z 1) := by
  have a : clip (mean z 1) = 1/4 := by norm_num [mean,clip,first]
  have b : clip (mean z 2) = 0 := by norm_num [mean,clip,Finset.sum_range_succ,first,second]
  have up := (ascent (stream_bounds z 0).1 (clipped (mean z 1))).1
  have lo := (ascent (stream_bounds z 0).1 (clipped (mean z 1))).2
  have base := score_identity (stream_bounds z 0).1 (clipped (mean z 1))
  have down := score_identity (stream_bounds z 2).1 (clipped (mean z 2))
  rw [b] at down
  have nn : 0 ≤ risk 0 (learn z 2) := by unfold risk; positivity
  rw [b,show learn z 1 = step (clip (mean z 1)) (learn z 0) from rfl]
  rw [a] at base lo up ⊢
  linarith [show risk (1/4) (learn z 0) = 1/16 by norm_num [learn,risk]]

/-- A binary stream realizing an arbitrary allowed contrast by telescoping
integer counts. The generator knows its rate. The learner sees only signs. -/
def signs (p : ℝ) (n : ℕ) : ℝ :=
  2 * ((⌊((n:ℝ)+1)*p⌋ : ℝ) - (⌊(n:ℝ)*p⌋ : ℝ)) - 1

theorem binary {p : ℝ} (lo : 0 ≤ p) (hi : p ≤ 1) (n : ℕ) :
    signs p n = 1 ∨ signs p n = -1 := by
  have h₀ : ⌊(n:ℝ)*p⌋ ≤ ⌊((n:ℝ)+1)*p⌋ := Int.floor_mono (by linarith)
  have h₁ : ⌊((n:ℝ)+1)*p⌋ ≤ ⌊(n:ℝ)*p⌋ + 1 := by
    rw [← Int.floor_add_one]
    exact Int.floor_mono (by linarith)
  rcases show ⌊((n:ℝ)+1)*p⌋ = ⌊(n:ℝ)*p⌋ + 1 ∨
      ⌊((n:ℝ)+1)*p⌋ = ⌊(n:ℝ)*p⌋ by omega with h|h <;> simp [signs,h]
  ring

theorem signs_limit (p : ℝ) : Tendsto (mean (signs p)) atTop (𝓝 (2*p-1)) := by
  have eq : ∀ n : ℕ, ∑ i ∈ Finset.range n, signs p i = 2*(⌊(n:ℝ)*p⌋:ℝ)-n := by
    intro n
    induction n with
    | zero => simp
    | succ n ih => rw [Finset.sum_range_succ,ih,Nat.cast_succ,signs]; ring
  have small : Tendsto (fun n : ℕ => (2:ℝ)/n) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop tendsto_natCast_atTop_atTop
  apply tendsto_iff_dist_tendsto_zero.mpr
  refine squeeze_zero' (Eventually.of_forall fun _ => dist_nonneg) ?_ small
  filter_upwards [eventually_gt_atTop 0] with n hn
  have pos : (0:ℝ) < n := by exact_mod_cast hn
  rw [Real.dist_eq,mean,eq,abs_le]
  constructor <;> field_simp <;> linarith [Int.floor_le ((n:ℝ)*p), Int.lt_floor_add_one ((n:ℝ)*p)]

/-- Four visible cues, two initially unknown predictive classes. Every cue
is observed once per round. Neither the classifier nor the learner is given
the parity labels. -/
theorem parity_witness :
    ∃ z : Bool × Bool → ℕ → ℝ, (∀ i n, z i n = 1 ∨ z i n = -1) ∧
      ∀ᶠ n in atTop, ∀ i j, together (scores z (fun _ n => n) n) i j = true ↔
        (i.1 == i.2) = (j.1 == j.2) := by
  let t : Bool × Bool → ℝ := fun i => if i.1 == i.2 then 1/4 else -1/4
  let z := fun i => signs ((1+t i)/2)
  have ht : ∀ i, |t i| ≤ 1/4 := by intro i; unfold t; split <;> norm_num
  have hz : ∀ i, Tendsto (mean (z i)) atTop (𝓝 (t i)) := by
    intro i
    simpa only [show 2*((1+t i)/2)-1 = t i by ring] using signs_limit ((1+t i)/2)
  have h := (discover (l := -1/4) (u := 1/4) (by norm_num)
    ⟨(true,false),by simp [t]⟩ ⟨(true,true),by simp [t]⟩
    (fun i => by unfold t; split <;> simp) ht (fun _ n => n) (fun _ => tendsto_id) hz).1
  refine ⟨z,fun i => binary (by linarith [abs_le.mp (ht i)])
    (by linarith [abs_le.mp (ht i)]),?_⟩
  filter_upwards [h] with n hn
  intro i j
  rw [hn]
  unfold t
  cases (i.1 == i.2) <;> cases (j.1 == j.2) <;> norm_num

/-- When both possible assignments produce identical observations, any
deterministic answer to the same-class question fails in one world. -/
theorem aliased {I : Type} (read : (I → ℕ → ℝ) → Bool) (z : I → ℕ → ℝ)
    (u v : I → Bool) (i j : I) (hu : u i = u j) (hv : v i ≠ v j) :
    ¬ ((read z = true ↔ u i = u j) ∧ (read z = true ↔ v i = v j)) :=
  fun h => hv (h.2.mp (h.1.mpr hu))

/-- A quarter of the gap is sharp as a uniform tolerance for this decoder.
At equality one of two high cues lands exactly on the learned midpoint. -/
theorem boundary :
    ∃ x t : Fin 3 → ℝ, (∀ i, t i = -1/4 ∨ t i = 1/4) ∧
      t 0 = -1/4 ∧ t 1 = 1/4 ∧ t 2 = 1/4 ∧
      (∀ i, |x i - t i| ≤ (1/4-(-1/4))/4) ∧ together x 1 2 = false := by
  let x : Fin 3 → ℝ := ![-1/8,1/8,3/8]
  have low : Finset.univ.inf' Finset.univ_nonempty x = -1/8 := by
    apply le_antisymm
    · exact Finset.inf'_le x (Finset.mem_univ (0 : Fin 3))
    · refine Finset.le_inf' _ _ ?_
      intro i _
      fin_cases i <;> norm_num [x]
  have high : Finset.univ.sup' Finset.univ_nonempty x = 3/8 := by
    apply le_antisymm
    · refine Finset.sup'_le _ _ ?_
      intro i _
      fin_cases i <;> norm_num [x]
    · exact Finset.le_sup' x (Finset.mem_univ (2 : Fin 3))
  refine ⟨x,![-1/4,1/4,1/4],?_,rfl,rfl,rfl,?_,?_⟩
  · intro i; fin_cases i <;> norm_num
  · intro i; fin_cases i <;> norm_num [x]
  · rw [Bool.eq_false_iff, Ne, together,partition,midpoint,low,high]
    norm_num [x]

/-- The very samples used for discovery drive the signed link and the two
phase velocities. The reference bonds also stay strictly positive. -/
theorem driven (z : ℕ → ℝ) (n : ℕ) :
    let s := learn z n
    let a := clip (mean z (n+1))
    (∀ e, 0 < weights s e) ∧
    ChiralSurvival.chiralStep (skew s) (sample a s) = skew (learn z (n+1)) ∧
    pose (learn z (n+1)).angle 0 = pose s.angle 0 - 1 +
      directPhaseComponent (pair s) 0 (pose s.angle) ∧
    pose (learn z (n+1)).angle 1 = pose s.angle 1 + 1 +
      directPhaseComponent (pair s) 1 (pose s.angle) := by
  dsimp only
  rw [learn]
  refine ⟨?_,plastic_transport _ _, simultaneous_flow _ _⟩
  intro e
  obtain ⟨hx,hy⟩ := (stream_bounds z n).1
  fin_cases e <;> simp [weights] <;> linarith [abs_le.mp hx, abs_le.mp hy]

/-- At the true fixed field the quadratic capital reaches its exact
ceiling asymptotically, despite possible decreases on individual visits. -/
theorem capital_limit {z : ℕ → ℝ} {t : ℝ} (ht : |t| ≤ 1/4)
    (hz : Tendsto (mean z) atTop (𝓝 t)) :
    Tendsto (fun n => capital t (learn z n)) atTop (𝓝 (t+t^2/2)) := by
  have h := ((consistent ht hz).1.div_const 2).const_sub (t+t^2/2)
  simp only [zero_div,sub_zero] at h
  exact h.congr (fun n => (score_identity (stream_bounds z n).1 ht).symm)

/-- The actual one-visit update is ascent along the clamped capital
gradient plus its quarter-turn. No equilibrium step is inserted. -/
theorem gradient_split {s : State} (h : safe s) {a : ℝ} (ha : |a| ≤ 1/4) (u v : ℝ) :
    HasDerivAt (fun d => capital a ⟨s.x+d*u,s.y+d*v,s.angle⟩)
      ((a-s.x)*u - s.y*v) 0 ∧
    (step a s).x - s.x = gain a s*(a-s.x) + rate s*(-s.y) ∧
    (step a s).y - s.y = gain a s*(-s.y) - rate s*(a-s.x) := by
  constructor
  · have deriv : HasDerivAt
        (fun d : ℝ => a+a^2/2-((s.x+d*u-a)^2+(s.y+d*v)^2)/2)
        ((a-s.x)*u-s.y*v) 0 := by
      have x := (((hasDerivAt_id' (0:ℝ)).mul_const u).const_add s.x).sub_const a
      have y := ((hasDerivAt_id' (0:ℝ)).mul_const v).const_add s.y
      have d := ((((x.pow 2).add (y.pow 2)).div_const 2).const_sub (a+a^2/2))
      convert d using 1
      ring
    have px : ∀ᶠ d : ℝ in 𝓝 0, 0 < 1+(s.x+d*u) :=
      (show Continuous (fun d : ℝ => 1+(s.x+d*u)) by fun_prop).continuousAt.eventually
        (lt_mem_nhds (by dsimp; linarith [abs_le.mp h.1]))
    have py : ∀ᶠ d : ℝ in 𝓝 0, 0 < 1+(s.y+d*v) :=
      (show Continuous (fun d : ℝ => 1+(s.y+d*v)) by fun_prop).continuousAt.eventually
        (lt_mem_nhds (by dsimp; linarith [abs_le.mp h.2]))
    refine deriv.congr_of_eventuallyEq ?_
    filter_upwards [px,py] with d dx dy
    exact score_positive (s := ⟨s.x+d*u,s.y+d*v,s.angle⟩) dx.le dy.le ha
  · constructor <;> simp only [step,update] <;> ring

end

open Foundation.Meta

def node_safe_step : NodeMeta :=
  { decl := ``safe_step, rung := 0, kind := .proven, root := .mathematics,
    title := "The safe prediction rectangle persists for every projected empirical target",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_stream_bounds : NodeMeta :=
  { decl := ``stream_bounds, rung := 0, kind := .proven, root := .mathematics,
    title := "Arbitrary observations keep predictions bounded and directed time advancing",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_tracking : NodeMeta :=
  { decl := ``tracking, rung := 0, kind := .proven, root := .mathematics,
    title := "Noisy target tracking pays a squared estimation error term",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_tail_bound : NodeMeta :=
  { decl := ``tail_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "Geometric tail bound in the local observation clock",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_consistent : NodeMeta :=
  { decl := ``consistent, rung := 0, kind := .proven, root := .mathematics,
    title := "Convergent empirical means imply vanishing risk and consistent predictions",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_after_switch : NodeMeta :=
  { decl := ``after_switch, rung := 0, kind := .proven, root := .mathematics,
    title := "A finite prefix cannot change the limiting prediction after a law switch",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_recover : NodeMeta :=
  { decl := ``recover, rung := 0, kind := .proven, root := .rooted,
    title := "The triadic midrange decoder recovers two unknown levels inside a quarter gap",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_discover : NodeMeta :=
  { decl := ``discover, rung := 0, kind := .proven, root := .rooted,
    title := "Repeated unlabeled cues recover the predictive partition and permit consistent sharing",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_almost_sure_discovery : NodeMeta :=
  { decl := ``almost_sure_discovery, rung := 0, kind := .proven, root := .rooted,
    title := "Pairwise independent observations within each cue suffice for almost sure predictive grouping",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_field_on_spine : NodeMeta :=
  { decl := ``field_on_spine, rung := 0, kind := .proven, root := .spine,
    title := "Clifford Mother alignment of the driven readout equals its unit amplitude spine energy",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_field_value : NodeMeta :=
  { decl := ``field_value, rung := 0, kind := .proven, root := .rooted,
    title := "Two positive reference links realize the empirical alignment term",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_bulk_identity : NodeMeta :=
  { decl := ``bulk_identity, rung := 0, kind := .proven, root := .spine,
    title := "The exact maintenance difference converts quadratic capital to bulk CLR free capital",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_score_identity : NodeMeta :=
  { decl := ``score_identity, rung := 0, kind := .proven, root := .spine,
    title := "Quadratic spine capital is the field ceiling less half the prediction risk",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_ascent : NodeMeta :=
  { decl := ``ascent, rung := 0, kind := .proven, root := .rooted,
    title := "Each clamped visit recovers a fixed fraction of the capital deficit",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_work_balance : NodeMeta :=
  { decl := ``work_balance, rung := 0, kind := .proven, root := .rooted,
    title := "Bulk capital balance separates observation work, internal gain and maintenance change",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_stream_ascent_iff : NodeMeta :=
  { decl := ``stream_ascent_iff, rung := 0, kind := .proven, root := .rooted,
    title := "Bulk capital increases exactly when observation work and learning cover the cost change",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_online : NodeMeta :=
  { decl := ``online, rung := 0, kind := .proven, root := .mathematics,
    title := "A running count and sum implement the empirical update",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_observation_dip : NodeMeta :=
  { decl := ``observation_dip, rung := 0, kind := .proven, root := .rooted,
    title := "Two opposed observations can lower the moving target capital",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_binary : NodeMeta :=
  { decl := ``binary, rung := 0, kind := .proven, root := .mathematics,
    title := "Integer threshold crossings give binary signed observations",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_signs_limit : NodeMeta :=
  { decl := ``signs_limit, rung := 0, kind := .proven, root := .mathematics,
    title := "The sign generator realizes its prescribed limiting frequency",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_parity_witness : NodeMeta :=
  { decl := ``parity_witness, rung := 0, kind := .proven, root := .rooted,
    title := "Four cues recover parity classes from binary observations without class labels",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_aliased : NodeMeta :=
  { decl := ``aliased, rung := 0, kind := .proven, root := .mathematics,
    title := "Identical observable histories obstruct incompatible hidden classifications",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_boundary : NodeMeta :=
  { decl := ``boundary, rung := 0, kind := .proven, root := .rooted,
    title := "At a quarter gap one high prediction can land exactly on the decoder boundary",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_driven : NodeMeta :=
  { decl := ``driven, rung := 0, kind := .proven, root := .rooted,
    title := "The empirical visit drives the chiral update and both phase velocities with positive readout links",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_capital_limit : NodeMeta :=
  { decl := ``capital_limit, rung := 0, kind := .proven, root := .rooted,
    title := "The learned readout reaches the fixed true field capital ceiling asymptotically",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_gradient_split : NodeMeta :=
  { decl := ``gradient_split, rung := 0, kind := .proven, root := .rooted,
    title := "The clamped capital gradient and its rotation generate the learning step",
    paper := "DirectedMultiAttractorLearning.lean" }

end Foundation.Rung0.DirectedMultiAttractorLearning.Observation

namespace Foundation.Rung0.DirectedMultiAttractorLearning.Formation
open Filter Topology Observation
noncomputable section

/-! ## Discovering predictive histories from one stream

At time n only positions below n are available. Candidate d uses every
overlapping window of length d followed by an observed bit. Pick the
shortest d with no conflicting continuations. No period, label, reset,
cue boundary or number of classes is supplied to the algorithm. This is
a deterministic consistency rule, not a statistical test for noise. -/

abbrev Stream := ℕ → Bool
def word (x : Stream) (d i : ℕ) : Fin d → Bool := fun k => x (i+k.val)

/-- Only completed examples can vote. At d=n there are none. -/
def Fits (x : Stream) (n d : ℕ) : Prop :=
  ∀ i ∈ Finset.range (n-d), ∀ j ∈ Finset.range (n-d),
    word x d i = word x d j → x (i+d) = x (j+d)

instance (x : Stream) (n d : ℕ) : Decidable (Fits x n d) := by
  unfold Fits
  infer_instance

private theorem available (x : Stream) (n : ℕ) : ∃ d, Fits x n d :=
  ⟨n,by simp [Fits]⟩

def depth (x : Stream) (n : ℕ) := Nat.find (available x n)
def Memory (x : Stream) (d : ℕ) : Prop :=
  ∀ i j, word x d i = word x d j → x (i+d) = x (j+d)

private theorem fit (x : Stream) (n : ℕ) : Fits x n (depth x n) :=
  Nat.find_spec (available x n)

private theorem least {x : Stream} {n d : ℕ} (h : Fits x n d) : depth x n ≤ d :=
  Nat.find_min' (available x n) h

private theorem earlier {x : Stream} {m n d : ℕ} (hm : m ≤ n) (h : Fits x n d) :
    Fits x m d := fun i hi j hj =>
  h i (Finset.range_mono (Nat.sub_le_sub_right hm _) hi)
    j (Finset.range_mono (Nat.sub_le_sub_right hm _) hj)

theorem depth_mono (x : Stream) : Monotone (depth x) :=
  fun _ _ h => least (earlier h (fit x _))

theorem depth_le (x : Stream) (n : ℕ) : depth x n ≤ n :=
  least (by simp [Fits])

def past (x : Stream) (n : ℕ) := word x (depth x n) (n-depth x n)
def hits (x : Stream) (n : ℕ) :=
  (Finset.range (n-depth x n)).filter fun i => word x (depth x n) i = past x n
def replies (x : Stream) (n : ℕ) :=
  (hits x n).image fun i => x (i+depth x n)
def count (x : Stream) (n : ℕ) :=
  ((Finset.range (n-depth x n)).image (word x (depth x n))).card

/-- A novel history can have no prior reply. Two contradictory past
answers are never simultaneously returned at the chosen depth. -/
theorem unambiguous (x : Stream) (n : ℕ) {a b : Bool}
    (ha : a ∈ replies x n) (hb : b ∈ replies x n) : a = b := by
  obtain ⟨i,hi,rfl⟩ := Finset.mem_image.mp ha
  obtain ⟨j,hj,rfl⟩ := Finset.mem_image.mp hb
  obtain ⟨hi,ei⟩ := Finset.mem_filter.mp hi
  obtain ⟨hj,ej⟩ := Finset.mem_filter.mp hj
  exact fit x n i hi j hj (ei.trans ej.symm)

/-- The learner deepens exactly when the just observed bit contradicts
an earlier reply to the current suffix. A new suffix alone does not force it. -/
theorem deepen_iff (x : Stream) (n : ℕ) :
    depth x n < depth x (n+1) ↔ ∃ b ∈ replies x n, b ≠ x n := by
  have hd := depth_le x n
  constructor
  · intro grows
    by_contra missing
    push Not at missing
    have agrees : ∀ i, i < n-depth x n → word x (depth x n) i = past x n →
        x (i+depth x n) = x n := by
      intro i hi ei
      exact missing _ (Finset.mem_image.mpr
        ⟨i,Finset.mem_filter.mpr ⟨Finset.mem_range.mpr hi,ei⟩,rfl⟩)
    apply (not_le.mpr grows)
    apply least
    intro i hi j hj eq
    rw [Finset.mem_range] at hi hj
    rcases lt_or_eq_of_le (show i ≤ n-depth x n by omega) with a|a <;>
      rcases lt_or_eq_of_le (show j ≤ n-depth x n by omega) with b|b
    · exact fit x n i (Finset.mem_range.mpr a) j (Finset.mem_range.mpr b) eq
    · subst j; rw [Nat.sub_add_cancel hd]; exact agrees i a eq
    · subst i; rw [Nat.sub_add_cancel hd]; exact (agrees j b eq.symm).symm
    · rw [a,b]
  · rintro ⟨b,hb,ne⟩
    obtain ⟨i,hi,rfl⟩ := Finset.mem_image.mp hb
    obtain ⟨hi,ei⟩ := Finset.mem_filter.mp hi
    rw [Finset.mem_range] at hi
    by_contra! h
    have eq := le_antisymm h (depth_mono x (Nat.le_succ n))
    have ok := fit x (n+1)
    rw [eq] at ok
    have forced := ok i (Finset.mem_range.mpr (by omega)) (n-depth x n)
      (Finset.mem_range.mpr (by omega)) ei
    rw [Nat.sub_add_cancel hd] at forced
    exact ne forced

private theorem trunc {x y : Stream} {n d i : ℕ} (h : ∀ k < n, x k = y k)
    (hi : i+d ≤ n) : word x d i = word y d i :=
  funext fun k => h _ (by omega)

private theorem transfer {x y : Stream} {n d : ℕ} (h : ∀ k < n, x k = y k)
    (f : Fits x n d) : Fits y n d := by
  intro i hi j hj e
  have a := Finset.mem_range.mp hi
  have b := Finset.mem_range.mp hj
  rw [← h (i+d) (by omega),← h (j+d) (by omega)]
  apply f i hi j hj
  rw [trunc h (show i+d ≤ n by omega),trunc h (show j+d ≤ n by omega),e]

theorem causal {x y : Stream} (n : ℕ) (h : ∀ k < n, x k = y k) :
    depth x n = depth y n ∧ count x n = count y n ∧
      hits x n = hits y n ∧ replies x n = replies y n := by
  have eq := le_antisymm (least (transfer (fun k hk => (h k hk).symm) (fit y n)))
    (least (transfer h (fit x n)))
  have hd := depth_le y n
  have same : hits x n = hits y n := by
    unfold hits past
    rw [eq,trunc h (show n-depth y n+depth y n ≤ n by omega)]
    apply Finset.filter_congr
    intro i hi
    have := Finset.mem_range.mp hi
    rw [trunc h (show i+depth y n ≤ n by omega)]
  refine ⟨eq,?_,same,?_⟩
  · unfold count
    rw [eq]
    congr 1
    apply Finset.image_congr
    intro i hi
    have := Finset.mem_range.mp hi
    exact trunc h (by omega)
  · unfold replies
    rw [eq,same]
    apply Finset.image_congr
    intro i hi
    have := Finset.mem_range.mp (Finset.mem_filter.mp hi).1
    exact h _ (by omega)

private theorem forever {x : Stream} {d : ℕ} (h : Memory x d) (n : ℕ) : Fits x n d :=
  fun i _ j _ => h i j

/-- Every false proposed order has a finite counterexample, after which
it is permanently eliminated. -/
theorem reject {x : Stream} {d : ℕ} (h : ¬ Memory x d) :
    ∀ᶠ n in atTop, ¬ Fits x n d := by
  unfold Memory at h
  push Not at h
  obtain ⟨i,j,w,ne⟩ := h
  exact eventually_atTop.2 ⟨i+j+d+1,fun n hn f => ne
    (f i (Finset.mem_range.mpr (by omega)) j (Finset.mem_range.mpr (by omega)) w)⟩

theorem no_finite_order {x : Stream} (h : ∀ d, ¬ Memory x d) :
    Tendsto (depth x) atTop atTop := by
  refine tendsto_atTop.2 fun d => ?_
  have a : ∀ᶠ n in atTop, ∀ k : Fin d, ¬ Fits x n k.val :=
    eventually_all.mpr fun k => reject (h k.val)
  filter_upwards [a] with n hn
  exact le_of_not_gt fun lt => hn ⟨depth x n,lt⟩ (fit x n)

theorem stabilize {x : Stream} {d : ℕ} (ok : Memory x d)
    (minimal : ∀ k < d, ¬ Memory x k) :
    ∀ᶠ n in atTop, depth x n = d := by
  have a : ∀ᶠ n in atTop, ∀ k : Fin d, ¬ Fits x n k.val :=
    eventually_all.mpr fun k => reject (minimal k.val k.isLt)
  filter_upwards [a] with n hn
  exact le_antisymm (least (forever ok n)) (le_of_not_gt fun lt =>
    hn ⟨depth x n,lt⟩ (fit x n))

/-- Sufficient memory predicts the whole continuation by induction. -/
theorem propagate {x : Stream} {d i j : ℕ} (ok : Memory x d)
    (same : word x d i = word x d j) (k : ℕ) : x (i+k) = x (j+k) := by
  induction k using Nat.strong_induction_on with
  | h k ih =>
    by_cases small : k < d
    · exact congrFun same ⟨k,small⟩
    have h : word x d (i+(k-d)) = word x d (j+(k-d)) := by
      funext a
      simp only [word,Nat.add_assoc]
      exact ih _ (by omega)
    simpa only [Nat.add_assoc, Nat.sub_add_cancel (le_of_not_gt small)] using
      ok _ _ h

/-- A primitive cycle is a sufficient condition for the finite detection
bound. Neither p nor its minimality appears in the learner. -/
structure Cycle (x : Stream) (p : ℕ) : Prop where
  pos : 0 < p
  lap : ∀ i, x (i+p) = x i
  primitive : ∀ q, 0 < q → q < p → ¬ (∀ i, x (i+q) = x i)

variable {x : Stream} {p : ℕ}

private theorem laps (h : Cycle x p) (i m : ℕ) : x (i+m*p) = x i := by
  induction m with
  | zero => simp
  | succ m ih => rw [Nat.succ_mul,← Nat.add_assoc,h.lap,ih]

private theorem residue (h : Cycle x p) (i k : ℕ) : x (i%p+k) = x (i+k) := by
  have s := laps h (i%p+k) (i/p)
  rw [show i%p+k+i/p*p = i+k by
    rw [Nat.mul_comm (i/p), Nat.add_right_comm, Nat.mod_add_div]] at s
  exact s.symm

private theorem repeat_word (h : Cycle x p) (i d : ℕ) :
    word x d (i%p) = word x d i := funext fun k => residue h i k.val

private theorem period_memory (h : Cycle x p) : Memory x p := by
  intro i j eq
  rw [h.lap,h.lap]
  simpa [word] using congrFun eq ⟨0,h.pos⟩

/-- At most two periods are needed to certify the minimum sufficient
history on a stream known externally to repeat. -/
theorem two_laps (h : Cycle x p) {n : ℕ} (hn : 2*p ≤ n) :
    Memory x (depth x n) ∧ ∀ k, Memory x k → depth x n ≤ k := by
  have le : depth x n ≤ p := least (forever (period_memory h) n)
  refine ⟨?_,fun k ok => least (forever ok n)⟩
  intro i j eq
  have a := Nat.mod_lt i h.pos
  have b := Nat.mod_lt j h.pos
  rw [← residue h i, ← residue h j]
  exact fit x n _ (Finset.mem_range.mpr (by omega)) _ (Finset.mem_range.mpr (by omega))
    ((repeat_word h _ _).trans (eq.trans (repeat_word h _ _).symm))

/-- Two compressed histories coincide exactly when every future bit
coincides. A phase repeated later in the cycle supplies the converse. -/
theorem predictive_iff (h : Cycle x p) {n : ℕ} (hn : 2*p ≤ n) (i j : ℕ) :
    word x (depth x n) i = word x (depth x n) j ↔
      ∀ k, x (i+depth x n+k) = x (j+depth x n+k) := by
  constructor
  · intro eq k
    rw [Nat.add_assoc,Nat.add_assoc]
    exact propagate (two_laps h hn).1 eq _
  · intro future
    have le : depth x n ≤ p := (two_laps h hn).2 p (period_memory h)
    funext k
    have e := future (p+k.val-depth x n)
    rw [show i+depth x n+(p+k.val-depth x n) = i+k.val+p by omega,
        show j+depth x n+(p+k.val-depth x n) = j+k.val+p by omega,h.lap,h.lap] at e
    exact e

private theorem distinct (h : Cycle x p) {d : ℕ} (ok : Memory x d)
    {i j : ℕ} (lt : i < j) (small : j < p) : word x d i ≠ word x d j := by
  intro eq
  apply h.primitive (j-i) (by omega) (by omega)
  intro k
  have same := propagate ok eq (k+p-i)
  rw [show i+(k+p-i) = k+p by omega,show j+(k+p-i) = k+(j-i)+p by omega,
    h.lap,h.lap] at same
  exact same.symm

theorem exact_count (h : Cycle x p) {n : ℕ} (hn : 2*p ≤ n) : count x n = p := by
  obtain ⟨ok,minimal⟩ := two_laps h hn
  have le := minimal p (period_memory h)
  have eq : (Finset.range (n-depth x n)).image (word x (depth x n)) =
      (Finset.range p).image (word x (depth x n)) := by
    apply Finset.Subset.antisymm
    · intro w hw
      obtain ⟨i,_,rfl⟩ := Finset.mem_image.mp hw
      exact Finset.mem_image.mpr ⟨i%p,Finset.mem_range.mpr (Nat.mod_lt i h.pos),
        repeat_word h _ _⟩
    · exact Finset.image_mono _ (Finset.range_mono (show p ≤ n-depth x n by omega))
  have inj : Set.InjOn (word x (depth x n)) ↑(Finset.range p) := by
    intro i hi j hj e
    rcases lt_trichotomy i j with a|a|a
    · exact (distinct h ok a (Finset.mem_range.mp hj) e).elim
    · exact a
    · exact (distinct h ok a (Finset.mem_range.mp hi) e.symm).elim
  rw [count,eq,Finset.card_image_of_injOn inj,Finset.card_range]

/-- Every finite deterministic predictor with an exact transition and
readout along this orbit needs at least as many states. -/
theorem minimal_machine {S : Type} [Fintype S] (h : Cycle x p)
    {n : ℕ} (hn : 2*p ≤ n) (s : ℕ → S) (move : S → S) (out : S → Bool)
    (hs : ∀ i, s (i+1) = move (s i)) (ho : ∀ i, out (s i) = x i) :
    count x n ≤ Fintype.card S := by
  rw [exact_count h hn,← Fintype.card_fin p]
  apply Fintype.card_le_of_injective (fun i : Fin p => s i.val)
  intro i j eq
  have cont : ∀ k, s (i.val+k) = s (j.val+k) := by
    intro k
    induction k with
    | zero => exact eq
    | succ k ih => rw [← Nat.add_assoc,← Nat.add_assoc,hs,hs,ih]
  have w : word x p i.val = word x p j.val := by
    funext k
    unfold word
    rw [← ho,← ho,cont]
  rcases lt_trichotomy i.val j.val with a|a|a
  · exact (distinct h (period_memory h) a j.isLt w).elim
  · exact Fin.ext a
  · exact (distinct h (period_memory h) a i.isLt w.symm).elim

theorem support (h : Cycle x p) (n m : ℕ) (enough : depth x n + m*p ≤ n) :
    m ≤ (hits x n).card := by
  let f := fun k : ℕ => n-depth x n-(k+1)*p
  have bound : ∀ k ∈ Finset.range m, (k+1)*p ≤ n-depth x n := by
    intro k hk
    exact (Nat.mul_le_mul_right p (Finset.mem_range.mp hk)).trans (by omega)
  rw [← Finset.card_range m]
  apply Finset.card_le_card_of_injOn f
  · intro k hk
    have a := bound k hk
    have b : 0 < (k+1)*p := Nat.mul_pos (Nat.succ_pos k) h.pos
    refine Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by unfold f; omega),?_⟩
    funext j
    have e := laps h (f k+j.val) (k+1)
    rw [Nat.add_right_comm, show f k+(k+1)*p = n-depth x n from Nat.sub_add_cancel a] at e
    exact e.symm
  · intro i hi j hj e
    have a := bound i hi
    have b := bound j hj
    unfold f at e
    have eq : (i+1)*p = (j+1)*p := by omega
    exact Nat.succ.inj (Nat.eq_of_mul_eq_mul_right h.pos eq)

/-- Before the next bit is observed, the past determines it uniquely. -/
theorem forecast (h : Cycle x p) {n : ℕ} (hn : 2*p ≤ n) :
    replies x n = {x n} := by
  obtain ⟨ok,minimal⟩ := two_laps h hn
  have hd := minimal p (period_memory h)
  have answer : ∀ i ∈ hits x n, x (i+depth x n) = x n := by
    intro i hi
    have e := ok i (n-depth x n) (Finset.mem_filter.mp hi).2
    rwa [Nat.sub_add_cancel (depth_le x n)] at e
  have pos := support h n 1 (by rw [one_mul]; omega)
  obtain ⟨i,hi⟩ := Finset.card_pos.mp pos
  ext b
  rw [Finset.mem_singleton,replies,Finset.mem_image]
  constructor
  · rintro ⟨j,hj,rfl⟩
    exact answer j hj
  · rintro rfl
    exact ⟨i,hi,answer i hi⟩

/-- One late exception defeats every shorter suffix, however long the
preceding silence. No finite quiet prefix certifies a constant world. -/
theorem surprise (n : ℕ) (h : ∀ i < n, x i = false) (atN : x n = true) :
    depth x n = 0 ∧ depth x (n+1) = n := by
  constructor
  · apply Nat.eq_zero_of_le_zero
    apply least
    intro i hi j hj _
    rw [Finset.mem_range] at hi hj
    rw [h _ (by omega),h _ (by omega)]
  · apply le_antisymm
    · apply least
      intro i hi j hj _
      rw [Finset.mem_range] at hi hj
      rw [show i = j by omega]
    · by_contra! lt
      set d := depth x (n+1)
      have eq : word x d 0 = word x d (n-d) := by
        funext k
        unfold word
        rw [h _ (by omega),h _ (by omega)]
      have e := fit x (n+1) 0 (Finset.mem_range.mpr (by omega)) (n-d)
        (Finset.mem_range.mpr (by omega)) eq
      change x (0+d) = x (n-d+d) at e
      rw [Nat.sub_add_cancel lt.le,atN,h _ (by omega)] at e
      contradiction

/-- A single raw bit is ambiguous on 0011. Its last two bits suffice,
yet four distinct continuations must be distinguished. -/
def pulse (n : ℕ) := decide (2 ≤ n%4)

theorem pulse_witness {n : ℕ} (hn : 8 ≤ n) :
    depth pulse n = 2 ∧ count pulse n = 4 ∧ replies pulse n = {pulse n} ∧
    pulse 0 = pulse 1 ∧ pulse 1 ≠ pulse 2 := by
  have h : Cycle pulse 4 := by
    refine ⟨by decide,fun i => by simp [pulse],?_⟩
    intro q hp hq hpulse
    have a := hpulse 0
    have b := hpulse 1
    simp only [pulse,decide_eq_decide] at a b
    omega
  refine ⟨?_,exact_count h hn,forecast h hn,rfl,by decide⟩
  obtain ⟨ok,minimal⟩ := two_laps h hn
  apply le_antisymm
  · apply minimal
    intro i j eq
    have e : pulse i = pulse j := congrFun eq (0 : Fin 2)
    simp only [pulse,decide_eq_decide] at e ⊢
    omega
  · by_contra! lt
    generalize depth pulse n = d at ok lt
    interval_cases d
    · exact (show pulse 0 ≠ pulse 2 by decide) (ok 0 2 (funext fun k => Fin.elim0 k))
    · exact (show pulse 1 ≠ pulse 2 by decide) (ok 0 1 (by funext k; fin_cases k; rfl))

/-- Recurring stretches of silence ending in a pulse exhaust every
fixed exact-order budget. The obstruction needs no stochastic model. -/
theorem unbounded_silences
    (gaps : ∀ d : ℕ, ∃ i, (∀ k ≤ d, x (i+k) = false) ∧ x (i+d+1) = true) :
    Tendsto (depth x) atTop atTop := by
  apply no_finite_order
  intro d ok
  obtain ⟨i,quiet,hit⟩ := gaps d
  have eq : word x d i = word x d (i+1) := by
    funext k
    unfold word
    rw [Nat.add_assoc,quiet _ k.isLt.le,quiet _ (by omega)]
  have e := ok i (i+1) eq
  rw [Nat.add_right_comm i 1 d,quiet _ le_rfl,hit] at e
  contradiction

/-- If a contradiction forces a deeper history, the two observations
must separate there whenever both still have a complete history. -/
theorem separated {n i : ℕ} (hit : i ∈ hits x n)
    (conflict : x (i+depth x n) ≠ x n) (old : depth x (n+1) ≤ i+depth x n) :
    word x (depth x (n+1)) (i+depth x n-depth x (n+1)) ≠
      word x (depth x (n+1)) (n-depth x (n+1)) := by
  have b := Finset.mem_range.mp (Finset.mem_filter.mp hit).1
  intro eq
  have s := fit x (n+1) _ (Finset.mem_range.mpr (by omega)) _
    (Finset.mem_range.mpr (by omega)) eq
  rw [Nat.sub_add_cancel old,Nat.sub_add_cancel (by omega)] at s
  exact conflict s

/-- In the recovered partition, the return after one period adds exactly
the just completed example and retains all previous examples. -/
theorem return_hits (h : Cycle x p) {n : ℕ} (hn : 2*p ≤ n) :
    hits x (n+p) = insert (n-depth x n) (hits x n) := by
  obtain ⟨ok,small⟩ := two_laps h hn
  obtain ⟨next,mn⟩ := two_laps h (show 2*p ≤ n+p by omega)
  have stable := le_antisymm (mn _ ok) (small _ next)
  have hd := depth_le x n
  have per : word x (depth x n) (n+p-depth x n) = past x n := by
    funext k
    unfold past word
    rw [show n+p-depth x n+k.val = n-depth x n+k.val+p by omega,h.lap]
  ext i
  simp only [hits,Finset.mem_insert,Finset.mem_filter,Finset.mem_range,past]
  rw [stable]
  unfold past at per
  rw [per]
  have hp := h.pos
  constructor
  · rintro ⟨limit,e⟩
    rcases lt_trichotomy i (n-depth x n) with a|a|a
    · exact Or.inr ⟨a,e⟩
    · exact Or.inl a
    exfalso
    set j := n-depth x n
    apply h.primitive (i-j) (by omega) (by omega)
    intro k
    have bound : j ≤ j*p := by simpa using Nat.mul_le_mul_left j hp
    have same := propagate ok e (k+j*p-j)
    rw [show i+(k+j*p-j) = k+(i-j)+j*p by omega,show j+(k+j*p-j) = k+j*p by omega,
      laps h,laps h] at same
    exact same
  · rintro (rfl|⟨a,e⟩)
    · exact ⟨by omega,rfl⟩
    · exact ⟨by omega,e⟩

/-- At fixed depth an unseen suffix adds one entry. Revisiting a known
suffix adds evidence only. A change of depth rebuilds the partition. -/
theorem new_entry {n : ℕ} (fixed : depth x (n+1) = depth x n) :
    count x (n+1) = count x n + if hits x n = ∅ then 1 else 0 := by
  have le := depth_le x n
  let book := (Finset.range (n-depth x n)).image (word x (depth x n))
  have old : past x n ∈ book ↔ (hits x n).Nonempty := by
    simp only [book,Finset.mem_image,hits,Finset.Nonempty,Finset.mem_filter]
  unfold count
  rw [fixed,show n+1-depth x n = n-depth x n+1 by omega,Finset.range_add_one,
    Finset.image_insert]
  change (insert (past x n) book).card = book.card + _
  by_cases empty : hits x n = ∅
  · have fresh : past x n ∉ book := by simp [old,empty]
    rw [Finset.card_insert_of_notMem fresh,if_pos empty]
  · have seen := old.mpr (Finset.nonempty_iff_ne_empty.mpr empty)
    rw [Finset.insert_eq_of_mem seen,if_neg empty,Nat.add_zero]

/-- Any finite silence also admits a periodic completion with a different
next bit. The completed catalogues cannot be certified from silence alone. -/
def metronome (p n : ℕ) := decide (n%p = p-1)

theorem any_size {q : ℕ} (pos : 0 < q) :
    Cycle (metronome q) q ∧ ∀ n, 2*q ≤ n → count (metronome q) n = q := by
  have h : Cycle (metronome q) q := by
    refine ⟨pos,fun i => by simp [metronome],?_⟩
    intro d hd hs rep
    have e := rep (q-1-d)
    have a : q-1 < q := by omega
    have b : q-1-d < q := by omega
    rw [show q-1-d+d = q-1 by omega] at e
    have left : metronome q (q-1) = true := by simp [metronome,Nat.mod_eq_of_lt a]
    have right : metronome q (q-1-d) = false := by
      unfold metronome
      rw [Nat.mod_eq_of_lt b,decide_eq_false_iff_not]
      omega
    rw [left,right] at e
    contradiction
  exact ⟨h,fun _ hn => exact_count h hn⟩

theorem indistinguishable_prefix (n : ℕ) :
    let x := metronome (n+1)
    let y := metronome (n+2)
    (∀ i < n, x i = y i) ∧ replies x n = replies y n ∧ x n ≠ y n ∧
    ∀ m ≥ 2*(n+2), count x m ≠ count y m := by
  have hpast : ∀ i < n, metronome (n+1) i = metronome (n+2) i := by
    intro i hi
    simp only [metronome,Nat.mod_eq_of_lt (show i < n+1 by omega),
      Nat.mod_eq_of_lt (show i < n+2 by omega),decide_eq_decide]
    omega
  refine ⟨hpast,(causal n hpast).2.2.2,?_,?_⟩
  · simp [metronome,Nat.mod_eq_of_lt (show n < n+1 by omega),
      Nat.mod_eq_of_lt (show n < n+2 by omega)]
  · intro m hm
    rw [(any_size (show 0 < n+1 by omega)).2 m (by omega),
      (any_size (show 0 < n+2 by omega)).2 m hm]
    omega

/-! ## Living readout in the recovered histories

The response at n is obtained by replaying only completed matches, in
the current history partition. All these matches have the same sign by
construction. Repartitioning can require replay. No constant-space or
zero-cost storage claim is made. The contrast is clipped: its sign
predicts the deterministic bit, its magnitude is not a calibrated odds
estimate for such a source. -/

def sign (b : Bool) : ℝ := if b then 1 else -1
def targetBit (b : Bool) := sign b / 4
/-- Boolean lookup with a false default. An empty reply set is abstention.
It gives a replay length of zero, so the default is never trained on. -/
def reply (x : Stream) (n : ℕ) : Bool := decide (true ∈ replies x n)
def trace (x : Stream) (n : ℕ) : ℕ → ℝ := fun _ => sign (reply x n)
def cell (x : Stream) (n : ℕ) := learn (trace x n) (hits x n).card

theorem cell_causal {y : Stream} (n : ℕ) (h : ∀ k < n, x k = y k) :
    cell x n = cell y n := by
  obtain ⟨_,_,a,b⟩ := causal n h
  unfold cell trace reply
  rw [a,b]

/-- A history key can carry predictive information absent even from the
entire rotating register. After 10 and 11 bits the last two bits are
00 and 01. Both have two completed matches followed by true. -/
theorem register_collision :
    word pulse 2 8 ≠ word pulse 2 9 ∧
    replies pulse 10 = {true} ∧ replies pulse 11 = {true} ∧
    cell pulse 10 = cell pulse 11 ∧ pulse (10+1) ≠ pulse (11+1) := by
  obtain ⟨d,_,a,_⟩ := pulse_witness (n := 10) (by decide)
  obtain ⟨e,_,b,_⟩ := pulse_witness (n := 11) (by decide)
  have size : (hits pulse 10).card = (hits pulse 11).card := by
    unfold hits past
    rw [d,e]
    decide
  refine ⟨?_,a,b,?_,by decide⟩
  · intro eq
    exact (show pulse 9 ≠ pulse 10 by decide) (congrFun eq (1 : Fin 2))
  · unfold cell trace reply
    rw [size,a,b]
    rfl

/-- Each consumed record in this replay is an actual observation. -/
theorem faithful {n i : ℕ} (hit : i ∈ hits x n) :
    reply x n = x (i+depth x n) := by
  have mem : x (i+depth x n) ∈ replies x n := Finset.mem_image.mpr ⟨i,hit,rfl⟩
  unfold reply
  by_cases b : true ∈ replies x n
  · simpa [b] using unambiguous x n b mem
  · cases e : x (i+depth x n) with
    | false => simp [b]
    | true => exact (b (e ▸ mem)).elim

private theorem clipped_sign (b : Bool) (k : ℕ) :
    clip (mean (fun _ => sign b) (k+1)) = targetBit b := by
  have avg : mean (fun _ => sign b) (k+1) = sign b := by
    simp only [mean,Finset.sum_const,Finset.card_range,nsmul_eq_mul]
    field_simp
  rw [avg]
  cases b <;> norm_num [clip,targetBit,sign]

private theorem target_bound (b : Bool) : |targetBit b| ≤ 1/4 := by
  cases b <;> norm_num [targetBit,sign]

theorem replay_bound (b : Bool) (k : ℕ) :
    risk (targetBit b) (learn (fun _ => sign b) k) ≤ (5/8:ℝ)^k/16 := by
  induction k with
  | zero => cases b <;> norm_num [risk,targetBit,sign,learn]
  | succ k ih =>
    have pow := pow_le_one₀ (show (0:ℝ) ≤ 5/8 by norm_num) (by norm_num) (n := k)
    have ok : basin (targetBit b) (learn (fun _ => sign b) k) :=
      ⟨target_bound b, by linarith⟩
    rw [learn,clipped_sign,pow_succ]
    linarith [(contraction ok).2]

theorem evidence_bound (h : Cycle x p) {n m : ℕ} (hn : 2*p ≤ n)
    (hm : (m+1)*p ≤ n) :
    risk (targetBit (x n)) (cell x n) ≤ (5/8:ℝ)^m/16 := by
  have hd := (two_laps h hn).2 p (period_memory h)
  rw [Nat.add_mul,one_mul] at hm
  have card := support h n m (by omega)
  have e : reply x n = x n := by
    rw [reply,forecast h hn]; cases x n <;> simp
  unfold cell trace
  rw [e]
  exact (replay_bound _ _).trans (div_le_div_of_nonneg_right
    (pow_le_pow_of_le_one (by norm_num) (by norm_num) card) (by norm_num))

theorem predictive_sign (h : Cycle x p) {n : ℕ} (hn : 2*p ≤ n) :
    (0 < (cell x n).x ↔ x n = true) ∧ (cell x n).x ≠ 0 := by
  have a := evidence_bound h hn (m := 1) (by omega)
  have b := sq_nonneg (cell x n).y
  cases e : x n <;> rw [e] at a <;> norm_num [risk,targetBit,sign] at a ⊢
  · have neg : (cell x n).x < 0 := by nlinarith [sq_nonneg (cell x n).x]
    exact ⟨neg.le,neg.ne⟩
  · have pos : 0 < (cell x n).x := by nlinarith [sq_nonneg (cell x n).x]
    exact ⟨pos,pos.ne'⟩

theorem vanishing_risk (h : Cycle x p) :
    Tendsto (fun n => risk (targetBit (x n)) (cell x n)) atTop (𝓝 0) := by
  have decay := (tendsto_pow_atTop_nhds_zero_of_lt_one
    (show (0:ℝ) ≤ 5/8 by norm_num) (by norm_num)).div_const 16
  rw [zero_div] at decay
  refine Metric.tendsto_nhds.mpr fun ε pos => ?_
  obtain ⟨m,small⟩ := (decay.eventually (gt_mem_nhds pos)).exists
  refine eventually_atTop.2 ⟨max (2*p) ((m+1)*p),fun n hn => ?_⟩
  rw [Real.dist_eq,sub_zero,abs_of_nonneg (by unfold risk; positivity)]
  exact lt_of_le_of_lt (evidence_bound h (le_of_max_le_left hn) (le_of_max_le_right hn)) small

/-- Replaying a supported outcome advances the oscillator and clamped
capital on the selected cell's own clock. A cold lookup cannot qualify. -/
theorem live_visit (x : Stream) (n : ℕ) {b : Bool} (seen : b ∈ replies x n) :
    let s := cell x n
    let a := targetBit b
    reply x n = b ∧
    (step a s).angle ≥ s.angle + 1/16 ∧
    Observation.capital a (step a s) - Observation.capital a s ≥ 3/16 * risk a s ∧
    ChiralSurvival.chiralStep (skew s) (sample a s) = skew (step a s) := by
  dsimp only
  have ok : safe (cell x n) := (stream_bounds _ _).1
  obtain ⟨i,hi,e⟩ := Finset.mem_image.mp seen
  have gain := ascent ok (target_bound b)
  refine ⟨(faithful hi).trans e,?_,gain.2.trans gain.1.symm.le,plastic_transport _ _⟩
  simp only [step,update,rate]
  linarith [(abs_le.mp ok.1).1]

/-- Compare one shared state with two separate states on opposite
completed outcomes under equal use. This accounts for the new readout's
extra price c explicitly. It does not charge for discovering the split. -/
def benefit (plus minus shared : State) (c : ℝ) :=
  Observation.capital (1/4) plus + Observation.capital (-1/4) minus -
    (Observation.capital (1/4) shared + Observation.capital (-1/4) shared) - c

theorem split_balance {a b s : State} (ha : safe a) (hb : safe b) (hs : safe s) (c : ℝ) :
    benefit a b s c = 1/16 + risk 0 s - (risk (1/4) a + risk (-1/4) b)/2 - c := by
  unfold benefit
  rw [score_identity ha (by norm_num),score_identity hb (by norm_num),
      score_identity hs (by norm_num),score_identity hs (by norm_num)]
  unfold risk; ring

/-- The two learned states beat even the best pooled state once their
residual loss and the new price fit inside the separation gain. -/
theorem affordable (k j : ℕ) {s : State} (hs : safe s) (c : ℝ) :
    1/16 - ((5/8:ℝ)^k+(5/8:ℝ)^j)/32 - c ≤
      benefit (learn (fun _ => sign true) k) (learn (fun _ => sign false) j) s c := by
  rw [split_balance (stream_bounds _ _).1 (stream_bounds _ _).1 hs]
  have a := replay_bound true k
  have b := replay_bound false j
  norm_num [targetBit,sign] at a b ⊢
  linarith [show 0 ≤ risk 0 s by unfold risk; positivity]

/-- At the rotating centers the exact break-even price is 1/16. -/
theorem break_even (a b s c : ℝ) :
    0 < benefit ⟨1/4,0,a⟩ ⟨-1/4,0,b⟩ ⟨0,0,s⟩ c ↔ c < 1/16 := by
  rw [split_balance (by norm_num [safe]) (by norm_num [safe]) (by norm_num [safe])]
  norm_num [risk]

/-- For the original Bessel maintenance law the signed bill also includes
the change in the cost difference on each use, with shared use counted twice. -/
theorem bulk_price (r c : ℝ) (a b s : State) :
    bulk r (1/4) a + bulk r (-1/4) b -
      (bulk r (1/4) s + bulk r (-1/4) s) - c =
      benefit a b s c - (premium r a + premium r b - 2*premium r s) := by
  simp only [bulk_identity,benefit]; ring

/-- Once the partition is stable, a full replay and one incremental
living update are exactly equal on the next visit to this history. -/
theorem return_step (h : Cycle x p) {n : ℕ} (hn : 2*p ≤ n) :
    cell x (n+p) = step (targetBit (x n)) (cell x n) := by
  have no : n-depth x n ∉ hits x n := by simp [hits]
  have curr : reply x n = x n := by rw [reply,forecast h hn]; cases x n <;> simp
  have later : reply x (n+p) = x n := by
    rw [reply,forecast h (by omega),h.lap]; cases x n <;> simp
  unfold cell trace
  rw [later,curr,return_hits h hn,Finset.card_insert_of_notMem no,learn,clipped_sign]

/-- Directed time and score gain at successive returns. Bulk capital
must pay the change in Bessel maintenance relative to quadratic cost. -/
theorem return_balance (h : Cycle x p) {n : ℕ} (hn : 2*p ≤ n) (r : ℝ) :
    let a := targetBit (x n)
    (cell x n).angle + 1/16 ≤ (cell x (n+p)).angle ∧
    3/16 * risk a (cell x n) ≤ Observation.capital a (cell x (n+p)) - Observation.capital a (cell x n) ∧
    bulk r a (cell x (n+p)) - bulk r a (cell x n) =
      internalGain a (cell x n) - (premium r (cell x (n+p))-premium r (cell x n)) := by
  have ok : safe (cell x n) := (stream_bounds _ _).1
  have seen : x n ∈ replies x n := by rw [forecast h hn]; simp
  have live := (live_visit x n seen).2
  dsimp only at live ⊢
  rw [return_step h hn]
  refine ⟨live.1,live.2.1,?_⟩
  simpa using work_balance r ok (target_bound (x n)) (target_bound (x n))

end

open Foundation.Meta

def node_depth_mono : NodeMeta :=
  { decl := ``depth_mono, rung := 0, kind := .proven, root := .mathematics,
    title := "A refuted suffix depth cannot be restored by more data",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_depth_le : NodeMeta :=
  { decl := ``depth_le, rung := 0, kind := .proven, root := .mathematics,
    title := "The shortest compatible history never exceeds the sample length",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_unambiguous : NodeMeta :=
  { decl := ``unambiguous, rung := 0, kind := .proven, root := .mathematics,
    title := "Only one reply can have occurred for the selected history",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_deepen_iff : NodeMeta :=
  { decl := ``deepen_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "An observed contradiction is necessary and sufficient for increasing depth",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_causal : NodeMeta :=
  { decl := ``causal, rung := 0, kind := .proven, root := .mathematics,
    title := "Cues, support and replies are unaffected by the next bit and its future",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_reject : NodeMeta :=
  { decl := ``reject, rung := 0, kind := .proven, root := .mathematics,
    title := "Every false finite order has a finite refutation",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_no_finite_order : NodeMeta :=
  { decl := ``no_finite_order, rung := 0, kind := .proven, root := .mathematics,
    title := "A stream without deterministic finite order forces unbounded search depth",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_stabilize : NodeMeta :=
  { decl := ``stabilize, rung := 0, kind := .proven, root := .mathematics,
    title := "Every finite deterministic order is eventually recovered at its minimum",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_propagate : NodeMeta :=
  { decl := ``propagate, rung := 0, kind := .proven, root := .mathematics,
    title := "Agreement at a sufficient depth determines all subsequent bits",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_two_laps : NodeMeta :=
  { decl := ``two_laps, rung := 0, kind := .proven, root := .mathematics,
    title := "Two periods suffice to recover the minimum order without supplying the period",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_predictive_iff : NodeMeta :=
  { decl := ``predictive_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "Recovered histories agree exactly when all of their future continuations agree",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_exact_count : NodeMeta :=
  { decl := ``exact_count, rung := 0, kind := .proven, root := .mathematics,
    title := "The learned catalogue has exactly as many entries as the least period",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_minimal_machine : NodeMeta :=
  { decl := ``minimal_machine, rung := 0, kind := .proven, root := .mathematics,
    title := "No exact autonomous deterministic predictor on this orbit has fewer states",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_support : NodeMeta :=
  { decl := ``support, rung := 0, kind := .proven, root := .mathematics,
    title := "Each additional full cycle supplies another past example of the current cue",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_forecast : NodeMeta :=
  { decl := ``forecast, rung := 0, kind := .proven, root := .mathematics,
    title := "The causal history forecast is unique and correct after two periods",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_surprise : NodeMeta :=
  { decl := ``surprise, rung := 0, kind := .proven, root := .mathematics,
    title := "A late exception can force the entire observed past into the next depth",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_pulse_witness : NodeMeta :=
  { decl := ``pulse_witness, rung := 0, kind := .proven, root := .mathematics,
    title := "A two-bit suffix distinguishes four futures even with only two immediate answers",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_unbounded_silences : NodeMeta :=
  { decl := ``unbounded_silences, rung := 0, kind := .proven, root := .mathematics,
    title := "Arbitrarily long quiet stretches ending in a pulse rule out bounded exact depth",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_separated : NodeMeta :=
  { decl := ``separated, rung := 0, kind := .proven, root := .mathematics,
    title := "Conflicting examples that retain complete histories separate upon refinement",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_return_hits : NodeMeta :=
  { decl := ``return_hits, rung := 0, kind := .proven, root := .mathematics,
    title := "The returning cue adds exactly the completed example one lap earlier",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_new_entry : NodeMeta :=
  { decl := ``new_entry, rung := 0, kind := .proven, root := .mathematics,
    title := "At fixed depth the catalogue grows precisely on an unseen history",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_any_size : NodeMeta :=
  { decl := ``any_size, rung := 0, kind := .proven, root := .mathematics,
    title := "Every positive finite predictive class count occurs on a binary stream",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_indistinguishable_prefix : NodeMeta :=
  { decl := ``indistinguishable_prefix, rung := 0, kind := .proven, root := .mathematics,
    title := "Two periodic worlds can match any quiet prefix but disagree next and need different state counts",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_cell_causal : NodeMeta :=
  { decl := ``cell_causal, rung := 0, kind := .proven, root := .mathematics,
    title := "The living state selected at prediction time depends only on earlier events",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_register_collision : NodeMeta :=
  { decl := ``register_collision, rung := 0, kind := .proven, root := .mathematics,
    title := "Identical rotating registers can conceal predictive histories with different futures",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_faithful : NodeMeta :=
  { decl := ``faithful, rung := 0, kind := .proven, root := .mathematics,
    title := "Replaying the chosen sign reproduces each matching completed response",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_replay_bound : NodeMeta :=
  { decl := ``replay_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "Repeated visits contract the driven risk around the clipped sign target",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_evidence_bound : NodeMeta :=
  { decl := ``evidence_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "Past cycles give a geometric risk guarantee on the actively selected cell",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_predictive_sign : NodeMeta :=
  { decl := ``predictive_sign, rung := 0, kind := .proven, root := .mathematics,
    title := "The living contrast predicts the next sign after two complete cycles",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_vanishing_risk : NodeMeta :=
  { decl := ``vanishing_risk, rung := 0, kind := .proven, root := .mathematics,
    title := "The rotating readout converges to its clipped target despite changes of active cue",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_live_visit : NodeMeta :=
  { decl := ``live_visit, rung := 0, kind := .proven, root := .rooted,
    title := "A supported local visit advances phase, bounds clamped gain and realizes the signed update",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_split_balance : NodeMeta :=
  { decl := ``split_balance, rung := 0, kind := .proven, root := .rooted,
    title := "The exact separation gain includes residual prediction errors and the new state price",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_affordable : NodeMeta :=
  { decl := ``affordable, rung := 0, kind := .proven, root := .rooted,
    title := "Finite observations give a lower bound on the benefit over a pooled response",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_break_even : NodeMeta :=
  { decl := ``break_even, rung := 0, kind := .proven, root := .rooted,
    title := "The break-even charge for opposite rotating centers with equal use is one sixteenth",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_bulk_price : NodeMeta :=
  { decl := ``bulk_price, rung := 0, kind := .proven, root := .rooted,
    title := "The Bessel cost correction for two separate responses counts the shared state twice",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_return_step : NodeMeta :=
  { decl := ``return_step, rung := 0, kind := .proven, root := .mathematics,
    title := "Replaying the entire recovered history agrees with one incremental update at return",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_return_balance : NodeMeta :=
  { decl := ``return_balance, rung := 0, kind := .proven, root := .rooted,
    title := "Successive visits advance the directed angle with an exact bulk capital balance",
    paper := "DirectedMultiAttractorLearning.lean" }

end Foundation.Rung0.DirectedMultiAttractorLearning.Formation
