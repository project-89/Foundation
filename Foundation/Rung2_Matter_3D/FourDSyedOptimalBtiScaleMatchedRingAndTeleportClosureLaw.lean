import Foundation.Meta
import Foundation.Rung0_Substrate.WeylDenominator
import Foundation.Rung2_Matter_3D.FourDCyclicTimeSymmetryModeSelectiveBipolarAndTwoSidedClosureLaw

/-!
# Module 126 (Rung 2.29 / `Target 3C-2` — Compute-Normalized Syed Optimal Replica-Count Law,
# Exact Teleport-Mixture & Iterated-Kernel Detailed Balance, Slope-Capped Monotone `B_TI`
# Lipschitz Bounds, Scale-Matched Time-Ring Non-Wrapping Law & LOO-Certified Closure: `EXP-LP-126`)

**Core Paradigm:** "No AI, No Neural Networks — All Physics, Mathematics, and Geometry —
ALWAYS ON A LIVING LATTICE (`dK/dt ≠ 0`)."

**Scientific Purpose (`Target 3C-2` Final Boss Transport & Large-Volume Closure):**
In locked `EXP-LP-125` (commit `a90e477cd`, Astra `xhigh` R1 `PASS`, `0 P0 / 0 P1`), `ModeSel_Bip10_ZT_125`
(`M = 24`, `K_PHYS = 6`) achieved `4/4` joint spatial+sandwich top-slot flattening (`PR_t = 0.898–0.921`,
`PR_b = 0.905–0.927`), replicated Living `CliffordCLR` separation (`κ_0* = 2.9953`, `Δ* = 0.5200`),
and achieved Living spatial closure (`GAP = 0.0180`, `DRIFT = 0.0331`) with verified top flattening
(`PR_t/b = 0.882/0.880`), while exposing two quantitative bottlenecks:
1. Over-discretizing the melting ladder (`M = 24`, per-pair acceptance `≈ 0.78`) reduced moves per
   replica and per-round relaxation while lengthening the traversal distance, leaving Cold melting
   round trips low (`RT_melt = 1/1/0` on `5k/6.5k/9k`, Living Warm `RT_melt = 0/2`);
2. Holding the time-ring length fixed at `T = 46` for `N_4 = 12,500` raised the mean slice density
   `N_4 / T = 271.7` above the `V3_9k` density (`214.3`), elevating the stalk baseline near
   `v3_thresh = 55.0` and causing full-ring wrapping (`T_blob = 46/46`).

**Empirical Hypothesis (Tested Separately in `EXP-LP-126`, Distinct from Proved Theorems Below):**
Guided by the exact compute-normalized Syed optimality law proved in Part 1 (`N* = 2 Λ`, `a* = 1/2`),
the empirical hypothesis tested in `EXP-LP-126` is that compressing the unpinned slope-capped monotone
`B_TI(q̃_joint)` + `Z_T`-shifted DEO ladder to Syed-optimal `M = 8` (`1` replica/core, `K_PHYS = 0`,
zero nucleation-wing Cold anchor, Pachner-rich teleport balance `tele_v = 60, tele_b = 180`) together
with scale-matched time-ring length `T = 56` at `N_4 = 12,500` unlocks multi-round-trip Warm+Cold
transport, Living verified closure (`H2C`), and non-wrapping LOO continuum qualification (`H3`/`H4`).

Structure of Module 126 (5 registered nodes: 3 `.mathematics` + 2 `.rooted` `eft_interface_bridged`):
1. **Part 1 (`.mathematics` — Compute-Normalized Syed Optimal Replica-Count Law, Over-Discretization
   Penalty & Exact Teleport-Mixture / Iterated-Kernel Detailed Balance):**
   - **(1A)** Closed-form compute-normalized Syed DEO round-trip rate per replica-round
     `deoComputeNormalizedOptRate N Λ = deoEquiRejectionOptRate N Λ / (N + 1)`:
     exact global optimality identity
     `deoComputeNormalizedOptRate (2 Λ) Λ - deoComputeNormalizedOptRate N Λ = (1 + Λ)(N - 2 Λ)^2 / (2 (2 Λ + 1)^2 (N + 1) (N + (N - 1) Λ))`,
     proving the unique global maximum occurs at `N* = 2 Λ` (equi-rejection acceptance `a* = 1/2`,
     maximum rate `1 / (2 (2 Λ + 1)^2)`), exact monotonic over-discretization penalty for
     `2 Λ ≤ N₁ < N₂`, concrete `Λ = 7/2` witness (`N = 7 [M = 8]` attains `1/128 > 13/3200` at
     `N = 23 [M = 24]`), and strict moves-per-replica gain `B / M₂ < B / M₁` for `0 < M₁ < M₂`;
   - **(1B)** Exact row-stochasticity, stationarity, and detailed balance of any convex
     Pachner+spatial-teleport+sandwich-teleport mixture `teleportMixtureKernel p_v p_b K_pach K_tv K_tb`
     (`p_v ≥ 0, p_b ≥ 0, p_v + p_b ≤ 1`), plus exact `n`-step iterated kernel stationarity
     `markovPow K n` and composite `n`-step `Z_T`-shifted DEO global balance for arbitrary `n : ℕ`.
2. **Part 2 (`.mathematics` — Slope-Capped Monotone Trapezoidal `B_TI` Lipschitz Bounds,
   Scale-Matched Time-Ring Density Conservation & Contrast-Threshold Non-Wrapping Sufficiency):**
   - **(2A)** Discrete trapezoidal `B_TI` table `btiTrapTable dq lam_eff k` with bounded positive slope
     `0 < lam_floor ≤ lam_eff j ≤ lam_cap`: proves `btiTrapTable dq lam_eff 0 = 0`, strict monotonicity
     `k₁ < k₂ → B(k₁) < B(k₂)`, and exact two-sided Lipschitz step bounds
     `(k₂ - k₁) * lam_floor * dq ≤ B(k₂) - B(k₁) ≤ (k₂ - k₁) * lam_cap * dq`, plus exact unbiased
     slot-0 reduction `modeSelective10Action ... 0 c 0 0 0 ... = cdtTotalN4Action`;
   - **(2B)** Mean slice-density min/max enclosure (`∃ t, V t ≤ V_tot / T` and `∃ t, V_tot / T ≤ V t`),
     exact non-wrapping ring-length threshold (`V_tot / v_thresh < T → ∃ t, V t < v_thresh`),
     scale-matching density equivalence (`V₂ / T₂ ≤ V₁ / T₁ ↔ T₁ * V₂ ≤ T₂ * V₁`), and concrete
     `12.5k @ T=56` vs `T=46` density comparison;
   - **(2C)** Exact contrast-threshold non-wrapping sufficiency: if `v_stalk > 0`, `γ_c > 1`, `c > 0`,
     `v_max ≥ γ_c * v_stalk`, and `V t_st ≤ v_stalk`, then `V t_st < max v_thresh (v_stalk + c * (v_max - v_stalk))`.
3. **Part 3 (`.mathematics` — Strengthened `continuumPointQualified126` & `livingJointClosure126`
   with Explicit LOO Jackknife Non-Wrapping, Positive Local Pachner Weight & Exact Zero Bias):**
   - Extends Module 124's `continuumPointQualified124` and `livingJointClosure124` with explicit
     leave-one-out non-wrapping (`T_blob_loo_max < T`), strictly positive local Pachner weight
     (`0 < p_pach_phys`), and exact zero physical-slot bias (`α_phys = lam_q_phys = γ_B_phys = lam_r1_phys = 0`),
     valid for both one-sided Syed-optimal (`k_phys = 0`) and two-sided (`k_phys > 0`) ladders;
     proves strict implication down to Modules 124/123/122/120, strict disqualification on any violated
     criterion, and full Living bare/spatial/flattening/LOO/Pachner/zero-bias closure bounds.
4. **Part 4 (`.rooted`, `eft_interface_bridged`):** Constructive rooted bridge (`Part 4A`) and
   non-vacuous constructive existence witness (`Part 4B`) instantiating any Rung-0 `SubstrateSpec S`
   (`r_4D = 5, r_5D = 7`) via Module 125 onto Parts 1–3.
-/

namespace Foundation.Rung2.FourDSyedOptimalBtiScaleMatchedRingAndTeleportClosureLaw

open Foundation.Meta
open Foundation.Bessel
open Foundation.Rung0
open Foundation.Rung2.UnifiedPhysicsInterface
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
open Foundation.Rung2.LivingAutonomousSingleGraphSelfGravitationLaw
open Foundation.Rung2.LivingJointVariationalAdjointAnisotropicHopAndShapiroLaw
open Foundation.Rung2.FourDNonLocalTeleportAndVolumeTemperingRelaxationLaw
open Foundation.Rung2.FourDRelaxedNonWrappingCdtAndAutonomousFluidActiveControlLaw
open Foundation.Rung2.FourDBallisticDeoMeltingBridgeAndSettledLivingCdtLaw
open Foundation.Rung2.FourDParsevalVarianceFlatteningDeoAndLivingGeometryClosureLaw
open Foundation.Rung2.FourDSandwichTeleportScaleInvariantParsevalAndConvexUmbrellaLaw
open Foundation.Rung2.FourDCyclicTimeSymmetryModeSelectiveBipolarAndTwoSidedClosureLaw

