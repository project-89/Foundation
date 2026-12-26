import Foundation.Meta
import Foundation.Rung0_Substrate.WeylDenominator
import Foundation.Rung2_Matter_3D.FourDSandwichTeleportScaleInvariantParsevalAndConvexUmbrellaLaw

/-!
# Module 125 (Rung 2.28 / `Target 3C-2` — Exact `Z_T` Cyclic Time-Slice Translation Symmetry,
# Mode-Selective 10-Parameter Two-Sided Bipolar Convex-Umbrella Tempering, Single-Blob vs
# Antipodal Two-Blob Discrimination, Identical Top Reservoir & Two-Sided Interior-Physical Closure:
# `EXP-LP-125`)

**Core Paradigm:** "No AI, No Neural Networks — All Physics, Mathematics, and Geometry —
ALWAYS ON A LIVING LATTICE (`dK/dt ≠ 0`)."

**Scientific Purpose (`Target 3C-2` Final Boss Closure):**
In locked `EXP-LP-124` (commits `19cd22fed` / `fc00d55fc`, Astra `xhigh` R2 `PASS`), exact atomic
sandwich teleport `T_strict(24 ⊕ 42)` and scale-invariant `q̃_joint` achieved `100%` joint
spatial+sandwich top-slot flattening (`PR_t = 0.908–0.954`, `PR_b = 0.912–0.958`) across all four
canonical volumes and replicated Living `CliffordCLR` separation (`κ_0* = 2.9901`), while exposing
three remaining physical bottlenecks:
1. One-sided melting ladders (`slot 0` unbiased → `slot M - 1` flat) never provide an upward
   droplet-nucleating force for flat Warm starts, and Parseval `q̃_joint = 2 ∑_m R_m^2` alone is
   blind to single-blob (`m = 1`) vs antipodal two-blob (`m = 2`) configurations;
2. Without an exact global `Z_T` cyclic time-slice translation move (`t ↦ (t + s) mod T`), short
   top-reservoir residences can preserve residual first-harmonic phase angle `arg(H_1)` (`C_1` lock);
3. Placing the unbiased physical slot (`α = λ_q = γ_B = λ_{R1} = 0`) at an interior node `0 < k_phys < M - 1`
   between an `m = 1` mode-selective nucleation wing (`slots 0 .. k_phys - 1`) and an all-mode
   Parseval `q̃_joint` convex-umbrella melting wing + identical `Z_T`-shifted flat top reservoir
   (`slots k_phys + 1 .. M - 1`) drives both Warm and Cold trajectories across the exact physical
   universe in both directions without bias or reweighting.

Structure of Module 125 (5 registered nodes: 3 `.mathematics` + 2 `.rooted` `eft_interface_bridged`):
1. **Part 1 (`.mathematics` — Exact `Z_T` Cyclic Time-Slice Translation Symmetry, Complex `H_1`
   `SO(2)` Rotation / Magnitude Invariance & Uniform Phase-Averaging Cancellation):**
   - **(1A)** Bijective `Z_T` group action `cyclicShiftProfile s V` (`t ↦ V((t + T - s) mod T)`)
     with identity `s = 0` and exact inverse; exact invariance of `totalSliceVolume`, `∑ V(t)^2`,
     `profileVarianceQ`, `participationRatioT`, `scaleInvariantQ`, and `jointScaleInvariantQ`;
   - **(1B)** Exact `SO(2)` rotation of `(firstHarmonicRe, firstHarmonicIm)` by angle `2π s / T`,
     implying exact invariance `firstHarmonicNormSq (cyclicShiftProfile s V) = firstHarmonicNormSq V`
     and `firstHarmonicNorm (cyclicShiftProfile s V) = firstHarmonicNorm V`;
   - **(1C)** Uniform `Z_T` orbit averaging produces the exact constant profile
     `∑_s cyclicShiftProfile s V t = totalSliceVolume V` (`T ≥ 1`) and exact zero first harmonic
     `∑_s firstHarmonicRe (cyclicShiftProfile s V) = 0 ∧ ∑_s firstHarmonicIm (cyclicShiftProfile s V) = 0`
     for all `T ≥ 2`.
2. **Part 2 (`.mathematics` — Mode-Selective 10-Parameter Two-Sided Bipolar Action, `m = 1` vs
   `m = 2` Discrimination, Identical Top Reservoir & `Z_T`-Shifted DEO Stationarity):**
   - **(2A)** Exact unbiased interior physical-slot reduction of `modeSelective10Action` at
     `(α, λ_q, γ_B, λ_{R1}) = (0, 0, 0, 0)`, and concrete `Fin 4` single-blob vs antipodal two-blob
     discrimination (`firstHarmonicNorm (twoBlobProfile4 a b) = 0`,
     `firstHarmonicNorm (singleBlobProfile4 a b) = a - b > 0`, giving strict energetic selection
     `-λ_{R1} |H_1(single)| < -λ_{R1} |H_1(twoBlob)|` for `λ_{R1} > 0, a > b`);
   - **(2B)** Exact `Z_T`-shift action invariance (`ΔS = 0`, `min 1 (exp 0) = 1`), exact identical
     top-reservoir swap invariance (`ΔS_swap = 0`, `min 1 (exp 0) = 1`), and exact 10-parameter
     pairwise Metropolis swap detailed balance;
   - **(2C)** Exact stationary global balance of any bijective symmetry-orbit kernel `K_sym` and of
     the composite `Z_T`-shifted DEO round `deoRoundKernel (markovComp K_loc K_shift) P_even P_odd`.
3. **Part 3 (`.mathematics` — Two-Sided Interior-Physical Qualification, Unit-Step Crossing Theorem
   & Verified Mode-Selective Living Closure):**
   - **(3A)** `continuumPointQualified125` extends Module 124's `continuumPointQualified124` with
     strict interior physical-slot placement (`0 < k_phys ∧ k_phys + 1 < M`) and exact zero physical-slot
     bias (`α_phys = 0 ∧ λ_phys = 0 ∧ γ_phys = 0 ∧ λ_r1_phys = 0`), strictly implying Modules 124, 123,
     122, and 120 qualification and strictly disqualifying any non-zero physical-slot bias or Module 124
     gate failure;
   - **(3B)** Discrete unit-step intermediate-value crossing theorem: every nearest-neighbor path from
     `0` to `M - 1` (and symmetrically from `M - 1` to `0`) crosses any interior physical slot
     `0 < k_phys < M - 1`;
   - **(3C)** `livingJointClosure125` extends `livingJointClosure124` with exact zero physical-slot bias.
4. **Part 4 (`.rooted`, `eft_interface_bridged`):** Constructive rooted bridge (`Part 4A`) and
   non-vacuous constructive existence witness (`Part 4B`) instantiating any Rung-0 `SubstrateSpec S`
   (`r_4D = 5, r_5D = 7`) via Module 124 onto Parts 1–3.
-/

namespace Foundation.Rung2.FourDCyclicTimeSymmetryModeSelectiveBipolarAndTwoSidedClosureLaw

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

noncomputable section

/-! ##########################################################################################
    PART 1: EXACT Z_T CYCLIC TIME-SLICE TRANSLATION SYMMETRY & FIRST-HARMONIC PHASE CANCELLATION
    ########################################################################################## -/

section Part1CyclicTimeShiftAndFirstHarmonicLaw

/-- Forward cyclic index shift `t ↦ (t + s) mod T` on `Fin T`. -/
def cyclicAddIdx {T : ℕ} (s t : Fin T) : Fin T :=
  ⟨(t.val + s.val) % T, Nat.mod_lt _ (Nat.lt_of_le_of_lt (Nat.zero_le _) t.isLt)⟩

/-- Backward cyclic index shift `t ↦ (t + T - s) mod T` on `Fin T`. -/
def cyclicSubIdx {T : ℕ} (s t : Fin T) : Fin T :=
  ⟨(t.val + (T - s.val)) % T, Nat.mod_lt _ (Nat.lt_of_le_of_lt (Nat.zero_le _) t.isLt)⟩

/-- Bijection `Fin T ≃ Fin T` induced by cyclic translation by `s` (`t ↦ (t + s) mod T`). -/
def cyclicAddEquiv {T : ℕ} (s : Fin T) : Fin T ≃ Fin T where
  toFun := cyclicAddIdx s
  invFun := cyclicSubIdx s
  left_inv t := by
    apply Fin.ext
    change ((t.val + s.val) % T + (T - s.val)) % T = t.val
    have hT : 0 < T := Nat.lt_of_le_of_lt (Nat.zero_le _) t.isLt
    have hs : s.val ≤ T := Nat.le_of_lt s.isLt
    rw [Nat.mod_add_mod]
    have hsum : t.val + s.val + (T - s.val) = t.val + T := by omega
    rw [hsum, Nat.add_mod_right, Nat.mod_eq_of_lt t.isLt]
  right_inv t := by
    apply Fin.ext
    change ((t.val + (T - s.val)) % T + s.val) % T = t.val
    have hs : s.val ≤ T := Nat.le_of_lt s.isLt
    rw [Nat.mod_add_mod]
    have hsum : t.val + (T - s.val) + s.val = t.val + T := by omega
    rw [hsum, Nat.add_mod_right, Nat.mod_eq_of_lt t.isLt]

/-- Active `Z_T` cyclic time-slice translation of a profile `V : Fin T → ℝ` by shift `s : Fin T`:
moving the content at slice `t` to slice `(t + s) mod T` gives `(shift_s V)(u) = V((u - s) mod T)`. -/
def cyclicShiftProfile {T : ℕ} (s : Fin T) (V : Fin T → ℝ) : Fin T → ℝ :=
  fun u => V (cyclicSubIdx s u)

/-- Real part of the unnormalized first spatial Fourier harmonic `Re(H_1(V)) = ∑_t V(t) cos(2π t / T)`. -/
def firstHarmonicRe {T : ℕ} (V : Fin T → ℝ) : ℝ :=
  ∑ t : Fin T, V t * Real.cos (2 * Real.pi * (t.val : ℝ) / (T : ℝ))

/-- Imaginary part of the unnormalized first spatial Fourier harmonic `Im(H_1(V)) = ∑_t V(t) sin(2π t / T)`. -/
def firstHarmonicIm {T : ℕ} (V : Fin T → ℝ) : ℝ :=
  ∑ t : Fin T, V t * Real.sin (2 * Real.pi * (t.val : ℝ) / (T : ℝ))

/-- Squared Euclidean norm `|H_1(V)|^2 = Re(H_1(V))^2 + Im(H_1(V))^2`. -/
def firstHarmonicNormSq {T : ℕ} (V : Fin T → ℝ) : ℝ :=
  (firstHarmonicRe V) ^ 2 + (firstHarmonicIm V) ^ 2

/-- Euclidean norm `|H_1(V)| = √(Re(H_1(V))^2 + Im(H_1(V))^2)`. -/
def firstHarmonicNorm {T : ℕ} (V : Fin T → ℝ) : ℝ :=
  Real.sqrt (firstHarmonicNormSq V)

private lemma cyclicShiftProfile_zero {T : ℕ} (hT : 0 < T) (V : Fin T → ℝ) :
    cyclicShiftProfile ⟨0, hT⟩ V = V := by
  funext u
  unfold cyclicShiftProfile cyclicSubIdx
  congr 1
  apply Fin.ext
  change (u.val + (T - 0)) % T = u.val
  simp [Nat.mod_eq_of_lt u.isLt]

private lemma cyclicShiftProfile_add {T : ℕ} (s₁ s₂ : Fin T) (V : Fin T → ℝ) :
    cyclicShiftProfile s₂ (cyclicShiftProfile s₁ V) = cyclicShiftProfile (cyclicAddIdx s₁ s₂) V := by
  funext u
  unfold cyclicShiftProfile cyclicSubIdx cyclicAddIdx
  congr 1
  apply Fin.ext
  change ((u.val + (T - s₂.val)) % T + (T - s₁.val)) % T =
    (u.val + (T - (s₂.val + s₁.val) % T)) % T
  have hs1 : s₁.val < T := s₁.isLt
  have hs2 : s₂.val < T := s₂.isLt
  rw [Nat.mod_add_mod]
  by_cases hlt : s₂.val + s₁.val < T
  · rw [Nat.mod_eq_of_lt hlt]
    have h1 : u.val + (T - s₂.val) + (T - s₁.val) = u.val + (T - (s₂.val + s₁.val)) + T := by omega
    rw [h1, Nat.add_mod_right]
  · have hge : T ≤ s₂.val + s₁.val := Nat.le_of_not_lt hlt
    have hsub : s₂.val + s₁.val - T < T := by omega
    have hmod : (s₂.val + s₁.val) % T = s₂.val + s₁.val - T := by
      have hrewrite : s₂.val + s₁.val = (s₂.val + s₁.val - T) + T := by omega
      nth_rw 1 [hrewrite]
      rw [Nat.add_mod_right, Nat.mod_eq_of_lt hsub]
    rw [hmod]
    have h2 : u.val + (T - s₂.val) + (T - s₁.val) = u.val + (T - (s₂.val + s₁.val - T)) := by omega
    rw [h2]

