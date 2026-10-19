/-
Rung 0 (substrate) — RECIPROCAL BACK-ACTION: in an energy-based (gradient, EP-legal) memory the readout term also
torques its own input, and a stiffer input clamp bounds the resulting feature corruption.

Empirical source: nursery v0.9 dev C1–C4 (`experiments/lm_core/nursery_gate_v0/v09/DESIGN.md`). The triadic organ
H_T = −Re Σ T_{i,jk} conj(w_i) w_j w_k drives the output from sensory pair products AND pulls the sensory phases off
the cue (H_T is reciprocal). An implanted optimal T reaches its feature-space accuracy in the real organism only when
the cue clamp is stiff (×16: 0.98 / 0.91 at 12 / 24 cues; W1's clamp: 0.60 / 0.49), and larger T is worse.

WHAT IS PROVEN (kernel-checked; Mathlib only; standard axioms):
Direction bound
* `stationary_sin_le`, `near_cos_ge`, `pair_alignment_ge`, `pair_fidelity_of_clamp`, `fidelity_floor_mono`: at a
  stationary point a sensory phase obeys `|sin δ| ≤ B/κ`; near-branch pair features keep alignment `≥ 1 − 2(B/κ)²`,
  rising to 1 as the clamp stiffens.
THE RECIPROCITY TRADEOFF
* (A) `torque_reciprocal`: for any energy coupling of relative phase `f(θ − φ)`, the torque on the input is the exact
  negative of the torque on the output. A gradient (Gibbs, EP-legal: `FiniteTempEP`) organ whose output feels its
  input must push back on that input — reciprocity is not a design choice but forced by EP legality.
* (B) Exact two-body capture (clamp `κ`, coupling `g`, reader held at relative phase `ψ`):
  `deltaStar = arctan(g sin ψ / (κ + g cos ψ))` is stationary (`deltaStar_stationary`), zero without coupling
  (`deltaStar_zero`), monotone in `g` (`deltaStar_mono`), and tends to `ψ` as `g/κ → ∞` (`deltaStar_tendsto`): the
  input stops encoding its cue and copies its reader. (Checked numerically against brute-force energy minimisation to
  5 decimals; `law_c5_optimum.py`.)
* (C) The certified readout signal `g·S·(1 − 2(g b/κ)²)` lower-bounds the aligned drive (`aligned_drive_ge`); it never
  exceeds `(2/(3√6))·S·κ/b` (`certifiedSignal_le`), attains it at `g* = κ/(b√6)` (`certifiedSignal_opt`), and
  certifies nothing beyond `g = κ/(b√2)` (`certifiedSignal_nonpos`). The usable readout is LINEAR in clamp stiffness
  and the optimal coupling is PROPORTIONAL to it; a feedforward (non-reciprocal) readout has no such ceiling.
  EMPIRICAL CHECK (`law_c5_optimum.py`, implanted optimal organ, 24 cues, real settle): the BACK-ACTION EDGE (cap at
  which accuracy falls halfway to chance) scales exactly with κ (0.25 / 1 / 4 at clamp ×1 / ×4 / ×16), as (C)
  predicts; the ARGMAX does not move (cap 0.0625 throughout) because a second, NOISE-limited edge — thermal noise is
  not modeled here — also improves with κ. (C)'s `g*` is the optimum of the noiseless certificate, not of the device.
  CONFOUND (v0.9 Review 0e900cf2): in the W1 organism the stiff clamp also raises sensory AMPLITUDE (2.07 -> 4.67),
  i.e. organ signal against noise, so the device evidence does not isolate back-action from signal strength; a
  phase-only clamp test is needed before the organism results are cited as confirming this mechanism.

SCOPE (do not round up). Single-site stationary balance with a supplied torque bound `B` (for the organ,
`B ≤ Σ |T_{i,jk}| |w_i| |w_k|`); no dynamics, noise, amplitude, or multi-site self-consistency is modeled, and the
far branch (|δ| > π/2) is excluded. It states the DIRECTION of the C4 mechanism (fidelity rises with clamp stiffness,
falls with back-action), not the organism's accuracy.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.ReciprocalBackAction

/-- Stationary balance of clamp torque against a bounded back-action torque bounds the phase deviation's sine. -/
theorem stationary_sin_le (κ B τ δ : ℝ) (hκ : 0 < κ) (hτ : |τ| ≤ B) (hstat : κ * Real.sin δ = τ) :
    |Real.sin δ| ≤ B / κ := by
  rw [le_div_iff₀ hκ]
  have h := congrArg abs hstat
  rw [abs_mul, abs_of_pos hκ] at h
  rw [mul_comm]
  linarith

/-- On the near-cue branch, a small sine forces a large cosine. -/
theorem near_cos_ge (δ r : ℝ) (hδ : |δ| ≤ Real.pi / 2) (hs : |Real.sin δ| ≤ r) :
    Real.sqrt (1 - r ^ 2) ≤ Real.cos δ := by
  have hcos : 0 ≤ Real.cos δ := Real.cos_nonneg_of_mem_Icc ⟨by linarith [abs_le.mp hδ], (abs_le.mp hδ).2⟩
  rw [Real.sqrt_le_left hcos]
  have h1 : Real.sin δ ^ 2 ≤ r ^ 2 := by
    have := sq_abs (Real.sin δ); nlinarith [abs_nonneg (Real.sin δ)]
  nlinarith [Real.sin_sq_add_cos_sq δ]

/-- Two near-cue sites with `|sin| ≤ r ≤ 1` keep their pair feature aligned to at least `1 − 2r²`. -/
theorem pair_alignment_ge (a b r : ℝ) (hr : r ≤ 1) (ha : |a| ≤ Real.pi / 2) (hb : |b| ≤ Real.pi / 2)
    (hsa : |Real.sin a| ≤ r) (hsb : |Real.sin b| ≤ r) : 1 - 2 * r ^ 2 ≤ Real.cos (a + b) := by
  have hr0 : 0 ≤ r := le_trans (abs_nonneg _) hsa
  have hca := near_cos_ge a r ha hsa
  have hcb := near_cos_ge b r hb hsb
  have hsq : Real.sqrt (1 - r ^ 2) ^ 2 = 1 - r ^ 2 := Real.sq_sqrt (by nlinarith)
  have hs0 : 0 ≤ Real.sqrt (1 - r ^ 2) := Real.sqrt_nonneg _
  have hprod : 1 - r ^ 2 ≤ Real.cos a * Real.cos b := by
    rw [← hsq, sq]; exact mul_le_mul hca hcb hs0 (le_trans hs0 hca)
  have hsin : Real.sin a * Real.sin b ≤ r ^ 2 := by
    calc Real.sin a * Real.sin b ≤ |Real.sin a * Real.sin b| := le_abs_self _
      _ = |Real.sin a| * |Real.sin b| := abs_mul _ _
      _ ≤ r * r := mul_le_mul hsa hsb (abs_nonneg _) hr0
      _ = r ^ 2 := (sq r).symm
  rw [Real.cos_add]; linarith

/-- **Clamp stiffness bounds back-action corruption**: at stationarity on the near-cue branch with back-action
torques bounded by `B ≤ κ`, every pair feature keeps alignment at least `1 − 2 (B/κ)²`. -/
theorem pair_fidelity_of_clamp (κ B τa τb a b : ℝ) (hκ : 0 < κ) (hBκ : B ≤ κ)
    (hτa : |τa| ≤ B) (hτb : |τb| ≤ B) (ha : |a| ≤ Real.pi / 2) (hb : |b| ≤ Real.pi / 2)
    (hsa : κ * Real.sin a = τa) (hsb : κ * Real.sin b = τb) :
    1 - 2 * (B / κ) ^ 2 ≤ Real.cos (a + b) :=
  pair_alignment_ge a b (B / κ) ((div_le_one hκ).mpr hBκ) ha hb
    (stationary_sin_le κ B τa a hκ hτa hsa) (stationary_sin_le κ B τb b hκ hτb hsb)

/-- The fidelity floor rises monotonically to 1 as the clamp stiffens. -/
theorem fidelity_floor_mono (B κ₁ κ₂ : ℝ) (hB : 0 ≤ B) (h₁ : 0 < κ₁) (h12 : κ₁ ≤ κ₂) :
    1 - 2 * (B / κ₁) ^ 2 ≤ 1 - 2 * (B / κ₂) ^ 2 := by
  have h₂ : 0 < κ₂ := lt_of_lt_of_le h₁ h12
  have hdiv : B / κ₂ ≤ B / κ₁ := div_le_div_of_nonneg_left hB h₁ h12
  have h0 : 0 ≤ B / κ₂ := div_nonneg hB h₂.le
  nlinarith

/-! ## The full reciprocity tradeoff

(A) reciprocity is forced by energy dynamics; (B) the exact two-body capture law; (C) the certified readout signal and
its optimum, linear in the clamp stiffness. -/

section Reciprocity

/-- **(A) Action = reaction.** For any energy term that couples an input phase `φ` and an output phase `θ` through
their difference, `E = f(θ − φ)`, the torque on the input is the exact negative of the torque on the output. A gradient
(Gibbs, EP-legal: `FiniteTempEP`) organ whose output feels its input therefore always pushes back on that input. -/
theorem torque_reciprocal (f f' : ℝ → ℝ) (hf : ∀ x, HasDerivAt f (f' x) x) (φ θ : ℝ) :
    HasDerivAt (fun p => f (θ - p)) (-f' (θ - φ)) φ ∧ HasDerivAt (fun t => f (t - φ)) (f' (θ - φ)) θ := by
  constructor
  · have := (hf (θ - φ)).comp φ ((hasDerivAt_id φ).const_sub θ)
    convert this using 1
    ring
  · have := (hf (θ - φ)).comp θ ((hasDerivAt_id θ).sub_const φ)
    convert this using 1
    ring

