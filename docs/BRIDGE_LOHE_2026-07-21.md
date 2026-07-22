# NON-ABELIAN BRIDGE (3) — INDUCED-METRIC EQUIVALENCE TO THE INTRINSIC LOHE FLOW (2026-07-22)

**File:** `Foundation/Rung0_Substrate/BridgeLohe.lean` · **Branch:** `lean/bridge3-lohe-2026-07-21`
(off junction `a517e744`; superseded custody note — on the true-merged branch
`lean/nonabelian-repaired-2026-07-22` every consumed file is a GENUINE merge ancestor, not a
byte-copy). **Build:** `lake build` GREEN, warm-cache reused (only the 3 consumed files +
BridgeLohe compiled; no from-scratch Mathlib rebuild). **Closes the third and final
bridge of the mother-primitive capstone.** (The BKT bridge is SEPARATE and out of scope.)

## What this node closes

The mother primitive (`MotherPrimitive.lean`) roots the abelian sector EXACTLY and supplies the
flat-ambient GENERIC unit-sphere descent operator, deferring THREE bridges to the intrinsic Lohe/SU(2)
flow. Bridge (1) (`BridgeRiesz.lean`) gave the ambient gradient VECTOR `R·V`; bridge (2)
(`BridgeSU2.lean`) gave the genuine unit-quaternion ≅ SU(2) ≅ S³ identification + vector-field
invariance. This node closes **bridge (3)**: the projected ambient gradient flow (bridge-1 gradient,
projected by `tangentProj`, identified with SU(2) via bridge 2) **EQUALS the intrinsic Lohe flow under
the induced (submanifold) metric.**

## The framing that makes it provable (Mathlib intrinsic-gradient gap sidestepped)

Mathlib has **no** intrinsic Riemannian-submanifold `gradient`, and the sphere-gradient node proved
`gradientWithin` on `Metric.sphere` is **non-unique** — so "the intrinsic Lohe flow" cannot be an
intrinsic Mathlib gradient. Instead:

1. **The explicit Lohe ODE.** The Lohe (matrix/non-abelian Kuramoto) model's defining ODE is gradient
   DESCENT of `H_G` constrained to the group/sphere: velocity = tangent projection of the coupling
   drive `−∇_amb H_G`. Installed as
   ```
   loheVelocity z g := − tangentProj z g          -- dz/dt = −tangentProj_z(∇_amb H_G)
   ```
   with `g` the ambient gradient vector (bridge 1's `R·V`, energy prefactor `−K`). No manifold
   gradient — only the flat-ambient inner product and the algebraic projection.

2. **The induced metric = the sphere-gradient UNIQUENESS.** The upstream
   `InnerProductSpace.IsConstrainedGradient z g t` characterizes the induced-metric (Riemannian)
   constrained gradient as the UNIQUE tangent Riesz vector of the restricted differential
   (`IsConstrainedGradient.unique`), and `isConstrainedGradient_projTangent` proves `projTangent z g`
   IS it. The metric on `SU(2) ≅ S³` induced from the ambient Frobenius/round metric is exactly the one
   under which `projTangent` is the gradient — this uniqueness IS the induced-metric identification.

3. **The flow-equivalence, closed by uniqueness.** The mother `tangentProj` and the upstream
   `projTangent` are the SAME map (`tangentProj_eq_projTangent`, via `real_inner_comm`). So the explicit
   Lohe velocity `−tangentProj z g` equals `−(the unique induced-metric constrained gradient t)`. Because
   `IsConstrainedGradient` is UNIQUE, matching the tangent projection to the Lohe RHS **closes** the
   equivalence — no intrinsic Riemannian gradient definition needed.

## Theorems (all zero-sorry, blessed-three axioms)

| Theorem | Statement | Consumes |
|---|---|---|
| `tangentProj_eq_projTangent` | mother `tangentProj z g` = upstream `InnerProductSpace.projTangent z g` (`real_inner_comm`) | the seam |
| `induced_metric_lohe_flow_eq` | **HEADLINE.** `‖z‖=1`, `IsConstrainedGradient z g t` ⟹ `−t = loheVelocity z g` | sphere-gradient `.unique` + `isConstrainedGradient_projTangent` |
| `lohe_flow_eq_induced_metric_gradient_flow` | energy form: `‖z‖=1`, `HasGradientAt f g z` ⟹ `−projTangent z g = loheVelocity z g` | `HasGradientAt.isConstrainedGradient_sphere` |
| `loheVelocity_linearIsometryEquiv` | `φ (loheVelocity z g) = loheVelocity (φ z) (φ g)` for `φ : E ≃ₗᵢ[ℝ] F` | bridge-2 `tangentProj_linearIsometryEquiv` |
| `loheVelocity_quaternion_sphere` | Lohe velocity natural across `ℍ ≅ ℝ⁴` (unit sphere S³ = genuine SU(2)) | bridge 2 + `Quaternion.linearIsometryEquivTuple` |
| `lohe_drive_is_frobRiesz` | on `Matrix`, the drive `g = R·V` (`bondReLin R V U = ⟪R·V,U⟫_F`) | bridge-1 `bondReLin_eq_frobReInner` |

**The exact flow-equivalence statement (headline):**
> For a unit-sphere point `z` (`‖z‖ = 1`) with ambient gradient vector `g`, MINUS the UNIQUE
> induced-metric constrained (Riemannian) gradient `t` of `f|_sphere`
> (`InnerProductSpace.IsConstrainedGradient z g t`) EQUALS the explicit Lohe ODE right-hand side
> `loheVelocity z g = −tangentProj z g`.

## What it consumed (both closed pieces + bridge 1)

- **Sphere-gradient** (upstream `Foundation.Upstream.SphereGradient`; genuine merge ancestor on the true-merged branch):
  `IsConstrainedGradient`, `isConstrainedGradient_projTangent`, `IsConstrainedGradient.unique`,
  `HasGradientAt.isConstrainedGradient_sphere` — the induced-metric constrained gradient + UNIQUENESS.
- **SU(2) ≅ S³ iso** (`Foundation.Upstream.QuaternionSU2` + `Foundation.Rung0_Substrate.BridgeSU2`;
  genuine merge ancestors on the true-merged branch): `tangentProj_linearIsometryEquiv` (equivariance), `Quaternion.linearIsometryEquivTuple`
  (genuine `ℍ ≅ ℝ⁴`, unit sphere S³ = genuine `specialUnitaryGroup` via
  `unitaryMulEquivSpecialUnitaryGroup`).
- **Bridge 1** (`Foundation.Rung0_Substrate.BridgeRiesz`; genuine merge ancestor on the true-merged branch): `bondReLin_eq_frobReInner`,
  `bondReTr_gradient` — the ambient gradient VECTOR `R·V`.

## CLOSED / DEFERRED (honest, no sorry)

**CLOSED** over any real inner-product space `E` (hence the flat ambient `ℂ^{d×d} ≅ ℝ^{2d²}` and
`ℍ ≅ ℝ⁴`): the induced-metric ≡ explicit-Lohe flow-equivalence, its `HasGradientAt` energy form, and
the SU(2)≅S³ naturality. **The intrinsic Lohe flow on genuine SU(2) IS established** (the `E = ℍ` route
carries the required `InnerProductSpace` instance).

**DEFERRED** (precise remaining proposition): literally instantiating the flow-equivalence at
`E = Matrix (Fin 2) ℂ` with the bridge-(1) gradient vector `g = −K·R·V` needs an
`InnerProductSpace ℝ (Matrix (Fin d) (Fin d) ℂ)` instance whose norm is the Frobenius one — the SAME
obstruction bridge (1) flagged: Mathlib's default `Matrix` norm is the entrywise sup-norm (not an
inner-product norm), and the Frobenius structures are non-instance `def`s stopping at `NormedSpace`,
never reaching `InnerProductSpace`. **The RHS-match closes; the metric-induced identification on the
CONCRETE `Matrix`-coordinate substrate needs exactly that one missing instance
(`InnerProductSpace ℝ (Matrix (Fin d) (Fin d) ℂ)` with the Frobenius norm).** This is a redundant
coordinate restatement — the SU(2)≅S³ route already closes the intrinsic Lohe flow on genuine SU(2).

## Axiom table (`#print axioms`)

| Theorem | Axioms |
|---|---|
| `induced_metric_lohe_flow_eq` | `[propext, Classical.choice, Quot.sound]` |
| `lohe_flow_eq_induced_metric_gradient_flow` | `[propext, Classical.choice, Quot.sound]` |
| `loheVelocity_quaternion_sphere` | `[propext, Classical.choice, Quot.sound]` |
| `lohe_drive_is_frobRiesz` | `[propext, Classical.choice, Quot.sound]` |

All = the blessed three. Zero sorries in the file ("sorry" appears only in prose describing discipline).

## Referee checklist

- [x] `lake build` GREEN (8558 jobs; warm-cache replay, no from-scratch Mathlib rebuild).
- [x] No statement weakened: `induced_metric_lohe_flow_eq` is an EXACT vector equality `−t = loheVelocity z g`.
- [x] Load-bearing use of BOTH closed pieces (sphere-gradient `.unique` + `isConstrainedGradient_projTangent`;
      SU(2)≅S³ `tangentProj_linearIsometryEquiv` + `linearIsometryEquivTuple`) AND bridge 1
      (`bondReLin_eq_frobReInner`) — all appear in proof terms, not merely cited.
- [x] `#print axioms` = blessed three on every theorem.
- [x] Intrinsic Lohe flow DEFINED via the explicit Lohe ODE (`loheVelocity`), NOT a Mathlib intrinsic
      Riemannian gradient (which is absent / non-unique). No generic unit-norm identified with SU(2):
      the SU(2) side goes through the genuine `unitaryMulEquivSpecialUnitaryGroup` (bridge 2).
