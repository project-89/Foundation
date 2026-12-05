/-
Rung 0 (substrate) — Gestural-Score Coordination on the Twisted Coherence Spine,
Heterogeneous-Stiffness Multi-Articulator Task Dynamics, Normalized Gestural Target Superposition,
and Higher-Order (`C²`/`C^{n+2}`) Articulatory Smoothness:
1. Browman–Goldstein Inter-Gestural Phase Coordination Rooted in `SpineGauge` (`root := .rooted`)
2. Heterogeneous-Stiffness Coupled Multi-Articulator Task-Dynamic Lyapunov Stability (`ω : Fin M → ℝ`)
3. Task-Dynamic Normalized Gestural Target Superposition (`T*(t) = (∑ w_g T_g) / (∑ w_g)`)
4. Exact `+2`-Derivative ODE Regularity (`C^n` Gestural Drive ⟹ `C^{n+2}` Articulator Response,
   including `C⁰ ⟹ C²` and `C¹ ⟹ C³`)

WHAT IS PROVEN (kernel-checked; Mathlib + Foundation.Meta + Rung-0 modules only, zero `sorry`):
1. **Browman–Goldstein Inter-Gestural Phase Coordination Rooted in `SpineGauge` (`root := .rooted`):**
   - `gestural_twistedEnergy_lower_bound`:
     For ANY nonnegative coupling `K : Coupling (Fin M)`, ANY U(1) twist `A : SpineGauge.Twist M`,
     and ANY unit-amplitude state `s : Spine.State M`,
     `- ∑ i, ∑ j, (K i j : ℝ) ≤ SpineGauge.twistedEnergy K A s`.
   - `gestural_score_minimizes_twistedEnergy` & `gestural_score_is_global_minimizer`:
     For target inter-gestural phase offsets `χ : Fin M → Real.Angle` and pure-gauge twist
     `gesturalTwist χ i j = χ i - χ j`, the coordinated gestural state
     `gesturalState φ₀ χ i = ⟨φ₀ + χ i, 1⟩` attains the exact global minimum
     `SpineGauge.twistedEnergy K (gesturalTwist χ) (gesturalState φ₀ χ) = - ∑ i, ∑ j, (K i j : ℝ)`.
   - `gestural_score_strict_energy_penalty_of_slip`:
     Whenever a coupled pair `(i₀, j₀)` has strictly positive coupling `0 < (K i₀ j₀ : ℝ)` and a
     unit-amplitude state `s` exhibits inter-gestural phase slip
     `(s i₀).phase - (s j₀).phase ≠ χ i₀ - χ j₀`, its twisted energy strictly exceeds the
     coordinated gestural minimum.
   - `gestural_score_zero_twistedPhaseDrift`:
     `SpineGauge.twistedPhaseDrift K (gesturalTwist χ) (gesturalState φ₀ χ) k = 0` for every
     articulator `k : Fin M`.
   - `gestural_score_canonTwistedFlow_eq_omega`:
     Under intrinsic rhythm `ω : Fin M → ℝ` and zero external drive `0`,
     `SpineGauge.canonTwistedFlow K (gesturalTwist χ) ω 0 (gesturalState φ₀ χ) k = ω k`
     for every articulator `k : Fin M` (coordinated syllabic marching with zero phase slip).
   - `gestural_score_uniform_clock_invariance`:
     Advancing the global syllabic clock phase `φ₀ ↦ φ₀ + Δφ` leaves twisted energy, twisted phase
     drift, and canon twisted flow identically invariant.
   - `gestural_onset_inphase_and_coda_antiphase_witness`:
     Explicit 2-articulator C–V witness (`M = 2`): in-phase onset (`χ = ![0, 0]`, `A = 0`) and
     anti-phase coda (`χ = ![0, ↑π]`, `A 0 1 = -↑π`), proving both attain the exact global minimum
     of `SpineGauge.twistedEnergy` and have identically zero `SpineGauge.twistedPhaseDrift`.
   - `gestural_pureGauge_zero_holonomy` & `gestural_pureGauge_closedWalk_zero_holonomy`:
     Every 3-articulator closed triangle `(i, j, k)` (and every closed walk of arbitrary length)
     under `gesturalTwist χ` has identically zero `SpineGauge.holonomy` (globally consistent
     gestural timing graph with zero phase frustration).
   - `gestural_score_gauge_equivalent_to_inphase_spine`:
     Pure-gauge gestural scores are exact U(1) gauge conjugates of untwisted `Spine.energy` and
     `Spine.phaseDrift` via sitewise phase rotation `gaugeRotate (-χ)`.
2. **Heterogeneous-Stiffness Coupled Multi-Articulator Task Dynamics (`ω : Fin M → ℝ`):**
   - `multiArticLyapunov_nonneg` & `multiArticLyapunov_eq_zero_iff`:
     The composite mechanical Lyapunov energy `∑_i critDampedLyapunov (ω i) (q_star i) (q i) (v i) t`
     across `M` articulators with individual stiffnesses `ω i` is nonnegative everywhere and, when
     `∀ i, 0 < ω i`, vanishes if and only if every articulator is stationary at its target
     (`v i t = 0 ∧ q i t = q_star i`).
   - `multiArticLyapunov_hasDerivAt`, `multiArticLyapunov_deriv_nonpos`,
     `multiArticLyapunov_deriv_strict_neg`, `multiArticLyapunov_antitone`, &
     `multiArticLyapunov_coord_bound`:
     Along any multi-articulator critically damped ODE trajectory,
     `dV/dt = -2 ∑_i ω_i v_i(t)² ≤ 0` for `ω_i ≥ 0` (strictly `< 0` whenever any articulator has
     `ω_i > 0` and `v_i(t) ≠ 0`), implying global monotonic energy decay `Antitone V` and inverse
     stiffness-squared target-error bounds `(q_i(t) - q*_i)² ≤ 2 V(t) / ω_i²`.
3. **Task-Dynamic Normalized Gestural Target Superposition (`T*(t) = (∑ w_g T_g) / (∑ w_g)`):**
   - `gesturalBlend_eq_convex_comb` & `gesturalBlend_preserves_IsValidLSF`:
     Any nonnegative gestural activation weights with strictly positive total activation form a
     convex combination preserving open-simplex LSF validity `IsValidLSF` (reusing
     `lsf_convex_comb_valid`).
   - `gesturalBlend_preserves_Icc`, `gesturalBlend_preserves_Ioo`, &
     `gesturalBlend_preserves_lar_interval`:
     Normalized gestural blending preserves every closed interval `[a, b]`, every open interval
     `(a, b)`, and every symmetric Kelly–Lochbaum LAR interval `(-L, L)`.
   - `gesturalBlend_single_active`, `gesturalBlend_scale_invariant`, & `gesturalBlend_const_target`:
     When only gesture `g₀` is active (`w g₀ > 0`, all others `0`), `gesturalBlend w T = T g₀`
     identically (zero activation shrinkage); the blend is 0-homogeneous in weight scaling and
     idempotent on uniform targets.
4. **Higher-Order (`C²` / `C³` / `C^{n+2}`) Smoothness of Articulator Response Under Gestural Drive:**
   - `articulator_second_deriv_hasDerivAt` & `articulator_second_deriv_eq`:
     Any solution `(q, v)` to `q' = v`, `v' = -2 ω₀ v - ω₀² (q - u)` has exact second derivative
     `q''(t) = -2 ω₀ v(t) - ω₀² (q(t) - u(t))` everywhere.
   - `articulator_contDiff_add_two_of_drive`, `articulator_contDiff_two_of_continuous_drive`, &
     `articulator_contDiff_three_of_c1_drive`:
     A `C^n` gestural drive `u` induces a `C^{n+2}` articulator trajectory `q` for every `n : ℕ`;
     in particular, continuous drive (`C⁰`) yields `ContDiff ℝ 2 q` (continuous acceleration) and
     `C¹` drive (such as a smoothstep-gated gestural target blend) yields `ContDiff ℝ 3 q`
     (continuous jerk).

HARD BOUNDARY (do not round up):
- Proves exact deterministic gauge-geometry, Lyapunov-stability, convex-blending, and ODE
  regularity theorems for idealized mathematical models of inter-gestural coordination and
  second-order articulatory task dynamics.
- Family 1 roots idealized U(1) inter-gestural phase coordination directly into `SpineGauge` and
  `Spine` (`root := .rooted`). Real human speech gestures also include nonlinear coupling noise,
  varying relative-phase attraction basin depths (Haken–Kelso–Bunz potential), and discrete
  biomechanical constraints not formalized here.
- Family 2 models `M` decoupled-in-stiffness second-order critically damped articulators sharing a
  composite Lyapunov functional; aerodynamic coupling, jaw-tongue kinematic Jacobians, and
  time-varying stiffness schedules `ω_i(t)` are outside theorem scope.
- Family 3 proves open-simplex LSF and interval LAR invariance of normalized positive-weight
  target blending; connecting open-simplex LSF validity to Schur–Cohn all-pole stability or
  bounded LAR to reflection-coefficient stability `|k_m| < 1` via `tanh` are standard external
  results not re-proved here.
