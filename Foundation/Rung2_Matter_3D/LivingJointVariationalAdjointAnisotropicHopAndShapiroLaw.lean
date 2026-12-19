import Mathlib
import Foundation.Meta
import Foundation.Rung2_Matter_3D.UnifiedPhysicsInterface
import Foundation.Rung2_Matter_3D.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
import Foundation.Rung2_Matter_3D.SimplexProjectorAndLiquidCrystalGravity
import Foundation.Rung2_Matter_3D.LivingSingleGraph3DFluid4DSakharovPsiEqualsPhiAndUnimodularLambdaLaw
import Foundation.Rung2_Matter_3D.LivingAutonomousSingleGraphSelfGravitationLaw

/-!
# Module 114 — Joint Variational Implicit-Field Adjoint Equilibrium,
# Rigid-Wall Box-Tension No-Go vs. Free-Breathing Binding,
# Anisotropic Radial `HOP` Zero-Bending No-Go, & Shapiro Shortfall Decomposition

Formalizes the Lean 4 mathematical spine for Pinned Living-Gravity Target 3C-1b
(`Rung 2.17`, `EXP-LP-114`), resolving all three open physical questions left after
`Module 113` + `EXP-LP-113 R2` on a single evolving living 3D Delaunay oscillator graph
(`dK/dt ≠ 0`, `dX/dt ≠ 0`):

1. **Part 1 (`joint_variational_adjoint_box_tension_and_breathing_binding_law`,
   `root := .mathematics`):**
   - **(1A) Zero-Tadpole Nonnegative Cohesive Equilibrium Potential:**
     Defines `stabilizedCohesiveCellEnergy V₀ u V = V₀ ((3/5) e^u (V₀/V)^{5/3} - V₀/V + (2/5) e^{-(3/2) u})`,
     proves global nonnegativity (`≥ 0` for all `V₀ > 0, V > 0, u : ℝ`) via exact algebraic
     factorization `3 t^5 - 5 t^3 + 2 = (t - 1)^2 (3 t^3 + 6 t^2 + 4 t + 2)` (`t = (e^{(3/2)u} V₀/V)^{1/3}`),
     proves exact zero characterization `= 0 ↔ V = V₀ e^{(3/2) u}`, proves exact `HasDerivAt`
     identities showing BOTH `∂_V` and `∂_u` vanish identically at equilibrium (eliminating
     the uncompensated linear `u`-tadpole while preserving the exact mechanical EOS force).
   - **(1B) Exact Discrete Adjoint / Implicit-Field Force & 3D Maxwell Stress Tensor Identities:**
     Proves the exact linearized total-derivative adjoint identity for `E_red(X) = F_field(X, u_*(X)) + E_mech(X, u_*(X))`
     under `M u_* = -s`, `M λ = -g_u`, and `M du + dM u_* + ds = 0`:
     `dF_field + ⟨g_u, du⟩ = ⟨(1/2) u_* + λ, dM u_*⟩ + ⟨u_* + λ, ds⟩`,
     and proves the exact 3D P1-FEM tetrahedral Maxwell stress tensor identity
     `d[vol · ⟨gp, gq⟩] = vol · ⟨maxwellStress3D gp gq ga, dx⟩` with symmetry `gp ↔ gq`.
   - **(1C) Rigid-Wall Box-Tension Repulsion No-Go vs. Free-Breathing `P_ext = 0` Binding Restoration:**
     Proves that clamping interior volume sum (`∑ v_i = 0`, an analytical zero-sum model of
     rigid-wall total-hull volume conservation) forces an irreducible global elastic box-tension
     energy `(κ_v β² / (2 n)) (∑ u_i)² ≥ 0` whose two-body cross-term
     `(κ_v β² / n) (∑ u_A) (∑ u_B)` is strictly repulsive (`> 0`) for like-sign wells and flips
     total rigid-wall joint binding positive whenever box tension exceeds field binding `⟨s_A, G s_B⟩`;
     whereas releasing the `P_ext = 0` breathing mode eliminates the global box-tension barrier
     identically, restoring strictly negative joint binding `-⟨s_A, G s_B⟩ + E_shear < 0`
     whenever fluid shear energy satisfies `E_shear < ⟨s_A, G s_B⟩`.

2. **Part 2 (`anisotropic_radial_hop_zero_bending_nogo_and_isotropic_fluid_cure_law`,
   `root := .mathematics`):**
   - **(2A) Exact 3D Pure-Radial Anisotropy:**
     For `u_r(r) = -(3/2) M` (`M > 0`), proves `ε_rr = u_r' = 0`, `ε_θθ(r) = -(3/2) M / r`,
     and `ε_rr + 2 ε_θθ(r) = -3 M / r` identically for all `r > 0`.
   - **(2B) Exact Finite-Ray Antiderivative, `L → ∞` `Filter.Tendsto` Limit & Zero-Bending `HOP` No-Go:**
     Proves via the Fundamental Theorem of Calculus (`intervalIntegral`) that the tangential-strain
     path integral equals `∫_{-L}^L (3/2) M b² / (√(x² + b²))³ dx = 3 M L / √(L² + b²)`,
     whose impact-parameter derivative is strictly negative (`-(3 M L b)/(√(L² + b²))³ < 0`,
     finite-box anti-bending), proves explicitly via `Filter.Tendsto` that
     `anisoHopFiniteRayDelay M L b → 3 * M` as `L → ∞`, and proves `HasDerivAt (fun _ => 3 * M) 0 b`,
     explaining why unflipped radial-displacement `HOP` fails to double light bending while
     overshooting Shapiro delay.
   - **(2C) Isotropic Fluid Linearized Speed Law (Simulator-Signed & Positive-Potential Conversion):**
     Using the signed contraction potential `Ψ_sim = (1/3) log(V / V₀)` (`< 0` in a well, matching
     `Module 112` and `EXP-LP-114`), proves that equal isotropic strains `ε_rr = ε_θθ = Ψ_sim`
     reduce `directionalHopSpeedSq K Ψ_sim Ψ_sim θ` identically to angle-independent
     `K (1 + 2 Ψ_sim)` (matching the first-order linearization of `K e^{2 Ψ_sim}`), alongside the
     exact sign conversion `Ψ_pos = -Ψ_sim` (`K (1 - 2 Ψ_pos)`). Scope note: angle-independent
     linearization alone does not prove the nonlinear exponential law or full doubled bending/delay
     (which are governed by `Module 112`/`Module 113` and audited empirically in `EXP-LP-114`).

3. **Part 3 (`shapiro_shortfall_decomposition_rarefaction_even_bias_and_eulerian_cure_law`,
   `root := .mathematics`):**
   - **(3A) Relative Exterior Rarefaction Asymmetry:**
     Proves that adding any positive exterior rarefaction shift `Ψ_ext > 0` (e.g., rigid-wall
     exterior volume shift relative to a free-breathing boundary) leaves transverse bending
     derivatives invariant while strictly reducing the path-integrated Shapiro delay by
     `2 L Ψ_ext > 0`.
   - **(3B) Exact Quadratic Even-in-Source Ratio & Half-Amplitude Midpoint Identity:**
     For `ΔT(A) = c₁ A + c₂ A²` and `ΔT_K(A) = c_K A`, proves `R(A) = R_odd + (c₂ / c_K) A`,
     exact midpoint identity `R(A / 2) = (R(A) + R_odd) / 2`, strict anti-source asymmetry
     `-1 < ΔT(-A) / ΔT(A)`, and exact odd cancellation `(ΔT(A) - ΔT(-A)) / (2 ΔT_K(A)) = R_odd`.
   - **(3C) Unweighted Site-Density Initial Centroid Bias vs. Volume-Weighted Eulerian Unbiasedness:**
     Proves that linear vertex crowding `n_i = n₀ (1 + α x_i)` biases an unweighted site-count
     centroid of any symmetric positive packet by exact `+α σ²`, whereas volume-weighted Eulerian
     weighting (`V_i = 1 / n_i`) eliminates this spatial centroid bias identically (`= 0`).
     (In full wavepacket propagation, `EXP-LP-114 R2` separates Eulerian wave-operator inertia
     dynamics from centroid-readout weighting in a complete 2×2×2 factorial.)

4. **Part 4 (`canonical_living_joint_variational_adjoint_hop_and_shapiro_bridge` &
   `canonical_living_joint_variational_adjoint_hop_and_shapiro_witness`,
   `root := .rooted`, `eft_interface_bridged`):**
   Constructive conditional bridge instantiating `canonicalSubstrate_exists` (`r_4D = 5, r_5D = 7`)
   together with `Module 112`, `Module 113`, and Parts 1–3.

HARD BOUNDARY (honest scope):
- Proves inside the Lean 4 kernel (`0 sorry`, standard kernel axioms only) the exact algebraic,
  variational, adjoint, integral, and centroid laws above.
- Does **NOT** derive the cohesive gap `ΔΓ = 2/3` from a non-perturbative 4D CDT path integral
  (`Target 3C-2`) and does **NOT** dynamically derive `Λ_obs` (`Target 3C-3`). Finite-mesh 3D
  Delaunay joint adjoint optimization, isotropic fluid `HOP`, and breathing-box Eulerian Shapiro
  propagation are audited empirically in `EXP-LP-114`.
-/

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung2.LivingJointVariationalAdjointAnisotropicHopAndShapiroLaw

open scoped BigOperators
open Foundation.Meta
open Foundation.Rung2.UnifiedPhysicsInterface
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
open Foundation.Rung2.LivingSingleGraph3DFluid4DSakharovPsiEqualsPhiAndUnimodularLambdaLaw
open Foundation.Rung2.LivingAutonomousSingleGraphSelfGravitationLaw

noncomputable section

/-! ##########################################################################################
    PART 1: ZERO-TADPOLE COHESIVE FREE ENERGY, EXACT DISCRETE ADJOINT + MAXWELL STRESS TENSOR,
            & RIGID-WALL BOX-TENSION NO-GO VS. FREE-BREATHING JOINT BINDING RESTORATION
    ########################################################################################## -/

section Part1JointVariationalAdjointAndBoxTension

/-- Vacuum-subtracted, zero-tadpole cohesive cell equilibrium free energy
`e_coh^stab(u, V) = V₀ ((3/5) e^u (V₀/V)^{5/3} - V₀/V + (2/5) e^{-(3/2) u})`,
constructed by subtracting the exact mechanical minimum `e_coh(u, V_*(u)) = -(2/5) V₀ e^{-(3/2) u}`
so that `e_coh^stab ≥ 0` everywhere and vanishes to second order at `V = V_*(u) = V₀ e^{(3/2) u}`. -/
def stabilizedCohesiveCellEnergy (V₀ u V : ℝ) : ℝ :=
  V₀ * ((3 / 5 : ℝ) * Real.exp u * (V₀ / V) ^ (5 / 3 : ℝ) - (V₀ / V) +
    (2 / 5 : ℝ) * Real.exp (-(3 / 2 : ℝ) * u))

