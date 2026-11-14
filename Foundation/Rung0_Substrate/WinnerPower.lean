/-
Rung 0 (the recall's read, joined to the depth law) — THE WINNER'S POWER COMES FROM ITS DRIVE. A LIT UNIT'S STEADY
AMPLITUDE RISES WITH ITS DRIVE AT EVERY INHIBITION; A WINNER WHOSE TWO UNITS ARE DRIVEN AT LEAST phi(ρ) HAS POWER AT
LEAST 2ρ²; SO A WINNER AT THE LIFT GAIN CERTIFIES THE READ, AND THE SHARE OF RECALLS THE READ CERTIFICATE COVERS IS AT
LEAST 1 − P(WINNER BELOW THE LIFT) − P(DEMAND OUT OF RANGE): THE DEPTH LAW'S OWN TAIL, AT THE DEPTH LAW'S OWN BUDGET.

MouthCapture's certificate (`column_capped_held_out`, measured by studies/d1215_homeostasis/read_cert.py) holds a filler
unit out of the recall when `Hk + κ M ≤ r_th 8 (P − LIT)`, and takes the winner's power `P` as a measured input (its
SCOPE: "the winner's power [is an input], not derived"). DESIGN 11.262 (a post hoc look): from 64 to 128 back the
certified share falls 0.902 → 0.825 because the weakest winners are weaker (5th percentile of the power 6.25 → 5.79),
not because the fillers ask for more (the power needed 6.78 → 6.82). DESIGN 11.265 (a post hoc look, expectations
written first): over the same twelve runs the right winners sit on the bar gain's lift plateau (gain 7/5) at a share
of 0.855 (64 back) and 0.732 (128 back); the share below the lift tracks the uncertified share at r = +0.89, and the
5th percentile of the winner's gain tracks the 5th percentile of its power at r = +0.83. The weak winners are the
winners whose row match is below the lift. This file derives the power from the drive, so that the certificate's
supply side is the depth law's lift line.

THE MODEL (DrivenLighting): a hidden unit at amplitude `r` under extra decay `I` and drive `h` is steady when
`h = phi I r = r (1/5 + I − r² + r⁴)`. A register has two units; its power is `r₁² + r₂²`. A unit's drive is its key
current times its slot's input gain (organism.py `_gain_onset`: the bar gain of the slot's row match).

WHAT IS PROVEN (kernel-checked; Mathlib and the canon DrivenLighting, MouthCapture, DepthLaw; no new axiom, no sorry):
* `phi_lit_strictMono`: for every `I ≥ 0`, `phi I` is strictly increasing on amplitudes with `r² ≥ 3/5` (DrivenLighting
  has this for `I > 1/4` only; a winner lit alone has no lateral inhibition, so its `I` can be 0).
  `steady_ge_of_drive`: a lit steady state is at least any amplitude whose steady drive its own drive covers.