private lemma sum_cyclicShiftProfile_comp {T : ℕ} (s : Fin T) (V : Fin T → ℝ) (f : ℝ → ℝ) :
    (∑ u : Fin T, f (cyclicShiftProfile s V u)) = ∑ t : Fin T, f (V t) := by
  refine Fintype.sum_equiv (cyclicAddEquiv s).symm _ _ (fun u => ?_)
  rfl

private lemma totalSliceVolume_cyclicShift {T : ℕ} (s : Fin T) (V : Fin T → ℝ) :
    totalSliceVolume (cyclicShiftProfile s V) = totalSliceVolume V := by
  unfold totalSliceVolume
  exact sum_cyclicShiftProfile_comp s V id

private lemma profileVarianceQ_cyclicShift {T : ℕ} (s : Fin T) (V : Fin T → ℝ) :
    profileVarianceQ (cyclicShiftProfile s V) = profileVarianceQ V := by
  unfold profileVarianceQ
  rw [totalSliceVolume_cyclicShift, sum_cyclicShiftProfile_comp s V (fun x => x ^ 2)]

private lemma participationRatioT_cyclicShift {T : ℕ} (s : Fin T) (V : Fin T → ℝ) :
    participationRatioT (cyclicShiftProfile s V) = participationRatioT V := by
  unfold participationRatioT
  rw [totalSliceVolume_cyclicShift, sum_cyclicShiftProfile_comp s V (fun x => x ^ 2)]

private lemma scaleInvariantQ_cyclicShift {T : ℕ} (s : Fin T) (V : Fin T → ℝ) :
    scaleInvariantQ (cyclicShiftProfile s V) = scaleInvariantQ V := by
  unfold scaleInvariantQ
  rw [profileVarianceQ_cyclicShift, totalSliceVolume_cyclicShift]

private lemma jointScaleInvariantQ_cyclicShift {T : ℕ} (w_b : ℝ) (s : Fin T) (V B : Fin T → ℝ) :
    jointScaleInvariantQ w_b (cyclicShiftProfile s V) (cyclicShiftProfile s B) =
      jointScaleInvariantQ w_b V B := by
  unfold jointScaleInvariantQ
  rw [scaleInvariantQ_cyclicShift, scaleInvariantQ_cyclicShift]

private lemma cos_cyclicAdd {T : ℕ} (s t : Fin T) :
    Real.cos (2 * Real.pi * ((cyclicAddIdx s t).val : ℝ) / (T : ℝ)) =
      Real.cos (2 * Real.pi * (t.val : ℝ) / (T : ℝ) + 2 * Real.pi * (s.val : ℝ) / (T : ℝ)) := by
  have hT : (T : ℝ) ≠ 0 := by
    have hTpos : 0 < T := Nat.lt_of_le_of_lt (Nat.zero_le _) t.isLt
    exact_mod_cast hTpos.ne'
  change Real.cos (2 * Real.pi * (((t.val + s.val) % T : ℕ) : ℝ) / (T : ℝ)) = _
  by_cases hlt : t.val + s.val < T
  · rw [Nat.mod_eq_of_lt hlt]
    congr 1
    push_cast
    field_simp [hT]
  · have hge : T ≤ t.val + s.val := Nat.le_of_not_lt hlt
    have hsub : t.val + s.val - T < T := by omega
    have hmod : (t.val + s.val) % T = t.val + s.val - T := by
      have hr : t.val + s.val = (t.val + s.val - T) + T := by omega
      nth_rw 1 [hr]
      rw [Nat.add_mod_right, Nat.mod_eq_of_lt hsub]
    rw [hmod]
    have hcast : ((t.val + s.val - T : ℕ) : ℝ) = (t.val : ℝ) + (s.val : ℝ) - (T : ℝ) := by
      rw [Nat.cast_sub hge, Nat.cast_add]
    rw [hcast]
    have hangle :
        2 * Real.pi * ((t.val : ℝ) + (s.val : ℝ) - (T : ℝ)) / (T : ℝ) =
          (2 * Real.pi * (t.val : ℝ) / (T : ℝ) + 2 * Real.pi * (s.val : ℝ) / (T : ℝ)) - 2 * Real.pi := by
      field_simp [hT]
    rw [hangle, Real.cos_sub_two_pi]

private lemma sin_cyclicAdd {T : ℕ} (s t : Fin T) :
    Real.sin (2 * Real.pi * ((cyclicAddIdx s t).val : ℝ) / (T : ℝ)) =
      Real.sin (2 * Real.pi * (t.val : ℝ) / (T : ℝ) + 2 * Real.pi * (s.val : ℝ) / (T : ℝ)) := by
  have hT : (T : ℝ) ≠ 0 := by
    have hTpos : 0 < T := Nat.lt_of_le_of_lt (Nat.zero_le _) t.isLt
    exact_mod_cast hTpos.ne'
  change Real.sin (2 * Real.pi * (((t.val + s.val) % T : ℕ) : ℝ) / (T : ℝ)) = _
  by_cases hlt : t.val + s.val < T
  · rw [Nat.mod_eq_of_lt hlt]
    congr 1
    push_cast
    field_simp [hT]
  · have hge : T ≤ t.val + s.val := Nat.le_of_not_lt hlt
    have hsub : t.val + s.val - T < T := by omega
    have hmod : (t.val + s.val) % T = t.val + s.val - T := by
      have hr : t.val + s.val = (t.val + s.val - T) + T := by omega
      nth_rw 1 [hr]
      rw [Nat.add_mod_right, Nat.mod_eq_of_lt hsub]
    rw [hmod]
    have hcast : ((t.val + s.val - T : ℕ) : ℝ) = (t.val : ℝ) + (s.val : ℝ) - (T : ℝ) := by
      rw [Nat.cast_sub hge, Nat.cast_add]
    rw [hcast]
    have hangle :
        2 * Real.pi * ((t.val : ℝ) + (s.val : ℝ) - (T : ℝ)) / (T : ℝ) =
          (2 * Real.pi * (t.val : ℝ) / (T : ℝ) + 2 * Real.pi * (s.val : ℝ) / (T : ℝ)) - 2 * Real.pi := by
      field_simp [hT]
    rw [hangle, Real.sin_sub_two_pi]

private lemma firstHarmonicRe_cyclicShift {T : ℕ} (s : Fin T) (V : Fin T → ℝ) :
    firstHarmonicRe (cyclicShiftProfile s V) =
      Real.cos (2 * Real.pi * (s.val : ℝ) / (T : ℝ)) * firstHarmonicRe V -
      Real.sin (2 * Real.pi * (s.val : ℝ) / (T : ℝ)) * firstHarmonicIm V := by
  unfold firstHarmonicRe firstHarmonicIm
  have hreindex :
      (∑ u : Fin T, cyclicShiftProfile s V u * Real.cos (2 * Real.pi * (u.val : ℝ) / (T : ℝ))) =
        ∑ t : Fin T, V t * Real.cos (2 * Real.pi * ((cyclicAddIdx s t).val : ℝ) / (T : ℝ)) := by
    refine (Fintype.sum_equiv (cyclicAddEquiv s) _ _ (fun t => ?_)).symm
    change V t * Real.cos (2 * Real.pi * ((cyclicAddIdx s t).val : ℝ) / (T : ℝ)) =
      cyclicShiftProfile s V (cyclicAddIdx s t) *
        Real.cos (2 * Real.pi * ((cyclicAddIdx s t).val : ℝ) / (T : ℝ))
    have hinv : cyclicSubIdx s (cyclicAddIdx s t) = t := (cyclicAddEquiv s).left_inv t
    simp [cyclicShiftProfile, hinv]
  rw [hreindex]
  simp_rw [cos_cyclicAdd, Real.cos_add]
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun t _ => ?_
  ring

private lemma firstHarmonicIm_cyclicShift {T : ℕ} (s : Fin T) (V : Fin T → ℝ) :
    firstHarmonicIm (cyclicShiftProfile s V) =
      Real.sin (2 * Real.pi * (s.val : ℝ) / (T : ℝ)) * firstHarmonicRe V +
      Real.cos (2 * Real.pi * (s.val : ℝ) / (T : ℝ)) * firstHarmonicIm V := by
  unfold firstHarmonicRe firstHarmonicIm
  have hreindex :
      (∑ u : Fin T, cyclicShiftProfile s V u * Real.sin (2 * Real.pi * (u.val : ℝ) / (T : ℝ))) =
        ∑ t : Fin T, V t * Real.sin (2 * Real.pi * ((cyclicAddIdx s t).val : ℝ) / (T : ℝ)) := by
    refine (Fintype.sum_equiv (cyclicAddEquiv s) _ _ (fun t => ?_)).symm
    change V t * Real.sin (2 * Real.pi * ((cyclicAddIdx s t).val : ℝ) / (T : ℝ)) =
      cyclicShiftProfile s V (cyclicAddIdx s t) *
        Real.sin (2 * Real.pi * ((cyclicAddIdx s t).val : ℝ) / (T : ℝ))
    have hinv : cyclicSubIdx s (cyclicAddIdx s t) = t := (cyclicAddEquiv s).left_inv t
    simp [cyclicShiftProfile, hinv]
  rw [hreindex]
  simp_rw [sin_cyclicAdd, Real.sin_add]
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun t _ => ?_
  ring

private lemma firstHarmonicNormSq_cyclicShift {T : ℕ} (s : Fin T) (V : Fin T → ℝ) :
    firstHarmonicNormSq (cyclicShiftProfile s V) = firstHarmonicNormSq V := by
  unfold firstHarmonicNormSq
  rw [firstHarmonicRe_cyclicShift, firstHarmonicIm_cyclicShift]
  set θ := 2 * Real.pi * (s.val : ℝ) / (T : ℝ)
  have htrig : Real.cos θ ^ 2 + Real.sin θ ^ 2 = 1 := Real.cos_sq_add_sin_sq θ
  calc
    (Real.cos θ * firstHarmonicRe V - Real.sin θ * firstHarmonicIm V) ^ 2 +
        (Real.sin θ * firstHarmonicRe V + Real.cos θ * firstHarmonicIm V) ^ 2
      = (Real.cos θ ^ 2 + Real.sin θ ^ 2) * (firstHarmonicRe V ^ 2 + firstHarmonicIm V ^ 2) := by ring
    _ = 1 * (firstHarmonicRe V ^ 2 + firstHarmonicIm V ^ 2) := by rw [htrig]
    _ = firstHarmonicRe V ^ 2 + firstHarmonicIm V ^ 2 := one_mul _

