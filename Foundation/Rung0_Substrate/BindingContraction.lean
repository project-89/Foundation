/-
Rung 0 (substrate) — THE CONTRACTION COROLLARY of the binding atom: the clamped settle ERASES the
free-sites' initial condition (on the convex/high-coherence branch), and the honest clamp-distinctness
half (a NAMED non-degeneracy witness — the unconditional form is FALSE).

Design: docs/CONTRACTION_COROLLARY_DESIGN_2026-07-08.md. This file EXTENDS the binding atom
(BindingRelaxation.lean) with the two halves of the corollary, tiered honestly:

  (a) FREE-STATE ERASURE (the real corollary).  `binding_omegaLimit_indep_of_init` — two clamped
      trajectories from DIFFERENT initial conditions `x₁,x₂` that both accumulate inside the convex
      branch `C` settle to the SAME point. A pure composition of leg (ii)
      (`binding_omegaLimit_subset_critical`: ω-limit ⊆ critical set) with leg (iii)
      (`binding_unique_critical_of_strictMonoGrad`: criticals in `C` are unique). No new axiom.
      HONEST TIER: FREE composition, CONDITIONAL on the SAME binders leg (ii)+(iii) already carry —
      `hflow` (the clamped Flow, the standing Stage-6 frontier), `hmono` (`StrictMonoGradOn` on `C`),
      and the INTO-C hypotheses `y₁,y₂ ∈ C` (a basin/trapping condition, INDEPENDENT of `hflow` — it
      is NOT proven here and NOT implied by `hflow`/`hbdd`/`hmono`). On the ACTUAL Kuramoto energy
      `hbdd` is automatic (`kuramoto_bddBelow`); the abstract statement carries it explicitly.

  (b) CLAMP DISTINCTNESS (the honest half — REFUTED unconditionally, CONDITIONAL on a witness).
      "distinct clamps ⇒ distinct fixed points" is FALSE in general: a decoupled clamp
      (`H(x₁,x₂)=½x₂²`, clamp site 1) gives `gS(y)=y` INDEPENDENT of the clamp value — the map
      clamp↦fixedpoint is constant (design §2.1). So the separation statement rides a NAMED
      non-degeneracy witness `gSB yA ≠ 0` ("clamp B's free-projected force does not vanish at clamp
      A's fixed point" = "the clamp change couples to the free reservoir"). Given the witness the
      inequality is a three-line pure-logic fact (`fixedpoints_ne_of_nondegen`); the witness itself is
      the free-projected gradient difference `L†(g(ιB y) − g(ιA y))` (`restrictedGrad_sub_offset`).

WHAT THIS DOES / DOES NOT SAY ABOUT THE ROUTING WALL W2 (design §5). It proves the settled reservoir
is a FUNCTION OF THE DRIVE ALONE (free-state memory erased) — the machine-checkable framing of the
SETTLE-TIMECOURSE null. It does NOT say "the substrate cannot separate DRIVES": that is a claim about
the injectivity/metric-separability of `clamp ↦ fixedpoint`, which the clamp-distinctness half leaves
as a coupling-degeneracy FORK (non-degenerate ⇒ distinct fixed points; degenerate ⇒ many-to-one) that
MEASUREMENT selects — not decided by the fixed-point structure alone. Conflating erasure (proven) with
drive-inseparability (measured) is the same-value/wrong-object trap; it is not made here.

ANTI-CIRCULARITY: no derived canon VALUE (R₀, 2/π, α, K_BKT) appears in any hypothesis binder — every
hypothesis (`StrictMonoGradOn`, `hflow`, `hbdd`, into-C `y ∈ C`, non-degeneracy `gSB yA ≠ 0`) is a
purely abstract statement about an arbitrary field / energy on an arbitrary Hilbert space.

HONEST STATUS: `proven` (all recorded nodes kernel-certified, no sorry; basis = the blessed three).
The corollary is CONDITIONAL (its binders are stated, never hidden); the unconditional clamp-separation
is REFUTED-BY-ANALYSIS (documented, not landed as a false theorem).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.BindingRelaxation

namespace Foundation.Rung0
open Foundation.Meta Filter Topology InnerProductSpace
open scoped RealInnerProductSpace

variable {E F : Type*}
  [NormedAddCommGroup E] [InnerProductSpace ℝ E] [CompleteSpace E]
  [NormedAddCommGroup F] [InnerProductSpace ℝ F] [CompleteSpace F]

/-! ### (a) FREE-STATE ERASURE — the settle forgets the free-sites' initial condition. -/

/-- **THE CONTRACTION COROLLARY (free-state erasure).** Two clamped trajectories of the SAME flow `ϕ`
started from DIFFERENT initial conditions `x₁, x₂`, whose ω-limit points `y₁, y₂` both lie inside the
convex / high-coherence branch `C`, settle to the SAME point: `y₁ = y₂`. So the settled free-state is
INDEPENDENT of the free-sites' initial condition — the reservoir stores nothing of its own history.

A pure composition of leg (ii) (`binding_omegaLimit_subset_critical`: each ω-limit point is critical)
with leg (iii) (`binding_unique_critical_of_strictMonoGrad`: criticals in `C` coincide). No new axiom.

HONEST TIER: FREE composition, CONDITIONAL on the binders leg (ii)+(iii) already carry — `hflow` (the
clamped Flow, the standing frontier), `hmono` (strict monotonicity on `C`), and the INTO-C hypotheses
`hC₁ : y₁ ∈ C`, `hC₂ : y₂ ∈ C` (a basin/trapping condition, INDEPENDENT of `hflow`, not proven here).
`hbdd₁`, `hbdd₂` are AUTOMATIC on the real Kuramoto energy (`kuramoto_bddBelow`). -/
theorem binding_omegaLimit_indep_of_init
    (H : E → ℝ) (g : E → E) (e₀ : E) (L : F →L[ℝ] E)
    (hH : Continuous H) (hgrad : ∀ z, HasGradientAt H (g z) z)
    (ϕ : Flow ℝ F) (x₁ x₂ : F)
    (hflow : ∀ z, HasDerivAt (fun s => ϕ s z) (-(restrictedGrad g e₀ L z)) 0)
    (hbdd₁ : BddBelow (Set.range fun t => restrictedEnergy H e₀ L (ϕ t x₁)))
    (hbdd₂ : BddBelow (Set.range fun t => restrictedEnergy H e₀ L (ϕ t x₂)))
    (C : Set F) (hmono : StrictMonoGradOn (restrictedGrad g e₀ L) C)
    {y₁ y₂ : F}
    (hy₁ : y₁ ∈ omegaLimit atTop ϕ {x₁}) (hy₂ : y₂ ∈ omegaLimit atTop ϕ {x₂})
    (hC₁ : y₁ ∈ C) (hC₂ : y₂ ∈ C) :
    y₁ = y₂ := by
  have hcrit₁ := binding_omegaLimit_subset_critical H g e₀ L hH hgrad ϕ x₁ hflow hbdd₁ y₁ hy₁
  have hcrit₂ := binding_omegaLimit_subset_critical H g e₀ L hH hgrad ϕ x₂ hflow hbdd₂ y₂ hy₂
  exact binding_unique_critical_of_strictMonoGrad (restrictedGrad g e₀ L) C hmono hC₁ hC₂ hcrit₁ hcrit₂

/-! ### (b) CLAMP DISTINCTNESS — the honest half (unconditional form is FALSE). -/

/-- **CLAMP-CHANGE = FREE-PROJECTED GRADIENT DIFFERENCE.** The difference of the two clamps' restricted
gradient fields at a point `y` is the free-projection (`L†`) of the change of the full gradient across
the clamp embeddings: `gSB(y) − gSA(y) = L†(g(ιB y) − g(ιA y))`. So two clamps separate at `y` IFF this
free-projected gradient difference is nonzero — the exact algebraic content of "the clamp change must
COUPLE to the free reservoir". A `map_sub` on the adjoint. -/
theorem restrictedGrad_sub_offset (g : E → E) (e₀A e₀B : E) (L : F →L[ℝ] E) (y : F) :
    restrictedGrad g e₀B L y - restrictedGrad g e₀A L y
      = ContinuousLinearMap.adjoint L (g (clampEmbed e₀B L y) - g (clampEmbed e₀A L y)) := by
  simp only [restrictedGrad, map_sub]

/-- **CLAMP SEPARATION — CONDITIONAL on a non-degeneracy witness (then pure logic).** If clamp A's
restricted force vanishes at its fixed point `yA` (`gSA yA = 0`) while clamp B's restricted force does
NOT vanish there (`gSB yA ≠ 0` — the witness), then A's and B's fixed points differ: `yA ≠ yB`. Three
lines, no convexity, no `C`. HONEST TIER: CONDITIONAL — the witness `gSB yA ≠ 0` is NOT derivable from
mere distinctness of clamps; the unconditional "distinct clamps ⇒ distinct fixed points" is FALSE (a
decoupled clamp gives `clamp ↦ fixedpoint` constant, design §2.1). -/
theorem fixedpoints_ne_of_nondegen
    (gSA gSB : F → F) {yA yB : F}
    (hA : gSA yA = 0) (hB : gSB yB = 0)
    (hnd : gSB yA ≠ 0) :
    yA ≠ yB := by
  intro h
  rw [h] at hnd
  exact hnd hB

/-- **CLAMP SEPARATION on the convex branch (the strongest true statement).** With clamp B's restricted
gradient strictly monotone on `C` (so B's fixed point `yB` is the WELL-DEFINED unique critical point in
`C`, leg (iii)) and the same non-degeneracy witness `gSB yA ≠ 0`, clamp A's fixed point differs from
B's: `yA ≠ yB`. The inequality itself rides ONLY the witness (`hmonoB`, `hCA`, `hCB` are carried to
NAME `yB` as "the settled state of clamp B", they do not enter the proof of the inequality). -/
theorem clamps_separate_of_nondegen
    (gSA gSB : F → F) (C : Set F) (hmonoB : StrictMonoGradOn gSB C)
    {yA yB : F} (hCA : yA ∈ C) (hCB : yB ∈ C)
    (hA : gSA yA = 0) (hB : gSB yB = 0) (hnd : gSB yA ≠ 0) : yA ≠ yB :=
  fixedpoints_ne_of_nondegen gSA gSB hA hB hnd

