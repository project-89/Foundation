/-
Rung 0 (substrate) — LIVING BIOELECTRIC MORPHOGENESIS BASIN, INTERCALARY HOMEOSTASIS,
AND WAVE-DRIVEN BLASTEMA ENGRAM TRANSFER LAWS (`EXP-LEVIN-MORPH-02` FORMAL BACKBONE).

Extends `SpectralFreeCoherenceCapital.lean` and `CrystallizedL2WitnessLattice.lean` (`gwwProfile`)
with three finite-dimensional, zero-sorry Rung-0 theorems governing living multicellular bioelectric
lattices (`dK/dt ≠ 0`, zero neural networks, zero hardcoded target sizes or spatial blueprints):

1. **`gww_bistable_wells_and_neck_wall_pinning_theorem`** (`.mathematics`):
   - Proves exact bistable landmark separation for Foundation's `gwwProfile` at `r = 69 / 20`
     (`3.45`): `0 < 4/25 < k_saddle < 14/25 < k_upper < 3/2`, with exact roots
     `R_gww k_saddle = 2 * k_saddle / r` and `R_gww k_upper = 2 * k_upper / r`.
   - Proves that clipped living dynamics (`k_floor = 4/25 = 0.16`, `k_max ≥ 4/25`, `h ≥ 0`) keeps
     any carved neck-wall bond pinned identically at `k_floor` for all discrete steps `t : ℕ`
     whenever `c ≤ 1` (since every bond in `(0, 21/50]` has strictly negative `gwwProfile` drift
     for all `c ≤ 1`), while any opposing domain interface (`c ≤ 2/5`) has strictly negative
     `gwwProfile` drift for all `k > 0`.
   - Proves an exact 6-segment canonical `1H` vs `2H` chain separation: on a uniform frozen chain
     (`K ≡ k_u > 0`), the `2H` pattern has strictly lower alignment energy (2 orthogonal neck
     interfaces vs 1) at identical participation ratio `PR`, whereas carving the two living neck
     bonds to `0 < k_floor < k_u` preserves `2H` alignment energy identically while strictly
     lowering exact `gwwProfile` maintenance cost (`∑ profileCost0`).

2. **`morphogenetic_intercalary_homeostasis_and_decoupling_theorem`** (`.mathematics`):
   - Instantiated on the exact bioelectric cosine phase-drop tension
     `σ_Θ(L) = 1 - cos (Θ / (L - 1))` (`L ≥ 2`, `2` for `L ≤ 1`) for `Θ ∈ (0, π]` and any growth
     threshold `0 < θ_grow` (no hardcoded target length; with helper `intercalaryTraj_reaches_target`
     covering general thresholded tension rules):
     (i) **Self-stopping development & regenerative homeostasis:** there exists a finite adult
         halting length `L* ≥ 2` such that for EVERY initial or post-amputation length
         `2 ≤ L_init ≤ L*`, intercalary division (`L ↦ L + 1` iff `σ_Θ L > θ_grow`) reaches `L*`
         within `L* - L_init` steps and halts permanently;
     (ii) **Gap-junction decoupling (runaway proliferation):** whenever uncoupled tension `σ_dec L`
          stays `> θ_grow` for all `L`, growth never halts (`L(t) = L₀ + t`);
     (iii) **Zero-tension arrest:** whenever collapsed tension `σ ≡ 0 ≤ θ_grow` (`0 ≤ θ_grow`),
           growth arrests immediately at `L₀` (`L(t) = L₀`).

3. **`wave_driven_blastema_engram_transfer_and_persistence_theorem`** (`.mathematics`):
   - Proves on Foundation's exact clipped living `gwwProfile` dynamics (`r = 69/20`, `k_floor = 4/25`,
     `k_init = 14/25`, `0 < h ≤ 1/2`) that starting from exact lateral bond symmetry
     `K₊(0) = K₋(0) = 14/25` inside a newly regenerated head:
     (i) For any ceiling `k_max ≥ 2` and any trunk-conducted coherent wave giving paired alignment
         `c₊ ≥ 24/25` and sheared unpaired alignment `c₋ ≤ 9/20`, a single positive step produces
         `K₋(1) < 14/25 < K₊(1)` (strictly positive engram `K₊(1) - K₋(1) > 0` from exact zero
         asymmetry);
     (ii) **Non-volatile persistence after wave withdrawal (100% cellular-turnover memory):**
          for ANY ceiling `k_max ≥ 14/25` and step size `0 < h ≤ 1/2`, once `K₊ ≥ 14/25` and
          `4/25 ≤ K₋ ≤ 21/50`, even after the wave stops and all tracts settle to `c₊ = c₋ = 1`,
          the clipped living trajectory preserves a strictly positive engram gap
          `K₊(t) - K₋(t) ≥ 7/50 > 0` for ALL `t : ℕ` indefinitely without external retraining or
          original posterior trunk cells.

HARD BOUNDARY (honest; zero overclaiming):
- Proves exact finite-dimensional algebraic, variational, and discrete dynamical-system laws
  under their explicit hypotheses (`0 sorry`, axioms ⊆ `[propext, Classical.choice, Quot.sound]`).
- Does NOT claim global convergence of stochastic 2D simulations from arbitrary random seeds or
  wet-lab biological conformance; empirical validation is separately audited in `EXP-LEVIN-MORPH-02`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.CrystallizedL2WitnessLattice
import Foundation.Rung0_Substrate.ContinuousThoughtAndOscillatorRoutingLaws
import Foundation.Rung0_Substrate.FiniteStepAlternatingCoherenceAscent
import Foundation.Rung0_Substrate.ZeroNNFrontierTheorems
import Foundation.Rung0_Substrate.SpectralLoheNystromDuality
import Foundation.Rung0_Substrate.CoherenceCapitalPlatonicLohe
import Foundation.Rung0_Substrate.SpectralFreeCoherenceCapital

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.BioelectricMorphogenesisBasinLaws

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.CrystallizedL2WitnessLattice
open Foundation.Rung0.ContinuousThoughtAndOscillatorRoutingLaws
open Foundation.Rung0.FiniteStepAlternatingCoherenceAscent
open Foundation.Rung0.ZeroNNFrontier
open Foundation.Rung0.SpectralLoheNystrom
open Foundation.Rung0.CoherenceCapitalLohe
open Foundation.Rung0.SpectralFreeCoherenceCapital

noncomputable section

/-! ## Section 1 — Exact `gwwProfile` Bistable Wells & Living Neck-Wall Pinning -/

section GwwBistableBasins

/-- Exact living `gwwProfile` bond drift `driftGww r c k = c * R_gww k - 2 * k / r`. -/
def driftGww (r c k : ℝ) : ℝ :=
  c * R_gww k - 2 * k / r

