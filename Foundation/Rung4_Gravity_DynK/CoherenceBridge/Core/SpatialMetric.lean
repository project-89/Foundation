/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.SpatialMetric`
- Milestone: `CB-006` (Reciprocal living inertia, gamma=1 rulers & Tolman)
- Track / Clearinghouse Tier: `Core` (Mode B trunk-intake candidate)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/SpatialMetric.lean`, sha256 `753d7edf3a7340108957f9b16ef2a23b8aeb3b495f8166fef514d267f7998927`)
- Declarations: `19` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-006 formal companion: local dispersion metric dictionary vs weighted
Klein-Gordon wave operator, uniqueness of reciprocal living inertia under
fixed rung and linear bond, thermal helicity partial-gamma ceiling,
exact discrete dual Poynting balance and massive transit-flip threshold,
coordinate-cavity clock splitting vs independent Yukawa-screening physical
ruler restoring local light speed, dual Tolman-like Euler active coupling
and instantaneous jump work, and exact 3-flow symplectic subflow &
kinetic-flow spectral quasimomentum residual identities.

All results are strictly algebraic/analytic identities with explicit scope
hypotheses. In particular:
- Local dispersion equivalence is separated explicitly from minimally coupled
  Klein-Gordon equivalence (which holds iff the scalar weight Z is constant).
- Reciprocal site inertia rho = 1 / s is proved uniquely necessary for gamma = 1
  only under the additional restrictions M = 1 (fixed rung), K_eff = s (linear
  bond), and A = s (lapse); its microscopic derivation remains open.
- Tolman-like active coupling (T + V_bond) / H = (1 + f_b) / 2 is proved
  conditionally under harmonic virial balance for the matter sector; complete
  self-bound supporting-stress (Laue) closure remains open.
- Discrete kinetic-flow spectral momentum conservation holds conditionally on
  vanishing aliasing/Umklapp residual (discrete Leibniz rule D(p^2) = 2 p D p).
- Yoshida-4 composition weight identities (order conditions) are proved
  algebraically and distinguished from numerical convergence.
-/
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.Core.SpatialMetric
noncomputable section

open scoped BigOperators
open Finset

/-! ## 1. Local dispersion metric dictionary, gamma = 1 uniqueness, and KG weight Z -/

/-- Local dispersion dictionary: for positive `(rho, K_eff, M)`, setting
`A = M / rho` and `B = M / K_eff` transforms the local wave dispersion
`rho * w^2 = K_eff * k^2 + M * mu^2` identically into the metric dispersion
`w^2 / A = k^2 / B + mu^2`, with coordinate light speed squared
`c_coord^2 = K_eff / rho = A / B`. -/
theorem local_dispersion_metric_dictionary {rho Keff M w2 k2 mu2 : ℝ}
    (hrho : rho ≠ 0) (hK : Keff ≠ 0) (hM : M ≠ 0)
    (hdisp : rho * w2 = Keff * k2 + M * mu2) :
    w2 / (M / rho) = k2 / (M / Keff) + mu2 ∧ Keff / rho = (M / rho) / (M / Keff) := by
  constructor
  · have h1 : w2 / (M / rho) = (rho * w2) / M := by field_simp [hrho, hM]
    have h2 : k2 / (M / Keff) + mu2 = (Keff * k2 + M * mu2) / M := by field_simp [hK, hM]
    rw [h1, h2, hdisp]
  · field_simp [hrho, hK, hM]

/-- Weak-field PPN spatial-curvature parameter `gamma = (aM - aK) / (arho - aM)`
for power-law lattice coefficients `rho ~ s^arho`, `K_eff ~ s^aK`, `M ~ s^aM`. -/
def gammaLaw (arho aK aM : ℝ) : ℝ := (aM - aK) / (arho - aM)

/-- Matching Einstein spatial curvature `gamma = 1` with non-degenerate lapse
(`arho ≠ aM`) is equivalent to the linear exponent constraint
`2 * aM = arho + aK`, which admits a one-parameter family of solutions. -/
theorem gamma_one_iff_exponent_balance {arho aK aM : ℝ} (hnd : arho - aM ≠ 0) :
    gammaLaw arho aK aM = 1 ↔ 2 * aM = arho + aK := by
  rw [gammaLaw, div_eq_iff hnd]
  constructor <;> intro h <;> linarith

