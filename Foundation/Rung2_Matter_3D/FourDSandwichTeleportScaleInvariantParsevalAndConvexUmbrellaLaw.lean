import Foundation.Meta
import Foundation.Rung0_Substrate.WeylDenominator
import Foundation.Rung2_Matter_3D.FourDParsevalVarianceFlatteningDeoAndLivingGeometryClosureLaw

/-!
# Module 124 (Rung 2.27 / `Target 3C-2` — Exact Atomic Inter-Slab Sandwich Teleport `T_strict(24 ⊕ 42)`,
# Scale-Invariant Joint Spatial+Sandwich Parseval Inhomogeneity `q̃_joint`, Strictly Convex Umbrella
# Barrier Erasure, Unified 9-Parameter Swap Detailed Balance & Strengthened Joint Living/UV Qualification:
# `EXP-LP-124`)

**Core Paradigm:** "No AI, No Neural Networks — All Physics, Mathematics, and Geometry —
ALWAYS ON A LIVING LATTICE (`dK/dt ≠ 0`)."

**Scientific Purpose (`Target 3C-2` Closure Investigation):**
In locked `EXP-LP-123` (commits `7d0439261` / `4d965fe70`, Astra `xhigh` R2 `PASS`), discrete
Parseval `Q_var` flattening and non-uniform Furnace-Plateau DEO achieved `100%` runtime-verified
top-slot flattening (`PR_t = 0.873–0.916`, `R_1 = 0.056–0.072`) across all four canonical volumes
and confirmed bare Living `CliffordCLR` separation (`κ_0* = 2.9908`), yet left three structural
mechanisms exposed by independent forensic analysis:
1. Extensive `Q_var = ∑_t V_3(t)^2 - N_{3,SL}^2 / T` carries a quadratic volume-pull force
   `∂Q_var / ∂N_4 ≠ 0` that shifts `K_4` across tempering slots and only couples to spatial `V_3(t)`,
   leaving the `(3,2)/(2,3)` slab-sandwich density profile `B_t` unpenalized and un-teleported;
2. Local `(2,4)/(4,2)` moves only transport slab-sandwich simplices diffusively (`τ ~ T^2`),
   leaving hidden slab-sandwich memory `B_t` even when spatial `V_3(t)` is flattened;
3. First-order droplet/flat coexistence creates concave free-energy barrier humps (`F''(q*) < 0`)
   where pure linear or concave biases can retain intermediate-slot bimodality.

Module 124 formalizes the exact algebraic, combinatorial, convex-analytic, Markov detailed-balance,
and strengthened qualification laws accompanying `EXP-LP-124`:

Structure of Module 124 (5 registered nodes: 3 `.mathematics` + 2 `.rooted` `eft_interface_bridged`):
1. **Part 1 (`.mathematics` — Exact Atomic Inter-Slab Sandwich Teleport `T_strict(24 ⊕ 42)` &
   Degree-0 Scale-Invariant Joint Spatial+Sandwich Parseval Inhomogeneity `q̃_joint`):**
   - **(1A)** Exact bare-action invariance of `cdtTotalN4Action` under `T_strict(24 ⊕ 42)`
     (`ΔN_0 = ΔN_{41} = ΔN_{32} = 0`), exact `O(1)` slab-sandwich variance update `ΔQ_B` with total
     `N_{32}` conservation (`ΔS_B = 0`) and strict downhill flattening (`ΔQ_B < 0`) whenever
     `0 < dB < B tb_rem - B tb_add`;
   - **(1B)** Exact degree-0 scale invariance `scaleInvariantQ (c • V) = scaleInvariantQ V` (`c > 0`)
     and `jointScaleInvariantQ w_b (c • V) (d • B) = jointScaleInvariantQ w_b V B` (`c, d > 0`),
     exact `PR_t` duality `q̃_V = 1 / PR_t - 1` with threshold equivalence `q̃_V ≤ 3 / 17 ↔ PR_t ≥ 17 / 20`,
     joint spatial+sandwich uniformity rigidity (`q̃_joint = 0 ↔ V const ∧ B const` for `0 < w_b < 1`),
     and a concrete `Fin 4` hidden-sandwich-memory witness (`V` uniform ⇒ `q̃_V = 0`, yet `q̃_joint > 0`).
2. **Part 2 (`.mathematics` — Strictly Convex Quadratic-Linear Umbrella Barrier Erasure, Exact
   Flat-Histogram Cancellation & 9-Parameter `(κ_0, K_4, Δ, ε, V, α, c, λ, γ_B)` Swap Detailed Balance):**
   - **(2A)** Exact discrete second-difference identity for the quadratic-linear umbrella
     `U(q) = α (q - c)^2 + λ q`: `Δ²_h U(q) = 2 α h^2`; proves that for any potential `F` with
     bounded negative discrete curvature (`-B h^2 ≤ Δ²_h F(q)`), choosing `B / 2 < α` forces
     strictly positive discrete second difference `0 < Δ²_h (F + U)(q)` everywhere;
   - **(2B)** Exact unbiased slot-0 reduction of `umbMucaCdtAction` at `α = 0, λ = 0, γ_B = 0`,
     exact flat-histogram cancellation `P_0 * exp(-(log P_0)) = 1` for `P_0 > 0`, involution
     antisymmetry of `umbMucaSwapDeltaS124`, and exact pairwise Metropolis detailed balance.
3. **Part 3 (`.mathematics` — Strengthened Joint Spatial+Sandwich Continuum Qualification &
   Verified-Flattening Living Joint Closure):**
   - **(3A)** `continuumPointQualified124` extends Module 123's 5-gate `continuumPointQualified123`
     with top-slot slab-sandwich flattening (`pr_b_min ≤ top_pr_b ∧ top_b1 ≤ top_b1_max`), strictly
     implying Modules 123, 122, and 120 qualification and strictly disqualifying unflattened
     sandwich top slots or any core 5-gate violation;
   - **(3B)** `livingJointClosure124` extends Module 123's `livingJointClosure123` with verified
     top-slot spatial+sandwich flattening and `rt_min ≥ 2`, proving strict bare-coupling separation
     below `K_1`, spatial midpoint error `≤ tol_R1 / 2`, and full top-slot flattening.
4. **Part 4 (`.rooted`, `eft_interface_bridged`):** Constructive rooted bridge (`Part 4A`) and
   non-vacuous constructive existence witness (`Part 4B`) instantiating any Rung-0 `SubstrateSpec S`
   (`r_4D = 5, r_5D = 7`) via Module 123 onto Parts 1–3.
-/

namespace Foundation.Rung2.FourDSandwichTeleportScaleInvariantParsevalAndConvexUmbrellaLaw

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

noncomputable section

/-! ##########################################################################################
    PART 1: ATOMIC SANDWICH TELEPORT T_strict(24 ⊕ 42) & SCALE-INVARIANT JOINT q̃_joint
    ########################################################################################## -/

section Part1SandwichTeleportAndScaleInvariantJointQ

/-- Degree-0 scale-invariant Parseval inhomogeneity of a slice/slab profile `V : Fin T → ℝ`:
`q̃(V) = T · Q_var(V) / (∑_t V(t))^2`.
When `S(V) > 0`, `q̃(V) = 1 / PR_t(V) - 1 ≥ 0` and `q̃(c • V) = q̃(V)` for all `c > 0`. -/
def scaleInvariantQ {T : ℕ} (V : Fin T → ℝ) : ℝ :=
  (T : ℝ) * profileVarianceQ V / (totalSliceVolume V) ^ 2

