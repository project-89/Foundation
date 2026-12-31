/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.SurfingThermodynamics`
- Milestone: `CB-011` (Free-body surfing, recoil & two-reservoir Clausius)
- Track / Clearinghouse Tier: `Core` (Mode B trunk-intake candidate)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/SurfingThermodynamics.lean`, sha256 `f7a465daa59c2cb280aa8450c7bd835933d47f0f116fe1e5d69ffcaaab23c082`)
- Declarations: `19` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-011 Formal Companion: Free-Body 3D Soliton Repulsive Acceleration & Living-Inertia
Difference-in-Differences, Continuous Translation Momentum Conservation & External-Drive
Work Balance, Exact Two-Reservoir First Law & Bulk-Drift-Free Clausius Rearrangement,
Mean Second-Law Positivity under Nonnegative Conductance, Carnot Reversible Refrigeration
Benchmark, Time-Scale-Invariant Transport-Normalized Leverage, and Living CliffordCLR
Feedback Amplification vs Feed-Forward Control.

Compiled against pinned Foundation (`wt-foundation-rung31`, checkout `144194dd9`,
Foundation/Lake sources byte-identical to `cd8487526ee0ac60e77533ac01219138a964fdd0`)
with `-DwarningAsError=true`.

Scope disclosure: every theorem below states the exact hypotheses it consumes.
  - Section 1 proves the conditional weak-gradient rigid-soliton acceleration formula
    for `E_pot = s E_2 + E_4 + s^2 E_0` with living inertia `M_y = 2 E_2 / (3 s)`,
    strict repulsion on a cooled anti-bowl (`g < 0`), attraction on a warmed bowl (`g > 0`),
    exact dipole reversal, strict living-inertia anti-bowl/bowl magnitude asymmetry and
    paired difference-in-differences bias cancellation. It does not claim exact WEP for
    finite-size knots with unscaled quartic `E_4`.
  - Section 2 proves continuous translation momentum conservation conditional on exact
    action-reaction symmetry (`HasDerivAt P_sky F t` and `HasDerivAt P_K (-F) t`),
    explicit momentum non-conservation when `K` is externally clamped (`P_K ≡ 0`),
    positive-denominator closure-gain algebra, and exact work-energy conservation
    `d/dt (H - W_drive) = 0` for time-dependent traveling drives. Discrete periodic lattice
    simulations test approximate spectral closure alongside spatial refinement.
  - Section 3 proves the exact algebraic First-Law Clausius rearrangement
    `Σ_med + β_H ΔE = (β_C - β_H)(-Q_C)`, steady-state equivalence, nonnegative mean
    entropy production from nonnegative conductance (for both cooling and heating),
    the Carnot reversible refrigeration-work benchmark `T_H Σ_flow = (T_H/T_C - 1) J_Q`,
    quadratic scaling in fractional bias `δ = (β_C - β_H) / β_H`, strict invariance of
    the transport-normalized leverage `L` under arbitrary common sweep-to-seconds unit
    rescaling `τ > 0`, and strict amplification of living `CliffordCLR` feedback over
    non-living feed-forward response.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.Core.SurfingThermodynamics

open Real

/-! ## 1. Free-Body Rigid-Soliton Weak-Gradient Acceleration & Living-Inertia Isolation -/

/-- Rigid isotropic 3D `S³` soliton weak-gradient acceleration on living stiffness `s`
with gradient `g = ∂_y s`, bond energy `E2`, mass energy `E0`, and living inertia
`M_y(s) = 2 E2 / (3 s)`: `a = F_y / M_y = -(E2 + 2 s E0) g / (2 E2 / (3 s))`. -/
noncomputable def rigidSolitonAccelLiv (E2 E0 s g : ℝ) : ℝ :=
  (-(E2 + 2 * s * E0) * g) / ((2 * E2) / (3 * s))

/-- Matched constant-inertia (`M_y = 2 E2 / 3`) weak-gradient acceleration baseline. -/
noncomputable def rigidSolitonAccelFrz (E2 E0 s g : ℝ) : ℝ :=
  (-(E2 + 2 * s * E0) * g) / ((2 * E2) / 3)

/-- Exact closed form of living-inertia rigid-soliton acceleration:
`a_liv(s, g) = -(3/2) * s * (1 + 2 s E0 / E2) * g`. -/
theorem rigid_soliton_weak_gradient_accel (E2 E0 s g : ℝ) (hE2 : E2 ≠ 0) (hs : s ≠ 0) :
    rigidSolitonAccelLiv E2 E0 s g = -(3 / 2 : ℝ) * s * (1 + 2 * s * E0 / E2) * g := by
  unfold rigidSolitonAccelLiv
  field_simp [hE2, hs]

