/-
Rung 0 (substrate) — the FINITE-TEMPERATURE EQUILIBRIUM-PROPAGATION THEOREM on a FINITE
ensemble: the literal "gradient descent via entropy and free energy" statement,
  ∂_K ⟨L⟩_free = −(∂_λ)|_{λ=0} ⟨∂_K u⟩_nudged,
exact at finite ensemble, kernel-certified.

THE PHYSICS (docs/EP_GAP_LEDGER_2026-07-03.md GAP 2; docs/EP_KURAMOTO_2026-07-02.md §2.5). At
temperature T (A9″ noise; β = K/D per LT-18), the settled state of the substrate is the Gibbs
ensemble ρ_β(i) ∝ exp(β·u i), with `u = −H/K` the per-state coherence — exactly the convention
of `GibbsEntropy.lean` (u is the NEGATIVE energy). NUDGING the output toward the task target is
TILTING the free energy by the loss: replace `u` by `u − λ·L` (the nudge PENALIZES loss — lossy
states get extra energy +λ·L, so the nudged ensemble leans toward low-loss states; λ ≥ 0 is the
nudge strength). The theorem proven here says:

  **the K-gradient of the expected loss under the FREE (λ = 0) ensemble equals the (negated)
  nudge-response of the thermal average of ∂_K u**:

      ∂_K ⟨L⟩_free  =  β·Cov_free(L, ∂_K u)  =  −(d/dλ)|₀ ⟨∂_K u⟩_{u−λL}.

"Run the physics twice — free and nudged — difference the LOCAL thermal averages of ∂_K u, and
you have the EXACT loss gradient." No backprop, no adjoint pass: the second equilibrium IS the
gradient computation.

THE THREE FACES, and where each lives:
  • the λ-face (`gibbsTilt_hasDerivAt`): the derivative of a nudged thermal average at λ = 0 is
    −β·Cov_free(A, L) — the EP engine. Hellmann–Feynman (`gibbsFree_hasDerivAt`) is this face's
    sibling: there the free energy differentiates in K; here the tilted MEAN differentiates in λ.
  • the K-face (`gibbsLossGrad_hasDerivAt`): ∂_K ⟨L⟩ = β·Cov_free(L, ∂_K u) — LT-21's score
    identity with the TASK COST in place of I_H (EP doc §2.5 "sharpest form"), now
    kernel-certified.
  • the capstone (`finiteTempEP`): the two faces agree by covariance symmetry — pure algebra,
    and the algebra IS the equilibrium-propagation theorem at finite temperature.

SIGN CONVENTION (compiler-verified): with the loss-penalizing tilt u ↦ u − λ·L,
  (d/dλ)|₀ ⟨A⟩_nudged = −β·Cov_free(A, L)   and   ∂_K ⟨L⟩_free = +β·Cov_free(L, ∂_K u),
so the capstone carries one explicit negation: ∂_K ⟨L⟩_free = −(∂_λ)|₀ ⟨∂_K u⟩_nudged.

WHAT IS PROVEN HERE (all `.proven`, kernel-certified, no sorry):
  • `gibbsMeanOf`/`gibbsCov`     — tilted Gibbs mean ⟨A⟩_{β,u} and covariance Cov(A,B); at
                                   A = u the mean coincides definitionally with GibbsEntropy's
                                   canonical `gibbsMean` (`gibbsMeanOf_self`, proof `rfl`).
  • `gibbsCov_symm`              — Cov(A,B) = Cov(B,A) (the hinge of the capstone).
  • `gibbsTilt_hasDerivAt`       — THE EP ENGINE: (d/dλ)|₀ ⟨A⟩_{u−λL} = −β·Cov_free(A, L).
  • `gibbsLossGrad_hasDerivAt`   — ∂_K ⟨L⟩_free = β·Cov_free(L, ∂_K u) (score identity w/ cost).
  • `finiteTempEP`               — ∂_K ⟨L⟩_free = −(∂_λ)|₀ ⟨∂_K u⟩_nudged (the capstone).

CARRIED PHYSICS (NOT migrated — honest scope boundary):
  • ZERO-temperature EP (EP_KURAMOTO_2026-07-02.md §2, the Scellier–Bengio envelope-theorem form
    at a settled minimum) is the β → ∞ limit of this statement — carried, not proven here;
  • the CONTINUUM / Langevin version (Gibbs measure on T^N, stochastic settling) — carried;
  • GAP 3 of the ledger (free-phase convergence to an isolated minimum) is untouched by this
    file: here the Gibbs ensemble is taken as the settled state by hypothesis (LT-18 grounds
    it), so nothing below depends on fixed-point nondegeneracy.

