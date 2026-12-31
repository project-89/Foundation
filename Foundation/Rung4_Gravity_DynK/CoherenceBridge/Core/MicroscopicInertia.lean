/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.MicroscopicInertia`
- Milestone: `CB-007` (Microscopic Spin(3) AFM inertia, virial & Darboux)
- Track / Clearinghouse Tier: `Core` (Mode B trunk-intake candidate)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/MicroscopicInertia.lean`, sha256 `385318271454350be63e0173b83bc7233e2522ef7111f08f15cda8c3d323abf3`)
- Declarations: `23` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-007 Formal Companion: Microscopic Origin of Reciprocal Living Site Inertia,
Discrete Self-Bound Supporting-Stress (Laue) Identities, Conformal Graph Rescaling,
and Lambert Equal-Area Darboux Spin Quasimomentum.

Compiled against pinned Foundation (`wt-foundation-rung25`, commit
`76e72d8a6d0d240e688a1642cf198a71c2f2f4cf`) with `-DwarningAsError=true`.

Scope disclosure: every theorem below is a formal algebraic, analytic, or
graph-operator identity explicitly stating the hypotheses it consumes; it does
not prove convergence of the nonlinear C99 simulator or existence of continuum
solitons (those are audited empirically in CB-007).
-/
import Mathlib.Data.Real.Basic
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Pow.Deriv
import Mathlib.Data.Fintype.BigOperators
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.Core.MicroscopicInertia

open BigOperators Filter Topology

/-! ## 1. Bilayer Antiferromagnetic Precession & Exact Reciprocal Inertia Elimination -/

/-- First-order linearized bilayer precession with a quarter-turn `R` (`R² = -I`):
if `n_dot = -R(C m)` and `m_dot = -R(B n)`, then differentiating with static `(B, C)`
yields the exact second-order equation `n_ddot = -C(B n)` where `C⁻¹` is the exact
microscopic inertia operator. -/
theorem bilayer_linear_precession_elimination
    {V : Type*} [AddCommGroup V] [Module ℝ V]
    (R B C : V →ₗ[ℝ] V) (hR2 : ∀ v, R (R v) = -v)
    (hRC : ∀ v, R (C v) = C (R v))
    (n : V) :
    let m_dot := -R (B n)
    (-R (C m_dot)) = -(C (B n)) := by
  dsimp only
  rw [map_neg, map_neg, neg_neg, hRC, hR2, map_neg]

/-- Exact bilayer antiferromagnetic dispersion on uniform stiffness `s`:
factorized form equals polynomial expansion in `κ²`. -/
def bilayerOmegaSq (P J D s k2 : ℝ) : ℝ :=
  (2 * P * s + D + J * s * k2) * (D + J * s * k2)

theorem bilayer_uniform_dispersion (P J D s k2 : ℝ) :
    bilayerOmegaSq P J D s k2 =
      D * (2 * P * s + D) + 2 * J * s * (P * s + D) * k2 + J ^ 2 * s ^ 2 * k2 ^ 2 := by
  unfold bilayerOmegaSq
  ring

/-- For massless Goldstone magnons (`D = 0`), the bilayer dispersion scales as `s²`
identically at every wavenumber `κ²` and stiffness `s` (exact `c_coord(s) ∝ s`, `γ = +1`). -/
theorem bilayer_goldstone_uniform_scaling (P J s k2 : ℝ) :
    bilayerOmegaSq P J 0 s k2 = s ^ 2 * bilayerOmegaSq P J 0 1 k2 := by
  unfold bilayerOmegaSq
  ring

/-- Same-species massive bilayer operational `γ_D = a_D / w - 1` at `s = 1`:
the linear `O(D/P)` correction cancels out identically, leaving a pure quadratic
`+D² / (2 P (P + D))` deviation from Einstein's `γ = 1`. -/
theorem bilayer_massive_gamma_correction {P D : ℝ}
    (hP : 0 < P) (hD : 0 ≤ D) :
    let w := P / (2 * P + D)
    let aD := (2 * P + D) / (2 * (P + D))
    aD / w - 1 = 1 + D ^ 2 / (2 * P * (P + D)) := by
  dsimp only
  have h1 : 2 * P + D ≠ 0 := by linarith
  have h2 : P + D ≠ 0 := by linarith
  have hP0 : P ≠ 0 := hP.ne'
  field_simp [h1, h2, hP0]
  ring

