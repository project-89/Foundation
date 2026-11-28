# Round-3 referee sign-off: `d417_zmath_working_context_curiosity`

## Verdict: PASS_WITH_MINOR_NOTES

- There are no critical or major issues.
- R2-M1, the only blocking item, is resolved.
- All eight Round-2 minor notes are met; m2 is only mostly met.
- No further runs are needed. Every number I could recompute from the enclosed JSON matches.

## R2-M1: resolved

| Requirement | Status | What I checked |
|---|---|---|
| Neutral §4A heading | **Met** | The heading is now "ZM1 — Active Questioning Over Real Wikidata". |
| Statements the boundary allows | **Met** | All three are present. SNR and BDR are indistinguishable across the 20 splits (−0.0016, 6/10/4, p_NB 0.6804). Both beat BDU in sign only (19/0/1 each; p_NB 0.0802 and 0.0571). On the canonical split, SNR beats BDR (+0.0271) and BDU (+0.0346), while BDR−BDU is only +0.0075. |
| Claims the boundary forbids | **Met** | The report does not name either mechanism as the source of the gain, does not cite canonical SNR−BDU as support for un-normalization, and drops "smaller train". |
| BDR−BDU computed, 20-seed | **Met** | It is computed from `raw_runs` all_acc directly, not differenced from other contrasts. Mean 0.6184035 − 0.5940133 = 0.024390. Recomputed: se_NB = 0.015328·√(0.05 + 451/795) = 0.012043, t = 2.025, p ≈ 0.057. |
| BDR−BDU computed, canonical | **Met** | It is computed from `pe1_c`. Exact McNemar on 7/2: 2·46/512 = 0.1797. The parts add up: (18 + 5)/664 = 23/664 = SNR−BDU. The rerun's SNR (0.5301204819) and BDU (0.4954819277) are identical to the locked canonical values. |
| Unit-sphere identity | **Corrected** | Σ‖oᵢ−μ‖² = n − n‖μ‖² gives ‖μ‖² = 1 − ((n−1)/n)·v, with v the ddof=1 total variance. |

## Round-2 minor notes

| # | Status | What I checked |
|---|---|---|
| m1 | **Met** | `archive_verified` is computed on both branches. The 4/5 and 1/5 counts are interpolated. The results-integrity sentence is now indirect and correctly scoped. `PREREG_LOCK.json` has moved to §7B. |
| m2 | **Mostly met** | Both gates I asked for are present: zero caps and zero flips, and each capped arm's 15k-step macro equals `raw_runs` within 1e-12. The roughly 40 narrative values are now interpolated. Residual literals remain; see n2. |
| m3 | **Met** | PermSR: BH q = 0.0178·14/10 = 0.02492, and BY = BH × H₁₄ (3.2516) = 0.08103. The BDU rows (0.0936 and 0.3044) and NoLang (0.5819) also check out. |
| m4 | **Met** | The stale baseline is 1 − 0.603539 = 0.3965. It is exact because the Fr/En targets are inverted and the predictions are binary. MF scores 0.4017. Fi/Ru moves by −0.0189, with no "preservation" claim. |
| m5 | **Met** | ZM3 overlap is 393/458 = 85.81%, from dev splits at seed+300 with the same stratification as the locked split. All three dev scripts' mtimes are before 21:16:15Z. |
| m6 | **Met** | The cross-tab confirms the hypothesis. Train, val and test are 100% label-fallback (785 + 213 + 347 = 1345), and fresh_test is 100% direct-QID (1761). These counts match `v4_split_counts` in the lock. There is 1 ambiguous label. |
| m7 | **Met** | All five superseded docstring phrases plus `m = 13` are listed in §6.7. |
| m8 | **Met** | "No-information level", 12-decimal `min_cos`, and `D414_SCHEMA_OK=TRUE` are all in place. |

The settle counts also confirm the ZM3 compute description independently:
- Training: 11,097,600 = 40 runs × 3 settles × 544 entities × (20 + 2·3·25) epochs, which matches "25 epochs × 544 entities × 3 settles".
- Evaluation: 87,360 = 40 × 312 × 7.

## Residual notes (none blocking, no runs needed)

- **n1 A printed value contradicts itself.** The report says "max residual `1.000e-06 < 1e-06`". The true value is 9.9998e-07: settles stop as soon as they cross the tolerance, so they sit just below it. Print 4 or more significant digits.
- **n2 The "100% programmatic / ZERO hand-typed" wording still overstates.** Every remaining literal below is correct against the JSON, but none is interpolated:
  - §6.2: the upstream figures 0.0% and 8.96%.
  - §6.6: the frame counts 84/42/20/22, plus "21 replay epochs" and "frames 18–20".
  - §1: "on 1 Haar `ep_perm_sr` settle".
  - Headings: `m = 4`, `m = 14`, `n = 20`, `df = 19`.
  - The hard-coded file lists in the 4/5 sentence. These would read wrongly if the reporter were ever unmodified.

  Either interpolate them (`frames_by_stage`, the argmax detail row, `len(SECONDARY_CONTRASTS)`), or narrow the claim to "all empirical results in §§1–5".
- **n3 Two of the "reproduce identically" claims are true but not gated.** Only the 6 capped arms are checked by `_require`. I confirmed the other two by hand:
  - (0.603539 + 0.870370)/2 = 0.7369547, matching the locked pre-flip macro.
  - The canonical SNR and BDU means are identical to the locked values.

  Add a per-seed `_require` for each.
- **n4 ZM1 wording.**
  - Drop "alone" in "either … alone", which could be read as allowing the joint claim.
  - Label the cohort-boundary parenthetical as "one untested candidate", so it doesn't quietly replace "smaller train" as an implied explanation.
  - Define v in the identity.
- **n5 PermSR wording.** Add "(survives BH, not BY)" after "beats … on average".
- **n6 Provenance.**
  - §7C hashes neither the diff nor the R2 review, and the reporter doesn't check that the diff turns the archived reporter into the current one.
  - The mtimes are weak evidence because they can be changed. A git commit from before the lock would be stronger.
  - The mtimes are captured when the diagnostics run, but the hashes are computed when the report is generated.
- **n7 Docstrings still say `results_d417.json` is "unmodified/untouched".** REPORT.md now scopes this correctly; the docstrings of `generate_report.py` and `run_r1_diagnostics.py` should match it.

## Bottom line

All four primary inferences stand. Each is 20/0/0 and survives Holm on the Nadeau–Bengio p-values; the largest Holm p_NB is 0.0062. The QC deviation is fully disclosed and does not change any inference: the 10× rerun left no caps and flipped no predictions. The claim boundaries for ZM1, ZM2 and ZM3 now match the evidence, including both places where the canonical split fails to replicate: the PermSR contrast and the marginal ZM3 macro gain. The notes above are wording and gating fixes, which can be made when the report is next regenerated.
