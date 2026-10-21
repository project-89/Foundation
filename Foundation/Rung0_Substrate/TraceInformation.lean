import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.SpineStuartLandau

/-!
# Rung 0 (substrate) — TRACE INFORMATION: what a linear medium can remember about an earlier input, and the thermal floor of critical slowing

`MemoryKernel` proves that long memory needs a closing gap: a mode's horizon diverges as its relaxation rate `γ → 0⁺`.
This file asks the question a living mind needs answered: how much can the medium tell, at a later time, about an
input it received earlier? And it shows why closing the gap of a single unit is not the way to get it.

THE MODEL. A cue of amplitude `u` couples with strength `c` into a linear relaxation mode of rate `γ` for a time `τ`
and is then read `t` later. The mode's mean is `u c (1 − e^{−γτ}) e^{−γt}/γ`; its thermal variance is `T/γ`; so the
Fisher information about `u` is `traceInfo c γ τ t T = c² (1 − e^{−γτ})² e^{−2γt}/(γT)`. A medium with normal
(Hermitian) linear dynamics decomposes into independent modes, and its information is the sum over modes.

WHAT FOLLOWS (kernel-checked; Mathlib + the spine's Landau potential; no axiom, no sorry):
* `traceInfo_le_window`: a write of length `τ` deposits at most the fraction `γτ` of a mode's full response.
* `traceInfo_le_inv_delay`: THE 1/t LAW. Whatever its rate, one mode carries at most `c² τ² / (2 e T t)` about a cue
  held for `τ` and read `t` later.
* `modes_traceInfo_le`: NO HERMITIAN MEDIUM BEATS 1/t. Summed over modes the ceiling is `(Σᵢ cᵢ²) τ² / (2 e T t)`: the
  total input power sets it, not the spectrum. A critical (scale-free) spectrum can only reach the ceiling at many
  delays at once (a mode near `γ ≈ 1/(2t)` for each `t`, which is what a scale-free spectrum supplies); it cannot raise
  it. This is the cue-trace form of the canon's "reallocation, not manufacture" (TMEM_CAPACITY, N1; Ganguli, Huh &
  Sompolinsky 2008). Beating it needs input power, non-normal amplification (non-Hermitian couplings, which EP's
  energy picture excludes), or nonlinear attractors (latches, LatchWindow).
* `traceInfo_tendsto_zero_gap`: CRITICAL SLOWING ALONE LOSES THE TRACE. As `γ → 0⁺` the information vanishes: the mode
  remembers longer but a finite write moves it less, and its noise grows as `T/γ`.
* `traceInfo_tendsto_zero_fast`: a fast mode forgets (`γ → ∞`).
* `hopf_mean_activity`, `hopf_mean_activity_spine`: THE THERMAL FLOOR. At its Hopf point (`μ = 0`) a supercritical
  Stuart–Landau unit (the spine's `landau 0 (−g) 0 ρ = (g/4) ρ²`, `ρ = |w|²`) at temperature `T` has Gibbs law
  `e^{−V/T}`; since `d²w = ½ dρ dφ`, its activity has density `∝ e^{−gρ²/(4T)}` on `ρ > 0` and mean `2√(T/(πg))`.
  Temperature keeps a unit at its Hopf point active, and the cubic restoring force at that activity keeps its gap
  open: in a noisy substrate a single unit's gap does not close (d236: `⟨|h|²⟩ = 0.2525` measured at `T = 0.05`
  against `2√(T/π) = 0.2523`; the trace time only grows from 1.25 to 2.23 time units as `μ` goes from −0.5 to 0).

NOT PROVEN HERE (receipts, named in the nodes): the mode decomposition of the organism's linearized dynamics, the
Gibbs law of the spine's Langevin dynamics on one site, and the effective gap of the cubic restoring force at the
floor activity (the derivation measures it: derive_d236_near_critical.py).
-/

namespace Foundation.Rung0.TraceInformation

open Foundation.Meta Foundation.Rung0.SpineStuartLandau
open Filter Finset MeasureTheory Real Set
open scoped BigOperators Topology

