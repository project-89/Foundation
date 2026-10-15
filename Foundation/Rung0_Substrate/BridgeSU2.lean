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
import Foundation.Rung0_Substrate.BridgeRiesz
import Foundation.Upstream.QuaternionSU2

namespace Foundation.Rung0
open Foundation.Meta
open scoped Quaternion RealInnerProductSpace Matrix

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

/-! ### BRIDGE (2) — GENUINE SU(2) TRANSPORT through `toMatrixℂ`, with the ×2 Frobenius factor explicit.

The `linearIsometryEquivTuple` route above (`tangentProj_quaternion_sphere`) transports through `ℍ ≅ ℝ⁴`
— a GENERIC S³ isometry, NOT the genuine group map into `Matrix.specialUnitaryGroup`. The theorems below
route through the ACTUAL quaternion→SU(2) representation `Quaternion.toMatrixℂ` (whose image on unit
quaternions is genuine SU(2)). `toMatrixℂ` is NOT an isometry: it CONFORMALLY doubles the metric
(`frobReInner (toMatrixℂ p) (toMatrixℂ q) = 2·⟪p,q⟫`), so a UNIT quaternion lands on the radius-`√2`
Frobenius sphere (`‖U‖_F² = Tr(UᴴU) = 2`, the genuine SU(2) constraint radius). The transport therefore
uses the HOMOGENEOUS (radius-agnostic) tangent projection `g − (⟪g,z⟫/⟪z,z⟫)·z`, under which the ×2 factor
cancels exactly — it is carried, not swept. -/

/-- **METRIC-DOUBLING LEMMA (GT-requested).** The genuine SU(2) representation `Quaternion.toMatrixℂ`
scales the real Frobenius inner product by exactly `2`: `⟪toMatrixℂ p, toMatrixℂ q⟫_F = 2·⟪p,q⟫`. The
factor `2` is the trace of the `2×2` identity (`Tr I₂ = 2`) — the `2×2` complex embedding of the
quaternions. Proof: `(toMatrixℂ p)ᴴ = toMatrixℂ (star p)` (the `*`-hom fact), `toMatrixℂ` is
multiplicative, and `Tr (toMatrixℂ w) = 2·Re w`; the two real parts match by `Re(star p·q) = Re(p·star q)`.
This is the load-bearing normalization for the genuine (non-isometric) SU(2) transport. -/
theorem frobReInner_toMatrixℂ (p q : ℍ) :
    frobReInner (Quaternion.toMatrixℂ p) (Quaternion.toMatrixℂ q) = 2 * ⟪p, q⟫ := by
  unfold frobReInner
  rw [Quaternion.toMatrixℂ_conjTranspose, ← map_mul Quaternion.toMatrixℂ, Quaternion.toMatrixℂ_trace,
    Complex.ofReal_re, Quaternion.inner_def]
  simp only [Quaternion.re_mul, Quaternion.re_star, Quaternion.imI_star, Quaternion.imJ_star,
    Quaternion.imK_star]
  ring

/-- **The genuine SU(2) constraint radius.** A UNIT quaternion (`⟪z,z⟫ = 1`, mapping into
`Matrix.specialUnitaryGroup (Fin 2) ℂ`) lands on the radius-`√2` Frobenius sphere:
`⟪toMatrixℂ z, toMatrixℂ z⟫_F = 2`. This is `Tr(UᴴU) = 2` for `U ∈ SU(2)` — the ×2 made explicit. -/
theorem frobReInner_toMatrixℂ_self_of_unit {z : ℍ} (hz : ⟪z, z⟫ = 1) :
    frobReInner (Quaternion.toMatrixℂ z) (Quaternion.toMatrixℂ z) = 2 := by
  rw [frobReInner_toMatrixℂ, hz, mul_one]

/-- **The homogeneous (radius-agnostic) Frobenius tangent projection** on the matrix substrate:
`g − (⟪g,z⟫_F/⟪z,z⟫_F)·z`, the orthogonal projection onto the tangent of the Frobenius sphere through
`z` (of ANY radius). Radius-agnostic precisely so it survives the ×2 conformal factor of `toMatrixℂ`. -/
noncomputable def frobTangentProj {d : ℕ} (z g : Matrix (Fin d) (Fin d) ℂ) :
    Matrix (Fin d) (Fin d) ℂ :=
  g - (frobReInner g z / frobReInner z z) • z

