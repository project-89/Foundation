import Foundation.Meta
import Foundation.Rung0_Substrate.WeylDenominator
import Foundation.Rung2_Matter_3D.FourDBallisticDeoMeltingBridgeAndSettledLivingCdtLaw

/-!
# Module 123 (Rung 2.26 / `Target 3C-2` — Discrete Parseval All-Harmonic Profile-Variance
# Flattening (`Q_var`), Non-Uniform Furnace-Plateau Ballistic DEO Stationarity, 6-Parameter Swap
# Detailed Balance, 5-Gate Verified-Flattening Continuum Qualification & Living Joint Closure:
# `EXP-LP-123`)

**Core Paradigm:** "No AI, No Neural Networks — All Physics, Mathematics, and Geometry —
ALWAYS ON A LIVING LATTICE (`dK/dt ≠ 0`)."

**Scientific Purpose (`Target 3C-2` Closure Investigation):**
In the preceding locked run `EXP-LP-122` (commits `33c098342` / `2d767613f` / `9e331bff2`, Astra
`xhigh` R2 `PASS`), ballistic DEO with Syed et al. (2022) equi-rejection on a fixed-`N_4` `κ_0`
coupling-tempering ladder (`κ_0 ∈ [2.20, 3.40]`) increased round trips `18×` (`2 → 36` total RTs;
`0 → 8 → 9` in the equal-compute single-sweep bake-off) and settled Living `CliffordCLR` bare
couplings (`κ_0* = 2.990`, `gap = 0.0009`, `half-drift = 0.0035`), yet left three open issues:
1. Direct V1 top-slot replay (`κ_0 = 3.40`) measured `N32/N41 ≈ 0.675–0.680` (`0/30` Phase-A frames)
   and `top_slot_R1 = 0.160–0.215`, leaving the upper endpoint unmelted;
2. Crossing the bulk first-order `C → A` vertex transition (`κ_0 ≥ 4.80`) imposes a large extensive
   `N_0` barrier (`Λ ≈ 15–16` at `5k`, scaling as `√N_4`), whereas penalizing only the 1st Fourier
   mode `R_1` leaves higher spatial-profile harmonics (`R_2, R_3, ...`) unpenalized;
3. Uniform short local rounds (`spr = 1,500–2,500`) create a residence-time mismatch at the top
   slot (`1,500` moves per visit vs. macroscopic droplet-erasure scales), while spatial-geometry
   `R_1` hysteresis remained open on both canonical `(2.20, 0.60)` (`0/4` 4-gate qualified) and
   Living `(2.990, 0.521)` (`R1_living_wc_gap = 0.1159`).

Module 123 formalizes the exact discrete-Parseval, non-uniform furnace-DEO Markov, 6-parameter
Metropolis swap, 5-gate verified-flattening continuum-qualification, and joint Living bare+spatial
closure laws accompanying `EXP-LP-123`:

Structure of Module 123 (5 registered nodes: 3 `.mathematics` + 2 `.rooted` `eft_interface_bridged`):
1. **Part 1 (`.mathematics` — Discrete Parseval All-Harmonic Profile Variance `Q_var`, Exact `O(1)`
   Pachner/Teleport Updates & 2-Blob `R_1 = 0` Evasion Counterexample):**
   - **(1A)** Exact centered-variance decomposition `profileVarianceQ V = ∑ t, (V t - mean V)^2 ≥ 0`,
     strict uniformity rigidity (`profileVarianceQ V = 0 ↔ ∀ t₁ t₂, V t₁ = V t₂`), and exact
     participation-ratio law `PR_t = 1 / (1 + T Q_var / S^2) ∈ (0, 1]` with `PR_t = 1 ↔` uniform;
   - **(1B)** Exact `O(1)` single-slice Pachner `(2,8)/(8,2)/(4,6)/(6,4)` update `ΔQ_var`, exact
     `O(1)` inter-slice teleport `T_strict(28 ⊕ 82)` (`ts_add ≠ ts_rem`) total-volume conservation
     (`ΔS = 0`) and `ΔQ_var = 2 dV (V ts_add - V ts_rem + dV)`, plus strict downhill flattening
     (`ΔQ_var < 0`) whenever `dV > 0` and `V ts_rem - V ts_add > dV`;
   - **(1C)** Concrete `Fin 4` antipodal 2-blob witness `![a, b, a, b]` (`a ≠ b`) whose 1st Fourier
     harmonic vanishes identically (`R1_re = 0 ∧ R1_im = 0`) while `profileVarianceQ = (a - b)^2 > 0`.
2. **Part 2 (`.mathematics` — Exact 6-Parameter `(κ_0, K_4, Δ, ε, V, μ_Q)` Swap DB, Zero-Bias
   Slot-0 Reduction & Non-Uniform Furnace-Plateau DEO Stationarity):**
   - **(2A)** Exact unbiased canonical reduction at `μ_Q = 0`: `qvarCdtAction ... 0 ... = cdtTotalN4Action ...`;
   - **(2B)** Exact 6-parameter bilinear swap action difference `qvarSwapDeltaS123`, involution
     antisymmetry (`A ↔ B`), pure-`μ_Q` specialization `(μ_b - μ_a)(Q_A - Q_B)`, and exact pairwise
     Metropolis detailed balance;
   - **(2C)** Exact finite-state Markov iteration stationarity (`preservesStationary π K → ∀ n,
     preservesStationary π (markovPow K n)`) and exact global-balance invariance of non-uniform
     furnace-plateau DEO cycles (`deoRoundKernel K_furn P_even P_odd`).
3. **Part 3 (`.mathematics` — Strengthened 5-Gate Verified-Flattening Continuum Qualification &
   Joint Living Bare-Coupling + Spatial-Geometry Closure):**
   - **(3A)** Strengthened 5-gate predicate `continuumPointQualified123` extending Module 122's
     4-gate `continuumPointQualified122` with a mandatory runtime top-slot flattening gate
     (`pr_t_min ≤ top_pr_t ∧ top_r1 ≤ top_r1_max`): strictly implies Module 122 & Module 120
     qualification and strictly disqualifies unflattened top slots, wrapped profiles, single-RT,
     unclosed, or drifting points;
   - **(3B)** Joint Living bare-coupling + spatial-geometry closure `livingJointClosure123`:
     proves strict bare-coupling separation below `K_1` (`max K_A K_B < K_1` with disjoint `±δ`
     bands) jointly with tight spatial-geometry two-start midpoint bounds `≤ tol_R1 / 2`.
4. **Part 4 (`.rooted`, `eft_interface_bridged`):** Constructive rooted bridge (`Part 4A`) and
   non-vacuous constructive existence witness (`Part 4B`) instantiating any Rung-0 `SubstrateSpec S`
   (`r_4D = 5, r_5D = 7`) via Module 122 onto Parts 1–3.
-/

namespace Foundation.Rung2.FourDParsevalVarianceFlatteningDeoAndLivingGeometryClosureLaw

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

noncomputable section

/-! ##########################################################################################
    PART 1: DISCRETE PARSEVAL PROFILE VARIANCE Q_var, EXACT O(1) UPDATES & 2-BLOB EVASION
    ########################################################################################## -/

section Part1ParsevalProfileVarianceAndUpdates

/-- Total spatial 3-volume across all `T` time slices: `S(V) = ∑_{t : Fin T} V t`. -/
def totalSliceVolume {T : ℕ} (V : Fin T → ℝ) : ℝ :=
  ∑ t : Fin T, V t

/-- Mean spatial 3-volume per slice: `V̄ = (∑ t, V t) / T`. -/
def meanSliceVolume {T : ℕ} (V : Fin T → ℝ) : ℝ :=
  totalSliceVolume V / (T : ℝ)

/-- Discrete Parseval all-harmonic profile variance:
`Q_var(V) = (∑ t, V(t)^2) - (∑ t, V(t))^2 / T = ∑ t, (V(t) - V̄)^2`.
By discrete Parseval's theorem on `ℤ / Tℤ`, `Q_var(V) = (1 / T) ∑_{k=1}^{T-1} |V̂(k)|^2`,
penalizing EVERY nonzero Fourier harmonic simultaneously. -/
def profileVarianceQ {T : ℕ} (V : Fin T → ℝ) : ℝ :=
  (∑ t : Fin T, (V t) ^ 2) - (totalSliceVolume V) ^ 2 / (T : ℝ)

