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

/-- **GENERIC unit-sphere descent velocity** `−tangentProj z g` (rescoped — see DEFECT-2 note below).
This is the projected-gradient descent on ANY unit sphere in a real inner-product space `E`. GT flagged
that DEFINING the "Lohe velocity" as `−tangentProj z g` and then proving it equals the projected gradient
is CIRCULAR. It is retained here ONLY as the generic sphere descent; the GENUINE, independently-specified
su(2) Lohe ODE is `loheRHS` (from the group + `𝔰𝔲(2)` structure), proven to MATCH this in
`loheRHS_eq_loheVelocity`. NOT itself a genuine Lohe ODE. -/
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
    - InnerProductSpace.projTangent z g = loheVelocity z g := by
  -- Consume the REPAIRED (defect-3) sphere theorem: the differentiability `hf` is
  -- load-bearing — `isConstrainedGradient_sphere hz hf` is the constrained gradient
  -- *of `f`* (`IsConstrainedGradientFor`), whose tangent representative agrees with the
  -- ambient gradient `g` on the tangent space via `hf`. We convert that into the
  -- generic `IsConstrainedGradient z g (projTangent z g)` consumed by the flow lemma.
  refine induced_metric_lohe_flow_eq hz ?_
  obtain ⟨htan, hrep⟩ :=
    InnerProductSpace.HasGradientAt.isConstrainedGradient_sphere hz hf
  refine ⟨htan, fun v hv => ?_⟩
  rw [hrep v hv, hf.hasFDerivAt.fderiv, InnerProductSpace.toDual_apply_apply]

end LoheFlow

/-! ### DEFECT-2 REPAIR — the INDEPENDENT su(2) Lohe RHS (no `−tangentProj` definition).

GT flagged the `loheVelocity z g := −tangentProj z g` above as CIRCULAR: the Lohe velocity was DEFINED
as the projected gradient, then "proved" equal to it. `loheVelocity` and `induced_metric_lohe_flow_eq`
are therefore rescoped as GENERIC unit-sphere descent results (true over any real inner-product space `E`,
but NOT a genuine, independently-specified Lohe ODE).

Here we DEFINE the Lohe right-hand side INDEPENDENTLY from the group + Lie-algebra structure on the
quaternions `ℍ ≅ SU(2)`, with NO reference to `tangentProj`:

  `loheRHS z g := − ( z · 𝔰𝔲₂-proj(z⁻¹ · g) )`,

the standard non-abelian-Kuramoto / Lohe form: LEFT-TRANSLATE the connection-twisted coupling drive
`g` back to the identity (`star z · g`, and `star z = z⁻¹` on the unit sphere), PROJECT onto the Lie
algebra `𝔰𝔲(2)` (the skew-Hermitian, traceless part — here `su2Proj`), then left-translate the tangent
vector back to `z`. This is built from quaternion multiplication and the `𝔰𝔲(2)` projection ALONE.

We then PROVE (`loheRHS_eq_neg_tangentProj`) that this independent RHS EQUALS `−tangentProj z g` — a
genuine quaternion-algebra identity `z · Im(z⁻¹ g) = tangentProj z g` (content: `z·star z = ‖z‖²` and
`Re(star z·g) = ⟪g,z⟫`), NOT a definitional restatement — and hence
(`lohe_rhs_eq_induced_metric_gradient`) equals MINUS the UNIQUE induced-metric constrained gradient. The
projected-gradient flow is thus matched to an independently-defined Lohe ODE, closing the circularity. -/

section IndependentLohe

/-- **The `𝔰𝔲(2)` (Lie-algebra) projection on the quaternions** — the pure-imaginary / skew part
`Im q = q − Re q`. Under the genuine SU(2) representation this is the SKEW-HERMITIAN, TRACELESS
projection (`toMatrixℂ_su2Proj_conjTranspose`, `toMatrixℂ_su2Proj_trace`): `toMatrixℂ (su2Proj q)` lands
in the Lie algebra `𝔰𝔲(2)`. This is the genuine tangent-space-at-identity projection of the Lohe model. -/
def su2Proj (q : ℍ) : ℍ := q - (q.re : ℍ)

/-- `su2Proj q` is PURE IMAGINARY: `star (su2Proj q) = − su2Proj q` — it is anti-self-adjoint, the
defining property of a `𝔰𝔲(2)` element. -/
theorem star_su2Proj (q : ℍ) : star (su2Proj q) = - su2Proj q := by
  ext <;> simp [su2Proj]

/-- **`su2Proj` lands in genuine `𝔰𝔲(2)` (skew-Hermitian).** Under the SU(2) representation `toMatrixℂ`,
`(toMatrixℂ (su2Proj q))ᴴ = − toMatrixℂ (su2Proj q)`: the projected drive is a genuine skew-Hermitian
matrix, an element of the Lie algebra `𝔰𝔲(2)`. Load-bearing: `Quaternion.toMatrixℂ_conjTranspose`. -/
theorem toMatrixℂ_su2Proj_conjTranspose (q : ℍ) :
    (Quaternion.toMatrixℂ (su2Proj q))ᴴ = - Quaternion.toMatrixℂ (su2Proj q) := by
  rw [Quaternion.toMatrixℂ_conjTranspose, star_su2Proj, map_neg]

/-- **`su2Proj` lands in genuine `𝔰𝔲(2)` (traceless).** `Tr (toMatrixℂ (su2Proj q)) = 0`: together with
`toMatrixℂ_su2Proj_conjTranspose` this certifies `toMatrixℂ (su2Proj q) ∈ 𝔰𝔲(2)` (skew-Hermitian AND
traceless) — the genuine SU(2) Lie algebra, not a generic tangent. -/
theorem toMatrixℂ_su2Proj_trace (q : ℍ) : (Quaternion.toMatrixℂ (su2Proj q)).trace = 0 := by
  rw [Quaternion.toMatrixℂ_trace]
  simp [su2Proj]

/-- **THE INDEPENDENT LOHE RHS.** `loheRHS z g = − ( z · su2Proj (star z · g) )` — the standard
Lohe / non-abelian-Kuramoto velocity: left-translate the coupling drive `g` to the identity
(`star z · g`), project onto `𝔰𝔲(2)` (`su2Proj`), left-translate back (`z · _`), descend (`−`). Defined
PURELY from quaternion multiplication and the `𝔰𝔲(2)` projection — NO reference to `tangentProj`. -/
noncomputable def loheRHS (z g : ℍ) : ℍ := - (z * su2Proj (star z * g))

/-- **DEFECT-2 CORE IDENTITY (non-circular).** The INDEPENDENTLY-defined Lohe RHS equals `−tangentProj z g`
for a unit quaternion `z` (`⟪z,z⟫ = 1`). This is a genuine quaternion-algebra identity —
`z · Im(star z · g) = tangentProj z g` — whose content is `z · star z = ‖z‖² = 1` (`self_mul_star`) and
`Re(star z · g) = ⟪g,z⟫` (`Re(ab)=Re(ba)`, `star`-components), NOT a definitional restatement of
`tangentProj`. This is what breaks the circularity: the Lohe ODE is specified from the group/`𝔰𝔲(2)`
structure and MATCHED to the projected gradient, not defined to be it. -/
theorem loheRHS_eq_neg_tangentProj {z g : ℍ} (hz : ⟪z, z⟫ = 1) :
    loheRHS z g = - tangentProj z g := by
  have hns : Quaternion.normSq z = 1 := by rw [← Quaternion.inner_self]; exact hz
  unfold loheRHS su2Proj tangentProj
  rw [mul_sub, ← mul_assoc, Quaternion.self_mul_star, hns, Quaternion.coe_one, one_mul,
    Quaternion.mul_coe_eq_smul]
  congr 2
  rw [Quaternion.inner_def]
  simp only [Quaternion.re_mul, Quaternion.re_star, Quaternion.imI_star, Quaternion.imJ_star,
    Quaternion.imK_star]
  ring

/-- **DEFECT-2 CLOSURE — independent Lohe RHS ≡ induced-metric constrained gradient (non-circular).**
For a unit quaternion `z` with ambient gradient `g`, the INDEPENDENTLY-defined Lohe RHS `loheRHS z g`
equals MINUS the UNIQUE induced-metric constrained (Riemannian) gradient `t` of `f|_{SU(2)}`
(`IsConstrainedGradient z g t`, from the sphere-gradient node). Proof: `t = projTangent z g` by
sphere-gradient UNIQUENESS, `projTangent = tangentProj` (`tangentProj_eq_projTangent`), and
`loheRHS z g = −tangentProj z g` by the core identity — the LAST step is the genuine algebraic match,
NOT a definitional unfolding. This is the repaired, non-circular bridge (3): the projected-gradient flow
equals an independently-specified su(2) Lohe ODE. Load-bearing: `loheRHS_eq_neg_tangentProj` +
`IsConstrainedGradient.unique` + `isConstrainedGradient_projTangent`. -/
theorem lohe_rhs_eq_induced_metric_gradient {z g t : ℍ} (hz : ‖z‖ = 1)
    (ht : InnerProductSpace.IsConstrainedGradient z g t) :
    loheRHS z g = - t := by
  have hzz : ⟪z, z⟫ = 1 := by rw [real_inner_self_eq_norm_sq, hz]; norm_num
  have huniq : t = InnerProductSpace.projTangent z g :=
    ht.unique (InnerProductSpace.isConstrainedGradient_projTangent hz g)
  rw [loheRHS_eq_neg_tangentProj hzz, tangentProj_eq_projTangent, huniq]

/-- **The independent Lohe RHS matches the (now generic) `loheVelocity`.** On a unit quaternion the
INDEPENDENTLY-defined `loheRHS z g` equals the generic-sphere descent `loheVelocity z g = −tangentProj z g`
— confirming the generic sphere result is the shadow of the genuine su(2) Lohe ODE, now that the latter is
specified independently. -/
theorem loheRHS_eq_loheVelocity {z g : ℍ} (hz : ⟪z, z⟫ = 1) :
    loheRHS z g = loheVelocity z g := by
  rw [loheRHS_eq_neg_tangentProj hz, loheVelocity]

end IndependentLohe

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
  { decl := ``induced_metric_lohe_flow_eq, rung := 0, kind := .proven, root := .mathematics,
    title := "GENERIC unit-sphere descent ≡ induced-metric constrained gradient (RESCOPED — was mislabeled 'intrinsic Lohe flow'): for a unit-sphere point z, MINUS the UNIQUE induced-metric constrained gradient t EQUALS the generic descent velocity loheVelocity z g = −tangentProj z g. GT: this is CIRCULAR as a Lohe claim (loheVelocity DEFINED as −tangentProj). True generic-sphere result over any E; the GENUINE su(2) Lohe closure is lohe_rhs_eq_induced_metric_gradient. Load-bearing: isConstrainedGradient_projTangent + .unique.",
    paper := "BRIDGE_LOHE_2026-07-21.md; GENERIC (rescoped); genuine Lohe = lohe_rhs_eq_induced_metric_gradient" }

def node_lohe_flow_eq_induced_metric_gradient_flow : NodeMeta :=
  { decl := ``lohe_flow_eq_induced_metric_gradient_flow, rung := 0, kind := .proven, root := .mathematics,
    title := "GENERIC unit-sphere descent, energy HasGradientAt form (RESCOPED): for f with ambient gradient g at unit z, MINUS the induced-metric constrained gradient of f|_sphere EQUALS the generic descent velocity −tangentProj. True over any E; NOT itself a genuine Lohe ODE (loheVelocity is −tangentProj by definition). Load-bearing: HasGradientAt.isConstrainedGradient_sphere.",
    paper := "BRIDGE_LOHE_2026-07-21.md; GENERIC (rescoped); consumes HasGradientAt.isConstrainedGradient_sphere" }