/-- The Fisher information about a cue coupled with strength `c` into one relaxation mode of rate `γ`, held for `τ`
and read `t` later at temperature `T`. -/
noncomputable def traceInfo (c γ τ t T : ℝ) : ℝ :=
  c ^ 2 * (1 - Real.exp (-(γ * τ))) ^ 2 * Real.exp (-(2 * γ * t)) / (γ * T)

theorem one_sub_exp_neg_le (x : ℝ) : 1 - Real.exp (-x) ≤ x := by
  have := Real.add_one_le_exp (-x)
  linarith

theorem one_sub_exp_neg_nonneg {x : ℝ} (hx : 0 ≤ x) : 0 ≤ 1 - Real.exp (-x) := by
  have : Real.exp (-x) ≤ 1 := Real.exp_le_one_iff.2 (by linarith)
  linarith

/-- `x e^{−x} ≤ e^{−1}`. -/
theorem mul_exp_neg_le_exp_neg_one (x : ℝ) : x * Real.exp (-x) ≤ Real.exp (-1) := by
  have h := Real.add_one_le_exp (x - 1)
  calc x * Real.exp (-x) ≤ Real.exp (x - 1) * Real.exp (-x) :=
        mul_le_mul_of_nonneg_right (by linarith) (Real.exp_pos _).le
    _ = Real.exp (-1) := by rw [← Real.exp_add]; ring_nf

theorem traceInfo_nonneg {c γ τ t T : ℝ} (hγ : 0 < γ) (hT : 0 < T) : 0 ≤ traceInfo c γ τ t T := by
  unfold traceInfo
  positivity

/-- **THE WINDOW BOUND.** A write of length `τ` deposits at most the fraction `γτ` of a mode's full response. -/
theorem traceInfo_le_window {c γ τ t T : ℝ} (hγ : 0 < γ) (hτ : 0 ≤ τ) (hT : 0 < T) :
    traceInfo c γ τ t T ≤ c ^ 2 * τ ^ 2 * γ * Real.exp (-(2 * γ * t)) / T := by
  unfold traceInfo
  have h0 : 0 ≤ 1 - Real.exp (-(γ * τ)) := one_sub_exp_neg_nonneg (by positivity)
  have h1 : 1 - Real.exp (-(γ * τ)) ≤ γ * τ := one_sub_exp_neg_le _
  have hsq : (1 - Real.exp (-(γ * τ))) ^ 2 ≤ (γ * τ) ^ 2 := pow_le_pow_left₀ h0 h1 2
  rw [div_le_div_iff₀ (by positivity) hT]
  calc c ^ 2 * (1 - Real.exp (-(γ * τ))) ^ 2 * Real.exp (-(2 * γ * t)) * T
      ≤ c ^ 2 * (γ * τ) ^ 2 * Real.exp (-(2 * γ * t)) * T := by gcongr
    _ = c ^ 2 * τ ^ 2 * γ * Real.exp (-(2 * γ * t)) * (γ * T) := by ring

/-- **THE 1/t LAW.** However slow or fast the mode, the information it carries about a cue held for `τ` and read `t`
later is at most `c² τ² / (2 e T t)`. -/
theorem traceInfo_le_inv_delay {c γ τ t T : ℝ} (hγ : 0 < γ) (hτ : 0 ≤ τ) (ht : 0 < t) (hT : 0 < T) :
    traceInfo c γ τ t T ≤ c ^ 2 * τ ^ 2 / (2 * Real.exp 1 * T * t) := by
  refine (traceInfo_le_window hγ hτ hT).trans ?_
  have key : γ * Real.exp (-(2 * γ * t)) ≤ Real.exp (-1) / (2 * t) := by
    rw [le_div_iff₀ (by positivity)]
    have h := mul_exp_neg_le_exp_neg_one (2 * γ * t)
    calc γ * Real.exp (-(2 * γ * t)) * (2 * t) = 2 * γ * t * Real.exp (-(2 * γ * t)) := by ring
      _ ≤ Real.exp (-1) := h
  calc c ^ 2 * τ ^ 2 * γ * Real.exp (-(2 * γ * t)) / T
      = c ^ 2 * τ ^ 2 * (γ * Real.exp (-(2 * γ * t))) / T := by ring
    _ ≤ c ^ 2 * τ ^ 2 * (Real.exp (-1) / (2 * t)) / T := by gcongr
    _ = c ^ 2 * τ ^ 2 / (2 * Real.exp 1 * T * t) := by
        rw [Real.exp_neg]
        field_simp