private lemma orbit_sum_cyclicShiftProfile {T : ℕ} (V : Fin T → ℝ) (t : Fin T) :
    (∑ s : Fin T, cyclicShiftProfile s V t) = totalSliceVolume V := by
  unfold cyclicShiftProfile totalSliceVolume
  let e : Fin T ≃ Fin T :=
    { toFun := fun s => cyclicSubIdx s t
      invFun := fun r => cyclicSubIdx r t
      left_inv := fun s => by
        apply Fin.ext
        change ((t.val + (T - ((t.val + (T - s.val)) % T))) % T) = s.val
        have hs : s.val < T := s.isLt
        have ht : t.val < T := t.isLt
        by_cases hlt : t.val + (T - s.val) < T
        · rw [Nat.mod_eq_of_lt hlt]
          have h1 : t.val + (T - (t.val + (T - s.val))) = s.val := by omega
          rw [h1, Nat.mod_eq_of_lt hs]
        · have hge : T ≤ t.val + (T - s.val) := Nat.le_of_not_lt hlt
          have hsub : t.val + (T - s.val) - T < T := by omega
          have hmod : (t.val + (T - s.val)) % T = t.val + (T - s.val) - T := by
            have hr : t.val + (T - s.val) = (t.val + (T - s.val) - T) + T := by omega
            nth_rw 1 [hr]
            rw [Nat.add_mod_right, Nat.mod_eq_of_lt hsub]
          rw [hmod]
          have h2 : t.val + (T - (t.val + (T - s.val) - T)) = s.val + T := by omega
          rw [h2, Nat.add_mod_right, Nat.mod_eq_of_lt hs]
      right_inv := fun r => by
        apply Fin.ext
        change ((t.val + (T - ((t.val + (T - r.val)) % T))) % T) = r.val
        have hr0 : r.val < T := r.isLt
        have ht : t.val < T := t.isLt
        by_cases hlt : t.val + (T - r.val) < T
        · rw [Nat.mod_eq_of_lt hlt]
          have h1 : t.val + (T - (t.val + (T - r.val))) = r.val := by omega
          rw [h1, Nat.mod_eq_of_lt hr0]
        · have hge : T ≤ t.val + (T - r.val) := Nat.le_of_not_lt hlt
          have hsub : t.val + (T - r.val) - T < T := by omega
          have hmod : (t.val + (T - r.val)) % T = t.val + (T - r.val) - T := by
            have hr : t.val + (T - r.val) = (t.val + (T - r.val) - T) + T := by omega
            nth_rw 1 [hr]
            rw [Nat.add_mod_right, Nat.mod_eq_of_lt hsub]
          rw [hmod]
          have h2 : t.val + (T - (t.val + (T - r.val) - T)) = r.val + T := by omega
          rw [h2, Nat.add_mod_right, Nat.mod_eq_of_lt hr0] }
  exact Fintype.sum_equiv e (fun s => V (cyclicSubIdx s t)) V (fun _ => rfl)

private lemma orbit_sum_firstHarmonic_zero {T : ℕ} (hT2 : 2 ≤ T) (V : Fin T → ℝ) :
    (∑ s : Fin T, firstHarmonicRe (cyclicShiftProfile s V)) = 0 ∧
    (∑ s : Fin T, firstHarmonicIm (cyclicShiftProfile s V)) = 0 := by
  have h1lt : 1 < T := Nat.lt_of_lt_of_le (by norm_num) hT2
  let s1 : Fin T := ⟨1, h1lt⟩
  set X := ∑ s : Fin T, firstHarmonicRe (cyclicShiftProfile s V)
  set Y := ∑ s : Fin T, firstHarmonicIm (cyclicShiftProfile s V)
  set θ := 2 * Real.pi * (s1.val : ℝ) / (T : ℝ)
  have hXrot : X = Real.cos θ * X - Real.sin θ * Y := by
    have hperm : X = ∑ s : Fin T, firstHarmonicRe (cyclicShiftProfile (cyclicAddIdx s1 s) V) := by
      exact (Fintype.sum_equiv (cyclicAddEquiv s1) _ _ (fun _ => rfl)).symm
    calc
      X = ∑ s : Fin T, firstHarmonicRe (cyclicShiftProfile (cyclicAddIdx s1 s) V) := hperm
      _ = ∑ s : Fin T, firstHarmonicRe (cyclicShiftProfile s1 (cyclicShiftProfile s V)) := by
            refine Finset.sum_congr rfl fun s _ => ?_
            rw [cyclicShiftProfile_add]
            have hidx : cyclicAddIdx s1 s = cyclicAddIdx s s1 := by
              apply Fin.ext
              change (s.val + s1.val) % T = (s1.val + s.val) % T
              rw [Nat.add_comm]
            rw [hidx]
      _ = ∑ s : Fin T, (Real.cos θ * firstHarmonicRe (cyclicShiftProfile s V) -
            Real.sin θ * firstHarmonicIm (cyclicShiftProfile s V)) := by
            refine Finset.sum_congr rfl fun s _ => firstHarmonicRe_cyclicShift s1 (cyclicShiftProfile s V)
      _ = Real.cos θ * X - Real.sin θ * Y := by
            rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum]
  have hYrot : Y = Real.sin θ * X + Real.cos θ * Y := by
    have hperm : Y = ∑ s : Fin T, firstHarmonicIm (cyclicShiftProfile (cyclicAddIdx s1 s) V) := by
      exact (Fintype.sum_equiv (cyclicAddEquiv s1) _ _ (fun _ => rfl)).symm
    calc
      Y = ∑ s : Fin T, firstHarmonicIm (cyclicShiftProfile (cyclicAddIdx s1 s) V) := hperm
      _ = ∑ s : Fin T, firstHarmonicIm (cyclicShiftProfile s1 (cyclicShiftProfile s V)) := by
            refine Finset.sum_congr rfl fun s _ => ?_
            rw [cyclicShiftProfile_add]
            have hidx : cyclicAddIdx s1 s = cyclicAddIdx s s1 := by
              apply Fin.ext
              change (s.val + s1.val) % T = (s1.val + s.val) % T
              rw [Nat.add_comm]
            rw [hidx]
      _ = ∑ s : Fin T, (Real.sin θ * firstHarmonicRe (cyclicShiftProfile s V) +
            Real.cos θ * firstHarmonicIm (cyclicShiftProfile s V)) := by
            refine Finset.sum_congr rfl fun s _ => firstHarmonicIm_cyclicShift s1 (cyclicShiftProfile s V)
      _ = Real.sin θ * X + Real.cos θ * Y := by
            rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum]
  have hTreal : (2 : ℝ) ≤ (T : ℝ) := by exact_mod_cast hT2
  have hTpos : (0 : ℝ) < (T : ℝ) := by linarith
  have hθ_pos : 0 < θ := by
    dsimp [θ, s1]
    positivity
  have hθ_le_pi : θ ≤ Real.pi := by
    dsimp [θ, s1]
    rw [Nat.cast_one, mul_one, div_le_iff₀ hTpos]
    nlinarith [Real.pi_pos]
  have hcos_lt_one : Real.cos θ < 1 := by
    have hstrict := Real.strictAntiOn_cos (Set.left_mem_Icc.mpr Real.pi_pos.le) ⟨hθ_pos.le, hθ_le_pi⟩ hθ_pos
    simpa [Real.cos_zero] using hstrict
  have hnorm0 : 2 * (1 - Real.cos θ) * (X ^ 2 + Y ^ 2) = 0 := by
    have h1 : (1 - Real.cos θ) * X + Real.sin θ * Y = 0 := by linarith
    have h2 : -Real.sin θ * X + (1 - Real.cos θ) * Y = 0 := by linarith
    have hsq : ((1 - Real.cos θ) * X + Real.sin θ * Y) ^ 2 +
        (-Real.sin θ * X + (1 - Real.cos θ) * Y) ^ 2 = 0 := by
      rw [h1, h2]; ring
    have halg : ((1 - Real.cos θ) * X + Real.sin θ * Y) ^ 2 +
        (-Real.sin θ * X + (1 - Real.cos θ) * Y) ^ 2 =
        ((1 - Real.cos θ) ^ 2 + Real.sin θ ^ 2) * (X ^ 2 + Y ^ 2) := by ring
    have hcs : (1 - Real.cos θ) ^ 2 + Real.sin θ ^ 2 = 2 * (1 - Real.cos θ) := by
      have ht := Real.cos_sq_add_sin_sq θ
      nlinarith
    rw [halg, hcs] at hsq
    exact hsq
  have hfac_pos : 0 < 2 * (1 - Real.cos θ) := by linarith
  have hXY0 : X ^ 2 + Y ^ 2 = 0 := (mul_eq_zero.mp hnorm0).resolve_left hfac_pos.ne'
  have hX0 : X = 0 := by nlinarith [sq_nonneg X, sq_nonneg Y]
  have hY0 : Y = 0 := by nlinarith [sq_nonneg X, sq_nonneg Y]
  exact ⟨hX0, hY0⟩

/-- **Part 1 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(1A) Exact `Z_T` Group Action & Parseval Invariance:** `cyclicShiftProfile` has identity `0`
  and group composition law `shift s₂ (shift s₁ V) = shift (s₁ + s₂) V`, and preserves
  `totalSliceVolume`, `profileVarianceQ`, `participationRatioT`, `scaleInvariantQ`, and
  `jointScaleInvariantQ` identically for all `T, w_b, s, V, B`;
- **(1B) Exact First-Harmonic `SO(2)` Rotation & Magnitude Invariance:** `cyclicShiftProfile s V`
  rotates `(firstHarmonicRe V, firstHarmonicIm V)` by angle `2π s / T`, leaving both
  `firstHarmonicNormSq` and `firstHarmonicNorm` (`|H_1|`) strictly invariant;
- **(1C) Exact `Z_T` Orbit-Averaging Uniformity & Phase Cancellation:** summing `cyclicShiftProfile s V`
  over all `s : Fin T` yields the exact constant slice value `totalSliceVolume V` at every `t : Fin T`,
  and for every `T ≥ 2` the orbit-averaged first harmonic vanishes identically
  (`∑_s Re(H_1(shift_s V)) = 0 ∧ ∑_s Im(H_1(shift_s V)) = 0`). -/
theorem cyclic_time_shift_invariance_first_harmonic_rotation_and_phase_cancellation_law :
    (∀ (T : ℕ) (hT : 0 < T) (V : Fin T → ℝ),
      cyclicShiftProfile ⟨0, hT⟩ V = V) ∧
    (∀ (T : ℕ) (s₁ s₂ : Fin T) (V : Fin T → ℝ),
      cyclicShiftProfile s₂ (cyclicShiftProfile s₁ V) = cyclicShiftProfile (cyclicAddIdx s₁ s₂) V) ∧
    (∀ (T : ℕ) (w_b : ℝ) (s : Fin T) (V B : Fin T → ℝ),
      totalSliceVolume (cyclicShiftProfile s V) = totalSliceVolume V ∧
      profileVarianceQ (cyclicShiftProfile s V) = profileVarianceQ V ∧
      participationRatioT (cyclicShiftProfile s V) = participationRatioT V ∧
      scaleInvariantQ (cyclicShiftProfile s V) = scaleInvariantQ V ∧
      jointScaleInvariantQ w_b (cyclicShiftProfile s V) (cyclicShiftProfile s B) =
        jointScaleInvariantQ w_b V B) ∧
    (∀ (T : ℕ) (s : Fin T) (V : Fin T → ℝ),
      firstHarmonicRe (cyclicShiftProfile s V) =
        Real.cos (2 * Real.pi * (s.val : ℝ) / (T : ℝ)) * firstHarmonicRe V -
        Real.sin (2 * Real.pi * (s.val : ℝ) / (T : ℝ)) * firstHarmonicIm V ∧
      firstHarmonicIm (cyclicShiftProfile s V) =
        Real.sin (2 * Real.pi * (s.val : ℝ) / (T : ℝ)) * firstHarmonicRe V +
        Real.cos (2 * Real.pi * (s.val : ℝ) / (T : ℝ)) * firstHarmonicIm V ∧
      firstHarmonicNormSq (cyclicShiftProfile s V) = firstHarmonicNormSq V ∧
      firstHarmonicNorm (cyclicShiftProfile s V) = firstHarmonicNorm V) ∧
    (∀ (T : ℕ) (V : Fin T → ℝ) (t : Fin T),
      (∑ s : Fin T, cyclicShiftProfile s V t) = totalSliceVolume V) ∧
    (∀ (T : ℕ), 2 ≤ T → ∀ (V : Fin T → ℝ),
      (∑ s : Fin T, firstHarmonicRe (cyclicShiftProfile s V)) = 0 ∧
      (∑ s : Fin T, firstHarmonicIm (cyclicShiftProfile s V)) = 0) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro T hT V; exact cyclicShiftProfile_zero hT V
  · intro T s₁ s₂ V; exact cyclicShiftProfile_add s₁ s₂ V
  · intro T w_b s V B
    exact ⟨totalSliceVolume_cyclicShift s V, profileVarianceQ_cyclicShift s V,
      participationRatioT_cyclicShift s V, scaleInvariantQ_cyclicShift s V,
      jointScaleInvariantQ_cyclicShift w_b s V B⟩
  · intro T s V
    have hnsq := firstHarmonicNormSq_cyclicShift s V
    refine ⟨firstHarmonicRe_cyclicShift s V, firstHarmonicIm_cyclicShift s V, hnsq, ?_⟩
    unfold firstHarmonicNorm
    rw [hnsq]
  · intro T V t; exact orbit_sum_cyclicShiftProfile V t
  · intro T hT2 V; exact orbit_sum_firstHarmonic_zero hT2 V

