# Non-Abelian Bridge — Repaired & Consolidated (2026-07-22)

**Branch:** `lean/nonabelian-repaired-2026-07-22`  **HEAD:** `7098943` (this ledger commit; the
Lean theorem content is complete at its parent merge `d520bfc` — both verified ancestors)
**Base junction:** `a517e744` (`mother-primitive: GT scope amendment`)
**Build:** `lake build` GREEN (8558 jobs, warnings only — unused-simp-arg linter). Zero sorries.
**Axioms:** every bridge/upstream theorem reduces to the blessed-3 `[propext, Classical.choice, Quot.sound]` — no `sorryAx`.

This is the review-ready consolidation produced by **genuine git merges** (not byte-copies):
every source commit is a true ancestor of HEAD (see §Custody).

---

## 1. The three GT defects and their genuine fixes

GT's review of the earlier byte-copied consolidation flagged three defects. Each is now
closed by a genuinely-routed theorem, with load-bearing proof-term evidence.

### DEFECT-3 — SphereGradient: `hf` (differentiability) was not load-bearing
**Fix commit:** `279a65e` (`lean/repair-sphere-gradient-2026-07-22`)
**Load-bearing theorem:** `InnerProductSpace.HasGradientAt.isConstrainedGradient_sphere`

The repaired theorem's conclusion is `IsConstrainedGradientFor f x (projTangent x g)` — a
statement about **`f`'s own within-sphere differential** `fderiv ℝ f x`, not an abstract
fact about the vector `g`. The hypothesis `hf : HasGradientAt f g x` is consumed in the
proof via `hf.hasFDerivAt.fderiv` (identifying `fderiv ℝ f x` with `toDual ℝ E g`).

**Mechanical evidence (verified):** renaming `hf → _hf` (making it inaccessible) breaks the
proof:
```
SphereGradient.lean:172:6: error: Unknown identifier `hf.hasFDerivAt.fderiv`
SphereGradient.lean:166:54: error: unsolved goals
```
i.e. deleting the differentiability hypothesis genuinely breaks the theorem. Defect CLOSED.

### DEFECT-1 — SU(2) transport routed through ℝ⁴, not the genuine SU(2) map
**Fix commit:** `e764279` (`lean/repair-su2-lohe-2026-07-22`)
**Genuine theorems:** `Foundation.Rung0.frobReInner_toMatrixℂ` (metric-2 / doubling lemma) and
`Foundation.Rung0.toMatrixℂ_tangentProj` (genuine SU(2) transport).

The generic result `tangentProj_quaternion_sphere` routes through the ℝ⁴ isometry
`Quaternion.linearIsometryEquivTuple` and is **labelled GENERIC** (see §2). The genuine
SU(2) transport instead goes through `Quaternion.toMatrixℂ` into the special-unitary matrix
substrate:
```
theorem toMatrixℂ_tangentProj {z g : ℍ} (hz : ⟪z,z⟫ = 1) :
    Quaternion.toMatrixℂ (tangentProj z g)
      = frobTangentProj (Quaternion.toMatrixℂ z) (Quaternion.toMatrixℂ g)
```
The ×2 metric mismatch between the quaternion inner product and the Frobenius inner product
of the 2×2 complex matrices is handled by the metric-doubling lemma
`frobReInner_toMatrixℂ : ⟪toMatrixℂ p, toMatrixℂ q⟫_F = 2·⟪p,q⟫` (it cancels in the
`2⟪g,z⟫/2⟪z,z⟫` ratio).

**Mechanical evidence (corrected 2026-07-22):** the statement of `toMatrixℂ_tangentProj`
references `toMatrixℂ` and the Frobenius inner product `frobReInner` — but its TYPE mentions
NEITHER `Matrix.specialUnitaryGroup` NOR a tangent-space certification (an earlier version of
this note falsely claimed `specialUnitaryGroup` "occurs through `frobTangentProj`";
`frobTangentProj` is a plain homogeneous Frobenius projection and mentions no group). It is a
valid ambient matrix equality on the genuine representation. The genuine membership + tangent
certification is supplied by the NETWORK-COMPOSITION node
(`su2_membership_tangent_certified`, `networkLoheVelocity_su2_certified` /
`network_su2N_certified`, `su2TangentAt` — the type certifies, under unit hypotheses,
`toMatrixℂ z ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ` and the transported velocity
∈ the skew-Hermitian-translate tangent space; see
`docs/NETWORK_COMPOSITION_2026-07-22.md` step 6 + §DOMAIN). Defect closed THERE, not here.

