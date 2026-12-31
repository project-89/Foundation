/-
Rung 0 (substrate) — PERSISTENT MEMORY REVISION LOOKUP, TWO-MENTION CO-MENTION
DISAMBIGUATION, AND LIVING CLR COOLING-ISOLATION LAWS.

Formally proves BOTH observed failure modes of `coherence-llm` `v1.5` (Phase B4)
and BOTH pure-geometry fixes of `v1.5.1`, directly coupled to the living `CLR`
drift `Foundation.Rung0.clrDrift` (`dK/dt ≠ 0`):

  1. **Failure Theorem 1 (`coarse_centroid_dilution_and_two_mention_unicity_failure`):**
     - (a) Coarse block-centroid averaging dilutes an `m`-token target phrase inside
           a `B`-token cold block by `m / B`, so any uniform distractor block with
           per-token drift `δ ∈ ((m / B) * α, α)` strictly outranks the exact target
           block (`centroidScore b' > centroidScore b*`), even though the target's
           exact token-level peak `α` strictly dominates `δ`. When `K ≥ M_coarse` such
           distractors exist, the target is evicted from the coarse top-`M_coarse` pool.
     - (b) For any nonnegative block energy profile where two distinct mentions
           `b₁ ≠ b₂` tie at the global maximum `E > 0`, unicity sharpness
           `sh = (E - E) / (E + ε) = 0`, collapsing unicity weight `sh^4 = 0` and
           unicity energy `u(b₁) = u(b₂) = 0` identically.

  2. **Failure Theorem 2 (`symmetric_rare_subsumption_deadlock_and_indistinguishability_failure`):**
     - (a) Under strict pairwise rare-set non-subsumption (`∀ b ≠ c, ¬(M c ⊆ M b)`),
           any genuine two-mention entity with `M b₁ = M b₂ = R ≠ ∅` deadlocks and
           rejects BOTH mentions (`¬ passesV15 M b₁ ∧ ¬ passesV15 M b₂`). More generally,
           whenever `M b₁ ⊆ M b₂` (`b₁ ≠ b₂`), `b₁` is rejected.
     - (b) Any decision functional depending solely on the probe-matched rare-set
           profile `M : Fin N → Finset U` cannot distinguish two mentions of the same
           entity from two distinct entities sharing a generic template with the same
           matched rare-set profile (`F M = F M'`).

  3. **Success Theorem 3 (`fine_grained_token_and_basin_recovery_law`):**
     - (a) Exact token-level max scoring over block keys eliminates `1/B` dilution
           (`tokenMaxScore q b* = α > δ = tokenMaxScore q b'`) for EVERY `B ≥ 2` and
           `1 ≤ m < B`, and any union candidate pool containing the exact rare-pair
           hit set retains `b*` regardless of distractor count `K`.
     - (b) On any `N ≥ 9` archive where a two-mention entity produces uniform excess
           `x > 0` on two blocks `b₁ ≠ b₂` and `0` elsewhere, the squared-excess
           Participation Ratio equals `PR = 2 < N / 4` identically, yielding strictly
           positive basin concentration `1 - 8 / N > 0` and strictly positive basin
           energy `(1 - 8 / N) * x^2 > 0` on BOTH mentions vs `0` on all background blocks.

  4. **Success Theorem 4 (`coupling_purity_disambiguation_and_immunity_law`):**
     - Defines the Cross-Block Coupling Purity
         `π(c, b; P) = |S_in| / (|S_in| + |S_out|)`
       where `S_in = (R c ∩ R b) ∩ P` (probe-matched shared rare tokens) and
       `S_out = (R c ∩ R b) \ P` (outside-probe boilerplate/template overlap), and
       the Purity-Gated Law rejecting `c` iff some `b ≠ c` subsumes `R c ∩ P` with
       twin-template purity `π(c, b; P) < τ`.
     - Proves:
       (a) exact partition `|S_in| + |S_out| = |R c ∩ R b|`, `0 ≤ π ≤ 1`, and
           `π = 1 ↔ S_in.Nonempty ∧ S_out = ∅`;
       (b) strict two-mention same-entity recovery (when `S_out(b₁, b₂) = ∅`,
           `π = 1 ≥ τ`, breaking the mutual-subsumption deadlock on BOTH mentions);
       (c) strict twin-template rejection (whenever `(1 - τ) * |S_in| < τ * |S_out|`,
           `π < τ` and candidate `b₁` is rejected — preserving unrelated-revision
           zero-damage immunity and absent-entity rejection);
       (d) strict absent-entity rejection (`R c ∩ P = ∅ → ¬ PassesPurityLaw`);
       (e) direct living `CLR` cooling-isolation bridge via `Foundation.Rung0.clrDrift`:
           rejected unrelated blocks at fixed-point alignment have `clrDrift = 0`
           (zero collateral cooling), while confirmed contradicted blocks with `c = 0`
           satisfy `clrDrift η r 0 K = -(2 * η * K / r) < 0` and strict discrete Euler
           cooling `0 < K' < K`.

  5. **Concrete Non-Vacuity Witness (`persistent_memory_v151_concrete_nonvacuity_witness`):**
     - Discharges every hypothesis of Theorems 1–4 with explicit finite witnesses
       matching the empirical `v1.5` / `v1.5.1` parameters (`B = 32, m = 2, α = 1, δ = 1/4`,
       `N = 16`, `τ = 2/3`, same-entity `π = 1`, lighthouse twin-template `π = 1/3`,
       absent twin-template `π = 3/7`, and living `CLR` step `2.4 → 1.6`).

HARD BOUNDARY (do not round up):
- Pure Rung-0 mathematics (`root := .mathematics`, `rung := 0`, zero `sorry`, zero `admit`,
  zero `native_decide`, standard Lean axioms `[propext, Classical.choice, Quot.sound]` only).
- Formalizes exact finite-dimensional vector, Finset, participation-ratio, permutation-invariance,
  semantic-asymmetry, and `clrDrift` identities under their stated mathematical premises:
  * Theorem 1(b) models the unpadded runner-up (`Finset.univ.erase b₁`); runtime `pad = 1`
    additionally excludes adjacent neighbors (`|b - b₁| ≤ 1`).
  * Theorem 3(a) proves set-union inclusion given membership in `rarePairHits`, not unbounded
    scanner recall or shortlist capacity.
  * Theorem 4(e) proves equilibrium zero-drift and `c = 0` Euler contraction on `clrDrift`;
    runtime unrelated-target immunity also relies on skipping cooling when classification rejects.
  * Empirical LLM retrieval accuracy, BPE tokenization statistics, and GPU latency are
    established separately by audited benchmark receipts in `coherence-llm/results/`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.ProjectedAscent
import Foundation.Rung0_Substrate.JointCoherenceConvergence

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.PersistentMemoryRevisionAndCoMentionLaws

open Foundation.Meta
open Foundation.Rung0
open scoped BigOperators

noncomputable section

/-! ## Section 0 — Core Definitions -/

/-- Finite-dimensional Euclidean dot product on `Fin D → ℝ`. -/
def vecDot {D : ℕ} (x y : Fin D → ℝ) : ℝ :=
  ∑ i : Fin D, x i * y i

/-- Mean (centroid) vector of a `B`-token cold block `K : Fin B → Fin D → ℝ`. -/
def blockCentroid {B D : ℕ} (K : Fin B → Fin D → ℝ) : Fin D → ℝ :=
  fun i => (B : ℝ)⁻¹ * ∑ j : Fin B, K j i

/-- Coarse Stage-1 block-centroid score `⟨q, mean_j K_j⟩`. -/
def centroidScore {B D : ℕ} (q : Fin D → ℝ) (K : Fin B → Fin D → ℝ) : ℝ :=
  vecDot q (blockCentroid K)

/-- Exact Stage-1.5 token-level maximum score `max_j ⟨q, K_j⟩` over a nonempty `B`-token block. -/
def tokenMaxScore {B D : ℕ} (hB : 0 < B) (q : Fin D → ℝ) (K : Fin B → Fin D → ℝ) : ℝ :=
  Finset.univ.sup' ⟨⟨0, hB⟩, Finset.mem_univ _⟩ (fun j : Fin B => vecDot q (K j))

/-- Unicity sharpness ratio `(top1 - second) / (top1 + ε)` for a block-energy profile
evaluated against its maximum `top1` and runner-up `second`. -/
def unicitySharpness (top1 second eps : ℝ) : ℝ :=
  (top1 - second) / (top1 + eps)

/-- Fourth-power unicity gate `g = sh^4` used in `fold_probe_layer_energies`. -/
def unicityGate (top1 second eps : ℝ) : ℝ :=
  (unicitySharpness top1 second eps) ^ 4

/-- Participation ratio `PR(w) = (∑ w_i)^2 / (∑ w_i^2)` for nonnegative weights `w : Fin N → ℝ`. -/
def participationRatioVec {N : ℕ} (w : Fin N → ℝ) : ℝ :=
  (∑ i : Fin N, w i) ^ 2 / (∑ i : Fin N, (w i) ^ 2)

/-- Basin concentration factor `max 0 (1 - PR / (N / 4))` for squared excesses `w_i = ex_i^2`. -/
def basinConcentration {N : ℕ} (ex : Fin N → ℝ) : ℝ :=
  max 0 (1 - participationRatioVec (fun i => (ex i) ^ 2) / ((N : ℝ) / 4))

/-- Basin energy `conc * ex_b^2` assigned to block `b`. -/
def basinEnergy {N : ℕ} (ex : Fin N → ℝ) (b : Fin N) : ℝ :=
  basinConcentration ex * (ex b) ^ 2

/-- Strict `v1.5` pairwise rare-set non-subsumption acceptance predicate on archive match sets
`M : Fin N → Finset U`. -/
def passesV15 {N : ℕ} {U : Type*} [DecidableEq U] (M : Fin N → Finset U) (c : Fin N) : Prop :=
  (M c).Nonempty ∧ ∀ b : Fin N, b ≠ c → ¬ (M c ⊆ M b)

