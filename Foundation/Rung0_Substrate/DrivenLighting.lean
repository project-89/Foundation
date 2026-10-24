/-
Rung 0 (the bridge from the oscillator to the screen's static model) — A DRIVEN HIDDEN UNIT IS LIT EXACTLY WHEN ITS
DRIVE EXCEEDS THE SWITCHING AMPLITUDE TIMES ITS EXTRA DECAY. SO A QUENCH IS WORTH ITS SIZE TIMES 0.526 IN DRIVE, A
LIT WINNER HOLDS OUT EVERY RIVAL BELOW r_th TIMES ITS LATERAL INHIBITION, AND A RESET QUENCH OF 4 CANNOT STOP A
STRONGLY DRIVEN REGISTER FROM WINNING AGAIN.

A hidden unit of the organism (organism/body.py, dynamics.py) obeys, in the phase of its drive,

    dr/dt = (e - I + r² - r⁴) r + h,     e = -1/5 (its excitability), I >= 0 its extra decay (inhibition, quench),

h >= 0 the magnitude of its drive (its key current). Its steady states satisfy h = phi_I(r) = r (1/5 + I - r² + r⁴).
The switching amplitude r_th = 0.5257 is the root of r⁴ - r² + 1/5 = 0 below the lit state; at it phi_I(r_th) = r_th I.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `phi_strictMono`: for I > 1/4, phi_I is strictly increasing on r >= 0 (its slope is at least I - 1/4). The proof
  rests on 9 (a⁴ + a³b + a²b² + ab³ + b⁴) - 5 (a² + ab + b²)² = (a - b)² (4a² + 7ab + 4b²).
* `lit_iff_drive` (THE BRIDGE): for I > 1/4, a steady state is above the switching amplitude iff h > r_th I. A unit
  under extra decay I lights exactly when its drive beats r_th I: the static model's "admitted iff drive > threshold"
  (FeedforwardScreen.lean), with the threshold derived from the oscillator.
* `quench_is_decay`, `lit_iff_drive_quenched`: lowering a unit's excitability by q is the same as adding q to its
  decay, so a quenched unit lights iff h > r_th (I + q).
* `relight_of_strong_drive` (WHY RESETS FAIL): a rejected register with drive h > r_th (I + q) lights again, whatever
  else happens. In the organism h is 3 to 25 (live match times about 31 at width 64), so a reset quench of q = 4
  (worth 2.1 of drive) stops only registers driven below r_th (I + 4); design record 11.26 measured 5-8 repeat wins
  per failed search, and d280 measured rejected winners winning the next race.
* `held_out_below`: a unit whose drive is at most r_th times its inhibition stays at or below the switching
  amplitude. A lit winner of power P inhibits every other register at 2 x 4 x (P - LIT_THRESHOLD), about 43 at
  P = 6, so it holds out every rival driven below about 23: INCUMBENCY (11.35), the reason the gap must clear the
  body before the next race (GapClearance.lean).

SCOPE: steady states of one unit in the phase of its drive, I > 1/4 (where the steady response is single-valued);
no noise, no transient race (which unit reaches threshold first), no coupling to its register partner.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.DrivenLighting

open Foundation.Meta

/-- The steady-state drive of a hidden unit at amplitude `r` under extra decay `I`: `h = r (1/5 + I - r² + r⁴)`. -/
noncomputable def phi (I r : ℝ) : ℝ := r * (1 / 5 + I - r ^ 2 + r ^ 4)

/-- The key inequality: `9 S₄ - 5 S₂² = (a - b)² (4a² + 7ab + 4b²)`. -/
theorem sum4_ge (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    5 * (a ^ 2 + a * b + b ^ 2) ^ 2 ≤ 9 * (a ^ 4 + a ^ 3 * b + a ^ 2 * b ^ 2 + a * b ^ 3 + b ^ 4) := by
  have e : 9 * (a ^ 4 + a ^ 3 * b + a ^ 2 * b ^ 2 + a * b ^ 3 + b ^ 4) - 5 * (a ^ 2 + a * b + b ^ 2) ^ 2
      = (a - b) ^ 2 * (4 * a ^ 2 + 7 * a * b + 4 * b ^ 2) := by ring
  have : 0 ≤ (a - b) ^ 2 * (4 * a ^ 2 + 7 * a * b + 4 * b ^ 2) :=
    mul_nonneg (sq_nonneg _) (by positivity)
  linarith

/-- **THE STEADY RESPONSE IS SINGLE-VALUED ABOVE I = 1/4.** For `I > 1/4`, `phi I` is strictly increasing on `r ≥ 0`. -/
theorem phi_strictMono {I a b : ℝ} (hI : 1 / 4 < I) (ha : 0 ≤ a) (hab : a < b) : phi I a < phi I b := by
  have hb : 0 ≤ b := le_trans ha hab.le
  set S2 := a ^ 2 + a * b + b ^ 2
  set S4 := a ^ 4 + a ^ 3 * b + a ^ 2 * b ^ 2 + a * b ^ 3 + b ^ 4
  have hS4 : 5 * S2 ^ 2 ≤ 9 * S4 := sum4_ge a b ha hb
  -- S4 - S2 >= (5/9) S2² - S2 >= -9/20
  have hbr : -(9 / 20) ≤ S4 - S2 := by nlinarith [sq_nonneg (S2 - 9 / 10)]
  have e : phi I b - phi I a = (b - a) * ((1 / 5 + I) - S2 + S4) := by
    simp only [phi, S2, S4]; ring
  have hpos : 0 < (b - a) * ((1 / 5 + I) - S2 + S4) := mul_pos (by linarith) (by linarith)
  linarith

/-- At the switching amplitude (`r_th⁴ - r_th² + 1/5 = 0`) the steady drive is exactly `r_th I`. -/
theorem phi_at_threshold {I rt : ℝ} (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) : phi I rt = rt * I := by
  have : rt * (1 / 5 + I - rt ^ 2 + rt ^ 4) = rt * I + rt * (rt ^ 4 - rt ^ 2 + 1 / 5) := by ring
  simp only [phi, this, hrt, mul_zero, add_zero]

/-- **THE BRIDGE: LIT IFF THE DRIVE BEATS r_th TIMES THE DECAY.** For `I > 1/4`, a steady state `h = phi I r` with
`r ≥ 0` lies above the switching amplitude iff `h > r_th I`. -/
theorem lit_iff_drive {I rt r h : ℝ} (hI : 1 / 4 < I) (hrt0 : 0 ≤ rt) (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0)
    (hr : 0 ≤ r) (hss : h = phi I r) : rt < r ↔ rt * I < h := by
  rw [hss, ← phi_at_threshold (I := I) hrt]
  constructor
  · exact phi_strictMono hI hrt0
  · intro h'
    by_contra hle
    push Not at hle
    rcases hle.lt_or_eq with hlt | heq
    · have := phi_strictMono hI hr hlt
      linarith
    · rw [heq] at h'
      exact lt_irrefl _ h'

/-- **A QUENCH IS A DECAY.** Lowering the excitability by `q` gives the same steady states as adding `q` to the
extra decay. -/
theorem quench_is_decay (I q r : ℝ) :
    r * ((1 / 5 + q) + I - r ^ 2 + r ^ 4) = phi (I + q) r := by
  simp only [phi]; ring

/-- A quenched unit (excitability lowered by `q ≥ 0`) lights iff its drive beats `r_th (I + q)`. -/
theorem lit_iff_drive_quenched {I q rt r h : ℝ} (hI : 1 / 4 < I) (hq : 0 ≤ q) (hrt0 : 0 ≤ rt)
    (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hr : 0 ≤ r) (hss : h = r * ((1 / 5 + q) + I - r ^ 2 + r ^ 4)) :
    rt < r ↔ rt * (I + q) < h := by
  rw [quench_is_decay] at hss
  exact lit_iff_drive (by linarith) hrt0 hrt hr hss

/-- **WHY A SMALL RESET QUENCH FAILS.** A rejected register quenched by `q` whose drive still beats `r_th (I + q)`
sits above the switching amplitude in every steady state: it lights again. -/
theorem relight_of_strong_drive {I q rt r h : ℝ} (hI : 1 / 4 < I) (hq : 0 ≤ q) (hrt0 : 0 ≤ rt)
    (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hr : 0 ≤ r) (hss : h = r * ((1 / 5 + q) + I - r ^ 2 + r ^ 4))
    (hstrong : rt * (I + q) < h) : rt < r :=
  (lit_iff_drive_quenched hI hq hrt0 hrt hr hss).mpr hstrong

/-- **INCUMBENCY: A LIT WINNER HOLDS OUT EVERY WEAKER RIVAL.** A unit under inhibition `I > 1/4` whose drive is at most
`r_th I` stays at or below the switching amplitude. -/
theorem held_out_below {I rt r h : ℝ} (hI : 1 / 4 < I) (hrt0 : 0 ≤ rt) (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0)
    (hr : 0 ≤ r) (hss : h = phi I r) (hweak : h ≤ rt * I) : r ≤ rt := by
  by_contra hgt
  push Not at hgt
  have := (lit_iff_drive hI hrt0 hrt hr hss).mp hgt
  linarith

/-! ## Bounded theorem-graph surface -/

def node_phi_strictMono : NodeMeta :=
  { decl := ``phi_strictMono, rung := 0, kind := .proven, root := .mathematics,
    title := "The steady drive of a bistable hidden unit, h = r (1/5 + I - r^2 + r^4), is strictly increasing in r >= 0 once the extra decay I exceeds 1/4",
    paper := "DrivenLighting.lean" }

def node_lit_iff_drive : NodeMeta :=
  { decl := ``lit_iff_drive, rung := 0, kind := .proven, root := .mathematics,
    title := "A driven bistable hidden unit under extra decay I > 1/4 sits above its switching amplitude r_th iff its drive exceeds r_th I: the screen's admission threshold derived from the oscillator",
    paper := "DrivenLighting.lean; FeedforwardScreen.lean" }

def node_lit_iff_drive_quenched : NodeMeta :=
  { decl := ``lit_iff_drive_quenched, rung := 0, kind := .proven, root := .mathematics,
    title := "Lowering a hidden unit's excitability by q is the same as adding q to its decay: a quenched unit lights iff its drive exceeds r_th (I + q)",
    paper := "DrivenLighting.lean" }

def node_relight_of_strong_drive : NodeMeta :=
  { decl := ``relight_of_strong_drive, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: 11.26, a rejected register's quench of 4 does not stop it winning again (5-8 repeat wins per failed search)",
                "receipt: d280 (DESIGN 11.60), rejected winners win the next race; drives at width 64 are 3-25 against a quench of 4 worth 2.1"],
    title := "A rejected register quenched by q whose drive still exceeds r_th (I + q) lights again: a reset quench small against the drive cannot end a search",
    paper := "DrivenLighting.lean; v15/DESIGN.md 11.26, 11.60" }

def node_held_out_below : NodeMeta :=
  { decl := ``held_out_below, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: 11.35, an engaged register keeps the cue against a rival with up to 1.33 times its drive",
                "receipt: d280 (DESIGN 11.60), a lit winner's lateral inhibition (about 43 at power 6) holds out rivals driven below about 23; first reads of a new cue lost to the previous cue's register"],
    title := "A unit whose drive is at most r_th times its inhibition stays at or below the switching amplitude: a lit winner holds out every rival driven below r_th times its lateral inhibition",
    paper := "DrivenLighting.lean; v15/DESIGN.md 11.35, 11.60" }

end Foundation.Rung0.DrivenLighting