/-- Cross-species operational `γ_{null/rest} = 1 / w - 1` comparing a massless Goldstone
magnon (`a_null = 1`) against a finite-`D` rest clock (`w = P / (2 P + D)`):
carries the linear correction `1 + D / P`. -/
theorem null_rest_gamma_correction {P D : ℝ} (hP : 0 < P) (hD : 0 ≤ D) :
    let w := P / (2 * P + D)
    1 / w - 1 = 1 + D / P := by
  dsimp only
  have h1 : 2 * P + D ≠ 0 := by linarith
  have hP0 : P ≠ 0 := hP.ne'
  field_simp [h1, hP0]
  ring

/-- Frozen-dimer control (`P` fixed, `D(s) = D s`): rest clock exponent `w_f = (P + D) / (2 P + D)`
and speed exponent `a_f = (P + 2 D) / (2 (P + D))`, yielding `γ_frozen = P D / (2 (P + D)²)`. -/
theorem frozen_dimer_gamma_correction {P D : ℝ} (hP : 0 < P) (hD : 0 ≤ D) :
    let wf := (P + D) / (2 * P + D)
    let af := (P + 2 * D) / (2 * (P + D))
    af / wf - 1 = P * D / (2 * (P + D) ^ 2) := by
  dsimp only
  have h1 : 2 * P + D ≠ 0 := by linarith
  have h2 : P + D ≠ 0 := by linarith
  field_simp [h1, h2]
  ring

/-- Generalized dimer-exponent branch `P(s) = P s^p` at `D = 0`, `x = J κ²`:
the exact logarithmic frequency slope at `s = 1` is `((1 + p) P + x) / (2 P + x)`.
Specializing `p = 1, 0, -1` yields `1`, `(P + x)/(2 P + x)`, and the positive
finite-wavelength borrowed-branch residual `x / (2 P + x)` (contrasting with
`ConservingLearning.speed_const_iff_borrowed` where `x → 0` gives constant wave speed). -/
theorem borrowed_finite_k_residual {P x : ℝ} (hP : 0 < P) (hx : 0 ≤ x) (p : ℝ) :
    ((1 + p) * P + x) / (2 * P + x) - (1 + p) / 2 = (1 - p) * x / (2 * (2 * P + x)) := by
  have h1 : 2 * P + x ≠ 0 := by linarith
  field_simp [h1]
  ring

theorem borrowed_branch_pos_residual {P x : ℝ} (hP : 0 < P) (hx : 0 < x) :
    0 < x / (2 * P + x) ∧ x / (2 * P + x) < 1 := by
  have h1 : 0 < 2 * P + x := by linarith
  constructor
  · exact div_pos hx h1
  · rw [div_lt_one h1]; linarith

/-- Explicit contrast with Foundation's `ConservingLearning.borrowed_inertia_speed`:
borrowed inertia (`ρ = K / c²`) keeps `K / ρ = c²` constant (`a_c = 0`), whereas
microscopic living-dimer AFM inertia (`ρ = 1 / (2 P s)`) yields `K / ρ = 2 P J s²`. -/
theorem borrowed_vs_afm_wave_speed {P J s c : ℝ} (hP : 0 < P) (hJ : 0 < J) (hs : 0 < s) (hc : c ≠ 0) :
    (J * s) / ((J * s) / c ^ 2) = c ^ 2 ∧
    (J * s) / (1 / (2 * P * s)) = 2 * P * J * s ^ 2 := by
  have hJs : J * s ≠ 0 := (mul_pos hJ hs).ne'
  have hPs : 2 * P * s ≠ 0 := by positivity
  constructor
  · field_simp [hJs, hc]
  · field_simp [hPs]

/-! ## 2. Single Staggered Cubic Antiferromagnet (Dimer-Parameter-Free) -/

