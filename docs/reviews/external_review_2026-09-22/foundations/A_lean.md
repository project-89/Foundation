# Hostile referee report: the Lean formal core of `foundation` (main @ d6ce82b5)

Reviewer role: expert Lean 4 / Mathlib referee. The repo was treated as read-only. I made one
`lake env lean` run on a scratch file (`review/AxiomCheck.lean`). It took 40 s against existing
`.olean`s and triggered no rebuild. Every file:line below was opened and read during this review.
Confidence is given per finding as H (high), M (medium) or L (low).

---

## 0. Scale and provenance (context for everything below)

| Quantity | Value | Evidence |
|---|---|---|
| `.lean` files under `Foundation/` | 251, 112,170 lines | `find Foundation -name '*.lean'` |
| Registry nodes | 560 (559 `proven`, 1 `assumed`); rung 0: 532, rung 1: 2, rung 2: 26 | `generated/registry.yaml` |
| Node count over time | 58 (Jul 1) → 255 (Aug 1) → 292 (Aug 12, `8a81ce30`) → 535 (Sep 2) → 560 (Sep 10) | `git show <rev>:generated/registry.yaml` |
| Nodes added after Aug 12 | 268 (none removed) | diff of decl sets |
| Files added after Aug 12 | **177 of 251**, holding **95,596 of 112,170 lines (85%)** | `git ls-tree 8a81ce30` |
| Files with **zero** registry nodes | 70 files, 43,263 lines | decl→file index |
| Files **not built by CI at all** | **22 files, 9,819 lines** (not in the import closure of `Foundation.lean`; `lakefile.toml:4` `defaultTargets = ["Foundation"]`; no `.olean` exists) | module import-closure walk. Examples: `StrongPLMBasin`, `EPAlternation`, `BindingSettledState`, `SquareChainLearningLiveness`, `FiniteMarkedJumpCensor` |

Post-Aug-12 growth is dominated by very large files that contribute one registered capstone each,
or none. Examples: `CountableMarkedLocalClocks.lean` (3,691 lines, 0 nodes),
`SquareChainInfiniteVolume.lean` (2,744 lines, 1 node), `SizeParametricStarChainCLRWitness.lean`
(2,086 lines, 1 node) and `EightSiteThreeStarCLRWitness.lean` (1,920 lines, 1 node). The nodes that
were added land mostly in `NonreciprocalFlow` (12), `NestedFoldComplexity` (9),
`FiniteMarkovThermodynamics` (8), `StuartLandauReciprocalCLR` (7), `UniversalCoherenceProduction`
(7), `KuramotoTopologyTransport` / `ContinualAssociationControls` / `CurrentMemorySeparation` /
`ProtectedInnovationUpdate` / `BoundedNonsettling` (6 each). About 100 further files contribute 1 to 5
nodes each.

---

## 1. Integrity basics

**1.1 Escape hatches: none in code (H).** I stripped comments and strings and then grepped
`Foundation/` and `Foundation.lean`:
- `sorry`, `admit`, `axiom`, `opaque`, `implemented_by`, `native_decide`, `unsafe`, `extern`,
  `ofReduceBool`: **zero hits**. Every textual hit is inside a docstring. Example: `Meta.lean:23` is
  the `NodeKind` doc comment.
- `decide`: 310 hits. This is kernel-checked and benign.
- `set_option maxHeartbeats 0` or `maxRecDepth 100000`: at
  `SizeParametricStarChainJointAdaptiveProcessLocal.lean:452-453`,
  `...LocalDirectJumpAbsorption.lean:131-132` and `SquareChainLearningLiveness.lean:647-648`.
  These are benign for soundness. Note that `SquareChainLearningLiveness` is one of the 22 unbuilt
  files.
- The `unsafe` in `Tools/GenViews.lean` is tooling (`evalExpr`), outside the kernel. It is benign.

**1.2 `#print axioms` (H, from my run).** `finiteTempEP`, `clrDrift_eq_neg_grad_vonMisesPotential`,
`kuramotoGrad_eq_symPart`, `band_edge_is_KBKT`, `R0_two_div_pi_bound`, `nelson_kosterlitz_jump`,
`binding_omegaLimit_subset_critical`, `R0_eq_exp_neg_massGap`, `channelCapacity_eq_entropy_deficit`,
`kuramoto_converges_to_PLMs`, `mcbryan_spencer_two_point_bound`, `Rung1.K_BKT`,
`Simplex.diamond_equiangular` and `dyadicProductGridGibbsLaw_tendsto_torusHaarGibbsLaw` all depend
only on `[propext, Classical.choice, Quot.sound]`. The registry's `axiom_basis` column matches this
(543×3, 7×{propext}, 3×{propext, Quot.sound}, 1×{Quot.sound}, 6×[]).

