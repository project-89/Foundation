# Claude Fable 5.2 Audit (R2) — Lean 4 Module 22 (`FoldCoreVirtualMemoryLaws.lean`)

- **Model:** `claude-fable-5-2`
- **Target SHA-256:** `8adc410d3021c5ca58c114d8a539af44c1e1e7af06ccb5566e2bb9ba366a345a`
- **Date:** 2026-11-29

---

**VERDICT: CONDITIONAL PASS (0 P0, 1 P1).** All five Round-1 P1s are closed and the mathematics is sound, but v2 has one new blocking item: the receipt shows a linter warning while the header claims "zero warnings".

**What I could not check:** this session has no shell or file access. I did not recompute the SHA-256, re-run `lake env lean`, open Module 20, or run the `AGENT.md` sync scripts. The receipt and the Module 20 excerpt are taken as given. The warning position `299:9` lands exactly on the `hpos` binder in the pasted source, so source and receipt agree.

## Remaining blocker

**P1-6 (new). The build is not warning-free, and the header says it is.**
- The receipt reports a warning at `299:9`: variable `hpos` is not explicitly referenced.
- The header states "Zero `sorry`, zero warnings", and your criterion 4 requires zero warnings. Round 1 recorded no warnings, so this is a regression.
- Line 299 is `have hpos : 0 < W_blks * B := Nat.mul_pos hW hB` inside `hQ_lt` (Theorem 2). Soundness is unaffected.
- **Fix:** delete that line. By hand, `omega` closes `k*B + (t - sHot) < W_blks*B + k*B` from the two anonymous facts above it (`sHot ≤ t` and `t + 1 - sHot ≤ W_blks*B`).
- Then re-run for a clean receipt on the new SHA. I have no other blocking items.

## Round-1 P1 closure

| Item | What v2 did | Status |
|---|---|---|
| P1-1: STE overclaim in 3(b) | Added the conjunct `blockShiftLSE s U 0 = Real.log (∑ j, Real.exp (s j))`. Stopgrad wording is gone; the parenthetical is marked "motivation only". Boundary (iii) gives the attention-output derivative `P_U (1 − P_U)(μ_U − μ_rest)`, which I re-derived. | Closed |
| P1-2: slot count omitted `k` | Option A taken: `hotKVSlots` now has the `k * B` term. `coldBlocks` is renamed `blockCeiling` and described as a conservative bound. The witness is restated as 131,072 / 2,368 = 2,048/37 ≈ 55.35 ∈ (55, 64). | Closed |
| P1-3: no boundary for Theorem 2 | Boundary (v) added. Its lag formula `(t − sHot) + (k − m)B − o` is correct. "Chronological" is replaced by "rank-then-offset" in the header, docstring and title. | Closed |
| P1-4: node 3 title | Title now matches the signature: `0 < B`, `zUnfold`/`attnUnfold`, "every δ", and the `δ = 0` value. No `softmaxAttn`. | Closed |
| P1-5: header 4(a) phantom bound | Phrase deleted. | Closed |

## P0: none

I re-checked the changed parts by hand:
- **Theorem 4 with the `k` term:** the constant is now `C = L_loc·W_loc + G·(W_hot + kB + 1)`. The gap identity `LB/G − LT/(C + GT/B) = LBC / (G(C + GT/B))` and the threshold `T > LB²C/(G²ε)` still hold.
- **Witness numerals:**
  - `blockCeiling 16 16384 = 1024`, and `4·32 + 2·(64 + 32 + 1024) = 2368`.
  - `sHot 16 4 1000000 = 62497·16 = 999,952`.
  - `rebaseQ = 32 + 48 = 80`, `rebaseHot = 32 + 8 = 40`, and the lag is 40.
- **New conjunct 2(c):** `rebaseUnfold < k*B ≤ rebaseHot ≤ rebaseQ` holds, including rank 0 and `k = 1`.
- **Round-1 edge cases** (`t = 0`, `B = 1`, `W_blks = 1`, `U = ∅`, `U = univ`, `M = 0`) are unaffected by the edits.

## P2: non-blocking

1. Title 5 says "2048/37 ∈ (55, 64) approaching 64x". The ratio at `T = 16,384` is 55.35; exceeding 63 needs `T` ≈ 161k, and the proof's `T₀` is about 164,866. Say "> 63 for all T ≥ T₀" instead.
2. The 3(b) parenthetical labels two proven conjuncts as "not formalized". Only the stopgrad object is unformalized. This understates, which is harmless.
3. Boundary (iv) says `blockCeiling` bounds `bHot`. That is true for `0 < W_blks` (since `bHot ≤ t / B`), but no lemma proves it. Add one line or "(not proved here)".
4. Theorem 2 is stated per fixed `t`. When `sHot` advances by `B`, every hot key's re-based position drops by `B`; reuse of pre-rotated cached keys across a slide is not formalized. Add this to boundary (v).
5. Decorative hypotheses remain:
   - `j ≤ t` in Theorem 1(2).
   - `sHot ≤ j` in the hot-key span bound and in the first half of 2(c).
   - `max W_loc W_hot ≤ T` in 4(1), which holds for every `T`.
   - `hsum`, which only feeds `0 < L`.
6. The decl names `monoid_…` and `…compression_ratio…` keep labels that the boundary and titles disclaim. Header Part 2 says "`k` unfolded slots" where it means `k` unfolded blocks.
7. The pair `(1, 5)` and the length 54 appear in the docs but are implied, not explicit conjuncts.

## NodeMeta and axioms

| Field | Result |
|---|---|
| `decl` | All five name literals resolve |
| `rung := 0`, `kind := .proven`, `root := .mathematics` | Correct |
| `imports := []` | Correct; the Module 20 lemma is a proven dependency |
| `title` | All five match their signatures (node 5 wording: P2-1) |
| `paper` | Self-referential path; acceptable |
| Axioms | Per receipt: `[propext, Classical.choice, Quot.sound]` on all five, no `sorryAx` |
| Warnings | **One (`hpos`, 299:9): fails the gate, see P1-6** |

**VERDICT: CONDITIONAL PASS (0 P0, 1 P1)**
