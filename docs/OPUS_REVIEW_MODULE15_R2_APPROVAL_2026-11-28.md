# Module 15 v2: Opus Round-2 Adversarial Audit

**Verdict: CONDITIONAL PASS (0 P0, 1 P1, 8 P2)**

All 16 kernel statements are true as stated. I re-derived both new Part-1 theorems by hand, plus every constant in the new S² witness and the updated Part-2 witness. None of it is unsound.

All five Round-1 P1s are closed. One new P1 blocks an unconditional pass. The last sentence of HB (vii) says that non-collapsing infinite-horizon retrieval *requires* a subspace-split contraction. No theorem proves that it is necessary, and a simple counterexample shows it is false (P1-F below). The fix is to rewrite that one sentence.

**What I worked from.** I had the pasted source and your receipts. This session has no Lean toolchain, shell or file access. So I did not re-run the build or read `OPUS_REVIEW_MODULE14_R2_APPROVAL_2026-11-27.md`; I followed the five-section structure you specified. I took the receipts as given: 16 declarations, `[propext, Classical.choice, Quot.sound]`, node count 2192 → 2208.

---

## 1. Round-1 P1 items → Round-2 disposition

| Item | What Round 1 required | What I checked in v2 | Status |
|---|---|---|---|
| **P1-A** horizon law near-vacuous | (a) retitle #3; (b) add HB (vii); (c) fix #14's docstring and title; (d) drop "SUBSPACE" from #1. Strongly recommended: prove the collapse in Lean. | (a) The title now says "GLOBAL CONTRACTIVE … UNIFORM ERROR BOUND & NN MARGIN" and points to 1d. (b) HB (vii) is added, and its content is now proven as 1d. (c) The "250 / 50×" sentence is gone; the title says "depth-100 contraction to fixed concept 0". (d) #1 now reads "LIPSCHITZ … (κ ≥ 0)". The Part 1 heading's "Subspace-Split Retrieval" is now backed by 1e. Both the recommended corollary (1d) and the future-work split law (1e) are formalized. | **CLOSED** |
| **P1-B** weld overreach | (a) retitle #6; (b) put the coupling formula and its sign in HB (iv); (c) fix the header's scope sentence. | (a) The title discloses that the weld uses only the generic `loheRHS_eq_loheVelocity` and does not identify a Coupling drive. (b) I re-derived K_j = −(γ_nem⟪z,a_j⟫ + γ_mean)/N; the witness gives K = (−(3/5+1)/2, −1/2) = (−4/5, −1/2) ✓. (c) The header now has a "Scope of spine contact" paragraph, and HB (viii) is added. The unreceipted `quat_nematic_force_eq_loheRHS` citation is gone (P2-10). | **CLOSED** |
| **P1-C** "unique" not exported | Export uniqueness for z_naive and z_deb. | Uniqueness is now exported for z_naive, for z_deb at every γ_mean in the band, and also for z_orth. Each proof goes through `linear_sphere_energy_unique_min` (the Cauchy–Schwarz equality case). The `rw [hE, hE]` then `.2.mp` route is correct. Every remaining "unique" in #8 is backed. | **CLOSED** |
| **P1-D** #9 title false | Add "‖pred₁ a − pred₂ a‖ = Δ a" to the converse in the title. | The title now reads "(with ‖pred₁ a − pred₂ a‖ = Δ a > 0)", which matches the kernel converse exactly. | **CLOSED** |
| **P1-E** witness omissions | Export all four scores and the (u,v) pair inseparability; instantiate #13. | #12 has six conjuncts. `hobs.2.2.1` is the u+v clause and `hobs.2.2.2.2.1` is the pair clause; both indices are correct. #13(a) is now instantiated. Since ū = v̄ = 0, we get w_u = w_v = b = 0 and score = ⟨du,u⟩⟨dv,v⟩ = (±2)(±2). That gives +4, +4, −4, −4, and M = ¼·4·4 = 4 ✓. | **CLOSED** |

---

## 2. Audit of the new Part 1 theorems and the updated witness

### 2.1 `contractive_horizon_collapse_and_unit_sphere_no_go` (1d): PASS (notes N-1, N-4)

**Part (a), re-derived step by step:**