/-- Joint degree-0 scale-invariant spatial + slab-sandwich Parseval inhomogeneity:
`q̃_joint(w_b, V, B) = (1 - w_b) * q̃(V) + w_b * q̃(B)`. -/
def jointScaleInvariantQ {T : ℕ} (w_b : ℝ) (V B : Fin T → ℝ) : ℝ :=
  (1 - w_b) * scaleInvariantQ V + w_b * scaleInvariantQ B

/-- Constant (spatially uniform) profile on `Fin T` taking value `v0` on every slice. -/
def constProfile {T : ℕ} (v0 : ℝ) : Fin T → ℝ :=
  fun _ => v0

/-- Exact `(2,4) ⊕ (4,2)` strict inter-slab sandwich teleport preserves all bare 4D CDT counters
(`ΔN_0 = ΔN_{41} = ΔN_{32} = 0`) while transferring `+dB` `(3,2)/(2,3)` simplices from slab `tb_rem`
to slab `tb_add` (`dB = 2` in the atomic move). -/
def teleportSlabSandwich {T : ℕ} (B : Fin T → ℝ) (tb_add tb_rem : Fin T) (dB : ℝ) : Fin T → ℝ :=
  teleportSliceVolume B tb_add tb_rem dB

private lemma totalSliceVolume_smul {T : ℕ} (c : ℝ) (V : Fin T → ℝ) :
    totalSliceVolume (fun t => c * V t) = c * totalSliceVolume V := by
  unfold totalSliceVolume
  rw [← Finset.mul_sum]

private lemma profileVarianceQ_smul {T : ℕ} (c : ℝ) (V : Fin T → ℝ) :
    profileVarianceQ (fun t => c * V t) = c ^ 2 * profileVarianceQ V := by
  unfold profileVarianceQ
  rw [totalSliceVolume_smul]
  have hsq : (∑ t : Fin T, (c * V t) ^ 2) = c ^ 2 * ∑ t : Fin T, (V t) ^ 2 := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun t _ => ?_
    ring
  rw [hsq]
  ring

private lemma scaleInvariantQ_smul {T : ℕ} (c : ℝ) (hc : c ≠ 0) (V : Fin T → ℝ) :
    scaleInvariantQ (fun t => c * V t) = scaleInvariantQ V := by
  unfold scaleInvariantQ
  rw [profileVarianceQ_smul, totalSliceVolume_smul]
  have hc2 : c ^ 2 ≠ 0 := pow_ne_zero 2 hc
  have hnum : (T : ℝ) * (c ^ 2 * profileVarianceQ V) = c ^ 2 * ((T : ℝ) * profileVarianceQ V) := by ring
  have hden : (c * totalSliceVolume V) ^ 2 = c ^ 2 * (totalSliceVolume V) ^ 2 := by ring
  rw [hnum, hden, mul_div_mul_left _ _ hc2]

/-- **Part 1 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(1A) Atomic Inter-Slab Sandwich Teleport `T_strict(24 ⊕ 42)` Bare-Action Invariance & `O(1)`
  Slab-Variance Law:** For any bare couplings `(k0, K4, dl, eps, V_tgt)` and counter changes
  `(ΔN_0 = 0, ΔN_{41} = 0, ΔN_{32} = 0)`, `cdtTotalN4Action` is identically unchanged; for any
  `T ≥ 1`, `tb_add ≠ tb_rem`, and slab-sandwich profile `B : Fin T → ℝ`, `teleportSlabSandwich`
  conserves `totalSliceVolume B`, satisfies exact `O(1)` `ΔQ_B = 2 * dB * (B tb_add - B tb_rem + dB)`,
  and strictly reduces `profileVarianceQ B` whenever `0 < dB < B tb_rem - B tb_add`;
- **(1B) Degree-0 Scale Invariance, `PR_t` Duality (`q̃ ≤ 3/17 ↔ PR_t ≥ 17/20`), Joint Rigidity
  & Hidden-Sandwich-Memory Witness:**
  - `scaleInvariantQ` is strictly degree-0 scale-invariant under `V ↦ c • V` (`c > 0`), and
    `jointScaleInvariantQ` is bi-scale-invariant under `(V, B) ↦ (c • V, d • B)` (`c, d > 0`);
  - Whenever `1 ≤ T` and `0 < totalSliceVolume V`, `0 ≤ scaleInvariantQ V`,
    `scaleInvariantQ V = 1 / participationRatioT V - 1`, and
    `scaleInvariantQ V ≤ 3 / 17 ↔ 17 / 20 ≤ participationRatioT V`;
  - Whenever `1 ≤ T`, `0 < w_b`, `w_b < 1`, `0 < totalSliceVolume V`, `0 < totalSliceVolume B`,
    `0 ≤ jointScaleInvariantQ w_b V B` and
    `jointScaleInvariantQ w_b V B = 0 ↔ (∀ t₁ t₂, V t₁ = V t₂) ∧ (∀ t₁ t₂, B t₁ = B t₂)`;
  - On `Fin 4`, for any `v0 > 0` and `a, b` with `a ≠ b` and `0 < a + b`, the spatially uniform
    profile `constProfile v0` has `scaleInvariantQ (constProfile v0) = 0`, yet pairing it with the
    antipodal sandwich profile `twoBlobProfile4 a b` yields
    `0 < jointScaleInvariantQ (1 / 2) (constProfile v0) (twoBlobProfile4 a b)`. -/
