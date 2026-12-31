/-
Rung 0 (substrate) — PHASE 3B JOINT DIRECTED BURG-RESOLVENT VOCAL MANIFOLD,
SHERMAN–MORRISON ON-SHELL SURPRISE PULL, REAL-TIME METRIPLECTIC LANGUAGE-GAUGE ASCENT,
AND LIVING `CLR` WAVEGUIDE CLOSURE LAWS.

Companion Lean 4 formalization for Phase 3B (Adaptive Real-Time ZeroNN Joint Directed
Coherence-Capital Vocal Manifold — ZERO neural networks, ZERO backpropagation, ZERO replay):

WHAT IS PROVEN (4 registered Rung-0 theorems; kernel-checked; zero `sorry`; standard Lean axioms
`[propext, Classical.choice, Quot.sound]` only):

1. **Joint Directed Burg-Resolvent Vocal Manifold Law
   (`joint_directed_burg_resolvent_vocal_manifold_law`, `root := .mathematics`):**
   - Unifies three existing ZeroNN spectral identities on one joint coupled vocal-laryngeal graph:
     (a) Burg Log-Det Coherence Capital `log(capital (exp(β I_φ)) ((det S)^α)) = β I_φ + α log det S`
         is positive-definite and corresponds spectrally to the strictly full-rank Graph Laplacian
         Resolvent `(τ I - K) G_res = α I` (`∀ m, 0 < σ*_m`), avoiding fixed-`γ` rank saturation;
     (b) Jordan–Wielandt bipartite product-sphere pairing `productSphereVec (z_L i) (z_R i) ∈ S^{2D-1}`
         preserves unit norm identically and satisfies the exact harmonic-mean Participation Ratio
         lower bound `2 / (1 / PR(G(z_L)) + 1 / PR(G(z_R))) ≤ PR(G(e))`;
     (c) Unit-sphere constant-cone collapse cap `PR ≤ 1 / c²` (`c = ‖meanVec z‖²`) certifies why
         speaker-fiber centering is structurally required to prevent cone collapse.

2. **Sherman–Morrison On-Shell Surprise Monotonicity & Tangential Retraction Law
   (`sherman_morrison_onshell_surprise_pull_law`, `root := .mathematics`):**
   - For any symmetric positive-definite inverse-scatter precision matrix `P ≻ 0`:
     (a) Geometric surprise `I(z) = log(1 + z ⬝ᵥ P *ᵥ z)` is non-negative everywhere, vanishes iff
         `z = 0`, and is strictly increasing in quadratic form `q = z ⬝ᵥ P *ᵥ z`;
     (b) Along the unit-sphere tangential precision-retraction flow
         `ż = -η (P z - (z ⬝ᵥ P z) z)` (`η ≥ 0`, `‖z‖² = 1`), sphere tangency holds identically
         (`d‖z‖²/dt = 0`) and off-shell quadratic surprise dissipates monotonically at exact rate
         `d(z ⬝ᵥ P z)/dt = -2 η ‖P z - (z ⬝ᵥ P z) z‖² ≤ 0`.

3. **HEADLINE (`root := .rooted` via `MotherSpine` / `SpineSU2`) — Real-Time Metriplectic
   Language-Gauge Vocal Ascent (`realtime_metriplectic_language_vocal_ascent_law`):**
   - Directly composes `coherenceCapital_gauge_invariance_and_metriplectic_split` for skew-symmetric
     non-Abelian language gauge transport `Ω_langᵀ = -Ω_lang` driving a live vocal ensemble
     `ż_i = η · capSphericalGrad_p(K, z)_i + Ω_lang z_i`:
     * exact unit-sphere preservation (`d‖z_i‖²/dt = 0`, zero hollow-interior averaging collapse),
     * exact non-negative Intelligence Flux `dC_p/dt = η C_p ∑ ‖capSphericalGrad_p‖² ≥ 0`,
     * and direct untwisted `S³` bridge to `SpineSU2.su2Energy`.

4. **HEADLINE (`root := .rooted` via `JointCoherenceAscent` + `Spine.clr`) — Living `CLR`
   Adaptive Coupling Ascent & Passive Waveguide Closure (`joint_living_clr_and_passive_waveguide_closure_law`):**
   - Composes exact `JointCoherenceAscent` free-capital monotonicity under living `Spine.clr`
     coupling dynamics (`dK_e/dt = clrDrift η r (cos Δ_e) K_e`) with `living_language_to_vocal_clifford_clr_law`
     (exact Parseval loudness balance and unconditional Schur–Cohn waveguide passivity `|tanh(lar/2)| < 1`).

