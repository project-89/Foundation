# Module 21 Round-2 sign-off: `IsotropySNRTradeoffLaws.lean`

**Verdict: UNCONDITIONAL PASS** for SHA-256 `2b1a976b12dcc15b1eea02665d04af994e7f9952c4755c1ec3b36db53d1b81aa`, axiom basis 5/5 `[propext, Classical.choice, Quot.sound]`, 0 `sorryAx`.

Both Round-1 P1 items are resolved and the renamings and comment rewrites introduced no new P0 or P1. One correction to the brief: the P2 list is not fully cleared, because one sub-item of P2-9 (`paper :=` self-referential) is unchanged. It was optional in Round 1 and does not affect the verdict.

## What this audit could not check

- **Hash, line count, compile:** this session has no shell or file access, so I did not recompute the SHA-256 or the 862-line count, and did not re-run `lake env lean`. The verdict is on the pasted text; its binding to the hash is your attestation.
- **Transcript:** it carries the v2 theorem names, so it post-dates the renaming, but nothing in it ties it to the hash. Zero warnings rests on it being the complete output.
- **Diff against v1:** the v1 source is not in this session. I re-derived the truth of all five statements from the v2 text instead of diffing.
- **Registry scripts:** the coherence_lattice bootstrap scripts were not run.

The Round-1 gap on Module 18 is now closed. The supplied definitions are the shapes I had inferred, and `matTrace_diagonal` and `matFrobSq_diagonal` unfold them correctly.

## P1 items — both resolved

**P1-1 (HARD BOUNDARY (i)).** The boundary now describes the model the Lean proves:
- **Noise:** `noiseCov D sig2 = sig2 · I_D` on all `D` modes including inside `S`, so `totCov` has `s2 + sig2` on `S` and `sig2` on `Sᶜ`. This matches the defs and `filtCov_eq_diagonal`.
- **Whitening:** raw `(1, 1)` is stated to be already noise-whitened, and "whitening" means total-covariance whitening (`W C W = c · I_D`).
- **Filter scope:** Parts 1, 2 and 4(b–d) are limited to positive two-zone filters, with general diagonal weights only in 4(a).
- **Maximizer:** uniqueness is claimed only within that family, up to common positive scale. That is what the iff conjunct of Theorem 1 gives.

**P1-2 (shrinkage filter).** The filter is renamed `wShrinkS/N` and its weights `√(λ/(λ+μ))` are stated in the header, the docstrings and boundary (iii).
- **Wiener boundary:** (iii) says it is not the MMSE Wiener filter `(s2/(s2+sig2), 0)`, which zeroes `Sᶜ` and lies outside the positive family. That is correct for this model.
- **Scoping:** the "beats raw" claim is limited to `traceSNR`, and 4(d) states the opposite ordering in `matPR`.
- **The general claim in (iii) is true:** `wS > wN > 0` gives `γ > 1`, so Theorem 2 conjunct 2 puts `traceSNR` above raw and conjunct 4 puts `matPR` below it.

## P2 items — 8 resolved, 1 partly

| # | Round-1 item | Status in v2 |
|---|---|---|
| 1 | 4(a) hypothesis mismatch | Resolved: header and docstring quantify over any `k : Fin D` with `w k = 0` and `u`, `v` agreeing off `k`, as the Lean does |
| 2 | Five names in a "four-tier" list | Resolved: four filters named, zeroing listed separately |
| 3 | Omitted positivity hypotheses | Resolved: header 2(c), header Part 3 and NodeMeta titles 1–4 now carry them |
| 4 | `ncNoiseToSignal` is a definition | Resolved: "defines", boundary (ii), and "algebraic" in the title and theorem name |
| 5 | "Non-vanishing floor" | Resolved: "SNR-uniform strict lower bound at fixed `n`", with the `n → ∞` caveat |
| 6 | "Saturation ceiling" | Resolved: "uniform strict upper bound" |
| 7 | Unformalized glosses | Resolved: all four removed or restated in the Lean's form |
| 8 | "Full whitening" | Resolved: boundary (i) |
| 9 | Minor (7 sub-items) | 6 of 7 resolved; `paper :=` still points at the file itself |

On the open sub-item: `Meta.lean` describes `paper` as the "source doc establishing this node". For a self-contained `.mathematics` node the Lean file is arguably that source, so this is acceptable if it is the house convention. I could not check what Modules 1–20 do.

## New issues

**P0: none. P1: none.**

- **Renames:** all three are applied consistently at the declaration, the Theorem 5 call sites, the NodeMeta name literals and the `#print axioms` lines.
- **Residue:** no `wWiener` identifier remains; "Wiener" appears only in boundary (iii).
- **Source scan:** no `sorry`, `axiom`, `native_decide`, local instances or notation overrides.

Optional notes, none worth a refreeze on its own:

1. **NodeMeta title 4** says "arbitrary u,v differing on k". The Lean hypothesis is that `u`, `v` agree off `k` and `w k = 0`; the title leaves the weight condition implicit in "zeroing".
2. **Boundary (iii) citation.** "By Theorem 2(2)" supports the `traceSNR` half; the "(at lower `matPR`)" parenthetical needs Theorem 2(4). The header labels parts with letters and the docstrings with numbers, so "2(2)" is header item 2(b).
3. **Basis invariance** (in v1 too, not flagged in Round 1). Every matrix is diagonal in the fixed coordinate basis, and "eigenbasis" is a reading of that. Invariance under orthogonal change of basis is not formalized; one line in boundary (i) would say so.
4. **Labels.** "centroid" and `nc` survive in identifiers with no prose explanation; boundary (ii) covers the substance.
5. **"Tikhonov".** The weight is the square root of the standard Tikhonov factor `λ/(λ+μ)`. The formula is explicit, so there is no ambiguity.
6. **`u ≠ v` in Theorem 5** is read off the literals (3 vs −3 at index 0); it is not a conjunct.

## Statements, axioms, NodeMeta

- **Truth:** all five statements re-derived from the v2 text. The algebra and the witness values (D=256, r=8, n=112, s2=9, sig2=1, μ=1) match the Round-1 hand checks, and Theorem 5 instantiates every hypothesis set of Theorems 1–4.
- **Axioms:** the transcript shows exactly `[propext, Classical.choice, Quot.sound]` for each of the five theorems, with no `sorryAx` and no `Lean.ofReduceBool`.
- **NodeMeta:** all five use valid fields and constructors. `kind := .proven`, `root := .mathematics`, `rung := 0` and `imports := []` are each correct under `Meta.lean`. Titles match the Lean apart from note 1.
