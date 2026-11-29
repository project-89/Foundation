# Module 15 Adversarial Audit: LivingMindZMathBridgeLaws.lean

**Verdict: CONDITIONAL PASS (0 P0, 5 P1, 11 P2)**

All 14 kernel statements are true, have no `sorry`, and use only the standard axioms. I re-derived each statement by hand, including every numeric constant, and found nothing unsound.

Five findings still block an unconditional pass:
- **One structural problem.** Part 1's "infinite-horizon retrieval law" is nearly vacuous: its own hypotheses force every long chain onto one fixed concept.
- **Four claims that go beyond the kernel.** In each case a title, docstring or witness promises more than the proven statement exports. Four of the five P1s need only text edits or a few extra conjuncts; P1-A also needs a re-scoping decision.

**How I audited.** I worked from the pasted source and upstream excerpts. I took the build, `#print axioms` and `gen_views` receipts as given: 14 declarations, `[propext, Classical.choice, Quot.sound]`, node count 2192 → 2206. Three things referenced by name were not in the paste: the body of `BridgeLohe.tangentProj` (inferred from the rewrite chain), `ZeroNNFrontier.nematicCov_transpose` (it must exist, since the build passed), and `UnifiedManifold.quat_nematic_force_eq_loheRHS` (see P2-10).

---

## 1. Theorem-by-Theorem Audit (all 14 registered nodes)

