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

/-- The direct field at every admissible instant violates mixed-partial symmetry.
The joint error estimate does not turn it into a gradient. -/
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