/-- Clipped explicit Euler step for living `gwwProfile` bond dynamics on `[k_floor, k_max]`. -/
def clippedGwwStep (k_floor k_max h r c k : ℝ) : ℝ :=
  min k_max (max k_floor (k + h * driftGww r c k))

/-- Iterated `t`-step clipped living `gwwProfile` bond trajectory at constant alignment `c`. -/
def clippedGwwTraj (k_floor k_max h r c : ℝ) : ℕ → ℝ → ℝ
  | 0, k => k
  | t + 1, k => clippedGwwTraj k_floor k_max h r c t (clippedGwwStep k_floor k_max h r c k)

lemma gww_denom_pos {k : ℝ} (hk : 0 ≤ k) : 0 < 20 + 7 * k ^ 2 + 17 * k ^ 3 := by
  positivity

lemma R_gww_sub_linear_eq {r k : ℝ} (hr : r ≠ 0) (hk : 0 ≤ k) :
    R_gww k - 2 * k / r =
      k * (10 * r - 40 + (17 * r - 14) * k ^ 2 - 34 * k ^ 3) /
        (r * (20 + 7 * k ^ 2 + 17 * k ^ 3)) := by
  have hden : 20 + 7 * k ^ 2 + 17 * k ^ 3 ≠ 0 := (gww_denom_pos hk).ne'
  unfold R_gww
  field_simp [hr, hden]
  ring

/-- Polynomial numerator governing `R_gww k - 2 * k / (69/20)` for `k > 0`. -/
private def gwwNum345 (k : ℝ) : ℝ :=
  (10 * (69 / 20 : ℝ) - 40) + (17 * (69 / 20 : ℝ) - 14) * k ^ 2 - 34 * k ^ 3

lemma gwwNum345_neg_on_lower {k : ℝ} (hk0 : 0 ≤ k) (hk1 : k ≤ 21 / 50) :
    gwwNum345 k < 0 := by
  unfold gwwNum345
  have hk2 : k ^ 2 ≤ (21 / 50 : ℝ) ^ 2 := by nlinarith
  have _ : 0 ≤ k ^ 3 := by positivity
  nlinarith

lemma driftGww_neg_on_lower {c k : ℝ} (hc : c ≤ 1) (hk0 : 0 < k) (hk1 : k ≤ 21 / 50) :
    driftGww (69 / 20) c k < 0 := by
  have hRpos : 0 < R_gww k := (R_gww_bounds hk0.le).2.2 hk0
  have h1 : c * R_gww k ≤ R_gww k := by nlinarith
  have hsub : R_gww k - 2 * k / (69 / 20 : ℝ) < 0 := by
    rw [R_gww_sub_linear_eq (by norm_num) hk0.le]
    have hnum : gwwNum345 k < 0 := gwwNum345_neg_on_lower hk0.le hk1
    have hnum' : k * (10 * (69 / 20 : ℝ) - 40 + (17 * (69 / 20 : ℝ) - 14) * k ^ 2 - 34 * k ^ 3) < 0 := by
      have : 10 * (69 / 20 : ℝ) - 40 + (17 * (69 / 20 : ℝ) - 14) * k ^ 2 - 34 * k ^ 3 = gwwNum345 k := rfl
      rw [this]
      exact mul_neg_of_pos_of_neg hk0 hnum
    have hden : 0 < (69 / 20 : ℝ) * (20 + 7 * k ^ 2 + 17 * k ^ 3) := by
      have := gww_denom_pos hk0.le
      positivity
    exact div_neg_of_neg_of_pos hnum' hden
  unfold driftGww
  linarith

lemma driftGww_pos_at_kinit : 0 < driftGww (69 / 20) 1 (14 / 25) := by
  unfold driftGww R_gww
  norm_num

lemma driftGww_pos_at_43 : 0 < driftGww (69 / 20) 1 (43 / 100) := by
  unfold driftGww R_gww
  norm_num

lemma driftGww_pos_at_120 : 0 < driftGww (69 / 20) 1 (6 / 5) := by
  unfold driftGww R_gww
  norm_num

lemma driftGww_neg_at_121 : driftGww (69 / 20) 1 (121 / 100) < 0 := by
  unfold driftGww R_gww
  norm_num

lemma driftGww_pos_on_mid {k : ℝ} (hk0 : 14 / 25 ≤ k) (hk1 : k ≤ 6 / 5) :
    0 < driftGww (69 / 20) 1 k := by
  unfold driftGww
  rw [one_mul, R_gww_sub_linear_eq (by norm_num) (by linarith)]
  have hden : 0 < (69 / 20 : ℝ) * (20 + 7 * k ^ 2 + 17 * k ^ 3) := by
    have := gww_denom_pos (by linarith : 0 ≤ k)
    positivity
  -- Factor: P(k) = -11/2 + (893/20) k^2 - 34 k^3 is strictly positive on [14/25, 6/5]
  -- Concave/unimodal check by splitting at k = 9/10 via elementary quadratic bounds:
  have hpoly : 0 < 10 * (69 / 20 : ℝ) - 40 + (17 * (69 / 20 : ℝ) - 14) * k ^ 2 - 34 * k ^ 3 := by
    by_cases hsplit : k ≤ 9 / 10
    · by_cases h1 : k ≤ 7 / 10
      · have hk2 : (14 / 25 : ℝ) ^ 2 ≤ k ^ 2 := by nlinarith
        nlinarith
      · have hk2 : (7 / 10 : ℝ) ^ 2 ≤ k ^ 2 := by nlinarith
        nlinarith
    · by_cases h2 : k ≤ 11 / 10
      · have hk2 : (9 / 10 : ℝ) ^ 2 ≤ k ^ 2 := by nlinarith
        nlinarith
      · have ht2 : (k - 11 / 10) ^ 2 ≤ (1 / 10 : ℝ) ^ 2 := by nlinarith
        have ht3 : (k - 11 / 10) ^ 3 ≤ (1 / 10 : ℝ) ^ 3 := by nlinarith
        have hid :
            10 * (69 / 20 : ℝ) - 40 + (17 * (69 / 20 : ℝ) - 14) * k ^ 2 - 34 * k ^ 3 =
              32725 / 10000 - 2519 / 100 * (k - 11 / 10) - 6755 / 100 * (k - 11 / 10) ^ 2 -
                34 * (k - 11 / 10) ^ 3 := by ring
        rw [hid]
        nlinarith
  have hposk : 0 < k := by linarith
  exact div_pos (mul_pos hposk hpoly) hden

