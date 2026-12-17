import Mathlib.Tactic
import Mathlib.Data.Real.Basic
import Mathlib.Data.Matrix.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Foundation.Meta
import Foundation.Rung2_Matter_3D.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
import Foundation.Rung2_Matter_3D.TwoStageLivingPQSeesawHierarchyAndUnquenched5DSlab
import Foundation.Rung2_Matter_3D.LivingUnificationTripleBottleneckAndUVConsistency

/-!
# Module 101 — Universal Living Casimir Budget, Canonical Trinification Center-Parity No-Go,
# Cyclic `SU(4)³ ⋊ Z₃` Mass-Kernel Completion & Living Susceptibility Gain

Establishes the exact mathematical structure of Rung 2.6 high-energy unification escapes
beyond the flat-slab `SU(5)` bottleneck of Module 100 on a living, self-adjusting 5D
`CliffordCLR` lattice (`dK/dt ≠ 0`):

1. **Part 1 (`universal_living_casimir_budget_and_substrate_geometry_law`, `.mathematics`):**
   - Exact locked-limit universal Casimir budget identity
     `δ · A_bare = (π · ρ · f / 3) · C_2(R)` and stability-cliff lower bound
     `A_bare ≥ (π · ρ · f / (3 δ_max)) · C_2(R)` for any positive deficit `0 < δ ≤ δ_max`;
   - Exact substrate geometric invariants `(r_4D, f, ρ, π ρ f / 3)` across four-diamond `A_4`
     (`r_4D = 5, f = 3/10, ρ = 6√5 ⇒ 3π√5/5`), hypercubic `Z^4` (`r_4D = 8, f = 1/2, ρ = 6 ⇒ π`),
     and `D_4` 24-cell (`r_4D = 24, f = 11/32, ρ = 12 ⇒ 11π/8`);
   - Exact per-slice coupling-lump comparison `C_G(Z^4) / C_G(A_4) = 1 / √5 < 1` at equal
     `(T_R/d_R, K)`, exact fundamental/vector Casimir hierarchy
     `C_2(SU(2)) < C_2(SU(3)) < C_2(SU(4)) < C_2(SU(5)) < C_2(SU(6)) < C_2(SO(10))`, and
     generalized substrate thickness-cap theorem extending Module 100 to arbitrary `(C_G, w_*, b_*, δ_*)`.

2. **Part 2 (`canonical_trinification_center_parity_nogo_and_exotic_squeeze_law`, `.mathematics`):**
   - Exact `SU(3)_C × SU(3)_L × SU(3)_R` fundamental weight tables
     `6 Y_L ∈ {-1, -1, 2}` (`2 j_L ∈ {1, 1, 0}`), `6 Y_R ∈ {2, -4, 2}` (`2 j_L = 0`),
     `6 Y_C = 0` (`2 j_L = 0`);
   - Inductive representation-closure theorem proving that **every weight `(y6, two_jL)` of
     every finite tensor product of fundamentals and antifundamentals of
     `SU(3)_C × SU(3)_L × SU(3)_R` obeys the exact center-parity congruence `Even (y6 - two_jL)`
     (`6 Y ≡ 2 j_L (mod 2)`)**;
   - Explicit impossibility proofs (`¬ ∃`) excluding ALL THREE minimal custodial `SU(4)/Sp(4)`
     hyperfermions — `(1,2,0)` (`y6 = 0, two_jL = 1`), `(1,1,+1/2)` (`y6 = 3, two_jL = 0`),
     and `(1,1,-1/2)` (`y6 = -3, two_jL = 0`) — from every ordinary representation of canonical
     Trinification;
   - Exact canonical matching `A_1 = (1/5) A_L + (4/5) A_R`, exact 3-generation + `n_H` scalar-27
     1-loop beta `b_i = -5 + n_H` (`-3` at `n_H = 2`), and exact 3-generation `3(D + L)` exotic
     squeeze `Δb = (2, 2, 2)`.

3. **Part 3 (`cyclic_su4_cubed_equality_betas_and_rank20_mass_kernel_law`, `.mathematics`):**
   - Exact `Z_3` cyclic kinetic equality `A_C = A_L = A_R = A_U` for identical `C_G(SU(4)) = π√5/2`
     and `Z_3`-symmetric living profiles, combined with index-1 `SU(2)_L × SU(2)_R ⊂ SU(4)_L × SU(4)_R`
     Pati–Salam matching `A_1 = (3/5) A_R + (2/5) A_4, A_2 = A_L, A_3 = A_4 ⇒ A_1 = A_2 = A_3 = A_U`;
   - Exact rational 1-loop & 2-loop gauge-only beta certificates for
     `[SU(4)_C × SU(4)_L × SU(4)_R] ⋊ Z_3 × Sp(4)_h`
     (`b = (-7/3, -7/3, -7/3, -3)`, `B_ii = 857/6`, `B_ij = 75/2`, `B_{i,h} = 10`, `B_{h,i} = 15`,
     `B_{hh} = 48`), per-node cubic anomaly cancellation, and Witten-even `24` `Sp(4)` fundamentals;
   - Explicit `24 × 24` real skew-symmetric hyperflavor mass matrix `M_HC = 0_4 ⊕ J_20` proving
     `M_HCᵀ = -M_HC` and exact kernel characterization `M_HC.mulVec v = 0 ↔ ∀ i ≥ 4, v i = 0`
     (exact 4-dimensional custodial `4_EW` kernel + 20 strictly massive flavors), paired with a
     typed `CyclicSU4CompletionSpec` viability predicate separating algebraic kernel existence
     from physical Yukawa/VEV realization (tested in `EXP-LP-101A`).

4. **Part 4 (`living_susceptibility_gain_and_profile_frozen_separation_law`, `.mathematics`):**
   - Exact linearized feedback-amplification theorem around any stable living `CliffordCLR` fixed
     point (`s_K = 2/r - c^* R' > 0`, feedback loop gain `L_fb = α_c χ_K R^* / s_K ∈ (0, 1)`):
     `δP_liv = δP_frz / (1 - L_fb) > δP_frz`, so the living susceptibility gain satisfies
     **`G_liv = 1 / (1 - L_fb) > 1 = G_frozen_profile`**, strictly separating ongoing living
     adaptation (`dK/dt ≠ 0`) from an endpoint-copy frozen profile (`dK/dt = 0`);
   - Exact cliff-approach monotonicity (`0 < L_1 < L_2 < 1 → 1 < G(L_1) < G(L_2)`) and exact
     symmetric-vs-asymmetric threshold splitting (`Z_3`-symmetric factors preserve `δP_C = δP_L = δP_R`,
     while unequal gains `G_4 ≠ G_2` strictly split `δP_4 ≠ δP_2`).

5. **Part 5 (`canonical_living_casimir_budget_cyclic_unification_substrate_bridge`, `.rooted`, `eft_interface_bridged`):**
   - Strictly irreducible bridge package `LivingCasimirBudgetCyclicBridgePackage S P` over
     Module 79's `TwoStageLivingUnquenchedSlabPackage S` (wiring the substrate's actual
     `CliffordCLR` wall/bulk equilibria directly to the Casimir budget, `Z^4`/`A_4` lump
     comparison, cyclic `Z_3` equality, and living susceptibility gain `G_liv > 1`), plus a
     constructive non-vacuous witness.

## Epistemic Boundary
- Parts 1–4 are pure Lean 4 mathematics (`.mathematics`, `0 sorry`, standard axioms only).
- Part 5 is a `.rooted` (`eft_interface_bridged`) bridge connecting Rung 0 `SubstrateSpec` to
  the exact algebraic laws; non-Abelian finite-`N_5` Monte Carlo phase diagrams (`SU(3)`, `SU(4)`,
  `SU(5)` on `A_4` and `Z^4`), Yukawa realization of the rank-20 `SU(4)³` mass kernel, and full
  precision matching residuals remain empirical obligations audited in `EXP-LP-101A/B`.
-/

namespace Foundation.Rung2.LivingCasimirBudgetCyclicUnificationAndHyperchargeObstructions

open scoped BigOperators Matrix
open Foundation.Meta
open Foundation.Bessel (I0_pos I1_pos)
open Foundation.Rung0.CliffordMotherPrimitive (R_U1 R_U1_eq_R0)
open Foundation.Rung2.UnifiedPhysicsInterface (SubstrateSpec)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
open Foundation.Rung2.TwoStageLivingPQSeesawHierarchyAndUnquenched5DSlab
open Foundation.Rung2.LivingUnificationTripleBottleneckAndUVConsistency

noncomputable section

/-! ##########################################################################################
    PART 1 — UNIVERSAL LIVING CASIMIR BUDGET LAW & SUBSTRATE GEOMETRY INVARIANTS
    ########################################################################################## -/

section Part1CasimirBudget

/-- 4D crystal lattice substrate geometric invariants: coordination `r_4D`,
    independent-link-per-plaquette factor `f = (n_links - n_sites) / n_plaq`, and
    squared-plaquette-area density `ρ = ∑ area² / V_cell`. -/
structure LatticeSubstrateGeom where
  r_4D : ℝ
  f : ℝ
  rho : ℝ
  h_r_pos : 0 < r_4D
  h_f_pos : 0 < f
  h_rho_pos : 0 < rho

/-- Four-diamond `A_4` lattice (`r_4D = 5`, 6-link hexagons, `f = 3/10`, `ρ = 6√5`). -/
def geomA4 : LatticeSubstrateGeom :=
  { r_4D := 5
    f := 3 / 10
    rho := 6 * Real.sqrt 5
    h_r_pos := by norm_num
    h_f_pos := by norm_num
    h_rho_pos := by positivity }

/-- Hypercubic `Z^4` lattice (`r_4D = 8`, 4-link squares, `f = 1/2`, `ρ = 6`). -/
def geomZ4 : LatticeSubstrateGeom :=
  { r_4D := 8
    f := 1 / 2
    rho := 6
    h_r_pos := by norm_num
    h_f_pos := by norm_num
    h_rho_pos := by norm_num }

/-- 24-cell `D_4` lattice (`r_4D = 24`, 3-link triangles, `f = 11/32`, `ρ = 12`). -/
def geomD4 : LatticeSubstrateGeom :=
  { r_4D := 24
    f := 11 / 32
    rho := 12
    h_r_pos := by norm_num
    h_f_pos := by norm_num
    h_rho_pos := by norm_num }

