/-
Rung 0 (substrate) — the first ENGINE/RUNTIME BRIDGE packet.

This file deliberately proves a CONTRACT, not Rust conformance.

There are three small atoms:

1. `EngineEnergySnapshot` is the mathematical decoding boundary for the phase-only
   `HighPerfLattice`: decoded phase radians plus the non-negative, in-energy coupling.
   Its oscillator refinement fixes amplitude to one, matching the frozen-amplitude
   Kuramoto model.  The non-negativity and optional reciprocity premises are explicit;
   no theorem here says a particular Rust buffer satisfies them.

2. `centeredFiniteEP_decomposition` separates an observed finite-settle centered
   contrast into the desired exact gradient, finite-nudge error, and settle error.
   `centeredSettleError_abs_le` gives the elementary amplification bound.  Neither
   theorem proves that the errors are small; a runtime certificate must supply those
   premises for each measurement.

3. `epMeasurementState` / `epUpdateState` are a typed scheduler specification.  Every
   free, positive-beta, and negative-beta measurement has directed overlays and K_succ
   off and freezes every parameter block; only the reciprocal fast energy coupling is
   trainable in the subsequent update state.  Phase trajectories are dynamical state,
   not a parameter block, and may settle during measurement.  No theorem here claims
   the Rust scheduler refines this specification.

HONEST STATUS: all recorded declarations are kernel-proven conditional structural
facts.  Runtime conformance, finite-depth EP parity, settling accuracy, and language or
continual-learning capability remain open.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Primitives
import Foundation.Rung0_Substrate.Kuramoto

namespace Foundation.Rung0
open Foundation.Meta

/-! ## 1. Typed phase/coupling refinement boundary -/

/-- Mathematical snapshot decoded from a phase-only engine.

`phaseRadians` is the real-number decoding of the active phase buffer.  `energyCoupling`
is the assembled coupling used by the reciprocal energy model, with absent graph edges
represented by zero.  A concrete engine adapter must prove `energyCoupling_nonneg`; this
structure does not manufacture that fact from floating-point bytes. -/
structure EngineEnergySnapshot (V : Type*) where
  phaseRadians : V → ℝ
  energyCoupling : V → V → ℝ
  energyCoupling_nonneg : ∀ i j, 0 ≤ energyCoupling i j

namespace EngineEnergySnapshot

/-- Refine one phase-only engine site to the Foundation oscillator carrier.  Amplitude
is fixed to one: the current `HighPerfLattice` is a frozen-amplitude phase engine. -/
noncomputable def toOscillator {V : Type*} (s : EngineEnergySnapshot V) (i : V) : Oscillator :=
  { phase := Real.Angle.coe (s.phaseRadians i)
    amp := 1 }

/-- Refine the decoded in-energy coupling to Foundation's non-negative coupling carrier. -/
def toCoupling {V : Type*} (s : EngineEnergySnapshot V) : Coupling V :=
  fun i j => ⟨s.energyCoupling i j, s.energyCoupling_nonneg i j⟩

/-- Optional EP eligibility premise: the decoded in-energy coupling is reciprocal.
It is intentionally separate from `EngineEnergySnapshot`, because non-negative directed
couplings are valid Foundation carriers even though they do not meet the energy-based EP
contract. -/
def Reciprocal {V : Type*} (s : EngineEnergySnapshot V) : Prop :=
  ∀ i j, s.energyCoupling i j = s.energyCoupling j i

/-- The refinement preserves exactly the decoded phase and coupling and makes the
frozen-amplitude choice visible.  This is a carrier theorem only, not an engine adapter. -/
theorem refinement_preserves_carriers {V : Type*} (s : EngineEnergySnapshot V) (i j : V) :
    (s.toOscillator i).phase = Real.Angle.coe (s.phaseRadians i) ∧
      (s.toOscillator i).amp = 1 ∧
      (((s.toCoupling i j : NNReal) : ℝ) = s.energyCoupling i j) := by
  exact ⟨rfl, rfl, rfl⟩

/-- An explicitly reciprocal decoded engine coupling remains reciprocal after refinement. -/
theorem refinement_reciprocal {V : Type*} (s : EngineEnergySnapshot V)
    (h : s.Reciprocal) (i j : V) : s.toCoupling i j = s.toCoupling j i := by
  apply NNReal.eq
  exact h i j

/-- Coupling matrix for Foundation's **double-summed** `kuramotoEnergy`.  The
runtime stores one raw coupling on each directed half-edge and computes one neighbor
sum per site.  Foundation's reciprocal double sum contributes both `(i,j)` and `(j,i)`
to the gradient, so matching the runtime drift requires `K_Lean = K_runtime / 2`.

