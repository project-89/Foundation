# Module 14 audit: `AnalyticalBasinMLPAndTriadEP.lean`

**Verdict: CONDITIONAL PASS. 0 P0, 8 P1, 10 P2.**

I re-derived every formal statement by hand and found no P0 problems: nothing false, nothing vacuous, and no hypothesis that can't be met. But several docstrings, node titles and the module header claim more than the kernel actually checks. One rooting claim, "zero redefinition of upstream objects", is contradicted by a locally defined grid embedding.

**Limit of this audit:** this session had no file-reading tools, so I couldn't open `SpineTriad.lean`, `SpineEP.lean`, `FiniteTempEP.lean`, `PlatonicSubspaceGeometry.lean` or `Foundation/Meta.lean`. Anything that depends on those definitions is marked **[VERIFY]**. Because the session was in plan mode, I made no edits and wrote no plan file.

---

## 1. Theorem-by-theorem check

| # | Theorem | Is the math right? | Vacuous? | Notes |
|---|---|---|---|---|
| 1a | `basinMLP_orthogonal_equivariance` | ✓ | No, but near-tautological | It shows the output moves with the weights when you rotate the weights and the input together. It is not an invariance of a fixed network. (P2) |
| 1b | `basinMLP_cone_localization` | ✓ | No | Holds only for gates that are exactly 0 below τ. **No τ works for SiLU/Swish**, because SiLU(s) ≠ 0 for s < 0. (P1-8) |
| 1c | `basinMLP_analytical_drift_optimality` | ✓ (cross term S⟨v*,w⟩ − ⟨Σaδ,w⟩ = 0; the tangent split uses v−v_tan ⊥ c) | No | Proves optimality for one basin at a time. Nothing shows the whole M-basin MLP is jointly optimal, even when the cones don't overlap. (P2) |
| 1d | `basinMLP_tangent_retract_nonsingular` | ✓ | No | `F` is never used beyond being *some* vector, so this holds for any field; "of the basin MLP" is decoration. The first-order retraction property (DR_x(0) = id) is not proven. (P2) |
| 2a | linear impossibility | ✓ | **No, but very weak** | It uses only 2 corners and amounts to "linear maps are odd, and e₂ ≠ −e₂". **The affine map A = 0, b = e₂ satisfies both corners.** That is a parity (odd/even) obstruction, not the XOR separation the title invokes. (P1-1) |
| 2b | 1-neuron bilinear GLU | ✓ (x₀x₁ on all four corners) | No | Uses the unnormalized corners ±e₀±e₁ (norm √2). |
| 2c | 4-basin cone MLP | ✓ (⟨cⱼ,cₖ⟩ ∈ {−1, 0} ≤ ½; gate(1) = ½; α = 2) | No | Uses the *normalized* corners, so it solves a different task from 2b (scale mismatch). It is a 4-neuron lookup at the exact basin centres. The claim "activates only one neuron" is never stated as a conjunct. (P2) |
| 2d | `SpineTriad` weld | ✓ for coordinate 2, real part only | No | It does use upstream `triForce`. But see P1-2 (coordinate-for-coordinate) and P1-3 (`realOsc3` sits off the unit-modulus oscillator manifold). |
| 3a | transport equivariance | ✓ | Tautological, like 1a | — |
| 3b | "conditional expectation" | ✓ | No | This is just row k of P acting on a basis vector. It only means a conditional expectation if P is row-stochastic, and there is no such hypothesis. (P2) |
| 3c | Frobenius Lipschitz bound | ✓ (Cauchy–Schwarz plus Bessel; completeness of Z not needed) | No | Valid but loose: the witness permutation has operator norm 1 but Frobenius norm √3. (P2) |
| 4a–c | `ep_on_triadic_and_combined_spine_grid` | ✓ (each utility is linear in κ, so ∂_κ u = −E; the sign matches `gridUtility = −κ·energy`) | No | All three parts are direct instances of upstream `finiteTempEP`; the real content lives upstream. The λ side is stated with `deriv`, which Lean silently sets to 0 when the function isn't differentiable. Exporting a `HasDerivAt`/covariance form would make the statement self-contained. (P2) |
| 4-lemma | `triEnergy_real_smul` | ✓ | — | **Not registered, not used anywhere, and not part of the headline theorem**, although two docstrings say it is. (P1-4) |
| 5 | non-vacuity witness | ✓ (v* = (1,1,0) with loss 0; v_tan = e₁ with loss 2; frobSq = 3; triEnergy(all phases 0) = −1) | — | Covers far less than its docstrings claim. (P1-6) |

