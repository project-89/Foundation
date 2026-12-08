# Wave 30 referee report — `ArbitraryDepthLoheScopeStackAndMindLoopLaws.lean`

**Verdict: `REQUEST_CHANGES`.** Every Lean statement is true as stated and the source is clean, but four headline claims in the docstring and `NodeMeta` titles say more than the theorems prove.

**What I checked and what I did not.** I read all 3,342 lines of the module, `Foundation/Meta.lean`, `Tools/GenViews.lean`, the Wave 29 Möbius header and `NodeMeta` records, and the relevant upstream definitions. I did not re-run `lake build` or `#print axioms` (the session is in read-only plan mode); I took your recorded results as given. I did not read `reviews/wave30_fable_5_2_r1_verbatim.md`, to stay cold-start.

## Theorem 1 — arbitrary-depth gauge-twisted Lohe

**Sound:**
- `loheTrajW30` is a genuine nonlinear, state-dependent recursion: softmax weights on current affinities, tangent projection, exact geodesic exponential map.
- (a) Unit-norm invariance holds for all `N, D, η, β, γ, R, τ` with no side conditions. `N = 0` and `D = 0` are harmlessly vacuous.
- (b) `O(D)` covariance is proved for every `Qᵀ Q = 1` by induction on `τ`, with no determinant hypothesis, so reflections are covered.
- Collapse, anchored non-collapse and the twist case all use the same `loheTrajW30`, and the `D = 2` witness uses the same `z₀`, `η = 1/4`, `β = 1`.
- The anchored regime is real: non-stationary, with a uniform bound `2 sin(π/4 − φ_cap) > 0` for all `τ`.

**Problems:**
- **Twist "non-collapse" is a frozen fixed point.** `gauge_twisted_fixed_separation` (line 1394) proves `loheTrajW30 … τ = z₀`. It needs the alignment hypotheses `R₀₁ z₁ = z₀` and `R₁₀ z₀ = z₁`, and requires neither orthogonality nor reciprocity of `R`. The headline conjunct (lines 1499–1505) drops the stationarity.
- **That state is the gauge image of full consensus.** For the swap witness, with `g = (I, swap)` the gauge-frame states are both `e₁`. So regime 2b is regime 1's terminal state viewed in a twisted frame.
- **The prose claim is false as worded.** "Reciprocal `O(D)` gauge twists preserve exact initial separation" fails for a non-aligned start: for example `R₀₁ = Rot(π/4)`, `R₁₀ = Rot(−π/4)` on `(e₁, e₂)` gives a nonzero tangent at step one.
- **Collapse needs `N = 2` and `0 ≤ ⟪z₀ 0, z₀ 1⟫`.** Neither appears in the header or title. An antipodal pair is stationary and never collapses.
- **The poise clause does not separate the regimes.** For `n = 2`, `(1/√2, 1)` is the entire range of any non-uniform softmax. The collapsing trajectory also sits strictly inside it at every finite `τ` when `β > 0` and `z₀ 0 ≠ z₀ 1`. No uniform margin is stated, and only oscillator `0` is covered.
- **"Connected on `S³`" has no connecting lemma.** The conjunct restates upstream facts on `ℍ`; nothing ties `loheTrajW30` on `EuclideanSpace ℝ (Fin D)` to `loheRHS`.

## Theorem 2 — scope-stack binding

**Sound:**
- Push/pop reversibility and exact pop restoration are correct.
- The abstract hypotheses are jointly satisfiable: the `D = 4` witness instantiates the abstract lemma directly.
- `cyclicFiberShiftW30_orth` is a correct permutation-orthogonality proof for all `L ≥ 2`, `d ≥ 1`.
- Covariance (c) holds for general `M_outer` and all `Qᵀ Q = 1`.
- The flat-superposition tie and strict loss are correct for `−1 < c < 1`.

