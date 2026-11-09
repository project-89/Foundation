/-
Rung 0 (the recall's read) — THE MOUTH LIGHTS THE SLOTS IT IS COUPLED TO. A SLOT WHOSE ANSWER COUPLINGS ARE CAPPED IS
HELD OUT OF THE RECALL BY A LIT WINNER, AT ANY TRAINING LENGTH; AN UNCAPPED ONE WITH THE MOUTH ON ITS STORED ACTION
LIGHTS.

The coupling matrix is Hermitian (organism/body.py): a slot's answer couplings `A` (mouth unit `j` to slot unit `k`, the
block C[mouth, slot]) also carry the mouth back into the slot, through `conj (A j k)`. So during the recall, when the mouth
is connected, unit `k` of every slot is driven by

    mouthDrive A m k = ∑ j, conj (A j k) m j,

besides its key current from the cue. DESIGN 11.214 (C0: the diagnostic's run L16 106 continued from P160, exactly as the
original): at the race's end the winner is lit alone (675 of 677 owner recalls), yet by the outcome a filler slot is lit
in 596 of 677 and the winner is out in 473; the lit filler stores the produced action in 595 of 596. The filler slots'
answer norms are 7-11 against about 1 for the target slots: each filler item comes about (D - 1)/16 times per trial, and
the slots lit at a target's outcome take its rewarded write.

WHAT IS PROVEN (kernel-checked; Mathlib and DrivenLighting):
* `mouthDrive_norm_le`, `mouthDrive_norm_le_column`: the drive is at most the answer block's (or the unit's own answer
  column's) norm times the mouth's norm (Cauchy-Schwarz).
* `capped_slot_held_out`, `column_capped_held_out` (THE CERTIFICATE): a slot unit under inhibition `I > 1/4` whose answer
  norm (block or column) is at most `κ`, with the mouth's norm at most `M` and its key current at most `Hk`, stays at or
  below the switching amplitude in every steady state when `Hk + κ M ≤ r_th I`. `capped_slot_held_out_by_winner`: with
  one lit winner of power `P` the lit-only inhibition is `I = 2 L (P - LIT)`, `L = 4` (organism/substrate.py), so a cap
  `κ ≤ (r_th 8 (P - LIT) - Hk) / M` keeps the mouth from lighting any capped slot. The bound does not involve the
  training length: a homeostatic cap on every slot's answer couplings certifies the read against capture for as long as
  the winner's power and the mouth's norm stay in range.
* `held_out_response`: below the switching amplitude a unit responds at most linearly (`r I ≤ h`), and
  `slotPush_norm_le`: a slot pushes the mouth by at most its block norm times its state's norm. Together they bound
  what held-out slots can still do to the mouth (the loop below the lit threshold that starts a wrong answer, 11.214's
  recall trace).
* `mouthDrive_rank_one`, `slot_lights_of_drive`, `rank_one_lights` (THE CAPTURE): a slot whose answer is `a c u^H` (norm
  `a` for unit `c`, `u`) gets drive `a ‖u k‖ ω` on unit `k` from a mouth whose overlap with `c` has size `ω`; when that
  beats `r_th I` plus its key current, every steady state is lit. The drive grows with `a` without bound: no fixed
  inhibition holds out a slot whose answer keeps growing.
* `half_lt_rt`, `rt_gt`, `rt_lt`: the switching amplitude lies in (0.525, 0.53).
* `organism_capture`: as built (L16 106 at P208), a filler of unit column norm 8 with the mouth's overlap 7 on its action
  lights against any winner of power at most 10. `organism_held_out`: under C1's cap (winner power at least 7.35 in 95%
  of recalls, mouth norm at most 12, key currents at most 4), a unit column of norm at most 2 is held out.

