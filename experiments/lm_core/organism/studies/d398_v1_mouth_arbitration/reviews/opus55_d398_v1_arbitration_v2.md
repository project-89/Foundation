# Opus 5.5 Independent Round-2 Sign-Off — `d398_v1_mouth_arbitration`

- **Model:** `claude-opus-5-5` (1 independent agent, `--tools ""`)
- **Cost (USD):** `$1.7573346`
- **Usage:** `{"input_tokens": 2, "cache_creation_input_tokens": 112998, "cache_read_input_tokens": 34913, "output_tokens": 42318, "output_tokens_details": {"thinking_tokens": 38570}, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 112998, "ephemeral_5m_input_tokens": 0}, "inference_geo": "global", "iterations": [{"input_tokens": 2, "output_tokens": 42318, "cache_read_input_tokens": 34913, "cache_creation_input_tokens": 112998, "cache_creation": {"ephemeral_5m_input_tokens": 0, "ephemeral_1h_input_tokens": 112998}, "type": "message"}], "speed": "standard", "fallback_credit": null}`
- **ModelUsage:** `{"claude-opus-5-5": {"inputTokens": 2, "outputTokens": 42318, "cacheReadInputTokens": 34913, "cacheCreationInputTokens": 112998, "webSearchRequests": 0, "costUSD": 1.7573346, "contextWindow": 1000000, "maxOutputTokens": 128000, "thinkingTokens": 38570, "cacheCreationEphemeral5mInputTokens": 0, "cacheCreationEphemeral1hInputTokens": 112998, "canonicalModel": "claude-opus-5-5", "provider": "firstParty", "costBasis": "list"}}`

---

# Round-2 sign-off: `d398_v1_mouth_arbitration`

**Verdict: `PASS-WITH-REPAIRS`, and no third audit round is needed.** Three small text and provenance fixes (R1–R3) stand between this and promotion. None needs a rerun, and you can check each with a `grep` or a hash comparison. R1 corrects an error I made in round 1 that the repair copied faithfully.

I had no file access in this session, so everything below is checked against the pasted files only. I recounted every number from the per-seed rows rather than trusting the summaries.

## 1. Are the round-1 items closed?

| Item | Status |
|---|---|
| Fix 5 (rewrite E7) | **Closed.** Every point is there: the trigger drop is a router effect, 0/8 flips is by construction, Set-A is vacuous in both arms, the 320-slot cap saturated 19/20 runs, and only the trigger-rate reading was implemented. Mixed routes counted as "new" and the missing `factored` assert are both disclosed. |
| Fix 6 (post-adversarial G2) | **Closed.** It is in REPORT §5 and §5.1 and in the extract. `results.json` is intentionally left unchanged. |
| Fix 7 (phase cross-tab) | **Closed.** "Topological" and the trapping diagnosis are gone. |
| Fix 8 (endpoint wording) | **Closed, but one number in it is wrong** (R1). |
| Fix 9 (Wilson CIs, v1-alone 0.000) | **Closed.** |
| Fix 10 (provenance) | **Partly open.** Done: both git diffs, tree hash and mtime, the d1244 hash, the `runs/` inventory. Not done: the generator diff against the locked version was never published (`difflib` is imported but never used). The sentence "results.json metrics verified identical against the *reconstructed* … locked generator" has no evidence anywhere in the bundle (R2). |
| Fix 11 (smaller corrections) | **Closed, but the selection disclosure adds numbers with no source** (R3). |
| E7 downgrade | **Closed.** |
| "d393-style" rename | **Closed.** It appears in all prose. The arm IDs keep their locked names, which is fine. |

Two round-1 open questions are also resolved:
- **`gate.evaluate` split leak:** the excerpt shows `which` only reaches `world.cues` and `key` only reaches `_evaluation_streams`. `respond` gets no split information.
- **`assert` checks under `python -O`:** the SHA and S10 checks now raise errors instead, and 120/120 is computed rather than a literal string.

## 2. Do the new numbers reconcile?

**These match exactly:**
- **Cross-tab:** I recounted all three arms from the per-seed rows.
  - Student G2 starting right: seeds {242, 244, 245, 246, 250, 251, 253, 257}; three stayed right (245, 246, 257).
  - Student G2_perm starting right: seeds {241, 243, 249, 252, 255, 256, 258}; two stayed right (252, 258).
  - Pooled: 10/15 left the target order, 14/25 entered it, and the exact rates are 5/15 vs 11/25.
  - Baseline: 4/7, 7/13, 3/7 and 5/13 all match.
- **Post-adversarial G2:** baseline 0.4951 → 0.1431 and student 0.5000 → 0.4931. The quoted seeds (242, 245 and 247, plus student 245) match.
- **Statistics:**
  - Wilson intervals: [0.219, 0.613] for 8/20, [0.258, 0.658] for 9/20, [0, 0.161] for 0/20.
  - E4 TOST 90% CI: [−0.249, +0.192].
  - All eight Holm values.
  - Sign test 10/8, p = 0.4073.
  - Clopper–Pearson bound for 0/8: 36.9%.
  - 8 vs 0 exact solves: p = 2⁻⁸ = 0.0039.
- **S9:**
  - Per-seed triggers sum to 684 and 8, and the student is lower on every seed. The ratio is 85.5.
  - Worst seed is 245 at 4/4096.
  - Saturation from `final_slots` is 9/10 (baseline) plus 10/10 (student).
  - Trigger overlaps are 18–21 (student) and 15–21 (baseline).
