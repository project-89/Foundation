/-
Rung 0 (a substrate design, stated over its own representation) — ONE POOL PER BAND MAKES THE READING'S SHARE
INDEPENDENT OF THE NUMBER OF BELLS.

ThermalReading: in a reading normalized over the whole bank, the strikes' share falls as the quiet bells grow in number
(share_bound_tendsto_zero). The organism's pooled reading (DESIGN 11.152, read_pool) divides each rate band by sigma plus
its own total before the global norm: band b's pooled entries are x_{b,i}/(sigma + E_b), E_b the band's norm. This file
states what that buys: every band then carries at most unit power, so a deciding bell keeps a share bounded below by a
quantity that does not involve the number of bells, only the number of bands.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `pooled_norm_le_one`: a band pooled with semi-saturation sigma >= 0 has norm E/(sigma + E) <= 1.
* `pooled_power_le_card`: so B pooled bands carry total power at most B, whatever the number of bells in them.
* `pooled_share_ge`: a deciding bell of value v in a band of norm E keeps at least (v/(sigma + E))^2 / B of the pooled
  reading's power.
* `pooled_share_ge_alone`: if it is alone above the floor in its band (E = v > 0), at least (v/(sigma + v))^2 / B: about
  1/B once v is large against sigma. The globally normalized reading's corresponding share falls as 1/N.

SCOPE (what is NOT shown): which bells pass the floor (ThermalReading's floor and universal floor); that pooling keeps
the information the rows need (DESIGN 11.152's probes test it: P2, P3); the optional prior on the bands' voices; learning.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.PooledReading

open Foundation.Meta
open Finset

/-- A band's norm after pooling: E/(sigma + E). -/
noncomputable def pooledNorm (σ E : ℝ) : ℝ := E / (σ + E)

/-- **A POOLED BAND CARRIES AT MOST UNIT NORM.** -/
theorem pooled_norm_le_one {σ E : ℝ} (hσ : 0 ≤ σ) (hE : 0 ≤ E) : pooledNorm σ E ≤ 1 := by
  unfold pooledNorm
  rcases eq_or_lt_of_le (add_nonneg hσ hE) with h | h
  · rw [← h, div_zero]; exact zero_le_one
  · rw [div_le_one h]; linarith

theorem pooled_norm_nonneg {σ E : ℝ} (hσ : 0 ≤ σ) (hE : 0 ≤ E) : 0 ≤ pooledNorm σ E :=
  div_nonneg hE (add_nonneg hσ hE)

/-- **B POOLED BANDS CARRY TOTAL POWER AT MOST B**, whatever the number of bells in each. -/
theorem pooled_power_le_card {ι : Type*} (bands : Finset ι) (σ : ℝ) (E : ι → ℝ) (hσ : 0 ≤ σ)
    (hE : ∀ b ∈ bands, 0 ≤ E b) : ∑ b ∈ bands, pooledNorm σ (E b) ^ 2 ≤ bands.card := by
  calc ∑ b ∈ bands, pooledNorm σ (E b) ^ 2 ≤ ∑ _b ∈ bands, (1 : ℝ) := by
        apply Finset.sum_le_sum
        intro b hb
        have h0 := pooled_norm_nonneg hσ (hE b hb)
        have h1 := pooled_norm_le_one hσ (hE b hb)
        nlinarith
    _ = bands.card := by rw [Finset.sum_const, nsmul_eq_mul, mul_one]

/-- **THE DECIDING BELL'S SHARE IS BOUNDED BELOW BY THE NUMBER OF BANDS, NOT BELLS.** In a pooled reading over the
bands `bands` (band b of norm `E b`), a bell of value `v` in a band of norm `e` (its pooled value `v/(σ + e)`) holds at
least `(v/(σ + e))^2 / B` of the reading's total pooled power, `B` the number of bands, whatever the number of bells. -/
theorem pooled_share_ge {ι : Type*} (bands : Finset ι) (σ : ℝ) (E : ι → ℝ) (hσ : 0 ≤ σ) (hE : ∀ b ∈ bands, 0 ≤ E b)
    (hP0 : 0 < ∑ b ∈ bands, pooledNorm σ (E b) ^ 2) (v e : ℝ) :
    (v / (σ + e)) ^ 2 / bands.card ≤ (v / (σ + e)) ^ 2 / ∑ b ∈ bands, pooledNorm σ (E b) ^ 2 :=
  div_le_div_of_nonneg_left (sq_nonneg _) hP0 (pooled_power_le_card bands σ E hσ hE)

/-- **ALONE IN ITS BAND.** A deciding bell alone above the floor in its band (the band's norm is its own value `v`)
holds at least `(v/(σ + v))^2 / B` of the pooled reading's power: about `1/B` once `v` is large against `σ`, against a
share that falls as `1/N` in the globally normalized reading (ThermalReading.share_bound_tendsto_zero). -/
theorem pooled_share_ge_alone {ι : Type*} (bands : Finset ι) (σ : ℝ) (E : ι → ℝ) (hσ : 0 ≤ σ)
    (hE : ∀ b ∈ bands, 0 ≤ E b) (hP0 : 0 < ∑ b ∈ bands, pooledNorm σ (E b) ^ 2) (v : ℝ) :
    (v / (σ + v)) ^ 2 / bands.card ≤ (v / (σ + v)) ^ 2 / ∑ b ∈ bands, pooledNorm σ (E b) ^ 2 :=
  pooled_share_ge bands σ E hσ hE hP0 v v

/-! ## Bounded theorem-graph surface -/

def node_pooled_power_le_card : NodeMeta :=
  { decl := ``pooled_power_le_card, rung := 0, kind := .proven, root := .mathematics,
    title := "One divisive pool per band (E/(sigma+E)) caps each band's power at 1, so B pooled bands carry total power at most B whatever the number of bells",
    paper := "PooledReading.lean; DESIGN 11.152" }

def node_pooled_share_ge : NodeMeta :=
  { decl := ``pooled_share_ge, rung := 0, kind := .proven, root := .mathematics,
    title := "In a pooled reading a deciding bell keeps at least (v/(sigma+E))^2 / B of the power: a share set by the number of bands, not of bells",
    paper := "PooledReading.lean; ThermalReading.lean; DESIGN 11.152" }


end Foundation.Rung0.PooledReading
