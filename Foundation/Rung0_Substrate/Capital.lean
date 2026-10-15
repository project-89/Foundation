/-
Rung 0 (substrate) — Coherence capital  C = I_φ · ρ  (the LT-01 product structure).

This is the quantity the whole program ascends — phase alignment `I_φ` ("how synchronized") times
structural richness `ρ` ("how much structure sustains it"). It is the bottom of the derivation
chain (the CLR is the mechanism that climbs it).

HONEST SCOPE (do NOT round up — this is the discipline that defines this repo):
- `C = I_φ · ρ` is a **DEFINITION** (the product *structure* is a modeling choice).
  Sources: spine §4 (COHERENCE_FIRST_FOUNDATION.md:182-185); GENERAL_THEORY.md I.3:103-105;
  LT-01 canon Def 2.1 (papers/.../canon/v4_2026-02-14/01_coherence_capital_product_theorem.md).
- What is **PROVEN** here is the chain of identities that FOLLOW from the product structure, and
  that is what makes them clean Lean theorems: both-required ⇒ C=0 (Prop, `mul_eq_zero`), the
  coherence-flux product rule dC/dt = I_φ'·ρ + I_φ·ρ' (Prop 2.3, `deriv_mul`), and the saturation
  bound C ≤ I_max·ρ_max (Thm 5.3 boundedness step ⇒ sustained ascent needs the graph to grow).
- We state them **abstract over ℝ** on purpose: I_φ and ρ have rich composite definitions
  (I_φ = amplitude-weighted PAS; ρ = N_active·K̄·B_fb·(1+β·NPD)) whose deeper theorems need
  spectral-graph machinery not yet in mathlib. The product-structure content is true for any reals
  and is what we can honestly certify now; we do not smuggle in the unproven spectral pieces.
- The HEADLINE ascent law `dC/dt ≥ 0` (LT-01 Thm 7.1 / Theorem L) is NOT proved here. STATUS
  (updated 2026-07-02): the ENERGY form is now fully proven in-tree — LaSalle was BUILT here
  (`LaSalle.lean`; mathlib lacks it — an upstreamable contribution, not an assumption) and fires
  unconditionally on the real Kuramoto system (`kuramoto_converges_to_PLMs`, axiom basis = the
  blessed three, no sorryAx). What keeps the CAPITAL form frontier is NOT LaSalle: it is the
  `I_φ ↔ −H` bridge + the composite ρ spectral machinery + the amplitude/drive sectors under the
  A1–A10 legality conditions (canon Thm 7.1 itself was found CIRCULAR — see Ascent.lean/STATE.md).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0
open Foundation.Meta

/-- Coherence capital `C = I_φ · ρ`: phase alignment times structural richness.
A DEFINITION (the product structure is a modeling choice; spine §4 / LT-01 Def 2.1). -/
def capital (Iφ ρ : ℝ) : ℝ := Iφ * ρ

/-- **Both-required** (LT-01): capital is zero exactly when a factor is zero. So a
synchronized-but-disconnected system (`ρ = 0`) and a richly-connected-but-incoherent one
(`I_φ = 0`) BOTH have `C = 0` — *"coherence is not synchrony; it is structured synchrony."* -/
theorem capital_eq_zero_iff (Iφ ρ : ℝ) : capital Iφ ρ = 0 ↔ Iφ = 0 ∨ ρ = 0 := by
  unfold capital; exact mul_eq_zero

/-- The both-required corollary in the spine's stated form (`I_φ=0 ∨ ρ=0 ⇒ C=0`). -/
theorem capital_both_required {Iφ ρ : ℝ} (h : Iφ = 0 ∨ ρ = 0) : capital Iφ ρ = 0 :=
  (capital_eq_zero_iff Iφ ρ).mpr h

/-- **Coherence-flux product rule** (LT-01 Prop 2.3): the flux `dC/dt` splits into a structural
term and a phase term, `dC/dt = I_φ'·ρ + I_φ·ρ'`. -/
theorem capital_deriv (Iφ ρ : ℝ → ℝ) (t : ℝ)
    (hIφ : DifferentiableAt ℝ Iφ t) (hρ : DifferentiableAt ℝ ρ t) :
    deriv (fun s => capital (Iφ s) (ρ s)) t
      = deriv Iφ t * ρ t + Iφ t * deriv ρ t := by
  unfold capital
  exact deriv_mul hIφ hρ

/-- **Saturation bound** (LT-01 Thm 5.3, boundedness step): with bounded non-negative factors,
capital is bounded by the product of the bounds. Consequence (stated in the canon): on a FIXED
finite graph `C ≤ C_max`, so sustained `dC/dt ≥ δ > 0` is impossible — indefinite ascent forces
the graph (`|V|` or `|E|`) to grow. -/
theorem capital_le_of_le {Iφ ρ Imax ρmax : ℝ}
    (hI0 : 0 ≤ Iφ) (hρ0 : 0 ≤ ρ) (hI : Iφ ≤ Imax) (hρ : ρ ≤ ρmax) :
    capital Iφ ρ ≤ Imax * ρmax := by
  unfold capital; exact mul_le_mul hI hρ hρ0 (le_trans hI0 hI)

/-- Node records — the unforgeable DAG entries (`decl` is a name literal; renaming/deleting the
theorem breaks the build). All three are `proven`; their honest scope is the product-structure
algebra, NOT the conditional ascent law (which is a separate frontier node). -/
def node_capital_both_required : NodeMeta :=
  { decl := ``capital_both_required, rung := 0, kind := .proven, root := .unrooted,
    title := "Coherence capital both-required: I_φ=0 ∨ ρ=0 ⇒ C=0 (LT-01 product structure)",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §4 (LT-01)" }

def node_capital_deriv : NodeMeta :=
  { decl := ``capital_deriv, rung := 0, kind := .proven, root := .unrooted,
    title := "Coherence-flux product rule dC/dt = I_φ'·ρ + I_φ·ρ' (LT-01 Prop 2.3)",
    paper := "01_coherence_capital_product_theorem.md Prop 2.3" }

def node_capital_saturation : NodeMeta :=
  { decl := ``capital_le_of_le, rung := 0, kind := .proven, root := .unrooted,
    title := "Coherence capital saturation bound C ≤ I_max·ρ_max (LT-01 Thm 5.3, boundedness step)",
    paper := "01_coherence_capital_product_theorem.md Thm 5.3" }

end Foundation.Rung0
