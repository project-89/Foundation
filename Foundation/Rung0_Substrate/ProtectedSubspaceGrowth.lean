/-
Rung 0 scratch -- protected-subspace growth from a genuinely novel cue.

Given a finite orthonormal protected family, its protected innovation is orthogonal to every
protected cue.  When that innovation is nonzero, adjoining its normalization produces an
orthonormal family with exactly one additional dimension.  The old protected span embeds in the
new span, the proposed cue belongs to the new span, and finite-dimensional capacity remains bounded
by the ambient finrank.

The final section instantiates the universal nested-richness model with protected finrank.  This is
a conditional semantic model.  A physical device's measured richness is connected to protected
rank only through the explicit `ProtectedRankRichnessBridge`; no device, PAS, NPD instrument, or
thermodynamic identification is inferred here.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.ProtectedInnovationUpdate
import Foundation.Rung0_Substrate.UniversalCoherenceProduction

namespace Foundation.Rung0
namespace ProtectedSubspaceGrowth

open Foundation.Meta

noncomputable section

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-! ## One genuinely new protected direction -/

/-- The finite linear subspace currently protected by an orthonormal cue family. -/
def protectedSpan {n : ℕ} (cue : Fin n → V) : Submodule ℝ V :=
  Submodule.span ℝ (Set.range cue)

/-- Put the normalized protected innovation at index zero and shift the old family by one. -/
def extendedProtectedCue {n : ℕ} (cue : Fin n → V) (newCue : V) : Fin (n + 1) → V :=
  Fin.cases (NormedSpace.normalize (protectedInnovation cue newCue)) cue

@[simp] theorem extendedProtectedCue_zero {n : ℕ} (cue : Fin n → V) (newCue : V) :
    extendedProtectedCue cue newCue 0 =
      NormedSpace.normalize (protectedInnovation cue newCue) := by
  rfl

@[simp] theorem extendedProtectedCue_succ {n : ℕ} (cue : Fin n → V) (newCue : V)
    (i : Fin n) :
    extendedProtectedCue cue newCue i.succ = cue i := by
  rfl

/-- Nonzero protected innovation extends an orthonormal family by one orthonormal direction. -/
theorem extendedProtectedCue_orthonormal {n : ℕ}
    (cue : Fin n → V) (newCue : V)
    (hcue : Orthonormal ℝ cue)
    (hinnovation : protectedInnovation cue newCue ≠ 0) :
    Orthonormal ℝ (extendedProtectedCue cue newCue) := by
  rw [orthonormal_iff_ite]
  intro i j
  refine Fin.cases ?_ (fun i ↦ ?_) i
  · refine Fin.cases ?_ (fun j ↦ ?_) j
    · rw [extendedProtectedCue_zero, real_inner_self_eq_norm_sq,
        NormedSpace.norm_normalize hinnovation]
      norm_num
    · rw [extendedProtectedCue_zero, extendedProtectedCue_succ]
      simp only [NormedSpace.normalize, real_inner_smul_left]
      rw [protectedInnovation_orthogonal cue newCue hcue j, mul_zero]
      simp
      exact (Fin.succ_ne_zero j).symm
  · refine Fin.cases ?_ (fun j ↦ ?_) j
    · rw [extendedProtectedCue_succ, extendedProtectedCue_zero, real_inner_comm]
      simp only [NormedSpace.normalize, real_inner_smul_left]
      rw [protectedInnovation_orthogonal cue newCue hcue i, mul_zero]
      simp
    · simpa using (orthonormal_iff_ite.mp hcue i j)

/-- Every old protected direction remains in the extended protected span. -/
theorem protectedSpan_le_extendedProtectedSpan {n : ℕ}
    (cue : Fin n → V) (newCue : V) :
    protectedSpan cue ≤ protectedSpan (extendedProtectedCue cue newCue) := by
  apply Submodule.span_mono
  rintro x ⟨i, rfl⟩
  exact ⟨i.succ, by simp⟩