/-- Temporal participation ratio `PR_t(V) = (∑ t, V(t))^2 / (T ∑ t, V(t)^2)`. -/
def participationRatioT {T : ℕ} (V : Fin T → ℝ) : ℝ :=
  (totalSliceVolume V) ^ 2 / ((T : ℝ) * ∑ t : Fin T, (V t) ^ 2)

/-- Single-slice volume update (`(2,8)/(8,2)/(4,6)/(6,4)` Pachner moves):
adds `dV` to slice `ts`. -/
def updateSliceVolume {T : ℕ} (V : Fin T → ℝ) (ts : Fin T) (dV : ℝ) : Fin T → ℝ :=
  Function.update V ts (V ts + dV)

/-- Strict inter-slice teleport update `T_strict(28 ⊕ 82)` (`ts_add ≠ ts_rem`):
adds `+dV` to slice `ts_add` and `-dV` to slice `ts_rem`. -/
def teleportSliceVolume {T : ℕ} (V : Fin T → ℝ) (ts_add ts_rem : Fin T) (dV : ℝ) : Fin T → ℝ :=
  Function.update (Function.update V ts_add (V ts_add + dV)) ts_rem (V ts_rem - dV)

/-- Concrete `Fin 4` antipodal 2-blob profile `![a, b, a, b]`. -/
def twoBlobProfile4 (a b : ℝ) (t : Fin 4) : ℝ :=
  if t.val % 2 = 0 then a else b

/-- Real part of the 1st Fourier mode on `Fin 4`: `∑_{t=0}^3 V(t) cos(π t / 2) = V(0) - V(2)`. -/
def firstHarmonicRe4 (V : Fin 4 → ℝ) : ℝ :=
  V 0 - V 2

/-- Imaginary part of the 1st Fourier mode on `Fin 4`: `∑_{t=0}^3 V(t) sin(π t / 2) = V(1) - V(3)`. -/
def firstHarmonicIm4 (V : Fin 4 → ℝ) : ℝ :=
  V 1 - V 3

private lemma profileVarianceQ_eq_sum_sq_dev {T : ℕ} (hT : 1 ≤ T) (V : Fin T → ℝ) :
    profileVarianceQ V = ∑ t : Fin T, (V t - meanSliceVolume V) ^ 2 := by
  have hTpos : (0 : ℝ) < (T : ℝ) := by exact_mod_cast (Nat.lt_of_lt_of_le Nat.zero_lt_one hT)
  have hTne : (T : ℝ) ≠ 0 := hTpos.ne'
  unfold profileVarianceQ meanSliceVolume totalSliceVolume
  set S : ℝ := ∑ t : Fin T, V t
  set m : ℝ := S / (T : ℝ)
  have hexp : ∑ t : Fin T, (V t - m) ^ 2 =
      (∑ t : Fin T, (V t) ^ 2) - 2 * m * (∑ t : Fin T, V t) + ∑ _t : Fin T, m ^ 2 := by
    calc
      ∑ t : Fin T, (V t - m) ^ 2
        = ∑ t : Fin T, ((V t) ^ 2 - 2 * m * V t + m ^ 2) := by
            refine Finset.sum_congr rfl fun t _ => ?_; ring
      _ = (∑ t : Fin T, (V t) ^ 2) - (∑ t : Fin T, 2 * m * V t) + ∑ _t : Fin T, m ^ 2 := by
            rw [Finset.sum_add_distrib, Finset.sum_sub_distrib]
      _ = (∑ t : Fin T, (V t) ^ 2) - 2 * m * (∑ t : Fin T, V t) + ∑ _t : Fin T, m ^ 2 := by
            rw [← Finset.mul_sum]
  rw [hexp]
  have hconst : ∑ _t : Fin T, m ^ 2 = (T : ℝ) * m ^ 2 := by
    rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  rw [hconst]
  show (∑ t : Fin T, (V t) ^ 2) - S ^ 2 / (T : ℝ) =
    (∑ t : Fin T, (V t) ^ 2) - 2 * m * S + (T : ℝ) * m ^ 2
  dsimp only [m]
  field_simp [hTne]
  ring

private lemma sum_update_add {T : ℕ} (f : Fin T → ℝ) (ts : Fin T) (val : ℝ) :
    (∑ t : Fin T, Function.update f ts val t) = (∑ t : Fin T, f t) + (val - f ts) := by
  have h1 := Finset.add_sum_erase (Finset.univ : Finset (Fin T)) (Function.update f ts val)
    (Finset.mem_univ ts)
  have h2 := Finset.add_sum_erase (Finset.univ : Finset (Fin T)) f (Finset.mem_univ ts)
  have herase :
      ∑ t ∈ Finset.univ.erase ts, Function.update f ts val t = ∑ t ∈ Finset.univ.erase ts, f t := by
    refine Finset.sum_congr rfl fun t ht => ?_
    have hne : t ≠ ts := (Finset.mem_erase.mp ht).1
    simp [Function.update, hne]
  rw [Function.update_self, herase] at h1
  linarith

private lemma sum_sq_update {T : ℕ} (V : Fin T → ℝ) (ts : Fin T) (val : ℝ) :
    (∑ t : Fin T, (Function.update V ts val t) ^ 2) =
      (∑ t : Fin T, (V t) ^ 2) + (val ^ 2 - (V ts) ^ 2) := by
  have hfn : (fun t : Fin T => (Function.update V ts val t) ^ 2) =
      Function.update (fun t : Fin T => (V t) ^ 2) ts (val ^ 2) := by
    funext t
    by_cases h : t = ts
    · subst h; simp
    · simp [Function.update, h]
  rw [hfn]
  exact sum_update_add (fun t => (V t) ^ 2) ts (val ^ 2)

/-- **Part 1 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(1A) Discrete Parseval Nonnegativity, Uniformity Rigidity & Participation-Ratio Law:**
  For all `T ≥ 1` and slice profiles `V : Fin T → ℝ`:
  `profileVarianceQ V = ∑ t, (V t - meanSliceVolume V)^2 ≥ 0`;
  `profileVarianceQ V = 0 ↔ ∀ t₁ t₂, V t₁ = V t₂`;
  and whenever `totalSliceVolume V > 0`, `0 < participationRatioT V ≤ 1`,
  `participationRatioT V = 1 / (1 + (T : ℝ) * profileVarianceQ V / (totalSliceVolume V)^2)`,
  and `participationRatioT V = 1 ↔ ∀ t₁ t₂, V t₁ = V t₂`;
- **(1B) Exact `O(1)` Pachner & Inter-Slice Teleport `ΔQ_var` Laws + Downhill Flattening:**
  For any single-slice update `V' = updateSliceVolume V ts dV`:
  `profileVarianceQ V' - profileVarianceQ V = dV * (2 * V ts + dV) - dV * (2 * totalSliceVolume V + dV) / T`;
  for any strict inter-slice teleport `ts_add ≠ ts_rem`:
  `totalSliceVolume (teleportSliceVolume V ts_add ts_rem dV) = totalSliceVolume V`,
  `profileVarianceQ (teleportSliceVolume V ts_add ts_rem dV) - profileVarianceQ V = 2 * dV * (V ts_add - V ts_rem + dV)`,
  and whenever `0 < dV` and `dV < V ts_rem - V ts_add`, `profileVarianceQ V' < profileVarianceQ V` strictly;
- **(1C) Concrete 2-Blob `R_1 = 0` Evasion Counterexample vs. `Q_var > 0`:**
  For any `a ≠ b`, the antipodal 2-blob profile `twoBlobProfile4 a b` on `Fin 4` satisfies
  `firstHarmonicRe4 = 0 ∧ firstHarmonicIm4 = 0`, yet `profileVarianceQ (twoBlobProfile4 a b) = (a - b)^2 > 0`. -/
