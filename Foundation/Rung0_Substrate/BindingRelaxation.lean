/-
Rung 0 (substrate) — BINDING BY RELAXATION: the operation every rig performs, made a kernel node.

THE PICTURE (docs/GENERATION_AS_ROLLING_RELAXATION_2026-07-08.md; binding_by_relaxation.py). The
substrate does not ROUTE (fetch-key → deliver-value across isolated columns); it BINDS BY JOINT
RELAXATION. CLAMP a subset `S` of sites to fixed values (a partial / Dirichlet boundary condition),
run gradient flow on the FREE sites `F = Sᶜ`, and the settled fixed point simultaneously satisfies
all the clamped constraints. This file states the MATHEMATICAL content of that operation at the level
the existing machinery (Ascent/LaSalle/Kuramoto, Rung 0) supports — no more.

THE THEOREM, three legs, tiered honestly:

  (i) CLAMPING COMMUTES WITH THE GRADIENT.  Model the clamp as an AFFINE embedding of the free
      configuration into the full space, `ι(y) = e₀ + L y`, where `L : F →L E` is the free-coordinate
      inclusion and `e₀` carries the clamped values (the special case `E = ℝ^n`, `F = ℝ^{#free}`,
      `L` = inclusion of the free coordinate subspace, `e₀` = the clamped values on `S`). Define the
      RESTRICTED ENERGY `H_S(y) := H(ι y)`. Then `H_S` has gradient `∇H_S(y) = L†(∇H(ι y))` — the
      free-coordinate part of the full gradient. So the free sites descend the RESTRICTED functional;
      the clamped sites' gradient components are dropped (`L†` = the projection onto free coords in
      the coordinate case). `restrictedEnergy_hasGradientAt`. — PROVEN-KERNEL (chain rule + Riesz
      adjoint; a clean restriction of a smooth functional).

  (ii) CONVERGENCE.  The clamped flow (gradient flow of `H_S` on the free space `F`) converges to the
      CRITICAL SET of `H_S`: every ω-limit point `y` has `∇H_S(y) = 0`. This RIDES the hardened
      LaSalle capstone (`lasalle_gradientFlow_omegaLimit_subset_critical_of_bddBelow`, Rung 0) with
      `H := H_S`, `g := L†∘∇H∘ι`; leg (i) supplies the `hgrad` hypothesis at every free point.
      Hypotheses it still needs (stated, not hidden): `H` continuous (⇒ `H_S` continuous), `H` a
      gradient system on `E`, a genuine `Flow` on `F` that IS the `H_S`-gradient flow (`hflow` — the
      same Flow-construction frontier as `kuramoto_lasalle`), and `H_S` bounded below along the
      trajectory (`hbdd`; for the ACTUAL Kuramoto energy this is GLOBAL and automatic — see
      `kuramoto_binding_omegaLimit_subset_critical`, where only `hflow` remains). — PROVEN-KERNEL.

  (iii) UNIQUENESS ON THE HIGH-COHERENCE BRANCH.  IF the restricted gradient is STRICTLY MONOTONE on a
      convex region `C` (`StrictMonoGradOn` — the C¹ signature of STRICT CONVEXITY of `H_S` on `C`,
      i.e. the aligned / high-K basin), then the critical point in `C` is UNIQUE: two clamped fixed
      points in `C` coincide. So "joint satisfaction" is a WELL-DEFINED answer (the Lean content of
      the binding rig's punch-1 fix: anchored clamps ⇒ unique global-min). — PROVEN-KERNEL, but
      CONDITIONAL: `StrictMonoGradOn gS C` is a stated HYPOTHESIS BINDER, asserted only on the branch
      `C`, NEVER globally. The XY energy is non-convex globally (frustration, multiple locked states);
      uniqueness is claimed GIVEN the convex branch, not for the whole configuration space. This is
      the honest tier — the convexity is a named condition, exactly like the NK conditionals, and no
      derived VALUE appears in it (anti-circularity trivially clean: the hypothesis is a purely
      abstract monotonicity of the field, carries no canon constant).

SCOPE / CARRIED (honest boundary): the abstract clamp is a linear-`L` reparametrization; the coordinate
"clamp a subset of Fin n sites" is the special case (`L` = the coordinate inclusion). Existence of the
`Flow` (global integral curves + group law) is NOT constructed here — it is the standing Stage-6 frontier
inherited from `KuramotoFlow.lean`, shared by every dynamics capstone in this repo. The bridge
`StrictConvexOn H_S C ⟹ StrictMonoGradOn (∇H_S) C` (standard convex-analysis first-order characterisation)
is CARRIED — the monotone-gradient form IS the analytic content needed and is proven directly.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Kuramoto

namespace Foundation.Rung0
open Foundation.Meta Filter Topology InnerProductSpace
open scoped RealInnerProductSpace

variable {E F : Type*}
  [NormedAddCommGroup E] [InnerProductSpace ℝ E] [CompleteSpace E]
  [NormedAddCommGroup F] [InnerProductSpace ℝ F] [CompleteSpace F]

/-- The affine CLAMP-EMBEDDING: place the free configuration `y : F` into the full phase space `E` at
the clamp offset `e₀` via the free-coordinate inclusion `L`, `ι(y) = e₀ + L y`. "Clamp a subset `S` of
sites, keep the free sites `F = Sᶜ` variable" is the special case `E = ℝ^n`, `F = ℝ^{#free}`, `L` = the
inclusion of the free coordinate subspace, and `e₀` = the clamped values on `S` (zero on the free
coords). A partial / Dirichlet boundary condition on the coherence field. -/
def clampEmbed (e₀ : E) (L : F →L[ℝ] E) (y : F) : E := e₀ + L y

/-- The RESTRICTED ENERGY `H_S(y) := H(ι y)` — the full coherence energy `H` with the clamped sites held
fixed at `e₀`, read as a functional of the free configuration `y` alone. This is what the free sites
descend under the clamped flow (leg (i)). -/
def restrictedEnergy (H : E → ℝ) (e₀ : E) (L : F →L[ℝ] E) : F → ℝ :=
  fun y => H (clampEmbed e₀ L y)

/-- The RESTRICTED GRADIENT FIELD `g_S(y) := L†(g(ι y))` — the free-coordinate part of the full
gradient `g = ∇H`, pulled back through the clamp embedding by the adjoint `L†`. In the coordinate case
`L†` is the projection onto the free coordinates, so `g_S` is literally `∇H` with the clamped
components dropped. Leg (i) proves this IS the gradient of `restrictedEnergy`. -/
noncomputable def restrictedGrad (g : E → E) (e₀ : E) (L : F →L[ℝ] E) : F → F :=
  fun y => ContinuousLinearMap.adjoint L (g (clampEmbed e₀ L y))

/-- **Leg (i) — CLAMPING COMMUTES WITH THE GRADIENT.** If the full energy `H` has gradient `g(ι y)` at
the clamped point `ι y = clampEmbed e₀ L y`, then the RESTRICTED energy `H_S = restrictedEnergy H e₀ L`
has gradient `L†(g(ι y)) = restrictedGrad g e₀ L y` at `y`. The free sites descend the restricted
functional; the clamped components are projected out by `L†`. Proof: chain rule for the affine embed
(`H ∘ ι`, derivative `(toDual E (g(ι y))) ∘ L`) plus the Riesz–adjoint identity
`⟪L† w, v⟫_F = ⟪w, L v⟫_E`. A clean restriction of a smooth functional. -/
theorem restrictedEnergy_hasGradientAt
    (H : E → ℝ) (g : E → E) (e₀ : E) (L : F →L[ℝ] E) (y : F)
    (hy : HasGradientAt H (g (clampEmbed e₀ L y)) (clampEmbed e₀ L y)) :
    HasGradientAt (restrictedEnergy H e₀ L) (restrictedGrad g e₀ L y) y := by
  rw [hasGradientAt_iff_hasFDerivAt]
  -- the affine embedding `ι(z) = e₀ + L z` has (constant-shifted) derivative `L`.
  have hι : HasFDerivAt (fun z : F => e₀ + L z) L y := (L.hasFDerivAt).const_add e₀
  -- `H` in Fréchet form at the clamped point.
  have hHf : HasFDerivAt H (toDual ℝ E (g (clampEmbed e₀ L y))) (clampEmbed e₀ L y) :=
    hy.hasFDerivAt
  -- chain rule: `H_S = H ∘ ι` has derivative `(toDual E (g(ι y))) ∘ L`.
  have hcomp : HasFDerivAt (restrictedEnergy H e₀ L)
      ((toDual ℝ E (g (clampEmbed e₀ L y))).comp (L : F →L[ℝ] E)) y := hHf.comp y hι
  -- identify that composed dual functional with the dual of the adjoint (restricted) gradient.
  have hfun : (toDual ℝ E (g (clampEmbed e₀ L y))).comp (L : F →L[ℝ] E)
      = toDual ℝ F (restrictedGrad g e₀ L y) := by
    ext v
    simp only [ContinuousLinearMap.comp_apply, toDual_apply_apply]
    exact (L.adjoint_inner_left v (g (clampEmbed e₀ L y))).symm
  rw [hfun] at hcomp
  exact hcomp

/-- **Leg (ii) — CONVERGENCE OF THE CLAMPED FLOW.** Given a genuine `Flow ϕ` on the free space `F` that
IS the gradient flow of the restricted energy `H_S` (velocity `−g_S` at every basepoint), every
ω-limit point of the clamped trajectory is a CRITICAL POINT of `H_S`: `restrictedGrad g e₀ L y = 0`.
Rides the hardened LaSalle capstone `lasalle_gradientFlow_omegaLimit_subset_critical_of_bddBelow`:
continuity of `H_S` comes from continuity of `H`, the `hgrad` hypothesis at every free point is leg
(i), and `hbdd` (bounded below along the trajectory) plus the `Flow` `hflow` are the stated inputs.
The single genuinely-frontier hypothesis is `hflow` — the Flow-from-vector-field construction, shared
with `kuramoto_lasalle`. -/
theorem binding_omegaLimit_subset_critical
    (H : E → ℝ) (g : E → E) (e₀ : E) (L : F →L[ℝ] E)
    (hH : Continuous H) (hgrad : ∀ z, HasGradientAt H (g z) z)
    (ϕ : Flow ℝ F) (x : F)
    (hflow : ∀ z, HasDerivAt (fun s => ϕ s z) (-(restrictedGrad g e₀ L z)) 0)
    (hbdd : BddBelow (Set.range fun t => restrictedEnergy H e₀ L (ϕ t x))) :
    ∀ y ∈ omegaLimit atTop ϕ {x}, restrictedGrad g e₀ L y = 0 := by
  refine lasalle_gradientFlow_omegaLimit_subset_critical_of_bddBelow
    ϕ (restrictedEnergy H e₀ L) (restrictedGrad g e₀ L)
    (hH.comp (continuous_const.add L.continuous)) x
    (fun z => restrictedEnergy_hasGradientAt H g e₀ L z (hgrad (clampEmbed e₀ L z)))
    hflow hbdd

/-- Strict monotonicity of a gradient field on a set `C` — the C¹ SIGNATURE OF STRICT CONVEXITY of the
energy on `C` (for a differentiable functional, strict convexity on a convex `C` is equivalent to strict
monotonicity of the gradient on `C`). Used ONLY as a HYPOTHESIS BINDER for leg (iii): it names the
"aligned / high-K basin" convexity condition and is asserted on the branch `C` alone, never globally. -/
def StrictMonoGradOn (gS : F → F) (C : Set F) : Prop :=
  ∀ ⦃y₁ : F⦄, y₁ ∈ C → ∀ ⦃y₂ : F⦄, y₂ ∈ C → y₁ ≠ y₂ → 0 < ⟪gS y₁ - gS y₂, y₁ - y₂⟫

omit [CompleteSpace F] in
/-- **Leg (iii) — UNIQUENESS ON THE CONVEX (high-coherence) BRANCH — CONDITIONAL.** IF the restricted
gradient `gS` is strictly monotone on a region `C` (`StrictMonoGradOn gS C`, the named strict-convexity
hypothesis on the aligned basin), then any two critical points of the clamped flow inside `C` COINCIDE:
`gS y₁ = 0`, `gS y₂ = 0`, `y₁, y₂ ∈ C` ⟹ `y₁ = y₂`. So the joint-satisfaction fixed point is a
WELL-DEFINED answer on the convex branch. Honest tier: the conclusion is uniqueness GIVEN the convexity
binder — NOT a global claim (XY energy is non-convex globally). Proof: strict monotonicity at two
critical points gives `0 < ⟪0 − 0, y₁ − y₂⟫ = 0`, a contradiction unless `y₁ = y₂`. -/
theorem binding_unique_critical_of_strictMonoGrad
    (gS : F → F) (C : Set F) (hmono : StrictMonoGradOn gS C)
    {y₁ y₂ : F} (h1 : y₁ ∈ C) (h2 : y₂ ∈ C)
    (hc1 : gS y₁ = 0) (hc2 : gS y₂ = 0) : y₁ = y₂ := by
  by_contra hne
  have h := hmono h1 h2 hne
  rw [hc1, hc2, sub_zero, inner_zero_left] at h
  exact absurd h (lt_irrefl 0)

/-- **Leg (ii) on the ACTUAL Kuramoto energy** — binding by relaxation for the real coherence system,
modulo only the `Flow` construction. Clamp any subset (embed via `L`, `e₀`) of the frozen-amplitude
Kuramoto/XY energy `H(φ) = −∑ Kᵢⱼ cos(φᵢ−φⱼ)`; the clamped gradient flow converges to the joint
critical set. Everything the abstract leg (ii) needs is DISCHARGED for this energy: `kuramoto_continuous`,
`kuramoto_hasGradientAt`, and `hbdd` — AUTOMATIC because `H_S` inherits the GLOBAL lower bound
`H ≥ −∑|K|` (`kuramoto_bddBelow`) since its values are values of `H`. The only remaining hypothesis is
`hflow` — exactly the standing Flow-construction frontier (identical to `kuramoto_lasalle`). -/
theorem kuramoto_binding_omegaLimit_subset_critical
    {n : ℕ} (K : Fin n → Fin n → ℝ)
    (e₀ : EuclideanSpace ℝ (Fin n)) (L : F →L[ℝ] EuclideanSpace ℝ (Fin n))
    (ϕ : Flow ℝ F) (x : F)
    (hflow : ∀ z, HasDerivAt (fun s => ϕ s z) (-(restrictedGrad (kuramotoGrad K) e₀ L z)) 0) :
    ∀ y ∈ omegaLimit atTop ϕ {x}, restrictedGrad (kuramotoGrad K) e₀ L y = 0 := by
  refine binding_omegaLimit_subset_critical (kuramotoEnergy K) (kuramotoGrad K) e₀ L
    (kuramoto_continuous K) (kuramoto_hasGradientAt K) ϕ x hflow ?_
  -- hbdd: `H_S` along the trajectory only takes values of the globally-bounded-below Kuramoto energy.
  refine (kuramoto_bddBelow K).mono (fun z hz => ?_)
  obtain ⟨t, rfl⟩ := hz
  exact ⟨clampEmbed e₀ L (ϕ t x), rfl⟩

/-! ### Node records — binding by relaxation (the binding atom), Rung 0. -/

/-- Leg (i): clamping commutes with the gradient (the restricted functional is what the free sites
descend). -/
def node_restrictedEnergy_hasGradientAt : NodeMeta :=
  { decl := ``restrictedEnergy_hasGradientAt, rung := 0, kind := .proven, root := .mathematics,
    title := "Binding leg (i): clamping commutes with the gradient — H_S(y)=H(e₀+Ly) has gradient L†(∇H(ι y)) (free-coord part of ∇H); chain rule + Riesz adjoint. The free sites descend the RESTRICTED functional",
    paper := "docs/GENERATION_AS_ROLLING_RELAXATION_2026-07-08.md; binding_by_relaxation.py (clamp partial sites, one gradient-flow settle)" }

/-- Leg (ii): the clamped flow converges to the joint critical set (rides LaSalle). -/
def node_binding_omegaLimit_subset_critical : NodeMeta :=
  { decl := ``binding_omegaLimit_subset_critical, rung := 0, kind := .proven, root := .mathematics,
    title := "Binding leg (ii): clamped gradient flow of H_S ⇒ ω-limit ⊆ {∇H_S=0} (joint critical set); instantiates the hardened LaSalle capstone with the restricted gradient (leg i), only hflow (Flow construction) frontier",
    paper := "instantiates lasalle_gradientFlow_omegaLimit_subset_critical_of_bddBelow on the restricted energy; docs/GENERATION_AS_ROLLING_RELAXATION_2026-07-08.md" }

/-- Leg (iii): CONDITIONAL uniqueness on the convex (high-coherence) branch — the hypothesis binder. -/
def node_binding_unique_critical_of_strictMonoGrad : NodeMeta :=
  { decl := ``binding_unique_critical_of_strictMonoGrad, rung := 0, kind := .proven, root := .mathematics,
    title := "Binding leg (iii) CONDITIONAL: StrictMonoGradOn gS C (strict-convexity signature on the aligned basin) ⇒ the clamped fixed point in C is UNIQUE; joint satisfaction well-defined GIVEN the convex branch (NOT global — XY non-convex globally)",
    paper := "binding_by_relaxation.py §A punch-1 (anchored clamps ⇒ unique global-min); convex-branch hypothesis binder (StrictConvexOn⟹StrictMonoGrad carried)" }

/-- Leg (ii) instantiated on the ACTUAL Kuramoto energy (hbdd automatic; only hflow frontier). -/
def node_kuramoto_binding_omegaLimit_subset_critical : NodeMeta :=
  { decl := ``kuramoto_binding_omegaLimit_subset_critical, rung := 0, kind := .proven, root := .rooted,
    title := "Binding by relaxation on the REAL Kuramoto energy: clamp a subset, clamped flow ⇒ ω-limit ⊆ {∇H_S=0}; discharges continuity/gradient/bddBelow for the actual coherence energy (hbdd AUTOMATIC via kuramoto_bddBelow), only hflow frontier",
    paper := "instantiates binding_omegaLimit_subset_critical on kuramotoEnergy; corpus LT-02 …pure_math.md; docs/GENERATION_AS_ROLLING_RELAXATION_2026-07-08.md" }

end Foundation.Rung0