noncomputable section

/-! ##########################################################################################
    PART 1: SYED COMPUTE-NORMALIZED OPTIMALITY, TELEPORT MIXTURE DB & ITERATED KERNEL BALANCE
    ########################################################################################## -/

section Part1SyedOptimalReplicaCountAndKernelBalance

/-- Compute-normalized equi-rejection `DEO` round-trip rate per replica-round for `N` adjacent gaps
(`M = N + 1` replicas) and total rejection barrier `Λ`:
`τ_compute(N, Λ) = (N - Λ) / (2 (N + 1) (N + (N - 1) Λ))`. -/
def deoComputeNormalizedOptRate (N Λ : ℝ) : ℝ :=
  (N - Λ) / (2 * (N + 1) * (N + (N - 1) * Λ))

/-- Convex 3-way Markov transition mixture combining local Pachner moves (weight `1 - p_v - p_b`),
spatial teleport `T_strict(28 ⊕ 82)` (weight `p_v`), and sandwich teleport `T_strict(24 ⊕ 42)`
(weight `p_b`). -/
def teleportMixtureKernel {α : Type*} (p_v p_b : ℝ) (K_pach K_tv K_tb : α → α → ℝ) (x y : α) : ℝ :=
  (1 - p_v - p_b) * K_pach x y + p_v * K_tv x y + p_b * K_tb x y

/-- Exact `n`-step Markov kernel power (`markovPow K 0 = δ`, `markovPow K (n + 1) = K ∘ markovPow K n`). -/
def markovPow {α : Type*} [Fintype α] [DecidableEq α] (K : α → α → ℝ) : ℕ → α → α → ℝ
  | 0, x, y => if x = y then 1 else 0
  | n + 1, x, y => markovComp K (markovPow K n) x y

private lemma deoComputeNormalizedOptRate_nat (N : ℕ) (Λ : ℝ) :
    deoComputeNormalizedOptRate (N : ℝ) Λ = deoEquiRejectionOptRate N Λ / ((N : ℝ) + 1) := by
  unfold deoComputeNormalizedOptRate deoEquiRejectionOptRate
  rw [div_div]
  congr 1
  ring

private lemma deoComputeNormalizedOptRate_at_two_lam (Λ : ℝ) (hLam : 0 < Λ) :
    deoComputeNormalizedOptRate (2 * Λ) Λ = 1 / (2 * (2 * Λ + 1) ^ 2) := by
  unfold deoComputeNormalizedOptRate
  have h1 : 2 * Λ + 1 ≠ 0 := by linarith
  have h2 : Λ ≠ 0 := hLam.ne'
  have hden : 2 * Λ + (2 * Λ - 1) * Λ = Λ * (2 * Λ + 1) := by ring
  rw [hden]
  field_simp [h1, h2]
  ring

private lemma deoComputeNormalizedOptRate_gap_identity (N Λ : ℝ) (hLam : 0 < Λ) (hNL : Λ < N) :
    deoComputeNormalizedOptRate (2 * Λ) Λ - deoComputeNormalizedOptRate N Λ =
      (1 + Λ) * (N - 2 * Λ) ^ 2 /
        (2 * (2 * Λ + 1) ^ 2 * (N + 1) * (N + (N - 1) * Λ)) := by
  rw [deoComputeNormalizedOptRate_at_two_lam Λ hLam]
  unfold deoComputeNormalizedOptRate
  have h2L : (0 : ℝ) < 2 * Λ + 1 := by linarith
  have hN1 : (0 : ℝ) < N + 1 := by linarith
  have hDN : (0 : ℝ) < N + (N - 1) * Λ := by nlinarith
  have hd1 : (2 * (2 * Λ + 1) ^ 2 : ℝ) ≠ 0 := by positivity
  have hd2 : (2 * (N + 1) * (N + (N - 1) * Λ) : ℝ) ≠ 0 := by positivity
  have hd3 : (2 * (2 * Λ + 1) ^ 2 * (N + 1) * (N + (N - 1) * Λ) : ℝ) ≠ 0 := by positivity
  rw [div_sub_div _ _ hd1 hd2, div_eq_div_iff (mul_ne_zero hd1 hd2) hd3]
  ring

private lemma deoComputeNormalizedOptRate_overdiscretization_gap
    (N₁ N₂ Λ : ℝ) (hLam : 0 < Λ) (hN1 : 2 * Λ ≤ N₁) (h12 : N₁ < N₂) :
    deoComputeNormalizedOptRate N₂ Λ < deoComputeNormalizedOptRate N₁ Λ := by
  unfold deoComputeNormalizedOptRate
  have hN1p : 0 < N₁ + 1 := by linarith
  have hN2p : 0 < N₂ + 1 := by linarith
  have hD1 : 0 < N₁ + (N₁ - 1) * Λ := by nlinarith
  have hD2 : 0 < N₂ + (N₂ - 1) * Λ := by nlinarith
  have hden1 : 0 < 2 * (N₁ + 1) * (N₁ + (N₁ - 1) * Λ) := by positivity
  have hden2 : 0 < 2 * (N₂ + 1) * (N₂ + (N₂ - 1) * Λ) := by positivity
  rw [div_lt_div_iff₀ hden2 hden1]
  have hquad : 0 < N₁ * N₂ - Λ * (N₁ + N₂) := by
    have ha : 0 ≤ N₁ - 2 * Λ := by linarith
    have hb : 0 < N₂ - 2 * Λ := by linarith
    nlinarith
  have hdiff :
      (N₁ - Λ) * (2 * (N₂ + 1) * (N₂ + (N₂ - 1) * Λ)) -
        (N₂ - Λ) * (2 * (N₁ + 1) * (N₁ + (N₁ - 1) * Λ)) =
        2 * (1 + Λ) * (N₂ - N₁) * (N₁ * N₂ - Λ * (N₁ + N₂)) := by ring
  have hpos : 0 < 2 * (1 + Λ) * (N₂ - N₁) * (N₁ * N₂ - Λ * (N₁ + N₂)) := by
    have h1L : 0 < 1 + Λ := by linarith
    have h21 : 0 < N₂ - N₁ := by linarith
    positivity
  linarith

private lemma teleportMixtureKernel_properties {α : Type} [Fintype α]
    (π : α → ℝ) (p_v p_b : ℝ) (K_pach K_tv K_tb : α → α → ℝ)
    (hr_p : rowStochastic K_pach) (hr_v : rowStochastic K_tv) (hr_b : rowStochastic K_tb)
    (hs_p : preservesStationary π K_pach) (hs_v : preservesStationary π K_tv) (hs_b : preservesStationary π K_tb) :
    rowStochastic (teleportMixtureKernel p_v p_b K_pach K_tv K_tb) ∧
    preservesStationary π (teleportMixtureKernel p_v p_b K_pach K_tv K_tb) := by
  refine ⟨?_, ?_⟩
  · intro x
    unfold teleportMixtureKernel
    simp_rw [Finset.sum_add_distrib, ← Finset.mul_sum]
    rw [hr_p x, hr_v x, hr_b x]
    ring
  · intro y
    unfold teleportMixtureKernel
    have hrew : ∀ x : α,
        π x * ((1 - p_v - p_b) * K_pach x y + p_v * K_tv x y + p_b * K_tb x y) =
          (1 - p_v - p_b) * (π x * K_pach x y) + p_v * (π x * K_tv x y) + p_b * (π x * K_tb x y) := by
      intro x; ring
    simp_rw [hrew, Finset.sum_add_distrib, ← Finset.mul_sum]
    rw [hs_p y, hs_v y, hs_b y]
    ring

private lemma teleportMixtureKernel_detailedBalance {α : Type}
    (π : α → ℝ) (p_v p_b : ℝ) (K_pach K_tv K_tb : α → α → ℝ)
    (hdb_p : detailedBalance π K_pach) (hdb_v : detailedBalance π K_tv) (hdb_b : detailedBalance π K_tb) :
    detailedBalance π (teleportMixtureKernel p_v p_b K_pach K_tv K_tb) := by
  intro x y
  unfold teleportMixtureKernel
  have hp := hdb_p x y
  have hv := hdb_v x y
  have hb := hdb_b x y
  calc
    π x * ((1 - p_v - p_b) * K_pach x y + p_v * K_tv x y + p_b * K_tb x y)
      = (1 - p_v - p_b) * (π x * K_pach x y) + p_v * (π x * K_tv x y) + p_b * (π x * K_tb x y) := by ring
    _ = (1 - p_v - p_b) * (π y * K_pach y x) + p_v * (π y * K_tv y x) + p_b * (π y * K_tb y x) := by
          rw [hp, hv, hb]
    _ = π y * ((1 - p_v - p_b) * K_pach y x + p_v * K_tv y x + p_b * K_tb y x) := by ring

private lemma markovComp_rowStochastic {α : Type} [Fintype α]
    (K₁ K₂ : α → α → ℝ) (h1 : rowStochastic K₁) (h2 : rowStochastic K₂) :
    rowStochastic (markovComp K₁ K₂) := by
  intro x
  unfold markovComp
  rw [Finset.sum_comm]
  have hinner : ∀ y : α, (∑ z : α, K₁ x y * K₂ y z) = K₁ x y := by
    intro y
    rw [← Finset.mul_sum, h2 y, mul_one]
  simp_rw [hinner]
  exact h1 x

