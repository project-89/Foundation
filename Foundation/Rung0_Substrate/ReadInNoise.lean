/-
Rung 0 (how the input enters decides whether slow memory survives the noise) — A UNIT THAT RELAXES TO ITS DRIVE (A
NORMALIZED READ-IN) IS AN ADDITIVE UNIT WHOSE COUPLING HAS SHRUNK TO γ F; ITS INFORMATION ABOUT A PAST INPUT FALLS AS
1/t³ (AT MOST 27 F² τ² / (8 e³ T t³)), SO THE LAG IT CAN STILL TELL GROWS ONLY AS T^(−1/3); AN ADDITIVE UNIT FALLS AS
1/t (TraceInformation), SO ITS LAG GROWS AS 1/T. LETTING THE SIGNAL BUILD UP IS WHAT KEEPS SLOW MEMORY ABOVE THE NOISE.

THE MODEL (as TraceInformation): a cue held for τ, read t later, through a linear mode of rate γ at temperature T,
whose thermal variance is T/γ. ADDITIVE read-in: dz = (−γ z + c u) dt + noise, the mean deposit is c u (1 − e^{−γτ})/γ,
which for a slow unit (γτ small) is about c u τ: the signal builds up while the noise grows only as √(T/γ).
NORMALIZED read-in: dz = −γ (z − F u) dt + noise, every unit relaxes TO the drive: the same equation with c = γ F, so a
slow unit's deposit is only about γ τ F u, while its noise is the same √(T/γ). The d301/d301b slow-bank probe used the
normalized form (v15/DESIGN.md 11.78): it separated histories 4 items back at TEMP 0.05 and 16 at T/64, ×1.3-2 per
quarter of T; 64^(1/3) = 4 and 4^(1/3) = 1.59 are this file's law.

WHAT IS PROVEN (kernel-checked; Mathlib + TraceInformation):
* `normInfo` is `traceInfo (γ F) γ τ t T` by definition: the normalized read-in is the additive one with coupling γ F.
* `cube_mul_exp_neg_le`: x³ e^{−x} ≤ 27 e^{−3} for x ≥ 0.
* `normInfo_le_inv_cube` (THE 1/t³ LAW): whatever its rate, a normalized unit carries at most
  27 F² τ² e^{−3} / (8 T t³) about a cue held for τ and read t later.
* `normalized_horizon`: if it still carries information I₀ > 0 at lag t, then t³ ≤ 27 F² τ² e^{−3} / (8 T I₀): the
  usable lag grows as T^(−1/3).
* `additive_horizon`: an additive unit carrying I₀ at lag t has t ≤ c² τ² / (2 e T I₀): the usable lag grows as 1/T.