| # | Theorem | Flag | Mathematical truth (re-derived) | Vacuity / hypotheses | Docstring ↔ kernel | Verdict |
|---|---|---|---|---|---|---|
| 1 | `contractive_multihop_geometric_error_bound` | math | ✓ Error recursion e₀=0, e_{k+1} ≤ κe_k+ε gives e_L ≤ εΣκʲ. The identity is a telescoping sum, valid for all κ. | Non-vacuous. `hκ` is needed: with n=0, κ=−2, L=2 the bound becomes −ε < 0. | The "κ=1 → Lε" and closed-form-for-κ≠1 claims are remarks, not conjuncts. "SUBSPACE" and "CONTRACTIVE" don't appear in the statement, which also covers expansive κ>1. | PASS · P2-1 |
| 2 | `contractive_multihop_geometric_bound_sharp` | math | ✓ Construction: z_k = εS_k·e₀, P = κI, step = succ. The 1-hop residual is exactly −εe₀ and the L-hop error is exactly εS_L. | Non-vacuous; one chain works for every L. | Accurate. But for κ<1 the instance never satisfies node 3's δ-separation (consecutive gaps εκᵏ → 0). | PASS · P2-2 |
| 3 | `contractive_multihop_uniform_horizon` | math | ✓ The bound follows from #1. The nearest-neighbour margin follows from the triangle inequality. | **Near-vacuous.** With bounded embeddings, a single fixed concept c* absorbs every deep chain. With unit-norm embeddings and \|C\| ≥ 2, the hypotheses are inconsistent. | The "retrieval law" framing overclaims. | PASS (kernel) · **P1-A** |
| 4 | `contractive_projection_beats_isometry_witness` | math | ✓ P²=P, PᵀP≠1, 1-Lipschitz, zero on the fibre. R orthogonal implies ‖R·noise‖=η and the triangle bound. | Non-vacuous (η>0). | The real content is "isometries are injective" plus the triangle inequality. P is 1-Lipschitz globally, so it falls outside #3. | PASS · (feeds P1-A) |
| 5 | `nematicInsertField_eq_neg_tangent_grad` | math | ✓ Signs check out: drive = −∇E (C symmetric), F = −grad_S E, d/dt E(z+tv) = −⟨F,v⟩ for v ⊥ z. Along the retraction r′(0)=0, so the rate is −⟨g,F⟩ = −‖F‖². The (γ/2)·2 factor is correct. | `hC` is needed (otherwise the gradient uses (C+Cᵀ)/2). Vacuous only at n=0, which has no unit vector. | "Matches −d/dt E" is loose wording. The all-v ambient derivative is proven internally but not exported. | PASS · P2-3 |
| 6 | `nematicInsert_loheRHS_spine_weld` | rooted | ✓ Re-derived quatToR4 of the mean, nematic and gradient terms, then L = −tangentProj(grad). Coordinates give F. | Non-vacuous. At N=0 the junk values are consistent (0 = 0/0). | Its spine content is an identity that holds for every drive g. The drive is not a spine drive; the couplings are repulsive in the witness. "Along the Lohe flow" really means along the tangent line. | PASS (kernel) · **P1-B**, P2-4 |
| 7 | `nematicInsert_zero_anchor_drift` | math | ✓ Definitional; holds for any `update_q`. | Trivially true. | Accurate; HB(iii) discloses it. Duplicates upstream nodes. | PASS · P2-5 |
| 8 | `barycentric_mean_pull_misclassification_vs_debiased_witness` | math | ✓ m=(17/25, 16/25), att=(61/125, 48/125), ⟨att,c₁⟩=61/125 < 75/125=⟨att,c₂⟩. ⟨g,c₁⟩−⟨g,c₂⟩ = (30γ−14)/125 and ⟨g,c₁⟩ = (61−85γ)/125 give the band exactly. At γ=3/5, g=(2/25)c₁. | Non-vacuous. | Six places claim a "unique minimizer"; uniqueness is not exported. Also γ_nem = 0 throughout. | PASS (kernel) · **P1-C**, P2-6 |
| 9 | `heteroscedastic_probe_identifies_of_margin_pos` | math | ✓ Sufficiency is the triangle inequality. The converse picks obs = p₁+t(p₂−p₁) with t ∈ (½, 1] and tΔ < η. | Sufficiency needs Δ ≤ separation. The converse needs Δ = separation and Δ>0. | The NodeMeta title drops the converse's Δ = separation hypothesis, so the title is false as written. | PASS (kernel) · **P1-D** |
| 10 | `raw_delta_fails_while_margin_opt_succeeds_witness` | math | ✓ Margins are −2 and 1. obs=(3,0) gives distances 3 and 1. | — | Accurate. | PASS |
| 11 | `max_identMargin_dominates_pool` | math | ✓ `exists_max_image`, then #9's sufficiency. | `hM` and `hsep` are both used. | "Dominance" is dominance of certified lower bounds (`hsep` is ≤). | PASS · P2-7 |
| 12 | `additive_superposition_conjunctive_obstruction` | math | ✓ z_pp+z_nn = z_pn+z_np, and the pair score is additive. | Holds for any embeddings. | The two "orientation" clauses are equivalent under (w,b) ↦ (−w,−b). | PASS · P2-8 |
| 13 | `bilinear_binding_strictly_separates_conjunction` | math | ✓ score(u,v) = ⟨du, u−ū⟩·⟨dv, v−v̄⟩, giving ±¼‖du‖²‖dv‖². The antipodal case gives ±‖u₊‖²‖v₊‖². | `hu` and `hv` are needed for (a) and (b); (c) uses neither. | (c) reads the label directly. The margin is an unnormalized score. | PASS · P2-8 |
| 14 | `module15_nonvacuity_witness` | rooted | ✓ All constants re-derived: g=(12/25, −9/25, ½, 0), L=(0, 9/25, −½, 0), ‖L‖² = 81/625 + ¼ = 949/2500. | The Part 1 instance is exactly the forced collapse (`step_c` is constant). | Part 4 exports 2 of the 4 scores. The (u,v)-pair inseparability is claimed but absent. #13 is never instantiated. | PASS (kernel) · **P1-A**, **P1-E**, P2-9, P2-11 |

---

## 2. Root-Flag & Registry Audit

