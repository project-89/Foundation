/-
Rung 0 (substrate) — the HELLMANN–FEYNMAN / slow-variable kernel on a FINITE ensemble:
  dF/dK = −⟨∂_K u⟩_Gibbs,   F(K) = −(1/β)·log ∑ᵢ e^{β·u(K,i)}.

THE PHYSICS (T1 kernel; `docs/LEARNING_THERMODYNAMICS_2026-07-02.md` §3-T1). When the slow
coupling `K` parametrizes the per-state observable `u(K, i)` (read `u = −H/K`, the per-state
coherence, as in `GibbsEntropy.lean`), the free energy `F = −(1/β)·log Z` differentiates in `K`
to MINUS the Gibbs average of the per-state derivative:
  dF/dK = −(1/β)·(1/Z)·∑ᵢ β·∂_K u·e^{β·u} = −⟨∂_K u⟩_β.
This is the finite-ensemble Hellmann–Feynman theorem, and it is what makes "learning = the slow
K-flow descends the AVERAGED free energy ⟨F⟩" a principled statement rather than a heuristic:
whatever descends ⟨∂_K u⟩ pointwise descends F. (The FULL unified functional F[θ,a,K] is
deliberately deferred — the doc's verdict is that the scalarized fixed-λ F is the wrong object;
only this kernel is claimed here.)

WHAT IS PROVEN (all `.proven`, kernel-certified, no sorry):
  • `gibbsFree_hasDerivAt`        — the kernel: `dF/dK = −(∑ᵢ u′ᵢ·e^{β·uᵢ})/(∑ᵢ e^{β·uᵢ})
                                    = −⟨∂_K u⟩` for β ≠ 0, given per-site `HasDerivAt` data.
  • `gibbsFree_linear_hasDerivAt` — the LINEAR-parametrization corollary `u(K,i) = K·vᵢ`:
                                    `dF/dK = −gibbsMean v (β·K)` — the tie to `GibbsEntropy`'s
                                    canonical `gibbsMean` (at effective inverse temperature βK).

CARRIED PHYSICS (NOT migrated): the continuum/quantum Hellmann–Feynman (∂_λ⟨ψ|H|ψ⟩ = ⟨∂_λ H⟩ on
Hilbert space), and the full T1 unified functional with its Lagrangian constraint form — both
live in the corpus/doc, deliberately out of kernel scope.

HONEST STATUS: `proven` (finite-ensemble form only; β ≠ 0 is required — at β = 0 the Lean
convention 1/0 = 0 makes F ≡ 0, so the identity is genuinely false there, not just unproven).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.GibbsEntropy

namespace Foundation.Rung0
open Foundation.Meta
open scoped BigOperators

variable {ι : Type*} [Fintype ι] [Nonempty ι]

