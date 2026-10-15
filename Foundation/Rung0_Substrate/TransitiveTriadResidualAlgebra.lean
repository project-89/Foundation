/-
Rung 0 — exact residual-power algebra for a directed transitive triad.

R28 external evidence (commit `b56dae71e74a8ba38e726401cef985210facdda4`) motivated the
definitions but receives no theorem credit.  This file proves only real-algebra identities for
supplied currents and phases.  It neither rescues R27 nor chooses a threshold or replacement law.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0

open Foundation.Meta

/-- Directed bond current with supplied amplitude and oriented phase difference. -/
noncomputable def triadBondCurrent (amplitude θsource θtarget : ℝ) : ℝ :=
  amplitude * Real.sin (θtarget - θsource)

/-- The serial imbalance of the `0→1→2` chain. -/
def triadSerialImbalance (I01 I12 : ℝ) : ℝ := I01 - I12

/-- The directed transitive-triad residual-power coordinate. -/
def transitiveTriadResidualPower (I01 I12 I02 : ℝ) : ℝ :=
  I02 * triadSerialImbalance I01 I12

/-- Exact R28 closed form `P = I02 * (I01 - I12)`. -/
theorem transitiveTriadResidualPower_closedForm (I01 I12 I02 : ℝ) :
    transitiveTriadResidualPower I01 I12 I02 = I02 * (I01 - I12) := by
  rfl

/-- A chain without bypass has degenerate residual power. -/
theorem transitiveTriadResidualPower_noBypass (I01 I12 : ℝ) :
    transitiveTriadResidualPower I01 I12 0 = 0 := by
  simp [transitiveTriadResidualPower]

/-- A serially balanced chain has degenerate residual power. -/
theorem transitiveTriadResidualPower_serialBalanced (I I02 : ℝ) :
    transitiveTriadResidualPower I I I02 = 0 := by
  simp [transitiveTriadResidualPower, triadSerialImbalance]

/-- Common phase rotation leaves every directed triad bond current invariant. -/
theorem triadBondCurrent_commonRotation (a θi θj c : ℝ) :
    triadBondCurrent a (θi + c) (θj + c) = triadBondCurrent a θi θj := by
  unfold triadBondCurrent
  rw [show θj + c - (θi + c) = θj - θi by ring]

/-- Phase-instantiated triad residual power is common-rotation invariant. -/
theorem transitiveTriadResidualPower_commonRotation
    (a01 a12 a02 θ0 θ1 θ2 c : ℝ) :
    transitiveTriadResidualPower
        (triadBondCurrent a01 (θ0 + c) (θ1 + c))
        (triadBondCurrent a12 (θ1 + c) (θ2 + c))
        (triadBondCurrent a02 (θ0 + c) (θ2 + c)) =
      transitiveTriadResidualPower
        (triadBondCurrent a01 θ0 θ1)
        (triadBondCurrent a12 θ1 θ2)
        (triadBondCurrent a02 θ0 θ2) := by
  simp only [triadBondCurrent_commonRotation]

/-- The midpoint product identity underlying the serial/bypass arm decomposition. -/
theorem product_armDifference_midpoint (Bn Bp Sn Sp : ℝ) :
    Bn * Sn - Bp * Sp =
      ((Bn + Bp) / 2) * (Sn - Sp) + ((Sn + Sp) / 2) * (Bn - Bp) := by
  ring

noncomputable def serialArmChannel (Bn Bp Sn Sp : ℝ) : ℝ :=
  ((Bn + Bp) / 2) * (Sn - Sp)

noncomputable def bypassArmChannel (Bn Bp Sn Sp : ℝ) : ℝ :=
  ((Sn + Sp) / 2) * (Bn - Bp)

/-- Exact native-minus-path decomposition into serial and bypass channels. -/
theorem transitiveTriad_armDifference_decomposition
    (I01n I12n I02n I01p I12p I02p : ℝ) :
    transitiveTriadResidualPower I01n I12n I02n -
        transitiveTriadResidualPower I01p I12p I02p =
      serialArmChannel I02n I02p
          (triadSerialImbalance I01n I12n) (triadSerialImbalance I01p I12p) +
        bypassArmChannel I02n I02p
          (triadSerialImbalance I01n I12n) (triadSerialImbalance I01p I12p) := by
  exact product_armDifference_midpoint I02n I02p
    (triadSerialImbalance I01n I12n) (triadSerialImbalance I01p I12p)

def node_transitiveTriadResidualPower_closedForm : NodeMeta :=
  { decl := ``transitiveTriadResidualPower_closedForm, rung := 0, kind := .proven, root := .unrooted,
    title := "Directed transitive-triad residual power has exact supplied-current form P = I02*(I01-I12)",
    paper := "R28 selection autopsy b56dae71e; evidence-only motivation" }

def node_transitiveTriadResidualPower_commonRotation : NodeMeta :=
  { decl := ``transitiveTriadResidualPower_commonRotation, rung := 0, kind := .proven, root := .unrooted,
    title := "Phase-instantiated transitive-triad residual power is invariant under a common rotation",
    paper := "R28 selection autopsy b56dae71e; evidence-only motivation" }

def node_transitiveTriad_armDifference_decomposition : NodeMeta :=
  { decl := ``transitiveTriad_armDifference_decomposition, rung := 0, kind := .proven, root := .unrooted,
    title := "Native-minus-path triad residual power splits exactly into midpoint serial and bypass channels",
    paper := "R28 selection autopsy b56dae71e; evidence-only motivation" }

end Foundation.Rung0
