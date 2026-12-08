/-
Rung 2 (matter / 3D) — 4D DERIVATIVE-ORDER PROPAGATOR SCALING (`r⁻²` METRIC VS. `r⁻⁴` CONNECTION
VS. `r⁻⁶` CURVATURE 1D RADIAL TEMPLATES), EXACT 4D EINSTEIN–HILBERT MINISUPERSPACE TRIDIAGONAL
KINETIC HESSIAN & AJL 2008 NEWTON-CONSTANT EXTRACTION LAW, STRICTLY-LOCAL 4D MEASURE LOCALITY &
COLORED BIPARTITE 4D 4-DIPOLE (MELONIC `d`-DIPOLE) INVARIANCE, AND STRICT
`UnifiedPhysicsInterface.SubstrateSpec` BRIDGE (Module 65).

Formalizes Gate 1B + Gate 2B of the Quantum-Gravity Boss Fight in four clean, self-contained parts:

1. **Part 1 — Exact 4D Derivative-Order Propagator Scaling (1D Radial Templates, `root := .mathematics`):**
   - Illustrates via exact 1D radial derivative power-counting why curvature-level correlators do NOT
     scale as `1 / r²` even for an exact massless 4D graviton (`∂_r² (c/r²) = 6c/r⁴`,
     `∂_r⁴ (c/r²) = 120c/r⁶`):
   - Defines `propMetric4D c r = c / r²` (`= Mod63.propMassless4D c r`),
     `propConn4D c r = 6 c / r⁴` (`d²/dr² (c / r²)`), and
     `propCurv4D c r = 120 c / r⁶` (`d⁴/dr⁴ (c / r²)`).
   - Proves the exact 4-step radial derivative chain:
     `d/dr (c/r²) = -2 c / r³`, `d/dr (-2 c / r³) = 6 c / r⁴ = propConn4D c r`,
     `d/dr (6 c / r⁴) = -24 c / r⁵`, `d/dr (-24 c / r⁵) = 120 c / r⁶ = propCurv4D c r`.
   - Proves exact log-log scaling slopes `r * d(ln G)/dr = -2, -4, -6` for `propMetric4D`,
     `propConn4D`, `propCurv4D` respectively, exact power-law scale ratios `1/λ², 1/λ⁴, 1/λ⁶`,
     and strict slope separation `-6 < -4 < -2`.
   - **HARD BOUNDARY:** `propConn4D` (`6 c / r⁴`) and `propCurv4D` (`120 c / r⁶`) are **1D radial
     derivative templates** (`∂_r²`, `∂_r⁴`) illustrating derivative-order power-counting
     (`-2, -4, -6`), NOT full 4D tensorial correlators (`∂_μ ∂_ν`, where `Δ_4(1 / r²) = 0` for
     `r > 0`, separated-point linearized vacuum `⟨R R⟩ = 0`, and `r⁻⁶` scaling applies to
     Riemann/Weyl tensor or off-shell lattice curvature correlators with tensorial prefactors).
     Does NOT prove emergence of a massless spin-2 pole in a dynamical 4D Monte Carlo ensemble.

2. **Part 2 — Exact 4D Einstein–Hilbert Minisuperspace Effective Action, Tridiagonal Kinetic
   Hessian & AJL 2008 Newton-Constant Extraction Law (`root := .mathematics`):**
   - Defines the discrete 4D Einstein–Hilbert minisuperspace kinetic quadratic form on `T` periodic
     time slices (`3 ≤ T`, `[NeZero T]`, positive background 3-volumes `Vbar : Fin T → ℝ`,
     `Γ > 0`):
     `ehKineticForm Γ Vbar δV = (1 / Γ) ∑_t (δV(t + 1) - δV(t))² / Vbar(t)`
     and the exact symmetric tridiagonal Hessian `ehKineticHessian Γ Vbar : Matrix (Fin T) (Fin T) ℝ`.
   - Proves exact symmetry `(ehKineticHessian Γ Vbar)ᵀ = ehKineticHessian Γ Vbar`, exact quadratic
     form identity `∑ i, ∑ j, δV i * ehKineticHessian Γ Vbar i j * δV j = 2 * ehKineticForm Γ Vbar δV`,
     positive-semidefinite effective minisuperspace kinetic form (for assumed `Γ > 0`:
     `0 ≤ ehKineticForm Γ Vbar δV`), exact constant zero-mode kernel
     `ehKineticForm Γ Vbar δV = 0 ↔ (∀ t, δV (t + 1) = δV t) ↔ (∀ t₁ t₂, δV t₁ = δV t₂)`, exact
     vanishing of all non-nearest-neighbor couplings, and the exact inverse-volume Newton-constant
     extraction law:
     `-Vbar t * ehKineticHessian Γ Vbar t (t + 1) = 2 / Γ` (strictly independent of `t` and `Vbar t`),
     yielding `newtonG_from_Gamma c_G Γ = 2 * c_G / (-Vbar t * ehKineticHessian Γ Vbar t (t + 1))`.
   - **HARD BOUNDARY:** In bare Euclidean 4D Einstein–Hilbert gravity, the conformal/volume mode
     `V(t)` carries the wrong (negative) Gibbons–Hawking–Perry sign; the positive
     `+(1/Γ) ∑ (δV(t+1) - δV(t))² / Vbar(t)` quadratic form formalized here is the post-Wick-rotation /
     entropically stabilized AJL (2008) effective CDT minisuperspace action (`V(t)` is a constrained
     conformal mode, not a propagating spin-2 graviton). Certifies the exact algebraic/spectral
     structure of this effective action and its inverse-volume extraction identity; does NOT prove
     that the empirical inverse volume-fluctuation covariance `C⁻¹` measured in `EXP-LP-062` is
     tridiagonal or de Sitter shaped.

3. **Part 3 — Strictly-Local 4D Measure Locality Theorem & Colored Bipartite 4D 4-Dipole
   (Melonic `d`-Dipole) Invariance (`root := .mathematics`):**
   - **3A (Strict Locality vs. Global-Log Non-Locality):** Proves for ANY finite index set `I`,
     weight `w : ℕ → ℝ`, and configurations `o, o' : I → ℕ` agreeing outside a local move
     neighborhood `U : Finset I` that
     `(∑ x, w (o' x)) - (∑ x, w (o x)) = ∑ x ∈ U, (w (o' x) - w (o x))`, strictly independent of the
     exterior configuration and global volume `N₄`, and proves by contrast that a global logarithmic
     sum-of-squares functional `ln(S_ext + ∑_{x ∈ U} o_x²)` strictly depends on the exterior sum
     `S_ext` whenever the local sum of squares changes.
   - **3B (Colored 4D Bipartite 4-Dipole (Melonic `d`-Dipole) Preservation, Ferri–Gagliardi 1982 /
     Gurau 2010, 2012):** Models 5-colored 4D bipartite dual graphs `Colored4DGraph N` (2-coloring
     `color : Fin N → Bool` + 5 color-flipping involutions `edge : Fin 5 → Fin N → Fin N`), defines
     exact colored 4-dipole (melonic `d`-dipole) insertion
     `dipoleInsert G c0 u : Colored4DGraph (N + 2)`, proves `dipoleInsert_not_isSimple` (since the
     inserted pair is joined by 4 parallel internal edges `c ≠ c0`), and PROVES `dipoleInsert`
     preserves BOTH `invol` and `flip_color` across ALL 5 colors and ALL `N + 2` vertices — hence
     dynamically preserving strict bipartiteness, zero odd closed walks of any length,
     `Tr(H^(2k+1)) = 0`, and `{Γ_sub, H} = 0` for the colored multigraph hopping operator
     `G.adjMatrix` across arbitrary chains of 4-dipole moves! Constructs the concrete minimal
     2-simplex 5-colored 4-sphere `minimalColoredS4 : Colored4DGraph 2`, its 4-vertex 4-dipole
     descendant `dipoleInsert minimalColoredS4 0 0 : Colored4DGraph 4` (with `Tr(H²) = 68 ≠ 0`,
     `Tr(H^(2k+1)) = 0`, `{Γ_sub, H} = 0`), and the simple 32-vertex 5-cube `q5Colored4D : Colored4DGraph 32`.
   - **HARD BOUNDARY:** Certifies exact finite-neighborhood locality and combinatorial preservation
     of bipartiteness/chiral anticommutation/odd-trace vanishing under 5-colored 4-dipole
     (melonic `d`-dipole) insertions. Explicitly: (i) `dipoleInsert` creates 4 parallel internal
     edges (`c ≠ c0`), so it exits `IsSimple` (`dipoleInsert_not_isSimple`) and operates strictly on
     5-colored **multigraphs / crystallized pseudomanifolds**; (ii) pure melonic 4-dipole insertions
     alone generate only melonic (branched-polymer) 4-spheres (`d_H = 2, d_s = 4/3`) unless paired
     with non-melonic color-switch / 2-dipole moves; and (iii) does NOT prove ergodicity, detailed
     balance, or de Sitter phase emergence of a 4D colored Monte Carlo algorithm.

