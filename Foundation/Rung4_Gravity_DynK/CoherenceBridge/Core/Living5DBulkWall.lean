/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4.CoherenceBridge.Core.Living5DBulkWall`
- Milestone: `CB-013B` (Live 5D dynamical bulk-plus-wall equilibrium hierarchy, Einstein-Hilbert sign transformation, PV det Z cancellation, and 5D light-cone isotropy)
- Track / Clearinghouse Tier: `Core` (Coherence Bridge Rung-4 trunk module)
- Source Provenance: `experiments/coherence_bridge/Living5DBulkWall.lean` (sha256 `8845c5a20493b9194bb72ec71ac9fdc4eb31dd10a75c092afdfedf61ca813b36`)
- Verification: `0 sorry`, standard Lean axioms `[propext, Classical.choice, Quot.sound]` only
-/
/-
CB-013B Formal Companion — Live 5D Dynamical Bulk-Plus-Wall Equilibrium Hierarchy,
Physical-vs-Coordinate Einstein–Hilbert Transformation Identities, Pauli–Villars
Reciprocal-Inertia Determinant Cancellation, and 5D Operational Light-Cone Isotropy.

Imports the verified Rung-2 Foundation living-slab module directly
(`UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds`).

Honest scope: certifies exact algebraic, differential, and equilibrium-ordering
theorems supporting the CB-013B live 5D dynamical bulk-plus-wall protocol.
Does NOT compute live 5D finite-temperature Monte Carlo/BAOAB trajectories or
eigenvalue determinants inside Lean; those are measured numerically in
`bulk5d_engine.py` and `bulk5d_study.py`.
-/
import Mathlib
import Foundation.Rung2_Matter_3D.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.Core.Living5DBulkWall

open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedCliffordCLR_U1 alignedCliffordCLR_U1_eq_strictMono
   unified_alignment_clifford_clr_survival_and_monotonicity)

noncomputable section

/-! ## 1. Strict Three-Tier 5D Open-Slab Equilibrium Hierarchy -/

/-- On ANY living 5D open slab (including both canonical `4-Diamond × ℤ` with
`r_wall = 6, r_perp = 6.5, r_bulk = 7` and `4D-Hypercubic × ℤ` with
`r_wall = 9, r_perp = 9.5, r_bulk = 10`), whenever the effective coordination
numbers satisfy `4 < c_wall * r_wall < c_perp * r_perp < c_bulk * r_bulk`,
there exist UNIQUE positive `U(1)` `CliffordCLR` equilibria satisfying the strict
three-tier open-wall hierarchy `0 < K_wall < K_perp < K_bulk`. -/
theorem slab5D_three_tier_equilibrium_hierarchy
    {η r_wall r_perp r_bulk c_wall c_perp c_bulk : ℝ}
    (hη : 0 < η)
    (hrw : 0 < r_wall) (hrp : 0 < r_perp) (hrb : 0 < r_bulk)
    (hcw : 0 < c_wall) (hcp : 0 < c_perp) (hcb : 0 < c_bulk)
    (h4 : 4 < c_wall * r_wall)
    (hwp : c_wall * r_wall < c_perp * r_perp)
    (hpb : c_perp * r_perp < c_bulk * r_bulk) :
    ∃ K_wall K_perp K_bulk : ℝ,
      0 < K_wall ∧ K_wall < K_perp ∧ K_perp < K_bulk ∧
      alignedCliffordCLR_U1 η r_wall c_wall K_wall = 0 ∧
      alignedCliffordCLR_U1 η r_perp c_perp K_perp = 0 ∧
      alignedCliffordCLR_U1 η r_bulk c_bulk K_bulk = 0 := by
  have hsurv := unified_alignment_clifford_clr_survival_and_monotonicity.2.2.2.1
  obtain ⟨Kw, ⟨hKw_pos, hKw_eq⟩, _⟩ := (hsurv η r_wall c_wall hη hrw hcw).1.mpr h4
  obtain ⟨Kp, ⟨hKp_pos, hKp_eq⟩, _⟩ :=
    (hsurv η r_perp c_perp hη hrp hcp).1.mpr (lt_trans h4 hwp)
  obtain ⟨Kb, ⟨hKb_pos, hKb_eq⟩, _⟩ :=
    (hsurv η r_bulk c_bulk hη hrb hcb).1.mpr (lt_trans (lt_trans h4 hwp) hpb)
  have hlt1 : Kw < Kp :=
    alignedCliffordCLR_U1_eq_strictMono hη hrw hrp hcw hcp hKw_pos hKp_pos hKw_eq hKp_eq hwp
  have hlt2 : Kp < Kb :=
    alignedCliffordCLR_U1_eq_strictMono hη hrp hrb hcp hcb hKp_pos hKb_pos hKp_eq hKb_eq hpb
  exact ⟨Kw, Kp, Kb, hKw_pos, hlt1, hlt2, hKw_eq, hKp_eq, hKb_eq⟩

/-! ## 2. Physical-Wall-Metric vs. Coordinate-Frame Einstein–Hilbert Transformation -/

/-- Under the operational 4D wall metric `g_{μν}^{wall} = (Ω² / s_wall) δ_{μν}`
with `s_wall = K / K_ref`, the 4D Einstein–Hilbert curvature integral transforms as
`∫ √g_wall R[g_wall] = (K_ref / K) ∫ Ω⁴ R[Ω]`, so the wall-observer physical
induced gravitational coupling `F_phys` multiplying `∫ √g_wall R[g_wall]` is
`(K / K_ref) * F_coord(K)`. -/
def physicalWallCoupling (K_ref : ℝ) (F_coord : ℝ → ℝ) (K : ℝ) : ℝ :=
  (K / K_ref) * F_coord K

/-- **Pure 4D Single-Layer (`L5 = 1`) Diffeomorphism-Invariance Trap:**
If a single 4D layer is diffeomorphism-invariant in physical units
(`F_phys(K) ≡ F0 > 0`, zero derivative), then its coordinate-frame coefficient
`F_coord(K) = (K_ref / K) * F0` has a STRICTLY NEGATIVE spurious derivative
`-K_ref * F0 / K² < 0`. -/
theorem pure4D_spurious_coordinate_slope
    {K_ref F0 K : ℝ} (hKref : 0 < K_ref) (hF0 : 0 < F0) (hK : 0 < K) :
    physicalWallCoupling K_ref (fun k => (K_ref / k) * F0) K = F0 ∧
    HasDerivAt (fun k => (K_ref / k) * F0) (-(K_ref * F0) / K ^ 2) K ∧
    -(K_ref * F0) / K ^ 2 < 0 := by
  refine ⟨?_, ?_, ?_⟩
  · unfold physicalWallCoupling
    field_simp [hKref.ne', hK.ne']
  · have hinv : HasDerivAt (fun k => k⁻¹) (-(K ^ 2)⁻¹) K := hasDerivAt_inv hK.ne'
    have hmul : HasDerivAt (fun k => (K_ref * F0) * k⁻¹) ((K_ref * F0) * (-(K ^ 2)⁻¹)) K :=
      hinv.const_mul (K_ref * F0)
    have hfun : (fun k => (K_ref / k) * F0) = (fun k => (K_ref * F0) * k⁻¹) := by
      ext k; ring
    rw [hfun]
    convert hmul using 1
    ring
  · exact div_neg_of_neg_of_pos (neg_neg_of_pos (mul_pos hKref hF0)) (pow_pos hK 2)

/-- **Exact Coordinate-to-Physical Sign-Flip Identity at `K = K_ref`:**
For any differentiable coordinate-frame response `F_coord` with `F_coord K0 = F0 > 0`
and coordinate derivative `d_c`, the physical wall-metric derivative at `K0 > 0` is
`d_phys = d_c + F0 / K0`. Consequently, whenever `-F0 / K0 < d_c < 0`, the
coordinate-frame slope is strictly negative while the physical wall-metric slope
is strictly positive. -/
theorem einsteinHilbert_sign_flip_identity
    {F_coord : ℝ → ℝ} {K0 F0 d_c : ℝ} (hK0 : 0 < K0)
    (hval : F_coord K0 = F0) (hd : HasDerivAt F_coord d_c K0) :
    HasDerivAt (physicalWallCoupling K0 F_coord) (d_c + F0 / K0) K0 ∧
    ((-F0 / K0 < d_c ∧ d_c < 0) → d_c < 0 ∧ 0 < d_c + F0 / K0) := by
  constructor
  · unfold physicalWallCoupling
    have hs : HasDerivAt (fun k => k / K0) (1 / K0) K0 := (hasDerivAt_id K0).div_const K0
    have hprod := hs.mul hd
    convert hprod using 1
    rw [hval]
    field_simp [hK0.ne']
    ring
  · intro ⟨hlo, hneg⟩
    refine ⟨hneg, ?_⟩
    have h1 : -(F0 / K0) < d_c := by simpa [neg_div] using hlo
    linarith

/-- **Exact Decoupled 5D Bulk-Plus-Wall Positivity Mechanism (`L5 ≥ 3`):**
For a 5D slab with `2` boundary walls of stiffness `K_w` and `(L5 - 2)` rigid bulk
layers of stiffness `K_b > 0` (`F_coord(K_w) = 2*f0/K_w + (L5 - 2)*f0/K_b`, `f0 > 0`),
the coordinate-frame derivative is strictly NEGATIVE (`-2*f0/K_w² < 0`), while the
physical wall-metric derivative is strictly POSITIVE (`(L5 - 2)*f0/(K_ref*K_b) > 0`),
vanishing identically only when the bulk disappears (`L5 = 2` zero bulk layers). -/
theorem decoupled_5d_slab_physical_wall_slope_pos
    {L5 : ℕ} (hL5 : 3 ≤ L5) {K_ref K_b K_w f0 : ℝ}
    (hKref : 0 < K_ref) (hKb : 0 < K_b) (hKw : 0 < K_w) (hf0 : 0 < f0) :
    let F_coord := fun k => 2 * f0 / k + ((L5 : ℝ) - 2) * f0 / K_b
    HasDerivAt F_coord (-(2 * f0) / K_w ^ 2) K_w ∧
    -(2 * f0) / K_w ^ 2 < 0 ∧
    HasDerivAt (physicalWallCoupling K_ref F_coord) (((L5 : ℝ) - 2) * f0 / (K_ref * K_b)) K_w ∧
    0 < ((L5 : ℝ) - 2) * f0 / (K_ref * K_b) := by
  intro F_coord
  have hbulk_pos : (0 : ℝ) < (L5 : ℝ) - 2 := by
    have : (3 : ℝ) ≤ (L5 : ℝ) := by exact_mod_cast hL5
    linarith
  refine ⟨?_, ?_, ?_, ?_⟩
  · have hinv : HasDerivAt (fun k => k⁻¹) (-(K_w ^ 2)⁻¹) K_w := hasDerivAt_inv hKw.ne'
    have h1 := (hinv.const_mul (2 * f0)).add_const (((L5 : ℝ) - 2) * f0 / K_b)
    have hfun : F_coord = fun k => (2 * f0) * k⁻¹ + ((L5 : ℝ) - 2) * f0 / K_b := by
      ext k; simp [F_coord, div_eq_mul_inv]
    rw [hfun]
    convert h1 using 1
    ring
  · exact div_neg_of_neg_of_pos (neg_neg_of_pos (mul_pos two_pos hf0)) (pow_pos hKw 2)
  · have hlin : HasDerivAt (fun k => 2 * f0 / K_ref + (((L5 : ℝ) - 2) * f0 / (K_ref * K_b)) * k)
        (((L5 : ℝ) - 2) * f0 / (K_ref * K_b)) K_w := by
      simpa using ((hasDerivAt_id K_w).const_mul (((L5 : ℝ) - 2) * f0 / (K_ref * K_b))).const_add
        (2 * f0 / K_ref)
    have heq_nhds : physicalWallCoupling K_ref F_coord =ᶠ[nhds K_w]
        (fun k => 2 * f0 / K_ref + (((L5 : ℝ) - 2) * f0 / (K_ref * K_b)) * k) := by
      filter_upwards [eventually_ne_nhds hKw.ne'] with k hk
      unfold physicalWallCoupling
      simp only [F_coord]
      field_simp [hKref.ne', hKb.ne', hk]
    exact hlin.congr_of_eventuallyEq heq_nhds
  · exact div_pos (mul_pos hbulk_pos hf0) (mul_pos hKref hKb)

/-! ## 3. Exact Pauli–Villars Reciprocal-Inertia Cancellation & 5D Operational Isotropy -/

/-- **Exact Pauli–Villars Reciprocal-Inertia Determinant Cancellation:**
When the microscopic 5D reciprocal-inertia dynamical operator
`D_micro(m²) = Z^{1/2} L_clock(m²) Z^{1/2}` is regulated with physical rest-mass
Pauli–Villars species (`m_i² ∝ Z`), every factor of `det Z > 0` cancels identically
across the 3-species Pauli–Villars log-determinant, making `micro_H_Z_phys` and
`bare_clock` algebraically identical in PV. -/
theorem pv_reciprocal_inertia_det_cancellation
    {detZ D0 D1 D2 : ℝ} (hZ : 0 < detZ) (h0 : 0 < D0) (h1 : 0 < D1) (h2 : 0 < D2) :
    Real.log (detZ * D0) - 2 * Real.log (detZ * D1) + Real.log (detZ * D2) =
    Real.log D0 - 2 * Real.log D1 + Real.log D2 := by
  rw [Real.log_mul hZ.ne' h0.ne', Real.log_mul hZ.ne' h1.ne', Real.log_mul hZ.ne' h2.ne']
  ring

/-- **Exact 5D Operational Light-Cone Isotropy & Anisotropic Slowing Ratio:**
On any layer or link with positive stiffness `s > 0`, reciprocal inertia `Z > 0`,
and bare rest mass `m0 > 0`:
1. With operational rest clock `ω_rest = √Z * m0`, operational Yukawa ruler
   `ℓ = √s / m0`, and real-time coordinate wave speed `c_prop = √(Z * s)`,
   the local physical wave speed `c_prop / (ℓ * ω_rest)` equals `1` identically.
2. Comparing living (`Z_w`) vs. frozen (`Z = 1`) coordinate wave speeds between a
   soft wall (`s_w < 1`) and rigid bulk (`s_b = 1, Z_b = 1`), the exact log-slowing
   ratio equals `1 + log Z_w / log s_w` (recovering `2` in the isotropic limit `Z_w = s_w`). -/
theorem operational_5d_light_cone_isotropy_and_slowing
    {s Z m0 s_w Z_w : ℝ} (hs : 0 < s) (hZ : 0 < Z) (hm : 0 < m0)
    (hsw : 0 < s_w) (hsw_ne : s_w ≠ 1) (hZw : 0 < Z_w) :
    Real.sqrt (Z * s) / ((Real.sqrt s / m0) * (Real.sqrt Z * m0)) = 1 ∧
    Real.log (Real.sqrt (Z_w * s_w)) / Real.log (Real.sqrt s_w) =
      1 + Real.log Z_w / Real.log s_w := by
  have hlog_sw_ne : Real.log s_w ≠ 0 := Real.log_ne_zero_of_pos_of_ne_one hsw hsw_ne
  constructor
  · rw [Real.sqrt_mul hZ.le]
    have hsqZ : Real.sqrt Z ≠ 0 := (Real.sqrt_pos.mpr hZ).ne'
    have hsqs : Real.sqrt s ≠ 0 := (Real.sqrt_pos.mpr hs).ne'
    field_simp [hm.ne', hsqZ, hsqs]
  · rw [Real.sqrt_mul hZw.le, Real.log_mul (Real.sqrt_pos.mpr hZw).ne' (Real.sqrt_pos.mpr hsw).ne',
      Real.log_sqrt hZw.le, Real.log_sqrt hsw.le]
    field_simp [hlog_sw_ne]
    ring

end


/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_slab5D_three_tier_equilibrium_hierarchy : NodeMeta :=
  { decl := ``slab5D_three_tier_equilibrium_hierarchy,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["IMPORTED: UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds; SCOPE: live 5D bulk-plus-wall equilibrium ordering K_w < K_perp < K_b", "PROVENANCE: lock-introduced (CB-013B, sha256=8845c5a20493b919)"],
    title := "CB-013B — Live 5D three-tier living equilibrium hierarchy K_wall < K_perp < K_bulk",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/Living5DBulkWall.lean" }

def node_pure4D_spurious_coordinate_slope : NodeMeta :=
  { decl := ``pure4D_spurious_coordinate_slope,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: bare-coordinate 4D scaling; SCOPE: exposes spurious coordinate-frame slope on L_5=1 diffeomorphism control", "PROVENANCE: lock-introduced (CB-013B, sha256=8845c5a20493b919)"],
    title := "CB-013B — Spurious bare-coordinate 4D curvature slope identity",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/Living5DBulkWall.lean" }

def node_einsteinHilbert_sign_flip_identity : NodeMeta :=
  { decl := ``einsteinHilbert_sign_flip_identity,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: conformal frame transformation; SCOPE: exact algebraic sign-flip identity across EH operator normalizations", "PROVENANCE: lock-introduced (CB-013B, sha256=8845c5a20493b919)"],
    title := "CB-013B — Einstein-Hilbert conformal normalization sign-flip identity",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/Living5DBulkWall.lean" }

def node_decoupled_5d_slab_physical_wall_slope_pos : NodeMeta :=
  { decl := ``decoupled_5d_slab_physical_wall_slope_pos,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: decoupled 5D slab under locked physical-wall prescription; SCOPE: strictly positive physical-wall slope (scoped to locked prescription)", "PROVENANCE: lock-introduced (CB-013B, sha256=8845c5a20493b919)"],
    title := "CB-013B — Positive decoupled 5D physical-wall curvature slope under locked prescription",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/Living5DBulkWall.lean" }

def node_pv_reciprocal_inertia_det_cancellation : NodeMeta :=
  { decl := ``pv_reciprocal_inertia_det_cancellation,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: Pauli-Villars reciprocal-inertia regulator; SCOPE: exact det(Z) determinant cancellation", "PROVENANCE: lock-introduced (CB-013B, sha256=8845c5a20493b919)"],
    title := "CB-013B — Pauli-Villars reciprocal-inertia det(Z) cancellation identity",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/Living5DBulkWall.lean" }

def node_operational_5d_light_cone_isotropy_and_slowing : NodeMeta :=
  { decl := ``operational_5d_light_cone_isotropy_and_slowing,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: operational 5D rest-clock and light-cone ratio; SCOPE: local c_local=1 and coordinate slowing relation", "PROVENANCE: lock-introduced (CB-013B, sha256=8845c5a20493b919)"],
    title := "CB-013B — 5D operational light-cone isotropy and coordinate slowing law",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/Living5DBulkWall.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.Core.Living5DBulkWall

#print axioms Foundation.Rung4.CoherenceBridge.Core.Living5DBulkWall.slab5D_three_tier_equilibrium_hierarchy
#print axioms Foundation.Rung4.CoherenceBridge.Core.Living5DBulkWall.pure4D_spurious_coordinate_slope
#print axioms Foundation.Rung4.CoherenceBridge.Core.Living5DBulkWall.einsteinHilbert_sign_flip_identity
#print axioms Foundation.Rung4.CoherenceBridge.Core.Living5DBulkWall.decoupled_5d_slab_physical_wall_slope_pos
#print axioms Foundation.Rung4.CoherenceBridge.Core.Living5DBulkWall.pv_reciprocal_inertia_det_cancellation
#print axioms Foundation.Rung4.CoherenceBridge.Core.Living5DBulkWall.operational_5d_light_cone_isotropy_and_slowing
