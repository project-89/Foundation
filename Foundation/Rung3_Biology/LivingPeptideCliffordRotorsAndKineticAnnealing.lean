/-
  Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean
  (Module 99 — Rung 3.0: Exact SE(3)-Invariant Peptide-Plane `Cl^+(3,0) ≅ Spin(3)` Rotor
   Kinematics & Level-3 Amide Planarity Transfer, Coupled Living Polypeptide Lyapunov
   Descent & Variational Dominance Over Frozen Controls, Exact Kinetic-Trap Exponential
   Self-Annealing & Cooperative Helix/Sheet Ignition, SE(3)-Invariant Kabsch-RMSD /
   TM-Score / Block-Centroid Laws, and Strictly Irreducible `LivingProteinFoldingPackage`
   Substrate Bridge)

  Strictly aligned with:
    - Module 76: Foundation/Rung2_Matter_3D/UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds.lean
    - Module 92: Foundation/Rung2_Matter_3D/AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff.lean
    - Module 96: Foundation/Rung2_Matter_3D/LivingCovalentBondingAndReactionPathwayGeometry.lean
    - Upstream:  Foundation/Upstream/QuaternionSU2.lean, Foundation/Rung0_Substrate/Bessel.lean
    - Companion Benchmark: experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py

  Five load-bearing theorem parts (0 sorry, strictly [propext, Classical.choice, Quot.sound],
  0 native_decide, 0 set_option, 0 custom axioms, 0 warnings):
    Part 1 (`.mathematics`): Exact `Cl^+(3,0) ≅ Spin(3)` Quaternion Adjoint Action on `ℝ³`,
            SE(3) Invariance of Polypeptide Inter-Residue Distances, Relative Peptide-Plane
            Rotors, Directional H-Bond Dipoles & Radial Alignments, plus Level-3 -> Level-4
            Formamide Amide `ω`-Planarity Confinement.
    Part 2 (`.mathematics`): Exact Modified-Bessel Log-Partition Bounds
            `0 < log I₀(K) < K² / 4` (`K > 0`), Constructive `HasDerivAt` Coupled
            Conformational + Living `CliffordCLR` Lyapunov Descent (`dF/dt ≤ 0`), and Exact
            Variational Lower-Envelope Dominance of Living Equilibrium Over Any Frozen `K₀ ≥ 0`.
    Part 3 (`.mathematics`): Exact Kinetic-Trap Escape & Contact Self-Annealing Law
            (Permanent Frozen Pinning `Λ c_trap log I₀(K₀) > 0` vs. Living Double-Exponential
            Barrier Collapse `≤ (Λ c_trap / 4) K₀² exp(-2 γ_trap T) → 0`) and Exact
            Cooperative Secondary-Structure (`α`-Helix / `β`-Sheet) Ignition Amplification.
    Part 4 (`.mathematics`): Exact `SE(3)`-Invariant `Cα`-RMSD & Zhang–Skolnick `TM-score`
            Metric Guarantees (`0 < TM ≤ 1`, `TM = 1 ↔` exact rigid congruence) plus Exact
            Level-3 -> Level-4 `b`-Residue Block Centroid Conservation.
    Part 5 (`.rooted`, `rung := 3`, `eft_interface_bridged`): Strictly Irreducible
            `LivingProteinFoldingPackage` Substrate Bridge (`4` data / `6` proof fields)
            chaining Rung 0 -> Rung 2.5 -> Rung 3.0 with Non-Vacuous Canonical Witness.
-/

import Foundation.Rung2_Matter_3D.LivingCovalentBondingAndReactionPathwayGeometry
import Foundation.Rung0_Substrate.SettledLattice
import Foundation.Upstream.QuaternionSU2

namespace Foundation.Rung3.LivingPeptideCliffordRotorsAndKineticAnnealing

open scoped BigOperators Quaternion
open Real Finset Set Filter Topology
open Foundation.Meta
open Foundation.Bessel (I0 I1 R0 I0_pos I1_pos hasDerivAt_log_I0)
open Foundation.Rung0.SettledLattice (R0_lt_half)
open Foundation.Rung0.CliffordMotherPrimitive (R_U1 R_U1_eq_R0)
open Foundation.Rung2 (sqNorm3 sqDist3 sqNorm3_nonneg sqDist3_nonneg)
open Foundation.Rung2.UnifiedPhysicsInterface (SubstrateSpec)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedCliffordCLR_U1 alignedCliffordCLR_SU2 alignedCliffordCLR_U1_existsUnique_iff
   alignedCliffordCLR_neg_of_le_four R_U1_div_id_strictAntiOn)
open Foundation.Rung2.AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff
  (subcriticalDecayRate)
open Foundation.Rung2.LivingHotSoupDerrickVirialAndSolitonEmergence
  (LivingSolitonEmergencePackage K_vac B_bag)
open Foundation.Rung2.LivingMultiNucleonPlatonicSkyrmionsAndBindingClosure
  (LivingMultiNucleonPackage)
open Foundation.Rung2.LivingStiefelManifoldPeriodicTableAndCouplingAtlas
  (LivingAtomicStiefelPackage derivedNuclearDeltaH module92_interval_closed_vs_open_clr_dichotomy)
open Foundation.Rung2.LivingCovalentBondingAndReactionPathwayGeometry
  (LivingCovalentPackage twoCenterCoherence alignedCliffordCLR_U1_global_attraction
   canonical_living_covalent_bonding_substrate_bridge canonical_living_covalent_instantiation)

noncomputable section

/-! ##########################################################################################
    PART 1 — EXACT `SE(3)`-INVARIANT PEPTIDE-PLANE `Cl^+(3,0) ≅ Spin(3)` ROTOR KINEMATICS
             & LEVEL-3 -> LEVEL-4 FORMAMIDE AMIDE PLANARITY TRANSFER
    ########################################################################################## -/

section PeptideCliffordRotors

/-- Standard Euclidean inner product on `ℝ³ = Fin 3 → ℝ`. -/
def dot3 (u v : Fin 3 → ℝ) : ℝ :=
  u 0 * v 0 + u 1 * v 1 + u 2 * v 2

/-- Pure-imaginary embedding `ℝ³ ↪ ℍ ≅ Cl^+(3,0)` identifying spatial vectors with bivector/imag
quaternions `v ↦ v₀ i + v₁ j + v₂ k`. -/
def quatEmbed3 (v : Fin 3 → ℝ) : ℍ :=
  ⟨0, v 0, v 1, v 2⟩

/-- Projection of the imaginary (vector) part of a quaternion onto `ℝ³ = Fin 3 → ℝ`. -/
def quatVec3 (q : ℍ) : Fin 3 → ℝ :=
  ![q.imI, q.imJ, q.imK]

/-- Exact `Cl^+(3,0) ≅ Spin(3)` sandwich (adjoint) action of a rotor `q ∈ ℍ` on `v ∈ ℝ³`:
`R_q(v) = vec(q · embed(v) · q*)`. For unit rotors `normSq q = 1`, this is an exact `SO(3)`
rotation with spin double-cover `R_{-q} = R_q`. -/
def quatAct3 (q : ℍ) (v : Fin 3 → ℝ) : Fin 3 → ℝ :=
  quatVec3 (q * quatEmbed3 v * star q)

private lemma sqNorm3_expand (v : Fin 3 → ℝ) :
    sqNorm3 v = v 0 ^ 2 + v 1 ^ 2 + v 2 ^ 2 := by
  unfold sqNorm3
  simp [Fin.sum_univ_three]

private lemma sqDist3_expand (u v : Fin 3 → ℝ) :
    sqDist3 u v = (u 0 - v 0) ^ 2 + (u 1 - v 1) ^ 2 + (u 2 - v 2) ^ 2 := by
  unfold sqDist3 sqNorm3
  simp [Fin.sum_univ_three]

private lemma quatAct3_zero_apply (q : ℍ) (v : Fin 3 → ℝ) :
    quatAct3 q v 0 =
      (q.re ^ 2 + q.imI ^ 2 - q.imJ ^ 2 - q.imK ^ 2) * v 0 +
      2 * (q.imI * q.imJ - q.re * q.imK) * v 1 +
      2 * (q.imI * q.imK + q.re * q.imJ) * v 2 := by
  simp [quatAct3, quatVec3, quatEmbed3]
  ring

private lemma quatAct3_one_apply (q : ℍ) (v : Fin 3 → ℝ) :
    quatAct3 q v 1 =
      2 * (q.imI * q.imJ + q.re * q.imK) * v 0 +
      (q.re ^ 2 - q.imI ^ 2 + q.imJ ^ 2 - q.imK ^ 2) * v 1 +
      2 * (q.imJ * q.imK - q.re * q.imI) * v 2 := by
  simp [quatAct3, quatVec3, quatEmbed3]
  ring

private lemma quatAct3_two_apply (q : ℍ) (v : Fin 3 → ℝ) :
    quatAct3 q v 2 =
      2 * (q.imI * q.imK - q.re * q.imJ) * v 0 +
      2 * (q.imJ * q.imK + q.re * q.imI) * v 1 +
      (q.re ^ 2 - q.imI ^ 2 - q.imJ ^ 2 + q.imK ^ 2) * v 2 := by
  simp [quatAct3, quatVec3, quatEmbed3]
  ring