SCOPE: steady states of one unit (DrivenLighting's scope: `I > 1/4`, no noise, no transient race); the mouth's state and
the winner's power are inputs (measured), not derived; which slot lights first during the recall is not modelled.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.DrivenLighting

namespace Foundation.Rung0.MouthCapture

open Foundation.Meta Finset

variable {W n : ℕ}

/-- The drive unit `k` of a slot receives from the mouth `m` through its answer couplings `A` (`A j k` couples mouth unit
`j` to slot unit `k`; the coupling matrix is Hermitian, so the mouth reaches the slot through `conj (A j k)`). -/
noncomputable def mouthDrive (A : Fin W → Fin n → ℂ) (m : Fin W → ℂ) (k : Fin n) : ℂ :=
  ∑ j, star (A j k) * m j

/-- The answer block's squared Frobenius norm. -/
noncomputable def frobSq (A : Fin W → Fin n → ℂ) : ℝ := ∑ j, ∑ k, ‖A j k‖ ^ 2

/-- The mouth's power, `∑ |m j|²`. -/
noncomputable def powerSq (m : Fin W → ℂ) : ℝ := ∑ j, ‖m j‖ ^ 2

/-- One column of the answer block carries at most the whole block's squared norm. -/
theorem column_le_frobSq (A : Fin W → Fin n → ℂ) (k : Fin n) : ∑ j, ‖A j k‖ ^ 2 ≤ frobSq A := by
  unfold frobSq
  refine Finset.sum_le_sum fun j _ => ?_
  exact Finset.single_le_sum (f := fun k' => ‖A j k'‖ ^ 2) (fun _ _ => by positivity) (Finset.mem_univ k)

/-- **THE MOUTH'S DRIVE IS BOUNDED BY THE ANSWER'S NORM TIMES THE MOUTH'S** (Cauchy-Schwarz). -/
theorem mouthDrive_norm_le (A : Fin W → Fin n → ℂ) (m : Fin W → ℂ) (k : Fin n) :
    ‖mouthDrive A m k‖ ≤ Real.sqrt (frobSq A) * Real.sqrt (powerSq m) := by
  have h1 : ‖mouthDrive A m k‖ ≤ ∑ j, ‖A j k‖ * ‖m j‖ := by
    unfold mouthDrive
    refine (norm_sum_le _ _).trans (le_of_eq (Finset.sum_congr rfl fun j _ => ?_))
    rw [norm_mul, norm_star]
  have h2 : ∑ j, ‖A j k‖ * ‖m j‖ ≤ Real.sqrt (∑ j, ‖A j k‖ ^ 2) * Real.sqrt (∑ j, ‖m j‖ ^ 2) :=
    Real.sum_mul_le_sqrt_mul_sqrt _ _ _
  have h3 : Real.sqrt (∑ j, ‖A j k‖ ^ 2) ≤ Real.sqrt (frobSq A) := Real.sqrt_le_sqrt (column_le_frobSq A k)
  calc ‖mouthDrive A m k‖ ≤ ∑ j, ‖A j k‖ * ‖m j‖ := h1
    _ ≤ Real.sqrt (∑ j, ‖A j k‖ ^ 2) * Real.sqrt (∑ j, ‖m j‖ ^ 2) := h2
    _ ≤ Real.sqrt (frobSq A) * Real.sqrt (powerSq m) := mul_le_mul_of_nonneg_right h3 (Real.sqrt_nonneg _)

/-- The drive on unit `k` is at most that unit's own answer column's norm times the mouth's (the per-unit form). -/
theorem mouthDrive_norm_le_column (A : Fin W → Fin n → ℂ) (m : Fin W → ℂ) (k : Fin n) :
    ‖mouthDrive A m k‖ ≤ Real.sqrt (∑ j, ‖A j k‖ ^ 2) * Real.sqrt (powerSq m) := by
  have h1 : ‖mouthDrive A m k‖ ≤ ∑ j, ‖A j k‖ * ‖m j‖ := by
    unfold mouthDrive
    refine (norm_sum_le _ _).trans (le_of_eq (Finset.sum_congr rfl fun j _ => ?_))
    rw [norm_mul, norm_star]
  exact h1.trans (Real.sum_mul_le_sqrt_mul_sqrt _ _ _)

/-- **THE PER-UNIT CERTIFICATE.** As `capped_slot_held_out`, with the cap on the unit's own answer column: a slot unit
whose column norm is at most `κ` is held out when `Hk + κ M ≤ r_th I`. A rank-one answer spread evenly over a slot's two
units has column norms `a / √2`, so this allows a block norm about `√2` times the Frobenius form's. -/
theorem column_capped_held_out {I rt r κ M Hk : ℝ} (A : Fin W → Fin n → ℂ) (m : Fin W → ℂ) (k : Fin n) (key : ℂ)
    (hI : 1 / 4 < I) (hrt0 : 0 ≤ rt) (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hr : 0 ≤ r)
    (hss : ‖key + mouthDrive A m k‖ = DrivenLighting.phi I r)
    (hκ : 0 ≤ κ) (hcap : Real.sqrt (∑ j, ‖A j k‖ ^ 2) ≤ κ) (hM : Real.sqrt (powerSq m) ≤ M) (hkey : ‖key‖ ≤ Hk)
    (hbudget : Hk + κ * M ≤ rt * I) : r ≤ rt := by
  have hd := mouthDrive_norm_le_column A m k
  have hprod : Real.sqrt (∑ j, ‖A j k‖ ^ 2) * Real.sqrt (powerSq m) ≤ κ * M :=
    mul_le_mul hcap hM (Real.sqrt_nonneg _) hκ
  have htot : ‖key + mouthDrive A m k‖ ≤ rt * I :=
    calc ‖key + mouthDrive A m k‖ ≤ ‖key‖ + ‖mouthDrive A m k‖ := norm_add_le _ _
      _ ≤ Hk + κ * M := by linarith
      _ ≤ rt * I := hbudget
  exact DrivenLighting.held_out_below hI hrt0 hrt hr hss htot

/-- Every nonnegative root of `r⁴ - r² + 1/5` exceeds `1/2`: the switching amplitude is 0.5257 (the lit state 0.8507). -/
theorem half_lt_rt {rt : ℝ} (hrt0 : 0 ≤ rt) (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) : 1 / 2 < rt := by
  by_contra hle
  push Not at hle
  have hs : rt ^ 2 ≤ 1 / 4 := by nlinarith
  nlinarith [mul_nonneg (by linarith : (0 : ℝ) ≤ 1 / 4 - rt ^ 2) (by linarith : (0 : ℝ) ≤ 3 / 4 - rt ^ 2)]

/-- Every nonnegative root of `r⁴ - r² + 1/5` exceeds `0.525` (`0.525² = 0.275625` is below the lower root `0.2764`). -/
theorem rt_gt {rt : ℝ} (hrt0 : 0 ≤ rt) (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) : 21 / 40 < rt := by
  by_contra hle
  push Not at hle
  have hs : rt ^ 2 ≤ (21 / 40) ^ 2 := by nlinarith
  nlinarith [mul_nonneg (by linarith : (0 : ℝ) ≤ (21 / 40) ^ 2 - rt ^ 2)
    (by nlinarith : (0 : ℝ) ≤ 1 - (21 / 40) ^ 2 - rt ^ 2)]

/-- The switching amplitude, the LOWER root (`r² ≤ 1/2`), is below `0.53`. -/
theorem rt_lt {rt : ℝ} (hrt0 : 0 ≤ rt) (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hlow : rt ^ 2 ≤ 1 / 2) :
    rt < 53 / 100 := by
  by_contra hge
  push Not at hge
  have hs : (53 / 100 : ℝ) ^ 2 ≤ rt ^ 2 := by nlinarith
  nlinarith [mul_nonneg (by linarith : (0 : ℝ) ≤ rt ^ 2 - (53 / 100) ^ 2) (by linarith : (0 : ℝ) ≤ 1 / 2 - rt ^ 2)]

/-- **A HELD-OUT UNIT RESPONDS AT MOST LINEARLY.** Below the switching amplitude (the lower root `r_th`, `r_th² ≤ 1/2`)
the bracket `1/5 - r² + r⁴` is nonnegative, so a steady state `h = phi I r` with `0 ≤ r ≤ r_th` has `r I ≤ h`: the
unit's amplitude is at most its drive over its inhibition. -/
theorem held_out_response {I rt r h : ℝ} (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hlow : rt ^ 2 ≤ 1 / 2) (hr : 0 ≤ r)
    (hle : r ≤ rt) (hss : h = DrivenLighting.phi I r) : r * I ≤ h := by
  have hrr : r ^ 2 ≤ rt ^ 2 := by nlinarith
  have hb : 0 ≤ 1 / 5 - r ^ 2 + r ^ 4 := by
    nlinarith [mul_nonneg (by linarith : (0 : ℝ) ≤ rt ^ 2 - r ^ 2) (by nlinarith : (0 : ℝ) ≤ 1 - r ^ 2 - rt ^ 2)]
  rw [hss]
  unfold DrivenLighting.phi
  nlinarith [mul_nonneg hr hb]

/-- The push a slot's state `x` gives the mouth through its answer couplings, `(A x)_j = ∑ k, A j k x_k`, is at most
the block's Frobenius norm times the state's norm (Cauchy-Schwarz). -/
theorem slotPush_norm_le (A : Fin W → Fin n → ℂ) (x : Fin n → ℂ) (j : Fin W) :
    ‖∑ k, A j k * x k‖ ≤ Real.sqrt (frobSq A) * Real.sqrt (∑ k, ‖x k‖ ^ 2) := by
  have h1 : ‖∑ k, A j k * x k‖ ≤ ∑ k, ‖A j k‖ * ‖x k‖ :=
    (norm_sum_le _ _).trans (le_of_eq (Finset.sum_congr rfl fun k _ => norm_mul _ _))
  have h2 : ∑ k, ‖A j k‖ ^ 2 ≤ frobSq A := by
    unfold frobSq
    exact Finset.single_le_sum (f := fun j' => ∑ k, ‖A j' k‖ ^ 2) (fun _ _ => by positivity) (Finset.mem_univ j)
  calc ‖∑ k, A j k * x k‖ ≤ ∑ k, ‖A j k‖ * ‖x k‖ := h1
    _ ≤ Real.sqrt (∑ k, ‖A j k‖ ^ 2) * Real.sqrt (∑ k, ‖x k‖ ^ 2) := Real.sum_mul_le_sqrt_mul_sqrt _ _ _
    _ ≤ Real.sqrt (frobSq A) * Real.sqrt (∑ k, ‖x k‖ ^ 2) :=
        mul_le_mul_of_nonneg_right (Real.sqrt_le_sqrt h2) (Real.sqrt_nonneg _)

/-- **THE CERTIFICATE: A CAPPED SLOT IS HELD OUT OF THE RECALL.** A slot unit under inhibition `I > 1/4`, driven by its
key current `key` and by the mouth through answer couplings of norm at most `κ`, with the mouth's norm at most `M`: if
`Hk + κ M ≤ r_th I`, every steady state stays at or below the switching amplitude. -/
theorem capped_slot_held_out {I rt r κ M Hk : ℝ} (A : Fin W → Fin n → ℂ) (m : Fin W → ℂ) (k : Fin n) (key : ℂ)
    (hI : 1 / 4 < I) (hrt0 : 0 ≤ rt) (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hr : 0 ≤ r)
    (hss : ‖key + mouthDrive A m k‖ = DrivenLighting.phi I r)
    (hκ : 0 ≤ κ) (hcap : Real.sqrt (frobSq A) ≤ κ) (hM : Real.sqrt (powerSq m) ≤ M) (hkey : ‖key‖ ≤ Hk)
    (hbudget : Hk + κ * M ≤ rt * I) : r ≤ rt := by
  have hd := mouthDrive_norm_le A m k
  have hprod : Real.sqrt (frobSq A) * Real.sqrt (powerSq m) ≤ κ * M :=
    mul_le_mul hcap hM (Real.sqrt_nonneg _) hκ
  have htot : ‖key + mouthDrive A m k‖ ≤ rt * I :=
    calc ‖key + mouthDrive A m k‖ ≤ ‖key‖ + ‖mouthDrive A m k‖ := norm_add_le _ _
      _ ≤ Hk + κ * M := by linarith
      _ ≤ rt * I := hbudget
  exact DrivenLighting.held_out_below hI hrt0 hrt hr hss htot

/-- The lit-only inhibition every other slot receives from one lit winner of power `P` (organism/substrate.py:
`2 * LATERAL_STRENGTH * (P - LIT_THRESHOLD)`, `LATERAL_STRENGTH = 4`). -/
noncomputable def winnerInhibition (P lit : ℝ) : ℝ := 2 * 4 * (P - lit)

/-- **THE CAP THAT CERTIFIES THE READ.** With one lit winner of power `P` (inhibition `8 (P - LIT)` above 1/4), a slot
whose answer norm is at most `κ`, with `Hk + κ M ≤ r_th 8 (P - LIT)`, is held out of the recall. -/
theorem capped_slot_held_out_by_winner {P lit rt r κ M Hk : ℝ} (A : Fin W → Fin n → ℂ) (m : Fin W → ℂ) (k : Fin n)
    (key : ℂ) (hI : 1 / 4 < winnerInhibition P lit) (hrt0 : 0 ≤ rt) (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hr : 0 ≤ r)
    (hss : ‖key + mouthDrive A m k‖ = DrivenLighting.phi (winnerInhibition P lit) r)
    (hκ : 0 ≤ κ) (hcap : Real.sqrt (frobSq A) ≤ κ) (hM : Real.sqrt (powerSq m) ≤ M) (hkey : ‖key‖ ≤ Hk)
    (hbudget : Hk + κ * M ≤ rt * winnerInhibition P lit) : r ≤ rt :=
  capped_slot_held_out A m k key hI hrt0 hrt hr hss hκ hcap hM hkey hbudget

/-- A rank-one answer `A j k = a c_j conj(u_k)`: the mouth drives unit `k` by `a u_k (c^H m)`. -/
theorem mouthDrive_rank_one (a : ℝ) (c : Fin W → ℂ) (u : Fin n → ℂ) (m : Fin W → ℂ) (k : Fin n) :
    mouthDrive (fun j k => (a : ℂ) * c j * star (u k)) m k = (a : ℂ) * u k * ∑ j, star (c j) * m j := by
  unfold mouthDrive
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [star_mul', star_mul', star_star, Complex.star_def, Complex.conj_ofReal]
  ring

/-- **THE CAPTURE: A SLOT WHOSE MOUTH DRIVE BEATS THE INHIBITION LIGHTS.** If the mouth's drive exceeds `r_th I` plus
the key current, every steady state is above the switching amplitude. -/
theorem slot_lights_of_drive {I rt r : ℝ} (A : Fin W → Fin n → ℂ) (m : Fin W → ℂ) (k : Fin n) (key : ℂ)
    (hI : 1 / 4 < I) (hrt0 : 0 ≤ rt) (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hr : 0 ≤ r)
    (hss : ‖key + mouthDrive A m k‖ = DrivenLighting.phi I r)
    (hstrong : rt * I + ‖key‖ < ‖mouthDrive A m k‖) : rt < r := by
  have h := norm_add_le (key + mouthDrive A m k) (-key)
  rw [norm_neg, show key + mouthDrive A m k + -key = mouthDrive A m k by ring] at h
  exact (DrivenLighting.lit_iff_drive hI hrt0 hrt hr hss).mpr (by linarith)

/-- **THE CAPTURE OF A RANK-ONE ANSWER.** A slot storing `a c u^H` (`a ≥ 0`), with the mouth's overlap with `c` of size
`ω`, lights when `a ‖u_k‖ ω` beats `r_th I` plus its key current. -/
theorem rank_one_lights {I rt r a ω : ℝ} (c : Fin W → ℂ) (u : Fin n → ℂ) (m : Fin W → ℂ) (k : Fin n) (key : ℂ)
    (hI : 1 / 4 < I) (hrt0 : 0 ≤ rt) (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hr : 0 ≤ r) (ha : 0 ≤ a)
    (hss : ‖key + mouthDrive (fun j k => (a : ℂ) * c j * star (u k)) m k‖ = DrivenLighting.phi I r)
    (hω : ‖∑ j, star (c j) * m j‖ = ω) (hstrong : rt * I + ‖key‖ < a * ‖u k‖ * ω) : rt < r := by
  refine slot_lights_of_drive _ m k key hI hrt0 hrt hr hss ?_
  rw [mouthDrive_rank_one, norm_mul, norm_mul, Complex.norm_real, Real.norm_of_nonneg ha, hω]
  exact hstrong

/-- **THE AS-BUILT CAPTURE, IN THE ORGANISM'S NUMBERS** (receipts: DESIGN 11.214's recall trace of L16 106's P208 state,
scratchpad d1214/trace: the first filler slot to light has a unit column norm about 8.2 (slot 80, block norm 11.59, rank
one, spread evenly) and the mouth's overlap with its action about 7 at the sample before it lights; the winner's power
is 7-10 during the recall; filler key currents at the target cues are at most 4, key_currents.py). With `LIT =
2 · 0.526²`, such a slot lights against any winner of power at most 10. -/
theorem organism_capture {P r rt a ω : ℝ} (c : Fin W → ℂ) (u : Fin n → ℂ) (m : Fin W → ℂ) (k : Fin n) (key : ℂ)
    (hP1 : 1 ≤ P) (hP : P ≤ 10) (hrt0 : 0 ≤ rt) (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hlow : rt ^ 2 ≤ 1 / 2)
    (hr : 0 ≤ r) (ha : 0 ≤ a) (hcol : 8 ≤ a * ‖u k‖) (hω : ‖∑ j, star (c j) * m j‖ = ω) (hω7 : 7 ≤ ω)
    (hkey : ‖key‖ ≤ 4)
    (hss : ‖key + mouthDrive (fun j k => (a : ℂ) * c j * star (u k)) m k‖ =
      DrivenLighting.phi (winnerInhibition P (2 * (526 / 1000) ^ 2)) r) : rt < r := by
  have hI : 1 / 4 < winnerInhibition P (2 * (526 / 1000) ^ 2) := by unfold winnerInhibition; nlinarith
  have hrt53 := rt_lt hrt0 hrt hlow
  refine rank_one_lights c u m k key hI hrt0 hrt hr ha hss hω ?_
  have hIle : winnerInhibition P (2 * (526 / 1000) ^ 2) ≤ 8 * (10 - 2 * (526 / 1000) ^ 2) := by
    unfold winnerInhibition; nlinarith
  have hI0 : 0 ≤ winnerInhibition P (2 * (526 / 1000) ^ 2) := by linarith
  have h1 : rt * winnerInhibition P (2 * (526 / 1000) ^ 2) ≤ 53 / 100 * (8 * (10 - 2 * (526 / 1000) ^ 2)) :=
    mul_le_mul hrt53.le hIle hI0 (by norm_num)
  have hω0 : 0 ≤ ω := by linarith
  have h2 : 56 ≤ a * ‖u k‖ * ω := by nlinarith
  nlinarith