- **E3 discordant pairs, 3:3:** student-only exact solves are seeds 250, 251, 254; baseline-only are 241, 245, 257.
- **Other checks:**
  - Seed-block counts.
  - The k_v1 and g_v1 ranges.
  - I_op/I_v1 of 2.17 and 2.12 against 3.45.
  - The gradcheck aggregates.
  - All dev pooled means.
- **`runs/` inventory:** 229 = 98 + 100 + 1 + 10 + 20. The per-candidate devtune files add up to 98, and every dev file is on seeds 101–105.

**These can't be checked from the bundle:**
- The claim that `results.json` is unchanged (R2).
- The 24/30 offline replay, the 0.0049% dev S9 rate, the seed-101 k_v1 clusters at about 0.70 and 0.42, and `dev_probe_router_and_kv1.py` (R3).
- Claim (1)'s "100% factored coverage." No such field exists in `results.json` or the extract. N4 shows only 1255 of 1344 reads factored overall, so the claim must refer to evaluation presentations. Add the field and say so.
- Whether the run files are byte-identical to round 1. The inventory lists file names, not hashes.

## 3. New errors and overclaims

**R1 (must fix; this was my round-1 error).** "Effects of ±0.3 cannot be excluded" (claim 3 and the E3 row) is false.
- The paired exact-solve table is 5 both / 3 student-only / 3 baseline-only / 9 neither.
- Newcombe's paired 95% CI on the difference is **[−0.22, +0.22]** (φ = 0.375; a Wald interval gives ±0.24). The t-CI on the mean-accuracy difference is [−0.19, +0.22].
- So an effect of ±0.3 *is* excluded. Replace the sentence with: "paired 95% CI on the exact-rate difference [−0.22, +0.22] (Newcombe); effects up to about ±0.22 cannot be excluded."

**R2 (must fix; provenance).** Add these to the extract:
- `diff -u` between the locked and current generator;
- the SHA-256 of the locked generator that was actually run, which must equal `3f7051bb…`;
- the SHA-256 of both `results.json` outputs, plus the `cmp` result.

If "reconstructed" means the file was rebuilt and doesn't hash to `3f7051bb`, say so and delete "verified identical." The science doesn't depend on this, because the summaries reconcile with the per-seed rows. The sentence that isn't backed up is the problem.

**R3 (must fix; new claims with no source).** For the 24/30 replay, the 0.0049% dev S9 rate, the k_v1 clusters and `dev_probe_router_and_kv1.py`:
- Give each a path, SHA-256 and mtime, which must be earlier than the 01:07:10Z lock. Otherwise mark it "not archived."
- Say plainly that the dev replay behind the selection (24/30, 80% exact) did not hold up on fresh seeds (8/20, 40%).
- The dev table's XOR column comes from one seed (101 only) for `full_local_ns00`, `g035` and `g15`, but the header says n = 5. The selection rationale compares those single-seed values against boltzmouth's 5-seed 0.236.

**Should fix (doesn't block promotion):**
- **S1, seed-block warning:** it leaves out the G2 arm, which shows no split (4/10 vs 4/10, and it's in the extract). Add it, and change "genuine world-to-world variance" to "world- or rule-specific variation or chance (process artifacts excluded)." The 10/10 S9 determinism match covers the student arm only, since there is no baseline G2 factor arm.
- **S2, qualification (g):** change "exposes the fragility of (W, c_a)" to "consistent with damage via the shared (W, c_a) and/or mixed-route updates to trained G2 slots; not isolated." The "~1 rewarded update" is an expected value (4 × 0.25), not a logged count.
- **S3, §4.5:**
  - The 40 pooled runs share 20 initializations. Initial phase orders are identical across arms for each seed, so say "40 runs over 20 initializations."
  - An optional sharpening the data support: **0/30 runs that ended in a wrong cyclic order solved exactly**, against 25/30 that ended in the right one. Final order is roughly independent of initial order. So the failure basin is "settling in the wrong cyclic order," and what selects that order is still open. This is partly structural, because the right order is required for an exact Z₄ grid.
- **S4, E2 row:** the Wilson interval sits after "9/20" but belongs to 8/20. The interval for 9/20 is [0.26, 0.66].
- **S5, factored coverage:** add the evaluation-coverage field described in §2.
- **S6, custody housekeeping:**
  - Add a SHA-256 manifest of `runs/*.json` and the d1244 file's mtime to the extract.
  - Use `--name-only` instead of the truncated `--stat` output.
  - Label the `gate` flags as manual inspection.
  - The docstring says it "reconciles EVERY number from disk," but about 30 numbers in the text are typed in by hand. All the ones I could check are correct. Either compute them or soften the docstring.
- **Promotion note:** `results.json` keeps the mechanical locked verdicts (E5 "PASS", E7 "PASS"). The DESIGN 11.368 entry must quote the REPORT.md labels, not `results.json`.

I found no contradictions between REPORT.md, `results.json` and the extract.

## 4. Final verdict

**`PASS-WITH-REPAIRS`, no round 3.** Steps before promotion:
1. Apply R1–R3. S1–S6 can ride along.
2. Rerun the generator and repeat the double-run determinism check.
3. Confirm all three:
   - `grep -c "±0.3" REPORT.md` returns 0;
   - the extract contains the generator diff and the locked-SHA match, or the explicit downgrade;
   - each dev-selection number carries a SHA and mtime, or is marked "not archived."
4. Promote as `d398_v1_mouth_arbitration` + `DESIGN 11.368`, using the REPORT's Promotable Claim block as corrected by R1.