* `winner_power_ge` (THE WINNER'S POWER FROM ITS DRIVE): two lit units driven at least `phi I ρ` hold power at least
  `2ρ²`; `winner_power_le`: driven at most `phi I ρ` (`ρ² ≥ 3/5`), at most `2ρ²`.
* `phi_linear_ratio`, `phi_pow5_ratio`, `amplitude_of_cut_drive`, `amplitude_of_cut_drive_linear` (HOW POWER FOLLOWS
  DRIVE): for `ρ ≤ r` with `ρ² ≥ 1/2`, `phi(ρ)/ρ ≤ phi(r)/r`, so cutting the drive by a factor cuts the amplitude by
  at most that factor (the power by at most its square), at every inhibition; and where the inhibition is small
  against the amplitude (`ρ² ≥ 2 (1/5 + I)`), `phi(ρ)/ρ⁵ ≤ phi(r)/r⁵`: the amplitude falls by at most the fifth root
  of the cut, the power by at most its 2/5 power. `phi_le_pow5`, `pow5_le_two_phi`: `phi I r ≤ (1 + I) r⁵` for
  `r ≥ 1` and `r⁵ ≤ 2 phi I r` for `r² ≥ 2`.
* `drive_of_gain`, `drive_at_lift`: a unit whose gain is at least `g*` and whose key current is at least `k_lo` is
  driven at least `g* k_lo`; a slot whose row match is at least 3/10 has gain 7/5 (DepthLaw's `barGain_plateaus`).
* `read_certified_of_drive` (THE READ CERTIFICATE FROM THE WINNER'S DRIVE): if the winner's two units are lit steady
  states driven at least `phi I_w ρ`, a filler unit with `Hk + κ M ≤ r_th 8 (2ρ² − LIT)` is held out of the recall.
  `not_certified_of_weak_drive`: if they are driven at most `phi I_w ρ` and `r_th 8 (2ρ² − LIT) < Hk + κ M`, the
  certificate's inequality fails (the certificate does not apply; nothing is said about the recall itself).
* `certified_share_ge` and `read_certificate_depth` (THE READ CERTIFICATE AT EVERY DEPTH): with the per-recall links
  as inequalities on given probabilities, the certified share is at least `1 − ε_R − ε_M` at every depth whose budget
  meets DepthLaw's `writesNeeded (3/2) (θ_R + 1/2) x(D) ≤ 8 P(D)`; DepthLaw's `certified_budget` bounds the least such
  budget by a constant times `(D/D₀)^β` plus 1 when the slow rate falls no faster than `(D/D₀)^(−β)`.
* `read_certified_as_built`: at the worst constants of the twelve runs (key currents at most 5.7, columns at most 2,
  mouth norm at most 12, LIT = 2·0.526²), a winner whose two units are driven at least `phi I_w (49/25)` (power at
  least 7.68) holds every filler unit out, at every winner inhibition `I_w ≥ 0`.

SCOPE (what is NOT shown). Steady states of single units in the phase of their drive: no noise, no transient, no
coupling between a register's two units. read_cert.py's `P_rec` is the winner's SMALLEST power in the recall window
before any filler lights, which is below its steady power; the steady law has not been measured per recall (the stored
certificates hold summaries only): a per-recall reader that records the winner's drive, its inhibition and its power
is owed, and is the test of `winner_power_ge`. The winner's inhibition `I_w` (feedforward inhibition under physical
selection) and its key currents are parameters here, not receipts; `read_certified_as_built` is stated for every
`I_w ≥ 0` and in terms of the drive the winner needs, which is not checked against the organism's drives. The lit
condition `r² ≥ 3/5` holds on the whole lit branch at `I = 0` (whose undriven lit state has `r² = 0.724`) but is an
assumption for `I > 0`. The 2/5 regime needs `ρ² ≥ 2 (1/5 + I)`. In `read_certificate_depth` the probabilities are
given reals (no probability space), the lift tail is DepthLaw's H3 (sub-Gaussian match noise: a hypothesis), the mean
match follows DepthLaw's H2, and `hunion` (a recall is certified unless its winner is below the lift or its demand is
out of range) is the physics above applied per recall, taken as a hypothesis. The look of 11.265 is post hoc and over
run summaries: it shows that the uncertified share moves with the share of winners below the lift, not that each
uncertified recall has such a winner.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.DrivenLighting
import Foundation.Rung0_Substrate.MouthCapture
import Foundation.Rung0_Substrate.DepthLaw

namespace Foundation.Rung0.WinnerPower

open Foundation.Meta
open Foundation.Rung0.DrivenLighting (phi)

variable {W n : ℕ}

/-- **THE LIT BRANCH RISES WITH THE DRIVE AT EVERY INHIBITION.** For `I ≥ 0`, `phi I` is strictly increasing on
amplitudes with `r² ≥ 3/5`: the difference quotient is `1/5 + I + (S₄ − S₂)` and `S₄ ≥ S₂` once `S₂ ≥ 9/5`. -/
theorem phi_lit_strictMono {I a b : ℝ} (hI : 0 ≤ I) (ha0 : 0 ≤ a) (ha : 3 / 5 ≤ a ^ 2) (hab : a < b) :
    phi I a < phi I b := by
  have hb0 : 0 ≤ b := ha0.trans hab.le
  have hS4 := DrivenLighting.sum4_ge a b ha0 hb0
  have h1 : a ^ 2 ≤ a * b := by nlinarith
  have h2 : a ^ 2 ≤ b ^ 2 := by nlinarith
  have hS2 : 9 / 5 ≤ a ^ 2 + a * b + b ^ 2 := by linarith
  have hge : a ^ 2 + a * b + b ^ 2 ≤ a ^ 4 + a ^ 3 * b + a ^ 2 * b ^ 2 + a * b ^ 3 + b ^ 4 := by
    nlinarith [mul_nonneg (by linarith : (0 : ℝ) ≤ a ^ 2 + a * b + b ^ 2)
      (by linarith : (0 : ℝ) ≤ a ^ 2 + a * b + b ^ 2 - 9 / 5)]
  have e : phi I b - phi I a = (b - a) * (1 / 5 + I
      + (a ^ 4 + a ^ 3 * b + a ^ 2 * b ^ 2 + a * b ^ 3 + b ^ 4 - (a ^ 2 + a * b + b ^ 2))) := by
    unfold phi; ring
  have hpos : 0 < phi I b - phi I a := by
    rw [e]; exact mul_pos (by linarith) (by linarith)
  linarith

/-- A lit steady state (`r² ≥ 3/5`) is at least any amplitude whose steady drive its own drive covers. -/
theorem steady_ge_of_drive {I r ρ : ℝ} (hI : 0 ≤ I) (hr0 : 0 ≤ r) (hr : 3 / 5 ≤ r ^ 2)
    (hd : phi I ρ ≤ phi I r) : ρ ≤ r := by
  by_contra hlt
  exact absurd (phi_lit_strictMono hI hr0 hr (not_le.mp hlt)) (not_lt.mpr hd)

/-- **THE WINNER'S POWER FROM ITS DRIVE.** A register whose two units are lit steady states under extra decay
`I ≥ 0`, each driven at least `phi I ρ`, holds power at least `2ρ²`. -/
theorem winner_power_ge {I r₁ r₂ ρ : ℝ} (hI : 0 ≤ I) (hρ0 : 0 ≤ ρ) (h10 : 0 ≤ r₁) (h1 : 3 / 5 ≤ r₁ ^ 2)
    (h20 : 0 ≤ r₂) (h2 : 3 / 5 ≤ r₂ ^ 2) (hd1 : phi I ρ ≤ phi I r₁) (hd2 : phi I ρ ≤ phi I r₂) :
    2 * ρ ^ 2 ≤ r₁ ^ 2 + r₂ ^ 2 := by
  have a1 : ρ ≤ r₁ := steady_ge_of_drive hI h10 h1 hd1
  have a2 : ρ ≤ r₂ := steady_ge_of_drive hI h20 h2 hd2
  nlinarith [mul_self_le_mul_self hρ0 a1, mul_self_le_mul_self hρ0 a2]

/-- A register whose two units are driven at most `phi I ρ` (`ρ² ≥ 3/5`) holds power at most `2ρ²`. -/
theorem winner_power_le {I r₁ r₂ ρ : ℝ} (hI : 0 ≤ I) (hρ0 : 0 ≤ ρ) (hρ : 3 / 5 ≤ ρ ^ 2) (h10 : 0 ≤ r₁)
    (h20 : 0 ≤ r₂) (hd1 : phi I r₁ ≤ phi I ρ) (hd2 : phi I r₂ ≤ phi I ρ) : r₁ ^ 2 + r₂ ^ 2 ≤ 2 * ρ ^ 2 := by
  have a1 : r₁ ≤ ρ := steady_ge_of_drive hI hρ0 hρ hd1
  have a2 : r₂ ≤ ρ := steady_ge_of_drive hI hρ0 hρ hd2
  nlinarith [mul_self_le_mul_self h10 a1, mul_self_le_mul_self h20 a2]

/-- At amplitude at least 1 the steady drive is at most `(1 + I) ρ⁵`. -/
theorem phi_le_pow5 {I ρ : ℝ} (hI : 0 ≤ I) (hρ : 1 ≤ ρ) : phi I ρ ≤ (1 + I) * ρ ^ 5 := by
  have h2 : 1 ≤ ρ ^ 2 := by nlinarith
  have h4 : 1 ≤ ρ ^ 4 := by nlinarith
  have e : (1 + I) * ρ ^ 5 - phi I ρ = ρ * (I * (ρ ^ 4 - 1) + (ρ ^ 2 - 1 / 5)) := by unfold phi; ring
  have hnn : 0 ≤ ρ * (I * (ρ ^ 4 - 1) + (ρ ^ 2 - 1 / 5)) :=
    mul_nonneg (by linarith) (add_nonneg (mul_nonneg hI (by linarith)) (by linarith))
  linarith

/-- At amplitude² at least 2 the fifth power of the amplitude is at most twice the steady drive. -/
theorem pow5_le_two_phi {I r : ℝ} (hI : 0 ≤ I) (hr0 : 0 ≤ r) (hr : 2 ≤ r ^ 2) : r ^ 5 ≤ 2 * phi I r := by
  have e : 2 * phi I r - r ^ 5 = r * (2 / 5 + 2 * I + r ^ 2 * (r ^ 2 - 2)) := by unfold phi; ring
  have hnn : 0 ≤ r * (2 / 5 + 2 * I + r ^ 2 * (r ^ 2 - 2)) :=
    mul_nonneg hr0 (by nlinarith [mul_nonneg (by linarith : (0 : ℝ) ≤ r ^ 2) (by linarith : (0 : ℝ) ≤ r ^ 2 - 2)])
  linarith

/-- **THE DRIVE IS SUPERLINEAR IN THE AMPLITUDE.** For `ρ ≤ r` with `ρ² ≥ 1/2`, `phi(ρ)/ρ ≤ phi(r)/r` at every
inhibition: `phi(r) ρ − phi(ρ) r = ρ r (r² − ρ²)(r² + ρ² − 1)`. -/
theorem phi_linear_ratio {I ρ r : ℝ} (hρ0 : 0 ≤ ρ) (hρr : ρ ≤ r) (hreg : 1 / 2 ≤ ρ ^ 2) :
    phi I ρ * r ≤ phi I r * ρ := by
  have hr0 : 0 ≤ r := hρ0.trans hρr
  have hsq : ρ ^ 2 ≤ r ^ 2 := by nlinarith
  have e : phi I r * ρ - phi I ρ * r = ρ * r * ((r ^ 2 - ρ ^ 2) * (r ^ 2 + ρ ^ 2 - 1)) := by unfold phi; ring
  have hnn : 0 ≤ ρ * r * ((r ^ 2 - ρ ^ 2) * (r ^ 2 + ρ ^ 2 - 1)) :=
    mul_nonneg (mul_nonneg hρ0 hr0) (mul_nonneg (by linarith) (by linarith))
  linarith

/-- **THE FIFTH-POWER REGIME.** For `ρ ≤ r` with `ρ² ≥ 2 (1/5 + I)`, `phi(ρ)/ρ⁵ ≤ phi(r)/r⁵`:
`phi(r) ρ⁵ − phi(ρ) r⁵ = ρ r (r² − ρ²)(ρ² r² − (1/5 + I)(r² + ρ²))`. -/
theorem phi_pow5_ratio {I ρ r : ℝ} (hρ0 : 0 ≤ ρ) (hρr : ρ ≤ r) (hreg : 2 * (1 / 5 + I) ≤ ρ ^ 2) :
    phi I ρ * r ^ 5 ≤ phi I r * ρ ^ 5 := by
  have hr0 : 0 ≤ r := hρ0.trans hρr
  have hsq : ρ ^ 2 ≤ r ^ 2 := by nlinarith
  have e : phi I r * ρ ^ 5 - phi I ρ * r ^ 5
      = ρ * r * ((r ^ 2 - ρ ^ 2) * (ρ ^ 2 * r ^ 2 - (1 / 5 + I) * (r ^ 2 + ρ ^ 2))) := by unfold phi; ring
  have hc : (1 / 5 + I) * (r ^ 2 + ρ ^ 2) ≤ ρ ^ 2 * r ^ 2 := by
    nlinarith [mul_nonneg (by linarith : (0 : ℝ) ≤ ρ ^ 2 - 2 * (1 / 5 + I)) (sq_nonneg r),
      mul_nonneg (by linarith : (0 : ℝ) ≤ r ^ 2 - 2 * (1 / 5 + I)) (sq_nonneg ρ)]
  have hnn : 0 ≤ ρ * r * ((r ^ 2 - ρ ^ 2) * (ρ ^ 2 * r ^ 2 - (1 / 5 + I) * (r ^ 2 + ρ ^ 2))) :=
    mul_nonneg (mul_nonneg hρ0 hr0) (mul_nonneg (by linarith) (by linarith))
  linarith

/-- **POWER FALLS AT MOST AS THE 2/5 POWER OF THE DRIVE** (where the inhibition is small against the amplitude). If a
unit at amplitude `r` has its drive cut to at least the fraction `(ρ/r)⁵` of `phi I r`, with `ρ ≤ r` and
`ρ² ≥ 2 (1/5 + I)`, its lit steady amplitude `r'` is at least `ρ`. -/
theorem amplitude_of_cut_drive {I ρ r r' : ℝ} (hI : 0 ≤ I) (hρ0 : 0 < ρ) (hρr : ρ ≤ r)
    (hreg : 2 * (1 / 5 + I) ≤ ρ ^ 2) (hr'0 : 0 ≤ r') (hr' : 3 / 5 ≤ r' ^ 2)
    (hcut : phi I r * ρ ^ 5 ≤ phi I r' * r ^ 5) : ρ ≤ r' := by
  have hr0 : 0 < r := hρ0.trans_le hρr
  have h := (phi_pow5_ratio hρ0.le hρr hreg).trans hcut
  exact steady_ge_of_drive hI hr'0 hr' (le_of_mul_le_mul_right h (pow_pos hr0 5))

/-- **POWER FALLS AT MOST AS THE SQUARE OF THE DRIVE** (every inhibition). If a unit at amplitude `r` has its drive cut
to at least the fraction `ρ/r` of `phi I r`, with `ρ ≤ r` and `ρ² ≥ 1/2`, its lit steady amplitude is at least `ρ`. -/
theorem amplitude_of_cut_drive_linear {I ρ r r' : ℝ} (hI : 0 ≤ I) (hρ0 : 0 < ρ) (hρr : ρ ≤ r)
    (hreg : 1 / 2 ≤ ρ ^ 2) (hr'0 : 0 ≤ r') (hr' : 3 / 5 ≤ r' ^ 2)
    (hcut : phi I r * ρ ≤ phi I r' * r) : ρ ≤ r' := by
  have hr0 : 0 < r := hρ0.trans_le hρr
  have h := (phi_linear_ratio hρ0.le hρr hreg).trans hcut
  exact steady_ge_of_drive hI hr'0 hr' (le_of_mul_le_mul_right h hr0)

/-- A unit whose gain is at least `g*` and whose key current is at least `k_lo`, steady at drive `g k`, is driven at
least any `phi I ρ ≤ g* k_lo`. -/
theorem drive_of_gain {I ρ r g gs k klo : ℝ} (hgs : 0 ≤ gs) (hg : gs ≤ g) (hklo : 0 ≤ klo) (hk : klo ≤ k)
    (hss : phi I r = g * k) (hline : phi I ρ ≤ gs * klo) : phi I ρ ≤ phi I r := by
  rw [hss]
  exact hline.trans (mul_le_mul hg hk hklo (hgs.trans hg))

/-- **A WINNER AT THE LIFT.** A unit of a slot whose row match is at least 3/10 (the as-built bar gain's lift edge:
gain 7/5), with key current at least `k_lo`, is driven at least any `phi I ρ ≤ (7/5) k_lo`. -/
theorem drive_at_lift {I ρ r m k klo : ℝ} (hm : 3 / 10 ≤ m) (hklo : 0 ≤ klo) (hk : klo ≤ k)
    (hss : phi I r = DepthLaw.gainAB m * k) (hline : phi I ρ ≤ 7 / 5 * klo) : phi I ρ ≤ phi I r := by
  have hg : DepthLaw.gainAB m = 7 / 5 := DepthLaw.barGain_plateaus.2.1 m hm
  exact drive_of_gain (by norm_num) hg.ge hklo hk hss hline

/-- **THE READ CERTIFICATE FROM THE WINNER'S DRIVE.** If the winner's two units are lit steady states under extra decay
`I_w ≥ 0`, each driven at least `phi I_w ρ`, then a filler unit whose key current is at most `Hk`, whose answer column
is at most `κ` and which sees a mouth of norm at most `M`, with `Hk + κ M ≤ r_th 8 (2ρ² − LIT)`, stays at or below the
switching amplitude: MouthCapture's certificate with the winner's power derived, not measured. -/
theorem read_certified_of_drive {Iw r₁ r₂ ρ lit rt r κ M Hk : ℝ} (A : Fin W → Fin n → ℂ) (m : Fin W → ℂ)
    (k : Fin n) (key : ℂ) (hIw : 0 ≤ Iw) (hρ0 : 0 ≤ ρ) (h10 : 0 ≤ r₁) (h1 : 3 / 5 ≤ r₁ ^ 2) (h20 : 0 ≤ r₂)
    (h2 : 3 / 5 ≤ r₂ ^ 2) (hd1 : phi Iw ρ ≤ phi Iw r₁) (hd2 : phi Iw ρ ≤ phi Iw r₂)
    (hI : 1 / 4 < MouthCapture.winnerInhibition (2 * ρ ^ 2) lit) (hrt0 : 0 ≤ rt)
    (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hr : 0 ≤ r)
    (hss : ‖key + MouthCapture.mouthDrive A m k‖ = phi (MouthCapture.winnerInhibition (r₁ ^ 2 + r₂ ^ 2) lit) r)
    (hκ : 0 ≤ κ) (hcap : Real.sqrt (∑ j, ‖A j k‖ ^ 2) ≤ κ) (hM : Real.sqrt (MouthCapture.powerSq m) ≤ M)
    (hkey : ‖key‖ ≤ Hk) (hbudget : Hk + κ * M ≤ rt * MouthCapture.winnerInhibition (2 * ρ ^ 2) lit) : r ≤ rt := by
  have hP : 2 * ρ ^ 2 ≤ r₁ ^ 2 + r₂ ^ 2 := winner_power_ge hIw hρ0 h10 h1 h20 h2 hd1 hd2
  have hmono : MouthCapture.winnerInhibition (2 * ρ ^ 2) lit
      ≤ MouthCapture.winnerInhibition (r₁ ^ 2 + r₂ ^ 2) lit := by
    unfold MouthCapture.winnerInhibition; linarith
  exact MouthCapture.column_capped_held_out A m k key (lt_of_lt_of_le hI hmono) hrt0 hrt hr hss hκ hcap hM hkey
    (hbudget.trans (mul_le_mul_of_nonneg_left hmono hrt0))

/-- **A WEAKLY DRIVEN WINNER IS OUTSIDE THE CERTIFICATE.** If the winner's two units are driven at most `phi I_w ρ`
(`ρ² ≥ 3/5`) and the supply at power `2ρ²` is below the demand, `r_th 8 (2ρ² − LIT) < Hk + κ M`, the certificate's
inequality fails at the winner's own power. (The certificate does not apply; the recall itself is not judged.) -/
theorem not_certified_of_weak_drive {Iw r₁ r₂ ρ lit rt κ M Hk : ℝ} (hIw : 0 ≤ Iw) (hρ0 : 0 ≤ ρ)
    (hρ : 3 / 5 ≤ ρ ^ 2) (h10 : 0 ≤ r₁) (h20 : 0 ≤ r₂) (hd1 : phi Iw r₁ ≤ phi Iw ρ) (hd2 : phi Iw r₂ ≤ phi Iw ρ)
    (hrt0 : 0 ≤ rt) (hneed : rt * MouthCapture.winnerInhibition (2 * ρ ^ 2) lit < Hk + κ * M) :
    ¬ (Hk + κ * M ≤ rt * MouthCapture.winnerInhibition (r₁ ^ 2 + r₂ ^ 2) lit) := by
  have hP : r₁ ^ 2 + r₂ ^ 2 ≤ 2 * ρ ^ 2 := winner_power_le hIw hρ0 hρ h10 h20 hd1 hd2
  have hmono : MouthCapture.winnerInhibition (r₁ ^ 2 + r₂ ^ 2) lit
      ≤ MouthCapture.winnerInhibition (2 * ρ ^ 2) lit := by
    unfold MouthCapture.winnerInhibition; linarith
  intro h
  exact absurd (h.trans (mul_le_mul_of_nonneg_left hmono hrt0)) (not_le.mpr hneed)

/-- **THE CERTIFIED SHARE.** If a recall is certified unless its winner is below the lift (probability `pLow ≤ ε_R`) or
its demand is out of range (probability `pBig ≤ ε_M`), the certified share is at least `1 − ε_R − ε_M`. The
probabilities are given reals. -/
theorem certified_share_ge {pCert pLow pBig εR εM : ℝ} (hunion : 1 - pLow - pBig ≤ pCert) (hlow : pLow ≤ εR)
    (hbig : pBig ≤ εM) : 1 - εR - εM ≤ pCert := by linarith

/-- **THE READ CERTIFICATE AT EVERY DEPTH.** At every depth `D` whose training budget `P(D)` brings the right home's
two-mode mean match to DepthLaw's certified line (`writesNeeded (3/2) (θ_R + 1/2) x(D) ≤ 8 P(D)`,
`x(D) = ε(D) η s²(D)/7`), with the winner's lift tail as DepthLaw's H3 and the demand out of range with probability at
most `ε_M`, the read certificate covers at least `1 − ε_R − ε_M` of the recalls. DepthLaw's `certified_budget` bounds
the least such `P(D)` by `log(3/(2(1 − θ_R)))/(8 x₀) (D/D₀)^β + 1`. -/
theorem read_certificate_depth {σ εR εM η : ℝ} (s2 ε rf : ℕ → ℝ) (P : ℕ → ℕ) (pCert pLow pBig mR : ℕ → ℝ)
    (hσ : 0 < σ) (hεR0 : 0 < εR) (hεR1 : εR ≤ 1) (hhead : DepthLaw.liftLine σ εR < 1)
    (hx : ∀ D, 0 < ε D * η * s2 D / 7 ∧ ε D * η * s2 D / 7 < 1) (hfast : ∀ D, 0 ≤ rf D)
    (hP : ∀ D, ReadingBudget.writesNeeded (3 / 2) (DepthLaw.liftLine σ εR + 1 / 2) (ε D * η * s2 D / 7) ≤ 8 * P D)
    (hmR : ∀ D, DepthLaw.ownMean (rf D) (ε D * η * s2 D / 7) (8 * P D) ≤ mR D)
    (htR : ∀ D, 3 / 10 ≤ mR D → pLow D ≤ DepthLaw.liftTail σ (mR D))
    (hbig : ∀ D, pBig D ≤ εM) (hunion : ∀ D, 1 - pLow D - pBig D ≤ pCert D) :
    ∀ D : ℕ, 1 - εR - εM ≤ pCert D := by
  intro D
  obtain ⟨hx0, hx1⟩ := hx D
  have hθR : 3 / 10 ≤ DepthLaw.liftLine σ εR := DepthLaw.liftLine_ge hσ.le
  have hk : ReadingBudget.writesNeeded (3 / 2) (DepthLaw.liftLine σ εR + 1 / 2) (ε D * η * s2 D / 7) ≤
      ((8 * P D : ℕ) : ℝ) := by push_cast; exact hP D
  have hown : DepthLaw.liftLine σ εR ≤ DepthLaw.ownMean (rf D) (ε D * η * s2 D / 7) (8 * P D) :=
    DepthLaw.lift_writes (by linarith) hhead hx0 hx1 (hfast D) (8 * P D) hk
  have hpR : pLow D ≤ εR :=
    (htR D (by linarith [hmR D])).trans (DepthLaw.liftTail_le hσ hεR0 hεR1 (hown.trans (hmR D)))
  exact certified_share_ge (hunion D) hpR (hbig D)

/-- **AS BUILT.** At the worst constants of the twelve runs of 64 and 128 back (key currents at most 5.7, answer
columns at most 2, mouth norm at most 12, `LIT = 2·0.526²`), a winner whose two units are lit steady states driven at
least `phi I_w (49/25)` (power at least 7.68) holds every filler unit out, at every winner inhibition `I_w ≥ 0`. -/
theorem read_certified_as_built {Iw r₁ r₂ rt r : ℝ} (A : Fin W → Fin n → ℂ) (m : Fin W → ℂ) (k : Fin n)
    (key : ℂ) (hIw : 0 ≤ Iw) (h10 : 0 ≤ r₁) (h1 : 3 / 5 ≤ r₁ ^ 2) (h20 : 0 ≤ r₂) (h2 : 3 / 5 ≤ r₂ ^ 2)
    (hd1 : phi Iw (49 / 25) ≤ phi Iw r₁) (hd2 : phi Iw (49 / 25) ≤ phi Iw r₂)
    (hrt0 : 0 ≤ rt) (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hr : 0 ≤ r)
    (hss : ‖key + MouthCapture.mouthDrive A m k‖
      = phi (MouthCapture.winnerInhibition (r₁ ^ 2 + r₂ ^ 2) (2 * (526 / 1000) ^ 2)) r)
    (hcap : Real.sqrt (∑ j, ‖A j k‖ ^ 2) ≤ 2) (hM : Real.sqrt (MouthCapture.powerSq m) ≤ 12)
    (hkey : ‖key‖ ≤ 57 / 10) : r ≤ rt := by
  have hrt21 := MouthCapture.rt_gt hrt0 hrt
  have hI0 : (57 : ℝ) ≤ MouthCapture.winnerInhibition (2 * (49 / 25) ^ 2) (2 * (526 / 1000) ^ 2) := by
    unfold MouthCapture.winnerInhibition; norm_num
  have hsup : 21 / 40 * 57 ≤ rt * MouthCapture.winnerInhibition (2 * (49 / 25) ^ 2) (2 * (526 / 1000) ^ 2) :=
    mul_le_mul hrt21.le hI0 (by norm_num) hrt0
  have hdem : (57 / 10 : ℝ) + 2 * 12 ≤ 21 / 40 * 57 := by norm_num
  exact read_certified_of_drive A m k key hIw (by norm_num) h10 h1 h20 h2 hd1 hd2 (by linarith) hrt0 hrt hr hss
    (by norm_num) hcap hM hkey (hdem.trans hsup)

/-! ## Bounded theorem-graph surface -/

def node_phi_lit_strictMono : NodeMeta :=
  { decl := ``phi_lit_strictMono, rung := 0, kind := .proven, root := .mathematics,
    title := "At every extra decay I >= 0 the steady drive of a bistable hidden unit, h = r (1/5 + I - r^2 + r^4), is strictly increasing on amplitudes with r^2 >= 3/5: the lit branch rises with the drive also for a winner lit alone",
    paper := "WinnerPower.lean; DrivenLighting.lean" }

def node_winner_power_ge : NodeMeta :=
  { decl := ``winner_power_ge, rung := 0, kind := .proven, root := .mathematics,
    title := "THE WINNER'S POWER FROM ITS DRIVE: a register whose two units are lit steady states, each driven at least phi_I(rho), holds power at least 2 rho^2",
    paper := "WinnerPower.lean; v15/DESIGN.md 11.265" }

def node_winner_power_le : NodeMeta :=
  { decl := ``winner_power_le, rung := 0, kind := .proven, root := .mathematics,
    title := "A register whose two units are driven at most phi_I(rho), rho^2 >= 3/5, holds power at most 2 rho^2",
    paper := "WinnerPower.lean" }

def node_amplitude_of_cut_drive : NodeMeta :=
  { decl := ``amplitude_of_cut_drive, rung := 0, kind := .proven, root := .mathematics,
    title := "POWER FALLS AT MOST AS THE 2/5 POWER OF THE DRIVE where the inhibition is small against the amplitude (rho^2 >= 2 (1/5 + I)): a drive cut to at least the fraction (rho/r)^5 leaves a lit amplitude of at least rho",
    paper := "WinnerPower.lean" }

def node_amplitude_of_cut_drive_linear : NodeMeta :=
  { decl := ``amplitude_of_cut_drive_linear, rung := 0, kind := .proven, root := .mathematics,
    title := "At every inhibition a drive cut to at least the fraction rho/r (rho^2 >= 1/2) leaves a lit amplitude of at least rho: power falls at most as the square of the drive",
    paper := "WinnerPower.lean" }

def node_drive_at_lift : NodeMeta :=
  { decl := ``drive_at_lift, rung := 0, kind := .proven, root := .unrooted,
    imports := ["the unit's drive is its key current times its slot's input gain, the as-built bar gain of the slot's row match (organism.py _gain_onset; DepthLaw.gainAB)"],
    title := "A unit of a slot whose row match is at least 3/10 (gain 7/5), with key current at least k_lo, is driven at least any phi_I(rho) <= (7/5) k_lo",
    paper := "WinnerPower.lean; DepthLaw.lean" }

def node_read_certified_of_drive : NodeMeta :=
  { decl := ``read_certified_of_drive, rung := 0, kind := .proven, root := .unrooted,
    imports := ["the steady-state model of single units (DrivenLighting's scope: no noise, no transient, no coupling between a register's two units); the winner's units lit at r^2 >= 3/5 (hypothesis)",
                "open: the steady law has not been measured per recall (read_cert.py's P_rec is the smallest power in the recall window; the stored certificates hold summaries only)"],
    title := "THE READ CERTIFICATE FROM THE WINNER'S DRIVE: if the winner's two units are driven at least phi_I(rho), a filler unit with key current + column x mouth norm at most r_th 8 (2 rho^2 - LIT) is held out of the recall",
    paper := "WinnerPower.lean; MouthCapture.lean; v15/DESIGN.md 11.262, 11.265" }

def node_not_certified_of_weak_drive : NodeMeta :=
  { decl := ``not_certified_of_weak_drive, rung := 0, kind := .proven, root := .unrooted,
    imports := ["the steady-state model of single units (DrivenLighting's scope)"],
    title := "A winner whose two units are driven at most phi_I(rho) is outside the read certificate when r_th 8 (2 rho^2 - LIT) is below the fillers' demand (the certificate does not apply; the recall is not judged)",
    paper := "WinnerPower.lean; v15/DESIGN.md 11.265" }

def node_read_certificate_depth : NodeMeta :=
  { decl := ``read_certificate_depth, rung := 0, kind := .proven, root := .mathematics,
    imports := ["H2: the right home's mean match follows DepthLaw's two-mode law at x(D) = eps(D) eta s^2(D)/7 (hypothesis; measured)",
                "H3: the winner's lift tail is sub-Gaussian (hypothesis)",
                "per recall, certified unless the winner is below the lift or the demand is out of range (read_certified_of_drive and drive_at_lift applied per recall; taken as an inequality on given probabilities)"],
    title := "THE READ CERTIFICATE AT EVERY DEPTH: at a budget that brings the right home's mean match to the depth law's certified line, the read certificate covers at least 1 - eps_R - eps_M of the recalls; DepthLaw.certified_budget bounds that budget by a constant times (D/D0)^beta plus 1",
    paper := "WinnerPower.lean; DepthLaw.lean; v15/DESIGN.md 11.213, 11.265" }

def node_read_certified_as_built : NodeMeta :=
  { decl := ``read_certified_as_built, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.262, 11.265 (the stored certificates of six runs at 64 back and six at 128 back): filler key currents at most 5.66, answer columns at most 2.00, mouth norm at most 11.97",
                "open: the winner's inhibition and key currents are not measured; the drive the winner needs is not checked against the organism's drives"],
    title := "As built: at key currents at most 5.7, columns at most 2 and mouth norm at most 12, a winner whose two units are driven at least phi_I(49/25) (power at least 7.68) holds every filler unit out, at every winner inhibition I >= 0",
    paper := "WinnerPower.lean; v15/DESIGN.md 11.265" }

end Foundation.Rung0.WinnerPower
