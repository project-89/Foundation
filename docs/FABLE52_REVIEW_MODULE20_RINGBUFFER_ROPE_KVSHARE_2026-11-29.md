# Round-1 audit: Module 20, `RingBufferRoPEKVShareLaws.lean`

**Verdict: CONDITIONAL PASS.** There is no P0: every Lean statement is true and non-vacuous on my hand check. The prose claims more than the Lean says in six places (P1), and check 3 fails as literally worded, because one of the six axiom lines is a strict subset of the triple.

**Basis.** I worked only from the pasted source and transcript. This session has no shell or file access, so I did not rerun `lake env lean`, recompute the SHA-256, count the 594 lines, or open `Foundation/Meta.lean`. The compile and axiom facts below are the transcript's, not mine.

## 1. Truth and non-vacuity

| Thm | True | Non-vacuous | Notes |
|---|---|---|---|
| 1a | Yes | Yes | All four conjuncts hand-checked. (d) has no instances while `pos < W`, which is correct: nothing is overwritten during warm-up. |
| 2a | Yes | Unconditional | Rotation-transpose identity; (c) is (b) summed over pairs. |
| 3a | Yes | Yes | Denominators are positive since `winLen > 0`. (c) is 2a(c) plus (b). |
| 4a | Yes | Yes, e.g. (8, 4, 2, 32) | The gap is exactly `L·L_loc·W / (L_glob_own·kvSlots)`. `hsum` is used only to get `0 < L`. |
| 5a | Yes | Conjuncts 1–3 | Conjunct 4 is `j ≤ pos → ∃ idx : Fin (pos+1), idx.val = j`, true by definition of `Fin`. |
| 6 | Yes | n/a | Rechecked: 640, 4224, 2048/640 = 16/5, 16384/4224 = 128/33 ≈ 3.8788, which lies between 3.87 and 4. |

## 2. Text versus literal Lean

Everything not listed here matched: the formulas in Parts 1–3, the 4a docstring and node title, and the Part 6 numerics.

**P1 (must fix before this registers as a pass)**

1. **Module title: "GLOBAL-TO-GLOBAL KV-SHARING EQUIVALENCE LAWS".** No theorem states an equivalence about KV sharing. Sharing is never modelled: `kvSlots` has no shared-layer parameter, and "shared layers contribute 0" is a comment on a definition.
2. **"Incremental decode equivalence" and "latest-write invariant".** The module has no buffer state and no write step.
   - Slot contents are defined as `winPos (ringSlot⁻¹ slot)`, not produced by writes.
   - The proof of 3a(c) calls `hperm slotToWin` and would go through for any bijection.
   - What is proven is a single-readout identity: one query, one head, the same `k_raw`/`v_raw` on both sides.
   - The HARD BOUNDARY should say so: no write process, no multi-layer or multi-step decode, cached keys assumed equal to recomputed keys, empty warm-up slots excluded by typing.
3. **Two different moduli in Part 1.** `ringSlot` reduces mod `winLen W pos`, while conjunct (d) reduces mod `W`. The docstring's "hitting the same ring slot (`j % W = …`)" therefore refers to a slot map that is not the defined one. The bridge `(ringSlot hW pos k).val = winPos W pos k % W` is true in both cases but is not in the file.
4. **5a, "Global-to-Global full-history coverage" and "separation".** Conjunct 4 is a `Fin` tautology; its proof uses neither `hW` nor `hpos`, and nothing in it concerns G2G. The docstring's "hence any global layer sharing a local ring buffer cannot attend to any cue at lag ≥ W" has no Lean counterpart, since Part 5 contains no attention.
5. **Theorem 6 claims a permutation-invariance instance that is not there.** The header ("3a shift/permutation") and docstring ("permutation invariance") both claim it. Conjunct (3) contains only shift invariance and the ring equivalence. At `W = 32, pos = 63` the window is 32..63, so `ringSlot` is the identity. No non-identity permutation is witnessed anywhere in the theorem.
6. **Header Part 4 hypothesis scoping.** The header attaches `0 < L_loc` only to (b) and (c), implying (a) and (d) are exported without it. In Lean `hLoc` is a blanket hypothesis on all four. The docstring and node title have this right.

**P2 (imprecision and hygiene)**

- **1a:** (d) exports `j + W ≤ pos` although the proof has the stronger `j + W ≤ winPos W pos k`. The header writes `ringSlot W pos`; the real signature is `ringSlot hW pos`.
- **3a:** the `scale` parameter is in the Lean but absent from the header and docstring formulas.
- **4a:**
  - "Convergence" is the pair (b)+(d), not a `Tendsto`.
  - "Exact convergence" is odd wording, since (b) says the ratio never reaches the limit.
  - `kvSlots ≤ denseSlots` is never exported, so nothing shows the ratio is at least 1.
  - `min T W` is not linked to `winLen`.
- **5a:** conjunct 1 (`0 < winLen W pos`) is not listed in the header or docstring; conjunct 3 is an instance of conjunct 2.
- **6:**
  - The docstring lists `denseSlots = 2048` and `16384`, which are not conjuncts.
  - The (1) latest-write clause is a universal implication whose premise holds at `j = 0` but is not exhibited.
  - 4a(d), 2a(c), 1a(a) and 1a(c) are not instantiated.
  - "L4" is undefined.
- **HARD BOUNDARY (ii):**
  - "Matching exact allocated byte ratios when…" is a positive claim with no Lean counterpart.
  - "Model quality at `T > 96`" implies quality at `T ≤ 96` is in scope, which (i) denies.
  - Neither 96 nor `~5e-6` is anchored to anything in the module.
- **NodeMeta:** nodes 3a and 6 have `imports := []` yet depend on 1a/2a (3a's statement mentions 1a). I could not check what the field means. "Registered" is also unverifiable from this file, which only shows `def`s.

## 3. Axioms

**Not confirmed as worded.** Per the transcript:

- Five theorems (1a, 2a, 3a, 4a, 6) show `[propext, Classical.choice, Quot.sound]`.
- `local_vs_global_kv_share_coverage_separation` (5a) shows `[propext, Quot.sound]`, with no `Classical.choice`.

All six are within the standard set, so the header's "standard axioms only" is accurate. Any receipt should record "5/6 triple, 1/6 subset", not "6/6".

There is no `sorryAx` and no `Lean.ofReduceBool`. The transcript contains only the six axiom lines, which is consistent with 0 errors and 0 warnings, and the source contains no `sorry`.

## 4. Triage and conditions

| Level | Count | Summary |
|---|---|---|
| P0 | 0 | No false, vacuous, or axiom-dirty theorem. |
| P1 | 6 | Items 1–6 above. |
| P2 | 7 groups | Listed above. |

The pass becomes unconditional once the six P1 items are closed. Items 1, 2, 4 and 6 are text-only. Items 3 and 5 can be closed either by weakening the text or by a small Lean addition:

- **Item 3:** add the bridge lemma.
- **Item 5:** move the witness to `pos = 66`, where slot 0 holds window index 29 and `ringSlot ⟨0,_⟩ = 3`, and add one concrete permutation instance.

Any edit changes the hash, so the pass attaches to the revised file after a Round-2 diff check and a fresh `lake env lean` run.