/-- **NO HERMITIAN MEDIUM BEATS 1/t.** Summed over the independent modes of a normal linear medium, whatever its
spectrum (gapped, critical, scale-free), the information about a cue held for `τ` and read `t` later is at most
`(Σᵢ cᵢ²) τ² / (2 e T t)`: the total input power sets the ceiling, not the spectrum. -/
theorem modes_traceInfo_le {ι : Type*} (s : Finset ι) (c γ : ι → ℝ) {τ t T : ℝ} (hγ : ∀ i ∈ s, 0 < γ i)
    (hτ : 0 ≤ τ) (ht : 0 < t) (hT : 0 < T) :
    ∑ i ∈ s, traceInfo (c i) (γ i) τ t T ≤ (∑ i ∈ s, c i ^ 2) * τ ^ 2 / (2 * Real.exp 1 * T * t) := by
  calc ∑ i ∈ s, traceInfo (c i) (γ i) τ t T ≤ ∑ i ∈ s, c i ^ 2 * τ ^ 2 / (2 * Real.exp 1 * T * t) :=
        Finset.sum_le_sum fun i hi => traceInfo_le_inv_delay (hγ i hi) hτ ht hT
    _ = (∑ i ∈ s, c i ^ 2) * τ ^ 2 / (2 * Real.exp 1 * T * t) := by
        rw [Finset.sum_mul, Finset.sum_div]

