/-
Rung 0 (a substrate design, stated over its own representation) — BELLS THAT RING CARRY A CLOCK: TWO BELLS OF ONE
SLOT, STRUCK TO THE SAME PHASE, DRIFT APART AS (omega_0 - omega_1) tau WHATEVER THE STRIKE'S PHASE; A QUARTER TURN PER
STEP PUTS NEIGHBOURING AGES IN QUADRATURE; AND THE CLOCK BLURS AS THE BELL FADES, BY A LAW IN CLOSED FORM.

DESIGN 11.162 (organism.py, bell_omega and gate_phase): each bell turns, dz/dt = (-r + i omega) z between strikes, so a
strike of size A at phase phi leaves z(tau) = A e^{i phi} e^{(-r + i omega) tau}. The physical gate reads a slot's age
from the phase of its fastest bell relative to its second (both struck toward the same phase), which removes 11.155's
aliasing of the last item's echo with the one before.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `conj_bell`: a struck bell's conjugate is the same bell with its phase and frequency reversed.
* `relative_phase_law` (THE CLOCK): z_0 conj(z_1) = A_0 A_1 e^{-(r_0 + r_1) tau} e^{i (omega_0 - omega_1) tau}: the strike's
  phase phi cancels, so the relative phase is (omega_0 - omega_1) tau, a clock of the time since the strike.
* `quadrature`: features turned by e^{i theta k} at ages k and k + 1 have real inner product cos theta; at theta = pi/2
  (a quarter turn per step) it is 0: neighbouring ages are orthogonal features.
* `phase_variance_integral` (THE BLUR): the phase diffusion rate T/|z|^2 = (T/A^2) e^{2 r s} of a fading bell
  (MemoryKernel: D = T/a^2) integrates over [0, tau] to (T/(2 r A^2)) (e^{2 r tau} - 1).
* `phase_variance_le_iff`: the accumulated phase variance stays at most v exactly while
  tau <= log(1 + 2 r A^2 v / T) / (2 r): the clock's horizon, logarithmic in the strike's energy over the temperature.

SCOPE (what is NOT shown): the strike's finite duration (the bell is pulled toward the slot while it rotates), the
Euler step (the organism applies the rotation exactly), and the learning of the phase-told coupling.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.PhaseClock

open Foundation.Meta
open Complex

/-- A bell struck to amplitude `A` at phase `φ`, after `τ` time units: `A e^{iφ + (-r + iω) τ}`. -/
noncomputable def bell (A φ r ω τ : ℝ) : ℂ := (A : ℂ) * exp ((φ : ℂ) * I + (-(r : ℂ) + (ω : ℂ) * I) * (τ : ℂ))

/-- Its conjugate: the same bell with the phase and the frequency reversed. -/
theorem conj_bell (A φ r ω τ : ℝ) :
    (starRingEnd ℂ) (bell A φ r ω τ) = (A : ℂ) * exp (-(φ : ℂ) * I + (-(r : ℂ) - (ω : ℂ) * I) * (τ : ℂ)) := by
  unfold bell
  rw [map_mul, Complex.conj_ofReal, ← Complex.exp_conj]
  congr 2
  simp only [map_add, map_mul, map_neg, Complex.conj_ofReal, Complex.conj_I]
  ring

/-- **THE CLOCK.** Two bells struck to the same phase: the phase cancels in `z₀ conj z₁`. -/
theorem relative_phase_law (A0 A1 φ r0 r1 ω0 ω1 τ : ℝ) :
    bell A0 φ r0 ω0 τ * (starRingEnd ℂ) (bell A1 φ r1 ω1 τ)
      = ((A0 * A1 * Real.exp (-((r0 + r1) * τ)) : ℝ) : ℂ) * exp ((((ω0 - ω1) * τ : ℝ) : ℂ) * I) := by
  rw [conj_bell]
  unfold bell
  rw [show (A0 : ℂ) * exp ((φ : ℂ) * I + (-(r0 : ℂ) + (ω0 : ℂ) * I) * (τ : ℂ))
        * ((A1 : ℂ) * exp (-(φ : ℂ) * I + (-(r1 : ℂ) - (ω1 : ℂ) * I) * (τ : ℂ)))
      = (A0 : ℂ) * A1 * (exp ((φ : ℂ) * I + (-(r0 : ℂ) + (ω0 : ℂ) * I) * (τ : ℂ))
        * exp (-(φ : ℂ) * I + (-(r1 : ℂ) - (ω1 : ℂ) * I) * (τ : ℂ))) by ring]
  rw [← exp_add]
  push_cast
  conv_rhs => rw [mul_assoc, ← exp_add]
  congr 2
  ring

/-- **QUADRATURE.** Features turned by `e^{iθk}` at ages `k` and `k+1`: real inner product `cos θ`, zero at `θ = π/2`. -/
theorem quadrature (θ : ℝ) (k : ℕ) :
    (exp (((θ * k : ℝ) : ℂ) * I) * (starRingEnd ℂ) (exp (((θ * (k + 1) : ℝ) : ℂ) * I))).re = Real.cos θ := by
  rw [← Complex.exp_conj, ← exp_add]
  simp only [map_mul, Complex.conj_ofReal, Complex.conj_I]
  rw [show ((θ * k : ℝ) : ℂ) * I + ((θ * (k + 1) : ℝ) : ℂ) * -I = ((-θ : ℝ) : ℂ) * I by push_cast; ring]
  rw [Complex.exp_ofReal_mul_I_re, Real.cos_neg]

