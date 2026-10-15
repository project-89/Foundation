/-
Rung 0 (substrate) — the bulk/Shannon channel of the Coherence Learning Rule (A_K) IS a gradient
flow: the per-bond drift equals `−∇_K V` for the von Mises potential. This is N-CLR-GRAD, and it
rests on the kernel-certified Bessel-ratio identity `d/dK log I₀ = R₀` (`Bessel.lean`, no axiom).

  CLR drift (bulk):  K̇ = η[ c·R₀(K) − 2K/r ],   c = cos Δφ,  λ = 1/r
  von Mises potential:  V(K) = η[ −c·log I₀(K) + K²/r ]
  Claim (PROVEN here):  K̇ = −V′(K), i.e. the bulk Shannon CLR is gradient ASCENT on −V
                        (equivalently descent on V).

HONEST SCOPE: this proves the bulk channel is a gradient flow (the one channel with a proven
Lyapunov/gradient structure). It does NOT make the BKT point `K_BKT=2/π` a dynamical output — that
value is IMPORTED. The oft-quoted "repulsion" from 2/π (N-CLR-REPEL) is a NUMERIC CERT, not a kernel
theorem, and it is the c=1 SLICE only (`certs/clr_repulsion/repel_cert.py` hardcodes c=1 at r*=6.92;
scoped 2026-07-09 audit). The drift η[c·R₀(K)−2K/r] is alignment-dependent: at r*=6.92 the fixed
point sits EXACTLY at 2/π when c = c* = 2K_BKT/(r·R₀(K_BKT)) ≈ 0.6068 (stable there); c below
≈ 0.578 (the (r/2)·c > 2 existence boundary) collapses toward 0; c in (0.578, c*) pins at a stable
point just below 2/π; c above c* is repelled to ordered wells (K* ≈ 2.72 at c=1). "The bulk flow
provably repels from 2/π" is therefore a one-slice statement — do not read it flow-wide. See
`certs/clr_repulsion/repel_cert_cr_sweep.py` for the (c,r)-resolved map.
The Fiedler/structural channel (`Σ S_ij = 0`) and the score-identity SGD form (LT-21) are separate
nodes; do not conflate the gradient-flow label with the score-identity proof.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel

namespace Foundation.Rung0
open Foundation.Meta

/-- The von Mises potential `V(K) = η[−c·log I₀(K) + K²/r]` whose gradient the bulk CLR descends.
`c = cos Δφ` (the bond's phase alignment, constant in K); `λ = 1/r` is the coupling cost. -/
noncomputable def vonMisesPotential (η r c K : ℝ) : ℝ :=
  η * (-c * Real.log (Bessel.I0 K) + K ^ 2 / r)

/-- The bulk/Shannon CLR drift `K̇ = η[c·R₀(K) − 2K/r]` (von Mises form, A_K bulk channel). -/
noncomputable def clrDrift (η r c K : ℝ) : ℝ :=
  η * (c * Bessel.R0 K - 2 * K / r)

/-- **N-CLR-GRAD** — the bulk Shannon CLR is a gradient flow: the drift equals `−∇_K V`.
Proven from the von Mises Bessel-ratio identity `d/dK log I₀ = R₀` (`Bessel.hasDerivAt_log_I0`),
not postulated. -/
theorem clrDrift_eq_neg_grad_vonMisesPotential (η r c K : ℝ) :
    HasDerivAt (vonMisesPotential η r c) (-(clrDrift η r c K)) K := by
  have h1 : HasDerivAt (fun k => -c * Real.log (Bessel.I0 k)) (-c * Bessel.R0 K) K :=
    (Bessel.hasDerivAt_log_I0 K).const_mul (-c)
  have hp : HasDerivAt (fun k : ℝ => k ^ 2) (2 * K) K := by simpa using hasDerivAt_pow 2 K
  have h2 : HasDerivAt (fun k : ℝ => k ^ 2 / r) (2 * K / r) K := hp.div_const r
  have h4 := (h1.add h2).const_mul η
  rw [show -(clrDrift η r c K) = η * (-c * Bessel.R0 K + 2 * K / r) from by unfold clrDrift; ring]
  exact h4

/-- Node record (unforgeable DAG entry). -/
def node_clr_grad : NodeMeta :=
  { decl := ``clrDrift_eq_neg_grad_vonMisesPotential, rung := 0, kind := .proven, root := .rooted,
    title := "N-CLR-GRAD: bulk Shannon CLR K̇=η[c·R₀−2K/r] = −∇_K V, V=η[−c·log I₀+K²/r] (gradient flow)",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §3 (A_K); α-paper §2.1; LT-21" }

end Foundation.Rung0