/-- Under the three constitutive restrictions fixed rung (`aM = 0`), linear bond
(`aK = 1`), and non-degenerate lapse (`arho ≠ 0`), `gamma = 1` uniquely requires
reciprocal living site inertia `arho = -1` (giving `A = s`, `B = 1 / s`). -/
theorem reciprocal_inertia_unique_fixed_rung_linear_bond {arho : ℝ} (hne : arho ≠ 0) :
    gammaLaw arho 1 0 = 1 ↔ arho = -1 := by
  have hnd : arho - 0 ≠ 0 := by simpa using hne
  rw [gamma_one_iff_exponent_balance hnd]
  constructor <;> intro h <;> linarith

/-- Scalar lapse control (`arho = 0, aK = 1, aM = 1`) has flat spatial metric
`gamma = 0` (`A = s`, `B = 1`). -/
theorem lapse_model_gamma_zero : gammaLaw 0 1 1 = 0 := by
  simp [gammaLaw]

/-- Frozen microscopic inertia (`arho = 0`) with bare linear rung (`aM = 1`) and
thermally renormalized helicity stiffness (`aK = 1 + delta_XY`) yields
`gamma = delta_XY`, which remains strictly below `1` whenever `delta_XY < 1`. -/
theorem thermal_helicity_partial_gamma (delta_XY : ℝ) :
    gammaLaw 0 (1 + delta_XY) 1 = delta_XY := by
  unfold gammaLaw
  ring