**Registry hygiene: clean.**
- 14 `NodeMeta` definitions, 14 `#print axioms` lines and 14 registry rows match one-to-one. The node count delta is +14.
- Every row has `kind: proven`, `sorry: false` and the standard axiom basis.
- The registry titles match the in-file titles. None contains `"` or `\`, so the YAML is safe.
- Sort position is correct ("LivingMind" < "LongContext").
- `imports: []` is correct for all 14: no node takes an external result as a hypothesis.

**Gate behaviour.** Both `.rooted` nodes reach `Foundation.Rung0.loheRHS` directly in their statement type, through `let L := loheRHS …`. That object is in `spineRootedObjects`, so the gate passes for a real reason, not through some incidental chain of definitions. None of the 12 `.mathematics` nodes mentions a spine object. I checked `nematicInsertEnergy/Drive/Field`, `tangProj`, `sphereRetract`, `frozenBathStep`, `nematicCov`, `meanVec`, `nematicCrowdingEnergy`, `participationRatio`, `identMargin`, `outerBind`, `frobDot` and `relChain/applyChain`. So no node that could be rooted is under-flagged.

**Reviewer verdict on the flags:**

| Node | Flag | Reviewer call |
|---|---|---|
| 6 (weld) | `.rooted` | Meets the letter of `Meta`: the stated object is `loheRHS`. But the substance is the operator identity alone. Disclosure required → **P1-B** |
| 14 (witness) | `.rooted` | Earned only by its Part 2 conjunct, which just re-instantiates #6. It inflates the rooted count → P2-9 |
| 7 | `.mathematics` | Acceptable: the statement is generic over every `update_q`. `.scaffold` would be defensible for a memory-insertion mechanism. |
| 9–11 | `.mathematics` | Acceptable: pure metric geometry. `.controller` (a probe-selection rule) is arguable. |
| 1–5, 8, 12, 13 | `.mathematics` | Honest. |

**Unregistered helpers.** `nematicInsertField_eq_nematicTangentialForce` is disclosed in the header. `linear_sphere_energy_unique_min` carries exactly the uniqueness that #8 drops (P1-C).

---

## 3. Detailed Findings

### P0: none

I specifically checked:
- the sign chain drive = −∇E → F = −grad_S E → `loheRHS z (∇E)` = −grad_S E (descent, consistent with BridgeLohe's "MINUS the constrained gradient");
- the quadratic-term factor (γ/2)·2t;
- the (1/N)•Σ versus Σ/N conventions, including the N=0 junk values;
- the geometric-series telescoping;
- the converse's choice of t;
- every rational constant in #8, #10 and #14.

None is wrong.

### P1-A: `contractive_multihop_uniform_horizon` is nearly vacuous as a retrieval law
(Also affects #14 Part 1, the "SUBSPACE" in #1's title, and #4's framing.)

The hypotheses force everything onto one concept. Let R := ε/(1−κ), and assume `Rel` and `C` are nonempty and B := sup_c ‖z c‖ < ∞ (automatic when C is finite). Then:

1. **The R-ball is invariant.** If ‖z c‖ ≤ R, then ‖z(step r c)‖ ≤ κR + ε = R (from `hLip` and `h1`).
2. **The R-ball holds at most one concept.** Its diameter is 2R < δ (from `hhor` and `hsep`).
3. **Deep chains collapse.** Any depth-L target satisfies ‖z t‖ ≤ κᴸB + R. Pick L₀ with 2(κ^{L₀}B + R) < δ. Then every chain of depth ≥ L₀, from any start and along any relation word, returns the same concept c*. That concept has ‖z c*‖ ≤ R and is fixed by every relation: step r c* = c* for all r.
4. **On the unit sphere the hypotheses are inconsistent.** With unit-norm embeddings and \|C\| ≥ 2: δ ≤ 2 gives ε < 1−κ, so 1 = ‖z(step r c)‖ ≤ κ + ε < 1.

So on any bounded embedding set, including the unit sphere that Part 2 works on, the "infinite-horizon retrieval law" says only that every long chain lands on one universal fixed concept. A non-trivial instance needs start embeddings whose norms grow like κ⁻ᴸ.

The witness shows this exactly:
- `step_c := fun _ _ => 0` is a constant map, and z_c 0 = 0 is c*.
- The actual depth-100 error is 10·4⁻¹⁰⁰, while the stated bound is 10/3.
- Its docstring says "orthogonal linear error 100·5/2 = 250 would be 50× past the horizon". That presents an upper bound as an actual error. With P = I the witness's own `h1` fails at c=1 (‖z₁−z₀‖ = 10 > 5/2), so there is no orthogonal comparison case at all.

Finally, the only "subspace" contraction in the module is #4's projection. It is 1-Lipschitz globally (κ = 1), so it falls outside #3's κ < 1 hypothesis. The "Contractive Subspace" framing of Part 1 is never connected to the horizon law.

**Required fixes:**
- (a) Retitle #3 as a uniform error bound: e.g. "CONTRACTIVE MULTI-HOP UNIFORM ERROR BOUND & NN MARGIN (global κ<1; on bounded embeddings deep chains collapse to one fixed concept)". Matching edits go in the docstring and the Part 1 header bullet.
- (b) Add **HB (vii)** stating items 1–4 above.
- (c) Delete the "250 / 50×" sentence from #14's docstring. Change "depth-100 infinite-horizon retrieval" in #14's title to "depth-100 contraction to the fixed concept".
- (d) Remove "SUBSPACE" from #1's title and the Part 1 heading.

**Strongly recommended:** prove the collapse in Lean as a `.mathematics` corollary, so that HB (vii) is checked rather than asserted:

```lean
theorem contractive_horizon_collapse … (hB : ∀ c, euclidNorm (z c) ≤ B) [Nonempty Rel] [Nonempty C] :
    ∃ c_star : C, euclidNorm (z c_star) ≤ ε / (1 - κ) ∧ (∀ r, step r c_star = c_star) ∧
    ∃ L₀ : ℕ, ∀ (w : List Rel) (c : C), L₀ ≤ w.length → applyChain step w c = c_star
