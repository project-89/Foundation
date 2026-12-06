/-
Rung 2 (matter / 3D) — EXACT 4D CAUSAL DYNAMICAL TRIANGULATIONS (`S¹ × S³`) COMBINATORIAL
REDUCTION & CAUSAL MOVES, `6 × 6` CAYLEY–MENGER `(4,1)`/`(3,2)` 4-SIMPLEX VOLUMES & `α_E > 7/12`
WICK-ROTATION THRESHOLD, MACROSCOPIC 4D DE SITTER `S⁴` VOLUME PROFILE & MINISUPERSPACE
EULER–LAGRANGE STATIONARITY, AND COHERENCE-CAPITAL PHASE SEPARATION (`256 / (45 π²)`) (Module 50).

Formalizes four substantive, non-tautological pillars of 4D Causal Dynamical Triangulations (CDT)
and Wick-rotated Regge geometry:

1. **Part 1 — Exact 4D CDT (`S¹ × S³`) 10-Count Combinatorial Reduction, Even-Parity Theorem,
   Exact Causal Move Algebra & Linear AJL Action Equivalence (`root := .mathematics`):**
   - 9-field causal face vector `CDT4FVector` (`N0, N1_SL, N1_TL, N2_SL, N2_TL, N3_SL, N3_TL,
     N4_41, N4_32 : ℤ`, with total `N4 = N4_41 + N4_32` giving the 10 counts) projecting via
     `toFVector4` onto `Mod48.FVector4`;
   - Closed foliated `S¹ × S³` combinatorial predicate `IsClosedCDT4`: spatial `S³`
     Dehn–Sommerville (`N2_SL = 2 N3_SL`, `χ(S³) = N0 - N1_SL + N2_SL - N3_SL = 0`), foliation
     capping (`N4_41 = 2 N3_SL`), and total 4D Dehn–Sommerville + `S¹ × S³` Euler
     (`ds1`, `ds2`, `euler4 = 0`);
   - `cdt4_three_param_reduction_and_parity`: proves exact even-parity of BOTH causal 4-simplex
     classes (`Even N4_41 ∧ Even N4_32 ∧ Even (N4_41 + N4_32)`) and exact reduction of all 6
     dependent counts to `(N0, N4_41, N4_32)`;
   - Concrete strictly-positive two-minimal-`∂Δ⁴`-slice (`N0 = 10, N3_SL = 10`) `S¹ × S³`
     `f`-vector witness `minimalCDT4Witness` (`N0 = 10, N1_SL = 20, N1_TL = 25, N2_SL = 20,
     N2_TL = 60, N3_SL = 10, N3_TL = 65, N4_41 = 20, N4_32 = 10`, total `N4 = 30`);
   - All 7 canonical 4D CDT causal moves `CDT4Move` (`m28, m82, m46, m64, m24, m42, m33`) and
     arbitrary finite move sequences `applyCDT4MoveSeq`: proves invariance of `IsClosedCDT4`,
     `euler4 = 0`, `ds1`, `ds2`, and even-parity, plus exact inverse cancellation;
   - `cdt4_linear_action_reduction`: proves every linear Regge–Einstein action in
     `(N0, N2_SL, N2_TL, N4_41, N4_32)` collapses uniquely to the 3-parameter
     Ambjørn–Jurkiewicz–Loll action `S_CDT κ0 κ4 Δ v`, reducing at `Δ = 0` to `-κ0 N0 + κ4 N4`.
   - **HARD BOUNDARY:** Certifies exact causal `f`-vector combinatorics, parity, move-transition
     arithmetic, and linear action reduction only (`applyCDT4Move` formalizes exact `f`-vector
     transitions, NOT geometric simplicial surgery on foliated 4-complexes, ergodicity of CDT
     moves, or dynamical Monte Carlo Markov chains).

2. **Part 2 — Exact `6 × 6` Cayley–Menger 4-Simplex Volumes for `(4,1)` & `(3,2)` Simplices and
   Exact `α_E > 7/12` Wick-Rotation Threshold (`root := .mathematics`):**
   - First-principles `6 × 6` Cayley–Menger matrix `cayleyMenger5` on squared edge-length
     functions `edgeSq41 αE` and `edgeSq32 αE`;
   - Direct `Matrix.det` proofs via exact unit lower-triangular LU elimination (pure algebraic proof,
     no kernel-bypassing reflection):
     **`(cayleyMenger5 (edgeSq41 αE)).det = -(8 * αE - 3)`** and
     **`(cayleyMenger5 (edgeSq32 αE)).det = -(12 * αE - 7)`**, yielding exact squared 4-volumes
     `volSq41 αE = (8 * αE - 3) / 9216` and `volSq32 αE = (12 * αE - 7) / 9216`, unifying at
     `αE = 1` to the regular Euclidean 4-simplex volume `√5 / 96`;
   - Proves the sharp Euclidean positivity threshold `0 < volSq41 αE ∧ 0 < volSq32 αE ↔ 7/12 < αE`,
     universal Lorentzian positivity (`∀ α > 0`, both `volSq41 (-α) < 0` and `volSq32 (-α) < 0`
     with strictly positive Lorentzian 4-volumes `√(8α + 3)/96` and `√(12α + 7)/96`), and
     both-half-plane complex branch-point avoidance in `ℂ`
     (`∀ z : ℂ, z.im ≠ 0 → 8z - 3 ≠ 0 ∧ 12z - 7 ≠ 0`), instantiated explicitly along the physical
     AJL Wick-rotation arc `wickArc r φ = -r * exp(-i φ)` (`φ = 0 ↦ -r` Lorentzian, `φ = π ↦ +r`
     Euclidean, landing in the Euclidean positivity region when `7/12 < r`, traversing the upper
     half-plane `Im α_E = r sin φ > 0`, equivalently AJL's convergent lower half-plane
     `Im α < 0` in `α = -α_E`, for `φ ∈ (0, π)`).
   - **HARD BOUNDARY:** Certifies exact `6 × 6` Cayley–Menger 4-simplex determinants, squared
     volumes, Euclidean/Lorentzian positivity thresholds, and complex off-real-axis
     branch-point avoidance only; does NOT formalize full complex contour integration of all
     Regge dihedral-angle terms or non-perturbative Lorentzian-to-Euclidean path-integral
     equivalence.

3. **Part 3 — Exact Macroscopic 4D de Sitter `S⁴` Volume Profile `V₃(τ) = 2π² R³ cos³(τ/R)`,
   `d_H = 4` Hausdorff Scaling & Minisuperspace Euler–Lagrange Stationarity
   (`root := .mathematics`):**
   - Exact FTC evaluation `integral_cos_cube` (`∫_{-π/2}^{π/2} cos³ u du = 4/3`) and
     `deSitter_total_4volume` (`∫_{-πR/2}^{πR/2} deSitterV3 R τ dτ = (8/3) π² R⁴` for all `R > 0`);
   - Exact `d_H = 4` scaling identities `T_ext⁴ = (3/8) π² V₄` (time extent `∝ V₄^{1/4}`) and
     `V_{3,max}⁴ = (27/32) π² V₄³` (peak spatial 3-volume `∝ V₄^{3/4}`);
   - Exact continuum CDT minisuperspace Euler–Lagrange stationarity
     `deSitter_minisuperspace_euler_lagrange`: via explicit `HasDerivAt`, proves
     `(V τ)^(-2/3) = 1 / (a cos(τ/R))²` and
     `d/dτ (2 V'/V) + (V'/V)² - (ω_dS / 3) (V τ)^(-2/3) + lam_dS = 0` identically on
     `(-πR/2, πR/2)` for `V(τ) = (a cos(τ/R))³` (`a > 0, R > 0`, `ω_dS = 9 a² / R²`,
     `lam_dS = 9 / R²`), bridged directly to the round `S⁴` profile `deSitterV3 R` via
     `deSitterV3_eq_cube_form` and instantiated explicitly in
     `deSitterV3_minisuperspace_euler_lagrange` with `R`-independent
     `ω_S4 = 9 (2π²)^{2/3}`.
   - **HARD BOUNDARY:** Certifies exact continuum `S⁴` volume integrals, `d_H = 4` scaling
     identities, and classical minisuperspace Euler–Lagrange stationarity only; does NOT prove
     non-perturbative path-integral convergence or dynamical emergence of `S⁴` from discrete CDT
     ensembles.

4. **Part 4 — Exact Analytical de Sitter Participation Ratio `256 / (45 π²)`, Phase-B
   Time-Collapse Suppression & Phase-A/C `Spine.clr` Separation (`root := .rooted` via
   `Foundation.Rung0.capital` & `Foundation.Rung0.Spine.clr`):**
   - Exact FTC evaluation `integral_cos_six` (`∫_{-π/2}^{π/2} cos⁶ u du = 5π / 16`), proving
     exact analytical 4D de Sitter participation ratio `prDeSitter4 = 256 / (45 π²)` with
     kernel-certified strict enclosure `1/2 < prDeSitter4 < 3/5`, plus exact `R`-invariance of
     the continuous participation ratio of `deSitterV3 R`;
   - `cdt_coherence_capital_phase_separation` (rooted directly to `Foundation.Rung0.capital` and
     `Foundation.Rung0.Spine.clr`):
     1. **Phase-B Time-Collapse Suppression:** single-slice condensate fraction `f = V(t₀)/∑ V > 0`
        forces `prVert V ≤ 1 / (T f²)` and diverging log-capital penalty
        `-log(capital I_phi (prVert V)) ≥ log(T f²)` for any `I_phi ∈ (0, 1]`
        (with `prVert V < prDeSitter4` whenever `2 ≤ T f²`);
     2. **Phase-A Inter-Slice Decoupling Melting:** for any `η > 0` and subcritical inter-slice
        gain `0 < r_TL ≤ 4`, `∀ K > 0, Spine.clr η (1/r_TL) 0 K < 0`, uniquely selecting melted
        `K = 0` with `capital (R0 0) 0 = 0` and `capital (R0 0) (prVert V) = 0`;
     3. **Phase-C Coherent de Sitter Existence:** for any `η > 0` and supercritical inter-slice
        gain `4 < r_TL`, there exists `K* ∈ (0, r_TL / 2)` solving `Spine.clr η (1/r_TL) 0 K* = 0`
        with strictly positive inter-slice coherence `capital (R0 K*) K* > 0` AND strictly
        positive de Sitter capital `capital (R0 K*) prDeSitter4 > 0`.
   - **HARD BOUNDARY:** Certifies exact analytical `S⁴` participation ratio, discrete temporal-slice
     anti-collapse bounds, and single-coupling `Spine.clr` / `Capital.capital` phase separation
     only; does NOT constitute a non-perturbative proof of spectral-dimension flow `d_S → 4.00`
     or full CDT phase-diagram convergence.