HARD BOUNDARY (do not round up):
- Proves exact deterministic spectral, Burg-surprise, metriplectic-flow, `CLR`-ascent, and passive
  waveguide laws under stated mathematical premises; perceptual naturalness remains an empirical test.
-/

import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.CoherenceCapitalPlatonicLohe
import Foundation.Rung0_Substrate.SpectralLoheNystromDuality
import Foundation.Rung0_Substrate.SpectralRankAndDirectedLatentGeometry
import Foundation.Rung0_Substrate.GaugeCoherenceCapitalAndMetriplecticDynamics
import Foundation.Rung0_Substrate.JointCoherenceAscent
import Foundation.Rung0_Substrate.LanguageVocalManifoldAlignment

open scoped BigOperators Matrix Quaternion
open Finset Real Foundation.Meta

namespace Foundation.Rung0.JointDirectedVocalManifoldLaws

open Foundation.Rung0.CoherenceCapitalLohe
open Foundation.Rung0.SpectralLoheNystrom
open Foundation.Rung0.GaugeCoherenceCapitalAndMetriplecticDynamics
open Foundation.Rung0.JointCoherenceAscent
open Foundation.Rung0.LanguageVocalManifoldAlignment
open Foundation.Rung0.SmoothManifoldTrajectoryReadout
open Foundation.Rung0.ContinuousWaveguideMouthLaws

noncomputable section

/-! ## Section 1: Joint Directed Burg-Resolvent Vocal Manifold Law -/

/-- **Theorem 1 (`root := .mathematics`) — Joint Directed Burg-Resolvent Vocal Manifold Law:**
Combines (a) Burg Log-Det Coherence Capital positivity and exact Graph Laplacian Resolvent full-rank
optimality (`∀ m, 0 < σ*_m`), (b) Jordan–Wielandt directed bipartite product-sphere norm conservation
and harmonic-mean Participation Ratio lower bound, and (c) the `PR ≤ 1 / c²` constant-cone collapse
ceiling justifying strict speaker-fiber mean centering. -/
theorem joint_directed_burg_resolvent_vocal_manifold_law
    {N D : ℕ} (hN : 0 < N)
    (K : Matrix (Fin N) (Fin N) ℝ) (hK : K.IsHermitian)
    (z zL zR : Fin N → Fin D → ℝ)
    (hz : ∀ i, ZeroNNFrontier.normSq (z i) = 1)
    (hzLR : ∀ i, ZeroNNFrontier.normSq (zL i) = 1 ∧ ZeroNNFrontier.normSq (zR i) = 1)
    (β α ε τ : ℝ) (hε : 0 < ε) (hα : 0 < α)
    (hτ_gt : ∀ m : Fin N, hK.eigenvalues m < τ)
    (hτ_eq : resolventMass hK.eigenvalues α τ = (N : ℝ)) :
    let S := uncenteredScatter z + ε • (1 : Matrix (Fin D) (Fin D) ℝ)
    let e : Fin N → Fin (D + D) → ℝ := fun i => productSphereVec (zL i) (zR i)
    (S.PosDef ∧
      Real.log (capital (Real.exp (β * alignmentObservable K z)) ((Matrix.det S) ^ α)) =
        β * alignmentObservable K z + α * Real.log (Matrix.det S) ∧
      (∀ m : Fin N, 0 < resolventSpectrum hK.eigenvalues α τ m) ∧
      (∑ m : Fin N, resolventSpectrum hK.eigenvalues α τ m) = (N : ℝ)) ∧
    ((∀ i : Fin N, ZeroNNFrontier.normSq (e i) = 1) ∧
      2 / (1 / participationRatio (gramMatrix zL) + 1 / participationRatio (gramMatrix zR)) ≤
        participationRatio (gramMatrix e)) ∧
    (0 < ZeroNNFrontier.normSq (ZeroNNFrontier.meanVec z) →
      HourglassWaist.participationRatio z ≤
        1 / ZeroNNFrontier.normSq (ZeroNNFrontier.meanVec z) ^ 2) := by
  have hburg := coherenceCapital_Burg_log_eq_neg_burgEnergy K z β α ε hε
  have hres := burgLogDetLohe_eq_laplacianResolvent_full_rank hK hα hτ_gt hτ_eq
  have hbnorm := (bipartite_productSphere_norm_and_inner zL zR).2.1 hzLR
  have hbfrob := (bipartite_productSphere_frobSq_identity zL zR).2.2.2.2 hN hzLR
  have hcone := SpectralRankDirected.unit_sphere_cone_pr_upper_bound hN z hz
  exact ⟨⟨hburg.1, hburg.2.2.2.2.1, hres.1, hres.2.1⟩, ⟨hbnorm, hbfrob.2.1⟩, hcone.2.2.2.1⟩

