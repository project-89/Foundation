# Round-2 referee verification: `d417_zmath_working_context_curiosity`

## Verdict: REVISE (one text fix, no new runs)

- **Critical issues:** none.
- **Major issues:** one, and it is new (R2-M1). The fix is a rewrite of one paragraph.

All eight Round-1 items are substantively met. I recomputed every number I could from the enclosed JSON and code, and every one matched.

The remaining Major comes from the diagnostic I asked for in item 4. Its canonical result contradicts the ZM1 mechanism sentence. That sentence follows the claim boundary I set in Round 1, which I wrote before the canonical `BareDeltaRaw` contrast existed. I withdraw that boundary below. If the ZM1 paragraph is rewritten to the replacement boundary and the report regenerated, I expect PASS_WITH_MINOR_NOTES with no further runs.

## Item-by-item verification

| # | Item | Status | What I checked |
|---|---|---|---|
| 1 | Computed provenance flags | **Met** (see m1) | The in-place match counter is computed. The archived reporter is required to match the locked `827d88ef` digest. All log lines are computed. §7A and §7B are separated. `res["prereg_lock"] == lock` ties the lock to the confirmatory output. |
| 2 | PROTOCOL DEVIATION label | **Met** | Both locked gates are disclosed, with observed values (6/87,360 and 1.372e-3, a 1372× excess, computed from JSON). The post-hoc replacements (<0.1%, <5e-3) are disclosed. `PROTOCOL_DEVIATION_EVAL_QC` is computed. |
| 3 | 10× settle rerun | **Met** (see m2) | Traced in detail below the table. |
| 4 | Canonical SNR vs BareDeltaRaw | **Diagnostic met; reconciliation partial**, see R2-M1 | (20−2)/664 = 0.02711. Exact McNemar: 2·(1+22+231)/2²² = 1.211e-4. `mean_a` = 0.530120… equals the locked canonical SNR, so the rerun reproduces. |
| 5 | Nadeau–Bengio p-values | **Met** (see m3) | The formula (1/K + n_te/n_tr)·s² with df = 19 is correct. Recomputed ZM3: se = 0.07001·√0.6235 = 0.05528, t = 3.077, p ≈ 0.0062. Holm ordering and values are correct (6.703e-11 ×2, 2.885e-6, 6.205e-3). |
| 6 | Baselines | **Met** (see m4) | 162/451 = 0.3592. It is constant across seeds because stratified rounding fixes the per-class counts, which explains the SD of 6e-17. 238/664 = 0.3584. 0.41717/0.42018 = 99.28%. Pre-flip subgroups are confirmed by the identity in row 3. |
| 7 | Narratives | **ZM2 met · ZM3 met (m4) · Haar met (m8) · ZM1 not met**, see R2-M1 | Every Round-1 forbidden phrasing is removed or negated in REPORT.md. |
| 8 | Overlap and determinism | **Met** (see m5) | 568/664 = 85.54% (my Round-1 estimate was 87.5%). The three-way hash round-trips both receipts and `raw_runs[0]` through JSON, strips `elapsed_s`, checks the seed, and requires equality. |

**Row 3 detail (10× settle rerun).** `run_r1_diagnostics.py` reproduces `run_zm3_on_split` exactly:
- the generator is seeded with `seed+3000`;
- draws happen in the same order: 8 permutation passes, 96 normal draws, then 20 epoch permutations;
- the gradchecks consume no random numbers and do not modify `W`;
- the protocol generators use `+77` / `+99`, and the derangement loop runs before the epoch permutations.

An independent check of the reproduction: the reproduced pre-flip subgroup means rebuild the locked pre-flip macro accuracy to floating-point precision.
- Z_L3: (0.603539 + 0.870370)/2 = 0.7369546657046656, against the locked 0.7369546657046657.
- Haar: (0.497532 + 0.504630)/2 = 0.5010810485810485, an exact match.