/-- At `s = 1`, living-inertia and constant-inertia weak-gradient accelerations coincide
at `-(3/2) * (1 + 2 E0 / E2) * g`. -/
theorem rigid_soliton_unit_s_formula (E2 E0 g : ℝ) (hE2 : E2 ≠ 0) :
    rigidSolitonAccelLiv E2 E0 1 g = -(3 / 2 : ℝ) * (1 + 2 * E0 / E2) * g := by
  rw [rigid_soliton_weak_gradient_accel E2 E0 1 g hE2 one_ne_zero]
  ring

/-- Repulsive anti-bowl push: when stiffness is higher behind the knot (`g = ∂_y s < 0`)
at positive stiffness `s > 0`, the rigid-soliton acceleration is strictly positive (`a > 0`). -/
theorem repulsive_antibowl_push_strictly_positive
    (E2 E0 s g : ℝ) (hE2 : 0 < E2) (hE0 : 0 ≤ E0) (hs : 0 < s) (hg : g < 0) :
    0 < rigidSolitonAccelLiv E2 E0 s g := by
  rw [rigid_soliton_weak_gradient_accel E2 E0 s g hE2.ne' hs.ne']
  have h1 : 0 < 1 + 2 * s * E0 / E2 := by
    have : 0 ≤ 2 * s * E0 / E2 := div_nonneg (mul_nonneg (mul_nonneg (by norm_num) hs.le) hE0) hE2.le
    linarith
  have h2 : 0 < (3 / 2 : ℝ) * s * (1 + 2 * s * E0 / E2) := by positivity
  nlinarith

/-- Attractive bowl pull: when stiffness rises away from the center (`g = ∂_y s > 0`)
at positive stiffness `s > 0`, the rigid-soliton acceleration is strictly negative (`a < 0`). -/
theorem attractive_bowl_pull_strictly_negative
    (E2 E0 s g : ℝ) (hE2 : 0 < E2) (hE0 : 0 ≤ E0) (hs : 0 < s) (hg : 0 < g) :
    rigidSolitonAccelLiv E2 E0 s g < 0 := by
  rw [rigid_soliton_weak_gradient_accel E2 E0 s g hE2.ne' hs.ne']
  have h1 : 0 < 1 + 2 * s * E0 / E2 := by
    have : 0 ≤ 2 * s * E0 / E2 := div_nonneg (mul_nonneg (mul_nonneg (by norm_num) hs.le) hE0) hE2.le
    linarith
  have h2 : 0 < (3 / 2 : ℝ) * s * (1 + 2 * s * E0 / E2) := by positivity
  nlinarith

/-- Exact dipole reversal antisymmetry: flipping `g -> -g` negates acceleration identically. -/
theorem dipole_reversal_exact_antisymmetry (E2 E0 s g : ℝ) :
    rigidSolitonAccelLiv E2 E0 s (-g) = -rigidSolitonAccelLiv E2 E0 s g := by
  unfold rigidSolitonAccelLiv
  ring

