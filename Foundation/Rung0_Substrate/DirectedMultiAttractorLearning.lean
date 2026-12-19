import Foundation.Rung0_Substrate.ContextReversal
import Foundation.Rung0_Substrate.NonreciprocalFlow
import Foundation.Rung0_Substrate.SpineCoherenceAscent
import Foundation.Rung0_Substrate.CliffordMotherPrimitive
import Foundation.Rung0_Substrate.AnalyticalBasinMLPAndTriadEP
import Foundation.Rung0_Substrate.SettledLattice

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

Valuation extends the readout across a finite future horizon. A composite
Clifford Mother bond graph carries the discounted multi-step capital, proves
an exact variance-weighted split-value law that resists rare outliers while
valuing delayed distinctions missed by a one-step register, establishes a
strict horizon-collision hierarchy for raw streams, and couples the empirical
surplus through a prescribed phase-gap map into a living Bessel CLR gate bond
(`Spine.clr`) that ignites above price, dissolves below price, reverses
without reset, and is contrasted with a frozen-bond control. It does not
derive the multi-horizon comparator or surplus-to-gap map from unforced
oscillator dynamics.

Autonomy addresses three separate structural fronts while preserving explicit
boundaries:
1. Causal statistical context-tree scoring directly from a single raw binary
   stream (`splitScore`) evaluated at a supplied suffix and depth: on a
   zero-density noisy perturbation of a 50-bit cycle whose one- and two-bit
   transitions match an order-1 law (`±1/5`, unclipped at depths 0–1),
   exact-consistency `Formation.depth` diverges while shallow `splitScore`
   produces an eventual depth-1 greedy stopping pattern (deeper 3-bit structure
   remains at depth 2 with limiting score `3/100`); horizon-2 lookahead breaks
   the myopic depth-0 trap on `pulse`; and a balanced 12-bit parity cycle
   (`xor12`) defeats eventual positive-price root splitting at horizons `H = 1`
   and `H = 2`.
2. Driven phase-gap acquisition via `Spine.canonPhaseFlow` (`A_φ`, discrete
   Adler locking at fixed `Kφ`) couples one-way into the living Bessel CLR bond
   (`Spine.clr`, `A_K`) evaluated at the live angle `θ` (without `arccos` in
   the bond law), accompanied by phase-slip (`Δω > 2 Kφ`) and anti-aligned
   fixed-point controls. The surplus-to-detuning map `dynDetune` remains an
   explicit frequency transducer, and bond strength does not feed back into `Kφ`.
3. Shared-cost `Spine.clr` competitive budget mediation
   (`λ_shared = lam₀ + μ ∑_e k_e`) drives weaker individually profitable rivals
   to zero while the top candidate persists inside `[compWinFloor, compCap]`
   and reverses dominance without reset whenever convergent nonnegative cosines
   satisfy the explicit Bessel curvature margin `c e < c eStar * (1 - compCap^2 / 4)`
   from positive seeds within `compCap`; inside that curvature band, exact
   strict-ranking coexistence is proved (`comp_near_tie_coexistence`), alongside
   abundant-budget (`μ = 0`) coexistence and frozen controls. The physical
   witnesses consume supplied candidate-indexed observation banks rather than
   `splitScore`.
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

private theorem fits_mono {x : Stream} {n d e : ℕ} (hde : d ≤ e) (hf : Fits x n d) :
    Fits x n e := by
  intro i hi j hj eq
  have hi' := Finset.mem_range.mp hi
  have hj' := Finset.mem_range.mp hj
  have w : word x d (i + (e - d)) = word x d (j + (e - d)) := by
    funext k
    simpa [word, Nat.add_assoc] using congrFun eq ⟨e - d + k.val, by omega⟩
  have res := hf (i + (e - d)) (Finset.mem_range.mpr (by omega))
    (j + (e - d)) (Finset.mem_range.mpr (by omega)) w
  rwa [Nat.add_assoc, Nat.add_assoc, Nat.sub_add_cancel hde] at res

/-- **Catalogue cardinality is always monotone.** Even when a contradiction forces
rebuilding the catalogue at a deeper window `e > d`, every prior completed `d`-word
appears strictly before the newest `(e - 1)`-window and therefore prefixes a completed
`e`-word. (Formalizes the monotonicity argument raised during scientific review.) -/
theorem count_mono (x : Stream) : Monotone (count x) := by
  apply monotone_nat_of_le_succ
  intro n
  have hde : depth x n ≤ depth x (n + 1) := depth_mono x (Nat.le_succ n)
  rcases eq_or_lt_of_le hde with heq | hlt
  · rw [new_entry heq.symm]
    split <;> omega
  · set d := depth x n
    set e := depth x (n + 1)
    have he_le : e ≤ n + 1 := depth_le x (n + 1)
    have hfit_prev : Fits x n (e - 1) := fits_mono (by omega) (fit x n)
    have hnot_next : ¬ Fits x (n + 1) (e - 1) := fun hf =>
      (not_le.mpr (show e - 1 < e by omega)) (least hf)
    unfold Fits at hnot_next
    push Not at hnot_next
    obtain ⟨i, hi, j, hj, hwij, hne⟩ := hnot_next
    have hi' := Finset.mem_range.mp hi
    have hj' := Finset.mem_range.mp hj
    set J := n + 1 - e
    have hJ : J = n - (e - 1) := by omega
    have hmatch : ∃ m < J, word x (e - 1) m = word x (e - 1) J := by
      by_cases hiJ : i < J
      · by_cases hjJ : j < J
        · exfalso
          exact hne (hfit_prev i (Finset.mem_range.mpr (by omega))
            j (Finset.mem_range.mpr (by omega)) hwij)
        · have hj_eq : j = J := by omega
          exact ⟨i, hiJ, hj_eq ▸ hwij⟩
      · have hi_eq : i = J := by omega
        have hjJ : j < J := by
          by_contra hge
          have hj_eq : j = J := by omega
          exact hne (by rw [hi_eq, hj_eq])
        exact ⟨j, hjJ, hi_eq ▸ hwij.symm⟩
    obtain ⟨m, hmJ, hwm⟩ := hmatch
    have hshift : ∀ a, a < n - d → ∃ b < J, word x d b = word x d a := by
      intro a
      induction a using Nat.strong_induction_on with
      | h a ih =>
        intro ha
        by_cases haJ : a < J
        · exact ⟨a, haJ, rfl⟩
        · let a' := a - (J - m)
          have ha'_lt : a' < a := by unfold a'; omega
          have hweq : word x d a' = word x d a := by
            funext k
            have hk : a - J + k.val < e - 1 := by omega
            have hbit := congrFun hwm ⟨a - J + k.val, hk⟩
            simp only [word] at hbit ⊢
            have hL : m + (a - J + k.val) = a' + k.val := by unfold a'; omega
            have hR : J + (a - J + k.val) = a + k.val := by omega
            rwa [hL, hR] at hbit
          obtain ⟨b, hbJ, hwb⟩ := ih a' ha'_lt (by omega)
          exact ⟨b, hbJ, hwb.trans hweq⟩
    let proj : (Fin e → Bool) → (Fin d → Bool) := fun w k => w ⟨k.val, by omega⟩
    let oldBook := (Finset.range (n - d)).image (word x d)
    let newBook := (Finset.range (n + 1 - e)).image (word x e)
    have hsub : oldBook ⊆ newBook.image proj := by
      intro w hw
      obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hw
      obtain ⟨b, hbJ, hwb⟩ := hshift a (Finset.mem_range.mp ha)
      refine Finset.mem_image.mpr ⟨word x e b,
        Finset.mem_image.mpr ⟨b, Finset.mem_range.mpr hbJ, rfl⟩, ?_⟩
      funext k
      exact congrFun hwb k
    exact (Finset.card_le_card hsub).trans Finset.card_image_le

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

def node_count_mono : NodeMeta :=
  { decl := ``count_mono, rung := 0, kind := .proven, root := .mathematics,
    title := "The learned predictive history catalogue size is monotone even across depth increases",
    paper := "DirectedMultiAttractorLearning.lean" }

end Foundation.Rung0.DirectedMultiAttractorLearning.Formation

namespace Foundation.Rung0.DirectedMultiAttractorLearning.Valuation
open Filter Topology MeasureTheory ProbabilityTheory
open Observation Formation CliffordMotherPrimitive JointCoherenceAscent SpineCoherenceAscent
noncomputable section

/-! ## Multi-horizon living banks on a composite Clifford Mother bond graph

A horizon-`H` bank holds one live directed pair `State` per future lag `h : Fin H`.
For nonnegative horizon weights `γ : Fin H → ℝ`, a single composite `BondGraph (3*H) (2*H)`
places three oscillators and two nonnegative bonds per lag (strictly positive when
`γ h > 0` and `S` is safe). Its Clifford Mother energy equals
the `γ`-weighted sum of the per-horizon readout energies. At unit weights `γ ≡ 1`, its
exact `JointCoherenceAscent.freeCapital` equals the summed bulk CLR capital; for general
`γ`, the weighted per-horizon bulk capital retains the nonlinear Bessel maintenance
premiums explicitly. -/

abbrev HorizonBank (H : ℕ) := Fin H → State
abbrev Profile (H : ℕ) := Fin H → ℝ

def bankSafe {H : ℕ} (S : HorizonBank H) : Prop := ∀ h, safe (S h)
def bankAdmissible {H : ℕ} (a : Profile H) : Prop := ∀ h, |a h| ≤ 1 / 4
def bankStep {H : ℕ} (a : Profile H) (S : HorizonBank H) : HorizonBank H :=
  fun h => step (a h) (S h)

def bankGraph (H : ℕ) : BondGraph (3 * H) (2 * H) where
  src e := ⟨3 * (e.val / 2) + (e.val % 2 + 1), by omega⟩
  dst e := ⟨3 * (e.val / 2), by omega⟩

def bankWeights {H : ℕ} (γ : Fin H → ℝ) (S : HorizonBank H) : Fin (2 * H) → NNReal :=
  fun e =>
    let h : Fin H := ⟨e.val / 2, by omega⟩
    Real.toNNReal (γ h * if e.val % 2 = 0 then 1 + (S h).x else 1 + (S h).y)

def bankPhases {H : ℕ} (a : Profile H) (S : HorizonBank H) : EuclideanSpace ℝ (Fin (3 * H)) :=
  WithLp.toLp 2 fun i =>
    let h : Fin H := ⟨i.val / 3, by omega⟩
    if i.val % 3 = 0 then (S h).angle
    else if i.val % 3 = 1 then (S h).angle + Real.arccos (a h)
    else (S h).angle + Real.pi / 2

def bankField {H : ℕ} (γ : Fin H → ℝ) (a : Profile H) (S : HorizonBank H) : ℝ :=
  cliffordMotherEnergy traceCl02 (Spine.Kr (bondCoupling (bankGraph H) (bankWeights γ S)))
    (fun _ _ => 1)
    (fun i => complexToCl02 (Complex.exp (((bankPhases a S i : ℝ) : ℂ) * Complex.I)))

def bankCapital {H : ℕ} (γ : Fin H → ℝ) (a : Profile H) (S : HorizonBank H) : ℝ :=
  ∑ h : Fin H, γ h * Observation.capital (a h) (S h)

def bankBulk {H : ℕ} (γ : Fin H → ℝ) (r : ℝ) (a : Profile H) (S : HorizonBank H) : ℝ :=
  ∑ h : Fin H, γ h * Observation.bulk r (a h) (S h)

/-- Single composite Clifford Mother alignment equals unit-amplitude spine energy. -/
theorem bank_field_on_spine {H : ℕ} (γ : Fin H → ℝ) (a : Profile H) (S : HorizonBank H) :
    bankField γ a S =
      Spine.energy (bondCoupling (bankGraph H) (bankWeights γ S))
        (Spine.unitState (fun i => bankPhases a S i)) := by
  rw [bankField, cliffordMotherEnergy_cl02_eq_kuramoto, Spine.energy_unit_eq_kuramoto]

private def pairEquiv (H : ℕ) : Fin H × Fin 2 ≃ Fin (2 * H) where
  toFun p := ⟨2 * p.1.val + p.2.val, by omega⟩
  invFun e := (⟨e.val / 2, by omega⟩, ⟨e.val % 2, by omega⟩)
  left_inv p := by
    rcases p with ⟨⟨h, hh⟩, ⟨b, hb⟩⟩
    ext <;> dsimp <;> omega
  right_inv e := by
    rcases e with ⟨k, hk⟩
    ext; dsimp; omega

private lemma bankDiff_even {H : ℕ} (a : Profile H) (S : HorizonBank H) (h : Fin H) :
    bondDiff (bankGraph H) (fun i => bankPhases a S i) (pairEquiv H (h, 0)) =
      Real.arccos (a h) := by
  have h1 : (3 * h.val + 1) / 3 = h.val := by omega
  have h2 : (3 * h.val + 1) % 3 = 1 := by omega
  have h3 : (3 * h.val) / 3 = h.val := by omega
  have h4 : (3 * h.val) % 3 = 0 := by omega
  have h5 : (2 * h.val) / 2 = h.val := by omega
  have h6 : (2 * h.val) % 2 = 0 := by omega
  simp [bondDiff, bankGraph, bankPhases, pairEquiv, h1, h2, h3, h4, h5, h6]

private lemma bankDiff_odd {H : ℕ} (a : Profile H) (S : HorizonBank H) (h : Fin H) :
    bondDiff (bankGraph H) (fun i => bankPhases a S i) (pairEquiv H (h, 1)) =
      Real.pi / 2 := by
  have h1 : (3 * h.val + 2) / 3 = h.val := by omega
  have h2 : (3 * h.val + 2) % 3 = 2 := by omega
  have h3 : (3 * h.val) / 3 = h.val := by omega
  have h4 : (3 * h.val) % 3 = 0 := by omega
  have h5 : (2 * h.val + 1) / 2 = h.val := by omega
  have h6 : (2 * h.val + 1) % 2 = 1 := by omega
  simp [bondDiff, bankGraph, bankPhases, pairEquiv, h1, h2, h3, h4, h5, h6]

/-- The composite Clifford Mother energy decomposes into the `γ`-weighted sum of
per-horizon alignment fields. -/
theorem bank_field_value {H : ℕ} {γ : Fin H → ℝ} (hγ : ∀ h, 0 ≤ γ h)
    {a : Profile H} (ha : bankAdmissible a) {S : HorizonBank H} (hS : bankSafe S) :
    bankField γ a S = ∑ h : Fin H, γ h * Observation.field (a h) (S h) ∧
    bankField γ a S = -∑ h : Fin H, γ h * (1 + (S h).x) * a h := by
  have hval : bankField γ a S = -∑ h : Fin H, γ h * (1 + (S h).x) * a h := by
    rw [bank_field_on_spine, energy_unit_eq_bondEnergy, JointCoherenceAscent.energy]
    congr 1
    rw [← Equiv.sum_comp (pairEquiv H), Fintype.sum_prod_type]
    refine Finset.sum_congr rfl fun h _ => ?_
    rw [Fin.sum_univ_two, bankDiff_even, bankDiff_odd, Real.cos_pi_div_two, mul_zero, add_zero]
    have hx : 0 ≤ 1 + (S h).x := by linarith [(abs_le.mp (hS h).1).1]
    have ca : Real.cos (Real.arccos (a h)) = a h :=
      Real.cos_arccos (by linarith [(abs_le.mp (ha h)).1]) (by linarith [(abs_le.mp (ha h)).2])
    have hdiv : (2 * h.val) / 2 = h.val := by omega
    have hmod : (2 * h.val) % 2 = 0 := by omega
    simp only [bankWeights, pairEquiv, Equiv.coe_fn_mk, Fin.val_zero, add_zero, hdiv, hmod,
      ↓reduceIte, ca]
    rw [Real.coe_toNNReal _ (mul_nonneg (hγ h) hx)]
  refine ⟨?_, hval⟩
  rw [hval, ← Finset.sum_neg_distrib]
  refine Finset.sum_congr rfl fun h _ => ?_
  have hx : 0 ≤ 1 + (S h).x := by linarith [(abs_le.mp (hS h).1).1]
  rw [Observation.field_value hx (ha h)]
  ring

/-- Multi-horizon quadratic capital equals minus the composite spine energy less
weighted quadratic maintenance, and equals the discounted field ceiling less half
the discounted risk. -/
theorem bank_capital_identity {H : ℕ} {γ : Fin H → ℝ} (hγ : ∀ h, 0 ≤ γ h)
    {a : Profile H} (ha : bankAdmissible a) {S : HorizonBank H} (hS : bankSafe S) :
    bankCapital γ a S =
      -Spine.energy (bondCoupling (bankGraph H) (bankWeights γ S))
        (Spine.unitState (fun i => bankPhases a S i)) -
        ∑ h : Fin H, γ h * Observation.maintenance (S h) ∧
    bankCapital γ a S =
      ∑ h : Fin H, γ h * (a h + (a h) ^ 2 / 2 - risk (a h) (S h) / 2) := by
  constructor
  · rw [← bank_field_on_spine, (bank_field_value hγ ha hS).1]
    unfold bankCapital
    rw [← Finset.sum_neg_distrib, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun h _ => ?_
    rw [Observation.capital, Observation.field_on_spine]
    ring
  · unfold bankCapital
    refine Finset.sum_congr rfl fun h _ => ?_
    rw [Observation.score_identity (hS h) (ha h)]

/-- At unit horizon weights `γ ≡ 1`, the composite graph's actual bulk CLR free
capital (`JointCoherenceAscent.freeCapital`) equals `bankBulk` identically. -/
theorem bank_bulk_eq_freeCapital_unit {H : ℕ} (r : ℝ) (a : Profile H) (S : HorizonBank H) :
    bankBulk (fun _ => 1) r a S =
      freeCapital (bankGraph H) r (fun i => bankPhases a S i)
        (fun e => (bankWeights (fun _ => 1) S e : ℝ)) := by
  rw [freeCapital_eq_spine, energy_unit_eq_bondEnergy, JointCoherenceAscent.energy]
  unfold bankBulk
  have h1 : ∀ h : Fin H, (1 : ℝ) * Observation.bulk r (a h) (S h) =
      (Observation.weights (S h) 0 : ℝ) * Real.cos (Real.arccos (a h)) -
        (clrCost r (Observation.weights (S h) 0) + clrCost r (Observation.weights (S h) 1)) := by
    intro h
    rw [one_mul, Observation.bulk, freeCapital_eq_spine, energy_unit_eq_bondEnergy,
      JointCoherenceAscent.energy]
    simp [Fin.sum_univ_two, bondDiff, Observation.graph, Observation.phases]
  simp_rw [h1]
  rw [neg_neg, ← Equiv.sum_comp (pairEquiv H), ← Equiv.sum_comp (pairEquiv H),
    Fintype.sum_prod_type, Fintype.sum_prod_type, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun h _ => ?_
  rw [Fin.sum_univ_two, Fin.sum_univ_two, bankDiff_even, bankDiff_odd, Real.cos_pi_div_two,
    mul_zero, add_zero]
  have hdiv0 : (2 * h.val) / 2 = h.val := by omega
  have hmod0 : (2 * h.val) % 2 = 0 := by omega
  have hdiv1 : (2 * h.val + 1) / 2 = h.val := by omega
  have hmod1 : (2 * h.val + 1) % 2 = 1 := by omega
  simp [bankWeights, Observation.weights, pairEquiv, hdiv0, hmod0, hdiv1, hmod1]

/-- Simultaneous update across all horizons keeps every directed pair turning,
executes every chiral plastic bond step, and recovers at least 3/16 of the
discounted prediction risk in clamped quadratic capital. -/
theorem bank_ascent {H : ℕ} {γ : Fin H → ℝ} (hγ : ∀ h, 0 ≤ γ h)
    {a : Profile H} (ha : bankAdmissible a) {S : HorizonBank H} (hS : bankSafe S) :
    bankSafe (bankStep a S) ∧
    (∀ h, (S h).angle + 1 / 16 ≤ (bankStep a S h).angle ∧
      ChiralSurvival.chiralStep (skew (S h)) (sample (a h) (S h)) = skew (bankStep a S h)) ∧
    bankCapital γ a (bankStep a S) - bankCapital γ a S =
      ∑ h : Fin H, γ h * internalGain (a h) (S h) ∧
    3 / 16 * (∑ h : Fin H, γ h * risk (a h) (S h)) ≤
      bankCapital γ a (bankStep a S) - bankCapital γ a S := by
  have hs' : bankSafe (bankStep a S) := fun h => safe_step (hS h) (ha h)
  have hdiff : bankCapital γ a (bankStep a S) - bankCapital γ a S =
      ∑ h : Fin H, γ h * internalGain (a h) (S h) := by
    unfold bankCapital
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun h _ => ?_
    simp only [bankStep]
    rw [← mul_sub, (Observation.ascent (hS h) (ha h)).1]
  refine ⟨hs', fun h => ⟨?_, plastic_transport (S h) (a h)⟩, hdiff, ?_⟩
  · simp only [bankStep, step, update, rate]
    linarith [(abs_le.mp (hS h).1).1]
  · rw [hdiff, Finset.mul_sum]
    refine Finset.sum_le_sum fun h _ => ?_
    have hg := (Observation.ascent (hS h) (ha h)).2
    have hm := mul_le_mul_of_nonneg_left hg (hγ h)
    linarith

/-- Moving-target multi-horizon bulk balance separates signed observation work,
internal ascent, and weighted Bessel maintenance changes across all horizons. -/
theorem bank_work_balance {H : ℕ} (γ : Fin H → ℝ) (r : ℝ) {S : HorizonBank H} (hS : bankSafe S)
    {a b : Profile H} (ha : bankAdmissible a) (hb : bankAdmissible b) :
    bankBulk γ r b (bankStep b S) - bankBulk γ r a S =
      ∑ h : Fin H, γ h * ((1 + (S h).x) * (b h - a h) + internalGain (b h) (S h) -
        (premium r (step (b h) (S h)) - premium r (S h))) := by
  unfold bankBulk
  rw [← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun h _ => ?_
  simp only [bankStep]
  rw [← mul_sub, Observation.work_balance r (hS h) (ha h) (hb h)]

/-! ## Exact multi-horizon split-value law and outlier tradeoff -/

/-- Pooled weighted profile for two memories with weights `p, q`. -/
def pooled {H : ℕ} (p q : ℝ) (tu tv : Profile H) : Profile H :=
  fun h => (p * tu h + q * tv h) / (p + q)

/-- Exact discounted multi-horizon separation value (harmonic visit weight times
half the discounted squared future divergence). -/
def sepVal {H : ℕ} (γ : Fin H → ℝ) (p q : ℝ) (tu tv : Profile H) : ℝ :=
  (p * q) / (2 * (p + q)) * ∑ h : Fin H, γ h * (tu h - tv h) ^ 2

/-- Net discounted multi-horizon quadratic capital gained by maintaining two separate
banks `Su, Sv` rather than one shared bank `Ss`, minus explicit slot price `c`. -/
def splitBenefit {H : ℕ} (γ : Fin H → ℝ) (p q : ℝ) (tu tv : Profile H)
    (Su Sv Ss : HorizonBank H) (c : ℝ) : ℝ :=
  (p * bankCapital γ tu Su + q * bankCapital γ tv Sv) -
    (p * bankCapital γ tu Ss + q * bankCapital γ tv Ss) - c

/-- Weighted bulk CLR split benefit retaining the nonlinear Bessel maintenance terms. -/
def bulkSplitBenefit {H : ℕ} (γ : Fin H → ℝ) (r p q : ℝ) (tu tv : Profile H)
    (Su Sv Ss : HorizonBank H) (c : ℝ) : ℝ :=
  (p * bankBulk γ r tu Su + q * bankBulk γ r tv Sv) -
    (p * bankBulk γ r tu Ss + q * bankBulk γ r tv Ss) - c

/-- **Exact multi-horizon split-value law.** For arbitrary positive visit weights
`p, q`, admissible profiles `tu, tv`, safe banks `Su, Sv, Ss`, and price `c`,
the net split benefit equals `sepVal` plus pooled tracking error minus separate
residual risk minus `c`. -/
theorem split_value_identity {H : ℕ} (γ : Fin H → ℝ) {p q : ℝ} (hpq : p + q ≠ 0)
    {tu tv : Profile H} (htu : bankAdmissible tu) (htv : bankAdmissible tv)
    {Su Sv Ss : HorizonBank H} (hSu : bankSafe Su) (hSv : bankSafe Sv) (hSs : bankSafe Ss)
    (c : ℝ) :
    splitBenefit γ p q tu tv Su Sv Ss c =
      sepVal γ p q tu tv +
        (p + q) / 2 * (∑ h : Fin H, γ h * risk (pooled p q tu tv h) (Ss h)) -
        1 / 2 * (∑ h : Fin H, γ h * (p * risk (tu h) (Su h) + q * risk (tv h) (Sv h))) - c := by
  have h1 : splitBenefit γ p q tu tv Su Sv Ss c + c =
      ∑ h : Fin H, γ h * ((p * risk (tu h) (Ss h) + q * risk (tv h) (Ss h)) -
        (p * risk (tu h) (Su h) + q * risk (tv h) (Sv h))) / 2 := by
    unfold splitBenefit bankCapital
    rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum, Finset.mul_sum,
      ← Finset.sum_add_distrib, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
    have hc : ∀ X : ℝ, X - c + c = X := fun X => sub_add_cancel X c
    rw [hc]
    refine Finset.sum_congr rfl fun h _ => ?_
    rw [Observation.score_identity (hSu h) (htu h),
      Observation.score_identity (hSv h) (htv h),
      Observation.score_identity (hSs h) (htu h),
      Observation.score_identity (hSs h) (htv h)]
    ring
  have h2 : ∀ h : Fin H,
      p * risk (tu h) (Ss h) + q * risk (tv h) (Ss h) =
        (p + q) * risk (pooled p q tu tv h) (Ss h) +
          (p * q) / (p + q) * (tu h - tv h) ^ 2 := by
    intro h
    unfold risk pooled
    field_simp [hpq]
    ring
  have h3 : (∑ h : Fin H, γ h * ((p * risk (tu h) (Ss h) + q * risk (tv h) (Ss h)) -
        (p * risk (tu h) (Su h) + q * risk (tv h) (Sv h))) / 2) =
      sepVal γ p q tu tv +
        (p + q) / 2 * (∑ h : Fin H, γ h * risk (pooled p q tu tv h) (Ss h)) -
        1 / 2 * (∑ h : Fin H, γ h * (p * risk (tu h) (Su h) + q * risk (tv h) (Sv h))) := by
    unfold sepVal
    rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib,
      ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun h _ => ?_
    rw [h2 h]
    field_simp [hpq]
    ring
  linarith

/-- Rotating-center bank at profile `a` with arbitrary angles `θ`. -/
def centerBank {H : ℕ} (a : Profile H) (θ : Fin H → ℝ) : HorizonBank H :=
  fun h => ⟨a h, 0, θ h⟩

private lemma centerBank_safe {H : ℕ} {a : Profile H} (ha : bankAdmissible a)
    (θ : Fin H → ℝ) : bankSafe (centerBank a θ) := by
  intro h
  have := abs_le.mp (ha h)
  constructor
  · rw [centerBank, abs_le]; constructor <;> linarith
  · norm_num [centerBank]

private lemma pooled_admissible {H : ℕ} {p q : ℝ} (hp : 0 < p) (hq : 0 < q)
    {tu tv : Profile H} (htu : bankAdmissible tu) (htv : bankAdmissible tv) :
    bankAdmissible (pooled p q tu tv) := by
  intro h
  have h1 := abs_le.mp (htu h)
  have h2 := abs_le.mp (htv h)
  have hpq : 0 < p + q := by linarith
  rw [pooled, abs_le]
  constructor
  · rw [le_div_iff₀ hpq]; nlinarith
  · rw [div_le_iff₀ hpq]; nlinarith

/-- At the rotating centers, keeping two memories separate strictly beats merging
them if and only if the slot price is strictly below `sepVal`. -/
theorem split_break_even {H : ℕ} (γ : Fin H → ℝ) {p q : ℝ} (hp : 0 < p) (hq : 0 < q)
    {tu tv : Profile H} (htu : bankAdmissible tu) (htv : bankAdmissible tv)
    (θu θv θs : Fin H → ℝ) (c : ℝ) :
    (0 < splitBenefit γ p q tu tv (centerBank tu θu) (centerBank tv θv)
        (centerBank (pooled p q tu tv) θs) c ↔ c < sepVal γ p q tu tv) ∧
    (splitBenefit γ p q tu tv (centerBank tu θu) (centerBank tv θv)
        (centerBank (pooled p q tu tv) θs) c < 0 ↔ sepVal γ p q tu tv < c) := by
  have hpool := pooled_admissible hp hq htu htv
  have hid := split_value_identity γ (p := p) (q := q) (by linarith) htu htv
    (centerBank_safe htu θu) (centerBank_safe htv θv) (centerBank_safe hpool θs) c
  have hz : ∀ (a : Profile H) (θ : Fin H → ℝ) (h : Fin H), risk (a h) (centerBank a θ h) = 0 := by
    intro a θ h; simp [risk, centerBank]
  simp only [hz, mul_zero, add_zero, Finset.sum_const_zero, sub_zero] at hid
  rw [hid]
  constructor <;> constructor <;> intro h <;> linarith

/-- Exact bulk CLR split benefit retaining the Bessel maintenance premiums. -/
theorem bulk_split_balance {H : ℕ} (γ : Fin H → ℝ) (r p q : ℝ) (tu tv : Profile H)
    (Su Sv Ss : HorizonBank H) (c : ℝ) :
    bulkSplitBenefit γ r p q tu tv Su Sv Ss c =
      splitBenefit γ p q tu tv Su Sv Ss c -
        ∑ h : Fin H, γ h * (p * premium r (Su h) + q * premium r (Sv h) -
          (p + q) * premium r (Ss h)) := by
  unfold bulkSplitBenefit splitBenefit bankBulk bankCapital
  simp_rw [Observation.bulk_identity]
  rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum, Finset.mul_sum,
    Finset.mul_sum, Finset.mul_sum, Finset.mul_sum, Finset.mul_sum]
  have hrew : ∀ (f g : Fin H → ℝ), (∑ h : Fin H, f h) - (∑ h : Fin H, g h) =
      ∑ h : Fin H, (f h - g h) := fun f g => by rw [Finset.sum_sub_distrib]
  have hadd : ∀ (f g : Fin H → ℝ), (∑ h : Fin H, f h) + (∑ h : Fin H, g h) =
      ∑ h : Fin H, (f h + g h) := fun f g => by rw [Finset.sum_add_distrib]
  rw [hadd, hadd, hrew, hadd, hadd, hrew]
  rw [sub_right_comm, hrew]
  congr 1
  refine Finset.sum_congr rfl fun h _ => ?_
  ring

/-- Harmonic-weight cap: no admissible future difference can produce more separation
value than `(min p q / 8) * ∑ γ`. This suppresses rare noisy outliers and exposes
the unweighted quadratic-capital floor below which rare true events cannot pay
for a permanent split. -/
theorem rare_outlier_bound {H : ℕ} {γ : Fin H → ℝ} (hγ : ∀ h, 0 ≤ γ h)
    {p q : ℝ} (hp : 0 < p) (hq : 0 < q)
    {tu tv : Profile H} (htu : bankAdmissible tu) (htv : bankAdmissible tv) :
    sepVal γ p q tu tv ≤ min p q / 8 * ∑ h : Fin H, γ h := by
  have hpq : 0 < p + q := by linarith
  have hharm : p * q / (p + q) ≤ min p q := by
    rw [div_le_iff₀ hpq]
    rcases le_total p q with hle | hle
    · rw [min_eq_left hle]; nlinarith
    · rw [min_eq_right hle]; nlinarith
  have hsq : ∀ h : Fin H, γ h * (tu h - tv h) ^ 2 ≤ γ h * (1 / 4 : ℝ) := by
    intro h
    have h1 := abs_le.mp (htu h)
    have h2 := abs_le.mp (htv h)
    have hd : (tu h - tv h) ^ 2 ≤ 1 / 4 := by nlinarith
    exact mul_le_mul_of_nonneg_left hd (hγ h)
  have hsum : ∑ h : Fin H, γ h * (tu h - tv h) ^ 2 ≤ (1 / 4 : ℝ) * ∑ h : Fin H, γ h := by
    rw [Finset.mul_sum]
    refine Finset.sum_le_sum fun h _ => ?_
    linarith [hsq h]
  have hsum_nn : 0 ≤ ∑ h : Fin H, γ h := Finset.sum_nonneg fun h _ => hγ h
  have hcoef : p * q / (2 * (p + q)) ≤ min p q / 2 := by
    rw [show p * q / (2 * (p + q)) = (p * q / (p + q)) / 2 by field_simp [hpq.ne']]
    linarith
  have hcoef_nn : 0 ≤ p * q / (2 * (p + q)) := by positivity
  unfold sepVal
  calc p * q / (2 * (p + q)) * ∑ h : Fin H, γ h * (tu h - tv h) ^ 2
      ≤ p * q / (2 * (p + q)) * ((1 / 4 : ℝ) * ∑ h : Fin H, γ h) :=
        mul_le_mul_of_nonneg_left hsum hcoef_nn
    _ ≤ (min p q / 2) * ((1 / 4 : ℝ) * ∑ h : Fin H, γ h) :=
        mul_le_mul_of_nonneg_right hcoef (by positivity)
    _ = min p q / 8 * ∑ h : Fin H, γ h := by ring

/-- When the frequency cap lies strictly below `c`, merging strictly beats splitting
for every admissible future difference. -/
theorem outlier_unprofitable {H : ℕ} {γ : Fin H → ℝ} (hγ : ∀ h, 0 ≤ γ h)
    {p q : ℝ} (hp : 0 < p) (hq : 0 < q)
    {tu tv : Profile H} (htu : bankAdmissible tu) (htv : bankAdmissible tv)
    (θu θv θs : Fin H → ℝ) {c : ℝ} (hc : min p q / 8 * ∑ h : Fin H, γ h < c) :
    splitBenefit γ p q tu tv (centerBank tu θu) (centerBank tv θv)
      (centerBank (pooled p q tu tv) θs) c < 0 := by
  exact (split_break_even γ hp hq htu htv θu θv θs c).2.mpr
    (lt_of_le_of_lt (rare_outlier_bound hγ hp hq htu htv) hc)

/-! ## Causal multi-horizon stream formation: breaking `register_collision` and
proving the strict horizon hierarchy -/

/-- Completed earlier matches whose `(h+1)`-step successor lies strictly before `n`. -/
def lagHits (x : Stream) (n h : ℕ) : Finset ℕ :=
  (Finset.range (n - depth x n - h)).filter fun i => word x (depth x n) i = past x n

/-- Chronological sequence of actual signed outcomes at lag `h` from completed matches. -/
def lagSeq (x : Stream) (n h : ℕ) (k : ℕ) : ℝ :=
  let L := (lagHits x n h).sort (· ≤ ·)
  if hk : k < L.length then sign (x (L[k] + depth x n + h)) else 0

/-- Living oscillator state replayed from strictly causal lag-`h` matches. -/
def lagCell (x : Stream) (n h : ℕ) : State :=
  learn (lagSeq x n h) (lagHits x n h).card

/-- Horizon-`H` living register bank for raw binary stream `x` at time `n`. -/
def horizonBank (H : ℕ) (x : Stream) (n : ℕ) : HorizonBank H :=
  fun h => lagCell x n h.val

private lemma learn_congr {z₁ z₂ : ℕ → ℝ} {m : ℕ} (h : ∀ k < m, z₁ k = z₂ k) :
    learn z₁ m = learn z₂ m := by
  induction m with
  | zero => rfl
  | succ m ih =>
    rw [learn, learn, ih (fun k hk => h k (by omega))]
    congr 2
    unfold mean
    congr 1
    refine Finset.sum_congr rfl fun i hi => h i (Finset.mem_range.mp hi)

private lemma trunc_word {x y : Stream} {n d i : ℕ} (h : ∀ k < n, x k = y k)
    (hi : i + d ≤ n) : word x d i = word y d i :=
  funext fun k => h _ (by omega)

/-- Multi-horizon matches and living register banks are strictly causal: changing
bits at or after `n` leaves them unchanged. -/
theorem lagCell_causal {x y : Stream} (n h : ℕ) (hpast : ∀ k < n, x k = y k) :
    lagHits x n h = lagHits y n h ∧ lagCell x n h = lagCell y n h := by
  have hd := (Formation.causal n hpast).1
  have hle := depth_le y n
  have hhits : lagHits x n h = lagHits y n h := by
    unfold lagHits past
    rw [hd, trunc_word hpast (show n - depth y n + depth y n ≤ n by omega)]
    refine Finset.filter_congr fun i hi => ?_
    have := Finset.mem_range.mp hi
    rw [trunc_word hpast (show i + depth y n ≤ n by omega)]
  refine ⟨hhits, ?_⟩
  unfold lagCell
  rw [hhits]
  refine learn_congr fun k hk => ?_
  unfold lagSeq
  rw [hhits, hd]
  have hlen : k < ((lagHits y n h).sort (· ≤ ·)).length := by
    rw [Finset.length_sort]; exact hk
  rw [dif_pos hlen, dif_pos hlen]
  have hmem : ((lagHits y n h).sort (· ≤ ·))[k] ∈ lagHits y n h := by
    rw [← Finset.mem_sort (r := (· ≤ ·))]
    exact List.getElem_mem hlen
  have hrange := Finset.mem_range.mp (Finset.mem_filter.mp hmem).1
  rw [hpast _ (by omega)]

/-- Lag `0` agrees unconditionally with `Formation.cell` on every stream and time `n`. -/
theorem lagCell_zero_eq_cell (x : Stream) (n : ℕ) :
    lagCell x n 0 = Formation.cell x n := by
  have hhits : lagHits x n 0 = hits x n := by
    simp [lagHits, hits]
  unfold lagCell Formation.cell
  rw [hhits]
  refine learn_congr fun k hk => ?_
  unfold lagSeq trace
  rw [hhits]
  have hlen : k < ((hits x n).sort (· ≤ ·)).length := by
    rw [Finset.length_sort]; exact hk
  rw [dif_pos hlen]
  have hmem : ((hits x n).sort (· ≤ ·))[k] ∈ hits x n := by
    rw [← Finset.mem_sort (r := (· ≤ ·))]
    exact List.getElem_mem hlen
  rw [Nat.add_zero, ← Formation.faithful hmem]

private lemma cycle_laps {x : Stream} {p : ℕ} (hc : Cycle x p) (i m : ℕ) :
    x (i + m * p) = x i := by
  induction m with
  | zero => simp
  | succ m ih => rw [Nat.succ_mul, ← Nat.add_assoc, hc.lap, ih]

private lemma cycle_mod_eq_of_word_eq {x : Stream} {p d i j : ℕ} (hc : Cycle x p)
    (ok : Memory x d) (eq : word x d i = word x d j) : i % p = j % p := by
  by_contra hne
  have hi := Nat.mod_lt i hc.pos
  have hj := Nat.mod_lt j hc.pos
  have w_mod : ∀ a, word x d (a % p) = word x d a := fun a => funext fun k => by
    have s := cycle_laps hc (a % p + k.val) (a / p)
    rw [show a % p + k.val + a / p * p = a + k.val by
      rw [Nat.mul_comm (a / p), Nat.add_right_comm, Nat.mod_add_div]] at s
    exact s.symm
  have eq' : word x d (i % p) = word x d (j % p) :=
    (w_mod i).trans (eq.trans (w_mod j).symm)
  rcases lt_or_gt_of_ne hne with hlt | hlt
  · apply hc.primitive (j % p - i % p) (by omega) (by omega)
    intro k
    have same := propagate ok eq' (k + p - i % p)
    rw [show i % p + (k + p - i % p) = k + p by omega,
        show j % p + (k + p - i % p) = k + (j % p - i % p) + p by omega,
        hc.lap, hc.lap] at same
    exact same.symm
  · apply hc.primitive (i % p - j % p) (by omega) (by omega)
    intro k
    have same := propagate ok eq'.symm (k + p - j % p)
    rw [show j % p + (k + p - j % p) = k + p by omega,
        show i % p + (k + p - j % p) = k + (i % p - j % p) + p by omega,
        hc.lap, hc.lap] at same
    exact same.symm

private lemma cycle_word_eq_of_mod_eq {x : Stream} {p d i j : ℕ} (hc : Cycle x p)
    (hmod : i % p = j % p) : word x d i = word x d j := by
  have w_mod : ∀ a, word x d (a % p) = word x d a := fun a => funext fun k => by
    have s := cycle_laps hc (a % p + k.val) (a / p)
    rw [show a % p + k.val + a / p * p = a + k.val by
      rw [Nat.mul_comm (a / p), Nat.add_right_comm, Nat.mod_add_div]] at s
    exact s.symm
  rw [← w_mod i, hmod, w_mod j]

private lemma lagCell_periodic {x : Stream} {p : ℕ} (hc : Cycle x p) {n : ℕ}
    (hn : 2 * p ≤ n) (h : ℕ) :
    lagCell x n h = learn (fun _ => sign (x (n + h))) (lagHits x n h).card := by
  obtain ⟨ok, _⟩ := two_laps hc hn
  have hle := depth_le x n
  unfold lagCell
  refine learn_congr fun k hk => ?_
  unfold lagSeq
  have hlen : k < ((lagHits x n h).sort (· ≤ ·)).length := by
    rw [Finset.length_sort]; exact hk
  rw [dif_pos hlen]
  have hmem : ((lagHits x n h).sort (· ≤ ·))[k] ∈ lagHits x n h := by
    rw [← Finset.mem_sort (r := (· ≤ ·))]
    exact List.getElem_mem hlen
  have hw := (Finset.mem_filter.mp hmem).2
  have hp := propagate ok hw (depth x n + h)
  rw [show n - depth x n + (depth x n + h) = n + h by omega, ← Nat.add_assoc] at hp
  rw [hp]

private lemma lagSupport {x : Stream} {p : ℕ} (hc : Cycle x p) (n h m : ℕ)
    (enough : depth x n + h + m * p ≤ n) :
    m ≤ (lagHits x n h).card := by
  let f := fun k : ℕ => n - depth x n - h - (k + 1) * p + (h % p)
  -- Simpler: use exact shifts backward from `n - depth x n` that land strictly below `n - depth x n - h`
  let q := h / p + 1
  let g := fun k : ℕ => n - depth x n - (h / p + 1 + k) * p
  have hle_d : depth x n ≤ n := depth_le x n
  have hlt_q : h < (h / p + 1) * p := by
    have := Nat.div_add_mod h p
    have := Nat.mod_lt h hc.pos
    nlinarith
  have hq_le : (h / p) * p ≤ h := by
    rw [Nat.mul_comm]; exact Nat.mul_div_le h p
  have bound : ∀ k ∈ Finset.range m, (h / p + 1 + k) * p ≤ n - depth x n := by
    intro k hk
    have hk' := Finset.mem_range.mp hk
    have h1 : (h / p + 1 + k) * p = (h / p) * p + (k + 1) * p := by ring
    have h2 : (k + 1) * p ≤ m * p := Nat.mul_le_mul_right p hk'
    omega
  rw [← Finset.card_range m]
  refine Finset.card_le_card_of_injOn g ?_ ?_
  · intro k hk
    have hb := bound k hk
    have hgt : h < (h / p + 1 + k) * p := by
      have : (h / p + 1) * p ≤ (h / p + 1 + k) * p :=
        Nat.mul_le_mul_right p (by omega)
      omega
    refine Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by unfold g; omega), ?_⟩
    funext j
    have e := cycle_laps hc (g k + j.val) (h / p + 1 + k)
    rw [Nat.add_right_comm, show g k + (h / p + 1 + k) * p = n - depth x n from
      Nat.sub_add_cancel hb] at e
    exact e.symm
  · intro i hi j hj e
    have a := bound i hi
    have b := bound j hj
    unfold g at e
    have eq : (h / p + 1 + i) * p = (h / p + 1 + j) * p := by omega
    have eq2 := Nat.eq_of_mul_eq_mul_right hc.pos eq
    omega

/-- Geometric risk contraction at every future lag `h` after `m+1` cycles plus `h`. -/
theorem lagEvidence_bound {x : Stream} {p : ℕ} (hc : Cycle x p) {n h m : ℕ}
    (hn : 2 * p ≤ n) (hm : (m + 1) * p + h ≤ n) :
    risk (targetBit (x (n + h))) (lagCell x n h) ≤ (5 / 8 : ℝ) ^ m / 16 := by
  have hd := (two_laps hc hn).2 p (by
    intro i j eq; rw [hc.lap, hc.lap]; simpa [word] using congrFun eq ⟨0, hc.pos⟩)
  rw [Nat.add_mul, one_mul] at hm
  have card := lagSupport hc n h m (by omega)
  rw [lagCell_periodic hc hn h]
  exact (replay_bound _ _).trans (div_le_div_of_nonneg_right
    (pow_le_pow_of_le_one (by norm_num) (by norm_num) card) (by norm_num))

/-- At return one period later, replaying all lag-`h` matches agrees identically
with one incremental living update for EVERY lag `h` (even `h ≥ p`). -/
theorem lagReturn_step {x : Stream} {p : ℕ} (hc : Cycle x p) {n h : ℕ}
    (hn : 2 * p + h ≤ n) :
    lagCell x (n + p) h = step (targetBit (x (n + h))) (lagCell x n h) := by
  have hn0 : 2 * p ≤ n := by omega
  have hn1 : 2 * p ≤ n + p := by omega
  obtain ⟨ok, small⟩ := two_laps hc hn0
  obtain ⟨next, mn⟩ := two_laps hc hn1
  have stable : depth x (n + p) = depth x n := le_antisymm (mn _ ok) (small _ next)
  have hd : depth x n ≤ p := small p (by
    intro i j eq; rw [hc.lap, hc.lap]; simpa [word] using congrFun eq ⟨0, hc.pos⟩)
  have hle := depth_le x n
  set j := n - depth x n - (h / p) * p
  have hqp : (h / p) * p ≤ h := by rw [Nat.mul_comm]; exact Nat.mul_div_le h p
  have hlt_q : h < (h / p) * p + p := by
    have := Nat.div_add_mod h p
    have := Nat.mod_lt h hc.pos
    nlinarith
  have hj_eq : j + (h / p) * p = n - depth x n := Nat.sub_add_cancel (by omega)
  have hj_mod : j % p = (n - depth x n) % p := by
    rw [← hj_eq, Nat.add_mul_mod_self_right]
  have hper : word x (depth x n) (n + p - depth x n) = past x n := by
    funext k
    unfold past word
    rw [show n + p - depth x n + k.val = n - depth x n + k.val + p by omega, hc.lap]
  have hhits : lagHits x (n + p) h = insert j (lagHits x n h) := by
    ext i
    simp only [lagHits, Finset.mem_insert, Finset.mem_filter, Finset.mem_range, past]
    rw [stable]
    unfold past at hper
    rw [hper]
    constructor
    · rintro ⟨hi_lt, hw⟩
      by_cases hsmall : i < n - depth x n - h
      · exact Or.inr ⟨hsmall, hw⟩
      · left
        have himod : i % p = j % p :=
          (cycle_mod_eq_of_word_eq hc ok hw).trans hj_mod.symm
        have h1 : n - depth x n - h ≤ i := by omega
        have h2 : i < n + p - depth x n - h := hi_lt
        have h3 : n - depth x n - h ≤ j := by omega
        have h4 : j < n + p - depth x n - h := by omega
        have di := Nat.div_add_mod i p
        have dj := Nat.div_add_mod j p
        have hdiv : i / p = j / p := by
          rcases lt_trichotomy (i / p) (j / p) with hlt | heq | hgt
          · have : p * (i / p) + p ≤ p * (j / p) := by nlinarith
            omega
          · exact heq
          · have : p * (j / p) + p ≤ p * (i / p) := by nlinarith
            omega
        rw [← di, ← dj, hdiv, himod]
    · rintro (rfl | ⟨hi_lt, hw⟩)
      · exact ⟨by omega, cycle_word_eq_of_mod_eq hc hj_mod⟩
      · exact ⟨by omega, hw⟩
  have hnotmem : j ∉ lagHits x n h := by
    simp only [lagHits, Finset.mem_filter, Finset.mem_range, not_and]
    intro hlt; unfold j at hlt; omega
  rw [lagCell_periodic hc hn1 h, lagCell_periodic hc hn0 h, hhits,
    Finset.card_insert_of_notMem hnotmem]
  have hlap : x (n + p + h) = x (n + h) := by
    rw [show n + p + h = n + h + p by omega, hc.lap]
  rw [hlap, learn]
  congr 1
  have avg : mean (fun _ => sign (x (n + h))) ((lagHits x n h).card + 1) = sign (x (n + h)) := by
    simp only [mean, Finset.sum_const, Finset.card_range, nsmul_eq_mul]
    field_simp
  rw [avg]
  cases x (n + h) <;> norm_num [clip, targetBit, sign]

/-- **Resolving Astra's `register_collision` on `pulse = 0011...`.**
At `n = 10` (`00`) and `n = 11` (`01`), lag-0 cells remain identical, whereas lag-1
cells strictly separate with opposite signs. A myopic (`H = 1`) economist values the
split at `0` (rejecting it for every `c > 0`), whereas a 2-horizon economist values it
at `γ 1 / 32 > 0` (preserving the memory whenever `c < γ 1 / 32`). -/
theorem pulse_collision_resolved (γ : Fin 2 → ℝ) (hγ1 : 0 < γ 1) :
    horizonBank 2 pulse 10 0 = horizonBank 2 pulse 11 0 ∧
    0 < (horizonBank 2 pulse 10 1).x ∧ (horizonBank 2 pulse 11 1).x < 0 ∧
    horizonBank 2 pulse 10 ≠ horizonBank 2 pulse 11 ∧
    sepVal (fun _ : Fin 1 => γ 0) (1 / 2) (1 / 2) (fun _ => targetBit true)
      (fun _ => targetBit true) = 0 ∧
    sepVal γ (1 / 2) (1 / 2) ![targetBit true, targetBit true]
      ![targetBit true, targetBit false] = γ 1 / 32 ∧
    0 < γ 1 / 32 ∧
    ∀ c, 0 < c → c < γ 1 / 32 →
      splitBenefit (fun _ : Fin 1 => γ 0) (1 / 2) (1 / 2) (fun _ => targetBit true)
        (fun _ => targetBit true)
        (centerBank (fun _ => targetBit true) 0)
        (centerBank (fun _ => targetBit true) 0)
        (centerBank (pooled (1 / 2) (1 / 2) (fun _ => targetBit true)
          (fun _ => targetBit true)) 0) c < 0 ∧
      0 < splitBenefit γ (1 / 2) (1 / 2) ![targetBit true, targetBit true]
        ![targetBit true, targetBit false]
        (centerBank ![targetBit true, targetBit true] 0)
        (centerBank ![targetBit true, targetBit false] 0)
        (centerBank (pooled (1 / 2) (1 / 2) ![targetBit true, targetBit true]
          ![targetBit true, targetBit false]) 0) c := by
  have hlag0 : horizonBank 2 pulse 10 0 = horizonBank 2 pulse 11 0 := by
    simp only [horizonBank, Fin.val_zero, lagCell_zero_eq_cell]
    exact register_collision.2.2.2.1
  have hcyc : Cycle pulse 4 := by
    refine ⟨by decide, fun i => by simp [pulse], ?_⟩
    intro q hp hq hpulse
    have a := hpulse 0
    have b := hpulse 1
    simp only [pulse, decide_eq_decide] at a b
    omega
  have hb10 := lagEvidence_bound hcyc (n := 10) (h := 1) (m := 1) (by decide) (by decide)
  have hb11 := lagEvidence_bound hcyc (n := 11) (h := 1) (m := 1) (by decide) (by decide)
  have hp10 : pulse (10 + 1) = true := by decide
  have hp11 : pulse (11 + 1) = false := by decide
  rw [hp10] at hb10
  rw [hp11] at hb11
  have hpos10 : 0 < (horizonBank 2 pulse 10 1).x := by
    change 0 < (lagCell pulse 10 1).x
    norm_num [risk, targetBit, sign] at hb10
    nlinarith [sq_nonneg (lagCell pulse 10 1).x, sq_nonneg (lagCell pulse 10 1).y]
  have hneg11 : (horizonBank 2 pulse 11 1).x < 0 := by
    change (lagCell pulse 11 1).x < 0
    norm_num [risk, targetBit, sign] at hb11
    nlinarith [sq_nonneg (lagCell pulse 11 1).x, sq_nonneg (lagCell pulse 11 1).y]
  have hne : horizonBank 2 pulse 10 ≠ horizonBank 2 pulse 11 := by
    intro eq
    have := congrArg (fun B => (B 1).x) eq
    linarith
  have hs1 : sepVal (fun _ : Fin 1 => γ 0) (1 / 2) (1 / 2) (fun _ => targetBit true)
      (fun _ => targetBit true) = 0 := by
    simp [sepVal]
  have hs2 : sepVal γ (1 / 2) (1 / 2) ![targetBit true, targetBit true]
      ![targetBit true, targetBit false] = γ 1 / 32 := by
    simp [sepVal, Fin.sum_univ_two, targetBit, sign]
    ring
  refine ⟨hlag0, hpos10, hneg11, hne, hs1, hs2, by linarith, fun c hc0 hclt => ?_⟩
  have ha1 : bankAdmissible (fun _ : Fin 1 => targetBit true) := fun _ => by
    norm_num [targetBit, sign]
  have ha2u : bankAdmissible (![targetBit true, targetBit true] : Profile 2) := fun i => by
    fin_cases i <;> norm_num [targetBit, sign]
  have ha2v : bankAdmissible (![targetBit true, targetBit false] : Profile 2) := fun i => by
    fin_cases i <;> norm_num [targetBit, sign]
  constructor
  · exact (split_break_even (fun _ : Fin 1 => γ 0) (by norm_num) (by norm_num)
      ha1 ha1 0 0 0 c).2.mpr (by linarith)
  · exact (split_break_even γ (by norm_num) (by norm_num)
      ha2u ha2v 0 0 0 c).1.mpr (by linarith)

private lemma metronome_depth {p : ℕ} (hp : 2 ≤ p) {n : ℕ} (hn : 2 * p ≤ n) :
    depth (metronome p) n = p - 1 := by
  have hc := (any_size (show 0 < p by omega)).1
  obtain ⟨ok, minimal⟩ := two_laps hc hn
  apply le_antisymm
  · apply minimal
    intro i j eq
    have h0 : i % p = 0 ↔ j % p = 0 := by
      have aux : ∀ a, a % p = 0 ↔ ∀ k : Fin (p - 1), metronome p (a + k.val) = false := by
        intro a
        constructor
        · intro ha k
          simp only [metronome, decide_eq_false_iff_not]
          have : (a + k.val) % p = k.val := by
            rw [Nat.add_mod, ha, zero_add, Nat.mod_mod, Nat.mod_eq_of_lt (by omega)]
          omega
        · intro hall
          by_contra hne
          have hlt := Nat.mod_lt a (show 0 < p by omega)
          let k : Fin (p - 1) := ⟨p - 1 - a % p, by omega⟩
          have hk := hall k
          simp only [metronome, decide_eq_false_iff_not] at hk
          have hmod : (a + k.val) % p = p - 1 := by
            rw [Nat.add_mod, Nat.mod_eq_of_lt (show k.val < p by omega)]
            have : a % p + k.val = p - 1 := by dsimp [k]; omega
            rw [this, Nat.mod_eq_of_lt (by omega)]
          exact hk hmod
      rw [aux i, aux j]
      constructor <;> intro hall k
      · have h := congrFun eq k; unfold word at h; exact h.symm.trans (hall k)
      · have h := congrFun eq k; unfold word at h; exact h.trans (hall k)
    have hp1 : (p - 1) % p = p - 1 := Nat.mod_eq_of_lt (by omega)
    have hi : (i + (p - 1)) % p = p - 1 ↔ i % p = 0 := by
      have h1 := Nat.mod_lt i (show 0 < p by omega)
      rw [Nat.add_mod, hp1]
      by_cases hiz : i % p = 0
      · simp [hiz, hp1]
      · have : (i % p + (p - 1)) % p = i % p - 1 := by
          have : i % p + (p - 1) = (i % p - 1) + p := by omega
          rw [this, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)]
        rw [this]
        constructor <;> intro h <;> omega
    have hj : (j + (p - 1)) % p = p - 1 ↔ j % p = 0 := by
      have h1 := Nat.mod_lt j (show 0 < p by omega)
      rw [Nat.add_mod, hp1]
      by_cases hjz : j % p = 0
      · simp [hjz, hp1]
      · have : (j % p + (p - 1)) % p = j % p - 1 := by
          have : j % p + (p - 1) = (j % p - 1) + p := by omega
          rw [this, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)]
        rw [this]
        constructor <;> intro h <;> omega
    simp only [metronome, decide_eq_decide]
    exact hi.trans (h0.trans hj.symm)
  · by_contra! hlt
    set d := depth (metronome p) n
    have hw : word (metronome p) d 0 = word (metronome p) d (p - 1 - d) := by
      funext k
      simp only [word, metronome, decide_eq_decide]
      rw [Nat.mod_eq_of_lt (by omega), Nat.mod_eq_of_lt (by omega)]
      constructor <;> intro h <;> omega
    have heq := ok 0 (p - 1 - d) hw
    have hL : metronome p (0 + d) = false := by
      simp [metronome, Nat.mod_eq_of_lt (show d < p by omega)]; omega
    have hR : metronome p (p - 1 - d + d) = true := by
      rw [Nat.sub_add_cancel (by omega)]
      simp [metronome, Nat.mod_eq_of_lt (show p - 1 < p by omega)]
    rw [hL, hR] at heq
    contradiction

private lemma metronome_lagHits_card {p h r : ℕ} (hp : 3 ≤ p) (hh : h ≤ p - 2)
    (hr : r = 1 ∨ r = 2) :
    (lagHits (metronome p) (3 * p + (r - 1)) h).card = 2 := by
  have hc := (any_size (show 0 < p by omega)).1
  have hn : 2 * p ≤ 3 * p + (r - 1) := by omega
  have hd : depth (metronome p) (3 * p + (r - 1)) = p - 1 := metronome_depth (by omega) hn
  obtain ⟨ok, _⟩ := two_laps hc hn
  have hset : lagHits (metronome p) (3 * p + (r - 1)) h = {r, p + r} := by
    ext i
    simp only [lagHits, Finset.mem_filter, Finset.mem_range, Finset.mem_insert,
      Finset.mem_singleton, past]
    rw [hd]
    have hbase : 3 * p + (r - 1) - (p - 1) = 2 * p + r := by omega
    rw [hbase]
    have hmod_base : (2 * p + r) % p = r := by
      rw [show 2 * p + r = r + 2 * p by omega, Nat.add_mul_mod_self_right,
        Nat.mod_eq_of_lt (by omega)]
    constructor
    · rintro ⟨hilt, hw⟩
      have himod : i % p = r := by
        have hm := cycle_mod_eq_of_word_eq hc (hd ▸ ok) hw
        rw [hmod_base] at hm; exact hm
      have hdiv : i / p = 0 ∨ i / p = 1 := by
        have di := Nat.div_add_mod i p
        have hilt2 : i < 2 * p + r := by omega
        have hlt2 : i / p < 2 := by
          by_contra! hge
          have : 2 * p ≤ p * (i / p) := by nlinarith
          linarith
        exact Nat.le_one_iff_eq_zero_or_eq_one.mp (Nat.lt_succ_iff.mp hlt2)
      have di := Nat.div_add_mod i p
      rcases hdiv with h0 | h1
      · left; nlinarith
      · right; nlinarith
    · rintro (rfl | rfl)
      · refine ⟨by omega, cycle_word_eq_of_mod_eq hc ?_⟩
        rw [hmod_base, Nat.mod_eq_of_lt (by omega)]
      · refine ⟨by omega, cycle_word_eq_of_mod_eq hc ?_⟩
        rw [hmod_base, show p + r = r + 1 * p by omega, Nat.add_mul_mod_self_right,
          Nat.mod_eq_of_lt (by omega)]
  rw [hset, Finset.card_pair (by omega)]

/-- **Strict horizon hierarchy (generalizing `register_collision` to every `H ≥ 1`).**
For every finite horizon `H ≥ 1`, on `metronome (H + 2)` at times `3(H+2)` and
`3(H+2) + 1`, the entire horizon-`H` living register banks collide identically
(all `H` contrasts, lags, and angles agree) and assign zero `H`-horizon separation
value, yet their `(H+1)`-th future bits differ and horizon `H + 1` separates them
with opposite signs. -/
theorem horizon_hierarchy_obstruction {H : ℕ} (hH : 1 ≤ H) (γ : Fin H → ℝ) :
    let p := H + 2
    let x := metronome p
    let n₀ := 3 * p
    let n₁ := 3 * p + 1
    horizonBank H x n₀ = horizonBank H x n₁ ∧
    sepVal γ (1 / 2) (1 / 2) (fun h => targetBit (x (n₀ + h.val)))
      (fun h => targetBit (x (n₁ + h.val))) = 0 ∧
    x (n₀ + H) = false ∧ x (n₁ + H) = true ∧
    (horizonBank (H + 1) x n₀ ⟨H, Nat.lt_succ_self H⟩).x < 0 ∧
    0 < (horizonBank (H + 1) x n₁ ⟨H, Nat.lt_succ_self H⟩).x := by
  dsimp only
  set p := H + 2
  have hc := (any_size (show 0 < p by omega)).1
  have hbit0 : ∀ h < H, metronome p (3 * p + h) = false := by
    intro h hh
    simp only [metronome, decide_eq_false_iff_not]
    rw [show 3 * p + h = h + 3 * p by omega, Nat.add_mul_mod_self_right,
      Nat.mod_eq_of_lt (by omega)]
    omega
  have hbit1 : ∀ h < H, metronome p (3 * p + 1 + h) = false := by
    intro h hh
    simp only [metronome, decide_eq_false_iff_not]
    rw [show 3 * p + 1 + h = (h + 1) + 3 * p by omega, Nat.add_mul_mod_self_right,
      Nat.mod_eq_of_lt (by omega)]
    omega
  have hH0 : metronome p (3 * p + H) = false := by
    simp only [metronome, decide_eq_false_iff_not]
    rw [show 3 * p + H = H + 3 * p by omega, Nat.add_mul_mod_self_right,
      Nat.mod_eq_of_lt (by omega)]
    omega
  have hH1 : metronome p (3 * p + 1 + H) = true := by
    simp only [metronome, decide_eq_true_eq]
    rw [show 3 * p + 1 + H = (H + 1) + 3 * p by omega, Nat.add_mul_mod_self_right,
      Nat.mod_eq_of_lt (by omega)]
    omega
  have hbank : horizonBank H (metronome p) (3 * p) = horizonBank H (metronome p) (3 * p + 1) := by
    funext h
    unfold horizonBank
    rw [lagCell_periodic hc (show 2 * p ≤ 3 * p by omega) h.val,
      lagCell_periodic hc (show 2 * p ≤ 3 * p + 1 by omega) h.val,
      hbit0 h.val h.isLt, hbit1 h.val h.isLt]
    have c0 := metronome_lagHits_card (p := p) (h := h.val) (r := 1) (by omega) (by omega)
      (Or.inl rfl)
    have c1 := metronome_lagHits_card (p := p) (h := h.val) (r := 2) (by omega) (by omega)
      (Or.inr rfl)
    simp only [Nat.sub_self, Nat.add_zero] at c0
    simp only [show 2 - 1 = 1 by decide] at c1
    rw [c0, c1]
  have hsep : sepVal γ (1 / 2) (1 / 2) (fun h => targetBit (metronome p (3 * p + h.val)))
      (fun h => targetBit (metronome p (3 * p + 1 + h.val))) = 0 := by
    unfold sepVal
    have : ∑ h : Fin H, γ h * (targetBit (metronome p (3 * p + h.val)) -
        targetBit (metronome p (3 * p + 1 + h.val))) ^ 2 = 0 := by
      refine Finset.sum_eq_zero fun h _ => ?_
      rw [hbit0 h.val h.isLt, hbit1 h.val h.isLt]; ring
    rw [this, mul_zero]
  have hb0 := lagEvidence_bound hc (n := 3 * p) (h := H) (m := 1) (by omega) (by omega)
  have hb1 := lagEvidence_bound hc (n := 3 * p + 1) (h := H) (m := 1) (by omega) (by omega)
  rw [hH0] at hb0
  rw [hH1] at hb1
  refine ⟨hbank, hsep, hH0, hH1, ?_, ?_⟩
  · change (lagCell (metronome p) (3 * p) H).x < 0
    norm_num [risk, targetBit, sign] at hb0
    nlinarith [sq_nonneg (lagCell (metronome p) (3 * p) H).x,
      sq_nonneg (lagCell (metronome p) (3 * p) H).y]
  · change 0 < (lagCell (metronome p) (3 * p + 1) H).x
    norm_num [risk, targetBit, sign] at hb1
    nlinarith [sq_nonneg (lagCell (metronome p) (3 * p + 1) H).x,
      sq_nonneg (lagCell (metronome p) (3 * p + 1) H).y]

/-! ## Noisy empirical valuation, almost-sure consistency, and reversible splits -/

/-- Empirical frequency of candidate `u` among total visits to `u` and `v`. -/
def empFreq (Nu Nv : ℕ → ℕ) (n : ℕ) : ℝ :=
  (Nu n : ℝ) / ((Nu n : ℝ) + (Nv n : ℝ))

/-- Purely data-driven empirical separation value computed from the living multi-horizon
oscillators and observed visit clocks (no oracle targets or true frequencies). -/
def empVal {H : ℕ} (γ : Fin H → ℝ) (zu zv : Fin H → ℕ → ℝ) (Nu Nv : ℕ → ℕ) (n : ℕ) : ℝ :=
  let ph := empFreq Nu Nv n
  (ph * (1 - ph)) / 2 *
    ∑ h : Fin H, γ h * ((learn (zu h) (Nu n)).x - (learn (zv h) (Nv n)).x) ^ 2

/-- Consistent noisy sample means and converging visit frequencies make the living
empirical separation value converge to the exact multi-horizon `sepVal`. -/
theorem empVal_tendsto {H : ℕ} (γ : Fin H → ℝ)
    {zu zv : Fin H → ℕ → ℝ} {tu tv : Profile H}
    (htu : bankAdmissible tu) (htv : bankAdmissible tv)
    {Nu Nv : ℕ → ℕ} (hNu : Tendsto Nu atTop atTop) (hNv : Tendsto Nv atTop atTop)
    {p : ℝ} (hp : Tendsto (empFreq Nu Nv) atTop (𝓝 p))
    (hzu : ∀ h, Tendsto (mean (zu h)) atTop (𝓝 (tu h)))
    (hzv : ∀ h, Tendsto (mean (zv h)) atTop (𝓝 (tv h))) :
    Tendsto (empVal γ zu zv Nu Nv) atTop (𝓝 (sepVal γ p (1 - p) tu tv)) := by
  have hfreq : Tendsto (fun n => empFreq Nu Nv n * (1 - empFreq Nu Nv n) / 2) atTop
      (𝓝 (p * (1 - p) / 2)) :=
    (hp.mul (tendsto_const_nhds.sub hp)).div_const 2
  have hterm : ∀ h : Fin H,
      Tendsto (fun n => γ h * ((learn (zu h) (Nu n)).x - (learn (zv h) (Nv n)).x) ^ 2)
        atTop (𝓝 (γ h * (tu h - tv h) ^ 2)) := by
    intro h
    have lu := (consistent (htu h) (hzu h)).2.comp hNu
    have lv := (consistent (htv h) (hzv h)).2.comp hNv
    exact ((lu.sub lv).pow 2).const_mul (γ h)
  have hsum := tendsto_finsetSum Finset.univ fun h _ => hterm h
  have hprod := hfreq.mul hsum
  have heq : p * (1 - p) / 2 * ∑ h : Fin H, γ h * (tu h - tv h) ^ 2 =
      sepVal γ p (1 - p) tu tv := by
    unfold sepVal; ring
  rw [heq] at hprod
  exact hprod

/-- Eventual split/merge decision from noisy living oscillators: splits above `c`,
merges below `c`. -/
theorem noisy_split_or_merge {H : ℕ} (γ : Fin H → ℝ)
    {zu zv : Fin H → ℕ → ℝ} {tu tv : Profile H}
    (htu : bankAdmissible tu) (htv : bankAdmissible tv)
    {Nu Nv : ℕ → ℕ} (hNu : Tendsto Nu atTop atTop) (hNv : Tendsto Nv atTop atTop)
    {p : ℝ} (hp : Tendsto (empFreq Nu Nv) atTop (𝓝 p))
    (hzu : ∀ h, Tendsto (mean (zu h)) atTop (𝓝 (tu h)))
    (hzv : ∀ h, Tendsto (mean (zv h)) atTop (𝓝 (tv h))) (c : ℝ) :
    (c < sepVal γ p (1 - p) tu tv → ∀ᶠ n in atTop, c < empVal γ zu zv Nu Nv n) ∧
    (sepVal γ p (1 - p) tu tv < c → ∀ᶠ n in atTop, empVal γ zu zv Nu Nv n < c) := by
  have hlim := empVal_tendsto γ htu htv hNu hNv hp hzu hzv
  exact ⟨fun h => hlim.eventually (lt_mem_nhds h), fun h => hlim.eventually (gt_mem_nhds h)⟩

/-- Pairwise-independent, identically distributed integrable observations within each
`(cue, horizon)` stream suffice for almost-sure convergence of `empVal` and exact
split/merge recovery (arbitrary cross-horizon and cross-cue dependence allowed). -/
theorem almost_sure_valuation {H : ℕ} {Ω : Type} [MeasurableSpace Ω] {μ : Measure Ω}
    [IsProbabilityMeasure μ] (γ : Fin H → ℝ)
    (Xu Xv : Fin H → ℕ → Ω → ℝ) (tu tv : Profile H)
    (htu : bankAdmissible tu) (htv : bankAdmissible tv)
    (Nu Nv : ℕ → ℕ) (hNu : Tendsto Nu atTop atTop) (hNv : Tendsto Nv atTop atTop)
    {p : ℝ} (hp : Tendsto (empFreq Nu Nv) atTop (𝓝 p))
    (intu : ∀ h, Integrable (Xu h 0) μ) (intv : ∀ h, Integrable (Xv h 0) μ)
    (indu : ∀ h, Pairwise fun n m => IndepFun (Xu h n) (Xu h m) μ)
    (indv : ∀ h, Pairwise fun n m => IndepFun (Xv h n) (Xv h m) μ)
    (sameu : ∀ h n, IdentDistrib (Xu h n) (Xu h 0) μ μ)
    (samev : ∀ h n, IdentDistrib (Xv h n) (Xv h 0) μ μ)
    (meanu : ∀ h, (∫ ω, Xu h 0 ω ∂μ) = tu h)
    (meanv : ∀ h, (∫ ω, Xv h 0 ω ∂μ) = tv h) (c : ℝ) :
    ∀ᵐ ω ∂μ,
      let zu := fun h n => Xu h n ω
      let zv := fun h n => Xv h n ω
      Tendsto (empVal γ zu zv Nu Nv) atTop (𝓝 (sepVal γ p (1 - p) tu tv)) ∧
      (c < sepVal γ p (1 - p) tu tv → ∀ᶠ n in atTop, c < empVal γ zu zv Nu Nv n) ∧
      (sepVal γ p (1 - p) tu tv < c → ∀ᶠ n in atTop, empVal γ zu zv Nu Nv n < c) := by
  have hu : ∀ᵐ ω ∂μ, ∀ h, Tendsto (mean (fun n => Xu h n ω)) atTop (𝓝 (tu h)) := by
    rw [ae_all_iff]; intro h; rw [← meanu h]
    exact strong_law_ae_real (Xu h) (intu h) (indu h) (sameu h)
  have hv : ∀ᵐ ω ∂μ, ∀ h, Tendsto (mean (fun n => Xv h n ω)) atTop (𝓝 (tv h)) := by
    rw [ae_all_iff]; intro h; rw [← meanv h]
    exact strong_law_ae_real (Xv h) (intv h) (indv h) (samev h)
  filter_upwards [hu, hv] with ω hωu hωv
  exact ⟨empVal_tendsto γ htu htv hNu hNv hp hωu hωv,
    noisy_split_or_merge γ htu htv hNu hNv hp hωu hωv c⟩

/-- **Reversible split / merge without reset.** After any finite prefix `(ku, kv)`,
if the tail means settle to new admissible profiles `(tu, tv)`, then `empVal`
converges to the new `sepVal` without resetting accumulators or oscillators. -/
theorem reversible_split_merge {H : ℕ} (γ : Fin H → ℝ)
    {zu zv : Fin H → ℕ → ℝ} {tu tv : Profile H}
    (htu : bankAdmissible tu) (htv : bankAdmissible tv)
    {Nu Nv : ℕ → ℕ} (hNu : Tendsto Nu atTop atTop) (hNv : Tendsto Nv atTop atTop)
    {p : ℝ} (hp : Tendsto (empFreq Nu Nv) atTop (𝓝 p)) (ku kv : ℕ)
    (hzu : ∀ h, Tendsto (mean (fun n => zu h (ku + n))) atTop (𝓝 (tu h)))
    (hzv : ∀ h, Tendsto (mean (fun n => zv h (kv + n))) atTop (𝓝 (tv h))) :
    Tendsto (empVal γ zu zv Nu Nv) atTop (𝓝 (sepVal γ p (1 - p) tu tv)) := by
  have hfreq : Tendsto (fun n => empFreq Nu Nv n * (1 - empFreq Nu Nv n) / 2) atTop
      (𝓝 (p * (1 - p) / 2)) :=
    (hp.mul (tendsto_const_nhds.sub hp)).div_const 2
  have hterm : ∀ h : Fin H,
      Tendsto (fun n => γ h * ((learn (zu h) (Nu n)).x - (learn (zv h) (Nv n)).x) ^ 2)
        atTop (𝓝 (γ h * (tu h - tv h) ^ 2)) := by
    intro h
    have lu := (after_switch (htu h) ku (hzu h)).comp hNu
    have lv := (after_switch (htv h) kv (hzv h)).comp hNv
    exact ((lu.sub lv).pow 2).const_mul (γ h)
  have hprod := hfreq.mul (tendsto_finsetSum Finset.univ fun h _ => hterm h)
  have heq : p * (1 - p) / 2 * ∑ h : Fin H, γ h * (tu h - tv h) ^ 2 =
      sepVal γ p (1 - p) tu tv := by
    unfold sepVal; ring
  rw [heq] at hprod
  exact hprod

/-- **Admissible knife-edge boundary.** At exact break-even `sepVal = c` with interior
slack on some positively weighted differing lag (`|tu h₀| < 1/4`), arbitrarily small
admissible profile perturbations flip the discrete threshold test in both directions.
(This is a profile-space sensitivity result; under nonnegative weights, profiles attaining
opposite admissible endpoints `±1/4` on every positively weighted lag already reach the
admissible ceiling and admit only non-increasing admissible perturbations, whereas equal
endpoints such as `(1/4, 1/4)` vs `(-1/4, 1/4)` can still increase separation by moving
inward on a matching lag.) -/
theorem knife_edge_boundary {H : ℕ} {γ : Fin H → ℝ}
    {p q : ℝ} (hp : 0 < p) (hq : 0 < q) {tu tv : Profile H} {c : ℝ}
    (htu : bankAdmissible tu) (heq : sepVal γ p q tu tv = c)
    (hint : ∃ h₀, 0 < γ h₀ ∧ tu h₀ ≠ tv h₀ ∧ |tu h₀| < 1 / 4) {ε : ℝ} (hε : 0 < ε) :
    (∃ tu' : Profile H, bankAdmissible tu' ∧ (∀ h, |tu' h - tu h| ≤ ε) ∧ c < sepVal γ p q tu' tv) ∧
    (∃ tu' : Profile H, bankAdmissible tu' ∧ (∀ h, |tu' h - tu h| ≤ ε) ∧ sepVal γ p q tu' tv < c) := by
  obtain ⟨h₀, hγ₀, hdiff, hslack⟩ := hint
  let s : ℝ := if tu h₀ - tv h₀ > 0 then 1 else -1
  have hs_abs : |s| = 1 := by unfold s; split_ifs <;> norm_num
  have hs_pos : 0 < s * (tu h₀ - tv h₀) := by
    unfold s
    split_ifs with h
    · linarith
    · push Not at h
      have hlt : tu h₀ - tv h₀ < 0 := lt_of_le_of_ne h (sub_ne_zero.mpr hdiff)
      linarith
  have hcoeff : 0 < p * q / (2 * (p + q)) := by positivity
  have hlo : 0 < 1 / 4 - |tu h₀| := by linarith
  set η₁ := min ε (1 / 4 - |tu h₀|)
  have hη₁_pos : 0 < η₁ := lt_min hε hlo
  have hη₁_le_ε : η₁ ≤ ε := min_le_left _ _
  have hη₁_le_sl : η₁ ≤ 1 / 4 - |tu h₀| := min_le_right _ _
  constructor
  · refine ⟨fun h => if h = h₀ then tu h + η₁ * s else tu h, ?_, ?_, ?_⟩
    · intro h; dsimp only; split_ifs with he
      · subst he
        calc |tu h + η₁ * s| ≤ |tu h| + |η₁ * s| := abs_add_le _ _
          _ = |tu h| + η₁ := by rw [abs_mul, hs_abs, abs_of_pos hη₁_pos, mul_one]
          _ ≤ 1 / 4 := by linarith
      · exact htu h
    · intro h; dsimp only; split_ifs
      · simp [abs_mul, hs_abs, abs_of_pos hη₁_pos, hη₁_le_ε]
      · simp [hε.le]
    · rw [← heq]
      unfold sepVal
      refine mul_lt_mul_of_pos_left ?_ hcoeff
      refine Finset.sum_lt_sum (fun h _ => ?_) ⟨h₀, Finset.mem_univ h₀, ?_⟩
      · dsimp only; split_ifs with he
        · subst he
          have : (tu h + η₁ * s - tv h) ^ 2 =
              (tu h - tv h) ^ 2 + 2 * η₁ * (s * (tu h - tv h)) + η₁ ^ 2 * s ^ 2 := by ring
          have hs2 : s ^ 2 = 1 := by unfold s; split_ifs <;> norm_num
          rw [this, hs2]
          nlinarith [mul_pos hη₁_pos hs_pos]
        · exact le_rfl
      · simp only [↓reduceIte]
        have : (tu h₀ + η₁ * s - tv h₀) ^ 2 =
            (tu h₀ - tv h₀) ^ 2 + 2 * η₁ * (s * (tu h₀ - tv h₀)) + η₁ ^ 2 * s ^ 2 := by ring
        have hs2 : s ^ 2 = 1 := by unfold s; split_ifs <;> norm_num
        rw [this, hs2]
        nlinarith [mul_pos hη₁_pos hs_pos]
  · set δ := min η₁ (|tu h₀ - tv h₀| / 2)
    have hδ_pos : 0 < δ := lt_min hη₁_pos (div_pos (abs_pos.mpr (sub_ne_zero.mpr hdiff)) (by norm_num))
    have hδ_le_η₁ : δ ≤ η₁ := min_le_left _ _
    have hδ_le_ε : δ ≤ ε := hδ_le_η₁.trans hη₁_le_ε
    have hδ_le_half : δ ≤ |tu h₀ - tv h₀| / 2 := min_le_right _ _
    have hs_eq : s * (tu h₀ - tv h₀) = |tu h₀ - tv h₀| := by
      unfold s
      split_ifs with h
      · rw [one_mul, abs_of_pos h]
      · push Not at h
        rw [neg_one_mul, abs_of_nonpos h]
    refine ⟨fun h => if h = h₀ then tu h - δ * s else tu h, ?_, ?_, ?_⟩
    · intro h; dsimp only; split_ifs with he
      · subst he
        calc |tu h - δ * s| ≤ |tu h| + |δ * s| := abs_sub _ _
          _ = |tu h| + δ := by rw [abs_mul, hs_abs, abs_of_pos hδ_pos, mul_one]
          _ ≤ 1 / 4 := by linarith
      · exact htu h
    · intro h; dsimp only; split_ifs
      · simp [abs_mul, hs_abs, abs_of_pos hδ_pos, hδ_le_ε]
      · simp [hε.le]
    · rw [← heq]
      unfold sepVal
      refine mul_lt_mul_of_pos_left ?_ hcoeff
      refine Finset.sum_lt_sum (fun h _ => ?_) ⟨h₀, Finset.mem_univ h₀, ?_⟩
      · dsimp only; split_ifs with he
        · subst he
          have : (tu h - δ * s - tv h) ^ 2 =
              (tu h - tv h) ^ 2 - δ * (2 * (s * (tu h - tv h)) - δ * s ^ 2) := by ring
          have hs2 : s ^ 2 = 1 := by unfold s; split_ifs <;> norm_num
          rw [this, hs2, hs_eq]
          have hgap : 0 < 2 * |tu h - tv h| - δ := by linarith
          nlinarith [mul_pos hδ_pos hgap]
        · exact le_rfl
      · simp only [↓reduceIte]
        have : (tu h₀ - δ * s - tv h₀) ^ 2 =
            (tu h₀ - tv h₀) ^ 2 - δ * (2 * (s * (tu h₀ - tv h₀)) - δ * s ^ 2) := by ring
        have hs2 : s ^ 2 = 1 := by unfold s; split_ifs <;> norm_num
        rw [this, hs2, hs_eq]
        have hgap : 0 < 2 * |tu h₀ - tv h₀| - δ := by linarith
        nlinarith [mul_pos hδ_pos hgap]

/-! ## Living Bessel CLR memory-partition gate (`Spine.clr`, `dK/dt ≠ 0`)

Instead of a static boolean switch, couple the empirical separation surplus `v - c`
through the prescribed physical alignment `gateAlign ∈ [0, 1]` (phase gap `arccos(gateAlign)`)
into a genuine `Spine.clr` bond `k_{n+1} = k_n + Spine.clr η r⁻¹ (gateGap r β c v_n) k_n`.
With `r > 4`, `0 < 2η < r`, `β > 0`, and positive seed `k₀ > 0`, the critical alignment
`4/r` lies strictly in `(0, 1)`, producing a sharp bifurcation at `v = c`: supercritical
ignition and persistence above `gateFloor` for `V > c`, geometric dissolution to `0` for
`V < c`, and conditional tail recovery without reset. -/

/-- Physical gate alignment in `[0, 1]` mapped from surplus `v - c`. -/
def gateAlign (r β c v : ℝ) : ℝ := min 1 (max 0 (4 / r + β * (v - c)))

/-- Real phase gap in `[0, π/2]` realizing `gateAlign` as `cos(gateGap)`. -/
def gateGap (r β c v : ℝ) : ℝ := Real.arccos (gateAlign r β c v)

/-- Single explicit Euler step of the living Bessel CLR memory-partition bond. -/
def gateStep (η r β c v k : ℝ) : ℝ :=
  k + Spine.clr η r⁻¹ (gateGap r β c v) k

/-- Iterated trajectory of the living Bessel CLR gate bond driven by surplus sequence `v`. -/
def gateTraj (η r β c : ℝ) (v : ℕ → ℝ) (k₀ : ℝ) : ℕ → ℝ
  | 0 => k₀
  | n + 1 => gateStep η r β c (v n) (gateTraj η r β c v k₀ n)

private lemma gateAlign_bounds (r β c v : ℝ) :
    0 ≤ gateAlign r β c v ∧ gateAlign r β c v ≤ 1 := by
  unfold gateAlign
  exact ⟨le_min (by norm_num) (le_max_left _ _), min_le_left _ _⟩

private lemma cos_gateGap (r β c v : ℝ) :
    Real.cos (gateGap r β c v) = gateAlign r β c v := by
  obtain ⟨h0, h1⟩ := gateAlign_bounds r β c v
  exact Real.cos_arccos (by linarith) h1

/-- **Rooting the memory gate on the Spine.** The gate bond increment IS `Spine.clr`
(`clrDrift`), equals `−∇_k` of the von Mises potential, and for `k > 0` is the exact
mobility-weighted gradient of single-bond free coherence capital. -/
theorem gate_is_spine_clr_gradient (η r β c v k : ℝ) (hr : r ≠ 0) :
    gateStep η r β c v k - k = Spine.clr η r⁻¹ (gateGap r β c v) k ∧
    gateStep η r β c v k - k = clrDrift η r (gateAlign r β c v) k ∧
    HasDerivAt (vonMisesPotential η r (gateAlign r β c v))
      (-(gateStep η r β c v k - k)) k ∧
    (0 < k → gateStep η r β c v k - k =
      -(clrMobility η k) * (clrCostSlope r k - gateAlign r β c v)) := by
  have h1 : gateStep η r β c v k - k = Spine.clr η r⁻¹ (gateGap r β c v) k := by
    unfold gateStep; ring
  have h2 : Spine.clr η r⁻¹ (gateGap r β c v) k = clrDrift η r (gateAlign r β c v) k := by
    rw [Spine.clr_eq_clrDrift, one_div, inv_inv, cos_gateGap]
  refine ⟨h1, h1.trans h2, ?_, fun hk => ?_⟩
  · rw [h1, h2]
    exact clrDrift_eq_neg_grad_vonMisesPotential η r (gateAlign r β c v) k
  · rw [h1, h2]
    exact clrDrift_eq_mobility_form η r (gateAlign r β c v) k hk hr

private lemma gateStep_eq_linear_bessel (η r β c v k : ℝ) (hr : r ≠ 0) :
    gateStep η r β c v k = (1 - 2 * η / r) * k + η * gateAlign r β c v * Bessel.R0 k := by
  have h := (gate_is_spine_clr_gradient η r β c v k hr).2.1
  unfold clrDrift at h
  have h1 : gateStep η r β c v k = k + η * (gateAlign r β c v * Bessel.R0 k - 2 * k / r) := by
    linarith
  rw [h1]; field_simp [hr]; ring

/-- Under `0 < η` and `2η < r`, any positive seed stays strictly positive and bounded
above by `max k₀ (r/2)` along every surplus sequence `v`. -/
theorem gate_invariant_pos_bounded {η r β c k₀ : ℝ} (hη : 0 < η) (hcfl : 2 * η < r)
    (hk₀ : 0 < k₀) (v : ℕ → ℝ) (n : ℕ) :
    0 < gateTraj η r β c v k₀ n ∧ gateTraj η r β c v k₀ n ≤ max k₀ (r / 2) := by
  have hr : 0 < r := by linarith
  have h1m : 0 < 1 - 2 * η / r := by rw [sub_pos, div_lt_one hr]; linarith
  induction n with
  | zero => exact ⟨hk₀, le_max_left _ _⟩
  | succ n ih =>
    obtain ⟨hpos, hle⟩ := ih
    rw [gateTraj, gateStep_eq_linear_bessel η r β c (v n) _ hr.ne']
    obtain ⟨ha0, ha1⟩ := gateAlign_bounds r β c (v n)
    have hRpos : 0 < Bessel.R0 (gateTraj η r β c v k₀ n) :=
      div_pos (Bessel.I1_pos _ hpos) (Bessel.I0_pos _)
    have hRlt : Bessel.R0 (gateTraj η r β c v k₀ n) < 1 := R0_lt_one _
    constructor
    · nlinarith [mul_pos h1m hpos, mul_nonneg (mul_nonneg hη.le ha0) hRpos.le]
    · have hM : r / 2 ≤ max k₀ (r / 2) := le_max_right _ _
      have hterm : η * gateAlign r β c (v n) * Bessel.R0 (gateTraj η r β c v k₀ n) ≤ η := by
        calc η * gateAlign r β c (v n) * Bessel.R0 (gateTraj η r β c v k₀ n)
            ≤ η * 1 * 1 := by
              nlinarith [mul_le_mul_of_nonneg_left ha1 hη.le,
                mul_le_mul_of_nonneg_left hRlt.le (mul_nonneg hη.le ha0)]
          _ = η := by ring
      have hlin : (1 - 2 * η / r) * gateTraj η r β c v k₀ n + η ≤ max k₀ (r / 2) := by
        have hstep : (1 - 2 * η / r) * max k₀ (r / 2) + η ≤ max k₀ (r / 2) := by
          have : 2 * η / r * max k₀ (r / 2) ≥ 2 * η / r * (r / 2) :=
            mul_le_mul_of_nonneg_left hM (by positivity)
          have hcancel : 2 * η / r * (r / 2) = η := by field_simp [hr.ne']
          linarith
        nlinarith [mul_le_mul_of_nonneg_left hle h1m.le]
      linarith

/-- Zero cannot self-ignite without a seed, and a frozen gate (`η = 0`, `dK/dt = 0`)
cannot ignite, dissolve, or adapt regardless of the surplus sequence. -/
theorem gate_zero_and_frozen_control (η r β c k₀ : ℝ) (hr : r ≠ 0) (v : ℕ → ℝ) (n : ℕ) :
    gateTraj η r β c v 0 n = 0 ∧ gateTraj 0 r β c v k₀ n = k₀ := by
  constructor
  · induction n with
    | zero => rfl
    | succ n ih =>
      rw [gateTraj, ih, gateStep_eq_linear_bessel η r β c (v n) 0 hr, R0_zero]; ring
  · induction n with
    | zero => rfl
    | succ n ih =>
      rw [gateTraj, ih, gateStep_eq_linear_bessel 0 r β c (v n) k₀ hr]; ring

/-- **Subcritical Bessel CLR dissolution.** Whenever the empirical separation value
settles strictly below `c` (noise, redundancy, or rare outlier), the living Bessel
CLR gate bond contracts geometrically to `0`. -/
theorem gate_dissolves {η r β c k₀ V : ℝ} (hη : 0 < η) (hcfl : 2 * η < r)
    (hβ : 0 < β) (hk₀ : 0 < k₀) {v : ℕ → ℝ} (hv : Tendsto v atTop (𝓝 V)) (hVc : V < c) :
    Tendsto (gateTraj η r β c v k₀) atTop (𝓝 0) := by
  have hr : 0 < r := by linarith
  let ε := (c - V) / 2
  have hε : 0 < ε := by unfold ε; linarith
  set δ := min 4 (r * β * ε)
  have hδ_pos : 0 < δ := lt_min (by norm_num) (by positivity)
  have hδ_le4 : δ ≤ 4 := min_le_left _ _
  have hδ_ler : δ ≤ r * β * ε := min_le_right _ _
  obtain ⟨N, hN⟩ := eventually_atTop.1 (hv.eventually (gt_mem_nhds (show V < c - ε by unfold ε; linarith)))
  set ρ := 1 - η * δ / (2 * r)
  have hρ_lt1 : ρ < 1 := by unfold ρ; linarith [show 0 < η * δ / (2 * r) by positivity]
  have hρ_nn : 0 ≤ ρ := by
    unfold ρ
    have h1 : η * δ / (2 * r) ≤ 2 * η / r := by
      rw [div_le_div_iff₀ (by positivity) hr]
      have : η * δ ≤ 4 * η := by nlinarith
      nlinarith
    have : 2 * η / r < 1 := (div_lt_one hr).mpr hcfl
    linarith
  have hstep : ∀ n ≥ N,
      gateTraj η r β c v k₀ (n + 1) ≤ ρ * gateTraj η r β c v k₀ n := by
    intro n hn
    have hkn : 0 < gateTraj η r β c v k₀ n := (gate_invariant_pos_bounded hη hcfl hk₀ v n).1
    have hvn : v n < c - ε := hN n hn
    have hal_le : gateAlign r β c (v n) * r ≤ 4 - δ := by
      have hraw : 4 / r + β * (v n - c) ≤ (4 - δ) / r := by
        rw [show (4 - δ) / r = 4 / r - δ / r by ring]
        have : δ / r ≤ β * ε := (div_le_iff₀ hr).mpr (by linarith)
        nlinarith
      have hmax : max 0 (4 / r + β * (v n - c)) ≤ (4 - δ) / r :=
        max_le (div_nonneg (by linarith) hr.le) hraw
      have hmin : gateAlign r β c (v n) ≤ (4 - δ) / r :=
        (min_le_right _ _).trans hmax
      have := mul_le_mul_of_nonneg_right hmin hr.le
      rwa [div_mul_cancel₀ _ hr.ne'] at this
    rw [gateTraj, gateStep_eq_linear_bessel η r β c (v n) _ hr.ne']
    have hR := (SettledLattice.R0_lt_half hkn).le
    have ha0 := (gateAlign_bounds r β c (v n)).1
    have h1 : η * gateAlign r β c (v n) * Bessel.R0 (gateTraj η r β c v k₀ n) ≤
        η * gateAlign r β c (v n) * (gateTraj η r β c v k₀ n / 2) :=
      mul_le_mul_of_nonneg_left hR (mul_nonneg hη.le ha0)
    have h2 : gateAlign r β c (v n) * (gateTraj η r β c v k₀ n / 2) ≤
        ((4 - δ) / r) * (gateTraj η r β c v k₀ n / 2) := by
      have : gateAlign r β c (v n) ≤ (4 - δ) / r := (le_div_iff₀ hr).mpr hal_le
      exact mul_le_mul_of_nonneg_right this (by linarith)
    have h3 : (1 - 2 * η / r) * gateTraj η r β c v k₀ n +
        η * ((4 - δ) / r) * (gateTraj η r β c v k₀ n / 2) =
        ρ * gateTraj η r β c v k₀ n := by
      unfold ρ; field_simp [hr.ne']; ring
    linarith [mul_le_mul_of_nonneg_left h2 hη.le]
  have hdecay : ∀ m, gateTraj η r β c v k₀ (N + m) ≤ ρ ^ m * gateTraj η r β c v k₀ N := by
    intro m
    induction m with
    | zero => simp
    | succ m ih =>
      rw [Nat.add_succ, pow_succ', mul_assoc]
      exact (hstep (N + m) (Nat.le_add_right N m)).trans
        (mul_le_mul_of_nonneg_left ih hρ_nn)
  have hzero : Tendsto (fun m => ρ ^ m * gateTraj η r β c v k₀ N) atTop (𝓝 0) := by
    simpa only [zero_mul] using
      (tendsto_pow_atTop_nhds_zero_of_lt_one hρ_nn hρ_lt1).mul_const _
  rw [← tendsto_add_atTop_iff_nat N]
  refine squeeze_zero (fun m => (gate_invariant_pos_bounded hη hcfl hk₀ v (m + N)).1.le)
    (fun m => by simpa only [Nat.add_comm N m] using hdecay m) hzero

/-- Explicit supercritical persistence floor `√(2δ/(4+δ))` for the living Bessel CLR gate. -/
def gateFloor (r β c V : ℝ) : ℝ :=
  let δ := min (r - 4) (r * β * ((V - c) / 2))
  Real.sqrt (2 * δ / (4 + δ))

/-- **Supercritical Bessel CLR ignition and persistence.** Whenever `r > 4`, `0 < 2η < r`,
`β > 0`, `k₀ > 0`, and the surplus sequence settles strictly above `c`, the living Bessel
CLR gate bond crosses the explicit positive floor `gateFloor r β c V` in finite time
and persists inside `[gateFloor r β c V, max k₀ (r/2)]` forever. -/
theorem gate_ignites_and_persists {η r β c k₀ V : ℝ} (hη : 0 < η) (hr4 : 4 < r)
    (hcfl : 2 * η < r) (hβ : 0 < β) (hk₀ : 0 < k₀)
    {v : ℕ → ℝ} (hv : Tendsto v atTop (𝓝 V)) (hVc : c < V) :
    0 < gateFloor r β c V ∧ ∀ᶠ n in atTop,
      gateFloor r β c V ≤ gateTraj η r β c v k₀ n ∧
      gateTraj η r β c v k₀ n ≤ max k₀ (r / 2) := by
  have hr : 0 < r := by linarith
  have h1m : 0 < 1 - 2 * η / r := by rw [sub_pos, div_lt_one hr]; linarith
  let ε := (V - c) / 2
  have hε : 0 < ε := by unfold ε; linarith
  set δ := min (r - 4) (r * β * ε)
  have hδ_pos : 0 < δ := lt_min (by linarith) (by positivity)
  have hδ_ler4 : δ ≤ r - 4 := min_le_left _ _
  have hδ_ler : δ ≤ r * β * ε := min_le_right _ _
  set kStar := gateFloor r β c V
  have hkStar_def : kStar = Real.sqrt (2 * δ / (4 + δ)) := rfl
  have hkStar_sq : kStar ^ 2 = 2 * δ / (4 + δ) := by rw [hkStar_def]; exact Real.sq_sqrt (by positivity)
  have hkStar_pos : 0 < kStar := by rw [hkStar_def]; exact Real.sqrt_pos.mpr (by positivity)
  obtain ⟨N, hN⟩ := eventually_atTop.1 (hv.eventually (lt_mem_nhds (show c + ε < V by unfold ε; linarith)))
  have hal_ge : ∀ n ≥ N, (4 + δ) / r ≤ gateAlign r β c (v n) := by
    intro n hn
    have hvn : c + ε < v n := hN n hn
    have hle1 : (4 + δ) / r ≤ 1 := (div_le_one hr).mpr (by linarith)
    have hraw : (4 + δ) / r ≤ 4 / r + β * (v n - c) := by
      rw [show (4 + δ) / r = 4 / r + δ / r by ring]
      have : δ / r ≤ β * ε := (div_le_iff₀ hr).mpr (by linarith)
      nlinarith
    exact le_min hle1 (le_max_of_le_right hraw)
  set g := 1 + η * δ / (4 * r)
  have hg_gt1 : 1 < g := by unfold g; linarith [show 0 < η * δ / (4 * r) by positivity]
  have hg_pos : 0 < g := by linarith
  have hgrow : ∀ n ≥ N, ∀ k, 0 < k → k ≤ kStar →
      g * k ≤ gateStep η r β c (v n) k := by
    intro n hn k hk hkle
    rw [gateStep_eq_linear_bessel η r β c (v n) k hr.ne']
    have hscha : k * (1 - Bessel.R0 k ^ 2) < 2 * Bessel.R0 k := Bessel.scha_sharp k hk
    have hRhalf : Bessel.R0 k < k / 2 := SettledLattice.R0_lt_half hk
    have hRpos : 0 < Bessel.R0 k := div_pos (Bessel.I1_pos k hk) (Bessel.I0_pos k)
    have hRsq : Bessel.R0 k ^ 2 ≤ kStar ^ 2 / 4 := by
      have : Bessel.R0 k ^ 2 ≤ (k / 2) ^ 2 := by nlinarith
      have : (k / 2) ^ 2 ≤ (kStar / 2) ^ 2 := by nlinarith
      linarith
    have hRlb : k / 2 * (1 - kStar ^ 2 / 4) ≤ Bessel.R0 k := by nlinarith
    have ha := hal_ge n hn
    have h1 : η * ((4 + δ) / r) * (k / 2 * (1 - kStar ^ 2 / 4)) ≤
        η * gateAlign r β c (v n) * Bessel.R0 k := by
      have hfactor : 0 ≤ 1 - kStar ^ 2 / 4 := by
        rw [hkStar_sq]
        have : 2 * δ / (4 + δ) < 2 := by rw [div_lt_iff₀ (by linarith)]; linarith
        linarith
      calc η * ((4 + δ) / r) * (k / 2 * (1 - kStar ^ 2 / 4))
          ≤ η * ((4 + δ) / r) * Bessel.R0 k :=
            mul_le_mul_of_nonneg_left hRlb (by positivity)
        _ ≤ η * gateAlign r β c (v n) * Bessel.R0 k :=
            mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left ha hη.le) hRpos.le
    have h2 : (1 - 2 * η / r) * k + η * ((4 + δ) / r) * (k / 2 * (1 - kStar ^ 2 / 4)) =
        g * k := by
      rw [hkStar_sq]; unfold g; field_simp [hr.ne', show (4 : ℝ) + δ ≠ 0 by linarith]; ring
    linarith
  have hkeep : ∀ n ≥ N, ∀ k, kStar ≤ k → kStar ≤ gateStep η r β c (v n) k := by
    intro n hn k hge
    have hmono : gateStep η r β c (v n) kStar ≤ gateStep η r β c (v n) k := by
      rw [gateStep_eq_linear_bessel η r β c (v n) kStar hr.ne',
        gateStep_eq_linear_bessel η r β c (v n) k hr.ne']
      have hRmono : Bessel.R0 kStar ≤ Bessel.R0 k :=
        Bessel.R0_strictMonoOn.monotoneOn (Set.mem_Ici.mpr hkStar_pos.le)
          (Set.mem_Ici.mpr (hkStar_pos.le.trans hge)) hge
      have ha0 := (gateAlign_bounds r β c (v n)).1
      nlinarith [mul_le_mul_of_nonneg_left hge h1m.le,
        mul_le_mul_of_nonneg_left hRmono (mul_nonneg hη.le ha0)]
    have hup := hgrow n hn kStar hkStar_pos le_rfl
    nlinarith
  have hhit : ∃ M ≥ N, kStar ≤ gateTraj η r β c v k₀ M := by
    by_contra! hnever
    have hgeom : ∀ m, g ^ m * gateTraj η r β c v k₀ N ≤ gateTraj η r β c v k₀ (N + m) := by
      intro m
      induction m with
      | zero => simp
      | succ m ih =>
        rw [Nat.add_succ, pow_succ', mul_assoc]
        change g * (g ^ m * gateTraj η r β c v k₀ N) ≤
          gateStep η r β c (v (N + m)) (gateTraj η r β c v k₀ (N + m))
        have hpos := (gate_invariant_pos_bounded (β := β) (c := c) hη hcfl hk₀ v (N + m)).1
        have hlt := hnever (N + m) (Nat.le_add_right N m)
        exact (mul_le_mul_of_nonneg_left ih hg_pos.le).trans
          (hgrow (N + m) (Nat.le_add_right N m) _ hpos hlt.le)
    have hNpos := (gate_invariant_pos_bounded (β := β) (c := c) hη hcfl hk₀ v N).1
    obtain ⟨m, hm⟩ := pow_unbounded_of_one_lt (kStar / gateTraj η r β c v k₀ N) hg_gt1
    have hbig : kStar < g ^ m * gateTraj η r β c v k₀ N := (div_lt_iff₀ hNpos).mp hm
    linarith [hgeom m, hnever (N + m) (Nat.le_add_right N m)]
  obtain ⟨M, hMN, hMk⟩ := hhit
  have hstay : ∀ m, kStar ≤ gateTraj η r β c v k₀ (M + m) := by
    intro m
    induction m with
    | zero => simpa using hMk
    | succ m ih =>
      rw [Nat.add_succ, gateTraj]
      exact hkeep (M + m) (by omega) _ ih
  refine ⟨hkStar_pos, eventually_atTop.2 ⟨M, fun n hn => ?_⟩⟩
  obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hn
  exact ⟨hstay m, (gate_invariant_pos_bounded hη hcfl hk₀ v (M + m)).2⟩

/-- **Conditional tail recovery for the physical gate (no reset).** Because any
finite prefix leaves the living Bessel CLR bond strictly positive, a post-switch
tail limit above `c` recovers `≥ gateFloor`, and a tail limit below `c` dissolves to `0`. -/
theorem gate_reversible_after_switch {η r β c k₀ V : ℝ} (hη : 0 < η) (hr4 : 4 < r)
    (hcfl : 2 * η < r) (hβ : 0 < β) (hk₀ : 0 < k₀) (v : ℕ → ℝ) (cut : ℕ)
    (htail : Tendsto (fun n => v (cut + n)) atTop (𝓝 V)) :
    (c < V → 0 < gateFloor r β c V ∧ ∀ᶠ n in atTop,
        gateFloor r β c V ≤ gateTraj η r β c v k₀ n) ∧
    (V < c → Tendsto (gateTraj η r β c v k₀) atTop (𝓝 0)) := by
  have hv : Tendsto v atTop (𝓝 V) :=
    (tendsto_add_atTop_iff_nat cut).mp (by simpa only [Nat.add_comm cut] using htail)
  constructor
  · intro hgt
    obtain ⟨hpos, hstay⟩ := gate_ignites_and_persists hη hr4 hcfl hβ hk₀ hv hgt
    exact ⟨hpos, hstay.mono fun _ h => h.1⟩
  · intro hlt
    exact gate_dissolves hη hcfl hβ hk₀ hv hlt

/-- **Composed empirical-to-CLR-gate tail recovery without reset.** Feeds the live
multi-horizon empirical score `empVal` directly into `gateTraj` across any finite
prefix switch `(ku, kv)` without resetting accumulators, oscillators, or the gate bond. -/
theorem empirical_gate_reversibility {H : ℕ} (γ : Fin H → ℝ)
    {η r β c k₀ : ℝ} (hη : 0 < η) (hr4 : 4 < r) (hcfl : 2 * η < r)
    (hβ : 0 < β) (hk₀ : 0 < k₀)
    {zu zv : Fin H → ℕ → ℝ} {tu tv : Profile H}
    (htu : bankAdmissible tu) (htv : bankAdmissible tv)
    {Nu Nv : ℕ → ℕ} (hNu : Tendsto Nu atTop atTop) (hNv : Tendsto Nv atTop atTop)
    {p : ℝ} (hp : Tendsto (empFreq Nu Nv) atTop (𝓝 p)) (ku kv : ℕ)
    (hzu : ∀ h, Tendsto (mean (fun n => zu h (ku + n))) atTop (𝓝 (tu h)))
    (hzv : ∀ h, Tendsto (mean (fun n => zv h (kv + n))) atTop (𝓝 (tv h))) :
    let v := empVal γ zu zv Nu Nv
    let V := sepVal γ p (1 - p) tu tv
    Tendsto v atTop (𝓝 V) ∧
    (c < V → 0 < gateFloor r β c V ∧ ∀ᶠ n in atTop,
        gateFloor r β c V ≤ gateTraj η r β c v k₀ n) ∧
    (V < c → Tendsto (gateTraj η r β c v k₀) atTop (𝓝 0)) := by
  dsimp only
  have hv := reversible_split_merge γ htu htv hNu hNv hp ku kv hzu hzv
  refine ⟨hv, fun hgt => ?_, fun hlt => gate_dissolves hη hcfl hβ hk₀ hv hlt⟩
  obtain ⟨hpos, hstay⟩ := gate_ignites_and_persists hη hr4 hcfl hβ hk₀ hv hgt
  exact ⟨hpos, hstay.mono fun _ h => h.1⟩

private def splice (N : ℕ) (pre post : ℕ → ℝ) (k : ℕ) : ℝ :=
  if k < N then pre k else post (k - N)

private lemma gateTraj_congr {η r β c k₀ : ℝ} {v₁ v₂ : ℕ → ℝ} {N : ℕ}
    (h : ∀ n < N, v₁ n = v₂ n) :
    gateTraj η r β c v₁ k₀ N = gateTraj η r β c v₂ k₀ N := by
  induction N with
  | zero => rfl
  | succ N ih =>
    rw [gateTraj, gateTraj, ih (fun n hn => h n (by omega)), h N (Nat.lt_succ_self N)]

/-- **End-to-end switched-stream gate witness (actual crossings in both directions,
no reset).** Uses deterministic floor-difference binary `±1` streams on identical
`n + 1` clocks (`γ = ![1, 1/2]`, `c = 3/256`, `η = 1, r = 8, β = 16`):
1. *Dissolve then re-ignite*: from seed `1/2`, the same living gate bond first
   dissolves below `1/100` (with `empVal < c`) at a finite cut `N₁`, and after
   switching to a delayed-difference regime at `N₁ + 1` (zero reset), crosses back
   above `c` and re-ignites upward above `1/3` forever.
2. *Ignite then dissolve*: from tiny seed `1/100`, the same living gate bond first
   ignites upward above `1/3` (with `c < empVal`) at a finite cut `N₂`, and after
   switching to an identical-future regime at `N₂ + 1` (zero reset), drops below `c`
   and dissolves to `0`. -/
theorem switched_stream_gate_witness :
    let γ : Fin 2 → ℝ := ![1, 1 / 2]
    let c : ℝ := 3 / 256
    let clock : ℕ → ℕ := fun n => n + 1
    (∃ (zu zv : Fin 2 → ℕ → ℝ) (N₁ : ℕ),
      (∀ h n, (zu h n = 1 ∨ zu h n = -1) ∧ (zv h n = 1 ∨ zv h n = -1)) ∧
      empVal γ zu zv clock clock N₁ < c ∧
      0 < gateTraj 1 8 16 c (empVal γ zu zv clock clock) (1 / 2) N₁ ∧
      gateTraj 1 8 16 c (empVal γ zu zv clock clock) (1 / 2) N₁ < 1 / 100 ∧
      (∀ᶠ n in atTop, c < empVal γ zu zv clock clock n ∧
        (1 / 3 : ℝ) < gateTraj 1 8 16 c (empVal γ zu zv clock clock) (1 / 2) n)) ∧
    (∃ (zu zv : Fin 2 → ℕ → ℝ) (N₂ : ℕ),
      (∀ h n, (zu h n = 1 ∨ zu h n = -1) ∧ (zv h n = 1 ∨ zv h n = -1)) ∧
      c < empVal γ zu zv clock clock N₂ ∧
      (1 / 3 : ℝ) < gateTraj 1 8 16 c (empVal γ zu zv clock clock) (1 / 100) N₂ ∧
      (∀ᶠ n in atTop, empVal γ zu zv clock clock n < c) ∧
      Tendsto (gateTraj 1 8 16 c (empVal γ zu zv clock clock) (1 / 100)) atTop (𝓝 0)) := by
  dsimp only
  let γ : Fin 2 → ℝ := ![1, 1 / 2]
  let c : ℝ := 3 / 256
  let clock : ℕ → ℕ := fun n => n + 1
  let tEq : Profile 2 := ![0, 0]
  let tuD : Profile 2 := ![1 / 4, 1 / 4]
  let tvD : Profile 2 := ![1 / 4, -1 / 4]
  let zEq : Fin 2 → ℕ → ℝ := fun h => signs ((1 + tEq h) / 2)
  let zuD : Fin 2 → ℕ → ℝ := fun h => signs ((1 + tuD h) / 2)
  let zvD : Fin 2 → ℕ → ℝ := fun h => signs ((1 + tvD h) / 2)
  have htEq : bankAdmissible tEq := fun h => by fin_cases h <;> norm_num [tEq]
  have htuD : bankAdmissible tuD := fun h => by fin_cases h <;> norm_num [tuD]
  have htvD : bankAdmissible tvD := fun h => by fin_cases h <;> norm_num [tvD]
  have hclk : Tendsto clock atTop atTop := tendsto_add_atTop_nat 1
  have hfreq : Tendsto (empFreq clock clock) atTop (𝓝 (1 / 2 : ℝ)) := by
    have hconst : empFreq clock clock = fun _ => (1 / 2 : ℝ) := by
      funext n; unfold empFreq clock
      have hp : (0 : ℝ) < (n : ℝ) + 1 := by positivity
      field_simp [hp.ne']; ring
    rw [hconst]; exact tendsto_const_nhds
  have hlim : ∀ (t : Profile 2) (h : Fin 2),
      Tendsto (mean (signs ((1 + t h) / 2))) atTop (𝓝 (t h)) := fun t h => by
    simpa only [show 2 * ((1 + t h) / 2) - 1 = t h by ring] using signs_limit ((1 + t h) / 2)
  have hbin : ∀ (t : Profile 2) (ht : bankAdmissible t) (h : Fin 2) (n : ℕ),
      signs ((1 + t h) / 2) n = 1 ∨ signs ((1 + t h) / 2) n = -1 := fun t ht h n =>
    binary (by linarith [(abs_le.mp (ht h)).1]) (by linarith [(abs_le.mp (ht h)).2]) n
  have hVEq : sepVal γ (1 / 2) (1 - (1 / 2 : ℝ)) tEq tEq < c := by
    norm_num [sepVal, Fin.sum_univ_two, γ, c, tEq]
  have hVD_eq : sepVal γ (1 / 2) (1 - (1 / 2 : ℝ)) tuD tvD = 1 / 64 := by
    norm_num [sepVal, Fin.sum_univ_two, γ, tuD, tvD]
  have hVD : c < sepVal γ (1 / 2) (1 - (1 / 2 : ℝ)) tuD tvD := by rw [hVD_eq]; norm_num [c]
  have hfloor : (1 / 3 : ℝ) < gateFloor 8 16 c (sepVal γ (1 / 2) (1 - (1 / 2 : ℝ)) tuD tvD) := by
    rw [hVD_eq]
    unfold gateFloor
    have hcalc : min ((8 : ℝ) - 4) (8 * 16 * ((1 / 64 - c) / 2)) = 1 / 4 := by norm_num [c]
    rw [hcalc]
    have hgt : (1 / 3 : ℝ) ^ 2 < 2 * (1 / 4 : ℝ) / (4 + 1 / 4) := by norm_num
    exact Real.lt_sqrt_of_sq_lt hgt
  have hs_emp : ∀ (N : ℕ) (pu pv qu qv : Fin 2 → ℕ → ℝ) (n : ℕ), n ≤ N →
      empVal γ (fun h => splice (N + 1) (pu h) (qu h))
        (fun h => splice (N + 1) (pv h) (qv h)) clock clock n =
      empVal γ pu pv clock clock n := by
    intro N pu pv qu qv n hn
    unfold empVal
    dsimp only
    congr 1
    refine Finset.sum_congr rfl fun h _ => ?_
    have lu : learn (splice (N + 1) (pu h) (qu h)) (clock n) = learn (pu h) (clock n) :=
      learn_congr fun k hk => by unfold splice; unfold clock at hk; rw [if_pos (by omega)]
    have lv : learn (splice (N + 1) (pv h) (qv h)) (clock n) = learn (pv h) (clock n) :=
      learn_congr fun k hk => by unfold splice; unfold clock at hk; rw [if_pos (by omega)]
    rw [lu, lv]
  constructor
  · -- Direction 1: dissolve below 1/100 then re-ignite above 1/3
    have hvEq := empVal_tendsto γ htEq htEq hclk hclk hfreq (hlim tEq) (hlim tEq)
    have hdiss := gate_dissolves (η := 1) (r := 8) (β := 16) (c := c) (k₀ := 1 / 2)
      (by norm_num) (by norm_num) (by norm_num) (by norm_num) hvEq hVEq
    obtain ⟨N₁, hN₁⟩ := (eventually_and.mpr
      ⟨hvEq.eventually (gt_mem_nhds hVEq),
       hdiss.eventually (gt_mem_nhds (by norm_num : (0 : ℝ) < 1 / 100))⟩).exists
    let zu := fun h => splice (N₁ + 1) (zEq h) (zuD h)
    let zv := fun h => splice (N₁ + 1) (zEq h) (zvD h)
    have htail_u : ∀ h, Tendsto (mean (fun n => zu h ((N₁ + 1) + n))) atTop (𝓝 (tuD h)) := by
      intro h
      have heq : (fun n => zu h ((N₁ + 1) + n)) = zuD h := by
        funext n; unfold zu splice; rw [if_neg (by omega), Nat.add_sub_cancel_left]
      rw [heq]; exact hlim tuD h
    have htail_v : ∀ h, Tendsto (mean (fun n => zv h ((N₁ + 1) + n))) atTop (𝓝 (tvD h)) := by
      intro h
      have heq : (fun n => zv h ((N₁ + 1) + n)) = zvD h := by
        funext n; unfold zv splice; rw [if_neg (by omega), Nat.add_sub_cancel_left]
      rw [heq]; exact hlim tvD h
    have hrev := empirical_gate_reversibility γ (η := 1) (r := 8) (β := 16) (c := c) (k₀ := 1 / 2)
      (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
      htuD htvD hclk hclk hfreq (N₁ + 1) (N₁ + 1) htail_u htail_v
    have hgt_emp := hrev.1.eventually (lt_mem_nhds hVD)
    have hign := (hrev.2.1 hVD).2
    have hpre_emp : empVal γ zu zv clock clock N₁ = empVal γ zEq zEq clock clock N₁ :=
      hs_emp N₁ zEq zEq zuD zvD N₁ le_rfl
    have hpre_gate : gateTraj 1 8 16 c (empVal γ zu zv clock clock) (1 / 2) N₁ =
        gateTraj 1 8 16 c (empVal γ zEq zEq clock clock) (1 / 2) N₁ :=
      gateTraj_congr fun n hn => hs_emp N₁ zEq zEq zuD zvD n hn.le
    refine ⟨zu, zv, N₁, fun h n => ?_, hpre_emp.symm ▸ hN₁.1,
      (gate_invariant_pos_bounded (by norm_num) (by norm_num) (by norm_num) _ N₁).1,
      hpre_gate.symm ▸ hN₁.2, ?_⟩
    · constructor
      · unfold zu splice; split_ifs
        · exact hbin tEq htEq h n
        · exact hbin tuD htuD h (n - (N₁ + 1))
      · unfold zv splice; split_ifs
        · exact hbin tEq htEq h n
        · exact hbin tvD htvD h (n - (N₁ + 1))
    · filter_upwards [hgt_emp, hign] with n h1 h2
      exact ⟨h1, lt_of_lt_of_le hfloor h2⟩
  · -- Direction 2: ignite upward from 1/100 above 1/3 then dissolve to 0
    have hvD := empVal_tendsto γ htuD htvD hclk hclk hfreq (hlim tuD) (hlim tvD)
    have hign0 := (gate_ignites_and_persists (η := 1) (r := 8) (β := 16) (c := c) (k₀ := 1 / 100)
      (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) hvD hVD).2
    obtain ⟨N₂, hN₂⟩ := (eventually_and.mpr
      ⟨hvD.eventually (lt_mem_nhds hVD), hign0⟩).exists
    let zu := fun h => splice (N₂ + 1) (zuD h) (zEq h)
    let zv := fun h => splice (N₂ + 1) (zvD h) (zEq h)
    have htail_u : ∀ h, Tendsto (mean (fun n => zu h ((N₂ + 1) + n))) atTop (𝓝 (tEq h)) := by
      intro h
      have heq : (fun n => zu h ((N₂ + 1) + n)) = zEq h := by
        funext n; unfold zu splice; rw [if_neg (by omega), Nat.add_sub_cancel_left]
      rw [heq]; exact hlim tEq h
    have htail_v : ∀ h, Tendsto (mean (fun n => zv h ((N₂ + 1) + n))) atTop (𝓝 (tEq h)) := by
      intro h
      have heq : (fun n => zv h ((N₂ + 1) + n)) = zEq h := by
        funext n; unfold zv splice; rw [if_neg (by omega), Nat.add_sub_cancel_left]
      rw [heq]; exact hlim tEq h
    have hrev := empirical_gate_reversibility γ (η := 1) (r := 8) (β := 16) (c := c) (k₀ := 1 / 100)
      (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
      htEq htEq hclk hclk hfreq (N₂ + 1) (N₂ + 1) htail_u htail_v
    have hpre_emp : empVal γ zu zv clock clock N₂ = empVal γ zuD zvD clock clock N₂ :=
      hs_emp N₂ zuD zvD zEq zEq N₂ le_rfl
    have hpre_gate : gateTraj 1 8 16 c (empVal γ zu zv clock clock) (1 / 100) N₂ =
        gateTraj 1 8 16 c (empVal γ zuD zvD clock clock) (1 / 100) N₂ :=
      gateTraj_congr fun n hn => hs_emp N₂ zuD zvD zEq zEq n hn.le
    refine ⟨zu, zv, N₂, fun h n => ?_, hpre_emp.symm ▸ hN₂.1,
      hpre_gate.symm ▸ lt_of_lt_of_le hfloor hN₂.2.1,
      hrev.1.eventually (gt_mem_nhds hVEq), hrev.2.2 hVEq⟩
    · constructor
      · unfold zu splice; split_ifs
        · exact hbin tuD htuD h n
        · exact hbin tEq htEq h (n - (N₂ + 1))
      · unfold zv splice; split_ifs
        · exact hbin tvD htvD h n
        · exact hbin tEq htEq h (n - (N₂ + 1))

/-! ## Finite memory budget competition and myopic vs. horizon-2 witness -/

/-- Additive net value of activating a subset `A` of independent candidate splits
at slot price `c`. Additivity assumes non-overlapping, non-interacting splits. -/
def allocationValue {E : Type} (V : E → ℝ) (c : ℝ) (A : Finset E) : ℝ :=
  ∑ e ∈ A, (V e - c)

/-- **Optimal finite-budget additive allocation.** Any feasible subset `A*`
(`A*.card ≤ K`) of strictly profitable splits (`V > c`) that dominates every excluded
split and either fills the budget `K` or captures every profitable split maximizes
additive net value over all feasible subsets `A` (`A.card ≤ K`). -/
theorem budget_allocation_optimal {E : Type} [DecidableEq E] (V : E → ℝ) (c : ℝ) (K : ℕ)
    (Astar : Finset E) (hcap : Astar.card ≤ K)
    (hprof : ∀ a ∈ Astar, c < V a)
    (hdom : ∀ a ∈ Astar, ∀ b, b ∉ Astar → V b ≤ V a)
    (hfull : Astar.card = K ∨ ∀ b, b ∉ Astar → V b ≤ c)
    (A : Finset E) (hA : A.card ≤ K) :
    Astar.card ≤ K ∧ allocationValue V c A ≤ allocationValue V c Astar := by
  refine ⟨hcap, ?_⟩
  unfold allocationValue
  have hsplit : ∀ S T : Finset E,
      ∑ e ∈ S, (V e - c) = (∑ e ∈ S ∩ T, (V e - c)) + ∑ e ∈ S \ T, (V e - c) := by
    intro S T
    have hdisj : Disjoint (S ∩ T) (S \ T) := Finset.disjoint_left.mpr fun x hx hxs =>
      (Finset.mem_sdiff.mp hxs).2 (Finset.mem_inter.mp hx).2
    have hunion : (S ∩ T) ∪ (S \ T) = S := by
      ext x; simp only [Finset.mem_union, Finset.mem_inter, Finset.mem_sdiff]; tauto
    rw [← Finset.sum_union hdisj, hunion]
  rw [hsplit A Astar, hsplit Astar A, Finset.inter_comm Astar A]
  suffices h : ∑ e ∈ A \ Astar, (V e - c) ≤ ∑ e ∈ Astar \ A, (V e - c) by linarith
  by_cases hempty : (Astar \ A).Nonempty
  · obtain ⟨a₀, ha₀, hmin⟩ := Finset.exists_min_image (Astar \ A) V hempty
    have ha₀_mem : a₀ ∈ Astar := (Finset.mem_sdiff.mp ha₀).1
    have hlow : ∀ a ∈ Astar \ A, V a₀ - c ≤ V a - c := fun a ha => by linarith [hmin a ha]
    have hup : ∀ b ∈ A \ Astar, V b - c ≤ V a₀ - c := fun b hb => by
      linarith [hdom a₀ ha₀_mem b (Finset.mem_sdiff.mp hb).2]
    have hsum_A : ∑ b ∈ A \ Astar, (V b - c) ≤ ((A \ Astar).card : ℝ) * (V a₀ - c) := by
      calc ∑ b ∈ A \ Astar, (V b - c)
          ≤ ∑ _b ∈ A \ Astar, (V a₀ - c) := Finset.sum_le_sum hup
        _ = ((A \ Astar).card : ℝ) * (V a₀ - c) := by simp [Finset.sum_const, nsmul_eq_mul]; ring
    have hsum_S : ((Astar \ A).card : ℝ) * (V a₀ - c) ≤ ∑ a ∈ Astar \ A, (V a - c) := by
      calc ((Astar \ A).card : ℝ) * (V a₀ - c)
          = ∑ _a ∈ Astar \ A, (V a₀ - c) := by simp [Finset.sum_const, nsmul_eq_mul]; ring
        _ ≤ ∑ a ∈ Astar \ A, (V a - c) := Finset.sum_le_sum hlow
    have hpos : 0 < V a₀ - c := sub_pos.mpr (hprof a₀ ha₀_mem)
    rcases hfull with hK | hall
    · have hcard : (A \ Astar).card ≤ (Astar \ A).card := by
        have h1 := Finset.card_sdiff_add_card_inter A Astar
        have h2 := Finset.card_sdiff_add_card_inter Astar A
        rw [Finset.inter_comm Astar A] at h2
        omega
      have hcardR : ((A \ Astar).card : ℝ) ≤ ((Astar \ A).card : ℝ) := by exact_mod_cast hcard
      nlinarith
    · have hnonpos : ∑ b ∈ A \ Astar, (V b - c) ≤ 0 :=
        Finset.sum_nonpos fun b hb => sub_nonpos.mpr (hall b (Finset.mem_sdiff.mp hb).2)
      have hnonneg : 0 ≤ ∑ a ∈ Astar \ A, (V a - c) :=
        Finset.sum_nonneg fun a ha => (sub_pos.mpr (hprof a (Finset.mem_sdiff.mp ha).1)).le
      linarith
  · rw [Finset.not_nonempty_iff_eq_empty] at hempty
    rw [hempty, Finset.sum_empty]
    have hsub : Astar ⊆ A := Finset.sdiff_eq_empty_iff_subset.mp hempty
    rcases hfull with hK | hall
    · have hcard : (A \ Astar).card = 0 := by
        have h1 := Finset.card_sdiff_add_card_inter A Astar
        rw [Finset.inter_eq_right.mpr hsub] at h1
        omega
      rw [Finset.card_eq_zero.mp hcard, Finset.sum_empty]
    · exact Finset.sum_nonpos fun b hb => sub_nonpos.mpr (hall b (Finset.mem_sdiff.mp hb).2)

/-- **Physical specialization of finite-budget allocation.** For a family of
independent (additive, non-overlapping) candidate splits evaluated at their
rotating centers on the composite Clifford Mother graph, the summed centered
`splitBenefit` equals `allocationValue (sepVal ...)`, so a feasible top-value
subset `A*` maximizes total additive centered multi-horizon capital benefit. -/
theorem physical_budget_allocation_optimal {H : ℕ} {E : Type} [DecidableEq E]
    (γ : Fin H → ℝ) (p q : E → ℝ) (tu tv : E → Profile H)
    (θu θv θs : E → Fin H → ℝ) (c : ℝ) (K : ℕ)
    (hp : ∀ e, 0 < p e) (hq : ∀ e, 0 < q e)
    (htu : ∀ e, bankAdmissible (tu e)) (htv : ∀ e, bankAdmissible (tv e))
    (Astar : Finset E) (hcap : Astar.card ≤ K)
    (hprof : ∀ a ∈ Astar, c < sepVal γ (p a) (q a) (tu a) (tv a))
    (hdom : ∀ a ∈ Astar, ∀ b, b ∉ Astar →
      sepVal γ (p b) (q b) (tu b) (tv b) ≤ sepVal γ (p a) (q a) (tu a) (tv a))
    (hfull : Astar.card = K ∨ ∀ b, b ∉ Astar → sepVal γ (p b) (q b) (tu b) (tv b) ≤ c)
    (A : Finset E) (hA : A.card ≤ K) :
    let ben := fun e => splitBenefit γ (p e) (q e) (tu e) (tv e)
      (centerBank (tu e) (θu e)) (centerBank (tv e) (θv e))
      (centerBank (pooled (p e) (q e) (tu e) (tv e)) (θs e)) c
    Astar.card ≤ K ∧
    (∑ e ∈ A, ben e) = allocationValue (fun e => sepVal γ (p e) (q e) (tu e) (tv e)) c A ∧
    (∑ e ∈ A, ben e) ≤ ∑ e ∈ Astar, ben e := by
  dsimp only
  have hbe : ∀ e, splitBenefit γ (p e) (q e) (tu e) (tv e)
      (centerBank (tu e) (θu e)) (centerBank (tv e) (θv e))
      (centerBank (pooled (p e) (q e) (tu e) (tv e)) (θs e)) c =
      sepVal γ (p e) (q e) (tu e) (tv e) - c := by
    intro e
    have hpool := pooled_admissible (hp e) (hq e) (htu e) (htv e)
    have hid := split_value_identity γ (p := p e) (q := q e) (by linarith [hp e, hq e])
      (htu e) (htv e) (centerBank_safe (htu e) (θu e)) (centerBank_safe (htv e) (θv e))
      (centerBank_safe hpool (θs e)) c
    have hz : ∀ (a : Profile H) (θ : Fin H → ℝ) (h : Fin H), risk (a h) (centerBank a θ h) = 0 := by
      intro a θ h; simp [risk, centerBank]
    simp only [hz, mul_zero, add_zero, Finset.sum_const_zero, sub_zero] at hid
    exact hid
  have hopt := budget_allocation_optimal (fun e => sepVal γ (p e) (q e) (tu e) (tv e)) c K
    Astar hcap hprof hdom hfull A hA
  have hsumA : (∑ e ∈ A, splitBenefit γ (p e) (q e) (tu e) (tv e)
      (centerBank (tu e) (θu e)) (centerBank (tv e) (θv e))
      (centerBank (pooled (p e) (q e) (tu e) (tv e)) (θs e)) c) =
      allocationValue (fun e => sepVal γ (p e) (q e) (tu e) (tv e)) c A := by
    unfold allocationValue
    exact Finset.sum_congr rfl fun e _ => hbe e
  have hsumS : (∑ e ∈ Astar, splitBenefit γ (p e) (q e) (tu e) (tv e)
      (centerBank (tu e) (θu e)) (centerBank (tv e) (θv e))
      (centerBank (pooled (p e) (q e) (tu e) (tv e)) (θs e)) c) =
      allocationValue (fun e => sepVal γ (p e) (q e) (tu e) (tv e)) c Astar := by
    unfold allocationValue
    exact Finset.sum_congr rfl fun e _ => hbe e
  exact ⟨hcap, hsumA, hsumA.symm ▸ hsumS.symm ▸ hopt.2⟩

/-- When two noisy candidate splits compete for one slot (`V B > V A` and `V B > c`),
the living multi-horizon banks eventually rank `B` above `A` and above `c`. -/
theorem noisy_budget_winner {H : ℕ} (γ : Fin H → ℝ)
    {zuA zvA zuB zvB : Fin H → ℕ → ℝ} {tuA tvA tuB tvB : Profile H}
    (htuA : bankAdmissible tuA) (htvA : bankAdmissible tvA)
    (htuB : bankAdmissible tuB) (htvB : bankAdmissible tvB)
    {NuA NvA NuB NvB : ℕ → ℕ}
    (hNuA : Tendsto NuA atTop atTop) (hNvA : Tendsto NvA atTop atTop)
    (hNuB : Tendsto NuB atTop atTop) (hNvB : Tendsto NvB atTop atTop)
    {pA pB : ℝ}
    (hpA : Tendsto (empFreq NuA NvA) atTop (𝓝 pA))
    (hpB : Tendsto (empFreq NuB NvB) atTop (𝓝 pB))
    (hzuA : ∀ h, Tendsto (mean (zuA h)) atTop (𝓝 (tuA h)))
    (hzvA : ∀ h, Tendsto (mean (zvA h)) atTop (𝓝 (tvA h)))
    (hzuB : ∀ h, Tendsto (mean (zuB h)) atTop (𝓝 (tuB h)))
    (hzvB : ∀ h, Tendsto (mean (zvB h)) atTop (𝓝 (tvB h)))
    {c : ℝ}
    (hwin : sepVal γ pA (1 - pA) tuA tvA < sepVal γ pB (1 - pB) tuB tvB)
    (hprof : c < sepVal γ pB (1 - pB) tuB tvB) :
    ∀ᶠ n in atTop,
      empVal γ zuA zvA NuA NvA n < empVal γ zuB zvB NuB NvB n ∧
      c < empVal γ zuB zvB NuB NvB n := by
  have lA := empVal_tendsto γ htuA htvA hNuA hNvA hpA hzuA hzvA
  have lB := empVal_tendsto γ htuB htvB hNuB hNvB hpB hzuB hzvB
  have hdiff : Tendsto (fun n => empVal γ zuB zvB NuB NvB n - empVal γ zuA zvA NuA NvA n)
      atTop (𝓝 (sepVal γ pB (1 - pB) tuB tvB - sepVal γ pA (1 - pA) tuA tvA)) :=
    lB.sub lA
  filter_upwards [hdiff.eventually (lt_mem_nhds (sub_pos.mpr hwin)),
    lB.eventually (lt_mem_nhds hprof)] with n h1 h2
  exact ⟨by linarith, h2⟩

/-- **Concrete binary-stream witness separating myopic and horizon-2 allocation plus
independent-gate upward Bessel CLR ignition.** Constructed from deterministic
floor-difference `±1` streams (`Observation.signs`) on identical `n + 1` clocks
(empirical frequency `1/2`, supplied per lag):
- Split `A` (`false`): lag-0 `±1/8`, lag-1 `0` (`V₁ = V₂ = 1/128`).
- Split `B` (`true`): lag-0 `+1/4, +1/4`, lag-1 `±1/4` (`V₁ = 0`, `V₂ = 1/64` at `γ = ![1, 1/2]`).
1. *Budget-1 purchase reversal at `cComp = 1/256`*: `{A}` is strictly profitable and
   optimal under myopic (`H = 1`) valuation, whereas `{B}` strictly beats `{A}` and is
   optimal under 2-horizon valuation; both empirical 1-horizon and 2-horizon living
   scores eventually recover these exact rankings and profitabilities.
2. *Independent-gate separation at `cGate = 3/256` from tiny seed `k₀ = 1/100`*:
   both myopic gates dissolve to `0`, the 2-horizon gate for `A` dissolves to `0`,
   the 2-horizon gate for `B` ignites UPWARD from `1/100` above `1/3 < gateFloor`
   and persists forever, while the frozen-bond control (`η = 0`) stays stuck at `1/100`. -/
theorem myopic_vs_horizon_witness :
    let γ₁ : Fin 1 → ℝ := fun _ => 1
    let γ₂ : Fin 2 → ℝ := ![1, 1 / 2]
    let cComp : ℝ := 1 / 256
    let cGate : ℝ := 3 / 256
    let clock : ℕ → ℕ := fun n => n + 1
    let tuA : Profile 2 := ![1 / 8, 0]
    let tvA : Profile 2 := ![-1 / 8, 0]
    let tuB : Profile 2 := ![1 / 4, 1 / 4]
    let tvB : Profile 2 := ![1 / 4, -1 / 4]
    let V₁ : Bool → ℝ := fun b =>
      if b then sepVal γ₁ (1 / 2) (1 / 2) (fun _ => tuB 0) (fun _ => tvB 0)
      else sepVal γ₁ (1 / 2) (1 / 2) (fun _ => tuA 0) (fun _ => tvA 0)
    let V₂ : Bool → ℝ := fun b =>
      if b then sepVal γ₂ (1 / 2) (1 / 2) tuB tvB
      else sepVal γ₂ (1 / 2) (1 / 2) tuA tvA
    ∃ (zuA zvA zuB zvB : Fin 2 → ℕ → ℝ),
      (∀ h n, (zuA h n = 1 ∨ zuA h n = -1) ∧ (zvA h n = 1 ∨ zvA h n = -1) ∧
              (zuB h n = 1 ∨ zuB h n = -1) ∧ (zvB h n = 1 ∨ zvB h n = -1)) ∧
      (∀ h, Tendsto (mean (zuA h)) atTop (𝓝 (tuA h)) ∧ Tendsto (mean (zvA h)) atTop (𝓝 (tvA h)) ∧
            Tendsto (mean (zuB h)) atTop (𝓝 (tuB h)) ∧ Tendsto (mean (zvB h)) atTop (𝓝 (tvB h))) ∧
      -- 1. Genuine {A} -> {B} purchase reversal at cComp = 1/256 with K = 1
      (0 < allocationValue V₁ cComp {false} ∧
        allocationValue V₁ cComp {true} < allocationValue V₁ cComp {false} ∧
        (∀ S : Finset Bool, S.card ≤ 1 →
          allocationValue V₁ cComp S ≤ allocationValue V₁ cComp {false})) ∧
      (0 < allocationValue V₂ cComp {true} ∧
        allocationValue V₂ cComp {false} < allocationValue V₂ cComp {true} ∧
        (∀ S : Finset Bool, S.card ≤ 1 →
          allocationValue V₂ cComp S ≤ allocationValue V₂ cComp {true})) ∧
      (∀ᶠ n in atTop,
        empVal γ₁ (fun _ => zuB 0) (fun _ => zvB 0) clock clock n < cComp ∧
        cComp < empVal γ₁ (fun _ => zuA 0) (fun _ => zvA 0) clock clock n ∧
        cComp < empVal γ₂ zuA zvA clock clock n ∧
        empVal γ₂ zuA zvA clock clock n < empVal γ₂ zuB zvB clock clock n) ∧
      -- 2. Independent-gate separation at cGate = 3/256 with upward ignition from 1/100 > 0 to > 1/3
      (Tendsto (gateTraj 1 8 16 cGate
          (empVal γ₁ (fun _ => zuA 0) (fun _ => zvA 0) clock clock) (1 / 100)) atTop (𝓝 0) ∧
       Tendsto (gateTraj 1 8 16 cGate
          (empVal γ₁ (fun _ => zuB 0) (fun _ => zvB 0) clock clock) (1 / 100)) atTop (𝓝 0) ∧
       Tendsto (gateTraj 1 8 16 cGate
          (empVal γ₂ zuA zvA clock clock) (1 / 100)) atTop (𝓝 0) ∧
       (∀ᶠ n in atTop,
          (1 / 3 : ℝ) < gateTraj 1 8 16 cGate (empVal γ₂ zuB zvB clock clock) (1 / 100) n) ∧
       (∀ n, gateTraj 0 8 16 cGate (empVal γ₂ zuB zvB clock clock) (1 / 100) n = 1 / 100)) := by
  dsimp only
  let γ₁ : Fin 1 → ℝ := fun _ => 1
  let γ₂ : Fin 2 → ℝ := ![1, 1 / 2]
  let cComp : ℝ := 1 / 256
  let cGate : ℝ := 3 / 256
  let clock : ℕ → ℕ := fun n => n + 1
  let tuA : Profile 2 := ![1 / 8, 0]
  let tvA : Profile 2 := ![-1 / 8, 0]
  let tuB : Profile 2 := ![1 / 4, 1 / 4]
  let tvB : Profile 2 := ![1 / 4, -1 / 4]
  let V₁ : Bool → ℝ := fun b =>
    if b then sepVal γ₁ (1 / 2) (1 / 2) (fun _ => tuB 0) (fun _ => tvB 0)
    else sepVal γ₁ (1 / 2) (1 / 2) (fun _ => tuA 0) (fun _ => tvA 0)
  let V₂ : Bool → ℝ := fun b =>
    if b then sepVal γ₂ (1 / 2) (1 / 2) tuB tvB
    else sepVal γ₂ (1 / 2) (1 / 2) tuA tvA
  let zuA : Fin 2 → ℕ → ℝ := fun h => signs ((1 + tuA h) / 2)
  let zvA : Fin 2 → ℕ → ℝ := fun h => signs ((1 + tvA h) / 2)
  let zuB : Fin 2 → ℕ → ℝ := fun h => signs ((1 + tuB h) / 2)
  let zvB : Fin 2 → ℕ → ℝ := fun h => signs ((1 + tvB h) / 2)
  have htuA : bankAdmissible tuA := fun h => by fin_cases h <;> norm_num [tuA]
  have htvA : bankAdmissible tvA := fun h => by fin_cases h <;> norm_num [tvA]
  have htuB : bankAdmissible tuB := fun h => by fin_cases h <;> norm_num [tuB]
  have htvB : bankAdmissible tvB := fun h => by fin_cases h <;> norm_num [tvB]
  have htuA1 : bankAdmissible (fun _ : Fin 1 => tuA 0) := fun _ => htuA 0
  have htvA1 : bankAdmissible (fun _ : Fin 1 => tvA 0) := fun _ => htvA 0
  have htuB1 : bankAdmissible (fun _ : Fin 1 => tuB 0) := fun _ => htuB 0
  have htvB1 : bankAdmissible (fun _ : Fin 1 => tvB 0) := fun _ => htvB 0
  have hclk : Tendsto clock atTop atTop := tendsto_add_atTop_nat 1
  have hfreq : Tendsto (empFreq clock clock) atTop (𝓝 (1 / 2 : ℝ)) := by
    have hconst : empFreq clock clock = fun _ => (1 / 2 : ℝ) := by
      funext n
      unfold empFreq clock
      have hp : (0 : ℝ) < (n : ℝ) + 1 := by positivity
      field_simp [hp.ne']; ring
    rw [hconst]; exact tendsto_const_nhds
  have hlim : ∀ (t : Profile 2) (h : Fin 2),
      Tendsto (mean (signs ((1 + t h) / 2))) atTop (𝓝 (t h)) := fun t h => by
    simpa only [show 2 * ((1 + t h) / 2) - 1 = t h by ring] using signs_limit ((1 + t h) / 2)
  have hV1f : V₁ false = 1 / 128 := by norm_num [V₁, sepVal, γ₁, tuA, tvA]
  have hV1t : V₁ true = 0 := by norm_num [V₁, sepVal, γ₁, tuB, tvB]
  have hV2f : V₂ false = 1 / 128 := by norm_num [V₂, sepVal, Fin.sum_univ_two, γ₂, tuA, tvA]
  have hV2t : V₂ true = 1 / 64 := by norm_num [V₂, sepVal, Fin.sum_univ_two, γ₂, tuB, tvB]
  have hopt1 : ∀ S : Finset Bool, S.card ≤ 1 →
      allocationValue V₁ cComp S ≤ allocationValue V₁ cComp {false} := by
    intro S hS
    refine (budget_allocation_optimal V₁ cComp 1 {false} (by simp) ?_ ?_ (Or.inl (by simp)) S hS).2
    · intro a ha; rw [Finset.mem_singleton.mp ha, hV1f]; norm_num [cComp]
    · intro a ha b hb
      rw [Finset.mem_singleton.mp ha]
      cases b
      · exact (hb (Finset.mem_singleton_self false)).elim
      · rw [hV1t, hV1f]; norm_num
  have hopt2 : ∀ S : Finset Bool, S.card ≤ 1 →
      allocationValue V₂ cComp S ≤ allocationValue V₂ cComp {true} := by
    intro S hS
    refine (budget_allocation_optimal V₂ cComp 1 {true} (by simp) ?_ ?_ (Or.inl (by simp)) S hS).2
    · intro a ha; rw [Finset.mem_singleton.mp ha, hV2t]; norm_num [cComp]
    · intro a ha b hb
      rw [Finset.mem_singleton.mp ha]
      cases b
      · rw [hV2f, hV2t]; norm_num
      · exact (hb (Finset.mem_singleton_self true)).elim
  have hlA1 := empVal_tendsto γ₁ htuA1 htvA1 hclk hclk hfreq
    (fun _ => hlim tuA 0) (fun _ => hlim tvA 0)
  have hlB1 := empVal_tendsto γ₁ htuB1 htvB1 hclk hclk hfreq
    (fun _ => hlim tuB 0) (fun _ => hlim tvB 0)
  have hlA2 := empVal_tendsto γ₂ htuA htvA hclk hclk hfreq (hlim tuA) (hlim tvA)
  have hlB2 := empVal_tendsto γ₂ htuB htvB hclk hclk hfreq (hlim tuB) (hlim tvB)
  have h1B_lt : sepVal γ₁ (1 / 2) (1 - (1 / 2 : ℝ)) (fun _ => tuB 0) (fun _ => tvB 0) < cComp := by
    norm_num [sepVal, γ₁, cComp, tuB, tvB]
  have h1A_gt : cComp < sepVal γ₁ (1 / 2) (1 - (1 / 2 : ℝ)) (fun _ => tuA 0) (fun _ => tvA 0) := by
    norm_num [sepVal, γ₁, cComp, tuA, tvA]
  have h2A_gt : cComp < sepVal γ₂ (1 / 2) (1 - (1 / 2 : ℝ)) tuA tvA := by
    norm_num [sepVal, Fin.sum_univ_two, γ₂, cComp, tuA, tvA]
  have h2_win : sepVal γ₂ (1 / 2) (1 - (1 / 2 : ℝ)) tuA tvA <
      sepVal γ₂ (1 / 2) (1 - (1 / 2 : ℝ)) tuB tvB := by
    norm_num [sepVal, Fin.sum_univ_two, γ₂, tuA, tvA, tuB, tvB]
  have h1A_ltG : sepVal γ₁ (1 / 2) (1 - (1 / 2 : ℝ)) (fun _ => tuA 0) (fun _ => tvA 0) < cGate := by
    norm_num [sepVal, γ₁, cGate, tuA, tvA]
  have h1B_ltG : sepVal γ₁ (1 / 2) (1 - (1 / 2 : ℝ)) (fun _ => tuB 0) (fun _ => tvB 0) < cGate := by
    norm_num [sepVal, γ₁, cGate, tuB, tvB]
  have h2A_ltG : sepVal γ₂ (1 / 2) (1 - (1 / 2 : ℝ)) tuA tvA < cGate := by
    norm_num [sepVal, Fin.sum_univ_two, γ₂, cGate, tuA, tvA]
  have h2B_eq : sepVal γ₂ (1 / 2) (1 - (1 / 2 : ℝ)) tuB tvB = 1 / 64 := by
    norm_num [sepVal, Fin.sum_univ_two, γ₂, tuB, tvB]
  have h2B_gtG : cGate < sepVal γ₂ (1 / 2) (1 - (1 / 2 : ℝ)) tuB tvB := by
    rw [h2B_eq]; norm_num [cGate]
  have hfloor : (1 / 3 : ℝ) <
      gateFloor 8 16 cGate (sepVal γ₂ (1 / 2) (1 - (1 / 2 : ℝ)) tuB tvB) := by
    rw [h2B_eq]
    unfold gateFloor
    have hcalc : min ((8 : ℝ) - 4) (8 * 16 * ((1 / 64 - cGate) / 2)) = 1 / 4 := by norm_num [cGate]
    rw [hcalc]
    have hgt : (1 / 3 : ℝ) ^ 2 < 2 * (1 / 4 : ℝ) / (4 + 1 / 4) := by norm_num
    exact Real.lt_sqrt_of_sq_lt hgt
  have hignB := (gate_ignites_and_persists (η := 1) (r := 8) (β := 16) (c := cGate) (k₀ := 1 / 100)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) hlB2 h2B_gtG).2
  refine ⟨zuA, zvA, zuB, zvB, fun h n => ⟨?_, ?_, ?_, ?_⟩,
    fun h => ⟨hlim tuA h, hlim tvA h, hlim tuB h, hlim tvB h⟩,
    ⟨by norm_num [allocationValue, sepVal],
     by norm_num [allocationValue, sepVal], hopt1⟩,
    ⟨by norm_num [allocationValue, sepVal, Fin.sum_univ_two],
     by norm_num [allocationValue, sepVal, Fin.sum_univ_two], hopt2⟩,
    ?_,
    ⟨gate_dissolves (by norm_num) (by norm_num) (by norm_num) (by norm_num) hlA1 h1A_ltG,
     gate_dissolves (by norm_num) (by norm_num) (by norm_num) (by norm_num) hlB1 h1B_ltG,
     gate_dissolves (by norm_num) (by norm_num) (by norm_num) (by norm_num) hlA2 h2A_ltG,
     hignB.mono fun _ h => lt_of_lt_of_le hfloor h.1,
     fun n => (gate_zero_and_frozen_control 1 8 16 cGate (1 / 100) (by norm_num) _ n).2⟩⟩
  · exact binary (by linarith [(abs_le.mp (htuA h)).1]) (by linarith [(abs_le.mp (htuA h)).2]) n
  · exact binary (by linarith [(abs_le.mp (htvA h)).1]) (by linarith [(abs_le.mp (htvA h)).2]) n
  · exact binary (by linarith [(abs_le.mp (htuB h)).1]) (by linarith [(abs_le.mp (htuB h)).2]) n
  · exact binary (by linarith [(abs_le.mp (htvB h)).1]) (by linarith [(abs_le.mp (htvB h)).2]) n
  · filter_upwards [hlB1.eventually (gt_mem_nhds h1B_lt),
      hlA1.eventually (lt_mem_nhds h1A_gt),
      hlA2.eventually (lt_mem_nhds h2A_gt),
      (hlB2.sub hlA2).eventually (lt_mem_nhds (sub_pos.mpr h2_win))] with n h1 h2 h3 h4
    exact ⟨h1, h2, h3, by linarith⟩

end

open Foundation.Meta

def node_bank_field_on_spine : NodeMeta :=
  { decl := ``bank_field_on_spine, rung := 0, kind := .proven, root := .spine,
    title := "Composite multi-horizon Clifford Mother energy equals unit-amplitude spine energy",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_bank_field_value : NodeMeta :=
  { decl := ``bank_field_value, rung := 0, kind := .proven, root := .rooted,
    title := "Composite Clifford Mother energy decomposes into discounted per-horizon alignment fields",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_bank_capital_identity : NodeMeta :=
  { decl := ``bank_capital_identity, rung := 0, kind := .proven, root := .spine,
    title := "Discounted multi-horizon quadratic capital equals composite spine capital and risk ceiling",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_bank_bulk_eq_freeCapital_unit : NodeMeta :=
  { decl := ``bank_bulk_eq_freeCapital_unit, rung := 0, kind := .proven, root := .spine,
    title := "At unit horizon weights the composite graph bulk CLR free capital equals summed horizon capital",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_bank_ascent : NodeMeta :=
  { decl := ``bank_ascent, rung := 0, kind := .proven, root := .rooted,
    title := "Simultaneous multi-horizon update keeps all pairs turning and recovers at least 3/16 of discounted risk",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_bank_work_balance : NodeMeta :=
  { decl := ``bank_work_balance, rung := 0, kind := .proven, root := .rooted,
    title := "Multi-horizon bulk balance separates observation work, internal ascent and Bessel premiums",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_split_value_identity : NodeMeta :=
  { decl := ``split_value_identity, rung := 0, kind := .proven, root := .rooted,
    title := "Exact multi-horizon split benefit equals harmonic separation value plus tracking difference less price",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_split_break_even : NodeMeta :=
  { decl := ``split_break_even, rung := 0, kind := .proven, root := .rooted,
    title := "At rotating centers splitting beats merging iff price is strictly below discounted separation value",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_bulk_split_balance : NodeMeta :=
  { decl := ``bulk_split_balance, rung := 0, kind := .proven, root := .rooted,
    title := "Bulk CLR split benefit retains the exact weighted Bessel maintenance difference",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_rare_outlier_bound : NodeMeta :=
  { decl := ``rare_outlier_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "Harmonic visit weight caps separation value at one eighth of the smaller frequency times total weight",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_outlier_unprofitable : NodeMeta :=
  { decl := ``outlier_unprofitable, rung := 0, kind := .proven, root := .rooted,
    title := "Below the harmonic frequency floor merging strictly beats splitting for every admissible future",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_lagCell_causal : NodeMeta :=
  { decl := ``lagCell_causal, rung := 0, kind := .proven, root := .mathematics,
    title := "Multi-horizon stream matches and living cells depend strictly on earlier observations",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_lagCell_zero_eq_cell : NodeMeta :=
  { decl := ``lagCell_zero_eq_cell, rung := 0, kind := .proven, root := .mathematics,
    title := "Lag-zero chronological replay agrees unconditionally with single-step Formation replay",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_lagEvidence_bound : NodeMeta :=
  { decl := ``lagEvidence_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "Each completed cycle contracts prediction risk geometrically across every future lag",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_lagReturn_step : NodeMeta :=
  { decl := ``lagReturn_step, rung := 0, kind := .proven, root := .mathematics,
    title := "On a periodic stream lag-h replay equals one incremental living update at every lag",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_pulse_collision_resolved : NodeMeta :=
  { decl := ``pulse_collision_resolved, rung := 0, kind := .proven, root := .rooted,
    title := "Horizon-2 living banks break the pulse register collision and justify the split missed at horizon 1",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_horizon_hierarchy_obstruction : NodeMeta :=
  { decl := ``horizon_hierarchy_obstruction, rung := 0, kind := .proven, root := .mathematics,
    title := "Every finite horizon collides on metronome(H+2) while horizon H+1 separates the next bit",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_empVal_tendsto : NodeMeta :=
  { decl := ``empVal_tendsto, rung := 0, kind := .proven, root := .mathematics,
    title := "Empirical separation value from living multi-horizon oscillators converges to true separation value",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_noisy_split_or_merge : NodeMeta :=
  { decl := ``noisy_split_or_merge, rung := 0, kind := .proven, root := .mathematics,
    title := "Noisy living oscillators eventually split above price and merge below price",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_almost_sure_valuation : NodeMeta :=
  { decl := ``almost_sure_valuation, rung := 0, kind := .proven, root := .mathematics,
    title := "Pairwise-independent observations per cue and lag yield almost-sure optimal split/merge decisions",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_reversible_split_merge : NodeMeta :=
  { decl := ``reversible_split_merge, rung := 0, kind := .proven, root := .mathematics,
    title := "Empirical separation value reverses across regime switches without resetting oscillators or counts",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_knife_edge_boundary : NodeMeta :=
  { decl := ``knife_edge_boundary, rung := 0, kind := .proven, root := .mathematics,
    title := "At exact break-even arbitrarily small contrast perturbations flip the split/merge test",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_gate_is_spine_clr_gradient : NodeMeta :=
  { decl := ``gate_is_spine_clr_gradient, rung := 0, kind := .proven, root := .spine,
    title := "The living memory-partition gate obeys Spine.clr, descends von Mises potential and follows bulk CLR mobility gradient",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_gate_invariant_pos_bounded : NodeMeta :=
  { decl := ``gate_invariant_pos_bounded, rung := 0, kind := .proven, root := .rooted,
    title := "Under CFL the living Bessel CLR gate preserves strict positivity and boundedness for all surplus streams",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_gate_zero_and_frozen_control : NodeMeta :=
  { decl := ``gate_zero_and_frozen_control, rung := 0, kind := .proven, root := .rooted,
    title := "Zero gate cannot self-ignite and frozen-bond control stays permanently immobile",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_gate_dissolves : NodeMeta :=
  { decl := ``gate_dissolves, rung := 0, kind := .proven, root := .rooted,
    title := "Below slot price the living Bessel CLR memory gate dissolves geometrically to zero",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_gate_ignites_and_persists : NodeMeta :=
  { decl := ``gate_ignites_and_persists, rung := 0, kind := .proven, root := .rooted,
    title := "Above slot price the living Bessel CLR memory gate ignites in finite time and persists above threshold",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_gate_reversible_after_switch : NodeMeta :=
  { decl := ``gate_reversible_after_switch, rung := 0, kind := .proven, root := .rooted,
    title := "Conditional tail recovery of the living Bessel CLR memory gate without reset",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_empirical_gate_reversibility : NodeMeta :=
  { decl := ``empirical_gate_reversibility, rung := 0, kind := .proven, root := .rooted,
    title := "Composed empirical valuation and living Bessel CLR gate recover post-switch regimes without reset",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_switched_stream_gate_witness : NodeMeta :=
  { decl := ``switched_stream_gate_witness, rung := 0, kind := .proven, root := .rooted,
    title := "Concrete switched binary streams cross the threshold in both directions on one living Bessel CLR gate",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_budget_allocation_optimal : NodeMeta :=
  { decl := ``budget_allocation_optimal, rung := 0, kind := .proven, root := .mathematics,
    title := "Feasible profitable top-value subsets filling the cap or taking all profitable splits maximize additive net value",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_physical_budget_allocation_optimal : NodeMeta :=
  { decl := ``physical_budget_allocation_optimal, rung := 0, kind := .proven, root := .rooted,
    title := "Feasible top-value subsets filling the cap or taking all profitable splits maximize additive centered split benefit",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_noisy_budget_winner : NodeMeta :=
  { decl := ``noisy_budget_winner, rung := 0, kind := .proven, root := .mathematics,
    title := "Living multi-horizon oscillators eventually rank and certify profitability of the stronger split",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_myopic_vs_horizon_witness : NodeMeta :=
  { decl := ``myopic_vs_horizon_witness, rung := 0, kind := .proven, root := .rooted,
    title := "Binary-stream witness separates budget-1 myopic-vs-horizon-2 purchase reversal and upward Bessel CLR gate ignition",
    paper := "DirectedMultiAttractorLearning.lean" }

end Foundation.Rung0.DirectedMultiAttractorLearning.Valuation

namespace Foundation.Rung0.DirectedMultiAttractorLearning.Autonomy
open Filter Topology Observation Formation Valuation
noncomputable section

/-! ## Part 1: Autonomous noisy context-tree discovery from one raw binary stream

Causal suffix-extension counters `occChild` read strictly earlier bits `< n`
from a single unlabelled binary stream `x : Formation.Stream`, feed chronological
future signs into `Observation.learn` (still rotating throughout), and evaluate
the empirical separation score `splitScore` without supplying cue labels,
periods, or exact deterministic consistency. -/

/-- General consistency of `Observation.learn` for any limiting sample mean `t : ℝ`:
the living oscillator converges to `clip t` (coinciding with `t` whenever `|t| ≤ 1/4`,
and explicitly clipping stronger contrasts to `±1/4`). -/
theorem consistent_clip {z : ℕ → ℝ} {t : ℝ} (hz : Tendsto (mean z) atTop (𝓝 t)) :
    Tendsto (fun n => risk (clip t) (learn z n)) atTop (𝓝 0) ∧
    Tendsto (fun n => (learn z n).x) atTop (𝓝 (clip t)) := by
  have hc : Tendsto (fun n => clip (mean z (n + 1))) atTop (𝓝 (clip t)) := by
    have hcont : Continuous clip := by unfold clip; fun_prop
    exact (hcont.tendsto t).comp (hz.comp (tendsto_add_atTop_nat 1))
  have he : Tendsto (fun n => 10 * (clip (mean z (n + 1)) - clip t) ^ 2) atTop (𝓝 0) := by
    simpa using ((hc.sub_const (clip t)).pow 2).const_mul 10
  have hlim : Tendsto (fun n => risk (clip t) (learn z n)) atTop (𝓝 0) := by
    refine Metric.tendsto_nhds.mpr fun ε hε => ?_
    obtain ⟨N, hb⟩ := eventually_atTop.1 (he.eventually (gt_mem_nhds
      (show (0 : ℝ) < (ε / 2) / 5 by positivity)))
    have hdec := (tendsto_pow_atTop_nhds_zero_of_lt_one
      (show (0 : ℝ) ≤ 4 / 5 by norm_num) (by norm_num)).mul_const (risk (clip t) (learn z N))
    rw [zero_mul] at hdec
    obtain ⟨M, hd⟩ := eventually_atTop.1 (hdec.eventually
      (gt_mem_nhds (show (0 : ℝ) < ε / 2 by positivity)))
    refine eventually_atTop.2 ⟨N + M, fun n hn => ?_⟩
    obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le (show N ≤ n by omega)
    rw [Real.dist_eq, sub_zero, abs_of_nonneg (by unfold risk; positivity)]
    have hsmall : (4 / 5 : ℝ) ^ k * risk (clip t) (learn z N) < ε / 2 := hd k (by omega)
    linarith [tail_bound z (clip t) (ε / 2) N (fun i hi => (hb i hi).le) k]
  refine ⟨hlim, tendsto_iff_dist_tendsto_zero.mpr ?_⟩
  refine squeeze_zero (g := fun n => Real.sqrt (risk (clip t) (learn z n)))
    (fun _ => dist_nonneg) (fun n => ?_) (by simpa using hlim.sqrt)
  rw [Real.dist_eq]
  apply Real.le_sqrt_of_sq_le
  rw [sq_abs]
  exact le_add_of_nonneg_right (sq_nonneg _)

/-- Causal occurrence set of extended suffix `b :: w` with completed lag-`h`
continuation strictly before time `n`. -/
def occChild (x : Formation.Stream) (n d : ℕ) (b : Bool) (w : Fin d → Bool) (h : ℕ) : Finset ℕ :=
  (Finset.range (n - (d + 1) - h)).filter fun j => x j = b ∧ word x d (j + 1) = w

/-- Chronological lag-`h` replay sequence for child suffix `b :: w` at time `n`. -/
def childChron (x : Formation.Stream) (n d : ℕ) (b : Bool) (w : Fin d → Bool) (h k : ℕ) : ℝ :=
  let l := (occChild x n d b w h).sort (· ≤ ·)
  if hk : k < l.length then Formation.sign (x (l[k] + (d + 1) + h)) else 0

/-- Living directed oscillator cell fed chronologically by all completed raw-stream
occurrences of `b :: w` at future lag `h`. -/
def childCell (x : Formation.Stream) (n d : ℕ) (b : Bool) (w : Fin d → Bool) (h : ℕ) : State :=
  learn (childChron x n d b w h) (occChild x n d b w h).card

/-- Multi-horizon living bank for child suffix `b :: w`. -/
def childBank (H : ℕ) (x : Formation.Stream) (n d : ℕ) (b : Bool) (w : Fin d → Bool) :
    Valuation.HorizonBank H :=
  fun h => childCell x n d b w h.val

/-- Raw-stream empirical multi-horizon split score for extending suffix `w` by one
older bit (`false` vs `true`) at time `n`, with zero-visit convention `p = 0`. -/
def splitScore {H : ℕ} (γ : Fin H → ℝ) (x : Formation.Stream) (n d : ℕ) (w : Fin d → Bool) : ℝ :=
  let N₀ := (occChild x n d false w 0).card
  let N₁ := (occChild x n d true w 0).card
  let p := empFreq (fun _ => N₀) (fun _ => N₁) 0
  p * (1 - p) / 2 *
    ∑ h : Fin H, γ h * ((childCell x n d false w h.val).x - (childCell x n d true w h.val).x) ^ 2

private lemma learn_congr_aut {z₁ z₂ : ℕ → ℝ} {n : ℕ} (h : ∀ k < n, z₁ k = z₂ k) :
    learn z₁ n = learn z₂ n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [learn, learn, ih (fun k hk => h k (Nat.lt_succ_of_lt hk))]
    have hm : mean z₁ (n + 1) = mean z₂ (n + 1) := by
      unfold mean
      congr 1
      refine Finset.sum_congr rfl fun k hk => h k (Finset.mem_range.mp hk)
    rw [hm]

/-- **Strict causality of raw-stream context-tree discovery.** Every occurrence set,
living child oscillator, and empirical split score at time `n` depends exclusively
on stream indices strictly below `n`. -/
theorem splitScore_causal {H : ℕ} (γ : Fin H → ℝ) {x y : Formation.Stream} (n d : ℕ)
    (w : Fin d → Bool) (hxy : ∀ k < n, x k = y k) :
    (∀ b h, occChild x n d b w h = occChild y n d b w h ∧
      childCell x n d b w h = childCell y n d b w h) ∧
    splitScore γ x n d w = splitScore γ y n d w := by
  have hocc : ∀ b h, occChild x n d b w h = occChild y n d b w h := by
    intro b h
    unfold occChild
    refine Finset.filter_congr fun j hj => ?_
    have hjlt := Finset.mem_range.mp hj
    have hxj : x j = y j := hxy j (by omega)
    have hword : word x d (j + 1) = word y d (j + 1) := by
      funext k; unfold word; exact hxy _ (by omega)
    rw [hxj, hword]
  have hcell : ∀ b h, childCell x n d b w h = childCell y n d b w h := by
    intro b h
    unfold childCell
    rw [hocc b h]
    refine learn_congr_aut fun k hk => ?_
    unfold childChron
    rw [hocc b h]
    have hlen : ((occChild y n d b w h).sort (· ≤ ·)).length = (occChild y n d b w h).card :=
      Finset.length_sort (· ≤ ·)
    have hk' : k < ((occChild y n d b w h).sort (· ≤ ·)).length := hlen.symm ▸ hk
    simp only [dif_pos hk']
    have hmem : ((occChild y n d b w h).sort (· ≤ ·))[k] ∈ occChild y n d b w h :=
      (Finset.mem_sort (· ≤ ·)).mp (List.getElem_mem hk')
    have hlt := Finset.mem_range.mp (Finset.mem_filter.mp hmem).1
    rw [hxy _ (by omega)]
  refine ⟨fun b h => ⟨hocc b h, hcell b h⟩, ?_⟩
  unfold splitScore
  simp only [hocc, hcell]

private lemma filter_range_eq_image_nth (P : ℕ → Prop) [DecidablePred P]
    (hinf : Set.Infinite {j | P j}) (m : ℕ) :
    (Finset.range m).filter P = (Finset.range (((Finset.range m).filter P).card)).image (Nat.nth P) := by
  have hcount : Nat.count P m = ((Finset.range m).filter P).card := by
    rw [Nat.count_eq_card_filter_range]
  ext j
  simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_image]
  constructor
  · rintro ⟨hjm, hPj⟩
    refine ⟨Nat.count P j, ?_, Nat.nth_count hPj⟩
    rw [← hcount]
    exact Nat.count_strict_mono hPj hjm
  · rintro ⟨k, hk, rfl⟩
    refine ⟨?_, Nat.nth_mem_of_infinite hinf k⟩
    by_contra! hge
    have hle : Nat.count P m ≤ Nat.count P (Nat.nth P k) := Nat.count_monotone P hge
    rw [Nat.count_nth_of_infinite hinf, hcount] at hle
    omega

private lemma filter_range_sort_eq_map_nth (P : ℕ → Prop) [DecidablePred P]
    (hinf : Set.Infinite {j | P j}) (m : ℕ) :
    ((Finset.range m).filter P).sort (· ≤ ·) =
      (List.range (((Finset.range m).filter P).card)).map (Nat.nth P) := by
  have hmono : StrictMono (Nat.nth P) := Nat.nth_strictMono hinf
  have h1 : (((Finset.range m).filter P).sort (· ≤ ·)).Pairwise (· < ·) :=
    (Finset.sortedLT_sort _).pairwise
  have h2 : ((List.range (((Finset.range m).filter P).card)).map (Nat.nth P)).Pairwise (· < ·) := by
    rw [List.pairwise_map]
    exact List.pairwise_lt_range.imp fun h => hmono h
  apply List.Pairwise.eq_of_mem_iff h1 h2
  intro a
  rw [Finset.mem_sort, List.mem_map]
  conv_lhs => rw [filter_range_eq_image_nth P hinf m, Finset.mem_image]
  simp only [Finset.mem_range, List.mem_range]

private lemma replay_filter_tendsto (P : ℕ → Prop) [DecidablePred P] (f : ℕ → ℝ) (t : ℝ)
    (hcard : Tendsto (fun m => ((Finset.range m).filter P).card) atTop atTop)
    (havg : Tendsto (fun m => (∑ j ∈ (Finset.range m).filter P, f j) /
      (((Finset.range m).filter P).card : ℝ)) atTop (𝓝 t)) :
    let replay (m : ℕ) : State :=
      let S := (Finset.range m).filter P
      let l := S.sort (· ≤ ·)
      learn (fun k => if hk : k < l.length then f l[k] else 0) S.card
    Tendsto (fun m => risk (clip t) (replay m)) atTop (𝓝 0) ∧
    Tendsto (fun m => (replay m).x) atTop (𝓝 (clip t)) := by
  dsimp only
  have hinf : Set.Infinite {j | P j} := by
    intro hfin
    obtain ⟨B, hB⟩ := hfin.bddAbove
    obtain ⟨m, hm⟩ := (hcard.eventually (eventually_gt_atTop (B + 1))).exists
    have hsub : (Finset.range m).filter P ⊆ Finset.range (B + 1) := by
      intro j hj
      exact Finset.mem_range.mpr (Nat.lt_succ_of_le (hB (Finset.mem_filter.mp hj).2))
    have hle := Finset.card_le_card hsub
    rw [Finset.card_range] at hle
    omega
  have hmono : StrictMono (Nat.nth P) := Nat.nth_strictMono hinf
  have hmean : Tendsto (mean (fun k => f (Nat.nth P k))) atTop (𝓝 t) := by
    have hstep : Tendsto (fun K : ℕ => Nat.nth P (K - 1) + 1) atTop atTop :=
      tendsto_atTop_mono (f := fun K : ℕ => K - 1)
        (fun K => Nat.le_succ_of_le (hmono.id_le (K - 1)))
        (tendsto_atTop_atTop.mpr fun N => ⟨N + 1, fun K hK => by omega⟩)
    have hcomp := havg.comp hstep
    refine hcomp.congr' ?_
    filter_upwards [eventually_ge_atTop 1] with K hK
    dsimp only [Function.comp_def, mean]
    have hset : (Finset.range (Nat.nth P (K - 1) + 1)).filter P =
        (Finset.range K).image (Nat.nth P) := by
      ext j
      simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_image]
      constructor
      · rintro ⟨hjl, hPj⟩
        refine ⟨Nat.count P j, ?_, Nat.nth_count hPj⟩
        have hle : Nat.nth P (Nat.count P j) ≤ Nat.nth P (K - 1) := by
          rw [Nat.nth_count hPj]; omega
        have := hmono.le_iff_le.mp hle
        omega
      · rintro ⟨i, hi, rfl⟩
        refine ⟨?_, Nat.nth_mem_of_infinite hinf i⟩
        have := hmono.monotone (show i ≤ K - 1 by omega)
        omega
    rw [hset, Finset.card_image_of_injective _ hmono.injective, Finset.card_range,
      Finset.sum_image (fun a _ b _ hab => hmono.injective hab)]
  obtain ⟨hrisk, hx⟩ := consistent_clip hmean
  have heq : ∀ m,
      learn (fun k => if hk : k < (((Finset.range m).filter P).sort (· ≤ ·)).length
        then f ((((Finset.range m).filter P).sort (· ≤ ·))[k]) else 0)
        ((Finset.range m).filter P).card =
      learn (fun k => f (Nat.nth P k)) ((Finset.range m).filter P).card := by
    intro m
    refine learn_congr_aut fun k hk => ?_
    have hsort := filter_range_sort_eq_map_nth P hinf m
    have hlen : (((Finset.range m).filter P).sort (· ≤ ·)).length =
        ((Finset.range m).filter P).card := Finset.length_sort (· ≤ ·)
    have hk' : k < (((Finset.range m).filter P).sort (· ≤ ·)).length := hlen.symm ▸ hk
    simp only [dif_pos hk']
    have hget : (((Finset.range m).filter P).sort (· ≤ ·))[k]'hk' = Nat.nth P k := by
      have : ∀ (l : List ℕ) (hl : l = (List.range (((Finset.range m).filter P).card)).map (Nat.nth P))
          (hk1 : k < l.length), l[k]'hk1 = Nat.nth P k := by
        rintro _ rfl hk1
        simp
      exact this _ hsort hk'
    rw [hget]
  constructor
  · exact (hrisk.comp hcard).congr (fun m => by dsimp only [Function.comp_def]; rw [heq m])
  · exact (hx.comp hcard).congr (fun m => by dsimp only [Function.comp_def]; rw [heq m])

/-- **Raw-stream child cell consistency.** Whenever an extended suffix `b :: w`
occurs unboundedly often in a raw binary stream `x` and its lag-`h` empirical
conditional sign average converges to `t`, the living oscillator `childCell`
converges to `clip t` while continuing to turn. -/
theorem raw_childCell_consistent (x : Formation.Stream) (d : ℕ) (b : Bool)
    (w : Fin d → Bool) (h : ℕ) (t : ℝ)
    (hcard : Tendsto (fun n => (occChild x n d b w h).card) atTop atTop)
    (havg : Tendsto (fun n => (∑ j ∈ occChild x n d b w h, Formation.sign (x (j + (d + 1) + h))) /
      ((occChild x n d b w h).card : ℝ)) atTop (𝓝 t)) :
    Tendsto (fun n => risk (clip t) (childCell x n d b w h)) atTop (𝓝 0) ∧
    Tendsto (fun n => (childCell x n d b w h).x) atTop (𝓝 (clip t)) := by
  let P : ℕ → Prop := fun j => x j = b ∧ word x d (j + 1) = w
  let f : ℕ → ℝ := fun j => Formation.sign (x (j + (d + 1) + h))
  have hshift : ∀ m, occChild x (m + (d + 1) + h) d b w h = (Finset.range m).filter P := by
    intro m; unfold occChild P
    have : m + (d + 1) + h - (d + 1) - h = m := by omega
    rw [this]
  have hcard' : Tendsto (fun m => ((Finset.range m).filter P).card) atTop atTop := by
    have h1 := hcard.comp (tendsto_add_atTop_nat ((d + 1) + h))
    refine h1.congr fun m => ?_
    dsimp only [Function.comp_def]
    rw [show m + (d + 1 + h) = m + (d + 1) + h by omega, hshift m]
  have havg' : Tendsto (fun m => (∑ j ∈ (Finset.range m).filter P, f j) /
      (((Finset.range m).filter P).card : ℝ)) atTop (𝓝 t) := by
    have h1 := havg.comp (tendsto_add_atTop_nat ((d + 1) + h))
    refine h1.congr fun m => ?_
    dsimp only [Function.comp_def, f]
    rw [show m + (d + 1 + h) = m + (d + 1) + h by omega, hshift m]
  obtain ⟨hr, hx⟩ := replay_filter_tendsto P f t hcard' havg'
  have hsub : Tendsto (fun n => n - (d + 1) - h) atTop atTop :=
    tendsto_atTop_atTop.mpr fun M => ⟨M + (d + 1) + h, fun n hn => by omega⟩
  exact ⟨hr.comp hsub, hx.comp hsub⟩

/-- **Autonomous noisy context-tree splitting consistency.** Directly from one raw
binary stream `x`, if both extensions `false :: w` and `true :: w` occur
unboundedly often, their relative frequency converges to `p`, and their raw
conditional lag-`h` sign averages converge to `t₀ h` and `t₁ h`, then `splitScore`
converges to `sepVal` on the clipped profiles (exact `sepVal` whenever `|t₀|, |t₁| ≤ 1/4`)
and eventually certifies splitting above break-even `c` and stopping below `c`. -/
theorem noisy_tree_consistency {H : ℕ} (γ : Fin H → ℝ) (x : Formation.Stream)
    (d : ℕ) (w : Fin d → Bool) (p : ℝ) (t₀ t₁ : Profile H)
    (hcard0 : ∀ h : Fin H, Tendsto (fun n => (occChild x n d false w h.val).card) atTop atTop)
    (hcard1 : ∀ h : Fin H, Tendsto (fun n => (occChild x n d true w h.val).card) atTop atTop)
    (hfreq : Tendsto (fun n => empFreq (fun _ => (occChild x n d false w 0).card)
      (fun _ => (occChild x n d true w 0).card) 0) atTop (𝓝 p))
    (havg0 : ∀ h : Fin H, Tendsto (fun n =>
      (∑ j ∈ occChild x n d false w h.val, Formation.sign (x (j + (d + 1) + h.val))) /
      ((occChild x n d false w h.val).card : ℝ)) atTop (𝓝 (t₀ h)))
    (havg1 : ∀ h : Fin H, Tendsto (fun n =>
      (∑ j ∈ occChild x n d true w h.val, Formation.sign (x (j + (d + 1) + h.val))) /
      ((occChild x n d true w h.val).card : ℝ)) atTop (𝓝 (t₁ h))) (c : ℝ) :
    let V := sepVal γ p (1 - p) (fun h => clip (t₀ h)) (fun h => clip (t₁ h))
    Tendsto (fun n => splitScore γ x n d w) atTop (𝓝 V) ∧
    (c < V → ∀ᶠ n in atTop, c < splitScore γ x n d w) ∧
    (V < c → ∀ᶠ n in atTop, splitScore γ x n d w < c) ∧
    (bankAdmissible t₀ → bankAdmissible t₁ → V = sepVal γ p (1 - p) t₀ t₁) := by
  dsimp only
  have hfr : Tendsto (fun n => empFreq (fun _ => (occChild x n d false w 0).card)
      (fun _ => (occChild x n d true w 0).card) 0 *
      (1 - empFreq (fun _ => (occChild x n d false w 0).card)
      (fun _ => (occChild x n d true w 0).card) 0) / 2) atTop (𝓝 (p * (1 - p) / 2)) :=
    (hfreq.mul (tendsto_const_nhds.sub hfreq)).div_const 2
  have hterm : ∀ h : Fin H, Tendsto (fun n =>
      γ h * ((childCell x n d false w h.val).x - (childCell x n d true w h.val).x) ^ 2)
      atTop (𝓝 (γ h * (clip (t₀ h) - clip (t₁ h)) ^ 2)) := by
    intro h
    have l0 := (raw_childCell_consistent x d false w h.val (t₀ h) (hcard0 h) (havg0 h)).2
    have l1 := (raw_childCell_consistent x d true w h.val (t₁ h) (hcard1 h) (havg1 h)).2
    exact ((l0.sub l1).pow 2).const_mul (γ h)
  have hlim : Tendsto (fun n => splitScore γ x n d w) atTop
      (𝓝 (sepVal γ p (1 - p) (fun h => clip (t₀ h)) (fun h => clip (t₁ h)))) := by
    have hprod := hfr.mul (tendsto_finsetSum Finset.univ fun h _ => hterm h)
    have heq : p * (1 - p) / 2 * ∑ h : Fin H, γ h * (clip (t₀ h) - clip (t₁ h)) ^ 2 =
        sepVal γ p (1 - p) (fun h => clip (t₀ h)) (fun h => clip (t₁ h)) := by
      unfold sepVal; ring
    rw [heq] at hprod
    exact hprod
  refine ⟨hlim, fun hgt => hlim.eventually (lt_mem_nhds hgt),
    fun hlt => hlim.eventually (gt_mem_nhds hlt), fun h0 h1 => ?_⟩
  have hcl : ∀ (t : Profile H), bankAdmissible t → (fun h => clip (t h)) = t := by
    intro t ht; funext h; unfold clip
    rw [min_eq_right (abs_le.mp (ht h)).2, max_eq_right (by linarith [(abs_le.mp (ht h)).1])]
  rw [hcl t₀ h0, hcl t₁ h1]

/-! ### Periodic ergodic averages and zero-density perturbations -/

private lemma periodic_sum_div_tendsto {P : ℕ} (hP : 0 < P) (g : ℕ → ℝ)
    (hper : ∀ j, g (j + P) = g j) :
    Tendsto (fun m : ℕ => (∑ j ∈ Finset.range m, g j) / (m : ℝ)) atTop
      (𝓝 ((∑ r ∈ Finset.range P, g r) / (P : ℝ))) := by
  have hshift : ∀ q r, g (q * P + r) = g r := by
    intro q r
    induction q with
    | zero => simp
    | succ q ihq =>
      rw [show (q + 1) * P + r = (q * P + r) + P by ring, hper, ihq]
  have hblock : ∀ q : ℕ, ∑ j ∈ Finset.range (q * P), g j = (q : ℝ) * ∑ r ∈ Finset.range P, g r := by
    intro q
    induction q with
    | zero => simp
    | succ q ih =>
      rw [Nat.succ_mul, Finset.sum_range_add, ih]
      simp only [hshift, Nat.cast_add, Nat.cast_one]
      ring
  have hbound : ∃ M : ℝ, 0 ≤ M ∧ ∀ m : ℕ,
      |∑ j ∈ Finset.range (m % P), g (m / P * P + j)| ≤ M := by
    refine ⟨∑ r ∈ Finset.range P, |g r|, Finset.sum_nonneg fun _ _ => abs_nonneg _, fun m => ?_⟩
    calc |∑ j ∈ Finset.range (m % P), g (m / P * P + j)|
        ≤ ∑ j ∈ Finset.range (m % P), |g (m / P * P + j)| := Finset.abs_sum_le_sum_abs _ _
      _ = ∑ j ∈ Finset.range (m % P), |g j| := Finset.sum_congr rfl fun j _ => by rw [hshift]
      _ ≤ ∑ r ∈ Finset.range P, |g r| :=
          Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono (Nat.mod_lt m hP).le)
            (fun _ _ _ => abs_nonneg _)
  obtain ⟨M, hMnn, hM⟩ := hbound
  set L := (∑ r ∈ Finset.range P, g r) / (P : ℝ)
  have hPpos : (0 : ℝ) < P := by exact_mod_cast hP
  refine Metric.tendsto_nhds.mpr fun ε hε => ?_
  have hB : ∃ B : ℝ, 0 ≤ B ∧ ∀ m ≥ 1,
      |(∑ j ∈ Finset.range m, g j) / (m : ℝ) - L| ≤ B / (m : ℝ) := by
    refine ⟨M + (P : ℝ) * |L|, by positivity, fun m hm => ?_⟩
    have hmpos : (0 : ℝ) < m := by exact_mod_cast (show 0 < m by omega)
    have hdiv : m = m / P * P + m % P := (Nat.div_add_mod' m P).symm
    have hsum : ∑ j ∈ Finset.range m, g j =
        ((m / P : ℕ) : ℝ) * ∑ r ∈ Finset.range P, g r +
        ∑ j ∈ Finset.range (m % P), g (m / P * P + j) := by
      conv_lhs => rw [hdiv, Finset.sum_range_add]
      rw [hblock (m / P)]
    have hS : ∑ r ∈ Finset.range P, g r = (P : ℝ) * L := by
      unfold L; field_simp [hPpos.ne']
    have hmR : (m : ℝ) = ((m / P : ℕ) : ℝ) * (P : ℝ) + ((m % P : ℕ) : ℝ) := by exact_mod_cast hdiv
    have hdiff : (∑ j ∈ Finset.range m, g j) / (m : ℝ) - L =
        ((∑ j ∈ Finset.range (m % P), g (m / P * P + j)) - ((m % P : ℕ) : ℝ) * L) / (m : ℝ) := by
      rw [hsum, hS]
      field_simp [hmpos.ne']
      rw [hmR]; ring
    rw [hdiff, abs_div, abs_of_pos hmpos]
    refine div_le_div_of_nonneg_right ?_ hmpos.le
    have hmodle : ((m % P : ℕ) : ℝ) ≤ (P : ℝ) := by exact_mod_cast (Nat.mod_lt m hP).le
    have habs_mod : |((m % P : ℕ) : ℝ) * L| = ((m % P : ℕ) : ℝ) * |L| := by
      rw [abs_mul, abs_of_nonneg (Nat.cast_nonneg _)]
    calc |∑ j ∈ Finset.range (m % P), g (m / P * P + j) - ((m % P : ℕ) : ℝ) * L|
        ≤ |∑ j ∈ Finset.range (m % P), g (m / P * P + j)| + |((m % P : ℕ) : ℝ) * L| := abs_sub _ _
      _ ≤ M + ((m % P : ℕ) : ℝ) * |L| := by linarith [hM m, habs_mod]
      _ ≤ M + (P : ℝ) * |L| := by nlinarith [abs_nonneg L]
  obtain ⟨B, hBnn, hB⟩ := hB
  have hzero : Tendsto (fun m : ℕ => B / (m : ℝ)) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop tendsto_natCast_atTop_atTop
  obtain ⟨N, hN⟩ := eventually_atTop.1 (hzero.eventually (gt_mem_nhds hε))
  refine eventually_atTop.2 ⟨max N 1, fun m hm => ?_⟩
  rw [Real.dist_eq]
  exact (hB m (le_trans (le_max_right _ _) hm)).trans_lt (hN m (le_trans (le_max_left _ _) hm))

private lemma zero_density_window_diff {x y : Formation.Stream}
    (hzd : Tendsto (fun m => (((Finset.range m).filter fun j => x j ≠ y j).card : ℝ) / (m : ℝ))
      atTop (𝓝 0)) (L : ℕ) (f g : ℕ → ℝ) (hbound : ∀ j, |f j| ≤ 1 ∧ |g j| ≤ 1)
    (hloc : ∀ j, (∀ k ≤ L, x (j + k) = y (j + k)) → f j = g j) :
    Tendsto (fun m => ((∑ j ∈ Finset.range m, f j) - ∑ j ∈ Finset.range m, g j) / (m : ℝ))
      atTop (𝓝 0) := by
  have hcard_le : ∀ m,
      (((Finset.range m).filter fun j => f j ≠ g j).card : ℝ) ≤
        ((L + 1 : ℕ) : ℝ) * (((Finset.range (m + L)).filter fun r => x r ≠ y r).card : ℝ) := by
    intro m
    let bad := (Finset.range (m + L)).filter fun r => x r ≠ y r
    have hsub : ((Finset.range m).filter fun j => f j ≠ g j) ⊆
        (Finset.range (L + 1)).biUnion fun k => bad.image (fun r => r - k) := by
      intro j hj
      obtain ⟨hjm, hne⟩ := Finset.mem_filter.mp hj
      have hex : ∃ k ≤ L, x (j + k) ≠ y (j + k) := by
        by_contra! hall; exact hne (hloc j hall)
      obtain ⟨k, hkL, hkxy⟩ := hex
      refine Finset.mem_biUnion.mpr ⟨k, Finset.mem_range.mpr (by omega), ?_⟩
      refine Finset.mem_image.mpr ⟨j + k, ?_, by omega⟩
      exact Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by have := Finset.mem_range.mp hjm; omega), hkxy⟩
    have hcardNat : ((Finset.range m).filter fun j => f j ≠ g j).card ≤ (L + 1) * bad.card := by
      calc ((Finset.range m).filter fun j => f j ≠ g j).card
          ≤ ((Finset.range (L + 1)).biUnion fun k => bad.image (fun r => r - k)).card :=
            Finset.card_le_card hsub
        _ ≤ ∑ k ∈ Finset.range (L + 1), (bad.image (fun r => r - k)).card := Finset.card_biUnion_le
        _ ≤ ∑ _k ∈ Finset.range (L + 1), bad.card :=
            Finset.sum_le_sum fun _ _ => Finset.card_image_le
        _ = (L + 1) * bad.card := by simp
    exact_mod_cast hcardNat
  have hlim_rhs : Tendsto (fun m : ℕ =>
      2 * ((L + 1 : ℕ) : ℝ) * ((((Finset.range (m + L)).filter fun r => x r ≠ y r).card : ℝ) /
        ((m + L : ℕ) : ℝ)) * (((m + L : ℕ) : ℝ) / (m : ℝ))) atTop (𝓝 0) := by
    have h1 := hzd.comp (tendsto_add_atTop_nat L)
    have hratio : Tendsto (fun m : ℕ => ((m + L : ℕ) : ℝ) / (m : ℝ)) atTop (𝓝 1) := by
      have h0 : Tendsto (fun m : ℕ => 1 + (L : ℝ) / (m : ℝ)) atTop (𝓝 (1 + 0)) :=
        tendsto_const_nhds.add (tendsto_const_nhds.div_atTop tendsto_natCast_atTop_atTop)
      rw [add_zero] at h0
      refine h0.congr' ?_
      filter_upwards [eventually_gt_atTop 0] with m hm
      have hmpos : (0 : ℝ) < m := by exact_mod_cast hm
      push_cast; field_simp [hmpos.ne']
    have h2 := ((h1.const_mul (2 * ((L + 1 : ℕ) : ℝ))).mul hratio)
    simpa only [Function.comp_def, mul_zero, zero_mul] using h2
  refine squeeze_zero_norm' ?_ hlim_rhs
  filter_upwards [eventually_gt_atTop 0] with m hm
  have hmpos : (0 : ℝ) < m := by exact_mod_cast hm
  have hmLpos : (0 : ℝ) < (m + L : ℕ) := by exact_mod_cast (show 0 < m + L by omega)
  rw [Real.norm_eq_abs, abs_div, abs_of_pos hmpos, ← Finset.sum_sub_distrib]
  have hsum_le : |∑ j ∈ Finset.range m, (f j - g j)| ≤
      2 * (((Finset.range m).filter fun j => f j ≠ g j).card : ℝ) := by
    calc |∑ j ∈ Finset.range m, (f j - g j)|
        ≤ ∑ j ∈ Finset.range m, |f j - g j| := Finset.abs_sum_le_sum_abs _ _
      _ = ∑ j ∈ (Finset.range m).filter (fun j => f j ≠ g j), |f j - g j| := by
          symm
          refine Finset.sum_subset (Finset.filter_subset _ _) fun j hj hnot => ?_
          have hfeq : f j = g j := by
            by_contra hne; exact hnot (Finset.mem_filter.mpr ⟨hj, hne⟩)
          simp [hfeq]
      _ ≤ ∑ _j ∈ (Finset.range m).filter (fun j => f j ≠ g j), (2 : ℝ) := by
          refine Finset.sum_le_sum fun j _ => ?_
          linarith [abs_sub (f j) (g j), (hbound j).1, (hbound j).2]
      _ = 2 * (((Finset.range m).filter fun j => f j ≠ g j).card : ℝ) := by
          simp [Finset.sum_const, nsmul_eq_mul]; ring
  calc |∑ j ∈ Finset.range m, (f j - g j)| / (m : ℝ)
      ≤ (2 * ((L + 1 : ℕ) : ℝ) *
          (((Finset.range (m + L)).filter fun r => x r ≠ y r).card : ℝ)) / (m : ℝ) := by
        refine div_le_div_of_nonneg_right ?_ hmpos.le
        linarith [hcard_le m]
    _ = 2 * ((L + 1 : ℕ) : ℝ) *
          ((((Finset.range (m + L)).filter fun r => x r ≠ y r).card : ℝ) / ((m + L : ℕ) : ℝ)) *
          (((m + L : ℕ) : ℝ) / (m : ℝ)) := by
        field_simp [hmpos.ne', hmLpos.ne']

private lemma child_stats_of_periodic_perturbed {x x₀ : Formation.Stream} {P : ℕ} (hP : 0 < P)
    (hper : ∀ j, x₀ (j + P) = x₀ j)
    (hzd : Tendsto (fun m => (((Finset.range m).filter fun j => x j ≠ x₀ j).card : ℝ) / (m : ℝ))
      atTop (𝓝 0))
    (d : ℕ) (b : Bool) (w : Fin d → Bool) (h : ℕ)
    {c₀ : ℕ} {s₀ : ℝ} (hcpos₀ : 0 < c₀)
    (hc₀ : ((Finset.range P).filter fun j => x₀ j = b ∧ word x₀ d (j + 1) = w).card = c₀)
    (hs₀ : ∑ j ∈ (Finset.range P).filter (fun j => x₀ j = b ∧ word x₀ d (j + 1) = w),
      Formation.sign (x₀ (j + (d + 1) + h)) = s₀) :
    Tendsto (fun n => ((occChild x n d b w h).card : ℝ) / (n : ℝ)) atTop (𝓝 ((c₀ : ℝ) / (P : ℝ))) ∧
    Tendsto (fun n => (occChild x n d b w h).card) atTop atTop ∧
    Tendsto (fun n => (∑ j ∈ occChild x n d b w h, Formation.sign (x (j + (d + 1) + h))) /
      ((occChild x n d b w h).card : ℝ)) atTop (𝓝 (s₀ / (c₀ : ℝ))) := by
  let S₀ := (Finset.range P).filter fun j => x₀ j = b ∧ word x₀ d (j + 1) = w
  have hS₀_card : S₀.card = c₀ := hc₀
  have hS₀_sum : ∑ j ∈ S₀, Formation.sign (x₀ (j + (d + 1) + h)) = s₀ := hs₀
  let indX : ℕ → ℝ := fun j => if x j = b ∧ word x d (j + 1) = w then 1 else 0
  let ind₀ : ℕ → ℝ := fun j => if x₀ j = b ∧ word x₀ d (j + 1) = w then 1 else 0
  let sgnX : ℕ → ℝ := fun j =>
    if x j = b ∧ word x d (j + 1) = w then Formation.sign (x (j + (d + 1) + h)) else 0
  let sgn₀ : ℕ → ℝ := fun j =>
    if x₀ j = b ∧ word x₀ d (j + 1) = w then Formation.sign (x₀ (j + (d + 1) + h)) else 0
  have hword_per : ∀ j, word x₀ d (j + P + 1) = word x₀ d (j + 1) := by
    intro j; funext k; unfold word
    rw [show j + P + 1 + k.val = j + 1 + k.val + P by omega, hper]
  have hind_per : ∀ j, ind₀ (j + P) = ind₀ j := by
    intro j; unfold ind₀; rw [hper, hword_per]
  have hsgn_per : ∀ j, sgn₀ (j + P) = sgn₀ j := by
    intro j; unfold sgn₀
    rw [hper, hword_per, show j + P + (d + 1) + h = j + (d + 1) + h + P by omega, hper]
  have hind_lim₀ := periodic_sum_div_tendsto hP ind₀ hind_per
  have hsgn_lim₀ := periodic_sum_div_tendsto hP sgn₀ hsgn_per
  have hind_sumP : ∑ r ∈ Finset.range P, ind₀ r = (c₀ : ℝ) := by
    unfold ind₀; rw [Finset.sum_boole, hS₀_card]
  have hsgn_sumP : ∑ r ∈ Finset.range P, sgn₀ r = s₀ := by
    unfold sgn₀; rw [← Finset.sum_filter]; exact hS₀_sum
  rw [hind_sumP] at hind_lim₀
  rw [hsgn_sumP] at hsgn_lim₀
  have hsign_abs : ∀ z : Bool, |Formation.sign z| ≤ 1 := by
    intro z; cases z <;> norm_num [Formation.sign]
  have hind_diff := zero_density_window_diff hzd (d + 1 + h) indX ind₀
    (fun j => by unfold indX ind₀; split_ifs <;> norm_num)
    (fun j hloc => by
      unfold indX ind₀
      have h1 : x j = x₀ j := by simpa using hloc 0 (by omega)
      have h2 : word x d (j + 1) = word x₀ d (j + 1) := by
        funext k; unfold word
        have := hloc (1 + k.val) (by omega)
        simpa [Nat.add_assoc] using this
      rw [h1, h2])
  have hsgn_diff := zero_density_window_diff hzd (d + 1 + h) sgnX sgn₀
    (fun j => by
      unfold sgnX sgn₀
      constructor <;> (split_ifs; exact hsign_abs _; norm_num))
    (fun j hloc => by
      unfold sgnX sgn₀
      have h1 : x j = x₀ j := by simpa using hloc 0 (by omega)
      have h2 : word x d (j + 1) = word x₀ d (j + 1) := by
        funext k; unfold word
        have := hloc (1 + k.val) (by omega)
        simpa [Nat.add_assoc] using this
      have h3 : x (j + (d + 1) + h) = x₀ (j + (d + 1) + h) := by
        have := hloc (d + 1 + h) le_rfl
        simpa [Nat.add_assoc] using this
      rw [h1, h2, h3])
  have hind_lim : Tendsto (fun m : ℕ => (∑ j ∈ Finset.range m, indX j) / (m : ℝ)) atTop
      (𝓝 ((c₀ : ℝ) / (P : ℝ))) := by
    have hadd := hind_diff.add hind_lim₀
    rw [zero_add] at hadd
    refine hadd.congr fun m => by ring
  have hsgn_lim : Tendsto (fun m : ℕ => (∑ j ∈ Finset.range m, sgnX j) / (m : ℝ)) atTop
      (𝓝 (s₀ / (P : ℝ))) := by
    have hadd := hsgn_diff.add hsgn_lim₀
    rw [zero_add] at hadd
    refine hadd.congr fun m => by ring
  have hshift_div : Tendsto (fun n : ℕ => ((n - (d + 1) - h : ℕ) : ℝ) / (n : ℝ)) atTop (𝓝 1) := by
    have h0 : Tendsto (fun n : ℕ => 1 - ((d + 1 + h : ℕ) : ℝ) / (n : ℝ)) atTop (𝓝 (1 - 0)) :=
      tendsto_const_nhds.sub (tendsto_const_nhds.div_atTop tendsto_natCast_atTop_atTop)
    rw [sub_zero] at h0
    refine h0.congr' ?_
    filter_upwards [eventually_ge_atTop (d + 1 + h + 1)] with n hn
    have hnpos : (0 : ℝ) < n := by exact_mod_cast (show 0 < n by omega)
    have hsub : ((n - (d + 1) - h : ℕ) : ℝ) = (n : ℝ) - ((d + 1 + h : ℕ) : ℝ) := by
      have : n - (d + 1) - h + (d + 1 + h) = n := by omega
      have hR : ((n - (d + 1) - h : ℕ) : ℝ) + ((d + 1 + h : ℕ) : ℝ) = (n : ℝ) := by
        exact_mod_cast this
      linarith
    rw [hsub]; field_simp [hnpos.ne']
  have hsub_atTop : Tendsto (fun n : ℕ => n - (d + 1) - h) atTop atTop :=
    tendsto_atTop_atTop.mpr fun M => ⟨M + (d + 1) + h, fun n hn => by omega⟩
  have hrate : Tendsto (fun n : ℕ => ((occChild x n d b w h).card : ℝ) / (n : ℝ)) atTop
      (𝓝 ((c₀ : ℝ) / (P : ℝ))) := by
    have hmul := (hind_lim.comp hsub_atTop).mul hshift_div
    rw [mul_one] at hmul
    refine hmul.congr' ?_
    filter_upwards [eventually_ge_atTop (d + 1 + h + 1)] with n hn
    dsimp only [Function.comp_def]
    have hnpos : (0 : ℝ) < n := by exact_mod_cast (show 0 < n by omega)
    have hsubpos : (0 : ℝ) < (n - (d + 1) - h : ℕ) := by exact_mod_cast (show 0 < n - (d + 1) - h by omega)
    have heq : ∑ j ∈ Finset.range (n - (d + 1) - h), indX j = ((occChild x n d b w h).card : ℝ) := by
      unfold indX occChild; rw [Finset.sum_boole]
    rw [heq]; field_simp [hnpos.ne', hsubpos.ne']
  have hαpos : (0 : ℝ) < (c₀ : ℝ) / (P : ℝ) := by positivity
  have hcard : Tendsto (fun n => (occChild x n d b w h).card) atTop atTop := by
    refine tendsto_atTop_atTop.mpr fun M => ?_
    obtain ⟨N, hN⟩ := eventually_atTop.1 (hrate.eventually (lt_mem_nhds (half_lt_self hαpos)))
    refine ⟨max N (Nat.ceil (2 * (M : ℝ) / ((c₀ : ℝ) / (P : ℝ))) + 1), fun n hn => ?_⟩
    have hnN : N ≤ n := le_trans (le_max_left _ _) hn
    have hnpos : (0 : ℝ) < n := by exact_mod_cast (show 0 < n by omega)
    have hr := hN n hnN
    have hMle : (M : ℝ) ≤ ((occChild x n d b w h).card : ℝ) := by
      have hceil : 2 * (M : ℝ) / ((c₀ : ℝ) / (P : ℝ)) ≤ (n : ℝ) := by
        have h1 : Nat.ceil (2 * (M : ℝ) / ((c₀ : ℝ) / (P : ℝ))) ≤ n := by omega
        exact (Nat.le_ceil _).trans (by exact_mod_cast h1)
      have h1 : (M : ℝ) ≤ ((c₀ : ℝ) / (P : ℝ) / 2) * (n : ℝ) := by
        have := (div_le_iff₀ hαpos).mp hceil
        linarith
      have h2 := (lt_div_iff₀ hnpos).mp hr
      linarith
    exact_mod_cast hMle
  have hmean : Tendsto (fun n =>
      (∑ j ∈ occChild x n d b w h, Formation.sign (x (j + (d + 1) + h))) /
      ((occChild x n d b w h).card : ℝ)) atTop (𝓝 (s₀ / (c₀ : ℝ))) := by
    have hdiv := (hsgn_lim.comp hsub_atTop).div (hind_lim.comp hsub_atTop) hαpos.ne'
    have hlim_eq : (s₀ / (P : ℝ)) / ((c₀ : ℝ) / (P : ℝ)) = s₀ / (c₀ : ℝ) := by
      have hPpos : (0 : ℝ) < P := by exact_mod_cast hP
      field_simp [hPpos.ne']
    rw [hlim_eq] at hdiv
    refine hdiv.congr' ?_
    filter_upwards [eventually_ge_atTop (d + 1 + h + 1), hcard.eventually (eventually_gt_atTop 0)] with n hn hnc
    simp only [Pi.div_apply, Function.comp_def]
    have hsubpos : (0 : ℝ) < (n - (d + 1) - h : ℕ) := by exact_mod_cast (show 0 < n - (d + 1) - h by omega)
    have hcpos : (0 : ℝ) < (occChild x n d b w h).card := by exact_mod_cast hnc
    have h1 : ∑ j ∈ Finset.range (n - (d + 1) - h), sgnX j =
        ∑ j ∈ occChild x n d b w h, Formation.sign (x (j + (d + 1) + h)) := by
      unfold sgnX occChild; rw [Finset.sum_filter]
    have h2 : ∑ j ∈ Finset.range (n - (d + 1) - h), indX j =
        ((occChild x n d b w h).card : ℝ) := by
      unfold indX occChild; rw [Finset.sum_boole]
    rw [h1, h2]; field_simp [hsubpos.ne', hcpos.ne']
  exact ⟨hrate, hcard, hmean⟩

private lemma empFreq_of_rates {N₀ N₁ : ℕ → ℕ} {α₀ α₁ : ℝ}
    (h0 : Tendsto (fun n => (N₀ n : ℝ) / (n : ℝ)) atTop (𝓝 α₀))
    (h1 : Tendsto (fun n => (N₁ n : ℝ) / (n : ℝ)) atTop (𝓝 α₁))
    (hsum : 0 < α₀ + α₁) :
    Tendsto (fun n => empFreq (fun _ => N₀ n) (fun _ => N₁ n) 0) atTop (𝓝 (α₀ / (α₀ + α₁))) := by
  have hdiv := h0.div (h0.add h1) hsum.ne'
  have hpos_ev := (h0.add h1).eventually (lt_mem_nhds hsum)
  refine hdiv.congr' ?_
  filter_upwards [eventually_gt_atTop 0, hpos_ev] with n hn hpos
  have hnpos : (0 : ℝ) < n := by exact_mod_cast hn
  have hsum_pos : (0 : ℝ) < (N₀ n : ℝ) + (N₁ n : ℝ) := by
    have : 0 < ((N₀ n : ℝ) + (N₁ n : ℝ)) / (n : ℝ) := by
      simpa only [add_div] using hpos
    exact (div_pos_iff_of_pos_right hnpos).mp this
  have hne : N₀ n + N₁ n ≠ 0 := by
    intro h00
    have : (N₀ n : ℝ) + (N₁ n : ℝ) = 0 := by exact_mod_cast h00
    linarith
  simp only [Pi.div_apply, empFreq]
  field_simp [hnpos.ne', hsum_pos.ne']

/-- 50-bit periodic Euler cycle matching order-1 transition frequencies through
two-bit histories (`P(1|0) = P(1|00) = P(1|10) = 2/5`, `P(1|1) = P(1|01) = P(1|11) = 3/5`,
shallow contrasts `±1/5 ∈ [-1/4, 1/4]` with zero clipping bias at depths 0–1; deeper
3-bit transitions retain additional structure, giving limiting depth-2 `splitScore = 3/100`). -/
def base50Vec : Fin 50 → Bool :=
  ![false, false, true, true, true, true, true, true, true, true,
    true, true, true, false, true, true, false, true, true, false,
    true, true, false, true, true, false, false, true, true, false,
    false, true, false, false, true, false, false, true, false, false,
    true, false, false, false, false, false, false, false, false, false]

/-- Periodic 50-bit binary stream matching order-1 transition statistics through two-bit
histories (not memoryless beyond two-bit histories). -/
def base50 (n : ℕ) : Bool := base50Vec ⟨n % 50, Nat.mod_lt n (by decide)⟩

/-- Zero-density noisy perturbation of `base50` injecting blocks `0^{k-1} 1`
at octaves `8^k` (`k ≥ 2`) to defeat exact deterministic order discovery while
leaving all limiting conditional statistics untouched. -/
def noisyOrder1 (n : ℕ) : Bool :=
  let k := Nat.log 8 n
  if 2 ≤ k ∧ n < 8 ^ k + (k - 1) then false
  else if 2 ≤ k ∧ n = 8 ^ k + (k - 1) then true
  else base50 n

private lemma sq_succ_le_pow4 (k : ℕ) : (k + 1) ^ 2 ≤ 4 ^ k := by
  induction k with
  | zero => decide
  | succ k ih =>
    cases k with
    | zero => decide
    | succ k =>
      have : (k + 1 + 1 + 1) ^ 2 ≤ 4 * (k + 1 + 1) ^ 2 := by
        zify; have hk : (0 : ℤ) ≤ k := Nat.cast_nonneg k; nlinarith
      calc (k + 1 + 1 + 1) ^ 2 ≤ 4 * (k + 1 + 1) ^ 2 := this
        _ ≤ 4 * 4 ^ (k + 1) := Nat.mul_le_mul_left 4 ih
        _ = 4 ^ (k + 2) := by ring

private lemma noisyOrder1_zero_density :
    Tendsto (fun m => (((Finset.range m).filter fun j => noisyOrder1 j ≠ base50 j).card : ℝ) / (m : ℝ))
      atTop (𝓝 0) := by
  have hcard : ∀ m ≥ 1,
      ((Finset.range m).filter fun j => noisyOrder1 j ≠ base50 j).card ≤ (Nat.log 8 m + 1) ^ 2 := by
    intro m hm
    let L := Nat.log 8 m
    have hsub : ((Finset.range m).filter fun j => noisyOrder1 j ≠ base50 j) ⊆
        (Finset.range (L + 1)).biUnion fun k => Finset.Ico (8 ^ k) (8 ^ k + k) := by
      intro j hj
      obtain ⟨hjm, hne⟩ := Finset.mem_filter.mp hj
      have hjlt : j < m := Finset.mem_range.mp hjm
      set k := Nat.log 8 j
      have hk_le : k ≤ L := Nat.log_mono_right hjlt.le
      have hk2 : 2 ≤ k ∧ j ≤ 8 ^ k + (k - 1) := by
        unfold noisyOrder1 at hne
        change (if 2 ≤ k ∧ j < 8 ^ k + (k - 1) then false
          else if 2 ≤ k ∧ j = 8 ^ k + (k - 1) then true else base50 j) ≠ base50 j at hne
        split_ifs at hne with h1 h2
        · exact ⟨h1.1, by omega⟩
        · exact ⟨h2.1, by omega⟩
        · exact (hne rfl).elim
      have hjpos : 0 < j := by
        by_contra h0
        have hj0 : j = 0 := by omega
        have : k = 0 := by simp [k, hj0]
        omega
      refine Finset.mem_biUnion.mpr ⟨k, Finset.mem_range.mpr (by omega), ?_⟩
      exact Finset.mem_Ico.mpr ⟨Nat.pow_log_le_self 8 hjpos.ne', by omega⟩
    calc ((Finset.range m).filter fun j => noisyOrder1 j ≠ base50 j).card
        ≤ ((Finset.range (L + 1)).biUnion fun k => Finset.Ico (8 ^ k) (8 ^ k + k)).card :=
          Finset.card_le_card hsub
      _ ≤ ∑ k ∈ Finset.range (L + 1), (Finset.Ico (8 ^ k) (8 ^ k + k)).card :=
          Finset.card_biUnion_le
      _ ≤ ∑ _k ∈ Finset.range (L + 1), (L + 1) := by
          refine Finset.sum_le_sum fun k hk => ?_
          rw [Nat.card_Ico]; have := Finset.mem_range.mp hk; omega
      _ = (L + 1) ^ 2 := by simp [sq]
  have hlog : Tendsto (fun m => Nat.log 8 m) atTop atTop :=
    tendsto_atTop_atTop.mpr fun N => ⟨8 ^ N, fun m hm => by
      have := Nat.log_mono_right (b := 8) hm
      rwa [Nat.log_pow (by decide : 1 < 8)] at this⟩
  have hhalf : Tendsto (fun m : ℕ => (1 / 2 : ℝ) ^ (Nat.log 8 m)) atTop (𝓝 0) :=
    (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num)).comp hlog
  refine squeeze_zero' (Filter.Eventually.of_forall fun _ => by positivity) ?_ hhalf
  filter_upwards [eventually_ge_atTop 1] with m hm
  have hmpos : (0 : ℝ) < m := by exact_mod_cast (show 0 < m by omega)
  have h8le : (8 ^ Nat.log 8 m : ℝ) ≤ (m : ℝ) := by
    exact_mod_cast Nat.pow_log_le_self 8 (by omega)
  have h4ge : (((Finset.range m).filter fun j => noisyOrder1 j ≠ base50 j).card : ℝ) ≤
      (4 ^ Nat.log 8 m : ℝ) := by
    exact_mod_cast (hcard m hm).trans (sq_succ_le_pow4 (Nat.log 8 m))
  have h8pos : (0 : ℝ) < (8 ^ Nat.log 8 m : ℝ) := by positivity
  calc (((Finset.range m).filter fun j => noisyOrder1 j ≠ base50 j).card : ℝ) / (m : ℝ)
      ≤ (4 ^ Nat.log 8 m : ℝ) / (8 ^ Nat.log 8 m : ℝ) := by
        calc _ ≤ (4 ^ Nat.log 8 m : ℝ) / (m : ℝ) := div_le_div_of_nonneg_right h4ge hmpos.le
          _ ≤ (4 ^ Nat.log 8 m : ℝ) / (8 ^ Nat.log 8 m : ℝ) :=
              div_le_div_of_nonneg_left (by positivity) h8pos h8le
    _ = (1 / 2 : ℝ) ^ (Nat.log 8 m) := by
        rw [← div_pow]; norm_num

/-- **Noisy raw-stream shallow stopping vs. exact deterministic depth blowup.** On
the single unlabelled binary stream `noisyOrder1` (the 50-bit cycle `base50`, matching
order-1 transition statistics through two-bit histories, perturbed by zero-density
silence-then-pulse bursts), exact-consistency `Formation.depth` diverges to `∞`,
whereas causal living-oscillator `splitScore` (`H = 1`, zero clipping bias on the
tested depth-0 and depth-1 profiles since `|±1/5| < 1/4`) converges to `1/50` at
depth `0` and to `0` at both depth-1 leaves, producing an eventual depth-1 greedy
stopping pattern for every threshold `c ∈ (0, 1/50)`. (Deeper 3-bit correlations
remain in `base50`, giving limiting depth-2 `splitScore = 3/100` where raw contrasts
exceed `1/4` and clip.) -/
theorem noisy_stream_beats_exact_depth (c : ℝ) (hc0 : 0 < c) (hc1 : c < 1 / 50) :
    let γ₁ : Fin 1 → ℝ := fun _ => 1
    Tendsto (Formation.depth noisyOrder1) atTop atTop ∧
    Tendsto (fun n => splitScore γ₁ noisyOrder1 n 0 Fin.elim0) atTop (𝓝 (1 / 50 : ℝ)) ∧
    Tendsto (fun n => splitScore γ₁ noisyOrder1 n 1 ![false]) atTop (𝓝 (0 : ℝ)) ∧
    Tendsto (fun n => splitScore γ₁ noisyOrder1 n 1 ![true]) atTop (𝓝 (0 : ℝ)) ∧
    (∀ᶠ n in atTop,
      c < splitScore γ₁ noisyOrder1 n 0 Fin.elim0 ∧
      splitScore γ₁ noisyOrder1 n 1 ![false] < c ∧
      splitScore γ₁ noisyOrder1 n 1 ![true] < c) := by
  dsimp only
  have hdepth : Tendsto (Formation.depth noisyOrder1) atTop atTop := by
    apply Formation.unbounded_silences
    intro d
    refine ⟨8 ^ (d + 2), fun j hj => ?_, ?_⟩
    · have hlt : 8 ^ (d + 2) + j < 8 ^ (d + 3) := by
        have h1 : d + 1 < 7 * 8 ^ (d + 2) := by
          have := sq_succ_le_pow4 (d + 2)
          have h48 : 4 ^ (d + 2) ≤ 8 ^ (d + 2) := Nat.pow_le_pow_left (by decide) _
          nlinarith
        have hpow : 8 ^ (d + 3) = 8 * 8 ^ (d + 2) := by ring
        omega
      have hlog : Nat.log 8 (8 ^ (d + 2) + j) = d + 2 := by
        apply le_antisymm
        · exact Nat.lt_succ_iff.mp ((Nat.log_lt_iff_lt_pow (by decide) (by positivity)).mpr hlt)
        · simpa only [Nat.log_pow (b := 8) (by decide : 1 < 8) (d + 2)] using
            Nat.log_mono_right (b := 8) (Nat.le_add_right (8 ^ (d + 2)) j)
      unfold noisyOrder1
      simp only [hlog]
      rw [if_pos ⟨by omega, by omega⟩]
    · have hlt : 8 ^ (d + 2) + d + 1 < 8 ^ (d + 3) := by
        have h1 : d + 1 < 7 * 8 ^ (d + 2) := by
          have := sq_succ_le_pow4 (d + 2)
          have h48 : 4 ^ (d + 2) ≤ 8 ^ (d + 2) := Nat.pow_le_pow_left (by decide) _
          nlinarith
        have hpow : 8 ^ (d + 3) = 8 * 8 ^ (d + 2) := by ring
        omega
      have hlog : Nat.log 8 (8 ^ (d + 2) + d + 1) = d + 2 := by
        apply le_antisymm
        · exact Nat.lt_succ_iff.mp ((Nat.log_lt_iff_lt_pow (by decide) (by positivity)).mpr hlt)
        · simpa only [Nat.log_pow (b := 8) (by decide : 1 < 8) (d + 2)] using
            Nat.log_mono_right (b := 8) (show 8 ^ (d + 2) ≤ 8 ^ (d + 2) + d + 1 by omega)
      unfold noisyOrder1
      simp only [hlog]
      rw [if_neg (by omega), if_pos ⟨by omega, by omega⟩]
  have hper50 : ∀ j, base50 (j + 50) = base50 j := fun j => by
    unfold base50; simp [Nat.add_mod_right]
  have hzd := noisyOrder1_zero_density
  -- Exact periodic counts and sign sums on base50
  have hc0f : ((Finset.range 50).filter fun j => base50 j = false ∧ word base50 0 (j + 1) = Fin.elim0).card = 25 := by decide
  have hc0t : ((Finset.range 50).filter fun j => base50 j = true ∧ word base50 0 (j + 1) = Fin.elim0).card = 25 := by decide
  have hs0f : ∑ j ∈ (Finset.range 50).filter (fun j => base50 j = false ∧ word base50 0 (j + 1) = Fin.elim0),
      Formation.sign (base50 (j + 1 + 0)) = (-5 : ℝ) := by
    have : ∑ j ∈ (Finset.range 50).filter (fun j => base50 j = false ∧ word base50 0 (j + 1) = Fin.elim0),
        (if base50 (j + 1 + 0) then (1 : ℤ) else -1) = -5 := by decide
    have hcast : ∀ b : Bool, Formation.sign b = ((if b then (1 : ℤ) else -1 : ℤ) : ℝ) := by
      intro b; cases b <;> simp [Formation.sign]
    simp_rw [hcast, ← Int.cast_sum, this]; norm_num
  have hs0t : ∑ j ∈ (Finset.range 50).filter (fun j => base50 j = true ∧ word base50 0 (j + 1) = Fin.elim0),
      Formation.sign (base50 (j + 1 + 0)) = (5 : ℝ) := by
    have : ∑ j ∈ (Finset.range 50).filter (fun j => base50 j = true ∧ word base50 0 (j + 1) = Fin.elim0),
        (if base50 (j + 1 + 0) then (1 : ℤ) else -1) = 5 := by decide
    have hcast : ∀ b : Bool, Formation.sign b = ((if b then (1 : ℤ) else -1 : ℤ) : ℝ) := by
      intro b; cases b <;> simp [Formation.sign]
    simp_rw [hcast, ← Int.cast_sum, this]; norm_num
  have hc1ff : ((Finset.range 50).filter fun j => base50 j = false ∧ word base50 1 (j + 1) = ![false]).card = 15 := by decide
  have hc1tf : ((Finset.range 50).filter fun j => base50 j = true ∧ word base50 1 (j + 1) = ![false]).card = 10 := by decide
  have hs1ff : ∑ j ∈ (Finset.range 50).filter (fun j => base50 j = false ∧ word base50 1 (j + 1) = ![false]),
      Formation.sign (base50 (j + 2 + 0)) = (-3 : ℝ) := by
    have : ∑ j ∈ (Finset.range 50).filter (fun j => base50 j = false ∧ word base50 1 (j + 1) = ![false]),
        (if base50 (j + 2 + 0) then (1 : ℤ) else -1) = -3 := by decide
    have hcast : ∀ b : Bool, Formation.sign b = ((if b then (1 : ℤ) else -1 : ℤ) : ℝ) := by
      intro b; cases b <;> simp [Formation.sign]
    simp_rw [hcast, ← Int.cast_sum, this]; norm_num
  have hs1tf : ∑ j ∈ (Finset.range 50).filter (fun j => base50 j = true ∧ word base50 1 (j + 1) = ![false]),
      Formation.sign (base50 (j + 2 + 0)) = (-2 : ℝ) := by
    have : ∑ j ∈ (Finset.range 50).filter (fun j => base50 j = true ∧ word base50 1 (j + 1) = ![false]),
        (if base50 (j + 2 + 0) then (1 : ℤ) else -1) = -2 := by decide
    have hcast : ∀ b : Bool, Formation.sign b = ((if b then (1 : ℤ) else -1 : ℤ) : ℝ) := by
      intro b; cases b <;> simp [Formation.sign]
    simp_rw [hcast, ← Int.cast_sum, this]; norm_num
  have hc1ft : ((Finset.range 50).filter fun j => base50 j = false ∧ word base50 1 (j + 1) = ![true]).card = 10 := by decide
  have hc1tt : ((Finset.range 50).filter fun j => base50 j = true ∧ word base50 1 (j + 1) = ![true]).card = 15 := by decide
  have hs1ft : ∑ j ∈ (Finset.range 50).filter (fun j => base50 j = false ∧ word base50 1 (j + 1) = ![true]),
      Formation.sign (base50 (j + 2 + 0)) = (2 : ℝ) := by
    have : ∑ j ∈ (Finset.range 50).filter (fun j => base50 j = false ∧ word base50 1 (j + 1) = ![true]),
        (if base50 (j + 2 + 0) then (1 : ℤ) else -1) = 2 := by decide
    have hcast : ∀ b : Bool, Formation.sign b = ((if b then (1 : ℤ) else -1 : ℤ) : ℝ) := by
      intro b; cases b <;> simp [Formation.sign]
    simp_rw [hcast, ← Int.cast_sum, this]; norm_num
  have hs1tt : ∑ j ∈ (Finset.range 50).filter (fun j => base50 j = true ∧ word base50 1 (j + 1) = ![true]),
      Formation.sign (base50 (j + 2 + 0)) = (3 : ℝ) := by
    have : ∑ j ∈ (Finset.range 50).filter (fun j => base50 j = true ∧ word base50 1 (j + 1) = ![true]),
        (if base50 (j + 2 + 0) then (1 : ℤ) else -1) = 3 := by decide
    have hcast : ∀ b : Bool, Formation.sign b = ((if b then (1 : ℤ) else -1 : ℤ) : ℝ) := by
      intro b; cases b <;> simp [Formation.sign]
    simp_rw [hcast, ← Int.cast_sum, this]; norm_num
  -- Apply child_stats + noisy_tree_consistency
  have hst0f := child_stats_of_periodic_perturbed (by decide : 0 < 50) hper50 hzd 0 false Fin.elim0 0 (by decide) hc0f hs0f
  have hst0t := child_stats_of_periodic_perturbed (by decide : 0 < 50) hper50 hzd 0 true Fin.elim0 0 (by decide) hc0t hs0t
  have hst1ff := child_stats_of_periodic_perturbed (by decide : 0 < 50) hper50 hzd 1 false ![false] 0 (by decide) hc1ff hs1ff
  have hst1tf := child_stats_of_periodic_perturbed (by decide : 0 < 50) hper50 hzd 1 true ![false] 0 (by decide) hc1tf hs1tf
  have hst1ft := child_stats_of_periodic_perturbed (by decide : 0 < 50) hper50 hzd 1 false ![true] 0 (by decide) hc1ft hs1ft
  have hst1tt := child_stats_of_periodic_perturbed (by decide : 0 < 50) hper50 hzd 1 true ![true] 0 (by decide) hc1tt hs1tt
  let γ₁ : Fin 1 → ℝ := fun _ => 1
  have hlim0 : Tendsto (fun n => splitScore γ₁ noisyOrder1 n 0 Fin.elim0) atTop (𝓝 (1 / 50 : ℝ)) := by
    have h := (noisy_tree_consistency γ₁ noisyOrder1 0 Fin.elim0
      (((25 : ℕ) : ℝ) / (50 : ℝ) / (((25 : ℕ) : ℝ) / (50 : ℝ) + ((25 : ℕ) : ℝ) / (50 : ℝ)))
      (fun _ => (-5 : ℝ) / ((25 : ℕ) : ℝ)) (fun _ => (5 : ℝ) / ((25 : ℕ) : ℝ))
      (fun i => by fin_cases i; exact hst0f.2.1) (fun i => by fin_cases i; exact hst0t.2.1)
      (empFreq_of_rates hst0f.1 hst0t.1 (by norm_num))
      (fun i => by fin_cases i; exact hst0f.2.2) (fun i => by fin_cases i; exact hst0t.2.2) c).1
    have hval : sepVal γ₁
        (((25 : ℕ) : ℝ) / (50 : ℝ) / (((25 : ℕ) : ℝ) / (50 : ℝ) + ((25 : ℕ) : ℝ) / (50 : ℝ)))
        (1 - ((25 : ℕ) : ℝ) / (50 : ℝ) / (((25 : ℕ) : ℝ) / (50 : ℝ) + ((25 : ℕ) : ℝ) / (50 : ℝ)))
        (fun _ => clip ((-5 : ℝ) / ((25 : ℕ) : ℝ))) (fun _ => clip ((5 : ℝ) / ((25 : ℕ) : ℝ))) =
        (1 / 50 : ℝ) := by
      norm_num [sepVal, γ₁, clip]
    rwa [hval] at h
  have hlim1f : Tendsto (fun n => splitScore γ₁ noisyOrder1 n 1 ![false]) atTop (𝓝 (0 : ℝ)) := by
    have h := (noisy_tree_consistency γ₁ noisyOrder1 1 ![false]
      (((15 : ℕ) : ℝ) / (50 : ℝ) / (((15 : ℕ) : ℝ) / (50 : ℝ) + ((10 : ℕ) : ℝ) / (50 : ℝ)))
      (fun _ => (-3 : ℝ) / ((15 : ℕ) : ℝ)) (fun _ => (-2 : ℝ) / ((10 : ℕ) : ℝ))
      (fun i => by fin_cases i; exact hst1ff.2.1) (fun i => by fin_cases i; exact hst1tf.2.1)
      (empFreq_of_rates hst1ff.1 hst1tf.1 (by norm_num))
      (fun i => by fin_cases i; exact hst1ff.2.2) (fun i => by fin_cases i; exact hst1tf.2.2) c).1
    have hval : sepVal γ₁
        (((15 : ℕ) : ℝ) / (50 : ℝ) / (((15 : ℕ) : ℝ) / (50 : ℝ) + ((10 : ℕ) : ℝ) / (50 : ℝ)))
        (1 - ((15 : ℕ) : ℝ) / (50 : ℝ) / (((15 : ℕ) : ℝ) / (50 : ℝ) + ((10 : ℕ) : ℝ) / (50 : ℝ)))
        (fun _ => clip ((-3 : ℝ) / ((15 : ℕ) : ℝ))) (fun _ => clip ((-2 : ℝ) / ((10 : ℕ) : ℝ))) =
        (0 : ℝ) := by
      norm_num [sepVal, γ₁, clip]
    rwa [hval] at h
  have hlim1t : Tendsto (fun n => splitScore γ₁ noisyOrder1 n 1 ![true]) atTop (𝓝 (0 : ℝ)) := by
    have h := (noisy_tree_consistency γ₁ noisyOrder1 1 ![true]
      (((10 : ℕ) : ℝ) / (50 : ℝ) / (((10 : ℕ) : ℝ) / (50 : ℝ) + ((15 : ℕ) : ℝ) / (50 : ℝ)))
      (fun _ => (2 : ℝ) / ((10 : ℕ) : ℝ)) (fun _ => (3 : ℝ) / ((15 : ℕ) : ℝ))
      (fun i => by fin_cases i; exact hst1ft.2.1) (fun i => by fin_cases i; exact hst1tt.2.1)
      (empFreq_of_rates hst1ft.1 hst1tt.1 (by norm_num))
      (fun i => by fin_cases i; exact hst1ft.2.2) (fun i => by fin_cases i; exact hst1tt.2.2) c).1
    have hval : sepVal γ₁
        (((10 : ℕ) : ℝ) / (50 : ℝ) / (((10 : ℕ) : ℝ) / (50 : ℝ) + ((15 : ℕ) : ℝ) / (50 : ℝ)))
        (1 - ((10 : ℕ) : ℝ) / (50 : ℝ) / (((10 : ℕ) : ℝ) / (50 : ℝ) + ((15 : ℕ) : ℝ) / (50 : ℝ)))
        (fun _ => clip ((2 : ℝ) / ((10 : ℕ) : ℝ))) (fun _ => clip ((3 : ℝ) / ((15 : ℕ) : ℝ))) =
        (0 : ℝ) := by
      norm_num [sepVal, γ₁, clip]
    rwa [hval] at h
  refine ⟨hdepth, hlim0, hlim1f, hlim1t, ?_⟩
  filter_upwards [hlim0.eventually (lt_mem_nhds hc1), hlim1f.eventually (gt_mem_nhds hc0),
    hlim1t.eventually (gt_mem_nhds hc0)] with n h1 h2 h3
  exact ⟨h1, h2, h3⟩

/-- **Multi-horizon lookahead escapes the myopic depth-0 trap on `pulse`.**
On `Formation.pulse` (`0011` periodic), a myopic (`H = 1`) root splitter sees
zero value (`splitScore → 0`), whereas a horizon-2 (`H = 2`) root splitter
sees `γ 1 / 32` (with lag-1 conditional means `±1` clipped to `±1/4`). -/
theorem pulse_horizon_escapes_depth0_trap (γ₂ : Fin 2 → ℝ) (hγ1 : 0 < γ₂ 1) :
    let γ₁ : Fin 1 → ℝ := fun _ => 1
    Tendsto (fun n => splitScore γ₁ pulse n 0 Fin.elim0) atTop (𝓝 (0 : ℝ)) ∧
    Tendsto (fun n => splitScore γ₂ pulse n 0 Fin.elim0) atTop (𝓝 (γ₂ 1 / 32)) ∧
    0 < γ₂ 1 / 32 := by
  dsimp only
  have hper : ∀ j, pulse (j + 4) = pulse j := fun j => by unfold pulse; simp [Nat.add_mod_right]
  have hzd : Tendsto (fun m => (((Finset.range m).filter fun j => pulse j ≠ pulse j).card : ℝ) / (m : ℝ))
      atTop (𝓝 0) := by simp
  have hcf : ((Finset.range 4).filter fun j => pulse j = false ∧ word pulse 0 (j + 1) = Fin.elim0).card = 2 := by decide
  have hct : ((Finset.range 4).filter fun j => pulse j = true ∧ word pulse 0 (j + 1) = Fin.elim0).card = 2 := by decide
  have hs0f : ∑ j ∈ (Finset.range 4).filter (fun j => pulse j = false ∧ word pulse 0 (j + 1) = Fin.elim0),
      Formation.sign (pulse (j + 1 + 0)) = (0 : ℝ) := by
    have : ∑ j ∈ (Finset.range 4).filter (fun j => pulse j = false ∧ word pulse 0 (j + 1) = Fin.elim0),
        (if pulse (j + 1 + 0) then (1 : ℤ) else -1) = 0 := by decide
    have hcast : ∀ b : Bool, Formation.sign b = ((if b then (1 : ℤ) else -1 : ℤ) : ℝ) := by
      intro b; cases b <;> simp [Formation.sign]
    simp_rw [hcast, ← Int.cast_sum, this]; norm_num
  have hs0t : ∑ j ∈ (Finset.range 4).filter (fun j => pulse j = true ∧ word pulse 0 (j + 1) = Fin.elim0),
      Formation.sign (pulse (j + 1 + 0)) = (0 : ℝ) := by
    have : ∑ j ∈ (Finset.range 4).filter (fun j => pulse j = true ∧ word pulse 0 (j + 1) = Fin.elim0),
        (if pulse (j + 1 + 0) then (1 : ℤ) else -1) = 0 := by decide
    have hcast : ∀ b : Bool, Formation.sign b = ((if b then (1 : ℤ) else -1 : ℤ) : ℝ) := by
      intro b; cases b <;> simp [Formation.sign]
    simp_rw [hcast, ← Int.cast_sum, this]; norm_num
  have hs1f : ∑ j ∈ (Finset.range 4).filter (fun j => pulse j = false ∧ word pulse 0 (j + 1) = Fin.elim0),
      Formation.sign (pulse (j + 1 + 1)) = (2 : ℝ) := by
    have : ∑ j ∈ (Finset.range 4).filter (fun j => pulse j = false ∧ word pulse 0 (j + 1) = Fin.elim0),
        (if pulse (j + 1 + 1) then (1 : ℤ) else -1) = 2 := by decide
    have hcast : ∀ b : Bool, Formation.sign b = ((if b then (1 : ℤ) else -1 : ℤ) : ℝ) := by
      intro b; cases b <;> simp [Formation.sign]
    simp_rw [hcast, ← Int.cast_sum, this]; norm_num
  have hs1t : ∑ j ∈ (Finset.range 4).filter (fun j => pulse j = true ∧ word pulse 0 (j + 1) = Fin.elim0),
      Formation.sign (pulse (j + 1 + 1)) = (-2 : ℝ) := by
    have : ∑ j ∈ (Finset.range 4).filter (fun j => pulse j = true ∧ word pulse 0 (j + 1) = Fin.elim0),
        (if pulse (j + 1 + 1) then (1 : ℤ) else -1) = -2 := by decide
    have hcast : ∀ b : Bool, Formation.sign b = ((if b then (1 : ℤ) else -1 : ℤ) : ℝ) := by
      intro b; cases b <;> simp [Formation.sign]
    simp_rw [hcast, ← Int.cast_sum, this]; norm_num
  have hst0f := child_stats_of_periodic_perturbed (by decide : 0 < 4) hper hzd 0 false Fin.elim0 0 (by decide) hcf hs0f
  have hst0t := child_stats_of_periodic_perturbed (by decide : 0 < 4) hper hzd 0 true Fin.elim0 0 (by decide) hct hs0t
  have hst1f := child_stats_of_periodic_perturbed (by decide : 0 < 4) hper hzd 0 false Fin.elim0 1 (by decide) hcf hs1f
  have hst1t := child_stats_of_periodic_perturbed (by decide : 0 < 4) hper hzd 0 true Fin.elim0 1 (by decide) hct hs1t
  have hfr := empFreq_of_rates hst0f.1 hst0t.1 (by norm_num)
  refine ⟨?_, ?_, by linarith⟩
  · have h := (noisy_tree_consistency (fun _ : Fin 1 => (1 : ℝ)) pulse 0 Fin.elim0
      (((2 : ℕ) : ℝ) / (4 : ℝ) / (((2 : ℕ) : ℝ) / (4 : ℝ) + ((2 : ℕ) : ℝ) / (4 : ℝ)))
      (fun _ => (0 : ℝ) / ((2 : ℕ) : ℝ)) (fun _ => (0 : ℝ) / ((2 : ℕ) : ℝ))
      (fun i => by fin_cases i; exact hst0f.2.1) (fun i => by fin_cases i; exact hst0t.2.1)
      hfr (fun i => by fin_cases i; exact hst0f.2.2) (fun i => by fin_cases i; exact hst0t.2.2) 0).1
    have hv : sepVal (fun _ : Fin 1 => (1 : ℝ))
        (((2 : ℕ) : ℝ) / (4 : ℝ) / (((2 : ℕ) : ℝ) / (4 : ℝ) + ((2 : ℕ) : ℝ) / (4 : ℝ)))
        (1 - ((2 : ℕ) : ℝ) / (4 : ℝ) / (((2 : ℕ) : ℝ) / (4 : ℝ) + ((2 : ℕ) : ℝ) / (4 : ℝ)))
        (fun _ => clip ((0 : ℝ) / ((2 : ℕ) : ℝ))) (fun _ => clip ((0 : ℝ) / ((2 : ℕ) : ℝ))) = 0 := by
      norm_num [sepVal, clip]
    rwa [hv] at h
  · have h := (noisy_tree_consistency γ₂ pulse 0 Fin.elim0
      (((2 : ℕ) : ℝ) / (4 : ℝ) / (((2 : ℕ) : ℝ) / (4 : ℝ) + ((2 : ℕ) : ℝ) / (4 : ℝ)))
      ![(0 : ℝ) / ((2 : ℕ) : ℝ), (2 : ℝ) / ((2 : ℕ) : ℝ)]
      ![(0 : ℝ) / ((2 : ℕ) : ℝ), (-2 : ℝ) / ((2 : ℕ) : ℝ)]
      (fun i => by fin_cases i; exact hst0f.2.1; exact hst1f.2.1)
      (fun i => by fin_cases i; exact hst0t.2.1; exact hst1t.2.1)
      hfr
      (fun i => by fin_cases i; exact hst0f.2.2; exact hst1f.2.2)
      (fun i => by fin_cases i; exact hst0t.2.2; exact hst1t.2.2) 0).1
    have hv : sepVal γ₂
        (((2 : ℕ) : ℝ) / (4 : ℝ) / (((2 : ℕ) : ℝ) / (4 : ℝ) + ((2 : ℕ) : ℝ) / (4 : ℝ)))
        (1 - ((2 : ℕ) : ℝ) / (4 : ℝ) / (((2 : ℕ) : ℝ) / (4 : ℝ) + ((2 : ℕ) : ℝ) / (4 : ℝ)))
        (fun i => clip ((![(0 : ℝ) / ((2 : ℕ) : ℝ), (2 : ℝ) / ((2 : ℕ) : ℝ)] : Fin 2 → ℝ) i))
        (fun i => clip ((![(0 : ℝ) / ((2 : ℕ) : ℝ), (-2 : ℝ) / ((2 : ℕ) : ℝ)] : Fin 2 → ℝ) i)) =
        γ₂ 1 / 32 := by
      norm_num [sepVal, Fin.sum_univ_two, clip]; ring
    rwa [hv] at h

/-- 12-bit balanced parity cycle trapping BOTH `H = 1` and `H = 2` greedy depth-0
splitters (`t(0) = t(1) = 0` at both lags 0 and 1) while carrying strict order-2
parity signal (`±1/3`, clipped to `±1/4` by `Observation.clip`). -/
def xor12Vec : Fin 12 → Bool :=
  ![false, false, false, false, true, false, true, true, false, true, true, true]

/-- Periodic 12-bit balanced parity stream. -/
def xor12 (n : ℕ) : Bool := xor12Vec ⟨n % 12, Nat.mod_lt n (by decide)⟩

/-- **Asymptotic greedy depth-0 obstruction (`xor12`, horizons `H = 1` and `H = 2`).**
On `xor12`, both myopic (`H = 1`) and two-horizon (`H = 2`) depth-0 `splitScore`
converge to `0` (so eventual positive-price root splitting at those horizons fails),
whereas both depth-1 splits carry limiting `H = 1` value `1/32` (with raw conditional
means `±1/3` clipped to `±1/4`). This is an asymptotic obstruction for `H ∈ {1, 2}`
(transient finite-time scores such as `n = 6` or longer temporal horizons such as
lag index `3` / `H = 4` are outside this claim). -/
theorem hidden_parity_greedy_obstruction (γ₂ : Fin 2 → ℝ) :
    let γ₁ : Fin 1 → ℝ := fun _ => 1
    Tendsto (fun n => splitScore γ₁ xor12 n 0 Fin.elim0) atTop (𝓝 (0 : ℝ)) ∧
    Tendsto (fun n => splitScore γ₂ xor12 n 0 Fin.elim0) atTop (𝓝 (0 : ℝ)) ∧
    Tendsto (fun n => splitScore γ₁ xor12 n 1 ![false]) atTop (𝓝 (1 / 32 : ℝ)) ∧
    Tendsto (fun n => splitScore γ₁ xor12 n 1 ![true]) atTop (𝓝 (1 / 32 : ℝ)) := by
  dsimp only
  have hper : ∀ j, xor12 (j + 12) = xor12 j := fun j => by unfold xor12; simp [Nat.add_mod_right]
  have hzd : Tendsto (fun m => (((Finset.range m).filter fun j => xor12 j ≠ xor12 j).card : ℝ) / (m : ℝ))
      atTop (𝓝 0) := by simp
  have hc0f : ((Finset.range 12).filter fun j => xor12 j = false ∧ word xor12 0 (j + 1) = Fin.elim0).card = 6 := by decide
  have hc0t : ((Finset.range 12).filter fun j => xor12 j = true ∧ word xor12 0 (j + 1) = Fin.elim0).card = 6 := by decide
  have hs00f : ∑ j ∈ (Finset.range 12).filter (fun j => xor12 j = false ∧ word xor12 0 (j + 1) = Fin.elim0),
      Formation.sign (xor12 (j + 1 + 0)) = (0 : ℝ) := by
    have : ∑ j ∈ (Finset.range 12).filter (fun j => xor12 j = false ∧ word xor12 0 (j + 1) = Fin.elim0),
        (if xor12 (j + 1 + 0) then (1 : ℤ) else -1) = 0 := by decide
    have hcast : ∀ b : Bool, Formation.sign b = ((if b then (1 : ℤ) else -1 : ℤ) : ℝ) := by
      intro b; cases b <;> simp [Formation.sign]
    simp_rw [hcast, ← Int.cast_sum, this]; norm_num
  have hs00t : ∑ j ∈ (Finset.range 12).filter (fun j => xor12 j = true ∧ word xor12 0 (j + 1) = Fin.elim0),
      Formation.sign (xor12 (j + 1 + 0)) = (0 : ℝ) := by
    have : ∑ j ∈ (Finset.range 12).filter (fun j => xor12 j = true ∧ word xor12 0 (j + 1) = Fin.elim0),
        (if xor12 (j + 1 + 0) then (1 : ℤ) else -1) = 0 := by decide
    have hcast : ∀ b : Bool, Formation.sign b = ((if b then (1 : ℤ) else -1 : ℤ) : ℝ) := by
      intro b; cases b <;> simp [Formation.sign]
    simp_rw [hcast, ← Int.cast_sum, this]; norm_num
  have hs01f : ∑ j ∈ (Finset.range 12).filter (fun j => xor12 j = false ∧ word xor12 0 (j + 1) = Fin.elim0),
      Formation.sign (xor12 (j + 1 + 1)) = (0 : ℝ) := by
    have : ∑ j ∈ (Finset.range 12).filter (fun j => xor12 j = false ∧ word xor12 0 (j + 1) = Fin.elim0),
        (if xor12 (j + 1 + 1) then (1 : ℤ) else -1) = 0 := by decide
    have hcast : ∀ b : Bool, Formation.sign b = ((if b then (1 : ℤ) else -1 : ℤ) : ℝ) := by
      intro b; cases b <;> simp [Formation.sign]
    simp_rw [hcast, ← Int.cast_sum, this]; norm_num
  have hs01t : ∑ j ∈ (Finset.range 12).filter (fun j => xor12 j = true ∧ word xor12 0 (j + 1) = Fin.elim0),
      Formation.sign (xor12 (j + 1 + 1)) = (0 : ℝ) := by
    have : ∑ j ∈ (Finset.range 12).filter (fun j => xor12 j = true ∧ word xor12 0 (j + 1) = Fin.elim0),
        (if xor12 (j + 1 + 1) then (1 : ℤ) else -1) = 0 := by decide
    have hcast : ∀ b : Bool, Formation.sign b = ((if b then (1 : ℤ) else -1 : ℤ) : ℝ) := by
      intro b; cases b <;> simp [Formation.sign]
    simp_rw [hcast, ← Int.cast_sum, this]; norm_num
  have hc1ff : ((Finset.range 12).filter fun j => xor12 j = false ∧ word xor12 1 (j + 1) = ![false]).card = 3 := by decide
  have hc1tf : ((Finset.range 12).filter fun j => xor12 j = true ∧ word xor12 1 (j + 1) = ![false]).card = 3 := by decide
  have hs1ff : ∑ j ∈ (Finset.range 12).filter (fun j => xor12 j = false ∧ word xor12 1 (j + 1) = ![false]),
      Formation.sign (xor12 (j + 2 + 0)) = (-1 : ℝ) := by
    have : ∑ j ∈ (Finset.range 12).filter (fun j => xor12 j = false ∧ word xor12 1 (j + 1) = ![false]),
        (if xor12 (j + 2 + 0) then (1 : ℤ) else -1) = -1 := by decide
    have hcast : ∀ b : Bool, Formation.sign b = ((if b then (1 : ℤ) else -1 : ℤ) : ℝ) := by
      intro b; cases b <;> simp [Formation.sign]
    simp_rw [hcast, ← Int.cast_sum, this]; norm_num
  have hs1tf : ∑ j ∈ (Finset.range 12).filter (fun j => xor12 j = true ∧ word xor12 1 (j + 1) = ![false]),
      Formation.sign (xor12 (j + 2 + 0)) = (1 : ℝ) := by
    have : ∑ j ∈ (Finset.range 12).filter (fun j => xor12 j = true ∧ word xor12 1 (j + 1) = ![false]),
        (if xor12 (j + 2 + 0) then (1 : ℤ) else -1) = 1 := by decide
    have hcast : ∀ b : Bool, Formation.sign b = ((if b then (1 : ℤ) else -1 : ℤ) : ℝ) := by
      intro b; cases b <;> simp [Formation.sign]
    simp_rw [hcast, ← Int.cast_sum, this]; norm_num
  have hc1ft : ((Finset.range 12).filter fun j => xor12 j = false ∧ word xor12 1 (j + 1) = ![true]).card = 3 := by decide
  have hc1tt : ((Finset.range 12).filter fun j => xor12 j = true ∧ word xor12 1 (j + 1) = ![true]).card = 3 := by decide
  have hs1ft : ∑ j ∈ (Finset.range 12).filter (fun j => xor12 j = false ∧ word xor12 1 (j + 1) = ![true]),
      Formation.sign (xor12 (j + 2 + 0)) = (1 : ℝ) := by
    have : ∑ j ∈ (Finset.range 12).filter (fun j => xor12 j = false ∧ word xor12 1 (j + 1) = ![true]),
        (if xor12 (j + 2 + 0) then (1 : ℤ) else -1) = 1 := by decide
    have hcast : ∀ b : Bool, Formation.sign b = ((if b then (1 : ℤ) else -1 : ℤ) : ℝ) := by
      intro b; cases b <;> simp [Formation.sign]
    simp_rw [hcast, ← Int.cast_sum, this]; norm_num
  have hs1tt : ∑ j ∈ (Finset.range 12).filter (fun j => xor12 j = true ∧ word xor12 1 (j + 1) = ![true]),
      Formation.sign (xor12 (j + 2 + 0)) = (-1 : ℝ) := by
    have : ∑ j ∈ (Finset.range 12).filter (fun j => xor12 j = true ∧ word xor12 1 (j + 1) = ![true]),
        (if xor12 (j + 2 + 0) then (1 : ℤ) else -1) = -1 := by decide
    have hcast : ∀ b : Bool, Formation.sign b = ((if b then (1 : ℤ) else -1 : ℤ) : ℝ) := by
      intro b; cases b <;> simp [Formation.sign]
    simp_rw [hcast, ← Int.cast_sum, this]; norm_num
  have hst00f := child_stats_of_periodic_perturbed (by decide : 0 < 12) hper hzd 0 false Fin.elim0 0 (by decide) hc0f hs00f
  have hst00t := child_stats_of_periodic_perturbed (by decide : 0 < 12) hper hzd 0 true Fin.elim0 0 (by decide) hc0t hs00t
  have hst01f := child_stats_of_periodic_perturbed (by decide : 0 < 12) hper hzd 0 false Fin.elim0 1 (by decide) hc0f hs01f
  have hst01t := child_stats_of_periodic_perturbed (by decide : 0 < 12) hper hzd 0 true Fin.elim0 1 (by decide) hc0t hs01t
  have hst1ff := child_stats_of_periodic_perturbed (by decide : 0 < 12) hper hzd 1 false ![false] 0 (by decide) hc1ff hs1ff
  have hst1tf := child_stats_of_periodic_perturbed (by decide : 0 < 12) hper hzd 1 true ![false] 0 (by decide) hc1tf hs1tf
  have hst1ft := child_stats_of_periodic_perturbed (by decide : 0 < 12) hper hzd 1 false ![true] 0 (by decide) hc1ft hs1ft
  have hst1tt := child_stats_of_periodic_perturbed (by decide : 0 < 12) hper hzd 1 true ![true] 0 (by decide) hc1tt hs1tt
  have hfr0 := empFreq_of_rates hst00f.1 hst00t.1 (by norm_num)
  have hfr1f := empFreq_of_rates hst1ff.1 hst1tf.1 (by norm_num)
  have hfr1t := empFreq_of_rates hst1ft.1 hst1tt.1 (by norm_num)
  refine ⟨?_, ?_, ?_, ?_⟩
  · have h := (noisy_tree_consistency (fun _ : Fin 1 => (1 : ℝ)) xor12 0 Fin.elim0
      (((6 : ℕ) : ℝ) / (12 : ℝ) / (((6 : ℕ) : ℝ) / (12 : ℝ) + ((6 : ℕ) : ℝ) / (12 : ℝ)))
      (fun _ => (0 : ℝ) / ((6 : ℕ) : ℝ)) (fun _ => (0 : ℝ) / ((6 : ℕ) : ℝ))
      (fun i => by fin_cases i; exact hst00f.2.1) (fun i => by fin_cases i; exact hst00t.2.1)
      hfr0 (fun i => by fin_cases i; exact hst00f.2.2) (fun i => by fin_cases i; exact hst00t.2.2) 0).1
    have hv : sepVal (fun _ : Fin 1 => (1 : ℝ))
        (((6 : ℕ) : ℝ) / (12 : ℝ) / (((6 : ℕ) : ℝ) / (12 : ℝ) + ((6 : ℕ) : ℝ) / (12 : ℝ)))
        (1 - ((6 : ℕ) : ℝ) / (12 : ℝ) / (((6 : ℕ) : ℝ) / (12 : ℝ) + ((6 : ℕ) : ℝ) / (12 : ℝ)))
        (fun _ => clip ((0 : ℝ) / ((6 : ℕ) : ℝ))) (fun _ => clip ((0 : ℝ) / ((6 : ℕ) : ℝ))) = 0 := by
      norm_num [sepVal, clip]
    rwa [hv] at h
  · have h := (noisy_tree_consistency γ₂ xor12 0 Fin.elim0
      (((6 : ℕ) : ℝ) / (12 : ℝ) / (((6 : ℕ) : ℝ) / (12 : ℝ) + ((6 : ℕ) : ℝ) / (12 : ℝ)))
      ![(0 : ℝ) / ((6 : ℕ) : ℝ), (0 : ℝ) / ((6 : ℕ) : ℝ)]
      ![(0 : ℝ) / ((6 : ℕ) : ℝ), (0 : ℝ) / ((6 : ℕ) : ℝ)]
      (fun i => by fin_cases i; exact hst00f.2.1; exact hst01f.2.1)
      (fun i => by fin_cases i; exact hst00t.2.1; exact hst01t.2.1)
      hfr0
      (fun i => by fin_cases i; exact hst00f.2.2; exact hst01f.2.2)
      (fun i => by fin_cases i; exact hst00t.2.2; exact hst01t.2.2) 0).1
    have hv : sepVal γ₂
        (((6 : ℕ) : ℝ) / (12 : ℝ) / (((6 : ℕ) : ℝ) / (12 : ℝ) + ((6 : ℕ) : ℝ) / (12 : ℝ)))
        (1 - ((6 : ℕ) : ℝ) / (12 : ℝ) / (((6 : ℕ) : ℝ) / (12 : ℝ) + ((6 : ℕ) : ℝ) / (12 : ℝ)))
        (fun i => clip ((![(0 : ℝ) / ((6 : ℕ) : ℝ), (0 : ℝ) / ((6 : ℕ) : ℝ)] : Fin 2 → ℝ) i))
        (fun i => clip ((![(0 : ℝ) / ((6 : ℕ) : ℝ), (0 : ℝ) / ((6 : ℕ) : ℝ)] : Fin 2 → ℝ) i)) = 0 := by
      norm_num [sepVal, Fin.sum_univ_two, clip]
    rwa [hv] at h
  · have h := (noisy_tree_consistency (fun _ : Fin 1 => (1 : ℝ)) xor12 1 ![false]
      (((3 : ℕ) : ℝ) / (12 : ℝ) / (((3 : ℕ) : ℝ) / (12 : ℝ) + ((3 : ℕ) : ℝ) / (12 : ℝ)))
      (fun _ => (-1 : ℝ) / ((3 : ℕ) : ℝ)) (fun _ => (1 : ℝ) / ((3 : ℕ) : ℝ))
      (fun i => by fin_cases i; exact hst1ff.2.1) (fun i => by fin_cases i; exact hst1tf.2.1)
      hfr1f (fun i => by fin_cases i; exact hst1ff.2.2) (fun i => by fin_cases i; exact hst1tf.2.2) 0).1
    have hv : sepVal (fun _ : Fin 1 => (1 : ℝ))
        (((3 : ℕ) : ℝ) / (12 : ℝ) / (((3 : ℕ) : ℝ) / (12 : ℝ) + ((3 : ℕ) : ℝ) / (12 : ℝ)))
        (1 - ((3 : ℕ) : ℝ) / (12 : ℝ) / (((3 : ℕ) : ℝ) / (12 : ℝ) + ((3 : ℕ) : ℝ) / (12 : ℝ)))
        (fun _ => clip ((-1 : ℝ) / ((3 : ℕ) : ℝ))) (fun _ => clip ((1 : ℝ) / ((3 : ℕ) : ℝ))) =
        (1 / 32 : ℝ) := by
      norm_num [sepVal, clip]
    rwa [hv] at h
  · have h := (noisy_tree_consistency (fun _ : Fin 1 => (1 : ℝ)) xor12 1 ![true]
      (((3 : ℕ) : ℝ) / (12 : ℝ) / (((3 : ℕ) : ℝ) / (12 : ℝ) + ((3 : ℕ) : ℝ) / (12 : ℝ)))
      (fun _ => (1 : ℝ) / ((3 : ℕ) : ℝ)) (fun _ => (-1 : ℝ) / ((3 : ℕ) : ℝ))
      (fun i => by fin_cases i; exact hst1ft.2.1) (fun i => by fin_cases i; exact hst1tt.2.1)
      hfr1t (fun i => by fin_cases i; exact hst1ft.2.2) (fun i => by fin_cases i; exact hst1tt.2.2) 0).1
    have hv : sepVal (fun _ : Fin 1 => (1 : ℝ))
        (((3 : ℕ) : ℝ) / (12 : ℝ) / (((3 : ℕ) : ℝ) / (12 : ℝ) + ((3 : ℕ) : ℝ) / (12 : ℝ)))
        (1 - ((3 : ℕ) : ℝ) / (12 : ℝ) / (((3 : ℕ) : ℝ) / (12 : ℝ) + ((3 : ℕ) : ℝ) / (12 : ℝ)))
        (fun _ => clip ((1 : ℝ) / ((3 : ℕ) : ℝ))) (fun _ => clip ((-1 : ℝ) / ((3 : ℕ) : ℝ))) =
        (1 / 32 : ℝ) := by
      norm_num [sepVal, clip]
    rwa [hv] at h

/-! ## Part 2: Autonomous physical phase-gap acquisition via `Spine.canonPhaseFlow` (`A_φ`)

Instead of passing `arccos(gateAlign)` directly into `Spine.clr`, two unit oscillators
with symmetric coupling `Kφ` and relative frequency detuning `Δω` evolve under
`Spine.canonPhaseFlow` (`A_φ`), producing the Adler phase-gap dynamics
`θ_{n+1} = θ_n + τ (Δω_n - 2 Kφ sin θ_n)`. The living Bessel CLR bond
`k_{n+1} = k_n + Spine.clr η r⁻¹ θ_n k_n` reads the live evolving phase gap `θ_n`
directly. Honest scope: `dynDetune` remains an explicit frequency transducer converting
empirical surplus `v - c` into detuning `Δω`; unforced emergence of `Δω` from raw
oscillator circuits without a transducer remains open. -/

/-- Symmetric two-site coupling matrix of strength `Kφ` for a coupled phase pair. -/
def symmPair (Kφ : NNReal) : Coupling (Fin 2) :=
  fun i j => if i = j then 0 else Kφ

/-- **Rooting Adler phase locking on the Spine (`A_φ`).** The phase-difference drift
of two unit-amplitude oscillators coupled symmetrically by `Kφ` with detuning
`![0, Δω]` under `Spine.canonPhaseFlow` equals `Δω - 2 Kφ sin(φ₁ - φ₀)`. -/
theorem adler_on_spine (Kφ : NNReal) (Δω φ₀ φ₁ : ℝ) :
    Spine.canonPhaseFlow (symmPair Kφ) ![0, Δω] 0 (Spine.unitState ![φ₀, φ₁]) 1 -
    Spine.canonPhaseFlow (symmPair Kφ) ![0, Δω] 0 (Spine.unitState ![φ₀, φ₁]) 0 =
      Δω - 2 * (Kφ : ℝ) * Real.sin (φ₁ - φ₀) := by
  unfold Spine.canonPhaseFlow Spine.unitState Spine.Kr symmPair
  simp only [Fin.sum_univ_two, Fin.isValue, Matrix.cons_val_zero, Matrix.cons_val_one,
    Pi.zero_apply, ↓reduceIte, zero_add, add_zero, NNReal.coe_zero, NNReal.coe_one,
    mul_one, Fin.one_eq_zero_iff, Fin.zero_eq_one_iff, Nat.reduceEqDiff,
    ← Real.Angle.coe_sub, Real.Angle.sin_coe, sub_self, Real.sin_zero, mul_zero]
  rw [show φ₀ - φ₁ = -(φ₁ - φ₀) by ring, Real.sin_neg]
  ring

/-- Single discrete Euler step of the Adler phase-gap dynamics `A_φ`. -/
def adlerStep (τ Kφ Δω θ : ℝ) : ℝ :=
  θ + τ * (Δω - 2 * Kφ * Real.sin θ)

/-- Iterated Adler phase-gap trajectory driven by a time-varying detuning stream `Δω`. -/
def adlerTraj (τ Kφ : ℝ) (Δω : ℕ → ℝ) (θ₀ : ℝ) : ℕ → ℝ
  | 0 => θ₀
  | n + 1 => adlerStep τ Kφ (Δω n) (adlerTraj τ Kφ Δω θ₀ n)

/-- Target alignment clamped inside `[2/r, 1]` (strictly positive and containing the
critical CLR alignment `4/r` in its interior whenever `r > 4`). -/
def dynAlign (r β c v : ℝ) : ℝ :=
  min 1 (max (2 / r) (4 / r + β * (v - c)))

/-- Explicit frequency-detuning transducer `Δω = 2 Kφ √(1 - a²)` corresponding to
target alignment `a = dynAlign r β c v`. -/
def dynDetune (Kφ r β c v : ℝ) : ℝ :=
  2 * Kφ * Real.sqrt (1 - (dynAlign r β c v) ^ 2)

private lemma dynAlign_bounds {r : ℝ} (hr4 : 4 < r) (β c v : ℝ) :
    2 / r ≤ dynAlign r β c v ∧ dynAlign r β c v ≤ 1 := by
  have hr : 0 < r := by linarith
  have h2r : 2 / r ≤ 1 := (div_le_one hr).mpr (by linarith)
  unfold dynAlign
  exact ⟨le_min h2r (le_max_left _ _), min_le_left _ _⟩

private lemma arccos_le_arccos_of_le {x y : ℝ} (hx : -1 ≤ x) (hxy : x ≤ y) (hy : y ≤ 1) :
    Real.arccos y ≤ Real.arccos x := by
  rcases eq_or_lt_of_le hxy with rfl | hlt
  · exact le_rfl
  · exact (Real.strictAntiOn_arccos ⟨hx, hxy.trans hy⟩ ⟨hx.trans hxy, hy⟩ hlt).le

/-- **Uniform invariance and geometric contraction of Adler phase locking.** For `r > 4`,
`0 < 2 Kφ τ ≤ 1`, and any target alignment `a ∈ [2/r, 1]`, the discrete Adler step maps
the locking basin `[0, arccos(2/r)]` into itself and contracts distance to `arccos a`
by at least `1 - 4 Kφ τ / r`. -/
theorem adler_invariant_and_contraction {r Kφ τ a θ : ℝ} (hr4 : 4 < r)
    (hK : 0 < Kφ) (hτ : 0 < τ) (hstep : 2 * Kφ * τ ≤ 1)
    (ha0 : 2 / r ≤ a) (ha1 : a ≤ 1)
    (hθ0 : 0 ≤ θ) (hθ1 : θ ≤ Real.arccos (2 / r)) :
    let Δω := 2 * Kφ * Real.sqrt (1 - a ^ 2)
    let θStar := Real.arccos a
    let θ' := adlerStep τ Kφ Δω θ
    0 ≤ θ' ∧ θ' ≤ Real.arccos (2 / r) ∧
    |θ' - θStar| ≤ (1 - 4 * Kφ * τ / r) * |θ - θStar| := by
  dsimp only
  have hr : 0 < r := by linarith
  have h2r_pos : 0 < 2 / r := by positivity
  have h2r_le1 : 2 / r ≤ 1 := (div_le_one hr).mpr (by linarith)
  have hθStar0 : 0 ≤ Real.arccos a := Real.arccos_nonneg a
  have hθStar_le : Real.arccos a ≤ Real.arccos (2 / r) :=
    arccos_le_arccos_of_le (by linarith) ha0 ha1
  have hmax_le_pi : Real.arccos (2 / r) ≤ Real.pi := Real.arccos_le_pi _
  have hΔ : 2 * Kφ * Real.sqrt (1 - a ^ 2) = 2 * Kφ * Real.sin (Real.arccos a) := by
    rw [Real.sin_arccos]
  have hmvt : ∀ u v : ℝ, 0 ≤ u → u ≤ v → v ≤ Real.arccos (2 / r) →
      (2 / r) * (v - u) ≤ Real.sin v - Real.sin u ∧ Real.sin v - Real.sin u ≤ v - u := by
    intro u v hu huv hv
    rcases eq_or_lt_of_le huv with rfl | hlt
    · simp
    · obtain ⟨ξ, ⟨hξu, hξv⟩, hslope⟩ := exists_deriv_eq_slope Real.sin hlt
        Real.continuous_sin.continuousOn
        (fun x _ => (Real.hasDerivAt_sin x).differentiableAt.differentiableWithinAt)
      rw [Real.deriv_sin] at hslope
      have hdiff : Real.sin v - Real.sin u = Real.cos ξ * (v - u) := by
        have hne : v - u ≠ 0 := by linarith
        field_simp [hne] at hslope
        linarith
      have hcos_lo : 2 / r ≤ Real.cos ξ := by
        have hcos_le : Real.cos (Real.arccos (2 / r)) ≤ Real.cos ξ :=
          Real.cos_le_cos_of_nonneg_of_le_pi (by linarith) hmax_le_pi (by linarith)
        rwa [Real.cos_arccos (by linarith) h2r_le1] at hcos_le
      have hcos_hi : Real.cos ξ ≤ 1 := Real.cos_le_one ξ
      rw [hdiff]
      exact ⟨by nlinarith, by nlinarith⟩
  have hrew : adlerStep τ Kφ (2 * Kφ * Real.sqrt (1 - a ^ 2)) θ - Real.arccos a =
      (θ - Real.arccos a) - 2 * Kφ * τ * (Real.sin θ - Real.sin (Real.arccos a)) := by
    unfold adlerStep; rw [hΔ]; ring
  have h2k_pos : 0 < 2 * Kφ * τ := by positivity
  rcases le_total (Real.arccos a) θ with hge | hle
  · obtain ⟨hlo, hhi⟩ := hmvt (Real.arccos a) θ hθStar0 hge hθ1
    have hsin_nn : 0 ≤ Real.sin θ - Real.sin (Real.arccos a) :=
      le_trans (mul_nonneg h2r_pos.le (sub_nonneg.mpr hge)) hlo
    have hmul_hi : 2 * Kφ * τ * (Real.sin θ - Real.sin (Real.arccos a)) ≤ θ - Real.arccos a := by
      simpa only [one_mul] using mul_le_mul hstep hhi hsin_nn zero_le_one
    have hdiff_nn : 0 ≤ adlerStep τ Kφ (2 * Kφ * Real.sqrt (1 - a ^ 2)) θ - Real.arccos a := by
      rw [hrew]; linarith
    have hdiff_le : adlerStep τ Kφ (2 * Kφ * Real.sqrt (1 - a ^ 2)) θ - Real.arccos a ≤
        (1 - 4 * Kφ * τ / r) * (θ - Real.arccos a) := by
      rw [hrew]
      have hmul := mul_le_mul_of_nonneg_left hlo h2k_pos.le
      have hident : (1 - 4 * Kφ * τ / r) * (θ - Real.arccos a) =
          (θ - Real.arccos a) - 2 * Kφ * τ * ((2 / r) * (θ - Real.arccos a)) := by ring
      linarith
    have hstep_le_θ : adlerStep τ Kφ (2 * Kφ * Real.sqrt (1 - a ^ 2)) θ ≤ θ := by
      have : 0 ≤ 2 * Kφ * τ * (Real.sin θ - Real.sin (Real.arccos a)) :=
        mul_nonneg h2k_pos.le hsin_nn
      linarith [hrew]
    refine ⟨by linarith, by linarith, ?_⟩
    rw [abs_of_nonneg hdiff_nn, abs_of_nonneg (sub_nonneg.mpr hge)]
    exact hdiff_le
  · obtain ⟨hlo, hhi⟩ := hmvt θ (Real.arccos a) hθ0 hle hθStar_le
    have hsin_nn : 0 ≤ Real.sin (Real.arccos a) - Real.sin θ :=
      le_trans (mul_nonneg h2r_pos.le (sub_nonneg.mpr hle)) hlo
    have hmul_hi : 2 * Kφ * τ * (Real.sin (Real.arccos a) - Real.sin θ) ≤ Real.arccos a - θ := by
      simpa only [one_mul] using mul_le_mul hstep hhi hsin_nn zero_le_one
    have hrew' : Real.arccos a - adlerStep τ Kφ (2 * Kφ * Real.sqrt (1 - a ^ 2)) θ =
        (Real.arccos a - θ) - 2 * Kφ * τ * (Real.sin (Real.arccos a) - Real.sin θ) := by
      linarith [hrew]
    have hdiff_nn : 0 ≤ Real.arccos a - adlerStep τ Kφ (2 * Kφ * Real.sqrt (1 - a ^ 2)) θ := by
      rw [hrew']; linarith
    have hdiff_le : Real.arccos a - adlerStep τ Kφ (2 * Kφ * Real.sqrt (1 - a ^ 2)) θ ≤
        (1 - 4 * Kφ * τ / r) * (Real.arccos a - θ) := by
      rw [hrew']
      have hmul := mul_le_mul_of_nonneg_left hlo h2k_pos.le
      have hident : (1 - 4 * Kφ * τ / r) * (Real.arccos a - θ) =
          (Real.arccos a - θ) - 2 * Kφ * τ * ((2 / r) * (Real.arccos a - θ)) := by ring
      linarith
    have hθ_le_step : θ ≤ adlerStep τ Kφ (2 * Kφ * Real.sqrt (1 - a ^ 2)) θ := by
      have : 0 ≤ 2 * Kφ * τ * (Real.sin (Real.arccos a) - Real.sin θ) :=
        mul_nonneg h2k_pos.le hsin_nn
      linarith [hrew']
    refine ⟨by linarith, by linarith, ?_⟩
    rw [abs_sub_comm, abs_of_nonneg hdiff_nn, abs_sub_comm θ (Real.arccos a),
      abs_of_nonneg (sub_nonneg.mpr hle)]
    exact hdiff_le

/-- **Autonomous Adler phase locking under time-varying empirical valuation.** From ANY
initial phase gap `θ₀ ∈ [0, arccos(2/r)]`, whenever the surplus stream `v n → V`, the
discrete `Spine.canonPhaseFlow` trajectory remains inside `[0, arccos(2/r)]`, locks to
`arccos(dynAlign r β c V)`, and its cosine converges to `dynAlign r β c V`. -/
theorem adler_locks {r Kφ τ β c V θ₀ : ℝ} (hr4 : 4 < r)
    (hK : 0 < Kφ) (hτ : 0 < τ) (hstep : 2 * Kφ * τ ≤ 1)
    (hθ₀0 : 0 ≤ θ₀) (hθ₀1 : θ₀ ≤ Real.arccos (2 / r))
    {v : ℕ → ℝ} (hv : Tendsto v atTop (𝓝 V)) :
    let θ := adlerTraj τ Kφ (fun n => dynDetune Kφ r β c (v n)) θ₀
    (∀ n, 0 ≤ θ n ∧ θ n ≤ Real.arccos (2 / r) ∧ 2 / r ≤ Real.cos (θ n)) ∧
    Tendsto θ atTop (𝓝 (Real.arccos (dynAlign r β c V))) ∧
    Tendsto (fun n => Real.cos (θ n)) atTop (𝓝 (dynAlign r β c V)) := by
  dsimp only
  have hr : 0 < r := by linarith
  have h2r_pos : 0 < 2 / r := by positivity
  have h2r_le1 : 2 / r ≤ 1 := (div_le_one hr).mpr (by linarith)
  let θ := adlerTraj τ Kφ (fun n => dynDetune Kφ r β c (v n)) θ₀
  have hinv : ∀ n, 0 ≤ θ n ∧ θ n ≤ Real.arccos (2 / r) := by
    intro n
    induction n with
    | zero => exact ⟨hθ₀0, hθ₀1⟩
    | succ n ih =>
      have ha := dynAlign_bounds hr4 β c (v n)
      have hc := adler_invariant_and_contraction hr4 hK hτ hstep ha.1 ha.2 ih.1 ih.2
      exact ⟨hc.1, hc.2.1⟩
  have hcos_lb : ∀ n, 2 / r ≤ Real.cos (θ n) := by
    intro n
    have hle := Real.cos_le_cos_of_nonneg_of_le_pi (hinv n).1 (Real.arccos_le_pi _) (hinv n).2
    rwa [Real.cos_arccos (by linarith) h2r_le1] at hle
  let q : ℝ := 1 - 4 * Kφ * τ / r
  have hq_lt1 : q < 1 := by
    unfold q; linarith [show 0 < 4 * Kφ * τ / r by positivity]
  have hq_nn : 0 ≤ q := by
    unfold q
    have h4 : 4 * Kφ * τ / r ≤ 2 / r := by
      have : 4 * Kφ * τ ≤ 2 := by linarith
      exact div_le_div_of_nonneg_right this hr.le
    linarith
  have halign_cont : Continuous (dynAlign r β c) := by unfold dynAlign; fun_prop
  have htarget_lim : Tendsto (fun n => Real.arccos (dynAlign r β c (v n))) atTop
      (𝓝 (Real.arccos (dynAlign r β c V))) :=
    (Real.continuous_arccos.comp halign_cont).tendsto V |>.comp hv
  have hθ_lim : Tendsto θ atTop (𝓝 (Real.arccos (dynAlign r β c V))) := by
    let θStar := Real.arccos (dynAlign r β c V)
    have h1mq : 0 < 1 - q := by linarith
    refine Metric.tendsto_nhds.mpr fun ε hε => ?_
    let δ := (1 - q) * (ε / 2) / (1 + q)
    have hδpos : 0 < δ := by unfold δ; positivity
    obtain ⟨N, hN⟩ := eventually_atTop.1 (Metric.tendsto_nhds.mp htarget_lim δ hδpos)
    have hstep_err : ∀ n ≥ N, |θ (n + 1) - θStar| ≤ q * |θ n - θStar| + (1 - q) * (ε / 2) := by
      intro n hn
      have ha := dynAlign_bounds hr4 β c (v n)
      have hc := (adler_invariant_and_contraction hr4 hK hτ hstep ha.1 ha.2 (hinv n).1 (hinv n).2).2.2
      let tn := Real.arccos (dynAlign r β c (v n))
      change |θ (n + 1) - tn| ≤ q * |θ n - tn| at hc
      have htn : |tn - θStar| < δ := by simpa [Real.dist_eq, tn, θStar] using hN n hn
      have htri1 : |θ (n + 1) - θStar| ≤ |θ (n + 1) - tn| + |tn - θStar| := by
        simpa [sub_add_sub_cancel] using abs_add_le (θ (n + 1) - tn) (tn - θStar)
      have htri2 : |θ n - tn| ≤ |θ n - θStar| + |tn - θStar| := by
        have := abs_add_le (θ n - θStar) (θStar - tn)
        rw [sub_add_sub_cancel, abs_sub_comm θStar tn] at this
        exact this
      have hmul : q * |θ n - tn| ≤ q * |θ n - θStar| + q * |tn - θStar| := by
        nlinarith [mul_le_mul_of_nonneg_left htri2 hq_nn]
      have hbound_δ : (1 + q) * |tn - θStar| ≤ (1 - q) * (ε / 2) := by
        have h1q : 0 < 1 + q := by linarith
        have hle : |tn - θStar| ≤ δ := htn.le
        have hmul' := mul_le_mul_of_nonneg_left hle h1q.le
        have hcancel : (1 + q) * δ = (1 - q) * (ε / 2) := by
          unfold δ; field_simp [h1q.ne']
        linarith
      linarith
    have htail : ∀ m, |θ (N + m) - θStar| ≤ q ^ m * |θ N - θStar| + ε / 2 := by
      intro m
      induction m with
      | zero => simp; linarith
      | succ m ih =>
        rw [Nat.add_succ, pow_succ', mul_assoc]
        have h1 := hstep_err (N + m) (Nat.le_add_right N m)
        have h2 := mul_le_mul_of_nonneg_left ih hq_nn
        linarith
    have hdec := (tendsto_pow_atTop_nhds_zero_of_lt_one hq_nn hq_lt1).mul_const |θ N - θStar|
    rw [zero_mul] at hdec
    obtain ⟨M, hM⟩ := eventually_atTop.1 (hdec.eventually (gt_mem_nhds (half_pos hε)))
    refine eventually_atTop.2 ⟨N + M, fun n hn => ?_⟩
    obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le (show N ≤ n by omega)
    rw [Real.dist_eq]
    have hsmall : q ^ m * |θ N - θStar| < ε / 2 := hM m (by omega)
    linarith [htail m]
  have hcos_lim : Tendsto (fun n => Real.cos (θ n)) atTop (𝓝 (dynAlign r β c V)) := by
    have ha := dynAlign_bounds hr4 β c V
    have h := (Real.continuous_cos.tendsto _).comp hθ_lim
    simpa only [Function.comp_def, Real.cos_arccos (by linarith) ha.2] using h
  exact ⟨fun n => ⟨(hinv n).1, (hinv n).2, hcos_lb n⟩, hθ_lim, hcos_lim⟩

/-- **Adler phase-slip failure control (`Δω > 2 Kφ`, `Kφ ≥ 0`).** When frequency detuning
exceeds the locking bandwidth `2 Kφ`, the discrete phase gap slips monotonically to `+∞`
from every initial phase `θ₀`. -/
theorem adler_unlocked_drift {τ Kφ Δω : ℝ} (hτ : 0 < τ) (hK : 0 ≤ Kφ) (hslip : 2 * Kφ < Δω) (θ₀ : ℝ) :
    (∀ n : ℕ, θ₀ + (n : ℝ) * (τ * (Δω - 2 * Kφ)) ≤ adlerTraj τ Kφ (fun _ => Δω) θ₀ n) ∧
    Tendsto (adlerTraj τ Kφ (fun _ => Δω) θ₀) atTop atTop := by
  have hstep_inc : ∀ θ, θ + τ * (Δω - 2 * Kφ) ≤ adlerStep τ Kφ Δω θ := by
    intro θ
    unfold adlerStep
    have h1 : 2 * Kφ * Real.sin θ ≤ 2 * Kφ := by
      have := mul_le_mul_of_nonneg_left (Real.sin_le_one θ) (show 0 ≤ 2 * Kφ by linarith)
      linarith
    have h2 : τ * (Δω - 2 * Kφ) ≤ τ * (Δω - 2 * Kφ * Real.sin θ) :=
      mul_le_mul_of_nonneg_left (by linarith) hτ.le
    linarith
  have hlin : ∀ n : ℕ, θ₀ + (n : ℝ) * (τ * (Δω - 2 * Kφ)) ≤ adlerTraj τ Kφ (fun _ => Δω) θ₀ n := by
    intro n
    induction n with
    | zero => simp [adlerTraj]
    | succ n ih =>
      rw [adlerTraj, Nat.cast_add, Nat.cast_one]
      have h1 := hstep_inc (adlerTraj τ Kφ (fun _ => Δω) θ₀ n)
      linarith
  refine ⟨hlin, tendsto_atTop_mono hlin ?_⟩
  have hpos : 0 < τ * (Δω - 2 * Kφ) := by nlinarith
  exact tendsto_atTop_add_const_left atTop θ₀ (tendsto_natCast_atTop_atTop.atTop_mul_const hpos)

/-- **Anti-aligned unstable equilibrium control (`θ_u = π - arccos a`).** Even when
the target alignment `a ∈ [2/r, 1]` is supercritical (`a > 4/r`), the anti-aligned
angle `π - arccos a` is a fixed point of `adlerStep` with negative alignment `cos θ_u = -a < 0`,
causing `Spine.clr` to strictly drain any positive bond (`Spine.clr η r⁻¹ θ_u k < 0`). -/
theorem adler_unstable_equilibrium {r Kφ τ η a k : ℝ} (hr4 : 4 < r)
    (ha0 : 2 / r ≤ a) (ha1 : a ≤ 1) (hη : 0 < η) (hk : 0 < k) :
    let θu := Real.pi - Real.arccos a
    adlerStep τ Kφ (2 * Kφ * Real.sqrt (1 - a ^ 2)) θu = θu ∧
    Real.cos θu = -a ∧
    Spine.clr η r⁻¹ θu k < 0 := by
  dsimp only
  have hr : 0 < r := by linarith
  have ha_pos : 0 < a := lt_of_lt_of_le (by positivity) ha0
  have hsin : Real.sin (Real.pi - Real.arccos a) = Real.sqrt (1 - a ^ 2) := by
    rw [Real.sin_pi_sub, Real.sin_arccos]
  have hcos : Real.cos (Real.pi - Real.arccos a) = -a := by
    rw [Real.cos_pi_sub, Real.cos_arccos (by linarith) ha1]
  refine ⟨by unfold adlerStep; rw [hsin]; ring, hcos, ?_⟩
  unfold Spine.clr
  rw [hcos]
  have hRpos : 0 < Bessel.R0 k := div_pos (Bessel.I1_pos k hk) (Bessel.I0_pos k)
  have hneg : Bessel.R0 k * (-a) - 2 * r⁻¹ * k < 0 := by
    have h1 : 0 < Bessel.R0 k * a := mul_pos hRpos ha_pos
    have h2 : 0 < 2 * r⁻¹ * k := by positivity
    linarith
  exact mul_neg_of_pos_of_neg hη hneg

/-- Single-bond Bessel CLR trajectory driven directly by a live phase-gap sequence `θ`. -/
def clrCosTraj (η r : ℝ) (θ : ℕ → ℝ) (k₀ : ℝ) : ℕ → ℝ
  | 0 => k₀
  | n + 1 => clrCosTraj η r θ k₀ n + Spine.clr η r⁻¹ (θ n) (clrCosTraj η r θ k₀ n)

/-- Explicit supercritical persistence floor `√(2δ/(4+δ))` for a live cosine limit `aLim > 4/r`,
using half the margin `δ = (r * aLim - 4) / 2` so strict inequality holds even when `aLim = 1`. -/
def cosFloor (r aLim : ℝ) : ℝ :=
  let δ := (r * aLim - 4) / 2
  Real.sqrt (2 * δ / (4 + δ))

/-- **General live-phase Bessel CLR dichotomy.** For any live phase trajectory `θ` with
nonnegative cosine `0 ≤ cos(θ n)` converging to `aLim`:
1. Under `0 < η`, `2η < r`, `k₀ > 0`, the bond remains strictly inside `(0, max k₀ (r/2)]`.
2. Subcritical (`aLim < 4/r`): the bond dissolves geometrically to `0`.
3. Supercritical (`4 < r` and `4/r < aLim`): the bond ignites in finite time above
   `cosFloor r aLim > 0` and persists inside `[cosFloor r aLim, max k₀ (r/2)]` forever. -/
theorem clr_cos_dynamics {η r k₀ aLim : ℝ} (hη : 0 < η) (hcfl : 2 * η < r) (hk₀ : 0 < k₀)
    {θ : ℕ → ℝ} (hcos_nn : ∀ n, 0 ≤ Real.cos (θ n))
    (hcos_lim : Tendsto (fun n => Real.cos (θ n)) atTop (𝓝 aLim)) :
    (∀ n, 0 < clrCosTraj η r θ k₀ n ∧ clrCosTraj η r θ k₀ n ≤ max k₀ (r / 2)) ∧
    (aLim < 4 / r → Tendsto (clrCosTraj η r θ k₀) atTop (𝓝 0)) ∧
    (4 < r → 4 / r < aLim →
      0 < cosFloor r aLim ∧ ∀ᶠ n in atTop,
        cosFloor r aLim ≤ clrCosTraj η r θ k₀ n ∧
        clrCosTraj η r θ k₀ n ≤ max k₀ (r / 2)) := by
  have hr : 0 < r := by linarith
  have h1m : 0 < 1 - 2 * η / r := by rw [sub_pos, div_lt_one hr]; linarith
  have hstep_eq : ∀ n k, k + Spine.clr η r⁻¹ (θ n) k =
      (1 - 2 * η / r) * k + η * Real.cos (θ n) * Bessel.R0 k := by
    intro n k; unfold Spine.clr; field_simp [hr.ne']; ring
  have hinv : ∀ n, 0 < clrCosTraj η r θ k₀ n ∧ clrCosTraj η r θ k₀ n ≤ max k₀ (r / 2) := by
    intro n
    induction n with
    | zero => exact ⟨hk₀, le_max_left _ _⟩
    | succ n ih =>
      rw [clrCosTraj, hstep_eq]
      have hRpos : 0 < Bessel.R0 (clrCosTraj η r θ k₀ n) :=
        div_pos (Bessel.I1_pos _ ih.1) (Bessel.I0_pos _)
      have hRle1 : Bessel.R0 (clrCosTraj η r θ k₀ n) ≤ 1 := (R0_lt_one _).le
      have hc0 := hcos_nn n
      have hc1 : Real.cos (θ n) ≤ 1 := Real.cos_le_one _
      constructor
      · have : 0 ≤ η * Real.cos (θ n) * Bessel.R0 (clrCosTraj η r θ k₀ n) := by positivity
        nlinarith
      · have hprod : η * Real.cos (θ n) * Bessel.R0 (clrCosTraj η r θ k₀ n) ≤ η := by
          have h1 : Real.cos (θ n) * Bessel.R0 (clrCosTraj η r θ k₀ n) ≤ 1 := by nlinarith
          nlinarith
        have hM : r / 2 ≤ max k₀ (r / 2) := le_max_right _ _
        have hlin : (1 - 2 * η / r) * max k₀ (r / 2) + η ≤ max k₀ (r / 2) := by
          have : η ≤ (2 * η / r) * max k₀ (r / 2) := by
            have heq : (2 * η / r) * (r / 2) = η := by field_simp [hr.ne']
            nlinarith [mul_le_mul_of_nonneg_left hM (show 0 ≤ 2 * η / r by positivity)]
          linarith
        nlinarith [mul_le_mul_of_nonneg_left ih.2 h1m.le]
  refine ⟨hinv, fun hsub => ?_, fun hr4 hsup => ?_⟩
  · let a_hi := (aLim + 4 / r) / 2
    have hlt_a : aLim < a_hi := by unfold a_hi; linarith
    have hhi_lt : a_hi < 4 / r := by unfold a_hi; linarith
    obtain ⟨N, hN⟩ := eventually_atTop.1 (hcos_lim.eventually (gt_mem_nhds hlt_a))
    let ρ := 1 - η * (2 / r - a_hi / 2)
    have hhalf4 : 2 / r = (4 / r) / 2 := by ring
    have hρ_lt1 : ρ < 1 := by unfold ρ; nlinarith [show 0 < 2 / r - a_hi / 2 by linarith]
    have hρ_nn : 0 ≤ ρ := by
      have ha_nn : 0 ≤ aLim := ge_of_tendsto' hcos_lim hcos_nn
      have h2r : 2 * η / r < 1 := (div_lt_one hr).mpr hcfl
      have ha_hi_pos : 0 < a_hi := by unfold a_hi; positivity
      have hrew_ρ : ρ = 1 - 2 * η / r + η * a_hi / 2 := by unfold ρ; ring
      nlinarith
    have hstep : ∀ n ≥ N, clrCosTraj η r θ k₀ (n + 1) ≤ ρ * clrCosTraj η r θ k₀ n := by
      intro n hn
      rw [clrCosTraj, hstep_eq]
      have hkn := (hinv n).1
      have hR := (SettledLattice.R0_lt_half hkn).le
      have hcos_lt := (hN n hn).le
      have h1 : Real.cos (θ n) * Bessel.R0 (clrCosTraj η r θ k₀ n) ≤
          a_hi * (clrCosTraj η r θ k₀ n / 2) :=
        mul_le_mul hcos_lt hR (div_pos (Bessel.I1_pos _ hkn) (Bessel.I0_pos _)).le
          (le_trans (hcos_nn n) hcos_lt)
      have hrew : (1 - 2 * η / r) * clrCosTraj η r θ k₀ n +
          η * (a_hi * (clrCosTraj η r θ k₀ n / 2)) = ρ * clrCosTraj η r θ k₀ n := by
        unfold ρ; field_simp [hr.ne']; ring
      nlinarith [mul_le_mul_of_nonneg_left h1 hη.le]
    have hdec : ∀ m, clrCosTraj η r θ k₀ (N + m) ≤ ρ ^ m * clrCosTraj η r θ k₀ N := by
      intro m
      induction m with
      | zero => simp
      | succ m ih =>
        rw [Nat.add_succ, pow_succ', mul_assoc]
        exact (hstep (N + m) (Nat.le_add_right N m)).trans (mul_le_mul_of_nonneg_left ih hρ_nn)
    have hzero : Tendsto (fun m => ρ ^ m * clrCosTraj η r θ k₀ N) atTop (𝓝 0) := by
      simpa only [zero_mul] using
        (tendsto_pow_atTop_nhds_zero_of_lt_one hρ_nn hρ_lt1).mul_const _
    rw [← tendsto_add_atTop_iff_nat N]
    refine squeeze_zero (fun m => (hinv (m + N)).1.le)
      (fun m => by simpa only [Nat.add_comm N m] using hdec m) hzero
  · let δ := (r * aLim - 4) / 2
    have hδ_pos : 0 < δ := by
      unfold δ; have := (div_lt_iff₀ hr).mp hsup; linarith
    have hal_lt : (4 + δ) / r < aLim := by
      have h4 : 4 < r * aLim := by have := (div_lt_iff₀ hr).mp hsup; linarith [mul_comm aLim r]
      rw [div_lt_iff₀ hr]; unfold δ; linarith [mul_comm aLim r]
    have hkStar_sq : cosFloor r aLim ^ 2 = 2 * δ / (4 + δ) := by
      unfold cosFloor; dsimp only; exact Real.sq_sqrt (by positivity)
    have hkStar_pos : 0 < cosFloor r aLim := by
      unfold cosFloor; dsimp only; exact Real.sqrt_pos.mpr (by positivity)
    obtain ⟨N, hN⟩ := eventually_atTop.1 (hcos_lim.eventually (lt_mem_nhds hal_lt))
    let g := 1 + η * δ / (4 * r)
    have hg_gt1 : 1 < g := by unfold g; linarith [show 0 < η * δ / (4 * r) by positivity]
    have hg_pos : 0 < g := by linarith
    have hgrow : ∀ n ≥ N, ∀ k, 0 < k → k ≤ cosFloor r aLim →
        g * k ≤ k + Spine.clr η r⁻¹ (θ n) k := by
      intro n hn k hk hkle
      rw [hstep_eq]
      have hscha : k * (1 - Bessel.R0 k ^ 2) < 2 * Bessel.R0 k := Bessel.scha_sharp k hk
      have hRhalf : Bessel.R0 k < k / 2 := SettledLattice.R0_lt_half hk
      have hRpos : 0 < Bessel.R0 k := div_pos (Bessel.I1_pos k hk) (Bessel.I0_pos k)
      have hRsq : Bessel.R0 k ^ 2 ≤ cosFloor r aLim ^ 2 / 4 := by
        have : Bessel.R0 k ^ 2 ≤ (k / 2) ^ 2 := by nlinarith
        have : (k / 2) ^ 2 ≤ (cosFloor r aLim / 2) ^ 2 := by nlinarith
        linarith
      have hRlb : k / 2 * (1 - cosFloor r aLim ^ 2 / 4) ≤ Bessel.R0 k := by nlinarith
      have hfac : 0 ≤ 1 - cosFloor r aLim ^ 2 / 4 := by
        rw [hkStar_sq]
        have : 2 * δ / (4 + δ) < 2 := by rw [div_lt_iff₀ (by linarith)]; linarith
        linarith
      have h1 : η * ((4 + δ) / r) * (k / 2 * (1 - cosFloor r aLim ^ 2 / 4)) ≤
          η * Real.cos (θ n) * Bessel.R0 k := by
        calc η * ((4 + δ) / r) * (k / 2 * (1 - cosFloor r aLim ^ 2 / 4))
            ≤ η * ((4 + δ) / r) * Bessel.R0 k := mul_le_mul_of_nonneg_left hRlb (by positivity)
          _ ≤ η * Real.cos (θ n) * Bessel.R0 k :=
              mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (hN n hn).le hη.le) hRpos.le
      have h2 : (1 - 2 * η / r) * k + η * ((4 + δ) / r) * (k / 2 * (1 - cosFloor r aLim ^ 2 / 4)) =
          g * k := by
        rw [hkStar_sq]; unfold g; field_simp [hr.ne', show (4 : ℝ) + δ ≠ 0 by linarith]; ring
      linarith
    have hkeep : ∀ n ≥ N, ∀ k, cosFloor r aLim ≤ k →
        cosFloor r aLim ≤ k + Spine.clr η r⁻¹ (θ n) k := by
      intro n hn k hge
      have hmono : cosFloor r aLim + Spine.clr η r⁻¹ (θ n) (cosFloor r aLim) ≤
          k + Spine.clr η r⁻¹ (θ n) k := by
        rw [hstep_eq, hstep_eq]
        have hRmono : Bessel.R0 (cosFloor r aLim) ≤ Bessel.R0 k :=
          Bessel.R0_strictMonoOn.monotoneOn (Set.mem_Ici.mpr hkStar_pos.le)
            (Set.mem_Ici.mpr (hkStar_pos.le.trans hge)) hge
        nlinarith [mul_le_mul_of_nonneg_left hge h1m.le,
          mul_le_mul_of_nonneg_left hRmono (mul_nonneg hη.le (hcos_nn n))]
      have hup := hgrow n hn (cosFloor r aLim) hkStar_pos le_rfl
      nlinarith
    have hhit : ∃ M ≥ N, cosFloor r aLim ≤ clrCosTraj η r θ k₀ M := by
      by_contra! hnever
      have hgeom : ∀ m, g ^ m * clrCosTraj η r θ k₀ N ≤ clrCosTraj η r θ k₀ (N + m) := by
        intro m
        induction m with
        | zero => simp
        | succ m ih =>
          rw [Nat.add_succ, pow_succ', mul_assoc]
          change g * (g ^ m * clrCosTraj η r θ k₀ N) ≤
            clrCosTraj η r θ k₀ (N + m) + Spine.clr η r⁻¹ (θ (N + m)) (clrCosTraj η r θ k₀ (N + m))
          exact (mul_le_mul_of_nonneg_left ih hg_pos.le).trans
            (hgrow (N + m) (Nat.le_add_right N m) _ (hinv (N + m)).1
              (hnever (N + m) (Nat.le_add_right N m)).le)
      obtain ⟨m, hm⟩ := pow_unbounded_of_one_lt (cosFloor r aLim / clrCosTraj η r θ k₀ N) hg_gt1
      have hbig : cosFloor r aLim < g ^ m * clrCosTraj η r θ k₀ N :=
        (div_lt_iff₀ (hinv N).1).mp hm
      linarith [hgeom m, hnever (N + m) (Nat.le_add_right N m)]
    obtain ⟨M, hMN, hMk⟩ := hhit
    have hstay : ∀ m, cosFloor r aLim ≤ clrCosTraj η r θ k₀ (M + m) := by
      intro m
      induction m with
      | zero => simpa using hMk
      | succ m ih =>
        rw [Nat.add_succ, clrCosTraj]
        exact hkeep (M + m) (by omega) _ ih
    refine ⟨hkStar_pos, eventually_atTop.2 ⟨M, fun n hn => ?_⟩⟩
    obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hn
    exact ⟨hstay m, (hinv (M + m)).2⟩

/-- Joint coupled `(θ, k)` step: `θ` advances by Adler `Spine.canonPhaseFlow` (`A_φ`)
and `k` advances by `Spine.clr` (`A_K`) evaluated at the live angle `θ` (no `arccos`
inside the bond law). -/
def coupledPhaseCLRStep (η r τ Kφ β c v : ℝ) (st : ℝ × ℝ) : ℝ × ℝ :=
  (adlerStep τ Kφ (dynDetune Kφ r β c v) st.1, st.2 + Spine.clr η r⁻¹ st.1 st.2)

/-- Iterated coupled `(θ_n, k_n)` living phase-and-bond trajectory. -/
def coupledPhaseCLRTraj (η r τ Kφ β c : ℝ) (v : ℕ → ℝ) (θ₀ k₀ : ℝ) : ℕ → ℝ × ℝ
  | 0 => (θ₀, k₀)
  | n + 1 => coupledPhaseCLRStep η r τ Kφ β c (v n) (coupledPhaseCLRTraj η r τ Kφ β c v θ₀ k₀ n)

/-- **Rooting the coupled two-layer `(A_φ, A_K)` step on the Spine.** For any nonnegative
coupling `Kφ`, the phase increment equals `τ` times the `Spine.canonPhaseFlow` difference
on `symmPair Kφ`, and the bond increment equals `Spine.clr` at the live phase gap `θ`. -/
theorem coupled_phase_clr_on_spine (η r τ : ℝ) (Kφ : NNReal) (β c v φ₀ φ₁ k : ℝ) :
    let st := coupledPhaseCLRStep η r τ (Kφ : ℝ) β c v (φ₁ - φ₀, k)
    st.1 - (φ₁ - φ₀) = τ * (Spine.canonPhaseFlow (symmPair Kφ) ![0, dynDetune (Kφ : ℝ) r β c v]
        0 (Spine.unitState ![φ₀, φ₁]) 1 -
      Spine.canonPhaseFlow (symmPair Kφ) ![0, dynDetune (Kφ : ℝ) r β c v]
        0 (Spine.unitState ![φ₀, φ₁]) 0) ∧
    st.2 - k = Spine.clr η r⁻¹ (φ₁ - φ₀) k := by
  dsimp only
  unfold coupledPhaseCLRStep adlerStep
  rw [adler_on_spine]
  constructor <;> ring

private lemma coupledPhaseCLRTraj_proj (η r τ Kφ β c : ℝ) (v : ℕ → ℝ) (θ₀ k₀ : ℝ) (n : ℕ) :
    (coupledPhaseCLRTraj η r τ Kφ β c v θ₀ k₀ n).1 =
      adlerTraj τ Kφ (fun m => dynDetune Kφ r β c (v m)) θ₀ n ∧
    (coupledPhaseCLRTraj η r τ Kφ β c v θ₀ k₀ n).2 =
      clrCosTraj η r (adlerTraj τ Kφ (fun m => dynDetune Kφ r β c (v m)) θ₀) k₀ n := by
  induction n with
  | zero => exact ⟨rfl, rfl⟩
  | succ n ih =>
    unfold coupledPhaseCLRTraj coupledPhaseCLRStep
    rw [ih.1, ih.2]
    exact ⟨rfl, rfl⟩

/-- **Autonomous coupled `(A_φ, A_K)` gate bifurcation and tail recovery without reset.**
Starting from ANY phase gap `θ₀ ∈ [0, arccos(2/r)]` (including misaligned `θ₀ = arccos(2/r)`
below the CLR threshold) and ANY positive seed `k₀ > 0`, if the surplus tail `v (cut + n) → V`:
1. The phase remains in `[0, arccos(2/r)]`, locks to `arccos(dynAlign r β c V)`, and `k_n ∈ (0, max k₀ (r/2)]`.
2. Supercritical (`c < V`): the bond ignites in finite time above `cosFloor r (dynAlign r β c V) > 0`
   and persists forever.
3. Subcritical (`V < c`): the bond dissolves geometrically to `0`. -/
theorem coupled_phase_clr_gate {η r τ Kφ β c k₀ θ₀ V : ℝ}
    (hη : 0 < η) (hr4 : 4 < r) (hcfl : 2 * η < r) (hK : 0 < Kφ) (hτ : 0 < τ)
    (hstep : 2 * Kφ * τ ≤ 1) (hβ : 0 < β) (hk₀ : 0 < k₀)
    (hθ₀0 : 0 ≤ θ₀) (hθ₀1 : θ₀ ≤ Real.arccos (2 / r))
    (v : ℕ → ℝ) (cut : ℕ) (htail : Tendsto (fun n => v (cut + n)) atTop (𝓝 V)) :
    let tr := coupledPhaseCLRTraj η r τ Kφ β c v θ₀ k₀
    (∀ n, 0 ≤ (tr n).1 ∧ (tr n).1 ≤ Real.arccos (2 / r) ∧
      0 < (tr n).2 ∧ (tr n).2 ≤ max k₀ (r / 2)) ∧
    Tendsto (fun n => (tr n).1) atTop (𝓝 (Real.arccos (dynAlign r β c V))) ∧
    Tendsto (fun n => Real.cos (tr n).1) atTop (𝓝 (dynAlign r β c V)) ∧
    (c < V → 0 < cosFloor r (dynAlign r β c V) ∧ ∀ᶠ n in atTop,
      cosFloor r (dynAlign r β c V) ≤ (tr n).2 ∧ (tr n).2 ≤ max k₀ (r / 2)) ∧
    (V < c → Tendsto (fun n => (tr n).2) atTop (𝓝 0)) := by
  dsimp only
  have hr : 0 < r := by linarith
  have hv : Tendsto v atTop (𝓝 V) :=
    (tendsto_add_atTop_iff_nat cut).mp (by simpa only [Nat.add_comm cut] using htail)
  obtain ⟨hθ_inv, hθ_lim, hcos_lim⟩ := adler_locks hr4 hK hτ hstep hθ₀0 hθ₀1 hv
  have hcos_nn : ∀ n, 0 ≤ Real.cos (adlerTraj τ Kφ (fun m => dynDetune Kφ r β c (v m)) θ₀ n) :=
    fun n => le_trans (by positivity) (hθ_inv n).2.2
  obtain ⟨hk_inv, hk_sub, hk_sup⟩ := clr_cos_dynamics hη hcfl hk₀ hcos_nn hcos_lim
  simp only [coupledPhaseCLRTraj_proj]
  refine ⟨fun n => ⟨(hθ_inv n).1, (hθ_inv n).2.1, (hk_inv n).1, (hk_inv n).2⟩,
    hθ_lim, hcos_lim, fun hgt => ?_, fun hlt => ?_⟩
  · have ha_gt : 4 / r < dynAlign r β c V := by
      unfold dynAlign
      refine lt_min ((div_lt_one hr).mpr hr4) (lt_max_of_lt_right ?_)
      nlinarith
    exact hk_sup hr4 ha_gt
  · have ha_lt : dynAlign r β c V < 4 / r := by
      unfold dynAlign
      refine lt_of_le_of_lt (min_le_right _ _) (max_lt ?_ ?_)
      · exact div_lt_div_of_pos_right (by norm_num) hr
      · nlinarith
    exact hk_sub ha_lt

/-! ## Part 3: Physical multi-gate competitive budget mediation via shared-cost `Spine.clr`

A finite family `E` of living candidate memory gates competes for scarce maintenance
capacity solely through one shared `Spine.clr` maintenance rate
`λ_shared(k) = lam₀ + μ ∑_e k_e`. At `μ = 0` (abundant budget, `0 < η`, `0 < lam₀ < 1/4`,
`2 η lam₀ < 1`, nonnegative convergent cosines, positive seeds), every individually
profitable gate (`4 lam₀ < c e`) ignites and coexists. At `μ > 0` (`0 < η ≤ 1`,
`0 < lam₀ < 1/4`), positive seeds with `∑ k₀ ≤ compCap = (1/2 - 2 lam₀)/(2μ)` stay
strictly positive inside `compCap`, and whenever convergent nonnegative cosines satisfy
`4 lam₀ < c eStar` AND the strict Bessel curvature margin
`∀ e ≠ eStar, c e < c eStar * (1 - compCap^2 / 4)`, every weaker rival (even if
individually profitable) converges to `0` while `eStar` persists inside
`[compWinFloor, compCap]` and reverses dominance without reset. Inside the excluded
curvature band, strict-ranking coexistence can occur (`comp_near_tie_coexistence`). -/

/-- Shared maintenance rate `lam₀ + μ ∑_e k_e` mediating physical competition across `E`. -/
def sharedLambda {E : Type} [Fintype E] (lam₀ μ : ℝ) (k : E → ℝ) : ℝ :=
  lam₀ + μ * ∑ e : E, k e

/-- Exact invariant total-bond ceiling `(1/2 - 2lam₀) / (2μ)` under shared-cost `Spine.clr`. -/
def compCap (lam₀ μ : ℝ) : ℝ := (1 / 2 - 2 * lam₀) / (2 * μ)

/-- Explicit positive persistence floor for the winning bond under shared-cost `Spine.clr`. -/
def compWinFloor (lam₀ μ cStar : ℝ) : ℝ := min 1 ((cStar - 4 * lam₀) / (1 + 16 * μ))

/-- Single explicit Euler step of the shared-cost competitive `Spine.clr` family. -/
def compStep {E : Type} [Fintype E] (η lam₀ μ : ℝ) (θ k : E → ℝ) (e : E) : ℝ :=
  k e + Spine.clr η (sharedLambda lam₀ μ k) (θ e) (k e)

/-- Iterated shared-cost competitive `Spine.clr` trajectory across `E`. -/
def compTraj {E : Type} [Fintype E] (η lam₀ μ : ℝ) (θ : ℕ → E → ℝ) (k₀ : E → ℝ) : ℕ → E → ℝ
  | 0 => k₀
  | n + 1 => compStep η lam₀ μ (θ n) (compTraj η lam₀ μ θ k₀ n)

/-- **Rooting multi-gate competition on the Spine (`A_K`).** Every candidate bond
increment in `compStep` IS `Spine.clr` (`clrDrift`) at the shared maintenance cost
`sharedLambda lam₀ μ k` and live angle `θ e`. -/
theorem comp_is_spine_clr {E : Type} [Fintype E] (η lam₀ μ : ℝ) (θ k : E → ℝ) (e : E) :
    compStep η lam₀ μ θ k e - k e = Spine.clr η (sharedLambda lam₀ μ k) (θ e) (k e) ∧
    compStep η lam₀ μ θ k e - k e =
      clrDrift η (1 / sharedLambda lam₀ μ k) (Real.cos (θ e)) (k e) := by
  have h1 : compStep η lam₀ μ θ k e - k e = Spine.clr η (sharedLambda lam₀ μ k) (θ e) (k e) := by
    unfold compStep; ring
  exact ⟨h1, h1.trans (Spine.clr_eq_clrDrift _ _ _ _)⟩

/-- **Global positive simplex invariance of shared-cost `Spine.clr`.** For ANY finite
candidate family `E`, `0 < η < 2`, `0 < lam₀ < 1/4`, `0 < μ`, nonnegative cosines
`0 ≤ cos(θ n e)`, and positive seeds summing to at most `compCap lam₀ μ`, every bond
remains strictly positive and total bond mass remains bounded by `compCap lam₀ μ` forever. -/
theorem comp_invariant {E : Type} [Fintype E] {η lam₀ μ : ℝ}
    (hη0 : 0 < η) (hη2 : η < 2) (hlam0 : 0 < lam₀) (hlam4 : lam₀ < 1 / 4) (hμ : 0 < μ)
    {θ : ℕ → E → ℝ} (hcos : ∀ n e, 0 ≤ Real.cos (θ n e))
    {k₀ : E → ℝ} (hk₀ : ∀ e, 0 < k₀ e) (hsum₀ : ∑ e, k₀ e ≤ compCap lam₀ μ) (n : ℕ) :
    (∀ e, 0 < compTraj η lam₀ μ θ k₀ n e) ∧ (∑ e, compTraj η lam₀ μ θ k₀ n e) ≤ compCap lam₀ μ := by
  have hcap_pos : 0 < compCap lam₀ μ := by unfold compCap; exact div_pos (by linarith) (by positivity)
  have hcap_eq : 2 * μ * compCap lam₀ μ = 1 / 2 - 2 * lam₀ := by
    unfold compCap; field_simp [hμ.ne']
  induction n with
  | zero => exact ⟨hk₀, hsum₀⟩
  | succ n ih =>
    obtain ⟨hpos, hsum⟩ := ih
    let k := compTraj η lam₀ μ θ k₀ n
    let S := ∑ e : E, k e
    have hS_nn : 0 ≤ S := Finset.sum_nonneg fun e _ => (hpos e).le
    have hlam_le : sharedLambda lam₀ μ k ≤ 1 / 4 := by
      unfold sharedLambda
      change lam₀ + μ * S ≤ 1 / 4
      nlinarith [hcap_eq]
    have h1m_pos : 0 < 1 - 2 * η * sharedLambda lam₀ μ k := by nlinarith
    have hstep_pos : ∀ e, 0 < compStep η lam₀ μ (θ n) k e := by
      intro e
      unfold compStep Spine.clr
      have hRpos : 0 < Bessel.R0 (k e) := div_pos (Bessel.I1_pos _ (hpos e)) (Bessel.I0_pos _)
      have hnonneg : 0 ≤ η * Real.cos (θ n e) * Bessel.R0 (k e) :=
        mul_nonneg (mul_nonneg hη0.le (hcos n e)) hRpos.le
      have hrew : k e + η * (Bessel.R0 (k e) * Real.cos (θ n e) -
          2 * sharedLambda lam₀ μ k * k e) =
          (1 - 2 * η * sharedLambda lam₀ μ k) * k e + η * Real.cos (θ n e) * Bessel.R0 (k e) := by
        ring
      rw [hrew]
      nlinarith [hpos e]
    have hstep_le : ∀ e, compStep η lam₀ μ (θ n) k e ≤
        (1 + η * (1 / 2 - 2 * sharedLambda lam₀ μ k)) * k e := by
      intro e
      unfold compStep Spine.clr
      have hRhalf : Bessel.R0 (k e) ≤ k e / 2 := (SettledLattice.R0_lt_half (hpos e)).le
      have hRpos : 0 < Bessel.R0 (k e) := div_pos (Bessel.I1_pos _ (hpos e)) (Bessel.I0_pos _)
      have hcos1 : Real.cos (θ n e) ≤ 1 := Real.cos_le_one _
      have hprod : Bessel.R0 (k e) * Real.cos (θ n e) ≤ k e / 2 := by nlinarith
      nlinarith [mul_le_mul_of_nonneg_left hprod hη0.le]
    have hsum_le : ∑ e : E, compStep η lam₀ μ (θ n) k e ≤ compCap lam₀ μ := by
      have h1 : ∑ e : E, compStep η lam₀ μ (θ n) k e ≤
          (1 + η * (1 / 2 - 2 * sharedLambda lam₀ μ k)) * S := by
        calc ∑ e : E, compStep η lam₀ μ (θ n) k e
            ≤ ∑ e : E, (1 + η * (1 / 2 - 2 * sharedLambda lam₀ μ k)) * k e :=
              Finset.sum_le_sum fun e _ => hstep_le e
          _ = (1 + η * (1 / 2 - 2 * sharedLambda lam₀ μ k)) * S := by rw [← Finset.mul_sum]
      have h2 : (1 + η * (1 / 2 - 2 * sharedLambda lam₀ μ k)) * S =
          compCap lam₀ μ - (compCap lam₀ μ - S) * (1 - 2 * η * μ * S) := by
        unfold sharedLambda
        change (1 + η * (1 / 2 - 2 * (lam₀ + μ * S))) * S = _
        rw [show 1 / 2 - 2 * (lam₀ + μ * S) = (1 / 2 - 2 * lam₀) - 2 * μ * S by ring, ← hcap_eq]
        ring
      have hfac : 0 ≤ 1 - 2 * η * μ * S := by
        have : 2 * μ * S ≤ 1 / 2 - 2 * lam₀ := by nlinarith [hcap_eq]
        nlinarith
      have hprod_nn : 0 ≤ (compCap lam₀ μ - S) * (1 - 2 * η * μ * S) :=
        mul_nonneg (sub_nonneg.mpr hsum) hfac
      linarith
    exact ⟨hstep_pos, hsum_le⟩

/-- **Frozen-bond and zero-seed controls for shared-cost competition.** At `η = 0` every
bond stays permanently frozen; any candidate seeded at `0` remains identically `0`. -/
theorem comp_frozen_and_zero_control {E : Type} [Fintype E] (η lam₀ μ : ℝ)
    (θ : ℕ → E → ℝ) (k₀ : E → ℝ) :
    (∀ n, compTraj 0 lam₀ μ θ k₀ n = k₀) ∧
    (∀ e, k₀ e = 0 → ∀ n, compTraj η lam₀ μ θ k₀ n e = 0) := by
  constructor
  · intro n
    induction n with
    | zero => rfl
    | succ n ih =>
      funext e; rw [compTraj, ih]; unfold compStep Spine.clr; ring
  · intro e he n
    induction n with
    | zero => exact he
    | succ n ih =>
      rw [compTraj]; unfold compStep Spine.clr; rw [ih, R0_zero]; ring

private lemma comp_rival_tendsto_zero {E : Type} [Fintype E] {η lam₀ μ : ℝ}
    (hη0 : 0 < η) (hη1 : η ≤ 1) (hlam0 : 0 < lam₀) (hlam4 : lam₀ < 1 / 4) (hμ : 0 < μ)
    {θ : ℕ → E → ℝ} (hcos : ∀ n e, 0 ≤ Real.cos (θ n e))
    {c : E → ℝ} (hlim : ∀ e, Tendsto (fun n => Real.cos (θ n e)) atTop (𝓝 (c e)))
    {k₀ : E → ℝ} (hk₀ : ∀ e, 0 < k₀ e) (hsum₀ : ∑ e, k₀ e ≤ compCap lam₀ μ)
    (eStar : E) (hprof : 4 * lam₀ < c eStar)
    {e : E} (hbe : c e < c eStar * (1 - compCap lam₀ μ ^ 2 / 4)) :
    Tendsto (fun n => compTraj η lam₀ μ θ k₀ n e) atTop (𝓝 0) := by
  let k := compTraj η lam₀ μ θ k₀
  let S_cap := compCap lam₀ μ
  have hη2 : η < 2 := by linarith
  have hcap_eq : 2 * μ * S_cap = 1 / 2 - 2 * lam₀ := by
    unfold S_cap compCap; field_simp [hμ.ne']
  have hinv := fun n => comp_invariant hη0 hη2 hlam0 hlam4 hμ hcos hk₀ hsum₀ n
  have hle_cap : ∀ n j, k n j ≤ S_cap := fun n j =>
    (Finset.single_le_sum (fun i _ => (hinv n).1 i |>.le) (Finset.mem_univ j)).trans (hinv n).2
  have hc_le1 : c eStar ≤ 1 := le_of_tendsto' (hlim eStar) fun n => Real.cos_le_one _
  have hc_nn : 0 ≤ c e := ge_of_tendsto' (hlim e) fun n => hcos n e
  have hcStar_pos : 0 < c eStar := by linarith
  have hcurv_pos : 0 < 1 - S_cap ^ 2 / 4 := by
    have : 0 < c eStar * (1 - S_cap ^ 2 / 4) := lt_of_le_of_lt hc_nn hbe
    exact (mul_pos_iff_of_pos_left hcStar_pos).mp this
  let Δ := c eStar * (1 - S_cap ^ 2 / 4) - c e
  have hΔ_pos : 0 < Δ := by unfold Δ; linarith
  have hΔ_le1 : Δ ≤ 1 := by
    have : c eStar * (1 - S_cap ^ 2 / 4) ≤ 1 := by nlinarith only [hc_le1, hcStar_pos, sq_nonneg S_cap]
    unfold Δ; linarith only [this, hc_nn]
  have hdiff_lim : Tendsto (fun n => Real.cos (θ n eStar) * (1 - S_cap ^ 2 / 4) - Real.cos (θ n e))
      atTop (𝓝 Δ) := ((hlim eStar).mul_const (1 - S_cap ^ 2 / 4)).sub (hlim e)
  obtain ⟨N, hN⟩ := eventually_atTop.1 (hdiff_lim.eventually (lt_mem_nhds (half_lt_self hΔ_pos)))
  let q := 1 - η * Δ / 6
  have hq_lt1 : q < 1 := by unfold q; linarith [show 0 < η * Δ / 6 by positivity]
  have hq_nn : 0 ≤ q := by unfold q; nlinarith only [hη0, hη1, hΔ_pos, hΔ_le1]
  have hratio_step : ∀ n ≥ N, k (n + 1) e / k (n + 1) eStar ≤ q * (k n e / k n eStar) := by
    intro n hn
    have hke := (hinv n).1 e
    have hks := (hinv n).1 eStar
    have hks_le : k n eStar ≤ S_cap := hle_cap n eStar
    have hlam_nn : 0 < sharedLambda lam₀ μ (k n) := by
      unfold sharedLambda
      have : 0 ≤ ∑ j : E, k n j := Finset.sum_nonneg fun j _ => (hinv n).1 j |>.le
      nlinarith only [hlam0, hμ, this]
    have hlam_le : sharedLambda lam₀ μ (k n) ≤ 1 / 4 := by
      unfold sharedLambda
      have hsum_le := (hinv n).2
      nlinarith only [hcap_eq, hμ, hsum_le]
    let Me := 1 - 2 * η * sharedLambda lam₀ μ (k n) + η * Real.cos (θ n e) / 2
    let Ms := 1 - 2 * η * sharedLambda lam₀ μ (k n) +
        η * Real.cos (θ n eStar) * (1 - S_cap ^ 2 / 4) / 2
    have hke_up : k (n + 1) e ≤ Me * k n e := by
      change compStep η lam₀ μ (θ n) (k n) e ≤ Me * k n e
      unfold compStep Spine.clr Me
      have hR := (SettledLattice.R0_lt_half hke).le
      have h1 : Bessel.R0 (k n e) * Real.cos (θ n e) ≤ k n e / 2 * Real.cos (θ n e) :=
        mul_le_mul_of_nonneg_right hR (hcos n e)
      have h2 := mul_le_mul_of_nonneg_left h1 hη0.le
      linarith only [h2]
    have hks_lo : Ms * k n eStar ≤ k (n + 1) eStar := by
      change Ms * k n eStar ≤ compStep η lam₀ μ (θ n) (k n) eStar
      unfold compStep Spine.clr Ms
      have hscha := Bessel.scha_sharp (k n eStar) hks
      have hRhalf := SettledLattice.R0_lt_half hks
      have hRpos : 0 < Bessel.R0 (k n eStar) := div_pos (Bessel.I1_pos _ hks) (Bessel.I0_pos _)
      have hRsq : Bessel.R0 (k n eStar) ^ 2 ≤ S_cap ^ 2 / 4 := by
        have h1 : Bessel.R0 (k n eStar) ^ 2 ≤ (k n eStar / 2) ^ 2 := by nlinarith only [hRpos, hRhalf]
        have h2 : (k n eStar / 2) ^ 2 ≤ (S_cap / 2) ^ 2 := by nlinarith only [hks, hks_le]
        linarith only [h1, h2]
      have hRlb : k n eStar / 2 * (1 - S_cap ^ 2 / 4) ≤ Bessel.R0 (k n eStar) := by
        nlinarith only [hks, hscha, hRsq]
      have h1 : k n eStar / 2 * (1 - S_cap ^ 2 / 4) * Real.cos (θ n eStar) ≤
          Bessel.R0 (k n eStar) * Real.cos (θ n eStar) :=
        mul_le_mul_of_nonneg_right hRlb (hcos n eStar)
      have h2 := mul_le_mul_of_nonneg_left h1 hη0.le
      linarith only [h2]
    have hMs_le : Ms ≤ 3 / 2 := by
      unfold Ms
      have h1 : Real.cos (θ n eStar) * (1 - S_cap ^ 2 / 4) ≤ 1 := by
        have hc1 := Real.cos_le_one (θ n eStar)
        have hc0 := hcos n eStar
        nlinarith only [hc1, hc0, sq_nonneg S_cap]
      have h2 : η * (Real.cos (θ n eStar) * (1 - S_cap ^ 2 / 4)) ≤ 1 := by
        nlinarith only [hη0, hη1, h1]
      have h3 : 0 ≤ 2 * η * sharedLambda lam₀ μ (k n) := mul_nonneg (by linarith only [hη0]) hlam_nn.le
      linarith only [h2, h3]
    have hgap : η * Δ / 4 ≤ Ms - Me := by
      have hN' := (hN n hn).le
      have hdiff_eq : Ms - Me = (η / 2) * (Real.cos (θ n eStar) * (1 - S_cap ^ 2 / 4) - Real.cos (θ n e)) := by
        unfold Ms Me; ring
      rw [hdiff_eq]
      nlinarith only [hη0, hN']
    have hMe_le : Me ≤ q * Ms := by
      unfold q
      have hηΔ : 0 < η * Δ := mul_pos hη0 hΔ_pos
      have hmul : (η * Δ / 6) * Ms ≤ η * Δ / 4 := by nlinarith only [hηΔ, hMs_le]
      linarith only [hgap, hmul]
    have hks1_pos : 0 < k (n + 1) eStar := (hinv (n + 1)).1 eStar
    have hks_ne : k n eStar ≠ 0 := hks.ne'
    rw [div_le_iff₀ hks1_pos]
    calc k (n + 1) e ≤ Me * k n e := hke_up
      _ ≤ (q * Ms) * k n e := mul_le_mul_of_nonneg_right hMe_le hke.le
      _ = q * (k n e / k n eStar) * (Ms * k n eStar) := by field_simp [hks_ne]
      _ ≤ q * (k n e / k n eStar) * k (n + 1) eStar :=
          mul_le_mul_of_nonneg_left hks_lo (mul_nonneg hq_nn (div_nonneg hke.le hks.le))
  have hratio_dec : ∀ m, k (N + m) e / k (N + m) eStar ≤ q ^ m * (k N e / k N eStar) := by
    intro m
    induction m with
    | zero => simp
    | succ m ih =>
      rw [Nat.add_succ, pow_succ', mul_assoc]
      exact (hratio_step (N + m) (Nat.le_add_right N m)).trans
        (mul_le_mul_of_nonneg_left ih hq_nn)
  have hzero : Tendsto (fun m => q ^ m * (k N e / k N eStar) * S_cap) atTop (𝓝 0) := by
    simpa only [zero_mul] using
      ((tendsto_pow_atTop_nhds_zero_of_lt_one hq_nn hq_lt1).mul_const (k N e / k N eStar)).mul_const S_cap
  rw [← tendsto_add_atTop_iff_nat N]
  refine squeeze_zero (fun m => (hinv (m + N)).1 e |>.le) (fun m => ?_) hzero
  have h1 : k (m + N) e = (k (m + N) e / k (m + N) eStar) * k (m + N) eStar :=
    (div_mul_cancel₀ (k (m + N) e) ((hinv (m + N)).1 eStar).ne').symm
  change k (m + N) e ≤ _
  rw [h1, Nat.add_comm m N]
  exact mul_le_mul (hratio_dec m) (hle_cap (N + m) eStar)
    ((hinv (N + m)).1 eStar).le
    (mul_nonneg (pow_nonneg hq_nn m) (div_nonneg ((hinv N).1 e).le ((hinv N).1 eStar).le))

private lemma comp_winner_ignites {E : Type} [Fintype E] [DecidableEq E] {η lam₀ μ : ℝ}
    (hη0 : 0 < η) (hη1 : η ≤ 1) (hlam0 : 0 < lam₀) (hlam4 : lam₀ < 1 / 4) (hμ : 0 < μ)
    {θ : ℕ → E → ℝ} (hcos : ∀ n e, 0 ≤ Real.cos (θ n e))
    (eStar : E) {cStar : ℝ} (hlimStar : Tendsto (fun n => Real.cos (θ n eStar)) atTop (𝓝 cStar))
    {k₀ : E → ℝ} (hk₀ : ∀ e, 0 < k₀ e) (hsum₀ : ∑ e, k₀ e ≤ compCap lam₀ μ)
    (hprof : 4 * lam₀ < cStar)
    (hrival_zero : ∀ e, e ≠ eStar → Tendsto (fun n => compTraj η lam₀ μ θ k₀ n e) atTop (𝓝 0)) :
    0 < compWinFloor lam₀ μ cStar ∧
    ∀ᶠ n in atTop,
      compWinFloor lam₀ μ cStar ≤ compTraj η lam₀ μ θ k₀ n eStar ∧
      compTraj η lam₀ μ θ k₀ n eStar ≤ compCap lam₀ μ := by
  let k := compTraj η lam₀ μ θ k₀
  let S_cap := compCap lam₀ μ
  have hη2 : η < 2 := by linarith only [hη1]
  have hcap_eq : 2 * μ * S_cap = 1 / 2 - 2 * lam₀ := by
    unfold S_cap compCap; field_simp [hμ.ne']
  have hinv := fun n => comp_invariant hη0 hη2 hlam0 hlam4 hμ hcos hk₀ hsum₀ n
  have hle_cap : ∀ n, k n eStar ≤ S_cap := fun n =>
    (Finset.single_le_sum (fun j _ => (hinv n).1 j |>.le) (Finset.mem_univ eStar)).trans (hinv n).2
  have hc_le1 : cStar ≤ 1 := le_of_tendsto' hlimStar fun n => Real.cos_le_one _
  let kWin := compWinFloor lam₀ μ cStar
  have hkWin_pos : 0 < kWin := by
    unfold kWin compWinFloor
    exact lt_min zero_lt_one (div_pos (by linarith only [hprof]) (by linarith only [hμ]))
  have hkWin_le1 : kWin ≤ 1 := min_le_left _ _
  have hkWin_le_frac : kWin ≤ (cStar - 4 * lam₀) / (1 + 16 * μ) := min_le_right _ _
  let gap := (cStar - 4 * lam₀) / 4
  have hgap_pos : 0 < gap := by unfold gap; linarith only [hprof]
  let cLo := (cStar + 4 * lam₀) / 2
  have hcLo_lt : cLo < cStar := by unfold cLo; linarith only [hprof]
  have hcLo_le1 : cLo ≤ 1 := by unfold cLo; linarith only [hc_le1, hprof]
  have hcLo_pos : 0 < cLo := by unfold cLo; linarith only [hlam0, hprof]
  let rTol := gap / (8 * μ)
  have hrTol_pos : 0 < rTol := div_pos hgap_pos (by linarith only [hμ])
  have hrival_sum_lim : Tendsto (fun n => ∑ e ∈ Finset.univ.erase eStar, k n e) atTop (𝓝 0) := by
    have hsum := tendsto_finsetSum (Finset.univ.erase eStar) fun e he =>
      hrival_zero e (Finset.mem_erase.mp he).1
    simpa only [Finset.sum_const_zero] using hsum
  obtain ⟨N, hN⟩ := eventually_atTop.1 (eventually_and.mpr
    ⟨hlimStar.eventually (lt_mem_nhds hcLo_lt),
     hrival_sum_lim.eventually (gt_mem_nhds hrTol_pos)⟩)
  let g := 1 + η * gap / 4
  have hg_gt1 : 1 < g := by unfold g; linarith only [mul_pos hη0 hgap_pos]
  have hg_pos : 0 < g := by linarith only [hg_gt1]
  have hsum_split : ∀ n, ∑ e : E, k n e = k n eStar + ∑ e ∈ Finset.univ.erase eStar, k n e := fun n =>
    (Finset.add_sum_erase Finset.univ (k n) (Finset.mem_univ eStar)).symm
  have hgrow : ∀ n ≥ N, ∀ x, 0 < x → x ≤ kWin →
      g * x ≤ (1 - 2 * η * (lam₀ + μ * (x + ∑ e ∈ Finset.univ.erase eStar, k n e))) * x +
        η * Real.cos (θ n eStar) * Bessel.R0 x := by
    intro n hn x hx hxle
    have hcos_ge : cLo ≤ Real.cos (θ n eStar) := (hN n hn).1.le
    have hR_le : ∑ e ∈ Finset.univ.erase eStar, k n e ≤ rTol := (hN n hn).2.le
    have hscha := Bessel.scha_sharp x hx
    have hRhalf := SettledLattice.R0_lt_half hx
    have hRpos : 0 < Bessel.R0 x := div_pos (Bessel.I1_pos x hx) (Bessel.I0_pos x)
    have hRsq : Bessel.R0 x ^ 2 ≤ kWin ^ 2 / 4 := by
      have h1 : Bessel.R0 x ^ 2 ≤ (x / 2) ^ 2 := by nlinarith only [hRpos, hRhalf]
      have h2 : (x / 2) ^ 2 ≤ (kWin / 2) ^ 2 := by nlinarith only [hx, hxle]
      linarith only [h1, h2]
    have hRlb : x / 2 * (1 - kWin ^ 2 / 4) ≤ Bessel.R0 x := by nlinarith only [hx, hscha, hRsq]
    have h1 : η * cLo * (x / 2 * (1 - kWin ^ 2 / 4)) ≤ η * Real.cos (θ n eStar) * Bessel.R0 x := by
      calc η * cLo * (x / 2 * (1 - kWin ^ 2 / 4))
          ≤ η * cLo * Bessel.R0 x := mul_le_mul_of_nonneg_left hRlb (mul_nonneg hη0.le hcLo_pos.le)
        _ ≤ η * Real.cos (θ n eStar) * Bessel.R0 x :=
            mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hcos_ge hη0.le) hRpos.le
    have hkWin_sq_le : kWin ^ 2 ≤ kWin := by nlinarith only [hkWin_pos, hkWin_le1]
    have hterm_kWin : (cLo / 8) * kWin ^ 2 + 2 * μ * kWin ≤ gap / 2 := by
      have hlin1 : (cLo / 8) * kWin ^ 2 + 2 * μ * kWin ≤ (1 / 8 + 2 * μ) * kWin := by
        nlinarith only [hcLo_pos, hcLo_le1, hkWin_pos, hkWin_sq_le]
      have hpos_d : (0 : ℝ) < 1 + 16 * μ := by linarith only [hμ]
      have hmul := mul_le_mul_of_nonneg_left hkWin_le_frac (by linarith only [hμ] : 0 ≤ 1 / 8 + 2 * μ)
      have heq : (1 / 8 + 2 * μ) * ((cStar - 4 * lam₀) / (1 + 16 * μ)) = gap / 2 := by
        unfold gap
        have h1 : (1 / 8 + 2 * μ) = (1 + 16 * μ) / 8 := by ring
        rw [h1, div_mul_div_comm, mul_comm (1 + 16 * μ), mul_div_mul_right _ _ hpos_d.ne']
        ring
      linarith only [hlin1, hmul, heq]
    have hterm_R : 2 * μ * (∑ e ∈ Finset.univ.erase eStar, k n e) ≤ gap / 4 := by
      have hmul := mul_le_mul_of_nonneg_left hR_le (by linarith only [hμ] : 0 ≤ 2 * μ)
      have heq : 2 * μ * rTol = gap / 4 := by
        unfold rTol
        have h1 : 8 * μ = 4 * (2 * μ) := by ring
        rw [h1, ← div_div, mul_div_cancel₀ _ (by linarith only [hμ] : (2 * μ : ℝ) ≠ 0)]
      linarith only [hmul, heq]
    have hdrift : gap / 4 ≤ cLo / 2 * (1 - kWin ^ 2 / 4) - 2 * lam₀ - 2 * μ * x -
        2 * μ * (∑ e ∈ Finset.univ.erase eStar, k n e) := by
      have hbase : cLo / 2 - 2 * lam₀ = gap := by unfold cLo gap; ring
      have hx_le' : 2 * μ * x ≤ 2 * μ * kWin := by nlinarith only [hμ, hxle]
      linarith only [hbase, hterm_kWin, hterm_R, hx_le']
    have hstep_lb : g * x ≤ (1 - 2 * η * (lam₀ + μ * (x + ∑ e ∈ Finset.univ.erase eStar, k n e))) * x +
        η * cLo * (x / 2 * (1 - kWin ^ 2 / 4)) := by
      have hdiff : ((1 - 2 * η * (lam₀ + μ * (x + ∑ e ∈ Finset.univ.erase eStar, k n e))) * x +
          η * cLo * (x / 2 * (1 - kWin ^ 2 / 4))) - g * x =
          η * x * (cLo / 2 * (1 - kWin ^ 2 / 4) - 2 * lam₀ - 2 * μ * x -
            2 * μ * (∑ e ∈ Finset.univ.erase eStar, k n e) - gap / 4) := by
        unfold g; ring
      have hnn : 0 ≤ η * x * (cLo / 2 * (1 - kWin ^ 2 / 4) - 2 * lam₀ - 2 * μ * x -
          2 * μ * (∑ e ∈ Finset.univ.erase eStar, k n e) - gap / 4) :=
        mul_nonneg (mul_nonneg hη0.le hx.le) (sub_nonneg.mpr hdrift)
      linarith only [hdiff, hnn]
    linarith only [hstep_lb, h1]
  have hnext_eq : ∀ n, k (n + 1) eStar =
      (1 - 2 * η * (lam₀ + μ * (k n eStar + ∑ e ∈ Finset.univ.erase eStar, k n e))) * k n eStar +
        η * Real.cos (θ n eStar) * Bessel.R0 (k n eStar) := by
    intro n
    change compStep η lam₀ μ (θ n) (k n) eStar = _
    unfold compStep Spine.clr sharedLambda
    rw [hsum_split n]; ring
  have hkeep : ∀ n ≥ N, kWin ≤ k n eStar → kWin ≤ k (n + 1) eStar := by
    intro n hn hge
    let R := ∑ e ∈ Finset.univ.erase eStar, k n e
    have hR_nn : 0 ≤ R := Finset.sum_nonneg fun e _ => (hinv n).1 e |>.le
    have hS_le : k n eStar + R ≤ S_cap := by rw [← hsum_split n]; exact (hinv n).2
    have hmono_fac : 0 < 1 - 2 * η * lam₀ - 2 * η * μ * R - 2 * η * μ * (k n eStar + kWin) := by
      have h1 : lam₀ + μ * R + μ * (k n eStar + kWin) ≤ lam₀ + 2 * μ * S_cap := by
        nlinarith only [hμ, hR_nn, hS_le, hge]
      have h2 : lam₀ + 2 * μ * S_cap = 1 / 2 - lam₀ := by linarith only [hcap_eq]
      nlinarith only [hη0, hη1, hlam0, h1, h2]
    have hRmono : Bessel.R0 kWin ≤ Bessel.R0 (k n eStar) :=
      Bessel.R0_strictMonoOn.monotoneOn (Set.mem_Ici.mpr hkWin_pos.le)
        (Set.mem_Ici.mpr (hkWin_pos.le.trans hge)) hge
    have hdiff_F : ((1 - 2 * η * (lam₀ + μ * (k n eStar + R))) * k n eStar +
        η * Real.cos (θ n eStar) * Bessel.R0 (k n eStar)) -
        ((1 - 2 * η * (lam₀ + μ * (kWin + R))) * kWin +
        η * Real.cos (θ n eStar) * Bessel.R0 kWin) =
        (k n eStar - kWin) * (1 - 2 * η * lam₀ - 2 * η * μ * R - 2 * η * μ * (k n eStar + kWin)) +
        η * Real.cos (θ n eStar) * (Bessel.R0 (k n eStar) - Bessel.R0 kWin) := by
      ring
    have hF_mono : (1 - 2 * η * (lam₀ + μ * (kWin + R))) * kWin +
        η * Real.cos (θ n eStar) * Bessel.R0 kWin ≤ k (n + 1) eStar := by
      rw [hnext_eq n]
      have h1 : 0 ≤ (k n eStar - kWin) * (1 - 2 * η * lam₀ - 2 * η * μ * R - 2 * η * μ * (k n eStar + kWin)) :=
        mul_nonneg (sub_nonneg.mpr hge) hmono_fac.le
      have h2 : 0 ≤ η * Real.cos (θ n eStar) * (Bessel.R0 (k n eStar) - Bessel.R0 kWin) :=
        mul_nonneg (mul_nonneg hη0.le (hcos n eStar)) (sub_nonneg.mpr hRmono)
      linarith only [hdiff_F, h1, h2]
    have hup := hgrow n hn kWin hkWin_pos le_rfl
    have hgk : kWin ≤ g * kWin := by nlinarith only [hg_gt1, hkWin_pos]
    linarith only [hF_mono, hup, hgk]
  have hhit : ∃ M ≥ N, kWin ≤ k M eStar := by
    by_contra! hnever
    have hgeom : ∀ m, g ^ m * k N eStar ≤ k (N + m) eStar := by
      intro m
      induction m with
      | zero => simp
      | succ m ih =>
        rw [show N + (m + 1) = (N + m) + 1 by omega, pow_succ', mul_assoc, hnext_eq (N + m)]
        exact (mul_le_mul_of_nonneg_left ih hg_pos.le).trans
          (hgrow (N + m) (Nat.le_add_right N m) (k (N + m) eStar)
            ((hinv (N + m)).1 eStar) (hnever (N + m) (Nat.le_add_right N m)).le)
    obtain ⟨m, hm⟩ := pow_unbounded_of_one_lt (kWin / k N eStar) hg_gt1
    have hbig : kWin < g ^ m * k N eStar := (div_lt_iff₀ ((hinv N).1 eStar)).mp hm
    linarith only [hgeom m, hbig, hnever (N + m) (Nat.le_add_right N m)]
  obtain ⟨M, hMN, hMk⟩ := hhit
  have hstay : ∀ m, kWin ≤ k (M + m) eStar := by
    intro m
    induction m with
    | zero => simpa using hMk
    | succ m ih =>
      rw [show M + (m + 1) = (M + m) + 1 by omega]
      exact hkeep (M + m) (by omega) ih
  refine ⟨hkWin_pos, eventually_atTop.2 ⟨M, fun n hn => ?_⟩⟩
  obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hn
  exact ⟨hstay m, hle_cap (M + m)⟩

/-- **Global competitive exclusion via shared-cost `Spine.clr`.** Across ANY finite
candidate family `E`, with `0 < η ≤ 1`, `0 < lam₀ < 1/4`, `0 < μ`, nonnegative cosines
converging to `c : E → ℝ`, and arbitrary positive seeds summing to `≤ compCap lam₀ μ`:
if `eStar` is profitable at base cost (`4lam₀ < c eStar`) and beats every rival modulo
the Bessel curvature factor (`∀ e ≠ eStar, c e < c eStar * (1 - (compCap lam₀ μ)^2 / 4)`),
then EVERY rival `e ≠ eStar` is driven geometrically to `0`, while `eStar` ignites in
finite time and persists forever inside `[compWinFloor lam₀ μ (c eStar), compCap lam₀ μ]`. -/
theorem comp_winner_takes_all {E : Type} [Fintype E] [DecidableEq E] {η lam₀ μ : ℝ}
    (hη0 : 0 < η) (hη1 : η ≤ 1) (hlam0 : 0 < lam₀) (hlam4 : lam₀ < 1 / 4) (hμ : 0 < μ)
    {θ : ℕ → E → ℝ} (hcos : ∀ n e, 0 ≤ Real.cos (θ n e))
    {c : E → ℝ} (hlim : ∀ e, Tendsto (fun n => Real.cos (θ n e)) atTop (𝓝 (c e)))
    {k₀ : E → ℝ} (hk₀ : ∀ e, 0 < k₀ e) (hsum₀ : ∑ e, k₀ e ≤ compCap lam₀ μ)
    (eStar : E) (hprof : 4 * lam₀ < c eStar)
    (hbeat : ∀ e, e ≠ eStar → c e < c eStar * (1 - compCap lam₀ μ ^ 2 / 4)) :
    let k := compTraj η lam₀ μ θ k₀
    (∀ e, e ≠ eStar → Tendsto (fun n => k n e) atTop (𝓝 0)) ∧
    0 < compWinFloor lam₀ μ (c eStar) ∧
    (∀ᶠ n in atTop, compWinFloor lam₀ μ (c eStar) ≤ k n eStar ∧ k n eStar ≤ compCap lam₀ μ) := by
  have hriv : ∀ e, e ≠ eStar → Tendsto (fun n => compTraj η lam₀ μ θ k₀ n e) atTop (𝓝 0) :=
    fun e hne => comp_rival_tendsto_zero hη0 hη1 hlam0 hlam4 hμ hcos hlim hk₀ hsum₀ eStar hprof (hbeat e hne)
  obtain ⟨hpos, hstay⟩ := comp_winner_ignites hη0 hη1 hlam0 hlam4 hμ hcos eStar (hlim eStar) hk₀ hsum₀ hprof hriv
  exact ⟨hriv, hpos, hstay⟩

/-- **Reversible competitive takeover without reset.** After ANY finite prefix `cut`,
if the phase cosines settle to a new ranking with strict winner `eStar'` (satisfying the
shared-cost exclusion gap), the same living bonds automatically drive every other
candidate (including any previous incumbent) to `0` while `eStar'` overtakes and
persists inside `[compWinFloor, compCap]`, with zero resets. -/
theorem comp_reversible_takeover {E : Type} [Fintype E] [DecidableEq E] {η lam₀ μ : ℝ}
    (hη0 : 0 < η) (hη1 : η ≤ 1) (hlam0 : 0 < lam₀) (hlam4 : lam₀ < 1 / 4) (hμ : 0 < μ)
    {θ : ℕ → E → ℝ} (hcos : ∀ n e, 0 ≤ Real.cos (θ n e))
    (cut : ℕ) {c' : E → ℝ}
    (htail : ∀ e, Tendsto (fun n => Real.cos (θ (cut + n) e)) atTop (𝓝 (c' e)))
    {k₀ : E → ℝ} (hk₀ : ∀ e, 0 < k₀ e) (hsum₀ : ∑ e, k₀ e ≤ compCap lam₀ μ)
    (eStar' : E) (hprof : 4 * lam₀ < c' eStar')
    (hbeat : ∀ e, e ≠ eStar' → c' e < c' eStar' * (1 - compCap lam₀ μ ^ 2 / 4)) :
    let k := compTraj η lam₀ μ θ k₀
    (∀ e, e ≠ eStar' → Tendsto (fun n => k n e) atTop (𝓝 0)) ∧
    0 < compWinFloor lam₀ μ (c' eStar') ∧
    (∀ᶠ n in atTop, compWinFloor lam₀ μ (c' eStar') ≤ k n eStar' ∧ k n eStar' ≤ compCap lam₀ μ) := by
  have hlim : ∀ e, Tendsto (fun n => Real.cos (θ n e)) atTop (𝓝 (c' e)) := fun e =>
    (tendsto_add_atTop_iff_nat cut).mp (by simpa only [Nat.add_comm cut] using htail e)
  exact comp_winner_takes_all hη0 hη1 hlam0 hlam4 hμ hcos hlim hk₀ hsum₀ eStar' hprof hbeat

/-- **Abundant-budget coexistence control (`μ = 0`).** Removing shared scarcity (`μ = 0`)
decouples the `Spine.clr` gates at fixed maintenance `lam₀ = r⁻¹`: every candidate with
`4lam₀ < c e` ignites and persists simultaneously above `cosFloor (1 / lam₀) (c e) > 0`,
while every candidate with `c e < 4lam₀` dissolves to `0`. -/
theorem comp_abundant_coexistence {E : Type} [Fintype E] {η lam₀ : ℝ}
    (hη : 0 < η) (hlam0 : 0 < lam₀) (hlam4 : lam₀ < 1 / 4) (hcfl : 2 * η * lam₀ < 1)
    {θ : ℕ → E → ℝ} (hcos : ∀ n e, 0 ≤ Real.cos (θ n e))
    {c : E → ℝ} (hlim : ∀ e, Tendsto (fun n => Real.cos (θ n e)) atTop (𝓝 (c e)))
    {k₀ : E → ℝ} (hk₀ : ∀ e, 0 < k₀ e) (e : E) :
    let k := compTraj η lam₀ 0 θ k₀
    (4 * lam₀ < c e → 0 < cosFloor (1 / lam₀) (c e) ∧
      ∀ᶠ n in atTop, cosFloor (1 / lam₀) (c e) ≤ k n e ∧ k n e ≤ max (k₀ e) ((1 / lam₀) / 2)) ∧
    (c e < 4 * lam₀ → Tendsto (fun n => k n e) atTop (𝓝 0)) := by
  dsimp only
  have hr4 : 4 < 1 / lam₀ := by rw [lt_div_iff₀ hlam0]; linarith
  have hcfl' : 2 * η < 1 / lam₀ := by rw [lt_div_iff₀ hlam0]; linarith
  have heq : ∀ n, compTraj η lam₀ 0 θ k₀ n e = clrCosTraj η (1 / lam₀) (fun m => θ m e) (k₀ e) n := by
    intro n
    induction n with
    | zero => rfl
    | succ n ih =>
      rw [compTraj, clrCosTraj]
      unfold compStep sharedLambda
      rw [ih]
      simp only [zero_mul, add_zero, one_div, inv_inv]
  simp only [heq]
  obtain ⟨_, hsub, hsup⟩ := clr_cos_dynamics hη hcfl' (hk₀ e) (fun n => hcos n e) (hlim e)
  refine ⟨fun hgt => hsup hr4 ?_, fun hlt => hsub ?_⟩
  · have : 4 / (1 / lam₀) = 4 * lam₀ := by field_simp [hlam0.ne']
    rwa [this]
  · have : 4 / (1 / lam₀) = 4 * lam₀ := by field_simp [hlam0.ne']
    rwa [this]

/-- **Strict ranking alone is insufficient for exclusion: exact near-tie coexistence
under shared-cost `Spine.clr`.** At `lam₀ = 1/8`, `μ = 1/2`, `η = 1/2` (`compCap = 1/4`),
there exist constant admissible angles `θ : Bool → ℝ` and positive bonds
`k₀ false = 1/10`, `k₀ true = 1/20` (`∑ k₀ = 3/20 < 1/4`) with strictly ranked,
individually profitable alignments (`1/2 < cos(θ true) < cos(θ false) < 1`) inside
the excluded Bessel curvature band such that `compTraj ... n = k₀` identically for
all `n` — the weaker rival survives indefinitely. -/
theorem comp_near_tie_coexistence :
    let k₀ : Bool → ℝ := fun b => if b then 1 / 20 else 1 / 10
    ∃ θ : Bool → ℝ,
      (∀ b, 0 ≤ Real.cos (θ b)) ∧
      4 * (1 / 8 : ℝ) < Real.cos (θ true) ∧
      Real.cos (θ true) < Real.cos (θ false) ∧
      Real.cos (θ false) < 1 ∧
      (∀ b, 0 < k₀ b) ∧ (∑ b : Bool, k₀ b) < compCap (1 / 8) (1 / 2) ∧
      (∀ n, compTraj (1 / 2) (1 / 8) (1 / 2) (fun _ => θ) k₀ n = k₀) := by
  dsimp only
  let k₀ : Bool → ℝ := fun b => if b then 1 / 20 else 1 / 10
  let c : Bool → ℝ := fun b => (2 / 5 : ℝ) * (k₀ b / Bessel.R0 (k₀ b))
  let θ : Bool → ℝ := fun b => Real.arccos (c b)
  have hk_pos : ∀ b, 0 < k₀ b := fun b => by cases b <;> norm_num [k₀]
  have hk_le : ∀ b, k₀ b ≤ 1 / 10 := fun b => by cases b <;> norm_num [k₀]
  have hR_pos : ∀ b, 0 < Bessel.R0 (k₀ b) := fun b =>
    div_pos (Bessel.I1_pos _ (hk_pos b)) (Bessel.I0_pos _)
  have hc_gt : ∀ b, (4 / 5 : ℝ) < c b := by
    intro b
    have h2 := SettledLattice.two_lt_ratio (hk_pos b)
    unfold c; linarith
  have hc_lt1 : ∀ b, c b < 1 := by
    intro b
    have hk := hk_pos b
    have hkle := hk_le b
    have hR := hR_pos b
    have hscha := Bessel.scha_sharp (k₀ b) hk
    have hRhalf := SettledLattice.R0_lt_half hk
    have hRsq : Bessel.R0 (k₀ b) ^ 2 < 1 / 400 := by
      have h1 : Bessel.R0 (k₀ b) ^ 2 < (k₀ b / 2) ^ 2 := by nlinarith only [hR, hRhalf]
      have h2 : (k₀ b / 2) ^ 2 ≤ (1 / 20 : ℝ) ^ 2 := by nlinarith only [hk, hkle]
      linarith only [h1, h2]
    have hlb : k₀ b * (399 / 400 : ℝ) < 2 * Bessel.R0 (k₀ b) := by nlinarith only [hk, hscha, hRsq]
    have hrat : k₀ b / Bessel.R0 (k₀ b) < 800 / 399 := by
      rw [div_lt_iff₀ hR]; linarith only [hlb]
    unfold c; linarith only [hrat]
  have hcos : ∀ b, Real.cos (θ b) = c b := fun b =>
    Real.cos_arccos (by linarith [hc_gt b]) (hc_lt1 b).le
  have hstrict : c true < c false := by
    unfold c
    have hmono := SettledLattice.ratio_strictMonoOn
      (Set.mem_Ioi.mpr (hk_pos true)) (Set.mem_Ioi.mpr (hk_pos false))
      (by norm_num [k₀] : k₀ true < k₀ false)
    linarith
  have hlam : sharedLambda (1 / 8) (1 / 2) k₀ = 1 / 5 := by
    unfold sharedLambda; norm_num [Fintype.sum_bool, k₀]
  have hfixed : compStep (1 / 2) (1 / 8) (1 / 2) θ k₀ = k₀ := by
    funext b
    unfold compStep Spine.clr
    rw [hlam, hcos b]
    have hRne : Bessel.R0 (k₀ b) ≠ 0 := (hR_pos b).ne'
    unfold c
    field_simp [hRne]
    ring
  refine ⟨θ, fun b => by rw [hcos b]; linarith [hc_gt b],
    by rw [hcos true]; linarith [hc_gt true],
    by rw [hcos true, hcos false]; exact hstrict,
    by rw [hcos false]; exact hc_lt1 false,
    hk_pos, by norm_num [Fintype.sum_bool, k₀, compCap], fun n => ?_⟩
  induction n with
  | zero => rfl
  | succ n ih => rw [compTraj, ih, hfixed]

/-- Joint coupled `(A_φ, A_K)` competitive multi-gate step (one-way phase-to-bond cascade
with shared-cost feedback among bonds): every candidate `e`'s phase evolves by Adler
`Spine.canonPhaseFlow` at fixed `Kφ` from `dynDetune`, while all candidate bonds evolve
simultaneously by shared-cost `Spine.clr` (`compStep`) reading the live angles `st.1`. -/
def coupledCompStep {E : Type} [Fintype E] (η lam₀ μ τ Kφ β c : ℝ) (v : E → ℝ)
    (st : (E → ℝ) × (E → ℝ)) : (E → ℝ) × (E → ℝ) :=
  (fun e => adlerStep τ Kφ (dynDetune Kφ (1 / lam₀) β c (v e)) (st.1 e),
   compStep η lam₀ μ st.1 st.2)

/-- Iterated coupled `(A_φ, A_K)` competitive multi-gate trajectory. -/
def coupledCompTraj {E : Type} [Fintype E] (η lam₀ μ τ Kφ β c : ℝ) (v : ℕ → E → ℝ)
    (θ₀ k₀ : E → ℝ) : ℕ → (E → ℝ) × (E → ℝ)
  | 0 => (θ₀, k₀)
  | n + 1 => coupledCompStep η lam₀ μ τ Kφ β c (v n) (coupledCompTraj η lam₀ μ τ Kφ β c v θ₀ k₀ n)

private lemma coupledCompTraj_proj {E : Type} [Fintype E] (η lam₀ μ τ Kφ β c : ℝ)
    (v : ℕ → E → ℝ) (θ₀ k₀ : E → ℝ) (n : ℕ) :
    (coupledCompTraj η lam₀ μ τ Kφ β c v θ₀ k₀ n).1 =
      (fun e => adlerTraj τ Kφ (fun m => dynDetune Kφ (1 / lam₀) β c (v m e)) (θ₀ e) n) ∧
    (coupledCompTraj η lam₀ μ τ Kφ β c v θ₀ k₀ n).2 =
      compTraj η lam₀ μ (fun m e => adlerTraj τ Kφ
        (fun j => dynDetune Kφ (1 / lam₀) β c (v j e)) (θ₀ e) m) k₀ n := by
  induction n with
  | zero => exact ⟨rfl, rfl⟩
  | succ n ih =>
    unfold coupledCompTraj coupledCompStep
    rw [ih.1, ih.2]
    exact ⟨rfl, rfl⟩

private lemma coupledCompTraj_congr {E : Type} [Fintype E] {η lam₀ μ τ Kφ β c : ℝ}
    {v₁ v₂ : ℕ → E → ℝ} {θ₀ k₀ : E → ℝ} {N : ℕ} (h : ∀ n < N, v₁ n = v₂ n) :
    coupledCompTraj η lam₀ μ τ Kφ β c v₁ θ₀ k₀ N = coupledCompTraj η lam₀ μ τ Kφ β c v₂ θ₀ k₀ N := by
  induction N with
  | zero => rfl
  | succ N ih =>
    rw [coupledCompTraj, coupledCompTraj, ih (fun n hn => h n (by omega)), h N (Nat.lt_succ_self N)]

/-- **End-to-end driven cascade witness (empirical valuation → `dynDetune` → Adler
`A_φ` → shared-cost `Spine.clr` `A_K` on the profitable-pair regime of
`myopic_vs_horizon_witness`).** Uses supplied candidate-indexed deterministic
floor-difference `±1` streams (`Observation.signs`, `n + 1` clocks; does not consume
raw-stream `splitScore`) with `γ₂ = ![1, 1/2]`, `cComp = 1/256` (`V₂(A) = 1/128`,
`V₂(B) = 1/64`, both strictly profitable), `lam₀ = 1/8` (`r = 8`), `β = 32`, `η = 1/2`,
`Kφ = 1/2` (fixed in `A_φ`, one-way phase-to-bond coupling), `τ = 1`, starting with `A`
already dominant and aligned (`k_A(0) = 1/5`, `θ_A(0) = 0`) while `B` starts 10× weaker
and misaligned (`k_B(0) = 1/50`, `θ_B(0) = arccos(1/4)` — below the `1/2` CLR threshold):
1. **Dynamic Adler locking (`A_φ`):** `cos θ_A → 5/8` and `cos θ_B → 7/8` (rising from `1/4`).
2. **Abundant-budget control (`μ = 0`):** BOTH `A` and `B` ignite and persist simultaneously
   (`k_A > 1/3` and `k_B > 2/3`).
3. **Scarce shared-cost `Spine.clr` (`μ = 1/2`, `compCap = 1/4`):** `B` physically overtakes
   `A` upward from `1/50` into `[1/24, 1/4]` eventually, while the individually profitable
   incumbent `A` converges from `1/5` to `0`.
4. **Frozen-bond control (`η = 0`):** stays stuck at `(1/5, 1/50)`. -/
theorem unified_autonomous_witness :
    let γ₂ : Fin 2 → ℝ := ![1, 1 / 2]
    let cComp : ℝ := 1 / 256
    let clock : ℕ → ℕ := fun n => n + 1
    let θ₀ : Bool → ℝ := fun b => if b then Real.arccos (1 / 4) else 0
    let k₀ : Bool → ℝ := fun b => if b then 1 / 50 else 1 / 5
    ∃ (zuA zvA zuB zvB : Fin 2 → ℕ → ℝ),
      (∀ h n, (zuA h n = 1 ∨ zuA h n = -1) ∧ (zvA h n = 1 ∨ zvA h n = -1) ∧
              (zuB h n = 1 ∨ zuB h n = -1) ∧ (zvB h n = 1 ∨ zvB h n = -1)) ∧
      let v : ℕ → Bool → ℝ := fun n b =>
        if b then empVal γ₂ zuB zvB clock clock n else empVal γ₂ zuA zvA clock clock n
      let trScarce := coupledCompTraj (1 / 2) (1 / 8) (1 / 2) 1 (1 / 2) 32 cComp v θ₀ k₀
      let trAbund := coupledCompTraj (1 / 2) (1 / 8) 0 1 (1 / 2) 32 cComp v θ₀ k₀
      let trFrozen := coupledCompTraj 0 (1 / 8) (1 / 2) 1 (1 / 2) 32 cComp v θ₀ k₀
      -- 1. Live Adler phase locking (starting misaligned at θ_B(0) = arccos(1/4))
      Tendsto (fun n => Real.cos ((trScarce n).1 false)) atTop (𝓝 (5 / 8 : ℝ)) ∧
      Tendsto (fun n => Real.cos ((trScarce n).1 true)) atTop (𝓝 (7 / 8 : ℝ)) ∧
      -- 2. Abundant budget (μ = 0): both individually profitable memories coexist
      (∀ᶠ n in atTop, (1 / 3 : ℝ) < (trAbund n).2 false ∧ (2 / 3 : ℝ) < (trAbund n).2 true) ∧
      -- 3. Scarce shared-cost Spine.clr (μ = 1/2): B overtakes from 1/50 to [1/24, 1/4], A -> 0
      Tendsto (fun n => (trScarce n).2 false) atTop (𝓝 0) ∧
      (∀ᶠ n in atTop, (1 / 24 : ℝ) ≤ (trScarce n).2 true ∧ (trScarce n).2 true ≤ 1 / 4) ∧
      -- 4. Frozen-bond control (η = 0)
      (∀ n, (trFrozen n).2 false = 1 / 5 ∧ (trFrozen n).2 true = 1 / 50) := by
  dsimp only
  let γ₂ : Fin 2 → ℝ := ![1, 1 / 2]
  let cComp : ℝ := 1 / 256
  let clock : ℕ → ℕ := fun n => n + 1
  let θ₀ : Bool → ℝ := fun b => if b then Real.arccos (1 / 4) else 0
  let k₀ : Bool → ℝ := fun b => if b then 1 / 50 else 1 / 5
  let tuA : Profile 2 := ![1 / 8, 0]
  let tvA : Profile 2 := ![-1 / 8, 0]
  let tuB : Profile 2 := ![1 / 4, 1 / 4]
  let tvB : Profile 2 := ![1 / 4, -1 / 4]
  let zuA : Fin 2 → ℕ → ℝ := fun h => signs ((1 + tuA h) / 2)
  let zvA : Fin 2 → ℕ → ℝ := fun h => signs ((1 + tvA h) / 2)
  let zuB : Fin 2 → ℕ → ℝ := fun h => signs ((1 + tuB h) / 2)
  let zvB : Fin 2 → ℕ → ℝ := fun h => signs ((1 + tvB h) / 2)
  have htuA : bankAdmissible tuA := fun h => by fin_cases h <;> norm_num [tuA]
  have htvA : bankAdmissible tvA := fun h => by fin_cases h <;> norm_num [tvA]
  have htuB : bankAdmissible tuB := fun h => by fin_cases h <;> norm_num [tuB]
  have htvB : bankAdmissible tvB := fun h => by fin_cases h <;> norm_num [tvB]
  have hclk : Tendsto clock atTop atTop := tendsto_add_atTop_nat 1
  have hfreq : Tendsto (empFreq clock clock) atTop (𝓝 (1 / 2 : ℝ)) := by
    have hconst : empFreq clock clock = fun _ => (1 / 2 : ℝ) := by
      funext n; unfold empFreq clock
      have hp : (0 : ℝ) < (n : ℝ) + 1 := by positivity
      field_simp [hp.ne']; ring
    rw [hconst]; exact tendsto_const_nhds
  have hlim : ∀ (t : Profile 2) (h : Fin 2),
      Tendsto (mean (signs ((1 + t h) / 2))) atTop (𝓝 (t h)) := fun t h => by
    simpa only [show 2 * ((1 + t h) / 2) - 1 = t h by ring] using signs_limit ((1 + t h) / 2)
  have hlA : Tendsto (empVal γ₂ zuA zvA clock clock) atTop (𝓝 (1 / 128 : ℝ)) := by
    have h := empVal_tendsto γ₂ htuA htvA hclk hclk hfreq (hlim tuA) (hlim tvA)
    have heq : sepVal γ₂ (1 / 2) (1 - (1 / 2 : ℝ)) tuA tvA = 1 / 128 := by
      norm_num [sepVal, Fin.sum_univ_two, γ₂, tuA, tvA]
    rwa [heq] at h
  have hlB : Tendsto (empVal γ₂ zuB zvB clock clock) atTop (𝓝 (1 / 64 : ℝ)) := by
    have h := empVal_tendsto γ₂ htuB htvB hclk hclk hfreq (hlim tuB) (hlim tvB)
    have heq : sepVal γ₂ (1 / 2) (1 - (1 / 2 : ℝ)) tuB tvB = 1 / 64 := by
      norm_num [sepVal, Fin.sum_univ_two, γ₂, tuB, tvB]
    rwa [heq] at h
  let v : ℕ → Bool → ℝ := fun n b =>
    if b then empVal γ₂ zuB zvB clock clock n else empVal γ₂ zuA zvA clock clock n
  let θtr : ℕ → Bool → ℝ := fun n b =>
    adlerTraj 1 (1 / 2) (fun m => dynDetune (1 / 2) (1 / (1 / 8 : ℝ)) 32 cComp (v m b)) (θ₀ b) n
  have hr8 : (1 / (1 / 8 : ℝ) : ℝ) = 8 := by norm_num
  have hlockA := adler_locks (r := 1 / (1 / 8 : ℝ)) (Kφ := 1 / 2) (τ := 1) (β := 32)
    (c := cComp) (V := 1 / 128) (θ₀ := 0) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) le_rfl (Real.arccos_nonneg _) hlA
  have hlockB := adler_locks (r := 1 / (1 / 8 : ℝ)) (Kφ := 1 / 2) (τ := 1) (β := 32)
    (c := cComp) (V := 1 / 64) (θ₀ := Real.arccos (1 / 4)) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (Real.arccos_nonneg _) (by norm_num [hr8]) hlB
  have hdaA : dynAlign (1 / (1 / 8 : ℝ)) 32 cComp (1 / 128) = 5 / 8 := by
    norm_num [dynAlign, cComp]
  have hdaB : dynAlign (1 / (1 / 8 : ℝ)) 32 cComp (1 / 64) = 7 / 8 := by
    norm_num [dynAlign, cComp]
  have hcos_nn : ∀ n b, 0 ≤ Real.cos (θtr n b) := by
    intro n b; cases b
    · exact le_trans (by norm_num) (hlockA.1 n).2.2
    · exact le_trans (by norm_num) (hlockB.1 n).2.2
  let cLim : Bool → ℝ := fun b => if b then 7 / 8 else 5 / 8
  have hcos_lim : ∀ b, Tendsto (fun n => Real.cos (θtr n b)) atTop (𝓝 (cLim b)) := by
    intro b; cases b
    · simpa only [θtr, θ₀, v, cLim, hdaA, Bool.false_eq_true, ↓reduceIte] using hlockA.2.2
    · simpa only [θtr, θ₀, v, cLim, hdaB, ↓reduceIte] using hlockB.2.2
  have hk₀_pos : ∀ b, 0 < k₀ b := fun b => by cases b <;> norm_num [k₀]
  have hk₀_sum : ∑ b : Bool, k₀ b ≤ compCap (1 / 8) (1 / 2) := by
    norm_num [Fintype.sum_bool, k₀, compCap]
  have hwta := comp_winner_takes_all (η := 1 / 2) (lam₀ := 1 / 8) (μ := 1 / 2)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    hcos_nn hcos_lim hk₀_pos hk₀_sum true (by norm_num [cLim])
    (fun b hb => by cases b; norm_num [cLim, compCap]; exact (hb rfl).elim)
  have hcoexA := (comp_abundant_coexistence (η := 1 / 2) (lam₀ := 1 / 8)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    hcos_nn hcos_lim hk₀_pos false).1 (by norm_num [cLim])
  have hcoexB := (comp_abundant_coexistence (η := 1 / 2) (lam₀ := 1 / 8)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    hcos_nn hcos_lim hk₀_pos true).1 (by norm_num [cLim])
  have hcfA : (1 / 3 : ℝ) < cosFloor (1 / (1 / 8 : ℝ)) (cLim false) := by
    have heq : cosFloor (1 / (1 / 8 : ℝ)) (cLim false) = Real.sqrt (2 / 9) := by
      unfold cosFloor; norm_num [cLim]
    rw [heq]; exact Real.lt_sqrt_of_sq_lt (by norm_num)
  have hcfB : (2 / 3 : ℝ) < cosFloor (1 / (1 / 8 : ℝ)) (cLim true) := by
    have heq : cosFloor (1 / (1 / 8 : ℝ)) (cLim true) = Real.sqrt (6 / 11) := by
      unfold cosFloor; norm_num [cLim]
    rw [heq]; exact Real.lt_sqrt_of_sq_lt (by norm_num)
  have hwin_eq : compWinFloor (1 / 8) (1 / 2) (cLim true) = 1 / 24 := by
    norm_num [compWinFloor, cLim]
  have hcap_eq : compCap (1 / 8) (1 / 2) = 1 / 4 := by norm_num [compCap]
  refine ⟨zuA, zvA, zuB, zvB, fun h n => ⟨?_, ?_, ?_, ?_⟩, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · exact binary (by linarith [(abs_le.mp (htuA h)).1]) (by linarith [(abs_le.mp (htuA h)).2]) n
  · exact binary (by linarith [(abs_le.mp (htvA h)).1]) (by linarith [(abs_le.mp (htvA h)).2]) n
  · exact binary (by linarith [(abs_le.mp (htuB h)).1]) (by linarith [(abs_le.mp (htuB h)).2]) n
  · exact binary (by linarith [(abs_le.mp (htvB h)).1]) (by linarith [(abs_le.mp (htvB h)).2]) n
  · simpa only [coupledCompTraj_proj, θtr, θ₀, v, cLim, Bool.false_eq_true, ↓reduceIte] using hcos_lim false
  · simpa only [coupledCompTraj_proj, θtr, θ₀, v, cLim, ↓reduceIte] using hcos_lim true
  · filter_upwards [hcoexA.2, hcoexB.2] with n hA hB
    simp only [coupledCompTraj_proj]
    exact ⟨lt_of_lt_of_le hcfA hA.1, lt_of_lt_of_le hcfB hB.1⟩
  · have := hwta.1 false (by decide)
    simpa only [coupledCompTraj_proj] using this
  · filter_upwards [hwta.2.2] with n hn
    simp only [coupledCompTraj_proj, hwin_eq, hcap_eq] at hn ⊢
    exact hn
  · intro n
    rw [(coupledCompTraj_proj 0 (1 / 8) (1 / 2) 1 (1 / 2) 32 cComp v θ₀ k₀ n).2,
      (comp_frozen_and_zero_control 0 (1 / 8) (1 / 2) _ k₀).1 n]
    norm_num [k₀]

private def spliceAut (N : ℕ) (pre post : ℕ → ℝ) (k : ℕ) : ℝ :=
  if k < N then pre k else post (k - N)

/-- **Two-phase switched competitive takeover witness (actual crossed regimes in both
phases, zero reset).** On the driven one-way coupled `(A_φ, A_K)` shared-cost competitive
system (`lam₀ = 1/8`, `μ = 1/2`, `η = 1/2`, fixed `Kφ = 1/2`, `τ = 1`, `β = 32`,
`cComp = 1/256`) using supplied candidate-indexed binary `±1` streams on `n + 1` clocks:
- **Phase 1 (`n ≤ N`):** Starting with `B` 10× stronger and aligned (`k_B(0) = 1/5`, `θ_B(0) = 0`)
  and `A` tiny and misaligned (`k_A(0) = 1/50`, `θ_A(0) = arccos(1/4)`), `A` leads (`1/64` vs `1/128`),
  driving its phase toward `arccos(7/8)` while establishing the finite bond crossing
  `k_A(N) ≥ 1/24` and pushing `0 < k_B(N) < 1/100`.
- **Phase 2 (regime switch at `N + 1`, zero reset of accumulators, phases, or bonds):**
  `B` rises to `1/64` while `A` drops to `1/128`; `B`'s phase locks toward `arccos(7/8)` and
  its bond recovers from `< 1/100` upward into `[1/24, 1/4]` eventually, while `A → 0`. -/
theorem comp_switched_takeover_witness :
    let γ₂ : Fin 2 → ℝ := ![1, 1 / 2]
    let cComp : ℝ := 1 / 256
    let clock : ℕ → ℕ := fun n => n + 1
    let θ₀ : Bool → ℝ := fun b => if b then 0 else Real.arccos (1 / 4)
    let k₀ : Bool → ℝ := fun b => if b then 1 / 5 else 1 / 50
    ∃ (zuA zvA zuB zvB : Fin 2 → ℕ → ℝ) (N : ℕ),
      (∀ h n, (zuA h n = 1 ∨ zuA h n = -1) ∧ (zvA h n = 1 ∨ zvA h n = -1) ∧
              (zuB h n = 1 ∨ zuB h n = -1) ∧ (zvB h n = 1 ∨ zvB h n = -1)) ∧
      let v : ℕ → Bool → ℝ := fun n b =>
        if b then empVal γ₂ zuB zvB clock clock n else empVal γ₂ zuA zvA clock clock n
      let tr := coupledCompTraj (1 / 2) (1 / 8) (1 / 2) 1 (1 / 2) 32 cComp v θ₀ k₀
      -- Phase 1 crossing at finite time N: A wins >= 1/24, B pushed into (0, 1/100)
      (1 / 24 : ℝ) ≤ (tr N).2 false ∧
      0 < (tr N).2 true ∧ (tr N).2 true < 1 / 100 ∧
      -- Phase 2 post-switch takeover without reset: B recovers to [1/24, 1/4], A -> 0
      Tendsto (fun n => (tr n).2 false) atTop (𝓝 0) ∧
      (∀ᶠ n in atTop, (1 / 24 : ℝ) ≤ (tr n).2 true ∧ (tr n).2 true ≤ 1 / 4) := by
  dsimp only
  let γ₂ : Fin 2 → ℝ := ![1, 1 / 2]
  let cComp : ℝ := 1 / 256
  let clock : ℕ → ℕ := fun n => n + 1
  let θ₀ : Bool → ℝ := fun b => if b then 0 else Real.arccos (1 / 4)
  let k₀ : Bool → ℝ := fun b => if b then 1 / 5 else 1 / 50
  let tLow_u : Profile 2 := ![1 / 8, 0]
  let tLow_v : Profile 2 := ![-1 / 8, 0]
  let tHi_u : Profile 2 := ![1 / 4, 1 / 4]
  let tHi_v : Profile 2 := ![1 / 4, -1 / 4]
  let zLo_u : Fin 2 → ℕ → ℝ := fun h => signs ((1 + tLow_u h) / 2)
  let zLo_v : Fin 2 → ℕ → ℝ := fun h => signs ((1 + tLow_v h) / 2)
  let zHi_u : Fin 2 → ℕ → ℝ := fun h => signs ((1 + tHi_u h) / 2)
  let zHi_v : Fin 2 → ℕ → ℝ := fun h => signs ((1 + tHi_v h) / 2)
  have htLo_u : bankAdmissible tLow_u := fun h => by fin_cases h <;> norm_num [tLow_u]
  have htLo_v : bankAdmissible tLow_v := fun h => by fin_cases h <;> norm_num [tLow_v]
  have htHi_u : bankAdmissible tHi_u := fun h => by fin_cases h <;> norm_num [tHi_u]
  have htHi_v : bankAdmissible tHi_v := fun h => by fin_cases h <;> norm_num [tHi_v]
  have hclk : Tendsto clock atTop atTop := tendsto_add_atTop_nat 1
  have hfreq : Tendsto (empFreq clock clock) atTop (𝓝 (1 / 2 : ℝ)) := by
    have hconst : empFreq clock clock = fun _ => (1 / 2 : ℝ) := by
      funext n; unfold empFreq clock
      have hp : (0 : ℝ) < (n : ℝ) + 1 := by positivity
      field_simp [hp.ne']; ring
    rw [hconst]; exact tendsto_const_nhds
  have hlim : ∀ (t : Profile 2) (h : Fin 2),
      Tendsto (mean (signs ((1 + t h) / 2))) atTop (𝓝 (t h)) := fun t h => by
    simpa only [show 2 * ((1 + t h) / 2) - 1 = t h by ring] using signs_limit ((1 + t h) / 2)
  have hbin : ∀ (t : Profile 2) (ht : bankAdmissible t) (h : Fin 2) (n : ℕ),
      signs ((1 + t h) / 2) n = 1 ∨ signs ((1 + t h) / 2) n = -1 := fun t ht h n =>
    binary (by linarith [(abs_le.mp (ht h)).1]) (by linarith [(abs_le.mp (ht h)).2]) n
  have hk₀_pos : ∀ b, 0 < k₀ b := fun b => by cases b <;> norm_num [k₀]
  have hk₀_sum : ∑ b : Bool, k₀ b ≤ compCap (1 / 8) (1 / 2) := by
    norm_num [Fintype.sum_bool, k₀, compCap]
  -- Phase 1 unspliced trajectory: A = Hi (1/64 -> 7/8), B = Lo (1/128 -> 5/8)
  have hVLo : sepVal γ₂ (1 / 2) (1 - (1 / 2 : ℝ)) tLow_u tLow_v = 1 / 128 := by
    norm_num [sepVal, Fin.sum_univ_two, γ₂, tLow_u, tLow_v]
  have hVHi : sepVal γ₂ (1 / 2) (1 - (1 / 2 : ℝ)) tHi_u tHi_v = 1 / 64 := by
    norm_num [sepVal, Fin.sum_univ_two, γ₂, tHi_u, tHi_v]
  have hlHi := hVHi ▸ empVal_tendsto γ₂ htHi_u htHi_v hclk hclk hfreq (hlim tHi_u) (hlim tHi_v)
  have hlLo := hVLo ▸ empVal_tendsto γ₂ htLo_u htLo_v hclk hclk hfreq (hlim tLow_u) (hlim tLow_v)
  let vPre : ℕ → Bool → ℝ := fun n b =>
    if b then empVal γ₂ zLo_u zLo_v clock clock n else empVal γ₂ zHi_u zHi_v clock clock n
  let θPre : ℕ → Bool → ℝ := fun n b =>
    adlerTraj 1 (1 / 2) (fun m => dynDetune (1 / 2) (1 / (1 / 8 : ℝ)) 32 cComp (vPre m b)) (θ₀ b) n
  have hr8 : (1 / (1 / 8 : ℝ) : ℝ) = 8 := by norm_num
  have hlockPreA := adler_locks (r := 1 / (1 / 8 : ℝ)) (Kφ := 1 / 2) (τ := 1) (β := 32)
    (c := cComp) (V := 1 / 64) (θ₀ := Real.arccos (1 / 4)) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (Real.arccos_nonneg _) (by norm_num [hr8]) hlHi
  have hlockPreB := adler_locks (r := 1 / (1 / 8 : ℝ)) (Kφ := 1 / 2) (τ := 1) (β := 32)
    (c := cComp) (V := 1 / 128) (θ₀ := 0) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) le_rfl (Real.arccos_nonneg _) hlLo
  have hdaLo : dynAlign (1 / (1 / 8 : ℝ)) 32 cComp (1 / 128) = 5 / 8 := by
    norm_num [dynAlign, cComp]
  have hdaHi : dynAlign (1 / (1 / 8 : ℝ)) 32 cComp (1 / 64) = 7 / 8 := by
    norm_num [dynAlign, cComp]
  have hcosPre_nn : ∀ n b, 0 ≤ Real.cos (θPre n b) := by
    intro n b; cases b
    · exact le_trans (by norm_num) (hlockPreA.1 n).2.2
    · exact le_trans (by norm_num) (hlockPreB.1 n).2.2
  let cPre : Bool → ℝ := fun b => if b then 5 / 8 else 7 / 8
  have hcosPre_lim : ∀ b, Tendsto (fun n => Real.cos (θPre n b)) atTop (𝓝 (cPre b)) := by
    intro b; cases b
    · simpa only [θPre, θ₀, vPre, cPre, hdaHi, Bool.false_eq_true, ↓reduceIte] using hlockPreA.2.2
    · simpa only [θPre, θ₀, vPre, cPre, hdaLo, ↓reduceIte] using hlockPreB.2.2
  have hwta1 := comp_winner_takes_all (η := 1 / 2) (lam₀ := 1 / 8) (μ := 1 / 2)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    hcosPre_nn hcosPre_lim hk₀_pos hk₀_sum false (by norm_num [cPre])
    (fun b hb => by cases b; exact (hb rfl).elim; norm_num [cPre, compCap])
  have hwin1_eq : compWinFloor (1 / 8) (1 / 2) (cPre false) = 1 / 24 := by
    norm_num [compWinFloor, cPre]
  obtain ⟨N, hN⟩ := (eventually_and.mpr
    ⟨hwta1.2.2, (hwta1.1 true (by decide)).eventually (gt_mem_nhds (by norm_num : (0 : ℝ) < 1 / 100))⟩).exists
  -- Construct spliced streams at N + 1
  let zuA := fun h => spliceAut (N + 1) (zHi_u h) (zLo_u h)
  let zvA := fun h => spliceAut (N + 1) (zHi_v h) (zLo_v h)
  let zuB := fun h => spliceAut (N + 1) (zLo_u h) (zHi_u h)
  let zvB := fun h => spliceAut (N + 1) (zLo_v h) (zHi_v h)
  let v : ℕ → Bool → ℝ := fun n b =>
    if b then empVal γ₂ zuB zvB clock clock n else empVal γ₂ zuA zvA clock clock n
  have hv_pre : ∀ n < N, v n = vPre n := by
    intro n hn
    funext b
    have hs : ∀ (pu pv qu qv : Fin 2 → ℕ → ℝ),
        empVal γ₂ (fun h => spliceAut (N + 1) (pu h) (qu h))
          (fun h => spliceAut (N + 1) (pv h) (qv h)) clock clock n =
        empVal γ₂ pu pv clock clock n := by
      intro pu pv qu qv
      unfold empVal; dsimp only; congr 1
      refine Finset.sum_congr rfl fun h _ => ?_
      have lu := learn_congr_aut (z₁ := spliceAut (N + 1) (pu h) (qu h)) (z₂ := pu h)
        (n := clock n) fun k hk => by unfold spliceAut; unfold clock at hk; rw [if_pos (by omega)]
      have lv := learn_congr_aut (z₁ := spliceAut (N + 1) (pv h) (qv h)) (z₂ := pv h)
        (n := clock n) fun k hk => by unfold spliceAut; unfold clock at hk; rw [if_pos (by omega)]
      rw [lu, lv]
    cases b
    · simpa only [v, vPre, Bool.false_eq_true, ↓reduceIte] using hs zHi_u zHi_v zLo_u zLo_v
    · simpa only [v, vPre, ↓reduceIte] using hs zLo_u zLo_v zHi_u zHi_v
  have htr_N : coupledCompTraj (1 / 2) (1 / 8) (1 / 2) 1 (1 / 2) 32 cComp v θ₀ k₀ N =
      coupledCompTraj (1 / 2) (1 / 8) (1 / 2) 1 (1 / 2) 32 cComp vPre θ₀ k₀ N :=
    coupledCompTraj_congr hv_pre
  -- Phase 2 limits without reset
  have htail_eq : ∀ (p q : ℕ → ℝ), (fun n => spliceAut (N + 1) p q ((N + 1) + n)) = q := by
    intro p q; funext n; unfold spliceAut; rw [if_neg (by omega), Nat.add_sub_cancel_left]
  have hlA2 : Tendsto (empVal γ₂ zuA zvA clock clock) atTop (𝓝 (1 / 128 : ℝ)) := by
    have h := reversible_split_merge γ₂ (zu := zuA) (zv := zvA) htLo_u htLo_v hclk hclk hfreq (N + 1) (N + 1)
      (fun h => by rw [htail_eq]; exact hlim tLow_u h)
      (fun h => by rw [htail_eq]; exact hlim tLow_v h)
    rwa [hVLo] at h
  have hlB2 : Tendsto (empVal γ₂ zuB zvB clock clock) atTop (𝓝 (1 / 64 : ℝ)) := by
    have h := reversible_split_merge γ₂ (zu := zuB) (zv := zvB) htHi_u htHi_v hclk hclk hfreq (N + 1) (N + 1)
      (fun h => by rw [htail_eq]; exact hlim tHi_u h)
      (fun h => by rw [htail_eq]; exact hlim tHi_v h)
    rwa [hVHi] at h
  let θtr : ℕ → Bool → ℝ := fun n b =>
    adlerTraj 1 (1 / 2) (fun m => dynDetune (1 / 2) (1 / (1 / 8 : ℝ)) 32 cComp (v m b)) (θ₀ b) n
  have hlock2A := adler_locks (r := 1 / (1 / 8 : ℝ)) (Kφ := 1 / 2) (τ := 1) (β := 32)
    (c := cComp) (V := 1 / 128) (θ₀ := Real.arccos (1 / 4)) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (Real.arccos_nonneg _) (by norm_num [hr8]) hlA2
  have hlock2B := adler_locks (r := 1 / (1 / 8 : ℝ)) (Kφ := 1 / 2) (τ := 1) (β := 32)
    (c := cComp) (V := 1 / 64) (θ₀ := 0) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) le_rfl (Real.arccos_nonneg _) hlB2
  have hcos2_nn : ∀ n b, 0 ≤ Real.cos (θtr n b) := by
    intro n b; cases b
    · exact le_trans (by norm_num) (hlock2A.1 n).2.2
    · exact le_trans (by norm_num) (hlock2B.1 n).2.2
  let cPost : Bool → ℝ := fun b => if b then 7 / 8 else 5 / 8
  have hcos2_lim : ∀ b, Tendsto (fun n => Real.cos (θtr n b)) atTop (𝓝 (cPost b)) := by
    intro b; cases b
    · simpa only [θtr, θ₀, v, cPost, hdaLo, Bool.false_eq_true, ↓reduceIte] using hlock2A.2.2
    · simpa only [θtr, θ₀, v, cPost, hdaHi, ↓reduceIte] using hlock2B.2.2
  have hwta2 := comp_winner_takes_all (η := 1 / 2) (lam₀ := 1 / 8) (μ := 1 / 2)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    hcos2_nn hcos2_lim hk₀_pos hk₀_sum true (by norm_num [cPost])
    (fun b hb => by cases b; norm_num [cPost, compCap]; exact (hb rfl).elim)
  have hwin2_eq : compWinFloor (1 / 8) (1 / 2) (cPost true) = 1 / 24 := by
    norm_num [compWinFloor, cPost]
  have hcap_eq : compCap (1 / 8) (1 / 2) = 1 / 4 := by norm_num [compCap]
  have hBpos_N : 0 < (coupledCompTraj (1 / 2) (1 / 8) (1 / 2) 1 (1 / 2) 32 cComp vPre θ₀ k₀ N).2 true := by
    rw [(coupledCompTraj_proj _ _ _ _ _ _ _ _ _ _ N).2]
    exact (comp_invariant (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
      hcosPre_nn hk₀_pos hk₀_sum N).1 true
  refine ⟨zuA, zvA, zuB, zvB, N, fun h n => ⟨?_, ?_, ?_, ?_⟩, ?_, ?_, ?_, ?_, ?_⟩
  · unfold zuA spliceAut; split_ifs
    · exact hbin tHi_u htHi_u h n
    · exact hbin tLow_u htLo_u h (n - (N + 1))
  · unfold zvA spliceAut; split_ifs
    · exact hbin tHi_v htHi_v h n
    · exact hbin tLow_v htLo_v h (n - (N + 1))
  · unfold zuB spliceAut; split_ifs
    · exact hbin tLow_u htLo_u h n
    · exact hbin tHi_u htHi_u h (n - (N + 1))
  · unfold zvB spliceAut; split_ifs
    · exact hbin tLow_v htLo_v h n
    · exact hbin tHi_v htHi_v h (n - (N + 1))
  · rw [htr_N, (coupledCompTraj_proj _ _ _ _ _ _ _ _ _ _ N).2]
    exact hwin1_eq ▸ hN.1.1
  · rw [htr_N]; exact hBpos_N
  · rw [htr_N, (coupledCompTraj_proj _ _ _ _ _ _ _ _ _ _ N).2]; exact hN.2
  · have := hwta2.1 false (by decide)
    simpa only [coupledCompTraj_proj] using this
  · filter_upwards [hwta2.2.2] with n hn
    simp only [coupledCompTraj_proj, hwin2_eq, hcap_eq] at hn ⊢
    exact hn

end

open Foundation.Meta

def node_consistent_clip : NodeMeta :=
  { decl := ``consistent_clip, rung := 0, kind := .proven, root := .mathematics,
    title := "Living directed oscillators converge to the clipped limiting mean for any real sample-mean limit",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_splitScore_causal : NodeMeta :=
  { decl := ``splitScore_causal, rung := 0, kind := .proven, root := .mathematics,
    title := "Raw-stream suffix occurrence sets, living child cells and empirical split scores depend strictly on earlier bits",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_raw_childCell_consistent : NodeMeta :=
  { decl := ``raw_childCell_consistent, rung := 0, kind := .proven, root := .mathematics,
    title := "Chronological raw-stream replay converges to the clipped conditional lag-h contrast of each suffix extension",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_noisy_tree_consistency : NodeMeta :=
  { decl := ``noisy_tree_consistency, rung := 0, kind := .proven, root := .mathematics,
    title := "Raw-stream splitScore converges to sepVal on clipped conditional profiles and decides splitting above or below price",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_noisy_stream_beats_exact_depth : NodeMeta :=
  { decl := ``noisy_stream_beats_exact_depth, rung := 0, kind := .proven, root := .mathematics,
    title := "On a zero-density noisy stream matching order-1 two-bit transitions Formation.depth diverges while shallow splitScore yields a depth-1 greedy stopping pattern",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_pulse_horizon_escapes_depth0_trap : NodeMeta :=
  { decl := ``pulse_horizon_escapes_depth0_trap, rung := 0, kind := .proven, root := .mathematics,
    title := "Horizon-2 raw-stream splitScore breaks the myopic depth-0 trap on pulse",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_hidden_parity_greedy_obstruction : NodeMeta :=
  { decl := ``hidden_parity_greedy_obstruction, rung := 0, kind := .proven, root := .mathematics,
    title := "Balanced 12-bit parity cycle sends H=1 and H=2 root splitScore to zero while depth-1 splits converge to 1/32",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_adler_on_spine : NodeMeta :=
  { decl := ``adler_on_spine, rung := 0, kind := .proven, root := .spine,
    title := "Phase-difference drift of two detuned unit oscillators under Spine.canonPhaseFlow equals the Adler law",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_adler_invariant_and_contraction : NodeMeta :=
  { decl := ``adler_invariant_and_contraction, rung := 0, kind := .proven, root := .mathematics,
    title := "Discrete Adler flow preserves the locking basin [0, arccos(2/r)] and contracts uniformly to arccos a",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_adler_locks : NodeMeta :=
  { decl := ``adler_locks, rung := 0, kind := .proven, root := .mathematics,
    title := "Discrete Adler angle locks to arccos(dynAlign) and cosine to dynAlign under convergent valuation from [0, arccos(2/r)]",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_adler_unlocked_drift : NodeMeta :=
  { decl := ``adler_unlocked_drift, rung := 0, kind := .proven, root := .mathematics,
    title := "Above the Adler locking bandwidth 2 Kφ the discrete phase gap slips monotonically to infinity",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_adler_unstable_equilibrium : NodeMeta :=
  { decl := ``adler_unstable_equilibrium, rung := 0, kind := .proven, root := .rooted,
    title := "The anti-aligned Adler fixed point pi - arccos a has negative cosine and strictly drains Spine.clr",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_clr_cos_dynamics : NodeMeta :=
  { decl := ``clr_cos_dynamics, rung := 0, kind := .proven, root := .rooted,
    title := "Live-phase Spine.clr bond preserves positivity, dissolves below 4/r and ignites above 4/r to cosFloor",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_coupled_phase_clr_on_spine : NodeMeta :=
  { decl := ``coupled_phase_clr_on_spine, rung := 0, kind := .proven, root := .spine,
    title := "The coupled two-layer step advances phase by Spine.canonPhaseFlow and bond by Spine.clr at the live phase gap",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_coupled_phase_clr_gate : NodeMeta :=
  { decl := ``coupled_phase_clr_gate, rung := 0, kind := .proven, root := .rooted,
    title := "Coupled Adler phase and living Bessel CLR bond bifurcate at slot price and recover tails without reset",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_comp_is_spine_clr : NodeMeta :=
  { decl := ``comp_is_spine_clr, rung := 0, kind := .proven, root := .spine,
    title := "Every bond in the shared-cost competitive family obeys Spine.clr at the shared maintenance rate",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_comp_invariant : NodeMeta :=
  { decl := ``comp_invariant, rung := 0, kind := .proven, root := .rooted,
    title := "Shared-cost Spine.clr preserves strict positivity and total-bond capacity compCap across any finite candidate set",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_comp_frozen_and_zero_control : NodeMeta :=
  { decl := ``comp_frozen_and_zero_control, rung := 0, kind := .proven, root := .rooted,
    title := "Shared-cost competitive Spine.clr stays frozen at zero gain and zero seeds never self-ignite",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_comp_winner_takes_all : NodeMeta :=
  { decl := ``comp_winner_takes_all, rung := 0, kind := .proven, root := .rooted,
    title := "Under shared-cost Spine.clr with positive seeds in compCap, convergent nonnegative cosines, profitable leader and strict Bessel curvature margin, rivals vanish and the leader persists in [compWinFloor, compCap]",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_comp_reversible_takeover : NodeMeta :=
  { decl := ``comp_reversible_takeover, rung := 0, kind := .proven, root := .rooted,
    title := "With positive seeds in compCap, nonnegative cosines converging after any finite prefix, profitable new leader and strict Bessel curvature margin, shared-cost Spine.clr reverses dominance without reset",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_comp_abundant_coexistence : NodeMeta :=
  { decl := ``comp_abundant_coexistence, rung := 0, kind := .proven, root := .rooted,
    title := "At zero shared scarcity all individually profitable Spine.clr gates ignite and coexist simultaneously",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_comp_near_tie_coexistence : NodeMeta :=
  { decl := ``comp_near_tie_coexistence, rung := 0, kind := .proven, root := .rooted,
    title := "Inside the Bessel curvature band strictly ranked profitable rivals form an exact stationary coexistence equilibrium under shared-cost Spine.clr",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_unified_autonomous_witness : NodeMeta :=
  { decl := ``unified_autonomous_witness, rung := 0, kind := .proven, root := .rooted,
    title := "Driven cascade witness couples empirical valuation, Adler locking and shared-cost Spine.clr so B overtakes profitable incumbent A while both coexist at zero scarcity",
    paper := "DirectedMultiAttractorLearning.lean" }

def node_comp_switched_takeover_witness : NodeMeta :=
  { decl := ``comp_switched_takeover_witness, rung := 0, kind := .proven, root := .rooted,
    title := "Switched cascade witness crosses bond dominance from A to B on one driven Adler-CLR competitive system without reset",
    paper := "DirectedMultiAttractorLearning.lean" }

end Foundation.Rung0.DirectedMultiAttractorLearning.Autonomy