- Family 4 proves exact `C^n ⟹ C^{n+2}` regularity for classical global solutions `(q, v)` of the
  constant-stiffness critically damped ODE; piecewise-discontinuous (step) target drives `u` are
  only `C⁰`-discontinuous at jump points (yielding `C¹` trajectories as proved in
  `AcousticArticulatoryManifold`, not global `C²`).
- Every registered `NodeMeta` node whose title invokes physical/acoustic interpretation carries an
  explicit `modelling-correspondence: ...` tag in `NodeMeta.imports`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.SpineGauge
import Foundation.Rung0_Substrate.AcousticArticulatoryManifold

set_option autoImplicit false

namespace Foundation.Rung0.AcousticGesturalSpine

open Foundation.Meta Finset
open Foundation.Rung0 Foundation.Rung0.Spine Foundation.Rung0.SpineGauge
open Foundation.Rung0.AcousticArticulatory
open Foundation.Rung0.AcousticFailureModesAndGeneralization

/-! ## 1. Browman–Goldstein Inter-Gestural Phase Coordination Rooted in `SpineGauge` -/

section GesturalCoordinationSpine

/-- Pure-gauge inter-gestural target phase twist `A_ij = χ_i - χ_j` encoding the desired relative
phase offsets `χ : Fin M → Real.Angle` of an `M`-articulator gestural score. -/
noncomputable def gesturalTwist {M : ℕ} (χ : Fin M → Real.Angle) : SpineGauge.Twist M :=
  SpineGauge.pureGauge χ

/-- Unit-amplitude phase-locked gestural state at global syllabic clock phase `φ₀` and target
articulator offsets `χ`: `s_i = ⟨φ₀ + χ_i, 1⟩`. -/
noncomputable def gesturalState {M : ℕ} (φ₀ : Real.Angle) (χ : Fin M → Real.Angle) :
    Spine.State M :=
  fun i => ⟨φ₀ + χ i, 1⟩

/-- Explicit closed 3-articulator cycle walk `i → j → k → i` on `Fin M`. -/
def gesturalTriangleWalk {M : ℕ} (i j k : Fin M) : ℕ → Fin M
  | 0 => i
  | 1 => j
  | 2 => k
  | _ => i

@[simp] theorem gesturalState_phase {M : ℕ} (φ₀ : Real.Angle) (χ : Fin M → Real.Angle)
    (i : Fin M) :
    (gesturalState φ₀ χ i).phase = φ₀ + χ i := rfl

@[simp] theorem gesturalState_amp {M : ℕ} (φ₀ : Real.Angle) (χ : Fin M → Real.Angle)
    (i : Fin M) :
    (gesturalState φ₀ χ i).amp = 1 := rfl

theorem gesturalTwist_antisymm {M : ℕ} (χ : Fin M → Real.Angle) (i j : Fin M) :
    gesturalTwist χ j i = -gesturalTwist χ i j := by
  simp only [gesturalTwist, SpineGauge.pureGauge]
  abel

theorem gesturalState_bondPhase_zero {M : ℕ} (φ₀ : Real.Angle) (χ : Fin M → Real.Angle)
    (i j : Fin M) :
    SpineGauge.bondPhase (gesturalTwist χ) (gesturalState φ₀ χ) i j = 0 := by
  simp only [SpineGauge.bondPhase, gesturalTwist, SpineGauge.pureGauge, gesturalState_phase]
  abel

/-- **Global Lower Bound on Twisted Spine Energy for Unit-Amplitude Gestural States.**
For ANY nonnegative coupling `K : Coupling (Fin M)`, ANY U(1) bond twist `A : SpineGauge.Twist M`,
and ANY unit-amplitude oscillator state `s : Spine.State M` (`∀ i, (s i).amp = 1`):
  `SpineGauge.twistedEnergy K A s ≥ - ∑ i, ∑ j, (K i j : ℝ)`. -/
theorem gestural_twistedEnergy_lower_bound {M : ℕ}
    (K : Coupling (Fin M)) (A : SpineGauge.Twist M) (s : Spine.State M)
    (hamp : ∀ i : Fin M, (s i).amp = 1) :
    - ∑ i : Fin M, ∑ j : Fin M, (K i j : ℝ) ≤ SpineGauge.twistedEnergy K A s := by
  have hge := SpineGauge.twistedEnergy_ge K A s
  have hsum :
      (∑ i : Fin M, ∑ j : Fin M, Spine.Kr K i j * ((s i).amp : ℝ) * ((s j).amp : ℝ)) =
        ∑ i : Fin M, ∑ j : Fin M, (K i j : ℝ) := by
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    simp only [Spine.Kr, hamp i, hamp j, NNReal.coe_one, mul_one]
  rwa [hsum] at hge

/-- **Phase-Locked Gestural Score Attains Exact Global Minimum of Twisted Spine Energy.**
For any coupling `K : Coupling (Fin M)`, global clock phase `φ₀`, and inter-gestural target offsets
`χ : Fin M → Real.Angle`:
  `SpineGauge.twistedEnergy K (gesturalTwist χ) (gesturalState φ₀ χ) = - ∑ i, ∑ j, (K i j : ℝ)`. -/
theorem gestural_score_minimizes_twistedEnergy {M : ℕ}
    (K : Coupling (Fin M)) (φ₀ : Real.Angle) (χ : Fin M → Real.Angle) :
    SpineGauge.twistedEnergy K (gesturalTwist χ) (gesturalState φ₀ χ) =
      - ∑ i : Fin M, ∑ j : Fin M, (K i j : ℝ) := by
  unfold SpineGauge.twistedEnergy Spine.Kr
  congr 1
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rw [gesturalState_bondPhase_zero, Real.Angle.cos_zero, gesturalState_amp, gesturalState_amp]
  simp

/-- Any unit-amplitude articulator configuration has twisted energy greater than or equal to the
coordinated gestural score `gesturalState φ₀ χ`. -/
theorem gestural_score_is_global_minimizer {M : ℕ}
    (K : Coupling (Fin M)) (φ₀ : Real.Angle) (χ : Fin M → Real.Angle)
    (s : Spine.State M) (hamp : ∀ i : Fin M, (s i).amp = 1) :
    SpineGauge.twistedEnergy K (gesturalTwist χ) (gesturalState φ₀ χ) ≤
      SpineGauge.twistedEnergy K (gesturalTwist χ) s := by
  rw [gestural_score_minimizes_twistedEnergy]
  exact gestural_twistedEnergy_lower_bound K (gesturalTwist χ) s hamp

/-- Helper: in `Real.Angle`, `cos θ < 1` whenever `θ ≠ 0`. -/
private lemma angle_cos_lt_one_of_ne_zero {θ : Real.Angle} (hθ : θ ≠ 0) :
    Real.Angle.cos θ < 1 := by
  have hle : Real.Angle.cos θ ≤ 1 := by
    rw [← Real.Angle.cos_toReal]
    exact Real.cos_le_one _
  refine lt_of_le_of_ne hle fun heq => hθ ?_
  have hcos : Real.cos θ.toReal = 1 := by rwa [Real.Angle.cos_toReal]
  have hsin_sq : (Real.sin θ.toReal) ^ 2 = 0 := by
    have hpyth := Real.sin_sq_add_cos_sq θ.toReal
    rw [hcos] at hpyth
    linarith
  have hsin : Real.sin θ.toReal = 0 := sq_eq_zero_iff.mp hsin_sq
  have hexp : Complex.exp ((θ.toReal : ℂ) * Complex.I) = 1 := by
    rw [Complex.exp_mul_I]
    apply Complex.ext
    · simp [← Complex.ofReal_cos, ← Complex.ofReal_sin, hcos, hsin]
    · simp [← Complex.ofReal_cos, ← Complex.ofReal_sin, hcos, hsin]
  rw [Complex.exp_eq_one_iff] at hexp
  obtain ⟨k, hk⟩ := hexp
  have him := congrArg Complex.im hk
  simp only [Complex.mul_im, Complex.mul_re, Complex.I_re, Complex.I_im,
    Complex.ofReal_re, Complex.ofReal_im, Complex.intCast_re, Complex.intCast_im,
    Complex.re_ofNat, Complex.im_ofNat] at him
  have hval : θ.toReal = (k : ℝ) * (2 * Real.pi) := by linarith
  have hlo : -Real.pi < θ.toReal := Real.Angle.neg_pi_lt_toReal θ
  have hhi : θ.toReal ≤ Real.pi := Real.Angle.toReal_le_pi θ
  have hk_lo : (-1 : ℝ) < (k : ℝ) := by nlinarith [Real.pi_pos]
  have hk_hi : (k : ℝ) < (1 : ℝ) := by nlinarith [Real.pi_pos]
  have hk_int_lo : (-1 : ℤ) < k := by exact_mod_cast hk_lo
  have hk_int_hi : k < (1 : ℤ) := by exact_mod_cast hk_hi
  have hk0 : k = 0 := by omega
  subst hk0
  have htr0 : θ.toReal = 0 := by simpa using hval
  rw [← Real.Angle.coe_toReal θ, htr0, Real.Angle.coe_zero]