end Part1CyclicTimeShiftAndFirstHarmonicLaw

/-! ##########################################################################################
    PART 2: MODE-SELECTIVE 10-PARAM BIPOLAR ACTION, m=1 VS m=2 DISCRIMINATION & Z_T DEO BALANCE
    ########################################################################################## -/

section Part2ModeSelectiveTenParamAndZtShiftedDeo

/-- Concrete single-blob (`m = 1`) profile `![a, b, b, b]` on `Fin 4`. -/
def singleBlobProfile4 (a b : ℝ) : Fin 4 → ℝ :=
  ![a, b, b, b]

/-- Unified 10-parameter `(κ_0, K_4, Δ, ε, V, α, c, λ_q, γ_B, λ_{R1})` 4D CDT action combining:
- Exact bare 4D CDT action `cdtTotalN4Action`,
- Strictly convex Parseval umbrella `α (q̃ - c)^2 + λ_q q̃ + γ_B B(q̃)` (Module 124), and
- Mode-selective first-harmonic single-blob coupling `-λ_{R1} |H_1|` (`λ_{R1} > 0` selects `m = 1`
  single droplets over `m = 2` antipodal two-blob states while remaining `100%` `Z_T`-invariant). -/
def modeSelective10Action
    (k0 K4 dl eps V α c lam_q γ_B lam_r1 N0 N41 N32 qt Bval r1_raw : ℝ) : ℝ :=
  umbMucaCdtAction k0 K4 dl eps V α c lam_q γ_B N0 N41 N32 qt Bval - lam_r1 * r1_raw

/-- Exact pairwise swap action difference `(S(A@b) + S(B@a)) - (S(A@a) + S(B@b))` for the
10-parameter `modeSelective10Action` family. -/
def modeSelective10SwapDeltaS
    (k0a K4a dla epsa Va αa ca lama γa lr1a
     k0b K4b dlb epsb Vb αb cb lamb γb lr1b
     N0A N41A N32A qtA BA r1A N0B N41B N32B qtB BB r1B : ℝ) : ℝ :=
  (modeSelective10Action k0b K4b dlb epsb Vb αb cb lamb γb lr1b N0A N41A N32A qtA BA r1A +
   modeSelective10Action k0a K4a dla epsa Va αa ca lama γa lr1a N0B N41B N32B qtB BB r1B) -
  (modeSelective10Action k0a K4a dla epsa Va αa ca lama γa lr1a N0A N41A N32A qtA BA r1A +
   modeSelective10Action k0b K4b dlb epsb Vb αb cb lamb γb lr1b N0B N41B N32B qtB BB r1B)

/-- Uniform symmetry-orbit Markov transition kernel over a finite family of bijections
`act : G → α ≃ α`: `K_sym(x, y) = (1 / |G|) ∑_{g : G} 1_{act g x = y}`. -/
def uniformSymmetryKernel {α G : Type*} [Fintype α] [DecidableEq α] [Fintype G]
    (act : G → α ≃ α) (x y : α) : ℝ :=
  (∑ g : G, if act g x = y then (1 : ℝ) else 0) / (Fintype.card G : ℝ)

private lemma twoBlobProfile4_firstHarmonic (a b : ℝ) :
    firstHarmonicRe (twoBlobProfile4 a b) = 0 ∧
    firstHarmonicIm (twoBlobProfile4 a b) = 0 ∧
    firstHarmonicNorm (twoBlobProfile4 a b) = 0 := by
  have hre : firstHarmonicRe (twoBlobProfile4 a b) = 0 := by
    unfold firstHarmonicRe twoBlobProfile4
    rw [Fin.sum_univ_four]
    simp only [Fin.val_zero, Fin.val_one, Fin.val_two]
    have h0 : 2 * Real.pi * ((0 : ℕ) : ℝ) / ((4 : ℕ) : ℝ) = 0 := by ring
    have h1 : 2 * Real.pi * ((1 : ℕ) : ℝ) / ((4 : ℕ) : ℝ) = Real.pi / 2 := by norm_num; ring
    have h2 : 2 * Real.pi * ((2 : ℕ) : ℝ) / ((4 : ℕ) : ℝ) = Real.pi := by norm_num; ring
    have h3 : 2 * Real.pi * (((3 : Fin 4).val : ℕ) : ℝ) / ((4 : ℕ) : ℝ) = 3 * Real.pi / 2 := by
      norm_num; ring
    have hcos3 : Real.cos (3 * Real.pi / 2) = 0 := by
      have : 3 * Real.pi / 2 = Real.pi / 2 + Real.pi := by ring
      rw [this, Real.cos_add_pi, Real.cos_pi_div_two, neg_zero]
    rw [h0, h1, h2, h3, Real.cos_zero, Real.cos_pi_div_two, Real.cos_pi, hcos3]
    simp
  have him : firstHarmonicIm (twoBlobProfile4 a b) = 0 := by
    unfold firstHarmonicIm twoBlobProfile4
    rw [Fin.sum_univ_four]
    simp only [Fin.val_zero, Fin.val_one, Fin.val_two]
    have h0 : 2 * Real.pi * ((0 : ℕ) : ℝ) / ((4 : ℕ) : ℝ) = 0 := by ring
    have h1 : 2 * Real.pi * ((1 : ℕ) : ℝ) / ((4 : ℕ) : ℝ) = Real.pi / 2 := by norm_num; ring
    have h2 : 2 * Real.pi * ((2 : ℕ) : ℝ) / ((4 : ℕ) : ℝ) = Real.pi := by norm_num; ring
    have h3 : 2 * Real.pi * (((3 : Fin 4).val : ℕ) : ℝ) / ((4 : ℕ) : ℝ) = 3 * Real.pi / 2 := by
      norm_num; ring
    have hsin3 : Real.sin (3 * Real.pi / 2) = -1 := by
      have : 3 * Real.pi / 2 = Real.pi / 2 + Real.pi := by ring
      rw [this, Real.sin_add_pi, Real.sin_pi_div_two]
    rw [h0, h1, h2, h3, Real.sin_zero, Real.sin_pi_div_two, Real.sin_pi, hsin3]
    simp
  refine ⟨hre, him, ?_⟩
  unfold firstHarmonicNorm firstHarmonicNormSq
  rw [hre, him]
  norm_num

private lemma singleBlobProfile4_firstHarmonic (a b : ℝ) (hab : b < a) :
    firstHarmonicRe (singleBlobProfile4 a b) = a - b ∧
    firstHarmonicIm (singleBlobProfile4 a b) = 0 ∧
    firstHarmonicNorm (singleBlobProfile4 a b) = a - b := by
  have hre : firstHarmonicRe (singleBlobProfile4 a b) = a - b := by
    unfold firstHarmonicRe singleBlobProfile4
    rw [Fin.sum_univ_four]
    simp only [Fin.val_zero, Fin.val_one, Fin.val_two, Matrix.cons_val_zero, Matrix.cons_val_one]
    have h0 : 2 * Real.pi * ((0 : ℕ) : ℝ) / ((4 : ℕ) : ℝ) = 0 := by ring
    have h1 : 2 * Real.pi * ((1 : ℕ) : ℝ) / ((4 : ℕ) : ℝ) = Real.pi / 2 := by norm_num; ring
    have h2 : 2 * Real.pi * ((2 : ℕ) : ℝ) / ((4 : ℕ) : ℝ) = Real.pi := by norm_num; ring
    have h3 : 2 * Real.pi * (((3 : Fin 4).val : ℕ) : ℝ) / ((4 : ℕ) : ℝ) = 3 * Real.pi / 2 := by
      norm_num; ring
    have hcos3 : Real.cos (3 * Real.pi / 2) = 0 := by
      have : 3 * Real.pi / 2 = Real.pi / 2 + Real.pi := by ring
      rw [this, Real.cos_add_pi, Real.cos_pi_div_two, neg_zero]
    rw [h0, h1, h2, h3, Real.cos_zero, Real.cos_pi_div_two, Real.cos_pi, hcos3]
    simp [Matrix.cons_val]
    ring
  have him : firstHarmonicIm (singleBlobProfile4 a b) = 0 := by
    unfold firstHarmonicIm singleBlobProfile4
    rw [Fin.sum_univ_four]
    simp only [Fin.val_zero, Fin.val_one, Fin.val_two, Matrix.cons_val_zero, Matrix.cons_val_one]
    have h0 : 2 * Real.pi * ((0 : ℕ) : ℝ) / ((4 : ℕ) : ℝ) = 0 := by ring
    have h1 : 2 * Real.pi * ((1 : ℕ) : ℝ) / ((4 : ℕ) : ℝ) = Real.pi / 2 := by norm_num; ring
    have h2 : 2 * Real.pi * ((2 : ℕ) : ℝ) / ((4 : ℕ) : ℝ) = Real.pi := by norm_num; ring
    have h3 : 2 * Real.pi * (((3 : Fin 4).val : ℕ) : ℝ) / ((4 : ℕ) : ℝ) = 3 * Real.pi / 2 := by
      norm_num; ring
    have hsin3 : Real.sin (3 * Real.pi / 2) = -1 := by
      have : 3 * Real.pi / 2 = Real.pi / 2 + Real.pi := by ring
      rw [this, Real.sin_add_pi, Real.sin_pi_div_two]
    rw [h0, h1, h2, h3, Real.sin_zero, Real.sin_pi_div_two, Real.sin_pi, hsin3]
    simp [Matrix.cons_val]
  refine ⟨hre, him, ?_⟩
  unfold firstHarmonicNorm firstHarmonicNormSq
  rw [hre, him]
  have hpos : 0 ≤ a - b := by linarith
  simpa using Real.sqrt_sq hpos

private lemma preservesStationary_markovComp {α : Type*} [Fintype α]
    {π : α → ℝ} {K₁ K₂ : α → α → ℝ}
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
          refine Finset.sum_congr rfl fun y _ => by rw [Finset.sum_mul]
    _ = ∑ y : α, π y * K₂ y z := by
          refine Finset.sum_congr rfl fun y _ => by rw [h1 y]
    _ = π z := h2 z

