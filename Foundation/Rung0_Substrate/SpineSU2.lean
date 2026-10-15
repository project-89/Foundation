/-
Rung 0 (substrate) — SU(2) AS A SECOND PRIMITIVE: the non-abelian sector of the spine (decision 2026-10-15).

`Primitives.lean` gives the U(1) oscillator (a phase on S¹ and an amplitude a ≥ 0). This file adds the SU(2)
oscillator `SU2Oscillator`: a frame `U ∈ SU(2)` (Mathlib's `Matrix.specialUnitaryGroup (Fin 2) ℂ`: unitary, det 1)
and an amplitude `a ≥ 0`. The SU(2) spine laws are DEFINITIONS over it (no new axioms; decision 2026-10-14). That a
physical substrate obeys them is empirical, as for the rest of the spine.

THE LAWS (definitions; none mentions a tree object, so every link to the tree below is a proved equation):
* A_H^SU(2) `su2Energy K s = −Σ_{ij} K_ij a_i a_j Re tr(U_i U_jᴴ)`: ordered double sum, self-terms included, RAW
  trace. The raw trace is chosen so that `motherEnergy` roots with factor 1; the price is the factor 2 = tr I₂ of the
  unification lemma.
* A_φ^SU(2) `su2Flow K s k = Σ_j ((K_kj + K_jk) a_k a_j / 2) (U_j − U_k U_jᴴ U_k)`: the Lohe flow in explicit matrix
  form. In the quaternion chart it is minus the unique induced-metric constrained gradient of half the energy
  (`su2Flow_eq_neg_constrainedGradient`). Since `toMatrixℂ` doubles both the metric (`frobReInner_toMatrixℂ`) and the
  energy, this is the Frobenius-metric Riemannian gradient descent of A_H^SU(2) on the frames; that Frobenius-side
  sentence is not separately formalized (there is no inner-product instance on `Matrix` at this pin).
* A_φ^SU(2) as the canon writes it, `su2CanonFlow K s k = Σ_j (K_kj a_k a_j / 2) (U_j − U_k U_jᴴ U_k)`, K not
  necessarily symmetric.
* The coupling field `su2Drive K s i = Σ_j K_ij a_j U_j`, and A_bound^SU(2) `su2WithinCapacity E s ↔ Σ a_i² ≤ E`.

WHAT IS PROVEN (kernel-checked; Mathlib + Spine + the existing non-abelian tree; no axiom, no sorry):

1. UNIFICATION: the U(1) spine is a sector of the SU(2) spine. `embedOsc` sends phase θ to the frame
   `diag(e^{iθ}, e^{−iθ})` (`u1Frame_coe`; the quaternion cos θ + sin θ·i) and keeps the amplitude. It is injective
   (`embedOsc_injective`).
   - `su2Energy_embedState`: `su2Energy K (embedState s) = 2 · energy K s` (factor 2 = tr I₂).
   - `su2Flow_embedState`: `su2Flow K (embedState s) k = phaseDrift K s k • (U_k X₀)` with X₀ = diag(i, −i) the
     generator of the embedded circle. The restricted flow IS spine A_φ (gradient form) pushed forward, with factor 1
     in angular velocity: the energy's factor 2 is cancelled by the metric's (‖U X₀‖²_F = 2), as in
     NetworkComposition's factor-two resolution.
   - `embedded_phase_trajectory_follows_su2Flow`: a phase trajectory obeying spine A_φ, once embedded, is an integral
     curve of `su2Flow` (derivative taken in the quaternion chart; its `toMatrixℂ` image is `su2Flow`).
   - `su2CanonFlow_embedState`: the canon SU(2) flow restricts to canon A_φ (`canonPhaseFlow K 0 0`).
     `su2CanonFlow_symm_eq_half`: for symmetric K it is half the gradient flow (the factor-2 convention).
   - `su2WithinCapacity_embedState`: A_bound is unchanged.
2. ROOTING (each an equation between an independently defined spine object, specialized, and a tree object):
   - `su2Energy_eq_motherEnergy`: A_H^SU(2) IS `motherEnergy` (MotherPrimitive) at R ≡ 1 on the frames `a_i U_i`.
   - `motherEnergy_pureGauge_eq_su2Energy`: `motherEnergy` at a PURE-GAUGE connection R_ij = g_i g_jᴴ IS A_H^SU(2) of
     the gauge-transformed state.
   - `su2Energy_eq_sum_bondReLin`: the energy's bond is `bondReLin 1` (MotherPrimitive).
   - `su2Energy_ofQuat`, `quatEnergy_untwisted_eq_half_su2Energy`: `quatEnergy` (NetworkComposition) at r ≡ 1 is half
     A_H^SU(2), for EVERY quaternion configuration (polar decomposition `polarState`).
   - `su2Drive_eq_motherDrive`, `su2Drive_ofQuat`: `motherDrive` and `quatDrive` at the untwisted connection.
   - `su2Flow_ofQuat_eq_tangentProj`, `su2Flow_ofQuat_eq_networkLoheVelocity`, `su2Flow_ofQuat_eq_loheRHS`: the SU(2)
     flow IS twice `tangentProj` (MotherPrimitive), twice `networkLoheVelocity` (NetworkComposition) and `−2 loheRHS`
     (BridgeLohe) of the network drive at the symmetrized amplitude-weighted coupling `symAmpK`.
     `su2Flow_eq_frobTangentProj`: matrix-only form, every state: twice `frobTangentProj` (BridgeSU2) at the frame.
   - `su2CanonFlow_ofQuat_eq_directedLohe`, `su2CanonFlow_ofQuat_eq_networkLoheVelocity`: the canon SU(2) flow IS
     `generalizedDirectedLoheField` (constant weights K_ij a_i a_j, identity transport) and `networkLoheVelocity` at
     r ≡ 1, for every K ≥ 0.
   - `su2CanonFlow_pair`, `loheRHS_eq_neg_su2CanonFlow_pair`, `loheVelocity_eq_neg_su2CanonFlow_pair`: on a
     two-oscillator pair, `tangentProj z g`, `loheRHS z g` and `loheVelocity z g` (at E = ℍ) ARE the canon SU(2) flow,
     for EVERY unit z ∈ ℍ and EVERY g ∈ ℍ (whole-domain rooting on ℍ).
3. ROOTED CONSEQUENCES (tree theorems, now theorems about the spine):
   - `su2Flow_eq_neg_constrainedGradient` (from `network_composition_descent`): `su2Flow = toMatrixℂ (−t)` with t the
     unique induced-metric constrained gradient of the sitewise energy, which is half A_H^SU(2)
     (`quatEnergy_symAmpK_eq_half_su2Energy`). The SU(2) flow IS the Riemannian gradient descent of A_H^SU(2), sitewise,
     in the quaternion chart.
   - `su2Flow_mem_su2TangentAt` (from `networkLoheVelocity_tangent_certified`): at every state the flow lies in
     `U_k · 𝔰𝔲(2)`, the tangent space of SU(2).
   - `su2Flow_retractionStep_mem_SU2` (from MotherPrimitive + NormalizedResidualRetraction): the normalized Euler step
     of the flow stays in SU(2), for every step size.
4. THE ORGANISM (experiments/lm_core/nursery_gate_v0/w1/organism_w1.py, `fast_drift`/`langevin`). The body is U(1):
   complex amplitudes `w_i = a_i e^{iφ_i}`. It has no SU(2) degree of freedom, so the SU(2) spine meets it only in
   the abelian sector, `w_i ↦ (diag(e^{iφ_i}, e^{−iφ_i}), a_i)` (`phasor`, `phasor_lift`; the quaternion
   Re w + Im w·i). For a REAL symmetric coupling C = K ≥ 0:
   - the pairwise drift `(w @ C.T)_i = Σ_j C_ij w_j` of `fast_drift` IS the (0,0) entry of the SU(2) drive on the
     sector (`su2Drive_embedState`: the drive is `diag(Σ_j K_ij w_j, conj Σ_j K_ij w_j)`);
   - the organism's pairwise energy is `H_pair = −½ Re Σ_{kj} C_kj conj(w_k) w_j` (v05/organism.py `energy`; its drift is
     `−2 ∂H/∂conj(w)`). Spine A_H is `−Re Σ conj(w_i) K_ij w_j` (`energy_eq_neg_re_phasor`) and A_H^SU(2) on the sector is
     twice that (`su2Energy_embedState_eq_phasor`), so at C = K: H_pair = ½ A_H = ¼ A_H^SU(2). The ½ is the factor-2
     convention K_Lean = K_runtime/2 of EngineRuntimeBridge; the further ½ is tr I₂.

SCOPE (do not round up):
- Frames in genuine SU(2). Tree objects are rooted only on the slice the spine reaches: d = 2; frames in
  ℝ≥0·SU(2) (the real span toMatrixℂ(ℍ)); the untwisted connection (R ≡ 1, r ≡ 1), or a pure-gauge connection for
  the energy only; couplings K ≥ 0 (a Coupling is NNReal).
- Flow statements are velocity fields at one state, plus one trajectory statement for the abelian sector. The
  gradient characterization is the tree's sitewise constrained gradient (one site varied, the others held), read
  in the quaternion chart. Mathlib has no norm instance on `Matrix` at this pin (the obstruction BridgeRiesz
  records), so matrix-valued derivatives are stated through `toMatrixℂ`.
- Deterministic: no noise, no intrinsic precession (the Lohe term −iH_i U_i), no drive.

NOT COVERED:
- General (curved) SU(2) connections: `motherEnergy`, `quatEnergy`, `networkLoheVelocity`, `network_composition*` at a
  twisted reciprocal connection are rooted only on the untwisted slice (plus pure gauge, energy only). A non-abelian
  connection law is the SU(2) version of the bond-twist law and is not built here.