/-- Probe-matched shared rare tokens `S_in(c, b; P) = (R c ∩ R b) ∩ P`. -/
def sharedInProbe {N : ℕ} {U : Type*} [DecidableEq U]
    (R : Fin N → Finset U) (P : Finset U) (c b : Fin N) : Finset U :=
  (R c ∩ R b) ∩ P

/-- Outside-probe shared rare tokens `S_out(c, b; P) = (R c ∩ R b) \ P` (boilerplate/template
overlap shared by blocks `c` and `b` outside the probe `P`). -/
def sharedOutProbe {N : ℕ} {U : Type*} [DecidableEq U]
    (R : Fin N → Finset U) (P : Finset U) (c b : Fin N) : Finset U :=
  (R c ∩ R b) \ P

/-- Cross-block coupling purity `π(c, b; P) = |S_in| / (|S_in| + |S_out|) ∈ [0, 1]`. -/
def couplingPurity {N : ℕ} {U : Type*} [DecidableEq U]
    (R : Fin N → Finset U) (P : Finset U) (c b : Fin N) : ℝ :=
  let sIn : ℝ := ((sharedInProbe R P c b).card : ℝ)
  let sOut : ℝ := ((sharedOutProbe R P c b).card : ℝ)
  if sIn + sOut = 0 then 0 else sIn / (sIn + sOut)

/-- Block `b` is a twin-template subsumer of `c` at purity threshold `τ` iff `b ≠ c`,
`b` covers every probe-matched rare token of `c`, and their cross-block coupling purity
falls strictly below `τ`. -/
def IsTwinTemplateSubsumer {N : ℕ} {U : Type*} [DecidableEq U]
    (R : Fin N → Finset U) (P : Finset U) (τ : ℝ) (c b : Fin N) : Prop :=
  b ≠ c ∧ (R c ∩ P ⊆ R b ∩ P) ∧ couplingPurity R P c b < τ

/-- Redesigned `v1.5.1` Purity-Gated non-subsumption law: `c` carries a nonempty rare match
to probe `P` and is not subsumed by any twin-template block (`π < τ`). -/
def PassesPurityLaw {N : ℕ} {U : Type*} [DecidableEq U]
    (R : Fin N → Finset U) (P : Finset U) (τ : ℝ) (c : Fin N) : Prop :=
  (R c ∩ P).Nonempty ∧ ∀ b : Fin N, ¬ IsTwinTemplateSubsumer R P τ c b

/-- Discrete forward-Euler living `CLR` bond-strength update `K' = K + dt * clrDrift η r c K`. -/
def clrEulerStep (η r c dt K : ℝ) : ℝ :=
  K + dt * clrDrift η r c K

/-- Normalized semantic `Q3` predicate asymmetry margin `(s₁ - s₂) / s₁` between top-2 sibling blocks. -/
def q3Margin (s₁ s₂ : ℝ) : ℝ :=
  if s₁ = 0 then 0 else (s₁ - s₂) / s₁

/-! ## Section 1 — Helper Lemmas -/

private lemma centroidScore_eq_avg_dot {B D : ℕ} (q : Fin D → ℝ) (K : Fin B → Fin D → ℝ) :
    centroidScore q K = (B : ℝ)⁻¹ * ∑ j : Fin B, vecDot q (K j) := by
  unfold centroidScore blockCentroid vecDot
  calc
    ∑ i : Fin D, q i * ((B : ℝ)⁻¹ * ∑ j : Fin B, K j i)
        = ∑ i : Fin D, (B : ℝ)⁻¹ * ∑ j : Fin B, q i * K j i := by
          refine Finset.sum_congr rfl ?_
          intro i _
          rw [← mul_assoc, mul_comm (q i) ((B : ℝ)⁻¹), mul_assoc, Finset.mul_sum]
    _ = (B : ℝ)⁻¹ * ∑ i : Fin D, ∑ j : Fin B, q i * K j i := by
          rw [← Finset.mul_sum]
    _ = (B : ℝ)⁻¹ * ∑ j : Fin B, ∑ i : Fin D, q i * K j i := by
          rw [Finset.sum_comm]

private lemma card_sharedIn_add_sharedOut {N : ℕ} {U : Type*} [DecidableEq U]
    (R : Fin N → Finset U) (P : Finset U) (c b : Fin N) :
    (sharedInProbe R P c b).card + (sharedOutProbe R P c b).card = (R c ∩ R b).card := by
  unfold sharedInProbe sharedOutProbe
  rw [add_comm]
  exact Finset.card_sdiff_add_card_inter (R c ∩ R b) P

private lemma sharedIn_eq_match_of_subset {N : ℕ} {U : Type*} [DecidableEq U]
    (R : Fin N → Finset U) (P : Finset U) {c b : Fin N}
    (hsub : R c ∩ P ⊆ R b ∩ P) :
    sharedInProbe R P c b = R c ∩ P := by
  ext x
  simp only [sharedInProbe, Finset.mem_inter]
  constructor
  · rintro ⟨⟨hxc, _⟩, hxp⟩
    exact ⟨hxc, hxp⟩
  · rintro ⟨hxc, hxp⟩
    have hxb : x ∈ R b ∩ P := hsub (Finset.mem_inter.mpr ⟨hxc, hxp⟩)
    exact ⟨⟨hxc, (Finset.mem_inter.mp hxb).1⟩, hxp⟩

/-- Standard coordinate basis vector `e₀` in `ℝ^D` (`0 < D`). -/
private def e0 {D : ℕ} (hD : 0 < D) : Fin D → ℝ :=
  fun i => if i = ⟨0, hD⟩ then 1 else 0

/-- Standard coordinate basis vector `e₁` in `ℝ^D` (`1 < D`). -/
private def e1 {D : ℕ} (hD : 1 < D) : Fin D → ℝ :=
  fun i => if i = ⟨1, hD⟩ then 1 else 0

private lemma vecDot_e0_e0 {D : ℕ} (hD : 0 < D) : vecDot (e0 hD) (e0 hD) = 1 := by
  unfold vecDot e0
  rw [Finset.sum_eq_single ⟨0, hD⟩]
  · simp
  · intro i _ hi
    simp [hi]
  · intro h; exact absurd (Finset.mem_univ _) h

private lemma vecDot_e0_e1 {D : ℕ} (hD : 1 < D) :
    vecDot (e0 (lt_trans Nat.zero_lt_one hD)) (e1 hD) = 0 := by
  unfold vecDot e0 e1
  refine Finset.sum_eq_zero ?_
  intro i _
  by_cases h0 : i = ⟨0, lt_trans Nat.zero_lt_one hD⟩
  · subst h0
    have hne : (⟨0, lt_trans Nat.zero_lt_one hD⟩ : Fin D) ≠ ⟨1, hD⟩ := by
      simp [Fin.ext_iff]
    simp [hne]
  · simp [h0]

private lemma vecDot_smul_right {D : ℕ} (c : ℝ) (x y : Fin D → ℝ) :
    vecDot x (fun i => c * y i) = c * vecDot x y := by
  unfold vecDot
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl ?_
  intro i _
  ring

/-- Target block with `m` tokens aligned at `α • e₀` (`j < m`) and `B - m` orthogonal filler
tokens `e₁` (`m ≤ j`). -/
def dilutedTargetBlock {B D : ℕ} (hD : 1 < D) (m : ℕ) (α : ℝ) : Fin B → Fin D → ℝ :=
  fun j => if j.val < m then (fun i => α * e0 (lt_trans Nat.zero_lt_one hD) i) else e1 hD

/-- Uniform distractor block where every token aligns weakly at `δ • e₀`. -/
def uniformDistractorBlock {B D : ℕ} (hD : 1 < D) (δ : ℝ) : Fin B → Fin D → ℝ :=
  fun _ => fun i => δ * e0 (lt_trans Nat.zero_lt_one hD) i

private lemma target_token_dot {B D : ℕ} (hD : 1 < D) (m : ℕ) (α : ℝ) (j : Fin B) :
    vecDot (e0 (lt_trans Nat.zero_lt_one hD)) (dilutedTargetBlock hD m α j) =
      if j.val < m then α else 0 := by
  unfold dilutedTargetBlock
  split_ifs with hj
  · rw [vecDot_smul_right, vecDot_e0_e0, mul_one]
  · exact vecDot_e0_e1 hD

private lemma distractor_token_dot {B D : ℕ} (hD : 1 < D) (δ : ℝ) (j : Fin B) :
    vecDot (e0 (lt_trans Nat.zero_lt_one hD)) (uniformDistractorBlock hD δ j) = δ := by
  unfold uniformDistractorBlock
  rw [vecDot_smul_right, vecDot_e0_e0, mul_one]

