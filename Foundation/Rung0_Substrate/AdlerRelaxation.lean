/-
Rung 0 (how long a window must be) — A PHASE PULLED TOWARD A DRIVE BY ADLER'S LAW, dψ/dt = -g sin ψ, IS
ψ(t) = 2 arctan(tan(ψ₀/2) e^{-g t}), AND IT IS WITHIN ε OF THE DRIVE EXACTLY FROM t = (1/g) log(|tan(ψ₀/2)| / tan(ε/2))
ON: THE RECALL WINDOW MUST LAST THAT LONG, AND A WEAKER ANSWER (SMALLER g) NEEDS PROPORTIONALLY LONGER.

In the organism (experiments/lm_core/organism) every unit runs at one frequency (rotating frame). During the recall the
lit register pushes each mouth unit with a drive of size D at the phase of its stored answer; a mouth unit of amplitude
r then turns toward that phase by Adler's law with no detuning, dψ/dt = -(D/r) sin ψ, where ψ is its phase error. The
same law, with the cue clamp in place of the answer (g = CLAMP / r = 3), governs how fast a sensory unit locks to a cue.
The reduction from the oscillator to Adler's law (amplitude held at its steady value) is the scope of this file, not a
theorem in it.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `sin_two_arctan`: sin(2 arctan v) = 2v / (1 + v²).
* `adler_solution`: ψ(t) = 2 arctan(u₀ e^{-g t}) satisfies dψ/dt = -g sin ψ(t) at every t (u₀ = tan(ψ₀/2)).
* `adler_settled_iff`: for g > 0, u₀ ≠ 0 and 0 < ε < π, |ψ(t)| ≤ ε iff t ≥ (1/g) log(|u₀| / tan(ε/2)).
  A phase starting half a turn off (|ψ₀| near π, |u₀| large) needs the longest; at g = 0.55 (the median answer drive,
  0.60, on a mouth unit of amplitude 1.1; DESIGN 11.63) a phase starting 170 degrees off is within 30 degrees after 6.8
  time units (680 steps), one starting 90 degrees off after 2.4 (240 steps). Halving the drive doubles every time.

SCOPE: one phase, a constant drive of fixed phase, no noise, no coupling between mouth units; the read itself
(read_mouth) is decided by the whole mouth pattern and can be right before every unit has settled.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.AdlerRelaxation

open Foundation.Meta Real

/-- `sin (2 arctan v) = 2 v / (1 + v²)`. -/
theorem sin_two_arctan (v : ℝ) : Real.sin (2 * Real.arctan v) = 2 * v / (1 + v ^ 2) := by
  have h1 : (0 : ℝ) < 1 + v ^ 2 := by positivity
  have hs : Real.sqrt (1 + v ^ 2) * Real.sqrt (1 + v ^ 2) = 1 + v ^ 2 := Real.mul_self_sqrt h1.le
  have hs0 : Real.sqrt (1 + v ^ 2) ≠ 0 := (Real.sqrt_pos.mpr h1).ne'
  rw [Real.sin_two_mul, Real.sin_arctan, Real.cos_arctan]
  field_simp
  rw [Real.sq_sqrt h1.le]

/-- The phase error of a unit pulled by Adler's law from `ψ₀ = 2 arctan u₀`. -/
noncomputable def adlerPhase (g u₀ t : ℝ) : ℝ := 2 * Real.arctan (u₀ * Real.exp (-g * t))