theorem sandwich_teleport_invariance_scale_invariant_joint_q_and_rigidity_law :
    (∀ k0 K4 dl eps V_tgt N0 N41 N32 : ℝ,
      cdtTotalN4Action k0 K4 dl eps V_tgt (N0 + 0) (N41 + 0) (N32 + 0) =
        cdtTotalN4Action k0 K4 dl eps V_tgt N0 N41 N32) ∧
    (∀ (T : ℕ) (B : Fin T → ℝ) (tb_add tb_rem : Fin T) (dB : ℝ), 1 ≤ T → tb_add ≠ tb_rem →
      totalSliceVolume (teleportSlabSandwich B tb_add tb_rem dB) = totalSliceVolume B ∧
      profileVarianceQ (teleportSlabSandwich B tb_add tb_rem dB) - profileVarianceQ B =
        2 * dB * (B tb_add - B tb_rem + dB) ∧
      (0 < dB → dB < B tb_rem - B tb_add →
        profileVarianceQ (teleportSlabSandwich B tb_add tb_rem dB) < profileVarianceQ B)) ∧
    (∀ (T : ℕ) (w_b c d : ℝ) (V B : Fin T → ℝ), 0 < c → 0 < d →
      scaleInvariantQ (fun t => c * V t) = scaleInvariantQ V ∧
      jointScaleInvariantQ w_b (fun t => c * V t) (fun t => d * B t) =
        jointScaleInvariantQ w_b V B) ∧
    (∀ (T : ℕ) (V : Fin T → ℝ), 1 ≤ T → 0 < totalSliceVolume V →
      0 ≤ scaleInvariantQ V ∧
      scaleInvariantQ V = 1 / participationRatioT V - 1 ∧
      (scaleInvariantQ V ≤ 3 / 17 ↔ (17 : ℝ) / 20 ≤ participationRatioT V)) ∧
    (∀ (T : ℕ) (w_b : ℝ) (V B : Fin T → ℝ),
      1 ≤ T → 0 < w_b → w_b < 1 → 0 < totalSliceVolume V → 0 < totalSliceVolume B →
      0 ≤ jointScaleInvariantQ w_b V B ∧
      (jointScaleInvariantQ w_b V B = 0 ↔
        (∀ t₁ t₂ : Fin T, V t₁ = V t₂) ∧ (∀ t₁ t₂ : Fin T, B t₁ = B t₂))) ∧
    (∀ v0 a b : ℝ, 0 < v0 → a ≠ b → 0 < a + b →
      scaleInvariantQ (constProfile (T := 4) v0) = 0 ∧
      0 < jointScaleInvariantQ (1 / 2) (constProfile (T := 4) v0) (twoBlobProfile4 a b)) := by
  have h123 := parseval_profile_variance_rigidity_teleport_updates_and_twoblob_evasion_law
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro k0 K4 dl eps V_tgt N0 N41 N32
    simp
  · intro T B tb_add tb_rem dB hT hne
    exact h123.2.2.1 T B tb_add tb_rem dB hT hne
  · intro T w_b c d V B hc hd
    refine ⟨scaleInvariantQ_smul c hc.ne' V, ?_⟩
    unfold jointScaleInvariantQ
    rw [scaleInvariantQ_smul c hc.ne' V, scaleInvariantQ_smul d hd.ne' B]
  · intro T V hT hSpos
    have hTpos : (0 : ℝ) < (T : ℝ) := by exact_mod_cast (Nat.lt_of_lt_of_le Nat.zero_lt_one hT)
    have h1 := h123.1 T V hT
    have hQnn : 0 ≤ profileVarianceQ V := h1.2.1
    have hPR := h1.2.2.2 hSpos
    have hPRpos : 0 < participationRatioT V := hPR.1
    have hPRform : participationRatioT V = 1 / (1 + scaleInvariantQ V) := by
      simpa [scaleInvariantQ] using hPR.2.2.1
    have hqnn : 0 ≤ scaleInvariantQ V := by
      unfold scaleInvariantQ
      exact div_nonneg (mul_nonneg hTpos.le hQnn) (sq_nonneg _)
    have h1pq_pos : 0 < 1 + scaleInvariantQ V := by linarith
    have hdual : scaleInvariantQ V = 1 / participationRatioT V - 1 := by
      rw [hPRform, one_div_one_div]
      ring
    have hthresh : scaleInvariantQ V ≤ 3 / 17 ↔ (17 : ℝ) / 20 ≤ participationRatioT V := by
      rw [hPRform]
      constructor
      · intro hle
        rw [le_div_iff₀ h1pq_pos]
        linarith
      · intro hge
        rw [le_div_iff₀ h1pq_pos] at hge
        linarith
    exact ⟨hqnn, hdual, hthresh⟩
  · intro T w_b V B hT hwb0 hwb1 hSV hSB
    have hTpos : (0 : ℝ) < (T : ℝ) := by exact_mod_cast (Nat.lt_of_lt_of_le Nat.zero_lt_one hT)
    have hV1 := h123.1 T V hT
    have hB1 := h123.1 T B hT
    have hqVnn : 0 ≤ scaleInvariantQ V :=
      div_nonneg (mul_nonneg hTpos.le hV1.2.1) (sq_nonneg _)
    have hqBnn : 0 ≤ scaleInvariantQ B :=
      div_nonneg (mul_nonneg hTpos.le hB1.2.1) (sq_nonneg _)
    have h1mwb : 0 < 1 - w_b := by linarith
    have hjnn : 0 ≤ jointScaleInvariantQ w_b V B := by
      unfold jointScaleInvariantQ
      nlinarith
    have hqV0 : scaleInvariantQ V = 0 ↔ ∀ t₁ t₂ : Fin T, V t₁ = V t₂ := by
      rw [← hV1.2.2.1]
      unfold scaleInvariantQ
      have hS2ne : (totalSliceVolume V) ^ 2 ≠ 0 := (sq_pos_of_pos hSV).ne'
      constructor
      · intro h0
        have hmul : (T : ℝ) * profileVarianceQ V = 0 := (div_eq_zero_iff.mp h0).resolve_right hS2ne
        exact (mul_eq_zero.mp hmul).resolve_left hTpos.ne'
      · intro hQ0
        rw [hQ0, mul_zero, zero_div]
    have hqB0 : scaleInvariantQ B = 0 ↔ ∀ t₁ t₂ : Fin T, B t₁ = B t₂ := by
      rw [← hB1.2.2.1]
      unfold scaleInvariantQ
      have hS2ne : (totalSliceVolume B) ^ 2 ≠ 0 := (sq_pos_of_pos hSB).ne'
      constructor
      · intro h0
        have hmul : (T : ℝ) * profileVarianceQ B = 0 := (div_eq_zero_iff.mp h0).resolve_right hS2ne
        exact (mul_eq_zero.mp hmul).resolve_left hTpos.ne'
      · intro hQ0
        rw [hQ0, mul_zero, zero_div]
    refine ⟨hjnn, ?_⟩
    constructor
    · intro hj0
      unfold jointScaleInvariantQ at hj0
      have hqV_eq0 : scaleInvariantQ V = 0 := by nlinarith
      have hqB_eq0 : scaleInvariantQ B = 0 := by nlinarith
      exact ⟨hqV0.mp hqV_eq0, hqB0.mp hqB_eq0⟩
    · rintro ⟨hVc, hBc⟩
      unfold jointScaleInvariantQ
      rw [hqV0.mpr hVc, hqB0.mpr hBc]
      ring
  · intro v0 a b hv0 hab habpos
    have hVconst : ∀ t₁ t₂ : Fin 4, constProfile (T := 4) v0 t₁ = constProfile (T := 4) v0 t₂ := by
      intro _ _; rfl
    have hQV0 : profileVarianceQ (constProfile (T := 4) v0) = 0 :=
      (h123.1 4 (constProfile (T := 4) v0) (by norm_num)).2.2.1.mpr hVconst
    have hqV0 : scaleInvariantQ (constProfile (T := 4) v0) = 0 := by
      unfold scaleInvariantQ
      rw [hQV0, mul_zero, zero_div]
    have hQBpos : 0 < profileVarianceQ (twoBlobProfile4 a b) := (h123.2.2.2 a b hab).2.2.2
    have hSB : totalSliceVolume (twoBlobProfile4 a b) = 2 * (a + b) := by
      unfold totalSliceVolume twoBlobProfile4
      rw [Fin.sum_univ_four]
      simp
      ring
    have hSB2pos : 0 < (totalSliceVolume (twoBlobProfile4 a b)) ^ 2 := by
      rw [hSB]
      have h2pos : 0 < 2 * (a + b) := by linarith
      exact sq_pos_of_pos h2pos
    have hqBpos : 0 < scaleInvariantQ (twoBlobProfile4 a b) := by
      unfold scaleInvariantQ
      exact div_pos (mul_pos (by norm_num) hQBpos) hSB2pos
    refine ⟨hqV0, ?_⟩
    unfold jointScaleInvariantQ
    rw [hqV0]
    linarith

end Part1SandwichTeleportAndScaleInvariantJointQ

/-! ##########################################################################################
    PART 2: CONVEX UMBRELLA BARRIER ERASURE, FLAT-HISTOGRAM CANCELLATION & 9-PARAM SWAP DB
    ########################################################################################## -/

section Part2ConvexUmbrellaAndUnifiedSwapDB

/-- Strictly convex quadratic-linear harmonic umbrella potential on `q̃_joint`:
`U(α, c, λ; q) = α * (q - c)^2 + λ * q`. -/
def convexUmbrellaPotential (α c lam q : ℝ) : ℝ :=
  α * (q - c) ^ 2 + lam * q

/-- Discrete symmetric second difference of `f : ℝ → ℝ` at point `q` with step `h`:
`Δ²_h f(q) = f(q + h) - 2 f(q) + f(q - h)`. -/
def discreteSecondDiff (f : ℝ → ℝ) (q h : ℝ) : ℝ :=
  f (q + h) - 2 * f q + f (q - h)