All 6 caps were located. None remain at 150,000 steps, and there are no prediction flips anywhere in the 312-entity evaluation of each arm, not just on the capped entity.

## R2-M1 (Major, text only): the ZM1 mechanism claim is contradicted by the canonical decomposition

| Arm / contrast | 20-seed | Canonical (n = 664) |
|---|---:|---:|
| SNR / BDR / BDU | 0.6169 / 0.6184 / 0.5940 | 0.5301 / 0.5030 / 0.4955 |
| SNR − BDR (Fisher-specific part) | −0.0016 (p_NB 0.68) | **+0.0271** (20/2, p = 1.2e-4) |
| BDR − BDU (un-normalization part) | +0.0244 | **+0.0075** |
| SNR − BDU | +0.0228 (p_NB 0.080) | +0.0346 (27/4, p = 3.4e-5) |

(BDR = BareDeltaRaw, BDU = BareDeltaUnit.)

1. The report says the gain over BDU "(…rescued on canonical at +0.0346…) comes from not re-normalizing class centroids." On the canonical split, un-normalization accounts for only 0.0075 of the 0.0346 (about 22%). The Fisher-specific part accounts for 0.0271 (about 78%). The canonical "rescue" the paragraph cites mostly supports the mechanism the same paragraph rules out. The report discounts the canonical split for SNR−BDR but relies on it for SNR−BDU.
2. The un-normalization contrast (BDR−BDU) is not preregistered and is not tested anywhere. My own approximate calculation from the enclosed `seed_diffs` (SNR−BDU minus SNR−BDR, per seed) gives:
   - a split of 19/0/1 and a mean of +0.0244;
   - an SD of 0.0153 and a Nadeau–Bengio t of 2.03, so **p_NB ≈ 0.057**.

   It is consistent in sign but not significant under the correction the report adopts.
3. The canonical SNR−BDR (+0.0271) lies outside the range of all 20 per-split values (−0.0089 to +0.0067). That is about 6 per-split SDs from the 20-seed mean, so the two designs disagree structurally; this is not a power problem. "Smaller-train" is an untested explanation, and m6 offers another candidate.

**My Round-1 ZM1 boundary is withdrawn.** It read: "the improvement over Bridge-v2-style selection comes from not re-normalizing the centroids." Here is the replacement.

- **Permitted:**
  - SNR and BDR are indistinguishable across 20 splits.
  - Both beat BDU in sign (19/0/1 each), but neither does under Nadeau–Bengio correction (0.080 and ≈0.06).
  - On the canonical split, SNR beats both BDR (+0.027) and BDU (+0.035), while BDR−BDU is only +0.0075.
  - The unit-sphere identity explains why un-normalization can down-weight high-spread probes.
- **Not permitted:**
  - Naming either un-normalization or Fisher debiasing as the source of the gain. The decomposition depends on the split design and is not established.
  - Citing canonical SNR−BDU as support for the un-normalization mechanism.
  - "Smaller train" as the explanation for the discrepancy.

**Required fix:**
- Make the §4A heading neutral.
- Rewrite the paragraph to the boundary above.
- Interpolate the BDR−BDU figures from JSON: the canonical means are already in the diagnostics JSON, and the 20-seed figure comes from `seed_diffs`.
- Optional: add BDR−BDU as a labelled post-hoc row. The per-entity vectors are already in `pe1_c`.

## Minor notes (not blocking)

- **m1 Leftover literals.**
  - `locked_reporter_archive_verified: True` in `audit_extract.json` is hard-coded. It is true today only because the reporter-modified branch requires the archive check. On the in-place path it would assert an archive that was never checked, so compute it.
  - "4/5", "1/5" and "(hash verified)" in REPORT.md are template text; interpolate them.
  - "plus untouched raw `results_d417.json`" lists a file with no preregistered digest next to the locked files. Instead, say that its integrity is supported indirectly: the embedded lock matches, seed 41711 matches three ways, and the pre-flip, cap and canonical results reproduce exactly.
  - `PREREG_LOCK.json` should not sit under a "post-hoc" heading.