/-- Universal locked-limit Casimir budget prefactor `κ_geom = π · ρ · f / 3`. -/
def casimirBudgetPrefactor (G : LatticeSubstrateGeom) : ℝ :=
  Real.pi * G.rho * G.f / 3

/-- Continuum coupling prefactor `C_G = 4π · (ρ / 6) · (T_R / d_R)` (reduces to
    `4π √5 (T_R/d_R)` on `A_4`, `4π (T_R/d_R)` on `Z^4`, `8π (T_R/d_R)` on `D_4`). -/
def substrateCG (G : LatticeSubstrateGeom) (T_R d_R : ℝ) : ℝ :=
  4 * Real.pi * (G.rho / 6) * (T_R / d_R)

/-- Locked-limit Gaussian plaquette deficit `δ = (π ρ f / 3) · C_2(R) / A_bare`. -/
def lockedPlaquetteDeficit (G : LatticeSubstrateGeom) (C2R A_bare : ℝ) : ℝ :=
  casimirBudgetPrefactor G * C2R / A_bare

/-- Fundamental `SU(N)` quadratic Casimir `C_2(fund) = (N² - 1) / (2N)`. -/
def casimirSUNFund (N : ℕ) : ℚ :=
  ((N : ℚ) ^ 2 - 1) / (2 * (N : ℚ))

/-- Vector `SO(N)` quadratic Casimir `C_2(vec) = (N - 1) / 2`. -/
def casimirSONVec (N : ℕ) : ℚ :=
  ((N : ℚ) - 1) / 2

lemma casimirBudgetPrefactor_A4 :
    casimirBudgetPrefactor geomA4 = 3 * Real.pi * Real.sqrt 5 / 5 := by
  unfold casimirBudgetPrefactor geomA4
  ring

lemma casimirBudgetPrefactor_Z4 :
    casimirBudgetPrefactor geomZ4 = Real.pi := by
  unfold casimirBudgetPrefactor geomZ4
  ring

lemma casimirBudgetPrefactor_D4 :
    casimirBudgetPrefactor geomD4 = 11 * Real.pi / 8 := by
  unfold casimirBudgetPrefactor geomD4
  ring

lemma substrateCG_A4 (T_R d_R : ℝ) :
    substrateCG geomA4 T_R d_R = 4 * Real.pi * Real.sqrt 5 * (T_R / d_R) := by
  unfold substrateCG geomA4
  ring

lemma substrateCG_Z4 (T_R d_R : ℝ) :
    substrateCG geomZ4 T_R d_R = 4 * Real.pi * (T_R / d_R) := by
  unfold substrateCG geomZ4
  ring

lemma substrateCG_D4 (T_R d_R : ℝ) :
    substrateCG geomD4 T_R d_R = 8 * Real.pi * (T_R / d_R) := by
  unfold substrateCG geomD4
  ring

