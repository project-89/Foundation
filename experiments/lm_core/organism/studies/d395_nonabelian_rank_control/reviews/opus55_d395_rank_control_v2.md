# Opus 5.5 Independent Round-2 Sign-Off — `d395_nonabelian_rank_control`

- **Model:** `claude-opus-5-5` (1 independent agent, `--tools ""`)
- **Cost (USD):** `$2.1598986`
- **Usage:** `{"input_tokens": 2, "cache_creation_input_tokens": 130571, "cache_read_input_tokens": 34913, "output_tokens": 55417, "output_tokens_details": {"thinking_tokens": 51370}, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 130571, "ephemeral_5m_input_tokens": 0}, "inference_geo": "global", "iterations": [{"input_tokens": 2, "output_tokens": 55417, "cache_read_input_tokens": 34913, "cache_creation_input_tokens": 130571, "cache_creation": {"ephemeral_5m_input_tokens": 0, "ephemeral_1h_input_tokens": 130571}, "type": "message"}], "speed": "standard", "fallback_credit": null}`
- **ModelUsage:** `{"claude-opus-5-5": {"inputTokens": 2, "outputTokens": 55417, "cacheReadInputTokens": 34913, "cacheCreationInputTokens": 130571, "webSearchRequests": 0, "costUSD": 2.1598986, "contextWindow": 1000000, "maxOutputTokens": 128000, "thinkingTokens": 51370, "cacheCreationEphemeral5mInputTokens": 0, "cacheCreationEphemeral1hInputTokens": 130571, "canonicalModel": "claude-opus-5-5", "provider": "firstParty", "costBasis": "list"}}`

---

# Round-2 sign-off: `d395_nonabelian_rank_control`

**Verdict: `PASS-WITH-REPAIRS`.** T1–T11 are closed. T12 is not: the report discloses that the lock was local, but its wording contradicts what T12 asked for. The repairs also added a few small text errors, and two of them are in the executive summary. Every remaining fix is a string change in `generate_report.py`. No number changes, no locked file is touched, and nothing needs to be rerun.

**How I checked:** this session had no file or shell access, so I recomputed everything by hand from the pasted JSON and generator. I wrote no files. I couldn't hash `generate_report.py` against `a0119796…`, and I couldn't check values that live only in `raw_runs` (listed at the end of section 2).

## 1. Status of T1–T12

| ID | Status | Note |
|---|---|---|
| T1 | Closed | Verdict is narrowed; the rule that was not preregistered is disclosed; the old phrases are blocked by the guard |
| T2 | Closed | Relabels done; R4's leave-one-out p, 9/15 ties and 16/360 effect are in the summary (minor wording nit N11) |
| T3 | Closed | Element-accuracy parity, 10/15 seeds and 1/7 are all stated; the chance claim overstates its CI (N5) |
| T4 | Closed | All 36 rows match the confusion matrices |
| T5 | Closed | Disclosed, and the generator asserts the identities |
| T6 | Closed, but overshoots | The 8-pair "counterexample" is now stated more strongly than the data supports (N3) |
| T7 | Closed | "Both orientations" needs to be scoped to the 12-pair design (N6) |
| T8 | Closed | "Confirming zero gradient-formula bug" is too strong (N9) |
| T9 | Closed | Doesn't disclose that the width-matched pair is not rank-matched (N4) |
| T10 | Closed | The min/median/max summary of per-seed denominators is enough |
| T11 | Closed | Leave-one-out labelling fixed, round(12) added, BH family now m = 28, "reconciliation" wording used. Rounding changes none of the 28 p-values |
| **T12** | **Not closed** | The wording reverses what the repair required (N1) |

## 2. Do the new numbers reconcile?

