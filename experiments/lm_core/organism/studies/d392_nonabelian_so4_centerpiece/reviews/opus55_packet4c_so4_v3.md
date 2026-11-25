# Opus 5.5 Final Sign-Off — Packet 4c v3 (`nonabelian_so4_centerpiece/`)

- **Model:** `claude-opus-5-5` (1 independent agent, `--tools ""`)
- **Cost (USD):** `$1.3934786`
- **Usage:** `{"input_tokens": 2, "cache_creation_input_tokens": 102986, "cache_read_input_tokens": 34913, "output_tokens": 28130, "output_tokens_details": {"thinking_tokens": 25546}, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 102986, "ephemeral_5m_input_tokens": 0}, "inference_geo": "global", "iterations": [{"input_tokens": 2, "output_tokens": 28130, "cache_read_input_tokens": 34913, "cache_creation_input_tokens": 102986, "cache_creation": {"ephemeral_5m_input_tokens": 0, "ephemeral_1h_input_tokens": 102986}, "type": "message"}], "speed": "standard", "fallback_credit": null}`
- **ModelUsage:** `{"claude-opus-5-5": {"inputTokens": 2, "outputTokens": 28130, "cacheReadInputTokens": 34913, "cacheCreationInputTokens": 102986, "webSearchRequests": 0, "costUSD": 1.3934786, "contextWindow": 1000000, "maxOutputTokens": 128000, "thinkingTokens": 25546, "cacheCreationEphemeral5mInputTokens": 0, "cacheCreationEphemeral1hInputTokens": 102986, "canonicalModel": "claude-opus-5-5", "provider": "firstParty", "costBasis": "list"}}`

---

# Final sign-off: Promotion Packet 4c v3 (`nonabelian_so4_centerpiece/`)

## Verdict: **PASS**

R1–R4 are closed and the new assertions are in place. Every displayed number I could trace is correct. I checked each one against the decomposition identities rather than taking it on trust:

- **Non-commuting splits (NC):** correct + swapped + other-coset = 360 in each of the 18 rows of the 12-pair tables.
- **Center flips:** (coset-correct − NC coset-correct) − (element-correct − NC-correct) reproduces the column in all 18 rows. For example, `U2__H_lin` on Q8 gives (357 − 269) − (128 − 99) = 59.
- **The three D4 4×4 matrices:** every row sums to 120, and the diagonals are 58, 460 and 463, matching the pooled denominators.
- **Headline ranges:** 73.1–100.0%, 45.0–47.2%, 0.0–2.5%, and 99.5 / 81.8 / 51.0 / 98.4%.
- **D4 dev rows:** each "overall" value is the balanced mean over 64 items. For example, 33/64 = (20 + 13)/64.

Section 3 lists six wording-precision fixes to make before you commit. None of them changes a number, a claim's direction or an inference, so there's no need for another review round.

---

## 1. R1–R4

| Item | Status | Evidence |
|---|---|---|
| **R1** | **Closed** | The headline, §1.4, §6B and §8.1 now say three things. `SU2__R_lin` coset accuracy is 0.181 [0.071, 0.291], which spans 0.25. Only `SU2__H_lin` and `U2__H_lin` have CIs above 0.125, and `hl_ci_above_0125` asserts this. The 0.181 and 0.167 point estimates are acknowledged. The one "below-chance" left is in §6D, where it refers to D4 at 0.121 [0.063, 0.179]; that use is correct. |
| **R2** | **Closed, small residual** | 19 headline numbers are now interpolated and checked against disk, and the old phrase is on the banned list. **Residual:** the provenance line says *all* headline numbers are generated and *all* tables are reconciled. Two headline numbers (0.181 and 0.167 in the point-estimate parenthetical) are still typed by hand. The §2A, §4A, §4B, §5, §5A, §6B and §6D tables are generated but never parsed back. The log scopes this correctly. |
| **R3** | **Closed** | The 8-pair Latin forcing figures (97.5% / 99.2%) appear in the headline, §5A and §6B. §8.1 has the "relative inductive biases, not absolute group learning" sentence, and its two-exception list is asserted (`exceed_latin`). |
| **R4** | **Closed** | §2B has all six D4 dev rows, and they are reconciled. The headline clause matches my suggested wording. The §2B prose also covers the `SO4__H_lin` case (cfg 2 at 0.750 trailing cfg 5 at 1.000). |