/-! ### Node records — the contraction corollary, Rung 0. -/

/-- (a) Free-state erasure: the clamped settle forgets the free-sites' initial condition on `C`. -/
def node_binding_omegaLimit_indep_of_init : NodeMeta :=
  { decl := ``binding_omegaLimit_indep_of_init, rung := 0, kind := .proven, root := .mathematics,
    title := "CONTRACTION COROLLARY (free-state erasure) CONDITIONAL: two clamped trajectories from DIFFERENT initial conditions whose ω-limits lie in the convex branch C settle to the SAME point (settle erases free-site initial state) — FREE composition of binding leg (ii)+(iii); carries hflow, hmono, and the INDEPENDENT into-C basin hypothesis (hbdd automatic on the real Kuramoto energy)",
    paper := "docs/CONTRACTION_COROLLARY_DESIGN_2026-07-08.md §1.2; composes binding_omegaLimit_subset_critical + binding_unique_critical_of_strictMonoGrad; SETTLE-TIMECOURSE null framing (W2 fork, NOT resolved)" }

/-- (b) Clamp-change = free-projected gradient difference (the witness, made explicit). -/
def node_restrictedGrad_sub_offset : NodeMeta :=
  { decl := ``restrictedGrad_sub_offset, rung := 0, kind := .proven, root := .mathematics,
    title := "CLAMP-CHANGE = FREE-PROJECTED GRADIENT DIFFERENCE: gSB(y)−gSA(y) = L†(g(ιB y)−g(ιA y)) — two clamps separate at y IFF this free-projected gradient difference ≠ 0 (the clamp must COUPLE to the free reservoir). map_sub on the adjoint",
    paper := "docs/CONTRACTION_COROLLARY_DESIGN_2026-07-08.md §2.2 (clamp-difference witness)" }

