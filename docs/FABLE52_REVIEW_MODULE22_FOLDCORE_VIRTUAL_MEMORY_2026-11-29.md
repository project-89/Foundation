# Claude Fable 5.2 Audit (R1) — Lean 4 Module 22 (`FoldCoreVirtualMemoryLaws.lean`)

- **Model:** `claude-fable-5-2`
- **Target SHA-256:** `e7fad17f4c467e7ab93509adf85d8556b1c049a85889717aadcead1f32b195c5`
- **Date:** 2026-11-29

---

**Result: CONDITIONAL PASS (0 P0, 5 P1).** All five signatures are true as stated with satisfiable hypotheses; every blocking item is in the prose, a title, the boundary, or the slot accounting, and none needs a proof change.

**What I could not check:** this session has no shell or file access. I did not recompute the SHA-256, re-run `lake env lean`, open Module 20, or run the `AGENT.md` sync scripts. The receipt and the Module 20 excerpt are taken as given. I checked every statement and proof by hand and found nothing that contradicts the receipt.

## P0: none

Mathematics and edge cases, checked by hand:

- **Theorem 1:**
  - `t = 0` gives `bHot = 0` and hot length 1.
  - `B = 1` gives hot length `min (t+1) W_blks`.
  - `W_blks = 1` gives hot length `t % B + 1`.
  - During warm-up the cold side is `Fin 0`, so the `∃!` branch is false and `sHot = 0 ≤ j` holds.
  - Both `0 < B` and `0 < W_blks` are needed; `W_blks = 0` gives `sHot > t`.
- **Theorem 2:** `sHot ≤ j` is load-bearing for the lag identity because of truncated subtraction. `k = 0` is fine.
- **Theorem 3:**
  - `0 < B` is load-bearing: `Real.log 0 = 0` would give an empty block mass `exp s_b`.
  - `Z > 0` even at `M = 0`, so there is no `0/0` junk equality.
  - `U = ∅` gives mass 0 and `U = univ` gives mass 1, so the non-strict bounds are correct.
- **Theorem 4:** the gap identity `LB/G − LT/(C + GT/B) = LBC / (G(C + GT/B))` and the threshold `T > LB²C/(G²ε)` are correct. `W_hot < W_loc` is handled by `max`. `T < max W_loc W_hot` is outside the statement.
- **Theorem 5:** all numerals check: 2, 32, (1,5), 54, 80 < 96, 2304, 512/9.

## P1: blocking

**P1-1. Part 3(b) asserts straight-through-estimator behaviour as proven.**
- The header's "WHAT IS PROVEN" says a perturbation `δ = r − stopgrad(r)` "preserves the forward pass identically while propagating exact block-mass-weighted gradients". The theorem docstring says "the forward log-partition is unchanged" at `δ = 0`.
- The signature proves only `HasDerivAt` of the log-partition in a scalar `δ`, plus `0 ≤ mass ≤ 1`.
- There is no conjunct `blockShiftLSE s U 0 = Real.log (∑ j, Real.exp (s j))`, no stopgrad object, and nothing about the attention output.
- The derivative of the attention output in `δ` is `P_U (1 − P_U)(μ_U − μ_rest)`, not `P_U`, so "block-mass-weighted" holds for the log-partition only.
- **Fix:** add the `δ = 0` value conjunct (one `simp`), and reword the parenthetical as "motivation only, not formalized".

**P1-2. The Part 4/5 slot count leaves out the unfolded blocks that Part 2 introduces.**
- `hotKVSlots` has no `k` term, yet title 5 lists `k=2` and reports "hot-KV compression 512/9 ∈ (56, 64)".
- Adding the `L_glob_own * k * B = 64` exact slots gives 131072/2368 = 2048/37 ≈ 55.35, below the advertised 56.
- `coldBlocks B T = ⌈T/B⌉` is also not Part 1's cold count: at `T = 16384` it is 1024, while `bHot 16 4 16383 = 1020`. This overcount is conservative, but the name is wrong.
- **Fix, option A:** add the `k` term and restate the witness. The Theorem 4 bound and asymptote survive, since it is a constant.
- **Fix, option B:** keep the formula, add a boundary line excluding the unfold working set, and drop `k=2` from the compression clause of title 5.