/-- **Strict Twisted-Energy Penalty Under Inter-Gestural Phase Slip.**
If a coupled articulator pair `(i₀, j₀)` has strictly positive coupling `0 < (K i₀ j₀ : ℝ)` and a
unit-amplitude state `s` slips from its target relative phase `(s i₀).phase - (s j₀).phase ≠ χ i₀ - χ j₀`,
then `s` has strictly higher `SpineGauge.twistedEnergy` than the coordinated gestural score. -/
theorem gestural_score_strict_energy_penalty_of_slip {M : ℕ}
    (K : Coupling (Fin M)) (φ₀ : Real.Angle) (χ : Fin M → Real.Angle)
    (s : Spine.State M) (hamp : ∀ i : Fin M, (s i).amp = 1)
    {i₀ j₀ : Fin M} (hKpos : 0 < (K i₀ j₀ : ℝ))
    (hslip : (s i₀).phase - (s j₀).phase ≠ χ i₀ - χ j₀) :
    SpineGauge.twistedEnergy K (gesturalTwist χ) (gesturalState φ₀ χ) <
      SpineGauge.twistedEnergy K (gesturalTwist χ) s := by
  rw [gestural_score_minimizes_twistedEnergy]
  unfold SpineGauge.twistedEnergy Spine.Kr
  rw [neg_lt_neg_iff]
  have hterm_le : ∀ i j : Fin M,
      (K i j : ℝ) * ((s i).amp : ℝ) * ((s j).amp : ℝ) *
        Real.Angle.cos (SpineGauge.bondPhase (gesturalTwist χ) s i j) ≤ (K i j : ℝ) := by
    intro i j
    rw [hamp i, hamp j]
    simp only [NNReal.coe_one, mul_one]
    have hcos : Real.Angle.cos (SpineGauge.bondPhase (gesturalTwist χ) s i j) ≤ 1 := by
      rw [← Real.Angle.cos_toReal]; exact Real.cos_le_one _
    calc (K i j : ℝ) * Real.Angle.cos (SpineGauge.bondPhase (gesturalTwist χ) s i j)
        ≤ (K i j : ℝ) * 1 := mul_le_mul_of_nonneg_left hcos (K i j).coe_nonneg
      _ = (K i j : ℝ) := mul_one _
  have hbp_ne : SpineGauge.bondPhase (gesturalTwist χ) s i₀ j₀ ≠ 0 := by
    intro h0
    apply hslip
    have h1 : (s i₀).phase - (s j₀).phase - (χ i₀ - χ j₀) = 0 := h0
    exact sub_eq_zero.mp h1
  have hterm_lt :
      (K i₀ j₀ : ℝ) * ((s i₀).amp : ℝ) * ((s j₀).amp : ℝ) *
        Real.Angle.cos (SpineGauge.bondPhase (gesturalTwist χ) s i₀ j₀) < (K i₀ j₀ : ℝ) := by
    rw [hamp i₀, hamp j₀]
    simp only [NNReal.coe_one, mul_one]
    have hcos_lt : Real.Angle.cos (SpineGauge.bondPhase (gesturalTwist χ) s i₀ j₀) < 1 :=
      angle_cos_lt_one_of_ne_zero hbp_ne
    calc (K i₀ j₀ : ℝ) * Real.Angle.cos (SpineGauge.bondPhase (gesturalTwist χ) s i₀ j₀)
        < (K i₀ j₀ : ℝ) * 1 := mul_lt_mul_of_pos_left hcos_lt hKpos
      _ = (K i₀ j₀ : ℝ) := mul_one _
  refine Finset.sum_lt_sum (fun i _ => Finset.sum_le_sum fun j _ => hterm_le i j) ?_
  refine ⟨i₀, Finset.mem_univ i₀, ?_⟩
  exact Finset.sum_lt_sum (fun j _ => hterm_le i₀ j) ⟨j₀, Finset.mem_univ j₀, hterm_lt⟩

/-- **Zero Twisted Phase Drift at Coordinated Gestural Score.**
At `gesturalState φ₀ χ` under `gesturalTwist χ`, the gradient-flow twisted phase drift
`SpineGauge.twistedPhaseDrift` vanishes identically at every articulator `k : Fin M`. -/
theorem gestural_score_zero_twistedPhaseDrift {M : ℕ}
    (K : Coupling (Fin M)) (φ₀ : Real.Angle) (χ : Fin M → Real.Angle) (k : Fin M) :
    SpineGauge.twistedPhaseDrift K (gesturalTwist χ) (gesturalState φ₀ χ) k = 0 := by
  unfold SpineGauge.twistedPhaseDrift
  have hsum :
      ∑ j : Fin M,
        (Spine.Kr K k j * ((gesturalState φ₀ χ k).amp : ℝ) * ((gesturalState φ₀ χ j).amp : ℝ) *
            Real.Angle.sin (SpineGauge.bondPhase (gesturalTwist χ) (gesturalState φ₀ χ) k j) -
          Spine.Kr K j k * ((gesturalState φ₀ χ j).amp : ℝ) * ((gesturalState φ₀ χ k).amp : ℝ) *
            Real.Angle.sin (SpineGauge.bondPhase (gesturalTwist χ) (gesturalState φ₀ χ) j k)) = 0 := by
    refine Finset.sum_eq_zero fun j _ => ?_
    rw [gesturalState_bondPhase_zero, gesturalState_bondPhase_zero, Real.Angle.sin_zero]
    ring
  rw [hsum, neg_zero]

/-- **Coordinated Syllabic Clock Marching (`canonTwistedFlow = ω`).**
Under intrinsic articulator rhythm `ω : Fin M → ℝ` and zero external drive `0`, every coupled
articulator in `gesturalState φ₀ χ` under `gesturalTwist χ` marches forward at its exact intrinsic
clock rate `ω k` with zero inter-articulator phase slip. -/
theorem gestural_score_canonTwistedFlow_eq_omega {M : ℕ}
    (K : Coupling (Fin M)) (ω : Fin M → ℝ) (φ₀ : Real.Angle) (χ : Fin M → Real.Angle)
    (k : Fin M) :
    SpineGauge.canonTwistedFlow K (gesturalTwist χ) ω 0 (gesturalState φ₀ χ) k = ω k := by
  unfold SpineGauge.canonTwistedFlow
  have harg : ∀ j : Fin M,
      (gesturalState φ₀ χ j).phase - (gesturalState φ₀ χ k).phase + gesturalTwist χ k j = 0 := by
    intro j
    simp only [gesturalState_phase, gesturalTwist, SpineGauge.pureGauge]
    abel
  simp only [Pi.zero_apply, add_zero]
  have hsum :
      ∑ j : Fin M,
        Spine.Kr K k j * ((gesturalState φ₀ χ k).amp : ℝ) * ((gesturalState φ₀ χ j).amp : ℝ) *
          Real.Angle.sin
            ((gesturalState φ₀ χ j).phase - (gesturalState φ₀ χ k).phase + gesturalTwist χ k j) = 0 := by
    refine Finset.sum_eq_zero fun j _ => ?_
    rw [harg j, Real.Angle.sin_zero, mul_zero]
  rw [hsum, add_zero]

/-- **Global Syllabic Clock U(1) Phase Invariance.**
Advancing the global syllabic phase `φ₀ ↦ φ₀ + Δφ` leaves `twistedEnergy`, `twistedPhaseDrift`,
and `canonTwistedFlow` identically unchanged across all articulators. -/
theorem gestural_score_uniform_clock_invariance {M : ℕ}
    (K : Coupling (Fin M)) (ω : Fin M → ℝ) (φ₀ Δφ : Real.Angle) (χ : Fin M → Real.Angle) :
    SpineGauge.twistedEnergy K (gesturalTwist χ) (gesturalState (φ₀ + Δφ) χ) =
      SpineGauge.twistedEnergy K (gesturalTwist χ) (gesturalState φ₀ χ) ∧
    (∀ k : Fin M,
      SpineGauge.twistedPhaseDrift K (gesturalTwist χ) (gesturalState (φ₀ + Δφ) χ) k =
        SpineGauge.twistedPhaseDrift K (gesturalTwist χ) (gesturalState φ₀ χ) k) ∧
    (∀ k : Fin M,
      SpineGauge.canonTwistedFlow K (gesturalTwist χ) ω 0 (gesturalState (φ₀ + Δφ) χ) k =
        SpineGauge.canonTwistedFlow K (gesturalTwist χ) ω 0 (gesturalState φ₀ χ) k) := by
  refine ⟨?_, fun k => ?_, fun k => ?_⟩
  · rw [gestural_score_minimizes_twistedEnergy, gestural_score_minimizes_twistedEnergy]
  · rw [gestural_score_zero_twistedPhaseDrift, gestural_score_zero_twistedPhaseDrift]
  · rw [gestural_score_canonTwistedFlow_eq_omega, gestural_score_canonTwistedFlow_eq_omega]

/-- **Explicit 2-Articulator C–V Witness: In-Phase Onset (`0`) and Anti-Phase Coda (`π`).**
For `M = 2` (consonant + vowel articulators) and ANY coupling `K : Coupling (Fin 2)` and global
syllabic phase `φ₀`:
- In-phase onset (`χ_on = ![0, 0]`) generates zero twist (`A = 0`), attains exact global minimum
  `- ∑ i, ∑ j, (K i j : ℝ)` of `SpineGauge.twistedEnergy` (coinciding with untwisted
  `Spine.energy`), and has identically zero `SpineGauge.twistedPhaseDrift`.
