## Verdict: **REVISE** (0B / 0S / 1m)

All 19 R1 findings are closed: Opus S1–S2 and m1–m9, Neon S1–S2 and m1–m6. The trust boundary is clean and nothing regressed. One new minor keeps this from a clean approval: the Turn-2 recovery branch of 4(b1) is labelled "coupled into `loheRHS`", but unlike every other coupling clause it doesn't export the `loheRHS` equation. The fix is three proof terms and nothing else needs re-auditing.

Nothing was written in either repository. The only file I created is a scratch compile log in `/tmp/w26r2/`. This session had no Write or ExitPlanMode tool, so the report is here and no plan file was written.

---

### Live kernel and tool receipts

| # | Check | Result |
|---|---|---|
| 1 | `git rev-parse HEAD` / `git status --short` / `git diff 78f7df66..2badfd85 --stat` | `2badfd85804fd73ff5e6361427810431e6045728`; worktree clean before and after. 2 files changed (+830/−463): the module and `generated/registry.yaml`. The frozen Wave 24/25 files and `Foundation.lean` are untouched. |
| 2 | `lake env lean Foundation/Rung0_Substrate/FactualCap….lean` | No output at all (0 errors, 0 warnings), **EXIT=0**, 25.6 s. The file sets `linter.unusedVariables.analyzeTactics true`, so no named hypothesis goes unused. |
| 3a | `#print axioms` on the 5 theorems plus the public `twoOsc_tie_freeze` and `coActiveEq_nonneg` | All 7 report exactly `[propext, Classical.choice, Quot.sound]`. I fed the source plus the checks through `--stdin`, so the declarations were freshly elaborated rather than read from an olean. |
| 3b | `ci.type.getUsedConstants` scan on the same 7 | `PRIVATE=[] FORBIDDEN=[] AXIOM_CONSTS=[] UNSAFE=[]` for all 7. Thms 1, 2, 3 and 5 name `loheRHS` directly. Thm 4 names `loheRHS`, `slCanonFlow`, `inhEnergy` and `inhForce`. The R1 `_private.…coActiveEq_nonneg` leak is gone. |
| 3c | Registry vs. `NodeMeta` (`python3 -I`) | 2650 rows, `node_count: 2650`, sorted. All 5 Wave-26 rows match their `NodeMeta` records byte for byte on title, imports, root, rung and kind, with `sorry: false` and the allow-listed axioms. |
| 4 | Forbidden-token grep | No hits for `sorry`, `admit`, `axiom`, `unsafe`, `implemented_by`, `native_decide`, `extern`, `opaque`, `maxHeartbeats`, `/Users/`, or `linter.*false`. The `private` hits are all helper lemmas, none of which reach a registered type (3b). The only `_` discards in `intro`/`obtain` lines are instance binders or destructuring patterns. |
| 5 | `PYTHONDONTWRITEBYTECODE=1 ./foundationctl check --strict` | `PROGRAM CHECK PASS: 31 claims, 21 packets, 2542 events, 18 organs, 2650 Lean nodes`, **EXIT=0**. I first confirmed `cmd_check` contains no write calls. |
| P | Adversarial probes, via `--stdin` | **P1:** the three eigenvectors are pairwise orthogonal and nonzero. **P2:** all 9 entries of `slCompJac` match my hand-derived Jacobian. **P3:** an independent proof, not using the file's lemma, of ∂F₀/∂z = 0 and ∂F₂/∂z = μ₃ − 2γμ/(1+γ). **P4:** `capPenalty 0 4 conf bank = 0`, so the `1 ≤ p` guard is load-bearing. **P5:** the raw-leak hypothesis in 3(d)(i) can be satisfied. **P6:** read off the registered theorem, the anti-symmetric direction gives F₀ → −2(1−γ)μ/(1+γ) and F₁ → +2(1−γ)μ/(1+γ), so there is no factor-2 error. All probes compile with 0 errors. The first two runs hit errors in my own probe tactics; the final run exited 0. |