/-- The normalized innovation itself is a generator of the extended protected span. -/
theorem normalize_innovation_mem_extendedProtectedSpan {n : ℕ}
    (cue : Fin n → V) (newCue : V) :
    NormedSpace.normalize (protectedInnovation cue newCue) ∈
      protectedSpan (extendedProtectedCue cue newCue) := by
  apply Submodule.subset_span
  exact ⟨0, by simp⟩

/-- A nonzero innovation belongs to the extended protected span. -/
theorem innovation_mem_extendedProtectedSpan {n : ℕ}
    (cue : Fin n → V) (newCue : V) :
    protectedInnovation cue newCue ∈ protectedSpan (extendedProtectedCue cue newCue) := by
  rw [← NormedSpace.norm_smul_normalize (protectedInnovation cue newCue)]
  exact Submodule.smul_mem _ _
    (normalize_innovation_mem_extendedProtectedSpan cue newCue)

/-- The proposed cue is represented by the extended protected span: its old projection is already
protected, and its innovation is the newly adjoined direction. -/
theorem newCue_mem_extendedProtectedSpan {n : ℕ}
    (cue : Fin n → V) (newCue : V) :
    newCue ∈ protectedSpan (extendedProtectedCue cue newCue) := by
  have hprojection : protectedProjection cue newCue ∈
      protectedSpan (extendedProtectedCue cue newCue) :=
    protectedSpan_le_extendedProtectedSpan cue newCue
      (protectedProjection_mem_span cue newCue)
  have hinnovation_mem := innovation_mem_extendedProtectedSpan cue newCue
  have hsum := Submodule.add_mem _ hprojection hinnovation_mem
  simpa [protectedInnovation] using hsum

/-! ## Exact rank growth and capacity -/

theorem protectedSpan_finrank {n : ℕ} (cue : Fin n → V)
    (hcue : Orthonormal ℝ cue) :
    Module.finrank ℝ (protectedSpan cue) = n := by
  unfold protectedSpan
  exact (finrank_span_eq_card hcue.linearIndependent).trans (Fintype.card_fin n)

/-- Adjoining a nonzero protected innovation increases protected finrank by exactly one. -/
theorem extendedProtectedSpan_finrank_eq_succ {n : ℕ}
    (cue : Fin n → V) (newCue : V)
    (hcue : Orthonormal ℝ cue)
    (hinnovation : protectedInnovation cue newCue ≠ 0) :
    Module.finrank ℝ (protectedSpan (extendedProtectedCue cue newCue)) =
      Module.finrank ℝ (protectedSpan cue) + 1 := by
  rw [protectedSpan_finrank cue hcue,
    protectedSpan_finrank (extendedProtectedCue cue newCue)
      (extendedProtectedCue_orthonormal cue newCue hcue hinnovation)]

theorem extendedProtectedSpan_finrank_eq_succ_of_not_mem {n : ℕ}
    (cue : Fin n → V) (newCue : V)
    (hcue : Orthonormal ℝ cue)
    (hnovel : newCue ∉ protectedSpan cue) :
    Module.finrank ℝ (protectedSpan (extendedProtectedCue cue newCue)) =
      Module.finrank ℝ (protectedSpan cue) + 1 :=
  extendedProtectedSpan_finrank_eq_succ cue newCue hcue
    (protectedInnovation_ne_zero_of_not_mem_span cue newCue hnovel)

/-- The protected-span inclusion is strict, not merely an index-set enlargement. -/
theorem protectedSpan_lt_extendedProtectedSpan {n : ℕ}
    (cue : Fin n → V) (newCue : V)
    (hcue : Orthonormal ℝ cue)
    (hinnovation : protectedInnovation cue newCue ≠ 0) :
    protectedSpan cue < protectedSpan (extendedProtectedCue cue newCue) := by
  apply Submodule.lt_of_le_of_finrank_lt_finrank
    (protectedSpan_le_extendedProtectedSpan cue newCue)
  rw [extendedProtectedSpan_finrank_eq_succ cue newCue hcue hinnovation]
  omega