Yes, every one I could check:
- **T4, z-partner table:** I recomputed all 36 rows (correct = matrix trace, z-partner = Σ c[i, z(i)]). In every row, correct + z-partner equals the trace of the coset 4×4 matrix, which also confirms the hard-coded z-maps.
  - SU2_ch4 predicts the z-partner on 0/960 Q8 items. On D4 12-pair it gets 0 correct and 57 z-partner.
  - On Q8 12-pair, z-partner count = swapped non-commuting predictions + center flips for every arm. For example: SO4_ch2 232 + 74 = 306, SU2_ch8 16 + 6 = 22, SO4_ch4 360 + 115 = 475.
- **Center flips:** 115 / 118 / 92 / 74 / 0 / 6 out of 120, as reported.
- **T3:** 69/480 vs 77/480, Δ = −0.0167. Permutation p = 0.72876, Wilcoxon p = 0.76086.
- **T9:** the comm difference is exactly 1 on all 15 seeds, giving p = 2/32768.
- **T10, crossovers:**
  - R3 = 0.3531 + 0.3021 = 0.6552.
  - 8-pair element-accuracy crossover = (409 − 228)/480 − (136 − 325)/480 = 370/480 = 0.7708. The CI [0.5322, 1.0094] follows from the reported mean and SD; 14 positive / 1 negative with p = 4/32768 is consistent with the one negative seed having the smallest |d|.
  - Overall crossover = 624/960 = 0.65.
  - Rank-8 overall = 823/960 = 0.857; rank-8 sign-given-coset CI [0.7218, 0.9571].
  - Rank-8 replication +0.84, 15/0/0.
- **Primaries:**
  - R2 + R4 = 1 on every seed.
  - R4 leave-one-out: dropping any of the 6 nonzero seeds leaves 5/5 positive, so p = 2/32 = 0.0625; the first nonzero seed is 327.
  - R1 leave-one-out p = 2/16384; R3 = 4/16384.
  - Sign-test p-values: 6.1e-5, 9.77e-4, 0.03125.
- **T11, BH with m = 28:** I recomputed all 28 q-values and every one matches. The 13 tied p = 6.1e-5 values give q = 1.3146e-4; the largest is 0.72876.
- **Other checks:**
  - Leak-detector minimum p = 0.2804.
  - Gradchecks: 36 rows (6 arms × 6).
  - Largest |b_cos − o_cos| = 0.069; opt_anti range 0.502–0.956.
  - Dev-grid edges and the 0.667 figure match.

**What I couldn't check from the packet:**
- Values that live only in `raw_runs`:
  - the 10/15 seed count and 5 zero-denominator seeds;
  - the min/median/max denominators in 4C;
  - train minimums 0.594 and 0.333, and held-out 0.212 at sweep 300;
  - cap-hit counts;
  - the per-block error ratios 118.2 / 114.5 / 111.7;
  - the Pratt p-values.
- Whether `PREREG_LOCK.json` and `results.json` are byte-identical to round 1. Only the 5 locked files are anchored by hash. For the other two I have your statement, plus the fact that every stored statistic matches round 1.

## 3. New errors, contradictions and overclaims

Several of these copy or sharpen my own round-1 wording: N5, N6, N7, N11, and in part N2 and N3. I'm correcting myself there.

### Must fix (each sits in the seven qualifications that travel with the claim)