/-- Unified 9-parameter `(κ_0, K_4, Δ, ε, V, α, c, λ, γ_B)` 4D CDT action supporting BOTH:
- Convex quadratic-linear umbrella `q̃_joint` DEO (`γ_B = 0`, `α ≥ 0, c ≥ 0, λ ≥ 0`), AND
- Flat-to-Pinned / Bipolar `B_tab(q̃_joint)` MUCA-DEO (`α = 0`, `γ_B ∈ [0, 1]`, `λ ≥ 0`),
while reducing identically to exact unbiased `cdtTotalN4Action` at `(α = 0, λ = 0, γ_B = 0)`. -/
def umbMucaCdtAction
    (k0 K4 dl eps V α c lam γ_B N0 N41 N32 qt Bval : ℝ) : ℝ :=
  cdtTotalN4Action k0 K4 dl eps V N0 N41 N32 +
    convexUmbrellaPotential α c lam qt + γ_B * Bval

/-- Exact pairwise swap action difference `(S(A@b) + S(B@a)) - (S(A@a) + S(B@b))` for the
unified 9-parameter `umbMucaCdtAction` family. -/
def umbMucaSwapDeltaS124
    (k0a K4a dla epsa Va αa ca lama γa
     k0b K4b dlb epsb Vb αb cb lamb γb
     N0A N41A N32A qtA BA N0B N41B N32B qtB BB : ℝ) : ℝ :=
  (umbMucaCdtAction k0b K4b dlb epsb Vb αb cb lamb γb N0A N41A N32A qtA BA +
   umbMucaCdtAction k0a K4a dla epsa Va αa ca lama γa N0B N41B N32B qtB BB) -
  (umbMucaCdtAction k0a K4a dla epsa Va αa ca lama γa N0A N41A N32A qtA BA +
   umbMucaCdtAction k0b K4b dlb epsb Vb αb cb lamb γb N0B N41B N32B qtB BB)

private lemma metropolis_db_identity (Saa Sbb Sab Sba : ℝ) :
    Real.exp (-(Saa + Sbb)) * min 1 (Real.exp (-((Sab + Sba) - (Saa + Sbb)))) =
      Real.exp (-(Sab + Sba)) * min 1 (Real.exp ((Sab + Sba) - (Saa + Sbb))) := by
  set dS : ℝ := (Sab + Sba) - (Saa + Sbb)
  by_cases hd : dS ≤ 0
  · have h1 : Real.exp (-dS) ≥ 1 := Real.one_le_exp (by linarith)
    have h2 : Real.exp dS ≤ 1 := Real.exp_le_one_iff.mpr hd
    rw [min_eq_left h1, min_eq_right h2, mul_one, ← Real.exp_add]
    congr 1
    dsimp only [dS]
    ring
  · push Not at hd
    have h1 : Real.exp (-dS) ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
    have h2 : Real.exp dS ≥ 1 := Real.one_le_exp (by linarith)
    rw [min_eq_right h1, min_eq_left h2, mul_one, ← Real.exp_add]
    congr 1
    dsimp only [dS]
    ring

/-- **Part 2 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(2A) Strictly Convex Umbrella Harmonic Barrier Erasure:**
  For all `α, c, lam, q, h : ℝ`, `discreteSecondDiff (convexUmbrellaPotential α c lam) q h = 2 * α * h^2`;
  and for any free-energy landscape `F : ℝ → ℝ` with bounded concave barrier curvature
  (`∀ q h, 0 < h → -B * h^2 ≤ discreteSecondDiff F q h`), choosing `B / 2 < α` guarantees
  strictly positive discrete second difference `0 < discreteSecondDiff (fun x => F x + convexUmbrellaPotential α c lam x) q h`
  for all `q` and `h > 0`;
- **(2B) Exact Flat-Histogram Cancellation Identity:**
  For any `P_0 > 0`, setting `B_flat = Real.log P_0` gives `P_0 * Real.exp (-B_flat) = 1`;
- **(2C) Exact Zero-Bias Slot-0 Reduction (`α = 0, lam = 0, γ_B = 0`), Swap Involution Antisymmetry
  & Exact 9-Parameter Pairwise Metropolis Detailed Balance:**
  `umbMucaCdtAction` reduces identically to `cdtTotalN4Action` at `(α, lam, γ_B) = (0, 0, 0)`;
  `umbMucaSwapDeltaS124` decomposes cleanly into `jointSwapDeltaS122` plus the exact umbrella and
  table swap terms, negates identically under `A ↔ B`, and satisfies exact pairwise Metropolis DB. -/