**1.3 AXIOM_ALLOWLIST.txt (H).** The only active entries are the blessed three. The "spine axioms"
(`A_H, A_phi, A_a, A_K, A_bound, G`) are listed only as commented placeholders ("Added when their
nodes land", `AXIOM_ALLOWLIST.txt:10-17`). **None has ever landed.** The modeling assumptions of
COHERENCE_FIRST_FOUNDATION §3 are encoded as *definitions*, for example `kuramotoEnergy` at
`Kuramoto.lean:36`. Being definitions, they can never appear as `assumed`.

**1.4 How K_BKT is represented (H), and a FATAL ledger issue.**
- `Rung1_EM_2D/Critical.lean:20`: `noncomputable def K_BKT : ℝ := 2 / Real.pi`. This is a **`def`**.
  It is neither an `axiom` nor a hypothesis. It is labelled `kind := .assumed` at
  `Critical.lean:31-34`. `Meta.lean:23` defines `assumed` as "an honest `axiom` on
  AXIOM_ALLOWLIST.txt", and K_BKT is not one. Its registry `axiom_basis` is the blessed three.
- The gates never check `assumed`. `GenViews.lean:134` filters only `kind == "proven"`. The label is
  free text.
- **`K_BKT` is referenced by no code outside its own file.** A comment/string-stripped grep finds only
  `Critical.lean:20,25,26,31,32,38`, and no module imports `Foundation.Rung1_EM_2D.Critical` except
  `Foundation.lean`. Every theorem that uses the value writes the literal `2 / π` or `2 / Real.pi`
  instead. Examples: `band_edge_is_KBKT` (`BandEdge.lean:52-53`), `R0_two_div_pi_bound`
  (`R0Interval.lean:253`), `vortex_marginality` (`VortexMarginality.lean:69-73`) and
  `inv_R0_pow4_skeleton` (`R0Interval.lean:332`).
- The rung-monotonicity gate (`GenViews.lean:101`, walking constant dependencies at `:87`) therefore
  **cannot see** the import. `R0Interval.lean:318-319` says so explicitly: "Rung 0 (a theorem about
  the substrate von Mises function R₀ at the literal `2/π`; depends on no Rung-≥1 node)."
- **Answer: yes.** A `proven` rung-0 theorem can, and does, depend on the value 2/π without the
  registry recording any dependence. This was the headline finding of the Aug 12 review, and it is
  **unfixed six weeks and 268 nodes later**. The "559 proven / 1 assumed" ratio therefore carries no
  information about the program's imports or modeling assumptions. Imports are literals and
  assumptions are definitions.

---

## 2. Substance census (all 560 nodes)

**Method.** I extracted the statement and proof of every registered declaration (all 560 resolve to
a declaration: 559 `theorem`, 1 `def`). I applied a keyword/proof-shape classifier to titles and
proofs. I then read 60+ node sources by hand: 45+ from the post-Aug-12 set and about 20 from before.
The hand reads include random draws from each heuristic bucket, which I used to calibrate the
bucket-to-class conversion rates. Counts are estimates with the stated ranges (M confidence).

Classes:
- **(a)** Substantive mathematics, meaning real proofs of nontrivial statements. This includes
  concrete toy instances where the proof is real.
- **(b)** Routine or near-definitional: `rfl`, `simp`, `ring`, one-step chain rule, projection of a
  structure field, restatement, or re-export.
- **(c)** Conditional bridge: the hypotheses carry the load.
- **(d)** Process, governance or finite accounting.

| | (a) substantive | (b) routine | (c) conditional bridge | (d) process/accounting |
|---|---|---|---|---|
| ≤ Aug 12 (292) | ~73 (25%) | ~150 (51%) | ~55 (19%) | ~14 (5%) |
| > Aug 12 (268) | ~53 (20%) | ~107 (40%) | ~60 (22%) | ~48 (18%) |
| **All 560** | **~125 (110–140)** | **~255 (230–280)** | **~115 (100–130)** | **~60 (50–75)** |

**What changed after Aug 12 (M-H).**
1. **(d) roughly quadrupled as a share**, from about 5% to about 18%. Examples:
   - Nursery transaction/CAS semantics. `tryCommit_stale` (`NurseryTransactionLifecycle.lean:130`,
     proof `simp [tryCommit, hstale]`), `learnFromAnswer_metadata`
     (`NurseryTransactionInvariants.lean:59`, proof `rfl`), `begin_abort_roundtrip`,
     `tryCommit_wrongOwner` and `tryCommit_valid_fields`.
   - "SH-0x" protocol nodes.
   - `reference_storage_census` (`ContinualAssociationControls.lean:884`). **The statement is
     `16*256 = 4096 ∧ 2*16384 = 32768 ∧ … ∧ 422442 ≤ 512*1024`, proved by `norm_num`.** It is a
     byte-budget arithmetic check registered as a `proven` theorem.
   - Typed-wrapper invariants: `reciprocalMemoryMatrix_symmetric`
     (`CurrentMemorySeparation.lean:100`, proof `memory.2 i j`) and
     `directedCurrentMatrix_antisymmetric`.
   - `OscillatorySystemRealization.validate_sound` (`OscillatorySystemRealization.lean:145`). This is
     an AND of six soundness fields over six **arbitrary** `Raw → Prop` predicates
     (`substrateConforms`, `learningConforms`, …, `custodyConforms`, `:70-77`). It is propositional
     logic titled "OSCILLATORY REALIZATION RECEIPT KERNEL". It is never instantiated.