**Signs and scaling.** `triEnergy = −1` at the fully coherent state is consistent with an energy of the form −Re Σ T·conj(w_a)·w_b·w_c. Together with utility = −κ·E, coherence is rewarded. No sign errors found.

---

## 2. Root tags (`.rooted` vs `.mathematics`)

| Node | Tag | Assessment |
|---|---|---|
| 1a–1d, 3 | `.mathematics` | Correct: no Spine dependence. |
| 2 | `.rooted` | Justified only by part (d), which really does call `SpineTriad.triForce`; parts (a)–(c) are pure mathematics. Acceptable. |
| 4 | `.rooted` | Mostly genuine: it uses `triEnergy`, `Spine.energy`, `SpineEP.gridUtility`, `SpineEP.gridState`, `finiteTempEP` and `gibbsMeanOf`. **However, the triadic half runs through a local proxy, `gridComplexState`** (P1-3). |
| 5 | `.rooted` | It inherits from 2d and 4; fine once those are fixed. |

**[VERIFY]** All `.rooted` nodes have `imports := []`, and node 4 puts a prose SCOPE string in `imports`. If `NodeMeta.imports` feeds the dependency graph or a rooting checker, none of these rooted claims can be traced by machine (P1-7).

---

## 3. P1 fixes required for an unconditional pass

**P1-1. Theorem 2(a) is an oddness obstruction, not XOR.**
- Either add an affine 4-corner impossibility, or retitle it as an "odd-symmetry (degree-parity) obstruction."
- Statement to add: `¬ ∃ (A : E3 →ₗ[ℝ] E3) (b : E3), A(e₀+e₁)+b = e₂ ∧ A(−e₀−e₁)+b = e₂ ∧ A(e₀−e₁)+b = −e₂ ∧ A(−e₀+e₁)+b = −e₂`.
- Proof sketch (not compiled): adding the first pair and using linearity gives 2b = 2e₂. Adding the second pair gives 2b = −2e₂. So 4e₂ = 0, which fails at coordinate 2, using the existing `he_app`.

**P1-2. The node 2 title claims an identification "coordinate-for-coordinate," but only `(triForce … 2).re = x₀x₁` is proven.**
- Either prove the full vector identity, `∀ x i, triForce (fun _ => 1) singleUnitTriad (realOsc3 x) i = ((F_bilin x) i : ℂ)`, which includes `.im = 0` and coordinates 0 and 1 being zero;
- or retitle it to "coordinate 2."
- **[VERIFY]** If `triForce` includes the reaction terms on the input indices 0 and 1, the full identity is false and the title has to change.

**P1-3. `gridComplexState` is a new grid-state definition.**
- This contradicts the header's "zero redefinition of upstream objects."
- No lemma ties it to `SpineEP.gridState`. So the combined utility A_H + A_T has not been shown to evaluate both organs on the same phases.
- Fix: either define it from `SpineEP.gridState`, or prove a consistency lemma such as `gridComplexState g i = Complex.exp (I * SpineEP.gridState g i)` (adjusted to the upstream type) **[VERIFY convention: 2πg/m]**.
- Also say in the docstring that `realOsc3 x` is on the oscillator manifold only when x ∈ {±1}³.

**P1-4. Docstrings put `triEnergy_real_smul` inside the EP headline, but it isn't there.**
- The header (Family 4, item (a)) and Theorem 4's docstring (item (a), "scales linearly") both say it is.
- Fix: either add it as a conjunct, or correct both docstrings.
- Better: use it to prove `triGridUtility T0 tri κ = −triEnergy (κ•T0) tri ·`. That would tie κ_T to SpineTriad's native coupling, which is currently asserted rather than proven.