HONEST STATUS: `proven` (finite-ensemble, exact — no small-λ approximation anywhere; the
statement is a genuine derivative identity, so the two-phase estimator's λ → 0 limit is exact by
definition of the derivative). Closes GAP 2 of docs/EP_GAP_LEDGER_2026-07-03.md.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.GibbsEntropy

namespace Foundation.Rung0
open Foundation.Meta
open scoped BigOperators

variable {ι : Type*} [Fintype ι] [Nonempty ι]

/-- Gibbs mean of an arbitrary observable `A` under the ensemble with weights `exp(β·u i)`:
`⟨A⟩_{β,u} = (∑ᵢ A i·e^{β·u i}) / (∑ᵢ e^{β·u i})`. Generalizes `GibbsEntropy.gibbsMean`
(recovered at `A = u`, see `gibbsMeanOf_self`); the NUDGED ensemble is `gibbsMeanOf β (u − λ·L)`. -/
noncomputable def gibbsMeanOf (β : ℝ) (u A : ι → ℝ) : ℝ :=
  (∑ i, A i * Real.exp (β * u i)) / (∑ i, Real.exp (β * u i))

omit [Nonempty ι] in
/-- Convention tie: at `A = u` the general tilted mean IS GibbsEntropy's canonical `gibbsMean`
(definitional — the proof is `rfl`). -/
theorem gibbsMeanOf_self (β : ℝ) (u : ι → ℝ) : gibbsMeanOf β u u = gibbsMean u β := rfl

/-- Gibbs covariance of two observables under the weights `exp(β·u i)`:
`Cov_{β,u}(A,B) = ⟨A·B⟩ − ⟨A⟩·⟨B⟩`. For `A = B = u` this is `gibbsVar` up to defeq. -/
noncomputable def gibbsCov (β : ℝ) (u A B : ι → ℝ) : ℝ :=
  gibbsMeanOf β u (fun i => A i * B i) - gibbsMeanOf β u A * gibbsMeanOf β u B

omit [Nonempty ι] in
/-- **Covariance symmetry** `Cov(A,B) = Cov(B,A)` — the hinge that makes the λ-face and the
K-face of finite-temperature EP agree (`finiteTempEP` is this symmetry plus the two derivative
lemmas). -/
theorem gibbsCov_symm (β : ℝ) (u A B : ι → ℝ) : gibbsCov β u A B = gibbsCov β u B A := by
  simp only [gibbsCov, gibbsMeanOf]
  have h : (∑ i, A i * B i * Real.exp (β * u i)) = ∑ i, B i * A i * Real.exp (β * u i) :=
    Finset.sum_congr rfl fun i _ => by ring
  rw [h]
  ring

/-- **The tilt-derivative lemma — the EP engine.** Nudging the ensemble by the loss (tilt
`u ↦ u − λ·L`, penalizing loss) and differentiating the thermal average of ANY observable `A`
at λ = 0 gives minus β times the FREE covariance:
  `(d/dλ)|₀ ⟨A⟩_{u−λL} = −β·Cov_free(A, L)`.