/-- **THE CERTIFIED CAP, IN THE ORGANISM'S NUMBERS** (receipts: DESIGN 11.214's recall trace of C1's trained organism,
answers capped at 3 from P160: the winner's power stays at 7.35 or more through 95% of the recalls and the mouth's norm
at most 11.92; filler key currents at the target cues at most 4). With `LIT = 2 · 0.526²`, a slot unit whose answer
column has norm at most 2 (a block norm of 2.83 spread evenly over two units) is held out of every such recall. C1's
cap of 3 (columns 2.12) lies 6% above this bound; it held in practice (no filler lit in 175 owner recalls), the bound
assuming the mouth fully on the slot's own action. -/
theorem organism_held_out {P r rt : ℝ} (A : Fin W → Fin n → ℂ) (m : Fin W → ℂ) (k : Fin n) (key : ℂ)
    (hP : 735 / 100 ≤ P) (hrt0 : 0 ≤ rt) (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hr : 0 ≤ r)
    (hss : ‖key + mouthDrive A m k‖ = DrivenLighting.phi (winnerInhibition P (2 * (526 / 1000) ^ 2)) r)
    (hcap : Real.sqrt (∑ j, ‖A j k‖ ^ 2) ≤ 2) (hM : Real.sqrt (powerSq m) ≤ 12) (hkey : ‖key‖ ≤ 4) : r ≤ rt := by
  have hrt21 := rt_gt hrt0 hrt
  have hI0 : 54 ≤ winnerInhibition P (2 * (526 / 1000) ^ 2) := by unfold winnerInhibition; nlinarith
  have hI : 1 / 4 < winnerInhibition P (2 * (526 / 1000) ^ 2) := by linarith
  refine column_capped_held_out A m k key hI hrt0 hrt hr hss (by norm_num) hcap hM hkey ?_
  have h1 : 21 / 40 * (8 * (735 / 100 - 2 * (526 / 1000) ^ 2)) ≤ rt * winnerInhibition P (2 * (526 / 1000) ^ 2) := by
    have hIge : 8 * (735 / 100 - 2 * (526 / 1000) ^ 2) ≤ winnerInhibition P (2 * (526 / 1000) ^ 2) := by
      unfold winnerInhibition; nlinarith
    exact mul_le_mul hrt21.le hIge (by norm_num) hrt0
  norm_num at h1 ⊢
  linarith