**P1-3. HARD BOUNDARY has no entry for Theorem 2.**
- Only query-to-hot-window lags are preserved. A query-to-unfolded lag is `(t − sHot) + (k − m)B − o` against a true lag of `(t − sHot) + (bHot − b)B − o`. These agree only when the unfolded blocks are the last `k` cold blocks.
- There is no map from rank `m` to a real block index, and no `k ≤ bHot`. "Strict chronological ordering" is therefore rank-then-offset ordering plus an unformalized convention.
- Folded summary slots get no position in this frame. The "length-independent bounded rotary span" covers the query, hot keys and unfolded keys only.
- **Fix:** add boundary (v) saying this, and change "chronological" to "rank-then-offset" in the title and docstrings.

**P1-4. Node 3 title does not match the signature.**
- It names `softmaxAttn`, which does not exist; the definitions are `attnUnfold` and `attnFold`.
- It drops `0 < B`, without which the claim is false as formalized.
- "`HasDerivAt … δ ∈ [0, 1]`" reads as a restriction on `δ`.
- **Fix:** "…for 0 < B, replacing B identical entries by one slot (s_b + log B, v_b) gives zUnfold = zFold and attnUnfold = attnFold; for 0 < L and every δ, HasDerivAt (blockShiftLSE s U) (blockShiftMass s U δ) δ with blockShiftMass s U δ ∈ [0, 1]".

**P1-5. Header 4(a) claims an "exact upper bound on `hotKVSlots` in terms of `T / B + 1`".**
- That bound exists only as a local `have` (`hhot_le`) and in the unregistered `coldBlocks_bounds`. It is not in the registered signature.
- **Fix:** delete the phrase or add the conjunct. This is the lightest of the five.

## P2: non-blocking

1. Theorem 2's ordering clause puts `rebaseUnfold < rebaseHot` behind `m₁ < m₂`. Rank 0, and all of `k = 1`, never get it from the statement. Add `k * B ≤ rebaseHot`, or split the chain.
2. The lag witness at `t = 85, k = 2` is the identity re-basing: `k*B = sHot = 32`, so `rebaseQ = 85`. Use `t = 1_000_000, j = 999_960`, which gives 80 − 40 = 40.
3. Some hypotheses are decorative. `j ≤ t` in Theorem 1(2) is unused (`intro j _`). Theorem 2(2a) is `Nat.add_sub_add_left`. The docs list `m < k`, `o₂ < B` and `0 < M`, which are not in the signatures; the docs understate, which is harmless.
4. In Theorem 4, `hsum`, `hLoc` and `hWloc` only feed `0 < L` and positivity. The assumption that the remaining layers hold zero slots sits in the definition of `hotKVSlots`, produces the `L/L_glob_own` factor, and is missing from boundary (iv).
5. Theorem 4(1) holds for every `T`, so the hypothesis `max W_loc W_hot ≤ T` could be dropped; title 4 already omits that range.
6. "Monoid" is a label only: no associativity or fold-of-folds law is proved.
7. Boundary (ii) should say "uniform" means the post-RoPE logit and that the scope is one query, one head, one layer. Content-identical tokens at different offsets are not uniform under rotary keys.
8. `attnUnfold` and `attnFold` are bespoke closed forms, not instances of a general softmax over `Fin (M+B)`.
9. The asymptote has no rate in the signature. At the witness, 63× needs `T` ≈ 129k and the proof's `T₀` is 132,097; at `T = 16,384` the ratio is 56.9.
10. Title 5 omits `W_blks = 4` and says "compression" where it means slot ratio. I could not confirm "FoldCore" matches a real config; cite it in `paper` or call it illustrative.
11. Code hygiene:
    - `h2r` and its `rw` in `coldBlocks_bounds` are dead.
    - `_hs_le` and `_hspan` are underscore-named but load-bearing.
    - The header omits that Module 20's theorem is reused.
12. Parts 1, 2 and 4 fit `.controller` ("bookkeeping") as well as `.mathematics`. Neither hides rooting debt; match Module 20's choice.
13. Witness part (3) only specializes ∀-statements, so it shows the hypotheses are satisfiable and nothing more.

## NodeMeta and axioms

| Field | Result |
|---|---|
| `decl` | All five name literals resolve to the theorems in the namespace |
| `rung := 0`, `kind := .proven` | Correct |
| `root := .mathematics` | Acceptable (see P2-12) |
| `imports := []` | Correct: no external hypotheses; the Module 20 lemma is a proven dependency |
| `title` | Nodes 1 and 4 fine; node 2 needs P1-3 wording; node 3 fails (P1-4); node 5 fails (P1-2) |
| `paper` | Self-referential path; acceptable |
| Axioms | Per receipt: `[propext, Classical.choice, Quot.sound]` on all five, no `sorryAx`, empty stderr, no warnings |

**VERDICT: CONDITIONAL PASS (0 P0, 5 P1)**