private lemma uniformSymmetryKernel_preservesStationary {α G : Type*}
    [Fintype α] [DecidableEq α] [Fintype G] [Nonempty G]
    (π : α → ℝ) (act : G → α ≃ α)
    (hinv : ∀ (g : G) (x : α), π (act g x) = π x) :
    rowStochastic (uniformSymmetryKernel act) ∧
    preservesStationary π (uniformSymmetryKernel act) := by
  have hGpos : (0 : ℝ) < (Fintype.card G : ℝ) := by exact_mod_cast Fintype.card_pos (α := G)
  have hGne : (Fintype.card G : ℝ) ≠ 0 := hGpos.ne'
  refine ⟨?_, ?_⟩
  · intro x
    unfold uniformSymmetryKernel
    rw [← Finset.sum_div, Finset.sum_comm]
    have hinner : ∀ g : G, (∑ y : α, if act g x = y then (1 : ℝ) else 0) = 1 := by
      intro g
      simp
    simp_rw [hinner]
    simp [hGne]
  · intro y
    unfold uniformSymmetryKernel
    calc
      (∑ x : α, π x * ((∑ g : G, if act g x = y then (1 : ℝ) else 0) / (Fintype.card G : ℝ)))
        = (∑ x : α, ∑ g : G, π x * (if act g x = y then (1 : ℝ) else 0)) / (Fintype.card G : ℝ) := by
            rw [Finset.sum_div]
            refine Finset.sum_congr rfl fun x _ => ?_
            rw [mul_div_assoc', Finset.mul_sum]
      _ = (∑ g : G, ∑ x : α, π x * (if act g x = y then (1 : ℝ) else 0)) / (Fintype.card G : ℝ) := by
            rw [Finset.sum_comm]
      _ = (∑ g : G, π y) / (Fintype.card G : ℝ) := by
            congr 1
            refine Finset.sum_congr rfl fun g _ => ?_
            have hsingle :
                (∑ x : α, π x * (if act g x = y then (1 : ℝ) else 0)) =
                  π ((act g).symm y) := by
              have hrew : ∀ x : α,
                  π x * (if act g x = y then (1 : ℝ) else 0) =
                    if x = (act g).symm y then π x else 0 := by
                intro x
                by_cases hx : x = (act g).symm y
                · subst hx; simp
                · have hne : act g x ≠ y := by
                    intro hEq
                    exact hx ((act g).eq_symm_apply.mpr hEq)
                  simp [hx, hne]
              simp_rw [hrew]
              simp
            rw [hsingle]
            have hsym := hinv g ((act g).symm y)
            simpa using hsym.symm
      _ = π y := by
            simp [mul_div_cancel_left₀ _ hGne]

/-- **Part 2 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(2A) Exact Interior Physical-Slot Unbiased Reduction & `m = 1` vs `m = 2` Mode Selection:**
  - `modeSelective10Action` reduces identically to bare `cdtTotalN4Action` at
    `(α, λ_q, γ_B, λ_{R1}) = (0, 0, 0, 0)` for arbitrary `(c, qt, Bval, r1_raw)`;
  - On `Fin 4` with `b < a`, `firstHarmonicNorm (twoBlobProfile4 a b) = 0` whereas
    `firstHarmonicNorm (singleBlobProfile4 a b) = a - b > 0`, so any `λ_{R1} > 0` strictly favors
    the single-blob `m = 1` droplet over the antipodal two-blob `m = 2` configuration by exact
    action gap `-λ_{R1} (a - b) < 0`;
- **(2B) Exact `Z_T`-Shift Invariance, Identical Top-Reservoir Swap Invariance & 10-Param Swap DB:**
  - Evaluating `modeSelective10Action` on `(cyclicShiftProfile s V, cyclicShiftProfile s B)` gives
    exact zero action change (`ΔS = 0`) and exact Metropolis acceptance `min 1 (exp 0) = 1`;
  - Swapping two identical top-reservoir slots gives `modeSelective10SwapDeltaS = 0` and exact
    Metropolis acceptance `min 1 (exp 0) = 1`;
  - For arbitrary 10-parameter slot pairs, `modeSelective10SwapDeltaS` is antisymmetric under
    `A ↔ B` and satisfies exact pairwise Metropolis detailed balance;
- **(2C) Exact Stationary Global Balance of `Z_T`-Shifted Composite DEO:**
  - Any bijective symmetry-orbit kernel `uniformSymmetryKernel act` leaving `π` invariant is row-stochastic
    and preserves `π`;
  - Whenever `K_loc`, `K_shift`, `P_even`, `P_odd` each preserve `π`, the composite `Z_T`-shifted
    DEO cycle `deoRoundKernel (markovComp K_loc K_shift) P_even P_odd` preserves `π` identically. -/
theorem mode_selective_ten_param_bipolar_swap_db_and_zt_shifted_deo_stationarity_law :
    (∀ k0 K4 dl eps V c N0 N41 N32 qt Bval r1_raw : ℝ,
      modeSelective10Action k0 K4 dl eps V 0 c 0 0 0 N0 N41 N32 qt Bval r1_raw =
        cdtTotalN4Action k0 K4 dl eps V N0 N41 N32) ∧
    (∀ a b lam_r1 : ℝ, b < a → 0 < lam_r1 →
      firstHarmonicNorm (twoBlobProfile4 a b) = 0 ∧
      firstHarmonicNorm (singleBlobProfile4 a b) = a - b ∧
      -lam_r1 * firstHarmonicNorm (singleBlobProfile4 a b) <
        -lam_r1 * firstHarmonicNorm (twoBlobProfile4 a b)) ∧
    (∀ (T : ℕ) (w_b k0 K4 dl eps V_tgt α c lam_q γ_B lam_r1 N0 N41 N32 Bval : ℝ)
       (s : Fin T) (V B : Fin T → ℝ),
      let S0 := modeSelective10Action k0 K4 dl eps V_tgt α c lam_q γ_B lam_r1 N0 N41 N32
        (jointScaleInvariantQ w_b V B) Bval (firstHarmonicNorm V)
      let S1 := modeSelective10Action k0 K4 dl eps V_tgt α c lam_q γ_B lam_r1 N0 N41 N32
        (jointScaleInvariantQ w_b (cyclicShiftProfile s V) (cyclicShiftProfile s B)) Bval
        (firstHarmonicNorm (cyclicShiftProfile s V))
      S1 = S0 ∧ min (1 : ℝ) (Real.exp (-(S1 - S0))) = 1) ∧
    (∀ k0 K4 dl eps V α c lam_q γ_B lam_r1
       N0A N41A N32A qtA BA r1A N0B N41B N32B qtB BB r1B : ℝ,
      let dS := modeSelective10SwapDeltaS k0 K4 dl eps V α c lam_q γ_B lam_r1
        k0 K4 dl eps V α c lam_q γ_B lam_r1
        N0A N41A N32A qtA BA r1A N0B N41B N32B qtB BB r1B
      dS = 0 ∧ min (1 : ℝ) (Real.exp (-dS)) = 1) ∧
    (∀ k0a K4a dla epsa Va αa ca lama γa lr1a
       k0b K4b dlb epsb Vb αb cb lamb γb lr1b
       N0A N41A N32A qtA BA r1A N0B N41B N32B qtB BB r1B : ℝ,
      let Saa := modeSelective10Action k0a K4a dla epsa Va αa ca lama γa lr1a N0A N41A N32A qtA BA r1A
      let Sbb := modeSelective10Action k0b K4b dlb epsb Vb αb cb lamb γb lr1b N0B N41B N32B qtB BB r1B
      let Sab := modeSelective10Action k0b K4b dlb epsb Vb αb cb lamb γb lr1b N0A N41A N32A qtA BA r1A
      let Sba := modeSelective10Action k0a K4a dla epsa Va αa ca lama γa lr1a N0B N41B N32B qtB BB r1B
      let dS_fwd := modeSelective10SwapDeltaS k0a K4a dla epsa Va αa ca lama γa lr1a
          k0b K4b dlb epsb Vb αb cb lamb γb lr1b N0A N41A N32A qtA BA r1A N0B N41B N32B qtB BB r1B
      let dS_rev := modeSelective10SwapDeltaS k0a K4a dla epsa Va αa ca lama γa lr1a
          k0b K4b dlb epsb Vb αb cb lamb γb lr1b N0B N41B N32B qtB BB r1B N0A N41A N32A qtA BA r1A
      dS_rev = -dS_fwd ∧
      Real.exp (-(Saa + Sbb)) * min 1 (Real.exp (-dS_fwd)) =
        Real.exp (-(Sab + Sba)) * min 1 (Real.exp dS_fwd)) ∧
    (∀ {α G : Type} [Fintype α] [DecidableEq α] [Fintype G] [Nonempty G]
       (π : α → ℝ) (act : G → α ≃ α) (K_loc P_even P_odd : α → α → ℝ),
      (∀ (g : G) (x : α), π (act g x) = π x) →
      preservesStationary π K_loc →
      preservesStationary π P_even →
      preservesStationary π P_odd →
      rowStochastic (uniformSymmetryKernel act) ∧
      preservesStationary π (uniformSymmetryKernel act) ∧
      preservesStationary π
        (deoRoundKernel (markovComp K_loc (uniformSymmetryKernel act)) P_even P_odd)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro k0 K4 dl eps V c N0 N41 N32 qt Bval r1_raw
    unfold modeSelective10Action umbMucaCdtAction convexUmbrellaPotential
    ring
  · intro a b lam_r1 hab hlam
    have h2 := twoBlobProfile4_firstHarmonic a b
    have h1 := singleBlobProfile4_firstHarmonic a b hab
    refine ⟨h2.2.2, h1.2.2, ?_⟩
    rw [h2.2.2, h1.2.2]
    nlinarith
  · intro T w_b k0 K4 dl eps V_tgt α c lam_q γ_B lam_r1 N0 N41 N32 Bval s V B
    dsimp only
    have hqt := jointScaleInvariantQ_cyclicShift w_b s V B
    have hr1 : firstHarmonicNorm (cyclicShiftProfile s V) = firstHarmonicNorm V := by
      unfold firstHarmonicNorm
      rw [firstHarmonicNormSq_cyclicShift]
    have hEq :
        modeSelective10Action k0 K4 dl eps V_tgt α c lam_q γ_B lam_r1 N0 N41 N32
          (jointScaleInvariantQ w_b (cyclicShiftProfile s V) (cyclicShiftProfile s B)) Bval
          (firstHarmonicNorm (cyclicShiftProfile s V)) =
        modeSelective10Action k0 K4 dl eps V_tgt α c lam_q γ_B lam_r1 N0 N41 N32
          (jointScaleInvariantQ w_b V B) Bval (firstHarmonicNorm V) := by
      rw [hqt, hr1]
    refine ⟨hEq, ?_⟩
    rw [hEq, sub_self, neg_zero, Real.exp_zero, min_self]
  · intro k0 K4 dl eps V α c lam_q γ_B lam_r1
          N0A N41A N32A qtA BA r1A N0B N41B N32B qtB BB r1B
    dsimp only
    have hdS :
        modeSelective10SwapDeltaS k0 K4 dl eps V α c lam_q γ_B lam_r1
          k0 K4 dl eps V α c lam_q γ_B lam_r1
          N0A N41A N32A qtA BA r1A N0B N41B N32B qtB BB r1B = 0 := by
      unfold modeSelective10SwapDeltaS
      ring
    refine ⟨hdS, ?_⟩
    rw [hdS, neg_zero, Real.exp_zero, min_self]
  · intro k0a K4a dla epsa Va αa ca lama γa lr1a
          k0b K4b dlb epsb Vb αb cb lamb γb lr1b
          N0A N41A N32A qtA BA r1A N0B N41B N32B qtB BB r1B
    dsimp only
    set Saa := modeSelective10Action k0a K4a dla epsa Va αa ca lama γa lr1a N0A N41A N32A qtA BA r1A
    set Sbb := modeSelective10Action k0b K4b dlb epsb Vb αb cb lamb γb lr1b N0B N41B N32B qtB BB r1B
    set Sab := modeSelective10Action k0b K4b dlb epsb Vb αb cb lamb γb lr1b N0A N41A N32A qtA BA r1A
    set Sba := modeSelective10Action k0a K4a dla epsa Va αa ca lama γa lr1a N0B N41B N32B qtB BB r1B
    have hrev :
        modeSelective10SwapDeltaS k0a K4a dla epsa Va αa ca lama γa lr1a
          k0b K4b dlb epsb Vb αb cb lamb γb lr1b
          N0B N41B N32B qtB BB r1B N0A N41A N32A qtA BA r1A =
        -modeSelective10SwapDeltaS k0a K4a dla epsa Va αa ca lama γa lr1a
          k0b K4b dlb epsb Vb αb cb lamb γb lr1b
          N0A N41A N32A qtA BA r1A N0B N41B N32B qtB BB r1B := by
      unfold modeSelective10SwapDeltaS
      ring
    refine ⟨hrev, ?_⟩
    set dS := (Sab + Sba) - (Saa + Sbb)
    change Real.exp (-(Saa + Sbb)) * min 1 (Real.exp (-dS)) =
      Real.exp (-(Sab + Sba)) * min 1 (Real.exp dS)
    by_cases hd : 0 ≤ dS
    · have h1 : Real.exp (-dS) ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
      have h2 : 1 ≤ Real.exp dS := Real.one_le_exp hd
      rw [min_eq_right h1, min_eq_left h2, mul_one, ← Real.exp_add]
      congr 1
      dsimp [dS]; ring
    · have hlt : dS < 0 := lt_of_not_ge hd
      have h1 : 1 ≤ Real.exp (-dS) := Real.one_le_exp (by linarith)
      have h2 : Real.exp dS ≤ 1 := Real.exp_le_one_iff.mpr hlt.le
      rw [min_eq_left h1, min_eq_right h2, mul_one, ← Real.exp_add]
      congr 1
      dsimp [dS]; ring
  · intro α G _ _ _ _ π act K_loc P_even P_odd hinv hloc heven hodd
    have hsym := uniformSymmetryKernel_preservesStationary π act hinv
    refine ⟨hsym.1, hsym.2, ?_⟩
    unfold deoRoundKernel
    have hstep := preservesStationary_markovComp hloc hsym.2
    have h1 := preservesStationary_markovComp hstep heven
    have h2 := preservesStationary_markovComp h1 hstep
    exact preservesStationary_markovComp h2 hodd

end Part2ModeSelectiveTenParamAndZtShiftedDeo

/-! ##########################################################################################
    PART 3: TWO-SIDED INTERIOR-PHYSICAL QUALIFICATION, UNIT-STEP CROSSING & LIVING CLOSURE
    ########################################################################################## -/

section Part3TwoSidedInteriorPhysicalQualificationAndLivingClosure

/-- Strengthened Module 125 two-sided interior-physical continuum qualification predicate:
extends Module 124's `continuumPointQualified124` by requiring a strictly interior physical slot
`0 < k_phys ∧ k_phys + 1 < M` with exact zero physical-slot bias
`α_phys = 0 ∧ lam_q_phys = 0 ∧ γ_B_phys = 0 ∧ lam_r1_phys = 0`. -/
def continuumPointQualified125
    (T_blob T : ℝ) (rt_min k_phys M : ℕ)
    (gap tol half_drift drift_tol
     top_pr_t pr_t_min top_r1 top_r1_max
     top_pr_b pr_b_min top_b1 top_b1_max
     α_phys lam_q_phys γ_B_phys lam_r1_phys : ℝ) : Prop :=
  continuumPointQualified124 T_blob T rt_min gap tol half_drift drift_tol
      top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max ∧
  0 < k_phys ∧ k_phys + 1 < M ∧
  α_phys = 0 ∧ lam_q_phys = 0 ∧ γ_B_phys = 0 ∧ lam_r1_phys = 0

/-- Strengthened Module 125 two-sided interior-physical Living joint closure predicate:
extends Module 124's `livingJointClosure124` by requiring an exact zero-bias interior physical slot
`0 < k_phys ∧ k_phys + 1 < M ∧ α_phys = 0 ∧ lam_q_phys = 0 ∧ γ_B_phys = 0 ∧ lam_r1_phys = 0`. -/
def livingJointClosure125
    (K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol : ℝ)
    (rt_min k_phys M : ℕ)
    (top_pr_t pr_t_min top_r1 top_r1_max
     top_pr_b pr_b_min top_b1 top_b1_max
     α_phys lam_q_phys γ_B_phys lam_r1_phys : ℝ) : Prop :=
  livingJointClosure124 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
      rt_min top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max ∧
  0 < k_phys ∧ k_phys + 1 < M ∧
  α_phys = 0 ∧ lam_q_phys = 0 ∧ γ_B_phys = 0 ∧ lam_r1_phys = 0

private lemma nat_unit_step_up_crossing (f : ℕ → ℕ) (n k : ℕ)
    (hstep : ∀ i < n, f (i + 1) ≤ f i + 1) (h0 : f 0 ≤ k) (hn : k ≤ f n) :
    ∃ i ≤ n, f i = k := by
  induction n with
  | zero =>
    exact ⟨0, le_rfl, Nat.le_antisymm h0 hn⟩
  | succ m ih =>
    by_cases hm : k ≤ f m
    · obtain ⟨i, him, hfi⟩ := ih (fun i hi => hstep i (Nat.lt_succ_of_lt hi)) hm
      exact ⟨i, Nat.le_succ_of_le him, hfi⟩
    · have hlt : f m < k := Nat.lt_of_not_ge hm
      have hle : f (m + 1) ≤ f m + 1 := hstep m (Nat.lt_succ_self m)
      have heq : f (m + 1) = k := by omega
      exact ⟨m + 1, le_rfl, heq⟩

private lemma nat_unit_step_down_crossing (f : ℕ → ℕ) (n k : ℕ)
    (hstep : ∀ i < n, f i ≤ f (i + 1) + 1) (h0 : k ≤ f 0) (hn : f n ≤ k) :
    ∃ i ≤ n, f i = k := by
  induction n with
  | zero =>
    exact ⟨0, le_rfl, Nat.le_antisymm hn h0⟩
  | succ m ih =>
    by_cases hm : f m ≤ k
    · obtain ⟨i, him, hfi⟩ := ih (fun i hi => hstep i (Nat.lt_succ_of_lt hi)) hm
      exact ⟨i, Nat.le_succ_of_le him, hfi⟩
    · have hgt : k < f m := Nat.lt_of_not_ge hm
      have hle : f m ≤ f (m + 1) + 1 := hstep m (Nat.lt_succ_self m)
      have heq : f (m + 1) = k := by omega
      exact ⟨m + 1, le_rfl, heq⟩

/-- **Part 3 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(3A) Strict Monotonicity Hierarchy:** `continuumPointQualified125` strictly implies Modules
  `124`, `123`, `122`, and `120` qualification;
- **(3B) Strict Disqualification of Any Physical-Slot Bias or Module 124 Gate Failure:** any
  non-zero physical-slot bias (`α_phys ≠ 0 ∨ lam_q_phys ≠ 0 ∨ γ_B_phys ≠ 0 ∨ lam_r1_phys ≠ 0`),
  non-interior placement (`k_phys = 0 ∨ M ≤ k_phys + 1`), or any Module 124 gate failure strictly
  disqualifies `continuumPointQualified125`;
- **(3C) Discrete Nearest-Neighbor Interior Crossing Theorem:** every unit-step walker path from
  the nucleation endpoint `0` to the flat top reservoir `M - 1` (and symmetrically from `M - 1` back
  to `0`) necessarily visits the exact unbiased interior physical slot `k_phys` in both directions;
- **(3D) Verified Two-Sided Living Joint Closure:** `livingJointClosure125` strictly implies
  `livingJointClosure124`, bare-coupling separation `max K_A K_B < K_1`, spatial midpoint error
  `≤ tol_R1 / 2`, `rt_min ≥ 2`, full spatial+sandwich top-slot flattening, and exact zero
  physical-slot bias. -/
theorem two_sided_interior_physical_qualification_crossing_and_living_closure_law :
    (∀ T_blob T : ℝ, ∀ rt_min k_phys M : ℕ,
      ∀ gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max
        top_pr_b pr_b_min top_b1 top_b1_max
        α_phys lam_q_phys γ_B_phys lam_r1_phys : ℝ,
      continuumPointQualified125 T_blob T rt_min k_phys M gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
        α_phys lam_q_phys γ_B_phys lam_r1_phys →
      continuumPointQualified124 T_blob T rt_min gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max ∧
      continuumPointQualified123 T_blob T rt_min gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max ∧
      continuumPointQualified122 T_blob T rt_min gap tol half_drift drift_tol ∧
      continuumPointQualified T_blob T rt_min gap tol) ∧
    (∀ T_blob T : ℝ, ∀ rt_min k_phys M : ℕ,
      ∀ gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max
        top_pr_b pr_b_min top_b1 top_b1_max
        α_phys lam_q_phys γ_B_phys lam_r1_phys : ℝ,
      (α_phys ≠ 0 ∨ lam_q_phys ≠ 0 ∨ γ_B_phys ≠ 0 ∨ lam_r1_phys ≠ 0 ∨
        k_phys = 0 ∨ M ≤ k_phys + 1 ∨
        ¬ continuumPointQualified124 T_blob T rt_min gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max) →
      ¬ continuumPointQualified125 T_blob T rt_min k_phys M gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
        α_phys lam_q_phys γ_B_phys lam_r1_phys) ∧
    ((∀ (f : ℕ → ℕ) (n k_phys M : ℕ),
        0 < k_phys → k_phys + 1 < M →
        (∀ i < n, f (i + 1) ≤ f i + 1) →
        f 0 = 0 → f n = M - 1 →
        ∃ i ≤ n, f i = k_phys) ∧
      (∀ (g : ℕ → ℕ) (n k_phys M : ℕ),
        0 < k_phys → k_phys + 1 < M →
        (∀ i < n, g i ≤ g (i + 1) + 1) →
        g 0 = M - 1 → g n = 0 →
        ∃ i ≤ n, g i = k_phys)) ∧
    (∀ K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol : ℝ,
      ∀ rt_min k_phys M : ℕ,
      ∀ top_pr_t pr_t_min top_r1 top_r1_max
        top_pr_b pr_b_min top_b1 top_b1_max
        α_phys lam_q_phys γ_B_phys lam_r1_phys : ℝ,
      livingJointClosure125 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
        rt_min k_phys M top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
        α_phys lam_q_phys γ_B_phys lam_r1_phys →
      max K_A K_B < K_1 ∧
      |R1_A - (R1_A + R1_B) / 2| ≤ tol_R1 / 2 ∧
      |R1_B - (R1_A + R1_B) / 2| ≤ tol_R1 / 2 ∧
      2 ≤ rt_min ∧
      pr_t_min ≤ top_pr_t ∧ top_r1 ≤ top_r1_max ∧
      pr_b_min ≤ top_pr_b ∧ top_b1 ≤ top_b1_max ∧
      α_phys = 0 ∧ lam_q_phys = 0 ∧ γ_B_phys = 0 ∧ lam_r1_phys = 0) := by
  have h124 := joint_spatial_sandwich_continuum_and_living_verified_closure_law
  refine ⟨?_, ?_, ⟨?_, ?_⟩, ?_⟩
  · intro T_blob T rt_min k_phys M gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
          α_phys lam_q_phys γ_B_phys lam_r1_phys hq
    have hlow := h124.1 T_blob T rt_min gap tol half_drift drift_tol
      top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max hq.1
    exact ⟨hq.1, hlow.1, hlow.2.1, hlow.2.2⟩
  · intro T_blob T rt_min k_phys M gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
          α_phys lam_q_phys γ_B_phys lam_r1_phys hbad hq
    rcases hbad with hα | hlam | hγ | hr1 | hk0 | hkM | h124f
    · exact hα hq.2.2.2.1
    · exact hlam hq.2.2.2.2.1
    · exact hγ hq.2.2.2.2.2.1
    · exact hr1 hq.2.2.2.2.2.2
    · have h0 := hq.2.1; omega
    · have h1 := hq.2.2.1; omega
    · exact h124f hq.1
  · intro f n k_phys M hk0 hkM hstep hf0 hfn
    apply nat_unit_step_up_crossing f n k_phys hstep
    · omega
    · omega
  · intro g n k_phys M hk0 hkM hstep hg0 hgn
    apply nat_unit_step_down_crossing g n k_phys hstep
    · omega
    · omega
  · intro K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
          rt_min k_phys M top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
          α_phys lam_q_phys γ_B_phys lam_r1_phys hj
    have hj124 := h124.2.2 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
      rt_min top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max hj.1
    exact ⟨hj124.1, hj124.2.1, hj124.2.2.1, hj124.2.2.2.1,
      hj124.2.2.2.2.1, hj124.2.2.2.2.2.1, hj124.2.2.2.2.2.2.1, hj124.2.2.2.2.2.2.2,
      hj.2.2.2.1, hj.2.2.2.2.1, hj.2.2.2.2.2.1, hj.2.2.2.2.2.2⟩

end Part3TwoSidedInteriorPhysicalQualificationAndLivingClosure

/-! ##########################################################################################
    PART 4: ROOTED CONSTRUCTIVE BRIDGE & NON-VACUOUS WITNESS (`eft_interface_bridged`)
    ########################################################################################## -/

section Part4RootedBridgeAndWitness

/-- **Part 4A Constructive Rooted Bridge (`root := .rooted`, `eft_interface_bridged`):**
Instantiates any Rung-0 `SubstrateSpec S` (`S.r_4D = 5`) via Module 124 onto **12 explicitly
projected conjuncts**:
1. vacuum `CliffordCLR` equilibrium (`alignedCliffordCLR_U1 S.η 6 (5/6) S.K_4D = 0`),
2. `0 < S.K_4D`,
3. `0 < F_Bessel S.K_4D`,
4. `gammaPPNCohesive (5/3) 1 = 1`,
5. stabilized cohesive equilibrium (`stabilizedCohesiveCellEnergy = 0 ∧ stabilizedCohesiveDerivU = 0`),
6. exact `Z_T` invariance of `jointScaleInvariantQ` and `firstHarmonicNorm` (`|H_1|`),
7. exact `Z_T` orbit-averaging uniform profile (`∑_s shift_s V t = totalSliceVolume V`) and zero
   first-harmonic cancellation (`T ≥ 2`),
8. concrete `Fin 4` single-blob vs antipodal two-blob discrimination (`-lam_r1 |H_1(single)| < -lam_r1 |H_1(twoBlob)|`),
9. exact unbiased interior physical-slot reduction of `modeSelective10Action` at
   `(α, lam_q, γ_B, lam_r1) = (0, 0, 0, 0)` and exact identical top-reservoir swap invariance (`dS = 0, P_acc = 1`),
10. exact 10-parameter pairwise Metropolis swap detailed balance,
11. exact stationary global balance of the composite `Z_T`-shifted DEO cycle
    `deoRoundKernel (markovComp K_loc (uniformSymmetryKernel act)) P_even P_odd`, and
12. discrete unit-step interior crossing (`0 → M-1` visits `k_phys`) + `continuumPointQualified125`
    disqualification via `lam_r1_phys ≠ 0` + `livingJointClosure125` bare-separation, spatial-midpoint,
    `rt_min ≥ 2`, `PR_t`/`PR_b` floor, and zero-bias bounds. -/
theorem four_d_cyclic_time_symmetry_mode_selective_bipolar_and_two_sided_closure_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) :
    alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
    0 < S.K_4D ∧
    0 < F_Bessel S.K_4D ∧
    gammaPPNCohesive (5 / 3) 1 = 1 ∧
    (stabilizedCohesiveCellEnergy 1 0 1 = 0 ∧ stabilizedCohesiveDerivU 1 0 1 = 0) ∧
    (∀ (T : ℕ) (w_b : ℝ) (s : Fin T) (V B : Fin T → ℝ),
      jointScaleInvariantQ w_b (cyclicShiftProfile s V) (cyclicShiftProfile s B) =
        jointScaleInvariantQ w_b V B ∧
      firstHarmonicNorm (cyclicShiftProfile s V) = firstHarmonicNorm V) ∧
    ((∀ (T : ℕ) (V : Fin T → ℝ) (t : Fin T),
        (∑ s : Fin T, cyclicShiftProfile s V t) = totalSliceVolume V) ∧
      (∀ (T : ℕ), 2 ≤ T → ∀ (V : Fin T → ℝ),
        (∑ s : Fin T, firstHarmonicRe (cyclicShiftProfile s V)) = 0 ∧
        (∑ s : Fin T, firstHarmonicIm (cyclicShiftProfile s V)) = 0)) ∧
    (∀ a b lam_r1 : ℝ, b < a → 0 < lam_r1 →
      -lam_r1 * firstHarmonicNorm (singleBlobProfile4 a b) <
        -lam_r1 * firstHarmonicNorm (twoBlobProfile4 a b)) ∧
    ((∀ k0 K4 dl eps V c N0 N41 N32 qt Bval r1_raw : ℝ,
        modeSelective10Action k0 K4 dl eps V 0 c 0 0 0 N0 N41 N32 qt Bval r1_raw =
          cdtTotalN4Action k0 K4 dl eps V N0 N41 N32) ∧
      (∀ k0 K4 dl eps V α c lam_q γ_B lam_r1
         N0A N41A N32A qtA BA r1A N0B N41B N32B qtB BB r1B : ℝ,
        let dS := modeSelective10SwapDeltaS k0 K4 dl eps V α c lam_q γ_B lam_r1
          k0 K4 dl eps V α c lam_q γ_B lam_r1
          N0A N41A N32A qtA BA r1A N0B N41B N32B qtB BB r1B
        dS = 0 ∧ min (1 : ℝ) (Real.exp (-dS)) = 1)) ∧
    (∀ k0a K4a dla epsa Va αa ca lama γa lr1a
       k0b K4b dlb epsb Vb αb cb lamb γb lr1b
       N0A N41A N32A qtA BA r1A N0B N41B N32B qtB BB r1B : ℝ,
      let Saa := modeSelective10Action k0a K4a dla epsa Va αa ca lama γa lr1a N0A N41A N32A qtA BA r1A
      let Sbb := modeSelective10Action k0b K4b dlb epsb Vb αb cb lamb γb lr1b N0B N41B N32B qtB BB r1B
      let Sab := modeSelective10Action k0b K4b dlb epsb Vb αb cb lamb γb lr1b N0A N41A N32A qtA BA r1A
      let Sba := modeSelective10Action k0a K4a dla epsa Va αa ca lama γa lr1a N0B N41B N32B qtB BB r1B
      let dS := modeSelective10SwapDeltaS k0a K4a dla epsa Va αa ca lama γa lr1a
          k0b K4b dlb epsb Vb αb cb lamb γb lr1b N0A N41A N32A qtA BA r1A N0B N41B N32B qtB BB r1B
      Real.exp (-(Saa + Sbb)) * min 1 (Real.exp (-dS)) =
        Real.exp (-(Sab + Sba)) * min 1 (Real.exp dS)) ∧
    (∀ {α G : Type} [Fintype α] [DecidableEq α] [Fintype G] [Nonempty G]
       (π : α → ℝ) (act : G → α ≃ α) (K_loc P_even P_odd : α → α → ℝ),
      (∀ (g : G) (x : α), π (act g x) = π x) →
      preservesStationary π K_loc →
      preservesStationary π P_even →
      preservesStationary π P_odd →
      preservesStationary π
        (deoRoundKernel (markovComp K_loc (uniformSymmetryKernel act)) P_even P_odd)) ∧
    ((∀ (f : ℕ → ℕ) (n k_phys M : ℕ),
        0 < k_phys → k_phys + 1 < M →
        (∀ i < n, f (i + 1) ≤ f i + 1) →
        f 0 = 0 → f n = M - 1 →
        ∃ i ≤ n, f i = k_phys) ∧
      (∀ T_blob T : ℝ, ∀ rt_min k_phys M : ℕ,
        ∀ gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max
          top_pr_b pr_b_min top_b1 top_b1_max
          α_phys lam_q_phys γ_B_phys lam_r1_phys : ℝ,
        lam_r1_phys ≠ 0 →
        ¬ continuumPointQualified125 T_blob T rt_min k_phys M gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
          α_phys lam_q_phys γ_B_phys lam_r1_phys) ∧
      (∀ K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol : ℝ,
        ∀ rt_min k_phys M : ℕ,
        ∀ top_pr_t pr_t_min top_r1 top_r1_max
          top_pr_b pr_b_min top_b1 top_b1_max
          α_phys lam_q_phys γ_B_phys lam_r1_phys : ℝ,
        livingJointClosure125 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
          rt_min k_phys M top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
          α_phys lam_q_phys γ_B_phys lam_r1_phys →
        max K_A K_B < K_1 ∧
        |R1_A - (R1_A + R1_B) / 2| ≤ tol_R1 / 2 ∧
        |R1_B - (R1_A + R1_B) / 2| ≤ tol_R1 / 2 ∧
        2 ≤ rt_min ∧
        pr_t_min ≤ top_pr_t ∧ pr_b_min ≤ top_pr_b ∧
        α_phys = 0 ∧ lam_q_phys = 0 ∧ γ_B_phys = 0 ∧ lam_r1_phys = 0)) := by
  have h124 := four_d_sandwich_teleport_scale_invariant_parseval_and_convex_umbrella_bridge S hr4
  dsimp only at h124 ⊢
  obtain ⟨hvac, hKpos, hFpos, hgam1, hstab0, _, _, _, _, _, _, _⟩ := h124
  have h1 := cyclic_time_shift_invariance_first_harmonic_rotation_and_phase_cancellation_law
  have h2 := mode_selective_ten_param_bipolar_swap_db_and_zt_shifted_deo_stationarity_law
  have h3 := two_sided_interior_physical_qualification_crossing_and_living_closure_law
  refine ⟨hvac, hKpos, hFpos, hgam1, hstab0, ?_, ⟨h1.2.2.2.2.1, h1.2.2.2.2.2⟩, ?_, ⟨h2.1, h2.2.2.2.1⟩, ?_, ?_, ⟨h3.2.2.1.1, ?_, ?_⟩⟩
  · intro T w_b s V B
    exact ⟨(h1.2.2.1 T w_b s V B).2.2.2.2, (h1.2.2.2.1 T s V).2.2.2⟩
  · intro a b lam_r1 hab hlam
    exact (h2.2.1 a b lam_r1 hab hlam).2.2
  · intro k0a K4a dla epsa Va αa ca lama γa lr1a
          k0b K4b dlb epsb Vb αb cb lamb γb lr1b
          N0A N41A N32A qtA BA r1A N0B N41B N32B qtB BB r1B
    exact (h2.2.2.2.2.1 k0a K4a dla epsa Va αa ca lama γa lr1a
      k0b K4b dlb epsb Vb αb cb lamb γb lr1b N0A N41A N32A qtA BA r1A N0B N41B N32B qtB BB r1B).2
  · intro α G _ _ _ _ π act K_loc P_even P_odd hinv hloc heven hodd
    exact (h2.2.2.2.2.2 π act K_loc P_even P_odd hinv hloc heven hodd).2.2
  · intro T_blob T rt_min k_phys M gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
          α_phys lam_q_phys γ_B_phys lam_r1_phys hne
    exact h3.2.1 T_blob T rt_min k_phys M gap tol half_drift drift_tol
      top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
      α_phys lam_q_phys γ_B_phys lam_r1_phys (Or.inr (Or.inr (Or.inr (Or.inl hne))))
  · intro K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
          rt_min k_phys M top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
          α_phys lam_q_phys γ_B_phys lam_r1_phys hj
    have hr := h3.2.2.2 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
      rt_min k_phys M top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
      α_phys lam_q_phys γ_B_phys lam_r1_phys hj
    exact ⟨hr.1, hr.2.1, hr.2.2.1, hr.2.2.2.1, hr.2.2.2.2.1, hr.2.2.2.2.2.2.1,
      hr.2.2.2.2.2.2.2.2.1, hr.2.2.2.2.2.2.2.2.2.1,
      hr.2.2.2.2.2.2.2.2.2.2.1, hr.2.2.2.2.2.2.2.2.2.2.2⟩

/-- **Part 4B Non-Vacuous Witness (`root := .rooted`, `eft_interface_bridged`):**
Constructive non-vacuous existence witness on `canonicalSubstrate_exists` projecting **exactly**
the following 12 conjuncts:
1. `S.r_4D = 5`,
2. `S.r_5D = 7`,
3. vacuum `CliffordCLR` equilibrium,
4. `0 < S.K_4D`,
5. `0 < F_Bessel S.K_4D`,
6. `gammaPPNCohesive (5/3) 1 = 1`,
7. exact `Z_T` invariance of `jointScaleInvariantQ` and `firstHarmonicNorm`,
8. exact `Z_T` orbit-averaging zero first-harmonic cancellation (`T ≥ 2`),
9. concrete `Fin 4` single-blob vs antipodal two-blob energetic discrimination (`b < a, 0 < lam_r1`),
10. exact unbiased interior physical-slot reduction of `modeSelective10Action` at `(α, lam_q, γ_B, lam_r1) = (0, 0, 0, 0)`,
11. discrete unit-step `0 → M-1` crossing of any interior physical slot `k_phys`, and
12. `continuumPointQualified125` disqualification via `lam_r1_phys ≠ 0`. -/
theorem four_d_cyclic_time_symmetry_mode_selective_bipolar_and_two_sided_closure_witness :
    ∃ S : SubstrateSpec,
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
      0 < S.K_4D ∧
      0 < F_Bessel S.K_4D ∧
      gammaPPNCohesive (5 / 3) 1 = 1 ∧
      (∀ (T : ℕ) (w_b : ℝ) (s : Fin T) (V B : Fin T → ℝ),
        jointScaleInvariantQ w_b (cyclicShiftProfile s V) (cyclicShiftProfile s B) =
          jointScaleInvariantQ w_b V B ∧
        firstHarmonicNorm (cyclicShiftProfile s V) = firstHarmonicNorm V) ∧
      (∀ (T : ℕ), 2 ≤ T → ∀ (V : Fin T → ℝ),
        (∑ s : Fin T, firstHarmonicRe (cyclicShiftProfile s V)) = 0 ∧
        (∑ s : Fin T, firstHarmonicIm (cyclicShiftProfile s V)) = 0) ∧
      (∀ a b lam_r1 : ℝ, b < a → 0 < lam_r1 →
        -lam_r1 * firstHarmonicNorm (singleBlobProfile4 a b) <
          -lam_r1 * firstHarmonicNorm (twoBlobProfile4 a b)) ∧
      (∀ k0 K4 dl eps V c N0 N41 N32 qt Bval r1_raw : ℝ,
        modeSelective10Action k0 K4 dl eps V 0 c 0 0 0 N0 N41 N32 qt Bval r1_raw =
          cdtTotalN4Action k0 K4 dl eps V N0 N41 N32) ∧
      (∀ (f : ℕ → ℕ) (n k_phys M : ℕ),
        0 < k_phys → k_phys + 1 < M →
        (∀ i < n, f (i + 1) ≤ f i + 1) →
        f 0 = 0 → f n = M - 1 →
        ∃ i ≤ n, f i = k_phys) ∧
      (∀ T_blob T : ℝ, ∀ rt_min k_phys M : ℕ,
        ∀ gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max
          top_pr_b pr_b_min top_b1 top_b1_max
          α_phys lam_q_phys γ_B_phys lam_r1_phys : ℝ,
        lam_r1_phys ≠ 0 →
        ¬ continuumPointQualified125 T_blob T rt_min k_phys M gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
          α_phys lam_q_phys γ_B_phys lam_r1_phys) := by
  obtain ⟨S, hr4, hr5, _, _⟩ := canonicalSubstrate_exists
  have hbr := four_d_cyclic_time_symmetry_mode_selective_bipolar_and_two_sided_closure_bridge S hr4
  dsimp only at hbr
  obtain ⟨hvac, hKpos, hFpos, hgam1, _, hzt, ⟨_, hzeroH⟩, hdisc, ⟨hunb, _⟩, _, _, ⟨hcross, hdisq, _⟩⟩ := hbr
  exact ⟨S, hr4, hr5, hvac, hKpos, hFpos, hgam1, hzt, hzeroH, hdisc, hunb, hcross, hdisq⟩

end Part4RootedBridgeAndWitness

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 125)
    ########################################################################################## -/

