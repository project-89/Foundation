/-
Rung 0 (substrate) — PHASE 2 PURE-PHYSICS LANGUAGE-TO-VOCAL-MANIFOLD ALIGNMENT:
CROSS-SPEAKER PLATONIC FIBER-BASE DECOMPOSITION, NON-ABELIAN COARTICULATORY GAUGE HOLONOMY,
CROSS-MODAL ORTHOGONAL PROCRUSTES BRIDGE STABILITY, AND LIVING `CliffordCLR` TRAJECTORY LAWS.

Companion Lean 4 formalization for Phase 2 (Pure-Physics Language-to-Vocal-Manifold Alignment
driving the locked Phase 1F `2048`-D Vocal Cone -> Untouched `G2` Continuous Waveguide from
genuinely unseen text, zero neural networks, zero backpropagation).

WHAT IS PROVEN (kernel-checked; Mathlib + Foundation.Meta + Rung-0 modules only, zero `sorry`,
standard Lean axioms `[propext, Classical.choice, Quot.sound]` only):

1. **Cross-Speaker Platonic Fiber-Base Decomposition & Procrustes Invariance
   (`cross_speaker_fiber_base_procrustes_invariance`, `root := .mathematics`):**
   - For any persistent speaker timbre fiber `μ : Fin d → ℝ` and mean-zero dynamic articulatory
     trajectory `Δ : Fin T → Fin d → ℝ` (`∀ j, ∑ t, Δ t j = 0`), total vocal-cone energy obeys
     the exact Pythagorean decomposition `∑ t, (μ + Δ t) ⬝ᵥ (μ + Δ t) = T * (μ ⬝ᵥ μ) + ∑ t, Δ t ⬝ᵥ Δ t`.
   - Every orthogonal speaker gauge `Q_s ∈ O(d)` preserves all intra-speaker inner products and
     geodesic midpoint curvatures (`curvMidAlign`) identically, and the closed-form SVD map
     `U * Vᵀ ∈ O(d)` globally minimizes cross-speaker Procrustes alignment error over `O(d)`.

2. **Non-Abelian Coarticulatory Gauge Isometry vs. Commutative Order Collapse
   (`coarticulatory_gauge_nonabelian_order_separation`, `root := .mathematics`):**
   - Arbitrary-length phoneme chains transported by orthogonal operators `R p ∈ O(d)` preserve
     all pairwise inner products and Euclidean norms identically (`SemanticManifoldBridge`).
   - Any commuting operator family (`R a * R b = R b * R a`, e.g., Abelian torus `SO(2)^{d/2}`
     or legacy `R ≡ I`) collapses reversed phoneme orders identically (`[a, b]` vs. `[b, a]`).
   - Explicit non-vacuous `SO(3)` holonomy witness (`rotXY`, `rotYZ` acting on unit vector `e₀`)
     proves non-Abelian orthogonal transport strictly separates reversed phoneme order!

3. **Cross-Modal Language-to-Vocal Procrustes Bridge & Readout Stability
   (`cross_modal_procrustes_bridge_and_readout_stability`, `root := .mathematics`):**
   - Unconditional existence of a globally optimal orthogonal Language-to-Vocal bridge `Q⋆ ∈ O(d)`
     minimizing `frobSq (L * Qᵀ - V)` over all `Q ∈ O(d)` (`PlatonicProcrustes`).
   - Exact Cauchy-Schwarz readout stability bound `(w ⬝ᵥ v̂ - w ⬝ᵥ v)² ≤ (w ⬝ᵥ w) * ‖v̂ - v‖²`
     for every linear acoustic readout functional `w`, with exact Euclidean error preservation
     under orthogonal speaker fiber lifts `Q_s ∈ O(d)`.