end Reciprocity

section Capture

/-- The two-body capture ratio: input clamped to its cue with stiffness `κ`, read by an output held at relative
phase `ψ` with coupling `g`. -/
noncomputable def captureRatio (κ g ψ : ℝ) : ℝ := g * Real.sin ψ / (κ + g * Real.cos ψ)

/-- The input's stationary deviation from its cue. -/
noncomputable def deltaStar (κ g ψ : ℝ) : ℝ := Real.arctan (captureRatio κ g ψ)

/-- **(B1)** `deltaStar` balances clamp torque against the coupling's back-action:
`κ sin δ* = g sin(ψ − δ*)` (the stationarity condition of `κ(1 − cos δ) − g cos(ψ − δ)`). -/
theorem deltaStar_stationary (κ g ψ : ℝ) (hκ : 0 < κ) (hg : 0 ≤ g) (hc : 0 ≤ Real.cos ψ) :
    κ * Real.sin (deltaStar κ g ψ) = g * Real.sin (ψ - deltaStar κ g ψ) := by
  have hD : 0 < κ + g * Real.cos ψ := by have := mul_nonneg hg hc; linarith
  unfold deltaStar
  set r := captureRatio κ g ψ with hr
  have hrdef : r * (κ + g * Real.cos ψ) = g * Real.sin ψ := by
    rw [hr, captureRatio]; field_simp
  rw [Real.sin_sub, Real.sin_arctan, Real.cos_arctan]
  have hs : 0 < Real.sqrt (1 + r ^ 2) := Real.sqrt_pos.mpr (by positivity)
  field_simp
  linear_combination hrdef