section RegisteredNodes

def node_cyclic_time_shift_invariance_first_harmonic_rotation_and_phase_cancellation_law : NodeMeta :=
  { decl := ``cyclic_time_shift_invariance_first_harmonic_rotation_and_phase_cancellation_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung2.FourDParsevalVarianceFlatteningDeoAndLivingGeometryClosureLaw.{totalSliceVolume, profileVarianceQ, participationRatioT} (Module 123 Part 1)",
      "IMPORTED: Foundation.Rung2.FourDSandwichTeleportScaleInvariantParsevalAndConvexUmbrellaLaw.{scaleInvariantQ, jointScaleInvariantQ} (Module 124 Part 1)",
      "IMPORTED: Mathlib.{Fintype.sum_equiv, Real.cos_add, Real.sin_add, Real.cos_sub_two_pi, Real.sin_sub_two_pi, Real.strictAntiOn_cos}",
      "MODEL: active Z_T cyclic time-slice translation cyclicShiftProfile s V (u -> V((u + T - s) mod T)) and complex first spatial Fourier harmonic (firstHarmonicRe, firstHarmonicIm, firstHarmonicNormSq, firstHarmonicNorm)",
      "SCOPE: proves directly (1A) Z_T identity and composition laws plus exact invariance of totalSliceVolume, profileVarianceQ, participationRatioT, scaleInvariantQ, and jointScaleInvariantQ; (1B) exact SO(2) rotation of (Re(H_1), Im(H_1)) by angle 2 pi s / T and exact invariance of |H_1|^2 and |H_1|; and (1C) exact Z_T orbit-averaging uniformity (sum_s shift_s V t = totalSliceVolume V) and exact zero first-harmonic cancellation for all T >= 2. HARD BOUNDARY: exact discrete group-action and Fourier identities; live C99 Z_T cyclic shift invariance and phase-coherence decay are audited in EXP-LP-125"
    ],
    title := "PART 1 (MOD 125) — EXACT Z_T CYCLIC TIME-SLICE SYMMETRY & FIRST-HARMONIC PHASE CANCELLATION",
    paper := "Foundation/Rung2_Matter_3D/FourDCyclicTimeSymmetryModeSelectiveBipolarAndTwoSidedClosureLaw.lean (Module 125, Part 1)" }

