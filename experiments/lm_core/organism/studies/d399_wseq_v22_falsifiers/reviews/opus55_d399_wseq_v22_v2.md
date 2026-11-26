# Opus 5.5 Independent Round-2 Sign-Off — `d399_wseq_v22_falsifiers`

- **Model:** `claude-opus-5-5` (1 independent agent, `--tools ""`)
- **Cost (USD):** `$2.1197906`
- **Usage:** `{"input_tokens": 2, "cache_creation_input_tokens": 125200, "cache_read_input_tokens": 34913, "output_tokens": 55560, "output_tokens_details": {"thinking_tokens": 51128}, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 125200, "ephemeral_5m_input_tokens": 0}, "inference_geo": "global", "iterations": [{"input_tokens": 2, "output_tokens": 55560, "cache_read_input_tokens": 34913, "cache_creation_input_tokens": 125200, "cache_creation": {"ephemeral_5m_input_tokens": 0, "ephemeral_1h_input_tokens": 125200}, "type": "message"}], "speed": "standard", "fallback_credit": null}`
- **ModelUsage:** `{"claude-opus-5-5": {"inputTokens": 2, "outputTokens": 55560, "cacheReadInputTokens": 34913, "cacheCreationInputTokens": 125200, "webSearchRequests": 0, "costUSD": 2.1197906, "contextWindow": 1000000, "maxOutputTokens": 128000, "thinkingTokens": 51128, "cacheCreationEphemeral5mInputTokens": 0, "cacheCreationEphemeral1hInputTokens": 125200, "canonicalModel": "claude-opus-5-5", "provider": "firstParty", "costBasis": "list"}}`

---

# Round-2 sign-off: `d399_wseq_v22_falsifiers`

**Verdict: PASS-WITH-REPAIRS, and no Round 3 is needed.**

The statistics, counts and new provenance numbers all reconcile, and the verifier is genuinely independent of `run_v2_2.py`. None of the remaining repairs changes a number or a conclusion. They are text and generator edits plus one read-only command, and you can check them yourself. Two of the errors below came from my own Round-1 text.

I worked only from the six pasted files and ran nothing.

## 1. Are the Round-1 items closed?

