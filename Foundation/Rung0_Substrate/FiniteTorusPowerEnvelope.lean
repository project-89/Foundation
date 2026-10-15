import Foundation.Rung0_Substrate.GreenLog
import Foundation.Rung0_Substrate.McBryanSpencer
import Foundation.Meta

/-!
# Finite-torus Green power envelopes

This module closes the algebraic part of the spatial power-law bridge without pretending that
the two missing analytic steps have already been formalized.

`GreenLog.lean` proves a modewise sandwich between the lattice Green sum and its continuum-symbol
counterpart.  Here we:

* package the nonzero modes of a finite square torus, including their Brillouin-zone and mode-count
  certificates;
* preserve the physical `1 / L^2` normalization through the Green sandwich;
* take the still-missing continuum logarithm as an explicit `ContinuumLogBandReceipt`;
* derive a two-sided finite-window power envelope for the exact Green kernel
  `exp (-G_L(x) / K)`;
* derive only an upper power envelope for a cosine-XY correlation when a separate
  `SpatialCorrelationGreenReceipt` is supplied.

The latter receipt is where the McBryan--Spencer contour translation and optimal Green-profile
choice live.  `McBryanSpencer.lean` proves the finite-volume inequality conditional on the contour
identity, but the contour identity, the profile-to-Green Dirichlet identity, the exact Fourier
identification with `(-Delta)^{-1}`, and the continuum log estimate are not manufactured here.

Consequently this file proves a power *envelope*, not a BKT transition, not a matching lower bound
for the cosine-XY correlation, and not task memory.
-/

namespace Foundation.Rung0.FiniteTorusPowerEnvelope

open Foundation.Rung0 Real
open Foundation.Meta
open scoped BigOperators

noncomputable section

/-- Certified nonzero Fourier-mode data for a finite square torus of side `L`.

The structure deliberately requires the mode enumeration and all zero-mode/Brillouin facts as
data.  Constructing it from the concrete group `(ZMod L)^2`, and proving that its spectral sum is
the inverse graph-Laplacian Green difference, remain separate Fourier-analysis obligations. -/
structure CertifiedFiniteTorusModes (ι : Type*) where
  sideLength : ℕ
  sideLength_pos : 0 < sideLength
  modes : Finset ι
  momentum : ι → ℝ × ℝ
  mode_count : modes.card + 1 = sideLength ^ 2
  symbol_pos : ∀ i ∈ modes,
    0 < latticeSymbol (momentum i).1 (momentum i).2
  brillouin_first : ∀ i ∈ modes, |(momentum i).1| ≤ π
  brillouin_second : ∀ i ∈ modes, |(momentum i).2| ≤ π
  normSq_pos : ∀ i ∈ modes,
    0 < (momentum i).1 ^ 2 + (momentum i).2 ^ 2

/-- The positive physical volume `L^2` of the finite square torus. -/
def torusVolume {ι : Type*} (system : CertifiedFiniteTorusModes ι) : ℝ :=
  (system.sideLength : ℝ) ^ 2

theorem torusVolume_pos {ι : Type*} (system : CertifiedFiniteTorusModes ι) :
    0 < torusVolume system := by
  unfold torusVolume
  have hside : 0 < (system.sideLength : ℝ) := by
    exact_mod_cast system.sideLength_pos
  exact pow_pos hside 2

/-- The normalized lattice Green difference represented by the certified finite mode sum. -/
def normalizedGreenDiff {ι : Type*} (system : CertifiedFiniteTorusModes ι)
    (x : ℝ × ℝ) : ℝ :=
  greenDiff system.modes system.momentum x / torusVolume system

/-- The normalized continuum-symbol comparison sum on the same finite mode set. -/
def normalizedContinuumDiff {ι : Type*} (system : CertifiedFiniteTorusModes ι)
    (x : ℝ × ℝ) : ℝ :=
  (∑ i ∈ system.modes,
      (1 - Real.cos ((system.momentum i).1 * x.1 +
        (system.momentum i).2 * x.2)) /
        ((system.momentum i).1 ^ 2 + (system.momentum i).2 ^ 2)) /
    torusVolume system

theorem normalizedGreenDiff_nonneg {ι : Type*}
    (system : CertifiedFiniteTorusModes ι) (x : ℝ × ℝ) :
    0 ≤ normalizedGreenDiff system x := by
  exact div_nonneg
    (greenDiff_nonneg system.modes system.momentum x system.symbol_pos)
    (torusVolume_pos system).le