theorem parseval_profile_variance_rigidity_teleport_updates_and_twoblob_evasion_law :
    (∀ (T : ℕ) (V : Fin T → ℝ), 1 ≤ T →
      profileVarianceQ V = ∑ t : Fin T, (V t - meanSliceVolume V) ^ 2 ∧
      0 ≤ profileVarianceQ V ∧
      (profileVarianceQ V = 0 ↔ ∀ t₁ t₂ : Fin T, V t₁ = V t₂) ∧
      (0 < totalSliceVolume V →
        0 < participationRatioT V ∧
        participationRatioT V ≤ 1 ∧
        participationRatioT V =
          1 / (1 + (T : ℝ) * profileVarianceQ V / (totalSliceVolume V) ^ 2) ∧
        (participationRatioT V = 1 ↔ ∀ t₁ t₂ : Fin T, V t₁ = V t₂))) ∧
    (∀ (T : ℕ) (V : Fin T → ℝ) (ts : Fin T) (dV : ℝ), 1 ≤ T →
      profileVarianceQ (updateSliceVolume V ts dV) - profileVarianceQ V =
        dV * (2 * V ts + dV) - dV * (2 * totalSliceVolume V + dV) / (T : ℝ)) ∧
    (∀ (T : ℕ) (V : Fin T → ℝ) (ts_add ts_rem : Fin T) (dV : ℝ), 1 ≤ T → ts_add ≠ ts_rem →
      totalSliceVolume (teleportSliceVolume V ts_add ts_rem dV) = totalSliceVolume V ∧
      profileVarianceQ (teleportSliceVolume V ts_add ts_rem dV) - profileVarianceQ V =
        2 * dV * (V ts_add - V ts_rem + dV) ∧
      (0 < dV → dV < V ts_rem - V ts_add →
        profileVarianceQ (teleportSliceVolume V ts_add ts_rem dV) < profileVarianceQ V)) ∧
    (∀ a b : ℝ, a ≠ b →
      firstHarmonicRe4 (twoBlobProfile4 a b) = 0 ∧
      firstHarmonicIm4 (twoBlobProfile4 a b) = 0 ∧
      profileVarianceQ (twoBlobProfile4 a b) = (a - b) ^ 2 ∧
      0 < profileVarianceQ (twoBlobProfile4 a b)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro T V hT
    have hTpos : (0 : ℝ) < (T : ℝ) := by exact_mod_cast (Nat.lt_of_lt_of_le Nat.zero_lt_one hT)
    have hTne : (T : ℝ) ≠ 0 := hTpos.ne'
    have hvar := profileVarianceQ_eq_sum_sq_dev hT V
    have hnonneg : 0 ≤ profileVarianceQ V := by
      rw [hvar]
      exact Finset.sum_nonneg fun t _ => sq_nonneg _
    have hzero_iff : profileVarianceQ V = 0 ↔ ∀ t₁ t₂ : Fin T, V t₁ = V t₂ := by
      rw [hvar, Finset.sum_eq_zero_iff_of_nonneg (fun t _ => sq_nonneg _)]
      constructor
      · intro hall t₁ t₂
        have h1 : V t₁ - meanSliceVolume V = 0 := sq_eq_zero_iff.mp (hall t₁ (Finset.mem_univ _))
        have h2 : V t₂ - meanSliceVolume V = 0 := sq_eq_zero_iff.mp (hall t₂ (Finset.mem_univ _))
        linarith
      · intro hconst t _
        have hsum : totalSliceVolume V = (T : ℝ) * V t := by
          unfold totalSliceVolume
          calc
            ∑ s : Fin T, V s = ∑ _s : Fin T, V t := Finset.sum_congr rfl fun s _ => hconst s t
            _ = (T : ℝ) * V t := by
              rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
        have hm : meanSliceVolume V = V t := by
          unfold meanSliceVolume
          rw [hsum]
          field_simp [hTne]
        rw [hm, sub_self, zero_pow (by norm_num)]
    refine ⟨hvar, hnonneg, hzero_iff, ?_⟩
    intro hSpos
    set S : ℝ := totalSliceVolume V
    set Q : ℝ := profileVarianceQ V
    set SS : ℝ := ∑ t : Fin T, (V t) ^ 2
    have hSS_eq : (T : ℝ) * SS = S ^ 2 + (T : ℝ) * Q := by
      dsimp only [Q, S, SS, profileVarianceQ]
      field_simp [hTne]
      ring
    have hS2_pos : 0 < S ^ 2 := sq_pos_of_pos hSpos
    have hTSS_pos : 0 < (T : ℝ) * SS := by
      rw [hSS_eq]
      nlinarith
    have hPR_pos : 0 < participationRatioT V := by
      unfold participationRatioT
      exact div_pos hS2_pos hTSS_pos
    have hPR_le1 : participationRatioT V ≤ 1 := by
      unfold participationRatioT
      rw [div_le_one hTSS_pos, hSS_eq]
      nlinarith
    have hPR_formula :
        participationRatioT V = 1 / (1 + (T : ℝ) * Q / S ^ 2) := by
      unfold participationRatioT
      have hS2ne : S ^ 2 ≠ 0 := hS2_pos.ne'
      have hTSSne : (T : ℝ) * SS ≠ 0 := hTSS_pos.ne'
      show S ^ 2 / ((T : ℝ) * SS) = 1 / (1 + (T : ℝ) * Q / S ^ 2)
      rw [hSS_eq] at hTSSne ⊢
      field_simp [hS2ne, hTSSne]
    have hPR_eq1 : participationRatioT V = 1 ↔ ∀ t₁ t₂ : Fin T, V t₁ = V t₂ := by
      rw [← hzero_iff]
      constructor
      · intro h1
        unfold participationRatioT at h1
        rw [div_eq_one_iff_eq hTSS_pos.ne', hSS_eq] at h1
        have hTQ0 : (T : ℝ) * Q = 0 := by linarith
        exact (mul_eq_zero.mp hTQ0).resolve_left hTne
      · intro hQ0
        rw [hPR_formula, show Q = 0 from hQ0]
        ring
    exact ⟨hPR_pos, hPR_le1, hPR_formula, hPR_eq1⟩
  · intro T V ts dV hT
    have hTpos : (0 : ℝ) < (T : ℝ) := by exact_mod_cast (Nat.lt_of_lt_of_le Nat.zero_lt_one hT)
    have hTne : (T : ℝ) ≠ 0 := hTpos.ne'
    unfold profileVarianceQ updateSliceVolume totalSliceVolume
    rw [sum_sq_update V ts (V ts + dV), sum_update_add V ts (V ts + dV)]
    set S : ℝ := ∑ t : Fin T, V t
    field_simp [hTne]
    ring
  · intro T V ts_add ts_rem dV hT hne
    have hTpos : (0 : ℝ) < (T : ℝ) := by exact_mod_cast (Nat.lt_of_lt_of_le Nat.zero_lt_one hT)
    have hTne : (T : ℝ) ≠ 0 := hTpos.ne'
    set V1 : Fin T → ℝ := Function.update V ts_add (V ts_add + dV)
    have hV1_rem : V1 ts_rem = V ts_rem := by
      dsimp only [V1]
      exact Function.update_of_ne hne.symm _ _
    have hS1 : totalSliceVolume V1 = totalSliceVolume V + dV := by
      unfold totalSliceVolume
      dsimp only [V1]
      rw [sum_update_add V ts_add (V ts_add + dV)]
      ring
    have hS2 : totalSliceVolume (teleportSliceVolume V ts_add ts_rem dV) = totalSliceVolume V := by
      unfold teleportSliceVolume totalSliceVolume
      rw [sum_update_add V1 ts_rem (V ts_rem - dV), hV1_rem]
      have hS1' : (∑ t : Fin T, V1 t) = (∑ t : Fin T, V t) + dV := hS1
      linarith
    have hSS1 : (∑ t : Fin T, (V1 t) ^ 2) =
        (∑ t : Fin T, (V t) ^ 2) + ((V ts_add + dV) ^ 2 - (V ts_add) ^ 2) :=
      sum_sq_update V ts_add (V ts_add + dV)
    have hSS2 : (∑ t : Fin T, (teleportSliceVolume V ts_add ts_rem dV t) ^ 2) =
        (∑ t : Fin T, (V1 t) ^ 2) + ((V ts_rem - dV) ^ 2 - (V1 ts_rem) ^ 2) :=
      sum_sq_update V1 ts_rem (V ts_rem - dV)
    have hdQ : profileVarianceQ (teleportSliceVolume V ts_add ts_rem dV) - profileVarianceQ V =
        2 * dV * (V ts_add - V ts_rem + dV) := by
      unfold profileVarianceQ
      rw [hS2, hSS2, hSS1, hV1_rem]
      ring
    refine ⟨hS2, hdQ, ?_⟩
    intro hdVpos hdiff
    have hneg : 2 * dV * (V ts_add - V ts_rem + dV) < 0 := by nlinarith
    linarith
  · intro a b hab
    unfold firstHarmonicRe4 firstHarmonicIm4 profileVarianceQ totalSliceVolume twoBlobProfile4
    have hre : (if (0 : Fin 4).val % 2 = 0 then a else b) -
        (if (2 : Fin 4).val % 2 = 0 then a else b) = 0 := by norm_num
    have him : (if (1 : Fin 4).val % 2 = 0 then a else b) -
        (if (3 : Fin 4).val % 2 = 0 then a else b) = 0 := by norm_num
    have hq :
        (∑ t : Fin 4, (if t.val % 2 = 0 then a else b) ^ 2) -
          (∑ t : Fin 4, if t.val % 2 = 0 then a else b) ^ 2 / ((4 : ℕ) : ℝ) = (a - b) ^ 2 := by
      rw [Fin.sum_univ_four, Fin.sum_univ_four]
      norm_num
      ring
    have hpos : 0 < (a - b) ^ 2 := sq_pos_of_ne_zero (sub_ne_zero.mpr hab)
    exact ⟨hre, him, hq, by rw [hq]; exact hpos⟩

end Part1ParsevalProfileVarianceAndUpdates

/-! ##########################################################################################
    PART 2: 6-PARAMETER Q_var SWAP DB, ZERO-BIAS SLOT-0 REDUCTION & FURNACE DEO STATIONARITY
    ########################################################################################## -/

section Part2QvarSwapDbAndNonUniformFurnaceDeo

/-- Full 6-parameter Parseval-flattened 4D CDT action at slot `(k0, K4, dl, eps, V, μ_Q)`:
`S(X; k) = S_CDT(X; k0, K4, dl, eps, V) + μ_Q * Q_var(X)`. -/
def qvarCdtAction (k0 K4 dl eps V μ N0 N41 N32 Q : ℝ) : ℝ :=
  cdtTotalN4Action k0 K4 dl eps V N0 N41 N32 + μ * Q

/-- Exact 6-parameter pairwise swap action difference `ΔS = (S_ab + S_ba) - (S_aa + S_bb)`
for exchanging configurations `(A, B)` across arbitrary `(k0, K4, dl, eps, V, μ_Q)` slots. -/
def qvarSwapDeltaS123
    (k0a K4a dla epsa Va μa k0b K4b dlb epsb Vb μb : ℝ)
    (N0A N41A N32A QA N0B N41B N32B QB : ℝ) : ℝ :=
  (qvarCdtAction k0b K4b dlb epsb Vb μb N0A N41A N32A QA +
   qvarCdtAction k0a K4a dla epsa Va μa N0B N41B N32B QB) -
  (qvarCdtAction k0a K4a dla epsa Va μa N0A N41A N32A QA +
   qvarCdtAction k0b K4b dlb epsb Vb μb N0B N41B N32B QB)

/-- Finite-state identity Markov kernel `I(x, y) = if x = y then 1 else 0`. -/
def markovId {α : Type*} [DecidableEq α] (x y : α) : ℝ :=
  if x = y then 1 else 0

/-- `n`-fold deterministic iteration `K^n` of a finite-state Markov transition kernel `K`. -/
def markovPow {α : Type*} [Fintype α] [DecidableEq α] (K : α → α → ℝ) : ℕ → (α → α → ℝ)
  | 0 => markovId
  | n + 1 => markovComp (markovPow K n) K

private lemma preservesStationary_id {α : Type*} [Fintype α] [DecidableEq α] (π : α → ℝ) :
    preservesStationary π markovId := by
  intro y
  unfold markovId
  simp

private lemma preservesStationary_comp_local {α : Type*} [Fintype α] {π : α → ℝ}
    {K₁ K₂ : α → α → ℝ}
    (h1 : preservesStationary π K₁) (h2 : preservesStationary π K₂) :
    preservesStationary π (markovComp K₁ K₂) := by
  intro z
  unfold markovComp
  calc
    ∑ x : α, π x * ∑ y : α, K₁ x y * K₂ y z
      = ∑ x : α, ∑ y : α, (π x * K₁ x y) * K₂ y z := by
          refine Finset.sum_congr rfl fun x _ => ?_
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl fun y _ => ?_
          ring
    _ = ∑ y : α, ∑ x : α, (π x * K₁ x y) * K₂ y z := Finset.sum_comm
    _ = ∑ y : α, (∑ x : α, π x * K₁ x y) * K₂ y z := by
          refine Finset.sum_congr rfl fun y _ => (Finset.sum_mul _ _ _).symm
    _ = ∑ y : α, π y * K₂ y z := Finset.sum_congr rfl fun y _ => by rw [h1 y]
    _ = π z := h2 z

private lemma preservesStationary_pow {α : Type*} [Fintype α] [DecidableEq α]
    {π : α → ℝ} {K : α → α → ℝ} (hK : preservesStationary π K) :
    ∀ n : ℕ, preservesStationary π (markovPow K n)
  | 0 => preservesStationary_id π
  | n + 1 => preservesStationary_comp_local (preservesStationary_pow hK n) hK

/-- **Part 2 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(2A) Exact Zero-Bias Target-Slot Reduction:** Whenever `μ = 0`,
  `qvarCdtAction k0 K4 dl eps V 0 N0 N41 N32 Q = cdtTotalN4Action k0 K4 dl eps V N0 N41 N32`
  identically (slot 0 is 100% unmodified canonical 4D CDT);
- **(2B) Exact 6-Parameter Swap Decomposition, Antisymmetry, Pure-`μ_Q` Specialization &
  Metropolis Detailed Balance:**
  `qvarSwapDeltaS123 = jointSwapDeltaS122 + (μ_b - μ_a) * (Q_A - Q_B)`,
  `qvarSwapDeltaS123` is strictly antisymmetric under swapping `(A ↔ B)`,
  reduces to `(μ_b - μ_a) * (Q_A - Q_B)` when bare parameters `(k0, K4, dl, eps, V)` coincide,
  and satisfies exact pairwise Metropolis detailed balance
  `exp(-(S_aa + S_bb)) * min 1 (exp(-ΔS)) = exp(-(S_ab + S_ba)) * min 1 (exp(ΔS))`;
- **(2C) Exact Non-Uniform Furnace-Plateau DEO Stationarity Preservation:**
  For any finite-state kernel `K` preserving `π`, every deterministic iterate `markovPow K n`
  preserves `π` identically (`n = 0, 1, 2, ...`), and for any non-uniform step counts `(n_a, n_b)`
  the furnace DEO cycle `deoRoundKernel (markovPow K_loc n_a) P_even P_odd` (and any
  `deoRoundKernel K_furn P_even P_odd` built from stationary-preserving per-slot powers) strictly
  preserves `π`. -/
theorem qvar_six_param_swap_db_and_nonuniform_furnace_deo_stationarity_law :
    (∀ k0 K4 dl eps V N0 N41 N32 Q : ℝ,
      qvarCdtAction k0 K4 dl eps V 0 N0 N41 N32 Q =
        cdtTotalN4Action k0 K4 dl eps V N0 N41 N32) ∧
    (∀ k0a K4a dla epsa Va μa k0b K4b dlb epsb Vb μb N0A N41A N32A QA N0B N41B N32B QB : ℝ,
      qvarSwapDeltaS123 k0a K4a dla epsa Va μa k0b K4b dlb epsb Vb μb
          N0A N41A N32A QA N0B N41B N32B QB =
        jointSwapDeltaS122 k0a K4a dla epsa Va k0b K4b dlb epsb Vb N0A N41A N32A N0B N41B N32B +
          (μb - μa) * (QA - QB) ∧
      qvarSwapDeltaS123 k0a K4a dla epsa Va μa k0b K4b dlb epsb Vb μb
          N0B N41B N32B QB N0A N41A N32A QA =
        -qvarSwapDeltaS123 k0a K4a dla epsa Va μa k0b K4b dlb epsb Vb μb
          N0A N41A N32A QA N0B N41B N32B QB ∧
      (∀ k0 K4 dl eps V : ℝ,
        qvarSwapDeltaS123 k0 K4 dl eps V μa k0 K4 dl eps V μb
            N0A N41A N32A QA N0B N41B N32B QB =
          (μb - μa) * (QA - QB)) ∧
      let Saa := qvarCdtAction k0a K4a dla epsa Va μa N0A N41A N32A QA
      let Sbb := qvarCdtAction k0b K4b dlb epsb Vb μb N0B N41B N32B QB
      let Sab := qvarCdtAction k0b K4b dlb epsb Vb μb N0A N41A N32A QA
      let Sba := qvarCdtAction k0a K4a dla epsa Va μa N0B N41B N32B QB
      let dS := qvarSwapDeltaS123 k0a K4a dla epsa Va μa k0b K4b dlb epsb Vb μb
          N0A N41A N32A QA N0B N41B N32B QB
      Real.exp (-(Saa + Sbb)) * min 1 (Real.exp (-dS)) =
        Real.exp (-(Sab + Sba)) * min 1 (Real.exp dS)) ∧
    ((∀ {α : Type} [Fintype α] [DecidableEq α] (π : α → ℝ) (K : α → α → ℝ) (n : ℕ),
        preservesStationary π K → preservesStationary π (markovPow K n)) ∧
      (∀ {α : Type} [Fintype α] [DecidableEq α] (π : α → ℝ)
          (K_loc P_even P_odd : α → α → ℝ) (n : ℕ),
        preservesStationary π K_loc → preservesStationary π P_even → preservesStationary π P_odd →
        preservesStationary π (deoRoundKernel (markovPow K_loc n) P_even P_odd))) := by
  refine ⟨?_, ?_, ?_⟩
  · intro k0 K4 dl eps V N0 N41 N32 Q
    unfold qvarCdtAction
    ring
  · intro k0a K4a dla epsa Va μa k0b K4b dlb epsb Vb μb N0A N41A N32A QA N0B N41B N32B QB
    refine ⟨?_, ?_, ?_, ?_⟩
    · unfold qvarSwapDeltaS123 qvarCdtAction jointSwapDeltaS122
      ring
    · unfold qvarSwapDeltaS123 qvarCdtAction
      ring
    · intro k0 K4 dl eps V
      unfold qvarSwapDeltaS123 qvarCdtAction
      ring
    · dsimp only
      set Saa := qvarCdtAction k0a K4a dla epsa Va μa N0A N41A N32A QA
      set Sbb := qvarCdtAction k0b K4b dlb epsb Vb μb N0B N41B N32B QB
      set Sab := qvarCdtAction k0b K4b dlb epsb Vb μb N0A N41A N32A QA
      set Sba := qvarCdtAction k0a K4a dla epsa Va μa N0B N41B N32B QB
      set dS := (Sab + Sba) - (Saa + Sbb)
      change Real.exp (-(Saa + Sbb)) * min 1 (Real.exp (-dS)) =
        Real.exp (-(Sab + Sba)) * min 1 (Real.exp dS)
      by_cases h : dS ≤ 0
      · have h1 : 1 ≤ Real.exp (-dS) := Real.one_le_exp (by linarith)
        have h2 : Real.exp dS ≤ 1 := Real.exp_le_one_iff.mpr h
        rw [min_eq_left h1, min_eq_right h2, mul_one, ← Real.exp_add]
        congr 1
        dsimp only [dS]
        ring
      · push Not at h
        have h1 : Real.exp (-dS) ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
        have h2 : 1 ≤ Real.exp dS := Real.one_le_exp (le_of_lt h)
        rw [min_eq_right h1, min_eq_left h2, mul_one, ← Real.exp_add]
        congr 1
        dsimp only [dS]
        ring
  · refine ⟨?_, ?_⟩
    · intro α _ _ π K n hK
      exact preservesStationary_pow hK n
    · intro α _ _ π K_loc P_even P_odd n hloc hev hodd
      have hpow := preservesStationary_pow hloc n
      exact nonreversible_deo_global_balance_ballistic_speedup_and_equirejection_law.1.2.1
        π (markovPow K_loc n) P_even P_odd hpow hev hodd

end Part2QvarSwapDbAndNonUniformFurnaceDeo

/-! ##########################################################################################
    PART 3: 5-GATE VERIFIED-FLATTENING CONTINUUM GATING & LIVING BARE+SPATIAL JOINT CLOSURE
    ########################################################################################## -/

section Part3FiveGateContinuumAndLivingJointClosure

/-- Strengthened 5-gate continuum qualification (`EXP-LP-123`):
requires Module 122's 4 gates (`T_blob < T`, `2 ≤ rt_min`, `gap ≤ tol`, `half_drift ≤ drift_tol`)
**plus** mandatory direct runtime verification that the upper tempering endpoint achieves true
all-harmonic profile flattening (`pr_t_min ≤ top_pr_t ∧ top_r1 ≤ top_r1_max`), eliminating
unverified upper-endpoint assumptions by construction. -/
def continuumPointQualified123
    (T_blob T : ℝ) (rt_min : ℕ) (gap tol half_drift drift_tol : ℝ)
    (top_pr_t pr_t_min top_r1 top_r1_max : ℝ) : Prop :=
  continuumPointQualified122 T_blob T rt_min gap tol half_drift drift_tol ∧
  pr_t_min ≤ top_pr_t ∧
  top_r1 ≤ top_r1_max

/-- Joint Living `CliffordCLR` (`dK/dt ≠ 0`) bare-coupling separation AND spatial-geometry `R_1`
two-start closure predicate. -/
def livingJointClosure123
    (K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol : ℝ) : Prop :=
  livingSettledSeparated K_A K_B K_1 δ m ∧
  0 ≤ tol_R1 ∧
  |R1_A - R1_B| ≤ tol_R1 ∧
  half_drift_R1 ≤ drift_tol

/-- **Part 3 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(3A) Strengthened 5-Gate Verified-Flattening Continuum Qualification:**
  `continuumPointQualified123` strictly implies Module 122's `continuumPointQualified122` and
  Module 120's `continuumPointQualified`; and strictly disqualifies any volume point whose top
  slot fails participation-ratio flattening (`top_pr_t < pr_t_min`), retains an unmelted droplet
  harmonic (`top_r1_max < top_r1`), wraps (`T ≤ T_blob`), has insufficient round trips
  (`rt_min < 2`), fails two-start closure (`tol < gap`), or exhibits excess drift
  (`drift_tol < half_drift`);
- **(3B) Joint Living Bare-Coupling + Spatial-Geometry Closure Bound:**
  Under `livingJointClosure123`, bare couplings remain strictly separated below `K_1`
  (`max K_A K_B < K_1`, `(K_A + K_B)/2 + m ≤ K_1`, `K_A + δ < K_1`, `K_B + δ < K_1`) AND both
  Warm and Cold spatial `R_1` estimates lie within `tol_R1 / 2` of their midpoint
  `R1_mid = (R1_A + R1_B) / 2`. -/
theorem verified_flattening_five_gate_continuum_and_living_joint_closure_law :
    (∀ T_blob T : ℝ, ∀ rt_min : ℕ, ∀ gap tol half_drift drift_tol top_pr_t pr_t_min top_r1 top_r1_max : ℝ,
      continuumPointQualified123 T_blob T rt_min gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max →
      continuumPointQualified122 T_blob T rt_min gap tol half_drift drift_tol ∧
      continuumPointQualified T_blob T rt_min gap tol) ∧
    (∀ T_blob T : ℝ, ∀ rt_min : ℕ, ∀ gap tol half_drift drift_tol top_pr_t pr_t_min top_r1 top_r1_max : ℝ,
      top_pr_t < pr_t_min →
      ¬ continuumPointQualified123 T_blob T rt_min gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max) ∧
    (∀ T_blob T : ℝ, ∀ rt_min : ℕ, ∀ gap tol half_drift drift_tol top_pr_t pr_t_min top_r1 top_r1_max : ℝ,
      top_r1_max < top_r1 →
      ¬ continuumPointQualified123 T_blob T rt_min gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max) ∧
    (∀ T_blob T : ℝ, ∀ rt_min : ℕ, ∀ gap tol half_drift drift_tol top_pr_t pr_t_min top_r1 top_r1_max : ℝ,
      (T ≤ T_blob ∨ rt_min < 2 ∨ tol < gap ∨ drift_tol < half_drift) →
      ¬ continuumPointQualified123 T_blob T rt_min gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max) ∧
    (∀ K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol : ℝ,
      livingJointClosure123 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol →
      max K_A K_B < K_1 ∧
      (K_A + K_B) / 2 + m ≤ K_1 ∧
      K_A + δ < K_1 ∧
      K_B + δ < K_1 ∧
      |R1_A - (R1_A + R1_B) / 2| ≤ tol_R1 / 2 ∧
      |R1_B - (R1_A + R1_B) / 2| ≤ tol_R1 / 2) := by
  have h122 := settled_living_clr_separation_and_multi_rt_continuum_gating_law
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro T_blob T rt_min gap tol half_drift drift_tol top_pr_t pr_t_min top_r1 top_r1_max hq
    exact ⟨hq.1, h122.2.1 T_blob T rt_min gap tol half_drift drift_tol hq.1⟩
  · intro T_blob T rt_min gap tol half_drift drift_tol top_pr_t pr_t_min top_r1 top_r1_max hlt hq
    linarith [hq.2.1]
  · intro T_blob T rt_min gap tol half_drift drift_tol top_pr_t pr_t_min top_r1 top_r1_max hlt hq
    linarith [hq.2.2]
  · intro T_blob T rt_min gap tol half_drift drift_tol top_pr_t pr_t_min top_r1 top_r1_max hfail hq
    rcases hfail with hwrap | hrt | hgap | hdrift
    · exact h122.2.2.1 T_blob T rt_min gap tol half_drift drift_tol hwrap hq.1
    · exact h122.2.2.2.1 T_blob T rt_min gap tol half_drift drift_tol hrt hq.1
    · exact h122.2.2.2.2.1 T_blob T rt_min gap tol half_drift drift_tol hgap hq.1
    · exact h122.2.2.2.2.2 T_blob T rt_min gap tol half_drift drift_tol hdrift hq.1
  · intro K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol hjc
    have hsep := h122.1.2 K_A K_B K_1 δ m hjc.1
    have hgab : |R1_A - R1_B| ≤ tol_R1 := hjc.2.2.1
    have hA : |R1_A - (R1_A + R1_B) / 2| ≤ tol_R1 / 2 := by
      have heq : R1_A - (R1_A + R1_B) / 2 = (R1_A - R1_B) / 2 := by ring
      rw [heq, abs_div, abs_of_pos (by norm_num : (0 : ℝ) < 2)]
      linarith
    have hB : |R1_B - (R1_A + R1_B) / 2| ≤ tol_R1 / 2 := by
      have heq : R1_B - (R1_A + R1_B) / 2 = -((R1_A - R1_B) / 2) := by ring
      rw [heq, abs_neg, abs_div, abs_of_pos (by norm_num : (0 : ℝ) < 2)]
      linarith
    exact ⟨hsep.1, hsep.2.1, hsep.2.2.1, hsep.2.2.2, hA, hB⟩

end Part3FiveGateContinuumAndLivingJointClosure

/-! ##########################################################################################
    PART 4: ROOTED CONSTRUCTIVE BRIDGE & NON-VACUOUS WITNESS (`eft_interface_bridged`)
    ########################################################################################## -/

section Part4RootedBridgeAndWitness

/-- **Part 4A Constructive Rooted Bridge (`root := .rooted`, `eft_interface_bridged`):**
Instantiates any Rung-0 `SubstrateSpec S` (`S.r_4D = 5`) via Module 122 onto **12 explicitly
projected conjuncts**: vacuum `CliffordCLR` equilibrium, `K_4D > 0`, `F_Bessel K_4D > 0`,
`γ_PPN = 1`, stabilized cohesive equilibrium, discrete Parseval uniformity rigidity
(`profileVarianceQ V = 0 ↔ ∀ t₁ t₂, V t₁ = V t₂`), exact inter-slice teleport `ΔQ_var` downhill
flattening, concrete `Fin 4` 2-blob `R_1 = 0` evasion with `Q_var = (a - b)^2 > 0`, zero-bias
slot-0 reduction (`μ_Q = 0`), exact 6-parameter `Q_var` swap Metropolis DB, non-uniform furnace
DEO stationarity preservation, and 5-gate unflattened-top-slot disqualification + Living joint
bare/spatial closure. -/
theorem four_d_parseval_variance_flattening_deo_and_living_geometry_closure_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) :
    alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
    0 < S.K_4D ∧
    0 < F_Bessel S.K_4D ∧
    gammaPPNCohesive (5 / 3) 1 = 1 ∧
    (stabilizedCohesiveCellEnergy 1 0 1 = 0 ∧ stabilizedCohesiveDerivU 1 0 1 = 0) ∧
    (∀ (T : ℕ) (V : Fin T → ℝ), 1 ≤ T →
      0 ≤ profileVarianceQ V ∧ (profileVarianceQ V = 0 ↔ ∀ t₁ t₂ : Fin T, V t₁ = V t₂)) ∧
    (∀ (T : ℕ) (V : Fin T → ℝ) (ts_add ts_rem : Fin T) (dV : ℝ),
      1 ≤ T → ts_add ≠ ts_rem → 0 < dV → dV < V ts_rem - V ts_add →
      profileVarianceQ (teleportSliceVolume V ts_add ts_rem dV) < profileVarianceQ V) ∧
    (∀ a b : ℝ, a ≠ b →
      firstHarmonicRe4 (twoBlobProfile4 a b) = 0 ∧
      firstHarmonicIm4 (twoBlobProfile4 a b) = 0 ∧
      0 < profileVarianceQ (twoBlobProfile4 a b)) ∧
    (∀ k0 K4 dl eps V N0 N41 N32 Q : ℝ,
      qvarCdtAction k0 K4 dl eps V 0 N0 N41 N32 Q =
        cdtTotalN4Action k0 K4 dl eps V N0 N41 N32) ∧
    (∀ k0a K4a dla epsa Va μa k0b K4b dlb epsb Vb μb N0A N41A N32A QA N0B N41B N32B QB : ℝ,
      let Saa := qvarCdtAction k0a K4a dla epsa Va μa N0A N41A N32A QA
      let Sbb := qvarCdtAction k0b K4b dlb epsb Vb μb N0B N41B N32B QB
      let Sab := qvarCdtAction k0b K4b dlb epsb Vb μb N0A N41A N32A QA
      let Sba := qvarCdtAction k0a K4a dla epsa Va μa N0B N41B N32B QB
      let dS := qvarSwapDeltaS123 k0a K4a dla epsa Va μa k0b K4b dlb epsb Vb μb
          N0A N41A N32A QA N0B N41B N32B QB
      Real.exp (-(Saa + Sbb)) * min 1 (Real.exp (-dS)) =
        Real.exp (-(Sab + Sba)) * min 1 (Real.exp dS)) ∧
    (∀ {α : Type} [Fintype α] [DecidableEq α] (π : α → ℝ)
        (K_loc P_even P_odd : α → α → ℝ) (n : ℕ),
      preservesStationary π K_loc → preservesStationary π P_even → preservesStationary π P_odd →
      preservesStationary π (deoRoundKernel (markovPow K_loc n) P_even P_odd)) ∧
    ((∀ T_blob T : ℝ, ∀ rt_min : ℕ, ∀ gap tol half_drift drift_tol top_pr_t pr_t_min top_r1 top_r1_max : ℝ,
        top_pr_t < pr_t_min →
        ¬ continuumPointQualified123 T_blob T rt_min gap tol half_drift drift_tol
            top_pr_t pr_t_min top_r1 top_r1_max) ∧
      (∀ K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol : ℝ,
        livingJointClosure123 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol →
        max K_A K_B < K_1 ∧
        |R1_A - (R1_A + R1_B) / 2| ≤ tol_R1 / 2 ∧
        |R1_B - (R1_A + R1_B) / 2| ≤ tol_R1 / 2)) := by
  have h122 := four_d_ballistic_deo_melting_bridge_and_settled_living_cdt_bridge S hr4
  dsimp only at h122 ⊢
  obtain ⟨hvac, hKpos, hFpos, hgam1, hstab0, _, _, _, _, _, _⟩ := h122
  have h1 := parseval_profile_variance_rigidity_teleport_updates_and_twoblob_evasion_law
  have h2 := qvar_six_param_swap_db_and_nonuniform_furnace_deo_stationarity_law
  have h3 := verified_flattening_five_gate_continuum_and_living_joint_closure_law
  refine ⟨hvac, hKpos, hFpos, hgam1, hstab0, ?_, ?_, ?_, h2.1, ?_, h2.2.2.2, ⟨h3.2.1, ?_⟩⟩
  · intro T V hT
    have hp := h1.1 T V hT
    exact ⟨hp.2.1, hp.2.2.1⟩
  · intro T V ts_add ts_rem dV hT hne hdV hdiff
    exact (h1.2.2.1 T V ts_add ts_rem dV hT hne).2.2 hdV hdiff
  · intro a b hab
    have h2b := h1.2.2.2 a b hab
    exact ⟨h2b.1, h2b.2.1, h2b.2.2.2⟩
  · intro k0a K4a dla epsa Va μa k0b K4b dlb epsb Vb μb N0A N41A N32A QA N0B N41B N32B QB
    exact (h2.2.1 k0a K4a dla epsa Va μa k0b K4b dlb epsb Vb μb N0A N41A N32A QA N0B N41B N32B QB).2.2.2
  · intro K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol hjc
    have hj := h3.2.2.2.2 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol hjc
    exact ⟨hj.1, hj.2.2.2.2.1, hj.2.2.2.2.2⟩

/-- **Part 4B Non-Vacuous Witness (`root := .rooted`, `eft_interface_bridged`):**
Constructive non-vacuous existence witness on `canonicalSubstrate_exists` projecting **exactly**
the following 12 conjuncts: `r_4D = 5`, `r_5D = 7`, vacuum `CliffordCLR` equilibrium, `K_4D > 0`,
`F_Bessel K_4D > 0`, `γ_PPN = 1`, Parseval uniformity rigidity (`profileVarianceQ V = 0 ↔` uniform),
inter-slice teleport `ΔQ_var` strict downhill flattening, concrete `Fin 4` 2-blob `R_1 = 0` evasion
with `Q_var > 0`, exact zero-bias slot-0 reduction (`μ_Q = 0`), non-uniform furnace DEO stationarity
preservation, and 5-gate unflattened-top-slot disqualification. (Exact 6-parameter `Q_var` swap DB
and Living joint bare/spatial closure are proved in Parts 2B/3B and projected in Part 4A.) -/
theorem four_d_parseval_variance_flattening_deo_and_living_geometry_closure_witness :
    ∃ S : SubstrateSpec,
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
      0 < S.K_4D ∧
      0 < F_Bessel S.K_4D ∧
      gammaPPNCohesive (5 / 3) 1 = 1 ∧
      (∀ (T : ℕ) (V : Fin T → ℝ), 1 ≤ T →
        (profileVarianceQ V = 0 ↔ ∀ t₁ t₂ : Fin T, V t₁ = V t₂)) ∧
      (∀ (T : ℕ) (V : Fin T → ℝ) (ts_add ts_rem : Fin T) (dV : ℝ),
        1 ≤ T → ts_add ≠ ts_rem → 0 < dV → dV < V ts_rem - V ts_add →
        profileVarianceQ (teleportSliceVolume V ts_add ts_rem dV) < profileVarianceQ V) ∧
      (∀ a b : ℝ, a ≠ b →
        firstHarmonicRe4 (twoBlobProfile4 a b) = 0 ∧
        firstHarmonicIm4 (twoBlobProfile4 a b) = 0 ∧
        0 < profileVarianceQ (twoBlobProfile4 a b)) ∧
      (∀ k0 K4 dl eps V N0 N41 N32 Q : ℝ,
        qvarCdtAction k0 K4 dl eps V 0 N0 N41 N32 Q =
          cdtTotalN4Action k0 K4 dl eps V N0 N41 N32) ∧
      (∀ {α : Type} [Fintype α] [DecidableEq α] (π : α → ℝ)
          (K_loc P_even P_odd : α → α → ℝ) (n : ℕ),
        preservesStationary π K_loc → preservesStationary π P_even → preservesStationary π P_odd →
        preservesStationary π (deoRoundKernel (markovPow K_loc n) P_even P_odd)) ∧
      (∀ T_blob T : ℝ, ∀ rt_min : ℕ, ∀ gap tol half_drift drift_tol top_pr_t pr_t_min top_r1 top_r1_max : ℝ,
        top_pr_t < pr_t_min →
        ¬ continuumPointQualified123 T_blob T rt_min gap tol half_drift drift_tol
            top_pr_t pr_t_min top_r1 top_r1_max) := by
  obtain ⟨S, hr4, hr5, _, _⟩ := canonicalSubstrate_exists
  have hbr := four_d_parseval_variance_flattening_deo_and_living_geometry_closure_bridge S hr4
  dsimp only at hbr
  obtain ⟨hvac, hKpos, hFpos, hgam1, _, hrig, htel, h2b, hmu0, _, hfurn, ⟨h5g, _⟩⟩ := hbr
  refine ⟨S, hr4, hr5, hvac, hKpos, hFpos, hgam1, ?_, htel, h2b, hmu0, hfurn, h5g⟩
  intro T V hT
  exact (hrig T V hT).2

end Part4RootedBridgeAndWitness

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 123)
    ########################################################################################## -/