- Anti-phase coda (`χ_coda = ![0, ↑π]`) generates twist `A 0 1 = -(↑π : Real.Angle)`, attains the
  same exact global minimum `- ∑ i, ∑ j, (K i j : ℝ)` of `SpineGauge.twistedEnergy`, and has
  identically zero `SpineGauge.twistedPhaseDrift`. -/
theorem gestural_onset_inphase_and_coda_antiphase_witness
    (K : Coupling (Fin 2)) (φ₀ : Real.Angle) :
    let χ_on : Fin 2 → Real.Angle := ![0, 0]
    let χ_coda : Fin 2 → Real.Angle := ![0, (Real.pi : Real.Angle)]
    gesturalTwist χ_on = (fun _ _ => 0) ∧
    gesturalTwist χ_coda 0 1 = -(Real.pi : Real.Angle) ∧
    SpineGauge.twistedEnergy K (gesturalTwist χ_on) (gesturalState φ₀ χ_on) =
      - ∑ i : Fin 2, ∑ j : Fin 2, (K i j : ℝ) ∧
    SpineGauge.twistedEnergy K (gesturalTwist χ_on) (gesturalState φ₀ χ_on) =
      Spine.energy K (gesturalState φ₀ χ_on) ∧
    (∀ k : Fin 2,
      SpineGauge.twistedPhaseDrift K (gesturalTwist χ_on) (gesturalState φ₀ χ_on) k = 0) ∧
    SpineGauge.twistedEnergy K (gesturalTwist χ_coda) (gesturalState φ₀ χ_coda) =
      - ∑ i : Fin 2, ∑ j : Fin 2, (K i j : ℝ) ∧
    (∀ k : Fin 2,
      SpineGauge.twistedPhaseDrift K (gesturalTwist χ_coda) (gesturalState φ₀ χ_coda) k = 0) := by
  intro χ_on χ_coda
  have hon_twist : gesturalTwist χ_on = (fun _ _ => 0) := by
    funext i j
    fin_cases i <;> fin_cases j <;> simp [gesturalTwist, SpineGauge.pureGauge, χ_on]
  have hcoda_twist : gesturalTwist χ_coda 0 1 = -(Real.pi : Real.Angle) := by
    simp [gesturalTwist, SpineGauge.pureGauge, χ_coda]
  refine ⟨hon_twist, hcoda_twist,
    gestural_score_minimizes_twistedEnergy K φ₀ χ_on,
    ?_,
    fun k => gestural_score_zero_twistedPhaseDrift K φ₀ χ_on k,
    gestural_score_minimizes_twistedEnergy K φ₀ χ_coda,
    fun k => gestural_score_zero_twistedPhaseDrift K φ₀ χ_coda k⟩
  rw [hon_twist, SpineGauge.twistedEnergy_zero]

/-- **Zero Closed-Triangle Holonomy of Any Pure-Gauge Gestural Score.**
For any `χ : Fin M → Real.Angle` and any 3-articulator cycle `(i, j, k)`, the closed U(1) holonomy
`SpineGauge.holonomy (gesturalTwist χ) (gesturalTriangleWalk i j k) 3` vanishes identically
(globally consistent inter-gestural timing graph with zero phase frustration). -/
theorem gestural_pureGauge_zero_holonomy {M : ℕ}
    (χ : Fin M → Real.Angle) (i j k : Fin M) :
    SpineGauge.holonomy (gesturalTwist χ) (gesturalTriangleWalk i j k) 3 = 0 :=
  SpineGauge.holonomy_pureGauge χ (gesturalTriangleWalk i j k) 3 rfl

/-- General closed-walk zero holonomy for any pure-gauge gestural timing graph. -/
theorem gestural_pureGauge_closedWalk_zero_holonomy {M : ℕ}
    (χ : Fin M → Real.Angle) (v : ℕ → Fin M) (m : ℕ) (hclosed : v m = v 0) :
    SpineGauge.holonomy (gesturalTwist χ) v m = 0 :=
  SpineGauge.holonomy_pureGauge χ v m hclosed

/-- **Exact Gauge Conjugacy of Gestural Scores to Untwisted Spine Dynamics.**
For any coupling `K`, target offsets `χ`, and arbitrary articulator state `s`, the twisted gestural
energy and phase drift equal the untwisted `Spine.energy` and `Spine.phaseDrift` of the state
gauge-rotated by `-χ`. -/
theorem gestural_score_gauge_equivalent_to_inphase_spine {M : ℕ}
    (K : Coupling (Fin M)) (χ : Fin M → Real.Angle) (s : Spine.State M) :
    SpineGauge.twistedEnergy K (gesturalTwist χ) s =
      Spine.energy K (SpineGauge.gaugeRotate (-χ) s) ∧
    (∀ k : Fin M,
      SpineGauge.twistedPhaseDrift K (gesturalTwist χ) s k =
        Spine.phaseDrift K (SpineGauge.gaugeRotate (-χ) s) k) :=
  ⟨SpineGauge.twistedEnergy_pureGauge K χ s,
   fun k => SpineGauge.twistedPhaseDrift_pureGauge K χ s k⟩

end GesturalCoordinationSpine

/-! ## 2. Heterogeneous-Stiffness Coupled Multi-Articulator Task Dynamics -/

section MultiArticulatorLyapunov

/-- Composite mechanical Lyapunov energy across `M` articulators with individual natural
frequencies (stiffnesses) `ω : Fin M → ℝ` (e.g. fast tongue tip vs. slow jaw), targets
`q_star : Fin M → ℝ`, positions `q : Fin M → ℝ → ℝ`, and velocities `v : Fin M → ℝ → ℝ`. -/
noncomputable def multiArticLyapunov {M : ℕ} (ω q_star : Fin M → ℝ)
    (q v : Fin M → ℝ → ℝ) (t : ℝ) : ℝ :=
  ∑ i : Fin M, critDampedLyapunov (ω i) (q_star i) (q i) (v i) t

/-- Single-articulator mechanical Lyapunov energy is everywhere nonnegative. -/
theorem critDampedLyapunov_nonneg (w0 q_star : ℝ) (q v : ℝ → ℝ) (t : ℝ) :
    0 ≤ critDampedLyapunov w0 q_star q v t := by
  unfold critDampedLyapunov
  positivity

/-- For positive stiffness `0 < w0`, single-articulator Lyapunov energy vanishes if and only if
both velocity and target error vanish. -/
theorem critDampedLyapunov_eq_zero_iff {w0 : ℝ} (hw : 0 < w0) (q_star : ℝ)
    (q v : ℝ → ℝ) (t : ℝ) :
    critDampedLyapunov w0 q_star q v t = 0 ↔ v t = 0 ∧ q t = q_star := by
  unfold critDampedLyapunov
  constructor
  · intro h0
    have hkin_nn : 0 ≤ (1 / 2 : ℝ) * (v t) ^ 2 := by positivity
    have hpot_nn : 0 ≤ (1 / 2 : ℝ) * w0 ^ 2 * (q t - q_star) ^ 2 := by positivity
    have hkin0 : (1 / 2 : ℝ) * (v t) ^ 2 = 0 := by linarith
    have hpot0 : (1 / 2 : ℝ) * w0 ^ 2 * (q t - q_star) ^ 2 = 0 := by linarith
    have hv_sq : (v t) ^ 2 = 0 := by linarith
    have hv0 : v t = 0 := sq_eq_zero_iff.mp hv_sq
    have hw2_ne : (1 / 2 : ℝ) * w0 ^ 2 ≠ 0 := by positivity
    have hq_sq : (q t - q_star) ^ 2 = 0 := (mul_eq_zero.mp hpot0).resolve_left hw2_ne
    have hq0 : q t = q_star := sub_eq_zero.mp (sq_eq_zero_iff.mp hq_sq)
    exact ⟨hv0, hq0⟩
  · rintro ⟨hv0, hq0⟩
    rw [hv0, hq0, sub_self]
    ring

/-- **Nonnegativity of the Heterogeneous-Stiffness Multi-Articulator Lyapunov Energy.** -/
theorem multiArticLyapunov_nonneg {M : ℕ} (ω q_star : Fin M → ℝ)
    (q v : Fin M → ℝ → ℝ) (t : ℝ) :
    0 ≤ multiArticLyapunov ω q_star q v t :=
  Finset.sum_nonneg fun i _ => critDampedLyapunov_nonneg (ω i) (q_star i) (q i) (v i) t

/-- **Strict Equilibrium Characterization of Multi-Articulator Lyapunov Energy.**
When every articulator has strictly positive stiffness `∀ i, 0 < ω i`, the composite Lyapunov
energy vanishes at time `t` if and only if every articulator simultaneously has zero velocity and
lies at its target (`v i t = 0 ∧ q i t = q_star i`). -/
theorem multiArticLyapunov_eq_zero_iff {M : ℕ} {ω : Fin M → ℝ} (hω : ∀ i : Fin M, 0 < ω i)
    (q_star : Fin M → ℝ) (q v : Fin M → ℝ → ℝ) (t : ℝ) :
    multiArticLyapunov ω q_star q v t = 0 ↔
      ∀ i : Fin M, v i t = 0 ∧ q i t = q_star i := by
  unfold multiArticLyapunov
  rw [Finset.sum_eq_zero_iff_of_nonneg fun i _ =>
    critDampedLyapunov_nonneg (ω i) (q_star i) (q i) (v i) t]
  constructor
  · intro h i
    exact (critDampedLyapunov_eq_zero_iff (hω i) (q_star i) (q i) (v i) t).mp (h i (Finset.mem_univ i))
  · intro h i _
    exact (critDampedLyapunov_eq_zero_iff (hω i) (q_star i) (q i) (v i) t).mpr (h i)

