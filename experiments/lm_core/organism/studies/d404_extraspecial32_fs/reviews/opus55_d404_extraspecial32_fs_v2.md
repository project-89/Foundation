# Round-2 sign-off: `d404_extraspecial32_fs`

**Final verdict: PASS-WITH-REPAIRS. No Round 3 is needed.** All 12 Round-1 repairs are in the report. Every per-seed array I rebuilt by hand matches what the report says. Five one-line fixes remain, all to text or to the log. You can make them and certify them yourselves.

This session has no file tools, as in Round 1. I checked only the pasted bundle. I did not re-hash any file, re-run any code, or change anything.

## 1. The 12 repairs

| # | Repair | Status |
|---|---|---|
| 1 | Verdict title and display labels | ✓ Verbatim. ES1 and ES3 now say "interaction", ES2 says "crossover", locked keys unchanged. |
| 2 | Matching sentence | ✓ Verbatim. I recomputed the parameter counts (sphere-tangent U + R + W): 1600, 1216, 1664, 1920, 1280 and 1024 all check. |
| 3 | §4C | ✓ Commutant labels are correct. The required sentence, the four paired contrasts and "(but see §4C)" are present, and all of it sits outside BH. |
| 4 | §6B | ✓ The unexplained cells and the failure-mode asymmetry figures (6–9/15; 34–42%; 0.56–0.61; 1.2%; 0.983) are all correct. The counts 8/15 and 4/15 are right. |
| 5 | Dev disclosure | ✓ The edge flags are right: cfg 5 sits at max `lr_op` and max `wd_W`, cfg 3 at min `lr_W` only, cfg 2 is interior. The tier history is self-attested, and the output of the 1× probe is not archived. |
| 6 | Embedding wording and character-table note | ✓ One label is wrong; see fix 2 in §5. |
| 7 | Post-hoc labels and the `b_o0` argument | ✓ |
| 8 | Erratum, `EVAL_TOL`, all-450 residual maxima | ✓ 0/450 and 0/360 are counted correctly. The maxima are just below 5e-7, as expected from a stop-at-tolerance rule. |
| 9 | 1-orient wording | ✓ Verbatim, in all four places. |
| 10 | Extract contents and bundle description | ✓ Every requested array is present. |
| 11 | "Supervised target-nudged EP" and the dead-code note | ✓ |
| 12 | `mask_hex` replay note | ✓ In both §1 and §9. |
| — | Promotable claim and the 7 qualifications | ✓ One bound is wrong; see fix 1 in §5. |

## 2. Hand checks against the extract (no mismatches found)

- **ES3:** I rebuilt all 15 seed differences from the four sign-given-coset cells.
  - Mean 0.35742, median 0.38786, IQR [0.23927, 0.47340].
  - There is one negative: seed 367, with the smallest absolute value. That gives p = 4/32768 ✓.
  - The split by group confirms the "interaction" label. Sp2 minus SO4 is +0.026 on E+ and +0.383 on E−, the same sign on both, so it is not a crossover.
- **ES4:** All 15 seeds rebuilt. Mean 0.50833, 15 positive / 0 negative ✓.
- **ES1 and ES2:** Seeds 361, 367 and 374 rebuilt from the cells ✓. The §5 cell means reproduce (Sp2 0.72830, SU2 0.42153 and 0.81684, SU4 0.90781, SO5 coset 0.87188).
- **§4C:**
  - SU2 within-arm, witnessed: all 15 seeds, 15/0, mean 0.39531.
  - SU2 vs SO4, witnessed: all 15 seeds, mean 0.73924.
  - 1-orient: seeds 361, 363 and 365 spot-checked ✓.
- **random_32:**
  - Sp2: 208/5760 = 0.03611. U1: 159/5760 = 0.02760.
  - For Sp2 vs chance, W− = 27 of 105 (n = 14 after dropping the zero), which is consistent with p ≈ 0.116.
- **Dev tables:** Stage-1 and dev-vs-fresh both match the extract. On E−, Sp2 sits at 0.995–1.000 in all four passing configs, so the selection was effectively on E+ ✓.
- **Secondary rows:** I spot-checked SU4 vs SU2 and U1, Sp2 vs SU2, SO5 vs SU2 (signs 12/3), and Sp2 vs SO5 on E+ (signs 5/10). All match.

