/-
Rung 0 (substrate) — an executable-reference contract for finite-temperature EP.

`finiteTempEP` is exact for a finite Gibbs ensemble.  The production Rust hook instead
uses deterministic, finite-depth, zero-temperature settles, so treating that hook as a
runtime realization of `finiteTempEP` would compare different mathematical objects.

This file takes the smallest shared-carrier step: a two-state Gibbs system with a scalar
in-energy parameter `K`.  State 0 has local statistic -1, state 1 has local statistic
+1, and the coherence observable is

    u(K, i) = K * binarySpin(i).

The derivative `∂K u` is therefore exactly the local statistic used by the executable
reference in `certs/finite_gibbs_ep/finite_gibbs_ep_cert.py`.  `binaryFiniteTempEP`
instantiates the general kernel theorem on this concrete finite carrier.  A Lean
exporter serializes the computable carrier tables; the companion certificate consumes
them, tolerance-checks an independent floating Gibbs evaluator against a covariance
oracle and K finite differences, exercises a bounded streaming update, and runs
negative controls.  This does not identify Python `math.exp` with Lean's exact reals.

HONEST SCOPE: this is a finite-Fintype reference contract.  It proves no Rust, sparse,
f32, deterministic-settle, scheduler, continual-retention, language, or living-mind
conformance.  A finite nonzero nudge approximates the derivative; only its lambda -> 0
limit is identified by `finiteTempEP`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.FiniteTempEP

namespace Foundation.Rung0
open Foundation.Meta

/-- Computable integer table exported to the executable reference.  The real-valued
observable below is defined by casting this table, so the exporter and theorem cannot
silently choose different spins. -/
def binarySpinCode (i : Fin 2) : Int := if i = 0 then -1 else 1

/-- The local in-energy statistic for the two-state executable reference. -/
def binarySpin (i : Fin 2) : ℝ := (binarySpinCode i : ℝ)

/-- The exact coherence observable enumerated by the executable reference. -/
def binaryCoherence (K : ℝ) (i : Fin 2) : ℝ := K * binarySpin i

/-- Computable zero-one loss table exported to the executable reference. -/
def binaryTargetLossCode (target state : Fin 2) : Nat := if state = target then 0 else 1

/-- Zero-one task loss: zero on the requested state and one on the other state. -/
def binaryTargetLoss (target state : Fin 2) : ℝ := (binaryTargetLossCode target state : ℝ)

/-- Stable manifest labels emitted from Lean and checked by the Python adapter.  They
name the operations appearing definitionally in `binaryCoherence`, `gibbsMeanOf`, and
the loss-penalizing tilt used by `binaryFiniteTempEP`. -/
def finiteGibbsReferenceSchema : String := "foundation.finite-gibbs-reference.v1"
def finiteGibbsReferenceEnergyOp : String := "coherence=parameter*spin"
def finiteGibbsReferenceWeightOp : String := "weight=exp(beta*coherence)"
def finiteGibbsReferenceNudgeOp : String := "nudged_coherence=coherence-lambda*loss"

/-- Kernel checks for the exact table that the Lean exporter serializes. -/
theorem binaryReferenceTables :
    binarySpin (0 : Fin 2) = -1 ∧
    binarySpin (1 : Fin 2) = 1 ∧
    binaryTargetLoss (0 : Fin 2) 0 = 0 ∧
    binaryTargetLoss (0 : Fin 2) 1 = 1 ∧
    binaryTargetLoss (1 : Fin 2) 0 = 1 ∧
    binaryTargetLoss (1 : Fin 2) 1 = 0 := by
  norm_num [binarySpin, binarySpinCode, binaryTargetLoss, binaryTargetLossCode]

/-- The executable reference's local statistic really is `∂K u`, state by state. -/
theorem binaryCoherence_hasDerivAt (K₀ : ℝ) (i : Fin 2) :
    HasDerivAt (fun K => binaryCoherence K i) (binarySpin i) K₀ := by
  simpa [binaryCoherence] using (hasDerivAt_id K₀).mul_const (binarySpin i)