- Matrices outside the real span of SU(2) (generic 2×2 complex U), d ≠ 2, negative couplings.
- A_K (plastic coupling) on SU(2); noise on SU(2); A_a beyond the unchanged scalar law.
- ODE-level facts: existence/uniqueness of the SU(2) flow, invariance of the abelian sector under it (needs
  uniqueness), and energy descent along trajectories.
- State-dependent (attention) weights and learned transports in `generalizedDirectedLoheField`: only the
  constant-weight, identity-transport slice is rooted.
- The organism's Hermitian (complex-phase) C, Stuart–Landau local term, between-module inhibition, triadic organ,
  clamp drive, Euler–Maruyama noise and amp_max cap: none is expressed by this law.
- PlaquetteCurvature, MatrixBond, SU2ReadoutRank, AttentionResidualJacobianBridge, LoheContinuousDepthLimit: untouched.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.NetworkComposition
import Foundation.Rung0_Substrate.GeneralizedDirectedLoheField
import Foundation.Rung0_Substrate.NormalizedResidualRetraction

namespace Foundation.Rung0.SpineSU2

open Foundation.Rung0 Foundation.Rung0.Spine
open scoped Matrix Quaternion RealInnerProductSpace

variable {n : ℕ}

/-! ## The carrier -/

/-- The group `SU(2)`: Mathlib's special unitary group of `2×2` complex matrices (unitary, determinant 1). -/
abbrev SU2 : Type := ↥(Matrix.specialUnitaryGroup (Fin 2) ℂ)

/-- **PRIMITIVE 1′ — the SU(2) oscillator.** A frame `U ∈ SU(2)` and an amplitude `a ≥ 0`. -/
@[ext] structure SU2Oscillator where
  frame : SU2
  amp   : NNReal

/-- A multiplicity of SU(2) oscillators: one per site. -/
abbrev SU2State (n : ℕ) := Fin n → SU2Oscillator

/-- The frame of an SU(2) oscillator, as a `2×2` complex matrix. -/
def SU2Oscillator.U (o : SU2Oscillator) : Matrix (Fin 2) (Fin 2) ℂ := (o.frame : Matrix (Fin 2) (Fin 2) ℂ)

/-! ## A_H on SU(2) -/

/-- **A_H^SU(2).** `E(s) = −Σ_{ij} K_ij a_i a_j Re tr(U_i U_jᴴ)` (ordered double sum, self-terms included, raw trace). -/
noncomputable def su2Energy (K : Coupling (Fin n)) (s : SU2State n) : ℝ :=
  - ∑ i, ∑ j, Kr K i j * ((s i).amp : ℝ) * ((s j).amp : ℝ) * (Matrix.trace ((s i).U * ((s j).U)ᴴ)).re

/-! ## The U(1) embedding -/

/-- The unit quaternion `cos θ + sin θ · i` of a circle angle. -/
noncomputable def u1Quat (θ : Real.Angle) : ℍ := ⟨θ.cos, θ.sin, 0, 0⟩

theorem normSq_u1Quat (θ : Real.Angle) : Quaternion.normSq (u1Quat θ) = 1 := by
  rw [Quaternion.normSq_def']
  have h := Real.Angle.cos_sq_add_sin_sq θ
  simp only [u1Quat]
  linarith [h]

/-- The embedded U(1) frame `diag(e^{iθ}, e^{−iθ}) ∈ SU(2)` (`u1Frame_coe` gives the diagonal form). -/
noncomputable def u1Frame (θ : Real.Angle) : SU2 :=
  ⟨Quaternion.toMatrixℂ (u1Quat θ), Quaternion.toMatrixℂ_mem_specialUnitaryGroup (normSq_u1Quat θ)⟩

/-- The embedded frame is `diag(e^{iθ}, e^{−iθ})`. -/
theorem u1Frame_coe (x : ℝ) :
    ((u1Frame (x : Real.Angle)) : Matrix (Fin 2) (Fin 2) ℂ)
      = !![Complex.exp (x * Complex.I), 0; 0, Complex.exp (-(x * Complex.I))] := by
  have e1 : Complex.exp (x * Complex.I) = ⟨Real.cos x, Real.sin x⟩ := by
    apply Complex.ext
    · exact Complex.exp_ofReal_mul_I_re x
    · exact Complex.exp_ofReal_mul_I_im x
  have e2 : Complex.exp (-(x * Complex.I)) = ⟨Real.cos x, -Real.sin x⟩ := by
    have h : -((x : ℂ) * Complex.I) = ((-x : ℝ) : ℂ) * Complex.I := by push_cast; ring
    rw [h]
    apply Complex.ext
    · rw [Complex.exp_ofReal_mul_I_re, Real.cos_neg]
    · rw [Complex.exp_ofReal_mul_I_im, Real.sin_neg]
  rw [e1, e2]
  show Quaternion.toMatrixℂ (u1Quat (x : Real.Angle)) = _
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Quaternion.toMatrixℂ_apply, Quaternion.toMatrixℂFun, u1Quat, Real.Angle.cos_coe,
      Real.Angle.sin_coe, Complex.ext_iff]

/-- The U(1) oscillator embedded as an SU(2) oscillator: phase `θ ↦ diag(e^{iθ}, e^{−iθ})`, same amplitude. -/
noncomputable def embedOsc (o : Oscillator) : SU2Oscillator := ⟨u1Frame o.phase, o.amp⟩

/-- A spine state embedded site by site. -/
noncomputable def embedState (s : State n) : SU2State n := fun i => embedOsc (s i)

/-! ## Trace and angle algebra -/

/-- `Re tr(toMatrixℂ p · (toMatrixℂ q)ᴴ) = 2 ⟪p, q⟫`: the raw trace is twice the quaternion inner product. -/
theorem re_trace_toMatrixℂ_mul_conjTranspose (p q : ℍ) :
    (Matrix.trace (Quaternion.toMatrixℂ p * (Quaternion.toMatrixℂ q)ᴴ)).re = 2 * ⟪p, q⟫ := by
  rw [Quaternion.toMatrixℂ_conjTranspose, ← map_mul, Quaternion.toMatrixℂ_trace, Complex.ofReal_re,
    Quaternion.inner_def]