/-- **(B2)** No coupling, no deviation. -/
theorem deltaStar_zero (κ ψ : ℝ) : deltaStar κ 0 ψ = 0 := by
  simp [deltaStar, captureRatio]

/-- **(B3)** The deviation grows monotonically with the coupling. -/
theorem deltaStar_mono (κ ψ g₁ g₂ : ℝ) (hκ : 0 < κ) (hs : 0 ≤ Real.sin ψ) (hc : 0 ≤ Real.cos ψ)
    (h1 : 0 ≤ g₁) (h12 : g₁ ≤ g₂) : deltaStar κ g₁ ψ ≤ deltaStar κ g₂ ψ := by
  apply Real.arctan_strictMono.monotone
  unfold captureRatio
  have hD1 : 0 < κ + g₁ * Real.cos ψ := by have := mul_nonneg h1 hc; linarith
  have hD2 : 0 < κ + g₂ * Real.cos ψ := by have := mul_nonneg (h1.trans h12) hc; linarith
  rw [div_le_div_iff₀ hD1 hD2]
  nlinarith [mul_le_mul_of_nonneg_right h12 (mul_nonneg hs hκ.le)]

/-- **(B4) Capture.** As the coupling overwhelms the clamp the input's deviation tends to the output's phase `ψ`:
the input stops encoding its cue and copies the reader (for `0 ≤ ψ < π/2`). -/
theorem deltaStar_tendsto (κ ψ : ℝ) (hκ : 0 < κ) (hψ0 : 0 ≤ ψ) (hψ : ψ < Real.pi / 2) :
    Filter.Tendsto (fun g => deltaStar κ g ψ) Filter.atTop (nhds ψ) := by
  have hc : 0 < Real.cos ψ := Real.cos_pos_of_mem_Ioo ⟨by linarith [Real.pi_pos], hψ⟩
  have h1 : Filter.Tendsto (fun g : ℝ => κ / g) Filter.atTop (nhds 0) :=
    tendsto_const_nhds.div_atTop Filter.tendsto_id
  have h2 : Filter.Tendsto (fun g : ℝ => Real.sin ψ / (κ / g + Real.cos ψ)) Filter.atTop
      (nhds (Real.sin ψ / (0 + Real.cos ψ))) :=
    tendsto_const_nhds.div (h1.add tendsto_const_nhds) (by rw [zero_add]; exact hc.ne')
  rw [zero_add, ← Real.tan_eq_sin_div_cos] at h2
  have h3 : Filter.Tendsto (fun g => captureRatio κ g ψ) Filter.atTop (nhds (Real.tan ψ)) := by
    refine h2.congr' ?_
    filter_upwards [Filter.eventually_gt_atTop 0] with g hg
    unfold captureRatio
    field_simp
  have h4 := (Real.continuous_arctan.tendsto _).comp h3
  rw [Real.arctan_tan (by linarith [Real.pi_pos]) hψ] at h4
  exact h4

end Capture

section Tradeoff

/-- The certified aligned readout signal at coupling scale `g`: drive `g·S`, every read feature kept aligned to at
least `1 − 2 (g b / κ)²` when the back-action torque per site is at most `g·b` (`pair_fidelity_of_clamp`). -/
noncomputable def certifiedSignal (S b κ g : ℝ) : ℝ := g * S * (1 - 2 * (g * b / κ) ^ 2)

/-- The certified signal is a true lower bound on the aligned drive of a pair feature read with weight `S ≥ 0`. -/
theorem aligned_drive_ge (κ b S g τa τb a c : ℝ) (hκ : 0 < κ) (hS : 0 ≤ S) (hg : 0 ≤ g) (hgb : g * b ≤ κ)
    (hτa : |τa| ≤ g * b) (hτb : |τb| ≤ g * b) (ha : |a| ≤ Real.pi / 2) (hc : |c| ≤ Real.pi / 2)
    (hsa : κ * Real.sin a = τa) (hsc : κ * Real.sin c = τb) :
    certifiedSignal S b κ g ≤ g * S * Real.cos (a + c) := by
  have h := pair_fidelity_of_clamp κ (g * b) τa τb a c hκ hgb hτa hτb ha hc hsa hsc
  unfold certifiedSignal
  exact mul_le_mul_of_nonneg_left h (mul_nonneg hg hS)

/-- The cubic `x − 2x³` is at most `2/(3√6)` on `x ≥ 0` (its maximum, at `x = 1/√6`). -/
theorem cubic_le (x : ℝ) (hx : 0 ≤ x) : x - 2 * x ^ 3 ≤ 2 / (3 * Real.sqrt 6) := by
  set s := Real.sqrt 6 with hsdef
  have hs : 0 < s := Real.sqrt_pos.mpr (by norm_num)
  have hs2 : s ^ 2 = 6 := Real.sq_sqrt (by norm_num)
  have hs3 : s ^ 3 = 6 * s := by rw [pow_succ, hs2]
  have h := mul_nonneg (sq_nonneg (s * x - 1)) (show 0 ≤ s * x + 2 by positivity)
  have e : (s * x - 1) ^ 2 * (s * x + 2) = s ^ 3 * x ^ 3 - 3 * (s * x) + 2 := by ring
  rw [e, hs3] at h
  rw [le_div_iff₀ (by positivity)]
  nlinarith [h]

/-- **(C1) The reciprocity tax.** Whatever the coupling scale, the certified readout signal never exceeds
`(2/(3√6)) · S κ / b` — LINEAR in the clamp stiffness `κ`, however large the coupling. -/
theorem certifiedSignal_le (S b κ g : ℝ) (hS : 0 ≤ S) (hb : 0 < b) (hκ : 0 < κ) (hg : 0 ≤ g) :
    certifiedSignal S b κ g ≤ 2 / (3 * Real.sqrt 6) * (S * κ / b) := by
  have hx : 0 ≤ g * b / κ := by positivity
  have key := cubic_le (g * b / κ) hx
  have hK : 0 ≤ S * κ / b := by positivity
  have hrw : certifiedSignal S b κ g = S * κ / b * (g * b / κ - 2 * (g * b / κ) ^ 3) := by
    unfold certifiedSignal; field_simp
  rw [hrw, mul_comm (2 / (3 * Real.sqrt 6))]
  exact mul_le_mul_of_nonneg_left key hK

/-- **(C2) The optimum is attained at a coupling proportional to the clamp:** `g* = κ / (b √6)`. -/
theorem certifiedSignal_opt (S b κ : ℝ) (hb : 0 < b) (hκ : 0 < κ) :
    certifiedSignal S b κ (κ / (b * Real.sqrt 6)) = 2 / (3 * Real.sqrt 6) * (S * κ / b) := by
  have hs : 0 < Real.sqrt 6 := Real.sqrt_pos.mpr (by norm_num)
  have hs2 : Real.sqrt 6 ^ 2 = 6 := Real.sq_sqrt (by norm_num)
  unfold certifiedSignal
  have h1 : κ / (b * Real.sqrt 6) * b / κ = 1 / Real.sqrt 6 := by field_simp
  rw [h1, div_pow, one_pow, hs2]
  field_simp
  ring

/-- **(C3) Over-coupling certifies nothing:** beyond `g = κ / (b √2)` the certified signal is non-positive. -/
theorem certifiedSignal_nonpos (S b κ g : ℝ) (hS : 0 ≤ S) (_hb : 0 < b) (hκ : 0 < κ) (hg : 0 ≤ g)
    (hbig : κ ^ 2 ≤ 2 * (g * b) ^ 2) : certifiedSignal S b κ g ≤ 0 := by
  unfold certifiedSignal
  have h : 1 - 2 * (g * b / κ) ^ 2 ≤ 0 := by
    rw [div_pow, sub_nonpos, mul_div_assoc', le_div_iff₀ (by positivity)]
    linarith
  exact mul_nonpos_of_nonneg_of_nonpos (mul_nonneg hg hS) h

end Tradeoff

/-! ## Registered nodes (AUDIT TG10; the spine-rooted forms are in SpineClampBackAction.lean) -/

section RegisteredNodes
open Foundation.Meta

def node_stationary_sin_le : NodeMeta :=
  { decl := ``stationary_sin_le, rung := 0, kind := .proven, root := .mathematics,
    title := "Stationary balance of a clamp torque against a back-action torque bounded by B bounds the phase deviation: |sin delta| <= B / kappa",
    paper := "ReciprocalBackAction.lean; rooted form SpineClampBackAction.clamp_stationary_sin_le" }

def node_pair_fidelity_of_clamp : NodeMeta :=
  { decl := ``pair_fidelity_of_clamp, rung := 0, kind := .proven, root := .mathematics,
    title := "Clamp stiffness bounds back-action corruption: pair features keep alignment >= 1 - 2 (B/kappa)^2",
    paper := "ReciprocalBackAction.lean; rooted form SpineClampBackAction.clamp_pair_fidelity" }

def node_torque_reciprocal : NodeMeta :=
  { decl := ``torque_reciprocal, rung := 0, kind := .proven, root := .mathematics,
    title := "For any energy coupling of relative phase, the torque on the input is the exact negative of the torque on the output (reciprocity is forced by a gradient, EP-legal organ)",
    paper := "ReciprocalBackAction.lean; v09 C1-C4" }

def node_deltaStar_tendsto : NodeMeta :=
  { decl := ``deltaStar_tendsto, rung := 0, kind := .proven, root := .mathematics,
    title := "Two-body capture: as coupling/clamp grows the input's stationary deviation tends to the reader's relative phase (the input stops encoding its cue)",
    paper := "ReciprocalBackAction.lean; law_c5_optimum.py" }

def node_certifiedSignal_le : NodeMeta :=
  { decl := ``certifiedSignal_le, rung := 0, kind := .proven, root := .mathematics,
    title := "The certified readout signal of a reciprocal organ never exceeds (2/(3 sqrt 6)) S kappa / b: usable readout is linear in clamp stiffness",
    paper := "ReciprocalBackAction.lean; v09 C1-C4" }

end RegisteredNodes

end Foundation.Rung0.ReciprocalBackAction
