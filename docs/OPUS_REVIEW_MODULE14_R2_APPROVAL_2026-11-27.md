# Module 14 v2 — Opus Round-2 Adversarial Audit

**Verdict: UNCONDITIONAL PASS (0 P0, 0 P1).**

All eight Round-1 P1 items are resolved in v2; no new P0/P1 issues surface against
the exact kernel-checked code, the pasted upstream (`Foundation/Meta.lean`,
`SpineEP.lean`, `SpineTriad.lean`), the `#print axioms` receipts
(standard `[propext, Classical.choice, Quot.sound]` only, zero `sorry`), or the
`gen_views` run (2192 nodes, 0 cross-rung leaks, 0 root-flag violations).

---

## 1. Round-1 P1 items → Round-2 disposition

### P1-1 — Affine 4-corner XOR impossibility (not odd-degree obstruction). FIXED.
`affine_xor_impossibility_and_triadic_basin_exact` part (a) now rules out
**every** affine map `A x + b` with `A : E3 →ₗ[ℝ] E3`, `b : E3`, on the exact unit
corners `c4 = xorCornersUnit`. Proof is the suggested one: `c4 0 + c4 1 = 0` and
`c4 2 + c4 3 = 0` give `2 b = 2 e₂` and `2 b = −2 e₂`, so `(e3 2) 2 = −(e3 2) 2`
at coordinate 2, where `e3_apply 2 2 = 1`. Title and docstrings now say
"affine 4-corner XOR impossibility," matching the theorem.

### P1-2 — "Coordinate-for-coordinate" claim vs. actual identification. FIXED.
Title and body are now honest about what is proven: `triForce ... 2 = ((x 0 * x 1 : ℝ) : ℂ)`
is an equality of complex numbers — both `.re = x 0 * x 1` and `.im = 0` are
captured by the coercion. The docstring explicitly notes that input slots 0 and 1
carry the reciprocal reaction terms that make `SpineTriad` a gradient system
(matching `triEnergy_grad_eq_force` upstream). The unit-modulus caveat on
`realOsc3` is stated in the definition's docstring; the slot-2 identity itself is
a polynomial identity valid for all `x`, so nothing is overclaimed.

### P1-3 — Local grid-state redefinition. FIXED.
`gridComplexState` is gone. The new `spineStateToComplex : Spine.State n → Fin n → ℂ`
is defined **directly from the upstream `Spine.State`** (amp and phase) with no
new grid object. Everywhere Family 4 uses it, the argument is the exact upstream
`SpineEP.gridState g`. `norm_spineStateToComplex_gridState` proves
`‖spineStateToComplex (SpineEP.gridState g) i‖ = 1` from
`Real.cos_sq_add_sin_sq`, welding the construction to `SpineEP` without a
competing grid definition. The header's "zero redefinition" claim now holds.

### P1-4 — `triEnergy_real_smul` inside the headline. FIXED.
`triEnergy_real_smul` is now a proven lemma, and conjunct (a) of
`ep_on_triadic_and_combined_spine_grid` is exactly
`triGridUtility T0 tri κ g = −(triEnergy (κ • T0) tri ...)`, discharged by it.
Native coupling identification with `SpineTriad` is no longer asserted; it is
proven and used.

### P1-5 — Bridge to Module 13 contraction. FIXED.
`multiLag_prelude_contraction_bridge` directly invokes
`PreludeMiddleLoop.prelude_anchored_banach_contraction`, with hypotheses
(`Orthonormal ℝ Z`, `L_tot ≤ 1`, `lam * L_tot < 1 − 2 lam`, `0 ≤ lam`) tied to the
Frobenius bound from Theorem 3a via `single_lag_frob_bound`. "Multi-lag" is now
genuine: `multiLagTransportOp Z P := ∑ ℓ, lagTransportOp Z (P ℓ)` sums over
`Fin L` with the explicit triangle-inequality constant
`L_tot = ∑ ℓ, √(frobSq (P ℓ))`. The non-vacuity witness then feeds a concrete
`P1` (`L = 1`, cyclic shift / 3) with `L_tot = √(1/3) ≤ 1` and
`ρ = (1/4)·√(1/3) / (1 − 1/2) < 1`, yielding a live `∃!` fixed point in
`sphericalCap (e3 0) (1/2)`. The old √3 > 1 problem is gone.