The nudge-response of a thermal average is a pure free-ensemble fluctuation quantity — this is
what makes the two-phase EP contrast an exact gradient oracle. Quotient rule in λ on
`(∑ A·e^{β(u−λL)})/(∑ e^{β(u−λL)})`. -/
theorem gibbsTilt_hasDerivAt (β : ℝ) (u L A : ι → ℝ) :
    HasDerivAt (fun lam => gibbsMeanOf β (fun i => u i - lam * L i) A)
      (-(β * gibbsCov β u A L)) 0 := by
  have hZpos : 0 < ∑ i, Real.exp (β * u i) :=
    Finset.sum_pos (fun i _ => Real.exp_pos _) Finset.univ_nonempty
  have hZ : (∑ i, Real.exp (β * u i)) ≠ 0 := hZpos.ne'
  -- per-state: d/dλ e^{β(uᵢ−λLᵢ)} |₀ = −e^{β·uᵢ}·(β·Lᵢ)
  have hexp : ∀ i, HasDerivAt (fun lam : ℝ => Real.exp (β * (u i - lam * L i)))
      (-(Real.exp (β * u i) * (β * L i))) 0 := by
    intro i
    have h1 : HasDerivAt (fun lam : ℝ => u i - lam * L i) (-(L i)) 0 :=
      (hasDerivAt_mul_const (L i)).const_sub (u i)
    simpa [mul_neg] using (h1.const_mul β).exp
  have hnum : HasDerivAt (fun lam => ∑ i, A i * Real.exp (β * (u i - lam * L i)))
      (∑ i, A i * -(Real.exp (β * u i) * (β * L i))) 0 :=
    HasDerivAt.fun_sum (fun i _ => (hexp i).const_mul (A i))
  have hden : HasDerivAt (fun lam => ∑ i, Real.exp (β * (u i - lam * L i)))
      (∑ i, -(Real.exp (β * u i) * (β * L i))) 0 :=
    HasDerivAt.fun_sum (fun i _ => hexp i)
  have hden0 : (∑ i, Real.exp (β * (u i - (0:ℝ) * L i))) ≠ 0 := by
    simpa using hZ
  have hdiv := hnum.div hden hden0
  show HasDerivAt (fun lam => (∑ i, A i * Real.exp (β * (u i - lam * L i))) /
      (∑ i, Real.exp (β * (u i - lam * L i)))) (-(β * gibbsCov β u A L)) 0
  convert hdiv using 1
  simp only [zero_mul, sub_zero]
  -- canonicalize the differentiated sums: pull the −β out front
  have eA : (∑ i, A i * -(Real.exp (β * u i) * (β * L i)))
      = -(β * ∑ i, A i * L i * Real.exp (β * u i)) := by
    rw [Finset.mul_sum, ← Finset.sum_neg_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring
  have eL : (∑ i, -(Real.exp (β * u i) * (β * L i)))
      = -(β * ∑ i, L i * Real.exp (β * u i)) := by
    rw [Finset.mul_sum, ← Finset.sum_neg_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring
  rw [eA, eL]
  simp only [gibbsCov, gibbsMeanOf]
  field_simp
  ring

/-- **The loss-gradient / score identity (LT-21 with task cost, kernel form).** For a
`K`-parametrized observable `u : ℝ → ι → ℝ` with per-state derivatives `u'` at `K₀`, and a
K-INDEPENDENT loss `L`, the K-gradient of the FREE-ensemble expected loss is
  `∂_K ⟨L⟩_free = β·Cov_free(L, ∂_K u)`.
This is LT-21's score-identity gradient with the task cost in place of I_H (EP doc §2.5,
"sharpest form"). Same quotient-rule bookkeeping as `gibbsFree_hasDerivAt`, but on the tilted
MEAN rather than the free energy. -/
theorem gibbsLossGrad_hasDerivAt (β : ℝ) (u : ℝ → ι → ℝ) (u' L : ι → ℝ) (K₀ : ℝ)
    (hu : ∀ i, HasDerivAt (fun K => u K i) (u' i) K₀) :
    HasDerivAt (fun K => gibbsMeanOf β (u K) L) (β * gibbsCov β (u K₀) L u') K₀ := by
  have hZpos : 0 < ∑ i, Real.exp (β * u K₀ i) :=
    Finset.sum_pos (fun i _ => Real.exp_pos _) Finset.univ_nonempty
  have hZ : (∑ i, Real.exp (β * u K₀ i)) ≠ 0 := hZpos.ne'
  -- chain rule per state: d/dK e^{β·u(K,i)} = e^{β·u(K₀,i)}·(β·u′ᵢ)
  have hexp : ∀ i, HasDerivAt (fun K => Real.exp (β * u K i))
      (Real.exp (β * u K₀ i) * (β * u' i)) K₀ := fun i => ((hu i).const_mul β).exp
  have hnum : HasDerivAt (fun K => ∑ i, L i * Real.exp (β * u K i))
      (∑ i, L i * (Real.exp (β * u K₀ i) * (β * u' i))) K₀ :=
    HasDerivAt.fun_sum (fun i _ => (hexp i).const_mul (L i))
  have hden : HasDerivAt (fun K => ∑ i, Real.exp (β * u K i))
      (∑ i, Real.exp (β * u K₀ i) * (β * u' i)) K₀ :=
    HasDerivAt.fun_sum (fun i _ => hexp i)
  have hdiv := hnum.div hden hZ
  show HasDerivAt (fun K => (∑ i, L i * Real.exp (β * u K i)) /
      (∑ i, Real.exp (β * u K i))) (β * gibbsCov β (u K₀) L u') K₀
  convert hdiv using 1
  -- canonicalize the differentiated sums: pull the β out front
  have eNum : (∑ i, L i * (Real.exp (β * u K₀ i) * (β * u' i)))
      = β * ∑ i, L i * u' i * Real.exp (β * u K₀ i) := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by ring
  have eDen : (∑ i, Real.exp (β * u K₀ i) * (β * u' i))
      = β * ∑ i, u' i * Real.exp (β * u K₀ i) := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by ring
  rw [eNum, eDen]
  simp only [gibbsCov, gibbsMeanOf]
  field_simp

/-- **THE FINITE-TEMPERATURE EQUILIBRIUM-PROPAGATION THEOREM (finite ensemble, exact).**

  `∂_K ⟨L⟩_free = −(∂_λ)|₀ ⟨∂_K u⟩_nudged`

— the K-gradient of the expected loss under the FREE Gibbs ensemble equals the negated
nudge-response of the thermal average of `∂_K u`, where the nudge is the loss-penalizing tilt
`u ↦ u − λ·L`. Gradient descent via entropy and free energy: run the physics twice (free and
nudged), difference LOCAL thermal averages of `∂_K u`, get the EXACT loss gradient — no
backpropagation. Proof: both sides are `β·Cov_free(L, ∂_K u)` — the λ-face
(`gibbsTilt_hasDerivAt`, with `A := ∂_K u`) gives `−β·Cov(∂_K u, L)` so its negation is
`+β·Cov(∂_K u, L)`; the K-face (`gibbsLossGrad_hasDerivAt`) gives `+β·Cov(L, ∂_K u)`; they
match by `gibbsCov_symm`.

CONTRAST COROLLARY (the practical two-phase EP rule — a doc-note, not a separate theorem):
since the right-hand side is a derivative at λ = 0, the finite-nudge estimator
  `(⟨∂_K u⟩_free − ⟨∂_K u⟩_λ) / λ  →  ∂_K ⟨L⟩_free   as λ → 0`
is exact in the limit BY DEFINITION of the derivative — the limit form IS the statement just
proven. Descend with `K ← K − η·(⟨∂_K u⟩_free − ⟨∂_K u⟩_λ)/λ` and you are doing gradient
descent on the expected loss, with O(λ) one-sided bias at finite nudge (O(λ²) symmetric),
exactly as measured in the toy (EP_KURAMOTO_2026-07-02.md §3).

Zero-temperature EP (envelope-theorem form, EP doc §2) is the β → ∞ limit — carried, not proven
here. Scope: finite ensemble, exact; continuum/Langevin is carried physics. Closes GAP 2 of
docs/EP_GAP_LEDGER_2026-07-03.md. -/
theorem finiteTempEP (β : ℝ) (u : ℝ → ι → ℝ) (u' L : ι → ℝ) (K₀ : ℝ)
    (hu : ∀ i, HasDerivAt (fun K => u K i) (u' i) K₀) :
    HasDerivAt (fun K => gibbsMeanOf β (u K) L)
      (-(deriv (fun lam => gibbsMeanOf β (fun i => u K₀ i - lam * L i) u') 0)) K₀ := by
  rw [(gibbsTilt_hasDerivAt β (u K₀) L u').deriv, neg_neg, gibbsCov_symm]
  exact gibbsLossGrad_hasDerivAt β u u' L K₀ hu

/-! ### Node records (finite-temperature equilibrium propagation; Rung 0) -/

/-- The EP engine: nudge-response of a thermal average = −β·Cov. -/
def node_gibbsTilt_hasDerivAt : NodeMeta :=
  { decl := ``gibbsTilt_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "EP engine (finite ensemble): nudge-response of a thermal average — (d/dλ)|₀ ⟨A⟩_{u−λL} = −β·Cov_free(A,L); loss-penalizing tilt, quotient rule in λ",
    paper := "foundation/docs/EP_GAP_LEDGER_2026-07-03.md GAP 2; EP_KURAMOTO_2026-07-02.md §2.5; sibling of gibbsFree_hasDerivAt (Hellmann–Feynman λ-face)" }

/-- The K-face: LT-21 score identity with task cost, kernel-certified. -/
def node_gibbsLossGrad : NodeMeta :=
  { decl := ``gibbsLossGrad_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "K-gradient of expected loss = β·Cov_free(L, ∂_K u) — LT-21 score identity with TASK COST in place of I_H, kernel-certified (the covariance face of finite-T EP)",
    paper := "foundation/docs/EP_KURAMOTO_2026-07-02.md §2.5 (sharpest form); EP_GAP_LEDGER_2026-07-03.md GAP 2" }

/-- The capstone: finite-temperature equilibrium propagation, exact at finite ensemble. -/
def node_finiteTempEP : NodeMeta :=
  { decl := ``finiteTempEP, rung := 0, kind := .proven, root := .mathematics,
    title := "FINITE-TEMPERATURE EP: ∂_K⟨L⟩_free = −∂_λ|₀⟨∂_K u⟩_nudged — gradient descent via entropy and free energy, exact at finite ensemble; two-phase contrast of local thermal averages IS the loss gradient",
    paper := "foundation/docs/EP_GAP_LEDGER_2026-07-03.md GAP 2 (closed by this node); EP_KURAMOTO_2026-07-02.md (zero-T envelope form = β→∞ limit, carried)" }

end Foundation.Rung0