1. One step: ‖z(step r c)‖ ≤ ‖z(step r c) − P z c‖ + ‖P z c‖ ≤ ε + κ‖z c‖ ✓
2. A chain of length L: ‖z(applyChain w c)‖ ≤ κᴸ‖z c‖ + R. This follows by induction using κR + ε = R. The empty-chain case needs R ≥ 0, which comes from `hε` ✓.
3. The open δ/2-ball holds at most one concept, by `hsep` and the triangle inequality ✓.
4. L₀ exists because κᴸ → 0. The case B = 0 is handled separately; otherwise use η = (δ/2 − R)/B > 0 ✓.
5. Define c* := applyChain (replicate L₀ r₀) c₀.
   - Every chain of depth ≥ L₀ lands in the δ/2-ball, so it lands on c*.
   - c* is fixed: step r c* is, by definition, the length-(L₀+1) chain `r :: replicate L₀ r₀` from c₀, so it also equals c* ✓.
6. ‖z c*‖ ≤ R, by contradiction. c* is reached from c₀ at every depth M ≥ L₀, so ‖z c*‖ ≤ κᴹB + R for every such M. Letting M → ∞ (via M = max L₀ N) gives the bound ✓. This is the delicate step, and it is correct.
7. R-ball uniqueness follows from R < δ/2 and step 3 ✓.

**Part (b), re-derived:** δ ≤ ‖z c₁‖ + ‖z c₂‖ = 2, so R < 1, so ε < 1 − κ, so 1 = ‖z(step r c₁)‖ ≤ κ + ε < 1 ✓.

**Every hypothesis is needed:**
- `hκ1` makes 1 − κ > 0.
- `hε` makes R ≥ 0.
- `Nonempty Rel` is needed for c* to exist: with Rel = ∅, no c* with ‖z c*‖ ≤ R is guaranteed.
- `Nonempty C` gives B ≥ 0.

**Non-vacuity.** The hypothesis set is exactly 1c's, and witness Part 1(a) discharges it for `z_c`. On that instance c* = 0 (‖z_c 0‖ = 0 ≤ 10/3) and L₀ = 1. The statement matches my Round-1 sketch and adds one conjunct (uniqueness within the R-ball).

### 2.2 `subspace_split_contractive_multihop_bound` (1e): PASS (note N-2)

**Re-derived:**
- **Orthogonality.** Π_⊥ᵀΠ = (1 − Π)Π = Π − Π² = 0, so ⟨Πv, Π_⊥v⟩ = 0. That gives the exact Pythagorean split ✓.
- **Commutation** with P r carries over to Π_⊥ ✓.
- **Error recursion per component.** Π e_{k+1} = P_r(Π e_k) + Π η_k, where η_k is the one-hop residual. The `prev − tgt` split in the proof is exactly this. Then:
  - ‖Πe_L‖ ≤ Lε_S. No sign condition on ε_S is needed; the empty-chain case is 0 ≤ 0·ε_S.
  - ‖Π_⊥e_L‖ ≤ ε_N Σκʲ ≤ ε_N/(1−κ). This uses κ ≥ 0 and ε_N ≥ 0 ✓.
- **Combined bound** by the triangle inequality on e = Πe + Π_⊥e. **Retrieval** at ε_S = 0 follows by the same triangle argument as 1c, in both operator order and left-to-right order ✓.

**Structural checks:**
- **No collapse is forced.** With ε_S = 0, deep targets have nuisance parts of size ≤ κᴸB + R_N. So distinct deep targets must differ mainly in their signal parts. Signal is transported exactly by the non-expansive map P_r restricted to S, and nothing pushes it to a single point. The Round-1 failure mode does not come back, and the witness confirms this.
- **But non-collapse is not a conclusion of the theorem.** At Π = 0 the S-hypotheses become trivial (with ε_S = 0) and the N-hypotheses become 1c's `hLip` and `h1`. So 1e contains 1c as a special case and, at Π = 0, inherits 1d's collapse. At Π = 1 it reduces to the κ = 1 case of 1a. Non-collapse comes from a nonzero S that carries exact transport, and only the witness shows it → **N-2**.
- *Optional:* the Pythagorean conjunct already exported gives the tighter bound ‖e‖ ≤ √((Lε_S)² + R_N²).

### 2.3 Updated `module15_nonvacuity_witness`: PASS (notes N-3, N-5)

