# THE BINDING ATOM — binding-by-relaxation as a kernel node (2026-07-08)

**STATUS: KERNEL. Lean, blessed-three, no sorry.** This lands the mathematical content of
**binding-by-joint-relaxation** — the operation every rig performs (`binding_by_relaxation.py`) but
which was NOT yet in the kernel — as four Rung-0 nodes. It builds directly on the existing
Ascent/LaSalle/Kuramoto machinery; it introduces no new axiom and no new modeling assumption. The
kernel went **124 → 128 nodes, gate green** (`lake build` ✓; `gen_views` axiom gate ✓ — all four
nodes' transitive basis = `{propext, Classical.choice, Quot.sound}`, `sorry: false`; rung-clean, no
cross-rung leaks).

- **File:** `Foundation/Rung0_Substrate/BindingRelaxation.lean` (new, rung-clean).
- **HEAD before:** `ef9a11d` (124 nodes). **After (working tree):** 128 nodes.
- **Registry diff:** `generated/registry.yaml` — `node_count 124→128` + the four decls below, nothing else
  (pure function of the build; orchestrator commits it).

---

## The reframe, stated at the level the machinery supports

The substrate does not ROUTE (fetch-key → deliver-value across isolated columns). It **binds by joint
relaxation**: CLAMP a subset `S` of sites to fixed values (a partial / Dirichlet boundary condition),
run gradient flow on the FREE sites `F = Sᶜ`, and the settled fixed point simultaneously satisfies all
the clamped constraints. Binding lives in the SHAPE of the joint attractor, not in a transported
payload. This document's job was to prove exactly what that sentence means — no more (`GENERATION_AS_
ROLLING_RELAXATION_2026-07-08.md` frames generation as iterated clamped relaxation; `NPD_BAND_CAPACITY_
2026-07-08.md` is the capacity companion; both were read on disk, not re-verified).

**Model of the clamp.** The clamp is an AFFINE embedding of the free configuration into the full phase
space, `ι(y) = e₀ + L y`, where `L : F →L E` is the free-coordinate inclusion and `e₀` carries the
clamped values. The concrete "clamp a subset of `Fin n` sites" is the special case `E = ℝⁿ`,
`F = ℝ^{#free}`, `L` = inclusion of the free coordinate subspace, `e₀` = the clamped values on `S`
(zero on the free coords). Working at the abstract `L`-level is the honest general anchor — it is
band-agnostic (no cosine, mirroring `FiniteTempEP`'s general-energy style) and specialises to the
coordinate picture for free. The RESTRICTED ENERGY is `H_S(y) := H(ι y)`.

---

## The three legs, tiered honestly

### Leg (i) — clamping commutes with the gradient. `restrictedEnergy_hasGradientAt` — **PROVEN-KERNEL**

> IF `H` has gradient `g(ι y)` at the clamped point `ι y`, THEN `H_S = restrictedEnergy H e₀ L` has
> gradient `restrictedGrad g e₀ L y = L†(g(ι y))` at `y`.

The free sites descend the RESTRICTED functional; the clamped sites' gradient components are dropped —
in the coordinate case `L†` is exactly the projection onto the free coordinates. Proof: the chain rule
for the affine embedding (`H ∘ ι`, derivative `(toDual E (g(ι y))) ∘ L`) composed with the
Riesz–adjoint identity `⟪L† w, v⟫_F = ⟪w, L v⟫_E`. A clean restriction of a smooth functional — this
is the leg the prompt flagged as "should be clean," and it is (34 s cold, `HasFDerivAt` combinators +
`ContinuousLinearMap.adjoint_inner_left`).

### Leg (ii) — convergence of the clamped flow. `binding_omegaLimit_subset_critical` — **PROVEN-KERNEL**

> Given a genuine `Flow ϕ` on `F` that IS the gradient flow of `H_S` (velocity `−g_S` from every
> basepoint), `H` continuous and a gradient system on `E`, and `H_S` bounded below along the
> trajectory: every ω-limit point `y` satisfies `restrictedGrad g e₀ L y = 0` — the JOINT CRITICAL SET.

This RIDES the hardened LaSalle capstone `lasalle_gradientFlow_omegaLimit_subset_critical_of_bddBelow`
(Rung 0) with `H := H_S`, `g := L†∘∇H∘ι`; leg (i) supplies the `hgrad` hypothesis at every free point,
and `Continuous H_S` comes from `Continuous H`. **Named hypotheses, not hidden:**
- `hflow` — a genuine `Flow` on `F` that is the `H_S`-gradient flow. This is the standing **Stage-6
  Flow-construction frontier** (mathlib has no Flow-from-vector-field constructor), the *same* one
  every dynamics capstone in this repo carries, including `kuramoto_lasalle`. It is NOT a `sorry` — it
  is an explicit hypothesis binder.
- `hbdd` — `H_S` bounded below along the trajectory.

### Leg (ii) on the actual Kuramoto energy. `kuramoto_binding_omegaLimit_subset_critical` — **PROVEN-KERNEL**

The abstract leg (ii) instantiated on the real frozen-amplitude Kuramoto/XY energy `H(φ) = −∑ Kᵢⱼ
cos(φᵢ−φⱼ)`. Everything the capstone needs is DISCHARGED for this energy: `kuramoto_continuous`,
`kuramoto_hasGradientAt`, and **`hbdd` is AUTOMATIC** — `H_S` inherits the GLOBAL lower bound
`H ≥ −∑|K|` (`kuramoto_bddBelow`) because its values are values of `H`. Only `hflow` remains, exactly
as in `kuramoto_lasalle`. This ties binding-by-relaxation to the ACTUAL coherence substrate, not just
an abstract `H`.

### Leg (iii) — uniqueness on the convex branch. `binding_unique_critical_of_strictMonoGrad` — **PROVEN-KERNEL, CONDITIONAL**

> IF the restricted gradient `gS` is strictly monotone on a region `C` (`StrictMonoGradOn gS C`),
> THEN any two critical points of the clamped flow inside `C` COINCIDE.

`StrictMonoGradOn gS C := ∀ y₁ y₂ ∈ C, y₁ ≠ y₂ → 0 < ⟪gS y₁ − gS y₂, y₁ − y₂⟫` is the **C¹ signature of
STRICT CONVEXITY** of `H_S` on `C` (for a differentiable functional, strict convexity on a convex set
is equivalent to strict monotonicity of the gradient). It is a **stated hypothesis binder**, asserted
on the branch `C` alone — the aligned / high-K basin — and **NEVER globally**. This is the crux of the
honest tier the prompt demanded: the XY energy is non-convex globally (frustration ⇒ multiple locked
states), so global uniqueness is FALSE. What is proven is uniqueness GIVEN the convex branch — so
"joint satisfaction" is a well-defined answer on that branch (the Lean content of the binding rig's
§A punch-1 fix: anchored clamps ⇒ unique global-min, `n_sol == 1`). Proof: strict monotonicity at two
critical points gives `0 < ⟪0 − 0, y₁ − y₂⟫ = 0`, a contradiction unless `y₁ = y₂`.

**Why the monotone-gradient form (not `StrictConvexOn`):** it isolates *exactly* the analytic content
uniqueness needs, proves in five lines with no dependence on obscure convex-analysis API, and is the
faithful "convexity on the branch" condition. The bridge `StrictConvexOn H_S C ⟹ StrictMonoGradOn
(∇H_S) C` (standard first-order characterisation) is **CARRIED** — not needed for the kernel result.

---

## Discipline checks

- **Blessed-three, no sorry.** All four nodes: `axiom_basis: [propext, Classical.choice, Quot.sound]`,
  `sorry: false` (verified in `generated/registry.yaml` after `gen_views`).
- **Rung-clean.** All four nodes are Rung 0 and depend only on Rung-0 parents (LaSalle capstone,
  Kuramoto energy/gradient/bddBelow); `gen_views` reports no cross-rung leak.
- **Anti-circularity (grep discipline).** No derived VALUE appears in any hypothesis binder. The only
  binders are `hflow` (a `Flow` structure — the standing frontier) and `StrictMonoGradOn` (an abstract
  monotonicity of the field). Neither carries a canon constant (`R₀`, `2/π`, `K_BKT`, …). Trivially
  clean — unlike the NK conditionals, there is not even a numeric value in scope to leak.
- **Nested-repo discipline.** No `git add`/commit from here; `generated/registry.yaml` regenerated and
  left for the orchestrator to commit.

## The four node names (for the registry / dependency graph)

| decl | leg | kind |
|---|---|---|
| `Foundation.Rung0.restrictedEnergy_hasGradientAt` | (i) clamp commutes with gradient | proven |
| `Foundation.Rung0.binding_omegaLimit_subset_critical` | (ii) convergence to joint critical set | proven |
| `Foundation.Rung0.kuramoto_binding_omegaLimit_subset_critical` | (ii) on the real Kuramoto energy | proven |
| `Foundation.Rung0.binding_unique_critical_of_strictMonoGrad` | (iii) uniqueness on the convex branch (conditional) | proven |

## What did NOT land (honest frontier)

- **The `Flow` construction** (`hflow`) — global integral curves + group law from the vector field
  `φ̇ = −∇H_S`. Inherited Stage-6 frontier, shared with `kuramoto_lasalle`; `KuramotoFlow.lean` has the
  analytic core (global Lipschitz + determinism) but not yet the assembled `Flow`. Discharging it here
  is the same single node that closes the whole dynamics layer end-to-end.
- **The coordinate specialisation** — instantiating `E = ℝⁿ`, `F = ℝ^{#free}`, `L` = a concrete
  Finset-indexed coordinate inclusion, so `L†` is literally "drop the clamped coordinates." The
  abstract `L`-form already *is* this statement; the specialisation is bookkeeping, not new math.
- **`StrictConvexOn ⟹ StrictMonoGradOn`** — the standard convex-analysis bridge that would let leg
  (iii) be stated with the textbook `StrictConvexOn` hypothesis instead of the monotone-gradient one.
  Carried; the monotone-gradient form is the analytic content and is what the kernel needs.