/-! ## Bounded theorem-graph surface -/

def node_mouthDrive_norm_le : NodeMeta :=
  { decl := ``mouthDrive_norm_le, rung := 0, kind := .proven, root := .mathematics,
    title := "Through Hermitian answer couplings the mouth drives a slot unit by at most the answer block's norm times the mouth's norm",
    paper := "MouthCapture.lean" }

def node_capped_slot_held_out : NodeMeta :=
  { decl := ``capped_slot_held_out, rung := 0, kind := .proven, root := .mathematics,
    title := "A slot unit under inhibition I > 1/4 whose answer norm is at most kappa, with mouth norm at most M and key current at most Hk, stays at or below the switching amplitude when Hk + kappa M <= r_th I",
    paper := "MouthCapture.lean; DrivenLighting.lean" }

def node_capped_slot_held_out_by_winner : NodeMeta :=
  { decl := ``capped_slot_held_out_by_winner, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: organism/substrate.py, lit-only inhibition 2 x LATERAL_STRENGTH (4) x (P - LIT_THRESHOLD) from one lit winner of power P",
                "receipt: DESIGN 11.214 C0, filler slots (answer norms 7-11) lit at 596 of 677 owner target outcomes, the winner out at 473"],
    title := "The read certificate: with one lit winner of power P, a slot whose answer couplings are capped at kappa with Hk + kappa M <= r_th 8 (P - LIT) cannot be lit by the mouth, at any training length",
    paper := "MouthCapture.lean; v15/DESIGN.md 11.214" }

