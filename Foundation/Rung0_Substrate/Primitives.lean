/-
Rung 0 (substrate) — the two PRIMITIVES the whole program is built from.

The entire derivation chain is meant to descend from exactly these two objects (+ the generator
Axiom G, + coherence ascent). Everything standard physics takes as given — space, dimension, the
graph, particles, fields — is meant to be an OUTPUT, not a primitive.

  spine §1 (COHERENCE_FIRST_FOUNDATION.md:44-47): the oscillator O carries a phase φ∈S¹ and an
  amplitude a≥0; coupling ∗ is a non-negative pairwise relation K≥0. S¹ is the ONLY given geometry.

HONEST SCOPE: these are carrier objects (definitions), not theorems. The claim that the graph —
hence the effective dimension — EMERGES from the dynamics (Axiom G's graph-half) is Conjecture S,
which is OPEN (see Frontier / spine §5). Nothing here proves emergence; these are the inputs.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0
open Foundation.Meta

/-- **Primitive 1 — the oscillator** `O`: a phase on the circle `S¹` (`Real.Angle = ℝ/2πℤ`) and a
non-negative amplitude. The phase circle is the only given geometry. -/
structure Oscillator where
  phase : Real.Angle
  amp   : NNReal

/-- **Primitive 2 — coupling** on a site set `V`: a non-negative pairwise relation `K ≥ 0`.
The "graph" is just the support `{K_ij ≠ 0}`; since `K` is dynamical (A_K / the CLR), the graph —
and hence the effective dimension — is *meant* to be an output of the dynamics, not an input. That
emergence is the open keystone (Conjecture S), not established here. -/
def Coupling (V : Type*) := V → V → NNReal

end Foundation.Rung0
