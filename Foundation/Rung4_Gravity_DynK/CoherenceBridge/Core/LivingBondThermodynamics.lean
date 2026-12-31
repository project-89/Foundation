/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4.CoherenceBridge.Core.LivingBondThermodynamics`
- Milestone: `CB-012B` (Finite-temperature multi-reservoir living-bond thermodynamics, Carnot COP ceiling, and zero free work)
- Track / Clearinghouse Tier: `Core` (Coherence Bridge Rung-4 trunk module)
- Source Provenance: `experiments/coherence_bridge/LivingBondThermodynamics.lean` (sha256 `e6e87c2afd25b98ec68f44c005b632dccff9c1e33bb7b2040e48993b64906337`)
- Verification: `0 sorry`, standard Lean axioms `[propext, Classical.choice, Quot.sound]` only
-/
/-
CB-012B Formal Companion (v2.0.0): Finite-Temperature Multi-Reservoir Living-Bond Thermodynamics

Machine-checked in Lean 4 (zero `sorryAx`, standard axioms `[propext, Classical.choice, Quot.sound]`
only) against the pinned `foundation` Rung 4 workspace (`-DwarningAsError=true`).

Scope disclosure: every theorem below states the exact mathematical premises it consumes.
  - Section 1 proves the exact two-reservoir joint `(q, K)` First-Law Clausius rearrangement
    (separating spin heat `Q^(q)` and living-bond heat `Q^(K)` while lifting CB-011 Stage 3B's
    `W_K ≡ 0` constraint), conditional steady-state Second-Law nonnegativity/positivity explicitly
    tied to `Σ_flow = (β_c - β_h) * (-(Q_c_q + Q_c_K))` under linear conductance, exact equilibrium
    null at `β_c = β_h`, and discrete path-space Kullback–Leibler nonnegativity (`D_KL ≥ 0`,
    anchoring microscopic LDB entropy production `⟨Σ_tot⟩ = ΔS_sys + ⟨Σ_med⟩ = D_KL(P ‖ P̃) ≥ 0`).
  - Section 2 proves the continuous/cyclic active-cloak refrigeration work bound
    `P_cloak ≥ Q_c * (T_h / T_c - 1)`, Carnot COP ceiling `COP ≤ T_c / (T_h - T_c)`, and the exact
    equivalence `COP_Carnot > 1 ↔ T_h < 2 T_c`.
  - Section 3 proves the net knot-surfing work bound subtracting maintenance input
    `W_load - W_maint ≤ Q_h * (1 - T_c / T_h)`, its reduction to `W_load / Q_h ≤ 1 - T_c / T_h`
    when `W_maint = 0`, and its exact `Finset` multi-bath generalization
    `W_load - W_maint ≤ ∑ i ∈ I, Q_i * (1 - T_c / T_i)`.
  - Section 4 proves BOTH exact cyclic refrigerate-then-surf closure (`W_load ≤ W_maint`, strict
    under positive dissipation) AND the exact finite-sample endpoint-corrected algebraic closure
    identity verified in `thermo_study.py`.
  - Section 5 proves the algebraic `CliffordCLR` factorization `η ((c - g) R - 2 K / r) =
    (η R) ((c - g) - 2 K / (r R))` and conditional positive mobility `η R > 0` (noting that the
    integral definition `U_CLR'(K) = K / (3 R_SU2(K))` and Bessel positivity `R_SU2(K) > 0` are
    analytic inputs outside this algebraic module).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.Core.LivingBondThermodynamics

open Real Finset

/-! ## 1. Joint `(q, K)` Multi-Reservoir First Law, Clausius Rearrangement & Microscopic KL Second Law -/