### DEFECT-2 — Lohe RHS was circular (defined as `−tangentProj`, then "proved" equal to it)
**Fix commit:** `e764279` (`lean/repair-su2-lohe-2026-07-22`)
**Independent definition + closure theorems:** `loheRHS`, `loheRHS_eq_neg_tangentProj`,
`lohe_rhs_eq_induced_metric_gradient`.

The Lohe right-hand side is now defined **independently** from the group + Lie-algebra
structure on the quaternions, with no reference to `tangentProj`:
```
def su2Proj (q : ℍ) : ℍ := q - (q.re : ℍ)          -- 𝔰𝔲(2) = Im q (traceless part)
noncomputable def loheRHS (z g : ℍ) : ℍ := - (z * su2Proj (star z * g))
```
`loheRHS_eq_neg_tangentProj` then proves the **genuine algebraic identity**
`z·su2Proj(star z·g) = tangentProj z g` (content: `z·star z = ‖z‖² = 1`,
`Re(star z·g) = ⟪g,z⟫`) — a theorem, not a definitional unfold — breaking the circularity.
`lohe_rhs_eq_induced_metric_gradient` then equates the independent `loheRHS` with MINUS the
unique induced-metric constrained gradient.

**Mechanical evidence (verified):** the *definition* of `loheRHS` contains **no `tangentProj`
token** (grep-clean); the equality to `−tangentProj` is a separate proved theorem. Defect CLOSED.

---

## 2. Rescope-generic map

Every node that is only a GENERIC sphere/projection/velocity result is labelled generic in its
`NodeMeta` title/docstring; the SU(2)/Lohe-**specific** claims live ONLY in the repaired,
genuinely-routed theorems. No theorem statements were altered (labels/docs only) — the labelling
came in on the repair branches and survives the merge intact.

| Node | Status | Genuine counterpart |
|---|---|---|
| `tangentProj_quaternion_sphere` | GENERIC S³ (ℝ⁴ isometry) — "RESCOPED" | → `toMatrixℂ_tangentProj` |
| `loheVelocity`, `induced_metric_lohe_flow_eq` | GENERIC unit-sphere descent — "RESCOPED" (was mislabeled 'intrinsic Lohe') | → `loheRHS` + `lohe_rhs_eq_induced_metric_gradient` |
| `lohe_flow_eq_induced_metric_gradient_flow` | GENERIC descent, `HasGradientAt` form — "RESCOPED" | (routes through repaired defect-3 theorem, see §3) |
| `loheVelocity_quaternion_sphere` | GENERIC descent naturality on S³ (ℝ⁴ isometry) — "RESCOPED" | → genuine SU(2) route |

**SU(2)/Lohe-specific claims (the genuinely-routed theorems):**
`toMatrixℂ_tangentProj`, `loheRHS_eq_neg_tangentProj`, `lohe_rhs_eq_induced_metric_gradient`,
the metric-2 lemma `frobReInner_toMatrixℂ`, `star_su2Proj`, and the load-bearing hf sphere
theorem `HasGradientAt.isConstrainedGradient_sphere`.

The unified descendant adds explicit scope-correction headers to the historical bridge documents so
no residual prose credits SU(2) closure to a generic node; the group-specific closure is credited to
the repaired `su2Proj` and network-composition theorems.

### Merge-seam reconciliation (genuine merge custody)
The repaired defect-3 changed `isConstrainedGradient_sphere`'s conclusion from
`IsConstrainedGradient z g …` to `IsConstrainedGradientFor f z …`. The su2-lohe branch's
`BridgeLohe.lohe_flow_eq_induced_metric_gradient_flow` consumed the *old* signature. To make
the true merge compile, its **proof term** (not its statement) was updated to genuinely consume
the repaired `IsConstrainedGradientFor` theorem and convert it — keeping `hf` load-bearing at
this call site too:
```
obtain ⟨htan, hrep⟩ := HasGradientAt.isConstrainedGradient_sphere hz hf
refine ⟨htan, fun v hv => ?_⟩
rw [hrep v hv, hf.hasFDerivAt.fderiv, InnerProductSpace.toDual_apply_apply]
```

---

## 3. The one honest deferral

**Frobenius `InnerProductSpace ℝ (Matrix (Fin d) (Fin d) ℂ)` instance is absent in Mathlib at
this pin.** Mathlib's default `Matrix` norm is the entrywise sup-norm (not an inner-product
norm); the Frobenius structures are non-instance `def`s stopping at `NormedSpace`, never reaching
`InnerProductSpace`.