SCOPE: one linear mode and thermal noise only. Interference from other items, the readout's pooling over units and the
saturation of real oscillators (an additive slow unit's amplitude grows as F/γ, a dynamic-range cost) are left to the
experiment (d301c, DESIGN 11.80).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.TraceInformation

namespace Foundation.Rung0.ReadInNoise

open Foundation.Meta Foundation.Rung0.TraceInformation

/-- The Fisher information of a NORMALIZED unit (it relaxes to the drive `F` at rate `γ`): the additive unit's, with the
coupling `γ F`. -/
noncomputable def normInfo (F γ τ t T : ℝ) : ℝ := traceInfo (γ * F) γ τ t T

/-- `x³ e^{−x} ≤ 27 e^{−3}` for `x ≥ 0`. -/
theorem cube_mul_exp_neg_le {x : ℝ} (hx : 0 ≤ x) : x ^ 3 * Real.exp (-x) ≤ 27 * Real.exp (-3) := by
  have h := Real.add_one_le_exp (x / 3 - 1)
  have h0 : 0 ≤ x / 3 := by positivity
  have hcube : (x / 3) ^ 3 ≤ Real.exp (x / 3 - 1) ^ 3 := pow_le_pow_left₀ h0 (by linarith) 3
  rw [← Real.exp_nat_mul] at hcube
  have e1 : ((3 : ℕ) : ℝ) * (x / 3 - 1) = x - 3 := by push_cast; ring
  rw [e1] at hcube
  have hx3 : x ^ 3 ≤ 27 * Real.exp (x - 3) := by nlinarith
  calc x ^ 3 * Real.exp (-x) ≤ 27 * Real.exp (x - 3) * Real.exp (-x) :=
        mul_le_mul_of_nonneg_right hx3 (Real.exp_pos _).le
    _ = 27 * Real.exp (-3) := by rw [mul_assoc, ← Real.exp_add]; ring_nf

/-- **THE 1/t³ LAW OF A NORMALIZED READ-IN.** -/
theorem normInfo_le_inv_cube {F γ τ t T : ℝ} (hγ : 0 < γ) (hτ : 0 ≤ τ) (ht : 0 < t) (hT : 0 < T) :
    normInfo F γ τ t T ≤ 27 * F ^ 2 * τ ^ 2 * Real.exp (-3) / (8 * T * t ^ 3) := by
  unfold normInfo
  refine (traceInfo_le_window hγ hτ hT).trans ?_
  have key : γ ^ 3 * Real.exp (-(2 * γ * t)) ≤ 27 * Real.exp (-3) / (8 * t ^ 3) := by
    rw [le_div_iff₀ (by positivity)]
    have h := cube_mul_exp_neg_le (x := 2 * γ * t) (by positivity)
    calc γ ^ 3 * Real.exp (-(2 * γ * t)) * (8 * t ^ 3) = (2 * γ * t) ^ 3 * Real.exp (-(2 * γ * t)) := by ring
      _ ≤ 27 * Real.exp (-3) := h
  calc (γ * F) ^ 2 * τ ^ 2 * γ * Real.exp (-(2 * γ * t)) / T
      = F ^ 2 * τ ^ 2 * (γ ^ 3 * Real.exp (-(2 * γ * t))) / T := by ring
    _ ≤ F ^ 2 * τ ^ 2 * (27 * Real.exp (-3) / (8 * t ^ 3)) / T := by gcongr
    _ = 27 * F ^ 2 * τ ^ 2 * Real.exp (-3) / (8 * T * t ^ 3) := by field_simp

/-- **A NORMALIZED BANK'S USABLE LAG GROWS ONLY AS T^(−1/3).** -/
theorem normalized_horizon {F γ τ t T I₀ : ℝ} (hγ : 0 < γ) (hτ : 0 ≤ τ) (ht : 0 < t) (hT : 0 < T) (hI : 0 < I₀)
    (h : I₀ ≤ normInfo F γ τ t T) :
    t ^ 3 ≤ 27 * F ^ 2 * τ ^ 2 * Real.exp (-3) / (8 * T * I₀) := by
  have hb := h.trans (normInfo_le_inv_cube hγ hτ ht hT)
  rw [le_div_iff₀ (by positivity)] at hb
  rw [le_div_iff₀ (by positivity)]
  nlinarith [hb]

/-- **AN ADDITIVE BANK'S USABLE LAG GROWS AS 1/T.** -/
theorem additive_horizon {c γ τ t T I₀ : ℝ} (hγ : 0 < γ) (hτ : 0 ≤ τ) (ht : 0 < t) (hT : 0 < T) (hI : 0 < I₀)
    (h : I₀ ≤ traceInfo c γ τ t T) :
    t ≤ c ^ 2 * τ ^ 2 / (2 * Real.exp 1 * T * I₀) := by
  have hb := h.trans (traceInfo_le_inv_delay hγ hτ ht hT)
  rw [le_div_iff₀ (by positivity)] at hb
  rw [le_div_iff₀ (by positivity)]
  nlinarith [hb]

/-! ## Bounded theorem-graph surface -/

def node_normInfo_le_inv_cube : NodeMeta :=
  { decl := ``normInfo_le_inv_cube, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.78, d301b: a normalized log-spaced bank separates histories 4 items back at TEMP 0.05 and 16 at T/64 (x1.3-2 per quarter T)",
                "mode decomposition with stationary variance T/gamma (TraceInformation receipt)"],
    title := "A unit that relaxes to its drive (normalized read-in) carries at most 27 F^2 tau^2 e^-3/(8 T t^3) about a past input: information falls as 1/t^3",
    paper := "ReadInNoise.lean; v15/DESIGN.md 11.80" }

def node_normalized_horizon : NodeMeta :=
  { decl := ``normalized_horizon, rung := 0, kind := .proven, root := .mathematics,
    title := "A normalized bank's usable lag grows only as T^(-1/3)",
    paper := "ReadInNoise.lean; v15/DESIGN.md 11.80" }

def node_additive_horizon : NodeMeta :=
  { decl := ``additive_horizon, rung := 0, kind := .proven, root := .mathematics,
    title := "An additive bank's usable lag grows as 1/T: letting the signal build up keeps slow memory above the noise",
    paper := "ReadInNoise.lean; TraceInformation.lean; v15/DESIGN.md 11.80" }

end Foundation.Rung0.ReadInNoise
