/-
Rung 0 (substrate) — LEARNING-LAW INTAKE CANDIDATE (C): THE GDU PRECONDITION.

THE STATEMENT. The N2 settle is fixed-step gradient descent on a scalar energy Φ:
`θ_{t+1} = θ_t − η ∇Φ(θ_t)`. Because the transition map derives from a PRIMITIVE FUNCTION, its
differential `M_t = I − η H_t` (H_t = the second derivative of Φ) is SELF-ADJOINT / symmetric. Symmetry
of the transition Jacobian is exactly the precondition of the Ernoult–Grollier "Gradient-Descending
Updates" theorem — the structural fact the whole finite-horizon-EP (price-theorem) line stands on, and
the clause the substrate satisfies IDENTICALLY (in contrast to GDU's second clause, "steady state
maintained long enough", which the transient-borne competence violates).

WHY / LOAD-BEARING STEP. `transitionForm_symm_of_energy` — that symmetry of the transition form is
obtained FROM the energy structure (Clairaut / `second_derivative_symmetric` applied to Φ), NOT assumed.
The TRIVIALITY TRAP is `transitionMatrix_isSymm`: `H.IsSymm → (1 − η•H).IsSymm` is one line of matrix
algebra and proves nothing about the substrate — it merely propagates an assumed symmetry. It is
recorded here for contrast and is explicitly NOT the node's claim. The content is that Φ being a scalar
energy FORCES the symmetry.

SCOPE — what this node does NOT claim. It is the SYMMETRY of the transition differential only. It does
NOT prove the GDU theorem itself (EP contrasts = BPTT gradients step by step), does not establish
convergence or contraction of the settle, and says nothing about the finite-horizon factorization
equality (candidate B, specced not authored). The second-derivative symmetry is invoked at a point where
Φ is twice differentiable with a continuous-at-x second derivative, per Mathlib's hypotheses.

Source: `LMH_FHEP_DERIVATION_2026-07-20.md` §0 (clauses 1 and 2), `TRACE_LAW_DERIVATION_2026-07-20.md`
§0. Companion intake doc: `LEARNING_LAW_LEAN_INTAKE_2026-07-20.md`.
HONEST STATUS: `proven` (kernel-clean, no sorry).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0
open Foundation.Meta

section EnergyHessian

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- The differential of one settle step `τ(θ) = θ − η ∇Φ(θ)`, read as a bilinear form:
`M(v,w) = ⟪v,w⟫ − η·H(v,w)` with `H` the second derivative of the energy. -/
noncomputable def transitionForm (η : ℝ) (H : E → E → ℝ) (v w : E) : ℝ :=
  inner ℝ v w - η * H v w

/-- **THE LOAD-BEARING THEOREM (GDU precondition).** If the settle's drift is the gradient of a scalar
energy `Φ` — i.e. the step map derives from a primitive function — then the transition form
`I − ηH` is SYMMETRIC. The symmetry is not hypothesised: it is Clairaut's theorem for `Φ`'s second
derivative (Mathlib `second_derivative_symmetric`), plus symmetry of the real inner product. -/
theorem transitionForm_symm_of_energy
    {Φ : E → ℝ} {Φ' : E → E →L[ℝ] ℝ} {Φ'' : E →L[ℝ] E →L[ℝ] ℝ} {x : E}
    (hΦ' : ∀ y, HasFDerivAt Φ (Φ' y) y) (hΦ'' : HasFDerivAt Φ' Φ'' x) (η : ℝ) (v w : E) :
    transitionForm η (fun a b => Φ'' a b) v w = transitionForm η (fun a b => Φ'' a b) w v := by
  have hsym : Φ'' v w = Φ'' w v := second_derivative_symmetric hΦ' hΦ'' v w
  simp only [transitionForm, hsym, real_inner_comm v w]

end EnergyHessian

/-- **The triviality trap, recorded for contrast — NOT the node's claim.** At the matrix level,
`M = 1 − η•H` is symmetric whenever `H` is. This propagates an ASSUMED symmetry and contains none of
the substrate content; the content is `transitionForm_symm_of_energy`, which DERIVES it from Φ. -/
theorem transitionMatrix_isSymm {n : ℕ} (η : ℝ) (H : Matrix (Fin n) (Fin n) ℝ) (hH : H.IsSymm) :
    (1 - η • H).IsSymm := by
  simpa [Matrix.IsSymm, Matrix.transpose_sub, Matrix.transpose_smul] using
    congrArg (fun A => (1 : Matrix (Fin n) (Fin n) ℝ) - η • A) hH

def node_transitionForm_symm_of_energy : NodeMeta :=
  { decl := ``transitionForm_symm_of_energy, rung := 0, kind := .proven,
    title := "GDU PRECONDITION: the settle deriving from a scalar energy Φ FORCES the transition form I − ηH to be symmetric (via Clairaut on Φ) — the structural clause the finite-horizon EP line stands on; NOT the trivial matrix corollary from an assumed symmetric H",
    paper := "LMH_FHEP_DERIVATION_2026-07-20.md §0 clause 1" }

end Foundation.Rung0