/-- (b) Clamp separation CONDITIONAL on the non-degeneracy witness (pure logic). -/
def node_fixedpoints_ne_of_nondegen : NodeMeta :=
  { decl := ``fixedpoints_ne_of_nondegen, rung := 0, kind := .proven, root := .mathematics,
    title := "CLAMP SEPARATION CONDITIONAL: gSA yA=0, gSB yB=0, and the NON-DEGENERACY WITNESS gSB yA≠0 ⇒ yA≠yB (three-line pure logic). The witness is NOT derivable from distinctness of clamps; the UNCONDITIONAL 'distinct clamps ⇒ distinct fixed points' is FALSE (decoupled-clamp counterexample, design §2.1)",
    paper := "docs/CONTRACTION_COROLLARY_DESIGN_2026-07-08.md §2.2; unconditional form REFUTED-BY-ANALYSIS (constant clamp↦fixedpoint map)" }

/-- (b) Clamp separation on the convex branch (names yB as the unique settled state). -/
def node_clamps_separate_of_nondegen : NodeMeta :=
  { decl := ``clamps_separate_of_nondegen, rung := 0, kind := .proven, root := .mathematics,
    title := "CLAMP SEPARATION on the convex branch: B's fixed point yB is the UNIQUE critical point in C (leg iii) and the witness gSB yA≠0 ⇒ yA≠yB; the inequality rides ONLY the witness (hmonoB/hCA/hCB carried to NAME yB)",
    paper := "docs/CONTRACTION_COROLLARY_DESIGN_2026-07-08.md §2.3; composes fixedpoints_ne_of_nondegen with binding_unique_critical_of_strictMonoGrad" }

end Foundation.Rung0