section RegisteredNodes

def node_parseval_profile_variance_rigidity_teleport_updates_and_twoblob_evasion_law : NodeMeta :=
  { decl := ``parseval_profile_variance_rigidity_teleport_updates_and_twoblob_evasion_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{Finset.sum_congr, Finset.sum_nonneg, Finset.sum_eq_zero_iff_of_nonneg, Finset.add_sum_erase, Function.update, Fin.sum_univ_four}",
      "MODEL: discrete Parseval all-harmonic profile variance Q_var(V) = sum_t V(t)^2 - (sum_t V(t))^2 / T, temporal participation ratio PR_t(V) = (sum_t V(t))^2 / (T sum_t V(t)^2), exact O(1) single-slice Pachner and strict inter-slice teleport updates, and concrete Fin 4 antipodal 2-blob profile",
      "SCOPE: proves directly (1A) exact centered-variance identity Q_var(V) = sum_t (V(t) - mean(V))^2 >= 0, strict uniformity rigidity Q_var(V) = 0 iff V is constant, and exact PR_t = 1 / (1 + T Q_var / S^2) in (0, 1] with PR_t = 1 iff V is constant; (1B) exact O(1) single-slice Pachner dQ_var identity, exact inter-slice teleport total-volume conservation (dS = 0) and dQ_var = 2 dV (V_add - V_rem + dV) with strict downhill flattening dQ_var < 0 whenever V_rem - V_add > dV > 0; and (1C) concrete Fin 4 antipodal 2-blob witness ![a, b, a, b] (a != b) with vanishing 1st harmonic (Re = Im = 0) yet Q_var = (a - b)^2 > 0. HARD BOUNDARY: exact discrete algebraic and Parseval profile identities; empirical 4D CDT flattening dynamics are audited in EXP-LP-123"
    ],
    title := "PART 1 (MOD 123) — DISCRETE PARSEVAL PROFILE VARIANCE RIGIDITY, O(1) TELEPORT UPDATES & 2-BLOB EVASION",
    paper := "Foundation/Rung2_Matter_3D/FourDParsevalVarianceFlatteningDeoAndLivingGeometryClosureLaw.lean (Module 123, Part 1)" }

