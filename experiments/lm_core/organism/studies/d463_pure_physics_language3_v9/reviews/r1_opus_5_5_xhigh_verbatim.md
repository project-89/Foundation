I recommend **REJECT / REVISE**. I found no blockers, but two Majors fail the preregistered stopping rule, which requires 0B / 0M. Everything you asked me to verify mechanically checks out live. The problems are in how fresh the sealed test really is and how far the L3-4 claim reaches.

I wrote nothing to the workspace. Reruns used `PYTHONDONTWRITEBYTECODE=1`, pytest ran with its cache off, and seeds ran through the non-writing `--one-seed-hash` mode. File mtimes and `living-mind`'s git status were unchanged afterwards. The Write tool was disabled this session, so no plan file was saved and this report exists only here. The results file on disk is `results_d463.json`; there is no `results_d463_confirmatory.json`.

## What I verified live

| Item | Result |
|---|---|
| 27 locked files (hash + size) | 27/27 match, 0 mismatches |
| 8 cache hashes; sealed-test hash `c4844d28…` | 8/8 match; sealed hash matches the lock, the manifest and the prereg |
| Chronology | Sealed test 7,107 s before the lock; every locked file before the lock; results, REPORT and gallery 1,903 s after; nothing changed after the lock. A solo `-O` rerun takes 85.2 s, so 1,638 s + 3 × ~85 s + load time fits — the lock and the run were run back-to-back |
| Repo heads | living-mind `de936b93` clean; coherence-compression `7360afc6` clean; foundation `72740286` |
| AST gate | PASS (10 core files + 7 study files) |
| pytest, normal and `-O` | 29/29 and 29/29. The tests raise `AssertionError` explicitly (no bare `assert`), so the `-O` pass is meaningful |
| `.npz` accounting | 35,765,667 float + 100,770 int/uint8 = 35,866,437 elements, 136.98 MiB — exact |
| Tuning parity | `registered == best_val_dev` for every constant in L3-1, L3-4 (all 9 comparators), L3-5 and L3-6. Matched threshold 0.365 is the midpoint of 0.35618 and 0.37397 |
| L3-2 / L3-3 settings | Schmitt fixed at (0.30, 0.45); L3-3 uses sigma = 0, `suppress_aff=False`, shared `open_idx`, `corr_thresh = 0.60`; dual chart 0.70/0.30, tau 3.5, `q_w = 0.9935` (`pol_thresh = 3.40230`); residual between polarity and correlation axes 1.08e-19 |
| Evaluator vs d462 | Exactly two changes: the −0.15 offset removed and the `(pos - 1 == start)` guard added |
| MKN-4 isolation | One access point (`d463_voice.py:564-565`), switched off for every C0 and ablation arm. I also found no indirect path through shared organism state |
| Statistics | My own exact Wilcoxon (with Holm and BH) reproduces all 12 contrasts exactly: means, SDs, pos/neg/tie counts, `p`, `p_holm`, `q_bh`. Primaries 6/6; gates 14/14 |
| Gate 18, live | `det(Q128) = det(Q192) = -1`, and all 9 Gate 18 fields are bit-identical to the stored row. My own Householder and Haar reflections stay ≤ 2.8e-14 with 4/4 text parity. A non-orthogonal transform breaks it (error 0.14, 2/4 parity), so the test can fail |
| Seed 46311, live | `python3` and `python3 -O` both give `b410fef8107db696a815346d7c85b83d9aadc5a3d34b063fd362c154d9ae3118`. Seed 46312 under `-O` also matches (`c4702b3a…`) |

The REPORT §4 numbers, the gate table and SPEECH_GALLERY.md all match the results file.

## Major findings

**M1 — The sealed test reuses sentences from earlier evaluation sets that had already been opened.**
- 250 unique sealed-test sentences (11.6% of 2,154) appear word-for-word in earlier LANGUAGE-3 evaluation files. They sit in 44 of the 271 test docs (16.2%).
- The overlap comes from d456's val/test sets (132 and 44 sentences), d455's val/test sets (47 and 26), and `d460_ext_human_cal.json` (4).
- **Cause 1:** `d463_corpus.py:759-772` only excludes d457–d462. But d455 and d456 are completed LANGUAGE-3 confirmatory studies, each with results and a report addendum.
- **Cause 2:** the code looks for `{tag}_ext_cal_holdout.json`. d460's calibration file is named `d460_ext_human_cal.json`, so `if pp.exists()` silently skips it. That leaves 5 test, 6 val and 2 cal doc ids shared with it.
- The real d457–d462 pool is 4,289 ids, not 4,216.
- The literal claim ("0 overlap with 4,216 ids") is true. The description of the sealed test as "fresh zero-overlap" (prereg §1–2, REPORT §1) is not.
- The book-level picture matches:
  - chesterton-ball was the d458 sealed test and the d462 cal holdout;
  - edgeworth-parents was the d459 and d461 test book;
  - austen-persuasion was the d457 and d458 validation book.