/-- **ADLER'S LAW IS SOLVED EXACTLY.** `ψ(t) = 2 arctan(u₀ e^{-g t})` satisfies `dψ/dt = -g sin ψ(t)`. -/
theorem adler_solution (g u₀ t : ℝ) :
    HasDerivAt (adlerPhase g u₀) (-g * Real.sin (adlerPhase g u₀ t)) t := by
  have hlin : HasDerivAt (fun s => -g * s) (-g) t := by
    simpa using (hasDerivAt_id' t).const_mul (-g)
  have hexp : HasDerivAt (fun s => u₀ * Real.exp (-g * s)) (u₀ * (Real.exp (-g * t) * -g)) t :=
    (hlin.exp).const_mul u₀
  have harc := hexp.arctan
  have h2 := harc.const_mul 2
  unfold adlerPhase
  convert h2 using 1
  rw [sin_two_arctan]
  have h1 : (0 : ℝ) < 1 + (u₀ * Real.exp (-g * t)) ^ 2 := by positivity
  field_simp

/-- **WHEN THE PHASE HAS SETTLED.** For `g > 0`, `u₀ ≠ 0` and `0 < ε < π`, the phase error is within `ε` exactly from
`t = (1/g) log(|u₀| / tan(ε/2))` on. -/
theorem adler_settled_iff {g u₀ ε t : ℝ} (hg : 0 < g) (hu : u₀ ≠ 0) (hε : 0 < ε) (hεπ : ε < π) :
    |adlerPhase g u₀ t| ≤ ε ↔ (1 / g) * Real.log (|u₀| / Real.tan (ε / 2)) ≤ t := by
  have hhalf0 : 0 < ε / 2 := by linarith
  have hhalfπ : ε / 2 < π / 2 := by linarith
  have htan : 0 < Real.tan (ε / 2) := Real.tan_pos_of_pos_of_lt_pi_div_two hhalf0 hhalfπ
  have hupos : 0 < |u₀| := abs_pos.mpr hu
  set v := u₀ * Real.exp (-g * t) with hv
  have hvabs : |v| = |u₀| * Real.exp (-g * t) := by
    rw [hv, abs_mul, abs_of_pos (Real.exp_pos _)]
  -- |2 arctan v| ≤ ε  ↔  |v| ≤ tan(ε/2)
  have step1 : |adlerPhase g u₀ t| ≤ ε ↔ |v| ≤ Real.tan (ε / 2) := by
    unfold adlerPhase
    rw [← hv, abs_mul, abs_two]
    have hatan_abs : |Real.arctan v| = Real.arctan |v| := by
      rcases le_or_gt 0 v with h | h
      · have hnn : 0 ≤ Real.arctan v := by simpa using Real.arctan_strictMono.monotone h
        rw [abs_of_nonneg h, abs_of_nonneg hnn]
      · have hneg : Real.arctan v < 0 := by simpa using Real.arctan_strictMono h
        rw [abs_of_neg h, abs_of_neg hneg, Real.arctan_neg]
    rw [hatan_abs]
    have key : Real.arctan |v| ≤ ε / 2 ↔ |v| ≤ Real.tan (ε / 2) := by
      conv_lhs => rw [← Real.arctan_tan (by linarith [Real.pi_pos] : -(π / 2) < ε / 2) hhalfπ]
      exact Real.arctan_strictMono.le_iff_le
    constructor
    · intro h
      exact key.mp (by linarith)
    · intro h
      have := key.mpr h
      linarith
  rw [step1, hvabs]
  -- |u₀| e^{-g t} ≤ tan(ε/2)  ↔  (1/g) log(|u₀| / tan(ε/2)) ≤ t
  rw [← le_div_iff₀' hupos, ← Real.log_le_log_iff (Real.exp_pos _) (div_pos htan hupos), Real.log_exp,
    Real.log_div htan.ne' hupos.ne', Real.log_div hupos.ne' htan.ne']
  rw [one_div_mul_eq_div, div_le_iff₀ hg]
  constructor <;> intro h <;> linarith

/-! ## Bounded theorem-graph surface -/

def node_adler_solution : NodeMeta :=
  { decl := ``adler_solution, rung := 0, kind := .proven, root := .mathematics,
    title := "Adler's law without detuning, dψ/dt = -g sin ψ, is solved exactly by ψ(t) = 2 arctan(tan(ψ₀/2) e^{-g t})",
    paper := "AdlerRelaxation.lean" }

def node_adler_settled_iff : NodeMeta :=
  { decl := ``adler_settled_iff, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: organism Timing (organism.py), the recall window during which the lit register pulls each mouth unit toward its answer's phase",
                "receipt: DESIGN 11.63, the window-length derivation and the d284 settling probe"],
    title := "A phase pulled by Adler's law is within ε of its drive exactly from t = (1/g) log(|tan(ψ₀/2)| / tan(ε/2)): the recall window must last that long, and halving the answer's drive doubles it",
    paper := "AdlerRelaxation.lean; v15/DESIGN.md 11.63" }

end Foundation.Rung0.AdlerRelaxation