theorem contractive_horizon_unit_sphere_inconsistent … (hunit : ∀ c, euclidNorm (z c) = 1)
    (r : Rel) (c₁ c₂ : C) (hne : c₁ ≠ c₂) : False
```

Future work, not required: the law the "subspace" wording points to. Split the error recursion e_{k+1} = P e_k + η_k over a P-invariant decomposition S ⊕ N with P|_S isometric and ‖P|_N‖ ≤ κ < 1. That gives ‖e_L‖ ≤ Lε_S + ε_N/(1−κ), which is uniform in depth when ε_S = 0, and avoids the collapse.

### P1-B: the "spine weld" roots the projection operator, not the insertion law; the header claims a bridge for all four parts

- **What the weld actually uses.** #6's spine content is `loheRHS_eq_loheVelocity`, which holds for every drive g. The weld applies it to g = `quatInsertGrad`. The ambient gradient of any energy on S³ would weld the same way. No lemma identifies E or `quatInsertGrad` with a spine energy or drive; none is cited or used. The quadratic term (γ_nem/2)⟨z, Cz⟩ is invariant under z ↦ −z (nematic), unlike the polar bond energies on the spine list.
- **Coupling sign.** The descent drive is att − Σⱼ[(γ_nem⟪z,aⱼ⟫ + γ_mean)/N]·aⱼ, so the effective anchor coupling is Kⱼ = −(γ_nem⟪z,aⱼ⟫ + γ_mean)/N. In the witness (γ_nem = γ_mean = 1, ⟪q1, q1I⟫ = 3/5) that gives **K = (−4/5, −1/2): repulsive**. The spine `Coupling` type requires K ≥ 0, and the upstream `quatGramCouplingNN` requires `hnn`. HB(iv) says the weld "matches" `quat_nematic_force_eq_loheRHS`, which skips over this difference.
- **Header overreach.** The header says the module "formalizes the four quantitative geometric laws connecting Living Mind oscillator/nematic dynamics … with Zero-NN / Z_math". Parts 1, 3 and 4 mention no Living Mind or substrate object, and they are correctly flagged `.mathematics`.

**Required fixes.** Keep `.rooted` on #6, since it meets the letter of `Meta`, but:
- (a) Retitle to "LOHE-OPERATOR WELD (S³ ⊂ ℍ): quatToR4 (loheRHS z (quatInsertGrad …)) = nematicInsertField …; spine content is the identity loheRHS_eq_loheVelocity (valid for any drive); the insertion drive is not identified with a spine drive".
- (b) Rewrite HB(iv) to state the coupling formula above and that it is negative (outside `Coupling`) whenever γ_nem, γ_mean ≥ 0 and overlaps are non-negative.
- (c) Replace the header sentence: Part 2's weld is the module's only contact with the spine; Parts 1, 3 and 4 are general mathematics motivated by Z_math questions.

### P1-C: #8 claims a "unique minimizer" in six places but exports only minimality

"Unique" appears in the header (i)/(ii), the docstring (i)/(ii), and two inline statement comments. The statement exports only `E(z*) ≤ E(z)`. Uniqueness carries the argument: if the set of minimizers were not a single point, it could contain a correctly classified point, and the "misclassifies" conclusion would not follow.

The helper already proves uniqueness. **Required fix:** add, for both z_naive and z_deb:

```lean
(∀ z : Fin 2 → ℝ, euclidNorm z = 1 →
  nematicInsertEnergy att C_anc m_anc 0 0 z = nematicInsertEnergy att C_anc m_anc 0 0 z_naive → z = z_naive)