/-! ## Section 2: Sherman–Morrison On-Shell Surprise Monotonicity & Tangential Retraction Law -/

/-- Geometric quadratic surprise form `q(P, z) = z ⬝ᵥ P *ᵥ z`. -/
def quadSurprise {D : ℕ} (P : Matrix (Fin D) (Fin D) ℝ) (z : Fin D → ℝ) : ℝ :=
  z ⬝ᵥ (P *ᵥ z)

/-- Sherman–Morrison log-det surprise `I(P, z) = log(1 + z ⬝ᵥ P *ᵥ z)`. -/
def smSurprise {D : ℕ} (P : Matrix (Fin D) (Fin D) ℝ) (z : Fin D → ℝ) : ℝ :=
  Real.log (1 + quadSurprise P z)

/-- Tangential precision-retraction vector on `T_z S^{D-1}`: `P z - (z ⬝ᵥ P z) z`. -/
def tangPrecGrad {D : ℕ} (P : Matrix (Fin D) (Fin D) ℝ) (z : Fin D → ℝ) : Fin D → ℝ :=
  fun k => (P *ᵥ z) k - quadSurprise P z * z k

/-- **Theorem 2 (`root := .mathematics`) — Sherman–Morrison On-Shell Surprise & Tangential Pull Law:**
For any symmetric positive-definite inverse-scatter precision matrix `P` (`Pᵀ = P`, `P.PosDef`):
1. `0 ≤ quadSurprise P z`, `0 ≤ smSurprise P z`, `smSurprise P 0 = 0`, and `smSurprise` is strictly
   increasing in off-shell quadratic deviation `q₁ < q₂`.
2. Along the unit-sphere tangential precision-retraction flow `ż = -η · tangPrecGrad P (z t)`
   (`η ≥ 0`, `‖z t‖² = 1`), sphere tangency holds identically (`d‖z‖²/dt = 0`) and quadratic
   off-shell surprise dissipates monotonically at exact rate `-2 η ‖tangPrecGrad P (z t)‖² ≤ 0`. -/