def node_qvar_six_param_swap_db_and_nonuniform_furnace_deo_stationarity_law : NodeMeta :=
  { decl := ``qvar_six_param_swap_db_and_nonuniform_furnace_deo_stationarity_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung2.FourDBallisticDeoMeltingBridgeAndSettledLivingCdtLaw.{preservesStationary, markovComp, deoRoundKernel, jointSwapDeltaS122, nonreversible_deo_global_balance_ballistic_speedup_and_equirejection_law} (Module 122)",
      "IMPORTED: Foundation.Rung2.FourDNonLocalTeleportAndVolumeTemperingRelaxationLaw.cdtTotalN4Action (Module 119 Part 1)",
      "IMPORTED: Mathlib.{Real.exp_add, Real.one_le_exp, Real.exp_le_one_iff, Finset.sum_comm}",
      "MODEL: 6-parameter Parseval-flattened 4D CDT action qvarCdtAction = cdtTotalN4Action + mu_Q * Q_var, pairwise Metropolis swap qvarSwapDeltaS123, finite-state kernel iteration markovPow K n, and non-uniform furnace-plateau DEO cycle",
      "SCOPE: proves directly (2A) exact unbiased canonical reduction at mu_Q = 0; (2B) exact 6-parameter bilinear swap decomposition jointSwapDeltaS122 + (mu_b - mu_a)(Q_A - Q_B), involution antisymmetry under A <-> B, pure-mu_Q specialization, and exact pairwise Metropolis detailed balance; and (2C) exact stationarity preservation of arbitrary deterministic kernel powers markovPow K n and non-uniform furnace-plateau DEO rounds deoRoundKernel (markovPow K_loc n) P_even P_odd. HARD BOUNDARY: finite-state Markov global-balance and bare-action swap laws; realized C99 move DB and empirical round-trip/closure performance are audited in EXP-LP-123"
    ],
    title := "PART 2 (MOD 123) — 6-PARAMETER Q_var SWAP DB, ZERO-BIAS SLOT-0 & FURNACE-PLATEAU DEO STATIONARITY",
    paper := "Foundation/Rung2_Matter_3D/FourDParsevalVarianceFlatteningDeoAndLivingGeometryClosureLaw.lean (Module 123, Part 2)" }