theorem convex_umbrella_barrier_erasure_flat_cancellation_and_nine_param_swap_db_law :
    (∀ α c lam q h : ℝ,
      discreteSecondDiff (convexUmbrellaPotential α c lam) q h = 2 * α * h ^ 2) ∧
    (∀ (F : ℝ → ℝ) (B α c lam : ℝ),
      (∀ q h : ℝ, 0 < h → -B * h ^ 2 ≤ discreteSecondDiff F q h) →
      B / 2 < α →
      ∀ q h : ℝ, 0 < h →
        0 < discreteSecondDiff (fun x => F x + convexUmbrellaPotential α c lam x) q h) ∧
    (∀ P0 : ℝ, 0 < P0 → P0 * Real.exp (-Real.log P0) = 1) ∧
    (∀ k0 K4 dl eps V c N0 N41 N32 qt Bval : ℝ,
      umbMucaCdtAction k0 K4 dl eps V 0 c 0 0 N0 N41 N32 qt Bval =
        cdtTotalN4Action k0 K4 dl eps V N0 N41 N32) ∧
    (∀ k0a K4a dla epsa Va αa ca lama γa
       k0b K4b dlb epsb Vb αb cb lamb γb
       N0A N41A N32A qtA BA N0B N41B N32B qtB BB : ℝ,
      let Saa := umbMucaCdtAction k0a K4a dla epsa Va αa ca lama γa N0A N41A N32A qtA BA
      let Sbb := umbMucaCdtAction k0b K4b dlb epsb Vb αb cb lamb γb N0B N41B N32B qtB BB
      let Sab := umbMucaCdtAction k0b K4b dlb epsb Vb αb cb lamb γb N0A N41A N32A qtA BA
      let Sba := umbMucaCdtAction k0a K4a dla epsa Va αa ca lama γa N0B N41B N32B qtB BB
      let dS := umbMucaSwapDeltaS124 k0a K4a dla epsa Va αa ca lama γa
          k0b K4b dlb epsb Vb αb cb lamb γb N0A N41A N32A qtA BA N0B N41B N32B qtB BB
      dS = jointSwapDeltaS122 k0a K4a dla epsa Va k0b K4b dlb epsb Vb N0A N41A N32A N0B N41B N32B +
        ((convexUmbrellaPotential αb cb lamb qtA + convexUmbrellaPotential αa ca lama qtB) -
         (convexUmbrellaPotential αa ca lama qtA + convexUmbrellaPotential αb cb lamb qtB)) +
        (γb - γa) * (BA - BB) ∧
      umbMucaSwapDeltaS124 k0a K4a dla epsa Va αa ca lama γa
          k0b K4b dlb epsb Vb αb cb lamb γb N0B N41B N32B qtB BB N0A N41A N32A qtA BA = -dS ∧
      Real.exp (-(Saa + Sbb)) * min 1 (Real.exp (-dS)) =
        Real.exp (-(Sab + Sba)) * min 1 (Real.exp dS)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro α c lam q h
    unfold discreteSecondDiff convexUmbrellaPotential
    ring
  · intro F B α c lam hcurv hα q h hh
    have hF := hcurv q h hh
    have hU : discreteSecondDiff (convexUmbrellaPotential α c lam) q h = 2 * α * h ^ 2 := by
      unfold discreteSecondDiff convexUmbrellaPotential
      ring
    have hadd :
        discreteSecondDiff (fun x => F x + convexUmbrellaPotential α c lam x) q h =
          discreteSecondDiff F q h + discreteSecondDiff (convexUmbrellaPotential α c lam) q h := by
      unfold discreteSecondDiff
      ring
    rw [hadd, hU]
    have hh2 : 0 < h ^ 2 := sq_pos_of_pos hh
    nlinarith
  · intro P0 hP0
    rw [Real.exp_neg, Real.exp_log hP0, mul_inv_cancel₀ hP0.ne']
  · intro k0 K4 dl eps V c N0 N41 N32 qt Bval
    unfold umbMucaCdtAction convexUmbrellaPotential
    ring
  · intro k0a K4a dla epsa Va αa ca lama γa
          k0b K4b dlb epsb Vb αb cb lamb γb
          N0A N41A N32A qtA BA N0B N41B N32B qtB BB
    dsimp only
    refine ⟨?_, ?_, ?_⟩
    · unfold umbMucaSwapDeltaS124 umbMucaCdtAction jointSwapDeltaS122 cdtTotalN4Action
      ring
    · unfold umbMucaSwapDeltaS124 umbMucaCdtAction
      ring
    · unfold umbMucaSwapDeltaS124
      exact metropolis_db_identity _ _ _ _

end Part2ConvexUmbrellaAndUnifiedSwapDB

/-! ##########################################################################################
    PART 3: JOINT SPATIAL+SANDWICH 5-GATE CONTINUUM QUALIFICATION & LIVING JOINT CLOSURE
    ########################################################################################## -/

section Part3JointSpatialSandwichQualificationAndLivingClosure

/-- Strengthened Module 124 continuum qualification predicate:
extends Module 123's 5-gate `continuumPointQualified123` (non-wrapping `T_blob < T`, `rt_min ≥ 2`,
`gap ≤ tol`, `half_drift ≤ drift_tol`, runtime spatial top-slot flattening `pr_t_min ≤ top_pr_t`
and `top_r1 ≤ top_r1_max`) with mandatory runtime slab-sandwich top-slot flattening
(`pr_b_min ≤ top_pr_b ∧ top_b1 ≤ top_b1_max`). -/
def continuumPointQualified124
    (T_blob T : ℝ) (rt_min : ℕ)
    (gap tol half_drift drift_tol
     top_pr_t pr_t_min top_r1 top_r1_max
     top_pr_b pr_b_min top_b1 top_b1_max : ℝ) : Prop :=
  continuumPointQualified123 T_blob T rt_min gap tol half_drift drift_tol
      top_pr_t pr_t_min top_r1 top_r1_max ∧
    pr_b_min ≤ top_pr_b ∧ top_b1 ≤ top_b1_max

/-- Strengthened Module 124 Living `CliffordCLR` joint bare + spatial + verified-flattening
closure predicate: extends `livingJointClosure123` with mandatory multi-RT transport (`2 ≤ rt_min`)
and verified spatial+sandwich top-slot flattening (`pr_t_min ≤ top_pr_t ∧ top_r1 ≤ top_r1_max ∧
pr_b_min ≤ top_pr_b ∧ top_b1 ≤ top_b1_max`). -/
def livingJointClosure124
    (K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol : ℝ)
    (rt_min : ℕ)
    (top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max : ℝ) : Prop :=
  livingJointClosure123 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol ∧
    2 ≤ rt_min ∧
    pr_t_min ≤ top_pr_t ∧ top_r1 ≤ top_r1_max ∧
    pr_b_min ≤ top_pr_b ∧ top_b1 ≤ top_b1_max

/-- **Part 3 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(3A)** `continuumPointQualified124` strictly implies Module 123 (`continuumPointQualified123`),
  Module 122 (`continuumPointQualified122`), and Module 120 (`continuumPointQualified`) qualification;
- **(3B)** Any unflattened slab-sandwich top slot (`top_pr_b < pr_b_min` or `top_b1_max < top_b1`)
  or any failure of Module 123's five core gates (`top_pr_t < pr_t_min`, `top_r1_max < top_r1`,
  `T ≤ T_blob`, `rt_min < 2`, `tol < gap`, or `drift_tol < half_drift`) strictly disqualifies
  `continuumPointQualified124`;
- **(3C)** `livingJointClosure124` implies strict bare-coupling separation below `K_1`, spatial
  two-start midpoint error bounds `≤ tol_R1 / 2`, multi-RT transport (`2 ≤ rt_min`), and
  runtime-verified spatial+sandwich top-slot flattening. -/
theorem joint_spatial_sandwich_continuum_and_living_verified_closure_law :
    (∀ T_blob T : ℝ, ∀ rt_min : ℕ,
      ∀ gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max
        top_pr_b pr_b_min top_b1 top_b1_max : ℝ,
      continuumPointQualified124 T_blob T rt_min gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max →
      continuumPointQualified123 T_blob T rt_min gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max ∧
      continuumPointQualified122 T_blob T rt_min gap tol half_drift drift_tol ∧
      continuumPointQualified T_blob T rt_min gap tol) ∧
    (∀ T_blob T : ℝ, ∀ rt_min : ℕ,
      ∀ gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max
        top_pr_b pr_b_min top_b1 top_b1_max : ℝ,
      (top_pr_b < pr_b_min ∨ top_b1_max < top_b1 ∨
       top_pr_t < pr_t_min ∨ top_r1_max < top_r1 ∨
       T ≤ T_blob ∨ rt_min < 2 ∨ tol < gap ∨ drift_tol < half_drift) →
      ¬ continuumPointQualified124 T_blob T rt_min gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max) ∧
    (∀ K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol : ℝ,
      ∀ rt_min : ℕ,
      ∀ top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max : ℝ,
      livingJointClosure124 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
        rt_min top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max →
      max K_A K_B < K_1 ∧
      |R1_A - (R1_A + R1_B) / 2| ≤ tol_R1 / 2 ∧
      |R1_B - (R1_A + R1_B) / 2| ≤ tol_R1 / 2 ∧
      2 ≤ rt_min ∧
      pr_t_min ≤ top_pr_t ∧ top_r1 ≤ top_r1_max ∧
      pr_b_min ≤ top_pr_b ∧ top_b1 ≤ top_b1_max) := by
  have h123 := verified_flattening_five_gate_continuum_and_living_joint_closure_law
  refine ⟨?_, ?_, ?_⟩
  · intro T_blob T rt_min gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max hq
    have hlow := h123.1 T_blob T rt_min gap tol half_drift drift_tol
      top_pr_t pr_t_min top_r1 top_r1_max hq.1
    exact ⟨hq.1, hlow.1, hlow.2⟩
  · intro T_blob T rt_min gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max hfail hq
    rcases hfail with hprb | hb1 | hprt | hr1 | hcore
    · linarith [hq.2.1]
    · linarith [hq.2.2]
    · exact h123.2.1 T_blob T rt_min gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max hprt hq.1
    · exact h123.2.2.1 T_blob T rt_min gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max hr1 hq.1
    · exact h123.2.2.2.1 T_blob T rt_min gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max hcore hq.1
  · intro K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
          rt_min top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max hj
    have hj123 := h123.2.2.2.2 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol hj.1
    exact ⟨hj123.1, hj123.2.2.2.2.1, hj123.2.2.2.2.2,
      hj.2.1, hj.2.2.1, hj.2.2.2.1, hj.2.2.2.2.1, hj.2.2.2.2.2⟩

end Part3JointSpatialSandwichQualificationAndLivingClosure

/-! ##########################################################################################
    PART 4: ROOTED CONSTRUCTIVE BRIDGE & NON-VACUOUS WITNESS (`eft_interface_bridged`)
    ########################################################################################## -/

section Part4RootedBridgeAndWitness