-- proof: rw [hE, hE] at h; exact ((hmin_naive.2 z hz).2).mp h   (same with hmin_deb)
```

The alternative is to delete "unique" from all six places.

### P1-D: #9's NodeMeta title drops a hypothesis the converse needs, so the title is false as written

The title reads: "conversely identMargin Δ η a < 0 (with 0 < Δ a) always admits a strictly misclassifying … observation". The kernel converse also requires ‖pred₁ a − pred₂ a‖ = Δ a.

Counterexample to the title as written: let Δ a = 1 be only a lower bound, with true separation 100 and η a = 1. Then identMargin = −1 < 0, yet every observation in the η-ball is at least 99 from pred₂. The header and docstring state the converse correctly; only the title is wrong.

**Required fix:** change the title's parenthetical to "(with ‖pred₁ a − pred₂ a‖ = Δ a > 0)".

### P1-E: the non-vacuity witness omits items it claims

- **Part 4 separation.** It claims an "exact outerBind linear separation with margin 4", but exports only (u₊,v₊) ↦ 4 and (u₊,v₋) ↦ −4. The diagonal pairs (u₋,v₋) ↦ 4 and (u₋,v₊) ↦ −4 are missing, and the XOR obstruction is precisely about those diagonal pairs. Checking 2 of 4 states does not witness a separation.
- **Pair inseparability.** The docstring claims "linear inseparability on (u, v) / u + v". Only the u+v clause (`hobs.2.2.1`) is exported; the (u,v)-pair clause (`hobs.2.2.2.2.1`) is not.
- **#13 is never instantiated**, despite the "ALL PARTS 1–4" title.

**Required fix:** instantiate `bilinear_binding_strictly_separates_conjunction u_p u_n v_p v_n hu hv` and export its part (a). Here ū = v̄ = 0, so the readout is exactly the witness's W, with M = ¼·4·4 = 4. Alternatively, add the two missing scores. In either case also add `hobs.2.2.2.2.1`.

### P2 (non-blocking)

1. **#1 title wording.** It holds for any κ ≥ 0, including expansive κ; the word "contractive" over-narrows it. Add the κ=1 specialisation (≤ w.length·ε) as a one-line conjunct if "generalizing L·ε" stays in the title.
2. **HB(ii) is incomplete.** #2's sharp instance is never in #3's separated regime when κ < 1. #3's bound is not shown sharp under `hsep`.
3. **#5.** Change "matches −d/dt E(z+tv)" to "⟨F, v⟩ = −d/dt E(z+tv)|₀". Export the internal all-v ambient derivative `hderiv_any`; it backs the "ambient gradient" docstrings of `nematicInsertDrive` and `quatInsertGrad`.
4. **#6 docstring item 4.** "Along the Lohe flow" should read "along the tangent (Euler) line t ↦ z + tL". The "≤ 0" it mentions is not exported.
5. **#7 adds little.** It combines upstream `frozen_bath_zero_anchor_drift` and `frozen_bath_retracted_query_persistence` and holds for any update rule; nothing in it is specific to the nematic insertion. Demote it to a lemma, or mark its title "(structural, inherited)".
6. **#8 framing.**
   - γ_nem = 0 throughout, so the nematic term plays no role in the reversal, while the Part 2 heading reads "Nematic Online Insertion vs. Barycentric".
   - Exact recovery at γ_mean = ⟨c₁, c₂⟩ is a cancellation specific to this one instance, and it presupposes knowing the cluster correlation.
   - The band is in fact sharp (both linear forms change sign exactly at 7/15 and 61/85), but only the sufficient direction is exported.
   - Case (iii) does not export that z_orth is the minimizer.
7. **Part 3 naming.** #11's dominance is dominance of certificates, so `_dominates_pool` overstates it. #9's name `_of_margin_pos` hides that it also contains the converse.
8. **Part 4.**
   - In #12, the two "orientation" clauses are equivalent under negation of (w,b), so "either orientation" adds nothing. The other half-strict pattern (≥ 0 vs < 0) is not stated, though clause 2 implies it.
   - In #13, "exact margin" is an unnormalized readout score.
   - #13(c) reads the label directly, and the NodeMeta title advertises it without HB(vi)'s caveat.
9. **Metadata.**
   - The `paper` fields are prose, not document paths.
   - Titles that cite Z_math, EAR, E2, E5b or E7a should say "motivated by", since no correspondence is a hypothesis.
   - #14's `.rooted` flag rests on a single conjunct. Downgrade it to `.mathematics`, or split the Part 2 conjunct into its own rooted witness.
10. **Citation with no receipt.** HB(iv) names `UnifiedManifold.quat_nematic_force_eq_loheRHS`. The file never references it by name, and it is not in the pasted excerpt. Add a name-literal reference or a `#check`. If it does not exist, this becomes a P1 (a false citation).
11. **Witness polish.**
    - The title says all three drive terms are nonzero, but `att ≠ 0` is not exported.
    - A nonzero ambient term is not the same as a nonzero contribution to L. Exporting the tangent parts at q1 — (0,1,0,0), (0, 6/25, 0, 0), (0, 2/5, ½, 0) — would show all three terms actually contribute to L.
    - Part 3's "uniquely maximizes" is not re-exported (node #10 backs it).