def node_column_capped_held_out : NodeMeta :=
  { decl := ``column_capped_held_out, rung := 0, kind := .proven, root := .mathematics,
    title := "The per-unit read certificate: a slot unit whose own answer column has norm at most kappa is held out when Hk + kappa M <= r_th I",
    paper := "MouthCapture.lean" }

def node_held_out_response : NodeMeta :=
  { decl := ``held_out_response, rung := 0, kind := .proven, root := .mathematics,
    title := "Below the switching amplitude a driven bistable hidden unit responds at most linearly: its steady amplitude times its inhibition is at most its drive",
    paper := "MouthCapture.lean" }

def node_slotPush_norm_le : NodeMeta :=
  { decl := ``slotPush_norm_le, rung := 0, kind := .proven, root := .mathematics,
    title := "A slot pushes the mouth through its answer couplings by at most the answer block's norm times the slot state's norm",
    paper := "MouthCapture.lean" }

def node_rank_one_lights : NodeMeta :=
  { decl := ``rank_one_lights, rung := 0, kind := .proven, root := .mathematics,
    title := "A slot storing a rank-one answer a c u^H lights when a |u_k| times the mouth's overlap with c beats r_th I plus its key current",
    paper := "MouthCapture.lean" }

def node_organism_held_out : NodeMeta :=
  { decl := ``organism_held_out, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.214 recall trace of C1's trained organism (answers capped at 3 from P160): winner power at least 7.35 through 95% of recalls, mouth norm at most 11.92, no filler lit in 175 owner recalls",
                "receipt: DESIGN 11.214 key_currents.py, filler key currents at the target cues at most 4",
                "receipt: DESIGN 11.214 C1 (preregistered), the cap takes L16 106's final evaluation from 0.810 to 0.997 and the owners' late slip from 0.116 to 0"],
    title := "The certified cap: at the organism's measured winner power (>= 7.35), mouth norm (<= 12) and key currents (<= 4), a slot unit whose answer column is capped at 2 cannot be lit by the mouth",
    paper := "MouthCapture.lean; v15/DESIGN.md 11.214" }

def node_organism_capture : NodeMeta :=
  { decl := ``organism_capture, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.214 recall trace (L16 106, P208 state, replay identical to the evaluation): the first filler to light has unit column norm about 8.2 and mouth overlap about 7 with its action before it lights; winner power 7-10",
                "receipt: DESIGN 11.214 key_currents.py, filler key currents at the target cues at most 4"],
    title := "As built, a filler slot of unit column norm 8 with the mouth's overlap 7 on its action lights against any winner of power at most 10: the recall's capture",
    paper := "MouthCapture.lean; v15/DESIGN.md 11.214" }

end Foundation.Rung0.MouthCapture