4. **HEADLINE (`root := .rooted` via `Spine.clr`) — Living Language-to-Vocal `CliffordCLR` Law
   (`living_language_to_vocal_clifford_clr_law`):**
   - Composing an orthogonal cross-modal Language-to-Vocal bridge `Q_LV ∈ O(D)` with an orthogonal
     speaker lift `Q_s ∈ O(D)` preserves `curvMidAlign` identically on ambient vocal-cone states,
     guarantees exact `Spine.clr` reduction and poised Kelvin-Voigt glide-locking / corner-softening
     separation across `4 / c_glide < r ≤ 4 / c_corner`, conserves physical frame loudness
     identically (`exp(2 * balancedExcitationLogGain ℓ_rms g_H) * g_H = exp(2 * ℓ_rms)`), and
     guarantees unconditional Schur-Cohn waveguide passivity (`|tanh(lar m / 2)| < 1`) for EVERY
     unseen text trajectory!

HARD BOUNDARY (do not round up):
- Proves exact deterministic geometric, algebraic, optimality, and stability theorems for
  cross-speaker fiber-base decomposition, non-Abelian orthogonal transport, Procrustes alignment,
  and single-node Kelvin-Voigt living `CliffordCLR` + passive waveguide decoding.
- Empirical unseen-text acoustic fidelity, duration/prosody naturalness, and blind human
  intelligibility / perceptual quality remain empirical measurements.
-/

import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.PlatonicProcrustes
import Foundation.Rung0_Substrate.SemanticManifoldBridge
import Foundation.Rung0_Substrate.CoupledVocalManifoldBridge
import Foundation.Rung0_Substrate.ContinuousWaveguideMouthLaws
import Foundation.Rung0_Substrate.SmoothManifoldTrajectoryReadout
import Foundation.Rung0_Substrate.InertialLivingTrajectoryReadout
import Foundation.Rung0_Substrate.HarmonicRichnessAndDirectConeLaws

open scoped BigOperators Matrix
open Finset Real Foundation.Meta

namespace Foundation.Rung0.LanguageVocalManifoldAlignment

open Foundation.Rung0.PlatonicProcrustes
open Foundation.Rung0.SemanticManifoldBridge
open Foundation.Rung0.CoupledVocalManifoldBridge
open Foundation.Rung0.ContinuousWaveguideMouthLaws
open Foundation.Rung0.SmoothManifoldTrajectoryReadout
open Foundation.Rung0.InertialLivingTrajectoryReadout
open Foundation.Rung0.HarmonicRichnessAndDirectConeLaws

noncomputable section

/-! ## Section 1: Cross-Speaker Platonic Fiber-Base Decomposition & Procrustes Invariance -/

/-- **Cross-Speaker Platonic Fiber-Base Orthogonal Decomposition & Procrustes Optimality:**
1. Exact Pythagorean energy decomposition separating persistent speaker timbre `μ` from mean-zero
   dynamic phonetic trajectory `Δ`.
2. Exact preservation of intra-speaker inner products and geodesic midpoint curvatures under any
   orthogonal speaker alignment `Q_s ∈ O(d)`.