/-- **Exact Inner-Product Scaling & Preservation under `Spin(3)` Rotors:**
`⟨R_q u, R_q v⟩ = (normSq q)² ⟨u, v⟩`; in particular unit rotors preserve all 3D angles & lengths. -/
theorem quatAct3_dot (q : ℍ) (u v : Fin 3 → ℝ) :
    dot3 (quatAct3 q u) (quatAct3 q v) = (Quaternion.normSq q) ^ 2 * dot3 u v := by
  unfold dot3
  rw [quatAct3_zero_apply, quatAct3_one_apply, quatAct3_two_apply,
      quatAct3_zero_apply, quatAct3_one_apply, quatAct3_two_apply,
      Quaternion.normSq_def']
  ring

/-- **Exact Euclidean Norm Scaling under `Spin(3)` Rotors:**
`‖R_q v‖² = (normSq q)² ‖v‖²`. -/
theorem quatAct3_sqNorm3 (q : ℍ) (v : Fin 3 → ℝ) :
    sqNorm3 (quatAct3 q v) = (Quaternion.normSq q) ^ 2 * sqNorm3 v := by
  have h := quatAct3_dot q v v
  have h1 : dot3 (quatAct3 q v) (quatAct3 q v) = sqNorm3 (quatAct3 q v) := by
    rw [sqNorm3_expand, dot3]; ring
  have h2 : dot3 v v = sqNorm3 v := by
    rw [sqNorm3_expand, dot3]; ring
  rw [← h1, ← h2]
  exact h

/-- Identity rotor acts trivially on `ℝ³`. -/
theorem quatAct3_one (v : Fin 3 → ℝ) : quatAct3 (1 : ℍ) v = v := by
  funext i
  match i with
  | 0 => rw [quatAct3_zero_apply]; simp
  | 1 => rw [quatAct3_one_apply]; simp
  | 2 => rw [quatAct3_two_apply]; simp

/-- Spin double-cover identity: `q` and `-q` induce the exact same `SO(3)` rotation on `ℝ³`. -/
theorem quatAct3_neg (q : ℍ) (v : Fin 3 → ℝ) : quatAct3 (-q) v = quatAct3 q v := by
  funext i
  match i with
  | 0 => rw [quatAct3_zero_apply, quatAct3_zero_apply]; simp
  | 1 => rw [quatAct3_one_apply, quatAct3_one_apply]; simp
  | 2 => rw [quatAct3_two_apply, quatAct3_two_apply]; simp

/-- Exact left group action law `R_{p * q}(v) = R_p(R_q(v))` for all `p, q ∈ ℍ`, `v ∈ ℝ³`. -/
theorem quatAct3_mul (p q : ℍ) (v : Fin 3 → ℝ) :
    quatAct3 (p * q) v = quatAct3 p (quatAct3 q v) := by
  funext i
  match i with
  | 0 =>
    rw [quatAct3_zero_apply, quatAct3_zero_apply, quatAct3_zero_apply, quatAct3_one_apply,
      quatAct3_two_apply]
    simp only [Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]
    ring
  | 1 =>
    rw [quatAct3_one_apply, quatAct3_one_apply, quatAct3_zero_apply, quatAct3_one_apply,
      quatAct3_two_apply]
    simp only [Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]
    ring
  | 2 =>
    rw [quatAct3_two_apply, quatAct3_two_apply, quatAct3_zero_apply, quatAct3_one_apply,
      quatAct3_two_apply]
    simp only [Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]
    ring

/-- Linearity of `quatAct3 q` on vector differences. -/
theorem quatAct3_sub (q : ℍ) (u v : Fin 3 → ℝ) :
    quatAct3 q (fun k => u k - v k) = fun k => quatAct3 q u k - quatAct3 q v k := by
  funext i
  match i with
  | 0 => rw [quatAct3_zero_apply, quatAct3_zero_apply, quatAct3_zero_apply]; ring
  | 1 => rw [quatAct3_one_apply, quatAct3_one_apply, quatAct3_one_apply]; ring
  | 2 => rw [quatAct3_two_apply, quatAct3_two_apply, quatAct3_two_apply]; ring

/-- Left `Spin(3)` invariance of relative peptide-plane rotors: for any unit `g` (`normSq g = 1`),
`(g qᵢ)* (g qⱼ) = qᵢ* qⱼ`. -/
theorem quatRelRotor_left_inv {g : ℍ} (hg : Quaternion.normSq g = 1) (qᵢ qⱼ : ℍ) :
    star (g * qᵢ) * (g * qⱼ) = star qᵢ * qⱼ := by
  have hgs : star g * g = 1 := by
    ext
    · simp
      rw [Quaternion.normSq_def'] at hg
      linarith
    · simp; ring
    · simp; ring
    · simp; ring
  calc star (g * qᵢ) * (g * qⱼ)
      = (star qᵢ * star g) * (g * qⱼ) := by rw [star_mul]
    _ = star qᵢ * (star g * g) * qⱼ := by simp only [mul_assoc]
    _ = star qᵢ * 1 * qⱼ := by rw [hgs]
    _ = star qᵢ * qⱼ := by rw [mul_one]

/-- Level-3 -> Level-4 Formamide/peptide-bond `ω`-torsion planarity potential around the trans
peptide minimum `ω = π`: `V_ω(ω) = (V₀ / 2) * (1 + cos ω)` (calibrated from Rung 2.5 Formamide
rotational barrier `V₀ > 0`). -/
def amideOmegaPotential (V₀ ω : ℝ) : ℝ :=
  (V₀ / 2) * (1 + Real.cos ω)

/-- Exact trans peptide planarity law: `V_ω(π + δ) = V₀ · sin²(δ / 2) ≥ 0`, attaining `0` at
`ω = π`, and confining out-of-plane twist by `|sin(δ / 2)| ≤ √(E / V₀)` for any energy `≤ E`. -/
theorem amide_omega_planarity_bound {V₀ : ℝ} (hV₀ : 0 < V₀) :
    amideOmegaPotential V₀ π = 0 ∧
    (∀ ω : ℝ, 0 ≤ amideOmegaPotential V₀ ω) ∧
    (∀ δ : ℝ, amideOmegaPotential V₀ (π + δ) = V₀ * Real.sin (δ / 2) ^ 2) ∧
    (∀ δ E : ℝ, amideOmegaPotential V₀ (π + δ) ≤ E →
      |Real.sin (δ / 2)| ≤ Real.sqrt (E / V₀)) := by
  have hpi : amideOmegaPotential V₀ π = 0 := by
    unfold amideOmegaPotential
    rw [Real.cos_pi]; ring
  have hnn : ∀ ω : ℝ, 0 ≤ amideOmegaPotential V₀ ω := by
    intro ω
    unfold amideOmegaPotential
    have h1 : 0 ≤ 1 + Real.cos ω := by linarith [Real.neg_one_le_cos ω]
    have h2 : 0 ≤ V₀ / 2 := by linarith
    exact mul_nonneg h2 h1
  have hsin : ∀ δ : ℝ, amideOmegaPotential V₀ (π + δ) = V₀ * Real.sin (δ / 2) ^ 2 := by
    intro δ
    unfold amideOmegaPotential
    have hcpi : Real.cos (π + δ) = -Real.cos δ := by
      rw [Real.cos_add, Real.cos_pi, Real.sin_pi]; ring
    rw [hcpi]
    have hcos : Real.cos δ = 1 - 2 * Real.sin (δ / 2) ^ 2 := by
      have h2 := Real.cos_two_mul' (δ / 2)
      have hss := Real.sin_sq_add_cos_sq (δ / 2)
      have harg : 2 * (δ / 2) = δ := by ring
      rw [harg] at h2
      linarith
    rw [hcos]; ring
  have hconf : ∀ δ E : ℝ, amideOmegaPotential V₀ (π + δ) ≤ E →
      |Real.sin (δ / 2)| ≤ Real.sqrt (E / V₀) := by
    intro δ E hle
    rw [hsin δ] at hle
    have hsq : Real.sin (δ / 2) ^ 2 ≤ E / V₀ := by
      rw [le_div_iff₀ hV₀]; linarith
    have h1 := Real.sqrt_le_sqrt hsq
    rwa [Real.sqrt_sq_eq_abs] at h1
  exact ⟨hpi, hnn, hsin, hconf⟩

/-- **PART 1 HEADLINE THEOREM — Exact `SE(3)`-Invariant Peptide-Plane `Cl^+(3,0) ≅ Spin(3)`
Kinematics & Level-3 -> Level-4 Amide Planarity Transfer:**
Under any global rigid motion `(g, t) ∈ Spin(3) × ℝ³` (`normSq g = 1`), transforming a polypeptide
chain `(Rᵢ, qᵢ) ↦ (R_g(Rᵢ) + t, g · qᵢ)` leaves identically invariant:
1. every inter-residue squared distance `sqDist3`,
2. every relative peptide-plane rotor `qᵢ* qⱼ`,
3. every directional backbone H-bond dipole alignment `⟨R_{qᵢ} d, R_{qⱼ} a⟩`,
4. every donor-to-acceptor radial alignment `⟨R_{qᵢ} d, Rⱼ - Rᵢ⟩`,
and enforces the exact Level-3 Formamide `ω`-planarity confinement `|sin(δ/2)| ≤ √(E / V₀)`. -/
theorem peptide_chain_SE3_invariance_and_amide_planarity
    {N : ℕ} (R : Fin N → Fin 3 → ℝ) (q : Fin N → ℍ)
    (d_loc a_loc : Fin N → Fin 3 → ℝ)
    {g : ℍ} (hg : Quaternion.normSq g = 1) (t : Fin 3 → ℝ)
    {V₀ : ℝ} (hV₀ : 0 < V₀) :
    let R' : Fin N → Fin 3 → ℝ := fun i k => quatAct3 g (R i) k + t k
    let q' : Fin N → ℍ := fun i => g * q i
    (∀ i j : Fin N, sqDist3 (R' i) (R' j) = sqDist3 (R i) (R j)) ∧
    (∀ i j : Fin N, star (q' i) * q' j = star (q i) * q j) ∧
    (∀ i j : Fin N,
      dot3 (quatAct3 (q' i) (d_loc i)) (quatAct3 (q' j) (a_loc j)) =
      dot3 (quatAct3 (q i) (d_loc i)) (quatAct3 (q j) (a_loc j))) ∧
    (∀ i j : Fin N,
      dot3 (quatAct3 (q' i) (d_loc i)) (fun k => R' j k - R' i k) =
      dot3 (quatAct3 (q i) (d_loc i)) (fun k => R j k - R i k)) ∧
    (amideOmegaPotential V₀ π = 0 ∧
      ∀ δ E : ℝ, amideOmegaPotential V₀ (π + δ) ≤ E →
        |Real.sin (δ / 2)| ≤ Real.sqrt (E / V₀)) := by
  intro R' q'
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro i j
    have hdiff : (fun k => R' i k - R' j k) = quatAct3 g (fun k => R i k - R j k) := by
      rw [quatAct3_sub]
      ext k
      dsimp [R']
      ring
    have hsq : sqDist3 (R' i) (R' j) = sqNorm3 (fun k => R' i k - R' j k) := by
      rw [sqDist3_expand, sqNorm3_expand]
    have hsq0 : sqDist3 (R i) (R j) = sqNorm3 (fun k => R i k - R j k) := by
      rw [sqDist3_expand, sqNorm3_expand]
    rw [hsq, hsq0, hdiff, quatAct3_sqNorm3, hg]; ring
  · intro i j
    exact quatRelRotor_left_inv hg (q i) (q j)
  · intro i j
    dsimp [q']
    rw [quatAct3_mul, quatAct3_mul, quatAct3_dot, hg]; ring
  · intro i j
    dsimp [q', R']
    have hdiff : (fun k => (quatAct3 g (R j) k + t k) - (quatAct3 g (R i) k + t k)) =
        quatAct3 g (fun k => R j k - R i k) := by
      rw [quatAct3_sub]
      ext k; ring
    rw [hdiff, quatAct3_mul, quatAct3_dot, hg]; ring
  · have ham := amide_omega_planarity_bound hV₀
    exact ⟨ham.1, ham.2.2.2⟩

end PeptideCliffordRotors

/-! ##########################################################################################
    PART 2 — MODIFIED-BESSEL LOG-PARTITION BOUNDS, COUPLED CONFORMATIONAL + LIVING
             `CliffordCLR` LYAPUNOV DESCENT & VARIATIONAL DOMINANCE OVER FROZEN CONTROLS
    ########################################################################################## -/

section LivingPolypeptideLyapunov

/-- Exact zero value `I₀(0) = 1`. -/
theorem I0_zero : I0 0 = 1 := by
  unfold I0
  simp only [zero_mul, Real.exp_zero, intervalIntegral.integral_const, sub_zero, smul_eq_mul,
    mul_one]
  field_simp [Real.pi_ne_zero]

/-- Exact zero value `log I₀(0) = 0`. -/
theorem log_I0_zero : Real.log (I0 0) = 0 := by
  rw [I0_zero, Real.log_one]

/-- **Strict Positivity of `log I₀(K)` for `K > 0`:** proved constructively from
`d/dK log I₀(K) = R₀(K) > 0` on `(0, ∞)` and `log I₀(0) = 0`. -/
theorem log_I0_pos {K : ℝ} (hK : 0 < K) : 0 < Real.log (I0 K) := by
  have hmono : StrictMonoOn (fun k => Real.log (I0 k)) (Set.Ici (0 : ℝ)) := by
    apply strictMonoOn_of_deriv_pos (convex_Ici 0)
    · exact (fun k _ => (hasDerivAt_log_I0 k).continuousAt.continuousWithinAt)
    · intro k hk
      rw [interior_Ici] at hk
      rw [(hasDerivAt_log_I0 k).deriv]
      exact div_pos (I1_pos k hk) (I0_pos k)
  rw [← log_I0_zero]
  exact hmono Set.self_mem_Ici hK.le hK

/-- Nonnegativity `0 ≤ log I₀(K)` for all `K ≥ 0`. -/
theorem log_I0_nonneg {K : ℝ} (hK : 0 ≤ K) : 0 ≤ Real.log (I0 K) := by
  rcases hK.eq_or_lt with rfl | hp
  · rw [log_I0_zero]
  · exact (log_I0_pos hp).le

/-- **Exact Quadratic Upper Bound `log I₀(K) < K² / 4` for all `K > 0`:**
proved constructively from `R₀(K) < K / 2` (`R0_lt_half`) via strict monotonicity of
`g(k) = k² / 4 - log I₀(k)` on `[0, ∞)` with `g(0) = 0`. -/
theorem log_I0_lt_sq_div_four {K : ℝ} (hK : 0 < K) : Real.log (I0 K) < K ^ 2 / 4 := by
  let g : ℝ → ℝ := fun k => k ^ 2 / 4 - Real.log (I0 k)
  have hderiv : ∀ k : ℝ, HasDerivAt g (k / 2 - R0 k) k := by
    intro k
    have hp : HasDerivAt (fun x : ℝ => x ^ 2 / 4) (k / 2) k := by
      have h1 : HasDerivAt (fun x : ℝ => x ^ 2) (2 * k) k := by simpa using hasDerivAt_pow 2 k
      convert h1.div_const 4 using 1; ring
    exact hp.sub (hasDerivAt_log_I0 k)
  have hmono : StrictMonoOn g (Set.Ici (0 : ℝ)) := by
    apply strictMonoOn_of_deriv_pos (convex_Ici 0)
    · exact fun k _ => (hderiv k).continuousAt.continuousWithinAt
    · intro k hk
      rw [interior_Ici] at hk
      rw [(hderiv k).deriv]
      linarith [R0_lt_half hk]
  have hg0 : g 0 = 0 := by simp [g, log_I0_zero]
  have hlt : g 0 < g K := hmono Set.self_mem_Ici hK.le hK
  rw [hg0] at hlt
  dsimp [g] at hlt
  linarith

/-- Non-strict quadratic ceiling `log I₀(K) ≤ K² / 4` for all `K ≥ 0`. -/
theorem log_I0_le_sq_div_four {K : ℝ} (hK : 0 ≤ K) : Real.log (I0 K) ≤ K ^ 2 / 4 := by
  rcases hK.eq_or_lt with rfl | hp
  · rw [log_I0_zero]; norm_num
  · exact (log_I0_lt_sq_div_four hp).le

/-- Per-contact `U(1)` living `CliffordCLR` free-energy kernel:
`V_e(K; r, c) = K² / r - c · log I₀(K)`. -/
def edgeClrPotential (r c K : ℝ) : ℝ :=
  K ^ 2 / r - c * Real.log (I0 K)

/-- Exact zero value `edgeClrPotential r c 0 = 0`. -/
theorem edgeClrPotential_zero (r c : ℝ) : edgeClrPotential r c 0 = 0 := by
  simp [edgeClrPotential, log_I0_zero]

/-- Exact derivative of `edgeClrPotential` w.r.t. `K`:
`∂/∂K (K²/r - c log I₀(K)) = 2K/r - c R_{U(1)}(K) = -alignedCliffordCLR_U1 η r c K / η`. -/
theorem edgeClrPotential_hasDerivAt_K {η : ℝ} (hη : η ≠ 0) (r c K : ℝ) :
    HasDerivAt (edgeClrPotential r c) (-(alignedCliffordCLR_U1 η r c K) / η) K := by
  have h1 : HasDerivAt (fun k : ℝ => k ^ 2 / r) (2 * K / r) K := by
    simpa using (hasDerivAt_pow 2 K).div_const r
  have h2 : HasDerivAt (fun k : ℝ => c * Real.log (I0 k)) (c * R0 K) K :=
    (hasDerivAt_log_I0 K).const_mul c
  have hsub := h1.sub h2
  convert hsub using 1
  unfold alignedCliffordCLR_U1
  rw [R_U1_eq_R0]
  field_simp [hη]
  ring

/-- Coupled living polypeptide free energy over conformational coordinates `x : Fin d → ℝ`
and living contact couplings `K : Fin m → ℝ` (H-bonds, hydrophobic contacts, Cys–Cys bridges):
`F(x, K) = U_geom(x) + ∑_e Λ_e [K_e² / r_e - c_e(x) · log I₀(K_e)]`. -/
def livingPolypeptideEnergy {d m : ℕ}
    (U_geom : (Fin d → ℝ) → ℝ) (Λ r : Fin m → ℝ)
    (c : Fin m → (Fin d → ℝ) → ℝ)
    (x : Fin d → ℝ) (K : Fin m → ℝ) : ℝ :=
  U_geom x + ∑ e : Fin m, Λ e * edgeClrPotential (r e) (c e x) (K e)

/-- **Exact Subcritical Uniqueness of `K = 0` Global Minimum (`c · r ≤ 4`):**
for `r > 0`, `c ≥ 0`, `c * r ≤ 4`, EVERY `K > 0` satisfies `0 = V_e(0) < V_e(K)`. -/
theorem edgeClrPotential_unique_min_subcrit {r c K : ℝ}
    (hr : 0 < r) (hc : 0 ≤ c) (hcr : c * r ≤ 4) (hK : 0 < K) :
    edgeClrPotential r c 0 < edgeClrPotential r c K := by
  rw [edgeClrPotential_zero]
  unfold edgeClrPotential
  have hlog : Real.log (I0 K) < K ^ 2 / 4 := log_I0_lt_sq_div_four hK
  have hK2 : 0 < K ^ 2 := sq_pos_of_pos hK
  rcases hc.eq_or_lt with rfl | hc_pos
  · simp only [zero_mul, sub_zero]
    exact div_pos hK2 hr
  · have h1 : c * Real.log (I0 K) < c * (K ^ 2 / 4) := mul_lt_mul_of_pos_left hlog hc_pos
    have h2 : c * (K ^ 2 / 4) ≤ K ^ 2 / r := by
      rw [le_div_iff₀ hr]
      nlinarith
    linarith

/-- **Exact Supercritical Global Minimality & Negative Stabilization Depth (`4 < c · r`):**
if `η > 0, r > 0, c > 0`, `K_* > 0` solves `alignedCliffordCLR_U1 η r c K_* = 0`, then:
1. for EVERY `K ≥ 0` with `K ≠ K_*`, strictly `edgeClrPotential r c K_* < edgeClrPotential r c K`,
2. in particular `edgeClrPotential r c K_* < 0` (strictly positive native stabilization depth!). -/
theorem edgeClrPotential_unique_min_supercrit {η r c Kstar : ℝ}
    (hη : 0 < η) (hr : 0 < r) (hc : 0 < c) (hKs : 0 < Kstar)
    (heq : alignedCliffordCLR_U1 η r c Kstar = 0) :
    (∀ K : ℝ, 0 ≤ K → K ≠ Kstar → edgeClrPotential r c Kstar < edgeClrPotential r c K) ∧
    edgeClrPotential r c Kstar < 0 := by
  have hratio : R_U1 Kstar / Kstar = 2 / (c * r) := by
    unfold alignedCliffordCLR_U1 at heq
    have h0 : c * R_U1 Kstar - 2 * Kstar / r = 0 := (mul_eq_zero.mp heq).resolve_left hη.ne'
    have h1 : c * R_U1 Kstar = 2 * Kstar / r := sub_eq_zero.mp h0
    field_simp [hKs.ne', hc.ne', hr.ne']
    have h2 : c * R_U1 Kstar * r = 2 * Kstar := by
      rw [h1]; field_simp [hr.ne']
    linarith
  have hderiv : ∀ k : ℝ, HasDerivAt (edgeClrPotential r c) (2 * k / r - c * R_U1 k) k := by
    intro k
    have h := edgeClrPotential_hasDerivAt_K hη.ne' r c k
    convert h using 1
    unfold alignedCliffordCLR_U1
    field_simp [hη.ne']
    ring
  have hanti : StrictAntiOn (edgeClrPotential r c) (Set.Icc 0 Kstar) := by
    apply strictAntiOn_of_deriv_neg (convex_Icc 0 Kstar)
    · exact fun k _ => (hderiv k).continuousAt.continuousWithinAt
    · intro k hk
      rw [interior_Icc] at hk
      rw [(hderiv k).deriv]
      have hk_pos : 0 < k := hk.1
      have hlt : R_U1 Kstar / Kstar < R_U1 k / k := R_U1_div_id_strictAntiOn hk_pos hKs hk.2
      rw [hratio] at hlt
      have hcr_pos : 0 < c * r := mul_pos hc hr
      rw [div_lt_div_iff₀ hcr_pos hk_pos] at hlt
      have h2k : 2 * k / r < c * R_U1 k := by
        rw [div_lt_iff₀ hr]; linarith
      linarith
  have hmono : StrictMonoOn (edgeClrPotential r c) (Set.Ici Kstar) := by
    apply strictMonoOn_of_deriv_pos (convex_Ici Kstar)
    · exact fun k _ => (hderiv k).continuousAt.continuousWithinAt
    · intro k hk
      rw [interior_Ici] at hk
      rw [(hderiv k).deriv]
      have hk_pos : 0 < k := lt_trans hKs hk
      have hlt : R_U1 k / k < R_U1 Kstar / Kstar := R_U1_div_id_strictAntiOn hKs hk_pos hk
      rw [hratio] at hlt
      have hcr_pos : 0 < c * r := mul_pos hc hr
      rw [div_lt_div_iff₀ hk_pos hcr_pos] at hlt
      have h2k : c * R_U1 k < 2 * k / r := by
        rw [lt_div_iff₀ hr]; linarith
      linarith
  have hall : ∀ K : ℝ, 0 ≤ K → K ≠ Kstar → edgeClrPotential r c Kstar < edgeClrPotential r c K := by
    intro K hK0 hne
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · exact hanti ⟨hK0, hlt.le⟩ ⟨hKs.le, le_rfl⟩ hlt
    · exact hmono Set.self_mem_Ici hgt.le hgt
  have hneg : edgeClrPotential r c Kstar < 0 := by
    rw [← edgeClrPotential_zero r c]
    exact hall 0 le_rfl hKs.ne'.symm
  exact ⟨hall, hneg⟩

/-- **PART 2 HEADLINE THEOREM — Constructive Coupled Conformational + Living `CliffordCLR`
Lyapunov Descent & Variational Dominance Over Frozen Controls:**
1. Along any differentiable trajectory `(x(t), K(t))` obeying overdamped conformational gradient
   flow `ẋᵢ = -μᵢ gᵢ` (`μᵢ ≥ 0`) and living `CliffordCLR` `K̇ₑ = alignedCliffordCLR_U1 ηₑ rₑ cₑ(x) Kₑ`
   (`ηₑ > 0, Λₑ > 0`), the exact coupled free-energy derivative is
   `dF/dt = -∑ᵢ μᵢ gᵢ² - ∑ₑ (Λₑ / ηₑ) K̇ₑ² ≤ 0` (strictly `< 0` whenever out of equilibrium);
2. At every conformation `x`, the living `CliffordCLR` equilibrium `K_*(x)` strictly dominates
   every non-equilibrium frozen static coupling `K₀ ≥ 0`: `F(x, K_*(x)) ≤ F(x, K₀)` with strict
   inequality whenever `∃ e, K₀ e ≠ K_* e`. -/
theorem living_polypeptide_lyapunov_and_variational_dominance
    {d m : ℕ}
    (U_geom : (Fin d → ℝ) → ℝ) (Λ r η : Fin m → ℝ)
    (c : Fin m → (Fin d → ℝ) → ℝ)
    (hΛ : ∀ e, 0 < Λ e) (hr : ∀ e, 0 < r e) (hη : ∀ e, 0 < η e) :
    (∀ (x : ℝ → Fin d → ℝ) (K : ℝ → Fin m → ℝ) (t : ℝ)
      (μ : Fin d → ℝ) (gU : Fin d → ℝ) (gc : Fin m → Fin d → ℝ),
      (∀ i, 0 ≤ μ i) →
      let gTot : Fin d → ℝ := fun i => gU i - ∑ e : Fin m, Λ e * Real.log (I0 (K t e)) * gc e i
      let dx : Fin d → ℝ := fun i => -(μ i * gTot i)
      let dK : Fin m → ℝ := fun e => alignedCliffordCLR_U1 (η e) (r e) (c e (x t)) (K t e)
      HasDerivAt (fun s => U_geom (x s)) (∑ i : Fin d, gU i * dx i) t →
      (∀ e : Fin m, HasDerivAt (fun s => c e (x s)) (∑ i : Fin d, gc e i * dx i) t) →
      (∀ e : Fin m, HasDerivAt (fun s => K s e) (dK e) t) →
      let diss : ℝ := -(∑ i : Fin d, μ i * gTot i ^ 2) - ∑ e : Fin m, (Λ e / η e) * dK e ^ 2
      HasDerivAt (fun s => livingPolypeptideEnergy U_geom Λ r c (x s) (K s)) diss t ∧
      diss ≤ 0 ∧
      ((∃ i : Fin d, 0 < μ i ∧ gTot i ≠ 0) ∨ (∃ e : Fin m, dK e ≠ 0) → diss < 0)) ∧
    (∀ (x : Fin d → ℝ) (Kstar K₀ : Fin m → ℝ),
      (∀ e, 0 ≤ c e x) →
      (∀ e, 0 ≤ K₀ e) →
      (∀ e, (c e x * r e ≤ 4 ∧ Kstar e = 0) ∨
        (0 < c e x ∧ 0 < Kstar e ∧ alignedCliffordCLR_U1 (η e) (r e) (c e x) (Kstar e) = 0)) →
      livingPolypeptideEnergy U_geom Λ r c x Kstar ≤ livingPolypeptideEnergy U_geom Λ r c x K₀ ∧
      ((∃ e : Fin m, K₀ e ≠ Kstar e) →
        livingPolypeptideEnergy U_geom Λ r c x Kstar < livingPolypeptideEnergy U_geom Λ r c x K₀)) := by
  constructor
  · intro x K t μ gU gc hμ gTot dx dK hU hc hK diss
    -- Derivative of each edge term `Λ e * (K(s,e)²/r_e - c_e(x(s)) * log I₀(K(s,e)))`
    have hedge : ∀ e : Fin m,
        HasDerivAt (fun s => Λ e * edgeClrPotential (r e) (c e (x s)) (K s e))
          (-(Λ e / η e) * dK e ^ 2 -
            Λ e * Real.log (I0 (K t e)) * (∑ i : Fin d, gc e i * dx i)) t := by
      intro e
      have hK2 : HasDerivAt (fun s => K s e ^ 2 / r e) (2 * K t e * dK e / r e) t := by
        have hsq := (hK e).pow 2
        have hdiv := hsq.div_const (r e)
        convert hdiv using 1; ring
      have hlog : HasDerivAt (fun s => Real.log (I0 (K s e))) (R0 (K t e) * dK e) t := by
        simpa [Function.comp_def] using (hasDerivAt_log_I0 (K t e)).comp t (hK e)
      have hprod := (hc e).mul hlog
      have hsub := hK2.sub hprod
      have hmul := hsub.const_mul (Λ e)
      convert hmul using 1
      have hηe : η e ≠ 0 := (hη e).ne'
      have hdK : dK e = η e * (c e (x t) * R0 (K t e) - 2 * K t e / r e) := by
        dsimp [dK]; unfold alignedCliffordCLR_U1; rw [R_U1_eq_R0]
      rw [hdK]
      field_simp [hηe]
      ring
    have hsum : HasDerivAt
        (fun s => ∑ e : Fin m, Λ e * edgeClrPotential (r e) (c e (x s)) (K s e))
        (∑ e : Fin m, (-(Λ e / η e) * dK e ^ 2 -
          Λ e * Real.log (I0 (K t e)) * (∑ i : Fin d, gc e i * dx i))) t :=
      HasDerivAt.fun_sum (fun e _ => hedge e)
    have htot := hU.add hsum
    have hder_eq :
        (∑ i : Fin d, gU i * dx i) +
        ∑ e : Fin m, (-(Λ e / η e) * dK e ^ 2 -
          Λ e * Real.log (I0 (K t e)) * (∑ i : Fin d, gc e i * dx i)) = diss := by
      have hswap :
          ∑ e : Fin m, Λ e * Real.log (I0 (K t e)) * (∑ i : Fin d, gc e i * dx i) =
          ∑ i : Fin d, (∑ e : Fin m, Λ e * Real.log (I0 (K t e)) * gc e i) * dx i := by
        simp_rw [Finset.mul_sum]
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl (fun i _ => ?_)
        rw [Finset.sum_mul]
        refine Finset.sum_congr rfl (fun e _ => by ring)
      rw [Finset.sum_sub_distrib, hswap]
      have hdx : (∑ i : Fin d, gU i * dx i) -
          ∑ i : Fin d, (∑ e : Fin m, Λ e * Real.log (I0 (K t e)) * gc e i) * dx i =
          -(∑ i : Fin d, μ i * gTot i ^ 2) := by
        rw [← Finset.sum_sub_distrib, ← Finset.sum_neg_distrib]
        refine Finset.sum_congr rfl (fun i _ => ?_)
        dsimp [dx, gTot]; ring
      have hKsum : ∑ e : Fin m, -(Λ e / η e) * dK e ^ 2 = -(∑ e : Fin m, (Λ e / η e) * dK e ^ 2) := by
        rw [← Finset.sum_neg_distrib]
        refine Finset.sum_congr rfl (fun e _ => by ring)
      dsimp [diss]
      linarith
    have hderiv_fin : HasDerivAt (fun s => livingPolypeptideEnergy U_geom Λ r c (x s) (K s)) diss t := by
      unfold livingPolypeptideEnergy
      rw [← hder_eq]
      exact htot
    have hs1 : 0 ≤ ∑ i : Fin d, μ i * gTot i ^ 2 :=
      Finset.sum_nonneg (fun i _ => mul_nonneg (hμ i) (sq_nonneg _))
    have hs2 : 0 ≤ ∑ e : Fin m, (Λ e / η e) * dK e ^ 2 :=
      Finset.sum_nonneg (fun e _ => mul_nonneg (div_pos (hΛ e) (hη e)).le (sq_nonneg _))
    refine ⟨hderiv_fin, by dsimp [diss]; linarith, ?_⟩
    intro hne
    rcases hne with ⟨i₀, hμi, hgi⟩ | ⟨e₀, hdKe⟩
    · have hpos1 : 0 < ∑ i : Fin d, μ i * gTot i ^ 2 :=
        Finset.sum_pos' (fun i _ => mul_nonneg (hμ i) (sq_nonneg _))
          ⟨i₀, Finset.mem_univ i₀, mul_pos hμi (sq_pos_of_ne_zero hgi)⟩
      dsimp [diss]; linarith
    · have hpos2 : 0 < ∑ e : Fin m, (Λ e / η e) * dK e ^ 2 :=
        Finset.sum_pos' (fun e _ => mul_nonneg (div_pos (hΛ e) (hη e)).le (sq_nonneg _))
          ⟨e₀, Finset.mem_univ e₀, mul_pos (div_pos (hΛ e₀) (hη e₀)) (sq_pos_of_ne_zero hdKe)⟩
      dsimp [diss]; linarith
  · intro x Kstar K₀ hc0 hK₀ hopt
    have hterm : ∀ e : Fin m,
        Λ e * edgeClrPotential (r e) (c e x) (Kstar e) ≤
        Λ e * edgeClrPotential (r e) (c e x) (K₀ e) ∧
        (K₀ e ≠ Kstar e →
          Λ e * edgeClrPotential (r e) (c e x) (Kstar e) <
          Λ e * edgeClrPotential (r e) (c e x) (K₀ e)) := by
      intro e
      rcases hopt e with ⟨hsub, hKs0⟩ | ⟨hcpos, hKspos, heq⟩
      · have hstrict : K₀ e ≠ Kstar e →
            edgeClrPotential (r e) (c e x) (Kstar e) < edgeClrPotential (r e) (c e x) (K₀ e) := by
          intro hne
          rw [hKs0] at hne ⊢
          exact edgeClrPotential_unique_min_subcrit (hr e) (hc0 e) hsub
            (lt_of_le_of_ne (hK₀ e) (Ne.symm hne))
        refine ⟨?_, fun hne => mul_lt_mul_of_pos_left (hstrict hne) (hΛ e)⟩
        by_cases hne : K₀ e = Kstar e
        · rw [hne]
        · exact (mul_lt_mul_of_pos_left (hstrict hne) (hΛ e)).le
      · have hmin := (edgeClrPotential_unique_min_supercrit (hη e) (hr e) hcpos hKspos heq).1
        refine ⟨?_, fun hne => mul_lt_mul_of_pos_left (hmin (K₀ e) (hK₀ e) hne) (hΛ e)⟩
        by_cases hne : K₀ e = Kstar e
        · rw [hne]
        · exact (mul_lt_mul_of_pos_left (hmin (K₀ e) (hK₀ e) hne) (hΛ e)).le
    unfold livingPolypeptideEnergy
    refine ⟨add_le_add le_rfl (Finset.sum_le_sum (fun e _ => (hterm e).1)), ?_⟩
    rintro ⟨e₀, hne₀⟩
    exact add_lt_add_of_le_of_lt le_rfl
      (Finset.sum_lt_sum (fun e _ => (hterm e).1) ⟨e₀, Finset.mem_univ e₀, (hterm e₀).2 hne₀⟩)

end LivingPolypeptideLyapunov

/-! ##########################################################################################
    PART 3 — EXACT KINETIC-TRAP SELF-ANNEALING & COOPERATIVE SECONDARY-STRUCTURE IGNITION
             (LIVING `dK/dt ≠ 0` VS. FROZEN `dK/dt = 0`)
    ########################################################################################## -/

section KineticTrapAnnealingAndCooperativity

/-- Exact contact unbinding (unpinning) energy barrier `Λ · c · log I₀(K)` required to detach
a contact from alignment `c` to `0` at fixed coupling `K`. -/
def contactUnpinBarrier (Λ c K : ℝ) : ℝ :=
  Λ * c * Real.log (I0 K)

/-- **Frozen Static Trap Pinning:** under Frozen dynamics (`K(t) ≡ K₀ > 0`), any frustrated
non-native contact with `c_trap > 0` carries a strictly positive, time-invariant unbinding barrier
`Λ c_trap log I₀(K₀) > 0` for all `t ≥ 0`. -/
theorem frozen_static_trap_barrier_pos {Λ c_trap K₀ : ℝ}
    (hΛ : 0 < Λ) (hc : 0 < c_trap) (hK₀ : 0 < K₀) :
    0 < contactUnpinBarrier Λ c_trap K₀ :=
  mul_pos (mul_pos hΛ hc) (log_I0_pos hK₀)

/-- **PART 3 HEADLINE THEOREM A — Exact Living `CliffordCLR` Kinetic-Trap Exponential
Self-Annealing Law:**
For any subcritical geometrically frustrated non-native contact (`0 ≤ c_trap`, `c_trap · r < 4`)
with positive relaxation rate `η > 0`, coordination `r > 0`, and coupling scale `Λ > 0`:
1. `γ_trap = subcriticalDecayRate η r c_trap = η (2/r - c_trap/2) > 0`;
2. Every positive living trajectory `K(t)` on `[0, T]` (`T ≥ 0`) obeys
   `K(T) ≤ K(0) exp(-γ_trap T)` AND its unbinding barrier collapses at **twice** the exponential
   rate: `0 ≤ contactUnpinBarrier Λ c_trap (K T) ≤ (Λ c_trap / 4) K(0)² exp(-2 γ_trap T)`;
3. Every global positive living trajectory on `[0, ∞)` anneals its trap barrier to `0`
   (`Tendsto (fun t => contactUnpinBarrier Λ c_trap (K t)) atTop (nhds 0)`), whereas any matched
   Frozen twin (`K ≡ K(0) > 0`, `c_trap > 0`) remains permanently pinned at
   `contactUnpinBarrier Λ c_trap (K 0) > 0`. -/
theorem living_kinetic_trap_annealing_law {η r Λ c_trap : ℝ}
    (hη : 0 < η) (hr : 0 < r) (hΛ : 0 < Λ)
    (hc0 : 0 ≤ c_trap) (hsub : c_trap * r < 4) :
    let γ := subcriticalDecayRate η r c_trap
    0 < γ ∧
    (∀ (K : ℝ → ℝ) (T : ℝ), 0 ≤ T →
      (∀ t ∈ Set.Icc 0 T, 0 < K t) →
      (∀ t ∈ Set.Icc 0 T, HasDerivAt K (alignedCliffordCLR_U1 η r c_trap (K t)) t) →
      K T ≤ K 0 * Real.exp (-γ * T) ∧
      0 ≤ contactUnpinBarrier Λ c_trap (K T) ∧
      contactUnpinBarrier Λ c_trap (K T) ≤
        (Λ * c_trap / 4) * K 0 ^ 2 * Real.exp (-2 * γ * T)) ∧
    (∀ (K : ℝ → ℝ),
      (∀ t ≥ 0, 0 < K t) →
      (∀ t ≥ 0, HasDerivAt K (alignedCliffordCLR_U1 η r c_trap (K t)) t) →
      Tendsto (fun t => contactUnpinBarrier Λ c_trap (K t)) atTop (nhds 0)) := by
  intro γ
  have hdict := (module92_interval_closed_vs_open_clr_dichotomy hη hr).1 le_rfl hc0 hsub
  have hγ_pos : 0 < γ := hdict.1
  have hfinite : ∀ (K : ℝ → ℝ) (T : ℝ), 0 ≤ T →
      (∀ t ∈ Set.Icc 0 T, 0 < K t) →
      (∀ t ∈ Set.Icc 0 T, HasDerivAt K (alignedCliffordCLR_U1 η r c_trap (K t)) t) →
      K T ≤ K 0 * Real.exp (-γ * T) ∧
      0 ≤ contactUnpinBarrier Λ c_trap (K T) ∧
      contactUnpinBarrier Λ c_trap (K T) ≤
        (Λ * c_trap / 4) * K 0 ^ 2 * Real.exp (-2 * γ * T) := by
    intro K T hT hKp hKd
    have hdec : K T ≤ K 0 * Real.exp (-γ * T) :=
      ((hdict.2 c_trap ⟨hc0, le_rfl⟩).1 K T hT hKp (fun t ht => Or.inl (hKd t ht))).1
    have hKT_pos : 0 < K T := hKp T ⟨hT, le_rfl⟩
    have hnn : 0 ≤ contactUnpinBarrier Λ c_trap (K T) := by
      unfold contactUnpinBarrier
      exact mul_nonneg (mul_nonneg hΛ.le hc0) (log_I0_nonneg hKT_pos.le)
    have hlog_ub : Real.log (I0 (K T)) ≤ (K T) ^ 2 / 4 := log_I0_le_sq_div_four hKT_pos.le
    have hsq_ub : (K T) ^ 2 ≤ (K 0 * Real.exp (-γ * T)) ^ 2 := by
      have h1 : 0 ≤ K T := hKT_pos.le
      nlinarith [Real.exp_pos (-γ * T), hKp 0 ⟨le_rfl, hT⟩]
    have hexp2 : (K 0 * Real.exp (-γ * T)) ^ 2 = K 0 ^ 2 * Real.exp (-2 * γ * T) := by
      rw [mul_pow, ← Real.exp_nat_mul]
      congr 2; ring
    have hub : contactUnpinBarrier Λ c_trap (K T) ≤
        (Λ * c_trap / 4) * K 0 ^ 2 * Real.exp (-2 * γ * T) := by
      unfold contactUnpinBarrier
      have hfac : 0 ≤ Λ * c_trap := mul_nonneg hΛ.le hc0
      calc Λ * c_trap * Real.log (I0 (K T))
          ≤ Λ * c_trap * ((K T) ^ 2 / 4) := mul_le_mul_of_nonneg_left hlog_ub hfac
        _ ≤ Λ * c_trap * ((K 0 * Real.exp (-γ * T)) ^ 2 / 4) :=
            mul_le_mul_of_nonneg_left (div_le_div_of_nonneg_right hsq_ub (by norm_num)) hfac
        _ = (Λ * c_trap / 4) * K 0 ^ 2 * Real.exp (-2 * γ * T) := by
            rw [hexp2]; ring
    exact ⟨hdec, hnn, hub⟩
  have htend : ∀ (K : ℝ → ℝ),
      (∀ t ≥ 0, 0 < K t) →
      (∀ t ≥ 0, HasDerivAt K (alignedCliffordCLR_U1 η r c_trap (K t)) t) →
      Tendsto (fun t => contactUnpinBarrier Λ c_trap (K t)) atTop (nhds 0) := by
    intro K hKp hKd
    have hupper : Tendsto (fun t => (Λ * c_trap / 4) * K 0 ^ 2 * Real.exp (-2 * γ * t))
        atTop (nhds 0) := by
      have hlin : Tendsto (fun t : ℝ => (-2 * γ) * t) atTop atBot :=
        Tendsto.const_mul_atTop_of_neg (by linarith) tendsto_id
      have hexp : Tendsto (fun t : ℝ => Real.exp (-2 * γ * t)) atTop (nhds 0) := by
        have hcomp : Tendsto (Real.exp ∘ fun t : ℝ => (-2 * γ) * t) atTop (nhds 0) :=
          Real.tendsto_exp_atBot.comp hlin
        exact hcomp
      have hmul := hexp.const_mul ((Λ * c_trap / 4) * K 0 ^ 2)
      rwa [mul_zero] at hmul
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hupper ?_ ?_
    · filter_upwards [Filter.eventually_ge_atTop (0 : ℝ)] with t ht
      exact (hfinite K t ht (fun s hs => hKp s hs.1) (fun s hs => hKd s hs.1)).2.1
    · filter_upwards [Filter.eventually_ge_atTop (0 : ℝ)] with t ht
      exact (hfinite K t ht (fun s hs => hKp s hs.1) (fun s hs => hKd s hs.1)).2.2
  exact ⟨hγ_pos, hfinite, htend⟩

/-- **PART 3 HEADLINE THEOREM B — Cooperative Secondary-Structure (`α`-Helix / `β`-Sheet) Ignition
Amplification Law:**
If an isolated backbone H-bond has subcritical alignment `0 ≤ c_bare` (`c_bare · r < 4`), while
cooperative neighboring dipole/backbone alignment boosts it by `δ_coop > 0` across the threshold
(`4 < (c_bare + δ_coop) · r`), then:
1. the isolated H-bond severs exponentially (`K_iso(T) ≤ K_iso(0) exp(-γ_bare T)` with `γ_bare > 0`);
2. the cooperative helix/sheet H-bond possesses a unique positive equilibrium `K_* > 0` that
   globally attracts every positive trajectory AND locks in a strictly positive stabilization depth
   `0 < -Λ * edgeClrPotential r (c_bare + δ_coop) K_*`. -/
theorem cooperative_secondary_structure_ignition_law {η r Λ c_bare δ_coop : ℝ}
    (hη : 0 < η) (hr : 0 < r) (hΛ : 0 < Λ)
    (hc0 : 0 ≤ c_bare) (hbare_sub : c_bare * r < 4)
    (hδ : 0 < δ_coop) (hcoop_sup : 4 < (c_bare + δ_coop) * r) :
    (let γ_bare := subcriticalDecayRate η r c_bare;
      0 < γ_bare ∧
      ∀ (K : ℝ → ℝ) (T : ℝ), 0 ≤ T →
        (∀ t ∈ Set.Icc 0 T, 0 < K t) →
        (∀ t ∈ Set.Icc 0 T, HasDerivAt K (alignedCliffordCLR_U1 η r c_bare (K t)) t) →
        K T ≤ K 0 * Real.exp (-γ_bare * T)) ∧
    (∃! Kstar : ℝ, 0 < Kstar ∧
      alignedCliffordCLR_U1 η r (c_bare + δ_coop) Kstar = 0 ∧
      0 < -(Λ * edgeClrPotential r (c_bare + δ_coop) Kstar) ∧
      ∀ K : ℝ → ℝ, (∀ t ≥ 0, 0 < K t) →
        (∀ t ≥ 0, HasDerivAt K (alignedCliffordCLR_U1 η r (c_bare + δ_coop) (K t)) t) →
        Tendsto K atTop (nhds Kstar)) := by
  have h1 := living_kinetic_trap_annealing_law hη hr hΛ hc0 hbare_sub
  have hc_coop_pos : 0 < c_bare + δ_coop := by linarith
  have heu := (alignedCliffordCLR_U1_existsUnique_iff hη hr hc_coop_pos).mpr hcoop_sup
  obtain ⟨Kstar, ⟨hKs_pos, hKs_eq⟩, hKs_uniq⟩ := heu
  have hneg := (edgeClrPotential_unique_min_supercrit hη hr hc_coop_pos hKs_pos hKs_eq).2
  have hstab : 0 < -(Λ * edgeClrPotential r (c_bare + δ_coop) Kstar) := by
    have : Λ * edgeClrPotential r (c_bare + δ_coop) Kstar < 0 :=
      mul_neg_of_pos_of_neg hΛ hneg
    linarith
  refine ⟨⟨h1.1, fun K T hT hKp hKd => (h1.2.1 K T hT hKp hKd).1⟩, ?_⟩
  refine ⟨Kstar, ⟨hKs_pos, hKs_eq, hstab, fun K hKp hKd =>
    (alignedCliffordCLR_U1_global_attraction hη hr hc_coop_pos hKs_pos hKs_eq K hKp hKd).2⟩, ?_⟩
  intro K' hK'
  exact hKs_uniq K' ⟨hK'.1, hK'.2.1⟩

/-- **PART 3 COMBINED HEADLINE THEOREM — Exact Living Kinetic-Trap Double-Exponential
Self-Annealing, Permanent Frozen Pinning & Cooperative Secondary-Structure Ignition:**
Packages (1) permanent positive Frozen pinning `0 < contactUnpinBarrier Λ c_trap K₀` (`c_trap > 0, K₀ > 0`),
(2) Living double-exponential barrier collapse `≤ (Λ c_trap / 4) K(0)² exp(-2 γ_trap T) → 0`
on any subcritical frustrated non-native contact (`0 ≤ c_trap`, `c_trap · r < 4`), and
(3) cooperative helix/sheet ignition (`c_bare · r < 4 < (c_bare + δ_coop) · r`) separating
exponentially severing isolated H-bonds from globally attractive cooperative H-bonds with
strictly positive stabilization depth. -/
theorem living_kinetic_trap_annealing_and_cooperative_ignition_law
    {η r Λ : ℝ} (hη : 0 < η) (hr : 0 < r) (hΛ : 0 < Λ) :
    (∀ {c_trap K₀ : ℝ}, 0 < c_trap → 0 < K₀ → 0 < contactUnpinBarrier Λ c_trap K₀) ∧
    (∀ {c_trap : ℝ}, 0 ≤ c_trap → c_trap * r < 4 →
      let γ := subcriticalDecayRate η r c_trap
      0 < γ ∧
      (∀ (K : ℝ → ℝ) (T : ℝ), 0 ≤ T →
        (∀ t ∈ Set.Icc 0 T, 0 < K t) →
        (∀ t ∈ Set.Icc 0 T, HasDerivAt K (alignedCliffordCLR_U1 η r c_trap (K t)) t) →
        K T ≤ K 0 * Real.exp (-γ * T) ∧
        0 ≤ contactUnpinBarrier Λ c_trap (K T) ∧
        contactUnpinBarrier Λ c_trap (K T) ≤
          (Λ * c_trap / 4) * K 0 ^ 2 * Real.exp (-2 * γ * T)) ∧
      (∀ (K : ℝ → ℝ),
        (∀ t ≥ 0, 0 < K t) →
        (∀ t ≥ 0, HasDerivAt K (alignedCliffordCLR_U1 η r c_trap (K t)) t) →
        Tendsto (fun t => contactUnpinBarrier Λ c_trap (K t)) atTop (nhds 0))) ∧
    (∀ {c_bare δ_coop : ℝ}, 0 ≤ c_bare → c_bare * r < 4 → 0 < δ_coop → 4 < (c_bare + δ_coop) * r →
      (let γ_bare := subcriticalDecayRate η r c_bare;
        0 < γ_bare ∧
        ∀ (K : ℝ → ℝ) (T : ℝ), 0 ≤ T →
          (∀ t ∈ Set.Icc 0 T, 0 < K t) →
          (∀ t ∈ Set.Icc 0 T, HasDerivAt K (alignedCliffordCLR_U1 η r c_bare (K t)) t) →
          K T ≤ K 0 * Real.exp (-γ_bare * T)) ∧
      (∃! Kstar : ℝ, 0 < Kstar ∧
        alignedCliffordCLR_U1 η r (c_bare + δ_coop) Kstar = 0 ∧
        0 < -(Λ * edgeClrPotential r (c_bare + δ_coop) Kstar) ∧
        ∀ K : ℝ → ℝ, (∀ t ≥ 0, 0 < K t) →
          (∀ t ≥ 0, HasDerivAt K (alignedCliffordCLR_U1 η r (c_bare + δ_coop) (K t)) t) →
          Tendsto K atTop (nhds Kstar))) :=
  ⟨fun hc hK₀ => frozen_static_trap_barrier_pos hΛ hc hK₀,
   fun hc0 hsub => living_kinetic_trap_annealing_law hη hr hΛ hc0 hsub,
   fun hc0 hsub hδ hsup => cooperative_secondary_structure_ignition_law hη hr hΛ hc0 hsub hδ hsup⟩

end KineticTrapAnnealingAndCooperativity

/-! ##########################################################################################
    PART 4 — `SE(3)`-INVARIANT `Cα`-RMSD, ZHANG–SKOLNICK `TM-SCORE` & BLOCK COARSE-GRAINING
    ########################################################################################## -/

section KabschTMScoreAndCoarseGraining

/-- Mean squared `Cα` deviation `RMSD²(X, Y) = (1/N) ∑ᵢ ‖Xᵢ - Yᵢ‖²`. -/
def rmsdSq {N : ℕ} (X Y : Fin N → Fin 3 → ℝ) : ℝ :=
  (∑ i : Fin N, sqDist3 (X i) (Y i)) / (N : ℝ)

/-- Zhang–Skolnick `TM-score` kernel at scale `d₀ > 0`:
`TM(d₀; X, Y) = (1/N) ∑ᵢ 1 / (1 + ‖Xᵢ - Yᵢ‖² / d₀²)`. -/
def tmScore {N : ℕ} (d₀ : ℝ) (X Y : Fin N → Fin 3 → ℝ) : ℝ :=
  (∑ i : Fin N, 1 / (1 + sqDist3 (X i) (Y i) / d₀ ^ 2)) / (N : ℝ)

/-- Level-3 -> Level-4 `b`-residue block centroid over `B` contiguous blocks (`N = B * b`). -/
def blockCentroid {B b : ℕ} (R : Fin (B * b) → Fin 3 → ℝ) (a : Fin B) (k : Fin 3) : ℝ :=
  (∑ j : Fin b, R ⟨a.val * b + j.val, by
    have ha : a.val + 1 ≤ B := a.isLt
    have hj : j.val < b := j.isLt
    nlinarith⟩ k) / (b : ℝ)

/-- **PART 4 HEADLINE THEOREM — Exact `SE(3)` Invariance & Characterization of `RMSD²` and
`TM-score`, plus Exact `b`-Residue Block-Centroid Conservation:**
1. Simultaneous rigid motion `(g, t) ∈ Spin(3) × ℝ³` (`normSq g = 1`) preserves both `rmsdSq` and
   `tmScore` identically;
2. For `N > 0`, `0 ≤ rmsdSq X Y` with `rmsdSq X Y = 0 ↔ X = Y`;
3. For `N > 0, d₀ > 0`, `0 < tmScore d₀ X Y ≤ 1`, and `tmScore d₀ X Y = 1 ↔ X = Y`
   (hence rigid-aligned `TM = 1 ↔` exact rigid congruence);
4. For `B > 0, b > 0`, the mean of the `B` coarse-grained `b`-residue block centroids equals the
   exact fine-chain center of mass `(1 / (B b)) ∑ Rₖ`. -/
theorem rmsd_tmscore_SE3_and_block_centroid_law
    {N : ℕ} (hN : 0 < N) {d₀ : ℝ} (hd₀ : 0 < d₀) :
    (∀ (X Y : Fin N → Fin 3 → ℝ) {g : ℍ} (_hg : Quaternion.normSq g = 1) (t : Fin 3 → ℝ),
      let X' : Fin N → Fin 3 → ℝ := fun i k => quatAct3 g (X i) k + t k
      let Y' : Fin N → Fin 3 → ℝ := fun i k => quatAct3 g (Y i) k + t k
      rmsdSq X' Y' = rmsdSq X Y ∧ tmScore d₀ X' Y' = tmScore d₀ X Y) ∧
    (∀ (X Y : Fin N → Fin 3 → ℝ),
      0 ≤ rmsdSq X Y ∧ (rmsdSq X Y = 0 ↔ X = Y)) ∧
    (∀ (X Y : Fin N → Fin 3 → ℝ),
      0 < tmScore d₀ X Y ∧ tmScore d₀ X Y ≤ 1 ∧ (tmScore d₀ X Y = 1 ↔ X = Y)) ∧
    (∀ {B b : ℕ}, 0 < B → 0 < b → ∀ (R : Fin (B * b) → Fin 3 → ℝ) (k : Fin 3),
      (∑ a : Fin B, blockCentroid R a k) / (B : ℝ) =
      (∑ m : Fin (B * b), R m k) / ((B * b : ℕ) : ℝ)) := by
  have hN_pos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
  have hdist_eq_zero : ∀ u v : Fin 3 → ℝ, sqDist3 u v = 0 ↔ u = v := by
    intro u v
    rw [sqDist3_expand]
    constructor
    · intro h
      have h0 : u 0 - v 0 = 0 := by nlinarith [sq_nonneg (u 0 - v 0), sq_nonneg (u 1 - v 1), sq_nonneg (u 2 - v 2)]
      have h1 : u 1 - v 1 = 0 := by nlinarith [sq_nonneg (u 0 - v 0), sq_nonneg (u 1 - v 1), sq_nonneg (u 2 - v 2)]
      have h2 : u 2 - v 2 = 0 := by nlinarith [sq_nonneg (u 0 - v 0), sq_nonneg (u 1 - v 1), sq_nonneg (u 2 - v 2)]
      funext k
      match k with
      | 0 => linarith
      | 1 => linarith
      | 2 => linarith
    · rintro rfl; ring
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro X Y g hg t X' Y'
    have hpt : ∀ i : Fin N, sqDist3 (X' i) (Y' i) = sqDist3 (X i) (Y i) := by
      intro i
      have hdiff : (fun k => X' i k - Y' i k) = quatAct3 g (fun k => X i k - Y i k) := by
        rw [quatAct3_sub]; ext k; dsimp [X', Y']; ring
      have h1 : sqDist3 (X' i) (Y' i) = sqNorm3 (fun k => X' i k - Y' i k) := by
        rw [sqDist3_expand, sqNorm3_expand]
      have h2 : sqDist3 (X i) (Y i) = sqNorm3 (fun k => X i k - Y i k) := by
        rw [sqDist3_expand, sqNorm3_expand]
      rw [h1, h2, hdiff, quatAct3_sqNorm3, hg]; ring
    constructor
    · unfold rmsdSq; congr 1; exact Finset.sum_congr rfl (fun i _ => hpt i)
    · unfold tmScore; congr 1; exact Finset.sum_congr rfl (fun i _ => by rw [hpt i])
  · intro X Y
    have hnn : 0 ≤ rmsdSq X Y :=
      div_nonneg (Finset.sum_nonneg (fun i _ => sqDist3_nonneg (X i) (Y i))) hN_pos.le
    refine ⟨hnn, ?_⟩
    unfold rmsdSq
    rw [div_eq_zero_iff]
    constructor
    · intro h
      have hsum : ∑ i : Fin N, sqDist3 (X i) (Y i) = 0 := h.resolve_right hN_pos.ne'
      have hall := (Finset.sum_eq_zero_iff_of_nonneg (fun i _ => sqDist3_nonneg (X i) (Y i))).mp hsum
      funext i
      exact (hdist_eq_zero (X i) (Y i)).mp (hall i (Finset.mem_univ i))
    · rintro rfl
      left
      exact Finset.sum_eq_zero (fun i _ => (hdist_eq_zero (X i) (X i)).mpr rfl)
  · intro X Y
    have hd2 : 0 < d₀ ^ 2 := sq_pos_of_pos hd₀
    have hterm_pos : ∀ i : Fin N, 0 < 1 / (1 + sqDist3 (X i) (Y i) / d₀ ^ 2) := by
      intro i
      have hden : 0 < 1 + sqDist3 (X i) (Y i) / d₀ ^ 2 := by
        have := div_nonneg (sqDist3_nonneg (X i) (Y i)) hd2.le; linarith
      exact div_pos one_pos hden
    have hterm_le : ∀ i : Fin N, 1 / (1 + sqDist3 (X i) (Y i) / d₀ ^ 2) ≤ 1 := by
      intro i
      have hden : 1 ≤ 1 + sqDist3 (X i) (Y i) / d₀ ^ 2 := by
        have := div_nonneg (sqDist3_nonneg (X i) (Y i)) hd2.le; linarith
      exact (div_le_one (by linarith)).mpr hden
    have hpos : 0 < tmScore d₀ X Y := by
      unfold tmScore
      have hne : (Finset.univ : Finset (Fin N)).Nonempty :=
        ⟨⟨0, hN⟩, Finset.mem_univ _⟩
      exact div_pos (Finset.sum_pos (fun i _ => hterm_pos i) hne) hN_pos
    have hle1 : tmScore d₀ X Y ≤ 1 := by
      unfold tmScore
      rw [div_le_one hN_pos]
      calc ∑ i : Fin N, 1 / (1 + sqDist3 (X i) (Y i) / d₀ ^ 2)
          ≤ ∑ _i : Fin N, (1 : ℝ) := Finset.sum_le_sum (fun i _ => hterm_le i)
        _ = (N : ℝ) := by simp
    refine ⟨hpos, hle1, ?_⟩
    constructor
    · intro h1
      unfold tmScore at h1
      have hsum : ∑ i : Fin N, 1 / (1 + sqDist3 (X i) (Y i) / d₀ ^ 2) = (N : ℝ) := by
        rwa [div_eq_iff hN_pos.ne', one_mul] at h1
      have hdiff0 : ∑ i : Fin N, (1 - 1 / (1 + sqDist3 (X i) (Y i) / d₀ ^ 2)) = 0 := by
        rw [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
            nsmul_eq_mul, mul_one, hsum, sub_self]
      have hall := (Finset.sum_eq_zero_iff_of_nonneg (fun i _ => by linarith [hterm_le i])).mp hdiff0
      funext i
      have hi : 1 / (1 + sqDist3 (X i) (Y i) / d₀ ^ 2) = 1 := by
        linarith [hall i (Finset.mem_univ i)]
      have hden_pos : 0 < 1 + sqDist3 (X i) (Y i) / d₀ ^ 2 := by
        have := div_nonneg (sqDist3_nonneg (X i) (Y i)) hd2.le; linarith
      have hden1 : 1 + sqDist3 (X i) (Y i) / d₀ ^ 2 = 1 := by
        rwa [div_eq_iff hden_pos.ne', one_mul, eq_comm] at hi
      have hsq0 : sqDist3 (X i) (Y i) = 0 := by
        have hdiv0 : sqDist3 (X i) (Y i) / d₀ ^ 2 = 0 := by linarith
        exact (div_eq_zero_iff.mp hdiv0).resolve_right hd2.ne'
      exact (hdist_eq_zero (X i) (Y i)).mp hsq0
    · rintro rfl
      unfold tmScore
      have hs : ∑ i : Fin N, 1 / (1 + sqDist3 (X i) (X i) / d₀ ^ 2) = (N : ℝ) := by
        have hterm1 : ∀ i : Fin N, 1 / (1 + sqDist3 (X i) (X i) / d₀ ^ 2) = 1 := by
          intro i
          rw [(hdist_eq_zero (X i) (X i)).mpr rfl]; simp
        simp [hterm1]
      rw [hs, div_self hN_pos.ne']
  · intro B b _hB _hb R k
    unfold blockCentroid
    rw [← Finset.sum_div, div_div, mul_comm (b : ℝ) (B : ℝ), ← Nat.cast_mul]
    congr 1
    -- Exact bijection `Fin B × Fin b ≃ Fin (B * b)` via `finProdFinEquiv`
    rw [← Finset.sum_product']
    refine Fintype.sum_equiv (finProdFinEquiv : Fin B × Fin b ≃ Fin (B * b)) _ _ (fun p => ?_)
    congr 1
    apply Fin.ext
    simp [finProdFinEquiv]
    ring

end KabschTMScoreAndCoarseGraining

/-! ##########################################################################################
    PART 5 — STRICTLY IRREDUCIBLE `LivingProteinFoldingPackage` SUBSTRATE BRIDGE (`rung := 3`)
             & CANONICAL NON-VACUOUS INSTANTIATION
    ########################################################################################## -/

section ProteinFoldingSubstrateBridge

/-- Strictly irreducible Rung-3.0 protein-folding bridge package over any Rung 0 -> 2.5 chain
`(S, P, N_nuc, A, C)`. Contains exactly `4` data fields (`V_amide, c_trap_hi, c_nat_lo, Λ_fold`)
and `6` proof fields (`h_V_amide_pos, h_trap_pos, h_trap_subcrit, h_nat_supercrit, h_nat_le_one,
h_Λ_pos`), every single one strictly required by `canonical_living_protein_folding_substrate_bridge`. -/
structure LivingProteinFoldingPackage
    {S : SubstrateSpec}
    {P : LivingSolitonEmergencePackage S}
    {N_nuc : LivingMultiNucleonPackage S P}
    {A : LivingAtomicStiefelPackage S P N_nuc}
    (C : LivingCovalentPackage A) where
  V_amide : ℝ
  c_trap_hi : ℝ
  c_nat_lo : ℝ
  Λ_fold : ℝ
  h_V_amide_pos : 0 < V_amide
  h_trap_pos : 0 < c_trap_hi
  h_trap_subcrit : c_trap_hi * A.r_ext < 4
  h_nat_supercrit : 4 < c_nat_lo * A.r_ext
  h_nat_le_one : c_nat_lo ≤ 1
  h_Λ_pos : 0 < Λ_fold

/-- **PART 5 HEADLINE THEOREM (`root := .rooted`, `rung := 3`, `eft_interface_bridged`):**
Chains Rung 0 `SubstrateSpec S` -> Rung 2.2/2.3/2.4 living vacuum & atomic error ceiling ->
Rung 2.5 living covalent ignition & Pauli severing (`C : LivingCovalentPackage A`) ->
Rung 3.0 living polypeptide folding guarantees:
1. Inherited Rung 0 -> 2.5 chain (`η > 0`, `K_vac > 0`, `B_bag > 0`, `derivedNuclearDeltaH ≥ 0`,
   covalent ignition window `0 < C.sMin < 1`, `0 < C.bMin ≤ 1`, and Pauli severing rate `γ_pauli > 0`);
2. Level-3 -> Level-4 Formamide amide planarity confinement (`V_amide > 0`,
   `amideOmegaPotential V_amide π = 0`, `|sin(δ/2)| ≤ √(E / V_amide)`);
3. Supercritical native contact window `c ∈ [F.c_nat_lo, 1]` with `0 < F.c_nat_lo ≤ 1`, unique
   positive `U(1)` `CliffordCLR` equilibrium `K_* > 0`, global asymptotic attraction, and strictly
   positive native stabilization depth `0 < -F.Λ_fold * edgeClrPotential A.r_ext c K_*`;
4. Non-empty subcritical misfolded kinetic-trap self-annealing window `c ∈ [0, F.c_trap_hi]` with
   `0 < F.c_trap_hi` and `γ_trap = subcriticalDecayRate S.η A.r_ext F.c_trap_hi > 0`:
   - permanent positive Frozen pinning barrier `0 < contactUnpinBarrier F.Λ_fold c K₀` (`c > 0, K₀ > 0`),
   - double-exponential Living barrier collapse
     `0 ≤ contactUnpinBarrier F.Λ_fold c (K T) ≤ (F.Λ_fold * c / 4) K(0)² exp(-2 γ_trap T) → 0`. -/
theorem canonical_living_protein_folding_substrate_bridge
    (S : SubstrateSpec)
    (P : LivingSolitonEmergencePackage S)
    (N_nuc : LivingMultiNucleonPackage S P)
    (A : LivingAtomicStiefelPackage S P N_nuc)
    (C : LivingCovalentPackage A)
    (F : LivingProteinFoldingPackage C) :
    (0 < S.η ∧ 0 < K_vac P.r_lat ∧ 0 < B_bag P.r_lat ∧ 0 ≤ derivedNuclearDeltaH A ∧
      0 < C.sMin ∧ C.sMin < 1 ∧ 0 < C.bMin ∧ C.bMin ≤ 1 ∧
      0 < subcriticalDecayRate S.η A.r_ext (1 / 2 : ℝ)) ∧
    (0 < F.V_amide ∧ amideOmegaPotential F.V_amide π = 0 ∧
      ∀ δ E : ℝ, amideOmegaPotential F.V_amide (π + δ) ≤ E →
        |Real.sin (δ / 2)| ≤ Real.sqrt (E / F.V_amide)) ∧
    (0 < F.c_nat_lo ∧ F.c_nat_lo ≤ 1 ∧ 0 < F.Λ_fold ∧
      ∀ c : ℝ, F.c_nat_lo ≤ c → c ≤ 1 →
        ∃! Kstar : ℝ, 0 < Kstar ∧
          alignedCliffordCLR_U1 S.η A.r_ext c Kstar = 0 ∧
          0 < -(F.Λ_fold * edgeClrPotential A.r_ext c Kstar) ∧
          ∀ K : ℝ → ℝ, (∀ t ≥ 0, 0 < K t) →
            (∀ t ≥ 0, HasDerivAt K (alignedCliffordCLR_U1 S.η A.r_ext c (K t)) t) →
            Tendsto K atTop (nhds Kstar)) ∧
    (let γ_trap := subcriticalDecayRate S.η A.r_ext F.c_trap_hi;
      0 < F.c_trap_hi ∧ 0 < γ_trap ∧
      ∀ c ∈ Set.Icc (0 : ℝ) F.c_trap_hi,
        (0 < c → ∀ K₀ : ℝ, 0 < K₀ → 0 < contactUnpinBarrier F.Λ_fold c K₀) ∧
        (∀ (K : ℝ → ℝ) (T : ℝ), 0 ≤ T →
          (∀ t ∈ Set.Icc 0 T, 0 < K t) →
          (∀ t ∈ Set.Icc 0 T, HasDerivAt K (alignedCliffordCLR_U1 S.η A.r_ext c (K t)) t) →
          K T ≤ K 0 * Real.exp (-γ_trap * T) ∧
          0 ≤ contactUnpinBarrier F.Λ_fold c (K T) ∧
          contactUnpinBarrier F.Λ_fold c (K T) ≤
            (F.Λ_fold * c / 4) * K 0 ^ 2 * Real.exp (-2 * γ_trap * T)) ∧
        (∀ (K : ℝ → ℝ),
          (∀ t ≥ 0, 0 < K t) →
          (∀ t ≥ 0, HasDerivAt K (alignedCliffordCLR_U1 S.η A.r_ext c (K t)) t) →
          Tendsto (fun t => contactUnpinBarrier F.Λ_fold c (K t)) atTop (nhds 0))) := by
  have h96 := canonical_living_covalent_bonding_substrate_bridge S P N_nuc A C
  have ham := amide_omega_planarity_bound F.h_V_amide_pos
  have hcnat_pos : 0 < F.c_nat_lo := by
    by_contra hle; push Not at hle
    have : F.c_nat_lo * A.r_ext ≤ 0 := mul_nonpos_of_nonpos_of_nonneg hle A.h_r_ext_pos.le
    linarith [F.h_nat_supercrit]
  refine ⟨⟨h96.1.1, h96.1.2.1, h96.1.2.2.1, h96.1.2.2.2,
           h96.2.1.1, h96.2.1.2.1, h96.2.1.2.2.1, h96.2.1.2.2.2.1, h96.2.2.1⟩,
          ⟨F.h_V_amide_pos, ham.1, ham.2.2.2⟩,
          ⟨hcnat_pos, F.h_nat_le_one, F.h_Λ_pos, ?_⟩, ?_⟩
  · intro c hc_ge _hc_le
    have hc_pos : 0 < c := lt_of_lt_of_le hcnat_pos hc_ge
    have hsup : 4 < c * A.r_ext :=
      lt_of_lt_of_le F.h_nat_supercrit (mul_le_mul_of_nonneg_right hc_ge A.h_r_ext_pos.le)
    obtain ⟨Kstar, ⟨hKsp, hKseq⟩, hKsu⟩ :=
      (alignedCliffordCLR_U1_existsUnique_iff S.h_η_pos A.h_r_ext_pos hc_pos).mpr hsup
    have hneg := (edgeClrPotential_unique_min_supercrit S.h_η_pos A.h_r_ext_pos hc_pos hKsp hKseq).2
    have hstab : 0 < -(F.Λ_fold * edgeClrPotential A.r_ext c Kstar) := by
      have : F.Λ_fold * edgeClrPotential A.r_ext c Kstar < 0 :=
        mul_neg_of_pos_of_neg F.h_Λ_pos hneg
      linarith
    refine ⟨Kstar, ⟨hKsp, hKseq, hstab, fun K hKp hKd =>
      (alignedCliffordCLR_U1_global_attraction S.h_η_pos A.h_r_ext_pos hc_pos hKsp hKseq K hKp hKd).2⟩,
      fun K' hK' => hKsu K' ⟨hK'.1, hK'.2.1⟩⟩
  · dsimp only
    set γ_trap := subcriticalDecayRate S.η A.r_ext F.c_trap_hi
    have hγ_pos : 0 < γ_trap :=
      ((module92_interval_closed_vs_open_clr_dichotomy S.h_η_pos A.h_r_ext_pos).1
        le_rfl F.h_trap_pos.le F.h_trap_subcrit).1
    refine ⟨F.h_trap_pos, hγ_pos, fun c hc_mem => ?_⟩
    have hc_sub : c * A.r_ext < 4 :=
      lt_of_le_of_lt (mul_le_mul_of_nonneg_right hc_mem.2 A.h_r_ext_pos.le) F.h_trap_subcrit
    have hann := living_kinetic_trap_annealing_law S.h_η_pos A.h_r_ext_pos F.h_Λ_pos hc_mem.1 hc_sub
    have hγ_le : γ_trap ≤ subcriticalDecayRate S.η A.r_ext c := by
      dsimp [γ_trap, subcriticalDecayRate]
      have : c / 2 ≤ F.c_trap_hi / 2 := by linarith [hc_mem.2]
      exact mul_le_mul_of_nonneg_left (by linarith) S.h_η_pos.le
    refine ⟨fun hcpos K₀ hK₀ => frozen_static_trap_barrier_pos F.h_Λ_pos hcpos hK₀, ?_, hann.2.2⟩
    intro K T hT hKp hKd
    have hf := hann.2.1 K T hT hKp hKd
    have hexp1 : Real.exp (-subcriticalDecayRate S.η A.r_ext c * T) ≤ Real.exp (-γ_trap * T) :=
      Real.exp_le_exp.mpr (by nlinarith)
    have hexp2 : Real.exp (-2 * subcriticalDecayRate S.η A.r_ext c * T) ≤
        Real.exp (-2 * γ_trap * T) :=
      Real.exp_le_exp.mpr (by nlinarith)
    have hK0_pos : 0 < K 0 := hKp 0 ⟨le_rfl, hT⟩
    refine ⟨le_trans hf.1 (mul_le_mul_of_nonneg_left hexp1 hK0_pos.le), hf.2.1, ?_⟩
    exact le_trans hf.2.2
      (mul_le_mul_of_nonneg_left hexp2 (mul_nonneg (div_nonneg (mul_nonneg F.h_Λ_pos.le hc_mem.1) (by norm_num)) (sq_nonneg _)))

/-- **Canonical Non-Vacuous Rung-3.0 Instantiation (`r_ext = 6, V_amide = 24, c_trap_hi = 1/2,
c_nat_lo = 5/6, Λ_fold = 1`):** proves `γ_trap = S.η / 12 > 0` and non-vacuous instantiation of
`canonical_living_protein_folding_substrate_bridge`. -/
theorem canonical_living_protein_folding_instantiation :
    ∃ (S : SubstrateSpec) (P : LivingSolitonEmergencePackage S)
      (N_nuc : LivingMultiNucleonPackage S P)
      (A : LivingAtomicStiefelPackage S P N_nuc)
      (C : LivingCovalentPackage A)
      (F : LivingProteinFoldingPackage C),
      A.r_ext = 6 ∧ F.V_amide = 24 ∧ F.c_trap_hi = 1 / 2 ∧ F.c_nat_lo = 5 / 6 ∧ F.Λ_fold = 1 ∧
      subcriticalDecayRate S.η A.r_ext F.c_trap_hi = S.η / 12 ∧
      0 < subcriticalDecayRate S.η A.r_ext F.c_trap_hi := by
  obtain ⟨S, P, N_nuc, A, C, hr6, _, _, _, _, hγ, hγp⟩ := canonical_living_covalent_instantiation
  let F_can : LivingProteinFoldingPackage C :=
    { V_amide := 24
      c_trap_hi := 1 / 2
      c_nat_lo := 5 / 6
      Λ_fold := 1
      h_V_amide_pos := by norm_num
      h_trap_pos := by norm_num
      h_trap_subcrit := by rw [hr6]; norm_num
      h_nat_supercrit := by rw [hr6]; norm_num
      h_nat_le_one := by norm_num
      h_Λ_pos := by norm_num }
  exact ⟨S, P, N_nuc, A, C, F_can, hr6, rfl, rfl, rfl, rfl, hγ, hγp⟩

end ProteinFoldingSubstrateBridge

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 99, RUNG 3)
    ########################################################################################## -/

section RegisteredNodes

def node_peptide_chain_SE3_invariance_and_amide_planarity : NodeMeta :=
  { decl := ``peptide_chain_SE3_invariance_and_amide_planarity,
    rung := 3, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Upstream.QuaternionSU2, MolecularFieldGeometry.{sqNorm3, sqDist3}",
      "MODEL: Cl^+(3,0) ~= Spin(3) quaternion sandwich action quatAct3 q v = vec(q embed(v) q*), polypeptide frame chain (R_i, q_i) transformed by global rigid motion (g, t) with normSq g = 1, and Level-3 -> Level-4 Formamide trans-amide potential V_omega(omega) = (V_0/2)(1 + cos omega)",
      "SCOPE: proves exact SE(3) invariance of inter-residue squared distances, relative peptide-plane rotors q_i* q_j, directional H-bond dipole alignments, and donor-to-acceptor radial alignments, plus amide omega-planarity confinement |sin(delta/2)| <= sqrt(E / V_0) around omega = pi (with companion Part-1 lemmas quatAct3_dot, quatAct3_sqNorm3, quatAct3_neg, quatAct3_mul proving norm/inner-product preservation, spin double-cover, and left group action). HARD BOUNDARY: empirical polypeptide sidechain packing and PDB folding trajectories are targeted by EXP-LP-099"
    ],
    title := "PART 1 (MOD 99) — EXACT `SE(3)`-INVARIANT PEPTIDE-PLANE `Cl^+(3,0) ≅ Spin(3)` ROTOR KINEMATICS & LEVEL-3 AMIDE PLANARITY TRANSFER",
    paper := "Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean (Module 99, Part 1)" }

def node_living_polypeptide_lyapunov_and_variational_dominance : NodeMeta :=
  { decl := ``living_polypeptide_lyapunov_and_variational_dominance,
    rung := 3, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Rung0.Bessel.{I0, I1, R0, I0_pos, I1_pos, hasDerivAt_log_I0}, Rung0.SettledLattice.{R0_lt_half}, Mod76.{alignedCliffordCLR_U1, R_U1_div_id_strictAntiOn}",
      "MODEL: coupled finite-residue living polypeptide free energy F(x, K) = U_geom(x) + sum_e Lambda_e (K_e^2 / r_e - c_e(x) log I_0(K_e)) under overdamped conformational gradient flow and living U(1) CliffordCLR dK_e/dt = alignedCliffordCLR_U1 eta_e r_e c_e(x) K_e",
      "SCOPE: proves constructive HasDerivAt coupled Lyapunov dissipation dF/dt = -sum_i mu_i g_i^2 - sum_e (Lambda_e / eta_e) (dK_e/dt)^2 <= 0 (strictly < 0 out of equilibrium) and strict variational dominance F(x, K_*(x)) < F(x, K_0) over any non-equilibrium frozen static coupling K_0 >= 0 (using companion Part-2 lemmas log_I0_pos, log_I0_lt_sq_div_four, edgeClrPotential_unique_min_subcrit, edgeClrPotential_unique_min_supercrit). HARD BOUNDARY: finite-step numerical discretization and multi-basin folding trajectories are empirical targets for EXP-LP-099"
    ],
    title := "PART 2 (MOD 99) — COUPLED LIVING POLYPEPTIDE LYAPUNOV DESCENT & VARIATIONAL DOMINANCE OVER FROZEN STATIC COUPLINGS",
    paper := "Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean (Module 99, Part 2)" }

def node_living_kinetic_trap_annealing_and_cooperativity : NodeMeta :=
  { decl := ``living_kinetic_trap_annealing_and_cooperative_ignition_law,
    rung := 3, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod76.{alignedCliffordCLR_U1, alignedCliffordCLR_U1_existsUnique_iff}, Mod92.{subcriticalDecayRate}, Mod95.{module92_interval_closed_vs_open_clr_dichotomy}, Mod96.{alignedCliffordCLR_U1_global_attraction}",
      "MODEL: contact unpinning barrier Lambda * c * log I_0(K) comparing Frozen static couplings K(t) == K_0 > 0 against Living CliffordCLR dK/dt != 0 on subcritical frustrated non-native traps (c_trap * r < 4) vs. cooperative supercritical secondary-structure H-bonds (4 < (c_bare + delta_coop) * r)",
      "SCOPE: proves permanent positive Frozen trap pinning 0 < Lambda * c_trap * log I_0(K_0) vs. Living double-exponential unpinning barrier collapse 0 <= Lambda * c_trap * log I_0(K(T)) <= (Lambda * c_trap / 4) * K_0^2 * exp(-2 * gamma_trap * T) -> 0 (gamma_trap = eta * (2/r - c_trap/2) > 0), together with cooperative helix/sheet ignition proving isolated subcritical H-bonds sever exponentially while cooperative registers ignite globally to K_* > 0 with positive stabilization depth. HARD BOUNDARY: quantitative living-vs-frozen RMSD/TM-score gain on real PDB sequences is an empirical hypothesis tested in EXP-LP-099"
    ],
    title := "PART 3 (MOD 99) — EXACT LIVING KINETIC-TRAP DOUBLE-EXPONENTIAL SELF-ANNEALING & COOPERATIVE HELIX/SHEET IGNITION LAW",
    paper := "Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean (Module 99, Part 3)" }

def node_rmsd_tmscore_SE3_and_block_centroid_law : NodeMeta :=
  { decl := ``rmsd_tmscore_SE3_and_block_centroid_law,
    rung := 3, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod99.Part1.{quatAct3, quatAct3_sqNorm3, quatAct3_sub}, MolecularFieldGeometry.{sqNorm3, sqDist3, sqDist3_nonneg}",
      "MODEL: mean-squared C_alpha deviation rmsdSq, Zhang-Skolnick TM-score kernel tmScore d_0 X Y = (1/N) sum_i 1/(1 + sqDist3(X_i, Y_i)/d_0^2), and Level-3 -> Level-4 b-residue block centroid blockCentroid",
      "SCOPE: proves exact SE(3) invariance of both rmsdSq and tmScore under simultaneous Spin(3) x R^3 rigid motion, exact nonnegativity and rmsdSq = 0 <-> X = Y, exact bounds 0 < tmScore <= 1 and tmScore = 1 <-> X = Y (characterizing exact rigid-aligned congruence), and exact fine-to-coarse center-of-mass conservation across B blocks of b residues. HARD BOUNDARY: empirical Kabsch SVD solver accuracy and real PDB fold scores are verified numerically in EXP-LP-099"
    ],
    title := "PART 4 (MOD 99) — EXACT `SE(3)`-INVARIANT `Cα`-RMSD, ZHANG–SKOLNICK `TM-SCORE` & `b`-RESIDUE BLOCK-CENTROID CONSERVATION",
    paper := "Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean (Module 99, Part 4)" }

def node_canonical_living_protein_folding_substrate_bridge : NodeMeta :=
  { decl := ``canonical_living_protein_folding_substrate_bridge,
    rung := 3, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{SubstrateSpec}, Mod76.{alignedCliffordCLR_U1, alignedCliffordCLR_U1_existsUnique_iff}, Mod92.{subcriticalDecayRate}, Mod93.{LivingSolitonEmergencePackage, K_vac, B_bag}, Mod94.{LivingMultiNucleonPackage}, Mod95.{LivingAtomicStiefelPackage, derivedNuclearDeltaH, module92_interval_closed_vs_open_clr_dichotomy}, Mod96.{LivingCovalentPackage, alignedCliffordCLR_U1_global_attraction, canonical_living_covalent_bonding_substrate_bridge, canonical_living_covalent_instantiation}, Mod99.Parts1-4",
      "MODEL: strictly irreducible (4 data / 6 proof fields) Rung-3.0 bridge package LivingProteinFoldingPackage C parametrizing inherited Formamide amide stiffness V_amide > 0, positive subcritical trap ceiling c_trap_hi in (0, 4/r_ext), supercritical native floor c_nat_lo in (4/r_ext, 1], and living contact scale Lambda_fold > 0 over ANY Rung 0..2.5 chain (S, P, N_nuc, A, C)",
      "SCOPE: strictly zero-piggybacking rooted bridge chaining Rung-0 SubstrateSpec S -> Rung-2.2..2.5 living vacuum, atomic & covalent guarantees -> Rung-3.0 amide planarity confinement, native supercritical U(1) CliffordCLR global ignition with strictly positive stabilization depth, and double-exponential kinetic-trap unpinning barrier collapse vs. permanent Frozen static pinning across the non-empty trap window (0, c_trap_hi]. Non-vacuity proved by canonical_living_protein_folding_instantiation (r_ext = 6, V_amide = 24, c_trap_hi = 1/2, c_nat_lo = 5/6, Lambda_fold = 1, gamma_trap = S.eta/12). HARD BOUNDARY (eft_interface_bridged): mapping 1D amino-acid sequences and 3D backbone/sidechain geometries to living contact alignments c_e(x) and coupling scales Lambda_e is an external physical EFT model tested prospectively without native contacts against real RCSB PDB folds in EXP-LP-099"
    ],
    title := "PART 5 (MOD 99) — STRICTLY IRREDUCIBLE `LivingProteinFoldingPackage` SUBSTRATE BRIDGE (`Rung 0 → 2.5 → 3.0`, `.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean (Module 99, Part 5)" }

end RegisteredNodes

end
end Foundation.Rung3.LivingPeptideCliffordRotorsAndKineticAnnealing