/-- **BRIDGE (2) — GENUINE SU(2) VECTOR-FIELD INVARIANCE (through `toMatrixℂ`, ×2 handled).** For a UNIT
quaternion `z` (so `toMatrixℂ z ∈ SU(2)`), the mother-primitive unit-sphere tangent projection
`tangentProj z g = g − ⟪g,z⟫·z`, pushed through the GENUINE representation `toMatrixℂ`, equals the
homogeneous Frobenius tangent projection at the SU(2) matrix `toMatrixℂ z`:
`toMatrixℂ (tangentProj z g) = frobTangentProj (toMatrixℂ z) (toMatrixℂ g)`. This is the SU(2)-specific
invariance the mother-primitive scope demanded — NOT the generic ℝ⁴ isometry: `toMatrixℂ` lands in
`Matrix.specialUnitaryGroup (Fin 2) ℂ` and DOUBLES the metric, and the theorem carries that ×2 explicitly
(`2·⟪g,z⟫ / 2·⟪z,z⟫`) where it cancels. Load-bearing: the metric-doubling lemma `frobReInner_toMatrixℂ`. -/
theorem toMatrixℂ_tangentProj {z g : ℍ} (hz : ⟪z, z⟫ = 1) :
    Quaternion.toMatrixℂ (tangentProj z g)
      = frobTangentProj (Quaternion.toMatrixℂ z) (Quaternion.toMatrixℂ g) := by
  unfold tangentProj frobTangentProj
  rw [map_sub, map_smul, frobReInner_toMatrixℂ, frobReInner_toMatrixℂ, hz]
  congr 2
  rw [mul_one]
  ring

/-! ### Node records — Rung 0 (bridge 2). -/

def node_tangentProj_linearIsometryEquiv : NodeMeta :=
  { decl := ``tangentProj_linearIsometryEquiv, rung := 0, kind := .proven, root := .mathematics,
    title := "BRIDGE 2b — VECTOR-FIELD INVARIANCE (general): the mother-primitive generic unit-sphere tangent projection tangentProj z g = g − ⟪g,z⟫z is EQUIVARIANT under any linear isometry f (f∘P_z = P_{f z}∘f), via LinearIsometryEquiv.inner_map_map — the tangent field is natural under isometric identification of the constraint sphere",
    paper := "BRIDGE_SU2_2026-07-22.md; closes mother-primitive bridge (2) vector-field invariance on the upstream SU(2)≅S³ iso" }

def node_tangentProj_quaternion_sphere : NodeMeta :=
  { decl := ``tangentProj_quaternion_sphere, rung := 0, kind := .proven, root := .mathematics,
    title := "GENERIC S³ vector-field invariance (RESCOPED): the generic unit-sphere tangent projection pulled back through the ℝ⁴-ISOMETRY Quaternion.linearIsometryEquivTuple (ℍ≅ℝ⁴, unit sphere S³) equals the quaternion-side projection. GT: this routes through ℝ⁴, NOT the genuine SU(2) map. Generic S³ result; the GENUINE SU(2) transport (through toMatrixℂ, ×2 metric handled) is toMatrixℂ_tangentProj.",
    paper := "BRIDGE_SU2_2026-07-22.md; GENERIC (ℝ⁴ isometry); genuine SU(2) route = toMatrixℂ_tangentProj" }

def node_frobReInner_toMatrixℂ : NodeMeta :=
  { decl := ``frobReInner_toMatrixℂ, rung := 0, kind := .proven, root := .mathematics,
    title := "BRIDGE 2 — METRIC-DOUBLING LEMMA (GT-requested): the GENUINE SU(2) representation Quaternion.toMatrixℂ scales the real Frobenius inner product by exactly 2: ⟪toMatrixℂ p, toMatrixℂ q⟫_F = 2·⟪p,q⟫. The ×2 is Tr I₂ from the 2×2 embedding. Proof: toMatrixℂ *-hom ((toMatrixℂ p)ᴴ=toMatrixℂ(star p)) + multiplicative + Tr(toMatrixℂ w)=2 Re w. Load-bearing normalization for the non-isometric SU(2) transport.",
    paper := "BRIDGE_SU2_2026-07-22.md; the ×2 Frobenius factor; QuaternionSU2.toMatrixℂ_conjTranspose/_trace" }

def node_toMatrixℂ_tangentProj : NodeMeta :=
  { decl := ``toMatrixℂ_tangentProj, rung := 0, kind := .proven, root := .mathematics,
    title := "BRIDGE 2 — GENUINE SU(2) VECTOR-FIELD INVARIANCE (defect-1 repair): for unit z (toMatrixℂ z ∈ SU(2)), the mother-primitive projection pushed through the GENUINE representation toMatrixℂ equals the HOMOGENEOUS Frobenius tangent projection at the SU(2) matrix: toMatrixℂ(tangentProj z g)=frobTangentProj(toMatrixℂ z)(toMatrixℂ g). Routes through Matrix.specialUnitaryGroup, NOT ℝ⁴; the ×2 conformal factor (2⟪g,z⟫/2⟪z,z⟫) is carried explicitly and cancels. Load-bearing: frobReInner_toMatrixℂ.",
    paper := "BRIDGE_SU2_2026-07-22.md; genuine toMatrixℂ transport with ×2 handled" }

end Foundation.Rung0