**Problems:**
- **Only one push is ever analysed.** The `L`-level conjunct (lines 2002–2011) realises the one-push hypotheses in `L·d` dimensions. There is no statement about pushing twice, popping twice, or the wrap-around at depth `L`. "Non-vacuity at arbitrary nesting depth" is not proved.
- **One "result" is a hypothesis echoed back.** `⟪v_inner, R_push v_outer⟫ = 0` is hypothesis `hval_orth`, returned verbatim as the first conclusion and advertised as zero crosstalk.
- **"Non-Abelian" has no formal content.** No non-commutativity statement exists in the section, and the realised action is a single cyclic shift, which is Abelian.
- **`M_outer` is restricted.** The abstract law covers only a rank-1 binding on the same key `k`. For general `(L, d)` the ingredients are never composed into the pop conclusion, and the witness takes `k = v_outer`.
- **The flat baseline is weak.** It is an equal-weight sum, so the tie follows from symmetry.

## Theorem 3 — Amari PoE and entropy temperature

**Sound:**
- The KL identity is exact and correctly signed: `log Z ≤ 0`, strict under positively weighted disagreement, with `q` allowed zeros. `K = 0` and `V = 0` are excluded by the hypotheses.
- The witness arithmetic checks: `PoE(0) = 1/(1 + 3·3^{−w})`, `H₀ < H₁` from `27 < 32`, `w_fisher 0 ≈ 0.510`.
- The diffuse expert is non-uniform, so there is no uniform-expert cancellation.
- The general temperature laws (order preservation, top-mode sharpening, tail protection) are correct for `0 < τ₁ < τ₂`.

**Problems:**
- **The Fisher advantage is target-selected.** NLL is compared only at outcome `0`, the sharp expert's mode. Because `PoE(1) = PoE(2) = (1 − PoE(0))/2`, uniform weights strictly win at outcomes `1` and `2`. Under expected NLL, uniform also wins if the truth is the diffuse expert or uniform.
- **"Fisher-precision" is a label.** Nothing relates inverse Shannon entropy to Fisher information.
- **The temperature witness never sharpens in absolute terms.** `τ_cryst ≈ 0.580` and `τ_diff ≈ 0.522` are both below 1; the "crystalline" expert has entropy at 94.6% of `log 3`.
- **Monotonicity is assumed on `g`-values.** `invTempW30_monotone_bounds` takes `g H₁ < g H₂`, not `H₁ < H₂`.

## Theorem 4 — closed mind-loop

**Sound:**
- Scale and `O(D)` invariance of the three decision inputs is genuine, for all `Qᵀ Q = 1`.
- Symmetry, PSD and PD preservation via the PSD Cauchy–Schwarz lemma are airtight, including the `s = 0` branch.
- `zᵀ P_new z = s/(1+s)` and the strict surprise decrease are correct.
- The `2×2` witness is non-diagonal and SPD, with `uᵀ P₀ z = 0` and `u·z = −1`.

**Problems:**
- **`ReafferentCut` immunity is `rfl`.** The gate is `if reafferent_cut && is_self_emitted then P else smUpdateW30 P z`, and `is_self_emitted` is an oracle Boolean.
- **"False" and "legitimate" assertion are the same term.** `P_uncut` and `P_world` are definitionally equal; the proof reuses one for the other (`⟨rfl, rfl, hlt, hlt⟩` at line 3213, `hact_world := hact_uncut`).
- **"Zero forgetting" is a one-line corollary.** `uᵀ P_new u = uᵀ P u` holds exactly when `uᵀ P z = 0`. The update never raises any quadratic form, so forgetting is impossible in every direction, and that bound is not stated.
- **"Lyapunov descent" is one step in one direction.**
- **The Sherman–Morrison inverse identity is never proved.** The formula is a definition.
- **The trichotomy characterisation is a definitional unfolding**, and its three witnesses are raw scalars.

## `NodeMeta`, docstrings, registration

