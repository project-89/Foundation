/-
Rung 0 (substrate) — MÖBIUS-INVERTED SCHUR MULTIPOLE STRATA, ZERO-TAX NON-NEGATIVE EXCESS BORN,
FIXED-MEMORY TENSOR-SKETCH SCHUR FACTORIZATION & RÉNYI-2 PURITY, AND SPLIT-UV/IR 2-STEP HOLONOMY
CUSP & FULL-RANK HUB-ROUTING LIFT LAWS (Wave 29):

1. MÖBIUS-INVERTED SCHUR MULTIPOLE STRATA, NO DOUBLE-COUNTING & NOISY-OR COMPLEMENT RETENTION:
   (a) Nested monotone Schur-product multipole kernels `K j = ∏_{k ≤ j} f k` (`0 ≤ f k ≤ 1`) satisfy
       `0 ≤ K (j + 1) ≤ K j ≤ 1`; their Möbius-inverted orthogonal strata
       `K_orth j = K j - K (j + 1)` (`K_orth last = K last`) are everywhere nonnegative
       (`0 ≤ K_orth j`) and obey the exact telescoping conservation identity
       `∑ j, K_orth j = K 0 ≤ 1` (ZERO double-counting), whereas raw multipole summation satisfies
       `(m + 1) * K last ≤ ∑ j, K j` (overcounting any top-order match by factor `m + 1`);
   (b) Independent complement retention (Noisy-OR): for mixing weights `a : Fin n → ℝ` with
       `0 ≤ a j < 1`, the retained base mass `∏ j, (1 - a j)` lies strictly in `(0, 1]`, yielding an
       exact additive finite novel-ending log-loss decomposition and uniform cap ceiling
       `-Real.log ((∏ j, (1 - a j)) * p_base) ≤ -Real.log p_base - n * Real.log (1 - a_max)`;
   (c) Upstream Spine `loheRHS` (`twoOscAmpQuat` / `twoOscMotherEnergy`) coupling + concrete `m = 3`
       (4-order) witness (`f = ![1, 4/5, 3/4, 2/3]`, `K = ![1, 4/5, 3/5, 2/5]`,
       `K_orth = ![1/5, 1/5, 1/5, 2/5]`) proving raw additive saturation (`14/5 > 3/2`) crushes a
       novel-ending base target (`imI → 1`) while Möbius-inverted orthogonal strata (`1 < 3/2`)
       preserve base-manifold recovery (`re → 1`);

2. ZERO-TAX NON-NEGATIVE EXCESS BORN, SALIENCE-PRESERVING LOG-ODDS & SOFT DIRICHLET NLL CEILING:
   (a) Zero-Tax Non-Negative Excess Born `e_pos c s b = s * Real.log (1 + c * b)` (`0 ≤ s ≤ 1`,
       `c > 0`, `b ≥ 0`) satisfies `0 ≤ e_pos c s b`, exact vanishing on unseen words (`b = 0 → 0`)
       and closed-class hubs (`s = 0 → 0`), whereas negative-shifted log-Born
       `e_raw c δ b = Real.log (c * b + δ)` (`0 < δ < 1`) inflicts a strict negative tax
       `e_raw c δ 0 = Real.log δ < 0` on every unseen token;
   (b) Exact pairwise log-odds invariance for any two unseen words (`b₁ = b₂ = 0`) or closed-class
       hubs (`s₁ = s₂ = 0`), while strictly boosting any salient seen target (`s > 0, b > 0 → 0 < e_pos`);
   (c) Exact Soft Dirichlet Floor universal NLL ceiling: for any probability law `p` (`p v ≥ 0`),
       positive background `p_bg v > 0`, and `0 < ε < 1`,
       `(1 - ε) * p v + ε * p_bg v ≥ ε * p_bg v > 0` and
       `-Real.log ((1 - ε) * p v + ε * p_bg v) ≤ -Real.log (ε * p_bg v)` (while conserving unit
       total probability whenever `∑ p = ∑ p_bg = 1`);
   (d) Upstream Spine `loheRHS` coupling + concrete witness (`c = 1, δ = 1/4, ℓ_hub = 1, ℓ_riv = 0,
       b_hub = 0, b_riv = 3/4`) proving `e_pos` preserves closed-class hub routing (`re → 1`, for
       every rival salience `0 ≤ s_riv ≤ 1`) while unmasked negative-shifted Born flips it (`imI → 1`);

3. FIXED-MEMORY TENSOR-SKETCH HADAMARD SCHUR FACTORIZATION & RÉNYI-2 SELF-CONFIDENCE PURITY:
   (a) On product feature index `Fin R₁ × Fin R₂` with lifted features `Ψ_a (r₁, r₂) = φ_a r₁`,
       `Ψ_b (r₁, r₂) = φ_b r₂`, the fixed-memory elementwise Hadamard inner product
       `dotProduct (Ψ_a ⊙ Ψ_b) (Ψ_a' ⊙ Ψ_b')` equals the EXACT Schur kernel product
       `(dotProduct φ_a φ_a') * (dotProduct φ_b φ_b')` (zero ring buffer), and the induced Gram
       matrix is `Matrix.PosSemidef`; moreover, the fixed-size `D × R` Nadaraya-Watson associative
       operator `M = ∑ i, w i • (v i ⊗ Φ i)` and `R`-vector normalizer `d = ∑ i, w i • Φ i` yield
       the exact convex readout `v_hat = (M *ᵥ q) / ⟨d, q⟩ = ∑ i, q_i • v_i`;
   (b) Exact Fixed-Memory Rényi-2 Self-Confidence / Norm Identity: for unit vectors `‖v i‖ = 1` and
       convex weights `q i ≥ 0, ∑ q i = 1`, `‖v_hat‖² ≤ 1`, equals `1` when all vectors align to a
       single unit target `v₀` (or on a Dirac echo `q i₀ = 1`), and on pairwise-orthogonal unit
       vectors equals the EXACT Rényi-2 purity `‖v_hat‖² = ∑ i, (q i)²` (`= 1 / k` on uniform
       diffuse hubs, `= 1` on pure single-target echoes);
   (c) Upstream Spine `loheRHS` coupling (`O(D)`-invariant) + concrete `D = 2, R = 2` fixed-memory
       `(M, d)` witness separating a pure entity echo (`‖v_hat‖² = 1`, `re → 1`) from a diffuse
       hub collision (`‖v_hat‖² = 1/2`); AND

4. SPLIT-UV/IR 2-STEP HOLONOMY CUSP RESIDUAL & FULL-RANK HUB-ROUTING LIFT:
   (a) Exact Split-UV/IR Zero-Drift Bayes Restoration: for positive IR law `p_ir` (`0 < p_ir v`,
       `∑ p_ir v = 1`), empirical 2-step counts `c v ≥ 0` (`r = ∑ c v`), and smoothing `α > 0`, the
       `e`-flat log-ratio cusp residual `Δ₂ v = Real.log ((c v + α * p_ir v) / ((r + α) * p_ir v))`
       satisfies exact Bayes posterior recovery `p_ir v * Real.exp (Δ₂ v) = (c v + α * p_ir v) / (r + α)`,
       exact zero partition-function drift `∑ v, p_ir v * Real.exp (Δ₂ v) = 1`, exact IR-consistency
       vanishing (`r = 0 ∨ c v = r * p_ir v → Δ₂ v = 0`), strict UV cusp lift (`r * p_ir v < c v → 0 < Δ₂ v`),
       and strict Gibbs-ringing suppression (`c v < r * p_ir v → Δ₂ v < 0`);
   (b) Complementary Pivot Covering (`S ∪ Sᶜ = Finset.univ`, `Disjoint S Sᶜ`, exact pivot-mass
       conservation) + Rank-`r` Bottleneck Linear-Independence Obstruction for `H > r` (no linear map
       factoring through `Fin r → ℝ` has `H` linearly independent hub responses, its range has
       `finrank ≤ r < H`, and it cannot realize `H` linearly independent targets), contrasted against
       the full-rank `ℝ^H` hub projection + complementary content-class operator separating every
       hub and content target cleanly in Spine `loheRHS` (`re → 1`) with explicit `H = 3, r = 1` and
       `V = 3` Split-UV/IR witnesses.

UPSTREAM SPINE ROOTS VS. SUPPORTING SCAFFOLDS (honest verified inventory):
- **Genuine upstream Spine-rooted objects reached directly by ALL 4 theorem types (`Tools/GenViews.lean`):**
  - All 4 headline theorems directly reference `Foundation.Rung0.loheRHS` (via `twoOscAmpQuat` and
    `twoOscMotherEnergy` with explicit `diagDriveQuat`), and Theorem 4 also directly references
    Wave 26 `FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.twoOsc_tie_freeze`.
- **SCOPE (honest; do not round up):**
  - This module formalizes standalone finite-dimensional multipole Möbius algebra, excess-Born and
    Dirichlet-floor analysis, fixed-memory Tensor-Sketch / Nadaraya-Watson linear algebra, Split-UV/IR
    Dirichlet-Bayes log-ratio algebra, finite-dimensional linear-rank obstructions, and scalar-drive
    `loheRHS` modelling bridges. No formal equivalence with any external Python runtime, corpus,
    tokenizer, or empirical benchmark is proved here. Each `NodeMeta` record explicitly declares its
    `loheRHS` scalar-drive modelling bridge in `imports`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Rung0_Substrate.TimeAsDepthAndAdaptiveSettling
import Foundation.Rung0_Substrate.RestingRingWinnerTakeAllAndRivalCancellation
import Foundation.Rung0_Substrate.UnifiedOrganIntegrationAndGroundingLaws
import Foundation.Rung0_Substrate.FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.MobiusSchurTensorSketchAndHolonomyCuspLaws

open Foundation.Meta
open Foundation.Rung0
open Filter Finset Matrix
open scoped BigOperators RealInnerProductSpace Quaternion Topology

noncomputable section

/-! ============================================================================
    SECTION 0 — SHARED UPSTREAM ROOTED WRAPPERS & EUCLIDEAN HELPERS
    ============================================================================ -/

section SharedHelpersW29

/-- Alias for Wave 19 `twoOscAmpQuat` (`S¹ ⊂ S³ ⊂ ℍ` `loheRHS` competition trajectory). -/
abbrev twoOscAmpQuatW29 :=
  Foundation.Rung0.RestingRingWinnerTakeAllAndRivalCancellation.twoOscAmpQuat

/-- Alias for Wave 19 `twoOscMotherEnergy`. -/
abbrev twoOscMotherEnergyW29 :=
  Foundation.Rung0.RestingRingWinnerTakeAllAndRivalCancellation.twoOscMotherEnergy

/-- Alias for Wave 15 `diagDriveQuat`. -/
abbrev diagDriveQuatW29 :=
  Foundation.Rung0.TimeAsDepthAndAdaptiveSettling.diagDriveQuat

/-- Named extraction pack for two-oscillator `loheRHS` ODE, dissipation, and limits. -/
private structure TwoOscPackW29 (r₁ r₂ g₁ g₂ : ℝ) : Prop where
  norm_one : ∀ τ : ℝ, ‖twoOscAmpQuatW29 r₁ r₂ g₁ g₂ τ‖ = 1
  ode : ∀ τ : ℝ,
    HasDerivAt (twoOscAmpQuatW29 r₁ r₂ g₁ g₂)
      (loheRHS (twoOscAmpQuatW29 r₁ r₂ g₁ g₂ τ)
        (-diagDriveQuatW29 ![g₁, g₂, 0, 0] (twoOscAmpQuatW29 r₁ r₂ g₁ g₂ τ))) τ
  energy_deriv : ∀ τ : ℝ,
    HasDerivAt (fun t => twoOscMotherEnergyW29 g₁ g₂ (twoOscAmpQuatW29 r₁ r₂ g₁ g₂ t))
      (-(‖loheRHS (twoOscAmpQuatW29 r₁ r₂ g₁ g₂ τ)
        (-diagDriveQuatW29 ![g₁, g₂, 0, 0] (twoOscAmpQuatW29 r₁ r₂ g₁ g₂ τ))‖ ^ 2)) τ
  gt_diss : g₂ < g₁ → ∀ τ : ℝ,
    -(‖loheRHS (twoOscAmpQuatW29 r₁ r₂ g₁ g₂ τ)
      (-diagDriveQuatW29 ![g₁, g₂, 0, 0] (twoOscAmpQuatW29 r₁ r₂ g₁ g₂ τ))‖ ^ 2) < 0
  gt_re_lim : g₂ < g₁ → Tendsto (fun τ : ℝ => (twoOscAmpQuatW29 r₁ r₂ g₁ g₂ τ).re) atTop (nhds 1)
  gt_im_lim : g₂ < g₁ → Tendsto (fun τ : ℝ => (twoOscAmpQuatW29 r₁ r₂ g₁ g₂ τ).imI) atTop (nhds 0)
  lt_diss : g₁ < g₂ → ∀ τ : ℝ,
    -(‖loheRHS (twoOscAmpQuatW29 r₁ r₂ g₁ g₂ τ)
      (-diagDriveQuatW29 ![g₁, g₂, 0, 0] (twoOscAmpQuatW29 r₁ r₂ g₁ g₂ τ))‖ ^ 2) < 0
  lt_re_lim : g₁ < g₂ → Tendsto (fun τ : ℝ => (twoOscAmpQuatW29 r₁ r₂ g₁ g₂ τ).re) atTop (nhds 0)
  lt_im_lim : g₁ < g₂ → Tendsto (fun τ : ℝ => (twoOscAmpQuatW29 r₁ r₂ g₁ g₂ τ).imI) atTop (nhds 1)

private lemma twoOsc_core_w29 {r₁ r₂ : ℝ} (hr₁ : 0 < r₁) (hr₂ : 0 < r₂) (g₁ g₂ : ℝ) :
    TwoOscPackW29 r₁ r₂ g₁ g₂ := by
  obtain ⟨⟨_, _, ⟨h2osc, _⟩⟩, _, _⟩ :=
    UnifiedOrganIntegrationAndGroundingLaws.autonomous_freeroll_thought_threeway_agency_and_detached_world_viability.{0, 0, 0, 0, 0, 0, 0, 0, 0, 0}
  obtain ⟨hnorm, hode, henergy, hgt, hlt⟩ := h2osc r₁ r₂ g₁ g₂ hr₁ hr₂
  exact ⟨hnorm, hode, henergy,
    fun h => (hgt h).1, fun h => (hgt h).2.2.1, fun h => (hgt h).2.2.2,
    fun h => (hlt h).1, fun h => (hlt h).2.2.1, fun h => (hlt h).2.2.2⟩

/-- Explicit constructor for a 2D Euclidean vector in `EuclideanSpace ℝ (Fin 2)`. -/
def mkEuc2W29 (x y : ℝ) : EuclideanSpace ℝ (Fin 2) :=
  (EuclideanSpace.equiv (Fin 2) ℝ).symm ![x, y]

lemma inner_mkEuc2W29 (x₁ y₁ x₂ y₂ : ℝ) :
    inner ℝ (mkEuc2W29 x₁ y₁) (mkEuc2W29 x₂ y₂) = x₁ * x₂ + y₁ * y₂ := by
  rw [PiLp.inner_apply, Fin.sum_univ_two]
  simp [mkEuc2W29, mul_comm]

lemma norm_sq_mkEuc2W29 (x y : ℝ) :
    ‖mkEuc2W29 x y‖ ^ 2 = x ^ 2 + y ^ 2 := by
  rw [← real_inner_self_eq_norm_sq, inner_mkEuc2W29]
  ring

lemma norm_mkEuc2W29_eq_one {x y : ℝ} (h : x ^ 2 + y ^ 2 = 1) :
    ‖mkEuc2W29 x y‖ = 1 := by
  have hsq : ‖mkEuc2W29 x y‖ ^ 2 = 1 ^ 2 := by rw [norm_sq_mkEuc2W29, h]; norm_num
  nlinarith [norm_nonneg (mkEuc2W29 x y)]