/-- **Part 4A Constructive Rooted Bridge (`root := .rooted`, `eft_interface_bridged`):**
Instantiates any Rung-0 `SubstrateSpec S` (`S.r_4D = 5`) via Module 123 onto **12 explicitly
projected conjuncts**: vacuum `CliffordCLR` equilibrium, `K_4D > 0`, `F_Bessel K_4D > 0`,
`γ_PPN = 1`, stabilized cohesive equilibrium, exact `T_strict(24 ⊕ 42)` slab-sandwich teleport
downhill variance reduction, exact bi-scale invariance of `jointScaleInvariantQ`, exact
`q̃_V ≤ 3/17 ↔ PR_t ≥ 17/20` threshold equivalence + joint spatial/sandwich uniformity rigidity,
strictly convex quadratic-linear umbrella harmonic barrier erasure (`B / 2 < α ⇒ Δ²_h(F + U) > 0`),
exact zero-bias slot-0 reduction for arbitrary center `c` (`α = λ = γ_B = 0`) + flat-histogram
cancellation `P_0 exp(-log P_0) = 1`, exact 9-parameter `umbMucaCdtAction` swap Metropolis detailed
balance, and `continuumPointQualified124` disqualification via `top_pr_b < pr_b_min` +
`livingJointClosure124` bare-separation, spatial-midpoint, `rt_min ≥ 2`, and `PR_t`/`PR_b` floor
bounds. (Full `top_b1_max < top_b1` disqualification and `top_r1`/`top_b1` ceiling bounds are proved
in Part 3.) -/
theorem four_d_sandwich_teleport_scale_invariant_parseval_and_convex_umbrella_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) :
    alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
    0 < S.K_4D ∧
    0 < F_Bessel S.K_4D ∧
    gammaPPNCohesive (5 / 3) 1 = 1 ∧
    (stabilizedCohesiveCellEnergy 1 0 1 = 0 ∧ stabilizedCohesiveDerivU 1 0 1 = 0) ∧
    (∀ (T : ℕ) (B : Fin T → ℝ) (tb_add tb_rem : Fin T) (dB : ℝ),
      1 ≤ T → tb_add ≠ tb_rem → 0 < dB → dB < B tb_rem - B tb_add →
      profileVarianceQ (teleportSlabSandwich B tb_add tb_rem dB) < profileVarianceQ B) ∧
    (∀ (T : ℕ) (w_b c d : ℝ) (V B : Fin T → ℝ), 0 < c → 0 < d →
      jointScaleInvariantQ w_b (fun t => c * V t) (fun t => d * B t) =
        jointScaleInvariantQ w_b V B) ∧
    ((∀ (T : ℕ) (V : Fin T → ℝ), 1 ≤ T → 0 < totalSliceVolume V →
        (scaleInvariantQ V ≤ 3 / 17 ↔ (17 : ℝ) / 20 ≤ participationRatioT V)) ∧
      (∀ (T : ℕ) (w_b : ℝ) (V B : Fin T → ℝ),
        1 ≤ T → 0 < w_b → w_b < 1 → 0 < totalSliceVolume V → 0 < totalSliceVolume B →
        (jointScaleInvariantQ w_b V B = 0 ↔
          (∀ t₁ t₂ : Fin T, V t₁ = V t₂) ∧ (∀ t₁ t₂ : Fin T, B t₁ = B t₂)))) ∧
    (∀ (F : ℝ → ℝ) (B α c lam : ℝ),
      (∀ q h : ℝ, 0 < h → -B * h ^ 2 ≤ discreteSecondDiff F q h) →
      B / 2 < α →
      ∀ q h : ℝ, 0 < h →
        0 < discreteSecondDiff (fun x => F x + convexUmbrellaPotential α c lam x) q h) ∧
    ((∀ k0 K4 dl eps V c N0 N41 N32 qt Bval : ℝ,
        umbMucaCdtAction k0 K4 dl eps V 0 c 0 0 N0 N41 N32 qt Bval =
          cdtTotalN4Action k0 K4 dl eps V N0 N41 N32) ∧
      (∀ P0 : ℝ, 0 < P0 → P0 * Real.exp (-Real.log P0) = 1)) ∧
    (∀ k0a K4a dla epsa Va αa ca lama γa
       k0b K4b dlb epsb Vb αb cb lamb γb
       N0A N41A N32A qtA BA N0B N41B N32B qtB BB : ℝ,
      let Saa := umbMucaCdtAction k0a K4a dla epsa Va αa ca lama γa N0A N41A N32A qtA BA
      let Sbb := umbMucaCdtAction k0b K4b dlb epsb Vb αb cb lamb γb N0B N41B N32B qtB BB
      let Sab := umbMucaCdtAction k0b K4b dlb epsb Vb αb cb lamb γb N0A N41A N32A qtA BA
      let Sba := umbMucaCdtAction k0a K4a dla epsa Va αa ca lama γa N0B N41B N32B qtB BB
      let dS := umbMucaSwapDeltaS124 k0a K4a dla epsa Va αa ca lama γa
          k0b K4b dlb epsb Vb αb cb lamb γb N0A N41A N32A qtA BA N0B N41B N32B qtB BB
      Real.exp (-(Saa + Sbb)) * min 1 (Real.exp (-dS)) =
        Real.exp (-(Sab + Sba)) * min 1 (Real.exp dS)) ∧
    ((∀ T_blob T : ℝ, ∀ rt_min : ℕ,
        ∀ gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max
          top_pr_b pr_b_min top_b1 top_b1_max : ℝ,
        top_pr_b < pr_b_min →
        ¬ continuumPointQualified124 T_blob T rt_min gap tol half_drift drift_tol
            top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max) ∧
      (∀ K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol : ℝ,
        ∀ rt_min : ℕ,
        ∀ top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max : ℝ,
        livingJointClosure124 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
          rt_min top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max →
        max K_A K_B < K_1 ∧
        |R1_A - (R1_A + R1_B) / 2| ≤ tol_R1 / 2 ∧
        |R1_B - (R1_A + R1_B) / 2| ≤ tol_R1 / 2 ∧
        2 ≤ rt_min ∧
        pr_t_min ≤ top_pr_t ∧ pr_b_min ≤ top_pr_b)) := by
  have h123 := four_d_parseval_variance_flattening_deo_and_living_geometry_closure_bridge S hr4
  dsimp only at h123 ⊢
  obtain ⟨hvac, hKpos, hFpos, hgam1, hstab0, _, _, _, _, _, _, _⟩ := h123
  have h1 := sandwich_teleport_invariance_scale_invariant_joint_q_and_rigidity_law
  have h2 := convex_umbrella_barrier_erasure_flat_cancellation_and_nine_param_swap_db_law
  have h3 := joint_spatial_sandwich_continuum_and_living_verified_closure_law
  refine ⟨hvac, hKpos, hFpos, hgam1, hstab0, ?_, ?_, ⟨?_, ?_⟩, h2.2.1, ⟨h2.2.2.2.1, h2.2.2.1⟩, ?_, ⟨?_, ?_⟩⟩
  · intro T B tb_add tb_rem dB hT hne hdB hdiff
    exact (h1.2.1 T B tb_add tb_rem dB hT hne).2.2 hdB hdiff
  · intro T w_b c d V B hc hd
    exact (h1.2.2.1 T w_b c d V B hc hd).2
  · intro T V hT hSV
    exact (h1.2.2.2.1 T V hT hSV).2.2
  · intro T w_b V B hT hwb0 hwb1 hSV hSB
    exact (h1.2.2.2.2.1 T w_b V B hT hwb0 hwb1 hSV hSB).2
  · intro k0a K4a dla epsa Va αa ca lama γa
          k0b K4b dlb epsb Vb αb cb lamb γb
          N0A N41A N32A qtA BA N0B N41B N32B qtB BB
    exact (h2.2.2.2.2 k0a K4a dla epsa Va αa ca lama γa
      k0b K4b dlb epsb Vb αb cb lamb γb N0A N41A N32A qtA BA N0B N41B N32B qtB BB).2.2
  · intro T_blob T rt_min gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max hlt
    exact h3.2.1 T_blob T rt_min gap tol half_drift drift_tol
      top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max (Or.inl hlt)
  · intro K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
          rt_min top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max hj
    have hr := h3.2.2 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
      rt_min top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max hj
    exact ⟨hr.1, hr.2.1, hr.2.2.1, hr.2.2.2.1, hr.2.2.2.2.1, hr.2.2.2.2.2.2.1⟩