private lemma centroidScore_dilutedTargetBlock {B D : ℕ} (hD : 1 < D) {m : ℕ} (hm : m ≤ B) (α : ℝ) :
    centroidScore (e0 (lt_trans Nat.zero_lt_one hD)) (dilutedTargetBlock (B := B) hD m α) =
      ((m : ℝ) / (B : ℝ)) * α := by
  rw [centroidScore_eq_avg_dot]
  have hsum : (∑ j : Fin B, vecDot (e0 (lt_trans Nat.zero_lt_one hD))
      (dilutedTargetBlock (B := B) hD m α j)) = (m : ℝ) * α := by
    calc
      ∑ j : Fin B, vecDot (e0 (lt_trans Nat.zero_lt_one hD))
          (dilutedTargetBlock (B := B) hD m α j)
          = ∑ j : Fin B, (if j.val < m then α else 0) := by
            refine Finset.sum_congr rfl ?_
            intro j _
            exact target_token_dot hD m α j
      _ = ((Finset.univ.filter (fun j : Fin B => j.val < m)).card : ℝ) * α := by
            rw [Finset.sum_ite, Finset.sum_const, Finset.sum_const_zero, add_zero, nsmul_eq_mul]
      _ = (m : ℝ) * α := by
            congr 1
            have hcard : (Finset.univ.filter (fun j : Fin B => j.val < m)).card = m := by
              let f : Fin m → Fin B := fun k => ⟨k.val, lt_of_lt_of_le k.isLt hm⟩
              have hinj : Function.Injective f := by
                intro a b hab
                exact Fin.ext (congrArg (fun x : Fin B => x.val) hab)
              have himg : Finset.univ.image f = Finset.univ.filter (fun j : Fin B => j.val < m) := by
                ext j
                simp only [Finset.mem_image, Finset.mem_univ, true_and, Finset.mem_filter, f]
                constructor
                · rintro ⟨k, rfl⟩
                  exact k.isLt
                · intro hj
                  exact ⟨⟨j.val, hj⟩, rfl⟩
              rw [← himg, Finset.card_image_of_injective _ hinj, Finset.card_fin]
            exact_mod_cast hcard
  rw [hsum]
  ring

private lemma centroidScore_uniformDistractorBlock {B D : ℕ} (hB : 0 < B) (hD : 1 < D) (δ : ℝ) :
    centroidScore (e0 (lt_trans Nat.zero_lt_one hD)) (uniformDistractorBlock (B := B) hD δ) = δ := by
  rw [centroidScore_eq_avg_dot]
  have hsum : (∑ j : Fin B, vecDot (e0 (lt_trans Nat.zero_lt_one hD))
      (uniformDistractorBlock (B := B) hD δ j)) = (B : ℝ) * δ := by
    calc
      ∑ j : Fin B, vecDot (e0 (lt_trans Nat.zero_lt_one hD))
          (uniformDistractorBlock (B := B) hD δ j)
          = ∑ _j : Fin B, δ := by
            refine Finset.sum_congr rfl ?_
            intro j _
            exact distractor_token_dot hD δ j
      _ = (B : ℝ) * δ := by
            rw [Finset.sum_const, Finset.card_fin, nsmul_eq_mul]
  rw [hsum]
  have hBne : (B : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.pos_iff_ne_zero.mp hB)
  field_simp [hBne]

private lemma tokenMaxScore_dilutedTargetBlock {B D : ℕ} (hB : 0 < B) (hD : 1 < D)
    {m : ℕ} (hm0 : 0 < m) {α : ℝ} (hα : 0 ≤ α) :
    tokenMaxScore hB (e0 (lt_trans Nat.zero_lt_one hD)) (dilutedTargetBlock (B := B) hD m α) = α := by
  unfold tokenMaxScore
  apply le_antisymm
  · refine Finset.sup'_le _ _ ?_
    intro j _
    rw [target_token_dot]
    split_ifs
    · exact le_rfl
    · exact hα
  · have hmem : (⟨0, hB⟩ : Fin B) ∈ (Finset.univ : Finset (Fin B)) := Finset.mem_univ _
    have hle := Finset.le_sup' (fun j : Fin B =>
      vecDot (e0 (lt_trans Nat.zero_lt_one hD)) (dilutedTargetBlock (B := B) hD m α j)) hmem
    rw [target_token_dot] at hle
    simpa [hm0] using hle

private lemma tokenMaxScore_uniformDistractorBlock {B D : ℕ} (hB : 0 < B) (hD : 1 < D) (δ : ℝ) :
    tokenMaxScore hB (e0 (lt_trans Nat.zero_lt_one hD)) (uniformDistractorBlock (B := B) hD δ) = δ := by
  unfold tokenMaxScore
  apply le_antisymm
  · refine Finset.sup'_le _ _ ?_
    intro j _
    rw [distractor_token_dot]
  · have hmem : (⟨0, hB⟩ : Fin B) ∈ (Finset.univ : Finset (Fin B)) := Finset.mem_univ _
    calc
      δ = vecDot (e0 (lt_trans Nat.zero_lt_one hD)) (uniformDistractorBlock (B := B) hD δ ⟨0, hB⟩) :=
            (distractor_token_dot hD δ ⟨0, hB⟩).symm
      _ ≤ Finset.univ.sup' ⟨⟨0, hB⟩, Finset.mem_univ _⟩ (fun j : Fin B =>
            vecDot (e0 (lt_trans Nat.zero_lt_one hD)) (uniformDistractorBlock (B := B) hD δ j)) :=
            Finset.le_sup' (fun j : Fin B =>
              vecDot (e0 (lt_trans Nat.zero_lt_one hD)) (uniformDistractorBlock (B := B) hD δ j)) hmem

/-! ## Section 2 — Failure Theorems (Why `v1.5` Failed at `16K–65K`) -/

/-- **FAILURE THEOREM 1 — Coarse Centroid Dilution & Two-Mention Unicity Collapse.**
Proves BOTH retrieval-side failure mechanisms observed in `v1.5` revision search:
1. **(a) `1/B` Centroid Dilution Inversion:** For any block size `B ≥ 2`, target token span
   `1 ≤ m < B`, entity alignment `α > 0`, and distractor uniform drift `δ ∈ ((m / B) * α, α)`,
   the coarse centroid score strictly inverts the true order (`centroidScore b* < centroidScore b'`),
   even though exact token-level scoring strictly favors the target (`tokenMaxScore b' < tokenMaxScore b*`).
   With `K` distractors in an archive of `K + 1` blocks (`K ≥ M_coarse`), strictly `K ≥ M_coarse`
   blocks outrank `b*` under coarse centroids, evicting `b*` from any top-`M_coarse` coarse pool.
2. **(b) Two-Mention Unicity Collapse:** Whenever two distinct mentions `b₁ ≠ b₂` attain the
   same global maximum energy `E > 0` in an archive profile `e : Fin N → ℝ`, the non-self
   runner-up equals `E`, so unicity sharpness `sh = 0`, gate `sh^4 = 0`, and unicity-weighted
   energy `g * e b₁ = g * e b₂ = 0` identically. -/
theorem coarse_centroid_dilution_and_two_mention_unicity_failure :
    -- (a) Coarse 1/B centroid dilution strictly inverts rank and evicts target from top-M_coarse
    (∀ {B D : ℕ} (hB : 0 < B) (hD : 1 < D) {m : ℕ},
        0 < m → m ≤ B →
        ∀ {α δ : ℝ}, 0 < α → ((m : ℝ) / (B : ℝ)) * α < δ → δ < α →
      let q := e0 (lt_trans Nat.zero_lt_one hD)
      let tgt := dilutedTargetBlock (B := B) hD m α
      let dist := uniformDistractorBlock (B := B) hD δ
      centroidScore q tgt = ((m : ℝ) / (B : ℝ)) * α ∧
      centroidScore q dist = δ ∧
      centroidScore q tgt < centroidScore q dist ∧
      tokenMaxScore hB q dist < tokenMaxScore hB q tgt ∧
      (∀ (K M_coarse : ℕ), M_coarse ≤ K →
        let archive : Fin (K + 1) → Fin B → Fin D → ℝ :=
          fun idx => if idx.val = 0 then tgt else dist
        M_coarse ≤ (Finset.univ.filter (fun idx : Fin (K + 1) =>
          centroidScore q (archive ⟨0, Nat.succ_pos K⟩) < centroidScore q (archive idx))).card))
    ∧
    -- (b) Two-mention tie collapses unicity sharpness and sh^4 unicity energy to 0 identically
    (∀ {N : ℕ} (e : Fin N → ℝ) (b₁ b₂ : Fin N) (E eps : ℝ) (hne_b : b₁ ≠ b₂),
      0 < E → 0 < eps →
      (∀ b : Fin N, e b ≤ E) → e b₁ = E → e b₂ = E →
      let nonSelf : Finset (Fin N) := Finset.univ.erase b₁
      let second : ℝ := nonSelf.sup' ⟨b₂, Finset.mem_erase.mpr ⟨hne_b.symm, Finset.mem_univ b₂⟩⟩ e
      second = E ∧
      unicitySharpness E second eps = 0 ∧
      unicityGate E second eps = 0 ∧
      unicityGate E second eps * e b₁ = 0 ∧
      unicityGate E second eps * e b₂ = 0) := by
  constructor
  · intro B D hB hD m hm0 hmB α δ hα hlo hhi
    dsimp only
    have hct := centroidScore_dilutedTargetBlock (B := B) hD hmB α
    have hcd := centroidScore_uniformDistractorBlock (B := B) hB hD δ
    have htt := tokenMaxScore_dilutedTargetBlock (B := B) hB hD hm0 (le_of_lt hα)
    have htd := tokenMaxScore_uniformDistractorBlock (B := B) hB hD δ
    refine ⟨hct, hcd, ?_, ?_, ?_⟩
    · linarith
    · linarith
    · intro K M_coarse hMK
      have hlt : centroidScore (e0 (lt_trans Nat.zero_lt_one hD)) (dilutedTargetBlock (B := B) hD m α) <
          centroidScore (e0 (lt_trans Nat.zero_lt_one hD)) (uniformDistractorBlock (B := B) hD δ) := by
        linarith
      have hfilt : (Finset.univ.filter (fun idx : Fin (K + 1) =>
          centroidScore (e0 (lt_trans Nat.zero_lt_one hD))
            (if (⟨0, Nat.succ_pos K⟩ : Fin (K + 1)).val = 0 then dilutedTargetBlock (B := B) hD m α
              else uniformDistractorBlock (B := B) hD δ) <
          centroidScore (e0 (lt_trans Nat.zero_lt_one hD))
            (if idx.val = 0 then dilutedTargetBlock (B := B) hD m α
              else uniformDistractorBlock (B := B) hD δ))) =
          Finset.univ.erase (⟨0, Nat.succ_pos K⟩ : Fin (K + 1)) := by
        ext idx
        simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_erase, ite_true]
        by_cases h0 : idx.val = 0
        · have hidx : idx = ⟨0, Nat.succ_pos K⟩ := Fin.ext h0
          subst hidx
          simp
        · have hne : idx ≠ (0 : Fin (K + 1)) := fun h => h0 (by simpa using congrArg Fin.val h)
          simp [h0, hne, hlt]
      rw [hfilt, Finset.card_erase_of_mem (Finset.mem_univ _), Finset.card_fin]
      omega
  · intro N e b₁ b₂ E eps hne_b _hE _heps hmax _hb₁ hb₂
    have hmem2 : b₂ ∈ Finset.univ.erase b₁ :=
      Finset.mem_erase.mpr ⟨hne_b.symm, Finset.mem_univ b₂⟩
    have hsec : (Finset.univ.erase b₁).sup' ⟨b₂, hmem2⟩ e = E := by
      apply le_antisymm
      · exact Finset.sup'_le _ _ (fun b _ => hmax b)
      · rw [← hb₂]
        exact Finset.le_sup' e hmem2
    have hsh : unicitySharpness E E eps = 0 := by
      unfold unicitySharpness
      simp
    have hgate : unicityGate E E eps = 0 := by
      unfold unicityGate
      rw [hsh]
      norm_num
    refine ⟨hsec, ?_, ?_, ?_, ?_⟩
    · rw [hsec]; exact hsh
    · rw [hsec]; exact hgate
    · rw [hsec, hgate, zero_mul]
    · rw [hsec, hgate, zero_mul]

