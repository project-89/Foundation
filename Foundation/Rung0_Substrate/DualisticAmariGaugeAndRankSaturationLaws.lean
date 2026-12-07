/-
Rung 0 (substrate) — DUALISTIC AMARI INFORMATION GEOMETRY, DISJOINT-CLIQUE BILINEAR
RANK SATURATION, NON-ABELIAN `GL(D)` GAUGE CHIRALITY & CURVATURE, AND SPARSE NPD
CAPACITY VS. DENSE SUPERPOSITION & HODGE SKEW-FLOW LAWS (Wave 27):
1. DUALISTIC AMARI (`m`-FLAT × `e`-FLAT) SUPPORT EXCLUSION & MULTIPLICATIVE DOMINANCE:
   (a) Pure `e`-flat (Boltzmann / WPMI) soft-support floor impossibility (`> 0` leakage with
       explicit lower bound `(p₁ v_forb / ∑ p₁) * exp(-2 M)` under bounded logits `|E v| ≤ M`);
   (b) Exact `m`-flat hard-zero support exclusion (`dualProb p₁ r E v_forb = 0`) and strict
       partition-sum contraction / NLL improvement over pure `e`-flat;
   (c) Strict Dualistic `m × e` cross-entropy dominance over BOTH pure `e`-flat (`r = 1`) AND
       pure `m`-flat (`E = 0`) whenever a forbidden token is masked and an `e`-flat cue favors
       the target over a supported rival;
   (d) Exact `O(D)` invariance of inner-product dualistic fields on `EuclideanSpace ℝ (Fin D)`,
       upstream Spine `loheRHS` (`twoOscAmpQuat` / `twoOscMotherEnergy`) coupling, and a concrete
       `V = 3, D = 2` witness;
2. DISJOINT-CLIQUE BILINEAR SOFTMAX RANK BOTTLENECK & ANALYTICAL LOCAL-BASIN / SPARSE CURE:
   (a) Exact linear-algebraic rank wall: for any `U, W : Matrix (Fin V) (Fin D) ℝ` with `D < V`,
       `∃ c ≠ 0, Uᵀ.mulVec c = 0`, forcing `∀ j, ∑ i, c i * (U * Wᵀ) i j = 0` and prohibiting
       `U * Wᵀ = α • 1` for every `α ≠ 0`;
   (b) Quantitative softmax collision floor: colliding rows `U i₁ = U i₂` force identical softmax
       distributions and an irreducible average cross-entropy lower bound
       `(nll₁ + nll₂) / 2 ≥ Real.log 2` on disjoint targets `j₁ ≠ j₂`;
   (c) Analytical rank lift via sparse diagonal clique conductance (`nll < Real.log 2`) AND direct
       composition with Module 14 `AnalyticalBasinMLPAndTriadEP.basinMLPField` disjoint hard-cone
       basins, coupled into `loheRHS` with a concrete `V = 2, D = 1` witness;
3. NON-ABELIAN `GL(D)` GAUGE CHIRALITY, POLAR `O(D)` SEPARATION & YANG–MILLS CURVATURE 2-FORM:
   (a) Pure `O(D)` orthogonal restriction impossibility on reset/erasure projectors (`‖R x‖ = ‖x‖`,
       so `x ≠ 0 → R x ≠ 0`) vs. singular idempotent reset projectors (`P² = P`, `P x_stale = 0`,
       `P x_live = x_live`);
   (b) Exact Frobenius-orthogonal symmetric/skew decomposition `A = symPart A + skewPart A`
       (`frobInner (symPart A) (skewPart A) = 0`, `frobSq A = frobSq (symPart A) + frobSq (skewPart A)`)
       and transpose-reversal law: invariant on symmetric parallel-transport / copy operators
       (`Aᵀ = A`), exact sign-flip `uᵀ Aᵀ v = -(uᵀ A v)` on chiral skew operators (`Aᵀ = -A`);
   (c) Exact `O(D)` conjugation invariance (`Q A Qᵀ`) of trace copy-alignment, Frobenius channel
       capacity `frobSq`, skew energy, commutator norm `frobSq [A, B]`, and 2-step curvature 2-form
       `frobSq (A₁₂ - A₁ * A₂)`;
   (d) Concrete `D = 2` non-Abelian witness (`[P_reset, J₂] ≠ 0`, `frobSq [P_reset, J₂] = 2`) and
       upstream Spine `loheRHS` coupling contrasting chiral dissipation (`re → 1`) against exact
       symmetric copy tie freeze (`loheRHS = 0`); AND
4. DENSE SUPERPOSITION INTERFERENCE CAPACITY WALL VS. SPARSE THRESHOLD-GATED NPD & HODGE FLOW:
   (a) Exact dense linear-superposition signal-plus-crosstalk identity and interference wall:
       `K - 1` orthogonal-rival distractors with overlap `ρ > 0` yield rival readout `(K - 1) * ρ`,
       overwhelming true unit signal `1` whenever `1 < (K - 1) * ρ`;
   (b) Exact sparse threshold-gated NPD zero-interference recovery (`sparseNPDReadout τ k v (k j) = v j`
       for ALL `K : ℕ` whenever `∀ i ≠ j, ⟨k i, k j⟩ ≤ τ < 1`) with exact `O(D)` equivariance;
   (c) Exact skew-symmetric Hodge discourse-flow conservation (`Jᵀ = -J → xᵀ J x = 0`,
       `xᵀ J y = -yᵀ J x`, and `O(D)` conjugation equivariance);
   (d) Upstream Spine `loheRHS` coupling contrasting `O(D)`-invariant Sparse NPD target selection
       (`re → 1`) against Dense Superposition rival takeover (`imI → 1`), with a concrete rational
       Pythagorean-triple `D = 2, K = 3` witness (`k_0 = (1, 0)`, `k_1 = k_2 = (3/5, 4/5)`).

UPSTREAM SPINE ROOTS VS. SUPPORTING SCAFFOLDS (honest verified inventory):
- **Genuine upstream Spine-rooted objects reached directly by ALL 4 theorem types (`Tools/GenViews.lean`):**
  - All 4 headline theorems directly reference `Foundation.Rung0.loheRHS` (via `twoOscAmpQuat` and
    `twoOscMotherEnergy` with explicit `diagDriveQuat`), and Theorem 2 also directly references
    Module 14 `AnalyticalBasinMLPAndTriadEP.basinMLPField` and Wave 26 `twoOsc_tie_freeze`
    (Theorem 3).
- **SCOPE (honest; do not round up):**
  - This module formalizes standalone finite-dimensional information geometry, matrix linear
    algebra, `EuclideanSpace ℝ (Fin D)` orthogonal isometries, and scalar-drive `loheRHS`
    modelling bridges. No formal equivalence with any external Python runtime, corpus, tokenizer,
    or empirical WT-103 experiment is proved here. Each `NodeMeta` record explicitly declares its
    `loheRHS` scalar-drive modelling bridge in `imports`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Rung0_Substrate.TimeAsDepthAndAdaptiveSettling
import Foundation.Rung0_Substrate.RestingRingWinnerTakeAllAndRivalCancellation
import Foundation.Rung0_Substrate.UnifiedOrganIntegrationAndGroundingLaws
import Foundation.Rung0_Substrate.AnalyticalBasinMLPAndTriadEP
import Foundation.Rung0_Substrate.FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.DualisticAmariGaugeAndRankSaturationLaws

open Foundation.Meta
open Foundation.Rung0
open Filter Finset Matrix
open scoped BigOperators RealInnerProductSpace Quaternion Topology

noncomputable section

/-! ============================================================================
    SECTION 0 — SHARED UPSTREAM ROOTED WRAPPERS & 2D EUCLIDEAN HELPERS
    ============================================================================ -/

section SharedHelpersW27

/-- Alias for Wave 19 `twoOscAmpQuat` (`S¹ ⊂ S³ ⊂ ℍ` `loheRHS` competition trajectory). -/
abbrev twoOscAmpQuatW27 :=
  Foundation.Rung0.RestingRingWinnerTakeAllAndRivalCancellation.twoOscAmpQuat

/-- Alias for Wave 19 `twoOscMotherEnergy`. -/
abbrev twoOscMotherEnergyW27 :=
  Foundation.Rung0.RestingRingWinnerTakeAllAndRivalCancellation.twoOscMotherEnergy

/-- Alias for Wave 15 `diagDriveQuat`. -/
abbrev diagDriveQuatW27 :=
  Foundation.Rung0.TimeAsDepthAndAdaptiveSettling.diagDriveQuat

/-- Named extraction pack for two-oscillator `loheRHS` ODE, dissipation, and limits. -/
private structure TwoOscPackW27 (r₁ r₂ g₁ g₂ : ℝ) : Prop where
  norm_one : ∀ τ : ℝ, ‖twoOscAmpQuatW27 r₁ r₂ g₁ g₂ τ‖ = 1
  ode : ∀ τ : ℝ,
    HasDerivAt (twoOscAmpQuatW27 r₁ r₂ g₁ g₂)
      (loheRHS (twoOscAmpQuatW27 r₁ r₂ g₁ g₂ τ)
        (-diagDriveQuatW27 ![g₁, g₂, 0, 0] (twoOscAmpQuatW27 r₁ r₂ g₁ g₂ τ))) τ
  energy_deriv : ∀ τ : ℝ,
    HasDerivAt (fun t => twoOscMotherEnergyW27 g₁ g₂ (twoOscAmpQuatW27 r₁ r₂ g₁ g₂ t))
      (-(‖loheRHS (twoOscAmpQuatW27 r₁ r₂ g₁ g₂ τ)
        (-diagDriveQuatW27 ![g₁, g₂, 0, 0] (twoOscAmpQuatW27 r₁ r₂ g₁ g₂ τ))‖ ^ 2)) τ
  gt_diss : g₂ < g₁ → ∀ τ : ℝ,
    -(‖loheRHS (twoOscAmpQuatW27 r₁ r₂ g₁ g₂ τ)
      (-diagDriveQuatW27 ![g₁, g₂, 0, 0] (twoOscAmpQuatW27 r₁ r₂ g₁ g₂ τ))‖ ^ 2) < 0
  gt_re_lim : g₂ < g₁ → Tendsto (fun τ : ℝ => (twoOscAmpQuatW27 r₁ r₂ g₁ g₂ τ).re) atTop (nhds 1)
  gt_im_lim : g₂ < g₁ → Tendsto (fun τ : ℝ => (twoOscAmpQuatW27 r₁ r₂ g₁ g₂ τ).imI) atTop (nhds 0)
  lt_diss : g₁ < g₂ → ∀ τ : ℝ,
    -(‖loheRHS (twoOscAmpQuatW27 r₁ r₂ g₁ g₂ τ)
      (-diagDriveQuatW27 ![g₁, g₂, 0, 0] (twoOscAmpQuatW27 r₁ r₂ g₁ g₂ τ))‖ ^ 2) < 0
  lt_re_lim : g₁ < g₂ → Tendsto (fun τ : ℝ => (twoOscAmpQuatW27 r₁ r₂ g₁ g₂ τ).re) atTop (nhds 0)
  lt_im_lim : g₁ < g₂ → Tendsto (fun τ : ℝ => (twoOscAmpQuatW27 r₁ r₂ g₁ g₂ τ).imI) atTop (nhds 1)

private lemma twoOsc_core_w27 {r₁ r₂ : ℝ} (hr₁ : 0 < r₁) (hr₂ : 0 < r₂) (g₁ g₂ : ℝ) :
    TwoOscPackW27 r₁ r₂ g₁ g₂ := by
  obtain ⟨⟨_, _, ⟨h2osc, _⟩⟩, _, _⟩ :=
    UnifiedOrganIntegrationAndGroundingLaws.autonomous_freeroll_thought_threeway_agency_and_detached_world_viability.{0, 0, 0, 0, 0, 0, 0, 0, 0, 0}
  obtain ⟨hnorm, hode, henergy, hgt, hlt⟩ := h2osc r₁ r₂ g₁ g₂ hr₁ hr₂
  exact ⟨hnorm, hode, henergy,
    fun h => (hgt h).1, fun h => (hgt h).2.2.1, fun h => (hgt h).2.2.2,
    fun h => (hlt h).1, fun h => (hlt h).2.2.1, fun h => (hlt h).2.2.2⟩

/-- Explicit constructor for a 2D Euclidean vector in `EuclideanSpace ℝ (Fin 2)`. -/
def mkEuc2W27 (x y : ℝ) : EuclideanSpace ℝ (Fin 2) :=
  (EuclideanSpace.equiv (Fin 2) ℝ).symm ![x, y]

lemma inner_mkEuc2W27 (x₁ y₁ x₂ y₂ : ℝ) :
    inner ℝ (mkEuc2W27 x₁ y₁) (mkEuc2W27 x₂ y₂) = x₁ * x₂ + y₁ * y₂ := by
  rw [PiLp.inner_apply]
  rw [Fin.sum_univ_two]
  simp [mkEuc2W27, mul_comm]

lemma norm_sq_mkEuc2W27 (x y : ℝ) :
    ‖mkEuc2W27 x y‖ ^ 2 = x ^ 2 + y ^ 2 := by
  rw [← real_inner_self_eq_norm_sq, inner_mkEuc2W27]
  ring

lemma norm_mkEuc2W27_eq_one {x y : ℝ} (h : x ^ 2 + y ^ 2 = 1) :
    ‖mkEuc2W27 x y‖ = 1 := by
  have hsq : ‖mkEuc2W27 x y‖ ^ 2 = 1 ^ 2 := by rw [norm_sq_mkEuc2W27, h]; norm_num
  nlinarith [norm_nonneg (mkEuc2W27 x y)]

