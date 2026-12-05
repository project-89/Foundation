/-
Rung 2 (matter / 3D) — UNIQUE `r = 4/5` `4-DIAMOND` SIMPLEX-PROJECTOR FERMION ALGEBRA,
4D SPHERICAL-DESIGN SINGLE-SHELL RANK-6 OBSTRUCTION (`A₄` / `B₄` / `F₄` VS. `600-CELL` `H₄` / `2I`),
PROPER-LENGTH DIFFEOMORPHISM SCHUR ANNIHILATION & LIQUID-CRYSTAL SHEAR VS. REGGE CURVATURE,
AND GUARDRAIL #3 CONFORMAL COHERENCE BREATHING (Module 47).

Formalizes the exact algebraic, geometric, variational, calculus, and Mother-Primitive-rooted
theorems from `EXP-LP-042`, `EXP-LP-043`, and `EXP-LP-044`:

1. **Part 1 — Unique `r = 4/5` `4-Diamond` Simplex-Projector Fermion Algebra, Non-Backtracking
   Nilpotency, Exact Chair-Hexagon Trace `-1024/125`, Positive Wilson Gauge Action `+2048/125`,
   & Exact 4D Inversion Symmetry (`root := .rooted` via `Mod44` + `Mod46` Bridge 4 + `SpineGauge`):**
   - Explicit 4D Hermitian chiral-Weyl Euclidean Clifford algebra `gammaE : Fin 4 → M₄(ℂ)` and
     `gamma5 = γ₀ γ₁ γ₂ γ₃ = diag(1, 1, -1, -1)` (with upper-right `2 × 2` blocks linked to
     `Dirac.lean`'s `σx, σy, chiralΓ` in `gammaE_blocks_match_dirac`), satisfying
     `(γ · v)² = ‖v‖² I₄` for ALL `v : Fin 4 → ℝ`;
   - Exact non-backtracking uniqueness on ANY unit bond `e ∈ S³` (covering BOTH rigid `4-diamond`
     and disordered 4D living foams): `H(r, e) H(r, -e) = (r² - 16/25) I₄`, vanishing iff
     `r = ±4/5` (uniquely `r = 4/5` for `r > 0`), rank-2 orthogonal projector `H(4/5, e) = -(8/5) P₋(e)`,
     exact `γ₅`-Hermiticity `γ₅ H(4/5, e)ᴴ γ₅ = H(4/5, -e)`, and immediate linear & cyclic
     backtracking annihilation on finite walks (combined with `Mod44`'s `bond4Z_no_closed_walk_1_3_5`,
     `bond4Z_no_closed_walk_2`, `bond4Z_closed_walk_4_dichotomy`, and
     `bond4Z_closed_walk_6_classification` to exclude odd walks `n = 1, 3, 5`, annihilate `n = 2, 4`,
     and prove the exhaustive closed-6-walk spinor-trace dichotomy: `0` [backtracking] vs.
     `-1024/125` [chair hexagon]);
   - Exact coordinate-free chair-hexagon projector trace formula
     `Tr(P₋(u) P₊(v) P₋(w) P₊(u) P₋(v) P₊(w)) = -(1/4)(1 - α)³`, specializing via `Mod44`'s
     exact `H₄`-hyperplane orthonormal embedding `simplexUnit4` (`α = -1/4`) to **`-1024/125`**
     across ALL `60` oriented `4-diamond` chair hexagons, summed directly in `ℂ` via
     `Mod44.oriented_chairHex4_sum_eq_two_cos` and wired to `SpineGauge.holonomy`
     (`chairHex4Twist`, `Mod44.landau4_chairHex4Flux_witness`) into the strictly positive `30`-plaquette
     Wilson gauge action **`∑_{t ∈ unorientedChairHex4} +(2048/125) κ⁶ (1 - cos Φ_t) ≥ 0`**;
   - Exact 4D inversion symmetry `I = σ_x ⊗ γ₅` on the `8 × 8` bipartite momentum-space operator
     `D8_r45 m k` (`I D(k) I = D(-k)`, `Γ₅ D(k)ᴴ Γ₅ = D(k)`), proving explicit `ContDiff ℝ ⊤`
     smoothness AND identically vanishing odd directional derivatives at `k = 0` for all scalar
     spectral traces `Tr(D^n).re` and `Tr((Dᴴ D)^n).re` (blocking all scalar `O(k³)` terms despite
     the explicitly nonzero `S₅` cubic bond tensor `∑_a (δ_a,3)³ = -15/16 ≠ 0`).

2. **Part 2 — Exact 4D Spherical Designs (`4-Diamond` `A₄`, `Hypercubic` `B₄` (`ℤ⁴`), `24-Cell`
   `F₄`, & `600-Cell` `H₄` / `2I`) and the Single-Shell Rigid-Crystal Rank-6 Obstruction
   (`root := .mathematics`):**
   - Exact unit-vector constellations `simplexUnit4` (`5`), `hypercubic8` (`8`), `f4Roots24` (`24`),
     and `cell600Vert` (`120` pairwise distinct unit vertices of the 600-cell / binary icosahedral
     group `2I`, with `Equiv.Perm.sign (evenPermEquiv4 p) = 1` certified for all `12` permutations);
   - Exact odd-moment vanishing (`∑ simplexUnit4 = 0`, and `∑ (v · k)^(2m+1) = 0` for all `m` on
     the antipodal constellations `hypercubic8`, `f4Roots24`, `cell600Vert`) AND exact 2-design
     isotropy `(1/|S|) ∑ (v · k)² = (1/4) ‖k‖²` for ALL four constellations;
   - Exact 4-design separation: `4-Diamond` (`13/64 ≠ 5/32 ≠ 1/8`) and `Hypercubic` `B₄`
     (`1/4 ≠ 1/16 ≠ 1/8`) FAIL, while `F₄` 24-cell (`24`) and `600-Cell` (`120`) satisfy
     `(1/|S|) ∑ (v · k)⁴ = (1/8) ‖k‖⁴` identically (`0%` exact `O(k⁴)` anisotropy);
   - Exact single-shell 6-design separation (algebraic root of `EXP-LP-042/043`'s single-shell
     rigid-crystal graviton birefringence): the single 24-vector NN shell `f4Roots24` FAILS the
     6-design condition with explicit witnesses `1/16` at `e₀` vs. `3/32` at `(e₀ + e₁)/√2`
     (straddling `SO(4)`'s `5/64`), while `600-Cell` (`120` vertices of `W(H₄)` / `2I`) IS an exact
     4D spherical 2-, 4-, AND 6-design: `(1/120) ∑ (v · k)⁶ = (5/64) ‖k‖⁶` for ALL `k ∈ ℝ⁴`.
     (Note: an equal-weight two-shell 48-root `F₄` union of `f4Roots24` with its dual 24-cell
     cancels the single-shell degree-6 deviation to `5/64`, though `W(F₄)` retains a degree-6
     Molien invariant [degrees `2, 6, 8, 12`] whereas `W(H₄)` has degrees `2, 12, 20, 30`.)

3. **Part 3 — Proper-Length Diffeomorphism Invariance, Acoustic Schur-Complement Annihilation,
   & Fixed-Topology Solid Shear vs. Living Remeshing Zero Mode (`root := .rooted` via `Spine.energy`
   + `Mod37` + `Mod38` + `Mod46` Bridge 3):**
   - Exact geodesic proper-length diffeomorphism invariance in BOTH real Jacobian form
     (`h = J + Jᵀ`, `δd = -J d`, `δ(ℓ²) = 0` + `HasDerivAt` at `t = 0`) and complex momentum-space
     form (`h = i(q ⊗ ξ + ξ ⊗ q)`, `δd = -i(q · d) ξ`), plus finite proper-length invariance via `Mod37`;
   - General finite-dimensional Acoustic Schur-Complement Ward Theorem: any pure-diffeomorphism
     kernel vector `(h, u)` of `[[A, B], [Bᵀ, C]]` (invertible `C`) is annihilated identically by
     `S = A - B C⁻¹ Bᵀ` (`S h = 0`, `hᵀ S h = 0`), with exact variational minimization for PSD `C`;
   - Concrete fixed-topology solid shear positivity directly from `Spine.energy` (`= d = 1`
     `motherEnergy` on `Mod46` Bridge 3's 11-site `4-NN + 6-NNN` diamond star) for ALL nonzero
     symmetric strains `h` and ALL internal sublattice relaxations `u ∈ ℝ³` (explicit `64 J₀ ε²`
     for `h₊` and `128 J₀ ε²` for `h_×`), contrasted sharply against the genuine shear-parameterized
     living-remeshing energy `E_remesh(s)` driven by `A(s) = diag(e^{sε}, e^{-sε}, 1)` and
     `Mod37.elasticMetric (A s)` across all `4-NN + 6-NNN` bonds (whose first AND second variations
     vanish identically via `Mod37` proper-length invariance), while curved Regge deficit energy
     on `Mod38`'s geometric deficit angles `ε e t₀ = 2π - ∑ τ, inc τ e * θ τ e t₀` stays strictly
     positive and obeys `Mod38.regge_3d_action_variation_from_vertex_coords`.

4. **Part 4 — Guardrail #3 Conformal Coherence Breathing (`∂ ln α / ∂ K ≡ 0` While
   `M_Pl²(K) = F_Bessel(K) = capital (R₀(K)) K` Breathes Strictly Monotonically Across the
   Universal Ordered Regime `K > 0` & Supercritical `CLR` Equilibria `r > 4`!)
   (`root := .rooted` via `Spine.clr` + `Spine.energy` + `Capital` + `Mod34` + `Mod46` Bridge 5):**
   - Exact conformal scale-invariance of dimensionless relative `log det`:
     `log ‖det(Λ(K) D_U)‖ - log ‖det(Λ(K) D_1)‖ = log ‖det D_U‖ - log ‖det D_1‖` for ALL `Λ(K) > 0`
     (both real positive-det and complex invertible operators), directly forcing `∂_K ΔS_eff = 0`
     and `∂_K ln α_eff(K) = 0` at the SAME coherence-breathing scale `Λ(K) = √(F_Bessel(K) / c_R)`
     where dimensionful `M_Pl²(K) = c_R Λ(K)² = F_Bessel(K)` breathes strictly monotonically;
   - Sharp non-conformal radion-drift obstruction (`N₅(K) = N₀ F(K) / F_*`): proves
     `d/dK ln(1/α) = F'(K)/F(K)`, `d/dK ln α = -F'(K)/F(K)` (exact `ζ_α = -1`), strictly nonzero
     whenever `F'(K) > 0`;
   - **Zero-Free-Parameter Pure `CLR` Supercritical Equilibrium & Universal Ordered-Regime
     Breathing (`clr_supercritical_ordered_equilibrium_exists`):** proves `R₀(0) = 0`,
     `HasDerivAt R₀ (1/2) 0`, and `0 < R₀(K) < 1` for ALL `K > 0`; proves that for EVERY
     supercritical resource parameter `r > 4` and learning rate `η > 0` there exists a genuine
     strictly positive ordered `CLR` equilibrium `K* ∈ (0, r / 2)` solving
     `Spine.clr η (1 / r) 0 K* = 0` (`R₀(K*) = 2 K* / r`), with `F_Bessel(K*) = 2 (K*)² / r > 0`
     and `0 < deriv F_Bessel K*`; proves `F_Bessel(K) = Foundation.Rung0.capital (R₀(K)) K =
     -Mod34.clrBondEnergy K = K R₀(K)` is strictly positive and strictly monotone on ALL `K > 0`
     (`HasDerivAt F_Bessel (K (1 - R₀(K)²)) K`, universal radion-drift rate `(1 - R₀(K)²) / R₀(K) > 0`,
     exact stationary biconditional `Spine.clr η lam 0 K = 0 ↔ F_Bessel K = 2 lam K²`, and thermal
     `Spine.energy` expectation link via `Mod46` Bridge 5).

HONEST STATUS: `proven`, 4 registered Rung-2 `NodeMeta` records (`Parts 1, 3, 4` `root := .rooted`,
`Part 2` `root := .mathematics`; completely kernel-certified with zero placeholders, zero custom
postulates, zero native decision shortcuts, zero compiler option overrides, and zero global
instances; strictly standard Lean logical foundations `[propext, Classical.choice, Quot.sound]`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.BesselDeriv
import Foundation.Rung0_Substrate.R0Monotone
import Foundation.Rung0_Substrate.Capital
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.SpineGauge
import Foundation.Rung2_Matter_3D.Dirac
import Foundation.Rung2_Matter_3D.DiamondEmergentMetricAndSpin2
import Foundation.Rung2_Matter_3D.RepulsiveGravitySequesteringAndHorizons
import Foundation.Rung2_Matter_3D.ZeroKleinmanSymanzikElasticAndLinearizedEinstein
import Foundation.Rung2_Matter_3D.SakharovLogDetReggeSchlafliAndLorentzCover
import Foundation.Rung2_Matter_3D.FourDiamondA4Su5AndRouteDPrimeGaugeSplit
import Foundation.Rung2_Matter_3D.MotherPrimitivePhysicsBridges

namespace Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity

open scoped Matrix Kronecker
open Foundation.Meta
open Foundation.Rung0 (Coupling motherEnergy)
open Foundation.Rung0.Spine (State Kr energy unitState clr)
open Foundation.Rung0.SpineGauge (Twist twistedEnergy twistedPhaseDrift gaugeRotate gaugeTwist holonomy)
open Foundation.Rung2.FourDiamondA4Su5AndRouteDPrimeGaugeSplit
  (H4Submodule h4BasisVec h4BasisNormSq h4BasisVec_mem_and_orthogonal bond4Z bond4R
   four_simplex_geometry_and_isotropy bond4Z_no_closed_walk_1_3_5 bond4Z_no_closed_walk_2
   bond4Z_closed_walk_4_dichotomy bond4Z_closed_walk_6_classification
   orientedChairHex4 unorientedChairHex4 chairHex4Flux walkFlux6_4d
   oriented_chairHex4_sum_eq_two_cos landauPhase4 landau4_chairHex4Flux_witness)
open Foundation.Rung2.MotherPrimitivePhysicsBridges
  (hexWalk6 starBondCoupling diamondNNNNNCoupling singleBondCoupling)

noncomputable section

/-! ## Part 1 — Unique `r = 4/5` `4-Diamond` Simplex-Projector Fermion Algebra, Non-Backtracking
Nilpotency, Exact Chair-Hexagon Trace `-1024/125`, Positive Wilson Gauge Action, & 4D Inversion -/

section SimplexProjectorAndInversion

/-- Euclidean 4D inner product `dot4 u v = ∑ μ : Fin 4, u μ * v μ`. -/
def dot4 (u v : Fin 4 → ℝ) : ℝ :=
  ∑ μ : Fin 4, u μ * v μ

/-- Squared Euclidean norm `normSq4 v = dot4 v v` on `ℝ⁴`. -/
def normSq4 (v : Fin 4 → ℝ) : ℝ :=
  dot4 v v

lemma dot4_comm (u v : Fin 4 → ℝ) : dot4 u v = dot4 v u := by
  unfold dot4
  refine Finset.sum_congr rfl fun μ _ => mul_comm _ _

lemma dot4_neg_left (u v : Fin 4 → ℝ) : dot4 (-u) v = -dot4 u v := by
  unfold dot4
  simp [Finset.sum_neg_distrib]

lemma dot4_neg_right (u v : Fin 4 → ℝ) : dot4 u (-v) = -dot4 u v := by
  unfold dot4
  simp [Finset.sum_neg_distrib]

lemma normSq4_neg (v : Fin 4 → ℝ) : normSq4 (-v) = normSq4 v := by
  unfold normSq4
  rw [dot4_neg_left, dot4_neg_right, neg_neg]

/-- Explicit 4D Hermitian Euclidean Dirac gamma matrices in the chiral Weyl basis
`γ_μ = [[0, σ_μ^E], [(σ_μ^E)ᴴ, 0]]` with `σ^E = [I₂, i σ_x, i σ_y, i σ_z]`,
built directly atop `Dirac.lean`'s Pauli generators (`σx, σy, chiralΓ`). -/
def gammaE : Fin 4 → Matrix (Fin 4) (Fin 4) ℂ
  | 0 => !![0, 0, 1, 0;
            0, 0, 0, 1;
            1, 0, 0, 0;
            0, 1, 0, 0]
  | 1 => !![0, 0, 0, Complex.I;
            0, 0, Complex.I, 0;
            0, -Complex.I, 0, 0;
            -Complex.I, 0, 0, 0]
  | 2 => !![0, 0, 0, 1;
            0, 0, -1, 0;
            0, -1, 0, 0;
            1, 0, 0, 0]
  | 3 => !![0, 0, Complex.I, 0;
            0, 0, 0, -Complex.I;
            -Complex.I, 0, 0, 0;
            0, Complex.I, 0, 0]

/-- Chiral grading matrix `γ₅ := γ₀ γ₁ γ₂ γ₃` (equals `diag(1, 1, -1, -1)`). -/
def gamma5 : Matrix (Fin 4) (Fin 4) ℂ :=
  gammaE 0 * gammaE 1 * gammaE 2 * gammaE 3

/-- Exact diagonal form `γ₅ = diag(1, 1, -1, -1)`. -/
lemma gamma5_eq_diag :
    gamma5 = !![1, 0, 0, 0;
                0, 1, 0, 0;
                0, 0, -1, 0;
                0, 0, 0, -1] := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [gamma5, gammaE, Matrix.mul_apply, Fin.sum_univ_four]

/-- Upper-right `2 × 2` blocks of `gammaE 1, 2, 3` match `i • σx, i • σy, i • chiralΓ`
from `Foundation.Rung2_Matter_3D.Dirac`. -/
lemma gammaE_blocks_match_dirac (a b : Fin 2) :
    gammaE 1 ⟨a.1, by omega⟩ ⟨b.1 + 2, by omega⟩ = Complex.I * Foundation.Rung2.σx a b ∧
    gammaE 2 ⟨a.1, by omega⟩ ⟨b.1 + 2, by omega⟩ = Complex.I * Foundation.Rung2.σy a b ∧
    gammaE 3 ⟨a.1, by omega⟩ ⟨b.1 + 2, by omega⟩ = Complex.I * Foundation.Rung2.chiralΓ a b := by
  fin_cases a <;> fin_cases b <;>
    simp [gammaE, Foundation.Rung2.σx, Foundation.Rung2.σy, Foundation.Rung2.chiralΓ]

private lemma gammaE_sq_0 : gammaE 0 * gammaE 0 = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [gammaE, Matrix.mul_apply, Fin.sum_univ_four]

private lemma gammaE_sq_1 : gammaE 1 * gammaE 1 = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [gammaE, Matrix.mul_apply, Fin.sum_univ_four]

private lemma gammaE_sq_2 : gammaE 2 * gammaE 2 = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [gammaE, Matrix.mul_apply, Fin.sum_univ_four]

private lemma gammaE_sq_3 : gammaE 3 * gammaE 3 = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [gammaE, Matrix.mul_apply, Fin.sum_univ_four]

private lemma gammaE_anti_01 : gammaE 0 * gammaE 1 + gammaE 1 * gammaE 0 = 0 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [gammaE]

private lemma gammaE_anti_02 : gammaE 0 * gammaE 2 + gammaE 2 * gammaE 0 = 0 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [gammaE]

private lemma gammaE_anti_03 : gammaE 0 * gammaE 3 + gammaE 3 * gammaE 0 = 0 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [gammaE]

private lemma gammaE_anti_12 : gammaE 1 * gammaE 2 + gammaE 2 * gammaE 1 = 0 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [gammaE]

private lemma gammaE_anti_13 : gammaE 1 * gammaE 3 + gammaE 3 * gammaE 1 = 0 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [gammaE]

private lemma gammaE_anti_23 : gammaE 2 * gammaE 3 + gammaE 3 * gammaE 2 = 0 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [gammaE]

/-- **Exact 4D Euclidean Clifford Algebra Relations:**
`γ_μᴴ = γ_μ`, `{γ_μ, γ_ν} = 2 δ_{μν} I₄`, `Tr(γ_μ) = 0`, `γ₅ᴴ = γ₅`, `γ₅² = I₄`, `{γ₅, γ_μ} = 0`. -/
theorem gammaE_clifford_algebra :
    (∀ μ : Fin 4, (gammaE μ)ᴴ = gammaE μ) ∧
    (∀ μ ν : Fin 4, gammaE μ * gammaE ν + gammaE ν * gammaE μ =
      (if μ = ν then (2 : ℂ) else 0) • (1 : Matrix (Fin 4) (Fin 4) ℂ)) ∧
    (∀ μ : Fin 4, (gammaE μ).trace = 0) ∧
    (gamma5ᴴ = gamma5) ∧
    (gamma5 * gamma5 = 1) ∧
    (∀ μ : Fin 4, gamma5 * gammaE μ + gammaE μ * gamma5 = 0) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro μ
    ext i j
    fin_cases μ <;> fin_cases i <;> fin_cases j <;>
      simp [gammaE, Matrix.conjTranspose_apply]
  · intro μ ν
    match μ, ν with
    | 0, 0 => rw [if_pos rfl, two_smul, gammaE_sq_0]
    | 0, 1 => rw [if_neg (by decide), zero_smul]; exact gammaE_anti_01
    | 0, 2 => rw [if_neg (by decide), zero_smul]; exact gammaE_anti_02
    | 0, 3 => rw [if_neg (by decide), zero_smul]; exact gammaE_anti_03
    | 1, 0 => rw [if_neg (by decide), zero_smul, add_comm]; exact gammaE_anti_01
    | 1, 1 => rw [if_pos rfl, two_smul, gammaE_sq_1]
    | 1, 2 => rw [if_neg (by decide), zero_smul]; exact gammaE_anti_12
    | 1, 3 => rw [if_neg (by decide), zero_smul]; exact gammaE_anti_13
    | 2, 0 => rw [if_neg (by decide), zero_smul, add_comm]; exact gammaE_anti_02
    | 2, 1 => rw [if_neg (by decide), zero_smul, add_comm]; exact gammaE_anti_12
    | 2, 2 => rw [if_pos rfl, two_smul, gammaE_sq_2]
    | 2, 3 => rw [if_neg (by decide), zero_smul]; exact gammaE_anti_23
    | 3, 0 => rw [if_neg (by decide), zero_smul, add_comm]; exact gammaE_anti_03
    | 3, 1 => rw [if_neg (by decide), zero_smul, add_comm]; exact gammaE_anti_13
    | 3, 2 => rw [if_neg (by decide), zero_smul, add_comm]; exact gammaE_anti_23
    | 3, 3 => rw [if_pos rfl, two_smul, gammaE_sq_3]
  · intro μ
    fin_cases μ <;> simp [gammaE, Matrix.trace, Matrix.diag, Fin.sum_univ_four]
  · rw [gamma5_eq_diag]
    ext i j
    fin_cases i <;> fin_cases j <;> simp [Matrix.conjTranspose_apply]
  · rw [gamma5_eq_diag]
    ext i j
    fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_four]
  · intro μ
    rw [gamma5_eq_diag]
    ext i j
    fin_cases μ <;> fin_cases i <;> fin_cases j <;> simp [gammaE]

/-- Feynman slash `γ · v = ∑_{μ : Fin 4} v_μ γ_μ` for any `v : Fin 4 → ℝ`. -/
def gammaDot (v : Fin 4 → ℝ) : Matrix (Fin 4) (Fin 4) ℂ :=
  ∑ μ : Fin 4, (v μ : ℂ) • gammaE μ

lemma gammaDot_neg (v : Fin 4 → ℝ) : gammaDot (-v) = -gammaDot v := by
  unfold gammaDot
  simp [Finset.sum_neg_distrib]

lemma gammaDot_conjTranspose (v : Fin 4 → ℝ) : (gammaDot v)ᴴ = gammaDot v := by
  unfold gammaDot
  rw [Matrix.conjTranspose_sum]
  refine Finset.sum_congr rfl fun μ _ => ?_
  rw [Matrix.conjTranspose_smul, Complex.star_def, Complex.conj_ofReal,
    gammaE_clifford_algebra.1 μ]

lemma gammaDot_trace (v : Fin 4 → ℝ) : (gammaDot v).trace = 0 := by
  unfold gammaDot
  rw [Matrix.trace_sum]
  refine Finset.sum_eq_zero fun μ _ => ?_
  rw [Matrix.trace_smul, gammaE_clifford_algebra.2.2.1 μ, smul_zero]

lemma gammaDot_anticomm (u v : Fin 4 → ℝ) :
    gammaDot u * gammaDot v + gammaDot v * gammaDot u =
      ((2 * dot4 u v : ℝ) : ℂ) • (1 : Matrix (Fin 4) (Fin 4) ℂ) := by
  unfold gammaDot dot4
  rw [Finset.sum_mul, Finset.sum_mul]
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm (f := fun ν μ => ((v ν : ℂ) • gammaE ν) * ((u μ : ℂ) • gammaE μ))]
  rw [← Finset.sum_add_distrib]
  have hterm :
      (∑ μ : Fin 4,
        ((∑ ν : Fin 4, ((u μ : ℂ) • gammaE μ) * ((v ν : ℂ) • gammaE ν)) +
         (∑ ν : Fin 4, ((v ν : ℂ) • gammaE ν) * ((u μ : ℂ) • gammaE μ)))) =
      ∑ μ : Fin 4, ((2 * (u μ * v μ) : ℝ) : ℂ) • (1 : Matrix (Fin 4) (Fin 4) ℂ) := by
    refine Finset.sum_congr rfl fun μ _ => ?_
    rw [← Finset.sum_add_distrib]
    have hinner : ∀ ν : Fin 4,
        ((u μ : ℂ) • gammaE μ) * ((v ν : ℂ) • gammaE ν) +
          ((v ν : ℂ) • gammaE ν) * ((u μ : ℂ) • gammaE μ) =
        if ν = μ then ((2 * (u μ * v μ) : ℝ) : ℂ) • (1 : Matrix (Fin 4) (Fin 4) ℂ) else 0 := by
      intro ν
      rw [Matrix.smul_mul, Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_smul,
        smul_smul, smul_smul, mul_comm (v ν : ℂ) (u μ : ℂ), ← smul_add,
        gammaE_clifford_algebra.2.1 μ ν]
      by_cases h : ν = μ
      · subst h
        simp only [↓reduceIte, smul_smul]
        congr 1
        push_cast
        ring
      · have hne : μ ≠ ν := Ne.symm h
        simp [h, hne]
    simp_rw [hinner]
    simp
  rw [hterm, ← Finset.sum_smul]
  congr 1
  exact (Complex.ofReal_sum _ _).symm

/-- Exact Clifford squaring identity `(γ · v)² = ‖v‖² I₄` for ALL `v : Fin 4 → ℝ`. -/
theorem gammaDot_sq (v : Fin 4 → ℝ) :
    gammaDot v * gammaDot v = (normSq4 v : ℂ) • (1 : Matrix (Fin 4) (Fin 4) ℂ) := by
  have h := gammaDot_anticomm v v
  have h2 : (2 : ℂ) • (gammaDot v * gammaDot v) =
      (2 : ℂ) • ((normSq4 v : ℂ) • (1 : Matrix (Fin 4) (Fin 4) ℂ)) := by
    rw [two_smul, h, smul_smul]
    congr 1
    unfold normSq4
    push_cast
    ring
  exact smul_right_injective _ (by norm_num : (2 : ℂ) ≠ 0) h2

lemma gamma5_mul_gammaDot_mul_gamma5 (v : Fin 4 → ℝ) :
    gamma5 * gammaDot v * gamma5 = -gammaDot v := by
  unfold gammaDot
  rw [Finset.mul_sum, Finset.sum_mul, ← Finset.sum_neg_distrib]
  refine Finset.sum_congr rfl fun μ _ => ?_
  rw [Matrix.mul_smul, Matrix.smul_mul, ← smul_neg]
  congr 1
  have hanti : gamma5 * gammaE μ = -(gammaE μ * gamma5) :=
    eq_neg_of_add_eq_zero_left (gammaE_clifford_algebra.2.2.2.2.2 μ)
  rw [hanti, Matrix.neg_mul, Matrix.mul_assoc, gammaE_clifford_algebra.2.2.2.2.1, Matrix.mul_one]

lemma trace_gammaDot_mul (u v : Fin 4 → ℝ) :
    (gammaDot u * gammaDot v).trace = ((4 * dot4 u v : ℝ) : ℂ) := by
  have h := congrArg Matrix.trace (gammaDot_anticomm u v)
  rw [Matrix.trace_add, Matrix.trace_mul_comm (gammaDot v) (gammaDot u),
    Matrix.trace_smul, Matrix.trace_one, Fintype.card_fin] at h
  simp only [smul_eq_mul, Nat.cast_ofNat] at h
  push_cast at h ⊢
  linear_combination (1 / 2 : ℂ) * h

/-- Directional hopping matrix `H(r, e) = (4/5)(γ · e) - r I₄` on an arbitrary bond vector `e ∈ ℝ⁴`. -/
def simplexHop (r : ℝ) (e : Fin 4 → ℝ) : Matrix (Fin 4) (Fin 4) ℂ :=
  ((4 / 5 : ℝ) : ℂ) • gammaDot e - (r : ℂ) • (1 : Matrix (Fin 4) (Fin 4) ℂ)

/-- Rank-2 orthogonal projector `P₋(e) = (1/2)(I₄ - γ · e)`. -/
def projMinus (e : Fin 4 → ℝ) : Matrix (Fin 4) (Fin 4) ℂ :=
  ((1 / 2 : ℝ) : ℂ) • ((1 : Matrix (Fin 4) (Fin 4) ℂ) - gammaDot e)

/-- Complementary rank-2 orthogonal projector `P₊(e) = (1/2)(I₄ + γ · e) = P₋(-e)`. -/
def projPlus (e : Fin 4 → ℝ) : Matrix (Fin 4) (Fin 4) ℂ :=
  ((1 / 2 : ℝ) : ℂ) • ((1 : Matrix (Fin 4) (Fin 4) ℂ) + gammaDot e)

lemma projPlus_eq_projMinus_neg (e : Fin 4 → ℝ) : projPlus e = projMinus (-e) := by
  unfold projPlus projMinus
  rw [gammaDot_neg, sub_neg_eq_add]

lemma simplexHop_conjTranspose (r : ℝ) (e : Fin 4 → ℝ) :
    (simplexHop r e)ᴴ = simplexHop r e := by
  unfold simplexHop
  rw [Matrix.conjTranspose_sub, Matrix.conjTranspose_smul, Matrix.conjTranspose_smul,
    Complex.star_def, Complex.conj_ofReal, Complex.conj_ofReal, gammaDot_conjTranspose,
    Matrix.conjTranspose_one]

/-- **Exact Non-Backtracking Product & `r = 4/5` Uniqueness Theorem on Arbitrary Unit Bonds `e ∈ S³`**
(valid on BOTH rigid `4-diamond` and arbitrary disordered 4D living foams):
`H(r, e) * H(r, -e) = (r² - 16/25) I₄`, vanishing iff `r = 4/5 ∨ r = -4/5` (uniquely `r = 4/5` for `r > 0`). -/
theorem simplexHop_backtrack_product_and_uniqueness (r : ℝ) (e : Fin 4 → ℝ) (he : normSq4 e = 1) :
    simplexHop r e * simplexHop r (-e) =
      ((r ^ 2 - 16 / 25 : ℝ) : ℂ) • (1 : Matrix (Fin 4) (Fin 4) ℂ) ∧
    (simplexHop r e * simplexHop r (-e) = 0 ↔ r = 4 / 5 ∨ r = -(4 / 5)) ∧
    (0 < r → (simplexHop r e * simplexHop r (-e) = 0 ↔ r = 4 / 5)) := by
  have hprod : simplexHop r e * simplexHop r (-e) =
      ((r ^ 2 - 16 / 25 : ℝ) : ℂ) • (1 : Matrix (Fin 4) (Fin 4) ℂ) := by
    unfold simplexHop
    rw [gammaDot_neg, smul_neg]
    simp only [Matrix.sub_mul, Matrix.mul_sub, Matrix.mul_neg, Matrix.smul_mul, Matrix.mul_smul,
      Matrix.one_mul, Matrix.mul_one, gammaDot_sq e, he, Complex.ofReal_one, one_smul]
    ext i j
    simp only [Matrix.sub_apply, Matrix.neg_apply, Matrix.smul_apply, smul_eq_mul]
    push_cast
    ring
  have hiff : simplexHop r e * simplexHop r (-e) = 0 ↔ r = 4 / 5 ∨ r = -(4 / 5) := by
    rw [hprod]
    constructor
    · intro h0
      have h00 := congrFun (congrFun h0 0) 0
      simp only [Matrix.smul_apply, Matrix.one_apply_eq, smul_eq_mul, mul_one,
        Matrix.zero_apply, Complex.ofReal_eq_zero] at h00
      have hfac : (r - 4 / 5) * (r + 4 / 5) = 0 := by linarith
      rcases mul_eq_zero.mp hfac with h1 | h2
      · exact Or.inl (by linarith)
      · exact Or.inr (by linarith)
    · rintro (rfl | rfl) <;> norm_num
  refine ⟨hprod, hiff, fun hr => ?_⟩
  rw [hiff]
  constructor
  · rintro (h | h)
    · exact h
    · linarith
  · exact Or.inl

/-- **Complete Rank-2 Projector & `γ₅`-Hermiticity Algebra at `r = 4/5` on Arbitrary Unit Bonds `e ∈ S³`:** -/
theorem simplexHop_r45_projector_properties (e : Fin 4 → ℝ) (he : normSq4 e = 1) :
    simplexHop (4 / 5) e = (-(8 / 5 : ℝ) : ℂ) • projMinus e ∧
    simplexHop (4 / 5) (-e) = (-(8 / 5 : ℝ) : ℂ) • projPlus e ∧
    (projMinus e)ᴴ = projMinus e ∧
    projMinus e * projMinus e = projMinus e ∧
    (projMinus e).trace = 2 ∧
    projMinus e * projMinus (-e) = 0 ∧
    projMinus e + projMinus (-e) = 1 ∧
    gamma5 * (simplexHop (4 / 5) e)ᴴ * gamma5 = simplexHop (4 / 5) (-e) := by
  have hH : simplexHop (4 / 5) e = (-(8 / 5 : ℝ) : ℂ) • projMinus e := by
    unfold simplexHop projMinus
    ext i j
    simp only [Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul]
    push_cast
    ring
  have hHm : simplexHop (4 / 5) (-e) = (-(8 / 5 : ℝ) : ℂ) • projPlus e := by
    unfold simplexHop projPlus
    rw [gammaDot_neg]
    ext i j
    simp only [Matrix.sub_apply, Matrix.add_apply, Matrix.neg_apply, Matrix.smul_apply, smul_eq_mul]
    push_cast
    ring
  have hherm : (projMinus e)ᴴ = projMinus e := by
    unfold projMinus
    rw [Matrix.conjTranspose_smul, Complex.star_def, Complex.conj_ofReal,
      Matrix.conjTranspose_sub, Matrix.conjTranspose_one, gammaDot_conjTranspose]
  have hidem : projMinus e * projMinus e = projMinus e := by
    unfold projMinus
    rw [Matrix.smul_mul, Matrix.mul_smul, smul_smul]
    have hsq : ((1 : Matrix (Fin 4) (Fin 4) ℂ) - gammaDot e) * (1 - gammaDot e) =
        (2 : ℂ) • ((1 : Matrix (Fin 4) (Fin 4) ℂ) - gammaDot e) := by
      calc ((1 : Matrix (Fin 4) (Fin 4) ℂ) - gammaDot e) * (1 - gammaDot e)
          = 1 - gammaDot e - gammaDot e + gammaDot e * gammaDot e := by noncomm_ring
        _ = 1 - gammaDot e - gammaDot e + 1 := by
              rw [gammaDot_sq e, he, Complex.ofReal_one, one_smul]
        _ = (2 : ℂ) • ((1 : Matrix (Fin 4) (Fin 4) ℂ) - gammaDot e) := by
              rw [two_smul]; abel
    rw [hsq, smul_smul]
    congr 1
    push_cast
    ring
  have htr : (projMinus e).trace = 2 := by
    unfold projMinus
    rw [Matrix.trace_smul, Matrix.trace_sub, Matrix.trace_one, Fintype.card_fin,
      gammaDot_trace e, sub_zero, smul_eq_mul]
    push_cast
    ring
  have hnil : projMinus e * projMinus (-e) = 0 := by
    unfold projMinus
    rw [gammaDot_neg, sub_neg_eq_add, Matrix.smul_mul, Matrix.mul_smul, smul_smul]
    have h0 : ((1 : Matrix (Fin 4) (Fin 4) ℂ) - gammaDot e) * (1 + gammaDot e) = 0 := by
      calc ((1 : Matrix (Fin 4) (Fin 4) ℂ) - gammaDot e) * (1 + gammaDot e)
          = 1 - gammaDot e * gammaDot e := by noncomm_ring
        _ = 0 := by rw [gammaDot_sq e, he, Complex.ofReal_one, one_smul, sub_self]
    rw [h0, smul_zero]
  have hsum : projMinus e + projMinus (-e) = 1 := by
    unfold projMinus
    rw [gammaDot_neg, sub_neg_eq_add, ← smul_add]
    ext i j
    simp only [Matrix.smul_apply, Matrix.add_apply, Matrix.sub_apply, smul_eq_mul]
    push_cast
    ring
  have hg5 : gamma5 * (simplexHop (4 / 5) e)ᴴ * gamma5 = simplexHop (4 / 5) (-e) := by
    rw [simplexHop_conjTranspose]
    unfold simplexHop
    rw [Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_smul, Matrix.smul_mul,
      Matrix.mul_smul, Matrix.smul_mul, gamma5_mul_gammaDot_mul_gamma5, Matrix.mul_one,
      gammaE_clifford_algebra.2.2.2.2.1, gammaDot_neg, smul_neg]
  exact ⟨hH, hHm, hherm, hidem, htr, hnil, hsum, hg5⟩

/-- Ordered spinor hopping product along any finite list of bond vectors `steps : List (Fin 4 → ℝ)`. -/
def hopWalkProd : List (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℂ
  | [] => 1
  | e :: rest => simplexHop (4 / 5) e * hopWalkProd rest

lemma hopWalkProd_append (s₁ s₂ : List (Fin 4 → ℝ)) :
    hopWalkProd (s₁ ++ s₂) = hopWalkProd s₁ * hopWalkProd s₂ := by
  induction s₁ with
  | nil => simp [hopWalkProd]
  | cons e rest ih =>
    simp only [List.cons_append, hopWalkProd, ih, Matrix.mul_assoc]

/-- **Immediate Linear Backtracking Annihilation (Arbitrary Rigid or Disordered 4D Foam):**
any finite walk containing an adjacent backtracking pair `[e, -e]` with `‖e‖² = 1` has
identically zero ordered hopping product `hopWalkProd (pre ++ [e, -e] ++ suf) = 0`. -/
theorem hopWalkProd_backtrack_eq_zero (pre suf : List (Fin 4 → ℝ)) (e : Fin 4 → ℝ)
    (he : normSq4 e = 1) :
    hopWalkProd (pre ++ [e, -e] ++ suf) = 0 := by
  rw [hopWalkProd_append, hopWalkProd_append]
  have hpair : hopWalkProd [e, -e] = 0 := by
    simp only [hopWalkProd, Matrix.mul_one]
    exact (simplexHop_backtrack_product_and_uniqueness (4 / 5) e he).2.1.mpr (Or.inl rfl)
  rw [hpair, Matrix.mul_zero, Matrix.zero_mul]

/-- **Immediate Cyclic Backtracking Trace Annihilation:**
any closed walk starting with `e` and ending with `-e` (`‖e‖² = 1`) has vanishing spinor trace
`(hopWalkProd (e :: mid ++ [-e])).trace = 0`. -/
theorem hopWalkProd_cyclic_backtrack_trace_zero (mid : List (Fin 4 → ℝ)) (e : Fin 4 → ℝ)
    (he : normSq4 e = 1) :
    (hopWalkProd (e :: mid ++ [-e])).trace = 0 := by
  have hrew : hopWalkProd (e :: mid ++ [-e]) =
      simplexHop (4 / 5) e * (hopWalkProd mid * simplexHop (4 / 5) (-e)) := by
    simp only [List.cons_append, hopWalkProd, hopWalkProd_append, Matrix.mul_one]
  rw [hrew, Matrix.trace_mul_comm, Matrix.mul_assoc]
  have hneg : normSq4 (-e) = 1 := by rw [normSq4_neg]; exact he
  have h0 : simplexHop (4 / 5) (-e) * simplexHop (4 / 5) e = 0 := by
    have h := (simplexHop_backtrack_product_and_uniqueness (4 / 5) (-e) hneg).2.1.mpr (Or.inl rfl)
    simpa only [neg_neg] using h
  rw [h0, Matrix.mul_zero, Matrix.trace_zero]

/-! ### Coordinate-Free Chair-Hexagon Projector Trace Formula & `4-Diamond` `-1024/125` Theorem -/

/-- **Exact Coordinate-Free Chair-Hexagon Projector Trace Identity:**
for ANY three unit vectors `u, v, w ∈ ℝ⁴` with equal pairwise dot product `α` (`u·v = v·w = w·u = α`),
`Tr(P₋(u) P₊(v) P₋(w) P₊(u) P₋(v) P₊(w)) = -(1/4) (1 - α)³`
and `Tr(H(4/5, u) H(4/5, -v) H(4/5, w) H(4/5, -u) H(4/5, v) H(4/5, -w)) = -(65536/15625) (1 - α)³`. -/
theorem chair_hexagon_projector_trace_general (u v w : Fin 4 → ℝ) (α : ℝ)
    (hu : normSq4 u = 1) (hv : normSq4 v = 1) (hw : normSq4 w = 1)
    (huv : dot4 u v = α) (hvw : dot4 v w = α) (hwu : dot4 w u = α) :
    (projMinus u * projPlus v * projMinus w * projPlus u * projMinus v * projPlus w).trace =
      ((-(1 / 4 : ℝ) * (1 - α) ^ 3 : ℝ) : ℂ) ∧
    (simplexHop (4 / 5) u * simplexHop (4 / 5) (-v) * simplexHop (4 / 5) w *
      simplexHop (4 / 5) (-u) * simplexHop (4 / 5) v * simplexHop (4 / 5) (-w)).trace =
      ((-(65536 / 15625 : ℝ) * (1 - α) ^ 3 : ℝ) : ℂ) := by
  set A : Matrix (Fin 4) (Fin 4) ℂ := gammaDot u
  set B : Matrix (Fin 4) (Fin 4) ℂ := gammaDot v
  set C : Matrix (Fin 4) (Fin 4) ℂ := gammaDot w
  set aC : ℂ := (α : ℂ)
  have hA2 : A * A = 1 := by simpa [A, hu] using gammaDot_sq u
  have hB2 : B * B = 1 := by simpa [B, hv] using gammaDot_sq v
  have hC2 : C * C = 1 := by simpa [C, hw] using gammaDot_sq w
  have hAB : A * B = ((2 : ℂ) * aC) • (1 : Matrix (Fin 4) (Fin 4) ℂ) - B * A := by
    have h := gammaDot_anticomm u v
    rw [huv] at h
    have h' : A * B + B * A = ((2 : ℂ) * aC) • (1 : Matrix (Fin 4) (Fin 4) ℂ) := by
      simpa [A, B, aC] using h
    exact eq_sub_of_add_eq h'
  have hAC : A * C = ((2 : ℂ) * aC) • (1 : Matrix (Fin 4) (Fin 4) ℂ) - C * A := by
    have h := gammaDot_anticomm u w
    rw [dot4_comm, hwu] at h
    have h' : A * C + C * A = ((2 : ℂ) * aC) • (1 : Matrix (Fin 4) (Fin 4) ℂ) := by
      simpa [A, C, aC] using h
    exact eq_sub_of_add_eq h'
  have hCB : C * B = ((2 : ℂ) * aC) • (1 : Matrix (Fin 4) (Fin 4) ℂ) - B * C := by
    have h := gammaDot_anticomm w v
    rw [dot4_comm, hvw] at h
    have h' : C * B + B * C = ((2 : ℂ) * aC) • (1 : Matrix (Fin 4) (Fin 4) ℂ) := by
      simpa [C, B, aC] using h
    exact eq_sub_of_add_eq h'
  -- Step 1: (1 - A)(1 + B)(1 - C)(1 + A) = 2(1 - α)(B - C)(1 + A)
  have hstep1 : (1 - A) * (1 + B) * (1 - C) * (1 + A) =
      (2 * (1 - aC)) • ((B - C) * (1 + A)) := by
    have hA1 : A * (1 + A) = 1 + A := by
      rw [Matrix.mul_add, Matrix.mul_one, hA2, add_comm]
    have h1A : (1 - A) * (1 + A) = 0 := by
      calc (1 - A) * (1 + A) = 1 - A * A := by noncomm_ring
        _ = 0 := by rw [hA2, sub_self]
    have h1BA : (1 - A) * B * (1 + A) = (2 : ℂ) • (B - aC • 1) * (1 + A) := by
      calc (1 - A) * B * (1 + A)
          = (B - A * B) * (1 + A) := by noncomm_ring
        _ = (B - (((2 : ℂ) * aC) • 1 - B * A)) * (1 + A) := by rw [hAB]
        _ = B * (1 + A) - ((2 : ℂ) * aC) • (1 + A) + B * (A * (1 + A)) := by
              rw [sub_sub_eq_add_sub, add_sub_right_comm, Matrix.add_mul, Matrix.sub_mul,
                Matrix.smul_mul, Matrix.one_mul, Matrix.mul_assoc]
        _ = B * (1 + A) - ((2 : ℂ) * aC) • (1 + A) + B * (1 + A) := by rw [hA1]
        _ = (2 : ℂ) • (B - aC • 1) * (1 + A) := by
              rw [Matrix.smul_mul, Matrix.sub_mul, Matrix.smul_mul, Matrix.one_mul,
                smul_sub, smul_smul, two_smul]
              abel
    have h1CA : (1 - A) * C * (1 + A) = (2 : ℂ) • (C - aC • 1) * (1 + A) := by
      calc (1 - A) * C * (1 + A)
          = (C - A * C) * (1 + A) := by noncomm_ring
        _ = (C - (((2 : ℂ) * aC) • 1 - C * A)) * (1 + A) := by rw [hAC]
        _ = C * (1 + A) - ((2 : ℂ) * aC) • (1 + A) + C * (A * (1 + A)) := by
              rw [sub_sub_eq_add_sub, add_sub_right_comm, Matrix.add_mul, Matrix.sub_mul,
                Matrix.smul_mul, Matrix.one_mul, Matrix.mul_assoc]
        _ = C * (1 + A) - ((2 : ℂ) * aC) • (1 + A) + C * (1 + A) := by rw [hA1]
        _ = (2 : ℂ) • (C - aC • 1) * (1 + A) := by
              rw [Matrix.smul_mul, Matrix.sub_mul, Matrix.smul_mul, Matrix.one_mul,
                smul_sub, smul_smul, two_smul]
              abel
    have h1BCA : (1 - A) * (B * C) * (1 + A) = ((2 : ℂ) * aC) • ((B - C) * (1 + A)) := by
      have hABC : A * (B * C) = ((2 : ℂ) * aC) • C - ((2 : ℂ) * aC) • B + B * C * A := by
        calc A * (B * C) = (A * B) * C := (Matrix.mul_assoc _ _ _).symm
          _ = (((2 : ℂ) * aC) • 1 - B * A) * C := by rw [hAB]
          _ = ((2 : ℂ) * aC) • C - B * (A * C) := by
                rw [Matrix.sub_mul, Matrix.smul_mul, Matrix.one_mul, Matrix.mul_assoc]
          _ = ((2 : ℂ) * aC) • C - B * (((2 : ℂ) * aC) • 1 - C * A) := by rw [hAC]
          _ = ((2 : ℂ) * aC) • C - ((2 : ℂ) * aC) • B + B * C * A := by
                rw [Matrix.mul_sub, Matrix.mul_smul, Matrix.mul_one, ← Matrix.mul_assoc]
                abel
      calc (1 - A) * (B * C) * (1 + A)
          = (B * C - A * (B * C)) * (1 + A) := by noncomm_ring
        _ = (B * C - (((2 : ℂ) * aC) • C - ((2 : ℂ) * aC) • B + B * C * A)) * (1 + A) := by
              rw [hABC]
        _ = B * C * (1 + A) - ((2 : ℂ) * aC) • (C * (1 + A)) + ((2 : ℂ) * aC) • (B * (1 + A))
              - B * C * (A * (1 + A)) := by
              simp only [Matrix.sub_mul, Matrix.add_mul, Matrix.smul_mul, Matrix.mul_assoc]
              abel
        _ = ((2 : ℂ) * aC) • ((B - C) * (1 + A)) := by
              rw [hA1, Matrix.sub_mul, smul_sub]
              abel
    have hexp : (1 - A) * (1 + B) * (1 - C) * (1 + A) =
        (1 - A) * (1 + A) + (1 - A) * B * (1 + A) - (1 - A) * C * (1 + A) -
          (1 - A) * (B * C) * (1 + A) := by
      noncomm_ring
    rw [hexp, h1A, zero_add, h1BA, h1CA, h1BCA]
    simp only [Matrix.smul_mul, Matrix.sub_mul, Matrix.one_mul, smul_sub, sub_smul, one_smul,
      mul_smul]
    abel
  -- Step 2: (1 - B)(1 + C)(B - C) = 2(α - 1)(1 - B)
  have hstep2 : (1 - B) * (1 + C) * (B - C) = (2 * (aC - 1)) • (1 - B) := by
    have h1B_B : (1 - B) * B = -(1 - B) := by
      calc (1 - B) * B = B - B * B := by noncomm_ring
        _ = B - 1 := by rw [hB2]
        _ = -(1 - B) := by abel
    have h1C_C : (1 + C) * C = 1 + C := by
      calc (1 + C) * C = C + C * C := by noncomm_ring
        _ = 1 + C := by rw [hC2, add_comm]
    have h1BC : (1 - B) * (1 + C) * B = (1 - B) * ((((2 : ℂ) * aC - 1) • 1) + C) := by
      calc (1 - B) * (1 + C) * B
          = (1 - B) * (B + C * B) := by noncomm_ring
        _ = (1 - B) * (B + (((2 : ℂ) * aC) • 1 - B * C)) := by rw [hCB]
        _ = (1 - B) * B + ((2 : ℂ) * aC) • (1 - B) - ((1 - B) * B) * C := by
              simp only [Matrix.mul_add, Matrix.mul_sub, Matrix.mul_smul, Matrix.mul_one,
                Matrix.mul_assoc]
              abel
        _ = -(1 - B) + ((2 : ℂ) * aC) • (1 - B) + (1 - B) * C := by
              rw [h1B_B, Matrix.neg_mul, sub_neg_eq_add]
        _ = (1 - B) * ((((2 : ℂ) * aC - 1) • 1) + C) := by
              rw [Matrix.mul_add, Matrix.mul_smul, Matrix.mul_one, sub_smul, one_smul]
              abel
    calc (1 - B) * (1 + C) * (B - C)
        = (1 - B) * (1 + C) * B - (1 - B) * ((1 + C) * C) := by
            rw [Matrix.mul_sub, Matrix.mul_assoc (1 - B) (1 + C) C]
      _ = (1 - B) * ((((2 : ℂ) * aC - 1) • 1) + C) - (1 - B) * (1 + C) := by
            rw [h1BC, h1C_C]
      _ = (1 - B) * (((2 : ℂ) * aC - 2) • (1 : Matrix (Fin 4) (Fin 4) ℂ)) := by
            rw [← Matrix.mul_sub]
            congr 1
            ext i j
            simp only [Matrix.sub_apply, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
            ring
      _ = (2 * (aC - 1)) • (1 - B) := by
            rw [Matrix.mul_smul, Matrix.mul_one]
            congr 1
            ring
  -- Step 3: Trace of the 6-fold (1 ± γ·v) product = -16 (1 - α)^3
  have htr6 : ((1 - A) * (1 + B) * (1 - C) * (1 + A) * (1 - B) * (1 + C)).trace =
      -(16 : ℂ) * (1 - aC) ^ 3 := by
    have hrew : ((1 - A) * (1 + B) * (1 - C) * (1 + A) * (1 - B) * (1 + C)).trace =
        (2 * (1 - aC)) * (2 * (aC - 1)) * ((1 + A) * (1 - B)).trace := by
      have h1 : (1 - A) * (1 + B) * (1 - C) * (1 + A) * (1 - B) * (1 + C) =
          (2 * (1 - aC)) • ((B - C) * ((1 + A) * ((1 - B) * (1 + C)))) := by
        rw [hstep1]
        simp only [Matrix.smul_mul, Matrix.mul_assoc]
      rw [h1, Matrix.trace_smul, smul_eq_mul, Matrix.trace_mul_comm (B - C)]
      have h2 : (1 + A) * ((1 - B) * (1 + C)) * (B - C) =
          (1 + A) * ((1 - B) * (1 + C) * (B - C)) := by
        simp only [Matrix.mul_assoc]
      rw [h2, hstep2, Matrix.mul_smul, Matrix.trace_smul, smul_eq_mul, ← mul_assoc]
    have htr2 : ((1 + A) * (1 - B)).trace = 4 * (1 - aC) := by
      have hexp : (1 + A) * (1 - B) = 1 + A - B - A * B := by noncomm_ring
      rw [hexp, Matrix.trace_sub, Matrix.trace_sub, Matrix.trace_add, Matrix.trace_one,
        Fintype.card_fin]
      have htA : A.trace = 0 := gammaDot_trace u
      have htB : B.trace = 0 := gammaDot_trace v
      have htAB : (A * B).trace = 4 * aC := by
        simpa [A, B, aC, huv] using trace_gammaDot_mul u v
      rw [htA, htB, htAB]
      norm_num
      ring
    rw [hrew, htr2]
    ring
  have hP : (projMinus u * projPlus v * projMinus w * projPlus u * projMinus v * projPlus w).trace =
      ((-(1 / 4 : ℝ) * (1 - α) ^ 3 : ℝ) : ℂ) := by
    have hprodP : projMinus u * projPlus v * projMinus w * projPlus u * projMinus v * projPlus w =
        ((1 / 64 : ℝ) : ℂ) • ((1 - A) * (1 + B) * (1 - C) * (1 + A) * (1 - B) * (1 + C)) := by
      unfold projMinus projPlus
      simp only [Matrix.smul_mul, Matrix.mul_smul, smul_smul, A, B, C]
      congr 1
      push_cast
      ring
    rw [hprodP, Matrix.trace_smul, htr6, smul_eq_mul]
    simp only [aC]
    push_cast
    ring
  refine ⟨hP, ?_⟩
  have hHu := (simplexHop_r45_projector_properties u hu).1
  have hHv := (simplexHop_r45_projector_properties v hv).1
  have hHw := (simplexHop_r45_projector_properties w hw).1
  have hHmu := (simplexHop_r45_projector_properties u hu).2.1
  have hHmv := (simplexHop_r45_projector_properties v hv).2.1
  have hHmw := (simplexHop_r45_projector_properties w hw).2.1
  rw [hHu, hHmv, hHw, hHmu, hHv, hHmw]
  simp only [Matrix.smul_mul, Matrix.mul_smul, smul_smul, Matrix.trace_smul, hP, smul_eq_mul]
  push_cast
  ring

/-- The 5 `4-Diamond` regular 4-simplex unit bond vectors `δ̂_a ∈ ℝ⁴`, obtained directly from
Module 44's `bond4R` via the exact orthonormal `H₄` basis `h4BasisVec / √(h4BasisNormSq)`
normalized by `1 / √20`. -/
def simplexUnit4 (a : Fin 5) (k : Fin 4) : ℝ :=
  (∑ j : Fin 5, bond4R a j * h4BasisVec k j) / (Real.sqrt 20 * Real.sqrt (h4BasisNormSq k))

lemma h4BasisNormSq_pos (k : Fin 4) : 0 < h4BasisNormSq k := by
  fin_cases k <;> simp [h4BasisNormSq]

private lemma h4_parseval (u v : Fin 5 → ℝ) (hu : u ∈ H4Submodule) (hv : v ∈ H4Submodule) :
    (∑ k : Fin 4,
      (∑ j : Fin 5, u j * h4BasisVec k j) * (∑ j : Fin 5, v j * h4BasisVec k j) /
        h4BasisNormSq k) =
      ∑ j : Fin 5, u j * v j := by
  have hu0 : (∑ j : Fin 5, u j) = 0 := hu
  have hv0 : (∑ j : Fin 5, v j) = 0 := hv
  rw [Fin.sum_univ_five] at hu0 hv0
  simp only [Fin.sum_univ_four, Fin.sum_univ_five, h4BasisVec, h4BasisNormSq,
    Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.cons_val_three,
    Matrix.cons_val_four, Matrix.head_cons, Matrix.tail_cons]
  have hu4 : u 4 = -(u 0 + u 1 + u 2 + u 3) := by linarith
  have hv4 : v 4 = -(v 0 + v 1 + v 2 + v 3) := by linarith
  rw [hu4, hv4]
  ring

/-- **Exact `4-Diamond` Unit Simplex Geometry Bridged from Module 44's `bond4R`:**
1. `normSq4 (simplexUnit4 a) = 1`;
2. `dot4 (simplexUnit4 a) (simplexUnit4 b) = if a = b then 1 else -1/4`;
3. `∑ a : Fin 5, simplexUnit4 a k = 0`;
4. Exact rank-2 frame isotropy `∑ a : Fin 5, (dot4 (simplexUnit4 a) k)² = (5/4) normSq4 k`;
5. Explicit nonzero `S₅` cubic bond tensor component `∑ a : Fin 5, (simplexUnit4 a 3)³ = -15/16 ≠ 0`. -/
theorem simplexUnit4_geometry :
    (∀ a : Fin 5, normSq4 (simplexUnit4 a) = 1) ∧
    (∀ a b : Fin 5, dot4 (simplexUnit4 a) (simplexUnit4 b) = if a = b then 1 else -(1 / 4 : ℝ)) ∧
    (∀ k : Fin 4, (∑ a : Fin 5, simplexUnit4 a k) = 0) ∧
    (∀ k : Fin 4 → ℝ, (∑ a : Fin 5, dot4 (simplexUnit4 a) k ^ 2) = (5 / 4 : ℝ) * normSq4 k) ∧
    ((∑ a : Fin 5, simplexUnit4 a 3 ^ 3) = -(15 / 16 : ℝ) ∧
      (∑ a : Fin 5, simplexUnit4 a 3 ^ 3) ≠ 0) := by
  have hdot : ∀ a b : Fin 5,
      dot4 (simplexUnit4 a) (simplexUnit4 b) = if a = b then 1 else -(1 / 4 : ℝ) := by
    intro a b
    unfold dot4 simplexUnit4
    have hstep :
        (∑ k : Fin 4,
          ((∑ j : Fin 5, bond4R a j * h4BasisVec k j) / (Real.sqrt 20 * Real.sqrt (h4BasisNormSq k))) *
          ((∑ j : Fin 5, bond4R b j * h4BasisVec k j) / (Real.sqrt 20 * Real.sqrt (h4BasisNormSq k)))) =
        (1 / 20 : ℝ) * ∑ k : Fin 4,
          (∑ j : Fin 5, bond4R a j * h4BasisVec k j) * (∑ j : Fin 5, bond4R b j * h4BasisVec k j) /
            h4BasisNormSq k := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun k _ => ?_
      have h20 : Real.sqrt 20 ^ 2 = 20 := Real.sq_sqrt (by norm_num)
      have hnk : Real.sqrt (h4BasisNormSq k) ^ 2 = h4BasisNormSq k :=
        Real.sq_sqrt (h4BasisNormSq_pos k).le
      have h20ne : Real.sqrt 20 ≠ 0 := by positivity
      have hnkne : Real.sqrt (h4BasisNormSq k) ≠ 0 := Real.sqrt_ne_zero'.mpr (h4BasisNormSq_pos k)
      have hnk0 : h4BasisNormSq k ≠ 0 := (h4BasisNormSq_pos k).ne'
      field_simp [h20ne, hnkne, hnk0]
      rw [h20, hnk]
      ring
    rw [hstep, h4_parseval (bond4R a) (bond4R b)
      (four_simplex_geometry_and_isotropy.1 a) (four_simplex_geometry_and_isotropy.1 b),
      four_simplex_geometry_and_isotropy.2.2.1 a b]
    split_ifs <;> norm_num
  have hnorm : ∀ a : Fin 5, normSq4 (simplexUnit4 a) = 1 := fun a => by
    unfold normSq4; simpa using hdot a a
  have hsum : ∀ k : Fin 4, (∑ a : Fin 5, simplexUnit4 a k) = 0 := by
    intro k
    unfold simplexUnit4
    rw [← Finset.sum_div]
    have hnum : (∑ a : Fin 5, ∑ j : Fin 5, bond4R a j * h4BasisVec k j) = 0 := by
      rw [Finset.sum_comm]
      refine Finset.sum_eq_zero fun j _ => ?_
      rw [← Finset.sum_mul, four_simplex_geometry_and_isotropy.2.1 j, zero_mul]
    rw [hnum, zero_div]
  have hframe : ∀ k : Fin 4 → ℝ,
      (∑ a : Fin 5, dot4 (simplexUnit4 a) k ^ 2) = (5 / 4 : ℝ) * normSq4 k := by
    intro k
    let w : Fin 5 → ℝ := fun j =>
      ∑ μ : Fin 4, (k μ / Real.sqrt (h4BasisNormSq μ)) * h4BasisVec μ j
    have hw_mem : w ∈ H4Submodule := by
      show (∑ j : Fin 5, ∑ μ : Fin 4, (k μ / Real.sqrt (h4BasisNormSq μ)) * h4BasisVec μ j) = 0
      rw [Finset.sum_comm]
      refine Finset.sum_eq_zero fun μ _ => ?_
      rw [← Finset.mul_sum, h4BasisVec_mem_and_orthogonal.1 μ, mul_zero]
    have hw_norm : (∑ j : Fin 5, w j * w j) = normSq4 k := by
      have h0 : (∑ j : Fin 5, w j * w j) =
          ∑ μ : Fin 4, ∑ ν : Fin 4,
            (k μ / Real.sqrt (h4BasisNormSq μ)) * (k ν / Real.sqrt (h4BasisNormSq ν)) *
              (∑ j : Fin 5, h4BasisVec μ j * h4BasisVec ν j) := by
        simp only [w, Finset.sum_mul, Finset.mul_sum]
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun μ _ => ?_
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun ν _ => ?_
        refine Finset.sum_congr rfl fun j _ => by ring
      rw [h0]
      unfold normSq4 dot4
      refine Finset.sum_congr rfl fun μ _ => ?_
      have hinner : ∀ ν : Fin 4,
          (k μ / Real.sqrt (h4BasisNormSq μ)) * (k ν / Real.sqrt (h4BasisNormSq ν)) *
            (∑ j : Fin 5, h4BasisVec μ j * h4BasisVec ν j) =
          if ν = μ then k μ * k μ else 0 := by
        intro ν
        rw [h4BasisVec_mem_and_orthogonal.2 μ ν]
        by_cases h : ν = μ
        · subst h
          simp only [↓reduceIte]
          have hsq : Real.sqrt (h4BasisNormSq ν) ^ 2 = h4BasisNormSq ν :=
            Real.sq_sqrt (h4BasisNormSq_pos ν).le
          have hne : Real.sqrt (h4BasisNormSq ν) ≠ 0 :=
            Real.sqrt_ne_zero'.mpr (h4BasisNormSq_pos ν)
          field_simp [hne]
          rw [hsq]
        · have hne : μ ≠ ν := Ne.symm h
          simp [h, hne]
      simp_rw [hinner]
      simp
    have hdot_w : ∀ a : Fin 5,
        dot4 (simplexUnit4 a) k = (∑ j : Fin 5, bond4R a j * w j) / Real.sqrt 20 := by
      intro a
      unfold dot4 simplexUnit4
      have h1 : (∑ μ : Fin 4,
            ((∑ j : Fin 5, bond4R a j * h4BasisVec μ j) /
              (Real.sqrt 20 * Real.sqrt (h4BasisNormSq μ))) * k μ) =
          ∑ μ : Fin 4, ∑ j : Fin 5,
            (bond4R a j * (k μ / Real.sqrt (h4BasisNormSq μ) * h4BasisVec μ j)) / Real.sqrt 20 := by
        refine Finset.sum_congr rfl fun μ _ => ?_
        rw [Finset.sum_div, Finset.sum_mul]
        refine Finset.sum_congr rfl fun j _ => by ring
      rw [h1, Finset.sum_comm, Finset.sum_div]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [Finset.mul_sum, Finset.sum_div]
    simp_rw [hdot_w, div_pow, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 20), ← Finset.sum_div]
    have hquad : (∑ a : Fin 5, (∑ j : Fin 5, bond4R a j * w j) ^ 2) = 25 * (∑ j : Fin 5, w j * w j) := by
      have hiso := four_simplex_geometry_and_isotropy.2.2.2.2.2 w hw_mem
      have hlhs : (∑ a : Fin 5, (∑ j : Fin 5, bond4R a j * w j) ^ 2) =
          ∑ i : Fin 5, w i * (FourDiamondA4Su5AndRouteDPrimeGaugeSplit.bond4Rank2Tensor.mulVec w i) := by
        simp only [Matrix.mulVec, dotProduct, FourDiamondA4Su5AndRouteDPrimeGaugeSplit.bond4Rank2Tensor,
          Matrix.of_apply, sq, Finset.sum_mul, Finset.mul_sum]
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun j _ => ?_
        refine Finset.sum_congr rfl fun a _ => by ring
      rw [hlhs, hiso]
      simp only [Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => by ring
    rw [hquad, hw_norm]
    ring
  have hcubic : (∑ a : Fin 5, simplexUnit4 a 3 ^ 3) = -(15 / 16 : ℝ) := by
    have hval : ∀ a : Fin 5, simplexUnit4 a 3 = if a = 4 then -1 else 1 / 4 := by
      intro a
      unfold simplexUnit4
      have hsq20 : Real.sqrt 20 * Real.sqrt 20 = 20 := Real.mul_self_sqrt (by norm_num)
      fin_cases a <;>
        simp [bond4R, bond4Z, h4BasisVec, h4BasisNormSq, Fin.sum_univ_five, hsq20] <;>
        norm_num
    simp_rw [hval]
    rw [Fin.sum_univ_five]
    simp only [Fin.reduceEq, ↓reduceIte]
    norm_num
  exact ⟨hnorm, hdot, hsum, hframe, hcubic, by rw [hcubic]; norm_num⟩

/-- Ordered 6-bond `r = 4/5` spinor hopping product around the `4-diamond` chair hexagon
`(a, b, c, a, b, c)`. -/
def chairHex4HopProd (a b c : Fin 5) : Matrix (Fin 4) (Fin 4) ℂ :=
  simplexHop (4 / 5) (simplexUnit4 a) * simplexHop (4 / 5) (-(simplexUnit4 b)) *
  simplexHop (4 / 5) (simplexUnit4 c) * simplexHop (4 / 5) (-(simplexUnit4 a)) *
  simplexHop (4 / 5) (simplexUnit4 b) * simplexHop (4 / 5) (-(simplexUnit4 c))

/-- **Exact `4-Diamond` Chair-Hexagon Spinor Trace `-1024/125` Across ALL `60` Oriented Chair Hexagons:** -/
theorem four_diamond_chair_hexagon_trace_exact {a b c : Fin 5}
    (hab : a ≠ b) (hbc : b ≠ c) (hca : c ≠ a) :
    (chairHex4HopProd a b c).trace =
      ((-(1024 / 125 : ℝ) : ℝ) : ℂ) := by
  unfold chairHex4HopProd
  have h := (chair_hexagon_projector_trace_general
    (simplexUnit4 a) (simplexUnit4 b) (simplexUnit4 c) (-(1 / 4 : ℝ))
    (simplexUnit4_geometry.1 a) (simplexUnit4_geometry.1 b) (simplexUnit4_geometry.1 c)
    (by rw [simplexUnit4_geometry.2.1 a b, if_neg hab])
    (by rw [simplexUnit4_geometry.2.1 b c, if_neg hbc])
    (by rw [simplexUnit4_geometry.2.1 c a, if_neg hca])).2
  rw [h]
  congr 1
  norm_num

/-- Concrete antisymmetric `SpineGauge.Twist 6` carrying the 6 oriented Peierls phases of the
4D `4-diamond` chair hexagon `(a, b, c)` rooted at A-site `x` (`Mod44.chairHex4Flux`). -/
def chairHex4Twist (phase : (Fin 5 → ℤ) → Fin 5 → ℝ) (x : Fin 5 → ℤ) (a b c : Fin 5) : Twist 6 :=
  let x₁ : Fin 5 → ℤ := fun j => x j + bond4Z a j - bond4Z b j
  let x₂ : Fin 5 → ℤ := fun j => x₁ j + bond4Z c j - bond4Z a j
  fun i j =>
    match i.1, j.1 with
    | 0, 1 => (phase x a : Real.Angle)
    | 1, 0 => -(phase x a : Real.Angle)
    | 1, 2 => -(phase x₁ b : Real.Angle)
    | 2, 1 => (phase x₁ b : Real.Angle)
    | 2, 3 => (phase x₁ c : Real.Angle)
    | 3, 2 => -(phase x₁ c : Real.Angle)
    | 3, 4 => -(phase x₂ a : Real.Angle)
    | 4, 3 => (phase x₂ a : Real.Angle)
    | 4, 5 => (phase x₂ b : Real.Angle)
    | 5, 4 => -(phase x₂ b : Real.Angle)
    | 5, 0 => -(phase x c : Real.Angle)
    | 0, 5 => (phase x c : Real.Angle)
    | _, _ => 0

lemma chairHex4Twist_antisymm (phase : (Fin 5 → ℤ) → Fin 5 → ℝ) (x : Fin 5 → ℤ)
    (a b c : Fin 5) (i j : Fin 6) :
    chairHex4Twist phase x a b c j i = -chairHex4Twist phase x a b c i j := by
  fin_cases i <;> fin_cases j <;> simp [chairHex4Twist]

lemma chairHex4Twist_holonomy_eq (phase : (Fin 5 → ℤ) → Fin 5 → ℝ) (x : Fin 5 → ℤ)
    (a b c : Fin 5) :
    holonomy (chairHex4Twist phase x a b c) hexWalk6 6 =
      (chairHex4Flux phase x a b c : Real.Angle) := by
  unfold holonomy chairHex4Flux walkFlux6_4d
  have hclose : (fun j : Fin 5 =>
      ((x j + bond4Z a j - bond4Z b j) + bond4Z c j - bond4Z a j) +
        bond4Z b j - bond4Z c j) = x := by
    funext j; ring
  dsimp only
  rw [hclose]
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, hexWalk6, chairHex4Twist,
    Real.Angle.coe_add, Real.Angle.coe_sub]
  abel

/-! ### `8 × 8` Bipartite `r = 4/5` Momentum-Space Operator & Exact 4D Inversion Symmetry -/

/-- `2 × 2` block constructor on `Fin 2 × Fin 4` (`A/B` sublattice `⊗` 4-spinor). -/
def block2x4 (A B C D : Matrix (Fin 4) (Fin 4) ℂ) : Matrix (Fin 2 × Fin 4) (Fin 2 × Fin 4) ℂ :=
  Matrix.of fun ⟨s₁, i⟩ ⟨s₂, j⟩ =>
    match s₁, s₂ with
    | 0, 0 => A i j
    | 0, 1 => B i j
    | 1, 0 => C i j
    | 1, 1 => D i j

private lemma block2x4_mul (A₁ B₁ C₁ D₁ A₂ B₂ C₂ D₂ : Matrix (Fin 4) (Fin 4) ℂ) :
    block2x4 A₁ B₁ C₁ D₁ * block2x4 A₂ B₂ C₂ D₂ =
      block2x4 (A₁ * A₂ + B₁ * C₂) (A₁ * B₂ + B₁ * D₂)
               (C₁ * A₂ + D₁ * C₂) (C₁ * B₂ + D₁ * D₂) := by
  ext ⟨s₁, i⟩ ⟨s₂, j⟩
  fin_cases s₁ <;> fin_cases s₂ <;>
    simp [block2x4, Matrix.mul_apply, Fintype.sum_prod_type, Fin.sum_univ_two]

private lemma block2x4_conjTranspose (A B C D : Matrix (Fin 4) (Fin 4) ℂ) :
    (block2x4 A B C D)ᴴ = block2x4 Aᴴ Cᴴ Bᴴ Dᴴ := by
  ext ⟨s₁, i⟩ ⟨s₂, j⟩
  fin_cases s₁ <;> fin_cases s₂ <;> simp [block2x4, Matrix.conjTranspose_apply]

/-- `A → B` hopping block `D_{AB}(k) = ∑_a e^{i δ̂_a · k} H(4/5, δ̂_a)`. -/
def D8_AB (k : Fin 4 → ℝ) : Matrix (Fin 4) (Fin 4) ℂ :=
  ∑ a : Fin 5, Complex.exp (Complex.I * (dot4 (simplexUnit4 a) k : ℂ)) •
    simplexHop (4 / 5) (simplexUnit4 a)

/-- `B → A` hopping block `D_{BA}(k) = ∑_a e^{-i δ̂_a · k} H(4/5, -δ̂_a)`. -/
def D8_BA (k : Fin 4 → ℝ) : Matrix (Fin 4) (Fin 4) ℂ :=
  ∑ a : Fin 5, Complex.exp (-(Complex.I * (dot4 (simplexUnit4 a) k : ℂ))) •
    simplexHop (4 / 5) (-(simplexUnit4 a))

/-- `8 × 8` bipartite `r = 4/5` `4-Diamond` momentum-space fermion operator `D_{r=4/5}(m, k)` on
`Fin 2 × Fin 4` (`A/B` sublattice `⊗` 4-component Dirac spinor). -/
def D8_r45 (m : ℝ) (k : Fin 4 → ℝ) : Matrix (Fin 2 × Fin 4) (Fin 2 × Fin 4) ℂ :=
  block2x4 (((m + 4 : ℝ) : ℂ) • 1) (D8_AB k) (D8_BA k) (((m + 4 : ℝ) : ℂ) • 1)

/-- Exact 4D inversion operator `I = σ_x^{sub} ⊗ γ₅` on `Fin 2 × Fin 4`. -/
def invOp8 : Matrix (Fin 2 × Fin 4) (Fin 2 × Fin 4) ℂ :=
  Foundation.Rung2.σx ⊗ₖ gamma5

/-- `8 × 8` chiral grading operator `Γ₅ = I₂ ⊗ γ₅` on `Fin 2 × Fin 4`. -/
def Gamma5_8 : Matrix (Fin 2 × Fin 4) (Fin 2 × Fin 4) ℂ :=
  (1 : Matrix (Fin 2) (Fin 2) ℂ) ⊗ₖ gamma5

private lemma invOp8_eq_block2x4 : invOp8 = block2x4 0 gamma5 gamma5 0 := by
  ext ⟨s₁, i⟩ ⟨s₂, j⟩
  fin_cases s₁ <;> fin_cases s₂ <;>
    simp [invOp8, block2x4, Foundation.Rung2.σx]

private lemma Gamma5_8_eq_block2x4 : Gamma5_8 = block2x4 gamma5 0 0 gamma5 := by
  ext ⟨s₁, i⟩ ⟨s₂, j⟩
  fin_cases s₁ <;> fin_cases s₂ <;> simp [Gamma5_8, block2x4]

/-- **Exact 4D Inversion Symmetry & `Γ₅`-Hermiticity of `D_{r=4/5}(m, k)`:**
1. `Iᴴ = I`, `I² = I₈`, `Γ₅ᴴ = Γ₅`, `Γ₅² = I₈`;
2. `I * D8_r45 m k * I = D8_r45 m (-k)` for ALL `m : ℝ, k : Fin 4 → ℝ`;
3. `Γ₅ * (D8_r45 m k)ᴴ * Γ₅ = D8_r45 m k` for ALL `m : ℝ, k : Fin 4 → ℝ`. -/
theorem D8_r45_inversion_and_gamma5_hermiticity (m : ℝ) (k : Fin 4 → ℝ) :
    invOp8ᴴ = invOp8 ∧
    invOp8 * invOp8 = 1 ∧
    Gamma5_8ᴴ = Gamma5_8 ∧
    Gamma5_8 * Gamma5_8 = 1 ∧
    invOp8 * D8_r45 m k * invOp8 = D8_r45 m (-k) ∧
    Gamma5_8 * (D8_r45 m k)ᴴ * Gamma5_8 = D8_r45 m k := by
  have hσxH : Foundation.Rung2.σxᴴ = Foundation.Rung2.σx := by
    ext a b; fin_cases a <;> fin_cases b <;> simp [Foundation.Rung2.σx, Matrix.conjTranspose_apply]
  have hIH : invOp8ᴴ = invOp8 := by
    unfold invOp8
    rw [Matrix.conjTranspose_kronecker, hσxH, gammaE_clifford_algebra.2.2.2.1]
  have hI2 : invOp8 * invOp8 = 1 := by
    unfold invOp8
    rw [← Matrix.mul_kronecker_mul, Foundation.Rung2.pauli_sq_x, gammaE_clifford_algebra.2.2.2.2.1,
      Matrix.one_kronecker_one]
  have hGH : Gamma5_8ᴴ = Gamma5_8 := by
    unfold Gamma5_8
    rw [Matrix.conjTranspose_kronecker, Matrix.conjTranspose_one, gammaE_clifford_algebra.2.2.2.1]
  have hG2 : Gamma5_8 * Gamma5_8 = 1 := by
    unfold Gamma5_8
    rw [← Matrix.mul_kronecker_mul, Matrix.mul_one, gammaE_clifford_algebra.2.2.2.2.1,
      Matrix.one_kronecker_one]
  have hg5_diag : gamma5 * (((m + 4 : ℝ) : ℂ) • (1 : Matrix (Fin 4) (Fin 4) ℂ)) * gamma5 =
      ((m + 4 : ℝ) : ℂ) • 1 := by
    rw [Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_one, gammaE_clifford_algebra.2.2.2.2.1]
  have hg5_diagH : (((m + 4 : ℝ) : ℂ) • (1 : Matrix (Fin 4) (Fin 4) ℂ))ᴴ =
      ((m + 4 : ℝ) : ℂ) • 1 := by
    rw [Matrix.conjTranspose_smul, Complex.star_def, Complex.conj_ofReal, Matrix.conjTranspose_one]
  have hg5_BA : gamma5 * D8_BA k * gamma5 = D8_AB (-k) := by
    unfold D8_BA D8_AB
    rw [Finset.mul_sum, Finset.sum_mul]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [Matrix.mul_smul, Matrix.smul_mul, dot4_neg_right, Complex.ofReal_neg, mul_neg]
    congr 1
    have h := (simplexHop_r45_projector_properties (-(simplexUnit4 a))
      (by rw [normSq4_neg]; exact simplexUnit4_geometry.1 a)).2.2.2.2.2.2.2
    rw [simplexHop_conjTranspose, neg_neg] at h
    exact h
  have hg5_AB : gamma5 * D8_AB k * gamma5 = D8_BA (-k) := by
    unfold D8_AB D8_BA
    rw [Finset.mul_sum, Finset.sum_mul]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [Matrix.mul_smul, Matrix.smul_mul, dot4_neg_right, Complex.ofReal_neg, mul_neg, neg_neg]
    congr 1
    have h := (simplexHop_r45_projector_properties (simplexUnit4 a)
      (simplexUnit4_geometry.1 a)).2.2.2.2.2.2.2
    rw [simplexHop_conjTranspose] at h
    exact h
  have hg5_BAH : gamma5 * (D8_BA k)ᴴ * gamma5 = D8_AB k := by
    unfold D8_BA D8_AB
    rw [Matrix.conjTranspose_sum, Finset.mul_sum, Finset.sum_mul]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [Matrix.conjTranspose_smul, Matrix.mul_smul, Matrix.smul_mul]
    have hexp : star (Complex.exp (-(Complex.I * (dot4 (simplexUnit4 a) k : ℂ)))) =
        Complex.exp (Complex.I * (dot4 (simplexUnit4 a) k : ℂ)) := by
      rw [Complex.star_def, ← Complex.exp_conj]
      simp
    have h := (simplexHop_r45_projector_properties (-(simplexUnit4 a))
      (by rw [normSq4_neg]; exact simplexUnit4_geometry.1 a)).2.2.2.2.2.2.2
    rw [neg_neg] at h
    rw [hexp, h]
  have hg5_ABH : gamma5 * (D8_AB k)ᴴ * gamma5 = D8_BA k := by
    unfold D8_AB D8_BA
    rw [Matrix.conjTranspose_sum, Finset.mul_sum, Finset.sum_mul]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [Matrix.conjTranspose_smul, Matrix.mul_smul, Matrix.smul_mul]
    have hexp : star (Complex.exp (Complex.I * (dot4 (simplexUnit4 a) k : ℂ))) =
        Complex.exp (-(Complex.I * (dot4 (simplexUnit4 a) k : ℂ))) := by
      rw [Complex.star_def, ← Complex.exp_conj]
      simp
    have h := (simplexHop_r45_projector_properties (simplexUnit4 a)
      (simplexUnit4_geometry.1 a)).2.2.2.2.2.2.2
    rw [hexp, h]
  have hinv : invOp8 * D8_r45 m k * invOp8 = D8_r45 m (-k) := by
    rw [invOp8_eq_block2x4, D8_r45, D8_r45, block2x4_mul, block2x4_mul]
    simp only [Matrix.zero_mul, Matrix.mul_zero, zero_add, add_zero, hg5_diag, hg5_BA, hg5_AB]
  have hg5h : Gamma5_8 * (D8_r45 m k)ᴴ * Gamma5_8 = D8_r45 m k := by
    rw [Gamma5_8_eq_block2x4, D8_r45, block2x4_conjTranspose, block2x4_mul, block2x4_mul]
    simp only [Matrix.zero_mul, Matrix.mul_zero, zero_add, add_zero, hg5_diagH, hg5_diag,
      hg5_BAH, hg5_ABH]
  exact ⟨hIH, hI2, hGH, hG2, hinv, hg5h⟩

/-- Helper: `iteratedDeriv n (fun t => g (-t)) x = (-1)^n * iteratedDeriv n g (-x)` unconditionally. -/
private lemma iteratedDeriv_comp_neg_real (g : ℝ → ℝ) :
    ∀ (n : ℕ) (x : ℝ), iteratedDeriv n (fun t => g (-t)) x = (-1 : ℝ) ^ n * iteratedDeriv n g (-x)
  | 0, x => by simp
  | n + 1, x => by
    rw [iteratedDeriv_succ, iteratedDeriv_succ]
    have hfn : iteratedDeriv n (fun t => g (-t)) =
        fun t => (-1 : ℝ) ^ n * iteratedDeriv n g (-t) :=
      funext (iteratedDeriv_comp_neg_real g n)
    rw [hfn, deriv_const_mul_field']
    dsimp only
    rw [deriv_comp_neg]
    ring

/-- **Exact Odd-Order Scalar Blocking Corollary:**
every even real function `f(-k) = f(k)` on `ℝ⁴` (in particular `Tr((D8_r45 m k)^n).re`,
`Tr(((D8_r45 m k)ᴴ * D8_r45 m k)^n).re`, and `(D8_r45 m k).det.re`) has identically vanishing
odd directional derivatives `iteratedDeriv (2 * j + 1) (fun t => f (t • v)) 0 = 0` for ALL `j : ℕ`
and ALL directions `v : Fin 4 → ℝ` (blocking cubic `O(k³)` scalar terms at `j = 1`!). -/
theorem even_scalar_odd_directional_derivs_zero
    (f : (Fin 4 → ℝ) → ℝ) (heven : ∀ k : Fin 4 → ℝ, f (-k) = f k)
    (v : Fin 4 → ℝ) (j : ℕ) :
    iteratedDeriv (2 * j + 1) (fun t : ℝ => f (t • v)) 0 = 0 := by
  let g : ℝ → ℝ := fun t => f (t • v)
  have hg : (fun t => g (-t)) = g := by
    funext t
    simp only [g, neg_smul, heven]
  have h := iteratedDeriv_comp_neg_real g (2 * j + 1) 0
  rw [hg, neg_zero] at h
  have hpow : (-1 : ℝ) ^ (2 * j + 1) = -1 := by
    rw [pow_succ, pow_mul]; norm_num
  rw [hpow] at h
  linarith

private lemma contDiff_matrix_mul {ι : Type*} [Fintype ι]
    (M N : ℝ → Matrix ι ι ℂ)
    (hM : ∀ i j, ContDiff ℝ ⊤ (fun t => M t i j))
    (hN : ∀ i j, ContDiff ℝ ⊤ (fun t => N t i j)) :
    ∀ i j, ContDiff ℝ ⊤ (fun t => (M t * N t) i j) := by
  intro i j
  simp_rw [Matrix.mul_apply]
  exact ContDiff.sum fun k _ => (hM i k).mul (hN k j)

private lemma contDiff_matrix_pow {ι : Type*} [Fintype ι] [DecidableEq ι]
    (M : ℝ → Matrix ι ι ℂ)
    (hM : ∀ i j, ContDiff ℝ ⊤ (fun t => M t i j)) :
    ∀ (n : ℕ) (i j : ι), ContDiff ℝ ⊤ (fun t => ((M t) ^ n) i j)
  | 0, i, j => by simp only [pow_zero]; exact contDiff_const
  | n + 1, i, j => by
      simp_rw [pow_succ]
      exact contDiff_matrix_mul (fun t => M t ^ n) M (contDiff_matrix_pow M hM n) hM i j

private lemma contDiff_D8_r45_entry (m : ℝ) (v : Fin 4 → ℝ) :
    ∀ i j : Fin 2 × Fin 4, ContDiff ℝ ⊤ (fun t : ℝ => D8_r45 m (t • v) i j) := by
  have hexp : ∀ (c : ℝ),
      ContDiff ℝ ⊤ (fun t : ℝ => Complex.exp (Complex.I * ((t * c : ℝ) : ℂ))) := by
    intro c
    have hlin : ContDiff ℝ ⊤ (fun t : ℝ => Complex.I * ((t * c : ℝ) : ℂ)) :=
      contDiff_const.mul (Complex.ofRealCLM.contDiff.comp (contDiff_id.mul contDiff_const))
    exact Complex.contDiff_exp.comp hlin
  have hdot_smul : ∀ (u : Fin 4 → ℝ) (t : ℝ), dot4 u (t • v) = t * dot4 u v := by
    intro u t
    unfold dot4
    simp only [Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
    refine Finset.sum_congr rfl fun μ _ => by ring
  rintro ⟨s₁, i⟩ ⟨s₂, j⟩
  fin_cases s₁ <;> fin_cases s₂
  · simp only [D8_r45, block2x4, Matrix.of_apply]; exact contDiff_const
  · simp only [D8_r45, block2x4, Matrix.of_apply, D8_AB, Matrix.sum_apply, Matrix.smul_apply,
      smul_eq_mul, hdot_smul]
    exact ContDiff.sum fun a _ => (hexp (dot4 (simplexUnit4 a) v)).mul contDiff_const
  · simp only [D8_r45, block2x4, Matrix.of_apply, D8_BA, Matrix.sum_apply, Matrix.smul_apply,
      smul_eq_mul, hdot_smul]
    refine ContDiff.sum fun a _ => ?_
    have hneg : (fun t : ℝ => Complex.exp (-(Complex.I * ((t * dot4 (simplexUnit4 a) v : ℝ) : ℂ)))) =
        fun t : ℝ => Complex.exp (Complex.I * ((t * (-dot4 (simplexUnit4 a) v) : ℝ) : ℂ)) := by
      funext t; congr 1; push_cast; ring
    have hexp_neg :
        ContDiff ℝ ⊤ (fun t : ℝ => Complex.exp (-(Complex.I * ((t * dot4 (simplexUnit4 a) v : ℝ) : ℂ)))) := by
      rw [hneg]
      exact hexp (-dot4 (simplexUnit4 a) v)
    exact hexp_neg.mul contDiff_const
  · simp only [D8_r45, block2x4, Matrix.of_apply]; exact contDiff_const

private lemma contDiff_D8_r45_traces (m : ℝ) (n : ℕ) (v : Fin 4 → ℝ) :
    ContDiff ℝ ⊤ (fun t : ℝ => ((D8_r45 m (t • v)) ^ n).trace.re) ∧
    ContDiff ℝ ⊤ (fun t : ℝ => (((D8_r45 m (t • v))ᴴ * D8_r45 m (t • v)) ^ n).trace.re) := by
  have hD := contDiff_D8_r45_entry m v
  have hDH : ∀ i j : Fin 2 × Fin 4, ContDiff ℝ ⊤ (fun t : ℝ => (D8_r45 m (t • v))ᴴ i j) := by
    intro i j
    simp_rw [Matrix.conjTranspose_apply, Complex.star_def]
    exact Complex.conjCLE.contDiff.comp (hD j i)
  have hGram := contDiff_matrix_mul (fun t => (D8_r45 m (t • v))ᴴ) (fun t => D8_r45 m (t • v)) hDH hD
  have htr : ∀ (M : ℝ → Matrix (Fin 2 × Fin 4) (Fin 2 × Fin 4) ℂ),
      (∀ i j, ContDiff ℝ ⊤ (fun t => M t i j)) →
      ContDiff ℝ ⊤ (fun t => ((M t) ^ n).trace.re) := by
    intro M hM
    have hsum : ContDiff ℝ ⊤ (fun t => ((M t) ^ n).trace) := by
      simp_rw [Matrix.trace, Matrix.diag]
      exact ContDiff.sum fun i _ => contDiff_matrix_pow M hM n i i
    exact Complex.reCLM.contDiff.comp hsum
  exact ⟨htr _ hD, htr _ hGram⟩

/-- **Part 1 Headline Theorem (Module 47, `.rooted` via `Mod44` + `Mod46` Bridge 4 + `SpineGauge`):**
Bundles the complete `r = 4/5` `4-Diamond` simplex-projector fermion algebra, non-backtracking
uniqueness and walk annihilation, girth-6 odd-walk exclusion (`n = 1, 3, 5`) and exhaustive
closed-6-walk spinor-trace dichotomy (`0` [backtracking] vs. `-1024/125` [chair hexagon]),
coordinate-free chair-hexagon trace `-(1/4)(1 - α)³`, exact `ℂ` `60 → 30` Wilson gauge-action
identity (`+(2048/125) κ⁶ (1 - cos Φ) ≥ 0`) wired directly via `Mod44.oriented_chairHex4_sum_eq_two_cos`
to `SpineGauge.holonomy` / `twistedEnergy` / `twistedPhaseDrift`, and exact 4D inversion symmetry
(`I = σ_x ⊗ γ₅`) with `ContDiff ℝ ⊤` smoothness witnesses blocking all odd-order (`O(k³)`) scalar
operators. -/
theorem simplex_projector_r45_algebra_chair_hex_trace_and_inversion :
    -- (1a) Explicit 4D Euclidean Clifford algebra & (γ · v)² = ‖v‖² I₄
    ((∀ μ : Fin 4, (gammaE μ)ᴴ = gammaE μ) ∧
     (∀ μ ν : Fin 4, gammaE μ * gammaE ν + gammaE ν * gammaE μ =
       (if μ = ν then (2 : ℂ) else 0) • (1 : Matrix (Fin 4) (Fin 4) ℂ)) ∧
     gamma5ᴴ = gamma5 ∧ gamma5 * gamma5 = 1 ∧
     (∀ μ : Fin 4, gamma5 * gammaE μ + gammaE μ * gamma5 = 0) ∧
     (∀ v : Fin 4 → ℝ, gammaDot v * gammaDot v = (normSq4 v : ℂ) • 1)) ∧
    -- (1b) Unique r = 4/5 non-backtracking projector & walk annihilation on ANY unit bond e ∈ S³
    (∀ (r : ℝ) (e : Fin 4 → ℝ), normSq4 e = 1 →
      simplexHop r e * simplexHop r (-e) = ((r ^ 2 - 16 / 25 : ℝ) : ℂ) • 1 ∧
      (simplexHop r e * simplexHop r (-e) = 0 ↔ r = 4 / 5 ∨ r = -(4 / 5)) ∧
      (0 < r → (simplexHop r e * simplexHop r (-e) = 0 ↔ r = 4 / 5))) ∧
    (∀ e : Fin 4 → ℝ, normSq4 e = 1 →
      simplexHop (4 / 5) e = (-(8 / 5 : ℝ) : ℂ) • projMinus e ∧
      (projMinus e)ᴴ = projMinus e ∧
      projMinus e * projMinus e = projMinus e ∧
      (projMinus e).trace = 2 ∧
      projMinus e * projMinus (-e) = 0 ∧
      gamma5 * (simplexHop (4 / 5) e)ᴴ * gamma5 = simplexHop (4 / 5) (-e) ∧
      (∀ pre suf : List (Fin 4 → ℝ), hopWalkProd (pre ++ [e, -e] ++ suf) = 0) ∧
      (∀ mid : List (Fin 4 → ℝ), (hopWalkProd (e :: mid ++ [-e])).trace = 0)) ∧
    -- (1c) 4-Diamond girth-6 odd-walk exclusion (1,3,5), n=2,4 annihilation, exhaustive closed-6-walk
    --      spinor-trace dichotomy (0 vs -1024/125), general -(1/4)(1-α)³ formula, and exact ℂ 60→30
    --      Wilson gauge action +(2048/125) κ⁶ (1 - cos Φ) ≥ 0 wired to SpineGauge.holonomy
    (((∀ a : Fin 5, ¬ (∀ j : Fin 5, bond4Z a j = 0)) ∧
      (∀ a b c : Fin 5, ¬ (∀ j : Fin 5, bond4Z a j - bond4Z b j + bond4Z c j = 0)) ∧
      (∀ a b c d e : Fin 5, ¬ (∀ j : Fin 5,
        bond4Z a j - bond4Z b j + bond4Z c j - bond4Z d j + bond4Z e j = 0))) ∧
     (∀ a b : Fin 5, (∀ j : Fin 5, bond4Z a j - bond4Z b j = 0) →
        simplexHop (4 / 5) (simplexUnit4 a) * simplexHop (4 / 5) (-(simplexUnit4 b)) = 0) ∧
     (∀ a₀ b₀ a₁ b₁ : Fin 5,
        (∀ j : Fin 5, bond4Z a₀ j - bond4Z b₀ j + bond4Z a₁ j - bond4Z b₁ j = 0) →
        (simplexHop (4 / 5) (simplexUnit4 a₀) * simplexHop (4 / 5) (-(simplexUnit4 b₀)) *
          simplexHop (4 / 5) (simplexUnit4 a₁) * simplexHop (4 / 5) (-(simplexUnit4 b₁))).trace = 0) ∧
     (∀ a₀ b₀ a₁ b₁ a₂ b₂ : Fin 5,
        (∀ j : Fin 5, bond4Z a₀ j - bond4Z b₀ j + bond4Z a₁ j - bond4Z b₁ j +
          bond4Z a₂ j - bond4Z b₂ j = 0) →
        let W₆ := simplexHop (4 / 5) (simplexUnit4 a₀) * simplexHop (4 / 5) (-(simplexUnit4 b₀)) *
          simplexHop (4 / 5) (simplexUnit4 a₁) * simplexHop (4 / 5) (-(simplexUnit4 b₁)) *
          simplexHop (4 / 5) (simplexUnit4 a₂) * simplexHop (4 / 5) (-(simplexUnit4 b₂));
        ((a₀ = b₀ ∨ b₀ = a₁ ∨ a₁ = b₁ ∨ b₁ = a₂ ∨ a₂ = b₂ ∨ b₂ = a₀) ∧ W₆.trace = 0) ∨
        ((a₀, b₀, a₁) ∈ orientedChairHex4 ∧ b₁ = a₀ ∧ a₂ = b₀ ∧ b₂ = a₁ ∧
          W₆.trace = ((-(1024 / 125 : ℝ) : ℝ) : ℂ))) ∧
     (∀ (u v w : Fin 4 → ℝ) (α : ℝ),
        normSq4 u = 1 → normSq4 v = 1 → normSq4 w = 1 →
        dot4 u v = α → dot4 v w = α → dot4 w u = α →
        (projMinus u * projPlus v * projMinus w * projPlus u * projMinus v * projPlus w).trace =
          ((-(1 / 4 : ℝ) * (1 - α) ^ 3 : ℝ) : ℂ) ∧
        (simplexHop (4 / 5) u * simplexHop (4 / 5) (-v) * simplexHop (4 / 5) w *
          simplexHop (4 / 5) (-u) * simplexHop (4 / 5) v * simplexHop (4 / 5) (-w)).trace =
          ((-(65536 / 15625 : ℝ) * (1 - α) ^ 3 : ℝ) : ℂ)) ∧
     (∀ t ∈ orientedChairHex4,
        (chairHex4HopProd t.1 t.2.1 t.2.2).trace = ((-(1024 / 125 : ℝ) : ℝ) : ℂ)) ∧
     (∀ (phase : (Fin 5 → ℤ) → Fin 5 → ℝ) (x : Fin 5 → ℤ) (κ : ℝ),
        (∀ a b c : Fin 5,
          holonomy (chairHex4Twist phase x a b c) hexWalk6 6 =
            (chairHex4Flux phase x a b c : Real.Angle)) ∧
        (1 / 6 : ℂ) * (κ : ℂ) ^ 6 * 6 *
          (∑ t ∈ orientedChairHex4,
            (chairHex4HopProd t.1 t.2.1 t.2.2).trace *
              (Complex.exp (Complex.I * (chairHex4Flux phase x t.1 t.2.1 t.2.2 : ℂ)) - 1)) =
          ∑ t ∈ unorientedChairHex4,
            (((2048 / 125 : ℝ) * κ ^ 6 *
              (1 - Real.Angle.cos
                (holonomy (chairHex4Twist phase x t.1 t.2.1 t.2.2) hexWalk6 6)) : ℝ) : ℂ) ∧
        0 ≤ ∑ t ∈ unorientedChairHex4,
          (2048 / 125 : ℝ) * κ ^ 6 *
            (1 - Real.Angle.cos
              (holonomy (chairHex4Twist phase x t.1 t.2.1 t.2.2) hexWalk6 6)) ∧
        (∀ (a b c : Fin 5) (K : Coupling (Fin 6)) (χ : Fin 6 → Real.Angle) (s : State 6),
          twistedEnergy K (gaugeTwist χ (chairHex4Twist phase x a b c)) (gaugeRotate χ s) =
            twistedEnergy K (chairHex4Twist phase x a b c) s ∧
          (∀ k, twistedPhaseDrift K (gaugeTwist χ (chairHex4Twist phase x a b c)) (gaugeRotate χ s) k =
            twistedPhaseDrift K (chairHex4Twist phase x a b c) s k) ∧
          holonomy (gaugeTwist χ (chairHex4Twist phase x a b c)) hexWalk6 6 =
            (chairHex4Flux phase x a b c : Real.Angle))) ∧
     (∀ κ : ℝ, κ ≠ 0 →
        0 < (2048 / 125 : ℝ) * κ ^ 6 *
          (1 - Real.Angle.cos (holonomy
            (chairHex4Twist (landauPhase4 (Real.pi / 25)) (fun _ => 0) 0 2 1) hexWalk6 6)) ∧
        0 < ∑ t ∈ unorientedChairHex4,
          (2048 / 125 : ℝ) * κ ^ 6 *
            (1 - Real.Angle.cos (holonomy
              (chairHex4Twist (landauPhase4 (Real.pi / 25)) (fun _ => 0)
                t.1 t.2.1 t.2.2) hexWalk6 6)))) ∧
    -- (1d) Exact 4D inversion I = σ_x ⊗ γ₅, Γ₅-Hermiticity, nonzero S₅ cubic tensor,
    --      ContDiff ℝ ⊤ smoothness, & odd-order blocking
    ((∀ m : ℝ, ∀ k : Fin 4 → ℝ,
        invOp8ᴴ = invOp8 ∧ invOp8 * invOp8 = 1 ∧
        invOp8 * D8_r45 m k * invOp8 = D8_r45 m (-k) ∧
        Gamma5_8 * (D8_r45 m k)ᴴ * Gamma5_8 = D8_r45 m k) ∧
     (∑ a : Fin 5, simplexUnit4 a 3 ^ 3) = -(15 / 16 : ℝ) ∧
     (∀ (m : ℝ) (n : ℕ) (v : Fin 4 → ℝ),
        ContDiff ℝ ⊤ (fun t : ℝ => ((D8_r45 m (t • v)) ^ n).trace.re) ∧
        ContDiff ℝ ⊤ (fun t : ℝ => (((D8_r45 m (t • v))ᴴ * D8_r45 m (t • v)) ^ n).trace.re) ∧
        (∀ j : ℕ,
          iteratedDeriv (2 * j + 1) (fun t : ℝ => ((D8_r45 m (t • v)) ^ n).trace.re) 0 = 0 ∧
          iteratedDeriv (2 * j + 1) (fun t : ℝ =>
            (((D8_r45 m (t • v))ᴴ * D8_r45 m (t • v)) ^ n).trace.re) 0 = 0))) := by
  have hbt_pos : ∀ a : Fin 5,
      simplexHop (4 / 5) (simplexUnit4 a) * simplexHop (4 / 5) (-(simplexUnit4 a)) = 0 := fun a =>
    (simplexHop_backtrack_product_and_uniqueness (4 / 5) (simplexUnit4 a)
      (simplexUnit4_geometry.1 a)).2.1.mpr (Or.inl rfl)
  have hbt_neg : ∀ a : Fin 5,
      simplexHop (4 / 5) (-(simplexUnit4 a)) * simplexHop (4 / 5) (simplexUnit4 a) = 0 := fun a => by
    have h := (simplexHop_backtrack_product_and_uniqueness (4 / 5) (-(simplexUnit4 a))
      (by rw [normSq4_neg]; exact simplexUnit4_geometry.1 a)).2.1.mpr (Or.inl rfl)
    simpa only [neg_neg] using h
  have hbt6 : ∀ a₀ b₀ a₁ b₁ a₂ b₂ : Fin 5,
      (a₀ = b₀ ∨ b₀ = a₁ ∨ a₁ = b₁ ∨ b₁ = a₂ ∨ a₂ = b₂ ∨ b₂ = a₀) →
      (simplexHop (4 / 5) (simplexUnit4 a₀) * simplexHop (4 / 5) (-(simplexUnit4 b₀)) *
        simplexHop (4 / 5) (simplexUnit4 a₁) * simplexHop (4 / 5) (-(simplexUnit4 b₁)) *
        simplexHop (4 / 5) (simplexUnit4 a₂) * simplexHop (4 / 5) (-(simplexUnit4 b₂))).trace = 0 := by
    intro a₀ b₀ a₁ b₁ a₂ b₂ hbt
    rcases hbt with rfl | rfl | rfl | rfl | rfl | rfl
    · rw [hbt_pos a₀]; simp
    · have hrew :
          simplexHop (4 / 5) (simplexUnit4 a₀) * simplexHop (4 / 5) (-(simplexUnit4 b₀)) *
            simplexHop (4 / 5) (simplexUnit4 b₀) =
          simplexHop (4 / 5) (simplexUnit4 a₀) *
            (simplexHop (4 / 5) (-(simplexUnit4 b₀)) * simplexHop (4 / 5) (simplexUnit4 b₀)) :=
        Matrix.mul_assoc _ _ _
      rw [hrew, hbt_neg b₀]; simp
    · have hrew :
          simplexHop (4 / 5) (simplexUnit4 a₀) * simplexHop (4 / 5) (-(simplexUnit4 b₀)) *
            simplexHop (4 / 5) (simplexUnit4 a₁) * simplexHop (4 / 5) (-(simplexUnit4 a₁)) =
          (simplexHop (4 / 5) (simplexUnit4 a₀) * simplexHop (4 / 5) (-(simplexUnit4 b₀))) *
            (simplexHop (4 / 5) (simplexUnit4 a₁) * simplexHop (4 / 5) (-(simplexUnit4 a₁))) := by
        simp only [Matrix.mul_assoc]
      rw [hrew, hbt_pos a₁]; simp
    · have hrew :
          simplexHop (4 / 5) (simplexUnit4 a₀) * simplexHop (4 / 5) (-(simplexUnit4 b₀)) *
            simplexHop (4 / 5) (simplexUnit4 a₁) * simplexHop (4 / 5) (-(simplexUnit4 b₁)) *
            simplexHop (4 / 5) (simplexUnit4 b₁) =
          (simplexHop (4 / 5) (simplexUnit4 a₀) * simplexHop (4 / 5) (-(simplexUnit4 b₀)) *
            simplexHop (4 / 5) (simplexUnit4 a₁)) *
            (simplexHop (4 / 5) (-(simplexUnit4 b₁)) * simplexHop (4 / 5) (simplexUnit4 b₁)) := by
        simp only [Matrix.mul_assoc]
      rw [hrew, hbt_neg b₁]; simp
    · have hrew :
          simplexHop (4 / 5) (simplexUnit4 a₀) * simplexHop (4 / 5) (-(simplexUnit4 b₀)) *
            simplexHop (4 / 5) (simplexUnit4 a₁) * simplexHop (4 / 5) (-(simplexUnit4 b₁)) *
            simplexHop (4 / 5) (simplexUnit4 a₂) * simplexHop (4 / 5) (-(simplexUnit4 a₂)) =
          (simplexHop (4 / 5) (simplexUnit4 a₀) * simplexHop (4 / 5) (-(simplexUnit4 b₀)) *
            simplexHop (4 / 5) (simplexUnit4 a₁) * simplexHop (4 / 5) (-(simplexUnit4 b₁))) *
            (simplexHop (4 / 5) (simplexUnit4 a₂) * simplexHop (4 / 5) (-(simplexUnit4 a₂))) := by
        simp only [Matrix.mul_assoc]
      rw [hrew, hbt_pos a₂]; simp
    · rw [Matrix.trace_mul_comm]
      have hrew :
          simplexHop (4 / 5) (-(simplexUnit4 b₂)) *
            (simplexHop (4 / 5) (simplexUnit4 b₂) * simplexHop (4 / 5) (-(simplexUnit4 b₀)) *
              simplexHop (4 / 5) (simplexUnit4 a₁) * simplexHop (4 / 5) (-(simplexUnit4 b₁)) *
              simplexHop (4 / 5) (simplexUnit4 a₂)) =
          (simplexHop (4 / 5) (-(simplexUnit4 b₂)) * simplexHop (4 / 5) (simplexUnit4 b₂)) *
            (simplexHop (4 / 5) (-(simplexUnit4 b₀)) * simplexHop (4 / 5) (simplexUnit4 a₁) *
              simplexHop (4 / 5) (-(simplexUnit4 b₁)) * simplexHop (4 / 5) (simplexUnit4 a₂)) := by
        simp only [Matrix.mul_assoc]
      rw [hrew, hbt_neg b₂]; simp
  refine ⟨⟨gammaE_clifford_algebra.1, gammaE_clifford_algebra.2.1,
      gammaE_clifford_algebra.2.2.2.1, gammaE_clifford_algebra.2.2.2.2.1,
      gammaE_clifford_algebra.2.2.2.2.2, gammaDot_sq⟩,
    fun r e he => simplexHop_backtrack_product_and_uniqueness r e he,
    fun e he => by
      have hp := simplexHop_r45_projector_properties e he
      exact ⟨hp.1, hp.2.2.1, hp.2.2.2.1, hp.2.2.2.2.1, hp.2.2.2.2.2.1, hp.2.2.2.2.2.2.2,
        fun pre suf => hopWalkProd_backtrack_eq_zero pre suf e he,
        fun mid => hopWalkProd_cyclic_backtrack_trace_zero mid e he⟩,
    ?_, ?_⟩
  · refine ⟨bond4Z_no_closed_walk_1_3_5, ?_, ?_, ?_,
      fun u v w α hu hv hw huv hvw hwu => chair_hexagon_projector_trace_general u v w α hu hv hw huv hvw hwu,
      ?_, ?_, ?_⟩
    · intro a b hcl
      have hab : a = b := bond4Z_no_closed_walk_2 hcl
      subst hab
      exact hbt_pos a
    · intro a₀ b₀ a₁ b₁ hcl
      rcases bond4Z_closed_walk_4_dichotomy hcl with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
      · rw [hbt_pos a₀, Matrix.zero_mul, Matrix.zero_mul, Matrix.trace_zero]
      · have hrew :
            (simplexHop (4 / 5) (simplexUnit4 a₀) * simplexHop (4 / 5) (-(simplexUnit4 a₁)) *
              simplexHop (4 / 5) (simplexUnit4 a₁) * simplexHop (4 / 5) (-(simplexUnit4 a₀))) =
            hopWalkProd (simplexUnit4 a₀ :: [-(simplexUnit4 a₁), simplexUnit4 a₁] ++ [-(simplexUnit4 a₀)]) := by
          simp [hopWalkProd, Matrix.mul_assoc]
        rw [hrew]
        exact hopWalkProd_cyclic_backtrack_trace_zero _ (simplexUnit4 a₀) (simplexUnit4_geometry.1 a₀)
    · intro a₀ b₀ a₁ b₁ a₂ b₂ hcl
      dsimp only
      by_cases hbt : a₀ = b₀ ∨ b₀ = a₁ ∨ a₁ = b₁ ∨ b₁ = a₂ ∨ a₂ = b₂ ∨ b₂ = a₀
      · exact Or.inl ⟨hbt, hbt6 a₀ b₀ a₁ b₁ a₂ b₂ hbt⟩
      · push Not at hbt
        rcases hbt with ⟨h0, h1, h2, _, _, h5⟩
        rcases bond4Z_closed_walk_6_classification hcl h0 h1 h2 h5 with
          ⟨hab, hbc, hca, hb1, ha2, hb2⟩
        have hmem : (a₀, b₀, a₁) ∈ orientedChairHex4 := by
          simp only [orientedChairHex4, Finset.mem_filter, Finset.mem_univ, true_and]
          exact ⟨hab, hbc, hca⟩
        refine Or.inr ⟨hmem, hb1, ha2, hb2, ?_⟩
        rw [hb1, ha2, hb2]
        simpa only [chairHex4HopProd] using four_diamond_chair_hexagon_trace_exact hab hbc hca
    · intro t ht
      have hmem := (Finset.mem_filter.mp ht).2
      exact four_diamond_chair_hexagon_trace_exact hmem.1 hmem.2.1 hmem.2.2
    · intro phase x κ
      have hterm_nonneg : ∀ t ∈ unorientedChairHex4,
          0 ≤ (2048 / 125 : ℝ) * κ ^ 6 *
            (1 - Real.Angle.cos (holonomy (chairHex4Twist phase x t.1 t.2.1 t.2.2) hexWalk6 6)) := by
        intro t _
        have hcos : Real.Angle.cos (holonomy (chairHex4Twist phase x t.1 t.2.1 t.2.2) hexWalk6 6) ≤ 1 := by
          rw [chairHex4Twist_holonomy_eq, Real.Angle.cos_coe]
          exact Real.cos_le_one _
        have h1 : 0 ≤ 1 - Real.Angle.cos (holonomy (chairHex4Twist phase x t.1 t.2.1 t.2.2) hexWalk6 6) := by
          linarith
        have hκ6 : 0 ≤ κ ^ 6 := by positivity
        positivity
      refine ⟨fun a b c => chairHex4Twist_holonomy_eq phase x a b c, ?_,
        Finset.sum_nonneg hterm_nonneg, ?_⟩
      · have htr_sum :
            (∑ t ∈ orientedChairHex4,
              (chairHex4HopProd t.1 t.2.1 t.2.2).trace *
                (Complex.exp (Complex.I * (chairHex4Flux phase x t.1 t.2.1 t.2.2 : ℂ)) - 1)) =
            ((-(1024 / 125 : ℝ) : ℝ) : ℂ) *
              ((∑ t ∈ orientedChairHex4,
                  Complex.exp (Complex.I * (chairHex4Flux phase x t.1 t.2.1 t.2.2 : ℂ))) -
                ∑ _t ∈ orientedChairHex4, (1 : ℂ)) := by
          rw [← Finset.sum_sub_distrib, Finset.mul_sum]
          refine Finset.sum_congr rfl fun t ht => ?_
          have hmem := (Finset.mem_filter.mp ht).2
          rw [four_diamond_chair_hexagon_trace_exact hmem.1 hmem.2.1 hmem.2.2]
        have hcard_o : orientedChairHex4.card = 60 := by decide
        have hcard_u : unorientedChairHex4.card = 30 := by decide
        have hone : (∑ _t ∈ orientedChairHex4, (1 : ℂ)) = ∑ _t ∈ unorientedChairHex4, (2 : ℂ) := by
          simp only [Finset.sum_const, nsmul_eq_mul, mul_one, hcard_o, hcard_u]
          norm_num
        rw [htr_sum, oriented_chairHex4_sum_eq_two_cos phase x, hone, ← Finset.sum_sub_distrib,
          ← mul_assoc, Finset.mul_sum]
        refine Finset.sum_congr rfl fun t _ => ?_
        rw [chairHex4Twist_holonomy_eq, Real.Angle.cos_coe]
        push_cast
        ring
      · intro a b c K χ s
        have hhol := chairHex4Twist_holonomy_eq phase x a b c
        have hgi := Foundation.Rung0.SpineGauge.gauge_invariance K χ
          (chairHex4Twist phase x a b c) s hexWalk6 6 rfl
        rw [hhol] at hgi
        exact hgi
    · intro κ hκ
      have hκ6 : 0 < κ ^ 6 := by
        have h2 : 0 < κ ^ 2 := sq_pos_of_ne_zero hκ
        have h6 : κ ^ 6 = (κ ^ 2) ^ 3 := by ring
        rw [h6]; positivity
      have hwit : 0 < (2048 / 125 : ℝ) * κ ^ 6 *
          (1 - Real.Angle.cos (holonomy
            (chairHex4Twist (landauPhase4 (Real.pi / 25)) (fun _ => 0) 0 2 1) hexWalk6 6)) := by
        rw [chairHex4Twist_holonomy_eq, Real.Angle.cos_coe,
          landau4_chairHex4Flux_witness.2.2.2.2.1]
        nlinarith
      refine ⟨hwit, ?_⟩
      refine Finset.sum_pos' (fun t _ => ?_)
        ⟨(0, 2, 1), landau4_chairHex4Flux_witness.1, hwit⟩
      have hcos : Real.Angle.cos (holonomy
          (chairHex4Twist (landauPhase4 (Real.pi / 25)) (fun _ => 0) t.1 t.2.1 t.2.2) hexWalk6 6) ≤ 1 := by
        rw [chairHex4Twist_holonomy_eq, Real.Angle.cos_coe]
        exact Real.cos_le_one _
      nlinarith
  · refine ⟨fun m k => ?_, simplexUnit4_geometry.2.2.2.2.1, fun m n v => ?_⟩
    · have h := D8_r45_inversion_and_gamma5_hermiticity m k
      exact ⟨h.1, h.2.1, h.2.2.2.2.1, h.2.2.2.2.2⟩
    · refine ⟨(contDiff_D8_r45_traces m n v).1, (contDiff_D8_r45_traces m n v).2, fun j => ?_⟩
      have hpow_conj : ∀ (M : Matrix (Fin 2 × Fin 4) (Fin 2 × Fin 4) ℂ) (p : ℕ),
          invOp8 * M ^ p * invOp8 = (invOp8 * M * invOp8) ^ p := by
        intro M p
        have hI2 := (D8_r45_inversion_and_gamma5_hermiticity m 0).2.1
        induction p with
        | zero => simp [hI2]
        | succ p ih =>
          rw [pow_succ, pow_succ, ← ih]
          calc invOp8 * (M ^ p * M) * invOp8
              = (invOp8 * M ^ p * 1) * (M * invOp8) := by simp only [Matrix.mul_assoc, Matrix.mul_one]
            _ = (invOp8 * M ^ p * (invOp8 * invOp8)) * (M * invOp8) := by rw [hI2]
            _ = (invOp8 * M ^ p * invOp8) * (invOp8 * M * invOp8) := by simp only [Matrix.mul_assoc]
      have hev1 : ∀ k : Fin 4 → ℝ, ((D8_r45 m (-k)) ^ n).trace.re = ((D8_r45 m k) ^ n).trace.re := by
        intro k
        have h := D8_r45_inversion_and_gamma5_hermiticity m k
        rw [← h.2.2.2.2.1, ← hpow_conj, Matrix.trace_mul_comm, ← Matrix.mul_assoc, h.2.1,
          Matrix.one_mul]
      have hev2 : ∀ k : Fin 4 → ℝ,
          (((D8_r45 m (-k))ᴴ * D8_r45 m (-k)) ^ n).trace.re =
            (((D8_r45 m k)ᴴ * D8_r45 m k) ^ n).trace.re := by
        intro k
        have h := D8_r45_inversion_and_gamma5_hermiticity m k
        have hGram : (D8_r45 m (-k))ᴴ * D8_r45 m (-k) =
            invOp8 * ((D8_r45 m k)ᴴ * D8_r45 m k) * invOp8 := by
          rw [← h.2.2.2.2.1, Matrix.conjTranspose_mul, Matrix.conjTranspose_mul, h.1]
          calc invOp8 * ((D8_r45 m k)ᴴ * invOp8) * (invOp8 * D8_r45 m k * invOp8)
              = invOp8 * (D8_r45 m k)ᴴ * (invOp8 * invOp8) * D8_r45 m k * invOp8 := by
                  simp only [Matrix.mul_assoc]
            _ = invOp8 * ((D8_r45 m k)ᴴ * D8_r45 m k) * invOp8 := by
                  rw [h.2.1, Matrix.mul_one]; simp only [Matrix.mul_assoc]
        rw [hGram, ← hpow_conj, Matrix.trace_mul_comm, ← Matrix.mul_assoc, h.2.1, Matrix.one_mul]
      exact ⟨even_scalar_odd_directional_derivs_zero
          (fun k => ((D8_r45 m k) ^ n).trace.re) hev1 v j,
        even_scalar_odd_directional_derivs_zero
          (fun k => (((D8_r45 m k)ᴴ * D8_r45 m k) ^ n).trace.re) hev2 v j⟩

end SimplexProjectorAndInversion

/-! ## Part 2 — Exact 4D Spherical Designs (`4-Diamond` `A₄`, `Hypercubic` `B₄` (`ℤ⁴`), `24-Cell`
`F₄`, & `600-Cell` `H₄` / `2I`) and the Single-Shell Rigid-Crystal Rank-6 Obstruction -/

section FourDSphericalDesigns

/-- Boolean sign factor `+1` / `-1`. -/
def signBool : Bool → ℝ
  | true => 1
  | false => -1

lemma signBool_sq (b : Bool) : signBool b ^ 2 = 1 := by
  cases b <;> norm_num [signBool]

private lemma signBool_not (b : Bool) : signBool (!b) = -signBool b := by
  cases b <;> norm_num [signBool]

/-- The 8 unit axis vectors `± e_μ` of the 4D hypercubic (`B₄` / `ℤ⁴`) constellation. -/
def hypercubic8 (idx : Fin 4 × Bool) : Fin 4 → ℝ :=
  fun μ => if μ = idx.1 then signBool idx.2 else 0

/-- The 6 unordered coordinate pairs `i < j` in `Fin 4` indexing the 24 roots of `F₄` (24-cell). -/
def f4Pair : Fin 6 → Fin 4 × Fin 4
  | 0 => (0, 1)
  | 1 => (0, 2)
  | 2 => (0, 3)
  | 3 => (1, 2)
  | 4 => (1, 3)
  | 5 => (2, 3)

/-- The 24 unit root vectors `(1/√2)(± e_i ± e_j)` (`i < j`) of the 4D `F₄` 24-cell. -/
def f4Roots24 (idx : Fin 6 × Bool × Bool) : Fin 4 → ℝ :=
  let p := f4Pair idx.1
  fun μ =>
    if μ = p.1 then signBool idx.2.1 / Real.sqrt 2
    else if μ = p.2 then signBool idx.2.2 / Real.sqrt 2
    else 0

/-- Golden ratio `φ = (1 + √5) / 2`. -/
def phiGold : ℝ := (1 + Real.sqrt 5) / 2

lemma phiGold_props :
    phiGold ^ 2 = phiGold + 1 ∧
    phiGold⁻¹ = phiGold - 1 ∧
    (0 : ℝ) < (phiGold - 1) / 2 ∧
    (phiGold - 1) / 2 < 1 / 2 ∧
    (1 / 2 : ℝ) < phiGold / 2 := by
  have h5sq : Real.sqrt 5 ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  have hsq : phiGold ^ 2 = phiGold + 1 := by
    unfold phiGold
    ring_nf
    rw [h5sq]
    ring
  have hsqrt_gt : (2 : ℝ) < Real.sqrt 5 := by
    have h4 : (2 : ℝ) ^ 2 < Real.sqrt 5 ^ 2 := by rw [h5sq]; norm_num
    nlinarith [Real.sqrt_nonneg 5]
  have hsqrt_lt : Real.sqrt 5 < 3 := by
    have h9 : Real.sqrt 5 ^ 2 < (3 : ℝ) ^ 2 := by rw [h5sq]; norm_num
    nlinarith [Real.sqrt_nonneg 5]
  have hpos : 0 < phiGold := by unfold phiGold; linarith
  have hinv : phiGold⁻¹ = phiGold - 1 := by
    field_simp [hpos.ne']
    linarith [hsq]
  refine ⟨hsq, hinv, ?_, ?_, ?_⟩ <;> (unfold phiGold; linarith)

/-- Exact power-sum identities of `(a, b, c) = (φ/2, 1/2, φ⁻¹/2)` for the 96-vertex 600-cell orbit. -/
lemma phiGold_abc_power_sums :
    let a : ℝ := phiGold / 2
    let b : ℝ := 1 / 2
    let c : ℝ := (phiGold - 1) / 2
    a ^ 2 + b ^ 2 + c ^ 2 = 1 ∧
    a ^ 4 + b ^ 4 + c ^ 4 = 1 / 2 ∧
    a ^ 2 * b ^ 2 + b ^ 2 * c ^ 2 + c ^ 2 * a ^ 2 = 1 / 4 ∧
    a ^ 6 + b ^ 6 + c ^ 6 = 19 / 64 ∧
    (a ^ 4 * b ^ 2 + a ^ 2 * b ^ 4 + b ^ 4 * c ^ 2 + b ^ 2 * c ^ 4 +
      c ^ 4 * a ^ 2 + c ^ 2 * a ^ 4) = 13 / 64 ∧
    a ^ 2 * b ^ 2 * c ^ 2 = 1 / 64 := by
  dsimp only
  have hsq : phiGold ^ 2 = phiGold + 1 := phiGold_props.1
  have h3 : phiGold ^ 3 = 2 * phiGold + 1 := by linear_combination (phiGold + 1) * hsq
  have h4 : phiGold ^ 4 = 3 * phiGold + 2 := by linear_combination (phiGold ^ 2 + phiGold + 2) * hsq
  have h5 : phiGold ^ 5 = 5 * phiGold + 3 := by linear_combination (phiGold ^ 3 + phiGold ^ 2 + 2 * phiGold + 3) * hsq
  have h6 : phiGold ^ 6 = 8 * phiGold + 5 := by linear_combination (phiGold ^ 4 + phiGold ^ 3 + 2 * phiGold ^ 2 + 3 * phiGold + 5) * hsq
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · ring_nf; rw [hsq]; ring
  · ring_nf; rw [h4, h3, hsq]; ring
  · ring_nf; rw [h4, h3, hsq]; ring
  · ring_nf; rw [h6, h5, h4, h3, hsq]; ring
  · ring_nf; rw [h6, h5, h4, h3, hsq]; ring
  · ring_nf; rw [h4, h3, hsq]; ring

/-- Explicit enumeration of all 12 even permutations (`A₄`) of `Fin 4`. -/
def evenPerm4 : Fin 12 → Fin 4 → Fin 4
  | 0  => ![0, 1, 2, 3]
  | 1  => ![1, 2, 0, 3]
  | 2  => ![2, 0, 1, 3]
  | 3  => ![0, 2, 3, 1]
  | 4  => ![2, 1, 3, 0]
  | 5  => ![1, 0, 3, 2]
  | 6  => ![0, 3, 1, 2]
  | 7  => ![1, 3, 2, 0]
  | 8  => ![2, 3, 0, 1]
  | 9  => ![3, 0, 2, 1]
  | 10 => ![3, 2, 1, 0]
  | 11 => ![3, 1, 0, 2]

/-- Explicit inverse of each even permutation in `evenPerm4`. -/
def evenPermInv4 : Fin 12 → Fin 4 → Fin 4
  | 0  => ![0, 1, 2, 3]
  | 1  => ![2, 0, 1, 3]
  | 2  => ![1, 2, 0, 3]
  | 3  => ![0, 3, 1, 2]
  | 4  => ![3, 1, 0, 2]
  | 5  => ![1, 0, 3, 2]
  | 6  => ![0, 2, 3, 1]
  | 7  => ![3, 0, 2, 1]
  | 8  => ![2, 3, 0, 1]
  | 9  => ![1, 3, 2, 0]
  | 10 => ![3, 2, 1, 0]
  | 11 => ![2, 1, 3, 0]

/-- `evenPerm4` packaged as explicit elements of `Equiv.Perm (Fin 4)`. -/
def evenPermEquiv4 (p : Fin 12) : Equiv.Perm (Fin 4) :=
  { toFun := evenPerm4 p
    invFun := evenPermInv4 p
    left_inv := by
      have h : ∀ q : Fin 12, ∀ x : Fin 4, evenPermInv4 q (evenPerm4 q x) = x := by decide
      exact h p
    right_inv := by
      have h : ∀ q : Fin 12, ∀ x : Fin 4, evenPerm4 q (evenPermInv4 q x) = x := by decide
      exact h p }

/-- Kernel-certified proof that every permutation in `evenPerm4` is genuinely EVEN (`sign = 1`). -/
lemma evenPermEquiv4_sign (p : Fin 12) : Equiv.Perm.sign (evenPermEquiv4 p) = 1 := by
  revert p
  decide

/-- Symbolic 96-vertex Orbit-3 generator: places `(s₀ a, s₁ b, s₂ c, 0)` according to `evenPerm4 p`. -/
def orbit3VecGen (a b c : ℝ) (p : Fin 12) (s : Bool × Bool × Bool) : Fin 4 → ℝ :=
  let vals : Fin 4 → ℝ := ![signBool s.1 * a, signBool s.2.1 * b, signBool s.2.2 * c, 0]
  fun μ => vals (evenPerm4 p μ)

/-- 120-element index type of the 4D regular 600-cell (`8 + 16 + 96 = 120` vertices of `2I`). -/
abbrev Cell600Idx :=
  (Fin 4 × Bool) ⊕ (Bool × Bool × Bool × Bool) ⊕ (Fin 12 × (Bool × Bool × Bool))

/-- The 120 exact unit vertices of the 4D 600-cell / binary icosahedral group `2I`:
- 8 axis vertices `± e_μ`;
- 16 half-integer vertices `(±1/2, ±1/2, ±1/2, ±1/2)`;
- 96 even-permutation vertices `(1/2)(±φ, ±1, ±φ⁻¹, 0)`. -/
def cell600Vert : Cell600Idx → Fin 4 → ℝ
  | Sum.inl idx => hypercubic8 idx
  | Sum.inr (Sum.inl (s0, s1, s2, s3)) =>
      ![signBool s0 / 2, signBool s1 / 2, signBool s2 / 2, signBool s3 / 2]
  | Sum.inr (Sum.inr (p, s)) =>
      orbit3VecGen (phiGold / 2) (1 / 2) ((phiGold - 1) / 2) p s

/-- Helper: 4-norm-to-the-4th invariant `∑ μ, (v μ)⁴` separating the 3 orbits of the 600-cell
(`1` vs. `1/4` vs. `1/2`). -/
private def quarticSum4 (v : Fin 4 → ℝ) : ℝ :=
  ∑ μ : Fin 4, v μ ^ 4

private lemma evenPerm4_injective : Function.Injective evenPerm4 := by
  intro p₁ p₂ h
  have h0123 : ∀ μ : Fin 4, evenPerm4 p₁ μ = evenPerm4 p₂ μ := congrFun h
  have hdec : ∀ q₁ q₂ : Fin 12, (∀ μ : Fin 4, evenPerm4 q₁ μ = evenPerm4 q₂ μ) → q₁ = q₂ := by
    decide
  exact hdec p₁ p₂ h0123

private lemma orbit3_slot_eq_of_sq_eq (k₁ k₂ : Fin 4)
    (h : (match k₁ with
          | 0 => (phiGold / 2) ^ 2
          | 1 => (1 / 2 : ℝ) ^ 2
          | 2 => ((phiGold - 1) / 2) ^ 2
          | 3 => 0) =
         (match k₂ with
          | 0 => (phiGold / 2) ^ 2
          | 1 => (1 / 2 : ℝ) ^ 2
          | 2 => ((phiGold - 1) / 2) ^ 2
          | 3 => 0)) : k₁ = k₂ := by
  have hc0 : (0 : ℝ) < (phiGold - 1) / 2 := phiGold_props.2.2.1
  have hcb : (phiGold - 1) / 2 < 1 / 2 := phiGold_props.2.2.2.1
  have hba : (1 / 2 : ℝ) < phiGold / 2 := phiGold_props.2.2.2.2
  match k₁, k₂ with
  | 0, 0 | 1, 1 | 2, 2 | 3, 3 => rfl
  | 0, 1 | 0, 2 | 0, 3 | 1, 0 | 1, 2 | 1, 3 | 2, 0 | 2, 1 | 2, 3 | 3, 0 | 3, 1 | 3, 2 =>
    dsimp only at h
    nlinarith

lemma cell600_card_unit_and_injective :
    Fintype.card Cell600Idx = 120 ∧
    (∀ idx : Cell600Idx, normSq4 (cell600Vert idx) = 1) ∧
    Function.Injective cell600Vert := by
  have hcard : Fintype.card Cell600Idx = 120 := by
    simp only [Cell600Idx, Fintype.card_sum, Fintype.card_prod, Fintype.card_fin, Fintype.card_bool]
  have hunit : ∀ idx : Cell600Idx, normSq4 (cell600Vert idx) = 1 := by
    intro idx
    rcases idx with ⟨μ₀, b⟩ | ⟨s0, s1, s2, s3⟩ | ⟨p, s0, s1, s2⟩
    · unfold normSq4 dot4 cell600Vert hypercubic8
      fin_cases μ₀ <;> cases b <;> simp [signBool]
    · unfold normSq4 dot4 cell600Vert
      cases s0 <;> cases s1 <;> cases s2 <;> cases s3 <;>
        simp [signBool, Fin.sum_univ_four] <;> norm_num
    · unfold normSq4 dot4 cell600Vert orbit3VecGen
      have habc : (phiGold / 2) ^ 2 + (1 / 2 : ℝ) ^ 2 + ((phiGold - 1) / 2) ^ 2 = 1 :=
        phiGold_abc_power_sums.1
      have hs0 : signBool s0 ^ 2 = 1 := signBool_sq s0
      have hs1 : signBool s1 ^ 2 = 1 := signBool_sq s1
      have hs2 : signBool s2 ^ 2 = 1 := signBool_sq s2
      fin_cases p <;>
        (simp only [evenPerm4, Fin.sum_univ_four, Matrix.cons_val_zero, Matrix.cons_val_one,
          Matrix.cons_val_two, Matrix.cons_val_three, Matrix.head_cons, Matrix.tail_cons,
          mul_zero, zero_add, add_zero];
         linear_combination habc + (phiGold / 2) ^ 2 * hs0 +
           (1 / 2 : ℝ) ^ 2 * hs1 + ((phiGold - 1) / 2) ^ 2 * hs2)
  have hq1 : ∀ idx : Fin 4 × Bool, quarticSum4 (cell600Vert (Sum.inl idx)) = 1 := by
    rintro ⟨μ₀, b⟩
    unfold quarticSum4 cell600Vert hypercubic8
    fin_cases μ₀ <;> cases b <;> (simp [signBool]; try norm_num)
  have hq2 : ∀ idx : Bool × Bool × Bool × Bool,
      quarticSum4 (cell600Vert (Sum.inr (Sum.inl idx))) = 1 / 4 := by
    rintro ⟨s0, s1, s2, s3⟩
    unfold quarticSum4 cell600Vert
    cases s0 <;> cases s1 <;> cases s2 <;> cases s3 <;>
      simp [signBool, Fin.sum_univ_four] <;> norm_num
  have hq3 : ∀ idx : Fin 12 × (Bool × Bool × Bool),
      quarticSum4 (cell600Vert (Sum.inr (Sum.inr idx))) = 1 / 2 := by
    rintro ⟨p, s0, s1, s2⟩
    unfold quarticSum4 cell600Vert orbit3VecGen
    have habc4 : (phiGold / 2) ^ 4 + (1 / 2 : ℝ) ^ 4 + ((phiGold - 1) / 2) ^ 4 = 1 / 2 :=
      phiGold_abc_power_sums.2.1
    have hs0 : signBool s0 ^ 4 = 1 := by cases s0 <;> norm_num [signBool]
    have hs1 : signBool s1 ^ 4 = 1 := by cases s1 <;> norm_num [signBool]
    have hs2 : signBool s2 ^ 4 = 1 := by cases s2 <;> norm_num [signBool]
    fin_cases p <;>
      (simp only [evenPerm4, Fin.sum_univ_four, Matrix.cons_val_zero, Matrix.cons_val_one,
        Matrix.cons_val_two, Matrix.cons_val_three, Matrix.head_cons, Matrix.tail_cons,
        zero_pow (by norm_num : 4 ≠ 0), zero_add, add_zero];
       linear_combination habc4 + (phiGold / 2) ^ 4 * hs0 +
         (1 / 2 : ℝ) ^ 4 * hs1 + ((phiGold - 1) / 2) ^ 4 * hs2)
  have hinj : Function.Injective cell600Vert := by
    intro x y hxy
    have hq : quarticSum4 (cell600Vert x) = quarticSum4 (cell600Vert y) := congrArg quarticSum4 hxy
    rcases x with ⟨μ₁, b₁⟩ | ⟨s₁0, s₁1, s₁2, s₁3⟩ | ⟨p₁, s₁0, s₁1, s₁2⟩ <;>
      rcases y with ⟨μ₂, b₂⟩ | ⟨s₂0, s₂1, s₂2, s₂3⟩ | ⟨p₂, s₂0, s₂1, s₂2⟩
    · have hμ : μ₁ = μ₂ := by
        by_contra hne
        have h := congrFun hxy μ₁
        simp only [cell600Vert, hypercubic8, ↓reduceIte, if_neg hne] at h
        cases b₁ <;> norm_num [signBool] at h
      subst hμ
      have hb : b₁ = b₂ := by
        have h := congrFun hxy μ₁
        simp only [cell600Vert, hypercubic8, ↓reduceIte] at h
        cases b₁ <;> cases b₂ <;> norm_num [signBool] at h <;> rfl
      subst hb; rfl
    · rw [hq1, hq2] at hq; norm_num at hq
    · rw [hq1, hq3] at hq; norm_num at hq
    · rw [hq2, hq1] at hq; norm_num at hq
    · have h0 := congrFun hxy 0
      have h1 := congrFun hxy 1
      have h2 := congrFun hxy 2
      have h3 := congrFun hxy 3
      simp only [cell600Vert, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
        Matrix.cons_val_three, Matrix.head_cons, Matrix.tail_cons] at h0 h1 h2 h3
      have hb_eq : ∀ u v : Bool, signBool u / 2 = signBool v / 2 → u = v := by
        intro u v huv; cases u <;> cases v <;> norm_num [signBool] at huv <;> rfl
      rw [hb_eq _ _ h0, hb_eq _ _ h1, hb_eq _ _ h2, hb_eq _ _ h3]
    · rw [hq2, hq3] at hq; norm_num at hq
    · rw [hq3, hq1] at hq; norm_num at hq
    · rw [hq3, hq2] at hq; norm_num at hq
    · have hc0 : (0 : ℝ) < (phiGold - 1) / 2 := phiGold_props.2.2.1
      have hba : (1 / 2 : ℝ) < phiGold / 2 := phiGold_props.2.2.2.2
      have hslot : ∀ μ : Fin 4, evenPerm4 p₁ μ = evenPerm4 p₂ μ := by
        intro μ
        have hsq : cell600Vert (Sum.inr (Sum.inr (p₁, s₁0, s₁1, s₁2))) μ ^ 2 =
            cell600Vert (Sum.inr (Sum.inr (p₂, s₂0, s₂1, s₂2))) μ ^ 2 := by
          rw [hxy]
        have hval_sq : ∀ (k : Fin 4) (t0 t1 t2 : Bool),
            (![signBool t0 * (phiGold / 2), signBool t1 * (1 / 2),
                signBool t2 * ((phiGold - 1) / 2), 0] : Fin 4 → ℝ) k ^ 2 =
            match k with
            | 0 => (phiGold / 2) ^ 2
            | 1 => (1 / 2 : ℝ) ^ 2
            | 2 => ((phiGold - 1) / 2) ^ 2
            | 3 => 0 := by
          intro k t0 t1 t2
          fin_cases k <;> simp [mul_pow, signBool_sq]
        simp only [cell600Vert, orbit3VecGen, hval_sq] at hsq
        exact orbit3_slot_eq_of_sq_eq (evenPerm4 p₁ μ) (evenPerm4 p₂ μ) hsq
      have hp : p₁ = p₂ := evenPerm4_injective (funext hslot)
      subst hp
      have hex_slot : ∀ k : Fin 4, ∃ μ : Fin 4, evenPerm4 p₁ μ = k := by
        intro k
        have hdec : ∀ q : Fin 12, ∀ m : Fin 4, ∃ μ : Fin 4, evenPerm4 q μ = m := by decide
        exact hdec p₁ k
      obtain ⟨μ0, hμ0⟩ := hex_slot 0
      obtain ⟨μ1, hμ1⟩ := hex_slot 1
      obtain ⟨μ2, hμ2⟩ := hex_slot 2
      have h0 := congrFun hxy μ0
      have h1 := congrFun hxy μ1
      have h2 := congrFun hxy μ2
      simp only [cell600Vert, orbit3VecGen, hμ0, hμ1, hμ2, Matrix.cons_val_zero,
        Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons] at h0 h1 h2
      have hs_eq : ∀ (r : ℝ), 0 < r → ∀ u v : Bool, signBool u * r = signBool v * r → u = v := by
        intro r hr u v huv
        cases u <;> cases v <;> simp only [signBool] at huv <;> first | rfl | linarith
      rw [hs_eq (phiGold / 2) (by linarith) _ _ h0,
          hs_eq (1 / 2) (by norm_num) _ _ h1,
          hs_eq ((phiGold - 1) / 2) hc0 _ _ h2]
  exact ⟨hcard, hunit, hinj⟩

/-- Exact 8-sign average identities for `(s₀ x + s₁ y + s₂ z)^m` (`m = 2, 4, 6`). -/
private lemma sign3_sum_pow (x y z : ℝ) :
    (∑ s : Bool × Bool × Bool, (signBool s.1 * x + signBool s.2.1 * y + signBool s.2.2 * z) ^ 2) =
      8 * (x ^ 2 + y ^ 2 + z ^ 2) ∧
    (∑ s : Bool × Bool × Bool, (signBool s.1 * x + signBool s.2.1 * y + signBool s.2.2 * z) ^ 4) =
      8 * (x ^ 4 + y ^ 4 + z ^ 4 + 6 * (x ^ 2 * y ^ 2 + y ^ 2 * z ^ 2 + z ^ 2 * x ^ 2)) ∧
    (∑ s : Bool × Bool × Bool, (signBool s.1 * x + signBool s.2.1 * y + signBool s.2.2 * z) ^ 6) =
      8 * (x ^ 6 + y ^ 6 + z ^ 6 +
        15 * (x ^ 4 * y ^ 2 + x ^ 2 * y ^ 4 + y ^ 4 * z ^ 2 + y ^ 2 * z ^ 4 +
              z ^ 4 * x ^ 2 + z ^ 2 * x ^ 4) +
        90 * x ^ 2 * y ^ 2 * z ^ 2) := by
  refine ⟨?_, ?_, ?_⟩ <;>
    (simp only [Fintype.sum_prod_type, Fintype.sum_bool, signBool]; ring)

private def evenPermSlot0 : Fin 12 → Fin 4
  | 0 => 0 | 1 => 2 | 2 => 1 | 3 => 0 | 4 => 3 | 5 => 1
  | 6 => 0 | 7 => 3 | 8 => 2 | 9 => 1 | 10 => 3 | 11 => 2

private def evenPermSlot1 : Fin 12 → Fin 4
  | 0 => 1 | 1 => 0 | 2 => 2 | 3 => 3 | 4 => 1 | 5 => 0
  | 6 => 2 | 7 => 0 | 8 => 3 | 9 => 3 | 10 => 2 | 11 => 1

private def evenPermSlot2 : Fin 12 → Fin 4
  | 0 => 2 | 1 => 1 | 2 => 0 | 3 => 1 | 4 => 0 | 5 => 3
  | 6 => 3 | 7 => 2 | 8 => 0 | 9 => 2 | 10 => 1 | 11 => 3

/-- Exact Orbit-3 symbolic sums over all `96` vertices `(Fin 12 × Bool × Bool × Bool)`. -/
private lemma orbit3_sums_symbolic (a b c : ℝ) (k : Fin 4 → ℝ) :
    let p2 : ℝ := k 0 ^ 2 + k 1 ^ 2 + k 2 ^ 2 + k 3 ^ 2
    let p4 : ℝ := k 0 ^ 4 + k 1 ^ 4 + k 2 ^ 4 + k 3 ^ 4
    let e22 : ℝ := k 0 ^ 2 * k 1 ^ 2 + k 0 ^ 2 * k 2 ^ 2 + k 0 ^ 2 * k 3 ^ 2 +
      k 1 ^ 2 * k 2 ^ 2 + k 1 ^ 2 * k 3 ^ 2 + k 2 ^ 2 * k 3 ^ 2
    let p6 : ℝ := k 0 ^ 6 + k 1 ^ 6 + k 2 ^ 6 + k 3 ^ 6
    let m42 : ℝ :=
      k 0 ^ 4 * k 1 ^ 2 + k 0 ^ 2 * k 1 ^ 4 + k 0 ^ 4 * k 2 ^ 2 + k 0 ^ 2 * k 2 ^ 4 +
      k 0 ^ 4 * k 3 ^ 2 + k 0 ^ 2 * k 3 ^ 4 + k 1 ^ 4 * k 2 ^ 2 + k 1 ^ 2 * k 2 ^ 4 +
      k 1 ^ 4 * k 3 ^ 2 + k 1 ^ 2 * k 3 ^ 4 + k 2 ^ 4 * k 3 ^ 2 + k 2 ^ 2 * k 3 ^ 4
    let m222 : ℝ :=
      k 0 ^ 2 * k 1 ^ 2 * k 2 ^ 2 + k 0 ^ 2 * k 1 ^ 2 * k 3 ^ 2 +
      k 0 ^ 2 * k 2 ^ 2 * k 3 ^ 2 + k 1 ^ 2 * k 2 ^ 2 * k 3 ^ 2
    (∑ idx : Fin 12 × (Bool × Bool × Bool), dot4 (orbit3VecGen a b c idx.1 idx.2) k ^ 2) =
      24 * (a ^ 2 + b ^ 2 + c ^ 2) * p2 ∧
    (∑ idx : Fin 12 × (Bool × Bool × Bool), dot4 (orbit3VecGen a b c idx.1 idx.2) k ^ 4) =
      24 * (a ^ 4 + b ^ 4 + c ^ 4) * p4 +
        96 * (a ^ 2 * b ^ 2 + b ^ 2 * c ^ 2 + c ^ 2 * a ^ 2) * e22 ∧
    (∑ idx : Fin 12 × (Bool × Bool × Bool), dot4 (orbit3VecGen a b c idx.1 idx.2) k ^ 6) =
      24 * (a ^ 6 + b ^ 6 + c ^ 6) * p6 +
        120 * (a ^ 4 * b ^ 2 + a ^ 2 * b ^ 4 + b ^ 4 * c ^ 2 + b ^ 2 * c ^ 4 +
               c ^ 4 * a ^ 2 + c ^ 2 * a ^ 4) * m42 +
        2160 * (a ^ 2 * b ^ 2 * c ^ 2) * m222 := by
  dsimp only
  have hdot : ∀ (p : Fin 12) (s : Bool × Bool × Bool),
      dot4 (orbit3VecGen a b c p s) k =
        signBool s.1 * (a * k (evenPermSlot0 p)) + signBool s.2.1 * (b * k (evenPermSlot1 p)) +
          signBool s.2.2 * (c * k (evenPermSlot2 p)) := by
    intro p s
    unfold dot4 orbit3VecGen
    fin_cases p <;>
      (simp only [evenPerm4, evenPermSlot0, evenPermSlot1, evenPermSlot2, Fin.sum_univ_four,
        Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.cons_val_three,
        Matrix.head_cons, Matrix.tail_cons]; ring)
  have hsum12 : ∀ f : Fin 12 → ℝ, (∑ p : Fin 12, f p) =
      f 0 + f 1 + f 2 + f 3 + f 4 + f 5 + f 6 + f 7 + f 8 + f 9 + f 10 + f 11 := fun f => by
    simp only [Fin.sum_univ_succ, Fin.sum_univ_zero, add_zero]
    change f 0 + (f 1 + (f 2 + (f 3 + (f 4 + (f 5 + (f 6 + (f 7 + (f 8 + (f 9 + (f 10 + f 11)))))))))) = _
    ring
  refine ⟨?_, ?_, ?_⟩
  · rw [Fintype.sum_prod_type]
    simp_rw [hdot, fun p =>
      (sign3_sum_pow (a * k (evenPermSlot0 p)) (b * k (evenPermSlot1 p)) (c * k (evenPermSlot2 p))).1]
    rw [hsum12]
    simp only [evenPermSlot0, evenPermSlot1, evenPermSlot2]
    ring
  · rw [Fintype.sum_prod_type]
    simp_rw [hdot, fun p =>
      (sign3_sum_pow (a * k (evenPermSlot0 p)) (b * k (evenPermSlot1 p)) (c * k (evenPermSlot2 p))).2.1]
    rw [hsum12]
    simp only [evenPermSlot0, evenPermSlot1, evenPermSlot2]
    ring
  · rw [Fintype.sum_prod_type]
    simp_rw [hdot, fun p =>
      (sign3_sum_pow (a * k (evenPermSlot0 p)) (b * k (evenPermSlot1 p)) (c * k (evenPermSlot2 p))).2.2]
    rw [hsum12]
    simp only [evenPermSlot0, evenPermSlot1, evenPermSlot2]
    ring

/-- Exact Orbit-2 (`16` half-integer vertices) degree-2, 4, 6 sums. -/
private lemma orbit2_sums (k : Fin 4 → ℝ) :
    let p2 : ℝ := k 0 ^ 2 + k 1 ^ 2 + k 2 ^ 2 + k 3 ^ 2
    let p4 : ℝ := k 0 ^ 4 + k 1 ^ 4 + k 2 ^ 4 + k 3 ^ 4
    let e22 : ℝ := k 0 ^ 2 * k 1 ^ 2 + k 0 ^ 2 * k 2 ^ 2 + k 0 ^ 2 * k 3 ^ 2 +
      k 1 ^ 2 * k 2 ^ 2 + k 1 ^ 2 * k 3 ^ 2 + k 2 ^ 2 * k 3 ^ 2
    let p6 : ℝ := k 0 ^ 6 + k 1 ^ 6 + k 2 ^ 6 + k 3 ^ 6
    let m42 : ℝ :=
      k 0 ^ 4 * k 1 ^ 2 + k 0 ^ 2 * k 1 ^ 4 + k 0 ^ 4 * k 2 ^ 2 + k 0 ^ 2 * k 2 ^ 4 +
      k 0 ^ 4 * k 3 ^ 2 + k 0 ^ 2 * k 3 ^ 4 + k 1 ^ 4 * k 2 ^ 2 + k 1 ^ 2 * k 2 ^ 4 +
      k 1 ^ 4 * k 3 ^ 2 + k 1 ^ 2 * k 3 ^ 4 + k 2 ^ 4 * k 3 ^ 2 + k 2 ^ 2 * k 3 ^ 4
    let m222 : ℝ :=
      k 0 ^ 2 * k 1 ^ 2 * k 2 ^ 2 + k 0 ^ 2 * k 1 ^ 2 * k 3 ^ 2 +
      k 0 ^ 2 * k 2 ^ 2 * k 3 ^ 2 + k 1 ^ 2 * k 2 ^ 2 * k 3 ^ 2
    (∑ s : Bool × Bool × Bool × Bool,
      dot4 (cell600Vert (Sum.inr (Sum.inl s))) k ^ 2) = 4 * p2 ∧
    (∑ s : Bool × Bool × Bool × Bool,
      dot4 (cell600Vert (Sum.inr (Sum.inl s))) k ^ 4) = p4 + 6 * e22 ∧
    (∑ s : Bool × Bool × Bool × Bool,
      dot4 (cell600Vert (Sum.inr (Sum.inl s))) k ^ 6) =
        (1 / 4 : ℝ) * p6 + (15 / 4 : ℝ) * m42 + (45 / 2 : ℝ) * m222 := by
  dsimp only
  have hdot : ∀ s : Bool × Bool × Bool × Bool,
      dot4 (cell600Vert (Sum.inr (Sum.inl s))) k =
        (signBool s.1 * k 0 + signBool s.2.1 * k 1 +
          signBool s.2.2.1 * k 2 + signBool s.2.2.2 * k 3) / 2 := by
    rintro ⟨s0, s1, s2, s3⟩
    unfold dot4 cell600Vert
    simp only [Fin.sum_univ_four, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.cons_val_three, Matrix.head_cons, Matrix.tail_cons]
    ring
  refine ⟨?_, ?_, ?_⟩ <;>
    (simp_rw [hdot]; simp only [Fintype.sum_prod_type, Fintype.sum_bool, signBool]; ring)

/-- Exact `600-Cell` (`120` vertices of `2I`) spherical 2-, 4-, and 6-design identities for ALL `k ∈ ℝ⁴`. -/
theorem cell600_exact_spherical_2_4_6_design (k : Fin 4 → ℝ) :
    (1 / 120 : ℝ) * (∑ idx : Cell600Idx, dot4 (cell600Vert idx) k ^ 2) =
      (1 / 4 : ℝ) * normSq4 k ∧
    (1 / 120 : ℝ) * (∑ idx : Cell600Idx, dot4 (cell600Vert idx) k ^ 4) =
      (1 / 8 : ℝ) * normSq4 k ^ 2 ∧
    (1 / 120 : ℝ) * (∑ idx : Cell600Idx, dot4 (cell600Vert idx) k ^ 6) =
      (5 / 64 : ℝ) * normSq4 k ^ 3 := by
  have horb1 : ∀ m : ℕ,
      (∑ idx : Fin 4 × Bool, dot4 (hypercubic8 idx) k ^ (2 * m)) =
        2 * (k 0 ^ (2 * m) + k 1 ^ (2 * m) + k 2 ^ (2 * m) + k 3 ^ (2 * m)) := by
    intro m
    rw [Fintype.sum_prod_type]
    have hpt : ∀ μ : Fin 4, ∀ b : Bool,
        dot4 (hypercubic8 (μ, b)) k = signBool b * k μ := by
      intro μ b
      unfold dot4 hypercubic8
      fin_cases μ <;> simp
    simp_rw [hpt, mul_pow, Fintype.sum_bool]
    have hsb : ∀ b : Bool, signBool b ^ (2 * m) = 1 := fun b => by
      rw [pow_mul, signBool_sq, one_pow]
    simp_rw [hsb, one_mul, Fin.sum_univ_four]
    ring
  have h1_2 : (∑ idx : Fin 4 × Bool, dot4 (hypercubic8 idx) k ^ 2) =
      2 * (k 0 ^ 2 + k 1 ^ 2 + k 2 ^ 2 + k 3 ^ 2) := horb1 1
  have h1_4 : (∑ idx : Fin 4 × Bool, dot4 (hypercubic8 idx) k ^ 4) =
      2 * (k 0 ^ 4 + k 1 ^ 4 + k 2 ^ 4 + k 3 ^ 4) := horb1 2
  have h1_6 : (∑ idx : Fin 4 × Bool, dot4 (hypercubic8 idx) k ^ 6) =
      2 * (k 0 ^ 6 + k 1 ^ 6 + k 2 ^ 6 + k 3 ^ 6) := horb1 3
  have h2 := orbit2_sums k
  have h3 := orbit3_sums_symbolic (phiGold / 2) (1 / 2) ((phiGold - 1) / 2) k
  have hp := phiGold_abc_power_sums
  have hnorm : normSq4 k = k 0 ^ 2 + k 1 ^ 2 + k 2 ^ 2 + k 3 ^ 2 := by
    unfold normSq4 dot4
    simp only [Fin.sum_univ_four]
    ring
  refine ⟨?_, ?_, ?_⟩
  · rw [Fintype.sum_sum_type, Fintype.sum_sum_type]
    change (1 / 120 : ℝ) * ((∑ idx : Fin 4 × Bool, dot4 (hypercubic8 idx) k ^ 2) +
      ((∑ s : Bool × Bool × Bool × Bool, dot4 (cell600Vert (Sum.inr (Sum.inl s))) k ^ 2) +
       (∑ idx : Fin 12 × (Bool × Bool × Bool),
         dot4 (orbit3VecGen (phiGold / 2) (1 / 2) ((phiGold - 1) / 2) idx.1 idx.2) k ^ 2))) = _
    rw [h1_2, h2.1, h3.1, hp.1, hnorm]
    ring
  · rw [Fintype.sum_sum_type, Fintype.sum_sum_type]
    change (1 / 120 : ℝ) * ((∑ idx : Fin 4 × Bool, dot4 (hypercubic8 idx) k ^ 4) +
      ((∑ s : Bool × Bool × Bool × Bool, dot4 (cell600Vert (Sum.inr (Sum.inl s))) k ^ 4) +
       (∑ idx : Fin 12 × (Bool × Bool × Bool),
         dot4 (orbit3VecGen (phiGold / 2) (1 / 2) ((phiGold - 1) / 2) idx.1 idx.2) k ^ 4))) = _
    rw [h1_4, h2.2.1, h3.2.1, hp.2.1, hp.2.2.1, hnorm]
    ring
  · rw [Fintype.sum_sum_type, Fintype.sum_sum_type]
    change (1 / 120 : ℝ) * ((∑ idx : Fin 4 × Bool, dot4 (hypercubic8 idx) k ^ 6) +
      ((∑ s : Bool × Bool × Bool × Bool, dot4 (cell600Vert (Sum.inr (Sum.inl s))) k ^ 6) +
       (∑ idx : Fin 12 × (Bool × Bool × Bool),
         dot4 (orbit3VecGen (phiGold / 2) (1 / 2) ((phiGold - 1) / 2) idx.1 idx.2) k ^ 6))) = _
    rw [h1_6, h2.2.2, h3.2.2, hp.2.2.2.1, hp.2.2.2.2.1, hp.2.2.2.2.2, hnorm]
    ring

/-- **Exact `F₄` 24-Cell (`24` roots) 2-Design, 4-Design, & Rank-6 Obstruction Theorem:**
1. Exact unit norms & injectivity (`24` distinct roots);
2. Exact 2-design `(1/24) ∑ (v · k)² = (1/4) ‖k‖²`;
3. Exact 4-design `(1/24) ∑ (v · k)⁴ = (1/8) ‖k‖⁴` (`0%` `O(k⁴)` anisotropy!);
4. **Rank-6 Obstruction:** `(1/24) ∑ (v · e₀)⁶ = 1/16 ≠ 5/64` while
   `(1/24) ∑ (v · (e₀ + e₁)/√2)⁶ = 3/32 ≠ 1/16` (and `≠ 5/64`)! -/
theorem f4_roots24_design_and_rank6_obstruction :
    Fintype.card (Fin 6 × Bool × Bool) = 24 ∧
    (∀ idx : Fin 6 × Bool × Bool, normSq4 (f4Roots24 idx) = 1) ∧
    Function.Injective f4Roots24 ∧
    (∀ k : Fin 4 → ℝ,
      (1 / 24 : ℝ) * (∑ idx : Fin 6 × Bool × Bool, dot4 (f4Roots24 idx) k ^ 2) =
        (1 / 4 : ℝ) * normSq4 k ∧
      (1 / 24 : ℝ) * (∑ idx : Fin 6 × Bool × Bool, dot4 (f4Roots24 idx) k ^ 4) =
        (1 / 8 : ℝ) * normSq4 k ^ 2 ∧
      (1 / 24 : ℝ) * (∑ idx : Fin 6 × Bool × Bool, dot4 (f4Roots24 idx) k ^ 6) =
        (1 / 16 : ℝ) * (k 0 ^ 6 + k 1 ^ 6 + k 2 ^ 6 + k 3 ^ 6) +
        (5 / 16 : ℝ) * (k 0 ^ 4 * k 1 ^ 2 + k 0 ^ 2 * k 1 ^ 4 + k 0 ^ 4 * k 2 ^ 2 +
          k 0 ^ 2 * k 2 ^ 4 + k 0 ^ 4 * k 3 ^ 2 + k 0 ^ 2 * k 3 ^ 4 +
          k 1 ^ 4 * k 2 ^ 2 + k 1 ^ 2 * k 2 ^ 4 + k 1 ^ 4 * k 3 ^ 2 +
          k 1 ^ 2 * k 3 ^ 4 + k 2 ^ 4 * k 3 ^ 2 + k 2 ^ 2 * k 3 ^ 4)) ∧
    (normSq4 ![1, 0, 0, 0] = 1 ∧
     normSq4 ![1 / Real.sqrt 2, 1 / Real.sqrt 2, 0, 0] = 1 ∧
     (1 / 24 : ℝ) * (∑ idx : Fin 6 × Bool × Bool, dot4 (f4Roots24 idx) ![1, 0, 0, 0] ^ 6) = 1 / 16 ∧
     (1 / 24 : ℝ) * (∑ idx : Fin 6 × Bool × Bool,
       dot4 (f4Roots24 idx) ![1 / Real.sqrt 2, 1 / Real.sqrt 2, 0, 0] ^ 6) = 3 / 32 ∧
     (1 / 16 : ℝ) ≠ 5 / 64 ∧ (3 / 32 : ℝ) ≠ 5 / 64 ∧ (1 / 16 : ℝ) ≠ 3 / 32) := by
  have hs2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hs2pos : (0 : ℝ) < Real.sqrt 2 := by positivity
  have hunit : ∀ idx : Fin 6 × Bool × Bool, normSq4 (f4Roots24 idx) = 1 := by
    rintro ⟨m, b1, b2⟩
    unfold normSq4 dot4 f4Roots24
    have h1 := signBool_sq b1
    have h2 := signBool_sq b2
    fin_cases m <;>
      (simp only [f4Pair, Fin.sum_univ_four, Fin.reduceEq, ↓reduceIte, mul_zero, zero_add, add_zero];
       rw [← sq, ← sq, div_pow, div_pow, h1, h2, hs2];
       norm_num)
  have hinj : Function.Injective f4Roots24 := by
    rintro ⟨m₁, a₁, b₁⟩ ⟨m₂, a₂, b₂⟩ h
    have hnz : ∀ (m : Fin 6) (a b : Bool) (μ : Fin 4),
        f4Roots24 (m, a, b) μ ≠ 0 ↔ μ = (f4Pair m).1 ∨ μ = (f4Pair m).2 := by
      intro m a b μ
      unfold f4Roots24
      have hne1 : signBool a / Real.sqrt 2 ≠ 0 := by
        cases a <;> simp only [signBool] <;> positivity
      have hne2 : signBool b / Real.sqrt 2 ≠ 0 := by
        cases b <;> simp only [signBool] <;> positivity
      by_cases h1 : μ = (f4Pair m).1
      · subst h1; simp [hne1]
      · by_cases h2 : μ = (f4Pair m).2
        · subst h2; simp [h1, hne2]
        · simp [h1, h2]
    have hm : m₁ = m₂ := by
      have hsupp : ∀ μ : Fin 4, (μ = (f4Pair m₁).1 ∨ μ = (f4Pair m₁).2) ↔
          (μ = (f4Pair m₂).1 ∨ μ = (f4Pair m₂).2) := by
        intro μ
        rw [← hnz m₁ a₁ b₁ μ, ← hnz m₂ a₂ b₂ μ, h]
      fin_cases m₁ <;> fin_cases m₂ <;> first | rfl |
        (exfalso;
         have h0 := hsupp 0; have h1 := hsupp 1; have h2 := hsupp 2; have h3 := hsupp 3;
         simp [f4Pair] at h0 h1 h2 h3)
    subst hm
    have hne : (f4Pair m₁).2 ≠ (f4Pair m₁).1 := by fin_cases m₁ <;> decide
    have hc1 := congrFun h (f4Pair m₁).1
    have hc2 := congrFun h (f4Pair m₁).2
    simp only [f4Roots24, ↓reduceIte, if_neg hne] at hc1 hc2
    have hinv_pos : (0 : ℝ) < 1 / Real.sqrt 2 := by positivity
    have hdiv : ∀ u v : Bool, signBool u / Real.sqrt 2 = signBool v / Real.sqrt 2 → u = v := by
      intro u v huv
      cases u <;> cases v <;> simp only [signBool] at huv <;>
        first | rfl | (exfalso; rw [neg_div] at huv; linarith)
    rw [hdiv _ _ hc1, hdiv _ _ hc2]
  have hdot : ∀ (m : Fin 6) (b1 b2 : Bool) (k : Fin 4 → ℝ),
      dot4 (f4Roots24 (m, b1, b2)) k =
        (signBool b1 * k (f4Pair m).1 + signBool b2 * k (f4Pair m).2) / Real.sqrt 2 := by
    intro m b1 b2 k
    unfold dot4 f4Roots24
    fin_cases m <;>
      (simp only [f4Pair, Fin.sum_univ_four, Fin.reduceEq, ↓reduceIte, zero_mul, zero_add, add_zero];
       ring)
  have hsum6 : ∀ f : Fin 6 → ℝ, (∑ m : Fin 6, f m) = f 0 + f 1 + f 2 + f 3 + f 4 + f 5 := fun f => by
    simp only [Fin.sum_univ_succ, Fin.sum_univ_zero, add_zero]
    change f 0 + (f 1 + (f 2 + (f 3 + (f 4 + f 5)))) = _
    ring
  have hmoments : ∀ k : Fin 4 → ℝ,
      (1 / 24 : ℝ) * (∑ idx : Fin 6 × Bool × Bool, dot4 (f4Roots24 idx) k ^ 2) =
        (1 / 4 : ℝ) * normSq4 k ∧
      (1 / 24 : ℝ) * (∑ idx : Fin 6 × Bool × Bool, dot4 (f4Roots24 idx) k ^ 4) =
        (1 / 8 : ℝ) * normSq4 k ^ 2 ∧
      (1 / 24 : ℝ) * (∑ idx : Fin 6 × Bool × Bool, dot4 (f4Roots24 idx) k ^ 6) =
        (1 / 16 : ℝ) * (k 0 ^ 6 + k 1 ^ 6 + k 2 ^ 6 + k 3 ^ 6) +
        (5 / 16 : ℝ) * (k 0 ^ 4 * k 1 ^ 2 + k 0 ^ 2 * k 1 ^ 4 + k 0 ^ 4 * k 2 ^ 2 +
          k 0 ^ 2 * k 2 ^ 4 + k 0 ^ 4 * k 3 ^ 2 + k 0 ^ 2 * k 3 ^ 4 +
          k 1 ^ 4 * k 2 ^ 2 + k 1 ^ 2 * k 2 ^ 4 + k 1 ^ 4 * k 3 ^ 2 +
          k 1 ^ 2 * k 3 ^ 4 + k 2 ^ 4 * k 3 ^ 2 + k 2 ^ 2 * k 3 ^ 4) := by
    intro k
    have hnorm : normSq4 k = k 0 ^ 2 + k 1 ^ 2 + k 2 ^ 2 + k 3 ^ 2 := by
      unfold normSq4 dot4; simp only [Fin.sum_univ_four]; ring
    have hs2_4 : Real.sqrt 2 ^ 4 = 4 := by
      calc Real.sqrt 2 ^ 4 = (Real.sqrt 2 ^ 2) ^ 2 := by ring
        _ = 4 := by rw [hs2]; norm_num
    have hs2_6 : Real.sqrt 2 ^ 6 = 8 := by
      calc Real.sqrt 2 ^ 6 = (Real.sqrt 2 ^ 2) ^ 3 := by ring
        _ = 8 := by rw [hs2]; norm_num
    refine ⟨?_, ?_, ?_⟩
    · rw [Fintype.sum_prod_type]
      simp_rw [Fintype.sum_prod_type, hdot, div_pow, hs2, Fintype.sum_bool, signBool]
      rw [hsum6, hnorm]
      simp only [f4Pair]
      ring
    · rw [Fintype.sum_prod_type]
      simp_rw [Fintype.sum_prod_type, hdot, div_pow, hs2_4, Fintype.sum_bool, signBool]
      rw [hsum6, hnorm]
      simp only [f4Pair]
      ring
    · rw [Fintype.sum_prod_type]
      simp_rw [Fintype.sum_prod_type, hdot, div_pow, hs2_6, Fintype.sum_bool, signBool]
      rw [hsum6]
      simp only [f4Pair]
      ring
  refine ⟨by decide, hunit, hinj, hmoments, ?_, ?_, ?_, ?_, by norm_num, by norm_num, by norm_num⟩
  · unfold normSq4 dot4; simp [Fin.sum_univ_four]
  · unfold normSq4 dot4
    simp only [Fin.sum_univ_four, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.cons_val_three, Matrix.head_cons, Matrix.tail_cons, mul_zero, add_zero]
    field_simp [hs2pos.ne']
    linarith [hs2]
  · rw [(hmoments ![1, 0, 0, 0]).2.2]
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.cons_val_three, Matrix.head_cons, Matrix.tail_cons]
    norm_num
  · rw [(hmoments ![1 / Real.sqrt 2, 1 / Real.sqrt 2, 0, 0]).2.2]
    have hs2_6 : (1 / Real.sqrt 2) ^ 6 = 1 / 8 := by
      rw [div_pow, one_pow, show Real.sqrt 2 ^ 6 = (Real.sqrt 2 ^ 2) ^ 3 by ring, hs2]; norm_num
    have hs2_4 : (1 / Real.sqrt 2) ^ 4 = 1 / 4 := by
      rw [div_pow, one_pow, show Real.sqrt 2 ^ 4 = (Real.sqrt 2 ^ 2) ^ 2 by ring, hs2]; norm_num
    have hs2_2 : (1 / Real.sqrt 2) ^ 2 = 1 / 2 := by
      rw [div_pow, one_pow, hs2]
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.cons_val_three, Matrix.head_cons, Matrix.tail_cons, hs2_6, hs2_4, hs2_2]
    norm_num

private lemma antipodal_odd_moment_zero {ι : Type*} [Fintype ι]
    (v : ι → Fin 4 → ℝ) (inv : ι ≃ ι)
    (hneg : ∀ i : ι, v (inv i) = -(v i)) (k : Fin 4 → ℝ) (m : ℕ) :
    (∑ i : ι, dot4 (v i) k ^ (2 * m + 1)) = 0 := by
  have hsum : (∑ i : ι, dot4 (v i) k ^ (2 * m + 1)) =
      -(∑ i : ι, dot4 (v i) k ^ (2 * m + 1)) := by
    calc (∑ i : ι, dot4 (v i) k ^ (2 * m + 1))
        = ∑ i : ι, dot4 (v (inv i)) k ^ (2 * m + 1) :=
            (Fintype.sum_equiv inv _ _ (fun _ => rfl)).symm
      _ = ∑ i : ι, (-(dot4 (v i) k)) ^ (2 * m + 1) := by
            refine Finset.sum_congr rfl fun i _ => ?_
            rw [hneg i, dot4_neg_left]
      _ = ∑ i : ι, -(dot4 (v i) k ^ (2 * m + 1)) := by
            refine Finset.sum_congr rfl fun i _ => ?_
            rw [Odd.neg_pow ⟨m, rfl⟩]
      _ = -(∑ i : ι, dot4 (v i) k ^ (2 * m + 1)) := by rw [Finset.sum_neg_distrib]
  linarith

/-- **Part 2 Headline Theorem (Module 47, `.mathematics`):**
Exact 4D Spherical-Design Separation across `4-Diamond` (`A₄`, `5`), `Hypercubic` (`B₄` / `ℤ⁴`, `8`),
single-shell `F₄` 24-Cell (`24`), and `600-Cell` (`H₄` / `2I`, `120`), isolating the Single-Shell
Rigid-Crystal (`A₄` / `B₄` / `F₄` 24-Cell) Rank-6 Obstruction vs. `600-Cell` (`H₄` / `2I`):
1. **Exact odd-moment vanishing & 2-design isotropy:** `∑ simplexUnit4 = 0`, all odd moments
   `∑ (v · k)^(2m+1) = 0` vanish identically on the antipodal constellations (`hypercubic8`,
   `f4Roots24`, `cell600Vert`), and all 4 constellations satisfy `(1/|S|) ∑ (v · k)² = (1/4) ‖k‖²`;
2. **4-design separation (`O(k⁴)` isotropy):** `4-Diamond` (`13/64 ≠ 5/32 ≠ 1/8`) and `Hypercubic`
   `B₄` (`1/4 ≠ 1/16 ≠ 1/8`) FAIL, while `F₄` 24-cell (`24`) and `600-Cell` (`120`) are EXACT 4-designs;
3. **Single-shell 6-design separation (graviton birefringence no-go):** the single 24-vector NN
   shell `f4Roots24` FAILS the 6-design condition (`1/16` at `e₀` vs. `3/32` at `(e₀ + e₁)/√2`, both
   `≠ 5/64`), whereas `600-Cell` (`120` distinct unit vertices of `W(H₄)` / `2I`, with every
   `evenPermEquiv4 p` certified even) IS an exact 4D spherical 2-, 4-, AND 6-design
   (`(1/120) ∑ (v · k)⁶ = (5/64) ‖k‖⁶` for ALL `k ∈ ℝ⁴`).
   (Note: while an equal-weight two-shell 48-root `F₄` union of `f4Roots24` and its dual 24-cell
   cancels the single-shell degree-6 deviation to `5/64`, `W(F₄)` retains a degree-6 Molien
   invariant [degrees `2, 6, 8, 12`] unlike `W(H₄)` [degrees `2, 12, 20, 30`].) -/
theorem spherical_design_4d_separation_and_rank6_obstruction :
    -- (2a) Exact odd-moment vanishing & 2-design isotropy across all 4 constellations
    ((∀ μ : Fin 4, (∑ a : Fin 5, simplexUnit4 a μ) = 0) ∧
     (∀ k : Fin 4 → ℝ,
       (∑ a : Fin 5, dot4 (simplexUnit4 a) k) = 0 ∧
       (∀ m : ℕ,
         (∑ idx : Fin 4 × Bool, dot4 (hypercubic8 idx) k ^ (2 * m + 1)) = 0 ∧
         (∑ idx : Fin 6 × Bool × Bool, dot4 (f4Roots24 idx) k ^ (2 * m + 1)) = 0 ∧
         (∑ idx : Cell600Idx, dot4 (cell600Vert idx) k ^ (2 * m + 1)) = 0) ∧
       (1 / 5 : ℝ) * (∑ a : Fin 5, dot4 (simplexUnit4 a) k ^ 2) = (1 / 4 : ℝ) * normSq4 k ∧
       (1 / 8 : ℝ) * (∑ idx : Fin 4 × Bool, dot4 (hypercubic8 idx) k ^ 2) = (1 / 4 : ℝ) * normSq4 k ∧
       (1 / 24 : ℝ) * (∑ idx : Fin 6 × Bool × Bool, dot4 (f4Roots24 idx) k ^ 2) = (1 / 4 : ℝ) * normSq4 k ∧
       (1 / 120 : ℝ) * (∑ idx : Cell600Idx, dot4 (cell600Vert idx) k ^ 2) = (1 / 4 : ℝ) * normSq4 k)) ∧
    -- (2b) 4-design failure of 4-Diamond (A₄) & Hypercubic (B₄) (explicit unit-direction witnesses)
    ((normSq4 ![0, 0, 0, 1] = 1 ∧ normSq4 ![1, 0, 0, 0] = 1 ∧
      (1 / 5 : ℝ) * (∑ a : Fin 5, dot4 (simplexUnit4 a) ![0, 0, 0, 1] ^ 4) = 13 / 64 ∧
      (1 / 5 : ℝ) * (∑ a : Fin 5, dot4 (simplexUnit4 a) ![1, 0, 0, 0] ^ 4) = 5 / 32 ∧
      (13 / 64 : ℝ) ≠ 1 / 8 ∧ (5 / 32 : ℝ) ≠ 13 / 64) ∧
     (normSq4 ![1 / 2, 1 / 2, 1 / 2, 1 / 2] = 1 ∧
      (1 / 8 : ℝ) * (∑ idx : Fin 4 × Bool, dot4 (hypercubic8 idx) ![1, 0, 0, 0] ^ 4) = 1 / 4 ∧
      (1 / 8 : ℝ) * (∑ idx : Fin 4 × Bool, dot4 (hypercubic8 idx) ![1 / 2, 1 / 2, 1 / 2, 1 / 2] ^ 4) = 1 / 16 ∧
      (1 / 4 : ℝ) ≠ 1 / 8 ∧ (1 / 16 : ℝ) ≠ 1 / 4)) ∧
    -- (2c) Single-shell F₄ 24-cell exact 4-design & rank-6 obstruction
    (Fintype.card (Fin 6 × Bool × Bool) = 24 ∧
     (∀ idx : Fin 6 × Bool × Bool, normSq4 (f4Roots24 idx) = 1) ∧
     Function.Injective f4Roots24 ∧
     (∀ k : Fin 4 → ℝ,
       (1 / 24 : ℝ) * (∑ idx : Fin 6 × Bool × Bool, dot4 (f4Roots24 idx) k ^ 4) =
         (1 / 8 : ℝ) * normSq4 k ^ 2) ∧
     (1 / 24 : ℝ) * (∑ idx : Fin 6 × Bool × Bool, dot4 (f4Roots24 idx) ![1, 0, 0, 0] ^ 6) = 1 / 16 ∧
     (1 / 24 : ℝ) * (∑ idx : Fin 6 × Bool × Bool,
       dot4 (f4Roots24 idx) ![1 / Real.sqrt 2, 1 / Real.sqrt 2, 0, 0] ^ 6) = 3 / 32 ∧
     (1 / 16 : ℝ) ≠ 5 / 64 ∧ (3 / 32 : ℝ) ≠ 5 / 64 ∧ (1 / 16 : ℝ) ≠ 3 / 32) ∧
    -- (2d) 600-Cell (120 distinct unit vertices of H₄ / 2I) exact 2-, 4-, AND 6-design
    (Fintype.card Cell600Idx = 120 ∧
     (∀ p : Fin 12, Equiv.Perm.sign (evenPermEquiv4 p) = 1) ∧
     (∀ idx : Cell600Idx, normSq4 (cell600Vert idx) = 1) ∧
     Function.Injective cell600Vert ∧
     (∀ k : Fin 4 → ℝ,
       (1 / 120 : ℝ) * (∑ idx : Cell600Idx, dot4 (cell600Vert idx) k ^ 2) = (1 / 4 : ℝ) * normSq4 k ∧
       (1 / 120 : ℝ) * (∑ idx : Cell600Idx, dot4 (cell600Vert idx) k ^ 4) = (1 / 8 : ℝ) * normSq4 k ^ 2 ∧
       (1 / 120 : ℝ) * (∑ idx : Cell600Idx, dot4 (cell600Vert idx) k ^ 6) = (5 / 64 : ℝ) * normSq4 k ^ 3)) := by
  have hodd_hyp : ∀ (k : Fin 4 → ℝ) (m : ℕ),
      (∑ idx : Fin 4 × Bool, dot4 (hypercubic8 idx) k ^ (2 * m + 1)) = 0 := by
    intro k m
    let inv : (Fin 4 × Bool) ≃ (Fin 4 × Bool) :=
      { toFun := fun p => (p.1, !p.2)
        invFun := fun p => (p.1, !p.2)
        left_inv := fun ⟨μ, b⟩ => by cases b <;> rfl
        right_inv := fun ⟨μ, b⟩ => by cases b <;> rfl }
    refine antipodal_odd_moment_zero hypercubic8 inv (fun ⟨μ₀, b⟩ => ?_) k m
    funext μ
    simp only [inv, Equiv.coe_fn_mk, Pi.neg_apply, hypercubic8]
    by_cases h : μ = μ₀
    · subst h; simp [signBool_not]
    · simp [h]
  have hodd_f4 : ∀ (k : Fin 4 → ℝ) (m : ℕ),
      (∑ idx : Fin 6 × Bool × Bool, dot4 (f4Roots24 idx) k ^ (2 * m + 1)) = 0 := by
    intro k m
    let inv : (Fin 6 × Bool × Bool) ≃ (Fin 6 × Bool × Bool) :=
      { toFun := fun p => (p.1, !p.2.1, !p.2.2)
        invFun := fun p => (p.1, !p.2.1, !p.2.2)
        left_inv := fun ⟨p, b1, b2⟩ => by cases b1 <;> cases b2 <;> rfl
        right_inv := fun ⟨p, b1, b2⟩ => by cases b1 <;> cases b2 <;> rfl }
    refine antipodal_odd_moment_zero f4Roots24 inv (fun ⟨p, b1, b2⟩ => ?_) k m
    funext μ
    simp only [inv, Equiv.coe_fn_mk, Pi.neg_apply, f4Roots24]
    split_ifs <;> simp [signBool_not, neg_div]
  have hodd_600 : ∀ (k : Fin 4 → ℝ) (m : ℕ),
      (∑ idx : Cell600Idx, dot4 (cell600Vert idx) k ^ (2 * m + 1)) = 0 := by
    intro k m
    let flip : Cell600Idx → Cell600Idx
      | Sum.inl (μ, b) => Sum.inl (μ, !b)
      | Sum.inr (Sum.inl (s0, s1, s2, s3)) => Sum.inr (Sum.inl (!s0, !s1, !s2, !s3))
      | Sum.inr (Sum.inr (p, s0, s1, s2)) => Sum.inr (Sum.inr (p, !s0, !s1, !s2))
    have hflip_inv : Function.LeftInverse flip flip := by
      rintro (⟨μ, b⟩ | ⟨s0, s1, s2, s3⟩ | ⟨p, s0, s1, s2⟩)
      · cases b <;> rfl
      · cases s0 <;> cases s1 <;> cases s2 <;> cases s3 <;> rfl
      · cases s0 <;> cases s1 <;> cases s2 <;> rfl
    let inv : Cell600Idx ≃ Cell600Idx := ⟨flip, flip, hflip_inv, hflip_inv⟩
    refine antipodal_odd_moment_zero cell600Vert inv (fun idx => ?_) k m
    rcases idx with ⟨μ₀, b⟩ | ⟨s0, s1, s2, s3⟩ | ⟨p, s0, s1, s2⟩
    · funext μ
      simp only [inv, Equiv.coe_fn_mk, flip, Pi.neg_apply, cell600Vert, hypercubic8]
      by_cases h : μ = μ₀
      · subst h; simp [signBool_not]
      · simp [h]
    · funext μ
      simp only [inv, Equiv.coe_fn_mk, flip, Pi.neg_apply, cell600Vert]
      fin_cases μ <;> simp [signBool_not, neg_div]
    · funext μ
      simp only [inv, Equiv.coe_fn_mk, flip, Pi.neg_apply, cell600Vert, orbit3VecGen]
      generalize evenPerm4 p μ = q
      fin_cases q <;> simp [signBool_not]
  have hodd_a4 : ∀ k : Fin 4 → ℝ, (∑ a : Fin 5, dot4 (simplexUnit4 a) k) = 0 := by
    intro k
    unfold dot4
    rw [Finset.sum_comm]
    refine Finset.sum_eq_zero fun μ _ => ?_
    rw [← Finset.sum_mul, simplexUnit4_geometry.2.2.1 μ, zero_mul]
  have hhyp2 : ∀ k : Fin 4 → ℝ,
      (1 / 8 : ℝ) * (∑ idx : Fin 4 × Bool, dot4 (hypercubic8 idx) k ^ 2) = (1 / 4 : ℝ) * normSq4 k := by
    intro k
    rw [Fintype.sum_prod_type]
    have hpt : ∀ μ : Fin 4, ∀ b : Bool, dot4 (hypercubic8 (μ, b)) k = signBool b * k μ := by
      intro μ b; unfold dot4 hypercubic8; fin_cases μ <;> simp
    simp_rw [hpt, mul_pow, signBool_sq, one_mul, Fintype.sum_bool]
    unfold normSq4 dot4
    simp only [Fin.sum_univ_four]
    ring
  have hhyp4 : ∀ k : Fin 4 → ℝ,
      (1 / 8 : ℝ) * (∑ idx : Fin 4 × Bool, dot4 (hypercubic8 idx) k ^ 4) =
        (1 / 4 : ℝ) * (k 0 ^ 4 + k 1 ^ 4 + k 2 ^ 4 + k 3 ^ 4) := by
    intro k
    rw [Fintype.sum_prod_type]
    have hpt : ∀ μ : Fin 4, ∀ b : Bool, dot4 (hypercubic8 (μ, b)) k = signBool b * k μ := by
      intro μ b; unfold dot4 hypercubic8; fin_cases μ <;> simp
    simp_rw [hpt, mul_pow, Fintype.sum_bool]
    have hs4 : ∀ b : Bool, signBool b ^ 4 = 1 := fun b => by cases b <;> norm_num [signBool]
    simp_rw [hs4, one_mul, Fin.sum_univ_four]
    ring
  have ha4_e3 : (1 / 5 : ℝ) * (∑ a : Fin 5, dot4 (simplexUnit4 a) ![0, 0, 0, 1] ^ 4) = 13 / 64 := by
    have hdot : ∀ a : Fin 5, dot4 (simplexUnit4 a) ![0, 0, 0, 1] = if a = 4 then -1 else 1 / 4 := by
      intro a
      have h1 : dot4 (simplexUnit4 a) ![0, 0, 0, 1] = simplexUnit4 a 3 := by
        unfold dot4; simp [Fin.sum_univ_four]
      rw [h1]
      unfold simplexUnit4
      have hsq20 : Real.sqrt 20 * Real.sqrt 20 = 20 := Real.mul_self_sqrt (by norm_num)
      fin_cases a <;>
        simp [bond4R, bond4Z, h4BasisVec, h4BasisNormSq, Fin.sum_univ_five, hsq20] <;>
        norm_num
    simp_rw [hdot]
    rw [Fin.sum_univ_five]
    simp only [Fin.reduceEq, ↓reduceIte]
    norm_num
  have ha4_e0 : (1 / 5 : ℝ) * (∑ a : Fin 5, dot4 (simplexUnit4 a) ![1, 0, 0, 0] ^ 4) = 5 / 32 := by
    have hdot4 : ∀ a : Fin 5, dot4 (simplexUnit4 a) ![1, 0, 0, 0] ^ 4 =
        if a = 0 ∨ a = 1 then 25 / 64 else 0 := by
      intro a
      have h1 : dot4 (simplexUnit4 a) ![1, 0, 0, 0] = simplexUnit4 a 0 := by
        unfold dot4; simp [Fin.sum_univ_four]
      rw [h1]
      unfold simplexUnit4
      have hs20 : Real.sqrt 20 ^ 2 = 20 := Real.sq_sqrt (by norm_num)
      have hs2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
      have hden4 : (Real.sqrt 20 * Real.sqrt 2) ^ 4 = 1600 := by
        calc (Real.sqrt 20 * Real.sqrt 2) ^ 4 = (Real.sqrt 20 ^ 2 * Real.sqrt 2 ^ 2) ^ 2 := by ring
          _ = 1600 := by rw [hs20, hs2]; norm_num
      fin_cases a <;>
        (simp [bond4R, bond4Z, h4BasisVec, h4BasisNormSq, Fin.sum_univ_five, div_pow, hden4];
         try norm_num)
    simp_rw [hdot4]
    rw [Fin.sum_univ_five]
    simp only [Fin.reduceEq, or_self, or_false, or_true, ↓reduceIte]
    norm_num
  refine ⟨⟨simplexUnit4_geometry.2.2.1,
      fun k => ⟨hodd_a4 k, fun m => ⟨hodd_hyp k m, hodd_f4 k m, hodd_600 k m⟩,
        ?_, hhyp2 k, (f4_roots24_design_and_rank6_obstruction.2.2.2.1 k).1,
        (cell600_exact_spherical_2_4_6_design k).1⟩⟩,
    ⟨⟨by unfold normSq4 dot4; simp [Fin.sum_univ_four],
      by unfold normSq4 dot4; simp [Fin.sum_univ_four],
      ha4_e3, ha4_e0, by norm_num, by norm_num⟩,
     ⟨by unfold normSq4 dot4; simp [Fin.sum_univ_four]; norm_num,
      by rw [hhyp4]; simp,
      by rw [hhyp4]; simp; norm_num,
      by norm_num, by norm_num⟩⟩,
    ⟨f4_roots24_design_and_rank6_obstruction.1,
     f4_roots24_design_and_rank6_obstruction.2.1,
     f4_roots24_design_and_rank6_obstruction.2.2.1,
     fun k => (f4_roots24_design_and_rank6_obstruction.2.2.2.1 k).2.1,
     f4_roots24_design_and_rank6_obstruction.2.2.2.2.2.2.1,
     f4_roots24_design_and_rank6_obstruction.2.2.2.2.2.2.2.1,
     by norm_num, by norm_num, by norm_num⟩,
    ⟨cell600_card_unit_and_injective.1,
     evenPermEquiv4_sign,
     cell600_card_unit_and_injective.2.1,
     cell600_card_unit_and_injective.2.2,
     cell600_exact_spherical_2_4_6_design⟩⟩
  rw [simplexUnit4_geometry.2.2.2.1 k]
  ring

end FourDSphericalDesigns

/-! ## Part 3 — Proper-Length Diffeomorphism Invariance, Acoustic Schur-Complement Annihilation,
& Fixed-Topology Solid Shear vs. Living Remeshing Zero Mode (`root := .rooted` via `Spine.energy`,
`Mod37`, `Mod38`, & `Mod46` Bridge 3) -/

section ProperLengthSchurAndLiquidCrystalShear

/-- Linearized diffeomorphism metric perturbation `h_{μν} = q_μ ξ_ν + q_ν ξ_μ` on `ℝ⁴`
(matching `Mod37.gaugePert`). -/
def diffeoMetric4 (q ξ : Fin 4 → ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  Matrix.of fun μ ν => q μ * ξ ν + q ν * ξ μ

/-- **Exact Geodesic Proper-Length Diffeomorphism Invariance (Real Jacobian, `HasDerivAt`,
Complex Momentum-Space, & Finite `Mod37.elasticMetric` Forms):**
1. For ANY bond vector `d ∈ ℝ⁴` and ANY Jacobian `J : M₄(ℝ)`, with `h = J + Jᵀ` and co-moving
   vertex shift `δd = -J d`, the linearized proper squared-length variation vanishes identically:
   `dᵀ (J + Jᵀ) d + 2 dᵀ (-J d) = 0`, and the 1-parameter geodesic squared length
   `t ↦ (d - t J d)ᵀ (I + t(J + Jᵀ)) (d - t J d)` has exact derivative `0` at `t = 0`;
2. For ANY wavevector `q`, shift `ξ`, and bond `d ∈ ℝ⁴`, BOTH the real form
   `dᵀ (q ⊗ ξ + ξ ⊗ q) d + 2 dᵀ (-(q · d) ξ) = 0` AND the complex Fourier form
   `dᵀ (i(q ⊗ ξ + ξ ⊗ q)) d + 2 dᵀ (-i(q · d) ξ) = 0` vanish identically;
3. For ANY finite invertible 3D diffeomorphism `A` (`IsUnit A.det`), `Mod37.elasticMetric A`
   satisfies `(A u)ᵀ (elasticMetric A) (A u) = uᵀ u`. -/
theorem geodesic_proper_length_diffeomorphism_invariance :
    (∀ (d : Fin 4 → ℝ) (J : Matrix (Fin 4) (Fin 4) ℝ),
      (J + Jᵀ)ᵀ = J + Jᵀ ∧
      dotProduct d ((J + Jᵀ) *ᵥ d) + 2 * dotProduct d (-(J *ᵥ d)) = 0 ∧
      HasDerivAt
        (fun t : ℝ => dotProduct (d - t • (J *ᵥ d))
          (((1 : Matrix (Fin 4) (Fin 4) ℝ) + t • (J + Jᵀ)) *ᵥ (d - t • (J *ᵥ d))))
        0 0) ∧
    (∀ (q ξ d : Fin 4 → ℝ),
      (diffeoMetric4 q ξ)ᵀ = diffeoMetric4 q ξ ∧
      dotProduct d (diffeoMetric4 q ξ *ᵥ d) + 2 * dotProduct d (-(dot4 q d) • ξ) = 0 ∧
      dotProduct (fun μ => (d μ : ℂ))
        ((Matrix.of fun μ ν => Complex.I * (diffeoMetric4 q ξ μ ν : ℂ)) *ᵥ (fun μ => (d μ : ℂ))) +
        2 * dotProduct (fun μ => (d μ : ℂ))
          (fun μ => -(Complex.I * (dot4 q d : ℂ)) * (ξ μ : ℂ)) = 0) ∧
    (∀ (A : Matrix (Fin 3) (Fin 3) ℝ), IsUnit A.det → ∀ u : Fin 3 → ℝ,
      dotProduct (A *ᵥ u)
        (Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.elasticMetric A *ᵥ
          (A *ᵥ u)) =
        dotProduct u u) := by
  refine ⟨?_, ?_, ?_⟩
  · intro d J
    have hsym : (J + Jᵀ)ᵀ = J + Jᵀ := by
      rw [Matrix.transpose_add, Matrix.transpose_transpose, add_comm]
    have htrans : dotProduct d (Jᵀ *ᵥ d) = dotProduct d (J *ᵥ d) := by
      simp only [dotProduct, Matrix.mulVec, Matrix.transpose_apply, Finset.mul_sum]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
    have hlin : dotProduct d ((J + Jᵀ) *ᵥ d) + 2 * dotProduct d (-(J *ᵥ d)) = 0 := by
      rw [Matrix.add_mulVec, dotProduct_add, htrans, dotProduct_neg]
      ring
    have hpoly :
        (fun t : ℝ => dotProduct (d - t • (J *ᵥ d))
          (((1 : Matrix (Fin 4) (Fin 4) ℝ) + t • (J + Jᵀ)) *ᵥ (d - t • (J *ᵥ d)))) =
        fun t : ℝ =>
          dotProduct d d +
          t ^ 2 * (dotProduct (J *ᵥ d) (J *ᵥ d) -
            dotProduct (J *ᵥ d) ((J + Jᵀ) *ᵥ d) -
            dotProduct d ((J + Jᵀ) *ᵥ (J *ᵥ d))) +
          t ^ 3 * dotProduct (J *ᵥ d) ((J + Jᵀ) *ᵥ (J *ᵥ d)) := by
      funext t
      simp only [Matrix.add_mulVec, Matrix.one_mulVec, Matrix.smul_mulVec,
        Matrix.mulVec_sub, Matrix.mulVec_smul,
        dotProduct_add, dotProduct_sub, sub_dotProduct,
        smul_dotProduct, dotProduct_smul, smul_eq_mul]
      have hcomm : dotProduct (J *ᵥ d) d = dotProduct d (J *ᵥ d) := dotProduct_comm _ _
      rw [hcomm, htrans]
      ring
    have hd : HasDerivAt
        (fun t : ℝ =>
          dotProduct d d +
          t ^ 2 * (dotProduct (J *ᵥ d) (J *ᵥ d) -
            dotProduct (J *ᵥ d) ((J + Jᵀ) *ᵥ d) -
            dotProduct d ((J + Jᵀ) *ᵥ (J *ᵥ d))) +
          t ^ 3 * dotProduct (J *ᵥ d) ((J + Jᵀ) *ᵥ (J *ᵥ d)))
        0 0 := by
      have h0 := hasDerivAt_const (0 : ℝ) (dotProduct d d)
      have h2 := (hasDerivAt_pow 2 (0 : ℝ)).mul_const
        (dotProduct (J *ᵥ d) (J *ᵥ d) - dotProduct (J *ᵥ d) ((J + Jᵀ) *ᵥ d) -
          dotProduct d ((J + Jᵀ) *ᵥ (J *ᵥ d)))
      have h3 := (hasDerivAt_pow 3 (0 : ℝ)).mul_const
        (dotProduct (J *ᵥ d) ((J + Jᵀ) *ᵥ (J *ᵥ d)))
      convert (h0.add h2).add h3 using 1
      ring
    rw [hpoly]
    exact ⟨hsym, hlin, hd⟩
  · intro q ξ d
    have hsym : (diffeoMetric4 q ξ)ᵀ = diffeoMetric4 q ξ := by
      ext μ ν; simp [diffeoMetric4]; ring
    have hreal : dotProduct d (diffeoMetric4 q ξ *ᵥ d) + 2 * dotProduct d (-(dot4 q d) • ξ) = 0 := by
      simp only [dotProduct, Matrix.mulVec, diffeoMetric4, Matrix.of_apply, Pi.smul_apply,
        smul_eq_mul, dot4, Fin.sum_univ_four]
      ring
    have hcplx : dotProduct (fun μ => (d μ : ℂ))
        ((Matrix.of fun μ ν => Complex.I * (diffeoMetric4 q ξ μ ν : ℂ)) *ᵥ (fun μ => (d μ : ℂ))) +
        2 * dotProduct (fun μ => (d μ : ℂ))
          (fun μ => -(Complex.I * (dot4 q d : ℂ)) * (ξ μ : ℂ)) = 0 := by
      simp only [dotProduct, Matrix.mulVec, diffeoMetric4, Matrix.of_apply, dot4,
        Fin.sum_univ_four]
      push_cast
      ring
    exact ⟨hsym, hreal, hcplx⟩
  · intro A hA u
    exact (Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.symanzik_curved_metric_ok4_cancellation_and_elastic_diffeo_ward.2.1
      A hA).2.2.1 u

/-- Acoustic Schur complement `S = A - B * C⁻¹ * Bᵀ` eliminating internal vertex shifts `u`. -/
def schurComplement {ι κ : Type*} [Fintype ι] [DecidableEq ι] [Fintype κ] [DecidableEq κ]
    (A : Matrix ι ι ℝ) (B : Matrix ι κ ℝ) (C : Matrix κ κ ℝ) : Matrix ι ι ℝ :=
  A - B * C⁻¹ * Bᵀ

/-- **General Acoustic Schur-Complement Diffeomorphism Ward Theorem:**
for ANY finite index types `ι, κ` and block system `[[A, B], [Bᵀ, C]]` with invertible `C`
(`IsUnit C.det`):
1. If `Aᵀ = A` and `Cᵀ = C`, then `(schurComplement A B C)ᵀ = schurComplement A B C`;
2. **Exact Kernel / Diffeomorphism Annihilation:** for ANY pure-diffeomorphism pair `(h, u)` in the
   joint kernel (`A h + B u = 0` and `Bᵀ h + C u = 0`), `u = -(C⁻¹ Bᵀ h)`, **`S h = 0`**, and
   **`hᵀ S h = 0`** identically;
3. **Exact Completion-of-Squares Variational Minimization:** if `Cᵀ = C`, then for ALL `(h, v)`,
   `hᵀ A h + 2 hᵀ B v + vᵀ C v = hᵀ S h + (v + C⁻¹ Bᵀ h)ᵀ C (v + C⁻¹ Bᵀ h)`, so whenever `C` is
   positive semidefinite, `hᵀ S h` is the exact global minimum over all internal shifts `v`. -/
theorem schur_complement_diffeomorphism_ward
    {ι κ : Type*} [Fintype ι] [DecidableEq ι] [Fintype κ] [DecidableEq κ]
    (A : Matrix ι ι ℝ) (B : Matrix ι κ ℝ) (C : Matrix κ κ ℝ) (hC : IsUnit C.det) :
    (Aᵀ = A → Cᵀ = C → (schurComplement A B C)ᵀ = schurComplement A B C) ∧
    (∀ (h : ι → ℝ) (u : κ → ℝ),
      A *ᵥ h + B *ᵥ u = 0 → Bᵀ *ᵥ h + C *ᵥ u = 0 →
      u = -(C⁻¹ *ᵥ (Bᵀ *ᵥ h)) ∧
      schurComplement A B C *ᵥ h = 0 ∧
      dotProduct h (schurComplement A B C *ᵥ h) = 0) ∧
    (Cᵀ = C → ∀ (h : ι → ℝ) (v : κ → ℝ),
      dotProduct h (A *ᵥ h) + 2 * dotProduct h (B *ᵥ v) + dotProduct v (C *ᵥ v) =
        dotProduct h (schurComplement A B C *ᵥ h) +
        dotProduct (v + C⁻¹ *ᵥ (Bᵀ *ᵥ h)) (C *ᵥ (v + C⁻¹ *ᵥ (Bᵀ *ᵥ h)))) ∧
    (Cᵀ = C → (∀ w : κ → ℝ, 0 ≤ dotProduct w (C *ᵥ w)) → ∀ (h : ι → ℝ) (v : κ → ℝ),
      dotProduct h (schurComplement A B C *ᵥ h) ≤
        dotProduct h (A *ᵥ h) + 2 * dotProduct h (B *ᵥ v) + dotProduct v (C *ᵥ v)) := by
  have hCinvL : C⁻¹ * C = 1 := Matrix.nonsing_inv_mul C hC
  have hCinvR : C * C⁻¹ = 1 := Matrix.mul_nonsing_inv C hC
  have hCinvT : Cᵀ = C → (C⁻¹)ᵀ = C⁻¹ := by
    intro hCT
    have h1 : C * (C⁻¹)ᵀ = 1 := by
      have h := congrArg Matrix.transpose hCinvL
      rw [Matrix.transpose_mul, hCT, Matrix.transpose_one] at h
      exact h
    calc (C⁻¹)ᵀ = 1 * (C⁻¹)ᵀ := (Matrix.one_mul _).symm
      _ = (C⁻¹ * C) * (C⁻¹)ᵀ := by rw [hCinvL]
      _ = C⁻¹ * (C * (C⁻¹)ᵀ) := Matrix.mul_assoc _ _ _
      _ = C⁻¹ := by rw [h1, Matrix.mul_one]
  have hsym : Aᵀ = A → Cᵀ = C → (schurComplement A B C)ᵀ = schurComplement A B C := by
    intro hAT hCT
    unfold schurComplement
    rw [Matrix.transpose_sub, hAT, Matrix.transpose_mul, Matrix.transpose_mul,
      Matrix.transpose_transpose, hCinvT hCT, Matrix.mul_assoc]
  have hker : ∀ (h : ι → ℝ) (u : κ → ℝ),
      A *ᵥ h + B *ᵥ u = 0 → Bᵀ *ᵥ h + C *ᵥ u = 0 →
      u = -(C⁻¹ *ᵥ (Bᵀ *ᵥ h)) ∧
      schurComplement A B C *ᵥ h = 0 ∧
      dotProduct h (schurComplement A B C *ᵥ h) = 0 := by
    intro h u h1 h2
    have hCu : C *ᵥ u = -(Bᵀ *ᵥ h) := eq_neg_of_add_eq_zero_right h2
    have hu : u = -(C⁻¹ *ᵥ (Bᵀ *ᵥ h)) := by
      calc u = (1 : Matrix κ κ ℝ) *ᵥ u := (Matrix.one_mulVec u).symm
        _ = (C⁻¹ * C) *ᵥ u := by rw [hCinvL]
        _ = C⁻¹ *ᵥ (C *ᵥ u) := (Matrix.mulVec_mulVec u C⁻¹ C).symm
        _ = -(C⁻¹ *ᵥ (Bᵀ *ᵥ h)) := by rw [hCu, Matrix.mulVec_neg]
    have hSh : schurComplement A B C *ᵥ h = 0 := by
      unfold schurComplement
      rw [Matrix.sub_mulVec, Matrix.mul_assoc, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec]
      have hBu : -(B *ᵥ (C⁻¹ *ᵥ (Bᵀ *ᵥ h))) = B *ᵥ u := by
        rw [hu, Matrix.mulVec_neg]
      rw [sub_eq_add_neg, hBu]
      exact h1
    exact ⟨hu, hSh, by rw [hSh, dotProduct_zero]⟩
  have hcomp : Cᵀ = C → ∀ (h : ι → ℝ) (v : κ → ℝ),
      dotProduct h (A *ᵥ h) + 2 * dotProduct h (B *ᵥ v) + dotProduct v (C *ᵥ v) =
        dotProduct h (schurComplement A B C *ᵥ h) +
        dotProduct (v + C⁻¹ *ᵥ (Bᵀ *ᵥ h)) (C *ᵥ (v + C⁻¹ *ᵥ (Bᵀ *ᵥ h))) := by
    intro hCT h v
    set u₀ : κ → ℝ := C⁻¹ *ᵥ (Bᵀ *ᵥ h)
    have hCu₀ : C *ᵥ u₀ = Bᵀ *ᵥ h := by
      simp only [u₀]
      rw [Matrix.mulVec_mulVec (Bᵀ *ᵥ h) C C⁻¹, hCinvR, Matrix.one_mulVec]
    have hcross1 : dotProduct v (Bᵀ *ᵥ h) = dotProduct h (B *ᵥ v) := by
      simp only [dotProduct, Matrix.mulVec, Matrix.transpose_apply, Finset.mul_sum]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
    have hcross2 : dotProduct u₀ (C *ᵥ v) = dotProduct v (C *ᵥ u₀) := by
      simp only [dotProduct, Matrix.mulVec, Finset.mul_sum]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      have hij : C j i = C i j := by simpa [Matrix.transpose_apply] using congrFun (congrFun hCT i) j
      rw [hij]; ring
    have hschur_quad : dotProduct h (schurComplement A B C *ᵥ h) =
        dotProduct h (A *ᵥ h) - dotProduct u₀ (Bᵀ *ᵥ h) := by
      unfold schurComplement
      rw [Matrix.sub_mulVec, dotProduct_sub]
      congr 1
      have hB : dotProduct h ((B * C⁻¹ * Bᵀ) *ᵥ h) = dotProduct h (B *ᵥ u₀) := by
        simp only [u₀, Matrix.mul_assoc, Matrix.mulVec_mulVec]
      rw [hB]
      simp only [dotProduct, Matrix.mulVec, Matrix.transpose_apply, Finset.mul_sum]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => by ring
    rw [Matrix.mulVec_add, dotProduct_add, add_dotProduct, add_dotProduct,
      hcross2, hCu₀, hcross1, hschur_quad]
    ring
  refine ⟨hsym, hker, hcomp, fun hCT hPSD h v => ?_⟩
  rw [hcomp hCT h v]
  linarith [hPSD (v + C⁻¹ *ᵥ (Bᵀ *ᵥ h))]

/-- Volume-preserving pure `+` shear strain `h₊(ε) = diag(ε, -ε, 0)` on `ℝ³`. -/
def shearPlus3 (ε : ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  !![ε, 0, 0; 0, -ε, 0; 0, 0, 0]

/-- Volume-preserving pure `×` shear strain `h_×(ε)` on `ℝ³`. -/
def shearCross3 (ε : ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  !![0, ε, 0; ε, 0, 0; 0, 0, 0]

/-- Volume-preserving finite pure `+` shear diffeomorphism `A(s) = diag(e^{s ε}, e^{-s ε}, 1)` on `ℝ³`. -/
def shearPlusExp3 (ε s : ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  Matrix.diagonal ![Real.exp (s * ε), Real.exp (-(s * ε)), 1]

lemma shearPlusExp3_det (ε s : ℝ) :
    (shearPlusExp3 ε s).det = 1 ∧ IsUnit (shearPlusExp3 ε s).det := by
  have hdet : (shearPlusExp3 ε s).det = 1 := by
    unfold shearPlusExp3
    rw [Matrix.det_diagonal, Fin.prod_univ_three]
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons,
      Matrix.tail_cons, mul_one, ← Real.exp_add, add_neg_cancel, Real.exp_zero]
  exact ⟨hdet, by rw [hdet]; exact isUnit_one⟩

/-- 11-site `4-NN + 6-NNN` diamond star bond-strain phase profile on `Fin ((4 + 6) + 1)` under
fixed equilibrium topology for metric strain `h : M₃(ℝ)` and internal sublattice shift `u ∈ ℝ³`. -/
def diamondStarStrainPhase (h : Matrix (Fin 3) (Fin 3) ℝ) (u : Fin 3 → ℝ) (t : ℝ) :
    Fin ((4 + 6) + 1) → ℝ :=
  Fin.cases 0
    (Fin.addCases (m := 4) (n := 6)
      (fun a : Fin 4 =>
        t * (dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a)
              (h *ᵥ Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a) +
            2 * dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a) u))
      (fun m : Fin 6 =>
        t * dotProduct (Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m)
              (h *ᵥ Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m)))

/-- Living-remeshing proper-length-mismatch phase profile on the 11-site `4-NN + 6-NNN` diamond star
under the finite volume-preserving pure `+` shear `A(s) = diag(e^{s ε}, e^{-s ε}, 1)` and induced
flat metric `g(s) = Mod37.elasticMetric (A s)`: each of the 10 bonds records its exact proper
squared-length mismatch `(A(s) d)ᵀ g(s) (A(s) d) - dᵀ d`. -/
def diamondStarRemeshedPhase (ε s : ℝ) : Fin ((4 + 6) + 1) → ℝ :=
  let A := shearPlusExp3 ε s
  let g := Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.elasticMetric A
  Fin.cases 0
    (Fin.addCases (m := 4) (n := 6)
      (fun a : Fin 4 =>
        let d := Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a
        dotProduct (A *ᵥ d) (g *ᵥ (A *ᵥ d)) - dotProduct d d)
      (fun m : Fin 6 =>
        let d := Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m
        dotProduct (A *ᵥ d) (g *ᵥ (A *ᵥ d)) - dotProduct d d))

lemma diamondStarRemeshedPhase_eq_zero (ε s : ℝ) :
    diamondStarRemeshedPhase ε s = fun _ => 0 := by
  have hunit := (shearPlusExp3_det ε s).2
  funext i
  refine Fin.cases ?_ (fun j => ?_) i
  · simp [diamondStarRemeshedPhase]
  · refine Fin.addCases (fun a => ?_) (fun m => ?_) j
    · simp only [diamondStarRemeshedPhase, Fin.cases_succ, Fin.addCases_left]
      rw [geodesic_proper_length_diffeomorphism_invariance.2.2 (shearPlusExp3 ε s) hunit, sub_self]
    · simp only [diamondStarRemeshedPhase, Fin.cases_succ, Fin.addCases_right]
      rw [geodesic_proper_length_diffeomorphism_invariance.2.2 (shearPlusExp3 ε s) hunit, sub_self]

/-- Helper: exact `Spine.energy` evaluation on `starBondCoupling`. -/
private lemma energy_starBondCoupling_local {z : ℕ} (w : Fin z → NNReal) (φ : Fin (z + 1) → ℝ) :
    energy (starBondCoupling w) (unitState φ) =
      - ∑ a : Fin z, (w a : ℝ) * Real.cos (φ a.succ - φ 0) := by
  unfold energy starBondCoupling unitState Kr
  rw [Fin.sum_univ_succ]
  simp_rw [Fin.sum_univ_succ]
  simp only [Fin.cases_zero, Fin.cases_succ, NNReal.coe_zero, NNReal.coe_one, NNReal.coe_div,
    NNReal.coe_ofNat, zero_mul, zero_add, add_zero, mul_one, Finset.sum_const_zero,
    ← Real.Angle.coe_sub, Real.Angle.cos_coe]
  congr 1
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [show φ 0 - φ a.succ = -(φ a.succ - φ 0) by ring, Real.cos_neg]
  ring

private lemma neg_sum_cos_deriv2 {ι : Type*} [Fintype ι] (w c : ι → ℝ) :
    (∀ t : ℝ, HasDerivAt (fun s : ℝ => - ∑ i : ι, w i * Real.cos (s * c i))
        (∑ i : ι, w i * c i * Real.sin (t * c i)) t) ∧
    HasDerivAt (fun t : ℝ => ∑ i : ι, w i * c i * Real.sin (t * c i))
      (∑ i : ι, w i * c i ^ 2) 0 := by
  constructor
  · intro t
    have hterm : ∀ i : ι, HasDerivAt (fun s : ℝ => w i * Real.cos (s * c i))
        (-(w i * c i * Real.sin (t * c i))) t := by
      intro i
      have h1 := (((hasDerivAt_id t).mul_const (c i)).cos).const_mul (w i)
      convert h1 using 1
      simp only [id_eq]; ring
    have hsum := (HasDerivAt.fun_sum (u := Finset.univ) fun i _ => hterm i).neg
    convert hsum using 1
    rw [Finset.sum_neg_distrib, neg_neg]
  · have hterm : ∀ i : ι, HasDerivAt (fun t : ℝ => w i * c i * Real.sin (t * c i))
        (w i * c i ^ 2) 0 := by
      intro i
      have h1 := (((hasDerivAt_id (0 : ℝ)).mul_const (c i)).sin).const_mul (w i * c i)
      convert h1 using 1
      simp; ring
    exact HasDerivAt.fun_sum (u := Finset.univ) fun i _ => hterm i

/-- Helper: the 6 FCC NNN bond strains `(u_mᵀ h u_m)²` are strictly positive for EVERY nonzero
symmetric `3 × 3` strain `h`, with exact values `64 ε²` for `h₊(ε)` and `128 ε²` for `h_×(ε)`. -/
private lemma fcc_nnn_shear_sum_pos (h : Matrix (Fin 3) (Fin 3) ℝ) (hT : hᵀ = h) :
    (∑ m : Fin 6,
      dotProduct (Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m)
        (h *ᵥ Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m) ^ 2) =
      32 * ((h 1 1 + h 2 2) ^ 2 + (h 0 0 + h 2 2) ^ 2 + (h 0 0 + h 1 1) ^ 2 +
            4 * (h 0 1 ^ 2 + h 0 2 ^ 2 + h 1 2 ^ 2)) ∧
    (h ≠ 0 → 0 < ∑ m : Fin 6,
      dotProduct (Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m)
        (h *ᵥ Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m) ^ 2) := by
  have h10 : h 1 0 = h 0 1 := by simpa [Matrix.transpose_apply] using congrFun (congrFun hT 0) 1
  have h20 : h 2 0 = h 0 2 := by simpa [Matrix.transpose_apply] using congrFun (congrFun hT 0) 2
  have h21 : h 2 1 = h 1 2 := by simpa [Matrix.transpose_apply] using congrFun (congrFun hT 1) 2
  have hsum : (∑ m : Fin 6,
      dotProduct (Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m)
        (h *ᵥ Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m) ^ 2) =
      32 * ((h 1 1 + h 2 2) ^ 2 + (h 0 0 + h 2 2) ^ 2 + (h 0 0 + h 1 1) ^ 2 +
            4 * (h 0 1 ^ 2 + h 0 2 ^ 2 + h 1 2 ^ 2)) := by
    have hfcc : ∀ m : Fin 6,
        dotProduct (Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m)
          (h *ᵥ Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m) =
        match m with
        | 0 => 4 * (h 1 1 + h 2 2 + 2 * h 1 2)
        | 1 => 4 * (h 0 0 + h 2 2 + 2 * h 0 2)
        | 2 => 4 * (h 0 0 + h 1 1 + 2 * h 0 1)
        | 3 => 4 * (h 0 0 + h 1 1 - 2 * h 0 1)
        | 4 => 4 * (h 0 0 + h 2 2 - 2 * h 0 2)
        | 5 => 4 * (h 1 1 + h 2 2 - 2 * h 1 2) := by
      intro m
      fin_cases m <;>
        (simp only [Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec,
          Foundation.Rung2.DiamondEmergentMetric.diamondFccPair, Foundation.Rung2.δ,
          dotProduct, Matrix.mulVec, Fin.sum_univ_three, h10, h20, h21,
          Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
          Matrix.head_cons, Matrix.tail_cons];
         norm_num; ring)
    simp_rw [hfcc]
    rw [Fin.sum_univ_six]
    ring
  refine ⟨hsum, fun hne => ?_⟩
  rw [hsum]
  by_contra hle
  push Not at hle
  have hsq1 : 0 ≤ (h 1 1 + h 2 2) ^ 2 := sq_nonneg _
  have hsq2 : 0 ≤ (h 0 0 + h 2 2) ^ 2 := sq_nonneg _
  have hsq3 : 0 ≤ (h 0 0 + h 1 1) ^ 2 := sq_nonneg _
  have hsq4 : 0 ≤ h 0 1 ^ 2 := sq_nonneg _
  have hsq5 : 0 ≤ h 0 2 ^ 2 := sq_nonneg _
  have hsq6 : 0 ≤ h 1 2 ^ 2 := sq_nonneg _
  have h01 : h 0 1 = 0 := by nlinarith
  have h02 : h 0 2 = 0 := by nlinarith
  have h12 : h 1 2 = 0 := by nlinarith
  have hs12 : h 1 1 + h 2 2 = 0 := by nlinarith
  have hs02 : h 0 0 + h 2 2 = 0 := by nlinarith
  have hs01 : h 0 0 + h 1 1 = 0 := by nlinarith
  have h00 : h 0 0 = 0 := by linarith
  have h11 : h 1 1 = 0 := by linarith
  have h22 : h 2 2 = 0 := by linarith
  apply hne
  ext i j
  fin_cases i <;> fin_cases j <;> simp [h00, h11, h22, h01, h02, h12, h10, h20, h21]

/-- **Part 3 Headline Theorem (Module 47, `.rooted` via `Spine.energy` + `Mod37` + `Mod38` +
`Mod46` Bridge 3):**
1. **(3a) Exact Geodesic Proper-Length Diffeomorphism Invariance:** real Jacobian (`HasDerivAt` `0`),
   complex momentum-space `δd = -i(q · d) ξ`, and finite `Mod37.elasticMetric`;
2. **(3b) General Acoustic Schur-Complement Ward Annihilation:** any pure-diffeomorphism kernel pair
   `(h, u)` satisfies `S h = 0` and `hᵀ S h = 0`, with exact global variational minimization for PSD `C`;
3. **(3c) Fixed-Topology Solid Shear Positivity vs. Living Remeshing Flat-Shear Vanishing on
   `Spine.energy` (`= d = 1 motherEnergy`):**
   on `Mod46` Bridge 3's 11-site `4-NN + 6-NNN` diamond star, ANY fixed-topology symmetric strain
   `h ≠ 0` (in particular volume-preserving pure shears `h₊(ε)` with `≥ 64 J₀ ε²` and `h_×(ε)` with
   `≥ 128 J₀ ε²`) has **strictly positive** quadratic `Spine.energy` second variation even after
   arbitrary internal sublattice relaxation `u ∈ ℝ³`, whereas the genuine finite pure-shear
   remeshing energy `E_remesh(s)` driven by `A(s) = diag(e^{s ε}, e^{-s ε}, 1)` and
   `Mod37.elasticMetric (A s)` across all 10 star bonds has identically vanishing first AND second
   variations (`0`) via `Mod37` proper-length invariance;
4. **(3d) Curved Regge Deficit Positivity & `Mod38` Schläfli-Regge Coordinate Variation:**
   directly instantiates the strictly positive quadratic deficit penalty `∑ e, w e * (ε e t₀)² > 0`
   on `Mod38`'s geometric deficit angles `ε e t₀ = 2π - ∑ τ, inc τ e * θ τ e t₀` alongside
   `Mod38.regge_3d_action_variation_from_vertex_coords`! -/
theorem proper_length_diffeo_schur_ward_and_liquid_crystal_shear_vs_regge :
    -- (3a) Exact geodesic proper-length diffeomorphism invariance
    ((∀ (d : Fin 4 → ℝ) (J : Matrix (Fin 4) (Fin 4) ℝ),
        dotProduct d ((J + Jᵀ) *ᵥ d) + 2 * dotProduct d (-(J *ᵥ d)) = 0 ∧
        HasDerivAt
          (fun t : ℝ => dotProduct (d - t • (J *ᵥ d))
            (((1 : Matrix (Fin 4) (Fin 4) ℝ) + t • (J + Jᵀ)) *ᵥ (d - t • (J *ᵥ d))))
          0 0) ∧
     (∀ (q ξ d : Fin 4 → ℝ),
        dotProduct (fun μ => (d μ : ℂ))
          ((Matrix.of fun μ ν => Complex.I * (diffeoMetric4 q ξ μ ν : ℂ)) *ᵥ (fun μ => (d μ : ℂ))) +
          2 * dotProduct (fun μ => (d μ : ℂ))
            (fun μ => -(Complex.I * (dot4 q d : ℂ)) * (ξ μ : ℂ)) = 0) ∧
     (∀ (A : Matrix (Fin 3) (Fin 3) ℝ), IsUnit A.det → ∀ u : Fin 3 → ℝ,
        dotProduct (A *ᵥ u)
          (Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.elasticMetric A *ᵥ
            (A *ᵥ u)) = dotProduct u u)) ∧
    -- (3b) General acoustic Schur-complement diffeomorphism annihilation
    (∀ {ι κ : Type} [Fintype ι] [DecidableEq ι] [Fintype κ] [DecidableEq κ]
        (A : Matrix ι ι ℝ) (B : Matrix ι κ ℝ) (C : Matrix κ κ ℝ), IsUnit C.det →
        (∀ (h : ι → ℝ) (u : κ → ℝ),
          A *ᵥ h + B *ᵥ u = 0 → Bᵀ *ᵥ h + C *ᵥ u = 0 →
          schurComplement A B C *ᵥ h = 0 ∧ dotProduct h (schurComplement A B C *ᵥ h) = 0) ∧
        (Cᵀ = C → (∀ w : κ → ℝ, 0 ≤ dotProduct w (C *ᵥ w)) → ∀ (h : ι → ℝ) (v : κ → ℝ),
          dotProduct h (schurComplement A B C *ᵥ h) ≤
            dotProduct h (A *ᵥ h) + 2 * dotProduct h (B *ᵥ v) + dotProduct v (C *ᵥ v))) ∧
    -- (3c) Fixed-topology solid shear positivity vs. living remeshing zero mode on Spine.energy (= motherEnergy)
    (∀ (K_nn J₀ : NNReal) (h : Matrix (Fin 3) (Fin 3) ℝ) (u : Fin 3 → ℝ),
      let K_star := diamondNNNNNCoupling K_nn (fun _ => J₀);
      let E : ℝ → ℝ := fun t => energy K_star (unitState (diamondStarStrainPhase h u t));
      let Q_fixed : ℝ :=
        ((K_nn : ℝ) / 2) * ∑ a : Fin 4,
          (dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a)
            (h *ᵥ Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a) +
           2 * dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a) u) ^ 2 +
        (J₀ : ℝ) * ∑ m : Fin 6,
          dotProduct (Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m)
            (h *ᵥ Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m) ^ 2;
      (∀ t : ℝ, E t = motherEnergy (Kr K_star)
        (Foundation.Rung0.MotherSpine.u1Connection (fun _ _ => 0))
        (fun i => Foundation.Rung0.MotherSpine.u1Matrix
          (unitState (diamondStarStrainPhase h u t) i))) ∧
      (∃ E' : ℝ → ℝ, (∀ t : ℝ, HasDerivAt E (E' t) t) ∧ HasDerivAt E' Q_fixed 0) ∧
      (hᵀ = h → h ≠ 0 → 0 < (J₀ : ℝ) → 0 < Q_fixed)) ∧
    -- Explicit volume-preserving pure shear moduli (64 J₀ ε² for h₊, 128 J₀ ε² for h_×) vs
    -- genuine finite-shear proper-length remeshing energy E_remesh(s) with zero 1st & 2nd variations
    (∀ (K_nn J₀ : NNReal) (ε : ℝ) (u : Fin 3 → ℝ),
      let K_star := diamondNNNNNCoupling K_nn (fun _ => J₀);
      let E_remesh : ℝ → ℝ := fun s => energy K_star (unitState (diamondStarRemeshedPhase ε s));
      (shearPlus3 ε)ᵀ = shearPlus3 ε ∧ (shearPlus3 ε).trace = 0 ∧
      (shearCross3 ε)ᵀ = shearCross3 ε ∧ (shearCross3 ε).trace = 0 ∧
      64 * (J₀ : ℝ) * ε ^ 2 ≤
        ((K_nn : ℝ) / 2) * ∑ a : Fin 4,
          (dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a)
            (shearPlus3 ε *ᵥ Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a) +
           2 * dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a) u) ^ 2 +
        (J₀ : ℝ) * ∑ m : Fin 6,
          dotProduct (Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m)
            (shearPlus3 ε *ᵥ Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m) ^ 2 ∧
      128 * (J₀ : ℝ) * ε ^ 2 ≤
        ((K_nn : ℝ) / 2) * ∑ a : Fin 4,
          (dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a)
            (shearCross3 ε *ᵥ Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a) +
           2 * dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a) u) ^ 2 +
        (J₀ : ℝ) * ∑ m : Fin 6,
          dotProduct (Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m)
            (shearCross3 ε *ᵥ Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m) ^ 2 ∧
      (∀ s : ℝ, (shearPlusExp3 ε s).det = 1 ∧ IsUnit (shearPlusExp3 ε s).det) ∧
      (∃ E_rem' : ℝ → ℝ, (∀ t : ℝ, HasDerivAt E_remesh (E_rem' t) t) ∧
        (∀ t : ℝ, E_rem' t = 0) ∧ HasDerivAt E_rem' 0 0)) ∧
    -- (3d) Mod38 Schläfli-Regge coordinate variation & strictly positive quadratic deficit penalty
    --      instantiated directly on Mod38's geometric deficit angle ε e t₀ = 2π - ∑ τ, inc τ e * θ τ e t₀
    (∀ {V E T : Type} [Fintype E] [Fintype T] [DecidableEq E]
        (pos : V → ℝ → Fin 3 → ℝ) (pos' : V → Fin 3 → ℝ) (t₀ : ℝ),
        (∀ a μ, HasDerivAt (fun t => pos a t μ) (pos' a μ) t₀) →
        ∀ (edgeVerts : E → V × V),
        (∀ e : E, 0 < Foundation.Rung2.SakharovLogDetReggeSchlafliAndLorentzCover.norm3
          (pos (edgeVerts e).2 t₀ - pos (edgeVerts e).1 t₀)) →
        ∀ (tetVerts : T → Fin 4 → V),
        (∀ τ : T, 0 < Foundation.Rung2.SakharovLogDetReggeSchlafliAndLorentzCover.tetSignedVol6
          (fun i => pos (tetVerts τ i) t₀)) →
        ∀ (tetEdgeOf : T → Fin 6 ↪ E),
        (∀ (τ : T) (k : Fin 6),
          Foundation.Rung2.SakharovLogDetReggeSchlafliAndLorentzCover.norm3
            (pos (edgeVerts (tetEdgeOf τ k)).2 t₀ - pos (edgeVerts (tetEdgeOf τ k)).1 t₀) =
          Foundation.Rung2.SakharovLogDetReggeSchlafliAndLorentzCover.tetEdgeLen
            (fun i => pos (tetVerts τ i) t₀)
            (Foundation.Rung2.SakharovLogDetReggeSchlafliAndLorentzCover.tetPair k).1
            (Foundation.Rung2.SakharovLogDetReggeSchlafliAndLorentzCover.tetPair k).2) →
        let ℓ := fun e t => Foundation.Rung2.SakharovLogDetReggeSchlafliAndLorentzCover.norm3
          (pos (edgeVerts e).2 t - pos (edgeVerts e).1 t)
        let ℓ' := fun e => deriv (ℓ e) t₀
        let inc := fun τ e => if ∃ k : Fin 6, tetEdgeOf τ k = e then (1 : ℝ) else 0
        let θ := fun τ e t => ∑ k : Fin 6,
          if tetEdgeOf τ k = e then
            Foundation.Rung2.SakharovLogDetReggeSchlafliAndLorentzCover.tetDihedral
              (fun i => pos (tetVerts τ i) t)
              (Foundation.Rung2.SakharovLogDetReggeSchlafliAndLorentzCover.tetPair k).1
              (Foundation.Rung2.SakharovLogDetReggeSchlafliAndLorentzCover.tetPair k).2
          else 0
        let ε := fun e t => 2 * Real.pi - ∑ τ : T, inc τ e * θ τ e t
        HasDerivAt (fun t : ℝ => ∑ e : E, ℓ e t * ε e t) (∑ e : E, ℓ' e * ε e t₀) t₀ ∧
        (∀ w : E → ℝ, (∀ e, 0 < w e) →
          ((∀ e, ε e t₀ = 0) → (∑ e : E, w e * ε e t₀ ^ 2) = 0) ∧
          ((∃ e₀ : E, ε e₀ t₀ ≠ 0) → 0 < ∑ e : E, w e * ε e t₀ ^ 2))) := by
  refine ⟨⟨fun d J => ⟨(geodesic_proper_length_diffeomorphism_invariance.1 d J).2.1,
        (geodesic_proper_length_diffeomorphism_invariance.1 d J).2.2⟩,
      fun q ξ d => (geodesic_proper_length_diffeomorphism_invariance.2.1 q ξ d).2.2,
      geodesic_proper_length_diffeomorphism_invariance.2.2⟩,
    fun A B C hC =>
      ⟨fun h u h1 h2 =>
          ⟨((schur_complement_diffeomorphism_ward A B C hC).2.1 h u h1 h2).2.1,
           ((schur_complement_diffeomorphism_ward A B C hC).2.1 h u h1 h2).2.2⟩,
       (schur_complement_diffeomorphism_ward A B C hC).2.2.2⟩,
    ?_, ?_, ?_⟩
  · intro K_nn J₀ h u
    dsimp only
    let w10 : Fin (4 + 6) → ℝ :=
      Fin.addCases (fun _ : Fin 4 => (K_nn : ℝ) / 2) (fun _ : Fin 6 => (J₀ : ℝ))
    let c10 : Fin (4 + 6) → ℝ :=
      Fin.addCases
        (fun a : Fin 4 =>
          dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a)
            (h *ᵥ Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a) +
          2 * dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a) u)
        (fun m : Fin 6 =>
          dotProduct (Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m)
            (h *ᵥ Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m))
    have hE_eq : (fun t : ℝ => energy (diamondNNNNNCoupling K_nn (fun _ => J₀))
          (unitState (diamondStarStrainPhase h u t))) =
        fun t : ℝ => - ∑ i : Fin (4 + 6), w10 i * Real.cos (t * c10 i) := by
      funext t
      unfold diamondNNNNNCoupling
      rw [energy_starBondCoupling_local]
      congr 1
      refine Finset.sum_congr rfl fun i _ => ?_
      refine Fin.addCases (fun a => ?_) (fun m => ?_) i <;>
        simp [w10, c10, diamondStarStrainPhase]
    have hd := neg_sum_cos_deriv2 w10 c10
    have hQ : (∑ i : Fin (4 + 6), w10 i * c10 i ^ 2) =
        ((K_nn : ℝ) / 2) * ∑ a : Fin 4,
          (dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a)
            (h *ᵥ Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a) +
           2 * dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a) u) ^ 2 +
        (J₀ : ℝ) * ∑ m : Fin 6,
          dotProduct (Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m)
            (h *ᵥ Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m) ^ 2 := by
      rw [Fin.sum_univ_add]
      simp only [w10, c10, Fin.addCases_left, Fin.addCases_right, Finset.mul_sum]
    refine ⟨fun t => (Foundation.Rung0.MotherSpine.motherEnergy_u1_zero_eq_spine _ _).symm,
      ⟨fun t => ∑ i : Fin (4 + 6), w10 i * c10 i * Real.sin (t * c10 i),
        fun t => by rw [hE_eq]; exact hd.1 t,
        by rw [← hQ]; exact hd.2⟩,
      fun hT hne hJpos => ?_⟩
    have hnn_nonneg : 0 ≤ ((K_nn : ℝ) / 2) * ∑ a : Fin 4,
        (dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a)
          (h *ᵥ Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a) +
         2 * dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a) u) ^ 2 :=
      mul_nonneg (div_nonneg K_nn.2 (by norm_num))
        (Finset.sum_nonneg fun a _ => sq_nonneg _)
    have hnnn_pos : 0 < (J₀ : ℝ) * ∑ m : Fin 6,
        dotProduct (Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m)
          (h *ᵥ Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m) ^ 2 :=
      mul_pos hJpos ((fcc_nnn_shear_sum_pos h hT).2 hne)
    linarith
  · intro K_nn J₀ ε u
    dsimp only
    have hpT : (shearPlus3 ε)ᵀ = shearPlus3 ε := by
      ext i j; fin_cases i <;> fin_cases j <;> simp [shearPlus3]
    have hpTr : (shearPlus3 ε).trace = 0 := by
      simp [shearPlus3, Matrix.trace, Matrix.diag, Fin.sum_univ_three]
    have hcT : (shearCross3 ε)ᵀ = shearCross3 ε := by
      ext i j; fin_cases i <;> fin_cases j <;> simp [shearCross3]
    have hcTr : (shearCross3 ε).trace = 0 := by
      simp [shearCross3, Matrix.trace, Matrix.diag, Fin.sum_univ_three]
    have hpNNN : (∑ m : Fin 6,
        dotProduct (Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m)
          (shearPlus3 ε *ᵥ Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m) ^ 2) =
        64 * ε ^ 2 := by
      rw [(fcc_nnn_shear_sum_pos (shearPlus3 ε) hpT).1]
      simp [shearPlus3]; ring
    have hcNNN : (∑ m : Fin 6,
        dotProduct (Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m)
          (shearCross3 ε *ᵥ Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m) ^ 2) =
        128 * ε ^ 2 := by
      rw [(fcc_nnn_shear_sum_pos (shearCross3 ε) hcT).1]
      simp [shearCross3]; ring
    have hnn_nonneg_p : 0 ≤ ((K_nn : ℝ) / 2) * ∑ a : Fin 4,
        (dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a)
          (shearPlus3 ε *ᵥ Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a) +
         2 * dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a) u) ^ 2 :=
      mul_nonneg (div_nonneg K_nn.2 (by norm_num)) (Finset.sum_nonneg fun a _ => sq_nonneg _)
    have hnn_nonneg_c : 0 ≤ ((K_nn : ℝ) / 2) * ∑ a : Fin 4,
        (dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a)
          (shearCross3 ε *ᵥ Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a) +
         2 * dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a) u) ^ 2 :=
      mul_nonneg (div_nonneg K_nn.2 (by norm_num)) (Finset.sum_nonneg fun a _ => sq_nonneg _)
    have hrem_eq : (fun s : ℝ =>
          energy (diamondNNNNNCoupling K_nn (fun _ => J₀)) (unitState (diamondStarRemeshedPhase ε s))) =
        fun _ : ℝ =>
          energy (diamondNNNNNCoupling K_nn (fun _ => J₀)) (unitState (fun _ => 0)) := by
      funext s
      rw [diamondStarRemeshedPhase_eq_zero ε s]
    refine ⟨hpT, hpTr, hcT, hcTr, ?_, ?_, fun s => shearPlusExp3_det ε s,
      ⟨fun _ => 0, fun t => by rw [hrem_eq]; exact hasDerivAt_const t _,
        fun _ => rfl, hasDerivAt_const 0 0⟩⟩
    · rw [hpNNN]; linarith
    · rw [hcNNN]; linarith
  · intro V E T _ _ _ pos pos' t₀ hpos edgeVerts hEdgePos tetVerts hTetVol tetEdgeOf hEdgeCompat
    dsimp only
    refine ⟨Foundation.Rung2.SakharovLogDetReggeSchlafliAndLorentzCover.regge_3d_action_variation_from_vertex_coords
        pos pos' t₀ hpos edgeVerts hEdgePos tetVerts hTetVol tetEdgeOf hEdgeCompat, ?_⟩
    intro w hw
    refine ⟨fun hflat => Finset.sum_eq_zero fun e _ => by rw [hflat e]; ring, ?_⟩
    rintro ⟨e₀, he₀⟩
    exact Finset.sum_pos' (fun e _ => mul_nonneg (hw e).le (sq_nonneg _))
      ⟨e₀, Finset.mem_univ e₀, mul_pos (hw e₀) (sq_pos_of_ne_zero he₀)⟩