/-- **Exact Time Derivative of the Heterogeneous Multi-Articulator Lyapunov Energy.**
If each articulator `i : Fin M` obeys its own critically damped second-order task-dynamic ODE with
stiffness `ω i` and target `q_star i`, then:
  `dV/dt = -2 ∑_{i : Fin M} ω_i * v_i(t)²`. -/
theorem multiArticLyapunov_hasDerivAt {M : ℕ} {ω q_star : Fin M → ℝ} {t : ℝ}
    {q v : Fin M → ℝ → ℝ}
    (hq : ∀ i : Fin M, HasDerivAt (q i) (v i t) t)
    (hv : ∀ i : Fin M,
      HasDerivAt (v i) (-2 * ω i * v i t - (ω i) ^ 2 * (q i t - q_star i)) t) :
    HasDerivAt (multiArticLyapunov ω q_star q v)
      (-2 * ∑ i : Fin M, ω i * (v i t) ^ 2) t := by
  have hsum :
      HasDerivAt (fun s => ∑ i : Fin M, critDampedLyapunov (ω i) (q_star i) (q i) (v i) s)
        (∑ i : Fin M, (-2 * ω i * (v i t) ^ 2)) t :=
    HasDerivAt.fun_sum fun i _ => critDamped_lyapunov_hasDerivAt (hq i) (hv i)
  have hval :
      (∑ i : Fin M, (-2 * ω i * (v i t) ^ 2)) = -2 * ∑ i : Fin M, ω i * (v i t) ^ 2 := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    ring
  rw [hval] at hsum
  exact hsum

/-- **Monotonic Dissipation (`dV/dt ≤ 0`) of Multi-Articulator Task Dynamics.**
For nonnegative stiffnesses `∀ i, 0 ≤ ω i`, `deriv (multiArticLyapunov ω q_star q v) t ≤ 0`. -/
theorem multiArticLyapunov_deriv_nonpos {M : ℕ} {ω q_star : Fin M → ℝ} {t : ℝ}
    (hω : ∀ i : Fin M, 0 ≤ ω i) {q v : Fin M → ℝ → ℝ}
    (hq : ∀ i : Fin M, HasDerivAt (q i) (v i t) t)
    (hv : ∀ i : Fin M,
      HasDerivAt (v i) (-2 * ω i * v i t - (ω i) ^ 2 * (q i t - q_star i)) t) :
    deriv (multiArticLyapunov ω q_star q v) t ≤ 0 := by
  rw [(multiArticLyapunov_hasDerivAt hq hv).deriv]
  have hnn : 0 ≤ ∑ i : Fin M, ω i * (v i t) ^ 2 :=
    Finset.sum_nonneg fun i _ => mul_nonneg (hω i) (sq_nonneg _)
  linarith

/-- **Strict Dissipation (`dV/dt < 0`) Whenever Any Positive-Stiffness Articulator Is Moving.** -/
theorem multiArticLyapunov_deriv_strict_neg {M : ℕ} {ω q_star : Fin M → ℝ} {t : ℝ}
    (hω : ∀ i : Fin M, 0 ≤ ω i) {q v : Fin M → ℝ → ℝ}
    (hq : ∀ i : Fin M, HasDerivAt (q i) (v i t) t)
    (hv : ∀ i : Fin M,
      HasDerivAt (v i) (-2 * ω i * v i t - (ω i) ^ 2 * (q i t - q_star i)) t)
    {i₀ : Fin M} (hω₀ : 0 < ω i₀) (hv₀ : v i₀ t ≠ 0) :
    deriv (multiArticLyapunov ω q_star q v) t < 0 := by
  rw [(multiArticLyapunov_hasDerivAt hq hv).deriv]
  have hterm_pos : 0 < ω i₀ * (v i₀ t) ^ 2 := mul_pos hω₀ (sq_pos_of_ne_zero hv₀)
  have hle : ω i₀ * (v i₀ t) ^ 2 ≤ ∑ i : Fin M, ω i * (v i t) ^ 2 :=
    Finset.single_le_sum (f := fun i => ω i * (v i t) ^ 2)
      (fun i _ => mul_nonneg (hω i) (sq_nonneg _)) (Finset.mem_univ i₀)
  linarith

/-- **Global Monotonic Decay (`Antitone V`) of Heterogeneous Multi-Articulator Lyapunov Energy.** -/
theorem multiArticLyapunov_antitone {M : ℕ} {ω q_star : Fin M → ℝ}
    (hω : ∀ i : Fin M, 0 ≤ ω i) {q v : Fin M → ℝ → ℝ}
    (hq : ∀ (i : Fin M) (t : ℝ), HasDerivAt (q i) (v i t) t)
    (hv : ∀ (i : Fin M) (t : ℝ),
      HasDerivAt (v i) (-2 * ω i * v i t - (ω i) ^ 2 * (q i t - q_star i)) t) :
    Antitone (multiArticLyapunov ω q_star q v) := by
  refine antitone_of_deriv_nonpos ?_ ?_
  · intro t
    exact (multiArticLyapunov_hasDerivAt (fun i => hq i t) (fun i => hv i t)).differentiableAt
  · intro t
    exact multiArticLyapunov_deriv_nonpos hω (fun i => hq i t) (fun i => hv i t)

/-- **Per-Articulator Target-Error Bound From Composite Lyapunov Energy.**
Every positive-stiffness articulator satisfies
`(q i t - q_star i)² ≤ 2 * multiArticLyapunov ω q_star q v t / (ω i)²`. -/
theorem multiArticLyapunov_coord_bound {M : ℕ} (ω q_star : Fin M → ℝ)
    (q v : Fin M → ℝ → ℝ) (t : ℝ) {i : Fin M} (hωi : 0 < ω i) :
    (q i t - q_star i) ^ 2 ≤ 2 * multiArticLyapunov ω q_star q v t / (ω i) ^ 2 := by
  have hsingle : critDampedLyapunov (ω i) (q_star i) (q i) (v i) t ≤
      multiArticLyapunov ω q_star q v t :=
    Finset.single_le_sum (f := fun j => critDampedLyapunov (ω j) (q_star j) (q j) (v j) t)
      (fun j _ => critDampedLyapunov_nonneg (ω j) (q_star j) (q j) (v j) t) (Finset.mem_univ i)
  have hpot : (1 / 2 : ℝ) * (ω i) ^ 2 * (q i t - q_star i) ^ 2 ≤
      critDampedLyapunov (ω i) (q_star i) (q i) (v i) t := by
    unfold critDampedLyapunov
    linarith [sq_nonneg (v i t)]
  have hw2 : 0 < (ω i) ^ 2 := sq_pos_of_pos hωi
  rw [le_div_iff₀ hw2]
  linarith

end MultiArticulatorLyapunov

/-! ## 3. Task-Dynamic Normalized Gestural Target Superposition -/

section GesturalTargetBlending

/-- Task-dynamic normalized gestural target superposition across `G` active gestures and `P`
vocal-tract coordinates:
  `gesturalBlend w T p = (∑ g, w g * T g p) / (∑ g, w g)`. -/
noncomputable def gesturalBlend {G P : ℕ} (w : Fin G → ℝ) (T : Fin G → Fin P → ℝ) : Fin P → ℝ :=
  fun p => (∑ g : Fin G, w g * T g p) / (∑ g : Fin G, w g)

/-- Normalized gestural blending is an exact finite convex combination with weights
`α g = w g / ∑ h, w h` summing to `1`. -/
theorem gesturalBlend_eq_convex_comb {G P : ℕ}
    {w : Fin G → ℝ} (hw_nn : ∀ g : Fin G, 0 ≤ w g) (hw_pos : 0 < ∑ g : Fin G, w g)
    (T : Fin G → Fin P → ℝ) :
    let α : Fin G → ℝ := fun g => w g / (∑ h : Fin G, w h)
    (∀ g : Fin G, 0 ≤ α g) ∧
    (∑ g : Fin G, α g = 1) ∧
    gesturalBlend w T = fun p => ∑ g : Fin G, α g * T g p := by
  intro α
  have hsum_ne : ∑ h : Fin G, w h ≠ 0 := ne_of_gt hw_pos
  refine ⟨fun g => div_nonneg (hw_nn g) (le_of_lt hw_pos), ?_, ?_⟩
  · dsimp only [α]
    rw [← Finset.sum_div, div_self hsum_ne]
  · funext p
    unfold gesturalBlend
    dsimp only [α]
    rw [Finset.sum_div]
    refine Finset.sum_congr rfl fun g _ => ?_
    ring