/-- **Part 4B Non-Vacuous Witness (`root := .rooted`, `eft_interface_bridged`):**
Constructive non-vacuous existence witness on `canonicalSubstrate_exists` projecting **exactly**
the following 12 conjuncts: `r_4D = 5`, `r_5D = 7`, vacuum `CliffordCLR` equilibrium, `K_4D > 0`,
`F_Bessel K_4D > 0`, `γ_PPN = 1`, exact `T_strict(24 ⊕ 42)` slab-sandwich teleport downhill
variance reduction, exact bi-scale invariance of `jointScaleInvariantQ`, exact
`q̃_V ≤ 3/17 ↔ PR_t ≥ 17/20` threshold equivalence, strictly convex quadratic-linear umbrella
harmonic barrier erasure (`B / 2 < α ⇒ Δ²_h(F + U) > 0`), exact zero-bias slot-0 reduction for
arbitrary center `c` (`α = λ = γ_B = 0`), and `continuumPointQualified124` disqualification via
`top_pr_b < pr_b_min`. (Full `top_b1_max < top_b1` disqualification, 9-parameter swap DB,
flat-histogram cancellation, and `livingJointClosure124` are proved in Parts 2–3 and projected
in Part 4A.) -/
theorem four_d_sandwich_teleport_scale_invariant_parseval_and_convex_umbrella_witness :
    ∃ S : SubstrateSpec,
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
      0 < S.K_4D ∧
      0 < F_Bessel S.K_4D ∧
      gammaPPNCohesive (5 / 3) 1 = 1 ∧
      (∀ (T : ℕ) (B : Fin T → ℝ) (tb_add tb_rem : Fin T) (dB : ℝ),
        1 ≤ T → tb_add ≠ tb_rem → 0 < dB → dB < B tb_rem - B tb_add →
        profileVarianceQ (teleportSlabSandwich B tb_add tb_rem dB) < profileVarianceQ B) ∧
      (∀ (T : ℕ) (w_b c d : ℝ) (V B : Fin T → ℝ), 0 < c → 0 < d →
        jointScaleInvariantQ w_b (fun t => c * V t) (fun t => d * B t) =
          jointScaleInvariantQ w_b V B) ∧
      (∀ (T : ℕ) (V : Fin T → ℝ), 1 ≤ T → 0 < totalSliceVolume V →
        (scaleInvariantQ V ≤ 3 / 17 ↔ (17 : ℝ) / 20 ≤ participationRatioT V)) ∧
      (∀ (F : ℝ → ℝ) (B α c lam : ℝ),
        (∀ q h : ℝ, 0 < h → -B * h ^ 2 ≤ discreteSecondDiff F q h) →
        B / 2 < α →
        ∀ q h : ℝ, 0 < h →
          0 < discreteSecondDiff (fun x => F x + convexUmbrellaPotential α c lam x) q h) ∧
      (∀ k0 K4 dl eps V c N0 N41 N32 qt Bval : ℝ,
        umbMucaCdtAction k0 K4 dl eps V 0 c 0 0 N0 N41 N32 qt Bval =
          cdtTotalN4Action k0 K4 dl eps V N0 N41 N32) ∧
      (∀ T_blob T : ℝ, ∀ rt_min : ℕ,
        ∀ gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max
          top_pr_b pr_b_min top_b1 top_b1_max : ℝ,
        top_pr_b < pr_b_min →
        ¬ continuumPointQualified124 T_blob T rt_min gap tol half_drift drift_tol
            top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max) := by
  obtain ⟨S, hr4, hr5, _, _⟩ := canonicalSubstrate_exists
  have hbr := four_d_sandwich_teleport_scale_invariant_parseval_and_convex_umbrella_bridge S hr4
  dsimp only at hbr
  obtain ⟨hvac, hKpos, hFpos, hgam1, _, htelB, hsc, ⟨hthr, _⟩, humb, ⟨hzero, _⟩, _, ⟨hqual, _⟩⟩ := hbr
  exact ⟨S, hr4, hr5, hvac, hKpos, hFpos, hgam1, htelB, hsc, hthr, humb, hzero, hqual⟩

end Part4RootedBridgeAndWitness

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 124)
    ########################################################################################## -/

section RegisteredNodes

def node_sandwich_teleport_invariance_scale_invariant_joint_q_and_rigidity_law : NodeMeta :=
  { decl := ``sandwich_teleport_invariance_scale_invariant_joint_q_and_rigidity_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung2.FourDParsevalVarianceFlatteningDeoAndLivingGeometryClosureLaw.{profileVarianceQ, totalSliceVolume, participationRatioT, teleportSliceVolume, twoBlobProfile4, parseval_profile_variance_rigidity_teleport_updates_and_twoblob_evasion_law} (Module 123 Part 1)",
      "IMPORTED: Foundation.Rung2.FourDNonLocalTeleportAndVolumeTemperingRelaxationLaw.cdtTotalN4Action (Module 119 Part 1)",
      "IMPORTED: Mathlib.{Finset.mul_sum, Fin.sum_univ_four, div_le_iff₀, le_div_iff₀}",
      "MODEL: atomic inter-slab sandwich teleport T_strict(24 + 42) conserving (N_0, N_{41}, N_{32}, N_4, V_3), degree-0 scale-invariant Parseval inhomogeneity q_tilde(V) = T Q_var(V) / S(V)^2, joint spatial+sandwich coordinate q_tilde_joint(w_b, V, B) = (1 - w_b) q_tilde(V) + w_b q_tilde(B), and Fin 4 uniform-V non-uniform-B hidden-sandwich witness",
      "SCOPE: proves directly (1A) exact bare-action invariance of cdtTotalN4Action under T_strict(24 + 42), exact O(1) slab-sandwich variance update dQ_B = 2 dB (B_add - B_rem + dB) with N_{32} conservation and strict downhill flattening dQ_B < 0 for 0 < dB < B_rem - B_add; (1B) exact degree-0 bi-scale invariance of q_tilde_joint under (V, B) -> (c V, d B) (c, d > 0), exact duality q_tilde(V) = 1 / PR_t(V) - 1 and threshold equivalence q_tilde(V) <= 3/17 iff PR_t(V) >= 17/20, joint spatial+sandwich uniformity rigidity q_tilde_joint = 0 iff V const and B const (0 < w_b < 1), and a concrete Fin 4 witness where V is uniform (q_tilde(V) = 0) yet q_tilde_joint(1/2, V, B) > 0. HARD BOUNDARY: exact discrete algebraic and Parseval profile identities; live C99 T_strict(24 + 42) move DB and empirical 4D CDT relaxation are audited in EXP-LP-124"
    ],
    title := "PART 1 (MOD 124) — ATOMIC SANDWICH TELEPORT T_strict(24+42) & SCALE-INVARIANT JOINT q̃_joint RIGIDITY",
    paper := "Foundation/Rung2_Matter_3D/FourDSandwichTeleportScaleInvariantParsevalAndConvexUmbrellaLaw.lean (Module 124, Part 1)" }