theorem quadrature_quarter_turn (k : ℕ) :
    (exp (((Real.pi / 2 * k : ℝ) : ℂ) * I) * (starRingEnd ℂ) (exp (((Real.pi / 2 * (k + 1) : ℝ) : ℂ) * I))).re = 0 := by
  rw [quadrature, Real.cos_pi_div_two]

/-- **THE BLUR.** The phase diffusion rate `(T/A²) e^{2rs}` integrates to `(T/(2rA²))(e^{2rτ} - 1)`. -/
theorem phase_variance_integral (T A r τ : ℝ) (hA : A ≠ 0) (hr : r ≠ 0) :
    ∫ s in (0 : ℝ)..τ, T / A ^ 2 * Real.exp (2 * r * s) = T / (2 * r * A ^ 2) * (Real.exp (2 * r * τ) - 1) := by
  rw [intervalIntegral.integral_const_mul]
  have h2r : (2 * r) ≠ 0 := mul_ne_zero two_ne_zero hr
  have key : ∫ s in (0 : ℝ)..τ, Real.exp (2 * r * s) = (Real.exp (2 * r * τ) - 1) / (2 * r) := by
    have hderiv : ∀ x ∈ Set.uIcc (0 : ℝ) τ,
        HasDerivAt (fun s => Real.exp (2 * r * s) / (2 * r)) (Real.exp (2 * r * x)) x := by
      intro x _
      have h1 : HasDerivAt (fun s => 2 * r * s) (2 * r) x := by
        simpa using (hasDerivAt_id x).const_mul (2 * r)
      have h2 := (h1.exp).div_const (2 * r)
      convert h2 using 1
      field_simp
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv
      ((Real.continuous_exp.comp (continuous_const.mul continuous_id)).intervalIntegrable _ _)]
    simp only [mul_zero, Real.exp_zero]
    ring
  rw [key]
  field_simp

/-- **THE CLOCK'S HORIZON.** The accumulated phase variance stays at most `v` exactly while
`τ ≤ log(1 + 2rA²v/T)/(2r)`. -/
theorem phase_variance_le_iff (T A r v τ : ℝ) (hT : 0 < T) (hA : A ≠ 0) (hr : 0 < r) (hv : 0 ≤ v) :
    T / (2 * r * A ^ 2) * (Real.exp (2 * r * τ) - 1) ≤ v ↔ τ ≤ Real.log (1 + 2 * r * A ^ 2 * v / T) / (2 * r) := by
  have hA2 : 0 < A ^ 2 := by positivity
  have hk : 0 < 2 * r * A ^ 2 := by positivity
  have hc : 0 < T / (2 * r * A ^ 2) := div_pos hT hk
  have h1 : 0 < 1 + 2 * r * A ^ 2 * v / T := by positivity
  rw [le_div_iff₀ (by positivity : (0 : ℝ) < 2 * r)]
  constructor
  · intro h
    have e : Real.exp (2 * r * τ) ≤ 1 + 2 * r * A ^ 2 * v / T := by
      have h' : Real.exp (2 * r * τ) - 1 ≤ v / (T / (2 * r * A ^ 2)) := by
        rw [le_div_iff₀ hc]; linarith [mul_comm (T / (2 * r * A ^ 2)) (Real.exp (2 * r * τ) - 1)]
      have : v / (T / (2 * r * A ^ 2)) = 2 * r * A ^ 2 * v / T := by field_simp
      linarith
    have := Real.log_le_log (Real.exp_pos _) e
    rw [Real.log_exp] at this
    linarith [mul_comm τ (2 * r)]
  · intro h
    have e : Real.exp (2 * r * τ) ≤ 1 + 2 * r * A ^ 2 * v / T := by
      calc Real.exp (2 * r * τ) ≤ Real.exp (Real.log (1 + 2 * r * A ^ 2 * v / T)) :=
            Real.exp_le_exp.mpr (by linarith [mul_comm τ (2 * r)])
        _ = 1 + 2 * r * A ^ 2 * v / T := Real.exp_log h1
    have h' : Real.exp (2 * r * τ) - 1 ≤ 2 * r * A ^ 2 * v / T := by linarith
    calc T / (2 * r * A ^ 2) * (Real.exp (2 * r * τ) - 1) ≤ T / (2 * r * A ^ 2) * (2 * r * A ^ 2 * v / T) :=
          mul_le_mul_of_nonneg_left h' hc.le
      _ = v := by field_simp

/-! ## Bounded theorem-graph surface -/

def node_relative_phase_law : NodeMeta :=
  { decl := ``relative_phase_law, rung := 0, kind := .proven, root := .mathematics,
    title := "Two bells of one slot struck to the same phase drift apart as (omega_0 - omega_1) tau whatever the strike's phase: every slot carries its own clock",
    paper := "PhaseClock.lean; DESIGN 11.162" }

def node_quadrature : NodeMeta :=
  { decl := ``quadrature_quarter_turn, rung := 0, kind := .proven, root := .mathematics,
    title := "With a quarter turn per step, the echoes of neighbouring ages are orthogonal features",
    paper := "PhaseClock.lean; DESIGN 11.162" }

def node_phase_variance_le_iff : NodeMeta :=
  { decl := ``phase_variance_le_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "A fading bell's phase clock blurs as (T/(2rA^2))(e^{2r tau} - 1): its horizon grows as the log of the strike's energy over the temperature",
    paper := "PhaseClock.lean; MemoryKernel.lean; DESIGN 11.162" }

#print axioms conj_bell
#print axioms relative_phase_law
#print axioms quadrature
#print axioms quadrature_quarter_turn
#print axioms phase_variance_integral
#print axioms phase_variance_le_iff

end Foundation.Rung0.PhaseClock