/-- **Normalized Gestural Target Blending Preserves Open-Simplex LSF Validity (`IsValidLSF`).**
For any nonnegative gesture activations `w` with positive total weight `∑ w > 0`, blending any
family of valid vocal-tract LSF targets `T g` produces a strictly ordered valid LSF target
`IsValidLSF (gesturalBlend w T)` (via `lsf_convex_comb_valid`). -/
theorem gesturalBlend_preserves_IsValidLSF {G P : ℕ}
    {w : Fin G → ℝ} (hw_nn : ∀ g : Fin G, 0 ≤ w g) (hw_pos : 0 < ∑ g : Fin G, w g)
    {T : Fin G → Fin P → ℝ} (hT : ∀ g : Fin G, IsValidLSF (T g)) :
    IsValidLSF (gesturalBlend w T) := by
  obtain ⟨hα_nn, hα_sum, hblend⟩ := gesturalBlend_eq_convex_comb hw_nn hw_pos T
  rw [hblend]
  exact lsf_convex_comb_valid (fun g => w g / ∑ h : Fin G, w h) hα_nn hα_sum T hT

/-- **Normalized Gestural Target Blending Preserves Any Closed Coordinate Interval `[a, b]`.** -/
theorem gesturalBlend_preserves_Icc {G P : ℕ}
    {w : Fin G → ℝ} (hw_nn : ∀ g : Fin G, 0 ≤ w g) (hw_pos : 0 < ∑ g : Fin G, w g)
    {T : Fin G → Fin P → ℝ} {a b : ℝ} {p : Fin P}
    (hT : ∀ g : Fin G, a ≤ T g p ∧ T g p ≤ b) :
    a ≤ gesturalBlend w T p ∧ gesturalBlend w T p ≤ b := by
  unfold gesturalBlend
  have hlo : a * (∑ g : Fin G, w g) ≤ ∑ g : Fin G, w g * T g p := by
    rw [Finset.mul_sum]
    refine Finset.sum_le_sum fun g _ => ?_
    have hmul := mul_le_mul_of_nonneg_left (hT g).1 (hw_nn g)
    linarith
  have hhi : ∑ g : Fin G, w g * T g p ≤ b * (∑ g : Fin G, w g) := by
    rw [Finset.mul_sum]
    refine Finset.sum_le_sum fun g _ => ?_
    have hmul := mul_le_mul_of_nonneg_left (hT g).2 (hw_nn g)
    linarith
  exact ⟨(le_div_iff₀ hw_pos).mpr hlo, (div_le_iff₀ hw_pos).mpr hhi⟩

/-- **Normalized Gestural Target Blending Preserves Any Open Coordinate Interval `(a, b)`.** -/
theorem gesturalBlend_preserves_Ioo {G P : ℕ}
    {w : Fin G → ℝ} (hw_nn : ∀ g : Fin G, 0 ≤ w g) (hw_pos : 0 < ∑ g : Fin G, w g)
    {T : Fin G → Fin P → ℝ} {a b : ℝ} {p : Fin P}
    (hT : ∀ g : Fin G, a < T g p ∧ T g p < b) :
    a < gesturalBlend w T p ∧ gesturalBlend w T p < b := by
  unfold gesturalBlend
  have hex : ∃ g₀ : Fin G, 0 < w g₀ := by
    by_contra hall
    push Not at hall
    have hsum0 : ∑ g : Fin G, w g = 0 :=
      Finset.sum_eq_zero fun g _ => le_antisymm (hall g) (hw_nn g)
    linarith
  obtain ⟨g₀, hg₀⟩ := hex
  have hlo : a * (∑ g : Fin G, w g) < ∑ g : Fin G, w g * T g p := by
    rw [Finset.mul_sum]
    refine Finset.sum_lt_sum (fun g _ => ?_) ⟨g₀, Finset.mem_univ g₀, ?_⟩
    · have := mul_le_mul_of_nonneg_left (le_of_lt (hT g).1) (hw_nn g); linarith
    · have := mul_lt_mul_of_pos_left (hT g₀).1 hg₀; linarith
  have hhi : ∑ g : Fin G, w g * T g p < b * (∑ g : Fin G, w g) := by
    rw [Finset.mul_sum]
    refine Finset.sum_lt_sum (fun g _ => ?_) ⟨g₀, Finset.mem_univ g₀, ?_⟩
    · have := mul_le_mul_of_nonneg_left (le_of_lt (hT g).2) (hw_nn g); linarith
    · have := mul_lt_mul_of_pos_left (hT g₀).2 hg₀; linarith
  exact ⟨(lt_div_iff₀ hw_pos).mpr hlo, (div_lt_iff₀ hw_pos).mpr hhi⟩

/-- **Normalized Gestural Blending Preserves Open Kelly–Lochbaum LAR Bounds `(-L, L)`.**
If every gesture target coordinate lies inside `(-L, L)` (`|T g p| < L`), then the blended target
satisfies `|gesturalBlend w T p| < L` (guaranteeing strictly bounded log-area-ratio coordinates). -/
theorem gesturalBlend_preserves_lar_interval {G P : ℕ}
    {w : Fin G → ℝ} (hw_nn : ∀ g : Fin G, 0 ≤ w g) (hw_pos : 0 < ∑ g : Fin G, w g)
    {T : Fin G → Fin P → ℝ} {L : ℝ} {p : Fin P}
    (hT : ∀ g : Fin G, |T g p| < L) :
    |gesturalBlend w T p| < L := by
  rw [abs_lt]
  exact gesturalBlend_preserves_Ioo hw_nn hw_pos fun g => abs_lt.mp (hT g)

/-- **Exact Single-Active-Gesture Target Recovery (Zero Shrinkage).**
When only gesture `g₀` has strictly positive activation (`w g₀ > 0`) and all other gestures have
zero activation (`∀ g ≠ g₀, w g = 0`), `gesturalBlend w T = T g₀` identically. -/
theorem gesturalBlend_single_active {G P : ℕ}
    {w : Fin G → ℝ} {g₀ : Fin G} (hg₀ : 0 < w g₀) (hzero : ∀ g : Fin G, g ≠ g₀ → w g = 0)
    (T : Fin G → Fin P → ℝ) :
    gesturalBlend w T = T g₀ := by
  funext p
  unfold gesturalBlend
  have hden : ∑ g : Fin G, w g = w g₀ := by
    rw [Finset.sum_eq_single g₀]
    · intro g _ hne; exact hzero g hne
    · intro hmem; exact absurd (Finset.mem_univ g₀) hmem
  have hnum : ∑ g : Fin G, w g * T g p = w g₀ * T g₀ p := by
    rw [Finset.sum_eq_single g₀]
    · intro g _ hne; rw [hzero g hne, zero_mul]
    · intro hmem; exact absurd (Finset.mem_univ g₀) hmem
  rw [hnum, hden, mul_div_cancel_left₀ _ (ne_of_gt hg₀)]

/-- **Scale Invariance (0-Homogeneity) of Normalized Gestural Blending.**
Multiplying all gesture activations by any nonzero constant `c ≠ 0` leaves `gesturalBlend`
identically unchanged. -/
theorem gesturalBlend_scale_invariant {G P : ℕ}
    {c : ℝ} (hc : c ≠ 0) (w : Fin G → ℝ) (T : Fin G → Fin P → ℝ) :
    gesturalBlend (fun g => c * w g) T = gesturalBlend w T := by
  funext p
  unfold gesturalBlend
  have hnum : ∑ g : Fin G, c * w g * T g p = c * ∑ g : Fin G, w g * T g p := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun g _ => ?_
    ring
  rw [hnum, ← Finset.mul_sum, mul_div_mul_left _ _ hc]

/-- **Idempotence on Uniform Targets.** If all gestures share the same target `T₀` and `∑ w > 0`,
then `gesturalBlend w (fun _ => T₀) = T₀`. -/
theorem gesturalBlend_const_target {G P : ℕ}
    {w : Fin G → ℝ} (hw_pos : 0 < ∑ g : Fin G, w g) (T₀ : Fin P → ℝ) :
    gesturalBlend w (fun _ => T₀) = T₀ := by
  funext p
  unfold gesturalBlend
  rw [← Finset.sum_mul, mul_div_cancel_left₀ _ (ne_of_gt hw_pos)]

end GesturalTargetBlending

/-! ## 4. Higher-Order (`C²` / `C³` / `C^{n+2}`) Smoothness of Articulator Response -/

section ArticulatorSmoothness

/-- Exact second derivative of a critically damped articulator trajectory driven by `u`:
if `q' = v` everywhere and `v'(t) = -2 ω₀ v(t) - ω₀² (q(t) - u(t))`, then `deriv q` has derivative
`-2 ω₀ v(t) - ω₀² (q(t) - u(t))` at `t`. -/
theorem articulator_second_deriv_hasDerivAt {ω₀ : ℝ} {q v u : ℝ → ℝ}
    (hq : ∀ t : ℝ, HasDerivAt q (v t) t)
    {t : ℝ} (hv : HasDerivAt v (-2 * ω₀ * v t - ω₀ ^ 2 * (q t - u t)) t) :
    HasDerivAt (deriv q) (-2 * ω₀ * v t - ω₀ ^ 2 * (q t - u t)) t := by
  have hdq : deriv q = v := funext fun s => (hq s).deriv
  rw [hdq]
  exact hv

/-- Exact formula for `deriv (deriv q) t` along a critically damped driven articulator ODE. -/
theorem articulator_second_deriv_eq {ω₀ : ℝ} {q v u : ℝ → ℝ}
    (hq : ∀ t : ℝ, HasDerivAt q (v t) t)
    {t : ℝ} (hv : HasDerivAt v (-2 * ω₀ * v t - ω₀ ^ 2 * (q t - u t)) t) :
    deriv (deriv q) t = -2 * ω₀ * v t - ω₀ ^ 2 * (q t - u t) :=
  (articulator_second_deriv_hasDerivAt hq hv).deriv