def node_mode_selective_ten_param_bipolar_swap_db_and_zt_shifted_deo_stationarity_law : NodeMeta :=
  { decl := ``mode_selective_ten_param_bipolar_swap_db_and_zt_shifted_deo_stationarity_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung2.FourDBallisticDeoMeltingBridgeAndSettledLivingCdtLaw.{preservesStationary, rowStochastic, markovComp, deoRoundKernel} (Module 122 Part 1)",
      "IMPORTED: Foundation.Rung2.FourDParsevalVarianceFlatteningDeoAndLivingGeometryClosureLaw.twoBlobProfile4 (Module 123 Part 1)",
      "IMPORTED: Foundation.Rung2.FourDSandwichTeleportScaleInvariantParsevalAndConvexUmbrellaLaw.{jointScaleInvariantQ, umbMucaCdtAction} (Module 124 Parts 1–2)",
      "IMPORTED: Mathlib.{Real.exp_add, Real.exp_zero, Real.one_le_exp, Real.exp_le_one_iff, Fin.sum_univ_four}",
      "MODEL: 10-parameter action modeSelective10Action = umbMucaCdtAction - lam_r1 * |H_1|, Fin 4 single-blob profile ![a,b,b,b] vs antipodal two-blob ![a,b,a,b], and bijective symmetry-orbit kernel uniformSymmetryKernel",
      "SCOPE: proves directly (2A) exact unbiased interior physical-slot reduction at (alpha, lam_q, gamma_B, lam_r1) = (0,0,0,0) and Fin 4 m=1 vs m=2 discrimination (-lam_r1 |H_1(single)| < -lam_r1 |H_1(twoBlob)| = 0 for a > b, lam_r1 > 0); (2B) exact Z_T-shift action invariance (dS = 0, P_acc = 1), identical top-reservoir swap invariance (dS = 0, P_acc = 1), and exact 10-parameter pairwise Metropolis swap detailed balance; and (2C) exact row-stochasticity and stationarity of uniformSymmetryKernel plus exact global balance of the Z_T-shifted DEO cycle deoRoundKernel (K_loc o K_sym) P_even P_odd. HARD BOUNDARY: finite-dimensional analytic and finite-state Markov balance laws; live C99 10-parameter swap DB and empirical 4D CDT relaxation are audited in EXP-LP-125"
    ],
    title := "PART 2 (MOD 125) — MODE-SELECTIVE 10-PARAM BIPOLAR ACTION, m=1 VS m=2 & Z_T-SHIFTED DEO BALANCE",
    paper := "Foundation/Rung2_Matter_3D/FourDCyclicTimeSymmetryModeSelectiveBipolarAndTwoSidedClosureLaw.lean (Module 125, Part 2)" }