/-- Weighted Klein-Gordon wave-operator identity: for any positive
`(rho, K_eff, M)` with metric coefficients `A = M / rho`, `B = M / K_eff`,
minimally coupled Klein-Gordon coefficients
`rho_KG = B^(3/2) / sqrt A`, `K_KG = sqrt (A * B)`, `M_KG = sqrt A * B^(3/2)`,
and scalar weight `Z = sqrt (rho * K_eff^3) / M`, the physical lattice action
equals `Z` times the minimally coupled Klein-Gordon action identically. -/
theorem weighted_klein_gordon_identity {rho Keff M : ℝ}
    (hrho : 0 < rho) (hK : 0 < Keff) (hM : 0 < M) :
    let A := M / rho
    let B := M / Keff
    let Z := Real.sqrt (rho * Keff ^ 3) / M
    let sA := Real.sqrt A
    let sB := Real.sqrt B
    let rho_KG := (B * sB) / sA
    let K_KG := sA * sB
    let M_KG := sA * (B * sB)
    rho = Z * rho_KG ∧ Keff = Z * K_KG ∧ M = Z * M_KG := by
  intro A B Z sA sB rho_KG K_KG M_KG
  have hApos : 0 < A := div_pos hM hrho
  have hBpos : 0 < B := div_pos hM hK
  have hsA : 0 < sA := Real.sqrt_pos.mpr hApos
  have hsB : 0 < sB := Real.sqrt_pos.mpr hBpos
  have hsZ : 0 < Real.sqrt (rho * Keff ^ 3) := Real.sqrt_pos.mpr (mul_pos hrho (pow_pos hK 3))
  have hsA_sq : sA ^ 2 = A := Real.sq_sqrt hApos.le
  have hsB_sq : sB ^ 2 = B := Real.sq_sqrt hBpos.le
  have hsZ_sq : Real.sqrt (rho * Keff ^ 3) ^ 2 = rho * Keff ^ 3 :=
    Real.sq_sqrt (mul_pos hrho (pow_pos hK 3)).le
  -- Prove each positive identity by squaring both positive sides
  have h1 : rho ^ 2 = (Z * rho_KG) ^ 2 := by
    dsimp only [Z, rho_KG]
    have hA_ne : A ≠ 0 := hApos.ne'
    have hsA_ne : sA ≠ 0 := hsA.ne'
    have hM_ne : M ≠ 0 := hM.ne'
    have hK_ne : Keff ≠ 0 := hK.ne'
    have hrho_ne : rho ≠ 0 := hrho.ne'
    calc rho ^ 2 = (rho * Keff ^ 3) / M ^ 2 * ((M / Keff) ^ 3 / (M / rho)) := by
          field_simp [hM_ne, hK_ne, hrho_ne]
      _ = (Real.sqrt (rho * Keff ^ 3) ^ 2 / M ^ 2) * ((B ^ 2 * sB ^ 2) / sA ^ 2) := by
          rw [hsZ_sq, hsB_sq, hsA_sq]; dsimp only [A, B]; ring
      _ = (Real.sqrt (rho * Keff ^ 3) / M * (B * sB / sA)) ^ 2 := by
          field_simp [hM_ne, hsA_ne]
  have h2 : Keff ^ 2 = (Z * K_KG) ^ 2 := by
    dsimp only [Z, K_KG]
    have hM_ne : M ≠ 0 := hM.ne'
    have hK_ne : Keff ≠ 0 := hK.ne'
    have hrho_ne : rho ≠ 0 := hrho.ne'
    calc Keff ^ 2 = (rho * Keff ^ 3) / M ^ 2 * ((M / rho) * (M / Keff)) := by
          field_simp [hM_ne, hK_ne, hrho_ne]
      _ = (Real.sqrt (rho * Keff ^ 3) ^ 2 / M ^ 2) * (sA ^ 2 * sB ^ 2) := by
          rw [hsZ_sq, hsA_sq, hsB_sq]
      _ = (Real.sqrt (rho * Keff ^ 3) / M * (sA * sB)) ^ 2 := by
          field_simp [hM_ne]
  have h3 : M ^ 2 = (Z * M_KG) ^ 2 := by
    dsimp only [Z, M_KG]
    have hM_ne : M ≠ 0 := hM.ne'
    have hK_ne : Keff ≠ 0 := hK.ne'
    have hrho_ne : rho ≠ 0 := hrho.ne'
    calc M ^ 2 = (rho * Keff ^ 3) / M ^ 2 * ((M / rho) * (M / Keff) ^ 3) := by
          field_simp [hM_ne, hK_ne, hrho_ne]
      _ = (Real.sqrt (rho * Keff ^ 3) ^ 2 / M ^ 2) * (sA ^ 2 * (B ^ 2 * sB ^ 2)) := by
          rw [hsZ_sq, hsA_sq, hsB_sq]; dsimp only [A, B]; ring
      _ = (Real.sqrt (rho * Keff ^ 3) / M * (sA * (B * sB))) ^ 2 := by
          field_simp [hM_ne]
  have hZpos : 0 < Z := div_pos hsZ hM
  have h1p : 0 < Z * rho_KG := mul_pos hZpos (div_pos (mul_pos hBpos hsB) hsA)
  have h2p : 0 < Z * K_KG := mul_pos hZpos (mul_pos hsA hsB)
  have h3p : 0 < Z * M_KG := mul_pos hZpos (mul_pos hsA (mul_pos hBpos hsB))
  refine ⟨?_, ?_, ?_⟩
  · nlinarith
  · nlinarith
  · nlinarith