/-- A cue outside the old protected span gives the same exact one-dimensional growth conclusion. -/
theorem protectedSpan_lt_extendedProtectedSpan_of_not_mem {n : ℕ}
    (cue : Fin n → V) (newCue : V)
    (hcue : Orthonormal ℝ cue)
    (hnovel : newCue ∉ protectedSpan cue) :
    protectedSpan cue < protectedSpan (extendedProtectedCue cue newCue) := by
  exact protectedSpan_lt_extendedProtectedSpan cue newCue hcue
    (protectedInnovation_ne_zero_of_not_mem_span cue newCue hnovel)

/-- Finite-dimensional matter imposes the exact ambient capacity ceiling after growth. -/
theorem extendedProtectedCue_card_le_finrank [FiniteDimensional ℝ V] {n : ℕ}
    (cue : Fin n → V) (newCue : V)
    (hcue : Orthonormal ℝ cue)
    (hinnovation : protectedInnovation cue newCue ≠ 0) :
    n + 1 ≤ Module.finrank ℝ V := by
  simpa using orthonormal_address_capacity_le_finrank
    (extendedProtectedCue cue newCue)
    (extendedProtectedCue_orthonormal cue newCue hcue hinnovation)

/-! ## Protected rank as an explicit conditional richness model -/

/-- Instantiate the universal nested-richness model with a protected subspace's finrank. -/
def protectedRankRichness (base beta : ℝ) (P : Submodule ℝ V) : ℝ :=
  UniversalCoherence.nestedStructuralRichness base beta (Module.finrank ℝ P)

/-- The corresponding semantic coherence capital. -/
def protectedRankCapital (alignment base beta : ℝ) (P : Submodule ℝ V) : ℝ :=
  capital alignment (protectedRankRichness base beta P)

/-- Exact semantic richness increment contributed by one nonzero protected innovation. -/
theorem protectedRankRichness_extended_eq_add {n : ℕ}
    (cue : Fin n → V) (newCue : V) (base beta : ℝ)
    (hcue : Orthonormal ℝ cue)
    (hinnovation : protectedInnovation cue newCue ≠ 0) :
    protectedRankRichness base beta (protectedSpan (extendedProtectedCue cue newCue)) =
      protectedRankRichness base beta (protectedSpan cue) + base * beta := by
  unfold protectedRankRichness UniversalCoherence.nestedStructuralRichness
    UniversalCoherence.depthMultiplier
  rw [extendedProtectedSpan_finrank_eq_succ cue newCue hcue hinnovation]
  push_cast
  ring

/-- At fixed alignment, one nonzero innovation adds exactly `alignment * base * beta` capital in
the protected-rank model.  No physical-richness identification is made by this identity. -/
theorem protectedRankCapital_extended_eq_add {n : ℕ}
    (cue : Fin n → V) (newCue : V) (alignment base beta : ℝ)
    (hcue : Orthonormal ℝ cue)
    (hinnovation : protectedInnovation cue newCue ≠ 0) :
    protectedRankCapital alignment base beta
        (protectedSpan (extendedProtectedCue cue newCue)) =
      protectedRankCapital alignment base beta (protectedSpan cue) +
        alignment * base * beta := by
  unfold protectedRankCapital capital
  rw [protectedRankRichness_extended_eq_add cue newCue base beta hcue hinnovation]
  ring

theorem protectedRankCapital_extended_mono {n : ℕ}
    (cue : Fin n → V) (newCue : V) (alignment base beta : ℝ)
    (hcue : Orthonormal ℝ cue)
    (hinnovation : protectedInnovation cue newCue ≠ 0)
    (halignment : 0 ≤ alignment) (hbase : 0 ≤ base) (hbeta : 0 ≤ beta) :
    protectedRankCapital alignment base beta (protectedSpan cue) ≤
      protectedRankCapital alignment base beta
        (protectedSpan (extendedProtectedCue cue newCue)) := by
  rw [protectedRankCapital_extended_eq_add cue newCue alignment base beta hcue hinnovation]
  exact le_add_of_nonneg_right (mul_nonneg (mul_nonneg halignment hbase) hbeta)