/-- **Exact `+2`-Derivative ODE Regularity Boost (`C^n` Drive ⟹ `C^{n+2}` Articulator Trajectory).**
For any `n : ℕ` and any global solution `(q, v)` to the driven critically damped ODE
`q'(t) = v(t)`, `v'(t) = -2 ω₀ v(t) - ω₀² (q(t) - u(t))`:
if `ContDiff ℝ n u`, then `ContDiff ℝ (n + 2) q`. -/
theorem articulator_contDiff_add_two_of_drive (ω₀ : ℝ) {q v u : ℝ → ℝ}
    (hq : ∀ t : ℝ, HasDerivAt q (v t) t)
    (hv : ∀ t : ℝ, HasDerivAt v (-2 * ω₀ * v t - ω₀ ^ 2 * (q t - u t)) t) :
    ∀ n : ℕ, ContDiff ℝ (n : WithTop ℕ∞) u → ContDiff ℝ ((n + 2 : ℕ) : WithTop ℕ∞) q := by
  have hdiff_q : Differentiable ℝ q := fun t => (hq t).differentiableAt
  have hdiff_v : Differentiable ℝ v := fun t => (hv t).differentiableAt
  have hdq : deriv q = v := funext fun t => (hq t).deriv
  have hdv : deriv v = fun t => -2 * ω₀ * v t - ω₀ ^ 2 * (q t - u t) :=
    funext fun t => (hv t).deriv
  intro n
  induction n with
  | zero =>
    intro hu0
    have hcont_u : Continuous u := contDiff_zero.mp hu0
    have hcont_q : Continuous q := hdiff_q.continuous
    have hcont_v : Continuous v := hdiff_v.continuous
    have hcont_dv : Continuous (deriv v) := by
      rw [hdv]
      exact (continuous_const.mul hcont_v).sub (continuous_const.mul (hcont_q.sub hcont_u))
    have hv1 : ContDiff ℝ (1 : WithTop ℕ∞) v :=
      contDiff_one_iff_deriv.mpr ⟨hdiff_v, hcont_dv⟩
    have hq2 : ContDiff ℝ ((1 : WithTop ℕ∞) + 1) q := by
      rw [contDiff_succ_iff_deriv]
      exact ⟨hdiff_q, fun h => absurd h (by simp), by rwa [hdq]⟩
    have hcast2 : (((0 + 2 : ℕ) : WithTop ℕ∞)) = (1 : WithTop ℕ∞) + 1 := by norm_cast
    rwa [hcast2]
  | succ k ih =>
    intro hu_succ
    have hk_le : ((k : ℕ) : WithTop ℕ∞) ≤ ((k + 1 : ℕ) : WithTop ℕ∞) := by
      exact_mod_cast Nat.le_succ k
    have hq_k2 : ContDiff ℝ ((k + 2 : ℕ) : WithTop ℕ∞) q := ih (hu_succ.of_le hk_le)
    have hq_k1 : ContDiff ℝ ((k + 1 : ℕ) : WithTop ℕ∞) q :=
      hq_k2.of_le (by exact_mod_cast Nat.le_succ (k + 1))
    have hcast_k2 : ((k + 2 : ℕ) : WithTop ℕ∞) = ((k + 1 : ℕ) : WithTop ℕ∞) + 1 := by norm_cast
    have hv_k1 : ContDiff ℝ ((k + 1 : ℕ) : WithTop ℕ∞) v := by
      rw [hcast_k2] at hq_k2
      have hderiv := (contDiff_succ_iff_deriv.mp hq_k2).2.2
      rwa [hdq] at hderiv
    have hdv_k1 : ContDiff ℝ ((k + 1 : ℕ) : WithTop ℕ∞) (deriv v) := by
      rw [hdv]
      exact (contDiff_const.mul hv_k1).sub (contDiff_const.mul (hq_k1.sub hu_succ))
    have hv_k2 : ContDiff ℝ (((k + 1 : ℕ) : WithTop ℕ∞) + 1) v :=
      contDiff_succ_iff_deriv.mpr ⟨hdiff_v, fun h => absurd h (by simp), hdv_k1⟩
    have hcast_k3 : ((k + 1 + 2 : ℕ) : WithTop ℕ∞) = (((k + 1 : ℕ) : WithTop ℕ∞) + 1) + 1 := by
      norm_cast
    rw [hcast_k3, contDiff_succ_iff_deriv]
    refine ⟨hdiff_q, fun h => absurd h (by simp), ?_⟩
    rwa [hdq]

/-- **`C²` Smoothness of Articulator Response Under Continuous Gestural Drive.**
Whenever the gestural drive `u : ℝ → ℝ` is continuous, every global critically damped articulator
response `q` satisfies `ContDiff ℝ 2 q` (continuous acceleration everywhere). -/
theorem articulator_contDiff_two_of_continuous_drive {ω₀ : ℝ} {q v u : ℝ → ℝ}
    (hq : ∀ t : ℝ, HasDerivAt q (v t) t)
    (hv : ∀ t : ℝ, HasDerivAt v (-2 * ω₀ * v t - ω₀ ^ 2 * (q t - u t)) t)
    (hu : Continuous u) :
    ContDiff ℝ 2 q := by
  have h := articulator_contDiff_add_two_of_drive ω₀ hq hv 0 (contDiff_zero.mpr hu)
  simpa using h

/-- **`C³` (Continuous-Jerk) Smoothness of Articulator Response Under `C¹` Gestural Drive.**
Whenever the gestural drive `u : ℝ → ℝ` is `C¹` (`ContDiff ℝ 1 u`), every global critically damped
articulator response `q` satisfies `ContDiff ℝ 3 q` (and in particular `ContDiff ℝ 2 q`). -/
theorem articulator_contDiff_three_of_c1_drive {ω₀ : ℝ} {q v u : ℝ → ℝ}
    (hq : ∀ t : ℝ, HasDerivAt q (v t) t)
    (hv : ∀ t : ℝ, HasDerivAt v (-2 * ω₀ * v t - ω₀ ^ 2 * (q t - u t)) t)
    (hu : ContDiff ℝ 1 u) :
    ContDiff ℝ 3 q := by
  have h := articulator_contDiff_add_two_of_drive ω₀ hq hv 1 (by simpa using hu)
  simpa using h

end ArticulatorSmoothness

/-! ## Registered Foundation Nodes -/

section RegisteredNodes

def node_gestural_twistedEnergy_lower_bound : Foundation.Meta.NodeMeta :=
  { decl := ``gestural_twistedEnergy_lower_bound,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-correspondence: M-articulator gestural oscillator state modelled as a unit-amplitude Rung-0 SpineGauge state with nonnegative coupling K"],
    title := "SPINE-ROOTED GESTURAL TWISTED-ENERGY LOWER BOUND: unit-amplitude SpineGauge.twistedEnergy K A s ≥ -∑ K_ij for any twist A",
    paper := "Acoustic Gestural Spine Lean Formalization 2026-12-04" }

def node_gestural_score_minimizes_twistedEnergy : Foundation.Meta.NodeMeta :=
  { decl := ``gestural_score_minimizes_twistedEnergy,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-correspondence: Browman–Goldstein inter-gestural phase offsets χ encoded as pure-gauge SpineGauge bond twist A_ij = χ_i - χ_j"],
    title := "SPINE-ROOTED GESTURAL SCORE GLOBAL ENERGY MINIMUM: gesturalState φ₀ χ under gesturalTwist χ attains exact global minimum -∑ K_ij of SpineGauge.twistedEnergy",
    paper := "Acoustic Gestural Spine Lean Formalization 2026-12-04" }

def node_gestural_score_strict_energy_penalty_of_slip : Foundation.Meta.NodeMeta :=
  { decl := ``gestural_score_strict_energy_penalty_of_slip,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-correspondence: inter-gestural phase slip between a positively coupled articulator pair modelled on SpineGauge"],
    title := "SPINE-ROOTED INTER-GESTURAL PHASE-SLIP PENALTY: any relative-phase deviation on a bond with K_ij > 0 strictly increases SpineGauge.twistedEnergy above the gestural minimum",
    paper := "Acoustic Gestural Spine Lean Formalization 2026-12-04" }

def node_gestural_score_zero_twistedPhaseDrift : Foundation.Meta.NodeMeta :=
  { decl := ``gestural_score_zero_twistedPhaseDrift,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-correspondence: coordinated Browman–Goldstein gestural score modelled as stationary equilibrium of SpineGauge.twistedPhaseDrift"],
    title := "SPINE-ROOTED GESTURAL SCORE ZERO PHASE DRIFT: SpineGauge.twistedPhaseDrift K (gesturalTwist χ) (gesturalState φ₀ χ) k = 0 for every articulator k",
    paper := "Acoustic Gestural Spine Lean Formalization 2026-12-04" }