This definition is distinct from the value-preserving carrier `toCoupling`: it fixes an
energy/dynamics normalization, not the meaning of the primitive carrier. -/
noncomputable def toKuramotoMatrix {V : Type*} (s : EngineEnergySnapshot V) : V → V → ℝ :=
  fun i j => s.energyCoupling i j / 2

/-- Mathematical real-arithmetic drift implemented by one reciprocal runtime neighbor
sum.  This is not floating-point execution semantics. -/
noncomputable def runtimeKuramotoDriftAt {n : ℕ} (s : EngineEnergySnapshot (Fin n))
    (φ : EuclideanSpace ℝ (Fin n)) (i : Fin n) : ℝ :=
  ∑ j, s.energyCoupling i j * Real.sin (φ j - φ i)

/-- **Factor-of-two dynamics bridge.**  Under exact reciprocity, the runtime's
single neighbor sum equals the negative coordinate of Foundation's `kuramotoGrad`
when the Lean energy matrix is the half-scaled runtime matrix.

Without the `/2`, Foundation's double-summed energy produces twice the runtime drift.
The theorem compares real mathematical formulas; a concrete sparse/f32 adapter and time
step refinement remain separate obligations. -/
theorem runtimeKuramotoDriftAt_eq_neg_kuramotoGrad {n : ℕ}
    (s : EngineEnergySnapshot (Fin n)) (h : s.Reciprocal)
    (φ : EuclideanSpace ℝ (Fin n)) (k : Fin n) :
    s.runtimeKuramotoDriftAt φ k = -(kuramotoGrad s.toKuramotoMatrix φ) k := by
  change s.runtimeKuramotoDriftAt φ k =
    -(EuclideanSpace.proj k) (kuramotoGrad s.toKuramotoMatrix φ)
  simp only [kuramotoGrad, toKuramotoMatrix, runtimeKuramotoDriftAt, map_sum,
    ContinuousLinearMap.map_smul, ContinuousLinearMap.map_sub,
    EuclideanSpace.coe_proj, PiLp.single_apply 2 ℝ, smul_eq_mul]
  simp [mul_sub, Finset.sum_sub_distrib]
  have hfirst :
      (∑ x, s.energyCoupling x k / 2 * Real.sin (φ x - φ k)) =
        ∑ x, s.energyCoupling k x / 2 * Real.sin (φ x - φ k) := by
    refine Finset.sum_congr rfl (fun x _ => ?_)
    rw [h x k]
  have hsecond :
      (∑ x, s.energyCoupling k x / 2 * Real.sin (φ k - φ x)) =
        ∑ x, -(s.energyCoupling k x / 2 * Real.sin (φ x - φ k)) := by
    refine Finset.sum_congr rfl (fun x _ => ?_)
    rw [show φ k - φ x = -(φ x - φ k) by ring, Real.sin_neg]
    ring
  rw [hfirst, hsecond, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl (fun x _ => ?_)
  ring

end EngineEnergySnapshot

/-! ## 2. Centered finite-time EP: exact error accounting -/

/-- The sign convention used by the committed Rust EP probe:
`(observable_minus - observable_plus) / (2 * nudge)`.

The two arguments are named, not inferred: swapping them reverses the estimate. -/
noncomputable def centeredEPContrast {E : Type*} (nudge : ℝ)
    (observedMinus observedPlus : E → ℝ) (e : E) : ℝ :=
  (observedMinus e - observedPlus e) / (2 * nudge)

/-- Error caused only by finite settling: observed centered contrast minus the centered
contrast at the nominated exact equilibria, at the same finite nudge. -/
noncomputable def centeredSettleError {E : Type*} (nudge : ℝ)
    (observedMinus observedPlus equilibriumMinus equilibriumPlus : E → ℝ) (e : E) : ℝ :=
  centeredEPContrast nudge observedMinus observedPlus e -
    centeredEPContrast nudge equilibriumMinus equilibriumPlus e

/-- Error caused by using a finite symmetric nudge even after exact settling.  This is
the equilibrium centered contrast minus the nominated exact zero-nudge gradient. -/
noncomputable def centeredNudgeError {E : Type*} (nudge : ℝ)
    (equilibriumMinus equilibriumPlus exactGradient : E → ℝ) (e : E) : ℝ :=
  centeredEPContrast nudge equilibriumMinus equilibriumPlus e - exactGradient e

/-- **Centered finite-time EP decomposition.**  The observed estimator is exactly

`exact gradient + finite-nudge error + finite-settle error`.

This theorem performs honest bookkeeping.  It does not assert that either error is small,
that a settle converged, or that `exactGradient` is the derivative from `finiteTempEP`. -/
theorem centeredFiniteEP_decomposition {E : Type*} (nudge : ℝ)
    (observedMinus observedPlus equilibriumMinus equilibriumPlus exactGradient : E → ℝ)
    (e : E) :
    centeredEPContrast nudge observedMinus observedPlus e =
      exactGradient e +
        centeredNudgeError nudge equilibriumMinus equilibriumPlus exactGradient e +
        centeredSettleError nudge observedMinus observedPlus equilibriumMinus equilibriumPlus e := by
  simp only [centeredNudgeError, centeredSettleError]
  ring

/-- **Finite-settle amplification bound for the centered estimator.**  If each of the
plus/minus observables is within its nominated settle tolerance of the exact-equilibrium
observable and `nudge > 0`, then

`|settle error| <= (epsMinus + epsPlus) / (2*nudge)`.

The `1/nudge` factor is exposed rather than hidden.  Symmetric nudging cancels common-mode
settle error only when the two signed branches actually share it; this general bound makes
no such extra assumption. -/
theorem centeredSettleError_abs_le {E : Type*} (nudge epsMinus epsPlus : ℝ)
    (observedMinus observedPlus equilibriumMinus equilibriumPlus : E → ℝ) (e : E)
    (hnudge : 0 < nudge)
    (hminus : |observedMinus e - equilibriumMinus e| ≤ epsMinus)
    (hplus : |observedPlus e - equilibriumPlus e| ≤ epsPlus) :
    |centeredSettleError nudge observedMinus observedPlus equilibriumMinus equilibriumPlus e| ≤
      (epsMinus + epsPlus) / (2 * nudge) := by
  have hden : 0 < 2 * nudge := mul_pos (by norm_num) hnudge
  have hrearrange :
      centeredSettleError nudge observedMinus observedPlus equilibriumMinus equilibriumPlus e =
        ((observedMinus e - equilibriumMinus e) -
          (observedPlus e - equilibriumPlus e)) / (2 * nudge) := by
    simp only [centeredSettleError, centeredEPContrast]
    field_simp
    ring
  rw [hrearrange, abs_div, abs_of_pos hden]
  apply (div_le_div_iff_of_pos_right hden).2
  calc
    |(observedMinus e - equilibriumMinus e) -
        (observedPlus e - equilibriumPlus e)|
        ≤ |observedMinus e - equilibriumMinus e| +
            |observedPlus e - equilibriumPlus e| :=
          abs_sub _ _
    _ ≤ epsMinus + epsPlus := add_le_add hminus hplus

/-! ## 3. EP scheduler specification -/

/-- The three measurements in a centered EP probe. -/
inductive EPMeasurementPhase where
  | free
  | nudgedPlus
  | nudgedMinus
  deriving Repr, DecidableEq

/-- Parameter blocks whose write permissions matter during the EP window.
The evolving oscillator phases are deliberately absent: they are dynamical state and must
move while settling, not trainable parameters written by the learning rule. -/
inductive EPParameterBlock where
  | energyFast
  | energySlow
  | directedOverlay
  | successor
  | naturalFrequency
  | clampAndTarget
  | readout
  deriving Repr, DecidableEq

/-- Scheduler-visible write disposition for one parameter block. -/
inductive EPBlockAccess where
  | frozen
  | trainable
  deriving Repr, DecidableEq

/-- Minimal scheduler state required by the formal EP contract. -/
structure EPSchedulerState where
  measurement : Option EPMeasurementPhase
  directedOverlayActive : Bool
  kSuccActive : Bool
  parameterAccess : EPParameterBlock → EPBlockAccess

/-- Canonical free or signed-nudge measurement state: every parameter block is frozen,
and both directed actuation channels are off. -/
def epMeasurementState (phase : EPMeasurementPhase) : EPSchedulerState :=
  { measurement := some phase
    directedOverlayActive := false
    kSuccActive := false
    parameterAccess := fun _ => .frozen }

/-- Canonical learning-write state after all three measurements: only reciprocal
`K_fast` is trainable.  The directed overlay and successor memory stay frozen/off. -/
def epUpdateState : EPSchedulerState :=
  { measurement := none
    directedOverlayActive := false
    kSuccActive := false
    parameterAccess := fun block =>
      if block = .energyFast then .trainable else .frozen }

/-- The measurement invariant holds for **every** constructor: free, +nudge, and
-nudge all have directed overlays and K_succ off, and no parameter writer is enabled. -/
theorem epMeasurementState_safe (phase : EPMeasurementPhase) :
    (epMeasurementState phase).directedOverlayActive = false ∧
      (epMeasurementState phase).kSuccActive = false ∧
      ∀ block, (epMeasurementState phase).parameterAccess block = .frozen := by
  exact ⟨rfl, rfl, fun _ => rfl⟩

/-- The update-state partition is exact: a parameter block is trainable iff it is the
reciprocal fast energy coupling.  Thus K_slow, directed overlay, K_succ, natural
frequency, clamp/target, and readout are all frozen in this first bridge contract. -/
theorem epUpdateState_trainable_iff (block : EPParameterBlock) :
    epUpdateState.parameterAccess block = .trainable ↔ block = .energyFast := by
  cases block <;> simp [epUpdateState]

/-! ### Node records — conditional runtime bridge, Rung 0. -/

def node_engineRefinement_preserves_carriers : NodeMeta :=
  { decl := ``EngineEnergySnapshot.refinement_preserves_carriers
    rung := 0
    kind := .proven
    root := .controller
    title := "ENGINE REFINEMENT CARRIER: decoded phase radians map to Real.Angle, the phase-only engine maps to unit-amplitude Oscillator, and an explicitly non-negative decoded in-energy field maps value-preservingly to Coupling. This is a typed decoding boundary, NOT Rust conformance"
    paper := "docs/EP_RUNTIME_BRIDGE_FORMAL_2026-07-11.md section 2; docs/EP_ENGINE_PORT_SPEC_2026-07-05.md" }

def node_engineRefinement_reciprocal : NodeMeta :=
  { decl := ``EngineEnergySnapshot.refinement_reciprocal
    rung := 0
    kind := .proven
    root := .controller
    title := "ENGINE REFINEMENT RECIPROCITY (CONDITIONAL): if the decoded in-energy coupling satisfies K_ij=K_ji, its Foundation Coupling refinement remains reciprocal. The premise must be certified by a concrete adapter/runtime receipt"
    paper := "docs/EP_RUNTIME_BRIDGE_FORMAL_2026-07-11.md section 2; EP_ENGINE_PORT_SPEC guard c" }

def node_runtimeKuramotoDriftAt_eq_neg_kuramotoGrad : NodeMeta :=
  { decl := ``EngineEnergySnapshot.runtimeKuramotoDriftAt_eq_neg_kuramotoGrad
    rung := 0
    kind := .proven
    root := .rooted
    title := "ENGINE DYNAMICS NORMALIZATION (CONDITIONAL): for an exactly reciprocal decoded runtime matrix, the single-neighbor-sum drift equals -kuramotoGrad at K_Lean=K_runtime/2. The half is required because Foundation kuramotoEnergy double-sums (i,j); sparse/f32/time-step conformance remains open"
    paper := "docs/EP_RUNTIME_BRIDGE_FORMAL_2026-07-11.md section 2; factor-of-two refinement audit 2026-07-11" }

def node_centeredFiniteEP_decomposition : NodeMeta :=
  { decl := ``centeredFiniteEP_decomposition
    rung := 0
    kind := .proven
    root := .controller
    title := "CENTERED FINITE-TIME EP ACCOUNTING: observed (M_minus-M_plus)/(2*nudge) = exact gradient + finite-nudge error + finite-settle error. Pure exact decomposition; it proves neither error is small nor engine parity"
    paper := "docs/EP_RUNTIME_BRIDGE_FORMAL_2026-07-11.md section 3; EP_BOUNDS_2026-07-03.md section 1.5" }

def node_centeredSettleError_abs_le : NodeMeta :=
  { decl := ``centeredSettleError_abs_le
    rung := 0
    kind := .proven
    root := .controller
    title := "CENTERED SETTLE-ERROR BOUND: per-sign settle errors eps_minus/eps_plus imply |E_settle| <= (eps_minus+eps_plus)/(2*nudge) for nudge>0. Exposes the 1/nudge amplification; smallness remains a runtime premise"
    paper := "docs/EP_RUNTIME_BRIDGE_FORMAL_2026-07-11.md section 3; EP_BOUNDS_2026-07-03.md section 1.3/1.5" }

def node_epMeasurementState_safe : NodeMeta :=
  { decl := ``epMeasurementState_safe
    rung := 0
    kind := .proven
    root := .controller
    title := "EP MEASUREMENT SCHEDULER CONTRACT: every free, positive-nudge, and negative-nudge measurement state has directed overlays OFF, K_succ OFF, and every parameter block frozen. Oscillator phase remains evolving dynamical state; Rust refinement is not asserted"
    paper := "docs/EP_RUNTIME_BRIDGE_FORMAL_2026-07-11.md section 4; EP_ENGINE_PORT_SPEC guards b/c" }

def node_epUpdateState_trainable_iff : NodeMeta :=
  { decl := ``epUpdateState_trainable_iff
    rung := 0
    kind := .proven
    root := .controller
    title := "EP UPDATE PARTITION: a parameter block is trainable iff it is reciprocal energy K_fast; K_slow, directed overlay, K_succ, natural frequency, clamp/target, and readout stay frozen in the first bridge contract"
    paper := "docs/EP_RUNTIME_BRIDGE_FORMAL_2026-07-11.md section 4; EP_ENGINE_PORT_SPEC section 2 step 6" }

end Foundation.Rung0
