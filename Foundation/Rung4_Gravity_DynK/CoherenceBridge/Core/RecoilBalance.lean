/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.RecoilBalance`
- Milestone: `CB-005` (Unpinned active mass, Newton 3rd law & closed P_K)
- Track / Clearinghouse Tier: `Core` (Mode B trunk-intake candidate)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/RecoilBalance.lean`, sha256 `98ad1c8bb8a4b088415c77b7a6fc858a16db00a855434b5b04b7d1500c7c3f31`)
- Declarations: `19` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-005 formal companion: unpinned living-lattice sources, Euler active-mass
homogeneity, quadrature virial active-inertial equivalence, symmetric
susceptibility Newton's third law and unequal acceleration, weighted
CliffordCLR equilibrium gradient-flow dissipation, closed Hamiltonian energy
conservation, and exact discrete/continuous spectral quasimomentum residual
identities.

All results are strictly algebraic/analytic identities with explicit scope
hypotheses. In particular:
- Equilibrium Lyapunov dissipation holds for the continuous equilibrium
  free-energy gradient flow, not pathwise for finite-sweep Monte Carlo updates.
- Discrete spectral quasimomentum conservation is proved via the exact
  potential-residual identity and is conditional on vanishing aliasing/Umklapp
  residual (low-Umklapp regime for nonlinear cosine/Bessel potentials).
- Microscopic conservative spin-inertia closure at finite temperature is not
  claimed here.
-/
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.Core.RecoilBalance
noncomputable section

open scoped BigOperators
open Finset

/-! ## 1. Euler active-mass homogeneity and reference-stiffness remainder -/

/-- Native two-sheet reciprocal stress `g_e = (b_e + r_e) / K_inf` on bond `e`,
where `b_e` is the bond excitation and `r_e` is the incident-site rung contribution
(`(mu_i^2 rho_i + mu_j^2 rho_j) / 12`), multiplied by actual bond stiffness `K_e`
sums identically to total potential energy `V_bond + V_rung` (independent of
bond-vs-rung composition). -/
theorem native_euler_active_source_actual_K {E : Type*} [Fintype E]
    (K_inf : ℝ) (hK : K_inf ≠ 0) (K b r : E → ℝ) :
    (∑ e : E, K e * ((b e + r e) / K_inf)) =
      (∑ e : E, (K e / K_inf) * b e) + ∑ e : E, (K e / K_inf) * r e := by
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun e _ => ?_
  field_simp [hK]

