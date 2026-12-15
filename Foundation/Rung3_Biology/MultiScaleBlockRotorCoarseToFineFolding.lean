/-
  Foundation/Rung3_Biology/MultiScaleBlockRotorCoarseToFineFolding.lean
  (Module 100 — Rung 3.1: Multi-Scale `b = 2, 4` `Cl^+(3,0) ≅ ℍ` Chordal Crankshaft Block Rotors,
   Exact Detailed Balance for Symmetric Block & Parallel-Tempering Swaps, Hierarchical SPD
   Multi-Scale Block Preconditioner `M = I + w₂ P₂ + w₄ P₄` Preserving Coupled Living `CliffordCLR`
   Lyapunov Descent, Coherent Block Nucleation & Collective-Mode Relaxation Speedup Bounds, and
   Strictly Irreducible `MultiScaleLivingFoldingPackage` EFT-Interface Bridge)

  Strictly aligned with:
    - Module 92: Foundation/Rung2_Matter_3D/AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff.lean
    - Module 96: Foundation/Rung2_Matter_3D/LivingCovalentBondingAndReactionPathwayGeometry.lean
    - Module 99: Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean
    - Prospective companion benchmark:
      experiments/lattice_physics/exp_lp100_multiscale_living_protein_folding.py

  Four load-bearing theorem parts (0 sorry, strictly [propext, Classical.choice, Quot.sound],
  0 native_decide, 0 set_option, 0 custom axioms, 0 warnings):
    Part 1 (`.mathematics`): Exact `Cl^+(3,0) ≅ ℍ` Axis-Angle Rotor `axisRotor n α ∈ Spin(3)`
            Fixing the Chord Axis `n`, Exact Zero-Lever-Arm `b`-Residue Chordal Crankshaft Move
            Preserving Anchors, Exterior Sites, Internal Pairwise Distances, and Anchor Bond
            Lengths, plus Exact Metropolis–Hastings Detailed Balance for Symmetric Block Proposals
            and Two-Replica Parallel-Tempering Swaps.
    Part 2 (`.mathematics`): Exact Nested Hierarchical Block Projectors (`b = 2` and `b = 4` on
            `Fin B₄ → Fin 2 → Fin 2 → ℝ`) Satisfying Symmetry, Idempotence, Nesting `P₄ ∘ P₂ = P₄`,
            3-Scale Orthogonal Pythagoras Decomposition, Strict SPD Multi-Scale Preconditioner
            `M(w₂, w₄) = I + w₂ P₂ + w₄ P₄`, and Constructive `HasDerivAt` Coupled Multi-Scale
            Living `CliffordCLR` Lyapunov Descent (`dF/dt ≤ 0`, with extra dissipation when
            `μ > 0` and a nonzero gradient projection has positive weight).
    Part 3 (`.mathematics`): Exact Coherent `b`-Block Motif Nucleation Speedup `(1 / p)^(b - 1)`
            (`b = 2 → 1/p`, `b = 4 → (1/p)³`), Exact Multi-Scale Collective-Mode Exponential
            Relaxation Speedup `exp(-2 μ (w₂ + w₄) κ T) < 1`, and Joint Pairing with Module 99
            Squared-Rate Subcritical Trap-Barrier Collapse.
    Part 4 (`.rooted`, `rung := 3`, `eft_interface_bridged`): Strictly Irreducible
            `MultiScaleLivingFoldingPackage` EFT-Interface Bridge (`4` data / `5` proof fields)
            layering Rung-3.1 multi-scale guarantees over the inherited Rung 0 -> Rung 3.0 chain
            with Non-Vacuous Canonical Witness (`w₂ = 1, w₄ = 2, p_motif = 1/6, κ_mode = 1`).
-/

import Foundation.Rung3_Biology.LivingPeptideCliffordRotorsAndKineticAnnealing

namespace Foundation.Rung3.MultiScaleBlockRotorCoarseToFineFolding

open scoped BigOperators Quaternion
open Real Finset Set Filter Topology
open Foundation.Meta
open Foundation.Bessel (I0 I1 R0 I0_pos I1_pos hasDerivAt_log_I0)
open Foundation.Rung0.CliffordMotherPrimitive (R_U1 R_U1_eq_R0)
open Foundation.Rung2 (sqNorm3 sqDist3 sqNorm3_nonneg sqDist3_nonneg)
open Foundation.Rung2.UnifiedPhysicsInterface (SubstrateSpec)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedCliffordCLR_U1)
open Foundation.Rung2.AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff
  (subcriticalDecayRate)
open Foundation.Rung2.LivingHotSoupDerrickVirialAndSolitonEmergence
  (LivingSolitonEmergencePackage K_vac B_bag)
open Foundation.Rung2.LivingMultiNucleonPlatonicSkyrmionsAndBindingClosure
  (LivingMultiNucleonPackage)
open Foundation.Rung2.LivingStiefelManifoldPeriodicTableAndCouplingAtlas
  (LivingAtomicStiefelPackage derivedNuclearDeltaH)
open Foundation.Rung2.LivingCovalentBondingAndReactionPathwayGeometry
  (LivingCovalentPackage)
open Foundation.Rung3.LivingPeptideCliffordRotorsAndKineticAnnealing
  (dot3 quatEmbed3 quatVec3 quatAct3 quatAct3_dot quatAct3_sqNorm3 quatAct3_sub
   amideOmegaPotential edgeClrPotential contactUnpinBarrier
   LivingProteinFoldingPackage canonical_living_protein_folding_substrate_bridge
   canonical_living_protein_folding_instantiation living_kinetic_trap_annealing_law)

noncomputable section

/-! ##########################################################################################
    PART 1 — EXACT `Cl^+(3,0) ≅ ℍ` CHORDAL CRANKSHAFT BLOCK ROTORS (`b`-RESIDUE ZERO LEVER ARM)
             & EXACT DETAILED BALANCE FOR SYMMETRIC BLOCK PROPOSALS AND REPLICA SWAPS
    ########################################################################################## -/

section ChordalCrankshaftAndDetailedBalance

/-- Axis-angle unit quaternion rotor in `Cl^+(3,0) ≅ ℍ`:
`axisRotor n α = cos(α/2) + sin(α/2) (n₀ i + n₁ j + n₂ k)`. -/
def axisRotor (n : Fin 3 → ℝ) (α : ℝ) : ℍ :=
  ⟨Real.cos (α / 2), Real.sin (α / 2) * n 0, Real.sin (α / 2) * n 1, Real.sin (α / 2) * n 2⟩

private lemma sqNorm3_expand3 (v : Fin 3 → ℝ) :
    sqNorm3 v = v 0 ^ 2 + v 1 ^ 2 + v 2 ^ 2 := by
  unfold sqNorm3
  simp [Fin.sum_univ_three]

private lemma sqDist3_expand3 (u v : Fin 3 → ℝ) :
    sqDist3 u v = (u 0 - v 0) ^ 2 + (u 1 - v 1) ^ 2 + (u 2 - v 2) ^ 2 := by
  unfold sqDist3 sqNorm3
  simp [Fin.sum_univ_three]