3. Global optimality of the closed-form SVD Procrustes speaker alignment `U * Vᵀ ∈ O(d)` over `O(d)`. -/
theorem cross_speaker_fiber_base_procrustes_invariance {T n d : ℕ}
    (μ : Fin d → ℝ) (Δ : Fin T → Fin d → ℝ)
    (hmean : ∀ j : Fin d, ∑ t : Fin T, Δ t j = 0)
    (Q_s : Matrix (Fin d) (Fin d) ℝ) (hQs : IsOrthogonal Q_s)
    (u v u_p u_c u_n : Fin d → ℝ)
    (hup : 0 < u_p ⬝ᵥ u_p) (huc : 0 < u_c ⬝ᵥ u_c) (hun : 0 < u_n ⬝ᵥ u_n)
    (A B : Matrix (Fin n) (Fin d) ℝ)
    {U V : Matrix (Fin d) (Fin d) ℝ} (σ : Fin d → ℝ)
    (hU : IsOrthogonal U) (hV : IsOrthogonal V) (hσ : ∀ k, 0 ≤ σ k)
    (hSVD : Bᵀ * A = U * Matrix.diagonal σ * Vᵀ) :
    (∑ t : Fin T, (μ + Δ t) ⬝ᵥ (μ + Δ t) =
        (T : ℝ) * (μ ⬝ᵥ μ) + ∑ t : Fin T, Δ t ⬝ᵥ Δ t) ∧
      ((Q_s *ᵥ u) ⬝ᵥ (Q_s *ᵥ v) = u ⬝ᵥ v) ∧
      (curvMidAlign (Q_s *ᵥ u_p) (Q_s *ᵥ u_c) (Q_s *ᵥ u_n) = curvMidAlign u_p u_c u_n) ∧
      (∀ Q : Matrix (Fin d) (Fin d) ℝ, IsOrthogonal Q →
        frobSq (A * (U * Vᵀ)ᵀ - B) ≤ frobSq (A * Qᵀ - B)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · have hexp : ∀ t : Fin T, (μ + Δ t) ⬝ᵥ (μ + Δ t) =
        μ ⬝ᵥ μ + 2 * (μ ⬝ᵥ Δ t) + Δ t ⬝ᵥ Δ t := by
      intro t
      simp only [dotProduct, Pi.add_apply]
      have h1 : ∑ j : Fin d, (μ j + Δ t j) * (μ j + Δ t j) =
          ∑ j : Fin d, (μ j * μ j + 2 * (μ j * Δ t j) + Δ t j * Δ t j) := by
        refine Finset.sum_congr rfl fun j _ => by ring
      rw [h1, Finset.sum_add_distrib, Finset.sum_add_distrib, ← Finset.mul_sum]
    simp_rw [hexp, Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
      nsmul_eq_mul, ← Finset.mul_sum]
    have hcross : ∑ t : Fin T, μ ⬝ᵥ Δ t = 0 := by
      simp only [dotProduct]
      rw [Finset.sum_comm]
      refine Finset.sum_eq_zero fun j _ => ?_
      rw [← Finset.mul_sum, hmean j, mul_zero]
    rw [hcross]
    ring
  · exact orth_preserves_dotProduct hQs.1 u v
  · have hcurv := (geodesic_midpoint_curvature_invariance Q_s hQs.1 1 1 1 zero_lt_one zero_lt_one
      zero_lt_one u_p u_c u_n hup huc hun 0 0 0 le_rfl zero_le_one).1
    simpa [one_smul] using hcurv
  · intro Q hQ
    exact orthogonal_procrustes_optimal A B σ hU hV hQ hσ hSVD

/-! ## Section 2: Non-Abelian Coarticulatory Gauge Holonomy vs. Commutative Collapse -/

/-- Explicit 90-degree orthogonal rotation in the `(0, 1)` plane in `ℝ³`. -/
def rotXY : Matrix (Fin 3) (Fin 3) ℝ :=
  ![![0, -1, 0], ![1, 0, 0], ![0, 0, 1]]

/-- Explicit 90-degree orthogonal rotation in the `(1, 2)` plane in `ℝ³`. -/
def rotYZ : Matrix (Fin 3) (Fin 3) ℝ :=
  ![![1, 0, 0], ![0, 0, -1], ![0, 1, 0]]

/-- Canonical unit basis vector `e₀ = (1, 0, 0)` in `ℝ³`. -/
def unitE0 : Fin 3 → ℝ := ![1, 0, 0]

/-- **Non-Abelian Coarticulatory Gauge Isometry vs. Commutative Order Collapse:**
1. Every phoneme sequence `w : List Rel` transported via orthogonal coarticulatory gauge operators
   `R : Rel → O(d)` preserves all pairwise inner products and Euclidean norms identically.
2. Whenever two operators commute (`R a * R b = R b * R a`, as in Abelian torus `SO(2)^{d/2}` or
   legacy `R ≡ I`), the reversed phoneme chains `[a, b]` and `[b, a]` collapse to identical states.
3. Explicit non-vacuity witness: `rotXY, rotYZ ∈ O(3)` and unit vector `unitE0` satisfy
   `rotXYᵀ * rotXY = 1`, `rotYZᵀ * rotYZ = 1`, `unitE0 ⬝ᵥ unitE0 = 1`, and strictly separate
   reversed phoneme order `(rotXY * rotYZ) *ᵥ unitE0 ≠ (rotYZ * rotXY) *ᵥ unitE0`. -/
theorem coarticulatory_gauge_nonabelian_order_separation {Rel : Type*} {d : ℕ}
    (R : Rel → Matrix (Fin d) (Fin d) ℝ) (hR : ∀ r : Rel, (R r)ᵀ * R r = 1)
    (w : List Rel) (u v : Fin d → ℝ) :
    ((relChain R w *ᵥ u) ⬝ᵥ (relChain R w *ᵥ v) = u ⬝ᵥ v ∧
        euclidNorm (relChain R w *ᵥ u) = euclidNorm u) ∧
      (∀ a b : Rel, R a * R b = R b * R a →
        ∀ x : Fin d → ℝ, relChain R [a, b] *ᵥ x = relChain R [b, a] *ᵥ x) ∧
      (rotXYᵀ * rotXY = 1 ∧ rotYZᵀ * rotYZ = 1 ∧ unitE0 ⬝ᵥ unitE0 = 1 ∧
        (rotXY * rotYZ) *ᵥ unitE0 ≠ (rotYZ * rotXY) *ᵥ unitE0) := by
  have hw := relChain_orth R hR w
  refine ⟨⟨orth_preserves_dotProduct hw u v, orth_preserves_euclidNorm hw u⟩, ?_, ?_⟩
  · intro a b hcomm x
    simp only [relChain, Matrix.mul_one, hcomm]
  · refine ⟨?_, ?_, ?_, ?_⟩
    · ext i j
      fin_cases i <;> fin_cases j <;>
        simp [rotXY, Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_three]
    · ext i j
      fin_cases i <;> fin_cases j <;>
        simp [rotYZ, Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_three]
    · simp [unitE0, dotProduct, Fin.sum_univ_three]
    · intro heq
      have h1 := congrFun heq (1 : Fin 3)
      simp [rotXY, rotYZ, unitE0, Matrix.mulVec, Matrix.mul_apply, dotProduct,
        Fin.sum_univ_three] at h1

/-! ## Section 3: Cross-Modal Language-to-Vocal Procrustes Bridge & Readout Stability -/

/-- **Cross-Modal Language-to-Vocal Procrustes Bridge & Parseval Readout Lipschitz Bound:**
1. For any Language Manifold matrix `L` and Shared Vocal Manifold matrix `V` of width `d`, there
   exists an orthogonal cross-modal bridge `Q⋆ ∈ O(d)` globally minimizing `frobSq (L * Qᵀ - V)`.
2. For any linear acoustic readout functional `w : Fin d → ℝ`, frame-wise readout discrepancy obeys
   the exact Cauchy-Schwarz bound `(w ⬝ᵥ v̂ - w ⬝ᵥ v)² ≤ (w ⬝ᵥ w) * ((v̂ - v) ⬝ᵥ (v̂ - v))`.
3. Lifting any shared vocal state into speaker `s`'s tract via orthogonal `Q_s ∈ O(d)` preserves
   squared Euclidean trajectory error identically. -/
theorem cross_modal_procrustes_bridge_and_readout_stability {n d : ℕ}
    (L V : Matrix (Fin n) (Fin d) ℝ)
    (w v_hat v : Fin d → ℝ)
    (Q_s : Matrix (Fin d) (Fin d) ℝ) (hQs : Q_sᵀ * Q_s = 1) :
    (∃ Qstar : Matrix (Fin d) (Fin d) ℝ,
        IsOrthogonal Qstar ∧
        ∀ Q : Matrix (Fin d) (Fin d) ℝ, IsOrthogonal Q →
          frobSq (L * Qstarᵀ - V) ≤ frobSq (L * Qᵀ - V)) ∧
      ((w ⬝ᵥ v_hat - w ⬝ᵥ v) ^ 2 ≤ (w ⬝ᵥ w) * ((v_hat - v) ⬝ᵥ (v_hat - v))) ∧
      ((Q_s *ᵥ v_hat - Q_s *ᵥ v) ⬝ᵥ (Q_s *ᵥ v_hat - Q_s *ᵥ v) = (v_hat - v) ⬝ᵥ (v_hat - v)) := by
  refine ⟨exists_orthogonal_procrustes_minimizer L V, ?_, ?_⟩
  · have hsub : w ⬝ᵥ v_hat - w ⬝ᵥ v = w ⬝ᵥ (v_hat - v) := by
      simp only [dotProduct, Pi.sub_apply]
      rw [← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun i _ => by ring
    rw [hsub]
    have hcs := Finset.sum_mul_sq_le_sq_mul_sq (Finset.univ : Finset (Fin d)) w (v_hat - v)
    simpa only [dotProduct, sq] using hcs
  · rw [← Matrix.mulVec_sub]
    exact orth_preserves_dotProduct hQs (v_hat - v) (v_hat - v)

/-! ## Section 4: Unified Living Language-to-Vocal `CliffordCLR` Law (`root := .rooted`) -/

/-- **HEADLINE (`root := .rooted`) — Unified Living Language-to-Vocal `CliffordCLR` Law:**
Connects the entire Phase 2 pure-physics text-to-manifold pipeline directly to `Spine.clr`:
1. Composing an orthogonal cross-modal Language-to-Vocal bridge `Q_LV ∈ O(D)` with an orthogonal
   speaker fiber lift `Q_s ∈ O(D)` yields an orthogonal map preserving geodesic midpoint curvature
   `curvMidAlign` identically on vocal-cone trajectories `r • u`.
2. Every coordination radius `r` in the poised curvature window `4 / c_glide < r ≤ 4 / c_corner`
   guarantees simultaneously:
   - Exact `Spine.clr` reduction;
   - Unique positive living glide locking `K_in > 0` for `U(1)` & `SU(2)` with strictly stronger
     quartic flutter damping `inertialTransfer α β₂ (K_visc + K_in) Ω < inertialTransfer α β₂ K_visc Ω < 1`;
   - Autonomous consonant/corner softening (`vocalCLR < 0` at `c_corner`) down to `K_visc > 0`.
3. For EVERY unseen text trajectory decoded into Parseval `(WCEP, log_rms)` controls, physical
   frame loudness is conserved identically and every Kelly-Lochbaum tube section is strictly passive. -/
theorem living_language_to_vocal_clifford_clr_law {D M : ℕ}
    (η α β₂ K_visc : ℝ) (hη : 0 < η) (hα : 0 < α) (hβ₂ : 0 < β₂) (hKv : 0 < K_visc)
    (Q_LV Q_s : Matrix (Fin D) (Fin D) ℝ)
    (hQLV : Q_LVᵀ * Q_LV = 1) (hQs : Q_sᵀ * Q_s = 1)
    (r_p r_c r_n : ℝ) (hrp : 0 < r_p) (hrc : 0 < r_c) (hrn : 0 < r_n)
    (u_p u_c u_n : Fin D → ℝ)
    (hup : 0 < u_p ⬝ᵥ u_p) (huc : 0 < u_c ⬝ᵥ u_c) (hun : 0 < u_n ⬝ᵥ u_n)
    (c_corner c_glide : ℝ) (hcc : 0 < c_corner) (hgap : c_corner < c_glide)
    (ℓ_rms g_H : ℝ) (hgH : 0 < g_H) (lar : Fin M → ℝ) :
    (curvMidAlign ((Q_s * Q_LV) *ᵥ (r_p • u_p)) ((Q_s * Q_LV) *ᵥ (r_c • u_c))
          ((Q_s * Q_LV) *ᵥ (r_n • u_n)) = curvMidAlign u_p u_c u_n) ∧
      (∀ r : ℝ, 4 / c_glide < r → r ≤ 4 / c_corner →
        (∀ K, vocalCLR_U1 η r 1 K = Spine.clr η (1 / r) 0 K) ∧
        ((∃! K, 0 < K ∧ vocalCLR_U1 η r c_glide K = 0) ∧
          (∃! K, 0 < K ∧ vocalCLR_SU2 η r c_glide K = 0)) ∧
        (∀ K_in Ω, 0 < K_in → 0 < Ω → Ω ≤ Real.pi →
          0 < inertialTransfer α β₂ (K_visc + K_in) Ω ∧
          inertialTransfer α β₂ (K_visc + K_in) Ω < inertialTransfer α β₂ K_visc Ω ∧
          inertialTransfer α β₂ K_visc Ω < 1) ∧
        (∀ K, 0 < K → vocalCLR_U1 η r c_corner K < 0 ∧ vocalCLR_SU2 η r c_corner K < 0)) ∧
      (Real.exp (2 * balancedExcitationLogGain ℓ_rms g_H) * g_H = Real.exp (2 * ℓ_rms)) ∧
      (∀ m : Fin M, |larToRefl (lar m)| < 1 ∧ 0 < 1 - larToRefl (lar m) ^ 2) := by
  have hQcomp : (Q_s * Q_LV)ᵀ * (Q_s * Q_LV) = 1 := orth_mul hQs hQLV
  have hkv := kelvin_voigt_inertial_living_clifford_clr_law η α β₂ K_visc hη hα hβ₂ hKv
    (Q_s * Q_LV) hQcomp r_p r_c r_n hrp hrc hrn u_p u_c u_n hup huc hun c_corner c_glide hcc hgap
  refine ⟨hkv.1, hkv.2.2, ?_, ?_⟩
  · unfold balancedExcitationLogGain
    have hexp_eq : 2 * (ℓ_rms - (1 / 2 : ℝ) * Real.log g_H) = 2 * ℓ_rms - Real.log g_H := by ring
    rw [hexp_eq, Real.exp_sub, Real.exp_log hgH]
    field_simp [hgH.ne']
  · intro m
    have hp : |larToRefl (lar m)| < 1 := Real.abs_tanh_lt_one (lar m / 2)
    refine ⟨hp, ?_⟩
    have hlt : larToRefl (lar m) ^ 2 < 1 := by
      rw [← sq_abs]
      nlinarith [abs_nonneg (larToRefl (lar m))]
    linarith

/-! ## Registered Foundation Nodes -/

def node_cross_speaker_fiber_base_procrustes_invariance : NodeMeta :=
  { decl := ``cross_speaker_fiber_base_procrustes_invariance, rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: Phase 2 cross-speaker Platonic vocal fiber-base decomposition and orthogonal Procrustes alignment"],
    title := "Cross-speaker Platonic fiber-base Pythagorean decomposition, curvature invariance, and Procrustes optimality",
    paper := "LanguageVocalManifoldAlignment.lean; PlatonicProcrustes.lean" }

def node_coarticulatory_gauge_nonabelian_order_separation : NodeMeta :=
  { decl := ``coarticulatory_gauge_nonabelian_order_separation, rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: Phase 2 non-Abelian O(d) bidirectional coarticulation gauge transport vs commutative collapse"],
    title := "Non-Abelian coarticulatory gauge multi-phone isometry, commutative order collapse, and SO(3) holonomy separation witness",
    paper := "LanguageVocalManifoldAlignment.lean; SemanticManifoldBridge.lean" }

def node_cross_modal_procrustes_bridge_and_readout_stability : NodeMeta :=
  { decl := ``cross_modal_procrustes_bridge_and_readout_stability, rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: Phase 2 cross-modal Language-to-Vocal orthogonal Procrustes bridge and Parseval readout Lipschitz bound"],
    title := "Cross-modal Language-to-Vocal Procrustes bridge existence, Cauchy-Schwarz readout bound, and speaker-lift error preservation",
    paper := "LanguageVocalManifoldAlignment.lean; PlatonicProcrustes.lean" }

def node_living_language_to_vocal_clifford_clr_law : NodeMeta :=
  { decl := ``living_language_to_vocal_clifford_clr_law, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: single-node composed O(D) cross-modal + speaker lift invariance under Spine.clr-rooted Kelvin-Voigt CliffordCLR with Parseval loudness balance and waveguide passivity; unseen-text perceptual naturalness remains empirical"],
    title := "Unified living Language-to-Vocal CliffordCLR law: Spine.clr-rooted quartic glide damping and passive waveguide conservation for unseen-text trajectories",
    paper := "LanguageVocalManifoldAlignment.lean; InertialLivingTrajectoryReadout.lean" }

end

end Foundation.Rung0.LanguageVocalManifoldAlignment