**P1-5. The "bridge to Module 13 contraction" is not formalized.**
- `PreludeAnchoredMiddleLoop` is imported, but nothing in it is used.
- The witness has √frobSq = √3 > 1, so it is *not* a contraction.
- Fix: either add a corollary (`Real.sqrt (frobSq P) < 1 →` the hypothesis of `prelude_anchored_banach_contraction`) or delete the claim.
- "Multi-lag" is also a misnomer: the operator has one P and no index Δ. Either add Σ_Δ with a triangle-inequality bound, or rename it.

**P1-6. The non-vacuity witness claims far more than it contains.**
- The header says it covers 1a–1d, 2a–2d, "Frobenius norm √2" and 4a–4c. The theorem docstring adds an "exact O(3) negation isometry."
- What is actually there:
  - 1a and 1b are not instantiated.
  - The retraction for 1d is computed by hand, without `basinMLPField`.
  - 2b and 2c are absent.
  - The Frobenius norm is **√3**, not √2.
  - Of 4a–4c, only 4b appears.
  - There is no negation isometry.
  - The EP derivative is never shown to be nonzero.
- Fix: either add the missing conjuncts or correct the text.

**P1-7. [VERIFY] Registry hygiene.**
- Check what `NodeMeta.imports` means in `Foundation/Meta.lean`. If it is a dependency list, fill it with the upstream node declarations and move the SCOPE prose into a notes or scope field.
- Confirm that all 8 nodes are added to the aggregate registry, which is what "1-to-1 parity" requires.

**P1-8. "SwiGLU" naming versus cone localization.**
- Theorems 1b and 2c, and the "local-basin" story generally, require a gate that is exactly zero below τ. SiLU never satisfies `hφ`.
- Fix the family header and titles to say "GLU-form gated MLP; exact localization requires a hard-threshold gate (for example ReLU); SiLU localization is approximate and not proven."
- This matters because the Gate 21 empirical stack presumably uses SiLU.

---

## 4. P2 issues (recommended, not blocking)

1. **1a and 3a.** Describe these as weight-and-input covariance, not as a gauge symmetry of a fixed network.
2. **Joint fit.** Combining 1b and 1c into a joint M-basin optimality theorem under disjoint cone supports is unproven. Gate 21 should not claim the full MLP is a global optimum.
3. **"Retraction."** 1d proves non-singularity and that the result lands on the sphere. It does not prove the first-order retraction property.
4. **Scale mismatch.** 2b and 2c solve the corner task at different scales. Export the single-neuron activation claim in 2c as a conjunct.
5. **3b naming.** Either add a row-stochastic hypothesis or rename "conditional expectation" to "row action."
6. **3c is loose.** Note that the Frobenius bound is far from tight; the operator norm is the sharp constant.
7. **4 (λ side).** Export the λ-side `HasDerivAt`, or the explicit β·Cov form, so the identity doesn't rest on `deriv`'s junk value.
8. **2d imaginary part.** State `.im = 0`; this is folded into P1-2 if the full vector identity is proven.
9. **Witness coupling.** The witness uses `K0 = fun _ _ => 1`, which includes diagonal self-coupling. It is harmless but worth a comment **[VERIFY: how `Spine.energy` handles i = j]**.
10. **Unused import.** Drop `PreludeAnchoredMiddleLoop` unless P1-5 adds the bridge.

---

## 5. HARD BOUNDARY

The stated boundary is honest: no generalization, no continuum Langevin EP, no claim of beating SGD-trained MLPs. Three items should be added so readers don't overread it:

- (i) Per-basin optimality is not joint optimality.
- (ii) Localization is exact only for hard-threshold gates.
- (iii) The "2-body vs 3-body" separation is an odd/even degree obstruction against bias-free linear maps; it does not rule out affine or perceptron maps.

**To reach UNCONDITIONAL PASS:** fix P1-1 through P1-8. P1-2, P1-3 and P1-7 first require reading the upstream definitions marked **[VERIFY]**. Then rerun `lake build Foundation` and the `#print axioms` checks.