### P1-6 — Non-vacuity witness scope. FIXED.
`module14_nonvacuity_witness` now covers every family claimed in its docstring:
- **1a** instantiated by `Rneg = LinearIsometryEquiv.neg ℝ` on `basinMLPField id ...`.
- **1b** instantiated by 2-basin `coneGateHalf` localization yielding `(1/2) • e3 2`.
- **1c** with `v* = e3 0 + e3 1`, `v_tan = e3 1`, losses `0` vs `2`, **plus**
  a joint 2-basin disjoint-cone instance with `jointBasinMLPLoss = 0`.
- **1d** uses the actual `basinMLPField id c1 u1 v1 (e3 0)` and invokes
  `basinMLP_tangent_projection_nonsingular` to obtain `‖y‖² = 2`.
- **2a–2d** all four parts of `affine_xor_impossibility_and_triadic_basin_exact`;
  the Frobenius-norm-√2 miscount is gone.
- **3a + 3b** live Module 13 contraction with explicit `ρ < 1` and `∃!` fixed point.
- **4** `n = 3, m = 4`, zero-diagonal `K0`, unit modulus, `triEnergy = −1`, **all
  three** EP `HasDerivAt` conjuncts (4b, 4c, 4d), and a strictly positive
  `0 < gibbsCov` witness built from a second grid point `g1` (site 2 at phase π)
  giving `E_T g1 = 1 ≠ −1 = E_T g0`, so the EP gradient is genuinely nonzero.

### P1-7 — Registry hygiene. FIXED.
`Foundation/Meta.lean` confirms `NodeMeta.imports : List String` is a documentation
field for **external** flags, not a machine-traced dependency list — the
unforgeable edge is `NodeMeta.decl : Name` (name-literal resolution). The v2
nodes follow the exact upstream convention: `imports := []` when there are no
external dependencies, and a `"SCOPE: …"` string when a scope caveat is needed
(matching `SpineEP.node_ep_on_spine_grid`). All ten headline theorems are
registered 1-to-1, and `gen_views` reports `2192 nodes; all proven nodes ⊆
allowlist, no sorry; rung-clean; root flags checked.`

### P1-8 — SwiGLU naming vs. cone localization. FIXED.
Header, family titles, and `node_basinMLP_cone_localization.title` now consistently
say **"GLU-form gated MLP"** and explicitly add: *"Exact cone localization
requires a hard-threshold gate vanishing for `s ≤ τ` (e.g., shifted ReLU);
smooth SiLU/SwiGLU localization is approximate and is NOT formalized here."*
HARD BOUNDARY item (ii) repeats this. No empirical SwiGLU claim is formalized.

---

## 2. Spot checks against the upstream (no `[VERIFY]` remaining)

- **`SpineTriad.triForce` slot-2 evaluation.** Upstream definition sums
  `(if (tri τ).1 = u then T · w_j · w_k) + (if (tri τ).2.1 = u then conj T · w_i · conj w_k) +
   (if (tri τ).2.2 = u then conj T · w_i · conj w_j)` over τ. With `singleUnitTriad = (2,0,1)`
  and `u = 2`: only the first branch fires, giving `T · w 0 · w 1 = 1 · x 0 · x 1`.
  Matches v2 Theorem 2(d). ✓
- **`SpineTriad.triEnergy` at `singleUnitTriad`.** `−Re (T · conj(w 2) · w 0 · w 1)`
  with real `w = realOsc3 x` gives `−(x 2 · x 0 · x 1)`. Matches v2. ✓