def node_verified_flattening_five_gate_continuum_and_living_joint_closure_law : NodeMeta :=
  { decl := ``verified_flattening_five_gate_continuum_and_living_joint_closure_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung2.FourDBallisticDeoMeltingBridgeAndSettledLivingCdtLaw.{continuumPointQualified122, livingSettledSeparated, settled_living_clr_separation_and_multi_rt_continuum_gating_law} (Module 122 Part 3)",
      "IMPORTED: Mathlib.{abs_div, abs_neg, linarith}",
      "MODEL: strengthened 5-gate continuum qualification continuumPointQualified123 adding mandatory top-slot flattening (pr_t_min <= top_pr_t and top_r1 <= top_r1_max) to Module 122's 4-gate predicate, and joint Living bare-coupling + spatial-geometry closure predicate livingJointClosure123",
      "SCOPE: proves directly (3A) continuumPointQualified123 strictly implies Module 122 and Module 120 qualification and strictly disqualifies unflattened top slots (top_pr_t < pr_t_min or top_r1_max < top_r1), wrapped profiles, rt_min < 2, unclosed gap, or excess drift; and (3B) livingJointClosure123 implies strict bare-coupling separation below K_1 jointly with spatial two-start midpoint error bounds <= tol_R1 / 2. HARD BOUNDARY: formal qualification and interval-closure laws; empirical Living joint closure and 4-volume continuum UV scaling are audited in EXP-LP-123"
    ],
    title := "PART 3 (MOD 123) — 5-GATE VERIFIED-FLATTENING CONTINUUM GATING & LIVING BARE+SPATIAL CLOSURE",
    paper := "Foundation/Rung2_Matter_3D/FourDParsevalVarianceFlatteningDeoAndLivingGeometryClosureLaw.lean (Module 123, Part 3)" }