lemma driftGww_opposing_wall_neg {c k : ℝ} (hc : c ≤ 2 / 5) (hk0 : 0 < k) :
    driftGww (69 / 20) c k < 0 := by
  have hle : R_gww k ≤ (2 / 3 : ℝ) * k := R_gww_le_two_thirds hk0.le
  have hRpos : 0 < R_gww k := (R_gww_bounds hk0.le).2.2 hk0
  unfold driftGww
  -- c * R_gww k <= (2/5) * (2/3) k = (4/15) k < (40/69) k = 2k / (69/20)
  have h1 : c * R_gww k ≤ (2 / 5 : ℝ) * R_gww k := by nlinarith
  nlinarith

lemma clippedGwwTraj_floor_pinned {k_max h c : ℝ}
    (hfl : (4 / 25 : ℝ) ≤ k_max) (hh : 0 ≤ h) (hc : c ≤ 1) :
    ∀ t : ℕ, clippedGwwTraj (4 / 25) k_max h (69 / 20) c t (4 / 25) = 4 / 25 := by
  intro t
  induction t with
  | zero => rfl
  | succ t ih =>
    simp only [clippedGwwTraj]
    have hstep : clippedGwwStep (4 / 25) k_max h (69 / 20) c (4 / 25) = 4 / 25 := by
      unfold clippedGwwStep
      have hd : driftGww (69 / 20) c (4 / 25) < 0 :=
        driftGww_neg_on_lower hc (by norm_num) (by norm_num)
      have hle : (4 / 25 : ℝ) + h * driftGww (69 / 20) c (4 / 25) ≤ 4 / 25 := by nlinarith
      rw [max_eq_left hle, min_eq_right hfl]
    rw [hstep, ih]

/-- Canonical 6-segment open chain alignment sum `∑_{i=0}^4 K_i (s_i · s_{i+1})`. -/
def chain6Alignment (K : Fin 5 → ℝ) (s : Fin 6 → Fin 2 → ℝ) : ℝ :=
  ∑ i : Fin 5, K i * dotProduct (s i.castSucc) (s i.succ)

/-- Canonical 6-segment `1H` configuration `[e₀, e₀, e₀, e₁, e₁, e₁]` (1 interface at `i=2`, `PR = 2`). -/
def chain6State1H : Fin 6 → Fin 2 → ℝ
  | ⟨0, _⟩ => ![1, 0]
  | ⟨1, _⟩ => ![1, 0]
  | ⟨2, _⟩ => ![1, 0]
  | ⟨3, _⟩ => ![0, 1]
  | ⟨4, _⟩ => ![0, 1]
  | ⟨5, _⟩ => ![0, 1]