end ProperLengthSchurAndLiquidCrystalShear

/-! ## Part 4 — Guardrail #3 Conformal Coherence Breathing (`∂ ln α / ∂ K ≡ 0` While
`M_Pl²(K) = F_Bessel(K) = capital (R₀(K)) K` Breathes Strictly Monotonically Across the
Universal Ordered Regime `K > 0` & Supercritical `CLR` Equilibria `r > 4`!)
(`root := .rooted` via `Spine.clr` + `Spine.energy` + `Capital` + `Mod34` + `Mod46` Bridge 5) -/

section Guardrail3ConformalBreathing

/-- Bessel coherence stiffness function `F_Bessel(K) := -Mod34.clrBondEnergy K = K R₀(K) =
Foundation.Rung0.capital (R₀(K)) K` governing the running Planck mass squared `M_Pl²(K) = F_Bessel(K)`. -/
def F_Bessel (K : ℝ) : ℝ :=
  -Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.clrBondEnergy K

lemma F_Bessel_eq (K : ℝ) : F_Bessel K = K * Foundation.Bessel.R0 K := by
  unfold F_Bessel Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.clrBondEnergy
  ring

lemma F_Bessel_eq_capital (K : ℝ) :
    F_Bessel K = Foundation.Rung0.capital (Foundation.Bessel.R0 K) K := by
  rw [F_Bessel_eq, Foundation.Rung0.capital, mul_comm]