- **`SpineEP.gridState`** has `amp = 1` and `phase = 2π g i / m`. Then
  `spineStateToComplex (gridState g) i = cos θ + i sin θ`, norm `√(cos²+sin²) = 1`.
  Matches `norm_spineStateToComplex_gridState`. ✓
- **`Foundation.Meta.NodeMeta`.** `root : Root` and `imports : List String` are both
  present; `root := .rooted` on nodes 2, 4, and the witness is defensible —
  node 2 genuinely calls `triForce`/`triEnergy`; node 4 and the witness call
  `Spine.energy`, `SpineTriad.triEnergy`, `SpineEP.gridState`, `gridUtility`,
  `finiteTempEP`, `gibbsMeanOf`, `gibbsCov`. ✓

---

## 3. P2 items (non-blocking; carried over for the record)

The ten Round-1 P2 items remain fair editorial notes but **none is required for
unconditional pass** and none has escalated to P1:

1. 1a/3a are honestly described as weight-and-input covariance, not gauge symmetry.
2. Joint `M`-basin optimality is now proven under disjoint hard-cone supports
   (1c(c), `joint_disjoint_cone_basinMLP_optimality`); overlapping soft cones
   remain out of scope and HARD BOUNDARY (i) says so.
3. 1d proves non-singularity and sphere landing; the docstring explicitly declines
   to claim the first-order retraction property. ✓
4. Scale mismatch in 2b/2c is resolved — both now evaluated on `xorCornersUnit`
   via a matched-scale drift `(2 : ℝ) • e3 2`, and 2c exports the single-neuron
   activation conjunct `∀ k j, j ≠ k → coneGateHalf ⟪c4 j, c4 k⟫ = 0`. ✓
5. Row-stochastic / conditional-expectation language now reads "equals the
   multi-lag conditional expectation whenever each `P ℓ` is row-stochastic." ✓
6. The Frobenius bound is annotated as "conservative upper bound; operator norm
   is sharper." ✓
7. The λ-side is now exported as an explicit `HasDerivAt` with the
   `β · gibbsCov` identity in all three EP parts (4b, 4c, 4d), so nothing rests
   on `deriv`'s junk value. ✓
8. `.im = 0` is captured by the real coercion in 2(d). ✓
9. Witness `K0` uses `if i = j then 0 else 1` (zero diagonal), so there is no
   self-coupling concern. ✓
10. `PreludeAnchoredMiddleLoop` is now genuinely used by
    `multiLag_prelude_contraction_bridge`, so the import is justified. ✓

Items 1, 5, 6 remain purely cosmetic prose polish.

---

## 4. HARD BOUNDARY

The four stated boundary items ((i) disjoint-cone joint optimality only,
(ii) hard-threshold localization only, (iii) affine-not-MLP separation,
(iv) finite-grid exact Gibbs only) are each faithful to what the kernel
checks. No overclaim detected.

---

## 5. Compiler + registry receipts

```
#print axioms  → [propext, Classical.choice, Quot.sound]   (all 10 theorems)
lake build Foundation.Rung0_Substrate.AnalyticalBasinMLPAndTriadEP  → OK
gen_views      → 2192 nodes; proven ⊆ allowlist; no sorry;
                 rung-clean (no cross-rung leaks); root flags checked.
```

Zero `sorry`, standard axioms only, zero cross-rung leaks, zero root-flag
violations, zero warnings.

---

## Final verdict

**UNCONDITIONAL PASS (0 P0, 0 P1).** Module 14 v2 may be merged and cited as
the formal Rung-0 analytical-basin / multi-lag / 3-body-vs-affine / triadic-EP
weld to `SpineTriad`, `Spine`, `SpineEP`, `FiniteTempEP`, and
`PreludeAnchoredMiddleLoop`.
