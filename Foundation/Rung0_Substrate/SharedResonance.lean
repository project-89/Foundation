import Foundation.Rung0_Substrate.CoherenceCapitalPlatonicLohe
import Foundation.Rung0_Substrate.DrivenCoherenceAscent

/-!
# Shared coordinates and ordered measurements

An isometry may embed into a larger observation space. The shared part
retains its capital and pairwise response, even for a rectangular map.
A private residual survives as extra data only if there is room for it.
These identities do not assert the existence of a good empirical fit.
-/
namespace Foundation.Rung0.SharedResonance
open Foundation.Rung0.ZeroNNFrontier Foundation.Rung0.SpectralLoheNystrom
open Foundation.Rung0.CoherenceCapitalLohe Foundation.Rung0.DrivenCoherenceAscent
open scoped Matrix
noncomputable section
set_option autoImplicit false
variable {n d e : ℕ}
variable (Q : Matrix (Fin e) (Fin d) ℝ) (hQ : Qᵀ * Q = 1)
include hQ in
theorem inner (x y : Fin d → ℝ) :
    (Q *ᵥ x) ⬝ᵥ (Q *ᵥ y) = x ⬝ᵥ y := by
  rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, Matrix.mulVec_mulVec,
    hQ, Matrix.one_mulVec]

include hQ in
theorem gram (v : Fin n → Fin d → ℝ) :
    gramMatrix (fun i => Q *ᵥ v i) = gramMatrix v := by
  ext i j
  exact inner Q hQ (v i) (v j)

include hQ in
theorem spectral (v : Fin n → Fin d → ℝ) (K : Matrix (Fin n) (Fin n) ℝ) (p : ℝ) :
    spectralCoherenceCapital p K (fun i => Q *ᵥ v i) =
      spectralCoherenceCapital p K v := by
  unfold spectralCoherenceCapital alignmentObservable
  rw [gram Q hQ v]

include hQ in
theorem response (x y : Fin d → ℝ) (a : Profile) (η r k : ℝ) :
    rate a η r ((1 + (Q *ᵥ x) ⬝ᵥ (Q *ᵥ y)) / 2) k =
      rate a η r ((1 + x ⬝ᵥ y) / 2) k := by
  rw [inner Q hQ]

include hQ in
theorem readback_iff (x : Fin d → ℝ) (b : Fin e → ℝ) :
    Qᵀ *ᵥ (Q *ᵥ x + b) = x ↔ Qᵀ *ᵥ b = 0 := by
  rw [Matrix.mulVec_add, Matrix.mulVec_mulVec, hQ, Matrix.one_mulVec, add_eq_left]

theorem square_private (h : Q * Qᵀ = 1) (b : Fin e → ℝ) (hb : Qᵀ *ᵥ b = 0) :
    b = 0 := by
  have t := congrArg (fun z => Q *ᵥ z) hb
  simpa [Matrix.mulVec_mulVec, h] using t

def errorSq (x y : Fin d → ℝ) := ∑ j, (x j - y j)^2

theorem reverse_gap (u v x y : Fin d → ℝ) :
    errorSq u y + errorSq v x - (errorSq u x + errorSq v y) =
      2 * ((v - u) ⬝ᵥ (y - x)) := by
  simp only [errorSq, dotProduct, Pi.sub_apply, ← Finset.sum_add_distrib,
    ← Finset.sum_sub_distrib, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  ring

/-- Swapping the two times preserves the unordered second moment. -/
theorem swap_moment (x y : Fin d → ℝ) (i j : Fin d) :
    x i * x j + y i * y j = y i * y j + x i * x j := add_comm _ _

open Foundation.Meta

def node_inner : NodeMeta :=
  { decl := ``inner, rung := 0, kind := .proven, root := .mathematics,
    title := "An isometric embedding preserves pairwise inner products",
    paper := "SharedResonance.lean" }

def node_gram : NodeMeta :=
  { decl := ``gram, rung := 0, kind := .proven, root := .mathematics,
    title := "Embedded observations retain the full Gram matrix",
    paper := "SharedResonance.lean" }

def node_spectral : NodeMeta :=
  { decl := ``spectral, rung := 0, kind := .proven, root := .mathematics,
    title := "Spectral coherence capital is invariant under a shared isometric embedding",
    paper := "SharedResonance.lean" }

def node_response : NodeMeta :=
  { decl := ``response, rung := 0, kind := .proven, root := .mathematics,
    title := "CLR with shifted pairwise overlap commutes with a shared isometry",
    paper := "SharedResonance.lean" }

def node_readback_iff : NodeMeta :=
  { decl := ``readback_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "Shared readback is exact precisely for a private residual in the transpose kernel",
    paper := "SharedResonance.lean" }

def node_square_private : NodeMeta :=
  { decl := ``square_private, rung := 0, kind := .proven, root := .mathematics,
    title := "A surjective orthogonal chart admits no nonzero private residual",
    paper := "SharedResonance.lean" }

def node_reverse_gap : NodeMeta :=
  { decl := ``reverse_gap, rung := 0, kind := .proven, root := .mathematics,
    title := "Reversing a pair changes squared error by twice the signed displacement agreement",
    paper := "SharedResonance.lean" }

def node_swap_moment : NodeMeta :=
  { decl := ``swap_moment, rung := 0, kind := .proven, root := .mathematics,
    title := "Swapping two times preserves their uncentered second moment",
    paper := "SharedResonance.lean" }

end
end Foundation.Rung0.SharedResonance