def node_two_sided_interior_physical_qualification_crossing_and_living_closure_law : NodeMeta :=
  { decl := ``two_sided_interior_physical_qualification_crossing_and_living_closure_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung2.FourDSandwichTeleportScaleInvariantParsevalAndConvexUmbrellaLaw.{continuumPointQualified124, livingJointClosure124, joint_spatial_sandwich_continuum_and_living_verified_closure_law} (Module 124 Part 3)",
      "IMPORTED: Mathlib.{omega}",
      "MODEL: strengthened two-sided interior-physical continuum qualification continuumPointQualified125 and Living joint closure livingJointClosure125 requiring 0 < k_phys < M - 1 and exact zero physical-slot bias (alpha_phys = lam_q_phys = gamma_B_phys = lam_r1_phys = 0)",
      "SCOPE: proves directly (3A) continuumPointQualified125 strictly implies Modules 124, 123, 122, and 120 qualification; (3B) any non-zero physical-slot bias, non-interior placement, or Module 124 gate failure strictly disqualifies continuumPointQualified125; (3C) discrete nearest-neighbor unit-step crossing theorem showing every 0 -> M-1 and M-1 -> 0 traversal visits interior slot k_phys; and (3D) livingJointClosure125 implies bare-coupling separation, spatial midpoint closure, rt_min >= 2, full spatial+sandwich top flattening, and exact zero physical-slot bias. HARD BOUNDARY: formal qualification and discrete crossing laws; empirical Living closure and 4-volume UV scaling are audited in EXP-LP-125"
    ],
    title := "PART 3 (MOD 125) — TWO-SIDED INTERIOR-PHYSICAL GATING, CROSSING & VERIFIED LIVING CLOSURE",
    paper := "Foundation/Rung2_Matter_3D/FourDCyclicTimeSymmetryModeSelectiveBipolarAndTwoSidedClosureLaw.lean (Module 125, Part 3)" }

def node_four_d_cyclic_time_symmetry_mode_selective_bipolar_and_two_sided_closure_bridge : NodeMeta :=
  { decl := ``four_d_cyclic_time_symmetry_mode_selective_bipolar_and_two_sided_closure_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "ROOTED: Foundation.Rung2.FourDSandwichTeleportScaleInvariantParsevalAndConvexUmbrellaLaw.four_d_sandwich_teleport_scale_invariant_parseval_and_convex_umbrella_bridge (Module 124 Part 4A)",
      "SCOPE (eft_interface_bridged): constructive bridge instantiating SubstrateSpec (r_4D = 5) onto 12 explicitly projected conjuncts (vacuum CliffordCLR, K_4D > 0, F_Bessel > 0, gamma_PPN = 1, stabilized cohesive equilibrium, exact Z_T invariance of jointScaleInvariantQ and |H_1|, Z_T orbit-averaging uniformity and zero first-harmonic cancellation for T >= 2, Fin 4 m=1 vs m=2 energetic discrimination, unbiased interior physical-slot reduction of modeSelective10Action and identical top-reservoir swap invariance, exact 10-parameter pairwise swap Metropolis DB, stationary global balance of the composite Z_T-shifted DEO cycle, and unit-step 0 -> M-1 interior crossing + continuumPointQualified125 lam_r1_phys != 0 disqualification + livingJointClosure125 bare/spatial/rt_min/PR_t/PR_b/zero-bias bounds). Empirical 4D CDT bake-off, Living joint closure, and 4-volume UV scaling remain audited in EXP-LP-125"
    ],
    title := "PART 4A (MOD 125) — ROOTED Z_T SYMMETRY, MODE-SELECTIVE BIPOLAR & TWO-SIDED 4D CDT BRIDGE",
    paper := "Foundation/Rung2_Matter_3D/FourDCyclicTimeSymmetryModeSelectiveBipolarAndTwoSidedClosureLaw.lean (Module 125, Part 4A)" }

def node_four_d_cyclic_time_symmetry_mode_selective_bipolar_and_two_sided_closure_witness : NodeMeta :=
  { decl := ``four_d_cyclic_time_symmetry_mode_selective_bipolar_and_two_sided_closure_witness,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "ROOTED: Foundation.Rung2.UnifiedPhysicsInterface.canonicalSubstrate_exists",
      "ROOTED: four_d_cyclic_time_symmetry_mode_selective_bipolar_and_two_sided_closure_bridge (Module 125 Part 4A)",
      "SCOPE (eft_interface_bridged): non-vacuous constructive existence witness projecting r_4D = 5, r_5D = 7, vacuum CliffordCLR equilibrium, K_4D > 0, F_Bessel K_4D > 0, gamma_PPN = 1, exact Z_T invariance of jointScaleInvariantQ and |H_1|, Z_T orbit-averaging zero first-harmonic cancellation (T >= 2), Fin 4 m=1 vs m=2 energetic discrimination, unbiased interior physical-slot reduction of modeSelective10Action, unit-step 0 -> M-1 interior crossing, and continuumPointQualified125 lam_r1_phys != 0 disqualification"
    ],
    title := "PART 4B (MOD 125) — NON-VACUOUS Z_T SYMMETRY, MODE-SELECTIVE BIPOLAR & TWO-SIDED 4D CDT WITNESS",
    paper := "Foundation/Rung2_Matter_3D/FourDCyclicTimeSymmetryModeSelectiveBipolarAndTwoSidedClosureLaw.lean (Module 125, Part 4B)" }

end RegisteredNodes

end

end Foundation.Rung2.FourDCyclicTimeSymmetryModeSelectiveBipolarAndTwoSidedClosureLaw