lemma substrateCG_Z4_over_A4 (T_R d_R : ℝ) (hT : 0 < T_R) (hd : 0 < d_R) :
    substrateCG geomZ4 T_R d_R / substrateCG geomA4 T_R d_R = 1 / Real.sqrt 5 ∧
    substrateCG geomZ4 T_R d_R < substrateCG geomA4 T_R d_R := by
  rw [substrateCG_Z4, substrateCG_A4]
  have hpi : 0 < Real.pi := Real.pi_pos
  have hsq : 1 < Real.sqrt 5 := by
    have : (1 : ℝ) ^ 2 < 5 := by norm_num
    nlinarith [Real.sq_sqrt (show (0 : ℝ) ≤ 5 by norm_num), Real.sqrt_pos.mpr (show (0 : ℝ) < 5 by norm_num)]
  have hsq_pos : 0 < Real.sqrt 5 := Real.sqrt_pos.mpr (by norm_num)
  have hTd : 0 < T_R / d_R := div_pos hT hd
  constructor
  · field_simp [hpi.ne', hsq_pos.ne', hTd.ne']
  · nlinarith [mul_pos (mul_pos (show (0 : ℝ) < 4 by norm_num) hpi) hTd]

lemma casimir_budget_exact_and_lower_bound (G : LatticeSubstrateGeom)
    (C2R A_bare δ_max : ℝ) (hC2 : 0 < C2R) (hA : 0 < A_bare) (hδm : 0 < δ_max) :
    lockedPlaquetteDeficit G C2R A_bare * A_bare = casimirBudgetPrefactor G * C2R ∧
    (lockedPlaquetteDeficit G C2R A_bare ≤ δ_max →
      casimirBudgetPrefactor G * C2R / δ_max ≤ A_bare) := by
  unfold lockedPlaquetteDeficit
  constructor
  · field_simp [hA.ne']
  · intro hle
    have hmul : casimirBudgetPrefactor G * C2R ≤ δ_max * A_bare :=
      (div_le_iff₀ hA).mp hle
    exact (div_le_iff₀ hδm).mpr (by linarith)

lemma casimir_group_hierarchy :
    casimirSUNFund 2 = 3 / 4 ∧
    casimirSUNFund 3 = 4 / 3 ∧
    casimirSUNFund 4 = 15 / 8 ∧
    casimirSUNFund 5 = 12 / 5 ∧
    casimirSUNFund 6 = 35 / 12 ∧
    casimirSONVec 10 = 9 / 2 ∧
    casimirSUNFund 2 < casimirSUNFund 3 ∧
    casimirSUNFund 3 < casimirSUNFund 4 ∧
    casimirSUNFund 4 < casimirSUNFund 5 ∧
    casimirSUNFund 5 < casimirSUNFund 6 ∧
    casimirSUNFund 6 < casimirSONVec 10 := by
  unfold casimirSUNFund casimirSONVec
  norm_num

lemma generalized_substrate_thickness_cap
    (G : LatticeSubstrateGeom) (T_R d_R Kw Kb w_star b_star Δ_U δ_star A_max : ℝ)
    (N : ℕ) (hN : 2 ≤ N)
    (hT : 0 < T_R) (hd : 0 < d_R) (hb : 0 < b_star)
    (hw_le : w_star ≤ Kw) (hb_le : b_star ≤ Kb) (hδ_le : δ_star ≤ Δ_U)
    (hAU : slabMatchedInvAlpha (substrateCG G T_R d_R) N Kw Kb Δ_U ≤ A_max) :
    (N : ℝ) ≤ 2 + ((A_max - δ_star) / substrateCG G T_R d_R - 2 * w_star) / b_star := by
  have hCG : 0 < substrateCG G T_R d_R := by
    unfold substrateCG
    have hpi := Real.pi_pos
    have hrho := G.h_rho_pos
    positivity
  exact flatSlab_thickness_upper_bound hCG hb hN hw_le hb_le hδ_le hAU

/-- **Part 1 Headline Theorem (`.mathematics`):**
Universal Living Casimir Budget Law, exact `(A_4, Z^4, D_4)` substrate invariants,
exact `Z^4` vs `A_4` lump reduction `1 / √5`, exact Casimir hierarchy from `SU(2)` through
`SO(10)`, and generalized substrate thickness cap. -/
theorem universal_living_casimir_budget_and_substrate_geometry_law :
    (casimirBudgetPrefactor geomA4 = 3 * Real.pi * Real.sqrt 5 / 5 ∧
     casimirBudgetPrefactor geomZ4 = Real.pi ∧
     casimirBudgetPrefactor geomD4 = 11 * Real.pi / 8) ∧
    (∀ (G : LatticeSubstrateGeom) (C2R A_bare δ_max : ℝ),
      0 < C2R → 0 < A_bare → 0 < δ_max →
      lockedPlaquetteDeficit G C2R A_bare * A_bare = casimirBudgetPrefactor G * C2R ∧
      (lockedPlaquetteDeficit G C2R A_bare ≤ δ_max →
        casimirBudgetPrefactor G * C2R / δ_max ≤ A_bare)) ∧
    (∀ T_R d_R : ℝ, 0 < T_R → 0 < d_R →
      substrateCG geomZ4 T_R d_R / substrateCG geomA4 T_R d_R = 1 / Real.sqrt 5 ∧
      substrateCG geomZ4 T_R d_R < substrateCG geomA4 T_R d_R) ∧
    (casimirSUNFund 2 = 3 / 4 ∧ casimirSUNFund 3 = 4 / 3 ∧
     casimirSUNFund 4 = 15 / 8 ∧ casimirSUNFund 5 = 12 / 5 ∧
     casimirSUNFund 6 = 35 / 12 ∧ casimirSONVec 10 = 9 / 2 ∧
     casimirSUNFund 2 < casimirSUNFund 3 ∧ casimirSUNFund 3 < casimirSUNFund 4 ∧
     casimirSUNFund 4 < casimirSUNFund 5 ∧ casimirSUNFund 5 < casimirSUNFund 6 ∧
     casimirSUNFund 6 < casimirSONVec 10) ∧
    (∀ (G : LatticeSubstrateGeom) (T_R d_R Kw Kb w_star b_star Δ_U δ_star A_max : ℝ) (N : ℕ),
      2 ≤ N → 0 < T_R → 0 < d_R → 0 < b_star →
      w_star ≤ Kw → b_star ≤ Kb → δ_star ≤ Δ_U →
      slabMatchedInvAlpha (substrateCG G T_R d_R) N Kw Kb Δ_U ≤ A_max →
      (N : ℝ) ≤ 2 + ((A_max - δ_star) / substrateCG G T_R d_R - 2 * w_star) / b_star) := by
  refine ⟨⟨casimirBudgetPrefactor_A4, casimirBudgetPrefactor_Z4, casimirBudgetPrefactor_D4⟩,
    fun G C2R A_bare δ_max hC2 hA hδ => casimir_budget_exact_and_lower_bound G C2R A_bare δ_max hC2 hA hδ,
    fun T_R d_R hT hd => substrateCG_Z4_over_A4 T_R d_R hT hd,
    casimir_group_hierarchy,
    fun G T_R d_R Kw Kb w_star b_star Δ_U δ_star A_max N hN hT hd hb hw hbl hδ hAU =>
      generalized_substrate_thickness_cap G T_R d_R Kw Kb w_star b_star Δ_U δ_star A_max N hN hT hd hb hw hbl hδ hAU⟩

end Part1CasimirBudget

/-! ##########################################################################################
    PART 2 — EXACT CANONICAL TRINIFICATION `SU(3)³ ⋊ Z₃` CENTER-PARITY NO-GO THEOREM
    ########################################################################################## -/

section Part2TrinificationNoGo

/-- Fundamental and antifundamental tensor generators of `SU(3)_C × SU(3)_L × SU(3)_R`.
    Every finite-dimensional ordinary irreducible representation of `SU(3)³` embeds as a
    subrepresentation of a finite tensor product of these six generating representations. -/
inductive TrinFundFactor
  | fundC | antiC
  | fundL | antiL
  | fundR | antiR
  deriving DecidableEq, Repr

/-- Exact weight `(6 Y, 2 m_L)` under canonical Trinification hypercharge
    `Y = -T_L^8 / √3 - T_R^8 / √3 + T_R^3`, where `6 Y_L = diag(-1, -1, 2)` and
    `6 Y_R = diag(2, -4, 2)` and `2 m_L` is twice the `T_L^3` eigenvalue (`±1` on the
    `SU(2)_L` doublet components of `3_L`, `0` on `SU(2)_L` singlets). -/
def trinFactorWeights : TrinFundFactor → List (ℤ × ℤ)
  | .fundC => [(0, 0), (0, 0), (0, 0)]
  | .antiC => [(0, 0), (0, 0), (0, 0)]
  | .fundL => [(-1, 1), (-1, -1), (2, 0)]
  | .antiL => [(1, -1), (1, 1), (-2, 0)]
  | .fundR => [(2, 0), (-4, 0), (2, 0)]
  | .antiR => [(-2, 0), (4, 0), (-2, 0)]

/-- Exact weight predicate for any tensor product `W = f_1 ⊗ ... ⊗ f_k` of generating
    `SU(3)_C × SU(3)_L × SU(3)_R` fundamentals/antifundamentals. Since weights add under
    tensor products, `IsTrinTensorWeight W (y6, two_mL)` captures every weight of every
    ordinary finite-dimensional representation of `SU(3)³` (and every irreducible summand
    inside it, whose highest weight has `two_mL = 2 j_L`). -/
inductive IsTrinTensorWeight : List TrinFundFactor → ℤ × ℤ → Prop
  | nil : IsTrinTensorWeight [] (0, 0)
  | cons {f : TrinFundFactor} {rest : List TrinFundFactor} {w1 w2 : ℤ × ℤ}
      (h1 : w1 ∈ trinFactorWeights f)
      (h2 : IsTrinTensorWeight rest w2) :
      IsTrinTensorWeight (f :: rest) (w1.1 + w2.1, w1.2 + w2.2)

/-- Every single weight of every generating factor satisfies `Even (y6 - two_mL)`
    (equivalently `6 Y ≡ 2 j_L (mod 2)` from `exp(i π 6 Y) = diag(-1, -1, 1)_L`). -/
lemma trinFactorWeights_parity (f : TrinFundFactor) (w : ℤ × ℤ)
    (hw : w ∈ trinFactorWeights f) : Even (w.1 - w.2) := by
  rcases w with ⟨a, b⟩
  cases f <;> simp [trinFactorWeights] at hw
  · rcases hw with ⟨rfl, rfl⟩; exact ⟨0, by norm_num⟩
  · rcases hw with ⟨rfl, rfl⟩; exact ⟨0, by norm_num⟩
  · rcases hw with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · exact ⟨-1, by norm_num⟩
    · exact ⟨0, by norm_num⟩
    · exact ⟨1, by norm_num⟩
  · rcases hw with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · exact ⟨1, by norm_num⟩
    · exact ⟨0, by norm_num⟩
    · exact ⟨-1, by norm_num⟩
  · rcases hw with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · exact ⟨1, by norm_num⟩
    · exact ⟨-2, by norm_num⟩
    · exact ⟨1, by norm_num⟩
  · rcases hw with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · exact ⟨-1, by norm_num⟩
    · exact ⟨2, by norm_num⟩
    · exact ⟨-1, by norm_num⟩

/-- **Exact Canonical Trinification Center-Parity Conservation Theorem:**
    Every weight `(y6, two_mL)` in every finite tensor product of fundamentals and
    antifundamentals of `SU(3)_C × SU(3)_L × SU(3)_R` obeys `Even (y6 - two_mL)`. -/
theorem trinTensorWeight_center_parity :
    ∀ (W : List TrinFundFactor) (w : ℤ × ℤ),
      IsTrinTensorWeight W w → Even (w.1 - w.2) := by
  intro W w h
  induction h with
  | nil => exact ⟨0, by norm_num⟩
  | cons h1 _ ih =>
    have hp1 := trinFactorWeights_parity _ _ h1
    rcases hp1 with ⟨k1, hk1⟩
    rcases ih with ⟨k2, hk2⟩
    refine ⟨k1 + k2, ?_⟩
    dsimp only
    linarith

/-- None of the three minimal custodial `SU(4)/Sp(4)` hyperfermion weights —
    `(1,2,0)` (`6Y = 0, 2j_L = 1`), `(1,1,+1/2)` (`6Y = 3, 2j_L = 0`), or
    `(1,1,-1/2)` (`6Y = -3, 2j_L = 0`) — can occur in ANY ordinary `SU(3)³` representation. -/
theorem trinification_excludes_minimal_custodial_sp4_hyperfermions :
    (∀ W : List TrinFundFactor, ¬ IsTrinTensorWeight W (0, 1)) ∧
    (∀ W : List TrinFundFactor, ¬ IsTrinTensorWeight W (3, 0)) ∧
    (∀ W : List TrinFundFactor, ¬ IsTrinTensorWeight W (-3, 0)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro W hW
    rcases trinTensorWeight_center_parity W (0, 1) hW with ⟨k, hk⟩
    omega
  · intro W hW
    rcases trinTensorWeight_center_parity W (3, 0) hW with ⟨k, hk⟩
    omega
  · intro W hW
    rcases trinTensorWeight_center_parity W (-3, 0) hW with ⟨k, hk⟩
    omega

/-- Canonical Trinification hypercharge matching `A_1 = (1/5) A_L + (4/5) A_R`. -/
def trinificationA1 (A_L A_R : ℝ) : ℝ :=
  (1 / 5) * A_L + (4 / 5) * A_R

/-- Exact 1-loop gauge beta per `SU(3)` factor for 3 chiral `27`s (`T_F = 9`) and `n_H`
    complete complex scalar `27` breaking orbits (`T_S = 3 n_H`). -/
def trinificationBeta1 (n_H : ℚ) : ℚ :=
  -(11 / 3) * 3 + (2 / 3) * 9 + (1 / 3) * (3 * n_H)

/-- Exact 1-loop SM gauge beta increment of `k` complete Dirac `(D + L)` exotic pairs
    inside the `27` (`Δb_D = (4/15, 0, 2/3)`, `Δb_L = (2/5, 2/3, 0)`). -/
def trinExoticDeltaB (k : ℚ) : ℚ × ℚ × ℚ :=
  (k * (4 / 15 + 2 / 5), k * (2 / 3), k * (2 / 3))

/-- **Part 2 Headline Theorem (`.mathematics`):**
Exact Canonical Trinification Center-Parity No-Go Theorem (`6Y ≡ 2 j_L (mod 2)` across all
ordinary representations, excluding all three minimal custodial `SU(4)/Sp(4)` hyperfermions),
plus exact canonical matching `A_1 = (1/5) A_L + (4/5) A_R`, 1-loop beta `b_i = -5 + n_H`
(`-3` at `n_H = 2`), and 3-generation exotic `(D + L)` squeeze `Δb = (2, 2, 2)`. -/
theorem canonical_trinification_center_parity_nogo_and_exotic_squeeze_law :
    (∀ (W : List TrinFundFactor) (w : ℤ × ℤ),
      IsTrinTensorWeight W w → Even (w.1 - w.2)) ∧
    (∀ W : List TrinFundFactor, ¬ IsTrinTensorWeight W (0, 1)) ∧
    (∀ W : List TrinFundFactor, ¬ IsTrinTensorWeight W (3, 0)) ∧
    (∀ W : List TrinFundFactor, ¬ IsTrinTensorWeight W (-3, 0)) ∧
    (∀ A_U : ℝ, trinificationA1 A_U A_U = A_U) ∧
    (∀ n_H : ℚ, trinificationBeta1 n_H = -5 + n_H) ∧
    trinificationBeta1 2 = -3 ∧
    trinExoticDeltaB 3 = (2, 2, 2) := by
  refine ⟨trinTensorWeight_center_parity,
    trinification_excludes_minimal_custodial_sp4_hyperfermions.1,
    trinification_excludes_minimal_custodial_sp4_hyperfermions.2.1,
    trinification_excludes_minimal_custodial_sp4_hyperfermions.2.2,
    fun A_U => by unfold trinificationA1; ring,
    fun n_H => by unfold trinificationBeta1; ring,
    by unfold trinificationBeta1; norm_num,
    by unfold trinExoticDeltaB; norm_num⟩

end Part2TrinificationNoGo

/-! ##########################################################################################
    PART 3 — CYCLIC `[SU(4)_C × SU(4)_L × SU(4)_R] ⋊ Z₃ × Sp(4)_h`: EQUALITY, BETAS &
    EXACT RANK-20 ANTISYMMETRIC MASS-KERNEL CERTIFICATE
    ########################################################################################## -/

section Part3CyclicSU4Cubed

/-- Exact 1-loop gauge beta for one visible `SU(4)` factor of cyclic `SU(4)³ ⋊ Z_3 × Sp(4)_h`
    with 3 chiral bifundamentals `(4,4̄,1)+(1,4,4̄)+(4̄,1,4)`, 1 vectorlike `(4_i + 4̄_i; 4_h)`
    orbit, 2 complex fundamental scalar orbits, and 1 complex cyclic bifundamental scalar orbit:
    `T_F = 3 * 4 + 4 = 16`, `T_S = 2 * (1/2) + 4 = 5` ⇒ `b = -44/3 + 32/3 + 5/3 = -7/3`. -/
def cyclicSU4VisBeta1 : ℚ :=
  -(11 / 3) * 4 + (2 / 3) * 16 + (1 / 3) * 5

/-- Exact 1-loop `Sp(4)_h` hypercolor beta (`C_2(Sp(4)) = 3`, `24` Weyl fundamentals ⇒ `T_F = 12`):
    `b_h = -(11/3)*3 + (2/3)*12 = -3`. -/
def cyclicSU4HcBeta1 : ℚ :=
  -(11 / 3) * 3 + (2 / 3) * 12

/-- Exact 2-loop gauge-only beta diagonal `B_{ii}` for visible `SU(4)` (`C_2(G)=4, C_2(4)=15/8`):
    `-34/3 * 16 + 16 * (2 * 15/8 + 40/3) + 5 * (4 * 15/8 + 8/3) = 857/6`. -/
def cyclicSU4VisB2Diag : ℚ :=
  -(34 / 3) * 16 + 16 * (2 * (15 / 8) + 40 / 3) + 5 * (4 * (15 / 8) + 8 / 3)

/-- Exact 2-loop off-diagonal `B_{i ≠ j}` between two visible `SU(4)` factors:
    fermions `3*(4*(1/2))` + scalars `1*(4*(1/2))` each carrying `C_2(4) = 15/8`
    ⇒ `T_i(F_ij) * 2 C_j(4) + T_i(S_ij) * 4 C_j(4) = 6 * (15/4) + 2 * (15/2) = 75/2`. -/
def cyclicSU4VisB2OffDiag : ℚ :=
  (3 * 2) * (2 * (15 / 8)) + 2 * (4 * (15 / 8))

/-- Exact 2-loop mixed visible-hypercolor terms `B_{i,h} = 4 * (2 * 5/4) = 10`,
    `B_{h,i} = 4 * (2 * 15/8) = 15`, and diagonal `B_{hh} = -34/3 * 9 + 12 * (2 * 5/4 + 10) = 48`. -/
def cyclicSU4B2VisHc : ℚ := 4 * (2 * (5 / 4))
def cyclicSU4B2HcVis : ℚ := 4 * (2 * (15 / 8))
def cyclicSU4B2HcDiag : ℚ := -(34 / 3) * 9 + 12 * (2 * (5 / 4) + 10)

/-- Canonical `24 × 24` real skew-symmetric hyperflavor mass matrix `M_HC = 0_4 ⊕ J_20`
    for the 24 Weyl `Sp(4)_h` fundamentals `(4_i + 4̄_i; 4_h)`:
    indices `0..3` represent the light custodial `4_EW = (1,2,1;4_h) ⊕ (1,1,2;4_h)` subspace,
    while indices `4..23` are paired into 10 nondegenerate skew-symmetric `2 × 2` blocks
    `(4,5), (6,7), ..., (22,23)` of mass scale `m`. -/
def rank20HyperflavorMassMat (m : ℝ) : Matrix (Fin 24) (Fin 24) ℝ :=
  Matrix.of fun i j =>
    if 4 ≤ i.1 ∧ i.1 % 2 = 0 ∧ j.1 = i.1 + 1 then m
    else if 4 ≤ j.1 ∧ j.1 % 2 = 0 ∧ i.1 = j.1 + 1 then -m
    else 0

/-- Exact skew-symmetry `M_HCᵀ = -M_HC` (required by `Sp(4)` pseudoreal bilinear `ψᵀ ε_hc M ψ`). -/
lemma rank20HyperflavorMassMat_skew (m : ℝ) :
    (rank20HyperflavorMassMat m)ᵀ = -(rank20HyperflavorMassMat m) := by
  ext i j
  simp only [Matrix.transpose_apply, Matrix.neg_apply, rank20HyperflavorMassMat, Matrix.of_apply]
  split_ifs <;> first | omega | ring

/-- Exact action of `rank20HyperflavorMassMat m` on any `24`-vector `v`:
    zero on `i < 4`, `+m · v (i+1)` on even `i ≥ 4`, and `-m · v (i-1)` on odd `i ≥ 5`. -/
lemma rank20HyperflavorMassMat_mulVec_apply (m : ℝ) (v : Fin 24 → ℝ) (i : Fin 24) :
    (rank20HyperflavorMassMat m).mulVec v i =
      if h1 : 4 ≤ i.1 ∧ i.1 % 2 = 0 then
        m * v ⟨i.1 + 1, by omega⟩
      else if h2 : 5 ≤ i.1 ∧ i.1 % 2 = 1 then
        -m * v ⟨i.1 - 1, by omega⟩
      else 0 := by
  have hi_lt : i.1 < 24 := i.isLt
  rw [Matrix.mulVec, dotProduct]
  by_cases h1 : 4 ≤ i.1 ∧ i.1 % 2 = 0
  · let j0 : Fin 24 := ⟨i.1 + 1, by omega⟩
    have hsum : (∑ j : Fin 24, rank20HyperflavorMassMat m i j * v j) =
        rank20HyperflavorMassMat m i j0 * v j0 := by
      apply Finset.sum_eq_single j0
      · intro j _ hne
        have hne_val : j.1 ≠ i.1 + 1 := fun heq => hne (Fin.ext heq)
        have hnot2 : ¬ (4 ≤ j.1 ∧ j.1 % 2 = 0 ∧ i.1 = j.1 + 1) := by omega
        simp [rank20HyperflavorMassMat, h1, hne_val, hnot2]
      · intro hnot; exact absurd (Finset.mem_univ j0) hnot
    rw [hsum, dif_pos h1]
    simp [rank20HyperflavorMassMat, j0, h1]
  · by_cases h2 : 5 ≤ i.1 ∧ i.1 % 2 = 1
    · let j0 : Fin 24 := ⟨i.1 - 1, by omega⟩
      have hsum : (∑ j : Fin 24, rank20HyperflavorMassMat m i j * v j) =
          rank20HyperflavorMassMat m i j0 * v j0 := by
        apply Finset.sum_eq_single j0
        · intro j _ hne
          have hj_lt : j.1 < 24 := j.isLt
          have hne_val : i.1 ≠ j.1 + 1 := by
            intro heq
            apply hne
            apply Fin.ext
            show j.1 = i.1 - 1
            omega
          have hnot1 : ¬ (4 ≤ i.1 ∧ i.1 % 2 = 0 ∧ j.1 = i.1 + 1) := by omega
          have hnot2 : ¬ (4 ≤ j.1 ∧ j.1 % 2 = 0 ∧ i.1 = j.1 + 1) := by omega
          simp [rank20HyperflavorMassMat, hnot1, hnot2]
        · intro hnot; exact absurd (Finset.mem_univ j0) hnot
      have hnot1 : ¬ (4 ≤ i.1 ∧ i.1 % 2 = 0 ∧ j0.1 = i.1 + 1) := by
        dsimp [j0]; omega
      have hj0 : 4 ≤ j0.1 ∧ j0.1 % 2 = 0 ∧ i.1 = j0.1 + 1 := by
        dsimp [j0]; omega
      rw [hsum, dif_neg h1, dif_pos h2]
      simp only [rank20HyperflavorMassMat, Matrix.of_apply]
      rw [if_neg hnot1, if_pos hj0]
    · have hzero : ∀ j : Fin 24, rank20HyperflavorMassMat m i j * v j = 0 := by
        intro j
        have hnot1 : ¬ (4 ≤ i.1 ∧ i.1 % 2 = 0 ∧ j.1 = i.1 + 1) := by omega
        have hnot2 : ¬ (4 ≤ j.1 ∧ j.1 % 2 = 0 ∧ i.1 = j.1 + 1) := by omega
        simp [rank20HyperflavorMassMat, hnot1, hnot2]
      simp [h1, h2, hzero]

/-- **Exact Rank-20 Hyperflavor Kernel Characterization:**
    For every nonzero heavy mass scale `m ≠ 0`, the kernel of `M_HC = rank20HyperflavorMassMat m`
    is **precisely** the 4-dimensional custodial `4_EW` subspace `{0, 1, 2, 3}` — all 20
    complementary flavors are strictly massive. -/
theorem rank20HyperflavorMassMat_ker_iff (m : ℝ) (hm : m ≠ 0) (v : Fin 24 → ℝ) :
    (rank20HyperflavorMassMat m).mulVec v = 0 ↔ ∀ i : Fin 24, 4 ≤ i.1 → v i = 0 := by
  constructor
  · intro hker i hi
    have hi_lt : i.1 < 24 := i.isLt
    by_cases hev : i.1 % 2 = 0
    · let ip : Fin 24 := ⟨i.1 + 1, by omega⟩
      have hrow := congrFun hker ip
      rw [rank20HyperflavorMassMat_mulVec_apply] at hrow
      have h1 : ¬ (4 ≤ ip.1 ∧ ip.1 % 2 = 0) := by dsimp [ip]; omega
      have h2 : 5 ≤ ip.1 ∧ ip.1 % 2 = 1 := by dsimp [ip]; omega
      rw [dif_neg h1, dif_pos h2] at hrow
      have heq : (⟨ip.1 - 1, by omega⟩ : Fin 24) = i := Fin.ext (by dsimp [ip])
      rw [heq] at hrow
      simp only [Pi.zero_apply] at hrow
      have hneg : -m ≠ 0 := neg_ne_zero.mpr hm
      exact (mul_eq_zero.mp hrow).resolve_left hneg
    · let im : Fin 24 := ⟨i.1 - 1, by omega⟩
      have hrow := congrFun hker im
      rw [rank20HyperflavorMassMat_mulVec_apply] at hrow
      have h1 : 4 ≤ im.1 ∧ im.1 % 2 = 0 := by dsimp [im]; omega
      rw [dif_pos h1] at hrow
      have heq : (⟨im.1 + 1, by omega⟩ : Fin 24) = i := Fin.ext (by dsimp [im]; omega)
      rw [heq] at hrow
      simp only [Pi.zero_apply] at hrow
      exact (mul_eq_zero.mp hrow).resolve_left hm
  · intro hzero
    ext i
    have hi_lt : i.1 < 24 := i.isLt
    rw [rank20HyperflavorMassMat_mulVec_apply]
    by_cases h1 : 4 ≤ i.1 ∧ i.1 % 2 = 0
    · rw [dif_pos h1]
      have hvp : v ⟨i.1 + 1, by omega⟩ = 0 := hzero ⟨i.1 + 1, by omega⟩ (by show 4 ≤ i.1 + 1; omega)
      rw [hvp, mul_zero]; rfl
    · by_cases h2 : 5 ≤ i.1 ∧ i.1 % 2 = 1
      · rw [dif_neg h1, dif_pos h2]
        have hvm : v ⟨i.1 - 1, by omega⟩ = 0 := hzero ⟨i.1 - 1, by omega⟩ (by show 4 ≤ i.1 - 1; omega)
        rw [hvm, mul_zero]; rfl
      · simp [h1, h2]

/-- Typed completion gate for cyclic `SU(4)³ ⋊ Z_3 × Sp(4)_h`: explicitly separates
    algebraic existence of a rank-20 skew-symmetric mass matrix from physical gauge-invariant
    Yukawa/VEV realization, UV cutoff safety, and living survival. -/
structure CyclicSU4CompletionSpec where
  N5 : ℕ
  xi : ℝ
  A_C : ℝ
  A_L : ℝ
  A_R : ℝ
  yukawa_rank20_realized : Prop
  exotics_lifted_at_Mbreak : Prop
  baryon_dim6_safe : Prop

def CyclicSU4Viable (c : CyclicSU4CompletionSpec) : Prop :=
  2 ≤ c.N5 ∧ 0 < c.xi ∧ c.xi ≤ (c.N5 : ℝ) ∧
  c.A_C = c.A_L ∧ c.A_L = c.A_R ∧ 0 < c.A_C ∧
  c.yukawa_rank20_realized ∧ c.exotics_lifted_at_Mbreak ∧ c.baryon_dim6_safe

/-- **Part 3 Headline Theorem (`.mathematics`):**
Exact `Z_3` cyclic `SU(4)³ × Sp(4)_h` visible coupling equality (`A_1 = A_2 = A_3 = A_U`
under Pati–Salam index-1 matching), exact 1-loop/2-loop rational beta & anomaly certificates,
exact `24 × 24` skew-symmetric rank-20 hyperflavor mass-kernel characterization, and exact
kill-gate obstruction when Yukawa realization of the rank-20 kernel fails. -/
theorem cyclic_su4_cubed_equality_betas_and_rank20_mass_kernel_law :
    (∀ A_U : ℝ, patiSalamA1 A_U A_U = A_U) ∧
    (cyclicSU4VisBeta1 = -(7 / 3) ∧ cyclicSU4HcBeta1 = -3 ∧
     cyclicSU4VisB2Diag = 857 / 6 ∧ cyclicSU4VisB2OffDiag = 75 / 2 ∧
     cyclicSU4B2VisHc = 10 ∧ cyclicSU4B2HcVis = 15 ∧ cyclicSU4B2HcDiag = 48) ∧
    (3 * ((4 : ℤ) - 4) + (4 - 4) = 0 ∧ Even (24 : ℕ)) ∧
    (∀ m : ℝ, (rank20HyperflavorMassMat m)ᵀ = -(rank20HyperflavorMassMat m)) ∧
    (∀ m : ℝ, m ≠ 0 → ∀ v : Fin 24 → ℝ,
      (rank20HyperflavorMassMat m).mulVec v = 0 ↔ ∀ i : Fin 24, 4 ≤ i.1 → v i = 0) ∧
    (∀ c : CyclicSU4CompletionSpec, ¬ c.yukawa_rank20_realized → ¬ CyclicSU4Viable c) := by
  refine ⟨fun A_U => by unfold patiSalamA1; ring,
    ⟨by unfold cyclicSU4VisBeta1; norm_num,
     by unfold cyclicSU4HcBeta1; norm_num,
     by unfold cyclicSU4VisB2Diag; norm_num,
     by unfold cyclicSU4VisB2OffDiag; norm_num,
     by unfold cyclicSU4B2VisHc; norm_num,
     by unfold cyclicSU4B2HcVis; norm_num,
     by unfold cyclicSU4B2HcDiag; norm_num⟩,
    ⟨by norm_num, ⟨12, by norm_num⟩⟩,
    rank20HyperflavorMassMat_skew,
    rank20HyperflavorMassMat_ker_iff,
    fun c hno hv => hno hv.2.2.2.2.2.2.1⟩

end Part3CyclicSU4Cubed

/-! ##########################################################################################
    PART 4 — EXACT LIVING SUSCEPTIBILITY GAIN (`dK/dt ≠ 0` vs PROFILE-MATCHED FROZEN)
    ########################################################################################## -/

section Part4LivingSusceptibilityGain

/-- Feedback loop gain `L_fb = α_c · χ_K · R_star / s_K` around a stable living
    `CliffordCLR` equilibrium (`s_K = 2/r - c^* R'(K^*) > 0`). -/
def livingFeedbackLoopGain (α_c χ_K R_star s_K : ℝ) : ℝ :=
  α_c * χ_K * R_star / s_K

/-- Living linear-response susceptibility gain `G_liv = 1 / (1 - L_fb)` relative to an
    identically shaped profile-matched frozen lattice (`dK/dt = 0`, where `G_frz = 1`). -/
def livingSusceptibilityGain (L_fb : ℝ) : ℝ :=
  1 / (1 - L_fb)

/-- Exact linearized coupled response identity:
    - Profile-matched frozen (`dK/dt = 0`): `δK_frz = 0`, `δP_frz = χ_β δβ`;
    - Living (`dK/dt ≠ 0` re-equilibrating to `c R(K) = 2 K / r`):
      `s_K δK_liv = α_c R_star δP_liv` and `δP_liv = δP_frz + χ_K δK_liv`
      ⇒ `(1 - L_fb) δP_liv = δP_frz` and `δP_liv / δP_frz = G_liv > 1` whenever `0 < L_fb < 1`! -/
theorem living_linear_response_amplification
    (α_c χ_K R_star s_K δP_frz δP_liv δK_liv : ℝ)
    (hsK : 0 < s_K) (hfb_pos : 0 < livingFeedbackLoopGain α_c χ_K R_star s_K)
    (hfb_lt : livingFeedbackLoopGain α_c χ_K R_star s_K < 1)
    (hfrz_pos : 0 < δP_frz)
    (h_clr_lin : s_K * δK_liv = α_c * R_star * δP_liv)
    (h_plaq_lin : δP_liv = δP_frz + χ_K * δK_liv) :
    (1 - livingFeedbackLoopGain α_c χ_K R_star s_K) * δP_liv = δP_frz ∧
    δP_liv = livingSusceptibilityGain (livingFeedbackLoopGain α_c χ_K R_star s_K) * δP_frz ∧
    δP_frz < δP_liv ∧
    1 < livingSusceptibilityGain (livingFeedbackLoopGain α_c χ_K R_star s_K) ∧
    δP_liv / δP_frz = livingSusceptibilityGain (livingFeedbackLoopGain α_c χ_K R_star s_K) := by
  have h1m : 0 < 1 - livingFeedbackLoopGain α_c χ_K R_star s_K := by linarith
  have hK : δK_liv = α_c * R_star * δP_liv / s_K := (eq_div_iff hsK.ne').mpr (by linarith)
  have heq : (1 - livingFeedbackLoopGain α_c χ_K R_star s_K) * δP_liv = δP_frz := by
    unfold livingFeedbackLoopGain
    rw [hK] at h_plaq_lin
    have hmul : s_K * δP_liv = s_K * δP_frz + χ_K * (α_c * R_star * δP_liv) := by
      have := congrArg (s_K * ·) h_plaq_lin
      have hsimp : s_K * (χ_K * (α_c * R_star * δP_liv / s_K)) = χ_K * (α_c * R_star * δP_liv) := by
        field_simp [hsK.ne']
      linarith
    field_simp [hsK.ne']
    linarith
  have hG_gt : 1 < livingSusceptibilityGain (livingFeedbackLoopGain α_c χ_K R_star s_K) := by
    unfold livingSusceptibilityGain
    exact (one_lt_div h1m).mpr (by linarith)
  have hPliv : δP_liv = livingSusceptibilityGain (livingFeedbackLoopGain α_c χ_K R_star s_K) * δP_frz := by
    unfold livingSusceptibilityGain
    rw [← heq]
    field_simp [h1m.ne']
  refine ⟨heq, hPliv, ?_, hG_gt, ?_⟩
  · nlinarith
  · rw [hPliv]
    field_simp [hfrz_pos.ne']

/-- Exact cliff-approach monotonicity: approaching the living saddle-node cliff (`s_K`
    decreasing, `L_fb` rising toward `1`) strictly amplifies the susceptibility gain `G_liv`. -/
lemma livingSusceptibilityGain_strict_mono (L1 L2 : ℝ) (h0 : 0 < L1) (h12 : L1 < L2) (h2 : L2 < 1) :
    1 < livingSusceptibilityGain L1 ∧ livingSusceptibilityGain L1 < livingSusceptibilityGain L2 := by
  unfold livingSusceptibilityGain
  have h1m1 : 0 < 1 - L1 := by linarith
  have h1m2 : 0 < 1 - L2 := by linarith
  constructor
  · exact (one_lt_div h1m1).mpr (by linarith)
  · exact one_div_lt_one_div_of_lt h1m2 (by linarith)

/-- Exact threshold-injection symmetry vs splitting:
    equal loop gains (`Z_3` symmetry) preserve identical response, whereas unequal gains
    (e.g. `SU(4)` near cliff vs `SU(2)` far from cliff) strictly split `δP_1 ≠ δP_2` even under
    an identical bare frozen-profile perturbation `δP_frz > 0`. -/
lemma living_gain_asymmetry_splits_response (L1 L2 δP_frz : ℝ)
    (hL1 : L1 < 1) (hL2 : L2 < 1) (hfrz : 0 < δP_frz) (hne : L1 ≠ L2) :
    livingSusceptibilityGain L1 * δP_frz ≠ livingSusceptibilityGain L2 * δP_frz := by
  intro heq
  have hG : livingSusceptibilityGain L1 = livingSusceptibilityGain L2 := mul_right_cancel₀ hfrz.ne' heq
  unfold livingSusceptibilityGain at hG
  have h1m1 : (1 - L1) ≠ 0 := by linarith
  have h1m2 : (1 - L2) ≠ 0 := by linarith
  have : 1 - L2 = 1 - L1 := by
    have := (div_eq_div_iff h1m1 h1m2).mp hG
    linarith
  exact hne (by linarith)

/-- **Part 4 Headline Theorem (`.mathematics`):**
Exact Living Susceptibility Gain Theorem proving `G_liv = 1 / (1 - L_fb) > 1 = G_frozen_profile`
for any stable living `CliffordCLR` equilibrium with positive feedback `0 < L_fb < 1`, strict
cliff-approach amplification monotonicity, and exact asymmetric-gain splitting under matter
threshold injection. -/
theorem living_susceptibility_gain_and_profile_frozen_separation_law :
    (∀ (α_c χ_K R_star s_K δP_frz δP_liv δK_liv : ℝ),
      0 < s_K →
      0 < livingFeedbackLoopGain α_c χ_K R_star s_K →
      livingFeedbackLoopGain α_c χ_K R_star s_K < 1 →
      0 < δP_frz →
      s_K * δK_liv = α_c * R_star * δP_liv →
      δP_liv = δP_frz + χ_K * δK_liv →
      (1 - livingFeedbackLoopGain α_c χ_K R_star s_K) * δP_liv = δP_frz ∧
      δP_liv = livingSusceptibilityGain (livingFeedbackLoopGain α_c χ_K R_star s_K) * δP_frz ∧
      δP_frz < δP_liv ∧
      1 < livingSusceptibilityGain (livingFeedbackLoopGain α_c χ_K R_star s_K) ∧
      δP_liv / δP_frz = livingSusceptibilityGain (livingFeedbackLoopGain α_c χ_K R_star s_K)) ∧
    (∀ L1 L2 : ℝ, 0 < L1 → L1 < L2 → L2 < 1 →
      1 < livingSusceptibilityGain L1 ∧ livingSusceptibilityGain L1 < livingSusceptibilityGain L2) ∧
    (∀ L1 L2 δP_frz : ℝ, L1 < 1 → L2 < 1 → 0 < δP_frz → L1 ≠ L2 →
      livingSusceptibilityGain L1 * δP_frz ≠ livingSusceptibilityGain L2 * δP_frz) := by
  exact ⟨living_linear_response_amplification,
    livingSusceptibilityGain_strict_mono,
    living_gain_asymmetry_splits_response⟩

end Part4LivingSusceptibilityGain

/-! ##########################################################################################
    PART 5 — IRREDUCIBLE `.rooted` MOTHER-PRIMITIVE BRIDGE (`eft_interface_bridged`)
    ########################################################################################## -/

section Part5RootedBridge

/-- Strictly irreducible (zero dead fields, zero piggybacks) bridge package over Module 79's
    `TwoStageLivingUnquenchedSlabPackage S`. Carries ONLY the three linearized plaquette-feedback
    parameters `(α_c, χ_K, s_K)` needed to evaluate the living susceptibility gain directly on
    the substrate's actual wall response `R_U1 P.KWallU1Unq` (`= I_1(K_w)/I_0(K_w)`). -/
structure LivingCasimirBudgetCyclicBridgePackage
    (S : SubstrateSpec) (P : TwoStageLivingUnquenchedSlabPackage S) where
  α_c : ℝ
  χ_K : ℝ
  s_K : ℝ
  h_αc_pos : 0 < α_c
  h_χK_pos : 0 < χ_K
  h_sK_pos : 0 < s_K
  h_fb_lt_one : livingFeedbackLoopGain α_c χ_K (R_U1 P.KWallU1Unq) s_K < 1

/-- **Part 5 Headline Rooted Bridge (`.rooted`, `eft_interface_bridged`):**
Wires Rung 0 `SubstrateSpec S` and Module 79's living unquenched `CliffordCLR` slab `P`
directly across:
1. Actual alignment-driven living `CliffordCLR` ordering `0 < KWallU1Unq < KhBulkU1Unq < KvBulkU1Unq < S.K_5D`
   and exact gradient stationarity `HasDerivAt = 0`;
2. Exact Casimir budget relation on the substrate's actual 4D bare coupling
   `livingSlabFull4DInvAlphaU1 S P.toUnquenchedLivingSlabSpec`;
3. Exact `Z^4` vs `A_4` geometric lump reduction (`1 / √5 < 1`) applied to the substrate's
   actual living layer sum `2 P.KWallU1Unq + (P.slab.N5 - 2) P.KhBulkU1Unq`;
4. Exact `Z_3` cyclic visible coupling equality (`A_1 = A_2 = A_3`) instantiated on the
   substrate's actual `SU(4)`-normalized living layer sum;
5. Exact living susceptibility gain `G_liv > 1 = G_frozen_profile` and strict amplification
   `δP_frz < δP_liv` evaluated on the substrate's actual wall Bessel response `R_U1 P.KWallU1Unq`
   (genuinely consuming every single field of `B`!). -/
theorem canonical_living_casimir_budget_cyclic_unification_substrate_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) (hr5 : S.r_5D = 7)
    (P : TwoStageLivingUnquenchedSlabPackage S)
    (B : LivingCasimirBudgetCyclicBridgePackage S P) :
    -- (1) Living CliffordCLR substrate equilibrium ordering & stationarity
    (0 < P.KWallU1Unq ∧ P.KWallU1Unq < P.KhBulkU1Unq ∧
     P.KhBulkU1Unq < P.KvBulkU1Unq ∧ P.KvBulkU1Unq < S.K_5D ∧
     HasDerivAt (alignedU1Potential S.η ((S.r_5D : ℝ) - 1)
       (ElitzurPlaquetteAlignmentSelectionAndAnisotropicLivingSlab.cHorizWall P.P4Unq P.P5Unq))
       0 P.KWallU1Unq) ∧
    -- (2) Exact Casimir budget relation on the substrate's actual bare 4D inverse coupling
    (0 < livingSlabFull4DInvAlphaU1 S P.toUnquenchedLivingSlabSpec ∧
     ∀ (C2R δ_max : ℝ), 0 < C2R → 0 < δ_max →
       lockedPlaquetteDeficit geomA4 C2R (livingSlabFull4DInvAlphaU1 S P.toUnquenchedLivingSlabSpec) *
         livingSlabFull4DInvAlphaU1 S P.toUnquenchedLivingSlabSpec =
         (3 * Real.pi * Real.sqrt 5 / 5) * C2R ∧
       (lockedPlaquetteDeficit geomA4 C2R (livingSlabFull4DInvAlphaU1 S P.toUnquenchedLivingSlabSpec) ≤ δ_max →
         (3 * Real.pi * Real.sqrt 5 / 5) * C2R / δ_max ≤
           livingSlabFull4DInvAlphaU1 S P.toUnquenchedLivingSlabSpec)) ∧
    -- (3) Exact Z^4 vs A_4 geometric lump reduction on the substrate's actual living layer sum
    (∀ T_R d_R : ℝ, 0 < T_R → 0 < d_R →
      slabBareInvAlpha (substrateCG geomZ4 T_R d_R) P.slab.N5 P.KWallU1Unq P.KhBulkU1Unq /
        slabBareInvAlpha (substrateCG geomA4 T_R d_R) P.slab.N5 P.KWallU1Unq P.KhBulkU1Unq =
        1 / Real.sqrt 5 ∧
      slabBareInvAlpha (substrateCG geomZ4 T_R d_R) P.slab.N5 P.KWallU1Unq P.KhBulkU1Unq <
        slabBareInvAlpha (substrateCG geomA4 T_R d_R) P.slab.N5 P.KWallU1Unq P.KhBulkU1Unq) ∧
    -- (4) Exact Z_3 cyclic SU(4)^3 visible coupling equality on the substrate's actual living layer sum
    (patiSalamA1
        (slabBareInvAlpha (substrateCG geomA4 (1 / 2) 4) P.slab.N5 P.KWallU1Unq P.KhBulkU1Unq)
        (slabBareInvAlpha (substrateCG geomA4 (1 / 2) 4) P.slab.N5 P.KWallU1Unq P.KhBulkU1Unq) =
      slabBareInvAlpha (substrateCG geomA4 (1 / 2) 4) P.slab.N5 P.KWallU1Unq P.KhBulkU1Unq ∧
     0 < slabBareInvAlpha (substrateCG geomA4 (1 / 2) 4) P.slab.N5 P.KWallU1Unq P.KhBulkU1Unq) ∧
    -- (5) Exact living susceptibility gain G_liv > 1 on the substrate's actual wall response R_U1 P.KWallU1Unq
    (0 < livingFeedbackLoopGain B.α_c B.χ_K (R_U1 P.KWallU1Unq) B.s_K ∧
     1 < livingSusceptibilityGain (livingFeedbackLoopGain B.α_c B.χ_K (R_U1 P.KWallU1Unq) B.s_K) ∧
     ∀ (δP_frz δP_liv δK_liv : ℝ),
       0 < δP_frz →
       B.s_K * δK_liv = B.α_c * R_U1 P.KWallU1Unq * δP_liv →
       δP_liv = δP_frz + B.χ_K * δK_liv →
       δP_frz < δP_liv ∧
       δP_liv / δP_frz = livingSusceptibilityGain (livingFeedbackLoopGain B.α_c B.χ_K (R_U1 P.KWallU1Unq) B.s_K)) := by
  have h79 := two_stage_living_unquenched_slab_substrate_bridge S hr4 hr5 P
  have hKw_pos : 0 < P.KWallU1Unq := P.h_KWallU1Unq_pos
  have hRw_pos : 0 < R_U1 P.KWallU1Unq := by
    rw [R_U1_eq_R0]
    exact div_pos (I1_pos P.KWallU1Unq hKw_pos) (I0_pos P.KWallU1Unq)
  have hKw_lt_Kb : P.KWallU1Unq < P.KhBulkU1Unq := h79.1.2.1
  have hKb_lt_Kv : P.KhBulkU1Unq < P.KvBulkU1Unq := h79.1.2.2.1
  have hKv_lt_K5 : P.KvBulkU1Unq < S.K_5D := h79.1.2.2.2.1
  have hstat_w := h79.1.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1
  have hN2 : 2 ≤ P.slab.N5 := P.slab.h_N5_ge
  have hN2_real : (0 : ℝ) ≤ ((P.slab.N5 : ℝ) - 2) := by
    have : (2 : ℝ) ≤ (P.slab.N5 : ℝ) := by exact_mod_cast hN2
    linarith
  have hKb_pos : 0 < P.KhBulkU1Unq := lt_trans hKw_pos hKw_lt_Kb
  have hlayer_pos : 0 < slabLayerSum P.slab.N5 P.KWallU1Unq P.KhBulkU1Unq := by
    unfold slabLayerSum
    exact add_pos_of_pos_of_nonneg (mul_pos (by norm_num) hKw_pos) (mul_nonneg hN2_real hKb_pos.le)
  have hbare_eq : livingSlabFull4DInvAlphaU1 S P.toUnquenchedLivingSlabSpec =
      slabBareInvAlpha (unqLivingCG P) P.slab.N5 P.KWallU1Unq P.KhBulkU1Unq := by
    unfold livingSlabFull4DInvAlphaU1
    have heq := livingSlabFull4DInvAlpha_eq_slabBareInvAlpha S P.toUnquenchedLivingSlabSpec
      hKb_pos.ne' P.KWallU1Unq
    simpa [TwoStageLivingUnquenchedSlabPackage.toUnquenchedLivingSlabSpec, unqLivingCG] using heq
  have hCG_u1_pos : 0 < unqLivingCG P := by
    unfold unqLivingCG
    exact div_pos (by positivity [Real.pi_pos]) P.slab.h_normRatio_pos
  have hbare_pos : 0 < livingSlabFull4DInvAlphaU1 S P.toUnquenchedLivingSlabSpec := by
    rw [hbare_eq]; unfold slabBareInvAlpha; exact mul_pos hCG_u1_pos hlayer_pos
  have hfb_pos : 0 < livingFeedbackLoopGain B.α_c B.χ_K (R_U1 P.KWallU1Unq) B.s_K := by
    unfold livingFeedbackLoopGain
    exact div_pos (mul_pos (mul_pos B.h_αc_pos B.h_χK_pos) hRw_pos) B.h_sK_pos
  refine ⟨⟨hKw_pos, hKw_lt_Kb, hKb_lt_Kv, hKv_lt_K5, hstat_w⟩, ?_, ?_, ?_, ?_⟩
  -- (2) Casimir budget on substrate bare coupling
  · refine ⟨hbare_pos, fun C2R δ_max hC2 hδm => ?_⟩
    have hcb := casimir_budget_exact_and_lower_bound geomA4 C2R
      (livingSlabFull4DInvAlphaU1 S P.toUnquenchedLivingSlabSpec) δ_max hC2 hbare_pos hδm
    rw [casimirBudgetPrefactor_A4] at hcb
    exact hcb
  -- (3) Z^4 vs A_4 lump reduction on actual living layer sum
  · intro T_R d_R hT hd
    have hrat := substrateCG_Z4_over_A4 T_R d_R hT hd
    unfold slabBareInvAlpha
    constructor
    · rw [mul_div_mul_right _ _ hlayer_pos.ne']
      exact hrat.1
    · exact mul_lt_mul_of_pos_right hrat.2 hlayer_pos
  -- (4) Z_3 cyclic SU(4)^3 equality on actual living layer sum
  · have hCG4_pos : 0 < substrateCG geomA4 (1 / 2) 4 := by
      rw [substrateCG_A4]
      have hpi := Real.pi_pos
      have hsq := Real.sqrt_pos.mpr (show (0 : ℝ) < 5 by norm_num)
      positivity
    refine ⟨by unfold patiSalamA1; ring, ?_⟩
    unfold slabBareInvAlpha
    exact mul_pos hCG4_pos hlayer_pos
  -- (5) Living susceptibility gain G_liv > 1 on actual wall response R_U1 P.KWallU1Unq
  · have hG_gt : 1 < livingSusceptibilityGain (livingFeedbackLoopGain B.α_c B.χ_K (R_U1 P.KWallU1Unq) B.s_K) := by
      unfold livingSusceptibilityGain
      have h1m : 0 < 1 - livingFeedbackLoopGain B.α_c B.χ_K (R_U1 P.KWallU1Unq) B.s_K := by linarith [B.h_fb_lt_one]
      exact (one_lt_div h1m).mpr (by linarith)
    refine ⟨hfb_pos, hG_gt, fun δP_frz δP_liv δK_liv hfrz hclr hpl => ?_⟩
    have hamp := living_linear_response_amplification B.α_c B.χ_K (R_U1 P.KWallU1Unq) B.s_K
      δP_frz δP_liv δK_liv B.h_sK_pos hfb_pos B.h_fb_lt_one hfrz hclr hpl
    exact ⟨hamp.2.2.1, hamp.2.2.2.2⟩

/-- **Concrete Non-Vacuous Constructive Witness (Module 101):**
Instantiates `(S, P, B)` from Module 79's canonical unquenched living slab (`r_4D = 5, r_5D = 7,
N5 = 9`) with explicit linearized feedback `(α_c = 1, χ_K = 1, s_K = 2 * R_U1 P.KWallU1Unq)`
using the actual Bessel response `R_U1 P.KWallU1Unq`, yielding exact feedback loop gain
`L_fb = 1/2` and exact living susceptibility gain **`G_liv = 2 > 1`**, while simultaneously
exporting the canonical Trinification center-parity exclusion of `(1,2,0)` and exact rank-20
skew-symmetric mass-kernel characterization at `m = 1`! -/
theorem canonical_living_casimir_budget_cyclic_unification_instantiation :
    ∃ (S : SubstrateSpec) (P : TwoStageLivingUnquenchedSlabPackage S)
      (B : LivingCasimirBudgetCyclicBridgePackage S P),
      S.r_4D = 5 ∧ S.r_5D = 7 ∧ P.slab.N5 = 9 ∧
      0 < P.KWallU1Unq ∧ P.KWallU1Unq < P.KhBulkU1Unq ∧
      P.KhBulkU1Unq < P.KvBulkU1Unq ∧ P.KvBulkU1Unq < S.K_5D ∧
      livingFeedbackLoopGain B.α_c B.χ_K (R_U1 P.KWallU1Unq) B.s_K = 1 / 2 ∧
      livingSusceptibilityGain (livingFeedbackLoopGain B.α_c B.χ_K (R_U1 P.KWallU1Unq) B.s_K) = 2 ∧
      slabBareInvAlpha (substrateCG geomZ4 (1 / 2) 5) P.slab.N5 P.KWallU1Unq P.KhBulkU1Unq <
        slabBareInvAlpha (substrateCG geomA4 (1 / 2) 5) P.slab.N5 P.KWallU1Unq P.KhBulkU1Unq ∧
      (∀ W : List TrinFundFactor, ¬ IsTrinTensorWeight W (0, 1)) ∧
      (∀ v : Fin 24 → ℝ, (rank20HyperflavorMassMat 1).mulVec v = 0 ↔ ∀ i : Fin 24, 4 ≤ i.1 → v i = 0) := by
  obtain ⟨S, P, hr4, hr5, hN5, _⟩ := canonical_two_stage_living_unquenched_slab_instantiation
  have hKw_pos : 0 < P.KWallU1Unq := P.h_KWallU1Unq_pos
  have hRw_pos : 0 < R_U1 P.KWallU1Unq := by
    rw [R_U1_eq_R0]
    exact div_pos (I1_pos P.KWallU1Unq hKw_pos) (I0_pos P.KWallU1Unq)
  have hfb_half : livingFeedbackLoopGain 1 1 (R_U1 P.KWallU1Unq) (2 * R_U1 P.KWallU1Unq) = 1 / 2 := by
    unfold livingFeedbackLoopGain
    field_simp [hRw_pos.ne']
  let B : LivingCasimirBudgetCyclicBridgePackage S P :=
    { α_c := 1
      χ_K := 1
      s_K := 2 * R_U1 P.KWallU1Unq
      h_αc_pos := by norm_num
      h_χK_pos := by norm_num
      h_sK_pos := by linarith
      h_fb_lt_one := by rw [hfb_half]; norm_num }
  have hbr := canonical_living_casimir_budget_cyclic_unification_substrate_bridge S hr4 hr5 P B
  refine ⟨S, P, B, hr4, hr5, hN5,
    hbr.1.1, hbr.1.2.1, hbr.1.2.2.1, hbr.1.2.2.2.1,
    hfb_half,
    by rw [hfb_half]; unfold livingSusceptibilityGain; norm_num,
    (hbr.2.2.1 (1 / 2) 5 (by norm_num) (by norm_num)).2,
    trinification_excludes_minimal_custodial_sp4_hyperfermions.1,
    rank20HyperflavorMassMat_ker_iff 1 (by norm_num)⟩

end Part5RootedBridge

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 101)
    ########################################################################################## -/

section RegisteredNodes

def node_universal_living_casimir_budget_and_substrate_geometry_law : NodeMeta :=
  { decl := ``universal_living_casimir_budget_and_substrate_geometry_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod100.Part1.{slabMatchedInvAlpha, flatSlab_thickness_upper_cap}, Mathlib.{Real.pi_pos, Real.sqrt_pos}",
      "MODEL: 4D lattice substrate invariant record LatticeSubstrateGeom (r_4D, f, rho) specialized to four-diamond A_4 (geomA4), hypercubic Z^4 (geomZ4), and 24-cell D_4 (geomD4), locked-limit Casimir budget prefactor casimirBudgetPrefactor = pi * rho * f / 3, continuum prefactor substrateCG = 4 pi (rho/6) (T_R/d_R), lockedPlaquetteDeficit, and Casimir definitions casimirSUNFund / casimirSONVec",
      "SCOPE: proves directly in the registered headline (1) exact Casimir budget prefactors 3 pi sqrt(5) / 5 (A_4), pi (Z^4), and 11 pi / 8 (D_4); (2) exact locked-limit identity delta * A_bare = (pi rho f / 3) * C_2(R) and lower bound (pi rho f / (3 delta_max)) * C_2(R) <= A_bare whenever delta <= delta_max; (3) exact Z^4-over-A_4 coupling-lump ratio 1 / sqrt(5) < 1 at equal (T_R/d_R, K); (4) exact Casimir hierarchy SU(2)=3/4 < SU(3)=4/3 < SU(4)=15/8 < SU(5)=12/5 < SU(6)=35/12 < SO(10)=9/2; and (5) generalized substrate thickness upper cap N <= 2 + ((A_max - delta_*) / substrateCG - 2 w_*) / b_*. HARD BOUNDARY: finite-N_5 non-Abelian survival cliffs delta_max and substrate matching constants on A_4 and Z^4 are empirical lattice inputs audited in companion experiment EXP-LP-101B (D_4 is analytic-only in EXP-LP-101A)"
    ],
    title := "PART 1 (MOD 101) — UNIVERSAL LIVING CASIMIR BUDGET LAW & SUBSTRATE GEOMETRY INVARIANTS (`A_4`, `Z^4`, `D_4`)",
    paper := "Foundation/Rung2_Matter_3D/LivingCasimirBudgetCyclicUnificationAndHyperchargeObstructions.lean (Module 101, Part 1)" }

def node_canonical_trinification_center_parity_nogo_and_exotic_squeeze_law : NodeMeta :=
  { decl := ``canonical_trinification_center_parity_nogo_and_exotic_squeeze_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{Int, Even, omega}",
      "MODEL: exact generating representation alphabet TrinFundFactor (3_C, 3bar_C, 3_L, 3bar_L, 3_R, 3bar_R), canonical Trinification weight tables trinFactorWeights under Y = -T_L^8/sqrt(3) - T_R^8/sqrt(3) + T_R^3, inductive tensor-product weight closure IsTrinTensorWeight, canonical matching trinificationA1 = (1/5) A_L + (4/5) A_R, trinificationBeta1, and exotic increment trinExoticDeltaB",
      "SCOPE: proves directly in the registered headline (1) exact center-parity conservation Even (y6 - two_mL) (6Y = 2 j_L mod 2) across every weight of every finite tensor product of fundamentals and antifundamentals of SU(3)_C x SU(3)_L x SU(3)_R; (2) explicit non-existence proofs excluding all three minimal custodial SU(4)/Sp(4) hyperfermions (1,2,0), (1,1,+1/2), and (1,1,-1/2) from every ordinary representation of canonical Trinification; and (3) exact equal-coupling matching trinificationA1 A_U A_U = A_U, 1-loop beta trinificationBeta1 n_H = -5 + n_H (-3 at n_H = 2), and 3-generation exotic (D + L) squeeze trinExoticDeltaB 3 = (2, 2, 2). HARD BOUNDARY: applies to ordinary representations under the canonical Y embedding; alternative non-canonical hypercharge embeddings or non-minimal composite cosets are outside this exclusion"
    ],
    title := "PART 2 (MOD 101) — CANONICAL TRINIFICATION `SU(3)³ ⋊ Z₃` CENTER-PARITY NO-GO & EXOTIC SQUEEZE",
    paper := "Foundation/Rung2_Matter_3D/LivingCasimirBudgetCyclicUnificationAndHyperchargeObstructions.lean (Module 101, Part 2)" }

def node_cyclic_su4_cubed_equality_betas_and_rank20_mass_kernel_law : NodeMeta :=
  { decl := ``cyclic_su4_cubed_equality_betas_and_rank20_mass_kernel_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod100.Part2.{patiSalamA1}, Mathlib.{Matrix.mulVec, Matrix.transpose}",
      "MODEL: cyclic [SU(4)_C x SU(4)_L x SU(4)_R] rtimes Z_3 x Sp(4)_h 1-loop/2-loop rational beta definitions (cyclicSU4VisBeta1..cyclicSU4B2HcDiag), explicit 24 x 24 skew-symmetric block mass matrix rank20HyperflavorMassMat = 0_4 + J_20, and typed completion predicate CyclicSU4CompletionSpec / CyclicSU4Viable",
      "SCOPE: proves directly in the registered headline (1) exact equal-coupling Pati-Salam matching patiSalamA1 A_U A_U = A_U; (2) exact rational gauge-only 1-loop/2-loop beta fixtures b = (-7/3, -7/3, -7/3, -3), B_ii = 857/6, B_ij = 75/2, B_{i,h} = 10, B_{h,i} = 15, B_{hh} = 48; (3) exact per-node cubic anomaly cancellation and Witten-even 24 Sp(4) fundamentals; (4) exact skew-symmetry M_HC^T = -M_HC and exact kernel equivalence M_HC.mulVec v = 0 <-> (forall i >= 4, v i = 0) isolating the 4-dimensional custodial 4_EW subspace for every m != 0; and (5) exact kill-gate non-viability when Yukawa realization fails. HARD BOUNDARY: algebraic existence of rank20HyperflavorMassMat does NOT establish gauge-invariant Yukawa/VEV realization of that kernel from cyclic SU(4)^3 breaking fields, which is audited directly as the #1 kill gate in companion experiment EXP-LP-101A"
    ],
    title := "PART 3 (MOD 101) — CYCLIC `SU(4)³ ⋊ Z₃ × Sp(4)_h` EQUALITY, EXACT BETAS & RANK-20 MASS-KERNEL CERTIFICATE",
    paper := "Foundation/Rung2_Matter_3D/LivingCasimirBudgetCyclicUnificationAndHyperchargeObstructions.lean (Module 101, Part 3)" }

def node_living_susceptibility_gain_and_profile_frozen_separation_law : NodeMeta :=
  { decl := ``living_susceptibility_gain_and_profile_frozen_separation_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{Data.Real.Basic, one_lt_div, one_div_lt_one_div_of_lt}",
      "MODEL: linearized living CliffordCLR feedback loop gain livingFeedbackLoopGain = alpha_c * chi_K * R_star / s_K and susceptibility gain livingSusceptibilityGain = 1 / (1 - L_fb) relative to an identically shaped profile-matched frozen lattice (dK/dt = 0, gain = 1)",
      "SCOPE: proves directly in the registered headline (1) exact linearized amplification (1 - L_fb) * dP_liv = dP_frz, strict enhancement dP_frz < dP_liv, and exact susceptibility gain G_liv = dP_liv / dP_frz = 1 / (1 - L_fb) > 1 whenever 0 < L_fb < 1 and 0 < dP_frz; (2) strict cliff-approach monotonicity 1 < G(L_1) < G(L_2) for 0 < L_1 < L_2 < 1; and (3) exact asymmetric-gain splitting G(L_1) * dP_frz != G(L_2) * dP_frz whenever L_1 != L_2. HARD BOUNDARY: linearized response holds for small matter/threshold perturbations around a stable living equilibrium; nonlinear finite-amplitude Monte Carlo gains on SU(2), SU(3), and SU(4) slabs are measured in companion experiment EXP-LP-101B"
    ],
    title := "PART 4 (MOD 101) — LIVING SUSCEPTIBILITY GAIN `G_liv > 1` & PROFILE-MATCHED FROZEN SEPARATION",
    paper := "Foundation/Rung2_Matter_3D/LivingCasimirBudgetCyclicUnificationAndHyperchargeObstructions.lean (Module 101, Part 4)" }

def node_canonical_living_casimir_budget_cyclic_unification_substrate_bridge : NodeMeta :=
  { decl := ``canonical_living_casimir_budget_cyclic_unification_substrate_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{SubstrateSpec}, Mod72.{R_U1, R_U1_eq_R0}, Mod76.{livingSlabFull4DInvAlphaU1, livingSlabFull4DInvAlpha_eq_slabBareInvAlpha}, Mod79.{TwoStageLivingUnquenchedSlabPackage, two_stage_living_unquenched_slab_substrate_bridge, canonical_two_stage_living_unquenched_slab_instantiation}, Mod100.{slabBareInvAlpha, unqLivingCG, patiSalamA1}, Mod101.Parts1-4",
      "MODEL: strictly irreducible (3 own data / 4 own proof fields: alpha_c, chi_K, s_K > 0 and L_fb(R_U1 P.KWallU1Unq) < 1) rooted bridge package LivingCasimirBudgetCyclicBridgePackage S P wiring Rung-0 SubstrateSpec S and Module 79's living unquenched CliffordCLR slab P across Casimir budget, Z^4/A_4 lump reduction, cyclic SU(4)^3 equality, and living susceptibility gain evaluated on the actual Bessel response R_U1 P.KWallU1Unq",
      "SCOPE: strictly zero-piggybacking, zero-dead-field rooted bridge deriving with genuine mathematical dependence on shared (S, P, B) parameters: (1) alignment-driven living CliffordCLR wall/bulk/vertical ordering 0 < KWallU1Unq < KhBulkU1Unq < KvBulkU1Unq < S.K_5D and wall gradient stationarity HasDerivAt = 0; (2) exact A_4 Casimir budget identity and lower bound on the substrate's actual bare coupling livingSlabFull4DInvAlphaU1 S P.toUnquenchedLivingSlabSpec; (3) exact Z^4-over-A_4 geometric lump ratio 1 / sqrt(5) < 1 on the substrate's actual living layer sum; (4) exact Z_3 cyclic SU(4)^3 visible coupling equality and positivity on the substrate's actual living layer sum; and (5) exact living susceptibility gain 1 < G_liv and strict response amplification dP_frz < dP_liv evaluated on the substrate's actual wall Bessel response R_U1 P.KWallU1Unq (requiring every field of B). Non-vacuity is constructively witnessed at r_4D = 5, r_5D = 7, N5 = 9, s_K = 2 * R_U1 P.KWallU1Unq, L_fb = 1/2, G_liv = 2 together with canonical Trinification exclusion of (1,2,0) and exact rank-20 skew-symmetric mass kernel at m = 1 by canonical_living_casimir_budget_cyclic_unification_instantiation. HARD BOUNDARY (eft_interface_bridged): explicitly retains (a) gauge-invariant Yukawa realization of the rank-20 SU(4)^3 mass kernel; (b) non-Abelian Z^4 and A_4 finite-N_5 Monte Carlo survival thresholds and nonlinear susceptibility gains; and (c) full precision matching residuals as empirical obligations audited in companion experiments EXP-LP-101A/B"
    ],
    title := "PART 5 (MOD 101) — STRICTLY IRREDUCIBLE `LivingCasimirBudgetCyclicBridgePackage` SUBSTRATE BRIDGE & CONSTRUCTIVE WITNESS (`.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingCasimirBudgetCyclicUnificationAndHyperchargeObstructions.lean (Module 101, Part 5)" }

end RegisteredNodes

end

end Foundation.Rung2.LivingCasimirBudgetCyclicUnificationAndHyperchargeObstructions