end SharedHelpersW27

/-! ============================================================================
    SECTION 1 — DUALISTIC AMARI (`m`-FLAT × `e`-FLAT) INFORMATION GEOMETRY
    ============================================================================ -/

section DualisticAmariGeometry

/-- Unnormalized Dualistic Amari weight: `p₁(v) * r(v) * exp(E(v))`. -/
def dualWeight {V : ℕ} (p₁ r E : Fin V → ℝ) (v : Fin V) : ℝ :=
  p₁ v * r v * Real.exp (E v)

/-- Dualistic Amari partition function `Z = ∑ v, p₁(v) * r(v) * exp(E(v))`. -/
def dualZ {V : ℕ} (p₁ r E : Fin V → ℝ) : ℝ :=
  ∑ v : Fin V, dualWeight p₁ r E v

/-- Normalized Dualistic Amari next-token distribution on `Fin V`. -/
def dualProb {V : ℕ} (p₁ r E : Fin V → ℝ) (v : Fin V) : ℝ :=
  dualWeight p₁ r E v / dualZ p₁ r E

/-- Negative log-likelihood score `-log P(v)`. -/
def nllScore {V : ℕ} (p : Fin V → ℝ) (v : Fin V) : ℝ :=
  -Real.log (p v)

/-- Inner-product `m`-flat Fisher–Rao support ratio `max 0 (1 + a * ⟨u_fr, w_fr v⟩)`. -/
def dualFRRatio {D V : ℕ} (u_fr : EuclideanSpace ℝ (Fin D))
    (w_fr : Fin V → EuclideanSpace ℝ (Fin D)) (a : ℝ) (v : Fin V) : ℝ :=
  max 0 (1 + a * inner ℝ u_fr (w_fr v))

/-- Inner-product `e`-flat WPMI energy `b * ⟨u_pmi, w_pmi v⟩`. -/
def dualPMIEnergy {D V : ℕ} (u_pmi : EuclideanSpace ℝ (Fin D))
    (w_pmi : Fin V → EuclideanSpace ℝ (Fin D)) (b : ℝ) (v : Fin V) : ℝ :=
  b * inner ℝ u_pmi (w_pmi v)

lemma dualFRRatio_isometry {D V : ℕ}
    (Q : EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D))
    (u_fr : EuclideanSpace ℝ (Fin D)) (w_fr : Fin V → EuclideanSpace ℝ (Fin D))
    (a : ℝ) (v : Fin V) :
    dualFRRatio (Q u_fr) (fun j => Q (w_fr j)) a v = dualFRRatio u_fr w_fr a v := by
  simp [dualFRRatio, Q.inner_map_map]

lemma dualPMIEnergy_isometry {D V : ℕ}
    (Q : EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D))
    (u_pmi : EuclideanSpace ℝ (Fin D)) (w_pmi : Fin V → EuclideanSpace ℝ (Fin D))
    (b : ℝ) (v : Fin V) :
    dualPMIEnergy (Q u_pmi) (fun j => Q (w_pmi j)) b v = dualPMIEnergy u_pmi w_pmi b v := by
  simp [dualPMIEnergy, Q.inner_map_map]

lemma dualProb_isometry {D V : ℕ}
    (Q_fr Q_pmi : EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D))
    (p₁ : Fin V → ℝ)
    (u_fr u_pmi : EuclideanSpace ℝ (Fin D))
    (w_fr w_pmi : Fin V → EuclideanSpace ℝ (Fin D))
    (a b : ℝ) (v : Fin V) :
    dualProb p₁ (dualFRRatio (Q_fr u_fr) (fun j => Q_fr (w_fr j)) a)
      (dualPMIEnergy (Q_pmi u_pmi) (fun j => Q_pmi (w_pmi j)) b) v =
    dualProb p₁ (dualFRRatio u_fr w_fr a) (dualPMIEnergy u_pmi w_pmi b) v := by
  have hfr : dualFRRatio (Q_fr u_fr) (fun j => Q_fr (w_fr j)) a = dualFRRatio u_fr w_fr a :=
    funext (dualFRRatio_isometry Q_fr u_fr w_fr a)
  have hpmi : dualPMIEnergy (Q_pmi u_pmi) (fun j => Q_pmi (w_pmi j)) b = dualPMIEnergy u_pmi w_pmi b :=
    funext (dualPMIEnergy_isometry Q_pmi u_pmi w_pmi b)
  rw [hfr, hpmi]

lemma dualZ_pos_of_witness {V : ℕ} {p₁ r E : Fin V → ℝ}
    (hp : ∀ v, 0 < p₁ v) (hr : ∀ v, 0 ≤ r v) {v₀ : Fin V} (hr₀ : 0 < r v₀) :
    0 < dualZ p₁ r E := by
  unfold dualZ
  refine Finset.sum_pos' (fun v _ => ?_) ⟨v₀, Finset.mem_univ v₀, ?_⟩
  · unfold dualWeight
    exact mul_nonneg (mul_nonneg (hp v).le (hr v)) (Real.exp_pos _).le
  · unfold dualWeight
    exact mul_pos (mul_pos (hp v₀) hr₀) (Real.exp_pos _)

lemma eFlat_soft_support_floor {V : ℕ} {p₁ E : Fin V → ℝ} {M : ℝ}
    (hp : ∀ v, 0 < p₁ v) (hE : ∀ v, |E v| ≤ M) (v_forb : Fin V) :
    0 < dualProb p₁ (fun _ => 1) E v_forb ∧
    (p₁ v_forb / ∑ v : Fin V, p₁ v) * Real.exp (-2 * M) ≤
      dualProb p₁ (fun _ => 1) E v_forb := by
  have hZpos : 0 < dualZ p₁ (fun _ => 1) E :=
    dualZ_pos_of_witness (v₀ := v_forb) hp (fun _ => zero_le_one) zero_lt_one
  have hnum_pos : 0 < dualWeight p₁ (fun _ => 1) E v_forb := by
    unfold dualWeight
    have := Real.exp_pos (E v_forb)
    have := hp v_forb
    positivity
  constructor
  · exact div_pos hnum_pos hZpos
  · have hZ_le : dualZ p₁ (fun _ => 1) E ≤ (∑ v : Fin V, p₁ v) * Real.exp M := by
      unfold dualZ dualWeight
      rw [Finset.sum_mul]
      refine Finset.sum_le_sum (fun v _ => ?_)
      have hEv : E v ≤ M := (abs_le.mp (hE v)).2
      have hexp : Real.exp (E v) ≤ Real.exp M := Real.exp_le_exp.mpr hEv
      rw [mul_one]
      exact mul_le_mul_of_nonneg_left hexp (hp v).le
    have hnum_ge : p₁ v_forb * Real.exp (-M) ≤ dualWeight p₁ (fun _ => 1) E v_forb := by
      unfold dualWeight
      rw [mul_one]
      have hEv : -M ≤ E v_forb := (abs_le.mp (hE v_forb)).1
      exact mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr hEv) (hp v_forb).le
    have hstep1 :
        (p₁ v_forb * Real.exp (-M)) / ((∑ v : Fin V, p₁ v) * Real.exp M) ≤
          dualProb p₁ (fun _ => 1) E v_forb := by
      unfold dualProb
      calc
        (p₁ v_forb * Real.exp (-M)) / ((∑ v : Fin V, p₁ v) * Real.exp M)
            ≤ (p₁ v_forb * Real.exp (-M)) / dualZ p₁ (fun _ => 1) E :=
              div_le_div_of_nonneg_left (mul_nonneg (hp v_forb).le (Real.exp_pos _).le) hZpos hZ_le
        _ ≤ dualWeight p₁ (fun _ => 1) E v_forb / dualZ p₁ (fun _ => 1) E :=
              div_le_div_of_nonneg_right hnum_ge hZpos.le
    have hrew :
        (p₁ v_forb / ∑ v : Fin V, p₁ v) * Real.exp (-2 * M) =
          (p₁ v_forb * Real.exp (-M)) / ((∑ v : Fin V, p₁ v) * Real.exp M) := by
      have hexp2 : Real.exp (-2 * M) = Real.exp (-M) / Real.exp M := by
        rw [← Real.exp_sub]
        congr 1
        ring
      rw [hexp2]
      ring
    rwa [hrew]

lemma dualistic_beats_eFlat_of_mask {V : ℕ} {p₁ r E : Fin V → ℝ}
    (hp : ∀ v, 0 < p₁ v) (hr_mask : ∀ v, r v = 0 ∨ r v = 1)
    {v_tgt v_forb : Fin V} (htgt : r v_tgt = 1) (hforb : r v_forb = 0) :
    dualProb p₁ r E v_forb = 0 ∧
    dualZ p₁ r E < dualZ p₁ (fun _ => 1) E ∧
    dualProb p₁ (fun _ => 1) E v_tgt < dualProb p₁ r E v_tgt ∧
    nllScore (dualProb p₁ r E) v_tgt < nllScore (dualProb p₁ (fun _ => 1) E) v_tgt := by
  have hr_nn : ∀ v, 0 ≤ r v := fun v => by
    rcases hr_mask v with h | h <;> linarith
  have hr_le1 : ∀ v, r v ≤ 1 := fun v => by
    rcases hr_mask v with h | h <;> linarith
  have hZ_r_pos : 0 < dualZ p₁ r E :=
    dualZ_pos_of_witness hp hr_nn (by rw [htgt]; norm_num)
  have hZ_1_pos : 0 < dualZ p₁ (fun _ => 1) E :=
    dualZ_pos_of_witness (v₀ := v_tgt) hp (fun _ => zero_le_one) zero_lt_one
  have hforb_zero : dualProb p₁ r E v_forb = 0 := by
    unfold dualProb dualWeight
    simp [hforb]
  have hZ_lt : dualZ p₁ r E < dualZ p₁ (fun _ => 1) E := by
    unfold dualZ
    refine Finset.sum_lt_sum (fun v _ => ?_) ⟨v_forb, Finset.mem_univ v_forb, ?_⟩
    · unfold dualWeight
      have hpe : 0 ≤ p₁ v * Real.exp (E v) := mul_nonneg (hp v).le (Real.exp_pos _).le
      have hmul := mul_le_mul_of_nonneg_left (hr_le1 v) hpe
      linarith
    · unfold dualWeight
      rw [hforb, mul_zero, zero_mul, mul_one]
      exact mul_pos (hp v_forb) (Real.exp_pos (E v_forb))
  have hnum_eq : dualWeight p₁ r E v_tgt = dualWeight p₁ (fun _ => 1) E v_tgt := by
    simp [dualWeight, htgt]
  have hnum_pos : 0 < dualWeight p₁ r E v_tgt := by
    unfold dualWeight
    rw [htgt, mul_one]
    exact mul_pos (hp v_tgt) (Real.exp_pos (E v_tgt))
  have hprob_lt : dualProb p₁ (fun _ => 1) E v_tgt < dualProb p₁ r E v_tgt := by
    unfold dualProb
    rw [← hnum_eq]
    exact div_lt_div_of_pos_left hnum_pos hZ_r_pos hZ_lt
  have hnll_lt : nllScore (dualProb p₁ r E) v_tgt < nllScore (dualProb p₁ (fun _ => 1) E) v_tgt := by
    unfold nllScore
    have hp1_pos : 0 < dualProb p₁ (fun _ => 1) E v_tgt := by
      unfold dualProb
      rw [← hnum_eq]
      exact div_pos hnum_pos hZ_1_pos
    exact neg_lt_neg (Real.log_lt_log hp1_pos hprob_lt)
  exact ⟨hforb_zero, hZ_lt, hprob_lt, hnll_lt⟩

lemma dualistic_beats_mFlat_of_cue {V : ℕ} {p₁ r E : Fin V → ℝ}
    (hp : ∀ v, 0 < p₁ v) (hr_nn : ∀ v, 0 ≤ r v)
    {v_tgt v_riv : Fin V} (htgt : 0 < r v_tgt) (hriv : 0 < r v_riv)
    (hE_le : ∀ v, 0 < r v → E v ≤ E v_tgt) (hE_lt : E v_riv < E v_tgt) :
    dualProb p₁ r (fun _ => 0) v_tgt < dualProb p₁ r E v_tgt ∧
    nllScore (dualProb p₁ r E) v_tgt < nllScore (dualProb p₁ r (fun _ => 0)) v_tgt := by
  have hZ_e_pos : 0 < dualZ p₁ r E := dualZ_pos_of_witness hp hr_nn htgt
  have hZ_0_pos : 0 < dualZ p₁ r (fun _ => 0) := dualZ_pos_of_witness hp hr_nn htgt
  -- Cross-multiply: dualZ(r, E) < dualZ(r, 0) * exp(E v_tgt)
  have hZ_strict : dualZ p₁ r E < dualZ p₁ r (fun _ => 0) * Real.exp (E v_tgt) := by
    unfold dualZ
    rw [Finset.sum_mul]
    refine Finset.sum_lt_sum (fun v _ => ?_) ⟨v_riv, Finset.mem_univ v_riv, ?_⟩
    · unfold dualWeight
      rw [Real.exp_zero, mul_one]
      rcases eq_or_lt_of_le (hr_nn v) with hv0 | hvpos
      · rw [← hv0]; simp
      · exact mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr (hE_le v hvpos))
          (mul_nonneg (hp v).le (hr_nn v))
    · unfold dualWeight
      rw [Real.exp_zero, mul_one]
      exact mul_lt_mul_of_pos_left (Real.exp_lt_exp.mpr hE_lt) (mul_pos (hp v_riv) hriv)
  have hprob_lt : dualProb p₁ r (fun _ => 0) v_tgt < dualProb p₁ r E v_tgt := by
    unfold dualProb dualWeight
    rw [Real.exp_zero, mul_one, div_lt_div_iff₀ hZ_0_pos hZ_e_pos]
    have hpr_pos : 0 < p₁ v_tgt * r v_tgt := mul_pos (hp v_tgt) htgt
    calc
      p₁ v_tgt * r v_tgt * dualZ p₁ r E
          < p₁ v_tgt * r v_tgt * (dualZ p₁ r (fun _ => 0) * Real.exp (E v_tgt)) :=
            mul_lt_mul_of_pos_left hZ_strict hpr_pos
      _ = p₁ v_tgt * r v_tgt * Real.exp (E v_tgt) * dualZ p₁ r (fun _ => 0) := by ring
  have hnll_lt : nllScore (dualProb p₁ r E) v_tgt < nllScore (dualProb p₁ r (fun _ => 0)) v_tgt := by
    unfold nllScore
    have hp0_pos : 0 < dualProb p₁ r (fun _ => 0) v_tgt := by
      unfold dualProb dualWeight
      rw [Real.exp_zero, mul_one]
      exact div_pos (mul_pos (hp v_tgt) htgt) hZ_0_pos
    exact neg_lt_neg (Real.log_lt_log hp0_pos hprob_lt)
  exact ⟨hprob_lt, hnll_lt⟩