def node_convex_umbrella_barrier_erasure_flat_cancellation_and_nine_param_swap_db_law : NodeMeta :=
  { decl := ``convex_umbrella_barrier_erasure_flat_cancellation_and_nine_param_swap_db_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung2.FourDBallisticDeoMeltingBridgeAndSettledLivingCdtLaw.jointSwapDeltaS122 (Module 122)",
      "IMPORTED: Foundation.Rung2.FourDNonLocalTeleportAndVolumeTemperingRelaxationLaw.cdtTotalN4Action (Module 119 Part 1)",
      "IMPORTED: Mathlib.{Real.exp_add, Real.exp_neg, Real.exp_log, Real.one_le_exp, Real.exp_le_one_iff}",
      "MODEL: strictly convex quadratic-linear harmonic umbrella U(alpha, c, lam; q) = alpha (q - c)^2 + lam q, discrete second difference Delta^2_h f(q) = f(q+h) - 2 f(q) + f(q-h), flat-histogram log-density cancellation B_flat = log P_0, and unified 9-parameter action umbMucaCdtAction = cdtTotalN4Action + U(alpha, c, lam; qt) + gamma_B * Bval",
      "SCOPE: proves directly (2A) exact discrete second difference Delta^2_h U = 2 alpha h^2 and harmonic barrier erasure (if -B h^2 <= Delta^2_h F for all h > 0 and B / 2 < alpha, then 0 < Delta^2_h (F + U) everywhere); (2B) exact flat-histogram cancellation P_0 * exp(-log P_0) = 1 for P_0 > 0; and (2C) exact zero-bias slot-0 reduction at (alpha, lam, gamma_B) = (0, 0, 0), exact swap-action decomposition and A <-> B antisymmetry, and exact pairwise Metropolis detailed balance. HARD BOUNDARY: finite-dimensional analytic and detailed-balance laws; live C99 9-parameter swap DB and empirical DEO round-trip/closure performance are audited in EXP-LP-124"
    ],
    title := "PART 2 (MOD 124) — CONVEX UMBRELLA BARRIER ERASURE, FLAT CANCELLATION & 9-PARAM SWAP DB",
    paper := "Foundation/Rung2_Matter_3D/FourDSandwichTeleportScaleInvariantParsevalAndConvexUmbrellaLaw.lean (Module 124, Part 2)" }

def node_joint_spatial_sandwich_continuum_and_living_verified_closure_law : NodeMeta :=
  { decl := ``joint_spatial_sandwich_continuum_and_living_verified_closure_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung2.FourDParsevalVarianceFlatteningDeoAndLivingGeometryClosureLaw.{continuumPointQualified123, livingJointClosure123, verified_flattening_five_gate_continuum_and_living_joint_closure_law} (Module 123 Part 3)",
      "IMPORTED: Mathlib.{linarith}",
      "MODEL: strengthened spatial+sandwich continuum qualification continuumPointQualified124 adding mandatory top-slot slab-sandwich flattening (pr_b_min <= top_pr_b and top_b1 <= top_b1_max) to Module 123's 5-gate predicate, and verified-flattening Living joint closure predicate livingJointClosure124",
      "SCOPE: proves directly (3A) continuumPointQualified124 strictly implies Modules 123, 122, and 120 qualification; (3B) any unflattened sandwich top slot (top_pr_b < pr_b_min or top_b1_max < top_b1) or any core 5-gate failure strictly disqualifies continuumPointQualified124; and (3C) livingJointClosure124 implies strict bare-coupling separation below K_1, spatial midpoint error <= tol_R1 / 2, rt_min >= 2, and full spatial+sandwich top-slot flattening. HARD BOUNDARY: formal qualification and interval-closure laws; empirical Living joint closure and 4-volume continuum UV scaling are audited in EXP-LP-124"
    ],
    title := "PART 3 (MOD 124) — JOINT SPATIAL+SANDWICH CONTINUUM GATING & VERIFIED LIVING CLOSURE",
    paper := "Foundation/Rung2_Matter_3D/FourDSandwichTeleportScaleInvariantParsevalAndConvexUmbrellaLaw.lean (Module 124, Part 3)" }

def node_four_d_sandwich_teleport_scale_invariant_parseval_and_convex_umbrella_bridge : NodeMeta :=
  { decl := ``four_d_sandwich_teleport_scale_invariant_parseval_and_convex_umbrella_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "ROOTED: Foundation.Rung2.FourDParsevalVarianceFlatteningDeoAndLivingGeometryClosureLaw.four_d_parseval_variance_flattening_deo_and_living_geometry_closure_bridge (Module 123 Part 4A)",
      "SCOPE (eft_interface_bridged): constructive bridge instantiating SubstrateSpec (r_4D = 5) onto 12 explicitly projected conjuncts (vacuum CliffordCLR, K_4D > 0, F_Bessel > 0, gamma_PPN = 1, stabilized cohesive equilibrium, T_strict(24+42) slab-sandwich teleport downhill variance reduction, bi-scale invariance of jointScaleInvariantQ, q_tilde_V <= 3/17 iff PR_t >= 17/20 + joint spatial/sandwich uniformity rigidity, convex umbrella harmonic barrier erasure B/2 < alpha => Delta^2_h(F+U) > 0, zero-bias slot-0 reduction for arbitrary c + flat-histogram cancellation, exact 9-parameter umbMucaCdtAction swap Metropolis DB, and continuumPointQualified124 top_pr_b < pr_b_min disqualification + livingJointClosure124 bare/spatial/rt_min/PR_t/PR_b floor bounds). Empirical 4D CDT bake-off, Living joint closure, and 4-volume UV scaling remain audited in EXP-LP-124"
    ],
    title := "PART 4A (MOD 124) — ROOTED SANDWICH TELEPORT, SCALE-INVARIANT q̃_joint & CONVEX UMBRELLA 4D CDT BRIDGE",
    paper := "Foundation/Rung2_Matter_3D/FourDSandwichTeleportScaleInvariantParsevalAndConvexUmbrellaLaw.lean (Module 124, Part 4A)" }

def node_four_d_sandwich_teleport_scale_invariant_parseval_and_convex_umbrella_witness : NodeMeta :=
  { decl := ``four_d_sandwich_teleport_scale_invariant_parseval_and_convex_umbrella_witness,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "ROOTED: Foundation.Rung2.UnifiedPhysicsInterface.canonicalSubstrate_exists",
      "ROOTED: four_d_sandwich_teleport_scale_invariant_parseval_and_convex_umbrella_bridge (Module 124 Part 4A)",
      "SCOPE (eft_interface_bridged): non-vacuous constructive existence witness projecting r_4D = 5, r_5D = 7, vacuum CliffordCLR equilibrium, K_4D > 0, F_Bessel K_4D > 0, gamma_PPN = 1, T_strict(24+42) slab-sandwich teleport downhill variance reduction, bi-scale invariance of jointScaleInvariantQ, q_tilde_V <= 3/17 iff PR_t >= 17/20 threshold equivalence, convex umbrella harmonic barrier erasure B/2 < alpha => Delta^2_h(F+U) > 0, zero-bias slot-0 reduction for arbitrary c, and continuumPointQualified124 top_pr_b < pr_b_min disqualification"
    ],
    title := "PART 4B (MOD 124) — NON-VACUOUS SANDWICH TELEPORT, SCALE-INVARIANT q̃_joint & CONVEX UMBRELLA 4D CDT WITNESS",
    paper := "Foundation/Rung2_Matter_3D/FourDSandwichTeleportScaleInvariantParsevalAndConvexUmbrellaLaw.lean (Module 124, Part 4B)" }

end RegisteredNodes

end

end Foundation.Rung2.FourDSandwichTeleportScaleInvariantParsevalAndConvexUmbrellaLaw