/-- The `1/L^2`-normalized finite-torus Green sum still dominates the continuum-symbol sum. -/
theorem normalizedGreenDiff_ge_continuum {ι : Type*}
    (system : CertifiedFiniteTorusModes ι) (x : ℝ × ℝ) :
    normalizedContinuumDiff system x ≤ normalizedGreenDiff system x := by
  unfold normalizedContinuumDiff normalizedGreenDiff
  exact (div_le_div_iff_of_pos_right (torusVolume_pos system)).2
    (greenDiff_ge_continuum system.modes system.momentum x system.symbol_pos)

/-- The normalized finite-torus Green sum is at most `pi^2/4` times its continuum-symbol sum. -/
theorem normalizedGreenDiff_le_continuum {ι : Type*}
    (system : CertifiedFiniteTorusModes ι) (x : ℝ × ℝ) :
    normalizedGreenDiff system x ≤
      π ^ 2 / 4 * normalizedContinuumDiff system x := by
  have hraw := greenDiff_le_continuum system.modes system.momentum x
    system.symbol_pos system.brillouin_first system.brillouin_second system.normSq_pos
  unfold normalizedContinuumDiff normalizedGreenDiff
  calc
    greenDiff system.modes system.momentum x / torusVolume system ≤
        (π ^ 2 / 4 *
          (∑ i ∈ system.modes,
            (1 - Real.cos ((system.momentum i).1 * x.1 +
              (system.momentum i).2 * x.2)) /
              ((system.momentum i).1 ^ 2 + (system.momentum i).2 ^ 2))) /
          torusVolume system :=
      (div_le_div_iff_of_pos_right (torusVolume_pos system)).2 hraw
    _ = π ^ 2 / 4 *
        ((∑ i ∈ system.modes,
          (1 - Real.cos ((system.momentum i).1 * x.1 +
            (system.momentum i).2 * x.2)) /
            ((system.momentum i).1 ^ 2 + (system.momentum i).2 ^ 2)) /
          torusVolume system) := by ring

/-- The honest finite-size scaling window: separation is at least one lattice spacing and no more
than half the torus circumference. -/
def InScalingWindow {ι : Type*} (system : CertifiedFiniteTorusModes ι) (r : ℝ) : Prop :=
  1 ≤ r ∧ 2 * r ≤ system.sideLength

theorem separation_pos_of_inScalingWindow {ι : Type*}
    {system : CertifiedFiniteTorusModes ι} {r : ℝ}
    (hwindow : InScalingWindow system r) : 0 < r :=
  lt_of_lt_of_le zero_lt_one hwindow.1

/-- The missing continuum logarithm, exposed as a finite-window receipt.

This is the exact seam not supplied by `GreenLog.lean`: proving such bounds uniformly for the
concrete torus mode family, with controlled defects and the desired `1/(2*pi)` leading constant,
requires the discrete-potential-theory/Riemann-sum argument absent from mathlib. -/
structure ContinuumLogBandReceipt {ι X : Type*}
    (system : CertifiedFiniteTorusModes ι)
    (location : X → ℝ × ℝ) (separation : X → ℝ) where
  lowerCoefficient : ℝ
  upperCoefficient : ℝ
  lowerDefect : ℝ
  upperDefect : ℝ
  lowerCoefficient_nonneg : 0 ≤ lowerCoefficient
  upperCoefficient_nonneg : 0 ≤ upperCoefficient
  lowerDefect_nonneg : 0 ≤ lowerDefect
  upperDefect_nonneg : 0 ≤ upperDefect
  lower : ∀ point,
    InScalingWindow system (separation point) →
      lowerCoefficient * Real.log (separation point) - lowerDefect ≤
        normalizedContinuumDiff system (location point)
  upper : ∀ point,
    InScalingWindow system (separation point) →
      normalizedContinuumDiff system (location point) ≤
        upperCoefficient * Real.log (separation point) + upperDefect

/-- A finite-window logarithmic band for the normalized lattice Green difference. -/
structure GreenLogBandReceipt {ι X : Type*}
    (system : CertifiedFiniteTorusModes ι)
    (location : X → ℝ × ℝ) (separation : X → ℝ) where
  lowerCoefficient : ℝ
  upperCoefficient : ℝ
  lowerDefect : ℝ
  upperDefect : ℝ
  lowerCoefficient_nonneg : 0 ≤ lowerCoefficient
  upperCoefficient_nonneg : 0 ≤ upperCoefficient
  lowerDefect_nonneg : 0 ≤ lowerDefect
  upperDefect_nonneg : 0 ≤ upperDefect
  lower : ∀ point,
    InScalingWindow system (separation point) →
      lowerCoefficient * Real.log (separation point) - lowerDefect ≤
        normalizedGreenDiff system (location point)
  upper : ∀ point,
    InScalingWindow system (separation point) →
      normalizedGreenDiff system (location point) ≤
        upperCoefficient * Real.log (separation point) + upperDefect