2. **(c) became "receipt-parametric".** 27 post-Aug-12 node statements take a premise whose type is
   a `…Receipt`, `…Certificate`, `…Bridge`, `…Realization`, `…Limits` or `…Law` structure that is
   **never concretely constructed anywhere in the repo**. At most, one such structure is converted
   into another uninstantiated one, for example `ContinuumLogBandReceipt.toGreenLogBand`
   (`FiniteTorusPowerEnvelope.lean:181`). The full list is in §4.4. Not one of the 292 pre-Aug-12
   nodes has this pattern.
3. **(a) grew in absolute terms**, by about 53 nodes. The new substantive work is real:
   - finite Markov thermodynamics (H-theorem, KL equals excess free energy);
   - weak limits from torus grid to Haar and Gibbs;
   - generator-consistency Taylor envelopes;
   - an infinite-volume construction of a marked-clock process.

   Much of it is instance-specific, however (§4.3).
4. Proof-length medians are flat (5 → 4 lines per registered declaration). The heavy post-Aug-12 work
   sits in **unregistered** helper lemmas behind single capstones, and 43k lines are in files with no
   node at all. The node count therefore under-represents the post-Aug-12 Lean in volume and
   over-represents it in "results".

---

## 3. Title-vs-statement audit (headline declarations)

Format for each entry: statement paraphrase, then hypotheses, then overclaim, then known/standard,
then smuggling or definitional faithfulness.

### 3.1 `finiteTempEP` (`FiniteTempEP.lean:206-211`) (H)
- **Statement:** for a Fintype, Nonempty ι, any β, a K-family `u K : ι → ℝ` with pointwise derivative
  `u'` at K₀, and a K-independent loss L:
  `HasDerivAt (K ↦ ⟨L⟩_{β,u K}) (−deriv (λ ↦ ⟨u'⟩_{β, u K₀ − λL}) 0) K₀`.
  Both sides equal β·Cov(L, u′). The proof is two quotient-rule lemmas plus `gibbsCov_symm`.
- **Overclaim:** mild. The title says the "two-phase contrast of local thermal averages IS the loss
  gradient". Only the λ→0 derivative is proved. The finite-nudge contrast is an O(λ) approximation,
  and the file admits this is a doc note (`:195-201`). "Local" has no formal content, since `u'` is an
  arbitrary function on ι.
- **Standard:** this is the exponential-family / Boltzmann-machine linear-response identity
  (d⟨A⟩/dλ = −β·Cov(A, L); Ackley–Hinton–Sejnowski 1985). The finite-T EP form is Scellier–Bengio in
  spirit.
- **Smuggling:** none. The Gibbs premise is honestly a modeling assumption (the ensemble *is* the
  definition).
- **Verdict:** correct and cleanly formalized, but textbook.

### 3.2 CLR gradient flow `clrDrift_eq_neg_grad_vonMisesPotential` (`CLR.lean:43-51`) (H)
- **Statement:** `HasDerivAt V (−clrDrift) K` for the scalar functions `V = η(−c·log I₀ + K²/r)` and
  `drift = η(c·R₀ − 2K/r)`.
- **Overclaim:** "N-CLR-GRAD: bulk Shannon CLR … (gradient flow)". **Every autonomous 1-D ODE
  K̇ = f(K) is a gradient flow** of −∫f, so "is a gradient flow" has no structural content here. The
  real content is `hasDerivAt_log_I0` (`Bessel.lean:87`), which rests on differentiation under the
  integral (`Bessel.lean:39`). AGENT.md cites "`CLR.lean:36`". Line 36 is the docstring of
  `clrDrift`; the theorem is at :43.
- **Standard:** yes. (log I₀)' = I₁/I₀ is the von Mises / Mardia–Jupp fact.
- **Smuggling:** none.

### 3.3 `antisym_dsum_symm_zero` (`Cancellation.lean:53`) and `kuramotoGrad_eq_symPart` (`:178`) (H)
- **Statements:** Σᵢⱼ Aᵢⱼgᵢⱼ = 0 for antisymmetric A and symmetric g. Then `kuramotoGrad K = kuramotoGrad K⁺`.
- **Standard:** the first is the "xᵀAx = 0" swap argument.
- **Overclaim:** the docstring at `:173-177` says "a directed association cannot act inside the
  energy, on any graph, with any coupling … reproducing ROUTING-FAILS". This is a tautology of the
  modeling choice. `kuramotoEnergy` is linear in K and even in the pair, so E(K) = E(K⁺) by
  definition, and `kuramotoGrad` is (`kuramoto_hasGradientAt`, `Kuramoto.lean:79`) that energy's
  gradient.