/-- **CRITICAL SLOWING ALONE LOSES THE TRACE.** As the gap closes (`γ → 0⁺`) the information about a cue held for a
finite time vanishes. -/
theorem traceInfo_tendsto_zero_gap {c τ t T : ℝ} (hτ : 0 ≤ τ) (ht : 0 ≤ t) (hT : 0 < T) :
    Tendsto (fun γ => traceInfo c γ τ t T) (𝓝[>] 0) (𝓝 0) := by
  have hup : Tendsto (fun γ : ℝ => c ^ 2 * τ ^ 2 * γ / T) (𝓝[>] 0) (𝓝 0) := by
    have h : Tendsto (fun γ : ℝ => c ^ 2 * τ ^ 2 * γ / T) (𝓝 0) (𝓝 (c ^ 2 * τ ^ 2 * 0 / T)) :=
      ((continuous_const.mul continuous_id).div_const T).tendsto 0
    simpa using h.mono_left nhdsWithin_le_nhds
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hup ?_ ?_
  · filter_upwards [self_mem_nhdsWithin] with γ hγ
    exact traceInfo_nonneg hγ hT
  · filter_upwards [self_mem_nhdsWithin] with γ hγ
    have hγ' : 0 < γ := hγ
    refine (traceInfo_le_window hγ' hτ hT).trans ?_
    have hE : Real.exp (-(2 * γ * t)) ≤ 1 := Real.exp_le_one_iff.2 (by nlinarith)
    have h0 : 0 ≤ c ^ 2 * τ ^ 2 * γ := by positivity
    calc c ^ 2 * τ ^ 2 * γ * Real.exp (-(2 * γ * t)) / T ≤ c ^ 2 * τ ^ 2 * γ * 1 / T := by gcongr
      _ = c ^ 2 * τ ^ 2 * γ / T := by ring

/-- **A FAST MODE FORGETS.** As `γ → ∞` the information vanishes too. -/
theorem traceInfo_tendsto_zero_fast {c τ t T : ℝ} (hτ : 0 ≤ τ) (ht : 0 ≤ t) (hT : 0 < T) :
    Tendsto (fun γ => traceInfo c γ τ t T) atTop (𝓝 0) := by
  have hup : Tendsto (fun γ : ℝ => c ^ 2 / T * γ⁻¹) atTop (𝓝 0) := by
    simpa using tendsto_inv_atTop_zero.const_mul (c ^ 2 / T)
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hup ?_ ?_
  · filter_upwards [eventually_gt_atTop 0] with γ hγ
    exact traceInfo_nonneg hγ hT
  · filter_upwards [eventually_gt_atTop 0] with γ hγ
    unfold traceInfo
    have h0 : 0 ≤ 1 - Real.exp (-(γ * τ)) := one_sub_exp_neg_nonneg (by positivity)
    have h1 : 1 - Real.exp (-(γ * τ)) ≤ 1 := by
      have := Real.exp_pos (-(γ * τ))
      linarith
    have hsq : (1 - Real.exp (-(γ * τ))) ^ 2 ≤ 1 := by nlinarith
    have hE : Real.exp (-(2 * γ * t)) ≤ 1 := Real.exp_le_one_iff.2 (by nlinarith)
    have hprod : (1 - Real.exp (-(γ * τ))) ^ 2 * Real.exp (-(2 * γ * t)) ≤ 1 := by
      calc (1 - Real.exp (-(γ * τ))) ^ 2 * Real.exp (-(2 * γ * t)) ≤ 1 * 1 := by gcongr
        _ = 1 := by ring
    calc c ^ 2 * (1 - Real.exp (-(γ * τ))) ^ 2 * Real.exp (-(2 * γ * t)) / (γ * T)
        = c ^ 2 * ((1 - Real.exp (-(γ * τ))) ^ 2 * Real.exp (-(2 * γ * t))) / (γ * T) := by ring
      _ ≤ c ^ 2 * 1 / (γ * T) := by gcongr
      _ = c ^ 2 / T * γ⁻¹ := by field_simp

/-- `∫_{ρ>0} ρ e^{−bρ²} dρ = 1/(2b)`. -/
theorem integral_Ioi_mul_exp_neg_mul_sq {b : ℝ} (hb : 0 < b) :
    ∫ r in Ioi (0 : ℝ), r * Real.exp (-b * r ^ 2) = (2 * b)⁻¹ := by
  have A : ∀ x ∈ Ici (0 : ℝ), HasDerivAt (fun x => -(2 * b)⁻¹ * Real.exp (-b * x ^ 2))
      (x * Real.exp (-b * x ^ 2)) x := by
    intro x _
    have h := ((hasDerivAt_pow 2 x).const_mul (-b)).exp.const_mul (-(2 * b)⁻¹)
    convert h using 1
    field_simp
    ring
  have B : Tendsto (fun y : ℝ => -(2 * b)⁻¹ * Real.exp (-b * y ^ 2)) atTop (𝓝 (-(2 * b)⁻¹ * 0)) :=
    Tendsto.const_mul _ (tendsto_exp_atBot.comp
      ((tendsto_pow_atTop two_ne_zero).const_mul_atTop_of_neg (neg_lt_zero.2 hb)))
  rw [integral_Ioi_of_hasDerivAt_of_tendsto' A (integrable_mul_exp_neg_mul_sq hb).integrableOn B]
  simp

/-- **THE THERMAL FLOOR AT THE HOPF POINT.** With Gibbs density `∝ e^{−gρ²/(4T)}` on the activity `ρ > 0`, the mean
activity is `2√(T/(πg))`. -/
theorem hopf_mean_activity {g T : ℝ} (hg : 0 < g) (hT : 0 < T) :
    (∫ ρ in Ioi (0 : ℝ), ρ * Real.exp (-(g / (4 * T)) * ρ ^ 2)) /
      (∫ ρ in Ioi (0 : ℝ), Real.exp (-(g / (4 * T)) * ρ ^ 2)) = 2 * Real.sqrt (T / (π * g)) := by
  have hb : 0 < g / (4 * T) := by positivity
  rw [integral_Ioi_mul_exp_neg_mul_sq hb, integral_gaussian_Ioi]
  set s := Real.sqrt (T / (π * g)) with hs
  have hs_pos : 0 < s := Real.sqrt_pos.2 (by positivity)
  have hs2 : s ^ 2 = T / (π * g) := Real.sq_sqrt (by positivity)
  have hq : Real.sqrt (π / (g / (4 * T))) = 2 * π * s := by
    have h1 : π / (g / (4 * T)) = (2 * π * s) ^ 2 := by
      rw [mul_pow, hs2]
      field_simp
      ring
    rw [h1, Real.sqrt_sq (by positivity)]
  rw [hq]
  have hs2' : s ^ 2 * (π * g) = T := by
    rw [hs2]
    field_simp
  field_simp
  linear_combination (-4 : ℝ) * hs2'

/-- **THE THERMAL FLOOR, ON THE SPINE'S OWN SITE POTENTIAL.** For the spine's Landau potential at the Hopf point of a
supercritical unit, `landau 0 (−g) 0 ρ = (g/4) ρ²`, the Gibbs-weighted mean activity is `2√(T/(πg)) > 0`. -/
theorem hopf_mean_activity_spine {g T : ℝ} (hg : 0 < g) (hT : 0 < T) :
    (∫ ρ in Ioi (0 : ℝ), ρ * Real.exp (-(landau 0 (-g) 0 ρ) / T)) /
      (∫ ρ in Ioi (0 : ℝ), Real.exp (-(landau 0 (-g) 0 ρ) / T)) = 2 * Real.sqrt (T / (π * g)) := by
  have h : ∀ ρ : ℝ, -(landau 0 (-g) 0 ρ) / T = -(g / (4 * T)) * ρ ^ 2 := by
    intro ρ
    unfold landau
    field_simp
    ring
  simp_rw [h]
  exact hopf_mean_activity hg hT

theorem hopf_floor_pos {g T : ℝ} (hg : 0 < g) (hT : 0 < T) : 0 < 2 * Real.sqrt (T / (π * g)) := by
  have : 0 < Real.sqrt (T / (π * g)) := Real.sqrt_pos.2 (by positivity)
  linarith

def node_traceInfo_le_inv_delay : NodeMeta :=
  { decl := ``traceInfo_le_inv_delay, rung := 0, kind := .proven, root := .mathematics,
    title := "THE 1/t LAW: one relaxation mode of any rate carries at most c^2 tau^2/(2 e T t) about a cue held for tau, read t later",
    paper := "TraceInformation.lean; v15/DESIGN.md 11.17 (d236)" }

def node_modes_traceInfo_le : NodeMeta :=
  { decl := ``modes_traceInfo_le, rung := 0, kind := .proven, root := .mathematics,
    title := "NO HERMITIAN MEDIUM BEATS 1/t: summed over normal modes, cue information <= (sum c_i^2) tau^2/(2 e T t); input power, not the spectrum, sets the ceiling",
    paper := "TraceInformation.lean; TMEM_CAPACITY_2026-07-05.md (N1, reallocation not manufacture); Ganguli-Huh-Sompolinsky 2008; v15/DESIGN.md 11.17",
    imports := ["mode decomposition of the organism's linearized Hermitian dynamics with input couplings c_i and stationary variance T/gamma_i (receipt)"] }

def node_traceInfo_tendsto_zero_gap : NodeMeta :=
  { decl := ``traceInfo_tendsto_zero_gap, rung := 0, kind := .proven, root := .mathematics,
    title := "CRITICAL SLOWING ALONE LOSES THE TRACE: as a mode's gap closes, the information about a finite write vanishes",
    paper := "TraceInformation.lean; MemoryKernel.horizon_diverges_as_gap_closes; v15/DESIGN.md 11.17" }

def node_traceInfo_tendsto_zero_fast : NodeMeta :=
  { decl := ``traceInfo_tendsto_zero_fast, rung := 0, kind := .proven, root := .mathematics,
    title := "A FAST MODE FORGETS: the cue information of a mode vanishes as its rate grows",
    paper := "TraceInformation.lean" }

def node_hopf_mean_activity_spine : NodeMeta :=
  { decl := ``hopf_mean_activity_spine, rung := 0, kind := .proven, root := .rooted,
    title := "THE THERMAL FLOOR: at the Hopf point of the spine's supercritical Landau site, the Gibbs mean activity is 2 sqrt(T/(pi g)) > 0",
    paper := "TraceInformation.lean; SpineStuartLandau.landau; v15/DESIGN.md 11.17 (d236 measured 0.2525 vs 0.2523)",
    imports := ["single-site Gibbs law exp(-V/T) of the spine Langevin dynamics with planar measure d^2w = (1/2) d rho d phi (receipt)"] }

end Foundation.Rung0.TraceInformation