/-- **FINITE-GIBBS REFERENCE INSTANTIATION.**  On the concrete two-state carrier,
the K-gradient of expected zero-one loss equals the negated zero-nudge response of
the Gibbs mean of `binarySpin = ∂K u`.  This is a direct same-object instantiation
of `finiteTempEP`; it is not a theorem about deterministic fixed-point settling. -/
theorem binaryFiniteTempEP (β K₀ : ℝ) (target : Fin 2) :
    HasDerivAt
      (fun K => gibbsMeanOf β (binaryCoherence K) (binaryTargetLoss target))
      (-(deriv (fun lam => gibbsMeanOf β
        (fun i => binaryCoherence K₀ i - lam * binaryTargetLoss target i)
        binarySpin) 0)) K₀ := by
  exact finiteTempEP β binaryCoherence binarySpin (binaryTargetLoss target) K₀
    (binaryCoherence_hasDerivAt K₀)

/-- Decoded real-valued configuration admitted by the reference contract.  Runtime
adapters must additionally prove that source floats are finite before constructing it. -/
structure FiniteGibbsEPConfig where
  inverseTemperature : ℝ
  nudge : ℝ
  learningRate : ℝ
  lowerBound : ℝ
  upperBound : ℝ
  inverseTemperature_pos : 0 < inverseTemperature
  nudge_pos : 0 < nudge
  learningRate_pos : 0 < learningRate
  bounds_ordered : lowerBound < upperBound

/-- One bounded scalar descent write used by the executable streaming reference. -/
def finiteGibbsProjectedStep (cfg : FiniteGibbsEPConfig) (K gradient : ℝ) : ℝ :=
  max cfg.lowerBound (min cfg.upperBound (K - cfg.learningRate * gradient))

/-- Projection makes the lower bound unconditional. -/
theorem finiteGibbsProjectedStep_ge_lower (cfg : FiniteGibbsEPConfig) (K gradient : ℝ) :
    cfg.lowerBound ≤ finiteGibbsProjectedStep cfg K gradient := by
  exact le_max_left _ _

/-- Projection makes the upper bound unconditional. -/
theorem finiteGibbsProjectedStep_le_upper (cfg : FiniteGibbsEPConfig) (K gradient : ℝ) :
    finiteGibbsProjectedStep cfg K gradient ≤ cfg.upperBound := by
  exact max_le cfg.bounds_ordered.le (min_le_left _ _)

/-! ### Node records — same-object finite-Gibbs executable reference. -/

def node_binaryCoherence_hasDerivAt : NodeMeta :=
  { decl := ``binaryCoherence_hasDerivAt
    rung := 0
    kind := .proven
    root := .mathematics
    title := "FINITE-GIBBS REFERENCE LOCALITY: for the concrete two-state coherence u(K,i)=K*binarySpin(i), the executable local statistic binarySpin is exactly d u/dK state by state"
    paper := "docs/EP_RUNTIME_BRIDGE_FINITE_GIBBS_2026-07-17.md sections 4-6" }

def node_binaryFiniteTempEP : NodeMeta :=
  { decl := ``binaryFiniteTempEP
    rung := 0
    kind := .proven
    root := .mathematics
    title := "FINITE-GIBBS REFERENCE EP (EXACT DERIVATIVE): finiteTempEP instantiated on the executable two-state carrier; the expected-loss K derivative equals the negated zero-nudge response of the Gibbs mean of the local statistic. Reference only: no Rust, deterministic-settle, scheduler, retention, language, or mind conformance"
    paper := "docs/EP_RUNTIME_BRIDGE_FINITE_GIBBS_2026-07-17.md sections 4-7" }

def node_finiteGibbsProjectedStep_bounds : NodeMeta :=
  { decl := ``finiteGibbsProjectedStep_le_upper
    rung := 0
    kind := .proven
    root := .mathematics
    title := "FINITE-GIBBS REFERENCE PROJECTED WRITE: the scalar descent update is clamped to its declared upper bound (paired lower-bound theorem also proved). This is a real-arithmetic reference write, not the Rust sparse/f32 K_fast transaction"
    paper := "docs/EP_RUNTIME_BRIDGE_FINITE_GIBBS_2026-07-17.md sections 4-7" }

end Foundation.Rung0