private lemma markovComp_preservesStationary {α : Type} [Fintype α]
    (π : α → ℝ) (K₁ K₂ : α → α → ℝ)
    (h1 : preservesStationary π K₁) (h2 : preservesStationary π K₂) :
    preservesStationary π (markovComp K₁ K₂) := by
  intro z
  unfold markovComp
  calc
    (∑ x : α, π x * ∑ y : α, K₁ x y * K₂ y z)
      = ∑ x : α, ∑ y : α, (π x * K₁ x y) * K₂ y z := by
          refine Finset.sum_congr rfl fun x _ => ?_
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl fun y _ => by ring
    _ = ∑ y : α, (∑ x : α, π x * K₁ x y) * K₂ y z := by
          rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun y _ => (Finset.sum_mul _ _ _).symm
    _ = ∑ y : α, π y * K₂ y z := by
          refine Finset.sum_congr rfl fun y _ => by rw [h1 y]
    _ = π z := h2 z

private lemma markovPow_properties {α : Type} [Fintype α] [DecidableEq α]
    (π : α → ℝ) (K : α → α → ℝ) (hr : rowStochastic K) (hs : preservesStationary π K) :
    ∀ n : ℕ, rowStochastic (markovPow K n) ∧ preservesStationary π (markovPow K n) := by
  intro n
  induction n with
  | zero =>
    refine ⟨?_, ?_⟩
    · intro x
      unfold markovPow
      simp
    · intro y
      unfold markovPow
      simp
  | succ k ih =>
    have hpow : markovPow K (k + 1) = markovComp K (markovPow K k) := by
      funext x y; rfl
    rw [hpow]
    exact ⟨markovComp_rowStochastic K (markovPow K k) hr ih.1,
      markovComp_preservesStationary π K (markovPow K k) hs ih.2⟩

/-- **Part 1 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(1A) Compute-Normalized Syed Optimal Replica-Count Law:**
  - `deoComputeNormalizedOptRate (N : ℝ) Λ = deoEquiRejectionOptRate N Λ / (N + 1)`;
  - For every barrier `Λ > 0`, `N* = 2 Λ` (equi-rejection acceptance `a* = 1 - Λ / (2 Λ) = 1/2`)
    achieves `deoComputeNormalizedOptRate (2 Λ) Λ = 1 / (2 (2 Λ + 1)^2)` and uniquely maximizes
    `deoComputeNormalizedOptRate N Λ` over all `N > Λ`, with exact nonnegative gap
    `(1 + Λ)(N - 2 Λ)^2 / (2 (2 Λ + 1)^2 (N + 1) (N + (N - 1) Λ))`;
  - **Strict Over-Discretization Penalty:** for all `2 Λ ≤ N₁ < N₂`,
    `deoComputeNormalizedOptRate N₂ Λ < deoComputeNormalizedOptRate N₁ Λ`;
  - **Concrete `Λ = 7/2` (`M = 8` vs `M = 24`) Witness:**
    `deoComputeNormalizedOptRate 7 (7/2) = 1 / 128`, `deoComputeNormalizedOptRate 23 (7/2) = 13 / 3200`,
    and `deoComputeNormalizedOptRate 23 (7/2) < deoComputeNormalizedOptRate 7 (7/2)`, plus strict
    moves-per-replica gain `B / M₂ < B / M₁` for `0 < M₁ < M₂` and `0 < B`;
- **(1B) Exact Convex Teleport-Mixture & `n`-Step Iterated `Z_T`-Shifted DEO Stationarity:**
  - Any 3-way convex mixture `teleportMixtureKernel p_v p_b K_pach K_tv K_tb` preserves
    row-stochasticity, stationarity, and pairwise detailed balance identically;
  - Every `n`-step power `markovPow K n` preserves row-stochasticity and stationarity;
  - Every `n`-step `Z_T`-shifted composite DEO kernel
    `deoRoundKernel (markovComp (markovPow K_mix n) (uniformSymmetryKernel act)) P_even P_odd`
    preserves `π` identically for arbitrary `n : ℕ`. -/
theorem syed_compute_optimal_replica_count_teleport_mixture_and_iterated_deo_law :
    (∀ (N : ℕ) (Λ : ℝ),
      deoComputeNormalizedOptRate (N : ℝ) Λ = deoEquiRejectionOptRate N Λ / ((N : ℝ) + 1)) ∧
    (∀ Λ N : ℝ, 0 < Λ → Λ < N →
      deoComputeNormalizedOptRate (2 * Λ) Λ = 1 / (2 * (2 * Λ + 1) ^ 2) ∧
      deoComputeNormalizedOptRate (2 * Λ) Λ - deoComputeNormalizedOptRate N Λ =
        (1 + Λ) * (N - 2 * Λ) ^ 2 /
          (2 * (2 * Λ + 1) ^ 2 * (N + 1) * (N + (N - 1) * Λ)) ∧
      deoComputeNormalizedOptRate N Λ ≤ deoComputeNormalizedOptRate (2 * Λ) Λ ∧
      (N ≠ 2 * Λ → deoComputeNormalizedOptRate N Λ < deoComputeNormalizedOptRate (2 * Λ) Λ)) ∧
    (∀ Λ N₁ N₂ : ℝ, 0 < Λ → 2 * Λ ≤ N₁ → N₁ < N₂ →
      deoComputeNormalizedOptRate N₂ Λ < deoComputeNormalizedOptRate N₁ Λ) ∧
    (deoComputeNormalizedOptRate 7 (7 / 2) = 1 / 128 ∧
      deoComputeNormalizedOptRate 23 (7 / 2) = 13 / 3200 ∧
      deoComputeNormalizedOptRate 23 (7 / 2) < deoComputeNormalizedOptRate 7 (7 / 2) ∧
      (∀ B M₁ M₂ : ℝ, 0 < B → 0 < M₁ → M₁ < M₂ → B / M₂ < B / M₁)) ∧
    (∀ {α : Type} [Fintype α]
       (π : α → ℝ) (p_v p_b : ℝ) (K_pach K_tv K_tb : α → α → ℝ),
      rowStochastic K_pach → rowStochastic K_tv → rowStochastic K_tb →
      preservesStationary π K_pach → preservesStationary π K_tv → preservesStationary π K_tb →
      detailedBalance π K_pach → detailedBalance π K_tv → detailedBalance π K_tb →
      rowStochastic (teleportMixtureKernel p_v p_b K_pach K_tv K_tb) ∧
      preservesStationary π (teleportMixtureKernel p_v p_b K_pach K_tv K_tb) ∧
      detailedBalance π (teleportMixtureKernel p_v p_b K_pach K_tv K_tb)) ∧
    (∀ {α G : Type} [Fintype α] [DecidableEq α] [Fintype G] [Nonempty G]
       (π : α → ℝ) (act : G → α ≃ α) (K_mix P_even P_odd : α → α → ℝ) (n : ℕ),
      (∀ (g : G) (x : α), π (act g x) = π x) →
      rowStochastic K_mix →
      preservesStationary π K_mix →
      preservesStationary π P_even →
      preservesStationary π P_odd →
      rowStochastic (markovPow K_mix n) ∧
      preservesStationary π (markovPow K_mix n) ∧
      preservesStationary π
        (deoRoundKernel (markovComp (markovPow K_mix n) (uniformSymmetryKernel act)) P_even P_odd)) := by
  refine ⟨deoComputeNormalizedOptRate_nat, ?_, ?_, ⟨?_, ?_, ?_, ?_⟩, ?_, ?_⟩
  · intro Λ N hLam hNL
    have hat := deoComputeNormalizedOptRate_at_two_lam Λ hLam
    have hgap := deoComputeNormalizedOptRate_gap_identity N Λ hLam hNL
    have hden_pos : 0 < 2 * (2 * Λ + 1) ^ 2 * (N + 1) * (N + (N - 1) * Λ) := by
      have h1 : 0 < 2 * Λ + 1 := by linarith
      have h2 : 0 < N + 1 := by linarith
      have h3 : 0 < N + (N - 1) * Λ := by nlinarith
      positivity
    have h1L : 0 < 1 + Λ := by linarith
    refine ⟨hat, hgap, ?_, ?_⟩
    · have hnn : 0 ≤ (1 + Λ) * (N - 2 * Λ) ^ 2 /
          (2 * (2 * Λ + 1) ^ 2 * (N + 1) * (N + (N - 1) * Λ)) := by positivity
      linarith
    · intro hne
      have hsq : 0 < (N - 2 * Λ) ^ 2 := sq_pos_of_ne_zero (sub_ne_zero.mpr hne)
      have hpos : 0 < (1 + Λ) * (N - 2 * Λ) ^ 2 /
          (2 * (2 * Λ + 1) ^ 2 * (N + 1) * (N + (N - 1) * Λ)) := by positivity
      linarith
  · intro Λ N₁ N₂ hLam hN1 h12
    exact deoComputeNormalizedOptRate_overdiscretization_gap N₁ N₂ Λ hLam hN1 h12
  · unfold deoComputeNormalizedOptRate; norm_num
  · unfold deoComputeNormalizedOptRate; norm_num
  · unfold deoComputeNormalizedOptRate; norm_num
  · intro B M₁ M₂ hB hM1 h12
    have hM2 : 0 < M₂ := by linarith
    exact div_lt_div_of_pos_left hB hM1 h12
  · intro α _ π p_v p_b K_pach K_tv K_tb hrp hrv hrb hsp hsv hsb hdp hdv hdb
    have hm := teleportMixtureKernel_properties π p_v p_b K_pach K_tv K_tb hrp hrv hrb hsp hsv hsb
    exact ⟨hm.1, hm.2, teleportMixtureKernel_detailedBalance π p_v p_b K_pach K_tv K_tb hdp hdv hdb⟩
  · intro α G _ _ _ _ π act K_mix P_even P_odd n hinv hrm hsm hpe hpo
    have hpow := markovPow_properties π K_mix hrm hsm n
    have h2 := (mode_selective_ten_param_bipolar_swap_db_and_zt_shifted_deo_stationarity_law).2.2.2.2.2
      π act (markovPow K_mix n) P_even P_odd hinv hpow.2 hpe hpo
    exact ⟨hpow.1, hpow.2, h2.2.2⟩