- The physically relevant non-gradient Kuramoto flow θ̇ᵢ = Σⱼ Kᵢⱼ sin(θⱼ−θᵢ) *does* see K⁻. The
  repo itself proves this: `directNonreciprocalFlow_eq_neg_half_kuramotoGrad_add_antisym`
  (`NonreciprocalFlow.lean:110`) and `directNonreciprocalFlow_no_scalarPotential` (`:174`).
  "Routing fails" is therefore a property of the chosen energy model, not a theorem about directed
  coupling.

### 3.4 `band_edge_is_KBKT` (`BandEdge.lean:52-53`) (H). Circular by construction
- **Statement:** for K, D > 0, `R0 (K/D) = R0 (2/π) ↔ K/D = 2/π`. This is injectivity of R₀ on
  [0, ∞) at one point.
- **Smuggling:** the threshold is *defined* as τ* := R₀(2/π) (`BandEdge.lean:10`). "The edge is the
  BKT line" is therefore true by definition of the edge.
- **My check:** I proved the same statement in my scratch file for **any** c ≥ 0 in place of 2/π,
  using the same one-line proof (`R0_strictMonoOn.injOn`). 2/π plays no role.
- The title "the legality band's hot edge IS the BKT line" overclaims. The body concedes the point
  ("pins WHERE the edge sits … not 2/π itself").
- `tau_star_coherent_pos` (`:79`) proves "c ≥ R₀(2/π) ⇒ c > 0". That already follows from
  R₀(x) > 0 for x > 0, with no numeric bound needed.

### 3.5 `R0_two_div_pi_bound` (`R0Interval.lean:253`) (H). Credit, with a minor title issue
- **Statement:** 0.3031 < R₀(2/π) < 0.3033.
- **Proof:** Wallis integrals → Taylor enclosure of I₀, I₁ → interval division. This is genuine
  numerical analysis in the kernel.
- **Overclaim (minor):** the title says "(= 0.30320246 …)", and the file's stated GOAL (`:5`) was
  `< 10⁻⁹`. Only ±10⁻⁴ is proved.
- `inv_R0_pow4_skeleton` (`:332`) gives 118.1 < R₀(2/π)⁻⁴ < 118.6. Its title says "α skeleton …
  ~97% of ln(1/α)". This is the **only** α-related content in Lean: a numeric enclosure of a real
  number, filed at rung 0. It gives no derivation of α.

### 3.6 `Foundation.Rung0.nelson_kosterlitz_jump` (`NelsonKosterlitz.lean:165-169`) (H). "Anti-circularity" is false in substance
- **Statement:** given `F(K_R(T)) → 0` as T→Tc⁻, `K_R(T) → Kc`, and `η(T) = 1/(2π K_R(T))`,
  conclude `Kc = 2/π ∧ η → 1/4`.
- **The definition that decides it:** `vortexFreeEnergy K R a := (π·K − 2)·log(R/a)`
  (`VortexMarginality.lean:54`; confirmed with `#print` in my run). With log(R/a) ≠ 0, the hypothesis
  `F = 0` is **literally πK = 2**. My scratch file proves
  `vortexFreeEnergy K R a = 0 ↔ π*K = 2` in four lines.
- The value 2/π is therefore hard-coded in the definition of F. The file's
  "ANTI-CIRCULARITY (paramount). NO hypothesis contains the VALUE `2/π`" (`:65`, also `:94`) is a
  **lexical** property only. Semantically, the hypothesis *is* the conclusion.
- The remaining content is continuity of K ↦ (πK−2)c plus uniqueness of limits, and continuity of
  1/(2πK). That is freshman analysis.
- The "derived" coefficient 2 is `Real.log_pow`: `vortex_entropy_coefficient`
  (`VortexMarginality.lean:243-247`) states log((R/a)²) = 2 log(R/a).
- The header's "first machine-checked statement of the Nelson–Kosterlitz universal-jump argument"
  (`:4`) overclaims. It formalizes the Kosterlitz–Thouless 1973 single-vortex energy–entropy
  heuristic with its answer built into F. The Kosterlitz RG flow and the actual Nelson–Kosterlitz
  argument are not formalized. AGENT.md §6 repeats "no hypothesis contains 2/π or 1/4" as a virtue.

### 3.7 `binding_omegaLimit_subset_critical` (`BindingRelaxation.lean:120-126`) (H)
- **Statement:** abstract LaSalle for a clamped (affine-restricted) gradient flow. It takes `hflow`
  (a `Flow` whose velocity is the restricted gradient) and `hbdd` as hypotheses and concludes
  ω-limit ⊆ {∇H_S = 0}.
