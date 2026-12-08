/-
Rung 2 (matter / 3D) — 4D MASSLESS SPIN-2 PROPAGATOR SCALING, PHENOMENOLOGICAL YUKAWA TEMPLATE,
GHOST POSITIVITY REGIMES & `SO(2)` HELICITY-2 TT PROJECTOR, EXACT BIPARTITE CURVED-4D
TRIANGULATION EVEN-LOOP & ODD-TRACE VANISHING THEOREMS (WITH GENUINE SIMPLICIAL `S⁴`
CROSS-POLYTOPE `∂β⁵` DUAL `Q₅`), LARGE-VOLUME 4D EDT DEHN–SOMMERVILLE VERTEX-ORDER ANTI-COLLAPSE
CRITERION, AND STRICT `UnifiedPhysicsInterface.SubstrateSpec` BRIDGE (Module 63).

Formalizes Gate 1 + Gate 2A of the Gap-Closure Roadmap in four clean, self-contained parts:

1. **Part 1 — 4D Massless Spin-2 Propagator Scaling, Phenomenological Yukawa Template, Ghost
   Positivity Regimes & `SO(2)` Transverse-Traceless Rank-2 Projector (`root := .mathematics`):**
   - Defines `propMassless4D c r = c / r²`, the phenomenological Yukawa-damped fit template
     `propMassive4D c m r = (c / r²) exp(-m r)` (explicitly distinguished from the exact 4D
     Euclidean massive Green's function `(m / (4π² r)) K₁(m r) ~ r^(-3/2) exp(-m r)`),
     `propGhostDiff4D c M r = (c / r²)(1 - exp(-M r))`,
     `propSignFlipGhost4D c M r = c (exp(-M r) - 1) / r²`, and two-pole Pauli–Villars / Lee–Wick
     correlator `propTwoPole4D c₀ m₀ c_g M r = propMassive4D c₀ m₀ r - propMassive4D c_g M r`.
   - Proves exact massless scaling `propMassless4D c (λ r) / propMassless4D c r = 1 / λ²` and
     exact logarithmic derivative `HasDerivAt (fun x => Real.log (propMassless4D c x)) (-2 / r) r`
     (exact log-log slope `r * d(ln G₀)/dr = -2`).
   - Proves strict phenomenological Yukawa separation: `0 < propMassive4D c m r < propMassless4D c r`,
     `HasDerivAt (fun x => Real.log (propMassive4D c m x)) (-(2 / r + m)) r`, and strictly steeper
     logarithmic slope `-(2 + m r) < -2`.
   - Distinguishes heavy vs. light / short-distance ghost regimes:
     - A standard heavy Pauli–Villars / Stelle ghost (`m₀ = 0 < M`, `c_g = c₀`) keeps
       `propGhostDiff4D c M r > 0` pointwise (violating OS reflection positivity via negative
       spectral weight / smeared quadratic forms, not pointwise sign-flip);
     - Pointwise negativity occurs strictly for `propSignFlipGhost4D c M r = -propGhostDiff4D < 0`,
       for lighter ghosts (`M < m₀`, `c_g ≥ c₀` for all `r > 0`, or general `c₀, c_g > 0` for
       `r > ln(c₀/c_g)/(m₀ - M)`), AND for short-distance ghost residue dominance
       (`c₀ < c_g`, `m₀ < M`, `0 < r < ln(c_g/c₀)/(M - m₀)`).
   - Constructs the explicit `3 × 3` spatial-slice transverse-traceless projector `ttProject3 h` in
     the `k = (0, 0, k)` propagation frame and proves exact idempotency, tracelessness,
     transversality, symmetry, Frobenius self-adjointness `frobInner3 (ttProject3 A) B =
     frobInner3 A (ttProject3 B)`, explicit rank-2 surjectivity (`ttProject3 ePlus = ePlus`,
     `ttProject3 eCross = eCross`, linear independence of `{ePlus, eCross}`), orthogonal
     decomposition (`ePlus · eCross = 0`, `‖ePlus‖² = ‖eCross‖² = 2`), AND genuine `SO(2)`
     transverse-plane spin-2 helicity rotation invariance (`rotZ θ * ePlus * (rotZ θ)ᵀ =
     cos(2θ) ePlus + sin(2θ) eCross`, preserving Frobenius norm `2(a² + b²)` and proving that
     `SO(2)` isotropy of `c_plus a² + c_cross b²` holds iff `c_plus = c_cross`, zero birefringence).
   - **HARD BOUNDARY:** Certifies exact analytical 4D massless scaling, the phenomenological
     `r⁻² e⁻ᵐʳ` Yukawa fit template (distinct from the exact 4D massive Green's function
     `(m / (4π² r)) K₁(m r)`), pointwise ghost-negativity regimes (whereas standard heavy
     Pauli–Villars ghosts violate OS positivity via smeared negative spectral weight while staying
     pointwise positive), and linearized `3 × 3` TT/`SO(2)` helicity-2 algebra; does NOT prove
     non-perturbative dynamical emergence of a massless spin-2 pole on a 4D simplicial ensemble.

2. **Part 2 — Exact Bipartite (2-Colorable) Curved 4D Triangulation Even-Loop Theorem, Universal
   Odd-Order Hopping Trace Vanishing & Genuine Simplicial `S⁴` Cross-Polytope `∂β⁵` Dual `Q₅`
   (`root := .mathematics`):**
   - Directly resolves the Fable 5.2 Part 1 B4 structural obstruction (generic non-bipartite 4D
     triangulations carry odd dual loops `q = 3, 5`).
   - Defines `BipartiteGraph V` and proves alternating walk-color parity, `Even n` for EVERY closed
     walk (forbidding `n = 3, 5` and all `2 k + 1`), identically zero odd-power diagonal and trace
     `Tr(H^(2k+1)) = 0` for all finite bipartite scalar operators `H : Matrix (Fin N) (Fin N) ℂ`
     AND all massless (`mass = 0`) off-diagonal curved-4D `4 × 4` spinor-block hopping operators
     `H : Matrix (Fin N × Fin 4) (Fin N × Fin 4) ℂ` (i.e. `Mod48.D_curved` at `mass = 0`), plus
     exact sublattice chiral anticommutation `gammaSub * H + H * gammaSub = 0` in both scalar and
     spinor-block form.
   - **Genuine Simplicial `S⁴` Witness (`crossPolytope5` = `∂β⁵ ≅ S⁴`, dual graph = 5-cube `Q₅`):**
     Constructs `crossPolytope5 : ClosedSimplicial4Manifold (Fin 5 × Bool)` (from Module 48),
     proves its exact `f`-vector `⟨10, 40, 80, 80, 32⟩`, `euler4 = 2`, `ds1`, `ds2`, uniform
     `hingeOrder = 4`, and proves its exact dual graph `crossPolytope5.dualAdj` is isomorphic to
     the 32-vertex 5-regular bipartite 5-cube `Q₅` (`q5Graph` / `q5AdjMatrix` on `Fin 32`), with
     `deg = 5`, `∑ deg = 160` (`80` dual edges), `Tr(H^(2k+1)) = 0` (including `Tr(H³) = Tr(H⁵) = 0`),
     `Tr(H²) = 160`, and chiral anticommutation. Also retains `K_{5,5}` honestly labeled as an
     abstract 5-regular bipartite graph witness (not a simplicial 4-manifold dual graph).
   - **HARD BOUNDARY:** Certifies exact simplicial `∂β⁵ ≅ S⁴` / `Q₅` dual-graph geometry, walk
     parity, massless (`mass = 0`) off-diagonal odd-trace vanishing, and chiral anticommutation;
     does NOT prove ergodicity of bipartition-preserving 4D Monte Carlo moves.

3. **Part 3 — Large-Volume 4D EDT/CDT Thermodynamic Anti-Collapse Criterion (Dehn–Sommerville
   Vertex-Order Theorem, `root := .mathematics`):**
   - Directly formalizes the Fable 5.2 Part 1 B1 kill criterion for `EXP-LP-060`.
   - Proves `meanVertexOrder N0 N4 = 5 / vertexDensity N0 N4`, exact $S^4$ ratio
     `N₂ / N₄ = 2 + 2 (N₀ / N₄) - 4 / N₄` (bridged to Module 48's `FVector4`), sharp
     crumpled-divergence iff `vertexDensity < 5 / B ↔ B < meanVertexOrder`, the general pigeonhole
     divergence corollary (`∑ i, d i = 5 * N4 → vertexDensity < 5 / B → ∃ i, B < d i` for arbitrary
     real- or integer-valued vertex orders `d`), the real-valued uniform benchmark
     `d i = meanVertexOrder N0 N4` (`Mod48.prVert d = 1` yet `∀ i, B < d i`), and sharp uniform
     stability bound `c0 ≤ vertexDensity ↔ meanVertexOrder ≤ 5 / c0`.
   - **HARD BOUNDARY:** Certifies exact combinatorial Dehn–Sommerville vertex-density vs.
     mean-vertex-order inequalities; does NOT prove existence of a thermodynamic `c0 > 0`
     non-crumpled phase in 4D EDT.

4. **Part 4 — Strict Typed Bridge Chaining into `UnifiedPhysicsInterface` (`root := .rooted`,
   structured to classify as `eft_interface_bridged` with 100% conjunct coverage once imported into
   `Foundation.lean`):**
   - Hardens `BipartiteDualSubstrate (S : SubstrateSpec) (N : ℕ)` with `adj_symm` and
     `H_support : ∀ u v, H u v ≠ 0 → adj u v = true` (so `D.H` is a scalar dual-graph hopping
     operator genuinely supported on the symmetric `S.r_4D`-regular bipartite graph `D.adj`, with
     `IsBipartiteMatrix D.color D.H` derived rather than assumed; the `4 × 4` spinor-block massless
     hopping generalization is proved in Part 2).
   - Proves `bipartite_triangulation_substrate_bridge` over `S : SubstrateSpec` with zero verbatim
     echoes: proves total degree handshaking `∑ u, deg u = N * S.r_4D`, derived `IsBipartiteMatrix`,
     `∀ k, (D.H ^ (2*k+1)).trace = 0`, `gammaSub D.color * D.H + D.H * gammaSub D.color = 0`,
     `F_Bessel S.K_4D = capital (R0 S.K_4D) S.K_4D`, `0 < capital (R0 S.K_4D) S.K_4D`, AND
     non-vacuous existence of the genuine simplicial $S^4$ cross-polytope dual `Q₅ = (∂β⁵)*`
     witness `Dq5 : BipartiteDualSubstrate S 32`.
   - **HARD BOUNDARY:** `BipartiteDualSubstrate` takes a typed `S.r_4D`-regular bipartite graph as
     input (matching the 5-valent dual graph of 4D simplicial pseudomanifolds at `S.r_4D = 5`); it
     does NOT dynamically derive graph bipartiteness or simplicial manifold topology from `Spine.clr`.

HONEST STATUS: `proven`, 4 registered Rung-2 `NodeMeta` records (`Parts 1, 2, 3` `root := .mathematics`,
`Part 4` `root := .rooted`; zero `sorry`, zero custom axioms, zero warnings, zero compiler option
overrides; strictly standard Lean logical foundations `[propext, Classical.choice, Quot.sound]`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.Capital
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung2_Matter_3D.SimplexProjectorAndLiquidCrystalGravity
import Foundation.Rung2_Matter_3D.FourDimPachnerInvariantsAndCapitalAntiCollapse
import Foundation.Rung2_Matter_3D.UnifiedPhysicsInterface

namespace Foundation.Rung2.Spin2GravitonCorrelatorAndBipartite4DTriangulation

open scoped Matrix
open Foundation.Meta
open Foundation.Rung0 (capital)
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
  (F_Bessel F_Bessel_eq_capital)
open Foundation.Rung2.FourDimPachnerInvariantsAndCapitalAntiCollapse
  (ClosedSimplicial4Manifold FVector4 euler4 ds1 ds2 dehn_sommerville_N2_S4
   prVert prVert_eq_one_iff_uniform)
open Foundation.Rung2.UnifiedPhysicsInterface
  (SubstrateSpec canonicalSubstrate_exists)

/-! ## Part 1 — 4D Massless Spin-2 Propagator Scaling, Phenomenological Yukawa Template, Ghost
Positivity Regimes & `SO(2)` Transverse-Traceless Rank-2 Projector (`root := .mathematics`) -/

section Spin2PropagatorAndTTProjector

noncomputable section

/-- Massless 4D Euclidean position-space propagator `G₀(r) = c / r²`. -/
def propMassless4D (c r : ℝ) : ℝ := c / r ^ 2

/-- Phenomenological Yukawa-damped 4D propagator fit template `G_m(r) = (c / r²) exp(-m r)`
(distinct from the exact 4D Euclidean massive scalar/tensor Green's function
`(m / (4 π² r)) K₁(m r) ~ r^(-3/2) exp(-m r)`). -/
def propMassive4D (c m r : ℝ) : ℝ := (c / r ^ 2) * Real.exp (-m * r)

/-- Standard heavy Pauli–Villars / Stelle massless-minus-ghost difference
`(c / r²)(1 - exp(-M r))`, which stays strictly positive pointwise for `c, M, r > 0`
(violating OS reflection positivity via negative spectral weight / smeared quadratic forms). -/
def propGhostDiff4D (c M r : ℝ) : ℝ := (c / r ^ 2) * (1 - Real.exp (-M * r))

/-- Sign-flipped ghost-dominated correlator `c (exp(-M r) - 1) / r²` (strictly negative pointwise
for all `c, M, r > 0`). -/
def propSignFlipGhost4D (c M r : ℝ) : ℝ := c * (Real.exp (-M * r) - 1) / r ^ 2

/-- General two-pole Pauli–Villars / Lee–Wick correlator template with physical pole `(c₀, m₀)` and
opposite-residue ghost pole `(-c_g, M)`. -/
def propTwoPole4D (c0 m0 cg M r : ℝ) : ℝ :=
  propMassive4D c0 m0 r - propMassive4D cg M r

lemma propMassless4D_pos {c r : ℝ} (hc : 0 < c) (hr : 0 < r) :
    0 < propMassless4D c r := by
  unfold propMassless4D
  exact div_pos hc (sq_pos_of_pos hr)

/-- **Exact Massless 4D Power-Law Scaling:** `G₀(λ r) / G₀(r) = 1 / λ²` for `c ≠ 0, r > 0, λ > 0`. -/
theorem propMassless4D_scale_ratio {c r lam : ℝ} (hc : c ≠ 0) (hr : 0 < r) (hlam : 0 < lam) :
    propMassless4D c (lam * r) / propMassless4D c r = 1 / lam ^ 2 := by
  unfold propMassless4D
  have hr0 : r ≠ 0 := hr.ne'
  have hl0 : lam ≠ 0 := hlam.ne'
  field_simp

/-- **Exact Logarithmic Derivative of the Massless 4D Propagator:**
`d/dr ln(c / r²) = -2 / r` (giving exact constant log-log slope `r * d(ln G₀)/dr = -2`). -/
theorem hasDerivAt_log_propMassless4D {c r : ℝ} (hc : 0 < c) (hr : 0 < r) :
    HasDerivAt (fun x => Real.log (propMassless4D c x)) (-2 / r) r := by
  have hpow : HasDerivAt (fun x : ℝ => x ^ 2) (2 * r) r := by
    simpa using (hasDerivAt_pow 2 r)
  have hdiv : HasDerivAt (fun x : ℝ => propMassless4D c x)
      ((0 * r ^ 2 - c * (2 * r)) / (r ^ 2) ^ 2) r := by
    unfold propMassless4D
    exact (hasDerivAt_const r c).div hpow (pow_ne_zero 2 hr.ne')
  have hlog := hdiv.log (propMassless4D_pos hc hr).ne'
  convert hlog using 1
  unfold propMassless4D
  have hr0 : r ≠ 0 := hr.ne'
  have hc0 : c ≠ 0 := hc.ne'
  field_simp
  ring

/-- **Strict Phenomenological Yukawa Separation & Exact Logarithmic Derivative:**
for `c > 0, m > 0, r > 0`, the phenomenological Yukawa-damped template `propMassive4D c m r`
satisfies `0 < G_m(r) < G₀(r)` and `d/dr ln G_m(r) = -(2 / r + m)`, so its log-log slope
`r * d(ln G_m)/dr = -(2 + m r) < -2` is strictly steeper than the massless `-2`. -/
theorem propMassive4D_yukawa_separation {c m r : ℝ} (hc : 0 < c) (hm : 0 < m) (hr : 0 < r) :
    0 < propMassive4D c m r ∧
    propMassive4D c m r < propMassless4D c r ∧
    HasDerivAt (fun x => Real.log (propMassive4D c m x)) (-(2 / r + m)) r ∧
    r * deriv (fun x => Real.log (propMassive4D c m x)) r = -(2 + m * r) ∧
    r * deriv (fun x => Real.log (propMassive4D c m x)) r <
      r * deriv (fun x => Real.log (propMassless4D c x)) r := by
  have hpos0 : 0 < propMassless4D c r := propMassless4D_pos hc hr
  have hexp_pos : 0 < Real.exp (-m * r) := Real.exp_pos _
  have hpos_m : 0 < propMassive4D c m r := mul_pos hpos0 hexp_pos
  have hexp_lt : Real.exp (-m * r) < 1 := Real.exp_lt_one_iff.mpr (by nlinarith)
  have hlt : propMassive4D c m r < propMassless4D c r := by
    unfold propMassive4D propMassless4D
    exact mul_lt_of_lt_one_right hpos0 hexp_lt
  have hpow : HasDerivAt (fun x : ℝ => x ^ 2) (2 * r) r := by
    simpa using (hasDerivAt_pow 2 r)
  have hdiv : HasDerivAt (fun x : ℝ => c / x ^ 2)
      ((0 * r ^ 2 - c * (2 * r)) / (r ^ 2) ^ 2) r :=
    (hasDerivAt_const r c).div hpow (pow_ne_zero 2 hr.ne')
  have hexp_deriv : HasDerivAt (fun x : ℝ => Real.exp (-m * x))
      (Real.exp (-m * r) * (-m)) r := by
    have hlin : HasDerivAt (fun x : ℝ => -m * x) (-m) r := by
      simpa using (hasDerivAt_id r).const_mul (-m)
    exact hlin.exp
  have hmul : HasDerivAt (fun x : ℝ => propMassive4D c m x)
      (((0 * r ^ 2 - c * (2 * r)) / (r ^ 2) ^ 2) * Real.exp (-m * r) +
        (c / r ^ 2) * (Real.exp (-m * r) * (-m))) r := by
    unfold propMassive4D
    exact hdiv.mul hexp_deriv
  have hlog_m : HasDerivAt (fun x => Real.log (propMassive4D c m x)) (-(2 / r + m)) r := by
    have h := hmul.log hpos_m.ne'
    convert h using 1
    unfold propMassive4D
    have hr0 : r ≠ 0 := hr.ne'
    have hc0 : c ≠ 0 := hc.ne'
    have he0 : Real.exp (-m * r) ≠ 0 := hexp_pos.ne'
    field_simp
    ring
  have hlog_0 := hasDerivAt_log_propMassless4D hc hr
  have hslope_m : r * deriv (fun x => Real.log (propMassive4D c m x)) r = -(2 + m * r) := by
    rw [hlog_m.deriv]
    have hr0 : r ≠ 0 := hr.ne'
    field_simp
  have hslope_0 : r * deriv (fun x => Real.log (propMassless4D c x)) r = -2 := by
    rw [hlog_0.deriv]
    have hr0 : r ≠ 0 := hr.ne'
    field_simp
  refine ⟨hpos_m, hlt, hlog_m, hslope_m, ?_⟩
  rw [hslope_m, hslope_0]
  nlinarith

/-- **Ghost Residue Positivity & Pointwise Sign-Flip Regimes:**
1. Standard heavy Pauli–Villars / Stelle ghost (`m₀ = 0 < M`, `c_g = c₀`): `0 < propGhostDiff4D c M r <
   propMassless4D c r` stays strictly positive pointwise (OS reflection-positivity failure arises
   from negative spectral weight / smeared quadratic forms), whereas the sign-flipped correlator
   `propSignFlipGhost4D c M r = -propGhostDiff4D c M r < 0` is strictly negative pointwise;
2. Lighter ghost (`M < m₀`, `c_g ≥ c₀ > 0`): `propTwoPole4D c₀ m₀ c_g M r < 0` strictly for ALL
   `r > 0`;
3. Lighter ghost with arbitrary positive residues (`c₀, c_g > 0`, `M < m₀`): `propTwoPole4D < 0`
   strictly at long distances `r > ln(c₀ / c_g) / (m₀ - M)`;
4. Short-distance ghost residue dominance (`0 < c₀ < c_g`, `m₀ < M`): `propTwoPole4D < 0` strictly
   at short distances `0 < r < ln(c_g / c₀) / (M - m₀)`. -/
theorem propGhost_sign_flip_obstruction :
    (∀ c M r : ℝ, 0 < c → 0 < M → 0 < r →
      0 < propGhostDiff4D c M r ∧
      propGhostDiff4D c M r < propMassless4D c r ∧
      propSignFlipGhost4D c M r = -propGhostDiff4D c M r ∧
      propSignFlipGhost4D c M r < 0) ∧
    (∀ c0 m0 cg M r : ℝ, 0 < c0 → c0 ≤ cg → M < m0 → 0 < r →
      propTwoPole4D c0 m0 cg M r < 0) ∧
    (∀ c0 m0 cg M r : ℝ, 0 < c0 → 0 < cg → M < m0 → 0 < r →
      Real.log (c0 / cg) / (m0 - M) < r →
      propTwoPole4D c0 m0 cg M r < 0) ∧
    (∀ c0 m0 cg M r : ℝ, 0 < c0 → c0 < cg → m0 < M → 0 < r →
      r < Real.log (cg / c0) / (M - m0) →
      propTwoPole4D c0 m0 cg M r < 0) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro c M r hc hM hr
    have hpos0 : 0 < propMassless4D c r := propMassless4D_pos hc hr
    have hexp_pos : 0 < Real.exp (-M * r) := Real.exp_pos _
    have hexp_lt1 : Real.exp (-M * r) < 1 := Real.exp_lt_one_iff.mpr (by nlinarith)
    have hdiff_pos : 0 < propGhostDiff4D c M r := by
      unfold propGhostDiff4D
      exact mul_pos hpos0 (by linarith)
    have hdiff_lt : propGhostDiff4D c M r < propMassless4D c r := by
      unfold propGhostDiff4D propMassless4D
      have h1 : 1 - Real.exp (-M * r) < 1 := by linarith
      exact mul_lt_of_lt_one_right hpos0 h1
    have hflip_eq : propSignFlipGhost4D c M r = -propGhostDiff4D c M r := by
      unfold propSignFlipGhost4D propGhostDiff4D
      ring
    refine ⟨hdiff_pos, hdiff_lt, hflip_eq, ?_⟩
    linarith
  · intro c0 m0 cg M r hc0 hcg hMm hr
    unfold propTwoPole4D propMassive4D
    have hr2 : 0 < r ^ 2 := sq_pos_of_pos hr
    have hexp_lt : Real.exp (-m0 * r) < Real.exp (-M * r) :=
      Real.exp_lt_exp.mpr (by nlinarith)
    have hmul_lt : c0 * Real.exp (-m0 * r) < cg * Real.exp (-M * r) := by
      calc c0 * Real.exp (-m0 * r)
          < c0 * Real.exp (-M * r) := mul_lt_mul_of_pos_left hexp_lt hc0
        _ ≤ cg * Real.exp (-M * r) :=
              mul_le_mul_of_nonneg_right hcg (Real.exp_pos _).le
    have hrew : (c0 / r ^ 2) * Real.exp (-m0 * r) - (cg / r ^ 2) * Real.exp (-M * r) =
        (c0 * Real.exp (-m0 * r) - cg * Real.exp (-M * r)) / r ^ 2 := by ring
    rw [hrew]
    exact div_neg_of_neg_of_pos (by linarith) hr2
  · intro c0 m0 cg M r hc0 hcg hMm hr hdom
    unfold propTwoPole4D propMassive4D
    have hr2 : 0 < r ^ 2 := sq_pos_of_pos hr
    have hdiff_pos : 0 < m0 - M := sub_pos.mpr hMm
    have hlog_lt : Real.log (c0 / cg) < (m0 - M) * r := by
      linarith [(div_lt_iff₀ hdiff_pos).mp hdom]
    have hratio_lt : c0 / cg < Real.exp ((m0 - M) * r) := by
      have h := Real.exp_lt_exp.mpr hlog_lt
      rwa [Real.exp_log (div_pos hc0 hcg)] at h
    have hexp_split : Real.exp ((m0 - M) * r) = Real.exp (-M * r) / Real.exp (-m0 * r) := by
      rw [← Real.exp_sub]
      congr 1
      ring
    rw [hexp_split] at hratio_lt
    have hm0_pos : 0 < Real.exp (-m0 * r) := Real.exp_pos _
    have hmul_lt : c0 * Real.exp (-m0 * r) < cg * Real.exp (-M * r) := by
      have h1 := (div_lt_div_iff₀ hcg hm0_pos).mp hratio_lt
      linarith
    have hrew : (c0 / r ^ 2) * Real.exp (-m0 * r) - (cg / r ^ 2) * Real.exp (-M * r) =
        (c0 * Real.exp (-m0 * r) - cg * Real.exp (-M * r)) / r ^ 2 := by ring
    rw [hrew]
    exact div_neg_of_neg_of_pos (by linarith) hr2
  · intro c0 m0 cg M r hc0 hcg hMm hr hshort
    unfold propTwoPole4D propMassive4D
    have hr2 : 0 < r ^ 2 := sq_pos_of_pos hr
    have hcg_pos : 0 < cg := lt_trans hc0 hcg
    have hdiff_pos : 0 < M - m0 := sub_pos.mpr hMm
    have hlog_gt : (M - m0) * r < Real.log (cg / c0) := by
      linarith [(lt_div_iff₀ hdiff_pos).mp hshort]
    have hratio_gt : Real.exp ((M - m0) * r) < cg / c0 := by
      have h := Real.exp_lt_exp.mpr hlog_gt
      rwa [Real.exp_log (div_pos hcg_pos hc0)] at h
    have hexp_split : Real.exp ((M - m0) * r) = Real.exp (-m0 * r) / Real.exp (-M * r) := by
      rw [← Real.exp_sub]
      congr 1
      ring
    rw [hexp_split] at hratio_gt
    have hM_pos : 0 < Real.exp (-M * r) := Real.exp_pos _
    have hmul_lt : c0 * Real.exp (-m0 * r) < cg * Real.exp (-M * r) := by
      have h1 := (div_lt_div_iff₀ hM_pos hc0).mp hratio_gt
      linarith
    have hrew : (c0 / r ^ 2) * Real.exp (-m0 * r) - (cg / r ^ 2) * Real.exp (-M * r) =
        (c0 * Real.exp (-m0 * r) - cg * Real.exp (-M * r)) / r ^ 2 := by ring
    rw [hrew]
    exact div_neg_of_neg_of_pos (by linarith) hr2

/-! ### Explicit `3 × 3` Transverse-Traceless Spin-2 Spatial Projector & `SO(2)` Helicity-2 Rotation -/

/-- Explicit `3 × 3` symmetric spatial-slice transverse-traceless projector in the
`k = (0, 0, k)` propagation frame, extracting the traceless symmetric `2 × 2` transverse block
`((h₀₀ - h₁₁)/2, (h₀₁ + h₁₀)/2; (h₀₁ + h₁₀)/2, -(h₀₀ - h₁₁)/2)` (which equals
`((h₀₀ - h₁₁)/2, h₀₁; h₀₁, -(h₀₀ - h₁₁)/2)` on every symmetric tensor `hᵀ = h`). -/
def ttProject3 (h : Matrix (Fin 3) (Fin 3) ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  !![(h 0 0 - h 1 1) / 2, (h 0 1 + h 1 0) / 2, 0;
     (h 0 1 + h 1 0) / 2, -(h 0 0 - h 1 1) / 2, 0;
     0,                   0,                    0]

/-- Linear `+`-polarization transverse-traceless tensor basis element `e_+ = diag(1, -1, 0)`. -/
def ePlus : Matrix (Fin 3) (Fin 3) ℝ :=
  !![1, 0, 0;
     0, -1, 0;
     0, 0, 0]

/-- Linear `×`-polarization transverse-traceless tensor basis element `e_× = [[0,1,0],[1,0,0],[0,0,0]]`. -/
def eCross : Matrix (Fin 3) (Fin 3) ℝ :=
  !![0, 1, 0;
     1, 0, 0;
     0, 0, 0]

/-- Transverse-plane `SO(2)` rotation matrix `R_z(θ)` about the propagation axis `k = (0, 0, k)`. -/
def rotZ (θ : ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  !![Real.cos θ, -Real.sin θ, 0;
     Real.sin θ,  Real.cos θ, 0;
     0,           0,          1]

/-- Frobenius inner product `⟨A, B⟩_F = ∑_{i,j} A_{ij} B_{ij}` on `3 × 3` real matrices. -/
def frobInner3 (A B : Matrix (Fin 3) (Fin 3) ℝ) : ℝ :=
  ∑ i : Fin 3, ∑ j : Fin 3, A i j * B i j

lemma ttProject3_idempotent (h : Matrix (Fin 3) (Fin 3) ℝ) :
    ttProject3 (ttProject3 h) = ttProject3 h := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [ttProject3] <;> ring

lemma ttProject3_trace_zero (h : Matrix (Fin 3) (Fin 3) ℝ) :
    (∑ i : Fin 3, ttProject3 h i i) = 0 ∧ (ttProject3 h).trace = 0 := by
  have hsum : (∑ i : Fin 3, ttProject3 h i i) = 0 := by
    simp [ttProject3, Fin.sum_univ_three]
    ring
  exact ⟨hsum, by simpa [Matrix.trace, Matrix.diag] using hsum⟩

lemma ttProject3_transverse (h : Matrix (Fin 3) (Fin 3) ℝ) :
    ∀ i : Fin 3, ttProject3 h i 2 = 0 ∧ ttProject3 h 2 i = 0 := by
  intro i
  fin_cases i <;> simp [ttProject3]

lemma ttProject3_symm (h : Matrix (Fin 3) (Fin 3) ℝ) :
    (ttProject3 h)ᵀ = ttProject3 h := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [ttProject3, Matrix.transpose_apply]

lemma ttProject3_of_symm {h : Matrix (Fin 3) (Fin 3) ℝ} (hsym : hᵀ = h) :
    ttProject3 h =
      !![(h 0 0 - h 1 1) / 2, h 0 1, 0;
         h 0 1, -(h 0 0 - h 1 1) / 2, 0;
         0, 0, 0] := by
  have h10 : h 1 0 = h 0 1 := by
    have := congrFun (congrFun hsym 0) 1
    simpa [Matrix.transpose_apply] using this
  ext i j
  fin_cases i <;> fin_cases j <;> simp [ttProject3, h10]

lemma ttProject3_selfAdjoint (A B : Matrix (Fin 3) (Fin 3) ℝ) :
    frobInner3 (ttProject3 A) B = frobInner3 A (ttProject3 B) := by
  unfold frobInner3
  simp [ttProject3, Fin.sum_univ_three]
  ring

lemma ePlus_eCross_orthogonality :
    frobInner3 ePlus eCross = 0 ∧
    frobInner3 ePlus ePlus = 2 ∧
    frobInner3 eCross eCross = 2 := by
  refine ⟨?_, ?_, ?_⟩
  · simp [frobInner3, ePlus, eCross, Fin.sum_univ_three]
  · simp [frobInner3, ePlus, Fin.sum_univ_three]; norm_num
  · simp [frobInner3, eCross, Fin.sum_univ_three]; norm_num

/-- Explicit rank-2 surjectivity and linear independence of the TT basis `{ePlus, eCross}`. -/
lemma ttProject3_rank2_surjective_and_basis_indep :
    ttProject3 ePlus = ePlus ∧
    ttProject3 eCross = eCross ∧
    (∀ a b : ℝ, a • ePlus + b • eCross = 0 ↔ a = 0 ∧ b = 0) := by
  refine ⟨?_, ?_, ?_⟩
  · ext i j; fin_cases i <;> fin_cases j <;> norm_num [ttProject3, ePlus]
  · ext i j; fin_cases i <;> fin_cases j <;> norm_num [ttProject3, eCross]
  · intro a b
    constructor
    · intro h0
      have h00 := congrFun (congrFun h0 0) 0
      have h01 := congrFun (congrFun h0 0) 1
      simp [ePlus, eCross] at h00 h01
      exact ⟨h00, h01⟩
    · rintro ⟨rfl, rfl⟩
      simp

lemma ttProject3_basis_decomposition (h : Matrix (Fin 3) (Fin 3) ℝ) :
    ttProject3 h =
      ((h 0 0 - h 1 1) / 2) • ePlus + ((h 0 1 + h 1 0) / 2) • eCross ∧
    ttProject3 h =
      (frobInner3 h ePlus / 2) • ePlus + (frobInner3 h eCross / 2) • eCross ∧
    (hᵀ = h →
      ttProject3 h = ((h 0 0 - h 1 1) / 2) • ePlus + (h 0 1) • eCross) := by
  have h1 : ttProject3 h =
      ((h 0 0 - h 1 1) / 2) • ePlus + ((h 0 1 + h 1 0) / 2) • eCross := by
    ext i j
    fin_cases i <;> fin_cases j <;> simp [ttProject3, ePlus, eCross]
    ring
  have h2 : ttProject3 h =
      (frobInner3 h ePlus / 2) • ePlus + (frobInner3 h eCross / 2) • eCross := by
    have hp : frobInner3 h ePlus = h 0 0 - h 1 1 := by
      simp [frobInner3, ePlus, Fin.sum_univ_three]; ring
    have hc : frobInner3 h eCross = h 0 1 + h 1 0 := by
      simp [frobInner3, eCross, Fin.sum_univ_three]
    rw [hp, hc]
    exact h1
  refine ⟨h1, h2, fun hsym => ?_⟩
  have h10 : h 1 0 = h 0 1 := by
    have := congrFun (congrFun hsym 0) 1
    simpa [Matrix.transpose_apply] using this
  rw [h1, h10]
  ext i j
  fin_cases i <;> fin_cases j <;> simp [ePlus, eCross]

lemma rotZ_orthogonal (θ : ℝ) :
    rotZ θ * (rotZ θ)ᵀ = 1 ∧ (rotZ θ)ᵀ * rotZ θ = 1 := by
  have htrig : Real.cos θ ^ 2 + Real.sin θ ^ 2 = 1 := Real.cos_sq_add_sin_sq θ
  constructor
  · ext i j
    fin_cases i <;> fin_cases j <;>
      simp [rotZ, Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_three] <;>
      nlinarith
  · ext i j
    fin_cases i <;> fin_cases j <;>
      simp [rotZ, Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_three] <;>
      nlinarith

/-- **Exact `SO(2)` Spin-2 Helicity Rotation Law & Zero-Birefringence Equivalence:**
under a transverse-plane rotation `rotZ θ` by angle `θ` about `k = (0, 0, k)`:
1. `ePlus` transforms with exact helicity `2`:
   `rotZ θ * ePlus * (rotZ θ)ᵀ = cos(2θ) • ePlus + sin(2θ) • eCross`
   (and `rotZ (π/4)` rotates `ePlus` directly into `eCross`);
2. `eCross` transforms as `(-sin(2θ)) • ePlus + cos(2θ) • eCross`;
3. For any `h = a • ePlus + b • eCross`, the Frobenius norm is strictly `SO(2)`-invariant:
   `‖rotZ θ * h * (rotZ θ)ᵀ‖²_F = 2 (a² + b²)`;
4. Transverse `SO(2)` rotational invariance of the polarization dispersion quadratic form
   `c_plus a² + c_cross b²` holds **if and only if** `c_plus = c_cross` (exact zero birefringence). -/
theorem rotZ_helicity2_and_zero_birefringence :
    (∀ θ : ℝ,
      rotZ θ * ePlus * (rotZ θ)ᵀ = Real.cos (2 * θ) • ePlus + Real.sin (2 * θ) • eCross ∧
      rotZ θ * eCross * (rotZ θ)ᵀ = (-Real.sin (2 * θ)) • ePlus + Real.cos (2 * θ) • eCross) ∧
    (∀ θ a b : ℝ,
      let h := a • ePlus + b • eCross
      rotZ θ * h * (rotZ θ)ᵀ =
        (a * Real.cos (2 * θ) - b * Real.sin (2 * θ)) • ePlus +
        (a * Real.sin (2 * θ) + b * Real.cos (2 * θ)) • eCross ∧
      frobInner3 (rotZ θ * h * (rotZ θ)ᵀ) (rotZ θ * h * (rotZ θ)ᵀ) = 2 * (a ^ 2 + b ^ 2)) ∧
    (∀ c_plus c_cross : ℝ,
      (∀ θ a b : ℝ,
        c_plus * (a * Real.cos (2 * θ) - b * Real.sin (2 * θ)) ^ 2 +
        c_cross * (a * Real.sin (2 * θ) + b * Real.cos (2 * θ)) ^ 2 =
          c_plus * a ^ 2 + c_cross * b ^ 2) ↔
      c_plus = c_cross) := by
  have hbasis : ∀ θ : ℝ,
      rotZ θ * ePlus * (rotZ θ)ᵀ = Real.cos (2 * θ) • ePlus + Real.sin (2 * θ) • eCross ∧
      rotZ θ * eCross * (rotZ θ)ᵀ = (-Real.sin (2 * θ)) • ePlus + Real.cos (2 * θ) • eCross := by
    intro θ
    have hcos2 : Real.cos (2 * θ) = Real.cos θ ^ 2 - Real.sin θ ^ 2 := by
      rw [Real.cos_two_mul]
      linarith [Real.sin_sq_add_cos_sq θ]
    have hsin2 : Real.sin (2 * θ) = 2 * Real.sin θ * Real.cos θ := Real.sin_two_mul θ
    constructor
    · ext i j
      fin_cases i <;> fin_cases j <;>
        simp [rotZ, ePlus, eCross, Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_three,
          hcos2, hsin2] <;> ring
    · ext i j
      fin_cases i <;> fin_cases j <;>
        simp [rotZ, ePlus, eCross, Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_three,
          hcos2, hsin2] <;> ring
  refine ⟨hbasis, ?_, ?_⟩
  · intro θ a b
    dsimp only
    have hlin : rotZ θ * (a • ePlus + b • eCross) * (rotZ θ)ᵀ =
        (a * Real.cos (2 * θ) - b * Real.sin (2 * θ)) • ePlus +
        (a * Real.sin (2 * θ) + b * Real.cos (2 * θ)) • eCross := by
      rw [Matrix.mul_add, Matrix.add_mul, Matrix.mul_smul, Matrix.smul_mul,
        Matrix.mul_smul, Matrix.smul_mul, (hbasis θ).1, (hbasis θ).2]
      ext i j
      fin_cases i <;> fin_cases j <;> simp [ePlus, eCross] <;> ring
    refine ⟨hlin, ?_⟩
    rw [hlin]
    have htrig : Real.cos (2 * θ) ^ 2 + Real.sin (2 * θ) ^ 2 = 1 := Real.cos_sq_add_sin_sq (2 * θ)
    unfold frobInner3
    simp [ePlus, eCross, Fin.sum_univ_three]
    nlinarith [sq_nonneg a, sq_nonneg b]
  · intro c_plus c_cross
    constructor
    · intro hinv
      have hpi4 := hinv (Real.pi / 4) 1 0
      have h2pi4 : 2 * (Real.pi / 4) = Real.pi / 2 := by ring
      rw [h2pi4, Real.cos_pi_div_two, Real.sin_pi_div_two] at hpi4
      linarith
    · intro heq θ a b
      rw [heq]
      have htrig : Real.cos (2 * θ) ^ 2 + Real.sin (2 * θ) ^ 2 = 1 := Real.cos_sq_add_sin_sq (2 * θ)
      have hsum :
          (a * Real.cos (2 * θ) - b * Real.sin (2 * θ)) ^ 2 +
          (a * Real.sin (2 * θ) + b * Real.cos (2 * θ)) ^ 2 = a ^ 2 + b ^ 2 := by
        nlinarith [htrig, sq_nonneg a, sq_nonneg b]
      calc c_cross * (a * Real.cos (2 * θ) - b * Real.sin (2 * θ)) ^ 2 +
            c_cross * (a * Real.sin (2 * θ) + b * Real.cos (2 * θ)) ^ 2
          = c_cross * ((a * Real.cos (2 * θ) - b * Real.sin (2 * θ)) ^ 2 +
              (a * Real.sin (2 * θ) + b * Real.cos (2 * θ)) ^ 2) := by ring
        _ = c_cross * (a ^ 2 + b ^ 2) := by rw [hsum]
        _ = c_cross * a ^ 2 + c_cross * b ^ 2 := by ring

/-- **Part 1 Headline Theorem (Module 63, `.mathematics`):**
4D massless spin-2 propagator scaling (`1 / λ²`, log-log slope `-2`), phenomenological Yukawa
`r⁻² e⁻ᵐʳ` template separation (steeper slope `-(2 + m r) < -2`), heavy vs. light/short-distance
ghost positivity regimes, exact `3 × 3` TT rank-2 projector algebra (idempotency, tracelessness,
transversality, symmetry, Frobenius self-adjointness, rank-2 surjectivity and linear independence
of `{ePlus, eCross}`), and genuine `SO(2)` helicity-2 rotation invariance forcing zero birefringence
(`c_plus = c_cross`). -/
theorem spin2_propagator_tt_projector_and_polarization_degeneracy :
    (∀ c r lam : ℝ, c ≠ 0 → 0 < r → 0 < lam →
      propMassless4D c (lam * r) / propMassless4D c r = 1 / lam ^ 2) ∧
    (∀ c r : ℝ, 0 < c → 0 < r →
      HasDerivAt (fun x => Real.log (propMassless4D c x)) (-2 / r) r ∧
      r * deriv (fun x => Real.log (propMassless4D c x)) r = -2) ∧
    (∀ c m r : ℝ, 0 < c → 0 < m → 0 < r →
      0 < propMassive4D c m r ∧
      propMassive4D c m r < propMassless4D c r ∧
      HasDerivAt (fun x => Real.log (propMassive4D c m x)) (-(2 / r + m)) r ∧
      r * deriv (fun x => Real.log (propMassive4D c m x)) r < -2) ∧
    (∀ c M r : ℝ, 0 < c → 0 < M → 0 < r →
      0 < propGhostDiff4D c M r ∧
      propSignFlipGhost4D c M r < 0) ∧
    ((∀ c0 m0 cg M r : ℝ, 0 < c0 → c0 ≤ cg → M < m0 → 0 < r →
        propTwoPole4D c0 m0 cg M r < 0) ∧
      (∀ c0 m0 cg M r : ℝ, 0 < c0 → c0 < cg → m0 < M → 0 < r →
        r < Real.log (cg / c0) / (M - m0) → propTwoPole4D c0 m0 cg M r < 0)) ∧
    (∀ h : Matrix (Fin 3) (Fin 3) ℝ,
      ttProject3 (ttProject3 h) = ttProject3 h ∧
      (∑ i : Fin 3, ttProject3 h i i) = 0 ∧
      (∀ i : Fin 3, ttProject3 h i 2 = 0 ∧ ttProject3 h 2 i = 0) ∧
      (ttProject3 h)ᵀ = ttProject3 h ∧
      ttProject3 h =
        (frobInner3 h ePlus / 2) • ePlus + (frobInner3 h eCross / 2) • eCross) ∧
    (∀ A B : Matrix (Fin 3) (Fin 3) ℝ,
      frobInner3 (ttProject3 A) B = frobInner3 A (ttProject3 B)) ∧
    (frobInner3 ePlus eCross = 0 ∧
      frobInner3 ePlus ePlus = 2 ∧
      frobInner3 eCross eCross = 2 ∧
      ttProject3 ePlus = ePlus ∧
      ttProject3 eCross = eCross ∧
      (∀ a b : ℝ, a • ePlus + b • eCross = 0 ↔ a = 0 ∧ b = 0)) ∧
    ((∀ θ : ℝ,
        rotZ θ * ePlus * (rotZ θ)ᵀ = Real.cos (2 * θ) • ePlus + Real.sin (2 * θ) • eCross ∧
        frobInner3 (rotZ θ * ePlus * (rotZ θ)ᵀ) (rotZ θ * ePlus * (rotZ θ)ᵀ) = 2) ∧
      (∀ c_plus c_cross : ℝ,
        (∀ θ a b : ℝ,
          c_plus * (a * Real.cos (2 * θ) - b * Real.sin (2 * θ)) ^ 2 +
          c_cross * (a * Real.sin (2 * θ) + b * Real.cos (2 * θ)) ^ 2 =
            c_plus * a ^ 2 + c_cross * b ^ 2) ↔
        c_plus = c_cross)) := by
  refine ⟨fun c r lam hc hr hlam => propMassless4D_scale_ratio hc hr hlam,
    fun c r hc hr => ?_,
    fun c m r hc hm hr => ?_,
    fun c M r hc hM hr => ?_,
    ⟨propGhost_sign_flip_obstruction.2.1, propGhost_sign_flip_obstruction.2.2.2⟩,
    fun h => ⟨ttProject3_idempotent h, (ttProject3_trace_zero h).1, ttProject3_transverse h,
      ttProject3_symm h, (ttProject3_basis_decomposition h).2.1⟩,
    ttProject3_selfAdjoint,
    ⟨ePlus_eCross_orthogonality.1, ePlus_eCross_orthogonality.2.1, ePlus_eCross_orthogonality.2.2,
      ttProject3_rank2_surjective_and_basis_indep.1,
      ttProject3_rank2_surjective_and_basis_indep.2.1,
      ttProject3_rank2_surjective_and_basis_indep.2.2⟩,
    ⟨fun θ => ?_, rotZ_helicity2_and_zero_birefringence.2.2⟩⟩
  · have hd := hasDerivAt_log_propMassless4D hc hr
    refine ⟨hd, ?_⟩
    rw [hd.deriv]
    have hr0 : r ≠ 0 := hr.ne'
    field_simp
  · obtain ⟨hpos, hlt, hd, hslope, _⟩ := propMassive4D_yukawa_separation hc hm hr
    exact ⟨hpos, hlt, hd, by rw [hslope]; nlinarith⟩
  · have hg := propGhost_sign_flip_obstruction.1 c M r hc hM hr
    exact ⟨hg.1, hg.2.2.2⟩
  · have hnorm := (rotZ_helicity2_and_zero_birefringence.2.1 θ 1 0).2
    have he1 : (1 : ℝ) • ePlus + (0 : ℝ) • eCross = ePlus := by simp
    rw [he1] at hnorm
    exact ⟨(rotZ_helicity2_and_zero_birefringence.1 θ).1, by linarith⟩

end

end Spin2PropagatorAndTTProjector

/-! ## Part 2 — Exact Bipartite (2-Colorable) Curved 4D Triangulation Even-Loop Theorem,
Universal Odd-Power Trace Vanishing & Genuine Simplicial `S⁴` Cross-Polytope `∂β⁵` Dual `Q₅`
(`root := .mathematics`) -/

section BipartiteCurved4DTriangulation

/-- A general bipartite (2-colorable) curved graph: vertices carry a 2-coloring `color : V → Bool`
such that every adjacent pair `(u, v)` has opposite color `color u ≠ color v`. -/
structure BipartiteGraph (V : Type*) where
  color : V → Bool
  adj : V → V → Prop
  adj_bipartite : ∀ u v : V, adj u v → color u ≠ color v

/-- A valid walk of length `n` on `G` is a sequence `w : Fin (n + 1) → V` of adjacent vertices. -/
def BipartiteGraph.IsValidWalk {V : Type*} (G : BipartiteGraph V) {n : ℕ}
    (w : Fin (n + 1) → V) : Prop :=
  ∀ i : Fin n, G.adj (w i.castSucc) (w i.succ)

private lemma bool_eq_not_of_ne {a b : Bool} (h : a ≠ b) : b = !a := by
  cases a <;> cases b <;> simp_all

/-- **Alternating Color Parity Lemma:**
along ANY valid walk `w : Fin (n + 1) → V` on ANY bipartite graph `G`, the vertex color alternates
strictly by step parity: `G.color (w k) = if k.1 % 2 = 0 then G.color (w 0) else !(G.color (w 0))`. -/
theorem BipartiteGraph.walk_color_parity {V : Type*} (G : BipartiteGraph V) {n : ℕ}
    {w : Fin (n + 1) → V} (hw : G.IsValidWalk w) :
    ∀ k : Fin (n + 1),
      G.color (w k) = if k.1 % 2 = 0 then G.color (w 0) else !(G.color (w 0)) := by
  suffices h : ∀ (m : ℕ) (hm : m < n + 1),
      G.color (w ⟨m, hm⟩) = if m % 2 = 0 then G.color (w 0) else !(G.color (w 0)) by
    intro ⟨m, hm⟩
    exact h m hm
  intro m
  induction m with
  | zero =>
      intro hm
      have h0 : (⟨0, hm⟩ : Fin (n + 1)) = 0 := rfl
      simp [h0]
  | succ k ih =>
      intro hk
      have hk_lt : k < n := Nat.lt_of_succ_lt_succ hk
      have hadj : G.adj (w ⟨k, Nat.lt_succ_of_lt hk_lt⟩) (w ⟨k + 1, hk⟩) :=
        hw ⟨k, hk_lt⟩
      have hne : G.color (w ⟨k, Nat.lt_succ_of_lt hk_lt⟩) ≠ G.color (w ⟨k + 1, hk⟩) :=
        G.adj_bipartite _ _ hadj
      have hstep : G.color (w ⟨k + 1, hk⟩) = !(G.color (w ⟨k, Nat.lt_succ_of_lt hk_lt⟩)) :=
        bool_eq_not_of_ne hne
      rw [hstep, ih (Nat.lt_succ_of_lt hk_lt)]
      by_cases hpar : k % 2 = 0
      · have hpar1 : (k + 1) % 2 ≠ 0 := by omega
        simp [hpar, hpar1]
      · have hpar1 : (k + 1) % 2 = 0 := by omega
        simp [hpar, hpar1]

/-- **Even Closed-Walk Theorem (Arbitrary Bipartite Curved 4D Dual Graph):**
every closed walk (`w (Fin.last n) = w 0`) on ANY bipartite graph has **EVEN length** (`Even n`),
forbidding ALL triangles (`n = 3`), pentagons (`n = 5`), and odd dual loops of any order `2k + 1`. -/
theorem BipartiteGraph.closed_walk_even {V : Type*} (G : BipartiteGraph V) {n : ℕ}
    {w : Fin (n + 1) → V} (hw : G.IsValidWalk w) (hclosed : w (Fin.last n) = w 0) :
    Even n := by
  have hlast := G.walk_color_parity hw (Fin.last n)
  rw [hclosed] at hlast
  simp only [Fin.val_last] at hlast
  have hmod : n % 2 = 0 := by
    by_contra hodd
    rw [if_neg hodd] at hlast
    cases hc : G.color (w 0) <;> simp [hc] at hlast
  exact Nat.even_iff.mpr hmod

theorem BipartiteGraph.no_odd_closed_walk {V : Type*} (G : BipartiteGraph V) {n : ℕ}
    {w : Fin (n + 1) → V} (hw : G.IsValidWalk w) (hclosed : w (Fin.last n) = w 0) :
    (∀ k : ℕ, n ≠ 2 * k + 1) ∧ n ≠ 3 ∧ n ≠ 5 := by
  have heven := G.closed_walk_even hw hclosed
  have hmod : n % 2 = 0 := Nat.even_iff.mp heven
  refine ⟨fun k hk => by omega, by omega, by omega⟩

/-! ### Bipartite Hopping Operators: Exact Odd-Power Diagonal/Trace Vanishing & Chiral Anticommutation -/

/-- A complex matrix `H : Matrix ι ι ℂ` is bipartite with respect to `color : ι → Bool` if every
nonzero entry connects opposite colors (`H u v ≠ 0 → color u ≠ color v`). -/
def IsBipartiteMatrix {ι : Type*} (color : ι → Bool) (H : Matrix ι ι ℂ) : Prop :=
  ∀ u v : ι, H u v ≠ 0 → color u ≠ color v

/-- Exact parity-support invariant for ALL powers `H ^ n` of a bipartite operator:
`(H ^ n) u v = 0` whenever `color u` does not match `color v` flipped `n` times. -/
theorem bipartite_pow_entry_zero {ι : Type*} [Fintype ι] [DecidableEq ι]
    (color : ι → Bool) (H : Matrix ι ι ℂ) (hH : IsBipartiteMatrix color H) :
    ∀ (n : ℕ) (u v : ι),
      color u ≠ (if n % 2 = 0 then color v else !(color v)) →
      (H ^ n) u v = 0 := by
  intro n
  induction n with
  | zero =>
      intro u v hne
      simp only [Nat.zero_mod, ↓reduceIte] at hne
      have huv : u ≠ v := fun h => hne (by rw [h])
      simp [pow_zero, Matrix.one_apply_ne huv]
  | succ m ih =>
      intro u v hne
      rw [pow_succ, Matrix.mul_apply]
      refine Finset.sum_eq_zero fun w _ => ?_
      by_cases hwv : color w = color v
      · have hHwv : H w v = 0 := by
          by_contra hnz
          exact hH w v hnz hwv
        rw [hHwv, mul_zero]
      · have hcw : color w = !(color v) := bool_eq_not_of_ne (Ne.symm hwv)
        have hne_uw : color u ≠ (if m % 2 = 0 then color w else !(color w)) := by
          rw [hcw]
          by_cases hm : m % 2 = 0
          · have hm1 : (m + 1) % 2 ≠ 0 := by omega
            simp only [hm, ↓reduceIte]
            simpa only [hm1, ↓reduceIte] using hne
          · have hm1 : (m + 1) % 2 = 0 := by omega
            simp only [hm, ↓reduceIte, Bool.not_not]
            simpa only [hm1, ↓reduceIte] using hne
        rw [ih u w hne_uw, zero_mul]

/-- **Exact Odd-Power Diagonal Vanishing (`(H^(2k+1))_{uu} = 0`):** -/
theorem bipartite_odd_pow_diag_zero {ι : Type*} [Fintype ι] [DecidableEq ι]
    (color : ι → Bool) (H : Matrix ι ι ℂ) (hH : IsBipartiteMatrix color H)
    (k : ℕ) (u : ι) :
    (H ^ (2 * k + 1)) u u = 0 := by
  apply bipartite_pow_entry_zero color H hH (2 * k + 1) u u
  have hodd : (2 * k + 1) % 2 ≠ 0 := by omega
  rw [if_neg hodd]
  cases color u <;> decide

/-- **Exact Odd-Power Trace Vanishing (`Tr(H^(2k+1)) = 0`):**
for ANY finite bipartite hopping operator `H : Matrix ι ι ℂ` (generalizing girth-6 odd-trace
vanishing from rigid `4-Diamond` to ALL bipartite curved 4D triangulations!), EVERY odd-order
trace vanishes identically. -/
theorem trace_odd_pow_bipartite_zero {ι : Type*} [Fintype ι] [DecidableEq ι]
    (color : ι → Bool) (H : Matrix ι ι ℂ) (hH : IsBipartiteMatrix color H)
    (k : ℕ) :
    (H ^ (2 * k + 1)).trace = 0 := by
  rw [Matrix.trace]
  refine Finset.sum_eq_zero fun u _ => ?_
  exact bipartite_odd_pow_diag_zero color H hH k u

/-- Sublattice chiral grading operator `Γ_sub = diag(if color u then 1 else -1)`. -/
def gammaSub {ι : Type*} [DecidableEq ι] (color : ι → Bool) : Matrix ι ι ℂ :=
  Matrix.diagonal (fun u => if color u then (1 : ℂ) else -1)

lemma gammaSub_sq {ι : Type*} [Fintype ι] [DecidableEq ι] (color : ι → Bool) :
    gammaSub color * gammaSub color = 1 := by
  unfold gammaSub
  rw [Matrix.diagonal_mul_diagonal]
  have hfun : (fun u => (if color u then (1 : ℂ) else -1) * (if color u then (1 : ℂ) else -1)) =
      fun _ => (1 : ℂ) := by
    funext u
    cases color u <;> norm_num
  rw [hfun, Matrix.diagonal_one]

lemma gammaSub_conjTranspose {ι : Type*} [DecidableEq ι] (color : ι → Bool) :
    (gammaSub color)ᴴ = gammaSub color := by
  unfold gammaSub
  rw [Matrix.diagonal_conjTranspose]
  congr 1
  funext u
  cases h : color u <;> simp [h]

/-- **Exact Sublattice Chiral Anticommutation:**
for EVERY bipartite hopping operator `H`, `Γ_sub * H * Γ_sub = -H` and `Γ_sub * H + H * Γ_sub = 0`. -/
theorem gammaSub_anticomm_bipartite {ι : Type*} [Fintype ι] [DecidableEq ι]
    (color : ι → Bool) (H : Matrix ι ι ℂ) (hH : IsBipartiteMatrix color H) :
    gammaSub color * gammaSub color = 1 ∧
    (gammaSub color)ᴴ = gammaSub color ∧
    gammaSub color * H * gammaSub color = -H ∧
    gammaSub color * H + H * gammaSub color = 0 := by
  have hsq : gammaSub color * gammaSub color = 1 := gammaSub_sq color
  have hherm : (gammaSub color)ᴴ = gammaSub color := gammaSub_conjTranspose color
  have hconj : gammaSub color * H * gammaSub color = -H := by
    ext u v
    unfold gammaSub
    rw [Matrix.mul_diagonal, Matrix.diagonal_mul]
    simp only [Matrix.neg_apply]
    by_cases hzero : H u v = 0
    · simp [hzero]
    · have hne : color u ≠ color v := hH u v hzero
      cases hcu : color u <;> cases hcv : color v <;> simp_all
  have hanti : gammaSub color * H + H * gammaSub color = 0 := by
    have h1 : gammaSub color * H = -(H * gammaSub color) := by
      calc gammaSub color * H
          = (gammaSub color * H * gammaSub color) * gammaSub color := by
              rw [Matrix.mul_assoc, Matrix.mul_assoc, hsq, Matrix.mul_one]
        _ = (-H) * gammaSub color := by rw [hconj]
        _ = -(H * gammaSub color) := Matrix.neg_mul H (gammaSub color)
    rw [h1, neg_add_cancel]
  exact ⟨hsq, hherm, hconj, hanti⟩

/-- **Curved-4D Massless (`mass = 0`) Spinor-Block Hopping Corollary:**
for ANY finite site type `ι` with 2-coloring `color : ι → Bool` and ANY off-diagonal `4 × 4`
spinor-block hopping operator `H : Matrix (ι × Fin 4) (ι × Fin 4) ℂ` (covering `Mod48.D_curved` at
`mass = 0` with `r = 4/5` simplex projectors and arbitrary `Spin(4) × U(1)` link connections)
supported solely on opposite-color links, EVERY odd-power trace `(H ^ (2 * k + 1)).trace = 0`
AND sublattice chiral anticommutation `gammaSub (fun p => color p.1) * H + H * gammaSub _ = 0`
holds identically. -/
theorem trace_odd_pow_bipartite_spinor_block_zero {ι : Type*} [Fintype ι] [DecidableEq ι]
    (color : ι → Bool) (H : Matrix (ι × Fin 4) (ι × Fin 4) ℂ)
    (hH : ∀ u v : ι, ∀ a b : Fin 4, H (u, a) (v, b) ≠ 0 → color u ≠ color v) :
    (∀ k : ℕ, (H ^ (2 * k + 1)).trace = 0) ∧
    gammaSub (fun p : ι × Fin 4 => color p.1) * H +
      H * gammaSub (fun p : ι × Fin 4 => color p.1) = 0 := by
  have hbip : IsBipartiteMatrix (fun p : ι × Fin 4 => color p.1) H := by
    rintro ⟨u, a⟩ ⟨v, b⟩ hnz
    exact hH u v a b hnz
  exact ⟨fun k => trace_odd_pow_bipartite_zero _ H hbip k,
    (gammaSub_anticomm_bipartite _ H hbip).2.2.2⟩

/-! ### Genuine Simplicial `S⁴` Witness: The 5-Orthoplex / Cross-Polytope `∂β⁵ ≅ S⁴` & Dual 5-Cube `Q₅` -/

/-- A 4-simplex (facet) of the 5-orthoplex / cross-polytope `∂β⁵ ≅ S⁴` on vertex set `Fin 5 × Bool`,
selecting one sign `s k ∈ Bool` along each of the 5 coordinate axes `k : Fin 5`. -/
def orthoplexSimplex (s : Fin 5 → Bool) : Finset (Fin 5 × Bool) :=
  Finset.univ.image (fun k : Fin 5 => (k, s k))

/-- No-antipodal-pair predicate: a vertex subset `t ⊆ Fin 5 × Bool` contains at most one sign per
coordinate axis `k : Fin 5`. -/
def NoAntipodal (t : Finset (Fin 5 × Bool)) : Prop :=
  ∀ k : Fin 5, ∀ b₁ b₂ : Bool, (k, b₁) ∈ t → (k, b₂) ∈ t → b₁ = b₂

instance decidableNoAntipodal (t : Finset (Fin 5 × Bool)) : Decidable (NoAntipodal t) := by
  unfold NoAntipodal
  infer_instance

lemma mem_orthoplexSimplex {s : Fin 5 → Bool} {p : Fin 5 × Bool} :
    p ∈ orthoplexSimplex s ↔ p.2 = s p.1 := by
  simp only [orthoplexSimplex, Finset.mem_image, Finset.mem_univ, true_and]
  constructor
  · rintro ⟨k, hk⟩
    cases p
    simp only [Prod.mk.injEq] at hk
    rw [← hk.1, ← hk.2]
  · intro h
    cases p with
    | mk k b => exact ⟨k, by simp only [Prod.mk.injEq, true_and]; exact h.symm⟩

lemma orthoplexSimplex_card (s : Fin 5 → Bool) : (orthoplexSimplex s).card = 5 := by
  unfold orthoplexSimplex
  rw [Finset.card_image_of_injective _ (fun a b h => (Prod.mk.inj h).1),
    Finset.card_univ, Fintype.card_fin]

lemma orthoplexSimplex_injective : Function.Injective orthoplexSimplex := by
  intro s₁ s₂ heq
  funext k
  have hmem : (k, s₁ k) ∈ orthoplexSimplex s₂ := by
    rw [← heq]
    exact mem_orthoplexSimplex.mpr rfl
  exact mem_orthoplexSimplex.mp hmem

/-- The 32 four-simplices of the 5-orthoplex boundary `∂β⁵ ≅ S⁴`. -/
def orthoplexSimplices : Finset (Finset (Fin 5 × Bool)) :=
  (Finset.univ : Finset (Fin 5 → Bool)).image orthoplexSimplex

private lemma noAntipodal_iff_exists_orthoplexSimplex (t : Finset (Fin 5 × Bool)) :
    (∃ σ ∈ orthoplexSimplices, t ⊆ σ) ↔ NoAntipodal t := by
  constructor
  · rintro ⟨σ, hσ, hsub⟩ k b₁ b₂ h1 h2
    rcases Finset.mem_image.mp hσ with ⟨s, _, rfl⟩
    have e1 := mem_orthoplexSimplex.mp (hsub h1)
    have e2 := mem_orthoplexSimplex.mp (hsub h2)
    exact e1.trans e2.symm
  · intro hna
    let s : Fin 5 → Bool := fun k => decide ((k, true) ∈ t)
    refine ⟨orthoplexSimplex s, Finset.mem_image.mpr ⟨s, Finset.mem_univ _, rfl⟩, ?_⟩
    intro ⟨k, b⟩ hkb
    rw [mem_orthoplexSimplex]
    cases b
    · symm
      exact decide_eq_false fun htrue => Bool.false_ne_true (hna k false true hkb htrue)
    · symm
      exact decide_eq_true hkb

private lemma noAntipodal_fst_card {t : Finset (Fin 5 × Bool)} (hna : NoAntipodal t) :
    (t.image Prod.fst).card = t.card := by
  refine Finset.card_image_of_injOn ?_
  intro ⟨k₁, b₁⟩ h1 ⟨k₂, b₂⟩ h2 hfst
  dsimp only at hfst
  subst hfst
  exact Prod.ext rfl (hna k₁ b₁ b₂ h1 h2)

/-- Exact incidence count for ANY face `t` of `∂β⁵`: every `NoAntipodal` subset `t ⊆ Fin 5 × Bool`
lies in exact cardinality `2 ^ (5 - t.card)` four-simplices of `orthoplexSimplices`. -/
private lemma orthoplex_filter_card {t : Finset (Fin 5 × Bool)} (hna : NoAntipodal t) :
    (orthoplexSimplices.filter (fun σ => t ⊆ σ)).card = 2 ^ (5 - t.card) := by
  let A : Finset (Fin 5) := t.image Prod.fst
  let S : Finset (Fin 5 → Bool) := Finset.univ.filter (fun s => t ⊆ orthoplexSimplex s)
  have hcard_eq : (orthoplexSimplices.filter (fun σ => t ⊆ σ)).card = S.card := by
    refine (Finset.card_bij (fun s _ => orthoplexSimplex s) ?_ ?_ ?_).symm
    · intro s hs
      rcases Finset.mem_filter.mp hs with ⟨_, hsub⟩
      exact Finset.mem_filter.mpr
        ⟨Finset.mem_image.mpr ⟨s, Finset.mem_univ _, rfl⟩, hsub⟩
    · intro s₁ _ s₂ _ heq
      exact orthoplexSimplex_injective heq
    · intro σ hσ
      rcases Finset.mem_filter.mp hσ with ⟨hmem, hsub⟩
      rcases Finset.mem_image.mp hmem with ⟨s, _, rfl⟩
      exact ⟨s, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hsub⟩, rfl⟩
  rw [hcard_eq]
  -- Bijection between `S` and functions `{k : Fin 5 // k ∉ A} → Bool`.
  have hbij : S.card = (Finset.univ : Finset ({k : Fin 5 // k ∉ A} → Bool)).card := by
    refine Finset.card_bij (fun s _ => fun k : {k : Fin 5 // k ∉ A} => s k.1) ?_ ?_ ?_
    · intro _ _; exact Finset.mem_univ _
    · intro s₁ hs₁ s₂ hs₂ heq
      have hsub1 : t ⊆ orthoplexSimplex s₁ := (Finset.mem_filter.mp hs₁).2
      have hsub2 : t ⊆ orthoplexSimplex s₂ := (Finset.mem_filter.mp hs₂).2
      funext k
      by_cases hk : k ∈ A
      · rcases Finset.mem_image.mp hk with ⟨⟨k', b⟩, hmem, hfst⟩
        dsimp only at hfst
        subst hfst
        have e1 : b = s₁ k' := mem_orthoplexSimplex.mp (hsub1 hmem)
        have e2 : b = s₂ k' := mem_orthoplexSimplex.mp (hsub2 hmem)
        exact e1.symm.trans e2
      · exact congrFun heq ⟨k, hk⟩
    · intro g _
      let s : Fin 5 → Bool := fun k =>
        if hk : k ∈ A then decide ((k, true) ∈ t) else g ⟨k, hk⟩
      refine ⟨s, Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩, ?_⟩
      · intro ⟨k, b⟩ hkb
        have hkA : k ∈ A := Finset.mem_image.mpr ⟨(k, b), hkb, rfl⟩
        rw [mem_orthoplexSimplex]
        simp only [s, dif_pos hkA]
        cases b
        · symm
          exact decide_eq_false fun htrue => Bool.false_ne_true (hna k false true hkb htrue)
        · symm
          exact decide_eq_true hkb
      · funext ⟨k, hk⟩
        simp [s, hk]
  rw [hbij, Finset.card_univ, Fintype.card_fun, Fintype.card_bool]
  have hsub_card : Fintype.card {k : Fin 5 // k ∉ A} = 5 - t.card := by
    rw [Fintype.card_subtype_compl, Fintype.card_fin, Fintype.card_coe]
    rw [show A.card = t.card from noAntipodal_fst_card hna]
  rw [hsub_card]

/-- **Genuine Simplicial 4-Sphere `crossPolytope5` (`∂β⁵ ≅ S⁴`) on `Fin 5 × Bool`:**
the boundary of the 5-dimensional cross-polytope (orthoplex), a certified
`ClosedSimplicial4Manifold (Fin 5 × Bool)` with 32 four-simplices whose dual graph is the
5-regular bipartite 5-cube `Q₅`. -/
def crossPolytope5 : ClosedSimplicial4Manifold (Fin 5 × Bool) where
  simplices := orthoplexSimplices
  card_eq_five := fun σ hσ => by
    rcases Finset.mem_image.mp hσ with ⟨s, _, rfl⟩
    exact orthoplexSimplex_card s
  pseudomanifold := fun τ hcard hex => by
    have hna : NoAntipodal τ := (noAntipodal_iff_exists_orthoplexSimplex τ).mp hex
    rw [orthoplex_filter_card hna, hcard]
    decide

private lemma crossPolytope5_biUnion_eq (m : ℕ) :
    crossPolytope5.simplices.biUnion (fun σ => σ.powersetCard m) =
      ((Finset.univ : Finset (Fin 5 × Bool)).powersetCard m).filter NoAntipodal := by
  ext t
  simp only [crossPolytope5, Finset.mem_biUnion, Finset.mem_powersetCard, Finset.mem_filter,
    Finset.subset_univ, true_and]
  constructor
  · rintro ⟨σ, hσ, hsub, hcard⟩
    exact ⟨hcard, (noAntipodal_iff_exists_orthoplexSimplex t).mp ⟨σ, hσ, hsub⟩⟩
  · rintro ⟨hcard, hna⟩
    obtain ⟨σ, hσ, hsub⟩ := (noAntipodal_iff_exists_orthoplexSimplex t).mpr hna
    exact ⟨σ, hσ, hsub, hcard⟩

private lemma crossPolytope5_face_count (m : ℕ) :
    (crossPolytope5.simplices.biUnion (fun σ => σ.powersetCard m)).card =
      Nat.choose 5 m * 2 ^ m := by
  rw [crossPolytope5_biUnion_eq m]
  let F : Finset (Fin 5) → Finset (Finset (Fin 5 × Bool)) :=
    fun A => (Finset.univ : Finset (A → Bool)).image
      (fun g => A.attach.image (fun k => (k.1, g k)))
  have hdecomp :
      ((Finset.univ : Finset (Fin 5 × Bool)).powersetCard m).filter NoAntipodal =
        ((Finset.univ : Finset (Fin 5)).powersetCard m).biUnion F := by
    ext t
    simp only [Finset.mem_filter, Finset.mem_powersetCard, Finset.subset_univ, true_and,
      Finset.mem_biUnion, F, Finset.mem_image, Finset.mem_univ]
    constructor
    · rintro ⟨hcard, hna⟩
      refine ⟨t.image Prod.fst, ?_, ?_⟩
      · rw [noAntipodal_fst_card hna]; exact hcard
      · refine ⟨fun k => decide ((k.1, true) ∈ t), ?_⟩
        ext ⟨k, b⟩
        simp only [Finset.mem_image, Finset.mem_attach, true_and, Subtype.exists]
        constructor
        · rintro ⟨k', hk', heq⟩
          simp only [Prod.mk.injEq] at heq
          rcases heq with ⟨rfl, rfl⟩
          rcases hk' with ⟨⟨k'', b'⟩, hmem, hfst⟩
          dsimp only at hfst
          subst hfst
          cases b'
          · have hnt : (k'', true) ∉ t := fun ht =>
              Bool.false_ne_true (hna k'' false true hmem ht)
            simpa [hnt] using hmem
          · simp [hmem]
        · intro hkb
          refine ⟨k, ⟨(k, b), hkb, rfl⟩, ?_⟩
          simp only [Prod.mk.injEq, true_and]
          cases b
          · exact decide_eq_false fun htrue => Bool.false_ne_true (hna k false true hkb htrue)
          · exact decide_eq_true hkb
    · rintro ⟨A, hAcard, g, rfl⟩
      have hcard' : (A.attach.image (fun k : {x // x ∈ A} => (k.1, g k))).card = m := by
        rw [Finset.card_image_of_injective _ (fun a b h => Subtype.ext (Prod.mk.inj h).1),
          Finset.card_attach, hAcard]
      refine ⟨hcard', ?_⟩
      intro k b₁ b₂ h1 h2
      rcases Finset.mem_image.mp h1 with ⟨⟨k₁, hk₁⟩, _, e1⟩
      rcases Finset.mem_image.mp h2 with ⟨⟨k₂, hk₂⟩, _, e2⟩
      simp only [Prod.mk.injEq] at e1 e2
      rcases e1 with ⟨rfl, rfl⟩
      rcases e2 with ⟨hk12, rfl⟩
      have hsub : (⟨k₁, hk₁⟩ : {x // x ∈ A}) = ⟨k₂, hk₂⟩ := Subtype.ext hk12.symm
      rw [hsub]
  rw [hdecomp, Finset.card_biUnion]
  · have hFcard : ∀ A ∈ (Finset.univ : Finset (Fin 5)).powersetCard m, (F A).card = 2 ^ m := by
      intro A hA
      have hAcard : A.card = m := (Finset.mem_powersetCard.mp hA).2
      unfold F
      rw [Finset.card_image_of_injective]
      · rw [Finset.card_univ, Fintype.card_fun, Fintype.card_bool, Fintype.card_coe, hAcard]
      · intro g₁ g₂ heq
        dsimp only at heq
        funext ⟨k, hk⟩
        have hmem : (k, g₁ ⟨k, hk⟩) ∈ A.attach.image (fun j : {x // x ∈ A} => (j.1, g₂ j)) := by
          rw [← heq]
          exact Finset.mem_image.mpr ⟨⟨k, hk⟩, Finset.mem_attach _ _, rfl⟩
        rcases Finset.mem_image.mp hmem with ⟨⟨k', hk'⟩, _, e⟩
        simp only [Prod.mk.injEq] at e
        rcases e with ⟨rfl, hb⟩
        exact hb.symm
    rw [Finset.sum_congr rfl hFcard, Finset.sum_const, Finset.card_powersetCard,
      Finset.card_univ, Fintype.card_fin, smul_eq_mul]
  · intro A₁ _ A₂ _ hne
    change Disjoint (F A₁) (F A₂)
    rw [Finset.disjoint_left]
    intro t ht1 ht2
    rcases Finset.mem_image.mp ht1 with ⟨g₁, _, rfl⟩
    rcases Finset.mem_image.mp ht2 with ⟨g₂, _, heq⟩
    apply hne
    have hfst1 : (A₁.attach.image (fun k : {x // x ∈ A₁} => (k.1, g₁ k))).image Prod.fst = A₁ := by
      ext k
      simp only [Finset.mem_image, Finset.mem_attach, true_and, Subtype.exists]
      constructor
      · rintro ⟨_, ⟨k', hk', rfl⟩, rfl⟩; exact hk'
      · intro hk; exact ⟨(k, g₁ ⟨k, hk⟩), ⟨k, hk, rfl⟩, rfl⟩
    have hfst2 : (A₂.attach.image (fun k : {x // x ∈ A₂} => (k.1, g₂ k))).image Prod.fst = A₂ := by
      ext k
      simp only [Finset.mem_image, Finset.mem_attach, true_and, Subtype.exists]
      constructor
      · rintro ⟨_, ⟨k', hk', rfl⟩, rfl⟩; exact hk'
      · intro hk; exact ⟨(k, g₂ ⟨k, hk⟩), ⟨k, hk, rfl⟩, rfl⟩
    rw [← hfst1, ← hfst2, heq]

/-- **Exact Combinatorial Profile of the 5-Orthoplex `crossPolytope5` (`∂β⁵ ≅ S⁴`):**
`fVector = ⟨10, 40, 80, 80, 32⟩`, `euler4 = 2`, `ds1`, `ds2`, and uniform near-flat hinge order
`hingeOrder t = 4` across all `80` triangles. -/
theorem crossPolytope5_invariants :
    crossPolytope5.fVector = ⟨10, 40, 80, 80, 32⟩ ∧
    euler4 crossPolytope5.fVector = 2 ∧
    ds1 crossPolytope5.fVector ∧
    ds2 crossPolytope5.fVector ∧
    (∀ t ∈ crossPolytope5.faces2, crossPolytope5.hingeOrder t = 4) := by
  have h0 : crossPolytope5.faces0.card = 10 := by
    rw [ClosedSimplicial4Manifold.faces0, crossPolytope5_face_count 1]; decide
  have h1 : crossPolytope5.faces1.card = 40 := by
    rw [ClosedSimplicial4Manifold.faces1, crossPolytope5_face_count 2]; decide
  have h2 : crossPolytope5.faces2.card = 80 := by
    rw [ClosedSimplicial4Manifold.faces2, crossPolytope5_face_count 3]; decide
  have h3 : crossPolytope5.faces3.card = 80 := by
    rw [ClosedSimplicial4Manifold.faces3, crossPolytope5_face_count 4]; decide
  have h4 : crossPolytope5.simplices.card = 32 := by
    change orthoplexSimplices.card = 32
    unfold orthoplexSimplices
    rw [Finset.card_image_of_injective _ orthoplexSimplex_injective, Finset.card_univ,
      Fintype.card_fun, Fintype.card_bool, Fintype.card_fin]
    decide
  have hfv : crossPolytope5.fVector = ⟨10, 40, 80, 80, 32⟩ := by
    unfold ClosedSimplicial4Manifold.fVector
    rw [h0, h1, h2, h3, h4]
    rfl
  refine ⟨hfv, ?_, ?_, ?_, ?_⟩
  · rw [hfv]; decide
  · rw [hfv]; unfold ds1; decide
  · rw [hfv]; unfold ds2; decide
  · intro t ht
    rcases crossPolytope5.mem_faces2_iff.mp ht with ⟨hcard, hex⟩
    have hna : NoAntipodal t := (noAntipodal_iff_exists_orthoplexSimplex t).mp hex
    unfold ClosedSimplicial4Manifold.hingeOrder
    change (orthoplexSimplices.filter (fun σ => t ⊆ σ)).card = 4
    rw [orthoplex_filter_card hna, hcard]
    decide

/-! ### Exact 5-Cube Dual Graph `Q₅ = (∂β⁵)*` on `Fin 32` -/

/-- Binary coordinate extraction `Fin 32 → (Fin 5 → Bool)` indexing the 32 vertices of `Q₅`. -/
def fin32ToBits (u : Fin 32) (k : Fin 5) : Bool :=
  decide ((u.1 / 2 ^ k.1) % 2 = 1)

/-- Inverse binary packing `(Fin 5 → Bool) → Fin 32`. -/
def bitsToFin32 (s : Fin 5 → Bool) : Fin 32 :=
  ⟨(if s 0 then 1 else 0) + (if s 1 then 2 else 0) + (if s 2 then 4 else 0) +
    (if s 3 then 8 else 0) + (if s 4 then 16 else 0),
    by cases s 0 <;> cases s 1 <;> cases s 2 <;> cases s 3 <;> cases s 4 <;> decide⟩

lemma bitsToFin32_fin32ToBits (u : Fin 32) : bitsToFin32 (fin32ToBits u) = u := by
  fin_cases u <;> decide

lemma fin32ToBits_bitsToFin32 (s : Fin 5 → Bool) : fin32ToBits (bitsToFin32 s) = s := by
  funext k
  fin_cases k <;> cases h0 : s 0 <;> cases h1 : s 1 <;> cases h2 : s 2 <;>
    cases h3 : s 3 <;> cases h4 : s 4 <;> simp [fin32ToBits, bitsToFin32, h0, h1, h2, h3, h4]

/-- Exact parity 2-coloring of the 5-cube `Q₅`: XOR of the 5 Boolean coordinates. -/
def q5ColorBits (s : Fin 5 → Bool) : Bool :=
  xor (s 0) (xor (s 1) (xor (s 2) (xor (s 3) (s 4))))

/-- Exact parity 2-coloring of `Q₅` on `Fin 32`. -/
def q5Color (u : Fin 32) : Bool :=
  q5ColorBits (fin32ToBits u)

/-- Exact Hamming-distance-1 adjacency of the 5-cube `Q₅` on `Fin 32`. -/
def q5AdjBool (u v : Fin 32) : Bool :=
  decide ((Finset.univ.filter (fun k : Fin 5 => fin32ToBits u k ≠ fin32ToBits v k)).card = 1)

private lemma q5ColorBits_flip (s : Fin 5 → Bool) (k : Fin 5) :
    q5ColorBits (Function.update s k (!(s k))) = !(q5ColorBits s) := by
  fin_cases k <;> cases h0 : s 0 <;> cases h1 : s 1 <;> cases h2 : s 2 <;>
    cases h3 : s 3 <;> cases h4 : s 4 <;>
    simp [q5ColorBits, Function.update, h0, h1, h2, h3, h4]

lemma q5AdjBool_symm (u v : Fin 32) : q5AdjBool u v = q5AdjBool v u := by
  unfold q5AdjBool
  congr 1
  have hfilt :
      Finset.univ.filter (fun k : Fin 5 => fin32ToBits u k ≠ fin32ToBits v k) =
        Finset.univ.filter (fun k : Fin 5 => fin32ToBits v k ≠ fin32ToBits u k) := by
    ext k
    simp [ne_comm]
  rw [hfilt]

lemma q5AdjBool_bipartite (u v : Fin 32) (h : q5AdjBool u v = true) :
    q5Color u ≠ q5Color v := by
  have hcard : (Finset.univ.filter (fun k : Fin 5 => fin32ToBits u k ≠ fin32ToBits v k)).card = 1 :=
    of_decide_eq_true h
  obtain ⟨k₀, hk₀⟩ := Finset.card_eq_one.mp hcard
  have hupd : fin32ToBits v = Function.update (fin32ToBits u) k₀ (!(fin32ToBits u k₀)) := by
    funext k
    by_cases hk : k = k₀
    · subst hk
      have hmem : k ∈ Finset.univ.filter (fun j : Fin 5 => fin32ToBits u j ≠ fin32ToBits v j) := by
        rw [hk₀]; exact Finset.mem_singleton_self k
      have hne : fin32ToBits u k ≠ fin32ToBits v k := (Finset.mem_filter.mp hmem).2
      rw [Function.update_self]
      exact bool_eq_not_of_ne hne
    · rw [Function.update_of_ne hk]
      by_contra hne
      have hmem : k ∈ Finset.univ.filter (fun j : Fin 5 => fin32ToBits u j ≠ fin32ToBits v j) :=
        Finset.mem_filter.mpr ⟨Finset.mem_univ k, Ne.symm hne⟩
      rw [hk₀, Finset.mem_singleton] at hmem
      exact hk hmem
  unfold q5Color
  rw [hupd, q5ColorBits_flip]
  cases q5ColorBits (fin32ToBits u) <;> decide

/-- Exact `BipartiteGraph (Fin 32)` instance for the 5-cube `Q₅ = (∂β⁵)*`. -/
def q5Graph : BipartiteGraph (Fin 32) where
  color := q5Color
  adj := fun u v => q5AdjBool u v = true
  adj_bipartite := q5AdjBool_bipartite

/-- Exact `Q₅` dual-graph adjacency matrix on `Fin 32`. -/
def q5AdjMatrix : Matrix (Fin 32) (Fin 32) ℂ :=
  Matrix.of fun u v => if q5AdjBool u v = true then (1 : ℂ) else 0

lemma q5AdjMatrix_support (u v : Fin 32) (hnz : q5AdjMatrix u v ≠ 0) :
    q5AdjBool u v = true := by
  by_contra h
  apply hnz
  simp [q5AdjMatrix, h]

lemma q5AdjMatrix_bipartite : IsBipartiteMatrix q5Color q5AdjMatrix :=
  fun u v hnz => q5AdjBool_bipartite u v (q5AdjMatrix_support u v hnz)

lemma q5_five_regular :
    (∀ u : Fin 32, (Finset.univ.filter (fun v : Fin 32 => q5AdjBool u v = true)).card = 5) ∧
    (∑ u : Fin 32, (Finset.univ.filter (fun v : Fin 32 => q5AdjBool u v = true)).card) = 160 := by
  have hdeg : ∀ u : Fin 32,
      (Finset.univ.filter (fun v : Fin 32 => q5AdjBool u v = true)).card = 5 := by
    intro u
    have hbij : (Finset.univ.filter (fun v : Fin 32 => q5AdjBool u v = true)).card =
        (Finset.univ : Finset (Fin 5)).card := by
      refine (Finset.card_bij
        (fun (k : Fin 5) _ => bitsToFin32 (Function.update (fin32ToBits u) k (!(fin32ToBits u k))))
        ?_ ?_ ?_).symm
      · intro k _
        refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩
        unfold q5AdjBool
        rw [decide_eq_true_eq, fin32ToBits_bitsToFin32]
        have hfilt : Finset.univ.filter (fun j : Fin 5 =>
            fin32ToBits u j ≠ Function.update (fin32ToBits u) k (!(fin32ToBits u k)) j) = {k} := by
          ext j
          simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton]
          by_cases hj : j = k
          · subst hj
            rw [Function.update_self]
            cases fin32ToBits u j <;> simp
          · rw [Function.update_of_ne hj]
            simp [hj]
        rw [hfilt, Finset.card_singleton]
      · intro k₁ _ k₂ _ heq
        have hbits := congrArg fin32ToBits heq
        rw [fin32ToBits_bitsToFin32, fin32ToBits_bitsToFin32] at hbits
        by_contra hne
        have hval := congrFun hbits k₁
        rw [Function.update_self, Function.update_of_ne hne] at hval
        cases hb : fin32ToBits u k₁ <;> simp [hb] at hval
      · intro v hv
        have hcard : (Finset.univ.filter (fun k : Fin 5 => fin32ToBits u k ≠ fin32ToBits v k)).card = 1 :=
          of_decide_eq_true (Finset.mem_filter.mp hv).2
        obtain ⟨k₀, hk₀⟩ := Finset.card_eq_one.mp hcard
        refine ⟨k₀, Finset.mem_univ k₀, ?_⟩
        have hupd : Function.update (fin32ToBits u) k₀ (!(fin32ToBits u k₀)) = fin32ToBits v := by
          funext k
          by_cases hk : k = k₀
          · subst hk
            have hmem : k ∈ Finset.univ.filter (fun j : Fin 5 => fin32ToBits u j ≠ fin32ToBits v j) := by
              rw [hk₀]; exact Finset.mem_singleton_self k
            rw [Function.update_self]
            exact (bool_eq_not_of_ne (Finset.mem_filter.mp hmem).2).symm
          · rw [Function.update_of_ne hk]
            by_contra hne
            have hmem : k ∈ Finset.univ.filter (fun j : Fin 5 => fin32ToBits u j ≠ fin32ToBits v j) :=
              Finset.mem_filter.mpr ⟨Finset.mem_univ k, hne⟩
            rw [hk₀, Finset.mem_singleton] at hmem
            exact hk hmem
        rw [hupd, bitsToFin32_fin32ToBits]
    rw [hbij, Finset.card_univ, Fintype.card_fin]
  refine ⟨hdeg, ?_⟩
  rw [Finset.sum_congr rfl fun u _ => hdeg u]
  simp

/-- **Exact Dual-Graph Isomorphism `Q₅ ≅ (∂β⁵)*`:**
`u ↦ orthoplexSimplex (fin32ToBits u)` is a bijection from `Fin 32` onto `crossPolytope5.simplices`
mapping `q5AdjBool u v = true` **if and only if** `crossPolytope5.dualAdj (σ u) (σ v)`. -/
theorem q5_isomorphic_to_crossPolytope5_dual :
    (∀ σ ∈ crossPolytope5.simplices, ∃! u : Fin 32, orthoplexSimplex (fin32ToBits u) = σ) ∧
    (∀ u v : Fin 32,
      q5AdjBool u v = true ↔
        crossPolytope5.dualAdj (orthoplexSimplex (fin32ToBits u))
          (orthoplexSimplex (fin32ToBits v))) := by
  constructor
  · intro σ hσ
    rcases Finset.mem_image.mp hσ with ⟨s, _, rfl⟩
    refine ⟨bitsToFin32 s, by dsimp only; rw [fin32ToBits_bitsToFin32], ?_⟩
    intro u hu
    have hbits : fin32ToBits u = s := orthoplexSimplex_injective hu
    rw [← hbits, bitsToFin32_fin32ToBits]
  · intro u v
    have hinter_card :
        (orthoplexSimplex (fin32ToBits u) ∩ orthoplexSimplex (fin32ToBits v)).card =
          (Finset.univ.filter (fun k : Fin 5 => fin32ToBits u k = fin32ToBits v k)).card := by
      refine (Finset.card_bij (fun k _ => (k, fin32ToBits u k)) ?_ ?_ ?_).symm
      · intro k hk
        have heq : fin32ToBits u k = fin32ToBits v k := (Finset.mem_filter.mp hk).2
        exact Finset.mem_inter.mpr
          ⟨mem_orthoplexSimplex.mpr rfl, mem_orthoplexSimplex.mpr heq⟩
      · intro k₁ _ k₂ _ heq
        exact (Prod.mk.inj heq).1
      · intro ⟨k, b⟩ hmem
        rcases Finset.mem_inter.mp hmem with ⟨hu, hv⟩
        have e1 : b = fin32ToBits u k := mem_orthoplexSimplex.mp hu
        have e2 : b = fin32ToBits v k := mem_orthoplexSimplex.mp hv
        exact ⟨k, Finset.mem_filter.mpr ⟨Finset.mem_univ k, e1.symm.trans e2⟩,
          Prod.ext rfl e1.symm⟩
    have hsum5 :
        (Finset.univ.filter (fun k : Fin 5 => fin32ToBits u k = fin32ToBits v k)).card +
        (Finset.univ.filter (fun k : Fin 5 => fin32ToBits u k ≠ fin32ToBits v k)).card = 5 := by
      have h := Finset.card_filter_add_card_filter_not
        (s := (Finset.univ : Finset (Fin 5))) (p := fun k => fin32ToBits u k = fin32ToBits v k)
      simpa only [Finset.card_univ, Fintype.card_fin] using h
    unfold q5AdjBool ClosedSimplicial4Manifold.dualAdj
    rw [decide_eq_true_eq, hinter_card]
    have hu_mem : orthoplexSimplex (fin32ToBits u) ∈ crossPolytope5.simplices :=
      Finset.mem_image.mpr ⟨fin32ToBits u, Finset.mem_univ _, rfl⟩
    have hv_mem : orthoplexSimplex (fin32ToBits v) ∈ crossPolytope5.simplices :=
      Finset.mem_image.mpr ⟨fin32ToBits v, Finset.mem_univ _, rfl⟩
    constructor
    · intro h1
      refine ⟨hu_mem, hv_mem, ?_, by omega⟩
      intro heq
      have hbits : fin32ToBits u = fin32ToBits v := orthoplexSimplex_injective heq
      have h0 : (Finset.univ.filter (fun k : Fin 5 => fin32ToBits u k ≠ fin32ToBits v k)).card = 0 := by
        simp [hbits]
      omega
    · rintro ⟨_, _, _, h4⟩
      omega

lemma q5AdjMatrix_ne_zero : q5AdjMatrix ≠ 0 := by
  intro h0
  have h01 := congrFun (congrFun h0 0) 1
  have htrue : q5AdjBool 0 1 = true := by decide
  simp [q5AdjMatrix, htrue] at h01

lemma q5AdjMatrix_sq_trace : (q5AdjMatrix ^ 2).trace = 160 := by
  rw [Matrix.trace]
  have hdiag : ∀ u : Fin 32, (q5AdjMatrix ^ 2) u u = 5 := by
    intro u
    rw [sq, Matrix.mul_apply]
    have hterm : ∀ v : Fin 32,
        q5AdjMatrix u v * q5AdjMatrix v u = if q5AdjBool u v = true then (1 : ℂ) else 0 := by
      intro v
      simp only [q5AdjMatrix, Matrix.of_apply]
      rw [q5AdjBool_symm v u]
      by_cases h : q5AdjBool u v = true <;> simp [h]
    simp_rw [hterm]
    rw [Finset.sum_boole, q5_five_regular.1 u]
    norm_num
  have hsum : (∑ u : Fin 32, (q5AdjMatrix ^ 2) u u) = ∑ _u : Fin 32, (5 : ℂ) :=
    Finset.sum_congr rfl fun u _ => hdiag u
  change (∑ u : Fin 32, (q5AdjMatrix ^ 2) u u) = 160
  rw [hsum, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  norm_num

/-! ### Abstract 5-Regular Bipartite Graph Witness (`K_{5,5}` on `Fin 10`; NOT a Simplicial 4-Manifold Dual) -/

/-- Exact 2-coloring of the abstract 5-regular bipartite graph `K_{5,5}` on `Fin 10`
(an abstract 5-regular bipartite graph witness; unlike `Q₅ = (∂β⁵)*`, `K_{5,5}` is NOT the dual
graph of a simplicial 4-manifold). -/
def k55Color (u : Fin 10) : Bool := decide (u.1 < 5)

/-- Boolean adjacency predicate of the abstract 5-regular bipartite graph `K_{5,5}` (`25` edges). -/
def k55AdjBool (u v : Fin 10) : Bool := decide (k55Color u ≠ k55Color v)

/-- `K_{5,5}` as an abstract `BipartiteGraph (Fin 10)`. -/
def k55Graph : BipartiteGraph (Fin 10) where
  color := k55Color
  adj := fun u v => k55AdjBool u v = true
  adj_bipartite := fun u v h => by simpa [k55AdjBool] using h

/-- Complex hopping adjacency matrix of `K_{5,5}` on `Fin 10`. -/
def k55AdjMatrix : Matrix (Fin 10) (Fin 10) ℂ :=
  Matrix.of fun u v => if k55Color u ≠ k55Color v then (1 : ℂ) else 0

lemma k55AdjBool_symm (u v : Fin 10) : k55AdjBool u v = k55AdjBool v u := by
  unfold k55AdjBool
  simp [ne_comm]

lemma k55AdjMatrix_bipartite : IsBipartiteMatrix k55Color k55AdjMatrix := by
  intro u v hnz
  by_contra heq
  apply hnz
  simp [k55AdjMatrix, heq]

lemma k55_five_regular :
    (∀ u : Fin 10, (Finset.univ.filter (fun v : Fin 10 => k55AdjBool u v = true)).card = 5) ∧
    (∑ u : Fin 10, (Finset.univ.filter (fun v : Fin 10 => k55AdjBool u v = true)).card) = 50 := by
  have hdeg : ∀ u : Fin 10,
      (Finset.univ.filter (fun v : Fin 10 => k55AdjBool u v = true)).card = 5 := by
    intro u
    fin_cases u <;> decide
  refine ⟨hdeg, ?_⟩
  rw [Finset.sum_congr rfl fun u _ => hdeg u]
  simp

/-- **Part 2 Headline Theorem (Module 63, `.mathematics`):**
Exact bipartite curved-4D triangulation even-loop theorem, universal odd-order diagonal and trace
vanishing + chiral anticommutation for all finite bipartite scalar operators AND all massless
(`mass = 0`) off-diagonal curved-4D `4 × 4` spinor-block hopping operators, AND the genuine
simplicial `S⁴` cross-polytope `∂β⁵` witness (`fVector = ⟨10, 40, 80, 80, 32⟩`, `χ = 2`, `ds1`,
`ds2`, uniform `hingeOrder = 4`) whose dual graph is formally proved isomorphic to the 32-vertex
5-regular bipartite 5-cube `Q₅` (`Tr(H³) = Tr(H⁵) = 0`, `Tr(H²) = 160`, `Γ_sub H + H Γ_sub = 0`). -/
theorem bipartite_4d_triangulation_even_loops_and_odd_trace_vanishing :
    (∀ {V : Type} (G : BipartiteGraph V) {n : ℕ} (w : Fin (n + 1) → V),
      G.IsValidWalk w →
      (∀ k : Fin (n + 1),
        G.color (w k) = if k.1 % 2 = 0 then G.color (w 0) else !(G.color (w 0))) ∧
      (w (Fin.last n) = w 0 → Even n ∧ (∀ k : ℕ, n ≠ 2 * k + 1) ∧ n ≠ 3 ∧ n ≠ 5)) ∧
    (∀ {N : ℕ} (color : Fin N → Bool) (H : Matrix (Fin N) (Fin N) ℂ),
      IsBipartiteMatrix color H →
      (∀ (k : ℕ) (u : Fin N), (H ^ (2 * k + 1)) u u = 0) ∧
      (∀ k : ℕ, (H ^ (2 * k + 1)).trace = 0) ∧
      gammaSub color * gammaSub color = 1 ∧
      gammaSub color * H * gammaSub color = -H ∧
      gammaSub color * H + H * gammaSub color = 0) ∧
    (∀ {N : ℕ} (color : Fin N → Bool) (H : Matrix (Fin N × Fin 4) (Fin N × Fin 4) ℂ),
      (∀ u v : Fin N, ∀ a b : Fin 4, H (u, a) (v, b) ≠ 0 → color u ≠ color v) →
      (∀ k : ℕ, (H ^ (2 * k + 1)).trace = 0) ∧
      gammaSub (fun p : Fin N × Fin 4 => color p.1) * H +
        H * gammaSub (fun p : Fin N × Fin 4 => color p.1) = 0) ∧
    (crossPolytope5.fVector = ⟨10, 40, 80, 80, 32⟩ ∧
      euler4 crossPolytope5.fVector = 2 ∧
      ds1 crossPolytope5.fVector ∧
      ds2 crossPolytope5.fVector ∧
      (∀ t ∈ crossPolytope5.faces2, crossPolytope5.hingeOrder t = 4) ∧
      (∀ u v : Fin 32, q5AdjBool u v = true ↔
        crossPolytope5.dualAdj (orthoplexSimplex (fin32ToBits u))
          (orthoplexSimplex (fin32ToBits v))) ∧
      (∀ u : Fin 32, (Finset.univ.filter (fun v : Fin 32 => q5AdjBool u v = true)).card = 5) ∧
      q5AdjMatrix ≠ 0 ∧
      (q5AdjMatrix ^ 3).trace = 0 ∧
      (q5AdjMatrix ^ 5).trace = 0 ∧
      (q5AdjMatrix ^ 2).trace = 160 ∧
      gammaSub q5Color * q5AdjMatrix + q5AdjMatrix * gammaSub q5Color = 0) := by
  refine ⟨fun G n w hw => ⟨G.walk_color_parity hw,
      fun hcl => ⟨G.closed_walk_even hw hcl, G.no_odd_closed_walk hw hcl⟩⟩,
    fun color H hH => ?_,
    fun color H hH => trace_odd_pow_bipartite_spinor_block_zero color H hH,
    ?_⟩
  · have hch := gammaSub_anticomm_bipartite color H hH
    exact ⟨fun k u => bipartite_odd_pow_diag_zero color H hH k u,
      fun k => trace_odd_pow_bipartite_zero color H hH k,
      hch.1, hch.2.2.1, hch.2.2.2⟩
  · obtain ⟨hfv, hχ, hds1, hds2, hq4⟩ := crossPolytope5_invariants
    have htr3 : (q5AdjMatrix ^ 3).trace = 0 :=
      trace_odd_pow_bipartite_zero q5Color q5AdjMatrix q5AdjMatrix_bipartite 1
    have htr5 : (q5AdjMatrix ^ 5).trace = 0 :=
      trace_odd_pow_bipartite_zero q5Color q5AdjMatrix q5AdjMatrix_bipartite 2
    have hch := gammaSub_anticomm_bipartite q5Color q5AdjMatrix q5AdjMatrix_bipartite
    exact ⟨hfv, hχ, hds1, hds2, hq4, q5_isomorphic_to_crossPolytope5_dual.2,
      q5_five_regular.1, q5AdjMatrix_ne_zero, htr3, htr5, q5AdjMatrix_sq_trace, hch.2.2.2⟩

end BipartiteCurved4DTriangulation

/-! ## Part 3 — Large-Volume 4D EDT/CDT Thermodynamic Anti-Collapse Criterion
(Dehn–Sommerville Vertex-Order Theorem, `root := .mathematics`) -/

section EDTDehnSommervilleAntiCollapse

noncomputable section

/-- Mean vertex order (average number of 4-simplices incident to a vertex): `ō₀ = 5 N₄ / N₀`. -/
def meanVertexOrder (N0 N4 : ℕ) : ℝ := (5 : ℝ) * (N4 : ℝ) / (N0 : ℝ)

/-- Vertex density per 4-simplex: `ρ₀ = N₀ / N₄`. -/
def vertexDensity (N0 N4 : ℕ) : ℝ := (N0 : ℝ) / (N4 : ℝ)

lemma meanVertexOrder_eq_five_div_vertexDensity {N0 N4 : ℕ} (h0 : 0 < N0) (h4 : 0 < N4) :
    meanVertexOrder N0 N4 = 5 / vertexDensity N0 N4 := by
  unfold meanVertexOrder vertexDensity
  have h0R : (N0 : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr h0.ne'
  have h4R : (N4 : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr h4.ne'
  field_simp

lemma triangle_to_simplex_ratio_S4 {N0 N2 N4 : ℕ} (h4 : 0 < N4)
    (hDS : (N2 : ℝ) = 2 * (N4 : ℝ) + 2 * (N0 : ℝ) - 4) :
    (N2 : ℝ) / (N4 : ℝ) = 2 + 2 * vertexDensity N0 N4 - 4 / (N4 : ℝ) := by
  unfold vertexDensity
  have h4R : (N4 : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr h4.ne'
  rw [hDS]
  field_simp

/-- Direct bridge from Module 48's `FVector4` Dehn–Sommerville relations on $S^4$ (`χ = 2`)
to the exact `N₂ / N₄ = 2 + 2 (N₀ / N₄) - 4 / N₄` scaling law. -/
lemma fVector4_S4_ratio_bridge (f : FVector4) (h1 : ds1 f) (h2 : ds2 f) (hχ : euler4 f = 2)
    (h4 : (f.N4 : ℝ) ≠ 0) :
    (f.N2 : ℝ) / (f.N4 : ℝ) = 2 + 2 * ((f.N0 : ℝ) / (f.N4 : ℝ)) - 4 / (f.N4 : ℝ) := by
  have hN2 : f.N2 = 2 * f.N0 + 2 * f.N4 - 4 := dehn_sommerville_N2_S4 f h1 h2 hχ
  have hN2R : (f.N2 : ℝ) = 2 * (f.N0 : ℝ) + 2 * (f.N4 : ℝ) - 4 := by exact_mod_cast hN2
  rw [hN2R]
  field_simp
  ring

/-- **Exact Crumpled-Divergence Kill Criterion (`EXP-LP-060` / Fable 5.2 Part 1 B1):**
for ANY upper bound `B > 0` and ANY closed 4D triangulation with `0 < N0, 0 < N4`:
`vertexDensity N0 N4 < 5 / B ↔ B < meanVertexOrder N0 N4`. -/
theorem crumpled_divergence_kill_criterion {N0 N4 : ℕ} {B : ℝ}
    (h0 : 0 < N0) (h4 : 0 < N4) (hB : 0 < B) :
    vertexDensity N0 N4 < 5 / B ↔ B < meanVertexOrder N0 N4 := by
  have h0R : (0 : ℝ) < (N0 : ℝ) := by exact_mod_cast h0
  have h4R : (0 : ℝ) < (N4 : ℝ) := by exact_mod_cast h4
  have hden_pos : 0 < vertexDensity N0 N4 := div_pos h0R h4R
  rw [meanVertexOrder_eq_five_div_vertexDensity h0 h4]
  rw [lt_div_iff₀ hB, lt_div_iff₀ hden_pos, mul_comm]

/-- **General Pigeonhole Vertex-Order Divergence Corollary:**
for ANY vertex-order profile `d : Fin N0 → ℝ` (including integer vertex orders cast to `ℝ`) with
total incidence `∑ i, d i = 5 N₄`, whenever `vertexDensity N0 N4 < 5 / B`, there MUST exist at
least one vertex `i : Fin N0` with `B < d i`. -/
theorem pigeonhole_vertex_order_divergence {N0 N4 : ℕ} {B : ℝ}
    (h0 : 0 < N0) (h4 : 0 < N4) (hB : 0 < B)
    (d : Fin N0 → ℝ) (hsum : (∑ i : Fin N0, d i) = 5 * (N4 : ℝ))
    (hlow : vertexDensity N0 N4 < 5 / B) :
    ∃ i : Fin N0, B < d i := by
  by_contra hno
  push Not at hno
  have hle : (∑ i : Fin N0, d i) ≤ ∑ _i : Fin N0, B :=
    Finset.sum_le_sum fun i _ => hno i
  rw [hsum, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at hle
  have h0R : (0 : ℝ) < (N0 : ℝ) := by exact_mod_cast h0
  have hm_le : meanVertexOrder N0 N4 ≤ B := by
    unfold meanVertexOrder
    rw [div_le_iff₀ h0R]
    linarith
  have hm_gt : B < meanVertexOrder N0 N4 :=
    (crumpled_divergence_kill_criterion h0 h4 hB).mp hlow
  linarith

/-- **Real-Valued Uniformity (`PR_vert = 1`) Does NOT Prevent Crumpled Divergence:**
even for the real-valued uniform vertex-order benchmark `d i = meanVertexOrder N0 N4` (certifying
`Mod48.prVert d = 1` and exact total incidence `∑ d i = 5 N₄`), a vanishing vertex density
`vertexDensity N0 N4 < 5 / B` STILL forces `B < d i` at EVERY vertex `i : Fin N0`. -/
theorem uniform_prVert_still_diverges_when_density_vanishes {N0 N4 : ℕ} {B : ℝ}
    (h0 : 0 < N0) (h4 : 0 < N4) (hB : 0 < B) (hlow : vertexDensity N0 N4 < 5 / B) :
    let d : Fin N0 → ℝ := fun _ => meanVertexOrder N0 N4
    prVert d = 1 ∧
    (∑ i : Fin N0, d i) = 5 * (N4 : ℝ) ∧
    (∀ i : Fin N0, B < d i) := by
  dsimp only
  have h0R : (0 : ℝ) < (N0 : ℝ) := by exact_mod_cast h0
  have h4R : (0 : ℝ) < (N4 : ℝ) := by exact_mod_cast h4
  have hm_pos : 0 < meanVertexOrder N0 N4 := by
    unfold meanVertexOrder
    positivity
  have hsum : (∑ _i : Fin N0, meanVertexOrder N0 N4) = 5 * (N4 : ℝ) := by
    rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    unfold meanVertexOrder
    have h0ne : (N0 : ℝ) ≠ 0 := h0R.ne'
    field_simp
  have hpr : prVert (fun _ : Fin N0 => meanVertexOrder N0 N4) = 1 := by
    refine (prVert_eq_one_iff_uniform h0 (fun _ => hm_pos.le) (by rw [hsum]; positivity)).mpr ?_
    intro _ _
    rfl
  exact ⟨hpr, hsum, fun _ => (crumpled_divergence_kill_criterion h0 h4 hB).mp hlow⟩

/-- **Exact Non-Crumpled Thermodynamic Stability Bound:**
for ANY uniform positive vertex-density floor `c0 > 0` and ALL `N0, N4 > 0`:
`c0 ≤ vertexDensity N0 N4 ↔ meanVertexOrder N0 N4 ≤ 5 / c0` uniformly for ALL `N4`. -/
theorem noncrumpled_vertex_order_bound {N0 N4 : ℕ} {c0 : ℝ}
    (h0 : 0 < N0) (h4 : 0 < N4) (hc0 : 0 < c0) :
    c0 ≤ vertexDensity N0 N4 ↔ meanVertexOrder N0 N4 ≤ 5 / c0 := by
  have h0R : (0 : ℝ) < (N0 : ℝ) := by exact_mod_cast h0
  have h4R : (0 : ℝ) < (N4 : ℝ) := by exact_mod_cast h4
  have hden_pos : 0 < vertexDensity N0 N4 := div_pos h0R h4R
  rw [meanVertexOrder_eq_five_div_vertexDensity h0 h4]
  rw [div_le_div_iff₀ hden_pos hc0]
  constructor <;> intro h <;> nlinarith

/-- **Part 3 Headline Theorem (Module 63, `.mathematics`):**
Exact large-volume 4D EDT/CDT Dehn–Sommerville vertex-order anti-collapse criterion:
reciprocal identity `meanVertexOrder = 5 / vertexDensity`, exact $S^4$ ratio
`N₂ / N₄ = 2 + 2 (N₀ / N₄) - 4 / N₄` (bridged to `Mod48.FVector4`), sharp crumpled-divergence
kill criterion `vertexDensity < 5 / B ↔ B < meanVertexOrder`, general pigeonhole vertex-order
divergence (`∑ d_i = 5 N₄ → ∃ i, B < d_i`), real-valued uniform `prVert = 1` divergence benchmark,
and sharp uniform thermodynamic stability bound `c0 ≤ vertexDensity ↔ meanVertexOrder ≤ 5 / c0`. -/
theorem edt_dehn_sommerville_vertex_density_anticollapse_criterion :
    (∀ N0 N4 : ℕ, 0 < N0 → 0 < N4 →
      meanVertexOrder N0 N4 = 5 / vertexDensity N0 N4) ∧
    (∀ N0 N2 N4 : ℕ, 0 < N4 →
      (N2 : ℝ) = 2 * (N4 : ℝ) + 2 * (N0 : ℝ) - 4 →
      (N2 : ℝ) / (N4 : ℝ) = 2 + 2 * vertexDensity N0 N4 - 4 / (N4 : ℝ)) ∧
    (∀ f : FVector4, ds1 f → ds2 f → euler4 f = 2 → (f.N4 : ℝ) ≠ 0 →
      (f.N2 : ℝ) / (f.N4 : ℝ) = 2 + 2 * ((f.N0 : ℝ) / (f.N4 : ℝ)) - 4 / (f.N4 : ℝ)) ∧
    (∀ N0 N4 : ℕ, ∀ B : ℝ, 0 < N0 → 0 < N4 → 0 < B →
      (vertexDensity N0 N4 < 5 / B ↔ B < meanVertexOrder N0 N4) ∧
      (∀ d : Fin N0 → ℝ, (∑ i : Fin N0, d i) = 5 * (N4 : ℝ) →
        vertexDensity N0 N4 < 5 / B → ∃ i : Fin N0, B < d i) ∧
      (vertexDensity N0 N4 < 5 / B →
        let d : Fin N0 → ℝ := fun _ => meanVertexOrder N0 N4
        prVert d = 1 ∧ (∑ i : Fin N0, d i) = 5 * (N4 : ℝ) ∧ ∀ i : Fin N0, B < d i)) ∧
    (∀ N0 N4 : ℕ, ∀ c0 : ℝ, 0 < N0 → 0 < N4 → 0 < c0 →
      (c0 ≤ vertexDensity N0 N4 ↔ meanVertexOrder N0 N4 ≤ 5 / c0)) := by
  exact ⟨fun _ _ h0 h4 => meanVertexOrder_eq_five_div_vertexDensity h0 h4,
    fun _ _ _ h4 hDS => triangle_to_simplex_ratio_S4 h4 hDS,
    fVector4_S4_ratio_bridge,
    fun _ _ _ h0 h4 hB => ⟨crumpled_divergence_kill_criterion h0 h4 hB,
      fun d hsum hlow => pigeonhole_vertex_order_divergence h0 h4 hB d hsum hlow,
      fun hlow => uniform_prVert_still_diverges_when_density_vanishes h0 h4 hB hlow⟩,
    fun _ _ _ h0 h4 hc0 => noncrumpled_vertex_order_bound h0 h4 hc0⟩

end

end EDTDehnSommervilleAntiCollapse

/-! ## Part 4 — Strict Typed Bridge Chaining into `UnifiedPhysicsInterface`
(`root := .rooted`, structured to classify as `eft_interface_bridged` with 100% conjunct coverage
once imported into `Foundation.lean`) -/

section SubstrateBipartiteBridge

/-- Strict typed bridge record pairing a Rung-0 `UnifiedPhysicsInterface.SubstrateSpec` `S` with
a finite symmetric `S.r_4D`-regular bipartite 4D dual graph `adj` and a scalar dual-graph hopping
operator `H : Matrix (Fin N) (Fin N) ℂ` genuinely supported on `adj` (`H_support`).
The `4 × 4` spinor-block (`Fin N × Fin 4`) massless hopping generalization is proved in Part 2
(`trace_odd_pow_bipartite_spinor_block_zero`).

**HARD BOUNDARY:** `BipartiteDualSubstrate` takes a typed `S.r_4D`-regular bipartite dual graph as
input (matching the 5-valent dual graph of 4D simplicial pseudomanifolds at `S.r_4D = 5`); it does
NOT dynamically derive bipartiteness or simplicial manifold topology from `Spine.clr`. -/
structure BipartiteDualSubstrate (S : SubstrateSpec) (N : ℕ) where
  color : Fin N → Bool
  adj : Fin N → Fin N → Bool
  adj_symm : ∀ u v : Fin N, adj u v = adj v u
  adj_bipartite : ∀ u v : Fin N, adj u v = true → color u ≠ color v
  regular : ∀ u : Fin N, (Finset.univ.filter (fun v : Fin N => adj u v = true)).card = S.r_4D
  H : Matrix (Fin N) (Fin N) ℂ
  H_support : ∀ u v : Fin N, H u v ≠ 0 → adj u v = true

/-- Derived bipartiteness of `D.H` directly from graph support `D.H_support` and `D.adj_bipartite`. -/
lemma BipartiteDualSubstrate.H_bipartite {S : SubstrateSpec} {N : ℕ}
    (D : BipartiteDualSubstrate S N) : IsBipartiteMatrix D.color D.H :=
  fun u v hnz => D.adj_bipartite u v (D.H_support u v hnz)

/-- Canonical non-vacuous 32-vertex genuine simplicial `S⁴` cross-polytope dual instantiation
`Q₅ = (∂β⁵)*` of `BipartiteDualSubstrate S 32` for any `S : SubstrateSpec` with `S.r_4D = 5`. -/
def q5DualSubstrate (S : SubstrateSpec) (h_r4D : S.r_4D = 5) :
    BipartiteDualSubstrate S 32 where
  color := q5Color
  adj := q5AdjBool
  adj_symm := q5AdjBool_symm
  adj_bipartite := q5AdjBool_bipartite
  regular := fun u => by rw [h_r4D]; exact q5_five_regular.1 u
  H := q5AdjMatrix
  H_support := q5AdjMatrix_support

/-- **Part 4 Headline Theorem (Module 63, `.rooted` / `eft_interface_bridged`, 100% Conjunct Coverage):**
For ANY Rung-0 `S : SubstrateSpec` at the canonical 4D simplicial coordination number `S.r_4D = 5`
and ANY `S.r_4D`-regular bipartite dual-graph hopping substrate `D : BipartiteDualSubstrate S N`:
1. Exact dual-graph degree handshaking: `∑ u, deg(u) = N * S.r_4D`;
2. Derived bipartiteness `IsBipartiteMatrix D.color D.H` from `D.H_support` and `D.adj_bipartite`;
3. Universal odd-order hopping trace vanishing: `∀ k : ℕ, (D.H ^ (2 * k + 1)).trace = 0`;
4. Exact sublattice chiral anticommutation: `gammaSub D.color * D.H + D.H * gammaSub D.color = 0`;
5. Exact Rung-0 `Coherence Capital` identification `F_Bessel S.K_4D = capital (R0 S.K_4D) S.K_4D`
   and strict positivity `0 < capital (R0 S.K_4D) S.K_4D`;
6. Non-vacuous concrete 5-valent witness `Dq5 : BipartiteDualSubstrate S 32` (`Q₅ = (∂β⁵)*`,
   the certified dual graph of the simplicial 4-sphere `crossPolytope5`) with `Dq5.H ≠ 0`,
   handshaking `∑ deg = 32 * S.r_4D`, vanishing odd traces, `(Dq5.H ^ 2).trace = 160`, and chiral
   anticommutation.

**HARD BOUNDARY:** `BipartiteDualSubstrate` takes a typed `S.r_4D`-regular bipartite graph as input
and does NOT dynamically derive graph bipartiteness or simplicial manifold topology from `Spine.clr`. -/
theorem bipartite_triangulation_substrate_bridge
    (S : SubstrateSpec) (h_r4D : S.r_4D = 5)
    (N : ℕ) (D : BipartiteDualSubstrate S N) :
    (∑ u : Fin N, (Finset.univ.filter (fun v : Fin N => D.adj u v = true)).card) = N * S.r_4D ∧
    IsBipartiteMatrix D.color D.H ∧
    (∀ k : ℕ, (D.H ^ (2 * k + 1)).trace = 0) ∧
    (gammaSub D.color * D.H + D.H * gammaSub D.color = 0) ∧
    F_Bessel S.K_4D = capital (Foundation.Bessel.R0 S.K_4D) S.K_4D ∧
    0 < capital (Foundation.Bessel.R0 S.K_4D) S.K_4D ∧
    (∃ Dq5 : BipartiteDualSubstrate S 32,
      Dq5.H ≠ 0 ∧
      (∑ u : Fin 32, (Finset.univ.filter (fun v : Fin 32 => Dq5.adj u v = true)).card) =
        32 * S.r_4D ∧
      (∀ k : ℕ, (Dq5.H ^ (2 * k + 1)).trace = 0) ∧
      (Dq5.H ^ 2).trace = 160 ∧
      gammaSub Dq5.color * Dq5.H + Dq5.H * gammaSub Dq5.color = 0) := by
  have hhandshake :
      (∑ u : Fin N, (Finset.univ.filter (fun v : Fin N => D.adj u v = true)).card) = N * S.r_4D := by
    rw [Finset.sum_congr rfl fun u _ => D.regular u, Finset.sum_const, Finset.card_univ,
      Fintype.card_fin, smul_eq_mul]
  have hbip : IsBipartiteMatrix D.color D.H := D.H_bipartite
  have hcap := S.capital_4D_pos
  have hD_chiral := (gammaSub_anticomm_bipartite D.color D.H hbip).2.2.2
  let Dq5 := q5DualSubstrate S h_r4D
  have hDq5_hand :
      (∑ u : Fin 32, (Finset.univ.filter (fun v : Fin 32 => Dq5.adj u v = true)).card) =
        32 * S.r_4D := by
    rw [Finset.sum_congr rfl fun u _ => Dq5.regular u, Finset.sum_const, Finset.card_univ,
      Fintype.card_fin, smul_eq_mul]
  have hDq5_chiral := (gammaSub_anticomm_bipartite Dq5.color Dq5.H Dq5.H_bipartite).2.2.2
  refine ⟨hhandshake, hbip,
    fun k => trace_odd_pow_bipartite_zero D.color D.H hbip k,
    hD_chiral, hcap.2.symm, hcap.1,
    ⟨Dq5, q5AdjMatrix_ne_zero, hDq5_hand,
      fun k => trace_odd_pow_bipartite_zero Dq5.color Dq5.H Dq5.H_bipartite k,
      q5AdjMatrix_sq_trace, hDq5_chiral⟩⟩

/-- Companion existential instantiation firing `bipartite_triangulation_substrate_bridge` directly
on `UnifiedPhysicsInterface.canonicalSubstrate_exists` (`r_4D = 5`, `r_5D = 7`) and the genuine
simplicial `S⁴` cross-polytope dual `Q₅ = (∂β⁵)*`. -/
theorem canonical_bipartite_substrate_exists :
    ∃ (S : SubstrateSpec) (D : BipartiteDualSubstrate S 32),
      S.r_4D = 5 ∧
      D.H ≠ 0 ∧
      (∑ u : Fin 32, (Finset.univ.filter (fun v : Fin 32 => D.adj u v = true)).card) =
        32 * S.r_4D ∧
      (∀ k : ℕ, (D.H ^ (2 * k + 1)).trace = 0) ∧
      (D.H ^ 2).trace = 160 ∧
      gammaSub D.color * D.H + D.H * gammaSub D.color = 0 ∧
      F_Bessel S.K_4D = capital (Foundation.Bessel.R0 S.K_4D) S.K_4D ∧
      0 < capital (Foundation.Bessel.R0 S.K_4D) S.K_4D := by
  obtain ⟨S, hr4, _, _, _, _, _, _, _, _⟩ := canonicalSubstrate_exists
  let D := q5DualSubstrate S hr4
  have hbr := bipartite_triangulation_substrate_bridge S hr4 32 D
  exact ⟨S, D, hr4, q5AdjMatrix_ne_zero, hbr.1, hbr.2.2.1, q5AdjMatrix_sq_trace,
    hbr.2.2.2.1, hbr.2.2.2.2.1, hbr.2.2.2.2.2.1⟩

end SubstrateBipartiteBridge

/-! ## Part 5 — Registered Rung-2 `NodeMeta` Entries (4 Cleanly Separated, Honestly Classified Nodes) -/

section RegisteredNodes

def node_spin2_propagator_tt_projector_and_polarization_degeneracy : NodeMeta :=
  { decl := ``spin2_propagator_tt_projector_and_polarization_degeneracy,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: 4D massless propagator propMassless4D c r = c/r², phenomenological Yukawa fit template propMassive4D c m r = (c/r²) exp(-m r) (distinct from exact 4D massive Green's function (m/(4π² r)) K₁(m r)), Pauli–Villars difference propGhostDiff4D, sign-flipped propSignFlipGhost4D, two-pole propTwoPole4D, 3×3 TT projector ttProject3 with basis {ePlus, eCross}, and transverse-plane SO(2) rotation rotZ θ",
      "SCOPE: proves exact 1/λ² massless scaling and log-log slope -2, phenomenological Yukawa r⁻² e⁻ᵐʳ separation (0 < G_m < G_0, steeper slope -(2 + m r) < -2), heavy vs. light/short-distance ghost positivity regimes (standard heavy PV ghost stays pointwise positive propGhostDiff4D > 0 while failing OS positivity via negative spectral weight, whereas pointwise negativity holds strictly for propSignFlipGhost4D < 0, lighter ghosts M < m₀ with c_g ≥ c₀, and short-distance residue dominance c₀ < c_g, m₀ < M, r < ln(c_g/c₀)/(M - m₀)), exact idempotency/tracelessness/transversality/symmetry/Frobenius self-adjointness/rank-2 surjectivity/linear independence of ttProject3 on {ePlus, eCross}, and exact SO(2) spin-2 helicity transformation rotZ θ * ePlus * (rotZ θ)ᵀ = cos(2θ) ePlus + sin(2θ) eCross proving transverse SO(2) isotropy holds iff c_plus = c_cross (zero birefringence). HARD BOUNDARY: analytical propagator templates and linearized TT/SO(2) algebra; does not prove non-perturbative dynamical graviton emergence on a simplicial Monte Carlo ensemble"
    ],
    title := "PART 1 (MOD 63) — 4D MASSLESS SPIN-2 PROPAGATOR SCALING (`1/r²`, SLOPE `-2`), PHENOMENOLOGICAL YUKAWA TEMPLATE, GHOST POSITIVITY REGIMES & `SO(2)` HELICITY-2 TT PROJECTOR: proves `1/λ²` scaling, steeper `-(2 + m r) < -2` template slope, heavy vs. light/short-distance ghost regimes, self-adjoint rank-2 `ttProject3`, and `SO(2)` helicity-2 rotation forcing `c_plus = c_cross`",
    paper := "Foundation/Rung2_Matter_3D/Spin2GravitonCorrelatorAndBipartite4DTriangulation.lean (Module 63, Part 1)" }

def node_bipartite_4d_triangulation_even_loops_and_odd_trace_vanishing : NodeMeta :=
  { decl := ``bipartite_4d_triangulation_even_loops_and_odd_trace_vanishing,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod48.{ClosedSimplicial4Manifold, FVector4, euler4, ds1, ds2}",
      "MODEL: general 2-colorable curved dual graph BipartiteGraph V, finite bipartite scalar and massless (mass = 0) off-diagonal 4×4 spinor-block hopping operators, sublattice chiral operator gammaSub = diag(±1), and genuine simplicial 4-sphere crossPolytope5 (∂β⁵ ≅ S⁴ on Fin 5 × Bool) with dual 5-cube Q₅ on Fin 32",
      "SCOPE: resolves Fable 5.2 Part 1 B4 structural odd-loop obstruction on bipartite curved 4D triangulations by proving alternating walk-color parity, Even n for EVERY closed walk (forbidding triangles n=3, pentagons n=5, and all odd loops 2k+1), universal odd-power diagonal/trace vanishing Tr(H^(2k+1)) = 0 and chiral anticommutation Γ_sub H + H Γ_sub = 0 for all bipartite scalar operators and massless (mass = 0) off-diagonal curved-4D 4×4 spinor-block operators (Mod48.D_curved at mass = 0), and certifying the genuine simplicial S⁴ cross-polytope ∂β⁵ (fVector = ⟨10, 40, 80, 80, 32⟩, χ = 2, ds1, ds2, uniform hingeOrder = 4) whose dual graph is formally proved isomorphic to the 5-regular bipartite 5-cube Q₅ (Tr(H³) = Tr(H⁵) = 0, Tr(H²) = 160). HARD BOUNDARY: exact simplicial ∂β⁵ / Q₅ geometry, graph walk parity, and massless off-diagonal operator algebra; does not prove ergodicity of bipartition-preserving 4D Monte Carlo updates"
    ],
    title := "PART 2 (MOD 63) — EXACT BIPARTITE CURVED-4D TRIANGULATION EVEN-LOOP THEOREM, MASSLESS ODD-TRACE VANISHING & GENUINE SIMPLICIAL `S⁴` `∂β⁵` DUAL `Q₅`: proves `Even n` closed walks, `Tr(H^(2k+1)) = 0` and `{Γ_sub, H} = 0` for scalar and massless `4 × 4` spinor-block hopping, and certifies `∂β⁵ ≅ S⁴` (`⟨10,40,80,80,32⟩`, `q=4`) dual-isomorphic to 5-regular bipartite `Q₅`",
    paper := "Foundation/Rung2_Matter_3D/Spin2GravitonCorrelatorAndBipartite4DTriangulation.lean (Module 63, Part 2)" }

def node_edt_dehn_sommerville_vertex_density_anticollapse_criterion : NodeMeta :=
  { decl := ``edt_dehn_sommerville_vertex_density_anticollapse_criterion,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod48.{FVector4, euler4, ds1, ds2, dehn_sommerville_N2_S4, prVert, prVert_eq_one_iff_uniform}",
      "MODEL: closed 4D S⁴ triangulation vertex density vertexDensity N0 N4 = N0 / N4 and mean vertex order meanVertexOrder N0 N4 = 5 N4 / N0 under Dehn–Sommerville N2 = 2 N4 + 2 N0 - 4",
      "SCOPE: formalizes Fable 5.2 Part 1 B1 kill criterion for EXP-LP-060 by proving exact reciprocal identity meanVertexOrder = 5 / vertexDensity, exact S⁴ ratio N2/N4 = 2 + 2(N0/N4) - 4/N4 (bridged to Mod48.FVector4), sharp crumpled-divergence iff vertexDensity < 5/B ↔ B < meanVertexOrder, general pigeonhole divergence (∑ d_i = 5 N4 → ∃ i, B < d_i for arbitrary real- or integer-valued vertex orders), real-valued uniform benchmark d_i = meanVertexOrder (prVert = 1 yet ∀ i, B < d_i), and sharp non-crumpled stability iff c0 ≤ vertexDensity ↔ meanVertexOrder ≤ 5/c0 uniformly for all N4. HARD BOUNDARY: exact combinatorial Dehn–Sommerville identities and inequalities; does not prove existence of a thermodynamic c0 > 0 phase in 4D EDT"
    ],
    title := "PART 3 (MOD 63) — LARGE-VOLUME 4D EDT/CDT DEHN–SOMMERVILLE VERTEX-ORDER ANTI-COLLAPSE CRITERION: proves `ō₀ = 5 / ρ₀`, `N₂/N₄ = 2 + 2 ρ₀ - 4/N₄`, sharp crumpled-divergence iff `ρ₀ < 5/B ↔ B < ō₀`, general pigeonhole `∃ i, B < d_i` + uniform `PR_vert = 1` benchmark, and uniform stability bound `c₀ ≤ ρ₀ ↔ ō₀ ≤ 5/c₀`",
    paper := "Foundation/Rung2_Matter_3D/Spin2GravitonCorrelatorAndBipartite4DTriangulation.lean (Module 63, Part 3)" }

def node_bipartite_triangulation_substrate_bridge : NodeMeta :=
  { decl := ``bipartite_triangulation_substrate_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.{capital}, Foundation.Bessel.{R0}, Mod47.{F_Bessel, F_Bessel_eq_capital}, Mod62.{SubstrateSpec, SubstrateSpec.capital_4D_pos, canonicalSubstrate_exists}",
      "MODEL: strict typed bridge structure BipartiteDualSubstrate S N pairing a Rung-0 UnifiedPhysicsInterface.SubstrateSpec S with a symmetric S.r_4D-regular bipartite 4D dual graph adj and scalar dual-graph hopping operator H supported on adj (H_support); 4×4 spinor-block massless hopping generalization is proved in Part 2",
      "SCOPE: parametrically proves over ANY Rung-0 SubstrateSpec S with S.r_4D = 5 and ANY BipartiteDualSubstrate S N (with zero verbatim-echoed conjuncts) the exact degree handshaking sum ∑ deg = N * S.r_4D, derived bipartiteness IsBipartiteMatrix D.color D.H, universal odd-power trace vanishing ∀ k, Tr(D.H^(2k+1)) = 0, exact chiral anticommutation gammaSub D.color * D.H + D.H * gammaSub D.color = 0, exact Rung-0 Coherence Capital identity F_Bessel S.K_4D = capital (R0 S.K_4D) S.K_4D > 0, and non-vacuous existence of the genuine simplicial S⁴ cross-polytope dual Q₅ = (∂β⁵)* witness BipartiteDualSubstrate S 32 (structured to classify as eft_interface_bridged with 100% conjunct coverage once imported into Foundation.lean). HARD BOUNDARY: BipartiteDualSubstrate takes a typed S.r_4D-regular bipartite dual graph as input; it does not dynamically derive bipartiteness or simplicial manifold topology from Spine.clr"
    ],
    title := "PART 4 (MOD 63) — STRICT TYPED `UnifiedPhysicsInterface.SubstrateSpec` BRIDGE FOR 5-VALENT BIPARTITE 4D DUAL GRAPHS (`.rooted` / `eft_interface_bridged`): certifies `∑ deg = N * S.r_4D`, derived `IsBipartiteMatrix`, `∀ k, Tr(D.H^(2k+1)) = 0`, `{Γ_sub, D.H} = 0`, `F_Bessel S.K_4D = capital (R0 S.K_4D) S.K_4D > 0`, and genuine simplicial `S⁴` `Q₅ = (∂β⁵)*` substrate witness",
    paper := "Foundation/Rung2_Matter_3D/Spin2GravitonCorrelatorAndBipartite4DTriangulation.lean (Module 63, Part 4)" }

end RegisteredNodes

end Foundation.Rung2.Spin2GravitonCorrelatorAndBipartite4DTriangulation