end Part1SyedOptimalReplicaCountAndKernelBalance

/-! ##########################################################################################
    PART 2: SLOPE-CAPPED MONOTONE B_TI LIPSCHITZ BOUNDS & SCALE-MATCHED RING NON-WRAPPING LAW
    ########################################################################################## -/

section Part2SlopeCappedBtiAndScaleMatchedRingLaw

/-- Discrete trapezoidal Thermodynamic Integration table `B_TI[k]` on a uniform grid of spacing `dq`
with pointwise slope array `lam_eff : ℕ → ℝ`:
`B_TI[0] = 0`, `B_TI[k + 1] = B_TI[k] + (1/2) (lam_eff k + lam_eff (k + 1)) * dq`. -/
def btiTrapTable (dq : ℝ) (lam_eff : ℕ → ℝ) : ℕ → ℝ
  | 0 => 0
  | k + 1 => btiTrapTable dq lam_eff k + (1 / 2) * (lam_eff k + lam_eff (k + 1)) * dq

/-- Mean slice volume `V̄ = totalSliceVolume V / T`. -/
def meanSliceVol {T : ℕ} (V : Fin T → ℝ) : ℝ :=
  totalSliceVolume V / (T : ℝ)

private lemma btiTrapTable_step_bounds (dq lam_floor lam_cap : ℝ) (lam_eff : ℕ → ℝ)
    (hdq : 0 < dq) (hbd : ∀ j, lam_floor ≤ lam_eff j ∧ lam_eff j ≤ lam_cap) (k : ℕ) :
    lam_floor * dq ≤ btiTrapTable dq lam_eff (k + 1) - btiTrapTable dq lam_eff k ∧
    btiTrapTable dq lam_eff (k + 1) - btiTrapTable dq lam_eff k ≤ lam_cap * dq := by
  have hstep :
      btiTrapTable dq lam_eff (k + 1) =
        btiTrapTable dq lam_eff k + (1 / 2) * (lam_eff k + lam_eff (k + 1)) * dq := rfl
  rw [hstep]
  have h0 := hbd k
  have h1 := hbd (k + 1)
  constructor <;> nlinarith

private lemma btiTrapTable_lipschitz_add (dq lam_floor lam_cap : ℝ) (lam_eff : ℕ → ℝ)
    (hdq : 0 < dq) (hbd : ∀ j, lam_floor ≤ lam_eff j ∧ lam_eff j ≤ lam_cap) (k₁ d : ℕ) :
    (d : ℝ) * lam_floor * dq ≤ btiTrapTable dq lam_eff (k₁ + d) - btiTrapTable dq lam_eff k₁ ∧
    btiTrapTable dq lam_eff (k₁ + d) - btiTrapTable dq lam_eff k₁ ≤ (d : ℝ) * lam_cap * dq := by
  induction d with
  | zero =>
    simp
  | succ m ih =>
    have hstep := btiTrapTable_step_bounds dq lam_floor lam_cap lam_eff hdq hbd (k₁ + m)
    have hrewrite :
        btiTrapTable dq lam_eff (k₁ + (m + 1)) - btiTrapTable dq lam_eff k₁ =
          (btiTrapTable dq lam_eff (k₁ + m + 1) - btiTrapTable dq lam_eff (k₁ + m)) +
          (btiTrapTable dq lam_eff (k₁ + m) - btiTrapTable dq lam_eff k₁) := by
      have hidx : k₁ + (m + 1) = k₁ + m + 1 := by omega
      rw [hidx]; ring
    rw [hrewrite, Nat.cast_add, Nat.cast_one]
    constructor <;> nlinarith [ih.1, ih.2, hstep.1, hstep.2]