### Theorem 4(b3) Jacobian, checked by hand and by kernel

Write `fᵢ = μᵢxᵢ − xᵢ³ − γxᵢ∑_{j≠i}xⱼ²` and evaluate at `a* = (a, a, 0)`, where `a² = μ/(1+γ)`:

| | ∂/∂x₀ | ∂/∂x₁ | ∂/∂x₂ |
|---|---|---|---|
| f₀ | μ−3a²−γa² = **−2a²** | **−2γa²** | −2γx₀x₂ = **0** |
| f₁ | **−2γa²** | **−2a²** | **0** |
| f₂ | **0** | **0** | **μ₃ − 2γa²** |

- **Rows match the code.** These are exactly the rows of `slCompJac` (L1453–1456). The `∀ v i, HasDerivAt` statement (L1869–1871) is proved by exact polynomial expansion in δ, and I checked the δ² and δ³ coefficients by hand.
- **Eigenvalues.** On (1,1,0) the eigenvalue is −2a²(1+γ) = **−2μ**. On (1,−1,0) it is **−2(1−γ)μ/(1+γ)**. On (0,0,1) it is **μ₃ − 2γμ/(1+γ)**.
- **Spanning.** `∀ u, u = …` holds, which also forces all three vectors to be nonzero.
- **Witness.** At (1, ½, ½) the values are −2, −2/3 and ½ − 2/3 = −1/6. The theorem instantiates them as genuine `HasDerivAt` eigenvector equations (L1896–1907), not as bare numerals.

---

### R1 closure table

| ID | Status | Evidence |
|---|---|---|
| **Opus S1** (factor 2) | CLOSED | −2(1−γ)μ/(1+γ) in the statement (L1876), docstring, SCOPE and registry. The witness value is −2/3. P6 confirms it component by component. |
| **Opus S2** (full 3D unproved) | CLOSED | Complete directional Jacobian for all `v`, `i`, plus a spanning eigenbasis and the three eigen-equations. Off-block zeros proved (P2, and P3 independently). |
| Opus m1 (unused `1 ≤ p`) | CLOSED | Dropped from (b)(i). It now drives the strict `< 0` in (b)(ii) via `pow_lt_one₀ … (by omega)`. P4 shows it is load-bearing. |
| Opus m2 (dead α_Q/dip, hflip, unconnected Q₂) | CLOSED | `hflip` removed. Both hypotheses are now used in `0 < Q_crit` and in the iff. Q₂ feeds `g_v2`/`g_n2`/`q₂` in both the persistence and the recovery branch. |
| Opus m3 (k > D, labels) | CLOSED | `weightedMean w` generalization. k ≤ D disclosed (L180–182, L2284). SCOPE says "deterministic … not a stochastic variance" and "without formalizing an SVD Procrustes solver". |
| Opus m4 (private in type) | CLOSED | `coActiveEq_nonneg` is public (L1433). The scan in 3b finds no private constants. |
| Opus m5 (lead-2 invariance) | CLOSED | `g_lead2_Q`, `q_lead2_Q` and `∀ τ, q_lead2_Q τ = q_lead2 τ` added (L935, 939, 941). |
| Opus m6 (uninformative junction freeze) | CLOSED | Now covers any `x` and any shift α•u_junc. It is contrasted with raw `d_raw` leakage: `g_base < g_shift`, `−‖loheRHS‖² < 0`, `re → 1`, `imI → 0` when `0 < α⟨u_junc, d_raw⟩`. P5 shows that hypothesis can be satisfied. |
| Opus m7 (unconnected 4(c)) | CLOSED | Turn 0/1/2 witnesses use the real `clauseChargeStep`/`clauseEffScore` definitions at λ = 3/4 (persistence) and λ = 1/4 (recovery). The 3-mode witness gives genuine `HasDerivAt` equations. |
| Opus m8 (`α•K_0`, equivariant wording) | CLOSED | L10 and L874 now read `α•k_topic`. The Thm 1 title says "invariant". Thm 3 keeps "equivariant", which is correct for `weightedMean` and `centeredEmb`. |
| Opus m9 (third private copy) | CLOSED | Public `twoOsc_tie_freeze` (L262). The "zero duplicate" header claim is gone. Wave 24/25 untouched. |
| **Neon S1** | CLOSED | Same evidence as Opus S1 and S2. |
| **Neon S2** (no weights) | CLOSED | Option A: Pythagorean error σ²∑w², strict `< σ²` when 0 ≤ wᵣ < 1, `1/k ≤ ∑w²` with the iff, the `empMean` σ²/k case, and the k = 2 witness (½ vs ⅝). |
| Neon m1 (K_0 typo) | CLOSED | Same fix as Opus m8. |
| Neon m2 (ray vs. global drift) | CLOSED | "strict negative drift along the full transverse ray" appears in every location. |
| Neon m3 (lead-2) | CLOSED | Same fix as Opus m5. |
| Neon m4 (E_base, β=1, `1 ≤ p`) | CLOSED | `E_base` now bound inside (iv)(1). The docstring states `β = 1, E_base = 0` (L522). |
| Neon m5 (Γ_reset, 4(b1), 2(b)) | CLOSED | Independent `(Γ_reset, G_reset)`. The R1 copies of `< 1` (L865/867/872) are removed; the remaining `∃ R φ₀` is a deliberate proof that the hypothesis can be satisfied. |
| Neon m6 (SCOPE notes, 4(c)) | CLOSED | The γ = 1 note is at L149–151, the k ≤ D note at L180, and the 4(c) witness is instantiated. |