/-- **FAILURE THEOREM 2 — Symmetric Rare-Set Mutual-Subsumption Deadlock & Permutation Obstructions.**
Proves THREE grounding-side obstructions:
1. **(a) Subset Rejection & Mutual-Subsumption Deadlock:**
   - Whenever `b₁ ≠ b₂` and `M b₁ ⊆ M b₂`, `passesV15 M b₁` is strictly false.
   - Whenever a genuine two-mention entity shares identical probe-matched rare sets
     `M b₁ = M b₂` on `b₁ ≠ b₂`, BOTH mentions are rejected simultaneously
     (`¬ passesV15 M b₁ ∧ ¬ passesV15 M b₂`).
2. **(b) Matched-Set Extensional Indistinguishability:**
   Any predicate `F : (Fin N → Finset U) → Fin N → Prop` that inspects ONLY the probe-matched
   rare-set profile `M` yields identical verdicts whenever `∀ b, M₁ b = M₂ b`.
3. **(c) Complete-Predicate `S_out = ∅` Permutation-Symmetry Obstruction:**
   For ANY token bijection `σ : U ≃ U`, relabeling `R' b = (R b).map σ.toEmbedding` and
   `P' = P.map σ.toEmbedding` leaves `couplingPurity` and `PassesPurityLaw` strictly invariant.
   Consequently, on an opaque token alphabet without semantic/surprisal asymmetry, a complete
   shared predicate (`S_out = ∅, π = 1`) and a two-mention same-entity pair (`S_out = ∅, π = 1`)
   are strictly indistinguishable by `PassesPurityLaw` alone. -/