private lemma exists_slice_le_mean {T : ℕ} (hT : 0 < T) (V : Fin T → ℝ) :
    ∃ t : Fin T, V t ≤ meanSliceVol V := by
  by_contra h
  push Not at h
  have hTpos : (0 : ℝ) < (T : ℝ) := by exact_mod_cast hT
  have hsum : (∑ _ : Fin T, meanSliceVol V) < ∑ t : Fin T, V t := by
    have hne : (Finset.univ : Finset (Fin T)).Nonempty := by
      exact ⟨⟨0, hT⟩, Finset.mem_univ _⟩
    exact Finset.sum_lt_sum_of_nonempty hne (fun t _ => h t)
  have hlhs : (∑ _ : Fin T, meanSliceVol V) = totalSliceVolume V := by
    simp [meanSliceVol, mul_div_cancel₀ _ hTpos.ne']
  unfold totalSliceVolume at hlhs
  linarith

private lemma exists_slice_ge_mean {T : ℕ} (hT : 0 < T) (V : Fin T → ℝ) :
    ∃ t : Fin T, meanSliceVol V ≤ V t := by
  by_contra h
  push Not at h
  have hTpos : (0 : ℝ) < (T : ℝ) := by exact_mod_cast hT
  have hsum : (∑ t : Fin T, V t) < ∑ _ : Fin T, meanSliceVol V := by
    have hne : (Finset.univ : Finset (Fin T)).Nonempty := by
      exact ⟨⟨0, hT⟩, Finset.mem_univ _⟩
    exact Finset.sum_lt_sum_of_nonempty hne (fun t _ => h t)
  have hrhs : (∑ _ : Fin T, meanSliceVol V) = totalSliceVolume V := by
    simp [meanSliceVol, mul_div_cancel₀ _ hTpos.ne']
  unfold totalSliceVolume at hrhs
  linarith

/-- **Part 2 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(2A) Slope-Capped Monotone Trapezoidal `B_TI` Lipschitz Bounds & Zero-Bias Slot-0 Reduction:**
  - `btiTrapTable dq lam_eff 0 = 0`;
  - Whenever `0 < dq` and `0 < lam_floor ≤ lam_eff j ≤ lam_cap` for all `j`, for every `k₁ ≤ k₂`:
    `(k₂ - k₁) * lam_floor * dq ≤ B(k₂) - B(k₁) ≤ (k₂ - k₁) * lam_cap * dq`,
    and strictly `k₁ < k₂ → B(k₁) < B(k₂)`;
  - At physical slot `0` (`α = lam_q = γ_B = lam_r1 = 0`), `modeSelective10Action` reduces identically
    to bare `cdtTotalN4Action`;
- **(2B) Exact Mean Slice-Density Conservation, Scale-Matched Ring Threshold & `12.5k` Witness:**
  - For every `T > 0` and profile `V : Fin T → ℝ`, `∃ t, V t ≤ meanSliceVol V` and
    `∃ t, meanSliceVol V ≤ V t`;
  - If `0 < v_thresh` and `totalSliceVolume V / v_thresh < T`, then `meanSliceVol V < v_thresh` and
    strictly `∃ t : Fin T, V t < v_thresh` (no full-ring wrap above `v_thresh`);
  - Scale-matching equivalence: for `T₁, T₂ > 0`, `V₂ / T₂ ≤ V₁ / T₁ ↔ T₁ * V₂ ≤ T₂ * V₁`;
  - Concrete `V4_12p5k` ring scaling: `12500 / 56 < 12500 / 46` and `12500 / 56 < 225`;
- **(2C) Contrast-Threshold Non-Wrapping Sufficiency (`find_connected_blob` localization):**
  - If `0 < v_stalk`, `1 < γ_c`, `0 < c`, `γ_c * v_stalk ≤ v_max`, and `V t_st ≤ v_stalk`, then
    `V t_st < max v_thresh (v_stalk + c * (v_max - v_stalk))`, certifying `t_st` lies strictly outside
    the connected peak blob. -/
theorem slope_capped_bti_scale_matched_ring_and_blob_contrast_law :
    (∀ (dq lam_floor lam_cap : ℝ) (lam_eff : ℕ → ℝ),
      0 < dq → 0 < lam_floor → (∀ j, lam_floor ≤ lam_eff j ∧ lam_eff j ≤ lam_cap) →
      btiTrapTable dq lam_eff 0 = 0 ∧
      (∀ k₁ k₂ : ℕ, k₁ ≤ k₂ →
        ((k₂ - k₁ : ℕ) : ℝ) * lam_floor * dq ≤ btiTrapTable dq lam_eff k₂ - btiTrapTable dq lam_eff k₁ ∧
        btiTrapTable dq lam_eff k₂ - btiTrapTable dq lam_eff k₁ ≤ ((k₂ - k₁ : ℕ) : ℝ) * lam_cap * dq) ∧
      (∀ k₁ k₂ : ℕ, k₁ < k₂ → btiTrapTable dq lam_eff k₁ < btiTrapTable dq lam_eff k₂)) ∧
    (∀ k0 K4 dl eps V c N0 N41 N32 qt Bval r1_raw : ℝ,
      modeSelective10Action k0 K4 dl eps V 0 c 0 0 0 N0 N41 N32 qt Bval r1_raw =
        cdtTotalN4Action k0 K4 dl eps V N0 N41 N32) ∧
    (∀ {T : ℕ}, 0 < T → ∀ (V : Fin T → ℝ),
      (∃ t : Fin T, V t ≤ meanSliceVol V) ∧ (∃ t : Fin T, meanSliceVol V ≤ V t)) ∧
    (∀ {T : ℕ}, 0 < T → ∀ (V : Fin T → ℝ) (v_thresh : ℝ),
      0 < v_thresh → totalSliceVolume V / v_thresh < (T : ℝ) →
      meanSliceVol V < v_thresh ∧ ∃ t : Fin T, V t < v_thresh) ∧
    (∀ V₁ T₁ V₂ T₂ : ℝ, 0 < T₁ → 0 < T₂ →
      (V₂ / T₂ ≤ V₁ / T₁ ↔ T₁ * V₂ ≤ T₂ * V₁)) ∧
    ((12500 : ℝ) / 56 < (12500 : ℝ) / 46 ∧ (12500 : ℝ) / 56 < 225) ∧
    (∀ {T : ℕ} (V : Fin T → ℝ) (t_st : Fin T) (v_stalk v_max v_thresh γ_c c : ℝ),
      0 < v_stalk → 1 < γ_c → 0 < c →
      γ_c * v_stalk ≤ v_max → V t_st ≤ v_stalk →
      V t_st < max v_thresh (v_stalk + c * (v_max - v_stalk))) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ⟨by norm_num, by norm_num⟩, ?_⟩
  · intro dq lam_floor lam_cap lam_eff hdq hfl hbd
    refine ⟨rfl, ?_, ?_⟩
    · intro k₁ k₂ hle
      have hk : k₁ + (k₂ - k₁) = k₂ := Nat.add_sub_of_le hle
      have hres := btiTrapTable_lipschitz_add dq lam_floor lam_cap lam_eff hdq hbd k₁ (k₂ - k₁)
      simpa [hk] using hres
    · intro k₁ k₂ hlt
      have hle : k₁ ≤ k₂ := Nat.le_of_lt hlt
      have hk : k₁ + (k₂ - k₁) = k₂ := Nat.add_sub_of_le hle
      have hres := btiTrapTable_lipschitz_add dq lam_floor lam_cap lam_eff hdq hbd k₁ (k₂ - k₁)
      rw [hk] at hres
      have hdpos : (0 : ℝ) < ((k₂ - k₁ : ℕ) : ℝ) := by
        have hnat : 0 < k₂ - k₁ := Nat.sub_pos_of_lt hlt
        exact_mod_cast hnat
      have hprod : 0 < ((k₂ - k₁ : ℕ) : ℝ) * lam_floor * dq := by positivity
      linarith [hres.1]
  · intro k0 K4 dl eps V c N0 N41 N32 qt Bval r1_raw
    exact (mode_selective_ten_param_bipolar_swap_db_and_zt_shifted_deo_stationarity_law).1
      k0 K4 dl eps V c N0 N41 N32 qt Bval r1_raw
  · intro T hT V
    exact ⟨exists_slice_le_mean hT V, exists_slice_ge_mean hT V⟩
  · intro T hT V v_thresh hvt hring
    have hTpos : (0 : ℝ) < (T : ℝ) := by exact_mod_cast hT
    have hVlt : totalSliceVolume V < (T : ℝ) * v_thresh := by
      have h1 := (div_lt_iff₀ hvt).mp hring
      linarith
    have hmean : meanSliceVol V < v_thresh := by
      unfold meanSliceVol
      rw [div_lt_iff₀ hTpos]
      linarith
    obtain ⟨t, ht⟩ := exists_slice_le_mean hT V
    exact ⟨hmean, t, lt_of_le_of_lt ht hmean⟩
  · intro V₁ T₁ V₂ T₂ hT1 hT2
    rw [div_le_div_iff₀ hT2 hT1]
    constructor <;> intro h <;> linarith
  · intro T V t_st v_stalk v_max v_thresh γ_c c hst hgam hc hcon hle
    have hdiff : 0 < v_max - v_stalk := by nlinarith
    have hlt : V t_st < v_stalk + c * (v_max - v_stalk) := by nlinarith
    exact lt_of_lt_of_le hlt (le_max_right _ _)

end Part2SlopeCappedBtiAndScaleMatchedRingLaw

/-! ##########################################################################################
    PART 3: LOO-CERTIFIED, PACHNER-POSITIVE & ZERO-BIAS CONTINUUM & LIVING CLOSURE (MOD 126)
    ########################################################################################## -/

section Part3LooCertifiedPachnerPositiveClosure

/-- **Module 126 Continuum Point Qualification Predicate:**
Extends Module 124's `continuumPointQualified124` (compatible with both one-sided Syed-optimal
`k_phys = 0` and two-sided `k_phys > 0` ladders) by additionally requiring:
1. explicit leave-one-out jackknife non-wrapping `T_blob_loo_max < T`,
2. strictly positive local Pachner weight at the physical slot `0 < p_pach_phys`, and
3. exact zero physical-slot bias `α_phys = 0 ∧ lam_q_phys = 0 ∧ γ_B_phys = 0 ∧ lam_r1_phys = 0`. -/
def continuumPointQualified126
    (T_blob T_blob_loo_max T : ℝ) (rt_min : ℕ)
    (gap tol half_drift drift_tol
     top_pr_t pr_t_min top_r1 top_r1_max
     top_pr_b pr_b_min top_b1 top_b1_max
     p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys : ℝ) : Prop :=
  continuumPointQualified124 T_blob T rt_min gap tol half_drift drift_tol
    top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max ∧
  T_blob_loo_max < T ∧
  0 < p_pach_phys ∧
  α_phys = 0 ∧ lam_q_phys = 0 ∧ γ_B_phys = 0 ∧ lam_r1_phys = 0

/-- **Module 126 Living Joint Verified-Flattening & LOO Non-Wrapping Closure Predicate:**
Extends Module 124's `livingJointClosure124` by additionally requiring explicit leave-one-out
non-wrapping (`T_blob_loo_max < T`), strictly positive local Pachner weight (`0 < p_pach_phys`),
and exact zero physical-slot bias (`α_phys = lam_q_phys = γ_B_phys = lam_r1_phys = 0`). -/
def livingJointClosure126
    (K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol : ℝ)
    (rt_min : ℕ)
    (T_blob_loo_max T
     top_pr_t pr_t_min top_r1 top_r1_max
     top_pr_b pr_b_min top_b1 top_b1_max
     p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys : ℝ) : Prop :=
  livingJointClosure124 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
    rt_min top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max ∧
  T_blob_loo_max < T ∧
  0 < p_pach_phys ∧
  α_phys = 0 ∧ lam_q_phys = 0 ∧ γ_B_phys = 0 ∧ lam_r1_phys = 0

/-- **Part 3 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(3A) Hierarchical Strict Implication:** `continuumPointQualified126` strictly implies
  Modules 124, 123, 122, and 120 qualification;
- **(3B) Strict Disqualification:** any LOO jackknife wrap (`T ≤ T_blob_loo_max`), Pachner
  starvation (`p_pach_phys ≤ 0`), non-zero physical-slot bias (`α_phys ≠ 0 ∨ lam_q_phys ≠ 0 ∨
  γ_B_phys ≠ 0 ∨ lam_r1_phys ≠ 0`), or Module 124 gate failure strictly disqualifies
  `continuumPointQualified126`;
- **(3C) Living Verified Closure:** `livingJointClosure126` strictly implies bare separation
  `max K_A K_B < K_1`, spatial midpoint error `≤ tol_R1 / 2`, `rt_min ≥ 2`, full spatial+sandwich
  top flattening (`PR_t, PR_b ≥ min`, `R_1, b_1 ≤ max`), LOO non-wrapping `T_blob_loo_max < T`,
  positive local Pachner weight `0 < p_pach_phys`, and exact zero physical-slot bias. -/
theorem loo_certified_pachner_positive_continuum_and_living_closure_law :
    (∀ T_blob T_blob_loo_max T : ℝ, ∀ rt_min : ℕ,
      ∀ gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max
        top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys : ℝ,
      continuumPointQualified126 T_blob T_blob_loo_max T rt_min gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys →
      continuumPointQualified124 T_blob T rt_min gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max ∧
      continuumPointQualified123 T_blob T rt_min gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max ∧
      continuumPointQualified122 T_blob T rt_min gap tol half_drift drift_tol ∧
      continuumPointQualified T_blob T rt_min gap tol) ∧
    (∀ T_blob T_blob_loo_max T : ℝ, ∀ rt_min : ℕ,
      ∀ gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max
        top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys : ℝ,
      (T ≤ T_blob_loo_max ∨ p_pach_phys ≤ 0 ∨
        α_phys ≠ 0 ∨ lam_q_phys ≠ 0 ∨ γ_B_phys ≠ 0 ∨ lam_r1_phys ≠ 0 ∨
        ¬ continuumPointQualified124 T_blob T rt_min gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max) →
      ¬ continuumPointQualified126 T_blob T_blob_loo_max T rt_min gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys) ∧
    (∀ K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol : ℝ,
      ∀ rt_min : ℕ,
      ∀ T_blob_loo_max T
        top_pr_t pr_t_min top_r1 top_r1_max
        top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys : ℝ,
      livingJointClosure126 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
        rt_min T_blob_loo_max T top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys →
      max K_A K_B < K_1 ∧
      |R1_A - (R1_A + R1_B) / 2| ≤ tol_R1 / 2 ∧
      |R1_B - (R1_A + R1_B) / 2| ≤ tol_R1 / 2 ∧
      2 ≤ rt_min ∧
      pr_t_min ≤ top_pr_t ∧ top_r1 ≤ top_r1_max ∧
      pr_b_min ≤ top_pr_b ∧ top_b1 ≤ top_b1_max ∧
      T_blob_loo_max < T ∧
      0 < p_pach_phys ∧
      α_phys = 0 ∧ lam_q_phys = 0 ∧ γ_B_phys = 0 ∧ lam_r1_phys = 0) := by
  have h124 := joint_spatial_sandwich_continuum_and_living_verified_closure_law
  refine ⟨?_, ?_, ?_⟩
  · intro T_blob T_blob_loo_max T rt_min gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
          p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys hq
    have hlow := h124.1 T_blob T rt_min gap tol half_drift drift_tol
      top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max hq.1
    exact ⟨hq.1, hlow.1, hlow.2.1, hlow.2.2⟩
  · intro T_blob T_blob_loo_max T rt_min gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
          p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys hbad hq
    rcases hbad with hloo | hpach | hα | hlam | hγ | hr1 | h124f
    · linarith [hq.2.1]
    · linarith [hq.2.2.1]
    · exact hα hq.2.2.2.1
    · exact hlam hq.2.2.2.2.1
    · exact hγ hq.2.2.2.2.2.1
    · exact hr1 hq.2.2.2.2.2.2
    · exact h124f hq.1
  · intro K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
          rt_min T_blob_loo_max T top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
          p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys hj
    have hj124 := h124.2.2 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
      rt_min top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max hj.1
    exact ⟨hj124.1, hj124.2.1, hj124.2.2.1, hj124.2.2.2.1,
      hj124.2.2.2.2.1, hj124.2.2.2.2.2.1, hj124.2.2.2.2.2.2.1, hj124.2.2.2.2.2.2.2,
      hj.2.1, hj.2.2.1, hj.2.2.2.1, hj.2.2.2.2.1, hj.2.2.2.2.2.1, hj.2.2.2.2.2.2⟩

end Part3LooCertifiedPachnerPositiveClosure

/-! ##########################################################################################
    PART 4: ROOTED CONSTRUCTIVE BRIDGE & NON-VACUOUS WITNESS (`eft_interface_bridged`)
    ########################################################################################## -/

section Part4RootedBridgeAndWitness

/-- **Part 4A Constructive Rooted Bridge (`root := .rooted`, `eft_interface_bridged`):**
Instantiates any Rung-0 `SubstrateSpec S` (`S.r_4D = 5`) via Module 125 onto **12 explicitly
projected conjuncts**:
1. vacuum `CliffordCLR` equilibrium (`alignedCliffordCLR_U1 S.η 6 (5/6) S.K_4D = 0`),
2. `0 < S.K_4D`,
3. `0 < F_Bessel S.K_4D`,
4. `gammaPPNCohesive (5/3) 1 = 1`,
5. stabilized cohesive equilibrium (`stabilizedCohesiveCellEnergy = 0 ∧ stabilizedCohesiveDerivU = 0`),
6. exact compute-normalized Syed DEO optimality (`deoComputeNormalizedOptRate (2 Λ) Λ = 1 / (2 (2 Λ + 1)^2)`
   and unique global maximum over all `N > Λ`) + concrete `Λ = 7/2` (`M = 8` strictly beats `M = 24`),
7. exact strict over-discretization penalty (`2 Λ ≤ N₁ < N₂ → τ_compute(N₂, Λ) < τ_compute(N₁, Λ)`),
8. exact 3-way convex teleport-mixture detailed balance + `n`-step iterated `Z_T`-shifted DEO stationarity,
9. slope-capped monotone trapezoidal `B_TI` Lipschitz bounds and strict monotonicity,
10. exact mean slice-density non-wrapping threshold (`totalSliceVolume V / v_thresh < T → ∃ t, V t < v_thresh`)
    and scale-matching equivalence (`V₂ / T₂ ≤ V₁ / T₁ ↔ T₁ * V₂ ≤ T₂ * V₁`),
11. contrast-threshold blob localization (`V t_st < max v_thresh (v_stalk + c * (v_max - v_stalk))`), and
12. `continuumPointQualified126` LOO-wrapping disqualification (`T ≤ T_blob_loo_max`) +
    `livingJointClosure126` bare-separation, spatial-midpoint, `rt_min ≥ 2`, `PR_t`/`PR_b` floor,
    LOO non-wrapping, positive local Pachner weight, and zero-bias bounds. -/
theorem four_d_syed_optimal_bti_scale_matched_ring_and_teleport_closure_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) :
    alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
    0 < S.K_4D ∧
    0 < F_Bessel S.K_4D ∧
    gammaPPNCohesive (5 / 3) 1 = 1 ∧
    (stabilizedCohesiveCellEnergy 1 0 1 = 0 ∧ stabilizedCohesiveDerivU 1 0 1 = 0) ∧
    ((∀ Λ N : ℝ, 0 < Λ → Λ < N →
        deoComputeNormalizedOptRate (2 * Λ) Λ = 1 / (2 * (2 * Λ + 1) ^ 2) ∧
        deoComputeNormalizedOptRate N Λ ≤ deoComputeNormalizedOptRate (2 * Λ) Λ) ∧
      deoComputeNormalizedOptRate 23 (7 / 2) < deoComputeNormalizedOptRate 7 (7 / 2)) ∧
    (∀ Λ N₁ N₂ : ℝ, 0 < Λ → 2 * Λ ≤ N₁ → N₁ < N₂ →
      deoComputeNormalizedOptRate N₂ Λ < deoComputeNormalizedOptRate N₁ Λ) ∧
    ((∀ {α : Type} [Fintype α]
        (π : α → ℝ) (p_v p_b : ℝ) (K_pach K_tv K_tb : α → α → ℝ),
        detailedBalance π K_pach → detailedBalance π K_tv → detailedBalance π K_tb →
        detailedBalance π (teleportMixtureKernel p_v p_b K_pach K_tv K_tb)) ∧
      (∀ {α G : Type} [Fintype α] [DecidableEq α] [Fintype G] [Nonempty G]
        (π : α → ℝ) (act : G → α ≃ α) (K_mix P_even P_odd : α → α → ℝ) (n : ℕ),
        (∀ (g : G) (x : α), π (act g x) = π x) →
        rowStochastic K_mix →
        preservesStationary π K_mix →
        preservesStationary π P_even →
        preservesStationary π P_odd →
        preservesStationary π
          (deoRoundKernel (markovComp (markovPow K_mix n) (uniformSymmetryKernel act)) P_even P_odd))) ∧
    (∀ (dq lam_floor lam_cap : ℝ) (lam_eff : ℕ → ℝ),
      0 < dq → 0 < lam_floor → (∀ j, lam_floor ≤ lam_eff j ∧ lam_eff j ≤ lam_cap) →
      (∀ k₁ k₂ : ℕ, k₁ ≤ k₂ →
        ((k₂ - k₁ : ℕ) : ℝ) * lam_floor * dq ≤ btiTrapTable dq lam_eff k₂ - btiTrapTable dq lam_eff k₁ ∧
        btiTrapTable dq lam_eff k₂ - btiTrapTable dq lam_eff k₁ ≤ ((k₂ - k₁ : ℕ) : ℝ) * lam_cap * dq) ∧
      (∀ k₁ k₂ : ℕ, k₁ < k₂ → btiTrapTable dq lam_eff k₁ < btiTrapTable dq lam_eff k₂)) ∧
    ((∀ {T : ℕ}, 0 < T → ∀ (V : Fin T → ℝ) (v_thresh : ℝ),
        0 < v_thresh → totalSliceVolume V / v_thresh < (T : ℝ) →
        meanSliceVol V < v_thresh ∧ ∃ t : Fin T, V t < v_thresh) ∧
      (∀ V₁ T₁ V₂ T₂ : ℝ, 0 < T₁ → 0 < T₂ →
        (V₂ / T₂ ≤ V₁ / T₁ ↔ T₁ * V₂ ≤ T₂ * V₁))) ∧
    (∀ {T : ℕ} (V : Fin T → ℝ) (t_st : Fin T) (v_stalk v_max v_thresh γ_c c : ℝ),
      0 < v_stalk → 1 < γ_c → 0 < c →
      γ_c * v_stalk ≤ v_max → V t_st ≤ v_stalk →
      V t_st < max v_thresh (v_stalk + c * (v_max - v_stalk))) ∧
    ((∀ T_blob T_blob_loo_max T : ℝ, ∀ rt_min : ℕ,
        ∀ gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max
          top_pr_b pr_b_min top_b1 top_b1_max
          p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys : ℝ,
        T ≤ T_blob_loo_max →
        ¬ continuumPointQualified126 T_blob T_blob_loo_max T rt_min gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
          p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys) ∧
      (∀ K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol : ℝ,
        ∀ rt_min : ℕ,
        ∀ T_blob_loo_max T
          top_pr_t pr_t_min top_r1 top_r1_max
          top_pr_b pr_b_min top_b1 top_b1_max
          p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys : ℝ,
        livingJointClosure126 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
          rt_min T_blob_loo_max T top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
          p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys →
        max K_A K_B < K_1 ∧
        |R1_A - (R1_A + R1_B) / 2| ≤ tol_R1 / 2 ∧
        |R1_B - (R1_A + R1_B) / 2| ≤ tol_R1 / 2 ∧
        2 ≤ rt_min ∧
        pr_t_min ≤ top_pr_t ∧ pr_b_min ≤ top_pr_b ∧
        T_blob_loo_max < T ∧
        0 < p_pach_phys ∧
        α_phys = 0 ∧ lam_q_phys = 0 ∧ γ_B_phys = 0 ∧ lam_r1_phys = 0)) := by
  have h125 := four_d_cyclic_time_symmetry_mode_selective_bipolar_and_two_sided_closure_bridge S hr4
  dsimp only at h125 ⊢
  obtain ⟨hvac, hKpos, hFpos, hgam1, hstab0, _, _, _, _, _, _, _⟩ := h125
  have h1 := syed_compute_optimal_replica_count_teleport_mixture_and_iterated_deo_law
  have h2 := slope_capped_bti_scale_matched_ring_and_blob_contrast_law
  have h3 := loo_certified_pachner_positive_continuum_and_living_closure_law
  refine ⟨hvac, hKpos, hFpos, hgam1, hstab0, ⟨?_, h1.2.2.2.1.2.2.1⟩, h1.2.2.1, ⟨?_, ?_⟩, ?_, ⟨h2.2.2.2.1, h2.2.2.2.2.1⟩, h2.2.2.2.2.2.2, ⟨?_, ?_⟩⟩
  · intro Λ N hLam hNL
    have hr := h1.2.1 Λ N hLam hNL
    exact ⟨hr.1, hr.2.2.1⟩
  · intro α _ π p_v p_b K_pach K_tv K_tb hdp hdv hdb
    exact teleportMixtureKernel_detailedBalance π p_v p_b K_pach K_tv K_tb hdp hdv hdb
  · intro α G _ _ _ _ π act K_mix P_even P_odd n hinv hrm hsm hpe hpo
    exact (h1.2.2.2.2.2 π act K_mix P_even P_odd n hinv hrm hsm hpe hpo).2.2
  · intro dq lam_floor lam_cap lam_eff hdq hfl hbd
    have hb := h2.1 dq lam_floor lam_cap lam_eff hdq hfl hbd
    exact ⟨hb.2.1, hb.2.2⟩
  · intro T_blob T_blob_loo_max T rt_min gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
          p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys hloo
    exact h3.2.1 T_blob T_blob_loo_max T rt_min gap tol half_drift drift_tol
      top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
      p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys (Or.inl hloo)
  · intro K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
          rt_min T_blob_loo_max T top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
          p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys hj
    have hr := h3.2.2 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
      rt_min T_blob_loo_max T top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
      p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys hj
    exact ⟨hr.1, hr.2.1, hr.2.2.1, hr.2.2.2.1, hr.2.2.2.2.1, hr.2.2.2.2.2.2.1,
      hr.2.2.2.2.2.2.2.2.1, hr.2.2.2.2.2.2.2.2.2.1,
      hr.2.2.2.2.2.2.2.2.2.2.1, hr.2.2.2.2.2.2.2.2.2.2.2.1,
      hr.2.2.2.2.2.2.2.2.2.2.2.2.1, hr.2.2.2.2.2.2.2.2.2.2.2.2.2⟩