end SharedHelpersW29

/-! ============================================================================
    SECTION 1 — MÖBIUS-INVERTED SCHUR MULTIPOLE STRATA & NO DOUBLE-COUNTING
    ============================================================================ -/

section MobiusSchurMultipoleInversion

/-- Nested Schur-product multipole kernel `K j = ∏_{k ≤ j} f k` obtained by multiplying lag
factors `f : Fin (m + 1) → ℝ` in `[0, 1]`. -/
def schurMultipoleKernelW29 {m : ℕ} (f : Fin (m + 1) → ℝ) (j : Fin (m + 1)) : ℝ :=
  ∏ k ∈ Finset.univ.filter (fun k : Fin (m + 1) => k ≤ j), f k

/-- Möbius-inverted orthogonal multipole stratum:
`K_orth j = K j - K (j + 1)` for `j < last` and `K_orth last = K last`. -/
def mobiusStratumW29 {m : ℕ} (K : Fin (m + 1) → ℝ) (j : Fin (m + 1)) : ℝ :=
  if h : j.val < m then K j - K ⟨j.val + 1, Nat.succ_lt_succ h⟩ else K j

/-- Independent complement retention (Noisy-OR) base survival factor `∏ j, (1 - a j)`. -/
def noisyOrRetentionW29 {n : ℕ} (a : Fin n → ℝ) : ℝ :=
  ∏ j : Fin n, (1 - a j)

lemma schurMultipoleKernelW29_zero {m : ℕ} (f : Fin (m + 1) → ℝ) :
    schurMultipoleKernelW29 f 0 = f 0 := by
  unfold schurMultipoleKernelW29
  have hfilt : Finset.univ.filter (fun k : Fin (m + 1) => k ≤ 0) = {0} := by
    ext k
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton,
      Fin.le_iff_val_le_val, Fin.val_zero, Fin.ext_iff]
    omega
  rw [hfilt, Finset.prod_singleton]

lemma schurMultipoleKernelW29_succ {m : ℕ} (f : Fin (m + 1) → ℝ) (j : Fin m) :
    schurMultipoleKernelW29 f j.succ = f j.succ * schurMultipoleKernelW29 f j.castSucc := by
  unfold schurMultipoleKernelW29
  have hfilt :
      Finset.univ.filter (fun k : Fin (m + 1) => k ≤ j.succ) =
        insert j.succ (Finset.univ.filter (fun k : Fin (m + 1) => k ≤ j.castSucc)) := by
    ext k
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert,
      Fin.le_iff_val_le_val, Fin.val_succ, Fin.val_castSucc, Fin.ext_iff]
    omega
  have hnotmem :
      j.succ ∉ Finset.univ.filter (fun k : Fin (m + 1) => k ≤ j.castSucc) := by
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Fin.le_iff_val_le_val,
      Fin.val_succ, Fin.val_castSucc]
    omega
  rw [hfilt, Finset.prod_insert hnotmem]

lemma schurMultipoleKernelW29_bounds {m : ℕ} {f : Fin (m + 1) → ℝ}
    (hf : ∀ k, 0 ≤ f k ∧ f k ≤ 1) (j : Fin (m + 1)) :
    0 ≤ schurMultipoleKernelW29 f j ∧ schurMultipoleKernelW29 f j ≤ 1 := by
  unfold schurMultipoleKernelW29
  exact ⟨Finset.prod_nonneg (fun k _ => (hf k).1),
    Finset.prod_le_one (fun k _ => (hf k).1) (fun k _ => (hf k).2)⟩

lemma schurMultipoleKernelW29_step_le {m : ℕ} {f : Fin (m + 1) → ℝ}
    (hf : ∀ k, 0 ≤ f k ∧ f k ≤ 1) (j : Fin m) :
    schurMultipoleKernelW29 f j.succ ≤ schurMultipoleKernelW29 f j.castSucc := by
  rw [schurMultipoleKernelW29_succ]
  have hKnn : 0 ≤ schurMultipoleKernelW29 f j.castSucc :=
    (schurMultipoleKernelW29_bounds hf j.castSucc).1
  nlinarith [(hf j.succ).2, hKnn]

lemma antitone_of_succ_le_w29 {m : ℕ} {K : Fin (m + 1) → ℝ}
    (hstep : ∀ j : Fin m, K j.succ ≤ K j.castSucc) :
    ∀ {i j : Fin (m + 1)}, i ≤ j → K j ≤ K i := by
  intro i j
  induction j using Fin.induction with
  | zero =>
    intro hij
    have hi : i = 0 := Fin.ext (Nat.eq_zero_of_le_zero hij)
    rw [hi]
  | succ j ih =>
    intro hij
    rcases eq_or_lt_of_le hij with rfl | hlt
    · exact le_rfl
    · have hle : i ≤ j.castSucc := by
        rw [Fin.le_iff_val_le_val, Fin.val_castSucc]
        exact Nat.le_of_lt_succ hlt
      exact le_trans (hstep j) (ih hle)

lemma mobiusStratumW29_nonneg {m : ℕ} {K : Fin (m + 1) → ℝ}
    (hstep : ∀ j : Fin m, K j.succ ≤ K j.castSucc)
    (hlast : 0 ≤ K (Fin.last m)) (j : Fin (m + 1)) :
    0 ≤ mobiusStratumW29 K j := by
  unfold mobiusStratumW29
  split_ifs with hj
  · have hstep' := hstep ⟨j.val, hj⟩
    have h1 : (⟨j.val, hj⟩ : Fin m).castSucc = j := Fin.ext rfl
    have h2 : (⟨j.val, hj⟩ : Fin m).succ = ⟨j.val + 1, Nat.succ_lt_succ hj⟩ := Fin.ext rfl
    rw [h1, h2] at hstep'
    linarith
  · have hlast_eq : j = Fin.last m := by
      apply Fin.ext
      simp only [Fin.val_last]
      omega
    rw [hlast_eq]
    exact hlast

/-- Exact Möbius telescoping conservation: `∑ j, K_orth j = K 0` for ANY sequence `K`. -/
lemma sum_mobiusStratumW29_eq_zero {m : ℕ} (K : Fin (m + 1) → ℝ) :
    ∑ j : Fin (m + 1), mobiusStratumW29 K j = K 0 := by
  induction m with
  | zero =>
    rw [Fin.sum_univ_one]
    simp [mobiusStratumW29]
  | succ m ih =>
    rw [Fin.sum_univ_succ]
    have h0 : mobiusStratumW29 K 0 = K 0 - K ((0 : Fin (m + 1)).succ) := by
      unfold mobiusStratumW29
      simp only [Fin.val_zero, Nat.zero_lt_succ, ↓reduceDIte]
      rfl
    have hshift :
        ∀ j : Fin (m + 1),
          mobiusStratumW29 K j.succ = mobiusStratumW29 (fun i : Fin (m + 1) => K i.succ) j := by
      intro j
      unfold mobiusStratumW29
      by_cases hj : j.val < m
      · have hjs : j.succ.val < m + 1 := Nat.succ_lt_succ hj
        simp only [hj, hjs, ↓reduceDIte]
        rfl
      · have hjs : ¬ (j.succ.val < m + 1) := by
          simp only [Fin.val_succ]
          omega
        simp only [hj, hjs, ↓reduceDIte]
    rw [h0]
    have hsum :
        ∑ j : Fin (m + 1), mobiusStratumW29 K j.succ =
          ∑ j : Fin (m + 1), mobiusStratumW29 (fun i : Fin (m + 1) => K i.succ) j :=
      Finset.sum_congr rfl (fun j _ => hshift j)
    rw [hsum, ih (fun i : Fin (m + 1) => K i.succ)]
    ring

/-- Raw additive multipole overcounting bound: `(m + 1) * K last ≤ ∑ j, K j`. -/
lemma raw_multipole_overcount_ge {m : ℕ} {K : Fin (m + 1) → ℝ}
    (hstep : ∀ j : Fin m, K j.succ ≤ K j.castSucc) :
    ((m + 1 : ℕ) : ℝ) * K (Fin.last m) ≤ ∑ j : Fin (m + 1), K j := by
  calc
    ((m + 1 : ℕ) : ℝ) * K (Fin.last m)
        = ∑ _j : Fin (m + 1), K (Fin.last m) := by
          rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    _ ≤ ∑ j : Fin (m + 1), K j :=
          Finset.sum_le_sum (fun j _ => antitone_of_succ_le_w29 hstep (Fin.le_last j))

/-- Noisy-OR independent complement retention bounds and exact finite log-loss decomposition. -/
lemma noisyOrRetentionW29_bounds {n : ℕ} {a : Fin n → ℝ}
    (ha : ∀ j, 0 ≤ a j ∧ a j < 1) :
    0 < noisyOrRetentionW29 a ∧ noisyOrRetentionW29 a ≤ 1 := by
  unfold noisyOrRetentionW29
  exact ⟨Finset.prod_pos (fun j _ => by linarith [(ha j).2]),
    Finset.prod_le_one (fun j _ => by linarith [(ha j).2]) (fun j _ => by linarith [(ha j).1])⟩

lemma noisyOrRetentionW29_nll_decomp {n : ℕ} {a : Fin n → ℝ}
    (ha : ∀ j, 0 ≤ a j ∧ a j < 1) {p_base : ℝ} (hp : 0 < p_base) :
    0 < noisyOrRetentionW29 a * p_base ∧
    -Real.log (noisyOrRetentionW29 a * p_base) =
      -Real.log p_base - ∑ j : Fin n, Real.log (1 - a j) := by
  have hret := (noisyOrRetentionW29_bounds ha).1
  refine ⟨mul_pos hret hp, ?_⟩
  rw [Real.log_mul hret.ne' hp.ne']
  have hlogprod :
      Real.log (noisyOrRetentionW29 a) = ∑ j : Fin n, Real.log (1 - a j) := by
    unfold noisyOrRetentionW29
    exact Real.log_prod (fun j _ => by linarith [(ha j).2])
  rw [hlogprod]
  ring

lemma noisyOrRetentionW29_nll_ceiling {n : ℕ} {a : Fin n → ℝ} {a_max p_base : ℝ}
    (ha : ∀ j, 0 ≤ a j ∧ a j ≤ a_max) (hamax : a_max < 1) (hp : 0 < p_base) :
    (1 - a_max) ^ n ≤ noisyOrRetentionW29 a ∧
    -Real.log (noisyOrRetentionW29 a * p_base) ≤
      -Real.log p_base - (n : ℝ) * Real.log (1 - a_max) := by
  have h1m : 0 < 1 - a_max := by linarith
  have hpow_le : (1 - a_max) ^ n ≤ noisyOrRetentionW29 a := by
    unfold noisyOrRetentionW29
    calc
      (1 - a_max) ^ n = ∏ _j : Fin n, (1 - a_max) := by
        rw [Finset.prod_const, Finset.card_univ, Fintype.card_fin]
      _ ≤ ∏ j : Fin n, (1 - a j) :=
        Finset.prod_le_prod (fun _ _ => h1m.le) (fun j _ => by linarith [(ha j).2])
  have hprod_pos : 0 < (1 - a_max) ^ n * p_base := mul_pos (pow_pos h1m n) hp
  have hle_mul : (1 - a_max) ^ n * p_base ≤ noisyOrRetentionW29 a * p_base :=
    mul_le_mul_of_nonneg_right hpow_le hp.le
  have hlog := Real.log_le_log hprod_pos hle_mul
  rw [Real.log_mul (pow_pos h1m n).ne' hp.ne', Real.log_pow] at hlog
  exact ⟨hpow_le, by linarith⟩

/-- Concrete `m = 3` (4-order) multipole factor witness:
`f = ![1, 4/5, 3/4, 2/3]` ⇒ `K = ![1, 4/5, 3/5, 2/5]`, `K_orth = ![1/5, 1/5, 1/5, 2/5]`. -/
def fWitMobiusW29 : Fin 4 → ℝ := ![1, 4 / 5, 3 / 4, 2 / 3]
def aWitNoisyOrW29 : Fin 4 → ℝ := fun _ => (1 / 2 : ℝ)