/-- Non-conformal radion-drift inverse fine-structure coupling `1/α(K) = c_EM * N₀ * (F(K) / F_*)`. -/
def invAlphaRadion (c_EM N₀ F_star : ℝ) (F : ℝ → ℝ) (K : ℝ) : ℝ :=
  c_EM * (N₀ * (F K / F_star))

/-- Non-conformal radion-drift fine-structure coupling `α(K) = (invAlphaRadion ... K)⁻¹`. -/
def alphaRadion (c_EM N₀ F_star : ℝ) (F : ℝ → ℝ) (K : ℝ) : ℝ :=
  (invAlphaRadion c_EM N₀ F_star F K)⁻¹

/-- **Exact Conformal Scale-Invariance of Relative `log det`:**
for ANY finite-dimensional real positive-det OR complex invertible operators `D_U, D_1` and ANY
scale `Λ > 0`, the relative effective action cancels `Λ` identically. -/
theorem conformal_log_det_relative_invariance
    {ι : Type*} [Fintype ι] [DecidableEq ι] :
    (∀ (D_U D_1 : Matrix ι ι ℝ) (Λ : ℝ), 0 < D_U.det → 0 < D_1.det → 0 < Λ →
      Real.log (Λ • D_U).det - Real.log (Λ • D_1).det =
        Real.log D_U.det - Real.log D_1.det) ∧
    (∀ (D_U D_1 : Matrix ι ι ℂ) (Λ : ℝ), D_U.det ≠ 0 → D_1.det ≠ 0 → 0 < Λ →
      Real.log ‖((Λ : ℂ) • D_U).det‖ - Real.log ‖((Λ : ℂ) • D_1).det‖ =
        Real.log ‖D_U.det‖ - Real.log ‖D_1.det‖) := by
  refine ⟨?_, ?_⟩
  · intro D_U D_1 Λ hU h1 hΛ
    rw [Matrix.det_smul, Matrix.det_smul,
      Real.log_mul (pow_pos hΛ _).ne' hU.ne',
      Real.log_mul (pow_pos hΛ _).ne' h1.ne']
    ring
  · intro D_U D_1 Λ hU h1 hΛ
    have hΛC : ‖(Λ : ℂ)‖ = Λ := Complex.norm_of_nonneg hΛ.le
    rw [Matrix.det_smul, Matrix.det_smul, norm_mul, norm_mul, norm_pow, hΛC,
      Real.log_mul (pow_pos hΛ _).ne' (norm_ne_zero_iff.mpr hU),
      Real.log_mul (pow_pos hΛ _).ne' (norm_ne_zero_iff.mpr h1)]
    ring

/-- **Zero-Free-Parameter Pure `CLR` Supercritical Ordered-Equilibrium Theorem:**
1. Exact von Mises substrate properties: `R₀(0) = 0`, `HasDerivAt R₀ (1/2) 0`, and `R₀(K) < 1`
   for EVERY `K : ℝ` (hence `0 < R₀(K) < 1` for ALL `K > 0`);
2. For **EVERY** supercritical resource parameter `r > 4` and learning rate `η > 0` (ZERO hardcoded
   constants), there exists a strictly positive ordered `CLR` equilibrium **`K* ∈ (0, r / 2)`**
   such that:
   - `Foundation.Rung0.Spine.clr η (1 / r) 0 K* = 0` (`R₀(K*) = 2 K* / r`),
   - `F_Bessel K* = Foundation.Rung0.capital (R₀(K*)) K* = 2 * K* ^ 2 / r` with `0 < F_Bessel K*`,
   - `0 < deriv F_Bessel K*` (`HasDerivAt F_Bessel (K* * (1 - R₀(K*)²)) K*`), and
   - `0 < R₀(K*) ∧ R₀(K*) < 1`. -/
theorem clr_supercritical_ordered_equilibrium_exists :
    Foundation.Bessel.R0 0 = 0 ∧
    HasDerivAt Foundation.Bessel.R0 (1 / 2) 0 ∧
    (∀ K : ℝ, Foundation.Bessel.R0 K < 1) ∧
    (∀ r η : ℝ, 4 < r → 0 < η →
      ∃ K_star : ℝ,
        0 < K_star ∧ K_star < r / 2 ∧
        clr η (1 / r) 0 K_star = 0 ∧
        Foundation.Bessel.R0 K_star = 2 * K_star / r ∧
        F_Bessel K_star = 2 * K_star ^ 2 / r ∧
        0 < F_Bessel K_star ∧
        0 < deriv F_Bessel K_star ∧
        0 < Foundation.Bessel.R0 K_star ∧ Foundation.Bessel.R0 K_star < 1) := by
  have hI1_zero : Foundation.Bessel.I1 0 = 0 := by
    unfold Foundation.Bessel.I1
    have hint : (∫ θ in (0 : ℝ)..Real.pi, Real.exp ((0 : ℝ) * Real.cos θ) * Real.cos θ) = 0 := by
      simp only [zero_mul, Real.exp_zero, one_mul]
      rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun x _ => Real.hasDerivAt_sin x)
        (Real.continuous_cos.intervalIntegrable _ _), Real.sin_pi, Real.sin_zero, sub_self]
    rw [hint, mul_zero]
  have hR0_zero : Foundation.Bessel.R0 0 = 0 := by
    unfold Foundation.Bessel.R0
    rw [hI1_zero, Foundation.Bessel.I0_zero, zero_div]
  have hI2c_zero : Foundation.Bessel.I2c 0 = 1 / 2 := by
    unfold Foundation.Bessel.I2c
    have hint : (∫ θ in (0 : ℝ)..Real.pi, Real.exp ((0 : ℝ) * Real.cos θ) * Real.cos θ ^ 2) =
        Real.pi / 2 := by
      simp only [zero_mul, Real.exp_zero, one_mul]
      have hd : ∀ θ ∈ Set.uIcc (0 : ℝ) Real.pi,
          HasDerivAt (fun x : ℝ => x / 2 + Real.sin (2 * x) / 4) (Real.cos θ ^ 2) θ := by
        intro θ _
        have h1 : HasDerivAt (fun x : ℝ => x / 2) (1 / 2) θ := by
          simpa using (hasDerivAt_id θ).div_const (2 : ℝ)
        have h2 : HasDerivAt (fun x : ℝ => Real.sin (2 * x) / 4) (Real.cos (2 * θ) / 2) θ := by
          have hs := (((hasDerivAt_id θ).const_mul (2 : ℝ)).sin).div_const (4 : ℝ)
          convert hs using 1
          simp only [id_eq]; ring
        convert h1.add h2 using 1
        rw [Real.cos_two_mul]; ring
      rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hd
        ((by fun_prop : Continuous fun θ : ℝ => Real.cos θ ^ 2).intervalIntegrable _ _)]
      simp [Real.sin_two_mul, Real.sin_pi, Real.sin_zero]
    rw [hint]
    field_simp [Real.pi_ne_zero]
  have hR0_deriv_zero : HasDerivAt Foundation.Bessel.R0 (1 / 2) 0 := by
    have hq := (Foundation.Bessel.hasDerivAt_I1_second_moment 0).div
      (Foundation.Bessel.hasDerivAt_I0 0) (Foundation.Bessel.I0_pos 0).ne'
    convert hq using 1
    rw [hI2c_zero, hI1_zero, Foundation.Bessel.I0_zero]
    norm_num
  have hR0_lt_one : ∀ K : ℝ, Foundation.Bessel.R0 K < 1 := by
    intro K
    have hI0pos : 0 < Foundation.Bessel.I0 K := Foundation.Bessel.I0_pos K
    rw [Foundation.Bessel.R0, div_lt_one hI0pos]
    suffices hdiff : 0 < Foundation.Bessel.I0 K - Foundation.Bessel.I1 K by linarith
    have hc0 : Continuous fun θ : ℝ => Real.exp (K * Real.cos θ) := by fun_prop
    have hc1 : Continuous fun θ : ℝ => Real.exp (K * Real.cos θ) * Real.cos θ := by fun_prop
    have hc_sub : Continuous fun θ : ℝ => Real.exp (K * Real.cos θ) * (1 - Real.cos θ) := by fun_prop
    have hrew : Foundation.Bessel.I0 K - Foundation.Bessel.I1 K =
        (1 / Real.pi) * ∫ θ in (0 : ℝ)..Real.pi, Real.exp (K * Real.cos θ) * (1 - Real.cos θ) := by
      unfold Foundation.Bessel.I0 Foundation.Bessel.I1
      have hcongr : (∫ θ in (0 : ℝ)..Real.pi, Real.exp (K * Real.cos θ) * (1 - Real.cos θ)) =
          ∫ θ in (0 : ℝ)..Real.pi,
            (Real.exp (K * Real.cos θ) - Real.exp (K * Real.cos θ) * Real.cos θ) :=
        intervalIntegral.integral_congr fun θ _ => by ring
      rw [hcongr,
        intervalIntegral.integral_sub (hc0.intervalIntegrable _ _) (hc1.intervalIntegrable _ _)]
      ring
    rw [hrew]
    refine mul_pos (by positivity) ?_
    refine intervalIntegral.intervalIntegral_pos_of_pos_on
      (hc_sub.intervalIntegrable _ _) (fun θ hθ => ?_) Real.pi_pos
    have hcos_lt : Real.cos θ < 1 := by
      have h := Real.strictAntiOn_cos ⟨le_refl 0, Real.pi_pos.le⟩ ⟨hθ.1.le, hθ.2.le⟩ hθ.1
      simpa only [Real.cos_zero] using h
    exact mul_pos (Real.exp_pos _) (sub_pos.mpr hcos_lt)
  refine ⟨hR0_zero, hR0_deriv_zero, hR0_lt_one, ?_⟩
  intro r η hr hη
  have hrpos : 0 < r := by linarith
  have hrne : r ≠ 0 := hrpos.ne'
  let g : ℝ → ℝ := fun K => Foundation.Bessel.R0 K - 2 * K / r
  have hg0 : g 0 = 0 := by simp [g, hR0_zero]
  have hgd : HasDerivAt g (1 / 2 - 2 / r) 0 := by
    have hlin : HasDerivAt (fun K : ℝ => 2 * K / r) (2 / r) 0 := by
      convert ((hasDerivAt_id (0 : ℝ)).const_mul (2 : ℝ)).div_const r using 1
      simp
    exact hR0_deriv_zero.sub hlin
  have hslope_pos : 0 < 1 / 2 - 2 / r := by
    rw [sub_pos, div_lt_div_iff₀ hrpos (by norm_num : (0 : ℝ) < 2)]
    linarith
  have hev_slope : ∀ᶠ t : ℝ in nhdsWithin 0 (Set.Ioi 0), 0 < t⁻¹ * g t := by
    have htend := (hgd.tendsto_slope_zero_right).eventually (Ioi_mem_nhds hslope_pos)
    filter_upwards [htend] with t ht
    simpa only [zero_add, hg0, sub_zero, smul_eq_mul] using ht
  have hev_lt : ∀ᶠ t : ℝ in nhdsWithin 0 (Set.Ioi 0), t < r / 2 :=
    nhdsWithin_le_nhds (Iio_mem_nhds (by linarith : (0 : ℝ) < r / 2))
  have hev_pos : ∀ᶠ t : ℝ in nhdsWithin 0 (Set.Ioi 0), (0 : ℝ) < t := self_mem_nhdsWithin
  obtain ⟨K_lo, hKlo_q, hKlo_lt, hKlo_pos⟩ := (hev_slope.and (hev_lt.and hev_pos)).exists
  have hKlo_g : 0 < g K_lo := by
    have hinv_pos : 0 < K_lo⁻¹ := inv_pos.mpr hKlo_pos
    nlinarith
  have hg_hi : g (r / 2) < 0 := by
    have h2 : 2 * (r / 2) / r = 1 := by field_simp [hrne]
    simp only [g, h2]
    linarith [hR0_lt_one (r / 2)]
  have hg_cont : Continuous g := Foundation.Bessel.continuous_R0.sub (by fun_prop)
  have hmem : (0 : ℝ) ∈ Set.Icc (g (r / 2)) (g K_lo) := ⟨hg_hi.le, hKlo_g.le⟩
  obtain ⟨K_star, hKmem, hKg⟩ :=
    intermediate_value_Icc' hKlo_lt.le hg_cont.continuousOn hmem
  have hKpos : 0 < K_star := lt_of_lt_of_le hKlo_pos hKmem.1
  have hKlt : K_star < r / 2 := by
    refine lt_of_le_of_ne hKmem.2 ?_
    intro heq
    rw [heq] at hKg
    linarith
  have hR0_eq : Foundation.Bessel.R0 K_star = 2 * K_star / r := sub_eq_zero.mp hKg
  have hF_eq : F_Bessel K_star = 2 * K_star ^ 2 / r := by
    rw [F_Bessel_eq, hR0_eq]; ring
  have hclr : clr η (1 / r) 0 K_star = 0 := by
    have hb5 := Foundation.Rung2.MotherPrimitivePhysicsBridges.bridge5_repulsive_gravity_clr_bond_and_su2_site_density.2.2.2.1
      η (1 / r) K_star hη.ne'
    rw [hb5]
    unfold F_Bessel at hF_eq
    linarith [show 2 * (1 / r) * K_star ^ 2 = 2 * K_star ^ 2 / r by ring]
  have hF_deriv : HasDerivAt F_Bessel (K_star * (1 - Foundation.Bessel.R0 K_star ^ 2)) K_star := by
    unfold F_Bessel
    simpa using (Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.clrBondEnergy_hasDerivAt K_star).fun_neg
  have hF_dpos : 0 < deriv F_Bessel K_star := by
    rw [hF_deriv.deriv]
    have hneg := Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.clrBondEnergy_deriv_neg K_star hKpos
    linarith
  have hR0_pos : 0 < Foundation.Bessel.R0 K_star :=
    div_pos (Foundation.Bessel.I1_pos K_star hKpos) (Foundation.Bessel.I0_pos K_star)
  refine ⟨K_star, hKpos, hKlt, hclr, hR0_eq, hF_eq, ?_, hF_dpos, hR0_pos, hR0_lt_one K_star⟩
  rw [hF_eq]; positivity