theorem symmetric_rare_subsumption_deadlock_and_indistinguishability_failure
    {N : ℕ} {U : Type*} [DecidableEq U] :
    (∀ (M : Fin N → Finset U) (b₁ b₂ : Fin N),
      b₁ ≠ b₂ → M b₁ ⊆ M b₂ → ¬ passesV15 M b₁)
    ∧
    (∀ (M : Fin N → Finset U) (b₁ b₂ : Fin N),
      b₁ ≠ b₂ → M b₁ = M b₂ → ¬ passesV15 M b₁ ∧ ¬ passesV15 M b₂)
    ∧
    (∀ (F : (Fin N → Finset U) → Fin N → Prop)
       (M_same M_twin : Fin N → Finset U) (c : Fin N),
      (∀ b : Fin N, M_same b = M_twin b) →
      (F M_same c ↔ F M_twin c))
    ∧
    (∀ (σ : U ≃ U) (R : Fin N → Finset U) (P : Finset U) (τ : ℝ) (c b : Fin N),
      let R' : Fin N → Finset U := fun idx => (R idx).map σ.toEmbedding
      let P' : Finset U := P.map σ.toEmbedding
      couplingPurity R' P' c b = couplingPurity R P c b ∧
      (PassesPurityLaw R' P' τ c ↔ PassesPurityLaw R P τ c)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro M b₁ b₂ hne hsub hpass
    exact hpass.2 b₂ hne.symm hsub
  · intro M b₁ b₂ hne heq
    refine ⟨?_, ?_⟩
    · intro hpass
      exact hpass.2 b₂ hne.symm (by rw [heq])
    · intro hpass
      exact hpass.2 b₁ hne (by rw [heq])
  · intro F M_same M_twin c heq
    have hfun : M_same = M_twin := funext heq
    rw [hfun]
  · intro σ R P τ c b
    dsimp only
    let R' : Fin N → Finset U := fun idx => (R idx).map σ.toEmbedding
    let P' : Finset U := P.map σ.toEmbedding
    have hpi : ∀ x y : Fin N, couplingPurity R' P' x y = couplingPurity R P x y := by
      intro x y
      have hin : (sharedInProbe R' P' x y).card = (sharedInProbe R P x y).card := by
        unfold sharedInProbe
        dsimp only [R', P']
        rw [← Finset.map_inter, ← Finset.map_inter, Finset.card_map]
      have hout : (sharedOutProbe R' P' x y).card = (sharedOutProbe R P x y).card := by
        unfold sharedOutProbe
        dsimp only [R', P']
        rw [← Finset.map_inter, ← Finset.map_sdiff, Finset.card_map]
      unfold couplingPurity
      dsimp only
      rw [hin, hout]
    have htwin : ∀ y : Fin N, IsTwinTemplateSubsumer R' P' τ c y ↔ IsTwinTemplateSubsumer R P τ c y := by
      intro y
      unfold IsTwinTemplateSubsumer
      dsimp only [R', P']
      rw [← Finset.map_inter, ← Finset.map_inter, Finset.map_subset_map, hpi c y]
    refine ⟨hpi c b, ?_⟩
    unfold PassesPurityLaw
    dsimp only [R', P']
    rw [← Finset.map_inter, Finset.map_nonempty]
    constructor
    · rintro ⟨hne, hall⟩
      exact ⟨hne, fun y hy => hall y ((htwin y).mpr hy)⟩
    · rintro ⟨hne, hall⟩
      exact ⟨hne, fun y hy => hall y ((htwin y).mp hy)⟩

/-! ## Section 3 — Success Theorems (The `v1.5.1` Pure-Geometry Solution) -/

/-- **SUCCESS THEOREM 3 — Dilution-Free Token-Level Search & Two-Mention Basin Recovery.**
Under the exact same diluted two-mention geometry where Failure Theorem 1 broke `v1.5`:
1. **(a) Token-Level & Union-Pool Recovery:** Exact token-max scoring strictly separates the
   `m`-token target block above the uniform distractor (`tokenMaxScore q b' < tokenMaxScore q b*`)
   for EVERY block size `B ≥ 2` and `1 ≤ m ≤ B`, and any union candidate pool
   `coarsePool ∪ rarePairHits` containing `b* ∈ rarePairHits` retains `b*` regardless of
   how many coarse distractors crowd `coarsePool`.
2. **(b) Exact Basin Concentration for Two-Mention Entities (`N ≥ 9`):** When a two-mention
   entity achieves uniform positive excess `x > 0` on exactly two distinct blocks `b₁ ≠ b₂`
   and `0` on all other `N - 2` blocks:
   - `PR(ex^2) = 2` identically (for every `N ≥ 2`, `x > 0`),
   - for every `N ≥ 9`, `basinConcentration ex = 1 - 8 / N > 0`,
   - `basinEnergy ex b₁ = basinEnergy ex b₂ = (1 - 8 / N) * x^2 > 0`,
   - `basinEnergy ex b = 0` for every background block `b ∉ {b₁, b₂}`, so both entity mentions
     strictly outrank every background block. -/
theorem fine_grained_token_and_basin_recovery_law :
    (∀ {B D : ℕ} (hB : 0 < B) (hD : 1 < D) {m : ℕ},
        0 < m → m ≤ B →
        ∀ {α δ : ℝ}, 0 < α → δ < α →
      let q := e0 (lt_trans Nat.zero_lt_one hD)
      tokenMaxScore hB q (dilutedTargetBlock (B := B) hD m α) = α ∧
      tokenMaxScore hB q (uniformDistractorBlock (B := B) hD δ) = δ ∧
      tokenMaxScore hB q (uniformDistractorBlock (B := B) hD δ) <
        tokenMaxScore hB q (dilutedTargetBlock (B := B) hD m α) ∧
      (∀ {N : ℕ} (coarsePool rarePairHits : Finset (Fin N)) (bStar : Fin N),
        bStar ∈ rarePairHits → bStar ∈ coarsePool ∪ rarePairHits))
    ∧
    (∀ {N : ℕ} (hN : 9 ≤ N) (b₁ b₂ : Fin N) (hne : b₁ ≠ b₂) {x : ℝ} (hx : 0 < x),
      let ex : Fin N → ℝ := fun b => if b = b₁ ∨ b = b₂ then x else 0
      participationRatioVec (fun b => (ex b) ^ 2) = 2 ∧
      basinConcentration ex = 1 - 8 / (N : ℝ) ∧
      0 < basinConcentration ex ∧
      basinEnergy ex b₁ = (1 - 8 / (N : ℝ)) * x ^ 2 ∧
      basinEnergy ex b₂ = (1 - 8 / (N : ℝ)) * x ^ 2 ∧
      0 < basinEnergy ex b₁ ∧
      (∀ b : Fin N, b ≠ b₁ → b ≠ b₂ → basinEnergy ex b = 0 ∧ basinEnergy ex b < basinEnergy ex b₁)) := by
  constructor
  · intro B D hB hD m hm0 _hmB α δ hα hδ
    dsimp only
    have htt := tokenMaxScore_dilutedTargetBlock (B := B) hB hD hm0 (le_of_lt hα)
    have htd := tokenMaxScore_uniformDistractorBlock (B := B) hB hD δ
    refine ⟨htt, htd, by linarith, ?_⟩
    intro N coarsePool rarePairHits bStar hb
    exact Finset.mem_union_right coarsePool hb
  · intro N hN b₁ b₂ hne x hx
    dsimp only
    let ex : Fin N → ℝ := fun b => if b = b₁ ∨ b = b₂ then x else 0
    have hsum1 : (∑ b : Fin N, (ex b) ^ 2) = 2 * x ^ 2 := by
      have hpair : (Finset.univ.filter (fun b : Fin N => b = b₁ ∨ b = b₂)) = ({b₁, b₂} : Finset (Fin N)) := by
        ext b; simp
      calc
        ∑ b : Fin N, (ex b) ^ 2
            = ∑ b : Fin N, (if b = b₁ ∨ b = b₂ then x ^ 2 else 0) := by
              refine Finset.sum_congr rfl ?_
              intro b _; dsimp [ex]; split_ifs <;> ring
        _ = ((Finset.univ.filter (fun b : Fin N => b = b₁ ∨ b = b₂)).card : ℝ) * x ^ 2 := by
              rw [Finset.sum_ite, Finset.sum_const, Finset.sum_const_zero, add_zero, nsmul_eq_mul]
        _ = 2 * x ^ 2 := by
              rw [hpair, Finset.card_pair hne]; norm_num
    have hsum2 : (∑ b : Fin N, ((ex b) ^ 2) ^ 2) = 2 * x ^ 4 := by
      have hpair : (Finset.univ.filter (fun b : Fin N => b = b₁ ∨ b = b₂)) = ({b₁, b₂} : Finset (Fin N)) := by
        ext b; simp
      calc
        ∑ b : Fin N, ((ex b) ^ 2) ^ 2
            = ∑ b : Fin N, (if b = b₁ ∨ b = b₂ then x ^ 4 else 0) := by
              refine Finset.sum_congr rfl ?_
              intro b _; dsimp [ex]; split_ifs <;> ring
        _ = ((Finset.univ.filter (fun b : Fin N => b = b₁ ∨ b = b₂)).card : ℝ) * x ^ 4 := by
              rw [Finset.sum_ite, Finset.sum_const, Finset.sum_const_zero, add_zero, nsmul_eq_mul]
        _ = 2 * x ^ 4 := by
              rw [hpair, Finset.card_pair hne]; norm_num
    have hx4 : x ^ 4 ≠ 0 := pow_ne_zero 4 (ne_of_gt hx)
    have hPR : participationRatioVec (fun b => (ex b) ^ 2) = 2 := by
      unfold participationRatioVec
      rw [hsum1, hsum2]
      field_simp [hx4]
    have hNpos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (lt_of_lt_of_le (by decide : 0 < 9) hN)
    have hNge9 : (9 : ℝ) ≤ (N : ℝ) := by exact_mod_cast hN
    have hdiv : (2 : ℝ) / ((N : ℝ) / 4) = 8 / (N : ℝ) := by
      have hNne : (N : ℝ) ≠ 0 := ne_of_gt hNpos
      field_simp [hNne]
      ring
    have hconc_pos : 0 < 1 - 8 / (N : ℝ) := by
      have hlt : 8 / (N : ℝ) < 1 := by
        rw [div_lt_one hNpos]
        linarith
      linarith
    have hconc : basinConcentration ex = 1 - 8 / (N : ℝ) := by
      unfold basinConcentration
      rw [hPR, hdiv]
      exact max_eq_right (le_of_lt hconc_pos)
    have hb1 : basinEnergy ex b₁ = (1 - 8 / (N : ℝ)) * x ^ 2 := by
      unfold basinEnergy
      rw [hconc]
      simp [ex]
    have hb2 : basinEnergy ex b₂ = (1 - 8 / (N : ℝ)) * x ^ 2 := by
      unfold basinEnergy
      rw [hconc]
      simp [ex]
    have hb1_pos : 0 < basinEnergy ex b₁ := by
      rw [hb1]
      exact mul_pos hconc_pos (sq_pos_of_pos hx)
    refine ⟨hPR, hconc, by rwa [hconc], hb1, hb2, hb1_pos, ?_⟩
    intro b h1 h2
    have hbg : basinEnergy ex b = 0 := by
      unfold basinEnergy
      simp [ex, h1, h2]
    exact ⟨hbg, by rw [hbg]; exact hb1_pos⟩

/-- **SUCCESS THEOREM 4 — Cross-Block Coupling Purity Disambiguation, Immunity & Living `CLR` Cooling.**
Proves that our pure-geometry Cross-Block Coupling Purity Law (`PassesPurityLaw`) simultaneously
recovers two-mention same-entity blocks, rejects twin-template distractors (unrelated revisions and
absent entities), and couples cleanly to living `CLR` cooling (`Foundation.Rung0.clrDrift`):
- **(a) Exact Partition & Bounds:** `|S_in| + |S_out| = |R c ∩ R b|`, `0 ≤ π(c, b; P) ≤ 1`,
  and `π(c, b; P) = 1 ↔ (sharedInProbe R P c b).Nonempty ∧ sharedOutProbe R P c b = ∅`.
- **(b) Strict Two-Mention Same-Entity Recovery:** If `b₁ ≠ b₂` share nonempty rare match
  `R b₁ ∩ P = R b₂ ∩ P` with zero outside-probe template overlap (`sharedOutProbe R P b₁ b₂ = ∅`),
  and no other block `b₃ ∉ {b₁, b₂}` is a twin-template subsumer, then for EVERY `τ ∈ (0, 1]`,
  `couplingPurity R P b₁ b₂ = 1 ≥ τ` and **BOTH** `PassesPurityLaw R P τ b₁` and
  `PassesPurityLaw R P τ b₂` hold (breaking Failure Theorem 2's mutual-subsumption deadlock!).
- **(c) Strict Twin-Template Rejection (Unrelated-Revision & Absent-Entity Immunity):**
  If `b ≠ c` subsumes `R c ∩ P` and the outside-probe boilerplate overlap satisfies
  `(1 - τ) * |S_in| < τ * |S_out|` (with `0 < τ ≤ 1`), then `couplingPurity R P c b < τ`,
  `IsTwinTemplateSubsumer R P τ c b`, and `¬ PassesPurityLaw R P τ c`.
- **(d) Strict Zero-Match Absent-Entity Rejection:** If `R c ∩ P = ∅`, then
  `¬ PassesPurityLaw R P τ c` unconditionally.
- **(e) Living `CLR` Cooling-Isolation Bridge (`dK/dt ≠ 0`):**
  For `η > 0, r > 0, K > 0`:
  - an undisturbed unrelated block at equilibrium `c_keep * R₀(K) = 2 * K / r` has
    `clrDrift η r c_keep K = 0` and `clrEulerStep η r c_keep dt K = K` (zero collateral cooling);
  - a confirmed contradicted block set to `c = 0` has strictly negative drift
    `clrDrift η r 0 K = -(2 * η * K / r) < 0`, and for `0 < 2 * η * dt / r < 1` its
    discrete living `CLR` update contracts strictly: `0 < clrEulerStep η r 0 dt K < K`. -/
theorem coupling_purity_disambiguation_and_immunity_law
    {N : ℕ} {U : Type*} [DecidableEq U] :
    -- (a) Exact partition, [0, 1] bounds, and π = 1 characterization
    (∀ (R : Fin N → Finset U) (P : Finset U) (c b : Fin N),
      (sharedInProbe R P c b).card + (sharedOutProbe R P c b).card = (R c ∩ R b).card ∧
      0 ≤ couplingPurity R P c b ∧
      couplingPurity R P c b ≤ 1 ∧
      (couplingPurity R P c b = 1 ↔
        (sharedInProbe R P c b).Nonempty ∧ sharedOutProbe R P c b = ∅))
    ∧
    -- (b) Strict two-mention same-entity recovery (breaks mutual-subsumption deadlock!)
    (∀ (R : Fin N → Finset U) (P : Finset U) {τ : ℝ},
       0 < τ → τ ≤ 1 →
       ∀ (b₁ b₂ : Fin N), b₁ ≠ b₂ →
      (R b₁ ∩ P).Nonempty →
      R b₁ ∩ P = R b₂ ∩ P →
      sharedOutProbe R P b₁ b₂ = ∅ →
      (∀ b : Fin N, b ≠ b₁ → b ≠ b₂ →
        ¬ IsTwinTemplateSubsumer R P τ b₁ b ∧ ¬ IsTwinTemplateSubsumer R P τ b₂ b) →
      couplingPurity R P b₁ b₂ = 1 ∧
      couplingPurity R P b₂ b₁ = 1 ∧
      PassesPurityLaw R P τ b₁ ∧
      PassesPurityLaw R P τ b₂)
    ∧
    -- (c) Strict twin-template rejection (unrelated revision + absent entity immunity)
    (∀ (R : Fin N → Finset U) (P : Finset U) {τ : ℝ} (_hτ0 : 0 < τ) (c b : Fin N),
      b ≠ c →
      R c ∩ P ⊆ R b ∩ P →
      (1 - τ) * ((sharedInProbe R P c b).card : ℝ) < τ * ((sharedOutProbe R P c b).card : ℝ) →
      couplingPurity R P c b < τ ∧
      IsTwinTemplateSubsumer R P τ c b ∧
      ¬ PassesPurityLaw R P τ c)
    ∧
    -- (d) Strict zero-match absent-entity rejection
    (∀ (R : Fin N → Finset U) (P : Finset U) (τ : ℝ) (c : Fin N),
      R c ∩ P = ∅ → ¬ PassesPurityLaw R P τ c)
    ∧
    -- (e) Living CLR cooling-isolation bridge directly via Foundation.Rung0.clrDrift
    (∀ (η r c_keep dt K : ℝ),
      0 < η → 0 < r → 0 < K →
      c_keep * Bessel.R0 K = 2 * K / r →
      (clrDrift η r c_keep K = 0 ∧
       clrEulerStep η r c_keep dt K = K ∧
       clrDrift η r 0 K = -(2 * η * K / r) ∧
       clrDrift η r 0 K < 0 ∧
       (0 < dt → 2 * η * dt / r < 1 →
         0 < clrEulerStep η r 0 dt K ∧ clrEulerStep η r 0 dt K < K)))
    ∧
    -- (f) Semantic Q3 asymmetry & Shannon surprisal tie-breaker for S_out = ∅ collisions
    (∀ (s₁ s₂ τ_q3 h_pred h_ent τ_nll : ℝ),
      0 < s₁ → 0 < τ_q3 →
      (s₁ = s₂ → q3Margin s₁ s₂ < τ_q3) ∧
      (s₂ ≤ (1 - τ_q3) * s₁ → τ_q3 ≤ q3Margin s₁ s₂) ∧
      (h_pred < τ_nll → τ_nll ≤ h_ent → h_pred < h_ent)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · -- (a)
    intro R P c b
    have hcard := card_sharedIn_add_sharedOut R P c b
    set sIn : ℝ := ((sharedInProbe R P c b).card : ℝ)
    set sOut : ℝ := ((sharedOutProbe R P c b).card : ℝ)
    have hIn0 : 0 ≤ sIn := Nat.cast_nonneg _
    have hOut0 : 0 ≤ sOut := Nat.cast_nonneg _
    refine ⟨hcard, ?_, ?_, ?_⟩
    · unfold couplingPurity
      dsimp only
      split_ifs with h0
      · exact le_rfl
      · exact div_nonneg hIn0 (add_nonneg hIn0 hOut0)
    · unfold couplingPurity
      dsimp only
      split_ifs with h0
      · norm_num
      · have hpos : 0 < sIn + sOut := lt_of_le_of_ne (add_nonneg hIn0 hOut0) (Ne.symm h0)
        rw [div_le_one hpos]
        linarith
    · unfold couplingPurity
      dsimp only
      constructor
      · intro h1
        split_ifs at h1 with h0
        · norm_num at h1
        · have hpos : 0 < sIn + sOut := lt_of_le_of_ne (add_nonneg hIn0 hOut0) (Ne.symm h0)
          have heq : sIn = sIn + sOut := (div_eq_one_iff_eq (ne_of_gt hpos)).mp h1
          have hsOut0 : sOut = 0 := by linarith
          have hsOut_card : (sharedOutProbe R P c b).card = 0 := Nat.cast_eq_zero.mp hsOut0
          have hsIn_ne : sIn ≠ 0 := by
            intro hsIn0
            apply h0
            linarith
          have hsIn_card : (sharedInProbe R P c b).card ≠ 0 := fun hc =>
            hsIn_ne (by change ((sharedInProbe R P c b).card : ℝ) = 0; exact_mod_cast hc)
          exact ⟨Finset.card_pos.mp (Nat.pos_of_ne_zero hsIn_card), Finset.card_eq_zero.mp hsOut_card⟩
      · rintro ⟨hne_in, hout_empty⟩
        have hsOut0 : sOut = 0 := by
          change ((sharedOutProbe R P c b).card : ℝ) = 0
          rw [hout_empty]
          simp
        have hsIn_pos : 0 < sIn := by
          change 0 < ((sharedInProbe R P c b).card : ℝ)
          exact_mod_cast Finset.card_pos.mpr hne_in
        have hsum_ne : sIn + sOut ≠ 0 := by linarith
        change (if sIn + sOut = 0 then 0 else sIn / (sIn + sOut)) = 1
        rw [if_neg hsum_ne, hsOut0, add_zero, div_self (ne_of_gt hsIn_pos)]
  · -- (b)
    intro R P τ _hτ0 hτ1 b₁ b₂ _hne hne1 heq hout12 hother
    have hIn12 : sharedInProbe R P b₁ b₂ = R b₁ ∩ P :=
      sharedIn_eq_match_of_subset R P (by rw [heq])
    have hIn21 : sharedInProbe R P b₂ b₁ = R b₁ ∩ P := by
      have h := sharedIn_eq_match_of_subset R P (c := b₂) (b := b₁) (by rw [heq])
      rw [h, ← heq]
    have hout21 : sharedOutProbe R P b₂ b₁ = ∅ := by
      unfold sharedOutProbe at hout12 ⊢
      rwa [Finset.inter_comm]
    have hpi12 : couplingPurity R P b₁ b₂ = 1 := by
      unfold couplingPurity
      dsimp only
      have hsOut : ((sharedOutProbe R P b₁ b₂).card : ℝ) = 0 := by rw [hout12]; simp
      have hsIn : (0 : ℝ) < ((sharedInProbe R P b₁ b₂).card : ℝ) := by
        rw [hIn12]; exact_mod_cast Finset.card_pos.mpr hne1
      rw [hsOut, add_zero, if_neg (ne_of_gt hsIn), div_self (ne_of_gt hsIn)]
    have hpi21 : couplingPurity R P b₂ b₁ = 1 := by
      unfold couplingPurity
      dsimp only
      have hsOut : ((sharedOutProbe R P b₂ b₁).card : ℝ) = 0 := by rw [hout21]; simp
      have hsIn : (0 : ℝ) < ((sharedInProbe R P b₂ b₁).card : ℝ) := by
        rw [hIn21]; exact_mod_cast Finset.card_pos.mpr hne1
      rw [hsOut, add_zero, if_neg (ne_of_gt hsIn), div_self (ne_of_gt hsIn)]
    have hpass1 : PassesPurityLaw R P τ b₁ := by
      refine ⟨hne1, ?_⟩
      intro b hsub
      by_cases hb1 : b = b₁
      · exact hsub.1 hb1
      · by_cases hb2 : b = b₂
        · subst hb2
          have hlt := hsub.2.2
          rw [hpi12] at hlt
          linarith
        · exact (hother b hb1 hb2).1 hsub
    have hpass2 : PassesPurityLaw R P τ b₂ := by
      refine ⟨by rwa [← heq], ?_⟩
      intro b hsub
      by_cases hb2 : b = b₂
      · exact hsub.1 hb2
      · by_cases hb1 : b = b₁
        · subst hb1
          have hlt := hsub.2.2
          rw [hpi21] at hlt
          linarith
        · exact (hother b hb1 hb2).2 hsub
    exact ⟨hpi12, hpi21, hpass1, hpass2⟩
  · -- (c)
    intro R P τ hτ0 c b hne hsub hgap
    set sIn : ℝ := ((sharedInProbe R P c b).card : ℝ)
    set sOut : ℝ := ((sharedOutProbe R P c b).card : ℝ)
    have hIn0 : 0 ≤ sIn := Nat.cast_nonneg _
    have hOut0 : 0 ≤ sOut := Nat.cast_nonneg _
    have hpi_lt : couplingPurity R P c b < τ := by
      unfold couplingPurity
      dsimp only
      split_ifs with h0
      · exact hτ0
      · have hpos : 0 < sIn + sOut := lt_of_le_of_ne (add_nonneg hIn0 hOut0) (Ne.symm h0)
        rw [div_lt_iff₀ hpos]
        linarith
    have htwin : IsTwinTemplateSubsumer R P τ c b := ⟨hne, hsub, hpi_lt⟩
    exact ⟨hpi_lt, htwin, fun hp => hp.2 b htwin⟩
  · -- (d)
    intro R P τ c hempty hpass
    unfold PassesPurityLaw at hpass
    rw [hempty] at hpass
    exact Finset.not_nonempty_empty hpass.1
  · -- (e)
    intro η r c_keep dt K hη hr hK hFP
    have hkeep : clrDrift η r c_keep K = 0 := by
      unfold clrDrift
      rw [hFP]
      ring
    have heuler_keep : clrEulerStep η r c_keep dt K = K := by
      unfold clrEulerStep
      rw [hkeep]
      ring
    have hcool : clrDrift η r 0 K = -(2 * η * K / r) := by
      unfold clrDrift
      ring
    have hcool_neg : clrDrift η r 0 K < 0 := by
      rw [hcool]
      have hpos : 0 < 2 * η * K / r := div_pos (mul_pos (mul_pos two_pos hη) hK) hr
      linarith
    refine ⟨hkeep, heuler_keep, hcool, hcool_neg, ?_⟩
    intro hdt hstep
    unfold clrEulerStep
    rw [hcool]
    have hfactor : K + dt * -(2 * η * K / r) = (1 - 2 * η * dt / r) * K := by ring
    rw [hfactor]
    have hstep_pos : 0 < 2 * η * dt / r := div_pos (mul_pos (mul_pos two_pos hη) hdt) hr
    constructor
    · exact mul_pos (by linarith) hK
    · nlinarith
  · -- (f)
    intro s₁ s₂ τ_q3 h_pred h_ent τ_nll hs1 hτq
    have hs1ne : s₁ ≠ 0 := ne_of_gt hs1
    refine ⟨?_, ?_, ?_⟩
    · intro heq
      unfold q3Margin
      rw [if_neg hs1ne, heq, sub_self, zero_div]
      exact hτq
    · intro hle
      unfold q3Margin
      rw [if_neg hs1ne, le_div_iff₀ hs1]
      linarith
    · intro hp he
      linarith

/-! ## Section 4 — Concrete Finite Non-Vacuity Witness (Discharging All Empirical Regimes) -/

/-- **THEOREM 5 — Concrete Non-Vacuity Witness for Theorems 1–4.**
Kernel-checks explicit finite witnesses for all stated regimes of Theorems 1–4:
1. Illustrative dilution witness (`B = 32, D = 2, m = 2, α = 1, δ = 1/4`):
   coarse centroid gives `1/16 < 1/4` while token-max gives `1 > 1/4`.
2. Illustrative two-mention tie witness (`N = 16`): unpadded unicity sharpness collapses to `0`
   (`sh^4 = 0`), while basin energy yields exact `PR = 2`, `conc = 1/2 > 0`, and `basinEnergy = 1/2`
   on both mentions vs `0` on background blocks.
3. Exact purity separation witness at `τ = 2/3` over `N = 2` blocks:
   - Pure same-entity two-mention (`|S_in| = 2, |S_out| = 0`): `passesV15` rejects BOTH blocks,
     whereas `PassesPurityLaw` gives `π = 1 ≥ 2/3` and ACCEPTS BOTH;
   - Boundary same-entity with 1 stray shared word (`|S_in| = 2, |S_out| = 1`): `π = 2/3 ≥ 2/3` ACCEPTS;
   - Twin-template unrelated revision (`|S_in| = 2, |S_out| = 4`): `π = 1/3 < 2/3` REJECTS;
   - Twin-template absent query (`|S_in| = 3, |S_out| = 4`): `π = 3/7 < 2/3` REJECTS.
4. Runtime-parameter living `CLR` witness (`η = 65/100`, `r = 692/100`, `dt = 1`, `K = 12/5`):
   - Attainable keep-alignment `c_keep = 1 ∈ [0, 1]`: by `scha_fixed_point_exists` (`r/2 = 346/100 > 2`),
     there exists `K* > 0` with `clrDrift (65/100) (692/100) 1 K* = 0` and `clrEulerStep = K*`;
   - Contradicted cooling (`c = 0`) from `K = 12/5`: exact first Euler step `3372 / 1730`
     (`≈ 1.949133`) strictly in `(0, 12/5)`;
   - Semantic `Q3` tie-breaker at `τ_q3 = 22/100`: symmetric `q3Margin 1 1 = 0 < 22/100` vs
     two-role asymmetric `q3Margin 1 (1/3) = 2/3 ≥ 22/100`. -/
theorem persistent_memory_v151_concrete_nonvacuity_witness :
    -- 1. Dilution inversion vs token-max recovery (B=32, m=2, α=1, δ=1/4)
    (let q := e0 (by decide : 0 < 2)
     let tgt := dilutedTargetBlock (B := 32) (by decide : 1 < 2) 2 (1 : ℝ)
     let dist := uniformDistractorBlock (B := 32) (by decide : 1 < 2) (1 / 4 : ℝ)
     centroidScore q tgt = 1 / 16 ∧
     centroidScore q dist = 1 / 4 ∧
     centroidScore q tgt < centroidScore q dist ∧
     tokenMaxScore (by decide : 0 < 32) q dist < tokenMaxScore (by decide : 0 < 32) q tgt)
    ∧
    -- 2. Two-mention unpadded unicity collapse (0) vs basin concentration (1/2) at N=16
    (let ex : Fin 16 → ℝ := fun b => if b = ⟨0, by decide⟩ ∨ b = ⟨5, by decide⟩ then 1 else 0
     unicityGate 1 1 (1 / 1000 : ℝ) = 0 ∧
     participationRatioVec (fun b => (ex b) ^ 2) = 2 ∧
     basinConcentration ex = 1 / 2 ∧
     basinEnergy ex ⟨0, by decide⟩ = 1 / 2 ∧
     basinEnergy ex ⟨5, by decide⟩ = 1 / 2 ∧
     basinEnergy ex ⟨1, by decide⟩ = 0)
    ∧
    -- 3. Same-entity (π = 1 and boundary π = 2/3) vs twin-template Lighthouse (π = 1/3) & Absent (π = 3/7)
    (let P_same : Finset ℕ := {0, 1}
     let R_same : Fin 2 → Finset ℕ := fun b => if b = 0 then {0, 1, 10} else {0, 1, 20}
     let R_bnd : Fin 2 → Finset ℕ := fun b => if b = 0 then {0, 1, 2, 10} else {0, 1, 2, 20}
     let P_lh : Finset ℕ := {0, 1, 99}
     let R_lh : Fin 2 → Finset ℕ := fun b => if b = 0 then {0, 1, 2, 3, 4, 5, 10} else {0, 1, 2, 3, 4, 5, 20}
     let P_abs : Finset ℕ := {0, 1, 2, 99}
     let R_abs : Fin 2 → Finset ℕ := fun b => if b = 0 then {0, 1, 2, 3, 4, 5, 6, 10} else {0, 1, 2, 3, 4, 5, 6, 20}
     (¬ passesV15 (fun b => R_same b ∩ P_same) 0 ∧ ¬ passesV15 (fun b => R_same b ∩ P_same) 1) ∧
     (couplingPurity R_same P_same 0 1 = 1 ∧
      PassesPurityLaw R_same P_same (2 / 3 : ℝ) 0 ∧
      PassesPurityLaw R_same P_same (2 / 3 : ℝ) 1) ∧
     (couplingPurity R_bnd P_same 0 1 = 2 / 3 ∧ PassesPurityLaw R_bnd P_same (2 / 3 : ℝ) 0) ∧
     (couplingPurity R_lh P_lh 0 1 = 1 / 3 ∧ ¬ PassesPurityLaw R_lh P_lh (2 / 3 : ℝ) 0) ∧
     (couplingPurity R_abs P_abs 0 1 = 3 / 7 ∧ ¬ PassesPurityLaw R_abs P_abs (2 / 3 : ℝ) 0))
    ∧
    -- 4. Runtime-parameter living CLR witness (η = 65/100, r = 692/100, attainable c_keep = 1 ∈ [0, 1]) + Q3 tie-breaker
    ((∃ K_star : ℝ, 0 < K_star ∧
        clrDrift (65 / 100 : ℝ) (692 / 100 : ℝ) 1 K_star = 0 ∧
        clrEulerStep (65 / 100 : ℝ) (692 / 100 : ℝ) 1 1 K_star = K_star) ∧
     clrDrift (65 / 100 : ℝ) (692 / 100 : ℝ) 0 (12 / 5 : ℝ) = -(156 / 346 : ℝ) ∧
     clrEulerStep (65 / 100 : ℝ) (692 / 100 : ℝ) 0 1 (12 / 5 : ℝ) = 3372 / 1730 ∧
     0 < clrEulerStep (65 / 100 : ℝ) (692 / 100 : ℝ) 0 1 (12 / 5 : ℝ) ∧
     clrEulerStep (65 / 100 : ℝ) (692 / 100 : ℝ) 0 1 (12 / 5 : ℝ) < (12 / 5 : ℝ) ∧
     q3Margin (1 : ℝ) 1 < (22 / 100 : ℝ) ∧
     (22 / 100 : ℝ) ≤ q3Margin (1 : ℝ) (1 / 3 : ℝ)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- 1
    have h1 := coarse_centroid_dilution_and_two_mention_unicity_failure.1
      (B := 32) (D := 2) (by decide) (by decide) (m := 2) (by decide) (by decide)
      (α := (1 : ℝ)) (δ := (1 / 4 : ℝ)) (by norm_num) (by norm_num) (by norm_num)
    refine ⟨?_, h1.2.1, h1.2.2.1, h1.2.2.2.1⟩
    rw [h1.1]; norm_num
  · -- 2
    have h3 := fine_grained_token_and_basin_recovery_law.2
      (N := 16) (by decide) ⟨0, by decide⟩ ⟨5, by decide⟩ (by decide) (x := (1 : ℝ)) (by norm_num)
    have hgate : unicityGate 1 1 (1 / 1000 : ℝ) = 0 := by
      unfold unicityGate unicitySharpness; norm_num
    refine ⟨hgate, h3.1, ?_, ?_, ?_, ?_⟩
    · rw [h3.2.1]; norm_num
    · rw [h3.2.2.2.1]; norm_num
    · rw [h3.2.2.2.2.1]; norm_num
    · exact (h3.2.2.2.2.2.2 ⟨1, by decide⟩ (by decide) (by decide)).1
  · -- 3
    let P_same : Finset ℕ := {0, 1}
    let R_same : Fin 2 → Finset ℕ := fun b => if b = 0 then {0, 1, 10} else {0, 1, 20}
    let R_bnd : Fin 2 → Finset ℕ := fun b => if b = 0 then {0, 1, 2, 10} else {0, 1, 2, 20}
    let P_lh : Finset ℕ := {0, 1, 99}
    let R_lh : Fin 2 → Finset ℕ := fun b => if b = 0 then {0, 1, 2, 3, 4, 5, 10} else {0, 1, 2, 3, 4, 5, 20}
    let P_abs : Finset ℕ := {0, 1, 2, 99}
    let R_abs : Fin 2 → Finset ℕ := fun b => if b = 0 then {0, 1, 2, 3, 4, 5, 6, 10} else {0, 1, 2, 3, 4, 5, 6, 20}
    have hM_same : R_same 0 ∩ P_same = R_same 1 ∩ P_same := by decide
    have hdead := symmetric_rare_subsumption_deadlock_and_indistinguishability_failure.2.1
      (fun b => R_same b ∩ P_same) 0 1 (by decide) hM_same
    have hsame := coupling_purity_disambiguation_and_immunity_law.2.1
      R_same P_same (τ := (2 / 3 : ℝ)) (by norm_num) (by norm_num) 0 1 (by decide)
      (by decide) hM_same (by decide)
      (fun b h0 h1 => by fin_cases b <;> contradiction)
    have hbnd_in : (sharedInProbe R_bnd P_same 0 1).card = 2 := by decide
    have hbnd_out : (sharedOutProbe R_bnd P_same 0 1).card = 1 := by decide
    have hbnd_pi : couplingPurity R_bnd P_same 0 1 = 2 / 3 := by
      unfold couplingPurity; dsimp only; rw [hbnd_in, hbnd_out]; norm_num
    have hbnd_pass : PassesPurityLaw R_bnd P_same (2 / 3 : ℝ) 0 := by
      refine ⟨by decide, ?_⟩
      intro b hsub
      fin_cases b
      · exact hsub.1 rfl
      · have hlt : couplingPurity R_bnd P_same 0 1 < 2 / 3 := hsub.2.2
        rw [hbnd_pi] at hlt
        linarith
    have hlh_in : (sharedInProbe R_lh P_lh 0 1).card = 2 := by decide
    have hlh_out : (sharedOutProbe R_lh P_lh 0 1).card = 4 := by decide
    have hlh_pi : couplingPurity R_lh P_lh 0 1 = 1 / 3 := by
      unfold couplingPurity; dsimp only; rw [hlh_in, hlh_out]; norm_num
    have hlh_rej := (coupling_purity_disambiguation_and_immunity_law.2.2.1
      R_lh P_lh (τ := (2 / 3 : ℝ)) (by norm_num) 0 1 (by decide) (by decide)
      (by rw [hlh_in, hlh_out]; norm_num)).2.2
    have habs_in : (sharedInProbe R_abs P_abs 0 1).card = 3 := by decide
    have habs_out : (sharedOutProbe R_abs P_abs 0 1).card = 4 := by decide
    have habs_pi : couplingPurity R_abs P_abs 0 1 = 3 / 7 := by
      unfold couplingPurity; dsimp only; rw [habs_in, habs_out]; norm_num
    have habs_rej := (coupling_purity_disambiguation_and_immunity_law.2.2.1
      R_abs P_abs (τ := (2 / 3 : ℝ)) (by norm_num) 0 1 (by decide) (by decide)
      (by rw [habs_in, habs_out]; norm_num)).2.2
    exact ⟨hdead, ⟨hsame.1, hsame.2.2.1, hsame.2.2.2⟩, ⟨hbnd_pi, hbnd_pass⟩, ⟨hlh_pi, hlh_rej⟩, ⟨habs_pi, habs_rej⟩⟩
  · -- 4
    obtain ⟨K_star, hKpos, hKeq⟩ := Foundation.Rung0.scha_fixed_point_exists (c := (692 / 100 : ℝ) / 2) (by norm_num)
    have hFP_star : (1 : ℝ) * Bessel.R0 K_star = 2 * K_star / (692 / 100 : ℝ) := by
      calc (1 : ℝ) * Bessel.R0 K_star
          = Bessel.R0 K_star := one_mul _
        _ = 2 * ((692 / 100 : ℝ) / 2 * Bessel.R0 K_star) / (692 / 100 : ℝ) := by ring
        _ = 2 * K_star / (692 / 100 : ℝ) := by rw [← hKeq]
    have hstar := (coupling_purity_disambiguation_and_immunity_law (N := 1) (U := ℕ)).2.2.2.2.1
      (65 / 100 : ℝ) (692 / 100 : ℝ) 1 1 K_star (by norm_num) (by norm_num) hKpos hFP_star
    have hcool_drv : clrDrift (65 / 100 : ℝ) (692 / 100 : ℝ) 0 (12 / 5 : ℝ) = -(156 / 346 : ℝ) := by
      unfold clrDrift; norm_num
    have hcool_step : clrEulerStep (65 / 100 : ℝ) (692 / 100 : ℝ) 0 1 (12 / 5 : ℝ) = 3372 / 1730 := by
      unfold clrEulerStep; rw [hcool_drv]; norm_num
    have hq3 := (coupling_purity_disambiguation_and_immunity_law (N := 1) (U := ℕ)).2.2.2.2.2
      (1 : ℝ) 1 (22 / 100 : ℝ) 1 5 (35 / 10 : ℝ) (by norm_num) (by norm_num)
    have hq3_a := (coupling_purity_disambiguation_and_immunity_law (N := 1) (U := ℕ)).2.2.2.2.2
      (1 : ℝ) (1 / 3 : ℝ) (22 / 100 : ℝ) 1 5 (35 / 10 : ℝ) (by norm_num) (by norm_num)
    refine ⟨⟨K_star, hKpos, hstar.1, hstar.2.1⟩, hcool_drv, hcool_step, ?_, ?_, hq3.1 rfl, hq3_a.2.1 (by norm_num)⟩
    · rw [hcool_step]; norm_num
    · rw [hcool_step]; norm_num

/-! ## Section 5 — Foundation NodeMeta Declarations (`root := .mathematics`, `rung := 0`) -/

section RegisteredNodes

def node_coarse_centroid_dilution_and_two_mention_unicity_failure : NodeMeta :=
  { decl := ``coarse_centroid_dilution_and_two_mention_unicity_failure,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAILURE THEOREM 1 (FINITE-DIM CENTROID DILUTION & UNPADDED UNICITY TIE): 1/B block-mean averaging strictly inverts target vs uniform-distractor rank whenever (m/B)α < δ < α (placing K ≥ M_coarse distractors above target while tokenMaxScore strictly favors target α > δ), AND any two-mention tie at global max E > 0 collapses unpadded (erase b₁) unicity sharpness sh = 0 and sh^4 energy to 0 identically",
    paper := "Foundation/Rung0_Substrate/PersistentMemoryRevisionAndCoMentionLaws.lean (Part 1)" }

def node_symmetric_rare_subsumption_deadlock_and_indistinguishability_failure : NodeMeta :=
  { decl := ``symmetric_rare_subsumption_deadlock_and_indistinguishability_failure,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAILURE THEOREM 2 (PAIRWISE SUBSUMPTION DEADLOCK & PERMUTATION-SYMMETRY OBSTRUCTION): strict pairwise non-subsumption rejects any subset mention (M b₁ ⊆ M b₂) and deadlocks both mentions when M b₁ = M b₂; matched-set functionals are extensionally blind; moreover couplingPurity and PassesPurityLaw are strictly invariant under any token bijection σ : U ≃ U (showing S_out = ∅ complete-predicate ties require semantic/surprisal asymmetry)",
    paper := "Foundation/Rung0_Substrate/PersistentMemoryRevisionAndCoMentionLaws.lean (Part 1)" }

def node_fine_grained_token_and_basin_recovery_law : NodeMeta :=
  { decl := ``fine_grained_token_and_basin_recovery_law,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SUCCESS THEOREM 3 (TOKEN-MAX SEPARATION, UNION RETENTION & PR=2 BASIN CONCENTRATION): exact token-max scoring eliminates 1/B centroid dilution (tokenMaxScore b* = α > δ) and set-union with rarePairHits preserves membership of any hit b*; on N ≥ 9 blocks with uniform excess x > 0 on two mentions b₁ ≠ b₂, PR = 2 yields exact basin concentration 1 - 8/N > 0 and positive basin energy (1 - 8/N)x² on both mentions vs 0 on background",
    paper := "Foundation/Rung0_Substrate/PersistentMemoryRevisionAndCoMentionLaws.lean (Part 2)" }

def node_coupling_purity_disambiguation_and_immunity_law : NodeMeta :=
  { decl := ``coupling_purity_disambiguation_and_immunity_law,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SUCCESS THEOREM 4 (COUPLING PURITY, Q3/SURPRISAL TIE-BREAKER & CLR COOLING): defines π = |S_in|/(|S_in|+|S_out|) ∈ [0,1]; proves π = 1 iff S_in ≠ ∅ ∧ S_out = ∅ (breaking two-mention deadlock when no other twin-template subsumer exists) while rejecting twin-template subsumers ((1-τ)|S_in| < τ|S_out|) and zero-match probes; pairs with Q3 semantic asymmetry & surprisal separation for S_out = ∅ ties, plus Foundation.Rung0.clrDrift equilibrium zero-drift and c = 0 Euler contraction",
    paper := "Foundation/Rung0_Substrate/PersistentMemoryRevisionAndCoMentionLaws.lean (Part 2)" }

def node_persistent_memory_v151_concrete_nonvacuity_witness : NodeMeta :=
  { decl := ``persistent_memory_v151_concrete_nonvacuity_witness,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CONCRETE NON-VACUITY WITNESS (THEOREMS 1-4): kernel-checks illustrative B=32 dilution inversion vs token-max, N=16 unpadded unicity (0) vs basin (PR=2, conc=1/2), τ=2/3 purity cliff (π=1 and boundary π=2/3 accept vs π=1/3 and π=3/7 reject), Q3 tie-breaker (0 < 0.22 ≤ 2/3), and literal runtime CLR parameters (η=0.65, r=6.92, attainable c_keep=1 fixed point via scha_fixed_point_exists, and c=0 step 12/5 -> 3372/1730 ≈ 1.949133)",
    paper := "Foundation/Rung0_Substrate/PersistentMemoryRevisionAndCoMentionLaws.lean (Part 3)" }

end RegisteredNodes

end

end Foundation.Rung0.PersistentMemoryRevisionAndCoMentionLaws

#print axioms Foundation.Rung0.PersistentMemoryRevisionAndCoMentionLaws.coarse_centroid_dilution_and_two_mention_unicity_failure
#print axioms Foundation.Rung0.PersistentMemoryRevisionAndCoMentionLaws.symmetric_rare_subsumption_deadlock_and_indistinguishability_failure
#print axioms Foundation.Rung0.PersistentMemoryRevisionAndCoMentionLaws.fine_grained_token_and_basin_recovery_law
#print axioms Foundation.Rung0.PersistentMemoryRevisionAndCoMentionLaws.coupling_purity_disambiguation_and_immunity_law
#print axioms Foundation.Rung0.PersistentMemoryRevisionAndCoMentionLaws.persistent_memory_v151_concrete_nonvacuity_witness