theorem angle_cos_sub (θ θ' : Real.Angle) :
    Real.Angle.cos (θ - θ') = θ.cos * θ'.cos + θ.sin * θ'.sin := by
  induction θ using Real.Angle.induction_on with
  | h x =>
    induction θ' using Real.Angle.induction_on with
    | h y =>
      rw [← Real.Angle.coe_sub, Real.Angle.cos_coe, Real.Angle.cos_coe, Real.Angle.cos_coe,
        Real.Angle.sin_coe, Real.Angle.sin_coe, Real.cos_sub]

theorem angle_sin_sub (θ θ' : Real.Angle) :
    Real.Angle.sin (θ - θ') = θ.sin * θ'.cos - θ.cos * θ'.sin := by
  induction θ using Real.Angle.induction_on with
  | h x =>
    induction θ' using Real.Angle.induction_on with
    | h y =>
      rw [← Real.Angle.coe_sub, Real.Angle.sin_coe, Real.Angle.cos_coe, Real.Angle.cos_coe,
        Real.Angle.sin_coe, Real.Angle.sin_coe, Real.sin_sub]

/-- `⟪u1Quat θ, u1Quat θ'⟫ = cos(θ − θ')`. -/
theorem inner_u1Quat (θ θ' : Real.Angle) : ⟪u1Quat θ, u1Quat θ'⟫ = Real.Angle.cos (θ - θ') := by
  rw [Quaternion.inner_def, angle_cos_sub]
  simp only [u1Quat, Quaternion.re_mul, Quaternion.re_star, Quaternion.imI_star, Quaternion.imJ_star,
    Quaternion.imK_star]
  ring

/-! ## THE UNIFICATION LEMMA -/

/-- **UNIFICATION (energy).** On embedded U(1) states the SU(2) energy is exactly twice spine A_H:
`su2Energy K (embedState s) = 2 · energy K s`. The factor is `2 = tr I₂`. -/
theorem su2Energy_embedState (K : Coupling (Fin n)) (s : State n) :
    su2Energy K (embedState s) = 2 * energy K s := by
  unfold su2Energy energy embedState embedOsc
  simp only [SU2Oscillator.U, u1Frame]
  rw [mul_neg, neg_inj, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [re_trace_toMatrixℂ_mul_conjTranspose, inner_u1Quat]
  ring

/-! ## A_φ on SU(2): the Lohe flow -/

/-- **A_φ^SU(2)** (the Lohe flow): `U̇_k = Σ_j ((K_kj + K_jk) a_k a_j / 2) · (U_j − U_k U_jᴴ U_k)`. Its gradient
characterization (quaternion chart) is `su2Flow_eq_neg_constrainedGradient`. -/
noncomputable def su2Flow (K : Coupling (Fin n)) (s : SU2State n) (k : Fin n) : Matrix (Fin 2) (Fin 2) ℂ :=
  ∑ j, ((Kr K k j + Kr K j k) * ((s k).amp : ℝ) * ((s j).amp : ℝ) / 2) •
    ((s j).U - (s k).U * ((s j).U)ᴴ * (s k).U)

/-- The quaternion unit `i`. -/
def qI : ℍ := ⟨0, 1, 0, 0⟩

/-- The generator of the embedded circle, `X₀ = toMatrixℂ(i) = diag(i, −i)` (`u1Gen_eq`). -/
noncomputable def u1Gen : Matrix (Fin 2) (Fin 2) ℂ := Quaternion.toMatrixℂ qI

theorem u1Gen_eq : u1Gen = !![Complex.I, 0; 0, -Complex.I] := by
  unfold u1Gen qI
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Quaternion.toMatrixℂ_apply, Quaternion.toMatrixℂFun, Complex.ext_iff]

/-- The Lohe term on the embedded circle: `q_j − q_k q̄_j q_k = 2 sin(θ_j − θ_k) · q_k i`. -/
theorem u1Quat_lohe_term (θj θk : Real.Angle) :
    u1Quat θj - u1Quat θk * star (u1Quat θj) * u1Quat θk
      = (2 * Real.Angle.sin (θj - θk)) • (u1Quat θk * qI) := by
  have h := Real.Angle.cos_sq_add_sin_sq θk
  rw [angle_sin_sub]
  ext
  · simp [u1Quat, qI, Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]
    linear_combination (-θj.cos) * h
  · simp [u1Quat, qI, Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]
    linear_combination (-θj.sin) * h
  · simp [u1Quat, qI, Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]
  · simp [u1Quat, qI, Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]

/-- **UNIFICATION (flow).** On embedded U(1) states the SU(2) flow at site `k` is spine A_φ times the tangent
`U_k X₀` of the embedded circle: `su2Flow K (embedState s) k = phaseDrift K s k • (U_k · X₀)`. -/
theorem su2Flow_embedState (K : Coupling (Fin n)) (s : State n) (k : Fin n) :
    su2Flow K (embedState s) k = phaseDrift K s k • ((embedState s k).U * u1Gen) := by
  have hterm : ∀ j, (embedState s j).U - (embedState s k).U * ((embedState s j).U)ᴴ * (embedState s k).U
      = (2 * Real.Angle.sin ((s j).phase - (s k).phase)) • ((embedState s k).U * u1Gen) := by
    intro j
    simp only [embedState, embedOsc, SU2Oscillator.U, u1Frame, u1Gen]
    rw [Quaternion.toMatrixℂ_conjTranspose, ← map_mul, ← map_mul, ← map_sub, u1Quat_lohe_term, map_smul,
      map_mul]
  unfold su2Flow
  simp_rw [hterm, smul_smul, ← Finset.sum_smul]
  congr 1
  unfold phaseDrift
  rw [← Finset.sum_neg_distrib]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [show (s k).phase - (s j).phase = -((s j).phase - (s k).phase) by abel, Real.Angle.sin_neg]
  simp only [embedState, embedOsc]
  ring

/-! ## Quaternion realization of SU(2) states -/

/-- A state realized by unit quaternions: frames `toMatrixℂ q_i`, amplitudes `a_i`. -/
noncomputable def ofQuat (q : Fin n → ℍ) (hq : ∀ i, ‖q i‖ = 1) (a : Fin n → NNReal) : SU2State n :=
  fun i => ⟨⟨Quaternion.toMatrixℂ (q i),
    Quaternion.toMatrixℂ_mem_specialUnitaryGroup (normSq_one_of_norm_one (hq i))⟩, a i⟩

/-- A unit-quaternion preimage of an SU(2) frame (it exists by `exists_quaternion_toMatrixℂ_eq`). -/
noncomputable def frameQuat (U : SU2) : ℍ := Classical.choose (Quaternion.exists_quaternion_toMatrixℂ_eq U.2)

theorem toMatrixℂ_frameQuat (U : SU2) :
    Quaternion.toMatrixℂ (frameQuat U) = (U : Matrix (Fin 2) (Fin 2) ℂ) :=
  (Classical.choose_spec (Quaternion.exists_quaternion_toMatrixℂ_eq U.2)).2

theorem norm_frameQuat (U : SU2) : ‖frameQuat U‖ = 1 := by
  have h := (Classical.choose_spec (Quaternion.exists_quaternion_toMatrixℂ_eq U.2)).1
  rw [Quaternion.normSq_eq_norm_mul_self] at h
  have h0 := norm_nonneg (frameQuat U)
  change ‖frameQuat U‖ * ‖frameQuat U‖ = 1 at h
  nlinarith

/-- Every SU(2) state is quaternion-realized. -/
theorem eq_ofQuat (s : SU2State n) :
    s = ofQuat (fun i => frameQuat (s i).frame) (fun i => norm_frameQuat (s i).frame) (fun i => (s i).amp) := by
  funext i
  refine SU2Oscillator.ext ?_ rfl
  exact Subtype.ext (toMatrixℂ_frameQuat (s i).frame).symm

/-! ## Rooting the energy -/

/-- `Re tr(A Bᴴ) = Re tr(Aᴴ B)`. -/
theorem re_trace_mul_conjTranspose_comm (A B : Matrix (Fin 2) (Fin 2) ℂ) :
    (Matrix.trace (A * Bᴴ)).re = (Matrix.trace (Aᴴ * B)).re := by
  rw [Matrix.trace_mul_comm]
  exact frobReInner_symm B A

/-- **ROOTING `motherEnergy`.** The SU(2) spine energy IS the mother energy at the untwisted connection `R ≡ 1`,
on the amplitude-scaled frames `a_i U_i`. -/
theorem su2Energy_eq_motherEnergy (K : Coupling (Fin n)) (s : SU2State n) :
    su2Energy K s = motherEnergy (Kr K) (fun _ _ => 1) (fun i => ((s i).amp : ℝ) • (s i).U) := by
  unfold su2Energy motherEnergy
  congr 1
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rw [Matrix.mul_one, Matrix.conjTranspose_smul, star_trivial, Matrix.smul_mul, Matrix.mul_smul,
    Matrix.trace_smul, Matrix.trace_smul, re_trace_mul_conjTranspose_comm]
  simp only [Complex.smul_re, smul_eq_mul]
  ring

/-- **ROOTING `quatEnergy`.** On a quaternion-realized state the SU(2) spine energy is twice the quaternion network
energy at the untwisted connection `r ≡ 1`, on the amplitude-scaled quaternions `a_i q_i`. -/
theorem su2Energy_ofQuat (K : Coupling (Fin n)) (q : Fin n → ℍ) (hq : ∀ i, ‖q i‖ = 1)
    (a : Fin n → NNReal) :
    su2Energy K (ofQuat q hq a) = 2 * quatEnergy (Kr K) (fun _ _ => 1) (fun i => (a i : ℝ) • q i) := by
  rw [su2Energy_eq_motherEnergy, ← motherEnergy_toMatrixℂ]
  congr 1
  · funext _ _
    exact (map_one Quaternion.toMatrixℂ).symm
  · funext i
    rw [map_smul]
    rfl

/-! ## Rooting the flow -/

/-- The symmetrized amplitude-weighted coupling `K'_ij = (K_ij + K_ji) a_i a_j / 2` that the frame flow sees. -/
noncomputable def symAmpK (K : Coupling (Fin n)) (a : Fin n → NNReal) (i j : Fin n) : ℝ :=
  (Kr K i j + Kr K j i) * (a i : ℝ) * (a j : ℝ) / 2

theorem symAmpK_symm (K : Coupling (Fin n)) (a : Fin n → NNReal) (i j : Fin n) :
    symAmpK K a i j = symAmpK K a j i := by
  unfold symAmpK; ring

/-- Symmetrizing and absorbing the amplitudes leaves the quaternion double-sum energy unchanged. -/
theorem quatEnergy_symAmpK (K : Coupling (Fin n)) (a : Fin n → NNReal) (q : Fin n → ℍ) :
    quatEnergy (symAmpK K a) (fun _ _ => 1) q
      = quatEnergy (Kr K) (fun _ _ => 1) (fun i => (a i : ℝ) • q i) := by
  unfold quatEnergy symAmpK
  rw [neg_inj]
  simp only [one_mul, real_inner_smul_left, real_inner_smul_right]
  have hswap : ∑ i, ∑ j, Kr K j i * (a i : ℝ) * (a j : ℝ) * ⟪q i, q j⟫
      = ∑ i, ∑ j, Kr K i j * (a i : ℝ) * (a j : ℝ) * ⟪q i, q j⟫ := by
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    rw [real_inner_comm]; ring
  have hsplit : ∑ i, ∑ j, (Kr K i j + Kr K j i) * (a i : ℝ) * (a j : ℝ) / 2 * ⟪q i, q j⟫
      = (∑ i, ∑ j, Kr K i j * (a i : ℝ) * (a j : ℝ) * ⟪q i, q j⟫
        + ∑ i, ∑ j, Kr K j i * (a i : ℝ) * (a j : ℝ) * ⟪q i, q j⟫) / 2 := by
    rw [← Finset.sum_add_distrib, Finset.sum_div]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← Finset.sum_add_distrib, Finset.sum_div]
    refine Finset.sum_congr rfl fun j _ => ?_
    ring
  rw [hsplit, hswap]
  refine (div_eq_iff (two_ne_zero)).mpr ?_
  rw [mul_two]
  congr 1 <;> refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_ <;> ring

/-- The quaternion network energy at the symmetrized coupling is half the SU(2) spine energy. -/
theorem quatEnergy_symAmpK_eq_half_su2Energy (K : Coupling (Fin n)) (q : Fin n → ℍ)
    (hq : ∀ i, ‖q i‖ = 1) (a : Fin n → NNReal) :
    quatEnergy (symAmpK K a) (fun _ _ => 1) q = su2Energy K (ofQuat q hq a) / 2 := by
  rw [su2Energy_ofQuat, quatEnergy_symAmpK]
  ring

/-- The quaternion identity behind the Lohe form: `z ḡ z = 2⟪g, z⟫ z − |z|² g`. -/
theorem quat_mul_star_mul (z g : ℍ) :
    z * star g * z = (2 * ⟪g, z⟫) • z - Quaternion.normSq z • g := by
  rw [Quaternion.inner_def, Quaternion.normSq_def']
  ext <;> simp [Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul] <;> ring

/-- For a unit quaternion `z`, the Lohe term `g − z ḡ z` is twice the tangent projection `g − ⟪g, z⟫ z`. -/
theorem lohe_term_eq_two_tangentProj {z : ℍ} (hz : ‖z‖ = 1) (g : ℍ) :
    g - z * star g * z = (2:ℝ) • tangentProj z g := by
  rw [quat_mul_star_mul, normSq_one_of_norm_one hz]
  unfold tangentProj
  module

/-- `tangentProj z` is linear in its second argument. -/
theorem tangentProj_sum_smul (z : ℍ) (c : Fin n → ℝ) (g : Fin n → ℍ) :
    tangentProj z (∑ j, c j • g j) = ∑ j, c j • tangentProj z (g j) := by
  unfold tangentProj
  simp only [sum_inner, real_inner_smul_left, Finset.sum_smul, smul_sub, Finset.sum_sub_distrib, smul_smul]

/-- **ROOTING `tangentProj`.** On a quaternion-realized state the SU(2) spine flow is twice the generic unit-sphere
tangent projection of the network drive (at the symmetrized amplitude-weighted coupling, connection `r ≡ 1`). -/
theorem su2Flow_ofQuat_eq_tangentProj (K : Coupling (Fin n)) (q : Fin n → ℍ) (hq : ∀ i, ‖q i‖ = 1)
    (a : Fin n → NNReal) (k : Fin n) :
    su2Flow K (ofQuat q hq a) k
      = Quaternion.toMatrixℂ ((2:ℝ) • tangentProj (q k) (quatDrive (symAmpK K a) (fun _ _ => 1) q k)) := by
  have hterm : ∀ j, (ofQuat q hq a j).U - (ofQuat q hq a k).U * ((ofQuat q hq a j).U)ᴴ * (ofQuat q hq a k).U
      = Quaternion.toMatrixℂ ((2:ℝ) • tangentProj (q k) (q j)) := by
    intro j
    simp only [ofQuat, SU2Oscillator.U]
    rw [Quaternion.toMatrixℂ_conjTranspose, ← map_mul, ← map_mul, ← map_sub,
      lohe_term_eq_two_tangentProj (hq k)]
  unfold su2Flow quatDrive
  simp_rw [hterm, one_mul, tangentProj_sum_smul, Finset.smul_sum, map_sum, map_smul]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [smul_comm]
  rfl

/-- **ROOTING `networkLoheVelocity`.** On a quaternion-realized state the SU(2) spine flow is twice the network Lohe
velocity of `NetworkComposition` at the symmetrized amplitude-weighted coupling and connection `r ≡ 1`. -/
theorem su2Flow_ofQuat_eq_networkLoheVelocity (K : Coupling (Fin n)) (q : Fin n → ℍ)
    (hq : ∀ i, ‖q i‖ = 1) (a : Fin n → NNReal) (k : Fin n) :
    su2Flow K (ofQuat q hq a) k
      = Quaternion.toMatrixℂ ((2:ℝ) • networkLoheVelocity (symAmpK K a) (fun _ _ => 1) q k) := by
  have hzz : ⟪q k, q k⟫ = 1 := by rw [real_inner_self_eq_norm_sq, hq k]; norm_num
  rw [su2Flow_ofQuat_eq_tangentProj, networkLoheVelocity, tangentProj_eq_mul_su2Proj hzz]

/-- **ROOTING `loheRHS`.** The SU(2) spine flow is `−2 · loheRHS` of `BridgeLohe` at the network drive. -/
theorem su2Flow_ofQuat_eq_loheRHS (K : Coupling (Fin n)) (q : Fin n → ℍ) (hq : ∀ i, ‖q i‖ = 1)
    (a : Fin n → NNReal) (k : Fin n) :
    su2Flow K (ofQuat q hq a) k
      = Quaternion.toMatrixℂ ((-2:ℝ) • loheRHS (q k) (quatDrive (symAmpK K a) (fun _ _ => 1) q k)) := by
  rw [su2Flow_ofQuat_eq_networkLoheVelocity, loheRHS_quatDrive_eq_neg_velocity, smul_neg, neg_smul, neg_neg]

/-- **THE SU(2) FLOW IS THE CONSTRAINED GRADIENT DESCENT (rooted consequence of `network_composition_descent`).**
On a quaternion-realized state, if `t` is the induced-metric constrained gradient at `q_k` of the sitewise energy
`z ↦ quatEnergy K' 1 (q with site k := z)` (which is half the spine energy on SU(2),
`quatEnergy_symAmpK_eq_half_su2Energy`), then the SU(2) spine flow at `k` is `toMatrixℂ (−t)`. -/
theorem su2Flow_eq_neg_constrainedGradient (K : Coupling (Fin n)) (q : Fin n → ℍ)
    (hq : ∀ i, ‖q i‖ = 1) (a : Fin n → NNReal) (k : Fin n) {t : ℍ}
    (ht : InnerProductSpace.IsConstrainedGradientFor
      (fun z => quatEnergy (symAmpK K a) (fun _ _ => 1) (Function.update q k z)) (q k) t) :
    su2Flow K (ofQuat q hq a) k = Quaternion.toMatrixℂ (-t) := by
  rw [su2Flow_ofQuat_eq_networkLoheVelocity,
    network_composition_descent (symAmpK K a) (fun _ _ => 1) q k (fun j => symAmpK_symm K a k j)
      (fun _ => (star_one ℍ).symm) (hq k) ht]

/-- **ROOTING `frobTangentProj` (any state).** The SU(2) spine flow is twice the homogeneous Frobenius tangent
projection of `BridgeSU2` at the frame `U_k`, applied to the drive `Σ_j K'_kj U_j`. Matrix-only statement. -/
theorem su2Flow_eq_frobTangentProj (K : Coupling (Fin n)) (s : SU2State n) (k : Fin n) :
    su2Flow K s k
      = (2:ℝ) • frobTangentProj (s k).U (∑ j, symAmpK K (fun i => (s i).amp) k j • (s j).U) := by
  have h := su2Flow_ofQuat_eq_tangentProj K (fun i => frameQuat (s i).frame) (fun i => norm_frameQuat (s i).frame)
    (fun i => (s i).amp) k
  rw [← eq_ofQuat s] at h
  have hzz : ⟪frameQuat (s k).frame, frameQuat (s k).frame⟫ = 1 := by
    rw [real_inner_self_eq_norm_sq, norm_frameQuat]; norm_num
  rw [h, map_smul, toMatrixℂ_tangentProj hzz, toMatrixℂ_frameQuat]
  unfold quatDrive
  simp only [one_mul, map_sum, map_smul, toMatrixℂ_frameQuat]
  rfl

/-- **THE SU(2) FLOW IS TANGENT TO SU(2) (rooted consequence of `networkLoheVelocity_tangent_certified`).** For every
state and site, `su2Flow K s k ∈ su2TangentAt U_k = U_k · 𝔰𝔲(2)`. -/
theorem su2Flow_mem_su2TangentAt (K : Coupling (Fin n)) (s : SU2State n) (k : Fin n) :
    su2Flow K s k ∈ su2TangentAt (s k).U := by
  have h := su2Flow_ofQuat_eq_networkLoheVelocity K (fun i => frameQuat (s i).frame)
    (fun i => norm_frameQuat (s i).frame) (fun i => (s i).amp) k
  rw [← eq_ofQuat s] at h
  obtain ⟨X, hXs, hXt, hX⟩ := networkLoheVelocity_tangent_certified
    (symAmpK K (fun i => (s i).amp)) (fun _ _ => 1) (fun i => frameQuat (s i).frame) k
  refine ⟨(2:ℝ) • X, ?_, ?_, ?_⟩
  · rw [Matrix.conjTranspose_smul, star_trivial, hXs, smul_neg]
  · rw [Matrix.trace_smul, hXt, smul_zero]
  · rw [h, map_smul, hX, toMatrixℂ_frameQuat, Matrix.mul_smul]
    rfl

/-! ## The abelian sector at the level of trajectories -/

theorem u1Quat_coe (x : ℝ) : u1Quat (x : Real.Angle) = Real.cos x • (1 : ℍ) + Real.sin x • qI := by
  ext <;> simp [u1Quat, qI, Real.Angle.cos_coe, Real.Angle.sin_coe]

/-- The embedded circle `x ↦ cos x + sin x · i` has velocity `q(x) · i` (in the quaternion chart of SU(2)). -/
theorem hasDerivAt_u1Quat (x : ℝ) :
    HasDerivAt (fun y : ℝ => u1Quat (y : Real.Angle)) (u1Quat (x : Real.Angle) * qI) x := by
  have h := ((Real.hasDerivAt_cos x).smul_const (1 : ℍ)).add ((Real.hasDerivAt_sin x).smul_const qI)
  have hf : (fun y : ℝ => u1Quat (y : Real.Angle)) = fun y => Real.cos y • (1 : ℍ) + Real.sin y • qI := by
    funext y; exact u1Quat_coe y
  rw [hf]
  convert h using 1
  ext <;> simp [u1Quat, qI, Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul,
    Real.Angle.cos_coe, Real.Angle.sin_coe]

/-- A spine state from real phase lifts and fixed amplitudes. -/
noncomputable def liftState (φ : Fin n → ℝ) (a : Fin n → NNReal) : State n := fun i => ⟨(φ i : Real.Angle), a i⟩

/-- **THE U(1) SPINE IS A SECTOR OF THE SU(2) SPINE (trajectories).** If the phase `φ_k` follows spine A_φ at time
`t`, the embedded frame `u1Quat (φ_k)` (quaternion chart of `diag(e^{iφ_k}, e^{−iφ_k})`) has a derivative at `t`
whose `toMatrixℂ` image IS the SU(2) spine flow `su2Flow` at the embedded state. -/
theorem embedded_phase_trajectory_follows_su2Flow (K : Coupling (Fin n)) (a : Fin n → NNReal)
    (φ : ℝ → Fin n → ℝ) (t : ℝ) (k : Fin n)
    (hφ : HasDerivAt (fun τ => φ τ k) (phaseDrift K (liftState (φ t) a) k) t) :
    HasDerivAt (fun τ => u1Quat (φ τ k : Real.Angle))
        (phaseDrift K (liftState (φ t) a) k • (u1Quat (φ t k : Real.Angle) * qI)) t ∧
      Quaternion.toMatrixℂ (phaseDrift K (liftState (φ t) a) k • (u1Quat (φ t k : Real.Angle) * qI))
        = su2Flow K (embedState (liftState (φ t) a)) k := by
  have h1 := HasDerivAt.scomp t (hasDerivAt_u1Quat (φ t k)) hφ
  refine ⟨h1, ?_⟩
  rw [su2Flow_embedState, map_smul, map_mul]
  rfl

/-! ## The coupling field (drive) -/

/-- The SU(2) coupling field at site `i`: `D_i = Σ_j K_ij a_j U_j`. -/
noncomputable def su2Drive (K : Coupling (Fin n)) (s : SU2State n) (i : Fin n) : Matrix (Fin 2) (Fin 2) ℂ :=
  ∑ j, (Kr K i j * ((s j).amp : ℝ)) • (s j).U

/-- **ROOTING `motherDrive`.** The SU(2) drive IS the mother drive at the untwisted connection on `a_j U_j`. -/
theorem su2Drive_eq_motherDrive (K : Coupling (Fin n)) (s : SU2State n) (i : Fin n) :
    su2Drive K s i = motherDrive (Kr K) (fun _ _ => 1) (fun j => ((s j).amp : ℝ) • (s j).U) i := by
  unfold su2Drive motherDrive
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [Matrix.one_mul, smul_smul]

/-- **ROOTING `quatDrive`.** On a quaternion-realized state the SU(2) drive IS `toMatrixℂ` of the quaternion
network drive at `r ≡ 1` on `a_j q_j`. -/
theorem su2Drive_ofQuat (K : Coupling (Fin n)) (q : Fin n → ℍ) (hq : ∀ i, ‖q i‖ = 1)
    (a : Fin n → NNReal) (i : Fin n) :
    su2Drive K (ofQuat q hq a) i
      = Quaternion.toMatrixℂ (quatDrive (Kr K) (fun _ _ => 1) (fun j => (a j : ℝ) • q j) i) := by
  rw [su2Drive_eq_motherDrive, ← motherDrive_toMatrixℂ]
  congr 1
  · funext _ _
    exact (map_one Quaternion.toMatrixℂ).symm
  · funext j
    rw [map_smul]
    rfl

/-- The SU(2) energy is minus the amplitude-weighted overlap of each frame with its drive. -/
theorem su2Energy_eq_neg_sum_drive (K : Coupling (Fin n)) (s : SU2State n) :
    su2Energy K s = - ∑ i, ((s i).amp : ℝ) * (Matrix.trace ((s i).U * (su2Drive K s i)ᴴ)).re := by
  unfold su2Energy su2Drive
  congr 1
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Matrix.conjTranspose_sum, Matrix.mul_sum, Matrix.trace_sum, Complex.re_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [Matrix.conjTranspose_smul, star_trivial, Matrix.mul_smul, Matrix.trace_smul, Complex.smul_re,
    smul_eq_mul]
  ring

/-- The complex amplitude `w = a e^{iφ}` of a U(1) oscillator (the nursery organism's state variable). -/
noncomputable def phasor (o : Oscillator) : ℂ := (o.amp : ℂ) * ⟨o.phase.cos, o.phase.sin⟩

theorem phasor_lift (x : ℝ) (a : NNReal) :
    phasor ⟨(x : Real.Angle), a⟩ = (a : ℂ) * Complex.exp (x * Complex.I) := by
  unfold phasor
  congr 1
  apply Complex.ext
  · rw [Complex.exp_ofReal_mul_I_re, Real.Angle.cos_coe]
  · rw [Complex.exp_ofReal_mul_I_im, Real.Angle.sin_coe]

/-- **THE ORGANISM'S COUPLING DRIFT IN THE SU(2) SPINE.** On the abelian sector the SU(2) drive is
`diag(Σ_j K_ij w_j, conj(Σ_j K_ij w_j))` with `w_j = a_j e^{iφ_j}`: its `(0,0)` entry is exactly the organism's
pairwise drift `(w @ C.T)_i` for a real symmetric nonnegative `C = K` (`fast_drift`, the `w @ C.T` term). -/
theorem su2Drive_embedState (K : Coupling (Fin n)) (s : State n) (i : Fin n) :
    su2Drive K (embedState s) i
      = !![∑ j, (Kr K i j : ℂ) * phasor (s j), 0; 0, starRingEnd ℂ (∑ j, (Kr K i j : ℂ) * phasor (s j))] := by
  ext p r
  fin_cases p <;> fin_cases r <;>
    simp [su2Drive, embedState, embedOsc, SU2Oscillator.U, u1Frame, u1Quat, phasor, Matrix.sum_apply,
      Quaternion.toMatrixℂ_apply, Quaternion.toMatrixℂFun, Complex.ext_iff, Complex.re_sum, Complex.im_sum,
      map_sum, Kr, mul_assoc]

/-! ## Pure-gauge connections -/

/-- A gauge transformation by site frames `g_i ∈ SU(2)`: `U_i ↦ g_iᴴ U_i`. -/
def gaugeTransform (g : Fin n → SU2) (s : SU2State n) : SU2State n :=
  fun i => ⟨star (g i) * (s i).frame, (s i).amp⟩

/-- The bond identity behind pure-gauge rooting: `(aU)ᴴ (G Hᴴ) (bV) = (a GᴴU)ᴴ · 1 · (b HᴴV)`. -/
theorem bond_pureGauge (a b : ℝ) (U V G H : Matrix (Fin 2) (Fin 2) ℂ) :
    (a • U)ᴴ * (G * Hᴴ) * (b • V) = (a • (Gᴴ * U))ᴴ * 1 * (b • (Hᴴ * V)) := by
  rw [Matrix.conjTranspose_smul, Matrix.conjTranspose_smul, Matrix.conjTranspose_mul,
    Matrix.conjTranspose_conjTranspose, star_trivial, Matrix.mul_one]
  simp only [Matrix.smul_mul, Matrix.mul_smul, Matrix.mul_assoc]

theorem gaugeTransform_U (g : Fin n → SU2) (s : SU2State n) (i : Fin n) :
    (gaugeTransform g s i).U = ((g i : Matrix (Fin 2) (Fin 2) ℂ))ᴴ * (s i).U := by
  show ((star (g i) * (s i).frame : SU2) : Matrix (Fin 2) (Fin 2) ℂ) = _
  rw [Submonoid.coe_mul, Matrix.specialUnitaryGroup.coe_star, Matrix.star_eq_conjTranspose]
  rfl

/-- **ROOTING `motherEnergy` ON PURE-GAUGE CONNECTIONS.** For a connection `R_ij = g_i g_jᴴ` (`g_i ∈ SU(2)`), the
mother energy IS the SU(2) spine energy of the gauge-transformed state `U_i ↦ g_iᴴ U_i`. -/
theorem motherEnergy_pureGauge_eq_su2Energy (K : Coupling (Fin n)) (g : Fin n → SU2) (s : SU2State n) :
    motherEnergy (Kr K) (fun i j => (g i : Matrix (Fin 2) (Fin 2) ℂ) * ((g j : Matrix (Fin 2) (Fin 2) ℂ))ᴴ)
        (fun i => ((s i).amp : ℝ) • (s i).U)
      = su2Energy K (gaugeTransform g s) := by
  have hamp : ∀ i, (gaugeTransform g s i).amp = (s i).amp := fun _ => rfl
  rw [su2Energy_eq_motherEnergy]
  unfold motherEnergy
  rw [neg_inj]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  beta_reduce
  rw [gaugeTransform_U, gaugeTransform_U, hamp i, hamp j, bond_pureGauge]

/-! ## The directed (canon) SU(2) flow -/

/-- **A_φ^SU(2) as the canon writes it** (`K` not necessarily symmetric; no intrinsic frequency or drive):
`U̇_k = Σ_j (K_kj a_k a_j / 2) · (U_j − U_k U_jᴴ U_k)`. -/
noncomputable def su2CanonFlow (K : Coupling (Fin n)) (s : SU2State n) (k : Fin n) : Matrix (Fin 2) (Fin 2) ℂ :=
  ∑ j, (Kr K k j * ((s k).amp : ℝ) * ((s j).amp : ℝ) / 2) • ((s j).U - (s k).U * ((s j).U)ᴴ * (s k).U)

/-- **UNIFICATION (directed flow).** On the abelian sector the canon SU(2) flow is canon A_φ (ω = d = 0) times the
circle tangent `U_k X₀`. -/
theorem su2CanonFlow_embedState (K : Coupling (Fin n)) (s : State n) (k : Fin n) :
    su2CanonFlow K (embedState s) k = canonPhaseFlow K 0 0 s k • ((embedState s k).U * u1Gen) := by
  have hterm : ∀ j, (embedState s j).U - (embedState s k).U * ((embedState s j).U)ᴴ * (embedState s k).U
      = (2 * Real.Angle.sin ((s j).phase - (s k).phase)) • ((embedState s k).U * u1Gen) := by
    intro j
    simp only [embedState, embedOsc, SU2Oscillator.U, u1Frame, u1Gen]
    rw [Quaternion.toMatrixℂ_conjTranspose, ← map_mul, ← map_mul, ← map_sub, u1Quat_lohe_term, map_smul,
      map_mul]
  unfold su2CanonFlow canonPhaseFlow
  simp_rw [hterm, smul_smul, ← Finset.sum_smul]
  congr 1
  simp only [Pi.zero_apply, zero_add, add_zero]
  refine Finset.sum_congr rfl fun j _ => ?_
  simp only [embedState, embedOsc]
  ring

/-- For symmetric `K` the canon SU(2) flow is half the gradient flow (the factor-2 convention of
`canonPhaseFlow_symm_eq_half_phaseDrift`, now on SU(2)). -/
theorem su2CanonFlow_symm_eq_half (K : Coupling (Fin n)) (hK : ∀ i j, K i j = K j i) (s : SU2State n)
    (k : Fin n) : su2CanonFlow K s k = (1 / 2 : ℝ) • su2Flow K s k := by
  unfold su2CanonFlow su2Flow Kr
  rw [Finset.smul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [smul_smul, hK j k]
  congr 1
  ring

/-- **ROOTING `generalizedDirectedLoheField`.** On a quaternion-realized state the canon SU(2) flow IS the
generalized directed Lohe field of `GeneralizedDirectedLoheField` with constant weights `K_ij a_i a_j` and identity
transport. -/
theorem su2CanonFlow_ofQuat_eq_directedLohe (K : Coupling (Fin n)) (q : Fin n → ℍ) (hq : ∀ i, ‖q i‖ = 1)
    (a : Fin n → NNReal) (k : Fin n) :
    su2CanonFlow K (ofQuat q hq a) k
      = Quaternion.toMatrixℂ (generalizedDirectedLoheField (fun _ i j => Kr K i j * (a i : ℝ) * (a j : ℝ))
          (fun _ _ => ContinuousLinearMap.id ℝ ℍ) q k) := by
  have hterm : ∀ j, (ofQuat q hq a j).U - (ofQuat q hq a k).U * ((ofQuat q hq a j).U)ᴴ * (ofQuat q hq a k).U
      = Quaternion.toMatrixℂ ((2:ℝ) • tangentProj (q k) (q j)) := by
    intro j
    simp only [ofQuat, SU2Oscillator.U]
    rw [Quaternion.toMatrixℂ_conjTranspose, ← map_mul, ← map_mul, ← map_sub,
      lohe_term_eq_two_tangentProj (hq k)]
  unfold su2CanonFlow generalizedDirectedLoheField directedMatrixCoupling
  simp_rw [hterm, ContinuousLinearMap.id_apply, tangentProj_sum_smul, map_sum, map_smul, smul_smul]
  refine Finset.sum_congr rfl fun j _ => ?_
  congr 1
  simp only [ofQuat]
  ring

/-! ## The discrete integrator stays on SU(2) -/

/-- **RETRACTION-EULER STAYS ON SU(2) (rooted consequence of `NormalizedResidualRetraction`).** For a
quaternion-realized state, every step size `h`, and the quaternion `F` whose image is the SU(2) spine flow at `k`,
the normalized step `normalize (q_k + h F)` is again an SU(2) frame. -/
theorem su2Flow_retractionStep_mem_SU2 (K : Coupling (Fin n)) (q : Fin n → ℍ) (hq : ∀ i, ‖q i‖ = 1)
    (a : Fin n → NNReal) (k : Fin n) (h : ℝ) {F : ℍ}
    (hF : Quaternion.toMatrixℂ F = su2Flow K (ofQuat q hq a) k) :
    Quaternion.toMatrixℂ (NormedSpace.normalize (q k + h • F)) ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ := by
  have hzz : inner ℝ (q k) (q k) = 1 := by rw [real_inner_self_eq_norm_sq, hq k]; norm_num
  have hFeq : F = (2:ℝ) • tangentProj (q k) (quatDrive (symAmpK K a) (fun _ _ => 1) q k) := by
    apply Quaternion.toMatrixℂ_injective
    rw [hF, su2Flow_ofQuat_eq_tangentProj]
  have htan : inner ℝ F (q k) = 0 := by
    rw [hFeq, real_inner_smul_left, tangentProj_tangent _ _ hzz, mul_zero]
  apply Quaternion.toMatrixℂ_mem_specialUnitaryGroup
  apply normSq_one_of_norm_one
  exact norm_sphereRetraction (q k) (h • F) (add_smul_ne_zero_of_unit_tangent (q k) F h hzz htan)

/-! ## A_bound on SU(2) -/

/-- **A_bound^SU(2).** The same finite-capacity predicate on the amplitudes. -/
def su2WithinCapacity (E : ℝ) (s : SU2State n) : Prop := ∑ i, ((s i).amp : ℝ) ^ 2 ≤ E

theorem su2WithinCapacity_embedState (E : ℝ) (s : State n) :
    su2WithinCapacity E (embedState s) ↔ withinCapacity E s := Iff.rfl

/-! ## The embedding is faithful -/

/-- The U(1) embedding is injective: the abelian sector is a faithful copy of the circle. -/
theorem u1Frame_injective : Function.Injective u1Frame := by
  intro θ θ' h
  induction θ using Real.Angle.induction_on with
  | h x =>
    induction θ' using Real.Angle.induction_on with
    | h y =>
      have hq : u1Quat (x : Real.Angle) = u1Quat (y : Real.Angle) :=
        Quaternion.toMatrixℂ_injective (congrArg Subtype.val h)
      have hc : Real.Angle.cos (x : Real.Angle) = Real.Angle.cos (y : Real.Angle) :=
        congrArg (fun q : ℍ => q.re) hq
      have hs : Real.Angle.sin (x : Real.Angle) = Real.Angle.sin (y : Real.Angle) :=
        congrArg (fun q : ℍ => q.imI) hq
      rw [Real.Angle.cos_coe, Real.Angle.cos_coe] at hc
      rw [Real.Angle.sin_coe, Real.Angle.sin_coe] at hs
      exact Real.Angle.cos_sin_inj hc hs

/-- The U(1) embedding of oscillators is injective. -/
theorem embedOsc_injective : Function.Injective embedOsc := by
  intro o o' h
  obtain ⟨p, a⟩ := o
  obtain ⟨p', a'⟩ := o'
  have hf : u1Frame p = u1Frame p' := congrArg SU2Oscillator.frame h
  have ha : a = a' := congrArg SU2Oscillator.amp h
  rw [u1Frame_injective hf, ha]

/-! ## Rooting on whole domains: polar decomposition and the two-oscillator pair -/

open Classical in
/-- The unit direction of a quaternion (`1` at `0`). -/
noncomputable def quatDir (p : ℍ) : ℍ := if p = 0 then 1 else (‖p‖⁻¹ : ℝ) • p

theorem norm_quatDir (p : ℍ) : ‖quatDir p‖ = 1 := by
  unfold quatDir
  split_ifs with h
  · exact norm_one
  · rw [norm_smul, Real.norm_eq_abs, abs_inv, abs_norm, inv_mul_cancel₀ (norm_ne_zero_iff.mpr h)]

theorem norm_smul_quatDir (p : ℍ) : ‖p‖ • quatDir p = p := by
  unfold quatDir
  split_ifs with h
  · simp [h]
  · rw [smul_smul, mul_inv_cancel₀ (norm_ne_zero_iff.mpr h), one_smul]

/-- The polar decomposition of a quaternion configuration as an SU(2) state: frames `p_i/‖p_i‖`, amplitudes
`‖p_i‖` (an amplitude-carrying SU(2) oscillator is a point of `ℍ`, as a U(1) one is a point of `ℂ`). -/
noncomputable def polarState (p : Fin n → ℍ) : SU2State n :=
  ofQuat (fun i => quatDir (p i)) (fun i => norm_quatDir (p i)) (fun i => ‖p i‖₊)

/-- **ROOTING `quatEnergy` ON THE WHOLE UNTWISTED SLICE.** For every quaternion configuration `p` (any norms), the
quaternion network energy at `r ≡ 1` is half the SU(2) spine energy of its polar decomposition. -/
theorem quatEnergy_untwisted_eq_half_su2Energy (K : Coupling (Fin n)) (p : Fin n → ℍ) :
    quatEnergy (Kr K) (fun _ _ => 1) p = su2Energy K (polarState p) / 2 := by
  rw [polarState, su2Energy_ofQuat]
  simp only [coe_nnnorm, norm_smul_quatDir]
  ring

/-- **ROOTING `networkLoheVelocity` FOR ANY `K ≥ 0` (directed).** On a quaternion-realized state the canon SU(2)
flow IS the network Lohe velocity at `r ≡ 1` with coupling `K_ij a_i a_j` (no symmetry needed). -/
theorem su2CanonFlow_ofQuat_eq_networkLoheVelocity (K : Coupling (Fin n)) (q : Fin n → ℍ)
    (hq : ∀ i, ‖q i‖ = 1) (a : Fin n → NNReal) (k : Fin n) :
    su2CanonFlow K (ofQuat q hq a) k
      = Quaternion.toMatrixℂ
          (networkLoheVelocity (fun i j => Kr K i j * (a i : ℝ) * (a j : ℝ)) (fun _ _ => 1) q k) := by
  have hzz : ⟪q k, q k⟫ = 1 := by rw [real_inner_self_eq_norm_sq, hq k]; norm_num
  rw [su2CanonFlow_ofQuat_eq_directedLohe, networkLoheVelocity, ← tangentProj_eq_mul_su2Proj hzz]
  unfold generalizedDirectedLoheField directedMatrixCoupling quatDrive
  simp only [ContinuousLinearMap.id_apply, one_mul]

/-- The two-oscillator pair realizing a single drive `g` at a unit frame: one bond `0 → 1` of strength `‖g‖`. -/
noncomputable def pairCoupling (g : ℍ) : Coupling (Fin 2) :=
  fun i j => if i = 0 ∧ j = 1 then ‖g‖₊ else 0

/-- The pair state: frame `z` at site 0, frame `g/‖g‖` at site 1, unit amplitudes. -/
noncomputable def pairState (z g : ℍ) (hz : ‖z‖ = 1) : SU2State 2 :=
  ofQuat ![z, quatDir g] (fun i => by fin_cases i; exacts [hz, norm_quatDir g]) (fun _ => 1)

/-- **ROOTING `tangentProj` ON ITS WHOLE QUATERNION DOMAIN.** For every unit `z` and every `g`, the canon SU(2)
spine flow at site 0 of the pair IS `toMatrixℂ (tangentProj z g)`. -/
theorem su2CanonFlow_pair (z g : ℍ) (hz : ‖z‖ = 1) :
    su2CanonFlow (pairCoupling g) (pairState z g hz) 0 = Quaternion.toMatrixℂ (tangentProj z g) := by
  rw [pairState, su2CanonFlow_ofQuat_eq_directedLohe]
  unfold generalizedDirectedLoheField directedMatrixCoupling
  congr 2
  rw [Fin.sum_univ_two]
  simp [pairCoupling, Kr, norm_smul_quatDir]

/-- **ROOTING `loheRHS` ON ITS WHOLE DOMAIN.** For every unit `z` and every drive `g`, `loheRHS z g` (BridgeLohe's
independently specified su(2) Lohe RHS) is minus the canon SU(2) spine flow at site 0 of the pair. -/
theorem loheRHS_eq_neg_su2CanonFlow_pair (z g : ℍ) (hz : ‖z‖ = 1) :
    Quaternion.toMatrixℂ (loheRHS z g) = - su2CanonFlow (pairCoupling g) (pairState z g hz) 0 := by
  have hzz : ⟪z, z⟫ = 1 := by rw [real_inner_self_eq_norm_sq, hz]; norm_num
  rw [su2CanonFlow_pair, loheRHS_eq_neg_tangentProj hzz, map_neg]

/-- **ROOTING `loheVelocity` AT `E = ℍ`.** The generic unit-sphere descent velocity of BridgeLohe, on the quaternions,
is minus the canon SU(2) spine flow at site 0 of the pair. (Over a generic inner-product space it is not rooted.) -/
theorem loheVelocity_eq_neg_su2CanonFlow_pair (z g : ℍ) (hz : ‖z‖ = 1) :
    Quaternion.toMatrixℂ (loheVelocity z g) = - su2CanonFlow (pairCoupling g) (pairState z g hz) 0 := by
  rw [su2CanonFlow_pair, loheVelocity, map_neg]

/-- **ROOTING `bondReLin`.** The SU(2) energy's bond is the mother primitive's single-bond functional at `R = 1`:
`su2Energy K s = −Σ K_ij a_i a_j · bondReLin 1 U_j U_i`. -/
theorem su2Energy_eq_sum_bondReLin (K : Coupling (Fin n)) (s : SU2State n) :
    su2Energy K s = - ∑ i, ∑ j, Kr K i j * ((s i).amp : ℝ) * ((s j).amp : ℝ) * bondReLin 1 (s j).U (s i).U := by
  unfold su2Energy
  congr 1
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rw [re_trace_mul_conjTranspose_comm]
  show _ = _ * (Matrix.trace (((s i).U)ᴴ * 1 * (s j).U)).re
  rw [Matrix.mul_one]

/-! ## The organism form of the abelian sector -/

theorem re_conj_phasor_mul (o o' : Oscillator) :
    (starRingEnd ℂ (phasor o) * phasor o').re
      = (o.amp : ℝ) * (o'.amp : ℝ) * Real.Angle.cos (o.phase - o'.phase) := by
  rw [angle_cos_sub]
  simp [phasor, Complex.mul_re, Complex.mul_im, Complex.conj_re, Complex.conj_im]
  ring

/-- Spine A_H in the organism's variables: `energy K s = −Σ_{ij} K_ij Re(conj(w_i) w_j)`, `w = a e^{iφ}`. -/
theorem energy_eq_neg_re_phasor (K : Coupling (Fin n)) (s : State n) :
    energy K s = - ∑ i, ∑ j, Kr K i j * (starRingEnd ℂ (phasor (s i)) * phasor (s j)).re := by
  unfold energy
  congr 1
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rw [re_conj_phasor_mul]
  ring

/-- **THE ORGANISM'S PAIRWISE ENERGY IN THE SU(2) SPINE.** On the abelian sector the SU(2) energy is
`−2 Re Σ_{ij} conj(w_i) K_ij w_j`. The organism's pairwise energy (v05 `energy`) is `−½ Re Σ conj(w_k) C_kj w_j`, so for a
real symmetric `C = K ≥ 0` this is four times it (factor 2 of `K_Lean = K_runtime/2`, times tr I₂). -/
theorem su2Energy_embedState_eq_phasor (K : Coupling (Fin n)) (s : State n) :
    su2Energy K (embedState s)
      = -2 * ∑ i, ∑ j, Kr K i j * (starRingEnd ℂ (phasor (s i)) * phasor (s j)).re := by
  rw [su2Energy_embedState, energy_eq_neg_re_phasor]
  ring

/-! ## Registered nodes -/

open Foundation.Meta in
def node_su2Energy_embedState : NodeMeta :=
  { decl := ``su2Energy_embedState, rung := 0, kind := .proven, root := .spine,
    title := "UNIFICATION (energy): on embedded U(1) states θ ↦ diag(e^{iθ}, e^{−iθ}), the SU(2) spine energy −Σ K_ij a_i a_j Re tr(U_i U_jᴴ) is exactly 2 · spine A_H (factor 2 = tr I₂)",
    paper := "SpineSU2.lean; Spine.lean (A_H)" }

open Foundation.Meta in
def node_su2Flow_embedState : NodeMeta :=
  { decl := ``su2Flow_embedState, rung := 0, kind := .proven, root := .spine,
    title := "UNIFICATION (flow): on embedded U(1) states the SU(2) Lohe flow is spine A_φ (phaseDrift) times the circle tangent U_k·diag(i, −i): factor 1 in angular velocity (energy ×2 cancelled by metric ×2)",
    paper := "SpineSU2.lean; Spine.lean (A_φ)" }

open Foundation.Meta in
def node_embedded_phase_trajectory_follows_su2Flow : NodeMeta :=
  { decl := ``embedded_phase_trajectory_follows_su2Flow, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: one time instant; derivative in the quaternion chart (no norm instance on Matrix at this pin)"],
    title := "THE U(1) SPINE IS A SECTOR OF THE SU(2) SPINE: an embedded phase trajectory obeying spine A_φ has velocity whose toMatrixℂ image is the SU(2) spine flow",
    paper := "SpineSU2.lean" }

open Foundation.Meta in
def node_embedOsc_injective : NodeMeta :=
  { decl := ``embedOsc_injective, rung := 0, kind := .proven, root := .spine,
    title := "The U(1) → SU(2) oscillator embedding (phase θ ↦ diag(e^{iθ}, e^{−iθ}), amplitude kept) is injective: the abelian sector is a faithful copy",
    paper := "SpineSU2.lean" }

open Foundation.Meta in
def node_su2CanonFlow_embedState : NodeMeta :=
  { decl := ``su2CanonFlow_embedState, rung := 0, kind := .proven, root := .spine,
    title := "UNIFICATION (directed flow): the canon SU(2) flow Σ_j (K_kj a_k a_j/2)(U_j − U_k U_jᴴ U_k), K not symmetric, restricts on the U(1) sector to canon A_φ (canonPhaseFlow K 0 0) times the circle tangent",
    paper := "SpineSU2.lean; Spine.canonPhaseFlow" }

open Foundation.Meta in
def node_su2CanonFlow_symm_eq_half : NodeMeta :=
  { decl := ``su2CanonFlow_symm_eq_half, rung := 0, kind := .proven, root := .spine,
    title := "For symmetric K the canon SU(2) flow is half the SU(2) gradient flow (the factor-2 convention K_Lean = K_runtime/2, on SU(2))",
    paper := "SpineSU2.lean; Spine.canonPhaseFlow_symm_eq_half_phaseDrift" }

open Foundation.Meta in
def node_su2Energy_eq_motherEnergy : NodeMeta :=
  { decl := ``su2Energy_eq_motherEnergy, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: d = 2, untwisted connection R ≡ 1, frames a_i U_i with U_i ∈ SU(2), K ≥ 0"],
    title := "ROOTING motherEnergy: the SU(2) spine energy IS MotherPrimitive.motherEnergy at R ≡ 1 on the amplitude-scaled SU(2) frames",
    paper := "SpineSU2.lean; MotherPrimitive.lean" }

open Foundation.Meta in
def node_motherEnergy_pureGauge_eq_su2Energy : NodeMeta :=
  { decl := ``motherEnergy_pureGauge_eq_su2Energy, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: pure-gauge connections R_ij = g_i g_jᴴ only (trivial holonomy); curved connections not covered"],
    title := "ROOTING motherEnergy ON PURE-GAUGE CONNECTIONS: at R_ij = g_i g_jᴴ (g_i ∈ SU(2)) the mother energy IS the SU(2) spine energy of the gauge-transformed state U_i ↦ g_iᴴ U_i",
    paper := "SpineSU2.lean; MotherPrimitive.lean; non-abelian analogue of GaugeRooting's exact twists" }

open Foundation.Meta in
def node_loheVelocity_eq_neg_su2CanonFlow_pair : NodeMeta :=
  { decl := ``loheVelocity_eq_neg_su2CanonFlow_pair, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: E = ℍ only; over a generic inner-product space loheVelocity is not rooted"],
    title := "ROOTING loheVelocity AT E = ℍ: for every unit z and every g, BridgeLohe's generic descent velocity loheVelocity z g IS minus the canon SU(2) spine flow at site 0 of the two-oscillator pair",
    paper := "SpineSU2.lean; BridgeLohe.loheVelocity" }

open Foundation.Meta in
def node_su2Energy_eq_sum_bondReLin : NodeMeta :=
  { decl := ``su2Energy_eq_sum_bondReLin, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: R = 1"],
    title := "ROOTING bondReLin: the SU(2) spine energy's bond is MotherPrimitive.bondReLin 1 U_j evaluated at U_i",
    paper := "SpineSU2.lean; MotherPrimitive.lean" }

open Foundation.Meta in
def node_su2Energy_ofQuat : NodeMeta :=
  { decl := ``su2Energy_ofQuat, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: untwisted connection r ≡ 1"],
    title := "ROOTING quatEnergy: on a quaternion-realized state the SU(2) spine energy is twice NetworkComposition.quatEnergy at r ≡ 1 on a_i q_i (through motherEnergy_toMatrixℂ)",
    paper := "SpineSU2.lean; NetworkComposition.lean" }

open Foundation.Meta in
def node_quatEnergy_untwisted_eq_half_su2Energy : NodeMeta :=
  { decl := ``quatEnergy_untwisted_eq_half_su2Energy, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: untwisted connection r ≡ 1; K ≥ 0"],
    title := "ROOTING quatEnergy ON THE WHOLE UNTWISTED SLICE: for every quaternion configuration p, quatEnergy K 1 p is half the SU(2) spine energy of its polar decomposition (frames p/‖p‖, amplitudes ‖p‖)",
    paper := "SpineSU2.lean; NetworkComposition.lean" }

open Foundation.Meta in
def node_su2Drive_eq_motherDrive : NodeMeta :=
  { decl := ``su2Drive_eq_motherDrive, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: untwisted connection R ≡ 1"],
    title := "ROOTING motherDrive: the SU(2) coupling field Σ_j K_ij a_j U_j IS NetworkComposition.motherDrive at R ≡ 1 on a_j U_j",
    paper := "SpineSU2.lean; NetworkComposition.lean" }

open Foundation.Meta in
def node_su2Drive_ofQuat : NodeMeta :=
  { decl := ``su2Drive_ofQuat, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: untwisted connection r ≡ 1"],
    title := "ROOTING quatDrive: on a quaternion-realized state the SU(2) coupling field IS toMatrixℂ of NetworkComposition.quatDrive at r ≡ 1",
    paper := "SpineSU2.lean; NetworkComposition.motherDrive_toMatrixℂ" }

open Foundation.Meta in
def node_su2Flow_ofQuat_eq_tangentProj : NodeMeta :=
  { decl := ``su2Flow_ofQuat_eq_tangentProj, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: untwisted connection r ≡ 1; coupling symAmpK = (K_ij + K_ji) a_i a_j / 2"],
    title := "ROOTING tangentProj: on a quaternion-realized state the SU(2) Lohe flow is twice the unit-sphere tangent projection of the network drive (U_j − U_k U_jᴴ U_k = 2 tangentProj via z ḡ z = 2⟪g,z⟫z − |z|²g)",
    paper := "SpineSU2.lean; MotherPrimitive.tangentProj" }

open Foundation.Meta in
def node_su2Flow_ofQuat_eq_networkLoheVelocity : NodeMeta :=
  { decl := ``su2Flow_ofQuat_eq_networkLoheVelocity, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: untwisted connection r ≡ 1; coupling symAmpK = (K_ij + K_ji) a_i a_j / 2"],
    title := "ROOTING networkLoheVelocity: on a quaternion-realized state the SU(2) spine flow IS toMatrixℂ(2 • NetworkComposition.networkLoheVelocity) at r ≡ 1",
    paper := "SpineSU2.lean; NetworkComposition.lean" }

open Foundation.Meta in
def node_su2Flow_ofQuat_eq_loheRHS : NodeMeta :=
  { decl := ``su2Flow_ofQuat_eq_loheRHS, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: untwisted connection r ≡ 1"],
    title := "ROOTING loheRHS (network drive): the SU(2) spine flow IS toMatrixℂ(−2 • BridgeLohe.loheRHS) at the network drive",
    paper := "SpineSU2.lean; BridgeLohe.lean" }

open Foundation.Meta in
def node_su2Flow_eq_frobTangentProj : NodeMeta :=
  { decl := ``su2Flow_eq_frobTangentProj, rung := 0, kind := .proven, root := .spine,
    title := "ROOTING frobTangentProj (matrix-only, every state): the SU(2) spine flow at U_k IS 2 • BridgeSU2.frobTangentProj U_k (Σ_j K'_kj U_j)",
    paper := "SpineSU2.lean; BridgeSU2.lean" }

open Foundation.Meta in
def node_su2CanonFlow_ofQuat_eq_directedLohe : NodeMeta :=
  { decl := ``su2CanonFlow_ofQuat_eq_directedLohe, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: constant weights K_ij a_i a_j (K ≥ 0) and identity transport on ℍ; attention weights and learned transports not covered"],
    title := "ROOTING generalizedDirectedLoheField: the canon (directed) SU(2) spine flow IS the generalized directed Lohe field with constant weights K_ij a_i a_j and identity transport",
    paper := "SpineSU2.lean; GeneralizedDirectedLoheField.lean" }

open Foundation.Meta in
def node_su2CanonFlow_ofQuat_eq_networkLoheVelocity : NodeMeta :=
  { decl := ``su2CanonFlow_ofQuat_eq_networkLoheVelocity, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: untwisted connection r ≡ 1; K ≥ 0"],
    title := "ROOTING networkLoheVelocity FOR ANY K ≥ 0 (directed): the canon SU(2) spine flow IS toMatrixℂ of networkLoheVelocity at r ≡ 1 with coupling K_ij a_i a_j",
    paper := "SpineSU2.lean; NetworkComposition.lean" }

open Foundation.Meta in
def node_su2CanonFlow_pair : NodeMeta :=
  { decl := ``su2CanonFlow_pair, rung := 0, kind := .proven, root := .spine,
    title := "ROOTING tangentProj ON ITS WHOLE QUATERNION DOMAIN: for every unit z and every g ∈ ℍ, toMatrixℂ(tangentProj z g) IS the canon SU(2) spine flow at site 0 of a two-oscillator pair (frames z, g/‖g‖; one bond of strength ‖g‖)",
    paper := "SpineSU2.lean; MotherPrimitive.tangentProj" }

open Foundation.Meta in
def node_loheRHS_eq_neg_su2CanonFlow_pair : NodeMeta :=
  { decl := ``loheRHS_eq_neg_su2CanonFlow_pair, rung := 0, kind := .proven, root := .spine,
    title := "ROOTING loheRHS ON ITS WHOLE DOMAIN: for every unit z and every drive g, BridgeLohe.loheRHS z g IS minus the canon SU(2) spine flow at site 0 of the two-oscillator pair",
    paper := "SpineSU2.lean; BridgeLohe.loheRHS" }

open Foundation.Meta in
def node_su2Drive_embedState : NodeMeta :=
  { decl := ``su2Drive_embedState, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: real symmetric C = K ≥ 0; the organism's complex Hermitian C is not expressed"],
    title := "ORGANISM LINK (drift): on the U(1) sector the SU(2) coupling field is diag(Σ_j K_ij w_j, conj Σ_j K_ij w_j), w = a e^{iφ}; its (0,0) entry is the organism's pairwise drift (w @ C.T)_i for C = K",
    paper := "SpineSU2.lean; experiments/lm_core/nursery_gate_v0/w1/organism_w1.py fast_drift" }

open Foundation.Meta in
def node_su2Energy_embedState_eq_phasor : NodeMeta :=
  { decl := ``su2Energy_embedState_eq_phasor, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: real symmetric C = K ≥ 0"],
    title := "ORGANISM LINK (energy): on the U(1) sector the SU(2) spine energy is −2 Re Σ conj(w_i) K_ij w_j = 4 × the organism's pairwise energy −½ Re Σ conj(w_k) C_kj w_j at C = K (factor 2 = K_Lean = K_runtime/2, times tr I₂)",
    paper := "SpineSU2.lean; organism_w1.py" }

open Foundation.Meta in
def node_su2Flow_eq_neg_constrainedGradient : NodeMeta :=
  { decl := ``su2Flow_eq_neg_constrainedGradient, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: untwisted connection; sitewise constrained gradient (one site varied, others held), quaternion chart"],
    title := "THE SU(2) SPINE FLOW IS THE RIEMANNIAN GRADIENT DESCENT OF A_H^SU(2): su2Flow = toMatrixℂ(−t), t the unique induced-metric constrained gradient of the sitewise energy (= half A_H^SU(2)); rooted consequence of network_composition_descent",
    paper := "SpineSU2.lean; NetworkComposition.network_composition_descent" }

open Foundation.Meta in
def node_su2Flow_mem_su2TangentAt : NodeMeta :=
  { decl := ``su2Flow_mem_su2TangentAt, rung := 0, kind := .proven, root := .rooted,
    title := "THE SU(2) SPINE FLOW IS TANGENT TO SU(2): at every state su2Flow K s k ∈ U_k · 𝔰𝔲(2) (skew-Hermitian, traceless); rooted consequence of networkLoheVelocity_tangent_certified",
    paper := "SpineSU2.lean; NetworkComposition.networkLoheVelocity_tangent_certified" }

open Foundation.Meta in
def node_su2Flow_retractionStep_mem_SU2 : NodeMeta :=
  { decl := ``su2Flow_retractionStep_mem_SU2, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: one discrete step; no accuracy or convergence claim"],
    title := "THE NORMALIZED EULER STEP OF THE SU(2) SPINE FLOW STAYS IN SU(2): normalize(q_k + h F), toMatrixℂ F = su2Flow, is an SU(2) frame for every step size h; rooted consequence of tangentProj_tangent + NormalizedResidualRetraction",
    paper := "SpineSU2.lean; NormalizedResidualRetraction.lean" }

end Foundation.Rung0.SpineSU2