/-- **Part 4 Headline Theorem (Module 47, `.rooted` via `Spine.clr` + `Spine.energy` + `Capital` +
`Mod34` + `Mod46` Bridge 5):**
1. **(4a) Exact Guardrail #3 Conformal Breathing (`∂ ln α / ∂ K ≡ 0` vs. `M_Pl²(K) = c_R Λ(K)²`):**
   for ANY finite invertible complex fermion operators `D_U, D_1` and ANY positive scale function
   `Λ : ℝ → ℝ` on `(0, ∞)`, the relative gauge effective action
   `ΔS_eff(K) = log ‖det(Λ(K) D_U)‖ - log ‖det(Λ(K) D_1)‖` cancels `Λ(K)` identically and has
   derivative `0`; in particular, at the EXACT coherence-breathing scale
   `Λ(K) = √(F_Bessel K / c_R)`, the determinant-derived gauge coupling
   `α_eff(K) = (c_U * ΔS_eff(K))⁻¹` satisfies **`∂ ln α_eff / ∂ K ≡ 0`** identically while the
   dimensionful Planck scale `M_Pl²(K) = c_R Λ(K)² = F_Bessel K` breathes strictly monotonically
   (`HasDerivAt = K(1 - R₀(K)²) > 0`);
2. **(4b) Sharp Non-Conformal Radion-Drift Obstruction (`ζ_α = -1`):**
   when bulk thickness `N₅(K) = N₀ (F(K) / F_*)` drifts with `K`, `d/dK ln(1/α) = F'(K)/F(K)` and
   `d/dK ln α = -F'(K)/F(K)` (`ζ_α = -1`, strictly nonzero whenever `F'(K) > 0`, specialized
   directly to `F = F_Bessel` with universal radion-drift rate `(1 - R₀(K)²) / R₀(K) > 0` for ALL `K > 0`);
