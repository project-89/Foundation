/-
Rung 2 (matter / 3D — Rung 2.1 Bridge) — ADAPTIVE META-OSCILLATOR COARSE-GRAINING,
EXACT COHERENCE CAPITAL PARTITIONING, KERNEL-CERTIFIED STRICT CONCAVITY OF `R_U1` & `R_SU2`,
EXTENSIVE-PLUG-IN NO-GO THEOREM, INTENSIVE `CliffordCLR` SCALING FIDELITY LAW,
CLOSED-SHELL EXPONENTIAL SELF-SEVERING, CONTRACTIVE OVERLAP-PATCH HANDOFF CONTRACT, AND
STRICT ZERO-PIGGYBACKING `AdaptiveMetaOscillatorScalingPackage` MASTER BRIDGE (Module 92).

Establishes first-principles mathematical foundations for Rung 2.1 (the Oscillator Scaling
Fidelity Law / Adaptive Oscillator Resolution per `docs/RUNG_2_TO_3_META_OSCILLATOR_BRIDGE_2026-12-13.md`),
formally verified inside Lean 4 (`0 sorry`, strictly `[propext, Classical.choice, Quot.sound]`,
`0 native_decide`, `0 set_option`, `0` custom axioms, `0` warnings, zero global instances):

1. **Part 1 — Exact Coherence Capital & Clifford Block-Rotor Partition + Hilbert-Space
   Interface Alignment Fidelity Law (`root := .mathematics`):**
   - For ANY finite vertex graph `ι` partitioned into blocks via `blockOf : ι → β`, proves the
     exact additive block decomposition of bond-level coherence capital (`C_total = ∑_A C_int(A) +
     ∑_{A ≠ B} C_ext(A, B)`), exact non-negativity for nonnegative bond functionals, exact
     ordered-pair symmetric collapse on `β = Fin M`, and exact preservation of
     `CliffordMotherPrimitive.cliffordMotherEnergy` across arbitrary block partitions.
   - For ANY real inner product space `E` (unifying `U(1) = S¹ ⊂ ℝ²` and `Spin(3) ≅ SU(2) = S³ ⊂ ℝ⁴`),
     defines the block mean resultant `M_S = (1/|S|) ∑_{i ∈ S} u_i`, internal coherence amplitude
     `R_S = ‖M_S‖`, and unit collective rotor `U_S = M_S / R_S`, proving:
     (a) `0 ≤ R_S ≤ 1`, unit-rotor specification (`0 < R_S ⇒ ‖U_S‖ = 1 ∧ R_S • U_S = M_S`),
         exact variance-coherence identity `(1/|S|) ∑ ‖u_i - M_S‖² = 1 - R_S²`, and (when
         `0 < R_S`) exact unit-rotor dispersion `(1/|S|) ∑ ‖u_i - U_S‖² = 2 (1 - R_S)`;
     (b) Exact interface alignment decomposition across ANY weighted interface `E_AB` (`∑ w_e = 1`),
         separating boundary-vs-bulk gradient tilt `τ_A, τ_B` from internal fluctuation covariance
         `σ_∂A σ_∂B`:
         `|c̄_∂ - ⟪M_A, M_B⟫| ≤ τ_A ‖M_B‖ + ‖M_A‖ τ_B + σ_∂A σ_∂B`;
     (c) Exact matched-centroid quadratic bound (`τ_A = τ_B = 0 ⇒ |c̄_∂ - ⟪M_A, M_B⟫| ≤ σ_∂A σ_∂B ≤
         (σ_∂A² + σ_∂B²) / 2`), exact pointwise/mean alignment bounds `|c_e| ≤ 1, |c̄_∂| ≤ 1` and
         unit-rotor interface alignment variance bound `Var_w(c) ≤ 2 (σ_∂A² + σ_∂B²)`, and exact
         zero-error product-interface factorization (`w_{ij} = p_i q_j`).

2. **Part 2 — Kernel-Certified Strict Concavity of `R_U1` & `R_SU2`, Extensive-Plug-In No-Go
   Theorem, Master Intensive Geometric `CliffordCLR` Scaling Fidelity Law, Boundary-Tilt Obstruction,
   and Variational Kirchhoff Series-Conductance Dispersion Law (`root := .mathematics`):**
   - Proves from `Foundation.Bessel.In` (zero approximations, zero extra axioms) and exports ALL 8
     laws directly in the Part-2 headline type:
     (a) `R_U1 = R0`: `HasDerivAt` certificates, `0 < R_U1'(K) < 1 / 2` (`L1 = 1 / 2`), AND
         `-1 < R_U1''(K) < 0` (strict concavity + exact curvature ceiling `M2 = 1`) for ALL `K > 0`;
     (b) `R_SU2(K) = I₂(2K)/I₁(2K)`: `HasDerivAt` certificates, `0 < R_SU2'(K) < 1 / 2` (via the
         `SU(2)` Haar `sin²θ` variance integral + `turan_order2`), AND `-2 < R_SU2''(K) < 0`
         (strict concavity + exact curvature ceiling `M2 = 2`) for ALL `K > 0`;
     (c) **Extensive-Plug-In No-Go Theorem:** for EVERY boundary link count `m ≥ 2` (`m ~ b^{d-1}`)
         and EVERY `Kbar > 0`, for BOTH `R_U1` and `R_SU2`, `R_G(m * Kbar) < m * R_G(Kbar)` and
         relative driving-force loss `1 - R_G(m * Kbar) / (m * R_G(Kbar)) > 1 - 1 / (m * R_G(Kbar))`,
         formally proving why extensive sums inside concave `R_G` break block-size invariance;
     (d) **Exact Quadratic Jensen–Taylor Defect Sandwich:** for BOTH `R_U1` (`M2 = 1`) and `R_SU2`
         (`M2 = 2`), `0 ≤ R_G(Kbar) - ∑ w_e R_G(K_e) ≤ (M2 / 2) * Var_w(K)`;
     (e) **Master Intensive `CliffordCLR` Scaling Fidelity Law + Geometric Unit-Rotor Bridge +
         Zero-Tilt Corollary + Boundary-Tilt Obstruction:** proves the exact 3-term drift identity
         (linear decay `-2 Kbar / r_eff` cancels identically!) and 3-term envelope for BOTH `U(1)`
         and `SU(2)`, the direct geometric bridge connecting unit rotors `(a, b_rot, M_A, M_B, K)`
         to `|Kdot_micro_avg - Kdot_macro|` via `(τ_A, τ_B, σ_∂A, σ_∂B, Var_w K)` for BOTH `U(1)`
         and `SU(2)`, the zero-tilt bulk-representative corollary for BOTH `U(1)` and `SU(2)` (note
         that on a uniformly weighted full block with matched centroid, the unit-rotor variance
         identity already supplies `κ = 1`), AND an explicit incidence-preserving cubic-face `b³`
         counterexample (`aFace f = uA (0, f.1, f.2)`, `bFace f = uB (b - 1, f.1, f.2)`,
         `Var_w K = 0`) proving bulk coherence `R_A > 1 - 1/b` alone cannot bound interface error
         without tilt control;
     (f) **Variational Kirchhoff Series-Conductance & Discrete Smooth-Mode Dispersion Law:** derives
         `G_eff(K_int, Kbar, b) = ((b - 1) / K_int + 1 / Kbar)⁻¹` and boundary phase-drop fraction
         `f_∂ = G_eff / Kbar` as the exact, **unique** zero-parameter variational minimizer of
         microscopic chain energy, recovering the rigid limit `G_eff → Kbar` as `K_int → ∞`, the
         homogeneous limit `G_eff(K_*, K_*, b) = K_* / b`, and for all `k` with `sin(k / 2) ≠ 0`,
         exact rigid-block ratio `λ_rigid / λ_fine = b * S_b(k)` (overshooting toward `b` in the
         smooth long-wavelength limit `k → 0`) vs. exact Kirchhoff discrete dispersion
         `λ_kirchhoff / λ_fine = S_b(k)` with `0 ≤ S_b(k) ≤ 1`, where
         `S_b(k) = (sin(b k / 2) / (b sin(k / 2)))²` is the exact discrete sine-ratio factor.

3. **Part 3 — Closed-Shell Exponential Self-Severing, Equilibrium Uniqueness, Basin-Retaining
   Living `CliffordCLR` Interval Contractivity, and Overlap-Patch Shadowing (`root := .mathematics`):**
   - Proves and exports directly in the Part-3 headline type for BOTH `U(1)` (`alignedCliffordCLR_U1`)
     and `SU(2)` (`alignedCliffordCLR_SU2`):
     (a) **Exact Closed-Shell & Subcritical Exponential Self-Severing:** for ALL `0 ≤ c < 4 / r_eff`,
         continuous `C¹` living trajectories decay `K(T) ≤ K(0) * exp(-γ_sub * T)` (strictly `< K(0)`
         for `T > 0`), and discrete forward-Euler iterates with `0 < dt`, `dt * (2 * η / r_eff) < 1`
         starting at `0 < K_0` remain strictly positive by induction and decay geometrically
         `K_n ≤ (1 - dt * γ_sub)^n * K_0`;
     (b) **Jacobian Certificates, Strict Fixed-Point Contractivity & Positive Equilibrium Uniqueness:**
         proves `HasDerivAt`, strict negative slope `η * (c * R_G'(K_*) - 2 / r_eff) < 0`, and
         uniqueness of the positive root `K_* > 0`;
     (c) **Actual Living `CliffordCLR` Interval Contractivity, Inward-Drift Basin Retention &
         Continuous Shadowing + Abstract Discrete Recursion Shadowing:** proves directly from
         `R_G'' < 0` the one-sided contraction inequality for BOTH `alignedCliffordCLR_U1` and
         `alignedCliffordCLR_SU2` on every positive half-line `[K_lo, ∞)` with rate
         `μ_lo = η * (2 / r_eff - c * R_G'(K_lo))` (strictly positive whenever `c * R_G'(K_lo) < 2 / r_eff`,
         i.e. `F'(K_lo) < 0`), proves exact positive-inward-drift basin retention
         (`Δ < F(K_lo) ∧ K_lo ≤ K(0) ⇒ ∀ t ∈ [0, T], K_lo ≤ K(t)`), specializes continuous
         uniform-in-time shadowing directly onto the real living `alignedCliffordCLR_U1` and
         `alignedCliffordCLR_SU2` ODEs, and additionally proves an abstract interval-restricted
         continuous and discrete one-step contractive recursion shadowing law.

4. **Part 4 — Strictly Irreducible (`8` Data / `7` Proof Fields) `AdaptiveMetaOscillatorScalingPackage`
   Master Bridge, End-to-End Composed Microscopic-to-Macroscopic Shadowing & Tight Canonical Witness
   (`root := .rooted`, `eft_interface_bridged`):**
   - Wires ANY Rung-0 `S : SubstrateSpec` directly (strictly irreducible `8` data fields
     `b, c_closed, c_open, K_lo_U1, τ_bdry, σ_bdry, σ_K, δ_align` and `7` proof fields; unique
     positive equilibria `K_open_U1` and `K_open_SU2` are DERIVED from `h_K_lo_U1_pos` and
     `h_basin_margin_U1` rather than stored!) into `6` genuine multi-step `S`- and
     living-`CliffordCLR`-coupled laws — including extensive no-go on `S.K_5D`/`S.K_4D`, closed-shell
     self-severing, derived unique equilibria + contraction hierarchy + Kirchhoff softening,
     exact homogeneous Kirchhoff discrete dispersion rescue (`S_b(k) ≤ 1`), instantaneous `Fin (b²)`
     unit-rotor geometric fidelity around `P.c_open`, and **end-to-end composed microscopic-to-macroscopic
     basin-retaining `alignedCliffordCLR_U1` shadowing** (starting from bond-by-bond microscopic
     `HasDerivAt` ODEs with zero unconnected external `δ` hypothesis!) — witnessed non-vacuously on
     `canonicalSubstrate_exists` with `derivedShadowingRadiusU1 S P < 1 / 100`!
-/

import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.BesselDeriv
import Foundation.Rung0_Substrate.BesselFamily
import Foundation.Rung0_Substrate.BesselTuran
import Foundation.Rung0_Substrate.R0Monotone
import Foundation.Rung0_Substrate.EntropySpectrum
import Foundation.Rung0_Substrate.SettledLattice
import Foundation.Rung0_Substrate.CliffordMotherPrimitive
import Foundation.Rung2_Matter_3D.UnifiedPhysicsInterface
import Foundation.Rung2_Matter_3D.Validated4DCDTDeSitterDropletQRCAndCovarianceRank
import Foundation.Rung2_Matter_3D.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds

namespace Foundation.Rung2.AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff

open Foundation.Meta
open Foundation.Bessel
open Foundation.Rung0.SettledLattice (R0_lt_half ratio_strictMonoOn)
open Foundation.Rung0.CliffordMotherPrimitive
  (CliffordTrace cliffordBond cliffordMotherEnergy
   R_U1 R_SU2 R_U1_eq_R0 R_SU2_eq_inv_R0_sub_inv R_SU2_pos R_SU2_lt_one R_SU2_lt_half
   R_SU2_div_id_strictAntiOn turan_order2
   cliffordCLR_U1 cliffordCLR_SU2 cliffordCLR_U1_existsUnique_iff cliffordCLR_SU2_existsUnique_iff)
open Foundation.Rung2.UnifiedPhysicsInterface (SubstrateSpec canonicalSubstrate_exists)
open Foundation.Rung2.Validated4DCDTDeSitterDropletQRCAndCovarianceRank (amos_lower_lt_R0)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedCliffordCLR_U1 alignedCliffordCLR_SU2 alignedCliffordCLR_U1_existsUnique_iff
   alignedCliffordCLR_SU2_existsUnique_iff)
open Real Set Filter Topology intervalIntegral MeasureTheory Finset RealInnerProductSpace

noncomputable section

/-! ##########################################################################################
    PART 1 — EXACT COHERENCE CAPITAL & CLIFFORD BLOCK-ROTOR PARTITION +
             HILBERT-SPACE INTERFACE ALIGNMENT FIDELITY LAW (`root := .mathematics`)
    ########################################################################################## -/

section BlockPartitionAndRotorAlignment

/-- Internal bond-functional sum within block `A : β` under block assignment `blockOf : ι → β`. -/
def blockInternalSum {ι β : Type*} [Fintype ι] [DecidableEq β]
    (blockOf : ι → β) (f : ι → ι → ℝ) (A : β) : ℝ :=
  ∑ i ∈ Finset.univ.filter (fun x => blockOf x = A),
    ∑ j ∈ Finset.univ.filter (fun y => blockOf y = A), f i j

/-- Directed external bond-functional sum between blocks `A, B : β`. -/
def blockExternalSum {ι β : Type*} [Fintype ι] [DecidableEq β]
    (blockOf : ι → β) (f : ι → ι → ℝ) (A B : β) : ℝ :=
  ∑ i ∈ Finset.univ.filter (fun x => blockOf x = A),
    ∑ j ∈ Finset.univ.filter (fun y => blockOf y = B), f i j

/-- **Exact Additive Partition of Any Bond-Level Functional (`C_total = ∑_A C_int(A) + ∑_{A ≠ B} C_ext(A, B)`).** -/
theorem bond_functional_block_partition {ι β : Type*} [Fintype ι] [Fintype β] [DecidableEq β]
    (blockOf : ι → β) (f : ι → ι → ℝ) :
    (∑ i : ι, ∑ j : ι, f i j) =
      (∑ A : β, blockInternalSum blockOf f A) +
      ∑ A : β, ∑ B ∈ Finset.univ.filter (fun B => B ≠ A), blockExternalSum blockOf f A B := by
  have hfiber : ∀ g : ι → ℝ,
      (∑ i : ι, g i) = ∑ A : β, ∑ i ∈ Finset.univ.filter (fun x => blockOf x = A), g i := by
    intro g
    exact (Finset.sum_fiberwise_of_maps_to (s := Finset.univ) (t := Finset.univ)
      (g := blockOf) (fun _ _ => Finset.mem_univ _) g).symm
  have h1 : (∑ i : ι, ∑ j : ι, f i j) =
      ∑ A : β, ∑ B : β, blockExternalSum blockOf f A B := by
    rw [hfiber (fun i => ∑ j : ι, f i j)]
    refine Finset.sum_congr rfl fun A _ => ?_
    calc ∑ i ∈ Finset.univ.filter (fun x => blockOf x = A), ∑ j : ι, f i j
        = ∑ i ∈ Finset.univ.filter (fun x => blockOf x = A),
            ∑ B : β, ∑ j ∈ Finset.univ.filter (fun y => blockOf y = B), f i j := by
          refine Finset.sum_congr rfl fun i _ => hfiber (fun j => f i j)
      _ = ∑ B : β, blockExternalSum blockOf f A B := by
          rw [Finset.sum_comm]
          rfl
  rw [h1, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun A _ => ?_
  have hsplit : (∑ B : β, blockExternalSum blockOf f A B) =
      blockExternalSum blockOf f A A +
      ∑ B ∈ Finset.univ.filter (fun B => B ≠ A), blockExternalSum blockOf f A B := by
    have hmem : A ∈ (Finset.univ : Finset β) := Finset.mem_univ A
    rw [← Finset.add_sum_erase Finset.univ (fun B => blockExternalSum blockOf f A B) hmem]
    congr 1
    refine Finset.sum_congr ?_ fun _ _ => rfl
    ext B
    simp [Finset.mem_erase, Finset.mem_filter]
  rw [hsplit]
  rfl

/-- Exact non-negativity of internal and external block sums whenever `f i j ≥ 0`. -/
theorem block_partition_nonneg {ι β : Type*} [Fintype ι] [DecidableEq β]
    (blockOf : ι → β) (f : ι → ι → ℝ) (hf : ∀ i j, 0 ≤ f i j) (A B : β) :
    0 ≤ blockInternalSum blockOf f A ∧ 0 ≤ blockExternalSum blockOf f A B := by
  exact ⟨Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => hf _ _,
         Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => hf _ _⟩

/-- Exact preservation of `CliffordMotherPrimitive.cliffordMotherEnergy` under arbitrary block
partitioning: `H_Cl = ∑_A H_int(A) + ∑_{A ≠ B} H_ext(A, B)`. -/
theorem cliffordMotherEnergy_block_partition {V : Type*} [AddCommGroup V] [Module ℝ V]
    {Q : QuadraticForm ℝ V} {ι β : Type*} [Fintype ι] [Fintype β] [DecidableEq β]
    (T : CliffordTrace Q) (blockOf : ι → β)
    (K : ι → ι → ℝ) (R : ι → ι → CliffordAlgebra Q) (Ψ : ι → CliffordAlgebra Q) :
    cliffordMotherEnergy T K R Ψ =
      (∑ A : β, -(blockInternalSum blockOf
          (fun i j => K i j * cliffordBond T (R i j) (Ψ i) (Ψ j)) A)) +
      ∑ A : β, ∑ B ∈ Finset.univ.filter (fun B => B ≠ A),
        -(blockExternalSum blockOf
          (fun i j => K i j * cliffordBond T (R i j) (Ψ i) (Ψ j)) A B) := by
  unfold cliffordMotherEnergy
  rw [bond_functional_block_partition blockOf
    (fun i j => K i j * cliffordBond T (R i j) (Ψ i) (Ψ j))]
  simp only [Finset.sum_neg_distrib, neg_add]

/-- Exact unordered-pair symmetric form on `β = Fin M` for symmetric bond functionals (`f i j = f j i`). -/
theorem bond_functional_block_partition_symm {ι : Type*} [Fintype ι] {M : ℕ}
    (blockOf : ι → Fin M) (f : ι → ι → ℝ) (hsymm : ∀ i j, f i j = f j i) :
    (∑ i : ι, ∑ j : ι, f i j) =
      (∑ A : Fin M, blockInternalSum blockOf f A) +
      2 * ∑ A : Fin M, ∑ B ∈ Finset.univ.filter (fun B : Fin M => A < B),
        blockExternalSum blockOf f A B := by
  rw [bond_functional_block_partition blockOf f]
  congr 1
  have hExtSymm : ∀ A B : Fin M, blockExternalSum blockOf f A B = blockExternalSum blockOf f B A := by
    intro A B
    unfold blockExternalSum
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => hsymm i j
  have hsplit : ∀ A : Fin M,
      (∑ B ∈ Finset.univ.filter (fun B : Fin M => B ≠ A), blockExternalSum blockOf f A B) =
        (∑ B ∈ Finset.univ.filter (fun B : Fin M => A < B), blockExternalSum blockOf f A B) +
        (∑ B ∈ Finset.univ.filter (fun B : Fin M => B < A), blockExternalSum blockOf f A B) := by
    intro A
    have hdisj : Disjoint (Finset.univ.filter (fun B : Fin M => A < B))
        (Finset.univ.filter (fun B : Fin M => B < A)) := by
      rw [Finset.disjoint_left]
      intro B h1 h2
      simp only [Finset.mem_filter] at h1 h2
      exact lt_asymm h1.2 h2.2
    have hunion : Finset.univ.filter (fun B : Fin M => B ≠ A) =
        Finset.univ.filter (fun B : Fin M => A < B) ∪
        Finset.univ.filter (fun B : Fin M => B < A) := by
      ext B
      simp only [Finset.mem_filter, Finset.mem_union, Finset.mem_univ, true_and]
      exact ne_iff_lt_or_gt.trans or_comm
    rw [hunion, Finset.sum_union hdisj]
  simp_rw [hsplit, Finset.sum_add_distrib]
  have hswap :
      (∑ A : Fin M, ∑ B ∈ Finset.univ.filter (fun B : Fin M => B < A),
          blockExternalSum blockOf f A B) =
      (∑ A : Fin M, ∑ B ∈ Finset.univ.filter (fun B : Fin M => A < B),
          blockExternalSum blockOf f A B) := by
    calc ∑ A : Fin M, ∑ B ∈ Finset.univ.filter (fun B : Fin M => B < A),
            blockExternalSum blockOf f A B
        = ∑ A : Fin M, ∑ B : Fin M,
            if B < A then blockExternalSum blockOf f A B else 0 := by
          refine Finset.sum_congr rfl fun A _ => by rw [Finset.sum_filter]
      _ = ∑ B : Fin M, ∑ A : Fin M,
            if B < A then blockExternalSum blockOf f A B else 0 := Finset.sum_comm
      _ = ∑ B : Fin M, ∑ A : Fin M,
            if B < A then blockExternalSum blockOf f B A else 0 := by
          refine Finset.sum_congr rfl fun B _ => Finset.sum_congr rfl fun A _ => ?_
          split_ifs <;> [exact hExtSymm A B; rfl]
      _ = ∑ A : Fin M, ∑ B ∈ Finset.univ.filter (fun B : Fin M => A < B),
            blockExternalSum blockOf f A B := by
          refine Finset.sum_congr rfl fun A _ => by rw [Finset.sum_filter]
  rw [hswap]
  ring

/-! ### Hilbert-Space Block-Rotor Collective Coordinates (`U(1) ⊂ ℝ²` and `Spin(3) ≅ SU(2) ⊂ ℝ⁴`) -/

section HilbertBlockRotor

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Block mean resultant vector `M_S = (1 / |S|) ∑_{i ∈ S} u_i` on a finite nonempty block `S`. -/
def blockMeanResultant {ι : Type*} (u : ι → E) (S : Finset ι) : E :=
  ((S.card : ℝ)⁻¹) • ∑ i ∈ S, u i

/-- Internal coherence amplitude `R_S = ‖M_S‖` of block `S`. -/
def blockCoherenceAmp {ι : Type*} (u : ι → E) (S : Finset ι) : ℝ :=
  ‖blockMeanResultant u S‖

/-- Unit collective rotor `U_S = (1 / R_S) • M_S` of block `S` (defined for `R_S > 0`). -/
def blockUnitRotor {ι : Type*} (u : ι → E) (S : Finset ι) : E :=
  (blockCoherenceAmp u S)⁻¹ • blockMeanResultant u S

/-- `0 ≤ R_S ≤ 1` for unit-norm rotors `‖u_i‖ = 1` on any nonempty block `S`. -/
theorem blockCoherenceAmp_bounds {ι : Type*} (u : ι → E) (S : Finset ι) (hS : S.Nonempty)
    (hu : ∀ i ∈ S, ‖u i‖ = 1) :
    0 ≤ blockCoherenceAmp u S ∧ blockCoherenceAmp u S ≤ 1 := by
  refine ⟨norm_nonneg _, ?_⟩
  unfold blockCoherenceAmp blockMeanResultant
  have hcard : (0 : ℝ) < S.card := Nat.cast_pos.mpr hS.card_pos
  rw [norm_smul, Real.norm_eq_abs, abs_of_pos (inv_pos.mpr hcard)]
  calc (S.card : ℝ)⁻¹ * ‖∑ i ∈ S, u i‖
      ≤ (S.card : ℝ)⁻¹ * ∑ i ∈ S, ‖u i‖ :=
        mul_le_mul_of_nonneg_left (norm_sum_le S u) (inv_nonneg.mpr hcard.le)
    _ = (S.card : ℝ)⁻¹ * ∑ _i ∈ S, (1 : ℝ) := by
        congr 1; exact Finset.sum_congr rfl fun i hi => hu i hi
    _ = 1 := by
        simp [Finset.sum_const, nsmul_eq_mul, inv_mul_cancel₀ hcard.ne']

/-- When `0 < R_S`, the collective rotor `U_S` has unit norm and satisfies `R_S • U_S = M_S`. -/
theorem blockUnitRotor_spec {ι : Type*} (u : ι → E) (S : Finset ι)
    (hR : 0 < blockCoherenceAmp u S) :
    ‖blockUnitRotor u S‖ = 1 ∧ blockCoherenceAmp u S • blockUnitRotor u S = blockMeanResultant u S := by
  unfold blockUnitRotor
  constructor
  · rw [norm_smul, Real.norm_eq_abs, abs_of_pos (inv_pos.mpr hR)]
    exact inv_mul_cancel₀ hR.ne'
  · rw [smul_smul, mul_inv_cancel₀ hR.ne', one_smul]

/-- **Exact Variance-Coherence Identity:**
`(1 / |S|) ∑_{i ∈ S} ‖u_i - M_S‖² = 1 - R_S²`, and when `R_S > 0`,
`(1 / |S|) ∑_{i ∈ S} ‖u_i - U_S‖² = 2 (1 - R_S)`. -/
theorem block_dispersion_identities {ι : Type*} (u : ι → E) (S : Finset ι) (hS : S.Nonempty)
    (hu : ∀ i ∈ S, ‖u i‖ = 1) :
    ((S.card : ℝ)⁻¹ * ∑ i ∈ S, ‖u i - blockMeanResultant u S‖ ^ 2 =
      1 - blockCoherenceAmp u S ^ 2) ∧
    (0 < blockCoherenceAmp u S →
      (S.card : ℝ)⁻¹ * ∑ i ∈ S, ‖u i - blockUnitRotor u S‖ ^ 2 =
        2 * (1 - blockCoherenceAmp u S)) := by
  have hcard : (0 : ℝ) < S.card := Nat.cast_pos.mpr hS.card_pos
  have hsum_u : ∑ i ∈ S, u i = (S.card : ℝ) • blockMeanResultant u S := by
    unfold blockMeanResultant
    rw [smul_smul, mul_inv_cancel₀ hcard.ne', one_smul]
  have hsum_inner : ∀ v : E,
      ∑ i ∈ S, ⟪u i, v⟫ = (S.card : ℝ) * ⟪blockMeanResultant u S, v⟫ := by
    intro v
    rw [← sum_inner, hsum_u, real_inner_smul_left]
  constructor
  · have hexp : ∑ i ∈ S, ‖u i - blockMeanResultant u S‖ ^ 2 =
        (S.card : ℝ) - (S.card : ℝ) * ‖blockMeanResultant u S‖ ^ 2 := by
      calc ∑ i ∈ S, ‖u i - blockMeanResultant u S‖ ^ 2
          = ∑ i ∈ S, (‖u i‖ ^ 2 - 2 * ⟪u i, blockMeanResultant u S⟫ + ‖blockMeanResultant u S‖ ^ 2) := by
            refine Finset.sum_congr rfl fun i _ => norm_sub_sq_real (u i) (blockMeanResultant u S)
        _ = (∑ i ∈ S, (1 : ℝ)) - 2 * (∑ i ∈ S, ⟪u i, blockMeanResultant u S⟫) +
            ∑ _i ∈ S, ‖blockMeanResultant u S‖ ^ 2 := by
            simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]
            congr 2
            exact Finset.sum_congr rfl fun i hi => by rw [hu i hi, one_pow]
        _ = (S.card : ℝ) - 2 * ((S.card : ℝ) * ⟪blockMeanResultant u S, blockMeanResultant u S⟫) +
            (S.card : ℝ) * ‖blockMeanResultant u S‖ ^ 2 := by
            rw [hsum_inner (blockMeanResultant u S)]
            simp [Finset.sum_const, nsmul_eq_mul]
        _ = (S.card : ℝ) - (S.card : ℝ) * ‖blockMeanResultant u S‖ ^ 2 := by
            rw [real_inner_self_eq_norm_sq]; ring
    rw [hexp]
    unfold blockCoherenceAmp
    field_simp [hcard.ne']
  · intro hR
    obtain ⟨hU1, hRU⟩ := blockUnitRotor_spec u S hR
    have hMU : ⟪blockMeanResultant u S, blockUnitRotor u S⟫ = blockCoherenceAmp u S := by
      rw [← hRU, real_inner_smul_left, real_inner_self_eq_norm_sq, hU1, one_pow, mul_one]
    have hexp : ∑ i ∈ S, ‖u i - blockUnitRotor u S‖ ^ 2 =
        (S.card : ℝ) * (2 * (1 - blockCoherenceAmp u S)) := by
      calc ∑ i ∈ S, ‖u i - blockUnitRotor u S‖ ^ 2
          = ∑ i ∈ S, (‖u i‖ ^ 2 - 2 * ⟪u i, blockUnitRotor u S⟫ + ‖blockUnitRotor u S‖ ^ 2) := by
            refine Finset.sum_congr rfl fun i _ => norm_sub_sq_real (u i) (blockUnitRotor u S)
        _ = (∑ _i ∈ S, (1 : ℝ)) - 2 * (∑ i ∈ S, ⟪u i, blockUnitRotor u S⟫) +
            ∑ _i ∈ S, (1 : ℝ) := by
            simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]
            congr 1
            · congr 1
              exact Finset.sum_congr rfl fun i hi => by rw [hu i hi, one_pow]
            · exact Finset.sum_congr rfl fun _ _ => by rw [hU1, one_pow]
        _ = (S.card : ℝ) - 2 * ((S.card : ℝ) * blockCoherenceAmp u S) + (S.card : ℝ) := by
            rw [hsum_inner (blockUnitRotor u S), hMU]
            simp [Finset.sum_const, nsmul_eq_mul]
        _ = (S.card : ℝ) * (2 * (1 - blockCoherenceAmp u S)) := by ring
    rw [hexp]
    field_simp [hcard.ne']

/-- **Exact Weighted Interface Alignment Decomposition & Bound (Zero Handwaving on Boundary Tilt):**
For ANY finite weighted interface `I` (`w_e ≥ 0`, `∑_{e ∈ I} w_e = 1`) linking endpoints
`a e, b e : E` against block centroids `M_A, M_B : E`, with weighted interface means
`ū_A = ∑ w_e • a e`, `ū_B = ∑ w_e • b e`:
1. Exact algebraic decomposition:
   `∑ w_e ⟪a e, b e⟫ - ⟪M_A, M_B⟫ = ⟪ū_A - M_A, M_B⟫ + ⟪M_A, ū_B - M_B⟫ + ∑ w_e ⟪a e - M_A, b e - M_B⟫`;
2. Exact quantitative error envelope:
   `|∑ w_e ⟪a e, b e⟫ - ⟪M_A, M_B⟫| ≤ ‖ū_A - M_A‖ * ‖M_B‖ + ‖M_A‖ * ‖ū_B - M_B‖ + √(∑ w_e ‖a e - M_A‖²) * √(∑ w_e ‖b e - M_B‖²)`;
3. When boundary means match block centroids (`ū_A = M_A` and `ū_B = M_B`), the tilt terms vanish
   identically and the error is purely quadratic in fluctuations (`≤ σ_∂A * σ_∂B ≤ (σ_∂A² + σ_∂B²) / 2`). -/
theorem interface_alignment_decomposition_and_bound {ι : Type*} (I : Finset ι)
    (w : ι → ℝ) (a b : ι → E) (MA MB : E)
    (hw_nonneg : ∀ e ∈ I, 0 ≤ w e) (hw_sum : ∑ e ∈ I, w e = 1) :
    let uA : E := ∑ e ∈ I, w e • a e
    let uB : E := ∑ e ∈ I, w e • b e
    let cMicro : ℝ := ∑ e ∈ I, w e * ⟪a e, b e⟫
    let sigA2 : ℝ := ∑ e ∈ I, w e * ‖a e - MA‖ ^ 2
    let sigB2 : ℝ := ∑ e ∈ I, w e * ‖b e - MB‖ ^ 2
    (cMicro - ⟪MA, MB⟫ =
      ⟪uA - MA, MB⟫ + ⟪MA, uB - MB⟫ + ∑ e ∈ I, w e * ⟪a e - MA, b e - MB⟫) ∧
    (|cMicro - ⟪MA, MB⟫| ≤
      ‖uA - MA‖ * ‖MB‖ + ‖MA‖ * ‖uB - MB‖ + Real.sqrt sigA2 * Real.sqrt sigB2) ∧
    (uA = MA → uB = MB →
      |cMicro - ⟪MA, MB⟫| ≤ (sigA2 + sigB2) / 2) := by
  intro uA uB cMicro sigA2 sigB2
  have hdecomp : cMicro - ⟪MA, MB⟫ =
      ⟪uA - MA, MB⟫ + ⟪MA, uB - MB⟫ + ∑ e ∈ I, w e * ⟪a e - MA, b e - MB⟫ := by
    have hpt : ∀ e ∈ I,
        w e * ⟪a e, b e⟫ =
          w e * ⟪a e - MA, MB⟫ + w e * ⟪MA, b e - MB⟫ +
          w e * ⟪a e - MA, b e - MB⟫ + w e * ⟪MA, MB⟫ := by
      intro e _
      have hin : ⟪a e, b e⟫ =
          ⟪a e - MA, MB⟫ + ⟪MA, b e - MB⟫ + ⟪a e - MA, b e - MB⟫ + ⟪MA, MB⟫ := by
        simp only [inner_sub_left, inner_sub_right]
        ring
      rw [hin]; ring
    have hsumA : ∑ e ∈ I, w e * ⟪a e - MA, MB⟫ = ⟪uA - MA, MB⟫ := by
      have hsub : uA - MA = ∑ e ∈ I, w e • (a e - MA) := by
        calc uA - MA
            = (∑ e ∈ I, w e • a e) - (∑ e ∈ I, w e) • MA := by rw [hw_sum, one_smul]
          _ = (∑ e ∈ I, w e • a e) - ∑ e ∈ I, w e • MA := by rw [Finset.sum_smul]
          _ = ∑ e ∈ I, (w e • a e - w e • MA) := (Finset.sum_sub_distrib _ _).symm
          _ = ∑ e ∈ I, w e • (a e - MA) := by
              refine Finset.sum_congr rfl fun e _ => (smul_sub (w e) (a e) MA).symm
      rw [hsub, sum_inner]
      refine Finset.sum_congr rfl fun e _ => ?_
      rw [real_inner_smul_left]
    have hsumB : ∑ e ∈ I, w e * ⟪MA, b e - MB⟫ = ⟪MA, uB - MB⟫ := by
      have hsub : uB - MB = ∑ e ∈ I, w e • (b e - MB) := by
        calc uB - MB
            = (∑ e ∈ I, w e • b e) - (∑ e ∈ I, w e) • MB := by rw [hw_sum, one_smul]
          _ = (∑ e ∈ I, w e • b e) - ∑ e ∈ I, w e • MB := by rw [Finset.sum_smul]
          _ = ∑ e ∈ I, (w e • b e - w e • MB) := (Finset.sum_sub_distrib _ _).symm
          _ = ∑ e ∈ I, w e • (b e - MB) := by
              refine Finset.sum_congr rfl fun e _ => (smul_sub (w e) (b e) MB).symm
      rw [hsub, inner_sum]
      refine Finset.sum_congr rfl fun e _ => ?_
      rw [real_inner_smul_right]
    have hsumM : ∑ e ∈ I, w e * ⟪MA, MB⟫ = ⟪MA, MB⟫ := by
      rw [← Finset.sum_mul, hw_sum, one_mul]
    calc cMicro - ⟪MA, MB⟫
        = (∑ e ∈ I, (w e * ⟪a e - MA, MB⟫ + w e * ⟪MA, b e - MB⟫ +
            w e * ⟪a e - MA, b e - MB⟫ + w e * ⟪MA, MB⟫)) - ⟪MA, MB⟫ := by
          congr 1; exact Finset.sum_congr rfl hpt
      _ = ((∑ e ∈ I, w e * ⟪a e - MA, MB⟫) + (∑ e ∈ I, w e * ⟪MA, b e - MB⟫) +
            (∑ e ∈ I, w e * ⟪a e - MA, b e - MB⟫) + (∑ e ∈ I, w e * ⟪MA, MB⟫)) - ⟪MA, MB⟫ := by
          simp only [Finset.sum_add_distrib]
      _ = ⟪uA - MA, MB⟫ + ⟪MA, uB - MB⟫ + ∑ e ∈ I, w e * ⟪a e - MA, b e - MB⟫ := by
          rw [hsumA, hsumB, hsumM]; ring
  have hcov : |∑ e ∈ I, w e * ⟪a e - MA, b e - MB⟫| ≤ Real.sqrt sigA2 * Real.sqrt sigB2 := by
    have h1 : |∑ e ∈ I, w e * ⟪a e - MA, b e - MB⟫| ≤
        ∑ e ∈ I, (Real.sqrt (w e) * ‖a e - MA‖) * (Real.sqrt (w e) * ‖b e - MB‖) := by
      calc |∑ e ∈ I, w e * ⟪a e - MA, b e - MB⟫|
          ≤ ∑ e ∈ I, |w e * ⟪a e - MA, b e - MB⟫| := Finset.abs_sum_le_sum_abs _ _
        _ ≤ ∑ e ∈ I, w e * (‖a e - MA‖ * ‖b e - MB‖) := by
            refine Finset.sum_le_sum fun e he => ?_
            rw [abs_mul, abs_of_nonneg (hw_nonneg e he)]
            exact mul_le_mul_of_nonneg_left (abs_real_inner_le_norm _ _) (hw_nonneg e he)
        _ = ∑ e ∈ I, (Real.sqrt (w e) * ‖a e - MA‖) * (Real.sqrt (w e) * ‖b e - MB‖) := by
            refine Finset.sum_congr rfl fun e he => ?_
            have hsq : Real.sqrt (w e) * Real.sqrt (w e) = w e := Real.mul_self_sqrt (hw_nonneg e he)
            calc w e * (‖a e - MA‖ * ‖b e - MB‖)
                = (Real.sqrt (w e) * Real.sqrt (w e)) * (‖a e - MA‖ * ‖b e - MB‖) := by rw [hsq]
              _ = (Real.sqrt (w e) * ‖a e - MA‖) * (Real.sqrt (w e) * ‖b e - MB‖) := by ring
    have hcs := Finset.sum_mul_sq_le_sq_mul_sq I
      (fun e => Real.sqrt (w e) * ‖a e - MA‖) (fun e => Real.sqrt (w e) * ‖b e - MB‖)
    have hsqA : ∑ e ∈ I, (Real.sqrt (w e) * ‖a e - MA‖) ^ 2 = sigA2 := by
      refine Finset.sum_congr rfl fun e he => ?_
      rw [mul_pow, Real.sq_sqrt (hw_nonneg e he)]
    have hsqB : ∑ e ∈ I, (Real.sqrt (w e) * ‖b e - MB‖) ^ 2 = sigB2 := by
      refine Finset.sum_congr rfl fun e he => ?_
      rw [mul_pow, Real.sq_sqrt (hw_nonneg e he)]
    rw [hsqA, hsqB] at hcs
    have hnonnegA : 0 ≤ sigA2 := Finset.sum_nonneg fun e he => mul_nonneg (hw_nonneg e he) (sq_nonneg _)
    have hnonnegB : 0 ≤ sigB2 := Finset.sum_nonneg fun e he => mul_nonneg (hw_nonneg e he) (sq_nonneg _)
    have hsum_nn : 0 ≤ ∑ e ∈ I, (Real.sqrt (w e) * ‖a e - MA‖) * (Real.sqrt (w e) * ‖b e - MB‖) :=
      Finset.sum_nonneg fun _ _ => mul_nonneg (mul_nonneg (Real.sqrt_nonneg _) (norm_nonneg _))
        (mul_nonneg (Real.sqrt_nonneg _) (norm_nonneg _))
    have h2 : ∑ e ∈ I, (Real.sqrt (w e) * ‖a e - MA‖) * (Real.sqrt (w e) * ‖b e - MB‖) ≤
        Real.sqrt sigA2 * Real.sqrt sigB2 := by
      rw [← Real.sqrt_mul hnonnegA]
      exact Real.le_sqrt_of_sq_le hcs
    exact h1.trans h2
  have hbound : |cMicro - ⟪MA, MB⟫| ≤
      ‖uA - MA‖ * ‖MB‖ + ‖MA‖ * ‖uB - MB‖ + Real.sqrt sigA2 * Real.sqrt sigB2 := by
    rw [hdecomp]
    calc |⟪uA - MA, MB⟫ + ⟪MA, uB - MB⟫ + ∑ e ∈ I, w e * ⟪a e - MA, b e - MB⟫|
        ≤ |⟪uA - MA, MB⟫ + ⟪MA, uB - MB⟫| + |∑ e ∈ I, w e * ⟪a e - MA, b e - MB⟫| := abs_add_le _ _
      _ ≤ (|⟪uA - MA, MB⟫| + |⟪MA, uB - MB⟫|) + |∑ e ∈ I, w e * ⟪a e - MA, b e - MB⟫| := by
          linarith [abs_add_le ⟪uA - MA, MB⟫ ⟪MA, uB - MB⟫]
      _ ≤ ‖uA - MA‖ * ‖MB‖ + ‖MA‖ * ‖uB - MB‖ + Real.sqrt sigA2 * Real.sqrt sigB2 := by
          linarith [abs_real_inner_le_norm (uA - MA) MB, abs_real_inner_le_norm MA (uB - MB), hcov]
  refine ⟨hdecomp, hbound, ?_⟩
  intro huA huB
  have hnonnegA : 0 ≤ sigA2 := Finset.sum_nonneg fun e he => mul_nonneg (hw_nonneg e he) (sq_nonneg _)
  have hnonnegB : 0 ≤ sigB2 := Finset.sum_nonneg fun e he => mul_nonneg (hw_nonneg e he) (sq_nonneg _)
  have hamgm : Real.sqrt sigA2 * Real.sqrt sigB2 ≤ (sigA2 + sigB2) / 2 := by
    have hsq : 0 ≤ (Real.sqrt sigA2 - Real.sqrt sigB2) ^ 2 := sq_nonneg _
    have h1 : Real.sqrt sigA2 ^ 2 = sigA2 := Real.sq_sqrt hnonnegA
    have h2 : Real.sqrt sigB2 ^ 2 = sigB2 := Real.sq_sqrt hnonnegB
    nlinarith
  have h0 : |cMicro - ⟪MA, MB⟫| ≤ Real.sqrt sigA2 * Real.sqrt sigB2 := by
    have h3 := hbound
    simp only [huA, huB, sub_self, norm_zero, zero_mul, mul_zero, add_zero, zero_add] at h3
    exact h3
  exact h0.trans hamgm

/-- Exact geometric bound on the weighted variance of unit-rotor link alignments
`c_e = ⟪a e, b e⟫` in terms of the boundary rotor dispersions `σ_∂A², σ_∂B²` around centroids
`MA, MB` (requiring only `‖a e‖ = 1, ‖b e‖ = 1, ‖MA‖ ≤ 1`). -/
theorem unit_rotor_interface_alignment_variance_bound {ι : Type*} (I : Finset ι)
    (w : ι → ℝ) (a b : ι → E) (MA MB : E)
    (hw_nonneg : ∀ e ∈ I, 0 ≤ w e) (hw_sum : ∑ e ∈ I, w e = 1)
    (ha : ∀ e ∈ I, ‖a e‖ = 1) (hb : ∀ e ∈ I, ‖b e‖ = 1) (hMA : ‖MA‖ ≤ 1) :
    let c : ι → ℝ := fun e => ⟪a e, b e⟫
    let cbar : ℝ := ∑ e ∈ I, w e * c e
    (∀ e ∈ I, |c e| ≤ 1) ∧
    |cbar| ≤ 1 ∧
    (∑ e ∈ I, w e * (c e - cbar) ^ 2) ≤
      2 * ((∑ e ∈ I, w e * ‖a e - MA‖ ^ 2) + (∑ e ∈ I, w e * ‖b e - MB‖ ^ 2)) := by
  intro c cbar
  have hc_le1 : ∀ e ∈ I, |c e| ≤ 1 := by
    intro e he
    calc |⟪a e, b e⟫| ≤ ‖a e‖ * ‖b e‖ := abs_real_inner_le_norm (a e) (b e)
      _ = 1 := by rw [ha e he, hb e he, mul_one]
  have hcbar_le1 : |cbar| ≤ 1 := by
    calc |∑ e ∈ I, w e * c e| ≤ ∑ e ∈ I, |w e * c e| := Finset.abs_sum_le_sum_abs _ _
      _ = ∑ e ∈ I, w e * |c e| := Finset.sum_congr rfl fun e he => by
          rw [abs_mul, abs_of_nonneg (hw_nonneg e he)]
      _ ≤ ∑ e ∈ I, w e * 1 := Finset.sum_le_sum fun e he =>
          mul_le_mul_of_nonneg_left (hc_le1 e he) (hw_nonneg e he)
      _ = 1 := by simp [hw_sum]
  set cM : ℝ := ⟪MA, MB⟫
  have hparallel : ∑ e ∈ I, w e * (c e - cM) ^ 2 =
      (∑ e ∈ I, w e * (c e - cbar) ^ 2) + (cbar - cM) ^ 2 := by
    have hsplit : ∀ e ∈ I,
        w e * (c e - cM) ^ 2 =
          w e * (c e - cbar) ^ 2 + 2 * (cbar - cM) * (w e * (c e - cbar)) +
          w e * (cbar - cM) ^ 2 := fun e _ => by ring
    rw [Finset.sum_congr rfl hsplit, Finset.sum_add_distrib, Finset.sum_add_distrib,
      ← Finset.mul_sum, ← Finset.sum_mul, hw_sum, one_mul]
    have hzero : ∑ e ∈ I, w e * (c e - cbar) = 0 := by
      have h1 : ∑ e ∈ I, w e * (c e - cbar) =
          (∑ e ∈ I, w e * c e) - (∑ e ∈ I, w e) * cbar := by
        rw [Finset.sum_mul, ← Finset.sum_sub_distrib]
        exact Finset.sum_congr rfl fun _ _ => by ring
      rw [h1, hw_sum, one_mul]; exact sub_self cbar
    rw [hzero, mul_zero, add_zero]
  have hvar_le_cM : ∑ e ∈ I, w e * (c e - cbar) ^ 2 ≤ ∑ e ∈ I, w e * (c e - cM) ^ 2 := by
    linarith [sq_nonneg (cbar - cM)]
  have hpt : ∀ e ∈ I, (c e - cM) ^ 2 ≤ 2 * (‖a e - MA‖ ^ 2 + ‖b e - MB‖ ^ 2) := by
    intro e he
    have hdiff : c e - cM = ⟪a e - MA, b e⟫ + ⟪MA, b e - MB⟫ := by
      change ⟪a e, b e⟫ - ⟪MA, MB⟫ = ⟪a e - MA, b e⟫ + ⟪MA, b e - MB⟫
      rw [inner_sub_left, inner_sub_right]; ring
    have habs : |c e - cM| ≤ ‖a e - MA‖ + ‖b e - MB‖ := by
      rw [hdiff]
      calc |⟪a e - MA, b e⟫ + ⟪MA, b e - MB⟫|
          ≤ |⟪a e - MA, b e⟫| + |⟪MA, b e - MB⟫| := abs_add_le _ _
        _ ≤ ‖a e - MA‖ * ‖b e‖ + ‖MA‖ * ‖b e - MB‖ :=
            add_le_add (abs_real_inner_le_norm _ _) (abs_real_inner_le_norm _ _)
        _ ≤ ‖a e - MA‖ * 1 + 1 * ‖b e - MB‖ := by
            rw [hb e he]
            exact add_le_add le_rfl (mul_le_mul_of_nonneg_right hMA (norm_nonneg _))
        _ = ‖a e - MA‖ + ‖b e - MB‖ := by ring
    have hsq1 : (c e - cM) ^ 2 ≤ (‖a e - MA‖ + ‖b e - MB‖) ^ 2 := by
      rw [← sq_abs (c e - cM)]
      exact pow_le_pow_left₀ (abs_nonneg _) habs 2
    nlinarith [sq_nonneg (‖a e - MA‖ - ‖b e - MB‖)]
  have hsum_le : ∑ e ∈ I, w e * (c e - cM) ^ 2 ≤
      2 * ((∑ e ∈ I, w e * ‖a e - MA‖ ^ 2) + (∑ e ∈ I, w e * ‖b e - MB‖ ^ 2)) := by
    calc ∑ e ∈ I, w e * (c e - cM) ^ 2
        ≤ ∑ e ∈ I, w e * (2 * (‖a e - MA‖ ^ 2 + ‖b e - MB‖ ^ 2)) :=
          Finset.sum_le_sum fun e he => mul_le_mul_of_nonneg_left (hpt e he) (hw_nonneg e he)
      _ = 2 * ((∑ e ∈ I, w e * ‖a e - MA‖ ^ 2) + (∑ e ∈ I, w e * ‖b e - MB‖ ^ 2)) := by
          rw [mul_add, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
          exact Finset.sum_congr rfl fun _ _ => by ring
  exact ⟨hc_le1, hcbar_le1, hvar_le_cM.trans hsum_le⟩

/-- Exact zero-error collective-rotor factorization on product-weighted interfaces (`w_{ij} = p_i q_j`). -/
theorem product_interface_exact_factorization {ιA ιB : Type*} (SA : Finset ιA) (SB : Finset ιB)
    (p : ιA → ℝ) (q : ιB → ℝ) (uA : ιA → E) (uB : ιB → E) :
    (∑ i ∈ SA, ∑ j ∈ SB, (p i * q j) * ⟪uA i, uB j⟫) =
      ⟪∑ i ∈ SA, p i • uA i, ∑ j ∈ SB, q j • uB j⟫ := by
  rw [sum_inner]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [inner_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [real_inner_smul_left, real_inner_smul_right]
  ring

end HilbertBlockRotor

/-- **PART 1 HEADLINE — Exact Coherence Capital / Clifford Block-Rotor Partition &
Hilbert-Space Interface Alignment Fidelity Law:**
exports directly in its type ALL 9 Part-1 laws:
1. General directed block partition (`C_total = ∑_A C_int(A) + ∑_{A ≠ B} C_ext(A, B)`);
2. Block nonnegativity for nonnegative bond functionals;
3. Symmetric ordered-pair partition on `Fin M`;
4. Exact block conservation of `CliffordMotherPrimitive.cliffordMotherEnergy`;
5. Hilbert coherence amplitude bounds (`0 ≤ R_S ≤ 1`) and exact unit-rotor dispersion identities
   (`1 - R_S²` and, for `0 < R_S`, `2 (1 - R_S)`);
6. Exact weighted interface alignment decomposition separating boundary tilt from fluctuation
   covariance;
7. Exact weighted interface alignment triangle inequality (`τ_A ‖M_B‖ + ‖M_A‖ τ_B + σ_∂A σ_∂B`);
8. Matched-centroid quadratic bound (`τ_A = τ_B = 0 ⇒ |c̄ - ⟪M_A, M_B⟫| ≤ (σ_∂A² + σ_∂B²) / 2`)
   and exact unit-rotor alignment variance bound (`Var_w(c) ≤ 2 (σ_∂A² + σ_∂B²)`);
9. Exact zero-error product-interface factorization (`w_{ij} = p_i q_j`). -/
theorem coherence_capital_block_partition_and_rotor_alignment_law :
    (∀ {ι β : Type*} [Fintype ι] [Fintype β] [DecidableEq β]
      (blockOf : ι → β) (f : ι → ι → ℝ),
      (∑ i : ι, ∑ j : ι, f i j) =
        (∑ A : β, blockInternalSum blockOf f A) +
        ∑ A : β, ∑ B ∈ Finset.univ.filter (fun B => B ≠ A), blockExternalSum blockOf f A B) ∧
    (∀ {ι β : Type*} [Fintype ι] [Fintype β] [DecidableEq β]
      (blockOf : ι → β) (f : ι → ι → ℝ), (∀ i j, 0 ≤ f i j) →
      (∀ A : β, 0 ≤ blockInternalSum blockOf f A) ∧
      (∀ A B : β, 0 ≤ blockExternalSum blockOf f A B)) ∧
    (∀ {ι : Type*} [Fintype ι] {M : ℕ} (blockOf : ι → Fin M) (f : ι → ι → ℝ),
      (∀ i j, f i j = f j i) →
      (∑ i : ι, ∑ j : ι, f i j) =
        (∑ A : Fin M, blockInternalSum blockOf f A) +
        2 * ∑ A : Fin M, ∑ B ∈ Finset.univ.filter (fun B : Fin M => A < B),
          blockExternalSum blockOf f A B) ∧
    (∀ {V : Type*} [AddCommGroup V] [Module ℝ V] {Q : QuadraticForm ℝ V}
      {ι β : Type*} [Fintype ι] [Fintype β] [DecidableEq β]
      (T : CliffordTrace Q) (blockOf : ι → β) (K : ι → ι → ℝ)
      (R : ι → ι → CliffordAlgebra Q) (Ψ : ι → CliffordAlgebra Q),
      cliffordMotherEnergy T K R Ψ =
        (∑ A : β, -(blockInternalSum blockOf
            (fun i j => K i j * cliffordBond T (R i j) (Ψ i) (Ψ j)) A)) +
        ∑ A : β, ∑ B ∈ Finset.univ.filter (fun B => B ≠ A),
          -(blockExternalSum blockOf
            (fun i j => K i j * cliffordBond T (R i j) (Ψ i) (Ψ j)) A B)) ∧
    (∀ {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {ι : Type*}
      (u : ι → E) (S : Finset ι), S.Nonempty → (∀ i ∈ S, ‖u i‖ = 1) →
      ((0 ≤ blockCoherenceAmp u S ∧ blockCoherenceAmp u S ≤ 1) ∧
       (0 < blockCoherenceAmp u S →
         ‖blockUnitRotor u S‖ = 1 ∧
         blockCoherenceAmp u S • blockUnitRotor u S = blockMeanResultant u S) ∧
       ((S.card : ℝ)⁻¹ * ∑ i ∈ S, ‖u i - blockMeanResultant u S‖ ^ 2 =
         1 - blockCoherenceAmp u S ^ 2) ∧
       (0 < blockCoherenceAmp u S →
         (S.card : ℝ)⁻¹ * ∑ i ∈ S, ‖u i - blockUnitRotor u S‖ ^ 2 =
           2 * (1 - blockCoherenceAmp u S)))) ∧
    (∀ {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {ι : Type*}
      (I : Finset ι) (w : ι → ℝ) (a b : ι → E) (MA MB : E),
      (∀ e ∈ I, 0 ≤ w e) → (∑ e ∈ I, w e = 1) →
      let uA : E := ∑ e ∈ I, w e • a e
      let uB : E := ∑ e ∈ I, w e • b e
      (∑ e ∈ I, w e * ⟪a e, b e⟫) - ⟪MA, MB⟫ =
        ⟪uA - MA, MB⟫ + ⟪MA, uB - MB⟫ + ∑ e ∈ I, w e * ⟪a e - MA, b e - MB⟫ ∧
      |(∑ e ∈ I, w e * ⟪a e, b e⟫) - ⟪MA, MB⟫| ≤
        ‖uA - MA‖ * ‖MB‖ + ‖MA‖ * ‖uB - MB‖ +
        Real.sqrt (∑ e ∈ I, w e * ‖a e - MA‖ ^ 2) *
          Real.sqrt (∑ e ∈ I, w e * ‖b e - MB‖ ^ 2)) ∧
    (∀ {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {ι : Type*}
      (I : Finset ι) (w : ι → ℝ) (a b : ι → E) (MA MB : E),
      (∀ e ∈ I, 0 ≤ w e) → (∑ e ∈ I, w e = 1) →
      (∑ e ∈ I, w e • a e = MA) → (∑ e ∈ I, w e • b e = MB) →
      |(∑ e ∈ I, w e * ⟪a e, b e⟫) - ⟪MA, MB⟫| ≤
        ((∑ e ∈ I, w e * ‖a e - MA‖ ^ 2) + (∑ e ∈ I, w e * ‖b e - MB‖ ^ 2)) / 2) ∧
    (∀ {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {ι : Type*}
      (I : Finset ι) (w : ι → ℝ) (a b : ι → E) (MA MB : E),
      (∀ e ∈ I, 0 ≤ w e) → (∑ e ∈ I, w e = 1) →
      (∀ e ∈ I, ‖a e‖ = 1) → (∀ e ∈ I, ‖b e‖ = 1) → ‖MA‖ ≤ 1 →
      (∀ e ∈ I, |⟪a e, b e⟫| ≤ 1) ∧
      |∑ e ∈ I, w e * ⟪a e, b e⟫| ≤ 1 ∧
      (∑ e ∈ I, w e * (⟪a e, b e⟫ - (∑ e' ∈ I, w e' * ⟪a e', b e'⟫)) ^ 2) ≤
        2 * ((∑ e ∈ I, w e * ‖a e - MA‖ ^ 2) + (∑ e ∈ I, w e * ‖b e - MB‖ ^ 2))) ∧
    (∀ {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {ιA ιB : Type*}
      (SA : Finset ιA) (SB : Finset ιB) (p : ιA → ℝ) (q : ιB → ℝ) (uA : ιA → E) (uB : ιB → E),
      (∑ i ∈ SA, ∑ j ∈ SB, (p i * q j) * ⟪uA i, uB j⟫) =
        ⟪∑ i ∈ SA, p i • uA i, ∑ j ∈ SB, q j • uB j⟫) :=
  ⟨fun blockOf f => bond_functional_block_partition blockOf f,
   fun blockOf f hnn =>
     ⟨fun A => (block_partition_nonneg blockOf f hnn A A).1,
      fun A B => (block_partition_nonneg blockOf f hnn A B).2⟩,
   fun blockOf f hsymm => bond_functional_block_partition_symm blockOf f hsymm,
   fun T blockOf K R Ψ => cliffordMotherEnergy_block_partition T blockOf K R Ψ,
   fun u S hS hu =>
     ⟨blockCoherenceAmp_bounds u S hS hu,
      fun hR => blockUnitRotor_spec u S hR,
      block_dispersion_identities u S hS hu⟩,
   fun I w a b MA MB hw hsum =>
     ⟨(interface_alignment_decomposition_and_bound I w a b MA MB hw hsum).1,
      (interface_alignment_decomposition_and_bound I w a b MA MB hw hsum).2.1⟩,
   fun I w a b MA MB hw hsum huA huB =>
     (interface_alignment_decomposition_and_bound I w a b MA MB hw hsum).2.2 huA huB,
   fun I w a b MA MB hw hsum ha hb hMA =>
     unit_rotor_interface_alignment_variance_bound I w a b MA MB hw hsum ha hb hMA,
   fun SA SB p q uA uB => product_interface_exact_factorization SA SB p q uA uB⟩

end BlockPartitionAndRotorAlignment

/-! ##########################################################################################
    PART 2 — KERNEL-CERTIFIED STRICT CONCAVITY OF `R_U1` & `R_SU2`, EXTENSIVE-PLUG-IN NO-GO,
             AND MASTER INTENSIVE `CliffordCLR` SCALING FIDELITY LAW (`root := .mathematics`)
    ########################################################################################## -/

section ConcavityNoGoAndScalingFidelity

/-! ### 2A. Exact First & Second Derivatives, Strict Concavity & Curvature Bounds for `R_U1` and `R_SU2` -/

/-- First derivative formula for `R_U1 = R0` on `(0, ∞)`. -/
def R_U1_deriv (K : ℝ) : ℝ := 1 - R0 K ^ 2 - R0 K / K

/-- Second derivative formula for `R_U1 = R0` on `(0, ∞)`. -/
def R_U1_deriv2 (K : ℝ) : ℝ :=
  -(2 * R0 K + 1 / K) * R_U1_deriv K + R0 K / K ^ 2

/-- Integral-form `R_U1` derivative valid at ALL `K ∈ ℝ` (including `K = 0`, where it equals `1 / 2`). -/
private def R_U1_deriv_all (K : ℝ) : ℝ :=
  (I2c K * I0 K - I1 K ^ 2) / I0 K ^ 2

private lemma R_U1_deriv_all_eq {K : ℝ} (hK : K ≠ 0) :
    R_U1_deriv_all K = R_U1_deriv K := by
  have hI0 : I0 K ≠ 0 := (I0_pos K).ne'
  have hquot : HasDerivAt R0 ((I2c K * I0 K - I1 K * I1 K) / I0 K ^ 2) K :=
    (hasDerivAt_I1_second_moment K).div (hasDerivAt_I0 K) hI0
  have huniq := hquot.unique (hasDerivAt_R0 K hK)
  unfold R_U1_deriv_all R_U1_deriv
  rw [sq]
  exact huniq

private lemma I2c_zero : I2c 0 = 1 / 2 := by
  unfold I2c
  have hpt : ∀ θ : ℝ, Real.exp (0 * Real.cos θ) * Real.cos θ ^ 2 =
      (1 / 2 : ℝ) + (1 / 2 : ℝ) * Real.cos (2 * θ) := by
    intro θ; rw [zero_mul, Real.exp_zero, one_mul, Real.cos_sq]; ring
  rw [intervalIntegral.integral_congr fun θ _ => hpt θ]
  have hc2 : IntervalIntegrable (fun θ => (1 / 2 : ℝ) * Real.cos (2 * θ)) volume 0 π :=
    (by fun_prop : Continuous fun θ => (1 / 2 : ℝ) * Real.cos (2 * θ)).intervalIntegrable _ _
  rw [intervalIntegral.integral_add _root_.intervalIntegrable_const hc2,
    intervalIntegral.integral_const, intervalIntegral.integral_const_mul]
  have hsin : ∫ θ in (0 : ℝ)..π, Real.cos (2 * θ) = 0 := by
    have hF : ∀ θ ∈ Set.uIcc (0 : ℝ) π,
        HasDerivAt (fun t => Real.sin (2 * t) / 2) (Real.cos (2 * θ)) θ := by
      intro θ _
      have h1 := (Real.hasDerivAt_sin (2 * θ)).comp θ ((hasDerivAt_id θ).const_mul 2)
      have h2 := h1.div_const 2
      convert h2 using 1; ring
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hF
      ((by fun_prop : Continuous fun θ => Real.cos (2 * θ)).intervalIntegrable _ _)]
    simp [Real.sin_two_mul, Real.sin_pi, Real.sin_zero]
  rw [hsin, mul_zero, add_zero, sub_zero, smul_eq_mul]
  field_simp [Real.pi_ne_zero]

private lemma I1_zero_eq : I1 0 = 0 := by
  unfold I1
  have hpt : ∀ θ : ℝ, Real.exp (0 * Real.cos θ) * Real.cos θ = Real.cos θ := by
    intro θ; rw [zero_mul, Real.exp_zero, one_mul]
  rw [intervalIntegral.integral_congr fun θ _ => hpt θ]
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun θ _ => Real.hasDerivAt_sin θ)
    (Real.continuous_cos.intervalIntegrable _ _), Real.sin_pi, Real.sin_zero, sub_self, mul_zero]

private lemma R_U1_deriv_all_zero : R_U1_deriv_all 0 = 1 / 2 := by
  unfold R_U1_deriv_all
  rw [I2c_zero, I0_zero, I1_zero_eq]
  norm_num

private lemma continuous_I2c : Continuous I2c := by
  have h : I2c = fun K => (I0 K + In 2 K) / 2 := funext I2c_eq
  have hI0c : Continuous I0 := by
    rw [show I0 = In 0 from (funext In_zero).symm]
    exact continuous_In 0
  rw [h]
  exact (hI0c.add (continuous_In 2)).div_const 2

private lemma continuous_R_U1_deriv_all : Continuous R_U1_deriv_all := by
  unfold R_U1_deriv_all
  have hI0c : Continuous I0 := by
    rw [show I0 = In 0 from (funext In_zero).symm]
    exact continuous_In 0
  have hI1c : Continuous I1 := by
    rw [show I1 = In 1 from (funext In_one).symm]
    exact continuous_In 1
  exact ((continuous_I2c.mul hI0c).sub (hI1c.pow 2)).div (hI0c.pow 2)
    (fun K => pow_ne_zero 2 (I0_pos K).ne')

/-- **Exact `R_U1` Global First-Derivative Bounds (`0 < R_U1'(K) < R0(K)/K`, `R_U1'(K) < 1/2`) for all `K > 0`.** -/
theorem R_U1_deriv_bounds {K : ℝ} (hK : 0 < K) :
    HasDerivAt R_U1 (R_U1_deriv K) K ∧
    0 < R_U1_deriv K ∧ R_U1_deriv K < R0 K / K ∧ R_U1_deriv K < 1 / 2 := by
  have hEq : R_U1 = R0 := funext R_U1_eq_R0
  have hd : HasDerivAt R_U1 (R_U1_deriv K) K := by
    rw [hEq]; exact hasDerivAt_R0 K hK.ne'
  have hpos : 0 < R_U1_deriv K := R0_deriv_pos K hK
  have hscha := scha_sharp K hK
  have hlt1 : R_U1_deriv K < R0 K / K := by
    unfold R_U1_deriv
    have h1 : 1 - R0 K ^ 2 < 2 * R0 K / K := by
      rw [lt_div_iff₀ hK]; linarith
    have h2 : 2 * R0 K / K = 2 * (R0 K / K) := by ring
    linarith
  have hlt2 : R0 K / K < 1 / 2 := by
    rw [div_lt_iff₀ hK]
    have := R0_lt_half hK
    linarith
  exact ⟨hd, hpos, hlt1, lt_trans hlt1 hlt2⟩

/-- Exact second derivative `HasDerivAt R_U1_deriv (R_U1_deriv2 K) K` for `K > 0`. -/
theorem hasDerivAt_R_U1_deriv {K : ℝ} (hK : 0 < K) :
    HasDerivAt R_U1_deriv (R_U1_deriv2 K) K := by
  have hR0 : HasDerivAt R0 (R_U1_deriv K) K := hasDerivAt_R0 K hK.ne'
  have h1 : HasDerivAt (fun t => 1 - R0 t ^ 2) (-(2 * R0 K * R_U1_deriv K)) K := by
    have hsq := hR0.pow 2
    have hsub := (hasDerivAt_const K (1 : ℝ)).sub hsq
    convert hsub using 1; ring
  have h2 : HasDerivAt (fun t => R0 t / t)
      ((R_U1_deriv K * K - R0 K * 1) / K ^ 2) K :=
    hR0.div (hasDerivAt_id K) hK.ne'
  have h3 := h1.sub h2
  convert h3 using 1
  unfold R_U1_deriv2
  field_simp [hK.ne']
  ring

/-- Exact third derivative of `R_U1` at any `K > 0`, proving `R_U1'''(K) < 0` at every zero of `R_U1''`. -/
private lemma hasDerivAt_R_U1_deriv2 {K : ℝ} (hK : 0 < K) :
    HasDerivAt R_U1_deriv2
      (-(2 * R0 K + 1 / K) * R_U1_deriv2 K
        - 2 * R_U1_deriv K ^ 2
        + 2 * (K * R_U1_deriv K - R0 K) / K ^ 3) K := by
  have hR0 : HasDerivAt R0 (R_U1_deriv K) K := hasDerivAt_R0 K hK.ne'
  have hR1 : HasDerivAt R_U1_deriv (R_U1_deriv2 K) K := hasDerivAt_R_U1_deriv hK
  have hinv : HasDerivAt (fun t : ℝ => (1 : ℝ) / t) (-(1 / K ^ 2)) K := by
    simpa [one_div] using hasDerivAt_inv hK.ne'
  have hcoeff : HasDerivAt (fun t => -(2 * R0 t + 1 / t))
      (-(2 * R_U1_deriv K + -(1 / K ^ 2))) K :=
    ((hR0.const_mul 2).add hinv).neg
  have hterm1 := hcoeff.mul hR1
  have hterm2 : HasDerivAt (fun t => R0 t / t ^ 2)
      ((R_U1_deriv K * K ^ 2 - R0 K * (2 * K)) / (K ^ 2) ^ 2) K := by
    have hsq : HasDerivAt (fun t : ℝ => t ^ 2) (2 * K) K := by
      simpa using hasDerivAt_pow 2 K
    exact hR0.div hsq (pow_ne_zero 2 hK.ne')
  have hsum := hterm1.add hterm2
  convert hsum using 1
  field_simp [hK.ne']
  ring

/-- Generic zero-crossing barrier lemma: if `g` is continuous on `[a, b]`, `g a < 0 ≤ g b`, and
every zero `t ∈ (a, b]` of `g` has strictly negative derivative `g'(t) < 0`, contradiction! -/
private lemma no_nonneg_of_neg_start_and_neg_deriv_at_zeros
    {g g' : ℝ → ℝ} {a b : ℝ} (hab : a < b)
    (hcont : ContinuousOn g (Set.Icc a b))
    (hderiv : ∀ t ∈ Set.Ioc a b, HasDerivAt g (g' t) t)
    (ha : g a < 0) (hb : 0 ≤ g b)
    (hzero : ∀ t ∈ Set.Ioc a b, g t = 0 → g' t < 0) : False := by
  let S : Set ℝ := {t ∈ Set.Icc a b | 0 ≤ g t}
  have hS_ne : S.Nonempty := ⟨b, ⟨hab.le, le_rfl⟩, hb⟩
  have hS_bdd : BddBelow S := ⟨a, fun t ht => ht.1.1⟩
  have hS_closed : IsClosed S := by
    have h1 : S = Set.Icc a b ∩ g ⁻¹' Set.Ici 0 := by
      ext t; simp [S]
    rw [h1]
    exact hcont.preimage_isClosed_of_isClosed isClosed_Icc isClosed_Ici
  set t₀ : ℝ := sInf S
  have ht₀_mem : t₀ ∈ S := hS_closed.csInf_mem hS_ne hS_bdd
  have ht₀_gt : a < t₀ := by
    rcases eq_or_lt_of_le ht₀_mem.1.1 with heq | hlt
    · have : 0 ≤ g a := by rw [heq]; exact ht₀_mem.2
      linarith
    · exact hlt
  have ht₀_Ioc : t₀ ∈ Set.Ioc a b := ⟨ht₀_gt, ht₀_mem.1.2⟩
  have hlt_left : ∀ t ∈ Set.Ico a t₀, g t < 0 := by
    intro t ht
    by_contra hge
    push Not at hge
    have htS : t ∈ S := ⟨⟨ht.1, ht.2.le.trans ht₀_mem.1.2⟩, hge⟩
    have : t₀ ≤ t := csInf_le hS_bdd htS
    linarith [ht.2]
  have ht₀_zero : g t₀ = 0 := by
    rcases eq_or_lt_of_le ht₀_mem.2 with heq | hpos
    · exact heq.symm
    · exfalso
      have hcont_t₀ : ContinuousWithinAt g (Set.Icc a b) t₀ := hcont t₀ ht₀_mem.1
      have hnhds : ∀ᶠ t in 𝓝[Set.Icc a b] t₀, 0 < g t :=
        hcont_t₀.eventually (Ioi_mem_nhds hpos)
      obtain ⟨δ, hδ, hball⟩ := Metric.nhdsWithin_basis_ball.eventually_iff.mp hnhds
      set t₁ : ℝ := max a (t₀ - δ / 2)
      have ht₁_lt : t₁ < t₀ := max_lt ht₀_gt (by linarith)
      have ht₁_ge : a ≤ t₁ := le_max_left _ _
      have ht₁_Icc : t₁ ∈ Set.Icc a b := ⟨ht₁_ge, ht₁_lt.le.trans ht₀_mem.1.2⟩
      have ht₁_dist : t₁ ∈ Metric.ball t₀ δ := by
        rw [Metric.mem_ball, Real.dist_eq, abs_of_neg (sub_neg.mpr ht₁_lt)]
        have : t₀ - δ / 2 ≤ t₁ := le_max_right _ _
        linarith
      have hgt1 : 0 < g t₁ := hball ⟨ht₁_dist, ht₁_Icc⟩
      have hlt1 : g t₁ < 0 := hlt_left t₁ ⟨ht₁_ge, ht₁_lt⟩
      linarith
  have hd_neg : g' t₀ < 0 := hzero t₀ ht₀_Ioc ht₀_zero
  have htend : Tendsto (fun t => (g t - g t₀) / (t - t₀)) (𝓝[<] t₀) (𝓝 (g' t₀)) := by
    have h := (hderiv t₀ ht₀_Ioc).tendsto_slope_zero_left
    have heq : (fun t => (g t - g t₀) / (t - t₀)) =
        (fun h => h⁻¹ • (g (t₀ + h) - g t₀)) ∘ (fun t => t - t₀) := by
      funext t; simp [Function.comp_apply, smul_eq_mul, div_eq_inv_mul]
    rw [heq]
    refine h.comp ?_
    have hsub : Tendsto (fun t : ℝ => t - t₀) (𝓝[<] t₀) (𝓝 (t₀ - t₀)) :=
      (continuous_id.sub continuous_const).continuousAt.tendsto.mono_left nhdsWithin_le_nhds
    rw [sub_self] at hsub
    refine tendsto_nhdsWithin_of_tendsto_nhds_of_eventually_within _ hsub ?_
    exact eventually_nhdsWithin_of_forall fun t ht => Set.mem_Iio.mpr (sub_neg.mpr ht)
  have hev_pos : ∀ᶠ t in 𝓝[<] t₀, 0 ≤ (g t - g t₀) / (t - t₀) := by
    have hmem : Set.Ioo a t₀ ∈ 𝓝[<] t₀ := Ioo_mem_nhdsLT ht₀_gt
    filter_upwards [hmem] with t ht
    have hgt : g t < 0 := hlt_left t ⟨ht.1.le, ht.2⟩
    rw [ht₀_zero, sub_zero]
    exact div_nonneg_of_nonpos (le_of_lt hgt) (sub_nonpos.mpr ht.2.le)
  have hge0 : 0 ≤ g' t₀ := ge_of_tendsto htend hev_pos
  linarith

/-- **Kernel-Certified Strict Concavity & Exact Curvature Bounds of `R_U1 = R0`:**
for ALL `K > 0`, `-1 < R_U1''(K) < 0` (from `BesselDeriv`, `R0Monotone`, and `BesselTuran.scha_sharp`
alone — zero approximations, zero extra axioms!). -/
theorem R_U1_strict_concave_and_curvature_bounds {K : ℝ} (hK : 0 < K) :
    -1 < R_U1_deriv2 K ∧ R_U1_deriv2 K < 0 := by
  have ⟨_, hR1_pos, hR1_lt_rat, hR1_lt_half⟩ := R_U1_deriv_bounds hK
  have hR0_pos : 0 < R0 K := div_pos (I1_pos K hK) (I0_pos K)
  have hR0_lt1 : R0 K < 1 := by
    have := Foundation.Rung0.CliffordMotherPrimitive.R_U1_eq_R0 K
    have hlt : I1 K < I0 K := by
      have h1 : 0 < 1 - R0 K ^ 2 - R0 K / K := R0_deriv_pos K hK
      have h2 : R0 K ^ 2 < 1 := by nlinarith [div_pos hR0_pos hK]
      have h3 : R0 K < 1 := by nlinarith
      unfold R0 at h3
      exact (div_lt_one (I0_pos K)).mp h3
    exact (div_lt_one (I0_pos K)).mpr hlt
  -- Lower bound: R_U1''(K) = -2 R0 R0' + (R0/K - R0')/K > -2 R0 R0' > -2 * 1 * (1/2) = -1!
  have hlower : -1 < R_U1_deriv2 K := by
    have hsplit : R_U1_deriv2 K = -(2 * R0 K * R_U1_deriv K) + (R0 K / K - R_U1_deriv K) / K := by
      unfold R_U1_deriv2; field_simp [hK.ne']; ring
    have hrem_pos : 0 < (R0 K / K - R_U1_deriv K) / K :=
      div_pos (sub_pos.mpr hR1_lt_rat) hK
    have hprod : 2 * R0 K * R_U1_deriv K < 1 := by nlinarith
    linarith
  -- Upper bound (strict concavity): R_U1''(K) < 0 via MVT at 0 + zero-crossing barrier!
  have hupper : R_U1_deriv2 K < 0 := by
    by_contra hge
    push Not at hge
    set ε : ℝ := K / 2 with hε_def
    have hε : 0 < ε := by positivity
    have hε_lt : ε < K := by linarith [hε_def]
    have hmvt_cont : ContinuousOn R_U1_deriv_all (Set.Icc 0 ε) :=
      continuous_R_U1_deriv_all.continuousOn
    have hmvt_deriv : ∀ t ∈ Set.Ioo 0 ε, HasDerivAt R_U1_deriv_all (R_U1_deriv2 t) t := by
      intro t ht
      have hev : R_U1_deriv_all =ᶠ[𝓝 t] R_U1_deriv := by
        filter_upwards [Ioi_mem_nhds ht.1] with x hx
        exact R_U1_deriv_all_eq hx.ne'
      exact (hasDerivAt_R_U1_deriv ht.1).congr_of_eventuallyEq hev
    obtain ⟨c, hcIoo, hcSlope⟩ :=
      exists_hasDerivAt_eq_slope R_U1_deriv_all R_U1_deriv2 hε hmvt_cont hmvt_deriv
    have hc_neg : R_U1_deriv2 c < 0 := by
      rw [hcSlope, R_U1_deriv_all_zero, R_U1_deriv_all_eq hε.ne', sub_zero]
      have hlt_half := (R_U1_deriv_bounds hε).2.2.2
      exact div_neg_of_neg_of_pos (sub_neg.mpr hlt_half) hε
    have hc_lt_K : c < K := lt_trans hcIoo.2 hε_lt
    have hcont2 : ContinuousOn R_U1_deriv2 (Set.Icc c K) := fun t ht =>
      (hasDerivAt_R_U1_deriv2 (lt_of_lt_of_le hcIoo.1 ht.1)).continuousAt.continuousWithinAt
    have hderiv2 : ∀ t ∈ Set.Ioc c K,
        HasDerivAt R_U1_deriv2
          (-(2 * R0 t + 1 / t) * R_U1_deriv2 t
            - 2 * R_U1_deriv t ^ 2
            + 2 * (t * R_U1_deriv t - R0 t) / t ^ 3) t :=
      fun t ht => hasDerivAt_R_U1_deriv2 (lt_trans hcIoo.1 ht.1)
    exact no_nonneg_of_neg_start_and_neg_deriv_at_zeros hc_lt_K hcont2 hderiv2 hc_neg hge
      (fun t ht hzt => by
        have ht_pos : 0 < t := lt_trans hcIoo.1 ht.1
        have ⟨_, h1p, h1lt, _⟩ := R_U1_deriv_bounds ht_pos
        rw [hzt, mul_zero, zero_sub]
        have hnum_neg : t * R_U1_deriv t - R0 t < 0 := by
          have := (lt_div_iff₀ ht_pos).mp h1lt
          linarith
        have hterm2_neg : 2 * (t * R_U1_deriv t - R0 t) / t ^ 3 < 0 :=
          div_neg_of_neg_of_pos (by linarith) (pow_pos ht_pos 3)
        have hterm1_pos : 0 < 2 * R_U1_deriv t ^ 2 := by positivity
        linarith)
  exact ⟨hlower, hupper⟩

/-! ### `SU(2)` Haar Partition Integral & Exact Strict Concavity of `R_SU2(K) = I₂(2K)/I₁(2K)` -/

/-- `SU(2)` Haar partition integral `Z_S(x) = ∫₀^π e^{x cos θ} sin²θ dθ` (`= (π / x) I₁(x)` for `x ≠ 0`). -/
private def Z_su2 (x : ℝ) : ℝ :=
  ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ ^ 2

private def Z_su2_d1 (x : ℝ) : ℝ :=
  ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.cos θ * Real.sin θ ^ 2

private def Z_su2_d2 (x : ℝ) : ℝ :=
  ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.cos θ ^ 2 * Real.sin θ ^ 2

private lemma Z_su2_pos (x : ℝ) : 0 < Z_su2 x := by
  unfold Z_su2
  have hc : Continuous fun θ => Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 := by fun_prop
  refine intervalIntegral.intervalIntegral_pos_of_pos_on (hc.intervalIntegrable _ _)
    (fun θ hθ => mul_pos (Real.exp_pos _) (pow_pos (Real.sin_pos_of_pos_of_lt_pi hθ.1 hθ.2) 2))
    Real.pi_pos

private lemma Z_su2_eq_In1 {x : ℝ} (hx : x ≠ 0) : Z_su2 x = (π / x) * In 1 x := by
  have hibp : ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 =
      (1 / x) * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.cos θ := by
    have hu : ∀ θ ∈ Set.uIcc (0 : ℝ) π, HasDerivAt Real.sin (Real.cos θ) θ :=
      fun θ _ => Real.hasDerivAt_sin θ
    have hv : ∀ θ ∈ Set.uIcc (0 : ℝ) π,
        HasDerivAt (fun θ => -(1 / x) * Real.exp (x * Real.cos θ))
          (Real.sin θ * Real.exp (x * Real.cos θ)) θ := by
      intro θ _
      have he := (((Real.hasDerivAt_cos θ).const_mul x).exp).const_mul (-(1 / x))
      convert he using 1; field_simp [hx]
    have hibp0 := intervalIntegral.integral_mul_deriv_eq_deriv_mul hu hv
      (Real.continuous_cos.intervalIntegrable _ _)
      ((by fun_prop : Continuous fun θ => Real.sin θ * Real.exp (x * Real.cos θ)).intervalIntegrable _ _)
    simp only [Real.sin_pi, Real.sin_zero, zero_mul, sub_zero, zero_sub] at hibp0
    rw [show (∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ ^ 2) =
          ∫ θ in (0 : ℝ)..π, Real.sin θ * (Real.sin θ * Real.exp (x * Real.cos θ)) from
        intervalIntegral.integral_congr fun θ _ => by ring]
    rw [hibp0, ← intervalIntegral.integral_neg, ← intervalIntegral.integral_const_mul]
    exact intervalIntegral.integral_congr fun θ _ => by ring
  unfold Z_su2
  rw [hibp, In_one]
  unfold I1
  field_simp [hx, Real.pi_ne_zero]

private lemma hasDerivAt_Z_su2 (x : ℝ) : HasDerivAt Z_su2 (Z_su2_d1 x) x := by
  unfold Z_su2 Z_su2_d1
  have cF : ∀ t : ℝ, Continuous fun θ => Real.exp (t * Real.cos θ) * Real.sin θ ^ 2 :=
    fun t => by fun_prop
  have hbound : ∀ᵐ θ : ℝ, θ ∈ Set.uIoc (0 : ℝ) π → ∀ t ∈ Metric.ball x 1,
      ‖Real.exp (t * Real.cos θ) * Real.cos θ * Real.sin θ ^ 2‖ ≤ Real.exp (|x| + 1) := by
    refine ae_of_all _ fun θ _ t ht => ?_
    have hb : |t - x| < 1 := by simpa [Metric.mem_ball, Real.dist_eq] using ht
    have htx : |t| ≤ |x| + 1 := by linarith [abs_sub_abs_le_abs_sub t x]
    have htcos : t * Real.cos θ ≤ |x| + 1 := by
      have h1 : t * Real.cos θ ≤ |t| := by
        calc t * Real.cos θ ≤ |t * Real.cos θ| := le_abs_self _
          _ = |t| * |Real.cos θ| := abs_mul _ _
          _ ≤ |t| * 1 := mul_le_mul_of_nonneg_left (Real.abs_cos_le_one θ) (abs_nonneg _)
          _ = |t| := mul_one _
      linarith
    have hs2 : Real.sin θ ^ 2 ≤ 1 := by nlinarith [Real.sin_sq_add_cos_sq θ, sq_nonneg (Real.cos θ)]
    rw [Real.norm_eq_abs, abs_mul, abs_mul, abs_of_pos (Real.exp_pos _),
      abs_of_nonneg (sq_nonneg (Real.sin θ))]
    calc Real.exp (t * Real.cos θ) * |Real.cos θ| * Real.sin θ ^ 2
        ≤ Real.exp (t * Real.cos θ) * 1 * 1 := by
          apply mul_le_mul
          · exact mul_le_mul_of_nonneg_left (Real.abs_cos_le_one θ) (Real.exp_pos _).le
          · exact hs2
          · exact sq_nonneg _
          · positivity
      _ = Real.exp (t * Real.cos θ) := by ring
      _ ≤ Real.exp (|x| + 1) := Real.exp_le_exp.mpr htcos
  have hdiff : ∀ᵐ θ : ℝ, θ ∈ Set.uIoc (0 : ℝ) π → ∀ t ∈ Metric.ball x 1,
      HasDerivAt (fun s => Real.exp (s * Real.cos θ) * Real.sin θ ^ 2)
        (Real.exp (t * Real.cos θ) * Real.cos θ * Real.sin θ ^ 2) t := by
    refine ae_of_all _ fun θ _ t _ => ?_
    have h := (((hasDerivAt_id t).mul_const (Real.cos θ)).exp).mul_const (Real.sin θ ^ 2)
    convert h using 1; simp only [id_eq]; ring
  exact (intervalIntegral.hasDerivAt_integral_of_dominated_loc_of_deriv_le
    (Metric.ball_mem_nhds x one_pos)
    (Filter.Eventually.of_forall fun t => (cF t).aestronglyMeasurable)
    ((cF x).intervalIntegrable _ _)
    (by fun_prop : Continuous fun θ => Real.exp (x * Real.cos θ) * Real.cos θ * Real.sin θ ^ 2).aestronglyMeasurable
    hbound _root_.intervalIntegrable_const hdiff).2

private lemma hasDerivAt_Z_su2_d1 (x : ℝ) : HasDerivAt Z_su2_d1 (Z_su2_d2 x) x := by
  unfold Z_su2_d1 Z_su2_d2
  have cF : ∀ t : ℝ, Continuous fun θ => Real.exp (t * Real.cos θ) * Real.cos θ * Real.sin θ ^ 2 :=
    fun t => by fun_prop
  have hbound : ∀ᵐ θ : ℝ, θ ∈ Set.uIoc (0 : ℝ) π → ∀ t ∈ Metric.ball x 1,
      ‖Real.exp (t * Real.cos θ) * Real.cos θ ^ 2 * Real.sin θ ^ 2‖ ≤ Real.exp (|x| + 1) := by
    refine ae_of_all _ fun θ _ t ht => ?_
    have hb : |t - x| < 1 := by simpa [Metric.mem_ball, Real.dist_eq] using ht
    have htx : |t| ≤ |x| + 1 := by linarith [abs_sub_abs_le_abs_sub t x]
    have htcos : t * Real.cos θ ≤ |x| + 1 := by
      have h1 : t * Real.cos θ ≤ |t| := by
        calc t * Real.cos θ ≤ |t * Real.cos θ| := le_abs_self _
          _ = |t| * |Real.cos θ| := abs_mul _ _
          _ ≤ |t| * 1 := mul_le_mul_of_nonneg_left (Real.abs_cos_le_one θ) (abs_nonneg _)
          _ = |t| := mul_one _
      linarith
    have hc2 : Real.cos θ ^ 2 ≤ 1 := by nlinarith [Real.sin_sq_add_cos_sq θ, sq_nonneg (Real.sin θ)]
    have hs2 : Real.sin θ ^ 2 ≤ 1 := by nlinarith [Real.sin_sq_add_cos_sq θ, sq_nonneg (Real.cos θ)]
    rw [Real.norm_eq_abs, abs_mul, abs_mul, abs_of_pos (Real.exp_pos _),
      abs_of_nonneg (sq_nonneg _), abs_of_nonneg (sq_nonneg _)]
    calc Real.exp (t * Real.cos θ) * Real.cos θ ^ 2 * Real.sin θ ^ 2
        ≤ Real.exp (t * Real.cos θ) * 1 * 1 := by
          apply mul_le_mul
          · exact mul_le_mul_of_nonneg_left hc2 (Real.exp_pos _).le
          · exact hs2
          · exact sq_nonneg _
          · positivity
      _ = Real.exp (t * Real.cos θ) := by ring
      _ ≤ Real.exp (|x| + 1) := Real.exp_le_exp.mpr htcos
  have hdiff : ∀ᵐ θ : ℝ, θ ∈ Set.uIoc (0 : ℝ) π → ∀ t ∈ Metric.ball x 1,
      HasDerivAt (fun s => Real.exp (s * Real.cos θ) * Real.cos θ * Real.sin θ ^ 2)
        (Real.exp (t * Real.cos θ) * Real.cos θ ^ 2 * Real.sin θ ^ 2) t := by
    refine ae_of_all _ fun θ _ t _ => ?_
    have h := ((((hasDerivAt_id t).mul_const (Real.cos θ)).exp).mul_const (Real.cos θ)).mul_const (Real.sin θ ^ 2)
    convert h using 1; simp only [id_eq]; ring
  exact (intervalIntegral.hasDerivAt_integral_of_dominated_loc_of_deriv_le
    (Metric.ball_mem_nhds x one_pos)
    (Filter.Eventually.of_forall fun t => (cF t).aestronglyMeasurable)
    ((cF x).intervalIntegrable _ _)
    (by fun_prop : Continuous fun θ => Real.exp (x * Real.cos θ) * Real.cos θ ^ 2 * Real.sin θ ^ 2).aestronglyMeasurable
    hbound _root_.intervalIntegrable_const hdiff).2

private lemma Z_su2_d1_eq_In2 {x : ℝ} (hx : x ≠ 0) : Z_su2_d1 x = (π / x) * In 2 x := by
  have hev : Z_su2 =ᶠ[𝓝 x] (fun t => (π / t) * In 1 t) := by
    filter_upwards [isOpen_ne.mem_nhds hx] with t ht
    exact Z_su2_eq_In1 ht
  have hd1 : HasDerivAt (fun t => (π / t) * In 1 t) ((π / x) * In 2 x) x := by
    have hIn1 : HasDerivAt (In 1) (In 2 x + In 1 x / x) x := by
      have h1 : In 1 = I1 := funext In_one
      rw [h1]
      have hI1 := hasDerivAt_I1 x hx
      have hrec := In_recurrence 0 x
      norm_num [In_zero, In_one] at hrec
      convert hI1 using 1
      have : In 2 x = I0 x - 2 * I1 x / x := by
        have hr := In_recurrence 0 x
        simp only [Nat.cast_zero, zero_add] at hr
        rw [In_zero, In_one] at hr
        field_simp [hx] at hr ⊢
        linarith
      rw [this]; field_simp [hx]; ring
    have hdiv : HasDerivAt (fun t => π / t) (-(π / x ^ 2)) x := by
      have h := (hasDerivAt_inv hx).const_mul π
      have hfun : (fun t : ℝ => π * t⁻¹) = fun t : ℝ => π / t := by funext t; rw [div_eq_mul_inv]
      rw [hfun] at h
      convert h using 1; ring
    have hmul := hdiv.mul hIn1
    convert hmul using 1
    field_simp [hx]
    ring
  exact (hasDerivAt_Z_su2 x).unique (hd1.congr_of_eventuallyEq hev)

/-- Closed-form derivative `R_SU2'(K) = 2(1 - R_SU2(K)²) - 3 R_SU2(K)/K` on `(0, ∞)`. -/
def R_SU2_deriv (K : ℝ) : ℝ :=
  2 * (1 - R_SU2 K ^ 2) - 3 * R_SU2 K / K

/-- Closed-form second derivative `R_SU2''(K)` on `(0, ∞)`. -/
def R_SU2_deriv2 (K : ℝ) : ℝ :=
  -(4 * R_SU2 K + 3 / K) * R_SU2_deriv K + 3 * R_SU2 K / K ^ 2

private def R_SU2_deriv_all (K : ℝ) : ℝ :=
  2 * (Z_su2_d2 (2 * K) * Z_su2 (2 * K) - Z_su2_d1 (2 * K) ^ 2) / Z_su2 (2 * K) ^ 2

private lemma R_SU2_eq_Z_ratio {K : ℝ} (hK : 0 < K) :
    R_SU2 K = Z_su2_d1 (2 * K) / Z_su2 (2 * K) := by
  have h2K : (2 * K : ℝ) ≠ 0 := by positivity
  rw [Z_su2_d1_eq_In2 h2K, Z_su2_eq_In1 h2K]
  unfold R_SU2
  have hpi : π / (2 * K) ≠ 0 := div_ne_zero Real.pi_ne_zero h2K
  field_simp [hpi]

/-- Exact first derivative `HasDerivAt R_SU2 (R_SU2_deriv K) K` for `K > 0`. -/
theorem hasDerivAt_R_SU2 {K : ℝ} (hK : 0 < K) :
    HasDerivAt R_SU2 (R_SU2_deriv K) K := by
  have h2K : 0 < 2 * K := by positivity
  have hI1pos : 0 < In 1 (2 * K) := by rw [In_one]; exact I1_pos (2 * K) h2K
  have hIn2d : HasDerivAt (fun t => In 2 (2 * t)) (In 1 (2 * K) + In 3 (2 * K)) K := by
    have h2 := (hasDerivAt_In2 (2 * K)).comp K ((hasDerivAt_id K).const_mul 2)
    rw [← In_one] at h2
    convert h2 using 1; ring
  have hIn1d : HasDerivAt (fun t => In 1 (2 * t))
      (2 * (In 2 (2 * K) + In 1 (2 * K) / (2 * K))) K := by
    have h1 : HasDerivAt (In 1) (In 2 (2 * K) + In 1 (2 * K) / (2 * K)) (2 * K) := by
      have h1a : In 1 = I1 := funext In_one
      rw [h1a]
      have hI1 := hasDerivAt_I1 (2 * K) h2K.ne'
      have hr := In_recurrence 0 (2 * K)
      simp only [Nat.cast_zero, zero_add] at hr
      rw [In_zero, In_one] at hr
      convert hI1 using 1
      have hI2 : In 2 (2 * K) = I0 (2 * K) - 2 * I1 (2 * K) / (2 * K) := by
        field_simp [h2K.ne'] at hr ⊢; linarith
      rw [hI2]; field_simp [h2K.ne']; ring
    have hc := h1.comp K ((hasDerivAt_id K).const_mul 2)
    convert hc using 1; ring
  have hq : HasDerivAt R_SU2
      (((In 1 (2 * K) + In 3 (2 * K)) * In 1 (2 * K) -
        In 2 (2 * K) * (2 * (In 2 (2 * K) + In 1 (2 * K) / (2 * K)))) / In 1 (2 * K) ^ 2) K :=
    hIn2d.div hIn1d hI1pos.ne'
  convert hq using 1
  have hr1 := In_recurrence 1 (2 * K)
  norm_num at hr1
  have hIn3 : In 3 (2 * K) = In 1 (2 * K) - 2 * In 2 (2 * K) / K := by
    field_simp [hK.ne'] at hr1 ⊢; linarith
  unfold R_SU2_deriv R_SU2
  rw [hIn3]
  field_simp [hK.ne', hI1pos.ne']
  ring

private lemma R_SU2_deriv_all_eq {K : ℝ} (hK : 0 < K) :
    R_SU2_deriv_all K = R_SU2_deriv K := by
  have hev : R_SU2 =ᶠ[𝓝 K] (fun t => Z_su2_d1 (2 * t) / Z_su2 (2 * t)) := by
    filter_upwards [Ioi_mem_nhds hK] with t ht
    exact R_SU2_eq_Z_ratio ht
  have hd1 : HasDerivAt (fun t => Z_su2_d1 (2 * t)) (2 * Z_su2_d2 (2 * K)) K := by
    have h := (hasDerivAt_Z_su2_d1 (2 * K)).comp K ((hasDerivAt_id K).const_mul 2)
    convert h using 1; ring
  have hd0 : HasDerivAt (fun t => Z_su2 (2 * t)) (2 * Z_su2_d1 (2 * K)) K := by
    have h := (hasDerivAt_Z_su2 (2 * K)).comp K ((hasDerivAt_id K).const_mul 2)
    convert h using 1; ring
  have hq := (hd1.div hd0 (Z_su2_pos (2 * K)).ne').congr_of_eventuallyEq hev
  have hu := hq.unique (hasDerivAt_R_SU2 hK)
  unfold R_SU2_deriv_all
  rw [← hu]
  ring

private lemma R_SU2_deriv_all_zero : R_SU2_deriv_all 0 = 1 / 2 := by
  have hZ0 : Z_su2 0 = π / 2 := by
    unfold Z_su2
    have hpt : ∀ θ : ℝ, Real.exp (0 * Real.cos θ) * Real.sin θ ^ 2 =
        (1 / 2 : ℝ) - (1 / 2 : ℝ) * Real.cos (2 * θ) := by
      intro θ
      rw [zero_mul, Real.exp_zero, one_mul]
      have h1 := Real.cos_two_mul θ
      have h2 := Real.sin_sq_add_cos_sq θ
      linarith
    rw [intervalIntegral.integral_congr fun θ _ => hpt θ]
    have hc2 : IntervalIntegrable (fun θ => (1 / 2 : ℝ) * Real.cos (2 * θ)) volume 0 π :=
      (by fun_prop : Continuous fun θ => (1 / 2 : ℝ) * Real.cos (2 * θ)).intervalIntegrable _ _
    rw [intervalIntegral.integral_sub _root_.intervalIntegrable_const hc2,
      intervalIntegral.integral_const, intervalIntegral.integral_const_mul]
    have hsin : ∫ θ in (0 : ℝ)..π, Real.cos (2 * θ) = 0 := by
      have hF : ∀ θ ∈ Set.uIcc (0 : ℝ) π,
          HasDerivAt (fun t => Real.sin (2 * t) / 2) (Real.cos (2 * θ)) θ := by
        intro θ _
        have h1 := ((Real.hasDerivAt_sin (2 * θ)).comp θ ((hasDerivAt_id θ).const_mul 2)).div_const 2
        convert h1 using 1; ring
      rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hF
        ((by fun_prop : Continuous fun θ => Real.cos (2 * θ)).intervalIntegrable _ _)]
      simp [Real.sin_two_mul, Real.sin_pi, Real.sin_zero]
    rw [hsin, mul_zero, sub_zero, sub_zero, smul_eq_mul]; ring
  have hZ1 : Z_su2_d1 0 = 0 := by
    unfold Z_su2_d1
    have hpt : ∀ θ : ℝ, Real.exp (0 * Real.cos θ) * Real.cos θ * Real.sin θ ^ 2 =
        Real.cos θ * Real.sin θ ^ 2 := by
      intro θ; rw [zero_mul, Real.exp_zero, one_mul]
    rw [intervalIntegral.integral_congr fun θ _ => hpt θ]
    have hF : ∀ θ ∈ Set.uIcc (0 : ℝ) π,
        HasDerivAt (fun t => Real.sin t ^ 3 / 3) (Real.cos θ * Real.sin θ ^ 2) θ := by
      intro θ _
      have h := ((Real.hasDerivAt_sin θ).pow 3).div_const 3
      convert h using 1; ring
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hF
      ((by fun_prop : Continuous fun θ => Real.cos θ * Real.sin θ ^ 2).intervalIntegrable _ _)]
    simp [Real.sin_pi, Real.sin_zero]
  have hZ2 : Z_su2_d2 0 = π / 8 := by
    unfold Z_su2_d2
    have hpt : ∀ θ : ℝ, Real.exp (0 * Real.cos θ) * Real.cos θ ^ 2 * Real.sin θ ^ 2 =
        (1 / 8 : ℝ) - (1 / 8 : ℝ) * Real.cos (4 * θ) := by
      intro θ
      rw [zero_mul, Real.exp_zero, one_mul]
      have h1 : Real.sin (2 * θ) = 2 * Real.sin θ * Real.cos θ := Real.sin_two_mul θ
      have hsq : Real.sin (2 * θ) ^ 2 = 4 * Real.cos θ ^ 2 * Real.sin θ ^ 2 := by rw [h1]; ring
      have h2 := Real.cos_two_mul (2 * θ)
      have h3 := Real.sin_sq_add_cos_sq (2 * θ)
      have h4 : (4 : ℝ) * θ = 2 * (2 * θ) := by ring
      rw [h4]
      linarith [hsq, h2, h3]
    rw [intervalIntegral.integral_congr fun θ _ => hpt θ]
    have hc4 : IntervalIntegrable (fun θ => (1 / 8 : ℝ) * Real.cos (4 * θ)) volume 0 π :=
      (by fun_prop : Continuous fun θ => (1 / 8 : ℝ) * Real.cos (4 * θ)).intervalIntegrable _ _
    rw [intervalIntegral.integral_sub _root_.intervalIntegrable_const hc4,
      intervalIntegral.integral_const, intervalIntegral.integral_const_mul]
    have hsin4 : ∫ θ in (0 : ℝ)..π, Real.cos (4 * θ) = 0 := by
      have hF : ∀ θ ∈ Set.uIcc (0 : ℝ) π,
          HasDerivAt (fun t => Real.sin (4 * t) / 4) (Real.cos (4 * θ)) θ := by
        intro θ _
        have h1 := ((Real.hasDerivAt_sin (4 * θ)).comp θ ((hasDerivAt_id θ).const_mul 4)).div_const 4
        convert h1 using 1; ring
      rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hF
        ((by fun_prop : Continuous fun θ => Real.cos (4 * θ)).intervalIntegrable _ _)]
      have h4pi : Real.sin (4 * π) = 0 := by
        rw [show (4 : ℝ) * π = (4 : ℤ) * π by norm_num]; exact Real.sin_int_mul_pi 4
      simp [h4pi, Real.sin_zero]
    rw [hsin4, mul_zero, sub_zero, sub_zero, smul_eq_mul]; ring
  unfold R_SU2_deriv_all
  rw [mul_zero, hZ0, hZ1, hZ2]
  field_simp [Real.pi_ne_zero]
  ring

private lemma continuous_Z_su2_d2 : Continuous Z_su2_d2 := by
  have heq : Z_su2_d2 = fun x =>
      ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * (Real.cos θ ^ 2 * Real.sin θ ^ 2) := by
    funext x; exact intervalIntegral.integral_congr fun θ _ => by ring
  rw [heq]
  exact intervalIntegral.continuous_parametric_intervalIntegral_of_continuous'
    (by fun_prop : Continuous fun p : ℝ × ℝ => Real.exp (p.1 * Real.cos p.2) * (Real.cos p.2 ^ 2 * Real.sin p.2 ^ 2))
    0 π

private lemma continuous_R_SU2_deriv_all : Continuous R_SU2_deriv_all := by
  unfold R_SU2_deriv_all
  have hZ0c : Continuous Z_su2 := (fun x => (hasDerivAt_Z_su2 x).differentiableAt |> fun h => h) |>
    fun h => (Differentiable.continuous h)
  have hZ1c : Continuous Z_su2_d1 := (fun x => (hasDerivAt_Z_su2_d1 x).differentiableAt) |>
    fun h => (Differentiable.continuous h)
  have h2 : Continuous fun K : ℝ => 2 * K := continuous_const.mul continuous_id
  exact (((continuous_Z_su2_d2.comp h2).mul (hZ0c.comp h2)).sub ((hZ1c.comp h2).pow 2)
    |>.const_mul 2).div ((hZ0c.comp h2).pow 2) (fun K => pow_ne_zero 2 (Z_su2_pos (2 * K)).ne')

/-- **Exact `R_SU2` Global First-Derivative Bounds (`0 < R_SU2'(K) < R_SU2(K)/K`, `R_SU2'(K) < 1/2`) for all `K > 0`.** -/
theorem R_SU2_deriv_bounds {K : ℝ} (hK : 0 < K) :
    HasDerivAt R_SU2 (R_SU2_deriv K) K ∧
    0 < R_SU2_deriv K ∧ R_SU2_deriv K < R_SU2 K / K ∧ R_SU2_deriv K < 1 / 2 := by
  have hd := hasDerivAt_R_SU2 hK
  -- Positivity via the `SU(2)` Haar variance integral
  have hpos : 0 < R_SU2_deriv K := by
    rw [← R_SU2_deriv_all_eq hK]
    unfold R_SU2_deriv_all
    set x : ℝ := 2 * K
    have hx : 0 < x := by positivity
    have hZ : 0 < Z_su2 x := Z_su2_pos x
    have hR : 0 < R_SU2 K := R_SU2_pos hK
    have hZ1_eq : Z_su2_d1 x = R_SU2 K * Z_su2 x := by
      have hr : R_SU2 K = Z_su2_d1 x / Z_su2 x := R_SU2_eq_Z_ratio hK
      field_simp [hZ.ne'] at hr ⊢
      linarith
    have hvar_eq : Z_su2_d2 x - R_SU2 K ^ 2 * Z_su2 x =
        ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 * (Real.cos θ - R_SU2 K) ^ 2 := by
      have c2 : Continuous fun θ => Real.exp (x * Real.cos θ) * Real.cos θ ^ 2 * Real.sin θ ^ 2 := by fun_prop
      have c1 : Continuous fun θ => Real.exp (x * Real.cos θ) * Real.cos θ * Real.sin θ ^ 2 := by fun_prop
      have c0 : Continuous fun θ => Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 := by fun_prop
      have hpt : ∀ θ : ℝ,
          Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 * (Real.cos θ - R_SU2 K) ^ 2 =
            (Real.exp (x * Real.cos θ) * Real.cos θ ^ 2 * Real.sin θ ^ 2 -
              2 * R_SU2 K * (Real.exp (x * Real.cos θ) * Real.cos θ * Real.sin θ ^ 2)) +
            R_SU2 K ^ 2 * (Real.exp (x * Real.cos θ) * Real.sin θ ^ 2) := fun θ => by ring
      rw [intervalIntegral.integral_congr fun θ _ => hpt θ,
        intervalIntegral.integral_add
          ((c2.sub (c1.const_mul _)).intervalIntegrable _ _)
          ((c0.const_mul _).intervalIntegrable _ _),
        intervalIntegral.integral_sub (c2.intervalIntegrable _ _) ((c1.const_mul _).intervalIntegrable _ _),
        intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul]
      change Z_su2_d2 x - R_SU2 K ^ 2 * Z_su2 x =
        Z_su2_d2 x - 2 * R_SU2 K * Z_su2_d1 x + R_SU2 K ^ 2 * Z_su2 x
      rw [hZ1_eq]; ring
    have hvar_pos : 0 < Z_su2_d2 x - R_SU2 K ^ 2 * Z_su2 x := by
      rw [hvar_eq]
      have hc : Continuous fun θ =>
          Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 * (Real.cos θ - R_SU2 K) ^ 2 := by fun_prop
      have hsplit : (∫ θ in (0 : ℝ)..π,
            Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 * (Real.cos θ - R_SU2 K) ^ 2) =
          (∫ θ in (0 : ℝ)..(3 * π / 4),
            Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 * (Real.cos θ - R_SU2 K) ^ 2) +
          (∫ θ in (3 * π / 4 : ℝ)..π,
            Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 * (Real.cos θ - R_SU2 K) ^ 2) :=
        (intervalIntegral.integral_add_adjacent_intervals
          (hc.intervalIntegrable _ _) (hc.intervalIntegrable _ _)).symm
      rw [hsplit]
      have hlo : 0 ≤ ∫ θ in (0 : ℝ)..(3 * π / 4),
          Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 * (Real.cos θ - R_SU2 K) ^ 2 :=
        intervalIntegral.integral_nonneg (by positivity) fun _ _ => by positivity
      have hhi : 0 < ∫ θ in (3 * π / 4 : ℝ)..π,
          Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 * (Real.cos θ - R_SU2 K) ^ 2 := by
        refine intervalIntegral.intervalIntegral_pos_of_pos_on (hc.intervalIntegrable _ _)
          (fun θ hθ => ?_) (by linarith [Real.pi_pos])
        have hsin : 0 < Real.sin θ := Real.sin_pos_of_pos_of_lt_pi (by linarith [hθ.1, Real.pi_pos]) hθ.2
        have hcos : Real.cos θ < 0 :=
          Real.cos_neg_of_pi_div_two_lt_of_lt (by linarith [hθ.1, Real.pi_pos]) (by linarith [hθ.2, Real.pi_pos])
        have hsub : Real.cos θ - R_SU2 K < 0 := by linarith
        exact mul_pos (mul_pos (Real.exp_pos _) (pow_pos hsin 2)) (by nlinarith)
      linarith
    have hnum : Z_su2_d2 x * Z_su2 x - Z_su2_d1 x ^ 2 =
        (Z_su2_d2 x - R_SU2 K ^ 2 * Z_su2 x) * Z_su2 x := by
      rw [hZ1_eq]; ring
    rw [hnum]
    exact div_pos (mul_pos (by norm_num) (mul_pos hvar_pos hZ)) (pow_pos hZ 2)
  -- Upper bound `R_SU2'(K) < R_SU2(K) / K` directly from `turan_order2`!
  have hlt1 : R_SU2_deriv K < R_SU2 K / K := by
    have h2K : 0 < 2 * K := by positivity
    have ht2 := turan_order2 h2K
    have hI1pos : 0 < In 1 (2 * K) := by rw [In_one]; exact I1_pos (2 * K) h2K
    have hr1 := In_recurrence 1 (2 * K)
    norm_num at hr1
    have hIn3 : In 3 (2 * K) = In 1 (2 * K) - 2 * In 2 (2 * K) / K := by
      field_simp [hK.ne'] at hr1 ⊢; linarith
    have hdiff : R_SU2_deriv K - R_SU2 K / K =
        2 * (In 1 (2 * K) * In 3 (2 * K) - In 2 (2 * K) ^ 2) / In 1 (2 * K) ^ 2 := by
      unfold R_SU2_deriv R_SU2
      rw [hIn3]
      field_simp [hK.ne', hI1pos.ne']
      ring
    have hneg : R_SU2_deriv K - R_SU2 K / K < 0 := by
      rw [hdiff]
      exact div_neg_of_neg_of_pos (by linarith) (pow_pos hI1pos 2)
    linarith
  have hlt2 : R_SU2 K / K < 1 / 2 := by
    rw [div_lt_iff₀ hK]
    have := R_SU2_lt_half hK
    linarith
  exact ⟨hd, hpos, hlt1, lt_trans hlt1 hlt2⟩

/-- Exact second derivative `HasDerivAt R_SU2_deriv (R_SU2_deriv2 K) K` for `K > 0`. -/
theorem hasDerivAt_R_SU2_deriv {K : ℝ} (hK : 0 < K) :
    HasDerivAt R_SU2_deriv (R_SU2_deriv2 K) K := by
  have hR : HasDerivAt R_SU2 (R_SU2_deriv K) K := hasDerivAt_R_SU2 hK
  have h1 : HasDerivAt (fun t => 2 * (1 - R_SU2 t ^ 2)) (-(4 * R_SU2 K * R_SU2_deriv K)) K := by
    have h := ((hasDerivAt_const K (1 : ℝ)).sub (hR.pow 2)).const_mul 2
    convert h using 1; ring
  have h2 : HasDerivAt (fun t => 3 * R_SU2 t / t)
      ((3 * R_SU2_deriv K * K - 3 * R_SU2 K * 1) / K ^ 2) K :=
    (hR.const_mul 3).div (hasDerivAt_id K) hK.ne'
  have h3 := h1.sub h2
  convert h3 using 1
  unfold R_SU2_deriv2
  field_simp [hK.ne']
  ring

private lemma hasDerivAt_R_SU2_deriv2 {K : ℝ} (hK : 0 < K) :
    HasDerivAt R_SU2_deriv2
      (-(4 * R_SU2 K + 3 / K) * R_SU2_deriv2 K
        - 4 * R_SU2_deriv K ^ 2
        + 6 * (K * R_SU2_deriv K - R_SU2 K) / K ^ 3) K := by
  have hR : HasDerivAt R_SU2 (R_SU2_deriv K) K := hasDerivAt_R_SU2 hK
  have hR1 : HasDerivAt R_SU2_deriv (R_SU2_deriv2 K) K := hasDerivAt_R_SU2_deriv hK
  have h3inv : HasDerivAt (fun t : ℝ => (3 : ℝ) / t) (-(3 / K ^ 2)) K := by
    have h := (hasDerivAt_inv hK.ne').const_mul 3
    have hfun : (fun t : ℝ => (3 : ℝ) * t⁻¹) = fun t : ℝ => (3 : ℝ) / t := by
      funext t; rw [div_eq_mul_inv]
    rw [hfun] at h
    convert h using 1; ring
  have hcoeff : HasDerivAt (fun t => -(4 * R_SU2 t + 3 / t))
      (-(4 * R_SU2_deriv K + -(3 / K ^ 2))) K :=
    ((hR.const_mul 4).add h3inv).neg
  have hterm1 := hcoeff.mul hR1
  have hterm2 : HasDerivAt (fun t => 3 * R_SU2 t / t ^ 2)
      ((3 * R_SU2_deriv K * K ^ 2 - 3 * R_SU2 K * (2 * K)) / (K ^ 2) ^ 2) K := by
    have hsq : HasDerivAt (fun t : ℝ => t ^ 2) (2 * K) K := by
      simpa using hasDerivAt_pow 2 K
    exact (hR.const_mul 3).div hsq (pow_ne_zero 2 hK.ne')
  have hsum := hterm1.add hterm2
  convert hsum using 1
  field_simp [hK.ne']
  ring

/-- **Kernel-Certified Strict Concavity & Exact Curvature Bounds of `R_SU2`:**
for ALL `K > 0`, `-2 < R_SU2''(K) < 0` (from `BesselFamily`, `turan_order2`, and the `SU(2)`
Haar variance integral alone — zero approximations, zero extra axioms!). -/
theorem R_SU2_strict_concave_and_curvature_bounds {K : ℝ} (hK : 0 < K) :
    -2 < R_SU2_deriv2 K ∧ R_SU2_deriv2 K < 0 := by
  have ⟨_, hR1_pos, hR1_lt_rat, hR1_lt_half⟩ := R_SU2_deriv_bounds hK
  have hR_pos : 0 < R_SU2 K := R_SU2_pos hK
  have hR_lt1 : R_SU2 K < 1 := R_SU2_lt_one hK
  have hlower : -2 < R_SU2_deriv2 K := by
    have hsplit : R_SU2_deriv2 K =
        -(4 * R_SU2 K * R_SU2_deriv K) + 3 * (R_SU2 K / K - R_SU2_deriv K) / K := by
      unfold R_SU2_deriv2; field_simp [hK.ne']; ring
    have hrem_pos : 0 < 3 * (R_SU2 K / K - R_SU2_deriv K) / K :=
      div_pos (mul_pos (by norm_num) (sub_pos.mpr hR1_lt_rat)) hK
    have hprod : 4 * R_SU2 K * R_SU2_deriv K < 2 := by nlinarith
    linarith
  have hupper : R_SU2_deriv2 K < 0 := by
    by_contra hge
    push Not at hge
    set ε : ℝ := K / 2 with hε_def
    have hε : 0 < ε := by positivity
    have hε_lt : ε < K := by linarith [hε_def]
    have hmvt_cont : ContinuousOn R_SU2_deriv_all (Set.Icc 0 ε) :=
      continuous_R_SU2_deriv_all.continuousOn
    have hmvt_deriv : ∀ t ∈ Set.Ioo 0 ε, HasDerivAt R_SU2_deriv_all (R_SU2_deriv2 t) t := by
      intro t ht
      have hev : R_SU2_deriv_all =ᶠ[𝓝 t] R_SU2_deriv := by
        filter_upwards [Ioi_mem_nhds ht.1] with x hx
        exact R_SU2_deriv_all_eq hx
      exact (hasDerivAt_R_SU2_deriv ht.1).congr_of_eventuallyEq hev
    obtain ⟨c, hcIoo, hcSlope⟩ :=
      exists_hasDerivAt_eq_slope R_SU2_deriv_all R_SU2_deriv2 hε hmvt_cont hmvt_deriv
    have hc_neg : R_SU2_deriv2 c < 0 := by
      rw [hcSlope, R_SU2_deriv_all_zero, R_SU2_deriv_all_eq hε, sub_zero]
      have hlt_half := (R_SU2_deriv_bounds hε).2.2.2
      exact div_neg_of_neg_of_pos (sub_neg.mpr hlt_half) hε
    have hc_lt_K : c < K := lt_trans hcIoo.2 hε_lt
    have hcont2 : ContinuousOn R_SU2_deriv2 (Set.Icc c K) := fun t ht =>
      (hasDerivAt_R_SU2_deriv2 (lt_of_lt_of_le hcIoo.1 ht.1)).continuousAt.continuousWithinAt
    have hderiv2 : ∀ t ∈ Set.Ioc c K,
        HasDerivAt R_SU2_deriv2
          (-(4 * R_SU2 t + 3 / t) * R_SU2_deriv2 t
            - 4 * R_SU2_deriv t ^ 2
            + 6 * (t * R_SU2_deriv t - R_SU2 t) / t ^ 3) t :=
      fun t ht => hasDerivAt_R_SU2_deriv2 (lt_trans hcIoo.1 ht.1)
    exact no_nonneg_of_neg_start_and_neg_deriv_at_zeros hc_lt_K hcont2 hderiv2 hc_neg hge
      (fun t ht hzt => by
        have ht_pos : 0 < t := lt_trans hcIoo.1 ht.1
        have ⟨_, h1p, h1lt, _⟩ := R_SU2_deriv_bounds ht_pos
        rw [hzt, mul_zero, zero_sub]
        have hnum_neg : t * R_SU2_deriv t - R_SU2 t < 0 := by
          have := (lt_div_iff₀ ht_pos).mp h1lt
          linarith
        have hterm2_neg : 6 * (t * R_SU2_deriv t - R_SU2 t) / t ^ 3 < 0 :=
          div_neg_of_neg_of_pos (by linarith) (pow_pos ht_pos 3)
        have hterm1_pos : 0 < 4 * R_SU2_deriv t ^ 2 := by positivity
        linarith)
  exact ⟨hlower, hupper⟩

/-! ### 2B. Extensive-Plug-In No-Go Theorem (Formal Proof Why Intensive `K̄_AB` Is Mandatory) -/

/-- **Extensive-Plug-In No-Go Theorem (`U(1)` & `SU(2)`):**
For EVERY boundary link count `m ≥ 2` (`m = |∂(A, B)| ~ b^{d-1}`) and EVERY positive per-bond
coupling `Kbar > 0`, plugging the extensive sum `m * Kbar` inside concave bounded `R_G` strictly
breaks block-size invariance (`R_G(m * Kbar) < m * R_G(Kbar)`), with relative driving-force
loss strictly exceeding `1 - 1 / (m * R_G(Kbar))`. -/
theorem extensive_plugin_nogo_u1_su2 {m : ℕ} (hm : 2 ≤ m) {Kbar : ℝ} (hK : 0 < Kbar) :
    (R_U1 ((m : ℝ) * Kbar) < (m : ℝ) * R_U1 Kbar ∧
     1 - 1 / ((m : ℝ) * R_U1 Kbar) < 1 - R_U1 ((m : ℝ) * Kbar) / ((m : ℝ) * R_U1 Kbar)) ∧
    (R_SU2 ((m : ℝ) * Kbar) < (m : ℝ) * R_SU2 Kbar ∧
     1 - 1 / ((m : ℝ) * R_SU2 Kbar) < 1 - R_SU2 ((m : ℝ) * Kbar) / ((m : ℝ) * R_SU2 Kbar)) := by
  have hm_gt1 : (1 : ℝ) < (m : ℝ) := by exact_mod_cast (by omega : 1 < m)
  have hm_pos : (0 : ℝ) < (m : ℝ) := by linarith
  have hmK : 0 < (m : ℝ) * Kbar := mul_pos hm_pos hK
  have hlt_mK : Kbar < (m : ℝ) * Kbar := by nlinarith
  -- U(1) branch via `ratio_strictMonoOn` (`K / R0 K` strictly increasing)
  have hU1_pos : 0 < R_U1 Kbar := by rw [R_U1_eq_R0]; exact div_pos (I1_pos Kbar hK) (I0_pos Kbar)
  have hU1_mpos : 0 < R_U1 ((m : ℝ) * Kbar) := by
    rw [R_U1_eq_R0]; exact div_pos (I1_pos _ hmK) (I0_pos _)
  have hU1_lt1 : R_U1 ((m : ℝ) * Kbar) < 1 := by
    rw [R_U1_eq_R0]
    have h1 := R0_deriv_pos ((m : ℝ) * Kbar) hmK
    have h2 : R0 ((m : ℝ) * Kbar) ^ 2 < 1 := by
      have : 0 < R0 ((m : ℝ) * Kbar) / ((m : ℝ) * Kbar) := by
        rw [← R_U1_eq_R0]; exact div_pos hU1_mpos hmK
      linarith
    have h3 : 0 < R0 ((m : ℝ) * Kbar) := by rw [← R_U1_eq_R0]; exact hU1_mpos
    nlinarith
  have hU1_sub : R_U1 ((m : ℝ) * Kbar) < (m : ℝ) * R_U1 Kbar := by
    have hrat := ratio_strictMonoOn (Set.mem_Ioi.mpr hK) (Set.mem_Ioi.mpr hmK) hlt_mK
    dsimp only at hrat
    rw [← R_U1_eq_R0, ← R_U1_eq_R0] at hrat
    have h1 := (div_lt_div_iff₀ hU1_pos hU1_mpos).mp hrat
    nlinarith
  have hU1_loss : 1 - 1 / ((m : ℝ) * R_U1 Kbar) <
      1 - R_U1 ((m : ℝ) * Kbar) / ((m : ℝ) * R_U1 Kbar) := by
    have hdiv := div_lt_div_of_pos_right hU1_lt1 (mul_pos hm_pos hU1_pos)
    linarith
  -- SU(2) branch via `R_SU2_div_id_strictAntiOn`
  have hS_pos : 0 < R_SU2 Kbar := R_SU2_pos hK
  have hS_lt1 : R_SU2 ((m : ℝ) * Kbar) < 1 := R_SU2_lt_one hmK
  have hS_sub : R_SU2 ((m : ℝ) * Kbar) < (m : ℝ) * R_SU2 Kbar := by
    have hrat := R_SU2_div_id_strictAntiOn (Set.mem_Ioi.mpr hK) (Set.mem_Ioi.mpr hmK) hlt_mK
    have h1 := (div_lt_div_iff₀ hmK hK).mp hrat
    nlinarith
  have hS_loss : 1 - 1 / ((m : ℝ) * R_SU2 Kbar) <
      1 - R_SU2 ((m : ℝ) * Kbar) / ((m : ℝ) * R_SU2 Kbar) := by
    have hdiv := div_lt_div_of_pos_right hS_lt1 (mul_pos hm_pos hS_pos)
    linarith
  exact ⟨⟨hU1_sub, hU1_loss⟩, ⟨hS_sub, hS_loss⟩⟩

/-! ### 2C. Exact Quadratic Jensen–Taylor Defect Bound & Master Intensive `CliffordCLR` Fidelity Law -/

/-- Weighted mean of `f` on a finite interface `I`. -/
def wMean {ι : Type*} (I : Finset ι) (w f : ι → ℝ) : ℝ :=
  ∑ e ∈ I, w e * f e

/-- Weighted variance of `f` on a finite interface `I`. -/
def wVar {ι : Type*} (I : Finset ι) (w f : ι → ℝ) : ℝ :=
  ∑ e ∈ I, w e * (f e - wMean I w f) ^ 2

/-- Weighted covariance of `f, g` on a finite interface `I`. -/
def wCov {ι : Type*} (I : Finset ι) (w f g : ι → ℝ) : ℝ :=
  ∑ e ∈ I, w e * (f e - wMean I w f) * (g e - wMean I w g)

/-- Elementary `C²` quadratic Taylor–concavity sandwich on `[a, b]` (zero Taylor-API boilerplate):
if `R` has `R'' ∈ [-M2, 0]` on `[a, b]`, then for all `x, c ∈ [a, b]`:
`-(M2 / 2) * (x - c)² ≤ R x - R c - R' c * (x - c) ≤ 0`. -/
theorem c2_concave_quadratic_sandwich {R R' R'' : ℝ → ℝ} {a b M2 : ℝ}
    (hR' : ∀ t ∈ Set.Icc a b, HasDerivAt R (R' t) t)
    (hR'' : ∀ t ∈ Set.Icc a b, HasDerivAt R' (R'' t) t)
    (hconc : ∀ t ∈ Set.Icc a b, R'' t ≤ 0)
    (hcurv : ∀ t ∈ Set.Icc a b, -M2 ≤ R'' t)
    {x c : ℝ} (hx : x ∈ Set.Icc a b) (hc : c ∈ Set.Icc a b) :
    -(M2 / 2) * (x - c) ^ 2 ≤ R x - R c - R' c * (x - c) ∧
    R x - R c - R' c * (x - c) ≤ 0 := by
  have hR'_anti : AntitoneOn R' (Set.Icc a b) :=
    antitoneOn_of_deriv_nonpos (convex_Icc a b)
      (fun t ht => (hR'' t ht).continuousAt.continuousWithinAt)
      (fun t ht => (hR'' t (interior_subset ht)).differentiableAt.differentiableWithinAt)
      (fun t ht => by rw [(hR'' t (interior_subset ht)).deriv]; exact hconc t (interior_subset ht))
  -- Upper bound via `g(t) = R t - R c - R' c * (t - c)`
  let g : ℝ → ℝ := fun t => R t - R c - R' c * (t - c)
  have hg_deriv : ∀ t ∈ Set.Icc a b, HasDerivAt g (R' t - R' c) t := fun t ht => by
    have h1 := ((hR' t ht).sub_const (R c)).sub
      (((hasDerivAt_id t).sub_const c).const_mul (R' c))
    convert h1 using 1; ring
  have hupper : g x ≤ 0 := by
    have hgc : g c = 0 := by simp [g]
    rcases le_total c x with hcx | hxc
    · have hanti : AntitoneOn g (Set.Icc c x) :=
        antitoneOn_of_deriv_nonpos (convex_Icc c x)
          (fun t ht => (hg_deriv t ⟨hc.1.trans ht.1, ht.2.trans hx.2⟩).continuousAt.continuousWithinAt)
          (fun t ht => (hg_deriv t ⟨hc.1.trans (interior_subset ht).1, (interior_subset ht).2.trans hx.2⟩).differentiableAt.differentiableWithinAt)
          (fun t ht => by
            have ht' : t ∈ Set.Icc a b := ⟨hc.1.trans (interior_subset ht).1, (interior_subset ht).2.trans hx.2⟩
            rw [(hg_deriv t ht').deriv]
            exact sub_nonpos.mpr (hR'_anti hc ht' (interior_subset ht).1))
      simpa [hgc] using hanti ⟨le_rfl, hcx⟩ ⟨hcx, le_rfl⟩ hcx
    · have hmono : MonotoneOn g (Set.Icc x c) :=
        monotoneOn_of_deriv_nonneg (convex_Icc x c)
          (fun t ht => (hg_deriv t ⟨hx.1.trans ht.1, ht.2.trans hc.2⟩).continuousAt.continuousWithinAt)
          (fun t ht => (hg_deriv t ⟨hx.1.trans (interior_subset ht).1, (interior_subset ht).2.trans hc.2⟩).differentiableAt.differentiableWithinAt)
          (fun t ht => by
            have ht' : t ∈ Set.Icc a b := ⟨hx.1.trans (interior_subset ht).1, (interior_subset ht).2.trans hc.2⟩
            rw [(hg_deriv t ht').deriv]
            exact sub_nonneg.mpr (hR'_anti ht' hc (interior_subset ht).2))
      simpa [hgc] using hmono ⟨le_rfl, hxc⟩ ⟨hxc, le_rfl⟩ hxc
  -- Lower bound via `h(t) = g(t) + (M2 / 2) * (t - c)²`
  let h : ℝ → ℝ := fun t => g t + (M2 / 2) * (t - c) ^ 2
  let h' : ℝ → ℝ := fun t => R' t - R' c + M2 * (t - c)
  have hh_deriv : ∀ t ∈ Set.Icc a b, HasDerivAt h (h' t) t := fun t ht => by
    have h2 : HasDerivAt (fun t => (M2 / 2) * (t - c) ^ 2) (M2 * (t - c)) t := by
      have hsq := ((hasDerivAt_id t).sub_const c).pow 2
      have hm := hsq.const_mul (M2 / 2)
      convert hm using 1; simp only [id_eq]; ring
    exact (hg_deriv t ht).add h2
  have hh'_deriv : ∀ t ∈ Set.Icc a b, HasDerivAt h' (R'' t + M2) t := fun t ht => by
    have h2 : HasDerivAt (fun t => M2 * (t - c)) M2 t := by
      have hm := ((hasDerivAt_id t).sub_const c).const_mul M2
      convert hm using 1; ring
    exact ((hR'' t ht).sub_const (R' c)).add h2
  have hh'_mono : MonotoneOn h' (Set.Icc a b) :=
    monotoneOn_of_deriv_nonneg (convex_Icc a b)
      (fun t ht => (hh'_deriv t ht).continuousAt.continuousWithinAt)
      (fun t ht => (hh'_deriv t (interior_subset ht)).differentiableAt.differentiableWithinAt)
      (fun t ht => by
        rw [(hh'_deriv t (interior_subset ht)).deriv]
        linarith [hcurv t (interior_subset ht)])
  have hlower : 0 ≤ h x := by
    have hhc : h c = 0 := by simp [h, g]
    have hh'c : h' c = 0 := by simp [h']
    rcases le_total c x with hcx | hxc
    · have hmono : MonotoneOn h (Set.Icc c x) :=
        monotoneOn_of_deriv_nonneg (convex_Icc c x)
          (fun t ht => (hh_deriv t ⟨hc.1.trans ht.1, ht.2.trans hx.2⟩).continuousAt.continuousWithinAt)
          (fun t ht => (hh_deriv t ⟨hc.1.trans (interior_subset ht).1, (interior_subset ht).2.trans hx.2⟩).differentiableAt.differentiableWithinAt)
          (fun t ht => by
            have ht' : t ∈ Set.Icc a b := ⟨hc.1.trans (interior_subset ht).1, (interior_subset ht).2.trans hx.2⟩
            rw [(hh_deriv t ht').deriv, ← hh'c]
            exact hh'_mono hc ht' (interior_subset ht).1)
      simpa [hhc] using hmono ⟨le_rfl, hcx⟩ ⟨hcx, le_rfl⟩ hcx
    · have hanti : AntitoneOn h (Set.Icc x c) :=
        antitoneOn_of_deriv_nonpos (convex_Icc x c)
          (fun t ht => (hh_deriv t ⟨hx.1.trans ht.1, ht.2.trans hc.2⟩).continuousAt.continuousWithinAt)
          (fun t ht => (hh_deriv t ⟨hx.1.trans (interior_subset ht).1, (interior_subset ht).2.trans hc.2⟩).differentiableAt.differentiableWithinAt)
          (fun t ht => by
            have ht' : t ∈ Set.Icc a b := ⟨hx.1.trans (interior_subset ht).1, (interior_subset ht).2.trans hc.2⟩
            rw [(hh_deriv t ht').deriv, ← hh'c]
            exact hh'_mono ht' hc (interior_subset ht).2)
      simpa [hhc] using hanti ⟨le_rfl, hxc⟩ ⟨hxc, le_rfl⟩ hxc
  exact ⟨by dsimp [h, g] at hlower; linarith, hupper⟩

/-- **Exact Quadratic Jensen–Taylor Defect Bound on Any Weighted Interface:**
`0 ≤ R(Kbar) - ∑ w_e R(K_e) ≤ (M2 / 2) * Var_w(K)`. -/
theorem jensen_quadratic_defect_bound {ι : Type*} (I : Finset ι) (w K : ι → ℝ)
    {R R' R'' : ℝ → ℝ} {a b M2 : ℝ}
    (hw_nonneg : ∀ e ∈ I, 0 ≤ w e) (hw_sum : ∑ e ∈ I, w e = 1)
    (hK_mem : ∀ e ∈ I, K e ∈ Set.Icc a b)
    (hR' : ∀ t ∈ Set.Icc a b, HasDerivAt R (R' t) t)
    (hR'' : ∀ t ∈ Set.Icc a b, HasDerivAt R' (R'' t) t)
    (hconc : ∀ t ∈ Set.Icc a b, R'' t ≤ 0)
    (hcurv : ∀ t ∈ Set.Icc a b, -M2 ≤ R'' t) :
    0 ≤ R (wMean I w K) - wMean I w (R ∘ K) ∧
    R (wMean I w K) - wMean I w (R ∘ K) ≤ (M2 / 2) * wVar I w K := by
  set Kbar : ℝ := wMean I w K
  have hKbar_mem : Kbar ∈ Set.Icc a b := by
    constructor
    · calc a = (∑ e ∈ I, w e) * a := by rw [hw_sum, one_mul]
        _ = ∑ e ∈ I, w e * a := Finset.sum_mul I w a
        _ ≤ ∑ e ∈ I, w e * K e :=
          Finset.sum_le_sum fun e he => mul_le_mul_of_nonneg_left (hK_mem e he).1 (hw_nonneg e he)
    · calc ∑ e ∈ I, w e * K e
          ≤ ∑ e ∈ I, w e * b :=
            Finset.sum_le_sum fun e he => mul_le_mul_of_nonneg_left (hK_mem e he).2 (hw_nonneg e he)
        _ = (∑ e ∈ I, w e) * b := (Finset.sum_mul I w b).symm
        _ = b := by rw [hw_sum, one_mul]
  have hlin0 : ∑ e ∈ I, w e * (K e - Kbar) = 0 := by
    have : ∑ e ∈ I, w e * (K e - Kbar) = (∑ e ∈ I, w e * K e) - (∑ e ∈ I, w e) * Kbar := by
      simp_rw [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul]
    rw [this, hw_sum, one_mul]; exact sub_self Kbar
  have hsum_eq : wMean I w (R ∘ K) - R Kbar =
      ∑ e ∈ I, w e * (R (K e) - R Kbar - R' Kbar * (K e - Kbar)) := by
    have h1 : ∑ e ∈ I, w e * (R (K e) - R Kbar - R' Kbar * (K e - Kbar)) =
        (∑ e ∈ I, w e * R (K e)) - (∑ e ∈ I, w e) * R Kbar -
          R' Kbar * (∑ e ∈ I, w e * (K e - Kbar)) := by
      have hpt : ∀ e ∈ I, w e * (R (K e) - R Kbar - R' Kbar * (K e - Kbar)) =
          w e * R (K e) - w e * R Kbar - R' Kbar * (w e * (K e - Kbar)) := fun e _ => by ring
      rw [Finset.sum_congr rfl hpt]
      simp only [Finset.sum_sub_distrib, ← Finset.sum_mul, ← Finset.mul_sum]
    rw [h1, hw_sum, one_mul, hlin0, mul_zero, sub_zero]
    rfl
  have hlo : -(M2 / 2) * wVar I w K ≤ wMean I w (R ∘ K) - R Kbar := by
    rw [hsum_eq]
    calc -(M2 / 2) * wVar I w K
        = ∑ e ∈ I, w e * (-(M2 / 2) * (K e - Kbar) ^ 2) := by
          unfold wVar; rw [Finset.mul_sum]
          exact Finset.sum_congr rfl fun _ _ => by ring
      _ ≤ ∑ e ∈ I, w e * (R (K e) - R Kbar - R' Kbar * (K e - Kbar)) := by
          refine Finset.sum_le_sum fun e he => mul_le_mul_of_nonneg_left
            (c2_concave_quadratic_sandwich hR' hR'' hconc hcurv (hK_mem e he) hKbar_mem).1
            (hw_nonneg e he)
  have hhi : wMean I w (R ∘ K) - R Kbar ≤ 0 := by
    rw [hsum_eq]
    exact Finset.sum_nonpos fun e he => mul_nonpos_of_nonneg_of_nonpos (hw_nonneg e he)
      (c2_concave_quadratic_sandwich hR' hR'' hconc hcurv (hK_mem e he) hKbar_mem).2
  exact ⟨by linarith, by linarith⟩

/-- **Weighted Covariance–Lipschitz Bound:**
`|Cov_w(c, R ∘ K)| ≤ L1 * √(Var_w(c) * Var_w(K))` whenever `R` is `L1`-Lipschitz on `[a, b]`
(`|R x - R y| ≤ L1 * |x - y|`). -/
theorem wCov_lipschitz_bound {ι : Type*} (I : Finset ι) (w c K : ι → ℝ)
    {R : ℝ → ℝ} {a b L1 : ℝ}
    (hw_nonneg : ∀ e ∈ I, 0 ≤ w e) (hw_sum : ∑ e ∈ I, w e = 1)
    (hK_mem : ∀ e ∈ I, K e ∈ Set.Icc a b) (hL1 : 0 ≤ L1)
    (hLip : ∀ x ∈ Set.Icc a b, ∀ y ∈ Set.Icc a b, |R x - R y| ≤ L1 * |x - y|) :
    |wCov I w c (R ∘ K)| ≤ L1 * Real.sqrt (wVar I w c * wVar I w K) := by
  set cbar := wMean I w c
  set Kbar := wMean I w K
  set Rbar := wMean I w (R ∘ K)
  have hKbar_mem : Kbar ∈ Set.Icc a b := by
    constructor
    · calc a = ∑ e ∈ I, w e * a := by rw [← Finset.sum_mul, hw_sum, one_mul]
        _ ≤ ∑ e ∈ I, w e * K e := Finset.sum_le_sum fun e he =>
          mul_le_mul_of_nonneg_left (hK_mem e he).1 (hw_nonneg e he)
    · calc ∑ e ∈ I, w e * K e ≤ ∑ e ∈ I, w e * b := Finset.sum_le_sum fun e he =>
          mul_le_mul_of_nonneg_left (hK_mem e he).2 (hw_nonneg e he)
        _ = b := by rw [← Finset.sum_mul, hw_sum, one_mul]
  -- Shift-invariance of covariance: `Cov_w(c, R∘K) = ∑ w_e (c_e - cbar) (R(K_e) - R(Kbar))`
  have hshift : wCov I w c (R ∘ K) =
      ∑ e ∈ I, w e * (c e - cbar) * (R (K e) - R Kbar) := by
    have h0 : ∑ e ∈ I, w e * (c e - cbar) * (Rbar - R Kbar) = 0 := by
      have hlin : ∑ e ∈ I, w e * (c e - cbar) = 0 := by
        have : ∑ e ∈ I, w e * (c e - cbar) = (∑ e ∈ I, w e * c e) - (∑ e ∈ I, w e) * cbar := by
          simp_rw [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul]
        rw [this, hw_sum, one_mul]; exact sub_self cbar
      rw [← Finset.sum_mul, hlin, zero_mul]
    have hdiff : (∑ e ∈ I, w e * (c e - cbar) * (R (K e) - R Kbar)) - wCov I w c (R ∘ K) =
        ∑ e ∈ I, w e * (c e - cbar) * (Rbar - R Kbar) := by
      unfold wCov
      rw [← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl fun e _ => by simp only [Function.comp_apply]; ring
    linarith
  rw [hshift]
  have h1 : |∑ e ∈ I, w e * (c e - cbar) * (R (K e) - R Kbar)| ≤
      L1 * ∑ e ∈ I, (Real.sqrt (w e) * |c e - cbar|) * (Real.sqrt (w e) * |K e - Kbar|) := by
    calc |∑ e ∈ I, w e * (c e - cbar) * (R (K e) - R Kbar)|
        ≤ ∑ e ∈ I, |w e * (c e - cbar) * (R (K e) - R Kbar)| := Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ e ∈ I, L1 * ((Real.sqrt (w e) * |c e - cbar|) * (Real.sqrt (w e) * |K e - Kbar|)) := by
          refine Finset.sum_le_sum fun e he => ?_
          rw [abs_mul, abs_mul, abs_of_nonneg (hw_nonneg e he)]
          have hl := hLip (K e) (hK_mem e he) Kbar hKbar_mem
          have hsq : Real.sqrt (w e) * Real.sqrt (w e) = w e := Real.mul_self_sqrt (hw_nonneg e he)
          calc w e * |c e - cbar| * |R (K e) - R Kbar|
              ≤ w e * |c e - cbar| * (L1 * |K e - Kbar|) :=
                mul_le_mul_of_nonneg_left hl (mul_nonneg (hw_nonneg e he) (abs_nonneg _))
            _ = L1 * ((Real.sqrt (w e) * |c e - cbar|) * (Real.sqrt (w e) * |K e - Kbar|)) := by
                calc w e * |c e - cbar| * (L1 * |K e - Kbar|)
                    = (Real.sqrt (w e) * Real.sqrt (w e)) * |c e - cbar| * (L1 * |K e - Kbar|) := by rw [hsq]
                  _ = L1 * ((Real.sqrt (w e) * |c e - cbar|) * (Real.sqrt (w e) * |K e - Kbar|)) := by ring
      _ = L1 * ∑ e ∈ I, (Real.sqrt (w e) * |c e - cbar|) * (Real.sqrt (w e) * |K e - Kbar|) :=
          (Finset.mul_sum _ _ _).symm
  have hcs := Finset.sum_mul_sq_le_sq_mul_sq I
    (fun e => Real.sqrt (w e) * |c e - cbar|) (fun e => Real.sqrt (w e) * |K e - Kbar|)
  have hsqC : ∑ e ∈ I, (Real.sqrt (w e) * |c e - cbar|) ^ 2 = wVar I w c := by
    refine Finset.sum_congr rfl fun e he => ?_
    rw [mul_pow, Real.sq_sqrt (hw_nonneg e he), sq_abs]
  have hsqK : ∑ e ∈ I, (Real.sqrt (w e) * |K e - Kbar|) ^ 2 = wVar I w K := by
    refine Finset.sum_congr rfl fun e he => ?_
    rw [mul_pow, Real.sq_sqrt (hw_nonneg e he), sq_abs]
  rw [hsqC, hsqK] at hcs
  have h2 : ∑ e ∈ I, (Real.sqrt (w e) * |c e - cbar|) * (Real.sqrt (w e) * |K e - Kbar|) ≤
      Real.sqrt (wVar I w c * wVar I w K) := Real.le_sqrt_of_sq_le hcs
  exact h1.trans (mul_le_mul_of_nonneg_left h2 hL1)

/-- Exact 3-term algebraic decomposition of microscopic interface-averaged `CliffordCLR` drift
minus intensive macroscopic `CliffordCLR` drift (the linear decay `-2 K / r_eff` cancels identically!). -/
theorem intensive_clr_three_term_identity {ι : Type*} (I : Finset ι) (w c K : ι → ℝ)
    (R : ℝ → ℝ) (η rEff cMacro : ℝ) (hw_sum : ∑ e ∈ I, w e = 1) :
    (∑ e ∈ I, w e * (η * (c e * R (K e) - 2 * K e / rEff))) -
      η * (cMacro * R (wMean I w K) - 2 * wMean I w K / rEff) =
      η * (wCov I w c (R ∘ K) +
           wMean I w c * (wMean I w (R ∘ K) - R (wMean I w K)) +
           (wMean I w c - cMacro) * R (wMean I w K)) := by
  set cbar := wMean I w c
  set Kbar := wMean I w K
  set Rbar := wMean I w (R ∘ K)
  have hcov_expand : wCov I w c (R ∘ K) =
      (∑ e ∈ I, w e * (c e * R (K e))) - cbar * Rbar := by
    unfold wCov
    have hpt : ∀ e ∈ I, w e * (c e - wMean I w c) * ((R ∘ K) e - wMean I w (R ∘ K)) =
        w e * (c e * R (K e)) - Rbar * (w e * c e) - cbar * (w e * R (K e)) +
        (cbar * Rbar) * w e := fun e _ => by
      simp only [Function.comp_apply]; change w e * (c e - cbar) * (R (K e) - Rbar) = _; ring
    rw [Finset.sum_congr rfl hpt]
    simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]
    change (∑ e ∈ I, w e * (c e * R (K e))) - Rbar * cbar - cbar * Rbar +
        cbar * Rbar * (∑ e ∈ I, w e) = (∑ e ∈ I, w e * (c e * R (K e))) - cbar * Rbar
    rw [hw_sum]; ring
  have hlin : ∑ e ∈ I, w e * (η * (c e * R (K e) - 2 * K e / rEff)) =
      η * ((∑ e ∈ I, w e * (c e * R (K e))) - 2 * Kbar / rEff) := by
    have hpt : ∀ e ∈ I, w e * (η * (c e * R (K e) - 2 * K e / rEff)) =
        η * (w e * (c e * R (K e))) - (2 * η / rEff) * (w e * K e) := fun e _ => by ring
    rw [Finset.sum_congr rfl hpt, Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum]
    change η * (∑ e ∈ I, w e * (c e * R (K e))) - (2 * η / rEff) * Kbar =
      η * ((∑ e ∈ I, w e * (c e * R (K e))) - 2 * Kbar / rEff)
    ring
  rw [hlin, hcov_expand]
  ring

/-- Helper: `L1`-Lipschitz property from bounded derivative `0 ≤ R' ≤ L1` on `[a, b]`. -/
private lemma lipschitz_of_deriv_bounds {R R' : ℝ → ℝ} {a b L1 : ℝ}
    (hR' : ∀ t ∈ Set.Icc a b, HasDerivAt R (R' t) t)
    (hlo : ∀ t ∈ Set.Icc a b, 0 ≤ R' t) (hhi : ∀ t ∈ Set.Icc a b, R' t ≤ L1)
    {x y : ℝ} (hx : x ∈ Set.Icc a b) (hy : y ∈ Set.Icc a b) :
    |R x - R y| ≤ L1 * |x - y| := by
  have haux : ∀ u v : ℝ, u ∈ Set.Icc a b → v ∈ Set.Icc a b → u < v →
      |R v - R u| ≤ L1 * (v - u) := by
    intro u v hu hv huv
    obtain ⟨ξ, hξ, hslope⟩ := exists_hasDerivAt_eq_slope R R' huv
      (fun t ht => (hR' t ⟨hu.1.trans ht.1, ht.2.trans hv.2⟩).continuousAt.continuousWithinAt)
      (fun t ht => hR' t ⟨hu.1.trans ht.1.le, ht.2.le.trans hv.2⟩)
    have hξ_mem : ξ ∈ Set.Icc a b := ⟨hu.1.trans hξ.1.le, hξ.2.le.trans hv.2⟩
    have hdiff : R v - R u = R' ξ * (v - u) := by
      have := (eq_div_iff (sub_pos.mpr huv).ne').mp hslope; linarith
    rw [hdiff, abs_mul, abs_of_nonneg (hlo ξ hξ_mem), abs_of_pos (sub_pos.mpr huv)]
    exact mul_le_mul_of_nonneg_right (hhi ξ hξ_mem) (sub_pos.mpr huv).le
  rcases lt_trichotomy x y with hxy | rfl | hyx
  · rw [abs_sub_comm (R x), abs_sub_comm x, abs_of_pos (sub_pos.mpr hxy)]
    exact haux x y hx hy hxy
  · simp
  · rw [abs_of_pos (sub_pos.mpr hyx)]
    exact haux y x hy hx hyx

/-- **Master Intensive `CliffordCLR` Scaling Fidelity Law (General Concave `C²` Response):**
combines the exact 3-term decomposition with the Lipschitz covariance bound and quadratic Jensen
curvature bound; linear decay `-2 K / r_eff` cancels with zero error! -/
theorem intensive_cliffordCLR_scaling_fidelity_general {ι : Type*} (I : Finset ι) (w c K : ι → ℝ)
    {R R' R'' : ℝ → ℝ} {a b L1 M2 η rEff cMacro : ℝ}
    (hη : 0 < η) (hw_nonneg : ∀ e ∈ I, 0 ≤ w e) (hw_sum : ∑ e ∈ I, w e = 1)
    (hK_mem : ∀ e ∈ I, K e ∈ Set.Icc a b)
    (hR' : ∀ t ∈ Set.Icc a b, HasDerivAt R (R' t) t)
    (hR'' : ∀ t ∈ Set.Icc a b, HasDerivAt R' (R'' t) t)
    (hR'_lo : ∀ t ∈ Set.Icc a b, 0 ≤ R' t) (hR'_hi : ∀ t ∈ Set.Icc a b, R' t ≤ L1)
    (hL1 : 0 ≤ L1)
    (hconc : ∀ t ∈ Set.Icc a b, R'' t ≤ 0) (hcurv : ∀ t ∈ Set.Icc a b, -M2 ≤ R'' t) :
    |(∑ e ∈ I, w e * (η * (c e * R (K e) - 2 * K e / rEff))) -
      η * (cMacro * R (wMean I w K) - 2 * wMean I w K / rEff)| ≤
      η * (L1 * Real.sqrt (wVar I w c * wVar I w K) +
           (M2 / 2) * |wMean I w c| * wVar I w K +
           |wMean I w c - cMacro| * |R (wMean I w K)|) := by
  rw [intensive_clr_three_term_identity I w c K R η rEff cMacro hw_sum, abs_mul, abs_of_pos hη]
  refine mul_le_mul_of_nonneg_left ?_ hη.le
  have hcov := wCov_lipschitz_bound I w c K hw_nonneg hw_sum hK_mem hL1
    (fun x hx y hy => lipschitz_of_deriv_bounds hR' hR'_lo hR'_hi hx hy)
  have hj := jensen_quadratic_defect_bound I w K hw_nonneg hw_sum hK_mem hR' hR'' hconc hcurv
  have hj_abs : |wMean I w (R ∘ K) - R (wMean I w K)| ≤ (M2 / 2) * wVar I w K := by
    rw [abs_sub_comm, abs_of_nonneg hj.1]; exact hj.2
  calc |wCov I w c (R ∘ K) + wMean I w c * (wMean I w (R ∘ K) - R (wMean I w K)) +
        (wMean I w c - cMacro) * R (wMean I w K)|
      ≤ |wCov I w c (R ∘ K) + wMean I w c * (wMean I w (R ∘ K) - R (wMean I w K))| +
        |(wMean I w c - cMacro) * R (wMean I w K)| := abs_add_le _ _
    _ ≤ (|wCov I w c (R ∘ K)| + |wMean I w c * (wMean I w (R ∘ K) - R (wMean I w K))|) +
        |(wMean I w c - cMacro) * R (wMean I w K)| := by
        linarith [abs_add_le (wCov I w c (R ∘ K)) (wMean I w c * (wMean I w (R ∘ K) - R (wMean I w K)))]
    _ = |wCov I w c (R ∘ K)| + |wMean I w c| * |wMean I w (R ∘ K) - R (wMean I w K)| +
        |wMean I w c - cMacro| * |R (wMean I w K)| := by rw [abs_mul, abs_mul]
    _ ≤ L1 * Real.sqrt (wVar I w c * wVar I w K) +
        (M2 / 2) * |wMean I w c| * wVar I w K +
        |wMean I w c - cMacro| * |R (wMean I w K)| := by
        have hmul := mul_le_mul_of_nonneg_left hj_abs (abs_nonneg (wMean I w c))
        linarith

/-- **Concrete `U(1)` & `SU(2)` Instantiation of the Intensive `CliffordCLR` Scaling Fidelity Law:**
for ANY positive interval `[a, b] ⊂ (0, ∞)` and weighted interface `I`, certifies the exact
error envelopes with kernel-proven constants `(L1, M2) = (1/2, 1)` for `U(1)` and `(1/2, 2)`
for `SU(2)`. -/
theorem intensive_cliffordCLR_scaling_fidelity_u1_su2 {ι : Type*} (I : Finset ι) (w c K : ι → ℝ)
    {a b η rEff cMacro : ℝ} (ha : 0 < a) (hη : 0 < η)
    (hw_nonneg : ∀ e ∈ I, 0 ≤ w e) (hw_sum : ∑ e ∈ I, w e = 1)
    (hK_mem : ∀ e ∈ I, K e ∈ Set.Icc a b) :
    (|(∑ e ∈ I, w e * alignedCliffordCLR_U1 η rEff (c e) (K e)) -
      alignedCliffordCLR_U1 η rEff cMacro (wMean I w K)| ≤
      η * ((1 / 2 : ℝ) * Real.sqrt (wVar I w c * wVar I w K) +
           (1 / 2 : ℝ) * |wMean I w c| * wVar I w K +
           |wMean I w c - cMacro| * R_U1 (wMean I w K))) ∧
    (|(∑ e ∈ I, w e * alignedCliffordCLR_SU2 η rEff (c e) (K e)) -
      alignedCliffordCLR_SU2 η rEff cMacro (wMean I w K)| ≤
      η * ((1 / 2 : ℝ) * Real.sqrt (wVar I w c * wVar I w K) +
           (1 : ℝ) * |wMean I w c| * wVar I w K +
           |wMean I w c - cMacro| * R_SU2 (wMean I w K))) := by
  have hKbar_pos : 0 < wMean I w K := by
    calc 0 < a := ha
      _ = ∑ e ∈ I, w e * a := by rw [← Finset.sum_mul, hw_sum, one_mul]
      _ ≤ ∑ e ∈ I, w e * K e := Finset.sum_le_sum fun e he =>
        mul_le_mul_of_nonneg_left (hK_mem e he).1 (hw_nonneg e he)
  have hU1_pos : 0 < R_U1 (wMean I w K) := by
    rw [R_U1_eq_R0]; exact div_pos (I1_pos _ hKbar_pos) (I0_pos _)
  have hSU2_pos : 0 < R_SU2 (wMean I w K) := R_SU2_pos hKbar_pos
  have hU1 := intensive_cliffordCLR_scaling_fidelity_general (R := R_U1) (R' := R_U1_deriv)
    (R'' := R_U1_deriv2) (a := a) (b := b) (L1 := 1 / 2) (M2 := 1) (η := η) (rEff := rEff)
    (cMacro := cMacro) I w c K hη hw_nonneg hw_sum hK_mem
    (fun t ht => (R_U1_deriv_bounds (lt_of_lt_of_le ha ht.1)).1)
    (fun t ht => hasDerivAt_R_U1_deriv (lt_of_lt_of_le ha ht.1))
    (fun t ht => (R_U1_deriv_bounds (lt_of_lt_of_le ha ht.1)).2.1.le)
    (fun t ht => (R_U1_deriv_bounds (lt_of_lt_of_le ha ht.1)).2.2.2.le)
    (by norm_num)
    (fun t ht => (R_U1_strict_concave_and_curvature_bounds (lt_of_lt_of_le ha ht.1)).2.le)
    (fun t ht => (R_U1_strict_concave_and_curvature_bounds (lt_of_lt_of_le ha ht.1)).1.le)
  have hSU2 := intensive_cliffordCLR_scaling_fidelity_general (R := R_SU2) (R' := R_SU2_deriv)
    (R'' := R_SU2_deriv2) (a := a) (b := b) (L1 := 1 / 2) (M2 := 2) (η := η) (rEff := rEff)
    (cMacro := cMacro) I w c K hη hw_nonneg hw_sum hK_mem
    (fun t ht => (R_SU2_deriv_bounds (lt_of_lt_of_le ha ht.1)).1)
    (fun t ht => hasDerivAt_R_SU2_deriv (lt_of_lt_of_le ha ht.1))
    (fun t ht => (R_SU2_deriv_bounds (lt_of_lt_of_le ha ht.1)).2.1.le)
    (fun t ht => (R_SU2_deriv_bounds (lt_of_lt_of_le ha ht.1)).2.2.2.le)
    (by norm_num)
    (fun t ht => (R_SU2_strict_concave_and_curvature_bounds (lt_of_lt_of_le ha ht.1)).2.le)
    (fun t ht => (R_SU2_strict_concave_and_curvature_bounds (lt_of_lt_of_le ha ht.1)).1.le)
  rw [abs_of_pos hU1_pos] at hU1
  rw [abs_of_pos hSU2_pos] at hSU2
  simpa [alignedCliffordCLR_U1, alignedCliffordCLR_SU2] using And.intro hU1 hSU2

/-- Concrete quadratic Jensen–Taylor defect sandwich instantiated on `R_U1` (`M2 = 1`) and
`R_SU2` (`M2 = 2`). -/
theorem jensen_quadratic_defect_u1_su2 {ι : Type*} (I : Finset ι) (w K : ι → ℝ) {a b : ℝ}
    (ha : 0 < a) (hw_nonneg : ∀ e ∈ I, 0 ≤ w e) (hw_sum : ∑ e ∈ I, w e = 1)
    (hK_mem : ∀ e ∈ I, K e ∈ Set.Icc a b) :
    (0 ≤ R_U1 (wMean I w K) - wMean I w (R_U1 ∘ K) ∧
     R_U1 (wMean I w K) - wMean I w (R_U1 ∘ K) ≤ (1 / 2 : ℝ) * wVar I w K) ∧
    (0 ≤ R_SU2 (wMean I w K) - wMean I w (R_SU2 ∘ K) ∧
     R_SU2 (wMean I w K) - wMean I w (R_SU2 ∘ K) ≤ (1 : ℝ) * wVar I w K) := by
  have hU1 := jensen_quadratic_defect_bound (R := R_U1) (R' := R_U1_deriv) (R'' := R_U1_deriv2)
    (a := a) (b := b) (M2 := 1) I w K hw_nonneg hw_sum hK_mem
    (fun t ht => (R_U1_deriv_bounds (lt_of_lt_of_le ha ht.1)).1)
    (fun t ht => hasDerivAt_R_U1_deriv (lt_of_lt_of_le ha ht.1))
    (fun t ht => (R_U1_strict_concave_and_curvature_bounds (lt_of_lt_of_le ha ht.1)).2.le)
    (fun t ht => (R_U1_strict_concave_and_curvature_bounds (lt_of_lt_of_le ha ht.1)).1.le)
  have hSU2 := jensen_quadratic_defect_bound (R := R_SU2) (R' := R_SU2_deriv) (R'' := R_SU2_deriv2)
    (a := a) (b := b) (M2 := 2) I w K hw_nonneg hw_sum hK_mem
    (fun t ht => (R_SU2_deriv_bounds (lt_of_lt_of_le ha ht.1)).1)
    (fun t ht => hasDerivAt_R_SU2_deriv (lt_of_lt_of_le ha ht.1))
    (fun t ht => (R_SU2_strict_concave_and_curvature_bounds (lt_of_lt_of_le ha ht.1)).2.le)
    (fun t ht => (R_SU2_strict_concave_and_curvature_bounds (lt_of_lt_of_le ha ht.1)).1.le)
  exact ⟨hU1, by simpa using hSU2⟩

/-- **End-to-End Geometric Block-Rotor `CliffordCLR` Scaling Fidelity Law (`U(1)` & `SU(2)`):**
connects Part 1's Hilbert-space unit-rotor geometry (`a e, b_rot e` on `S¹` or `S³`, block centroids
`MA, MB` with `‖MA‖ ≤ 1, ‖MB‖ ≤ 1`) directly into Part 2's intensive `CliffordCLR` evolution with
ZERO external alignment-variance or mismatch assumptions! Every term is explicitly controlled by
boundary tilt `τ_A, τ_B`, boundary fluctuation dispersion `σ_∂A², σ_∂B²`, and coupling variance
`Var_w(K)`. -/
theorem geometric_block_rotor_clr_fidelity_u1_su2
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {ι : Type*} (I : Finset ι) (w K : ι → ℝ) (a b_rot : ι → E) (MA MB : E)
    {a_lo b_hi η rEff : ℝ}
    (ha_lo : 0 < a_lo) (hη : 0 < η)
    (hw_nonneg : ∀ e ∈ I, 0 ≤ w e) (hw_sum : ∑ e ∈ I, w e = 1)
    (hK_mem : ∀ e ∈ I, K e ∈ Set.Icc a_lo b_hi)
    (ha_unit : ∀ e ∈ I, ‖a e‖ = 1) (hb_unit : ∀ e ∈ I, ‖b_rot e‖ = 1)
    (hMA : ‖MA‖ ≤ 1) :
    let c : ι → ℝ := fun e => ⟪a e, b_rot e⟫
    let τA : ℝ := ‖(∑ e ∈ I, w e • a e) - MA‖
    let τB : ℝ := ‖(∑ e ∈ I, w e • b_rot e) - MB‖
    let sigA2 : ℝ := ∑ e ∈ I, w e * ‖a e - MA‖ ^ 2
    let sigB2 : ℝ := ∑ e ∈ I, w e * ‖b_rot e - MB‖ ^ 2
    (|(∑ e ∈ I, w e * alignedCliffordCLR_U1 η rEff (c e) (K e)) -
      alignedCliffordCLR_U1 η rEff ⟪MA, MB⟫ (wMean I w K)| ≤
      η * ((1 / 2 : ℝ) * Real.sqrt (2 * (sigA2 + sigB2) * wVar I w K) +
           (1 / 2 : ℝ) * wVar I w K +
           (τA * ‖MB‖ + ‖MA‖ * τB + Real.sqrt sigA2 * Real.sqrt sigB2) *
             R_U1 (wMean I w K))) ∧
    (|(∑ e ∈ I, w e * alignedCliffordCLR_SU2 η rEff (c e) (K e)) -
      alignedCliffordCLR_SU2 η rEff ⟪MA, MB⟫ (wMean I w K)| ≤
      η * ((1 / 2 : ℝ) * Real.sqrt (2 * (sigA2 + sigB2) * wVar I w K) +
           (1 : ℝ) * wVar I w K +
           (τA * ‖MB‖ + ‖MA‖ * τB + Real.sqrt sigA2 * Real.sqrt sigB2) *
             R_SU2 (wMean I w K))) := by
  intro c τA τB sigA2 sigB2
  have hbase := intensive_cliffordCLR_scaling_fidelity_u1_su2 (a := a_lo) (b := b_hi)
    (rEff := rEff) (cMacro := ⟪MA, MB⟫) I w c K ha_lo hη hw_nonneg hw_sum hK_mem
  have hvar := unit_rotor_interface_alignment_variance_bound I w a b_rot MA MB
    hw_nonneg hw_sum ha_unit hb_unit hMA
  have halign := (interface_alignment_decomposition_and_bound I w a b_rot MA MB hw_nonneg hw_sum).2.1
  have hKbar_pos : 0 < wMean I w K := by
    calc 0 < a_lo := ha_lo
      _ = ∑ e ∈ I, w e * a_lo := by rw [← Finset.sum_mul, hw_sum, one_mul]
      _ ≤ ∑ e ∈ I, w e * K e := Finset.sum_le_sum fun e he =>
          mul_le_mul_of_nonneg_left (hK_mem e he).1 (hw_nonneg e he)
  have hRU1_nn : 0 ≤ R_U1 (wMean I w K) := by
    rw [R_U1_eq_R0]; exact (div_pos (I1_pos _ hKbar_pos) (I0_pos _)).le
  have hRSU2_nn : 0 ≤ R_SU2 (wMean I w K) := (R_SU2_pos hKbar_pos).le
  have hvK_nn : 0 ≤ wVar I w K := Finset.sum_nonneg fun e he => mul_nonneg (hw_nonneg e he) (sq_nonneg _)
  have hsqrt_le : Real.sqrt (wVar I w c * wVar I w K) ≤
      Real.sqrt (2 * (sigA2 + sigB2) * wVar I w K) := by
    apply Real.sqrt_le_sqrt
    exact mul_le_mul_of_nonneg_right hvar.2.2 hvK_nn
  have hcbar_le1 : |wMean I w c| ≤ 1 := hvar.2.1
  have hterm2 : |wMean I w c| * wVar I w K ≤ wVar I w K := by
    calc |wMean I w c| * wVar I w K ≤ 1 * wVar I w K := mul_le_mul_of_nonneg_right hcbar_le1 hvK_nn
      _ = wVar I w K := one_mul _
  have halign_le : |wMean I w c - ⟪MA, MB⟫| ≤ τA * ‖MB‖ + ‖MA‖ * τB + Real.sqrt sigA2 * Real.sqrt sigB2 :=
    halign
  constructor
  · refine hbase.1.trans (mul_le_mul_of_nonneg_left ?_ hη.le)
    have ht3 := mul_le_mul_of_nonneg_right halign_le hRU1_nn
    linarith
  · refine hbase.2.trans (mul_le_mul_of_nonneg_left ?_ hη.le)
    have ht3 := mul_le_mul_of_nonneg_right halign_le hRSU2_nn
    linarith

/-- **Bulk-Representative Zero-Tilt `O(1 - R)` Scaling Corollary (`U(1)` & `SU(2)`):**
explicitly states the regularity hypotheses under which block-size-independent `O(1 - R_A) +
O(1 - R_B) + O(Var_w K)` scaling holds: zero boundary tilt (`τ_A = τ_B = 0`) and bulk-representative
face dispersion (`σ_∂A² ≤ κ * (1 - R_A²)`, `σ_∂B² ≤ κ * (1 - R_B²)`). Note that on a uniformly
weighted full block whose weighted centroid equals `M_A`, the Part-1 unit-rotor variance identity
automatically supplies `κ = 1`. Then for BOTH `U(1)` and `SU(2)`, the alignment term is bounded by
`κ * √((1 - R_A²)(1 - R_B²)) * R_G(Kbar)` and the covariance factor by
`√(2 κ (2 - R_A² - R_B²) Var_w K)` — strictly independent of block size `b` whenever `κ` is! -/
theorem bulk_representative_zero_tilt_scaling_law
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {ι : Type*} (I : Finset ι) (w K : ι → ℝ) (a b_rot : ι → E) (MA MB : E)
    {a_lo b_hi η rEff κ : ℝ}
    (ha_lo : 0 < a_lo) (hη : 0 < η) (hκ : 0 ≤ κ)
    (hw_nonneg : ∀ e ∈ I, 0 ≤ w e) (hw_sum : ∑ e ∈ I, w e = 1)
    (hK_mem : ∀ e ∈ I, K e ∈ Set.Icc a_lo b_hi)
    (ha_unit : ∀ e ∈ I, ‖a e‖ = 1) (hb_unit : ∀ e ∈ I, ‖b_rot e‖ = 1)
    (hMA : ‖MA‖ ≤ 1) (hMB : ‖MB‖ ≤ 1)
    (hτA : ∑ e ∈ I, w e • a e = MA) (hτB : ∑ e ∈ I, w e • b_rot e = MB)
    (hrepA : (∑ e ∈ I, w e * ‖a e - MA‖ ^ 2) ≤ κ * (1 - ‖MA‖ ^ 2))
    (hrepB : (∑ e ∈ I, w e * ‖b_rot e - MB‖ ^ 2) ≤ κ * (1 - ‖MB‖ ^ 2)) :
    (|(∑ e ∈ I, w e * alignedCliffordCLR_U1 η rEff ⟪a e, b_rot e⟫ (K e)) -
      alignedCliffordCLR_U1 η rEff ⟪MA, MB⟫ (wMean I w K)| ≤
      η * ((1 / 2 : ℝ) * Real.sqrt (2 * κ * ((1 - ‖MA‖ ^ 2) + (1 - ‖MB‖ ^ 2)) * wVar I w K) +
           (1 / 2 : ℝ) * wVar I w K +
           (κ * Real.sqrt ((1 - ‖MA‖ ^ 2) * (1 - ‖MB‖ ^ 2))) * R_U1 (wMean I w K))) ∧
    (|(∑ e ∈ I, w e * alignedCliffordCLR_SU2 η rEff ⟪a e, b_rot e⟫ (K e)) -
      alignedCliffordCLR_SU2 η rEff ⟪MA, MB⟫ (wMean I w K)| ≤
      η * ((1 / 2 : ℝ) * Real.sqrt (2 * κ * ((1 - ‖MA‖ ^ 2) + (1 - ‖MB‖ ^ 2)) * wVar I w K) +
           (1 : ℝ) * wVar I w K +
           (κ * Real.sqrt ((1 - ‖MA‖ ^ 2) * (1 - ‖MB‖ ^ 2))) * R_SU2 (wMean I w K))) := by
  have hgeom := geometric_block_rotor_clr_fidelity_u1_su2 I w K a b_rot MA MB
    (a_lo := a_lo) (b_hi := b_hi) (rEff := rEff)
    ha_lo hη hw_nonneg hw_sum hK_mem ha_unit hb_unit hMA
  have hKbar_pos : 0 < wMean I w K := by
    calc 0 < a_lo := ha_lo
      _ = ∑ e ∈ I, w e * a_lo := by rw [← Finset.sum_mul, hw_sum, one_mul]
      _ ≤ ∑ e ∈ I, w e * K e := Finset.sum_le_sum fun e he =>
          mul_le_mul_of_nonneg_left (hK_mem e he).1 (hw_nonneg e he)
  have hRU1_nn : 0 ≤ R_U1 (wMean I w K) := by
    rw [R_U1_eq_R0]; exact (div_pos (I1_pos _ hKbar_pos) (I0_pos _)).le
  have hRSU2_nn : 0 ≤ R_SU2 (wMean I w K) := (R_SU2_pos hKbar_pos).le
  have hvK_nn : 0 ≤ wVar I w K := Finset.sum_nonneg fun e he => mul_nonneg (hw_nonneg e he) (sq_nonneg _)
  have h1mA : 0 ≤ 1 - ‖MA‖ ^ 2 := by nlinarith [norm_nonneg MA]
  have h1mB : 0 ≤ 1 - ‖MB‖ ^ 2 := by nlinarith [norm_nonneg MB]
  have hsum_le :
      2 * ((∑ e ∈ I, w e * ‖a e - MA‖ ^ 2) + (∑ e ∈ I, w e * ‖b_rot e - MB‖ ^ 2)) * wVar I w K ≤
      2 * κ * ((1 - ‖MA‖ ^ 2) + (1 - ‖MB‖ ^ 2)) * wVar I w K := by
    apply mul_le_mul_of_nonneg_right _ hvK_nn
    linarith
  have hprod_le :
      Real.sqrt (∑ e ∈ I, w e * ‖a e - MA‖ ^ 2) * Real.sqrt (∑ e ∈ I, w e * ‖b_rot e - MB‖ ^ 2) ≤
      κ * Real.sqrt ((1 - ‖MA‖ ^ 2) * (1 - ‖MB‖ ^ 2)) := by
    calc Real.sqrt (∑ e ∈ I, w e * ‖a e - MA‖ ^ 2) * Real.sqrt (∑ e ∈ I, w e * ‖b_rot e - MB‖ ^ 2)
        ≤ Real.sqrt (κ * (1 - ‖MA‖ ^ 2)) * Real.sqrt (κ * (1 - ‖MB‖ ^ 2)) :=
          mul_le_mul (Real.sqrt_le_sqrt hrepA) (Real.sqrt_le_sqrt hrepB)
            (Real.sqrt_nonneg _) (Real.sqrt_nonneg _)
      _ = (Real.sqrt κ * Real.sqrt (1 - ‖MA‖ ^ 2)) * (Real.sqrt κ * Real.sqrt (1 - ‖MB‖ ^ 2)) := by
          rw [Real.sqrt_mul hκ, Real.sqrt_mul hκ]
      _ = (Real.sqrt κ * Real.sqrt κ) * (Real.sqrt (1 - ‖MA‖ ^ 2) * Real.sqrt (1 - ‖MB‖ ^ 2)) := by ring
      _ = κ * Real.sqrt ((1 - ‖MA‖ ^ 2) * (1 - ‖MB‖ ^ 2)) := by
          rw [Real.mul_self_sqrt hκ, ← Real.sqrt_mul h1mA]
  have hsimp : ‖(∑ e ∈ I, w e • a e) - MA‖ = 0 ∧ ‖(∑ e ∈ I, w e • b_rot e) - MB‖ = 0 := by
    rw [hτA, hτB, sub_self, sub_self, norm_zero]; exact ⟨rfl, rfl⟩
  have h1 := Real.sqrt_le_sqrt hsum_le
  constructor
  · refine hgeom.1.trans (mul_le_mul_of_nonneg_left ?_ hη.le)
    rw [hsimp.1, hsimp.2, zero_mul, mul_zero, zero_add, zero_add]
    have h2 := mul_le_mul_of_nonneg_right hprod_le hRU1_nn
    linarith
  · refine hgeom.2.trans (mul_le_mul_of_nonneg_left ?_ hη.le)
    rw [hsimp.1, hsimp.2, zero_mul, mul_zero, zero_add, zero_add]
    have h2 := mul_le_mul_of_nonneg_right hprod_le hRSU2_nn
    linarith

/-- **Boundary-Tilt Obstruction Counterexample (Necessity of Tilt Control `τ_A`, Incidence-Preserving):**
formalizes the exact cubic-block counterexample proving that bulk coherence `R_A → 1` and zero
coupling variance `Var_w(K) = 0` ALONE cannot bound the interface `CliffordCLR` drift error without
a boundary-tilt hypothesis! For EVERY block side `b ≥ 2` and EVERY `K > 0, η > 0`, on a cubic block
`Fin b × Fin b × Fin b` whose `b²` interface sites (`x = 0` on block `A`, restricted explicitly via
`aFace f = uA (⟨0, _⟩, f.1, f.2)` and `bFace f = uB (⟨b - 1, _⟩, f.1, f.2)`) point orthogonally
(`e₁`) to its `(b - 1) b²` interior sites and neighbor block `B` (`e₀`):
- Bulk coherence satisfies `1 - 1 / b < R_A ≤ 1` (`1 - R_A < 1 / b → 0`) and `R_B = 1`;
- Interface coupling variance is identically zero (`wVar Finset.univ w (fun _ => K) = 0`);
- Yet the microscopic vs. macroscopic `CliffordCLR` drift discrepancy equals
  `η * (1 - 1 / b) * R_U1 K` (strictly approaching `η * R_U1 K > 0` as `b → ∞`), accompanied by
  nonvanishing boundary tilt `τ_A > 1 - 1 / b`! -/
theorem boundary_tilt_obstruction_counterexample {b : ℕ} (hb : 2 ≤ b)
    {η rEff K : ℝ} (hη : 0 < η) (hK : 0 < K) :
    ∃ (E : Type) (_ : NormedAddCommGroup E) (_ : InnerProductSpace ℝ E)
      (uA uB : Fin b × Fin b × Fin b → E)
      (aFace bFace : Fin b × Fin b → E),
      (∀ p, ‖uA p‖ = 1) ∧ (∀ p, ‖uB p‖ = 1) ∧
      (∀ f, ‖aFace f‖ = 1) ∧ (∀ f, ‖bFace f‖ = 1) ∧
      (∀ f, aFace f = uA (⟨0, by omega⟩, f.1, f.2)) ∧
      (∀ f, bFace f = uB (⟨b - 1, by omega⟩, f.1, f.2)) ∧
      (1 - (1 : ℝ) / b < blockCoherenceAmp uA Finset.univ) ∧
      (blockCoherenceAmp uB Finset.univ = 1) ∧
      let w : Fin b × Fin b → ℝ := fun _ => ((b * b : ℕ) : ℝ)⁻¹
      let MA := blockMeanResultant uA Finset.univ
      let MB := blockMeanResultant uB Finset.univ
      (∑ f : Fin b × Fin b, w f = 1) ∧
      (wVar Finset.univ w (fun _ => K) = 0) ∧
      (1 - (1 : ℝ) / b < ‖(∑ f : Fin b × Fin b, w f • aFace f) - MA‖) ∧
      |(∑ f : Fin b × Fin b, w f * alignedCliffordCLR_U1 η rEff ⟪aFace f, bFace f⟫ K) -
        alignedCliffordCLR_U1 η rEff ⟪MA, MB⟫ K| =
        η * (1 - (1 : ℝ) / b) * R_U1 K := by
  let E := EuclideanSpace ℝ (Fin 2)
  let e0 : E := EuclideanSpace.single (0 : Fin 2) 1
  let e1 : E := EuclideanSpace.single (1 : Fin 2) 1
  have he01 : ⟪e1, e0⟫ = (0 : ℝ) := by
    rw [PiLp.inner_apply]; simp [e0, e1]
  have he00 : ⟪e0, e0⟫ = (1 : ℝ) := by
    rw [PiLp.inner_apply]; simp [e0]
  have he11 : ⟪e1, e1⟫ = (1 : ℝ) := by
    rw [PiLp.inner_apply]; simp [e1]
  have he0_norm : ‖e0‖ = 1 := by
    nlinarith [norm_nonneg e0, real_inner_self_eq_norm_sq e0, he00]
  have he1_norm : ‖e1‖ = 1 := by
    nlinarith [norm_nonneg e1, real_inner_self_eq_norm_sq e1, he11]
  have he01' : ⟪e0, e1⟫ = (0 : ℝ) := by
    rw [real_inner_comm]; exact he01
  let uA : Fin b × Fin b × Fin b → E := fun p => if p.1.val = 0 then e1 else e0
  let uB : Fin b × Fin b × Fin b → E := fun _ => e0
  let aFace : Fin b × Fin b → E := fun _ => e1
  let bFace : Fin b × Fin b → E := fun _ => e0
  have hb_pos : (0 : ℝ) < (b : ℝ) := by exact_mod_cast (by omega : 0 < b)
  have hb_ne : (b : ℝ) ≠ 0 := hb_pos.ne'
  have hb2_pos : (0 : ℝ) < ((b * b : ℕ) : ℝ) := by positivity
  have hcard3 : ((Finset.univ : Finset (Fin b × Fin b × Fin b)).card : ℝ) = (b : ℝ) ^ 3 := by
    simp only [Finset.card_univ, Fintype.card_prod, Fintype.card_fin]
    push_cast; ring
  have hMA_eq : blockMeanResultant uA Finset.univ =
      ((1 - (1 : ℝ) / b) • e0) + (((1 : ℝ) / b) • e1) := by
    unfold blockMeanResultant
    rw [hcard3]
    have hsplit : ∑ p : Fin b × Fin b × Fin b, uA p =
        ((b : ℝ) ^ 2 * ((b : ℝ) - 1)) • e0 + ((b : ℝ) ^ 2) • e1 := by
      have h1 : (∑ p : Fin b × Fin b × Fin b, uA p) =
          ∑ x : Fin b, ∑ y : Fin b, ∑ z : Fin b, (if x.val = 0 then e1 else e0) := by
        rw [Fintype.sum_prod_type, Fintype.sum_congr _ _ (fun x => Fintype.sum_prod_type _)]
      rw [h1]
      have hinner : ∀ x : Fin b,
          (∑ _y : Fin b, ∑ _z : Fin b, (if x.val = 0 then e1 else e0)) =
            ((b : ℝ) ^ 2) • (if x.val = 0 then e1 else e0) := by
        intro x
        simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, ← Nat.cast_smul_eq_nsmul ℝ]
        rw [smul_smul]; congr 1; ring
      simp_rw [hinner]
      have h0mem : (⟨0, by omega⟩ : Fin b) ∈ (Finset.univ : Finset (Fin b)) := Finset.mem_univ _
      rw [← Finset.add_sum_erase _ _ h0mem]
      have hfirst : ((b : ℝ) ^ 2) • (if (⟨0, by omega⟩ : Fin b).val = 0 then e1 else e0) =
          ((b : ℝ) ^ 2) • e1 := by simp
      have hrest : ∑ x ∈ Finset.univ.erase (⟨0, by omega⟩ : Fin b),
            ((b : ℝ) ^ 2) • (if x.val = 0 then e1 else e0) =
          ((b : ℝ) ^ 2 * ((b : ℝ) - 1)) • e0 := by
        have hcongr : ∀ x ∈ Finset.univ.erase (⟨0, by omega⟩ : Fin b),
            ((b : ℝ) ^ 2) • (if x.val = 0 then e1 else e0) = ((b : ℝ) ^ 2) • e0 := by
          intro x hx
          have hne : x.val ≠ 0 := by
            intro h0
            exact (Finset.mem_erase.mp hx).1 (Fin.ext h0)
          simp [hne]
        rw [Finset.sum_congr rfl hcongr, Finset.sum_const,
          Finset.card_erase_of_mem h0mem, Finset.card_univ, Fintype.card_fin,
          ← Nat.cast_smul_eq_nsmul ℝ, smul_smul]
        congr 1
        have hsub : ((b - 1 : ℕ) : ℝ) = (b : ℝ) - 1 := by
          rw [Nat.cast_sub (by omega : 1 ≤ b), Nat.cast_one]
        rw [hsub]; ring
      rw [hfirst, hrest, add_comm]
    rw [hsplit, smul_add, smul_smul, smul_smul]
    congr 1
    · congr 1; field_simp [hb_ne]
    · congr 1; field_simp [hb_ne]
  have hMB_eq : blockMeanResultant uB Finset.univ = e0 := by
    unfold blockMeanResultant
    rw [hcard3]
    have hsum : (∑ _p : Fin b × Fin b × Fin b, e0) = ((b : ℝ) ^ 3) • e0 := by
      simp only [Finset.sum_const, Finset.card_univ, Fintype.card_prod, Fintype.card_fin,
        ← Nat.cast_smul_eq_nsmul ℝ]
      congr 1; push_cast; ring
    rw [hsum, smul_smul, inv_mul_cancel₀ (by positivity : (b : ℝ) ^ 3 ≠ 0), one_smul]
  have hRA_sq : blockCoherenceAmp uA Finset.univ ^ 2 = (1 - (1 : ℝ) / b) ^ 2 + ((1 : ℝ) / b) ^ 2 := by
    unfold blockCoherenceAmp
    rw [hMA_eq, ← real_inner_self_eq_norm_sq]
    rw [inner_add_left, inner_add_right, inner_add_right,
      real_inner_smul_left, real_inner_smul_right,
      real_inner_smul_left, real_inner_smul_right,
      real_inner_smul_left, real_inner_smul_right,
      real_inner_smul_left, real_inner_smul_right,
      he00, he11, he01, he01']
    ring
  have hRA_gt : 1 - (1 : ℝ) / b < blockCoherenceAmp uA Finset.univ := by
    have h1m_nn : 0 ≤ 1 - (1 : ℝ) / b := by
      have : (1 : ℝ) / b ≤ 1 := by rw [div_le_one hb_pos]; exact_mod_cast (by omega : 1 ≤ b)
      linarith
    have hsq_lt : (1 - (1 : ℝ) / b) ^ 2 < blockCoherenceAmp uA Finset.univ ^ 2 := by
      rw [hRA_sq]; linarith [sq_pos_of_pos (div_pos one_pos hb_pos)]
    have hRA_nn : 0 ≤ blockCoherenceAmp uA Finset.univ := norm_nonneg _
    nlinarith
  have hRB_eq : blockCoherenceAmp uB Finset.univ = 1 := by
    unfold blockCoherenceAmp; rw [hMB_eq, he0_norm]
  have hw_sum : ∑ _f : Fin b × Fin b, (((b * b : ℕ) : ℝ)⁻¹) = 1 := by
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_prod, Fintype.card_fin,
      nsmul_eq_mul]
    rw [show ((b * b : ℕ) : ℝ) = (b : ℝ) * (b : ℝ) by push_cast; ring]
    field_simp [hb_ne]
  have hwVar_zero : wVar Finset.univ (fun _ : Fin b × Fin b => (((b * b : ℕ) : ℝ)⁻¹)) (fun _ => K) = 0 := by
    unfold wVar wMean
    have hmean : (∑ _f : Fin b × Fin b, (((b * b : ℕ) : ℝ)⁻¹) * K) = K := by
      rw [← Finset.sum_mul, hw_sum, one_mul]
    rw [hmean]
    simp
  have hface_mean : (∑ f : Fin b × Fin b, (((b * b : ℕ) : ℝ)⁻¹) • aFace f) = e1 := by
    change (∑ _f : Fin b × Fin b, (((b * b : ℕ) : ℝ)⁻¹) • e1) = e1
    rw [← Finset.sum_smul, hw_sum, one_smul]
  have htau_gt : 1 - (1 : ℝ) / b <
      ‖(∑ f : Fin b × Fin b, (((b * b : ℕ) : ℝ)⁻¹) • aFace f) - blockMeanResultant uA Finset.univ‖ := by
    rw [hface_mean, hMA_eq]
    have hdiff : e1 - ((1 - (1 : ℝ) / b) • e0 + ((1 : ℝ) / b) • e1) =
        (-(1 - (1 : ℝ) / b)) • e0 + (1 - (1 : ℝ) / b) • e1 := by
      rw [sub_eq_add_neg, neg_add, ← neg_smul, ← neg_smul, add_comm ((-((1 - (1 : ℝ) / b))) • e0),
        ← add_assoc]
      have h1 : e1 + (-((1 : ℝ) / b)) • e1 = (1 - (1 : ℝ) / b) • e1 := by
        calc e1 + (-((1 : ℝ) / b)) • e1
            = (1 : ℝ) • e1 + (-((1 : ℝ) / b)) • e1 := by rw [one_smul]
          _ = (1 + -((1 : ℝ) / b)) • e1 := (add_smul _ _ _).symm
          _ = (1 - (1 : ℝ) / b) • e1 := rfl
      rw [h1, add_comm]
    have hsq : ‖e1 - ((1 - (1 : ℝ) / b) • e0 + ((1 : ℝ) / b) • e1)‖ ^ 2 =
        2 * (1 - (1 : ℝ) / b) ^ 2 := by
      rw [hdiff, ← real_inner_self_eq_norm_sq, inner_add_left, inner_add_right, inner_add_right,
        real_inner_smul_left, real_inner_smul_right,
        real_inner_smul_left, real_inner_smul_right,
        real_inner_smul_left, real_inner_smul_right,
        real_inner_smul_left, real_inner_smul_right,
        he00, he11, he01, he01']
      ring
    have h1m_pos : 0 < 1 - (1 : ℝ) / b := by
      have : (1 : ℝ) / b < 1 := by rw [div_lt_one hb_pos]; exact_mod_cast (by omega : 1 < b)
      linarith
    nlinarith [norm_nonneg (e1 - ((1 - (1 : ℝ) / b) • e0 + ((1 : ℝ) / b) • e1))]
  have hinner_M : ⟪blockMeanResultant uA Finset.univ, blockMeanResultant uB Finset.univ⟫ =
      1 - (1 : ℝ) / b := by
    rw [hMA_eq, hMB_eq, inner_add_left, real_inner_smul_left, real_inner_smul_left, he00, he01]
    ring
  have hdrift_eq :
      |(∑ f : Fin b × Fin b, (((b * b : ℕ) : ℝ)⁻¹) *
          alignedCliffordCLR_U1 η rEff ⟪aFace f, bFace f⟫ K) -
        alignedCliffordCLR_U1 η rEff
          ⟪blockMeanResultant uA Finset.univ, blockMeanResultant uB Finset.univ⟫ K| =
        η * (1 - (1 : ℝ) / b) * R_U1 K := by
    rw [hinner_M]
    have hmicro : (∑ f : Fin b × Fin b, (((b * b : ℕ) : ℝ)⁻¹) *
          alignedCliffordCLR_U1 η rEff ⟪aFace f, bFace f⟫ K) =
        alignedCliffordCLR_U1 η rEff 0 K := by
      have hcongr : ∀ f : Fin b × Fin b,
          (((b * b : ℕ) : ℝ)⁻¹) * alignedCliffordCLR_U1 η rEff ⟪aFace f, bFace f⟫ K =
          (((b * b : ℕ) : ℝ)⁻¹) * alignedCliffordCLR_U1 η rEff 0 K := by
        intro _; change _ * alignedCliffordCLR_U1 η rEff ⟪e1, e0⟫ K = _; rw [he01]
      rw [Finset.sum_congr rfl fun f _ => hcongr f, ← Finset.sum_mul, hw_sum, one_mul]
    rw [hmicro]
    unfold alignedCliffordCLR_U1
    have hsub : η * (0 * R_U1 K - 2 * K / rEff) - η * ((1 - 1 / (b : ℝ)) * R_U1 K - 2 * K / rEff) =
        -(η * (1 - 1 / (b : ℝ)) * R_U1 K) := by ring
    rw [hsub, abs_neg]
    have h1m_nn : 0 ≤ 1 - (1 : ℝ) / b := by
      have : (1 : ℝ) / b ≤ 1 := by rw [div_le_one hb_pos]; exact_mod_cast (by omega : 1 ≤ b)
      linarith
    have hRU1_pos : 0 < R_U1 K := by
      rw [R_U1_eq_R0]; exact div_pos (I1_pos K hK) (I0_pos K)
    exact abs_of_nonneg (by positivity)
  refine ⟨E, inferInstance, inferInstance, uA, uB, aFace, bFace,
    fun p => by dsimp [uA]; split_ifs <;> assumption,
    fun _ => he0_norm, fun _ => he1_norm, fun _ => he0_norm,
    fun _ => by simp [aFace, uA], fun _ => rfl,
    hRA_gt, hRB_eq, hw_sum, hwVar_zero, htau_gt, hdrift_eq⟩

/-! ### 2D. Variational Kirchhoff Series-Conductance & Discrete Smooth-Mode Dispersion Law (Zero Free Parameters) -/

/-- Exact zero-parameter Kirchhoff series conductance combining `b - 1` internal links of stiffness
`K_int` in series with `1` inter-block interface link of stiffness `K_bar`. -/
def kirchhoffSeriesConductance (K_int K_bar : ℝ) (b : ℕ) : ℝ :=
  (((b - 1 : ℕ) : ℝ) / K_int + 1 / K_bar)⁻¹

/-- Exact Kirchhoff boundary phase-drop fraction `f_∂ = G_eff / K_bar ∈ (0, 1]`. -/
def kirchhoffBoundaryFraction (K_int K_bar : ℝ) (b : ℕ) : ℝ :=
  kirchhoffSeriesConductance K_int K_bar b / K_bar

private lemma abs_sin_nat_mul_le (b : ℕ) (x : ℝ) :
    |Real.sin ((b : ℝ) * x)| ≤ (b : ℝ) * |Real.sin x| := by
  induction b with
  | zero => simp
  | succ n ih =>
    rw [Nat.cast_add, Nat.cast_one, add_mul, one_mul, Real.sin_add]
    calc |Real.sin ((n : ℝ) * x) * Real.cos x + Real.cos ((n : ℝ) * x) * Real.sin x|
        ≤ |Real.sin ((n : ℝ) * x) * Real.cos x| + |Real.cos ((n : ℝ) * x) * Real.sin x| :=
          abs_add_le _ _
      _ = |Real.sin ((n : ℝ) * x)| * |Real.cos x| + |Real.cos ((n : ℝ) * x)| * |Real.sin x| := by
          rw [abs_mul, abs_mul]
      _ ≤ |Real.sin ((n : ℝ) * x)| * 1 + 1 * |Real.sin x| := by
          have h1 := mul_le_mul_of_nonneg_left (Real.abs_cos_le_one x) (abs_nonneg (Real.sin ((n : ℝ) * x)))
          have h2 := mul_le_mul_of_nonneg_right (Real.abs_cos_le_one ((n : ℝ) * x)) (abs_nonneg (Real.sin x))
          linarith
      _ ≤ (n : ℝ) * |Real.sin x| + |Real.sin x| := by linarith
      _ = ((n : ℝ) + 1) * |Real.sin x| := by ring

/-- **Variational Kirchhoff Series-Conductance & Discrete Smooth-Mode Dispersion Law:**
proves with ZERO free parameters that treating the `b` links between adjacent block centers as
`b - 1` internal links (`K_int`) in series with `1` interface link (`K_bar`):
1. Satisfies `0 < G_eff ≤ K_bar`, `0 < f_∂ ≤ 1`, and `0 ≤ K_bar - G_eff ≤ ((b - 1) * K_bar²) / K_int`
   (recovering the rigid-block limit `G_eff → K_bar, f_∂ → 1` identically as `K_int → ∞`, with strict
   softening `G_eff < K_bar` for every `b ≥ 2`);
2. Recovers the exact homogeneous continuum limit `G_eff(K_*, K_*, b) = K_* / b` and
   `f_∂(K_*, K_*, b) = 1 / b`;
3. Is the exact, **unique** variational minimizer of microscopic quadratic chain energy over all
   phase-jump decompositions `(∑ j, d_int j) + d_bdry = Δθ`, achieved if and only if
   `d_int j = (G_eff / K_int) * Δθ` for every `j` and `d_bdry = f_∂ * Δθ`;
4. Resolves the smooth-mode dispersion dichotomy: for any wavevector `k` with `sin(k/2) ≠ 0` on a
   uniform medium (`K_int = K_bar = K_* > 0`), naive rigid-block `1 / b` closure yields exact ratio
   `λ_rigid / λ_fine = b * S_b(k)` (overshooting toward `b` in the smooth long-wavelength limit
   `k → 0`), whereas Kirchhoff series conductance yields exact `λ_kirchhoff / λ_fine = S_b(k)` with
   `0 ≤ S_b(k) ≤ 1`, where `S_b(k) = (sin(b k / 2) / (b sin(k / 2)))²` is the exact discrete
   sine-ratio attenuation factor. -/
theorem kirchhoff_series_conductance_variational_and_dispersion_law
    {K_int K_bar : ℝ} {b : ℕ} (hb : 1 ≤ b) (hKi : 0 < K_int) (hKb : 0 < K_bar) :
    let G := kirchhoffSeriesConductance K_int K_bar b
    let fB := kirchhoffBoundaryFraction K_int K_bar b
    (0 < G ∧ G ≤ K_bar ∧ 0 < fB ∧ fB ≤ 1 ∧
     (2 ≤ b → G < K_bar) ∧
     0 ≤ K_bar - G ∧ K_bar - G ≤ (((b - 1 : ℕ) : ℝ) * K_bar ^ 2) / K_int) ∧
    (kirchhoffSeriesConductance K_bar K_bar b = K_bar / (b : ℝ) ∧
     kirchhoffBoundaryFraction K_bar K_bar b = 1 / (b : ℝ)) ∧
    (∀ (Δθ : ℝ) (d_int : Fin (b - 1) → ℝ) (d_bdry : ℝ),
      (∑ j : Fin (b - 1), d_int j) + d_bdry = Δθ →
      (1 / 2 : ℝ) * G * Δθ ^ 2 ≤
        (1 / 2 : ℝ) * (∑ j : Fin (b - 1), K_int * d_int j ^ 2) + (1 / 2 : ℝ) * K_bar * d_bdry ^ 2 ∧
      ((1 / 2 : ℝ) * (∑ j : Fin (b - 1), K_int * d_int j ^ 2) + (1 / 2 : ℝ) * K_bar * d_bdry ^ 2 =
          (1 / 2 : ℝ) * G * Δθ ^ 2 →
        (∀ j : Fin (b - 1), d_int j = (G / K_int) * Δθ) ∧ d_bdry = fB * Δθ)) ∧
    (∀ (Δθ : ℝ),
      (1 / 2 : ℝ) * (∑ _j : Fin (b - 1), K_int * ((G / K_int) * Δθ) ^ 2) +
        (1 / 2 : ℝ) * K_bar * (fB * Δθ) ^ 2 = (1 / 2 : ℝ) * G * Δθ ^ 2 ∧
      (∑ _j : Fin (b - 1), (G / K_int) * Δθ) + fB * Δθ = Δθ) ∧
    (∀ (k : ℝ), Real.sin (k / 2) ≠ 0 →
      let lam_fine := 4 * K_bar * Real.sin (k / 2) ^ 2
      let lam_rigid := (4 * K_bar / (b : ℝ)) * Real.sin ((b : ℝ) * k / 2) ^ 2
      let lam_kirch := (4 * kirchhoffSeriesConductance K_bar K_bar b / (b : ℝ)) *
        Real.sin ((b : ℝ) * k / 2) ^ 2
      let Sb := (Real.sin ((b : ℝ) * k / 2) / ((b : ℝ) * Real.sin (k / 2))) ^ 2
      lam_rigid / lam_fine = (b : ℝ) * Sb ∧
      lam_kirch / lam_fine = Sb ∧
      0 ≤ Sb ∧ Sb ≤ 1) := by
  intro G fB
  have hb_pos : (0 : ℝ) < (b : ℝ) := by exact_mod_cast (by omega : 0 < b)
  have hbm1_nn : (0 : ℝ) ≤ ((b - 1 : ℕ) : ℝ) := Nat.cast_nonneg _
  have hdenom_pos : 0 < ((b - 1 : ℕ) : ℝ) / K_int + 1 / K_bar := by
    have h1 : 0 ≤ ((b - 1 : ℕ) : ℝ) / K_int := div_nonneg hbm1_nn hKi.le
    have h2 : 0 < 1 / K_bar := div_pos one_pos hKb
    linarith
  have hG_pos : 0 < G := inv_pos.mpr hdenom_pos
  have hG_eq : G = K_int * K_bar / (((b - 1 : ℕ) : ℝ) * K_bar + K_int) := by
    change (((b - 1 : ℕ) : ℝ) / K_int + 1 / K_bar)⁻¹ = _
    have hpos2 : 0 < ((b - 1 : ℕ) : ℝ) * K_bar + K_int := by positivity
    field_simp [hKi.ne', hKb.ne', hpos2.ne']
  have hG_le : G ≤ K_bar := by
    rw [hG_eq, div_le_iff₀ (by positivity : 0 < ((b - 1 : ℕ) : ℝ) * K_bar + K_int)]
    nlinarith [mul_nonneg hbm1_nn (sq_nonneg K_bar)]
  have hG_lt : 2 ≤ b → G < K_bar := by
    intro hb2
    have hbm1_pos : (0 : ℝ) < ((b - 1 : ℕ) : ℝ) := by exact_mod_cast (by omega : 0 < b - 1)
    rw [hG_eq, div_lt_iff₀ (by positivity : 0 < ((b - 1 : ℕ) : ℝ) * K_bar + K_int)]
    nlinarith [mul_pos hbm1_pos (sq_pos_of_pos hKb)]
  have hdiff_eq : K_bar - G = (((b - 1 : ℕ) : ℝ) * K_bar ^ 2) / (((b - 1 : ℕ) : ℝ) * K_bar + K_int) := by
    rw [hG_eq]
    have hpos2 : 0 < ((b - 1 : ℕ) : ℝ) * K_bar + K_int := by positivity
    field_simp [hpos2.ne']; ring
  have hdiff_le : K_bar - G ≤ (((b - 1 : ℕ) : ℝ) * K_bar ^ 2) / K_int := by
    rw [hdiff_eq]
    exact div_le_div_of_nonneg_left (by positivity) hKi (by linarith [mul_nonneg hbm1_nn hKb.le])
  have hhom_G : kirchhoffSeriesConductance K_bar K_bar b = K_bar / (b : ℝ) := by
    unfold kirchhoffSeriesConductance
    have hcast : ((b - 1 : ℕ) : ℝ) + 1 = (b : ℝ) := by
      rw [Nat.cast_sub hb]; simp
    have hsum : ((b - 1 : ℕ) : ℝ) / K_bar + 1 / K_bar = (b : ℝ) / K_bar := by
      rw [← add_div, hcast]
    rw [hsum, inv_div]
  have hhom_f : kirchhoffBoundaryFraction K_bar K_bar b = 1 / (b : ℝ) := by
    unfold kirchhoffBoundaryFraction
    rw [hhom_G]; field_simp [hKb.ne', hb_pos.ne']
  have hcancel : G * (((b - 1 : ℕ) : ℝ) / K_int + 1 / K_bar) = 1 :=
    inv_mul_cancel₀ hdenom_pos.ne'
  have hE_att : ∀ Δθ : ℝ,
      (1 / 2 : ℝ) * (∑ _j : Fin (b - 1), K_int * ((G / K_int) * Δθ) ^ 2) +
        (1 / 2 : ℝ) * K_bar * (fB * Δθ) ^ 2 = (1 / 2 : ℝ) * G * Δθ ^ 2 := by
    intro Δθ
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    change (1 / 2 : ℝ) * (((b - 1 : ℕ) : ℝ) * (K_int * (G / K_int * Δθ) ^ 2)) +
        (1 / 2 : ℝ) * K_bar * (G / K_bar * Δθ) ^ 2 = (1 / 2 : ℝ) * G * Δθ ^ 2
    have hfac : (1 / 2 : ℝ) * (((b - 1 : ℕ) : ℝ) * (K_int * (G / K_int * Δθ) ^ 2)) +
        (1 / 2 : ℝ) * K_bar * (G / K_bar * Δθ) ^ 2 =
        (1 / 2 : ℝ) * G * (G * (((b - 1 : ℕ) : ℝ) / K_int + 1 / K_bar)) * Δθ ^ 2 := by
      field_simp [hKi.ne', hKb.ne']
    rw [hfac, hcancel, mul_one]
  refine ⟨⟨hG_pos, hG_le, div_pos hG_pos hKb, (div_le_one hKb).mpr hG_le, hG_lt,
    by linarith, hdiff_le⟩, ⟨hhom_G, hhom_f⟩, ?_, ?_, ?_⟩
  · -- Variational lower bound AND strict uniqueness via exact completing-the-square identity
    intro Δθ d_int d_bdry hsum
    have hsq_id :
        ((1 / 2 : ℝ) * (∑ j : Fin (b - 1), K_int * d_int j ^ 2) + (1 / 2 : ℝ) * K_bar * d_bdry ^ 2) -
          (1 / 2 : ℝ) * G * Δθ ^ 2 =
        (1 / 2 : ℝ) * (∑ j : Fin (b - 1), K_int * (d_int j - (G / K_int) * Δθ) ^ 2) +
          (1 / 2 : ℝ) * K_bar * (d_bdry - fB * Δθ) ^ 2 := by
      have hexp : ∑ j : Fin (b - 1), K_int * (d_int j - (G / K_int) * Δθ) ^ 2 =
          (∑ j : Fin (b - 1), K_int * d_int j ^ 2) -
            2 * G * Δθ * (∑ j : Fin (b - 1), d_int j) +
            (∑ _j : Fin (b - 1), K_int * ((G / K_int) * Δθ) ^ 2) := by
        have hpt : ∀ j : Fin (b - 1),
            K_int * (d_int j - (G / K_int) * Δθ) ^ 2 =
            K_int * d_int j ^ 2 - (2 * G * Δθ) * d_int j + K_int * ((G / K_int) * Δθ) ^ 2 := by
          intro j; field_simp [hKi.ne']; ring
        rw [Finset.sum_congr rfl fun j _ => hpt j]
        simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]
      have hbdry_exp : (1 / 2 : ℝ) * K_bar * (d_bdry - fB * Δθ) ^ 2 =
          (1 / 2 : ℝ) * K_bar * d_bdry ^ 2 - G * Δθ * d_bdry + (1 / 2 : ℝ) * K_bar * (fB * Δθ) ^ 2 := by
        change (1 / 2 : ℝ) * K_bar * (d_bdry - (G / K_bar) * Δθ) ^ 2 =
          (1 / 2 : ℝ) * K_bar * d_bdry ^ 2 - G * Δθ * d_bdry + (1 / 2 : ℝ) * K_bar * ((G / K_bar) * Δθ) ^ 2
        field_simp [hKb.ne']; ring
      have hatt := hE_att Δθ
      rw [hexp, hbdry_exp]
      have hsub : (∑ j : Fin (b - 1), d_int j) = Δθ - d_bdry := by linarith
      rw [hsub]
      linarith
    have hsum_nn : 0 ≤ ∑ j : Fin (b - 1), K_int * (d_int j - (G / K_int) * Δθ) ^ 2 :=
      Finset.sum_nonneg fun _ _ => mul_nonneg hKi.le (sq_nonneg _)
    have hbdry_nn : 0 ≤ K_bar * (d_bdry - fB * Δθ) ^ 2 := mul_nonneg hKb.le (sq_nonneg _)
    constructor
    · linarith
    · intro heq
      have htot0 : (1 / 2 : ℝ) * (∑ j : Fin (b - 1), K_int * (d_int j - (G / K_int) * Δθ) ^ 2) +
          (1 / 2 : ℝ) * K_bar * (d_bdry - fB * Δθ) ^ 2 = 0 := by linarith
      have hs0 : ∑ j : Fin (b - 1), K_int * (d_int j - (G / K_int) * Δθ) ^ 2 = 0 := by linarith
      have hb0 : K_bar * (d_bdry - fB * Δθ) ^ 2 = 0 := by linarith
      have hbdry_eq : d_bdry = fB * Δθ := by
        have hsq0 : (d_bdry - fB * Δθ) ^ 2 = 0 := (mul_eq_zero.mp hb0).resolve_left hKb.ne'
        linarith [sq_eq_zero_iff.mp hsq0]
      have hint_eq : ∀ j : Fin (b - 1), d_int j = (G / K_int) * Δθ := by
        intro j
        have hpt0 := (Finset.sum_eq_zero_iff_of_nonneg
          (fun i _ => mul_nonneg hKi.le (sq_nonneg (d_int i - (G / K_int) * Δθ)))).mp hs0 j (Finset.mem_univ j)
        have hsq0 : (d_int j - (G / K_int) * Δθ) ^ 2 = 0 := (mul_eq_zero.mp hpt0).resolve_left hKi.ne'
        linarith [sq_eq_zero_iff.mp hsq0]
      exact ⟨hint_eq, hbdry_eq⟩
  · -- Exact attainment at harmonic voltage-divider allocation
    intro Δθ
    have hsum_att : (∑ _j : Fin (b - 1), (G / K_int) * Δθ) + fB * Δθ = Δθ := by
      simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
      change ((b - 1 : ℕ) : ℝ) * (G / K_int * Δθ) + G / K_bar * Δθ = Δθ
      have hfac : ((b - 1 : ℕ) : ℝ) * (G / K_int * Δθ) + G / K_bar * Δθ =
          G * (((b - 1 : ℕ) : ℝ) / K_int + 1 / K_bar) * Δθ := by ring
      rw [hfac, hcancel, one_mul]
    exact ⟨hE_att Δθ, hsum_att⟩
  · -- Exact linearized smooth-mode discrete dispersion ratio dichotomy + `0 ≤ S_b(k) ≤ 1`
    intro k hsin
    dsimp only
    rw [hhom_G]
    have hSb_le1 : (Real.sin ((b : ℝ) * k / 2) / ((b : ℝ) * Real.sin (k / 2))) ^ 2 ≤ 1 := by
      have habs_den : 0 < (b : ℝ) * |Real.sin (k / 2)| := mul_pos hb_pos (abs_pos.mpr hsin)
      have habs_num : |Real.sin ((b : ℝ) * k / 2)| ≤ (b : ℝ) * |Real.sin (k / 2)| := by
        have harg : (b : ℝ) * k / 2 = (b : ℝ) * (k / 2) := by ring
        rw [harg]
        exact abs_sin_nat_mul_le b (k / 2)
      have hq_le1 : |Real.sin ((b : ℝ) * k / 2) / ((b : ℝ) * Real.sin (k / 2))| ≤ 1 := by
        rw [abs_div, abs_mul, abs_of_pos hb_pos, div_le_one habs_den]
        exact habs_num
      nlinarith [sq_abs (Real.sin ((b : ℝ) * k / 2) / ((b : ℝ) * Real.sin (k / 2))),
        abs_nonneg (Real.sin ((b : ℝ) * k / 2) / ((b : ℝ) * Real.sin (k / 2)))]
    refine ⟨?_, ?_, sq_nonneg _, hSb_le1⟩ <;> field_simp [hKb.ne', hb_pos.ne', hsin]

/-- **PART 2 HEADLINE — Strict Concavity of `R_U1` & `R_SU2`, Extensive-Plug-In No-Go Theorem,
Quadratic Jensen Sandwich, Master Intensive & Geometric `CliffordCLR` Scaling Fidelity Law
(`U(1)` & `SU(2)`), Zero-Tilt Corollary, Incidence-Preserving Boundary-Tilt Obstruction, and
Full Variational Kirchhoff Series-Conductance & Discrete Dispersion Law:**
exports directly in its type ALL 8 Part-2 laws in full (zero projected-away helper conclusions). -/
theorem oscillator_scaling_fidelity_and_extensive_nogo_law :
    (∀ K : ℝ, 0 < K →
      (HasDerivAt R_U1 (R_U1_deriv K) K ∧ HasDerivAt R_U1_deriv (R_U1_deriv2 K) K ∧
       0 < R_U1_deriv K ∧ R_U1_deriv K < R0 K / K ∧ R_U1_deriv K < 1 / 2 ∧
       -1 < R_U1_deriv2 K ∧ R_U1_deriv2 K < 0) ∧
      (HasDerivAt R_SU2 (R_SU2_deriv K) K ∧ HasDerivAt R_SU2_deriv (R_SU2_deriv2 K) K ∧
       0 < R_SU2_deriv K ∧ R_SU2_deriv K < R_SU2 K / K ∧ R_SU2_deriv K < 1 / 2 ∧
       -2 < R_SU2_deriv2 K ∧ R_SU2_deriv2 K < 0)) ∧
    (∀ (m : ℕ), 2 ≤ m → ∀ Kbar : ℝ, 0 < Kbar →
      (R_U1 ((m : ℝ) * Kbar) < (m : ℝ) * R_U1 Kbar ∧
       1 - 1 / ((m : ℝ) * R_U1 Kbar) < 1 - R_U1 ((m : ℝ) * Kbar) / ((m : ℝ) * R_U1 Kbar)) ∧
      (R_SU2 ((m : ℝ) * Kbar) < (m : ℝ) * R_SU2 Kbar ∧
       1 - 1 / ((m : ℝ) * R_SU2 Kbar) < 1 - R_SU2 ((m : ℝ) * Kbar) / ((m : ℝ) * R_SU2 Kbar))) ∧
    (∀ {ι : Type*} (I : Finset ι) (w K : ι → ℝ) {a b : ℝ},
      0 < a → (∀ e ∈ I, 0 ≤ w e) → (∑ e ∈ I, w e = 1) → (∀ e ∈ I, K e ∈ Set.Icc a b) →
      (0 ≤ R_U1 (wMean I w K) - wMean I w (R_U1 ∘ K) ∧
       R_U1 (wMean I w K) - wMean I w (R_U1 ∘ K) ≤ (1 / 2 : ℝ) * wVar I w K) ∧
      (0 ≤ R_SU2 (wMean I w K) - wMean I w (R_SU2 ∘ K) ∧
       R_SU2 (wMean I w K) - wMean I w (R_SU2 ∘ K) ≤ (1 : ℝ) * wVar I w K)) ∧
    (∀ {ι : Type*} (I : Finset ι) (w c K : ι → ℝ) {a b η rEff cMacro : ℝ},
      0 < a → 0 < η → (∀ e ∈ I, 0 ≤ w e) → (∑ e ∈ I, w e = 1) →
      (∀ e ∈ I, K e ∈ Set.Icc a b) →
      ((∑ e ∈ I, w e * alignedCliffordCLR_U1 η rEff (c e) (K e)) -
        alignedCliffordCLR_U1 η rEff cMacro (wMean I w K) =
        η * (wCov I w c (R_U1 ∘ K) +
             wMean I w c * (wMean I w (R_U1 ∘ K) - R_U1 (wMean I w K)) +
             (wMean I w c - cMacro) * R_U1 (wMean I w K))) ∧
      ((∑ e ∈ I, w e * alignedCliffordCLR_SU2 η rEff (c e) (K e)) -
        alignedCliffordCLR_SU2 η rEff cMacro (wMean I w K) =
        η * (wCov I w c (R_SU2 ∘ K) +
             wMean I w c * (wMean I w (R_SU2 ∘ K) - R_SU2 (wMean I w K)) +
             (wMean I w c - cMacro) * R_SU2 (wMean I w K))) ∧
      (|(∑ e ∈ I, w e * alignedCliffordCLR_U1 η rEff (c e) (K e)) -
        alignedCliffordCLR_U1 η rEff cMacro (wMean I w K)| ≤
        η * ((1 / 2 : ℝ) * Real.sqrt (wVar I w c * wVar I w K) +
             (1 / 2 : ℝ) * |wMean I w c| * wVar I w K +
             |wMean I w c - cMacro| * R_U1 (wMean I w K))) ∧
      (|(∑ e ∈ I, w e * alignedCliffordCLR_SU2 η rEff (c e) (K e)) -
        alignedCliffordCLR_SU2 η rEff cMacro (wMean I w K)| ≤
        η * ((1 / 2 : ℝ) * Real.sqrt (wVar I w c * wVar I w K) +
             (1 : ℝ) * |wMean I w c| * wVar I w K +
             |wMean I w c - cMacro| * R_SU2 (wMean I w K)))) ∧
    (∀ {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
      {ι : Type*} (I : Finset ι) (w K : ι → ℝ) (a b_rot : ι → E) (MA MB : E)
      {a_lo b_hi η rEff : ℝ},
      0 < a_lo → 0 < η → (∀ e ∈ I, 0 ≤ w e) → (∑ e ∈ I, w e = 1) →
      (∀ e ∈ I, K e ∈ Set.Icc a_lo b_hi) →
      (∀ e ∈ I, ‖a e‖ = 1) → (∀ e ∈ I, ‖b_rot e‖ = 1) → ‖MA‖ ≤ 1 →
      (|(∑ e ∈ I, w e * alignedCliffordCLR_U1 η rEff ⟪a e, b_rot e⟫ (K e)) -
        alignedCliffordCLR_U1 η rEff ⟪MA, MB⟫ (wMean I w K)| ≤
        η * ((1 / 2 : ℝ) * Real.sqrt (2 * ((∑ e ∈ I, w e * ‖a e - MA‖ ^ 2) +
              (∑ e ∈ I, w e * ‖b_rot e - MB‖ ^ 2)) * wVar I w K) +
             (1 / 2 : ℝ) * wVar I w K +
             (‖(∑ e ∈ I, w e • a e) - MA‖ * ‖MB‖ + ‖MA‖ * ‖(∑ e ∈ I, w e • b_rot e) - MB‖ +
              Real.sqrt (∑ e ∈ I, w e * ‖a e - MA‖ ^ 2) *
                Real.sqrt (∑ e ∈ I, w e * ‖b_rot e - MB‖ ^ 2)) * R_U1 (wMean I w K))) ∧
      (|(∑ e ∈ I, w e * alignedCliffordCLR_SU2 η rEff ⟪a e, b_rot e⟫ (K e)) -
        alignedCliffordCLR_SU2 η rEff ⟪MA, MB⟫ (wMean I w K)| ≤
        η * ((1 / 2 : ℝ) * Real.sqrt (2 * ((∑ e ∈ I, w e * ‖a e - MA‖ ^ 2) +
              (∑ e ∈ I, w e * ‖b_rot e - MB‖ ^ 2)) * wVar I w K) +
             (1 : ℝ) * wVar I w K +
             (‖(∑ e ∈ I, w e • a e) - MA‖ * ‖MB‖ + ‖MA‖ * ‖(∑ e ∈ I, w e • b_rot e) - MB‖ +
              Real.sqrt (∑ e ∈ I, w e * ‖a e - MA‖ ^ 2) *
                Real.sqrt (∑ e ∈ I, w e * ‖b_rot e - MB‖ ^ 2)) * R_SU2 (wMean I w K)))) ∧
    (∀ {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
      {ι : Type*} (I : Finset ι) (w K : ι → ℝ) (a b_rot : ι → E) (MA MB : E)
      {a_lo b_hi η rEff κ : ℝ},
      0 < a_lo → 0 < η → 0 ≤ κ → (∀ e ∈ I, 0 ≤ w e) → (∑ e ∈ I, w e = 1) →
      (∀ e ∈ I, K e ∈ Set.Icc a_lo b_hi) →
      (∀ e ∈ I, ‖a e‖ = 1) → (∀ e ∈ I, ‖b_rot e‖ = 1) → ‖MA‖ ≤ 1 → ‖MB‖ ≤ 1 →
      (∑ e ∈ I, w e • a e = MA) → (∑ e ∈ I, w e • b_rot e = MB) →
      (∑ e ∈ I, w e * ‖a e - MA‖ ^ 2) ≤ κ * (1 - ‖MA‖ ^ 2) →
      (∑ e ∈ I, w e * ‖b_rot e - MB‖ ^ 2) ≤ κ * (1 - ‖MB‖ ^ 2) →
      (|(∑ e ∈ I, w e * alignedCliffordCLR_U1 η rEff ⟪a e, b_rot e⟫ (K e)) -
        alignedCliffordCLR_U1 η rEff ⟪MA, MB⟫ (wMean I w K)| ≤
        η * ((1 / 2 : ℝ) * Real.sqrt (2 * κ * ((1 - ‖MA‖ ^ 2) + (1 - ‖MB‖ ^ 2)) * wVar I w K) +
             (1 / 2 : ℝ) * wVar I w K +
             (κ * Real.sqrt ((1 - ‖MA‖ ^ 2) * (1 - ‖MB‖ ^ 2))) * R_U1 (wMean I w K))) ∧
      (|(∑ e ∈ I, w e * alignedCliffordCLR_SU2 η rEff ⟪a e, b_rot e⟫ (K e)) -
        alignedCliffordCLR_SU2 η rEff ⟪MA, MB⟫ (wMean I w K)| ≤
        η * ((1 / 2 : ℝ) * Real.sqrt (2 * κ * ((1 - ‖MA‖ ^ 2) + (1 - ‖MB‖ ^ 2)) * wVar I w K) +
             (1 : ℝ) * wVar I w K +
             (κ * Real.sqrt ((1 - ‖MA‖ ^ 2) * (1 - ‖MB‖ ^ 2))) * R_SU2 (wMean I w K)))) ∧
    (∀ {b : ℕ} (hb : 2 ≤ b) {η rEff K : ℝ}, 0 < η → 0 < K →
      ∃ (E : Type) (_ : NormedAddCommGroup E) (_ : InnerProductSpace ℝ E)
        (uA uB : Fin b × Fin b × Fin b → E)
        (aFace bFace : Fin b × Fin b → E),
        (∀ p, ‖uA p‖ = 1) ∧ (∀ p, ‖uB p‖ = 1) ∧
        (∀ f, ‖aFace f‖ = 1) ∧ (∀ f, ‖bFace f‖ = 1) ∧
        (∀ f, aFace f = uA (⟨0, by omega⟩, f.1, f.2)) ∧
        (∀ f, bFace f = uB (⟨b - 1, by omega⟩, f.1, f.2)) ∧
        (1 - (1 : ℝ) / b < blockCoherenceAmp uA Finset.univ) ∧
        (blockCoherenceAmp uB Finset.univ = 1) ∧
        let w : Fin b × Fin b → ℝ := fun _ => ((b * b : ℕ) : ℝ)⁻¹
        let MA := blockMeanResultant uA Finset.univ
        let MB := blockMeanResultant uB Finset.univ
        (∑ f : Fin b × Fin b, w f = 1) ∧
        (wVar Finset.univ w (fun _ => K) = 0) ∧
        (1 - (1 : ℝ) / b < ‖(∑ f : Fin b × Fin b, w f • aFace f) - MA‖) ∧
        |(∑ f : Fin b × Fin b, w f * alignedCliffordCLR_U1 η rEff ⟪aFace f, bFace f⟫ K) -
          alignedCliffordCLR_U1 η rEff ⟪MA, MB⟫ K| =
          η * (1 - (1 : ℝ) / b) * R_U1 K) ∧
    (∀ {K_int K_bar : ℝ} {b : ℕ}, 1 ≤ b → 0 < K_int → 0 < K_bar →
      let G := kirchhoffSeriesConductance K_int K_bar b
      let fB := kirchhoffBoundaryFraction K_int K_bar b
      (0 < G ∧ G ≤ K_bar ∧ 0 < fB ∧ fB ≤ 1 ∧
       (2 ≤ b → G < K_bar) ∧
       0 ≤ K_bar - G ∧ K_bar - G ≤ (((b - 1 : ℕ) : ℝ) * K_bar ^ 2) / K_int) ∧
      (kirchhoffSeriesConductance K_bar K_bar b = K_bar / (b : ℝ) ∧
       kirchhoffBoundaryFraction K_bar K_bar b = 1 / (b : ℝ)) ∧
      (∀ (Δθ : ℝ) (d_int : Fin (b - 1) → ℝ) (d_bdry : ℝ),
        (∑ j : Fin (b - 1), d_int j) + d_bdry = Δθ →
        (1 / 2 : ℝ) * G * Δθ ^ 2 ≤
          (1 / 2 : ℝ) * (∑ j : Fin (b - 1), K_int * d_int j ^ 2) + (1 / 2 : ℝ) * K_bar * d_bdry ^ 2 ∧
        ((1 / 2 : ℝ) * (∑ j : Fin (b - 1), K_int * d_int j ^ 2) + (1 / 2 : ℝ) * K_bar * d_bdry ^ 2 =
            (1 / 2 : ℝ) * G * Δθ ^ 2 →
          (∀ j : Fin (b - 1), d_int j = (G / K_int) * Δθ) ∧ d_bdry = fB * Δθ)) ∧
      (∀ (Δθ : ℝ),
        (1 / 2 : ℝ) * (∑ _j : Fin (b - 1), K_int * ((G / K_int) * Δθ) ^ 2) +
          (1 / 2 : ℝ) * K_bar * (fB * Δθ) ^ 2 = (1 / 2 : ℝ) * G * Δθ ^ 2 ∧
        (∑ _j : Fin (b - 1), (G / K_int) * Δθ) + fB * Δθ = Δθ) ∧
      (∀ (k : ℝ), Real.sin (k / 2) ≠ 0 →
        let lam_fine := 4 * K_bar * Real.sin (k / 2) ^ 2
        let lam_rigid := (4 * K_bar / (b : ℝ)) * Real.sin ((b : ℝ) * k / 2) ^ 2
        let lam_kirch := (4 * kirchhoffSeriesConductance K_bar K_bar b / (b : ℝ)) *
          Real.sin ((b : ℝ) * k / 2) ^ 2
        let Sb := (Real.sin ((b : ℝ) * k / 2) / ((b : ℝ) * Real.sin (k / 2))) ^ 2
        lam_rigid / lam_fine = (b : ℝ) * Sb ∧
        lam_kirch / lam_fine = Sb ∧
        0 ≤ Sb ∧ Sb ≤ 1)) :=
  ⟨fun _ hK =>
    ⟨⟨(R_U1_deriv_bounds hK).1, hasDerivAt_R_U1_deriv hK,
      (R_U1_deriv_bounds hK).2.1, (R_U1_deriv_bounds hK).2.2.1, (R_U1_deriv_bounds hK).2.2.2,
      (R_U1_strict_concave_and_curvature_bounds hK).1,
      (R_U1_strict_concave_and_curvature_bounds hK).2⟩,
     ⟨(R_SU2_deriv_bounds hK).1, hasDerivAt_R_SU2_deriv hK,
      (R_SU2_deriv_bounds hK).2.1, (R_SU2_deriv_bounds hK).2.2.1, (R_SU2_deriv_bounds hK).2.2.2,
      (R_SU2_strict_concave_and_curvature_bounds hK).1,
      (R_SU2_strict_concave_and_curvature_bounds hK).2⟩⟩,
   fun _ hm _ hK => extensive_plugin_nogo_u1_su2 hm hK,
   fun {_} I w K {_ _} ha hw hsum hKmem => jensen_quadratic_defect_u1_su2 I w K ha hw hsum hKmem,
   fun {_} I w c K {_ _ η rEff cMacro} ha hη hw hsum hKmem =>
     ⟨intensive_clr_three_term_identity I w c K R_U1 η rEff cMacro hsum,
      intensive_clr_three_term_identity I w c K R_SU2 η rEff cMacro hsum,
      (intensive_cliffordCLR_scaling_fidelity_u1_su2 I w c K ha hη hw hsum hKmem).1,
      (intensive_cliffordCLR_scaling_fidelity_u1_su2 I w c K ha hη hw hsum hKmem).2⟩,
   fun {_ _ _ _} I w K a b_rot MA MB {_ _ _ _} ha hη hw hsum hKmem hau hbu hMA =>
     geometric_block_rotor_clr_fidelity_u1_su2 I w K a b_rot MA MB ha hη hw hsum hKmem hau hbu hMA,
   fun {_ _ _ _} I w K a b_rot MA MB {_ _ _ _ _} ha hη hκ hw hsum hKmem hau hbu hMA hMB hτA hτB hrepA hrepB =>
     bulk_representative_zero_tilt_scaling_law I w K a b_rot MA MB ha hη hκ hw hsum hKmem hau hbu hMA hMB hτA hτB hrepA hrepB,
   fun {_} hb {_ _ _} hη hK => boundary_tilt_obstruction_counterexample hb hη hK,
   fun hb hKi hKb => kirchhoff_series_conductance_variational_and_dispersion_law hb hKi hKb⟩

end ConcavityNoGoAndScalingFidelity

/-! ##########################################################################################
    PART 3 — CLOSED-SHELL EXPONENTIAL SELF-SEVERING & UNIFORM-IN-TIME CONTRACTIVE
             OVERLAP-PATCH HANDOFF CONTRACT (`root := .mathematics`)
    ########################################################################################## -/

section ClosedShellAndContractiveHandoff

/-- Subcritical exponential decay rate `γ_sub = η * (2 / rEff - c / 2)` for `0 ≤ c < 4 / rEff`. -/
def subcriticalDecayRate (η rEff c : ℝ) : ℝ :=
  η * (2 / rEff - c / 2)

/-- **Closed-Shell & Subcritical Exponential Self-Severing Theorem (`U(1)` & `SU(2)`):**
For ANY `η > 0`, `rEff > 0`, and subcritical alignment `0 ≤ c < 4 / rEff` (including exact
closed-shell neutrality `c = 0`):
1. `γ_sub = η * (2 / rEff - c / 2) > 0`;
2. Every positive `C¹` living trajectory solving `K'(t) = alignedCliffordCLR_U1 η rEff c (K t)`
   (or `alignedCliffordCLR_SU2`) satisfies `K t ≤ K 0 * exp(-γ_sub * t)` for all `t ≥ 0`
   (exponentially severing the interface, strictly below the frozen baseline `K_frz(t) = K 0`);
3. Discrete forward-Euler iterates with `0 < dt` and `dt * (2 * η / rEff) < 1` satisfy the exact
   geometric decay `K_n ≤ (1 - dt * γ_sub)^n * K_0` (`0 < 1 - dt * γ_sub < 1`). -/
theorem closed_shell_exponential_decoupling_u1_su2 {η rEff c : ℝ}
    (hη : 0 < η) (hr : 0 < rEff) (hc0 : 0 ≤ c) (hsub : c * rEff < 4) :
    let γ := subcriticalDecayRate η rEff c
    (0 < γ) ∧
    (∀ (K : ℝ → ℝ) (T : ℝ), 0 ≤ T →
      (∀ t ∈ Set.Icc 0 T, 0 < K t) →
      (∀ t ∈ Set.Icc 0 T,
        HasDerivAt K (alignedCliffordCLR_U1 η rEff c (K t)) t ∨
        HasDerivAt K (alignedCliffordCLR_SU2 η rEff c (K t)) t) →
      K T ≤ K 0 * Real.exp (-γ * T) ∧ (0 < T → K T < K 0)) ∧
    (∀ (dt : ℝ) (Kseq : ℕ → ℝ), 0 < dt → dt * (2 * η / rEff) < 1 →
      0 < Kseq 0 →
      (∀ n, Kseq (n + 1) = Kseq n + dt * alignedCliffordCLR_U1 η rEff c (Kseq n) ∨
            Kseq (n + 1) = Kseq n + dt * alignedCliffordCLR_SU2 η rEff c (Kseq n)) →
      ∀ n : ℕ, 0 < Kseq n ∧ Kseq n ≤ (1 - dt * γ) ^ n * Kseq 0 ∧
        (0 < 1 - dt * γ ∧ 1 - dt * γ < 1)) := by
  intro γ
  have hγ : 0 < γ := by
    change 0 < η * (2 / rEff - c / 2)
    have hdiff : 0 < 2 / rEff - c / 2 := by
      rw [sub_pos, div_lt_div_iff₀ (by norm_num) hr]; linarith
    exact mul_pos hη hdiff
  have hdrift_le : ∀ k : ℝ, 0 < k →
      alignedCliffordCLR_U1 η rEff c k ≤ -γ * k ∧ alignedCliffordCLR_SU2 η rEff c k ≤ -γ * k := by
    intro k hk
    have hU1 : R_U1 k < k / 2 := by rw [R_U1_eq_R0]; exact R0_lt_half hk
    have hSU2 : R_SU2 k < k / 2 := R_SU2_lt_half hk
    constructor
    · unfold alignedCliffordCLR_U1
      change η * (c * R_U1 k - 2 * k / rEff) ≤ -(η * (2 / rEff - c / 2)) * k
      have : c * R_U1 k ≤ c * (k / 2) := mul_le_mul_of_nonneg_left hU1.le hc0
      have hsub1 : c * R_U1 k - 2 * k / rEff ≤ -(2 / rEff - c / 2) * k := by
        have hring : -(2 / rEff - c / 2) * k = c * (k / 2) - 2 * k / rEff := by ring
        linarith
      have hmul := mul_le_mul_of_nonneg_left hsub1 hη.le
      linarith
    · unfold alignedCliffordCLR_SU2
      change η * (c * R_SU2 k - 2 * k / rEff) ≤ -(η * (2 / rEff - c / 2)) * k
      have : c * R_SU2 k ≤ c * (k / 2) := mul_le_mul_of_nonneg_left hSU2.le hc0
      have hsub1 : c * R_SU2 k - 2 * k / rEff ≤ -(2 / rEff - c / 2) * k := by
        have hring : -(2 / rEff - c / 2) * k = c * (k / 2) - 2 * k / rEff := by ring
        linarith
      have hmul := mul_le_mul_of_nonneg_left hsub1 hη.le
      linarith
  refine ⟨hγ, ?_, ?_⟩
  · intro K T hT hKpos hKode
    let φ : ℝ → ℝ := fun t => Real.exp (γ * t) * K t
    have hφ_deriv : ∀ t ∈ Set.Icc 0 T,
        ∃ d, HasDerivAt φ d t ∧ d ≤ 0 := by
      intro t ht
      have he : HasDerivAt (fun s => Real.exp (γ * s)) (γ * Real.exp (γ * t)) t := by
        have h := ((hasDerivAt_id t).const_mul γ).exp
        convert h using 1; simp only [id_eq]; ring
      rcases hKode t ht with hdU1 | hdSU2
      · refine ⟨γ * Real.exp (γ * t) * K t + Real.exp (γ * t) * alignedCliffordCLR_U1 η rEff c (K t),
          he.mul hdU1, ?_⟩
        have hle := (hdrift_le (K t) (hKpos t ht)).1
        have := mul_le_mul_of_nonneg_left hle (Real.exp_pos (γ * t)).le
        linarith
      · refine ⟨γ * Real.exp (γ * t) * K t + Real.exp (γ * t) * alignedCliffordCLR_SU2 η rEff c (K t),
          he.mul hdSU2, ?_⟩
        have hle := (hdrift_le (K t) (hKpos t ht)).2
        have := mul_le_mul_of_nonneg_left hle (Real.exp_pos (γ * t)).le
        linarith
    have hanti : AntitoneOn φ (Set.Icc 0 T) :=
      antitoneOn_of_deriv_nonpos (convex_Icc 0 T)
        (fun t ht => by
          obtain ⟨d, hd, _⟩ := hφ_deriv t ht; exact hd.continuousAt.continuousWithinAt)
        (fun t ht => by
          obtain ⟨d, hd, _⟩ := hφ_deriv t (interior_subset ht)
          exact hd.differentiableAt.differentiableWithinAt)
        (fun t ht => by
          obtain ⟨d, hd, hle⟩ := hφ_deriv t (interior_subset ht); rwa [hd.deriv])
    have hφT : φ T ≤ φ 0 := hanti ⟨le_rfl, hT⟩ ⟨hT, le_rfl⟩ hT
    have hKT : K T ≤ K 0 * Real.exp (-γ * T) := by
      dsimp [φ] at hφT
      rw [mul_zero, Real.exp_zero, one_mul] at hφT
      have hposE : 0 < Real.exp (γ * T) := Real.exp_pos _
      calc K T = Real.exp (-(γ * T)) * (Real.exp (γ * T) * K T) := by
            rw [← mul_assoc, ← Real.exp_add, neg_add_cancel, Real.exp_zero, one_mul]
        _ ≤ Real.exp (-(γ * T)) * K 0 := mul_le_mul_of_nonneg_left hφT (Real.exp_pos _).le
        _ = K 0 * Real.exp (-γ * T) := by rw [neg_mul]; ring
    refine ⟨hKT, fun hTpos => ?_⟩
    have hexp_lt1 : Real.exp (-γ * T) < 1 := Real.exp_lt_one_iff.mpr (by nlinarith)
    have hK0 : 0 < K 0 := hKpos 0 ⟨le_rfl, hT⟩
    calc K T ≤ K 0 * Real.exp (-γ * T) := hKT
      _ < K 0 * 1 := mul_lt_mul_of_pos_left hexp_lt1 hK0
      _ = K 0 := mul_one _
  · intro dt Kseq hdt hdt_lt hK0 hstep
    have hγ_le : γ ≤ 2 * η / rEff := by
      change η * (2 / rEff - c / 2) ≤ 2 * η / rEff
      have : 0 ≤ η * (c / 2) := by positivity
      linarith [show η * (2 / rEff - c / 2) = 2 * η / rEff - η * (c / 2) by ring]
    have hfac_pos : 0 < 1 - dt * γ := by nlinarith
    have hfac_lt1 : 1 - dt * γ < 1 := by nlinarith
    have hbase_pos : 0 < 1 - dt * (2 * η / rEff) := by linarith
    have hKpos : ∀ n, 0 < Kseq n := by
      intro n
      induction n with
      | zero => exact hK0
      | succ k ih =>
        have hdrift_ge : -(2 * η / rEff) * Kseq k ≤ alignedCliffordCLR_U1 η rEff c (Kseq k) ∧
            -(2 * η / rEff) * Kseq k ≤ alignedCliffordCLR_SU2 η rEff c (Kseq k) := by
          have hRU1_pos : 0 < R_U1 (Kseq k) := by
            rw [R_U1_eq_R0]; exact div_pos (I1_pos _ ih) (I0_pos _)
          have hRSU2_pos : 0 < R_SU2 (Kseq k) := R_SU2_pos ih
          constructor
          · unfold alignedCliffordCLR_U1
            have : 0 ≤ c * R_U1 (Kseq k) := mul_nonneg hc0 hRU1_pos.le
            have h1 := mul_nonneg hη.le this
            linarith [show η * (c * R_U1 (Kseq k) - 2 * Kseq k / rEff) =
              η * (c * R_U1 (Kseq k)) - (2 * η / rEff) * Kseq k by ring]
          · unfold alignedCliffordCLR_SU2
            have : 0 ≤ c * R_SU2 (Kseq k) := mul_nonneg hc0 hRSU2_pos.le
            have h1 := mul_nonneg hη.le this
            linarith [show η * (c * R_SU2 (Kseq k) - 2 * Kseq k / rEff) =
              η * (c * R_SU2 (Kseq k)) - (2 * η / rEff) * Kseq k by ring]
        have hge : (1 - dt * (2 * η / rEff)) * Kseq k ≤ Kseq (k + 1) := by
          rcases hstep k with hu | hs
          · rw [hu]; nlinarith [hdrift_ge.1]
          · rw [hs]; nlinarith [hdrift_ge.2]
        exact lt_of_lt_of_le (mul_pos hbase_pos ih) hge
    intro n
    refine ⟨hKpos n, ?_, hfac_pos, hfac_lt1⟩
    induction n with
    | zero => simp
    | succ k ih =>
      have hstep_le : Kseq (k + 1) ≤ (1 - dt * γ) * Kseq k := by
        rcases hstep k with hu | hs
        · rw [hu]
          have hle := (hdrift_le (Kseq k) (hKpos k)).1
          nlinarith
        · rw [hs]
          have hle := (hdrift_le (Kseq k) (hKpos k)).2
          nlinarith
      calc Kseq (k + 1) ≤ (1 - dt * γ) * Kseq k := hstep_le
        _ ≤ (1 - dt * γ) * ((1 - dt * γ) ^ k * Kseq 0) :=
          mul_le_mul_of_nonneg_left ih hfac_pos.le
        _ = (1 - dt * γ) ^ (k + 1) * Kseq 0 := by rw [pow_succ']; ring

/-- **Strict Fixed-Point Contractivity of Living `CliffordCLR` (`U(1)` & `SU(2)`):**
at EVERY positive supercritical equilibrium `K_* > 0` (`c * r_eff > 4`), the Jacobian slope
`η * (c * R_G'(K_*) - 2 / r_eff)` is STRICTLY NEGATIVE — living relaxation actively damps
perturbations and coarse-graining errors! -/
theorem living_equilibrium_strictly_contractive_u1_su2 {η rEff c Kstar : ℝ}
    (hη : 0 < η) (hr : 0 < rEff) (hc : 0 < c) (hK : 0 < Kstar) :
    (alignedCliffordCLR_U1 η rEff c Kstar = 0 →
      HasDerivAt (alignedCliffordCLR_U1 η rEff c) (η * (c * R_U1_deriv Kstar - 2 / rEff)) Kstar ∧
      η * (c * R_U1_deriv Kstar - 2 / rEff) < 0) ∧
    (alignedCliffordCLR_SU2 η rEff c Kstar = 0 →
      HasDerivAt (alignedCliffordCLR_SU2 η rEff c) (η * (c * R_SU2_deriv Kstar - 2 / rEff)) Kstar ∧
      η * (c * R_SU2_deriv Kstar - 2 / rEff) < 0) := by
  constructor
  · intro h0
    have hd : HasDerivAt (alignedCliffordCLR_U1 η rEff c)
        (η * (c * R_U1_deriv Kstar - 2 / rEff)) Kstar := by
      unfold alignedCliffordCLR_U1
      have h1 := (((R_U1_deriv_bounds hK).1.const_mul c).sub
        (((hasDerivAt_id Kstar).const_mul 2).div_const rEff)).const_mul η
      convert h1 using 1; ring
    have heq : c * R0 Kstar / Kstar = 2 / rEff := by
      unfold alignedCliffordCLR_U1 at h0
      have h1 : c * R_U1 Kstar - 2 * Kstar / rEff = 0 := (mul_eq_zero.mp h0).resolve_left hη.ne'
      rw [R_U1_eq_R0] at h1
      field_simp [hK.ne', hr.ne'] at h1 ⊢; linarith
    have hlt := (R_U1_deriv_bounds hK).2.2.1
    have hneg : c * R_U1_deriv Kstar - 2 / rEff < 0 := by
      rw [← heq]
      have : c * R_U1_deriv Kstar < c * (R0 Kstar / Kstar) := mul_lt_mul_of_pos_left hlt hc
      linarith [show c * (R0 Kstar / Kstar) = c * R0 Kstar / Kstar by ring]
    exact ⟨hd, mul_neg_of_pos_of_neg hη hneg⟩
  · intro h0
    have hd : HasDerivAt (alignedCliffordCLR_SU2 η rEff c)
        (η * (c * R_SU2_deriv Kstar - 2 / rEff)) Kstar := by
      unfold alignedCliffordCLR_SU2
      have h1 := (((R_SU2_deriv_bounds hK).1.const_mul c).sub
        (((hasDerivAt_id Kstar).const_mul 2).div_const rEff)).const_mul η
      convert h1 using 1; ring
    have heq : c * R_SU2 Kstar / Kstar = 2 / rEff := by
      unfold alignedCliffordCLR_SU2 at h0
      have h1 : c * R_SU2 Kstar - 2 * Kstar / rEff = 0 := (mul_eq_zero.mp h0).resolve_left hη.ne'
      field_simp [hK.ne', hr.ne'] at h1 ⊢; linarith
    have hlt := (R_SU2_deriv_bounds hK).2.2.1
    have hneg : c * R_SU2_deriv Kstar - 2 / rEff < 0 := by
      rw [← heq]
      have : c * R_SU2_deriv Kstar < c * (R_SU2 Kstar / Kstar) := mul_lt_mul_of_pos_left hlt hc
      linarith [show c * (R_SU2 Kstar / Kstar) = c * R_SU2 Kstar / Kstar by ring]
    exact ⟨hd, mul_neg_of_pos_of_neg hη hneg⟩

/-- **Positive Equilibrium Uniqueness for Living `CliffordCLR` (`U(1)` & `SU(2)`):**
any two positive roots of `alignedCliffordCLR_U1` (or `alignedCliffordCLR_SU2`) coincide. -/
theorem living_equilibrium_unique_u1_su2 {η rEff c : ℝ}
    (hη : 0 < η) (hr : 0 < rEff) (hc : 0 < c) :
    (∀ K1 K2 : ℝ, 0 < K1 → 0 < K2 →
      alignedCliffordCLR_U1 η rEff c K1 = 0 → alignedCliffordCLR_U1 η rEff c K2 = 0 → K1 = K2) ∧
    (∀ K1 K2 : ℝ, 0 < K1 → 0 < K2 →
      alignedCliffordCLR_SU2 η rEff c K1 = 0 → alignedCliffordCLR_SU2 η rEff c K2 = 0 → K1 = K2) := by
  constructor
  · intro K1 K2 hK1 hK2 h1 h2
    have hsuper : 4 < c * rEff := by
      have heq : c * R_U1 K1 = 2 * K1 / rEff := by
        unfold alignedCliffordCLR_U1 at h1
        linarith [(mul_eq_zero.mp h1).resolve_left hη.ne']
      have hlt : R_U1 K1 < K1 / 2 := by rw [R_U1_eq_R0]; exact R0_lt_half hK1
      have hmul : 2 * K1 / rEff < c * (K1 / 2) := by
        rw [← heq]; exact mul_lt_mul_of_pos_left hlt hc
      have hmul' := mul_lt_mul_of_pos_right hmul hr
      field_simp [hr.ne'] at hmul'
      nlinarith
    obtain ⟨K0, _, huniq⟩ := (alignedCliffordCLR_U1_existsUnique_iff hη hr hc).mpr hsuper
    exact (huniq K1 ⟨hK1, h1⟩).trans (huniq K2 ⟨hK2, h2⟩).symm
  · intro K1 K2 hK1 hK2 h1 h2
    have hsuper : 4 < c * rEff := by
      have heq : c * R_SU2 K1 = 2 * K1 / rEff := by
        unfold alignedCliffordCLR_SU2 at h1
        linarith [(mul_eq_zero.mp h1).resolve_left hη.ne']
      have hlt : R_SU2 K1 < K1 / 2 := R_SU2_lt_half hK1
      have hmul : 2 * K1 / rEff < c * (K1 / 2) := by
        rw [← heq]; exact mul_lt_mul_of_pos_left hlt hc
      have hmul' := mul_lt_mul_of_pos_right hmul hr
      field_simp [hr.ne'] at hmul'
      nlinarith
    obtain ⟨K0, _, huniq⟩ := (alignedCliffordCLR_SU2_existsUnique_iff hη hr hc).mpr hsuper
    exact (huniq K1 ⟨hK1, h1⟩).trans (huniq K2 ⟨hK2, h2⟩).symm

/-- **Exact Half-Line Interval Contractivity Directly for `alignedCliffordCLR_U1` &
`alignedCliffordCLR_SU2`:**
because `R_G'' < 0` on `(0, ∞)`, `R_G'` is strictly decreasing on `(0, ∞)`. Therefore, on ANY
positive basin `[K_lo, ∞)` (`K_lo > 0`), the actual living `CliffordCLR` drift satisfies the exact
one-sided contraction inequality with conservative basin rate `μ_lo = η * (2 / rEff - c * R_G'(K_lo))`. -/
theorem living_clr_interval_contractive_u1_su2 {η rEff c K_lo : ℝ}
    (hη : 0 < η) (hc : 0 < c) (hKlo : 0 < K_lo) :
    (∀ x y : ℝ, K_lo ≤ x → K_lo ≤ y →
      (alignedCliffordCLR_U1 η rEff c x - alignedCliffordCLR_U1 η rEff c y) * (x - y) ≤
        -(η * (2 / rEff - c * R_U1_deriv K_lo)) * (x - y) ^ 2) ∧
    (∀ x y : ℝ, K_lo ≤ x → K_lo ≤ y →
      (alignedCliffordCLR_SU2 η rEff c x - alignedCliffordCLR_SU2 η rEff c y) * (x - y) ≤
        -(η * (2 / rEff - c * R_SU2_deriv K_lo)) * (x - y) ^ 2) := by
  have hU1_anti : StrictAntiOn R_U1_deriv (Set.Ioi 0) :=
    strictAntiOn_of_deriv_neg (convex_Ioi 0)
      (fun t ht => (hasDerivAt_R_U1_deriv ht).continuousAt.continuousWithinAt)
      (fun t ht => by
        have ht' : 0 < t := interior_subset ht
        rw [(hasDerivAt_R_U1_deriv ht').deriv]
        exact (R_U1_strict_concave_and_curvature_bounds ht').2)
  have hSU2_anti : StrictAntiOn R_SU2_deriv (Set.Ioi 0) :=
    strictAntiOn_of_deriv_neg (convex_Ioi 0)
      (fun t ht => (hasDerivAt_R_SU2_deriv ht).continuousAt.continuousWithinAt)
      (fun t ht => by
        have ht' : 0 < t := interior_subset ht
        rw [(hasDerivAt_R_SU2_deriv ht').deriv]
        exact (R_SU2_strict_concave_and_curvature_bounds ht').2)
  constructor
  · have hstep : ∀ u v : ℝ, K_lo ≤ u → u < v →
        alignedCliffordCLR_U1 η rEff c v - alignedCliffordCLR_U1 η rEff c u ≤
          -(η * (2 / rEff - c * R_U1_deriv K_lo)) * (v - u) := by
      intro u v hu huv
      have hderiv : ∀ t ∈ Set.Icc u v,
          HasDerivAt (alignedCliffordCLR_U1 η rEff c) (η * (c * R_U1_deriv t - 2 / rEff)) t := by
        intro t ht
        have ht_pos : 0 < t := lt_of_lt_of_le hKlo (hu.trans ht.1)
        unfold alignedCliffordCLR_U1
        have h1 := (((R_U1_deriv_bounds ht_pos).1.const_mul c).sub
          (((hasDerivAt_id t).const_mul 2).div_const rEff)).const_mul η
        convert h1 using 1; ring
      obtain ⟨ξ, hξ, hslope⟩ := exists_hasDerivAt_eq_slope
        (alignedCliffordCLR_U1 η rEff c) (fun t => η * (c * R_U1_deriv t - 2 / rEff)) huv
        (fun t ht => (hderiv t ht).continuousAt.continuousWithinAt)
        (fun t ht => hderiv t ⟨ht.1.le, ht.2.le⟩)
      have hdiff : alignedCliffordCLR_U1 η rEff c v - alignedCliffordCLR_U1 η rEff c u =
          η * (c * R_U1_deriv ξ - 2 / rEff) * (v - u) := by
        have := (eq_div_iff (sub_pos.mpr huv).ne').mp hslope; linarith
      have hKlo_lt_ξ : K_lo < ξ := lt_of_le_of_lt hu hξ.1
      have hR'_lt : R_U1_deriv ξ < R_U1_deriv K_lo := hU1_anti hKlo (hKlo.trans hKlo_lt_ξ) hKlo_lt_ξ
      have hslope_le : η * (c * R_U1_deriv ξ - 2 / rEff) ≤ -(η * (2 / rEff - c * R_U1_deriv K_lo)) := by
        have hc_lt : c * R_U1_deriv ξ < c * R_U1_deriv K_lo := mul_lt_mul_of_pos_left hR'_lt hc
        nlinarith
      rw [hdiff]
      exact mul_le_mul_of_nonneg_right hslope_le (sub_pos.mpr huv).le
    intro x y hx hy
    rcases lt_trichotomy x y with hxy | rfl | hyx
    · have h1 := hstep x y hx hxy
      have h2 := mul_le_mul_of_nonneg_right h1 (sub_pos.mpr hxy).le
      nlinarith
    · simp
    · have h1 := hstep y x hy hyx
      have h2 := mul_le_mul_of_nonneg_right h1 (sub_pos.mpr hyx).le
      nlinarith
  · have hstep : ∀ u v : ℝ, K_lo ≤ u → u < v →
        alignedCliffordCLR_SU2 η rEff c v - alignedCliffordCLR_SU2 η rEff c u ≤
          -(η * (2 / rEff - c * R_SU2_deriv K_lo)) * (v - u) := by
      intro u v hu huv
      have hderiv : ∀ t ∈ Set.Icc u v,
          HasDerivAt (alignedCliffordCLR_SU2 η rEff c) (η * (c * R_SU2_deriv t - 2 / rEff)) t := by
        intro t ht
        have ht_pos : 0 < t := lt_of_lt_of_le hKlo (hu.trans ht.1)
        unfold alignedCliffordCLR_SU2
        have h1 := (((R_SU2_deriv_bounds ht_pos).1.const_mul c).sub
          (((hasDerivAt_id t).const_mul 2).div_const rEff)).const_mul η
        convert h1 using 1; ring
      obtain ⟨ξ, hξ, hslope⟩ := exists_hasDerivAt_eq_slope
        (alignedCliffordCLR_SU2 η rEff c) (fun t => η * (c * R_SU2_deriv t - 2 / rEff)) huv
        (fun t ht => (hderiv t ht).continuousAt.continuousWithinAt)
        (fun t ht => hderiv t ⟨ht.1.le, ht.2.le⟩)
      have hdiff : alignedCliffordCLR_SU2 η rEff c v - alignedCliffordCLR_SU2 η rEff c u =
          η * (c * R_SU2_deriv ξ - 2 / rEff) * (v - u) := by
        have := (eq_div_iff (sub_pos.mpr huv).ne').mp hslope; linarith
      have hKlo_lt_ξ : K_lo < ξ := lt_of_le_of_lt hu hξ.1
      have hR'_lt : R_SU2_deriv ξ < R_SU2_deriv K_lo := hSU2_anti hKlo (hKlo.trans hKlo_lt_ξ) hKlo_lt_ξ
      have hslope_le : η * (c * R_SU2_deriv ξ - 2 / rEff) ≤ -(η * (2 / rEff - c * R_SU2_deriv K_lo)) := by
        have hc_lt : c * R_SU2_deriv ξ < c * R_SU2_deriv K_lo := mul_lt_mul_of_pos_left hR'_lt hc
        nlinarith
      rw [hdiff]
      exact mul_le_mul_of_nonneg_right hslope_le (sub_pos.mpr huv).le
    intro x y hx hy
    rcases lt_trichotomy x y with hxy | rfl | hyx
    · have h1 := hstep x y hx hxy
      have h2 := mul_le_mul_of_nonneg_right h1 (sub_pos.mpr hxy).le
      nlinarith
    · simp
    · have h1 := hstep y x hy hyx
      have h2 := mul_le_mul_of_nonneg_right h1 (sub_pos.mpr hyx).le
      nlinarith

/-- **Positive-Inward-Drift Basin Retention Lemma:**
if `Δ < F K_lo`, then ANY `C¹` trajectory starting in `[K_lo, ∞)` with `K'(t) = F(K t) + δ t`
and `|δ t| ≤ Δ` remains inside `[K_lo, ∞)` for ALL `t ∈ [0, T]`! -/
theorem positive_inward_drift_basin_retention {F : ℝ → ℝ} {K_lo Δ T : ℝ}
    (hT : 0 ≤ T) (hmargin : Δ < F K_lo)
    (K δ : ℝ → ℝ) (hK0 : K_lo ≤ K 0)
    (hK : ∀ t ∈ Set.Icc 0 T, HasDerivAt K (F (K t) + δ t) t)
    (hδ : ∀ t ∈ Set.Icc 0 T, |δ t| ≤ Δ) :
    ∀ t ∈ Set.Icc 0 T, K_lo ≤ K t := by
  have hKcont : ContinuousOn K (Set.Icc 0 T) :=
    fun t ht => (hK t ht).continuousAt.continuousWithinAt
  by_contra hnot
  push Not at hnot
  obtain ⟨t_bad, ht_bad, hbad⟩ := hnot
  have ht_bad_pos : 0 < t_bad := by
    rcases lt_or_eq_of_le ht_bad.1 with hp | h0
    · exact hp
    · rw [← h0] at hbad; linarith
  have hex_eps : ∃ ε : ℝ, 0 ≤ ε ∧ ε < t_bad ∧ K_lo < K ε := by
    rcases lt_or_eq_of_le hK0 with hgt | heq
    · exact ⟨0, le_rfl, ht_bad_pos, hgt⟩
    · have hv0 : 0 < F (K 0) + δ 0 := by
        rw [← heq]
        have h0 := (abs_le.mp (hδ 0 ⟨le_rfl, hT⟩)).1
        linarith
      have hslope := (hK 0 ⟨le_rfl, hT⟩).tendsto_slope_zero_right
      have hev : ∀ᶠ s in 𝓝[>] (0 : ℝ), 0 < s⁻¹ • (K (0 + s) - K 0) :=
        hslope.eventually (Ioi_mem_nhds hv0)
      obtain ⟨r, hr_pos, hr_prop⟩ := Metric.mem_nhdsWithin_iff.mp hev
      let ε : ℝ := min (r / 2) (t_bad / 2)
      have hε_pos : 0 < ε := lt_min (half_pos hr_pos) (half_pos ht_bad_pos)
      have hε_lt_tbad : ε < t_bad := (min_le_right _ _).trans_lt (half_lt_self ht_bad_pos)
      have hdist : dist ε 0 < r := by
        rw [Real.dist_eq, sub_zero, abs_of_pos hε_pos]
        exact (min_le_left _ _).trans_lt (half_lt_self hr_pos)
      have hs : 0 < ε⁻¹ • (K (0 + ε) - K 0) := hr_prop ⟨Metric.mem_ball.mpr hdist, hε_pos⟩
      rw [zero_add, smul_eq_mul] at hs
      have hpos_diff : 0 < K ε - K 0 := by
        have := mul_pos hε_pos hs
        rwa [← mul_assoc, mul_inv_cancel₀ hε_pos.ne', one_mul] at this
      exact ⟨ε, hε_pos.le, hε_lt_tbad, by linarith⟩
  obtain ⟨ε, hε_nn, hε_lt_tbad, hKε⟩ := hex_eps
  let S : Set ℝ := Set.Icc ε T ∩ K ⁻¹' Set.Iic K_lo
  have hS_ne : S.Nonempty := ⟨t_bad, ⟨hε_lt_tbad.le, ht_bad.2⟩, hbad.le⟩
  have hS_comp : IsCompact S := by
    have hclosed : IsClosed (Set.Icc ε T ∩ K ⁻¹' Set.Iic K_lo) := by
      have hcont_sub : ContinuousOn K (Set.Icc ε T) :=
        hKcont.mono (Set.Icc_subset_Icc hε_nn le_rfl)
      have hpre := hcont_sub.preimage_isClosed_of_isClosed isClosed_Icc (isClosed_Iic (a := K_lo))
      simpa [Set.inter_comm] using hpre
    exact isCompact_Icc.of_isClosed_subset hclosed Set.inter_subset_left
  obtain ⟨t0, ht0_mem, ht0_min⟩ := hS_comp.exists_isMinOn hS_ne continuousOn_id
  have ht0_ge_ε : ε ≤ t0 := ht0_mem.1.1
  have ht0_le_T : t0 ≤ T := ht0_mem.1.2
  have hKt0_le : K t0 ≤ K_lo := ht0_mem.2
  have hε_lt_t0 : ε < t0 := by
    rcases lt_or_eq_of_le ht0_ge_ε with hp | hEq
    · exact hp
    · rw [← hEq] at hKt0_le; linarith
  have ht0_pos : 0 < t0 := lt_of_le_of_lt hε_nn hε_lt_t0
  have hgt_left : ∀ t ∈ Set.Ioo ε t0, K_lo < K t := by
    intro t ht
    by_contra hle
    push Not at hle
    have ht_in_S : t ∈ S := ⟨⟨ht.1.le, ht.2.le.trans ht0_le_T⟩, hle⟩
    have : t0 ≤ t := ht0_min ht_in_S
    linarith [ht.2]
  have hKt0_ge : K_lo ≤ K t0 := by
    have hcont_at : ContinuousAt K t0 := (hK t0 ⟨ht0_pos.le, ht0_le_T⟩).continuousAt
    have htend : Tendsto K (𝓝[<] t0) (𝓝 (K t0)) := hcont_at.tendsto.mono_left nhdsWithin_le_nhds
    have hev : ∀ᶠ t in 𝓝[<] t0, K_lo ≤ K t := by
      have hmem : Set.Ioo ε t0 ∈ 𝓝[<] t0 := Ioo_mem_nhdsLT hε_lt_t0
      filter_upwards [hmem] with t ht
      exact (hgt_left t ht).le
    exact ge_of_tendsto htend hev
  have hKt0_eq : K t0 = K_lo := le_antisymm hKt0_le hKt0_ge
  have hderiv_t0 : HasDerivAt K (F (K t0) + δ t0) t0 := hK t0 ⟨ht0_pos.le, ht0_le_T⟩
  have hslope_left := hderiv_t0.tendsto_slope_zero_left
  have hev_nonpos : ∀ᶠ s in 𝓝[<] (0 : ℝ), s⁻¹ • (K (t0 + s) - K t0) ≤ 0 := by
    have hmem : Set.Ioo (ε - t0) 0 ∈ 𝓝[<] (0 : ℝ) := Ioo_mem_nhdsLT (by linarith)
    filter_upwards [hmem] with s hs
    have hts : t0 + s ∈ Set.Ioo ε t0 := ⟨by linarith [hs.1], by linarith [hs.2]⟩
    have hpos_num : 0 < K (t0 + s) - K t0 := by rw [hKt0_eq]; linarith [hgt_left (t0 + s) hts]
    have hneg_inv : s⁻¹ < 0 := inv_lt_zero.mpr hs.2
    rw [smul_eq_mul]
    exact (mul_neg_of_neg_of_pos hneg_inv hpos_num).le
  have hder_le0 : F (K t0) + δ t0 ≤ 0 := le_of_tendsto hslope_left hev_nonpos
  rw [hKt0_eq] at hder_le0
  have hδ_t0 := (abs_le.mp (hδ t0 ⟨ht0_pos.le, ht0_le_T⟩)).1
  linarith

/-- **Uniform-in-Time Interval-Restricted Contractive Overlap-Patch Shadowing Law
(Continuous & Discrete):**
On ANY positive interval `[K_lo, ∞)` where `F` satisfies one-sided dissipation
`(F x - F y) * (x - y) ≤ -μ * (x - y)²` (`μ > 0`), if `Kf'(t) = F(Kf t) + δ t` and
`Kc'(t) = F(Kc t)` remain in `[K_lo, ∞)` with `|δ t| ≤ Δ`, then for ALL `T ≥ 0`:
`|Kf T - Kc T| ≤ exp(-μ T) * |Kf 0 - Kc 0| + (Δ / μ) * (1 - exp(-μ T)) ≤ max(|Δ_0|, Δ / μ)`. -/
theorem contractive_overlap_patch_shadowing_law {F : ℝ → ℝ} {K_lo μ Δ : ℝ}
    (hμ : 0 < μ) (hΔ : 0 ≤ Δ)
    (hcontract : ∀ x y : ℝ, K_lo ≤ x → K_lo ≤ y → (F x - F y) * (x - y) ≤ -μ * (x - y) ^ 2) :
    (∀ (Kf Kc δ : ℝ → ℝ) (T : ℝ), 0 ≤ T →
      (∀ t ∈ Set.Icc 0 T, K_lo ≤ Kf t ∧ K_lo ≤ Kc t) →
      (∀ t ∈ Set.Icc 0 T, HasDerivAt Kf (F (Kf t) + δ t) t) →
      (∀ t ∈ Set.Icc 0 T, HasDerivAt Kc (F (Kc t)) t) →
      (∀ t ∈ Set.Icc 0 T, |δ t| ≤ Δ) →
      |Kf T - Kc T| ≤
        Real.exp (-μ * T) * |Kf 0 - Kc 0| + (Δ / μ) * (1 - Real.exp (-μ * T)) ∧
      |Kf T - Kc T| ≤ max |Kf 0 - Kc 0| (Δ / μ)) ∧
    (∀ (dt : ℝ) (ef ec : ℕ → ℝ), 0 < dt → dt * μ < 1 →
      (∀ n, |ef (n + 1) - ec (n + 1)| ≤ (1 - dt * μ) * |ef n - ec n| + dt * Δ) →
      ∀ n : ℕ, |ef n - ec n| ≤
        (1 - dt * μ) ^ n * |ef 0 - ec 0| + (Δ / μ) * (1 - (1 - dt * μ) ^ n) ∧
        |ef n - ec n| ≤ max |ef 0 - ec 0| (Δ / μ)) := by
  constructor
  · intro Kf Kc δ T hT hbasin hKf hKc hδ
    let d : ℝ → ℝ := fun t => Kf t - Kc t
    have hbound_eps : ∀ ε : ℝ, 0 < ε →
        |d T| ≤ Real.exp (-μ * T) * Real.sqrt (d 0 ^ 2 + ε ^ 2) +
          ((Δ + μ * ε) / μ) * (1 - Real.exp (-μ * T)) := by
      intro ε hε
      let W : ℝ → ℝ := fun t => Real.sqrt (d t ^ 2 + ε ^ 2)
      let Φ : ℝ → ℝ := fun t => Real.exp (μ * t) * (W t - (Δ + μ * ε) / μ)
      have hW_pos : ∀ t, 0 < W t := fun t => Real.sqrt_pos.mpr (by positivity)
      have hΦ_deriv : ∀ t ∈ Set.Icc 0 T,
          ∃ v, HasDerivAt Φ v t ∧ v ≤ 0 := by
        intro t ht
        have hd_t : HasDerivAt d ((F (Kf t) - F (Kc t)) + δ t) t := by
          have h := (hKf t ht).sub (hKc t ht)
          convert h using 1; ring
        have hsq : HasDerivAt (fun s => d s ^ 2 + ε ^ 2)
            (2 * d t * ((F (Kf t) - F (Kc t)) + δ t)) t := by
          have h := (hd_t.pow 2).add_const (ε ^ 2)
          convert h using 1; ring
        have hW_t : HasDerivAt W
            ((d t * ((F (Kf t) - F (Kc t)) + δ t)) / W t) t := by
          have h := hsq.sqrt (by positivity : d t ^ 2 + ε ^ 2 ≠ 0)
          convert h using 1
          change d t * (F (Kf t) - F (Kc t) + δ t) / W t =
            2 * d t * (F (Kf t) - F (Kc t) + δ t) / (2 * W t)
          field_simp [(hW_pos t).ne']
        have hExp : HasDerivAt (fun s => Real.exp (μ * s)) (μ * Real.exp (μ * t)) t := by
          have h := ((hasDerivAt_id t).const_mul μ).exp
          convert h using 1; simp only [id_eq]; ring
        have hΦ_t : HasDerivAt Φ
            (μ * Real.exp (μ * t) * (W t - (Δ + μ * ε) / μ) +
              Real.exp (μ * t) * ((d t * ((F (Kf t) - F (Kc t)) + δ t)) / W t)) t :=
          hExp.mul (hW_t.sub_const _)
        refine ⟨_, hΦ_t, ?_⟩
        -- Show `W' t ≤ -μ W t + Δ + μ ε` using interval contractivity on `(Kf t, Kc t) ∈ [K_lo, ∞)²`
        have hnum_le : d t * ((F (Kf t) - F (Kc t)) + δ t) ≤ -μ * d t ^ 2 + Δ * |d t| := by
          have hc1 := hcontract (Kf t) (Kc t) (hbasin t ht).1 (hbasin t ht).2
          have hδ1 : d t * δ t ≤ Δ * |d t| := by
            calc d t * δ t ≤ |d t * δ t| := le_abs_self _
              _ = |d t| * |δ t| := abs_mul _ _
              _ ≤ |d t| * Δ := mul_le_mul_of_nonneg_left (hδ t ht) (abs_nonneg _)
              _ = Δ * |d t| := mul_comm _ _
          have hmul : d t * (F (Kf t) - F (Kc t)) ≤ -μ * d t ^ 2 := by
            simpa [d, mul_comm] using hc1
          linarith
        have hd_le_W : |d t| ≤ W t := by
          rw [← Real.sqrt_sq_eq_abs]
          exact Real.sqrt_le_sqrt (by linarith [sq_nonneg ε])
        have hW_le_d_eps : W t ≤ |d t| + ε := by
          have hsqW : d t ^ 2 + ε ^ 2 ≤ (|d t| + ε) ^ 2 := by
            rw [add_sq, sq_abs]
            have : 0 ≤ 2 * |d t| * ε := by positivity
            linarith
          exact (Real.sqrt_le_sqrt hsqW).trans (by rw [Real.sqrt_sq (by positivity)])
        have hW2 : W t ^ 2 = d t ^ 2 + ε ^ 2 := Real.sq_sqrt (by positivity)
        have hWt_le : (d t * ((F (Kf t) - F (Kc t)) + δ t)) / W t ≤ -μ * W t + (Δ + μ * ε) := by
          rw [div_le_iff₀ (hW_pos t)]
          have h1 : Δ * |d t| ≤ Δ * W t := mul_le_mul_of_nonneg_left hd_le_W hΔ
          have h2 : μ * ε ^ 2 ≤ μ * ε * W t := by
            have hε_le_W : ε ≤ W t := by
              rw [← Real.sqrt_sq hε.le]
              exact Real.sqrt_le_sqrt (by linarith [sq_nonneg (d t)])
            have hme : 0 < μ * ε := mul_pos hμ hε
            nlinarith [mul_le_mul_of_nonneg_left hε_le_W hme.le]
          nlinarith [hnum_le, h1, h2, hW2]
        have hbracket : μ * (W t - (Δ + μ * ε) / μ) +
            (d t * ((F (Kf t) - F (Kc t)) + δ t)) / W t ≤ 0 := by
          have hcancel : μ * (W t - (Δ + μ * ε) / μ) = μ * W t - (Δ + μ * ε) := by
            field_simp [hμ.ne']
          linarith
        have hfinal := mul_nonpos_of_nonneg_of_nonpos (Real.exp_pos (μ * t)).le hbracket
        linarith
      have hanti : AntitoneOn Φ (Set.Icc 0 T) :=
        antitoneOn_of_deriv_nonpos (convex_Icc 0 T)
          (fun t ht => by obtain ⟨v, hv, _⟩ := hΦ_deriv t ht; exact hv.continuousAt.continuousWithinAt)
          (fun t ht => by obtain ⟨v, hv, _⟩ := hΦ_deriv t (interior_subset ht); exact hv.differentiableAt.differentiableWithinAt)
          (fun t ht => by obtain ⟨v, hv, hle⟩ := hΦ_deriv t (interior_subset ht); rwa [hv.deriv])
      have hΦT : Φ T ≤ Φ 0 := hanti ⟨le_rfl, hT⟩ ⟨hT, le_rfl⟩ hT
      dsimp [Φ] at hΦT
      rw [mul_zero, Real.exp_zero, one_mul] at hΦT
      have hWT : W T ≤ Real.exp (-μ * T) * W 0 + ((Δ + μ * ε) / μ) * (1 - Real.exp (-μ * T)) := by
        have h1 : W T - (Δ + μ * ε) / μ ≤ Real.exp (-μ * T) * (W 0 - (Δ + μ * ε) / μ) := by
          have hmul := mul_le_mul_of_nonneg_left hΦT (Real.exp_pos (-(μ * T))).le
          have hcancel : Real.exp (-(μ * T)) * (Real.exp (μ * T) * (W T - (Δ + μ * ε) / μ)) =
              W T - (Δ + μ * ε) / μ := by
            rw [← mul_assoc, ← Real.exp_add, neg_add_cancel, Real.exp_zero, one_mul]
          rw [hcancel, ← neg_mul] at hmul
          exact hmul
        linarith
      have hdT_le_WT : |d T| ≤ W T := by
        rw [← Real.sqrt_sq_eq_abs]; exact Real.sqrt_le_sqrt (by linarith [sq_nonneg ε])
      exact hdT_le_WT.trans hWT
    -- Take `ε → 0⁺` to recover the exact sharp bound!
    have hsharp : |d T| ≤
        Real.exp (-μ * T) * |d 0| + (Δ / μ) * (1 - Real.exp (-μ * T)) := by
      have htend : Tendsto
          (fun ε : ℝ => Real.exp (-μ * T) * Real.sqrt (d 0 ^ 2 + ε ^ 2) +
            ((Δ + μ * ε) / μ) * (1 - Real.exp (-μ * T)))
          (𝓝[>] (0 : ℝ))
          (𝓝 (Real.exp (-μ * T) * |d 0| + (Δ / μ) * (1 - Real.exp (-μ * T)))) := by
        have hcont : Continuous (fun ε : ℝ =>
            Real.exp (-μ * T) * Real.sqrt (d 0 ^ 2 + ε ^ 2) +
            ((Δ + μ * ε) / μ) * (1 - Real.exp (-μ * T))) := by fun_prop
        have h0 : Tendsto
            (fun ε : ℝ => Real.exp (-μ * T) * Real.sqrt (d 0 ^ 2 + ε ^ 2) +
              ((Δ + μ * ε) / μ) * (1 - Real.exp (-μ * T)))
            (𝓝[>] (0 : ℝ))
            (𝓝 (Real.exp (-μ * T) * Real.sqrt (d 0 ^ 2 + (0 : ℝ) ^ 2) +
              ((Δ + μ * 0) / μ) * (1 - Real.exp (-μ * T)))) :=
          (hcont.continuousAt (x := (0 : ℝ))).tendsto.mono_left nhdsWithin_le_nhds
        simpa [Real.sqrt_sq_eq_abs] using h0
      exact ge_of_tendsto htend (eventually_nhdsWithin_of_forall fun ε hε => hbound_eps ε hε)
    have hmax : Real.exp (-μ * T) * |d 0| + (Δ / μ) * (1 - Real.exp (-μ * T)) ≤
        max |d 0| (Δ / μ) := by
      have he0 : 0 ≤ Real.exp (-μ * T) := (Real.exp_pos _).le
      have he1 : Real.exp (-μ * T) ≤ 1 := Real.exp_le_one_iff.mpr (by nlinarith)
      have h1 : Real.exp (-μ * T) * |d 0| ≤ Real.exp (-μ * T) * max |d 0| (Δ / μ) :=
        mul_le_mul_of_nonneg_left (le_max_left _ _) he0
      have h2 : (Δ / μ) * (1 - Real.exp (-μ * T)) ≤
          max |d 0| (Δ / μ) * (1 - Real.exp (-μ * T)) :=
        mul_le_mul_of_nonneg_right (le_max_right _ _) (by linarith)
      linarith
    exact ⟨hsharp, hsharp.trans hmax⟩
  · intro dt ef ec hdt hdtμ hstep n
    have hfac_nn : 0 ≤ 1 - dt * μ := by linarith
    have hfac_le1 : 1 - dt * μ ≤ 1 := by nlinarith
    have hrec : |ef n - ec n| ≤
        (1 - dt * μ) ^ n * |ef 0 - ec 0| + (Δ / μ) * (1 - (1 - dt * μ) ^ n) := by
      induction n with
      | zero => simp
      | succ k ih =>
        calc |ef (k + 1) - ec (k + 1)|
            ≤ (1 - dt * μ) * |ef k - ec k| + dt * Δ := hstep k
          _ ≤ (1 - dt * μ) * ((1 - dt * μ) ^ k * |ef 0 - ec 0| +
                (Δ / μ) * (1 - (1 - dt * μ) ^ k)) + dt * Δ := by
              linarith [mul_le_mul_of_nonneg_left ih hfac_nn]
          _ = (1 - dt * μ) ^ (k + 1) * |ef 0 - ec 0| + (Δ / μ) * (1 - (1 - dt * μ) ^ (k + 1)) := by
              rw [pow_succ']; field_simp [hμ.ne']; ring
    have hpow_nn : 0 ≤ (1 - dt * μ) ^ n := pow_nonneg hfac_nn n
    have hpow_le1 : (1 - dt * μ) ^ n ≤ 1 := pow_le_one₀ hfac_nn hfac_le1
    have hmax : (1 - dt * μ) ^ n * |ef 0 - ec 0| + (Δ / μ) * (1 - (1 - dt * μ) ^ n) ≤
        max |ef 0 - ec 0| (Δ / μ) := by
      have h1 : (1 - dt * μ) ^ n * |ef 0 - ec 0| ≤ (1 - dt * μ) ^ n * max |ef 0 - ec 0| (Δ / μ) :=
        mul_le_mul_of_nonneg_left (le_max_left _ _) hpow_nn
      have h2 : (Δ / μ) * (1 - (1 - dt * μ) ^ n) ≤
          max |ef 0 - ec 0| (Δ / μ) * (1 - (1 - dt * μ) ^ n) :=
        mul_le_mul_of_nonneg_right (le_max_right _ _) (by linarith)
      linarith
    exact ⟨hrec, hrec.trans hmax⟩

/-- **Specialized Basin-Retaining Living `CliffordCLR` Overlap-Patch Shadowing Law (`U(1)` & `SU(2)`):**
directly applies `living_clr_interval_contractive_u1_su2`, `positive_inward_drift_basin_retention`,
and `contractive_overlap_patch_shadowing_law` to the ACTUAL living `alignedCliffordCLR_U1` and
`alignedCliffordCLR_SU2` ODEs — with ZERO generic-`F` escape hatch and ZERO assumed trajectory
confinement! Starting from `K_lo ≤ Kf 0, K_lo ≤ Kc 0` with `Δ < F(K_lo)` and conservative basin
rate `μ_lo = η * (2 / rEff - c * R_G'(K_lo)) > 0`, PROVES both automatic basin retention
(`∀ t ∈ [0, T], K_lo ≤ Kf t ∧ K_lo ≤ Kc t`) AND sharp uniform-in-time shadowing! -/
theorem living_clr_basin_shadowing_u1_su2 {η rEff c K_lo Δ : ℝ}
    (hη : 0 < η) (hc : 0 < c) (hKlo : 0 < K_lo) (hΔ : 0 ≤ Δ) :
    (0 < η * (2 / rEff - c * R_U1_deriv K_lo) →
     Δ < alignedCliffordCLR_U1 η rEff c K_lo →
     let μ := η * (2 / rEff - c * R_U1_deriv K_lo)
     ∀ (Kf Kc δ : ℝ → ℝ) (T : ℝ), 0 ≤ T →
       K_lo ≤ Kf 0 → K_lo ≤ Kc 0 →
       (∀ t ∈ Set.Icc 0 T, HasDerivAt Kf (alignedCliffordCLR_U1 η rEff c (Kf t) + δ t) t) →
       (∀ t ∈ Set.Icc 0 T, HasDerivAt Kc (alignedCliffordCLR_U1 η rEff c (Kc t)) t) →
       (∀ t ∈ Set.Icc 0 T, |δ t| ≤ Δ) →
       (∀ t ∈ Set.Icc 0 T, K_lo ≤ Kf t ∧ K_lo ≤ Kc t) ∧
       |Kf T - Kc T| ≤
         Real.exp (-μ * T) * |Kf 0 - Kc 0| + (Δ / μ) * (1 - Real.exp (-μ * T)) ∧
       |Kf T - Kc T| ≤ max |Kf 0 - Kc 0| (Δ / μ)) ∧
    (0 < η * (2 / rEff - c * R_SU2_deriv K_lo) →
     Δ < alignedCliffordCLR_SU2 η rEff c K_lo →
     let μ := η * (2 / rEff - c * R_SU2_deriv K_lo)
     ∀ (Kf Kc δ : ℝ → ℝ) (T : ℝ), 0 ≤ T →
       K_lo ≤ Kf 0 → K_lo ≤ Kc 0 →
       (∀ t ∈ Set.Icc 0 T, HasDerivAt Kf (alignedCliffordCLR_SU2 η rEff c (Kf t) + δ t) t) →
       (∀ t ∈ Set.Icc 0 T, HasDerivAt Kc (alignedCliffordCLR_SU2 η rEff c (Kc t)) t) →
       (∀ t ∈ Set.Icc 0 T, |δ t| ≤ Δ) →
       (∀ t ∈ Set.Icc 0 T, K_lo ≤ Kf t ∧ K_lo ≤ Kc t) ∧
       |Kf T - Kc T| ≤
         Real.exp (-μ * T) * |Kf 0 - Kc 0| + (Δ / μ) * (1 - Real.exp (-μ * T)) ∧
       |Kf T - Kc T| ≤ max |Kf 0 - Kc 0| (Δ / μ)) := by
  constructor
  · intro hμ hmargin μ Kf Kc δ T hT hKf0 hKc0 hKf hKc hδ
    have hret_f : ∀ t ∈ Set.Icc 0 T, K_lo ≤ Kf t :=
      positive_inward_drift_basin_retention hT hmargin Kf δ hKf0 hKf hδ
    have hret_c : ∀ t ∈ Set.Icc 0 T, K_lo ≤ Kc t :=
      positive_inward_drift_basin_retention hT (lt_of_le_of_lt hΔ hmargin) Kc (fun _ => 0) hKc0
        (fun t ht => by simpa using hKc t ht) (fun _ _ => by simp)
    have hbasin : ∀ t ∈ Set.Icc 0 T, K_lo ≤ Kf t ∧ K_lo ≤ Kc t :=
      fun t ht => ⟨hret_f t ht, hret_c t ht⟩
    have hcon := (living_clr_interval_contractive_u1_su2 (rEff := rEff) hη hc hKlo).1
    have hsh := (contractive_overlap_patch_shadowing_law hμ hΔ hcon).1 Kf Kc δ T hT hbasin hKf hKc hδ
    exact ⟨hbasin, hsh.1, hsh.2⟩
  · intro hμ hmargin μ Kf Kc δ T hT hKf0 hKc0 hKf hKc hδ
    have hret_f : ∀ t ∈ Set.Icc 0 T, K_lo ≤ Kf t :=
      positive_inward_drift_basin_retention hT hmargin Kf δ hKf0 hKf hδ
    have hret_c : ∀ t ∈ Set.Icc 0 T, K_lo ≤ Kc t :=
      positive_inward_drift_basin_retention hT (lt_of_le_of_lt hΔ hmargin) Kc (fun _ => 0) hKc0
        (fun t ht => by simpa using hKc t ht) (fun _ _ => by simp)
    have hbasin : ∀ t ∈ Set.Icc 0 T, K_lo ≤ Kf t ∧ K_lo ≤ Kc t :=
      fun t ht => ⟨hret_f t ht, hret_c t ht⟩
    have hcon := (living_clr_interval_contractive_u1_su2 (rEff := rEff) hη hc hKlo).2
    have hsh := (contractive_overlap_patch_shadowing_law hμ hΔ hcon).1 Kf Kc δ T hT hbasin hKf hKc hδ
    exact ⟨hbasin, hsh.1, hsh.2⟩

/-- **PART 3 HEADLINE — Closed-Shell Exponential Self-Severing, Equilibrium Uniqueness,
Direct Living Half-Line Contractivity & Inward-Drift Basin Retention, Basin-Retaining Living
`CliffordCLR` Continuous Shadowing, and Abstract Contractive Overlap-Patch Handoff:**
exports directly in its type ALL 6 Part-3 laws:
1. Continuous AND discrete forward-Euler (with derived inductive positivity!) closed-shell
   exponential self-severing for all `0 ≤ c < 4 / r_eff`;
2. Actual `HasDerivAt` Jacobian certificates, strict negative fixed-point slope, AND positive
   equilibrium uniqueness for BOTH `alignedCliffordCLR_U1` and `alignedCliffordCLR_SU2`;
3. Direct half-line one-sided contractivity (`living_clr_interval_contractive_u1_su2`) for BOTH
   `alignedCliffordCLR_U1` and `alignedCliffordCLR_SU2` on `[K_lo, ∞)`;
4. Direct positive-inward-drift basin retention (`positive_inward_drift_basin_retention`);
5. **Specialized continuous basin-retaining shadowing directly on `alignedCliffordCLR_U1` and
   `alignedCliffordCLR_SU2`** (proving both basin retention `[K_lo, ∞)` AND sharp exponential
   transient + uniform `max(|Δ_0|, Δ / μ_lo)` ceiling whenever `μ_lo > 0` and `Δ < F(K_lo)`);
6. Abstract interval-restricted continuous AND discrete one-step contractive recursion shadowing. -/
theorem closed_shell_decoupling_and_contractive_handoff_law :
    (∀ {η rEff c : ℝ}, 0 < η → 0 < rEff → 0 ≤ c → c * rEff < 4 →
      0 < subcriticalDecayRate η rEff c ∧
      (∀ (K : ℝ → ℝ) (T : ℝ), 0 ≤ T → (∀ t ∈ Set.Icc 0 T, 0 < K t) →
        (∀ t ∈ Set.Icc 0 T,
          HasDerivAt K (alignedCliffordCLR_U1 η rEff c (K t)) t ∨
          HasDerivAt K (alignedCliffordCLR_SU2 η rEff c (K t)) t) →
        K T ≤ K 0 * Real.exp (-(subcriticalDecayRate η rEff c) * T) ∧ (0 < T → K T < K 0)) ∧
      (∀ (dt : ℝ) (Kseq : ℕ → ℝ), 0 < dt → dt * (2 * η / rEff) < 1 → 0 < Kseq 0 →
        (∀ n, Kseq (n + 1) = Kseq n + dt * alignedCliffordCLR_U1 η rEff c (Kseq n) ∨
              Kseq (n + 1) = Kseq n + dt * alignedCliffordCLR_SU2 η rEff c (Kseq n)) →
        ∀ n : ℕ, 0 < Kseq n ∧ Kseq n ≤ (1 - dt * subcriticalDecayRate η rEff c) ^ n * Kseq 0 ∧
          (0 < 1 - dt * subcriticalDecayRate η rEff c ∧ 1 - dt * subcriticalDecayRate η rEff c < 1))) ∧
    (∀ {η rEff c : ℝ}, 0 < η → 0 < rEff → 0 < c →
      (∀ Kstar > 0, alignedCliffordCLR_U1 η rEff c Kstar = 0 →
        HasDerivAt (alignedCliffordCLR_U1 η rEff c) (η * (c * R_U1_deriv Kstar - 2 / rEff)) Kstar ∧
        η * (c * R_U1_deriv Kstar - 2 / rEff) < 0) ∧
      (∀ Kstar > 0, alignedCliffordCLR_SU2 η rEff c Kstar = 0 →
        HasDerivAt (alignedCliffordCLR_SU2 η rEff c) (η * (c * R_SU2_deriv Kstar - 2 / rEff)) Kstar ∧
        η * (c * R_SU2_deriv Kstar - 2 / rEff) < 0) ∧
      (∀ K1 K2, 0 < K1 → 0 < K2 →
        alignedCliffordCLR_U1 η rEff c K1 = 0 → alignedCliffordCLR_U1 η rEff c K2 = 0 → K1 = K2) ∧
      (∀ K1 K2, 0 < K1 → 0 < K2 →
        alignedCliffordCLR_SU2 η rEff c K1 = 0 → alignedCliffordCLR_SU2 η rEff c K2 = 0 → K1 = K2)) ∧
    (∀ {η rEff c K_lo : ℝ}, 0 < η → 0 < c → 0 < K_lo →
      (∀ x y : ℝ, K_lo ≤ x → K_lo ≤ y →
        (alignedCliffordCLR_U1 η rEff c x - alignedCliffordCLR_U1 η rEff c y) * (x - y) ≤
          -(η * (2 / rEff - c * R_U1_deriv K_lo)) * (x - y) ^ 2) ∧
      (∀ x y : ℝ, K_lo ≤ x → K_lo ≤ y →
        (alignedCliffordCLR_SU2 η rEff c x - alignedCliffordCLR_SU2 η rEff c y) * (x - y) ≤
          -(η * (2 / rEff - c * R_SU2_deriv K_lo)) * (x - y) ^ 2)) ∧
    (∀ {F : ℝ → ℝ} {K_lo Δ T : ℝ}, 0 ≤ T → Δ < F K_lo →
      ∀ (K δ : ℝ → ℝ), K_lo ≤ K 0 →
        (∀ t ∈ Set.Icc 0 T, HasDerivAt K (F (K t) + δ t) t) →
        (∀ t ∈ Set.Icc 0 T, |δ t| ≤ Δ) →
        ∀ t ∈ Set.Icc 0 T, K_lo ≤ K t) ∧
    (∀ {η rEff c K_lo Δ : ℝ}, 0 < η → 0 < c → 0 < K_lo → 0 ≤ Δ →
      (0 < η * (2 / rEff - c * R_U1_deriv K_lo) →
       Δ < alignedCliffordCLR_U1 η rEff c K_lo →
       let μ := η * (2 / rEff - c * R_U1_deriv K_lo)
       ∀ (Kf Kc δ : ℝ → ℝ) (T : ℝ), 0 ≤ T → K_lo ≤ Kf 0 → K_lo ≤ Kc 0 →
         (∀ t ∈ Set.Icc 0 T, HasDerivAt Kf (alignedCliffordCLR_U1 η rEff c (Kf t) + δ t) t) →
         (∀ t ∈ Set.Icc 0 T, HasDerivAt Kc (alignedCliffordCLR_U1 η rEff c (Kc t)) t) →
         (∀ t ∈ Set.Icc 0 T, |δ t| ≤ Δ) →
         (∀ t ∈ Set.Icc 0 T, K_lo ≤ Kf t ∧ K_lo ≤ Kc t) ∧
         |Kf T - Kc T| ≤
           Real.exp (-μ * T) * |Kf 0 - Kc 0| + (Δ / μ) * (1 - Real.exp (-μ * T)) ∧
         |Kf T - Kc T| ≤ max |Kf 0 - Kc 0| (Δ / μ)) ∧
      (0 < η * (2 / rEff - c * R_SU2_deriv K_lo) →
       Δ < alignedCliffordCLR_SU2 η rEff c K_lo →
       let μ := η * (2 / rEff - c * R_SU2_deriv K_lo)
       ∀ (Kf Kc δ : ℝ → ℝ) (T : ℝ), 0 ≤ T → K_lo ≤ Kf 0 → K_lo ≤ Kc 0 →
         (∀ t ∈ Set.Icc 0 T, HasDerivAt Kf (alignedCliffordCLR_SU2 η rEff c (Kf t) + δ t) t) →
         (∀ t ∈ Set.Icc 0 T, HasDerivAt Kc (alignedCliffordCLR_SU2 η rEff c (Kc t)) t) →
         (∀ t ∈ Set.Icc 0 T, |δ t| ≤ Δ) →
         (∀ t ∈ Set.Icc 0 T, K_lo ≤ Kf t ∧ K_lo ≤ Kc t) ∧
         |Kf T - Kc T| ≤
           Real.exp (-μ * T) * |Kf 0 - Kc 0| + (Δ / μ) * (1 - Real.exp (-μ * T)) ∧
         |Kf T - Kc T| ≤ max |Kf 0 - Kc 0| (Δ / μ))) ∧
    (∀ {F : ℝ → ℝ} {K_lo μ Δ : ℝ}, 0 < μ → 0 ≤ Δ →
      (∀ x y : ℝ, K_lo ≤ x → K_lo ≤ y → (F x - F y) * (x - y) ≤ -μ * (x - y) ^ 2) →
      (∀ (Kf Kc δ : ℝ → ℝ) (T : ℝ), 0 ≤ T →
        (∀ t ∈ Set.Icc 0 T, K_lo ≤ Kf t ∧ K_lo ≤ Kc t) →
        (∀ t ∈ Set.Icc 0 T, HasDerivAt Kf (F (Kf t) + δ t) t) →
        (∀ t ∈ Set.Icc 0 T, HasDerivAt Kc (F (Kc t)) t) →
        (∀ t ∈ Set.Icc 0 T, |δ t| ≤ Δ) →
        |Kf T - Kc T| ≤
          Real.exp (-μ * T) * |Kf 0 - Kc 0| + (Δ / μ) * (1 - Real.exp (-μ * T)) ∧
        |Kf T - Kc T| ≤ max |Kf 0 - Kc 0| (Δ / μ)) ∧
      (∀ (dt : ℝ) (ef ec : ℕ → ℝ), 0 < dt → dt * μ < 1 →
        (∀ n, |ef (n + 1) - ec (n + 1)| ≤ (1 - dt * μ) * |ef n - ec n| + dt * Δ) →
        ∀ n : ℕ, |ef n - ec n| ≤
          (1 - dt * μ) ^ n * |ef 0 - ec 0| + (Δ / μ) * (1 - (1 - dt * μ) ^ n) ∧
          |ef n - ec n| ≤ max |ef 0 - ec 0| (Δ / μ))) :=
  ⟨fun hη hr hc hsub => closed_shell_exponential_decoupling_u1_su2 hη hr hc hsub,
   fun hη hr hc =>
     ⟨fun _ hK h0 => (living_equilibrium_strictly_contractive_u1_su2 hη hr hc hK).1 h0,
      fun _ hK h0 => (living_equilibrium_strictly_contractive_u1_su2 hη hr hc hK).2 h0,
      (living_equilibrium_unique_u1_su2 hη hr hc).1,
      (living_equilibrium_unique_u1_su2 hη hr hc).2⟩,
   fun hη hc hKlo => living_clr_interval_contractive_u1_su2 hη hc hKlo,
   fun hT hmargin K δ hK0 hK hδ => positive_inward_drift_basin_retention hT hmargin K δ hK0 hK hδ,
   fun hη hc hKlo hΔ => living_clr_basin_shadowing_u1_su2 hη hc hKlo hΔ,
   fun hμ hΔ hcon => contractive_overlap_patch_shadowing_law hμ hΔ hcon⟩

end ClosedShellAndContractiveHandoff

/-! ##########################################################################################
    PART 4 — STRICTLY IRREDUCIBLE (`8` DATA / `7` PROOF FIELDS)
             `AdaptiveMetaOscillatorScalingPackage` MASTER BRIDGE, END-TO-END COMPOSED
             MICROSCOPIC-TO-MACROSCOPIC SHADOWING & TIGHT (`< 1 / 100`) CANONICAL WITNESS
             (`root := .rooted`)
    ########################################################################################## -/

section AdaptiveMetaOscillatorSubstrateBridge

/-- Strictly irreducible, pairwise non-subsumed bridge package (`8` data fields, `7` proof fields)
wiring ANY Rung-0 `SubstrateSpec S` directly into 3D block-rotor coarse-graining (`b ≥ 2`,
`m = b²` interface links), Kirchhoff series conductance & discrete dispersion rescue, geometric
unit-rotor `CliffordCLR` fidelity, closed-shell vs. open-valence separation, and **end-to-end
composed microscopic-to-macroscopic basin-retaining `alignedCliffordCLR_U1` overlap-patch shadowing**.

Every single data field and proof field is strictly irreducible: both unique positive equilibria
`K_open_U1` and `K_open_SU2` (and supercriticality `4 < c_open * S.r_5D`) are DERIVED from
`h_K_lo_U1_pos` and `h_basin_margin_U1` rather than stored! -/
structure AdaptiveMetaOscillatorScalingPackage (S : SubstrateSpec) where
  /-- Linear 3D block side length `b ≥ 2` (`faceLinkCount b = b² ≥ 4`, Kirchhoff chain length `b`). -/
  b : ℕ
  /-- Closed-shell external alignment `c_closed` (subcritical on `S.r_5D`). -/
  c_closed : ℝ
  /-- Open-valence target macro alignment `c_open` (supercriticality `4 < c_open * S.r_5D` derived!). -/
  c_open : ℝ
  /-- Certified lower basin threshold `K_lo_U1` on `[K_lo_U1, ∞)` (`K_lo_U1 < K_open_U1` derived!). -/
  K_lo_U1 : ℝ
  /-- Boundary-vs-bulk centroid tilt amplitude ceiling `|τ_bdry|` (Part 1 `τ_A, τ_B ≤ |τ_bdry|`). -/
  τ_bdry : ℝ
  /-- Boundary-site rotor dispersion amplitude ceiling `|σ_bdry|` (Part 1 `σ_∂A, σ_∂B ≤ |σ_bdry|`). -/
  σ_bdry : ℝ
  /-- Interface coupling standard-deviation ceiling `|σ_K|` (`wVar K ≤ σ_K²`). -/
  σ_K : ℝ
  /-- Centroid-to-target alignment mismatch ceiling `|δ_align|` (`|⟪MA, MB⟫ - c_open| ≤ |δ_align|`). -/
  δ_align : ℝ
  h_b : 2 ≤ b
  h_c_closed_nn : 0 ≤ c_closed
  h_c_closed_sub : c_closed * S.r_5D < 4
  h_c_open_le1 : c_open ≤ 1
  h_K_lo_U1_pos : 0 < K_lo_U1
  h_K_lo_U1_contr : c_open * R_U1_deriv K_lo_U1 < 2 / S.r_5D
  /-- Basin-retention margin: the derived total geometric + alignment-mismatch defect ceiling lies
      strictly below the inward living `alignedCliffordCLR_U1` drift at `K_lo_U1` (simultaneously
      deriving `0 < c_open`, `4 < c_open * S.r_5D`, unique positive `U(1)` & `SU(2)` equilibria,
      `K_lo_U1 < K_open_U1`, and automatic basin invariance `[K_lo_U1, ∞)`!). -/
  h_basin_margin_U1 :
    S.η * (|σ_bdry| * |σ_K| + (1 / 2 : ℝ) * σ_K ^ 2 + 2 * |τ_bdry| + σ_bdry ^ 2 + |δ_align|) <
      alignedCliffordCLR_U1 S.η S.r_5D c_open K_lo_U1

/-- Effective 3D cubic-face boundary link count `m(b) = b²`. -/
def faceLinkCount (b : ℕ) : ℕ := b * b

/-- Conservative uniform contraction rate on the certified lower basin `[P.K_lo_U1, ∞)`. -/
def basinContractionRateU1 (S : SubstrateSpec) (P : AdaptiveMetaOscillatorScalingPackage S) : ℝ :=
  S.η * (2 / S.r_5D - P.c_open * R_U1_deriv P.K_lo_U1)

/-- Derived total geometric unit-rotor + alignment-mismatch `U(1)` coarse-graining defect ceiling
from `(τ_bdry, σ_bdry, σ_K, δ_align)`. -/
def geomFidelityCeilingU1 (S : SubstrateSpec) (P : AdaptiveMetaOscillatorScalingPackage S) : ℝ :=
  S.η * (|P.σ_bdry| * |P.σ_K| + (1 / 2 : ℝ) * P.σ_K ^ 2 +
         2 * |P.τ_bdry| + P.σ_bdry ^ 2 + |P.δ_align|)

/-- Derived (non-echoed!) asymptotic overlap-patch shadowing radius `Δ_geom / μ_lo` on `[K_lo_U1, ∞)`. -/
def derivedShadowingRadiusU1 (S : SubstrateSpec) (P : AdaptiveMetaOscillatorScalingPackage S) : ℝ :=
  geomFidelityCeilingU1 S P / basinContractionRateU1 S P

private theorem geom_bridge_fidelity_envelope_copen
    (S : SubstrateSpec) (P : AdaptiveMetaOscillatorScalingPackage S)
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (w K : Fin (faceLinkCount P.b) → ℝ) (a b_rot : Fin (faceLinkCount P.b) → E)
    (MA MB : E)
    (hw : ∀ e, 0 ≤ w e) (hsum : ∑ e, w e = 1) (hKpos : ∀ e, 0 < K e)
    (hau : ∀ e, ‖a e‖ = 1) (hbu : ∀ e, ‖b_rot e‖ = 1) (hMA : ‖MA‖ ≤ 1) (hMB : ‖MB‖ ≤ 1)
    (hτA : ‖(∑ e, w e • a e) - MA‖ ≤ |P.τ_bdry|)
    (hτB : ‖(∑ e, w e • b_rot e) - MB‖ ≤ |P.τ_bdry|)
    (hσA : (∑ e, w e * ‖a e - MA‖ ^ 2) ≤ P.σ_bdry ^ 2)
    (hσB : (∑ e, w e * ‖b_rot e - MB‖ ^ 2) ≤ P.σ_bdry ^ 2)
    (hvK : wVar Finset.univ w K ≤ P.σ_K ^ 2)
    (halign_c : |⟪MA, MB⟫ - P.c_open| ≤ |P.δ_align|) :
    |(∑ e, w e * alignedCliffordCLR_U1 S.η S.r_5D ⟪a e, b_rot e⟫ (K e)) -
      alignedCliffordCLR_U1 S.η S.r_5D P.c_open (wMean Finset.univ w K)| ≤
      geomFidelityCeilingU1 S P := by
  have hm_pos : 0 < faceLinkCount P.b := by unfold faceLinkCount; nlinarith [P.h_b]
  have hne : (Finset.univ : Finset (Fin (faceLinkCount P.b))).Nonempty :=
    ⟨⟨0, hm_pos⟩, Finset.mem_univ _⟩
  let a_lo : ℝ := Finset.univ.inf' hne K
  let b_hi : ℝ := Finset.univ.sup' hne K
  have ha_lo : 0 < a_lo := (Finset.lt_inf'_iff hne).mpr fun e _ => hKpos e
  have hKmem : ∀ e, K e ∈ Set.Icc a_lo b_hi := fun e =>
    ⟨Finset.inf'_le K (Finset.mem_univ e), Finset.le_sup' K (Finset.mem_univ e)⟩
  have hgeom := (geometric_block_rotor_clr_fidelity_u1_su2 Finset.univ w K a b_rot MA MB
    (a_lo := a_lo) (b_hi := b_hi) (rEff := (S.r_5D : ℝ))
    ha_lo S.h_η_pos (fun e _ => hw e) hsum (fun e _ => hKmem e)
    (fun e _ => hau e) (fun e _ => hbu e) hMA).1
  have hKbar_pos : 0 < wMean Finset.univ w K := by
    calc 0 < a_lo := ha_lo
      _ = ∑ e : Fin (faceLinkCount P.b), w e * a_lo := by rw [← Finset.sum_mul, hsum, one_mul]
      _ ≤ ∑ e : Fin (faceLinkCount P.b), w e * K e := Finset.sum_le_sum fun e _ =>
          mul_le_mul_of_nonneg_left (hKmem e).1 (hw e)
  have hRU1_pos : 0 < R_U1 (wMean Finset.univ w K) := by
    rw [R_U1_eq_R0]; exact div_pos (I1_pos _ hKbar_pos) (I0_pos _)
  have hRU1_lt1 : R_U1 (wMean Finset.univ w K) < 1 := by
    rw [R_U1_eq_R0]
    have h1 := R0_deriv_pos (wMean Finset.univ w K) hKbar_pos
    have hRp : 0 < R0 (wMean Finset.univ w K) := div_pos (I1_pos _ hKbar_pos) (I0_pos _)
    have hdiv : 0 < R0 (wMean Finset.univ w K) / wMean Finset.univ w K := div_pos hRp hKbar_pos
    have hsq : R0 (wMean Finset.univ w K) ^ 2 < 1 := by linarith only [h1, hdiv]
    nlinarith only [hRp, hsq]
  have hvK_nn : 0 ≤ wVar Finset.univ w K :=
    Finset.sum_nonneg fun e _ => mul_nonneg (hw e) (sq_nonneg _)
  have hsqrt_cov : Real.sqrt (2 * ((∑ e, w e * ‖a e - MA‖ ^ 2) +
      (∑ e, w e * ‖b_rot e - MB‖ ^ 2)) * wVar Finset.univ w K) ≤ 2 * |P.σ_bdry| * |P.σ_K| := by
    have hprod : 2 * ((∑ e, w e * ‖a e - MA‖ ^ 2) + (∑ e, w e * ‖b_rot e - MB‖ ^ 2)) *
        wVar Finset.univ w K ≤ (2 * |P.σ_bdry| * |P.σ_K|) ^ 2 := by
      have hsum_le : 2 * ((∑ e, w e * ‖a e - MA‖ ^ 2) + (∑ e, w e * ‖b_rot e - MB‖ ^ 2)) ≤
          4 * P.σ_bdry ^ 2 := by linarith only [hσA, hσB]
      have hm := mul_le_mul hsum_le hvK hvK_nn (by positivity)
      have heq : (2 * |P.σ_bdry| * |P.σ_K|) ^ 2 = 4 * P.σ_bdry ^ 2 * P.σ_K ^ 2 := by
        rw [mul_pow, mul_pow, sq_abs, sq_abs]; ring
      linarith only [hm, heq]
    exact (Real.sqrt_le_sqrt hprod).trans (by rw [Real.sqrt_sq (by positivity)])
  have hprod_sig :
      Real.sqrt (∑ e, w e * ‖a e - MA‖ ^ 2) * Real.sqrt (∑ e, w e * ‖b_rot e - MB‖ ^ 2) ≤
        P.σ_bdry ^ 2 := by
    have h1 : Real.sqrt (∑ e, w e * ‖a e - MA‖ ^ 2) ≤ |P.σ_bdry| :=
      (Real.sqrt_le_sqrt hσA).trans (by rw [Real.sqrt_sq_eq_abs])
    have h2 : Real.sqrt (∑ e, w e * ‖b_rot e - MB‖ ^ 2) ≤ |P.σ_bdry| :=
      (Real.sqrt_le_sqrt hσB).trans (by rw [Real.sqrt_sq_eq_abs])
    have hm := mul_le_mul h1 h2 (Real.sqrt_nonneg _) (abs_nonneg _)
    rw [← sq, sq_abs] at hm; exact hm
  have halign_le :
      ‖(∑ e, w e • a e) - MA‖ * ‖MB‖ + ‖MA‖ * ‖(∑ e, w e • b_rot e) - MB‖ +
        Real.sqrt (∑ e, w e * ‖a e - MA‖ ^ 2) * Real.sqrt (∑ e, w e * ‖b_rot e - MB‖ ^ 2) ≤
      2 * |P.τ_bdry| + P.σ_bdry ^ 2 := by
    have ht1 : ‖(∑ e, w e • a e) - MA‖ * ‖MB‖ ≤ |P.τ_bdry| := by
      calc ‖(∑ e, w e • a e) - MA‖ * ‖MB‖ ≤ |P.τ_bdry| * 1 :=
            mul_le_mul hτA hMB (norm_nonneg _) (abs_nonneg _)
        _ = |P.τ_bdry| := mul_one _
    have ht2 : ‖MA‖ * ‖(∑ e, w e • b_rot e) - MB‖ ≤ |P.τ_bdry| := by
      calc ‖MA‖ * ‖(∑ e, w e • b_rot e) - MB‖ ≤ 1 * |P.τ_bdry| :=
            mul_le_mul hMA hτB (norm_nonneg _) zero_le_one
        _ = |P.τ_bdry| := one_mul _
    linarith only [ht1, ht2, hprod_sig]
  have hterm3 :
      (‖(∑ e, w e • a e) - MA‖ * ‖MB‖ + ‖MA‖ * ‖(∑ e, w e • b_rot e) - MB‖ +
        Real.sqrt (∑ e, w e * ‖a e - MA‖ ^ 2) * Real.sqrt (∑ e, w e * ‖b_rot e - MB‖ ^ 2)) *
        R_U1 (wMean Finset.univ w K) ≤ 2 * |P.τ_bdry| + P.σ_bdry ^ 2 := by
    calc _ ≤ (2 * |P.τ_bdry| + P.σ_bdry ^ 2) * 1 :=
          mul_le_mul halign_le hRU1_lt1.le hRU1_pos.le (by positivity)
      _ = 2 * |P.τ_bdry| + P.σ_bdry ^ 2 := mul_one _
  have hshift_eq :
      alignedCliffordCLR_U1 S.η S.r_5D ⟪MA, MB⟫ (wMean Finset.univ w K) -
        alignedCliffordCLR_U1 S.η S.r_5D P.c_open (wMean Finset.univ w K) =
      S.η * ((⟪MA, MB⟫ - P.c_open) * R_U1 (wMean Finset.univ w K)) := by
    unfold alignedCliffordCLR_U1; ring
  have hshift_le :
      |alignedCliffordCLR_U1 S.η S.r_5D ⟪MA, MB⟫ (wMean Finset.univ w K) -
        alignedCliffordCLR_U1 S.η S.r_5D P.c_open (wMean Finset.univ w K)| ≤
      S.η * |P.δ_align| := by
    rw [hshift_eq, abs_mul, abs_of_pos S.h_η_pos, abs_mul, abs_of_pos hRU1_pos]
    refine mul_le_mul_of_nonneg_left ?_ S.h_η_pos.le
    calc |⟪MA, MB⟫ - P.c_open| * R_U1 (wMean Finset.univ w K)
        ≤ |P.δ_align| * 1 := mul_le_mul halign_c hRU1_lt1.le hRU1_pos.le (abs_nonneg _)
      _ = |P.δ_align| := mul_one _
  have htri := abs_sub_le
    (∑ e, w e * alignedCliffordCLR_U1 S.η S.r_5D ⟪a e, b_rot e⟫ (K e))
    (alignedCliffordCLR_U1 S.η S.r_5D ⟪MA, MB⟫ (wMean Finset.univ w K))
    (alignedCliffordCLR_U1 S.η S.r_5D P.c_open (wMean Finset.univ w K))
  have hgeom_bound :
      |(∑ e, w e * alignedCliffordCLR_U1 S.η S.r_5D ⟪a e, b_rot e⟫ (K e)) -
        alignedCliffordCLR_U1 S.η S.r_5D ⟪MA, MB⟫ (wMean Finset.univ w K)| ≤
      S.η * (|P.σ_bdry| * |P.σ_K| + (1 / 2 : ℝ) * P.σ_K ^ 2 + 2 * |P.τ_bdry| + P.σ_bdry ^ 2) := by
    refine hgeom.trans (mul_le_mul_of_nonneg_left ?_ S.h_η_pos.le)
    linarith only [hsqrt_cov, hvK, hterm3]
  unfold geomFidelityCeilingU1
  linarith only [htri, hgeom_bound, hshift_le]

/-- **PART 4 HEADLINE — Strictly Irreducible (`8` Data / `7` Proof Fields)
`AdaptiveMetaOscillatorScalingPackage` Substrate Bridge & End-to-End Composed
Microscopic-to-Macroscopic Shadowing Law (`.rooted`, `eft_interface_bridged`):**
Parametrically proves over ANY Rung-0 `S : SubstrateSpec` and ANY strictly irreducible
`P : AdaptiveMetaOscillatorScalingPackage S` **6 genuine multi-step `S`- and
living-`CliffordCLR`-coupled laws**:
1. Extensive-plug-in failure on `S.K_5D` (`U(1)` & `SU(2)`, `m = b² ≥ 4`, strict loss lower bound)
   and `S.K_4D` (`U(1)` & `SU(2)`);
2. Closed-shell exponential self-severing on `(S.η, S.r_5D, P.c_closed)` (continuous `C¹` and
   discrete forward-Euler with derived positivity);
3. Derived open-valence supercriticality (`0 < P.c_open`, `4 < P.c_open * S.r_5D`, `P.c_closed < P.c_open`),
   unique existence of positive living equilibria `K_U1` and `K_SU2`, open-valence softening
   `K_U1 ≤ S.K_5D`, strict basin inclusion `P.K_lo_U1 < K_U1`, strict Kirchhoff softening
   `0 < G_eff(S.K_5D, K_U1, P.b) < K_U1`, and strict living contraction hierarchy
   `0 < basinContractionRateU1 S P < -(S.η * (P.c_open * R_U1_deriv K_U1 - 2 / S.r_5D))` and
   `0 < -(S.η * (P.c_open * R_SU2_deriv K_SU2 - 2 / S.r_5D))`;
4. Exact homogeneous Kirchhoff conductance `G_eff(S.K_5D, S.K_5D, P.b) = S.K_5D / b` AND smooth-mode
   discrete dispersion rescue (`lam_rigid / lam_fine = b * S_b(k)`, `lam_kirch / lam_fine = S_b(k)`,
   `0 ≤ S_b(k) ≤ 1`) directly on `(S.K_5D, P.b)`;
5. Instantaneous `Fin (faceLinkCount P.b)` unit-rotor geometric `CliffordCLR` fidelity dominance
   around `P.c_open` by `geomFidelityCeilingU1 S P` (incorporating `|⟪MA, MB⟫ - P.c_open| ≤ |P.δ_align|`);
6. **End-to-End Composed Microscopic-to-Macroscopic Basin-Retaining Living `alignedCliffordCLR_U1`
   Shadowing:** starting directly from time-indexed `Fin (faceLinkCount P.b)` bond-by-bond living
   `alignedCliffordCLR_U1` ODEs `K_micro t e` and unit rotors `(a t, b_rot t, MA t, MB t)` obeying
   the geometric + alignment bounds `(τ_bdry, σ_bdry, σ_K, δ_align)` with both initial values
   `P.K_lo_U1 ≤ Kbar 0` and `P.K_lo_U1 ≤ Kc 0` against an autonomous fixed-`P.c_open` macro
   trajectory `Kc` solving `alignedCliffordCLR_U1 S.η S.r_5D P.c_open`, **DERIVES** (with ZERO
   unconnected external `δ` hypothesis!) both automatic basin retention `[P.K_lo_U1, ∞)` AND sharp
   uniform-in-time shadowing `|Kbar T - Kc T| ≤ exp(-μ_lo T) |Kbar 0 - Kc 0| + derivedShadowingRadiusU1 S P * (1 - exp(-μ_lo T)) ≤ max |Kbar 0 - Kc 0| (derivedShadowingRadiusU1 S P)`
   (asymptotic radius `derivedShadowingRadiusU1 S P` as `T → ∞`)! -/
theorem adaptive_meta_oscillator_scaling_substrate_bridge
    (S : SubstrateSpec) (P : AdaptiveMetaOscillatorScalingPackage S) :
    (((R_U1 ((faceLinkCount P.b : ℝ) * S.K_5D) < (faceLinkCount P.b : ℝ) * R_U1 S.K_5D ∧
       1 - 1 / ((faceLinkCount P.b : ℝ) * R_U1 S.K_5D) <
         1 - R_U1 ((faceLinkCount P.b : ℝ) * S.K_5D) / ((faceLinkCount P.b : ℝ) * R_U1 S.K_5D)) ∧
      (R_SU2 ((faceLinkCount P.b : ℝ) * S.K_5D) < (faceLinkCount P.b : ℝ) * R_SU2 S.K_5D ∧
       1 - 1 / ((faceLinkCount P.b : ℝ) * R_SU2 S.K_5D) <
         1 - R_SU2 ((faceLinkCount P.b : ℝ) * S.K_5D) / ((faceLinkCount P.b : ℝ) * R_SU2 S.K_5D))) ∧
     (R_U1 ((faceLinkCount P.b : ℝ) * S.K_4D) < (faceLinkCount P.b : ℝ) * R_U1 S.K_4D ∧
      R_SU2 ((faceLinkCount P.b : ℝ) * S.K_4D) < (faceLinkCount P.b : ℝ) * R_SU2 S.K_4D)) ∧
    (0 < subcriticalDecayRate S.η S.r_5D P.c_closed ∧
     (∀ (K : ℝ → ℝ) (T : ℝ), 0 < T → (∀ t ∈ Set.Icc 0 T, 0 < K t) →
       (∀ t ∈ Set.Icc 0 T,
         HasDerivAt K (alignedCliffordCLR_U1 S.η S.r_5D P.c_closed (K t)) t ∨
         HasDerivAt K (alignedCliffordCLR_SU2 S.η S.r_5D P.c_closed (K t)) t) →
       K T ≤ K 0 * Real.exp (-(subcriticalDecayRate S.η S.r_5D P.c_closed) * T) ∧ K T < K 0) ∧
     (∀ (dt : ℝ) (Kseq : ℕ → ℝ), 0 < dt → dt * (2 * S.η / S.r_5D) < 1 → 0 < Kseq 0 →
       (∀ n, Kseq (n + 1) = Kseq n + dt * alignedCliffordCLR_U1 S.η S.r_5D P.c_closed (Kseq n) ∨
             Kseq (n + 1) = Kseq n + dt * alignedCliffordCLR_SU2 S.η S.r_5D P.c_closed (Kseq n)) →
       ∀ n : ℕ, 0 < Kseq n ∧
         Kseq n ≤ (1 - dt * subcriticalDecayRate S.η S.r_5D P.c_closed) ^ n * Kseq 0)) ∧
    (0 < P.c_open ∧ 4 < P.c_open * (S.r_5D : ℝ) ∧ P.c_closed < P.c_open ∧
     0 < basinContractionRateU1 S P ∧
     (∃! K_U1 : ℝ, 0 < K_U1 ∧ alignedCliffordCLR_U1 S.η S.r_5D P.c_open K_U1 = 0) ∧
     (∃! K_SU2 : ℝ, 0 < K_SU2 ∧ alignedCliffordCLR_SU2 S.η S.r_5D P.c_open K_SU2 = 0) ∧
     (∀ K_U1 : ℝ, 0 < K_U1 → alignedCliffordCLR_U1 S.η S.r_5D P.c_open K_U1 = 0 →
       P.K_lo_U1 < K_U1 ∧ K_U1 ≤ S.K_5D ∧
       0 < kirchhoffSeriesConductance S.K_5D K_U1 P.b ∧
       kirchhoffSeriesConductance S.K_5D K_U1 P.b < K_U1 ∧
       basinContractionRateU1 S P < -(S.η * (P.c_open * R_U1_deriv K_U1 - 2 / S.r_5D))) ∧
     (∀ K_SU2 : ℝ, 0 < K_SU2 → alignedCliffordCLR_SU2 S.η S.r_5D P.c_open K_SU2 = 0 →
       0 < -(S.η * (P.c_open * R_SU2_deriv K_SU2 - 2 / S.r_5D)))) ∧
    (kirchhoffSeriesConductance S.K_5D S.K_5D P.b = S.K_5D / (P.b : ℝ) ∧
     ∀ (k : ℝ), Real.sin (k / 2) ≠ 0 →
       let lam_fine := 4 * S.K_5D * Real.sin (k / 2) ^ 2
       let lam_rigid := (4 * S.K_5D / (P.b : ℝ)) * Real.sin ((P.b : ℝ) * k / 2) ^ 2
       let lam_kirch := (4 * kirchhoffSeriesConductance S.K_5D S.K_5D P.b / (P.b : ℝ)) *
         Real.sin ((P.b : ℝ) * k / 2) ^ 2
       let Sb := (Real.sin ((P.b : ℝ) * k / 2) / ((P.b : ℝ) * Real.sin (k / 2))) ^ 2
       lam_rigid / lam_fine = (P.b : ℝ) * Sb ∧
       lam_kirch / lam_fine = Sb ∧
       0 ≤ Sb ∧ Sb ≤ 1) ∧
    (∀ {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
      (w K : Fin (faceLinkCount P.b) → ℝ) (a b_rot : Fin (faceLinkCount P.b) → E)
      (MA MB : E),
      (∀ e, 0 ≤ w e) → (∑ e, w e = 1) → (∀ e, 0 < K e) →
      (∀ e, ‖a e‖ = 1) → (∀ e, ‖b_rot e‖ = 1) → ‖MA‖ ≤ 1 → ‖MB‖ ≤ 1 →
      ‖(∑ e, w e • a e) - MA‖ ≤ |P.τ_bdry| →
      ‖(∑ e, w e • b_rot e) - MB‖ ≤ |P.τ_bdry| →
      (∑ e, w e * ‖a e - MA‖ ^ 2) ≤ P.σ_bdry ^ 2 →
      (∑ e, w e * ‖b_rot e - MB‖ ^ 2) ≤ P.σ_bdry ^ 2 →
      wVar Finset.univ w K ≤ P.σ_K ^ 2 →
      |⟪MA, MB⟫ - P.c_open| ≤ |P.δ_align| →
      |(∑ e, w e * alignedCliffordCLR_U1 S.η S.r_5D ⟪a e, b_rot e⟫ (K e)) -
        alignedCliffordCLR_U1 S.η S.r_5D P.c_open (wMean Finset.univ w K)| ≤
        geomFidelityCeilingU1 S P) ∧
    (∀ {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
      (w : Fin (faceLinkCount P.b) → ℝ)
      (K_micro : ℝ → Fin (faceLinkCount P.b) → ℝ)
      (a b_rot : ℝ → Fin (faceLinkCount P.b) → E)
      (MA MB : ℝ → E) (Kc : ℝ → ℝ) (T : ℝ),
      0 ≤ T → (∀ e, 0 ≤ w e) → (∑ e, w e = 1) →
      P.K_lo_U1 ≤ wMean Finset.univ w (K_micro 0) → P.K_lo_U1 ≤ Kc 0 →
      (∀ t ∈ Set.Icc 0 T,
        (∀ e, 0 < K_micro t e) ∧
        (∀ e, ‖a t e‖ = 1) ∧ (∀ e, ‖b_rot t e‖ = 1) ∧ ‖MA t‖ ≤ 1 ∧ ‖MB t‖ ≤ 1 ∧
        ‖(∑ e, w e • a t e) - MA t‖ ≤ |P.τ_bdry| ∧
        ‖(∑ e, w e • b_rot t e) - MB t‖ ≤ |P.τ_bdry| ∧
        (∑ e, w e * ‖a t e - MA t‖ ^ 2) ≤ P.σ_bdry ^ 2 ∧
        (∑ e, w e * ‖b_rot t e - MB t‖ ^ 2) ≤ P.σ_bdry ^ 2 ∧
        wVar Finset.univ w (K_micro t) ≤ P.σ_K ^ 2 ∧
        |⟪MA t, MB t⟫ - P.c_open| ≤ |P.δ_align| ∧
        (∀ e, HasDerivAt (fun s => K_micro s e)
          (alignedCliffordCLR_U1 S.η S.r_5D ⟪a t e, b_rot t e⟫ (K_micro t e)) t) ∧
        HasDerivAt Kc (alignedCliffordCLR_U1 S.η S.r_5D P.c_open (Kc t)) t) →
      let Kbar : ℝ → ℝ := fun t => wMean Finset.univ w (K_micro t)
      (∀ t ∈ Set.Icc 0 T, P.K_lo_U1 ≤ Kbar t ∧ P.K_lo_U1 ≤ Kc t) ∧
      |Kbar T - Kc T| ≤
        Real.exp (-(basinContractionRateU1 S P) * T) * |Kbar 0 - Kc 0| +
          derivedShadowingRadiusU1 S P * (1 - Real.exp (-(basinContractionRateU1 S P) * T)) ∧
      |Kbar T - Kc T| ≤ max |Kbar 0 - Kc 0| (derivedShadowingRadiusU1 S P)) := by
  have hr5_ne_nat : S.r_5D ≠ 0 := by
    intro h0
    have h := S.h_clr_5D
    unfold Foundation.Rung0.Spine.clr at h
    have h1 : R0 S.K_5D * Real.cos 0 - 2 * (1 / (S.r_5D : ℝ)) * S.K_5D = 0 :=
      (mul_eq_zero.mp h).resolve_left S.h_η_pos.ne'
    rw [h0, Nat.cast_zero, div_zero, mul_zero, zero_mul, sub_zero, Real.cos_zero, mul_one] at h1
    have hpos : 0 < R0 S.K_5D := div_pos (I1_pos _ S.h_K5_pos) (I0_pos _)
    linarith
  have hr5_pos : (0 : ℝ) < (S.r_5D : ℝ) := by exact_mod_cast Nat.pos_of_ne_zero hr5_ne_nat
  have hm_ge2 : 2 ≤ faceLinkCount P.b := by
    unfold faceLinkCount; nlinarith [P.h_b]
  have hΔ_nn : 0 ≤ geomFidelityCeilingU1 S P := by
    unfold geomFidelityCeilingU1
    exact mul_nonneg S.h_η_pos.le (by positivity)
  have hdrift_lo_pos : 0 < alignedCliffordCLR_U1 S.η S.r_5D P.c_open P.K_lo_U1 :=
    lt_of_le_of_lt hΔ_nn P.h_basin_margin_U1
  have hRlo_pos : 0 < R0 P.K_lo_U1 := div_pos (I1_pos _ P.h_K_lo_U1_pos) (I0_pos _)
  have hlo_inner : 0 < P.c_open * R0 P.K_lo_U1 - 2 * P.K_lo_U1 / (S.r_5D : ℝ) := by
    unfold alignedCliffordCLR_U1 at hdrift_lo_pos
    rw [R_U1_eq_R0] at hdrift_lo_pos
    exact pos_of_mul_pos_right hdrift_lo_pos S.h_η_pos.le
  have hc_open_pos : 0 < P.c_open := by
    have hpos2 : 0 < 2 * P.K_lo_U1 / (S.r_5D : ℝ) := div_pos (by linarith [P.h_K_lo_U1_pos]) hr5_pos
    have hprod_pos : 0 < P.c_open * R0 P.K_lo_U1 := by linarith
    exact pos_of_mul_pos_left hprod_pos hRlo_pos.le
  have hc_open_super : 4 < P.c_open * (S.r_5D : ℝ) := by
    have hlt : R0 P.K_lo_U1 < P.K_lo_U1 / 2 := R0_lt_half P.h_K_lo_U1_pos
    have hmul : 2 * P.K_lo_U1 / (S.r_5D : ℝ) < P.c_open * (P.K_lo_U1 / 2) :=
      lt_trans (sub_pos.mp hlo_inner) (mul_lt_mul_of_pos_left hlt hc_open_pos)
    have h2 : 4 * P.K_lo_U1 < P.c_open * (S.r_5D : ℝ) * P.K_lo_U1 := by
      have := mul_lt_mul_of_pos_right hmul hr5_pos
      field_simp [hr5_pos.ne'] at this; linarith
    nlinarith [P.h_K_lo_U1_pos]
  have hsep : P.c_closed < P.c_open := by
    have : P.c_closed * (S.r_5D : ℝ) < P.c_open * (S.r_5D : ℝ) :=
      lt_trans P.h_c_closed_sub hc_open_super
    exact lt_of_mul_lt_mul_right this hr5_pos.le
  have hμlo_pos : 0 < basinContractionRateU1 S P := by
    unfold basinContractionRateU1
    exact mul_pos S.h_η_pos (sub_pos.mpr P.h_K_lo_U1_contr)
  have hex_U1 : ∃! K_U1 : ℝ, 0 < K_U1 ∧ alignedCliffordCLR_U1 S.η S.r_5D P.c_open K_U1 = 0 :=
    (alignedCliffordCLR_U1_existsUnique_iff S.h_η_pos hr5_pos hc_open_pos).mpr hc_open_super
  have hex_SU2 : ∃! K_SU2 : ℝ, 0 < K_SU2 ∧ alignedCliffordCLR_SU2 S.η S.r_5D P.c_open K_SU2 = 0 :=
    (alignedCliffordCLR_SU2_existsUnique_iff S.h_η_pos hr5_pos hc_open_pos).mpr hc_open_super
  have hK5_rat : S.K_5D / R0 S.K_5D = (S.r_5D : ℝ) / 2 := by
    have hclr5 : R0 S.K_5D = 2 * S.K_5D / (S.r_5D : ℝ) := by
      have h := S.h_clr_5D
      unfold Foundation.Rung0.Spine.clr at h
      have h1 : R0 S.K_5D * Real.cos 0 - 2 * (1 / (S.r_5D : ℝ)) * S.K_5D = 0 :=
        (mul_eq_zero.mp h).resolve_left S.h_η_pos.ne'
      rw [Real.cos_zero, mul_one] at h1
      field_simp [hr5_pos.ne'] at h1 ⊢; linarith
    rw [hclr5]; field_simp [S.h_K5_pos.ne', hr5_pos.ne']
  have hlo_rat : P.K_lo_U1 / R0 P.K_lo_U1 < P.c_open * (S.r_5D : ℝ) / 2 := by
    rw [div_lt_div_iff₀ hRlo_pos (by norm_num : (0 : ℝ) < 2)]
    have h1 : 2 * P.K_lo_U1 < P.c_open * R0 P.K_lo_U1 * (S.r_5D : ℝ) := by
      have := mul_lt_mul_of_pos_right (sub_pos.mp hlo_inner) hr5_pos
      field_simp [hr5_pos.ne'] at this; linarith
    linarith
  have hU1_anti : StrictAntiOn R_U1_deriv (Set.Ioi 0) :=
    strictAntiOn_of_deriv_neg (convex_Ioi 0)
      (fun t ht => (hasDerivAt_R_U1_deriv ht).continuousAt.continuousWithinAt)
      (fun t ht => by
        have ht' : 0 < t := interior_subset ht
        rw [(hasDerivAt_R_U1_deriv ht').deriv]
        exact (R_U1_strict_concave_and_curvature_bounds ht').2)
  have hU1_props : ∀ K_U1 : ℝ, 0 < K_U1 → alignedCliffordCLR_U1 S.η S.r_5D P.c_open K_U1 = 0 →
      P.K_lo_U1 < K_U1 ∧ K_U1 ≤ S.K_5D ∧
      0 < kirchhoffSeriesConductance S.K_5D K_U1 P.b ∧
      kirchhoffSeriesConductance S.K_5D K_U1 P.b < K_U1 ∧
      basinContractionRateU1 S P < -(S.η * (P.c_open * R_U1_deriv K_U1 - 2 / S.r_5D)) := by
    intro K_U1 hKp hKeq
    have hRopos : 0 < R0 K_U1 := div_pos (I1_pos _ hKp) (I0_pos _)
    have hKo_rat : K_U1 / R0 K_U1 = P.c_open * (S.r_5D : ℝ) / 2 := by
      unfold alignedCliffordCLR_U1 at hKeq
      have h1 : P.c_open * R_U1 K_U1 - 2 * K_U1 / (S.r_5D : ℝ) = 0 :=
        (mul_eq_zero.mp hKeq).resolve_left S.h_η_pos.ne'
      rw [R_U1_eq_R0] at h1
      field_simp [hRopos.ne', hr5_pos.ne'] at h1 ⊢; linarith
    have hKlo_lt : P.K_lo_U1 < K_U1 := by
      by_contra hge
      push Not at hge
      rcases lt_or_eq_of_le hge with hgt | heq
      · have hmono := ratio_strictMonoOn (Set.mem_Ioi.mpr hKp) (Set.mem_Ioi.mpr P.h_K_lo_U1_pos) hgt
        dsimp only at hmono; rw [hKo_rat] at hmono; linarith
      · rw [← heq, hKo_rat] at hlo_rat; exact lt_irrefl _ hlo_rat
    have hK_le : K_U1 ≤ S.K_5D := by
      by_contra hgt
      push Not at hgt
      have hmono := ratio_strictMonoOn (Set.mem_Ioi.mpr S.h_K5_pos) (Set.mem_Ioi.mpr hKp) hgt
      dsimp only at hmono; rw [hK5_rat, hKo_rat] at hmono
      have : (S.r_5D : ℝ) < P.c_open * (S.r_5D : ℝ) := by linarith
      have : 1 < P.c_open := by nlinarith
      linarith [P.h_c_open_le1]
    have hkir := kirchhoff_series_conductance_variational_and_dispersion_law
      (Nat.le_trans (by decide : 1 ≤ 2) P.h_b) S.h_K5_pos hKp
    have hderiv_lt : R_U1_deriv K_U1 < R_U1_deriv P.K_lo_U1 :=
      hU1_anti P.h_K_lo_U1_pos hKp hKlo_lt
    have hμ_lt : basinContractionRateU1 S P < -(S.η * (P.c_open * R_U1_deriv K_U1 - 2 / S.r_5D)) := by
      unfold basinContractionRateU1
      have : P.c_open * R_U1_deriv K_U1 < P.c_open * R_U1_deriv P.K_lo_U1 :=
        mul_lt_mul_of_pos_left hderiv_lt hc_open_pos
      nlinarith [S.h_η_pos]
    exact ⟨hKlo_lt, hK_le, hkir.1.1, hkir.1.2.2.2.2.1 P.h_b, hμ_lt⟩
  have hSU2_props : ∀ K_SU2 : ℝ, 0 < K_SU2 → alignedCliffordCLR_SU2 S.η S.r_5D P.c_open K_SU2 = 0 →
      0 < -(S.η * (P.c_open * R_SU2_deriv K_SU2 - 2 / S.r_5D)) := by
    intro K_SU2 hKp hKeq
    have hneg := (living_equilibrium_strictly_contractive_u1_su2 S.h_η_pos hr5_pos
      hc_open_pos hKp).2 hKeq |>.2
    linarith
  have hnogo5 := extensive_plugin_nogo_u1_su2 hm_ge2 S.h_K5_pos
  have hnogo4 := extensive_plugin_nogo_u1_su2 hm_ge2 S.h_K4_pos
  have hkir5 := kirchhoff_series_conductance_variational_and_dispersion_law
    (Nat.le_trans (by decide : 1 ≤ 2) P.h_b) S.h_K5_pos S.h_K5_pos
  have hclosed := closed_shell_exponential_decoupling_u1_su2 S.h_η_pos hr5_pos
    P.h_c_closed_nn P.h_c_closed_sub
  have hshad := (living_clr_basin_shadowing_u1_su2 (rEff := (S.r_5D : ℝ))
    S.h_η_pos hc_open_pos P.h_K_lo_U1_pos hΔ_nn).1 hμlo_pos P.h_basin_margin_U1
  refine ⟨⟨hnogo5, ⟨hnogo4.1.1, hnogo4.2.1⟩⟩,
    ⟨hclosed.1,
     fun K T hTpos hKp hKode =>
       ⟨(hclosed.2.1 K T hTpos.le hKp hKode).1, (hclosed.2.1 K T hTpos.le hKp hKode).2 hTpos⟩,
     fun dt Kseq hdt hdt_lt hK0 hstep n =>
       ⟨(hclosed.2.2 dt Kseq hdt hdt_lt hK0 hstep n).1,
        (hclosed.2.2 dt Kseq hdt hdt_lt hK0 hstep n).2.1⟩⟩,
    ⟨hc_open_pos, hc_open_super, hsep, hμlo_pos, hex_U1, hex_SU2, hU1_props, hSU2_props⟩,
    ⟨hkir5.2.1.1, hkir5.2.2.2.2⟩, ?_, ?_⟩
  · intro E _ _ w K a b_rot MA MB hw hsum hKpos hau hbu hMA hMB hτA hτB hσA hσB hvK halign_c
    exact geom_bridge_fidelity_envelope_copen S P w K a b_rot MA MB
      hw hsum hKpos hau hbu hMA hMB hτA hτB hσA hσB hvK halign_c
  · intro E _ _ w K_micro a b_rot MA MB Kc T hT hw hsum hKbar0 hKc0 hreg Kbar
    let δ_actual : ℝ → ℝ := fun t =>
      (∑ e : Fin (faceLinkCount P.b),
        w e * alignedCliffordCLR_U1 S.η S.r_5D ⟪a t e, b_rot t e⟫ (K_micro t e)) -
      alignedCliffordCLR_U1 S.η S.r_5D P.c_open (Kbar t)
    have hKbar_deriv : ∀ t ∈ Set.Icc 0 T,
        HasDerivAt Kbar (alignedCliffordCLR_U1 S.η S.r_5D P.c_open (Kbar t) + δ_actual t) t := by
      intro t ht
      have hterm : ∀ e ∈ (Finset.univ : Finset (Fin (faceLinkCount P.b))),
          HasDerivAt (fun s => w e * K_micro s e)
            (w e * alignedCliffordCLR_U1 S.η S.r_5D ⟪a t e, b_rot t e⟫ (K_micro t e)) t :=
        fun e _ => ((hreg t ht).2.2.2.2.2.2.2.2.2.2.2.1 e).const_mul (w e)
      have hsum_deriv : HasDerivAt (fun s => ∑ e : Fin (faceLinkCount P.b), w e * K_micro s e)
          (∑ e : Fin (faceLinkCount P.b),
            w e * alignedCliffordCLR_U1 S.η S.r_5D ⟪a t e, b_rot t e⟫ (K_micro t e)) t :=
        HasDerivAt.fun_sum hterm
      convert hsum_deriv using 1
      dsimp only [δ_actual]; ring
    have hδ_le : ∀ t ∈ Set.Icc 0 T, |δ_actual t| ≤ geomFidelityCeilingU1 S P := by
      intro t ht
      obtain ⟨hKp, hau, hbu, hMA, hMB, hτA, hτB, hσA, hσB, hvK, halign_c, _, _⟩ := hreg t ht
      exact geom_bridge_fidelity_envelope_copen S P w (K_micro t) (a t) (b_rot t) (MA t) (MB t)
        hw hsum hKp hau hbu hMA hMB hτA hτB hσA hσB hvK halign_c
    have hKc_deriv : ∀ t ∈ Set.Icc 0 T,
        HasDerivAt Kc (alignedCliffordCLR_U1 S.η S.r_5D P.c_open (Kc t)) t :=
      fun t ht => (hreg t ht).2.2.2.2.2.2.2.2.2.2.2.2
    simpa [basinContractionRateU1, derivedShadowingRadiusU1] using
      hshad Kbar Kc δ_actual T hT hKbar0 hKc0 hKbar_deriv hKc_deriv hδ_le

/-- **Tight Non-Vacuous Canonical Witness (`b = 4`, `K_lo_U1 = 17/10`, `derivedShadowingRadiusU1 < 1/100`):**
instantiates the strictly irreducible `8`-data/`7`-proof `AdaptiveMetaOscillatorScalingPackage S`
directly on `canonicalSubstrate_exists` with `b = 4` (`m = 16` face links), `c_closed = 1/4`,
`c_open = 4/5`, lower basin `K_lo_U1 = 17/10`, `τ_bdry = 1/10000`, `σ_bdry = 1/1000`, `σ_K = 1/1000`,
`δ_align = 1/10000`, and proves directly via the kernel-certified Amos bound `amos_lower_lt_R0` that
`derivedShadowingRadiusU1 S P < 1 / 100` with derived unique `U(1)` & `SU(2)` equilibria and
automatic basin retention on `[17/10, ∞)`. -/
theorem canonical_adaptive_meta_oscillator_instantiation :
    ∃ (S : SubstrateSpec) (P : AdaptiveMetaOscillatorScalingPackage S),
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      P.b = 4 ∧ faceLinkCount P.b = 16 ∧
      P.c_closed = 1 / 4 ∧ P.c_open = 4 / 5 ∧
      P.K_lo_U1 = 17 / 10 ∧
      P.τ_bdry = 1 / 10000 ∧ P.σ_bdry = 1 / 1000 ∧ P.σ_K = 1 / 1000 ∧ P.δ_align = 1 / 10000 ∧
      0 < subcriticalDecayRate S.η S.r_5D P.c_closed ∧
      0 < basinContractionRateU1 S P ∧
      (∃! K_U1 : ℝ, 0 < K_U1 ∧ alignedCliffordCLR_U1 S.η S.r_5D P.c_open K_U1 = 0) ∧
      (∃! K_SU2 : ℝ, 0 < K_SU2 ∧ alignedCliffordCLR_SU2 S.η S.r_5D P.c_open K_SU2 = 0) ∧
      derivedShadowingRadiusU1 S P < 1 / 100 := by
  obtain ⟨S, hr4, hr5, _, _⟩ := canonicalSubstrate_exists
  have hR0_lo : (170 / 277 : ℝ) < R0 (17 / 10 : ℝ) := by
    have hamos := amos_lower_lt_R0 (by norm_num : (0 : ℝ) < 17 / 10)
    have hsqrt_lt : Real.sqrt ((17 / 10 : ℝ) ^ 2 + 9 / 4) < 227 / 100 := by
      have hsq : (17 / 10 : ℝ) ^ 2 + 9 / 4 < (227 / 100 : ℝ) ^ 2 := by norm_num
      have h1 := Real.sqrt_lt_sqrt (by positivity) hsq
      rwa [Real.sqrt_sq (by norm_num)] at h1
    have hden_pos : 0 < 1 / 2 + Real.sqrt ((17 / 10 : ℝ) ^ 2 + 9 / 4) := by
      linarith [Real.sqrt_nonneg ((17 / 10 : ℝ) ^ 2 + 9 / 4)]
    have hden_lt : 1 / 2 + Real.sqrt ((17 / 10 : ℝ) ^ 2 + 9 / 4) < 277 / 100 := by linarith
    have hdiv : (170 / 277 : ℝ) < (17 / 10 : ℝ) / (1 / 2 + Real.sqrt ((17 / 10 : ℝ) ^ 2 + 9 / 4)) := by
      rw [lt_div_iff₀ hden_pos]; nlinarith
    exact hdiv.trans hamos
  have hR'_lt : R_U1_deriv (17 / 10 : ℝ) < 20129 / 76729 := by
    unfold R_U1_deriv
    have hsq : (170 / 277 : ℝ) ^ 2 < R0 (17 / 10 : ℝ) ^ 2 :=
      pow_lt_pow_left₀ hR0_lo (by norm_num) (by norm_num)
    have hdiv : (100 / 277 : ℝ) < R0 (17 / 10 : ℝ) / (17 / 10 : ℝ) := by
      rw [lt_div_iff₀ (by norm_num : (0 : ℝ) < 17 / 10)]; linarith
    linarith
  have hμ_raw_gt : (7 / 100 : ℝ) < 2 / (S.r_5D : ℝ) - (4 / 5 : ℝ) * R_U1_deriv (17 / 10 : ℝ) := by
    rw [hr5]; norm_num; linarith
  have hKlo_contr : (4 / 5 : ℝ) * R_U1_deriv (17 / 10 : ℝ) < 2 / (S.r_5D : ℝ) := by linarith
  have hdrift_lo_gt : S.η / 200 < alignedCliffordCLR_U1 S.η S.r_5D (4 / 5) (17 / 10) := by
    unfold alignedCliffordCLR_U1
    rw [R_U1_eq_R0, hr5]
    have hinner : (1 / 200 : ℝ) < (4 / 5 : ℝ) * R0 (17 / 10 : ℝ) - 2 * (17 / 10 : ℝ) / (7 : ℕ) := by
      norm_num; linarith
    have hmul := mul_lt_mul_of_pos_left hinner S.h_η_pos
    linarith
  have hgeom_lt :
      S.η * (|(1 / 1000 : ℝ)| * |(1 / 1000 : ℝ)| + (1 / 2 : ℝ) * (1 / 1000 : ℝ) ^ 2 +
        2 * |(1 / 10000 : ℝ)| + (1 / 1000 : ℝ) ^ 2 + |(1 / 10000 : ℝ)|) < S.η / 3000 := by
    have hc : |(1 / 1000 : ℝ)| * |(1 / 1000 : ℝ)| + (1 / 2 : ℝ) * (1 / 1000 : ℝ) ^ 2 +
        2 * |(1 / 10000 : ℝ)| + (1 / 1000 : ℝ) ^ 2 + |(1 / 10000 : ℝ)| < 1 / 3000 := by norm_num
    have hmul := mul_lt_mul_of_pos_left hc S.h_η_pos
    linarith
  have hmargin :
      S.η * (|(1 / 1000 : ℝ)| * |(1 / 1000 : ℝ)| + (1 / 2 : ℝ) * (1 / 1000 : ℝ) ^ 2 +
        2 * |(1 / 10000 : ℝ)| + (1 / 1000 : ℝ) ^ 2 + |(1 / 10000 : ℝ)|) <
      alignedCliffordCLR_U1 S.η S.r_5D (4 / 5) (17 / 10) :=
    lt_trans hgeom_lt (lt_trans (by linarith [S.h_η_pos]) hdrift_lo_gt)
  let P : AdaptiveMetaOscillatorScalingPackage S :=
    { b := 4
      c_closed := 1 / 4
      c_open := 4 / 5
      K_lo_U1 := 17 / 10
      τ_bdry := 1 / 10000
      σ_bdry := 1 / 1000
      σ_K := 1 / 1000
      δ_align := 1 / 10000
      h_b := by norm_num
      h_c_closed_nn := by norm_num
      h_c_closed_sub := by rw [hr5]; norm_num
      h_c_open_le1 := by norm_num
      h_K_lo_U1_pos := by norm_num
      h_K_lo_U1_contr := hKlo_contr
      h_basin_margin_U1 := hmargin }
  have hbr := adaptive_meta_oscillator_scaling_substrate_bridge.{0, 0} S P
  have hμlo_pos : 0 < basinContractionRateU1 S P := hbr.2.2.1.2.2.2.1
  have hrad_lt : derivedShadowingRadiusU1 S P < 1 / 100 := by
    unfold derivedShadowingRadiusU1
    rw [div_lt_iff₀ hμlo_pos]
    have hμlo_gt : (7 / 100 : ℝ) * S.η < basinContractionRateU1 S P := by
      unfold basinContractionRateU1
      have hmul := mul_lt_mul_of_pos_left hμ_raw_gt S.h_η_pos
      dsimp [P]; linarith
    have hg : geomFidelityCeilingU1 S P < S.η / 3000 := hgeom_lt
    linarith [S.h_η_pos]
  exact ⟨S, P, hr4, hr5, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl,
    hbr.2.1.1, hμlo_pos, hbr.2.2.1.2.2.2.2.1, hbr.2.2.1.2.2.2.2.2.1, hrad_lt⟩

end AdaptiveMetaOscillatorSubstrateBridge

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (4 NODES — MODULE 92)
    ########################################################################################## -/

section RegisteredNodes

def node_coherence_capital_block_partition_and_rotor_alignment_law : NodeMeta :=
  { decl := ``coherence_capital_block_partition_and_rotor_alignment_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{InnerProductSpace, Finset.sum_fiberwise_of_maps_to, Finset.sum_mul_sq_le_sq_mul_sq}, CliffordMotherPrimitive.{cliffordMotherEnergy, cliffordBond}",
      "MODEL: arbitrary finite graph block partition blockOf : iota -> beta splitting bond-level capital and CliffordMotherPrimitive energy into blockInternalSum + blockExternalSum; Hilbert-space block mean resultant M_S, internal coherence amplitude R_S = ||M_S||, and unit collective rotor U_S = M_S / R_S unifying U(1) = S^1 subset R^2 and Spin(3) ~= SU(2) = S^3 subset R^4",
      "SCOPE: exports all 9 Part-1 laws directly in its type: general directed block partition, block nonnegativity for nonnegative bond functionals, symmetric ordered-pair partition on Fin M, exact cliffordMotherEnergy block conservation, 0 <= R_S <= 1 with blockUnitRotor_spec (||U_S|| = 1 and R_S * U_S = M_S) and dispersion identities 1 - R_S^2 and (for R_S > 0) 2(1 - R_S), exact weighted interface alignment decomposition separating boundary tilt tau_A, tau_B from fluctuation covariance sigma_A * sigma_B, matched-centroid quadratic bound, exact pointwise/mean alignment bounds |c_e| <= 1, |cbar| <= 1 and unit-rotor alignment variance bound Var_w(c) <= 2(sigma_A^2 + sigma_B^2), and exact product-interface factorization. HARD BOUNDARY: pure finite-graph and Hilbert-space identities; empirical 3D lattice measurements of tau_A, R_A, and interface alignment across b = 2, 4, 8 are verified in EXP-LP-092"
    ],
    title := "PART 1 (MOD 92) — EXACT COHERENCE CAPITAL & CLIFFORD BLOCK-ROTOR PARTITION + INTERFACE ALIGNMENT FIDELITY LAW",
    paper := "Foundation/Rung2_Matter_3D/AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff.lean (Module 92, Part 1)" }

def node_oscillator_scaling_fidelity_and_extensive_nogo_law : NodeMeta :=
  { decl := ``oscillator_scaling_fidelity_and_extensive_nogo_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Bessel.{I0, I1, R0, In, hasDerivAt_R0, R0_deriv_pos, scha_sharp, In_recurrence}, SettledLattice.{R0_lt_half, ratio_strictMonoOn}, CliffordMotherPrimitive.{R_U1, R_SU2, turan_order2, R_SU2_div_id_strictAntiOn}, Mod76.{alignedCliffordCLR_U1, alignedCliffordCLR_SU2}, Mod92.Part1",
      "MODEL: transcendental Bessel responses R_U1(K) = I_1(K)/I_0(K) and R_SU2(K) = I_2(2K)/I_1(2K) under intensive per-bond average Kbar = sum w_e K_e vs. extensive interface sum m * Kbar across m >= 2 interface links, plus zero-parameter Kirchhoff series conductance G_eff(K_int, Kbar, b) = ((b - 1)/K_int + 1/Kbar)^(-1)",
      "SCOPE: exports directly in its type ALL 8 Part-2 laws in full: HasDerivAt certificates, derivative-ratio bounds (0 < R_U1' < R0/K, 0 < R_SU2' < R_SU2/K, R_G' < 1/2), and strict concavity (-1 < R_U1'' < 0, -2 < R_SU2'' < 0) for all K > 0, Extensive-Plug-In No-Go R_G(m * Kbar) < m * R_G(Kbar) for all m >= 2 and Kbar > 0, quadratic Jensen-Taylor defect sandwich (M2 = 1 for U(1), M2 = 2 for SU(2)), exact 3-term intensive CliffordCLR drift identity and envelope for BOTH U(1) and SU(2), direct geometric unit-rotor CliffordCLR fidelity bound for BOTH U(1) and SU(2), bulk-representative zero-tilt O(1 - R_A) + O(1 - R_B) + O(Var_w K) corollary for BOTH U(1) and SU(2), incidence-preserving cubic-face boundary-tilt obstruction counterexample (with aFace f = uA(0, f.1, f.2), bFace f = uB(b-1, f.1, f.2), wVar K = 0), and the full variational Kirchhoff series-conductance law (lower bound, attainment, strict uniqueness, rigid-limit gap, homogeneous limit, and for all k with sin(k/2) != 0, exact discrete sine-ratio dispersion lambda_rigid/lambda_fine = b*S_b(k) [overshooting toward b as k -> 0] vs. lambda_kirchhoff/lambda_fine = S_b(k) with 0 <= S_b(k) <= 1). HARD BOUNDARY: certifies exact ODE drift and variational dispersion bounds; 3D living vs. frozen benchmarks across b = 2, 4, 8 and L = 8 -> 16 -> 32 are verified in EXP-LP-092"
    ],
    title := "PART 2 (MOD 92) — STRICT CONCAVITY OF `R_U1` & `R_SU2`, EXTENSIVE NO-GO, GEOMETRIC FIDELITY & KIRCHHOFF DISPERSION LAW",
    paper := "Foundation/Rung2_Matter_3D/AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff.lean (Module 92, Part 2)" }

def node_closed_shell_decoupling_and_contractive_handoff_law : NodeMeta :=
  { decl := ``closed_shell_decoupling_and_contractive_handoff_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: SettledLattice.{R0_lt_half}, CliffordMotherPrimitive.{R_SU2_lt_half}, Mod76.{alignedCliffordCLR_U1, alignedCliffordCLR_SU2, alignedCliffordCLR_U1_existsUnique_iff, alignedCliffordCLR_SU2_existsUnique_iff}, Mod92.Part2.{R_U1_deriv_bounds, R_SU2_deriv_bounds, R_U1_strict_concave_and_curvature_bounds, R_SU2_strict_concave_and_curvature_bounds}",
      "MODEL: subcritical decay rate subcriticalDecayRate eta rEff c = eta * (2 / rEff - c / 2) for 0 <= c < 4 / rEff, Jacobian slope eta * (c * R_G'(K_*) - 2 / rEff) at supercritical living equilibria, and half-line interval-contractive basin [K_lo, infty) for actual alignedCliffordCLR_U1 and alignedCliffordCLR_SU2",
      "SCOPE: exports directly in its type ALL 6 Part-3 laws: continuous C^1 and discrete forward-Euler (with derived inductive positivity from K_0 > 0) exponential self-severing for all 0 <= c < 4 / rEff, HasDerivAt Jacobian certificates + strict negative slope + positive equilibrium uniqueness for U(1) and SU(2), direct half-line contractivity living_clr_interval_contractive_u1_su2, direct inward-drift basin retention positive_inward_drift_basin_retention, specialized continuous basin-retaining shadowing directly on alignedCliffordCLR_U1 and alignedCliffordCLR_SU2 (when mu_lo > 0 and Delta < F(K_lo)), and abstract interval-restricted continuous + discrete one-step contractive recursion shadowing. HARD BOUNDARY: certifies 1D fixed-alignment coupling dynamics and abstract discrete recursions; live coupled 3D phase-plus-bond trajectories are verified in EXP-LP-092"
    ],
    title := "PART 3 (MOD 92) — CLOSED-SHELL SELF-SEVERING, EQUILIBRIUM UNIQUENESS & BASIN-RETAINING LIVING `CliffordCLR` SHADOWING LAW",
    paper := "Foundation/Rung2_Matter_3D/AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff.lean (Module 92, Part 3)" }

def node_adaptive_meta_oscillator_scaling_substrate_bridge : NodeMeta :=
  { decl := ``adaptive_meta_oscillator_scaling_substrate_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{SubstrateSpec, canonicalSubstrate_exists}, Mod71.{amos_lower_lt_R0}, Mod76.{alignedCliffordCLR_U1, alignedCliffordCLR_SU2, alignedCliffordCLR_U1_existsUnique_iff, alignedCliffordCLR_SU2_existsUnique_iff}, Mod92.Parts1-3",
      "MODEL: strictly irreducible (8 data / 7 proof fields) bridge package AdaptiveMetaOscillatorScalingPackage S wiring ANY Rung-0 SubstrateSpec S directly into 3D block side b >= 2 (faceLinkCount b = b^2 >= 4), closed-shell vs. open-valence alignments (c_closed, c_open), certified lower basin K_lo_U1, and geometric + alignment-mismatch interface ceilings (tau_bdry, sigma_bdry, sigma_K, delta_align) with unique positive equilibria K_U1 and K_SU2 derived rather than stored",
      "SCOPE: parametrically proves over ANY S : SubstrateSpec 6 multi-step S- and living-CliffordCLR-coupled laws: extensive no-go on S.K_5D > 0 and S.K_4D > 0 (U(1) & SU(2), m = b^2 >= 4), continuous + forward-Euler (0 < dt, dt*(2*S.eta/S.r_5D) < 1) closed-shell self-severing on (S.eta, S.r_5D), derived supercriticality + unique positive U(1)/SU(2) equilibria + open-valence softening K_U1 <= S.K_5D + strict basin inclusion K_lo_U1 < K_U1 + Kirchhoff softening G_eff(S.K_5D, K_U1, b) < K_U1 + contraction hierarchy, homogeneous Kirchhoff conductance S.K_5D/b and exact discrete sine-ratio dispersion rescue 0 <= S_b(k) <= 1 on (S.K_5D, b) for sin(k/2) != 0 (removing rigid b*S_b(k) -> b overshoot as k -> 0), instantaneous Fin(b^2) unit-rotor geometric fidelity around c_open, and end-to-end composed U(1) microscopic-to-macroscopic basin-retaining shadowing directly from time-indexed bond-by-bond living alignedCliffordCLR_U1 ODEs against the autonomous fixed-c_open macro ODE (requiring both initial values Kbar 0, Kc 0 >= K_lo_U1 and the package basin margins mu_lo > 0 and Delta_tot < F_{c_open}(K_lo_U1)) within exp(-mu_lo T)|e_0| + derivedShadowingRadiusU1 S P * (1 - exp(-mu_lo T)) <= max(|e_0|, derivedShadowingRadiusU1 S P) (asymptotic radius tightly witnessed < 1/100 on canonicalSubstrate_exists at b = 4, K_lo = 17/10 via amos_lower_lt_R0). HARD BOUNDARY (eft_interface_bridged): identifying 3D cubic face cardinality with b^2 and wiring S.r_5D into block-interface dynamics are explicit typed bridge postulates; empirical 3D benchmarks are verified in EXP-LP-092 (12/12 PASS, 0/357120 face violations)"
    ],
    title := "PART 4 (MOD 92) — STRICTLY IRREDUCIBLE `AdaptiveMetaOscillatorScalingPackage` BRIDGE & COMPOSED MICRO-TO-MACRO SHADOWING (`.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff.lean (Module 92, Part 4)" }

end RegisteredNodes

end

end Foundation.Rung2.AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff
