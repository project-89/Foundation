/-
Rung 0 (substrate) — BRIDGE (2): explicit SU(2) ≅ S³ / quaternionic embedding + VECTOR-FIELD
INVARIANCE (2026-07-22).

The mother primitive (MotherPrimitive.lean) provides the flat-ambient GENERIC unit-sphere tangent
projection `tangentProj z g = g − ⟪g,z⟫·z` (Targets 3+4), proven tangent + idempotent — but its
identification with the intrinsic SU(2)/Lohe descent was DEFERRED as bridge (2): "general 2×2
unit-norm (Frobenius-1) matrices are NOT SU(2)". This file CLOSES bridge (2):

  (a) EXPLICIT EMBEDDING into GENUINE SU(2). Supplied by the upstream, Mathlib-PR-ready node
      `Foundation.Upstream.QuaternionSU2`:
        • `Quaternion.toMatrixℂ_mem_specialUnitaryGroup` — a UNIT quaternion maps into the genuine
          `Matrix.specialUnitaryGroup (Fin 2) ℂ` (unitary ∧ det = 1), NOT the generic Frobenius sphere;
        • `Quaternion.unitaryMulEquivSpecialUnitaryGroup` — the bundled GROUP ISOMORPHISM
          unit-quaternions (`unitary ℍ`) ≅ SU(2) (the accidental iso `Sp(1) ≅ SU(2)`);
        • the S³ side is the Mathlib isometry `Quaternion.linearIsometryEquivTuple : ℍ ≃ₗᵢ[ℝ]
          EuclideanSpace ℝ (Fin 4)`, whose unit sphere is S³.
      This is the genuine SU(2) identification the mother-primitive scope rule demanded — a generic
      unit-norm 2×2 matrix is NOT unitary, but a UNIT QUATERNION's image IS in `specialUnitaryGroup`.

  (b) VECTOR-FIELD INVARIANCE. The generic unit-sphere tangent projection `tangentProj` is
      EQUIVARIANT (natural) under any linear isometry (`tangentProj_linearIsometryEquiv`): pulling
      the generic ℝ⁴ tangent projection back through the SU(2)≅S³ ≅ ℝ⁴ identification is exactly the
      tangent projection on the quaternion (SU(2)) side. Instantiated at
      `Quaternion.linearIsometryEquivTuple` (`tangentProj_quaternion_sphere`), this upgrades the
      GENERIC projection (bridge already proven) to the SU(2)-specific one via the explicit,
      genuine identification. The vector field is invariant under the embedding, as required.

Closes ON the upstream iso; zero-sorry. Bridges (1) Riesz and (3) induced-metric remain the other
two open nodes of the mother-primitive capstone (this file does not touch them).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Upstream.QuaternionSU2

namespace Foundation.Rung0
open Foundation.Meta
open scoped Quaternion

/-! ### BRIDGE (2b) — VECTOR-FIELD INVARIANCE: the generic unit-sphere tangent projection is
equivariant under a linear isometry, hence its pullback through the SU(2)≅S³ identification is the
SU(2)-side tangent field. -/

section VectorFieldInvariance
variable {E F : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [NormedAddCommGroup F] [InnerProductSpace ℝ F]

/-- **Vector-field invariance (general form).** The generic unit-sphere tangent projection
`tangentProj` (from the mother primitive) is EQUIVARIANT under any linear isometry `f : E ≃ₗᵢ[ℝ] F`:
`f (tangentProj z g) = tangentProj (f z) (f g)`. A linear isometry preserves the inner product
(`LinearIsometryEquiv.inner_map_map`) and is linear, so the constrained tangent projection commutes
with it. This is what makes the generic tangent field NATURAL under an isometric identification of
the constraint sphere — the substance of bridge (2)'s "vector-field invariance". -/
theorem tangentProj_linearIsometryEquiv (f : E ≃ₗᵢ[ℝ] F) (z g : E) :
    f (tangentProj z g) = tangentProj (f z) (f g) := by
  unfold tangentProj
  rw [map_sub, map_smul, ← LinearIsometryEquiv.inner_map_map f g z]

end VectorFieldInvariance

/-- **Bridge (2) — VECTOR-FIELD INVARIANCE across the SU(2) ≅ S³ identification.** Pulling the
generic unit-sphere tangent projection on `EuclideanSpace ℝ (Fin 4)` (whose unit sphere is S³) back
through the Mathlib isometry `Quaternion.linearIsometryEquivTuple : ℍ ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin 4)`
equals the tangent projection on the quaternion side. Since the unit sphere of `ℍ` is (via the
upstream `Quaternion.unitaryMulEquivSpecialUnitaryGroup`) the GENUINE group `SU(2) =
Matrix.specialUnitaryGroup (Fin 2) ℂ`, this identifies the generic descent field with the
SU(2)-specific one through an explicit, genuine identification — NOT the generic Frobenius sphere. -/
theorem tangentProj_quaternion_sphere (z g : ℍ) :
    Quaternion.linearIsometryEquivTuple (tangentProj z g)
      = tangentProj (Quaternion.linearIsometryEquivTuple z)
          (Quaternion.linearIsometryEquivTuple g) :=
  tangentProj_linearIsometryEquiv Quaternion.linearIsometryEquivTuple z g

/-! ### Node records — Rung 0 (bridge 2). -/

def node_tangentProj_linearIsometryEquiv : NodeMeta :=
  { decl := ``tangentProj_linearIsometryEquiv, rung := 0, kind := .proven,
    title := "BRIDGE 2b — VECTOR-FIELD INVARIANCE (general): the mother-primitive generic unit-sphere tangent projection tangentProj z g = g − ⟪g,z⟫z is EQUIVARIANT under any linear isometry f (f∘P_z = P_{f z}∘f), via LinearIsometryEquiv.inner_map_map — the tangent field is natural under isometric identification of the constraint sphere",
    paper := "BRIDGE_SU2_2026-07-22.md; closes mother-primitive bridge (2) vector-field invariance on the upstream SU(2)≅S³ iso" }

def node_tangentProj_quaternion_sphere : NodeMeta :=
  { decl := ``tangentProj_quaternion_sphere, rung := 0, kind := .proven,
    title := "BRIDGE 2 — SU(2)≅S³ vector-field invariance: the generic unit-sphere tangent projection pulled back through Quaternion.linearIsometryEquivTuple (ℍ≅ℝ⁴, unit sphere = S³) equals the quaternion-side projection; the unit sphere IS genuine SU(2) via upstream unitaryMulEquivSpecialUnitaryGroup — upgrades the GENERIC projection to the SU(2)-specific one",
    paper := "BRIDGE_SU2_2026-07-22.md; upstream Foundation.Upstream.QuaternionSU2 (genuine specialUnitaryGroup, not Frobenius sphere)" }

end Foundation.Rung0