- Why this isn't a Blocker: train/test separation inside d463 holds. This is reuse of evaluation data across a nine-iteration program.
- **Fix:** disclose it, then either rebuild the sealed test against the full prior pool and rerun, or add a clearly labelled exploratory analysis that drops the 44 docs.

**M2 — L3-4 only passes because the strongest tuned baseline is left out of the comparison, and the report doesn't say it loses to it.**
- `ValTuned_VectorEMA_128D` beats the 12D SO(12)_self arm on the sealed test, +0.1568 vs +0.1167. The 12D arm wins on only 6 of 20 seeds.
- It also won on val_dev (0.202), and in d462 (0.156 vs 0.093).
- It was excluded from the primary comparison set on a "10.7× larger" rationale that has been preregistered since d462. REPORT §4 calls it a "candid reference" but never says the 12D arm loses.
- The same pattern shows up elsewhere:
  - L3-1: C0 scores below `ValTuned_ArgmaxKNN` (−0.0038) and `Matched_ArgmaxKNN` (−0.0063).
  - S5: C0 recalls stored items significantly worse than argmax (`q_bh = 0.031`), and the gallery shows identical text from both.
  - L3-6: EP is level with Ridge (+0.0072).
  - L3-2: C0 ties the fixed Schmitt baseline (1.000 vs 1.000).
- The preregistered tests are statistically valid. What "6/6 primaries" shows is that the mechanisms matter relative to ablations and weak baselines, not that they beat the simplest tuned baselines.
- **Fix:** the milestone wording must say this explicitly, and the report should add an exploratory Full − VectorEMA_128D contrast.

## Minor findings

- **m1:** REPORT.md:13 states `q_w = 0.9945`; the true value is 0.9935 (code at `d463_atlas.py:641`, the metadata, the prereg, REPORT:33). The same paragraph describes the method as a "640D + 320D" consensus and leaves out the 0.30·Σ_384_syn chart. Its (a)–(c) list of updates also omits the voice fixes and the BPE fix.
- **m2:** Stale prose in the code. `d463_atlas.py:7,12` still says `q_w = 0.9930`. `d463_probes.py:949-958` describes the old 4-session / 4-sentence / 8+16-turn L3-4 design.
- **m3:** "Analytical" and "zero optimization" overstate it.
  - `q_w` has been moved by hand across versions: 0.9930 → 0.9940 (d462) → 0.9935.
  - tau, the 0.70/0.30 blend, `corr_thresh`, `open_shannon_floor`, `cap_boost` and `gamma_scope` were all chosen on val_dev with no grid records.
  - `VAL_DEV_TUNING_LOG.json` records grids for the comparators only.
- **m4:** After d462 missed G14 by 0.011, both evaluator changes went in the lenient direction while the thresholds stayed fixed. The Gutenberg calibration set has only 3 sentences.
- **m5:** G9 measures the same items every seed, so its 20 seeds aren't 20 samples.
  - The compositional-affirmative check uses the same 2 sentences every seed, and falls back to 1.0 if its pool is empty (`d463_probes.py:791-795`).
  - Non-contraction recall uses the same 24 sentences every seed (19/24).
- **m6:** L3-2 is deterministic: +0.2000 on every seed, SD = 0. Its p = 1.9e-6 reflects 20 identical replicates, not sampling uncertainty.
- **m7:** G2 (`PoisonMKN4`) is a one-sentence smoke test on a fresh organism (`d463_probes.py:143-149`). The confirmatory C0 arms run with a live MKN-4 object attached (`:229`). Zero access holds by code inspection, which I confirmed, but G2 itself proves less than the report claims.
- **m8:** `--extra-dir` is not a real flag in the AST gate; it is silently treated as a non-existent path. The gate only covers the study because the directory is also passed positionally. Unknown arguments should make it fail.
- **m9:** "Zero word n-gram tables" holds only for n ≥ 2.
  - The `.npz` ships `uni_cnt`, a word-unigram count table, booked as discrete/metadata.
  - `piv_left`/`piv_right` are rank-32 factorised word-trigram statistics for 256 pivot tokens.
- **m10:** REPORT §1 item 3 calls a measured `bpe_splice` rate of 0.0031 a "structural mask invariant"; an invariant would be zero.
- **m11:** The evaluator is lenient. The gallery's "The liberum veto (Latin and his Latin free of the veto of which were parliamentary to a device…" scores `gram_fid = 0.773`, so `gram_fidelity` is not a grammaticality measure. The report's front-page disclaimer should say so.
- **m12:** For PTB, a "source" is a 6-sentence block (`d463_corpus.py:481-485`). Neighbouring blocks of one WSJ article can land in train and test. The 8-gram filter still holds.
- **m13:** The study directories are untracked in foundation's git. The lock's timing rests only on its own `locked_at_unix` and local file times. They are consistent, but the lock should be committed or anchored externally before a confirmatory run.
- **m14:** The results don't record whether the parent run used `-O`. With zero asserts and no `__debug__` branches, the py == pyO check is weak by construction. My live runs confirm parity anyway.

## Final Verdict
Counts: 0 Blocker / 2 Major / 14 Minor
Disposition: REJECT / REVISE