4. **Part 4 — Strict Typed Bridge into `UnifiedPhysicsInterface.SubstrateSpec` (`root := .rooted`,
   100% Conjunct Coverage, ZERO Piggybacking):**
   - Wires `S : SubstrateSpec` (`h_r4 : S.r_4D = 5`) into EVERY conjunct:
     1. Exact `S.r_4D`-valence colored incidence (`G.coloredDegree u = S.r_4D`) and simple
        `Colored4DGraph N → Mod63.BipartiteDualSubstrate S N` functor with `Coherence Capital`-scaled
        hopping `substrateColoredHopping S G`;
     2. Dynamical 4-dipole (melonic `d`-dipole) insertion `dipoleInsert G c0 u : Colored4DGraph (N + 2)`
        preserving `S.r_4D`-valence, `substrateColoredHopping S G' ≠ 0`,
        `∀ k, ((substrateColoredHopping S G')^(2k+1)).trace = 0`, and
        `{Γ_sub, substrateColoredHopping S G'} = 0`;
     3. `ehGammaOfSubstrate S := 1 / capital (R0 S.K_4D) S.K_4D > 0` driving a positive-semidefinite
        effective minisuperspace kinetic form `ehKineticForm`, exact constant zero-mode kernel
        (`∀ t, δV (t + 1) = δV t` and `∀ t₁ t₂, δV t₁ = δV t₂`), and exact `Coherence Capital`
        Newton-constant extraction `-Vbar t * ehKineticHessian (ehGammaOfSubstrate S) Vbar t (t + 1) =
        2 * capital (R0 S.K_4D) S.K_4D = 2 * F_Bessel S.K_4D`;
     4. Strict finite-neighborhood locality for the Rung-0 CLR von Mises local weight
        `localClrWeight S o := vonMisesPotential S.η (o : ℝ) 1 S.K_4D`, plus exact `Spine.clr`
        stationarity `HasDerivAt (vonMisesPotential S.η (S.r_4D : ℝ) 1) 0 S.K_4D`.
   - Includes non-vacuous `canonical_boss_fight_substrate_instantiation` via Module 62's
     `canonicalSubstrate_exists`.
   - **HARD BOUNDARY:** `ehGammaOfSubstrate S` and `localClrWeight S o` are **typed bridge modeling
     definitions** (not dynamically derived RG flows from `Spine.clr`); `o ≥ 1` is the physical
     hinge/simplex coordination domain (`o = 0` uses Lean's total `x / 0 = 0` division convention).
     All theorems in Parts 1–4 are exact algebraic, differential, and combinatorial identities wired
     through `SubstrateSpec`; actual non-perturbative emergence of a 4D de Sitter phase, tridiagonal
     empirical `C⁻¹`, and `r⁻²` Poisson-inverted metric correlator in Monte Carlo MUST be tested
     numerically by `EXP-LP-062`.

HONEST STATUS: `proven`, 4 registered Rung-2 `NodeMeta` records (`Parts 1, 2, 3` `root := .mathematics`,
`Part 4` `root := .rooted`; zero `sorry`, zero custom axioms, zero warnings, zero compiler option
overrides; strictly standard Lean logical foundations `[propext, Classical.choice, Quot.sound]`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.Capital
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung2_Matter_3D.SimplexProjectorAndLiquidCrystalGravity
import Foundation.Rung2_Matter_3D.UnifiedPhysicsInterface
import Foundation.Rung2_Matter_3D.Spin2GravitonCorrelatorAndBipartite4DTriangulation

namespace Foundation.Rung2.EinsteinHilbertMinisuperspacePropagatorAndLocal4DMeasure

open scoped Matrix
open Foundation.Meta
open Foundation.Rung0 (capital vonMisesPotential)
open Foundation.Rung0.Spine (clr clr_is_gradient)
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
  (F_Bessel F_Bessel_eq_capital)
open Foundation.Rung2.UnifiedPhysicsInterface
  (SubstrateSpec canonicalSubstrate_exists)
open Foundation.Rung2.Spin2GravitonCorrelatorAndBipartite4DTriangulation
  (propMassless4D BipartiteGraph IsBipartiteMatrix trace_odd_pow_bipartite_zero
   gammaSub gammaSub_anticomm_bipartite BipartiteDualSubstrate
   fin32ToBits bitsToFin32 bitsToFin32_fin32ToBits fin32ToBits_bitsToFin32
   q5ColorBits q5Color)

/-! ## Part 1 — Exact 4D Derivative-Order Propagator Scaling (`r⁻²` Metric vs. `r⁻⁴` Connection
vs. `r⁻⁶` Curvature, `root := .mathematics`) -/

section PropagatorDerivativeOrderScaling

noncomputable section

/-- Massless 4D Euclidean metric/potential propagator `G_h(r) = c / r²`
(identical to Module 63's `propMassless4D c r`). -/
def propMetric4D (c r : ℝ) : ℝ := c / r ^ 2

/-- 1D radial second-derivative template (`∂_r² (c / r²) = 6 c / r⁴`) illustrating connection-level
derivative-order power-counting (`r⁻⁴`); NOT a full 4D tensorial correlator `∂_μ ∂_ν`. -/
def propConn4D (c r : ℝ) : ℝ := 6 * c / r ^ 4

/-- 1D radial fourth-derivative template (`∂_r⁴ (c / r²) = 120 c / r⁶`) illustrating curvature-level
derivative-order power-counting (`r⁻⁶`); NOT a full 4D tensorial correlator (in 4D Euclidean space
`Δ_4(1 / r²) = 0` for `r > 0`, separated-point linearized vacuum `⟨R R⟩ = 0`, and `r⁻⁶` scaling
applies to Riemann/Weyl tensor or off-shell lattice curvature correlators with tensorial prefactors). -/
def propCurv4D (c r : ℝ) : ℝ := 120 * c / r ^ 6

lemma propMetric4D_eq_propMassless4D (c r : ℝ) :
    propMetric4D c r = propMassless4D c r := rfl

lemma propMetric4D_pos {c r : ℝ} (hc : 0 < c) (hr : 0 < r) : 0 < propMetric4D c r := by
  unfold propMetric4D; positivity

lemma propConn4D_pos {c r : ℝ} (hc : 0 < c) (hr : 0 < r) : 0 < propConn4D c r := by
  unfold propConn4D; positivity

lemma propCurv4D_pos {c r : ℝ} (hc : 0 < c) (hr : 0 < r) : 0 < propCurv4D c r := by
  unfold propCurv4D; positivity

/-- General radial derivative of an inverse power `a / x^n` (`r ≠ 0`). -/
private lemma hasDerivAt_const_div_pow (a : ℝ) (n : ℕ) {r : ℝ} (hr : r ≠ 0) :
    HasDerivAt (fun x : ℝ => a / x ^ n) (-(n : ℝ) * a / r ^ (n + 1)) r := by
  have hpow : HasDerivAt (fun x : ℝ => x ^ n) ((n : ℝ) * r ^ (n - 1)) r := by
    simpa using (hasDerivAt_pow n r)
  have hdiv := (hasDerivAt_const r a).div hpow (pow_ne_zero n hr)
  convert hdiv using 1
  cases n with
  | zero => simp
  | succ m =>
      simp only [Nat.add_sub_cancel]
      field_simp
      ring

/-- First radial derivative of the 4D metric propagator: `d/dr (c / r²) = -2 c / r³`. -/
theorem hasDerivAt_propMetric4D (c : ℝ) {r : ℝ} (hr : r ≠ 0) :
    HasDerivAt (fun x => propMetric4D c x) (-2 * c / r ^ 3) r := by
  unfold propMetric4D
  simpa using hasDerivAt_const_div_pow c 2 hr

/-- Second radial derivative of the 4D metric propagator: `d²/dr² (c / r²) = 6 c / r⁴ = propConn4D`. -/
theorem hasDerivAt_propMetric4D_deriv (c : ℝ) {r : ℝ} (hr : r ≠ 0) :
    HasDerivAt (fun x => -2 * c / x ^ 3) (propConn4D c r) r := by
  unfold propConn4D
  convert hasDerivAt_const_div_pow (-2 * c) 3 hr using 1
  ring

/-- Third radial derivative of the 4D metric propagator: `d/dr (propConn4D c x) = -24 c / r⁵`. -/
theorem hasDerivAt_propConn4D (c : ℝ) {r : ℝ} (hr : r ≠ 0) :
    HasDerivAt (fun x => propConn4D c x) (-24 * c / r ^ 5) r := by
  unfold propConn4D
  convert hasDerivAt_const_div_pow (6 * c) 4 hr using 1
  ring

/-- Fourth radial derivative of the 4D metric propagator: `d⁴/dr⁴ (c / r²) = 120 c / r⁶ = propCurv4D`. -/
theorem hasDerivAt_propConn4D_deriv (c : ℝ) {r : ℝ} (hr : r ≠ 0) :
    HasDerivAt (fun x => -24 * c / x ^ 5) (propCurv4D c r) r := by
  unfold propCurv4D
  convert hasDerivAt_const_div_pow (-24 * c) 5 hr using 1
  ring

/-- General logarithmic derivative of a positive inverse-power correlator `a / x^n`. -/
private lemma hasDerivAt_log_const_div_pow {a r : ℝ} (n : ℕ) (ha : 0 < a) (hr : 0 < r) :
    HasDerivAt (fun x : ℝ => Real.log (a / x ^ n)) (-(n : ℝ) / r) r := by
  have hd := hasDerivAt_const_div_pow a n hr.ne'
  have hpos : 0 < a / r ^ n := div_pos ha (pow_pos hr n)
  have hlog := hd.log hpos.ne'
  convert hlog using 1
  have hr0 : r ≠ 0 := hr.ne'
  have ha0 : a ≠ 0 := ha.ne'
  rw [pow_succ]
  field_simp

theorem log_slope_propMetric4D {c r : ℝ} (hc : 0 < c) (hr : 0 < r) :
    HasDerivAt (fun x => Real.log (propMetric4D c x)) (-2 / r) r ∧
    r * deriv (fun x => Real.log (propMetric4D c x)) r = -2 := by
  have hd : HasDerivAt (fun x => Real.log (propMetric4D c x)) (-2 / r) r := by
    unfold propMetric4D
    simpa using hasDerivAt_log_const_div_pow 2 hc hr
  refine ⟨hd, ?_⟩
  rw [hd.deriv]
  have hr0 : r ≠ 0 := hr.ne'
  field_simp

theorem log_slope_propConn4D {c r : ℝ} (hc : 0 < c) (hr : 0 < r) :
    HasDerivAt (fun x => Real.log (propConn4D c x)) (-4 / r) r ∧
    r * deriv (fun x => Real.log (propConn4D c x)) r = -4 := by
  have hd : HasDerivAt (fun x => Real.log (propConn4D c x)) (-4 / r) r := by
    unfold propConn4D
    simpa using hasDerivAt_log_const_div_pow 4 (by positivity : 0 < 6 * c) hr
  refine ⟨hd, ?_⟩
  rw [hd.deriv]
  have hr0 : r ≠ 0 := hr.ne'
  field_simp

theorem log_slope_propCurv4D {c r : ℝ} (hc : 0 < c) (hr : 0 < r) :
    HasDerivAt (fun x => Real.log (propCurv4D c x)) (-6 / r) r ∧
    r * deriv (fun x => Real.log (propCurv4D c x)) r = -6 := by
  have hd : HasDerivAt (fun x => Real.log (propCurv4D c x)) (-6 / r) r := by
    unfold propCurv4D
    simpa using hasDerivAt_log_const_div_pow 6 (by positivity : 0 < 120 * c) hr
  refine ⟨hd, ?_⟩
  rw [hd.deriv]
  have hr0 : r ≠ 0 := hr.ne'
  field_simp

/-- **Part 1 Headline Theorem (Module 65, `.mathematics`):**
Exact 4D derivative-order 1D radial propagator scaling hierarchy (`propMetric4D = c/r²`,
`propConn4D = 6 c / r⁴`, `propCurv4D = 120 c / r⁶`):
1. Exact identification `propMetric4D c r = propMassless4D c r`;
2. Exact 4-step 1D radial derivative chain `propMetric4D → -2c/r³ → propConn4D → -24c/r⁵ → propCurv4D`;
3. Exact power-law scale ratios `1/λ²`, `1/λ⁴`, `1/λ⁶`;
4. Exact log-log scaling slopes `-2`, `-4`, `-6` and strict separation `-6 < -4 < -2`.

**HARD BOUNDARY:** `propConn4D` (`6 c / r⁴`) and `propCurv4D` (`120 c / r⁶`) are **1D radial
derivative templates** (`∂_r²`, `∂_r⁴`) illustrating derivative-order power-counting (`-2, -4, -6`),
NOT full 4D tensorial correlators (`∂_μ ∂_ν`, where `Δ_4(1 / r²) = 0` for `r > 0`, separated-point
linearized vacuum `⟨R R⟩ = 0`, and `r⁻⁶` scaling applies to Riemann/Weyl tensor or off-shell lattice
curvature correlators with tensorial prefactors). -/
theorem propagator_derivative_order_scaling_4d :
    (∀ c r : ℝ, propMetric4D c r = propMassless4D c r) ∧
    (∀ c r : ℝ, r ≠ 0 →
      HasDerivAt (fun x => propMetric4D c x) (-2 * c / r ^ 3) r ∧
      HasDerivAt (fun x => -2 * c / x ^ 3) (propConn4D c r) r ∧
      HasDerivAt (fun x => propConn4D c x) (-24 * c / r ^ 5) r ∧
      HasDerivAt (fun x => -24 * c / x ^ 5) (propCurv4D c r) r) ∧
    (∀ c r lam : ℝ, c ≠ 0 → 0 < r → 0 < lam →
      propMetric4D c (lam * r) / propMetric4D c r = 1 / lam ^ 2 ∧
      propConn4D c (lam * r) / propConn4D c r = 1 / lam ^ 4 ∧
      propCurv4D c (lam * r) / propCurv4D c r = 1 / lam ^ 6) ∧
    (∀ c r : ℝ, 0 < c → 0 < r →
      r * deriv (fun x => Real.log (propMetric4D c x)) r = -2 ∧
      r * deriv (fun x => Real.log (propConn4D c x)) r = -4 ∧
      r * deriv (fun x => Real.log (propCurv4D c x)) r = -6 ∧
      r * deriv (fun x => Real.log (propCurv4D c x)) r <
        r * deriv (fun x => Real.log (propConn4D c x)) r ∧
      r * deriv (fun x => Real.log (propConn4D c x)) r <
        r * deriv (fun x => Real.log (propMetric4D c x)) r) := by
  refine ⟨propMetric4D_eq_propMassless4D,
    fun c r hr => ⟨hasDerivAt_propMetric4D c hr, hasDerivAt_propMetric4D_deriv c hr,
      hasDerivAt_propConn4D c hr, hasDerivAt_propConn4D_deriv c hr⟩,
    fun c r lam hc hr hlam => ?_,
    fun c r hc hr => ?_⟩
  · have hr0 : r ≠ 0 := hr.ne'
    have hl0 : lam ≠ 0 := hlam.ne'
    refine ⟨?_, ?_, ?_⟩
    · unfold propMetric4D; field_simp
    · unfold propConn4D; field_simp
    · unfold propCurv4D; field_simp
  · have hm := (log_slope_propMetric4D hc hr).2
    have hco := (log_slope_propConn4D hc hr).2
    have hcu := (log_slope_propCurv4D hc hr).2
    exact ⟨hm, hco, hcu, by linarith, by linarith⟩

end

end PropagatorDerivativeOrderScaling

/-! ## Part 2 — Exact 4D Einstein–Hilbert Minisuperspace Effective Action, Tridiagonal Kinetic
Hessian & AJL 2008 Newton-Constant Extraction Law (`root := .mathematics`) -/

section EinsteinHilbertMinisuperspace

noncomputable section

/-- Discrete 4D Einstein–Hilbert minisuperspace kinetic quadratic form on `T` periodic time slices
`t : Fin T` with positive background 3-volumes `Vbar : Fin T → ℝ` and coupling `Γ > 0` (AJL 2008):
`S_kin[δV] = (1 / Γ) ∑_t (δV(t + 1) - δV(t))² / Vbar(t)`. -/
def ehKineticForm {T : ℕ} [NeZero T] (Γ : ℝ) (Vbar δV : Fin T → ℝ) : ℝ :=
  (1 / Γ) * ∑ t : Fin T, (δV (t + 1) - δV t) ^ 2 / Vbar t

/-- Exact symmetric tridiagonal 4D Einstein–Hilbert minisuperspace kinetic Hessian matrix on `Fin T`
(for `3 ≤ T`, so `i`, `i + 1`, `i - 1` are pairwise distinct):
- diagonal `(i, i)`: `(2 / Γ) * (1 / Vbar i + 1 / Vbar (i - 1))`,
- forward nearest neighbor `(i, i + 1)`: `-(2 / Γ) / Vbar i`,
- backward nearest neighbor `(i, i - 1)`: `-(2 / Γ) / Vbar (i - 1)`,
- all non-nearest-neighbor pairs: `0`. -/
def ehKineticHessian {T : ℕ} [NeZero T] (Γ : ℝ) (Vbar : Fin T → ℝ) :
    Matrix (Fin T) (Fin T) ℝ :=
  Matrix.of fun i j =>
    if j = i then (2 / Γ) * (1 / Vbar i + 1 / Vbar (i - 1))
    else if j = i + 1 then -(2 / Γ) / Vbar i
    else if j = i - 1 then -(2 / Γ) / Vbar (i - 1)
    else 0

/-- Bare Newton's constant `G_N / a² = c_G * Γ` extracted from the minisuperspace kinetic coupling
`Γ` (with geometric normalization factor `c_G > 0`, AJL 2008). -/
def newtonG_from_Gamma (c_G Γ : ℝ) : ℝ := c_G * Γ

private lemma fin_one_ne_zero_of_three_le {T : ℕ} [NeZero T] (hT : 3 ≤ T) :
    (1 : Fin T) ≠ 0 := by
  intro h
  have hv := congrArg Fin.val h
  simp only [Fin.val_one', Fin.val_zero] at hv
  have hmod : 1 % T = 1 := Nat.mod_eq_of_lt (by omega)
  omega

private lemma fin_two_ne_zero_of_three_le {T : ℕ} [NeZero T] (hT : 3 ≤ T) :
    ((1 : Fin T) + (1 : Fin T)) ≠ 0 := by
  intro h
  have hv := congrArg Fin.val h
  have h1val : (1 : Fin T).val = 1 := by
    rw [Fin.val_one']
    exact Nat.mod_eq_of_lt (by omega)
  have hadd : ((1 : Fin T) + (1 : Fin T)).val = ((1 : Fin T).val + (1 : Fin T).val) % T := rfl
  rw [hadd, h1val, Fin.val_zero] at hv
  have hmod : (1 + 1) % T = 2 := Nat.mod_eq_of_lt (by omega)
  omega

private lemma fin_neighbors_distinct {T : ℕ} [NeZero T] (hT : 3 ≤ T) (t : Fin T) :
    t + 1 ≠ t ∧ t - 1 ≠ t ∧ t + 1 ≠ t - 1 := by
  have h1 : (1 : Fin T) ≠ 0 := fin_one_ne_zero_of_three_le hT
  have h2 : ((1 : Fin T) + (1 : Fin T)) ≠ 0 := fin_two_ne_zero_of_three_le hT
  refine ⟨?_, ?_, ?_⟩
  · intro h
    apply h1
    have := sub_eq_zero.mpr h
    simpa using this
  · intro h
    apply h1
    have h' : t - 1 + 1 = t + 1 := congrArg (· + 1) h
    simp only [sub_add_cancel] at h'
    have := sub_eq_zero.mpr h'.symm
    simpa using this
  · intro h
    apply h2
    have h' : (t + 1) - (t - 1) = 0 := sub_eq_zero.mpr h
    have hsimp : (t + 1) - (t - 1) = (1 : Fin T) + (1 : Fin T) := by abel
    rwa [hsimp] at h'

/-- Exact symmetry of the tridiagonal minisuperspace kinetic Hessian (`3 ≤ T`). -/
theorem ehKineticHessian_symm {T : ℕ} [NeZero T] (hT : 3 ≤ T) (Γ : ℝ) (Vbar : Fin T → ℝ) :
    (ehKineticHessian Γ Vbar)ᵀ = ehKineticHessian Γ Vbar := by
  ext i j
  simp only [Matrix.transpose_apply, ehKineticHessian, Matrix.of_apply]
  obtain ⟨h1i, h2i, _⟩ := fin_neighbors_distinct hT i
  by_cases hji : j = i
  · subst hji; simp
  · by_cases hjp : j = i + 1
    · subst hjp
      have hij : i ≠ i + 1 := h1i.symm
      have hi_ne_p : i ≠ (i + 1) + 1 := by
        intro heq
        have h' : (i + 1) + 1 - i = 0 := sub_eq_zero.mpr heq.symm
        have h2 : (i + 1) + 1 - i = (1 : Fin T) + (1 : Fin T) := by abel
        rw [h2] at h'
        exact fin_two_ne_zero_of_three_le hT h'
      have hi_eq_m : i = (i + 1) - 1 := by abel
      rw [if_neg hij, if_neg hi_ne_p, if_pos hi_eq_m, if_neg hji, if_pos rfl, ← hi_eq_m]
    · by_cases hjm : j = i - 1
      · subst hjm
        have hij : i ≠ i - 1 := h2i.symm
        have hi_eq_p : i = (i - 1) + 1 := by abel
        rw [if_neg hij, if_pos hi_eq_p, if_neg hji, if_neg hjp, if_pos rfl]
      · have hij : i ≠ j := Ne.symm hji
        have hi_ne_p : i ≠ j + 1 := fun h => hjm (by rw [h]; abel)
        have hi_ne_m : i ≠ j - 1 := fun h => hjp (by rw [h]; abel)
        rw [if_neg hij, if_neg hi_ne_p, if_neg hi_ne_m, if_neg hji, if_neg hjp, if_neg hjm]

/-- Exact vanishing of all non-nearest-neighbor Hessian couplings (`j ∉ {t, t+1, t-1}`). -/
theorem ehKineticHessian_off_tridiag_zero {T : ℕ} [NeZero T] (Γ : ℝ) (Vbar : Fin T → ℝ)
    (t j : Fin T) (h0 : j ≠ t) (h1 : j ≠ t + 1) (h2 : j ≠ t - 1) :
    ehKineticHessian Γ Vbar t j = 0 := by
  simp [ehKineticHessian, h0, h1, h2]

/-- Exact nearest-neighbor entry `(t, t + 1)` of the tridiagonal Hessian (`3 ≤ T`). -/
theorem ehKineticHessian_superdiag {T : ℕ} [NeZero T] (hT : 3 ≤ T) (Γ : ℝ) (Vbar : Fin T → ℝ)
    (t : Fin T) :
    ehKineticHessian Γ Vbar t (t + 1) = -(2 / Γ) / Vbar t := by
  have hne : t + 1 ≠ t := (fin_neighbors_distinct hT t).1
  simp [ehKineticHessian, hne]

/-- **Exact Quadratic Form Identity (`3 ≤ T`):**
`∑ i, ∑ j, δV i * ehKineticHessian Γ Vbar i j * δV j = 2 * ehKineticForm Γ Vbar δV`. -/
theorem ehKineticHessian_quadratic_form {T : ℕ} [NeZero T] (hT : 3 ≤ T)
    (Γ : ℝ) (Vbar δV : Fin T → ℝ) :
    (∑ i : Fin T, ∑ j : Fin T, δV i * ehKineticHessian Γ Vbar i j * δV j) =
      2 * ehKineticForm Γ Vbar δV := by
  have hrow : ∀ i : Fin T,
      (∑ j : Fin T, δV i * ehKineticHessian Γ Vbar i j * δV j) =
        (2 / Γ) * ((δV i ^ 2 - δV i * δV (i + 1)) / Vbar i) +
        (2 / Γ) * ((δV i ^ 2 - δV i * δV (i - 1)) / Vbar (i - 1)) := by
    intro i
    obtain ⟨h1, h2, h3⟩ := fin_neighbors_distinct hT i
    let S : Finset (Fin T) := {i, i + 1, i - 1}
    have hsum_sub :
        (∑ j : Fin T, δV i * ehKineticHessian Γ Vbar i j * δV j) =
          ∑ j ∈ S, δV i * ehKineticHessian Γ Vbar i j * δV j := by
      refine (Finset.sum_subset (Finset.subset_univ S) ?_).symm
      intro j _ hjS
      have hj0 : j ≠ i := fun h => hjS (by simp [S, h])
      have hj1 : j ≠ i + 1 := fun h => hjS (by simp [S, h])
      have hj2 : j ≠ i - 1 := fun h => hjS (by simp [S, h])
      rw [ehKineticHessian_off_tridiag_zero Γ Vbar i j hj0 hj1 hj2]
      ring
    rw [hsum_sub]
    have hnot1 : i ∉ ({i + 1, i - 1} : Finset (Fin T)) := by
      simp [h1.symm, h2.symm]
    have hnot2 : i + 1 ∉ ({i - 1} : Finset (Fin T)) := by
      simp [h3]
    simp only [S]
    rw [Finset.sum_insert hnot1, Finset.sum_insert hnot2, Finset.sum_singleton]
    have hdiag : ehKineticHessian Γ Vbar i i = (2 / Γ) * (1 / Vbar i + 1 / Vbar (i - 1)) := by
      simp [ehKineticHessian]
    have hsup : ehKineticHessian Γ Vbar i (i + 1) = -(2 / Γ) / Vbar i :=
      ehKineticHessian_superdiag hT Γ Vbar i
    have hsub : ehKineticHessian Γ Vbar i (i - 1) = -(2 / Γ) / Vbar (i - 1) := by
      simp [ehKineticHessian, h2, h3.symm]
    rw [hdiag, hsup, hsub]
    ring
  simp_rw [hrow]
  rw [Finset.sum_add_distrib]
  -- Shift the second sum by `i = t + 1` using the bijection `Equiv.addRight 1` on `Fin T`.
  have hshift :
      (∑ i : Fin T, (2 / Γ) * ((δV i ^ 2 - δV i * δV (i - 1)) / Vbar (i - 1))) =
        ∑ t : Fin T, (2 / Γ) * ((δV (t + 1) ^ 2 - δV (t + 1) * δV t) / Vbar t) := by
    refine (Fintype.sum_equiv (Equiv.addRight (1 : Fin T)) _ _ ?_).symm
    intro t
    change (2 / Γ) * ((δV (t + 1) ^ 2 - δV (t + 1) * δV t) / Vbar t) =
      (2 / Γ) * ((δV (t + 1) ^ 2 - δV (t + 1) * δV (t + 1 - 1)) / Vbar (t + 1 - 1))
    rw [add_sub_cancel_right]
  rw [hshift, ← Finset.sum_add_distrib]
  unfold ehKineticForm
  have hcomb :
      ∀ t : Fin T,
        (2 / Γ) * ((δV t ^ 2 - δV t * δV (t + 1)) / Vbar t) +
        (2 / Γ) * ((δV (t + 1) ^ 2 - δV (t + 1) * δV t) / Vbar t) =
          (2 / Γ) * ((δV (t + 1) - δV t) ^ 2 / Vbar t) := by
    intro t; ring
  simp_rw [hcomb, ← Finset.mul_sum]
  ring

/-- **Positive-Semidefinite Effective Minisuperspace Kinetic Form (for assumed `Γ > 0`) & Exact
Constant Zero-Mode Kernel:**
for `Γ > 0` and `∀ t, 0 < Vbar t`, `0 ≤ ehKineticForm Γ Vbar δV`, and
`ehKineticForm Γ Vbar δV = 0 ↔ (∀ t, δV (t + 1) = δV t) ↔ (∀ t₁ t₂, δV t₁ = δV t₂)`. -/
theorem ehKineticForm_nonneg_and_kernel {T : ℕ} [NeZero T] {Γ : ℝ} (hΓ : 0 < Γ)
    (Vbar δV : Fin T → ℝ) (hV : ∀ t : Fin T, 0 < Vbar t) :
    0 ≤ ehKineticForm Γ Vbar δV ∧
    (ehKineticForm Γ Vbar δV = 0 ↔ ∀ t : Fin T, δV (t + 1) = δV t) ∧
    ((∀ t : Fin T, δV (t + 1) = δV t) ↔ ∀ t₁ t₂ : Fin T, δV t₁ = δV t₂) := by
  have hterm_nonneg : ∀ t : Fin T, 0 ≤ (δV (t + 1) - δV t) ^ 2 / Vbar t :=
    fun t => div_nonneg (sq_nonneg _) (hV t).le
  have h1Γ_pos : 0 < 1 / Γ := one_div_pos.mpr hΓ
  have hnonneg : 0 ≤ ehKineticForm Γ Vbar δV := by
    unfold ehKineticForm
    exact mul_nonneg h1Γ_pos.le (Finset.sum_nonneg fun t _ => hterm_nonneg t)
  have hker : ehKineticForm Γ Vbar δV = 0 ↔ ∀ t : Fin T, δV (t + 1) = δV t := by
    unfold ehKineticForm
    rw [mul_eq_zero]
    constructor
    · rintro (h0 | hsum0)
      · exact absurd h0 h1Γ_pos.ne'
      · intro t
        have ht0 : (δV (t + 1) - δV t) ^ 2 / Vbar t = 0 :=
          (Finset.sum_eq_zero_iff_of_nonneg (fun s _ => hterm_nonneg s)).mp hsum0 t (Finset.mem_univ t)
        have hsq0 : (δV (t + 1) - δV t) ^ 2 = 0 := by
          rcases div_eq_zero_iff.mp ht0 with h | h
          · exact h
          · exact absurd h (hV t).ne'
        exact sub_eq_zero.mp (sq_eq_zero_iff.mp hsq0)
    · intro hconst
      right
      refine Finset.sum_eq_zero fun t _ => ?_
      rw [hconst t, sub_self, zero_pow (by norm_num), zero_div]
  have hconst_iff : (∀ t : Fin T, δV (t + 1) = δV t) ↔ ∀ t₁ t₂ : Fin T, δV t₁ = δV t₂ := by
    constructor
    · intro hstep
      have hnat : ∀ k : ℕ, δV (Fin.ofNat T k) = δV 0 := by
        intro k
        induction k with
        | zero => rfl
        | succ m ih =>
            have hsucc : Fin.ofNat T (m + 1) = Fin.ofNat T m + 1 := by
              apply Fin.ext
              change (m + 1) % T = (m % T + 1 % T) % T
              rw [Nat.add_mod]
            rw [hsucc, hstep (Fin.ofNat T m), ih]
      intro t₁ t₂
      have ht1 : Fin.ofNat T t₁.1 = t₁ := by
        apply Fin.ext; exact Nat.mod_eq_of_lt t₁.2
      have ht2 : Fin.ofNat T t₂.1 = t₂ := by
        apply Fin.ext; exact Nat.mod_eq_of_lt t₂.2
      rw [← ht1, ← ht2, hnat t₁.1, hnat t₂.1]
    · intro hall t
      exact hall (t + 1) t
  exact ⟨hnonneg, hker, hconst_iff⟩

/-- **Exact Inverse-Volume Newton-Constant Extraction Law (AJL 2008):**
for EVERY slice `t : Fin T` (`3 ≤ T`, `Γ > 0`, `0 < Vbar t`, `c_G > 0`):
`-Vbar t * ehKineticHessian Γ Vbar t (t + 1) = 2 / Γ` (strictly independent of `t` and `Vbar t`),
and `newtonG_from_Gamma c_G Γ = 2 * c_G / (-Vbar t * ehKineticHessian Γ Vbar t (t + 1))`. -/
theorem ehKineticHessian_newtonG_extraction {T : ℕ} [NeZero T] (hT : 3 ≤ T)
    {Γ c_G : ℝ} (hΓ : 0 < Γ) (hcG : 0 < c_G)
    (Vbar : Fin T → ℝ) (hV : ∀ t : Fin T, 0 < Vbar t) (t : Fin T) :
    -Vbar t * ehKineticHessian Γ Vbar t (t + 1) = 2 / Γ ∧
    0 < newtonG_from_Gamma c_G Γ ∧
    newtonG_from_Gamma c_G Γ = 2 * c_G / (-Vbar t * ehKineticHessian Γ Vbar t (t + 1)) := by
  have hsup := ehKineticHessian_superdiag hT Γ Vbar t
  have hVt : Vbar t ≠ 0 := (hV t).ne'
  have hΓ0 : Γ ≠ 0 := hΓ.ne'
  have hprod : -Vbar t * ehKineticHessian Γ Vbar t (t + 1) = 2 / Γ := by
    rw [hsup]
    field_simp
  refine ⟨hprod, mul_pos hcG hΓ, ?_⟩
  rw [hprod]
  unfold newtonG_from_Gamma
  field_simp

/-- **Part 2 Headline Theorem (Module 65, `.mathematics`):**
Exact 4D Einstein–Hilbert minisuperspace kinetic quadratic form, symmetric tridiagonal Hessian
`ehKineticHessian Γ Vbar`, exact quadratic form identity `δVᵀ H δV = 2 S_kin[δV]`,
positive-semidefinite effective minisuperspace kinetic form (for assumed `Γ > 0`) with exact 1D
constant zero-mode kernel (`∀ t, δV (t + 1) = δV t` and `∀ t₁ t₂, δV t₁ = δV t₂`), exact vanishing
of all next-to-nearest-neighbor couplings, and exact slice-independent inverse-volume AJL 2008
Newton constant extraction `newtonG_from_Gamma c_G Γ = 2 c_G / (-Vbar t * H_{t, t+1})`.

**HARD BOUNDARY:** In bare Euclidean 4D Einstein–Hilbert gravity the conformal/volume mode `V(t)`
has the wrong (negative) Gibbons–Hawking–Perry sign; the positive
`+(1/Γ) ∑ (δV(t+1) - δV(t))² / Vbar(t)` form is the post-Wick-rotation / entropically stabilized
AJL (2008) effective CDT minisuperspace action (`V(t)` is a constrained conformal mode, not a
propagating spin-2 graviton). -/
theorem einstein_hilbert_minisuperspace_hessian_and_newton_G
    {T : ℕ} [NeZero T] (hT : 3 ≤ T)
    {Γ c_G : ℝ} (hΓ : 0 < Γ) (hcG : 0 < c_G)
    (Vbar : Fin T → ℝ) (hV : ∀ t : Fin T, 0 < Vbar t) :
    (ehKineticHessian Γ Vbar)ᵀ = ehKineticHessian Γ Vbar ∧
    (∀ δV : Fin T → ℝ,
      (∑ i : Fin T, ∑ j : Fin T, δV i * ehKineticHessian Γ Vbar i j * δV j) =
        2 * ehKineticForm Γ Vbar δV ∧
      0 ≤ ehKineticForm Γ Vbar δV ∧
      (ehKineticForm Γ Vbar δV = 0 ↔ ∀ t : Fin T, δV (t + 1) = δV t) ∧
      (ehKineticForm Γ Vbar δV = 0 ↔ ∀ t₁ t₂ : Fin T, δV t₁ = δV t₂)) ∧
    (∀ t j : Fin T, j ≠ t → j ≠ t + 1 → j ≠ t - 1 →
      ehKineticHessian Γ Vbar t j = 0) ∧
    (∀ t : Fin T,
      -Vbar t * ehKineticHessian Γ Vbar t (t + 1) = 2 / Γ ∧
      0 < newtonG_from_Gamma c_G Γ ∧
      newtonG_from_Gamma c_G Γ = 2 * c_G / (-Vbar t * ehKineticHessian Γ Vbar t (t + 1))) := by
  refine ⟨ehKineticHessian_symm hT Γ Vbar,
    fun δV => ?_,
    fun t j h0 h1 h2 => ehKineticHessian_off_tridiag_zero Γ Vbar t j h0 h1 h2,
    fun t => ehKineticHessian_newtonG_extraction hT hΓ hcG Vbar hV t⟩
  have hker := ehKineticForm_nonneg_and_kernel hΓ Vbar δV hV
  exact ⟨ehKineticHessian_quadratic_form hT Γ Vbar δV, hker.1, hker.2.1,
    hker.2.1.trans hker.2.2⟩

end

end EinsteinHilbertMinisuperspace

/-! ## Part 3 — Strictly-Local 4D Measure Locality Theorem & Colored Bipartite 4D 4-Dipole
(Melonic `d`-Dipole) Invariance (`root := .mathematics`) -/

section Local4DMeasureAndColoredDipole

/-! ### Part 3A — Strict Finite-Neighborhood Locality vs. Global-Log Non-Locality -/

/-- **Strict Local-Measure Neighborhood Support Theorem:**
for ANY finite index set `I`, local hinge/vertex weight `w : ℕ → ℝ`, and two configurations
`o, o' : I → ℕ` agreeing outside a local move neighborhood `U : Finset I`, the exact change in the
local action `∑ x, w (o x)` depends SOLELY on `U`, independent of the exterior configuration and
global volume `|I|`. -/
theorem local_action_diff_supported_on_neighborhood
    {I : Type*} [Fintype I] [DecidableEq I]
    (w : ℕ → ℝ) (o o' : I → ℕ) (U : Finset I)
    (h_agree : ∀ x : I, x ∉ U → o' x = o x) :
    (∑ x : I, w (o' x)) - (∑ x : I, w (o x)) = ∑ x ∈ U, (w (o' x) - w (o x)) := by
  rw [← Finset.sum_sub_distrib]
  refine (Finset.sum_subset (Finset.subset_univ U) ?_).symm
  intro x _ hxU
  rw [h_agree x hxU, sub_self]

/-- **Global-Log Non-Locality Contrast Lemma:**
unlike any strictly local sum `∑_x w(o x)`, a global logarithmic functional `ln(S_ext + a)`
(such as `ln PR_vert` coupling every vertex move to the global sum `∑_v o_v²`) produces strictly
different action shifts on two distinct exterior backgrounds `S_ext₁ ≠ S_ext₂` whenever the local
neighborhood sum of squares changes (`a ≠ b`). -/
theorem global_log_sum_nonlocal_contrast
    {S1 S2 a b : ℝ} (hS : S1 ≠ S2) (hab : a ≠ b)
    (h1a : 0 < S1 + a) (h1b : 0 < S1 + b) (h2a : 0 < S2 + a) (h2b : 0 < S2 + b) :
    Real.log (S1 + b) - Real.log (S1 + a) ≠ Real.log (S2 + b) - Real.log (S2 + a) := by
  intro heq
  rw [← Real.log_div h1b.ne' h1a.ne', ← Real.log_div h2b.ne' h2a.ne'] at heq
  have hrat : (S1 + b) / (S1 + a) = (S2 + b) / (S2 + a) :=
    Real.log_injOn_pos (div_pos h1b h1a) (div_pos h2b h2a) heq
  have hcross : (S1 + b) * (S2 + a) = (S2 + b) * (S1 + a) :=
    (div_eq_div_iff h1a.ne' h2a.ne').mp hrat
  have hfac : (a - b) * (S1 - S2) = 0 := by linarith
  rcases mul_eq_zero.mp hfac with h | h
  · exact hab (sub_eq_zero.mp h)
  · exact hS (sub_eq_zero.mp h)

/-! ### Part 3B — 5-Colored 4D Bipartite Dual Graphs & Exact 4-Dipole (Melonic `d`-Dipole) Insertion Preservation -/

/-- A 5-colored 4D bipartite dual graph (Ferri–Gagliardi / Gurau colored triangulation dual) on
`N` four-simplices `Fin N`:
- `color : Fin N → Bool` is the orientation 2-coloring (white/black 4-simplices);
- `edge : Fin 5 → Fin N → Fin N` assigns to each of the 5 face colors `c : Fin 5` an involution
  gluing opposite-color 4-simplices across their `c`-colored tetrahedron. -/
structure Colored4DGraph (N : ℕ) where
  color : Fin N → Bool
  edge : Fin 5 → Fin N → Fin N
  invol : ∀ (c : Fin 5) (u : Fin N), edge c (edge c u) = u
  flip_color : ∀ (c : Fin 5) (u : Fin N), color (edge c u) = !(color u)

namespace Colored4DGraph

lemma edge_ne_self {N : ℕ} (G : Colored4DGraph N) (c : Fin 5) (u : Fin N) :
    G.edge c u ≠ u := by
  intro h
  have hc := G.flip_color c u
  rw [h] at hc
  cases hcu : G.color u <;> simp [hcu] at hc

lemma edge_eq_iff {N : ℕ} (G : Colored4DGraph N) (c : Fin 5) (u v : Fin N) :
    G.edge c u = v ↔ G.edge c v = u := by
  constructor
  · intro h; rw [← h, G.invol]
  · intro h; rw [← h, G.invol]

lemma edge_injective {N : ℕ} (G : Colored4DGraph N) (c : Fin 5) :
    Function.Injective (G.edge c) := by
  intro u v h
  have := congrArg (G.edge c) h
  simpa [G.invol] using this

/-- Induced underlying `Mod63.BipartiteGraph (Fin N)` of a 5-colored 4D dual graph. -/
def toBipartiteGraph {N : ℕ} (G : Colored4DGraph N) : BipartiteGraph (Fin N) where
  color := G.color
  adj := fun u v => ∃ c : Fin 5, G.edge c u = v
  adj_bipartite := by
    rintro u v ⟨c, rfl⟩
    rw [G.flip_color]
    cases G.color u <;> decide

/-- Colored multigraph hopping adjacency operator `H_colored(u, v) = #{c ∈ Fin 5 | edge c u = v}`
on `Fin N` (exact even for colored pseudomanifold multigraphs with parallel edges). -/
def adjMatrix {N : ℕ} (G : Colored4DGraph N) : Matrix (Fin N) (Fin N) ℂ :=
  Matrix.of fun u v => ((Finset.univ.filter (fun c : Fin 5 => G.edge c u = v)).card : ℂ)

/-- Total colored incidence degree of a vertex `u : Fin N`, counting colored edges with
multiplicity across all 5 colors. -/
def coloredDegree {N : ℕ} (G : Colored4DGraph N) (u : Fin N) : ℕ :=
  ∑ v : Fin N, (Finset.univ.filter (fun c : Fin 5 => G.edge c u = v)).card

lemma coloredDegree_eq_five {N : ℕ} (G : Colored4DGraph N) (u : Fin N) :
    G.coloredDegree u = 5 := by
  unfold coloredDegree
  have h := Finset.sum_card_fiberwise_eq_card_filter
    (s := (Finset.univ : Finset (Fin 5)))
    (t := (Finset.univ : Finset (Fin N)))
    (g := fun c : Fin 5 => G.edge c u)
  simpa using h

lemma adjMatrix_bipartite {N : ℕ} (G : Colored4DGraph N) :
    IsBipartiteMatrix G.color G.adjMatrix := by
  intro u v hnz
  have hcard : (Finset.univ.filter (fun c : Fin 5 => G.edge c u = v)).card ≠ 0 := by
    intro h0
    apply hnz
    simp [adjMatrix, h0]
  obtain ⟨c, hc⟩ := Finset.card_pos.mp (Nat.pos_of_ne_zero hcard)
  have hedge : G.edge c u = v := (Finset.mem_filter.mp hc).2
  rw [← hedge, G.flip_color]
  cases G.color u <;> decide

lemma adjMatrix_symm {N : ℕ} (G : Colored4DGraph N) :
    G.adjMatrixᵀ = G.adjMatrix := by
  ext u v
  simp only [Matrix.transpose_apply, adjMatrix, Matrix.of_apply]
  congr 2
  ext c
  simp [G.edge_eq_iff]

lemma adjMatrix_ne_zero {N : ℕ} (G : Colored4DGraph N) (hN : 0 < N) :
    G.adjMatrix ≠ 0 := by
  intro h0
  let u : Fin N := ⟨0, hN⟩
  let v : Fin N := G.edge 0 u
  have huv := congrFun (congrFun h0 u) v
  simp only [adjMatrix, Matrix.of_apply, Matrix.zero_apply, Nat.cast_eq_zero] at huv
  have hmem : (0 : Fin 5) ∈ Finset.univ.filter (fun c : Fin 5 => G.edge c u = v) :=
    Finset.mem_filter.mpr ⟨Finset.mem_univ _, rfl⟩
  have hpos : 0 < (Finset.univ.filter (fun c : Fin 5 => G.edge c u = v)).card :=
    Finset.card_pos.mpr ⟨0, hmem⟩
  omega

/-- Simplicity predicate: distinct face colors connect `u` to distinct neighbors (no parallel
multiedges). -/
def IsSimple {N : ℕ} (G : Colored4DGraph N) : Prop :=
  ∀ (u : Fin N) (c₁ c₂ : Fin 5), G.edge c₁ u = G.edge c₂ u → c₁ = c₂

/-- Boolean adjacency predicate of a 5-colored 4D dual graph. -/
def adjBool {N : ℕ} (G : Colored4DGraph N) (u v : Fin N) : Bool :=
  decide (∃ c : Fin 5, G.edge c u = v)

lemma adjBool_symm {N : ℕ} (G : Colored4DGraph N) (u v : Fin N) :
    G.adjBool u v = G.adjBool v u := by
  unfold adjBool
  congr 1
  exact propext (exists_congr fun c => G.edge_eq_iff c u v)

lemma adjBool_bipartite {N : ℕ} (G : Colored4DGraph N) (u v : Fin N)
    (h : G.adjBool u v = true) : G.color u ≠ G.color v := by
  obtain ⟨c, rfl⟩ := of_decide_eq_true h
  rw [G.flip_color]
  cases G.color u <;> decide

lemma simple_degree_eq_five {N : ℕ} (G : Colored4DGraph N) (hSimple : G.IsSimple) (u : Fin N) :
    (Finset.univ.filter (fun v : Fin N => G.adjBool u v = true)).card = 5 := by
  have hbij :
      (Finset.univ.filter (fun v : Fin N => G.adjBool u v = true)).card =
        (Finset.univ : Finset (Fin 5)).card := by
    refine (Finset.card_bij (fun (c : Fin 5) _ => G.edge c u) ?_ ?_ ?_).symm
    · intro c _
      exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, decide_eq_true ⟨c, rfl⟩⟩
    · intro c₁ _ c₂ _ heq
      exact hSimple u c₁ c₂ heq
    · intro v hv
      obtain ⟨c, hc⟩ := of_decide_eq_true (Finset.mem_filter.mp hv).2
      exact ⟨c, Finset.mem_univ c, hc⟩
  rw [hbij, Finset.card_univ, Fintype.card_fin]

lemma adjMatrix_support {N : ℕ} (G : Colored4DGraph N) (u v : Fin N)
    (hnz : G.adjMatrix u v ≠ 0) : G.adjBool u v = true := by
  have hcard : (Finset.univ.filter (fun c : Fin 5 => G.edge c u = v)).card ≠ 0 := by
    intro h0
    apply hnz
    simp [adjMatrix, h0]
  obtain ⟨c, hc⟩ := Finset.card_pos.mp (Nat.pos_of_ne_zero hcard)
  exact decide_eq_true ⟨c, (Finset.mem_filter.mp hc).2⟩

end Colored4DGraph

/-! ### Exact Colored 4D 4-Dipole (Melonic `d`-Dipole) Insertion (`dipoleInsert`) -/

/-- Embedding `Fin N ↪ Fin (N + 2)` preserving vertex index. -/
private def embedDipole {N : ℕ} (y : Fin N) : Fin (N + 2) := ⟨y.1, by omega⟩

/-- First inserted dipole vertex `b_new = N` (opposite color to `u`, spliced to `u` via `c0`). -/
private def dipoleBNew (N : ℕ) : Fin (N + 2) := ⟨N, by omega⟩

/-- Second inserted dipole vertex `w_new = N + 1` (same color as `u`, spliced to `v = edge c0 u`
via `c0`). -/
private def dipoleWNew (N : ℕ) : Fin (N + 2) := ⟨N + 1, by omega⟩

/-- Vertex 2-coloring after colored 4-dipole (melonic `d`-dipole) insertion at `(c0, u)`:
`color' b_new = !(color u)` and `color' w_new = color u`. -/
def dipoleColor {N : ℕ} (G : Colored4DGraph N) (u : Fin N) (x : Fin (N + 2)) : Bool :=
  if hx : x.1 < N then G.color ⟨x.1, hx⟩
  else if x.1 = N then !(G.color u)
  else G.color u

/-- 5-colored edge map after colored 4-dipole (melonic `d`-dipole) insertion at edge
`(u, v = G.edge c0 u)` of color `c0` (Ferri–Gagliardi 1982 / Gurau 2010, 2012):
- along `c0`: splices `b_new ↔ u` and `w_new ↔ v`, leaving all other `c0`-edges untouched;
- along all 4 complementary colors `c ≠ c0`: connects `b_new ↔ w_new` by 4 parallel internal edges,
  leaving all old edges untouched. -/
def dipoleEdge {N : ℕ} (G : Colored4DGraph N) (c0 : Fin 5) (u : Fin N)
    (c : Fin 5) (x : Fin (N + 2)) : Fin (N + 2) :=
  let v := G.edge c0 u
  if c = c0 then
    if hx : x.1 < N then
      let y : Fin N := ⟨x.1, hx⟩
      if y = u then dipoleBNew N
      else if y = v then dipoleWNew N
      else embedDipole (G.edge c0 y)
    else if x.1 = N then embedDipole u
    else embedDipole v
  else
    if hx : x.1 < N then embedDipole (G.edge c ⟨x.1, hx⟩)
    else if x.1 = N then dipoleWNew N
    else dipoleBNew N

private lemma fin_add_two_cases {N : ℕ} (x : Fin (N + 2)) :
    (∃ y : Fin N, x = embedDipole y) ∨ x = dipoleBNew N ∨ x = dipoleWNew N := by
  by_cases hx : x.1 < N
  · exact Or.inl ⟨⟨x.1, hx⟩, Fin.ext rfl⟩
  · by_cases hxN : x.1 = N
    · exact Or.inr (Or.inl (Fin.ext hxN))
    · exact Or.inr (Or.inr (Fin.ext (show x.1 = N + 1 by omega)))

private lemma dipoleColor_embed {N : ℕ} (G : Colored4DGraph N) (u y : Fin N) :
    dipoleColor G u (embedDipole y) = G.color y := by
  unfold dipoleColor embedDipole
  rw [dif_pos y.2]

private lemma dipoleColor_bNew {N : ℕ} (G : Colored4DGraph N) (u : Fin N) :
    dipoleColor G u (dipoleBNew N) = !(G.color u) := by
  unfold dipoleColor dipoleBNew
  rw [dif_neg (Nat.lt_irrefl N), if_pos rfl]

private lemma dipoleColor_wNew {N : ℕ} (G : Colored4DGraph N) (u : Fin N) :
    dipoleColor G u (dipoleWNew N) = G.color u := by
  unfold dipoleColor dipoleWNew
  dsimp only
  rw [dif_neg (by omega), if_neg (by omega)]

private lemma dipoleEdge_eq_c0_embed_u {N : ℕ} (G : Colored4DGraph N) (c0 : Fin 5) (u : Fin N) :
    dipoleEdge G c0 u c0 (embedDipole u) = dipoleBNew N := by
  unfold dipoleEdge embedDipole
  rw [if_pos rfl, dif_pos u.2, if_pos rfl]

private lemma dipoleEdge_eq_c0_embed_v {N : ℕ} (G : Colored4DGraph N) (c0 : Fin 5) (u : Fin N) :
    dipoleEdge G c0 u c0 (embedDipole (G.edge c0 u)) = dipoleWNew N := by
  unfold dipoleEdge embedDipole
  have hvu : G.edge c0 u ≠ u := G.edge_ne_self c0 u
  rw [if_pos rfl, dif_pos (G.edge c0 u).2, if_neg hvu, if_pos rfl]

private lemma dipoleEdge_eq_c0_embed_other {N : ℕ} (G : Colored4DGraph N) (c0 : Fin 5) (u y : Fin N)
    (hyu : y ≠ u) (hyv : y ≠ G.edge c0 u) :
    dipoleEdge G c0 u c0 (embedDipole y) = embedDipole (G.edge c0 y) := by
  unfold dipoleEdge embedDipole
  rw [if_pos rfl, dif_pos y.2, if_neg hyu, if_neg hyv]

private lemma dipoleEdge_eq_c0_bNew {N : ℕ} (G : Colored4DGraph N) (c0 : Fin 5) (u : Fin N) :
    dipoleEdge G c0 u c0 (dipoleBNew N) = embedDipole u := by
  unfold dipoleEdge dipoleBNew
  rw [if_pos rfl, dif_neg (Nat.lt_irrefl N), if_pos rfl]

private lemma dipoleEdge_eq_c0_wNew {N : ℕ} (G : Colored4DGraph N) (c0 : Fin 5) (u : Fin N) :
    dipoleEdge G c0 u c0 (dipoleWNew N) = embedDipole (G.edge c0 u) := by
  unfold dipoleEdge dipoleWNew
  dsimp only
  rw [if_pos rfl, dif_neg (by omega), if_neg (by omega)]

private lemma dipoleEdge_ne_c0_embed {N : ℕ} (G : Colored4DGraph N) (c0 : Fin 5) (u y : Fin N)
    {c : Fin 5} (hc : c ≠ c0) :
    dipoleEdge G c0 u c (embedDipole y) = embedDipole (G.edge c y) := by
  unfold dipoleEdge embedDipole
  rw [if_neg hc, dif_pos y.2]

private lemma dipoleEdge_ne_c0_bNew {N : ℕ} (G : Colored4DGraph N) (c0 : Fin 5) (u : Fin N)
    {c : Fin 5} (hc : c ≠ c0) :
    dipoleEdge G c0 u c (dipoleBNew N) = dipoleWNew N := by
  unfold dipoleEdge dipoleBNew
  rw [if_neg hc, dif_neg (Nat.lt_irrefl N), if_pos rfl]

private lemma dipoleEdge_ne_c0_wNew {N : ℕ} (G : Colored4DGraph N) (c0 : Fin 5) (u : Fin N)
    {c : Fin 5} (hc : c ≠ c0) :
    dipoleEdge G c0 u c (dipoleWNew N) = dipoleBNew N := by
  unfold dipoleEdge dipoleWNew
  dsimp only
  rw [if_neg hc, dif_neg (by omega), if_neg (by omega)]

private lemma dipoleEdge_invol {N : ℕ} (G : Colored4DGraph N) (c0 : Fin 5) (u : Fin N)
    (c : Fin 5) (x : Fin (N + 2)) :
    dipoleEdge G c0 u c (dipoleEdge G c0 u c x) = x := by
  by_cases hc : c = c0
  · subst hc
    rcases fin_add_two_cases x with ⟨y, rfl⟩ | rfl | rfl
    · by_cases hyu : y = u
      · subst hyu
        rw [dipoleEdge_eq_c0_embed_u, dipoleEdge_eq_c0_bNew]
      · by_cases hyv : y = G.edge c u
        · subst hyv
          rw [dipoleEdge_eq_c0_embed_v, dipoleEdge_eq_c0_wNew]
        · have hzu : G.edge c y ≠ u := fun h => hyv ((G.edge_eq_iff c y u).mp h).symm
          have hzv : G.edge c y ≠ G.edge c u := fun h => hyu (G.edge_injective c h)
          rw [dipoleEdge_eq_c0_embed_other G c u y hyu hyv,
            dipoleEdge_eq_c0_embed_other G c u (G.edge c y) hzu hzv, G.invol]
    · rw [dipoleEdge_eq_c0_bNew, dipoleEdge_eq_c0_embed_u]
    · rw [dipoleEdge_eq_c0_wNew, dipoleEdge_eq_c0_embed_v]
  · rcases fin_add_two_cases x with ⟨y, rfl⟩ | rfl | rfl
    · rw [dipoleEdge_ne_c0_embed G c0 u y hc, dipoleEdge_ne_c0_embed G c0 u (G.edge c y) hc,
        G.invol]
    · rw [dipoleEdge_ne_c0_bNew G c0 u hc, dipoleEdge_ne_c0_wNew G c0 u hc]
    · rw [dipoleEdge_ne_c0_wNew G c0 u hc, dipoleEdge_ne_c0_bNew G c0 u hc]

private lemma dipoleEdge_flip_color {N : ℕ} (G : Colored4DGraph N) (c0 : Fin 5) (u : Fin N)
    (c : Fin 5) (x : Fin (N + 2)) :
    dipoleColor G u (dipoleEdge G c0 u c x) = !(dipoleColor G u x) := by
  by_cases hc : c = c0
  · subst hc
    rcases fin_add_two_cases x with ⟨y, rfl⟩ | rfl | rfl
    · by_cases hyu : y = u
      · subst hyu
        rw [dipoleEdge_eq_c0_embed_u, dipoleColor_bNew, dipoleColor_embed]
      · by_cases hyv : y = G.edge c u
        · subst hyv
          rw [dipoleEdge_eq_c0_embed_v, dipoleColor_wNew, dipoleColor_embed, G.flip_color,
            Bool.not_not]
        · rw [dipoleEdge_eq_c0_embed_other G c u y hyu hyv, dipoleColor_embed, dipoleColor_embed,
            G.flip_color]
    · rw [dipoleEdge_eq_c0_bNew, dipoleColor_embed, dipoleColor_bNew, Bool.not_not]
    · rw [dipoleEdge_eq_c0_wNew, dipoleColor_embed, dipoleColor_wNew, G.flip_color]
  · rcases fin_add_two_cases x with ⟨y, rfl⟩ | rfl | rfl
    · rw [dipoleEdge_ne_c0_embed G c0 u y hc, dipoleColor_embed, dipoleColor_embed, G.flip_color]
    · rw [dipoleEdge_ne_c0_bNew G c0 u hc, dipoleColor_wNew, dipoleColor_bNew, Bool.not_not]
    · rw [dipoleEdge_ne_c0_wNew G c0 u hc, dipoleColor_bNew, dipoleColor_wNew]

/-- **Exact Colored 4D Bipartite 4-Dipole (Melonic `d`-Dipole) Insertion (`dipoleInsert`):**
for ANY 5-colored 4D bipartite dual graph `G : Colored4DGraph N`, color `c0 : Fin 5`, and vertex
`u : Fin N`, inserting a 4-dipole (melonic `d`-dipole, joined by 4 parallel internal edges `c ≠ c0`,
Ferri–Gagliardi 1982 / Gurau 2010, 2012) along edge `(u, G.edge c0 u)` produces a CERTIFIED
`Colored4DGraph (N + 2)` preserving involution AND opposite-color adjacency across ALL 5 colors
and ALL `N + 2` vertices! -/
def dipoleInsert {N : ℕ} (G : Colored4DGraph N) (c0 : Fin 5) (u : Fin N) :
    Colored4DGraph (N + 2) where
  color := dipoleColor G u
  edge := dipoleEdge G c0 u
  invol := dipoleEdge_invol G c0 u
  flip_color := dipoleEdge_flip_color G c0 u

/-- **Multigraph Witness (`dipoleInsert_not_isSimple`):**
because a 4-dipole (melonic `d`-dipole) insertion joins `b_new` and `w_new` by 4 parallel internal
edges (`c ≠ c0`), `dipoleInsert G c0 u` strictly exits `IsSimple` and operates on 5-colored
multigraphs / crystallized pseudomanifolds. -/
theorem dipoleInsert_not_isSimple {N : ℕ} (G : Colored4DGraph N) (c0 : Fin 5) (u : Fin N) :
    ¬ (dipoleInsert G c0 u).IsSimple := by
  intro hSimple
  let c₁ : Fin 5 := c0 + 1
  let c₂ : Fin 5 := c0 + 2
  have hc1 : c₁ ≠ c0 := by fin_cases c0 <;> decide
  have hc2 : c₂ ≠ c0 := by fin_cases c0 <;> decide
  have h12 : c₁ ≠ c₂ := by fin_cases c0 <;> decide
  have heq : (dipoleInsert G c0 u).edge c₁ (dipoleBNew N) =
      (dipoleInsert G c0 u).edge c₂ (dipoleBNew N) := by
    change dipoleEdge G c0 u c₁ (dipoleBNew N) = dipoleEdge G c0 u c₂ (dipoleBNew N)
    rw [dipoleEdge_ne_c0_bNew G c0 u hc1, dipoleEdge_ne_c0_bNew G c0 u hc2]
  exact h12 (hSimple (dipoleBNew N) c₁ c₂ heq)

/-- **Dynamical 4-Dipole (Melonic `d`-Dipole) Bipartite Invariance Theorem:**
for ANY `G : Colored4DGraph N`, `c0 : Fin 5`, `u : Fin N`, the 4-dipole-inserted graph
`G' := dipoleInsert G c0 u : Colored4DGraph (N + 2)` exits `IsSimple` (multigraph with 4 parallel
internal edges) while preserving:
1. Exact 5-color valence `G'.coloredDegree x = 5` at every vertex;
2. Strict 2-colorability (`Even n` for EVERY closed walk on `G'.toBipartiteGraph`);
3. Nonzero symmetric bipartite colored hopping matrix `G'.adjMatrix ≠ 0`;
4. Universal odd-order hopping trace vanishing `∀ k : ℕ, (G'.adjMatrix ^ (2 * k + 1)).trace = 0`;
5. Exact sublattice chiral anticommutation
   `gammaSub G'.color * G'.adjMatrix + G'.adjMatrix * gammaSub G'.color = 0`. -/
theorem dipoleInsert_preserves_bipartite_and_odd_traces {N : ℕ}
    (G : Colored4DGraph N) (c0 : Fin 5) (u : Fin N) :
    let G' := dipoleInsert G c0 u
    ¬ G'.IsSimple ∧
    (∀ x : Fin (N + 2), G'.coloredDegree x = 5) ∧
    (∀ {n : ℕ} (w : Fin (n + 1) → Fin (N + 2)),
      G'.toBipartiteGraph.IsValidWalk w → w (Fin.last n) = w 0 → Even n) ∧
    G'.adjMatrix ≠ 0 ∧
    IsBipartiteMatrix G'.color G'.adjMatrix ∧
    (∀ k : ℕ, (G'.adjMatrix ^ (2 * k + 1)).trace = 0) ∧
    gammaSub G'.color * G'.adjMatrix + G'.adjMatrix * gammaSub G'.color = 0 := by
  dsimp only
  set G' := dipoleInsert G c0 u
  have hbip : IsBipartiteMatrix G'.color G'.adjMatrix := G'.adjMatrix_bipartite
  exact ⟨dipoleInsert_not_isSimple G c0 u,
    G'.coloredDegree_eq_five,
    fun w hw hcl => G'.toBipartiteGraph.closed_walk_even hw hcl,
    G'.adjMatrix_ne_zero (by omega),
    hbip,
    fun k => trace_odd_pow_bipartite_zero G'.color G'.adjMatrix hbip k,
    (gammaSub_anticomm_bipartite G'.color G'.adjMatrix hbip).2.2.2⟩

/-! ### Non-Vacuous Concrete Base Witness: Minimal 2-Simplex Colored `S⁴` & 4-Vertex Dipole Descendant -/

/-- Minimal 2-simplex 5-colored 4-sphere (`S⁴` melon / supermelon) on `Fin 2`:
`color 0 = false`, `color 1 = true`, `edge c 0 = 1`, `edge c 1 = 0` for all `c : Fin 5`. -/
def minimalColoredS4 : Colored4DGraph 2 where
  color := fun i => decide (i.1 = 1)
  edge := fun _ i => if i = 0 then 1 else 0
  invol := fun _ i => by fin_cases i <;> decide
  flip_color := fun _ i => by fin_cases i <;> decide

/-- Concrete 4-vertex 5-colored 4-sphere produced by a dynamical 4-dipole (melonic `d`-dipole)
insertion on `minimalColoredS4` at `(c0 = 0, u = 0)`. -/
def dipoleMinimalS4 : Colored4DGraph 4 := dipoleInsert minimalColoredS4 0 0

lemma dipoleMinimalS4_sq_trace : (dipoleMinimalS4.adjMatrix ^ 2).trace = 68 := by
  have h01 : dipoleMinimalS4.adjMatrix 0 1 = 4 := by
    simp only [Colored4DGraph.adjMatrix, Matrix.of_apply]
    have hc : (Finset.univ.filter (fun c : Fin 5 => dipoleMinimalS4.edge c 0 = 1)).card = 4 := by
      decide
    rw [hc]; norm_num
  have h02 : dipoleMinimalS4.adjMatrix 0 2 = 1 := by
    simp only [Colored4DGraph.adjMatrix, Matrix.of_apply]
    have hc : (Finset.univ.filter (fun c : Fin 5 => dipoleMinimalS4.edge c 0 = 2)).card = 1 := by
      decide
    rw [hc]; norm_num
  have h00 : dipoleMinimalS4.adjMatrix 0 0 = 0 := by
    simp only [Colored4DGraph.adjMatrix, Matrix.of_apply]
    have hc : (Finset.univ.filter (fun c : Fin 5 => dipoleMinimalS4.edge c 0 = 0)).card = 0 := by
      decide
    rw [hc]; norm_num
  have h03 : dipoleMinimalS4.adjMatrix 0 3 = 0 := by
    simp only [Colored4DGraph.adjMatrix, Matrix.of_apply]
    have hc : (Finset.univ.filter (fun c : Fin 5 => dipoleMinimalS4.edge c 0 = 3)).card = 0 := by
      decide
    rw [hc]; norm_num
  have h10 : dipoleMinimalS4.adjMatrix 1 0 = 4 := by
    simp only [Colored4DGraph.adjMatrix, Matrix.of_apply]
    have hc : (Finset.univ.filter (fun c : Fin 5 => dipoleMinimalS4.edge c 1 = 0)).card = 4 := by
      decide
    rw [hc]; norm_num
  have h11 : dipoleMinimalS4.adjMatrix 1 1 = 0 := by
    simp only [Colored4DGraph.adjMatrix, Matrix.of_apply]
    have hc : (Finset.univ.filter (fun c : Fin 5 => dipoleMinimalS4.edge c 1 = 1)).card = 0 := by
      decide
    rw [hc]; norm_num
  have h12 : dipoleMinimalS4.adjMatrix 1 2 = 0 := by
    simp only [Colored4DGraph.adjMatrix, Matrix.of_apply]
    have hc : (Finset.univ.filter (fun c : Fin 5 => dipoleMinimalS4.edge c 1 = 2)).card = 0 := by
      decide
    rw [hc]; norm_num
  have h13 : dipoleMinimalS4.adjMatrix 1 3 = 1 := by
    simp only [Colored4DGraph.adjMatrix, Matrix.of_apply]
    have hc : (Finset.univ.filter (fun c : Fin 5 => dipoleMinimalS4.edge c 1 = 3)).card = 1 := by
      decide
    rw [hc]; norm_num
  have h20 : dipoleMinimalS4.adjMatrix 2 0 = 1 := by
    simp only [Colored4DGraph.adjMatrix, Matrix.of_apply]
    have hc : (Finset.univ.filter (fun c : Fin 5 => dipoleMinimalS4.edge c 2 = 0)).card = 1 := by
      decide
    rw [hc]; norm_num
  have h21 : dipoleMinimalS4.adjMatrix 2 1 = 0 := by
    simp only [Colored4DGraph.adjMatrix, Matrix.of_apply]
    have hc : (Finset.univ.filter (fun c : Fin 5 => dipoleMinimalS4.edge c 2 = 1)).card = 0 := by
      decide
    rw [hc]; norm_num
  have h22 : dipoleMinimalS4.adjMatrix 2 2 = 0 := by
    simp only [Colored4DGraph.adjMatrix, Matrix.of_apply]
    have hc : (Finset.univ.filter (fun c : Fin 5 => dipoleMinimalS4.edge c 2 = 2)).card = 0 := by
      decide
    rw [hc]; norm_num
  have h23 : dipoleMinimalS4.adjMatrix 2 3 = 4 := by
    simp only [Colored4DGraph.adjMatrix, Matrix.of_apply]
    have hc : (Finset.univ.filter (fun c : Fin 5 => dipoleMinimalS4.edge c 2 = 3)).card = 4 := by
      decide
    rw [hc]; norm_num
  have h30 : dipoleMinimalS4.adjMatrix 3 0 = 0 := by
    simp only [Colored4DGraph.adjMatrix, Matrix.of_apply]
    have hc : (Finset.univ.filter (fun c : Fin 5 => dipoleMinimalS4.edge c 3 = 0)).card = 0 := by
      decide
    rw [hc]; norm_num
  have h31 : dipoleMinimalS4.adjMatrix 3 1 = 1 := by
    simp only [Colored4DGraph.adjMatrix, Matrix.of_apply]
    have hc : (Finset.univ.filter (fun c : Fin 5 => dipoleMinimalS4.edge c 3 = 1)).card = 1 := by
      decide
    rw [hc]; norm_num
  have h32 : dipoleMinimalS4.adjMatrix 3 2 = 4 := by
    simp only [Colored4DGraph.adjMatrix, Matrix.of_apply]
    have hc : (Finset.univ.filter (fun c : Fin 5 => dipoleMinimalS4.edge c 3 = 2)).card = 4 := by
      decide
    rw [hc]; norm_num
  have h33 : dipoleMinimalS4.adjMatrix 3 3 = 0 := by
    simp only [Colored4DGraph.adjMatrix, Matrix.of_apply]
    have hc : (Finset.univ.filter (fun c : Fin 5 => dipoleMinimalS4.edge c 3 = 3)).card = 0 := by
      decide
    rw [hc]; norm_num
  rw [Matrix.trace]
  change (∑ u : Fin 4, (dipoleMinimalS4.adjMatrix ^ 2) u u) = 68
  simp only [sq, Matrix.mul_apply, Fin.sum_univ_four,
    h00, h01, h02, h03, h10, h11, h12, h13, h20, h21, h22, h23, h30, h31, h32, h33]
  norm_num

/-! ### Simple 32-Vertex 5-Colored 4-Sphere Dual Witness (`Q₅ = (∂β⁵)*`) -/

private lemma q5ColorBits_flip_local (s : Fin 5 → Bool) (k : Fin 5) :
    q5ColorBits (Function.update s k (!(s k))) = !(q5ColorBits s) := by
  fin_cases k <;> cases h0 : s 0 <;> cases h1 : s 1 <;> cases h2 : s 2 <;>
    cases h3 : s 3 <;> cases h4 : s 4 <;>
    simp [q5ColorBits, Function.update, h0, h1, h2, h3, h4]

/-- The 32-vertex 5-cube `Q₅ = (∂β⁵)*` realized directly as a simple `Colored4DGraph 32`,
where color `c : Fin 5` flips coordinate bit `c`. -/
def q5Colored4D : Colored4DGraph 32 where
  color := q5Color
  edge := fun c u => bitsToFin32 (Function.update (fin32ToBits u) c (!(fin32ToBits u c)))
  invol := fun c u => by
    rw [fin32ToBits_bitsToFin32]
    have hupd :
        Function.update (Function.update (fin32ToBits u) c (!(fin32ToBits u c))) c
          (!(Function.update (fin32ToBits u) c (!(fin32ToBits u c)) c)) = fin32ToBits u := by
      funext k
      by_cases hk : k = c
      · subst hk; simp
      · simp [Function.update, hk]
    rw [hupd, bitsToFin32_fin32ToBits]
  flip_color := fun c u => by
    unfold q5Color
    rw [fin32ToBits_bitsToFin32, q5ColorBits_flip_local]

lemma q5Colored4D_isSimple : q5Colored4D.IsSimple := by
  intro u c₁ c₂ heq
  have hbits := congrArg fin32ToBits heq
  change fin32ToBits (bitsToFin32 (Function.update (fin32ToBits u) c₁ (!(fin32ToBits u c₁)))) =
    fin32ToBits (bitsToFin32 (Function.update (fin32ToBits u) c₂ (!(fin32ToBits u c₂)))) at hbits
  rw [fin32ToBits_bitsToFin32, fin32ToBits_bitsToFin32] at hbits
  by_contra hne
  have hval := congrFun hbits c₁
  rw [Function.update_self, Function.update_of_ne hne] at hval
  cases hb : fin32ToBits u c₁ <;> simp [hb] at hval

/-- **Part 3 Headline Theorem (Module 65, `.mathematics`):**
1. Strict finite-neighborhood locality for ANY local hinge/vertex measure `∑ x, w (o x)`,
   contrasted against global-log non-locality (`ln(S_ext + b) - ln(S_ext + a)` varies with `S_ext`);
2. Exact 5-colored 4D bipartite 4-dipole (melonic `d`-dipole) insertion invariance: for EVERY
   `G : Colored4DGraph N`, `c0 : Fin 5`, `u : Fin N`, `dipoleInsert G c0 u : Colored4DGraph (N + 2)`
   exits `IsSimple` (`¬ G'.IsSimple`) while preserving 5-color valence, even closed walks, nonzero
   bipartite hopping matrix, `∀ k, Tr(H^(2k+1)) = 0`, and `{Γ_sub, H} = 0`;
3. Concrete non-vacuous witnesses: `dipoleMinimalS4 = dipoleInsert minimalColoredS4 0 0` (4-vertex
   colored 4-sphere with `¬ dipoleMinimalS4.IsSimple`, `Tr(H²) = 68`, `∀ k, Tr(H^(2k+1)) = 0`,
   `{Γ_sub, H} = 0`) and simple 32-vertex `q5Colored4D` (`Q₅ = (∂β⁵)*`).

**HARD BOUNDARY:** (i) `dipoleInsert` creates 4 parallel internal edges (`c ≠ c0`), so it exits
`IsSimple` (`dipoleInsert_not_isSimple`) and operates strictly on 5-colored multigraphs /
crystallized pseudomanifolds; (ii) pure melonic 4-dipole insertions alone generate only melonic
(branched-polymer) 4-spheres (`d_H = 2, d_s = 4/3`) unless paired with non-melonic color-switch /
2-dipole moves; and (iii) does NOT prove ergodicity, detailed balance, or de Sitter phase emergence. -/
theorem local_4d_measure_and_colored_dipole_bipartite_invariance :
    (∀ {I : Type} [Fintype I] [DecidableEq I] (w : ℕ → ℝ) (o o' : I → ℕ) (U : Finset I),
      (∀ x : I, x ∉ U → o' x = o x) →
      (∑ x : I, w (o' x)) - (∑ x : I, w (o x)) = ∑ x ∈ U, (w (o' x) - w (o x))) ∧
    (∀ S1 S2 a b : ℝ, S1 ≠ S2 → a ≠ b →
      0 < S1 + a → 0 < S1 + b → 0 < S2 + a → 0 < S2 + b →
      Real.log (S1 + b) - Real.log (S1 + a) ≠ Real.log (S2 + b) - Real.log (S2 + a)) ∧
    (∀ {N : ℕ} (G : Colored4DGraph N) (c0 : Fin 5) (u : Fin N),
      let G' := dipoleInsert G c0 u
      ¬ G'.IsSimple ∧
      (∀ x : Fin (N + 2), G'.coloredDegree x = 5) ∧
      (∀ {n : ℕ} (w : Fin (n + 1) → Fin (N + 2)),
        G'.toBipartiteGraph.IsValidWalk w → w (Fin.last n) = w 0 → Even n) ∧
      G'.adjMatrix ≠ 0 ∧
      (∀ k : ℕ, (G'.adjMatrix ^ (2 * k + 1)).trace = 0) ∧
      gammaSub G'.color * G'.adjMatrix + G'.adjMatrix * gammaSub G'.color = 0) ∧
    (¬ dipoleMinimalS4.IsSimple ∧
      dipoleMinimalS4.adjMatrix ≠ 0 ∧
      (dipoleMinimalS4.adjMatrix ^ 2).trace = 68 ∧
      (∀ k : ℕ, (dipoleMinimalS4.adjMatrix ^ (2 * k + 1)).trace = 0) ∧
      gammaSub dipoleMinimalS4.color * dipoleMinimalS4.adjMatrix +
        dipoleMinimalS4.adjMatrix * gammaSub dipoleMinimalS4.color = 0 ∧
      q5Colored4D.IsSimple) := by
  refine ⟨fun w o o' U h => local_action_diff_supported_on_neighborhood w o o' U h,
    fun S1 S2 a b hS hab h1a h1b h2a h2b => global_log_sum_nonlocal_contrast hS hab h1a h1b h2a h2b,
    fun G c0 u => ?_,
    ?_⟩
  · have hd := dipoleInsert_preserves_bipartite_and_odd_traces G c0 u
    exact ⟨hd.1, hd.2.1, hd.2.2.1, hd.2.2.2.1, hd.2.2.2.2.2.1, hd.2.2.2.2.2.2⟩
  · have hd := dipoleInsert_preserves_bipartite_and_odd_traces minimalColoredS4 0 0
    exact ⟨hd.1, hd.2.2.2.1, dipoleMinimalS4_sq_trace, hd.2.2.2.2.2.1, hd.2.2.2.2.2.2,
      q5Colored4D_isSimple⟩

end Local4DMeasureAndColoredDipole

/-! ## Part 4 — Strict Typed Bridge into `UnifiedPhysicsInterface.SubstrateSpec`
(`root := .rooted`, 100% Conjunct Coverage, ZERO Piggybacking) -/

section SubstrateBossFightBridge

noncomputable section

/-- Rung-0 `Coherence Capital`-weighted colored dual-graph hopping operator on `G : Colored4DGraph N`:
`H_S(G) = capital (R0 S.K_4D) S.K_4D • G.adjMatrix`. -/
def substrateColoredHopping (S : SubstrateSpec) {N : ℕ} (G : Colored4DGraph N) :
    Matrix (Fin N) (Fin N) ℂ :=
  (capital (Foundation.Bessel.R0 S.K_4D) S.K_4D : ℂ) • G.adjMatrix

/-- Exact functor turning any simple 5-colored 4D bipartite dual graph `G : Colored4DGraph N` into
a `Mod63.BipartiteDualSubstrate S N` whenever `S.r_4D = 5`, with `Coherence Capital`-scaled hopping
`substrateColoredHopping S G`. -/
def Colored4DGraph.toBipartiteDualSubstrate (S : SubstrateSpec) (h_r4 : S.r_4D = 5)
    {N : ℕ} (G : Colored4DGraph N) (hSimple : G.IsSimple) :
    BipartiteDualSubstrate S N where
  color := G.color
  adj := G.adjBool
  adj_symm := G.adjBool_symm
  adj_bipartite := G.adjBool_bipartite
  regular := fun u => by rw [h_r4]; exact G.simple_degree_eq_five hSimple u
  H := substrateColoredHopping S G
  H_support := fun u v hnz => by
    apply G.adjMatrix_support u v
    intro h0
    apply hnz
    simp [substrateColoredHopping, h0]

/-- Typed bridge modeling definition wiring the effective 4D Einstein–Hilbert minisuperspace kinetic
coupling directly to Rung-0 `Coherence Capital` (not a dynamically derived RG flow from `Spine.clr`):
`Γ_S = 1 / capital (R0 S.K_4D) S.K_4D > 0`
(so the kinetic stiffness `2 / Γ_S = 2 * capital (R0 S.K_4D) S.K_4D = 2 * F_Bessel S.K_4D`). -/
def ehGammaOfSubstrate (S : SubstrateSpec) : ℝ :=
  1 / capital (Foundation.Bessel.R0 S.K_4D) S.K_4D

/-- Typed bridge modeling definition for a strictly-local 4D vertex/hinge weight built from the Rung-0
CLR von Mises potential `vonMisesPotential` at the substrate's equilibrium `S.K_4D` and learning
rate `S.η` (not a dynamically derived RG flow from `Spine.clr`):
`localClrWeight S o = vonMisesPotential S.η (o : ℝ) 1 S.K_4D`.
The physical hinge/simplex coordination domain is `o ≥ 1` (`o = 0` uses Lean's total `x / 0 = 0`
division convention). -/
def localClrWeight (S : SubstrateSpec) (o : ℕ) : ℝ :=
  vonMisesPotential S.η (o : ℝ) 1 S.K_4D

lemma ehGammaOfSubstrate_pos (S : SubstrateSpec) : 0 < ehGammaOfSubstrate S :=
  one_div_pos.mpr S.capital_4D_pos.1

lemma substrateColoredHopping_bipartite (S : SubstrateSpec) {N : ℕ} (G : Colored4DGraph N) :
    IsBipartiteMatrix G.color (substrateColoredHopping S G) := by
  intro u v hnz
  apply G.adjMatrix_bipartite u v
  intro h0
  apply hnz
  simp [substrateColoredHopping, h0]

lemma substrateColoredHopping_ne_zero (S : SubstrateSpec) {N : ℕ}
    (G : Colored4DGraph N) (hN : 0 < N) :
    substrateColoredHopping S G ≠ 0 := by
  intro h0
  have hcap_ne : (capital (Foundation.Bessel.R0 S.K_4D) S.K_4D : ℂ) ≠ 0 :=
    Complex.ofReal_ne_zero.mpr S.capital_4D_pos.1.ne'
  apply G.adjMatrix_ne_zero hN
  ext u v
  have huv := congrFun (congrFun h0 u) v
  simp only [substrateColoredHopping, Matrix.smul_apply, smul_eq_mul, Matrix.zero_apply] at huv
  exact (mul_eq_zero.mp huv).resolve_left hcap_ne

/-- Direct Rung-0 `Spine.clr` stationarity of the von Mises local measure potential at `S.r_4D` and
`S.K_4D`: `d/dK vonMisesPotential S.η (S.r_4D : ℝ) 1 K |_{K = S.K_4D} = 0`. -/
lemma substrate_vonMises_stationary_at_K4D (S : SubstrateSpec) :
    HasDerivAt (fun K => vonMisesPotential S.η (S.r_4D : ℝ) 1 K) 0 S.K_4D := by
  have hgrad := clr_is_gradient S.η (1 / (S.r_4D : ℝ)) 0 S.K_4D
  rw [one_div_one_div, Real.cos_zero, S.h_clr_4D, neg_zero] at hgrad
  exact hgrad

/-- **Part 4 Headline Theorem (Module 65, `.rooted` / `eft_interface_bridged`, 100% Conjunct
Coverage, ZERO Piggybacking):**
For ANY Rung-0 `S : SubstrateSpec` at the 4D simplicial coordination number `h_r4 : S.r_4D = 5`,
ANY 5-colored bipartite dual graph `G : Colored4DGraph N` with 4-dipole target `(c0, u)`:
1. **Simple Colored-to-`SubstrateSpec` Dual Functor & `S.r_4D`-Valence:**
   Every vertex of `G` has colored valence `G.coloredDegree x = S.r_4D`, and whenever `G.IsSimple`,
   `G.toBipartiteDualSubstrate S h_r4 hSimple` yields a certified `Mod63.BipartiteDualSubstrate S N`
   carrying `substrateColoredHopping S G` with vanishing odd traces and chiral anticommutation;
2. **Dynamical Colored 4-Dipole (Melonic `d`-Dipole) Invariance on `S`:**
   `G' := dipoleInsert G c0 u : Colored4DGraph (N + 2)` preserves `∀ x, G'.coloredDegree x = S.r_4D`,
   `∑ x, G'.coloredDegree x = (N + 2) * S.r_4D`, `substrateColoredHopping S G' ≠ 0`,
   `∀ k, ((substrateColoredHopping S G') ^ (2 * k + 1)).trace = 0`, and
   `gammaSub G'.color * substrateColoredHopping S G' + substrateColoredHopping S G' * gammaSub G'.color = 0`;
3. **`Coherence Capital` → 4D Einstein–Hilbert Minisuperspace Stiffness & Newton Constant:**
   Setting `Γ_S := ehGammaOfSubstrate S = 1 / capital (R0 S.K_4D) S.K_4D > 0`, for ANY periodic
   `T ≥ 3`, positive 3-volumes `Vbar`, fluctuations `δV`, slice `t`, and geometric factor `c_G > 0`:
   - positive-semidefinite effective minisuperspace kinetic form `0 ≤ ehKineticForm Γ_S Vbar δV`
     with exact constant zero-mode kernel (`∀ t, δV (t + 1) = δV t` and `∀ t₁ t₂, δV t₁ = δV t₂`),
   - `-Vbar t * ehKineticHessian Γ_S Vbar t (t + 1) = 2 * capital (R0 S.K_4D) S.K_4D = 2 * F_Bessel S.K_4D`,
   - `newtonG_from_Gamma c_G Γ_S = c_G / capital (R0 S.K_4D) S.K_4D = 2 * c_G / (-Vbar t * ehKineticHessian Γ_S Vbar t (t + 1))`;
4. **Strict Finite-Neighborhood Locality & `Spine.clr` Stationarity of `localClrWeight S`:**
   For ANY finite index set `I` and configurations `o, o'` agreeing outside `U : Finset I`,
   `(∑ x, localClrWeight S (o' x)) - (∑ x, localClrWeight S (o x)) =
     ∑ x ∈ U, (localClrWeight S (o' x) - localClrWeight S (o x))`, AND
   `HasDerivAt (fun K => vonMisesPotential S.η (S.r_4D : ℝ) 1 K) 0 S.K_4D`.

**HARD BOUNDARY:** `ehGammaOfSubstrate S` and `localClrWeight S o` are **typed bridge modeling
definitions** (not dynamically derived RG flows from `Spine.clr`), and `o ≥ 1` is the physical
hinge/simplex coordination domain (`o = 0` uses Lean's total `x / 0 = 0` division convention).
Every conjunct here is an exact algebraic, differential, or combinatorial theorem parametrically
wired to `S : SubstrateSpec`. Actual non-perturbative emergence of a 4D de Sitter phase, tridiagonal
empirical `C⁻¹`, and `r⁻²` Poisson-inverted metric correlator in Monte Carlo MUST be tested
numerically by `EXP-LP-062`. -/
theorem local_measure_and_dynamical_bipartite_dipole_substrate_bridge
    (S : SubstrateSpec) (h_r4 : S.r_4D = 5)
    {N : ℕ} (G : Colored4DGraph N) (c0 : Fin 5) (u : Fin N) :
    -- (1) Exact S.r_4D colored valence & simple Colored4DGraph → BipartiteDualSubstrate S N functor
    ((∀ x : Fin N, G.coloredDegree x = S.r_4D) ∧
      (∀ hSimple : G.IsSimple,
        let D := G.toBipartiteDualSubstrate S h_r4 hSimple
        D.H = substrateColoredHopping S G ∧
        (∑ x : Fin N, (Finset.univ.filter (fun y : Fin N => D.adj x y = true)).card) = N * S.r_4D ∧
        (∀ k : ℕ, (D.H ^ (2 * k + 1)).trace = 0) ∧
        gammaSub D.color * D.H + D.H * gammaSub D.color = 0)) ∧
    -- (2) Dynamical 4-dipole (melonic d-dipole) insertion invariance wired to S.r_4D and substrateColoredHopping S
    (let G' := dipoleInsert G c0 u;
      (∀ x : Fin (N + 2), G'.coloredDegree x = S.r_4D) ∧
      (∑ x : Fin (N + 2), G'.coloredDegree x) = (N + 2) * S.r_4D ∧
      substrateColoredHopping S G' ≠ 0 ∧
      (∀ k : ℕ, ((substrateColoredHopping S G') ^ (2 * k + 1)).trace = 0) ∧
      gammaSub G'.color * substrateColoredHopping S G' +
        substrateColoredHopping S G' * gammaSub G'.color = 0) ∧
    -- (3) Coherence Capital wired into 4D Einstein-Hilbert minisuperspace Hessian & Newton G_N
    (0 < ehGammaOfSubstrate S ∧
      ∀ {T : ℕ} [NeZero T], 3 ≤ T →
      ∀ (Vbar : Fin T → ℝ), (∀ t : Fin T, 0 < Vbar t) →
      (∀ δV : Fin T → ℝ,
        0 ≤ ehKineticForm (ehGammaOfSubstrate S) Vbar δV ∧
        (ehKineticForm (ehGammaOfSubstrate S) Vbar δV = 0 ↔
          ∀ t : Fin T, δV (t + 1) = δV t) ∧
        (ehKineticForm (ehGammaOfSubstrate S) Vbar δV = 0 ↔
          ∀ t₁ t₂ : Fin T, δV t₁ = δV t₂)) ∧
      (∀ (t : Fin T) (c_G : ℝ), 0 < c_G →
        -Vbar t * ehKineticHessian (ehGammaOfSubstrate S) Vbar t (t + 1) =
          2 * capital (Foundation.Bessel.R0 S.K_4D) S.K_4D ∧
        -Vbar t * ehKineticHessian (ehGammaOfSubstrate S) Vbar t (t + 1) =
          2 * F_Bessel S.K_4D ∧
        newtonG_from_Gamma c_G (ehGammaOfSubstrate S) =
          c_G / capital (Foundation.Bessel.R0 S.K_4D) S.K_4D ∧
        newtonG_from_Gamma c_G (ehGammaOfSubstrate S) =
          2 * c_G / (-Vbar t * ehKineticHessian (ehGammaOfSubstrate S) Vbar t (t + 1)))) ∧
    -- (4) Strict finite-neighborhood locality & Spine.clr stationarity of localClrWeight S
    (HasDerivAt (fun K => vonMisesPotential S.η (S.r_4D : ℝ) 1 K) 0 S.K_4D ∧
      ∀ {I : Type} [Fintype I] [DecidableEq I] (o o' : I → ℕ) (U : Finset I),
        (∀ x : I, x ∉ U → o' x = o x) →
        (∑ x : I, localClrWeight S (o' x)) - (∑ x : I, localClrWeight S (o x)) =
          ∑ x ∈ U, (localClrWeight S (o' x) - localClrWeight S (o x))) := by
  have hcap := S.capital_4D_pos
  have hΓS_pos : 0 < ehGammaOfSubstrate S := ehGammaOfSubstrate_pos S
  refine ⟨?_, ?_, ?_, ?_⟩
  · refine ⟨fun x => by rw [h_r4]; exact G.coloredDegree_eq_five x, fun hSimple => ?_⟩
    dsimp only
    set D := G.toBipartiteDualSubstrate S h_r4 hSimple
    have hbip : IsBipartiteMatrix D.color D.H := D.H_bipartite
    have hhand :
        (∑ x : Fin N, (Finset.univ.filter (fun y : Fin N => D.adj x y = true)).card) =
          N * S.r_4D := by
      rw [Finset.sum_congr rfl fun x _ => D.regular x, Finset.sum_const, Finset.card_univ,
        Fintype.card_fin, smul_eq_mul]
    exact ⟨rfl, hhand,
      fun k => trace_odd_pow_bipartite_zero D.color D.H hbip k,
      (gammaSub_anticomm_bipartite D.color D.H hbip).2.2.2⟩
  · dsimp only
    set G' := dipoleInsert G c0 u
    have hdeg' : ∀ x : Fin (N + 2), G'.coloredDegree x = S.r_4D := fun x => by
      rw [h_r4]; exact G'.coloredDegree_eq_five x
    have hsum' : (∑ x : Fin (N + 2), G'.coloredDegree x) = (N + 2) * S.r_4D := by
      rw [Finset.sum_congr rfl fun x _ => hdeg' x, Finset.sum_const, Finset.card_univ,
        Fintype.card_fin, smul_eq_mul]
    have hbip' : IsBipartiteMatrix G'.color (substrateColoredHopping S G') :=
      substrateColoredHopping_bipartite S G'
    exact ⟨hdeg', hsum', substrateColoredHopping_ne_zero S G' (by omega),
      fun k => trace_odd_pow_bipartite_zero G'.color (substrateColoredHopping S G') hbip' k,
      (gammaSub_anticomm_bipartite G'.color (substrateColoredHopping S G') hbip').2.2.2⟩
  · refine ⟨hΓS_pos, ?_⟩
    intro T _ hT Vbar hV
    refine ⟨fun δV => ?_, fun t c_G hcG => ?_⟩
    · have hker := ehKineticForm_nonneg_and_kernel hΓS_pos Vbar δV hV
      exact ⟨hker.1, hker.2.1, hker.2.1.trans hker.2.2⟩
    · have hex := ehKineticHessian_newtonG_extraction hT hΓS_pos hcG Vbar hV t
      have hC_ne : capital (Foundation.Bessel.R0 S.K_4D) S.K_4D ≠ 0 := hcap.1.ne'
      have hstiff :
          -Vbar t * ehKineticHessian (ehGammaOfSubstrate S) Vbar t (t + 1) =
            2 * capital (Foundation.Bessel.R0 S.K_4D) S.K_4D := by
        rw [hex.1]
        unfold ehGammaOfSubstrate
        field_simp
      have hstiff_F :
          -Vbar t * ehKineticHessian (ehGammaOfSubstrate S) Vbar t (t + 1) =
            2 * F_Bessel S.K_4D := by
        rw [hstiff, hcap.2]
      have hGN :
          newtonG_from_Gamma c_G (ehGammaOfSubstrate S) =
            c_G / capital (Foundation.Bessel.R0 S.K_4D) S.K_4D := by
        unfold newtonG_from_Gamma ehGammaOfSubstrate
        ring
      exact ⟨hstiff, hstiff_F, hGN, hex.2.2⟩
  · exact ⟨substrate_vonMises_stationary_at_K4D S,
      fun o o' U h => local_action_diff_supported_on_neighborhood (localClrWeight S) o o' U h⟩

/-- **Non-Vacuous Canonical Boss-Fight Substrate Instantiation:**
instantiates `local_measure_and_dynamical_bipartite_dipole_substrate_bridge` directly on
Module 62's `canonicalSubstrate_exists` (`r_4D = 5`, `K_4D ∈ (1, 2)`), realizing:
- the simple 32-vertex `Q₅ = (∂β⁵)*` `BipartiteDualSubstrate S 32` via `q5Colored4D`,
- the dynamically dipole-inserted 4-vertex colored 4-sphere `dipoleMinimalS4`,
- exact `Coherence Capital` minisuperspace stiffness on `T = 4` periodic slices, and
- exact Rung-0 `Spine.clr` stationarity and strict neighborhood locality of `localClrWeight S`. -/
theorem canonical_boss_fight_substrate_instantiation :
    ∃ (S : SubstrateSpec) (Dq5 : BipartiteDualSubstrate S 32),
      S.r_4D = 5 ∧
      (1 : ℝ) < S.K_4D ∧ S.K_4D < 2 ∧
      Dq5.H = substrateColoredHopping S q5Colored4D ∧
      Dq5.H ≠ 0 ∧
      (∀ k : ℕ, (Dq5.H ^ (2 * k + 1)).trace = 0) ∧
      gammaSub Dq5.color * Dq5.H + Dq5.H * gammaSub Dq5.color = 0 ∧
      (∀ x : Fin 4, dipoleMinimalS4.coloredDegree x = S.r_4D) ∧
      substrateColoredHopping S dipoleMinimalS4 ≠ 0 ∧
      (∀ k : ℕ, ((substrateColoredHopping S dipoleMinimalS4) ^ (2 * k + 1)).trace = 0) ∧
      (gammaSub dipoleMinimalS4.color * substrateColoredHopping S dipoleMinimalS4 +
        substrateColoredHopping S dipoleMinimalS4 * gammaSub dipoleMinimalS4.color = 0) ∧
      0 < ehGammaOfSubstrate S ∧
      -(1 : ℝ) * ehKineticHessian (ehGammaOfSubstrate S) (fun _ : Fin 4 => (1 : ℝ)) 0 (0 + 1) =
        2 * capital (Foundation.Bessel.R0 S.K_4D) S.K_4D ∧
      HasDerivAt (fun K => vonMisesPotential S.η (S.r_4D : ℝ) 1 K) 0 S.K_4D := by
  obtain ⟨S, hr4, _, hK4_lo, hK4_hi, _, _, _, _, _⟩ := canonicalSubstrate_exists
  let Dq5 := q5Colored4D.toBipartiteDualSubstrate S hr4 q5Colored4D_isSimple
  have hbr_q5 := local_measure_and_dynamical_bipartite_dipole_substrate_bridge S hr4 q5Colored4D 0 0
  have hbr_min := local_measure_and_dynamical_bipartite_dipole_substrate_bridge S hr4 minimalColoredS4 0 0
  have hDq5_spec := hbr_q5.1.2 q5Colored4D_isSimple
  have hEH := (hbr_min.2.2.1.2 (T := 4) (by omega) (fun _ => (1 : ℝ)) (fun _ => zero_lt_one)).2
    0 1 zero_lt_one
  refine ⟨S, Dq5, hr4, hK4_lo, hK4_hi, hDq5_spec.1,
    by rw [hDq5_spec.1]; exact substrateColoredHopping_ne_zero S q5Colored4D (by omega),
    hDq5_spec.2.2.1, hDq5_spec.2.2.2,
    hbr_min.2.1.1, hbr_min.2.1.2.2.1, hbr_min.2.1.2.2.2.1, hbr_min.2.1.2.2.2.2,
    hbr_min.2.2.1.1, hEH.1, hbr_min.2.2.2.1⟩

end

end SubstrateBossFightBridge

/-! ## Part 5 — Registered Rung-2 `NodeMeta` Entries (4 Cleanly Separated, Honestly Classified Nodes) -/

section RegisteredNodes

def node_propagator_derivative_order_scaling_4d : NodeMeta :=
  { decl := ``propagator_derivative_order_scaling_4d,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod63.{propMassless4D}",
      "MODEL: 4D Euclidean massless metric/potential propagator propMetric4D c r = c / r², 1D radial 2nd-derivative template propConn4D c r = 6 c / r⁴, and 1D radial 4th-derivative template propCurv4D c r = 120 c / r⁶",
      "SCOPE: proves exact identification propMetric4D = propMassless4D, exact 4-step 1D radial derivative chain (c/r² → -2c/r³ → 6c/r⁴ → -24c/r⁵ → 120c/r⁶), exact scale ratios (1/λ², 1/λ⁴, 1/λ⁶), and exact log-log slopes (-2, -4, -6) with strict ordering -6 < -4 < -2. HARD BOUNDARY: propConn4D (6c/r⁴) and propCurv4D (120c/r⁶) are 1D radial derivative templates (∂_r², ∂_r⁴) illustrating derivative-order power-counting (-2, -4, -6), NOT full 4D tensorial correlators (∂_μ∂_ν, where Δ_4(1/r²) = 0 for r > 0, separated-point linearized vacuum ⟨R R⟩ = 0, and r⁻⁶ scaling applies to Riemann/Weyl tensor or off-shell lattice curvature correlators with tensorial prefactors); does not prove dynamical graviton emergence in Monte Carlo"
    ],
    title := "PART 1 (MOD 65) — EXACT 4D DERIVATIVE-ORDER PROPAGATOR SCALING (`r⁻²` METRIC VS. `r⁻⁴`/`r⁻⁶` 1D RADIAL DERIVATIVE TEMPLATES): proves 4-step 1D radial chain `∂_r²(c/r²)=6c/r⁴`, `∂_r⁴(c/r²)=120c/r⁶`, and exact log-log slopes `-6 < -4 < -2`",
    paper := "Foundation/Rung2_Matter_3D/EinsteinHilbertMinisuperspacePropagatorAndLocal4DMeasure.lean (Module 65, Part 1)" }

def node_einstein_hilbert_minisuperspace_hessian_and_newton_G : NodeMeta :=
  { decl := ``einstein_hilbert_minisuperspace_hessian_and_newton_G,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: discrete 4D Einstein–Hilbert minisuperspace effective kinetic quadratic form ehKineticForm Γ Vbar δV = (1 / Γ) ∑_t (δV(t+1) - δV(t))² / Vbar(t) on periodic Fin T (3 ≤ T), symmetric tridiagonal Hessian ehKineticHessian Γ Vbar, and bare Newton constant newtonG_from_Gamma c_G Γ = c_G * Γ (AJL 2008)",
      "SCOPE: proves exact symmetry of ehKineticHessian, exact quadratic form identity ∑_{i,j} δV_i H_{ij} δV_j = 2 ehKineticForm Γ Vbar δV, positive-semidefinite effective minisuperspace kinetic form (for assumed Γ > 0) with exact 1D constant zero-mode kernel (∀ t, δV (t + 1) = δV t and ∀ t₁ t₂, δV t₁ = δV t₂), exact vanishing of all next-to-nearest-neighbor couplings, and exact slice-independent inverse-volume Newton-constant extraction -Vbar t * H_{t, t+1} = 2 / Γ giving G_N = 2 c_G / (-Vbar t * H_{t, t+1}). HARD BOUNDARY: in bare Euclidean 4D Einstein–Hilbert gravity the conformal/volume mode V(t) has the wrong (negative) Gibbons–Hawking–Perry sign, whereas +(1/Γ) ∑ (δV(t+1)-δV(t))²/Vbar(t) is the post-Wick-rotation / entropically stabilized AJL (2008) effective CDT minisuperspace action (V(t) is a constrained conformal mode, not a propagating spin-2 graviton); does not prove empirical Monte Carlo C⁻¹ is tridiagonal"
    ],
    title := "PART 2 (MOD 65) — EXACT 4D EINSTEIN–HILBERT MINISUPERSPACE TRIDIAGONAL KINETIC HESSIAN & AJL 2008 NEWTON-CONSTANT EXTRACTION: proves `δVᵀ H δV = 2 S_kin`, positive-semidefinite effective kinetic form (`Γ > 0`) with constant zero-mode kernel, zero NNN couplings, and `-Vbar_t H_{t,t+1} = 2/Γ`",
    paper := "Foundation/Rung2_Matter_3D/EinsteinHilbertMinisuperspacePropagatorAndLocal4DMeasure.lean (Module 65, Part 2)" }

def node_local_4d_measure_and_colored_dipole_bipartite_invariance : NodeMeta :=
  { decl := ``local_4d_measure_and_colored_dipole_bipartite_invariance,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod63.{BipartiteGraph, IsBipartiteMatrix, trace_odd_pow_bipartite_zero, gammaSub, gammaSub_anticomm_bipartite, fin32ToBits, bitsToFin32, q5ColorBits, q5Color}",
      "MODEL: strictly-local finite-sum measure ∑_x w(o x) vs. global-log exterior-coupled functional ln(S_ext + a), 5-colored 4D bipartite dual graph Colored4DGraph N (Ferri–Gagliardi 1982 / Gurau 2010, 2012), exact colored 4-dipole (melonic d-dipole) insertion dipoleInsert G c0 u : Colored4DGraph (N + 2), minimal 2-simplex colored S⁴ minimalColoredS4, its 4-vertex 4-dipole descendant dipoleMinimalS4, and simple 32-vertex q5Colored4D",
      "SCOPE: proves exact finite-neighborhood locality (∑ w(o' x) - ∑ w(o x) = ∑_{x ∈ U} (w(o' x) - w(o x))) strictly independent of global volume vs. global-log exterior coupling, and proves EVERY colored 4-dipole (melonic d-dipole) insertion exits IsSimple (dipoleInsert_not_isSimple) while preserving involution and opposite-color adjacency across all 5 colors and all N + 2 vertices, hence dynamically preserving 5-color valence, even closed walks, Tr(H^(2k+1)) = 0, and {Γ_sub, H} = 0 across arbitrary 4-dipole chains, witnessed non-vacuously on dipoleMinimalS4 (Tr(H²) = 68) and simple q5Colored4D. HARD BOUNDARY: (i) dipoleInsert creates 4 parallel internal edges (c ≠ c0), exiting IsSimple and operating strictly on 5-colored multigraphs / crystallized pseudomanifolds; (ii) pure melonic 4-dipole insertions alone generate only melonic (branched-polymer) 4-spheres (d_H = 2, d_s = 4/3) unless paired with non-melonic color-switch / 2-dipole moves; (iii) does not prove Monte Carlo ergodicity or de Sitter phase emergence"
    ],
    title := "PART 3 (MOD 65) — STRICTLY-LOCAL 4D MEASURE LOCALITY & COLORED BIPARTITE 4D 4-DIPOLE (MELONIC `d`-DIPOLE) INVARIANCE: proves finite-neighborhood action support vs. global-log non-locality, `¬ (dipoleInsert G c0 u).IsSimple`, and dynamic preservation of 2-colorability, even loops, `Tr(H^(2k+1)) = 0`, and `{Γ_sub, H} = 0`",
    paper := "Foundation/Rung2_Matter_3D/EinsteinHilbertMinisuperspacePropagatorAndLocal4DMeasure.lean (Module 65, Part 3)" }

def node_local_measure_and_dynamical_bipartite_dipole_substrate_bridge : NodeMeta :=
  { decl := ``local_measure_and_dynamical_bipartite_dipole_substrate_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.{capital, vonMisesPotential, Spine.clr, Spine.clr_is_gradient}, Foundation.Bessel.{R0}, Mod47.{F_Bessel, F_Bessel_eq_capital}, Mod62.{SubstrateSpec, SubstrateSpec.capital_4D_pos, canonicalSubstrate_exists}, Mod63.{BipartiteDualSubstrate, IsBipartiteMatrix, trace_odd_pow_bipartite_zero, gammaSub, gammaSub_anticomm_bipartite}",
      "MODEL: Coherence-Capital-scaled colored dual hopping substrateColoredHopping S G, simple Colored4DGraph → BipartiteDualSubstrate S N functor, typed bridge modeling definitions ehGammaOfSubstrate S = 1 / capital (R0 S.K_4D) S.K_4D and localClrWeight S o = vonMisesPotential S.η (o : ℝ) 1 S.K_4D (physical coordination domain o ≥ 1)",
      "SCOPE: parametrically proves over ANY Rung-0 SubstrateSpec S with S.r_4D = 5 (with 100% conjunct coverage and zero piggybacking) exact S.r_4D colored valence and simple BipartiteDualSubstrate S N functor, dynamical 4-dipole (melonic d-dipole) invariance of S.r_4D valence / odd-trace vanishing / chiral anticommutation for substrateColoredHopping S, Coherence-Capital-driven positive-semidefinite effective minisuperspace kinetic form (with exact constant zero-mode kernel ∀ t₁ t₂, δV t₁ = δV t₂), stiffness -Vbar t * H_{t,t+1} = 2 * capital (R0 S.K_4D) S.K_4D = 2 * F_Bessel S.K_4D and Newton constant G_N = c_G / capital, and strict finite-neighborhood locality + Spine.clr stationarity of localClrWeight S (witnessed non-vacuously by canonical_boss_fight_substrate_instantiation). HARD BOUNDARY: ehGammaOfSubstrate S and localClrWeight S o are typed bridge modeling definitions (not dynamically derived RG flows from Spine.clr), with o ≥ 1 the physical coordination domain (o = 0 uses Lean's total x / 0 = 0 convention); algebraic, differential, and combinatorial bridge theorems wired through SubstrateSpec do not prove emergence of a 4D de Sitter phase, tridiagonal empirical C⁻¹, or r⁻² Poisson-inverted metric correlator in Monte Carlo, which must be tested numerically by EXP-LP-062"
    ],
    title := "PART 4 (MOD 65) — STRICT `UnifiedPhysicsInterface.SubstrateSpec` BRIDGE FOR COLORED 4-DIPOLE (MELONIC `d`-DIPOLE) INVARIANCE, `Coherence Capital` MINISUPERSPACE STIFFNESS & LOCAL CLR MEASURE (`.rooted`, 100% CONJUNCT COVERAGE): wires `S.r_4D = 5`, `capital (R0 S.K_4D) S.K_4D`, and `vonMisesPotential` into Gate 1B + Gate 2B",
    paper := "Foundation/Rung2_Matter_3D/EinsteinHilbertMinisuperspacePropagatorAndLocal4DMeasure.lean (Module 65, Part 4)" }

end RegisteredNodes

end Foundation.Rung2.EinsteinHilbertMinisuperspacePropagatorAndLocal4DMeasure