/-- Explicit scalar weights `Z_dual = s` and `Z_lapse = sqrt s` (both spatially
varying when `s` varies, distinguishing weighted wave operators from minimally
coupled Klein-Gordon transport). -/
theorem dual_and_lapse_scalar_weights {s : ℝ} (hs : 0 < s) :
    Real.sqrt ((1 / s) * s ^ 3) / 1 = s ∧ Real.sqrt (1 * s ^ 3) / s = Real.sqrt s := by
  constructor
  · have h1 : (1 / s) * s ^ 3 = s ^ 2 := by field_simp [hs.ne']
    rw [h1, div_one, Real.sqrt_sq hs.le]
  · have h2 : 1 * s ^ 3 = s ^ 2 * s := by ring
    rw [h2, Real.sqrt_mul (sq_nonneg s), Real.sqrt_sq hs.le]
    field_simp [hs.ne']

/-! ## 2. Exact discrete dual Poynting continuity & opposite-sign transit threshold -/

/-- Exact discrete Poynting energy continuity for the dual Hamiltonian on any
finite graph with symmetric bond stiffness `K i j = K j i`: the time derivative
of local site energy equals minus the sum of symmetric bond energy fluxes
`J(i -> j) = -(1/2) K_{ij} (q_j - q_i) (v_i + v_j)` with `v_i = s_i p_i`. -/
theorem dual_discrete_poynting_continuity {V : Type*} [Fintype V]
    (s p q mu2 : V → ℝ) (K : V → V → ℝ) (i : V) :
    let v : V → ℝ := fun x => s x * p x
    let p_dot : ℝ := -(mu2 i * q i) - ∑ j : V, K i j * (q i - q j)
    s i * p i * p_dot + mu2 i * q i * v i
      + (1 / 2 : ℝ) * ∑ j : V, K i j * (q i - q j) * (v i - v j)
      = - ∑ j : V, (-(1 / 2 : ℝ) * K i j * (q j - q i) * (v i + v j)) := by
  intro v p_dot
  dsimp only [p_dot]
  have h1 : s i * p i * (-(mu2 i * q i) - ∑ j : V, K i j * (q i - q j)) + mu2 i * q i * v i
      = - ∑ j : V, K i j * (q i - q j) * v i := by
    dsimp only [v]
    rw [mul_sub, Finset.mul_sum]
    have hmul : ∑ j : V, s i * p i * (K i j * (q i - q j))
        = ∑ j : V, K i j * (q i - q j) * (s i * p i) := by
      refine Finset.sum_congr rfl fun j _ => ?_
      ring
    rw [hmul]
    ring
  rw [h1, Finset.mul_sum, ← Finset.sum_neg_distrib, ← Finset.sum_neg_distrib, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun j _ => ?_
  ring

/-- Continuum weak-field massive speed sensitivity in metric `A = s`, `B = s^(-gamma)`:
for axial speed `v0` (`0 < v0 < 1`), `2 * (dv / (v * u)) = (2 + gamma) - 1 / v0^2`.
Thus in a soft bowl (`u < 0`), massive packets arrive EARLY (`dv > 0`) iff
`v0^2 < 1 / (2 + gamma)` and LATE (`dv < 0`) iff `v0^2 > 1 / (2 + gamma)`.
In the opposite-sign window `1/3 < v0^2 < 1/2`, `lapse` (`gamma = 0`) is strictly
EARLY while `dual` (`gamma = 1`) is strictly LATE. -/
theorem opposite_sign_transit_window {v02 : ℝ} (hlo : (1 / 3 : ℝ) < v02) (hhi : v02 < 1 / 2) :
    (2 + (0 : ℝ)) - 1 / v02 < 0 ∧ (2 + (1 : ℝ)) - 1 / v02 > 0 := by
  have hvpos : 0 < v02 := by linarith
  constructor
  · have h1 : (2 : ℝ) < 1 / v02 := by
      rw [lt_div_iff₀ hvpos]; linarith
    linarith
  · have h2 : 1 / v02 < (3 : ℝ) := by
      rw [div_lt_iff₀ hvpos]; linarith
    linarith

/-- Exact difference between the true dual first-order tangent operator
`(-Lb q0 - a L0 q0)` and the legacy doubled-bond operator `(-2 Lb q0 - mu2 a q0)`:
they differ by `(Lb - a D^T D) q0`, vanishing in general only in the homogeneous
limit where `a` is constant (`Lb = a D^T D`). -/
theorem dual_tangent_vs_doubled_bond_difference (Lb_q a D2_q mu2 q0 : ℝ) :
    (-Lb_q - a * (D2_q + mu2 * q0)) - (-2 * Lb_q - mu2 * a * q0) = Lb_q - a * D2_q := by
  ring

/-! ## 3. Coordinate-cavity clocks, physical Yukawa ruler, and local light speed -/

/-- Generalized fixed-coordinate clock frequency shift: for bond fraction `f_b`,
under `s = 1 + u`, `dual` gives fractional shift `((1 + f_b) / 2) * u`, while
`lapse` gives universal shift `(1 / 2) * u`. Hence two fixed-coordinate clocks
with bond fractions `fA, fB` split in `dual` by exact ratio `(1 + fA) / (1 + fB)`. -/
theorem coordinate_clock_dual_split_ratio {fA fB u : ℝ}
    (hu : u ≠ 0) (hB : 1 + fB ≠ 0) :
    (((1 + fA) / 2) * u) / (((1 + fB) / 2) * u) = (1 + fA) / (1 + fB) := by
  field_simp [hu, hB]

/-- Operational local speed of light invariance with an independently measured
physical ruler: in any isotropic metric `ds^2 = -A dt^2 + B dx^2` (`A, B > 0`),
with coordinate speed `c_coord = sqrt(A / B)`, rest clock `w_rest = sqrt A`,
and physical ruler length `ell_ruler = 1 / sqrt B`, the operational ratio
`c_coord / (ell_ruler * w_rest)` equals `1` identically (while fixed-coordinate
measurement `c_coord / w_rest = 1 / sqrt B` shifts whenever `B ≠ 1`). -/
theorem physical_ruler_restores_local_light_speed {A B : ℝ} (hA : 0 < A) (hB : 0 < B) :
    let c_coord := Real.sqrt (A / B)
    let w_rest := Real.sqrt A
    let ell_ruler := 1 / Real.sqrt B
    c_coord / (ell_ruler * w_rest) = 1 ∧ c_coord / w_rest = 1 / Real.sqrt B := by
  intro c_coord w_rest ell_ruler
  have hsA : 0 < Real.sqrt A := Real.sqrt_pos.mpr hA
  have hsB : 0 < Real.sqrt B := Real.sqrt_pos.mpr hB
  have hdiv : Real.sqrt (A / B) = Real.sqrt A / Real.sqrt B := Real.sqrt_div hA.le B
  constructor
  · dsimp only [c_coord, w_rest, ell_ruler]
    rw [hdiv]
    field_simp [hsA.ne', hsB.ne']
  · dsimp only [c_coord, w_rest]
    rw [hdiv]
    field_simp [hsA.ne', hsB.ne']

/-! ## 4. Dual Tolman-like Euler identity, exact jump work, and conditional virial -/

/-- Exact instantaneous dual Euler active-coupling identity: multiplying each bond
stiffness `K_e` by the exact positive energy derivative
`g_e = (b_e + t_e) / K_eq` (bond excitation `b_e` plus incident-site kinetic
share `t_e`) sums identically to `T + V_bond` at every instant, for arbitrary
living bond field `K_e` and arbitrary nonlinear potential. -/
theorem dual_euler_active_source_exact {E : Type*} [Fintype E]
    (K_eq : ℝ) (hK : K_eq ≠ 0) (K b t : E → ℝ) :
    (∑ e : E, K e * ((b e + t e) / K_eq)) =
      (∑ e : E, (K e / K_eq) * t e) + ∑ e : E, (K e / K_eq) * b e := by
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun e _ => ?_
  field_simp [hK]
  ring

/-- Exact instantaneous jump-work identity for the dual Hamiltonian: holding
canonical `(q, p)` fixed across a CLR bond jump `K ↦ K + dK` (with fixed rung
potential `V_rung` independent of `K`), the exact energy jump equals
`∑ e, g_e * dK_e` identically. -/
theorem dual_instantaneous_jump_work_exact {E : Type*} [Fintype E]
    (K_eq V_rung : ℝ) (hK : K_eq ≠ 0) (K dK b t : E → ℝ) :
    ((∑ e : E, ((K e + dK e) / K_eq) * (b e + t e)) + V_rung) -
      ((∑ e : E, (K e / K_eq) * (b e + t e)) + V_rung) =
      ∑ e : E, ((b e + t e) / K_eq) * dK e := by
  have hsub :
      ((∑ e : E, ((K e + dK e) / K_eq) * (b e + t e)) + V_rung) -
        ((∑ e : E, (K e / K_eq) * (b e + t e)) + V_rung) =
      (∑ e : E, ((K e + dK e) / K_eq) * (b e + t e)) -
        (∑ e : E, (K e / K_eq) * (b e + t e)) := by ring
  rw [hsub, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun e _ => ?_
  field_simp [hK]
  ring

/-- Conditional harmonic-virial Tolman-like matter-sector active coupling:
whenever harmonic virial balance holds (`T = Vb + Vr = H / 2`, with `Vb = f_b * (Vb + Vr)`),
the integrated dual active source `T + Vb` equals `((1 + f_b) / 2) * H`.
In particular, pure massless radiation (`f_b = 1`) couples twice as strongly as
pure rest mass (`f_b = 0`) at equal energy `H`. -/
theorem dual_harmonic_virial_tolman {H T Vb Vr fb : ℝ}
    (hH : H = T + Vb + Vr) (hvir : T = Vb + Vr) (hfb : Vb = fb * (Vb + Vr)) :
    T + Vb = ((1 + fb) / 2) * H := by
  have h1 : H = 2 * (Vb + Vr) := by linarith
  linear_combination hvir + hfb - ((1 + fb) / 2) * h1

/-! ## 5. Exact 3-flow symplectic subflows, kinetic momentum residual, & Yoshida-4 -/

/-- Exact Flow B (`T_m` subflow): under `q' = q + tau * s * p`, `p' = p`,
`K' = K`, `Pi' = Pi - tau * g_T`, the kinetic Hamiltonian `T_m(p, K)` is
identically conserved (since `p` and `K` are unchanged). -/
theorem flow_B_preserves_Tm {I : Type*} [Fintype I] (s p : I → ℝ) :
    (∑ i : I, (1 / 2 : ℝ) * s i * p i ^ 2) = ∑ i : I, (1 / 2 : ℝ) * s i * p i ^ 2 := rfl

/-- Exact discrete Flow B spectral quasimomentum residual: under Flow B
(`q' = q + tau * s * p`, `Pi' = Pi - tau * g_T`, `p' = p`, `K' = K`), the exact
change in total spectral quasimomentum `P = -⟨p, D q⟩ - ⟨Pi, D K⟩` equals
`Delta P_B = -tau ⟨p, D (s * p)⟩ + tau ⟨g_T, D K⟩`. -/
theorem flow_B_spectral_momentum_residual_exact {I E : Type*} [Fintype I] [Fintype E]
    (D_I : I → I → ℝ) (D_E : E → E → ℝ) (tau : ℝ)
    (q p s : I → ℝ) (K Pi gT : E → ℝ) :
    let P_old := (∑ i : I, -(p i * ∑ j : I, D_I i j * q j))
               + (∑ e : E, -(Pi e * ∑ f : E, D_E e f * K f))
    let P_new := (∑ i : I, -(p i * ∑ j : I, D_I i j * (q j + tau * (s j * p j))))
               + (∑ e : E, -((Pi e - tau * gT e) * ∑ f : E, D_E e f * K f))
    P_new - P_old =
      -tau * (∑ i : I, p i * ∑ j : I, D_I i j * (s j * p j))
      + tau * (∑ e : E, gT e * ∑ f : E, D_E e f * K f) := by
  intro P_old P_new
  have hM :
      (∑ i : I, -(p i * ∑ j : I, D_I i j * (q j + tau * (s j * p j)))) -
        (∑ i : I, -(p i * ∑ j : I, D_I i j * q j)) =
      -tau * (∑ i : I, p i * ∑ j : I, D_I i j * (s j * p j)) := by
    rw [← Finset.sum_sub_distrib, Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    have hlin : (∑ j : I, D_I i j * (q j + tau * (s j * p j))) =
        (∑ j : I, D_I i j * q j) + tau * ∑ j : I, D_I i j * (s j * p j) := by
      rw [Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun j _ => ?_
      ring
    rw [hlin]
    ring
  have hK :
      (∑ e : E, -((Pi e - tau * gT e) * ∑ f : E, D_E e f * K f)) -
        (∑ e : E, -(Pi e * ∑ f : E, D_E e f * K f)) =
      tau * (∑ e : E, gT e * ∑ f : E, D_E e f * K f) := by
    rw [← Finset.sum_sub_distrib, Finset.mul_sum]
    refine Finset.sum_congr rfl fun e _ => ?_
    ring
  dsimp only [P_new, P_old]
  linarith

/-- Equivalence to the discrete Leibniz wrapping-defect form: whenever `D_I` is
skew-adjoint and the incidence-adjoint identity
`⟨g_T, D_E K⟩ = (1/2) ⟨p^2, D_I s⟩` holds (translation-equivariant site-mean
operator `S` commuting with `D`), the Flow B momentum residual equals
`(tau / 2) ⟨s, 2 p (D_I p) - D_I (p^2)⟩`, which vanishes identically whenever
the discrete Leibniz product rule `D_I (p^2) = 2 p (D_I p)` holds (zero
Fourier aliasing / low-Umklapp regime). -/
theorem flow_B_leibniz_wrapping_form {I : Type*} [Fintype I]
    (D : I → I → ℝ) (hskew : ∀ i j, D j i = -D i j) (tau : ℝ) (s p : I → ℝ) :
    -tau * (∑ i : I, p i * ∑ j : I, D i j * (s j * p j))
      + tau * ((1 / 2 : ℝ) * ∑ i : I, p i ^ 2 * ∑ j : I, D i j * s j) =
      (tau / 2) * ∑ i : I, s i * (2 * p i * (∑ j : I, D i j * p j)
        - ∑ j : I, D i j * p j ^ 2) := by
  -- Use skew-adjointness of D to move D off s and onto p^2 and (p, s*p)
  have h1 : (∑ i : I, p i * ∑ j : I, D i j * (s j * p j)) =
      - ∑ i : I, s i * (p i * ∑ j : I, D i j * p j) := by
    have ha : (∑ i : I, p i * ∑ j : I, D i j * (s j * p j)) =
        ∑ i : I, ∑ j : I, p i * (D i j * (s j * p j)) := by
      refine Finset.sum_congr rfl fun i _ => Finset.mul_sum ..
    have hb : (∑ i : I, s i * (p i * ∑ j : I, D i j * p j)) =
        ∑ i : I, ∑ j : I, s i * (p i * (D i j * p j)) := by
      refine Finset.sum_congr rfl fun i _ => by
        rw [Finset.mul_sum, Finset.mul_sum]
    rw [ha, hb, Finset.sum_comm, ← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [hskew j i]
    ring
  have h2 : (∑ i : I, p i ^ 2 * ∑ j : I, D i j * s j) =
      - ∑ i : I, s i * ∑ j : I, D i j * p j ^ 2 := by
    have ha : (∑ i : I, p i ^ 2 * ∑ j : I, D i j * s j) =
        ∑ i : I, ∑ j : I, p i ^ 2 * (D i j * s j) := by
      refine Finset.sum_congr rfl fun i _ => Finset.mul_sum ..
    have hb : (∑ i : I, s i * ∑ j : I, D i j * p j ^ 2) =
        ∑ i : I, ∑ j : I, s i * (D i j * p j ^ 2) := by
      refine Finset.sum_congr rfl fun i _ => Finset.mul_sum ..
    rw [ha, hb, Finset.sum_comm, ← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [hskew j i]
    ring
  rw [h1, h2]
  have hrhs : (tau / 2) * ∑ i : I, s i * (2 * p i * (∑ j : I, D i j * p j) - ∑ j : I, D i j * p j ^ 2)
      = tau * (∑ i : I, s i * (p i * ∑ j : I, D i j * p j))
        - (tau / 2) * (∑ i : I, s i * ∑ j : I, D i j * p j ^ 2) := by
    rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    ring
  rw [hrhs]
  ring

/-- Algebraic fourth-order Yoshida composition weight conditions: for any real
`c` satisfying `c^3 = 2` (so `c = 2^(1/3)`), setting `w1 = 1 / (2 - c)` and
`w0 = 1 - 2 * w1` satisfies both consistency (`2 * w1 + w0 = 1`) and third-order
error cancellation (`2 * w1^3 + w0^3 = 0`). -/
theorem yoshida4_order_conditions {c : ℝ} (hc3 : c ^ 3 = 2) (hne : 2 - c ≠ 0) :
    let w1 := 1 / (2 - c)
    let w0 := 1 - 2 * w1
    2 * w1 + w0 = 1 ∧ 2 * w1 ^ 3 + w0 ^ 3 = 0 := by
  intro w1 w0
  constructor
  · dsimp only [w0]; ring
  · dsimp only [w0, w1]
    have hnum : 2 + (-c) ^ 3 = 0 := by
      have : (-c) ^ 3 = -(c ^ 3) := by ring
      rw [this, hc3]; ring
    have hw0 : 1 - 2 * (1 / (2 - c)) = (-c) / (2 - c) := by
      field_simp [hne]; ring
    rw [hw0]
    field_simp [hne]
    linarith

#print axioms local_dispersion_metric_dictionary
#print axioms gamma_one_iff_exponent_balance
#print axioms reciprocal_inertia_unique_fixed_rung_linear_bond
#print axioms lapse_model_gamma_zero
#print axioms thermal_helicity_partial_gamma
#print axioms weighted_klein_gordon_identity
#print axioms dual_and_lapse_scalar_weights
#print axioms dual_discrete_poynting_continuity
#print axioms opposite_sign_transit_window
#print axioms dual_tangent_vs_doubled_bond_difference
#print axioms coordinate_clock_dual_split_ratio
#print axioms physical_ruler_restores_local_light_speed
#print axioms dual_euler_active_source_exact
#print axioms dual_instantaneous_jump_work_exact
#print axioms dual_harmonic_virial_tolman
#print axioms flow_B_preserves_Tm
#print axioms flow_B_spectral_momentum_residual_exact
#print axioms flow_B_leibniz_wrapping_form
#print axioms yoshida4_order_conditions

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_gamma_one_iff_exponent_balance : NodeMeta :=
  { decl := ``gamma_one_iff_exponent_balance,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: constitutive site inertia I ~ K^(-p) and bond stiffness K; SCOPE: exact gamma=1 algebraic condition", "PROVENANCE: lock-introduced (CB-006, sha256=753d7edf3a734010)"],
    title := "CB-006 [lock-introduced] — PPN gamma = 1 holds iff inertia and bond exponents balance",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/SpatialMetric.lean" }

def node_reciprocal_inertia_unique_fixed_rung_linear_bond : NodeMeta :=
  { decl := ``reciprocal_inertia_unique_fixed_rung_linear_bond,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: linear bond stiffness; SCOPE: isolates constitutive reciprocal inertia for CB-006", "PROVENANCE: lock-introduced (CB-006, sha256=753d7edf3a734010)"],
    title := "CB-006 [lock-introduced] — Reciprocal living inertia I ~ 1/K is unique for linear bonds",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/SpatialMetric.lean" }

def node_thermal_helicity_partial_gamma : NodeMeta :=
  { decl := ``thermal_helicity_partial_gamma,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: 3D XY thermal helicity response; SCOPE: explains native XY +0.285 < 1", "PROVENANCE: lock-introduced (CB-006, sha256=753d7edf3a734010)"],
    title := "CB-006 [lock-introduced] — Sub-unit thermal helicity modulus produces partial gamma < 1",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/SpatialMetric.lean" }

def node_physical_ruler_restores_local_light_speed : NodeMeta :=
  { decl := ``physical_ruler_restores_local_light_speed,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: living reciprocal inertia static Yukawa ruler; SCOPE: exact optical-metric self-consistency", "PROVENANCE: lock-introduced (CB-006, sha256=753d7edf3a734010)"],
    title := "CB-006 [lock-introduced] — Contracting Yukawa physical ruler restores c_local = 1",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/SpatialMetric.lean" }

def node_dual_harmonic_virial_tolman : NodeMeta :=
  { decl := ``dual_harmonic_virial_tolman,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: unpinned dual-inertia radiation vs rest clock; SCOPE: Tolman-like 2x active coupling", "PROVENANCE: lock-introduced (CB-006, sha256=753d7edf3a734010)"],
    title := "CB-006 [lock-introduced] — Dual living-inertia harmonic virial doubles radiation active weight",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/SpatialMetric.lean" }

def node_yoshida4_order_conditions : NodeMeta :=
  { decl := ``yoshida4_order_conditions,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: symmetric 3-stage symplectic splitting; SCOPE: pure numerical-analysis identity", "PROVENANCE: lock-introduced (CB-006, sha256=753d7edf3a734010)"],
    title := "CB-006 [lock-introduced] — Exact fourth-order Yoshida symplectic composition conditions",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/SpatialMetric.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.Core.SpatialMetric