- The proof is a 5-line instantiation of the LaSalle capstone. The title is accurate.
- AGENT.md:307 still calls it "CONDITIONAL on the unproven `hflow`". **That is stale.**
  `restrictedKuramotoFlow_velocity` (`RestrictedKuramotoFlow.lean:355`) discharges `hflow` for the
  Kuramoto clamp. `restrictedKuramoto_omegaLimit_subset_critical` (`:361`) is unconditional, and its
  title honestly says "no nonemptiness, point convergence…".
- The uniqueness leg is conditional on `StrictMonoGradOn`. No registered node discharges that for
  any concrete Kuramoto instance. `StrongPLMBasin.lean` attempts it, but that file is one of the 22
  not built by CI.

### 3.8 `R0_eq_exp_neg_massGap` (`EntropySpectrum.lean:114`) (H). Definitional tautology
- `massGap K := log(I₀ K / I₁ K)` (`:101`; `rfl` in my run). The theorem is R₀ = exp(−log(I₀/I₁)),
  which is log/exp bookkeeping.
- The title "coherence is the exponentially damped mass gap" presents as physics what is a
  definition. The transfer-matrix identification λₙ = 2π·Iₙ(K), the only physics that would make
  `massGap` a spectral gap, is "carried context" (`:99-100`) and is not proven.
- **Standard:** the 1D XY chain correlation length ξ⁻¹ = log(I₀/I₁) is a textbook fact.

### 3.9 `channelCapacity_eq_entropy_deficit` (`ChannelCapacity.lean:80-84`) (H)
- Both sides are definitions: `channelCapacity := −log I₀ + βR₀` (`:62`) and
  `vmEntropy := log(2πI₀) − βR₀` (`:67`). The proof is `log_mul` plus `ring`.
- The file is honest ("here the closed form is the DEFINITION", `:61`). The registry title "LT-64
  Thm 2.1 (bridge)" overstates it: the mutual-information content is carried.
- **Credit:** `channelCapacity_hasDerivAt` (`:106`) kernel-refutes the program's own earlier claim
  (LT-78 Cor 9.2). That is good practice.

### 3.10 EngineRuntimeBridge (7 nodes, `EngineRuntimeBridge.lean:73-273`) (H)
- `refinement_preserves_carriers` (`:73`): `⟨rfl, rfl, rfl⟩`.
- `refinement_reciprocal` (`:80`): `NNReal.eq`.
- `centeredFiniteEP_decomposition` (`:164`): the error terms are *defined* as the differences, so
  this is `ring`.
- `centeredSettleError_abs_le` (`:183`): the triangle inequality.
- `epMeasurementState_safe` (`:262`): `rfl`.
- `epUpdateState_trainable_iff` (`:271`): `cases; simp` on a 7-constructor enum.
- Only `runtimeKuramotoDriftAt_eq_neg_kuramotoGrad` (`:108`, the factor-2 normalization under
  reciprocity) has modest content.
- Titles are honest ("NOT Rust conformance"). As evidence, though, the packet is 6 near-definitional
  nodes plus 1 algebraic identity, and it certifies nothing about the engine.

### 3.11 Rung 1 (all 2 nodes, `Critical.lean`) (H)
- `K_BKT` is a def (§1.4).
- `pi_mul_K_BKT` (`:25`) is π·(2/π) = 2 by `field_simp`. The file admits it is "arithmetic".
- **Rung 1 contains no electromagnetism.**

### 3.12 Rung 2 (all 26 nodes, 7 files) (H). Linear algebra and 2×2 matrices, with physics names
- **CodimTwo** (`CodimTwo.lean:39-60`): rank–nullity for a surjective ℝ-linear map to ℂ (kernel
  dimension d−2), instantiated at d = 2, 3, 4.
  - The title of `codim_two_nodal_line` (`:78`) is "the diamond band touching is a codim-2 line ⇒
    persistent matter". **No band structure, Bloch Hamiltonian or zero set appears.** It is a
    statement about an arbitrary linear map.
- **Dirac** (`Dirac.lean:30, 42`): `{σ_z, [[0,f],[f̄,0]]} = 0` and `{σx, σy} = 0`, each by
  `fin_cases; simp`. The title says "(Cl(3) generator relation; the tree-level g=2 root)". No Dirac
  operator, spinor field or g-factor appears.
- **DiracVelocity** (`DiracVelocity.lean:51-88`): a 2×2 Pauli identity (`peierls_exclusion`) and a
  sum-of-squares inequality (Σw = 4 ⇒ Σw²/12 ≥ 1/3). The physical identification v_D² = Σw²/12 is
  "CARRIED" (title).
- **BravaisBound** (`BravaisBound.lean:32`): z vectors whose affine span is ℝᵈ satisfy z ≥ d+1 (via
  Mathlib `finrank_vectorSpan_range_add_one_le`). The word "bipartite" in the title has no formal
  counterpart.
