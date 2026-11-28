# Round 3 Final Sign-Off: Stage 2B `d415_active_questioning_curiosity`

**Verdict: CONDITIONAL_PASS.** Three of the four conditions are met. Condition 2 is not fully met: the generator's docstring still says it computes "EVERY empirical number", and several prose numbers are still typed by hand. The confirmatory science is signed off as it stands.

**How I checked:** I worked only from the bundled text. I could not open files in this session, so I did not recompute any SHA-256 myself. Every hash check below compares digests across the three logs and REPORT.md. I re-derived the arithmetic by hand from the bundled tables.

| # | Condition | Status |
|---|---|---|
| 1 | §10C and the AQ3 bullet rewritten per N1 | **MET** |
| 2 | m3 made true, docstring m=9, cfg 2 in the M9 profile | **PARTIAL** |
| 3 | N2–N5 and N7 nits fixed | **MET** |
| 4 | Complete bundle and hash chain | **MET** |

## Condition 1: MET
- **Headline:** `+1.3900 ± 0.3733` (20/0/0) leads both §10C and AQ3 (iii). It equals 4 × ΔpolID, i.e. 4 × 0.3475 with SD 4 × 0.0933.
- **Wrong sentence:** the "~34%" sentence is gone.
- **Labels:** the planning term (+0.3379) and the residual (−0.0954) are labelled as depending on the misses-score-0 model.
- **Outcome table:** all 6 rows (2 cells × 3 policies) sum to 1.000 ± 0.001. Each reproduces its net viability as `hit_true − 3·hit_toxin − c` to within ±0.002 (c = 0.4 for probing policies, 0 for Blind).
- **Independent check of the spillover claim:** from E_-/SO4 Blind, planning errors that land on the central antipode z·target occur at a rate of about 0.246.
  - With q = 0.652 and p = 0.656, that predicts Curiosity rates of 0.513 / 0.389 / 0.098 against observed 0.519 / 0.386 / 0.096.
  - The misses-score-0 residual prediction, −4(1−p)(1−q) = −0.478, is derived correctly.
  - So the N1 reading holds up numerically.

## Condition 2: PARTIAL
**Done:**
- The docstring now says m = 9, and the dedup list has 9 keys.
- I recomputed BY for all 9 dedup rows (H₉ = 2.829) and for full-family ranks 14–17 (H₁₇ = 3.440). All match.
- §10E now shows the 5-point ray including cfg 2, and its values match §6.

**Not done:** these prose numbers are still typed in rather than computed.
1. **§10E "0.915–0.923" and the §6 "flat plateau" note.** The range is typed into the same sentence that computes `em_min_so4` / `em_max_so4`. This text was written as the R3 fix itself.
2. **Exec AQ2 and §10D:** "≤ 2.5 pp", "+6.0–7.0 pp" and "all three sit at 1.000".
3. **"finite-β rel err ~1e-4 vs ideal 1e-7–1e-5"** (provenance line and Scope §2). §7's non-stationary blocks actually range 3.8e-6–1.01e-3 for finite-β and 1.7e-7–1.9e-5 for ideal. §7's own computed "max rel = 1.014e-03" contradicts it.
4. **Scope §4 says seeds 702/705 are "identically the only negative AdvNoise seeds and low Q-gap seeds".** This is neither computed nor asserted. It fits the data (AdvNoise anti mean 0.900 = 18/20), but I can't verify it from the bundle.
5. **Zero-tie counts typed as `/0`** in the Exec AQ2 AdvNoise line, §10A (×3) and the §10C headline.
6. **§10A caveat constants:** "0.5 − 0.6 = −0.10", "0/20" and "3 ×".
7. **Part B regime constants:**
   - `aq3_oracle_plan_id_gap` reuses Part A's `R_hi + L_hi`.
   - `run_r1_diagnostics.py` hardcodes `R_b, L_b, cp_b = 1.0, 3.0, 0.40`.
   - §10C has "(−3)" and "4 ×" typed in.
   - The values are correct today only because the Part A and Part B constants happen to be equal.

All of these are numerically correct against the bundled data, except that item 3's ranges are understated. None affects a confirmatory number.