def node_gestural_score_canonTwistedFlow_eq_omega : Foundation.Meta.NodeMeta :=
  { decl := ``gestural_score_canonTwistedFlow_eq_omega,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-correspondence: coupled speech articulators marching at intrinsic syllabic clock rate ω under SpineGauge.canonTwistedFlow"],
    title := "SPINE-ROOTED COORDINATED SYLLABIC MARCHING: under intrinsic rhythm ω and zero drive, SpineGauge.canonTwistedFlow K (gesturalTwist χ) ω 0 (gesturalState φ₀ χ) k = ω k",
    paper := "Acoustic Gestural Spine Lean Formalization 2026-12-04" }

def node_gestural_score_uniform_clock_invariance : Foundation.Meta.NodeMeta :=
  { decl := ``gestural_score_uniform_clock_invariance,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-correspondence: global syllabic clock phase translation φ₀ ↦ φ₀ + Δφ of a coordinated gestural score on SpineGauge"],
    title := "SPINE-ROOTED SYLLABIC CLOCK U(1) INVARIANCE: global phase shift φ₀ ↦ φ₀ + Δφ preserves twistedEnergy, twistedPhaseDrift, and canonTwistedFlow",
    paper := "Acoustic Gestural Spine Lean Formalization 2026-12-04" }

def node_gestural_onset_inphase_and_coda_antiphase_witness : Foundation.Meta.NodeMeta :=
  { decl := ``gestural_onset_inphase_and_coda_antiphase_witness,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-correspondence: 2-articulator C–V syllable onset (in-phase 0) and coda (anti-phase π) coordination modelled on SpineGauge"],
    title := "SPINE-ROOTED C–V ONSET IN-PHASE & CODA ANTI-PHASE WITNESS: both χ = ![0, 0] (A = 0) and χ = ![0, π] (A₀₁ = -π) minimize SpineGauge.twistedEnergy with zero twistedPhaseDrift",
    paper := "Acoustic Gestural Spine Lean Formalization 2026-12-04" }

def node_gestural_pureGauge_zero_holonomy : Foundation.Meta.NodeMeta :=
  { decl := ``gestural_pureGauge_zero_holonomy,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-correspondence: 3-articulator closed coordination loop in a pure-gauge inter-gestural timing graph on SpineGauge"],
    title := "SPINE-ROOTED ZERO GESTURAL TRIANGLE HOLONOMY: every 3-articulator closed cycle under gesturalTwist χ has SpineGauge.holonomy = 0",
    paper := "Acoustic Gestural Spine Lean Formalization 2026-12-04" }

def node_gestural_score_gauge_equivalent_to_inphase_spine : Foundation.Meta.NodeMeta :=
  { decl := ``gestural_score_gauge_equivalent_to_inphase_spine,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-correspondence: pure-gauge gestural phase offsets χ gauge-conjugated to untwisted in-phase Spine energy and phase drift"],
    title := "SPINE-ROOTED GESTURAL GAUGE CONJUGACY: twistedEnergy and twistedPhaseDrift under gesturalTwist χ equal untwisted Spine.energy and Spine.phaseDrift at gaugeRotate (-χ) s",
    paper := "Acoustic Gestural Spine Lean Formalization 2026-12-04" }

def node_multiArticLyapunov_nonneg : Foundation.Meta.NodeMeta :=
  { decl := ``multiArticLyapunov_nonneg,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: composite quadratic Lyapunov energy of M heterogeneous-stiffness articulators"],
    title := "MULTI-ARTICULATOR LYAPUNOV NONNEGATIVITY: multiArticLyapunov ω q_star q v t ≥ 0",
    paper := "Acoustic Gestural Spine Lean Formalization 2026-12-04" }

def node_multiArticLyapunov_eq_zero_iff : Foundation.Meta.NodeMeta :=
  { decl := ``multiArticLyapunov_eq_zero_iff,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: equilibrium state of M positive-stiffness articulators at individual targets q_star"],
    title := "MULTI-ARTICULATOR LYAPUNOV EQUILIBRIUM: for ∀ i, 0 < ω i, multiArticLyapunov = 0 iff ∀ i, v i t = 0 ∧ q i t = q_star i",
    paper := "Acoustic Gestural Spine Lean Formalization 2026-12-04" }

def node_multiArticLyapunov_hasDerivAt : Foundation.Meta.NodeMeta :=
  { decl := ``multiArticLyapunov_hasDerivAt,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: M decoupled-stiffness critically damped 2nd-order articulatory task-dynamic oscillators"],
    title := "MULTI-ARTICULATOR LYAPUNOV EXACT DISSIPATION: dV/dt = -2 ∑ ω_i v_i(t)² along any heterogeneous task-dynamic trajectory",
    paper := "Acoustic Gestural Spine Lean Formalization 2026-12-04" }

def node_multiArticLyapunov_deriv_nonpos : Foundation.Meta.NodeMeta :=
  { decl := ``multiArticLyapunov_deriv_nonpos,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: monotonic energy dissipation across M heterogeneous-stiffness articulators"],
    title := "MULTI-ARTICULATOR LYAPUNOV STABILITY: for ω_i ≥ 0, deriv (multiArticLyapunov ω q_star q v) t ≤ 0",
    paper := "Acoustic Gestural Spine Lean Formalization 2026-12-04" }

def node_multiArticLyapunov_deriv_strict_neg : Foundation.Meta.NodeMeta :=
  { decl := ``multiArticLyapunov_deriv_strict_neg,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: strict dissipation whenever any positive-stiffness articulator has nonzero velocity"],
    title := "MULTI-ARTICULATOR STRICT DISSIPATION: if 0 < ω i₀ and v i₀ t ≠ 0, then deriv (multiArticLyapunov ω q_star q v) t < 0",
    paper := "Acoustic Gestural Spine Lean Formalization 2026-12-04" }

def node_multiArticLyapunov_antitone : Foundation.Meta.NodeMeta :=
  { decl := ``multiArticLyapunov_antitone,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: global monotone Lyapunov decay of heterogeneous multi-articulator task dynamics"],
    title := "MULTI-ARTICULATOR GLOBAL LYAPUNOV DECAY: for ω_i ≥ 0, multiArticLyapunov ω q_star q v is globally Antitone in time",
    paper := "Acoustic Gestural Spine Lean Formalization 2026-12-04" }

def node_gesturalBlend_preserves_IsValidLSF : Foundation.Meta.NodeMeta :=
  { decl := ``gesturalBlend_preserves_IsValidLSF,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: task-dynamic normalized gestural target superposition acting on the open LSF ordering simplex (Schur–Cohn filter stability external)"],
    title := "GESTURAL TARGET BLENDING PRESERVES OPEN LSF SIMPLEX: for w ≥ 0 with ∑ w > 0, gesturalBlend w T preserves IsValidLSF",
    paper := "Acoustic Gestural Spine Lean Formalization 2026-12-04" }

def node_gesturalBlend_preserves_lar_interval : Foundation.Meta.NodeMeta :=
  { decl := ``gesturalBlend_preserves_lar_interval,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: normalized gestural target blending preserving open symmetric Kelly–Lochbaum LAR bounds (-L, L)"],
    title := "GESTURAL TARGET BLENDING PRESERVES LAR BOUNDS: if ∀ g, |T g p| < L and w ≥ 0, ∑ w > 0, then |gesturalBlend w T p| < L",
    paper := "Acoustic Gestural Spine Lean Formalization 2026-12-04" }

def node_gesturalBlend_single_active : Foundation.Meta.NodeMeta :=
  { decl := ``gesturalBlend_single_active,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: single active gesture with all competing gesture weights zero"],
    title := "GESTURAL TARGET BLENDING ZERO SHRINKAGE: when only gesture g₀ has w g₀ > 0, gesturalBlend w T = T g₀ identically",
    paper := "Acoustic Gestural Spine Lean Formalization 2026-12-04" }

def node_articulator_contDiff_add_two_of_drive : Foundation.Meta.NodeMeta :=
  { decl := ``articulator_contDiff_add_two_of_drive,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CRITICALLY DAMPED ODE +2 REGULARITY GAIN: any global solution (q, v) of q' = v, v' = -2 ω₀ v - ω₀² (q - u) with ContDiff ℝ n u satisfies ContDiff ℝ (n + 2) q",
    paper := "Acoustic Gestural Spine Lean Formalization 2026-12-04" }

def node_articulator_contDiff_two_of_continuous_drive : Foundation.Meta.NodeMeta :=
  { decl := ``articulator_contDiff_two_of_continuous_drive,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: critically damped 2nd-order articulatory response driven by continuous gestural target trajectory u"],
    title := "ARTICULATOR C² SMOOTHNESS UNDER CONTINUOUS DRIVE: continuous gestural drive u guarantees ContDiff ℝ 2 q everywhere",
    paper := "Acoustic Gestural Spine Lean Formalization 2026-12-04" }

def node_articulator_contDiff_three_of_c1_drive : Foundation.Meta.NodeMeta :=
  { decl := ``articulator_contDiff_three_of_c1_drive,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: critically damped 2nd-order articulatory response driven by C¹ smoothstep-gated gestural target trajectory u"],
    title := "ARTICULATOR C³ (CONTINUOUS-JERK) SMOOTHNESS UNDER C¹ DRIVE: ContDiff ℝ 1 u guarantees ContDiff ℝ 3 q everywhere",
    paper := "Acoustic Gestural Spine Lean Formalization 2026-12-04" }

end RegisteredNodes

end Foundation.Rung0.AcousticGesturalSpine