/-- Compose the kernel-certified lattice-symbol sandwich with the explicitly supplied continuum
logarithm.  The lower constant survives unchanged; the current coarse upper pinch costs `pi^2/4`.
An exact matching `1/(2*pi)` coefficient on both sides needs the sharper lattice asymptotic. -/
def ContinuumLogBandReceipt.toGreenLogBand
    {ι X : Type*} {system : CertifiedFiniteTorusModes ι}
    {location : X → ℝ × ℝ} {separation : X → ℝ}
    (receipt : ContinuumLogBandReceipt system location separation) :
    GreenLogBandReceipt system location separation where
  lowerCoefficient := receipt.lowerCoefficient
  upperCoefficient := π ^ 2 / 4 * receipt.upperCoefficient
  lowerDefect := receipt.lowerDefect
  upperDefect := π ^ 2 / 4 * receipt.upperDefect
  lowerCoefficient_nonneg := receipt.lowerCoefficient_nonneg
  upperCoefficient_nonneg := mul_nonneg (by positivity) receipt.upperCoefficient_nonneg
  lowerDefect_nonneg := receipt.lowerDefect_nonneg
  upperDefect_nonneg := mul_nonneg (by positivity) receipt.upperDefect_nonneg
  lower := by
    intro point hwindow
    exact (receipt.lower point hwindow).trans
      (normalizedGreenDiff_ge_continuum system (location point))
  upper := by
    intro point hwindow
    calc
      normalizedGreenDiff system (location point) ≤
          π ^ 2 / 4 * normalizedContinuumDiff system (location point) :=
        normalizedGreenDiff_le_continuum system (location point)
      _ ≤ π ^ 2 / 4 *
          (receipt.upperCoefficient * Real.log (separation point) +
            receipt.upperDefect) :=
        mul_le_mul_of_nonneg_left (receipt.upper point hwindow) (by positivity)
      _ = (π ^ 2 / 4 * receipt.upperCoefficient) *
          Real.log (separation point) + π ^ 2 / 4 * receipt.upperDefect := by ring

/-- The exact Green kernel whose logarithmic Green growth becomes algebraic decay.  This object is
the Gaussian/spin-wave kernel.  It is not definitionally the cosine-XY correlation. -/
def greenKernel {ι : Type*} (system : CertifiedFiniteTorusModes ι)
    (stiffness : ℝ) (x : ℝ × ℝ) : ℝ :=
  Real.exp (-(normalizedGreenDiff system x) / stiffness)

/-- A Green lower logarithmic bound yields an upper power envelope. -/
theorem greenKernel_le_power_of_log_lower
    {ι : Type*} {system : CertifiedFiniteTorusModes ι}
    {stiffness coefficient defect r : ℝ} {x : ℝ × ℝ}
    (hstiffness : 0 < stiffness) (hr : 0 < r)
    (hlog : coefficient * Real.log r - defect ≤ normalizedGreenDiff system x) :
    greenKernel system stiffness x ≤
      Real.exp (defect / stiffness) * r ^ (-coefficient / stiffness) := by
  unfold greenKernel
  rw [Real.rpow_def_of_pos hr, ← Real.exp_add]
  apply Real.exp_le_exp.mpr
  calc
    -normalizedGreenDiff system x / stiffness ≤
        -(coefficient * Real.log r - defect) / stiffness :=
      (div_le_div_iff_of_pos_right hstiffness).2 (neg_le_neg hlog)
    _ = defect / stiffness + Real.log r * (-coefficient / stiffness) := by ring

/-- A Green upper logarithmic bound yields a lower power envelope for the exact Green kernel. -/
theorem power_le_greenKernel_of_log_upper
    {ι : Type*} {system : CertifiedFiniteTorusModes ι}
    {stiffness coefficient defect r : ℝ} {x : ℝ × ℝ}
    (hstiffness : 0 < stiffness) (hr : 0 < r)
    (hlog : normalizedGreenDiff system x ≤
      coefficient * Real.log r + defect) :
    Real.exp (-defect / stiffness) * r ^ (-coefficient / stiffness) ≤
      greenKernel system stiffness x := by
  unfold greenKernel
  rw [Real.rpow_def_of_pos hr, ← Real.exp_add]
  apply Real.exp_le_exp.mpr
  calc
    -defect / stiffness + Real.log r * (-coefficient / stiffness) =
        -(coefficient * Real.log r + defect) / stiffness := by ring
    _ ≤ -normalizedGreenDiff system x / stiffness :=
      (div_le_div_iff_of_pos_right hstiffness).2 (neg_le_neg hlog)