Consequence: the induced-metric Lohe flow-equivalence is proven abstractly over any real
inner-product space `E`, and instantiates fully at `E = ℍ ≅ EuclideanSpace ℝ (Fin 4)` — the
**genuine SU(2)** route via bridge 2, which has the instance. **Only the redundant
`Matrix`-coordinate restatement is deferred** (it would need that one missing instance). The
SU(2) content is fully established on ℍ; nothing SU(2)-specific is sorry'd or missing — the
deferral is a redundant coordinate restatement, not a gap in the SU(2) result.

---

## 4. Upstream PR package

Mathlib-only, `Foundation.*`-free, PR-ready:
- **`Foundation/Upstream/SphereGradient.lean`** — constrained (Riemannian) gradient of a
  function restricted to the unit sphere = orthogonal projection of the ambient gradient
  (repaired: `IsConstrainedGradientFor`, differentiability load-bearing).
- **`Foundation/Upstream/QuaternionSU2.lean`** — unit quaternions ≅ SU(2) ≅ S³ genuine iso
  (`toMatrixℂ_mem_specialUnitaryGroup`, `toMatrixℂ_injective`,
  `unitaryToSpecialUnitaryGroup_surjective`).
- **Frobenius–Matrix companion** — the missing `InnerProductSpace ℝ (Matrix … ℂ)` Frobenius
  instance (the one deferral above); contributing it upstream retires the deferral and closes
  the redundant Matrix-coordinate restatement.

---

## 5. Custody / ancestry confirmation

Consolidated by real `git merge` (union conflict resolution, each history preserved). Ancestry
verified with `git merge-base --is-ancestor <c> HEAD`:

| Source commit | Branch | True ancestor of HEAD? |
|---|---|---|
| `279a65e` | repair-sphere-gradient (defect-3) | ✓ |
| `e764279` | repair-su2-lohe (defects 1+2) | ✓ |
| `80929c0` | bridge-riesz (PASSING Riesz) | ✓ |
| `502c489` | bridge-su2 (genuine SU(2) iso) | ✓ |
| `68b5a05` | upstream-sphere-gradient | ✓ |
| `a517e744` | mother-primitive junction (base) | ✓ |

```
*   d520bfc true-merge: bridge-su2
|\
| * 502c489 bridge-su2 (2)
* |   51381dd true-merge: bridge-riesz
|\ \
| * | 80929c0 bridge-riesz
| |/
* |   a04793b true-merge: repair-su2-lohe
|\ \
| * | e764279 repair-su2-lohe
| * | bf4a195 bridge3-lohe
| |/
* |   95836a4 true-merge: repair-sphere-gradient (+ upstream 68b5a05)
```

## 6. Axiom table (all blessed-3: `[propext, Classical.choice, Quot.sound]`)

| Theorem | Axioms |
|---|---|
| `InnerProductSpace.HasGradientAt.isConstrainedGradient_sphere` | blessed-3 |
| `InnerProductSpace.isConstrainedGradient_projTangent` | blessed-3 |
| `InnerProductSpace.IsConstrainedGradient.unique` | blessed-3 |
| `Quaternion.toMatrixℂ_mem_specialUnitaryGroup` | blessed-3 |
| `Quaternion.toMatrixℂ_injective` | blessed-3 |
| `Quaternion.unitaryToSpecialUnitaryGroup_surjective` | blessed-3 |
| `Foundation.Rung0.bondReLin_eq_frobReInner` | blessed-3 |
| `Foundation.Rung0.frobReInner_riesz_generic` | blessed-3 |
| `Foundation.Rung0.bondReTr_hasGradientAt` | blessed-3 |
| `Foundation.Rung0.frobReInner_toMatrixℂ` (metric-2) | blessed-3 |
| `Foundation.Rung0.toMatrixℂ_tangentProj` (genuine SU(2)) | blessed-3 |
| `Foundation.Rung0.tangentProj_quaternion_sphere` (generic) | blessed-3 |
| `Foundation.Rung0.loheRHS_eq_neg_tangentProj` | blessed-3 |
| `Foundation.Rung0.lohe_rhs_eq_induced_metric_gradient` | blessed-3 |
| `Foundation.Rung0.lohe_flow_eq_induced_metric_gradient_flow` | blessed-3 |
| `Foundation.Rung0.induced_metric_lohe_flow_eq` | blessed-3 |
| `Foundation.Rung0.lohe_drive_is_frobRiesz` | blessed-3 |