- **N1 (T12).** Qualification 7 and §10 say the ordering is "self-attested *until committed*". A later commit can't prove the lock came before the run; it only anchors the files' contents from the commit time on. Replace with: *"The lock was local only. That it preceded the fresh run is self-attested and cannot be proven after the fact. The promotion commit anchors these artifacts' contents only from commit time forward."*
- **N2.** "The ONLY arm × stratum in the study with a CI above the 0.500 Latin baseline" is false as written. Several 8-pair cells have CIs above 0.500, for example Q8 SU2_ch4 0.852 [0.778, 0.926] and D4 SO4_ch2 0.677 [0.581, 0.773]. "SO(4) adopts the group completion on D4" also generalizes from one arm: SO4_ch2's D4 12-pair score is 0.546 [0.398, 0.693]. Replace with: *"the only 12-pair cell whose t95 CI exceeds the 0.500 Latin uniform-candidate baseline. SO4_ch4 mostly adopts the group completion on D4 (363 correct vs 115 z-partner of 480) and the z-twisted completion on Q8 (475/480 z-partner)."* (D4 overall SO4_ch4, 0.854 [0.777, 0.932] against a 0.744 baseline, contains this cell.)
- **N3.** Qualification 4 and §7 call the 8-pair case a "direct counterexample", "most decisively", with "weak/absent antipodality". The same row shows 44% of channels below −0.5, so "absent" is wrong. Also, 204 of 240 non-commuting items are answered correctly, so the mean cosine is dominated by items where excluding the z-partner is trivial. The informative fact is that none of the 36 non-commuting errors is a swap. Replace with: *"8-pair Q8 shows perfect z-partner exclusion with only weak mean antipodality (b_cos = −0.157; 44% of channels < −0.5). Because the mean is dominated by correctly answered items, this argues against antipodality being necessary but does not settle it (C1/C2)."*
- **N4.** The width-matched pair (qualification 5 and §5B) isn't rank-matched: rank 4 vs 8, R Lie dimension 12 vs 24, operator DOF 192 vs 288. It is also floor against ceiling, so Δ = 1 with SD 0 is degenerate. Add: *"trades rank matching for width matching; the rank change within SU(2) is bracketed by R4 = +0.044; floor vs ceiling, so the test is degenerate (p = the n = 15 floor)."*
- **N5.** "Below 0.25 quotient chance": the t95 interval [0.035, 0.252] includes 0.25. Change to *"not above 0.25 quotient chance."*
- **N6.** Qualification 2 says "training never contains any non-commuting pair in both orientations". That holds for the 12-pair design, where all 12 of the 12 unordered non-commuting pairs have one orientation held out. The 8-pair design holds out only 8 of 12, so its training data may contain both orientations. Scope the sentence to the 12-pair design, or verify it from `group_tasks.py`.

### Fix in the same pass

- **N7.** §6C says "demonstrating a fixed sign-exclusion rule". That contradicts C2, which exists to test exactly that, and label-level confusion matrices can't show a rule at the cell level. Change to *"consistent with a label-level sign-exclusion pattern (cell-level rule untested; C2)."*
- **N8.** §7 has two hard-coded values:
  - The SU(2) center-trace range on Q8 is −0.060 to +0.075 (SU2_ch8 8-pair is −0.060), not "−0.048 to +0.075".
  - "0.50–0.96 across all arms" doesn't apply to U(1), which is n/a; it should read "all SU(2)/SO(4) rows".

  Generate both from `decomp`, as qualification 4 already does.
- **N9.** "(confirming zero gradient-formula bug)" should read *"consistent with no gradient-formula error above ~4e-4 on this batch."*
- **N10.** The provenance log says "all 8 … digests … matched PREREG_LOCK.json", but only 5 files are in the lock. Change it to: 8 digests present in REPORT.md; the 5 locked ones match the lock.

### Optional

- **N11.** "All dims ×2": the mouth dimension stays 32 in every arm. Could read "all internal dims ×2".
- In `compute_z_partner_table`, add an assert that correct + z-partner equals the coset trace for each row. This makes the hard-coded z-maps check themselves.
- The 4B column "Pratt Wilcoxon p" mixes exact values (R3) with normal approximations (R1, R2, R4, because of ties and zeros). Label it accordingly.

## 4. Final

**`PASS-WITH-REPAIRS`, and no third audit round is needed.** Apply N1–N10, regenerate, then check:
1. The provenance log passes.
2. The REPORT.md diff contains only the changed strings.
3. The 5 lock hashes are unchanged.

Then promote `d395` + `DESIGN 11.365`. The promotion commit should carry all 9 hashes: the lock, 4 code files, `dev_sweep.json`, `results.json`, `generate_report.py` and the new `REPORT.md`. The seven qualifications travel with the claim in their corrected wording.