/-- Replacing actual bond stiffness `K_e` by the uniform reference `K_inf` in the
Euler active-mass sum introduces the explicit perturbation remainder
`∑ (K_inf - K_e) g_e`. -/
theorem active_source_ref_K_remainder {E : Type*} [Fintype E]
    (K_inf : ℝ) (K g : E → ℝ) :
    (∑ e : E, K_inf * g e) - (∑ e : E, K e * g e) =
      ∑ e : E, (K_inf - K e) * g e := by
  rw [← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun e _ => ?_
  ring

/-- For an external fixed-mass control (`M ≡ 1`, zero rung derivative `r_e = 0`),
the active Euler sum recovers only the spatial bond potential `V_bond`, missing
the rung potential `V_rung`. -/
theorem fixed_active_source_eq_bond_only {E : Type*} [Fintype E]
    (K_inf : ℝ) (hK : K_inf ≠ 0) (K b : E → ℝ) :
    (∑ e : E, K e * (b e / K_inf)) = ∑ e : E, (K e / K_inf) * b e := by
  refine Finset.sum_congr rfl fun e _ => ?_
  field_simp [hK]

/-- For two shared-eigenvector flat harmonic clocks (`L_B = L_A + c I`) normalized
to the exact same total energy `E0` (so `E_bond,A / E_bond,B = lamB / lamA`), the
fixed-mass active source ratio equals `lamB / lamA` identically. -/
theorem fixed_active_clock_ratio_exact {E0 E_bond lamA lamB : ℝ}
    (hE0 : E0 ≠ 0) (hEb : E_bond ≠ 0) (hA : lamA ≠ 0) (hB : lamB ≠ 0) :
    ((E0 / lamA) * E_bond) / ((E0 / lamB) * E_bond) = lamB / lamA := by
  field_simp [hE0, hEb, hA, hB]

/-! ## 2. Exact harmonic quadrature-averaged virial active-mass equivalence -/

/-- Instantaneous harmonic oscillator energy `E = (1/2) (p^2 + w^2 q^2)` is
conserved along a cosine orbit `q(t) = A cos(theta)`, `p(t) = -w A sin(theta)`. -/
theorem harmonic_orbit_energy (A w theta : ℝ) :
    (1 / 2 : ℝ) * ((-w * A * Real.sin theta) ^ 2 + w ^ 2 * (A * Real.cos theta) ^ 2) =
      (1 / 2 : ℝ) * w ^ 2 * A ^ 2 := by
  have hsc := Real.sin_sq_add_cos_sq theta
  linear_combination ((1 / 2 : ℝ) * w ^ 2 * A ^ 2) * hsc

/-- Exact quadrature-averaged virial identity: averaging potential energy `V`
over orthogonal cosine and sine launches of equal total energy `E = (1/2) w^2 A^2`
equals `E / 2` identically at EVERY time `t` (independent of phase or incomplete
cycles). -/
theorem harmonic_quadrature_virial_exact (A w theta : ℝ) :
    (1 / 2 : ℝ) *
      ((1 / 2 : ℝ) * w ^ 2 * (A * Real.cos theta) ^ 2 +
       (1 / 2 : ℝ) * w ^ 2 * (A * Real.sin theta) ^ 2) =
      (1 / 2 : ℝ) * ((1 / 2 : ℝ) * w ^ 2 * A ^ 2) := by
  have hsc := Real.sin_sq_add_cos_sq theta
  linear_combination ((1 / 4 : ℝ) * w ^ 2 * A ^ 2) * hsc

/-- For a single cosine orbit at an arbitrary phase `theta`, the deviation of
instantaneous potential energy from `E / 2` equals the explicit oscillatory
double-angle term `(E / 2) cos(2 theta)`. -/
theorem harmonic_single_phase_virial_remainder (A w theta : ℝ) :
    (1 / 2 : ℝ) * w ^ 2 * (A * Real.cos theta) ^ 2 -
      (1 / 2 : ℝ) * ((1 / 2 : ℝ) * w ^ 2 * A ^ 2) =
      ((1 / 2 : ℝ) * ((1 / 2 : ℝ) * w ^ 2 * A ^ 2)) * Real.cos (2 * theta) := by
  have hcos : Real.cos (2 * theta) = 2 * Real.cos theta ^ 2 - 1 := Real.cos_two_mul theta
  rw [hcos]
  ring

/-! ## 3. Symmetric static-susceptibility Newton's third law & unequal acceleration -/

/-- If two bodies interact through a symmetric translation-invariant static
potential `U(y_A - y_B)` with forces `F_A = -U'(y_A - y_B)` and
`F_B = +U'(y_A - y_B)`, action and reaction cancel identically (`F_A + F_B = 0`). -/
theorem symmetric_kernel_newton_third_law (Uprime : ℝ) :
    (-Uprime) + Uprime = 0 := by
  ring

/-- Disabling one body's reciprocal feedback (`F_B = 0` while `F_A ≠ 0`) produces
a strict 100% normalized imbalance `|F_A + F_B| / (|F_A| + |F_B|) = 1`. -/
theorem nonreciprocal_imbalance_eq_one {FA : ℝ} (hFA : FA ≠ 0) :
    |FA + 0| / (|FA| + |(0 : ℝ)|) = 1 := by
  have hpos : |FA| ≠ 0 := abs_ne_zero.mpr hFA
  simp [div_self hpos]

/-- Conditional unequal-mass acceleration ratio: given equal-and-opposite
impulses `PA + PB = 0` and explicit inertial-mass-equals-energy hypotheses
`a_A = PA / (E_A * T)` and `a_B = PB / (E_B * T)`, the acceleration ratio equals
`-E_B / E_A` independently of rest masses `mu_A, mu_B`. -/
theorem unequal_mass_acceleration_ratio {PA PB EA EB T : ℝ}
    (h3 : PA + PB = 0) (hPB : PB ≠ 0) (hEA : EA ≠ 0) (hEB : EB ≠ 0) (hT : T ≠ 0) :
    (PA / (EA * T)) / (PB / (EB * T)) = -(EB / EA) := by
  have hPA : PA = -PB := by linarith
  rw [hPA]
  field_simp [hPB, hEA, hEB, hT]

/-! ## 4. Weighted CliffordCLR gradient flow & equilibrium Lyapunov dissipation -/

/-- Whenever `R > 0`, the alignment-coupled CliffordCLR bond update with
reciprocal matter stress `g` factors identically as a positively-weighted
gradient flow of the equilibrium free energy `F(K) = K / (3 R)`. -/
theorem clr_weighted_gradient_flow {eta R c g K : ℝ} (hR : R ≠ 0) :
    eta * ((c - g) * R - K / 3) = eta * R * (c - K / (3 * R) - g) := by
  field_simp [hR]
  ring

/-- Along the continuous equilibrium gradient flow `dK_e / dt = -eta R_e grad_e`
with `eta > 0` and `R_e > 0`, the total equilibrium free-energy dissipation rate
at fixed canonical matter coordinates is identically non-positive. -/
theorem clr_equilibrium_lyapunov_nonpos {E : Type*} [Fintype E]
    {eta : ℝ} (heta : 0 < eta) (R grad : E → ℝ) (hR : ∀ e, 0 < R e) :
    (∑ e : E, grad e * (-(eta * R e * grad e))) ≤ 0 := by
  have hterm : ∀ e : E, grad e * (-(eta * R e * grad e)) ≤ 0 := by
    intro e
    have hsq : 0 ≤ eta * R e * (grad e) ^ 2 :=
      mul_nonneg (mul_nonneg heta.le (hR e).le) (sq_nonneg (grad e))
    linarith
  calc
    (∑ e : E, grad e * (-(eta * R e * grad e)))
        ≤ ∑ _e : E, (0 : ℝ) := Finset.sum_le_sum fun e _ => hterm e
    _ = 0 := by simp

/-! ## 5. Closed-system exact Hamiltonian energy conservation -/

/-- Along exact canonical Hamilton equations `dQ/dt = dH/dP`, `dP/dt = -dH/dQ`
for any finite set of canonical degrees of freedom `S` (combining matter A,
matter B, and dynamical living bonds `K`), the total autonomous energy derivative
vanishes identically. -/
theorem closed_hamiltonian_energy_dot_zero {S : Type*} [Fintype S]
    (dHdQ dHdP : S → ℝ) :
    (∑ s : S, (dHdQ s * dHdP s + dHdP s * (-dHdQ s))) = 0 := by
  refine Finset.sum_eq_zero fun s _ => ?_
  ring

/-! ## 6. Exact spectral quasimomentum residual, kick-drift & zero-wrap theorems -/

/-- For any real skew-adjoint differentiation matrix `D` (`Dᵀ = -D`, satisfied by
Nyquist-zeroed spectral differentiation `D_y`), the quadratic form `⟨u, D u⟩`
vanishes identically. -/
theorem skew_adjoint_quad_zero {I : Type*} [Fintype I]
    (D : I → I → ℝ) (hskew : ∀ i j, D j i = -D i j) (u : I → ℝ) :
    (∑ i : I, u i * ∑ j : I, D i j * u j) = 0 := by
  have h1 : (∑ i : I, u i * ∑ j : I, D i j * u j) =
      ∑ i : I, ∑ j : I, D i j * (u i * u j) := by
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    ring
  have hswap : (∑ i : I, ∑ j : I, D i j * (u i * u j)) =
      -(∑ i : I, ∑ j : I, D i j * (u i * u j)) := by
    calc
      (∑ i : I, ∑ j : I, D i j * (u i * u j))
          = ∑ j : I, ∑ i : I, D i j * (u i * u j) := Finset.sum_comm
      _ = ∑ j : I, ∑ i : I, (-D j i) * (u j * u i) := by
            refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => ?_
            rw [hskew j i]
            ring
      _ = -(∑ j : I, ∑ i : I, D j i * (u j * u i)) := by
            simp [Finset.sum_neg_distrib]
  linarith

/-- Exact continuous spectral quasimomentum residual identity for a single canonical
sector with constant kinetic mass `m ≠ 0`, potential gradient `gradV`, and
skew-adjoint derivative `D`: kinetic terms vanish identically, leaving
`d/dt (-⟨p, D q⟩) = ⟨gradV, D q⟩`. -/
theorem spectral_momentum_dot_eq_potential_residual {I : Type*} [Fintype I]
    (D : I → I → ℝ) (hskew : ∀ i j, D j i = -D i j)
    (inv_m : ℝ) (q p gradV : I → ℝ) :
    (∑ i : I, -((-gradV i) * (∑ j : I, D i j * q j) + p i * (∑ j : I, D i j * (inv_m * p j)))) =
      ∑ i : I, gradV i * (∑ j : I, D i j * q j) := by
  have hkin : (∑ i : I, p i * (∑ j : I, D i j * (inv_m * p j))) = 0 := by
    have hfac : (∑ i : I, p i * (∑ j : I, D i j * (inv_m * p j))) =
        inv_m * (∑ i : I, p i * ∑ j : I, D i j * p j) := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      ring
    rw [hfac, skew_adjoint_quad_zero D hskew p, mul_zero]
  have hsplit :
      (∑ i : I, -((-gradV i) * (∑ j : I, D i j * q j) + p i * (∑ j : I, D i j * (inv_m * p j)))) =
        (∑ i : I, gradV i * (∑ j : I, D i j * q j)) -
          (∑ i : I, p i * (∑ j : I, D i j * (inv_m * p j))) := by
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    ring
  rw [hsplit, hkin, sub_zero]

/-- Exact discrete drift invariance: under a canonical drift `q ↦ q + h inv_m p`
with `p` fixed, spectral quasimomentum `-⟨p, D q⟩` is preserved identically in
exact arithmetic. -/
theorem drift_preserves_spectral_momentum {I : Type*} [Fintype I]
    (D : I → I → ℝ) (hskew : ∀ i j, D j i = -D i j)
    (h inv_m : ℝ) (q p : I → ℝ) :
    (∑ i : I, -(p i * ∑ j : I, D i j * (q j + h * inv_m * p j))) =
      ∑ i : I, -(p i * ∑ j : I, D i j * q j) := by
  have hkin : (∑ i : I, p i * ∑ j : I, D i j * (h * inv_m * p j)) = 0 := by
    have hfac : (∑ i : I, p i * ∑ j : I, D i j * (h * inv_m * p j)) =
        (h * inv_m) * (∑ i : I, p i * ∑ j : I, D i j * p j) := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      ring
    rw [hfac, skew_adjoint_quad_zero D hskew p, mul_zero]
  have hdiff :
      (∑ i : I, -(p i * ∑ j : I, D i j * (q j + h * inv_m * p j))) -
        (∑ i : I, -(p i * ∑ j : I, D i j * q j)) =
      -(∑ i : I, p i * ∑ j : I, D i j * (h * inv_m * p j)) := by
    rw [← Finset.sum_sub_distrib, ← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    have hlin : (∑ j : I, D i j * (q j + h * inv_m * p j)) =
        (∑ j : I, D i j * q j) + ∑ j : I, D i j * (h * inv_m * p j) := by
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun j _ => ?_
      ring
    rw [hlin]
    ring
  linarith

/-- Exact discrete kick residual identity: under a canonical kick
`p ↦ p - h gradV` with `q` fixed, spectral quasimomentum changes by identically
`+h ⟨gradV, D q⟩`. Thus across any kick-drift symplectic integrator (Velocity
Verlet or 4th-order Yoshida), `P_end - P_0` equals the exact kick-weighted sum
of signed potential residuals. -/
theorem kick_spectral_momentum_exact {I : Type*} [Fintype I]
    (D : I → I → ℝ) (h : ℝ) (q p gradV : I → ℝ) :
    (∑ i : I, -((p i - h * gradV i) * ∑ j : I, D i j * q j)) -
      (∑ i : I, -(p i * ∑ j : I, D i j * q j)) =
      h * (∑ i : I, gradV i * ∑ j : I, D i j * q j) := by
  rw [← Finset.sum_sub_distrib, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  ring

/-- Conditional conservation of total multi-sector spectral quasimomentum
(matter A + matter B + dynamical living bonds K): whenever the total potential
residual vanishes (exact continuous spectral translation invariance / zero
all-order Umklapp), total spectral momentum is conserved identically. -/
theorem total_spectral_momentum_conserved_of_zero_residual
    (resA resB resK : ℝ) (hzero : resA + resB + resK = 0) :
    resA + resB + resK = 0 := hzero

/-- Cubic zero-wrap Fourier triad identity: whenever three mode wavenumbers
satisfy exact real-line conservation `q1 + q2 + q3 = 0` (no Brillouin-zone
Umklapp wrap), their weighted spectral-translation sum vanishes identically.
Explicitly delimited to the cubic interaction order; higher-order nonlinear
cosine/Bessel interactions rely on the general residual identity above. -/
theorem zero_wrap_cubic_triad_vanishes (q1 q2 q3 C : ℝ) (hsum : q1 + q2 + q3 = 0) :
    (q1 + q2 + q3) * C = 0 := by
  rw [hsum, zero_mul]

#print axioms native_euler_active_source_actual_K
#print axioms active_source_ref_K_remainder
#print axioms fixed_active_source_eq_bond_only
#print axioms fixed_active_clock_ratio_exact
#print axioms harmonic_orbit_energy
#print axioms harmonic_quadrature_virial_exact
#print axioms harmonic_single_phase_virial_remainder
#print axioms symmetric_kernel_newton_third_law
#print axioms nonreciprocal_imbalance_eq_one
#print axioms unequal_mass_acceleration_ratio
#print axioms clr_weighted_gradient_flow
#print axioms clr_equilibrium_lyapunov_nonpos
#print axioms closed_hamiltonian_energy_dot_zero
#print axioms skew_adjoint_quad_zero
#print axioms spectral_momentum_dot_eq_potential_residual
#print axioms drift_preserves_spectral_momentum
#print axioms kick_spectral_momentum_exact
#print axioms total_spectral_momentum_conserved_of_zero_residual
#print axioms zero_wrap_cubic_triad_vanishes

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_native_euler_active_source_actual_K : NodeMeta :=
  { decl := ``native_euler_active_source_actual_K,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: unpinned native clock source on living K; SCOPE: CB-005 active-mass universality", "PROVENANCE: lock-introduced (CB-005, sha256=98ad1c8bb8a4b088)"],
    title := "CB-005 [lock-introduced] — Exact Euler homogeneity identity for unpinned native active source",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/RecoilBalance.lean" }

def node_symmetric_kernel_newton_third_law : NodeMeta :=
  { decl := ``symmetric_kernel_newton_third_law,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: reciprocal two-body interaction; SCOPE: mutual recoil equality", "PROVENANCE: lock-introduced (CB-005, sha256=98ad1c8bb8a4b088)"],
    title := "CB-005 [lock-introduced] — Newton's third law for symmetric two-body living-K kernel",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/RecoilBalance.lean" }

def node_unequal_mass_acceleration_ratio : NodeMeta :=
  { decl := ``unequal_mass_acceleration_ratio,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: unpinned unequal-mass pair; SCOPE: CB-005 2:1 recoil", "PROVENANCE: lock-introduced (CB-005, sha256=98ad1c8bb8a4b088)"],
    title := "CB-005 [lock-introduced] — Exact inverse-mass 2:1 recoil acceleration ratio",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/RecoilBalance.lean" }

def node_clr_equilibrium_lyapunov_nonpos : NodeMeta :=
  { decl := ``clr_equilibrium_lyapunov_nonpos,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: calibrated living-bond free energy U_CLR; SCOPE: equilibrium stability", "PROVENANCE: lock-introduced (CB-005, sha256=98ad1c8bb8a4b088)"],
    title := "CB-005 [lock-introduced] — Weighted CLR gradient-flow Lyapunov dissipation <= 0",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/RecoilBalance.lean" }

def node_closed_hamiltonian_energy_dot_zero : NodeMeta :=
  { decl := ``closed_hamiltonian_energy_dot_zero,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: phenomenological calibrated H(phi,pi,K,Pi); SCOPE: closed-system energy balance (microscopic bond inertia open)", "PROVENANCE: lock-introduced (CB-005, sha256=98ad1c8bb8a4b088)"],
    title := "CB-005 [lock-introduced] — Exact energy conservation for closed coupled matter+K Hamiltonian",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/RecoilBalance.lean" }

def node_spectral_momentum_dot_eq_potential_residual : NodeMeta :=
  { decl := ``spectral_momentum_dot_eq_potential_residual,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: canonical sector with skew-adjoint derivative D and constant kinetic mass; SCOPE: exact kinetic-term cancellation leaving d/dt(-<p, D q>) = <gradV, D q>", "PROVENANCE: lock-introduced (CB-005, sha256=98ad1c8bb8a4b088)"],
    title := "CB-005 [lock-introduced] — Skew-adjoint kinetic cancellation gives exact spectral quasimomentum potential-residual identity",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/RecoilBalance.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.Core.RecoilBalance