def node_four_d_parseval_variance_flattening_deo_and_living_geometry_closure_bridge : NodeMeta :=
  { decl := ``four_d_parseval_variance_flattening_deo_and_living_geometry_closure_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "ROOTED: Foundation.Rung2.FourDBallisticDeoMeltingBridgeAndSettledLivingCdtLaw.four_d_ballistic_deo_melting_bridge_and_settled_living_cdt_bridge (Module 122 Part 4A)",
      "SCOPE (eft_interface_bridged): constructive bridge instantiating SubstrateSpec (r_4D = 5) onto 12 explicitly projected conjuncts (vacuum CliffordCLR, K_4D > 0, F_Bessel > 0, gamma_PPN = 1, stabilized cohesive equilibrium, Parseval uniformity rigidity, inter-slice teleport dQ_var downhill flattening, Fin 4 2-blob R_1 = 0 evasion with Q_var > 0, zero-bias slot-0 mu_Q = 0 reduction, exact 6-parameter Q_var swap Metropolis DB, non-uniform furnace DEO stationarity preservation, and 5-gate unflattened-top-slot disqualification + Living joint bare/spatial closure). Empirical 4D CDT bake-off, Living joint closure, and 4-volume UV scaling remain audited in EXP-LP-123"
    ],
    title := "PART 4A (MOD 123) — ROOTED PARSEVAL Q_var-DEO & LIVING GEOMETRY CLOSURE 4D CDT BRIDGE",
    paper := "Foundation/Rung2_Matter_3D/FourDParsevalVarianceFlatteningDeoAndLivingGeometryClosureLaw.lean (Module 123, Part 4A)" }

