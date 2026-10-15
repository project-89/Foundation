/-
Rung 2 (matter / 3D) — the Dirac sector algebra: chiral grading and the Clifford (g=2) root.

In d ≥ 3 the vortex becomes a codimension-2 LINE that cannot annihilate pointwise — persistent
matter (spine §6). Bipartiteness gives a chiral Bloch Hamiltonian `H = [[0, f], [f*, 0]]` whose
sublattice grading `Γ = σ_z` anticommutes with it — particle-hole symmetry protecting the Dirac
nodal structure (±E pairing). The electron is the vortex line; α is read out here.

These are the two "formalizable-now" Dirac-sector kernel nodes (ARCHITECTURE.md §3): LT-89 (chiral
grading) and LT-80 (g=2 from the Clifford anticommutator). HONEST SCOPE: this is the algebraic
core (the Bloch-Hamiltonian symmetry and the Cl(3) generator relations). It does NOT derive the
α value (a separate numeric chain) or the full g=2 magnetic-moment computation.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung2
open Foundation.Meta Matrix

/-- A chiral (bipartite) Bloch Hamiltonian at a Dirac point: off-diagonal blocks only,
`H(f) = [[0, f], [conj f, 0]]`. Bipartiteness ⇒ zero diagonal ⇒ this chiral structure. -/
def chiralH (f : ℂ) : Matrix (Fin 2) (Fin 2) ℂ := !![0, f; (starRingEnd ℂ) f, 0]

/-- The sublattice chiral operator `Γ = σ_z = diag(1, -1)`. -/
def chiralΓ : Matrix (Fin 2) (Fin 2) ℂ := !![1, 0; 0, -1]

/-- **LT-89 — chiral grading / particle-hole symmetry**: the sublattice grading anticommutes with
the bipartite Hamiltonian, `{Γ, H} = Γ·H + H·Γ = 0`. This protects the Dirac nodal structure
(eigenvalues come in ±E pairs) — the matter sector / electron-as-vortex-line lives here. -/
theorem chiral_anticomm (f : ℂ) : chiralΓ * chiralH f + chiralH f * chiralΓ = 0 := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [chiralΓ, chiralH, Matrix.add_apply, Matrix.zero_apply]

/-- Pauli matrices — the generators of the Clifford algebra Cl(3). -/
def σx : Matrix (Fin 2) (Fin 2) ℂ := !![0, 1; 1, 0]
def σy : Matrix (Fin 2) (Fin 2) ℂ := !![0, -Complex.I; Complex.I, 0]

/-- **LT-80 — the Clifford anticommutator (the g=2 root)**: distinct Pauli matrices anticommute,
`{σx, σy} = σx·σy + σy·σx = 0`. Together with `σi² = I` this is the Cl(3) generator relation
`{σi, σj} = 2 δij I` whose representation on the Dirac spinor gives the tree-level electron
g-factor **g = 2**. (Shown here for the σx,σy pair; σx² = I below.) -/
theorem pauli_anticomm_xy : σx * σy + σy * σx = 0 := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [σx, σy, Matrix.add_apply, Matrix.zero_apply]

/-- Each Clifford generator squares to the identity: `σx² = I` (the diagonal `{σi,σi}=2I` relation). -/
theorem pauli_sq_x : σx * σx = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [σx]

/-- Node records. -/
def node_chiral_grading : NodeMeta :=
  { decl := ``chiral_anticomm, rung := 2, kind := .proven, root := .mathematics,
    title := "LT-89 chiral grading: {Γ,H}=0 for the bipartite Dirac Hamiltonian (particle-hole symmetry)",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §6 (Rung 2); LT-89" }

def node_clifford_g2 : NodeMeta :=
  { decl := ``pauli_anticomm_xy, rung := 2, kind := .proven, root := .mathematics,
    title := "LT-80 Clifford anticommutator {σx,σy}=0 (Cl(3) generator relation; the tree-level g=2 root)",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §6 (Rung 2); LT-80" }

end Foundation.Rung2