HONEST STATUS: `proven`, 4 registered Rung-2 `NodeMeta` records (`Parts 1, 2, 3` `root := .mathematics`,
`Part 4` `root := .rooted`; completely kernel-certified with zero placeholders, zero custom
axioms, zero warnings, zero compiler option overrides, and zero global instances; strictly standard
Lean logical foundations `[propext, Classical.choice, Quot.sound]`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.Capital
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung2_Matter_3D.SimplexProjectorAndLiquidCrystalGravity
import Foundation.Rung2_Matter_3D.FourDimPachnerInvariantsAndCapitalAntiCollapse

namespace Foundation.Rung2.FourDimCausalTriangulationsAndWickReggeAction

open Foundation.Meta
open Foundation.Rung0 (capital)
open Foundation.Rung0.Spine (clr)
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
  (clr_supercritical_ordered_equilibrium_exists)
open Foundation.Rung2.FourDimPachnerInvariantsAndCapitalAntiCollapse
  (FVector4 euler4 ds1 ds2 dehn_sommerville_N2_formula prVert prVert_singular_hub_upper_bound
   clr_subcritical_melted_unique clr_supercritical_positive_capital)

/-! ## Part 1 — Exact 4D CDT (`S¹ × S³`) 10-Count Combinatorial Reduction,
Even-Parity Theorem & Exact Causal Moves (`root := .mathematics`) -/

section CDT4CombinatoricsAndMoves

/-- 10-count causal face vector of a foliated 4D CDT triangulation (`N0`, spacelike/timelike
edges, triangles, tetrahedra, and `(4,1)+(1,4)` vs `(3,2)+(2,3)` 4-simplices, with total
`N4 = N4_41 + N4_32`). -/
structure CDT4FVector where
  N0 : ℤ
  N1_SL : ℤ
  N1_TL : ℤ
  N2_SL : ℤ
  N2_TL : ℤ
  N3_SL : ℤ
  N3_TL : ℤ
  N4_41 : ℤ
  N4_32 : ℤ
  deriving DecidableEq, Repr

/-- Project a causal 4D CDT face vector to its unfoliated total `Mod48.FVector4`. -/
def CDT4FVector.toFVector4 (v : CDT4FVector) : FVector4 where
  N0 := v.N0
  N1 := v.N1_SL + v.N1_TL
  N2 := v.N2_SL + v.N2_TL
  N3 := v.N3_SL + v.N3_TL
  N4 := v.N4_41 + v.N4_32

/-- Exact combinatorial conditions for a closed foliated `S¹ × S³` 4D CDT triangulation:
spatial `S³` Dehn–Sommerville (`N2_SL = 2 N3_SL` and `χ(S³) = 0`), foliation capping
(`N4_41 = 2 N3_SL`), and total 4D Dehn–Sommerville + `S¹ × S³` Euler (`ds1`, `ds2`,
`euler4 = 0`). -/
def IsClosedCDT4 (v : CDT4FVector) : Prop :=
  v.N2_SL = 2 * v.N3_SL ∧
  v.N0 - v.N1_SL + v.N2_SL - v.N3_SL = 0 ∧
  v.N4_41 = 2 * v.N3_SL ∧
  ds1 v.toFVector4 ∧
  ds2 v.toFVector4 ∧
  euler4 v.toFVector4 = 0

/-- **Exact 3-Parameter Reduction & Even-Parity Theorem:**
for ANY `v : CDT4FVector` satisfying `IsClosedCDT4 v`, BOTH causal 4-simplex counts `N4_41`
and `N4_32` (and hence total `N4 = N4_41 + N4_32`) are necessarily even, and ALL 6 remaining
face counts are uniquely determined by `(v.N0, v.N4_41, v.N4_32)`. -/
theorem cdt4_three_param_reduction_and_parity (v : CDT4FVector) (hv : IsClosedCDT4 v) :
    Even v.N4_41 ∧
    Even v.N4_32 ∧
    Even (v.N4_41 + v.N4_32) ∧
    2 * v.N3_SL = v.N4_41 ∧
    v.N2_SL = v.N4_41 ∧
    v.N2_TL = 2 * v.N0 + v.N4_41 + 2 * v.N4_32 ∧
    2 * v.N1_SL = 2 * v.N0 + v.N4_41 ∧
    2 * v.N1_TL = 4 * v.N0 + v.N4_32 ∧
    2 * v.N3_TL = 4 * v.N4_41 + 5 * v.N4_32 := by
  rcases hv with ⟨hSL_ds, hSL_chi, hcap, hds1, hds2, heul⟩
  have hN2_tot := dehn_sommerville_N2_formula v.toFVector4 hds1 hds2
  rw [heul] at hN2_tot
  simp only [CDT4FVector.toFVector4, ds1, ds2, euler4] at hds1 hds2 heul hN2_tot
  have hN3SL : 2 * v.N3_SL = v.N4_41 := by linarith
  have hN2SL : v.N2_SL = v.N4_41 := by linarith
  have hN2TL : v.N2_TL = 2 * v.N0 + v.N4_41 + 2 * v.N4_32 := by linarith
  have hN1SL : 2 * v.N1_SL = 2 * v.N0 + v.N4_41 := by linarith
  have hN1TL : 2 * v.N1_TL = 4 * v.N0 + v.N4_32 := by linarith
  have hN3TL : 2 * v.N3_TL = 4 * v.N4_41 + 5 * v.N4_32 := by linarith
  have hev41 : Even v.N4_41 := ⟨v.N3_SL, by omega⟩
  have hev32 : Even v.N4_32 := ⟨v.N3_TL - 2 * v.N4_41 - 2 * v.N4_32, by omega⟩
  have hevTot : Even (v.N4_41 + v.N4_32) := hev41.add hev32
  exact ⟨hev41, hev32, hevTot, hN3SL, hN2SL, hN2TL, hN1SL, hN1TL, hN3TL⟩

/-- Concrete strictly-positive two-minimal-`∂Δ⁴`-slice (`N0 = 10, N3_SL = 10`) `S¹ × S³`
CDT4 `f`-vector witness (`N0 = 10, N4_41 = 20, N4_32 = 10`, total `N4 = 30`; non-vacuity witness
rather than an algebraic minimum over all `IsClosedCDT4`). -/
def minimalCDT4Witness : CDT4FVector where
  N0 := 10
  N1_SL := 20
  N1_TL := 25
  N2_SL := 20
  N2_TL := 60
  N3_SL := 10
  N3_TL := 65
  N4_41 := 20
  N4_32 := 10

theorem minimalCDT4Witness_valid :
    IsClosedCDT4 minimalCDT4Witness ∧
    0 < minimalCDT4Witness.N0 ∧
    0 < minimalCDT4Witness.N1_SL ∧
    0 < minimalCDT4Witness.N1_TL ∧
    0 < minimalCDT4Witness.N2_SL ∧
    0 < minimalCDT4Witness.N2_TL ∧
    0 < minimalCDT4Witness.N3_SL ∧
    0 < minimalCDT4Witness.N3_TL ∧
    0 < minimalCDT4Witness.N4_41 ∧
    0 < minimalCDT4Witness.N4_32 ∧
    minimalCDT4Witness.toFVector4.N4 = 30 := by
  refine ⟨⟨by decide, by decide, by decide, ?_, ?_, ?_⟩,
    by decide, by decide, by decide, by decide, by decide, by decide, by decide,
    by decide, by decide, by decide⟩
  · unfold ds1 CDT4FVector.toFVector4 minimalCDT4Witness; norm_num
  · unfold ds2 CDT4FVector.toFVector4 minimalCDT4Witness; norm_num
  · unfold euler4 CDT4FVector.toFVector4 minimalCDT4Witness; norm_num

/-- The 7 canonical 4D CDT ergodic moves: `(2,8)`, `(8,2)`, `(4,6)`, `(6,4)`, `(2,4)`, `(4,2)`,
and `(3,3)`. -/
inductive CDT4Move where
  | m28
  | m82
  | m46
  | m64
  | m24
  | m42
  | m33
  deriving DecidableEq, Repr

/-- Exact 9-component `Δv` transition vector for each of the 7 canonical 4D CDT moves. -/
def cdt4MoveDelta : CDT4Move → CDT4FVector
  | .m28 => ⟨1, 4, 2, 6, 8, 3, 12, 6, 0⟩
  | .m82 => ⟨-1, -4, -2, -6, -8, -3, -12, -6, 0⟩
  | .m46 => ⟨0, 1, 0, 2, 2, 1, 4, 2, 0⟩
  | .m64 => ⟨0, -1, 0, -2, -2, -1, -4, -2, 0⟩
  | .m24 => ⟨0, 0, 1, 0, 4, 0, 5, 0, 2⟩
  | .m42 => ⟨0, 0, -1, 0, -4, 0, -5, 0, -2⟩
  | .m33 => ⟨0, 0, 0, 0, 0, 0, 0, 0, 0⟩

/-- Apply one 4D CDT causal move to a causal face vector. -/
def applyCDT4Move (m : CDT4Move) (v : CDT4FVector) : CDT4FVector :=
  let d := cdt4MoveDelta m
  ⟨v.N0 + d.N0, v.N1_SL + d.N1_SL, v.N1_TL + d.N1_TL, v.N2_SL + d.N2_SL, v.N2_TL + d.N2_TL,
   v.N3_SL + d.N3_SL, v.N3_TL + d.N3_TL, v.N4_41 + d.N4_41, v.N4_32 + d.N4_32⟩

/-- Apply an arbitrary finite sequence of 4D CDT causal moves (left-to-right). -/
def applyCDT4MoveSeq (ms : List CDT4Move) (v : CDT4FVector) : CDT4FVector :=
  ms.foldl (fun acc m => applyCDT4Move m acc) v

/-- Exact inverse move involution (`m28 ↔ m82`, `m46 ↔ m64`, `m24 ↔ m42`, `m33 ↔ m33`). -/
def invCDT4Move : CDT4Move → CDT4Move
  | .m28 => .m82
  | .m82 => .m28
  | .m46 => .m64
  | .m64 => .m46
  | .m24 => .m42
  | .m42 => .m24
  | .m33 => .m33

lemma applyCDT4Move_preserves_closed (m : CDT4Move) (v : CDT4FVector) :
    IsClosedCDT4 (applyCDT4Move m v) ↔ IsClosedCDT4 v := by
  cases m <;>
    simp only [IsClosedCDT4, applyCDT4Move, cdt4MoveDelta, CDT4FVector.toFVector4,
      ds1, ds2, euler4] <;>
    constructor <;>
    rintro ⟨h1, h2, h3, h4, h5, h6⟩ <;>
    exact ⟨by linarith, by linarith, by linarith, by linarith, by linarith, by linarith⟩

lemma applyCDT4Move_inv_left (m : CDT4Move) (v : CDT4FVector) :
    applyCDT4Move (invCDT4Move m) (applyCDT4Move m v) = v := by
  cases m <;> cases v <;> simp [applyCDT4Move, invCDT4Move, cdt4MoveDelta]

lemma applyCDT4Move_inv_right (m : CDT4Move) (v : CDT4FVector) :
    applyCDT4Move m (applyCDT4Move (invCDT4Move m) v) = v := by
  cases m <;> cases v <;> simp [applyCDT4Move, invCDT4Move, cdt4MoveDelta]

/-- Arbitrary finite sequences of the 7 4D CDT moves preserve `IsClosedCDT4`, `euler4 = 0`,
`ds1`, `ds2`, and even-parity of both causal 4-simplex classes. -/
theorem applyCDT4MoveSeq_preserves_closed (ms : List CDT4Move) (v : CDT4FVector) :
    (IsClosedCDT4 (applyCDT4MoveSeq ms v) ↔ IsClosedCDT4 v) ∧
    (IsClosedCDT4 v →
      euler4 (applyCDT4MoveSeq ms v).toFVector4 = 0 ∧
      ds1 (applyCDT4MoveSeq ms v).toFVector4 ∧
      ds2 (applyCDT4MoveSeq ms v).toFVector4 ∧
      Even (applyCDT4MoveSeq ms v).N4_41 ∧
      Even (applyCDT4MoveSeq ms v).N4_32) := by
  have hiff : ∀ (l : List CDT4Move) (w : CDT4FVector),
      IsClosedCDT4 (applyCDT4MoveSeq l w) ↔ IsClosedCDT4 w := by
    intro l
    induction l with
    | nil => intro w; rfl
    | cons m rest ih =>
        intro w
        simp only [applyCDT4MoveSeq, List.foldl_cons]
        exact (ih (applyCDT4Move m w)).trans (applyCDT4Move_preserves_closed m w)
  refine ⟨hiff ms v, fun hv => ?_⟩
  have hcl : IsClosedCDT4 (applyCDT4MoveSeq ms v) := (hiff ms v).mpr hv
  have hred := cdt4_three_param_reduction_and_parity (applyCDT4MoveSeq ms v) hcl
  exact ⟨hcl.2.2.2.2.2, hcl.2.2.2.1, hcl.2.2.2.2.1, hred.1, hred.2.1⟩

/-- General 5-term linear Regge–Einstein action in `(N0, N2_SL, N2_TL, N4_41, N4_32)`. -/
def S_regge_lin (c0 c2SL c2TL c41 c32 : ℝ) (v : CDT4FVector) : ℝ :=
  c0 * (v.N0 : ℝ) + c2SL * (v.N2_SL : ℝ) + c2TL * (v.N2_TL : ℝ) +
    c41 * (v.N4_41 : ℝ) + c32 * (v.N4_32 : ℝ)

/-- Canonical 3-parameter Ambjørn–Jurkiewicz–Loll (AJL) 4D CDT action:
`S_CDT κ0 κ4 Δ v = -(κ0 + 6 Δ) N0 + κ4 (N4_41 + N4_32) + Δ (2 N4_41 + N4_32)`. -/
def S_CDT (κ0 κ4 Δ : ℝ) (v : CDT4FVector) : ℝ :=
  -(κ0 + 6 * Δ) * (v.N0 : ℝ) +
    κ4 * ((v.N4_41 : ℝ) + (v.N4_32 : ℝ)) +
    Δ * (2 * (v.N4_41 : ℝ) + (v.N4_32 : ℝ))

/-- **Exact Linear 4D CDT Action Equivalence & Parameter Uniqueness:**
on closed foliated `S¹ × S³` triangulations (`IsClosedCDT4 v`), EVERY 5-term linear
Regge–Einstein action `S_regge_lin c0 c2SL c2TL c41 c32` collapses UNIQUELY to
`S_CDT κ0 κ4 Δ`, and at the equilateral asymmetry point `Δ = 0` reduces identically to
`-κ0 * N0 + κ4 * (N4_41 + N4_32)`. -/
theorem cdt4_linear_action_reduction (c0 c2SL c2TL c41 c32 : ℝ) :
    (∃! p : ℝ × ℝ × ℝ,
      ∀ v : CDT4FVector, IsClosedCDT4 v →
        S_regge_lin c0 c2SL c2TL c41 c32 v = S_CDT p.1 p.2.1 p.2.2 v) ∧
    (let Δ := c2SL - c2TL + c41 - c32
     let κ4 := 3 * c2TL + 2 * c32 - c2SL - c41
     let κ0 := -c0 - 6 * c2SL + 4 * c2TL - 6 * c41 + 6 * c32
     ∀ v : CDT4FVector, IsClosedCDT4 v →
       S_regge_lin c0 c2SL c2TL c41 c32 v = S_CDT κ0 κ4 Δ v) ∧
    (∀ κ0 κ4 : ℝ, ∀ v : CDT4FVector,
      S_CDT κ0 κ4 0 v = -κ0 * (v.N0 : ℝ) + κ4 * ((v.N4_41 : ℝ) + (v.N4_32 : ℝ))) := by
  let Δ0 : ℝ := c2SL - c2TL + c41 - c32
  let κ40 : ℝ := 3 * c2TL + 2 * c32 - c2SL - c41
  let κ00 : ℝ := -c0 - 6 * c2SL + 4 * c2TL - 6 * c41 + 6 * c32
  have hex : ∀ v : CDT4FVector, IsClosedCDT4 v →
      S_regge_lin c0 c2SL c2TL c41 c32 v = S_CDT κ00 κ40 Δ0 v := by
    intro v hv
    have hred := cdt4_three_param_reduction_and_parity v hv
    have hN2SL : (v.N2_SL : ℝ) = (v.N4_41 : ℝ) := by exact_mod_cast hred.2.2.2.2.1
    have hN2TL : (v.N2_TL : ℝ) = 2 * (v.N0 : ℝ) + (v.N4_41 : ℝ) + 2 * (v.N4_32 : ℝ) := by
      exact_mod_cast hred.2.2.2.2.2.1
    simp only [S_regge_lin, S_CDT, hN2SL, hN2TL, κ00, κ40, Δ0]
    ring
  refine ⟨⟨(κ00, κ40, Δ0), hex, ?_⟩, hex, fun κ0 κ4 v => by simp only [S_CDT]; ring⟩
  rintro ⟨κ0', κ4', Δ'⟩ h'
  have hw0 : IsClosedCDT4 minimalCDT4Witness := minimalCDT4Witness_valid.1
  have hw28 : IsClosedCDT4 (applyCDT4Move .m28 minimalCDT4Witness) :=
    (applyCDT4Move_preserves_closed .m28 minimalCDT4Witness).mpr hw0
  have hw46 : IsClosedCDT4 (applyCDT4Move .m46 minimalCDT4Witness) :=
    (applyCDT4Move_preserves_closed .m46 minimalCDT4Witness).mpr hw0
  have hw24 : IsClosedCDT4 (applyCDT4Move .m24 minimalCDT4Witness) :=
    (applyCDT4Move_preserves_closed .m24 minimalCDT4Witness).mpr hw0
  have heq0 : S_CDT κ0' κ4' Δ' minimalCDT4Witness = S_CDT κ00 κ40 Δ0 minimalCDT4Witness :=
    (h' _ hw0).symm.trans (hex _ hw0)
  have heq28 : S_CDT κ0' κ4' Δ' (applyCDT4Move .m28 minimalCDT4Witness) =
      S_CDT κ00 κ40 Δ0 (applyCDT4Move .m28 minimalCDT4Witness) :=
    (h' _ hw28).symm.trans (hex _ hw28)
  have heq46 : S_CDT κ0' κ4' Δ' (applyCDT4Move .m46 minimalCDT4Witness) =
      S_CDT κ00 κ40 Δ0 (applyCDT4Move .m46 minimalCDT4Witness) :=
    (h' _ hw46).symm.trans (hex _ hw46)
  have heq24 : S_CDT κ0' κ4' Δ' (applyCDT4Move .m24 minimalCDT4Witness) =
      S_CDT κ00 κ40 Δ0 (applyCDT4Move .m24 minimalCDT4Witness) :=
    (h' _ hw24).symm.trans (hex _ hw24)
  simp only [S_CDT, applyCDT4Move, cdt4MoveDelta, minimalCDT4Witness] at heq0 heq28 heq46 heq24
  norm_num at heq0 heq28 heq46 heq24
  have hκ0 : κ0' = κ00 := by linarith
  have hκ4 : κ4' = κ40 := by linarith
  have hΔ : Δ' = Δ0 := by linarith
  exact Prod.ext hκ0 (Prod.ext hκ4 hΔ)

/-- **Part 1 Headline Theorem (Module 50):** Exact 4D CDT (`S¹ × S³`) 10-count combinatorial
reduction, even-parity of `(4,1)` and `(3,2)` 4-simplices, strictly-positive two-minimal-`∂Δ⁴`-slice
`S¹ × S³` witness, invariance and invertibility of all 7 canonical causal moves + arbitrary
sequences, and exact unique equivalence of linear Regge actions to the 3-parameter AJL action
`S_CDT`. -/
theorem four_dim_cdt_combinatorial_reduction_moves_and_action :
    (∀ v : CDT4FVector, IsClosedCDT4 v →
      Even v.N4_41 ∧ Even v.N4_32 ∧ Even (v.N4_41 + v.N4_32) ∧
      2 * v.N3_SL = v.N4_41 ∧
      v.N2_SL = v.N4_41 ∧
      v.N2_TL = 2 * v.N0 + v.N4_41 + 2 * v.N4_32 ∧
      2 * v.N1_SL = 2 * v.N0 + v.N4_41 ∧
      2 * v.N1_TL = 4 * v.N0 + v.N4_32 ∧
      2 * v.N3_TL = 4 * v.N4_41 + 5 * v.N4_32) ∧
    (IsClosedCDT4 minimalCDT4Witness ∧
      0 < minimalCDT4Witness.N0 ∧ 0 < minimalCDT4Witness.N1_SL ∧
      0 < minimalCDT4Witness.N1_TL ∧ 0 < minimalCDT4Witness.N2_SL ∧
      0 < minimalCDT4Witness.N2_TL ∧ 0 < minimalCDT4Witness.N3_SL ∧
      0 < minimalCDT4Witness.N3_TL ∧ 0 < minimalCDT4Witness.N4_41 ∧
      0 < minimalCDT4Witness.N4_32 ∧ minimalCDT4Witness.toFVector4.N4 = 30) ∧
    (∀ (m : CDT4Move) (v : CDT4FVector),
      applyCDT4Move (invCDT4Move m) (applyCDT4Move m v) = v ∧
      applyCDT4Move m (applyCDT4Move (invCDT4Move m) v) = v) ∧
    (∀ (ms : List CDT4Move) (v : CDT4FVector),
      (IsClosedCDT4 (applyCDT4MoveSeq ms v) ↔ IsClosedCDT4 v) ∧
      (IsClosedCDT4 v →
        euler4 (applyCDT4MoveSeq ms v).toFVector4 = 0 ∧
        ds1 (applyCDT4MoveSeq ms v).toFVector4 ∧
        ds2 (applyCDT4MoveSeq ms v).toFVector4 ∧
        Even (applyCDT4MoveSeq ms v).N4_41 ∧
        Even (applyCDT4MoveSeq ms v).N4_32)) ∧
    (∀ c0 c2SL c2TL c41 c32 : ℝ,
      (∃! p : ℝ × ℝ × ℝ,
        ∀ v : CDT4FVector, IsClosedCDT4 v →
          S_regge_lin c0 c2SL c2TL c41 c32 v = S_CDT p.1 p.2.1 p.2.2 v) ∧
      (∀ κ0 κ4 : ℝ, ∀ v : CDT4FVector,
        S_CDT κ0 κ4 0 v = -κ0 * (v.N0 : ℝ) + κ4 * ((v.N4_41 : ℝ) + (v.N4_32 : ℝ)))) :=
  ⟨cdt4_three_param_reduction_and_parity,
   minimalCDT4Witness_valid,
   fun m v => ⟨applyCDT4Move_inv_left m v, applyCDT4Move_inv_right m v⟩,
   applyCDT4MoveSeq_preserves_closed,
   fun c0 c2SL c2TL c41 c32 =>
     ⟨(cdt4_linear_action_reduction c0 c2SL c2TL c41 c32).1,
      (cdt4_linear_action_reduction c0 c2SL c2TL c41 c32).2.2⟩⟩

end CDT4CombinatoricsAndMoves

/-! ## Part 2 — Exact `6 × 6` Cayley–Menger 4-Simplex Volumes for `(4,1)` and `(3,2)` Simplices
& Exact `α_E > 7/12` Wick-Rotation Threshold (`root := .mathematics`) -/

section CayleyMengerWickReggeVolumes

/-- First-principles `6 × 6` Cayley–Menger matrix of a 4-simplex given pairwise squared edge
lengths `d2 : Fin 5 → Fin 5 → ℝ`. -/
def cayleyMenger5 (d2 : Fin 5 → Fin 5 → ℝ) : Matrix (Fin 6) (Fin 6) ℝ :=
  fun i j =>
    match hi : i.1, hj : j.1 with
    | 0, 0 => 0
    | 0, _ + 1 => 1
    | _ + 1, 0 => 1
    | a + 1, b + 1 =>
        d2 ⟨a, by have := i.2; omega⟩ ⟨b, by have := j.2; omega⟩

/-- Squared edge-length matrix of a `(4,1)` causal 4-simplex: spatial vertices `{0, 1, 2, 3}`
have pairwise squared distance `1`; timelike links to apex vertex `4` have squared distance
`αE`. -/
def edgeSq41 (αE : ℝ) : Fin 5 → Fin 5 → ℝ :=
  fun i j =>
    if i = j then 0
    else if i.1 < 4 ∧ j.1 < 4 then 1
    else αE

/-- Squared edge-length matrix of a `(3,2)` causal 4-simplex: spatial pairs within `{0, 1, 2}`
and within `{3, 4}` have squared distance `1`; timelike pairs across `{0, 1, 2} × {3, 4}`
have squared distance `αE`. -/
def edgeSq32 (αE : ℝ) : Fin 5 → Fin 5 → ℝ :=
  fun i j =>
    if i = j then 0
    else if (i.1 < 3 ∧ j.1 < 3) ∨ (3 ≤ i.1 ∧ 3 ≤ j.1) then 1
    else αE

/-- Squared 4-volume `V_4^{(4,1)}(αE)^2 = -det(CM_{41}) / (2^4 (4!)^2)` (`9216 = 96^2`). -/
noncomputable def volSq41 (αE : ℝ) : ℝ :=
  -(cayleyMenger5 (edgeSq41 αE)).det / 9216

/-- Squared 4-volume `V_4^{(3,2)}(αE)^2 = -det(CM_{32}) / (2^4 (4!)^2)` (`9216 = 96^2`). -/
noncomputable def volSq32 (αE : ℝ) : ℝ :=
  -(cayleyMenger5 (edgeSq32 αE)).det / 9216

private def cm41Swap (αE : ℝ) : Matrix (Fin 6) (Fin 6) ℝ :=
  Matrix.of
    ![![1, 0, 1, 1, 1, αE],
      ![0, 1, 1, 1, 1, 1],
      ![1, 1, 0, 1, 1, αE],
      ![1, 1, 1, 0, 1, αE],
      ![1, 1, 1, 1, 0, αE],
      ![1, αE, αE, αE, αE, 0]]

private noncomputable def cm41L (αE : ℝ) : Matrix (Fin 6) (Fin 6) ℝ :=
  Matrix.of
    ![![1, 0, 0, 0, 0, 0],
      ![0, 1, 0, 0, 0, 0],
      ![-1, -1, 1, 0, 0, 0],
      ![-(1 / 2 : ℝ), -(1 / 2), -(1 / 2), 1, 0, 0],
      ![-(1 / 3 : ℝ), -(1 / 3), -(1 / 3), -(1 / 3), 1, 0],
      ![-(1 / 4 : ℝ), 3 / 4 - αE, -(1 / 4), -(1 / 4), -(1 / 4), 1]]

private noncomputable def cm41U (αE : ℝ) : Matrix (Fin 6) (Fin 6) ℝ :=
  Matrix.of
    ![![1, 0, 1, 1, 1, αE],
      ![0, 1, 1, 1, 1, 1],
      ![0, 0, -2, -1, -1, -1],
      ![0, 0, 0, -(3 / 2 : ℝ), -(1 / 2), -(1 / 2)],
      ![0, 0, 0, 0, -(4 / 3 : ℝ), -(1 / 3)],
      ![0, 0, 0, 0, 0, 3 / 4 - 2 * αE]]

private def cm32Swap (αE : ℝ) : Matrix (Fin 6) (Fin 6) ℝ :=
  Matrix.of
    ![![1, 0, 1, 1, αE, αE],
      ![0, 1, 1, 1, 1, 1],
      ![1, 1, 0, 1, αE, αE],
      ![1, 1, 1, 0, αE, αE],
      ![1, αE, αE, αE, 0, 1],
      ![1, αE, αE, αE, 1, 0]]

private noncomputable def cm32La (αE : ℝ) : Matrix (Fin 6) (Fin 6) ℝ :=
  Matrix.of
    ![![1, 0, 0, 0, 0, 0],
      ![0, 1, 0, 0, 0, 0],
      ![-1, -1, 1, 0, 0, 0],
      ![-(1 / 2 : ℝ), -(1 / 2), -(1 / 2), 1, 0, 0],
      ![-(1 / 3 : ℝ), 2 / 3 - αE, -(1 / 3), -(1 / 3), 1, 0],
      ![0, 0, 0, 0, -1, 1]]

private noncomputable def cm32B (αE : ℝ) : Matrix (Fin 6) (Fin 6) ℝ :=
  Matrix.of
    ![![1, 0, 1, 1, αE, αE],
      ![0, 1, 1, 1, 1, 1],
      ![0, 0, -2, -1, -1, -1],
      ![0, 0, 0, -(3 / 2 : ℝ), -(1 / 2), -(1 / 2)],
      ![0, 0, 0, 0, 2 / 3 - 2 * αE, 5 / 3 - 2 * αE],
      ![0, 0, 0, 0, 1, -1]]

private noncomputable def cm32BSwap (αE : ℝ) : Matrix (Fin 6) (Fin 6) ℝ :=
  Matrix.of
    ![![1, 0, 1, 1, αE, αE],
      ![0, 1, 1, 1, 1, 1],
      ![0, 0, -2, -1, -1, -1],
      ![0, 0, 0, -(3 / 2 : ℝ), -(1 / 2), -(1 / 2)],
      ![0, 0, 0, 0, 1, -1],
      ![0, 0, 0, 0, 2 / 3 - 2 * αE, 5 / 3 - 2 * αE]]

private noncomputable def cm32Lb (αE : ℝ) : Matrix (Fin 6) (Fin 6) ℝ :=
  Matrix.of
    ![![1, 0, 0, 0, 0, 0],
      ![0, 1, 0, 0, 0, 0],
      ![0, 0, 1, 0, 0, 0],
      ![0, 0, 0, 1, 0, 0],
      ![0, 0, 0, 0, 1, 0],
      ![0, 0, 0, 0, 2 * αE - 2 / 3, 1]]

private noncomputable def cm32U (αE : ℝ) : Matrix (Fin 6) (Fin 6) ℝ :=
  Matrix.of
    ![![1, 0, 1, 1, αE, αE],
      ![0, 1, 1, 1, 1, 1],
      ![0, 0, -2, -1, -1, -1],
      ![0, 0, 0, -(3 / 2 : ℝ), -(1 / 2), -(1 / 2)],
      ![0, 0, 0, 0, 1, -1],
      ![0, 0, 0, 0, 0, 7 / 3 - 4 * αE]]

/-- Exact `6 × 6` Cayley–Menger determinant for the `(4,1)` 4-simplex:
`(cayleyMenger5 (edgeSq41 αE)).det = -(8 * αE - 3)` for ALL `αE : ℝ`. -/
theorem det_cayleyMenger5_41 (αE : ℝ) :
    (cayleyMenger5 (edgeSq41 αE)).det = -(8 * αE - 3) := by
  let σ : Equiv.Perm (Fin 6) := Equiv.swap (0 : Fin 6) (1 : Fin 6)
  have hM1_eq : (cayleyMenger5 (edgeSq41 αE)).submatrix σ id = cm41Swap αE := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [σ, cm41Swap, cayleyMenger5, edgeSq41, Equiv.swap_apply_def]
  have hL_tri : (cm41L αE).BlockTriangular OrderDual.toDual := by
    intro i j hij
    rw [OrderDual.toDual_lt_toDual] at hij
    fin_cases i <;> fin_cases j <;> first | exact absurd hij (by decide) | simp [cm41L]
  have hU_tri : (cm41U αE).BlockTriangular id := by
    intro i j hij
    change j < i at hij
    fin_cases i <;> fin_cases j <;> first | exact absurd hij (by decide) | simp [cm41U]
  have hLM1 : cm41L αE * cm41Swap αE = cm41U αE := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [cm41L, cm41U, cm41Swap, Matrix.mul_apply, Fin.sum_univ_six] <;>
      ring
  have hdetL : (cm41L αE).det = 1 := by
    rw [Matrix.det_of_lowerTriangular (cm41L αE) hL_tri]
    simp [cm41L, Fin.prod_univ_six]
  have hdetU : (cm41U αE).det = 8 * αE - 3 := by
    rw [Matrix.det_of_upperTriangular hU_tri]
    simp [cm41U, Fin.prod_univ_six]
    ring
  have hdetM1 : (cm41Swap αE).det = -(cayleyMenger5 (edgeSq41 αE)).det := by
    rw [← hM1_eq, Matrix.det_permute σ]
    have hsign : Equiv.Perm.sign σ = -1 := Equiv.Perm.sign_swap (by decide : (0 : Fin 6) ≠ 1)
    rw [hsign]
    simp only [Units.val_neg, Units.val_one, Int.cast_neg, Int.cast_one, neg_one_mul]
  have hmul : (cm41L αE * cm41Swap αE).det = (cm41U αE).det := congrArg Matrix.det hLM1
  rw [Matrix.det_mul, hdetL, one_mul, hdetM1, hdetU] at hmul
  linarith

/-- Exact `6 × 6` Cayley–Menger determinant for the `(3,2)` 4-simplex:
`(cayleyMenger5 (edgeSq32 αE)).det = -(12 * αE - 7)` for ALL `αE : ℝ`. -/
theorem det_cayleyMenger5_32 (αE : ℝ) :
    (cayleyMenger5 (edgeSq32 αE)).det = -(12 * αE - 7) := by
  let σ1 : Equiv.Perm (Fin 6) := Equiv.swap (0 : Fin 6) (1 : Fin 6)
  let σ2 : Equiv.Perm (Fin 6) := Equiv.swap (4 : Fin 6) (5 : Fin 6)
  have hM1_eq : (cayleyMenger5 (edgeSq32 αE)).submatrix σ1 id = cm32Swap αE := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [σ1, cm32Swap, cayleyMenger5, edgeSq32, Equiv.swap_apply_def]
  have hB2_eq : (cm32B αE).submatrix σ2 id = cm32BSwap αE := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [σ2, cm32B, cm32BSwap, Equiv.swap_apply_def]
  have hLa_tri : (cm32La αE).BlockTriangular OrderDual.toDual := by
    intro i j hij
    rw [OrderDual.toDual_lt_toDual] at hij
    fin_cases i <;> fin_cases j <;> first | exact absurd hij (by decide) | simp [cm32La]
  have hLb_tri : (cm32Lb αE).BlockTriangular OrderDual.toDual := by
    intro i j hij
    rw [OrderDual.toDual_lt_toDual] at hij
    fin_cases i <;> fin_cases j <;> first | exact absurd hij (by decide) | simp [cm32Lb]
  have hU_tri : (cm32U αE).BlockTriangular id := by
    intro i j hij
    change j < i at hij
    fin_cases i <;> fin_cases j <;> first | exact absurd hij (by decide) | simp [cm32U]
  have hLaM1 : cm32La αE * cm32Swap αE = cm32B αE := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [cm32La, cm32B, cm32Swap, Matrix.mul_apply, Fin.sum_univ_six] <;>
      ring
  have hLbB2 : cm32Lb αE * cm32BSwap αE = cm32U αE := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      (simp [cm32Lb, cm32BSwap, cm32U, Matrix.mul_apply, Fin.sum_univ_six]; try ring)
  have hdetLa : (cm32La αE).det = 1 := by
    rw [Matrix.det_of_lowerTriangular (cm32La αE) hLa_tri]
    simp [cm32La, Fin.prod_univ_six]
  have hdetLb : (cm32Lb αE).det = 1 := by
    rw [Matrix.det_of_lowerTriangular (cm32Lb αE) hLb_tri]
    simp [cm32Lb, Fin.prod_univ_six]
  have hdetU : (cm32U αE).det = -(12 * αE - 7) := by
    rw [Matrix.det_of_upperTriangular hU_tri]
    simp [cm32U, Fin.prod_univ_six]
    ring
  have hdetM1 : (cm32Swap αE).det = -(cayleyMenger5 (edgeSq32 αE)).det := by
    rw [← hM1_eq, Matrix.det_permute σ1]
    have hsign : Equiv.Perm.sign σ1 = -1 := Equiv.Perm.sign_swap (by decide : (0 : Fin 6) ≠ 1)
    rw [hsign]
    simp only [Units.val_neg, Units.val_one, Int.cast_neg, Int.cast_one, neg_one_mul]
  have hdetB : (cm32B αE).det = -(cayleyMenger5 (edgeSq32 αE)).det := by
    have h := congrArg Matrix.det hLaM1
    rw [Matrix.det_mul, hdetLa, one_mul, hdetM1] at h
    exact h.symm
  have hdetB2 : (cm32BSwap αE).det = -(cm32B αE).det := by
    rw [← hB2_eq, Matrix.det_permute σ2]
    have hsign : Equiv.Perm.sign σ2 = -1 := Equiv.Perm.sign_swap (by decide : (4 : Fin 6) ≠ 5)
    rw [hsign]
    simp only [Units.val_neg, Units.val_one, Int.cast_neg, Int.cast_one, neg_one_mul]
  have hfinal := congrArg Matrix.det hLbB2
  rw [Matrix.det_mul, hdetLb, one_mul, hdetB2, hdetB, neg_neg, hdetU] at hfinal
  exact hfinal

theorem volSq41_eq (αE : ℝ) : volSq41 αE = (8 * αE - 3) / 9216 := by
  unfold volSq41
  rw [det_cayleyMenger5_41]
  ring

theorem volSq32_eq (αE : ℝ) : volSq32 αE = (12 * αE - 7) / 9216 := by
  unfold volSq32
  rw [det_cayleyMenger5_32]
  ring

/-- Physical AJL Wick-rotation arc in the Euclidean squared-length variable `α_E = -α`:
`wickArc r φ = -r * exp(-i φ)`, sending `φ = 0 ↦ -r` (Lorentzian, `α = +r > 0`) to
`φ = π ↦ +r` (Euclidean, landing in the Euclidean positivity region when `7/12 < r`) through
the upper half-plane `Im α_E = r sin φ > 0` (equivalently AJL's convergent lower half-plane
`Im α = -r sin φ < 0` in `α = -α_E`, `hep-th/0105267`). -/
noncomputable def wickArc (r φ : ℝ) : ℂ :=
  -(r : ℂ) * Complex.exp (-Complex.I * (φ : ℂ))

/-- **Part 2 Headline Theorem (Module 50):** Exact `6 × 6` Cayley–Menger 4-simplex volumes for
`(4,1)` and `(3,2)` simplices, equilateral `αE = 1` regular 4-simplex bridge (`√5 / 96`),
sharp Ambjørn–Jurkiewicz–Loll Euclidean threshold `αE > 7/12`, universal Lorentzian positivity
for all `α > 0`, and both-half-plane complex branch-point avoidance (`Im z ≠ 0`) instantiated
along the physical AJL Wick-rotation arc `wickArc r φ = -r * exp(-i φ)` (`Im α_E > 0`,
equivalently `Im α < 0` in `α = -α_E`). -/
theorem cdt4_wick_rotation_threshold_and_lorentzian_pos :
    (∀ αE : ℝ,
      (cayleyMenger5 (edgeSq41 αE)).det = -(8 * αE - 3) ∧
      (cayleyMenger5 (edgeSq32 αE)).det = -(12 * αE - 7) ∧
      volSq41 αE = (8 * αE - 3) / 9216 ∧
      volSq32 αE = (12 * αE - 7) / 9216) ∧
    (volSq41 1 = 5 / 9216 ∧
      volSq32 1 = 5 / 9216 ∧
      Real.sqrt (volSq41 1) = Real.sqrt 5 / 96 ∧
      Real.sqrt (volSq32 1) = Real.sqrt 5 / 96) ∧
    (∀ αE : ℝ, (0 < volSq41 αE ∧ 0 < volSq32 αE) ↔ (7 / 12 : ℝ) < αE) ∧
    (∀ α : ℝ, 0 < α →
      volSq41 (-α) < 0 ∧
      volSq32 (-α) < 0 ∧
      -volSq41 (-α) = (8 * α + 3) / 9216 ∧
      -volSq32 (-α) = (12 * α + 7) / 9216 ∧
      0 < Real.sqrt (-volSq41 (-α)) ∧
      0 < Real.sqrt (-volSq32 (-α))) ∧
    (∀ z : ℂ, z.im ≠ 0 → 8 * z - 3 ≠ 0 ∧ 12 * z - 7 ≠ 0) ∧
    (∀ r : ℝ, wickArc r 0 = -(r : ℂ) ∧ wickArc r Real.pi = (r : ℂ)) ∧
    (∀ r φ : ℝ, 0 < r → 0 < φ → φ < Real.pi →
      0 < (wickArc r φ).im ∧ 8 * wickArc r φ - 3 ≠ 0 ∧ 12 * wickArc r φ - 7 ≠ 0) := by
  have hsqrt9216 : Real.sqrt (9216 : ℝ) = 96 := by
    rw [show (9216 : ℝ) = 96 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
  have heq1 : volSq41 1 = 5 / 9216 ∧ volSq32 1 = 5 / 9216 ∧
      Real.sqrt (volSq41 1) = Real.sqrt 5 / 96 ∧ Real.sqrt (volSq32 1) = Real.sqrt 5 / 96 := by
    rw [volSq41_eq, volSq32_eq]
    have h41 : (8 * (1 : ℝ) - 3) / 9216 = 5 / 9216 := by norm_num
    have h32 : (12 * (1 : ℝ) - 7) / 9216 = 5 / 9216 := by norm_num
    rw [h41, h32, Real.sqrt_div (by norm_num : (0 : ℝ) ≤ 5), hsqrt9216]
    exact ⟨rfl, rfl, rfl, rfl⟩
  have hthresh : ∀ αE : ℝ, (0 < volSq41 αE ∧ 0 < volSq32 αE) ↔ (7 / 12 : ℝ) < αE := by
    intro αE
    rw [volSq41_eq, volSq32_eq]
    constructor
    · rintro ⟨_, h2⟩; linarith
    · intro h; exact ⟨by linarith, by linarith⟩
  have hlor : ∀ α : ℝ, 0 < α →
      volSq41 (-α) < 0 ∧ volSq32 (-α) < 0 ∧
      -volSq41 (-α) = (8 * α + 3) / 9216 ∧
      -volSq32 (-α) = (12 * α + 7) / 9216 ∧
      0 < Real.sqrt (-volSq41 (-α)) ∧
      0 < Real.sqrt (-volSq32 (-α)) := by
    intro α hα
    rw [volSq41_eq, volSq32_eq]
    have h1 : -((8 * -α - 3) / 9216) = (8 * α + 3) / 9216 := by ring
    have h2 : -((12 * -α - 7) / 9216) = (12 * α + 7) / 9216 := by ring
    refine ⟨by linarith, by linarith, h1, h2, ?_, ?_⟩
    · rw [h1]; exact Real.sqrt_pos.mpr (by linarith)
    · rw [h2]; exact Real.sqrt_pos.mpr (by linarith)
  have hoff : ∀ z : ℂ, z.im ≠ 0 → 8 * z - 3 ≠ 0 ∧ 12 * z - 7 ≠ 0 := by
    intro z hz
    constructor
    · intro h
      have him := congrArg Complex.im h
      simp at him
      exact hz him
    · intro h
      have him := congrArg Complex.im h
      simp at him
      exact hz him
  have hends : ∀ r : ℝ, wickArc r 0 = -(r : ℂ) ∧ wickArc r Real.pi = (r : ℂ) := by
    intro r
    constructor
    · simp [wickArc]
    · unfold wickArc
      rw [show -Complex.I * (Real.pi : ℂ) = -((Real.pi : ℂ) * Complex.I) by ring,
          Complex.exp_neg, Complex.exp_pi_mul_I]
      ring
  have harc : ∀ r φ : ℝ, 0 < r → 0 < φ → φ < Real.pi →
      0 < (wickArc r φ).im ∧ 8 * wickArc r φ - 3 ≠ 0 ∧ 12 * wickArc r φ - 7 ≠ 0 := by
    intro r φ hr hφ0 hφpi
    have him_eq : (wickArc r φ).im = r * Real.sin φ := by
      unfold wickArc
      rw [show -Complex.I * (φ : ℂ) = ((-φ : ℝ) : ℂ) * Complex.I by push_cast; ring]
      rw [Complex.exp_mul_I, ← Complex.ofReal_cos, ← Complex.ofReal_sin]
      simp only [Complex.mul_im, Complex.neg_re, Complex.neg_im, Complex.ofReal_re,
        Complex.ofReal_im, Complex.add_re, Complex.add_im, Complex.mul_re,
        Complex.I_re, Complex.I_im, Real.sin_neg]
      ring
    have hsin_pos : 0 < Real.sin φ := Real.sin_pos_of_pos_of_lt_pi hφ0 hφpi
    have him_pos : 0 < (wickArc r φ).im := by
      rw [him_eq]
      exact mul_pos hr hsin_pos
    exact ⟨him_pos, (hoff (wickArc r φ) him_pos.ne').1, (hoff (wickArc r φ) him_pos.ne').2⟩
  exact ⟨fun αE => ⟨det_cayleyMenger5_41 αE, det_cayleyMenger5_32 αE,
      volSq41_eq αE, volSq32_eq αE⟩,
    heq1, hthresh, hlor, hoff, hends, harc⟩

end CayleyMengerWickReggeVolumes

/-! ## Part 3 — Exact Macroscopic 4D de Sitter `S⁴` Volume Profile `V₃(τ) = 2π² R³ cos³(τ/R)`,
`d_H = 4` Scaling & Minisuperspace Euler–Lagrange Stationarity (`root := .mathematics`) -/

section DeSitterVolumeProfileAndMinisuperspace

/-- Macroscopic spatial `S³` 3-volume profile of a round 4-sphere (Euclidean 4D de Sitter
`S⁴` of radius `R`): `V₃(τ) = 2π² R³ cos³(τ / R)`. -/
noncomputable def deSitterV3 (R τ : ℝ) : ℝ :=
  2 * Real.pi ^ 2 * R ^ 3 * (Real.cos (τ / R)) ^ 3

/-- Exact fundamental integral `∫_{-π/2}^{π/2} cos³ u du = 4 / 3`. -/
theorem integral_cos_cube :
    ∫ u in (-Real.pi / 2)..(Real.pi / 2), (Real.cos u) ^ 3 = 4 / 3 := by
  let F : ℝ → ℝ := fun u => Real.sin u - (Real.sin u) ^ 3 / 3
  have hderiv : ∀ u ∈ Set.uIcc (-Real.pi / 2) (Real.pi / 2),
      HasDerivAt F ((Real.cos u) ^ 3) u := by
    intro u _
    have h1 : HasDerivAt Real.sin (Real.cos u) u := Real.hasDerivAt_sin u
    have h2 : HasDerivAt (fun x => (Real.sin x) ^ 3 / 3)
        (3 * (Real.sin u) ^ 2 * Real.cos u / 3) u := by
      simpa [mul_assoc] using ((h1.pow 3).div_const (3 : ℝ))
    convert h1.sub h2 using 1
    have hsin2 : (Real.sin u) ^ 2 = 1 - (Real.cos u) ^ 2 := by
      linarith [Real.sin_sq_add_cos_sq u]
    rw [hsin2]
    ring
  have hint : IntervalIntegrable (fun u => (Real.cos u) ^ 3) MeasureTheory.volume
      (-Real.pi / 2) (Real.pi / 2) :=
    (Real.continuous_cos.pow 3).intervalIntegrable _ _
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hint]
  simp only [F, neg_div, Real.sin_neg, Real.sin_pi_div_two]
  norm_num

/-- **Exact Round `S⁴` Total 4-Volume:** for all `R > 0`,
`∫_{-πR/2}^{πR/2} deSitterV3 R τ dτ = (8 / 3) π² R⁴`. -/
theorem deSitter_total_4volume {R : ℝ} (hR : 0 < R) :
    ∫ τ in (-(Real.pi * R / 2))..(Real.pi * R / 2), deSitterV3 R τ =
      (8 / 3) * Real.pi ^ 2 * R ^ 4 := by
  let G : ℝ → ℝ := fun τ =>
    2 * Real.pi ^ 2 * R ^ 4 * (Real.sin (τ / R) - (Real.sin (τ / R)) ^ 3 / 3)
  have hderiv : ∀ τ ∈ Set.uIcc (-(Real.pi * R / 2)) (Real.pi * R / 2),
      HasDerivAt G (deSitterV3 R τ) τ := by
    intro τ _
    have hdiv : HasDerivAt (fun t : ℝ => t / R) (1 / R) τ := by
      simpa using (hasDerivAt_id τ).div_const R
    have hsin : HasDerivAt (fun t : ℝ => Real.sin (t / R)) (Real.cos (τ / R) * (1 / R)) τ :=
      hdiv.sin
    have hsin3 : HasDerivAt (fun t : ℝ => (Real.sin (t / R)) ^ 3 / 3)
        (3 * (Real.sin (τ / R)) ^ 2 * (Real.cos (τ / R) * (1 / R)) / 3) τ := by
      simpa [mul_assoc] using ((hsin.pow 3).div_const (3 : ℝ))
    have hG : HasDerivAt G
        (2 * Real.pi ^ 2 * R ^ 4 *
          (Real.cos (τ / R) * (1 / R) -
            3 * (Real.sin (τ / R)) ^ 2 * (Real.cos (τ / R) * (1 / R)) / 3)) τ :=
      (hsin.sub hsin3).const_mul (2 * Real.pi ^ 2 * R ^ 4)
    convert hG using 1
    unfold deSitterV3
    have hsin2 : (Real.sin (τ / R)) ^ 2 = 1 - (Real.cos (τ / R)) ^ 2 := by
      linarith [Real.sin_sq_add_cos_sq (τ / R)]
    have hRne : R ≠ 0 := hR.ne'
    field_simp [hRne]
    rw [hsin2]
    ring
  have hint : IntervalIntegrable (deSitterV3 R) MeasureTheory.volume
      (-(Real.pi * R / 2)) (Real.pi * R / 2) := by
    have hcont : Continuous (deSitterV3 R) := by
      unfold deSitterV3
      fun_prop
    exact hcont.intervalIntegrable _ _
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hint]
  have harg_hi : Real.pi * R / 2 / R = Real.pi / 2 := by
    field_simp [hR.ne']
  have harg_lo : -(Real.pi * R / 2) / R = -(Real.pi / 2) := by
    field_simp [hR.ne']
  simp only [G, harg_hi, harg_lo, Real.sin_neg, Real.sin_pi_div_two]
  ring

/-- **Exact `d_H = 4` Hausdorff Scaling Identities for `S⁴`:**
time extent scales strictly as `V₄^{1/4}` (`T_ext⁴ = (3/8) π² V₄`) and peak spatial 3-volume
scales strictly as `V₄^{3/4}` (`V_{3,max}⁴ = (27/32) π² V₄³`). -/
theorem deSitter_dH4_scaling {R : ℝ} (hR : 0 < R) :
    let V4 := ∫ τ in (-(Real.pi * R / 2))..(Real.pi * R / 2), deSitterV3 R τ
    let T_ext := Real.pi * R
    let V3_max := deSitterV3 R 0
    V4 = (8 / 3) * Real.pi ^ 2 * R ^ 4 ∧
    V3_max = 2 * Real.pi ^ 2 * R ^ 3 ∧
    T_ext ^ 4 = (3 / 8) * Real.pi ^ 2 * V4 ∧
    V3_max ^ 4 = (27 / 32) * Real.pi ^ 2 * V4 ^ 3 := by
  dsimp only
  have hV4 := deSitter_total_4volume hR
  have hV3 : deSitterV3 R 0 = 2 * Real.pi ^ 2 * R ^ 3 := by
    simp [deSitterV3]
  refine ⟨hV4, hV3, ?_, ?_⟩
  · rw [hV4]; ring
  · rw [hV4, hV3]; ring

/-- **Exact CDT Minisuperspace Euler–Lagrange Stationarity:**
for any `a > 0, R > 0`, the de Sitter volume profile `V(τ) = (a cos(τ/R))³` satisfies
`(V τ) ^ (-(2 : ℝ) / 3) = 1 / (a cos(τ/R))²` and the exact continuum CDT minisuperspace
Euler–Lagrange equation
`d/dτ (2 V'/V) + (V'/V)² - (ω_dS / 3) * (V τ)^(-2/3) + lam_dS = 0`
identically on the open de Sitter interior `τ ∈ (-πR/2, πR/2)`, with `ω_dS = 9 a² / R²` and
`lam_dS = 9 / R²`. -/
theorem deSitter_minisuperspace_euler_lagrange {a R : ℝ} (ha : 0 < a) (hR : 0 < R) :
    let V : ℝ → ℝ := fun τ => (a * Real.cos (τ / R)) ^ 3
    let V' : ℝ → ℝ := fun τ => -(3 * a ^ 3 / R) * (Real.cos (τ / R)) ^ 2 * Real.sin (τ / R)
    let ω_dS : ℝ := 9 * a ^ 2 / R ^ 2
    let lam_dS : ℝ := 9 / R ^ 2
    ∀ τ : ℝ, -(Real.pi * R / 2) < τ → τ < Real.pi * R / 2 →
      0 < Real.cos (τ / R) ∧
      0 < V τ ∧
      (V τ) ^ (-(2 : ℝ) / 3) = 1 / (a * Real.cos (τ / R)) ^ 2 ∧
      HasDerivAt V (V' τ) τ ∧
      HasDerivAt (fun t => 2 * V' t / V t) (-(6 / R ^ 2) / (Real.cos (τ / R)) ^ 2) τ ∧
      (-(6 / R ^ 2) / (Real.cos (τ / R)) ^ 2) + (V' τ / V τ) ^ 2 -
        (ω_dS / 3) * (V τ) ^ (-(2 : ℝ) / 3) + lam_dS = 0 := by
  intro V V' ω_dS lam_dS τ hlo hhi
  have hu_lo : -(Real.pi / 2) < τ / R := by
    rw [lt_div_iff₀ hR]
    linarith
  have hu_hi : τ / R < Real.pi / 2 := by
    rw [div_lt_iff₀ hR]
    linarith
  have hcos_pos : 0 < Real.cos (τ / R) := Real.cos_pos_of_mem_Ioo ⟨hu_lo, hu_hi⟩
  have hcos_ne : Real.cos (τ / R) ≠ 0 := hcos_pos.ne'
  have hbase_pos : 0 < a * Real.cos (τ / R) := mul_pos ha hcos_pos
  have hV_pos : 0 < V τ := pow_pos hbase_pos 3
  have hrpow : (V τ) ^ (-(2 : ℝ) / 3) = 1 / (a * Real.cos (τ / R)) ^ 2 := by
    simp only [V]
    rw [← Real.rpow_natCast (a * Real.cos (τ / R)) 3, ← Real.rpow_mul hbase_pos.le]
    have hexp : ((3 : ℕ) : ℝ) * (-(2 : ℝ) / 3) = -((2 : ℕ) : ℝ) := by norm_num
    rw [hexp, Real.rpow_neg hbase_pos.le, Real.rpow_natCast, one_div]
  have hdiv : HasDerivAt (fun t : ℝ => t / R) (1 / R) τ := by
    simpa using (hasDerivAt_id τ).div_const R
  have hcos_d : HasDerivAt (fun t : ℝ => Real.cos (t / R)) (-Real.sin (τ / R) * (1 / R)) τ :=
    hdiv.cos
  have hsin_d : HasDerivAt (fun t : ℝ => Real.sin (t / R)) (Real.cos (τ / R) * (1 / R)) τ :=
    hdiv.sin
  have hV_d : HasDerivAt V (V' τ) τ := by
    have h1 : HasDerivAt (fun t : ℝ => a * Real.cos (t / R))
        (a * (-Real.sin (τ / R) * (1 / R))) τ := hcos_d.const_mul a
    have h3 : HasDerivAt V (3 * (a * Real.cos (τ / R)) ^ 2 * (a * (-Real.sin (τ / R) * (1 / R)))) τ :=
      h1.pow 3
    convert h3 using 1
    simp only [V']
    field_simp [hR.ne']
  have hratio_eq : ∀ t : ℝ, -(Real.pi * R / 2) < t → t < Real.pi * R / 2 →
      2 * V' t / V t = -(6 / R) * (Real.sin (t / R) / Real.cos (t / R)) := by
    intro t htlo hthi
    have htcos : Real.cos (t / R) ≠ 0 :=
      (Real.cos_pos_of_mem_Ioo ⟨(lt_div_iff₀ hR).mpr (by linarith),
        (div_lt_iff₀ hR).mpr (by linarith)⟩).ne'
    simp only [V, V']
    field_simp [ha.ne', hR.ne', htcos]
    ring
  have hratio_d : HasDerivAt (fun t => 2 * V' t / V t)
      (-(6 / R ^ 2) / (Real.cos (τ / R)) ^ 2) τ := by
    have hquot : HasDerivAt (fun t => -(6 / R) * (Real.sin (t / R) / Real.cos (t / R)))
        (-(6 / R) * ((Real.cos (τ / R) * (1 / R) * Real.cos (τ / R) -
          Real.sin (τ / R) * (-Real.sin (τ / R) * (1 / R))) / (Real.cos (τ / R)) ^ 2)) τ :=
      (hsin_d.div hcos_d hcos_ne).const_mul (-(6 / R))
    have hquot' : HasDerivAt (fun t => -(6 / R) * (Real.sin (t / R) / Real.cos (t / R)))
        (-(6 / R ^ 2) / (Real.cos (τ / R)) ^ 2) τ := by
      convert hquot using 1
      have hsc := Real.sin_sq_add_cos_sq (τ / R)
      field_simp [hR.ne', hcos_ne]
      nlinarith
    have hev : (fun t => 2 * V' t / V t) =ᶠ[nhds τ]
        (fun t => -(6 / R) * (Real.sin (t / R) / Real.cos (t / R))) := by
      have hmem : Set.Ioo (-(Real.pi * R / 2)) (Real.pi * R / 2) ∈ nhds τ :=
        Ioo_mem_nhds hlo hhi
      exact Filter.eventually_of_mem hmem fun t ht => hratio_eq t ht.1 ht.2
    exact hquot'.congr_of_eventuallyEq hev
  have hEL : (-(6 / R ^ 2) / (Real.cos (τ / R)) ^ 2) + (V' τ / V τ) ^ 2 -
      (ω_dS / 3) * (V τ) ^ (-(2 : ℝ) / 3) + lam_dS = 0 := by
    rw [hrpow]
    have hsin2 : (Real.sin (τ / R)) ^ 2 = 1 - (Real.cos (τ / R)) ^ 2 := by
      linarith [Real.sin_sq_add_cos_sq (τ / R)]
    simp only [V, V', ω_dS, lam_dS]
    field_simp [ha.ne', hR.ne', hcos_ne]
    rw [hsin2]
    ring
  exact ⟨hcos_pos, hV_pos, hrpow, hV_d, hratio_d, hEL⟩

/-- Exact identification of the round `S⁴` profile `deSitterV3 R` with `(a * cos(τ / R))³`
for `a = (2 π²)^{1/3} R > 0`. -/
theorem deSitterV3_eq_cube_form {R : ℝ} (hR : 0 < R) :
    let a : ℝ := (2 * Real.pi ^ 2) ^ ((1 : ℝ) / 3) * R
    0 < a ∧ ∀ τ : ℝ, deSitterV3 R τ = (a * Real.cos (τ / R)) ^ 3 := by
  dsimp only
  have hbase_pos : 0 < 2 * Real.pi ^ 2 := by positivity
  have ha_pos : 0 < (2 * Real.pi ^ 2) ^ ((1 : ℝ) / 3) * R :=
    mul_pos (Real.rpow_pos_of_pos hbase_pos _) hR
  refine ⟨ha_pos, fun τ => ?_⟩
  have hcube : ((2 * Real.pi ^ 2) ^ ((1 : ℝ) / 3)) ^ 3 = 2 * Real.pi ^ 2 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hbase_pos.le]
    norm_num
  unfold deSitterV3
  calc 2 * Real.pi ^ 2 * R ^ 3 * (Real.cos (τ / R)) ^ 3
      = ((2 * Real.pi ^ 2) ^ ((1 : ℝ) / 3)) ^ 3 * R ^ 3 * (Real.cos (τ / R)) ^ 3 := by
        rw [hcube]
    _ = ((2 * Real.pi ^ 2) ^ ((1 : ℝ) / 3) * R * Real.cos (τ / R)) ^ 3 := by ring

/-- **Explicit Round-`S⁴` Minisuperspace Euler–Lagrange Corollary:**
directly instantiates `deSitter_minisuperspace_euler_lagrange` for the physical round-`S⁴`
profile `deSitterV3 R` with `R`-independent curvature coefficient
`ω_S4 = 9 * (2 π²)^{2/3}` and cosmological constant `lam_dS = 9 / R²`. -/
theorem deSitterV3_minisuperspace_euler_lagrange {R : ℝ} (hR : 0 < R) :
    let V' : ℝ → ℝ := fun τ => -(6 * Real.pi ^ 2 * R ^ 2) * (Real.cos (τ / R)) ^ 2 * Real.sin (τ / R)
    let ω_S4 : ℝ := 9 * (2 * Real.pi ^ 2) ^ ((2 : ℝ) / 3)
    let lam_dS : ℝ := 9 / R ^ 2
    ∀ τ : ℝ, -(Real.pi * R / 2) < τ → τ < Real.pi * R / 2 →
      0 < deSitterV3 R τ ∧
      HasDerivAt (deSitterV3 R) (V' τ) τ ∧
      HasDerivAt (fun t => 2 * V' t / deSitterV3 R t) (-(6 / R ^ 2) / (Real.cos (τ / R)) ^ 2) τ ∧
      (-(6 / R ^ 2) / (Real.cos (τ / R)) ^ 2) + (V' τ / deSitterV3 R τ) ^ 2 -
        (ω_S4 / 3) * (deSitterV3 R τ) ^ (-(2 : ℝ) / 3) + lam_dS = 0 := by
  intro V' ω_S4 lam_dS τ hlo hhi
  have hbase_pos : 0 < 2 * Real.pi ^ 2 := by positivity
  let a : ℝ := (2 * Real.pi ^ 2) ^ ((1 : ℝ) / 3) * R
  have ha_eq := deSitterV3_eq_cube_form hR
  have hgen := deSitter_minisuperspace_euler_lagrange ha_eq.1 hR τ hlo hhi
  have hVfun : (fun t => (a * Real.cos (t / R)) ^ 3) = deSitterV3 R := by
    funext t
    exact (ha_eq.2 t).symm
  have hcube : ((2 * Real.pi ^ 2) ^ ((1 : ℝ) / 3)) ^ 3 = 2 * Real.pi ^ 2 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hbase_pos.le]
    norm_num
  have hsq : ((2 * Real.pi ^ 2) ^ ((1 : ℝ) / 3)) ^ 2 = (2 * Real.pi ^ 2) ^ ((2 : ℝ) / 3) := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hbase_pos.le]
    norm_num
  have hV'fun :
      (fun t => -(3 * a ^ 3 / R) * (Real.cos (t / R)) ^ 2 * Real.sin (t / R)) = V' := by
    funext t
    simp only [V', a, mul_pow, hcube]
    field_simp [hR.ne']
    ring
  have hωeq : 9 * a ^ 2 / R ^ 2 = ω_S4 := by
    simp only [ω_S4, a, mul_pow, hsq]
    field_simp [hR.ne']
  rcases hgen with ⟨_, hVpos, _, hVd, hratd, hEL⟩
  have hVpos' : 0 < deSitterV3 R τ := by rw [← hVfun]; exact hVpos
  have hVd' : HasDerivAt (deSitterV3 R) (V' τ) τ := by
    rw [← hVfun, ← hV'fun]
    exact hVd
  have hratd' : HasDerivAt (fun t => 2 * V' t / deSitterV3 R t)
      (-(6 / R ^ 2) / (Real.cos (τ / R)) ^ 2) τ := by
    rw [← hVfun, ← hV'fun]
    exact hratd
  have hEL' : (-(6 / R ^ 2) / (Real.cos (τ / R)) ^ 2) + (V' τ / deSitterV3 R τ) ^ 2 -
      (ω_S4 / 3) * (deSitterV3 R τ) ^ (-(2 : ℝ) / 3) + lam_dS = 0 := by
    rw [← hVfun, ← hV'fun, ← hωeq]
    exact hEL
  exact ⟨hVpos', hVd', hratd', hEL'⟩

/-- **Part 3 Headline Theorem (Module 50):** Exact macroscopic 4D de Sitter `S⁴` volume profile
`V₃(τ) = 2π² R³ cos³(τ/R)`, total 4-volume `(8/3) π² R⁴`, exact `d_H = 4` Hausdorff scaling,
exact continuum CDT minisuperspace Euler–Lagrange stationarity for general `V(τ) = (a cos(τ/R))³`
with `(V τ)^(-2/3) = 1 / (a cos(τ/R))²`, and direct round-`S⁴` instantiation for `deSitterV3 R`
with `R`-independent `ω_S4 = 9 (2π²)^{2/3}`. -/
theorem deSitter_volume_profile_dH4_scaling_and_minisuperspace_stationarity :
    (∫ u in (-Real.pi / 2)..(Real.pi / 2), (Real.cos u) ^ 3 = 4 / 3) ∧
    (∀ R : ℝ, 0 < R →
      let V4 := ∫ τ in (-(Real.pi * R / 2))..(Real.pi * R / 2), deSitterV3 R τ
      let T_ext := Real.pi * R
      let V3_max := deSitterV3 R 0
      V4 = (8 / 3) * Real.pi ^ 2 * R ^ 4 ∧
      V3_max = 2 * Real.pi ^ 2 * R ^ 3 ∧
      T_ext ^ 4 = (3 / 8) * Real.pi ^ 2 * V4 ∧
      V3_max ^ 4 = (27 / 32) * Real.pi ^ 2 * V4 ^ 3) ∧
    (∀ a R : ℝ, 0 < a → 0 < R →
      let V : ℝ → ℝ := fun τ => (a * Real.cos (τ / R)) ^ 3
      let V' : ℝ → ℝ := fun τ => -(3 * a ^ 3 / R) * (Real.cos (τ / R)) ^ 2 * Real.sin (τ / R)
      let ω_dS : ℝ := 9 * a ^ 2 / R ^ 2
      let lam_dS : ℝ := 9 / R ^ 2
      ∀ τ : ℝ, -(Real.pi * R / 2) < τ → τ < Real.pi * R / 2 →
        0 < Real.cos (τ / R) ∧
        0 < V τ ∧
        (V τ) ^ (-(2 : ℝ) / 3) = 1 / (a * Real.cos (τ / R)) ^ 2 ∧
        HasDerivAt V (V' τ) τ ∧
        HasDerivAt (fun t => 2 * V' t / V t) (-(6 / R ^ 2) / (Real.cos (τ / R)) ^ 2) τ ∧
        (-(6 / R ^ 2) / (Real.cos (τ / R)) ^ 2) + (V' τ / V τ) ^ 2 -
          (ω_dS / 3) * (V τ) ^ (-(2 : ℝ) / 3) + lam_dS = 0) ∧
    (∀ R : ℝ, 0 < R →
      let a : ℝ := (2 * Real.pi ^ 2) ^ ((1 : ℝ) / 3) * R
      0 < a ∧ ∀ τ : ℝ, deSitterV3 R τ = (a * Real.cos (τ / R)) ^ 3) ∧
    (∀ R : ℝ, 0 < R →
      let V' : ℝ → ℝ := fun τ => -(6 * Real.pi ^ 2 * R ^ 2) * (Real.cos (τ / R)) ^ 2 * Real.sin (τ / R)
      let ω_S4 : ℝ := 9 * (2 * Real.pi ^ 2) ^ ((2 : ℝ) / 3)
      let lam_dS : ℝ := 9 / R ^ 2
      ∀ τ : ℝ, -(Real.pi * R / 2) < τ → τ < Real.pi * R / 2 →
        0 < deSitterV3 R τ ∧
        HasDerivAt (deSitterV3 R) (V' τ) τ ∧
        HasDerivAt (fun t => 2 * V' t / deSitterV3 R t) (-(6 / R ^ 2) / (Real.cos (τ / R)) ^ 2) τ ∧
        (-(6 / R ^ 2) / (Real.cos (τ / R)) ^ 2) + (V' τ / deSitterV3 R τ) ^ 2 -
          (ω_S4 / 3) * (deSitterV3 R τ) ^ (-(2 : ℝ) / 3) + lam_dS = 0) :=
  ⟨integral_cos_cube,
   fun _ hR => deSitter_dH4_scaling hR,
   fun _ _ ha hR => deSitter_minisuperspace_euler_lagrange ha hR,
   fun _ hR => deSitterV3_eq_cube_form hR,
   fun _ hR => deSitterV3_minisuperspace_euler_lagrange hR⟩

end DeSitterVolumeProfileAndMinisuperspace

/-! ## Part 4 — Exact Analytical de Sitter Participation Ratio `256 / (45 π²)`, Phase-B
Time-Collapse Suppression & Phase-A/C `Spine.clr` Separation (`root := .rooted`) -/

section CDTCoherenceCapitalPhaseSeparation

/-- Exact fundamental integral `∫_{-π/2}^{π/2} cos⁶ u du = 5π / 16`. -/
theorem integral_cos_six :
    ∫ u in (-Real.pi / 2)..(Real.pi / 2), (Real.cos u) ^ 6 = 5 * Real.pi / 16 := by
  let F : ℝ → ℝ := fun u =>
    (5 / 16 : ℝ) * u + (5 / 16) * Real.sin u * Real.cos u +
      (5 / 24) * Real.sin u * (Real.cos u) ^ 3 + (1 / 6) * Real.sin u * (Real.cos u) ^ 5
  have hderiv : ∀ u ∈ Set.uIcc (-Real.pi / 2) (Real.pi / 2),
      HasDerivAt F ((Real.cos u) ^ 6) u := by
    intro u _
    have hs := Real.hasDerivAt_sin u
    have hc := Real.hasDerivAt_cos u
    have h0 : HasDerivAt (fun x : ℝ => (5 / 16 : ℝ) * x) (5 / 16) u := by
      simpa using (hasDerivAt_id u).const_mul (5 / 16 : ℝ)
    have h1 : HasDerivAt (fun x => (5 / 16 : ℝ) * Real.sin x * Real.cos x)
        ((5 / 16) * Real.cos u * Real.cos u + (5 / 16) * Real.sin u * (-Real.sin u)) u :=
      (hs.const_mul (5 / 16)).mul hc
    have h3 : HasDerivAt (fun x => (5 / 24 : ℝ) * Real.sin x * (Real.cos x) ^ 3)
        ((5 / 24) * Real.cos u * (Real.cos u) ^ 3 +
          (5 / 24) * Real.sin u * (3 * (Real.cos u) ^ 2 * (-Real.sin u))) u :=
      (hs.const_mul (5 / 24)).mul (hc.pow 3)
    have h5 : HasDerivAt (fun x => (1 / 6 : ℝ) * Real.sin x * (Real.cos x) ^ 5)
        ((1 / 6) * Real.cos u * (Real.cos u) ^ 5 +
          (1 / 6) * Real.sin u * (5 * (Real.cos u) ^ 4 * (-Real.sin u))) u :=
      (hs.const_mul (1 / 6)).mul (hc.pow 5)
    convert ((h0.add h1).add h3).add h5 using 1
    have hsc := Real.sin_sq_add_cos_sq u
    have hsin2 : (Real.sin u) ^ 2 = 1 - (Real.cos u) ^ 2 := by linarith
    calc (Real.cos u) ^ 6
        = (5 / 16 : ℝ) + ((5 / 16) * (Real.cos u) ^ 2 - (5 / 16) * (1 - (Real.cos u) ^ 2)) +
          ((5 / 24) * (Real.cos u) ^ 4 - (15 / 24) * (1 - (Real.cos u) ^ 2) * (Real.cos u) ^ 2) +
          ((1 / 6) * (Real.cos u) ^ 6 - (5 / 6) * (1 - (Real.cos u) ^ 2) * (Real.cos u) ^ 4) := by
          ring
      _ = _ := by rw [← hsin2]; ring
  have hint : IntervalIntegrable (fun u => (Real.cos u) ^ 6) MeasureTheory.volume
      (-Real.pi / 2) (Real.pi / 2) :=
    (Real.continuous_cos.pow 6).intervalIntegrable _ _
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hint]
  simp only [F, neg_div, Real.cos_neg, Real.cos_pi_div_two]
  ring

/-- Exact continuous participation ratio of the 4D de Sitter `S⁴` spatial-volume profile
`V₃(τ) ∝ cos³(τ/R)` on `[-π/2, π/2]`. -/
noncomputable def prDeSitter4 : ℝ :=
  (∫ u in (-Real.pi / 2)..(Real.pi / 2), (Real.cos u) ^ 3) ^ 2 /
    (Real.pi * ∫ u in (-Real.pi / 2)..(Real.pi / 2), (Real.cos u) ^ 6)

/-- Exact squared-volume integral of the physical `S⁴` profile `deSitterV3 R` over `[-πR/2, πR/2]`. -/
lemma deSitter_sq_integral {R : ℝ} (hR : 0 < R) :
    ∫ τ in (-(Real.pi * R / 2))..(Real.pi * R / 2), (deSitterV3 R τ) ^ 2 =
      (5 / 4) * Real.pi ^ 5 * R ^ 7 := by
  let G : ℝ → ℝ := fun τ =>
    4 * Real.pi ^ 4 * R ^ 7 *
      ((5 / 16 : ℝ) * (τ / R) + (5 / 16) * Real.sin (τ / R) * Real.cos (τ / R) +
        (5 / 24) * Real.sin (τ / R) * (Real.cos (τ / R)) ^ 3 +
        (1 / 6) * Real.sin (τ / R) * (Real.cos (τ / R)) ^ 5)
  have hderiv : ∀ τ ∈ Set.uIcc (-(Real.pi * R / 2)) (Real.pi * R / 2),
      HasDerivAt G ((deSitterV3 R τ) ^ 2) τ := by
    intro τ _
    have hdiv : HasDerivAt (fun t : ℝ => t / R) (1 / R) τ := by
      simpa using (hasDerivAt_id τ).div_const R
    have hs : HasDerivAt (fun t : ℝ => Real.sin (t / R)) (Real.cos (τ / R) * (1 / R)) τ :=
      hdiv.sin
    have hc : HasDerivAt (fun t : ℝ => Real.cos (t / R)) (-Real.sin (τ / R) * (1 / R)) τ :=
      hdiv.cos
    have h0 : HasDerivAt (fun t : ℝ => (5 / 16 : ℝ) * (t / R)) ((5 / 16) * (1 / R)) τ :=
      hdiv.const_mul (5 / 16 : ℝ)
    have h1 : HasDerivAt (fun t => (5 / 16 : ℝ) * Real.sin (t / R) * Real.cos (t / R))
        ((5 / 16) * (Real.cos (τ / R) * (1 / R)) * Real.cos (τ / R) +
          (5 / 16) * Real.sin (τ / R) * (-Real.sin (τ / R) * (1 / R))) τ :=
      (hs.const_mul (5 / 16)).mul hc
    have h3 : HasDerivAt (fun t => (5 / 24 : ℝ) * Real.sin (t / R) * (Real.cos (t / R)) ^ 3)
        ((5 / 24) * (Real.cos (τ / R) * (1 / R)) * (Real.cos (τ / R)) ^ 3 +
          (5 / 24) * Real.sin (τ / R) *
            (3 * (Real.cos (τ / R)) ^ 2 * (-Real.sin (τ / R) * (1 / R)))) τ :=
      (hs.const_mul (5 / 24)).mul (hc.pow 3)
    have h5 : HasDerivAt (fun t => (1 / 6 : ℝ) * Real.sin (t / R) * (Real.cos (t / R)) ^ 5)
        ((1 / 6) * (Real.cos (τ / R) * (1 / R)) * (Real.cos (τ / R)) ^ 5 +
          (1 / 6) * Real.sin (τ / R) *
            (5 * (Real.cos (τ / R)) ^ 4 * (-Real.sin (τ / R) * (1 / R)))) τ :=
      (hs.const_mul (1 / 6)).mul (hc.pow 5)
    convert (((h0.add h1).add h3).add h5).const_mul (4 * Real.pi ^ 4 * R ^ 7) using 1
    unfold deSitterV3
    have hsc := Real.sin_sq_add_cos_sq (τ / R)
    have hsin2 : (Real.sin (τ / R)) ^ 2 = 1 - (Real.cos (τ / R)) ^ 2 := by linarith
    have hRne : R ≠ 0 := hR.ne'
    have hcomb :
        (5 / 16 : ℝ) * (1 / R) +
        ((5 / 16) * (Real.cos (τ / R) * (1 / R)) * Real.cos (τ / R) +
          (5 / 16) * Real.sin (τ / R) * (-Real.sin (τ / R) * (1 / R))) +
        ((5 / 24) * (Real.cos (τ / R) * (1 / R)) * (Real.cos (τ / R)) ^ 3 +
          (5 / 24) * Real.sin (τ / R) *
            (3 * (Real.cos (τ / R)) ^ 2 * (-Real.sin (τ / R) * (1 / R)))) +
        ((1 / 6) * (Real.cos (τ / R) * (1 / R)) * (Real.cos (τ / R)) ^ 5 +
          (1 / 6) * Real.sin (τ / R) *
            (5 * (Real.cos (τ / R)) ^ 4 * (-Real.sin (τ / R) * (1 / R)))) =
        (Real.cos (τ / R)) ^ 6 / R := by
      have htmp :
          (5 / 16 : ℝ) + ((5 / 16) * (Real.cos (τ / R)) ^ 2 - (5 / 16) * (Real.sin (τ / R)) ^ 2) +
          ((5 / 24) * (Real.cos (τ / R)) ^ 4 -
            (15 / 24) * (Real.sin (τ / R)) ^ 2 * (Real.cos (τ / R)) ^ 2) +
          ((1 / 6) * (Real.cos (τ / R)) ^ 6 -
            (5 / 6) * (Real.sin (τ / R)) ^ 2 * (Real.cos (τ / R)) ^ 4) =
          (Real.cos (τ / R)) ^ 6 := by
        rw [hsin2]; ring
      calc _ = ((5 / 16 : ℝ) + ((5 / 16) * (Real.cos (τ / R)) ^ 2 - (5 / 16) * (Real.sin (τ / R)) ^ 2) +
          ((5 / 24) * (Real.cos (τ / R)) ^ 4 -
            (15 / 24) * (Real.sin (τ / R)) ^ 2 * (Real.cos (τ / R)) ^ 2) +
          ((1 / 6) * (Real.cos (τ / R)) ^ 6 -
            (5 / 6) * (Real.sin (τ / R)) ^ 2 * (Real.cos (τ / R)) ^ 4)) / R := by ring
        _ = (Real.cos (τ / R)) ^ 6 / R := by rw [htmp]
    rw [hcomb]
    field_simp [hRne]
    ring
  have hint : IntervalIntegrable (fun τ => (deSitterV3 R τ) ^ 2) MeasureTheory.volume
      (-(Real.pi * R / 2)) (Real.pi * R / 2) := by
    have hcont : Continuous (fun τ => (deSitterV3 R τ) ^ 2) := by
      unfold deSitterV3
      fun_prop
    exact hcont.intervalIntegrable _ _
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hint]
  have harg_hi : Real.pi * R / 2 / R = Real.pi / 2 := by field_simp [hR.ne']
  have harg_lo : -(Real.pi * R / 2) / R = -(Real.pi / 2) := by field_simp [hR.ne']
  simp only [G, harg_hi, harg_lo, Real.cos_neg, Real.cos_pi_div_two]
  ring

/-- **Exact Analytical 4D de Sitter Participation Ratio & Strict Numerical Enclosure:**
`prDeSitter4 = 256 / (45 π²) ∈ (1 / 2, 3 / 5)` (`≈ 0.5764`), and equals the `R`-invariant
continuous participation ratio of `deSitterV3 R` for every `R > 0`. -/
theorem deSitter_participation_ratio_exact :
    prDeSitter4 = 256 / (45 * Real.pi ^ 2) ∧
    (1 / 2 : ℝ) < prDeSitter4 ∧
    prDeSitter4 < (3 / 5 : ℝ) ∧
    (∀ R : ℝ, 0 < R →
      (∫ τ in (-(Real.pi * R / 2))..(Real.pi * R / 2), deSitterV3 R τ) ^ 2 /
        ((Real.pi * R) *
          ∫ τ in (-(Real.pi * R / 2))..(Real.pi * R / 2), (deSitterV3 R τ) ^ 2) =
      prDeSitter4) := by
  have hval : prDeSitter4 = 256 / (45 * Real.pi ^ 2) := by
    unfold prDeSitter4
    rw [integral_cos_cube, integral_cos_six]
    have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
    field_simp [hpi]
    ring
  have hpi_lo : (3.14 : ℝ) < Real.pi := Real.pi_gt_d2
  have hpi_hi : Real.pi < (3.15 : ℝ) := Real.pi_lt_d2
  have hden_pos : 0 < 45 * Real.pi ^ 2 := by positivity
  have hgt : (1 / 2 : ℝ) < prDeSitter4 := by
    rw [hval, div_lt_div_iff₀ (by norm_num : (0 : ℝ) < 2) hden_pos]
    nlinarith
  have hlt : prDeSitter4 < (3 / 5 : ℝ) := by
    rw [hval, div_lt_div_iff₀ hden_pos (by norm_num : (0 : ℝ) < 5)]
    nlinarith
  have hRinv : ∀ R : ℝ, 0 < R →
      (∫ τ in (-(Real.pi * R / 2))..(Real.pi * R / 2), deSitterV3 R τ) ^ 2 /
        ((Real.pi * R) *
          ∫ τ in (-(Real.pi * R / 2))..(Real.pi * R / 2), (deSitterV3 R τ) ^ 2) =
      prDeSitter4 := by
    intro R hR
    rw [deSitter_total_4volume hR, deSitter_sq_integral hR, hval]
    have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
    have hRne : R ≠ 0 := hR.ne'
    field_simp [hpi, hRne]
    ring
  exact ⟨hval, hgt, hlt, hRinv⟩

/-- Discrete `T`-slice Coherence Capital of a temporal spatial-volume profile `V : Fin T → ℝ`:
`sliceCapital I_phi V = Foundation.Rung0.capital I_phi (prVert V)`. -/
noncomputable def sliceCapital (I_phi : ℝ) {T : ℕ} (V : Fin T → ℝ) : ℝ :=
  capital I_phi (prVert V)

/-- **Part 4 Headline Theorem (Module 50, `.rooted` to `Capital.capital` & `Spine.clr`):**
Unifies the exact analytical de Sitter `S⁴` participation ratio `256 / (45 π²) ∈ (1/2, 3/5)`
with three exact Coherence Capital / `Spine.clr` CDT phase-separation bounds:
1. **Phase-B Time-Collapse Suppression:** a single time slice carrying fraction `f > 0` forces
   `prVert V ≤ 1 / (T f²)` and diverging penalty
   `-Real.log (capital I_phi (prVert V)) ≥ Real.log (T f²)` for any `I_phi ∈ (0, 1]`
   (with `prVert V < prDeSitter4` whenever `2 ≤ T f²`);
2. **Phase-A Inter-Slice Decoupling Melting (`Spine.clr`):** for any `η > 0` and subcritical
   inter-slice coupling gain `0 < r_TL ≤ 4`, `∀ K > 0, clr η (1 / r_TL) 0 K < 0`, so `K = 0` is
   the unique non-negative equilibrium with `capital (R0 0) 0 = 0` and
   `sliceCapital (R0 0) V = 0`;
3. **Phase-C Coherent de Sitter Existence (`Spine.clr` & `Capital.capital`):** for any `η > 0`
   and supercritical inter-slice coupling gain `4 < r_TL`, there exists `K* ∈ (0, r_TL / 2)`
   solving `clr η (1 / r_TL) 0 K* = 0` with strictly positive inter-slice coherence
   `0 < capital (R0 K*) K*` AND strictly positive de Sitter capital
   `0 < capital (R0 K*) prDeSitter4`. -/
theorem cdt_coherence_capital_phase_separation :
    (prDeSitter4 = 256 / (45 * Real.pi ^ 2) ∧
      (1 / 2 : ℝ) < prDeSitter4 ∧ prDeSitter4 < (3 / 5 : ℝ) ∧
      ∀ R : ℝ, 0 < R →
        (∫ τ in (-(Real.pi * R / 2))..(Real.pi * R / 2), deSitterV3 R τ) ^ 2 /
          ((Real.pi * R) *
            ∫ τ in (-(Real.pi * R / 2))..(Real.pi * R / 2), (deSitterV3 R τ) ^ 2) =
        prDeSitter4) ∧
    (∀ (T : ℕ), 0 < T → ∀ (V : Fin T → ℝ),
      (∀ t, 0 ≤ V t) → (0 < ∑ t : Fin T, V t) → ∀ (t₀ : Fin T),
      let f := V t₀ / ∑ t : Fin T, V t
      0 < f →
        prVert V ≤ 1 / ((T : ℝ) * f ^ 2) ∧
        (∀ I_phi : ℝ, 0 < I_phi → I_phi ≤ 1 →
          sliceCapital I_phi V = capital I_phi (prVert V) ∧
          Real.log ((T : ℝ) * f ^ 2) ≤ -Real.log (capital I_phi (prVert V))) ∧
        (2 ≤ (T : ℝ) * f ^ 2 → prVert V < prDeSitter4)) ∧
    (∀ η r_TL : ℝ, 0 < η → 0 < r_TL → r_TL ≤ 4 →
      (∀ K : ℝ, 0 < K → clr η (1 / r_TL) 0 K < 0) ∧
      (∀ K : ℝ, 0 ≤ K → (clr η (1 / r_TL) 0 K = 0 ↔ K = 0)) ∧
      capital (Foundation.Bessel.R0 0) 0 = 0 ∧
      (∀ (T : ℕ) (V : Fin T → ℝ), sliceCapital (Foundation.Bessel.R0 0) V = 0)) ∧
    (∀ η r_TL : ℝ, 0 < η → 4 < r_TL →
      ∃ K_star : ℝ,
        0 < K_star ∧ K_star < r_TL / 2 ∧
        clr η (1 / r_TL) 0 K_star = 0 ∧
        0 < capital (Foundation.Bessel.R0 K_star) K_star ∧
        0 < capital (Foundation.Bessel.R0 K_star) prDeSitter4) := by
  have hpr := deSitter_participation_ratio_exact
  refine ⟨hpr, ?_, ?_, ?_⟩
  · intro T hT V hV hsum t₀ f hf
    have hhub := prVert_singular_hub_upper_bound hT hV hsum t₀ hf
    refine ⟨hhub.1, fun I_phi hIpos hIle => ⟨rfl, ?_⟩, fun hTf2 => ?_⟩
    · unfold capital
      exact hhub.2 I_phi hIpos hIle
    · have hle_half : 1 / ((T : ℝ) * f ^ 2) ≤ 1 / 2 := by
        rw [div_le_div_iff₀ (by linarith) (by norm_num : (0 : ℝ) < 2)]
        linarith
      linarith [hhub.1, hpr.2.1]
  · intro η r_TL hη hr_pos hr_le
    have hsub := clr_subcritical_melted_unique hη hr_pos hr_le
    refine ⟨hsub.1, hsub.2.1, hsub.2.2, fun T V => ?_⟩
    unfold sliceCapital capital
    rw [clr_supercritical_ordered_equilibrium_exists.1]
    ring
  · intro η r_TL hη hr_gt
    obtain ⟨K_star, hpos, hlt, hclr, hR0_pos, _, _, hcap_pos⟩ :=
      clr_supercritical_positive_capital hη hr_gt
    have hdS_pos : 0 < capital (Foundation.Bessel.R0 K_star) prDeSitter4 := by
      unfold capital
      exact mul_pos hR0_pos (lt_trans (by norm_num : (0 : ℝ) < 1 / 2) hpr.2.1)
    exact ⟨K_star, hpos, hlt, hclr, hcap_pos, hdS_pos⟩

end CDTCoherenceCapitalPhaseSeparation

/-! ## Registered Rung-2 `NodeMeta` Entries (4 Parts) -/

section RegisteredNodes

def node_four_dim_cdt_combinatorial_reduction_moves_and_action : NodeMeta :=
  { decl := ``four_dim_cdt_combinatorial_reduction_moves_and_action,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod48.{FVector4, euler4, ds1, ds2, dehn_sommerville_N2_formula}",
      "MODEL: 10-count causal 4D CDT face vector CDT4FVector (9 fields N0, N1_SL, N1_TL, N2_SL, N2_TL, N3_SL, N3_TL, N4_41, N4_32 with total N4 = N4_41 + N4_32), closed foliated S¹ × S³ predicate IsClosedCDT4, concrete strictly-positive two-minimal-∂Δ⁴-slice (N0=10, N3_SL=10) f-vector witness minimalCDT4Witness (N4_41=20, N4_32=10, N4=30; non-vacuity witness, not claiming algebraic minimality over all IsClosedCDT4), all 7 canonical 4D CDT moves CDT4Move (m28, m82, m46, m64, m24, m42, m33), and 5-term linear Regge action S_regge_lin vs 3-parameter AJL action S_CDT",
      "SCOPE: proves exact even-parity of both causal 4-simplex classes (Even N4_41 ∧ Even N4_32 ∧ Even (N4_41 + N4_32)), exact reduction of all 6 dependent counts to (N0, N4_41, N4_32), concrete positive S¹ × S³ witness certification, invariance of IsClosedCDT4 / euler4 = 0 / ds1 / ds2 / even-parity and exact inverse cancellation across all 7 moves and arbitrary finite move sequences, and unique reduction of every linear Regge–Einstein action to S_CDT κ0 κ4 Δ (collapsing at Δ = 0 to -κ0 N0 + κ4 N4). HARD BOUNDARY: exact causal f-vector combinatorics, move-transition arithmetic, and linear action algebra only; does NOT formalize geometric simplicial surgery on foliated 4-complexes, ergodicity of CDT moves, or Monte Carlo dynamics"
    ],
    title := "PART 1 (MOD 50) — EXACT 4D CDT (S¹ × S³) 10-COUNT COMBINATORIAL REDUCTION, EVEN-PARITY THEOREM, 7 CAUSAL MOVES & LINEAR AJL ACTION EQUIVALENCE: proves Even N4_41 ∧ Even N4_32, unique 3-parameter reduction to (N0, N4_41, N4_32), concrete positive S¹ × S³ witness, move-sequence invariance + invertibility, and unique collapse of linear Regge actions to S_CDT κ0 κ4 Δ",
    paper := "Foundation/Rung2_Matter_3D/FourDimCausalTriangulationsAndWickReggeAction.lean (Module 50, Part 1)" }

def node_cdt4_wick_rotation_threshold_and_lorentzian_pos : NodeMeta :=
  { decl := ``cdt4_wick_rotation_threshold_and_lorentzian_pos,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: first-principles 6 × 6 Cayley–Menger matrix cayleyMenger5 on squared edge-length functions edgeSq41 αE and edgeSq32 αE, squared 4-volumes volSq41 αE and volSq32 αE, and physical AJL Wick-rotation arc wickArc r φ = -r * exp(-i φ) in αE = -α",
      "SCOPE: proves exact 6 × 6 determinants det(CM_41) = -(8 αE - 3) and det(CM_32) = -(12 αE - 7) directly from Matrix.det via exact unit lower-triangular elimination, exact squared 4-volumes (8 αE - 3)/9216 and (12 αE - 7)/9216 unifying at αE = 1 to √5 / 96, sharp Ambjørn–Jurkiewicz–Loll Euclidean positivity threshold (0 < volSq41 αE ∧ 0 < volSq32 αE ↔ 7/12 < αE), universal Lorentzian positivity for all α > 0, and both-half-plane complex branch-point avoidance (∀ z : ℂ, z.im ≠ 0 → 8z - 3 ≠ 0 ∧ 12z - 7 ≠ 0) explicitly instantiated along wickArc r φ = -r * exp(-i φ) (φ = 0 ↦ -r Lorentzian, φ = π ↦ +r Euclidean with positivity when 7/12 < r, upper half-plane Im αE = r sin φ > 0 ⇔ AJL convergent lower half-plane Im α < 0 in α = -αE for φ ∈ (0, π)). HARD BOUNDARY: exact Cayley–Menger 4-simplex determinants, volume positivity thresholds, and complex off-real-axis branch-point avoidance only; does NOT formalize full complex contour integration of all Regge dihedral-angle terms or non-perturbative path-integral Wick equivalence"
    ],
    title := "PART 2 (MOD 50) — EXACT 6 × 6 CAYLEY–MENGER (4,1) & (3,2) 4-SIMPLEX VOLUMES, α_E > 7/12 WICK-ROTATION THRESHOLD & UPPER-HALF-PLANE α_E (LOWER-HALF-PLANE α) BRANCH-POINT AVOIDANCE: proves det(CM_41) = -(8αE - 3), det(CM_32) = -(12αE - 7), equilateral √5/96 bridge, Euclidean threshold αE > 7/12, universal Lorentzian positivity for α > 0, and zero branch points off ℝ along wickArc r φ = -r exp(-i φ)",
    paper := "Foundation/Rung2_Matter_3D/FourDimCausalTriangulationsAndWickReggeAction.lean (Module 50, Part 2)" }

def node_deSitter_volume_profile_dH4_scaling_and_minisuperspace_stationarity : NodeMeta :=
  { decl := ``deSitter_volume_profile_dH4_scaling_and_minisuperspace_stationarity,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: macroscopic 4D Euclidean de Sitter S⁴ spatial-volume profile deSitterV3 R τ = 2π² R³ cos³(τ/R) and continuum CDT minisuperspace Euler–Lagrange equation for V(τ) = (a cos(τ/R))³ on (-πR/2, πR/2)",
      "SCOPE: proves ∫_{-π/2}^{π/2} cos³ u du = 4/3, exact total S⁴ 4-volume ∫_{-πR/2}^{πR/2} deSitterV3 R τ dτ = (8/3) π² R⁴, exact d_H = 4 Hausdorff scaling ratios T_ext⁴ = (3/8) π² V₄ and V_{3,max}⁴ = (27/32) π² V₄³, exact (V τ)^(-2/3) = 1 / (a cos(τ/R))² and continuum minisuperspace Euler–Lagrange stationarity d/dτ(2 V'/V) + (V'/V)² - (ω_dS/3) (V τ)^(-2/3) + lam_dS = 0 (ω_dS = 9 a²/R², lam_dS = 9/R²) via explicit HasDerivAt, bridged directly to deSitterV3 R via deSitterV3_eq_cube_form and explicitly instantiated in deSitterV3_minisuperspace_euler_lagrange with R-independent ω_S4 = 9 (2π²)^{2/3}. HARD BOUNDARY: exact continuum S⁴ integration, scaling algebra, and classical minisuperspace Euler–Lagrange identity only; does NOT prove non-perturbative path-integral convergence or dynamical emergence of S⁴ from discrete CDT"
    ],
    title := "PART 3 (MOD 50) — EXACT 4D DE SITTER S⁴ VOLUME PROFILE V₃(τ) = 2π² R³ cos³(τ/R), d_H = 4 HAUSDORFF SCALING & CONTINUUM MINISUPERSPACE EULER–LAGRANGE STATIONARITY: proves Vol(S⁴) = (8/3)π² R⁴, T_ext⁴ = (3/8)π² V₄, V_{3,max}⁴ = (27/32)π² V₄³, and exact Euler–Lagrange residual ≡ 0 on (-πR/2, πR/2) including round-S⁴ ω_S4 = 9 (2π²)^{2/3}",
    paper := "Foundation/Rung2_Matter_3D/FourDimCausalTriangulationsAndWickReggeAction.lean (Module 50, Part 3)" }

def node_cdt_coherence_capital_phase_separation : NodeMeta :=
  { decl := ``cdt_coherence_capital_phase_separation,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.{capital, Spine.clr}, Foundation.Bessel.R0, Mod47.clr_supercritical_ordered_equilibrium_exists, and Mod48.{prVert, prVert_singular_hub_upper_bound, clr_subcritical_melted_unique, clr_supercritical_positive_capital}",
      "MODEL: continuous 4D de Sitter participation ratio prDeSitter4 = (∫ cos³)² / (π ∫ cos⁶) and discrete T-slice Coherence Capital sliceCapital I_phi V = capital I_phi (prVert V)",
      "SCOPE: proves ∫_{-π/2}^{π/2} cos⁶ u du = 5π/16, exact analytical prDeSitter4 = 256/(45 π²) ∈ (1/2, 3/5) and R-invariance for deSitterV3 R, Phase-B single-slice time-collapse suppression prVert V ≤ 1/(T f²) with diverging log-capital penalty -log(capital I_phi (prVert V)) ≥ log(T f²) (with prVert V < prDeSitter4 whenever 2 ≤ T f²), Phase-A subcritical inter-slice Spine.clr decoupling melting (0 < r_TL ≤ 4 ⟹ unique K* = 0, capital = 0, sliceCapital = 0), and Phase-C supercritical inter-slice Spine.clr ordered existence (4 < r_TL ⟹ ∃ K* ∈ (0, r_TL/2), capital (R0 K*) K* > 0 ∧ capital (R0 K*) prDeSitter4 > 0). HARD BOUNDARY: exact analytical S⁴ participation ratio, discrete temporal-slice anti-collapse bounds, and single-coupling Spine.clr / Capital.capital phase separation only; does NOT constitute a non-perturbative proof of spectral-dimension flow d_S → 4.00 or full CDT phase-diagram convergence"
    ],
    title := "PART 4 (MOD 50) — EXACT DE SITTER PARTICIPATION RATIO 256/(45 π²) ∈ (1/2, 3/5), PHASE-B TIME-COLLAPSE SUPPRESSION & PHASE-A/C SPINE.CLR COHERENCE CAPITAL SEPARATION: proves exact continuous S⁴ PR, diverging Phase-B log-capital penalty, Phase-A subcritical Spine.clr melting, and Phase-C supercritical ordered de Sitter capital > 0",
    paper := "Foundation/Rung2_Matter_3D/FourDimCausalTriangulationsAndWickReggeAction.lean (Module 50, Part 4)" }

end RegisteredNodes

end Foundation.Rung2.FourDimCausalTriangulationsAndWickReggeAction