/-- Exact volume partial derivative `∂e_coh^stab / ∂V` (identical to `Module 113`'s cohesive EOS force). -/
def stabilizedCohesiveDerivV (V₀ u V : ℝ) : ℝ :=
  (V₀ / V) ^ (2 : ℝ) - Real.exp u * (V₀ / V) ^ (8 / 3 : ℝ)

/-- Exact field-variable partial derivative `∂e_coh^stab / ∂u` (enters the discrete adjoint RHS;
vanishes identically at mechanical equilibrium `V = V₀ e^{(3/2) u}`). -/
def stabilizedCohesiveDerivU (V₀ u V : ℝ) : ℝ :=
  V₀ * ((3 / 5 : ℝ) * Real.exp u * (V₀ / V) ^ (5 / 3 : ℝ) -
    (3 / 5 : ℝ) * Real.exp (-(3 / 2 : ℝ) * u))

/-- Exact 3D P1-FEM tetrahedral Maxwell stress contraction vector on vertex basis gradient `ga`:
`T(gp, gq) · ga = ⟨gp, gq⟩ ga - ⟨gq, ga⟩ gp - ⟨gp, ga⟩ gq`. -/
def maxwellStress3D (gp gq ga : Fin 3 → ℝ) (i : Fin 3) : ℝ :=
  (∑ j : Fin 3, gp j * gq j) * ga i -
    gp i * (∑ j : Fin 3, gq j * ga j) -
    gq i * (∑ j : Fin 3, gp j * ga j)

/-- Irreducible global box-tension elastic energy forced by clamping total volume `∑ v_i = 0`
inside a rigid fixed-wall box of `n` interior sites:
`E_box(u) = (κ_v β² / (2 n)) (∑ u_i)²`. -/
def rigidWallBoxTensionEnergy (κ_v β_eos : ℝ) {n : ℕ} (u : Fin n → ℝ) : ℝ :=
  (κ_v * β_eos ^ 2 / (2 * (n : ℝ))) * (∑ i : Fin n, u i) ^ 2

/-- Two-body interaction cross-term of the rigid-wall global box-tension energy:
`E_box(u_A + u_B) - E_box(u_A) - E_box(u_B)`. -/
def rigidWallBoxTensionBinding (κ_v β_eos : ℝ) {n : ℕ} (uA uB : Fin n → ℝ) : ℝ :=
  rigidWallBoxTensionEnergy κ_v β_eos (fun i => uA i + uB i) -
    rigidWallBoxTensionEnergy κ_v β_eos uA -
    rigidWallBoxTensionEnergy κ_v β_eos uB

/-- Total rigid-wall two-body joint binding (field attraction + rigid-wall global box tension). -/
def rigidWallTotalBinding {n : ℕ} (G : Matrix (Fin n) (Fin n) ℝ) (κ_v β_eos : ℝ)
    (sA sB uA uB : Fin n → ℝ) : ℝ :=
  singleGraphTwoBodyBinding G sA sB + rigidWallBoxTensionBinding κ_v β_eos uA uB

/-- Total free-breathing (`P_ext = 0`) two-body joint binding (field attraction + residual fluid shear). -/
def breathingTotalBinding {n : ℕ} (G : Matrix (Fin n) (Fin n) ℝ) (sA sB : Fin n → ℝ)
    (E_shear_bind : ℝ) : ℝ :=
  singleGraphTwoBodyBinding G sA sB + E_shear_bind

private lemma stabilized_poly_factor (t : ℝ) :
    (3 / 5 : ℝ) * t ^ 5 - t ^ 3 + 2 / 5 =
      (1 / 5 : ℝ) * (t - 1) ^ 2 * (3 * t ^ 3 + 6 * t ^ 2 + 4 * t + 2) := by
  ring

private lemma stabilized_rpow_factor (V₀ u V : ℝ) (hV₀ : 0 < V₀) (hV : 0 < V) :
    let x := Real.exp ((3 / 2 : ℝ) * u) * (V₀ / V)
    stabilizedCohesiveCellEnergy V₀ u V =
      V₀ * Real.exp (-(3 / 2 : ℝ) * u) *
        ((3 / 5 : ℝ) * x ^ (5 / 3 : ℝ) - x + 2 / 5) := by
  dsimp only
  have hpos_e : 0 < Real.exp ((3 / 2 : ℝ) * u) := Real.exp_pos _
  have hpos_rv : 0 < V₀ / V := div_pos hV₀ hV
  have hmul_rpow :
      (Real.exp ((3 / 2 : ℝ) * u) * (V₀ / V)) ^ (5 / 3 : ℝ) =
        Real.exp ((3 / 2 : ℝ) * u) ^ (5 / 3 : ℝ) * (V₀ / V) ^ (5 / 3 : ℝ) :=
    Real.mul_rpow hpos_e.le hpos_rv.le
  have hexp_rpow : Real.exp ((3 / 2 : ℝ) * u) ^ (5 / 3 : ℝ) = Real.exp ((5 / 2 : ℝ) * u) := by
    rw [← Real.exp_mul]
    congr 1; ring
  have he1 : Real.exp (-(3 / 2 : ℝ) * u) * Real.exp ((5 / 2 : ℝ) * u) = Real.exp u := by
    rw [← Real.exp_add]; congr 1; ring
  have he0 : Real.exp (-(3 / 2 : ℝ) * u) * Real.exp ((3 / 2 : ℝ) * u) = 1 := by
    rw [← Real.exp_add]
    have h0 : -(3 / 2 : ℝ) * u + (3 / 2 : ℝ) * u = 0 := by ring
    rw [h0, Real.exp_zero]
  rw [hmul_rpow, hexp_rpow]
  unfold stabilizedCohesiveCellEnergy
  calc
    V₀ * ((3 / 5 : ℝ) * Real.exp u * (V₀ / V) ^ (5 / 3 : ℝ) - V₀ / V +
        (2 / 5 : ℝ) * Real.exp (-(3 / 2 : ℝ) * u))
        = V₀ * ((3 / 5 : ℝ) * (Real.exp (-(3 / 2 : ℝ) * u) * Real.exp ((5 / 2 : ℝ) * u)) *
            (V₀ / V) ^ (5 / 3 : ℝ) -
            (Real.exp (-(3 / 2 : ℝ) * u) * Real.exp ((3 / 2 : ℝ) * u)) * (V₀ / V) +
            (2 / 5 : ℝ) * Real.exp (-(3 / 2 : ℝ) * u)) := by
          rw [he1, he0, one_mul]
    _ = V₀ * Real.exp (-(3 / 2 : ℝ) * u) *
          ((3 / 5 : ℝ) * (Real.exp ((5 / 2 : ℝ) * u) * (V₀ / V) ^ (5 / 3 : ℝ)) -
            Real.exp ((3 / 2 : ℝ) * u) * (V₀ / V) + 2 / 5) := by
          ring

private lemma hasDerivAt_stabilized_V (V₀ u V : ℝ) (hV₀ : 0 < V₀) (hV : 0 < V) :
    HasDerivAt (fun x => stabilizedCohesiveCellEnergy V₀ u x)
      (stabilizedCohesiveDerivV V₀ u V) V := by
  have hq : HasDerivAt (fun x : ℝ => V₀ / x) (-V₀ / V ^ 2) V := by
    have hinv : HasDerivAt (fun x : ℝ => x⁻¹) (-(V ^ 2)⁻¹) V := hasDerivAt_inv hV.ne'
    have hcm := hinv.const_mul V₀
    have hfun : (fun x : ℝ => V₀ / x) = (fun x : ℝ => V₀ * x⁻¹) := by
      ext x; rw [div_eq_mul_inv]
    rw [hfun]
    convert hcm using 1
    ring
  have hpos : 0 < V₀ / V := div_pos hV₀ hV
  have hp53 : HasDerivAt (fun x : ℝ => (V₀ / x) ^ (5 / 3 : ℝ))
      ((-V₀ / V ^ 2) * (5 / 3 : ℝ) * (V₀ / V) ^ ((5 / 3 : ℝ) - 1)) V :=
    hq.rpow_const (Or.inl hpos.ne')
  have hterm1 : HasDerivAt (fun x : ℝ => (3 / 5 : ℝ) * Real.exp u * (V₀ / x) ^ (5 / 3 : ℝ))
      ((3 / 5 : ℝ) * Real.exp u * ((-V₀ / V ^ 2) * (5 / 3 : ℝ) * (V₀ / V) ^ ((5 / 3 : ℝ) - 1))) V :=
    hp53.const_mul _
  have hsub := hterm1.sub hq
  have hadd := hsub.add_const ((2 / 5 : ℝ) * Real.exp (-(3 / 2 : ℝ) * u))
  have hall := hadd.const_mul V₀
  convert hall using 1
  unfold stabilizedCohesiveDerivV
  have h23 : (5 / 3 : ℝ) - 1 = 2 / 3 := by norm_num
  have h2 : (V₀ / V) ^ (2 : ℝ) = V₀ ^ 2 / V ^ 2 := by
    rw [show (2 : ℝ) = ((2 : ℕ) : ℝ) by norm_num, Real.rpow_natCast, div_pow]
  have h83 : (V₀ / V) ^ (8 / 3 : ℝ) = (V₀ / V) ^ (2 / 3 : ℝ) * (V₀ / V) ^ (2 : ℝ) := by
    rw [← Real.rpow_add hpos]; congr 1; norm_num
  rw [h23, h83, h2]
  field_simp [hV.ne']
  ring

private lemma hasDerivAt_stabilized_u (V₀ u V : ℝ) :
    HasDerivAt (fun w => stabilizedCohesiveCellEnergy V₀ w V)
      (stabilizedCohesiveDerivU V₀ u V) u := by
  have h1 : HasDerivAt (fun w : ℝ => (3 / 5 : ℝ) * Real.exp w * (V₀ / V) ^ (5 / 3 : ℝ))
      ((3 / 5 : ℝ) * Real.exp u * (V₀ / V) ^ (5 / 3 : ℝ)) u := by
    have he := (Real.hasDerivAt_exp u).const_mul (3 / 5 : ℝ)
    have hm := he.mul_const ((V₀ / V) ^ (5 / 3 : ℝ))
    convert hm using 1
  have h1c := h1.sub_const (V₀ / V)
  have hlin : HasDerivAt (fun w : ℝ => -(3 / 2 : ℝ) * w) (-(3 / 2 : ℝ)) u := by
    simpa using (hasDerivAt_id u).const_mul (-(3 / 2 : ℝ))
  have h2 : HasDerivAt (fun w : ℝ => (2 / 5 : ℝ) * Real.exp (-(3 / 2 : ℝ) * w))
      ((2 / 5 : ℝ) * (Real.exp (-(3 / 2 : ℝ) * u) * (-(3 / 2 : ℝ)))) u :=
    (hlin.exp).const_mul (2 / 5 : ℝ)
  have hsum := (h1c.add h2).const_mul V₀
  convert hsum using 1
  unfold stabilizedCohesiveDerivU
  ring

private lemma discrete_adjoint_identity {n : ℕ}
    (M dM : Matrix (Fin n) (Fin n) ℝ) (s ds u du g_u lam : Fin n → ℝ)
    (hMsym : M.IsSymm)
    (hstate : ∀ i : Fin n, (∑ j : Fin n, M i j * u j) = -s i)
    (hadj : ∀ i : Fin n, (∑ j : Fin n, M i j * lam j) = -g_u i)
    (hlin : ∀ i : Fin n,
      (∑ j : Fin n, M i j * du j) + (∑ j : Fin n, dM i j * u j) + ds i = 0) :
    ((∑ i : Fin n, u i * ∑ j : Fin n, M i j * du j) +
      (∑ i : Fin n, s i * du i) +
      (1 / 2 : ℝ) * (∑ i : Fin n, u i * ∑ j : Fin n, dM i j * u j) +
      (∑ i : Fin n, ds i * u i)) +
      (∑ i : Fin n, g_u i * du i) =
    (∑ i : Fin n, ((1 / 2 : ℝ) * u i + lam i) * ∑ j : Fin n, dM i j * u j) +
      (∑ i : Fin n, (u i + lam i) * ds i) := by
  have hM_u_du : (∑ i : Fin n, u i * ∑ j : Fin n, M i j * du j) = -(∑ i : Fin n, s i * du i) := by
    calc
      (∑ i : Fin n, u i * ∑ j : Fin n, M i j * du j)
          = ∑ i : Fin n, ∑ j : Fin n, u i * (M i j * du j) := by
            congr 1; ext i; rw [Finset.mul_sum]
      _ = ∑ j : Fin n, ∑ i : Fin n, (M j i * u i) * du j := by
            rw [Finset.sum_comm]
            congr 1; ext j; congr 1; ext i
            have hij : M i j = M j i := by
              have h := congrFun (congrFun hMsym i) j
              simpa [Matrix.transpose_apply] using h.symm
            rw [hij]; ring
      _ = ∑ j : Fin n, (∑ i : Fin n, M j i * u i) * du j := by
            congr 1; ext j; rw [← Finset.sum_mul]
      _ = ∑ j : Fin n, (-s j) * du j := by
            congr 1; ext j; rw [hstate j]
      _ = -(∑ j : Fin n, s j * du j) := by
            rw [← Finset.sum_neg_distrib]; congr 1; ext j; ring
  have hgu_du : (∑ i : Fin n, g_u i * du i) =
      (∑ i : Fin n, lam i * ∑ j : Fin n, dM i j * u j) + (∑ i : Fin n, lam i * ds i) := by
    have h1 : (∑ i : Fin n, g_u i * du i) = -(∑ i : Fin n, lam i * ∑ j : Fin n, M i j * du j) := by
      calc
        (∑ i : Fin n, g_u i * du i)
            = ∑ j : Fin n, (-(∑ i : Fin n, M j i * lam i)) * du j := by
              congr 1; ext j; rw [hadj j]; ring
        _ = -(∑ j : Fin n, (∑ i : Fin n, M j i * lam i) * du j) := by
              rw [← Finset.sum_neg_distrib]; congr 1; ext j; ring
        _ = -(∑ j : Fin n, ∑ i : Fin n, (M j i * lam i) * du j) := by
              congr 1; congr 1; ext j; rw [Finset.sum_mul]
        _ = -(∑ i : Fin n, ∑ j : Fin n, lam i * (M i j * du j)) := by
              congr 1; rw [Finset.sum_comm]
              congr 1; ext i; congr 1; ext j
              have hij : M j i = M i j := by
                have h := congrFun (congrFun hMsym j) i
                simpa [Matrix.transpose_apply] using h.symm
              rw [hij]; ring
        _ = -(∑ i : Fin n, lam i * ∑ j : Fin n, M i j * du j) := by
              congr 1; congr 1; ext i; rw [← Finset.mul_sum]
    rw [h1]
    have h2 : ∀ i : Fin n,
        ∑ j : Fin n, M i j * du j = -((∑ j : Fin n, dM i j * u j) + ds i) := by
      intro i; linarith [hlin i]
    simp_rw [h2]
    rw [← Finset.sum_neg_distrib, ← Finset.sum_add_distrib]
    congr 1; ext i; ring
  rw [hM_u_du, hgu_du]
  have hcomb1 : (1 / 2 : ℝ) * (∑ i : Fin n, u i * ∑ j : Fin n, dM i j * u j) +
      (∑ i : Fin n, lam i * ∑ j : Fin n, dM i j * u j) =
      ∑ i : Fin n, ((1 / 2 : ℝ) * u i + lam i) * ∑ j : Fin n, dM i j * u j := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    congr 1; ext i; ring
  have hcomb2 : (∑ i : Fin n, ds i * u i) + (∑ i : Fin n, lam i * ds i) =
      ∑ i : Fin n, (u i + lam i) * ds i := by
    rw [← Finset.sum_add_distrib]
    congr 1; ext i; ring
  linarith [hcomb1, hcomb2]

private lemma maxwell_stress_3d_identity (v_vol : ℝ) (gp gq ga dx : Fin 3 → ℝ) :
    let dv := v_vol * (∑ j : Fin 3, ga j * dx j)
    let dgp : Fin 3 → ℝ := fun i => -(∑ j : Fin 3, gp j * dx j) * ga i
    let dgq : Fin 3 → ℝ := fun i => -(∑ j : Fin 3, gq j * dx j) * ga i
    dv * (∑ j : Fin 3, gp j * gq j) +
      v_vol * (∑ j : Fin 3, dgp j * gq j) +
      v_vol * (∑ j : Fin 3, gp j * dgq j) =
    v_vol * (∑ i : Fin 3, maxwellStress3D gp gq ga i * dx i) := by
  dsimp only [maxwellStress3D]
  simp only [Fin.sum_univ_three]
  ring

private lemma rigid_wall_orthogonal_decomp {n : ℕ} (hn : 0 < n) (β_eos : ℝ) (u v : Fin n → ℝ)
    (hv_sum : ∑ i : Fin n, v i = 0) :
    let u_bar := (∑ i : Fin n, u i) / (n : ℝ)
    let v_star : Fin n → ℝ := fun i => β_eos * (u i - u_bar)
    (∑ i : Fin n, v_star i = 0) ∧
    (∑ i : Fin n, (v i - β_eos * u i) ^ 2 =
      (∑ i : Fin n, (v i - v_star i) ^ 2) +
        (β_eos ^ 2 / (n : ℝ)) * (∑ i : Fin n, u i) ^ 2) := by
  dsimp only
  have hn_pos : (0 : ℝ) < (n : ℝ) := Nat.cast_pos.mpr hn
  have hsum_vs : ∑ i : Fin n, β_eos * (u i - (∑ j : Fin n, u j) / (n : ℝ)) = 0 := by
    rw [← Finset.mul_sum, Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ,
      Fintype.card_fin, nsmul_eq_mul]
    field_simp [hn_pos.ne']
    ring
  refine ⟨hsum_vs, ?_⟩
  have hcross : ∑ i : Fin n, (v i - β_eos * (u i - (∑ j : Fin n, u j) / (n : ℝ))) *
      (β_eos * ((∑ j : Fin n, u j) / (n : ℝ))) = 0 := by
    rw [← Finset.sum_mul, Finset.sum_sub_distrib, hv_sum, hsum_vs, sub_self, zero_mul]
  have hconst : ∑ _i : Fin n, (β_eos * ((∑ j : Fin n, u j) / (n : ℝ))) ^ 2 =
      (β_eos ^ 2 / (n : ℝ)) * (∑ j : Fin n, u j) ^ 2 := by
    rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    field_simp [hn_pos.ne']
  have hexp : ∑ i : Fin n, (v i - β_eos * u i) ^ 2 =
      (∑ i : Fin n, (v i - β_eos * (u i - (∑ j : Fin n, u j) / (n : ℝ))) ^ 2) -
      2 * (∑ i : Fin n, (v i - β_eos * (u i - (∑ j : Fin n, u j) / (n : ℝ))) *
        (β_eos * ((∑ j : Fin n, u j) / (n : ℝ)))) +
      (∑ _i : Fin n, (β_eos * ((∑ j : Fin n, u j) / (n : ℝ))) ^ 2) := by
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
    congr 1; ext i; ring
  rw [hexp, hcross, hconst]; ring

/-- **Part 1 Headline Theorem (`root := .mathematics`):**
Proves:
- **(1A) Zero-Tadpole Nonnegative Cohesive Free Energy:** `0 ≤ stabilizedCohesiveCellEnergy V₀ u V`,
  `= 0 ↔ V = V₀ e^{(3/2) u}`, exact `HasDerivAt` formulas in `V` and `u`, and simultaneous vanishing
  of BOTH `∂_V` and `∂_u` at `V = V₀ e^{(3/2) u}` (zero vacuum tadpole, exact EOS preservation);
- **(1B) Exact Discrete Adjoint Implicit-Field Force & 3D Maxwell Stress Tensor:** exact total
  directional derivative identity `dF_field + ⟨g_u, du⟩ = ⟨(1/2) u_* + λ, dM u_*⟩ + ⟨u_* + λ, ds⟩`
  and exact 3D P1-FEM tetrahedral Maxwell stress contraction with `gp ↔ gq` symmetry;
- **(1C) Rigid-Wall Box-Tension Repulsion No-Go vs. Free-Breathing `P_ext = 0` Binding Restoration:**
  exact orthogonal decomposition under `∑ v_i = 0`, strictly repulsive two-body box-tension cross-term
  `(κ_v β² / n) (∑ u_A) (∑ u_B) > 0` for like-sign wells (flipping sign for `u_A - u_B`), strict
  repulsive total rigid-wall binding when box tension exceeds field binding, and strict attractive
  free-breathing binding `breathingTotalBinding < 0` whenever `E_shear_bind < ⟨s_A, G s_B⟩`. -/
theorem joint_variational_adjoint_box_tension_and_breathing_binding_law :
    (∀ V₀ u V : ℝ, 0 < V₀ → 0 < V →
      0 ≤ stabilizedCohesiveCellEnergy V₀ u V ∧
      (stabilizedCohesiveCellEnergy V₀ u V = 0 ↔ V = V₀ * Real.exp ((3 / 2 : ℝ) * u)) ∧
      HasDerivAt (fun x => stabilizedCohesiveCellEnergy V₀ u x)
        (stabilizedCohesiveDerivV V₀ u V) V ∧
      HasDerivAt (fun w => stabilizedCohesiveCellEnergy V₀ w V)
        (stabilizedCohesiveDerivU V₀ u V) u ∧
      stabilizedCohesiveDerivV V₀ u (V₀ * Real.exp ((3 / 2 : ℝ) * u)) = 0 ∧
      stabilizedCohesiveDerivU V₀ u (V₀ * Real.exp ((3 / 2 : ℝ) * u)) = 0) ∧
    ((∀ {n : ℕ} (M dM : Matrix (Fin n) (Fin n) ℝ) (s ds u du g_u lam : Fin n → ℝ),
        M.IsSymm →
        (∀ i : Fin n, (∑ j : Fin n, M i j * u j) = -s i) →
        (∀ i : Fin n, (∑ j : Fin n, M i j * lam j) = -g_u i) →
        (∀ i : Fin n, (∑ j : Fin n, M i j * du j) + (∑ j : Fin n, dM i j * u j) + ds i = 0) →
        ((∑ i : Fin n, u i * ∑ j : Fin n, M i j * du j) +
          (∑ i : Fin n, s i * du i) +
          (1 / 2 : ℝ) * (∑ i : Fin n, u i * ∑ j : Fin n, dM i j * u j) +
          (∑ i : Fin n, ds i * u i)) +
          (∑ i : Fin n, g_u i * du i) =
        (∑ i : Fin n, ((1 / 2 : ℝ) * u i + lam i) * ∑ j : Fin n, dM i j * u j) +
          (∑ i : Fin n, (u i + lam i) * ds i)) ∧
      (∀ (v_vol : ℝ) (gp gq ga dx : Fin 3 → ℝ),
        (v_vol * (∑ j : Fin 3, ga j * dx j)) * (∑ j : Fin 3, gp j * gq j) +
          v_vol * (∑ j : Fin 3, (-(∑ k : Fin 3, gp k * dx k) * ga j) * gq j) +
          v_vol * (∑ j : Fin 3, gp j * (-(∑ k : Fin 3, gq k * dx k) * ga j)) =
          v_vol * (∑ i : Fin 3, maxwellStress3D gp gq ga i * dx i) ∧
        (∀ i : Fin 3, maxwellStress3D gp gq ga i = maxwellStress3D gq gp ga i))) ∧
    (∀ {n : ℕ} (hn : 0 < n) (G : Matrix (Fin n) (Fin n) ℝ) (κ_v β_eos : ℝ)
        (sA sB uA uB v : Fin n → ℝ),
      0 < κ_v → β_eos ≠ 0 → G.IsSymm →
      ((∑ i : Fin n, v i = 0) →
        (κ_v / 2) * (∑ i : Fin n, (v i - β_eos * uA i) ^ 2) ≥
          rigidWallBoxTensionEnergy κ_v β_eos uA) ∧
      rigidWallBoxTensionBinding κ_v β_eos uA uB =
        (κ_v * β_eos ^ 2 / (n : ℝ)) * (∑ i : Fin n, uA i) * (∑ i : Fin n, uB i) ∧
      rigidWallBoxTensionBinding κ_v β_eos uA (fun i => -uB i) =
        -rigidWallBoxTensionBinding κ_v β_eos uA uB ∧
      ((∑ i : Fin n, uA i) < 0 → (∑ i : Fin n, uB i) < 0 →
        0 < rigidWallBoxTensionBinding κ_v β_eos uA uB) ∧
      ((∑ i : Fin n, sA i * ∑ j : Fin n, G i j * sB j) <
          rigidWallBoxTensionBinding κ_v β_eos uA uB →
        0 < rigidWallTotalBinding G κ_v β_eos sA sB uA uB) ∧
      (∀ E_shear : ℝ, E_shear < (∑ i : Fin n, sA i * ∑ j : Fin n, G i j * sB j) →
        breathingTotalBinding G sA sB E_shear < 0)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro V₀ u V hV₀ hV
    set x := Real.exp ((3 / 2 : ℝ) * u) * (V₀ / V) with hx_def
    have hx_pos : 0 < x := mul_pos (Real.exp_pos _) (div_pos hV₀ hV)
    set t := x ^ (1 / 3 : ℝ) with ht_def
    have _ht_pos : 0 < t := Real.rpow_pos_of_pos hx_pos _
    have ht3 : t ^ (3 : ℕ) = x := by
      rw [ht_def, ← Real.rpow_natCast, ← Real.rpow_mul hx_pos.le]
      norm_num
    have ht5 : t ^ (5 : ℕ) = x ^ (5 / 3 : ℝ) := by
      rw [ht_def, ← Real.rpow_natCast, ← Real.rpow_mul hx_pos.le]
      norm_num
    have hfac := stabilized_rpow_factor V₀ u V hV₀ hV
    have hpoly : (3 / 5 : ℝ) * x ^ (5 / 3 : ℝ) - x + 2 / 5 =
        (1 / 5 : ℝ) * (t - 1) ^ 2 * (3 * t ^ 3 + 6 * t ^ 2 + 4 * t + 2) := by
      rw [← ht5, ← ht3]; exact stabilized_poly_factor t
    have hpref_pos : 0 < V₀ * Real.exp (-(3 / 2 : ℝ) * u) := mul_pos hV₀ (Real.exp_pos _)
    have hcub_pos : 0 < 3 * t ^ 3 + 6 * t ^ 2 + 4 * t + 2 := by positivity
    have hnonneg : 0 ≤ stabilizedCohesiveCellEnergy V₀ u V := by
      rw [hfac, hpoly]
      have _hsq : 0 ≤ (t - 1) ^ 2 := sq_nonneg _
      positivity
    have hzero_iff : stabilizedCohesiveCellEnergy V₀ u V = 0 ↔ V = V₀ * Real.exp ((3 / 2 : ℝ) * u) := by
      rw [hfac, hpoly]
      constructor
      · intro h0
        have h1 : (1 / 5 : ℝ) * (t - 1) ^ 2 * (3 * t ^ 3 + 6 * t ^ 2 + 4 * t + 2) = 0 :=
          (mul_eq_zero.mp h0).resolve_left hpref_pos.ne'
        have h2 : (1 / 5 : ℝ) * (t - 1) ^ 2 = 0 := (mul_eq_zero.mp h1).resolve_right hcub_pos.ne'
        have h3 : (t - 1) ^ 2 = 0 := (mul_eq_zero.mp h2).resolve_left (by norm_num)
        have ht1 : t = 1 := sub_eq_zero.mp (sq_eq_zero_iff.mp h3)
        have hx1 : x = 1 := by rw [← ht3, ht1]; norm_num
        rw [hx_def] at hx1
        have : V₀ * Real.exp ((3 / 2 : ℝ) * u) / V = 1 := by linarith [show Real.exp ((3 / 2 : ℝ) * u) * (V₀ / V) = V₀ * Real.exp ((3 / 2 : ℝ) * u) / V by ring]
        exact ((div_eq_one_iff_eq hV.ne').mp this).symm
      · intro hVeq
        have hx1 : x = 1 := by
          rw [hx_def, hVeq]
          field_simp [hV₀.ne', (Real.exp_pos _).ne']
        have ht1 : t = 1 := by rw [ht_def, hx1, Real.one_rpow]
        rw [ht1]; ring
    have hratio : V₀ / (V₀ * Real.exp ((3 / 2 : ℝ) * u)) = Real.exp (-(3 / 2 : ℝ) * u) := by
      rw [div_mul_eq_div_div, div_self hV₀.ne', one_div, ← Real.exp_neg]
      congr 1; ring
    have hdV0 : stabilizedCohesiveDerivV V₀ u (V₀ * Real.exp ((3 / 2 : ℝ) * u)) = 0 := by
      unfold stabilizedCohesiveDerivV
      rw [hratio, ← Real.exp_mul, ← Real.exp_mul, ← Real.exp_add]
      have h1 : -(3 / 2 : ℝ) * u * 2 = -(3 : ℝ) * u := by ring
      have h2 : u + -(3 / 2 : ℝ) * u * (8 / 3 : ℝ) = -(3 : ℝ) * u := by ring
      rw [h1, h2, sub_self]
    have hdU0 : stabilizedCohesiveDerivU V₀ u (V₀ * Real.exp ((3 / 2 : ℝ) * u)) = 0 := by
      unfold stabilizedCohesiveDerivU
      rw [hratio, ← Real.exp_mul, mul_assoc, ← Real.exp_add]
      have h1 : u + -(3 / 2 : ℝ) * u * (5 / 3 : ℝ) = -(3 / 2 : ℝ) * u := by ring
      rw [h1, sub_self, mul_zero]
    exact ⟨hnonneg, hzero_iff, hasDerivAt_stabilized_V V₀ u V hV₀ hV,
      hasDerivAt_stabilized_u V₀ u V, hdV0, hdU0⟩
  · refine ⟨?_, ?_⟩
    · intro n M dM s ds u du g_u lam hMsym hstate hadj hlin
      exact discrete_adjoint_identity M dM s ds u du g_u lam hMsym hstate hadj hlin
    · intro v_vol gp gq ga dx
      refine ⟨maxwell_stress_3d_identity v_vol gp gq ga dx, ?_⟩
      intro i
      unfold maxwellStress3D
      simp only [Fin.sum_univ_three]
      ring
  · intro n hn G κ_v β_eos sA sB uA uB v hκ hβ hGsym
    have hn_pos : (0 : ℝ) < (n : ℝ) := Nat.cast_pos.mpr hn
    have hbind_eq : rigidWallBoxTensionBinding κ_v β_eos uA uB =
        (κ_v * β_eos ^ 2 / (n : ℝ)) * (∑ i : Fin n, uA i) * (∑ i : Fin n, uB i) := by
      unfold rigidWallBoxTensionBinding rigidWallBoxTensionEnergy
      rw [Finset.sum_add_distrib]
      field_simp [hn_pos.ne']
      ring
    have hflip : rigidWallBoxTensionBinding κ_v β_eos uA (fun i => -uB i) =
        -rigidWallBoxTensionBinding κ_v β_eos uA uB := by
      unfold rigidWallBoxTensionBinding rigidWallBoxTensionEnergy
      have h1 : (∑ i : Fin n, (uA i + -uB i)) = (∑ i : Fin n, uA i) - (∑ i : Fin n, uB i) := by
        simp [sub_eq_add_neg, Finset.sum_add_distrib, Finset.sum_neg_distrib]
      have h2 : (∑ i : Fin n, -uB i) = -(∑ i : Fin n, uB i) := by
        simp [Finset.sum_neg_distrib]
      rw [h1, h2, Finset.sum_add_distrib]
      field_simp [hn_pos.ne']
      ring
    have hfield_eq : singleGraphTwoBodyBinding G sA sB =
        -(∑ i : Fin n, sA i * ∑ j : Fin n, G i j * sB j) :=
      (single_graph_topological_hopping_and_coupled_variational_backreaction_law.2.2.1
        G sA sB hGsym).1
    refine ⟨?_, hbind_eq, hflip, ?_, ?_, ?_⟩
    · intro hv0
      have hdec := (rigid_wall_orthogonal_decomp hn β_eos uA v hv0).2
      rw [hdec]
      unfold rigidWallBoxTensionEnergy
      have hsq : 0 ≤ ∑ i : Fin n, (v i - β_eos * (uA i - (∑ j : Fin n, uA j) / (n : ℝ))) ^ 2 :=
        Finset.sum_nonneg (fun _ _ => sq_nonneg _)
      have h1 : (κ_v / 2) * ((β_eos ^ 2 / (n : ℝ)) * (∑ i : Fin n, uA i) ^ 2) =
          (κ_v * β_eos ^ 2 / (2 * (n : ℝ))) * (∑ i : Fin n, uA i) ^ 2 := by ring
      nlinarith
    · intro hA hB
      rw [hbind_eq]
      have hc : 0 < κ_v * β_eos ^ 2 / (n : ℝ) := div_pos (mul_pos hκ (sq_pos_of_ne_zero hβ)) hn_pos
      have hp : 0 < (∑ i : Fin n, uA i) * (∑ i : Fin n, uB i) := mul_pos_of_neg_of_neg hA hB
      rw [mul_assoc]
      exact mul_pos hc hp
    · intro hdom
      unfold rigidWallTotalBinding
      rw [hfield_eq]
      linarith
    · intro E_shear hlt
      unfold breathingTotalBinding
      rw [hfield_eq]
      linarith

end Part1JointVariationalAdjointAndBoxTension

/-! ##########################################################################################
    PART 2: ANISOTROPIC RADIAL-DISPLACEMENT `HOP` ZERO-BENDING NO-GO
            & ISOTROPIC FLUID SHEAR-MELTING RESTORATION LAW
    ########################################################################################## -/

section Part2AnisotropicRadialHopNoGoAndIsotropicCure

/-- Purely radial exterior displacement profile `u_r(r) = -(3/2) M` producing exact `1/r` 3D
volume contraction `∇·u = -3 M / r`. -/
def radialDisplacementConst (M _r : ℝ) : ℝ :=
  -(3 / 2 : ℝ) * M

/-- Tangential strain component `ε_θθ(r) = u_r(r) / r` of the constant radial shift. -/
def radialTangentialStrain (M r : ℝ) : ℝ :=
  radialDisplacementConst M r / r

/-- Tangential-strain delay integrand along a ray `(x, b, 0)`:
`-(ε_xx) = (3/2) M b² / (√(x² + b²))³`. -/
def anisoHopDelayIntegrand (M b x : ℝ) : ℝ :=
  (3 / 2 : ℝ) * M * b ^ 2 / (Real.sqrt (x ^ 2 + b ^ 2)) ^ 3

/-- Exact finite-ray tangential-strain `HOP` Shapiro delay integral on `[-L, L]`:
`ΔT_hop^aniso(M, L, b) = 3 M L / √(L² + b²)`. -/
def anisoHopFiniteRayDelay (M L b : ℝ) : ℝ :=
  3 * M * L / Real.sqrt (L ^ 2 + b ^ 2)

/-- Directional topological graph hopping wave speed squared under axisymmetric principal
strains `(ε_rr, ε_θθ)` at angle `θ` relative to the radial vector. -/
def directionalHopSpeedSq (K ε_rr ε_θθ θ : ℝ) : ℝ :=
  K * (1 + 2 * (Real.cos θ ^ 2 * ε_rr + Real.sin θ ^ 2 * ε_θθ))

private lemma hasDerivAt_x_div_sqrt (b x : ℝ) (hb : 0 < b) :
    HasDerivAt (fun t : ℝ => t / Real.sqrt (t ^ 2 + b ^ 2))
      (b ^ 2 / (Real.sqrt (x ^ 2 + b ^ 2)) ^ 3) x := by
  have hpos : 0 < x ^ 2 + b ^ 2 := by positivity
  have hsq : HasDerivAt (fun t : ℝ => t ^ 2 + b ^ 2) (2 * x) x := by
    simpa using ((hasDerivAt_pow 2 x).add_const (b ^ 2))
  have hrt : HasDerivAt (fun t : ℝ => Real.sqrt (t ^ 2 + b ^ 2))
      ((2 * x) / (2 * Real.sqrt (x ^ 2 + b ^ 2))) x :=
    hsq.sqrt hpos.ne'
  have hrt_pos : 0 < Real.sqrt (x ^ 2 + b ^ 2) := Real.sqrt_pos.mpr hpos
  have hdiv := (hasDerivAt_id x).div hrt hrt_pos.ne'
  convert hdiv using 1
  simp only [id_eq]
  have hsq_rt : (Real.sqrt (x ^ 2 + b ^ 2)) ^ 2 = x ^ 2 + b ^ 2 := Real.sq_sqrt hpos.le
  field_simp [hrt_pos.ne']
  nlinarith [hsq_rt]

private lemma hasDerivAt_finite_ray_delay_b (M L b : ℝ) (hL : 0 < L) :
    HasDerivAt (fun y : ℝ => anisoHopFiniteRayDelay M L y)
      (-(3 * M * L * b) / (Real.sqrt (L ^ 2 + b ^ 2)) ^ 3) b := by
  have hpos : 0 < L ^ 2 + b ^ 2 := by positivity
  have hrt_pos : 0 < Real.sqrt (L ^ 2 + b ^ 2) := Real.sqrt_pos.mpr hpos
  have hsq : HasDerivAt (fun y : ℝ => L ^ 2 + y ^ 2) (2 * b) b := by
    simpa using ((hasDerivAt_pow 2 b).const_add (L ^ 2))
  have hrt : HasDerivAt (fun y : ℝ => Real.sqrt (L ^ 2 + y ^ 2))
      ((2 * b) / (2 * Real.sqrt (L ^ 2 + b ^ 2))) b :=
    hsq.sqrt hpos.ne'
  have hdiv := (hasDerivAt_const b (3 * M * L)).div hrt hrt_pos.ne'
  convert hdiv using 1
  have hsq_rt : (Real.sqrt (L ^ 2 + b ^ 2)) ^ 2 = L ^ 2 + b ^ 2 := Real.sq_sqrt hpos.le
  field_simp [hrt_pos.ne']
  nlinarith [hsq_rt]

private lemma tendsto_anisoHopFiniteRayDelay (M b : ℝ) :
    Filter.Tendsto (fun L : ℝ => anisoHopFiniteRayDelay M L b) Filter.atTop (nhds (3 * M)) := by
  have hinv : Filter.Tendsto (fun L : ℝ => b / L) Filter.atTop (nhds (0 : ℝ)) :=
    tendsto_const_nhds.div_atTop Filter.tendsto_id
  have hsq : Filter.Tendsto (fun L : ℝ => 1 + (b / L) ^ 2) Filter.atTop (nhds (1 : ℝ)) := by
    have h1 := (hinv.pow 2).const_add (1 : ℝ)
    simpa using h1
  have hrt : Filter.Tendsto (fun L : ℝ => Real.sqrt (1 + (b / L) ^ 2)) Filter.atTop (nhds (1 : ℝ)) := by
    simpa [Real.sqrt_one] using hsq.sqrt
  have hquot : Filter.Tendsto (fun L : ℝ => (3 * M) / Real.sqrt (1 + (b / L) ^ 2))
      Filter.atTop (nhds (3 * M)) := by
    have h := (tendsto_const_nhds (x := (3 * M : ℝ))).div hrt one_ne_zero
    simpa [Pi.div_def] using h
  refine hquot.congr' ?_
  filter_upwards [Filter.eventually_gt_atTop (0 : ℝ)] with L hL
  unfold anisoHopFiniteRayDelay
  have hLsq : 0 < L ^ 2 := sq_pos_of_pos hL
  have hfac : Real.sqrt (L ^ 2 + b ^ 2) = L * Real.sqrt (1 + (b / L) ^ 2) := by
    have heq : L ^ 2 + b ^ 2 = L ^ 2 * (1 + (b / L) ^ 2) := by
      field_simp [hL.ne']
    rw [heq, Real.sqrt_mul hLsq.le, Real.sqrt_sq hL.le]
  rw [hfac]
  have hrt_pos : 0 < Real.sqrt (1 + (b / L) ^ 2) := Real.sqrt_pos.mpr (by positivity)
  field_simp [hL.ne', hrt_pos.ne']

/-- **Part 2 Headline Theorem (`root := .mathematics`):**
Proves:
- **(2A) Exact 3D Pure-Radial Anisotropy:** `u_r(r) = -(3/2) M` has zero radial strain
  `HasDerivAt (radialDisplacementConst M) 0 r` and purely tangential strain
  `ε_θθ(r) = -(3/2) M / r` satisfying `0 + 2 ε_θθ(r) = -3 M / r` identically for all `r > 0`;
- **(2B) Exact Finite-Ray Integral, `L → ∞` Limit & Zero-Bending `HOP` No-Go:** for all `M, L, b > 0`,
  `∫_{-L}^L anisoHopDelayIntegrand M b x dx = 3 M L / √(L² + b²)`, its `b`-derivative is strictly
  negative `-(3 M L b) / (√(L² + b²))³ < 0` (finite-box anti-bending),
  `Filter.Tendsto (fun L => anisoHopFiniteRayDelay M L b) Filter.atTop (nhds (3 * M))`, and
  `HasDerivAt (fun _ => 3 * M) 0 b` (zero asymptotic bending);
- **(2C) Isotropic Fluid Linearized Speed Law (Simulator-Signed & Positive-Potential Conversion):**
  when equal isotropic strains match the signed contraction potential `Ψ_sim = (1/3) log(V / V₀)`
  (`< 0` in a well, matching `Module 112` and `EXP-LP-114`), `directionalHopSpeedSq K Ψ_sim Ψ_sim θ = K (1 + 2 Ψ_sim)`
  for every ray angle `θ` (matching the first-order expansion of `K e^{2 Ψ_sim}`), with explicit
  sign conversion `Ψ_pos = -Ψ_sim` giving `directionalHopSpeedSq K (-Ψ_pos) (-Ψ_pos) θ = K (1 - 2 Ψ_pos)`. -/
theorem anisotropic_radial_hop_zero_bending_nogo_and_isotropic_fluid_cure_law :
    (∀ M r : ℝ, 0 < r →
      HasDerivAt (radialDisplacementConst M) 0 r ∧
      (0 : ℝ) + 2 * radialTangentialStrain M r = -3 * M / r) ∧
    (∀ M L b : ℝ, 0 < M → 0 < L → 0 < b →
      (∫ x in (-L)..L, anisoHopDelayIntegrand M b x) = anisoHopFiniteRayDelay M L b ∧
      HasDerivAt (fun y => anisoHopFiniteRayDelay M L y)
        (-(3 * M * L * b) / (Real.sqrt (L ^ 2 + b ^ 2)) ^ 3) b ∧
      -(3 * M * L * b) / (Real.sqrt (L ^ 2 + b ^ 2)) ^ 3 < 0 ∧
      Filter.Tendsto (fun L' : ℝ => anisoHopFiniteRayDelay M L' b) Filter.atTop (nhds (3 * M)) ∧
      HasDerivAt (fun _ : ℝ => 3 * M) 0 b) ∧
    (∀ K Ψ_sim θ : ℝ,
      directionalHopSpeedSq K Ψ_sim Ψ_sim θ = K * (1 + 2 * Ψ_sim) ∧
      directionalHopSpeedSq K (-Ψ_sim) (-Ψ_sim) θ = K * (1 - 2 * Ψ_sim)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro M r hr
    refine ⟨hasDerivAt_const r (-(3 / 2 : ℝ) * M), ?_⟩
    unfold radialTangentialStrain radialDisplacementConst
    field_simp [hr.ne']
    ring
  · intro M L b hM hL hb
    have hderiv : ∀ x ∈ Set.uIcc (-L) L,
        HasDerivAt (fun t : ℝ => (3 / 2 : ℝ) * M * (t / Real.sqrt (t ^ 2 + b ^ 2)))
          (anisoHopDelayIntegrand M b x) x := by
      intro x _
      have hd := (hasDerivAt_x_div_sqrt b x hb).const_mul ((3 / 2 : ℝ) * M)
      convert hd using 1
      unfold anisoHopDelayIntegrand
      ring
    have hcont : Continuous (fun x : ℝ => anisoHopDelayIntegrand M b x) := by
      unfold anisoHopDelayIntegrand
      refine Continuous.div continuous_const ?_ ?_
      · exact (Continuous.sqrt ((continuous_pow 2).add continuous_const)).pow 3
      · intro x
        have hpos : 0 < x ^ 2 + b ^ 2 := by positivity
        exact pow_ne_zero 3 (Real.sqrt_pos.mpr hpos).ne'
    have hint : IntervalIntegrable (fun x : ℝ => anisoHopDelayIntegrand M b x)
        MeasureTheory.volume (-L) L :=
      hcont.intervalIntegrable (-L) L
    have hFTC := intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hint
    have hval : (∫ x in (-L)..L, anisoHopDelayIntegrand M b x) = anisoHopFiniteRayDelay M L b := by
      rw [hFTC]
      unfold anisoHopFiniteRayDelay
      have hneg : (-L) ^ 2 = L ^ 2 := neg_sq L
      rw [hneg]
      ring
    have hposLb : 0 < Real.sqrt (L ^ 2 + b ^ 2) := Real.sqrt_pos.mpr (by positivity)
    have hneg_b : -(3 * M * L * b) / (Real.sqrt (L ^ 2 + b ^ 2)) ^ 3 < 0 := by
      have hnum : -(3 * M * L * b) < 0 := by nlinarith [mul_pos (mul_pos hM hL) hb]
      exact div_neg_of_neg_of_pos hnum (pow_pos hposLb 3)
    exact ⟨hval, hasDerivAt_finite_ray_delay_b M L b hL, hneg_b,
      tendsto_anisoHopFiniteRayDelay M b, hasDerivAt_const b (3 * M)⟩
  · intro K Ψ_sim θ
    unfold directionalHopSpeedSq
    have hsc : Real.cos θ ^ 2 + Real.sin θ ^ 2 = 1 := Real.cos_sq_add_sin_sq θ
    constructor
    · have hlin : Real.cos θ ^ 2 * Ψ_sim + Real.sin θ ^ 2 * Ψ_sim = Ψ_sim := by
        calc
          Real.cos θ ^ 2 * Ψ_sim + Real.sin θ ^ 2 * Ψ_sim
              = (Real.cos θ ^ 2 + Real.sin θ ^ 2) * Ψ_sim := by ring
          _ = 1 * Ψ_sim := by rw [hsc]
          _ = Ψ_sim := by ring
      rw [hlin]
    · have hlin : Real.cos θ ^ 2 * (-Ψ_sim) + Real.sin θ ^ 2 * (-Ψ_sim) = -Ψ_sim := by
        calc
          Real.cos θ ^ 2 * (-Ψ_sim) + Real.sin θ ^ 2 * (-Ψ_sim)
              = (Real.cos θ ^ 2 + Real.sin θ ^ 2) * (-Ψ_sim) := by ring
          _ = 1 * (-Ψ_sim) := by rw [hsc]
          _ = -Ψ_sim := by ring
      rw [hlin]; ring

end Part2AnisotropicRadialHopNoGoAndIsotropicCure

/-! ##########################################################################################
    PART 3: SHAPIRO DELAY SHORTFALL DECOMPOSITION — EXTERIOR RAREFACTION ASYMMETRY,
            QUADRATIC EVEN-IN-SOURCE MIDPOINT LAW, & EULERIAN CENTROID BIAS CURE
    ########################################################################################## -/

section Part3ShapiroShortfallDecompositionAndEulerianCure

/-- Perturbed Shapiro delay with linear odd response `c₁ A` plus quadratic even-in-source
mesh-distortion slowdown `c₂ A²`. -/
def quadShapiroDelay (c₁ c₂ A : ℝ) : ℝ :=
  c₁ * A + c₂ * A ^ 2

/-- Full Shapiro ratio `R(A) = ΔT(A) / (c_K A)` relative to linear `K`-only delay `c_K A`. -/
def quadShapiroRatio (c₁ c₂ c_K A : ℝ) : ℝ :=
  quadShapiroDelay c₁ c₂ A / (c_K * A)

/-- Unweighted site-count centroid `∑ n_i E_i x_i / ∑ n_i E_i` under local vertex density `n_i`. -/
def siteCountCentroid {n : ℕ} (dens energy x : Fin n → ℝ) : ℝ :=
  (∑ i : Fin n, dens i * energy i * x i) / (∑ i : Fin n, dens i * energy i)

/-- Volume-weighted Eulerian centroid `∑ (1 / n_i) n_i E_i x_i / ∑ (1 / n_i) n_i E_i`. -/
def eulerianVolumeCentroid {n : ℕ} (dens energy x : Fin n → ℝ) : ℝ :=
  (∑ i : Fin n, (1 / dens i) * dens i * energy i * x i) /
    (∑ i : Fin n, (1 / dens i) * dens i * energy i)

/-- **Part 3 Headline Theorem (`root := .mathematics`):**
Proves all three quantitative mechanisms of the finite-packet Shapiro shortfall:
- **(3A) Fixed-Box Exterior Rarefaction Asymmetry:** adding constant `Ψ_ext > 0` preserves
  transverse bending derivatives identically (`HasDerivAt (fun y => Ψ y + Ψ_ext) dΨ y`) while
  strictly reducing the path-integrated Shapiro delay by `2 L Ψ_ext > 0`;
- **(3B) Quadratic Even-in-Source Midpoint & Odd-Cancellation Laws:** for `c₁, c₂, c_K, A > 0`,
  `R(A) = c₁ / c_K + (c₂ / c_K) A > c₁ / c_K`, exact half-amplitude midpoint
  `R(A / 2) = (R(A) + c₁ / c_K) / 2`, strict anti-source asymmetry
  `-1 < ΔT(-A) / ΔT(A)`, and exact odd extraction `(ΔT(A) - ΔT(-A)) / (2 c_K A) = c₁ / c_K`;
- **(3C) Unweighted Site-Density Centroid Bias vs. Eulerian Unbiasedness:** for any centered
  packet (`∑ E_i = W > 0`, `∑ E_i x_i = 0`, `∑ E_i x_i² = σ² W`) sampled at linear vertex density
  `n_i = n₀ (1 + α x_i)` (`n₀ > 0`, `n_i > 0`), the unweighted site-count centroid shifts by exact
  `+α σ²` (`> 0` for `α > 0, σ > 0`), whereas the volume-weighted Eulerian centroid equals `0`
  identically. -/
theorem shapiro_shortfall_decomposition_rarefaction_even_bias_and_eulerian_cure_law :
    ((∀ (f : ℝ → ℝ) (y df Ψ_ext : ℝ),
        HasDerivAt f df y → HasDerivAt (fun t => f t + Ψ_ext) df y) ∧
      (∀ (g : ℝ → ℝ) (L Ψ_ext : ℝ), 0 < L → 0 < Ψ_ext →
        IntervalIntegrable g MeasureTheory.volume (-L) L →
        (∫ x in (-L)..L, -(g x + Ψ_ext)) = (∫ x in (-L)..L, -g x) - 2 * L * Ψ_ext ∧
        (∫ x in (-L)..L, -(g x + Ψ_ext)) < (∫ x in (-L)..L, -g x))) ∧
    (∀ c₁ c₂ c_K A : ℝ, 0 < c₁ → 0 < c₂ → 0 < c_K → 0 < A →
      quadShapiroRatio c₁ c₂ c_K A = c₁ / c_K + (c₂ / c_K) * A ∧
      c₁ / c_K < quadShapiroRatio c₁ c₂ c_K A ∧
      quadShapiroRatio c₁ c₂ c_K (A / 2) = (quadShapiroRatio c₁ c₂ c_K A + c₁ / c_K) / 2 ∧
      (-1 : ℝ) < quadShapiroDelay c₁ c₂ (-A) / quadShapiroDelay c₁ c₂ A ∧
      (quadShapiroDelay c₁ c₂ A - quadShapiroDelay c₁ c₂ (-A)) / (2 * c_K * A) = c₁ / c_K) ∧
    (∀ {n : ℕ} (energy x : Fin n → ℝ) (W σ n₀ α : ℝ),
      0 < W → 0 < n₀ →
      (∑ i : Fin n, energy i) = W →
      (∑ i : Fin n, energy i * x i) = 0 →
      (∑ i : Fin n, energy i * x i ^ 2) = σ ^ 2 * W →
      (∀ i : Fin n, n₀ * (1 + α * x i) ≠ 0) →
      siteCountCentroid (fun i => n₀ * (1 + α * x i)) energy x = α * σ ^ 2 ∧
      eulerianVolumeCentroid (fun i => n₀ * (1 + α * x i)) energy x = 0 ∧
      (0 < α → 0 < σ → 0 < siteCountCentroid (fun i => n₀ * (1 + α * x i)) energy x)) := by
  refine ⟨⟨?_, ?_⟩, ?_, ?_⟩
  · intro f y df Ψ_ext hf
    exact hf.add_const Ψ_ext
  · intro g L Ψ_ext hL hΨ hint
    have hsplit : (fun x => -(g x + Ψ_ext)) = (fun x => (-g x) + (-Ψ_ext)) := by
      ext x; ring
    have hneg : IntervalIntegrable (fun x => -g x) MeasureTheory.volume (-L) L := hint.neg
    rw [hsplit, intervalIntegral.integral_add hneg intervalIntegrable_const,
      intervalIntegral.integral_const, smul_eq_mul]
    have hlen : (L - -L) * -Ψ_ext = -(2 * L * Ψ_ext) := by ring
    rw [hlen]
    have hdrop : 0 < 2 * L * Ψ_ext := by positivity
    exact ⟨by ring, by linarith⟩
  · intro c₁ c₂ c_K A hc₁ hc₂ hcK hA
    have h1 : quadShapiroRatio c₁ c₂ c_K A = c₁ / c_K + (c₂ / c_K) * A := by
      unfold quadShapiroRatio quadShapiroDelay
      field_simp [hcK.ne', hA.ne']
    have h2 : c₁ / c_K < quadShapiroRatio c₁ c₂ c_K A := by
      rw [h1]
      have hpos : 0 < (c₂ / c_K) * A := mul_pos (div_pos hc₂ hcK) hA
      linarith
    have h3 : quadShapiroRatio c₁ c₂ c_K (A / 2) = (quadShapiroRatio c₁ c₂ c_K A + c₁ / c_K) / 2 := by
      unfold quadShapiroRatio quadShapiroDelay
      field_simp [hcK.ne', hA.ne']
      ring
    have h4 : (-1 : ℝ) < quadShapiroDelay c₁ c₂ (-A) / quadShapiroDelay c₁ c₂ A := by
      unfold quadShapiroDelay
      have hden : 0 < c₁ * A + c₂ * A ^ 2 := by positivity
      rw [lt_div_iff₀ hden]
      have hpos : 0 < 2 * c₂ * A ^ 2 := by positivity
      nlinarith
    have h5 : (quadShapiroDelay c₁ c₂ A - quadShapiroDelay c₁ c₂ (-A)) / (2 * c_K * A) = c₁ / c_K := by
      unfold quadShapiroDelay
      field_simp [hcK.ne', hA.ne']
      ring
    exact ⟨h1, h2, h3, h4, h5⟩
  · intro n energy x W σ n₀ α hW hn₀ hsumE hsumEx hsumEx2 hnz
    have hden : (∑ i : Fin n, n₀ * (1 + α * x i) * energy i) = n₀ * W := by
      calc
        (∑ i : Fin n, n₀ * (1 + α * x i) * energy i)
            = n₀ * (∑ i : Fin n, energy i) + n₀ * α * (∑ i : Fin n, energy i * x i) := by
              rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
              congr 1; ext i; ring
        _ = n₀ * W := by rw [hsumE, hsumEx]; ring
    have hnum : (∑ i : Fin n, n₀ * (1 + α * x i) * energy i * x i) = n₀ * α * σ ^ 2 * W := by
      calc
        (∑ i : Fin n, n₀ * (1 + α * x i) * energy i * x i)
            = n₀ * (∑ i : Fin n, energy i * x i) + n₀ * α * (∑ i : Fin n, energy i * x i ^ 2) := by
              rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
              congr 1; ext i; ring
        _ = n₀ * α * σ ^ 2 * W := by rw [hsumEx, hsumEx2]; ring
    have hsite : siteCountCentroid (fun i => n₀ * (1 + α * x i)) energy x = α * σ ^ 2 := by
      unfold siteCountCentroid
      rw [hnum, hden]
      field_simp [hn₀.ne', hW.ne']
    have heul : eulerianVolumeCentroid (fun i => n₀ * (1 + α * x i)) energy x = 0 := by
      unfold eulerianVolumeCentroid
      have hc1 : ∀ i : Fin n, (1 / (n₀ * (1 + α * x i))) * (n₀ * (1 + α * x i)) * energy i * x i =
          energy i * x i := by
        intro i
        rw [one_div_mul_cancel (hnz i), one_mul]
      have hc2 : ∀ i : Fin n, (1 / (n₀ * (1 + α * x i))) * (n₀ * (1 + α * x i)) * energy i =
          energy i := by
        intro i
        rw [one_div_mul_cancel (hnz i), one_mul]
      simp_rw [hc1, hc2]
      rw [hsumEx, zero_div]
    refine ⟨hsite, heul, ?_⟩
    intro hα hσ
    rw [hsite]
    exact mul_pos hα (sq_pos_of_ne_zero hσ.ne')

end Part3ShapiroShortfallDecompositionAndEulerianCure

/-! ##########################################################################################
    PART 4: `.rooted` (`eft_interface_bridged`) MASTER BRIDGE & NON-VACUOUS WITNESS
            WIRING RUNG-0 `SubstrateSpec` + `Module 112` + `Module 113` + PARTS 1–3
    ########################################################################################## -/

section Part4RootedJointVariationalBridge

/-- **Part 4A Master Bridge (`.rooted`, `eft_interface_bridged`):**
Constructively wires ANY Rung-0 `SubstrateSpec S` (`r_4D = 5`, `K_∞ = S.K_4D`, `c_∞ = 5/6`) plus
`Module 112` and `Module 113` directly into all conjuncts proved below:
1. Vacuum living `CliffordCLR` equilibrium (`alignedCliffordCLR_U1 S.η 6 (5/6) S.K_4D = 0`,
   `0 < S.K_4D`, `0 < F_Bessel S.K_4D`) and `Module 113` autonomous cohesive `γ = 1` + `√2`
   thermal amplification vs. exact `1` Frozen null;
2. Zero-tadpole nonnegative cohesive equilibrium free energy (`0 ≤ stabilizedCohesiveCellEnergy`,
   exact `= 0 ↔ V = V₀ e^{(3/2) u}`, simultaneous `∂_V = 0` and `∂_u = 0` at equilibrium),
   3D Maxwell stress symmetry, and rigid-wall box-tension repulsion vs. free-breathing attraction;
3. Anisotropic radial `HOP` finite-ray integral `3 M L / √(L² + b²)` with exact finite-box
   `HasDerivAt` and negative derivative sign, exact `Filter.Tendsto` limit to `3 M` as `L → ∞`,
   zero asymptotic `b`-derivative, and angle-independent linearized isotropic hopping speed
   `directionalHopSpeedSq K_inf Ψ_sim Ψ_sim θ = K_inf (1 + 2 Ψ_sim)` (simulator-signed convention
   matching `Module 112` and `EXP-LP-114`, with explicit `Ψ_pos = -Ψ_sim` conversion);
4. Shapiro shortfall midpoint law `R(A / 2) = (R(A) + c₁ / c_K) / 2`, exact odd cancellation,
   and Eulerian volume-weighted centroid zero-bias law. -/
theorem canonical_living_joint_variational_adjoint_hop_and_shapiro_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) :
    let K_inf := S.K_4D
    alignedCliffordCLR_U1 S.η 6 (5 / 6) K_inf = 0 ∧
    0 < K_inf ∧
    0 < F_Bessel K_inf ∧
    (gammaPPNCohesive (5 / 3) 1 = 1 ∧
      thermalBathAmpFactor K_inf (K_inf / 2) = Real.sqrt 2 ∧
      thermalBathAmpFactor K_inf K_inf = 1) ∧
    (∀ V₀ u V : ℝ, 0 < V₀ → 0 < V →
      0 ≤ stabilizedCohesiveCellEnergy V₀ u V ∧
      (stabilizedCohesiveCellEnergy V₀ u V = 0 ↔ V = V₀ * Real.exp ((3 / 2 : ℝ) * u)) ∧
      stabilizedCohesiveDerivV V₀ u (V₀ * Real.exp ((3 / 2 : ℝ) * u)) = 0 ∧
      stabilizedCohesiveDerivU V₀ u (V₀ * Real.exp ((3 / 2 : ℝ) * u)) = 0) ∧
    (∀ (gp gq ga : Fin 3 → ℝ) (i : Fin 3),
      maxwellStress3D gp gq ga i = maxwellStress3D gq gp ga i) ∧
    (∀ {n : ℕ} (_hn : 0 < n) (G : Matrix (Fin n) (Fin n) ℝ) (κ_v β_eos : ℝ)
        (sA sB uA uB : Fin n → ℝ) (E_shear : ℝ),
      0 < κ_v → β_eos ≠ 0 → G.IsSymm →
      ((∑ i : Fin n, sA i * ∑ j : Fin n, G i j * sB j) <
          rigidWallBoxTensionBinding κ_v β_eos uA uB →
        0 < rigidWallTotalBinding G κ_v β_eos sA sB uA uB) ∧
      (E_shear < (∑ i : Fin n, sA i * ∑ j : Fin n, G i j * sB j) →
        breathingTotalBinding G sA sB E_shear < 0)) ∧
    (∀ M L b Ψ_sim θ : ℝ, 0 < M → 0 < L → 0 < b →
      (∫ x in (-L)..L, anisoHopDelayIntegrand M b x) = anisoHopFiniteRayDelay M L b ∧
      HasDerivAt (fun y => anisoHopFiniteRayDelay M L y)
        (-(3 * M * L * b) / (Real.sqrt (L ^ 2 + b ^ 2)) ^ 3) b ∧
      -(3 * M * L * b) / (Real.sqrt (L ^ 2 + b ^ 2)) ^ 3 < 0 ∧
      Filter.Tendsto (fun L' : ℝ => anisoHopFiniteRayDelay M L' b) Filter.atTop (nhds (3 * M)) ∧
      HasDerivAt (fun _ : ℝ => 3 * M) 0 b ∧
      directionalHopSpeedSq K_inf Ψ_sim Ψ_sim θ = K_inf * (1 + 2 * Ψ_sim) ∧
      directionalHopSpeedSq K_inf (-Ψ_sim) (-Ψ_sim) θ = K_inf * (1 - 2 * Ψ_sim)) ∧
    (∀ c₁ c₂ c_K A : ℝ, 0 < c₁ → 0 < c₂ → 0 < c_K → 0 < A →
      quadShapiroRatio c₁ c₂ c_K (A / 2) = (quadShapiroRatio c₁ c₂ c_K A + c₁ / c_K) / 2 ∧
      (quadShapiroDelay c₁ c₂ A - quadShapiroDelay c₁ c₂ (-A)) / (2 * c_K * A) = c₁ / c_K) ∧
    (∀ {n : ℕ} (energy x : Fin n → ℝ) (W σ n₀ α : ℝ),
      0 < W → 0 < n₀ →
      (∑ i : Fin n, energy i) = W →
      (∑ i : Fin n, energy i * x i) = 0 →
      (∑ i : Fin n, energy i * x i ^ 2) = σ ^ 2 * W →
      (∀ i : Fin n, n₀ * (1 + α * x i) ≠ 0) →
      eulerianVolumeCentroid (fun i => n₀ * (1 + α * x i)) energy x = 0) := by
  have h113 := canonical_autonomous_single_graph_self_gravitation_bridge S hr4
  dsimp only at h113 ⊢
  obtain ⟨hvac, hKpos, hFpos, _, ⟨hgam1, _⟩, _, _, ⟨hamp, _, hfroz⟩, _⟩ := h113
  have h1 := joint_variational_adjoint_box_tension_and_breathing_binding_law
  have h2 := anisotropic_radial_hop_zero_bending_nogo_and_isotropic_fluid_cure_law
  have h3 := shapiro_shortfall_decomposition_rarefaction_even_bias_and_eulerian_cure_law
  refine ⟨hvac, hKpos, hFpos, ⟨hgam1, hamp, hfroz⟩, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro V₀ u V hV₀ hV
    have hs := h1.1 V₀ u V hV₀ hV
    exact ⟨hs.1, hs.2.1, hs.2.2.2.2.1, hs.2.2.2.2.2⟩
  · intro gp gq ga i
    exact (h1.2.1.2 1 gp gq ga (fun _ => 0)).2 i
  · intro n hn G κ_v β_eos sA sB uA uB E_shear hκ hβ hGsym
    have hb := h1.2.2 hn G κ_v β_eos sA sB uA uB (fun _ => 0) hκ hβ hGsym
    exact ⟨hb.2.2.2.2.1, hb.2.2.2.2.2 E_shear⟩
  · intro M L b Ψ_sim θ hM hL hb
    have ha := h2.2.1 M L b hM hL hb
    have hi := h2.2.2 S.K_4D Ψ_sim θ
    exact ⟨ha.1, ha.2.1, ha.2.2.1, ha.2.2.2.1, ha.2.2.2.2, hi.1, hi.2⟩
  · intro c₁ c₂ c_K A hc₁ hc₂ hcK hA
    have hs := h3.2.1 c₁ c₂ c_K A hc₁ hc₂ hcK hA
    exact ⟨hs.2.2.1, hs.2.2.2.2⟩
  · intro n energy x W σ n₀ α hW hn₀ hE hEx hEx2 hnz
    exact (h3.2.2 energy x W σ n₀ α hW hn₀ hE hEx hEx2 hnz).2.1

/-- **Part 4B Non-Vacuous Witness (`.rooted`, `eft_interface_bridged`):**
Constructive non-vacuous existence witness projecting the core substrate, vacuum `CliffordCLR`,
stabilized cohesive equilibrium at `(1, 0, 1)`, and simulator-signed isotropic linearized hopping
speed conjuncts from `canonical_living_joint_variational_adjoint_hop_and_shapiro_bridge` on
`canonicalSubstrate_exists` (`r_4D = 5, r_5D = 7`). -/
theorem canonical_living_joint_variational_adjoint_hop_and_shapiro_witness :
    ∃ S : SubstrateSpec,
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
      0 < S.K_4D ∧
      0 < F_Bessel S.K_4D ∧
      gammaPPNCohesive (5 / 3) 1 = 1 ∧
      stabilizedCohesiveCellEnergy 1 0 1 = 0 ∧
      stabilizedCohesiveDerivU 1 0 1 = 0 ∧
      (∀ Ψ_sim θ : ℝ, directionalHopSpeedSq S.K_4D Ψ_sim Ψ_sim θ = S.K_4D * (1 + 2 * Ψ_sim)) := by
  obtain ⟨S, hr4, hr5, _, _⟩ := canonicalSubstrate_exists
  have hbr := canonical_living_joint_variational_adjoint_hop_and_shapiro_bridge S hr4
  dsimp only at hbr
  obtain ⟨hvac, hKpos, hFpos, ⟨hgam1, _, _⟩, hstab, _, _, hhop, _, _⟩ := hbr
  have hs0 := hstab 1 0 1 one_pos one_pos
  have he0 : (1 : ℝ) * Real.exp ((3 / 2 : ℝ) * 0) = 1 := by norm_num
  have hE0 : stabilizedCohesiveCellEnergy 1 0 1 = 0 := hs0.2.1.mpr he0.symm
  have hdU0 : stabilizedCohesiveDerivU 1 0 1 = 0 := by simpa [he0] using hs0.2.2.2
  refine ⟨S, hr4, hr5, hvac, hKpos, hFpos, hgam1, hE0, hdU0, ?_⟩
  intro Ψ_sim θ
  exact (hhop 1 1 1 Ψ_sim θ one_pos one_pos one_pos).2.2.2.2.2.1

end Part4RootedJointVariationalBridge

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 114)
    ########################################################################################## -/

section RegisteredNodes

def node_joint_variational_adjoint_box_tension_and_breathing_binding_law : NodeMeta :=
  { decl := ``joint_variational_adjoint_box_tension_and_breathing_binding_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{HasDerivAt, Real.rpow_mul, Finset.sum_add_distrib, Finset.sum_comm, ring}, Mod113.{singleGraphTwoBodyBinding}",
      "MODEL: zero-tadpole nonnegative cohesive equilibrium energy e_coh^stab(u, V), finite-dimensional symmetric field operator M with discrete adjoint lambda, 3D P1-FEM tetrahedral Maxwell stress contraction, rigid-wall volume-clamped box-tension energy, and free-breathing P_ext = 0 binding",
      "SCOPE: proves directly in the registered headline (1A) global nonnegativity e_coh^stab >= 0, exact zero characterization V = V_0 exp(3u/2), and simultaneous vanishing of d/dV and d/du at equilibrium; (1B) exact linearized discrete adjoint implicit-field gradient identity and exact symmetric 3D P1-FEM Maxwell stress tensor contraction; and (1C) exact orthogonal decomposition under rigid-wall volume clamping sum v_i = 0 forcing strictly repulsive two-body box-tension cross-term (kappa_v beta^2 / n)(sum u_A)(sum u_B) > 0 vs. free-breathing P_ext = 0 binding restoration (< 0 whenever E_shear < <s_A, G s_B>). HARD BOUNDARY: finite-dimensional algebraic and variational laws; 3D Delaunay joint L-BFGS-B equilibrium optimization is audited empirically in EXP-LP-114"
    ],
    title := "PART 1 (MOD 114) — ZERO-TADPOLE COHESIVE ENERGY, DISCRETE ADJOINT + MAXWELL STRESS & BREATHING BINDING",
    paper := "Foundation/Rung2_Matter_3D/LivingJointVariationalAdjointAnisotropicHopAndShapiroLaw.lean (Module 114, Part 1)" }

def node_anisotropic_radial_hop_zero_bending_nogo_and_isotropic_fluid_cure_law : NodeMeta :=
  { decl := ``anisotropic_radial_hop_zero_bending_nogo_and_isotropic_fluid_cure_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{HasDerivAt, intervalIntegral.integral_eq_sub_of_hasDerivAt, Filter.Tendsto, Real.cos_sq_add_sin_sq}",
      "MODEL: 3D pure-radial constant inward shift u_r = -(3/2) M with zero radial strain and purely tangential strain eps_tt = -(3/2) M / r, finite-ray tangential-strain HOP path integral, and axisymmetric directional HOP speed squared under signed contraction potential Psi_sim = (1/3) log(V/V_0) (< 0 in well)",
      "SCOPE: proves directly in the registered headline (2A) exact 3D divergence closure 0 + 2 eps_tt = -3 M / r; (2B) exact finite-ray FTC integral 3 M L / sqrt(L^2 + b^2) with exact HasDerivAt and negative derivative sign (finite-box anti-bending), explicit Filter.Tendsto limit to 3 M as L -> +infty, and identically zero asymptotic b-derivative; and (2C) exact angle-independent first-order isotropic speed K(1 + 2 Psi_sim) matching the linearization of K exp(2 Psi_sim) (plus explicit Psi_pos = -Psi_sim conversion). HARD BOUNDARY: continuum ray-integral and linearized edge-covariance tensor laws (does not alone prove the nonlinear exponential law or full doubled bending/delay); 3D Delaunay matched-connectivity HOP anisotropy and prescribed isotropic-covariance fluid HOP are audited empirically in EXP-LP-114 R2"
    ],
    title := "PART 2 (MOD 114) — ANISOTROPIC RADIAL `HOP` ZERO-BENDING NO-GO & ISOTROPIC FLUID CURE",
    paper := "Foundation/Rung2_Matter_3D/LivingJointVariationalAdjointAnisotropicHopAndShapiroLaw.lean (Module 114, Part 2)" }

def node_shapiro_shortfall_decomposition_rarefaction_even_bias_and_eulerian_cure_law : NodeMeta :=
  { decl := ``shapiro_shortfall_decomposition_rarefaction_even_bias_and_eulerian_cure_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{HasDerivAt, intervalIntegral.integral_add, Finset.sum_add_distrib, field_simp}",
      "MODEL: constant fixed-box exterior rarefaction shift Psi_ext > 0, quadratic even-in-source Shapiro delay c_1 A + c_2 A^2, and unweighted site-count vs. volume-weighted Eulerian packet centroids under linear vertex density n_0(1 + alpha x)",
      "SCOPE: proves directly in the registered headline (3A) exact bending-gradient invariance alongside strict 2 L Psi_ext Shapiro delay reduction under any positive relative exterior rarefaction shift Psi_ext; (3B) exact linear-in-A ratio drift, exact half-amplitude midpoint law R(A/2) = (R(A) + R_odd)/2, strict anti-source asymmetry > -1, and exact odd cancellation recovering R_odd; and (3C) exact +alpha sigma^2 site-count centroid bias vs. exact 0 bias for volume-weighted Eulerian readout. HARD BOUNDARY: continuum and discrete moment laws; full 2x2x2 separation of boundary, Eulerian wave-operator inertia dynamics, and centroid-readout weighting is audited empirically in EXP-LP-114 R2"
    ],
    title := "PART 3 (MOD 114) — SHAPIRO SHORTFALL DECOMPOSITION (RAREFACTION, O(A^2) MIDPOINT, EULERIAN CENTROID)",
    paper := "Foundation/Rung2_Matter_3D/LivingJointVariationalAdjointAnisotropicHopAndShapiroLaw.lean (Module 114, Part 3)" }

def node_canonical_living_joint_variational_adjoint_hop_and_shapiro_bridge : NodeMeta :=
  { decl := ``canonical_living_joint_variational_adjoint_hop_and_shapiro_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{SubstrateSpec}, Mod76.{alignedCliffordCLR_U1}, Mod47.{F_Bessel}, Mod113.{canonical_autonomous_single_graph_self_gravitation_bridge}, Part1-Part3",
      "MODEL: Rung-0 SubstrateSpec S (r_4D = 5, K_inf = S.K_4D) wired to Module 113 cohesive gamma = 1 & thermal amplification, zero-tadpole nonnegative cohesive free energy, rigid-wall box-tension repulsion vs. free-breathing attraction, anisotropic HOP zero-bending FTC integral vs. isotropic fluid cure, and quadratic Shapiro midpoint + odd-extraction identities",
      "SCOPE: constructively instantiates any Rung-0 SubstrateSpec S (r_4D = 5) across all conjuncts proved directly in the headline. HARD BOUNDARY (eft_interface_bridged): conditional formal interface for Target 3C-1b — does NOT derive Delta Gamma = 2/3 from non-perturbative 4D CDT (Target 3C-2) and does NOT dynamically derive Lambda_obs (Target 3C-3)"
    ],
    title := "PART 4A (MOD 114) — `.rooted` JOINT ADJOINT, ANISOTROPIC `HOP` & SHAPIRO BRIDGE (`eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingJointVariationalAdjointAnisotropicHopAndShapiroLaw.lean (Module 114, Part 4)" }

def node_canonical_living_joint_variational_adjoint_hop_and_shapiro_witness : NodeMeta :=
  { decl := ``canonical_living_joint_variational_adjoint_hop_and_shapiro_witness,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{canonicalSubstrate_exists}, Part4.{canonical_living_joint_variational_adjoint_hop_and_shapiro_bridge}",
      "MODEL: non-vacuous instantiation of Part 4A on canonicalSubstrate_exists (r_4D = 5, r_5D = 7)",
      "SCOPE: certifies non-vacuously inside the Lean 4 kernel the existence of a Rung-0 SubstrateSpec S with vacuum CliffordCLR equilibrium, F_Bessel(K_inf) > 0, cohesive gamma = 1, zero-tadpole stabilized cohesive equilibrium at (1, 0, 1), and angle-independent simulator-signed linearized isotropic HOP speed K_inf (1 + 2 Psi_sim) (projected core witness from Part 4A). HARD BOUNDARY (eft_interface_bridged): conditional existence witness only; non-perturbative 4D CDT criticality and Lambda_obs remain explicitly open"
    ],
    title := "PART 4B (MOD 114) — NON-VACUOUS JOINT ADJOINT, `HOP` & SHAPIRO WITNESS (`.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingJointVariationalAdjointAnisotropicHopAndShapiroLaw.lean (Module 114, Part 4)" }

end RegisteredNodes

end

end Foundation.Rung2.LivingJointVariationalAdjointAnisotropicHopAndShapiroLaw