3. **(4c) Zero-Free-Parameter Pure `CLR` Supercritical Ordered-Equilibrium Existence (`r > 4`),
   Universal Ordered-Regime Breathing (`K > 0`), Coherence Capital Identity, & Mother-Primitive
   Anchoring (`Spine.clr`, `Spine.energy`):**
   proves `F_Bessel K = K R₀(K) = Foundation.Rung0.capital (R₀(K)) K`, `HasDerivAt F_Bessel
   (K(1 - R₀(K)²)) K`, `StrictMonoOn F_Bessel (Ici 0)`, universal ordered-regime bounds `0 < R₀(K) < 1`,
   `0 < F_Bessel K < K`, `0 < K(1 - R₀(K)²)`, and `(1 - R₀(K)²) / R₀(K) > 0` for ALL `K > 0`,
   pure `CLR` supercritical equilibrium existence (`∀ r > 4, η > 0, ∃ K* ∈ (0, r/2),
   Spine.clr η (1/r) 0 K* = 0 ∧ F_Bessel K* = 2 K*² / r > 0 ∧ 0 < deriv F_Bessel K*`), exact
   stationary biconditional `Spine.clr η lam 0 K = 0 ↔ F_Bessel K = 2 lam K²` (`η ≠ 0`), and the
   single-bond `Spine.energy` von Mises thermal expectation identity from `Mod46` Bridge 5! -/