/-- The strongest honest two-sided conclusion available from a finite Green log-band receipt:
the exact Green kernel lies between two explicit powers throughout the certified scaling window. -/
theorem greenKernel_power_sandwich
    {ι X : Type*} {system : CertifiedFiniteTorusModes ι}
    {location : X → ℝ × ℝ} {separation : X → ℝ}
    (receipt : GreenLogBandReceipt system location separation)
    {stiffness : ℝ} (hstiffness : 0 < stiffness)
    (point : X) (hwindow : InScalingWindow system (separation point)) :
    Real.exp (-receipt.upperDefect / stiffness) *
          (separation point) ^ (-receipt.upperCoefficient / stiffness) ≤
        greenKernel system stiffness (location point) ∧
      greenKernel system stiffness (location point) ≤
        Real.exp (receipt.lowerDefect / stiffness) *
          (separation point) ^ (-receipt.lowerCoefficient / stiffness) := by
  have hr := separation_pos_of_inScalingWindow hwindow
  exact ⟨
    power_le_greenKernel_of_log_upper hstiffness hr (receipt.upper point hwindow),
    greenKernel_le_power_of_log_lower hstiffness hr (receipt.lower point hwindow)⟩

/-- The stiffness role used by the Gaussian/Green correlation envelope.  It is intentionally not a
bare lattice coupling.  Identifying this coefficient with a measured helicity/renormalized
stiffness requires a separate physical receipt. -/
structure XYGreenStiffness where
  value : ℝ
deriving DecidableEq

/-- Explicit missing cosine-XY seam.

For McBryan--Spencer this bound is obtained only after the contour-shift identity and the optimal
Green-profile/Dirichlet-energy calculation are supplied.  Keeping it as a structure prevents a
Gaussian Green kernel from being silently renamed as the interacting cosine-XY correlation. -/
structure SpatialCorrelationGreenReceipt {ι X : Type*}
    (system : CertifiedFiniteTorusModes ι) (location : X → ℝ × ℝ) where
  stiffness : XYGreenStiffness
  stiffness_pos : 0 < stiffness.value
  correlation : X → ℝ
  bounded_by_green : ∀ point,
    |correlation point| ≤ greenKernel system stiffness.value (location point)

/-- Conditional McBryan--Spencer/Green composition: a supplied correlation-to-Green receipt plus
the supplied Green logarithm yields an explicit spatial power upper envelope.  There is no lower
cosine-XY correlation bound here. -/
theorem spatialCorrelation_le_power
    {ι X : Type*} {system : CertifiedFiniteTorusModes ι}
    {location : X → ℝ × ℝ} {separation : X → ℝ}
    (greenLog : GreenLogBandReceipt system location separation)
    (bridge : SpatialCorrelationGreenReceipt system location)
    (point : X) (hwindow : InScalingWindow system (separation point)) :
    |bridge.correlation point| ≤
      Real.exp (greenLog.lowerDefect / bridge.stiffness.value) *
        (separation point) ^
          (-greenLog.lowerCoefficient / bridge.stiffness.value) := by
  exact (bridge.bounded_by_green point).trans
    (greenKernel_le_power_of_log_lower bridge.stiffness_pos
      (separation_pos_of_inScalingWindow hwindow)
      (greenLog.lower point hwindow))

/-! ## Theorem-graph registration -/

def node_greenKernel_power_sandwich : NodeMeta :=
  { decl := ``greenKernel_power_sandwich
    rung := 0
    kind := .proven
    root := .mathematics
    imports := ["receipt: FiniteTorusPowerEnvelope.GreenLogBandReceipt"]
    title := "FINITE-TORUS GREEN POWER SANDWICH: a supplied continuum log-band receipt yields a two-sided finite-window envelope for the normalized Gaussian Green kernel; not an interacting XY lower bound or BKT theorem"
    paper := "FiniteTorusPowerEnvelope.lean; GreenLog.lean" }

end
end Foundation.Rung0.FiniteTorusPowerEnvelope