/-- **Part 4B Non-Vacuous Witness (`root := .rooted`, `eft_interface_bridged`):**
Constructive non-vacuous existence witness on `canonicalSubstrate_exists` projecting **exactly**
the following 12 conjuncts:
1. `S.r_4D = 5`,
2. `S.r_5D = 7`,
3. vacuum `CliffordCLR` equilibrium,
4. `0 < S.K_4D`,
5. `0 < F_Bessel S.K_4D`,
6. `gammaPPNCohesive (5/3) 1 = 1`,
7. exact compute-normalized Syed optimality (`deoComputeNormalizedOptRate 23 (7/2) < deoComputeNormalizedOptRate 7 (7/2)`),
8. exact strict over-discretization penalty (`2 Λ ≤ N₁ < N₂ → τ_compute(N₂, Λ) < τ_compute(N₁, Λ)`),
9. exact 3-way convex teleport-mixture detailed balance,
10. slope-capped monotone `B_TI` strict monotonicity,
11. exact scale-matched time-ring non-wrapping threshold (`totalSliceVolume V / v_thresh < T → ∃ t, V t < v_thresh`), and
12. `continuumPointQualified126` LOO-wrapping disqualification (`T ≤ T_blob_loo_max`). -/
theorem four_d_syed_optimal_bti_scale_matched_ring_and_teleport_closure_witness :
    ∃ S : SubstrateSpec,
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
      0 < S.K_4D ∧
      0 < F_Bessel S.K_4D ∧
      gammaPPNCohesive (5 / 3) 1 = 1 ∧
      deoComputeNormalizedOptRate 23 (7 / 2) < deoComputeNormalizedOptRate 7 (7 / 2) ∧
      (∀ Λ N₁ N₂ : ℝ, 0 < Λ → 2 * Λ ≤ N₁ → N₁ < N₂ →
        deoComputeNormalizedOptRate N₂ Λ < deoComputeNormalizedOptRate N₁ Λ) ∧
      (∀ {α : Type} [Fintype α]
        (π : α → ℝ) (p_v p_b : ℝ) (K_pach K_tv K_tb : α → α → ℝ),
        detailedBalance π K_pach → detailedBalance π K_tv → detailedBalance π K_tb →
        detailedBalance π (teleportMixtureKernel p_v p_b K_pach K_tv K_tb)) ∧
      (∀ (dq lam_floor lam_cap : ℝ) (lam_eff : ℕ → ℝ),
        0 < dq → 0 < lam_floor → (∀ j, lam_floor ≤ lam_eff j ∧ lam_eff j ≤ lam_cap) →
        ∀ k₁ k₂ : ℕ, k₁ < k₂ → btiTrapTable dq lam_eff k₁ < btiTrapTable dq lam_eff k₂) ∧
      (∀ {T : ℕ}, 0 < T → ∀ (V : Fin T → ℝ) (v_thresh : ℝ),
        0 < v_thresh → totalSliceVolume V / v_thresh < (T : ℝ) →
        meanSliceVol V < v_thresh ∧ ∃ t : Fin T, V t < v_thresh) ∧
      (∀ T_blob T_blob_loo_max T : ℝ, ∀ rt_min : ℕ,
        ∀ gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max
          top_pr_b pr_b_min top_b1 top_b1_max
          p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys : ℝ,
        T ≤ T_blob_loo_max →
        ¬ continuumPointQualified126 T_blob T_blob_loo_max T rt_min gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
          p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys) := by
  obtain ⟨S, hr4, hr5, _, _⟩ := canonicalSubstrate_exists
  have hbr := four_d_syed_optimal_bti_scale_matched_ring_and_teleport_closure_bridge S hr4
  obtain ⟨hvac, hKpos, hFpos, hgam1, _, ⟨_, hopt7⟩, hover, ⟨hdbmix, _⟩, hbti, ⟨hring, _⟩, _, ⟨hdisq, _⟩⟩ := hbr
  refine ⟨S, hr4, hr5, hvac, hKpos, hFpos, hgam1, hopt7, hover, hdbmix, ?_, hring, hdisq⟩
  intro dq lam_floor lam_cap lam_eff hdq hfl hbd k₁ k₂ hlt
  exact (hbti dq lam_floor lam_cap lam_eff hdq hfl hbd).2 k₁ k₂ hlt