/-- Exact joint `(q, K)` two-reservoir Clausius rearrangement separating spin and bond heat channels:
given `ΔH = (Q_c_q + Q_c_K) + (Q_h_q + Q_h_K) + W_ext` and medium entropy production
`Σ_med = -β_c * (Q_c_q + Q_c_K) - β_h * (Q_h_q + Q_h_K)`, adding the hot-bath energy residual
`β_h * (ΔH - W_ext)` yields the exact bulk-drift-free Clausius flow `(β_c - β_h) * (-(Q_c_q + Q_c_K))`. -/
theorem joint_two_reservoir_clausius
    (β_c β_h Q_c_q Q_c_K Q_h_q Q_h_K W_ext ΔH : ℝ)
    (hFL : ΔH = (Q_c_q + Q_c_K) + (Q_h_q + Q_h_K) + W_ext) :
    (-β_c * (Q_c_q + Q_c_K) - β_h * (Q_h_q + Q_h_K)) + β_h * (ΔH - W_ext) =
      (β_c - β_h) * (-(Q_c_q + Q_c_K)) := by
  rw [hFL]
  ring

/-- Conditional steady-state joint NESS Second-Law nonnegativity explicitly tied to cold-bath
heat flow `-(Q_c_q + Q_c_K)` and `Σ_flow = (β_c - β_h) * (-(Q_c_q + Q_c_K))` under nonnegative
spin and living-bond conductances `κ_q ≥ 0, κ_K ≥ 0`. -/
theorem joint_ness_second_law_nonneg
    (β_c β_h Q_c_q Q_c_K κ_q κ_K Sig_flow : ℝ)
    (hκq : 0 ≤ κ_q) (hκK : 0 ≤ κ_K)
    (hJQ : -(Q_c_q + Q_c_K) = (κ_q + κ_K) * (β_c - β_h))
    (hSig : Sig_flow = (β_c - β_h) * (-(Q_c_q + Q_c_K))) :
    0 ≤ Sig_flow := by
  rw [hSig, hJQ]
  have h : (β_c - β_h) * ((κ_q + κ_K) * (β_c - β_h)) = (κ_q + κ_K) * (β_c - β_h) ^ 2 := by ring
  rw [h]
  exact mul_nonneg (add_nonneg hκq hκK) (sq_nonneg _)

/-- Conditional strict positivity of stationary joint NESS Clausius flow whenever total conductance
is strictly positive (`κ_q + κ_K > 0`) and reservoir temperatures differ (`β_c ≠ β_h`). -/
theorem joint_ness_second_law_strict_pos
    (β_c β_h Q_c_q Q_c_K κ_q κ_K Sig_flow : ℝ)
    (hκ : 0 < κ_q + κ_K) (hne : β_c ≠ β_h)
    (hJQ : -(Q_c_q + Q_c_K) = (κ_q + κ_K) * (β_c - β_h))
    (hSig : Sig_flow = (β_c - β_h) * (-(Q_c_q + Q_c_K))) :
    0 < Sig_flow := by
  rw [hSig, hJQ]
  have h : (β_c - β_h) * ((κ_q + κ_K) * (β_c - β_h)) = (κ_q + κ_K) * (β_c - β_h) ^ 2 := by ring
  rw [h]
  exact mul_pos hκ (sq_pos_of_ne_zero (sub_ne_zero.mpr hne))

/-- Exact equilibrium null: when `β_c = β_h`, stationary `ΔH = 0`, and `W_ext = 0`,
medium entropy production vanishes identically. -/
theorem equilibrium_zero_entropy_production
    (β Q_c Q_h : ℝ) (hSS : Q_c + Q_h = 0) :
    -β * Q_c - β * Q_h = 0 := by
  have h1 : -β * Q_c - β * Q_h = -β * (Q_c + Q_h) := by ring
  rw [h1, hSS, mul_zero]