**Part 1(b), the S² split witness:**
- **Unit norms.** ‖z_k‖² = 144/169 + 25/169 = 1 ✓
- **The maps.** P_s v = (−v₁, v₀, v₂/2) and Π = diag(1,1,0).
  - P_sΠ = ΠP_s ✓
  - On S, P_s is an isometry, so `hS_lip` holds with equality.
  - On N it is exactly ½ ✓
- **One-hop errors.** P_s z_k − z_{k+1} = (0, 0, 5/26 − 10/26) for k = 0,1,2,3, including the wrap 3 → 0. So ε_S = 0 and ε_N = 5/26 ✓
- **Horizon condition.** R_N = (5/26)/(1/2) = 5/13, and 5/13 < 3/5 = δ/2 because 25 < 39 ✓
- **Separation.** Adjacent chord² = 288/169 ≈ 1.704 ≥ 1.44 = (6/5)², and opposite chord² = 576/169. The true minimum distance is 12√2/13 ≈ 1.305 ✓
- **Margin.** 6/5 − 10/13 = 28/65 ✓
- **Cycling.** The statement type-checks against the `Fin 4` codomain of `applyChain`, so `Fin.ofNat 4 L` is the `[NeZero n]` form, i.e. L mod 4. With Rel = Unit every chain w is `replicate |w| ()`, so the cycling conjunct covers every chain from 0.
- **Why this witness is decisive.** Depths L and L+1 from 0 land on different concepts for every L, which directly contradicts 1d(a)'s conclusion. The embeddings are unit vectors, so this is exactly where 1d(b) rules out global κ < 1. The global Lipschitz constant of P_s is 1, so 1a alone would only give L·5/26. This is the right witness.

**Part 1(a)** is now labelled honestly. **Part 1(c)** is correct with η = 1. The index `hproj.2.2.2.2.2.2.2.1` is the P(s+noise) − s clause ✓.

**Part 2:**
- **Tangent parts at q1.** These are (0,1,0,0), (0,6/25,0,0) and (0,2/5,1/2,0).
- **L.** L = att_T − nem_T − mean_T = (0, 1 − 6/25 − 10/25, −1/2, 0) = (0, 9/25, −1/2, 0) ✓, so all three terms really do contribute to L (P2-11 closed).
- **‖L‖².** 324/2500 + 625/2500 = 949/2500 ✓
- **Bias reversal.** γ_mean = 1/2 lies in (7/15, 61/85) ✓
- **Projection indices:**
  - into #8: the 8th conjunct is the naive misclassification and the 9th is the band ✓
  - into 2c: `.2.2.2.2.2.2` is persistence ✓
  - into the weld: `hmain.2.2.2.2.1` is now the tangent-line derivative. It shifted correctly after `hderiv_any` was inserted ✓

**Parts 3 and 4:** correct.

### 2.4 New finding P1-F: HB (vii) states an unproven, false necessity claim

HB (vii) is headed "(proved in `contractive_horizon_collapse_and_unit_sphere_no_go`)" and ends:

> "Non-collapsing infinite-horizon retrieval on bounded/unit-sphere embeddings **requires** a subspace-split contraction (… non-expansive signal S with ε_S = 0 plus contractive nuisance fiber N)."

No theorem in the module is a necessity statement. 1e shows the split is *sufficient*. Under the natural reading the claim is also false.

