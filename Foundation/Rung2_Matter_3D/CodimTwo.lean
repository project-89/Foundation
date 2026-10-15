/-
Rung 2 (matter / 3D) — the CODIMENSION-2 nodal theorem (linear / infinitesimal core).

The band-touching of a bipartite lattice is the zero set of a single COMPLEX structure factor
`f : ℝ^d → ℂ`, `f(k)=Σⱼ e^{i k·δⱼ}` (the off-diagonal block of the chiral Bloch Hamiltonian
`H=[[0,f],[f*,0]]`). Because `f` is ℂ-valued, `f(k)=0` is TWO real conditions (`Re f=0 ∧ Im f=0`),
so the zero set has **codimension 2 — independent of d.** That one fact is the whole dimensional
ladder, and the reason "what the progression adds" is exactly point → line → surface:
  d=2 (honeycomb): 2−2 = 0 → isolated Dirac **POINTS** (K, K')
  d=3 (diamond)  : 3−2 = 1 → a nodal **LINE**
  d=4 (4-diamond): 4−2 = 2 → a nodal **SURFACE**
It is also the necessity half of the 2D→3D rung promotion: point defects (d=2) annihilate by
diffusion → matter doesn't persist; line defects (d=3) cannot annihilate pointwise → matter
persists. (LT-85 Thm 4.1; LT-82 §4.)

WHAT IS PROVEN HERE — the rigorous CORE (the dimension count). At a regular (submersive) zero the
tangent space to `{f=0}` is `ker(df_x)`, with `df_x : ℝ^d → ℂ` surjective; rank–nullity together
with `finrank_ℝ ℂ = 2` forces `dim ker = d−2`. This is *why the codimension is exactly 2* (= the
real dimension of ℂ). We abstract the differential as a surjective linear map `L`.

HONEST SCOPE — the GLOBAL statement is a MATHLIB GAP (FRONTIER / upstream), not claimed here.
"`f⁻¹(0)` is a smooth `(d−2)`-MANIFOLD when 0 is a regular value" is currently *not even statable*
in mathlib: the regular-value theorem is unformalized and there is no `Submanifold` / codimension
notion (scoped 2026-06-20). The LOCAL analytic core EXISTS — `HasStrictFDerivAt.implicitToOpen`
`PartialHomeomorph` (`Analysis/Calculus/Implicit.lean`): a surjective derivative straightens `f`
so `f⁻¹` is locally `{pt} × ker f'`. Globalizing those charts into a manifold structure on `f⁻¹(0)`
is the missing upstream construction. So we certify the dimension (this file); the manifold
packaging is FRONTIER.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung2
open Foundation.Meta Module

/-- **Codim-2 core.** A surjective ℝ-linear map into ℂ (the differential of the structure factor at
a regular zero) has kernel of real dimension `d−2`: rank–nullity + `finrank_ℝ ℂ = 2`. This is the
infinitesimal content of "the band touching is codimension 2" — codim = the real dimension of ℂ. -/
theorem codim_two_kernel {d : ℕ} (L : (Fin d → ℝ) →ₗ[ℝ] ℂ) (hL : Function.Surjective L) :
    Module.finrank ℝ (LinearMap.ker L) = d - 2 := by
  have hrn := L.finrank_range_add_finrank_ker
  have hrange : LinearMap.range L = ⊤ := LinearMap.range_eq_top.mpr hL
  have hr : Module.finrank ℝ (LinearMap.range L) = 2 := by
    rw [hrange, finrank_top, Complex.finrank_real_complex]
  have hsrc : Module.finrank ℝ (Fin d → ℝ) = d := Module.finrank_fin_fun ℝ
  rw [hr, hsrc] at hrn
  omega

/-- `d = 2`: isolated **Dirac POINTS** (honeycomb) — the codim-2 zero set has tangent dimension `0`. -/
theorem codim_two_dirac_points (L : (Fin 2 → ℝ) →ₗ[ℝ] ℂ) (hL : Function.Surjective L) :
    Module.finrank ℝ (LinearMap.ker L) = 0 :=
  codim_two_kernel L hL

/-- `d = 3`: a **nodal LINE** (diamond) — tangent dimension `1`; the line defect is persistent matter. -/
theorem codim_two_nodal_line (L : (Fin 3 → ℝ) →ₗ[ℝ] ℂ) (hL : Function.Surjective L) :
    Module.finrank ℝ (LinearMap.ker L) = 1 :=
  codim_two_kernel L hL

/-- `d = 4`: a **nodal SURFACE** (4-diamond) — tangent dimension `2`; completes point→line→surface. -/
theorem codim_two_nodal_surface (L : (Fin 4 → ℝ) →ₗ[ℝ] ℂ) (hL : Function.Surjective L) :
    Module.finrank ℝ (LinearMap.ker L) = 2 :=
  codim_two_kernel L hL

/-- Node records. All `proven` — the codim-2 core + the d=2/3/4 dimensional ladder. The GLOBAL
`(d−2)`-manifold statement is a mathlib gap (header), documented as FRONTIER, not a node. -/
def node_codim_two : NodeMeta :=
  { decl := ``codim_two_kernel, rung := 2, kind := .proven, root := .mathematics,
    title := "Codim-2 core: submersive ℂ-valued constraint ⇒ kernel/tangent dim d−2 (codim = real-dim ℂ = 2; LT-85 Thm 4.1)",
    paper := "papers/current/lattice_theory/d_dim_geometry_selection_theorem.md §4 Thm 4.1 (LT-85); 3d_geometry_selection_theorem.md §4 (LT-82)" }

def node_dirac_points : NodeMeta :=
  { decl := ``codim_two_dirac_points, rung := 2, kind := .proven, root := .mathematics,
    title := "d=2: Dirac POINTS (tangent dim 0) — the honeycomb band touching is codim-2 points (LT-77/81)",
    paper := "papers/current/lattice_theory/honeycomb_dirac_propagator.md (LT-77); geometry_selection_theorem.md (LT-81)" }

def node_nodal_line : NodeMeta :=
  { decl := ``codim_two_nodal_line, rung := 2, kind := .proven, root := .mathematics,
    title := "d=3: nodal LINE (tangent dim 1) — the diamond band touching is a codim-2 line ⇒ persistent matter (LT-82)",
    paper := "papers/current/lattice_theory/3d_geometry_selection_theorem.md §4 (LT-82)" }

def node_nodal_surface : NodeMeta :=
  { decl := ``codim_two_nodal_surface, rung := 2, kind := .proven, root := .mathematics,
    title := "d=4: nodal SURFACE (tangent dim 2) — completes the point→line→surface ladder (LT-85)",
    paper := "papers/current/lattice_theory/d_dim_geometry_selection_theorem.md §4 (LT-85)" }

end Foundation.Rung2