- **Simplex** (`Simplex.lean`): `equiangular_card_le_dim` (`:69`) is a real, standard lemma (≤ d+1
  equiangular vectors with c < s). But `diamond_equiangular` (`:149`) has the **statement
  `(3:ℝ) + 3 * (-1) = 0`**. I confirmed with `#check` that the type mentions no diamond. It is titled
  "Diamond (d=3) instantiates simplex equiangularity".
- **CoherenceSelection:**
  - `coherent_spanning_corridor_forces_z4` (`:496-501`) takes the premise `hceil : z < 6`. Spanning
    gives z ≥ 4, and `no_balanced_unit_tight_frame_fin5_dim3` rules out 5.
  - **The octahedron ±eᵢ (z = 6) satisfies `IsBalancedUnitTight`** (`:39-42`), so the "z = 4
    selection" is carried by the ceiling premise. The title says "CONDITIONAL" and discloses it,
    which is honest.
  - The five-vector parity obstruction is a genuine nontrivial finite-dimensional result.

### 3.13 Upstream (`QuaternionSU2.lean`, `SphereGradient.lean`) (H). Zero registry nodes
- A mathlib-style group isomorphism, unit quaternions ≅ SU(2)
  (`unitaryToSpecialUnitaryGroup_surjective` `:224`, `unitaryMulEquivSpecialUnitaryGroup` `:264`),
  plus the constrained-gradient-on-sphere lemma (`SphereGradient.lean:164`). This is correct,
  well-written and upstreamable. It is not physics.

### 3.14 Ten further ambitious titles
| Decl (file:line) | What is actually proved | Verdict |
|---|---|---|
| `kuramoto_converges_to_PLMs` (`KuramotoFlowGlobal.lean:338`) | global Flow on ℝⁿ built by hand; ω-limit ⊆ {∇H=0} | real work (credit). The docstring `:337` says "converge to phase-locked modes … fully kernel-certified with NO hypotheses". **Non-emptiness of the ω-limit is not proved.** On ℝⁿ (not the torus) the trajectory is not shown precompact, so "converges" is not established. The registry title (ω-limit inclusion) is accurate. |
| `mcbryan_spencer_two_point_bound` (`McBryanSpencer.lean:141-157`) | pointwise cosh bound + triangle inequality | The contour-shift identity `hshift` (`:152`), which is the analytic heart of McBryan–Spencer, is **a hypothesis**. The file admits it (`:132`). The NK header nonetheless lists H1 as "PINNED (re-tiered) … KERNEL-conditional". |
| `OscillatorySystemRealization.validate_sound` (`:145`) | AND-elimination over 6 arbitrary Props | (d); never instantiated |
| `WeakProcessLimitCertificate.tendsto` (`OscillatorProcessLimit.lean:59-66`) | one call to Mathlib `IsCompact.tendsto_nhds_of_unique_mapClusterPt` | Tightness, identification and uniqueness, i.e. the entire diffusion-limit theorem, are certificate fields. No instance exists anywhere. |
| `TightIdentifiedUniqueCertificate.tendsto` (`OscillatorPathTightness.lean:272`) | projection of the above | same; title "OSCILLATOR PATH-LAW SEAM" |
| `transformerAttentionWrite_eq_directedMatrixCoupling` (`GeneralizedDirectedLoheField.lean:80`) | `simp` unfolding: Σⱼ softmaxᵢⱼ·O(V xⱼ) is a weighted sum | (b); "attention = Lohe field" is by definition |
| `physicalNurseryCertificateGate` (`PhysicalNurseryGrowthRefinement.lean:475`) | 99-line assembly under a `PhysicalLearningBridge` premise | (c)/(d); premise type never instantiated |
| `joint_scaling_yields_unbounded_connectedTaskSignalHorizon` (`SpatialTemporalMemoryBridge.lean:186`) | power-law kernel with α ≤ 1 has a divergent horizon, fed by three receipt premises | (c); none of the three receipt types is instantiated |
| `sizeParametricStarChain_absorption_capstone` (`…Absorption.lean:1409`) | a.s. absorption, finite expected completion time, and exact error drop, **for every m** on a 2m+2-site star chain | (a). Genuine probability, but on a bespoke graph family |
| `squareChain_phase51_capstone` (`SquareChainInfiniteVolume.lean:2679`) | measurable, càdlàg, pathwise-unique infinite-volume marked-clock process; finite-volume cylinder laws converge | (a). Substantial measure theory, on one bespoke "square chain" model |

---

## 4. Vacuity hunting

**4.1 Hypotheses that encode the conclusion (H).**
- NK: `F = 0 ⇔ πK = 2` (§3.6; proved in my scratch file).
- `band_edge_is_KBKT`: τ* := R₀(2/π) (§3.4).
- `R0_eq_exp_neg_massGap`: massGap := log(I₀/I₁) (§3.8).
- `centeredFiniteEP_decomposition`: the error terms are defined as residuals (§3.10).