---

## 4. HARD BOUNDARY Audit & Final Verdict

| Item | Status | Note |
|---|---|---|
| (i) deterministic / no data or statistics | ✓ accurate | |
| (ii) sharpness uses unrestricted norms | △ incomplete | Must also say the sharp instance is outside #3's separated regime (P2-2). |
| (iii) structural frozen-bath invariance | ✓ accurate | |
| (iv) n = 4 rooting to `loheRHS` | ✗ overstated | It roots the operator, not the insertion field; the coupling sign is glossed; the cited theorem has no receipt (P1-B, P2-10). |
| (v) worst-case ℓ² noise balls, 2 hypotheses | ✓ accurate | |
| (vi) the s₁s₂ channel encodes the label | ✓ accurate | Not echoed in #13's title (P2-8). |
| **missing** (vii) horizon collapse | ✗ | Required (P1-A). |
| **missing** Parts 1/3/4 contain no Living Mind object | ✗ | Required (P1-B). |
| **missing** γ_nem = 0 in the #8 reversal | △ | Recommended (P2-6). |

**Final verdict: CONDITIONAL PASS (0 P0, 5 P1, 11 P2).** The kernel content is sound, and the registry and gate hygiene are clean. Clearing the following earns an **UNCONDITIONAL PASS**:

- [ ] **P1-A:** retitle #3, add HB (vii), and fix #14's Part 1 docstring and title. Ideally, also prove the collapse corollary in Lean.
- [ ] **P1-B:** retitle #6, rewrite HB(iv) with the coupling formula and its sign, and fix the header's "four laws connecting Living Mind dynamics" sentence.
- [ ] **P1-C:** export uniqueness for z_naive and z_deb (or remove "unique" six times).
- [ ] **P1-D:** add "‖pred₁ a − pred₂ a‖ = Δ a" to #9's title.
- [ ] **P1-E:** export all four conjunctive scores (via #13(a)) and the (u,v)-pair inseparability clause in #14.

I didn't have `OPUS_REVIEW_MODULE14` or a Lean toolchain in this session, so I followed the section structure you specified and did not re-run the build.