/-- Discrete path-space Kullback–Leibler divergence nonnegativity (Gibbs inequality):
for any finite path set `Γ` with positive forward/reverse path probabilities `P, P̃` summing to `1`,
`D_KL(P ‖ P̃) = ∑ γ ∈ Γ, P γ * log (P γ / P̃ γ) ≥ 0`. Under local detailed balance
`log(P(γ)/P̃(γ̃)) = Δs_sys(γ) + Σ_med(γ)`, this directly proves `⟨Σ_tot⟩ = ΔS_sys + ⟨Σ_med⟩ ≥ 0`. -/
theorem path_kl_divergence_nonneg
    {ι : Type*} (Γ : Finset ι) (P P_rev : ι → ℝ)
    (hP : ∀ γ ∈ Γ, 0 < P γ) (hPr : ∀ γ ∈ Γ, 0 < P_rev γ)
    (hsumP : ∑ γ ∈ Γ, P γ = 1) (hsumPr : ∑ γ ∈ Γ, P_rev γ = 1) :
    0 ≤ ∑ γ ∈ Γ, P γ * Real.log (P γ / P_rev γ) := by
  have hpt : ∀ γ ∈ Γ, P γ - P_rev γ ≤ P γ * Real.log (P γ / P_rev γ) := by
    intro γ hγ
    have hp : 0 < P γ := hP γ hγ
    have hq : 0 < P_rev γ := hPr γ hγ
    have hrat : 0 < P_rev γ / P γ := div_pos hq hp
    have hlog := Real.log_le_sub_one_of_pos hrat
    have hinv : Real.log (P γ / P_rev γ) = -Real.log (P_rev γ / P γ) := by
      rw [Real.log_div hp.ne' hq.ne', Real.log_div hq.ne' hp.ne']
      ring
    rw [hinv]
    have hmul : P γ * Real.log (P_rev γ / P γ) ≤ P γ * (P_rev γ / P γ - 1) :=
      mul_le_mul_of_nonneg_left hlog hp.le
    have hsimp : P γ * (P_rev γ / P γ - 1) = P_rev γ - P γ := by
      field_simp [hp.ne']
    linarith
  have hsum := Finset.sum_le_sum hpt
  rw [Finset.sum_sub_distrib, hsumP, hsumPr, sub_self] at hsum
  exact hsum

/-! ## 2. Active-Cloak Refrigeration Power Bound & `COP > 1` Criterion -/

/-- Exact refrigeration dissipation identity: given `T_c > 0`, `T_h > 0`, cyclic/stationary
First Law `Q_c + Q_h + P_cloak = 0` (heat positive into system, `P_cloak` work input), and
`Σ = -Q_c / T_c - Q_h / T_h`, we have `P_cloak - Q_c * (T_h / T_c - 1) = T_h * Σ`. -/
theorem cloak_refrigeration_dissipation_identity
    (T_c T_h Q_c Q_h P_cloak : ℝ) (hTc : T_c ≠ 0) (hTh : T_h ≠ 0)
    (hFL : Q_c + Q_h + P_cloak = 0) :
    P_cloak - Q_c * (T_h / T_c - 1) = T_h * (-Q_c / T_c - Q_h / T_h) := by
  have hQh : Q_h = -(Q_c + P_cloak) := by linarith
  rw [hQh]
  field_simp [hTc, hTh]
  ring

/-- Active-cloak refrigeration power lower bound: under the Second Law (`Σ ≥ 0`),
`P_cloak ≥ Q_c * (T_h / T_c - 1)`. -/
theorem cloak_refrigeration_power_bound
    (T_c T_h Q_c Q_h P_cloak : ℝ) (hTc : 0 < T_c) (hTh : 0 < T_h)
    (hFL : Q_c + Q_h + P_cloak = 0)
    (hSL : 0 ≤ -Q_c / T_c - Q_h / T_h) :
    Q_c * (T_h / T_c - 1) ≤ P_cloak := by
  have hid := cloak_refrigeration_dissipation_identity T_c T_h Q_c Q_h P_cloak hTc.ne' hTh.ne' hFL
  have hpos : 0 ≤ T_h * (-Q_c / T_c - Q_h / T_h) := mul_nonneg hTh.le hSL
  linarith

/-- Carnot refrigerator COP ceiling: for `0 < T_c < T_h` and positive work input `P_cloak > 0`,
`Q_c / P_cloak ≤ T_c / (T_h - T_c)`. -/
theorem cloak_cop_carnot_bound
    (T_c T_h Q_c Q_h P_cloak : ℝ) (hTc : 0 < T_c) (hThc : T_c < T_h) (hP : 0 < P_cloak)
    (hFL : Q_c + Q_h + P_cloak = 0)
    (hSL : 0 ≤ -Q_c / T_c - Q_h / T_h) :
    Q_c / P_cloak ≤ T_c / (T_h - T_c) := by
  have hTh : 0 < T_h := lt_trans hTc hThc
  have hdiff : 0 < T_h - T_c := sub_pos.mpr hThc
  have hpow := cloak_refrigeration_power_bound T_c T_h Q_c Q_h P_cloak hTc hTh hFL hSL
  have hmul : Q_c * (T_h - T_c) ≤ P_cloak * T_c := by
    have h1 : Q_c * (T_h / T_c - 1) = Q_c * (T_h - T_c) / T_c := by
      field_simp [hTc.ne']
    rw [h1, div_le_iff₀ hTc] at hpow
    exact hpow
  rw [div_le_div_iff₀ hP hdiff]
  linarith

/-- Exact `COP > 1` Carnot ceiling window: for `0 < T_c < T_h`, the Carnot refrigerator limit
strictly exceeds `1` if and only if `T_h < 2 * T_c`. -/
theorem carnot_cop_gt_one_iff
    (T_c T_h : ℝ) (hThc : T_c < T_h) :
    1 < T_c / (T_h - T_c) ↔ T_h < 2 * T_c := by
  have hdiff : 0 < T_h - T_c := sub_pos.mpr hThc
  rw [one_lt_div hdiff]
  constructor <;> intro h <;> linarith

/-! ## 3. Net Knot-Surfing Work Bound (Two-Bath & Multi-Bath Generalization) -/

/-- Exact two-bath net surfing work dissipation identity: given `Q_c + Q_h + W_maint - W_load = 0`
and `Σ = -Q_c / T_c - Q_h / T_h`, we have `Q_h * (1 - T_c / T_h) - (W_load - W_maint) = T_c * Σ`. -/
theorem net_surfing_work_dissipation_identity
    (T_c T_h Q_c Q_h W_maint W_load : ℝ) (hTc : T_c ≠ 0) (hTh : T_h ≠ 0)
    (hFL : Q_c + Q_h + W_maint - W_load = 0) :
    Q_h * (1 - T_c / T_h) - (W_load - W_maint) = T_c * (-Q_c / T_c - Q_h / T_h) := by
  have hQc : Q_c = W_load - W_maint - Q_h := by linarith
  rw [hQc]
  field_simp [hTc, hTh]
  ring

/-- Two-bath net surfing work bound (subtracting maintenance input):
`W_load - W_maint ≤ Q_h * (1 - T_c / T_h)`. -/
theorem net_surfing_work_two_bath_bound
    (T_c T_h Q_c Q_h W_maint W_load : ℝ) (hTc : 0 < T_c) (hTh : 0 < T_h)
    (hFL : Q_c + Q_h + W_maint - W_load = 0)
    (hSL : 0 ≤ -Q_c / T_c - Q_h / T_h) :
    W_load - W_maint ≤ Q_h * (1 - T_c / T_h) := by
  have hid := net_surfing_work_dissipation_identity T_c T_h Q_c Q_h W_maint W_load hTc.ne' hTh.ne' hFL
  have hpos : 0 ≤ T_c * (-Q_c / T_c - Q_h / T_h) := mul_nonneg hTc.le hSL
  linarith

/-- Purely thermal natural-gradient reduction: when `W_maint = 0` and `Q_h > 0`,
`W_load / Q_h ≤ 1 - T_c / T_h`. -/
theorem purely_thermal_surfing_carnot_bound
    (T_c T_h Q_c Q_h W_load : ℝ) (hTc : 0 < T_c) (hTh : 0 < T_h) (hQh : 0 < Q_h)
    (hFL : Q_c + Q_h - W_load = 0)
    (hSL : 0 ≤ -Q_c / T_c - Q_h / T_h) :
    W_load / Q_h ≤ 1 - T_c / T_h := by
  have hFL' : Q_c + Q_h + 0 - W_load = 0 := by linarith
  have hb := net_surfing_work_two_bath_bound T_c T_h Q_c Q_h 0 W_load hTc hTh hFL' hSL
  rw [div_le_iff₀ hQh]
  linarith

/-- Multi-bath net surfing work dissipation identity over any finite family `I` of heat baths
`{T_i > 0}` alongside the reference cold bath `T_c > 0`:
`(∑ i ∈ I, Q_i * (1 - T_c / T_i)) - (W_load - W_maint) = T_c * (-Q_c / T_c - ∑ i ∈ I, Q_i / T_i)`. -/
theorem net_surfing_work_multibath_identity
    {ι : Type*} (I : Finset ι) (T_c : ℝ) (T Q : ι → ℝ) (Q_c W_maint W_load : ℝ)
    (hTc : T_c ≠ 0) (hTi : ∀ i ∈ I, T i ≠ 0)
    (hFL : Q_c + (∑ i ∈ I, Q i) + W_maint - W_load = 0) :
    (∑ i ∈ I, Q i * (1 - T_c / T i)) - (W_load - W_maint) =
      T_c * (-Q_c / T_c - ∑ i ∈ I, Q i / T i) := by
  have hW : W_load - W_maint = Q_c + ∑ i ∈ I, Q i := by linarith
  rw [hW]
  have hsum1 : ∑ i ∈ I, Q i * (1 - T_c / T i) = (∑ i ∈ I, Q i) - T_c * ∑ i ∈ I, Q i / T i := by
    have hpt : ∀ i ∈ I, Q i * (1 - T_c / T i) = Q i - T_c * (Q i / T i) := by
      intro i hi
      have hne := hTi i hi
      field_simp [hne]
    rw [Finset.sum_congr rfl hpt, Finset.sum_sub_distrib, ← Finset.mul_sum]
  rw [hsum1]
  have hQc : T_c * (-Q_c / T_c) = -Q_c := by field_simp [hTc]
  have hrhs : T_c * (-Q_c / T_c - ∑ i ∈ I, Q i / T i) = -Q_c - T_c * ∑ i ∈ I, Q i / T i := by
    rw [mul_sub, hQc]
  rw [hrhs]
  ring

/-- Multi-bath net surfing work bound:
`W_load - W_maint ≤ ∑ i ∈ I, Q_i * (1 - T_c / T_i)`. -/
theorem net_surfing_work_multibath_bound
    {ι : Type*} (I : Finset ι) (T_c : ℝ) (T Q : ι → ℝ) (Q_c W_maint W_load : ℝ)
    (hTc : 0 < T_c) (hTi : ∀ i ∈ I, 0 < T i)
    (hFL : Q_c + (∑ i ∈ I, Q i) + W_maint - W_load = 0)
    (hSL : 0 ≤ -Q_c / T_c - ∑ i ∈ I, Q i / T i) :
    W_load - W_maint ≤ ∑ i ∈ I, Q i * (1 - T_c / T i) := by
  have hTi_ne : ∀ i ∈ I, T i ≠ 0 := fun i hi => (hTi i hi).ne'
  have hid := net_surfing_work_multibath_identity I T_c T Q Q_c W_maint W_load hTc.ne' hTi_ne hFL
  have hpos : 0 ≤ T_c * (-Q_c / T_c - ∑ i ∈ I, Q i / T i) := mul_nonneg hTc.le hSL
  linarith

/-! ## 4. Combined Closed Refrigerate-Then-Surf Cycle Closure (Cyclic & Finite-Endpoint) -/

/-- Exact finite-endpoint combined refrigerate-then-surf closure identity:
given `Q_cR + Q_hR + W_maint = ΔH_R` and `Q_cS + Q_hS - W_load = ΔH_S` with scale factor `α`,
`(W_maint - ΔH_R) - (α * W_load + α * ΔH_S) = T_c * (Σ_med,R + α * Σ_med,S) + (1 - T_c / T_h) * (-Q_hR - α * Q_hS)`. -/
theorem refrigerate_then_surf_finite_endpoint_identity
    (T_c T_h Q_cR Q_hR Q_cS Q_hS W_maint W_load ΔH_R ΔH_S α : ℝ)
    (hTc : T_c ≠ 0) (hTh : T_h ≠ 0)
    (hFL_R : Q_cR + Q_hR + W_maint = ΔH_R)
    (hFL_S : Q_cS + Q_hS - W_load = ΔH_S) :
    (W_maint - ΔH_R) - (α * W_load + α * ΔH_S) =
      T_c * ((-Q_cR / T_c - Q_hR / T_h) + α * (-Q_cS / T_c - Q_hS / T_h)) +
      (1 - T_c / T_h) * (-Q_hR - α * Q_hS) := by
  have hQcR : Q_cR = ΔH_R - Q_hR - W_maint := by linarith
  have hQcS : Q_cS = ΔH_S + W_load - Q_hS := by linarith
  rw [hQcR, hQcS]
  field_simp [hTc, hTh]
  ring

/-- Exact cyclic combined refrigerate-then-surf closure identity (`ΔH_R = ΔH_S = 0, α = 1`). -/
theorem refrigerate_then_surf_closure_identity
    (T_c T_h Q_cR Q_hR Q_cS Q_hS W_maint W_load : ℝ) (hTc : T_c ≠ 0) (hTh : T_h ≠ 0)
    (hFL_R : Q_cR + Q_hR + W_maint = 0)
    (hFL_S : Q_cS + Q_hS - W_load = 0) :
    W_maint - W_load =
      T_c * ((-Q_cR / T_c - Q_hR / T_h) + (-Q_cS / T_c - Q_hS / T_h)) +
      (1 - T_c / T_h) * (-Q_hR - Q_hS) := by
  have h := refrigerate_then_surf_finite_endpoint_identity T_c T_h Q_cR Q_hR Q_cS Q_hS
    W_maint W_load 0 0 1 hTc hTh hFL_R hFL_S
  simpa using h

/-- Combined First + Second Law zero-net-free-work closure: for any closed cyclic refrigerate-then-surf
pair (`0 < T_c < T_h`) using at most the refrigerator's rejected heat (`Q_hS ≤ -Q_hR`),
`W_load ≤ W_maint`. -/
theorem refrigerate_then_surf_zero_free_work
    (T_c T_h Q_cR Q_hR Q_cS Q_hS W_maint W_load : ℝ) (hTc : 0 < T_c) (hThc : T_c < T_h)
    (hFL_R : Q_cR + Q_hR + W_maint = 0)
    (hFL_S : Q_cS + Q_hS - W_load = 0)
    (hSL_R : 0 ≤ -Q_cR / T_c - Q_hR / T_h)
    (hSL_S : 0 ≤ -Q_cS / T_c - Q_hS / T_h)
    (hBudget : Q_hS ≤ -Q_hR) :
    W_load ≤ W_maint := by
  have hTh : 0 < T_h := lt_trans hTc hThc
  have hid := refrigerate_then_surf_closure_identity T_c T_h Q_cR Q_hR Q_cS Q_hS W_maint W_load
    hTc.ne' hTh.ne' hFL_R hFL_S
  have h1 : 0 ≤ T_c * ((-Q_cR / T_c - Q_hR / T_h) + (-Q_cS / T_c - Q_hS / T_h)) :=
    mul_nonneg hTc.le (add_nonneg hSL_R hSL_S)
  have h2 : 0 ≤ 1 - T_c / T_h := by
    have : T_c / T_h < 1 := (div_lt_one hTh).mpr hThc
    linarith
  have h3 : 0 ≤ -Q_hR - Q_hS := by linarith
  have h4 : 0 ≤ (1 - T_c / T_h) * (-Q_hR - Q_hS) := mul_nonneg h2 h3
  linarith

/-- Strict dissipation gap in a closed cyclic refrigerate-then-surf pair: whenever total entropy
production is strictly positive (`Σ_R + Σ_S > 0`), `W_load < W_maint` strictly. -/
theorem refrigerate_then_surf_strict_dissipation_gap
    (T_c T_h Q_cR Q_hR Q_cS Q_hS W_maint W_load : ℝ) (hTc : 0 < T_c) (hThc : T_c < T_h)
    (hFL_R : Q_cR + Q_hR + W_maint = 0)
    (hFL_S : Q_cS + Q_hS - W_load = 0)
    (hSL_tot : 0 < (-Q_cR / T_c - Q_hR / T_h) + (-Q_cS / T_c - Q_hS / T_h))
    (hBudget : Q_hS ≤ -Q_hR) :
    W_load < W_maint := by
  have hTh : 0 < T_h := lt_trans hTc hThc
  have hid := refrigerate_then_surf_closure_identity T_c T_h Q_cR Q_hR Q_cS Q_hS W_maint W_load
    hTc.ne' hTh.ne' hFL_R hFL_S
  have h1 : 0 < T_c * ((-Q_cR / T_c - Q_hR / T_h) + (-Q_cS / T_c - Q_hS / T_h)) :=
    mul_pos hTc hSL_tot
  have h2 : 0 ≤ 1 - T_c / T_h := by
    have : T_c / T_h < 1 := (div_lt_one hTh).mpr hThc
    linarith
  have h3 : 0 ≤ -Q_hR - Q_hS := by linarith
  have h4 : 0 ≤ (1 - T_c / T_h) * (-Q_hR - Q_hS) := mul_nonneg h2 h3
  linarith

/-! ## 5. Algebraic `CliffordCLR` Positive-Mobility Factorization -/

/-- Algebraic `CliffordCLR` factorization: for nonzero `R` and coordination `r`,
`η * ((c - g) * R - 2 * K / r) = (η * R) * ((c - g) - 2 * K / (r * R))`.
Combined with the analytic FTC definition `U_CLR'(K) = 2 * K / (r * R_SU2(K))` and Bessel
positivity `R_SU2(K) > 0` (outside this algebraic module), this identifies `CliffordCLR` as a
positive-mobility gradient flow of `H_joint` at `κ_K = 0`. -/
theorem clifford_clr_gradient_flow_identity
    (η R c g K r : ℝ) (hR : R ≠ 0) (hr : r ≠ 0) :
    η * ((c - g) * R - 2 * K / r) = (η * R) * ((c - g) - 2 * K / (r * R)) := by
  field_simp [hR, hr]

/-- Conditional positive `CliffordCLR` mobility whenever `η > 0` and `R > 0`. -/
theorem clifford_clr_mobility_pos (η R : ℝ) (hη : 0 < η) (hR : 0 < R) :
    0 < η * R :=
  mul_pos hη hR

#print axioms joint_two_reservoir_clausius
#print axioms joint_ness_second_law_nonneg
#print axioms joint_ness_second_law_strict_pos
#print axioms equilibrium_zero_entropy_production
#print axioms path_kl_divergence_nonneg
#print axioms cloak_refrigeration_dissipation_identity
#print axioms cloak_refrigeration_power_bound
#print axioms cloak_cop_carnot_bound
#print axioms carnot_cop_gt_one_iff
#print axioms net_surfing_work_dissipation_identity
#print axioms net_surfing_work_two_bath_bound
#print axioms purely_thermal_surfing_carnot_bound
#print axioms net_surfing_work_multibath_identity
#print axioms net_surfing_work_multibath_bound
#print axioms refrigerate_then_surf_finite_endpoint_identity
#print axioms refrigerate_then_surf_closure_identity
#print axioms refrigerate_then_surf_zero_free_work
#print axioms refrigerate_then_surf_strict_dissipation_gap
#print axioms clifford_clr_gradient_flow_identity
#print axioms clifford_clr_mobility_pos


/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_joint_two_reservoir_clausius : NodeMeta :=
  { decl := ``joint_two_reservoir_clausius,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: joint two-reservoir (q,K) First-Law energy split; SCOPE: exact Clausius rearrangement lifting W_K=0", "PROVENANCE: lock-introduced (CB-012B, sha256=e6e87c2afd25b98e)"],
    title := "CB-012B — Joint two-reservoir spin-and-bond Clausius energy identity",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/LivingBondThermodynamics.lean" }

def node_joint_ness_second_law_nonneg : NodeMeta :=
  { decl := ``joint_ness_second_law_nonneg,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: linear thermal conductance under two baths; SCOPE: steady-state entropy production nonnegativity", "PROVENANCE: lock-introduced (CB-012B, sha256=e6e87c2afd25b98e)"],
    title := "CB-012B — Two-reservoir NESS living-bond Second Law nonnegativity",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/LivingBondThermodynamics.lean" }

def node_path_kl_divergence_nonneg : NodeMeta :=
  { decl := ``path_kl_divergence_nonneg,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: finite path probability distributions; SCOPE: discrete KL divergence nonnegativity anchoring LDB", "PROVENANCE: lock-introduced (CB-012B, sha256=e6e87c2afd25b98e)"],
    title := "CB-012B — Path-space KL divergence nonnegativity for microscopic LDB",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/LivingBondThermodynamics.lean" }

def node_cloak_cop_carnot_bound : NodeMeta :=
  { decl := ``cloak_cop_carnot_bound,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: cyclic active-cloak refrigerator under Clausius; SCOPE: Carnot COP ceiling COP <= T_c/(T_h-T_c)", "PROVENANCE: lock-introduced (CB-012B, sha256=e6e87c2afd25b98e)"],
    title := "CB-012B — Active-cloak refrigeration Carnot COP upper bound",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/LivingBondThermodynamics.lean" }

def node_carnot_cop_gt_one_iff : NodeMeta :=
  { decl := ``carnot_cop_gt_one_iff,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: Carnot ceiling T_c/(T_h-T_c); SCOPE: Carnot ceiling exceeds 1 iff T_h < 2*T_c (actual COP may lie below)", "PROVENANCE: lock-introduced (CB-012B, sha256=e6e87c2afd25b98e)"],
    title := "CB-012B — Carnot COP ceiling exceeds unity iff T_h < 2*T_c",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/LivingBondThermodynamics.lean" }

def node_net_surfing_work_multibath_bound : NodeMeta :=
  { decl := ``net_surfing_work_multibath_bound,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: multi-bath cyclic work extraction; SCOPE: Second-Law upper bound on thermal surfing work", "PROVENANCE: lock-introduced (CB-012B, sha256=e6e87c2afd25b98e)"],
    title := "CB-012B — Multi-bath cyclic surfing work Second-Law bound",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/LivingBondThermodynamics.lean" }

def node_refrigerate_then_surf_zero_free_work : NodeMeta :=
  { decl := ``refrigerate_then_surf_zero_free_work,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: matched cyclic refrigerate-then-surf closure; SCOPE: zero net free work without external energy input", "PROVENANCE: lock-introduced (CB-012B, sha256=e6e87c2afd25b98e)"],
    title := "CB-012B — Zero net free work in refrigerate-then-surf thermodynamic closure",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/LivingBondThermodynamics.lean" }

def node_clifford_clr_gradient_flow_identity : NodeMeta :=
  { decl := ``clifford_clr_gradient_flow_identity,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: algebraic CliffordCLR drift factorization; SCOPE: algebraic mobility factorization identity (positivity 0 < eta*R proved separately in clifford_clr_mobility_pos)", "PROVENANCE: lock-introduced (CB-012B, sha256=e6e87c2afd25b98e)"],
    title := "CB-012B — Algebraic CliffordCLR mobility-factorization identity",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/LivingBondThermodynamics.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.Core.LivingBondThermodynamics
