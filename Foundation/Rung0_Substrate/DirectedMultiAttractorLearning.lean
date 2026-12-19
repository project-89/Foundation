import Foundation.Rung0_Substrate.ContextReversal
import Foundation.Rung0_Substrate.NonreciprocalFlow
import Foundation.Rung0_Substrate.AnalyticalBasinMLPAndTriadEP

/-!
# Learning while a directed pair keeps turning

A context is supplied by the sign of a triad. Each context has a distinct local state.
One visit supplies the **population** contrast t = P(forward) - P(backward), |t| ≤ 1/4.
This is a mean update, with no theorem about estimating t from a finite trajectory.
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