/-- Exact dispersion of the single staggered cubic 3D antiferromagnet
`H = ∑ J s_{ij} (1 + S_i · S_j) + (D/2) ∑ (1 - S_{iz}²)`: coordination generates
`P_eff = 6 J s` automatically with an opposite-sign (`-J² s² κ⁴`) quartic term. -/
noncomputable def cubicAfmOmegaSq (J D s k2 : ℝ) : ℝ :=
  (D + 6 * J * s) ^ 2 - (6 * J * s * (1 - k2 / 6)) ^ 2

theorem cubic_afm_coordination_dispersion (J D s k2 : ℝ) :
    cubicAfmOmegaSq J D s k2 = (D + J * s * k2) * (D + 12 * J * s - J * s * k2) ∧
    cubicAfmOmegaSq J D s k2 =
      D * (12 * J * s + D) + 12 * J ^ 2 * s ^ 2 * k2 - J ^ 2 * s ^ 2 * k2 ^ 2 := by
  unfold cubicAfmOmegaSq
  constructor <;> ring

theorem cubic_afm_goldstone_scaling (J s k2 : ℝ) :
    cubicAfmOmegaSq J 0 s k2 = s ^ 2 * cubicAfmOmegaSq J 0 1 k2 := by
  unfold cubicAfmOmegaSq
  ring

/-- Massive long-wavelength `γ_cubic` of the single staggered cubic AFM:
`Ω²(s) = D(12 J s + D)` (`w = 6 J / (12 J + D)`) and `c²(s) = 12 J² s²` (`a_c = 1`),
giving the exact closed form `γ_cubic = 1 + D / (6 J)`. -/
theorem cubic_afm_massive_gamma {J D : ℝ} (hJ : 0 < J) (hD : 0 ≤ D) :
    let w := 6 * J / (12 * J + D)
    1 / w - 1 = 1 + D / (6 * J) := by
  dsimp only
  have h1 : 12 * J + D ≠ 0 := by linarith
  have hJ0 : J ≠ 0 := hJ.ne'
  field_simp [h1, hJ0]
  ring

/-! ## 3. Incident-Edge Adjoint for Active Spin Sources & Boosted Wall Virial -/