**4.2 Closed statements whose type is trivially true (H).**
- `Simplex.diamond_equiangular : (3:ℝ) + 3 * (-1) = 0` (`Simplex.lean:149`).
- `reference_storage_census` (`ContinualAssociationControls.lean:884`).
- C9 cardinalities: `c9StrictBranches_card = 4` (`CycleWinding.lean:144`, `rfl`) and
  `c9ReplicatedStrictBranches_card = 64` (`:278`, `decide`), plus `…Diagonal_card = 4` and
  `…OffDiagonal_card = 60`.
- `bareCoupling_does_not_determine_topology` (`OscillatoryPrimitiveGeneration.lean:194`):
  `0 = 0 ∧ 1 = 1` up to unfolding.

**4.3 Tiny concrete instances with general-sounding titles (M-H).** Most are labelled "witness",
which is honest. The science headlines built on them are not general.
- `EightSiteThreeStarCLRWitness`, the 8-site graph (`:1844`).
- `ExplicitOscillatorLearningWitness`: "one two-site dyadic phase edge" (`:447`).
- `sh01_learning_probability`: "two-cell initial domain", a Fin 65536 resampler
  (`BoundedLocalAssociationLearning.lean:1455`, `:428`).
- `directNonreciprocalFlow_two_site_witness` (`NonreciprocalFlow.lean:122`) and the four-site power
  witness (`:415`).
- `equalWeightK3_repeatedFiedler_edgeGap_not_unique` (`FiedlerEdgeIntegrity.lean:492`).
- `Growth.differentiation_separates` ("2-site minimal ONLY" per AGENT.md).
- The C9 `Fin 100` scaffold (`CycleWinding.lean:343`).
- Statement types mention concrete `Fin 2` 29 times, `Fin 4` 6 times, `Fin 9` twice and `Fin 14`
  three times.

No `Fin 0`, `IsEmpty` or `False` premises were found.

**4.4 Conditional theorems whose premise no node discharges (H).** 27 node premises are of structure
types with no concrete instance in the repo:
- `AttentionResidualJacobianReceipt` (3 nodes)
- `CertifiedCoherenceEpoch`
- `ThermodynamicScalarLimits` (2)
- `ValueCurrentResidualPowerBridge`
- `GreenLogBandReceipt`
- `StagedEstimatorReceipt`
- `TightIdentifiedUniqueCertificate`
- `WeakProcessLimitCertificate`
- `OscillatoryCapitalProductionRealization` (2)
- `OscillatoryFullMathematicalRealization` (2)
- `OscillatoryCoreRealization`
- `OscillatoryMemoryRealization`
- `OscillatorySystemRealization`
- `CompensatedRichnessReceipt`
- `CoherenceIntervalCertificate`
- `PhysicalLearningBridge` (2)
- `PrimitiveGenerationSpecification`
- `ProtectedRankRichnessBridge`
- `SpatialDynamicTemporalLaw`, `TaskReadabilityBridge` and `PowerLawTemporalReceipt` (one node)

All are post-Aug-12. Also:
- `StrictMonoGradOn` (binding uniqueness) is undischarged by any built node.
- The McBryan–Spencer `hshift` is undischarged.
- `DifferentiableEdgeEigenbranchAt` (`FiedlerEdgeIntegrity.lean:153,261`) assumes a differentiable
  eigenbranch exists, which is standard for simple eigenvalues but not proved.

My detector is regex-based and may miss anonymous constructions (M). I spot-verified 6 of the types
by full-text grep: they occur only as binders, structure declarations or conversions.

**4.5 Unbuilt proofs cited as done (M).** The 22 modules outside `Foundation.lean`'s closure have no
`.olean` and are not elaborated by `ci/check.sh` Gate 0. The program's own receipts say this
explicitly: "No Lean elaboration, build, test, CI…"
(`experiments/lm_core/reconciliation/v2_receipts/lmw2-d98b81e489f76fd3ab6dc193c71712f9/NURSERY_PLM_BASIN_CUE_WITHDRAWAL_COMPLETE_DECISION_2026-08-26.md:41`,
about `StrongPLMBasin` and `CueWithdrawalRecall`). A companion record titled "Stranded four-module
source qualification" also exists
(`…/lmw2-e9e893a165d7018de2465812ab2d6511/QUALIFY_STRANDED_FOUR_MODULE_SOURCE_EXACT_DECISION_2026-08-26.md:1`).
They still live in `Foundation/Rung0_Substrate/` next to kernel-checked files. I did not check
whether they compile.

---

## 5. Rung structure: plain statement (H)

**The Lean is entirely substrate-level mathematics.** The only content behind the labels is:
- Rung 1 is one `def` and one arithmetic identity.
- Rung 2 is 26 finite-dimensional linear-algebra and 2×2-matrix facts under physics names.