## 2. New §2 assertions and §5 polish

- **`independent_primary_recompute`: done as asked.** It rebuilds summary → seed_diffs → mean, SD, median, IQR, t-CI, W, p and Holm step-down, all to 1e-12. It calls the same SciPy routine as the locked run, so it re-derives the numbers rather than using an independent algorithm. That is what I asked for.
- **12-pair Latin coset assertion: genuine.** For every held cell in both groups, it checks that the remaining candidates fall in a single coset. This now covers the non-central D4 intercalates I raised.
- **Latin mask cross-check: weaker than its label.** It compares a five-field fingerprint: split type, held-out count, train count, reversed-NC count and center×center count. It does not check that the masks themselves are identical. So it cannot tell a 12-pair design from its transpose, or tell apart 8-pair masks with the same counts. That meets what I literally asked for ("split metadata"), but the wording overstates it (fix 2).
- **Disk-read reconciliation: done.**
- **`U1` `opt_anti_minch`: done.** It now returns an explicit `None` and displays as `n/a`.
- **§5 polish: all 9 applied.**
  - §7 now says "consistent with".
  - The cap-hit claim is replaced by per-episode counts, and §1.1 includes D4 sw600.
  - §6D compares against `SO4__H_lin` 0.558, and the U1 matrix label is fixed.
  - §5B says "hurts".
  - §1.3 states D4 embeds via ρ⊕ρ.
  - The P3 relabelling footnote is in.
  - §2 and §8.7 state the single held-out design.
  - The flip column is renamed "Central-label" on the 8-pair and overall strata.
  - The U(2) clause is in the headline.
- **Round-2 nits closed:** the `/16.0` hardcode, the LOO tie-break, the `PYTHONDONTWRITEBYTECODE` line and the docstring scope.

## 3. Wording fixes to make before you commit

1. **Provenance line.** Interpolate 0.181 and 0.167. Change "reconciled" to "the subsets listed in `provenance_check.log` reconciled by assertion". The docstring's "reconciles all tables" needs the same change.
2. **Latin wording.** In §5A and the log, change "masks cross-checked" to "split fingerprints cross-checked".
3. **§2 "verified per-seed unique count = 2 … on both Q8 and D4".** Only Q8's value is interpolated, and `per_seed_unique_set[0]` would hide a set with more than one value. Assert all of the following for both groups:
   - `unique_masks == 2`
   - `per_seed_unique_set == [2]`
   - the two masks are transposes of each other
4. **LOO in §4A and §8.2.** "Dropping seed 311 or 315" understates the fragility: dropping any of the 5 tied seeds gives p = 0.092. Say "any of 5 seeds".
5. **§1.4.** "SU(2) never adopts the sign-flipped completion" sits next to 9/360 at H_lin. Change it to "never at `R_lin`, essentially never at `H_lin`".
6. **Hygiene.**
   - `REPORT.md` is written before the disk reconciliation runs. A failed run would therefore leave a stale "ALL CHECKS PASSED" log next to a new report. Delete the old log first, or write to a temp file and rename it.
   - The `REPORT.md` line in the "Verbatim shasum" block comes from hashlib, not `shasum`, so label it as such.
   - In §6D, the U1 `orth_anti` value also needs the † mark, since it is the same 0.438 / 0.441 figure.

## 4. What I could not verify (no tools)

I could not compute the SHA-256 hashes or confirm the file sizes, the 56,100-character count, or that the script actually ran as logged. What I could check:

- The §9 hashes and the log hashes are identical strings.
- The script asserts the lock match at runtime.
- This round did not include the lockfile itself, so I could not compare the hashes against it again.

**Next step:** make the six fixes, then commit the packet to `project-89/Foundation` as a Stage 4 empirical entry. That commit also supplies the external lock anchor that is still missing (§8.7).