- **Registration:** the import is at `Foundation.lean:475`, directly after the Möbius module.
- **Convention:** `kind`, `rung`, `root`, the `modelling-bridge` `imports` string and the `paper` list match Wave 29 exactly.
- **`.rooted` is mechanically valid but generous.** All four statements mention `loheRHS`, so the `reachesSpine` gate will pass. Against the `Meta.Root` definitions, Theorems 2–4 read as `scaffold`, `mathematics` and `controller` content with scalar-injection conjuncts attached. This is inherited from Wave 29 and disclosed in `imports`.
- **Header inventory is inaccurate.** "Via `twoOscAmpQuat` and `twoOscMotherEnergy`" is true only for Theorem 1.
- **One docstring invariant is not a conjunct.** Softmax-coupling invariance is listed in the header but only proved as a lemma.
- **The registry is not refreshed.** `generated/registry.yaml` shows `node_count: 3114` with no Wave 30 entries, and no `gen_views` result is in the recorded audit.

## Axiom hygiene

- No `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `opaque`, `extern` or heartbeat overrides anywhere in the file.
- The only option is `linter.unusedVariables.analyzeTactics`.
- The recorded basis `[propext, Classical.choice, Quot.sound]` matches `AXIOM_ALLOWLIST.txt`.

## Findings

**Blocker (P0)** — none.

**Major (P1)**
1. Theorem 1(c): header and title omit load-bearing hypotheses. The twist case is a frozen, transport-aligned fixed point (the gauge image of consensus) with stationarity dropped from the headline; collapse needs `N = 2` and non-negative overlap.
2. Theorem 2: "arbitrary nesting depth" is claimed but only a single push is proved.
3. Theorem 3(b): the Fisher-weight NLL advantage holds only at a hand-picked outcome and reverses at the other two; the title says "strictly beat uniform weights in NLL".
4. Theorem 4(c): `ReafferentCut` immunity is definitional, and the hallucinated-versus-legitimate contrast is one computation under two labels.

**Minor (P2)**
1. The poise window is the full non-degenerate range and also holds on the collapsing trajectory.
2. "Connected on `S³`" has no lemma linking `loheTrajW30` to `loheRHS`.
3. The crosstalk conjunct echoes a hypothesis.
4. `M_outer` is restricted to a rank-1 same-key binding; general `(L, d)` is never composed; the witness has `k = v_outer`.
5. "Non-Abelian" is unbacked, and the realised action is Abelian.
6. "Fisher-precision" is unbacked.
7. Both witness temperatures are below 1.
8. "Zero forgetting" and "Lyapunov" are overbranded.
9. `.rooted` rests on scalar-injection conjuncts.

**Note**
1. Softmax-coupling invariance is in the docstring but not in the theorem.
2. The `twoOscMotherEnergy` inventory claim holds only for Theorem 1.
3. The `det(Q) = −1` conjuncts are bare existence facts, never applied.
4. The flat baseline is an equal-weight sum.
5. `invTempW30` monotonicity is hypothesised on `g`-values.
6. The Sherman–Morrison inverse identity is unproved, and the trichotomy is definitional.
7. The registry is not refreshed and the `gen_views` gates are unrecorded.

## Severity counts

- `Blocker (P0): 0`
- `Major (P1): 4`
- `Minor (P2): 9`
- `Note: 7`

## Verdict: **`REQUEST_CHANGES`**

All four Majors can be closed by correcting the header and `NodeMeta` titles, without touching proofs. Stronger fixes would be:
- an `n`-fold push/pop law for `n ≤ L − 1`;
- a reversed-outcome or expected-NLL conjunct for the Fisher witness;
- an `n`-fold uncut-echo law, `zᵀ Pₙ z = s/(1 + n s) → 0`, to give the `ReafferentCut` clause content;
- exporting `loheTrajW30 … τ = z₀` in the Theorem 1 headline.

I also saved a short remediation summary to the plan file at `~/.claude/plans/you-are-a-ruthless-smooth-tide-of-97763527-4a95-44c4-914e-25192a7de2f5.md`; nothing in the repository was modified.