- **m2 "Every number is programmatic" is not true.** About 40 values in the §1, §4 and §5 narrative bullets are typed in by hand, including the rerun outcome ("all 6 converge", "macro_delta = 0.0", "41713 … 1.24e-6"). I checked every one and all match, so nothing is wrong today.
  - Interpolate them, or soften the docstring.
  - Add `_require(n_caps_remaining_at_150k == 0 and total_prediction_flips_at_150k == 0)`.
  - In the diagnostics, require that each rerun arm's 15k-step `macro_4lang` equals its `raw_runs` value. At present only the total cap count is gated, and my identity check above covers the pre-flip stage only.
- **m3 Secondary p_NB values are unadjusted.** Applying BH across the 14 gives `PermSR` q ≈ 0.025, which survives; BY gives ≈ 0.081, which does not. Report these next to "p_NB = 0.0178".
- **m4 The Fr/En comparison mixes targets.** 0.6933 is scored on post-flip targets; 0.6035 is scored on pre-flip targets. The Fr/En targets are exactly inverted and the predictions are binary. The stale pre-flip policy scored on post-flip targets is therefore 1 − 0.6035 = **0.3965**, which is the like-for-like baseline. MF scores 0.4017, which fits "no revaluation." Report both. The Fi/Ru delta (−0.0189) is like-for-like and is correctly stated without a "preservation" claim.
- **m5 Overlap scope and scratch scripts.**
  - The overlap figure covers only the ZM1/ZM2 country split. Add the ZM3 canonical overlap (458 entities; dev splits at `seed+300`, stratified by language).
  - Post-hoc hashes of the dev scratch scripts give no guarantee about when they were written. If git history or file mtimes show they predate the lock, cite that.
- **m6 The canonical split is probably also a change in how entities were matched to Wikidata.**
  - The retained direct-QID count (1761) equals retained `fresh_test` exactly.
  - The label-fallback count (1345) equals retained train+val+test exactly (785+213+347).
  - This suggests canonical train is entirely label-matched and canonical test entirely QID-matched. Confirm it with a cross-tab of `v4_split` against how each entity was matched.

  If confirmed, the canonical audit is a transfer test across differently matched cohorts. That would account for the across-the-board drops at least as well as "smaller train":
  - ZM1 blind: 0.551 → 0.444
  - ZM2 ceiling: 0.523 → 0.420
  - ZM3 gain: 0.170 → 0.073

  It would also mean all the label-fallback homonym risk falls on the v4 train/val/test entities. `lbl_to_qid` keeps the last QID seen for each label, so report how many labels are ambiguous. This is a risk of wrong labels, not of leakage.
- **m7 Locked docstrings still carry superseded claims.** Examples: "100% unseen fresh Wikidata cohort", "100% REAL … zero synthetic", "Boltzmann", "exact finite-difference", "semantic concepts". §6 discloses only the `m = 13` typo. Add one line saying REPORT.md supersedes the locked-code docstrings, and list these.
- **m8 Nits.**
  - ZM1 Haar blind is 0.166, above 1/8: the ridge has no intercept, which favors high-count classes on noise. Say "no-information level" rather than "chance."
  - `min_cos` 0.99999999978 prints as "1.00000000".
  - `D414_SCHEMA_OK=True` breaks the log's upper-case convention.

## Required to clear

1. Rewrite the ZM1 mechanism heading and paragraph to the replacement boundary, with the BDR−BDU figures computed from JSON. This is the only blocking item.
2. Strongly recommended: the computed archive flag (m1), the rerun gates (m2), adjusted secondary p_NB (m3), and the stale-policy Fr/En baseline (m4).

Every primary inference stands as reported in the revised REPORT.md:
- all four primaries survive Holm on the Nadeau–Bengio p-values;
- the QC deviation does not change any inference, because the rerun flipped no predictions.