**Counterexample (S¹ ⊂ ℝ², inside the module's own framework):**
- **Setup.** P = rotation by 90° (an orthogonal linear map), C = Fin 4, step k = k+1. Let z_k be the unit vector at angle kπ/2 + θ_k, with θ = (0, 1/10, 0, 1/10).
- **One-hop error** is ‖Pz_k − z_{k+1}‖ = 2 sin(1/20) ≈ 0.1 > 0.
- **Error at depth L from c** is 2|sin((θ_c − θ_{c+L})/2)| ≤ 0.1, for every L.
- **Retrieval.** The minimum chord between distinct concepts is 2 sin((π/2 − 1/10)/2) ≈ 1.34. So nearest-neighbour retrieval holds at every depth with margin ≈ 1.14, and the chains cycle forever.
- **No split certifies it.** A 90° rotation has no invariant line, so the only orthogonal projectors that commute with it are Π ∈ {0, I}.
  - Π = I gives ε_S > 0, so the 1e bound grows like Lε_S.
  - Π = 0 needs κ < 1 on all of ℝ², but P is an isometry.

So the retrieval is unit-sphere, non-collapsing and infinite-horizon, with no contraction anywhere and no subspace split. The opening "(proved in …)" makes the sentence look kernel-backed. That is exactly the "round up" HB is meant to prevent, and it meets the Round-1 P1 bar: the text claims more than the kernel exports.

Even read charitably, as "within this module's uniform-(κ, ε) certificate class", it is still unproven, because no theorem quantifies over certificate classes.

**Required fix (text only).** Replace the sentence with something like:

> "Escaping the collapse on bounded/unit-sphere embeddings is *achieved* (no necessity is claimed) by a subspace-split contraction (`subspace_split_contractive_multihop_bound`, ε_S = 0, Π ≠ 0), witnessed in `module15_nonvacuity_witness`. Other mechanisms exist outside this module's certificates, e.g. an exact isometry with periodic per-hop offsets."

---

## 3. P2 disposition & HARD BOUNDARY audit

### 3.1 Round-1 P2 items

| # | Disposition |
|---|---|
| P2-1 | **Resolved.** The title now says "κ ≥ 0, Lipschitz", and the κ = 1 case (≤ L·ε) is exported as conjunct (c). The `contractive_` declaration name is acceptable. |
| P2-2 | **Resolved.** HB (ii), and the 1b title and docstring, say the sharp instance is outside `hsep` for κ < 1. I checked the ε = 0 and κ = 0 edge cases too; both also violate `hsep`. |
| P2-3 | **Resolved.** `hderiv_any` is exported, and the "⟨F,v⟩ = −d/dt E(z+tv)\|₀" wording is fixed. |
| P2-4 | **Resolved.** The wording now says "tangent-line", and `-‖L‖² ≤ 0` is exported. |
| P2-5 | **Resolved by disclosure.** The title now reads "(structural, inherited …)". |
| P2-6 | **Mostly resolved.** γ_nem = 0 is now in the title and HB (ix). The cancellation at γ = ⟨c₁,c₂⟩ is disclosed. z_orth is exported as a unique minimizer. **Open:** only the sufficient direction of the band is exported. Also, "positive-alignment band" is really the overlap of two conditions: alignment (γ < 61/85) and correct classification (γ > 7/15). |
| P2-7 | **Closed as accepted.** The titles now carry the precise "certified-margin" claim. Renaming the declarations would churn the registry. |
| P2-8 | **Partial.** #13's title now carries the caveats and the word "unnormalized". **Open:** #12's two clauses are still equivalent under (w,b) ↦ (−w,−b). The orientation where the off-diagonal pairs are the strict class is still unstated, though it follows in one line from the exported `hscore`. |
| P2-9 | **Partial.** The `paper` fields are now file paths, and the titles now say "motivated by". **Open:** #14 is still `.rooted` on one conjunct, and its title cites "E2" without "motivated by" (HB (i) does cover it). |
| P2-10 | **Resolved.** The citation was removed. |
| P2-11 | **Resolved.** `qI ≠ 0`, the three tangent parts and the strict Part-3 ordering are exported. |

### 3.2 New P2 items (non-blocking)

- **N-1.** The 1d title and HB (vii) leave out `Nonempty Rel` (and `Nonempty C` for part (a)). With Rel = ∅, `hLip` and `h1` are vacuous, so e.g. z = ±e₁, κ = ε = 0, δ = 2 satisfies all the hypotheses. Then "unit-sphere with |C| ≥ 2 is inconsistent" is false as titled.
  - **Why only P2:** the counterexample needs a system with no relations at all, so there is no transport to speak of. The docstring and header (b) state `r : Rel` correctly.
  - **Recommendation:** fold this into the P1-F edit.
- **N-2.** The 1e title and header say "non-collapsing" as if that were a conclusion. The kernel only shows the bound does not force collapse: at Π = 0 the theorem *is* 1c and inherits 1d. Suggested wording: "admits non-collapsing chains when S ≠ 0 carries exact transport (witnessed); Π = 0 recovers 1c."
- **N-3.** The header says the witness "(instantiates all headline mechanisms)". That is literally false for 1b and 1d, and Part 1(a)'s "contraction to fixed concept 0" is not an exported conjunct; it is only visible from `step_c := fun _ _ => 0`.
  - Non-vacuity is not at stake: 1d's hypotheses are 1c's, which the witness discharges, and 1b is a witness itself.
  - **Fix:** instantiate 1d(a) on `z_c` (giving c* = 0) and export `applyChain step_c w100 1 = 0`, or drop the parenthetical.
- **N-4.** 1d's "UNIQUE fixed concept" is exported as uniqueness *within the R-ball*. Uniqueness among all fixed concepts follows in one line (any fixed c equals applyChain (replicate L₀ r₀) c = c*), and so does invariance of the R-ball. Either export it or reword.
- **N-5.** The witness docstring states δ = 6/5, but `hzs_sep` is internal. Only the separation ≥ 28/65 implied by the retrieval clause at w = [] is exported.

*Optional suggestions, not counted:*
- 1f is literally a one-step instance of 1e (P = Π = diag(1,0), κ = 0, ε_S = ε_N = 0). Instantiating it would link the "projection beats isometry" story to the split law formally.
- The Pythagorean form of 1e's combined bound (§2.2).

### 3.3 HARD BOUNDARY audit

| Item | Status | Note |
|---|---|---|
| (i) deterministic; references are motivation only | ✓ | |
| (ii) sharp instance violates `hsep` for κ < 1 | ✓ | Now complete. |
| (iii) structural frozen-bath invariance | ✓ | |
| (iv) weld scope, coupling formula, sign | ✓ | K formula and the witness values (−4/5, −1/2) re-derived. |
| (v) worst-case ℓ² balls, 2 hypotheses | ✓ | |
| (vi) s₁s₂ channel encodes the label; scores unnormalized | ✓ | Now echoed in #13's title. |
| (vii) global-contraction collapse | ✗ **P1-F**, △ N-1 | The collapse and no-go content is proven. The last sentence's necessity claim is not, and is false. The title also omits nonempty Rel. |
| (viii) Parts 1, 3, 4 contain no spine object | ✓ | The gate agrees: 1d and 1e mention no spine object. |
| (ix) γ_nem = 0; correlation-matched recovery | ✓ | |

---

## 4. Compiler, `#print axioms` and `gen_views` receipts

What the receipts show:

- **Axioms.** There are 16 `#print axioms` lines, contiguous at lines 2562–2577, one per `NodeMeta`. Each reports `[propext, Classical.choice, Quot.sound]`.
- **Registry diff.** Exactly 16 additions, each with `kind: proven`, `sorry: false`, the standard axiom basis and `imports: []`. That last field is correct: 1d and 1e take no external result as a hypothesis. The count is 2192 + 16 = 2208, matching `gen_views`.
- **Titles.** All 16 registry titles match their in-file `NodeMeta` titles exactly. None contains `"` or `\`.
- **Sort order.** The rows are correctly ordered: `contractive_horizon` < `contractive_multihop`; `…bound_sharp` < `…error_bound`; `nematicInsertField` < `nematicInsert_…` ('F' < '_'); `max` < `module15`; and `LivingMind` < `LongContext`.
- **Root flags.** 2 nodes are `.rooted` (the weld and #14) and 14 are `.mathematics`, matching the `NodeMeta` definitions.
  - Both rooted nodes still reach `Foundation.Rung0.loheRHS` directly through `let L := loheRHS …`.
  - The new nodes 1d and 1e reference no spine object, so `.mathematics` is correct and nothing is under-flagged.
- **Build.** The build and `gen_views` lines report success. I could not re-run them in this session.

## Final verdict: **CONDITIONAL PASS (0 P0, 1 P1, 8 P2)**

The kernel content is sound, and the two new theorems are real, correctly proven laws. The S² witness is exactly the right non-collapse demonstration: unit-norm, cycling, and globally only 1-Lipschitz. Registry and gate hygiene are clean.

To get an **UNCONDITIONAL PASS (0 P0, 0 P1)**:

- [ ] **P1-F:** in HB (vii), replace "requires a subspace-split contraction" with a sufficiency-only statement (suggested wording in §2.4), and do not leave it under the "(proved in …)" heading.
- [ ] *(Recommended, same edit)* **N-1:** add "(nonempty Rel, C)" to the 1d title and HB (vii).

The other seven P2s (N-2 to N-5 and the P2-6, P2-8, P2-9 residuals) don't block a pass.