---

### Remaining finding (new in R2)

**m1: the Turn-2 recovery branch has no `loheRHS` equation.** It is at L1831–1834 of `reset_oneshot_c0_argmax_equivalence_vs_recurrent_oscillator_separation`, part (b1).
- Under `Q₂ < Q_crit`, the branch exports only `g_n2 < g_v2` and the limits `re → 1`, `imI → 0`.
- The `HasDerivAt q₂ (loheRHS …)` equation, the energy derivative and the strict dissipation appear only under `Q_crit < Q₂`, which can't hold at the same time. So in the recovery regime the registered statement never says that `q₂` solves `loheRHS`.
- The docstring (L1750–1751), SCOPE (L155–156) and registry title all say "each coupled into `loheRHS`".
- This is the same kind of label-vs-Lean gap as R1 Opus m5.
- **Fix:** add the three conjuncts and supply them as `hpack2.ode, hpack2.energy_deriv, hpack2.gt_diss hg2_gt`. `hpack2` is already built at L2025, so this is about three lines.

### Not counted (true, suggested wording only)

- **O1, SCOPE L162–163.** "the zero-phase invariant manifold" doesn't quite fit the full ℝ³ field. The two-sided transverse derivative at a₂ = 0 also samples a₂ < 0, which is a phase-π state, while the Spine identity is proved only for a ≥ 0 (L99–100). The maths is right: the polynomial's derivative equals its one-sided derivative, and the ray clause covers the physical side x > 0. A more accurate phrase would be "real (phase 0/π) invariant subspace; Spine identity on the nonnegative orthant". This wording came from Neon's R1 suggestion.
- **O2.** The header inventory (L63–64) describes `empMean`'s `−σ²/k` as injected, but 5(c) only injects `weightedMean w`. The `empMean` case is the w ≡ 1/k, k ≥ 2 specialization via (b)(ii). The declaration name still says `coherence`/`procrustes`; all prose now discloses this honestly.
- **O3.** The 5(b) identities need only ∑w = 1, so calling the weights "convex" undersells the result. Orthogonality of the eigenbasis holds by definition rather than as an exported conjunct; P1 confirms it.

### Housekeeping

- `…/wave26_factual_oscillator_laws/r2_opus_5_5_xhigh_verbatim.md` contains only a CLI sign-in warning from a failed earlier run, and line 1 of the R1 Opus file has the same warning prepended. Both should be cleaned when this R2 is archived.
- The sign-in expires by **2026-12-06**.