| Item | Status | What's left |
|---|---|---|
| 1. F1 wording | Closed | "Parity", "match" and "CONFIRMED" are gone. Raw p values, CIs and scope notes 1.2 and 1.4–1.8 are all there. The noise-floor sentence needs reframing (§3 #6). |
| 2. S10 | Closed | Wins on 308/310/315 are computed, retry-never-fired is stated, and `t3_carved_new` is reported. The retry denominator is wrong (§3 #3). |
| 3. F2 | Closed, but with a factual error | Walls are framed as schedule arithmetic. The lower wall's lack of T2 effect, the uninformative upper-wall test, and distinct-home counts at each γ_f are all there. But "moving `ep_steps` shifts both walls" is false (§3 #1). |
| 4. S9 | Closed | — |
| 5. F3 clock cost | Mostly closed | One sentence I asked for is missing: the 6.39 tu delay comes from leaving the threshold at 0.16 (§3 #8). |
| 6. C4 | Closed | Two wording slips (§3 #5). |
| 7. C1 | Closed | — |
| 8. Generator | Partly closed | Every literal on my §5.2 list is now computed. "ZERO hardcoded" and "cryptographic" are gone, and the verifier is independent. But about 15 qualitative phrases are still fixed text, and the docstring says they aren't (§3 #4). |
| 9. Minor | Closed | Rail-hit scope, S2 floor effect and direction, and the F3 duplicate (now a computed flag) are all done. |
| P1 | Mostly closed; wording overstated | §3 #7. |
| P2 | Partly closed | HEAD, the six module hashes, the run-time git status, the honest note and the dev scripts are all recorded. Nothing shows the hashed files are the ones the run actually imported (§3 #2). |

## 2. Is the verifier independent, and do the numbers reconcile?

**Independence.** Yes. Nothing statistical is imported from `run_v2_2.py`. All 37 sign tests go through `scipy.binomtest` and all 37 CIs through `scipy.stats.t`, so those are external checks. Holm is a separate implementation.

**Wilcoxon coverage is partial.**
- scipy's exact Wilcoxon only runs on vectors without ties, which is 11 of the 37 tests.
- `C0_vs_C1` reports `scipy=1.0`, but that value comes from the early return when there are no nonzero differences; scipy never ran. It should return `None`.
- The other 26 tests are checked only by a second implementation of the same ranking method, not by an outside tool.
- This changes no decision:
  - Every significant test that has losses has no ties, so scipy checks it.
  - Every significant test with ties has all differences on one side, so p = 2^(1−m) however ties are ranked.
  - The tests where tie handling matters (F1 scalar-vs-complex T2/T3, S2 T3, C1) are also non-significant on the sign test.

**The 976 checks add up exactly.**
- 13 hash, config and timestamp checks.
- 167 shard checks: 6 + 20 + 1 + 140.
- 186 paired-test checks: the key-set check plus 37 × 5.
- 2 suites × (111 Holm checks + 194 summary checks): T2 6×5×3, T3 9×3, T4 6×3, F2 6×4, F3 7×5.
- The "160 shard-vs-merged checks" are really 140 block comparisons plus 20 duplicate-seed checks.
- "35/35" is the lock's test count rather than a count of tests matched. It still holds, because a missing test would crash the Holm lookup.

**Numbers I re-derived by hand.** All of these match:
- All four F1 CIs, from the reported SDs, plus the S2 and S10 CIs.
- From the per-seed table: T2 7.5 tu gives 3/15/2 and p = 1.0; T3 gives 1/13/6 and −2.25 pp; T4's single difference (seed 308) gives SD 0.0671.
- Sign-test p values for 9/4, 1/6, 1/7, 16/1 and 19/1.
- Every Holm adjustment in all six families.
- T2 means 91.0% and 27.0%, C2a ΔC 0.12785, and C3b D→A 0.1605.
- 57/60 = 19 + 18 + 20, which agrees with the F1 distinct-home counts.
- Seed 316's 0.0290 is essentially the whole distinct-seed total at γ_f = 0.13 (0.001524 × 19).
- The baseline `t3_carved_new` count of {4: 2} matches the two T3 collisions.

**Printed but not recomputed.** These come straight from `run_v2_2`'s summaries and are never rebuilt from per-seed data: the S10 distinct and retry totals, the distinct-home summaries, the mouth-gain sweep, the Block 0 summary, T3 drive and dwell, and the F3 lit, teleport and gate-open figures. Not blocking, but the S10 totals are cheap to add from per-seed flags.

**Locked-file invariance.** The generator only anchors 4 of the 10 locked files: the two code files against the lock, the lock against `results_fresh`, and `results_dev` against the lock. That the shards, `results_fresh`, `determinism_check` and the dev scripts are unchanged since Round 1 rests on your own outside comparison. Diff against the Round-1 manifest and record the result.

## 3. Errors still present

**Blocking:**
1. **`ep_steps` does not move the upper wall** (my Round-1 error).
   - The adjacent-edge interval, Δt = gap + race = 3.1 tu, contains no EP window. The forward weight surviving at γ_f = 0.50 proves it: that requires Δt < 2.12/0.5 = 4.2 tu, shorter than the 8.0 tu EP window.
   - The lower wall moves with `gap_steps`, `race_steps`, tune, recall and `ep_steps`. The upper wall moves only with gap and race. Both move with `fast_floor`.
   - The wrong statement appears in claim §2, the §3 paragraph and the Qualifications.
   - Also change "matches" to "consistent with". The walls are only bracketed to (0.11, 0.13) and (0.50, 0.75).
   - Compute Δt from the config instead of hardcoding 3.1 and 18.2.
2. **The P2 hashes may be of the wrong files.** `results_fresh` records git status for two repos that both contain `experiments/lm_core/organism`: `foundation-lean-integrate2` and `foundation-organism`.
   - The generator only hashes the first.
   - It uses a hardcoded six-file list and silently skips any file that's missing.
   - Fix: run from OUT_DIR in the run's environment, import `seq_organism_v2_2` and `run_v2_2`, and print the file path of every loaded module outside the standard library and site-packages.
   - Hash that list, and say whether the `foundation-organism` copies are byte-identical.

**Required (text only):**

3. **Retry denominator.** `s10_total_retries` adds up 3 variants × 60 draws, which is 180 draws, and it counts triggers, not draws. Print "0 triggers in 180 variant×task draws", and "0 triggers across 20 seeds" for Block 0.
4. **The generator's docstring overclaims.** It says every qualitative conclusion is "derived from verified data", and a code comment says there are "no unconditional fixed templates". Both are false: only `f1_status` actually branches on the data.
   - Fixed phrases include:
     - "No statistically significant difference"
     - "(excludes 0; scalar arm slightly higher)", twice
     - "19/1/0 each", which reuses T2's win/tie/loss for all three tasks
     - "All … survive Holm"
     - "no measured T2 cost", three times
     - "net functional loss" and "similar … deficit"
     - "consistently negative" and "floor effect"
     - "zero over-splitting"
     - "never entered" and "untested"
     - "0/20/0 … structurally guaranteed", a literal not read from the data
     - "seed 316", "101–105 and 201–210", and "< π"
   - I checked each one and all are true for this data, so the REPORT itself is correct.
   - Cheapest fix: assert each condition the fixed text relies on before writing (for example `assert s10_total_retries == 0`), and correct the docstring.
5. **C4 wording.**
   - "51.9% … = time spent lit before 4.20 rad" turns my Round-1 estimate (about 71/139 tu) into an exact identity. Write "≈ (estimated)".
   - "Removed D→A on 20/20" should read "D→A exactly 0 on 20/20; C3b had nonzero D→A on 16/20". The test result is 16/4/0. This wording slip is also mine.
6. **The noise floor is one level shift, not a bound on paired differences.** The generator also never checks the "identical trained organisms" assumption; it rests on my Round-1 code reading. Replace "inside the ~5 pp replicate noise floor" with: "For scale: re-scoring the same organisms on a shifted rollout stream moved the complex arm's J7.5 by 5.0 pp (single replicate)."
7. **P1 is overstated.** "Verified absent from all 9 JSONs" claims too much.
   - The 9 files have only 5 distinct contents.
   - The extractor only recognizes:
     - integer lists under the exact key `seeds`;
     - integer `seed` fields;
     - and only inside the first 10 items of any list.
   - It found no seeds at all in `step_b_dev_tune.json`, which shows it misses some encodings.
   - Change to "no overlap found in a structured scan of 9 JSON files (5 unique)". A plain-text search for seeds 301–320 across those directories and `foundation-organism` is recommended.
8. **Small fixes.**
   - Change "the 200 tu clock is a net functional loss" to "this 200-tu configuration (period, gate width 0.03, threshold left at 0.16)".
   - Add: "With `pm_gate_thresh` left at 0.16 on a 5× slower clock, the gate half-opens about 0.18–0.20 rad past π, which is the 6.39 tu delay; a threshold scaled to the clock was not tried."
   - Change "zero over-splitting on 301–320" to "in T3".

**Optional:**
- Report σ₂/σ₁ for the `W_seq_c` blocks to support "rank-1 / drops exactly one factor". The minimum |cos| of 0.999845 suggests the blocks are close to rank-1, not exactly rank-1.
- For each seed, check that carving fewer registers than items coincides with a collision. That would compute "false accepts on the first race" for seeds 308 and 315 instead of asserting it.
- Run `git log --since=2026-11-26T04:09Z -- experiments/lm_core/organism` and check the reflog. Also record the Python, numpy, scipy and numba versions. Together these would replace "the seed-301 rerun is the only evidence" with direct evidence.
- `DETERMINISM_COMMAND` is a string typed into the generator; nothing links it to `determinism_check.json`. Label it "reconstructed", or rerun it once and log the exit code.
- Note that the dev-script hashes were taken at report time, not at lock time.

## 4. Verdict

**PASS-WITH-REPAIRS, with no Round 3.** Promote to `project-89/Foundation` as `d399_wseq_v22_falsifiers` + `DESIGN 11.369` once two things are done:

- **(a)** Make items 1 and 3–8 in `generate_report.py` and regenerate, confirming the 10 locked hashes are unchanged.
- **(b)** Record the import-path output from item 2 in the manifest. If the imported files differ from the six hashed ones, P2 reopens.

You can check both by diffing the REPORT against the replacement text above.

Commit the lock, the frozen code and the manifest together in the promotion commit. That anchors them from now on, but the lock stays self-attested for the period before the run.