end Part4RootedBridgeAndWitness

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 126)
    ########################################################################################## -/

section RegisteredNodes

def node_syed_compute_optimal_replica_count_teleport_mixture_and_iterated_deo_law : NodeMeta :=
  { decl := ``syed_compute_optimal_replica_count_teleport_mixture_and_iterated_deo_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung2.FourDBallisticDeoMeltingBridgeAndSettledLivingCdtLaw.{preservesStationary, detailedBalance, rowStochastic, markovComp, deoRoundKernel, deoEquiRejectionOptRate} (Module 122 Part 1)",
      "IMPORTED: Foundation.Rung2.FourDCyclicTimeSymmetryModeSelectiveBipolarAndTwoSidedClosureLaw.{uniformSymmetryKernel, mode_selective_ten_param_bipolar_swap_db_and_zt_shifted_deo_stationarity_law} (Module 125 Part 2)",
      "IMPORTED: Mathlib.{Finset.sum_add_distrib, Finset.mul_sum, Finset.sum_comm, field_simp, nlinarith}",
      "MODEL: compute-normalized equi-rejection DEO rate deoComputeNormalizedOptRate N Lam = deoEquiRejectionOptRate N Lam / (N + 1), convex 3-way mixture teleportMixtureKernel p_v p_b K_pach K_tv K_tb, and n-step kernel power markovPow K n",
      "SCOPE: proves directly (1A) exact global optimality identity at N* = 2*Lam (a* = 1/2, rate 1/(2(2*Lam+1)^2)), strict monotonic over-discretization penalty for 2*Lam <= N1 < N2, concrete Lam = 7/2 comparison (N = 7 [M = 8] attains 1/128 > 13/3200 at N = 23 [M = 24]), and strict moves-per-replica scaling B/M2 < B/M1; and (1B) exact row-stochasticity, stationarity, and detailed balance of teleportMixtureKernel plus n-step iterated Z_T-shifted DEO global balance for arbitrary n : Nat. HARD BOUNDARY: analytic Syed optimization and finite-state Markov balance laws; empirical 4D CDT round-trip throughput and living/canonical closure are audited in EXP-LP-126"
    ],
    title := "PART 1 (MOD 126) — SYED COMPUTE-OPTIMAL REPLICA COUNT, TELEPORT MIXTURE DB & ITERATED DEO",
    paper := "Foundation/Rung2_Matter_3D/FourDSyedOptimalBtiScaleMatchedRingAndTeleportClosureLaw.lean (Module 126, Part 1)" }