/-- **The Hellmann–Feynman / slow-variable kernel (finite ensemble)**: for a `K`-parametrized
observable `u : ℝ → ι → ℝ` with per-site derivatives `u'` at `K₀`, the free energy
`F(K) = −(1/β)·log ∑ᵢ e^{β·u(K,i)}` satisfies
`dF/dK = −(∑ᵢ u′ᵢ·e^{β·u(K₀,i)})/(∑ᵢ e^{β·u(K₀,i)}) = −⟨∂_K u⟩_Gibbs`.
The chain rule pulls a factor `β` out of the log-derivative and the `−(1/β)` prefactor cancels
it — that cancellation is the content of the theorem. -/
theorem gibbsFree_hasDerivAt (β : ℝ) (hβ : β ≠ 0) (u : ℝ → ι → ℝ) (u' : ι → ℝ) (K₀ : ℝ)
    (hu : ∀ i, HasDerivAt (fun K => u K i) (u' i) K₀) :
    HasDerivAt (fun K => -(1/β) * Real.log (∑ i, Real.exp (β * u K i)))
      (-(∑ i, u' i * Real.exp (β * u K₀ i)) / (∑ i, Real.exp (β * u K₀ i))) K₀ := by
  -- the partition sum is positive (nonempty ensemble of positive Boltzmann weights)
  have hZpos : 0 < ∑ i, Real.exp (β * u K₀ i) :=
    Finset.sum_pos (fun i _ => Real.exp_pos _) Finset.univ_nonempty
  -- chain rule per site: d/dK e^{β·u(K,i)} = e^{β·u(K₀,i)}·(β·u′ᵢ)
  have hterm : ∀ i, HasDerivAt (fun K => Real.exp (β * u K i))
      (Real.exp (β * u K₀ i) * (β * u' i)) K₀ := fun i => ((hu i).const_mul β).exp
  have hsum : HasDerivAt (fun K => ∑ i, Real.exp (β * u K i))
      (∑ i, Real.exp (β * u K₀ i) * (β * u' i)) K₀ :=
    HasDerivAt.fun_sum (fun i _ => hterm i)
  have hlog : HasDerivAt (fun K => Real.log (∑ i, Real.exp (β * u K i)))
      ((∑ i, Real.exp (β * u K₀ i) * (β * u' i)) / (∑ i, Real.exp (β * u K₀ i))) K₀ :=
    hsum.log hZpos.ne'
  have hfin := hlog.const_mul (-(1/β))
  convert hfin using 1
  -- β cancels: ∑ e^{βu}·(β·u′) = β·∑ u′·e^{βu}
  have hswap : (∑ i, Real.exp (β * u K₀ i) * (β * u' i))
      = β * ∑ i, u' i * Real.exp (β * u K₀ i) := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by ring
  rw [hswap]
  -- atoms only from here (no exp-argument rewriting): S = numerator, Z = partition sum
  set S := ∑ i, u' i * Real.exp (β * u K₀ i)
  set Z := ∑ i, Real.exp (β * u K₀ i)
  have hZ : Z ≠ 0 := hZpos.ne'
  field_simp

/-- **Linear-parametrization corollary, tied to `gibbsMean`**: for `u(K, i) = K·vᵢ`,
`dF/dK = −⟨v⟩_{βK} = −gibbsMean v (β·K₀)` — the Gibbs mean of `GibbsEntropy.lean` at the
effective inverse temperature `β·K`. -/
theorem gibbsFree_linear_hasDerivAt (β : ℝ) (hβ : β ≠ 0) (v : ι → ℝ) (K₀ : ℝ) :
    HasDerivAt (fun K => -(1/β) * Real.log (∑ i, Real.exp (β * (K * v i))))
      (-(gibbsMean v (β * K₀))) K₀ := by
  have hu : ∀ i, HasDerivAt (fun K => K * v i) (v i) K₀ := fun i => hasDerivAt_mul_const (v i)
  have h := gibbsFree_hasDerivAt β hβ (fun K i => K * v i) v K₀ hu
  have hval : -(gibbsMean v (β * K₀))
      = -(∑ i, v i * Real.exp (β * (K₀ * v i))) / (∑ i, Real.exp (β * (K₀ * v i))) := by
    unfold gibbsMean gibbsZ
    simp only [mul_assoc]
    rw [neg_div]
  rw [hval]
  exact h

/-! ### Node records (unforgeable DAG entries) -/

/-- The Hellmann–Feynman kernel node. -/
def node_gibbsFree_hasDerivAt : NodeMeta :=
  { decl := ``gibbsFree_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "Hellmann–Feynman dF/dK = −⟨∂_K u⟩ (finite ensemble) — slow-K learning descends the averaged free energy; T1 kernel (full unified F[θ,a,K] deliberately deferred)",
    paper := "foundation/docs/LEARNING_THERMODYNAMICS_2026-07-02.md §3-T1; extends GibbsEntropy.lean (LT-18 finite-ensemble Gibbs core)" }

/-- The linear-parametrization corollary, connecting the kernel to `gibbsMean`. -/
def node_gibbsFree_linear : NodeMeta :=
  { decl := ``gibbsFree_linear_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "Hellmann–Feynman, linear parametrization u = K·v: dF/dK = −gibbsMean v (βK) — the T1 kernel lands on GibbsEntropy's canonical Gibbs mean at effective inverse temperature βK",
    paper := "foundation/docs/LEARNING_THERMODYNAMICS_2026-07-02.md §3-T1; ties to corpus 18_entropy_bridge_theorem.md §3.3 (gibbsMean)" }

end Foundation.Rung0
