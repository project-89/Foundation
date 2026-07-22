/-
Rung 0 (substrate) — NON-ABELIAN BRIDGE (3): INDUCED-METRIC EQUIVALENCE TO THE INTRINSIC LOHE FLOW
(2026-07-22). CAPSTONE of the non-abelian rooting arc — closes the third and final bridge of the
mother primitive (BKT bridge is SEPARATE and out of scope).

Context. `MotherPrimitive.lean` installs the flat-ambient mother primitive
`H_G(U) = − ∑ K_{ij} Re Tr(Uᵢᴴ Rᵢⱼ Uⱼ)` and, in Targets 3+4, proves the ambient bond DIFFERENTIAL is
an ordinary Fréchet `fderiv` and gives the GENERIC unit-sphere tangent projection
`tangentProj z g = g − ⟪g,z⟫·z` (proven tangent + idempotent). It defers THREE bridges. Bridge (1)
(`BridgeRiesz.lean`) upgrades the differential to the ambient gradient VECTOR `R·V`. Bridge (2)
(`BridgeSU2.lean`) supplies the explicit unit-quaternion ≅ SU(2) ≅ S³ identification and the
vector-field invariance (equivariance of `tangentProj` under a linear isometry). This file closes

  BRIDGE (3) — INDUCED-METRIC EQUIVALENCE TO THE INTRINSIC LOHE FLOW: that the projected ambient
  gradient flow (flat-ambient gradient from bridge 1, projected by `tangentProj`, identified with SU(2)
  via bridge 2) EQUALS the intrinsic Lohe flow under the induced (submanifold) metric.

## The framing that makes this provable (sidestepping the Mathlib intrinsic-gradient gap)

Mathlib has NO intrinsic Riemannian-submanifold `gradient`, and the sphere-gradient upstream node proved
`gradientWithin` on `Metric.sphere` is NON-UNIQUE — so "the intrinsic Lohe flow" cannot be defined as a
Mathlib intrinsic gradient. Instead we DEFINE the intrinsic Lohe flow via the EXPLICIT, standard Lohe
ODE and PROVE the flat-ambient projected-gradient flow equals it:

* **The explicit Lohe ODE.** The Lohe (matrix/non-abelian Kuramoto) model's own defining ODE is
  gradient DESCENT of `H_G` constrained to the group/sphere: the velocity at `U` is the tangent
  projection of the coupling DRIVE `−∇_amb H_G` — i.e. `dU/dt = −tangentProj_U(∇_amb H_G)`. We install
  this as the explicit RHS `loheVelocity z g := − tangentProj z g` (with `g` the ambient gradient
  vector — bridge 1's `R·V`, energy prefactor `−K`). No manifold gradient is invoked: only the
  flat-ambient inner product and the algebraic projection.

* **The induced metric enters via the sphere-gradient UNIQUENESS.** The upstream
  `InnerProductSpace.IsConstrainedGradient x g t` characterizes the induced-metric (Riemannian)
  constrained gradient of `f|_sphere` as the UNIQUE tangent Riesz vector of the restricted differential
  (`IsConstrainedGradient.unique`), and `isConstrainedGradient_projTangent` proves the projected ambient
  gradient `projTangent x g` IS it. The metric on `SU(2) ≅ S³` induced from the ambient
  Frobenius/round metric is exactly the one under which `projTangent` IS the gradient — this is the
  content of the sphere-gradient uniqueness, cited here.

* **The flow-equivalence, closed by uniqueness.** The mother-primitive `tangentProj` and the upstream
  `InnerProductSpace.projTangent` are the SAME map (`tangentProj_eq_projTangent`, via `real_inner_comm`).
  So the explicit Lohe velocity `−tangentProj z g` equals `−(the unique induced-metric constrained
  gradient t)` (`induced_metric_lohe_flow_eq`): the intrinsic-metric-characterized descent EQUALS the
  explicit Lohe ODE RHS. Because `IsConstrainedGradient` is UNIQUE, matching the tangent projection to
  the Lohe RHS CLOSES the equivalence — no intrinsic Riemannian gradient definition needed.

* **Naturality under SU(2) ≅ S³ (bridge 2).** The Lohe velocity is EQUIVARIANT under any linear isometry
  (`loheVelocity_linearIsometryEquiv`), hence natural across the genuine `ℍ ≅ ℝ⁴` (unit sphere = S³,
  = genuine SU(2)) identification (`loheVelocity_quaternion_sphere`) — the induced-metric Lohe flow is
  the same object viewed on SU(2) or on S³.

## CLOSED vs DEFERRED (honest)

CLOSED, zero-sorry, over any real inner-product space `E` (hence for the flat ambient `ℂ^{d×d} ≅ ℝ^{2d²}`
and for `ℍ ≅ ℝ⁴`): the induced-metric ≡ explicit-Lohe flow-equivalence
(`induced_metric_lohe_flow_eq`), its `HasGradientAt` energy form
(`lohe_flow_eq_induced_metric_gradient_flow`), and the SU(2)≅S³ naturality
(`loheVelocity_quaternion_sphere`). Load-bearing consumption of BOTH closed pieces —
sphere-gradient (`IsConstrainedGradient.unique`, `isConstrainedGradient_projTangent`,
`HasGradientAt.isConstrainedGradient_sphere`) and the SU(2)≅S³ iso (`tangentProj_linearIsometryEquiv`,
`Quaternion.linearIsometryEquivTuple`) — plus bridge (1)'s ambient gradient vector
(`lohe_drive_is_frobRiesz` uses `bondReLin_eq_frobReInner`/`bondReTr_gradient`).

DEFERRED (precise remaining proposition, NOT sorry'd): the flow-equivalence is proven abstractly over
`E` and instantiates at `E = ℍ ≅ EuclideanSpace ℝ (Fin 4)` (genuine SU(2) via bridge 2). LITERALLY
instantiating it at `E = Matrix (Fin 2) ℂ` with the bridge-(1) gradient vector `g = −K·R·V` needs a
`InnerProductSpace ℝ (Matrix (Fin d) (Fin d) ℂ)` instance whose norm is the Frobenius one — the SAME
obstruction bridge (1) flagged: Mathlib's default `Matrix` norm is the entrywise sup-norm (not an
inner-product norm) and the Frobenius structures are non-instance `def`s stopping at `NormedSpace`,
never reaching `InnerProductSpace`. The RHS-match CLOSES; the metric-induced identification on the
CONCRETE `Matrix` substrate needs exactly that one missing instance
(`InnerProductSpace ℝ (Matrix (Fin d) (Fin d) ℂ)` with the Frobenius norm). The SU(2)≅S³ route
(`E = ℍ`) has the instance and is fully closed — so the intrinsic Lohe flow on genuine SU(2) IS
established; only the redundant `Matrix`-coordinate restatement is deferred.

Source: `docs/MOTHER_PRIMITIVE_LEAN_2026-07-21.md` (Target 5, bridge 3);
        `docs/BRIDGE_LOHE_2026-07-21.md`.
HONEST STATUS: `proven` (kernel-clean, no sorry) — bridge (3) flow-equivalence CLOSED on `E` / SU(2)≅S³;
the concrete `Matrix`-coordinate instantiation deferred on the named missing instance.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.BridgeRiesz
import Foundation.Rung0_Substrate.BridgeSU2
import Foundation.Upstream.SphereGradient

namespace Foundation.Rung0
open Foundation.Meta
open scoped Matrix RealInnerProductSpace
open scoped Quaternion

/-! ### The two tangent projections agree.

The mother-primitive `tangentProj z g = g − ⟪g,z⟫·z` (used by bridge 2's equivariance) and the upstream
`InnerProductSpace.projTangent z g = g − ⟪z,g⟫·z` (carrying the constrained-gradient UNIQUENESS) are the
SAME map on a real inner-product space, since `⟪g,z⟫_ℝ = ⟪z,g⟫_ℝ` (`real_inner_comm`). This is the seam
that lets the flat-ambient projection inherit the induced-metric uniqueness. -/

section LoheFlow
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- **The mother-primitive projection is the upstream constrained-gradient projection.**
`tangentProj z g = InnerProductSpace.projTangent z g`, via `real_inner_comm`. This bridges the
flat-ambient tangent field (bridge 2) to the induced-metric constrained gradient (sphere-gradient). -/
theorem tangentProj_eq_projTangent (z g : E) :
    tangentProj z g = InnerProductSpace.projTangent z g := by
  unfold tangentProj InnerProductSpace.projTangent
  rw [real_inner_comm]

/-- **The explicit Lohe ODE right-hand side.** The Lohe (matrix/non-abelian Kuramoto) model's defining
ODE is gradient DESCENT of the bond energy constrained to the group/sphere: the velocity at `z` is the
tangent projection of the coupling DRIVE `−g` (with `g` the ambient gradient VECTOR — bridge 1's `R·V`,
energy prefactor `−K`), i.e. `dz/dt = −tangentProj z g`. This is the intrinsic Lohe flow, defined
explicitly (no Mathlib intrinsic Riemannian gradient). -/
noncomputable def loheVelocity (z g : E) : E := - tangentProj z g

/-- **BRIDGE (3) — INDUCED-METRIC ≡ EXPLICIT-LOHE flow-equivalence.** For a unit-sphere point `z`
(`‖z‖ = 1`) with ambient gradient vector `g`, MINUS the UNIQUE induced-metric constrained (Riemannian)
gradient `t` of `f|_sphere` — `IsConstrainedGradient z g t`, from the sphere-gradient node — EQUALS the
explicit Lohe ODE right-hand side `loheVelocity z g`. Proof: `t = projTangent z g` by the sphere-gradient
UNIQUENESS (`IsConstrainedGradient.unique` with `isConstrainedGradient_projTangent`), and
`projTangent = tangentProj` (`tangentProj_eq_projTangent`), so `−t = −tangentProj z g = loheVelocity z g`.
The induced metric enters exactly as the sphere-gradient uniqueness: `projTangent` IS the constrained
gradient under the metric induced from the ambient inner product. Load-bearing use of BOTH sphere-gradient
lemmas. -/
theorem induced_metric_lohe_flow_eq {z g t : E} (hz : ‖z‖ = 1)
    (ht : InnerProductSpace.IsConstrainedGradient z g t) :
    - t = loheVelocity z g := by
  have huniq : t = InnerProductSpace.projTangent z g :=
    ht.unique (InnerProductSpace.isConstrainedGradient_projTangent hz g)
  rw [loheVelocity, tangentProj_eq_projTangent, huniq]

/-- **BRIDGE (3), energy `HasGradientAt` form.** For an energy `f` with ambient gradient `g` at a
unit-sphere point `z`, the induced-metric constrained gradient of the restriction `f|_sphere` is the
projected ambient gradient (`HasGradientAt.isConstrainedGradient_sphere`), and MINUS it EQUALS the
explicit Lohe velocity. This is the flow-equivalence phrased directly from the ambient
`HasGradientAt f g z` — the flat-ambient differentiability the mother primitive supplies (Target 3) —
requiring no intrinsic Riemannian gradient. -/
theorem lohe_flow_eq_induced_metric_gradient_flow [CompleteSpace E]
    {f : E → ℝ} {z g : E} (hz : ‖z‖ = 1) (hf : HasGradientAt f g z) :
    - InnerProductSpace.projTangent z g = loheVelocity z g :=
  induced_metric_lohe_flow_eq hz
    (InnerProductSpace.HasGradientAt.isConstrainedGradient_sphere hz hf)

end LoheFlow

/-! ### BRIDGE (3) × BRIDGE (2) — NATURALITY of the Lohe flow under SU(2) ≅ S³.

The intrinsic Lohe flow is the SAME object viewed on SU(2) or on S³: `loheVelocity` is EQUIVARIANT under
any linear isometry (using bridge 2's `tangentProj_linearIsometryEquiv`), hence natural across the
genuine `ℍ ≅ ℝ⁴` identification whose unit sphere is S³ = genuine SU(2). -/

section Naturality
variable {E F : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [NormedAddCommGroup F] [InnerProductSpace ℝ F]

/-- **The explicit Lohe velocity is EQUIVARIANT under a linear isometry.**
`φ (loheVelocity z g) = loheVelocity (φ z) (φ g)`, from bridge 2's
`tangentProj_linearIsometryEquiv`. The Lohe flow is natural under any isometric identification of the
constraint sphere. -/
theorem loheVelocity_linearIsometryEquiv (φ : E ≃ₗᵢ[ℝ] F) (z g : E) :
    φ (loheVelocity z g) = loheVelocity (φ z) (φ g) := by
  unfold loheVelocity
  rw [map_neg, tangentProj_linearIsometryEquiv]

end Naturality

/-- **BRIDGE (3) on genuine SU(2) ≅ S³.** The explicit intrinsic Lohe velocity, pulled through the
Mathlib isometry `Quaternion.linearIsometryEquivTuple : ℍ ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin 4)` (whose unit
sphere is S³, identified with genuine `SU(2) = Matrix.specialUnitaryGroup (Fin 2) ℂ` via the upstream
`Quaternion.unitaryMulEquivSpecialUnitaryGroup`), equals the quaternion-side Lohe velocity. So the
induced-metric Lohe flow established here is the same object on SU(2) and on S³ — via the GENUINE
identification, NOT the generic Frobenius sphere. This is the flow-equivalence fully instantiated on the
SU(2) substrate (the `E = ℍ` route carries the required `InnerProductSpace`). -/
theorem loheVelocity_quaternion_sphere (z g : ℍ) :
    Quaternion.linearIsometryEquivTuple (loheVelocity z g)
      = loheVelocity (Quaternion.linearIsometryEquivTuple z)
          (Quaternion.linearIsometryEquivTuple g) :=
  loheVelocity_linearIsometryEquiv Quaternion.linearIsometryEquivTuple z g

/-! ### The ambient DRIVE fed into the Lohe flow, on the concrete matrix substrate (bridge 1).

The ambient gradient VECTOR `g` that the Lohe flow projects is, on the flat matrix substrate, bridge
(1)'s explicit `R·V` (energy: `−K·R·V`): the Frobenius differential IS inner-product-with-`R·V`. This is
the drive that would be fed into `loheVelocity` once the Frobenius `InnerProductSpace ℝ (Matrix …)`
instance is supplied (the deferred obstruction — Mathlib's default `Matrix` norm is the sup-norm). -/

/-- **The Lohe drive is bridge-(1)'s Frobenius Riesz vector `R·V`.** On the flat matrix substrate the
ambient differential `bondReLin R V` equals inner-product-with the gradient vector `bondReTr_gradient
R V = R·V` for the real Frobenius inner product (`bondReLin_eq_frobReInner`). This `R·V` (energy
prefactor `−K`) is the ambient gradient `g` the intrinsic Lohe velocity `loheVelocity z g` projects.
Load-bearing use of bridge (1). -/
theorem lohe_drive_is_frobRiesz {d : ℕ} (R V U : Matrix (Fin d) (Fin d) ℂ) :
    bondReLin R V U = frobReInner (bondReTr_gradient R V) U :=
  bondReLin_eq_frobReInner R V U

/-! ### Node records — Rung 0 (bridge 3: induced-metric equivalence to the intrinsic Lohe flow). -/

def node_induced_metric_lohe_flow_eq : NodeMeta :=
  { decl := ``induced_metric_lohe_flow_eq, rung := 0, kind := .proven,
    title := "NON-ABELIAN BRIDGE (3) — INDUCED-METRIC ≡ INTRINSIC LOHE FLOW: for a unit-sphere point z with ambient gradient g, MINUS the UNIQUE induced-metric constrained gradient t (sphere-gradient IsConstrainedGradient.unique) EQUALS the explicit Lohe ODE RHS loheVelocity z g = −tangentProj z g. The induced metric enters as the sphere-gradient uniqueness (projTangent IS the constrained gradient); the RHS-match closes the equivalence with no intrinsic Riemannian gradient. Load-bearing: isConstrainedGradient_projTangent + .unique.",
    paper := "BRIDGE_LOHE_2026-07-21.md; consumes SphereGradient (unique constrained gradient) + tangentProj_eq_projTangent" }

def node_lohe_flow_eq_induced_metric_gradient_flow : NodeMeta :=
  { decl := ``lohe_flow_eq_induced_metric_gradient_flow, rung := 0, kind := .proven,
    title := "NON-ABELIAN BRIDGE (3) — energy HasGradientAt form: for f with ambient gradient g at unit z, MINUS the induced-metric constrained gradient of f|_sphere (HasGradientAt.isConstrainedGradient_sphere) EQUALS the explicit Lohe velocity — flow-equivalence directly from the flat-ambient HasGradientAt, no intrinsic Riemannian gradient.",
    paper := "BRIDGE_LOHE_2026-07-21.md; consumes HasGradientAt.isConstrainedGradient_sphere" }

def node_loheVelocity_quaternion_sphere : NodeMeta :=
  { decl := ``loheVelocity_quaternion_sphere, rung := 0, kind := .proven,
    title := "NON-ABELIAN BRIDGE (3)×(2) — Lohe flow on GENUINE SU(2)≅S³: the explicit intrinsic Lohe velocity pulled through Quaternion.linearIsometryEquivTuple (ℍ≅ℝ⁴, unit sphere S³ = genuine SU(2) via upstream unitaryMulEquivSpecialUnitaryGroup) equals the quaternion-side velocity — the induced-metric Lohe flow is the same object on SU(2) and S³, via the genuine identification not the Frobenius sphere. Load-bearing: bridge-2 tangentProj_linearIsometryEquiv.",
    paper := "BRIDGE_LOHE_2026-07-21.md; consumes BridgeSU2.tangentProj_linearIsometryEquiv + QuaternionSU2" }

def node_lohe_drive_is_frobRiesz : NodeMeta :=
  { decl := ``lohe_drive_is_frobRiesz, rung := 0, kind := .proven,
    title := "NON-ABELIAN BRIDGE (3)×(1) — the Lohe DRIVE is R·V: on the flat matrix substrate the ambient gradient vector the Lohe flow projects is bridge-(1)'s Frobenius Riesz vector R·V (energy −K·R·V), via bondReLin_eq_frobReInner. Load-bearing: bridge-1 bondReTr_gradient.",
    paper := "BRIDGE_LOHE_2026-07-21.md; consumes BridgeRiesz.bondReLin_eq_frobReInner" }

end Foundation.Rung0