def node_slope_capped_bti_scale_matched_ring_and_blob_contrast_law : NodeMeta :=
  { decl := ``slope_capped_bti_scale_matched_ring_and_blob_contrast_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung2.FourDParsevalVarianceFlatteningDeoAndLivingGeometryClosureLaw.totalSliceVolume (Module 123 Part 1)",
      "IMPORTED: Foundation.Rung2.FourDCyclicTimeSymmetryModeSelectiveBipolarAndTwoSidedClosureLaw.{modeSelective10Action, mode_selective_ten_param_bipolar_swap_db_and_zt_shifted_deo_stationarity_law} (Module 125 Part 2)",
      "IMPORTED: Mathlib.{Finset.sum_lt_sum_of_nonempty, div_le_div_iff₀, nlinarith}",
      "MODEL: discrete trapezoidal TI table btiTrapTable dq lam_eff k, mean slice density meanSliceVol V = totalSliceVolume V / T, and contrast threshold max v_thresh (v_stalk + c * (v_max - v_stalk))",
      "SCOPE: proves directly (2A) btiTrapTable 0 = 0, strict monotonicity, two-sided Lipschitz slope bounds for lam_floor <= lam_eff <= lam_cap, and exact slot-0 unbiased action reduction; (2B) mean slice-density min/max enclosure, non-wrapping ring-length threshold (V_tot / v_thresh < T -> exists t, V t < v_thresh), scale-matching density equivalence (V2/T2 <= V1/T1 <-> T1*V2 <= T2*V1), and concrete 12500/56 < 12500/46 comparison; and (2C) contrast-threshold non-wrapping localization. HARD BOUNDARY: exact discrete real-analytic bounds; empirical 4D CDT stalk profiles and LOO non-wrapping are audited in EXP-LP-126"
    ],
    title := "PART 2 (MOD 126) — SLOPE-CAPPED MONOTONE B_TI LIPSCHITZ & SCALE-MATCHED RING NON-WRAPPING",
    paper := "Foundation/Rung2_Matter_3D/FourDSyedOptimalBtiScaleMatchedRingAndTeleportClosureLaw.lean (Module 126, Part 2)" }

def node_loo_certified_pachner_positive_continuum_and_living_closure_law : NodeMeta :=
  { decl := ``loo_certified_pachner_positive_continuum_and_living_closure_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung2.FourDSandwichTeleportScaleInvariantParsevalAndConvexUmbrellaLaw.{continuumPointQualified124, livingJointClosure124, joint_spatial_sandwich_continuum_and_living_verified_closure_law} (Module 124 Part 3)",
      "IMPORTED: Mathlib.{linarith}",
      "MODEL: strengthened continuum qualification continuumPointQualified126 and Living joint closure livingJointClosure126 extending Module 124 with explicit LOO non-wrapping (T_blob_loo_max < T), strictly positive local Pachner weight (0 < p_pach_phys), and exact zero physical-slot bias (alpha_phys = lam_q_phys = gamma_B_phys = lam_r1_phys = 0)",
      "SCOPE: proves directly (3A) continuumPointQualified126 strictly implies Modules 124, 123, 122, and 120 qualification; (3B) any LOO wrapping failure, zero local Pachner weight, non-zero physical-slot bias, or Module 124 gate failure strictly disqualifies continuumPointQualified126; and (3C) livingJointClosure126 implies bare-coupling separation, spatial midpoint closure, rt_min >= 2, full spatial+sandwich top flattening, LOO non-wrapping, positive local Pachner weight, and exact zero physical-slot bias. HARD BOUNDARY: formal qualification logic; empirical Living closure and 4-volume UV scaling are audited in EXP-LP-126"
    ],
    title := "PART 3 (MOD 126) — LOO-CERTIFIED, PACHNER-POSITIVE & ZERO-BIAS CONTINUUM & LIVING CLOSURE",
    paper := "Foundation/Rung2_Matter_3D/FourDSyedOptimalBtiScaleMatchedRingAndTeleportClosureLaw.lean (Module 126, Part 3)" }

def node_four_d_syed_optimal_bti_scale_matched_ring_and_teleport_closure_bridge : NodeMeta :=
  { decl := ``four_d_syed_optimal_bti_scale_matched_ring_and_teleport_closure_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "ROOTED: Foundation.Rung2.FourDCyclicTimeSymmetryModeSelectiveBipolarAndTwoSidedClosureLaw.four_d_cyclic_time_symmetry_mode_selective_bipolar_and_two_sided_closure_bridge (Module 125 Part 4A)",
      "SCOPE (eft_interface_bridged): constructive bridge instantiating SubstrateSpec (r_4D = 5) onto 12 explicitly projected conjuncts (vacuum CliffordCLR, K_4D > 0, F_Bessel > 0, gamma_PPN = 1, stabilized cohesive equilibrium, exact compute-normalized Syed optimality at N* = 2*Lam and M=8 vs M=24 at Lam=7/2, strict over-discretization penalty, 3-way teleport-mixture detailed balance + n-step iterated Z_T-shifted DEO stationarity, slope-capped monotone B_TI Lipschitz bounds and strict monotonicity, mean slice-density non-wrapping threshold and scale-matching equivalence, contrast-threshold blob localization, and continuumPointQualified126 LOO-wrapping disqualification + livingJointClosure126 full bare/spatial/rt_min/PR_t/PR_b/LOO/Pachner/zero-bias bounds). Empirical 4D CDT bake-off, Living joint closure, and 4-volume UV scaling remain audited in EXP-LP-126"
    ],
    title := "PART 4A (MOD 126) — ROOTED SYED-OPTIMAL B_TI, SCALE-MATCHED RING & TELEPORT 4D CDT BRIDGE",
    paper := "Foundation/Rung2_Matter_3D/FourDSyedOptimalBtiScaleMatchedRingAndTeleportClosureLaw.lean (Module 126, Part 4A)" }

def node_four_d_syed_optimal_bti_scale_matched_ring_and_teleport_closure_witness : NodeMeta :=
  { decl := ``four_d_syed_optimal_bti_scale_matched_ring_and_teleport_closure_witness,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "ROOTED: Foundation.Rung2.UnifiedPhysicsInterface.canonicalSubstrate_exists",
      "ROOTED: four_d_syed_optimal_bti_scale_matched_ring_and_teleport_closure_bridge (Module 126 Part 4A)",
      "SCOPE (eft_interface_bridged): non-vacuous constructive existence witness projecting r_4D = 5, r_5D = 7, vacuum CliffordCLR equilibrium, K_4D > 0, F_Bessel K_4D > 0, gamma_PPN = 1, compute-normalized Syed M=8 vs M=24 optimality at Lam=7/2, strict over-discretization penalty, 3-way convex teleport-mixture detailed balance, slope-capped B_TI strict monotonicity, scale-matched time-ring non-wrapping threshold, and continuumPointQualified126 LOO-wrapping disqualification"
    ],
    title := "PART 4B (MOD 126) — NON-VACUOUS SYED-OPTIMAL B_TI, SCALE-MATCHED RING & TELEPORT 4D CDT WITNESS",
    paper := "Foundation/Rung2_Matter_3D/FourDSyedOptimalBtiScaleMatchedRingAndTeleportClosureLaw.lean (Module 126, Part 4B)" }

end RegisteredNodes

end

end Foundation.Rung2.FourDSyedOptimalBtiScaleMatchedRingAndTeleportClosureLaw
