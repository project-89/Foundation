/-
Rung 0 — conditional bridge from the R24 value-current proxy to the directed
residual-power channel.

`FoldCurrentIntegrity` deliberately leaves the empirical seam open.  This module
makes the one-sided seam concrete for `nonreciprocalResidualPower`: the path's
measured residual power must be no larger than its value-current proxy, while the
native proxy must be no larger than the native residual power.  Only under those
two explicit premises does current-integrity dominance transfer to actual
residual power.

The relaxation conclusion uses `foldGroundedGap`, the exact minimum eigenvalue of
the decoder-grounded work operator.  It is not a full-graph Fiedler value.

Nothing here proves that a measured transformer value current satisfies either
bridge inequality, identifies transformers with Lohe dynamics, or promotes the
R24 receipt beyond its stated empirical scope.
-/
import Foundation.Rung0_Substrate.FoldCurrentIntegrity

namespace Foundation.Rung0
open Foundation.Meta

/-- The path-side bridge obligation: actual directed residual power is bounded
above by the measured value-current proxy. -/
def ResidualPowerBoundedByValueCurrent {n : ℕ} (s : FoldDepthState)
    (K : Fin n → Fin n → ℝ) (φ : EuclideanSpace ℝ (Fin n)) : Prop :=
  nonreciprocalResidualPower K φ ≤ foldValueCurrent s

/-- The native-side bridge obligation, with the opposite orientation needed for
a sound path-versus-native comparison. -/
def ValueCurrentBoundedByResidualPower {n : ℕ} (s : FoldDepthState)
    (K : Fin n → Fin n → ℝ) (φ : EuclideanSpace ℝ (Fin n)) : Prop :=
  foldValueCurrent s ≤ nonreciprocalResidualPower K φ

/-- The complete one-sided comparison bridge.  Its asymmetric directions are
intentional: together with proxy dominance they form a valid inequality chain.
This is an obligation for a concrete measurement map, not a global assumption. -/
structure ValueCurrentResidualPowerBridge {m n : ℕ}
    (path native : FoldDepthState)
    (Kp : Fin m → Fin m → ℝ) (φp : EuclideanSpace ℝ (Fin m))
    (Kn : Fin n → Fin n → ℝ) (φn : EuclideanSpace ℝ (Fin n)) : Prop where
  path_bound : ResidualPowerBoundedByValueCurrent path Kp φp
  native_bound : ValueCurrentBoundedByResidualPower native Kn φn

/-- No greater disruptive injection means only the stated signed
`nonreciprocalResidualPower` ordering. -/
def DisruptiveInjectionNoGreater {m n : ℕ}
    (Kp : Fin m → Fin m → ℝ) (φp : EuclideanSpace ℝ (Fin m))
    (Kn : Fin n → Fin n → ℝ) (φn : EuclideanSpace ℝ (Fin n)) : Prop :=
  nonreciprocalResidualPower Kp φp ≤ nonreciprocalResidualPower Kn φn

/-- No weaker grounded relaxation uses the decoder-grounded gap already exposed
by `FoldCurrentIntegrity`. -/
def GroundedRelaxationNoWeaker (path native : FoldDepthState) : Prop :=
  foldGroundedGap native ≤ foldGroundedGap path

/-- **CONDITIONAL VALUE-CURRENT BRIDGE.**  If the two model-specific bridge
inequalities hold, `CurrentIntegrityDominates` yields both no greater signed
directed residual-power injection and no weaker decoder-grounded relaxation.

The theorem does not establish either bridge premise. -/
theorem currentIntegrityDominates_residualPower_groundedRelaxation {m n : ℕ}
    (path native : FoldDepthState)
    (Kp : Fin m → Fin m → ℝ) (φp : EuclideanSpace ℝ (Fin m))
    (Kn : Fin n → Fin n → ℝ) (φn : EuclideanSpace ℝ (Fin n))
    (hdom : CurrentIntegrityDominates path native)
    (hbridge : ValueCurrentResidualPowerBridge path native Kp φp Kn φn) :
    DisruptiveInjectionNoGreater Kp φp Kn φn ∧
      GroundedRelaxationNoWeaker path native := by
  rcases hdom with ⟨hcurrent, hgap⟩
  rcases hbridge with ⟨hpath, hnative⟩
  exact ⟨hpath.trans (hcurrent.trans hnative), hgap⟩

/-! ## Theorem-graph registration -/

def node_currentIntegrityDominates_residualPower_groundedRelaxation : NodeMeta :=
  { decl := ``currentIntegrityDominates_residualPower_groundedRelaxation,
    rung := 0,
    kind := .proven, root := .unrooted,
    title := "conditional value-current/residual-power bridge: explicit one-sided model premises plus CurrentIntegrityDominates imply no greater signed disruptive injection and no weaker decoder-grounded relaxation",
    paper := "LMHYP-0027; RSCH-3c0bf946b459b584012d; bridge premises remain model-specific" }

end Foundation.Rung0