## 3. Test of my twisted-lift conjecture for Sp2 on E+

The conjecture fails as an account of accuracy. The cell is still unexplained.

- **The 0.75 accuracy ceiling is broken.** Runs above it: 8/15 witnessed seeds, 4/15 1-orient seeds, and both dev seeds. Dev cfg 3 reached 0.966 with `opt_res_min` 0.870. **Refuted.**
- **The prediction that wrong cells decode to arbitrary answers fails.** In the 13 witnessed seeds that have a channel with z-trace ≈ −1:
  - there are 0 z-partner errors among 1,140 errors, where about 37 were expected;
  - all 71 of Sp2/E+'s z-partner errors come from seeds 373 (48) and 374 (23).
  
  **Refuted.**
- **The transport signature survives, but it does not track accuracy.**
  - 13/15 seeds have a channel with residual 0.866–0.899 and z ≤ −0.86.
  - The same channel appears in all six dev configs. That includes cfg 2, whose train accuracy is only 0.134.
  - So it is a transport-level attractor: accuracy ranges from 0.13 to 0.97 at the same residual.
  - √3/2 is not a hard floor. The 1-orient minimum is 0.8564, at seed 370.
- **New post-hoc pattern.** Seeds that lack such a channel are the weakest seeds, and they hold the z-partner errors.
  - Witnessed: seeds 373 and 374 score 0.414 and 0.479.
  - 1-orient: seeds 368 and 369 carry 23 of the 27 z-partner errors.

## 4. Provenance

- **The 7 locked digests are unchanged.** In the R1→R2 diff, only the `audit_extract.json` and `generate_report.py` lines change. The five code and dev digests equal the entries in `PREREG_LOCK.json`.
- **What that rests on.** For `PREREG_LOCK.json` and `results_es32.json`, identity rests only on those unchanged digest lines. The log checks that the digests are present, not that they match.
- **The determinism check is missing.** `provenance_check.log` contains no line for `python3` vs `python3 -O` with `MATCH=YES`, so I cannot verify it.

## 5. Required fixes (text or log only)

1. **Promotable claim:** "BH q ≤ 8.1e-04" is false. The maximum is 8.138e-4 (the 1-orient ES3 row), from my own rounding in Round 1. Use "q ≤ 8.2e-04".
2. **Qualification 4 and the §1 note:** "intercalate count / 256 (4864 vs 2816)" should read "intercalate count = 256 × involution count (4864 vs 2816)".
3. **"sp(2) ≅ so(5), dim 20, rank 4":** Say these are two-channel totals; each channel has dim 10 and rank 2. Label "20 vs 24" and "4 vs 8" in ES2 the same way.
4. **§6B:** Replace "Auditor's conjecture (unverified)" with the Round-2 result:
   > Tested in Round 2: the accuracy-ceiling and arbitrary-decode predictions are refuted; the ≈√3/2, z ≈ −1 channel persists but does not track accuracy.
5. **Log:** Add the determinism line, with both output hashes, to `provenance_check.log`, or drop the claim.

## 6. Optional additions

- **§4C:** SU(2) ⊂ SO(4), so anything SU2_ch4 can represent, SO4_ch4 can too. SU2's advantage on E− therefore comes from optimisation or inductive bias, not capacity.
- **Qualification 1:** On dev seed 101, SO5 on E+ learned the faithful 4⊕1 lift (residual 0.08–0.14, z-trace −0.598) in 6/6 configs. Held-out accuracy was still only 0.64–0.76. That strengthens "not sufficient".
- **§8 erratum:** SU2 cfg 0 (`max_rel` 0.0139) is the only config whose pass/fail depends on 0.01 vs 0.015, and it was not selected.
- **Residual display:** Print the maxima with more digits (4.9999992e-07). As shown, they look as if they hit the `≥ 5e-07` rule.
- **§3B LOO label:** "(any of 14 seeds (361..))" should read "any of the 14 positive seeds (all but 367)".
- **Stage-1 tie:** For Sp2, cfg 3 and cfg 5 tie at stage 1 (0.98307 each). Say how the tie was broken.

None of these touches a locked file or a preregistered result. Once fixes 1–5 are made, the study stands as a PASS with no further audit.