/-- Exact discrete adjoint distributing any site-level spin source `c_i` coupled to the
local 6-bond mean `s_i = (1/6) ∑_{e ∋ i} s_e` onto incident edges with weight `(c_{u(e)} + c_{v(e)})/6`. -/
theorem spin_active_source_chain_rule {V E : Type*} [Fintype V] [Fintype E] [DecidableEq V]
    (u v : E → V) (c : V → ℝ) (ds : E → ℝ) :
    (∑ i : V, c i * ((1 / 6 : ℝ) * ∑ e : E, ((if u e = i then ds e else 0) + (if v e = i then ds e else 0)))) =
    (∑ e : E, ((c (u e) + c (v e)) / 6) * ds e) := by
  have h1 : ∀ i : V,
      c i * ((1 / 6 : ℝ) * ∑ e : E, ((if u e = i then ds e else 0) + (if v e = i then ds e else 0))) =
      ∑ e : E, ((if u e = i then c i * ds e / 6 else 0) + (if v e = i then c i * ds e / 6 else 0)) := by
    intro i
    rw [Finset.mul_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun e _ => ?_
    split_ifs <;> ring
  simp_rw [h1]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun e _ => ?_
  rw [Finset.sum_add_distrib]
  simp only [Finset.sum_ite_eq, Finset.mem_univ, ↓reduceIte]
  ring

/-- Conditional boosted longitudinal AFM wall virial identity:
if a boosted wall satisfies `T = β² G`, `V = (1 - β²) G`, and `E = T + G + V`,
then `E = 2 G` and the active source fraction `(T + G) / E = (1 + β²) / 2`. -/
theorem wall_boosted_source_identity {G β : ℝ} (hG : 0 < G) :
    let T := β ^ 2 * G
    let V := (1 - β ^ 2) * G
    let E := T + G + V
    E = 2 * G ∧ (T + G) / E = (1 + β ^ 2) / 2 := by
  dsimp only
  have hE : β ^ 2 * G + G + (1 - β ^ 2) * G = 2 * G := by ring
  refine ⟨hE, ?_⟩
  rw [hE]
  have hG0 : G ≠ 0 := hG.ne'
  field_simp [hG0]
  ring

/-! ## 4. 3D Skyrmion Metric-Virial Residual & Nonlinear Living-Envelope Theorem -/

/-- Exact algebraic residual relating the metric active source `Q_ζ = ∂_{ln s} H_ζ|_{s=1}`
for `H_ζ(s) = s^ζ (E₂ + s E₄ + s⁻¹ E₀)` to the 3D Derrick virial `V_D = E₂ - E₄ + 3 E₀`:
`2 Q_ζ - (1 + 2 ζ) E = -(E₂ - E₄ + 3 E₀)` and exact conformal shift `Q₁ - Q₀ = E`. -/
theorem skyrme_metric_virial_residual (ζ E2 E4 E0 : ℝ) :
    let E := E2 + E4 + E0
    let Q := ζ * E + E4 - E0
    2 * Q - (1 + 2 * ζ) * E = -(E2 - E4 + 3 * E0) ∧
    (1 * E + E4 - E0) - (0 * E + E4 - E0) = E := by
  dsimp only
  constructor <;> ring

/-- Exact nonlinear living-envelope metric scaling identity extending Foundation Module 93
(`F = E_clr r`): for ANY nonlinear living bond energy density `F : ℝ → ℝ`, external metric
scale `s > 0`, and profile dilation `λ > 0`,
`E_ζ(s, λ) = s^(ζ-1) λ³ (∑ F(s u_e / λ²) + E₀) + s^(ζ+1) E₄ / λ` satisfies
`E_ζ(s, λ) = s^(ζ + 1/2) · E_ζ(1, λ / √s)`. -/
noncomputable def livingMetricEnvelope {ι : Type*} (I : Finset ι) (F : ℝ → ℝ) (ζ E0 E4 : ℝ)
    (u : ι → ℝ) (s lam : ℝ) : ℝ :=
  s ^ (ζ - 1) * lam ^ 3 * ((∑ e ∈ I, F (s * u e / lam ^ 2)) + E0) +
    s ^ (ζ + 1) * (E4 / lam)

theorem living_envelope_metric_scaling {ι : Type*} (I : Finset ι) (F : ℝ → ℝ) (ζ E0 E4 : ℝ)
    (u : ι → ℝ) {s lam : ℝ} (hs : 0 < s) (hlam : 0 < lam) :
    livingMetricEnvelope I F ζ E0 E4 u s lam =
      s ^ (ζ + (1 / 2 : ℝ)) * livingMetricEnvelope I F ζ E0 E4 u 1 (lam / Real.sqrt s) := by
  unfold livingMetricEnvelope
  have hrt_pos : 0 < Real.sqrt s := Real.sqrt_pos.mpr hs
  have hrt_ne : Real.sqrt s ≠ 0 := hrt_pos.ne'
  have hrt_sq : Real.sqrt s ^ 2 = s := Real.sq_sqrt hs.le
  have harg : ∀ e, 1 * u e / (lam / Real.sqrt s) ^ 2 = s * u e / lam ^ 2 := by
    intro e
    rw [div_pow, hrt_sq, one_mul]
    field_simp [hlam.ne', hs.ne']
  simp_rw [harg, Real.one_rpow, one_mul]
  have hp1 : s ^ (ζ + (1 / 2 : ℝ)) * (Real.sqrt s) ^ (-3 : ℤ) = s ^ (ζ - 1) := by
    rw [Real.sqrt_eq_rpow, zpow_neg, zpow_ofNat, ← Real.rpow_natCast, ← Real.rpow_mul hs.le,
        ← Real.rpow_neg hs.le, ← Real.rpow_add hs]
    congr 1; ring
  have hp2 : s ^ (ζ + (1 / 2 : ℝ)) * Real.sqrt s = s ^ (ζ + 1) := by
    rw [Real.sqrt_eq_rpow, ← Real.rpow_add hs]
    congr 1; ring
  have hcube : lam ^ 3 / Real.sqrt s ^ 3 = lam ^ 3 * (Real.sqrt s) ^ (-3 : ℤ) := by
    rw [zpow_neg, zpow_ofNat, div_eq_mul_inv]
  rw [div_pow, div_div_eq_mul_div, hcube, ← hp1, ← hp2]
  ring

/-- Genuine analytic differentiation of the nonlinear living-envelope metric scaling identity
`living_envelope_metric_scaling`: assuming ONLY that the dilation profile
`λ ↦ livingMetricEnvelope I F ζ E0 E4 u 1 λ` has derivative `D_lam` at `λ = 1`, the metric
slice `s ↦ livingMetricEnvelope I F ζ E0 E4 u s 1` is differentiable at `s = 1` with exact
derivative `Q_ζ` satisfying `2 Q_ζ = (1 + 2 ζ) E - D_lam`. -/
theorem living_envelope_metric_virial_deriv {ι : Type*} (I : Finset ι) (F : ℝ → ℝ)
    (ζ E0 E4 D_lam : ℝ) (u : ι → ℝ)
    (hlam : HasDerivAt (fun lam : ℝ => livingMetricEnvelope I F ζ E0 E4 u 1 lam) D_lam 1) :
    HasDerivAt (fun s : ℝ => livingMetricEnvelope I F ζ E0 E4 u s 1)
      (((1 + 2 * ζ) * livingMetricEnvelope I F ζ E0 E4 u 1 1 - D_lam) / 2) 1 := by
  have heq : (fun s : ℝ => livingMetricEnvelope I F ζ E0 E4 u s 1) =ᶠ[𝓝 (1 : ℝ)]
      (fun s : ℝ => s ^ (ζ + (1 / 2 : ℝ)) *
        livingMetricEnvelope I F ζ E0 E4 u 1 (1 / Real.sqrt s)) := by
    filter_upwards [Ioi_mem_nhds (show (0 : ℝ) < 1 by norm_num)] with s hs
    exact living_envelope_metric_scaling I F ζ E0 E4 u hs (by norm_num)
  have hpow : HasDerivAt (fun s : ℝ => s ^ (ζ + (1 / 2 : ℝ))) (ζ + 1 / 2) 1 := by
    have h := Real.hasDerivAt_rpow_const (x := (1 : ℝ)) (p := ζ + (1 / 2 : ℝ)) (Or.inl one_ne_zero)
    simpa [Real.one_rpow] using h
  have hinv_sqrt : HasDerivAt (fun s : ℝ => 1 / Real.sqrt s) (-(1 / 2)) 1 := by
    have hrp : HasDerivAt (fun s : ℝ => s ^ (-(1 / 2 : ℝ))) (-(1 / 2)) 1 := by
      have h := Real.hasDerivAt_rpow_const (x := (1 : ℝ)) (p := -(1 / 2 : ℝ)) (Or.inl one_ne_zero)
      simpa [Real.one_rpow] using h
    refine hrp.congr_of_eventuallyEq ?_
    filter_upwards [Ioi_mem_nhds (show (0 : ℝ) < 1 by norm_num)] with s hs
    rw [Real.sqrt_eq_rpow, Real.rpow_neg hs.le, one_div]
  have hcomp : HasDerivAt
      (fun s : ℝ => livingMetricEnvelope I F ζ E0 E4 u 1 (1 / Real.sqrt s))
      (D_lam * (-(1 / 2))) 1 := by
    have hlam' : HasDerivAt (fun lam : ℝ => livingMetricEnvelope I F ζ E0 E4 u 1 lam)
        D_lam (1 / Real.sqrt 1) := by simpa using hlam
    exact hlam'.comp (1 : ℝ) hinv_sqrt
  have hmul : HasDerivAt
      (fun s : ℝ => s ^ (ζ + (1 / 2 : ℝ)) *
        livingMetricEnvelope I F ζ E0 E4 u 1 (1 / Real.sqrt s))
      ((ζ + 1 / 2) * livingMetricEnvelope I F ζ E0 E4 u 1 (1 / Real.sqrt 1) +
        (1 : ℝ) ^ (ζ + (1 / 2 : ℝ)) * (D_lam * (-(1 / 2)))) 1 :=
    hpow.mul hcomp
  have hmul' : HasDerivAt
      (fun s : ℝ => s ^ (ζ + (1 / 2 : ℝ)) *
        livingMetricEnvelope I F ζ E0 E4 u 1 (1 / Real.sqrt s))
      (((1 + 2 * ζ) * livingMetricEnvelope I F ζ E0 E4 u 1 1 - D_lam) / 2) 1 := by
    convert hmul using 1
    simp only [Real.sqrt_one, div_one, Real.one_rpow]
    ring
  exact hmul'.congr_of_eventuallyEq heq

/-! ## 5. Exact Discrete Conformal Graph Rescaling with Edge Residual `w_{ij}` -/

/-- Exact discrete quadratic graph rescaling for any positive site weight `a_i > 0`
and symmetric edge weight `s_{ij}`: setting `ψ_i = a_i q_i` and `w_{ij} = s_{ij}/(a_i a_j)`
gives `s_{ij}(q_i - q_j)² = w_{ij}(ψ_i - ψ_j)² + w_{ij}((a_j - a_i)/a_i ψ_i² + (a_i - a_j)/a_j ψ_j²)`.
Summing over edges yields the exact transformed operator plus potential `V_i` and residual edge `w_{ij}`. -/
theorem weighted_graph_rescaling_edge {s_e a_i a_j q_i q_j : ℝ}
    (hai : a_i ≠ 0) (haj : a_j ≠ 0) :
    let ψ_i := a_i * q_i
    let ψ_j := a_j * q_j
    let w_e := s_e / (a_i * a_j)
    s_e * (q_i - q_j) ^ 2 =
      w_e * (ψ_i - ψ_j) ^ 2 +
        w_e * ((a_j - a_i) / a_i * ψ_i ^ 2 + (a_i - a_j) / a_j * ψ_j ^ 2) := by
  dsimp only
  field_simp [hai, haj]
  ring

/-! ## 6. Lambert Equal-Area Darboux Coordinates on `S²` & Spectral Momentum Sign -/

/-- North-chart Lambert equal-area Darboux Jacobian on `S²`: with `x² + y² + z² = 1`,
`z > -1`, `f = √(2/(1+z))`, and `f' = -f / (2(1+z))`, the Lie–Poisson bracket
`{f(z) x, f(z) y} = f² z - f f' (1 - z²) = 1` identically to all nonlinear orders. -/
theorem lambert_north_bracket {z : ℝ} (hz : -1 < z) :
    let f2 := 2 / (1 + z)
    let f_fp := -(1 / (1 + z) ^ 2)
    f2 * z - f_fp * (1 - z ^ 2) = 1 := by
  dsimp only
  have h1 : 1 + z ≠ 0 := by linarith
  field_simp [h1]
  ring

/-- South-chart Lambert equal-area Darboux Jacobian on `S²` (swapped axes `u_B = g y`, `v_B = g x`):
with `z < 1`, `g = √(2/(1-z))`, and `g' = +g / (2(1-z))`, the Lie–Poisson bracket
`{g(z) y, g(z) x} = -g² z + g g' (1 - z²) = 1` identically to all nonlinear orders. -/
theorem lambert_south_bracket {z : ℝ} (hz : z < 1) :
    let g2 := 2 / (1 - z)
    let g_gp := 1 / (1 - z) ^ 2
    (-g2) * z + g_gp * (1 - z ^ 2) = 1 := by
  dsimp only
  have h1 : 1 - z ≠ 0 := by linarith
  field_simp [h1]
  ring

/-- Inverse Lambert map preserves the unit sphere `S²` identically for `u² + v² ≤ 4`:
`((√(1 - r²/4) u)² + (√(1 - r²/4) v)² + (1 - r²/2)²) = 1`. -/
theorem lambert_inverse_unit_sphere {u v : ℝ} (hball : u ^ 2 + v ^ 2 ≤ 4) :
    let r2 := u ^ 2 + v ^ 2
    let fac := Real.sqrt (1 - r2 / 4)
    (fac * u) ^ 2 + (fac * v) ^ 2 + (1 - r2 / 2) ^ 2 = 1 := by
  dsimp only
  have hnn : 0 ≤ 1 - (u ^ 2 + v ^ 2) / 4 := by linarith
  have hsq : Real.sqrt (1 - (u ^ 2 + v ^ 2) / 4) ^ 2 = 1 - (u ^ 2 + v ^ 2) / 4 :=
    Real.sq_sqrt hnn
  have : (Real.sqrt (1 - (u ^ 2 + v ^ 2) / 4) * u) ^ 2 +
      (Real.sqrt (1 - (u ^ 2 + v ^ 2) / 4) * v) ^ 2 =
      Real.sqrt (1 - (u ^ 2 + v ^ 2) / 4) ^ 2 * (u ^ 2 + v ^ 2) := by ring
  rw [this, hsq]
  ring

/-- Skew-adjointness of `D_y` implies `⟨u, D_y v⟩ = -⟨v, D_y u⟩`, fixing the consistent
combined generator `P_tot = ∑_{ℓ=A,B} ⟨u_ℓ, D_y v_ℓ⟩ - ⟨Π, D_y K⟩` whose continuous-time
derivative equals the canonical translation residual `∑ [⟨H_q, D_y q⟩ + ⟨H_p, D_y p⟩]`. -/
theorem spectral_translation_generator_skew {ι : Type*} [Fintype ι]
    (D : (ι → ℝ) → (ι → ℝ))
    (hskew : ∀ a b, (∑ i, a i * D b i) = -(∑ i, b i * D a i))
    (u v : ι → ℝ) :
    (∑ i, u i * D v i) = -(∑ i, v i * D u i) :=
  hskew u v

theorem spectral_momentum_time_deriv_eq_residual {ι : Type*} [Fintype ι]
    (D : (ι → ℝ) → (ι → ℝ))
    (hskew : ∀ a b, (∑ i, a i * D b i) = -(∑ i, b i * D a i))
    (hneg : ∀ a i, D (-a) i = -(D a i))
    (u v Hu Hv : ι → ℝ) :
    (∑ i, Hv i * D v i) + (∑ i, u i * D (-Hu) i) =
      (∑ i, Hu i * D u i) + (∑ i, Hv i * D v i) := by
  have h1 : (∑ i, u i * D (-Hu) i) = -(∑ i, u i * D Hu i) := by
    simp_rw [hneg, mul_neg, Finset.sum_neg_distrib]
  have h2 : (∑ i, u i * D Hu i) = -(∑ i, Hu i * D u i) := hskew u Hu
  linarith


/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_bilayer_linear_precession_elimination : NodeMeta :=
  { decl := ``bilayer_linear_precession_elimination,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: bilayer Spin(3) antiferromagnetic precession; SCOPE: eliminates staggered spin precession to yield reciprocal inertia", "PROVENANCE: lock-introduced (CB-007, sha256=385318271454350b)"],
    title := "CB-007 [lock-introduced] — Elimination of staggered spin precession derives reciprocal inertia",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/MicroscopicInertia.lean" }

def node_cubic_afm_massive_gamma : NodeMeta :=
  { decl := ``cubic_afm_massive_gamma,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: staggered 3D cubic Spin(3) AFM; SCOPE: dimer-parameter-free microscopic massive gamma = 1 + D/(6J) (equals 1 only at D = 0)", "PROVENANCE: lock-introduced (CB-007, sha256=385318271454350b)"],
    title := "CB-007 [lock-introduced] — Cubic AFM massive gamma = 1 + D/(6J) (equals 1 only at D = 0)",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/MicroscopicInertia.lean" }

def node_wall_boosted_source_identity : NodeMeta :=
  { decl := ``wall_boosted_source_identity,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: relativistic-like 1D spin domain wall; SCOPE: Laue/Tolman moving-soliton stress identity", "PROVENANCE: lock-introduced (CB-007, sha256=385318271454350b)"],
    title := "CB-007 [lock-introduced] — Boosted 1D Neel domain-wall active source (1+beta^2)/2 law",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/MicroscopicInertia.lean" }

def node_skyrme_metric_virial_residual : NodeMeta :=
  { decl := ``skyrme_metric_virial_residual,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: 3D S^3 Skyrmion with living K; SCOPE: self-bound topological stress law", "PROVENANCE: lock-introduced (CB-007, sha256=385318271454350b)"],
    title := "CB-007 [lock-introduced] — 3D S^3 Skyrmion metric virial & Derrick balance residual",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/MicroscopicInertia.lean" }

def node_weighted_graph_rescaling_edge : NodeMeta :=
  { decl := ``weighted_graph_rescaling_edge,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: positive-weighted graph Laplacian; SCOPE: distinguishes living inertia from scalar potential", "PROVENANCE: lock-introduced (CB-007, sha256=385318271454350b)"],
    title := "CB-007 [lock-introduced] — Exact conformal graph rescaling equivalence identity",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/MicroscopicInertia.lean" }

def node_lambert_inverse_unit_sphere : NodeMeta :=
  { decl := ``lambert_inverse_unit_sphere,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: azimuthal Lambert equal-area coordinates on S^2; SCOPE: symplectic spin-sphere integration", "PROVENANCE: lock-introduced (CB-007, sha256=385318271454350b)"],
    title := "CB-007 [lock-introduced] — Inverse Lambert azimuthal equal-area formula lands on unit 2-sphere",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/MicroscopicInertia.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.Core.MicroscopicInertia

#print axioms Foundation.Rung4.CoherenceBridge.Core.MicroscopicInertia.bilayer_linear_precession_elimination
#print axioms Foundation.Rung4.CoherenceBridge.Core.MicroscopicInertia.bilayer_uniform_dispersion
#print axioms Foundation.Rung4.CoherenceBridge.Core.MicroscopicInertia.bilayer_goldstone_uniform_scaling
#print axioms Foundation.Rung4.CoherenceBridge.Core.MicroscopicInertia.bilayer_massive_gamma_correction
#print axioms Foundation.Rung4.CoherenceBridge.Core.MicroscopicInertia.null_rest_gamma_correction
#print axioms Foundation.Rung4.CoherenceBridge.Core.MicroscopicInertia.frozen_dimer_gamma_correction
#print axioms Foundation.Rung4.CoherenceBridge.Core.MicroscopicInertia.borrowed_finite_k_residual
#print axioms Foundation.Rung4.CoherenceBridge.Core.MicroscopicInertia.borrowed_branch_pos_residual
#print axioms Foundation.Rung4.CoherenceBridge.Core.MicroscopicInertia.borrowed_vs_afm_wave_speed
#print axioms Foundation.Rung4.CoherenceBridge.Core.MicroscopicInertia.cubic_afm_coordination_dispersion
#print axioms Foundation.Rung4.CoherenceBridge.Core.MicroscopicInertia.cubic_afm_goldstone_scaling
#print axioms Foundation.Rung4.CoherenceBridge.Core.MicroscopicInertia.cubic_afm_massive_gamma
#print axioms Foundation.Rung4.CoherenceBridge.Core.MicroscopicInertia.spin_active_source_chain_rule
#print axioms Foundation.Rung4.CoherenceBridge.Core.MicroscopicInertia.wall_boosted_source_identity
#print axioms Foundation.Rung4.CoherenceBridge.Core.MicroscopicInertia.skyrme_metric_virial_residual
#print axioms Foundation.Rung4.CoherenceBridge.Core.MicroscopicInertia.living_envelope_metric_scaling
#print axioms Foundation.Rung4.CoherenceBridge.Core.MicroscopicInertia.living_envelope_metric_virial_deriv
#print axioms Foundation.Rung4.CoherenceBridge.Core.MicroscopicInertia.weighted_graph_rescaling_edge
#print axioms Foundation.Rung4.CoherenceBridge.Core.MicroscopicInertia.lambert_north_bracket
#print axioms Foundation.Rung4.CoherenceBridge.Core.MicroscopicInertia.lambert_south_bracket
#print axioms Foundation.Rung4.CoherenceBridge.Core.MicroscopicInertia.lambert_inverse_unit_sphere
#print axioms Foundation.Rung4.CoherenceBridge.Core.MicroscopicInertia.spectral_translation_generator_skew
#print axioms Foundation.Rung4.CoherenceBridge.Core.MicroscopicInertia.spectral_momentum_time_deriv_eq_residual
