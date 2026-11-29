/-
Rung 0 (substrate) — PRELUDE-ANCHORED MIDDLE-LOOPED HOURGLASS GEOMETRY & SINGLE-SITE CROWDING THRESHOLD
(Module 13 — Unified Manifold & Mother-Spine Looped Core Formalization).

Formalizes the four geometric and analytic pillars underlying a Prelude-anchored looped middle
waist (`Prelude 1× → Middle Waist S×`, with the Coda readout left outside this module's scope)
on `S(E)` and `SU(2)^m`, building directly on `PlatonicSubspaceGeometry.shellProj`,
`HourglassNematicWaist`, `ZeroNNFrontierTheorems`, `BridgeLohe.loheRHS`, `MotherSpine`,
`SpineSU2`, and `UnifiedManifoldChain` — no redefinition of upstream objects, zero `sorry`,
standard axioms only.

WHAT IS PROVEN (10 registered headline theorems, kernel-checked; zero `sorry`, standard axioms only):
1. **Family 1 — Rim vs. Waist Operator Asymmetry:**
   - `rim_vs_waist_operator_asymmetry`: for an orthonormal waist frame `Q : Matrix (Fin D) (Fin k) ℝ`
     (`Qᵀ * Q = 1`) with strict pinch `k < D`:
     (a) the waist-to-rim decoder `Matrix.mulVecLin Q : (Fin k → ℝ) →ₗ[ℝ] (Fin D → ℝ)` is not
         surjective onto `Fin D → ℝ` (dimension count; holds for any `k < D`);
     (b) the rim-to-waist encoder `Matrix.mulVecLin Qᵀ : (Fin D → ℝ) →ₗ[ℝ] (Fin k → ℝ)` is not
         injective on `Fin D → ℝ` (dimension count; nontrivial kernel);
     (c) `Qᵀ` is an exact left-inverse of `Q` (`∀ c, Qᵀ.mulVec (Q.mulVec c) = c`);
     (d) every waist-confined unit ensemble `z i = Q.mulVec (c i)` (`0 < N`) satisfies
         `participationRatio z ≤ k < D`.

2. **Family 2 — Sharp `shellProj₁` Lipschitz Law, Zero-Gate Endpoint & Pointwise Gate Continuity,
   Spherical Cap Confinement, Sufficient Banach Contraction & Global-Invariant `SU(2)` Fiber Loops:**
   - `shellProj_unit_lipschitz_outside_ball`: in any real inner product space `E`, for `0 < r` and
     any `u, v : E` with `r ≤ ‖u‖` and `r ≤ ‖v‖`:
       `‖shellProj 1 u - shellProj 1 v‖² ≤ ‖u - v‖² / (‖u‖ * ‖v‖)` (constant `1 / √(‖u‖ ‖v‖)`)
       and `‖shellProj 1 u - shellProj 1 v‖ ≤ (1 / r) * ‖u - v‖`;
     with exact tightness `‖shellProj 1 u - shellProj 1 v‖ = (1 / r) * ‖u - v‖` attained on EVERY
     boundary pair `‖u‖ = ‖v‖ = r`, and `2 = (1 / r) * (2 r)` on antipodal pairs `±(r • e)`.
   - `prelude_anchored_zero_gate_and_cap_confinement`: for the prelude-anchored pass update
     `preludeLoopStep x_pre lam M x := shellProj 1 ((1 - lam) • x_pre + lam • M x)` with unit anchor
     `‖x_pre‖ = 1`:
     (a) **Zero-gate endpoint & pointwise gate continuity (`lam ∈ [0, 1/2)`):**
         `preludeLoopStep x_pre 0 M x = x_pre`, `(preludeLoopStep x_pre 0 M)^[S] x_pre = x_pre`
         for all `S : ℕ`, and for every fixed `x` with `‖M x‖ ≤ 1`,
         `lam ↦ preludeLoopStep x_pre lam M x` is continuous on `Set.Ico 0 (1 / 2)` (continuity
         in `lam` for each fixed `x`; no continuity in `x` is claimed, since `M` is arbitrary);
     (b) **Non-degeneracy & spherical cap confinement (`0 ≤ lam < 1/2`, `‖M x‖ ≤ 1`):**
         `1 - 2 * lam ≤ ‖(1 - lam) • x_pre + lam • M x‖ ≤ 1`,
         `‖preludeLoopStep x_pre lam M x‖ = 1`, and
         `1 - 2 * lam ≤ ⟪preludeLoopStep x_pre lam M x, x_pre⟫` (sufficient cap bound; not claimed
         sharp);
     (c) **All-depth cap invariance:** if `M` maps `sphericalCap x_pre (1 - 2 * lam)` into the
         closed unit ball (`‖M x‖ ≤ 1`), then `(preludeLoopStep x_pre lam M)^[S]` maps that cap
         into itself for every `S : ℕ`.
   - `prelude_anchored_banach_contraction`: in any complete real Hilbert space `[CompleteSpace E]`,
     under `‖x_pre‖ = 1`, `0 ≤ lam`, `0 ≤ L`, and the **sufficient** contraction condition
     `lam * L < 1 - 2 * lam` (which implies `lam < 1 / 2`), for any `M` mapping
     `cap := sphericalCap x_pre (1 - 2 * lam)` into the closed unit ball (`‖M x‖ ≤ 1`) and
     `L`-Lipschitz on `cap`, letting `ρ := lam * L / (1 - 2 * lam)`:
     (a) `0 ≤ ρ ∧ ρ < 1` and `preludeLoopStep x_pre lam M` is `ρ`-Lipschitz on `cap`;
     (b) there exists a **unique** fixed point `x_star ∈ cap` of `preludeLoopStep x_pre lam M`;
     (c) for every `x ∈ cap`, `(preludeLoopStep x_pre lam M)^[S] x → x_star` with explicit
         geometric rate `‖T^[S] x - x_star‖ ≤ ρ ^ S * ‖x - x_star‖` and a priori bound
         `‖x - x_star‖ ≤ ‖T x - x‖ / (1 - ρ)`.
   - `su2_fiber_loop_global_invariance_and_order_sensitivity` (`root := .rooted` on `SpineSU2` & `MotherSpine`):
     (a) holonomy factorization: `(su2LoopState s steps S i).frame = loopHolonomy steps i S * (s i).frame`
         and `(su2LoopState s steps S i).amp = (s i).amp` for every `S : ℕ` and site `i : Fin m`;
     (b) global (site-uniform) `SU(2)` invariance: whenever `∀ S i j, steps S i = steps S j`, BOTH
         `SpineSU2.su2Energy K` and `MotherSpine.motherEnergy (Kr K) 1` are invariant across every
         pass count `S : ℕ`;
     (c) loop-level order sensitivity on the SAME `s`: any 2-pass embedded `U(1)` fiber loop
         (`SpineSU2.u1Frame`) is invariant under swapping passes `0` and `1`, whereas explicit
         2-pass `SU(2)` fiber loops (`su2StepI`, `su2StepJ`) are strictly order-sensitive at EVERY
         site `i : Fin m` (`frame₁₂ ≠ frame₂₁`).

3. **Family 3 — First-Order Single-Site Crowding-Sign Threshold & Variational Liquid-Crystal Band:**
   - `quenched_gram_single_site_crowding_threshold` (`root := .rooted` on `BridgeLohe.loheRHS` & `SpineSU2.su2Flow`):
     welds the antiparallel tangent directions `v_attr = (-2) • loheRHS (q k) (quatNematicField q k)`
     (whose `toMatrixℂ` equals `SpineSU2.su2Flow (quatGramCouplingNN q hnn) s k` for the unit-amplitude
     state `s := SpineSU2.ofQuat q hq (fun _ => 1)` under nonnegative Gram) and
     `v_nem = loheRHS (q k) (quatNematicField q k)` (`quatToR4 v_nem = nematicTangentialForce z k`):
     (a) `v_comb = quatToR4 (c_attr • v_attr + c_nem • v_nem) = (c_nem - 2 * c_attr) • F_nem(z, k)`;
     (b) exact single-site directional derivative of `nematicCrowdingEnergy` (equal unconditionally
         to `uniformityEnergy 0 1`, cf. `HourglassWaist.participationRatio_unit_eq_inv_frobSq`)
         along `v_comb` at `ε = 0` is `d = -((c_nem - 2 * c_attr) / n) * ‖F_nem(z, k)‖²`;
     (c) whenever `F_nem(z, k) ≠ 0`, proves the exact sign trichotomy:
         `c_nem < 2 * c_attr ↔ 0 < d`, `c_nem = 2 * c_attr ↔ d = 0` (where `v_comb = 0`), and
         `2 * c_attr < c_nem ↔ d < 0`;
     (d) records the stationary-point caveat: when `F_nem(z, k) = 0`, `d = 0` for all `(c_attr, c_nem)`.
   - `variational_liquid_crystal_band_iff`: for `0 < α`, `0 < γ`, and `1 < D` (ensuring the open
     band `(α, α * D²)` is non-empty), the unique minimizer `p_star = √(γ / α)` of
     `bottleneckFreeEnergy α γ` satisfies `α < α * D²`, `1 < p_star ↔ α < γ`,
     `p_star < D ↔ γ < α * D²`, and `(1 < p_star ∧ p_star < D) ↔ (α < γ ∧ γ < α * D²)`.

4. **Family 4 — Exact Catenoid `sech⁴` Initialization Profile & Finite-Window Bridge:**
   - `catenoid_sech4_init_profile`: for `0 < r₀` and `γ_rim < γ_waist`,
     `sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ := γ_rim + (γ_waist - γ_rim) / cosh⁴((ℓ - ℓ₀) / r₀)`
     has unique strict global maximum `γ_waist` at `ℓ₀`, lies strictly above `γ_rim`, is symmetric
     around `ℓ₀`, decays strictly away from `ℓ₀`, and matches the normalized catenoid curvature
     `|catenoidCurvature r₀ ℓ₀ ℓ| / |catenoidCurvature r₀ ℓ₀ ℓ₀|` identically.
   - `catenoid_sech4_window_profile_bridge`: paired with any windowed catenoid ensemble `zf` on
     `Set.Icc (ℓ₀ - a) (ℓ₀ + a)` (`0 ≤ a`, `PR(zf ℓ) = (catenoidRadius r₀ ℓ₀ ℓ)²`), proves
     `1 ≤ r₀² ∧ r₀² cosh²(a / r₀) ≤ D`, the exact window formula
     `sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ = γ_rim + (γ_waist - γ_rim) * r₀⁴ / PR(zf ℓ)²`,
     unconditional rim symmetry `γ_init(ℓ₀ - a) = γ_init(ℓ₀ + a)`, and that both rims `ℓ₀ ± a`
     attain the exact window minimum (strictly below `γ_waist` for `0 < a`).

5. **Family 5 — Complete Non-Vacuity Witness (`module13_nonvacuity_witness`, `.rooted`):**
   Simultaneously witnesses EVERY theorem family (1a, 2a, 2b, 2c, 2d, 3a, 3b, 4a, 4b) with pinned
   nontrivial instances — including `PR = 2 < 4` and non-injective `Qᵀ`; `r = 2` sharpness
   (`2 = (1/2) * 4`); pinned `witnessSwap` with exported ball/1-Lipschitz/contraction/pointwise
   gate continuity/`∃!`/`1/2 < ⟪x*, e₀⟫`/rate receipts; nontrivial `m = 2` `SU(2)` 2-pass order
   non-invariance, uniform-step `su2Energy = -4` invariance, and non-uniform step energy break
   (`0 ≠ -4`); nonnegative-Gram `‖F_nem‖² = 1/16` (`+1/16`, `0` at `v_comb = 0`, `-1/16`) and
   `SpineSU2.su2Flow`; `α = 1, γ = 2, D = 2` band `1 < √2 < 2`; and
   `catenoid_window_nonvacuity_witness 5` bridged through `catenoid_sech4_window_profile_bridge`
   (`1` at `ℓ = 5`, window minimum `23/80` at rims).

HARD BOUNDARY (do not round up):
- Proves exact deterministic Hilbert-space, spherical-projection, `SU(2)`, and variational theorems.
  The Coda readout stage (`Coda 1×`) is NOT formalized in this module.
- In `prelude_anchored_zero_gate_and_cap_confinement`, `M` is not assumed continuous; `T_λ` need
  not be continuous in `x`, and no joint `(λ, x)` homotopy is proved (only continuity in `λ` for
  each fixed `x` with `‖M x‖ ≤ 1`). Likewise, the cap cosine floor `1 - 2 * lam` in `2b` is
  sufficient, not sharp.
- `prelude_anchored_banach_contraction` establishes `lam * L < 1 - 2 * lam` (`lam < 1 / (L + 2)`)
  as a **sufficient** contraction condition (not claimed necessary or sharp); neural attention/MLP
  blocks are NOT automatically `L`-Lipschitz with small `L` without explicit step-size / gate
  control.
- `su2_fiber_loop_global_invariance_and_order_sensitivity` proves holonomy factorization, global
  (site-uniform) `SU(2)` energy invariance (NOT a local gauge symmetry), and 2-pass order
  sensitivity; it does NOT claim holonomy norm grows linearly with loop count `S` (closed loops
  can cancel back to identity).
- `quenched_gram_single_site_crowding_threshold`: `v_attr = (-2) • v_nem` identically (antiparallel
  along one tangent direction), so `v_comb = (c_nem - 2 * c_attr) • F_nem` is a scalar multiple of
  one direction, and the `c_nem = 2 * c_attr` "balance" case is identically `v_comb = 0` (zero
  perturbation, not an energy-neutral nonzero motion). This is a first-order single-site directional
  derivative at a frozen configuration; no loop iteration, multi-site update, or Lyapunov/spectral
  stability is proved, and drift vanishes identically at stationary points (`F_nem = 0`).
- Junk values outside theorem domains: `shellProj 1 0 = 0`; `sech4InitProfile` is intended for
  `0 < r₀` and `γ_rim < γ_waist`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Rung0_Substrate.HourglassNematicWaist
import Foundation.Rung0_Substrate.MotherSpine
import Foundation.Rung0_Substrate.PlatonicSubspaceGeometry
import Foundation.Rung0_Substrate.SpineSU2
import Foundation.Rung0_Substrate.UnifiedManifoldChain
import Foundation.Rung0_Substrate.ZeroNNFrontierTheorems

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.PreludeMiddleLoop

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.MotherSpine
open Foundation.Rung0.PlatonicSubspace
open Foundation.Rung0.ZeroNNFrontier
open Foundation.Rung0.HourglassWaist
open Foundation.Rung0.UnifiedManifold
open Filter Matrix Real
open scoped BigOperators Matrix Quaternion RealInnerProductSpace Topology

/-! ## 1. Family 1 — Rim vs. Waist Operator Asymmetry -/

section RimWaistAsymmetry

/-- **Theorem 1a — Rim vs. Waist Operator Asymmetry:**
For any strict waist pinch `k < D` and orthonormal waist frame `Q : Matrix (Fin D) (Fin k) ℝ`
(`Qᵀ * Q = 1`):
1. the waist-to-rim decoder `Matrix.mulVecLin Q : (Fin k → ℝ) →ₗ[ℝ] (Fin D → ℝ)` is NOT surjective
   onto `Fin D → ℝ` (dimension count; holds for any `k < D` even without `hQ`);
2. the rim-to-waist encoder `Matrix.mulVecLin Qᵀ : (Fin D → ℝ) →ₗ[ℝ] (Fin k → ℝ)` is NOT injective
   on `Fin D → ℝ` (dimension count; nontrivial compression kernel);
3. `Qᵀ` is an exact left-inverse of `Q` (`∀ c, Qᵀ.mulVec (Q.mulVec c) = c`);
4. every unit ensemble `z : Fin N → Fin D → ℝ` (`0 < N`) confined to the waist (`z i = Q.mulVec (c i)`)
   satisfies `participationRatio z ≤ k` and strictly `participationRatio z < D`. -/
theorem rim_vs_waist_operator_asymmetry
    {N D k : ℕ} (hN : 0 < N) (hkD : k < D)
    (Q : Matrix (Fin D) (Fin k) ℝ) (hQ : Qᵀ * Q = 1) :
    (¬ Function.Surjective (Matrix.mulVecLin Q)) ∧
    (¬ Function.Injective (Matrix.mulVecLin Qᵀ)) ∧
    (∀ c : Fin k → ℝ, Qᵀ.mulVec (Q.mulVec c) = c) ∧
    (∀ (z : Fin N → Fin D → ℝ) (c : Fin N → Fin k → ℝ),
      (∀ i, ZeroNNFrontier.normSq (z i) = 1) →
      (∀ i, z i = Q.mulVec (c i)) →
      participationRatio z ≤ (k : ℝ) ∧ participationRatio z < (D : ℝ)) := by
  have hnot_surj : ¬ Function.Surjective (Matrix.mulVecLin Q) := by
    intro hsurj
    have hle : Module.finrank ℝ (Fin D → ℝ) ≤ Module.finrank ℝ (Fin k → ℝ) :=
      LinearMap.finrank_le_finrank_of_surjective hsurj
    simp only [Module.finrank_fin_fun] at hle
    omega
  have hnot_inj : ¬ Function.Injective (Matrix.mulVecLin Qᵀ) := by
    intro hinj
    have hle : Module.finrank ℝ (Fin D → ℝ) ≤ Module.finrank ℝ (Fin k → ℝ) :=
      LinearMap.finrank_le_finrank_of_injective hinj
    simp only [Module.finrank_fin_fun] at hle
    omega
  have hleft_inv : ∀ c : Fin k → ℝ, Qᵀ.mulVec (Q.mulVec c) = c := by
    intro c
    rw [Matrix.mulVec_mulVec, hQ, Matrix.one_mulVec]
  have hpr_cap : ∀ (z : Fin N → Fin D → ℝ) (c : Fin N → Fin k → ℝ),
      (∀ i, ZeroNNFrontier.normSq (z i) = 1) →
      (∀ i, z i = Q.mulVec (c i)) →
      participationRatio z ≤ (k : ℝ) ∧ participationRatio z < (D : ℝ) := by
    intro z c hz hconf
    obtain ⟨_, _, _, _, _, _, hle_k, _, _⟩ :=
      subspace_confined_pr_le_rank hN Q hQ z c hz hconf
    have hk_lt_D : (k : ℝ) < (D : ℝ) := Nat.cast_lt.mpr hkD
    exact ⟨hle_k, lt_of_le_of_lt hle_k hk_lt_D⟩
  exact ⟨hnot_surj, hnot_inj, hleft_inv, hpr_cap⟩

end RimWaistAsymmetry

/-! ## 2. Family 2 — Sharp `shellProj₁` Lipschitz, Zero-Gate Endpoint & Pointwise Gate Continuity, Cap Contraction & `SU(2)` Loops -/

section PreludeAnchoredContraction

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Closed spherical cap on the unit sphere around `x_pre` with cosine threshold `c`:
`{x : E | ‖x‖ = 1 ∧ c ≤ ⟪x, x_pre⟫}`. -/
def sphericalCap (x_pre : E) (c : ℝ) : Set E :=
  {x : E | ‖x‖ = 1 ∧ c ≤ inner ℝ x x_pre}

/-- Linear convex-style mix of prelude boundary anchor `x_pre` and middle-block output `y`:
`(1 - lam) • x_pre + lam • y`. -/
def preludeMix (x_pre : E) (lam : ℝ) (y : E) : E :=
  (1 - lam) • x_pre + lam • y

/-- Prelude-anchored spherical loop pass operator:
`T_lam(x) := shellProj 1 ((1 - lam) • x_pre + lam • M x)`. -/
noncomputable def preludeLoopStep (x_pre : E) (lam : ℝ) (M : E → E) (x : E) : E :=
  shellProj 1 (preludeMix x_pre lam (M x))

lemma isClosed_sphericalCap (x_pre : E) (c : ℝ) : IsClosed (sphericalCap x_pre c) :=
  (isClosed_eq continuous_norm continuous_const).inter
    (isClosed_le (continuous_const (y := c))
      (continuous_id.inner (continuous_const (y := x_pre))))

/-- **Theorem 2a — Sharp Radial Sphere-Projection Lipschitz Law Outside a Ball (`1 / r`):**
In any real inner product space `E`, for every `0 < r` and every `u, v : E` with `r ≤ ‖u‖` and
`r ≤ ‖v‖`:
1. `‖shellProj 1 u - shellProj 1 v‖ ^ 2 ≤ ‖u - v‖ ^ 2 / (‖u‖ * ‖v‖)` (geometric-mean constant
   `1 / √(‖u‖ ‖v‖)`);
2. `‖shellProj 1 u - shellProj 1 v‖ ≤ (1 / r) * ‖u - v‖`;
3. **Boundary sharpness:** exact equality `‖shellProj 1 u - shellProj 1 v‖ = (1 / r) * ‖u - v‖`
   holds for EVERY boundary pair `‖u‖ = r`, `‖v‖ = r`, and in particular for any unit vector
   `e : E` (`‖e‖ = 1`) the antipodal pair `u = r • e`, `v = (-r) • e` attains
   `‖shellProj 1 u - shellProj 1 v‖ = (1 / r) * ‖u - v‖ = 2`. -/
theorem shellProj_unit_lipschitz_outside_ball
    {r : ℝ} (hr : 0 < r) :
    (∀ u v : E, r ≤ ‖u‖ → r ≤ ‖v‖ →
      ‖shellProj 1 u - shellProj 1 v‖ ^ 2 ≤ ‖u - v‖ ^ 2 / (‖u‖ * ‖v‖) ∧
      ‖shellProj 1 u - shellProj 1 v‖ ≤ (1 / r) * ‖u - v‖) ∧
    (∀ u v : E, ‖u‖ = r → ‖v‖ = r →
      ‖shellProj 1 u - shellProj 1 v‖ = (1 / r) * ‖u - v‖) ∧
    (∀ e : E, ‖e‖ = 1 →
      ‖r • e‖ = r ∧ ‖(-r) • e‖ = r ∧
      ‖shellProj 1 (r • e) - shellProj 1 ((-r) • e)‖ = (1 / r) * ‖r • e - (-r) • e‖ ∧
      ‖shellProj 1 (r • e) - shellProj 1 ((-r) • e)‖ = 2) := by
  have hlip : ∀ u v : E, r ≤ ‖u‖ → r ≤ ‖v‖ →
      ‖shellProj 1 u - shellProj 1 v‖ ^ 2 ≤ ‖u - v‖ ^ 2 / (‖u‖ * ‖v‖) ∧
      ‖shellProj 1 u - shellProj 1 v‖ ≤ (1 / r) * ‖u - v‖ := by
    intro u v hu hv
    have hu_pos : 0 < ‖u‖ := lt_of_lt_of_le hr hu
    have hv_pos : 0 < ‖v‖ := lt_of_lt_of_le hr hv
    have huv_pos : 0 < ‖u‖ * ‖v‖ := mul_pos hu_pos hv_pos
    have hu_ne : u ≠ 0 := norm_pos_iff.mp hu_pos
    have hv_ne : v ≠ 0 := norm_pos_iff.mp hv_pos
    have hpu : ‖shellProj 1 u‖ = 1 := norm_shellProj one_pos hu_ne
    have hpv : ‖shellProj 1 v‖ = 1 := norm_shellProj one_pos hv_ne
    have hin : inner ℝ (shellProj 1 u) (shellProj 1 v) = inner ℝ u v / (‖u‖ * ‖v‖) := by
      unfold shellProj
      rw [inner_smul_left, inner_smul_right]
      simp only [conj_trivial]
      field_simp [hu_pos.ne', hv_pos.ne']
    have hlhs : ‖shellProj 1 u - shellProj 1 v‖ ^ 2 =
        (2 * (‖u‖ * ‖v‖ - inner ℝ u v)) / (‖u‖ * ‖v‖) := by
      rw [norm_sub_sq_real, hpu, hpv, hin]
      field_simp [hu_pos.ne', hv_pos.ne']
      ring
    have hnum : 2 * (‖u‖ * ‖v‖ - inner ℝ u v) ≤ ‖u - v‖ ^ 2 := by
      rw [norm_sub_sq_real]
      nlinarith [sq_nonneg (‖u‖ - ‖v‖)]
    have hsq_uv : ‖shellProj 1 u - shellProj 1 v‖ ^ 2 ≤ ‖u - v‖ ^ 2 / (‖u‖ * ‖v‖) := by
      rw [hlhs]
      exact div_le_div_of_nonneg_right hnum huv_pos.le
    have hr2_le : r ^ 2 ≤ ‖u‖ * ‖v‖ := by nlinarith
    have hsq_r : ‖shellProj 1 u - shellProj 1 v‖ ^ 2 ≤ ((1 / r) * ‖u - v‖) ^ 2 := by
      have hdiv : ‖u - v‖ ^ 2 / (‖u‖ * ‖v‖) ≤ ‖u - v‖ ^ 2 / r ^ 2 :=
        div_le_div_of_nonneg_left (sq_nonneg _) (sq_pos_of_pos hr) hr2_le
      have hrhs : ‖u - v‖ ^ 2 / r ^ 2 = ((1 / r) * ‖u - v‖) ^ 2 := by
        field_simp [hr.ne']
      linarith
    have hlin : ‖shellProj 1 u - shellProj 1 v‖ ≤ (1 / r) * ‖u - v‖ := by
      have hnn2 : 0 ≤ (1 / r) * ‖u - v‖ := mul_nonneg (div_nonneg zero_le_one hr.le) (norm_nonneg _)
      nlinarith [norm_nonneg (shellProj 1 u - shellProj 1 v)]
    exact ⟨hsq_uv, hlin⟩
  have hbdry : ∀ u v : E, ‖u‖ = r → ‖v‖ = r →
      ‖shellProj 1 u - shellProj 1 v‖ = (1 / r) * ‖u - v‖ := by
    intro u v hu hv
    unfold shellProj
    rw [hu, hv, ← smul_sub, norm_smul, Real.norm_eq_abs, abs_of_pos (div_pos one_pos hr)]
  refine ⟨hlip, hbdry, fun e he => ?_⟩
  have hnr : ‖r • e‖ = r := by rw [norm_smul, Real.norm_eq_abs, abs_of_pos hr, he, mul_one]
  have hnmr : ‖(-r) • e‖ = r := by
    rw [norm_smul, Real.norm_eq_abs, abs_neg, abs_of_pos hr, he, mul_one]
  have hp1 : shellProj 1 (r • e) = e := by
    unfold shellProj
    rw [hnr, smul_smul]
    simp [hr.ne']
  have hp2 : shellProj 1 ((-r) • e) = -e := by
    unfold shellProj
    rw [hnmr, smul_smul]
    have hdiv : (1 : ℝ) / r * (-r) = -1 := by field_simp [hr.ne']
    rw [hdiv, neg_one_smul]
  have hdiff_p : ‖shellProj 1 (r • e) - shellProj 1 ((-r) • e)‖ = 2 := by
    rw [hp1, hp2, sub_neg_eq_add, ← two_smul ℝ e, norm_smul, Real.norm_eq_abs, he]
    norm_num
  have heq : ‖shellProj 1 (r • e) - shellProj 1 ((-r) • e)‖ = (1 / r) * ‖r • e - (-r) • e‖ :=
    hbdry (r • e) ((-r) • e) hnr hnmr
  exact ⟨hnr, hnmr, heq, hdiff_p⟩

/-- **Theorem 2b — Prelude-Anchored Zero-Gate Endpoint, Pointwise Gate Continuity & Spherical Cap Confinement:**
For any unit prelude anchor `x_pre : E` (`‖x_pre‖ = 1`) and arbitrary middle-block map `M : E → E`:
1. **Zero-gate endpoint (`lam = 0`):** `preludeLoopStep x_pre 0 M x = x_pre` for every `x`, and
   `(preludeLoopStep x_pre 0 M)^[S] x_pre = x_pre` for every pass count `S : ℕ`;
2. **Pointwise gate continuity on `[0, 1/2)`:** for every fixed `x` with `‖M x‖ ≤ 1`,
   `lam ↦ preludeLoopStep x_pre lam M x` is continuous on `Set.Ico 0 (1 / 2)` (continuity in
   `lam` alone; no continuity in `x` or joint homotopy is claimed since `M` is arbitrary);
3. **Non-degeneracy & sufficient cap confinement (`0 ≤ lam < 1/2`, `‖M x‖ ≤ 1`):**
   `0 < 1 - 2 * lam`, `1 - 2 * lam ≤ ‖preludeMix x_pre lam (M x)‖ ≤ 1`,
   `‖preludeLoopStep x_pre lam M x‖ = 1`, and
   `1 - 2 * lam ≤ ⟪preludeLoopStep x_pre lam M x, x_pre⟫` (sufficient bound; not claimed sharp);
4. **All-depth cap invariance:** whenever `0 ≤ lam < 1/2` and `M` maps
   `sphericalCap x_pre (1 - 2 * lam)` into the closed unit ball (`‖M x‖ ≤ 1`), every iterate
   `(preludeLoopStep x_pre lam M)^[S]` maps `sphericalCap x_pre (1 - 2 * lam)` into itself for all
   `S : ℕ` (in particular starting from `x_pre ∈ sphericalCap x_pre (1 - 2 * lam)`). -/
theorem prelude_anchored_zero_gate_and_cap_confinement
    (x_pre : E) (hx_pre : ‖x_pre‖ = 1) (M : E → E) :
    (∀ x : E, preludeLoopStep x_pre 0 M x = x_pre) ∧
    (∀ S : ℕ, (preludeLoopStep x_pre 0 M)^[S] x_pre = x_pre) ∧
    (∀ x : E, ‖M x‖ ≤ 1 →
      ContinuousOn (fun lam : ℝ => preludeLoopStep x_pre lam M x) (Set.Ico 0 (1 / 2))) ∧
    (∀ {lam : ℝ}, 0 ≤ lam → lam < 1 / 2 →
      0 < 1 - 2 * lam ∧
      x_pre ∈ sphericalCap x_pre (1 - 2 * lam) ∧
      (∀ x : E, ‖M x‖ ≤ 1 →
        1 - 2 * lam ≤ ‖preludeMix x_pre lam (M x)‖ ∧
        ‖preludeMix x_pre lam (M x)‖ ≤ 1 ∧
        preludeLoopStep x_pre lam M x ∈ sphericalCap x_pre (1 - 2 * lam)) ∧
      ((∀ x ∈ sphericalCap x_pre (1 - 2 * lam), ‖M x‖ ≤ 1) →
        ∀ S : ℕ, Set.MapsTo ((preludeLoopStep x_pre lam M)^[S])
          (sphericalCap x_pre (1 - 2 * lam)) (sphericalCap x_pre (1 - 2 * lam)))) := by
  have hzero : ∀ x : E, preludeLoopStep x_pre 0 M x = x_pre := by
    intro x
    unfold preludeLoopStep preludeMix
    simp only [sub_zero, one_smul, zero_smul, add_zero]
    exact shellProj_eq_self_on_shell one_pos hx_pre
  have hzero_iter : ∀ S : ℕ, (preludeLoopStep x_pre 0 M)^[S] x_pre = x_pre := by
    intro S
    induction S with
    | zero => rfl
    | succ _ ih =>
      rw [Function.iterate_succ_apply', ih, hzero]
  have hstep : ∀ {lam : ℝ}, 0 ≤ lam → lam < 1 / 2 → ∀ x : E, ‖M x‖ ≤ 1 →
      1 - 2 * lam ≤ ‖preludeMix x_pre lam (M x)‖ ∧
      ‖preludeMix x_pre lam (M x)‖ ≤ 1 ∧
      preludeLoopStep x_pre lam M x ∈ sphericalCap x_pre (1 - 2 * lam) := by
    intro lam hlam0 hlam_lt x hMx
    have hr_pos : 0 < 1 - 2 * lam := by linarith
    have h1m_pos : 0 ≤ 1 - lam := by linarith
    have hn1 : ‖(1 - lam) • x_pre‖ = 1 - lam := by
      rw [norm_smul, Real.norm_eq_abs, abs_of_nonneg h1m_pos, hx_pre, mul_one]
    have hn2_le : ‖lam • M x‖ ≤ lam := by
      rw [norm_smul, Real.norm_eq_abs, abs_of_nonneg hlam0]
      nlinarith
    have hle1 : ‖preludeMix x_pre lam (M x)‖ ≤ 1 := by
      unfold preludeMix
      have htri := norm_add_le ((1 - lam) • x_pre) (lam • M x)
      linarith [hn1, hn2_le]
    have hge : 1 - 2 * lam ≤ ‖preludeMix x_pre lam (M x)‖ := by
      unfold preludeMix
      have hrev := norm_sub_norm_le ((1 - lam) • x_pre) (-(lam • M x))
      rw [sub_neg_eq_add, norm_neg, hn1] at hrev
      linarith [hn2_le]
    have hmix_pos : 0 < ‖preludeMix x_pre lam (M x)‖ := lt_of_lt_of_le hr_pos hge
    have hmix_ne : preludeMix x_pre lam (M x) ≠ 0 := norm_pos_iff.mp hmix_pos
    have hnorm_T : ‖preludeLoopStep x_pre lam M x‖ = 1 :=
      norm_shellProj one_pos hmix_ne
    have hinner_Mx : -1 ≤ inner ℝ (M x) x_pre := by
      have hcs := abs_real_inner_le_norm (M x) x_pre
      rw [hx_pre, mul_one] at hcs
      have h1 := (abs_le.mp hcs).1
      linarith
    have hinner_mix : 1 - 2 * lam ≤ inner ℝ (preludeMix x_pre lam (M x)) x_pre := by
      unfold preludeMix
      rw [inner_add_left, inner_smul_left, inner_smul_left]
      simp only [conj_trivial]
      rw [real_inner_self_eq_norm_sq, hx_pre]
      nlinarith
    have hinner_T : 1 - 2 * lam ≤ inner ℝ (preludeLoopStep x_pre lam M x) x_pre := by
      unfold preludeLoopStep shellProj
      rw [inner_smul_left]
      simp only [conj_trivial]
      have hdiv_ge : (1 : ℝ) ≤ 1 / ‖preludeMix x_pre lam (M x)‖ :=
        (one_le_div hmix_pos).mpr hle1
      nlinarith
    exact ⟨hge, hle1, ⟨hnorm_T, hinner_T⟩⟩
  have hcont : ∀ x : E, ‖M x‖ ≤ 1 →
      ContinuousOn (fun lam : ℝ => preludeLoopStep x_pre lam M x) (Set.Ico 0 (1 / 2)) := by
    intro x hMx
    have hmix_cont : Continuous (fun lam : ℝ => preludeMix x_pre lam (M x)) := by
      unfold preludeMix
      exact ((continuous_const.sub continuous_id).smul continuous_const).add
        (continuous_id.smul continuous_const)
    have hnorm_cont :
        ContinuousOn (fun lam : ℝ => ‖preludeMix x_pre lam (M x)‖) (Set.Ico 0 (1 / 2)) :=
      (continuous_norm.comp hmix_cont).continuousOn
    have hnorm_ne : ∀ lam ∈ Set.Ico (0 : ℝ) (1 / 2), ‖preludeMix x_pre lam (M x)‖ ≠ 0 := by
      intro lam hlam
      have hge := (hstep hlam.1 hlam.2 x hMx).1
      exact ne_of_gt (by linarith [hlam.2])
    have hinv_cont :
        ContinuousOn (fun lam : ℝ => (1 : ℝ) / ‖preludeMix x_pre lam (M x)‖) (Set.Ico 0 (1 / 2)) :=
      continuousOn_const.div hnorm_cont hnorm_ne
    exact hinv_cont.smul hmix_cont.continuousOn
  refine ⟨hzero, hzero_iter, hcont, fun {lam} hlam0 hlam_lt => ?_⟩
  have hr_pos : 0 < 1 - 2 * lam := by linarith
  have hx_mem : x_pre ∈ sphericalCap x_pre (1 - 2 * lam) := by
    refine ⟨hx_pre, ?_⟩
    rw [real_inner_self_eq_norm_sq, hx_pre]
    linarith
  have hmaps : (∀ x ∈ sphericalCap x_pre (1 - 2 * lam), ‖M x‖ ≤ 1) →
      ∀ S : ℕ, Set.MapsTo ((preludeLoopStep x_pre lam M)^[S])
        (sphericalCap x_pre (1 - 2 * lam)) (sphericalCap x_pre (1 - 2 * lam)) := by
    intro hM S x hx
    induction S with
    | zero => simpa using hx
    | succ _ ih =>
      rw [Function.iterate_succ_apply']
      obtain ⟨_, _, hcap_mem⟩ := hstep hlam0 hlam_lt _ (hM _ ih)
      exact hcap_mem
  exact ⟨hr_pos, hx_mem, hstep hlam0 hlam_lt, hmaps⟩

/-- **Theorem 2c — Prelude-Anchored Spherical Banach Contraction Theorem (Sufficient Condition `lam * L < 1 - 2 * lam`):**
In any complete real Hilbert space `E` (`[CompleteSpace E]`), for a unit anchor `x_pre`, gate
`0 ≤ lam`, Lipschitz constant `0 ≤ L` on `cap := sphericalCap x_pre (1 - 2 * lam)` satisfying the
**sufficient** contraction condition `lam * L < 1 - 2 * lam` (equivalently `lam * (L + 2) < 1`,
which implies `lam < 1 / 2`), and middle-block map `M` mapping `cap` into the closed unit ball
(`‖M x‖ ≤ 1`) with `L`-Lipschitz constant on `cap`:
letting `T := preludeLoopStep x_pre lam M` and `ρ := lam * L / (1 - 2 * lam)`:
1. `lam < 1 / 2`, `0 ≤ ρ`, and `ρ < 1`;
2. `T` is `ρ`-Lipschitz on `cap`: `∀ x ∈ cap, ∀ y ∈ cap, ‖T x - T y‖ ≤ ρ * ‖x - y‖`;
3. there exists a **unique** settled fixed point `x_star ∈ cap` (`T x_star = x_star`), and for
   EVERY starting point `x ∈ cap`:
   - `Tendsto (fun S => T^[S] x) atTop (𝓝 x_star)`,
   - `∀ S : ℕ, ‖T^[S] x - x_star‖ ≤ ρ ^ S * ‖x - x_star‖`, and
   - `‖x - x_star‖ ≤ ‖T x - x‖ / (1 - ρ)`. -/
theorem prelude_anchored_banach_contraction
    [CompleteSpace E]
    (x_pre : E) (hx_pre : ‖x_pre‖ = 1)
    {lam L : ℝ} (hlam0 : 0 ≤ lam) (hL0 : 0 ≤ L) (hcontr : lam * L < 1 - 2 * lam)
    (M : E → E)
    (hM_ball : ∀ x ∈ sphericalCap x_pre (1 - 2 * lam), ‖M x‖ ≤ 1)
    (hM_lip : ∀ x ∈ sphericalCap x_pre (1 - 2 * lam),
      ∀ y ∈ sphericalCap x_pre (1 - 2 * lam), ‖M x - M y‖ ≤ L * ‖x - y‖) :
    let cap : Set E := sphericalCap x_pre (1 - 2 * lam);
    let T : E → E := preludeLoopStep x_pre lam M;
    let ρ : ℝ := lam * L / (1 - 2 * lam);
    (lam < 1 / 2 ∧ 0 ≤ ρ ∧ ρ < 1) ∧
    (∀ x ∈ cap, ∀ y ∈ cap, ‖T x - T y‖ ≤ ρ * ‖x - y‖) ∧
    (∃! x_star : E, x_star ∈ cap ∧ T x_star = x_star) ∧
    (∀ x_star ∈ cap, T x_star = x_star →
      ∀ x ∈ cap,
        Tendsto (fun S => T^[S] x) atTop (𝓝 x_star) ∧
        (∀ S : ℕ, ‖T^[S] x - x_star‖ ≤ ρ ^ S * ‖x - x_star‖) ∧
        ‖x - x_star‖ ≤ ‖T x - x‖ / (1 - ρ)) := by
  intro cap T ρ
  have hlam_lt : lam < 1 / 2 := by nlinarith [mul_nonneg hlam0 hL0]
  have hr_pos : 0 < 1 - 2 * lam := by linarith
  have hρ_nonneg : 0 ≤ ρ := div_nonneg (mul_nonneg hlam0 hL0) hr_pos.le
  have hρ_lt1 : ρ < 1 := (div_lt_one hr_pos).mpr hcontr
  obtain ⟨_, _, _, hcap_all⟩ := prelude_anchored_zero_gate_and_cap_confinement x_pre hx_pre M
  obtain ⟨_, hx_mem, hcap_step, hcap_maps⟩ := hcap_all hlam0 hlam_lt
  have hmaps : Set.MapsTo T cap cap := fun x hx => by
    obtain ⟨_, _, hcap_mem⟩ := hcap_step x (hM_ball x hx)
    exact hcap_mem
  have hT_lip : ∀ x ∈ cap, ∀ y ∈ cap, ‖T x - T y‖ ≤ ρ * ‖x - y‖ := by
    intro x hx y hy
    have hnx : 1 - 2 * lam ≤ ‖preludeMix x_pre lam (M x)‖ :=
      (hcap_step x (hM_ball x hx)).1
    have hny : 1 - 2 * lam ≤ ‖preludeMix x_pre lam (M y)‖ :=
      (hcap_step y (hM_ball y hy)).1
    obtain ⟨hsh_lip, _, _⟩ := shellProj_unit_lipschitz_outside_ball (E := E) hr_pos
    have hsh := hsh_lip _ _ hnx hny
    have hmix_sub : preludeMix x_pre lam (M x) - preludeMix x_pre lam (M y) = lam • (M x - M y) := by
      unfold preludeMix
      rw [smul_sub]
      abel
    have hmix_norm : ‖preludeMix x_pre lam (M x) - preludeMix x_pre lam (M y)‖ ≤
        lam * L * ‖x - y‖ := by
      rw [hmix_sub, norm_smul, Real.norm_eq_abs, abs_of_nonneg hlam0]
      have := mul_le_mul_of_nonneg_left (hM_lip x hx y hy) hlam0
      linarith
    have hbound : (1 / (1 - 2 * lam)) * ‖preludeMix x_pre lam (M x) - preludeMix x_pre lam (M y)‖ ≤
        ρ * ‖x - y‖ := by
      have hmul := mul_le_mul_of_nonneg_left hmix_norm (div_nonneg zero_le_one hr_pos.le)
      have heq : (1 / (1 - 2 * lam)) * (lam * L * ‖x - y‖) = ρ * ‖x - y‖ := by
        dsimp only [ρ]
        field_simp [hr_pos.ne']
      linarith
    exact le_trans hsh.2 hbound
  -- Apply Mathlib's Banach Fixed Point Theorem (`ContractingWith.exists_fixedPoint'`) on `cap`
  let Knn : NNReal := ⟨ρ, hρ_nonneg⟩
  have hK_lt : Knn < 1 := by exact_mod_cast hρ_lt1
  have hlip_rest : LipschitzWith Knn (hmaps.restrict T cap cap) := by
    refine LipschitzWith.of_dist_le_mul fun a b => ?_
    change dist (T a.1) (T b.1) ≤ ρ * dist a.1 b.1
    rw [dist_eq_norm, dist_eq_norm]
    exact hT_lip a.1 a.2 b.1 b.2
  have hcw : ContractingWith Knn (hmaps.restrict T cap cap) := ⟨hK_lt, hlip_rest⟩
  have hcomplete : IsComplete cap := (isClosed_sphericalCap x_pre (1 - 2 * lam)).isComplete
  obtain ⟨x_star, hx_star_mem, hx_star_fp, _, _⟩ :=
    hcw.exists_fixedPoint' hcomplete hmaps hx_mem (edist_ne_top _ _)
  have huniq : ∀ y : E, y ∈ cap ∧ T y = y → y = x_star := by
    rintro y ⟨hy_mem, hy_fp⟩
    have hle : ‖y - x_star‖ ≤ ρ * ‖y - x_star‖ := by
      have := hT_lip y hy_mem x_star hx_star_mem
      rw [hy_fp, hx_star_fp] at this
      exact this
    have h0 : ‖y - x_star‖ = 0 := by nlinarith [norm_nonneg (y - x_star)]
    exact sub_eq_zero.mp (norm_eq_zero.mp h0)
  have hconv : ∀ xs ∈ cap, T xs = xs →
      ∀ x ∈ cap,
        Tendsto (fun S => T^[S] x) atTop (𝓝 xs) ∧
        (∀ S : ℕ, ‖T^[S] x - xs‖ ≤ ρ ^ S * ‖x - xs‖) ∧
        ‖x - xs‖ ≤ ‖T x - x‖ / (1 - ρ) := by
    intro xs hxs_mem hxs_fp x hx
    have hrate : ∀ S : ℕ, ‖T^[S] x - xs‖ ≤ ρ ^ S * ‖x - xs‖ := by
      intro S
      induction S with
      | zero => simp
      | succ n ih =>
        have hmem_n : T^[n] x ∈ cap := hcap_maps hM_ball n hx
        rw [Function.iterate_succ_apply', ← hxs_fp]
        have h1 := hT_lip (T^[n] x) hmem_n xs hxs_mem
        rw [hxs_fp] at h1 ⊢
        calc
          ‖T (T^[n] x) - xs‖ ≤ ρ * ‖T^[n] x - xs‖ := h1
          _ ≤ ρ * (ρ ^ n * ‖x - xs‖) := mul_le_mul_of_nonneg_left ih hρ_nonneg
          _ = ρ ^ (n + 1) * ‖x - xs‖ := by ring
    have htend : Tendsto (fun S => T^[S] x) atTop (𝓝 xs) := by
      rw [tendsto_iff_norm_sub_tendsto_zero]
      have h0 : Tendsto (fun S : ℕ => ρ ^ S * ‖x - xs‖) atTop (𝓝 0) := by
        simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one hρ_nonneg hρ_lt1).mul_const ‖x - xs‖
      exact squeeze_zero (fun _ => norm_nonneg _) hrate h0
    have hapriori : ‖x - xs‖ ≤ ‖T x - x‖ / (1 - ρ) := by
      have htri : ‖x - xs‖ ≤ ‖x - T x‖ + ‖T x - xs‖ := by
        have heq : x - xs = (x - T x) + (T x - xs) := by abel
        rw [heq]
        exact norm_add_le _ _
      have hstep1 : ‖T x - xs‖ ≤ ρ * ‖x - xs‖ := by
        have := hT_lip x hx xs hxs_mem
        rw [hxs_fp] at this
        exact this
      rw [norm_sub_rev x (T x)] at htri
      have h1mr : 0 < 1 - ρ := by linarith
      rw [le_div_iff₀ h1mr]
      nlinarith
    exact ⟨htend, hrate, hapriori⟩
  exact ⟨⟨hlam_lt, hρ_nonneg, hρ_lt1⟩, hT_lip, ⟨x_star, ⟨hx_star_mem, hx_star_fp⟩, huniq⟩, hconv⟩

/-- Recursive `S`-pass `SU(2)` fiber loop state: at pass `0` returns `s`; at pass `S + 1`
left-multiplies each site `i`'s frame by `steps S i ∈ SU(2)` while preserving amplitudes. -/
def su2LoopState {m : ℕ} (s : SpineSU2.SU2State m)
    (steps : ℕ → Fin m → SpineSU2.SU2) : ℕ → SpineSU2.SU2State m
  | 0 => s
  | S + 1 => fun i => ⟨steps S i * (su2LoopState s steps S i).frame, (su2LoopState s steps S i).amp⟩

/-- Accumulated `S`-pass `SU(2)` holonomy product at site `i`:
`loopHolonomy steps i 0 = 1`, `loopHolonomy steps i (S + 1) = steps S i * loopHolonomy steps i S`. -/
def loopHolonomy {m : ℕ} (steps : ℕ → Fin m → SpineSU2.SU2) (i : Fin m) : ℕ → SpineSU2.SU2
  | 0 => 1
  | S + 1 => steps S i * loopHolonomy steps i S

/-- Explicit `SU(2)` step corresponding to the unit imaginary quaternion `qI = (0, 1, 0, 0)`. -/
noncomputable def su2StepI : SpineSU2.SU2 :=
  ⟨Quaternion.toMatrixℂ (⟨0, 1, 0, 0⟩ : ℍ),
    Quaternion.toMatrixℂ_mem_specialUnitaryGroup (by simp [Quaternion.normSq_def'])⟩

/-- Explicit `SU(2)` step corresponding to the unit imaginary quaternion `qJ = (0, 0, 1, 0)`. -/
noncomputable def su2StepJ : SpineSU2.SU2 :=
  ⟨Quaternion.toMatrixℂ (⟨0, 0, 1, 0⟩ : ℍ),
    Quaternion.toMatrixℂ_mem_specialUnitaryGroup (by simp [Quaternion.normSq_def'])⟩

/-- **Theorem 2d — Global (Site-Uniform) `SU(2)` Invariance & Loop-Level Order Sensitivity (`.rooted`):**
1. **Holonomy factorization:** for every `S : ℕ` and site `i : Fin m`,
   `(su2LoopState s steps S i).frame = loopHolonomy steps i S * (s i).frame` and
   `(su2LoopState s steps S i).amp = (s i).amp`;
2. **Global (site-uniform) `SU(2)` invariance:** if every loop step applies a site-uniform `SU(2)`
   rotation (`∀ S i j, steps S i = steps S j`), then BOTH `SpineSU2.su2Energy K` and
   `MotherSpine.motherEnergy (Kr K) 1` are invariant across all `S : ℕ` (this is global invariance,
   not local gauge invariance);
3. **Loop-level order dichotomy on the SAME state `s`:**
   - any 2-pass embedded `U(1)` fiber loop (`SpineSU2.u1Frame`) produces the exact same
     `su2LoopState` when passes `0` and `1` are swapped;
   - for EVERY site `i : Fin m`, swapping the explicit `SU(2)` steps `su2StepI` and `su2StepJ`
     between passes `0` and `1` produces strictly different 2-pass loop frames on `s`
     (`frame₁₂ ≠ frame₂₁`). -/
theorem su2_fiber_loop_global_invariance_and_order_sensitivity
    {m : ℕ} (K : Coupling (Fin m)) (s : SpineSU2.SU2State m)
    (steps : ℕ → Fin m → SpineSU2.SU2) :
    (∀ S : ℕ, ∀ i : Fin m,
      (su2LoopState s steps S i).frame = loopHolonomy steps i S * (s i).frame ∧
      (su2LoopState s steps S i).amp = (s i).amp) ∧
    ((∀ S : ℕ, ∀ i j : Fin m, steps S i = steps S j) →
      ∀ S : ℕ,
        SpineSU2.su2Energy K (su2LoopState s steps S) = SpineSU2.su2Energy K s ∧
        motherEnergy (Spine.Kr K) (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
            (fun i => su2Matrix (su2LoopState s steps S i)) =
          motherEnergy (Spine.Kr K) (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
            (fun i => su2Matrix (s i))) ∧
    (∀ θ₁ θ₂ : Fin m → Real.Angle,
      su2LoopState s (fun S i => if S = 0 then SpineSU2.u1Frame (θ₁ i) else SpineSU2.u1Frame (θ₂ i)) 2 =
      su2LoopState s (fun S i => if S = 0 then SpineSU2.u1Frame (θ₂ i) else SpineSU2.u1Frame (θ₁ i)) 2) ∧
    (∀ i : Fin m,
      (su2LoopState s (fun S _ => if S = 0 then su2StepI else su2StepJ) 2 i).frame ≠
      (su2LoopState s (fun S _ => if S = 0 then su2StepJ else su2StepI) 2 i).frame) := by
  have hhol : ∀ S : ℕ, ∀ i : Fin m,
      (su2LoopState s steps S i).frame = loopHolonomy steps i S * (s i).frame ∧
      (su2LoopState s steps S i).amp = (s i).amp := by
    intro S i
    induction S with
    | zero => exact ⟨(one_mul _).symm, rfl⟩
    | succ n ih =>
      refine ⟨?_, ih.2⟩
      change steps n i * (su2LoopState s steps n i).frame =
        (steps n i * loopHolonomy steps i n) * (s i).frame
      rw [ih.1, mul_assoc]
  have hunif : (∀ S : ℕ, ∀ i j : Fin m, steps S i = steps S j) →
      ∀ S : ℕ,
        SpineSU2.su2Energy K (su2LoopState s steps S) = SpineSU2.su2Energy K s ∧
        motherEnergy (Spine.Kr K) (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
            (fun i => su2Matrix (su2LoopState s steps S i)) =
          motherEnergy (Spine.Kr K) (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
            (fun i => su2Matrix (s i)) := by
    intro hunif_steps S
    have htr_eq : ∀ i j : Fin m,
        Matrix.trace ((su2LoopState s steps S i).U * ((su2LoopState s steps S j).U)ᴴ) =
          Matrix.trace ((s i).U * ((s j).U)ᴴ) := by
      intro i j
      induction S with
      | zero => rfl
      | succ n ih =>
        set g : SpineSU2.SU2 := steps n i
        have hgj : steps n j = g := (hunif_steps n i j).symm
        have hUi : (su2LoopState s steps (n + 1) i).U =
            (g : Matrix (Fin 2) (Fin 2) ℂ) * (su2LoopState s steps n i).U := rfl
        have hUj : (su2LoopState s steps (n + 1) j).U =
            (g : Matrix (Fin 2) (Fin 2) ℂ) * (su2LoopState s steps n j).U := by
          change ((steps n j : Matrix (Fin 2) (Fin 2) ℂ) * (su2LoopState s steps n j).U) = _
          rw [hgj]
        have hgu : (g : Matrix (Fin 2) (Fin 2) ℂ)ᴴ * (g : Matrix (Fin 2) (Fin 2) ℂ) = 1 :=
          Matrix.mem_unitaryGroup_iff'.mp g.2.1
        rw [hUi, hUj, Matrix.conjTranspose_mul]
        calc
          Matrix.trace (((g : Matrix (Fin 2) (Fin 2) ℂ) * (su2LoopState s steps n i).U) *
              (((su2LoopState s steps n j).U)ᴴ * (g : Matrix (Fin 2) (Fin 2) ℂ)ᴴ))
              = Matrix.trace ((g : Matrix (Fin 2) (Fin 2) ℂ) *
                  (((su2LoopState s steps n i).U * ((su2LoopState s steps n j).U)ᴴ) *
                    (g : Matrix (Fin 2) (Fin 2) ℂ)ᴴ)) := by simp [Matrix.mul_assoc]
          _ = Matrix.trace ((((su2LoopState s steps n i).U * ((su2LoopState s steps n j).U)ᴴ) *
                (g : Matrix (Fin 2) (Fin 2) ℂ)ᴴ) * (g : Matrix (Fin 2) (Fin 2) ℂ)) :=
                Matrix.trace_mul_comm _ _
          _ = Matrix.trace (((su2LoopState s steps n i).U * ((su2LoopState s steps n j).U)ᴴ) *
                ((g : Matrix (Fin 2) (Fin 2) ℂ)ᴴ * (g : Matrix (Fin 2) (Fin 2) ℂ))) := by
                simp [Matrix.mul_assoc]
          _ = Matrix.trace ((su2LoopState s steps n i).U * ((su2LoopState s steps n j).U)ᴴ) := by
                rw [hgu, Matrix.mul_one]
          _ = Matrix.trace ((s i).U * ((s j).U)ᴴ) := ih
    have hsu2 : SpineSU2.su2Energy K (su2LoopState s steps S) = SpineSU2.su2Energy K s := by
      unfold SpineSU2.su2Energy
      congr 1
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      rw [(hhol S i).2, (hhol S j).2, htr_eq i j]
    have hmother :
        motherEnergy (Spine.Kr K) (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
            (fun i => su2Matrix (su2LoopState s steps S i)) =
          motherEnergy (Spine.Kr K) (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
            (fun i => su2Matrix (s i)) :=
      ((motherEnergy_su2_eq_su2TwistedEnergy K (fun _ _ => (1 : SpineSU2.SU2))
          (su2LoopState s steps S)).trans
        (su2TwistedEnergy_one_eq_su2Energy K (su2LoopState s steps S))).trans
        (hsu2.trans
          ((su2TwistedEnergy_one_eq_su2Energy K s).symm.trans
            (motherEnergy_su2_eq_su2TwistedEnergy K (fun _ _ => (1 : SpineSU2.SU2)) s).symm))
    exact ⟨hsu2, hmother⟩
  have hu1_comm : ∀ θ₁ θ₂ : Real.Angle,
      SpineSU2.u1Frame θ₁ * SpineSU2.u1Frame θ₂ = SpineSU2.u1Frame θ₂ * SpineSU2.u1Frame θ₁ := by
    intro θ₁ θ₂
    induction θ₁ using Real.Angle.induction_on with
    | h x =>
      induction θ₂ using Real.Angle.induction_on with
      | h y =>
        apply Subtype.ext
        change ((SpineSU2.u1Frame (x : Real.Angle) : Matrix (Fin 2) (Fin 2) ℂ) *
            (SpineSU2.u1Frame (y : Real.Angle) : Matrix (Fin 2) (Fin 2) ℂ)) =
          ((SpineSU2.u1Frame (y : Real.Angle) : Matrix (Fin 2) (Fin 2) ℂ) *
            (SpineSU2.u1Frame (x : Real.Angle) : Matrix (Fin 2) (Fin 2) ℂ))
        rw [SpineSU2.u1Frame_coe x, SpineSU2.u1Frame_coe y]
        ext a b
        fin_cases a <;> fin_cases b <;> simp [Matrix.mul_apply, Fin.sum_univ_two, mul_comm]
  have hu1_swap : ∀ θ₁ θ₂ : Fin m → Real.Angle,
      su2LoopState s (fun S i => if S = 0 then SpineSU2.u1Frame (θ₁ i) else SpineSU2.u1Frame (θ₂ i)) 2 =
      su2LoopState s (fun S i => if S = 0 then SpineSU2.u1Frame (θ₂ i) else SpineSU2.u1Frame (θ₁ i)) 2 := by
    intro θ₁ θ₂
    funext i
    simp only [su2LoopState]
    congr 1
    simp only [Nat.succ_ne_zero, ↓reduceIte]
    rw [← mul_assoc, ← mul_assoc, hu1_comm (θ₂ i) (θ₁ i)]
  have hnoncomm_loop : ∀ i : Fin m,
      (su2LoopState s (fun S _ => if S = 0 then su2StepI else su2StepJ) 2 i).frame ≠
      (su2LoopState s (fun S _ => if S = 0 then su2StepJ else su2StepI) 2 i).frame := by
    intro i heq
    have hmul_s : (su2StepJ * su2StepI) * (s i).frame = (su2StepI * su2StepJ) * (s i).frame := by
      simpa [su2LoopState, mul_assoc] using heq
    have hmul : su2StepJ * su2StepI = su2StepI * su2StepJ := mul_right_cancel hmul_s
    let qi : ℍ := ⟨0, 1, 0, 0⟩
    let qj : ℍ := ⟨0, 0, 1, 0⟩
    have hm : Quaternion.toMatrixℂ qj * Quaternion.toMatrixℂ qi =
        Quaternion.toMatrixℂ qi * Quaternion.toMatrixℂ qj := congrArg Subtype.val hmul
    rw [← map_mul, ← map_mul] at hm
    have hq : qj * qi = qi * qj := Quaternion.toMatrixℂ_injective hm
    have him : (qj * qi).imK = (qi * qj).imK := congrArg (fun a : ℍ => a.imK) hq
    simp [qi, qj] at him
    linarith
  exact ⟨hhol, hunif, hu1_swap, hnoncomm_loop⟩

end PreludeAnchoredContraction

/-! ## 3. Family 3 — First-Order Single-Site Crowding-Sign Threshold & Variational Liquid-Crystal Band -/

section SingleSiteCrowdingThreshold

/-- Unconditional algebraic identity `nematicCrowdingEnergy z = uniformityEnergy 0 1 z`
(the same equality proved on unit-sphere ensembles in clause 6 of
`HourglassWaist.participationRatio_unit_eq_inv_frobSq`, here without the unit-norm hypothesis). -/
lemma nematicCrowdingEnergy_eq_uniformityEnergy {N D : ℕ} (z : Fin N → Fin D → ℝ) :
    nematicCrowdingEnergy z = uniformityEnergy 0 1 z := by
  unfold nematicCrowdingEnergy uniformityEnergy
  ring

/-- **Theorem 3a — First-Order Single-Site Crowding-Sign Threshold (`.rooted` on `BridgeLohe.loheRHS` & `SpineSU2.su2Flow`):**
For any unit-quaternion ensemble `q : Fin n → ℍ` (`0 < n`, `∀ i, ‖q i‖ = 1`, `z := quatToR4 ∘ q`,
and unit-amplitude state `s := SpineSU2.ofQuat q hq (fun _ => 1)`), site `k : Fin n`, and real
combination weights `c_attr, c_nem : ℝ`:
- Let `v_attr := (-2 : ℝ) • loheRHS (q k) (quatNematicField q k)` (the collapse-promoting
  quenched-Gram `MotherSpine`/`SpineSU2` flow direction; under `hnn : ∀ i j, 0 ≤ ⟪q i, q j⟫`,
  `SpineSU2.su2Flow (quatGramCouplingNN q hnn) s k = toMatrixℂ v_attr`);
- Let `v_nem := loheRHS (q k) (quatNematicField q k)` (the repulsive nematic direction, with
  `quatToR4 v_nem = nematicTangentialForce z k`);
- Note `v_attr = (-2) • v_nem` identically (antiparallel along one tangent direction), so
  `v_comb := quatToR4 (c_attr • v_attr + c_nem • v_nem) = (c_nem - 2 * c_attr) • F_nem(z, k)`.
Then:
1. `v_comb = (c_nem - 2 * c_attr) • nematicTangentialForce z k` (in particular `v_comb = 0` at
   `c_nem = 2 * c_attr`);
2. **Exact single-site directional derivative of `nematicCrowdingEnergy` (= `uniformityEnergy 0 1`,
   cf. `HourglassWaist.participationRatio_unit_eq_inv_frobSq`)** at `ε = 0`:
   `HasDerivAt (fun ε => nematicCrowdingEnergy (Function.update z k (z k + ε • v_comb))) (-((c_nem - 2 * c_attr) / (n : ℝ)) * ZeroNNFrontier.normSq (nematicTangentialForce z k)) 0`;
3. **Exact non-stationary sign trichotomy (`nematicTangentialForce z k ≠ 0`):**
   - `c_nem < 2 * c_attr ↔ 0 < d` (first-order crowding ascent),
   - `c_nem = 2 * c_attr ↔ d = 0` (exact cancellation `v_comb = 0`, zero perturbation),
   - `2 * c_attr < c_nem ↔ d < 0` (first-order crowding descent);
4. **Exact stationary-point caveat:** when `nematicTangentialForce z k = 0` (including exact
   isotropy or rank-1 collapse by Module 12 Theorem 1g), `d = 0` for all `c_attr, c_nem`.

*Scope boundary:* first-order single-site directional derivative at one frozen configuration; no
loop iteration, multi-site update, or Lyapunov/spectral stability is proved here. -/
theorem quenched_gram_single_site_crowding_threshold
    {n : ℕ} (hn : 0 < n)
    (q : Fin n → ℍ) (hq : ∀ i : Fin n, ‖q i‖ = 1)
    (k : Fin n) (c_attr c_nem : ℝ) :
    let z : Fin n → Fin 4 → ℝ := fun i => quatToR4 (q i);
    let v_attr : ℍ := (-2 : ℝ) • loheRHS (q k) (quatNematicField q k);
    let v_nem : ℍ := loheRHS (q k) (quatNematicField q k);
    let v_comb : Fin 4 → ℝ := quatToR4 (c_attr • v_attr + c_nem • v_nem);
    let d : ℝ := -((c_nem - 2 * c_attr) / (n : ℝ)) *
      ZeroNNFrontier.normSq (nematicTangentialForce z k);
    v_comb = (c_nem - 2 * c_attr) • nematicTangentialForce z k ∧
    (∀ hnn : ∀ i j : Fin n, 0 ≤ inner ℝ (q i) (q j),
      SpineSU2.su2Flow (quatGramCouplingNN q hnn) (SpineSU2.ofQuat q hq (fun _ => 1)) k =
        Quaternion.toMatrixℂ v_attr) ∧
    HasDerivAt (fun ε : ℝ => nematicCrowdingEnergy (Function.update z k (z k + ε • v_comb))) d 0 ∧
    (nematicTangentialForce z k ≠ 0 →
      (c_nem < 2 * c_attr ↔ 0 < d) ∧
      (c_nem = 2 * c_attr ↔ d = 0) ∧
      (2 * c_attr < c_nem ↔ d < 0)) ∧
    (nematicTangentialForce z k = 0 → d = 0) := by
  intro z v_attr v_nem v_comb d
  obtain ⟨hz_unit, _, _, hlohe, _, _, _, _⟩ := quat_nematic_force_eq_loheRHS q hq
  have hv_comb : v_comb = (c_nem - 2 * c_attr) • nematicTangentialForce z k := by
    dsimp only [v_comb, v_attr, v_nem]
    rw [← hlohe k]
    ext a
    fin_cases a <;> simp [quatToR4, Pi.smul_apply, smul_eq_mul] <;> ring
  have hflow_nn : ∀ hnn : ∀ i j : Fin n, 0 ≤ inner ℝ (q i) (q j),
      SpineSU2.su2Flow (quatGramCouplingNN q hnn) (SpineSU2.ofQuat q hq (fun _ => 1)) k =
        Quaternion.toMatrixℂ v_attr := by
    intro hnn
    obtain ⟨_, _, _, _, _, hnn_block, _, _⟩ :=
      motherSpine_su2_hourglass_nematic_trunk_law hn (fun _ _ => (0 : NNReal))
        (fun _ _ => rfl) q hq 0
    obtain ⟨_, _, hsu2flow, _, _⟩ := hnn_block hnn
    exact hsu2flow k
  have hderiv :
      HasDerivAt (fun ε : ℝ => nematicCrowdingEnergy (Function.update z k (z k + ε • v_comb))) d 0 := by
    have hdir := nematic_mean_uniformity_directional_deriv 0 1 z k v_comb
    have hdot_v : ZeroNNFrontier.dot ((nematicCov z).mulVec (z k)) v_comb =
        -(c_nem - 2 * c_attr) * ZeroNNFrontier.normSq (nematicTangentialForce z k) := by
      obtain ⟨_, _, hdesc, _⟩ := nematic_tangential_force_identity_and_stationarity z k (hz_unit k)
      rw [ZeroNNFrontier.dot_comm, hv_comb, ZeroNNFrontier.dot_smul_left, hdesc]
      ring
    have hslope : (1 / (n : ℝ)) * ZeroNNFrontier.dot
        ((0 : ℝ) • meanVec z + (1 : ℝ) • (nematicCov z).mulVec (z k)) v_comb = d := by
      simp only [zero_smul, one_smul, zero_add]
      rw [hdot_v]
      dsimp only [d]
      ring
    rw [hslope] at hdir
    have hfun : (fun ε : ℝ => nematicCrowdingEnergy (Function.update z k (z k + ε • v_comb))) =
        (fun ε : ℝ => uniformityEnergy 0 1 (Function.update z k (z k + ε • v_comb))) :=
      funext fun ε => nematicCrowdingEnergy_eq_uniformityEnergy _
    rwa [hfun]
  have hn_pos : (0 : ℝ) < (n : ℝ) := Nat.cast_pos.mpr hn
  have htrich : nematicTangentialForce z k ≠ 0 →
      (c_nem < 2 * c_attr ↔ 0 < d) ∧
      (c_nem = 2 * c_attr ↔ d = 0) ∧
      (2 * c_attr < c_nem ↔ d < 0) := by
    intro hFne
    have hFpos : 0 < ZeroNNFrontier.normSq (nematicTangentialForce z k) :=
      lt_of_le_of_ne (ZeroNNFrontier.normSq_nonneg _)
        (Ne.symm (mt (ZeroNNFrontier.normSq_eq_zero_iff _).mp hFne))
    have hc_pos : 0 < ZeroNNFrontier.normSq (nematicTangentialForce z k) / (n : ℝ) :=
      div_pos hFpos hn_pos
    have hd_eq : d = (2 * c_attr - c_nem) *
        (ZeroNNFrontier.normSq (nematicTangentialForce z k) / (n : ℝ)) := by
      dsimp only [d]
      ring
    refine ⟨?_, ?_, ?_⟩
    · rw [hd_eq]
      constructor
      · intro hlt; exact mul_pos (by linarith) hc_pos
      · intro hpos
        by_contra hge
        have : (2 * c_attr - c_nem) *
            (ZeroNNFrontier.normSq (nematicTangentialForce z k) / (n : ℝ)) ≤ 0 :=
          mul_nonpos_of_nonpos_of_nonneg (by linarith) hc_pos.le
        linarith
    · rw [hd_eq]
      constructor
      · intro heq; rw [heq]; ring
      · intro hd0
        have h0 : 2 * c_attr - c_nem = 0 := (mul_eq_zero.mp hd0).resolve_right hc_pos.ne'
        linarith
    · rw [hd_eq]
      constructor
      · intro hgt; exact mul_neg_of_neg_of_pos (by linarith) hc_pos
      · intro hneg
        by_contra hle
        have : 0 ≤ (2 * c_attr - c_nem) *
            (ZeroNNFrontier.normSq (nematicTangentialForce z k) / (n : ℝ)) :=
          mul_nonneg (by linarith) hc_pos.le
        linarith
  have hstat : nematicTangentialForce z k = 0 → d = 0 := by
    intro h0
    dsimp only [d]
    rw [h0, (ZeroNNFrontier.normSq_eq_zero_iff _).mpr rfl, mul_zero]
  exact ⟨hv_comb, hflow_nn, hderiv, htrich, hstat⟩

/-- **Theorem 3b — Exact Two-Sided Variational Liquid-Crystal Equilibrium Band (`(1, D)`):**
For compression weight `α > 0`, nematic repulsion `γ > 0`, and ambient dimension `1 < D`
(which ensures the open parameter band `(α, α * D²)` is non-empty), the unique global minimizer
`p_star := Real.sqrt (γ / α)` of `bottleneckFreeEnergy α γ` on `(0, ∞)` satisfies:
1. `α < α * D ^ 2` (non-empty liquid-crystal parameter window);
2. `1 < p_star ↔ α < γ` (strictly above rank-1 collapse);
3. `p_star < D ↔ γ < α * D ^ 2` (strictly below ambient rim saturation);
4. `(1 < p_star ∧ p_star < D) ↔ (α < γ ∧ γ < α * D ^ 2)`. -/
theorem variational_liquid_crystal_band_iff
    {α γ D : ℝ} (hα : 0 < α) (hγ : 0 < γ) (hD : 1 < D) :
    let p_star : ℝ := Real.sqrt (γ / α);
    (∀ p : ℝ, 0 < p →
      bottleneckFreeEnergy α γ p_star ≤ bottleneckFreeEnergy α γ p ∧
      (bottleneckFreeEnergy α γ p = bottleneckFreeEnergy α γ p_star ↔ p = p_star)) ∧
    α < α * D ^ 2 ∧
    (1 < p_star ↔ α < γ) ∧
    (p_star < D ↔ γ < α * D ^ 2) ∧
    ((1 < p_star ∧ p_star < D) ↔ (α < γ ∧ γ < α * D ^ 2)) := by
  intro p_star
  obtain ⟨_, _, _, _, _, _, hmin⟩ := bottleneck_freeEnergy_unique_min hα hγ
  have hp_pos : 0 < p_star := Real.sqrt_pos.mpr (div_pos hγ hα)
  have hp_sq : p_star ^ 2 = γ / α := Real.sq_sqrt (div_pos hγ hα).le
  have hband_nonempty : α < α * D ^ 2 := by
    have hD2 : (1 : ℝ) < D ^ 2 := by nlinarith
    nlinarith
  have h1_iff : 1 < p_star ↔ α < γ := by
    constructor
    · intro hlt
      have hsq : (1 : ℝ) < p_star ^ 2 := by nlinarith
      rw [hp_sq, one_lt_div hα] at hsq
      exact hsq
    · intro hlt
      have hsq : (1 : ℝ) < p_star ^ 2 := by rw [hp_sq, one_lt_div hα]; exact hlt
      nlinarith [hp_pos]
  have hD_iff : p_star < D ↔ γ < α * D ^ 2 := by
    constructor
    · intro hlt
      have hsq : p_star ^ 2 < D ^ 2 := by nlinarith
      rw [hp_sq, div_lt_iff₀ hα] at hsq
      linarith
    · intro hlt
      have hsq : p_star ^ 2 < D ^ 2 := by
        rw [hp_sq, div_lt_iff₀ hα]
        linarith
      nlinarith [hD]
  exact ⟨hmin, hband_nonempty, h1_iff, hD_iff, and_congr h1_iff hD_iff⟩

end SingleSiteCrowdingThreshold

/-! ## 4. Family 4 — Exact Catenoid `sech⁴` Initialization Profile & Finite-Window Bridge -/

section CatenoidSech4Init

/-- Catenoid curvature-matched `sech⁴` initialization schedule (intended for `0 < r₀` and
`γ_rim < γ_waist`): `γ_init(ℓ) = γ_rim + (γ_waist - γ_rim) / cosh⁴((ℓ - ℓ₀) / r₀)`. -/
noncomputable def sech4InitProfile (γ_rim γ_waist r₀ ℓ₀ ℓ : ℝ) : ℝ :=
  γ_rim + (γ_waist - γ_rim) / (Real.cosh ((ℓ - ℓ₀) / r₀)) ^ 4

/-- **Theorem 4a — Catenoid `sech⁴` Initialization Profile Law:**
For `0 < r₀`, `γ_rim < γ_waist`, and waist depth `ℓ₀ : ℝ`:
1. `sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ₀ = γ_waist`;
2. `∀ ℓ, γ_rim < sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ ∧ sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ ≤ γ_waist`
   with `sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ = γ_waist ↔ ℓ = ℓ₀`;
3. exact symmetry around the waist: `∀ d, γ_init(ℓ₀ - d) = γ_init(ℓ₀ + d)`;
4. strict monotone decay away from `ℓ₀`:
   `|ℓ₁ - ℓ₀| < |ℓ₂ - ℓ₀| → γ_init(ℓ₂) < γ_init(ℓ₁)`;
5. **exact normalized catenoid curvature identity:**
   `(γ_init(ℓ) - γ_rim) / (γ_waist - γ_rim) = |catenoidCurvature r₀ ℓ₀ ℓ| / |catenoidCurvature r₀ ℓ₀ ℓ₀|`. -/
theorem catenoid_sech4_init_profile
    {γ_rim γ_waist r₀ : ℝ} (hr₀ : 0 < r₀) (hγ : γ_rim < γ_waist) (ℓ₀ : ℝ) :
    sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ₀ = γ_waist ∧
    (∀ ℓ : ℝ,
      γ_rim < sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ ∧
      sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ ≤ γ_waist ∧
      (sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ = γ_waist ↔ ℓ = ℓ₀)) ∧
    (∀ d : ℝ,
      sech4InitProfile γ_rim γ_waist r₀ ℓ₀ (ℓ₀ - d) =
        sech4InitProfile γ_rim γ_waist r₀ ℓ₀ (ℓ₀ + d)) ∧
    (∀ ℓ₁ ℓ₂ : ℝ, |ℓ₁ - ℓ₀| < |ℓ₂ - ℓ₀| →
      sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ₂ < sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ₁) ∧
    (∀ ℓ : ℝ,
      (sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ - γ_rim) / (γ_waist - γ_rim) =
        |catenoidCurvature r₀ ℓ₀ ℓ| / |catenoidCurvature r₀ ℓ₀ ℓ₀|) := by
  have hgap : 0 < γ_waist - γ_rim := sub_pos.mpr hγ
  have hcurv_val : ∀ x : ℝ,
      |catenoidCurvature r₀ ℓ₀ x| = 1 / (r₀ ^ 2 * (Real.cosh ((x - ℓ₀) / r₀)) ^ 4) := by
    intro x
    obtain ⟨_, _, _, _, _, hK1, _, hKneg, _, _, _⟩ :=
      catenoid_minimal_surface_exact_geometry hr₀ ℓ₀ x
    rw [abs_of_neg hKneg, hK1, neg_neg]
  have hcurv_0 : |catenoidCurvature r₀ ℓ₀ ℓ₀| = 1 / r₀ ^ 2 := by
    rw [hcurv_val ℓ₀]
    simp
  have hratio : ∀ ℓ : ℝ,
      (sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ - γ_rim) / (γ_waist - γ_rim) =
        |catenoidCurvature r₀ ℓ₀ ℓ| / |catenoidCurvature r₀ ℓ₀ ℓ₀| := by
    intro ℓ
    unfold sech4InitProfile
    rw [add_sub_cancel_left, hcurv_val ℓ, hcurv_0]
    have hc4_pos : 0 < (Real.cosh ((ℓ - ℓ₀) / r₀)) ^ 4 :=
      pow_pos (lt_of_lt_of_le one_pos (Real.one_le_cosh _)) 4
    field_simp [hgap.ne', hr₀.ne', hc4_pos.ne']
  have hpeak0 : sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ₀ = γ_waist := by
    unfold sech4InitProfile
    simp
  have hbounds : ∀ ℓ : ℝ,
      γ_rim < sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ ∧
      sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ ≤ γ_waist ∧
      (sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ = γ_waist ↔ ℓ = ℓ₀) := by
    intro ℓ
    obtain ⟨_, _, _, _, _, _, _, hKneg, ⟨hK_le_raw, hK_eq_raw⟩, _, _⟩ :=
      catenoid_minimal_surface_exact_geometry hr₀ ℓ₀ ℓ
    have hK_le : |catenoidCurvature r₀ ℓ₀ ℓ| ≤ |catenoidCurvature r₀ ℓ₀ ℓ₀| := by
      rw [hcurv_0]
      exact hK_le_raw
    have hK_eq_iff : |catenoidCurvature r₀ ℓ₀ ℓ| = |catenoidCurvature r₀ ℓ₀ ℓ₀| ↔ ℓ = ℓ₀ := by
      rw [hcurv_0]
      exact hK_eq_raw
    have hK_pos : 0 < |catenoidCurvature r₀ ℓ₀ ℓ| := abs_pos.mpr (ne_of_lt hKneg)
    have hK0_pos : 0 < |catenoidCurvature r₀ ℓ₀ ℓ₀| := by
      rw [hcurv_0]; exact div_pos one_pos (sq_pos_of_pos hr₀)
    have hlin : sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ =
        γ_rim + (γ_waist - γ_rim) * (|catenoidCurvature r₀ ℓ₀ ℓ| / |catenoidCurvature r₀ ℓ₀ ℓ₀|) := by
      calc
        sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ
            = γ_rim + (γ_waist - γ_rim) *
                ((sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ - γ_rim) / (γ_waist - γ_rim)) := by
              field_simp [hgap.ne']
              ring
        _ = γ_rim + (γ_waist - γ_rim) *
              (|catenoidCurvature r₀ ℓ₀ ℓ| / |catenoidCurvature r₀ ℓ₀ ℓ₀|) := by
              rw [hratio ℓ]
    refine ⟨?_, ?_, ?_⟩
    · rw [hlin]
      have hterm : 0 < (γ_waist - γ_rim) * (|catenoidCurvature r₀ ℓ₀ ℓ| / |catenoidCurvature r₀ ℓ₀ ℓ₀|) :=
        mul_pos hgap (div_pos hK_pos hK0_pos)
      linarith
    · rw [hlin]
      have hdiv_le : |catenoidCurvature r₀ ℓ₀ ℓ| / |catenoidCurvature r₀ ℓ₀ ℓ₀| ≤ 1 :=
        (div_le_one hK0_pos).mpr hK_le
      nlinarith
    · rw [hlin]
      constructor
      · intro heq
        have hmul : (γ_waist - γ_rim) * (|catenoidCurvature r₀ ℓ₀ ℓ| / |catenoidCurvature r₀ ℓ₀ ℓ₀|) =
            γ_waist - γ_rim := by linarith
        have hdiv1 : |catenoidCurvature r₀ ℓ₀ ℓ| / |catenoidCurvature r₀ ℓ₀ ℓ₀| = 1 :=
          mul_left_cancel₀ hgap.ne' (hmul.trans (mul_one _).symm)
        exact hK_eq_iff.mp ((div_eq_one_iff_eq hK0_pos.ne').mp hdiv1)
      · intro hℓ
        subst hℓ
        rw [div_self hK0_pos.ne']
        ring
  have hsym : ∀ d : ℝ,
      sech4InitProfile γ_rim γ_waist r₀ ℓ₀ (ℓ₀ - d) =
        sech4InitProfile γ_rim γ_waist r₀ ℓ₀ (ℓ₀ + d) := by
    intro d
    unfold sech4InitProfile
    have harg : (ℓ₀ - d - ℓ₀) / r₀ = -((ℓ₀ + d - ℓ₀) / r₀) := by ring
    rw [harg, Real.cosh_neg]
  have hdec : ∀ ℓ₁ ℓ₂ : ℝ, |ℓ₁ - ℓ₀| < |ℓ₂ - ℓ₀| →
      sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ₂ < sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ₁ := by
    intro ℓ₁ ℓ₂ hlt
    have hK0_pos : 0 < |catenoidCurvature r₀ ℓ₀ ℓ₀| := by
      rw [hcurv_0]; exact div_pos one_pos (sq_pos_of_pos hr₀)
    obtain ⟨_, _, _, _, _, _, _, _, _, hK_decay, _⟩ :=
      catenoid_minimal_surface_exact_geometry hr₀ ℓ₀ ℓ₁
    have hdecay := hK_decay ℓ₁ ℓ₂ hlt
    have hr1 := hratio ℓ₁
    have hr2 := hratio ℓ₂
    have hdiv_lt : |catenoidCurvature r₀ ℓ₀ ℓ₂| / |catenoidCurvature r₀ ℓ₀ ℓ₀| <
        |catenoidCurvature r₀ ℓ₀ ℓ₁| / |catenoidCurvature r₀ ℓ₀ ℓ₀| :=
      div_lt_div_of_pos_right hdecay hK0_pos
    rw [← hr1, ← hr2] at hdiv_lt
    have hsub_lt := (div_lt_div_iff_of_pos_right hgap).mp hdiv_lt
    linarith
  exact ⟨hpeak0, hbounds, hsym, hdec, hratio⟩

/-- **Theorem 4b — Catenoid `sech⁴` Initialization ↔ Finite-Window Ensemble Bridge:**
For any finite depth window `Set.Icc (ℓ₀ - a) (ℓ₀ + a)` (`0 ≤ a`) on which a unit-sphere ensemble
family `zf : ℝ → Fin N → Fin D → ℝ` (`0 < N`) realizes the squared-radius catenoid profile
`participationRatio (zf ℓ) = (catenoidRadius r₀ ℓ₀ ℓ)²` (`0 < r₀`, `γ_rim < γ_waist`):
1. the two-sided finite-width feasibility bounds `1 ≤ r₀²` and `r₀² * cosh²(a / r₀) ≤ D` hold;
2. at every depth `ℓ ∈ Set.Icc (ℓ₀ - a) (ℓ₀ + a)`,
   `sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ = γ_rim + (γ_waist - γ_rim) * r₀⁴ / PR(zf ℓ)²`;
3. both rims `ℓ₀ ± a` attain the exact global minimum of `sech4InitProfile` on the window
   `Set.Icc (ℓ₀ - a) (ℓ₀ + a)`, strictly below `γ_waist` whenever `0 < a`. -/
theorem catenoid_sech4_window_profile_bridge
    {N D : ℕ} (hN : 0 < N) (zf : ℝ → Fin N → Fin D → ℝ)
    (hunit : ∀ ℓ i, ZeroNNFrontier.normSq (zf ℓ i) = 1)
    {γ_rim γ_waist r₀ : ℝ} (hr₀ : 0 < r₀) (hγ : γ_rim < γ_waist)
    (ℓ₀ a : ℝ) (ha : 0 ≤ a)
    (hmatch : ∀ ℓ ∈ Set.Icc (ℓ₀ - a) (ℓ₀ + a),
      participationRatio (zf ℓ) = (catenoidRadius r₀ ℓ₀ ℓ) ^ 2) :
    (1 : ℝ) ≤ r₀ ^ 2 ∧
    r₀ ^ 2 * (Real.cosh (a / r₀)) ^ 2 ≤ (D : ℝ) ∧
    (∀ ℓ ∈ Set.Icc (ℓ₀ - a) (ℓ₀ + a),
      sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ =
        γ_rim + (γ_waist - γ_rim) * r₀ ^ 4 / (participationRatio (zf ℓ)) ^ 2) ∧
    (∀ ℓ ∈ Set.Icc (ℓ₀ - a) (ℓ₀ + a),
      sech4InitProfile γ_rim γ_waist r₀ ℓ₀ (ℓ₀ + a) ≤ sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ) ∧
    sech4InitProfile γ_rim γ_waist r₀ ℓ₀ (ℓ₀ - a) =
      sech4InitProfile γ_rim γ_waist r₀ ℓ₀ (ℓ₀ + a) ∧
    (0 < a → sech4InitProfile γ_rim γ_waist r₀ ℓ₀ (ℓ₀ + a) < γ_waist) := by
  obtain ⟨h1_le, hrim_le, _⟩ := catenoid_nematic_profile_window hN zf hunit hr₀ ℓ₀ a ha hmatch
  obtain ⟨hpeak, _, hsym, hdec, _⟩ := catenoid_sech4_init_profile hr₀ hγ ℓ₀
  have hform : ∀ ℓ ∈ Set.Icc (ℓ₀ - a) (ℓ₀ + a),
      sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ =
        γ_rim + (γ_waist - γ_rim) * r₀ ^ 4 / (participationRatio (zf ℓ)) ^ 2 := by
    intro ℓ hmem
    unfold sech4InitProfile
    rw [hmatch ℓ hmem]
    unfold catenoidRadius
    have hc_pos : 0 < Real.cosh ((ℓ - ℓ₀) / r₀) := lt_of_lt_of_le one_pos (Real.one_le_cosh _)
    field_simp [hr₀.ne', hc_pos.ne']
  have hwin_min : ∀ ℓ ∈ Set.Icc (ℓ₀ - a) (ℓ₀ + a),
      sech4InitProfile γ_rim γ_waist r₀ ℓ₀ (ℓ₀ + a) ≤ sech4InitProfile γ_rim γ_waist r₀ ℓ₀ ℓ := by
    intro ℓ hmem
    have habs : |ℓ - ℓ₀| ≤ a := abs_le.mpr ⟨by linarith [hmem.1], by linarith [hmem.2]⟩
    rcases lt_or_eq_of_le habs with hlt | heq
    · have hlt' : |ℓ - ℓ₀| < |(ℓ₀ + a) - ℓ₀| := by
        simpa [add_sub_cancel_left, abs_of_nonneg ha] using hlt
      exact le_of_lt (hdec ℓ (ℓ₀ + a) hlt')
    · rcases eq_or_eq_neg_of_abs_eq heq with hpos | hneg
      · have hℓ : ℓ = ℓ₀ + a := by linarith
        rw [hℓ]
      · have hℓ : ℓ = ℓ₀ - a := by linarith
        rw [hℓ, hsym a]
  have hrim_strict : 0 < a → sech4InitProfile γ_rim γ_waist r₀ ℓ₀ (ℓ₀ + a) < γ_waist := by
    intro ha_pos
    have hlt := hdec ℓ₀ (ℓ₀ + a) (by
      simp only [sub_self, abs_zero, add_sub_cancel_left, abs_of_pos ha_pos]
      exact ha_pos)
    rw [hpeak] at hlt
    exact hlt
  exact ⟨h1_le, hrim_le, hform, hwin_min, hsym a, hrim_strict⟩

end CatenoidSech4Init

/-! ## 5. Family 5 — Complete Non-Vacuity Witness (`.rooted`) -/

section NonVacuityWitness

/-- Explicit unit prelude anchor `e₀ = (1, 0) ∈ EuclideanSpace ℝ (Fin 2)` for the Module 13 witness. -/
noncomputable def witnessE0 : EuclideanSpace ℝ (Fin 2) :=
  (WithLp.equiv 2 (Fin 2 → ℝ)).symm ![1, 0]

/-- Explicit coordinate-swap isometry `(x₀, x₁) ↦ (x₁, x₀)` on `EuclideanSpace ℝ (Fin 2)` (pinned
nontrivial middle map for the Module 13 Banach contraction witness). -/
noncomputable def witnessSwap : EuclideanSpace ℝ (Fin 2) → EuclideanSpace ℝ (Fin 2) :=
  fun x => (WithLp.equiv 2 (Fin 2 → ℝ)).symm ![x 1, x 0]

/-- **Module 13 Comprehensive Non-Vacuity Witness (`.rooted` on `SpineSU2` & `BridgeLohe.loheRHS`):**
Simultaneously witnesses EVERY theorem family in Module 13 (1a, 2a, 2b, 2c, 2d, 3a, 3b, 4a, 4b)
with concrete, pinned, nontrivial instances:
1. **Family 1 (`1a`):** `D = 4, k = 2` orthonormal waist frame `Q` has `Qᵀ Q = 1`, non-surjective
   decoder `Q`, non-injective encoder `Qᵀ`, and 2-point coordinate ensemble achieving `PR = 2 < 4`;
2. **Family 2a (`shellProj` sharpness at `r = 2`):** for `r = 2`, `e = witnessE0`, exact antipodal
   equality `‖shellProj 1 (2•e₀) - shellProj 1 (-2•e₀)‖ = (1 / 2) * ‖2•e₀ - (-2•e₀)‖ = 2`
   (exercising the nontrivial `1 / r = 1 / 2` scaling factor);
3. **Family 2b & 2c (pinned `witnessSwap` contraction & pointwise gate continuity):**
   `‖witnessE0‖ = 1`, `witnessSwap` maps `cap := sphericalCap witnessE0 (1 / 2)` into the closed
   unit ball, is `1`-Lipschitz on `cap`, satisfies `1/4 * 1 < 1 - 2 * (1/4)` and `ContinuousOn` in
   `lam ∈ [0, 1/2)`, and yields a **unique** fixed point `x_star ∈ cap` with `x_star ≠ witnessE0`,
   strictly interior cosine `1 / 2 < ⟪x_star, witnessE0⟫`, and explicit `(1 / 2)^S` geometric
   convergence rate;
4. **Family 2d (nontrivial `m = 2` `SU(2)` loop invariance & non-uniform energy contrast):**
   on `m = 2` with `K₂ i j = if i ≠ j then 1 else 0` and `s₂ _ = ⟨1, 1⟩`, 2-pass `SU(2)` steps
   `su2StepI`, `su2StepJ` are strictly order-sensitive (`frame₁₂ ≠ frame₂₁`), site-uniform steps
   keep `SpineSU2.su2Energy K₂ = -4` for all `S : ℕ`, AND a single non-uniform step (`su2StepI`
   at site 0, `1` at site 1) shifts `SpineSU2.su2Energy K₂` from `-4` to `0` (`0 ≠ -4`), showing
   the site-uniformity hypothesis is genuinely binding;
5. **Family 3a & 3b:** nonnegative-Gram unit-quaternion pair `q₀ = 1`, `q₁ = (1 + qI) / √2` has
   `‖F_nem(z, 0)‖² = 1/16`, strict first-order crowding derivatives `+1/16` (`c_nem = 0`), `0`
   (`c_nem = 2`, zero perturbation `v_comb = 0`), and `-1/16` (`c_nem = 4`), with
   `SpineSU2.su2Flow = toMatrixℂ v_attr`; and `(α, γ, D) = (1, 2, 2)` realizes the open
   liquid-crystal band `1 < √(2 / 1) < 2`;
6. **Family 4a & 4b:** `catenoid_window_nonvacuity_witness 5` (`D = N = 2`, `a = Real.arsinh 1`)
   bridged through `catenoid_sech4_window_profile_bridge` gives `γ_init(ℓ) = 1/20 + (19/20) / PR(zf ℓ)²`
   across `[5 - arsinh 1, 5 + arsinh 1]`, peaking at `1` (`ℓ = 5`) with global window minimum
   `23 / 80` attained at both rims `5 ± arsinh 1`. -/
theorem module13_nonvacuity_witness :
    -- 1. Family 1 (`1a`, `D = 4, k = 2`, with `PR = 2 < 4`)
    (∃ (Q : Matrix (Fin 4) (Fin 2) ℝ) (z_w : Fin 2 → Fin 4 → ℝ),
      Qᵀ * Q = 1 ∧
      ¬ Function.Surjective (Matrix.mulVecLin Q) ∧
      ¬ Function.Injective (Matrix.mulVecLin Qᵀ) ∧
      (∀ i, ZeroNNFrontier.normSq (z_w i) = 1) ∧
      participationRatio z_w = 2 ∧
      participationRatio z_w < (4 : ℝ)) ∧
    -- 2. Family 2a (`shellProj` sharpness at `r = 2`, `witnessE0`: `2 = (1/2) * 4`)
    (‖shellProj 1 ((2 : ℝ) • witnessE0) - shellProj 1 ((-2 : ℝ) • witnessE0)‖ =
        (1 / (2 : ℝ)) * ‖(2 : ℝ) • witnessE0 - (-2 : ℝ) • witnessE0‖ ∧
      ‖shellProj 1 ((2 : ℝ) • witnessE0) - shellProj 1 ((-2 : ℝ) • witnessE0)‖ = 2) ∧
    -- 3. Family 2b & 2c (pinned `witnessSwap`, exported hypotheses, continuity, `∃!`, interior cap, rate)
    (‖witnessE0‖ = 1 ∧
      (∀ x ∈ sphericalCap witnessE0 (1 / 2), ‖witnessSwap x‖ ≤ 1) ∧
      (∀ x ∈ sphericalCap witnessE0 (1 / 2), ∀ y ∈ sphericalCap witnessE0 (1 / 2),
        ‖witnessSwap x - witnessSwap y‖ ≤ 1 * ‖x - y‖) ∧
      ((1 / 4 : ℝ) * 1 < 1 - 2 * (1 / 4)) ∧
      ContinuousOn (fun lam : ℝ => preludeLoopStep witnessE0 lam witnessSwap witnessE0)
        (Set.Ico 0 (1 / 2)) ∧
      (∃! x_star : EuclideanSpace ℝ (Fin 2),
        x_star ∈ sphericalCap witnessE0 (1 / 2) ∧
        preludeLoopStep witnessE0 (1 / 4) witnessSwap x_star = x_star) ∧
      (∃ x_star : EuclideanSpace ℝ (Fin 2),
        x_star ∈ sphericalCap witnessE0 (1 / 2) ∧
        preludeLoopStep witnessE0 (1 / 4) witnessSwap x_star = x_star ∧
        x_star ≠ witnessE0 ∧
        (1 / 2 : ℝ) < inner ℝ x_star witnessE0 ∧
        ∀ S : ℕ, ‖(preludeLoopStep witnessE0 (1 / 4) witnessSwap)^[S] witnessE0 - x_star‖ ≤
          ((1 : ℝ) / 2) ^ S * ‖witnessE0 - x_star‖)) ∧
    -- 4. Family 2d (nontrivial `m = 2`: order non-invariance, uniform-step `-4` invariance, non-uniform break `0 ≠ -4`)
    (∃ (K₂ : Coupling (Fin 2)) (s₂ : SpineSU2.SU2State 2),
      (su2LoopState s₂ (fun S _ => if S = 0 then su2StepI else su2StepJ) 2 0).frame ≠
        (su2LoopState s₂ (fun S _ => if S = 0 then su2StepJ else su2StepI) 2 0).frame ∧
      SpineSU2.su2Energy K₂ s₂ = -4 ∧
      (∀ S : ℕ,
        SpineSU2.su2Energy K₂ (su2LoopState s₂ (fun n _ => if n = 0 then su2StepI else su2StepJ) S) = -4) ∧
      SpineSU2.su2Energy K₂ (su2LoopState s₂ (fun _ i => if i = 0 then su2StepI else 1) 1) = 0 ∧
      SpineSU2.su2Energy K₂ (su2LoopState s₂ (fun _ i => if i = 0 then su2StepI else 1) 1) ≠
        SpineSU2.su2Energy K₂ s₂) ∧
    -- 5. Family 3a & 3b (nonnegative-Gram single-site threshold + `α=1, γ=2, D=2` liquid-crystal band)
    ((∃ (q : Fin 2 → ℍ) (hq : ∀ i, ‖q i‖ = 1) (hnn : ∀ i j, 0 ≤ inner ℝ (q i) (q j)),
      let z := fun i => quatToR4 (q i);
      ZeroNNFrontier.normSq (nematicTangentialForce z 0) = 1 / 16 ∧
      HasDerivAt (fun ε : ℝ => nematicCrowdingEnergy
          (Function.update z 0 (z 0 + ε • quatToR4 ((1 : ℝ) • ((-2 : ℝ) • loheRHS (q 0) (quatNematicField q 0)) +
            (0 : ℝ) • loheRHS (q 0) (quatNematicField q 0))))) (1 / 16) 0 ∧
      HasDerivAt (fun ε : ℝ => nematicCrowdingEnergy
          (Function.update z 0 (z 0 + ε • quatToR4 ((1 : ℝ) • ((-2 : ℝ) • loheRHS (q 0) (quatNematicField q 0)) +
            (2 : ℝ) • loheRHS (q 0) (quatNematicField q 0))))) 0 0 ∧
      HasDerivAt (fun ε : ℝ => nematicCrowdingEnergy
          (Function.update z 0 (z 0 + ε • quatToR4 ((1 : ℝ) • ((-2 : ℝ) • loheRHS (q 0) (quatNematicField q 0)) +
            (4 : ℝ) • loheRHS (q 0) (quatNematicField q 0))))) (-(1 / 16)) 0 ∧
      SpineSU2.su2Flow (quatGramCouplingNN q hnn) (SpineSU2.ofQuat q hq (fun _ => 1)) 0 =
        Quaternion.toMatrixℂ ((-2 : ℝ) • loheRHS (q 0) (quatNematicField q 0))) ∧
      (1 < Real.sqrt ((2 : ℝ) / 1) ∧ Real.sqrt ((2 : ℝ) / 1) < 2)) ∧
    -- 6. Family 4a & 4b (`catenoid_window_nonvacuity_witness 5` bridged with `sech4InitProfile`)
    (∃ zf : ℝ → Fin 2 → Fin 2 → ℝ,
      (∀ ℓ i, ZeroNNFrontier.normSq (zf ℓ i) = 1) ∧
      (∀ ℓ ∈ Set.Icc (5 - Real.arsinh 1) (5 + Real.arsinh 1),
        sech4InitProfile (1 / 20) 1 1 5 ℓ =
          1 / 20 + (1 - 1 / 20) * (1 : ℝ) ^ 4 / (participationRatio (zf ℓ)) ^ 2) ∧
      sech4InitProfile (1 / 20) 1 1 5 5 = 1 ∧
      sech4InitProfile (1 / 20) 1 1 5 (5 + Real.arsinh 1) = 23 / 80 ∧
      sech4InitProfile (1 / 20) 1 1 5 (5 - Real.arsinh 1) = 23 / 80 ∧
      (∀ ℓ ∈ Set.Icc (5 - Real.arsinh 1) (5 + Real.arsinh 1),
        (23 / 80 : ℝ) ≤ sech4InitProfile (1 / 20) 1 1 5 ℓ)) := by
  -- 1. Family 1 (`D = 4, k = 2`, `PR = 2 < 4`)
  let Q : Matrix (Fin 4) (Fin 2) ℝ := fun d j => if d.val = j.val then 1 else 0
  have hQ : Qᵀ * Q = 1 := by
    ext a b
    fin_cases a <;> fin_cases b <;> simp [Q, Matrix.mul_apply, Fin.sum_univ_four]
  obtain ⟨hQ_ns, hQt_ni, _, hQ_pr⟩ :=
    rim_vs_waist_operator_asymmetry (N := 2) (by norm_num) (by norm_num : 2 < 4) Q hQ
  let c_w : Fin 2 → Fin 2 → ℝ := ![![1, 0], ![0, 1]]
  let z_w : Fin 2 → Fin 4 → ℝ := fun i => Q.mulVec (c_w i)
  have hzw_unit : ∀ i : Fin 2, ZeroNNFrontier.normSq (z_w i) = 1 := by
    intro i
    fin_cases i <;>
      simp [z_w, c_w, Q, Matrix.mulVec, dotProduct, ZeroNNFrontier.normSq, ZeroNNFrontier.dot,
        Fin.sum_univ_two, Fin.sum_univ_four]
  have hzw_cov : nematicCov z_w =
      Matrix.of ![![1 / 2, 0, 0, 0], ![0, 1 / 2, 0, 0], ![0, 0, 0, 0], ![0, 0, 0, 0]] := by
    ext a b
    fin_cases a <;> fin_cases b <;>
      simp [nematicCov, z_w, c_w, Q, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  have hzw_pr : participationRatio z_w = 2 := by
    unfold participationRatio ZeroNNFrontier.frobSq
    rw [hzw_cov]
    simp [Fin.sum_univ_four]
    norm_num
  have hzw_lt4 : participationRatio z_w < (4 : ℝ) :=
    (hQ_pr z_w c_w hzw_unit (fun _ => rfl)).2
  -- 2 & 3. Family 2a (`r = 2`), 2b, 2c on `EuclideanSpace ℝ (Fin 2)` with pinned `witnessE0`, `witnessSwap`
  have hx_pre_norm : ‖witnessE0‖ = 1 := by
    have hsq : ‖witnessE0‖ ^ 2 = 1 := by
      rw [EuclideanSpace.norm_sq_eq]
      simp [witnessE0, Fin.sum_univ_two]
    nlinarith [norm_nonneg witnessE0]
  have h2a_sharp :
      ‖shellProj 1 ((2 : ℝ) • witnessE0) - shellProj 1 ((-2 : ℝ) • witnessE0)‖ =
          (1 / (2 : ℝ)) * ‖(2 : ℝ) • witnessE0 - (-2 : ℝ) • witnessE0‖ ∧
      ‖shellProj 1 ((2 : ℝ) • witnessE0) - shellProj 1 ((-2 : ℝ) • witnessE0)‖ = 2 := by
    obtain ⟨_, _, hanti⟩ :=
      shellProj_unit_lipschitz_outside_ball (E := EuclideanSpace ℝ (Fin 2)) (by norm_num : (0 : ℝ) < 2)
    obtain ⟨_, _, heq, h2⟩ := hanti witnessE0 hx_pre_norm
    exact ⟨heq, h2⟩
  have hM_norm : ∀ x : EuclideanSpace ℝ (Fin 2), ‖witnessSwap x‖ = ‖x‖ := by
    intro x
    have hsq : ‖witnessSwap x‖ ^ 2 = ‖x‖ ^ 2 := by
      rw [EuclideanSpace.norm_sq_eq, EuclideanSpace.norm_sq_eq]
      simp [witnessSwap, Fin.sum_univ_two]
      ring
    nlinarith [norm_nonneg (witnessSwap x), norm_nonneg x]
  have hM_sub : ∀ x y : EuclideanSpace ℝ (Fin 2), witnessSwap x - witnessSwap y = witnessSwap (x - y) := by
    intro x y
    ext i
    fin_cases i <;> simp [witnessSwap]
  have hhalf : (1 : ℝ) - 2 * (1 / 4 : ℝ) = 1 / 2 := by norm_num
  have hrho : (1 / 4 : ℝ) * 1 / (1 - 2 * (1 / 4 : ℝ)) = 1 / 2 := by norm_num
  have hM_ball_half : ∀ x ∈ sphericalCap witnessE0 (1 / 2), ‖witnessSwap x‖ ≤ 1 := by
    intro x hx
    rw [hM_norm x, hx.1]
  have hM_lip_half : ∀ x ∈ sphericalCap witnessE0 (1 / 2),
      ∀ y ∈ sphericalCap witnessE0 (1 / 2), ‖witnessSwap x - witnessSwap y‖ ≤ 1 * ‖x - y‖ := by
    intro x _ y _
    rw [hM_sub, hM_norm, one_mul]
  have hM_ball : ∀ x ∈ sphericalCap witnessE0 (1 - 2 * (1 / 4 : ℝ)), ‖witnessSwap x‖ ≤ 1 := by
    rw [hhalf]
    exact hM_ball_half
  have hM_lip : ∀ x ∈ sphericalCap witnessE0 (1 - 2 * (1 / 4 : ℝ)),
      ∀ y ∈ sphericalCap witnessE0 (1 - 2 * (1 / 4 : ℝ)),
        ‖witnessSwap x - witnessSwap y‖ ≤ 1 * ‖x - y‖ := by
    rw [hhalf]
    exact hM_lip_half
  have hcontr_cond : (1 / 4 : ℝ) * 1 < 1 - 2 * (1 / 4) := by norm_num
  obtain ⟨_, _, h2b_cont, h2b_cap⟩ :=
    prelude_anchored_zero_gate_and_cap_confinement witnessE0 hx_pre_norm witnessSwap
  obtain ⟨_, hx_in_quarter, h2b_step_quarter, _⟩ :=
    h2b_cap (lam := 1 / 4) (by norm_num) (by norm_num)
  have hcont_e0 : ContinuousOn (fun lam : ℝ => preludeLoopStep witnessE0 lam witnessSwap witnessE0)
      (Set.Ico 0 (1 / 2)) :=
    h2b_cont witnessE0 (by rw [hM_norm, hx_pre_norm])
  obtain ⟨_, _, hxs_uniq_raw, hbanach_conv⟩ :=
    prelude_anchored_banach_contraction witnessE0 hx_pre_norm
      (lam := 1 / 4) (L := 1) (by norm_num) (by norm_num) hcontr_cond witnessSwap hM_ball hM_lip
  have hxs_uniq : ∃! x_star : EuclideanSpace ℝ (Fin 2),
      x_star ∈ sphericalCap witnessE0 (1 / 2) ∧
      preludeLoopStep witnessE0 (1 / 4) witnessSwap x_star = x_star := by
    rw [← hhalf]
    exact hxs_uniq_raw
  obtain ⟨x_star, ⟨hxs_mem, hxs_fp⟩, _⟩ := hxs_uniq_raw
  have hxs_mem' : x_star ∈ sphericalCap witnessE0 (1 / 2) := by rwa [hhalf] at hxs_mem
  have hxs_ne : x_star ≠ witnessE0 := by
    intro heq
    rw [heq] at hxs_fp
    have h1 : (preludeLoopStep witnessE0 (1 / 4) witnessSwap witnessE0) 1 = witnessE0 1 :=
      congrArg (fun v : EuclideanSpace ℝ (Fin 2) => v 1) hxs_fp
    obtain ⟨hmix_ge, _, _⟩ := h2b_step_quarter witnessE0 (by rw [hM_norm, hx_pre_norm])
    have hmix_pos : 0 < ‖preludeMix witnessE0 (1 / 4) (witnessSwap witnessE0)‖ := by linarith
    have hcoord1 : (preludeLoopStep witnessE0 (1 / 4) witnessSwap witnessE0) 1 =
        (1 / ‖preludeMix witnessE0 (1 / 4) (witnessSwap witnessE0)‖) * (1 / 4) := by
      unfold preludeLoopStep shellProj preludeMix
      simp [witnessE0, witnessSwap]
    have hxpre1 : witnessE0 1 = 0 := by simp [witnessE0]
    rw [hcoord1, hxpre1] at h1
    have hpos_lhs : 0 < (1 / ‖preludeMix witnessE0 (1 / 4) (witnessSwap witnessE0)‖) * (1 / 4 : ℝ) := by
      positivity
    linarith
  have hxs_interior : (1 / 2 : ℝ) < inner ℝ x_star witnessE0 := by
    have hin_coord : inner ℝ x_star witnessE0 = x_star 0 := by
      rw [EuclideanSpace.inner_eq_star_dotProduct]
      simp [witnessE0, dotProduct, Fin.sum_univ_two]
    have hx0_ge : (1 / 2 : ℝ) ≤ x_star 0 := by
      rw [← hin_coord]
      exact hxs_mem'.2
    obtain ⟨hmix_ge, hr_le1, _⟩ := h2b_step_quarter x_star (hM_ball x_star hxs_mem)
    set r_m : ℝ := ‖preludeMix witnessE0 (1 / 4) (witnessSwap x_star)‖
    have hr_pos : 0 < r_m := by linarith
    have hc1 : x_star 1 = (1 / r_m) * ((1 / 4 : ℝ) * x_star 0) := by
      have h := congrArg (fun v : EuclideanSpace ℝ (Fin 2) => v 1) hxs_fp.symm
      simpa [preludeLoopStep, shellProj, preludeMix, witnessE0, witnessSwap, r_m] using h
    have hx1_pos : 0 < x_star 1 := by
      rw [hc1]
      have hpos0 : (0 : ℝ) < x_star 0 := by linarith
      exact mul_pos (div_pos one_pos hr_pos) (mul_pos (by norm_num) hpos0)
    have hc0 : x_star 0 = (1 / r_m) * ((3 / 4 : ℝ) + (1 / 4 : ℝ) * x_star 1) := by
      have h := congrArg (fun v : EuclideanSpace ℝ (Fin 2) => v 0) hxs_fp.symm
      have hsim : (preludeLoopStep witnessE0 (1 / 4) witnessSwap x_star) 0 =
          (1 / r_m) * ((1 - (1 / 4 : ℝ)) * 1 + (1 / 4 : ℝ) * x_star 1) := by
        change ((1 / r_m) • preludeMix witnessE0 (1 / 4) (witnessSwap x_star)) 0 = _
        simp [preludeMix, witnessE0, witnessSwap]
        ring
      rw [hsim] at h
      linarith
    have hdiv_ge1 : (1 : ℝ) ≤ 1 / r_m := (one_le_div hr_pos).mpr hr_le1
    rw [hin_coord, hc0]
    nlinarith
  have hrate : ∀ S : ℕ, ‖(preludeLoopStep witnessE0 (1 / 4) witnessSwap)^[S] witnessE0 - x_star‖ ≤
      ((1 : ℝ) / 2) ^ S * ‖witnessE0 - x_star‖ := by
    obtain ⟨_, hr, _⟩ := hbanach_conv x_star hxs_mem hxs_fp witnessE0 hx_in_quarter
    rw [hrho] at hr
    exact hr
  -- 4. Family 2d (nontrivial `m = 2`: order non-invariance, uniform-step `-4` invariance, non-uniform break `0 ≠ -4`)
  have h2d_witness : ∃ (K₂ : Coupling (Fin 2)) (s₂ : SpineSU2.SU2State 2),
      (su2LoopState s₂ (fun S _ => if S = 0 then su2StepI else su2StepJ) 2 0).frame ≠
        (su2LoopState s₂ (fun S _ => if S = 0 then su2StepJ else su2StepI) 2 0).frame ∧
      SpineSU2.su2Energy K₂ s₂ = -4 ∧
      (∀ S : ℕ,
        SpineSU2.su2Energy K₂ (su2LoopState s₂ (fun n _ => if n = 0 then su2StepI else su2StepJ) S) = -4) ∧
      SpineSU2.su2Energy K₂ (su2LoopState s₂ (fun _ i => if i = 0 then su2StepI else 1) 1) = 0 ∧
      SpineSU2.su2Energy K₂ (su2LoopState s₂ (fun _ i => if i = 0 then su2StepI else 1) 1) ≠
        SpineSU2.su2Energy K₂ s₂ := by
    let K₂ : Coupling (Fin 2) := fun i j => if i ≠ j then 1 else 0
    let s₂ : SpineSU2.SU2State 2 := fun _ => ⟨1, 1⟩
    obtain ⟨_, hunif, _, hord⟩ :=
      su2_fiber_loop_global_invariance_and_order_sensitivity K₂ s₂
        (fun n _ => if n = 0 then su2StepI else su2StepJ)
    have hE_base : SpineSU2.su2Energy K₂ s₂ = -4 := by
      unfold SpineSU2.su2Energy Spine.Kr
      simp [K₂, s₂, SpineSU2.SU2Oscillator.U, Fin.sum_univ_two, Matrix.trace]
      norm_num
    have hE_unif : ∀ S : ℕ,
        SpineSU2.su2Energy K₂ (su2LoopState s₂ (fun n _ => if n = 0 then su2StepI else su2StepJ) S) = -4 := by
      intro S
      obtain ⟨hsu2_eq, _⟩ := hunif (fun _ _ _ => rfl) S
      rw [hsu2_eq, hE_base]
    have hE_nonunif :
        SpineSU2.su2Energy K₂ (su2LoopState s₂ (fun _ i => if i = 0 then su2StepI else 1) 1) = 0 := by
      unfold SpineSU2.su2Energy Spine.Kr
      simp [K₂, s₂, su2LoopState, su2StepI, SpineSU2.SU2Oscillator.U, Quaternion.toMatrixℂ,
        Fin.sum_univ_two, Matrix.trace, Matrix.mul_apply, Matrix.conjTranspose_apply]
    refine ⟨K₂, s₂, hord 0, hE_base, hE_unif, hE_nonunif, ?_⟩
    rw [hE_nonunif, hE_base]
    norm_num
  -- 5. Family 3a & 3b
  let s2 : ℝ := Real.sqrt 2
  have hs2_sq : s2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hs2_pos : 0 < s2 := Real.sqrt_pos.mpr (by norm_num)
  let q : Fin 2 → ℍ := ![⟨1, 0, 0, 0⟩, ⟨1 / s2, 1 / s2, 0, 0⟩]
  have hq_in : ∀ i : Fin 2, inner ℝ (q i) (q i) = 1 := by
    intro i
    rw [inner_quat_eq_dot_quatToR4]
    fin_cases i
    · simp [q, quatToR4, ZeroNNFrontier.dot, Fin.sum_univ_four]
    · simp only [q, quatToR4, ZeroNNFrontier.dot, Fin.sum_univ_four,
        Matrix.cons_val_one, Matrix.cons_val_zero]
      change 1 / s2 * (1 / s2) + 1 / s2 * (1 / s2) + 0 * 0 + 0 * 0 = 1
      field_simp [hs2_pos.ne']
      linarith [hs2_sq]
  have hq : ∀ i : Fin 2, ‖q i‖ = 1 := by
    intro i
    have h1 : ‖q i‖ ^ 2 = 1 := by rw [← real_inner_self_eq_norm_sq, hq_in i]
    nlinarith [norm_nonneg (q i)]
  have hnn : ∀ i j : Fin 2, 0 ≤ inner ℝ (q i) (q j) := by
    intro i j
    rw [inner_quat_eq_dot_quatToR4]
    fin_cases i <;> fin_cases j <;>
      simp [q, quatToR4, ZeroNNFrontier.dot, Fin.sum_univ_four] <;> positivity
  let z : Fin 2 → Fin 4 → ℝ := fun i => quatToR4 (q i)
  have hF0 : nematicTangentialForce z 0 = ![0, -(1 / 4 : ℝ), 0, 0] := by
    ext d
    have hCz0 : (nematicCov z).mulVec (z 0) = ![3 / 4, 1 / 4, 0, 0] := by
      ext a
      fin_cases a <;>
        simp [nematicCov, z, q, quatToR4, Matrix.mulVec, dotProduct, Fin.sum_univ_two,
          Fin.sum_univ_four] <;>
        field_simp [hs2_pos.ne'] <;>
        nlinarith [hs2_sq]
    have hdot0 : ZeroNNFrontier.dot ((nematicCov z).mulVec (z 0)) (z 0) = 3 / 4 := by
      rw [hCz0]
      simp [z, q, quatToR4, ZeroNNFrontier.dot, Fin.sum_univ_four]
    unfold nematicTangentialForce ZeroNNFrontier.tangProj
    rw [hdot0, hCz0]
    fin_cases d <;> simp [z, q, quatToR4]
  have hF0_norm : ZeroNNFrontier.normSq (nematicTangentialForce z 0) = 1 / 16 := by
    rw [hF0]
    simp [ZeroNNFrontier.normSq, ZeroNNFrontier.dot, Fin.sum_univ_four]
    norm_num
  obtain ⟨_, hflow_all, hd0_raw, _, _⟩ :=
    quenched_gram_single_site_crowding_threshold (by norm_num : 0 < 2) q hq 0 1 0
  obtain ⟨_, _, hd2_raw, _, _⟩ :=
    quenched_gram_single_site_crowding_threshold (by norm_num : 0 < 2) q hq 0 1 2
  obtain ⟨_, _, hd4_raw, _, _⟩ :=
    quenched_gram_single_site_crowding_threshold (by norm_num : 0 < 2) q hq 0 1 4
  have hd0 : HasDerivAt (fun ε : ℝ => nematicCrowdingEnergy
      (Function.update z 0 (z 0 + ε • quatToR4 ((1 : ℝ) • ((-2 : ℝ) • loheRHS (q 0) (quatNematicField q 0)) +
        (0 : ℝ) • loheRHS (q 0) (quatNematicField q 0))))) (1 / 16) 0 := by
    rw [hF0_norm] at hd0_raw
    convert hd0_raw using 1
    norm_num
  have hd2 : HasDerivAt (fun ε : ℝ => nematicCrowdingEnergy
      (Function.update z 0 (z 0 + ε • quatToR4 ((1 : ℝ) • ((-2 : ℝ) • loheRHS (q 0) (quatNematicField q 0)) +
        (2 : ℝ) • loheRHS (q 0) (quatNematicField q 0))))) 0 0 := by
    convert hd2_raw using 1
    norm_num
  have hd4 : HasDerivAt (fun ε : ℝ => nematicCrowdingEnergy
      (Function.update z 0 (z 0 + ε • quatToR4 ((1 : ℝ) • ((-2 : ℝ) • loheRHS (q 0) (quatNematicField q 0)) +
        (4 : ℝ) • loheRHS (q 0) (quatNematicField q 0))))) (-(1 / 16)) 0 := by
    rw [hF0_norm] at hd4_raw
    convert hd4_raw using 1
    norm_num
  have hflow0 := hflow_all hnn
  have h3b_band : 1 < Real.sqrt ((2 : ℝ) / 1) ∧ Real.sqrt ((2 : ℝ) / 1) < 2 := by
    obtain ⟨_, _, _, _, hband_iff⟩ :=
      variational_liquid_crystal_band_iff (α := 1) (γ := 2) (D := 2)
        one_pos (by norm_num) (by norm_num)
    exact hband_iff.mpr (by norm_num)
  -- 6. Family 4a & 4b (`catenoid_window_nonvacuity_witness 5` bridged with `catenoid_sech4_window_profile_bridge`)
  obtain ⟨zf, ha_pos, _, hzf_unit, hzf_match, _⟩ := catenoid_window_nonvacuity_witness 5
  obtain ⟨_, _, h4b_form, h4b_min, h4b_rim_sym, _⟩ :=
    catenoid_sech4_window_profile_bridge (by norm_num : 0 < 2) zf hzf_unit
      one_pos (by norm_num : (1 / 20 : ℝ) < 1) 5 (Real.arsinh 1) ha_pos.le hzf_match
  obtain ⟨hsech5, _, _, _, _⟩ :=
    catenoid_sech4_init_profile one_pos (by norm_num : (1 / 20 : ℝ) < 1) 5
  have hsech_rim_plus : sech4InitProfile (1 / 20) 1 1 5 (5 + Real.arsinh 1) = 23 / 80 := by
    unfold sech4InitProfile
    have harg : (5 + Real.arsinh 1 - 5) / 1 = Real.arsinh 1 := by ring
    rw [harg, Real.cosh_arsinh]
    have hsq2 : (Real.sqrt (1 + 1 ^ 2)) ^ 2 = 2 := by
      have h12 : (1 : ℝ) + 1 ^ 2 = 2 := by norm_num
      rw [h12, Real.sq_sqrt (by norm_num)]
    have hpow4 : (Real.sqrt (1 + 1 ^ 2)) ^ 4 = 4 := by
      calc (Real.sqrt (1 + 1 ^ 2)) ^ 4 = ((Real.sqrt (1 + 1 ^ 2)) ^ 2) ^ 2 := by ring
        _ = 2 ^ 2 := by rw [hsq2]
        _ = 4 := by norm_num
    rw [hpow4]
    norm_num
  have hsech_rim_minus : sech4InitProfile (1 / 20) 1 1 5 (5 - Real.arsinh 1) = 23 / 80 := by
    rw [h4b_rim_sym]
    exact hsech_rim_plus
  have h4b_min_val : ∀ ℓ ∈ Set.Icc (5 - Real.arsinh 1) (5 + Real.arsinh 1),
      (23 / 80 : ℝ) ≤ sech4InitProfile (1 / 20) 1 1 5 ℓ := by
    intro ℓ hmem
    rw [← hsech_rim_plus]
    exact h4b_min ℓ hmem
  exact ⟨⟨Q, z_w, hQ, hQ_ns, hQt_ni, hzw_unit, hzw_pr, hzw_lt4⟩,
         h2a_sharp,
         ⟨hx_pre_norm, hM_ball_half, hM_lip_half, hcontr_cond, hcont_e0, hxs_uniq,
          ⟨x_star, hxs_mem', hxs_fp, hxs_ne, hxs_interior, hrate⟩⟩,
         h2d_witness,
         ⟨⟨q, hq, hnn, hF0_norm, hd0, hd2, hd4, hflow0⟩, h3b_band⟩,
         ⟨zf, hzf_unit, h4b_form, hsech5, hsech_rim_plus, hsech_rim_minus, h4b_min_val⟩⟩

end NonVacuityWitness

/-! ## Registered Foundation Nodes (All 10 Headline Theorems, 1-to-1 Parity) -/

section RegisteredNodes

def node_rim_vs_waist_operator_asymmetry : NodeMeta :=
  { decl := ``rim_vs_waist_operator_asymmetry,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "RIM VS. WAIST OPERATOR ASYMMETRY: for orthonormal waist frame Q with k < D, decoder Q is non-surjective, encoder Qᵀ is non-injective with Qᵀ Q = 1, and waist-confined unit ensembles satisfy PR ≤ k < D",
    paper := "Coherence Lattice Gate 20 Hourglass Looped Core (Module 13); extends HourglassNematicWaist" }

def node_shellProj_unit_lipschitz_outside_ball : NodeMeta :=
  { decl := ``shellProj_unit_lipschitz_outside_ball,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SHARP RADIAL SPHERE-PROJECTION LIPSCHITZ LAW (1/r): for r ≤ ‖u‖, ‖v‖ in any real inner product space, ‖shellProj 1 u - shellProj 1 v‖ ≤ (1/r) ‖u - v‖ (and 1/√(‖u‖‖v‖)), with exact equality on every boundary pair ‖u‖ = ‖v‖ = r and antipodal 2 = (1/r)(2r)",
    paper := "Coherence Lattice Gate 20 Hourglass Looped Core (Module 13); extends PlatonicSubspaceGeometry" }

def node_prelude_anchored_zero_gate_and_cap_confinement : NodeMeta :=
  { decl := ``prelude_anchored_zero_gate_and_cap_confinement,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "PRELUDE-ANCHORED ZERO-GATE ENDPOINT, POINTWISE λ-CONTINUITY & SPHERICAL CAP CONFINEMENT: T_0 ≡ x_pre, pointwise continuous in λ ∈ [0, 1/2) when ‖M x‖ ≤ 1, keeps 1-2λ ≤ ‖mix‖ ≤ 1, maps into sphericalCap x_pre (1-2λ) (⟪T_λ(x), x_pre⟫ ≥ 1-2λ), and preserves the cap for all S : ℕ when M maps cap into closed unit ball",
    paper := "Coherence Lattice Gate 20 Hourglass Looped Core (Module 13); builds on PlatonicSubspaceGeometry.shellProj" }

def node_prelude_anchored_banach_contraction : NodeMeta :=
  { decl := ``prelude_anchored_banach_contraction,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "PRELUDE-ANCHORED SPHERICAL BANACH CONTRACTION (SUFFICIENT λ(L+2) < 1): on any complete Hilbert space, closed-unit-ball L-Lipschitz middle map M on sphericalCap x_pre (1-2λ) with λ L < 1 - 2λ yields unique fixed point x* in the cap with geometric rate ρ^S = (λ L / (1-2λ))^S",
    paper := "Coherence Lattice Gate 20 Hourglass Looped Core (Module 13); sufficient Banach fixed-point law on sphericalCap" }

def node_su2_fiber_loop_global_invariance_and_order_sensitivity : NodeMeta :=
  { decl := ``su2_fiber_loop_global_invariance_and_order_sensitivity,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "GLOBAL (SITE-UNIFORM) SU(2) FIBER LOOP INVARIANCE & LOOP-LEVEL ORDER SENSITIVITY: holonomy factorization, global site-uniform invariance of su2Energy & motherEnergy, U(1) 2-pass swap invariance, and SU(2) 2-pass order non-invariance on the same state s",
    paper := "Coherence Lattice Gate 20 Hourglass Looped Core (Module 13); rooted on SpineSU2 & MotherSpine" }

def node_quenched_gram_single_site_crowding_threshold : NodeMeta :=
  { decl := ``quenched_gram_single_site_crowding_threshold,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "FIRST-ORDER SINGLE-SITE CROWDING-SIGN THRESHOLD (c_nem = 2 c_attr): antiparallel quenched-Gram combination (c_nem - 2 c_attr)·F_nem has nematicCrowdingEnergy derivative -((c_nem - 2 c_attr)/n)‖F_nem‖², switching sign at c_nem = 2 c_attr (v_comb = 0) when F_nem ≠ 0",
    paper := "Coherence Lattice Gate 20 Hourglass Looped Core (Module 13); rooted on BridgeLohe.loheRHS & SpineSU2.su2Flow" }

def node_variational_liquid_crystal_band_iff : NodeMeta :=
  { decl := ``variational_liquid_crystal_band_iff,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EXACT VARIATIONAL LIQUID-CRYSTAL BAND IFF: for α, γ > 0 and 1 < D, open band (α, α D²) is non-empty and unique minimizer p* = √(γ/α) of V(p) = α p + γ/p satisfies 1 < p* < D iff α < γ < α D²",
    paper := "Coherence Lattice Gate 20 Hourglass Looped Core (Module 13); extends HourglassNematicWaist" }

def node_catenoid_sech4_init_profile : NodeMeta :=
  { decl := ``catenoid_sech4_init_profile,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CATENOID sech⁴ INITIALIZATION PROFILE LAW: γ_init(ℓ) = γ_rim + (γ_waist - γ_rim)/cosh⁴((ℓ-ℓ₀)/r₀) peaks uniquely at ℓ₀, is symmetric, decays strictly away from ℓ₀, and matches |K_cat(ℓ)|/|K_cat(ℓ₀)| identically",
    paper := "Coherence Lattice Gate 20 Hourglass Looped Core (Module 13); extends HourglassNematicWaist" }

def node_catenoid_sech4_window_profile_bridge : NodeMeta :=
  { decl := ``catenoid_sech4_window_profile_bridge,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CATENOID sech⁴ FINITE-WINDOW ENSEMBLE BRIDGE: along any windowed catenoid ensemble PR(zf ℓ) = r(ℓ)² on [ℓ₀-a, ℓ₀+a], 1 ≤ r₀² ∧ r₀² cosh²(a/r₀) ≤ D, γ_init(ℓ) = γ_rim + (γ_waist - γ_rim) r₀⁴ / PR(zf ℓ)², rim symmetry is unconditional, and both rims ℓ₀ ± a attain the window minimum",
    paper := "Coherence Lattice Gate 20 Hourglass Looped Core (Module 13); bridges HourglassNematicWaist finite-window theorem" }

def node_module13_nonvacuity_witness : NodeMeta :=
  { decl := ``module13_nonvacuity_witness,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "MODULE 13 COMPREHENSIVE NON-VACUITY WITNESS (ALL FAMILIES 1–4): D=4/k=2 PR=2<4 & non-injective Qᵀ, r=2 sharpness (2=(1/2)·4), pinned ℝ² swap contraction (λ=1/4, L=1, ρ=1/2, ∃!, 1/2<⟪x*,e₀⟫), nontrivial m=2 SU(2) order non-invariance & uniform (-4) vs non-uniform (0) contrast, nonnegative-Gram ±1/16 & 0 derivatives, 1<√2<2 band, and catenoid_window_nonvacuity_witness 5 bridge (1 → 23/80 min)",
    paper := "Coherence Lattice Gate 20 Hourglass Looped Core (Module 13); comprehensive non-vacuity witness rooted on SpineSU2 & BridgeLohe.loheRHS" }

end RegisteredNodes

end Foundation.Rung0.PreludeMiddleLoop

#print axioms Foundation.Rung0.PreludeMiddleLoop.rim_vs_waist_operator_asymmetry
#print axioms Foundation.Rung0.PreludeMiddleLoop.shellProj_unit_lipschitz_outside_ball
#print axioms Foundation.Rung0.PreludeMiddleLoop.prelude_anchored_zero_gate_and_cap_confinement
#print axioms Foundation.Rung0.PreludeMiddleLoop.prelude_anchored_banach_contraction
#print axioms Foundation.Rung0.PreludeMiddleLoop.su2_fiber_loop_global_invariance_and_order_sensitivity
#print axioms Foundation.Rung0.PreludeMiddleLoop.quenched_gram_single_site_crowding_threshold
#print axioms Foundation.Rung0.PreludeMiddleLoop.variational_liquid_crystal_band_iff
#print axioms Foundation.Rung0.PreludeMiddleLoop.catenoid_sech4_init_profile
#print axioms Foundation.Rung0.PreludeMiddleLoop.catenoid_sech4_window_profile_bridge
#print axioms Foundation.Rung0.PreludeMiddleLoop.module13_nonvacuity_witness