/-- Explicit bridge obligation: a physical richness observable equals the chosen protected-rank
richness model.  This record does not establish the equality for any substrate. -/
structure ProtectedRankRichnessBridge (S : Type*)
    (stateProtected : S → Submodule ℝ V) (physicalRichness : S → ℝ)
    (base beta : ℝ) : Prop where
  reflects : ∀ s,
    physicalRichness s = protectedRankRichness base beta (stateProtected s)

/-- Protected-rank inclusion makes the modeled richness nondecreasing when `base,beta ≥ 0`. -/
theorem protectedRankRichness_mono_of_le
    {base beta : ℝ} {P Q : Submodule ℝ V}
    [FiniteDimensional ℝ V]
    (hbase : 0 ≤ base) (hbeta : 0 ≤ beta) (hPQ : P ≤ Q) :
    protectedRankRichness base beta P ≤ protectedRankRichness base beta Q := by
  apply UniversalCoherence.nestedStructuralRichness_mono hbase le_rfl hbeta
  exact Submodule.finrank_mono hPQ

/-- Conditional capital growth from nondecreasing alignment and protected rank. -/
theorem protectedRankCapital_mono_of_le
    {alignment₀ alignment₁ base beta : ℝ} {P Q : Submodule ℝ V}
    [FiniteDimensional ℝ V]
    (halignment₀ : 0 ≤ alignment₀) (halignment : alignment₀ ≤ alignment₁)
    (hbase : 0 ≤ base) (hbeta : 0 ≤ beta) (hPQ : P ≤ Q) :
    protectedRankCapital alignment₀ base beta P ≤
      protectedRankCapital alignment₁ base beta Q := by
  unfold protectedRankCapital protectedRankRichness
  exact UniversalCoherence.nestedCapital_mono
    halignment₀ halignment hbase le_rfl hbeta (Submodule.finrank_mono hPQ)

/-- The explicit bridge transfers protected-rank growth to a physical richness ordering. -/
theorem physicalRichness_mono_of_rankBridge
    [FiniteDimensional ℝ V]
    {S : Type*} {stateProtected : S → Submodule ℝ V}
    {physicalRichness : S → ℝ} {base beta : ℝ}
    (bridge : ProtectedRankRichnessBridge S stateProtected physicalRichness base beta)
    {before after : S} (hbase : 0 ≤ base) (hbeta : 0 ≤ beta)
    (hprotected : stateProtected before ≤ stateProtected after) :
    physicalRichness before ≤ physicalRichness after := by
  rw [bridge.reflects before, bridge.reflects after]
  exact protectedRankRichness_mono_of_le hbase hbeta hprotected

/-- With the explicit rank-to-richness bridge, nondecreasing physical alignment and protected rank
imply nondecreasing physical coherence capital. -/
theorem physicalCapital_mono_of_rankBridge
    [FiniteDimensional ℝ V]
    {S : Type*} {stateProtected : S → Submodule ℝ V}
    {physicalRichness alignment : S → ℝ} {base beta : ℝ}
    (bridge : ProtectedRankRichnessBridge S stateProtected physicalRichness base beta)
    {before after : S}
    (halignment₀ : 0 ≤ alignment before)
    (halignment : alignment before ≤ alignment after)
    (hbase : 0 ≤ base) (hbeta : 0 ≤ beta)
    (hprotected : stateProtected before ≤ stateProtected after) :
    capital (alignment before) (physicalRichness before) ≤
      capital (alignment after) (physicalRichness after) := by
  rw [bridge.reflects before, bridge.reflects after]
  exact protectedRankCapital_mono_of_le
    halignment₀ halignment hbase hbeta hprotected

/-! ## Bounded theorem-graph surface -/

def node_physicalCapital_mono_of_rankBridge : NodeMeta :=
  { decl := ``physicalCapital_mono_of_rankBridge
    rung := 0
    kind := .proven
    root := .unrooted
    title := "PROTECTED-RANK CAPITAL BRIDGE: a supplied equality between physical richness and protected finrank, together with alignment and subspace monotonicity, yields nondecreasing two-sector capital; no substrate realizes the bridge here"
    paper := "ProtectedSubspaceGrowth.lean; UniversalCoherenceProduction.lean" }

end
end ProtectedSubspaceGrowth
end Foundation.Rung0
