import Foundation.Meta
import Foundation.Rung0_Substrate.WeylDenominator
import Foundation.Rung2_Matter_3D.FourDCanonicalHremdRelaxationAndLivingEquilibriumLaw

/-!
# Module 119 (Rung 2.22 / Target 3C-2 — Exact Non-Local Volume Teleport `T(28 ⊕ 82)`,
# Strictly-Convex Finite-Size Volume Parallel Tempering (`V-PT`), & Two-Stage Living
# `CliffordCLR` Stationary Equilibrium: `EXP-LP-119`)

**Core Paradigm:** "No AI, No Neural Networks — All Physics, Mathematics, and Geometry —
ALWAYS ON A LIVING LATTICE (`dK/dt ≠ 0`)."

**Scientific Purpose (Breaking `EXP-LP-118`'s Global Droplet-Nucleation & Orthogonal-Mode Barriers):**
In `EXP-LP-118 R2`, linear `-λ R_1` H-REMD closed local simplex observables cleanly and confirmed
unconditional 3-arm Living `CliffordCLR` coupling separation (`K_liv < K_1`), but global `S^1`
droplet relaxation stalled above `~8k` simplices (`RT = 0` at `14k–24k`) because:
(i) local Pachner moves diffuse 3-volume across `T` time slices only diffusively (`O(T²)`), and
(ii) forcing the 1D volume dipole `R_1` alone leaves an orthogonal 3D-connectivity slow coordinate
(`N_0 / N_4`) out of equilibrium across the non-convex droplet-nucleation barrier.

Module 119 and its companion experiment `EXP-LP-119` establish the exact algebraic,
combinatorial, convex-analytic, and finite-state Markov-reversibility foundations accompanying
**Exact Non-Local Atomic Volume Teleportation `T(28 ⊕ 82)`**, **Finite-Size Volume Parallel
Tempering (`V-PT`)**, and **Two-Stage Living `CliffordCLR` Verification**:
1. **Part 1 (`.mathematics`):** Exact combinatorial and bare-action invariance of the compound
   vertex-disjoint non-local move `T(28 ⊕ 82)` (`ΔN_0 = ΔN_{4,41} = ΔN_{4,32} = ΔN_4 = ΔN_{3,SL} = 0`,
   `ΔS_CDT ≡ 0` identically), exact Metropolis-Hastings detailed balance with proposal ratio
   `n_{v8} / n'_{v8}` under arbitrary total actions `S_X, S_Y`, and exact zero-sum inter-slice
   3-volume transport when `t_add ≠ t_rem`. *(Note: the C implementation also permits
   vertex-disjoint same-slice proposals `t_add = t_rem`, which preserve exact detailed balance and
   global counts with zero net inter-slice transport.)*
2. **Part 2 (`.mathematics`):** Shared-`(κ_0, Δ)` Finite-Size Volume Parallel Tempering (`V-PT`)
   with signed `1/V` schedule `K_4(V) = K_4^{(0)} + c_1 (1/V - 1/V_0)`:
   - exact cancellation of `(κ_0, Δ, N_0, N_{4,41})` in the pairwise swap exponent and exact
     two-replica Metropolis-Hastings swap detailed balance;
   - exact shared-`K_4` pure-spring reduction and exact `1/V` endpoint interpolation;
   - **conditional** strict convexification `F'' + 2 ε > 0` **given** an externally supplied
     curvature lower bound `F'' ≥ -C_inf` and window width `σ < 1 / √C_inf`, together with the
     idealized harmonic linear-response identity `|(-δK_4 / (2 ε))| / σ = |δK_4| · σ` *(neither
     establishes an empirical curvature bound `C_inf` or equilibrium centering guarantee for
     finite-size 4D CDT ladders, which must be audited empirically)*;
   - exact `π`-reversibility of the symmetrized random-order even/odd double-swap kernel
     `Q = (P_E P_O + P_O P_E) / 2` *(full product-measure invariance and unbiased slot-0
     marginals follow under standard Markov invariance assumptions on the composite within-slot
     and swap chain, not proved in isolation here)*.
3. **Part 3 (`.mathematics`):**
   - **(3A)** scalar force-disagreement lower bound: opposing scalar forces `g_W > 0 > g_C`
     imply `max(|g_W - g_*|, |g_C - g_*|) ≥ (g_W - g_C) / 2 > 0` for any reference scalar `g_*`
     *(pure scalar disagreement inequality; does not by itself identify an orthogonal slow
     coordinate)*;
   - **(3B)** exact 3-state full-return round-trip FSM transition invariant (zero credit for
     half-trips; increment equals `1` iff returning to slot `0` from `.visitedTop`);
   - **(3C)** unconditional Living `CliffordCLR` Bessel root ordering (`K_liv < K_1` for
     `0 < c < 1`) plus the **conditional** triangle-inequality two-start bound
     `|X_W - X_C| ≤ 2 ε` assuming proximity to a common reference `X_*` *(supplies no
     convergence proof)*.
4. **Part 4 (`.rooted`, `eft_interface_bridged`):** Constructive bridge (`Part 4A`) and
   non-vacuous existence witness (`Part 4B`) instantiating any Rung-0 `SubstrateSpec S`
   (`r_4D = 5`) via Module 118 onto explicitly listed subsets of Parts 1–3.
   *(Hard boundary: exact algebraic, combinatorial, conditional convex-analytic, and finite-state
   Markov-reversibility laws; realized 4D CDT swap rates, round trips, Warm-vs-Cold closure,
   window centering, 3-arm Living dynamics, and UV `a/ℓ_Pl(N_4)` scaling are audited empirically
   in `EXP-LP-119`.)*
-/

namespace Foundation.Rung2.FourDNonLocalTeleportAndVolumeTemperingRelaxationLaw

open Foundation.Meta
open Foundation.Bessel
open Foundation.Rung0
open Foundation.Rung2.UnifiedPhysicsInterface
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
open Foundation.Rung2.LivingAutonomousSingleGraphSelfGravitationLaw
open Foundation.Rung2.LivingJointVariationalAdjointAnisotropicHopAndShapiroLaw
open Foundation.Rung2.LivingFluidRewiringResolutionScalingWepAndCdtFssLaw
open Foundation.Rung2.AutonomousThermalShearMeltingFluidRawHopLaw
open Foundation.Rung2.FourDQuantumGeometryContinuumFssAndLivingCdtAttractorLaw
open Foundation.Rung2.FourDCanonicalHremdRelaxationAndLivingEquilibriumLaw

noncomputable section

/-! ##########################################################################################
    PART 1: EXACT NON-LOCAL ATOMIC VOLUME-TELEPORT MOVE `T(28 ⊕ 82)` & DETAILED BALANCE
    ########################################################################################## -/

section Part1NonLocalTeleport2882

/-- Canonical 4D CDT bare Regge action with total-`N_4` quadratic volume fixing:
`S_CDT = -(κ_0 + 6 Δ) N_0 + K_4 (N_{4,41} + N_{4,32}) + Δ N_{4,41} + ε (N_{4,41} + N_{4,32} - V_tgt)^2`. -/
def cdtTotalN4Action (κ0 K4 Δ ε V_tgt N0 N41 N32 : ℝ) : ℝ :=
  -(κ0 + 6 * Δ) * N0 + K4 * (N41 + N32) + Δ * N41 + ε * (N41 + N32 - V_tgt) ^ 2

/-- Post-move simplex counts after atomic compound teleport `T(28 ⊕ 82)`:
`(2,8)` adds `(+1, +6, 0, +3)` on slice `t_add`, while vertex-disjoint `(8,2)` removes
`(-1, -6, 0, -3)` on slice `t_rem`. -/
def teleport2882Counts (N0 N41 N32 N3SL : ℝ) : ℝ × ℝ × ℝ × ℝ :=
  (N0 + 1 - 1, N41 + 6 - 6, N32 + 0 - 0, N3SL + 3 - 3)

/-- Proposal probability of selecting `(f, w)` uniformly from `N_{3,SL}` spacelike tetrahedra
and `n_{v8}` order-8 vertices: `q = 1 / (N_{3,SL} * n_{v8})`. -/
def teleportProposalProb (N3SL n_v8 : ℝ) : ℝ :=
  1 / (N3SL * n_v8)

/-- Exact Metropolis-Hastings acceptance ratio for `T(28 ⊕ 82)` under arbitrary total action
difference `dS = S_tot(X') - S_tot(X)`: `min(1, (n_v8 / n_v8') * exp(-dS))`. -/
def teleportMHAccept (n_v8 n_v8' dS : ℝ) : ℝ :=
  min 1 ((n_v8 / n_v8') * Real.exp (-dS))

/-- **Part 1 Headline Theorem (`root := .mathematics`):**
Proves directly for the vertex-disjoint compound non-local volume-teleport move `T(28 ⊕ 82)`:
- **(1A) Exact Combinatorial & Bare Regge Action Invariance:** All global simplex counts
  `(N_0, N_{4,41}, N_{4,32}, N_4, N_{3,SL})` and the full canonical 4D CDT bare action
  `cdtTotalN4Action` are preserved identically (`ΔS_CDT = 0`) for every `(κ_0, K_4, Δ, ε, V_tgt)`;
- **(1B) Exact Metropolis-Hastings Detailed Balance:** For any positive `N_{3,SL}, n_{v8}, n'_{v8}`
  and any total actions `S_X, S_Y` (pure Boltzmann `S_aux = 0` or arbitrary auxiliary potential),
  `exp(-S_X) * q(X → Y) * α(X → Y) = exp(-S_Y) * q(Y → X) * α(Y → X)` identically;
- **(1C) Exact Zero-Sum Inter-Slice 3-Volume Transport:** Adding `+3` spacelike tetrahedra to
  slice `t_add` and removing `-3` from slice `t_rem` (`t_add ≠ t_rem`) conserves total spatial
  3-volume `∑_t V'(t) = ∑_t V(t)` identically on any `T`-slice triangulation. -/
theorem nonlocal_teleport_28_82_action_invariance_and_detailed_balance_law :
    (∀ κ0 K4 Δ ε V_tgt N0 N41 N32 N3SL : ℝ,
      let c' := teleport2882Counts N0 N41 N32 N3SL
      c' = (N0, N41, N32, N3SL) ∧
      (c'.2.1 + c'.2.2.1 = N41 + N32) ∧
      cdtTotalN4Action κ0 K4 Δ ε V_tgt c'.1 c'.2.1 c'.2.2.1 =
        cdtTotalN4Action κ0 K4 Δ ε V_tgt N0 N41 N32) ∧
    (∀ N3SL n_v8 n_v8' S_X S_Y : ℝ,
      0 < N3SL → 0 < n_v8 → 0 < n_v8' →
      Real.exp (-S_X) * teleportProposalProb N3SL n_v8 * teleportMHAccept n_v8 n_v8' (S_Y - S_X) =
        Real.exp (-S_Y) * teleportProposalProb N3SL n_v8' * teleportMHAccept n_v8' n_v8 (S_X - S_Y)) ∧
    (∀ (T : ℕ) (t_add t_rem : Fin T) (V : Fin T → ℝ),
      t_add ≠ t_rem →
      (∑ t : Fin T, (if t = t_add then V t + 3 else if t = t_rem then V t - 3 else V t)) =
        ∑ t : Fin T, V t) := by
  refine ⟨?_, ?_, ?_⟩
  · intro κ0 K4 Δ ε V_tgt N0 N41 N32 N3SL
    dsimp only [teleport2882Counts]
    refine ⟨?_, by ring, ?_⟩
    · ext <;> ring
    · unfold cdtTotalN4Action
      ring
  · intro N3SL n_v8 n_v8' S_X S_Y hN h1 h2
    unfold teleportProposalProb teleportMHAccept
    set r : ℝ := (n_v8 / n_v8') * Real.exp (-(S_Y - S_X))
    have hr_pos : 0 < r := by positivity
    have hinv : (n_v8' / n_v8) * Real.exp (-(S_X - S_Y)) = r⁻¹ := by
      dsimp only [r]
      rw [mul_inv, inv_div, ← Real.exp_neg]
      congr 2
      ring
    rw [hinv]
    have hbal :
        Real.exp (-S_X) * (1 / (N3SL * n_v8)) * r =
          Real.exp (-S_Y) * (1 / (N3SL * n_v8')) := by
      dsimp only [r]
      have hexp : Real.exp (-S_X) * Real.exp (-(S_Y - S_X)) = Real.exp (-S_Y) := by
        rw [← Real.exp_add]
        congr 1
        ring
      calc
        Real.exp (-S_X) * (1 / (N3SL * n_v8)) * ((n_v8 / n_v8') * Real.exp (-(S_Y - S_X)))
          = (Real.exp (-S_X) * Real.exp (-(S_Y - S_X))) * ((1 / (N3SL * n_v8)) * (n_v8 / n_v8')) := by ring
        _ = Real.exp (-S_Y) * (1 / (N3SL * n_v8')) := by
            rw [hexp]
            congr 1
            field_simp [hN.ne', h1.ne', h2.ne']
    rcases le_or_gt r 1 with hle | hgt
    · have h1_le : 1 ≤ r⁻¹ := (one_le_inv₀ hr_pos).mpr hle
      rw [min_eq_right hle, min_eq_left h1_le, mul_one]
      exact hbal
    · have hinv_le : r⁻¹ ≤ 1 := (inv_le_one₀ hr_pos).mpr (le_of_lt hgt)
      rw [min_eq_left (le_of_lt hgt), min_eq_right hinv_le, mul_one]
      have hbal' :
          Real.exp (-S_X) * (1 / (N3SL * n_v8)) =
            Real.exp (-S_Y) * (1 / (N3SL * n_v8')) * r⁻¹ := by
        calc
          Real.exp (-S_X) * (1 / (N3SL * n_v8))
            = (Real.exp (-S_X) * (1 / (N3SL * n_v8)) * r) * r⁻¹ := by
                field_simp [hr_pos.ne']
          _ = Real.exp (-S_Y) * (1 / (N3SL * n_v8')) * r⁻¹ := by rw [hbal]
      exact hbal'
  · intro T t_add t_rem V hne
    have hsplit :
        ∀ t : Fin T,
          (if t = t_add then V t + 3 else if t = t_rem then V t - 3 else V t) =
            V t + (if t = t_add then (3 : ℝ) else 0) + (if t = t_rem then (-3 : ℝ) else 0) := by
      intro t
      by_cases h1 : t = t_add
      · subst h1
        simp [hne]
      · by_cases h2 : t = t_rem
        · subst h2
          simp [h1]
          ring
        · simp [h1, h2]
    simp_rw [hsplit]
    rw [Finset.sum_add_distrib, Finset.sum_add_distrib]
    simp

end Part1NonLocalTeleport2882

/-! ##########################################################################################
    PART 2: STRICTLY-CONVEX FINITE-SIZE VOLUME PARALLEL TEMPERING (`V-PT`) & EO/OE REVERSIBILITY
    ########################################################################################## -/

section Part2VolumeParallelTemperingAndReversibility

/-- Per-slot volume-window action part `W(N_4; K_4, ε, V_tgt) = K_4 N_4 + ε (N_4 - V_tgt)^2`
in shared-`(κ_0, Δ)` Volume Parallel Tempering (`V-PT`). -/
def vptWindowEnergy (K4 ε V_tgt N4 : ℝ) : ℝ :=
  K4 * N4 + ε * (N4 - V_tgt) ^ 2

/-- Exact `V-PT` swap action difference depending strictly on `(N_{4,a}, N_{4,b})`
(independent of `κ_0, Δ, N_0, N_{4,41}`):
`ΔS_swap = (W_b(N_{4,a}) + W_a(N_{4,b})) - (W_a(N_{4,a}) + W_b(N_{4,b}))`. -/
def vptSwapDeltaS (K4_a ε_a V_a K4_b ε_b V_b N4_a N4_b : ℝ) : ℝ :=
  (vptWindowEnergy K4_b ε_b V_b N4_a + vptWindowEnergy K4_a ε_a V_a N4_b) -
    (vptWindowEnergy K4_a ε_a V_a N4_a + vptWindowEnergy K4_b ε_b V_b N4_b)

/-- Signed 1-parameter `1/V` finite-size critical coupling schedule
`K_4(V) = K_4^{(0)} + c_1 (1/V - 1/V_0)`. -/
def vptFiniteSizeK4 (K4_top c1 V_top V : ℝ) : ℝ :=
  K4_top + c1 * (1 / V - 1 / V_top)

/-- Symmetrized random-order even/odd double-swap Markov kernel
`Q(x, y) = (1/2) ∑_z P_E(x, z) P_O(z, y) + (1/2) ∑_z P_O(x, z) P_E(z, y)` on `Fin n`. -/
def eoOeSymKernel {n : ℕ} (P_E P_O : Fin n → Fin n → ℝ) (x y : Fin n) : ℝ :=
  (1 / 2 : ℝ) * (∑ z : Fin n, P_E x z * P_O z y) +
    (1 / 2 : ℝ) * (∑ z : Fin n, P_O x z * P_E z y)

/-- **Part 2 Headline Theorem (`root := .mathematics`):**
Proves directly for Shared-`(κ_0, Δ)` Finite-Size Volume Parallel Tempering (`V-PT`):
- **(2A) Exact Cancellation of `(κ_0, Δ, N_0, N_{4,41})` & Exact Two-Replica `V-PT` Swap Detailed Balance:**
  For any shared `(κ_0, Δ)`, any two manifolds `(N_{0,a}, N_{41,a}, N_{32,a})` and
  `(N_{0,b}, N_{41,b}, N_{32,b})`, and any slot parameters `(K_{4,a}, ε_a, V_a)`, `(K_{4,b}, ε_b, V_b)`,
  the full CDT swap action difference equals `vptSwapDeltaS` identically and obeys exact two-replica
  Metropolis-Hastings detailed balance *(full product-measure invariance and unbiased slot-0
  marginals follow under standard Markov invariance assumptions on the composite chain)*;
- **(2B) Exact Shared-`K_4` Pure-Spring Reduction & Exact Endpoint Interpolation of `1/V` Law:**
  When `K_{4,a} = K_{4,b}`, the `K_4 N_4` terms cancel identically in `vptSwapDeltaS`; and for any
  `0 < V_bot < V_top`, setting `c_1 = (K4_bot - K4_top) / (1/V_bot - 1/V_top)` interpolates both
  endpoints identically (`vptFiniteSizeK4 ... V_top = K4_top` and `... V_bot = K4_bot`);
- **(2C) Conditional Strict Convexification & Idealized Harmonic Offset Identity:**
  **Assuming** an externally supplied curvature lower bound `F'' ≥ -C_inf` (`C_inf > 0`) and
  `0 < σ < 1 / √C_inf` with `ε = 1 / (2 σ²)`, total quadratic curvature satisfies `F'' + 2 ε > 0`;
  and the idealized harmonic linear-response offset satisfies `|(-δK_4 / (2 ε))| / σ = |δK_4| · σ`.
  *(Hard boundary: conditional algebraic inequality only; does NOT establish an empirical `C_inf`
  bound or measured window-centering guarantee for finite-size CDT ladders.)*
- **(2D) Exact `π`-Reversibility of Symmetrized EO/OE Double-Swap Kernel:** Whenever `P_E` and
  `P_O` are each `π`-reversible on `Fin n`, `eoOeSymKernel P_E P_O` is strictly `π`-reversible. -/
theorem strictly_convex_volume_pt_swap_db_and_eo_oe_reversibility_law :
    (∀ κ0 Δ K4_a ε_a V_a K4_b ε_b V_b N0_a N41_a N32_a N0_b N41_b N32_b : ℝ,
      let S_aa := cdtTotalN4Action κ0 K4_a Δ ε_a V_a N0_a N41_a N32_a
      let S_bb := cdtTotalN4Action κ0 K4_b Δ ε_b V_b N0_b N41_b N32_b
      let S_ab := cdtTotalN4Action κ0 K4_b Δ ε_b V_b N0_a N41_a N32_a
      let S_ba := cdtTotalN4Action κ0 K4_a Δ ε_a V_a N0_b N41_b N32_b
      let dS := vptSwapDeltaS K4_a ε_a V_a K4_b ε_b V_b (N41_a + N32_a) (N41_b + N32_b)
      (S_ab + S_ba) - (S_aa + S_bb) = dS ∧
      hremdJointWeight S_aa S_bb * min 1 (Real.exp (-dS)) =
        hremdJointWeight S_ba S_ab * min 1 (Real.exp dS)) ∧
    (∀ K4 ε_a V_a ε_b V_b N4_a N4_b : ℝ,
      vptSwapDeltaS K4 ε_a V_a K4 ε_b V_b N4_a N4_b =
        (ε_b * (N4_a - V_b) ^ 2 + ε_a * (N4_b - V_a) ^ 2) -
          (ε_a * (N4_a - V_a) ^ 2 + ε_b * (N4_b - V_b) ^ 2)) ∧
    (∀ K4_top K4_bot V_top V_bot : ℝ, 0 < V_bot → V_bot < V_top →
      let c1 := (K4_bot - K4_top) / (1 / V_bot - 1 / V_top)
      vptFiniteSizeK4 K4_top c1 V_top V_top = K4_top ∧
      vptFiniteSizeK4 K4_top c1 V_top V_bot = K4_bot) ∧
    (∀ F_pp C_inf σ δK4 : ℝ, 0 < C_inf → 0 < σ → σ < 1 / Real.sqrt C_inf → -C_inf ≤ F_pp →
      let ε := 1 / (2 * σ ^ 2)
      0 < F_pp + 2 * ε ∧ |(-δK4 / (2 * ε))| / σ = |δK4| * σ) ∧
    (∀ (n : ℕ) (π : Fin n → ℝ) (P_E P_O : Fin n → Fin n → ℝ),
      (∀ x y, π x * P_E x y = π y * P_E y x) →
      (∀ x y, π x * P_O x y = π y * P_O y x) →
      ∀ x y, π x * eoOeSymKernel P_E P_O x y = π y * eoOeSymKernel P_E P_O y x) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro κ0 Δ K4_a ε_a V_a K4_b ε_b V_b N0_a N41_a N32_a N0_b N41_b N32_b
    dsimp only
    have hdiff :
        (cdtTotalN4Action κ0 K4_b Δ ε_b V_b N0_a N41_a N32_a +
            cdtTotalN4Action κ0 K4_a Δ ε_a V_a N0_b N41_b N32_b) -
          (cdtTotalN4Action κ0 K4_a Δ ε_a V_a N0_a N41_a N32_a +
            cdtTotalN4Action κ0 K4_b Δ ε_b V_b N0_b N41_b N32_b) =
          vptSwapDeltaS K4_a ε_a V_a K4_b ε_b V_b (N41_a + N32_a) (N41_b + N32_b) := by
      unfold cdtTotalN4Action vptSwapDeltaS vptWindowEnergy
      ring
    refine ⟨hdiff, ?_⟩
    set dS := vptSwapDeltaS K4_a ε_a V_a K4_b ε_b V_b (N41_a + N32_a) (N41_b + N32_b)
    unfold hremdJointWeight
    rcases le_or_gt 0 dS with hge | hlt
    · have h1 : Real.exp (-dS) ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
      have h2 : 1 ≤ Real.exp dS := Real.one_le_exp hge
      rw [min_eq_right h1, min_eq_left h2, mul_one]
      rw [← Real.exp_add, ← Real.exp_add, ← Real.exp_add]
      congr 1
      linear_combination hdiff
    · have h1 : 1 ≤ Real.exp (-dS) := Real.one_le_exp (by linarith)
      have h2 : Real.exp dS ≤ 1 := Real.exp_le_one_iff.mpr (le_of_lt hlt)
      rw [min_eq_left h1, min_eq_right h2, mul_one]
      rw [← Real.exp_add, ← Real.exp_add, ← Real.exp_add]
      congr 1
      linear_combination hdiff
  · intro K4 ε_a V_a ε_b V_b N4_a N4_b
    unfold vptSwapDeltaS vptWindowEnergy
    ring
  · intro K4_top K4_bot V_top V_bot hVb hlt
    have hVt : 0 < V_top := lt_trans hVb hlt
    have hden_pos : 0 < 1 / V_bot - 1 / V_top := by
      have h1 : 1 / V_top < 1 / V_bot := one_div_lt_one_div_of_lt hVb hlt
      linarith
    dsimp only [vptFiniteSizeK4]
    constructor
    · ring
    · rw [div_mul_cancel₀ _ hden_pos.ne']
      ring
  · intro F_pp C_inf σ δK4 hC hσ hlt hF
    dsimp only
    have hsq_pos : 0 < Real.sqrt C_inf := Real.sqrt_pos.mpr hC
    have hmul : σ * Real.sqrt C_inf < 1 := (lt_div_iff₀ hsq_pos).mp hlt
    have hsq_lt : σ ^ 2 * C_inf < 1 := by
      have hnn : 0 ≤ σ * Real.sqrt C_inf := by positivity
      have h2 : (σ * Real.sqrt C_inf) ^ 2 < 1 ^ 2 := by nlinarith
      have hrew : (σ * Real.sqrt C_inf) ^ 2 = σ ^ 2 * C_inf := by
        rw [mul_pow, Real.sq_sqrt (le_of_lt hC)]
      linarith
    have h2e_gt : C_inf < 2 * (1 / (2 * σ ^ 2)) := by
      have h2e_eq : 2 * (1 / (2 * σ ^ 2)) = 1 / σ ^ 2 := by
        field_simp [hσ.ne']
      rw [h2e_eq]
      exact (lt_div_iff₀ (sq_pos_of_pos hσ)).mpr (by linarith)
    refine ⟨by linarith, ?_⟩
    have hshift : -δK4 / (2 * (1 / (2 * σ ^ 2))) = -δK4 * σ ^ 2 := by
      field_simp [hσ.ne']
    rw [hshift, abs_mul, abs_neg, abs_of_pos (sq_pos_of_pos hσ)]
    field_simp [hσ.ne']
  · intro n π P_E P_O hE hO x y
    unfold eoOeSymKernel
    have hterm1 :
        π x * (∑ z : Fin n, P_E x z * P_O z y) =
          π y * (∑ z : Fin n, P_O y z * P_E z x) := by
      rw [Finset.mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl ?_
      intro z _
      calc
        π x * (P_E x z * P_O z y) = (π x * P_E x z) * P_O z y := by ring
        _ = (π z * P_E z x) * P_O z y := by rw [hE x z]
        _ = (π z * P_O z y) * P_E z x := by ring
        _ = (π y * P_O y z) * P_E z x := by rw [hO z y]
        _ = π y * (P_O y z * P_E z x) := by ring
    have hterm2 :
        π x * (∑ z : Fin n, P_O x z * P_E z y) =
          π y * (∑ z : Fin n, P_E y z * P_O z x) := by
      rw [Finset.mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl ?_
      intro z _
      calc
        π x * (P_O x z * P_E z y) = (π x * P_O x z) * P_E z y := by ring
        _ = (π z * P_O z x) * P_E z y := by rw [hO x z]
        _ = (π z * P_E z y) * P_O z x := by ring
        _ = (π y * P_E y z) * P_O z x := by rw [hE z y]
        _ = π y * (P_E y z * P_O z x) := by ring
    calc
      π x * ((1 / 2 : ℝ) * (∑ z : Fin n, P_E x z * P_O z y) +
          (1 / 2 : ℝ) * (∑ z : Fin n, P_O x z * P_E z y))
        = (1 / 2 : ℝ) * (π x * (∑ z : Fin n, P_E x z * P_O z y)) +
          (1 / 2 : ℝ) * (π x * (∑ z : Fin n, P_O x z * P_E z y)) := by ring
      _ = (1 / 2 : ℝ) * (π y * (∑ z : Fin n, P_O y z * P_E z x)) +
          (1 / 2 : ℝ) * (π y * (∑ z : Fin n, P_E y z * P_O z x)) := by rw [hterm1, hterm2]
      _ = π y * ((1 / 2 : ℝ) * (∑ z : Fin n, P_E y z * P_O z x) +
          (1 / 2 : ℝ) * (∑ z : Fin n, P_O y z * P_E z x)) := by ring

end Part2VolumeParallelTemperingAndReversibility

/-! ##########################################################################################
    PART 3: ORTHOGONAL UMBRELLA HYSTERESIS, TWO-STAGE LIVING EQUILIBRIUM, & 3-STATE RT FSM
    ########################################################################################## -/

section Part3OrthogonalObstructionLivingStationarityAndRtFsm

/-- Harmonic umbrella thermodynamic-integration mean force estimator `g(u) = -κ (u_mean - u_0)`. -/
def umbrellaMeanForce (κ u0 u_mean : ℝ) : ℝ :=
  -κ * (u_mean - u0)

/-- Exact 3-state full-return round-trip FSM state for a replica walker on slots `0 .. M-1`:
- `0` = unvisited slot `0` since production entry,
- `1` = has visited slot `0` (waiting to reach top slot `M-1`),
- `2` = has visited slot `0` and then reached top slot `M-1` (returning to slot `0` completes 1 RT). -/
inductive RtWalkerState : Type
  | unvisited : RtWalkerState
  | visitedBottom : RtWalkerState
  | visitedTop : RtWalkerState
  deriving DecidableEq

/-- Single-step transition of the 3-state full-return RT FSM upon observing whether the walker
is currently at bottom slot `0` (`atBottom`) or top slot `M-1` (`atTop`), returning
`(nextState, rtIncrement)`. -/
def rtFsmStep (st : RtWalkerState) (atBottom atTop : Bool) : RtWalkerState × Nat :=
  let (st1, inc) :=
    if atBottom then
      match st with
      | .unvisited => (.visitedBottom, 0)
      | .visitedBottom => (.visitedBottom, 0)
      | .visitedTop => (.visitedBottom, 1)
    else (st, 0)
  let st2 :=
    if atTop then
      match st1 with
      | .visitedBottom => .visitedTop
      | other => other
    else st1
  (st2, inc)

/-- **Part 3 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(3A) Scalar Force-Disagreement Lower Bound:** For any opposing real scalars `g_W > 0 > g_C`
  and any reference value `g_*`, `g_W - g_C > 0` and
  `max(|g_W - g_*|, |g_C - g_*|) ≥ (g_W - g_C) / 2 > 0`. *(Pure scalar disagreement inequality;
  cannot by itself identify an orthogonal slow coordinate without empirical matching-coordinate
  evidence.)*
- **(3B) Exact 3-State Full-Return RT FSM Half-Trip Rejection & Full-Trip Certification:**
  - From `.unvisited`, visiting bottom alone (`atBottom = true, atTop = false`) or top alone
    (`atBottom = false, atTop = true`) produces `rtIncrement = 0`;
  - A half-trip `bottom → top` (`.visitedBottom` followed by `atTop = true, atBottom = false`)
    transitions to `.visitedTop` with `rtIncrement = 0`;
  - Only returning to bottom from `.visitedTop` (`atBottom = true, atTop = false`) produces
    `rtIncrement = 1` and resets cleanly to `.visitedBottom` for the next full round trip;
- **(3C) Unconditional Living `CliffordCLR` Separation & Conditional Triangle-Inequality Closure:**
  Unconditional Bessel root ordering (`0 < c < 1 ⟹ K_liv < K_1`) paired with the **conditional**
  triangle-inequality bound `|X_W - X_*| ≤ ε ∧ |X_C - X_*| ≤ ε ⟹ |X_W - X_C| ≤ 2 ε`
  *(assumes proximity to a common reference `X_*`; supplies no convergence proof)*. -/
theorem orthogonal_umbrella_hysteresis_rt_fsm_and_living_stationarity_law :
    (∀ g_W g_C g_star : ℝ, 0 < g_W → g_C < 0 →
      0 < g_W - g_C ∧
      (g_W - g_C) / 2 ≤ max |g_W - g_star| |g_C - g_star|) ∧
    ((rtFsmStep .unvisited true false = (.visitedBottom, 0)) ∧
      (rtFsmStep .unvisited false true = (.unvisited, 0)) ∧
      (rtFsmStep .visitedBottom false true = (.visitedTop, 0)) ∧
      (rtFsmStep .visitedTop true false = (.visitedBottom, 1)) ∧
      (∀ st atB atT, (rtFsmStep st atB atT).2 = 1 ↔ (atB = true ∧ st = .visitedTop))) ∧
    (∀ c r K_liv K_1 : ℝ, 0 < c → c < 1 → 0 < r → 0 < K_liv → 0 < K_1 →
      c * R0 K_liv = 2 * K_liv / r → R0 K_1 = 2 * K_1 / r → K_liv < K_1) ∧
    (∀ X_W X_C X_star ε : ℝ,
      |X_W - X_star| ≤ ε → |X_C - X_star| ≤ ε → |X_W - X_C| ≤ 2 * ε) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro g_W g_C g_star hW hC
    refine ⟨by linarith, ?_⟩
    have htri : |g_W - g_C| ≤ |g_W - g_star| + |g_star - g_C| := abs_sub_le g_W g_star g_C
    rw [abs_sub_comm g_star g_C, abs_of_pos (by linarith)] at htri
    have h1 : |g_W - g_star| ≤ max |g_W - g_star| |g_C - g_star| := le_max_left _ _
    have h2 : |g_C - g_star| ≤ max |g_W - g_star| |g_C - g_star| := le_max_right _ _
    linarith
  · refine ⟨rfl, rfl, rfl, rfl, ?_⟩
    intro st atB atT
    cases st <;> cases atB <;> cases atT <;> simp [rtFsmStep]
  · exact living_3arm_causal_bessel_separation_and_hysteresis_closure_law.1
  · intro X_W X_C X_star ε
    exact (living_3arm_causal_bessel_separation_and_hysteresis_closure_law.2.2 X_W X_C X_star ε).1

end Part3OrthogonalObstructionLivingStationarityAndRtFsm

/-! ##########################################################################################
    PART 4: `.rooted` MOTHER-PRIMITIVE BRIDGE & NON-VACUOUS WITNESS (`eft_interface_bridged`)
    ########################################################################################## -/

section Part4RootedBridgeAndWitness

/-- **Part 4A Headline Bridge (`root := .rooted`, `eft_interface_bridged`):**
Constructively instantiates any Rung-0 `SubstrateSpec S` (`r_4D = 5`, `K_inf = S.K_4D`) via
`Module 118` Part 4A and conjoins **exactly** the following 11 projected conjuncts:
1. Vacuum `CliffordCLR` equilibrium (`alignedCliffordCLR_U1 = 0`), `K_inf > 0`, `F_Bessel K_inf > 0`,
   cohesive `γ_PPN = 1`, and zero-tadpole stabilized cohesive equilibrium at `(1, 0, 1)`;
2. Part 1B projected exact `T(28 ⊕ 82)` Metropolis-Hastings detailed balance;
3. Part 2A/2C/2D projected exact two-replica `V-PT` swap detailed balance, conditional strict
   convexification `F'' + 2 ε > 0` (given `F'' ≥ -C_inf` and `σ < 1 / √C_inf`), and exact
   `π`-reversibility of the symmetrized EO/OE double-swap kernel;
4. Part 3B/3C projected exact 3-state RT FSM increment equivalence
   `(rtFsmStep st atB atT).2 = 1 ↔ (atB = true ∧ st = .visitedTop)` and unconditional Living
   `K_liv < K_1` Bessel root ordering.
*(Bare-action invariance, zero-sum slice transport, `1/V` interpolation, scalar force-disagreement,
and conditional triangle closure are proved in Parts 1–3 rather than projected here. Empirical
4D CDT relaxation, Living 3-arm dynamics, and UV `a/ℓ_Pl(N_4)` scaling are audited in `EXP-LP-119`.)* -/
theorem nonlocal_teleport_volume_pt_and_living_stationary_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) :
    let K_inf := S.K_4D
    alignedCliffordCLR_U1 S.η 6 (5 / 6) K_inf = 0 ∧
    0 < K_inf ∧
    0 < F_Bessel K_inf ∧
    gammaPPNCohesive (5 / 3) 1 = 1 ∧
    (stabilizedCohesiveCellEnergy 1 0 1 = 0 ∧ stabilizedCohesiveDerivU 1 0 1 = 0) ∧
    (∀ N3SL n_v8 n_v8' S_X S_Y : ℝ,
      0 < N3SL → 0 < n_v8 → 0 < n_v8' →
      Real.exp (-S_X) * teleportProposalProb N3SL n_v8 * teleportMHAccept n_v8 n_v8' (S_Y - S_X) =
        Real.exp (-S_Y) * teleportProposalProb N3SL n_v8' * teleportMHAccept n_v8' n_v8 (S_X - S_Y)) ∧
    (∀ κ0 Δ K4_a ε_a V_a K4_b ε_b V_b N0_a N41_a N32_a N0_b N41_b N32_b : ℝ,
      let S_aa := cdtTotalN4Action κ0 K4_a Δ ε_a V_a N0_a N41_a N32_a
      let S_bb := cdtTotalN4Action κ0 K4_b Δ ε_b V_b N0_b N41_b N32_b
      let S_ab := cdtTotalN4Action κ0 K4_b Δ ε_b V_b N0_a N41_a N32_a
      let S_ba := cdtTotalN4Action κ0 K4_a Δ ε_a V_a N0_b N41_b N32_b
      let dS := vptSwapDeltaS K4_a ε_a V_a K4_b ε_b V_b (N41_a + N32_a) (N41_b + N32_b)
      hremdJointWeight S_aa S_bb * min 1 (Real.exp (-dS)) =
        hremdJointWeight S_ba S_ab * min 1 (Real.exp dS)) ∧
    (∀ F_pp C_inf σ : ℝ, 0 < C_inf → 0 < σ → σ < 1 / Real.sqrt C_inf → -C_inf ≤ F_pp →
      0 < F_pp + 2 * (1 / (2 * σ ^ 2))) ∧
    (∀ (n : ℕ) (π : Fin n → ℝ) (P_E P_O : Fin n → Fin n → ℝ),
      (∀ x y, π x * P_E x y = π y * P_E y x) →
      (∀ x y, π x * P_O x y = π y * P_O y x) →
      ∀ x y, π x * eoOeSymKernel P_E P_O x y = π y * eoOeSymKernel P_E P_O y x) ∧
    (∀ st atB atT, (rtFsmStep st atB atT).2 = 1 ↔ (atB = true ∧ st = .visitedTop)) ∧
    (∀ c r K_liv K_1 : ℝ, 0 < c → c < 1 → 0 < r → 0 < K_liv → 0 < K_1 →
      c * R0 K_liv = 2 * K_liv / r → R0 K_1 = 2 * K_1 / r → K_liv < K_1) := by
  have h118 := canonical_4d_hremd_relaxation_and_living_equilibrium_bridge S hr4
  dsimp only at h118 ⊢
  obtain ⟨hvac, hKpos, hFpos, hgam1, hstab0, _, _, _, _, _, hkliv, _⟩ := h118
  have h1 := nonlocal_teleport_28_82_action_invariance_and_detailed_balance_law
  have h2 := strictly_convex_volume_pt_swap_db_and_eo_oe_reversibility_law
  have h3 := orthogonal_umbrella_hysteresis_rt_fsm_and_living_stationarity_law
  refine ⟨hvac, hKpos, hFpos, hgam1, hstab0, h1.2.1, ?_, ?_, h2.2.2.2.2, h3.2.1.2.2.2.2, hkliv⟩
  · intro κ0 Δ K4_a ε_a V_a K4_b ε_b V_b N0_a N41_a N32_a N0_b N41_b N32_b
    exact (h2.1 κ0 Δ K4_a ε_a V_a K4_b ε_b V_b N0_a N41_a N32_a N0_b N41_b N32_b).2
  · intro F_pp C_inf σ hC hσ hlt hF
    exact (h2.2.2.2.1 F_pp C_inf σ 0 hC hσ hlt hF).1

/-- **Part 4B Non-Vacuous Witness (`root := .rooted`, `eft_interface_bridged`):**
Constructive non-vacuous existence witness on `canonicalSubstrate_exists` projecting **exactly**
`r_4D = 5, r_5D = 7`, vacuum `CliffordCLR` equilibrium, `K_4D > 0`, `F_Bessel K_4D > 0`,
`γ_PPN = 1`, exact `T(28 ⊕ 82)` MH detailed balance, conditional `V-PT` strict convexification
`F'' + 2 ε > 0`, exact 3-state RT FSM increment equivalence, and unconditional Living `K_liv < K_1`
Bessel separation. *(Pairwise `V-PT` swap balance and EO/OE reversibility are proved in Parts 2 and 4A.)* -/
theorem nonlocal_teleport_volume_pt_and_living_stationary_witness :
    ∃ S : SubstrateSpec,
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
      0 < S.K_4D ∧
      0 < F_Bessel S.K_4D ∧
      gammaPPNCohesive (5 / 3) 1 = 1 ∧
      (∀ N3SL n_v8 n_v8' S_X S_Y : ℝ,
        0 < N3SL → 0 < n_v8 → 0 < n_v8' →
        Real.exp (-S_X) * teleportProposalProb N3SL n_v8 * teleportMHAccept n_v8 n_v8' (S_Y - S_X) =
          Real.exp (-S_Y) * teleportProposalProb N3SL n_v8' * teleportMHAccept n_v8' n_v8 (S_X - S_Y)) ∧
      (∀ F_pp C_inf σ : ℝ, 0 < C_inf → 0 < σ → σ < 1 / Real.sqrt C_inf → -C_inf ≤ F_pp →
        0 < F_pp + 2 * (1 / (2 * σ ^ 2))) ∧
      (∀ st atB atT, (rtFsmStep st atB atT).2 = 1 ↔ (atB = true ∧ st = .visitedTop)) ∧
      (∀ c r K_liv K_1 : ℝ, 0 < c → c < 1 → 0 < r → 0 < K_liv → 0 < K_1 →
        c * R0 K_liv = 2 * K_liv / r → R0 K_1 = 2 * K_1 / r → K_liv < K_1) := by
  obtain ⟨S, hr4, hr5, _, _⟩ := canonicalSubstrate_exists
  have hbr := nonlocal_teleport_volume_pt_and_living_stationary_bridge S hr4
  dsimp only at hbr
  obtain ⟨hvac, hKpos, hFpos, hgam1, _, htele, _, hconv, _, hfsm, hkliv⟩ := hbr
  exact ⟨S, hr4, hr5, hvac, hKpos, hFpos, hgam1, htele, hconv, hfsm, hkliv⟩

end Part4RootedBridgeAndWitness

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 119)
    ########################################################################################## -/

section RegisteredNodes

def node_nonlocal_teleport_28_82_action_invariance_and_detailed_balance_law : NodeMeta :=
  { decl := ``nonlocal_teleport_28_82_action_invariance_and_detailed_balance_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{Real.exp_add, Real.exp_neg, Finset.sum_add_distrib, field_simp}",
      "MODEL: compound vertex-disjoint non-local volume-teleport move T(28 + 82) with uniform proposal q = 1 / (N_{3,SL} * n_{v8}) and MH ratio min(1, (n_{v8} / n'_{v8}) * exp(-dS))",
      "SCOPE: proves directly (1A) exact invariance of all simplex counts (N_0, N_{4,41}, N_{4,32}, N_4, N_{3,SL}) and bare 4D CDT Regge action (dS_CDT = 0 identically); (1B) exact Metropolis-Hastings detailed balance for arbitrary total actions S_X, S_Y; and (1C) exact zero-sum inter-slice 3-volume transport across arbitrary distinct slices (note: the C implementation also permits disjoint same-slice proposals, preserving DB and counts with zero net inter-slice transport). HARD BOUNDARY: exact algebraic & detailed-balance law; PL-manifold link audit and empirical mixing speed are verified in EXP-LP-119"
    ],
    title := "PART 1 (MOD 119) — EXACT NON-LOCAL VOLUME-TELEPORT `T(28 ⊕ 82)` INVARIANCE & DETAILED BALANCE",
    paper := "Foundation/Rung2_Matter_3D/FourDNonLocalTeleportAndVolumeTemperingRelaxationLaw.lean (Module 119, Part 1)" }

def node_strictly_convex_volume_pt_swap_db_and_eo_oe_reversibility_law : NodeMeta :=
  { decl := ``strictly_convex_volume_pt_swap_db_and_eo_oe_reversibility_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{Real.exp_add, Real.sqrt_pos, Real.sq_sqrt, Finset.mul_sum}",
      "MODEL: shared-(kappa_0, Delta) Volume Parallel Tempering (V-PT) with signed 1/V finite-size K_4(V), quadratic volume window W_k(N_4) = K_4^{(k)} N_4 + eps_k (N_4 - V_k)^2, and symmetrized EO/OE double-swap kernel",
      "SCOPE: proves directly (2A) exact cancellation of (kappa_0, Delta, N_0, N_{4,41}) in pairwise V-PT swaps and exact two-replica MH detailed balance (full product-measure slot-0 marginal invariance follows under standard invariant-kernel assumptions on the composite chain); (2B) exact shared-K_4 pure-spring reduction and exact 1/V endpoint interpolation; (2C) conditional strict convexification F'' + 2 eps > 0 given externally supplied F'' >= -C_inf and sigma < 1 / sqrt(C_inf), plus idealized harmonic drift identity |(-dK_4/(2 eps))|/sigma = |dK_4| * sigma (no empirical curvature bound or measured window-centering guarantee is established here); and (2D) exact pi-reversibility of symmetrized EO/OE double swaps. HARD BOUNDARY: exact pairwise, conditional convexity & reversibility law; realized V-PT window offsets, swap rates, and round trips are audited empirically in EXP-LP-119"
    ],
    title := "PART 2 (MOD 119) — STRICTLY-CONVEX FINITE-SIZE `V-PT` DETAILED BALANCE & EO/OE REVERSIBILITY",
    paper := "Foundation/Rung2_Matter_3D/FourDNonLocalTeleportAndVolumeTemperingRelaxationLaw.lean (Module 119, Part 2)" }

def node_orthogonal_umbrella_hysteresis_rt_fsm_and_living_stationarity_law : NodeMeta :=
  { decl := ``orthogonal_umbrella_hysteresis_rt_fsm_and_living_stationarity_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung2.FourDCanonicalHremdRelaxationAndLivingEquilibriumLaw.living_3arm_causal_bessel_separation_and_hysteresis_closure_law (Module 118 Part 3)",
      "MODEL: 1D harmonic umbrella thermodynamic-integration forces (g_W, g_C), 3-state full-return RT FSM (unvisited -> visitedBottom -> visitedTop -> visitedBottom), and two-stage Living CliffordCLR stationary closure",
      "SCOPE: proves directly (3A) scalar force-disagreement lower bound max(|g_W - g_*|, |g_C - g_*|) >= (g_W - g_C)/2 > 0 for opposing scalars g_W > 0 > g_C (pure scalar bound; does not independently identify an orthogonal slow coordinate); (3B) exact 3-state RT FSM half-trip rejection and strict 0 -> M-1 -> 0 increment equivalence; and (3C) unconditional Living K_liv < K_1 Bessel root ordering plus conditional triangle-inequality closure |X_W - X_C| <= 2 eps assuming proximity to a common reference X_* (supplies no convergence proof). HARD BOUNDARY: exact scalar-metric, FSM, and fixed-point laws; empirical 18k umbrella control and Living dynamics are audited in EXP-LP-119"
    ],
    title := "PART 3 (MOD 119) — ORTHOGONAL UMBRELLA HYSTERESIS, 3-STATE RT FSM & LIVING STATIONARITY",
    paper := "Foundation/Rung2_Matter_3D/FourDNonLocalTeleportAndVolumeTemperingRelaxationLaw.lean (Module 119, Part 3)" }

def node_nonlocal_teleport_volume_pt_and_living_stationary_bridge : NodeMeta :=
  { decl := ``nonlocal_teleport_volume_pt_and_living_stationary_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "ROOTED: Foundation.Rung2.FourDCanonicalHremdRelaxationAndLivingEquilibriumLaw.canonical_4d_hremd_relaxation_and_living_equilibrium_bridge (Module 118 Part 4A)",
      "ROOTED: Foundation.Rung0.gS1_strictAnti (WeylDenominator.lean, unconditional via Bessel.scha_sharp)",
      "SCOPE (eft_interface_bridged): constructive bridge instantiating SubstrateSpec (r_4D = 5) onto 11 explicitly projected conjuncts (vacuum CliffordCLR, K_4D > 0, F_Bessel > 0, gamma_PPN = 1, stabilized cohesive equilibrium, exact T(28 + 82) MH detailed balance, exact two-replica V-PT swap detailed balance, conditional strict convexification F'' + 2 eps > 0 given F'' >= -C_inf and sigma < 1/sqrt(C_inf), EO/OE double-swap pi-reversibility, exact 3-state RT FSM increment equivalence, and unconditional Living K_liv < K_1 separation). Empirical 4D CDT relaxation, window centering & UV scaling remain audited in EXP-LP-119"
    ],
    title := "PART 4A (MOD 119) — ROOTED NON-LOCAL TELEPORT, STRICTLY-CONVEX `V-PT` & LIVING STATIONARY BRIDGE",
    paper := "Foundation/Rung2_Matter_3D/FourDNonLocalTeleportAndVolumeTemperingRelaxationLaw.lean (Module 119, Part 4A)" }

def node_nonlocal_teleport_volume_pt_and_living_stationary_witness : NodeMeta :=
  { decl := ``nonlocal_teleport_volume_pt_and_living_stationary_witness,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "ROOTED: Foundation.Rung2.UnifiedPhysicsInterface.canonicalSubstrate_exists",
      "ROOTED: nonlocal_teleport_volume_pt_and_living_stationary_bridge (Module 119 Part 4A)",
      "SCOPE (eft_interface_bridged): non-vacuous constructive existence witness projecting r_4D = 5, r_5D = 7, vacuum CliffordCLR equilibrium, K_4D > 0, F_Bessel K_4D > 0, gamma_PPN = 1, exact T(28 + 82) MH detailed balance, conditional V-PT strict convexification, exact 3-state RT FSM increment equivalence, and unconditional Living K_liv < K_1 separation (V-PT swap balance and EO/OE reversibility are proved in Parts 2 and 4A)"
    ],
    title := "PART 4B (MOD 119) — NON-VACUOUS NON-LOCAL TELEPORT, `V-PT` & LIVING STATIONARY WITNESS",
    paper := "Foundation/Rung2_Matter_3D/FourDNonLocalTeleportAndVolumeTemperingRelaxationLaw.lean (Module 119, Part 4B)" }

end RegisteredNodes

end

end Foundation.Rung2.FourDNonLocalTeleportAndVolumeTemperingRelaxationLaw