A comment/string-stripped grep finds **zero** code occurrences of Maxwell, photon, Yang(-Mills),
gravity, Einstein, spinor, 137, fine-structure, Skyrmion, confinement or Koide. There is no gauge
field, connection curvature beyond `so(3)` bilinearity (`PlaquetteCurvature.lean:37,67`), Dirac
operator, spacetime, metric tensor or α derivation.

The only α-adjacent theorem is the numeric enclosure 118.1 < R₀(2/π)⁻⁴ < 118.6, and it is filed at
**rung 0**. COHERENCE_FIRST_FOUNDATION.md:297-299 says "α is *read out* here [Rung 2] … Born here:
z=4, … α=1/137.036, g=2". That has no Lean counterpart. The same document's §8 table
(`:353`) marks "The law: dC/dt ≥ 0, convergence to PLMs (L)" as **PROVEN**. What Lean has is:
- ω-limit ⊆ critical set for the frozen-amplitude Kuramoto gradient flow on ℝⁿ, with no
  non-emptiness;
- `capital_deriv_nonneg_of_sector_rates` (`UniversalCoherenceProduction.lean:185`), which *assumes*
  nonnegative sector rates.

---

## 6. Credit where due (H unless noted)

1. **Clean kernel hygiene.** Zero `sorry`, `axiom` or `native_decide` in code. The blessed-three basis
   was verified on 14 headline declarations. Node declarations are name-literal-bound, so they cannot
   silently drift.
2. **Modified-Bessel theory from scratch** (mathlib has none):
   - `hasDerivAt_I0` (`Bessel.lean:39`, dominated differentiation under the integral);
   - `In_recurrence` (`BesselFamily.lean:74`);
   - **Turán inequality I₀I₂ < I₁²** (`BesselTuran.lean:294`; classical, Thiruvenkatachar–Nanjundiah
     1951);
   - `scha_sharp` K(1−R₀²) < 2R₀ (`:316`);
   - `R0_deriv_pos` / `R0_strictMonoOn` (`R0Monotone.lean:187,215`);
   - the R₀(2/π) interval enclosure via Wallis and Taylor (`R0Interval.lean:253`).

   All known mathematics, but **publishable-grade as a formalization / Mathlib contribution.**
3. **Global Kuramoto flow + LaSalle**: `KuramotoFlowGlobal.lean` builds a `Flow` from a vector field
   (Mathlib lacks a constructor), with Grönwall joint continuity. `LaSalle.lean:74,149` proves
   gradient-flow LaSalle on Hilbert spaces. `RestrictedKuramotoFlow.lean` extends this to clamps.
   This is real engineering.
4. **`finiteTempEP` and `GibbsEntropy`**: correct, general (any Fintype, any energy) and cleanly
   proved finite-ensemble linear response and entropy monotonicity. Standard.
5. **Upstream `QuaternionSU2`**: a unit-quaternion ≅ SU(2) group isomorphism in Mathlib style.
   Upstreamable.
6. **Finite geometry**: `equiangular_card_le_dim` (`Simplex.lean:69`), the no-5-vector balanced unit
   tight frame in ℝ³ (`CoherenceSelection.lean:370/427`), `grounded_quadform_posDef`
   (`GroundedLaplacian.lean:85`) and the edge-eigenbranch derivative
   (`FiedlerEdgeIntegrity.lean:153`).
7. **Post-Aug-12 measure/probability (M-H)**:
   - finite Markov H-theorem (`FiniteMarkovThermodynamics.lean:352`);
   - Gibbs variational principle (`FiniteNonequilibriumFreeEnergy.lean:77,127`);
   - weak limits from cyclic grid to Haar with a Lipschitz Riemann bound, and Gibbs-tilt transfer
     (`TorusHaarGibbsLimit.lean:191,303,439,550`);
   - the infinite-volume marked-clock process (`SquareChainInfiniteVolume.lean:2679`).

   These are genuine formalizations of standard results. The integral fluctuation theorems
   (`FiniteOscillatorFluctuationTheorem.lean:316`) are algebraically light once Σ is defined as a log
   ratio.
8. **Honesty culture in newer titles.** Examples are "no nonemptiness, point convergence…"
   (`RestrictedKuramotoFlow.lean:391`) and "NOT Rust conformance". The in-kernel refutation of LT-78
   Cor 9.2 (`ChannelCapacity.lean:106`) is also good.

---

## 7. Doc-drift items (MINOR, H)

- AGENT.md §6 (`:301`) says "**189 nodes**, `node_count: 189`". The registry has 560. `:187` repeats
  "only `kind: assumed` node in all 189". The section header says "verify against disk".
- AGENT.md:307 says `hflow` is "unproven". It is discharged (§3.7).
- AGENT.md cites `CLR.lean:36`, `Mouth.lean:81` and `:92`. These are docstring lines; the theorems
  are at `:43`, `:86` and `:97`.
- The R₀ title claims "= 0.30320246" while ±1e-4 is proved (§3.5).