theorem guardrail3_conformal_coherence_breathing_and_radion_obstruction :
    -- (4a) Conformal scale-invariance of ΔS_eff & determinant-derived ∂ ln α_eff / ∂ K ≡ 0
    --      at Λ(K) = √(F_Bessel K / c_R) while M_Pl²(K) = c_R Λ(K)² = F_Bessel K breathes
    ((∀ {ι : Type} [Fintype ι] [DecidableEq ι]
        (D_U D_1 : Matrix ι ι ℂ) (Λ : ℝ → ℝ) (K : ℝ),
        D_U.det ≠ 0 → D_1.det ≠ 0 → (∀ x : ℝ, 0 < x → 0 < Λ x) → 0 < K →
        (Real.log ‖((Λ K : ℂ) • D_U).det‖ - Real.log ‖((Λ K : ℂ) • D_1).det‖ =
          Real.log ‖D_U.det‖ - Real.log ‖D_1.det‖) ∧
        HasDerivAt
          (fun x : ℝ => Real.log ‖((Λ x : ℂ) • D_U).det‖ - Real.log ‖((Λ x : ℂ) • D_1).det‖)
          0 K) ∧
     (∀ {ι : Type} [Fintype ι] [DecidableEq ι]
        (D_U D_1 : Matrix ι ι ℂ) (c_U c_R K : ℝ),
        D_U.det ≠ 0 → D_1.det ≠ 0 → 0 < c_U → 0 < c_R → 0 < K →
        0 < Real.log ‖D_U.det‖ - Real.log ‖D_1.det‖ →
        let Λ : ℝ → ℝ := fun x => Real.sqrt (F_Bessel x / c_R);
        let ΔS : ℝ → ℝ := fun x =>
          Real.log ‖((Λ x : ℂ) • D_U).det‖ - Real.log ‖((Λ x : ℂ) • D_1).det‖;
        let α_eff : ℝ → ℝ := fun x => (c_U * ΔS x)⁻¹;
        0 < α_eff K ∧
        HasDerivAt (fun x : ℝ => Real.log (α_eff x)) 0 K ∧
        c_R * Λ K ^ 2 = F_Bessel K ∧
        HasDerivAt (fun x : ℝ => c_R * Λ x ^ 2) (K * (1 - Foundation.Bessel.R0 K ^ 2)) K ∧
        0 < K * (1 - Foundation.Bessel.R0 K ^ 2))) ∧
    -- (4b) Sharp non-conformal radion-drift obstruction (ζ_α = -1, strictly nonzero for F' > 0)
    (∀ (c_EM N₀ F_star : ℝ) (F : ℝ → ℝ) (F' K : ℝ),
      0 < c_EM → 0 < N₀ → 0 < F_star → 0 < F K → HasDerivAt F F' K →
      HasDerivAt (fun x : ℝ => Real.log (invAlphaRadion c_EM N₀ F_star F x)) (F' / F K) K ∧
      HasDerivAt (fun x : ℝ => Real.log (alphaRadion c_EM N₀ F_star F x)) (-(F' / F K)) K ∧
      HasDerivAt (fun x : ℝ => Real.log (F x)) (F' / F K) K ∧
      (F' ≠ 0 → (-(F' / F K)) / (F' / F K) = -1) ∧
      (0 < F' → 0 < F' / F K ∧ -(F' / F K) < 0)) ∧
    (∀ (c_EM N₀ F_star K : ℝ), 0 < c_EM → 0 < N₀ → 0 < F_star → 0 < K →
      HasDerivAt (fun x : ℝ => Real.log (invAlphaRadion c_EM N₀ F_star F_Bessel x))
        ((1 - Foundation.Bessel.R0 K ^ 2) / Foundation.Bessel.R0 K) K ∧
      0 < (1 - Foundation.Bessel.R0 K ^ 2) / Foundation.Bessel.R0 K) ∧
    -- (4c) Zero-free-parameter pure CLR supercritical equilibrium (r > 4), universal ordered-regime
    --      breathing (K > 0), Coherence Capital identity, & Spine.clr / Spine.energy rooting
    ((∀ K : ℝ, F_Bessel K = K * Foundation.Bessel.R0 K ∧
        F_Bessel K = Foundation.Rung0.capital (Foundation.Bessel.R0 K) K) ∧
     (∀ K : ℝ, HasDerivAt F_Bessel (K * (1 - Foundation.Bessel.R0 K ^ 2)) K) ∧
     StrictMonoOn F_Bessel (Set.Ici (0 : ℝ)) ∧
     (∀ K : ℝ, 0 < K →
        0 < Foundation.Bessel.R0 K ∧ Foundation.Bessel.R0 K < 1 ∧
        0 < F_Bessel K ∧ F_Bessel K < K ∧
        0 < K * (1 - Foundation.Bessel.R0 K ^ 2) ∧
        HasDerivAt (fun x : ℝ => Real.log (F_Bessel x))
          ((1 - Foundation.Bessel.R0 K ^ 2) / Foundation.Bessel.R0 K) K ∧
        0 < (1 - Foundation.Bessel.R0 K ^ 2) / Foundation.Bessel.R0 K) ∧
     (∀ r η : ℝ, 4 < r → 0 < η →
        ∃ K_star : ℝ,
          0 < K_star ∧ K_star < r / 2 ∧
          clr η (1 / r) 0 K_star = 0 ∧
          Foundation.Bessel.R0 K_star = 2 * K_star / r ∧
          F_Bessel K_star = 2 * K_star ^ 2 / r ∧
          0 < F_Bessel K_star ∧
          0 < deriv F_Bessel K_star) ∧
     (∀ η lam K : ℝ, η ≠ 0 → (clr η lam 0 K = 0 ↔ F_Bessel K = 2 * lam * K ^ 2)) ∧
     (∀ K : NNReal,
        -F_Bessel (K : ℝ) =
          (∫ θ in (0 : ℝ)..Real.pi,
              Real.exp ((K : ℝ) * Real.cos θ) *
                energy (singleBondCoupling K) (unitState ![θ, 0])) /
            (∫ θ in (0 : ℝ)..Real.pi, Real.exp ((K : ℝ) * Real.cos θ)))) := by
  have hF_deriv : ∀ K : ℝ, HasDerivAt F_Bessel (K * (1 - Foundation.Bessel.R0 K ^ 2)) K := by
    intro K
    unfold F_Bessel
    simpa using (Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.clrBondEnergy_hasDerivAt K).fun_neg
  have hF_pos : ∀ K : ℝ, 0 < K → 0 < F_Bessel K := by
    intro K hK
    rw [F_Bessel_eq]
    exact mul_pos hK (div_pos (Foundation.Bessel.I1_pos K hK) (Foundation.Bessel.I0_pos K))
  have hF_dpos : ∀ K : ℝ, 0 < K → 0 < K * (1 - Foundation.Bessel.R0 K ^ 2) := by
    intro K hK
    have hneg := Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.clrBondEnergy_deriv_neg K hK
    linarith
  have hF_mono : StrictMonoOn F_Bessel (Set.Ici (0 : ℝ)) := by
    intro a ha b hb hlt
    unfold F_Bessel
    linarith [Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.clrBondEnergy_strictAntiOn ha hb hlt]
  have hF_logderiv : ∀ K : ℝ, 0 < K →
      HasDerivAt (fun x : ℝ => Real.log (F_Bessel x))
        ((1 - Foundation.Bessel.R0 K ^ 2) / Foundation.Bessel.R0 K) K := by
    intro K hK
    have hR0pos : 0 < Foundation.Bessel.R0 K :=
      div_pos (Foundation.Bessel.I1_pos K hK) (Foundation.Bessel.I0_pos K)
    have hlog := (hF_deriv K).log (hF_pos K hK).ne'
    convert hlog using 1
    rw [F_Bessel_eq]
    field_simp [hK.ne', hR0pos.ne']
  have hradion : ∀ (c_EM N₀ F_star : ℝ) (F : ℝ → ℝ) (F' K : ℝ),
      0 < c_EM → 0 < N₀ → 0 < F_star → 0 < F K → HasDerivAt F F' K →
      HasDerivAt (fun x : ℝ => Real.log (invAlphaRadion c_EM N₀ F_star F x)) (F' / F K) K ∧
      HasDerivAt (fun x : ℝ => Real.log (alphaRadion c_EM N₀ F_star F x)) (-(F' / F K)) K ∧
      HasDerivAt (fun x : ℝ => Real.log (F x)) (F' / F K) K ∧
      (F' ≠ 0 → (-(F' / F K)) / (F' / F K) = -1) ∧
      (0 < F' → 0 < F' / F K ∧ -(F' / F K) < 0) := by
    intro c_EM N₀ F_star F F' K hc hN hFs hFK hF'
    have hinv_pos : 0 < invAlphaRadion c_EM N₀ F_star F K := by
      unfold invAlphaRadion; positivity
    have hinv_deriv : HasDerivAt (invAlphaRadion c_EM N₀ F_star F)
        (c_EM * (N₀ * (F' / F_star))) K := by
      unfold invAlphaRadion
      exact ((hF'.div_const F_star).const_mul N₀).const_mul c_EM
    have hlog_inv : HasDerivAt (fun x : ℝ => Real.log (invAlphaRadion c_EM N₀ F_star F x))
        (F' / F K) K := by
      convert hinv_deriv.log hinv_pos.ne' using 1
      unfold invAlphaRadion
      field_simp [hc.ne', hN.ne', hFs.ne', hFK.ne']
    have hlog_alpha : HasDerivAt (fun x : ℝ => Real.log (alphaRadion c_EM N₀ F_star F x))
        (-(F' / F K)) K := by
      have heq : (fun x : ℝ => Real.log (alphaRadion c_EM N₀ F_star F x)) =
          fun x : ℝ => -Real.log (invAlphaRadion c_EM N₀ F_star F x) := by
        funext x; unfold alphaRadion; rw [Real.log_inv]
      rw [heq]
      exact hlog_inv.neg
    have hlog_F : HasDerivAt (fun x : ℝ => Real.log (F x)) (F' / F K) K :=
      hF'.log hFK.ne'
    refine ⟨hlog_inv, hlog_alpha, hlog_F, fun hF'ne => ?_, fun hF'pos => ?_⟩
    · have hne : F' / F K ≠ 0 := div_ne_zero hF'ne hFK.ne'
      field_simp [hne]
    · have hpos : 0 < F' / F K := div_pos hF'pos hFK
      exact ⟨hpos, by linarith⟩
  refine ⟨⟨?_, ?_⟩, hradion, ?_,
    ⟨fun K => ⟨F_Bessel_eq K, F_Bessel_eq_capital K⟩, hF_deriv, hF_mono, ?_, ?_, ?_, ?_⟩⟩
  · intro ι _ _ D_U D_1 Λ K hU h1 hΛpos hK
    have hval := conformal_log_det_relative_invariance.2 D_U D_1 (Λ K) hU h1 (hΛpos K hK)
    have hev : (fun x : ℝ => Real.log ‖((Λ x : ℂ) • D_U).det‖ - Real.log ‖((Λ x : ℂ) • D_1).det‖)
        =ᶠ[nhds K] fun _ => Real.log ‖D_U.det‖ - Real.log ‖D_1.det‖ := by
      filter_upwards [Ioi_mem_nhds hK] with x hx
      exact conformal_log_det_relative_invariance.2 D_U D_1 (Λ x) hU h1 (hΛpos x hx)
    exact ⟨hval, (hasDerivAt_const K _).congr_of_eventuallyEq hev⟩
  · intro ι _ _ D_U D_1 c_U c_R K hU h1 hcU hcR hK hΔpos
    dsimp only
    let Λ : ℝ → ℝ := fun x => Real.sqrt (F_Bessel x / c_R)
    have hΛ_pos : ∀ x : ℝ, 0 < x → 0 < Λ x := fun x hx =>
      Real.sqrt_pos.mpr (div_pos (hF_pos x hx) hcR)
    have hΔK : Real.log ‖((Λ K : ℂ) • D_U).det‖ - Real.log ‖((Λ K : ℂ) • D_1).det‖ =
        Real.log ‖D_U.det‖ - Real.log ‖D_1.det‖ :=
      conformal_log_det_relative_invariance.2 D_U D_1 (Λ K) hU h1 (hΛ_pos K hK)
    have hα_pos : 0 < (c_U * (Real.log ‖((Λ K : ℂ) • D_U).det‖ - Real.log ‖((Λ K : ℂ) • D_1).det‖))⁻¹ := by
      rw [hΔK]; positivity
    have hev_α : (fun x : ℝ => Real.log ((c_U *
          (Real.log ‖((Λ x : ℂ) • D_U).det‖ - Real.log ‖((Λ x : ℂ) • D_1).det‖))⁻¹))
        =ᶠ[nhds K] fun _ => Real.log ((c_U * (Real.log ‖D_U.det‖ - Real.log ‖D_1.det‖))⁻¹) := by
      filter_upwards [Ioi_mem_nhds hK] with x hx
      rw [conformal_log_det_relative_invariance.2 D_U D_1 (Λ x) hU h1 (hΛ_pos x hx)]
    have hev_M : (fun x : ℝ => c_R * Λ x ^ 2) =ᶠ[nhds K] F_Bessel := by
      filter_upwards [Ioi_mem_nhds hK] with x hx
      have hnn : 0 ≤ F_Bessel x / c_R := (div_pos (hF_pos x hx) hcR).le
      simp only [Λ, Real.sq_sqrt hnn]
      field_simp [hcR.ne']
    have hM_eq : c_R * Λ K ^ 2 = F_Bessel K := by
      have hnn : 0 ≤ F_Bessel K / c_R := (div_pos (hF_pos K hK) hcR).le
      simp only [Λ, Real.sq_sqrt hnn]
      field_simp [hcR.ne']
    exact ⟨hα_pos, (hasDerivAt_const K _).congr_of_eventuallyEq hev_α,
      hM_eq, (hF_deriv K).congr_of_eventuallyEq hev_M, hF_dpos K hK⟩
  · intro c_EM N₀ F_star K hc hN hFs hK
    have hR0pos : 0 < Foundation.Bessel.R0 K :=
      div_pos (Foundation.Bessel.I1_pos K hK) (Foundation.Bessel.I0_pos K)
    have h1 := (hradion c_EM N₀ F_star F_Bessel (K * (1 - Foundation.Bessel.R0 K ^ 2)) K
      hc hN hFs (hF_pos K hK) (hF_deriv K)).1
    have hsimp : (K * (1 - Foundation.Bessel.R0 K ^ 2)) / F_Bessel K =
        (1 - Foundation.Bessel.R0 K ^ 2) / Foundation.Bessel.R0 K := by
      rw [F_Bessel_eq]; field_simp [hK.ne', hR0pos.ne']
    rw [hsimp] at h1
    have hpos : 0 < (1 - Foundation.Bessel.R0 K ^ 2) / Foundation.Bessel.R0 K := by
      rw [← hsimp]
      exact div_pos (hF_dpos K hK) (hF_pos K hK)
    exact ⟨h1, hpos⟩
  · intro K hK
    have hR0pos : 0 < Foundation.Bessel.R0 K :=
      div_pos (Foundation.Bessel.I1_pos K hK) (Foundation.Bessel.I0_pos K)
    have hR0lt1 : Foundation.Bessel.R0 K < 1 :=
      clr_supercritical_ordered_equilibrium_exists.2.2.1 K
    have hFlt : F_Bessel K < K := by
      rw [F_Bessel_eq]; nlinarith
    have h1sub : 0 < 1 - Foundation.Bessel.R0 K ^ 2 := by
      have hd := hF_dpos K hK
      nlinarith
    exact ⟨hR0pos, hR0lt1, hF_pos K hK, hFlt, hF_dpos K hK, hF_logderiv K hK, div_pos h1sub hR0pos⟩
  · intro r η hr hη
    obtain ⟨K_star, hpos, hlt, hclr, hR0, hF, hFpos, hFdpos, _, _⟩ :=
      clr_supercritical_ordered_equilibrium_exists.2.2.2 r η hr hη
    exact ⟨K_star, hpos, hlt, hclr, hR0, hF, hFpos, hFdpos⟩
  · intro η lam K hη
    have hb5 := Foundation.Rung2.MotherPrimitivePhysicsBridges.bridge5_repulsive_gravity_clr_bond_and_su2_site_density.2.2.2.1
      η lam K hη
    rw [hb5]
    unfold F_Bessel
    constructor <;> intro h <;> linarith
  · intro K
    have hb5 := Foundation.Rung2.MotherPrimitivePhysicsBridges.bridge5_repulsive_gravity_clr_bond_and_su2_site_density.2.1 K
    unfold F_Bessel
    rw [neg_neg, hb5]

end Guardrail3ConformalBreathing

/-! ## Registered Rung-2 `NodeMeta` Entries (4 Parts) -/

section RegisteredNodes

def node_simplex_projector_r45_algebra_chair_hex_trace_and_inversion : NodeMeta :=
  { decl := ``simplex_projector_r45_algebra_chair_hex_trace_and_inversion,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.SpineGauge.{Twist, holonomy, twistedEnergy, twistedPhaseDrift, gaugeRotate, gaugeTwist, gauge_invariance}, Foundation.Rung2.{σx, pauli_sq_x} (Dirac.lean; companion lemma gammaE_blocks_match_dirac also links σy, chiralΓ), Mod44.{H4Submodule, h4BasisVec, h4BasisNormSq, h4BasisVec_mem_and_orthogonal, bond4Z, bond4R, four_simplex_geometry_and_isotropy, bond4Z_no_closed_walk_1_3_5, bond4Z_no_closed_walk_2, bond4Z_closed_walk_4_dichotomy, bond4Z_closed_walk_6_classification, orientedChairHex4, unorientedChairHex4, chairHex4Flux, walkFlux6_4d, oriented_chairHex4_sum_eq_two_cos, landauPhase4, landau4_chairHex4Flux_witness}, and Mod46.hexWalk6",
      "MODEL: explicit 4D chiral-Weyl Hermitian Clifford matrices gammaE (γ₅ = γ₀γ₁γ₂γ₃ = diag(1,1,-1,-1)), directional hopping operator H(r, e) = (4/5)(γ · e) - r I₄ on arbitrary unit bonds e ∈ S³, H₄-hyperplane-embedded 4-Diamond simplex vectors simplexUnit4, 6-bond chairHex4HopProd, 6-site chairHex4Twist, and 8×8 bipartite momentum-space operator D8_r45 m k with inversion I = σ_x ⊗ γ₅",
      "SCOPE: certifies exact Cl(4) relations, unique r = 4/5 non-backtracking projector algebra H(4/5, e) = -(8/5) P₋(e) and linear/cyclic walk annihilation on arbitrary unit bonds (covering both rigid 4-diamond and disordered 4D living foams), odd closed-walk exclusion (n = 1, 3, 5), n = 2, 4 annihilation, exhaustive closed-6-walk spinor-trace dichotomy (0 [backtracking] vs. -1024/125 [chair hexagon]), coordinate-free chair-hexagon trace -(1/4)(1 - α)³ specializing to -1024/125 across all 60 oriented 4-diamond chair hexagons, exact Complex 60 → 30 Wilson gauge-action sum +(2048/125) κ⁶ (1 - cos Φ) ≥ 0 wired directly via Mod44.oriented_chairHex4_sum_eq_two_cos to SpineGauge.holonomy (+ gauge invariance and strictly positive Landau-gauge single-plaquette & 30-plaquette witnesses), and exact 4D inversion I D(k) I = D(-k) with ContDiff ℝ ⊤ smoothness blocking all odd-order scalar directional derivatives (including O(k³) despite ∑_a (δ_a,3)³ = -15/16 ≠ 0); finite hopping-expansion algebra and Bloch-operator symmetries only (does NOT construct infinite-volume functional determinants or 1-loop Feynman diagrams)"
    ],
    title := "PART 1 (MOD 47) — UNIQUE r = 4/5 SIMPLEX-PROJECTOR FERMION ALGEBRA, EXHAUSTIVE 6-WALK TRACE DICHOTOMY (-1024/125), 60→30 WILSON ACTION (+2048/125) & 4D INVERSION SYMMETRY: proves Cl(4) relations, unique r = 4/5 projector nilpotency on arbitrary S³ bonds, girth-6 walk exclusion & exhaustive 6-walk dichotomy (0 vs -1024/125), exact ℂ 60→30 Wilson sum +(2048/125) κ⁶ (1 - cos Φ) ≥ 0 wired to SpineGauge.holonomy, and I = σ_x ⊗ γ₅ with ContDiff ℝ ⊤ blocking all odd-order scalar derivatives",
    paper := "Foundation/Rung2_Matter_3D/SimplexProjectorAndLiquidCrystalGravity.lean (Module 47, Part 1; EXP-LP-043/044)" }

def node_spherical_design_4d_separation_and_rank6_obstruction : NodeMeta :=
  { decl := ``spherical_design_4d_separation_and_rank6_obstruction,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod44.{H4Submodule, bond4R, h4BasisVec, h4BasisNormSq, h4BasisVec_mem_and_orthogonal, four_simplex_geometry_and_isotropy} (for the 5-vector 4-Diamond simplexUnit4 embedding)",
      "MODEL: four explicit 4D unit-vector constellations on S³ ⊂ ℝ⁴ — 4-Diamond A₄ (5), Hypercubic B₄ / ℤ⁴ (8), single-shell F₄ 24-cell roots (24), and regular 600-cell / binary icosahedral group 2I (Coxeter W(H₄)) vertices (120 = 8 + 16 + 96, with all 12 evenPermEquiv4 certified even)",
      "SCOPE: proves exact 4D spherical-design separation & Single-Shell Rigid-Crystal (A₄ / B₄ / F₄ 24-Cell) Rank-6 Obstruction vs. 600-Cell (H₄ / 2I) — exact odd-moment vanishing (∑ simplexUnit4 = 0 and ∑ (v · k)^(2m+1) = 0 on all three antipodal constellations) and 2-design isotropy ((1/4) ‖k‖²) for all four; 4-Diamond A₄ (13/64 ≠ 5/32 ≠ 1/8) and Hypercubic B₄ (1/4 ≠ 1/16 ≠ 1/8) fail 4-design while single-shell F₄ 24-cell and 600-cell are exact 4-designs ((1/8) ‖k‖⁴); single-shell F₄ 24-cell fails 6-design (1/16 at e₀ vs 3/32 at (e₀+e₁)/√2, straddling SO(4)'s 5/64), whereas the 120 pairwise distinct unit vertices of the 600-cell (H₄ / 2I) form an exact 2-, 4-, AND 6-design ((5/64) ‖k‖⁶ for all k ∈ ℝ⁴). Note: while an equal-weight two-shell 48-root F₄ union (f4Roots24 + dual 24-cell) cancels the single-shell degree-6 deviation to 5/64, W(F₄) still possesses a degree-6 Molien invariant (degrees 2, 6, 8, 12) vs. W(H₄) (2, 12, 20, 30); pure polynomial spherical-design geometry only (does NOT prove crystallographic restriction or evaluate 1-loop graviton diagrams)"
    ],
    title := "PART 2 (MOD 47) — EXACT 4D SPHERICAL-DESIGN SEPARATION & SINGLE-SHELL RIGID-CRYSTAL (A₄ / B₄ / F₄ 24-CELL) RANK-6 OBSTRUCTION VS. 600-CELL (H₄ / 2I): proves odd-moment vanishing & exact 2-designs for all four, exact 4-designs for F₄ and 600-cell (A₄ & B₄ fail), single-shell F₄ rank-6 obstruction (1/16 vs 3/32 ≠ 5/64), and exact 2-, 4-, and 6-design ((5/64) ‖k‖⁶) for the 120 distinct unit vertices of the 600-cell (H₄ / 2I)",
    paper := "Foundation/Rung2_Matter_3D/SimplexProjectorAndLiquidCrystalGravity.lean (Module 47, Part 2; EXP-LP-042/043)" }

def node_proper_length_diffeo_schur_ward_and_liquid_crystal_shear_vs_regge : NodeMeta :=
  { decl := ``proper_length_diffeo_schur_ward_and_liquid_crystal_shear_vs_regge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.{motherEnergy, Spine.energy, Spine.unitState, MotherSpine.motherEnergy_u1_zero_eq_spine}, Mod29B.diamondBondVec, Mod37.{fccVec, elasticMetric, symanzik_curved_metric_ok4_cancellation_and_elastic_diffeo_ward}, Mod38.{norm3, tetSignedVol6, tetEdgeLen, tetDihedral, tetPair, regge_3d_action_variation_from_vertex_coords}, and Mod46.{starBondCoupling, diamondNNNNNCoupling}",
      "MODEL: linearized proper-length metric/vertex diffeomorphisms (real Jacobian h = J + Jᵀ, δd = -J d and complex Fourier δd = -i(q·d)ξ), general finite-dimensional block Schur complement S = A - B C⁻¹ Bᵀ, 11-site 4-NN + 6-NNN diamond star Spine.energy under fixed-topology shear vs. genuine finite volume-preserving shear A(s) = diag(e^{sε}, e^{-sε}, 1) proper-length-mismatch remeshing with Mod37.elasticMetric (A s), and finite-complex 3D Regge deficit actions on Mod38 geometric deficit angles",
      "SCOPE: certifies exact proper-length diffeomorphism invariance (real, complex, HasDerivAt, and finite Mod37.elasticMetric), exact Schur-complement kernel annihilation S h = 0 and global PSD variational minimization, strict positivity of fixed-topology Spine.energy (= d = 1 motherEnergy) second variation for every nonzero symmetric 3D strain h even under arbitrary internal sublattice relaxation u ∈ ℝ³ (≥ 64 J₀ ε² for h₊ and ≥ 128 J₀ ε² for h_×), contrasted against vanishing 1st & 2nd variations of the genuine finite-shear proper-length-mismatch remeshing energy E_remesh(s) via Mod37 proper-length invariance, and strictly positive quadratic deficit penalty instantiated directly on Mod38's geometric deficit angles ε e t₀ = 2π - ∑ τ, inc τ e * θ τ e t₀ alongside Mod38.regge_3d_action_variation_from_vertex_coords; finite-star elasticity, linear-algebraic Ward identity, and closed 3D Regge variation only (does NOT formalize dynamical 3D/4D Delaunay-Pachner flip algorithms or full 10×10 1-loop graviton diagrams)"
    ],
    title := "PART 3 (MOD 47) — PROPER-LENGTH DIFFEOMORPHISM INVARIANCE, ACOUSTIC SCHUR-COMPLEMENT WARD ANNIHILATION & FIXED-TOPOLOGY SPINE.ENERGY SOLID SHEAR VS. FINITE-SHEAR REMESHING AND MOD38 REGGE DEFICIT CURVATURE: proves real/complex geodesic proper-length invariance, general Schur-complement annihilation S h = 0, strict fixed-topology Spine.energy shear rigidity (≥ 64 J₀ ε² for h₊, ≥ 128 J₀ ε² for h_×) vs. zero 1st & 2nd variation of finite-shear A(s) = diag(e^{sε}, e^{-sε}, 1) remeshing, and Mod38 Schläfli variation + geometric deficit positivity",
    paper := "Foundation/Rung2_Matter_3D/SimplexProjectorAndLiquidCrystalGravity.lean (Module 47, Part 3; EXP-LP-043/044)" }

def node_guardrail3_conformal_coherence_breathing_and_radion_obstruction : NodeMeta :=
  { decl := ``guardrail3_conformal_coherence_breathing_and_radion_obstruction,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.{capital, Spine.clr, Spine.energy, Spine.unitState}, Foundation.Bessel.{R0, I0_pos, I1_pos, I0_zero, I2c, hasDerivAt_I0, hasDerivAt_I1_second_moment, continuous_R0}, Mod34.{clrBondEnergy, clrBondEnergy_hasDerivAt, clrBondEnergy_deriv_neg, clrBondEnergy_strictAntiOn}, and Mod46.{singleBondCoupling, bridge5_repulsive_gravity_clr_bond_and_su2_site_density}",
      "MODEL: conformal operator scaling D(K) = Λ(K) D₀ with coherence-breathing scale Λ(K) = √(F_Bessel(K) / c_R) and determinant-derived effective coupling α_eff(K) = (c_U * (log ‖det(Λ(K) D_U)‖ - log ‖det(Λ(K) D_1)‖))⁻¹, non-conformal radion-drift control N₅(K) = N₀ F(K) / F_*, and zero-free-parameter Bessel coherence stiffness / single-bond Coherence Capital F_Bessel(K) = -Mod34.clrBondEnergy K = K R₀(K) = capital (R₀(K)) K across the universal ordered regime K > 0 and supercritical pure CLR equilibria (r > 4)",
      "SCOPE: proves exact conformal scale-invariance of finite-matrix relative log ‖det(Λ D_U)‖ - log ‖det(Λ D_1)‖ directly forcing ∂_K ΔS_eff = 0 and ∂_K ln α_eff = 0 at Λ(K) = √(F_Bessel(K) / c_R) while dimensionful M_Pl²(K) = c_R Λ(K)² = F_Bessel(K) breathes strictly monotonically (HasDerivAt = K(1 - R₀(K)²) > 0 for all K > 0), proves zero-free-parameter pure CLR supercritical ordered-equilibrium existence (∀ r > 4, η > 0, ∃ K* ∈ (0, r/2), Spine.clr η (1/r) 0 K* = 0 ∧ R₀(K*) = 2 K*/r ∧ F_Bessel(K*) = 2 (K*)²/r > 0 ∧ 0 < deriv F_Bessel K* via R₀(0) = 0, R₀'(0) = 1/2, R₀(K) < 1, and IVT), proves universal ordered-regime breathing bounds (0 < R₀(K) < 1, 0 < F_Bessel(K) < K, (1 - R₀(K)²) / R₀(K) > 0 for ALL K > 0) and exact non-conformal radion-drift obstruction ζ_α = -1, and anchors F_Bessel directly onto Foundation.Rung0.capital, Spine.clr (clr η lam 0 K = 0 ↔ F_Bessel K = 2 lam K²), and the thermal single-bond Spine.energy von Mises expectation via Mod46 Bridge 5; exact finite-matrix & 1-variable calculus identities only (does NOT formalize cosmological DESI/Oklo/atomic-clock data fits or infinite-volume continuum RG flow)"
    ],
    title := "PART 4 (MOD 47) — GUARDRAIL #3 CONFORMAL COHERENCE BREATHING (DETERMINANT-DERIVED ∂ ln α_eff / ∂ K ≡ 0 VS. MONOTONICALLY BREATHING M_Pl²(K) = F_Bessel(K) = CAPITAL), PURE CLR SUPERCRITICAL EQUILIBRIA (r > 4) & RADION OBSTRUCTION (ζ_α = -1): proves exact relative log-det conformal invariance forcing ∂_K ln α_eff = 0 while M_Pl²(K) = K R₀(K) = capital(R₀(K), K) breathes strictly monotonically for ALL K > 0, proves zero-free-parameter supercritical CLR equilibrium existence K* ∈ (0, r/2) for every r > 4, proves non-conformal radion drift ζ_α = -1, and roots F_Bessel directly to Capital, Spine.clr, and Spine.energy via Mod46 Bridge 5",
    paper := "Foundation/Rung2_Matter_3D/SimplexProjectorAndLiquidCrystalGravity.lean (Module 47, Part 4; EXP-LP-039/044)" }

end RegisteredNodes

end

end Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