/-- Living-inertia anti-bowl vs bowl magnitude gap strictly exceeds the constant-inertia gap:
for equal-magnitude opposing gradients (`g0 > 0`) at `s_anti = 1 + ε` vs `s_bowl = 1 - ε`
(`0 < ε < 1`), the paired difference-in-differences of acceleration magnitudes is strictly positive. -/
theorem living_inertia_did_strictly_positive
    (E2 E0 eps g0 : ℝ) (hE2 : 0 < E2) (hE0 : 0 ≤ E0) (heps0 : 0 < eps) (heps1 : eps < 1)
    (hg0 : 0 < g0) :
    let aLivAnti := rigidSolitonAccelLiv E2 E0 (1 + eps) (-g0)
    let aLivBowl := -rigidSolitonAccelLiv E2 E0 (1 - eps) g0
    let aFrzAnti := rigidSolitonAccelFrz E2 E0 (1 + eps) (-g0)
    let aFrzBowl := -rigidSolitonAccelFrz E2 E0 (1 - eps) g0
    0 < (aLivAnti - aLivBowl) - (aFrzAnti - aFrzBowl) := by
  dsimp only
  have hs1 : (1 + eps) ≠ 0 := by linarith
  have hs2 : (1 - eps) ≠ 0 := by linarith
  unfold rigidSolitonAccelLiv rigidSolitonAccelFrz
  have hident :
      (-(E2 + 2 * (1 + eps) * E0) * -g0 / (2 * E2 / (3 * (1 + eps))) -
       -(-(E2 + 2 * (1 - eps) * E0) * g0 / (2 * E2 / (3 * (1 - eps))))) -
      (-(E2 + 2 * (1 + eps) * E0) * -g0 / (2 * E2 / 3) -
       -(-(E2 + 2 * (1 - eps) * E0) * g0 / (2 * E2 / 3))) =
      (3 * eps * g0 * (E2 + 2 * E0)) / E2 := by
    field_simp [hE2.ne', hs1, hs2]
    ring
  rw [hident]
  have hnum : 0 < 3 * eps * g0 * (E2 + 2 * E0) := by
    have : 0 < E2 + 2 * E0 := by linarith
    positivity
  exact div_pos hnum hE2

/-- Paired difference-in-differences identically eliminates any inertia-independent additive bias `Δ0`. -/
theorem paired_did_eliminates_additive_bias (A_liv B_liv A_frz B_frz Δ0 : ℝ) :
    ((A_liv + Δ0) - B_liv) - ((A_frz + Δ0) - B_frz) = (A_liv - B_liv) - (A_frz - B_frz) := by
  ring

/-! ## 2. Continuous Translation Momentum Conservation & External-Drive Work Balance -/

/-- Conditional continuous Noether momentum conservation: whenever a smooth closed coupled
system `(q, p, K, Π)` obeys exact action-reaction (`dP_sky/dt = F` and `dP_K/dt = -F`),
total momentum `P_sky + P_K` has zero time derivative. -/
theorem continuous_translation_momentum_conserved
    (P_sky P_K : ℝ → ℝ) (t F : ℝ)
    (hSky : HasDerivAt P_sky F t) (hK : HasDerivAt P_K (-F) t) :
    HasDerivAt (fun τ => P_sky τ + P_K τ) 0 t := by
  simpa [add_neg_cancel] using hSky.fun_add hK

/-- Externally supported (frozen-`K`) non-conservation: if `P_K ≡ 0` while the soliton gains
nonzero momentum `ΔP_sky ≠ 0`, total measured momentum changes by `ΔP_sky ≠ 0` (the missing
impulse belongs to the external support). -/
theorem frozen_background_nonconservation (P_sky0 P_skyt : ℝ) (hne : P_skyt ≠ P_sky0) :
    (P_skyt + (0 : ℝ)) - (P_sky0 + (0 : ℝ)) ≠ 0 := by
  simpa [sub_ne_zero] using hne

/-- Positive-denominator spectral closure gain equivalence: for transferred momentum `|P_sky| > 0`
and nonzero residual `|P_tot| > 0`, closure gain `|P_sky| / |P_tot| > G` iff `|P_tot| < |P_sky| / G`. -/
theorem spectral_closure_gain_iff
    (P_sky P_tot G : ℝ) (hG : 0 < G) (hTot : 0 < |P_tot|) :
    G < |P_sky| / |P_tot| ↔ |P_tot| < |P_sky| / G := by
  rw [lt_div_iff₀ hTot, lt_div_iff₀ hG, mul_comm]

/-- Exact traveling-wave work-energy identity: when a prescribed time-dependent metric
supplies instantaneous external drive power `P_drive` (`dH/dt = P_drive` and `dW_drive/dt = P_drive`),
the work-adjusted energy residual `H(t) - W_drive(t)` has zero time derivative. -/
theorem traveling_wave_work_energy_balance
    (H W_drive : ℝ → ℝ) (t P_drive : ℝ)
    (hH : HasDerivAt H P_drive t) (hW : HasDerivAt W_drive P_drive t) :
    HasDerivAt (fun τ => H τ - W_drive τ) 0 t := by
  simpa [sub_self] using hH.fun_sub hW

/-! ## 3. Exact Two-Reservoir Stochastic Thermodynamics & Transport-Normalized Leverage -/

/-- Exact microscopic First-Law Clausius rearrangement (unconditional algebraic identity):
given `ΔE = Q_C + Q_H` and medium entropy production `Σ_med = -β_C * Q_C - β_H * Q_H`,
adding the ambient-bath boundary energy term `β_H * ΔE` yields the exact bulk-drift-free
Clausius flow `(β_C - β_H) * (-Q_C)`. -/
theorem two_reservoir_clausius_rearrangement
    (β_C β_H Q_C Q_H ΔE : ℝ) (hFL : ΔE = Q_C + Q_H) :
    (-β_C * Q_C - β_H * Q_H) + β_H * ΔE = (β_C - β_H) * (-Q_C) := by
  rw [hFL]
  ring

/-- Steady-state Clausius identity: when mean energy change vanishes (`ΔE = 0`),
`Q_H = -Q_C` and medium entropy production equals `(β_C - β_H) * (-Q_C)`. -/
theorem steady_state_clausius_identity
    (β_C β_H Q_C Q_H : ℝ) (hSS : Q_C + Q_H = 0) :
    Q_H = -Q_C ∧ (-β_C * Q_C - β_H * Q_H) = (β_C - β_H) * (-Q_C) := by
  constructor
  · linarith
  · have hQH : Q_H = -Q_C := by linarith
    rw [hQH]
    ring

/-- Mean Second-Law nonnegativity under nonnegative conductance `J_Q = κ * (β_C - β_H)` (`κ ≥ 0`):
mean entropy production `Σ_flow = (β_C - β_H) * J_Q = κ * (β_C - β_H)^2 ≥ 0`, and strictly positive
for BOTH cooling (`β_C > β_H`) and heating (`β_C < β_H`) whenever `κ > 0`. -/
theorem second_law_mean_nonneg_from_conductance (β_C β_H κ : ℝ) (hκ : 0 ≤ κ) :
    0 ≤ (β_C - β_H) * (κ * (β_C - β_H)) := by
  have h : (β_C - β_H) * (κ * (β_C - β_H)) = κ * (β_C - β_H) ^ 2 := by ring
  rw [h]
  exact mul_nonneg hκ (sq_nonneg _)

/-- Strict Second-Law positivity for either cooling (`β_C > β_H`) or heating (`β_C < β_H`)
when mean thermal conductance is strictly positive (`κ > 0`). -/
theorem second_law_strict_pos_both_polarities
    (β_C β_H κ : ℝ) (hκ : 0 < κ) (hne : β_C ≠ β_H) :
    0 < (β_C - β_H) * (κ * (β_C - β_H)) := by
  have h : (β_C - β_H) * (κ * (β_C - β_H)) = κ * (β_C - β_H) ^ 2 := by ring
  rw [h]
  have hdiff : β_C - β_H ≠ 0 := sub_ne_zero.mpr hne
  exact mul_pos hκ (sq_pos_of_ne_zero hdiff)

/-- Carnot reversible refrigeration-work benchmark: for `0 < T_C < T_H` with
`β_C = 1 / T_C` and `β_H = 1 / T_H`, `T_H * ((β_C - β_H) * J_Q) = (T_H / T_C - 1) * J_Q`. -/
theorem reversible_refrigeration_work_carnot_form
    (T_C T_H J_Q : ℝ) (hTC : T_C ≠ 0) (hTH : T_H ≠ 0) :
    T_H * (((1 / T_C) - (1 / T_H)) * J_Q) = (T_H / T_C - 1) * J_Q := by
  field_simp [hTC, hTH]

/-- Fractional bias `δ = (β_C - β_H) / β_H` (`β_C = β_H * (1 + δ)`, distinct from absolute `Δβ = β_H * δ`):
under linear conductance `J_Q(δ) = κ_rel * δ`, doubling `δ` doubles `J_Q` and quadruples the
reversible refrigeration-work benchmark `P_rev(δ) = (1 / β_H) * ((β_H * δ) * J_Q(δ)) = δ * J_Q(δ)`. -/
theorem fractional_bias_linear_current_quadratic_benchmark
    (β_H κ_rel δ : ℝ) (hβH : β_H ≠ 0) :
    let J := fun d => κ_rel * d
    let P_rev := fun d => (1 / β_H) * ((β_H * d) * J d)
    J (2 * δ) = 2 * J δ ∧ P_rev (2 * δ) = 4 * P_rev δ := by
  dsimp only
  constructor
  · ring
  · field_simp [hβH]
    ring

/-- Strict time-scale invariance of the transport-normalized dimensionless leverage
`L(G, δ, J_ness, J_unif) = (G / δ)^2 / (J_ness / J_unif)`: any positive common conversion
factor `τ > 0` from update cycles to physical seconds cancels identically, and the near-vs-far
ratio factorizes cleanly for positive denominators. -/
theorem transport_normalized_leverage_time_scale_invariant
    (G_n δ_n Jn_ness Jn_unif τ_n G_f δ_f Jf_ness Jf_unif τ_f : ℝ)
    (hδn : δ_n ≠ 0) (hδf : δ_f ≠ 0)
    (hJnn : Jn_ness ≠ 0) (hJnu : Jn_unif ≠ 0) (hτn : τ_n ≠ 0)
    (hJfn : Jf_ness ≠ 0) (hJfu : Jf_unif ≠ 0) (hτf : τ_f ≠ 0)
    (hGf : G_f ≠ 0) :
    let L := fun G δ jn ju => (G / δ) ^ 2 / (jn / ju)
    L G_n δ_n (Jn_ness / τ_n) (Jn_unif / τ_n) = L G_n δ_n Jn_ness Jn_unif ∧
    L G_f δ_f (Jf_ness / τ_f) (Jf_unif / τ_f) = L G_f δ_f Jf_ness Jf_unif ∧
    L G_n δ_n Jn_ness Jn_unif / L G_f δ_f Jf_ness Jf_unif =
      ((G_n / δ_n) / (G_f / δ_f)) ^ 2 * ((Jf_ness / Jf_unif) / (Jn_ness / Jn_unif)) := by
  dsimp only
  refine ⟨?_, ?_, ?_⟩
  · field_simp [hδn, hJnn, hJnu, hτn]
  · field_simp [hδf, hJfn, hJfu, hτf]
  · field_simp [hδn, hδf, hJnn, hJnu, hJfn, hJfu, hGf]

/-- Living `CliffordCLR` feedback vs non-living feed-forward amplification:
given linearized living response `Fp * ΔK_live = Δc0 + χ0 * ΔK_live` and feed-forward control
`Fp * ΔK_ff = Δc0` with `0 < χ0 < Fp` and `Δc0 > 0`, living feedback strictly exceeds feed-forward
by `ΔK_live / ΔK_ff = Fp / (Fp - χ0) > 1`. -/
theorem living_clr_feedback_amplification_exceeds_feedforward
    (Fp χ0 Δc0 ΔK_live ΔK_ff : ℝ)
    (hχ0 : 0 < χ0) (hsub : χ0 < Fp) (hΔc0 : 0 < Δc0)
    (hLive : Fp * ΔK_live = Δc0 + χ0 * ΔK_live)
    (hFF : Fp * ΔK_ff = Δc0) :
    ΔK_live / ΔK_ff = Fp / (Fp - χ0) ∧ 1 < ΔK_live / ΔK_ff := by
  have hFp : 0 < Fp := lt_trans hχ0 hsub
  have hden : 0 < Fp - χ0 := sub_pos.mpr hsub
  have hKff : ΔK_ff = Δc0 / Fp := by
    have := congrArg (· / Fp) hFF
    simpa [mul_div_cancel_left₀ _ hFp.ne'] using this
  have hKlive : ΔK_live = Δc0 / (Fp - χ0) := by
    have h1 : (Fp - χ0) * ΔK_live = Δc0 := by linarith
    have := congrArg (· / (Fp - χ0)) h1
    simpa [mul_div_cancel_left₀ _ hden.ne'] using this
  have hratio : ΔK_live / ΔK_ff = Fp / (Fp - χ0) := by
    rw [hKlive, hKff]
    field_simp [hFp.ne', hden.ne', hΔc0.ne']
  constructor
  · exact hratio
  · rw [hratio, one_lt_div hden]
    linarith

#print axioms rigid_soliton_weak_gradient_accel
#print axioms rigid_soliton_unit_s_formula
#print axioms repulsive_antibowl_push_strictly_positive
#print axioms attractive_bowl_pull_strictly_negative
#print axioms dipole_reversal_exact_antisymmetry
#print axioms living_inertia_did_strictly_positive
#print axioms paired_did_eliminates_additive_bias
#print axioms continuous_translation_momentum_conserved
#print axioms frozen_background_nonconservation
#print axioms spectral_closure_gain_iff
#print axioms traveling_wave_work_energy_balance
#print axioms two_reservoir_clausius_rearrangement
#print axioms steady_state_clausius_identity
#print axioms second_law_mean_nonneg_from_conductance
#print axioms second_law_strict_pos_both_polarities
#print axioms reversible_refrigeration_work_carnot_form
#print axioms fractional_bias_linear_current_quadratic_benchmark
#print axioms transport_normalized_leverage_time_scale_invariant
#print axioms living_clr_feedback_amplification_exceeds_feedforward


/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_repulsive_antibowl_push_strictly_positive : NodeMeta :=
  { decl := ``repulsive_antibowl_push_strictly_positive,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: rigid-soliton weak-gradient acceleration on living stiffness hill; SCOPE: CB-011 free-body repulsive surfing", "PROVENANCE: lock-introduced (CB-011, sha256=f7a465daa59c2cb2)"],
    title := "CB-011 [lock-introduced] — Cooled living anti-bowl exerts strictly positive outward soliton push",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/SurfingThermodynamics.lean" }

def node_dipole_reversal_exact_antisymmetry : NodeMeta :=
  { decl := ``dipole_reversal_exact_antisymmetry,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: noiseless symmetric dipole background; SCOPE: idealized benchmark vs noisy CB-011 H1c", "PROVENANCE: lock-introduced (CB-011, sha256=f7a465daa59c2cb2)"],
    title := "CB-011 [lock-introduced] — Exact antisymmetry of ideal dipole-polarity reversal",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/SurfingThermodynamics.lean" }

def node_continuous_translation_momentum_conserved : NodeMeta :=
  { decl := ``continuous_translation_momentum_conserved,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: conditional two-sector balance assuming equal-and-opposite momentum derivatives dP_sky + dP_K = 0; SCOPE: conditional algebraic total-momentum balance", "PROVENANCE: lock-introduced (CB-011, sha256=f7a465daa59c2cb2)"],
    title := "CB-011 [lock-introduced] — Conditional total momentum conservation under assumed equal-and-opposite sector derivatives",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/SurfingThermodynamics.lean" }

def node_frozen_background_nonconservation : NodeMeta :=
  { decl := ``frozen_background_nonconservation,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: static K background (dP_K = 0) with assumed nonzero soliton momentum change; SCOPE: algebraic non-conservation when background recoil vanishes", "PROVENANCE: lock-introduced (CB-011, sha256=f7a465daa59c2cb2)"],
    title := "CB-011 [lock-introduced] — Frozen-K background (dP_K = 0) fails momentum balance whenever soliton momentum changes",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/SurfingThermodynamics.lean" }

def node_two_reservoir_clausius_rearrangement : NodeMeta :=
  { decl := ``two_reservoir_clausius_rearrangement,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: fixed-background W_K=0 two-reservoir Gibbs calorimetry (Stage 3B); SCOPE: algebraic First/Clausius identity", "PROVENANCE: lock-introduced (CB-011, sha256=f7a465daa59c2cb2)"],
    title := "CB-011 [lock-introduced] — Exact finite-horizon two-reservoir Clausius rearrangement identity",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/SurfingThermodynamics.lean" }

def node_second_law_strict_pos_both_polarities : NodeMeta :=
  { decl := ``second_law_strict_pos_both_polarities,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: positive-conductance two-reservoir exchange (Stage 3B frozen-K background); SCOPE: conditional mean positivity", "PROVENANCE: lock-introduced (CB-011, sha256=f7a465daa59c2cb2)"],
    title := "CB-011 [lock-introduced] — Strict Second-Law entropy production on both cooling and heating polarities",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/SurfingThermodynamics.lean" }

def node_transport_normalized_leverage_time_scale_invariant : NodeMeta :=
  { decl := ``transport_normalized_leverage_time_scale_invariant,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: squared response normalized by relative heat current (not energy gain > 1); SCOPE: CB-011 Stage 3B leverage metric", "PROVENANCE: lock-introduced (CB-011, sha256=f7a465daa59c2cb2)"],
    title := "CB-011 [lock-introduced] — Time-scale invariance of transport-normalized thermal leverage L_X",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/SurfingThermodynamics.lean" }

def node_living_clr_feedback_amplification_exceeds_feedforward : NodeMeta :=
  { decl := ``living_clr_feedback_amplification_exceeds_feedforward,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: linearized stable positive living feedback 0 < g < 1 giving 1/(1-g) > 1; SCOPE: qualitative strict amplification over clamped feed-forward", "PROVENANCE: lock-introduced (CB-011, sha256=f7a465daa59c2cb2)"],
    title := "CB-011 [lock-introduced] — Linearized positive living CLR feedback (0 < g < 1) strictly exceeds clamped feed-forward response",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/SurfingThermodynamics.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.Core.SurfingThermodynamics