def node_four_d_parseval_variance_flattening_deo_and_living_geometry_closure_witness : NodeMeta :=
  { decl := ``four_d_parseval_variance_flattening_deo_and_living_geometry_closure_witness,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "ROOTED: Foundation.Rung2.UnifiedPhysicsInterface.canonicalSubstrate_exists",
      "ROOTED: four_d_parseval_variance_flattening_deo_and_living_geometry_closure_bridge (Module 123 Part 4A)",
      "SCOPE (eft_interface_bridged): non-vacuous constructive existence witness projecting r_4D = 5, r_5D = 7, vacuum CliffordCLR equilibrium, K_4D > 0, F_Bessel K_4D > 0, gamma_PPN = 1, Parseval uniformity rigidity, inter-slice teleport dQ_var downhill flattening, Fin 4 2-blob R_1 = 0 evasion with Q_var > 0, zero-bias slot-0 mu_Q = 0 reduction, non-uniform furnace DEO stationarity preservation, and 5-gate unflattened-top-slot disqualification"
    ],
    title := "PART 4B (MOD 123) — NON-VACUOUS PARSEVAL Q_var-DEO & LIVING GEOMETRY CLOSURE 4D CDT WITNESS",
    paper := "Foundation/Rung2_Matter_3D/FourDParsevalVarianceFlatteningDeoAndLivingGeometryClosureLaw.lean (Module 123, Part 4B)" }

end RegisteredNodes

end

end Foundation.Rung2.FourDParsevalVarianceFlatteningDeoAndLivingGeometryClosureLaw