## Condition 3: MET
- **M2 / N2 tags:** the 4:2 ceiling tag on AQ2s_ID is present (0.3315 vs 1/3). The worst-case AdvNoise tag and the "not realistic isotropic noise" wording are present.
- **§10D / §10A caveats:**
  - §10D has its 1-seed, no-formal-test caveat.
  - §10A has the N3 caveat. Its algebra checks out: the interaction equals 3(toxin_blind − toxin_cur), and the fixed-c High value equals AQ1 − 0.2 = 1.367.
- **N4 / N5:** Scope §6(a) restores the probe menu and the depth-2 disclosure. D2(b) adds the dev_sweep docstring mismatch.
- **N7:**
  - The O(β²) wording for symmetric EP is correct.
  - The Holm-vs-BY crossover labels are computed from the data and correct.
  - Table 1B marks AQ4 as WITHDRAWN.
  - `generate_report.py` has no unused names, and the scipy import is gone.
  - The two "disordinal crossover" labels now describe different quantities (viability vs ID). That is acceptable.

## Condition 4: MET
- **Diagnostics files:** `run_r1_diagnostics.py` (`435e1237…`) and `r1_audit_diagnostics.json` (`421f3283…`) have the same digests in §9 and in the shasum log.
- **Determinism:** the runs with optimize=0 and optimize=1 both produce `28533b24…`, and the log reports a byte-exact PASS.
- **Report hash:** the provenance log's `report_sha256` equals the shasum of REPORT.md (`28533b24…782d`). REPORT.md embeds the generator's hash `bcff10d7…`, which matches the shasum log. So REPORT.md is the current generator's output on the current inputs.
- **Locked files:**
  - The shasum digests of the 5 locked files and `results_d415.json` match §9.
  - The 5 locked files also pass the generator's own check against `PREREG_LOCK.json`.
  - The archived pre-fresh generator (`e804f704…`) matches its lock entry.
- **Housekeeping (non-blocking):**
  - The bundle header gives REPORT.md as 39296 bytes; the determinism log gives 39626. The roughly 330-byte gap matches the UTF-8 overhead of the report's non-ASCII glyphs, so the header is likely a character count. `wc -c` would confirm.
  - "results unchanged" rests on the digest matching the one reported in earlier rounds. The bundle contains no reference hash from the original fresh run, so it would help to archive the `run_d415` completion log line.

## Optional improvements (non-blocking)
- **§10C wording:** say that about 72% of planning errors ((0.344 − 0.098) / 0.344) land on z·(intended target), which is the toxin whenever polarity-ID was correct. That is the dimension-< 8 obstruction showing up in the planner.
- **Exec AQ2:** change "appears only in AdvNoise" to "only among the pre-registered contrasts". §10D shows Curiosity beating Coset-Only by 6–7 pp under stressed noise.
- **§10E:** narrow "not a calibration artifact" to "not a learning-rate artifact along this ray (τ, sweeps and lr ratio fixed)". Also, the diagnostics script's lower-LR ray never re-runs cfg 0, so nothing confirms it uses the same protocol as `dev_sweep_d415.py`.
- **`run_r1_diagnostics.py`:** drop the unused imports `EVAL_TOL`, `vec_normalize` and `exact_dp_wilcoxon_p`.

## Final VERDICT: **CONDITIONAL_PASS**
**Signed off now:**
- AQ1–AQ3 all reject (Holm m = 4, 20/20 seeds).
- The AQ4 withdrawal (D1) is correct and properly disclosed.
- The provenance chain is closed.
- No further scientific review is needed.

**Remaining condition (mechanical; you can certify it yourselves without another audit round):**
1. Fix the provenance claim, either way:
   - **Option a:** compute items 1–7 in `generate_report.py`. That includes a `_require` that the negative AdvNoise seeds and the two lowest Q-gap seeds equal `em_sp2_partial_seeds`, and reading the Part B regime from the lock.
   - **Option b:** remove "EVERY" from the docstring and add a D3 line listing the hand-typed prose numbers.
2. Rerun the generator, then `--verify-determinism`, then shasum. These digests must not change: `3b03ad18…`, `9841db2c…`, `91991627…`, `0e4125ca…`, `72b1334d…`, `29b1efa7…`.

If that log comes back clean, the verdict becomes **PASS** without re-review.