/-
Rung 0 (substrate) — the GENUINE coherence-ascent core: gradient-flow Lyapunov descent.

WHY THIS FILE EXISTS (a finding, see STATE.md 2026-06-22). The canon "Theorem 7.1 (coherence
ascent)" is CIRCULAR as stated: its proof
(`papers/current/lattice_theory/canon/v4_2026-02-14/01_coherence_capital_product_theorem.md:740`)
reads "Item (1) is exactly assumption (A10.2)", and A10.2 (line 720) ASSUMES `dC/dt ≥ δ₊`. So the
"one law" bakes ascent into a hypothesis; LaSalle is not used there. The genuine, provable content of
"energy descends / coherence ascends" is the **gradient-flow descent**: a trajectory following minus
the gradient of a potential decreases that potential at rate `−‖∇H‖²`. This is LT-02's pure-math core
(Prop 3.1 / Thm 6.1, the phase attractor): the Kuramoto/XY flow `φ̇ᵢ = Σⱼ Kᵢⱼ sin(φⱼ−φᵢ)` is `−∇_φ H`
for `H = −Σ Kᵢⱼ cos(φᵢ−φⱼ)`, hence `dH/dt = −‖∇_φ H‖² ≤ 0`.

HONEST SCOPE: this is the ABSTRACT gradient-flow descent (the Lyapunov mechanism), kernel-clean and
fully general. It is the core the circular canon 7.1 only assumed. STATUS OF THE ARC (updated
2026-07-02 — the stages below were frontier when this file was written and are now DONE IN-TREE):
(i) `H` instantiated as the Kuramoto energy — `Kuramoto.lean` (kuramoto_hasGradientAt etc.);
(ii) the LaSalle invariance principle PROVEN in `LaSalle.lean` (mathlib lacks LaSalle, so it was
built here — an upstreamable contribution, NOT an assumption; `#print axioms` on the full chain
through `kuramoto_converges_to_PLMs` = [propext, Classical.choice, Quot.sound], no sorryAx), and
the global Kuramoto `Flow` constructed in `KuramotoFlowGlobal.lean` — so energy-descent →
PLM-convergence is UNCONDITIONAL for the real system. STILL FRONTIER: (iii) the `I_φ ↔ −H` bridge
turning energy-descent into CAPITAL-ascent (the composite ρ machinery + amplitude/drive sectors).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0
open Foundation.Meta InnerProductSpace

/-- **Gradient-flow rate identity.** If `H` has gradient `g` at `φ t` and the trajectory `φ` follows
the gradient flow `φ̇ = −∇H` (i.e. `HasDerivAt φ (−g) t`), then `d/dt H(φ(t)) = −‖g‖²` exactly.
(Chain rule: `(H∘φ)'(t) = dH_{φ t}(φ'(t)) = ⟪g, −g⟫ = −‖g‖²`.) -/
theorem gradientFlow_hasDerivAt {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℝ F] [CompleteSpace F]
    {H : F → ℝ} {φ : ℝ → F} {g : F} {t : ℝ}
    (hH : HasGradientAt H g (φ t)) (hφ : HasDerivAt φ (-g) t) :
    HasDerivAt (fun s => H (φ s)) (-‖g‖ ^ 2) t := by
  have hcomp : HasDerivAt (fun s => H (φ s)) ((toDual ℝ F g) (-g)) t :=
    hH.hasFDerivAt.comp_hasDerivAt t hφ
  rwa [show (toDual ℝ F g) (-g) = -‖g‖ ^ 2 from by
    rw [toDual_apply_apply, inner_neg_right, real_inner_self_eq_norm_sq]] at hcomp

/-- **Coherence-ascent core (Lyapunov descent).** Along the gradient flow `φ̇ = −∇H`, the potential is
non-increasing: `d/dt H(φ(t)) ≤ 0`. This is the genuine, kernel-certified content of "energy descends
/ coherence ascends" (LT-02) — the law the circular canon Theorem 7.1 only ASSUMED (A10.2). -/
theorem gradientFlow_descent {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℝ F] [CompleteSpace F]
    {H : F → ℝ} {φ : ℝ → F} {g : F} {t : ℝ}
    (hH : HasGradientAt H g (φ t)) (hφ : HasDerivAt φ (-g) t) :
    deriv (fun s => H (φ s)) t ≤ 0 := by
  rw [(gradientFlow_hasDerivAt hH hφ).deriv]
  exact neg_nonpos_of_nonneg (sq_nonneg ‖g‖)

/-- Node records — the genuine ascent-law core (gradient-flow descent), Rung 0. -/
def node_gradientFlow_rate : NodeMeta :=
  { decl := ``gradientFlow_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "Gradient-flow rate: φ̇=−∇H ⇒ d/dt H(φ)=−‖∇H‖² (genuine ascent-law core; LT-02 Prop 3.1)",
    paper := "papers/.../canon/v4_2026-02-14/02_coherence_energy_matter_pure_math.md (LT-02); STATE.md (canon Thm 7.1 circular)" }

def node_gradientFlow_descent : NodeMeta :=
  { decl := ``gradientFlow_descent, rung := 0, kind := .proven, root := .mathematics,
    title := "Coherence-ascent core: φ̇=−∇H ⇒ d/dt H(φ)≤0 (Lyapunov descent; the law canon Thm 7.1 only ASSUMED)",
    paper := "papers/.../canon/v4_2026-02-14/01_coherence_capital_product_theorem.md (Thm 7.1, demoted); 02_...pure_math.md (LT-02)" }

end Foundation.Rung0