/-- Canonical 6-segment `2H` configuration `[e₀, e₁, e₁, e₁, e₀, e₀]` (3 sites on `e₀` and 3 on `e₁`,
matching `chain6State1H`'s `PR = 2` via site permutation, with 2 orthogonal neck interfaces at `i = 0, 3`). -/
def chain6State2H : Fin 6 → Fin 2 → ℝ
  | ⟨0, _⟩ => ![1, 0]
  | ⟨1, _⟩ => ![0, 1]
  | ⟨2, _⟩ => ![0, 1]
  | ⟨3, _⟩ => ![0, 1]
  | ⟨4, _⟩ => ![1, 0]
  | ⟨5, _⟩ => ![1, 0]

/-- Living carved neck-wall bond profile for `chain6State2H`: `k_floor` on neck walls `i ∈ {0, 3}`, `k_u` in bulk. -/
def chain6LivingNeckK (k_floor k_u : ℝ) : Fin 5 → ℝ
  | ⟨0, _⟩ => k_floor
  | ⟨1, _⟩ => k_u
  | ⟨2, _⟩ => k_u
  | ⟨3, _⟩ => k_floor
  | ⟨4, _⟩ => k_u

/-- **Theorem 1 (`gww_bistable_wells_and_neck_wall_pinning_theorem`, `.mathematics`):**
Establishes the exact bistable `gwwProfile` wells at `r = 3.45`, lower-floor neck-wall pinning,
active opposing-boundary negative drift, and exact uniform-frozen vs living-neck-wall `1H`/`2H`
maintenance-cost separation. -/
theorem gww_bistable_wells_and_neck_wall_pinning_theorem :
    -- (1) Exact bistable fixed-point landmarks: 0 < k_floor < k_saddle < k_init < k_upper < 3/2
    (∃ k_s k_u : ℝ,
      (4 / 25 : ℝ) < k_s ∧ k_s < 14 / 25 ∧ 14 / 25 < k_u ∧ k_u < 3 / 2 ∧
      R_gww k_s = 2 * k_s / (69 / 20) ∧ R_gww k_u = 2 * k_u / (69 / 20)) ∧
    -- (2) Lower-basin negativity & clipped neck-wall pinning forever for any c <= 1
    (∀ (k_max h c : ℝ), (4 / 25 : ℝ) ≤ k_max → 0 ≤ h → c ≤ 1 →
      ∀ t : ℕ, clippedGwwTraj (4 / 25) k_max h (69 / 20) c t (4 / 25) = 4 / 25) ∧
    -- (3) Active opposing-boundary neck-wall carving: any c <= 2/5 gives strictly negative drift for all k > 0
    (∀ (c k : ℝ), c ≤ 2 / 5 → 0 < k → driftGww (69 / 20) c k < 0) ∧
    -- (4) Exact 6-segment 1H vs 2H uniform-frozen penalty vs living neck-wall maintenance relief:
    (∀ (k_floor k_u : ℝ), 0 < k_floor → k_floor < k_u →
      participationRatio (gramMatrix chain6State1H) = participationRatio (gramMatrix chain6State2H) ∧
      chain6Alignment (fun _ => k_u) chain6State2H < chain6Alignment (fun _ => k_u) chain6State1H ∧
      chain6Alignment (chain6LivingNeckK k_floor k_u) chain6State2H =
        chain6Alignment (fun _ => k_u) chain6State2H ∧
      (∑ i : Fin 5, profileCost0 gwwProfile (69 / 20) (chain6LivingNeckK k_floor k_u i)) <
        (∑ i : Fin 5, profileCost0 gwwProfile (69 / 20) k_u)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- (1) Intermediate value theorem on [21/50, 43/100] and [6/5, 121/100]
    have hcont : ContinuousOn (fun k => driftGww (69 / 20) 1 k) (Set.Ici (0 : ℝ)) := by
      unfold driftGww
      exact (continuousOn_const.mul R_gww_continuousOn).sub
        ((continuousOn_const.mul continuousOn_id).div_const _)
    have h_iv1 : (0 : ℝ) ∈ Set.Icc (driftGww (69 / 20) 1 (21 / 50)) (driftGww (69 / 20) 1 (43 / 100)) :=
      ⟨(driftGww_neg_on_lower le_rfl (by norm_num) le_rfl).le, driftGww_pos_at_43.le⟩
    have hsub1 : Set.Icc (21 / 50 : ℝ) (43 / 100) ⊆ Set.Ici (0 : ℝ) := fun x hx => by
      show (0 : ℝ) ≤ x; linarith [hx.1]
    obtain ⟨k_s, hks_mem, hks_zero⟩ :=
      intermediate_value_Icc (by norm_num : (21 / 50 : ℝ) ≤ 43 / 100) (hcont.mono hsub1) h_iv1
    have h_iv2 : (0 : ℝ) ∈ Set.Icc (driftGww (69 / 20) 1 (121 / 100)) (driftGww (69 / 20) 1 (6 / 5)) :=
      ⟨driftGww_neg_at_121.le, driftGww_pos_at_120.le⟩
    have hsub2 : Set.Icc (6 / 5 : ℝ) (121 / 100) ⊆ Set.Ici (0 : ℝ) := fun x hx => by
      show (0 : ℝ) ≤ x; linarith [hx.1]
    obtain ⟨k_u, hku_mem, hku_zero⟩ :=
      intermediate_value_Icc' (by norm_num : (6 / 5 : ℝ) ≤ 121 / 100) (hcont.mono hsub2) h_iv2
    refine ⟨k_s, k_u, by linarith [hks_mem.1], by linarith [hks_mem.2],
      by linarith [hku_mem.1], by linarith [hku_mem.2], ?_, ?_⟩
    · unfold driftGww at hks_zero; linarith
    · unfold driftGww at hku_zero; linarith
  · intro k_max h c hfl hh hc t
    exact clippedGwwTraj_floor_pinned hfl hh hc t
  · intro c k hc hk
    exact driftGww_opposing_wall_neg hc hk
  · intro k_floor k_u hfl hlt
    have hPR : participationRatio (gramMatrix chain6State1H) =
        participationRatio (gramMatrix chain6State2H) := by
      -- chain6State2H = chain6State1H ∘ σ for explicit site permutation σ ∈ S_6 (swapping 1↔4, 2↔5, 3↔3, 0↔0)
      let σ : Equiv.Perm (Fin 6) :=
        { toFun := ![0, 4, 5, 3, 1, 2]
          invFun := ![0, 4, 5, 3, 1, 2]
          left_inv := by decide
          right_inv := by decide }
      have hcomp : ∀ i : Fin 6, chain6State2H i = chain6State1H (σ i) := by
        intro i; fin_cases i <;> rfl
      have hG : ∀ i j : Fin 6, gramMatrix chain6State2H i j = gramMatrix chain6State1H (σ i) (σ j) := by
        intro i j; simp [gramMatrix, hcomp]
      have htr : Matrix.trace (gramMatrix chain6State2H) = Matrix.trace (gramMatrix chain6State1H) := by
        simp only [Matrix.trace, Matrix.diag, hG]
        exact Equiv.sum_comp σ (fun i => gramMatrix chain6State1H i i)
      have hfrob : frobSq (gramMatrix chain6State2H) = frobSq (gramMatrix chain6State1H) := by
        simp only [frobSq, hG]
        trans (∑ i : Fin 6, ∑ j : Fin 6, (gramMatrix chain6State1H (σ i) j) ^ 2)
        · refine Finset.sum_congr rfl fun i _ => ?_
          exact Equiv.sum_comp σ (fun j => (gramMatrix chain6State1H (σ i) j) ^ 2)
        · exact Equiv.sum_comp σ (fun i => ∑ j : Fin 6, (gramMatrix chain6State1H i j) ^ 2)
      unfold participationRatio
      rw [htr, hfrob]
    have hA_expand : ∀ (K : Fin 5 → ℝ) (s : Fin 6 → Fin 2 → ℝ),
        chain6Alignment K s =
          K 0 * dotProduct (s 0) (s 1) + K 1 * dotProduct (s 1) (s 2) +
          K 2 * dotProduct (s 2) (s 3) + K 3 * dotProduct (s 3) (s 4) +
          K 4 * dotProduct (s 4) (s 5) := by
      intro K s
      unfold chain6Alignment
      rw [Fin.sum_univ_five]
      rfl
    have hdot_ee : dotProduct (![(1 : ℝ), 0]) (![1, 0]) = 1 := by
      simp [dotProduct, Fin.sum_univ_two]
    have hdot_ff : dotProduct (![(0 : ℝ), 1]) (![0, 1]) = 1 := by
      simp [dotProduct, Fin.sum_univ_two]
    have hdot_ef : dotProduct (![(1 : ℝ), 0]) (![0, 1]) = 0 := by
      simp [dotProduct, Fin.sum_univ_two]
    have hdot_fe : dotProduct (![(0 : ℝ), 1]) (![1, 0]) = 0 := by
      simp [dotProduct, Fin.sum_univ_two]
    have hA1 : chain6Alignment (fun _ => k_u) chain6State1H = 4 * k_u := by
      rw [hA_expand]
      change k_u * dotProduct (![1, 0]) (![1, 0]) + k_u * dotProduct (![1, 0]) (![1, 0]) +
             k_u * dotProduct (![1, 0]) (![0, 1]) + k_u * dotProduct (![0, 1]) (![0, 1]) +
             k_u * dotProduct (![0, 1]) (![0, 1]) = 4 * k_u
      rw [hdot_ee, hdot_ef, hdot_ff]; ring
    have hA2u : chain6Alignment (fun _ => k_u) chain6State2H = 3 * k_u := by
      rw [hA_expand]
      change k_u * dotProduct (![1, 0]) (![0, 1]) + k_u * dotProduct (![0, 1]) (![0, 1]) +
             k_u * dotProduct (![0, 1]) (![0, 1]) + k_u * dotProduct (![0, 1]) (![1, 0]) +
             k_u * dotProduct (![1, 0]) (![1, 0]) = 3 * k_u
      rw [hdot_ee, hdot_ef, hdot_fe, hdot_ff]; ring
    have hA2l : chain6Alignment (chain6LivingNeckK k_floor k_u) chain6State2H = 3 * k_u := by
      rw [hA_expand]
      change k_floor * dotProduct (![1, 0]) (![0, 1]) + k_u * dotProduct (![0, 1]) (![0, 1]) +
             k_u * dotProduct (![0, 1]) (![0, 1]) + k_floor * dotProduct (![0, 1]) (![1, 0]) +
             k_u * dotProduct (![1, 0]) (![1, 0]) = 3 * k_u
      rw [hdot_ee, hdot_ef, hdot_fe, hdot_ff]; ring
    -- Strict maintenance cost saving: profileCost0 gwwProfile (69/20) k_floor < profileCost0 gwwProfile (69/20) k_u
    have hcost_lt : profileCost0 gwwProfile (69 / 20) k_floor <
        profileCost0 gwwProfile (69 / 20) k_u := by
      have heq_slope : ∀ s ∈ Set.Ici (0 : ℝ),
          profileCostSlopeExt gwwProfile (69 / 20) s =
            2 * (20 + 7 * s ^ 2 + 17 * s ^ 3) / ((69 / 20 : ℝ) * (10 + 17 * s ^ 2)) := by
        intro s hs
        rcases eq_or_lt_of_le (show (0 : ℝ) ≤ s from hs) with rfl | hpos
        · unfold profileCostSlopeExt; simp; ring
        · unfold profileCostSlopeExt profileCostSlope gwwProfile R_gww
          simp only [hpos.ne', ↓reduceIte]
          have hden1 : (0 : ℝ) < 20 + 7 * s ^ 2 + 17 * s ^ 3 := gww_denom_pos hs
          have hden2 : (0 : ℝ) < 10 + 17 * s ^ 2 := by positivity
          field_simp [hden1.ne', hden2.ne', hpos.ne']
      have hcont_ext : ContinuousOn (profileCostSlopeExt gwwProfile (69 / 20)) (Set.Ici 0) := by
        have hcont_rat : ContinuousOn
            (fun s : ℝ => 2 * (20 + 7 * s ^ 2 + 17 * s ^ 3) / ((69 / 20 : ℝ) * (10 + 17 * s ^ 2)))
            (Set.Ici 0) := by
          refine ContinuousOn.div (by fun_prop) (by fun_prop) fun s _ => ?_
          positivity
        exact hcont_rat.congr heq_slope
      have hint_a : IntervalIntegrable (profileCostSlopeExt gwwProfile (69 / 20)) MeasureTheory.volume 0 k_floor :=
        (hcont_ext.mono fun x hx => by
          show 0 ≤ x; rcases Set.mem_uIcc.mp hx with h | h <;> linarith).intervalIntegrable
      have hint_ab : IntervalIntegrable (profileCostSlopeExt gwwProfile (69 / 20)) MeasureTheory.volume k_floor k_u :=
        (hcont_ext.mono fun x hx => by
          show 0 ≤ x; rcases Set.mem_uIcc.mp hx with h | h <;> linarith).intervalIntegrable
      have hdiff : profileCost0 gwwProfile (69 / 20) k_u - profileCost0 gwwProfile (69 / 20) k_floor =
          ∫ s in k_floor..k_u, profileCostSlopeExt gwwProfile (69 / 20) s := by
        unfold profileCost0
        have hadd := intervalIntegral.integral_add_adjacent_intervals hint_a hint_ab
        linarith
      have hpos_int : 0 < ∫ s in k_floor..k_u, profileCostSlopeExt gwwProfile (69 / 20) s := by
        refine intervalIntegral.integral_pos hlt
          (hcont_ext.mono fun x hx => by show (0 : ℝ) ≤ x; linarith [hx.1, hfl])
          (fun x hx => ?_) ⟨k_floor, ⟨le_rfl, hlt.le⟩, ?_⟩
        · rw [heq_slope x (by show (0 : ℝ) ≤ x; linarith [hx.1, hfl])]
          have hx0 : 0 ≤ x := by linarith [hx.1, hfl]
          positivity
        · rw [heq_slope k_floor hfl.le]
          have _ : 0 ≤ k_floor := hfl.le
          positivity
      linarith
    refine ⟨hPR, by linarith, by linarith, ?_⟩
    simp only [Fin.sum_univ_five, chain6LivingNeckK]
    linarith

end GwwBistableBasins

/-! ## Section 2 — Intercalary Bioelectric Morphogenetic Homeostasis & Gap-Junction Decoupling -/

section IntercalaryHomeostasis

/-- Single intercalary morphogenetic growth step: divides (`L ↦ L + 1`) iff local tension
exceeds `θ_grow`, otherwise halts permanently at `L`. Zero hardcoded target length! -/
def intercalaryStep (σ : ℕ → ℝ) (θ_grow : ℝ) (L : ℕ) : ℕ :=
  if θ_grow < σ L then L + 1 else L

/-- Iterated `t`-step intercalary growth trajectory. -/
def intercalaryTraj (σ : ℕ → ℝ) (θ_grow : ℝ) : ℕ → ℕ → ℕ
  | 0, L => L
  | t + 1, L => intercalaryTraj σ θ_grow t (intercalaryStep σ θ_grow L)

/-- Exact bioelectric inter-segment cosine phase-drop tension `σ_Θ(L) = 1 - cos (Θ / (L - 1))`. -/
def bioelectricTension (Θ : ℝ) (L : ℕ) : ℝ :=
  if L ≤ 1 then 2 else 1 - Real.cos (Θ / ((L - 1 : ℕ) : ℝ))

lemma bioelectricTension_antitone {Θ : ℝ} (hΘ0 : 0 < Θ) (hΘpi : Θ ≤ Real.pi) :
    ∀ {a b : ℕ}, 2 ≤ a → a < b → bioelectricTension Θ b < bioelectricTension Θ a := by
  intro a b ha hab
  have ha1 : ¬ a ≤ 1 := by omega
  have hb1 : ¬ b ≤ 1 := by omega
  simp only [bioelectricTension, ha1, hb1, ↓reduceIte]
  have ha_pos : (0 : ℝ) < ((a - 1 : ℕ) : ℝ) := by exact_mod_cast (by omega : 0 < a - 1)
  have hb_pos : (0 : ℝ) < ((b - 1 : ℕ) : ℝ) := by exact_mod_cast (by omega : 0 < b - 1)
  have hab' : ((a - 1 : ℕ) : ℝ) < ((b - 1 : ℕ) : ℝ) := by exact_mod_cast (by omega : a - 1 < b - 1)
  have hdiv : Θ / ((b - 1 : ℕ) : ℝ) < Θ / ((a - 1 : ℕ) : ℝ) :=
    div_lt_div_of_pos_left hΘ0 ha_pos hab'
  have ha_le_pi : Θ / ((a - 1 : ℕ) : ℝ) ≤ Real.pi := by
    have h1 : (1 : ℝ) ≤ ((a - 1 : ℕ) : ℝ) := by exact_mod_cast (by omega : 1 ≤ a - 1)
    calc Θ / ((a - 1 : ℕ) : ℝ) ≤ Θ / 1 := div_le_div_of_nonneg_left hΘ0.le one_pos h1
      _ = Θ := div_one Θ
      _ ≤ Real.pi := hΘpi
  have hb_nonneg : 0 ≤ Θ / ((b - 1 : ℕ) : ℝ) := div_nonneg hΘ0.le hb_pos.le
  have hcos : Real.cos (Θ / ((a - 1 : ℕ) : ℝ)) < Real.cos (Θ / ((b - 1 : ℕ) : ℝ)) :=
    Real.strictAntiOn_cos ⟨hb_nonneg, by linarith⟩ ⟨by linarith, ha_le_pi⟩ hdiv
  linarith

lemma bioelectricTension_eventually_below {Θ θ : ℝ} (hθ0 : 0 < θ) :
    ∃ N : ℕ, 2 ≤ N ∧ bioelectricTension Θ N ≤ θ := by
  -- Use elementary bound 1 - cos x <= x^2 / 2 (or continuity of cos at 0)!
  have hlim : Filter.Tendsto (fun n : ℕ => 1 - Real.cos (Θ / ((n - 1 : ℕ) : ℝ))) Filter.atTop (nhds 0) := by
    have h0 : Filter.Tendsto (fun n : ℕ => Θ / ((n - 1 : ℕ) : ℝ)) Filter.atTop (nhds 0) := by
      have hnat : Filter.Tendsto (fun n : ℕ => ((n - 1 : ℕ) : ℝ)) Filter.atTop Filter.atTop := by
        rw [Filter.tendsto_atTop_atTop]
        intro b
        obtain ⟨m, hm⟩ := exists_nat_gt b
        refine ⟨m + 1, fun n hn => ?_⟩
        have h1 : (m : ℝ) ≤ ((n - 1 : ℕ) : ℝ) := by exact_mod_cast (by omega : m ≤ n - 1)
        linarith
      exact tendsto_const_nhds.div_atTop hnat
    have hcos := (Real.continuous_cos.tendsto 0).comp h0
    simpa using (tendsto_const_nhds (x := (1 : ℝ))).sub hcos
  rw [Metric.tendsto_atTop] at hlim
  obtain ⟨M, hM⟩ := hlim θ hθ0
  refine ⟨max 2 M, le_max_left _ _, ?_⟩
  have hdist := hM (max 2 M) (le_max_right _ _)
  rw [Real.dist_eq, sub_zero] at hdist
  have hnot : ¬ max 2 M ≤ 1 := by omega
  simp only [bioelectricTension, hnot, ↓reduceIte]
  exact (le_abs_self _).trans hdist.le

lemma intercalaryTraj_reaches_target (σ : ℕ → ℝ) (θ_grow : ℝ) (L_star : ℕ)
    (hbelow : ∀ L, L < L_star → θ_grow < σ L)
    (hhalt : σ L_star ≤ θ_grow) :
    ∀ L, L ≤ L_star → ∀ t, L_star - L ≤ t → intercalaryTraj σ θ_grow t L = L_star := by
  intro L hL
  have hstep_halt : intercalaryStep σ θ_grow L_star = L_star := by
    unfold intercalaryStep
    rw [if_neg (not_lt.mpr hhalt)]
  have hfixed : ∀ t, intercalaryTraj σ θ_grow t L_star = L_star := by
    intro t
    induction t with
    | zero => rfl
    | succ t ih => simp only [intercalaryTraj, hstep_halt, ih]
  -- Induct on d = L_star - L
  suffices hmain : ∀ d L, L ≤ L_star → L_star - L = d → ∀ t, d ≤ t →
      intercalaryTraj σ θ_grow t L = L_star by
    exact hmain (L_star - L) L hL rfl
  intro d
  induction d with
  | zero =>
    intro L hL hd t _
    have hEq : L = L_star := by omega
    subst hEq
    exact hfixed t
  | succ d ih =>
    intro L hL hd t ht
    cases t with
    | zero => omega
    | succ t =>
      simp only [intercalaryTraj]
      have hlt : L < L_star := by omega
      have hstep : intercalaryStep σ θ_grow L = L + 1 := by
        unfold intercalaryStep
        rw [if_pos (hbelow L hlt)]
      rw [hstep]
      exact ih (L + 1) (by omega) (by omega) t (by omega)

/-- **Theorem 2 (`morphogenetic_intercalary_homeostasis_and_decoupling_theorem`, `.mathematics`):**
Proves exact self-stopping intercalary growth under `bioelectricTension Θ` (`Θ ∈ (0, π]`,
`0 < θ_grow`) to a finite halting adult length `L* ≥ 2` reached permanently from every seed or
amputated length `2 ≤ L_init ≤ L*`, runaway proliferation under persistent supra-threshold
decoupled tension `σ_dec`, and immediate arrest under zero tension (`0 ≤ θ_grow`). -/
theorem morphogenetic_intercalary_homeostasis_and_decoupling_theorem :
    -- (1) Exact bioelectric cosine tension drives a unique global adult length L* from any seed or amputation
    (∀ (Θ θ_grow : ℝ), 0 < Θ → Θ ≤ Real.pi → 0 < θ_grow →
      ∃ L_star : ℕ, 2 ≤ L_star ∧
        (∀ L_init : ℕ, 2 ≤ L_init → L_init ≤ L_star →
          ∀ t, L_star - L_init ≤ t →
            intercalaryTraj (bioelectricTension Θ) θ_grow t L_init = L_star)) ∧
    -- (2) Permanent gap-junction decoupling (tension persistently > θ_grow) -> uncontrolled runaway growth
    (∀ (σ_dec : ℕ → ℝ) (θ_grow : ℝ) (L₀ : ℕ), (∀ L, θ_grow < σ_dec L) →
      ∀ t : ℕ, intercalaryTraj σ_dec θ_grow t L₀ = L₀ + t) ∧
    -- (3) Zero-diversity consensus collapse (σ ≡ 0 ≤ θ_grow) -> immediate developmental arrest
    (∀ (θ_grow : ℝ) (L₀ : ℕ), 0 ≤ θ_grow →
      ∀ t : ℕ, intercalaryTraj (fun _ => 0) θ_grow t L₀ = L₀) := by
  refine ⟨?_, ?_, ?_⟩
  · intro Θ θ_grow _ _ hθ0
    have hex : ∃ n : ℕ, 2 ≤ n ∧ bioelectricTension Θ n ≤ θ_grow :=
      bioelectricTension_eventually_below hθ0
    classical
    let L_star := Nat.find hex
    have hspec := Nat.find_spec hex
    have hbelow : ∀ L, L < L_star → 2 ≤ L → θ_grow < bioelectricTension Θ L := by
      intro L hL hL2
      by_contra hle
      push Not at hle
      exact Nat.find_min hex hL ⟨hL2, hle⟩
    have hstep_halt : intercalaryStep (bioelectricTension Θ) θ_grow L_star = L_star := by
      unfold intercalaryStep; rw [if_neg (not_lt.mpr hspec.2)]
    have hfixed : ∀ t, intercalaryTraj (bioelectricTension Θ) θ_grow t L_star = L_star := by
      intro t; induction t with
      | zero => rfl
      | succ t ih => simp only [intercalaryTraj, hstep_halt, ih]
    refine ⟨L_star, hspec.1, fun L_init h2 hle => ?_⟩
    suffices hm : ∀ d L, 2 ≤ L → L ≤ L_star → L_star - L = d → ∀ t, d ≤ t →
        intercalaryTraj (bioelectricTension Θ) θ_grow t L = L_star from
      hm (L_star - L_init) L_init h2 hle rfl
    intro d; induction d with
    | zero =>
      intro L _ hL hd t _
      have : L = L_star := by omega
      subst this; exact hfixed t
    | succ d ih =>
      intro L h2L hL hd t ht
      cases t with
      | zero => omega
      | succ t =>
        simp only [intercalaryTraj]
        have hstep : intercalaryStep (bioelectricTension Θ) θ_grow L = L + 1 := by
          unfold intercalaryStep
          rw [if_pos (hbelow L (by omega) h2L)]
        rw [hstep]
        exact ih (L + 1) (by omega) (by omega) (by omega) t (by omega)
  · intro σ_dec θ_grow L₀ hgt t
    induction t generalizing L₀ with
    | zero => simp [intercalaryTraj]
    | succ t ih =>
      simp only [intercalaryTraj, intercalaryStep, if_pos (hgt L₀)]
      rw [ih (L₀ + 1)]
      omega
  · intro θ_grow L₀ hθ t
    induction t with
    | zero => rfl
    | succ t ih =>
      simp only [intercalaryTraj, intercalaryStep, if_neg (not_lt.mpr hθ)]
      exact ih

end IntercalaryHomeostasis

/-! ## Section 3 — Wave-Driven Blastema Engram Transfer & Post-Withdrawal Persistence -/

section BlastemaEngramTransfer

lemma driftGww_wave_paired_pos {c : ℝ} (hc : 24 / 25 ≤ c) :
    0 < driftGww (69 / 20) c (14 / 25) := by
  have hRpos : 0 < R_gww (14 / 25) := (R_gww_bounds (by norm_num)).2.2 (by norm_num)
  have h1 : (24 / 25 : ℝ) * R_gww (14 / 25) ≤ c * R_gww (14 / 25) := by nlinarith
  have hnum : (0 : ℝ) < (24 / 25 : ℝ) * R_gww (14 / 25) - 2 * (14 / 25 : ℝ) / (69 / 20 : ℝ) := by
    unfold R_gww; norm_num
  unfold driftGww
  linarith

lemma driftGww_wave_unpaired_neg {c : ℝ} (hc : c ≤ 9 / 20) :
    driftGww (69 / 20) c (14 / 25) < 0 := by
  have hRpos : 0 < R_gww (14 / 25) := (R_gww_bounds (by norm_num)).2.2 (by norm_num)
  have h1 : c * R_gww (14 / 25) ≤ (9 / 20 : ℝ) * R_gww (14 / 25) := by nlinarith
  have hnum : (9 / 20 : ℝ) * R_gww (14 / 25) - 2 * (14 / 25 : ℝ) / (69 / 20 : ℝ) < 0 := by
    unfold R_gww; norm_num
  unfold driftGww
  linarith

lemma clippedGwwStep_preserves_upper_well {k_max h k : ℝ}
    (hkmax : (14 / 25 : ℝ) ≤ k_max) (hh0 : 0 < h) (hh1 : h ≤ 1 / 2)
    (hk : (14 / 25 : ℝ) ≤ k) :
    (14 / 25 : ℝ) ≤ clippedGwwStep (4 / 25) k_max h (69 / 20) 1 k := by
  unfold clippedGwwStep
  apply le_min hkmax
  apply le_trans _ (le_max_right _ _)
  by_cases hle : k ≤ 6 / 5
  · have hd : 0 < driftGww (69 / 20) 1 k := driftGww_pos_on_mid hk hle
    nlinarith
  · -- For k > 6/5, k + h * (R_gww k - 2k / 3.45) >= k * (1 - 2h / 3.45) >= (6/5)*(1 - 1/3.45) > 0.85 > 0.56!
    have hkpos : 0 < k := by linarith
    have hRpos : 0 < R_gww k := (R_gww_bounds hkpos.le).2.2 hkpos
    unfold driftGww
    nlinarith

lemma clippedGwwStep_preserves_lower_well {k_max h k : ℝ}
    (hfl : (4 / 25 : ℝ) ≤ k_max) (hh0 : 0 < h)
    (hk0 : (4 / 25 : ℝ) ≤ k) (hk1 : k ≤ 21 / 50) :
    (4 / 25 : ℝ) ≤ clippedGwwStep (4 / 25) k_max h (69 / 20) 1 k ∧
      clippedGwwStep (4 / 25) k_max h (69 / 20) 1 k ≤ 21 / 50 := by
  unfold clippedGwwStep
  have hd : driftGww (69 / 20) 1 k < 0 := driftGww_neg_on_lower le_rfl (by linarith) hk1
  have hnext_le : k + h * driftGww (69 / 20) 1 k ≤ 21 / 50 := by nlinarith
  constructor
  · exact le_min hfl (le_max_left _ _)
  · exact (min_le_right _ _).trans (max_le (by norm_num) hnext_le)

/-- **Theorem 3 (`wave_driven_blastema_engram_transfer_and_persistence_theorem`, `.mathematics`):**
Proves that a trunk-conducted coherent wave (`c₊ ≥ 24/25`, `c₋ ≤ 9/20`, `0 < h ≤ 1/2`, `k_max ≥ 2`)
breaks exact lateral symmetry `K₊(0) = K₋(0) = 14/25` in one step, and once separated across the
saddle (`K₊ ≥ 14/25`, `4/25 ≤ K₋ ≤ 21/50`, `k_max ≥ 14/25`, `0 < h ≤ 1/2`), clipped living
`gwwProfile` dynamics permanently retains `K₊(t) - K₋(t) ≥ 7/50 > 0` at quiet rest (`c = 1`) for
all `t : ℕ`. -/
theorem wave_driven_blastema_engram_transfer_and_persistence_theorem :
    -- (1) Symmetry breaking from exact zero head engram K₊ = K₋ = 14/25 under coherent wave
    (∀ (k_max h c_pos c_neg : ℝ), (2 : ℝ) ≤ k_max → 0 < h → h ≤ 1 / 2 →
      (24 / 25 : ℝ) ≤ c_pos → c_neg ≤ 9 / 20 →
      clippedGwwStep (4 / 25) k_max h (69 / 20) c_neg (14 / 25) < 14 / 25 ∧
      (14 / 25 : ℝ) < clippedGwwStep (4 / 25) k_max h (69 / 20) c_pos (14 / 25)) ∧
    -- (2) Permanent post-wave engram persistence at quiet rest (c = 1) for all t : ℕ
    (∀ (k_max h kp0 km0 : ℝ), (14 / 25 : ℝ) ≤ k_max → 0 < h → h ≤ 1 / 2 →
      (14 / 25 : ℝ) ≤ kp0 → (4 / 25 : ℝ) ≤ km0 → km0 ≤ 21 / 50 →
      ∀ t : ℕ,
        (7 / 50 : ℝ) ≤
          clippedGwwTraj (4 / 25) k_max h (69 / 20) 1 t kp0 -
          clippedGwwTraj (4 / 25) k_max h (69 / 20) 1 t km0) := by
  constructor
  · intro k_max h c_pos c_neg hkmax hh0 hh1 hcp hcn
    have hdp : 0 < driftGww (69 / 20) c_pos (14 / 25) := driftGww_wave_paired_pos hcp
    have hdn : driftGww (69 / 20) c_neg (14 / 25) < 0 := driftGww_wave_unpaired_neg hcn
    constructor
    · unfold clippedGwwStep
      have h1 : (14 / 25 : ℝ) + h * driftGww (69 / 20) c_neg (14 / 25) < 14 / 25 := by nlinarith
      exact (min_le_right _ _).trans_lt (max_lt (by norm_num) h1)
    · unfold clippedGwwStep
      have h1 : (14 / 25 : ℝ) < (14 / 25 : ℝ) + h * driftGww (69 / 20) c_pos (14 / 25) := by nlinarith
      exact lt_min (by linarith) (lt_of_lt_of_le h1 (le_max_right _ _))
  · intro k_max h kp0 km0 hkmax hh0 hh1 hkp0 hkm0 hkm1 t
    have hinv : ∀ n kp km, (14 / 25 : ℝ) ≤ kp → (4 / 25 : ℝ) ≤ km → km ≤ 21 / 50 →
        (14 / 25 : ℝ) ≤ clippedGwwTraj (4 / 25) k_max h (69 / 20) 1 n kp ∧
        (4 / 25 : ℝ) ≤ clippedGwwTraj (4 / 25) k_max h (69 / 20) 1 n km ∧
        clippedGwwTraj (4 / 25) k_max h (69 / 20) 1 n km ≤ 21 / 50 := by
      intro n
      induction n with
      | zero => intro kp km hp hm0 hm1; exact ⟨hp, hm0, hm1⟩
      | succ n ih =>
        intro kp km hp hm0 hm1
        simp only [clippedGwwTraj]
        have hp' := clippedGwwStep_preserves_upper_well hkmax hh0 hh1 hp
        obtain ⟨hm0', hm1'⟩ :=
          clippedGwwStep_preserves_lower_well (k_max := k_max) (by linarith) hh0 hm0 hm1
        exact ih _ _ hp' hm0' hm1'
    obtain ⟨hp_t, _, hm_t⟩ := hinv t kp0 km0 hkp0 hkm0 hkm1
    linarith

end BlastemaEngramTransfer

/-! ## Section 4 — Registered Rung-0 `NodeMeta` Entries (3 Nodes: 3 `.mathematics`) -/

def node_gww_bistable_wells_and_neck_wall_pinning_theorem : NodeMeta :=
  { decl := ``gww_bistable_wells_and_neck_wall_pinning_theorem,
    rung := 0, kind := .proven, root := .mathematics,
    title := "GWW BISTABLE WELLS & LIVING NECK-WALL PINNING: proves exact landmark ordering 0 < 4/25 < k_saddle < 14/25 < k_upper < 3/2 for gwwProfile at r = 3.45, forever lower-floor pinning at k_floor = 0.16 for all c <= 1 (k_max >= 0.16, h >= 0), strictly negative opposing-boundary drift for c <= 0.40 and k > 0, and exact 6-segment 1H vs 2H uniform-frozen penalty vs living neck-wall maintenance relief",
    paper := "EXP-LEVIN-MORPH-01; EXP-LEVIN-MORPH-02; BioelectricMorphogenesisBasinLaws.lean" }

def node_morphogenetic_intercalary_homeostasis_and_decoupling_theorem : NodeMeta :=
  { decl := ``morphogenetic_intercalary_homeostasis_and_decoupling_theorem,
    rung := 0, kind := .proven, root := .mathematics,
    title := "INTERCALARY BIOELECTRIC MORPHOGENETIC HOMEOSTASIS & DECOUPLING: proves self-stopping growth and regenerative return to a finite halting length L* >= 2 from every seed or amputated length 2 <= L_init <= L* under local cosine phase-drop tension 1 - cos(Theta/(L-1)) (0 < Theta <= pi, 0 < theta_grow) without any hardcoded size, runaway proliferation L_0 + t under persistent supra-threshold decoupled tension, and immediate arrest L_0 under zero tension (0 <= theta_grow)",
    paper := "EXP-LEVIN-MORPH-02; BioelectricMorphogenesisBasinLaws.lean" }

def node_wave_driven_blastema_engram_transfer_and_persistence_theorem : NodeMeta :=
  { decl := ``wave_driven_blastema_engram_transfer_and_persistence_theorem,
    rung := 0, kind := .proven, root := .mathematics,
    title := "WAVE-DRIVEN BLASTEMA ENGRAM TRANSFER & NON-VOLATILE PERSISTENCE: proves coherent trunk-conducted waves (c_+ >= 24/25, c_- <= 9/20, 0 < h <= 1/2, k_max >= 2) break exact lateral symmetry K_+ = K_- = 14/25 in one step, and once separated across the gwwProfile saddle (K_+ >= 14/25, 4/25 <= K_- <= 21/50, k_max >= 14/25, 0 < h <= 1/2), clipped living dynamics preserves K_+(t) - K_-(t) >= 7/50 > 0 indefinitely at quiet rest (c = 1) for all t : Nat",
    paper := "EXP-LEVIN-MORPH-02; BioelectricMorphogenesisBasinLaws.lean" }

end
end Foundation.Rung0.BioelectricMorphogenesisBasinLaws