/-- Concrete 3-token vocabulary witness (`v₀ = target`, `v₁ = supported rival`, `v₂ = forbidden`)
for Theorem 1(d): uniform prior `p₁ = 1/3`, `m`-flat support mask `![1, 1, 0]`, `e`-flat cue `![1, 0, 0]`. -/
def p1WitnessW27 : Fin 3 → ℝ := fun _ => (1 / 3 : ℝ)
def rWitnessW27 : Fin 3 → ℝ := ![1, 1, 0]
def eWitnessW27 : Fin 3 → ℝ := ![1, 0, 0]

/-- **Headline Theorem 1 (Wave 27 — Dualistic Amari `m`-flat × `e`-flat Dominance Law, `.rooted`).** -/
theorem dualistic_amari_support_exclusion_and_multiplicative_dominance :
    -- (a) Pure e-flat soft-support floor impossibility under bounded logits
    (∀ (V : ℕ) (p₁ E : Fin V → ℝ) (M : ℝ) (v_forb : Fin V),
      (∀ v, 0 < p₁ v) → (∀ v, |E v| ≤ M) →
      0 < dualProb p₁ (fun _ => 1) E v_forb ∧
      (p₁ v_forb / ∑ v : Fin V, p₁ v) * Real.exp (-2 * M) ≤
        dualProb p₁ (fun _ => 1) E v_forb) ∧
    -- (b) Dualistic m x e exact support exclusion & simultaneous strict NLL dominance over
    --     BOTH pure e-flat (r = 1) AND pure m-flat (E = 0)
    (∀ (V : ℕ) (p₁ r E : Fin V → ℝ) (v_tgt v_riv v_forb : Fin V),
      (∀ v, 0 < p₁ v) → (∀ v, r v = 0 ∨ r v = 1) →
      r v_tgt = 1 → r v_riv = 1 → r v_forb = 0 →
      (∀ v, 0 < r v → E v ≤ E v_tgt) → E v_riv < E v_tgt →
      dualProb p₁ r E v_forb = 0 ∧
      nllScore (dualProb p₁ r E) v_tgt < nllScore (dualProb p₁ (fun _ => 1) E) v_tgt ∧
      nllScore (dualProb p₁ r E) v_tgt < nllScore (dualProb p₁ r (fun _ => 0)) v_tgt) ∧
    -- (c) Exact O(D) invariance of inner-product Dualistic Amari probabilities AND upstream Spine
    --     loheRHS coupling driving Dualistic win over both single geometries
    (∀ (D V : ℕ) (Q_fr Q_pmi : EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D))
      (p₁ : Fin V → ℝ) (u_fr u_pmi : EuclideanSpace ℝ (Fin D))
      (w_fr w_pmi : Fin V → EuclideanSpace ℝ (Fin D))
      (a b r₁ r₂ : ℝ) (v_tgt v_riv v_forb : Fin V),
      0 < r₁ → 0 < r₂ → (∀ v, 0 < p₁ v) →
      (∀ v, dualFRRatio u_fr w_fr a v = 0 ∨ dualFRRatio u_fr w_fr a v = 1) →
      dualFRRatio u_fr w_fr a v_tgt = 1 →
      dualFRRatio u_fr w_fr a v_riv = 1 →
      dualFRRatio u_fr w_fr a v_forb = 0 →
      (∀ v, 0 < dualFRRatio u_fr w_fr a v →
        dualPMIEnergy u_pmi w_pmi b v ≤ dualPMIEnergy u_pmi w_pmi b v_tgt) →
      dualPMIEnergy u_pmi w_pmi b v_riv < dualPMIEnergy u_pmi w_pmi b v_tgt →
      let r_vec := dualFRRatio u_fr w_fr a
      let e_vec := dualPMIEnergy u_pmi w_pmi b
      let r_rot := dualFRRatio (Q_fr u_fr) (fun j => Q_fr (w_fr j)) a
      let e_rot := dualPMIEnergy (Q_pmi u_pmi) (fun j => Q_pmi (w_pmi j)) b
      let g_dual := -nllScore (dualProb p₁ r_vec e_vec) v_tgt
      let g_eflat := -nllScore (dualProb p₁ (fun _ => 1) e_vec) v_tgt
      let g_mflat := -nllScore (dualProb p₁ r_vec (fun _ => 0)) v_tgt
      (∀ v, dualProb p₁ r_rot e_rot v = dualProb p₁ r_vec e_vec v) ∧
      -- vs e-flat in loheRHS
      (∀ τ : ℝ, HasDerivAt (twoOscAmpQuatW27 r₁ r₂ g_dual g_eflat)
        (loheRHS (twoOscAmpQuatW27 r₁ r₂ g_dual g_eflat τ)
          (-diagDriveQuatW27 ![g_dual, g_eflat, 0, 0]
            (twoOscAmpQuatW27 r₁ r₂ g_dual g_eflat τ))) τ) ∧
      (∀ τ : ℝ, -(‖loheRHS (twoOscAmpQuatW27 r₁ r₂ g_dual g_eflat τ)
        (-diagDriveQuatW27 ![g_dual, g_eflat, 0, 0]
          (twoOscAmpQuatW27 r₁ r₂ g_dual g_eflat τ))‖ ^ 2) < 0) ∧
      Tendsto (fun τ : ℝ => (twoOscAmpQuatW27 r₁ r₂ g_dual g_eflat τ).re) atTop (nhds 1) ∧
      -- vs m-flat in loheRHS
      (∀ τ : ℝ, -(‖loheRHS (twoOscAmpQuatW27 r₁ r₂ g_dual g_mflat τ)
        (-diagDriveQuatW27 ![g_dual, g_mflat, 0, 0]
          (twoOscAmpQuatW27 r₁ r₂ g_dual g_mflat τ))‖ ^ 2) < 0) ∧
      Tendsto (fun τ : ℝ => (twoOscAmpQuatW27 r₁ r₂ g_dual g_mflat τ).re) atTop (nhds 1) ∧
      -- exact O(D) invariance of loheRHS trajectory
      (∀ τ : ℝ, twoOscAmpQuatW27 r₁ r₂ (-nllScore (dualProb p₁ r_rot e_rot) v_tgt)
          (-nllScore (dualProb p₁ (fun _ => 1) e_rot) v_tgt) τ =
        twoOscAmpQuatW27 r₁ r₂ g_dual g_eflat τ)) ∧
    -- (d) Concrete V = 3 witness
    (dualProb p1WitnessW27 rWitnessW27 eWitnessW27 2 = 0 ∧
      0 < dualProb p1WitnessW27 (fun _ => 1) eWitnessW27 2 ∧
      nllScore (dualProb p1WitnessW27 rWitnessW27 eWitnessW27) 0 <
        nllScore (dualProb p1WitnessW27 (fun _ => 1) eWitnessW27) 0 ∧
      nllScore (dualProb p1WitnessW27 rWitnessW27 eWitnessW27) 0 <
        nllScore (dualProb p1WitnessW27 rWitnessW27 (fun _ => 0)) 0) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro V p₁ E M v_forb hp hE
    exact eFlat_soft_support_floor hp hE v_forb
  · intro V p₁ r E v_tgt v_riv v_forb hp hr_mask htgt hriv hforb hEle hElt
    have hr_nn : ∀ v, 0 ≤ r v := fun v => by rcases hr_mask v with h | h <;> linarith
    have h1 := dualistic_beats_eFlat_of_mask (E := E) hp hr_mask htgt hforb
    have h2 := dualistic_beats_mFlat_of_cue hp hr_nn (by rw [htgt]; norm_num)
      (by rw [hriv]; norm_num) hEle hElt
    exact ⟨h1.1, h1.2.2.2, h2.2⟩
  · intro D V Q_fr Q_pmi p₁ u_fr u_pmi w_fr w_pmi a b r₁ r₂ v_tgt v_riv v_forb
      hr₁ hr₂ hp hr_mask htgt hriv hforb hEle hElt
    dsimp only
    have hr_nn : ∀ v, 0 ≤ dualFRRatio u_fr w_fr a v := fun v => le_max_left 0 _
    have h1 := dualistic_beats_eFlat_of_mask (E := dualPMIEnergy u_pmi w_pmi b) hp hr_mask htgt hforb
    have h2 := dualistic_beats_mFlat_of_cue (E := dualPMIEnergy u_pmi w_pmi b) hp hr_nn
      (by rw [htgt]; norm_num) (by rw [hriv]; norm_num) hEle hElt
    have hrot : ∀ v,
        dualProb p₁ (dualFRRatio (Q_fr u_fr) (fun j => Q_fr (w_fr j)) a)
          (dualPMIEnergy (Q_pmi u_pmi) (fun j => Q_pmi (w_pmi j)) b) v =
        dualProb p₁ (dualFRRatio u_fr w_fr a) (dualPMIEnergy u_pmi w_pmi b) v :=
      dualProb_isometry Q_fr Q_pmi p₁ u_fr u_pmi w_fr w_pmi a b
    have hpmi_eq : dualPMIEnergy (Q_pmi u_pmi) (fun j => Q_pmi (w_pmi j)) b =
        dualPMIEnergy u_pmi w_pmi b := funext (dualPMIEnergy_isometry Q_pmi u_pmi w_pmi b)
    have hgt_e : -nllScore (dualProb p₁ (fun _ => 1) (dualPMIEnergy u_pmi w_pmi b)) v_tgt <
        -nllScore (dualProb p₁ (dualFRRatio u_fr w_fr a) (dualPMIEnergy u_pmi w_pmi b)) v_tgt :=
      neg_lt_neg h1.2.2.2
    have hgt_m : -nllScore (dualProb p₁ (dualFRRatio u_fr w_fr a) (fun _ => 0)) v_tgt <
        -nllScore (dualProb p₁ (dualFRRatio u_fr w_fr a) (dualPMIEnergy u_pmi w_pmi b)) v_tgt :=
      neg_lt_neg h2.2
    have hpack_e := twoOsc_core_w27 hr₁ hr₂
      (-nllScore (dualProb p₁ (dualFRRatio u_fr w_fr a) (dualPMIEnergy u_pmi w_pmi b)) v_tgt)
      (-nllScore (dualProb p₁ (fun _ => 1) (dualPMIEnergy u_pmi w_pmi b)) v_tgt)
    have hpack_m := twoOsc_core_w27 hr₁ hr₂
      (-nllScore (dualProb p₁ (dualFRRatio u_fr w_fr a) (dualPMIEnergy u_pmi w_pmi b)) v_tgt)
      (-nllScore (dualProb p₁ (dualFRRatio u_fr w_fr a) (fun _ => 0)) v_tgt)
    refine ⟨hrot, hpack_e.ode, hpack_e.gt_diss hgt_e, hpack_e.gt_re_lim hgt_e,
      hpack_m.gt_diss hgt_m, hpack_m.gt_re_lim hgt_m, fun τ => ?_⟩
    have hrot_fn :
        dualProb p₁ (dualFRRatio (Q_fr u_fr) (fun j => Q_fr (w_fr j)) a)
          (dualPMIEnergy (Q_pmi u_pmi) (fun j => Q_pmi (w_pmi j)) b) =
        dualProb p₁ (dualFRRatio u_fr w_fr a) (dualPMIEnergy u_pmi w_pmi b) := funext hrot
    rw [hrot_fn, hpmi_eq]
  · have hp : ∀ v : Fin 3, 0 < p1WitnessW27 v := fun _ => by norm_num [p1WitnessW27]
    have hrm : ∀ v : Fin 3, rWitnessW27 v = 0 ∨ rWitnessW27 v = 1 := by
      intro v; fin_cases v <;> simp [rWitnessW27]
    have hEle : ∀ v : Fin 3, 0 < rWitnessW27 v → eWitnessW27 v ≤ eWitnessW27 0 := by
      intro v hv; fin_cases v <;> simp [rWitnessW27, eWitnessW27] at hv ⊢
    have hElt : eWitnessW27 1 < eWitnessW27 0 := by norm_num [eWitnessW27]
    have h1 := dualistic_beats_eFlat_of_mask (E := eWitnessW27) hp hrm
      (v_tgt := 0) (v_forb := 2) (by simp [rWitnessW27]) (by simp [rWitnessW27])
    have h2 := dualistic_beats_mFlat_of_cue (E := eWitnessW27) hp
      (fun v => by rcases hrm v with h | h <;> linarith)
      (v_tgt := 0) (v_riv := 1) (by simp [rWitnessW27]) (by simp [rWitnessW27]) hEle hElt
    have hE_bnd : ∀ v : Fin 3, |eWitnessW27 v| ≤ 1 := by
      intro v
      fin_cases v
      · change |(1 : ℝ)| ≤ 1; norm_num
      · change |(0 : ℝ)| ≤ 1; norm_num
      · change |(0 : ℝ)| ≤ 1; norm_num
    have hforb_pos := (eFlat_soft_support_floor hp (M := 1) hE_bnd 2).1
    exact ⟨h1.1, hforb_pos, h1.2.2.2, h2.2⟩