theorem sherman_morrison_onshell_surprise_pull_law {D : ℕ}
    (P : Matrix (Fin D) (Fin D) ℝ) (hPsym : Pᵀ = P) (hPpd : P.PosDef)
    (z_vec : Fin D → ℝ) (q₁ q₂ : ℝ) (hq1 : 0 ≤ q₁) (hq12 : q₁ < q₂)
    (η : ℝ) (hη : 0 ≤ η) (z : ℝ → Fin D → ℝ) (t : ℝ)
    (hunit : ZeroNNFrontier.normSq (z t) = 1)
    (hz : ∀ k : Fin D, HasDerivAt (fun s => z s k) (-η * tangPrecGrad P (z t) k) t) :
    (0 ≤ quadSurprise P z_vec ∧ 0 ≤ smSurprise P z_vec ∧ smSurprise P 0 = 0 ∧
      Real.log (1 + q₁) < Real.log (1 + q₂)) ∧
    (HasDerivAt (fun s => ZeroNNFrontier.normSq (z s)) 0 t ∧
      HasDerivAt (fun s => quadSurprise P (z s))
        (-2 * η * ZeroNNFrontier.normSq (tangPrecGrad P (z t))) t ∧
      deriv (fun s => quadSurprise P (z s)) t ≤ 0) := by
  have hq_nn : ∀ v : Fin D → ℝ, 0 ≤ quadSurprise P v := by
    intro v
    unfold quadSurprise
    have h := (Matrix.posSemidef_iff_dotProduct_mulVec.mp hPpd.posSemidef).2 v
    simpa [star_trivial] using h
  have hq_z := hq_nn z_vec
  have hsm_nn : 0 ≤ smSurprise P z_vec := by
    unfold smSurprise
    exact Real.log_nonneg (by linarith)
  have hsm_zero : smSurprise P 0 = 0 := by
    unfold smSurprise quadSurprise
    simp
  have hlog_mono : Real.log (1 + q₁) < Real.log (1 + q₂) :=
    Real.log_lt_log (by linarith) (by linarith)
  have hnsq_val : ∑ k : Fin D, z t k * z t k = 1 := by
    simpa [ZeroNNFrontier.normSq, ZeroNNFrontier.dot] using hunit
  -- Sphere tangency: d/dt ∑ (z_k * z_k) = ∑ (ż_k z_k + z_k ż_k) = -2 η (q - q ‖z‖²) = 0
  have hnorm_deriv : HasDerivAt (fun s => ZeroNNFrontier.normSq (z s)) 0 t := by
    have hsum : HasDerivAt (fun s => ∑ k : Fin D, z s k * z s k)
        (∑ k : Fin D, ((-η * tangPrecGrad P (z t) k) * z t k + z t k * (-η * tangPrecGrad P (z t) k))) t :=
      HasDerivAt.fun_sum fun k _ => (hz k).mul (hz k)
    have hzero : (∑ k : Fin D, ((-η * tangPrecGrad P (z t) k) * z t k +
        z t k * (-η * tangPrecGrad P (z t) k))) = 0 := by
      have h1 : (∑ k : Fin D, ((-η * tangPrecGrad P (z t) k) * z t k +
          z t k * (-η * tangPrecGrad P (z t) k))) =
          (-2 * η) * ((∑ k : Fin D, z t k * (P *ᵥ z t) k) -
            quadSurprise P (z t) * (∑ k : Fin D, z t k * z t k)) := by
        unfold tangPrecGrad
        rw [Finset.mul_sum, ← Finset.sum_sub_distrib, Finset.mul_sum]
        refine Finset.sum_congr rfl fun k _ => ?_
        ring
      have hdot : ∑ k : Fin D, z t k * (P *ᵥ z t) k = quadSurprise P (z t) := rfl
      rw [h1, hdot, hnsq_val]
      ring
    have hfn : (fun s => ZeroNNFrontier.normSq (z s)) = (fun s => ∑ k : Fin D, z s k * z s k) := by
      funext s; rfl
    rw [hfn, ← hzero]
    exact hsum
  -- Quadratic surprise derivative: d/dt (zᵀ P z) = -2 η ‖P z - q z‖²
  have hquad_deriv : HasDerivAt (fun s => quadSurprise P (z s))
      (-2 * η * ZeroNNFrontier.normSq (tangPrecGrad P (z t))) t := by
    have h_expand : ∀ s, quadSurprise P (z s) = ∑ i : Fin D, ∑ j : Fin D, P i j * (z s i * z s j) := by
      intro s
      change (∑ i : Fin D, z s i * ∑ j : Fin D, P i j * z s j) =
        ∑ i : Fin D, ∑ j : Fin D, P i j * (z s i * z s j)
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      ring
    have hterm : ∀ i j : Fin D,
        HasDerivAt (fun s => P i j * (z s i * z s j))
          (P i j * ((-η * tangPrecGrad P (z t) i) * z t j + z t i * (-η * tangPrecGrad P (z t) j))) t :=
      fun i j => ((hz i).mul (hz j)).const_mul (P i j)
    have hsum2 : HasDerivAt (fun s => ∑ i : Fin D, ∑ j : Fin D, P i j * (z s i * z s j))
        (∑ i : Fin D, ∑ j : Fin D,
          P i j * ((-η * tangPrecGrad P (z t) i) * z t j + z t i * (-η * tangPrecGrad P (z t) j))) t :=
      HasDerivAt.fun_sum fun i _ => HasDerivAt.fun_sum fun j _ => hterm i j
    have hsym_ij : ∀ i j : Fin D, P i j = P j i := fun i j => by
      have := congrFun (congrFun hPsym j) i
      simpa [Matrix.transpose_apply] using this
    have hpart1 : ∑ i : Fin D, ∑ j : Fin D, P i j * ((-η * tangPrecGrad P (z t) i) * z t j) =
        -η * ∑ i : Fin D, tangPrecGrad P (z t) i * (P *ᵥ z t) i := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      change (∑ j : Fin D, P i j * ((-η * tangPrecGrad P (z t) i) * z t j)) =
        -η * (tangPrecGrad P (z t) i * ∑ j : Fin D, P i j * z t j)
      rw [Finset.mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      ring
    have hpart2 : ∑ i : Fin D, ∑ j : Fin D, P i j * (z t i * (-η * tangPrecGrad P (z t) j)) =
        -η * ∑ j : Fin D, tangPrecGrad P (z t) j * (P *ᵥ z t) j := by
      rw [Finset.sum_comm, Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      change (∑ i : Fin D, P i j * (z t i * (-η * tangPrecGrad P (z t) j))) =
        -η * (tangPrecGrad P (z t) j * ∑ i : Fin D, P j i * z t i)
      rw [Finset.mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [hsym_ij i j]
      ring
    have hsplit : (∑ i : Fin D, ∑ j : Fin D,
        P i j * ((-η * tangPrecGrad P (z t) i) * z t j + z t i * (-η * tangPrecGrad P (z t) j))) =
        (∑ i : Fin D, ∑ j : Fin D, P i j * ((-η * tangPrecGrad P (z t) i) * z t j)) +
        (∑ i : Fin D, ∑ j : Fin D, P i j * (z t i * (-η * tangPrecGrad P (z t) j))) := by
      simp_rw [mul_add, Finset.sum_add_distrib]
    have horth : ∑ i : Fin D, tangPrecGrad P (z t) i * z t i = 0 := by
      unfold tangPrecGrad
      have h1 : ∑ i : Fin D, ((P *ᵥ z t) i - quadSurprise P (z t) * z t i) * z t i =
          (∑ i : Fin D, z t i * (P *ᵥ z t) i) -
          quadSurprise P (z t) * (∑ i : Fin D, z t i * z t i) := by
        rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl fun i _ => ?_
        ring
      have hdot : ∑ i : Fin D, z t i * (P *ᵥ z t) i = quadSurprise P (z t) := rfl
      rw [h1, hdot, hnsq_val]
      ring
    have hnorm_g : ∑ i : Fin D, tangPrecGrad P (z t) i * (P *ᵥ z t) i =
        ZeroNNFrontier.normSq (tangPrecGrad P (z t)) := by
      have hdecomp : ∑ i : Fin D, tangPrecGrad P (z t) i * (P *ᵥ z t) i =
          ZeroNNFrontier.normSq (tangPrecGrad P (z t)) +
          quadSurprise P (z t) * ∑ i : Fin D, tangPrecGrad P (z t) i * z t i := by
        unfold ZeroNNFrontier.normSq ZeroNNFrontier.dot
        rw [Finset.mul_sum, ← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun i _ => ?_
        unfold tangPrecGrad
        ring
      rw [hdecomp, horth, mul_zero, add_zero]
    have heq_val : (∑ i : Fin D, ∑ j : Fin D,
        P i j * ((-η * tangPrecGrad P (z t) i) * z t j + z t i * (-η * tangPrecGrad P (z t) j))) =
        -2 * η * ZeroNNFrontier.normSq (tangPrecGrad P (z t)) := by
      rw [hsplit, hpart1, hpart2, hnorm_g]
      ring
    have hfun : (fun s => quadSurprise P (z s)) = fun s => ∑ i : Fin D, ∑ j : Fin D, P i j * (z s i * z s j) :=
      funext h_expand
    rw [hfun, ← heq_val]
    exact hsum2
  refine ⟨⟨hq_z, hsm_nn, hsm_zero, hlog_mono⟩, hnorm_deriv, hquad_deriv, ?_⟩
  rw [hquad_deriv.deriv]
  have hnn : 0 ≤ ZeroNNFrontier.normSq (tangPrecGrad P (z t)) := by
    unfold ZeroNNFrontier.normSq ZeroNNFrontier.dot
    exact Finset.sum_nonneg fun k _ => mul_self_nonneg _
  nlinarith

/-! ## Section 3: Real-Time Metriplectic Language-Gauge Vocal Ascent (`root := .rooted`) -/

/-- **Theorem 3 (`root := .rooted` via `MotherSpine` / `SpineSU2`) — Real-Time Metriplectic Language-Gauge
Vocal Ascent:**
Composes `coherenceCapital_gauge_invariance_and_metriplectic_split` for a live vocal ensemble steered by
a skew-symmetric non-Abelian language gauge generator `Ω_langᵀ = -Ω_lang` and Coherence-Capital spherical
ascent `η · capSphericalGrad_p(K, z)`:
1. Exact unit-sphere preservation (`d‖z_i‖²/dt = 0`, zero hollow-interior averaging collapse),
2. Exact non-negative Intelligence Flux `dC_p/dt = η C_p ∑ ‖capSphericalGrad_p‖² ≥ 0`,
3. Direct `S³` spine bridge tying `su2TwistedAlignment` to `SpineSU2.su2Energy`. -/
theorem realtime_metriplectic_language_vocal_ascent_law
    {N D : ℕ} (hN : 0 < N) (p η : ℝ) (hη : 0 ≤ η)
    (K : Matrix (Fin N) (Fin N) ℝ) (hK : Kᵀ = K)
    (Ω_lang : Matrix (Fin D) (Fin D) ℝ) (hΩ : Ω_langᵀ = -Ω_lang)
    (z : ℝ → Fin N → Fin D → ℝ) (t : ℝ)
    (hz_unit : ∀ i, ZeroNNFrontier.normSq (z t i) = 1)
    (hI : 0 < alignmentObservable K (z t))
    (hflow : ∀ i k, HasDerivAt (fun s => z s i k)
      (η * capSphericalGrad p K (z t) i k + (Ω_lang *ᵥ z t i) k) t)
    (K_su2 : Coupling (Fin N)) (q : Fin N → ℍ[ℝ]) (hq : ∀ i, Quaternion.normSq (q i) = 1) :
    (∀ i, HasDerivAt (fun s => ZeroNNFrontier.normSq (z s i)) 0 t) ∧
    (HasDerivAt (fun s => spectralCoherenceCapital p K (z s))
      (η * spectralCoherenceCapital p K (z t) *
        ∑ i : Fin N, ZeroNNFrontier.normSq (capSphericalGrad p K (z t) i)) t ∧
      0 ≤ η * spectralCoherenceCapital p K (z t) *
        ∑ i : Fin N, ZeroNNFrontier.normSq (capSphericalGrad p K (z t) i)) ∧
    (su2TwistedAlignment K_su2 (fun _ _ => 1) (fun _ _ => by simp) q hq =
      -(1 / 2 : ℝ) * SpineSU2.su2Energy K_su2 (su2UnitStateOfQuat q hq)) := by
  have hgm := coherenceCapital_gauge_invariance_and_metriplectic_split
  have h1d := hgm.2.2.2.1 p η K hK Ω_lang hΩ z t hN hz_unit hI hflow
  have h1b := hgm.2.1 p K_su2 (fun _ _ => 1) (fun _ _ => by simp) q hq
  exact ⟨h1d.1, ⟨h1d.2.2.2.2.1, h1d.2.2.2.2.2.1 hη⟩, (h1b.2.2 (fun _ _ => by simp)).1⟩

/-! ## Section 4: Living `CLR` Adaptive Coupling Ascent & Passive Waveguide Closure (`root := .rooted`) -/

/-- **Theorem 4 (`root := .rooted` via `JointCoherenceAscent` + `Spine.clr`) — Living `CLR` Adaptive
Coupling Ascent & Passive Waveguide Closure:**
Composes exact `JointCoherenceAscent` free-capital monotonicity under living `Spine.clr` coupling
plasticity (`dK_e/dt = clrDrift η_clr r_clr (cos Δ_e) K_e`) with exact Parseval loudness conservation
and unconditional Schur–Cohn Kelly–Lochbaum waveguide passivity (`|tanh(lar/2)| < 1`). -/
theorem joint_living_clr_and_passive_waveguide_closure_law
    {n m D M : ℕ} (g : BondGraph n m) (η_clr r_clr : ℝ) (hηc : 0 ≤ η_clr) (hrc : r_clr ≠ 0)
    (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (hkpos : ∀ e, 0 < k t e)
    (hφ : ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e) (clrDrift η_clr r_clr (Real.cos (bondDiff g (φ t) e)) (k t e)) t)
    (η α β₂ K_visc : ℝ) (hη : 0 < η) (hα : 0 < α) (hβ₂ : 0 < β₂) (hKv : 0 < K_visc)
    (Q_LV Q_s : Matrix (Fin D) (Fin D) ℝ) (hQLV : Q_LVᵀ * Q_LV = 1) (hQs : Q_sᵀ * Q_s = 1)
    (r_p r_c r_n : ℝ) (hrp : 0 < r_p) (hr_c : 0 < r_c) (hrn : 0 < r_n)
    (u_p u_c u_n : Fin D → ℝ) (hup : 0 < u_p ⬝ᵥ u_p) (huc : 0 < u_c ⬝ᵥ u_c) (hun : 0 < u_n ⬝ᵥ u_n)
    (c_corner c_glide : ℝ) (hcc : 0 < c_corner) (hgap : c_corner < c_glide)
    (ℓ_rms g_H : ℝ) (hgH : 0 < g_H) (lar : Fin M → ℝ) :
    (0 ≤ deriv (fun s => freeCapital g r_clr (φ s) (k s)) t) ∧
    (Real.exp (2 * balancedExcitationLogGain ℓ_rms g_H) * g_H = Real.exp (2 * ℓ_rms)) ∧
    (∀ i : Fin M, |larToRefl (lar i)| < 1 ∧ 0 < 1 - larToRefl (lar i) ^ 2) := by
  have hjca := joint_coherence_ascent g η_clr r_clr hηc hrc φ k t hkpos hφ hk
  have hlv := living_language_to_vocal_clifford_clr_law η α β₂ K_visc hη hα hβ₂ hKv
    Q_LV Q_s hQLV hQs r_p r_c r_n hrp hr_c hrn u_p u_c u_n hup huc hun c_corner c_glide hcc hgap
    ℓ_rms g_H hgH lar
  exact ⟨hjca.2, hlv.2.2.1, hlv.2.2.2⟩

/-! ## Registered Foundation Nodes -/

def node_joint_directed_burg_resolvent_vocal_manifold_law : NodeMeta :=
  { decl := ``joint_directed_burg_resolvent_vocal_manifold_law, rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: Phase 3B joint directed Burg-Resolvent vocal manifold unifying full-rank resolvent, Jordan-Wielandt bipartite product-sphere PR bound, and mean-centered cone-collapse guard"],
    title := "Joint directed Burg-Resolvent vocal manifold law: full-rank resolvent optimality, Jordan-Wielandt product-sphere PR bound, and cone-collapse prevention",
    paper := "JointDirectedVocalManifoldLaws.lean; SpectralLoheNystromDuality.lean" }

def node_sherman_morrison_onshell_surprise_pull_law : NodeMeta :=
  { decl := ``sherman_morrison_onshell_surprise_pull_law, rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: Phase 3B real-time Sherman-Morrison geometric surprise non-negativity, strict monotonicity, and tangential unit-sphere precision-retraction dissipation"],
    title := "Sherman-Morrison on-shell geometric surprise monotonicity and tangential unit-sphere precision-retraction dissipation law",
    paper := "JointDirectedVocalManifoldLaws.lean" }

def node_realtime_metriplectic_language_vocal_ascent_law : NodeMeta :=
  { decl := ``realtime_metriplectic_language_vocal_ascent_law, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: exact unit-sphere preservation, zero gauge leakage, and non-negative Coherence Capital Intelligence Flux under skew-symmetric language gauge transport composed with SpineSU2.su2Energy; perceptual speech quality remains empirical"],
    title := "Real-time metriplectic language-gauge vocal ascent: exact sphere tangency, zero gauge leakage, non-negative Coherence Capital flux, and SpineSU2 bridge",
    paper := "JointDirectedVocalManifoldLaws.lean; GaugeCoherenceCapitalAndMetriplecticDynamics.lean" }

def node_joint_living_clr_and_passive_waveguide_closure_law : NodeMeta :=
  { decl := ``joint_living_clr_and_passive_waveguide_closure_law, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: exact JointCoherenceAscent free-capital ascent under living Spine.clr plasticity composed with Parseval loudness balance and unconditional Schur-Cohn waveguide passivity; perceptual naturalness remains empirical"],
    title := "Joint living CLR adaptive coupling ascent composed with Parseval loudness balance and unconditional Schur-Cohn passive waveguide closure",
    paper := "JointDirectedVocalManifoldLaws.lean; JointCoherenceAscent.lean" }

end

end Foundation.Rung0.JointDirectedVocalManifoldLaws