/-- **Exact `Spin(3)` Normalization:** Any unit axis `‖n‖² = 1` produces a unit rotor
`normSq (axisRotor n α) = 1` for every rotation angle `α ∈ ℝ`. -/
theorem axisRotor_normSq (n : Fin 3 → ℝ) (α : ℝ) (hn : sqNorm3 n = 1) :
    Quaternion.normSq (axisRotor n α) = 1 := by
  rw [Quaternion.normSq_def']
  simp only [axisRotor]
  have h1 : n 0 ^ 2 + n 1 ^ 2 + n 2 ^ 2 = 1 := by
    rwa [sqNorm3_expand3] at hn
  have hsc : Real.sin (α / 2) ^ 2 + Real.cos (α / 2) ^ 2 = 1 := Real.sin_sq_add_cos_sq (α / 2)
  calc
    Real.cos (α / 2) ^ 2 + (Real.sin (α / 2) * n 0) ^ 2 +
        (Real.sin (α / 2) * n 1) ^ 2 + (Real.sin (α / 2) * n 2) ^ 2
        = Real.cos (α / 2) ^ 2 + Real.sin (α / 2) ^ 2 * (n 0 ^ 2 + n 1 ^ 2 + n 2 ^ 2) := by ring
    _ = Real.cos (α / 2) ^ 2 + Real.sin (α / 2) ^ 2 * 1 := by rw [h1]
    _ = 1 := by linarith

/-- **Exact Chord-Axis Fixpoint Law:** Rotating any vector parallel to the unit chord axis `n`
(`v = s • n`) by `axisRotor n α` leaves `v` identically fixed. -/
theorem quatAct3_axisRotor_axis_fixed (n : Fin 3 → ℝ) (α s : ℝ) (hn : sqNorm3 n = 1) :
    quatAct3 (axisRotor n α) (fun k => s * n k) = fun k => s * n k := by
  have h1 : n 0 ^ 2 + n 1 ^ 2 + n 2 ^ 2 = 1 := by
    rwa [sqNorm3_expand3] at hn
  have hsc : Real.cos (α / 2) ^ 2 + Real.sin (α / 2) ^ 2 = 1 := by
    linarith [Real.sin_sq_add_cos_sq (α / 2)]
  funext k
  fin_cases k
  · simp [quatAct3, quatVec3, quatEmbed3, axisRotor]
    trans (s * n 0 * (Real.cos (α / 2) ^ 2 + Real.sin (α / 2) ^ 2 * (n 0 ^ 2 + n 1 ^ 2 + n 2 ^ 2)))
    · ring
    · rw [h1, mul_one, hsc, mul_one]
  · simp [quatAct3, quatVec3, quatEmbed3, axisRotor]
    trans (s * n 1 * (Real.cos (α / 2) ^ 2 + Real.sin (α / 2) ^ 2 * (n 0 ^ 2 + n 1 ^ 2 + n 2 ^ 2)))
    · ring
    · rw [h1, mul_one, hsc, mul_one]
  · simp [quatAct3, quatVec3, quatEmbed3, axisRotor]
    trans (s * n 2 * (Real.cos (α / 2) ^ 2 + Real.sin (α / 2) ^ 2 * (n 0 ^ 2 + n 1 ^ 2 + n 2 ^ 2)))
    · ring
    · rw [h1, mul_one, hsc, mul_one]

/-- **Chordal Crankshaft Block Move** on a chain `R : Fin N → (Fin 3 → ℝ)`:
rotates strictly interior residues `i₀ < m < i₁` by `axisRotor n α` around the lower anchor
`R i₀`, leaving both anchors (`i₀, i₁`) and all exterior residues (`m ≤ i₀ ∨ i₁ ≤ m`) fixed. -/
def crankshaftBlockMove {N : ℕ} (R : Fin N → (Fin 3 → ℝ)) (i₀ i₁ : Fin N)
    (n : Fin 3 → ℝ) (α : ℝ) (m : Fin N) : Fin 3 → ℝ :=
  if i₀ < m ∧ m < i₁ then
    fun k => R i₀ k + quatAct3 (axisRotor n α) (fun j => R m j - R i₀ j) k
  else
    R m

/-- Exact Metropolis–Hastings acceptance probability for inverse temperature `β` and energy
change `E_new - E_old`. -/
def mhAccept (β E_old E_new : ℝ) : ℝ :=
  min 1 (Real.exp (-β * (E_new - E_old)))

/-- Exact two-replica parallel-tempering swap acceptance probability for cold inverse temperature
`β_c` and hot inverse temperature `β_h` (`log acc = min 0 ((β_c - β_h) * (E_c - E_h))`). -/
def ptSwapAccept (β_c β_h E_c E_h : ℝ) : ℝ :=
  min 1 (Real.exp ((β_c - β_h) * (E_c - E_h)))

/-- Exact Metropolis–Hastings detailed balance for any symmetric proposal kernel `q x y = q y x`. -/
theorem mh_detailed_balance (β E_x E_y q_xy : ℝ) :
    Real.exp (-β * E_x) * (q_xy * mhAccept β E_x E_y) =
      Real.exp (-β * E_y) * (q_xy * mhAccept β E_y E_x) := by
  unfold mhAccept
  rcases le_total 0 (-β * (E_y - E_x)) with hpos | hneg
  · have hexp1 : 1 ≤ Real.exp (-β * (E_y - E_x)) := Real.one_le_exp hpos
    have hexp2 : Real.exp (-β * (E_x - E_y)) ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
    rw [min_eq_left hexp1, min_eq_right hexp2]
    have hmul : Real.exp (-β * E_y) * Real.exp (-β * (E_x - E_y)) = Real.exp (-β * E_x) := by
      rw [← Real.exp_add]; congr 1; ring
    calc
      Real.exp (-β * E_x) * (q_xy * 1) = q_xy * Real.exp (-β * E_x) := by ring
      _ = q_xy * (Real.exp (-β * E_y) * Real.exp (-β * (E_x - E_y))) := by rw [hmul]
      _ = Real.exp (-β * E_y) * (q_xy * Real.exp (-β * (E_x - E_y))) := by ring
  · have hexp1 : Real.exp (-β * (E_y - E_x)) ≤ 1 := Real.exp_le_one_iff.mpr hneg
    have hexp2 : 1 ≤ Real.exp (-β * (E_x - E_y)) := Real.one_le_exp (by linarith)
    rw [min_eq_right hexp1, min_eq_left hexp2]
    have hmul : Real.exp (-β * E_x) * Real.exp (-β * (E_y - E_x)) = Real.exp (-β * E_y) := by
      rw [← Real.exp_add]; congr 1; ring
    calc
      Real.exp (-β * E_x) * (q_xy * Real.exp (-β * (E_y - E_x)))
          = q_xy * (Real.exp (-β * E_x) * Real.exp (-β * (E_y - E_x))) := by ring
      _ = q_xy * Real.exp (-β * E_y) := by rw [hmul]
      _ = Real.exp (-β * E_y) * (q_xy * 1) := by ring

/-- Exact two-replica parallel-tempering detailed balance under `ptSwapAccept β_c β_h E_c E_h`:
The forward and reverse Boltzmann fluxes agree after weighting each by its swap acceptance
probability. The swap is accepted with probability one if `β_h < β_c` and `E_h ≤ E_c`. -/
theorem pt_swap_detailed_balance (β_c β_h E_c E_h : ℝ) :
    Real.exp (-β_c * E_c - β_h * E_h) * ptSwapAccept β_c β_h E_c E_h =
      Real.exp (-β_c * E_h - β_h * E_c) * ptSwapAccept β_c β_h E_h E_c ∧
    (β_h < β_c → E_h ≤ E_c → ptSwapAccept β_c β_h E_c E_h = 1) := by
  unfold ptSwapAccept
  constructor
  · rcases le_total 0 ((β_c - β_h) * (E_c - E_h)) with hpos | hneg
    · have hexp1 : 1 ≤ Real.exp ((β_c - β_h) * (E_c - E_h)) := Real.one_le_exp hpos
      have hexp2 : Real.exp ((β_c - β_h) * (E_h - E_c)) ≤ 1 :=
        Real.exp_le_one_iff.mpr (by nlinarith)
      rw [min_eq_left hexp1, min_eq_right hexp2, mul_one, ← Real.exp_add]
      congr 1; ring
    · have hexp1 : Real.exp ((β_c - β_h) * (E_c - E_h)) ≤ 1 := Real.exp_le_one_iff.mpr hneg
      have hexp2 : 1 ≤ Real.exp ((β_c - β_h) * (E_h - E_c)) :=
        Real.one_le_exp (by nlinarith)
      rw [min_eq_right hexp1, min_eq_left hexp2, mul_one, ← Real.exp_add]
      congr 1; ring
  · intro hβ hE
    have hnn : 0 ≤ (β_c - β_h) * (E_c - E_h) := mul_nonneg (by linarith) (by linarith)
    exact min_eq_left (Real.one_le_exp hnn)

/-- **PART 1 HEADLINE THEOREM (`root := .mathematics`, `rung := 3`):**
For any polypeptide chain `R : Fin N → (Fin 3 → ℝ)`, anchor indices `i₀ < i₁`, unit chord axis
`n` (`‖n‖² = 1`) parallel to `R i₁ - R i₀ = L • n`, and crankshaft angle `α ∈ ℝ`:
1. `axisRotor n α ∈ Spin(3)` (`normSq = 1`) and fixes the chord displacement (`R i₀ + R_α(R i₁ - R i₀) = R i₁`);
2. Every exterior and anchor site (`m ≤ i₀ ∨ i₁ ≤ m`) is **strictly fixed** (zero downstream lever arm);
3. Every pairwise squared distance between interior sites, and between any interior site and either
   anchor (`i₀` or `i₁`), is **identically preserved** (exact rigid block motion + exact anchor bond lengths);
4. Symmetric block Metropolis–Hastings proposals and two-replica parallel-tempering swaps obey
   exact Boltzmann detailed balance. -/
theorem chordal_crankshaft_zero_lever_arm_and_detailed_balance
    {N : ℕ} (R : Fin N → (Fin 3 → ℝ)) (i₀ i₁ : Fin N)
    (n : Fin 3 → ℝ) (L α : ℝ)
    (hn : sqNorm3 n = 1)
    (hchord : (fun k => R i₁ k - R i₀ k) = fun k => L * n k) :
    Quaternion.normSq (axisRotor n α) = 1 ∧
    (fun k => R i₀ k + quatAct3 (axisRotor n α) (fun j => R i₁ j - R i₀ j) k) = R i₁ ∧
    (∀ m : Fin N, m ≤ i₀ ∨ i₁ ≤ m → crankshaftBlockMove R i₀ i₁ n α m = R m) ∧
    (∀ m₁ m₂ : Fin N, (i₀ < m₁ ∧ m₁ < i₁) → (i₀ < m₂ ∧ m₂ < i₁) →
      sqDist3 (crankshaftBlockMove R i₀ i₁ n α m₁) (crankshaftBlockMove R i₀ i₁ n α m₂) =
        sqDist3 (R m₁) (R m₂)) ∧
    (∀ m : Fin N, (i₀ < m ∧ m < i₁) →
      sqDist3 (crankshaftBlockMove R i₀ i₁ n α m) (crankshaftBlockMove R i₀ i₁ n α i₀) =
        sqDist3 (R m) (R i₀) ∧
      sqDist3 (crankshaftBlockMove R i₀ i₁ n α m) (crankshaftBlockMove R i₀ i₁ n α i₁) =
        sqDist3 (R m) (R i₁)) ∧
    (∀ β E_x E_y q_xy : ℝ,
      Real.exp (-β * E_x) * (q_xy * mhAccept β E_x E_y) =
        Real.exp (-β * E_y) * (q_xy * mhAccept β E_y E_x)) ∧
    (∀ β_c β_h E_c E_h : ℝ,
      Real.exp (-β_c * E_c - β_h * E_h) * ptSwapAccept β_c β_h E_c E_h =
        Real.exp (-β_c * E_h - β_h * E_c) * ptSwapAccept β_c β_h E_h E_c ∧
      (β_h < β_c → E_h ≤ E_c → ptSwapAccept β_c β_h E_c E_h = 1)) := by
  have hq : Quaternion.normSq (axisRotor n α) = 1 := axisRotor_normSq n α hn
  have hfix : (fun k => R i₀ k + quatAct3 (axisRotor n α) (fun j => R i₁ j - R i₀ j) k) = R i₁ := by
    rw [hchord, quatAct3_axisRotor_axis_fixed n α L hn]
    funext k
    have hk := congrFun hchord k
    linarith
  have hext : ∀ m : Fin N, m ≤ i₀ ∨ i₁ ≤ m → crankshaftBlockMove R i₀ i₁ n α m = R m := by
    intro m hm
    unfold crankshaftBlockMove
    have hnot : ¬ (i₀ < m ∧ m < i₁) := by
      rintro ⟨h1, h2⟩
      rcases hm with hle | hge
      · exact not_lt.mpr hle h1
      · exact not_lt.mpr hge h2
    simp [hnot]
  refine ⟨hq, hfix, hext, ?_, ?_, mh_detailed_balance, pt_swap_detailed_balance⟩
  · intro m₁ m₂ hm₁ hm₂
    unfold crankshaftBlockMove
    simp only [hm₁, hm₂, and_self, ↓reduceIte]
    have hdiff : (fun k =>
        (R i₀ k + quatAct3 (axisRotor n α) (fun j => R m₁ j - R i₀ j) k) -
        (R i₀ k + quatAct3 (axisRotor n α) (fun j => R m₂ j - R i₀ j) k)) =
        quatAct3 (axisRotor n α) (fun j => R m₁ j - R m₂ j) := by
      have hsub := quatAct3_sub (axisRotor n α) (fun j => R m₁ j - R i₀ j) (fun j => R m₂ j - R i₀ j)
      have harg : (fun j => (R m₁ j - R i₀ j) - (R m₂ j - R i₀ j)) = (fun j => R m₁ j - R m₂ j) := by
        funext j; ring
      rw [harg] at hsub
      rw [hsub]
      funext k; ring
    have h1 : sqDist3 (fun k => R i₀ k + quatAct3 (axisRotor n α) (fun j => R m₁ j - R i₀ j) k)
        (fun k => R i₀ k + quatAct3 (axisRotor n α) (fun j => R m₂ j - R i₀ j) k) =
        sqNorm3 (quatAct3 (axisRotor n α) (fun j => R m₁ j - R m₂ j)) := by
      rw [← hdiff, sqDist3_expand3, sqNorm3_expand3]
    have h2 : sqDist3 (R m₁) (R m₂) = sqNorm3 (fun j => R m₁ j - R m₂ j) := by
      rw [sqDist3_expand3, sqNorm3_expand3]
    rw [h1, h2, quatAct3_sqNorm3, hq]; ring
  · intro m hm
    have hi₀ : crankshaftBlockMove R i₀ i₁ n α i₀ = R i₀ := hext i₀ (Or.inl le_rfl)
    have hi₁ : crankshaftBlockMove R i₀ i₁ n α i₁ = R i₁ := hext i₁ (Or.inr le_rfl)
    rw [hi₀, hi₁]
    unfold crankshaftBlockMove
    simp only [hm, and_self, ↓reduceIte]
    constructor
    · have h1 : sqDist3 (fun k => R i₀ k + quatAct3 (axisRotor n α) (fun j => R m j - R i₀ j) k) (R i₀) =
          sqNorm3 (quatAct3 (axisRotor n α) (fun j => R m j - R i₀ j)) := by
        rw [sqDist3_expand3, sqNorm3_expand3]; ring
      have h2 : sqDist3 (R m) (R i₀) = sqNorm3 (fun j => R m j - R i₀ j) := by
        rw [sqDist3_expand3, sqNorm3_expand3]
      rw [h1, h2, quatAct3_sqNorm3, hq]; ring
    · have hdiff : (fun k =>
          (R i₀ k + quatAct3 (axisRotor n α) (fun j => R m j - R i₀ j) k) - R i₁ k) =
          quatAct3 (axisRotor n α) (fun j => R m j - R i₁ j) := by
        have hsub := quatAct3_sub (axisRotor n α) (fun j => R m j - R i₀ j) (fun j => R i₁ j - R i₀ j)
        have harg : (fun j => (R m j - R i₀ j) - (R i₁ j - R i₀ j)) = (fun j => R m j - R i₁ j) := by
          funext j; ring
        rw [harg] at hsub
        rw [hsub]
        funext k
        have hfk := congrFun hfix k
        linarith
      have h1 : sqDist3 (fun k => R i₀ k + quatAct3 (axisRotor n α) (fun j => R m j - R i₀ j) k) (R i₁) =
          sqNorm3 (quatAct3 (axisRotor n α) (fun j => R m j - R i₁ j)) := by
        rw [← hdiff, sqDist3_expand3, sqNorm3_expand3]
      have h2 : sqDist3 (R m) (R i₁) = sqNorm3 (fun j => R m j - R i₁ j) := by
        rw [sqDist3_expand3, sqNorm3_expand3]
      rw [h1, h2, quatAct3_sqNorm3, hq]; ring

end ChordalCrankshaftAndDetailedBalance

/-! ##########################################################################################
    PART 2 — HIERARCHICAL `b = 2, 4` BLOCK PROJECTORS, MULTI-SCALE SPD PRECONDITIONER
             `M(w₂, w₄) = I + w₂ P₂ + w₄ P₄`, AND COUPLED MULTI-SCALE LIVING LYAPUNOV DESCENT
    ########################################################################################## -/

section MultiScalePreconditionerAndLyapunov

/-- Coordinates on a `4 B₄`-dimensional hierarchy indexed by `(superblock k : Fin B₄,
half-block a : Fin 2, local site j : Fin 2)`. -/
abbrev HierVec (B₄ : ℕ) := Fin B₄ → Fin 2 → Fin 2 → ℝ

/-- Euclidean inner product on `HierVec B₄`. -/
def hierDot {B₄ : ℕ} (x y : HierVec B₄) : ℝ :=
  ∑ k : Fin B₄, ∑ a : Fin 2, ∑ j : Fin 2, x k a j * y k a j

/-- Squared Euclidean norm on `HierVec B₄`. -/
def hierNormSq {B₄ : ℕ} (x : HierVec B₄) : ℝ :=
  hierDot x x

/-- Exact `b = 2` half-block orthogonal averaging projector `P₂`. -/
def projB2 {B₄ : ℕ} (x : HierVec B₄) : HierVec B₄ :=
  fun k a _j => (x k a 0 + x k a 1) / 2

/-- Exact `b = 4` superblock orthogonal averaging projector `P₄`. -/
def projB4 {B₄ : ℕ} (x : HierVec B₄) : HierVec B₄ :=
  fun k _a _j => (x k 0 0 + x k 0 1 + x k 1 0 + x k 1 1) / 4

/-- Multi-scale hierarchical block preconditioner `M(w₂, w₄) = I + w₂ P₂ + w₄ P₄`. -/
def multiScalePrecond {B₄ : ℕ} (w₂ w₄ : ℝ) (x : HierVec B₄) : HierVec B₄ :=
  fun k a j => x k a j + w₂ * projB2 x k a j + w₄ * projB4 x k a j

theorem hierNormSq_nonneg {B₄ : ℕ} (x : HierVec B₄) : 0 ≤ hierNormSq x := by
  unfold hierNormSq hierDot
  exact Finset.sum_nonneg (fun k _ => Finset.sum_nonneg (fun a _ =>
    Finset.sum_nonneg (fun j _ => mul_self_nonneg (x k a j))))

theorem hierNormSq_eq_zero_iff {B₄ : ℕ} (x : HierVec B₄) :
    hierNormSq x = 0 ↔ x = fun _ _ _ => 0 := by
  unfold hierNormSq hierDot
  constructor
  · intro h
    have h1 := (Finset.sum_eq_zero_iff_of_nonneg (fun k _ =>
      Finset.sum_nonneg (fun a _ => Finset.sum_nonneg (fun j _ => mul_self_nonneg (x k a j))))).mp h
    funext k a j
    have h2 := (Finset.sum_eq_zero_iff_of_nonneg (fun a _ =>
      Finset.sum_nonneg (fun j _ => mul_self_nonneg (x k a j)))).mp (h1 k (Finset.mem_univ k))
    have h3 := (Finset.sum_eq_zero_iff_of_nonneg (fun j _ =>
      mul_self_nonneg (x k a j))).mp (h2 a (Finset.mem_univ a))
    exact mul_self_eq_zero.mp (h3 j (Finset.mem_univ j))
  · rintro rfl
    simp

/-- Exact algebraic identities of the nested `b = 2, 4` projectors: symmetry, idempotence,
nesting `P₄ ∘ P₂ = P₂ ∘ P₄ = P₄`, and exact 3-scale Pythagoras & SPD spectral decomposition. -/
theorem hier_projectors_and_precond_algebra {B₄ : ℕ} (w₂ w₄ : ℝ) (x y : HierVec B₄) :
    projB2 (projB2 x) = projB2 x ∧
    projB4 (projB4 x) = projB4 x ∧
    projB4 (projB2 x) = projB4 x ∧
    projB2 (projB4 x) = projB4 x ∧
    hierDot x (projB2 y) = hierDot (projB2 x) y ∧
    hierDot x (projB4 y) = hierDot (projB4 x) y ∧
    hierNormSq x =
      hierNormSq (projB4 x) +
      hierNormSq (fun k a j => projB2 x k a j - projB4 x k a j) +
      hierNormSq (fun k a j => x k a j - projB2 x k a j) ∧
    hierDot x (multiScalePrecond w₂ w₄ x) =
      hierNormSq x + w₂ * hierNormSq (projB2 x) + w₄ * hierNormSq (projB4 x) ∧
    hierDot x (multiScalePrecond w₂ w₄ x) =
      (1 + w₂ + w₄) * hierNormSq (projB4 x) +
      (1 + w₂) * hierNormSq (fun k a j => projB2 x k a j - projB4 x k a j) +
      hierNormSq (fun k a j => x k a j - projB2 x k a j) := by
  have hP2_idem : projB2 (projB2 x) = projB2 x := by
    funext k a j; simp only [projB2]; ring
  have hP4_idem : projB4 (projB4 x) = projB4 x := by
    funext k a j; simp only [projB4]; ring
  have hP4P2 : projB4 (projB2 x) = projB4 x := by
    funext k a j; simp only [projB4, projB2]; ring
  have hP2P4 : projB2 (projB4 x) = projB4 x := by
    funext k a j; simp only [projB4, projB2]; ring
  have hP2_sym : hierDot x (projB2 y) = hierDot (projB2 x) y := by
    unfold hierDot projB2
    refine Finset.sum_congr rfl (fun k _ => Finset.sum_congr rfl (fun a _ => ?_))
    simp [Fin.sum_univ_two]; ring
  have hP4_sym : hierDot x (projB4 y) = hierDot (projB4 x) y := by
    unfold hierDot projB4
    refine Finset.sum_congr rfl (fun k _ => ?_)
    simp [Fin.sum_univ_two]; ring
  have hP2_sq : hierDot x (projB2 x) = hierNormSq (projB2 x) := by
    unfold hierNormSq hierDot projB2
    refine Finset.sum_congr rfl (fun k _ => Finset.sum_congr rfl (fun a _ => ?_))
    simp [Fin.sum_univ_two]; ring
  have hP4_sq : hierDot x (projB4 x) = hierNormSq (projB4 x) := by
    unfold hierNormSq hierDot projB4
    refine Finset.sum_congr rfl (fun k _ => ?_)
    simp [Fin.sum_univ_two]; ring
  have hpyth : hierNormSq x =
      hierNormSq (projB4 x) +
      hierNormSq (fun k a j => projB2 x k a j - projB4 x k a j) +
      hierNormSq (fun k a j => x k a j - projB2 x k a j) := by
    unfold hierNormSq hierDot projB2 projB4
    rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl (fun k _ => ?_)
    simp [Fin.sum_univ_two]; ring
  have hquad1 : hierDot x (multiScalePrecond w₂ w₄ x) =
      hierNormSq x + w₂ * hierNormSq (projB2 x) + w₄ * hierNormSq (projB4 x) := by
    unfold hierNormSq hierDot multiScalePrecond projB2 projB4
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl (fun k _ => ?_)
    simp [Fin.sum_univ_two]; ring
  have hquad2 : hierDot x (multiScalePrecond w₂ w₄ x) =
      (1 + w₂ + w₄) * hierNormSq (projB4 x) +
      (1 + w₂) * hierNormSq (fun k a j => projB2 x k a j - projB4 x k a j) +
      hierNormSq (fun k a j => x k a j - projB2 x k a j) := by
    unfold hierNormSq hierDot multiScalePrecond projB2 projB4
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl (fun k _ => ?_)
    simp [Fin.sum_univ_two]; ring
  exact ⟨hP2_idem, hP4_idem, hP4P2, hP2P4, hP2_sym, hP4_sym, hpyth, hquad1, hquad2⟩

/-- Coupled multi-scale living polypeptide free energy `F(x, K)` on a `4 B₄`-dimensional
conformational coordinate hierarchy coupled to `M` living `U(1)` `CliffordCLR` contact edges. -/
def coupledMultiScaleFreeEnergy {B₄ M : ℕ}
    (U_geom : HierVec B₄ → ℝ)
    (Λ r_ext : Fin M → ℝ)
    (c_edge : Fin M → HierVec B₄ → ℝ)
    (x : HierVec B₄) (K : Fin M → ℝ) : ℝ :=
  U_geom x + ∑ e : Fin M, Λ e * edgeClrPotential (r_ext e) (c_edge e x) (K e)

/-- **PART 2 HEADLINE THEOREM (`root := .mathematics`, `rung := 3`):**
Under supplied trajectory directional-derivative hypotheses for `U_geom ∘ x` and `c_edge e ∘ x`
along the multi-scale SPD-preconditioned living flow
`dx = -μ • M(w₂, w₄) gTot` (`μ ≥ 0, w₂ ≥ 0, w₄ ≥ 0`) coupled to living `U(1)` `CliffordCLR`
`dK_e/dt = alignedCliffordCLR_U1 η_e r_e c_e(x(t)) K_e(t)`. Physical coordination is
positive. The formal identity also allows Lean's totalized division at `r_e = 0`.
1. **Exact Constructive `HasDerivAt` Dissipation Law:**
   `dF/dt = -μ (‖gTot‖² + w₂ ‖P₂ gTot‖² + w₄ ‖P₄ gTot‖²) - ∑_e (Λ_e / η_e) (dK_e/dt)² ≤ 0`;
2. **Strict Multi-Scale Amplification Over Single-Residue Flow (`w₂ = w₄ = 0`):**
   `dF/dt ≤ -μ ‖gTot‖² - ∑_e (Λ_e / η_e) (dK_e/dt)²`, with **strictly greater dissipation**
   whenever `0 < μ` and either `(0 < w₂ ∧ projB2 gTot ≠ 0)` or `(0 < w₄ ∧ projB4 gTot ≠ 0)`;
3. **Exact Eigenvalue Enhancement on Block-Coherent Gradients:**
   if `projB4 gTot = gTot`, conformational dissipation is amplified by the exact factor
   `1 + w₂ + w₄`; if `projB2 gTot = gTot` and `projB4 gTot = 0`, by `1 + w₂`. -/
theorem multiscale_spd_precond_living_lyapunov_descent
    {B₄ M : ℕ}
    (U_geom : HierVec B₄ → ℝ)
    (Λ η r_ext : Fin M → ℝ)
    (c_edge : Fin M → HierVec B₄ → ℝ)
    (x : ℝ → HierVec B₄) (K : ℝ → Fin M → ℝ)
    (gU : HierVec B₄) (gc : Fin M → HierVec B₄)
    (μ w₂ w₄ t : ℝ)
    (hμ : 0 ≤ μ) (hw₂ : 0 ≤ w₂) (hw₄ : 0 ≤ w₄)
    (hΛ : ∀ e : Fin M, 0 ≤ Λ e)
    (hη : ∀ e : Fin M, 0 < η e)
    (hK_deriv : ∀ e : Fin M,
      HasDerivAt (fun s => K s e)
        (alignedCliffordCLR_U1 (η e) (r_ext e) (c_edge e (x t)) (K t e)) t)
    (hU_deriv : HasDerivAt (fun s => U_geom (x s))
      (hierDot gU (fun k a j => -μ * multiScalePrecond w₂ w₄
        (fun k' a' j' => gU k' a' j' -
          ∑ e : Fin M, Λ e * Real.log (I0 (K t e)) * gc e k' a' j') k a j)) t)
    (hc_deriv : ∀ e : Fin M,
      HasDerivAt (fun s => c_edge e (x s))
        (hierDot (gc e) (fun k a j => -μ * multiScalePrecond w₂ w₄
          (fun k' a' j' => gU k' a' j' -
            ∑ e' : Fin M, Λ e' * Real.log (I0 (K t e')) * gc e' k' a' j') k a j)) t) :
    let gTot : HierVec B₄ := fun k a j =>
      gU k a j - ∑ e : Fin M, Λ e * Real.log (I0 (K t e)) * gc e k a j
    let dK : Fin M → ℝ := fun e =>
      alignedCliffordCLR_U1 (η e) (r_ext e) (c_edge e (x t)) (K t e)
    let diss_single : ℝ :=
      -μ * hierNormSq gTot - ∑ e : Fin M, (Λ e / η e) * (dK e) ^ 2
    let diss_multi : ℝ :=
      -μ * (hierNormSq gTot + w₂ * hierNormSq (projB2 gTot) + w₄ * hierNormSq (projB4 gTot)) -
        ∑ e : Fin M, (Λ e / η e) * (dK e) ^ 2
    HasDerivAt (fun s => coupledMultiScaleFreeEnergy U_geom Λ r_ext c_edge (x s) (K s))
      diss_multi t ∧
    diss_multi ≤ diss_single ∧
    diss_single ≤ 0 ∧
    (0 < μ →
      ((0 < w₂ ∧ projB2 gTot ≠ fun _ _ _ => 0) ∨ (0 < w₄ ∧ projB4 gTot ≠ fun _ _ _ => 0)) →
      diss_multi < diss_single) ∧
    (projB4 gTot = gTot →
      hierDot gTot (multiScalePrecond w₂ w₄ gTot) = (1 + w₂ + w₄) * hierNormSq gTot) ∧
    (projB2 gTot = gTot → projB4 gTot = (fun _ _ _ => 0) →
      hierDot gTot (multiScalePrecond w₂ w₄ gTot) = (1 + w₂) * hierNormSq gTot) := by
  dsimp only
  set gTot : HierVec B₄ := fun k a j =>
    gU k a j - ∑ e : Fin M, Λ e * Real.log (I0 (K t e)) * gc e k a j
  set dx : HierVec B₄ := fun k a j => -μ * multiScalePrecond w₂ w₄ gTot k a j
  set dK : Fin M → ℝ := fun e =>
    alignedCliffordCLR_U1 (η e) (r_ext e) (c_edge e (x t)) (K t e)
  have hedge_deriv : ∀ e : Fin M,
      HasDerivAt (fun s => Λ e * edgeClrPotential (r_ext e) (c_edge e (x s)) (K s e))
        (Λ e * (-(Real.log (I0 (K t e)) * hierDot (gc e) dx)) - (Λ e / η e) * (dK e) ^ 2) t := by
    intro e
    have hK_sq : HasDerivAt (fun s => (K s e) ^ 2 / r_ext e)
        (2 * K t e * dK e / r_ext e) t := by
      have hsq := (hK_deriv e).pow 2
      have hdiv := hsq.div_const (r_ext e)
      convert hdiv using 1; ring
    have hlogK : HasDerivAt (fun s => Real.log (I0 (K s e))) (R0 (K t e) * dK e) t := by
      simpa [Function.comp_def] using (hasDerivAt_log_I0 (K t e)).comp t (hK_deriv e)
    have hprod := (hc_deriv e).mul hlogK
    have hsub := hK_sq.sub hprod
    have hmul := hsub.const_mul (Λ e)
    convert hmul using 1
    have hη_ne : η e ≠ 0 := (hη e).ne'
    have hclr_id : dK e = η e * (c_edge e (x t) * R0 (K t e) - 2 * K t e / r_ext e) := by
      simp only [dK, alignedCliffordCLR_U1, R_U1_eq_R0]
    rw [hclr_id]
    field_simp [hη_ne]
    ring
  have hsum_deriv : HasDerivAt
      (fun s => ∑ e : Fin M, Λ e * edgeClrPotential (r_ext e) (c_edge e (x s)) (K s e))
      (∑ e : Fin M,
        (Λ e * (-(Real.log (I0 (K t e)) * hierDot (gc e) dx)) - (Λ e / η e) * (dK e) ^ 2)) t :=
    HasDerivAt.fun_sum (fun e _ => hedge_deriv e)
  have htot := hU_deriv.add hsum_deriv
  have hdot_combine :
      hierDot gU dx + ∑ e : Fin M, Λ e * (-(Real.log (I0 (K t e)) * hierDot (gc e) dx)) =
      hierDot gTot dx := by
    unfold hierDot gTot
    have hswap :
        ∑ e : Fin M, Λ e * (-(Real.log (I0 (K t e)) *
            ∑ k : Fin B₄, ∑ a : Fin 2, ∑ j : Fin 2, gc e k a j * dx k a j)) =
        -(∑ k : Fin B₄, ∑ a : Fin 2, ∑ j : Fin 2,
            (∑ e : Fin M, Λ e * Real.log (I0 (K t e)) * gc e k a j) * dx k a j) := by
      have h1 : ∀ e : Fin M,
          Λ e * (-(Real.log (I0 (K t e)) *
            ∑ k : Fin B₄, ∑ a : Fin 2, ∑ j : Fin 2, gc e k a j * dx k a j)) =
          -(∑ k : Fin B₄, ∑ a : Fin 2, ∑ j : Fin 2,
            (Λ e * Real.log (I0 (K t e)) * gc e k a j) * dx k a j) := by
        intro e
        rw [mul_neg]
        congr 1
        rw [← mul_assoc, Finset.mul_sum]
        refine Finset.sum_congr rfl (fun k _ => ?_)
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl (fun a _ => ?_)
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl (fun j _ => by ring)
      simp_rw [h1, Finset.sum_neg_distrib]
      congr 1
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl (fun k _ => ?_)
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl (fun a _ => ?_)
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl (fun j _ => ?_)
      rw [Finset.sum_mul]
    rw [hswap]
    rw [← sub_eq_add_neg, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl (fun k _ => ?_)
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl (fun a _ => ?_)
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl (fun j _ => by ring)
  have hdx_eval :
      hierDot gTot dx =
      -μ * (hierNormSq gTot + w₂ * hierNormSq (projB2 gTot) + w₄ * hierNormSq (projB4 gTot)) := by
    have hscal : hierDot gTot dx = -μ * hierDot gTot (multiScalePrecond w₂ w₄ gTot) := by
      unfold hierDot dx
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl (fun k _ => ?_)
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl (fun a _ => ?_)
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl (fun j _ => by ring)
    rw [hscal, (hier_projectors_and_precond_algebra w₂ w₄ gTot gTot).2.2.2.2.2.2.2.1]
  have halg_tot :
      hierDot gU dx + ∑ e : Fin M,
        (Λ e * (-(Real.log (I0 (K t e)) * hierDot (gc e) dx)) - (Λ e / η e) * (dK e) ^ 2) =
      -μ * (hierNormSq gTot + w₂ * hierNormSq (projB2 gTot) + w₄ * hierNormSq (projB4 gTot)) -
        ∑ e : Fin M, (Λ e / η e) * (dK e) ^ 2 := by
    rw [Finset.sum_sub_distrib, ← add_sub_assoc, hdot_combine, hdx_eval]
  have hderiv : HasDerivAt (fun s => coupledMultiScaleFreeEnergy U_geom Λ r_ext c_edge (x s) (K s))
      (-μ * (hierNormSq gTot + w₂ * hierNormSq (projB2 gTot) + w₄ * hierNormSq (projB4 gTot)) -
        ∑ e : Fin M, (Λ e / η e) * (dK e) ^ 2) t := by
    unfold coupledMultiScaleFreeEnergy
    rw [← halg_tot]
    exact htot
  have hnn_b2 : 0 ≤ w₂ * hierNormSq (projB2 gTot) := mul_nonneg hw₂ (hierNormSq_nonneg _)
  have hnn_b4 : 0 ≤ w₄ * hierNormSq (projB4 gTot) := mul_nonneg hw₄ (hierNormSq_nonneg _)
  have hnn_clr : 0 ≤ ∑ e : Fin M, (Λ e / η e) * (dK e) ^ 2 :=
    Finset.sum_nonneg (fun e _ => mul_nonneg (div_nonneg (hΛ e) (hη e).le) (sq_nonneg _))
  have hnn_g : 0 ≤ μ * hierNormSq gTot := mul_nonneg hμ (hierNormSq_nonneg _)
  refine ⟨hderiv, ?_, ?_, ?_, ?_, ?_⟩
  · have : 0 ≤ μ * (w₂ * hierNormSq (projB2 gTot) + w₄ * hierNormSq (projB4 gTot)) :=
      mul_nonneg hμ (add_nonneg hnn_b2 hnn_b4)
    linarith
  · linarith
  · intro hμp hact
    have hpos_extra : 0 < w₂ * hierNormSq (projB2 gTot) + w₄ * hierNormSq (projB4 gTot) := by
      rcases hact with ⟨hw2p, hne2⟩ | ⟨hw4p, hne4⟩
      · have hsqp : 0 < hierNormSq (projB2 gTot) :=
          lt_of_le_of_ne (hierNormSq_nonneg _) (Ne.symm (mt (hierNormSq_eq_zero_iff _).mp hne2))
        linarith [mul_pos hw2p hsqp, hnn_b4]
      · have hsqp : 0 < hierNormSq (projB4 gTot) :=
          lt_of_le_of_ne (hierNormSq_nonneg _) (Ne.symm (mt (hierNormSq_eq_zero_iff _).mp hne4))
        linarith [mul_pos hw4p hsqp, hnn_b2]
    have hmul : 0 < μ * (w₂ * hierNormSq (projB2 gTot) + w₄ * hierNormSq (projB4 gTot)) :=
      mul_pos hμp hpos_extra
    linarith
  · intro h4
    have h2 : projB2 gTot = gTot := by
      rw [← h4]; exact (hier_projectors_and_precond_algebra w₂ w₄ gTot gTot).2.2.2.1
    rw [(hier_projectors_and_precond_algebra w₂ w₄ gTot gTot).2.2.2.2.2.2.2.1, h2, h4]; ring
  · intro h2 h4
    have h4sq : hierNormSq (projB4 gTot) = 0 := by
      rw [h4]; exact (hierNormSq_eq_zero_iff _).mpr rfl
    rw [(hier_projectors_and_precond_algebra w₂ w₄ gTot gTot).2.2.2.2.2.2.2.1, h2, h4sq]; ring

end MultiScalePreconditionerAndLyapunov

/-! ##########################################################################################
    PART 3 — COHERENT `b`-BLOCK NUCLEATION SPEEDUP & MULTI-SCALE COLLECTIVE RELAXATION BOUNDS
    ########################################################################################## -/

section NucleationAndRelaxationSpeedup

/-- Exact solution of a linear exponential decay ODE `E'(t) = -α E(t)`:
`E(T) = E(0) * exp(-α * T)`. -/
private lemma linear_exp_decay_exact (E : ℝ → ℝ) (α T : ℝ)
    (hE : ∀ t, HasDerivAt E (-α * E t) t) :
    E T = E 0 * Real.exp (-α * T) := by
  let g : ℝ → ℝ := fun t => E t * Real.exp (α * t)
  have hg : ∀ t, HasDerivAt g 0 t := by
    intro t
    have hexp : HasDerivAt (fun s => Real.exp (α * s)) (Real.exp (α * t) * α) t := by
      have h1 := ((hasDerivAt_id t).const_mul α).exp
      simpa [mul_one] using h1
    have h1 := (hE t).mul hexp
    convert h1 using 1; ring
  have hconst : g T = g 0 := is_const_of_deriv_eq_zero (fun t => (hg t).differentiableAt)
    (fun t => (hg t).deriv) T 0
  dsimp only [g] at hconst
  simp only [mul_zero, Real.exp_zero, mul_one] at hconst
  have hpos : Real.exp (α * T) ≠ 0 := (Real.exp_pos _).ne'
  calc
    E T = (E T * Real.exp (α * T)) * Real.exp (-α * T) := by
      rw [mul_assoc, ← Real.exp_add]
      have : α * T + -α * T = 0 := by ring
      rw [this, Real.exp_zero, mul_one]
    _ = E 0 * Real.exp (-α * T) := by rw [hconst]

/-- **PART 3 HEADLINE THEOREM (`root := .mathematics`, `rung := 3`):**
Proves the two quantitative multi-scale speedup laws and pairs them cleanly with Module 99's
subcritical living trap-barrier collapse:
1. **Coherent `b`-Block Motif Nucleation Speedup:** For per-residue target basin probability
   `p ∈ (0, 1)` and block size `b ≥ 2`, coherent `b`-block nucleation beats independent
   single-residue nucleation by the exact factor `p / p^b = (1 / p)^(b - 1) > 1`
   (specifically `1/p` for `b = 2` and `(1/p)³` for `b = 4`);
2. **Multi-Scale Preconditioned Collective-Mode Relaxation Speedup:** Along any `b = 4`-coherent
   mode (`μ > 0, κ > 0, w₂ ≥ 0, w₄ ≥ 0`), `E_multi'(t) = -2 μ (1 + w₂ + w₄) κ E_multi(t)` yields
   `E_multi(T) = E_multi(0) exp(-2 μ (1 + w₂ + w₄) κ T)` vs. single-residue
   `E_single(T) = E_single(0) exp(-2 μ κ T)`, giving exact strict residual-energy suppression
   `E_multi(T) < E_single(T)` with ratio `exp(-2 μ (w₂ + w₄) κ T) < 1` whenever `E(0) > 0, T > 0,
   w₂ + w₄ > 0`;
3. **Joint Pairing with Module 99 Subcritical Living Trap-Barrier Collapse:** Under constant
   subcritical alignment `0 ≤ c, c * r < 4`, positive living trajectories simultaneously drive
   `0 ≤ contactUnpinBarrier Λ c (K T) ≤ (Λ c / 4) K(0)² exp(-2 γ_trap T) → 0`. -/
theorem multiscale_nucleation_and_relaxation_speedup_bounds
    (p : ℝ) (hp0 : 0 < p) (hp1 : p < 1)
    (b : ℕ) (hb : 2 ≤ b)
    (μ κ w₂ w₄ : ℝ) (hμ : 0 < μ) (hκ : 0 < κ)
    (η r Λ c : ℝ) (hη : 0 < η) (hr : 0 < r) (hΛ : 0 < Λ)
    (hc0 : 0 ≤ c) (hc_sub : c * r < 4) :
    (p ^ b < p ∧
      p / p ^ b = (1 / p) ^ (b - 1) ∧
      1 < (1 / p) ^ (b - 1) ∧
      p / p ^ 2 = 1 / p ∧
      p / p ^ 4 = (1 / p) ^ 3) ∧
    (∀ (E_m E_s : ℝ → ℝ) (T : ℝ),
      (∀ t, HasDerivAt E_m (-2 * μ * (1 + w₂ + w₄) * κ * E_m t) t) →
      (∀ t, HasDerivAt E_s (-2 * μ * κ * E_s t) t) →
      E_m T = E_m 0 * Real.exp (-2 * μ * (1 + w₂ + w₄) * κ * T) ∧
      E_s T = E_s 0 * Real.exp (-2 * μ * κ * T) ∧
      (0 < E_m 0 → E_m 0 = E_s 0 → 0 < T → 0 < w₂ + w₄ →
        E_m T / E_s T = Real.exp (-2 * μ * (w₂ + w₄) * κ * T) ∧
        Real.exp (-2 * μ * (w₂ + w₄) * κ * T) < 1 ∧
        E_m T < E_s T)) ∧
    (0 < subcriticalDecayRate η r c ∧
      ∀ (K : ℝ → ℝ) (T : ℝ), 0 ≤ T →
        (∀ t ∈ Set.Icc 0 T, 0 < K t) →
        (∀ t ∈ Set.Icc 0 T, HasDerivAt K (alignedCliffordCLR_U1 η r c (K t)) t) →
        0 ≤ contactUnpinBarrier Λ c (K T) ∧
        contactUnpinBarrier Λ c (K T) ≤
          (Λ * c / 4) * K 0 ^ 2 * Real.exp (-2 * subcriticalDecayRate η r c * T)) := by
  have hp_ne : p ≠ 0 := hp0.ne'
  have h1p_gt1 : 1 < 1 / p := (one_lt_div hp0).mpr hp1
  have hbm1_pos : 0 < b - 1 := by omega
  have hpow_eq : p ^ b = p * p ^ (b - 1) := by
    have : b = (b - 1) + 1 := by omega
    conv_lhs => rw [this, pow_succ']
  have hpow_lt : p ^ (b - 1) < 1 := pow_lt_one₀ hp0.le hp1 hbm1_pos.ne'
  have hpb_lt : p ^ b < p := by
    rw [hpow_eq]; nlinarith
  have hratio : p / p ^ b = (1 / p) ^ (b - 1) := by
    rw [hpow_eq, div_pow, one_pow]
    field_simp [hp_ne]
  have hspeed_gt1 : 1 < (1 / p) ^ (b - 1) := one_lt_pow₀ h1p_gt1 hbm1_pos.ne'
  have hr2 : p / p ^ 2 = 1 / p := by field_simp [hp_ne]
  have hr4 : p / p ^ 4 = (1 / p) ^ 3 := by field_simp [hp_ne]
  have htrap := living_kinetic_trap_annealing_law hη hr hΛ hc0 hc_sub
  refine ⟨⟨hpb_lt, hratio, hspeed_gt1, hr2, hr4⟩, ?_, ⟨htrap.1, fun K T hT hKp hKd => ⟨(htrap.2.1 K T hT hKp hKd).2.1, (htrap.2.1 K T hT hKp hKd).2.2⟩⟩⟩
  intro E_m E_s T hEm hEs
  have hm := linear_exp_decay_exact E_m (2 * μ * (1 + w₂ + w₄) * κ) T (by
    intro t; simpa [neg_mul] using hEm t)
  have hs := linear_exp_decay_exact E_s (2 * μ * κ) T (by
    intro t; simpa [neg_mul] using hEs t)
  have hm' : E_m T = E_m 0 * Real.exp (-2 * μ * (1 + w₂ + w₄) * κ * T) := by
    simpa [neg_mul] using hm
  have hs' : E_s T = E_s 0 * Real.exp (-2 * μ * κ * T) := by
    simpa [neg_mul] using hs
  refine ⟨hm', hs', ?_⟩
  intro hE0 hEq hT hw_pos
  have hEs_pos : 0 < E_s T := by
    rw [hs', ← hEq]; exact mul_pos hE0 (Real.exp_pos _)
  have hdiv : E_m T / E_s T = Real.exp (-2 * μ * (w₂ + w₄) * κ * T) := by
    rw [hm', hs', ← hEq, mul_div_mul_left _ _ hE0.ne', ← Real.exp_sub]
    congr 1; ring
  have hneg_exp : -2 * μ * (w₂ + w₄) * κ * T < 0 := by
    have : 0 < 2 * μ * (w₂ + w₄) * κ * T := by positivity
    linarith
  have hlt1 : Real.exp (-2 * μ * (w₂ + w₄) * κ * T) < 1 := Real.exp_lt_one_iff.mpr hneg_exp
  have hEm_lt : E_m T < E_s T := by
    have := (div_lt_one hEs_pos).mp (hdiv.trans_lt hlt1)
    exact this
  exact ⟨hdiv, hlt1, hEm_lt⟩

end NucleationAndRelaxationSpeedup

/-! ##########################################################################################
    PART 4 — STRICTLY IRREDUCIBLE `MultiScaleLivingFoldingPackage` SUBSTRATE BRIDGE (`rung := 3`)
             & CANONICAL NON-VACUOUS INSTANTIATION
    ########################################################################################## -/

section MultiScaleFoldingSubstrateBridge

/-- Strictly irreducible Rung-3.1 multi-scale EFT-interface package layering four positive
multi-scale hyperparameters `(w₂, w₄, p_motif, κ_mode)` and five proof fields over any inherited
Rung 0 -> Rung 3.0 chain `(S, P, N_nuc, A, C, F)`. Every field is strictly used by
`canonical_multiscale_living_folding_substrate_bridge`. -/
structure MultiScaleLivingFoldingPackage
    {S : SubstrateSpec}
    {P : LivingSolitonEmergencePackage S}
    {N_nuc : LivingMultiNucleonPackage S P}
    {A : LivingAtomicStiefelPackage S P N_nuc}
    {C : LivingCovalentPackage A}
    (F : LivingProteinFoldingPackage C) where
  w₂ : ℝ
  w₄ : ℝ
  p_motif : ℝ
  κ_mode : ℝ
  h_w₂_pos : 0 < w₂
  h_w₄_pos : 0 < w₄
  h_p_pos : 0 < p_motif
  h_p_lt_one : p_motif < 1
  h_κ_pos : 0 < κ_mode

/-- **PART 4 HEADLINE THEOREM (`root := .rooted`, `rung := 3`, `eft_interface_bridged`):**
For any inherited chain `(S, P, N_nuc, A, C, F)` and package `MS`, this bridge exports
1. Selected bounds from Module 99 including positive `η`, `K_vac`, `B_bag`, `V_amide`,
   `Λ_fold`, `c_trap_hi` and trap decay rate, `derivedNuclearDeltaH ≥ 0` and `0 < c_nat_lo ≤ 1`.
2. Positive weights, `1 < 1 + w₂ < 1 + w₂ + w₄` and the lower bound `‖g‖² ≤ ⟨g,Mg⟩`.
3. For `0 < p < 1`, the motif model inequalities `p⁴ < p² < p` and `1 < 1/p < (1/p)³`.
4. For `κ_mode > 0` and `T > 0`, the factor `exp(-2 (w₂ + w₄) κ_mode T) < 1`.
5. For constant `c ∈ [0, F.c_trap_hi]` and a positive living CLR trajectory on `[0,T]`,
   a nonnegative contact barrier bounded above by `(Λ_fold c / 4) K(0)² exp(-2 γ_trap T)`.

Module 99 separately supplies the covalent window and native equilibrium, attraction and
stabilization results. Part 2 separately proves the derivative identity and strict dissipation
comparison under its trajectory, mobility and projection hypotheses. -/
theorem canonical_multiscale_living_folding_substrate_bridge
    (S : SubstrateSpec)
    (P : LivingSolitonEmergencePackage S)
    (N_nuc : LivingMultiNucleonPackage S P)
    (A : LivingAtomicStiefelPackage S P N_nuc)
    (C : LivingCovalentPackage A)
    (F : LivingProteinFoldingPackage C)
    (MS : MultiScaleLivingFoldingPackage F) :
    (0 < S.η ∧ 0 < K_vac P.r_lat ∧ 0 < B_bag P.r_lat ∧ 0 ≤ derivedNuclearDeltaH A ∧
      0 < F.V_amide ∧ 0 < F.c_nat_lo ∧ F.c_nat_lo ≤ 1 ∧ 0 < F.Λ_fold ∧
      0 < F.c_trap_hi ∧ 0 < subcriticalDecayRate S.η A.r_ext F.c_trap_hi) ∧
    (0 < MS.w₂ ∧ 0 < MS.w₄ ∧
      (1 : ℝ) < 1 + MS.w₂ ∧ 1 + MS.w₂ < 1 + MS.w₂ + MS.w₄ ∧
      ∀ (B₄ : ℕ) (g : HierVec B₄),
        hierNormSq g ≤ hierDot g (multiScalePrecond MS.w₂ MS.w₄ g)) ∧
    (0 < MS.p_motif ∧ MS.p_motif < 1 ∧
      MS.p_motif ^ 4 < MS.p_motif ^ 2 ∧ MS.p_motif ^ 2 < MS.p_motif ∧
      (1 : ℝ) < 1 / MS.p_motif ∧ 1 / MS.p_motif < (1 / MS.p_motif) ^ 3) ∧
    (0 < MS.κ_mode ∧
      ∀ T : ℝ, 0 < T →
        Real.exp (-2 * (MS.w₂ + MS.w₄) * MS.κ_mode * T) < 1) ∧
    (let γ_trap := subcriticalDecayRate S.η A.r_ext F.c_trap_hi;
      ∀ c ∈ Set.Icc (0 : ℝ) F.c_trap_hi,
        ∀ (K : ℝ → ℝ) (T : ℝ), 0 ≤ T →
          (∀ t ∈ Set.Icc 0 T, 0 < K t) →
          (∀ t ∈ Set.Icc 0 T, HasDerivAt K (alignedCliffordCLR_U1 S.η A.r_ext c (K t)) t) →
          0 ≤ contactUnpinBarrier F.Λ_fold c (K T) ∧
          contactUnpinBarrier F.Λ_fold c (K T) ≤
            (F.Λ_fold * c / 4) * K 0 ^ 2 * Real.exp (-2 * γ_trap * T)) := by
  have h99 := canonical_living_protein_folding_substrate_bridge S P N_nuc A C F
  have h1p_gt1 : 1 < 1 / MS.p_motif := (one_lt_div MS.h_p_pos).mpr MS.h_p_lt_one
  refine ⟨⟨h99.1.1, h99.1.2.1, h99.1.2.2.1, h99.1.2.2.2.1,
           h99.2.1.1, h99.2.2.1.1, h99.2.2.1.2.1, h99.2.2.1.2.2.1,
           h99.2.2.2.1, h99.2.2.2.2.1⟩,
          ⟨MS.h_w₂_pos, MS.h_w₄_pos, by linarith [MS.h_w₂_pos], by linarith [MS.h_w₄_pos], ?_⟩,
          ⟨MS.h_p_pos, MS.h_p_lt_one, ?_, ?_, h1p_gt1, ?_⟩,
          ⟨MS.h_κ_pos, ?_⟩, ?_⟩
  · intro B₄ g
    rw [(hier_projectors_and_precond_algebra MS.w₂ MS.w₄ g g).2.2.2.2.2.2.2.1]
    have h2 : 0 ≤ MS.w₂ * hierNormSq (projB2 g) := mul_nonneg MS.h_w₂_pos.le (hierNormSq_nonneg _)
    have h4 : 0 ≤ MS.w₄ * hierNormSq (projB4 g) := mul_nonneg MS.h_w₄_pos.le (hierNormSq_nonneg _)
    linarith
  · have hp2_pos : 0 < MS.p_motif ^ 2 := sq_pos_of_pos MS.h_p_pos
    have hp2_lt1 : MS.p_motif ^ 2 < 1 := by nlinarith [MS.h_p_pos, MS.h_p_lt_one]
    have : MS.p_motif ^ 4 = MS.p_motif ^ 2 * MS.p_motif ^ 2 := by ring
    rw [this]; nlinarith
  · nlinarith [MS.h_p_pos, MS.h_p_lt_one]
  · have hq : 1 < (1 / MS.p_motif) ^ 2 := by nlinarith
    have : (1 / MS.p_motif) ^ 3 = (1 / MS.p_motif) * (1 / MS.p_motif) ^ 2 := by ring
    rw [this]; nlinarith
  · intro T hT
    have hpos : 0 < 2 * (MS.w₂ + MS.w₄) * MS.κ_mode * T := by
      have hw : 0 < MS.w₂ + MS.w₄ := add_pos MS.h_w₂_pos MS.h_w₄_pos
      have hκ := MS.h_κ_pos
      positivity
    exact Real.exp_lt_one_iff.mpr (by linarith)
  · dsimp only
    intro c hc K T hT hKp hKd
    have htr := (h99.2.2.2.2.2 c hc).2.1 K T hT hKp hKd
    exact ⟨htr.2.1, htr.2.2⟩

/-- **Canonical Non-Vacuous Rung-3.1 Instantiation (`w₂ = 1, w₄ = 2, p_motif = 1/6, κ_mode = 1`):**
proves exact multi-scale eigenvalues `1 + w₂ = 2`, `1 + w₂ + w₄ = 4`, exact coherent nucleation
speedups `6×` (`b = 2`) and `216×` (`b = 4`), and non-vacuous instantiation of
`canonical_multiscale_living_folding_substrate_bridge`. -/
theorem canonical_multiscale_living_folding_instantiation :
    ∃ (S : SubstrateSpec) (P : LivingSolitonEmergencePackage S)
      (N_nuc : LivingMultiNucleonPackage S P)
      (A : LivingAtomicStiefelPackage S P N_nuc)
      (C : LivingCovalentPackage A)
      (F : LivingProteinFoldingPackage C)
      (MS : MultiScaleLivingFoldingPackage F),
      A.r_ext = 6 ∧ MS.w₂ = 1 ∧ MS.w₄ = 2 ∧ MS.p_motif = 1 / 6 ∧ MS.κ_mode = 1 ∧
      1 + MS.w₂ = 2 ∧ 1 + MS.w₂ + MS.w₄ = 4 ∧
      1 / MS.p_motif = 6 ∧ (1 / MS.p_motif) ^ 3 = 216 := by
  obtain ⟨S, P, N_nuc, A, C, F, hr6, _, _, _, _, _, _⟩ :=
    canonical_living_protein_folding_instantiation
  let MS_can : MultiScaleLivingFoldingPackage F :=
    { w₂ := 1
      w₄ := 2
      p_motif := 1 / 6
      κ_mode := 1
      h_w₂_pos := by norm_num
      h_w₄_pos := by norm_num
      h_p_pos := by norm_num
      h_p_lt_one := by norm_num
      h_κ_pos := by norm_num }
  refine ⟨S, P, N_nuc, A, C, F, MS_can, hr6, rfl, rfl, rfl, rfl, ?_, ?_, ?_, ?_⟩ <;> norm_num

end MultiScaleFoldingSubstrateBridge

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (4 NODES — MODULE 100, RUNG 3)
    ########################################################################################## -/

section RegisteredNodes

def node_chordal_crankshaft_zero_lever_arm_and_detailed_balance : NodeMeta :=
  { decl := ``chordal_crankshaft_zero_lever_arm_and_detailed_balance,
    rung := 3, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod99.{quatAct3, quatAct3_sqNorm3}, MolecularFieldGeometry.{sqNorm3, sqDist3}",
      "MODEL: Cl^+(3,0) ~= H axis-angle unit rotor axisRotor n alpha = cos(alpha/2) + sin(alpha/2) n around unit chord axis n (sqNorm3 n = 1, R i1 - R i0 = L n), crankshaftBlockMove rotating strictly interior sites i0 < m < i1 while fixing anchors and exterior sites (m <= i0 or i1 <= m), plus Metropolis-Hastings mhAccept and two-replica parallel-tempering ptSwapAccept",
      "SCOPE: proves exact Spin(3) normalization, chord-axis fixpoint preservation, exact zero downstream lever-arm displacement on all exterior/anchor sites, exact preservation of all interior pairwise squared distances and anchor bond lengths, and exact Boltzmann detailed balance for symmetric block proposals and two-replica parallel-tempering swaps (including unconditional acceptance when beta_h < beta_c and E_h <= E_c). HARD BOUNDARY: finite-step dihedral-space proposals and real PDB trajectories are prospective EXP-LP-100 questions"
    ],
    title := "PART 1 (MOD 100) — EXACT `Cl^+(3,0) ≅ ℍ` CHORDAL CRANKSHAFT ZERO-LEVER-ARM BLOCK ROTORS & DETAILED BALANCE",
    paper := "Foundation/Rung3_Biology/MultiScaleBlockRotorCoarseToFineFolding.lean (Module 100, Part 1)" }

def node_multiscale_spd_precond_living_lyapunov_descent : NodeMeta :=
  { decl := ``multiscale_spd_precond_living_lyapunov_descent,
    rung := 3, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Rung0.Bessel.{I0, R0, hasDerivAt_log_I0}, Mod76.{alignedCliffordCLR_U1}, Mod99.{edgeClrPotential}",
      "MODEL: nested b = 2 and b = 4 orthogonal averaging projectors projB2, projB4 on HierVec B4 = Fin B4 -> Fin 2 -> Fin 2 -> R, multi-scale SPD preconditioner M(w2, w4) = I + w2 P2 + w4 P4 (w2, w4 >= 0), and coupled living polypeptide free energy F(x, K) under supplied trajectory directional-derivative hypotheses along dx = -mu M(w2, w4) gTot coupled to living U(1) CliffordCLR dK_e/dt",
      "SCOPE: proves symmetry, idempotence, nesting P4 o P2 = P2 o P4 = P4, 3-scale orthogonal Pythagoras decomposition, constructive HasDerivAt coupled Lyapunov dissipation dF/dt = -mu (||gTot||^2 + w2 ||P2 gTot||^2 + w4 ||P4 gTot||^2) - sum_e (Lambda_e / eta_e) (dK_e)^2 <= 0, strict amplification over single-residue flow (w2 = w4 = 0) when mu > 0 and either (w2 > 0 and P2 gTot != 0) or (w4 > 0 and P4 gTot != 0), and exact eigenvalues (1 + w2 + w4) on P4-coherent and (1 + w2) on (P2 - P4)-coherent modes. HARD BOUNDARY: empirical folding convergence on non-convex PDB landscapes is a prospective EXP-LP-100 question"
    ],
    title := "PART 2 (MOD 100) — HIERARCHICAL `b = 2, 4` SPD PRECONDITIONER & COUPLED MULTI-SCALE LIVING LYAPUNOV DESCENT",
    paper := "Foundation/Rung3_Biology/MultiScaleBlockRotorCoarseToFineFolding.lean (Module 100, Part 2)" }

def node_multiscale_nucleation_and_relaxation_speedup_bounds : NodeMeta :=
  { decl := ``multiscale_nucleation_and_relaxation_speedup_bounds,
    rung := 3, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod92.{subcriticalDecayRate}, Mod99.{contactUnpinBarrier, living_kinetic_trap_annealing_law}",
      "MODEL: independent single-residue vs coherent b-block motif hit probability (p^b vs p for p in (0, 1), b >= 2), linear exponential decay E_m'(t) = -2 mu (1 + w2 + w4) kappa E_m(t) vs single-residue E_s'(t) = -2 mu kappa E_s(t) on block-coherent modes, paired with Module 99 constant-alignment subcritical living CliffordCLR trap-barrier decay",
      "SCOPE: proves exact coherent b-block nucleation speedup p / p^b = (1/p)^(b - 1) > 1 (1/p for b = 2, (1/p)^3 for b = 4), exact collective-mode exponential suppression E_m(T)/E_s(T) = exp(-2 mu (w2 + w4) kappa T) < 1 for E_m(0) = E_s(0) > 0, mu > 0, kappa > 0, T > 0, w2 + w4 > 0, and simultaneous squared-rate subcritical trap-barrier upper bound <= (Lambda c / 4) K(0)^2 exp(-2 gamma_trap T). HARD BOUNDARY: non-quadratic folding barriers and empirical PDB RMSD gains are prospective EXP-LP-100 questions"
    ],
    title := "PART 3 (MOD 100) — COHERENT `b = 2, 4` BLOCK NUCLEATION & COLLECTIVE-MODE RELAXATION SPEEDUP BOUNDS",
    paper := "Foundation/Rung3_Biology/MultiScaleBlockRotorCoarseToFineFolding.lean (Module 100, Part 3)" }

def node_canonical_multiscale_living_folding_substrate_bridge : NodeMeta :=
  { decl := ``canonical_multiscale_living_folding_substrate_bridge,
    rung := 3, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod99.{LivingProteinFoldingPackage, canonical_living_protein_folding_substrate_bridge, canonical_living_protein_folding_instantiation}",
      "MODEL: strictly irreducible MultiScaleLivingFoldingPackage F (4 data fields w2, w4, p_motif, kappa_mode and 5 proof fields) layered over any inherited Rung 0 -> Rung 3.0 chain (S, P, N_nuc, A, C, F)",
      "SCOPE: exports selected Mod99 scalar bounds (positive eta, K_vac, B_bag, V_amide, Lambda_fold, c_trap_hi and decay rate, nonnegative derivedNuclearDeltaH, 0 < c_nat_lo <= 1), positive weights, 1 < 1 + w2 < 1 + w2 + w4, ||g||^2 <= <g,Mg>, motif inequalities p^4 < p^2 < p and 1 < 1/p < (1/p)^3 for 0 < p < 1, exp(-2 (w2 + w4) kappa_mode T) < 1 for kappa_mode,T > 0, and a nonnegative barrier bounded by (Lambda_fold c / 4) K(0)^2 exp(-2 gamma_trap T) for constant c in [0,c_trap_hi] along positive CLR trajectories on [0,T]. Mod99 separately gives the covalent window and native equilibrium, attraction and stabilization. Part 2 separately gives conditional Lyapunov descent and strict amplification. The canonical instantiation separately witnesses 2, 4, 6 and 216. HARD BOUNDARY: the four interface parameters are model inputs. Blind folding performance is a prospective EXP-LP-100 question."
    ],
    title := "PART 4 (MOD 100) — STRICTLY IRREDUCIBLE `MultiScaleLivingFoldingPackage` EFT-INTERFACE BRIDGE (`rung := 3`)",
    paper := "Foundation/Rung3_Biology/MultiScaleBlockRotorCoarseToFineFolding.lean (Module 100, Part 4)" }

end RegisteredNodes

end

end Foundation.Rung3.MultiScaleBlockRotorCoarseToFineFolding