- [x] DEFERRED piece stated as a precise named proposition (missing Frobenius `InnerProductSpace ℝ Matrix`
      instance), not sorry'd or faked; the SU(2)≅S³ route is fully closed.
- [x] Lightweight Lean lane: Lean file + consumed upstream/bridge files (true-merged ancestry) + Foundation.lean imports
      + this docs note; no STATE / packet / event / claim / rung-registry mutation.

---

# GT-REVIEW REPAIR (2026-07-22) — defects 1 & 2 closed on branch `lean/repair-su2-lohe-2026-07-22`

GT judged bridges 2 & 3 CEREMONIAL for two reasons; both are now repaired zero-sorry (blessed-3 axioms).

## Defect 1 — invariance was transported through `ℍ ≅ ℝ⁴`, not the genuine SU(2) map; ×2 unhandled

**FIXED** in `BridgeSU2.lean`, routing through the ACTUAL `Quaternion.toMatrixℂ` (image ∈
`Matrix.specialUnitaryGroup (Fin 2) ℂ`), with the Frobenius metric-doubling made explicit.

- **Metric-2 lemma (`frobReInner_toMatrixℂ`)** — `⟪toMatrixℂ p, toMatrixℂ q⟫_F = 2·⟪p,q⟫`. The ×2 is
  `Tr I₂` from the 2×2 embedding. Proof: `(toMatrixℂ p)ᴴ = toMatrixℂ (star p)` (new `*`-hom fact in
  `QuaternionSU2.lean`), `toMatrixℂ` multiplicative, `Tr(toMatrixℂ w) = 2·Re w`, `Re(star p·q)=Re(p·star q)`.
- **Genuine SU(2) transport (`toMatrixℂ_tangentProj`)** — for unit `z`,
  `toMatrixℂ (tangentProj z g) = frobTangentProj (toMatrixℂ z) (toMatrixℂ g)`, where `frobTangentProj`
  is the HOMOGENEOUS Frobenius tangent projection `g − (⟪g,z⟫_F/⟪z,z⟫_F)·z`. `toMatrixℂ` is CONFORMAL
  (not isometric) — a unit quaternion lands on the radius-√2 sphere (`frobReInner_toMatrixℂ_self_of_unit`
  = 2 = `Tr(UᴴU)`, the genuine SU(2) constraint radius). The ×2 is carried as `2⟪g,z⟫/2⟪z,z⟫` and cancels;
  the radius-agnostic projection is what makes it survive, so the factor is HANDLED, not swept.
- The old `linearIsometryEquivTuple` (`ℍ≅ℝ⁴`) theorems are RESCOPED as GENERIC S³ results in the node titles.

## Defect 2 — "Lohe velocity" was DEFINED as `−tangentProj`, then "proved" equal to it (circular)

**FIXED** in `BridgeLohe.lean` with an INDEPENDENT su(2) Lohe RHS, no reference to `tangentProj`:

```
su2Proj q := q − (q.re : ℍ)                       -- 𝔰𝔲(2) (skew-Hermitian, traceless) projection
loheRHS z g := − ( z * su2Proj (star z * g) )     -- left-translate drive to id, project to 𝔰𝔲(2), translate back
```

- `su2Proj` genuineness: `toMatrixℂ (su2Proj q)` is SKEW-HERMITIAN (`toMatrixℂ_su2Proj_conjTranspose`)
  and TRACELESS (`toMatrixℂ_su2Proj_trace`) — a genuine element of the Lie algebra `𝔰𝔲(2)`.
- **Core identity (`loheRHS_eq_neg_tangentProj`)** — for unit `z`, `loheRHS z g = − tangentProj z g`.
  This is a genuine quaternion-algebra identity `z·Im(star z·g) = tangentProj z g` (content: `z·star z=‖z‖²=1`,
  `Re(star z·g)=⟪g,z⟫`), NOT definitional unfolding.
- **Closure (`lohe_rhs_eq_induced_metric_gradient`)** — for unit `z`, `loheRHS z g = − t` where `t` is the
  UNIQUE induced-metric constrained gradient (`IsConstrainedGradient z g t`). The projected-gradient flow is
  matched to an INDEPENDENTLY-specified su(2) Lohe ODE, closing the circularity. The old `loheVelocity` /
  `induced_metric_lohe_flow_eq` are RESCOPED as GENERIC unit-sphere descent (`loheRHS_eq_loheVelocity`
  records the match).

## Honest remaining scope (unchanged, NOT sorry'd)

- The genuine SU(2)/su(2) results live on `E = ℍ` (which carries `InnerProductSpace ℝ ℍ`). The concrete
  `Matrix (Fin d) ℂ` coordinate restatement still needs the missing `InnerProductSpace ℝ (Matrix …)`
  Frobenius instance — the SAME named obstruction bridge (1) flagged. On the SU(2) substrate itself the
  transport and Lohe closure are fully established.
- `#print axioms` = `[propext, Classical.choice, Quot.sound]` on all repaired theorems (metric-2, genuine
  transport, core identity, closure, `*`-hom, su(2) genuineness).