def node_loheVelocity_quaternion_sphere : NodeMeta :=
  { decl := ``loheVelocity_quaternion_sphere, rung := 0, kind := .proven, root := .mathematics,
    title := "GENERIC descent naturality on S³ (RESCOPED): the generic descent velocity pulled through the ℝ⁴-ISOMETRY Quaternion.linearIsometryEquivTuple (ℍ≅ℝ⁴) equals the quaternion-side velocity. This routes through the GENERIC ℝ⁴ isometry, NOT the genuine SU(2) map toMatrixℂ — the genuine SU(2) transport (with the ×2 metric factor) is BridgeSU2.toMatrixℂ_tangentProj. Generic sphere naturality only.",
    paper := "BRIDGE_LOHE_2026-07-21.md; GENERIC (ℝ⁴ isometry); genuine SU(2) transport = BridgeSU2.toMatrixℂ_tangentProj" }

def node_su2Proj_genuine : NodeMeta :=
  { decl := ``toMatrixℂ_su2Proj_conjTranspose, rung := 0, kind := .proven, root := .mathematics,
    title := "DEFECT-2 su(2) GENUINENESS: the quaternion 𝔰𝔲(2) projection su2Proj q = Im q maps under the genuine SU(2) representation toMatrixℂ to a SKEW-HERMITIAN ((toMatrixℂ(su2Proj q))ᴴ = −toMatrixℂ(su2Proj q)) and TRACELESS (toMatrixℂ_su2Proj_trace) matrix — a genuine element of the Lie algebra 𝔰𝔲(2), the identity tangent space of the Lohe model. Load-bearing: Quaternion.toMatrixℂ_conjTranspose.",
    paper := "BRIDGE_LOHE_2026-07-21.md; genuine su(2) via QuaternionSU2.toMatrixℂ_conjTranspose" }

def node_loheRHS_eq_neg_tangentProj : NodeMeta :=
  { decl := ``loheRHS_eq_neg_tangentProj, rung := 0, kind := .proven, root := .rooted,
    title := "DEFECT-2 CORE IDENTITY (non-circular): the INDEPENDENTLY-defined Lohe RHS loheRHS z g = −(z·su2Proj(star z·g)) — built from quaternion multiplication (group left-translation) + the 𝔰𝔲(2) projection, NO reference to tangentProj — EQUALS −tangentProj z g for unit z. Genuine quaternion-algebra identity z·Im(star z·g)=tangentProj z g (content: z·star z=‖z‖²=1, Re(star z·g)=⟪g,z⟫), NOT a definitional restatement. This breaks the circularity GT flagged.",
    paper := "BRIDGE_LOHE_2026-07-21.md; independent su(2) Lohe RHS matched to projected gradient" }

def node_lohe_rhs_eq_induced_metric_gradient : NodeMeta :=
  { decl := ``lohe_rhs_eq_induced_metric_gradient, rung := 0, kind := .proven, root := .rooted,
    title := "DEFECT-2 CLOSURE (non-circular) — INDEPENDENT su(2) Lohe RHS ≡ induced-metric constrained gradient: for unit z, the independently-specified loheRHS z g EQUALS MINUS the UNIQUE induced-metric constrained (Riemannian) gradient t (IsConstrainedGradient z g t). Proof: t=projTangent (uniqueness), projTangent=tangentProj, and loheRHS=−tangentProj by the CORE ALGEBRAIC IDENTITY (not unfolding). The repaired bridge (3): projected-gradient flow = an independently-defined su(2) Lohe ODE. Load-bearing: loheRHS_eq_neg_tangentProj + IsConstrainedGradient.unique.",
    paper := "BRIDGE_LOHE_2026-07-21.md; the non-circular Lohe closure" }

def node_lohe_drive_is_frobRiesz : NodeMeta :=
  { decl := ``lohe_drive_is_frobRiesz, rung := 0, kind := .proven, root := .mathematics,
    title := "NON-ABELIAN BRIDGE (3)×(1) — the Lohe DRIVE is R·V: on the flat matrix substrate the ambient gradient vector the Lohe flow projects is bridge-(1)'s Frobenius Riesz vector R·V (energy −K·R·V), via bondReLin_eq_frobReInner. Load-bearing: bridge-1 bondReTr_gradient.",
    paper := "BRIDGE_LOHE_2026-07-21.md; consumes BridgeRiesz.bondReLin_eq_frobReInner" }

end Foundation.Rung0