/-- **Headline Theorem 1 (Wave 29 — Möbius-Inverted Schur Multipole Strata, Zero Double-Counting & Noisy-OR Complement Retention, `.rooted`).** -/
theorem mobius_schur_multipole_inversion_and_no_double_counting :
    -- (a) Exact nonnegativity, telescoping conservation (zero double-counting) & raw overcount
    --     for general antitone kernels AND explicitly for nested Schur-product multipole kernels
    (∀ (m : ℕ) (K : Fin (m + 1) → ℝ),
      (∀ j : Fin m, K j.succ ≤ K j.castSucc) → 0 ≤ K (Fin.last m) → K 0 ≤ 1 →
      (∀ j : Fin (m + 1), 0 ≤ mobiusStratumW29 K j) ∧
      ∑ j : Fin (m + 1), mobiusStratumW29 K j = K 0 ∧
      ∑ j : Fin (m + 1), mobiusStratumW29 K j ≤ 1 ∧
      ((m + 1 : ℕ) : ℝ) * K (Fin.last m) ≤ ∑ j : Fin (m + 1), K j) ∧
    (∀ (m : ℕ) (f : Fin (m + 1) → ℝ),
      (∀ k, 0 ≤ f k ∧ f k ≤ 1) →
      let K := schurMultipoleKernelW29 f
      (∀ j : Fin (m + 1), 0 ≤ K j ∧ K j ≤ 1) ∧
      (∀ j : Fin m, K j.succ ≤ K j.castSucc) ∧
      (∀ j : Fin (m + 1), 0 ≤ mobiusStratumW29 K j) ∧
      ∑ j : Fin (m + 1), mobiusStratumW29 K j = K 0 ∧
      ∑ j : Fin (m + 1), mobiusStratumW29 K j ≤ 1 ∧
      ((m + 1 : ℕ) : ℝ) * K (Fin.last m) ≤ ∑ j : Fin (m + 1), K j) ∧
    -- (b) Independent complement retention (Noisy-OR) & finite novel-ending log-loss bound
    (∀ (n : ℕ) (a : Fin n → ℝ) (a_max p_base : ℝ),
      (∀ j, 0 ≤ a j ∧ a j ≤ a_max) → a_max < 1 → 0 < p_base →
      0 < noisyOrRetentionW29 a ∧
      noisyOrRetentionW29 a ≤ 1 ∧
      -Real.log (noisyOrRetentionW29 a * p_base) =
        -Real.log p_base - ∑ j : Fin n, Real.log (1 - a j) ∧
      -Real.log (noisyOrRetentionW29 a * p_base) ≤
        -Real.log p_base - (n : ℝ) * Real.log (1 - a_max)) ∧
    -- (c) Upstream Spine loheRHS coupling: Möbius strata preserve novel-ending base recovery (re -> 1)
    --     while raw additive multipole saturation crushes it (imI -> 1)
    (∀ (m : ℕ) (f : Fin (m + 1) → ℝ) (g_base r₁ r₂ : ℝ),
      (∀ k, 0 ≤ f k ∧ f k ≤ 1) → 0 < r₁ → 0 < r₂ →
      let K := schurMultipoleKernelW29 f
      K 0 < g_base → g_base < ((m + 1 : ℕ) : ℝ) * K (Fin.last m) →
      let g_mob := ∑ j : Fin (m + 1), mobiusStratumW29 K j
      let g_raw := ∑ j : Fin (m + 1), K j
      -- Möbius orthogonal strata preserve base-manifold recovery (re -> 1)
      (∀ τ : ℝ, HasDerivAt (twoOscAmpQuatW29 r₁ r₂ g_base g_mob)
        (loheRHS (twoOscAmpQuatW29 r₁ r₂ g_base g_mob τ)
          (-diagDriveQuatW29 ![g_base, g_mob, 0, 0] (twoOscAmpQuatW29 r₁ r₂ g_base g_mob τ))) τ) ∧
      (∀ τ : ℝ, HasDerivAt
        (fun t => twoOscMotherEnergyW29 g_base g_mob (twoOscAmpQuatW29 r₁ r₂ g_base g_mob t))
        (-(‖loheRHS (twoOscAmpQuatW29 r₁ r₂ g_base g_mob τ)
          (-diagDriveQuatW29 ![g_base, g_mob, 0, 0] (twoOscAmpQuatW29 r₁ r₂ g_base g_mob τ))‖ ^ 2)) τ) ∧
      (∀ τ : ℝ, -(‖loheRHS (twoOscAmpQuatW29 r₁ r₂ g_base g_mob τ)
        (-diagDriveQuatW29 ![g_base, g_mob, 0, 0] (twoOscAmpQuatW29 r₁ r₂ g_base g_mob τ))‖ ^ 2) < 0) ∧
      Tendsto (fun τ : ℝ => (twoOscAmpQuatW29 r₁ r₂ g_base g_mob τ).re) atTop (nhds 1) ∧
      -- Raw additive summation crushes the base target (imI -> 1, re -> 0)
      (∀ τ : ℝ, -(‖loheRHS (twoOscAmpQuatW29 r₁ r₂ g_base g_raw τ)
        (-diagDriveQuatW29 ![g_base, g_raw, 0, 0] (twoOscAmpQuatW29 r₁ r₂ g_base g_raw τ))‖ ^ 2) < 0) ∧
      Tendsto (fun τ : ℝ => (twoOscAmpQuatW29 r₁ r₂ g_base g_raw τ).imI) atTop (nhds 1) ∧
      Tendsto (fun τ : ℝ => (twoOscAmpQuatW29 r₁ r₂ g_base g_raw τ).re) atTop (nhds 0)) ∧
    -- Concrete m = 3 (4-order) witness in Spine loheRHS
    (let K := schurMultipoleKernelW29 fWitMobiusW29;
      K 0 = 1 ∧
      K (Fin.last 3) = (2 / 5 : ℝ) ∧
      ∑ j : Fin 4, mobiusStratumW29 K j = 1 ∧
      ∑ j : Fin 4, K j = (14 / 5 : ℝ) ∧
      noisyOrRetentionW29 aWitNoisyOrW29 = (1 / 16 : ℝ) ∧
      Tendsto (fun τ : ℝ =>
        (twoOscAmpQuatW29 1 1 (3 / 2) (∑ j : Fin 4, mobiusStratumW29 K j) τ).re) atTop (nhds 1) ∧
      Tendsto (fun τ : ℝ =>
        (twoOscAmpQuatW29 1 1 (3 / 2) (∑ j : Fin 4, K j) τ).imI) atTop (nhds 1)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro m K hstep hlast h0
    have hsum := sum_mobiusStratumW29_eq_zero K
    exact ⟨mobiusStratumW29_nonneg hstep hlast, hsum, by linarith, raw_multipole_overcount_ge hstep⟩
  · intro m f hf
    dsimp only
    have hbnd := schurMultipoleKernelW29_bounds hf
    have hstep := schurMultipoleKernelW29_step_le hf
    have hsum := sum_mobiusStratumW29_eq_zero (schurMultipoleKernelW29 f)
    exact ⟨hbnd, hstep, mobiusStratumW29_nonneg hstep (hbnd (Fin.last m)).1, hsum,
      by linarith [(hbnd 0).2], raw_multipole_overcount_ge hstep⟩
  · intro n a a_max p_base ha hamax hp
    have ha_lt : ∀ j, 0 ≤ a j ∧ a j < 1 := fun j => ⟨(ha j).1, lt_of_le_of_lt (ha j).2 hamax⟩
    obtain ⟨hpos, hle1⟩ := noisyOrRetentionW29_bounds ha_lt
    obtain ⟨_, hdec⟩ := noisyOrRetentionW29_nll_decomp ha_lt hp
    obtain ⟨_, hceil⟩ := noisyOrRetentionW29_nll_ceiling ha hamax hp
    exact ⟨hpos, hle1, hdec, hceil⟩
  · intro m f g_base r₁ r₂ hf hr₁ hr₂
    dsimp only
    intro hK0 hKlast
    have hstep := schurMultipoleKernelW29_step_le hf
    have hmob_eq : ∑ j : Fin (m + 1), mobiusStratumW29 (schurMultipoleKernelW29 f) j =
        schurMultipoleKernelW29 f 0 := sum_mobiusStratumW29_eq_zero _
    have hraw_ge : ((m + 1 : ℕ) : ℝ) * schurMultipoleKernelW29 f (Fin.last m) ≤
        ∑ j : Fin (m + 1), schurMultipoleKernelW29 f j := raw_multipole_overcount_ge hstep
    have hgt_mob : ∑ j : Fin (m + 1), mobiusStratumW29 (schurMultipoleKernelW29 f) j < g_base := by
      rw [hmob_eq]; exact hK0
    have hlt_raw : g_base < ∑ j : Fin (m + 1), schurMultipoleKernelW29 f j :=
      lt_of_lt_of_le hKlast hraw_ge
    have hpack_mob := twoOsc_core_w29 hr₁ hr₂ g_base
      (∑ j : Fin (m + 1), mobiusStratumW29 (schurMultipoleKernelW29 f) j)
    have hpack_raw := twoOsc_core_w29 hr₁ hr₂ g_base
      (∑ j : Fin (m + 1), schurMultipoleKernelW29 f j)
    exact ⟨hpack_mob.ode, hpack_mob.energy_deriv, hpack_mob.gt_diss hgt_mob,
      hpack_mob.gt_re_lim hgt_mob, hpack_raw.lt_diss hlt_raw,
      hpack_raw.lt_im_lim hlt_raw, hpack_raw.lt_re_lim hlt_raw⟩
  · dsimp only
    have hK0 : schurMultipoleKernelW29 fWitMobiusW29 0 = 1 := by
      rw [schurMultipoleKernelW29_zero]; norm_num [fWitMobiusW29]
    have hK1 : schurMultipoleKernelW29 fWitMobiusW29 1 = (4 / 5 : ℝ) := by
      change schurMultipoleKernelW29 fWitMobiusW29 (0 : Fin 3).succ = (4 / 5 : ℝ)
      rw [schurMultipoleKernelW29_succ]
      change fWitMobiusW29 1 * schurMultipoleKernelW29 fWitMobiusW29 0 = (4 / 5 : ℝ)
      rw [hK0]; norm_num [fWitMobiusW29]
    have hK2 : schurMultipoleKernelW29 fWitMobiusW29 2 = (3 / 5 : ℝ) := by
      change schurMultipoleKernelW29 fWitMobiusW29 (1 : Fin 3).succ = (3 / 5 : ℝ)
      rw [schurMultipoleKernelW29_succ]
      change fWitMobiusW29 2 * schurMultipoleKernelW29 fWitMobiusW29 1 = (3 / 5 : ℝ)
      rw [hK1]; simp [fWitMobiusW29]; norm_num
    have hK3 : schurMultipoleKernelW29 fWitMobiusW29 (Fin.last 3) = (2 / 5 : ℝ) := by
      change schurMultipoleKernelW29 fWitMobiusW29 (2 : Fin 3).succ = (2 / 5 : ℝ)
      rw [schurMultipoleKernelW29_succ]
      change fWitMobiusW29 3 * schurMultipoleKernelW29 fWitMobiusW29 2 = (2 / 5 : ℝ)
      rw [hK2]; simp [fWitMobiusW29]; norm_num
    have hmob : ∑ j : Fin 4, mobiusStratumW29 (schurMultipoleKernelW29 fWitMobiusW29) j = 1 := by
      rw [sum_mobiusStratumW29_eq_zero, hK0]
    have hraw : ∑ j : Fin 4, schurMultipoleKernelW29 fWitMobiusW29 j = (14 / 5 : ℝ) := by
      rw [Fin.sum_univ_four]
      have hK3' : schurMultipoleKernelW29 fWitMobiusW29 3 = (2 / 5 : ℝ) := hK3
      rw [hK0, hK1, hK2, hK3']; norm_num
    have hnor : noisyOrRetentionW29 aWitNoisyOrW29 = (1 / 16 : ℝ) := by
      unfold noisyOrRetentionW29 aWitNoisyOrW29
      rw [Fin.prod_univ_four]
      norm_num
    have hpack_mob := twoOsc_core_w29 (r₁ := 1) (r₂ := 1) zero_lt_one zero_lt_one (3 / 2)
      (∑ j : Fin 4, mobiusStratumW29 (schurMultipoleKernelW29 fWitMobiusW29) j)
    have hpack_raw := twoOsc_core_w29 (r₁ := 1) (r₂ := 1) zero_lt_one zero_lt_one (3 / 2)
      (∑ j : Fin 4, schurMultipoleKernelW29 fWitMobiusW29 j)
    refine ⟨hK0, hK3, hmob, hraw, hnor,
      hpack_mob.gt_re_lim (by rw [hmob]; norm_num),
      hpack_raw.lt_im_lim (by rw [hraw]; norm_num)⟩

end MobiusSchurMultipoleInversion

/-! ============================================================================
    SECTION 2 — ZERO-TAX NON-NEGATIVE EXCESS BORN & SOFT DIRICHLET NLL CEILING
    ============================================================================ -/

section NonnegExcessBornAndDirichletFloor

/-- Negative-shifted raw log-Born score `e_raw c δ b = log(c * b + δ)`. -/
def rawLogBornW29 (c δ b : ℝ) : ℝ :=
  Real.log (c * b + δ)

/-- Zero-Tax Non-Negative Excess Born score `e_pos c s b = s * log(1 + c * b)`. -/
def excessPosBornW29 (c s b : ℝ) : ℝ :=
  s * Real.log (1 + c * b)

/-- Soft Dirichlet Floor mixture `(1 - ε) * p v + ε * p_bg v`. -/
def softDirichletMixW29 {V : ℕ} (ε : ℝ) (p p_bg : Fin V → ℝ) (v : Fin V) : ℝ :=
  (1 - ε) * p v + ε * p_bg v

lemma excessPosBornW29_nonneg {c s b : ℝ} (hc : 0 < c) (hs : 0 ≤ s) (hb : 0 ≤ b) :
    0 ≤ excessPosBornW29 c s b := by
  unfold excessPosBornW29
  exact mul_nonneg hs (Real.log_nonneg (by nlinarith))

lemma excessPosBornW29_zero_b (c s : ℝ) :
    excessPosBornW29 c s 0 = 0 := by
  simp [excessPosBornW29]

lemma excessPosBornW29_zero_s (c b : ℝ) :
    excessPosBornW29 c 0 b = 0 := by
  simp [excessPosBornW29]

lemma excessPosBornW29_pos {c s b : ℝ} (hc : 0 < c) (hs : 0 < s) (hb : 0 < b) :
    0 < excessPosBornW29 c s b := by
  unfold excessPosBornW29
  exact mul_pos hs (Real.log_pos (by nlinarith))

lemma rawLogBornW29_unseen_neg (c : ℝ) {δ : ℝ} (hδ0 : 0 < δ) (hδ1 : δ < 1) :
    rawLogBornW29 c δ 0 = Real.log δ ∧ rawLogBornW29 c δ 0 < 0 := by
  have heq : rawLogBornW29 c δ 0 = Real.log δ := by simp [rawLogBornW29]
  exact ⟨heq, by rw [heq]; exact Real.log_neg hδ0 hδ1⟩

lemma softDirichletMixW29_ceiling {V : ℕ} {ε : ℝ} {p p_bg : Fin V → ℝ}
    (hε0 : 0 < ε) (hε1 : ε < 1) (hp : ∀ v, 0 ≤ p v) (hbg : ∀ v, 0 < p_bg v) (v : Fin V) :
    0 < ε * p_bg v ∧
    ε * p_bg v ≤ softDirichletMixW29 ε p p_bg v ∧
    -Real.log (softDirichletMixW29 ε p p_bg v) ≤ -Real.log (ε * p_bg v) := by
  have hfl_pos : 0 < ε * p_bg v := mul_pos hε0 (hbg v)
  have hge : ε * p_bg v ≤ softDirichletMixW29 ε p p_bg v := by
    unfold softDirichletMixW29
    have h1 : 0 ≤ (1 - ε) * p v := mul_nonneg (by linarith) (hp v)
    linarith
  have hlog : Real.log (ε * p_bg v) ≤ Real.log (softDirichletMixW29 ε p p_bg v) :=
    Real.log_le_log hfl_pos hge
  exact ⟨hfl_pos, hge, by linarith⟩

lemma softDirichletMixW29_sum_one {V : ℕ} (ε : ℝ) {p p_bg : Fin V → ℝ}
    (hp : ∑ v : Fin V, p v = 1) (hbg : ∑ v : Fin V, p_bg v = 1) :
    ∑ v : Fin V, softDirichletMixW29 ε p p_bg v = 1 := by
  unfold softDirichletMixW29
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, hp, hbg]
  ring

/-- **Headline Theorem 2 (Wave 29 — Zero-Tax Non-Negative Excess Born, Salience Preservation & Soft Dirichlet Floor NLL Ceiling, `.rooted`).** -/
theorem nonneg_excess_born_zero_unseen_tax_and_salience_preservation :
    -- (a) Exact non-negativity, exact unseen & closed-class vanishing vs. strict raw unseen tax
    (∀ (c δ s b : ℝ), 0 < c → 0 < δ → δ < 1 → 0 ≤ s → s ≤ 1 → 0 ≤ b →
      0 ≤ excessPosBornW29 c s b ∧
      excessPosBornW29 c s 0 = 0 ∧
      excessPosBornW29 c 0 b = 0 ∧
      rawLogBornW29 c δ 0 = Real.log δ ∧
      rawLogBornW29 c δ 0 < 0) ∧
    -- (b) Exact pairwise log-odds invariance on unseen words & closed-class hubs + strict salient boost
    (∀ (c s₁ s₂ b₁ b₂ ℓ₁ ℓ₂ : ℝ),
      (ℓ₁ + excessPosBornW29 c s₁ 0) - (ℓ₂ + excessPosBornW29 c s₂ 0) = ℓ₁ - ℓ₂ ∧
      (ℓ₁ + excessPosBornW29 c 0 b₁) - (ℓ₂ + excessPosBornW29 c 0 b₂) = ℓ₁ - ℓ₂ ∧
      (0 < c → 0 < s₁ → 0 < b₁ →
        0 < excessPosBornW29 c s₁ b₁ ∧
        ℓ₁ - ℓ₂ < (ℓ₁ + excessPosBornW29 c s₁ b₁) - (ℓ₂ + excessPosBornW29 c s₂ 0))) ∧
    -- (c) Exact Soft Dirichlet Floor universal NLL ceiling & probability conservation
    (∀ (V : ℕ) (ε : ℝ) (p p_bg : Fin V → ℝ),
      0 < ε → ε < 1 → (∀ v, 0 ≤ p v) → (∀ v, 0 < p_bg v) →
      (∀ v : Fin V,
        0 < ε * p_bg v ∧
        ε * p_bg v ≤ softDirichletMixW29 ε p p_bg v ∧
        -Real.log (softDirichletMixW29 ε p p_bg v) ≤ -Real.log (ε * p_bg v)) ∧
      (∑ v : Fin V, p v = 1 → ∑ v : Fin V, p_bg v = 1 →
        ∑ v : Fin V, softDirichletMixW29 ε p p_bg v = 1)) ∧
    -- (d) Upstream Spine loheRHS coupling: e_pos preserves closed-class hub routing (re -> 1)
    --     while unmasked negative-shifted Born flips routing (imI -> 1)
    (∀ (c δ s_riv b_riv ℓ_hub ℓ_riv r₁ r₂ : ℝ),
      0 < c → 0 < δ → δ < 1 → 0 ≤ s_riv → s_riv ≤ 1 → 0 < b_riv → 0 < r₁ → 0 < r₂ →
      ℓ_riv + excessPosBornW29 c s_riv b_riv < ℓ_hub →
      ℓ_hub + rawLogBornW29 c δ 0 < ℓ_riv + rawLogBornW29 c δ b_riv →
      let g_hub_pos := ℓ_hub + excessPosBornW29 c 0 0
      let g_riv_pos := ℓ_riv + excessPosBornW29 c s_riv b_riv
      let g_hub_raw := ℓ_hub + rawLogBornW29 c δ 0
      let g_riv_raw := ℓ_riv + rawLogBornW29 c δ b_riv
      -- Zero-tax e_pos preserves closed-class hub routing (re -> 1)
      (∀ τ : ℝ, HasDerivAt (twoOscAmpQuatW29 r₁ r₂ g_hub_pos g_riv_pos)
        (loheRHS (twoOscAmpQuatW29 r₁ r₂ g_hub_pos g_riv_pos τ)
          (-diagDriveQuatW29 ![g_hub_pos, g_riv_pos, 0, 0]
            (twoOscAmpQuatW29 r₁ r₂ g_hub_pos g_riv_pos τ))) τ) ∧
      (∀ τ : ℝ, HasDerivAt
        (fun t => twoOscMotherEnergyW29 g_hub_pos g_riv_pos
          (twoOscAmpQuatW29 r₁ r₂ g_hub_pos g_riv_pos t))
        (-(‖loheRHS (twoOscAmpQuatW29 r₁ r₂ g_hub_pos g_riv_pos τ)
          (-diagDriveQuatW29 ![g_hub_pos, g_riv_pos, 0, 0]
            (twoOscAmpQuatW29 r₁ r₂ g_hub_pos g_riv_pos τ))‖ ^ 2)) τ) ∧
      (∀ τ : ℝ, -(‖loheRHS (twoOscAmpQuatW29 r₁ r₂ g_hub_pos g_riv_pos τ)
        (-diagDriveQuatW29 ![g_hub_pos, g_riv_pos, 0, 0]
          (twoOscAmpQuatW29 r₁ r₂ g_hub_pos g_riv_pos τ))‖ ^ 2) < 0) ∧
      Tendsto (fun τ : ℝ => (twoOscAmpQuatW29 r₁ r₂ g_hub_pos g_riv_pos τ).re) atTop (nhds 1) ∧
      -- Negative-shifted unmasked Born flips closed-class hub routing (imI -> 1, re -> 0)
      (∀ τ : ℝ, -(‖loheRHS (twoOscAmpQuatW29 r₁ r₂ g_hub_raw g_riv_raw τ)
        (-diagDriveQuatW29 ![g_hub_raw, g_riv_raw, 0, 0]
          (twoOscAmpQuatW29 r₁ r₂ g_hub_raw g_riv_raw τ))‖ ^ 2) < 0) ∧
      Tendsto (fun τ : ℝ => (twoOscAmpQuatW29 r₁ r₂ g_hub_raw g_riv_raw τ).imI) atTop (nhds 1) ∧
      Tendsto (fun τ : ℝ => (twoOscAmpQuatW29 r₁ r₂ g_hub_raw g_riv_raw τ).re) atTop (nhds 0)) ∧
    -- Concrete witness (c = 1, δ = 1/4, ℓ_hub = 1, ℓ_riv = 0, b_hub = 0, b_riv = 3/4, any 0 ≤ s_riv ≤ 1)
    (∀ s_riv : ℝ, 0 ≤ s_riv → s_riv ≤ 1 →
      0 + excessPosBornW29 1 s_riv (3 / 4) < 1 + excessPosBornW29 1 0 0 ∧
      1 + rawLogBornW29 1 (1 / 4) 0 < 0 + rawLogBornW29 1 (1 / 4) (3 / 4) ∧
      Tendsto (fun τ : ℝ =>
        (twoOscAmpQuatW29 1 1 (1 + excessPosBornW29 1 0 0)
          (0 + excessPosBornW29 1 s_riv (3 / 4)) τ).re) atTop (nhds 1) ∧
      Tendsto (fun τ : ℝ =>
        (twoOscAmpQuatW29 1 1 (1 + rawLogBornW29 1 (1 / 4) 0)
          (0 + rawLogBornW29 1 (1 / 4) (3 / 4)) τ).imI) atTop (nhds 1)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro c δ s b hc hδ0 hδ1 hs _ hb
    obtain ⟨hraw_eq, hraw_neg⟩ := rawLogBornW29_unseen_neg c hδ0 hδ1
    exact ⟨excessPosBornW29_nonneg hc hs hb, excessPosBornW29_zero_b c s,
      excessPosBornW29_zero_s c b, hraw_eq, hraw_neg⟩
  · intro c s₁ s₂ b₁ b₂ ℓ₁ ℓ₂
    refine ⟨?_, ?_, ?_⟩
    · simp [excessPosBornW29_zero_b]
    · simp [excessPosBornW29_zero_s]
    · intro hc hs₁ hb₁
      have hpos := excessPosBornW29_pos hc hs₁ hb₁
      refine ⟨hpos, ?_⟩
      rw [excessPosBornW29_zero_b]
      linarith
  · intro V ε p p_bg hε0 hε1 hp hbg
    exact ⟨fun v => softDirichletMixW29_ceiling hε0 hε1 hp hbg v,
      fun hp1 hbg1 => softDirichletMixW29_sum_one ε hp1 hbg1⟩
  · intro c δ s_riv b_riv ℓ_hub ℓ_riv r₁ r₂ _ _ _ _ _ _ hr₁ hr₂ hpos_win hraw_flip
    dsimp only
    have hgt_pos : ℓ_riv + excessPosBornW29 c s_riv b_riv < ℓ_hub + excessPosBornW29 c 0 0 := by
      rw [excessPosBornW29_zero_s, add_zero]
      exact hpos_win
    have hpack_pos := twoOsc_core_w29 hr₁ hr₂
      (ℓ_hub + excessPosBornW29 c 0 0) (ℓ_riv + excessPosBornW29 c s_riv b_riv)
    have hpack_raw := twoOsc_core_w29 hr₁ hr₂
      (ℓ_hub + rawLogBornW29 c δ 0) (ℓ_riv + rawLogBornW29 c δ b_riv)
    exact ⟨hpack_pos.ode, hpack_pos.energy_deriv, hpack_pos.gt_diss hgt_pos,
      hpack_pos.gt_re_lim hgt_pos, hpack_raw.lt_diss hraw_flip,
      hpack_raw.lt_im_lim hraw_flip, hpack_raw.lt_re_lim hraw_flip⟩
  · intro s_riv _ hs1
    have hexp_gt : (7 / 4 : ℝ) < Real.exp 1 := by
      have h := Real.exp_one_gt_d9
      linarith
    have hlog74_lt : Real.log (7 / 4 : ℝ) < 1 :=
      (Real.log_lt_iff_lt_exp (by norm_num)).2 hexp_gt
    have hlog74_nn : 0 ≤ Real.log (7 / 4 : ℝ) := Real.log_nonneg (by norm_num)
    have hpos_lt : 0 + excessPosBornW29 1 s_riv (3 / 4) < 1 + excessPosBornW29 1 0 0 := by
      rw [excessPosBornW29_zero_s]
      unfold excessPosBornW29
      have h1 : (1 + 1 * (3 / 4 : ℝ)) = (7 / 4 : ℝ) := by norm_num
      rw [h1]
      nlinarith
    have hexp_lt : Real.exp 1 < (4 : ℝ) := by
      have h := Real.exp_one_lt_d9
      linarith
    have hlog4_gt : (1 : ℝ) < Real.log (4 : ℝ) :=
      (Real.lt_log_iff_exp_lt (by norm_num)).2 hexp_lt
    have hraw_lt : 1 + rawLogBornW29 1 (1 / 4) 0 < 0 + rawLogBornW29 1 (1 / 4) (3 / 4) := by
      unfold rawLogBornW29
      have h1 : (1 * (3 / 4 : ℝ) + 1 / 4) = 1 := by norm_num
      have h2 : (1 * (0 : ℝ) + 1 / 4) = ((4 : ℝ)⁻¹) := by norm_num
      rw [h1, h2, Real.log_one, Real.log_inv]
      linarith
    have hpack_pos := twoOsc_core_w29 (r₁ := 1) (r₂ := 1) zero_lt_one zero_lt_one
      (1 + excessPosBornW29 1 0 0) (0 + excessPosBornW29 1 s_riv (3 / 4))
    have hpack_raw := twoOsc_core_w29 (r₁ := 1) (r₂ := 1) zero_lt_one zero_lt_one
      (1 + rawLogBornW29 1 (1 / 4) 0) (0 + rawLogBornW29 1 (1 / 4) (3 / 4))
    exact ⟨hpos_lt, hraw_lt, hpack_pos.gt_re_lim hpos_lt, hpack_raw.lt_im_lim hraw_lt⟩

end NonnegExcessBornAndDirichletFloor

/-! ============================================================================
    SECTION 3 — TENSOR-SKETCH HADAMARD SCHUR FACTORIZATION & FIXED-MEMORY PURITY
    ============================================================================ -/

section TensorSketchHadamardSchurAndPurity

/-- Fixed-memory elementwise Hadamard / Tensor-Sketch feature map `(Φ_a ⊙ Φ_b) r = Φ_a r * Φ_b r`. -/
def hadamardFeatW29 {ι : Type*} (Φ_a Φ_b : ι → ℝ) : ι → ℝ :=
  fun r => Φ_a r * Φ_b r

/-- Lifted left factor feature on product index `Fin R₁ × Fin R₂`: `Ψ_a (r₁, r₂) = φ_a r₁`. -/
def liftLeftFeatW29 {R₁ R₂ : ℕ} (φ_a : Fin R₁ → ℝ) : Fin R₁ × Fin R₂ → ℝ :=
  fun p => φ_a p.1

/-- Lifted right factor feature on product index `Fin R₁ × Fin R₂`: `Ψ_b (r₁, r₂) = φ_b r₂`. -/
def liftRightFeatW29 {R₁ R₂ : ℕ} (φ_b : Fin R₂ → ℝ) : Fin R₁ × Fin R₂ → ℝ :=
  fun p => φ_b p.2

/-- General finite-feature Gram matrix `G_{ij} = dotProduct (Φ i) (Φ j)`. -/
def featGramMatW29 {ι : Type*} [Fintype ι] {k : ℕ} (Φ : Fin k → ι → ℝ) :
    Matrix (Fin k) (Fin k) ℝ :=
  Matrix.of fun i j => dotProduct (Φ i) (Φ j)

/-- Schur / Hadamard factorized Gram matrix `G_{ij} = ⟨φ_a i, φ_a j⟩ * ⟨φ_b i, φ_b j⟩`. -/
def schurGramMatW29 {R₁ R₂ k : ℕ} (φ_a : Fin k → Fin R₁ → ℝ) (φ_b : Fin k → Fin R₂ → ℝ) :
    Matrix (Fin k) (Fin k) ℝ :=
  Matrix.of fun i j => dotProduct (φ_a i) (φ_a j) * dotProduct (φ_b i) (φ_b j)

/-- Fixed-size `D × R` Nadaraya-Watson associative operator `M = ∑ i, w i • (v i ⊗ Φ i)`. -/
def nwAssocMatW29 {D R k : ℕ} (w : Fin k → ℝ)
    (v : Fin k → EuclideanSpace ℝ (Fin D)) (Φ : Fin k → Fin R → ℝ) :
    Matrix (Fin D) (Fin R) ℝ :=
  Matrix.of fun a r => ∑ i : Fin k, w i * (v i).ofLp a * Φ i r

/-- Fixed-size `R`-vector Nadaraya-Watson normalizer `d = ∑ i, w i • Φ i`. -/
def nwNormVecW29 {R k : ℕ} (w : Fin k → ℝ) (Φ : Fin k → Fin R → ℝ) : Fin R → ℝ :=
  fun r => ∑ i : Fin k, w i * Φ i r

/-- Fixed-memory Nadaraya-Watson associative readout `(M *ᵥ q_feat) / ⟨d, q_feat⟩`. -/
def nwReadoutW29 {D R k : ℕ} (w : Fin k → ℝ)
    (v : Fin k → EuclideanSpace ℝ (Fin D)) (Φ : Fin k → Fin R → ℝ) (q_feat : Fin R → ℝ) :
    EuclideanSpace ℝ (Fin D) :=
  (EuclideanSpace.equiv (Fin D) ℝ).symm
    ((1 / dotProduct (nwNormVecW29 w Φ) q_feat) • ((nwAssocMatW29 w v Φ).mulVec q_feat))

/-- Convex mixture readout `v_hat = ∑ i, q i • v i`. -/
def convexReadoutW29 {D k : ℕ} (q : Fin k → ℝ) (v : Fin k → EuclideanSpace ℝ (Fin D)) :
    EuclideanSpace ℝ (Fin D) :=
  ∑ i : Fin k, q i • v i

/-- Exact Schur/Hadamard factorization of lifted product-index fixed-memory inner products. -/
lemma hadamard_lifted_dotProduct_eq_schur {R₁ R₂ : ℕ}
    (φ_a φ_a' : Fin R₁ → ℝ) (φ_b φ_b' : Fin R₂ → ℝ) :
    dotProduct
        (hadamardFeatW29 (liftLeftFeatW29 (R₂ := R₂) φ_a) (liftRightFeatW29 (R₁ := R₁) φ_b))
        (hadamardFeatW29 (liftLeftFeatW29 (R₂ := R₂) φ_a') (liftRightFeatW29 (R₁ := R₁) φ_b')) =
      dotProduct φ_a φ_a' * dotProduct φ_b φ_b' := by
  unfold dotProduct hadamardFeatW29 liftLeftFeatW29 liftRightFeatW29
  rw [Fintype.sum_prod_type]
  rw [Finset.sum_mul]
  refine Finset.sum_congr rfl (fun r₁ _ => ?_)
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl (fun r₂ _ => by ring)

lemma featGramMatW29_posSemidef {ι : Type*} [Fintype ι] {k : ℕ} (Φ : Fin k → ι → ℝ) :
    (featGramMatW29 Φ).PosSemidef := by
  have hherm : (featGramMatW29 Φ).IsHermitian := by
    ext i j
    simp only [Matrix.conjTranspose_apply, star_trivial, featGramMatW29, Matrix.of_apply,
      dotProduct_comm]
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hherm fun x => ?_
  simp only [star_trivial]
  have hquad :
      dotProduct x ((featGramMatW29 Φ).mulVec x) =
        ∑ r : ι, (∑ i : Fin k, x i * Φ i r) ^ 2 := by
    simp only [dotProduct, Matrix.mulVec, featGramMatW29, Matrix.of_apply]
    have hstep :
        ∑ i : Fin k, x i * ∑ j : Fin k, (∑ r : ι, Φ i r * Φ j r) * x j =
          ∑ i : Fin k, ∑ j : Fin k, ∑ r : ι, (x i * Φ i r) * (x j * Φ j r) := by
      refine Finset.sum_congr rfl (fun i _ => ?_)
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl (fun j _ => ?_)
      rw [Finset.sum_mul, Finset.mul_sum]
      refine Finset.sum_congr rfl (fun r _ => by ring)
    rw [hstep]
    calc
      ∑ i : Fin k, ∑ j : Fin k, ∑ r : ι, (x i * Φ i r) * (x j * Φ j r)
          = ∑ i : Fin k, ∑ r : ι, ∑ j : Fin k, (x i * Φ i r) * (x j * Φ j r) :=
            Finset.sum_congr rfl (fun i _ => Finset.sum_comm)
      _ = ∑ r : ι, ∑ i : Fin k, ∑ j : Fin k, (x i * Φ i r) * (x j * Φ j r) :=
            Finset.sum_comm
      _ = ∑ r : ι, (∑ i : Fin k, x i * Φ i r) ^ 2 := by
            refine Finset.sum_congr rfl (fun r _ => ?_)
            rw [sq, Finset.sum_mul]
            refine Finset.sum_congr rfl (fun i _ => ?_)
            rw [Finset.mul_sum]
  rw [hquad]
  exact Finset.sum_nonneg (fun r _ => sq_nonneg _)

lemma schurGramMatW29_eq_featGram {R₁ R₂ k : ℕ}
    (φ_a : Fin k → Fin R₁ → ℝ) (φ_b : Fin k → Fin R₂ → ℝ) :
    schurGramMatW29 φ_a φ_b =
      featGramMatW29 (fun i =>
        hadamardFeatW29 (liftLeftFeatW29 (R₂ := R₂) (φ_a i)) (liftRightFeatW29 (R₁ := R₁) (φ_b i))) := by
  ext i j
  simp only [schurGramMatW29, featGramMatW29, Matrix.of_apply]
  exact (hadamard_lifted_dotProduct_eq_schur (φ_a i) (φ_a j) (φ_b i) (φ_b j)).symm

lemma schurGramMatW29_posSemidef {R₁ R₂ k : ℕ}
    (φ_a : Fin k → Fin R₁ → ℝ) (φ_b : Fin k → Fin R₂ → ℝ) :
    (schurGramMatW29 φ_a φ_b).PosSemidef := by
  rw [schurGramMatW29_eq_featGram]
  exact featGramMatW29_posSemidef _

/-- Exact normalizer inner product identity `⟨d, q⟩ = ∑ i, w i * ⟨Φ i, q⟩`. -/
lemma nwNormVecW29_dotProduct {R k : ℕ} (w : Fin k → ℝ) (Φ : Fin k → Fin R → ℝ)
    (q_feat : Fin R → ℝ) :
    dotProduct (nwNormVecW29 w Φ) q_feat = ∑ i : Fin k, w i * dotProduct (Φ i) q_feat := by
  unfold dotProduct nwNormVecW29
  have h1 :
      ∑ r : Fin R, (∑ i : Fin k, w i * Φ i r) * q_feat r =
        ∑ r : Fin R, ∑ i : Fin k, w i * (Φ i r * q_feat r) := by
    refine Finset.sum_congr rfl (fun r _ => ?_)
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl (fun i _ => by ring)
  rw [h1, Finset.sum_comm]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [Finset.mul_sum]

/-- Exact fixed-memory Nadaraya-Watson readout equals the kernel-normalized convex mixture
`∑ i, ((w i * ⟨Φ i, q_feat⟩) / ⟨d, q_feat⟩) • v i` (zero ring buffer!). -/
lemma nwReadoutW29_eq_convexReadout {D R k : ℕ} (w : Fin k → ℝ)
    (v : Fin k → EuclideanSpace ℝ (Fin D)) (Φ : Fin k → Fin R → ℝ) (q_feat : Fin R → ℝ) :
    let Z := dotProduct (nwNormVecW29 w Φ) q_feat
    nwReadoutW29 w v Φ q_feat =
      convexReadoutW29 (fun i => (w i * dotProduct (Φ i) q_feat) / Z) v := by
  dsimp only
  apply PiLp.ext
  intro a
  have hlhs :
      (nwReadoutW29 w v Φ q_feat).ofLp a =
        (1 / ∑ r : Fin R, nwNormVecW29 w Φ r * q_feat r) *
          ∑ r : Fin R, (∑ i : Fin k, w i * (v i).ofLp a * Φ i r) * q_feat r := by
    unfold nwReadoutW29 nwAssocMatW29 Matrix.mulVec dotProduct
    rfl
  have hrhs :
      (convexReadoutW29 (fun i => (w i * dotProduct (Φ i) q_feat) /
          dotProduct (nwNormVecW29 w Φ) q_feat) v).ofLp a =
        ∑ i : Fin k, ((w i * ∑ r : Fin R, Φ i r * q_feat r) /
          ∑ r : Fin R, nwNormVecW29 w Φ r * q_feat r) * (v i).ofLp a := by
    simp [convexReadoutW29, dotProduct, Finset.sum_apply]
  have hnum :
      ∑ r : Fin R, (∑ i : Fin k, w i * (v i).ofLp a * Φ i r) * q_feat r =
        ∑ i : Fin k, (w i * ∑ r : Fin R, Φ i r * q_feat r) * (v i).ofLp a := by
    have h1 :
        ∑ r : Fin R, (∑ i : Fin k, w i * (v i).ofLp a * Φ i r) * q_feat r =
          ∑ r : Fin R, ∑ i : Fin k, w i * (v i).ofLp a * (Φ i r * q_feat r) := by
      refine Finset.sum_congr rfl (fun r _ => ?_)
      rw [Finset.sum_mul]
      refine Finset.sum_congr rfl (fun i _ => by ring)
    rw [h1, Finset.sum_comm]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [Finset.mul_sum, Finset.sum_mul]
    refine Finset.sum_congr rfl (fun r _ => by ring)
  rw [hlhs, hrhs, hnum, Finset.mul_sum]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  ring

/-- Unit-ball contraction of convex fixed-memory readouts: `‖v_hat‖² ≤ 1`. -/
lemma convexReadoutW29_norm_sq_le_one {D k : ℕ} {q : Fin k → ℝ}
    {v : Fin k → EuclideanSpace ℝ (Fin D)}
    (hq_nn : ∀ i, 0 ≤ q i) (hq_sum : ∑ i : Fin k, q i = 1) (hv : ∀ i, ‖v i‖ = 1) :
    ‖convexReadoutW29 q v‖ ^ 2 ≤ 1 := by
  have hnorm_le : ‖convexReadoutW29 q v‖ ≤ 1 := by
    unfold convexReadoutW29
    calc
      ‖∑ i : Fin k, q i • v i‖ ≤ ∑ i : Fin k, ‖q i • v i‖ := norm_sum_le _ _
      _ = ∑ i : Fin k, q i := by
        refine Finset.sum_congr rfl (fun i _ => ?_)
        rw [norm_smul, Real.norm_of_nonneg (hq_nn i), hv i, mul_one]
      _ = 1 := hq_sum
  nlinarith [norm_nonneg (convexReadoutW29 q v)]

/-- Exact unit norm `‖v_hat‖² = 1` when all stored vectors align to a single unit target `v₀`. -/
lemma convexReadoutW29_norm_sq_aligned {D k : ℕ} {q : Fin k → ℝ}
    {v : Fin k → EuclideanSpace ℝ (Fin D)} {v₀ : EuclideanSpace ℝ (Fin D)}
    (hq_sum : ∑ i : Fin k, q i = 1) (hv₀ : ‖v₀‖ = 1) (halign : ∀ i, v i = v₀) :
    convexReadoutW29 q v = v₀ ∧ ‖convexReadoutW29 q v‖ ^ 2 = 1 := by
  have hvec : convexReadoutW29 q v = v₀ := by
    unfold convexReadoutW29
    have h1 : ∑ i : Fin k, q i • v i = ∑ i : Fin k, q i • v₀ :=
      Finset.sum_congr rfl (fun i _ => by rw [halign i])
    rw [h1, ← Finset.sum_smul, hq_sum, one_smul]
  exact ⟨hvec, by rw [hvec, hv₀]; norm_num⟩

/-- Exact Fixed-Memory Rényi-2 Purity Identity on pairwise-orthogonal unit targets:
`‖v_hat‖² = ∑ i, (q i)²`. -/
lemma convexReadoutW29_norm_sq_orth_eq_renyi2 {D k : ℕ} (q : Fin k → ℝ)
    {v : Fin k → EuclideanSpace ℝ (Fin D)}
    (hv : ∀ i, ‖v i‖ = 1) (horth : ∀ i j, i ≠ j → inner ℝ (v i) (v j) = 0) :
    ‖convexReadoutW29 q v‖ ^ 2 = ∑ i : Fin k, (q i) ^ 2 := by
  unfold convexReadoutW29
  rw [← real_inner_self_eq_norm_sq, sum_inner]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [inner_sum]
  rw [Finset.sum_eq_single i]
  · rw [inner_smul_left, inner_smul_right, real_inner_self_eq_norm_sq, hv i]
    simp only [conj_trivial]
    ring
  · intro j _ hji
    rw [inner_smul_left, inner_smul_right, horth i j hji.symm]
    simp
  · intro hi
    exact False.elim (hi (Finset.mem_univ i))

lemma convexReadoutW29_isometry {D k : ℕ}
    (Q : EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D))
    (q : Fin k → ℝ) (v : Fin k → EuclideanSpace ℝ (Fin D)) :
    ‖convexReadoutW29 q (fun i => Q (v i))‖ ^ 2 = ‖convexReadoutW29 q v‖ ^ 2 := by
  have hmap : convexReadoutW29 q (fun i => Q (v i)) = Q (convexReadoutW29 q v) := by
    unfold convexReadoutW29
    rw [map_sum]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [LinearIsometryEquiv.map_smul]
  rw [hmap, Q.norm_map]

/-- Concrete `D = 2, R = 2, k = 2` fixed-memory Nadaraya-Watson witness:
same `(M, d)` separates pure entity echo (`q_pure = ![1, 0]`, `‖v_hat‖² = 1`) from
diffuse hub collision (`q_diff = ![1, 1]`, `‖v_hat‖² = 1/2`). -/
def wWitNWW29 : Fin 2 → ℝ := ![1, 1]
def vWitNWW29 : Fin 2 → EuclideanSpace ℝ (Fin 2) := ![mkEuc2W29 1 0, mkEuc2W29 0 1]
def ΦWitNWW29 : Fin 2 → Fin 2 → ℝ := ![ ![1, 0], ![0, 1] ]
def qPureWitW29 : Fin 2 → ℝ := ![1, 0]
def qDiffWitW29 : Fin 2 → ℝ := ![1, 1]

/-- **Headline Theorem 3 (Wave 29 — Fixed-Memory Tensor-Sketch Hadamard Schur Factorization & Rényi-2 Self-Confidence Purity, `.rooted`).** -/
theorem tensor_sketch_hadamard_schur_factorization_and_fixed_memory_purity :
    -- (a) Exact fixed-memory Schur/Hadamard factorization on product features, PSD Gram closure,
    --     and exact zero-ring-buffer Nadaraya-Watson readout reduction
    (∀ (R₁ R₂ k : ℕ) (φ_a : Fin k → Fin R₁ → ℝ) (φ_b : Fin k → Fin R₂ → ℝ),
      (∀ i j : Fin k,
        dotProduct
          (hadamardFeatW29 (liftLeftFeatW29 (R₂ := R₂) (φ_a i)) (liftRightFeatW29 (R₁ := R₁) (φ_b i)))
          (hadamardFeatW29 (liftLeftFeatW29 (R₂ := R₂) (φ_a j)) (liftRightFeatW29 (R₁ := R₁) (φ_b j))) =
        dotProduct (φ_a i) (φ_a j) * dotProduct (φ_b i) (φ_b j)) ∧
      (schurGramMatW29 φ_a φ_b).PosSemidef) ∧
    (∀ (D R k : ℕ) (w : Fin k → ℝ) (v : Fin k → EuclideanSpace ℝ (Fin D))
      (Φ : Fin k → Fin R → ℝ) (q_feat : Fin R → ℝ),
      dotProduct (nwNormVecW29 w Φ) q_feat = ∑ i : Fin k, w i * dotProduct (Φ i) q_feat ∧
      nwReadoutW29 w v Φ q_feat =
        convexReadoutW29
          (fun i => (w i * dotProduct (Φ i) q_feat) / dotProduct (nwNormVecW29 w Φ) q_feat) v) ∧
    -- (b) Exact fixed-memory Rényi-2 self-confidence / norm identity:
    --     ‖v_hat‖² ≤ 1, equals 1 on aligned/pure echoes, equals exact ∑ q_i² on orthogonal targets
    --     (= 1/k on uniform diffuse hubs, = 1 on pure single-target echoes)
    (∀ (D k : ℕ) (q : Fin k → ℝ) (v : Fin k → EuclideanSpace ℝ (Fin D)),
      (∀ i, 0 ≤ q i) → (∑ i : Fin k, q i = 1) → (∀ i, ‖v i‖ = 1) →
      ‖convexReadoutW29 q v‖ ^ 2 ≤ 1 ∧
      (∀ v₀ : EuclideanSpace ℝ (Fin D), ‖v₀‖ = 1 → (∀ i, v i = v₀) →
        ‖convexReadoutW29 q v‖ ^ 2 = 1) ∧
      ((∀ i j, i ≠ j → inner ℝ (v i) (v j) = 0) →
        ‖convexReadoutW29 q v‖ ^ 2 = ∑ i : Fin k, (q i) ^ 2 ∧
        (∀ i₀ : Fin k, q i₀ = 1 → (∀ i, i ≠ i₀ → q i = 0) →
          ‖convexReadoutW29 q v‖ ^ 2 = 1) ∧
        (0 < k →
          ‖convexReadoutW29 (fun _ : Fin k => (1 / (k : ℝ))) v‖ ^ 2 = 1 / (k : ℝ)))) ∧
    -- (c) O(D)-invariant Spine loheRHS coupling: purity self-confidence separates pure entity echo
    --     (‖v_hat‖² = 1, re -> 1) from uniform k >= 2 diffuse hub collision (‖v_hat‖² = 1/k)
    (∀ (D k : ℕ) (Q : EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D))
      (v : Fin k → EuclideanSpace ℝ (Fin D)) (i₀ : Fin k) (r₁ r₂ : ℝ),
      2 ≤ k → 0 < r₁ → 0 < r₂ →
      (∀ i, ‖v i‖ = 1) → (∀ i j, i ≠ j → inner ℝ (v i) (v j) = 0) →
      let q_pure : Fin k → ℝ := fun i => if i = i₀ then 1 else 0
      let q_diff : Fin k → ℝ := fun _ => (1 / (k : ℝ))
      let g_pure := ‖convexReadoutW29 q_pure v‖ ^ 2
      let g_diff := ‖convexReadoutW29 q_diff v‖ ^ 2
      -- Exact O(D) trajectory invariance
      (∀ τ : ℝ, twoOscAmpQuatW29 r₁ r₂
          (‖convexReadoutW29 q_pure (fun i => Q (v i))‖ ^ 2)
          (‖convexReadoutW29 q_diff (fun i => Q (v i))‖ ^ 2) τ =
        twoOscAmpQuatW29 r₁ r₂ g_pure g_diff τ) ∧
      -- Pure echo strictly beats diffuse hub in loheRHS (re -> 1)
      (∀ τ : ℝ, HasDerivAt (twoOscAmpQuatW29 r₁ r₂ g_pure g_diff)
        (loheRHS (twoOscAmpQuatW29 r₁ r₂ g_pure g_diff τ)
          (-diagDriveQuatW29 ![g_pure, g_diff, 0, 0] (twoOscAmpQuatW29 r₁ r₂ g_pure g_diff τ))) τ) ∧
      (∀ τ : ℝ, HasDerivAt
        (fun t => twoOscMotherEnergyW29 g_pure g_diff (twoOscAmpQuatW29 r₁ r₂ g_pure g_diff t))
        (-(‖loheRHS (twoOscAmpQuatW29 r₁ r₂ g_pure g_diff τ)
          (-diagDriveQuatW29 ![g_pure, g_diff, 0, 0] (twoOscAmpQuatW29 r₁ r₂ g_pure g_diff τ))‖ ^ 2)) τ) ∧
      (∀ τ : ℝ, -(‖loheRHS (twoOscAmpQuatW29 r₁ r₂ g_pure g_diff τ)
        (-diagDriveQuatW29 ![g_pure, g_diff, 0, 0] (twoOscAmpQuatW29 r₁ r₂ g_pure g_diff τ))‖ ^ 2) < 0) ∧
      Tendsto (fun τ : ℝ => (twoOscAmpQuatW29 r₁ r₂ g_pure g_diff τ).re) atTop (nhds 1)) ∧
    -- Concrete D = 2 fixed-memory Nadaraya-Watson witness: pure echo (1) vs. diffuse hub (1/2)
    (let v_pure := nwReadoutW29 wWitNWW29 vWitNWW29 ΦWitNWW29 qPureWitW29
      let v_diff := nwReadoutW29 wWitNWW29 vWitNWW29 ΦWitNWW29 qDiffWitW29
      ‖v_pure‖ ^ 2 = 1 ∧
      ‖v_diff‖ ^ 2 = (1 / 2 : ℝ) ∧
      Tendsto (fun τ : ℝ => (twoOscAmpQuatW29 1 1 (‖v_pure‖ ^ 2) (‖v_diff‖ ^ 2) τ).re)
        atTop (nhds 1)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro R₁ R₂ k φ_a φ_b
    exact ⟨fun i j => hadamard_lifted_dotProduct_eq_schur (φ_a i) (φ_a j) (φ_b i) (φ_b j),
      schurGramMatW29_posSemidef φ_a φ_b⟩
  · intro D R k w v Φ q_feat
    exact ⟨nwNormVecW29_dotProduct w Φ q_feat, nwReadoutW29_eq_convexReadout w v Φ q_feat⟩
  · intro D k q v hq_nn hq_sum hv
    refine ⟨convexReadoutW29_norm_sq_le_one hq_nn hq_sum hv,
      fun v₀ hv₀ halign => (convexReadoutW29_norm_sq_aligned hq_sum hv₀ halign).2,
      fun horth => ?_⟩
    have hrenyi := convexReadoutW29_norm_sq_orth_eq_renyi2 q hv horth
    refine ⟨hrenyi, ?_, ?_⟩
    · intro i₀ hi₀ hrest
      rw [hrenyi, Finset.sum_eq_single i₀]
      · rw [hi₀]; norm_num
      · intro i _ hi; rw [hrest i hi]; norm_num
      · intro hmem; exact False.elim (hmem (Finset.mem_univ i₀))
    · intro hk
      have hk_ne : (k : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hk)
      rw [convexReadoutW29_norm_sq_orth_eq_renyi2 _ hv horth, Finset.sum_const, Finset.card_univ,
        Fintype.card_fin, nsmul_eq_mul]
      field_simp [hk_ne]
  · intro D k Q v i₀ r₁ r₂ hk2 hr₁ hr₂ hv horth
    dsimp only
    have hpure : ‖convexReadoutW29 (fun i : Fin k => if i = i₀ then (1 : ℝ) else 0) v‖ ^ 2 = 1 := by
      rw [convexReadoutW29_norm_sq_orth_eq_renyi2 _ hv horth, Finset.sum_eq_single i₀]
      · simp
      · intro i _ hi; simp [hi]
      · intro hmem; exact False.elim (hmem (Finset.mem_univ i₀))
    have hk_pos : (0 : ℝ) < (k : ℝ) := by exact_mod_cast (lt_of_lt_of_le (by norm_num : 0 < 2) hk2)
    have hdiff : ‖convexReadoutW29 (fun _ : Fin k => (1 / (k : ℝ))) v‖ ^ 2 = 1 / (k : ℝ) := by
      rw [convexReadoutW29_norm_sq_orth_eq_renyi2 _ hv horth, Finset.sum_const, Finset.card_univ,
        Fintype.card_fin, nsmul_eq_mul]
      field_simp [hk_pos.ne']
    have hgt :
        ‖convexReadoutW29 (fun _ : Fin k => (1 / (k : ℝ))) v‖ ^ 2 <
          ‖convexReadoutW29 (fun i : Fin k => if i = i₀ then (1 : ℝ) else 0) v‖ ^ 2 := by
      rw [hpure, hdiff, div_lt_one hk_pos]
      exact_mod_cast (lt_of_lt_of_le (by norm_num : 1 < 2) hk2)
    have hpack := twoOsc_core_w29 hr₁ hr₂
      (‖convexReadoutW29 (fun i : Fin k => if i = i₀ then (1 : ℝ) else 0) v‖ ^ 2)
      (‖convexReadoutW29 (fun _ : Fin k => (1 / (k : ℝ))) v‖ ^ 2)
    refine ⟨fun τ => ?_, hpack.ode, hpack.energy_deriv, hpack.gt_diss hgt, hpack.gt_re_lim hgt⟩
    rw [convexReadoutW29_isometry Q, convexReadoutW29_isometry Q]
  · dsimp only
    have hv_pure : nwReadoutW29 wWitNWW29 vWitNWW29 ΦWitNWW29 qPureWitW29 = mkEuc2W29 1 0 := by
      apply PiLp.ext
      intro a
      unfold nwReadoutW29 nwAssocMatW29 nwNormVecW29
      fin_cases a <;>
        simp [dotProduct, Fin.sum_univ_two, wWitNWW29, vWitNWW29, ΦWitNWW29,
          qPureWitW29, mkEuc2W29]
    have hv_diff : nwReadoutW29 wWitNWW29 vWitNWW29 ΦWitNWW29 qDiffWitW29 = mkEuc2W29 (1 / 2) (1 / 2) := by
      apply PiLp.ext
      intro a
      unfold nwReadoutW29 nwAssocMatW29 nwNormVecW29
      fin_cases a <;>
        (simp [dotProduct, Fin.sum_univ_two, wWitNWW29, vWitNWW29, ΦWitNWW29,
          qDiffWitW29, mkEuc2W29]; norm_num)
    have hn_pure : ‖nwReadoutW29 wWitNWW29 vWitNWW29 ΦWitNWW29 qPureWitW29‖ ^ 2 = 1 := by
      rw [hv_pure, norm_sq_mkEuc2W29]; norm_num
    have hn_diff : ‖nwReadoutW29 wWitNWW29 vWitNWW29 ΦWitNWW29 qDiffWitW29‖ ^ 2 = (1 / 2 : ℝ) := by
      rw [hv_diff, norm_sq_mkEuc2W29]; norm_num
    have hpack := twoOsc_core_w29 (r₁ := 1) (r₂ := 1) zero_lt_one zero_lt_one
      (‖nwReadoutW29 wWitNWW29 vWitNWW29 ΦWitNWW29 qPureWitW29‖ ^ 2)
      (‖nwReadoutW29 wWitNWW29 vWitNWW29 ΦWitNWW29 qDiffWitW29‖ ^ 2)
    exact ⟨hn_pure, hn_diff, hpack.gt_re_lim (by rw [hn_pure, hn_diff]; norm_num)⟩

end TensorSketchHadamardSchurAndPurity

/-! ============================================================================
    SECTION 4 — SPLIT-UV/IR 2-STEP HOLONOMY CUSP & FULL-RANK HUB-ROUTING LIFT
    ============================================================================ -/

section SplitUVIRHolonomyAndHubRoutingLift

/-- Exact `e`-flat log-ratio 2-step holonomy UV/IR cusp residual:
`Δ₂ v = log ((c v + α * p_ir v) / ((∑ c + α) * p_ir v))`. -/
def uvIrCuspResidualW29 {V : ℕ} (p_ir c : Fin V → ℝ) (α : ℝ) (v : Fin V) : ℝ :=
  Real.log ((c v + α * p_ir v) / (((∑ u : Fin V, c u) + α) * p_ir v))

/-- Exact Dirichlet-Bayes 2-step posterior `(c v + α * p_ir v) / (∑ c + α)`. -/
def uvIrBayesPostW29 {V : ℕ} (p_ir c : Fin V → ℝ) (α : ℝ) (v : Fin V) : ℝ :=
  (c v + α * p_ir v) / ((∑ u : Fin V, c u) + α)

/-- Exact Bayes posterior recovery for Split-UV/IR `e`-flat log-ratio cusp residual. -/
lemma uvIr_bayes_recovery {V : ℕ} {p_ir c : Fin V → ℝ} {α : ℝ}
    (hp : ∀ v, 0 < p_ir v) (hc : ∀ v, 0 ≤ c v) (hα : 0 < α) (v : Fin V) :
    p_ir v * Real.exp (uvIrCuspResidualW29 p_ir c α v) = uvIrBayesPostW29 p_ir c α v := by
  unfold uvIrCuspResidualW29 uvIrBayesPostW29
  have hr_nn : 0 ≤ ∑ u : Fin V, c u := Finset.sum_nonneg (fun u _ => hc u)
  have hnum_pos : 0 < c v + α * p_ir v := by nlinarith [hc v, mul_pos hα (hp v)]
  have hden_pos : 0 < ((∑ u : Fin V, c u) + α) * p_ir v := mul_pos (by linarith) (hp v)
  rw [Real.exp_log (div_pos hnum_pos hden_pos)]
  have hpv_ne : p_ir v ≠ 0 := (hp v).ne'
  have hra_ne : (∑ u : Fin V, c u) + α ≠ 0 := by linarith
  field_simp [hpv_ne, hra_ne]

/-- Exact zero partition-function drift: `∑ v, p_ir v * exp (Δ₂ v) = 1`. -/
lemma uvIr_zero_partition_drift {V : ℕ} {p_ir c : Fin V → ℝ} {α : ℝ}
    (hp : ∀ v, 0 < p_ir v) (hpsum : ∑ v : Fin V, p_ir v = 1)
    (hc : ∀ v, 0 ≤ c v) (hα : 0 < α) :
    ∑ v : Fin V, p_ir v * Real.exp (uvIrCuspResidualW29 p_ir c α v) = 1 := by
  have h1 :
      ∑ v : Fin V, p_ir v * Real.exp (uvIrCuspResidualW29 p_ir c α v) =
        ∑ v : Fin V, uvIrBayesPostW29 p_ir c α v :=
    Finset.sum_congr rfl (fun v _ => uvIr_bayes_recovery hp hc hα v)
  rw [h1]
  unfold uvIrBayesPostW29
  rw [← Finset.sum_div, Finset.sum_add_distrib, ← Finset.mul_sum, hpsum, mul_one]
  have hr_nn : 0 ≤ ∑ u : Fin V, c u := Finset.sum_nonneg (fun u _ => hc u)
  exact div_self (by linarith)

/-- Exact IR-consistency vanishing when `r = 0` (novel context) OR `c v = r * p_ir v`. -/
lemma uvIr_vanish_of_novel_or_consistent {V : ℕ} {p_ir c : Fin V → ℝ} {α : ℝ}
    (hp : ∀ v, 0 < p_ir v) (hc : ∀ v, 0 ≤ c v) (hα : 0 < α) (v : Fin V)
    (hcond : (∑ u : Fin V, c u) = 0 ∨ c v = (∑ u : Fin V, c u) * p_ir v) :
    uvIrCuspResidualW29 p_ir c α v = 0 := by
  unfold uvIrCuspResidualW29
  have hcv_eq : c v = (∑ u : Fin V, c u) * p_ir v := by
    rcases hcond with hr0 | hcons
    · have hzero : ∀ u ∈ (Finset.univ : Finset (Fin V)), c u = 0 :=
        (Finset.sum_eq_zero_iff_of_nonneg (fun u _ => hc u)).1 hr0
      rw [hzero v (Finset.mem_univ v), hr0, zero_mul]
    · exact hcons
  have hr_nn : 0 ≤ ∑ u : Fin V, c u := Finset.sum_nonneg (fun u _ => hc u)
  have hden_pos : 0 < ((∑ u : Fin V, c u) + α) * p_ir v := mul_pos (by linarith) (hp v)
  have hratio :
      (c v + α * p_ir v) / (((∑ u : Fin V, c u) + α) * p_ir v) = 1 := by
    rw [hcv_eq, ← add_mul]
    exact div_self hden_pos.ne'
  rw [hratio, Real.log_one]

/-- Strict positive UV cusp lift (`r * p_ir v < c v → 0 < Δ₂ v`) and strict Gibbs-ringing
suppression (`c v < r * p_ir v → Δ₂ v < 0`). -/
lemma uvIr_sign_lift_and_ringing_cure {V : ℕ} {p_ir c : Fin V → ℝ} {α : ℝ}
    (hp : ∀ v, 0 < p_ir v) (hc : ∀ v, 0 ≤ c v) (hα : 0 < α) (v : Fin V) :
    ((∑ u : Fin V, c u) * p_ir v < c v → 0 < uvIrCuspResidualW29 p_ir c α v) ∧
    (c v < (∑ u : Fin V, c u) * p_ir v → uvIrCuspResidualW29 p_ir c α v < 0) := by
  have hr_nn : 0 ≤ ∑ u : Fin V, c u := Finset.sum_nonneg (fun u _ => hc u)
  have hnum_pos : 0 < c v + α * p_ir v := by nlinarith [hc v, mul_pos hα (hp v)]
  have hden_pos : 0 < ((∑ u : Fin V, c u) + α) * p_ir v := mul_pos (by linarith) (hp v)
  refine ⟨fun hgt => ?_, fun hlt => ?_⟩
  · unfold uvIrCuspResidualW29
    apply Real.log_pos
    rw [one_lt_div hden_pos]
    linarith
  · unfold uvIrCuspResidualW29
    apply Real.log_neg (div_pos hnum_pos hden_pos)
    rw [div_lt_one hden_pos]
    linarith

/-- Rank-`r` bottleneck linear-independence & dimension obstruction for `r < H`:
no linear operator factoring through `Fin r → ℝ` can produce `H` linearly independent hub
responses, its image has `finrank ≤ r < H`, and it cannot match any `H` linearly independent
target vectors. -/
lemma rank_bottleneck_hub_obstruction {H r V : ℕ} (hrH : r < H)
    (L₁ : (Fin H → ℝ) →ₗ[ℝ] (Fin r → ℝ)) (L₂ : (Fin r → ℝ) →ₗ[ℝ] (Fin V → ℝ)) :
    (∃ c : Fin H → ℝ, c ≠ 0 ∧ (L₂.comp L₁) c = 0) ∧
    ¬ LinearIndependent ℝ (fun h : Fin H => (L₂.comp L₁) (Pi.single h 1)) ∧
    Module.finrank ℝ (LinearMap.range (L₂.comp L₁)) ≤ r ∧
    (∀ y : Fin H → (Fin V → ℝ), LinearIndependent ℝ y →
      ¬ (∀ h : Fin H, (L₂.comp L₁) (Pi.single h 1) = y h)) := by
  have hfin : Module.finrank ℝ (Fin r → ℝ) < Module.finrank ℝ (Fin H → ℝ) := by
    simp [hrH]
  have hnot_inj : ¬ Function.Injective L₁ := fun hinj =>
    not_le_of_gt hfin (LinearMap.finrank_le_finrank_of_injective hinj)
  have hker : ∃ c : Fin H → ℝ, c ≠ 0 ∧ L₁ c = 0 := by
    by_contra h
    push Not at h
    apply hnot_inj
    rw [← LinearMap.ker_eq_bot, Submodule.eq_bot_iff]
    intro c hc
    by_contra hc0
    exact h c hc0 hc
  rcases hker with ⟨c, hc0, hL1c⟩
  have hcompc : (L₂.comp L₁) c = 0 := by
    simp [LinearMap.comp_apply, hL1c]
  have hsum_single : ∑ h : Fin H, c h • (L₂.comp L₁) (Pi.single h (1 : ℝ)) = 0 := by
    have hc_eq : ∑ h : Fin H, c h • Pi.single h (1 : ℝ) = c := by
      ext i
      simp [Finset.sum_apply, Pi.single_apply]
    calc
      ∑ h : Fin H, c h • (L₂.comp L₁) (Pi.single h (1 : ℝ))
          = (L₂.comp L₁) (∑ h : Fin H, c h • Pi.single h (1 : ℝ)) := by
            rw [map_sum]
            refine Finset.sum_congr rfl (fun h _ => ?_)
            rw [map_smul]
      _ = (L₂.comp L₁) c := by rw [hc_eq]
      _ = 0 := hcompc
  have hnot_li : ¬ LinearIndependent ℝ (fun h : Fin H => (L₂.comp L₁) (Pi.single h 1)) := by
    intro hli
    have hc_zero := (Fintype.linearIndependent_iff.1 hli) c hsum_single
    exact hc0 (funext hc_zero)
  have hrank : Module.finrank ℝ (LinearMap.range (L₂.comp L₁)) ≤ r := by
    calc
      Module.finrank ℝ (LinearMap.range (L₂.comp L₁))
          = Module.finrank ℝ (Submodule.map L₂ (LinearMap.range L₁)) := by
            rw [LinearMap.range_comp]
      _ ≤ Module.finrank ℝ (LinearMap.range L₁) := Submodule.finrank_map_le L₂ _
      _ ≤ Module.finrank ℝ (Fin r → ℝ) := Submodule.finrank_le (LinearMap.range L₁)
      _ = r := Module.finrank_fin_fun ℝ
  have hno_match : ∀ y : Fin H → (Fin V → ℝ), LinearIndependent ℝ y →
      ¬ (∀ h : Fin H, (L₂.comp L₁) (Pi.single h 1) = y h) := by
    intro y hy heq
    apply hnot_li
    have hfun : (fun h : Fin H => (L₂.comp L₁) (Pi.single h 1)) = y := funext heq
    rw [hfun]
    exact hy
  exact ⟨⟨c, hc0, hcompc⟩, hnot_li, hrank, hno_match⟩

/-- Full-rank `ℝ^H` hub projection + complementary content-class lift operator on
`(Fin H → ℝ) × (Fin C → ℝ)`. -/
def fullRankHubCompLiftOpW29 {H C : ℕ} (γ_hub γ_comp : ℝ) :
    ((Fin H → ℝ) × (Fin C → ℝ)) →ₗ[ℝ] ((Fin H → ℝ) × (Fin C → ℝ)) :=
  (γ_hub • LinearMap.id).prodMap (γ_comp • LinearMap.id)

/-- Additive full-rank hub-lift score matrix `B + γ_hub • I_H` on `Fin H`. -/
def hubLiftMatW29 {H : ℕ} (B : Matrix (Fin H) (Fin H) ℝ) (γ_hub : ℝ) :
    Matrix (Fin H) (Fin H) ℝ :=
  B + γ_hub • (1 : Matrix (Fin H) (Fin H) ℝ)

lemma fullRankHubCompLiftOpW29_hub_basis_li {H C : ℕ} {γ_hub γ_comp : ℝ} (hγ : γ_hub ≠ 0) :
    LinearIndependent ℝ
      (fun h : Fin H => fullRankHubCompLiftOpW29 (C := C) γ_hub γ_comp (Pi.single h 1, 0)) := by
  rw [Fintype.linearIndependent_iff]
  intro c hc i
  have hfst := congr_arg Prod.fst hc
  have hi := congr_fun hfst i
  simp only [Prod.fst_sum, Prod.smul_fst, fullRankHubCompLiftOpW29, LinearMap.prodMap_apply,
    LinearMap.smul_apply, LinearMap.id_apply, Finset.sum_apply, Pi.smul_apply, smul_eq_mul,
    Pi.single_apply, Prod.fst_zero, Pi.zero_apply] at hi
  have hcollapse : ∑ x : Fin H, c x * (γ_hub * if i = x then (1 : ℝ) else 0) = c i * γ_hub := by
    rw [Finset.sum_eq_single i]
    · simp
    · intro x _ hxi
      have hne : i ≠ x := hxi.symm
      simp [hne]
    · intro hmem; exact False.elim (hmem (Finset.mem_univ i))
  rw [hcollapse] at hi
  exact (mul_eq_zero.mp hi).resolve_right hγ

lemma fullRankHubCompLiftOpW29_comp_basis_li {H C : ℕ} {γ_hub γ_comp : ℝ} (hγ : γ_comp ≠ 0) :
    LinearIndependent ℝ
      (fun c_idx : Fin C => fullRankHubCompLiftOpW29 (H := H) γ_hub γ_comp (0, Pi.single c_idx 1)) := by
  rw [Fintype.linearIndependent_iff]
  intro c hc i
  have hsnd := congr_arg Prod.snd hc
  have hi := congr_fun hsnd i
  simp only [Prod.snd_sum, Prod.smul_snd, fullRankHubCompLiftOpW29, LinearMap.prodMap_apply,
    LinearMap.smul_apply, LinearMap.id_apply, Finset.sum_apply, Pi.smul_apply, smul_eq_mul,
    Pi.single_apply, Prod.snd_zero, Pi.zero_apply] at hi
  have hcollapse : ∑ x : Fin C, c x * (γ_comp * if i = x then (1 : ℝ) else 0) = c i * γ_comp := by
    rw [Finset.sum_eq_single i]
    · simp
    · intro x _ hxi
      have hne : i ≠ x := hxi.symm
      simp [hne]
    · intro hmem; exact False.elim (hmem (Finset.mem_univ i))
  rw [hcollapse] at hi
  exact (mul_eq_zero.mp hi).resolve_right hγ

lemma fullRankHubCompLiftOpW29_finrank {H C : ℕ} {γ_hub γ_comp : ℝ}
    (hγh : γ_hub ≠ 0) (hγc : γ_comp ≠ 0) :
    Module.finrank ℝ (LinearMap.range (fullRankHubCompLiftOpW29 (H := H) (C := C) γ_hub γ_comp)) =
      H + C := by
  have hsurj : Function.Surjective (fullRankHubCompLiftOpW29 (H := H) (C := C) γ_hub γ_comp) := by
    intro ⟨xh, xc⟩
    refine ⟨(γ_hub⁻¹ • xh, γ_comp⁻¹ • xc), ?_⟩
    simp [fullRankHubCompLiftOpW29, smul_smul, hγh, hγc]
  rw [LinearMap.range_eq_top.2 hsurj, finrank_top, Module.finrank_prod,
    Module.finrank_fin_fun, Module.finrank_fin_fun]

/-- Concrete Split-UV/IR `V = 3` witness: `p_ir = ![1/4, 1/2, 1/4]`, `c = ![3, 1, 0]`, `α = 1`. -/
def pIrWitW29 : Fin 3 → ℝ := ![1 / 4, 1 / 2, 1 / 4]
def cUvWitW29 : Fin 3 → ℝ := ![3, 1, 0]

/-- Concrete `H = 3, r = 1` rank-1 bottleneck matrices `U₁, W₁ : Matrix (Fin 3) (Fin 1) ℝ`
(all-ones, rank 1) and complementary content space `C = 2`. -/
def uRank1WitW29 : Matrix (Fin 3) (Fin 1) ℝ := Matrix.of fun _ _ => (1 : ℝ)
def wRank1WitW29 : Matrix (Fin 3) (Fin 1) ℝ := Matrix.of fun _ _ => (1 : ℝ)

/-- **Headline Theorem 4 (Wave 29 — Split-UV/IR 2-Step Holonomy Cusp Residual & Full-Rank Hub-Routing Lift, `.rooted`).** -/
theorem two_step_holonomy_split_uv_ir_and_full_rank_hub_routing_lift :
    -- (a) Exact Split-UV/IR Zero-Drift Bayes Restoration, IR-consistency vanishing,
    --     strict UV cusp lift & strict Gibbs-ringing suppression
    (∀ (V : ℕ) (p_ir c : Fin V → ℝ) (α : ℝ),
      (∀ v, 0 < p_ir v) → (∑ v : Fin V, p_ir v = 1) → (∀ v, 0 ≤ c v) → 0 < α →
      ∑ v : Fin V, p_ir v * Real.exp (uvIrCuspResidualW29 p_ir c α v) = 1 ∧
      (∀ v : Fin V,
        p_ir v * Real.exp (uvIrCuspResidualW29 p_ir c α v) = uvIrBayesPostW29 p_ir c α v) ∧
      (∀ v : Fin V,
        ((∑ u : Fin V, c u) = 0 ∨ c v = (∑ u : Fin V, c u) * p_ir v) →
        uvIrCuspResidualW29 p_ir c α v = 0) ∧
      (∀ v : Fin V,
        (∑ u : Fin V, c u) * p_ir v < c v → 0 < uvIrCuspResidualW29 p_ir c α v) ∧
      (∀ v : Fin V,
        c v < (∑ u : Fin V, c u) * p_ir v → uvIrCuspResidualW29 p_ir c α v < 0)) ∧
    -- (b1) Complementary pivot covering (exact disjoint partition & pivot mass conservation)
    (∀ (P : ℕ) (S : Finset (Fin P)) (w : Fin P → ℝ),
      Disjoint S Sᶜ ∧
      S ∪ Sᶜ = Finset.univ ∧
      ∑ p : Fin P, w p = (∑ p ∈ S, w p) + (∑ p ∈ Sᶜ, w p)) ∧
    -- (b2) Rank-r bottleneck linear-independence & finrank obstruction for any H > r
    (∀ (H r V : ℕ), r < H →
      ∀ (L₁ : (Fin H → ℝ) →ₗ[ℝ] (Fin r → ℝ)) (L₂ : (Fin r → ℝ) →ₗ[ℝ] (Fin V → ℝ)),
      (∃ c : Fin H → ℝ, c ≠ 0 ∧ (L₂.comp L₁) c = 0) ∧
      ¬ LinearIndependent ℝ (fun h : Fin H => (L₂.comp L₁) (Pi.single h 1)) ∧
      Module.finrank ℝ (LinearMap.range (L₂.comp L₁)) ≤ r ∧
      (∀ y : Fin H → (Fin V → ℝ), LinearIndependent ℝ y →
        ¬ (∀ h : Fin H, (L₂.comp L₁) (Pi.single h 1) = y h))) ∧
    -- (b3) Full-rank ℝ^H hub projection + complementary content-class operator spans H + C,
    --      keeps all H hub & C content responses linearly independent, and separates every target
    --      cleanly in Spine loheRHS (re -> 1)
    (∀ (H C : ℕ) (γ_hub γ_comp r₁ r₂ : ℝ),
      0 < γ_hub → 0 < γ_comp → 0 < r₁ → 0 < r₂ →
      LinearIndependent ℝ
        (fun h : Fin H => fullRankHubCompLiftOpW29 (C := C) γ_hub γ_comp (Pi.single h 1, 0)) ∧
      LinearIndependent ℝ
        (fun c_idx : Fin C => fullRankHubCompLiftOpW29 (H := H) γ_hub γ_comp (0, Pi.single c_idx 1)) ∧
      Module.finrank ℝ (LinearMap.range (fullRankHubCompLiftOpW29 (H := H) (C := C) γ_hub γ_comp)) =
        H + C ∧
      (∀ (h_tgt h_riv : Fin H), h_riv ≠ h_tgt →
        let g_t := (fullRankHubCompLiftOpW29 (C := C) γ_hub γ_comp (Pi.single h_tgt 1, 0)).1 h_tgt
        let g_r := (fullRankHubCompLiftOpW29 (C := C) γ_hub γ_comp (Pi.single h_tgt 1, 0)).1 h_riv
        (∀ τ : ℝ, HasDerivAt (twoOscAmpQuatW29 r₁ r₂ g_t g_r)
          (loheRHS (twoOscAmpQuatW29 r₁ r₂ g_t g_r τ)
            (-diagDriveQuatW29 ![g_t, g_r, 0, 0] (twoOscAmpQuatW29 r₁ r₂ g_t g_r τ))) τ) ∧
        (∀ τ : ℝ, HasDerivAt
          (fun t => twoOscMotherEnergyW29 g_t g_r (twoOscAmpQuatW29 r₁ r₂ g_t g_r t))
          (-(‖loheRHS (twoOscAmpQuatW29 r₁ r₂ g_t g_r τ)
            (-diagDriveQuatW29 ![g_t, g_r, 0, 0] (twoOscAmpQuatW29 r₁ r₂ g_t g_r τ))‖ ^ 2)) τ) ∧
        (∀ τ : ℝ, -(‖loheRHS (twoOscAmpQuatW29 r₁ r₂ g_t g_r τ)
          (-diagDriveQuatW29 ![g_t, g_r, 0, 0] (twoOscAmpQuatW29 r₁ r₂ g_t g_r τ))‖ ^ 2) < 0) ∧
        Tendsto (fun τ : ℝ => (twoOscAmpQuatW29 r₁ r₂ g_t g_r τ).re) atTop (nhds 1)) ∧
      (∀ (c_tgt c_riv : Fin C), c_riv ≠ c_tgt →
        let g_t := (fullRankHubCompLiftOpW29 (H := H) γ_hub γ_comp (0, Pi.single c_tgt 1)).2 c_tgt
        let g_r := (fullRankHubCompLiftOpW29 (H := H) γ_hub γ_comp (0, Pi.single c_tgt 1)).2 c_riv
        Tendsto (fun τ : ℝ => (twoOscAmpQuatW29 r₁ r₂ g_t g_r τ).re) atTop (nhds 1))) ∧
    -- Concrete H = 3, r = 1 rank-bottleneck vs. full-rank lift witness AND V = 3 Split-UV/IR witness
    (let B₁ := uRank1WitW29 * wRank1WitW29ᵀ
      let B_lift := hubLiftMatW29 B₁ 1
      -- Rank-1 bottleneck collapses all H = 3 hubs (finrank <= 1 < 3, exact loheRHS tie freeze)
      Module.finrank ℝ (LinearMap.range ((Matrix.mulVecLin wRank1WitW29).comp (Matrix.mulVecLin uRank1WitW29ᵀ))) ≤ 1 ∧
      (∀ h_tgt h_riv : Fin 3, ∀ τ : ℝ,
        loheRHS (twoOscAmpQuatW29 1 1 (B₁ h_tgt h_tgt) (B₁ h_tgt h_riv) τ)
          (-diagDriveQuatW29 ![B₁ h_tgt h_tgt, B₁ h_tgt h_riv, 0, 0]
            (twoOscAmpQuatW29 1 1 (B₁ h_tgt h_tgt) (B₁ h_tgt h_riv) τ)) = 0) ∧
      -- Adding full-rank ℝ^3 hub lift separates EVERY hub pair (re -> 1)
      (∀ h_tgt h_riv : Fin 3, h_riv ≠ h_tgt →
        Tendsto (fun τ : ℝ =>
          (twoOscAmpQuatW29 1 1 (B_lift h_tgt h_tgt) (B_lift h_tgt h_riv) τ).re) atTop (nhds 1)) ∧
      -- Concrete V = 3 Split-UV/IR witness: zero drift, strict cusp lift (> 0), ringing cure (< 0), loheRHS re -> 1
      ∑ v : Fin 3, pIrWitW29 v * Real.exp (uvIrCuspResidualW29 pIrWitW29 cUvWitW29 1 v) = 1 ∧
      0 < uvIrCuspResidualW29 pIrWitW29 cUvWitW29 1 0 ∧
      uvIrCuspResidualW29 pIrWitW29 cUvWitW29 1 1 < 0 ∧
      Tendsto (fun τ : ℝ =>
        (twoOscAmpQuatW29 1 1
          (uvIrCuspResidualW29 pIrWitW29 cUvWitW29 1 0)
          (uvIrCuspResidualW29 pIrWitW29 cUvWitW29 1 1) τ).re) atTop (nhds 1)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro V p_ir c α hp hpsum hc hα
    exact ⟨uvIr_zero_partition_drift hp hpsum hc hα,
      uvIr_bayes_recovery hp hc hα,
      uvIr_vanish_of_novel_or_consistent hp hc hα,
      fun v hgt => (uvIr_sign_lift_and_ringing_cure hp hc hα v).1 hgt,
      fun v hlt => (uvIr_sign_lift_and_ringing_cure hp hc hα v).2 hlt⟩
  · intro P S w
    refine ⟨disjoint_compl_right, Finset.union_compl S, ?_⟩
    rw [← Finset.sum_union disjoint_compl_right, Finset.union_compl]
  · intro H r V hrH L₁ L₂
    exact rank_bottleneck_hub_obstruction hrH L₁ L₂
  · intro H C γ_hub γ_comp r₁ r₂ hγh hγc hr₁ hr₂
    refine ⟨fullRankHubCompLiftOpW29_hub_basis_li hγh.ne',
      fullRankHubCompLiftOpW29_comp_basis_li hγc.ne',
      fullRankHubCompLiftOpW29_finrank hγh.ne' hγc.ne', ?_, ?_⟩
    · intro h_tgt h_riv hne
      dsimp only
      have hgt :
          (fullRankHubCompLiftOpW29 (C := C) γ_hub γ_comp (Pi.single h_tgt 1, 0)).1 h_riv <
          (fullRankHubCompLiftOpW29 (C := C) γ_hub γ_comp (Pi.single h_tgt 1, 0)).1 h_tgt := by
        simp [fullRankHubCompLiftOpW29, hne, hγh]
      have hpack := twoOsc_core_w29 hr₁ hr₂
        ((fullRankHubCompLiftOpW29 (C := C) γ_hub γ_comp (Pi.single h_tgt 1, 0)).1 h_tgt)
        ((fullRankHubCompLiftOpW29 (C := C) γ_hub γ_comp (Pi.single h_tgt 1, 0)).1 h_riv)
      exact ⟨hpack.ode, hpack.energy_deriv, hpack.gt_diss hgt, hpack.gt_re_lim hgt⟩
    · intro c_tgt c_riv hne
      dsimp only
      have hgt :
          (fullRankHubCompLiftOpW29 (H := H) γ_hub γ_comp (0, Pi.single c_tgt 1)).2 c_riv <
          (fullRankHubCompLiftOpW29 (H := H) γ_hub γ_comp (0, Pi.single c_tgt 1)).2 c_tgt := by
        simp [fullRankHubCompLiftOpW29, hne, hγc]
      have hpack := twoOsc_core_w29 hr₁ hr₂
        ((fullRankHubCompLiftOpW29 (H := H) γ_hub γ_comp (0, Pi.single c_tgt 1)).2 c_tgt)
        ((fullRankHubCompLiftOpW29 (H := H) γ_hub γ_comp (0, Pi.single c_tgt 1)).2 c_riv)
      exact hpack.gt_re_lim hgt
  · dsimp only
    have hrank1 := (rank_bottleneck_hub_obstruction (H := 3) (r := 1) (V := 3) (by norm_num)
      (Matrix.mulVecLin uRank1WitW29ᵀ) (Matrix.mulVecLin wRank1WitW29)).2.2.1
    have hB1_eq : ∀ i j : Fin 3, (uRank1WitW29 * wRank1WitW29ᵀ) i j = 1 := by
      intro i j
      simp [Matrix.mul_apply, uRank1WitW29, wRank1WitW29]
    have hfreeze :
        ∀ h_tgt h_riv : Fin 3, ∀ τ : ℝ,
          loheRHS
              (twoOscAmpQuatW29 1 1 ((uRank1WitW29 * wRank1WitW29ᵀ) h_tgt h_tgt)
                ((uRank1WitW29 * wRank1WitW29ᵀ) h_tgt h_riv) τ)
              (-diagDriveQuatW29
                ![(uRank1WitW29 * wRank1WitW29ᵀ) h_tgt h_tgt,
                  (uRank1WitW29 * wRank1WitW29ᵀ) h_tgt h_riv, 0, 0]
                (twoOscAmpQuatW29 1 1 ((uRank1WitW29 * wRank1WitW29ᵀ) h_tgt h_tgt)
                  ((uRank1WitW29 * wRank1WitW29ᵀ) h_tgt h_riv) τ)) = 0 := by
      intro h_tgt h_riv τ
      rw [hB1_eq h_tgt h_tgt, hB1_eq h_tgt h_riv]
      exact (FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.twoOsc_tie_freeze
        (r₁ := 1) (r₂ := 1) zero_lt_one zero_lt_one (1 : ℝ)).2.1 τ
    have hlift_win :
        ∀ h_tgt h_riv : Fin 3, h_riv ≠ h_tgt →
          Tendsto (fun τ : ℝ =>
            (twoOscAmpQuatW29 1 1
              (hubLiftMatW29 (uRank1WitW29 * wRank1WitW29ᵀ) 1 h_tgt h_tgt)
              (hubLiftMatW29 (uRank1WitW29 * wRank1WitW29ᵀ) 1 h_tgt h_riv) τ).re)
            atTop (nhds 1) := by
      intro h_tgt h_riv hne
      have hd : hubLiftMatW29 (uRank1WitW29 * wRank1WitW29ᵀ) 1 h_tgt h_tgt = 2 := by
        simp [hubLiftMatW29, hB1_eq]
        norm_num
      have ho : hubLiftMatW29 (uRank1WitW29 * wRank1WitW29ᵀ) 1 h_tgt h_riv = 1 := by
        simp [hubLiftMatW29, hB1_eq, hne.symm]
      have hgt :
          hubLiftMatW29 (uRank1WitW29 * wRank1WitW29ᵀ) 1 h_tgt h_riv <
            hubLiftMatW29 (uRank1WitW29 * wRank1WitW29ᵀ) 1 h_tgt h_tgt := by
        rw [hd, ho]; norm_num
      exact (twoOsc_core_w29 (r₁ := 1) (r₂ := 1) zero_lt_one zero_lt_one _ _).gt_re_lim hgt
    have hp_pos : ∀ v : Fin 3, 0 < pIrWitW29 v := by
      intro v; fin_cases v <;> norm_num [pIrWitW29]
    have hp_sum : ∑ v : Fin 3, pIrWitW29 v = 1 := by
      rw [Fin.sum_univ_three]; simp [pIrWitW29]; norm_num
    have hc_nn : ∀ v : Fin 3, 0 ≤ cUvWitW29 v := by
      intro v; fin_cases v <;> norm_num [cUvWitW29]
    have hr_val : ∑ u : Fin 3, cUvWitW29 u = 4 := by
      rw [Fin.sum_univ_three]; simp [cUvWitW29]; norm_num
    have hdrift := uvIr_zero_partition_drift hp_pos hp_sum hc_nn zero_lt_one
    have hcusp0 : 0 < uvIrCuspResidualW29 pIrWitW29 cUvWitW29 1 0 :=
      (uvIr_sign_lift_and_ringing_cure hp_pos hc_nn zero_lt_one 0).1
        (by rw [hr_val]; norm_num [pIrWitW29, cUvWitW29])
    have hring1 : uvIrCuspResidualW29 pIrWitW29 cUvWitW29 1 1 < 0 :=
      (uvIr_sign_lift_and_ringing_cure hp_pos hc_nn zero_lt_one 1).2
        (by rw [hr_val]; norm_num [pIrWitW29, cUvWitW29])
    have huv_lohe :
        Tendsto (fun τ : ℝ =>
          (twoOscAmpQuatW29 1 1
            (uvIrCuspResidualW29 pIrWitW29 cUvWitW29 1 0)
            (uvIrCuspResidualW29 pIrWitW29 cUvWitW29 1 1) τ).re) atTop (nhds 1) :=
      (twoOsc_core_w29 (r₁ := 1) (r₂ := 1) zero_lt_one zero_lt_one _ _).gt_re_lim
        (lt_trans hring1 hcusp0)
    exact ⟨hrank1, hfreeze, hlift_win, hdrift, hcusp0, hring1, huv_lohe⟩

end SplitUVIRHolonomyAndHubRoutingLift

end

/-! ============================================================================
    REGISTERED RUNG-0 NODES (4 KERNEL-CHECKED `NodeMeta` THEOREMS — ALL `.rooted`)
    ============================================================================ -/

def node_mobius_schur_multipole_inversion_and_no_double_counting : NodeMeta :=
  { decl := ``mobius_schur_multipole_inversion_and_no_double_counting,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-bridge: mobius_vs_raw_multipole_to_lohe_drive (scalar drive injection of base evidence vs. Mobius-inverted orthogonal multipole strata and raw additive multipole sum into twoOscAmpQuat / loheRHS)"],
    title := "MOBIUS-INVERTED SCHUR MULTIPOLE STRATA, ZERO DOUBLE-COUNTING & NOISY-OR COMPLEMENT RETENTION (COUPLED VIA SCALAR DRIVE INJECTION INTO loheRHS / twoOscAmpQuat) - proves: (a) nested Schur-product multipole kernels K j = prod_{k <= j} f k (0 <= f k <= 1) are antitone in [0, 1] and their Mobius-inverted orthogonal strata K_orth j = K j - K (j + 1) (K_orth last = K last) are everywhere nonnegative and obey exact telescoping conservation sum K_orth j = K 0 <= 1 (zero double-counting), whereas raw summation satisfies (m + 1) * K last <= sum K j; (b) independent complement retention (Noisy-OR) satisfies 0 < prod (1 - a j) <= 1 with exact additive finite novel-ending log-loss decomposition and uniform cap ceiling; and (c) upstream loheRHS coupling plus a concrete m = 3 (4-order) witness proving raw additive saturation crushes a novel-ending base target (imI -> 1) while Mobius strata preserve base recovery (re -> 1)",
    paper := "MobiusSchurTensorSketchAndHolonomyCuspLaws.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; TimeAsDepthAndAdaptiveSettling.lean; BridgeLohe.lean; UnifiedOrganIntegrationAndGroundingLaws.lean" }

def node_nonneg_excess_born_zero_unseen_tax_and_salience_preservation : NodeMeta :=
  { decl := ``nonneg_excess_born_zero_unseen_tax_and_salience_preservation,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-bridge: excess_born_vs_raw_born_to_lohe_drive (scalar drive injection of zero-tax excess Born vs. unmasked negative-shifted log-Born logits into twoOscAmpQuat / loheRHS)"],
    title := "ZERO-TAX NON-NEGATIVE EXCESS BORN, SALIENCE-PRESERVING LOG-ODDS & SOFT DIRICHLET NLL CEILING (COUPLED VIA SCALAR DRIVE INJECTION INTO loheRHS / twoOscAmpQuat) - proves: (a) zero-tax non-negative excess Born e_pos c s b = s * log(1 + c * b) is nonnegative and vanishes identically on unseen tokens (b = 0) and closed-class hubs (s = 0), whereas negative-shifted log-Born e_raw c delta b = log(c * b + delta) inflicts a strict negative tax log(delta) < 0 on every unseen token; (b) exact pairwise log-odds invariance on unseen words and closed-class hubs plus strict boost on salient seen targets; (c) exact Soft Dirichlet Floor universal NLL ceiling -log((1 - eps) p + eps p_bg) <= -log(eps p_bg) with probability conservation; and (d) upstream loheRHS coupling plus a concrete witness (c = 1, delta = 1/4) proving e_pos preserves closed-class hub routing (re -> 1) while unmasked negative-shifted Born flips it (imI -> 1)",
    paper := "MobiusSchurTensorSketchAndHolonomyCuspLaws.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; TimeAsDepthAndAdaptiveSettling.lean; BridgeLohe.lean; UnifiedOrganIntegrationAndGroundingLaws.lean" }

def node_tensor_sketch_hadamard_schur_factorization_and_fixed_memory_purity : NodeMeta :=
  { decl := ``tensor_sketch_hadamard_schur_factorization_and_fixed_memory_purity,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-bridge: renyi2_purity_to_lohe_drive (scalar drive injection of fixed-memory Nadaraya-Watson readout squared norm / Renyi-2 purity into twoOscAmpQuat / loheRHS)"],
    title := "FIXED-MEMORY TENSOR-SKETCH HADAMARD SCHUR FACTORIZATION & RENYI-2 SELF-CONFIDENCE PURITY (COUPLED VIA SCALAR DRIVE INJECTION INTO loheRHS / twoOscAmpQuat) - proves: (a) lifted product-index Hadamard feature inner products dotProduct(Psi_a o Psi_b, Psi_a' o Psi_b') equal the exact Schur kernel product dotProduct(phi_a, phi_a') * dotProduct(phi_b, phi_b') with PosSemidef Gram matrix, and the fixed-size D x R Nadaraya-Watson associative operator M = sum w_i (v_i x Phi_i) with normalizer d = sum w_i Phi_i reproduces the exact kernel-normalized convex readout with zero ring buffer; (b) exact fixed-memory Renyi-2 self-confidence identity ||v_hat||^2 <= 1, equaling 1 on aligned or pure single-target echoes and equaling exact Renyi-2 purity sum q_i^2 on pairwise-orthogonal unit targets (= 1/k on uniform diffuse hubs); and (c) O(D)-invariant upstream loheRHS coupling plus a concrete D = 2, R = 2 fixed-memory (M, d) witness separating a pure entity echo (||v_hat||^2 = 1, re -> 1) from a diffuse hub collision (||v_hat||^2 = 1/2)",
    paper := "MobiusSchurTensorSketchAndHolonomyCuspLaws.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; TimeAsDepthAndAdaptiveSettling.lean; BridgeLohe.lean; UnifiedOrganIntegrationAndGroundingLaws.lean" }

def node_two_step_holonomy_split_uv_ir_and_full_rank_hub_routing_lift : NodeMeta :=
  { decl := ``two_step_holonomy_split_uv_ir_and_full_rank_hub_routing_lift,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-bridge: uv_ir_cusp_and_hub_lift_to_lohe_drive (scalar drive injection of Split-UV/IR cusp residuals and full-rank hub-routing lift vs. rank-r bottleneck scores into twoOscAmpQuat / loheRHS)"],
    title := "SPLIT-UV/IR 2-STEP HOLONOMY CUSP RESIDUAL & FULL-RANK HUB-ROUTING LIFT (COUPLED VIA SCALAR DRIVE INJECTION INTO loheRHS / twoOscAmpQuat) - proves: (a) exact Split-UV/IR e-flat log-ratio cusp residual Delta_2 v = log((c v + alpha p_ir v) / ((r + alpha) p_ir v)) satisfies exact Bayes posterior recovery, exact zero partition-function drift sum p_ir v exp(Delta_2 v) = 1, exact IR-consistency vanishing (r = 0 or c v = r p_ir v => Delta_2 v = 0), strict UV cusp lift (r p_ir v < c v => Delta_2 v > 0), and strict Gibbs-ringing suppression (c v < r p_ir v => Delta_2 v < 0); and (b) complementary pivot covering (disjoint S union S^c = univ with mass conservation), rank-r bottleneck linear-independence and finrank <= r < H obstruction for H > r hubs, and full-rank R^H hub projection + complementary content-class operator separating every hub and content target cleanly in upstream loheRHS (re -> 1) with explicit H = 3, r = 1 and V = 3 Split-UV/IR witnesses",
    paper := "MobiusSchurTensorSketchAndHolonomyCuspLaws.lean; FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; TimeAsDepthAndAdaptiveSettling.lean; BridgeLohe.lean; UnifiedOrganIntegrationAndGroundingLaws.lean" }

end Foundation.Rung0.MobiusSchurTensorSketchAndHolonomyCuspLaws
