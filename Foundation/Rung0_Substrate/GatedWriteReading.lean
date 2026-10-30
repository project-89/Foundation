/-
Rung 0 (a substrate design, stated over its own representation) — WHEN THE PREDICTABLE ITEMS DO NOT WRITE, THE DECIDING
ITEM'S READING STOPS BEING CROWDED: WHAT IS LEFT IS ITS OWN DECAY AGAINST THE NOISE.

BankReadingHorizon: in the bank's normalized reading the oldest of `D` items is crowded by the `D - 1` items after it, so
its share falls with depth (at most `1/D` at a flat read, `D^{-2a}` under a read exponent `a`); TraceInformation: no
energy-conserving linear medium beats the 1/t law, and the canon names more input power for what matters as one way
past it. THE MODEL: at the deciding item's read, its bells hold power `w²` (its own decay over `D` items), each later
item `j` holds power `p_j ≤ 1` if it writes at full strength, and the bells' noise has power `σ²`. A WRITE GATE
`ε ∈ [0, 1]` scales the strikes of the items that were predictable (the shared middle of a sequence), so their power is
`ε² p_j`. The deciding item's signal-to-interference-and-noise ratio is `w² / (ε² S + σ²)`, `S = Σ p_j`.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `snr_antitone`: the ratio falls as the gate opens: every bit of the predictable items' write crowds the deciding item.
* `snr_ge_of_count`: with each later item's power at most 1, `S ≤ D - 1` and the ratio is at least
  `w² / (ε² (D - 1) + σ²)`.
* `snr_closed_gate`: with the gate closed (`ε = 0`) the ratio is `w² / σ²`, the same at every depth for the same decay:
  the crowding is gone and only the item's own decay against the noise is left (TraceInformation's 1/t law then
  sets the reach, not the count of the items in between).
* `crowding_free_depth`: at gate `ε` the ratio stays at least `ρ` for every number of later items up to
  `1 + (w²/ρ - σ²)/ε²`: the reach in items grows as `1/ε²`.
* `snr_tendsto_closed`: as the gate closes the ratio rises to `w² / σ²`.

SCOPE (what is NOT shown): the items' bell patterns as orthogonal contributions of power (the bank's slots each strike
their own bells); a gate given, not learned (which items are predictable is the organism's own problem: a learned
prediction, DESIGN 11.146's oracle test first); nothing about the rows that must learn the deciding item (RowAveraging).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.GatedWriteReading

open Foundation.Meta
open Filter
open scoped Topology

/-- The deciding item's signal-to-interference-and-noise ratio under a write gate `ε`. -/
noncomputable def snr (w2 S σ2 ε : ℝ) : ℝ := w2 / (ε ^ 2 * S + σ2)

/-- The ratio falls as the gate opens. -/
theorem snr_antitone {w2 S σ2 : ℝ} (hw : 0 ≤ w2) (hS : 0 ≤ S) (hσ : 0 < σ2) {ε₁ ε₂ : ℝ} (h0 : 0 ≤ ε₁)
    (h : ε₁ ≤ ε₂) : snr w2 S σ2 ε₂ ≤ snr w2 S σ2 ε₁ := by
  unfold snr
  have hsq : ε₁ ^ 2 ≤ ε₂ ^ 2 := by nlinarith
  have hd1 : 0 < ε₁ ^ 2 * S + σ2 := by positivity
  apply div_le_div_of_nonneg_left hw hd1
  nlinarith [mul_le_mul_of_nonneg_right hsq hS]

/-- With the later items' powers each at most 1 (`S ≤ D - 1`), the ratio is at least `w² / (ε² (D - 1) + σ²)`. -/
theorem snr_ge_of_count {w2 S σ2 ε D : ℝ} (hw : 0 ≤ w2) (hS0 : 0 ≤ S) (hS : S ≤ D - 1) (hσ : 0 < σ2) :
    w2 / (ε ^ 2 * (D - 1) + σ2) ≤ snr w2 S σ2 ε := by
  unfold snr
  have hd : 0 < ε ^ 2 * S + σ2 := by positivity
  apply div_le_div_of_nonneg_left hw hd
  nlinarith [mul_le_mul_of_nonneg_left hS (sq_nonneg ε)]

/-- With the gate closed the crowding is gone: the ratio is the item's own power against the noise. -/
theorem snr_closed_gate (w2 S σ2 : ℝ) : snr w2 S σ2 0 = w2 / σ2 := by
  unfold snr; simp

/-- At gate `ε > 0` the ratio stays at least `ρ` for up to `1 + (w²/ρ - σ²)/ε²` items after the deciding one. -/
theorem crowding_free_depth {w2 σ2 ε ρ D : ℝ} (hσ : 0 < σ2) (hε : 0 < ε) (hρ : 0 < ρ) (hD : 1 ≤ D)
    (hreach : D ≤ 1 + (w2 / ρ - σ2) / ε ^ 2) : ρ ≤ w2 / (ε ^ 2 * (D - 1) + σ2) := by
  have hε2 : 0 < ε ^ 2 := by positivity
  have hd : 0 < ε ^ 2 * (D - 1) + σ2 := by nlinarith
  rw [le_div_iff₀ hd]
  have h1 : D - 1 ≤ (w2 / ρ - σ2) / ε ^ 2 := by linarith
  have h2 : ε ^ 2 * (D - 1) ≤ w2 / ρ - σ2 := by
    rw [le_div_iff₀ hε2] at h1; linarith
  have h3 : ε ^ 2 * (D - 1) + σ2 ≤ w2 / ρ := by linarith
  have h4 := mul_le_mul_of_nonneg_left h3 hρ.le
  rw [mul_div_cancel₀ w2 hρ.ne'] at h4
  linarith

/-- As the gate closes the ratio rises to `w² / σ²`. -/
theorem snr_tendsto_closed (w2 S : ℝ) {σ2 : ℝ} (hσ : 0 < σ2) :
    Tendsto (fun ε => snr w2 S σ2 ε) (𝓝 0) (𝓝 (w2 / σ2)) := by
  unfold snr
  have hcont : Continuous (fun ε : ℝ => ε ^ 2 * S + σ2) := by continuity
  have h : Tendsto (fun ε : ℝ => ε ^ 2 * S + σ2) (𝓝 0) (𝓝 ((0 : ℝ) ^ 2 * S + σ2)) := hcont.tendsto 0
  simp only [ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow, zero_mul, zero_add] at h
  exact tendsto_const_nhds.div h hσ.ne'

/-! ## Bounded theorem-graph surface -/

def node_snr_closed_gate : NodeMeta :=
  { decl := ``snr_closed_gate, rung := 0, kind := .proven, root := .mathematics,
    title := "WHEN THE PREDICTABLE ITEMS DO NOT WRITE the deciding item's reading is its own power against the noise, the same at every depth: the crowding by the items in between is gone",
    paper := "GatedWriteReading.lean; DESIGN 11.146" }

def node_crowding_free_depth : NodeMeta :=
  { decl := ``crowding_free_depth, rung := 0, kind := .proven, root := .mathematics,
    title := "At write gate eps the deciding item stays readable at ratio rho across up to 1 + (w^2/rho - sigma^2)/eps^2 later items: the reach grows as 1/eps^2",
    paper := "GatedWriteReading.lean; DESIGN 11.146" }

end Foundation.Rung0.GatedWriteReading
