# Round-2 audit of Module 18: `OutOfSampleSpectralTransferLaws.lean` (final sign-off)

## Verdict: UNCONDITIONAL PASS

The v2 source as pasted has no P0 and no P1. Both Round-1 P1 items are fixed, nine of the ten P2 items are closed, and all 8 statements are true and non-vacuous on my by-hand read. Nothing in the file has to change for this hash to be registered.

One correction to the remediation summary: P2-7 (`imports := []`) was not touched, so the record should say "all P2 items except P2-7", not "ALL".

**What I could not check:** this session has no shell or file tools.
- I did not run `lake env lean`, recompute the SHA-256, count lines, open `Foundation.Meta`, or run the `AGENT.md` registry scripts.
- I could not confirm the Round-1 file is preserved, and I did not write `docs/FABLE52_REVIEW_MODULE18_R2_FINAL_APPROVAL_2026-11-29.md`. This reply is the report text for you to save.
- The verdict attaches to the source pasted in this message. Compile status rests on your transcript.

## 1. Round-1 items

| Item | Status | What v2 shows |
|---|---|---|
| P1-1: 4a title | Fixed | The title now says "for M with strictly positive diagonal (∀ i, 0 < M i i)". My two counterexamples no longer apply. |
| P1-2: boundary (ii) | Fixed | (ii) separates 4a's pointwise gap from 3a's floor-dependent ceiling and says `comm ≠ 0` does not give the floor. (iii) declares the kernel/eigenbasis dictionary unformalized. The 4a docstring opening has no dictionary language. |
| P2-1: sharpness | Fixed | 3b conjunct 4 is literally `matPR (diagCong (fun _ => 1) (equiMat D r)) = D / (1 + (D - 1) r^2)`. |
| P2-2: adjectives | Fixed | `∀ i j, i ≠ j → equiWhitener D r i j < 0` is exported. "Full rank" and "M^(-1/2)" are gone. |
| P2-3: `0 < offDiagFrobSq M` | Fixed | It is a literal conjunct, outside the positive-diagonal hypothesis. |
| P2-4: 2b "ceiling" | Fixed | Renamed to "value". The `gStar` caveat is in the header, the docstring and (ii). |
| P2-5: Theorem 5 | Fixed | See section 2. |
| P2-6: titles | Fixed | The 2a, 2b and 3a titles carry `0 < D` and the positive diagonal. |
| P2-7: `imports := []` | Not changed | Still `[]` on all 8 nodes. I still cannot see `Foundation.Meta`. |
| P2-8: empirical sentence | Fixed by removal | The sentence is gone. (iii) now disclaims any link to retrieval accuracy. |
| P2-9: 4a wording | Fixed | Docstring item 3 reads "Upper bound on commutator / lower bound on off-diagonal energy". |
| P2-10: `matPR` functional | Fixed | (i) names the literal trace/Frobenius functional and says the eigenvalue identity is not formalized. |

## 2. Changed statements, rechecked by hand

- **3b sharpness:** trace is `D` and squared Frobenius norm is `D(1 + (D−1)r²)`, so the stated equality holds.
- **3b non-diagonality:** the off-diagonal entry is `b = (c − a)/D` with `c = (1+(D−1)r)^(-1/2)` and `a = (1−r)^(-1/2)`. Since `1 − r < 1 + (D−1)r`, `c < a` and `b < 0`.
- **4a:** the reordered fifth conjunct is true as stated.
- **Theorem 5, part 2:** `M_s` has diagonal (1, 4, 9), so `gStar_s = (1, 1/2, 1/3)` and the 2b instance is no longer the identity filter. The weights at `![1,2,3]` are (1/14, 4/14, 9/14). The sum of squared correlations is 9/2, giving `matPR = 2 < 3`. The Hadamard conjunct exports the formula; its value 8/5 (my computation) is not stated.
- **Theorem 5, part 3:** `5 / (1 + 4·(1/4)) = 5/2` and `1/r² = 4 < 5`, so the ceiling is now below `D`. The `W₅` off-diagonal entry is `(1/√3 − √2)/5 ≈ −0.167`.
- **Theorem 5, part 4:** commutator Frobenius 3, and `3/4 ≤ 3/2`.
- **Coverage:** all seven general theorems are invoked in the Theorem 5 proof, and the 1a, 2b and 4a biconditionals are each instantiated.

## 3. Residual notes (none blocking, all P2 or lower)

1. **`L` in 4a (I did not raise this in Round 1).**
   - The NodeMeta title uses `L` without saying it bounds `|lam i − lam j|`. Read with `L` arbitrary, the inequality fails: `lam = ![0,1]`, `M` all ones, `L = 1/2` gives `2 ≤ 1/2`.
   - In the Lean, `0 < offDiagFrobSq M` and the PR-collapse conclusion sit inside `∀ L, 0 < L → (∀ i j, |lam i - lam j| ≤ L) → …`, though neither depends on `L`. The title and boundary (ii) state them without `L`.
   - Such an `L` always exists for finite `D`, so the prose is true. It is a one-step corollary, not the literal conjunct, which is the same grade as Round-1 P2-3 and P2-6.
   - When the file is next touched, add "for any `L` bounding `|lam_i − lam_j|`" to the title, or hoist the two `L`-free conclusions out of the binder.
2. **P2-7 is still open.** If earlier modules use `[]` for same-file dependencies, it is closed by convention and the record should say so. Otherwise six nodes need entries: 1b uses 1a; 2b uses 1a and 2a; 3a uses 2a; 3b uses 3a; 4a uses 1a; 5 uses all seven.
3. **"`gStar` maximizes `diagPR`".** This is 1b composed with 2b(a), not a conjunct; it is true. "The single filter `gStar`" in (ii) reads as unique, but the maximizers are exactly the positive multiples of `gStar`. `matPR` is unchanged by that scaling, so nothing downstream is affected.
4. **Cosmetic leftovers.**
   - The inline comment in Theorem 5 still says "Non-commuting commutator lower bound".
   - The 3b title leaves `g` unquantified. This is harmless: for `equiMat` the bound holds for every real `g`.
   - The 3b name says `spd`, but symmetry of `equiMat` is not a conjunct.

## 4. Axioms

The pasted transcript shows 8 of 8 lines as `[propext, Classical.choice, Quot.sound]`. The names match the v2 declarations, including the three renames. There is no `sorryAx`, no `Lean.ofReduceBool`, and no error or warning line in the paste. This is consistent with a pass, on the transcript's authority and not mine.

Because three registered names changed, grep the registry and docs for the old names. A single-file `lake env lean` run will not catch stale references elsewhere.

## Recommendation

Register this hash as it stands. The residuals are prose and metadata; every edit means a new hash and a new run, so fold them in the next time the file changes for another reason.