end DualisticAmariGeometry

/-! ============================================================================
    SECTION 2 — DISJOINT-CLIQUE BILINEAR RANK SATURATION & ANALYTICAL CURE
    ============================================================================ -/

section DisjointCliqueRankSaturation

/-- Hard-threshold shifted-ReLU cone gate vanishing for `s ≤ 1/2`. -/
def hardConeGateW27 (s : ℝ) : ℝ := max 0 (2 * s - 1)

lemma bilinear_rank_linear_dependence {V D : ℕ} (hDV : D < V)
    (U W : Matrix (Fin V) (Fin D) ℝ) :
    ∃ c : Fin V → ℝ, c ≠ 0 ∧ Uᵀ.mulVec c = 0 ∧
      ∀ j : Fin V, ∑ i : Fin V, c i * (U * Wᵀ) i j = 0 := by
  have hfin : Module.finrank ℝ (Fin D → ℝ) < Module.finrank ℝ (Fin V → ℝ) := by
    simp [hDV]
  have hnot_inj : ¬ Function.Injective (Matrix.mulVecLin Uᵀ) := fun hinj =>
    not_le_of_gt hfin (LinearMap.finrank_le_finrank_of_injective hinj)
  have hker : ∃ c : Fin V → ℝ, c ≠ 0 ∧ Matrix.mulVecLin Uᵀ c = 0 := by
    by_contra h
    push Not at h
    apply hnot_inj
    rw [← LinearMap.ker_eq_bot, Submodule.eq_bot_iff]
    intro c hc
    by_contra hc0
    exact h c hc0 hc
  rcases hker with ⟨c, hc0, hUc⟩
  refine ⟨c, hc0, hUc, fun j => ?_⟩
  have hstep :
      ∑ i : Fin V, c i * (U * Wᵀ) i j =
        ∑ k : Fin D, (∑ i : Fin V, c i * U i k) * W j k := by
    simp only [Matrix.mul_apply, Matrix.transpose_apply, Finset.mul_sum]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl (fun k _ => ?_)
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl (fun i _ => by ring)
  rw [hstep]
  refine Finset.sum_eq_zero (fun k _ => ?_)
  have hk : (Uᵀ.mulVec c) k = 0 := congr_fun hUc k
  have hk' : ∑ i : Fin V, c i * U i k = 0 := by
    simpa [Matrix.mulVec, dotProduct, mul_comm] using hk
  rw [hk', zero_mul]

lemma bilinear_cannot_realize_scaled_identity {V D : ℕ} (hDV : D < V)
    (U W : Matrix (Fin V) (Fin D) ℝ) {α : ℝ} (hα : α ≠ 0) :
    U * Wᵀ ≠ α • (1 : Matrix (Fin V) (Fin V) ℝ) := by
  intro heq
  rcases bilinear_rank_linear_dependence hDV U W with ⟨c, hc0, _, hdep⟩
  apply hc0
  funext j
  have hj := hdep j
  rw [heq] at hj
  have hsum : ∑ i : Fin V, c i * (α • (1 : Matrix (Fin V) (Fin V) ℝ)) i j = α * c j := by
    simp [Matrix.one_apply, mul_comm]
  rw [hsum] at hj
  exact (mul_eq_zero.mp hj).resolve_left hα

lemma colliding_softmax_log2_floor {V : ℕ} {p₁ E : Fin V → ℝ}
    (hp : ∀ v, 0 < p₁ v) {j₁ j₂ : Fin V} (hne : j₁ ≠ j₂) :
    let p := dualProb p₁ (fun _ => 1) E
    p j₁ + p j₂ ≤ 1 ∧
    Real.log 2 ≤ (nllScore p j₁ + nllScore p j₂) / 2 := by
  dsimp only
  have hZpos : 0 < dualZ p₁ (fun _ => 1) E :=
    dualZ_pos_of_witness (v₀ := j₁) hp (fun _ => zero_le_one) zero_lt_one
  have hw_pos : ∀ v, 0 < dualWeight p₁ (fun _ => 1) E v := fun v => by
    unfold dualWeight; rw [mul_one]; exact mul_pos (hp v) (Real.exp_pos _)
  have hp_pos : ∀ v, 0 < dualProb p₁ (fun _ => 1) E v := fun v =>
    div_pos (hw_pos v) hZpos
  have hsum_one : ∑ v : Fin V, dualProb p₁ (fun _ => 1) E v = 1 := by
    unfold dualProb
    rw [← Finset.sum_div]
    exact div_self hZpos.ne'
  have hsub : ({j₁, j₂} : Finset (Fin V)) ⊆ Finset.univ := Finset.subset_univ _
  have hsum_le : dualProb p₁ (fun _ => 1) E j₁ + dualProb p₁ (fun _ => 1) E j₂ ≤ 1 :=
    calc
      dualProb p₁ (fun _ => 1) E j₁ + dualProb p₁ (fun _ => 1) E j₂
          = ∑ v ∈ ({j₁, j₂} : Finset (Fin V)), dualProb p₁ (fun _ => 1) E v :=
            (Finset.sum_pair hne).symm
      _ ≤ ∑ v : Fin V, dualProb p₁ (fun _ => 1) E v :=
            Finset.sum_le_sum_of_subset_of_nonneg hsub (fun v _ _ => (hp_pos v).le)
      _ = 1 := hsum_one
  have hprod_le : dualProb p₁ (fun _ => 1) E j₁ * dualProb p₁ (fun _ => 1) E j₂ ≤ (1 / 4 : ℝ) := by
    nlinarith [sq_nonneg (dualProb p₁ (fun _ => 1) E j₁ - dualProb p₁ (fun _ => 1) E j₂),
      sq_nonneg (1 - (dualProb p₁ (fun _ => 1) E j₁ + dualProb p₁ (fun _ => 1) E j₂)),
      (hp_pos j₁).le, (hp_pos j₂).le]
  have hprod_pos : 0 < dualProb p₁ (fun _ => 1) E j₁ * dualProb p₁ (fun _ => 1) E j₂ :=
    mul_pos (hp_pos j₁) (hp_pos j₂)
  have hlog : Real.log (dualProb p₁ (fun _ => 1) E j₁ * dualProb p₁ (fun _ => 1) E j₂) ≤
      Real.log (1 / 4 : ℝ) := Real.log_le_log hprod_pos hprod_le
  have hlog4 : Real.log (1 / 4 : ℝ) = -2 * Real.log 2 := by
    have h4 : (1 / 4 : ℝ) = ((2 : ℝ) ^ (2 : ℕ))⁻¹ := by norm_num
    rw [h4, Real.log_inv, Real.log_pow]
    push_cast
    ring
  rw [Real.log_mul (hp_pos j₁).ne' (hp_pos j₂).ne', hlog4] at hlog
  refine ⟨hsum_le, ?_⟩
  unfold nllScore
  linarith

lemma sparse_diagonal_clique_clears_log2 {V : ℕ} (hV : 2 ≤ V)
    {s : ℝ} (hs : Real.log (V - 1 : ℝ) < s) (i : Fin V) :
    let p₁ : Fin V → ℝ := fun _ => (1 : ℝ)
    let E_clq : Fin V → ℝ := fun j => (s • (1 : Matrix (Fin V) (Fin V) ℝ)) i j
    nllScore (dualProb p₁ (fun _ => 1) E_clq) i < Real.log 2 := by
  dsimp only
  have hV_gt1 : (1 : ℝ) < (V : ℝ) := by exact_mod_cast (lt_of_lt_of_le (by norm_num) hV)
  have hVm1_pos : 0 < (V - 1 : ℝ) := by linarith
  have hexp_lt : (V - 1 : ℝ) < Real.exp s := by
    calc
      (V - 1 : ℝ) = Real.exp (Real.log (V - 1 : ℝ)) := (Real.exp_log hVm1_pos).symm
      _ < Real.exp s := Real.exp_lt_exp.mpr hs
  have hZ : dualZ (fun _ : Fin V => (1 : ℝ)) (fun _ => 1)
      (fun j => (s • (1 : Matrix (Fin V) (Fin V) ℝ)) i j) = Real.exp s + (V - 1 : ℝ) := by
    unfold dualZ dualWeight
    have hsplit := Finset.add_sum_erase Finset.univ
      (fun j : Fin V => (1 : ℝ) * 1 * Real.exp ((s • (1 : Matrix (Fin V) (Fin V) ℝ)) i j))
      (Finset.mem_univ i)
    rw [← hsplit]
    have hhead : (1 : ℝ) * 1 * Real.exp ((s • (1 : Matrix (Fin V) (Fin V) ℝ)) i i) = Real.exp s := by
      simp
    have htail :
        ∑ j ∈ Finset.univ.erase i,
          (1 : ℝ) * 1 * Real.exp ((s • (1 : Matrix (Fin V) (Fin V) ℝ)) i j) = (V - 1 : ℝ) := by
      have hconst : ∀ j ∈ Finset.univ.erase i,
          (1 : ℝ) * 1 * Real.exp ((s • (1 : Matrix (Fin V) (Fin V) ℝ)) i j) = 1 := by
        intro j hj
        have hne : i ≠ j := (Finset.ne_of_mem_erase hj).symm
        simp [hne]
      rw [Finset.sum_congr rfl hconst, Finset.sum_const, Finset.card_erase_of_mem (Finset.mem_univ i),
        Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
      have h1V : 1 ≤ V := by omega
      rw [Nat.cast_sub h1V]
      simp
    rw [hhead, htail]
  have hZpos : 0 < Real.exp s + (V - 1 : ℝ) := by linarith [Real.exp_pos s]
  have hprob_gt_half : (1 / 2 : ℝ) <
      dualProb (fun _ : Fin V => (1 : ℝ)) (fun _ => 1)
        (fun j => (s • (1 : Matrix (Fin V) (Fin V) ℝ)) i j) i := by
    unfold dualProb dualWeight
    rw [hZ]
    simp only [Matrix.smul_apply, Matrix.one_apply_eq, smul_eq_mul, mul_one, one_mul]
    rw [div_lt_div_iff₀ (by norm_num : (0 : ℝ) < 2) hZpos]
    linarith
  unfold nllScore
  have hlog : Real.log (1 / 2 : ℝ) <
      Real.log (dualProb (fun _ : Fin V => (1 : ℝ)) (fun _ => 1)
        (fun j => (s • (1 : Matrix (Fin V) (Fin V) ℝ)) i j) i) :=
    Real.log_lt_log (by norm_num) hprob_gt_half
  have hlog_half : Real.log (1 / 2 : ℝ) = -Real.log 2 := by
    rw [one_div, Real.log_inv]
  linarith

/-- **Headline Theorem 2 (Wave 27 — Disjoint-Clique Bilinear Rank Saturation & Local-Basin / Sparse Cure, `.rooted`).** -/
theorem disjoint_clique_rank_saturation_and_local_basin_rank_lift :
    -- (a) Exact rank-deficit linear dependence & impossibility of scaled-identity disjoint cliques
    (∀ (V D : ℕ), D < V → ∀ (U W : Matrix (Fin V) (Fin D) ℝ),
      (∃ c : Fin V → ℝ, c ≠ 0 ∧ Uᵀ.mulVec c = 0 ∧
        ∀ j : Fin V, ∑ i : Fin V, c i * (U * Wᵀ) i j = 0) ∧
      (∀ α : ℝ, α ≠ 0 → U * Wᵀ ≠ α • (1 : Matrix (Fin V) (Fin V) ℝ))) ∧
    -- (b) Quantitative softmax collision floor (>= log 2 average NLL on disjoint clique targets)
    (∀ (V D : ℕ) (p₁ : Fin V → ℝ) (U W : Matrix (Fin V) (Fin D) ℝ)
      (i₁ i₂ j₁ j₂ : Fin V),
      (∀ v, 0 < p₁ v) → U i₁ = U i₂ → j₁ ≠ j₂ →
      let B := U * Wᵀ
      (∀ j, dualProb p₁ (fun _ => 1) (B i₁) j = dualProb p₁ (fun _ => 1) (B i₂) j) ∧
      Real.log 2 ≤ (nllScore (dualProb p₁ (fun _ => 1) (B i₁)) j₁ +
        nllScore (dualProb p₁ (fun _ => 1) (B i₂)) j₂) / 2) ∧
    -- (c) Analytical cure: sparse diagonal clique conductance clears log 2 AND Module 14
    --     hard-cone basinMLPField recovers exact orthogonal clique targets, coupled to loheRHS
    (∀ (V : ℕ) (hV : 2 ≤ V) (s r₁ r₂ : ℝ) (i : Fin V),
      Real.log (V - 1 : ℝ) < s → 0 < r₁ → 0 < r₂ →
      let g_clq := -nllScore (dualProb (fun _ : Fin V => (1 : ℝ)) (fun _ => 1)
        (fun j => (s • (1 : Matrix (Fin V) (Fin V) ℝ)) i j)) i
      let g_wall := -Real.log 2
      g_wall < g_clq ∧
      (∀ τ : ℝ, HasDerivAt (twoOscAmpQuatW27 r₁ r₂ g_clq g_wall)
        (loheRHS (twoOscAmpQuatW27 r₁ r₂ g_clq g_wall τ)
          (-diagDriveQuatW27 ![g_clq, g_wall, 0, 0]
            (twoOscAmpQuatW27 r₁ r₂ g_clq g_wall τ))) τ) ∧
      (∀ τ : ℝ, -(‖loheRHS (twoOscAmpQuatW27 r₁ r₂ g_clq g_wall τ)
        (-diagDriveQuatW27 ![g_clq, g_wall, 0, 0]
          (twoOscAmpQuatW27 r₁ r₂ g_clq g_wall τ))‖ ^ 2) < 0) ∧
      Tendsto (fun τ : ℝ => (twoOscAmpQuatW27 r₁ r₂ g_clq g_wall τ).re) atTop (nhds 1)) ∧
    -- (d) Concrete V = 2, D = 1 witness + direct Module 14 basinMLPField exact disjoint separation
    (let e0 := mkEuc2W27 1 0
     let e1 := mkEuc2W27 0 1
     let c_b : Fin 2 → EuclideanSpace ℝ (Fin 2) := ![e0, e1]
     let f := AnalyticalBasinMLP.basinMLPField hardConeGateW27 c_b c_b c_b
     ((!![(1 : ℝ); 1] : Matrix (Fin 2) (Fin 1) ℝ) * (!![(1 : ℝ); 1] : Matrix (Fin 2) (Fin 1) ℝ)ᵀ ≠
       (1 : Matrix (Fin 2) (Fin 2) ℝ)) ∧
     f e0 = e0 ∧ f e1 = e1 ∧
     nllScore (dualProb (fun _ : Fin 2 => (1 : ℝ)) (fun _ => 1)
       (fun j => ((1 : ℝ) • (1 : Matrix (Fin 2) (Fin 2) ℝ)) 0 j)) 0 < Real.log 2) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro V D hDV U W
    exact ⟨bilinear_rank_linear_dependence hDV U W,
      fun α hα => bilinear_cannot_realize_scaled_identity hDV U W hα⟩
  · intro V D p₁ U W i₁ i₂ j₁ j₂ hp hUeq hne
    dsimp only
    have hrow : (U * Wᵀ) i₁ = (U * Wᵀ) i₂ := by
      funext j
      simp only [Matrix.mul_apply, Matrix.transpose_apply]
      refine Finset.sum_congr rfl (fun k _ => ?_)
      have hk := congr_fun hUeq k
      rw [hk]
    have heq_p : ∀ j, dualProb p₁ (fun _ => 1) ((U * Wᵀ) i₁) j =
        dualProb p₁ (fun _ => 1) ((U * Wᵀ) i₂) j := fun j => by rw [hrow]
    refine ⟨heq_p, ?_⟩
    rw [← hrow]
    exact (colliding_softmax_log2_floor (E := (U * Wᵀ) i₁) hp hne).2
  · intro V hV s r₁ r₂ i hs hr₁ hr₂
    dsimp only
    have hlt := sparse_diagonal_clique_clears_log2 hV hs i
    have hgt : -Real.log 2 < -nllScore (dualProb (fun _ : Fin V => (1 : ℝ)) (fun _ => 1)
        (fun j => (s • (1 : Matrix (Fin V) (Fin V) ℝ)) i j)) i := neg_lt_neg hlt
    have hpack := twoOsc_core_w27 hr₁ hr₂
      (-nllScore (dualProb (fun _ : Fin V => (1 : ℝ)) (fun _ => 1)
        (fun j => (s • (1 : Matrix (Fin V) (Fin V) ℝ)) i j)) i)
      (-Real.log 2)
    exact ⟨hgt, hpack.ode, hpack.gt_diss hgt, hpack.gt_re_lim hgt⟩
  · dsimp only
    have hneq : (!![(1 : ℝ); 1] : Matrix (Fin 2) (Fin 1) ℝ) *
        (!![(1 : ℝ); 1] : Matrix (Fin 2) (Fin 1) ℝ)ᵀ ≠ (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
      have h := bilinear_cannot_realize_scaled_identity (by norm_num : 1 < 2)
        (!![(1 : ℝ); 1] : Matrix (Fin 2) (Fin 1) ℝ)
        (!![(1 : ℝ); 1] : Matrix (Fin 2) (Fin 1) ℝ) (α := 1) one_ne_zero
      simpa using h
    have hfe0 : AnalyticalBasinMLP.basinMLPField hardConeGateW27
        ![mkEuc2W27 1 0, mkEuc2W27 0 1] ![mkEuc2W27 1 0, mkEuc2W27 0 1]
        ![mkEuc2W27 1 0, mkEuc2W27 0 1] (mkEuc2W27 1 0) = mkEuc2W27 1 0 := by
      unfold AnalyticalBasinMLP.basinMLPField
      rw [Fin.sum_univ_two]
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one, inner_mkEuc2W27, hardConeGateW27]
      norm_num
    have hfe1 : AnalyticalBasinMLP.basinMLPField hardConeGateW27
        ![mkEuc2W27 1 0, mkEuc2W27 0 1] ![mkEuc2W27 1 0, mkEuc2W27 0 1]
        ![mkEuc2W27 1 0, mkEuc2W27 0 1] (mkEuc2W27 0 1) = mkEuc2W27 0 1 := by
      unfold AnalyticalBasinMLP.basinMLPField
      rw [Fin.sum_univ_two]
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one, inner_mkEuc2W27, hardConeGateW27]
      norm_num
    have hclq : nllScore (dualProb (fun _ : Fin 2 => (1 : ℝ)) (fun _ => 1)
        (fun j => ((1 : ℝ) • (1 : Matrix (Fin 2) (Fin 2) ℝ)) 0 j)) 0 < Real.log 2 := by
      apply sparse_diagonal_clique_clears_log2 (V := 2) (by norm_num) _ 0
      norm_num
    exact ⟨hneq, hfe0, hfe1, hclq⟩

end DisjointCliqueRankSaturation

/-! ============================================================================
    SECTION 3 — NON-ABELIAN `GL(D)` GAUGE CHIRALITY, POLAR SEPARATION & CURVATURE
    ============================================================================ -/

section NonAbelianGLGaugeChirality

/-- Matrix Frobenius inner product `⟨A, B⟩_F = ∑_{i,j} A_{ij} B_{ij}`. -/
def frobInnerW27 {D : ℕ} (A B : Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  ∑ i : Fin D, ∑ j : Fin D, A i j * B i j

/-- Matrix squared Frobenius norm `‖A‖_F² = ⟨A, A⟩_F`. -/
def frobSqW27 {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  frobInnerW27 A A

/-- Symmetric parallel-transport part `symPart A = (1/2)(A + Aᵀ)`. -/
def symPartW27 {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  (1 / 2 : ℝ) • (A + Aᵀ)

/-- Skew-symmetric chiral gauge part `skewPart A = (1/2)(A - Aᵀ)`. -/
def skewPartW27 {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  (1 / 2 : ℝ) • (A - Aᵀ)

/-- Lie commutator `[A, B] = A B - B A`. -/
def commutatorW27 {D : ℕ} (A B : Matrix (Fin D) (Fin D) ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  A * B - B * A

/-- 2-step Yang–Mills / Ambrose–Singer curvature 2-form `F = A₁₂ - A₁ A₂`. -/
def curvature2FormW27 {D : ℕ} (A₁₂ A₁ A₂ : Matrix (Fin D) (Fin D) ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  A₁₂ - A₁ * A₂

/-- Bilinear gauge transport readout `uᵀ A v`. -/
def bilinFormW27 {D : ℕ} (u : Fin D → ℝ) (A : Matrix (Fin D) (Fin D) ℝ) (v : Fin D → ℝ) : ℝ :=
  dotProduct u (A.mulVec v)

lemma frobInnerW27_eq_trace {D : ℕ} (A B : Matrix (Fin D) (Fin D) ℝ) :
    frobInnerW27 A B = Matrix.trace (Aᵀ * B) := by
  unfold frobInnerW27
  simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.transpose_apply]
  rw [Finset.sum_comm]

lemma frobSqW27_conj_orth {D : ℕ} (Q A : Matrix (Fin D) (Fin D) ℝ)
    (hQ1 : Qᵀ * Q = 1) :
    frobSqW27 (Q * A * Qᵀ) = frobSqW27 A := by
  unfold frobSqW27
  rw [frobInnerW27_eq_trace, frobInnerW27_eq_trace]
  have htr : (Q * A * Qᵀ)ᵀ * (Q * A * Qᵀ) = Q * (Aᵀ * A) * Qᵀ := by
    rw [Matrix.transpose_mul, Matrix.transpose_mul, Matrix.transpose_transpose]
    calc
      Q * (Aᵀ * Qᵀ) * (Q * A * Qᵀ)
          = Q * Aᵀ * (Qᵀ * Q) * A * Qᵀ := by simp only [Matrix.mul_assoc]
      _ = Q * (Aᵀ * A) * Qᵀ := by rw [hQ1]; simp only [Matrix.mul_one, Matrix.mul_assoc]
  rw [htr, Matrix.trace_mul_cycle]
  calc
    Matrix.trace (Qᵀ * Q * (Aᵀ * A)) = Matrix.trace (1 * (Aᵀ * A)) := by rw [hQ1]
    _ = Matrix.trace (Aᵀ * A) := by rw [Matrix.one_mul]

lemma trace_conj_orth {D : ℕ} (Q A : Matrix (Fin D) (Fin D) ℝ) (hQ1 : Qᵀ * Q = 1) :
    Matrix.trace (Q * A * Qᵀ) = Matrix.trace A := by
  rw [Matrix.trace_mul_cycle, hQ1, Matrix.one_mul]

lemma skewPart_conj_orth {D : ℕ} (Q A : Matrix (Fin D) (Fin D) ℝ) :
    skewPartW27 (Q * A * Qᵀ) = Q * skewPartW27 A * Qᵀ := by
  unfold skewPartW27
  rw [Matrix.transpose_mul, Matrix.transpose_mul, Matrix.transpose_transpose,
    Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_sub, Matrix.sub_mul]
  simp only [Matrix.mul_assoc]

lemma commutator_conj_orth {D : ℕ} (Q A B : Matrix (Fin D) (Fin D) ℝ)
    (hQ1 : Qᵀ * Q = 1) :
    commutatorW27 (Q * A * Qᵀ) (Q * B * Qᵀ) = Q * commutatorW27 A B * Qᵀ := by
  unfold commutatorW27
  have h1 : Q * A * Qᵀ * (Q * B * Qᵀ) = Q * (A * B) * Qᵀ := by
    calc
      Q * A * Qᵀ * (Q * B * Qᵀ) = Q * A * (Qᵀ * Q) * B * Qᵀ := by simp only [Matrix.mul_assoc]
      _ = Q * (A * B) * Qᵀ := by rw [hQ1]; simp only [Matrix.mul_one, Matrix.mul_assoc]
  have h2 : Q * B * Qᵀ * (Q * A * Qᵀ) = Q * (B * A) * Qᵀ := by
    calc
      Q * B * Qᵀ * (Q * A * Qᵀ) = Q * B * (Qᵀ * Q) * A * Qᵀ := by simp only [Matrix.mul_assoc]
      _ = Q * (B * A) * Qᵀ := by rw [hQ1]; simp only [Matrix.mul_one, Matrix.mul_assoc]
  rw [h1, h2, Matrix.mul_sub, Matrix.sub_mul]

lemma curvature2Form_conj_orth {D : ℕ} (Q A₁₂ A₁ A₂ : Matrix (Fin D) (Fin D) ℝ)
    (hQ1 : Qᵀ * Q = 1) :
    curvature2FormW27 (Q * A₁₂ * Qᵀ) (Q * A₁ * Qᵀ) (Q * A₂ * Qᵀ) =
      Q * curvature2FormW27 A₁₂ A₁ A₂ * Qᵀ := by
  unfold curvature2FormW27
  have hprod : Q * A₁ * Qᵀ * (Q * A₂ * Qᵀ) = Q * (A₁ * A₂) * Qᵀ := by
    calc
      Q * A₁ * Qᵀ * (Q * A₂ * Qᵀ) = Q * A₁ * (Qᵀ * Q) * A₂ * Qᵀ := by simp only [Matrix.mul_assoc]
      _ = Q * (A₁ * A₂) * Qᵀ := by rw [hQ1]; simp only [Matrix.mul_one, Matrix.mul_assoc]
  rw [hprod, Matrix.mul_sub, Matrix.sub_mul]

lemma orth_preserves_dotProduct {D : ℕ} (R : Matrix (Fin D) (Fin D) ℝ)
    (hR : Rᵀ * R = 1) (x : Fin D → ℝ) :
    dotProduct (R.mulVec x) (R.mulVec x) = dotProduct x x := by
  rw [Matrix.dotProduct_mulVec, Matrix.vecMul_mulVec, hR, Matrix.vecMul_one]

lemma orth_nonannihilating {D : ℕ} (R : Matrix (Fin D) (Fin D) ℝ)
    (hR : Rᵀ * R = 1) {x : Fin D → ℝ} (hx : x ≠ 0) :
    R.mulVec x ≠ 0 := by
  intro h0
  have hdp := orth_preserves_dotProduct R hR x
  rw [h0, dotProduct_zero] at hdp
  have hsum0 : ∑ i : Fin D, x i * x i = 0 := hdp.symm
  apply hx
  funext i
  have hi : x i * x i = 0 := by
    have hle := Finset.single_le_sum (f := fun k => x k * x k)
      (fun k _ => mul_self_nonneg (x k)) (Finset.mem_univ i)
    linarith [mul_self_nonneg (x i)]
  exact mul_self_eq_zero.mp hi

lemma sym_skew_pythagoras {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ) :
    A = symPartW27 A + skewPartW27 A ∧
    (symPartW27 A)ᵀ = symPartW27 A ∧
    (skewPartW27 A)ᵀ = -skewPartW27 A ∧
    frobInnerW27 (symPartW27 A) (skewPartW27 A) = 0 ∧
    frobSqW27 A = frobSqW27 (symPartW27 A) + frobSqW27 (skewPartW27 A) := by
  have hadd : A = symPartW27 A + skewPartW27 A := by
    ext i j; simp [symPartW27, skewPartW27]; ring
  have hsymT : (symPartW27 A)ᵀ = symPartW27 A := by
    ext i j; simp [symPartW27]; ring
  have hskewT : (skewPartW27 A)ᵀ = -skewPartW27 A := by
    ext i j; simp [skewPartW27]; ring
  have horth : frobInnerW27 (symPartW27 A) (skewPartW27 A) = 0 := by
    unfold frobInnerW27
    have hswap :
        ∑ i : Fin D, ∑ j : Fin D, symPartW27 A i j * skewPartW27 A i j =
          -(∑ i : Fin D, ∑ j : Fin D, symPartW27 A i j * skewPartW27 A i j) := by
      calc
        ∑ i : Fin D, ∑ j : Fin D, symPartW27 A i j * skewPartW27 A i j
            = ∑ j : Fin D, ∑ i : Fin D, symPartW27 A i j * skewPartW27 A i j := Finset.sum_comm
        _ = ∑ j : Fin D, ∑ i : Fin D, symPartW27 A j i * (-skewPartW27 A j i) := by
            refine Finset.sum_congr rfl (fun j _ => Finset.sum_congr rfl (fun i _ => ?_))
            have hs : symPartW27 A i j = symPartW27 A j i := by
              simpa [Matrix.transpose_apply] using congr_fun (congr_fun hsymT j) i
            have hk : skewPartW27 A i j = -skewPartW27 A j i := by
              simpa [Matrix.transpose_apply] using congr_fun (congr_fun hskewT j) i
            rw [hs, hk]
        _ = -(∑ i : Fin D, ∑ j : Fin D, symPartW27 A i j * skewPartW27 A i j) := by
            simp only [mul_neg, Finset.sum_neg_distrib]
    linarith
  have hpyth : frobSqW27 A = frobSqW27 (symPartW27 A) + frobSqW27 (skewPartW27 A) := by
    unfold frobSqW27 frobInnerW27
    have hexp :
        ∑ i : Fin D, ∑ j : Fin D, A i j * A i j =
          (∑ i : Fin D, ∑ j : Fin D, symPartW27 A i j * symPartW27 A i j) +
          (∑ i : Fin D, ∑ j : Fin D, skewPartW27 A i j * skewPartW27 A i j) +
          2 * (∑ i : Fin D, ∑ j : Fin D, symPartW27 A i j * skewPartW27 A i j) := by
      simp only [Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => ?_))
      have hij : A i j = symPartW27 A i j + skewPartW27 A i j :=
        congr_fun (congr_fun hadd i) j
      rw [hij]; ring
    rw [hexp]
    unfold frobInnerW27 at horth
    linarith
  exact ⟨hadd, hsymT, hskewT, horth, hpyth⟩

lemma bilinForm_conj_orth {D : ℕ} (Q A : Matrix (Fin D) (Fin D) ℝ) (hQ1 : Qᵀ * Q = 1)
    (u v : Fin D → ℝ) :
    bilinFormW27 (Q.mulVec u) (Q * A * Qᵀ) (Q.mulVec v) = bilinFormW27 u A v := by
  unfold bilinFormW27
  have h1 : (Q * A * Qᵀ).mulVec (Q.mulVec v) = Q.mulVec (A.mulVec v) := by
    rw [Matrix.mulVec_mulVec]
    calc
      (Q * A * Qᵀ * Q).mulVec v = (Q * A * (Qᵀ * Q)).mulVec v := by simp only [Matrix.mul_assoc]
      _ = (Q * A).mulVec v := by rw [hQ1, Matrix.mul_one]
      _ = Q.mulVec (A.mulVec v) := (Matrix.mulVec_mulVec _ _ _).symm
  rw [h1, Matrix.dotProduct_mulVec, Matrix.vecMul_mulVec, hQ1, Matrix.vecMul_one]

/-- Concrete 2D reset projector `P_reset = !![1, 0; 0, 0]` and chiral skew gauge `J₂ = !![0, 1; -1, 0]`. -/
def pReset2W27 : Matrix (Fin 2) (Fin 2) ℝ := !![1, 0; 0, 0]
def jSkew2W27 : Matrix (Fin 2) (Fin 2) ℝ := !![0, 1; -1, 0]

/-- **Headline Theorem 3 (Wave 27 — Non-Abelian `GL(D)` Gauge Chirality, Polar Separation & Curvature, `.rooted`).** -/
theorem nonabelian_gl_gauge_chirality_polar_separation_and_curvature :
    -- (a) Pure O(D) non-annihilation vs. singular reset projector erasure
    (∀ (D : ℕ) (R : Matrix (Fin D) (Fin D) ℝ) (x : Fin D → ℝ),
      Rᵀ * R = 1 → x ≠ 0 → dotProduct (R.mulVec x) (R.mulVec x) = dotProduct x x ∧ R.mulVec x ≠ 0) ∧
    (pReset2W27 * pReset2W27 = pReset2W27 ∧
      pReset2W27.mulVec ![0, 1] = 0 ∧ pReset2W27.mulVec ![1, 0] = ![1, 0]) ∧
    -- (b) Exact Frobenius-orthogonal symmetric/skew split & transpose chirality law
    (∀ (D : ℕ) (A : Matrix (Fin D) (Fin D) ℝ) (u v : Fin D → ℝ),
      A = symPartW27 A + skewPartW27 A ∧
      frobInnerW27 (symPartW27 A) (skewPartW27 A) = 0 ∧
      frobSqW27 A = frobSqW27 (symPartW27 A) + frobSqW27 (skewPartW27 A) ∧
      (Aᵀ = A → bilinFormW27 u Aᵀ v = bilinFormW27 u A v) ∧
      (Aᵀ = -A → bilinFormW27 u Aᵀ v = -(bilinFormW27 u A v))) ∧
    -- (c) Exact O(D) conjugation invariance of trace, channel capacity, skew, commutator & 2-form curvature
    (∀ (D : ℕ) (Q A B A₁₂ : Matrix (Fin D) (Fin D) ℝ),
      Qᵀ * Q = 1 →
      Matrix.trace (Q * A * Qᵀ) = Matrix.trace A ∧
      frobSqW27 (Q * A * Qᵀ) = frobSqW27 A ∧
      frobSqW27 (skewPartW27 (Q * A * Qᵀ)) = frobSqW27 (skewPartW27 A) ∧
      frobSqW27 (commutatorW27 (Q * A * Qᵀ) (Q * B * Qᵀ)) = frobSqW27 (commutatorW27 A B) ∧
      frobSqW27 (curvature2FormW27 (Q * A₁₂ * Qᵀ) (Q * A * Qᵀ) (Q * B * Qᵀ)) =
        frobSqW27 (curvature2FormW27 A₁₂ A B)) ∧
    -- (d) Concrete D = 2 non-Abelian witness + upstream Spine loheRHS coupling (chiral dissipation vs
    --     exact symmetric copy tie freeze, O(D)-conjugation invariant!)
    (frobSqW27 (commutatorW27 pReset2W27 jSkew2W27) = 2 ∧
      bilinFormW27 ![1, 0] jSkew2W27 ![0, 1] = 1 ∧
      bilinFormW27 ![1, 0] jSkew2W27ᵀ ![0, 1] = -1 ∧
      ∀ (D : ℕ) (Q A_skew A_sym : Matrix (Fin D) (Fin D) ℝ) (u v : Fin D → ℝ) (r₁ r₂ : ℝ),
        Qᵀ * Q = 1 → A_skewᵀ = -A_skew → A_symᵀ = A_sym →
        0 < bilinFormW27 u A_skew v → 0 < r₁ → 0 < r₂ →
        let g_ch := bilinFormW27 u A_skew v
        let g_tr := bilinFormW27 u A_skewᵀ v
        let g_sy := bilinFormW27 u A_sym v
        -- Chiral operator strictly separates A vs A^T in loheRHS (re -> 1), O(D)-invariant
        (∀ τ : ℝ, twoOscAmpQuatW27 r₁ r₂
            (bilinFormW27 (Q.mulVec u) (Q * A_skew * Qᵀ) (Q.mulVec v))
            (bilinFormW27 (Q.mulVec u) (Q * A_skewᵀ * Qᵀ) (Q.mulVec v)) τ =
          twoOscAmpQuatW27 r₁ r₂ g_ch g_tr τ) ∧
        (∀ τ : ℝ, HasDerivAt (twoOscAmpQuatW27 r₁ r₂ g_ch g_tr)
          (loheRHS (twoOscAmpQuatW27 r₁ r₂ g_ch g_tr τ)
            (-diagDriveQuatW27 ![g_ch, g_tr, 0, 0] (twoOscAmpQuatW27 r₁ r₂ g_ch g_tr τ))) τ) ∧
        (∀ τ : ℝ, -(‖loheRHS (twoOscAmpQuatW27 r₁ r₂ g_ch g_tr τ)
          (-diagDriveQuatW27 ![g_ch, g_tr, 0, 0] (twoOscAmpQuatW27 r₁ r₂ g_ch g_tr τ))‖ ^ 2) < 0) ∧
        Tendsto (fun τ : ℝ => (twoOscAmpQuatW27 r₁ r₂ g_ch g_tr τ).re) atTop (nhds 1) ∧
        -- Symmetric copy operator freezes loheRHS = 0 identically between A and A^T
        (∀ τ : ℝ, loheRHS (twoOscAmpQuatW27 r₁ r₂ g_sy (bilinFormW27 u A_symᵀ v) τ)
          (-diagDriveQuatW27 ![g_sy, bilinFormW27 u A_symᵀ v, 0, 0]
            (twoOscAmpQuatW27 r₁ r₂ g_sy (bilinFormW27 u A_symᵀ v) τ)) = 0)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro D R x hR hx
    exact ⟨orth_preserves_dotProduct R hR x, orth_nonannihilating R hR hx⟩
  · refine ⟨?_, ?_, ?_⟩
    · ext i j; fin_cases i <;> fin_cases j <;> simp [pReset2W27, Matrix.mul_apply, Fin.sum_univ_two]
    · ext i; fin_cases i <;> simp [pReset2W27, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
    · ext i; fin_cases i <;> simp [pReset2W27, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  · intro D A u v
    have hss := sym_skew_pythagoras A
    refine ⟨hss.1, hss.2.2.2.1, hss.2.2.2.2, ?_, ?_⟩
    · intro hsym; rw [hsym]
    · intro hskew
      unfold bilinFormW27
      rw [hskew, Matrix.neg_mulVec, dotProduct_neg]
  · intro D Q A B A₁₂ hQ1
    refine ⟨trace_conj_orth Q A hQ1, frobSqW27_conj_orth Q A hQ1, ?_, ?_, ?_⟩
    · rw [skewPart_conj_orth, frobSqW27_conj_orth Q _ hQ1]
    · rw [commutator_conj_orth Q A B hQ1, frobSqW27_conj_orth Q _ hQ1]
    · rw [curvature2Form_conj_orth Q A₁₂ A B hQ1, frobSqW27_conj_orth Q _ hQ1]
  · have hcomm2 : frobSqW27 (commutatorW27 pReset2W27 jSkew2W27) = 2 := by
      unfold frobSqW27 frobInnerW27 commutatorW27
      simp only [Fin.sum_univ_two, Matrix.sub_apply, Matrix.mul_apply, pReset2W27, jSkew2W27]
      norm_num
    have hch1 : bilinFormW27 ![1, 0] jSkew2W27 ![0, 1] = 1 := by
      unfold bilinFormW27
      simp [jSkew2W27, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
    have hchm1 : bilinFormW27 ![1, 0] jSkew2W27ᵀ ![0, 1] = -1 := by
      unfold bilinFormW27
      simp [jSkew2W27, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
    refine ⟨hcomm2, hch1, hchm1, ?_⟩
    intro D Q A_skew A_sym u v r₁ r₂ hQ1 hskew hsym hpos hr₁ hr₂
    dsimp only
    have htr_eq : bilinFormW27 u A_skewᵀ v = -(bilinFormW27 u A_skew v) := by
      unfold bilinFormW27; rw [hskew, Matrix.neg_mulVec, dotProduct_neg]
    have hgt : bilinFormW27 u A_skewᵀ v < bilinFormW27 u A_skew v := by linarith
    have hpack := twoOsc_core_w27 hr₁ hr₂ (bilinFormW27 u A_skew v) (bilinFormW27 u A_skewᵀ v)
    have hsym_eq : bilinFormW27 u A_symᵀ v = bilinFormW27 u A_sym v := by rw [hsym]
    have hfreeze := FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.twoOsc_tie_freeze
      hr₁ hr₂ (bilinFormW27 u A_sym v)
    refine ⟨fun τ => ?_, hpack.ode, hpack.gt_diss hgt, hpack.gt_re_lim hgt, ?_⟩
    · rw [bilinForm_conj_orth Q A_skew hQ1 u v, bilinForm_conj_orth Q A_skewᵀ hQ1 u v]
    · intro τ
      rw [hsym_eq]
      exact hfreeze.2.1 τ

end NonAbelianGLGaugeChirality

/-! ============================================================================
    SECTION 4 — DENSE SUPERPOSITION CAPACITY WALL VS. SPARSE NPD & HODGE FLOW
    ============================================================================ -/

section SparseNPDCapacityAndHodgeFlow

/-- Dense linear-superposition outer-product readout `∑ i, ⟨k_i, q⟩ • v_i`. -/
def denseReadoutW27 {D K : ℕ} (k v : Fin K → EuclideanSpace ℝ (Fin D))
    (q : EuclideanSpace ℝ (Fin D)) : EuclideanSpace ℝ (Fin D) :=
  ∑ i : Fin K, (inner ℝ (k i) q) • v i

/-- Sparse threshold-gated NPD readout `(1 / (1 - τ)) • ∑ i, max 0 (⟨k_i, q⟩ - τ) • v_i`. -/
def sparseNPDReadoutW27 {D K : ℕ} (τ : ℝ) (k v : Fin K → EuclideanSpace ℝ (Fin D))
    (q : EuclideanSpace ℝ (Fin D)) : EuclideanSpace ℝ (Fin D) :=
  (1 / (1 - τ)) • ∑ i : Fin K, (max 0 (inner ℝ (k i) q - τ)) • v i

lemma denseReadout_isometry {D K : ℕ}
    (Q : EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D))
    (k v : Fin K → EuclideanSpace ℝ (Fin D)) (q : EuclideanSpace ℝ (Fin D)) :
    denseReadoutW27 (fun i => Q (k i)) (fun i => Q (v i)) (Q q) =
      Q (denseReadoutW27 k v q) := by
  unfold denseReadoutW27
  rw [map_sum]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [Q.inner_map_map, map_smul]

lemma sparseNPDReadout_isometry {D K : ℕ}
    (Q : EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D))
    (τ : ℝ) (k v : Fin K → EuclideanSpace ℝ (Fin D)) (q : EuclideanSpace ℝ (Fin D)) :
    sparseNPDReadoutW27 τ (fun i => Q (k i)) (fun i => Q (v i)) (Q q) =
      Q (sparseNPDReadoutW27 τ k v q) := by
  unfold sparseNPDReadoutW27
  rw [map_smul, map_sum]
  congr 1
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [Q.inner_map_map, map_smul]

lemma denseReadout_signal_plus_crosstalk {D K : ℕ}
    (k v : Fin K → EuclideanSpace ℝ (Fin D)) {j : Fin K} (hj : ‖k j‖ = 1) :
    denseReadoutW27 k v (k j) =
      v j + ∑ i ∈ Finset.univ.erase j, (inner ℝ (k i) (k j)) • v i := by
  unfold denseReadoutW27
  rw [← Finset.add_sum_erase Finset.univ (fun i => (inner ℝ (k i) (k j)) • v i) (Finset.mem_univ j)]
  have h1 : inner ℝ (k j) (k j) = 1 := by
    rw [real_inner_self_eq_norm_sq, hj]; norm_num
  rw [h1, one_smul]

lemma sparseNPDReadout_exact_recovery {D K : ℕ} {τ : ℝ} (hτ : τ < 1)
    (k v : Fin K → EuclideanSpace ℝ (Fin D)) {j : Fin K}
    (hj : ‖k j‖ = 1) (hsep : ∀ i : Fin K, i ≠ j → inner ℝ (k i) (k j) ≤ τ) :
    sparseNPDReadoutW27 τ k v (k j) = v j := by
  unfold sparseNPDReadoutW27
  rw [← Finset.add_sum_erase Finset.univ
    (fun i => (max 0 (inner ℝ (k i) (k j) - τ)) • v i) (Finset.mem_univ j)]
  have htail : ∑ i ∈ Finset.univ.erase j, (max 0 (inner ℝ (k i) (k j) - τ)) • v i = 0 := by
    refine Finset.sum_eq_zero (fun i hi => ?_)
    have hne : i ≠ j := Finset.ne_of_mem_erase hi
    have hle : inner ℝ (k i) (k j) - τ ≤ 0 := sub_nonpos.mpr (hsep i hne)
    rw [max_eq_left hle, zero_smul]
  rw [htail, add_zero]
  have h1 : inner ℝ (k j) (k j) = 1 := by
    rw [real_inner_self_eq_norm_sq, hj]; norm_num
  have hpos : 0 < 1 - τ := sub_pos.mpr hτ
  rw [h1, max_eq_right hpos.le, smul_smul, one_div_mul_cancel hpos.ne', one_smul]

lemma hodge_skew_conservation {D : ℕ} (J : Matrix (Fin D) (Fin D) ℝ) (hJ : Jᵀ = -J)
    (x y : Fin D → ℝ) :
    bilinFormW27 x J x = 0 ∧ bilinFormW27 x J y = -(bilinFormW27 y J x) := by
  have hanti : ∀ a b : Fin D → ℝ, bilinFormW27 a J b = -(bilinFormW27 b J a) := by
    intro a b
    unfold bilinFormW27
    calc
      dotProduct a (J.mulVec b) = dotProduct (Jᵀ.mulVec a) b := by
        rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose]
      _ = dotProduct ((-J).mulVec a) b := by rw [hJ]
      _ = -(dotProduct b (J.mulVec a)) := by
        rw [Matrix.neg_mulVec, neg_dotProduct, dotProduct_comm]
  exact ⟨by have h := hanti x x; linarith, hanti x y⟩

/-- Rational Pythagorean-triple `D = 2, K = 3` witness keys: `k_0 = (1, 0)`, `k_1 = k_2 = (3/5, 4/5)`
(`‖k_i‖ = 1`, `⟨k_i, k_0⟩ = 3/5`, so dense rival = `2 * (3/5) = 6/5 > 1` while sparse `τ = 3/4` recovers `1 > 0`). -/
def kWitNPD : Fin 3 → EuclideanSpace ℝ (Fin 2) :=
  ![mkEuc2W27 1 0, mkEuc2W27 (3 / 5) (4 / 5), mkEuc2W27 (3 / 5) (4 / 5)]

def vWitNPD : Fin 3 → EuclideanSpace ℝ (Fin 2) :=
  ![mkEuc2W27 1 0, mkEuc2W27 0 1, mkEuc2W27 0 1]

/-- **Headline Theorem 4 (Wave 27 — Dense Superposition Interference Wall vs. Sparse NPD Capacity & Hodge Flow, `.rooted`).** -/
theorem dense_superposition_interference_wall_vs_sparse_npd_capacity :
    -- (a) Exact dense superposition signal + crosstalk wall & sparse NPD zero-interference recovery
    (∀ (D K : ℕ) (k v : Fin K → EuclideanSpace ℝ (Fin D))
      (u_sig u_riv : EuclideanSpace ℝ (Fin D)) (j : Fin K) (ρ τ : ℝ),
      ‖k j‖ = 1 → ‖u_sig‖ = 1 → ‖u_riv‖ = 1 → inner ℝ u_sig u_riv = 0 →
      v j = u_sig → (∀ i, i ≠ j → v i = u_riv ∧ inner ℝ (k i) (k j) = ρ) →
      ρ ≤ τ → τ < 1 →
      -- Dense superposition scores: signal = 1, rival = (K - 1) * ρ
      inner ℝ (denseReadoutW27 k v (k j)) u_sig = 1 ∧
      inner ℝ (denseReadoutW27 k v (k j)) u_riv = ((K - 1 : ℕ) : ℝ) * ρ ∧
      -- Sparse NPD exact zero-crosstalk recovery for arbitrary K: signal = 1, rival = 0
      sparseNPDReadoutW27 τ k v (k j) = u_sig ∧
      inner ℝ (sparseNPDReadoutW27 τ k v (k j)) u_sig = 1 ∧
      inner ℝ (sparseNPDReadoutW27 τ k v (k j)) u_riv = 0) ∧
    -- (b) Exact skew-symmetric Hodge discourse-flow conservation & O(D) conjugation equivariance
    (∀ (D : ℕ) (Q J : Matrix (Fin D) (Fin D) ℝ) (x y : Fin D → ℝ),
      Jᵀ = -J → Qᵀ * Q = 1 →
      bilinFormW27 x J x = 0 ∧
      bilinFormW27 x J y = -(bilinFormW27 y J x) ∧
      (Q * J * Qᵀ)ᵀ = -(Q * J * Qᵀ) ∧
      bilinFormW27 (Q.mulVec x) (Q * J * Qᵀ) (Q.mulVec y) = bilinFormW27 x J y) ∧
    -- (c) Upstream Spine loheRHS coupling: Sparse NPD selects true signal (re -> 1, O(D)-invariant)
    --     whereas Dense Superposition flips to the rival (imI -> 1) once 1 < (K - 1) * ρ
    (∀ (D K : ℕ) (Q : EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D))
      (k v : Fin K → EuclideanSpace ℝ (Fin D))
      (u_sig u_riv : EuclideanSpace ℝ (Fin D)) (j : Fin K) (ρ τ r₁ r₂ : ℝ),
      ‖k j‖ = 1 → ‖u_sig‖ = 1 → ‖u_riv‖ = 1 → inner ℝ u_sig u_riv = 0 →
      v j = u_sig → (∀ i, i ≠ j → v i = u_riv ∧ inner ℝ (k i) (k j) = ρ) →
      ρ ≤ τ → τ < 1 → 1 < ((K - 1 : ℕ) : ℝ) * ρ → 0 < r₁ → 0 < r₂ →
      let s_npd := inner ℝ (sparseNPDReadoutW27 τ k v (k j)) u_sig
      let r_npd := inner ℝ (sparseNPDReadoutW27 τ k v (k j)) u_riv
      let s_den := inner ℝ (denseReadoutW27 k v (k j)) u_sig
      let r_den := inner ℝ (denseReadoutW27 k v (k j)) u_riv
      -- O(D) invariance of Sparse NPD trajectory
      (∀ t : ℝ, twoOscAmpQuatW27 r₁ r₂
          (inner ℝ (sparseNPDReadoutW27 τ (fun i => Q (k i)) (fun i => Q (v i)) (Q (k j))) (Q u_sig))
          (inner ℝ (sparseNPDReadoutW27 τ (fun i => Q (k i)) (fun i => Q (v i)) (Q (k j))) (Q u_riv)) t =
        twoOscAmpQuatW27 r₁ r₂ s_npd r_npd t) ∧
      -- Sparse NPD wins true signal (re -> 1)
      (∀ t : ℝ, HasDerivAt (twoOscAmpQuatW27 r₁ r₂ s_npd r_npd)
        (loheRHS (twoOscAmpQuatW27 r₁ r₂ s_npd r_npd t)
          (-diagDriveQuatW27 ![s_npd, r_npd, 0, 0] (twoOscAmpQuatW27 r₁ r₂ s_npd r_npd t))) t) ∧
      (∀ t : ℝ, -(‖loheRHS (twoOscAmpQuatW27 r₁ r₂ s_npd r_npd t)
        (-diagDriveQuatW27 ![s_npd, r_npd, 0, 0] (twoOscAmpQuatW27 r₁ r₂ s_npd r_npd t))‖ ^ 2) < 0) ∧
      Tendsto (fun t : ℝ => (twoOscAmpQuatW27 r₁ r₂ s_npd r_npd t).re) atTop (nhds 1) ∧
      -- Dense Superposition collapses to rival (imI -> 1)
      (∀ t : ℝ, -(‖loheRHS (twoOscAmpQuatW27 r₁ r₂ s_den r_den t)
        (-diagDriveQuatW27 ![s_den, r_den, 0, 0] (twoOscAmpQuatW27 r₁ r₂ s_den r_den t))‖ ^ 2) < 0) ∧
      Tendsto (fun t : ℝ => (twoOscAmpQuatW27 r₁ r₂ s_den r_den t).imI) atTop (nhds 1)) ∧
    -- (d) Concrete rational D = 2, K = 3 witness (dense rival 6/5 > 1 vs sparse NPD exact 1 > 0)
    (inner ℝ (denseReadoutW27 kWitNPD vWitNPD (kWitNPD 0)) (mkEuc2W27 1 0) = 1 ∧
      inner ℝ (denseReadoutW27 kWitNPD vWitNPD (kWitNPD 0)) (mkEuc2W27 0 1) = (6 / 5 : ℝ) ∧
      sparseNPDReadoutW27 (3 / 4 : ℝ) kWitNPD vWitNPD (kWitNPD 0) = mkEuc2W27 1 0) := by
  have hcore :
      ∀ (D K : ℕ) (k v : Fin K → EuclideanSpace ℝ (Fin D))
        (u_sig u_riv : EuclideanSpace ℝ (Fin D)) (j : Fin K) (ρ τ : ℝ),
        ‖k j‖ = 1 → ‖u_sig‖ = 1 → ‖u_riv‖ = 1 → inner ℝ u_sig u_riv = 0 →
        v j = u_sig → (∀ i, i ≠ j → v i = u_riv ∧ inner ℝ (k i) (k j) = ρ) →
        ρ ≤ τ → τ < 1 →
        inner ℝ (denseReadoutW27 k v (k j)) u_sig = 1 ∧
        inner ℝ (denseReadoutW27 k v (k j)) u_riv = ((K - 1 : ℕ) : ℝ) * ρ ∧
        sparseNPDReadoutW27 τ k v (k j) = u_sig ∧
        inner ℝ (sparseNPDReadoutW27 τ k v (k j)) u_sig = 1 ∧
        inner ℝ (sparseNPDReadoutW27 τ k v (k j)) u_riv = 0 := by
    intro D K k v u_sig u_riv j ρ τ hkj hsig hriv horth hvj hdist hρτ hτ
    have hsplit := denseReadout_signal_plus_crosstalk k v hkj
    have hsig_sq : inner ℝ u_sig u_sig = 1 := by rw [real_inner_self_eq_norm_sq, hsig]; norm_num
    have hriv_sq : inner ℝ u_riv u_riv = 1 := by rw [real_inner_self_eq_norm_sq, hriv]; norm_num
    have horth_rev : inner ℝ u_riv u_sig = 0 := by rw [real_inner_comm]; exact horth
    have hden_sig : inner ℝ (denseReadoutW27 k v (k j)) u_sig = 1 := by
      rw [hsplit, hvj, inner_add_left, hsig_sq, sum_inner]
      have hz : ∑ i ∈ Finset.univ.erase j, inner ℝ (inner ℝ (k i) (k j) • v i) u_sig = 0 := by
        refine Finset.sum_eq_zero (fun i hi => ?_)
        have hne : i ≠ j := Finset.ne_of_mem_erase hi
        rw [inner_smul_left, (hdist i hne).1, horth_rev, mul_zero]
      rw [hz, add_zero]
    have hden_riv : inner ℝ (denseReadoutW27 k v (k j)) u_riv = ((K - 1 : ℕ) : ℝ) * ρ := by
      rw [hsplit, hvj, inner_add_left, horth, zero_add, sum_inner]
      have hconst : ∀ i ∈ Finset.univ.erase j,
          inner ℝ (inner ℝ (k i) (k j) • v i) u_riv = ρ := by
        intro i hi
        have hne : i ≠ j := Finset.ne_of_mem_erase hi
        rw [inner_smul_left, (hdist i hne).1, (hdist i hne).2, hriv_sq]
        simp
      rw [Finset.sum_congr rfl hconst, Finset.sum_const,
        Finset.card_erase_of_mem (Finset.mem_univ j), Finset.card_univ, Fintype.card_fin,
        nsmul_eq_mul]
    have hsp : sparseNPDReadoutW27 τ k v (k j) = u_sig := by
      rw [sparseNPDReadout_exact_recovery hτ k v hkj (fun i hne => by rw [(hdist i hne).2]; exact hρτ), hvj]
    exact ⟨hden_sig, hden_riv, hsp, by rw [hsp, hsig_sq], by rw [hsp, horth]⟩
  refine ⟨hcore, ?_, ?_, ?_⟩
  · intro D Q J x y hJ hQ1
    have hc := hodge_skew_conservation J hJ x y
    have hconj_skew : (Q * J * Qᵀ)ᵀ = -(Q * J * Qᵀ) := by
      rw [Matrix.transpose_mul, Matrix.transpose_mul, Matrix.transpose_transpose, hJ]
      simp [Matrix.mul_assoc]
    exact ⟨hc.1, hc.2, hconj_skew, bilinForm_conj_orth Q J hQ1 x y⟩
  · intro D K Q k v u_sig u_riv j ρ τ r₁ r₂ hkj hsig hriv horth hvj hdist hρτ hτ hwall hr₁ hr₂
    dsimp only
    obtain ⟨hds, hdr, _, hss, hsr⟩ := hcore D K k v u_sig u_riv j ρ τ hkj hsig hriv horth hvj hdist hρτ hτ
    have hgt_npd : inner ℝ (sparseNPDReadoutW27 τ k v (k j)) u_riv <
        inner ℝ (sparseNPDReadoutW27 τ k v (k j)) u_sig := by rw [hss, hsr]; norm_num
    have hlt_den : inner ℝ (denseReadoutW27 k v (k j)) u_sig <
        inner ℝ (denseReadoutW27 k v (k j)) u_riv := by rw [hds, hdr]; exact hwall
    have hpack_npd := twoOsc_core_w27 hr₁ hr₂
      (inner ℝ (sparseNPDReadoutW27 τ k v (k j)) u_sig)
      (inner ℝ (sparseNPDReadoutW27 τ k v (k j)) u_riv)
    have hpack_den := twoOsc_core_w27 hr₁ hr₂
      (inner ℝ (denseReadoutW27 k v (k j)) u_sig)
      (inner ℝ (denseReadoutW27 k v (k j)) u_riv)
    refine ⟨fun t => ?_, hpack_npd.ode, hpack_npd.gt_diss hgt_npd, hpack_npd.gt_re_lim hgt_npd,
      hpack_den.lt_diss hlt_den, hpack_den.lt_im_lim hlt_den⟩
    rw [sparseNPDReadout_isometry Q τ k v (k j), Q.inner_map_map, Q.inner_map_map]
  · have hkj : ‖kWitNPD 0‖ = 1 := norm_mkEuc2W27_eq_one (by norm_num)
    have hsig : ‖mkEuc2W27 1 0‖ = 1 := norm_mkEuc2W27_eq_one (by norm_num)
    have hriv : ‖mkEuc2W27 0 1‖ = 1 := norm_mkEuc2W27_eq_one (by norm_num)
    have horth : inner ℝ (mkEuc2W27 1 0) (mkEuc2W27 0 1) = 0 := by rw [inner_mkEuc2W27]; norm_num
    have hdist : ∀ i : Fin 3, i ≠ 0 →
        vWitNPD i = mkEuc2W27 0 1 ∧ inner ℝ (kWitNPD i) (kWitNPD 0) = (3 / 5 : ℝ) := by
      intro i hi
      fin_cases i
      · exact False.elim (hi rfl)
      · exact ⟨rfl, by change inner ℝ (mkEuc2W27 (3/5) (4/5)) (mkEuc2W27 1 0) = 3/5; rw [inner_mkEuc2W27]; norm_num⟩
      · exact ⟨rfl, by change inner ℝ (mkEuc2W27 (3/5) (4/5)) (mkEuc2W27 1 0) = 3/5; rw [inner_mkEuc2W27]; norm_num⟩
    obtain ⟨h1, h2, h3, _, _⟩ := hcore 2 3 kWitNPD vWitNPD (mkEuc2W27 1 0) (mkEuc2W27 0 1)
      0 (3 / 5) (3 / 4) hkj hsig hriv horth rfl hdist (by norm_num) (by norm_num)
    refine ⟨h1, ?_, h3⟩
    rw [h2]; norm_num

end SparseNPDCapacityAndHodgeFlow

end

/-! ============================================================================
    REGISTERED RUNG-0 NODES (4 KERNEL-CHECKED `NodeMeta` THEOREMS — ALL `.rooted`)
    ============================================================================ -/

def node_dualistic_amari_support_exclusion_and_multiplicative_dominance : NodeMeta :=
  { decl := ``dualistic_amari_support_exclusion_and_multiplicative_dominance,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-bridge: dualistic_nll_to_lohe_drive (scalar drive injection of -NLL under Dualistic m x e vs. pure e-flat and pure m-flat into twoOscAmpQuat / loheRHS)"],
    title := "DUALISTIC AMARI (m-FLAT x e-FLAT) SUPPORT EXCLUSION & MULTIPLICATIVE DOMINANCE LAW (COUPLED VIA SCALAR DRIVE INJECTION INTO loheRHS / twoOscAmpQuat) - proves: (a) pure e-flat Boltzmann softmax never zeros out forbidden tokens and leaks at least (p_1 v_forb / sum p_1) * exp(-2 M) > 0 under bounded logits |E v| <= M; (b) m-flat support masking r v_forb = 0 gives exact zero forbidden probability and strict cross-entropy improvement over pure e-flat; (c) whenever a forbidden token is masked and an e-flat cue favors v_tgt over a supported rival v_riv, Dualistic m x e strictly beats BOTH pure e-flat (r = 1) AND pure m-flat (E = 0) in exact NLL; and (d) exact O(D) invariance of inner-product Dualistic probabilities, upstream loheRHS dissipation (re -> 1) against both single geometries, and a concrete V = 3 witness",
    paper := "DualisticAmariGaugeAndRankSaturationLaws.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; TimeAsDepthAndAdaptiveSettling.lean; BridgeLohe.lean; UnifiedOrganIntegrationAndGroundingLaws.lean" }

def node_disjoint_clique_rank_saturation_and_local_basin_rank_lift : NodeMeta :=
  { decl := ``disjoint_clique_rank_saturation_and_local_basin_rank_lift,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-bridge: clique_nll_to_lohe_drive (scalar drive injection of sparse-clique -NLL vs. -log 2 rank-collision floor into twoOscAmpQuat / loheRHS; directly composes Module 14 AnalyticalBasinMLPAndTriadEP.basinMLPField)"],
    title := "DISJOINT-CLIQUE BILINEAR SOFTMAX RANK SATURATION WALL & ANALYTICAL LOCAL-BASIN / SPARSE RANK LIFT (COUPLED INTO loheRHS & MODULE 14 basinMLPField) - proves: (a) for any bilinear factorization U * W^T with inner dimension D < V, there exists nonzero c with U^T c = 0 forcing sum_i c_i (U * W^T)_{i,j} = 0 for every target j and proving U * W^T != alpha * I_V for all alpha != 0; (b) any rank-colliding rows U i_1 = U i_2 produce identical Boltzmann distributions and suffer an irreducible average NLL >= log 2 floor on disjoint targets j_1 != j_2; (c) sparse diagonal clique conductance clears log 2 for all s > log(V - 1) and Module 14 hard-cone basinMLPField recovers exact orthogonal clique targets, coupled into loheRHS with strict dissipation and re -> 1; and (d) concrete V = 2, D = 1 witness",
    paper := "DualisticAmariGaugeAndRankSaturationLaws.lean; AnalyticalBasinMLPAndTriadEP.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; TimeAsDepthAndAdaptiveSettling.lean; BridgeLohe.lean; UnifiedOrganIntegrationAndGroundingLaws.lean" }

def node_nonabelian_gl_gauge_chirality_polar_separation_and_curvature : NodeMeta :=
  { decl := ``nonabelian_gl_gauge_chirality_polar_separation_and_curvature,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-bridge: gauge_bilin_to_lohe_drive (scalar drive injection of chiral u^T A v vs. transposed u^T A^T v into twoOscAmpQuat / loheRHS)"],
    title := "NON-ABELIAN GL(D) GAUGE CHIRALITY, POLAR O(D) SEPARATION & YANG-MILLS CURVATURE 2-FORM INVARIANCE (COUPLED INTO loheRHS) - proves: (a) orthogonal matrices R in O(D) preserve Euclidean norm and can never annihilate any nonzero state, whereas singular idempotent reset projectors annihilate stale states while preserving live states; (b) exact Frobenius-orthogonal symmetric/skew split A = symPart A + skewPart A with Pythagorean identity ||A||_F^2 = ||sym||_F^2 + ||skew||_F^2, where transpose reversal leaves symmetric parallel-transport / copy operators invariant while flipping the exact sign on chiral skew operators; (c) exact O(D) conjugation invariance of trace copy-alignment, Frobenius channel capacity, skew energy, non-Abelian commutator norm ||[A, B]||_F^2, and 2-step curvature 2-form ||A_12 - A_1 A_2||_F^2; and (d) concrete D = 2 non-Abelian witness (||[P_reset, J_2]||_F^2 = 2) with O(D)-invariant loheRHS chiral dissipation (re -> 1) vs. exact symmetric tie freeze (loheRHS = 0)",
    paper := "DualisticAmariGaugeAndRankSaturationLaws.lean; FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; TimeAsDepthAndAdaptiveSettling.lean; BridgeLohe.lean; UnifiedOrganIntegrationAndGroundingLaws.lean" }

def node_dense_superposition_interference_wall_vs_sparse_npd_capacity : NodeMeta :=
  { decl := ``dense_superposition_interference_wall_vs_sparse_npd_capacity,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-bridge: npd_vs_dense_margin_to_lohe_drive (scalar drive injection of Sparse NPD vs. Dense Superposition signal/rival alignments into twoOscAmpQuat / loheRHS)"],
    title := "DENSE SUPERPOSITION INTERFERENCE CAPACITY WALL VS. SPARSE THRESHOLD-GATED NPD ZERO-CROSSTALK RECOVERY & HODGE SKEW-FLOW CONSERVATION (COUPLED INTO loheRHS) - proves: (a) dense linear superposition of K episodes with K - 1 orthogonal-rival distractors at overlap rho > 0 yields signal 1 and rival crosstalk (K - 1) * rho (overwhelming signal whenever 1 < (K - 1) * rho), whereas sparse threshold-gated NPD with rho <= tau < 1 recovers exact v_j with zero crosstalk for arbitrary K; (b) skew-symmetric Hodge discourse-flow operators J^T = -J satisfy exact zero self-energy x^T J x = 0, antisymmetric circulation x^T J y = -y^T J x, and O(D) conjugation equivariance; (c) upstream loheRHS coupling drives O(D)-invariant Sparse NPD target win (re -> 1) vs. Dense Superposition rival takeover (imI -> 1); and (d) concrete rational Pythagorean-triple D = 2, K = 3 witness (dense rival 6/5 > 1 vs. sparse NPD exact 1 > 0)",
    paper := "DualisticAmariGaugeAndRankSaturationLaws.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; TimeAsDepthAndAdaptiveSettling.lean; BridgeLohe.lean; UnifiedOrganIntegrationAndGroundingLaws.lean" }

end Foundation.Rung0.DualisticAmariGaugeAndRankSaturationLaws
